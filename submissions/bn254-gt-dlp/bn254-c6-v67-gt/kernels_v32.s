.arch armv8.7-a+ls64
.text
//@seg top_11
seg_top_11:
.L2t:
add x30,sp,#2624
ldr x0,[sp,#88]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .Ln
ldrh w9,[sp,#3862]
add x10,sp,#22,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3862]
//@end
//@seg body_11
seg_body_11:
.L33:
ldr x3,[sp]
tbnz x3,#11,.L1x
str x0,[sp,#88]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L2t
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldr x10,[x30,#176]
mneg x7,x10,x0
stp x6,x7,[x30,#-224]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-176]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L2t
stp x1,x2,[x30,#-256]
add x30,sp,#2368
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3862]
add x11,sp,#20,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3860]
b .L30
//@end
//@seg top_10
seg_top_10:
.L2r:
add x30,sp,#2368
ldr x0,[sp,#80]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L2t
ldrh w9,[sp,#3860]
add x10,sp,#20,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3860]
//@end
//@seg body_10
seg_body_10:
.L30:
ldr x3,[sp]
tbnz x3,#10,.L1e
str x0,[sp,#80]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L2r
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldr x10,[sp,#88]
ldp x11,x12,[x30,#176]
mneg x7,x11,x0
msub x7,x12,x10,x7
stp x6,x7,[x30,#-224]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-176]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L2r
stp x1,x2,[x30,#-256]
add x30,sp,#2112
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3860]
add x11,sp,#18,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3858]
b .L3s
//@end
//@seg top_9
seg_top_9:
.L3f:
add x30,sp,#2112
ldr x0,[sp,#72]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L2r
ldrh w9,[sp,#3858]
add x10,sp,#18,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3858]
//@end
//@seg body_9
seg_body_9:
.L3s:
ldr x3,[sp]
tbnz x3,#9,.L25
str x0,[sp,#72]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L3f
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldp x10,x11,[sp,#80]
ldp x12,x13,[x30,#176]
mneg x7,x12,x0
msub x7,x13,x10,x7
ldr x12,[x30,#192]
msub x7,x12,x11,x7
stp x6,x7,[x30,#-224]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-176]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L3f
stp x1,x2,[x30,#-256]
add x30,sp,#1856
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3858]
add x11,sp,#16,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3856]
b .L3q
//@end
//@seg top_8
seg_top_8:
.L3j:
add x30,sp,#1856
ldr x0,[sp,#64]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L3f
ldrh w9,[sp,#3856]
add x10,sp,#16,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3856]
//@end
//@seg body_8
seg_body_8:
.L3q:
ldr x3,[sp]
tbnz x3,#8,.L2j
str x0,[sp,#64]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L3j
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldp x10,x11,[sp,#72]
ldr x12,[sp,#88]
ldp x13,x14,[x30,#176]
mneg x7,x13,x0
msub x7,x14,x10,x7
ldp x13,x14,[x30,#192]
msub x7,x13,x11,x7
msub x7,x14,x12,x7
stp x6,x7,[x30,#-224]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-176]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L3j
stp x1,x2,[x30,#-256]
add x30,sp,#1600
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3856]
add x11,sp,#14,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3854]
b .L3o
//@end
//@seg top_7
seg_top_7:
.L3w:
add x30,sp,#1600
ldr x0,[sp,#56]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L3j
ldrh w9,[sp,#3854]
add x10,sp,#14,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3854]
//@end
//@seg body_7
seg_body_7:
.L3o:
ldr x3,[sp]
tbnz x3,#7,.L2c
str x0,[sp,#56]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L3w
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldp x14,x19,[x30,#176]
mneg x7,x14,x0
msub x7,x19,x10,x7
ldp x14,x19,[x30,#192]
msub x7,x14,x11,x7
msub x7,x19,x12,x7
ldr x14,[x30,#208]
msub x7,x14,x13,x7
stp x6,x7,[x30,#-224]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-176]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L3w
stp x1,x2,[x30,#-256]
add x30,sp,#1344
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3854]
add x11,sp,#12,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3852]
b .L3x
//@end
//@seg top_6
seg_top_6:
.L3u:
add x30,sp,#1344
ldr x0,[sp,#48]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L3w
ldrh w9,[sp,#3852]
add x10,sp,#12,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3852]
//@end
//@seg body_6
seg_body_6:
.L3x:
ldr x3,[sp]
tbnz x3,#6,.L2a
str x0,[sp,#48]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L3u
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldp x10,x11,[sp,#56]
ldp x12,x13,[sp,#72]
ldr x14,[sp,#88]
ldp x19,x20,[x30,#176]
mneg x7,x19,x0
msub x7,x20,x10,x7
ldp x19,x20,[x30,#192]
msub x7,x19,x11,x7
msub x7,x20,x12,x7
ldp x19,x20,[x30,#208]
msub x7,x19,x13,x7
msub x7,x20,x14,x7
stp x6,x7,[x30,#-224]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-176]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L3u
stp x1,x2,[x30,#-256]
add x30,sp,#1088
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3852]
add x11,sp,#10,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3850]
b .L3n
//@end
//@seg top_5
seg_top_5:
.L3g:
add x30,sp,#1088
ldr x0,[sp,#40]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L3u
ldrh w9,[sp,#3850]
add x10,sp,#10,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3850]
//@end
//@seg body_5
seg_body_5:
.L3n:
ldr x3,[sp]
tbnz x3,#5,.L2h
str x0,[sp,#40]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L3g
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldp x10,x11,[sp,#48]
ldp x12,x13,[sp,#64]
ldp x14,x19,[sp,#80]
ldp x20,x21,[x30,#176]
mneg x7,x20,x0
msub x7,x21,x10,x7
ldp x20,x21,[x30,#192]
msub x7,x20,x11,x7
msub x7,x21,x12,x7
ldp x20,x21,[x30,#208]
msub x7,x20,x13,x7
msub x7,x21,x14,x7
ldr x20,[x30,#224]
msub x7,x20,x19,x7
stp x6,x7,[x30,#-224]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-176]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L3g
stp x1,x2,[x30,#-256]
add x30,sp,#832
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3850]
add x11,sp,#8,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3848]
b .L3r
//@end
//@seg top_4
seg_top_4:
.L3v:
add x30,sp,#832
ldr x0,[sp,#32]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L3g
ldrh w9,[sp,#3848]
add x10,sp,#8,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3848]
//@end
//@seg body_4
seg_body_4:
.L3r:
ldr x3,[sp]
tbnz x3,#4,.L2k
str x0,[sp,#32]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .L3v
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldp x10,x11,[sp,#40]
ldp x12,x13,[sp,#56]
ldp x14,x19,[sp,#72]
ldr x20,[sp,#88]
ldp x21,x22,[x30,#176]
mneg x7,x21,x0
msub x7,x22,x10,x7
ldp x21,x22,[x30,#192]
msub x7,x21,x11,x7
msub x7,x22,x12,x7
ldp x21,x22,[x30,#208]
msub x7,x21,x13,x7
msub x7,x22,x14,x7
ldp x21,x22,[x30,#224]
msub x7,x21,x19,x7
msub x7,x22,x20,x7
stp x6,x7,[x30,#-288]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[x30,#-240]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .L3v
stp x1,x2,[x30,#-320]
add x30,sp,#512
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3848]
add x11,sp,#6,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3846]
b .L3t
//@end
//@seg top_3
seg_top_3:
.Ltop_3:
add x30,sp,#512
ldr x0,[sp,#24]
ldp x1,x2,[x30,#0]
add x0,x0,#1
cmp x0,x1
b.gt .L3v
ldrh w9,[sp,#3846]
add x10,sp,#6,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#3846]
//@end
//@seg body_3
seg_body_3:
.L3t:
ldr x3,[sp]
tbnz x3,#3,.L20
str x0,[sp,#24]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[x30,#16]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[x30,#32]
subs x6,x6,x3
b.lo .Ltop_3
ldp x8,x9,[x30,#48]
msub x2,x8,x0,x7
ldp x10,x11,[sp,#32]
ldp x12,x13,[sp,#48]
ldp x14,x19,[sp,#64]
ldp x20,x21,[sp,#80]
ldp x22,x23,[x30,#176]
mneg x7,x22,x0
msub x7,x23,x10,x7
ldp x22,x23,[x30,#192]
msub x7,x22,x11,x7
msub x7,x23,x12,x7
ldp x22,x23,[x30,#208]
msub x7,x22,x13,x7
msub x7,x23,x14,x7
ldp x22,x23,[x30,#224]
msub x7,x22,x19,x7
msub x7,x23,x20,x7
ldr x22,[x30,#240]
msub x7,x22,x21,x7
ldp x22,x23,[x30,#248]
mneg x4,x22,x0
msub x4,x23,x10,x4
ldp x22,x23,[x30,#264]
msub x4,x22,x11,x4
msub x4,x23,x12,x4
ldp x22,x23,[x30,#280]
msub x4,x22,x13,x4
msub x4,x23,x14,x4
ldp x22,x23,[x30,#296]
msub x4,x22,x19,x4
msub x4,x23,x20,x4
ldr x22,[x30,#312]
msub x4,x22,x21,x4
stp x6,x7,[sp,#336]
str x4,[sp,#376]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[sp,#384]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#64]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .Ltop_3
stp x1,x2,[sp,#304]
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3846]
add x11,sp,#4,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3844]
ldp x11,x12,[sp,#128]
mov x1,#8
ldr x10,[sp,#408]
b .L3c
//@end
//@seg top_2
seg_top_2:
.Ltop_2:
ldr x0,[sp,#16]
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
.L3c:
str x0,[sp,#16]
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
ldp x8,x9,[sp,#208]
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
ldp x4,x13,[sp,#160]
madd x24,x14,x4,x24
madd x25,x14,x13,x25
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
ldp x10,x15,[sp,#176]
ldr w14,[sp,#192]
ldrh w14,[x15,x14,lsl #1]
str w14,[sp,#192]
ldr x13,[sp,#168]
tbnz x19,#63,.L2l
umulh x8,x19,x30
ldr x8,[x16,x8,lsl #3]
sub x6,x21,x8
asr x6,x6,#32
add x7,x22,x8
asr x7,x7,#32
subs x0,x7,x6
b.lt .L2l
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
.L2e:
b.pl .Lk0_top
//@end
//@seg k1_exit
seg_k1_exit:
b .Ltop_2
//@end
//@seg chord_chunk
seg_chord_chunk:
.Lg:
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
.L2l:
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
.Ln:
b fp_orbit_done
.L20:
.L2k:
.L2h:
.L2a:
.L2c:
.L2j:
.L25:
.L1e:
.L1x:
b fp_exact_node
.global pass0
pass0:
.L3m:
ldp x8,x9,[x0],#16
sxth x10,w8
mul x11,x10,x20
sbfx x10,x8,#16,#16
madd x11,x10,x21,x11
sbfx x10,x8,#32,#16
madd x11,x10,x22,x11
asr x10,x8,#48
madd x11,x10,x23,x11
sxth x10,w9
madd x11,x10,x24,x11
sbfx x10,x9,#16,#16
madd x11,x10,x25,x11
add x11,x11,x26
umulh x12,x11,x27
msub x11,x12,x5,x11
subs x12,x11,x5
csel x11,x12,x11,hs
.L43:
ldr x13,[x2],#8
str x11,[x3,x13,lsl #3]
add x11,x11,x4
subs x12,x11,x5
csel x11,x12,x11,hs
tbz x13,#61,.L43
cmp x0,x1
b.lo .L3m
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
.L1p:
ldur x22,[x23,#-64]
ldr x20,[x22]
subs x11,x20,x23
b.eq .Lx
str x23,[x22]
mov x28,x23
ldur x14,[x23,#-40]
bl e8_sync_apply
.Lx:
add x23,x23,x24
cmp x23,x25
b.lo .L1p
mov x30,x29
ret
//@end
//@seg emit8_lazy_flush
emit8_lazy_flush:
mov x29,x30
.L1c:
ldur x22,[x23,#-64]
ldr x20,[x22]
tst x20,x15
b.eq .L1j
sub x11,x20,x23
str x23,[x22]
mov x28,x23
ldur x14,[x23,#-40]
bl e8_sync_apply
.L1j:
add x23,x23,x24
cmp x23,x25
b.lo .L1c
mov x30,x29
ret
//@end
//@seg emit8_apply
e8_sync_apply:
mov x19,x28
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
.Lb:
.Lf:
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
.L3d\id:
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
adr x9,.L3d\id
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
sub sp,sp,#160
stp x0,x1,[sp,#0]
stp x2,x3,[sp,#16]
stp x4,x5,[sp,#32]
stp x6,x7,[sp,#48]
stp x10,x11,[sp,#64]
stp x12,x13,[sp,#80]
stp x14,x15,[sp,#96]
stp x19,x20,[sp,#112]
stp x21,x28,[sp,#128]
mrs x14,nzcv
stp x14,x30,[sp,#144]
ldr x14,[x3,#16]
mov x28,x3
bl apply_page
ldp x14,x30,[sp,#144]
msr nzcv,x14
ldp x21,x28,[sp,#128]
ldp x19,x20,[sp,#112]
ldp x14,x15,[sp,#96]
ldp x12,x13,[sp,#80]
ldp x10,x11,[sp,#64]
ldp x6,x7,[sp,#48]
ldp x4,x5,[sp,#32]
ldp x2,x3,[sp,#16]
ldp x0,x1,[sp,#0]
add sp,sp,#160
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
.L27:
ldr x0,[x19],#8
staddb w21,[x0]
cmp x19,x20
b.lo .L27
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
tbz x11,#1,.L3e
ldp x0,x1,[x15],#16
stp x0,x1,[x8,#-16]!
.L3e:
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
adr x13,.L4
sub x13,x13,x14,lsl #6
sub x13,x13,x14,lsl #3
br x13
//@end
//@seg x16_nobfi_pos
seg_x16_nobfi_pos:
.Lq:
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
.L4:
cmp x22,x23
b.lo .Lq
//@end
//@seg x16_nobfi_pos_tail
.L3:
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
//@seg x16_nobfi_bnd1_hi_pre
seg_x16_nobfi_bnd1_hi_pre:
sub x5,x23,x22
lsr x5,x5,#3
bic x21,x5,#15
add x21,x22,x21,lsl #3
cmp x22,x21
b.hs .L0
//@end
//@seg x16_nobfi_bnd1_hi
seg_x16_nobfi_bnd1_hi:
.L6:
.rept 8
ldp x0,x1,[x22],#16
cmp x25,x0
b.lo 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.lo 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endr
cmp x22,x21
b.lo .L6
//@end
//@seg x16_nobfi_bnd1_hi_tail
.L0:
tbz x5,#3,3f
.rept 4
ldp x0,x1,[x22],#16
cmp x25,x0
b.lo 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.lo 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endr
3:
tbz x5,#2,4f
.rept 2
ldp x0,x1,[x22],#16
cmp x25,x0
b.lo 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.lo 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endr
4:
tbz x5,#1,5f
ldp x0,x1,[x22],#16
cmp x25,x0
b.lo 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.lo 2f
add x3,x10,x1
staddb w19,[x3]
2:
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
sub x5,x23,x22
lsr x5,x5,#3
bic x21,x5,#15
add x21,x22,x21,lsl #3
cmp x22,x21
b.hs .L1
//@end
//@seg x16_nobfi_bnd1_lo
seg_x16_nobfi_bnd1_lo:
.L5:
.rept 8
ldp x0,x1,[x22],#16
cmp x25,x0
b.hi 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.hi 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endr
cmp x22,x21
b.lo .L5
//@end
//@seg x16_nobfi_bnd1_lo_tail
.L1:
tbz x5,#3,3f
.rept 4
ldp x0,x1,[x22],#16
cmp x25,x0
b.hi 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.hi 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endr
3:
tbz x5,#2,4f
.rept 2
ldp x0,x1,[x22],#16
cmp x25,x0
b.hi 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.hi 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endr
4:
tbz x5,#1,5f
ldp x0,x1,[x22],#16
cmp x25,x0
b.hi 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.hi 2f
add x3,x10,x1
staddb w19,[x3]
2:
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
sub x5,x23,x22
lsr x5,x5,#3
bic x21,x5,#15
add x21,x22,x21,lsl #3
cmp x22,x21
b.hs .L2
//@end
//@seg x16_nobfi_bnd2
seg_x16_nobfi_bnd2:
.Ll:
.rept 8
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
.endr
cmp x22,x21
b.lo .Ll
//@end
//@seg x16_nobfi_bnd2_tail
.L2:
tbz x5,#3,3f
.rept 4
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
.endr
3:
tbz x5,#2,4f
.rept 2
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
.endr
4:
tbz x5,#1,5f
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
b.ne .Lr
cmp x20,x28
b.lo scan8_u8
ret
.Lr:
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
//@seg b1c_row
b1c_row:
ldp x21,x22,[x20]
ldp x23,x24,[x20,#16]
add x21,x21,x22
subs x11,x21,x23
csel x21,x11,x21,hs
str x21,[x20],#32
add x12,x24,x21
ldp x15,x16,[x12]
subs x17,x16,x15
b.eq b1c_next
b1c_sync_enter:
lsr x10,x17,#6
add x12,x15,x10,lsl #6
and x11,x10,#255
sub x13,x28,x11,lsl #5
sub x13,x13,x11,lsl #3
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
sub x13,x26,x14
br x13
.rept 7
ldr x0,[x15],#8
staddb w29,[x0]
.endr
b1c_sync_ret:
b1c_next:
cmp x20,x27
b.lo b1c_row
ret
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
b.hs .L1v
.Lu:
ldr w0,[x19],#4
add x22,x22,w0,uxtw
staddb w21,[x22]
cmp x19,x9
b.lo .Lu
.L1v:
ret
//@end
//@seg mul4_sb
mul4_sb:
ldp x3,x4,[x0]
ldp x5,x6,[x0,#16]
ldp x7,x8,[x1]
ldp x9,x10,[x1,#16]
mul x11,x3,x7
umulh x12,x3,x7
mov x13,#0
str x11,[x2]
mov x11,x12
mov x12,#0
mul x14,x3,x8
umulh x15,x3,x8
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x4,x7
umulh x15,x4,x7
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
str x11,[x2,#8]
mov x11,x12
mov x12,x13
mov x13,#0
mul x14,x3,x9
umulh x15,x3,x9
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x4,x8
umulh x15,x4,x8
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x5,x7
umulh x15,x5,x7
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
str x11,[x2,#16]
mov x11,x12
mov x12,x13
mov x13,#0
mul x14,x3,x10
umulh x15,x3,x10
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x4,x9
umulh x15,x4,x9
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x5,x8
umulh x15,x5,x8
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x6,x7
umulh x15,x6,x7
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
str x11,[x2,#24]
mov x11,x12
mov x12,x13
mov x13,#0
mul x14,x4,x10
umulh x15,x4,x10
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x5,x9
umulh x15,x5,x9
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x6,x8
umulh x15,x6,x8
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
str x11,[x2,#32]
mov x11,x12
mov x12,x13
mov x13,#0
mul x14,x5,x10
umulh x15,x5,x10
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
mul x14,x6,x9
umulh x15,x6,x9
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
str x11,[x2,#40]
mov x11,x12
mov x12,x13
mul x14,x6,x10
umulh x15,x6,x10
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
//@seg inv64_odd
inv64_odd:
mov x1,#1
mov x3,#2
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
ret
//@end
//@seg cios8_setup
cios8_setup:
stp xzr,xzr,[x4]
stp xzr,xzr,[x4,#16]
stp xzr,xzr,[x4,#32]
stp xzr,xzr,[x4,#48]
stp xzr,xzr,[x4,#64]
mov x5,#0
//@end
//@seg cios8_outer_pre
cios8_outer_pre:
ldr x6,[x0,x5,lsl #3]
mov x7,#0
mov x8,#0
//@end
//@seg cios8_inner_mul
cios8_inner_mul:
ldr x9,[x1,x8,lsl #3]
ldr x10,[x4,x8,lsl #3]
mul x11,x6,x9
umulh x12,x6,x9
adds x11,x11,x10
adc x12,x12,xzr
adds x11,x11,x7
adc x7,x12,xzr
str x11,[x4,x8,lsl #3]
add x8,x8,#1
cmp x8,#8
b.lo cios8_inner_mul
//@end
//@seg cios8_outer_mid
cios8_outer_mid:
ldr x10,[x4,#64]
adds x10,x10,x7
adc x13,xzr,xzr
str x10,[x4,#64]
str x13,[x4,#72]
ldr x14,[x4]
mul x15,x14,x3
ldr x9,[x2]
mul x11,x15,x9
umulh x12,x15,x9
adds x11,x11,x14
adc x7,x12,xzr
mov x8,#1
//@end
//@seg cios8_inner_red
cios8_inner_red:
ldr x9,[x2,x8,lsl #3]
ldr x10,[x4,x8,lsl #3]
mul x11,x15,x9
umulh x12,x15,x9
adds x11,x11,x10
adc x12,x12,xzr
adds x11,x11,x7
adc x7,x12,xzr
sub x16,x8,#1
str x11,[x4,x16,lsl #3]
add x8,x8,#1
cmp x8,#8
b.lo cios8_inner_red
//@end
//@seg cios8_outer_post
cios8_outer_post:
ldr x10,[x4,#64]
ldr x13,[x4,#72]
adds x10,x10,x7
adc x13,x13,xzr
str x10,[x4,#56]
str x13,[x4,#64]
str xzr,[x4,#72]
add x5,x5,#1
cmp x5,#8
b.lo cios8_outer_pre
//@end
//@seg cios8_csub_init
cios8_csub_init:
mov x8,#0
mov x7,#8
subs xzr,xzr,xzr
//@end
//@seg cios8_csub_loop
cios8_csub_loop:
ldr x9,[x4,x8,lsl #3]
ldr x10,[x2,x8,lsl #3]
sbcs x11,x9,x10
str x11,[x17,x8,lsl #3]
add x8,x8,#1
sub x7,x7,#1
cbnz x7,cios8_csub_loop
//@end
//@seg cios8_csel_init
cios8_csel_init:
ldr x9,[x4,#64]
sbcs xzr,x9,xzr
mov x8,#0
mov x7,#8
//@end
//@seg cios8_csel_loop
cios8_csel_loop:
ldr x9,[x4,x8,lsl #3]
ldr x10,[x17,x8,lsl #3]
csel x11,x10,x9,hs
str x11,[x17,x8,lsl #3]
add x8,x8,#1
sub x7,x7,#1
cbnz x7,cios8_csel_loop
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
extr x8,x9,x8,#1
extr x9,x10,x9,#1
extr x10,x11,x10,#1
extr x11,x12,x11,#1
extr x12,x13,x12,#1
extr x13,x14,x13,#1
extr x14,x15,x14,#1
lsr x15,x15,#1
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
mul x17,x9,x13
umulh x7,x9,x13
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
.L1d:
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
ldr x8,[x3]
ldp x9,x10,[x4],#16
ldp x11,x12,[x4],#16
ldp x13,x14,[x4],#16
subs x15,x5,x20
csel x5,x15,x5,hs
umulh x15,x6,x10
mul x6,x6,x9
msub x6,x15,x19,x6
umulh x15,x7,x12
mul x7,x7,x11
msub x7,x15,x19,x7
umulh x15,x8,x14
mul x8,x8,x13
msub x8,x15,x19,x8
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
str x5,[x0],#8
str x6,[x1],#8
str x7,[x2],#8
str x8,[x3],#8
cmp x0,x24
b.lo .L1d
//@end
ret
//@seg r4_4clamp_hoist_tw_x2
seg_r4_4clamp_hoist_tw_x2:
.L1s:
ldp x5,x16,[x0]
ldp x6,x17,[x1]
ldp x7,x25,[x2]
ldp x8,x26,[x3]
subs x15,x5,x20
csel x5,x15,x5,hs
umulh x15,x6,x10
mul x6,x6,x9
msub x6,x15,x19,x6
umulh x15,x7,x12
mul x7,x7,x11
msub x7,x15,x19,x7
umulh x15,x8,x14
mul x8,x8,x13
msub x8,x15,x19,x8
add x27,x5,x7
subs x15,x27,x20
csel x27,x15,x27,hs
add x28,x5,x20
sub x28,x28,x7
subs x15,x28,x20
csel x28,x15,x28,hs
add x29,x6,x8
subs x15,x29,x20
csel x29,x15,x29,hs
add x21,x6,x20
sub x21,x21,x8
umulh x15,x21,x23
mul x21,x21,x22
msub x21,x15,x19,x21
add x5,x27,x29
add x7,x27,x20
sub x7,x7,x29
add x6,x28,x21
add x8,x28,x20
sub x8,x8,x21
subs x15,x16,x20
csel x16,x15,x16,hs
umulh x15,x17,x10
mul x17,x17,x9
msub x17,x15,x19,x17
umulh x15,x25,x12
mul x25,x25,x11
msub x25,x15,x19,x25
umulh x15,x26,x14
mul x26,x26,x13
msub x26,x15,x19,x26
add x27,x16,x25
subs x15,x27,x20
csel x27,x15,x27,hs
add x28,x16,x20
sub x28,x28,x25
subs x15,x28,x20
csel x28,x15,x28,hs
add x29,x17,x26
subs x15,x29,x20
csel x29,x15,x29,hs
add x21,x17,x20
sub x21,x21,x26
umulh x15,x21,x23
mul x21,x21,x22
msub x21,x15,x19,x21
add x16,x27,x29
add x25,x27,x20
sub x25,x25,x29
add x17,x28,x21
add x26,x28,x20
sub x26,x26,x21
stp x5,x16,[x0],#16
stp x6,x17,[x1],#16
stp x7,x25,[x2],#16
stp x8,x26,[x3],#16
cmp x0,x24
b.lo .L1s
//@end
ret
//@seg r4_signed_x2
seg_r4_signed_x2:
.L3z:
ldp x5,x16,[x0]
ldp x6,x17,[x1]
ldp x7,x25,[x2]
ldp x8,x26,[x3]
smulh x15,x5,x21
msub x5,x15,x19,x5
smulh x15,x6,x10
mul x6,x6,x9
msub x6,x15,x19,x6
smulh x15,x7,x12
mul x7,x7,x11
msub x7,x15,x19,x7
smulh x15,x8,x14
mul x8,x8,x13
msub x8,x15,x19,x8
add x27,x5,x7
sub x28,x5,x7
add x29,x6,x8
sub x4,x6,x8
smulh x15,x4,x23
mul x4,x4,x22
msub x4,x15,x19,x4
sub x5,x27,x20
add x5,x5,x29
sub x7,x27,x29
add x6,x28,x4
sub x8,x28,x4
smulh x15,x16,x21
msub x16,x15,x19,x16
smulh x15,x17,x10
mul x17,x17,x9
msub x17,x15,x19,x17
smulh x15,x25,x12
mul x25,x25,x11
msub x25,x15,x19,x25
smulh x15,x26,x14
mul x26,x26,x13
msub x26,x15,x19,x26
add x27,x16,x25
sub x28,x16,x25
add x29,x17,x26
sub x4,x17,x26
smulh x15,x4,x23
mul x4,x4,x22
msub x4,x15,x19,x4
sub x16,x27,x20
add x16,x16,x29
sub x25,x27,x29
add x17,x28,x4
sub x26,x28,x4
stp x5,x16,[x0],#16
stp x6,x17,[x1],#16
stp x7,x25,[x2],#16
stp x8,x26,[x3],#16
cmp x0,x24
b.lo .L3z
//@end
ret
//@seg r4_s0
seg_r4_s0:
.L3l:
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
cmp x0,x24
b.lo .L3l
//@end
ret
//@seg r2_s0_x2
seg_r2_s0_x2:
.L3i:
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
b.lo .L3i
//@end
ret
//@seg r3_shoup_bfly
seg_r3_shoup_bfly:
.L29:
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
ldp x8,x9,[x3],#16
ldp x10,x11,[x3],#16
subs x15,x5,x20
csel x5,x15,x5,hs
umulh x15,x6,x9
mul x6,x6,x8
msub x6,x15,x19,x6
umulh x15,x7,x11
mul x7,x7,x10
msub x7,x15,x19,x7
add x12,x6,x7
subs x15,x12,x20
csel x12,x15,x12,hs
add x13,x6,x20
sub x13,x13,x7
umulh x15,x12,x22
mul x14,x12,x21
msub x14,x15,x19,x14
umulh x15,x13,x25
mul x13,x13,x23
msub x13,x15,x19,x13
add x14,x5,x14
subs x15,x14,x20
csel x14,x15,x14,hs
add x5,x5,x12
add x6,x14,x13
add x7,x14,x20
sub x7,x7,x13
str x5,[x0],#8
str x6,[x1],#8
str x7,[x2],#8
cmp x0,x24
b.lo .L29
//@end
ret
//@seg r5_shoup_bfly
seg_r5_shoup_bfly:
.L2i:
ldr x6,[x0]
ldr x7,[x1]
ldr x8,[x2]
ldr x9,[x3]
ldr x10,[x4]
ldp x11,x12,[x5],#16
ldp x13,x14,[x5],#16
subs x15,x6,x20
csel x6,x15,x6,hs
umulh x15,x7,x12
mul x7,x7,x11
msub x7,x15,x19,x7
umulh x15,x8,x14
mul x8,x8,x13
msub x8,x15,x19,x8
ldp x11,x12,[x5],#16
ldp x13,x14,[x5],#16
umulh x15,x9,x12
mul x9,x9,x11
msub x9,x15,x19,x9
umulh x15,x10,x14
mul x10,x10,x13
msub x10,x15,x19,x10
add x11,x7,x10
subs x15,x11,x20
csel x11,x15,x11,hs
add x12,x8,x9
subs x15,x12,x20
csel x12,x15,x12,hs
add x13,x7,x20
sub x13,x13,x10
subs x15,x13,x20
csel x13,x15,x13,hs
add x14,x8,x20
sub x14,x14,x9
subs x15,x14,x20
csel x14,x15,x14,hs
add x16,x11,x12
subs x15,x16,x20
csel x16,x15,x16,hs
add x17,x11,x20
sub x17,x17,x12
add x22,x13,x14
add x7,x6,x16
str x7,[x0],#8
ldp x25,x26,[x21,#0]
umulh x15,x16,x26
mul x16,x16,x25
msub x16,x15,x19,x16
ldp x25,x26,[x21,#16]
umulh x15,x17,x26
mul x17,x17,x25
msub x17,x15,x19,x17
add x16,x6,x16
subs x15,x16,x20
csel x16,x15,x16,hs
add x27,x16,x17
subs x15,x27,x20
csel x27,x15,x27,hs
add x28,x16,x20
sub x28,x28,x17
subs x15,x28,x20
csel x28,x15,x28,hs
ldp x25,x26,[x21,#32]
umulh x15,x22,x26
mul x22,x22,x25
msub x22,x15,x19,x22
ldp x25,x26,[x21,#48]
umulh x15,x13,x26
mul x13,x13,x25
msub x13,x15,x19,x13
ldp x25,x26,[x21,#64]
umulh x15,x14,x26
mul x14,x14,x25
msub x14,x15,x19,x14
add x29,x22,x13
subs x15,x29,x20
csel x29,x15,x29,hs
add x23,x22,x14
subs x15,x23,x20
csel x23,x15,x23,hs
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
b.lo .L2i
//@end
ret
//@seg desc_zero16
seg_desc_zero16:
.L26:
.rept 16
stp xzr,xzr,[x0],#16
.endr
cmp x0,x1
b.lo .L26
//@end
ret
//@seg desc_scan8_u8
seg_desc_scan8_u8:
.L23:
.rept 4
ldp x2,x3,[x0],#16
and x4,x2,x19
and x5,x3,x19
orr x4,x4,x5
cbnz x4,.L2v
.endr
cmp x0,x1
b.lo .L23
//@end
.L2v:
ret
//@seg desc_sieve_hit
seg_desc_sieve_hit:
ldp x0,x6,[x2]
ldr x3,[x6,x5,lsl #3]
add x8,x17,x3,lsr #27
add x7,x0,x3,lsl #38
ldadd x1,x9,[x8]
str x7,[x9]
tbnz x9,#14,.L3b
add x2,x2,x26
add x5,x5,x27
//@end
.L3b:
ret
//@seg reg_bingcd8_io
seg_reg_bingcd8_io:
ldp x0,x1,[x28,#0]
ldp x2,x3,[x28,#16]
ldp x4,x5,[x28,#32]
ldp x6,x7,[x28,#48]
ldp x8,x9,[x29,#0]
ldp x10,x11,[x29,#16]
ldp x12,x13,[x29,#32]
ldp x14,x15,[x29,#48]
orr x16,x8,x9
orr x17,x10,x11
orr x16,x16,x12
orr x17,x17,x13
orr x16,x16,x14
orr x17,x17,x15
orr x16,x16,x17
cbz x16,.L12
//@end
//@seg reg_bingcd8_u_odd_chk
seg_reg_bingcd8_u_odd_chk:
.Lk:
tbz x8,#0,.Lv
//@end
//@seg reg_bingcd8_u_odd_ge
seg_reg_bingcd8_u_odd_ge:
subs x19,x8,x0
sbcs x20,x9,x1
sbcs x21,x10,x2
sbcs x22,x11,x3
sbcs x23,x12,x4
sbcs x24,x13,x5
sbcs x25,x14,x6
sbcs x26,x15,x7
b.lo .L13
extr x8,x20,x19,#1
extr x9,x21,x20,#1
extr x10,x22,x21,#1
extr x11,x23,x22,#1
extr x12,x24,x23,#1
extr x13,x25,x24,#1
extr x14,x26,x25,#1
lsr x15,x26,#1
orr x16,x8,x9
orr x17,x10,x11
orr x16,x16,x12
orr x17,x17,x13
orr x16,x16,x14
orr x17,x17,x15
orr x16,x16,x17
cbnz x16,.Lk
b .L12
//@end
//@seg reg_bingcd8_u_odd_lt
seg_reg_bingcd8_u_odd_lt:
.L13:
subs x19,x0,x8
sbcs x20,x1,x9
sbcs x21,x2,x10
sbcs x22,x3,x11
sbcs x23,x4,x12
sbcs x24,x5,x13
sbcs x25,x6,x14
sbc x26,x7,x15
extr x0,x20,x19,#1
extr x1,x21,x20,#1
extr x2,x22,x21,#1
extr x3,x23,x22,#1
extr x4,x24,x23,#1
extr x5,x25,x24,#1
extr x6,x26,x25,#1
lsr x7,x26,#1
b .Lm
//@end
//@seg reg_bingcd8_v_even
seg_reg_bingcd8_v_even:
.Lv:
extr x8,x9,x8,#1
extr x9,x10,x9,#1
extr x10,x11,x10,#1
extr x11,x12,x11,#1
extr x12,x13,x12,#1
extr x13,x14,x13,#1
extr x14,x15,x14,#1
lsr x15,x15,#1
b .Lk
//@end
//@seg reg_bingcd8_v_odd_chk
seg_reg_bingcd8_v_odd_chk:
.Lm:
tbz x0,#0,.Lz
//@end
//@seg reg_bingcd8_v_odd_ge
seg_reg_bingcd8_v_odd_ge:
subs x19,x0,x8
sbcs x20,x1,x9
sbcs x21,x2,x10
sbcs x22,x3,x11
sbcs x23,x4,x12
sbcs x24,x5,x13
sbcs x25,x6,x14
sbcs x26,x7,x15
b.lo .L10
extr x0,x20,x19,#1
extr x1,x21,x20,#1
extr x2,x22,x21,#1
extr x3,x23,x22,#1
extr x4,x24,x23,#1
extr x5,x25,x24,#1
extr x6,x26,x25,#1
lsr x7,x26,#1
orr x16,x0,x1
orr x17,x2,x3
orr x16,x16,x4
orr x17,x17,x5
orr x16,x16,x6
orr x17,x17,x7
orr x16,x16,x17
cbnz x16,.Lm
b .Lw
//@end
//@seg reg_bingcd8_v_odd_lt
seg_reg_bingcd8_v_odd_lt:
.L10:
subs x19,x8,x0
sbcs x20,x9,x1
sbcs x21,x10,x2
sbcs x22,x11,x3
sbcs x23,x12,x4
sbcs x24,x13,x5
sbcs x25,x14,x6
sbc x26,x15,x7
extr x8,x20,x19,#1
extr x9,x21,x20,#1
extr x10,x22,x21,#1
extr x11,x23,x22,#1
extr x12,x24,x23,#1
extr x13,x25,x24,#1
extr x14,x26,x25,#1
lsr x15,x26,#1
b .Lk
//@end
//@seg reg_bingcd8_u_even
seg_reg_bingcd8_u_even:
.Lz:
extr x0,x1,x0,#1
extr x1,x2,x1,#1
extr x2,x3,x2,#1
extr x3,x4,x3,#1
extr x4,x5,x4,#1
extr x5,x6,x5,#1
extr x6,x7,x6,#1
lsr x7,x7,#1
b .Lm
//@end
//@seg reg_bingcd8_done_u
seg_reg_bingcd8_done_u:
.L12:
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
stp x6,x7,[x27,#48]
//@end
ret
//@seg reg_bingcd8_done_v
seg_reg_bingcd8_done_v:
.Lw:
stp x8,x9,[x27,#0]
stp x10,x11,[x27,#16]
stp x12,x13,[x27,#32]
stp x14,x15,[x27,#48]
//@end
ret
.macro MONT5_ROUND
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
//@end
.rept 4
MONT5_ROUND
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
//@seg mont2_cios
seg_mont2_cios:
mul x7,x0,x2
umulh x8,x0,x2
mul x9,x1,x2
umulh x10,x1,x2
adds x8,x8,x9
adc x9,x10,xzr
mul x11,x7,x6
mul x12,x11,x4
umulh x13,x11,x4
mul x14,x11,x5
umulh x15,x11,x5
adds xzr,x7,x12
adcs x7,x8,x14
adcs x8,x9,xzr
adc x9,xzr,xzr
adds x7,x7,x13
adcs x8,x8,x15
adc x9,x9,xzr
mul x10,x0,x3
umulh x11,x0,x3
mul x12,x1,x3
umulh x13,x1,x3
adds x7,x7,x10
adcs x8,x8,x12
adcs x9,x9,xzr
adc x10,xzr,xzr
adds x8,x8,x11
adcs x9,x9,x13
adc x10,x10,xzr
mul x11,x7,x6
mul x12,x11,x4
umulh x13,x11,x4
mul x14,x11,x5
umulh x15,x11,x5
adds xzr,x7,x12
adcs x7,x8,x14
adcs x8,x9,xzr
adc x9,x10,xzr
adds x7,x7,x13
adcs x8,x8,x15
adc x9,x9,xzr
subs x10,x7,x4
sbcs x11,x8,x5
sbcs xzr,x9,xzr
csel x0,x10,x7,hs
csel x1,x11,x8,hs
ret
//@end
//@seg bingcd_gen_loop
seg_bingcd_gen:
.L31:
mov x3,x1
mov x4,x2
mov x5,#0
.L3y:
ldr x6,[x3],#8
orr x5,x5,x6
sub x4,x4,#1
cbnz x4,.L3y
cbz x5,.L2g
ldr x6,[x1]
tbnz x6,#0,.La
sub x4,x2,#1
mov x7,#0
.L24:
ldr x6,[x1,x4,lsl #3]
lsr x8,x6,#1
orr x8,x8,x7
str x8,[x1,x4,lsl #3]
lsl x7,x6,#63
subs x4,x4,#1
b.pl .L24
b .L31
.La:
sub x4,x2,#1
.L2u:
ldr x6,[x0,x4,lsl #3]
ldr x7,[x1,x4,lsl #3]
cmp x6,x7
b.ne .Lp
subs x4,x4,#1
b.pl .L2u
b .L2g
.Lp:
b.hs .L7
mov x9,x0
mov x0,x1
mov x1,x9
.L7:
mov x3,x0
mov x4,x1
mov x5,x2
subs xzr,xzr,xzr
.L2z:
ldr x6,[x3]
ldr x7,[x4],#8
sbcs x8,x6,x7
str x8,[x3],#8
sub x5,x5,#1
cbnz x5,.L2z
mov x9,x0
mov x0,x1
mov x1,x9
sub x4,x2,#1
mov x7,#0
b .L24
.L2g:
ret
//@end
//@seg cios_gen_setup
seg_cios_gen:
sub sp,sp,#32
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
mov x10,x3
add x11,x4,#2
.L41:
str xzr,[x10],#8
subs x11,x11,#1
b.ne .L41
mov x7,#0
//@end
//@seg cios_gen_outer
.L1n:
ldr x8,[x0,x7,lsl #3]
mov x9,x1
mov x10,x3
mov x11,x4
mov x14,#0
subs x11,x11,#4
b.lo .L1f
//@end
//@seg cios_gen_mul_inner
.L2b:
ldp x12,x19,[x9,#0]
ldp x13,x20,[x10,#0]
mul x15,x8,x12
umulh x16,x8,x12
mul x21,x8,x19
umulh x22,x8,x19
adds x15,x15,x14
adcs x21,x21,x16
adc x22,x22,xzr
adds x15,x15,x13
adcs x21,x21,x20
adc x14,x22,xzr
stp x15,x21,[x10,#0]
ldp x12,x19,[x9,#16]
ldp x13,x20,[x10,#16]
mul x15,x8,x12
umulh x16,x8,x12
mul x21,x8,x19
umulh x22,x8,x19
adds x15,x15,x14
adcs x21,x21,x16
adc x22,x22,xzr
adds x15,x15,x13
adcs x21,x21,x20
adc x14,x22,xzr
stp x15,x21,[x10,#16]
add x9,x9,#32
add x10,x10,#32
subs x11,x11,#4
b.hs .L2b
//@end
.L1f:
add x11,x11,#4
cbz x11,.Le
.L35:
ldr x12,[x9],#8
ldr x13,[x10]
mul x15,x8,x12
umulh x16,x8,x12
adds x15,x15,x14
adc x16,x16,xzr
adds x15,x15,x13
adc x14,x16,xzr
str x15,[x10],#8
subs x11,x11,#1
b.ne .L35
.Le:
//@seg cios_gen_mid
ldr x13,[x10]
adds x13,x13,x14
str x13,[x10]
adc x17,xzr,xzr
str x17,[x10,#8]
ldr x13,[x3]
mul x8,x13,x5
ldr x12,[x2]
mul x15,x8,x12
umulh x14,x8,x12
adds xzr,x13,x15
adc x14,x14,xzr
add x9,x2,#8
mov x10,x3
sub x11,x4,#1
subs x11,x11,#4
b.lo .L1o
//@end
//@seg cios_gen_red_inner
.L22:
ldp x12,x19,[x9,#0]
ldp x13,x20,[x10,#8]
mul x15,x8,x12
umulh x16,x8,x12
mul x21,x8,x19
umulh x22,x8,x19
adds x15,x15,x14
adcs x21,x21,x16
adc x22,x22,xzr
adds x15,x15,x13
adcs x21,x21,x20
adc x14,x22,xzr
stp x15,x21,[x10,#0]
ldp x12,x19,[x9,#16]
ldp x13,x20,[x10,#24]
mul x15,x8,x12
umulh x16,x8,x12
mul x21,x8,x19
umulh x22,x8,x19
adds x15,x15,x14
adcs x21,x21,x16
adc x22,x22,xzr
adds x15,x15,x13
adcs x21,x21,x20
adc x14,x22,xzr
stp x15,x21,[x10,#16]
add x9,x9,#32
add x10,x10,#32
subs x11,x11,#4
b.hs .L22
//@end
.L1o:
add x11,x11,#4
cbz x11,.L9
.L37:
ldr x12,[x9],#8
ldr x13,[x10,#8]
mul x15,x8,x12
umulh x16,x8,x12
adds x15,x15,x14
adc x16,x16,xzr
adds x15,x15,x13
adc x14,x16,xzr
str x15,[x10],#8
subs x11,x11,#1
b.ne .L37
.L9:
//@seg cios_gen_outer_end
ldr x13,[x10,#8]
adds x13,x13,x14
str x13,[x10]
ldr x17,[x10,#16]
adc x17,x17,xzr
str x17,[x10,#8]
str xzr,[x10,#16]
add x7,x7,#1
cmp x7,x4
b.lo .L1n
//@end
//@seg cios_gen_epilogue
mov x9,x2
mov x10,x3
mov x15,x6
mov x11,x4
subs xzr,xzr,xzr
.L3a:
ldr x13,[x10],#8
ldr x12,[x9],#8
sbcs x16,x13,x12
str x16,[x15],#8
sub x11,x11,#1
cbnz x11,.L3a
ldr x13,[x10]
sbcs xzr,x13,xzr
b.hs .L2n
mov x10,x3
mov x15,x6
mov x11,x4
.L32:
ldr x13,[x10],#8
str x13,[x15],#8
sub x11,x11,#1
cbnz x11,.L32
.L2n:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
add sp,sp,#32
ret
//@end
//@seg modinv_gen_loop
seg_modinv_gen:
.L38:
mov x6,x1
mov x7,x2
mov x8,#0
.L3k:
ldr x9,[x6],#8
orr x8,x8,x9
sub x7,x7,#1
cbnz x7,.L3k
cbz x8,.L21
ldr x9,[x1]
tbnz x9,#0,.Lh
.L1k:
sub x7,x2,#1
mov x10,#0
.L2d:
ldr x9,[x1,x7,lsl #3]
lsr x11,x9,#1
orr x11,x11,x10
str x11,[x1,x7,lsl #3]
lsl x10,x9,#63
subs x7,x7,#1
b.pl .L2d
ldr x9,[x4]
mov x10,#0
tbz x9,#0,.L8
mov x6,x4
mov x7,x5
mov x8,x2
adds xzr,xzr,xzr
.L19:
ldr x9,[x6]
ldr x11,[x7],#8
adcs x9,x9,x11
str x9,[x6],#8
sub x8,x8,#1
cbnz x8,.L19
adc x10,xzr,xzr
lsl x10,x10,#63
.L8:
sub x7,x2,#1
.L1u:
ldr x9,[x4,x7,lsl #3]
lsr x11,x9,#1
orr x11,x11,x10
str x11,[x4,x7,lsl #3]
lsl x10,x9,#63
subs x7,x7,#1
b.pl .L1u
b .L38
.Lh:
sub x7,x2,#1
.L2w:
ldr x9,[x0,x7,lsl #3]
ldr x10,[x1,x7,lsl #3]
cmp x9,x10
b.ne .Ls
subs x7,x7,#1
b.pl .L2w
b .L21
.Ls:
b.lo .L11
mov x12,x0
mov x0,x1
mov x1,x12
mov x12,x3
mov x3,x4
mov x4,x12
.L11:
mov x6,x1
mov x7,x0
mov x8,x2
subs xzr,xzr,xzr
.L2f:
ldr x9,[x6]
ldr x10,[x7],#8
sbcs x11,x9,x10
str x11,[x6],#8
sub x8,x8,#1
cbnz x8,.L2f
mov x6,x4
mov x7,x3
mov x8,x2
subs xzr,xzr,xzr
.L1w:
ldr x9,[x6]
ldr x10,[x7],#8
sbcs x11,x9,x10
str x11,[x6],#8
sub x8,x8,#1
cbnz x8,.L1w
b.hs .L1k
mov x6,x4
mov x7,x5
mov x8,x2
adds xzr,xzr,xzr
.L1z:
ldr x9,[x6]
ldr x10,[x7],#8
adcs x11,x9,x10
str x11,[x6],#8
sub x8,x8,#1
cbnz x8,.L1z
b .L1k
.L21:
ret
//@end
//@seg list_p1
seg_list_p1:
.L42:
.rept 16
adds x0,x7,x20
sub x10,x0,x12
csel x0,x10,x0,mi
ldadd x22,xzr,[x0]
adds x1,x0,x20
sub x10,x1,x12
csel x1,x10,x1,mi
ldadd x22,xzr,[x1]
adds x2,x1,x20
sub x10,x2,x12
csel x2,x10,x2,mi
ldadd x22,xzr,[x2]
adds x3,x2,x20
sub x10,x3,x12
csel x3,x10,x3,mi
ldadd x22,xzr,[x3]
adds x4,x3,x20
sub x10,x4,x12
csel x4,x10,x4,mi
ldadd x22,xzr,[x4]
adds x5,x4,x20
sub x10,x5,x12
csel x5,x10,x5,mi
ldadd x22,xzr,[x5]
adds x6,x5,x20
sub x10,x6,x12
csel x6,x10,x6,mi
ldadd x22,xzr,[x6]
adds x7,x6,x20
sub x10,x7,x12
csel x7,x10,x7,mi
ldadd x22,xzr,[x7]
st64b x0,[x13]
add x13,x13,#64
.endr
cmp x13,x14
b.lo .L42
ret
//@end
//@seg list_b1_p2
seg_list_b1_p2:
.L44:
.rept 16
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
b.lo .L44
ret
//@end
//@seg bcast_ls64
seg_bcast_ls64:
.L40:
.rept 16
ld64b x0,[x19]
add x19,x19,#64
st64b x0,[x20]
add x20,x20,#64
.endr
cmp x19,x21
b.lo .L40
ret
//@end
//@seg b1_row_sec
seg_b1_row_sec:
mov x23,x30
.Lbrs:
ldp x15,x16,[x19],#16
add x15,x15,x24
add x16,x16,x24
blr x22
subs x21,x21,#1
b.ne .Lbrs
ret x23
//@end
//@seg list_b1c_zero_diff
list_b1c_zero_diff:
mov x8,#0
mov x9,#0
mov x10,#0
mov x11,#0
mov x12,#0
mov x13,#0
mov x14,#0
mov x15,#0
sub x2,x1,x0
cmp x2,#1024
b.lo .L1l
sub x2,x1,#1024
.L1q:
.rept 16
st64b x8,[x0]
add x0,x0,#64
.endr
cmp x0,x2
b.ls .L1q
.L1l:
cmp x0,x1
b.hs .L16
.L34:
st64b x8,[x0]
add x0,x0,#64
cmp x0,x1
b.lo .L34
.L16:
ret
//@end
//@seg list_p1_diff
list_p1_diff:
add x6,x0,x1,lsl #3
ldadd x4,xzr,[x6]
add x7,x1,x2
subs x8,x7,x3
b.hi .L1b
add x9,x0,x7,lsl #3
ldadd x5,xzr,[x9]
ret
.L1b:
add x9,x0,x3,lsl #3
ldadd x5,xzr,[x9]
ldadd x4,xzr,[x0]
add x9,x0,x8,lsl #3
ldadd x5,xzr,[x9]
ret
//@end
//@seg list_b1c_prefix_align
list_b1c_prefix_align:
.L15:
ldp x5,x6,[x0]
add x4,x4,x5
add x7,x3,x4
stp x3,x7,[x1],#16
add x8,x7,#56
and x8,x8,#-64
add x4,x4,x6
add x9,x8,x4
stp x8,x9,[x1],#16
stp x3,x8,[x0],#16
add x3,x9,#56
and x3,x3,#-64
cmp x0,x2
b.lo .L15
ret
//@end
//@seg list_b1_p2_contig
list_b1_p2_contig:
tst x19,#63
b.eq .Lc
.L1a:
cbz x21,.L1m
ldr x0,[x19]
ldr x8,[x20],#8
str x8,[x0],#8
str x0,[x19],#8
sub x21,x21,#1
tst x19,#63
b.ne .L1a
.Lc:
lsr x22,x21,#5
cbz x22,.L1i
.Li:
.rept 4
ld64b x0,[x19]
ldp x8,x9,[x20],#16
ldp x10,x11,[x20],#16
ldp x12,x13,[x20],#16
ldp x14,x15,[x20],#16
str x8,[x0],#8
str x9,[x1],#8
str x10,[x2],#8
str x11,[x3],#8
str x12,[x4],#8
str x13,[x5],#8
str x14,[x6],#8
str x15,[x7],#8
st64b x0,[x19]
add x19,x19,#64
.endr
subs x22,x22,#1
b.ne .Li
and x21,x21,#31
.L1i:
lsr x22,x21,#3
cbz x22,.L1y
.Lo:
ld64b x0,[x19]
ldp x8,x9,[x20],#16
ldp x10,x11,[x20],#16
ldp x12,x13,[x20],#16
ldp x14,x15,[x20],#16
str x8,[x0],#8
str x9,[x1],#8
str x10,[x2],#8
str x11,[x3],#8
str x12,[x4],#8
str x13,[x5],#8
str x14,[x6],#8
str x15,[x7],#8
st64b x0,[x19]
add x19,x19,#64
subs x22,x22,#1
b.ne .Lo
and x21,x21,#7
.L1y:
cbz x21,.L1m
.L17:
ldr x0,[x19]
ldr x8,[x20],#8
str x8,[x0],#8
str x0,[x19],#8
subs x21,x21,#1
b.ne .L17
.L1m:
ret
//@end
//@seg z6_spmv_ls64_2vec
z6_spmv_ls64_2vec_row6:
stp x19,x20,[sp,#-32]!
stp x29,x30,[sp,#16]
mov x19,x0
mov x20,x1
ldp x0,x1,[x19,#0]
mov x2,x20
bl z6_spmv_ls64_2vec
ldp x0,x1,[x19,#8]
add x2,x20,#80
bl z6_spmv_ls64_2vec
ldp x0,x1,[x19,#16]
add x2,x20,#160
bl z6_spmv_ls64_2vec
ldp x0,x1,[x19,#24]
add x2,x20,#240
bl z6_spmv_ls64_2vec
ldp x0,x1,[x19,#32]
add x2,x20,#320
bl z6_spmv_ls64_2vec
ldp x0,x1,[x19,#40]
add x2,x20,#400
bl z6_spmv_ls64_2vec
ldp x29,x30,[sp,#16]
ldp x19,x20,[sp],#32
ret
z6_spmv_ls64_2vec:
sub x3,x1,x0
cbz x3,.L18
stp x19,x20,[sp,#-112]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x2,[sp,#96]
mov x19,x0
mov x20,x1
ldp x23,x24,[x2,#0]
ldp x25,x26,[x2,#16]
ldp x27,x28,[x2,#32]
ldp x29,x30,[x2,#48]
ldp x16,x17,[x2,#64]
cmp x3,#80
b.lo .L1t
sub x21,x20,#80
.L2o:
.rept 2
ldr x22,[x19],#8
ld64b x8,[x22]
.rept 4
ldr x22,[x19],#8
ld64b x0,[x22]
adds x8,x8,x0
adcs x9,x9,x1
adcs x10,x10,x2
adcs x11,x11,x3
adds x12,x12,x4
adcs x13,x13,x5
adcs x14,x14,x6
adcs x15,x15,x7
.endr
adds x23,x23,x8
adcs x24,x24,x9
adcs x25,x25,x10
adcs x26,x26,x11
adc x16,x16,xzr
adds x27,x27,x12
adcs x28,x28,x13
adcs x29,x29,x14
adcs x30,x30,x15
adc x17,x17,xzr
.endr
cmp x19,x21
b.ls .L2o
.L1t:
sub x21,x20,x19
cmp x21,#40
b.lo .L1g
ldr x22,[x19],#8
ld64b x8,[x22]
.rept 4
ldr x22,[x19],#8
ld64b x0,[x22]
adds x8,x8,x0
adcs x9,x9,x1
adcs x10,x10,x2
adcs x11,x11,x3
adds x12,x12,x4
adcs x13,x13,x5
adcs x14,x14,x6
adcs x15,x15,x7
.endr
adds x23,x23,x8
adcs x24,x24,x9
adcs x25,x25,x10
adcs x26,x26,x11
adc x16,x16,xzr
adds x27,x27,x12
adcs x28,x28,x13
adcs x29,x29,x14
adcs x30,x30,x15
adc x17,x17,xzr
.L1g:
cmp x19,x20
b.hs .L1h
ldr x22,[x19],#8
ld64b x8,[x22]
.L36:
cmp x19,x20
b.hs .L1r
ldr x22,[x19],#8
ld64b x0,[x22]
adds x8,x8,x0
adcs x9,x9,x1
adcs x10,x10,x2
adcs x11,x11,x3
adds x12,x12,x4
adcs x13,x13,x5
adcs x14,x14,x6
adcs x15,x15,x7
b .L36
.L1r:
adds x23,x23,x8
adcs x24,x24,x9
adcs x25,x25,x10
adcs x26,x26,x11
adc x16,x16,xzr
adds x27,x27,x12
adcs x28,x28,x13
adcs x29,x29,x14
adcs x30,x30,x15
adc x17,x17,xzr
.L1h:
ldr x2,[sp,#96]
stp x23,x24,[x2,#0]
stp x25,x26,[x2,#16]
stp x27,x28,[x2,#32]
stp x29,x30,[x2,#48]
stp x16,x17,[x2,#64]
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#112
.L18:
ret
//@end
//@seg emit8_lazy_flush_ls64
emit8_lazy_flush_ls64:
stp x29,x30,[sp,#-16]!
.L14:
ld64b x0,[x23]
add x23,x23,#64
orr x8,x0,x1
orr x9,x2,x3
orr x10,x4,x5
orr x11,x6,x7
orr x8,x8,x9
orr x10,x10,x11
orr x8,x8,x10
tst x8,x15
b.ne .Ly
.Lt:
cmp x23,x24
b.lo .L14
ldp x29,x30,[sp],#16
ret
.Ly:
stp x19,x20,[sp,#-32]!
stp x25,x28,[sp,#16]
sub x25,x23,#64
mov x17,#8
.L28:
ldr x14,[x25],#8
tst x14,x15
b.eq .Lj
and x16,x14,x22
add x28,x16,#64
sub x11,x14,x28
str x28,[x25,#-8]
ldur x14,[x28,#-40]
stp x15,x17,[sp,#-16]!
bl e8_sync_apply
ldp x15,x17,[sp],#16
.Lj:
subs x17,x17,#1
b.ne .L28
ldp x25,x28,[sp,#16]
ldp x19,x20,[sp],#32
b .Lt
//@end
//@seg stage1_barrett59_g
stage1_barrett59_g:
ldp x1,x2,[x0,#0]
ldp x3,x4,[x0,#16]
mov x16,x8
mov x17,#0
mul x5,x9,x1
umulh x6,x9,x1
adds x16,x16,x5
adc x17,x17,x6
mul x5,x10,x2
umulh x6,x10,x2
adds x16,x16,x5
adc x17,x17,x6
mul x5,x11,x3
umulh x6,x11,x3
adds x16,x16,x5
adc x17,x17,x6
mul x5,x12,x4
umulh x6,x12,x4
adds x16,x16,x5
adc x17,x17,x6
ldp x2,x3,[x0,#32]
ldp x4,x5,[x0,#48]
mul x6,x13,x2
umulh x7,x13,x2
adds x16,x16,x6
adc x17,x17,x7
mul x6,x14,x3
umulh x7,x14,x3
adds x16,x16,x6
adc x17,x17,x7
mul x6,x15,x4
umulh x7,x15,x4
adds x16,x16,x6
adc x17,x17,x7
mul x6,x17,x1
umulh x7,x17,x1
adds x16,x16,x6
adc x17,x7,xzr
ldr x4,[x0,#64]
extr x6,x17,x16,#52
umulh x7,x6,x4
msub x0,x7,x5,x16
subs x6,x0,x5
csel x0,x6,x0,hs
subs x6,x0,x5
csel x0,x6,x0,hs
ret
//@end
//@seg stage1_gm_check_g
stage1_gm_check_g:
mov x3,#0
mov x4,#1
.L2q:
ldp x5,x6,[x1],#16
mul x7,x0,x5
cmp x7,x6
b.hi .L2p
orr x3,x3,x4
.L2p:
lsl x4,x4,#1
cmp x1,x2
b.lo .L2q
mov x0,x3
ret
//@end
//@seg stage1_hensel_div8
stage1_hensel_div8:
mov x17,#1
mov x5,#0
mov x9,#8
.L2y:
ldr x6,[x0],#8
subs x6,x6,x5
csel x7,xzr,x17,hs
mul x4,x6,x3
umulh x5,x4,x2
add x5,x5,x7
str x4,[x1],#8
subs x9,x9,#1
b.ne .L2y
cbnz x5,.L2s
sub x0,x0,#64
sub x1,x1,#64
ld64b x8,[x1]
st64b x8,[x0]
mov x0,#0
ret
.L2s:
mov x0,x5
ret
//@end
//@seg stage1_bitlen_gate_g
stage1_bitlen_gate_g:
sub x1,x1,x2
add x6,x0,#56
mov x2,#511
.L39:
ldr x15,[x6],#-8
cbnz x15,.L3h
sub x2,x2,#64
cmp x6,x0
b.hs .L39
.L3h:
clz x3,x15
sub x2,x2,x3
mov x6,x0
mov x4,#0
.L2x:
ldr x8,[x6],#8
cbnz x8,.L3p
add x4,x4,#64
b .L2x
.L3p:
rbit x5,x8
clz x5,x5
add x4,x4,x5
sub x2,x2,x4
cmp x2,#60
b.ls .L2m
sub x2,x2,#60
add x3,x2,x2,lsl #2
add x3,x3,x2,lsl #3
add x4,x1,x1,lsl #2
lsl x4,x4,#3
cmp x3,x4
b.ls .L2m
mov x0,#0
ret
.L2m:
mov x0,#1
ret
//@end
//@seg bareiss2_recip
bareiss2_recip:
ldp x2,x3,[x0]
stp x2,x3,[x1,#32]
cbnz x3,.Lbr0
clz x4,x2
lsl x3,x2,x4
mov x2,#0
add x4,x4,#64
b .Lbr1
.Lbr0:
clz x4,x3
cbz x4,.Lbr1
mov x5,#64
sub x5,x5,x4
lsl x3,x3,x4
lsr x6,x2,x5
orr x3,x3,x6
lsl x2,x2,x4
.Lbr1:
stp x2,x3,[x1]
str x4,[x1,#24]
adds x5,x3,#1
b.cs .Lbr2
lsr x6,x5,#32
mvn x7,xzr
sub x7,x7,x6,lsl #32
udiv x8,x7,x6
subs x8,x8,#4
csel x8,xzr,x8,lo
lsl x9,x8,#32
mul x6,x9,x5
umulh x7,x9,x5
add x7,x7,x5
subs x6,xzr,x6
sbc x7,xzr,x7
umulh x8,x7,x9
add x9,x9,x7
add x9,x9,x8
mul x6,x9,x5
umulh x7,x9,x5
add x7,x7,x5
subs x6,xzr,x6
sbc x7,xzr,x7
umulh x8,x7,x9
add x9,x9,x7
add x9,x9,x8
str x9,[x1,#16]
ret
.Lbr2:
str xzr,[x1,#16]
ret
//@end
//@seg bareiss2_div32_rec
bareiss2_div32_rec:
stp x19,x20,[sp,#-32]!
stp x21,x22,[sp,#16]
ldr x3,[x0]
ldr x4,[x0,#8]
ldr x5,[x0,#16]
ldp x6,x7,[x1,#32]
asr x19,x5,#63
cbz x19,.Lbd0
mvn x3,x3
mvn x4,x4
mvn x5,x5
adds x3,x3,#1
adcs x4,x4,xzr
adc x5,x5,xzr
.Lbd0:
cbnz x5,.Lbd1
adds x8,x3,x3
adcs x9,x4,x4
b.cs .Lbd1
subs xzr,x6,x8
sbcs xzr,x7,x9
b.lo .Lbd1
stp xzr,xzr,[x2]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#32
ret
.Lbd1:
lsr x8,x6,#1
orr x8,x8,x7,lsl #63
lsr x9,x7,#1
adds x3,x3,x8
adcs x4,x4,x9
adc x5,x5,xzr
ldp x6,x7,[x1]
ldp x20,x11,[x1,#16]
cmp x11,#64
b.lo .Lbd2
sub x11,x11,#64
mov x10,x5
mov x5,x4
mov x4,x3
mov x3,#0
cbz x11,.Lbd3
mov x12,#64
sub x12,x12,x11
lsl x10,x10,x11
lsr x13,x5,x12
orr x10,x10,x13
lsl x5,x5,x11
lsr x13,x4,x12
orr x5,x5,x13
lsl x4,x4,x11
b .Lbd3
.Lbd2:
mov x10,#0
cbz x11,.Lbd3
mov x12,#64
sub x12,x12,x11
lsr x10,x5,x12
lsl x5,x5,x11
lsr x13,x4,x12
orr x5,x5,x13
lsl x4,x4,x11
lsr x13,x3,x12
orr x4,x4,x13
lsl x3,x3,x11
.Lbd3:
umulh x22,x10,x20
add x22,x22,x10
mul x11,x22,x6
umulh x12,x22,x6
mul x13,x22,x7
umulh x14,x22,x7
adds x12,x12,x13
adc x14,x14,xzr
subs x4,x4,x11
sbcs x5,x5,x12
sbc x10,x10,x14
.Lbd4:
cbnz x10,.Lbd5
subs x11,x4,x6
sbcs x12,x5,x7
b.lo .Lbd6
mov x4,x11
mov x5,x12
add x22,x22,#1
b .Lbd4
.Lbd5:
subs x4,x4,x6
sbcs x5,x5,x7
sbc x10,x10,xzr
add x22,x22,#1
b .Lbd4
.Lbd6:
umulh x21,x5,x20
add x21,x21,x5
mul x11,x21,x6
umulh x12,x21,x6
mul x13,x21,x7
umulh x14,x21,x7
adds x12,x12,x13
adc x14,x14,xzr
subs x3,x3,x11
sbcs x4,x4,x12
sbc x5,x5,x14
.Lbd7:
cbnz x5,.Lbd8
subs x11,x3,x6
sbcs x12,x4,x7
b.lo .Lbd9
mov x3,x11
mov x4,x12
add x21,x21,#1
b .Lbd7
.Lbd8:
subs x3,x3,x6
sbcs x4,x4,x7
sbc x5,x5,xzr
add x21,x21,#1
b .Lbd7
.Lbd9:
cbz x19,.Lbda
mvn x21,x21
mvn x22,x22
adds x21,x21,#1
adc x22,x22,xzr
.Lbda:
stp x21,x22,[x2]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#32
ret
//@end
