.arch armv8.7-a+ls64
.text
.macro Zz s
.size \s,.-\s
.endm
.macro Zm d,a,b
mul x\d,\a,x\b
.endm
.macro Zu d,a,b
umulh x\d,\a,x\b
.endm
.macro Za d,a,b
adds \d,\a,\b
.endm
.macro Zc d,a,b
adcs \d,\a,\b
.endm
.macro Zd d,a,b
adc \d,\a,\b
.endm
.macro Zl a,b,c,o
ldp x\a,x\b,[x\c,#\o]
.endm
.macro _F z0
.p2align 4
.globl \z0
.type \z0,%function
\z0:
.endm
.macro _G z0
.globl \z0
.type \z0,%function
\z0:
.endm
.macro GA vr,breg,boff,mreg=x11
sub x10,x10,\vr
ldp x12,x13,[\breg,#\boff]
smulh x14,x10,x13
Zm 10,x10,12
msub x10,x14,\mreg,x10
.endm
.macro G8 vr,dst,breg,boff,mreg=x11
add x10,x10,\mreg,lsl #1
sub x10,x10,\vr
ldp x12,x13,[\breg,#\boff]
Zu 14,x10,13
Zm 10,x10,12
msub x10,x14,\mreg,x10
subs x14,x10,\mreg
csel \dst,x14,x10,hs
.endm
.macro G9 a0,a1,a2,a3,z3=0
Zl 10,11,4,64
Zm 12,x7,11
Zm 13,x8,10
Za x12,x12,x13
Zu 13,x7,11
Zu 14,x8,10
Zc x13,x13,x14
Zu 14,x8,11
Zd x14,x14,xzr
Zu 15,x7,10
Za x12,x12,x15
Zm 15,x8,11
Zc x13,x13,x15
Zd x14,x14,xzr
Zm 15,x7,10
Za \a0,\a0,x15
Zc \a1,\a1,x12
Zc \a2,\a2,x13
.if \z3
Zd \a3,x14,xzr
.else
Zd \a3,\a3,x14
.endif
.endm
.macro GB a0,a1,a2,a3,a4,z4=0
Zl 10,11,4,80
Zl 13,14,4,96
Zm 12,x9,10
Zm 15,x9,11
Zm 16,x9,13
Zm 17,x9,14
Za \a0,\a0,x12
Zc \a1,\a1,x15
Zc \a2,\a2,x16
Zc \a3,\a3,x17
.if \z4
Zd \a4,xzr,xzr
.else
Zd \a4,\a4,xzr
.endif
Zu 12,x9,10
Zu 15,x9,11
Zu 16,x9,13
Zu 17,x9,14
Za \a1,\a1,x12
Zc \a2,\a2,x15
Zc \a3,\a3,x16
Zd \a4,\a4,x17
.endm
.macro GD a0,a1,a2,a3,a4,a5,z4=0
Zl 10,11,4,80
Zl 13,14,4,96
Zm 12,x7,10
Zm 15,x7,11
Zm 16,x7,13
Zm 17,x7,14
Za \a0,\a0,x12
Zc \a1,\a1,x15
Zc \a2,\a2,x16
Zc \a3,\a3,x17
.if \z4
Zd \a4,xzr,xzr
.else
Zd \a4,\a4,xzr
.endif
Zu 12,x7,10
Zu 15,x7,11
Zu 16,x7,13
Zu 17,x7,14
Za \a1,\a1,x12
Zc \a2,\a2,x15
Zc \a3,\a3,x16
Zc \a4,\a4,x17
Zd \a5,xzr,xzr
Zm 12,x8,10
Zm 15,x8,11
Zm 16,x8,13
Zm 17,x8,14
Za \a1,\a1,x12
Zc \a2,\a2,x15
Zc \a3,\a3,x16
Zc \a4,\a4,x17
Zd \a5,\a5,xzr
Zu 12,x8,10
Zu 15,x8,11
Zu 16,x8,13
Zu 17,x8,14
Za \a2,\a2,x12
Zc \a3,\a3,x15
Zc \a4,\a4,x16
Zd \a5,\a5,x17
.endm
.macro G4 a0,a1,a2,a3,a4,a5,a6,z6=0
Zl 10,11,4,80
Zl 13,14,4,96
Zm 12,x7,10
Zm 15,x7,11
Zm 16,x7,13
Zm 17,x7,14
Za \a0,\a0,x12
Zc \a1,\a1,x15
Zc \a2,\a2,x16
Zc \a3,\a3,x17
Zc \a4,\a4,xzr
Zc \a5,\a5,xzr
.if \z6
Zd \a6,xzr,xzr
.else
Zd \a6,\a6,xzr
.endif
Zu 12,x7,10
Zu 15,x7,11
Zu 16,x7,13
Zu 17,x7,14
Za \a1,\a1,x12
Zc \a2,\a2,x15
Zc \a3,\a3,x16
Zc \a4,\a4,x17
Zc \a5,\a5,xzr
Zd \a6,\a6,xzr
Zm 12,x8,10
Zm 15,x8,11
Zm 16,x8,13
Zm 17,x8,14
Za \a1,\a1,x12
Zc \a2,\a2,x15
Zc \a3,\a3,x16
Zc \a4,\a4,x17
Zc \a5,\a5,xzr
Zd \a6,\a6,xzr
Zu 12,x8,10
Zu 15,x8,11
Zu 16,x8,13
Zu 17,x8,14
Za \a2,\a2,x12
Zc \a3,\a3,x15
Zc \a4,\a4,x16
Zc \a5,\a5,x17
Zd \a6,\a6,xzr
.endm
.macro GC a0,a1,a2,a3,a4,a5,a6,z6=0
Zl 10,11,4,112
Zl 13,14,4,128
Zm 12,x9,10
Zm 15,x9,11
Zm 16,x9,13
Zm 17,x9,14
Za \a0,\a0,x12
Zc \a1,\a1,x15
Zc \a2,\a2,x16
Zc \a3,\a3,x17
Zu 12,x9,10
Zu 15,x9,11
Zu 16,x9,13
Zu 17,x9,14
Zl 10,11,4,144
Zm 13,x9,10
Zm 14,x9,11
Zc \a4,\a4,x13
Zc \a5,\a5,x14
.if \z6
Zd \a6,xzr,xzr
.else
Zd \a6,\a6,xzr
.endif
Zu 13,x9,10
Zu 14,x9,11
Za \a1,\a1,x12
Zc \a2,\a2,x15
Zc \a3,\a3,x16
Zc \a4,\a4,x17
Zc \a5,\a5,x13
Zd \a6,\a6,x14
.endm
.macro GE a0,a1,a2,a3,a4,a5,a6,a7,z6=0
Zl 10,11,4,112
Zl 12,13,4,128
Zl 14,15,4,144
Zm 16,x7,10
Za \a0,\a0,x16
Zm 16,x7,11
Zc \a1,\a1,x16
Zm 16,x7,12
Zc \a2,\a2,x16
Zm 16,x7,13
Zc \a3,\a3,x16
Zm 16,x7,14
Zc \a4,\a4,x16
Zm 16,x7,15
Zc \a5,\a5,x16
.if \z6
Zd \a6,xzr,xzr
.else
Zd \a6,\a6,xzr
.endif
Zu 16,x7,10
Za \a1,\a1,x16
Zu 16,x7,11
Zc \a2,\a2,x16
Zu 16,x7,12
Zc \a3,\a3,x16
Zu 16,x7,13
Zc \a4,\a4,x16
Zu 16,x7,14
Zc \a5,\a5,x16
Zu 16,x7,15
Zc \a6,\a6,x16
Zd \a7,xzr,xzr
Zm 16,x8,10
Za \a1,\a1,x16
Zm 16,x8,11
Zc \a2,\a2,x16
Zm 16,x8,12
Zc \a3,\a3,x16
Zm 16,x8,13
Zc \a4,\a4,x16
Zm 16,x8,14
Zc \a5,\a5,x16
Zm 16,x8,15
Zc \a6,\a6,x16
Zd \a7,\a7,xzr
Zu 16,x8,10
Za \a2,\a2,x16
Zu 16,x8,11
Zc \a3,\a3,x16
Zu 16,x8,12
Zc \a4,\a4,x16
Zu 16,x8,13
Zc \a5,\a5,x16
Zu 16,x8,14
Zc \a6,\a6,x16
Zu 16,x8,15
Zd \a7,\a7,x16
.endm
.macro G5 p0,p1,p2,p3,p4,m0,has_m2=0
ldr x9,[\p0],#8
and x10,\m0,x9,asr #63
add x9,x9,x10
subs x10,x9,\m0
csel x19,x10,x9,hs
.if \has_m2
ldr x11,[x4,#8]
ldr x10,[\p1],#8
G8 x19,x20,x4,160
ldr x10,[\p2],#8
GA x19,x4,176,x30
G8 x20,x21,x4,192,x30
.else
Zl 11,7,4,8
ldr x10,[\p1],#8
G8 x19,x20,x4,160,x11
ldr x10,[\p2],#8
GA x19,x4,176,x7
G8 x20,x21,x4,192,x7
.endif
Zl 11,16,4,24
ldr x10,[\p3],#8
GA x19,x4,208,x11
GA x20,x4,224,x11
G8 x21,x22,x4,240,x11
ldr x10,[\p4],#8
GA x19,x4,256,x16
GA x20,x4,272,x16
GA x21,x4,288,x16
G8 x22,x23,x4,304,x16
.endm
.macro G7 mp
Zl 7,16,4,0
ldr x9,[x2,x6,lsl #3]
and x10,x7,x9,asr #63
add x9,x9,x10
subs x10,x9,x7
csel x19,x10,x9,hs
ldr x10,[x3,x6,lsl #3]
G8 x19,x20,x4,160,x16
Zl 8,16,4,16
ldr x10,[x30,x6,lsl #3]
GA x19,x4,176,x8
G8 x20,x21,x4,192,x8
Zl 10,15,0,24
ldr x10,[x10,x6,lsl #3]
GA x19,x4,208,x16
GA x20,x4,224,x16
G8 x21,x22,x4,240,x16
Zl 9,16,4,32
ldr x10,[x15,x6,lsl #3]
GA x19,x4,256,x9
GA x20,x4,272,x9
GA x21,x4,288,x9
G8 x22,x23,x4,304,x9
Zl 10,15,0,40
ldr x10,[x10,x6,lsl #3]
GA x19,x4,320,x16
GA x20,x4,336,x16
GA x21,x4,352,x16
GA x22,x4,368,x16
G8 x23,x24,x4,384,x16
.if \mp == 7
ldr x11,[x4,#48]
.else
Zl 11,16,4,48
.endif
ldr x10,[x15,x6,lsl #3]
GA x19,x4,400,x11
GA x20,x4,416,x11
GA x21,x4,432,x11
GA x22,x4,448,x11
GA x23,x4,464,x11
G8 x24,x25,x4,480,x11
.if \mp >= 8
add x17,x4,#496
ldr x10,[x0,#56]
ldr x10,[x10,x6,lsl #3]
GA x19,x17,0,x16
GA x20,x17,16,x16
GA x21,x17,32,x16
GA x22,x17,48,x16
GA x23,x17,64,x16
GA x24,x17,80,x16
G8 x25,x26,x17,96,x16
.endif
.endm
.macro Ck p0,p1,p2,p3,p4
smulh x\p0,x\p1,x\p2
mul x\p1,x\p1,x\p3
msub x\p1,x\p0,x\p4,x\p1
.endm
.macro I p0,p1,p2
umulh x\p0,x\p1,x\p2
.endm
.macro AE p0,p1,p2
sub x\p0,x\p0,x\p1
add x\p1,x\p0,x\p1,lsl #\p2
.endm
.macro h p0,p1,p2,p3,p4,p5
ldr x\p0,[x\p1,x\p2,lsl #\p3]
ldr x\p4,[x\p5,x\p2,lsl #\p3]
.endm
.macro p p0,p1,p2,p3,p4,p5
lsr x\p0,x\p1,x\p2
lsl x\p3,x\p4,x\p5
orr x\p0,x\p0,x\p3
.endm
.macro CN p0,p1,p2
msub x\p0,x\p1,x\p2,x\p0
.endm
.macro D p0,p1,p2
stp x\p0,x\p1,[sp,#\p2]
.endm
.macro E p0,p1,p2
ldp x\p0,x\p1,[sp,#\p2]
.endm
.macro G p0,p1
add x\p0,x\p0,x\p1
.endm
.macro A p0,p1
mov x\p0,x\p1
.endm
.macro Kp
lsl x16,x15,x14
orr x13,x13,x16
G 14,10
cmp x14,#64
b.lo 3f
str x13,[x5],#8
sub x14,x14,#64
sub x16,x10,x14
.endm
.macro N p0,p1,p2
mul x\p0,x\p1,x\p2
.endm
.macro F p0,p1,p2,p3
ldp x\p0,x\p1,[x\p2,#\p3]
.endm
.macro Kq
mul x14,x26,x14
mul x15,x27,x15
msub x0,x0,x19,x8
msub x1,x1,x19,x9
msub x2,x2,x19,x10
msub x3,x3,x19,x11
msub x4,x4,x19,x12
msub x5,x5,x19,x13
msub x6,x6,x19,x14
msub x7,x7,x19,x15
.endm
.macro CU p0,p1,p2,p3,p4
I \p0,\p1,\p2
mul x\p1,x\p1,x\p3
CN \p1,\p0,\p4
.endm
.macro Kr
CU 16,2,22,10,28
CU 16,3,23,11,28
CU 16,4,24,12,28
CU 16,5,25,13,28
CU 16,6,26,14,28
CU 16,7,27,15,28
st64b x0,[x17]
add x17,x17,#64
add x19,x19,#64
add x29,x29,#64
.endm
.macro EC
ccmp x0,x1,#0,ls
b.hs 9f
sub x1,x1,x0
cmp x14,#16
ccmp x1,#16,#0,eq
b.eq 8f
.endm
.macro V p0,p1
adcs x\p0,x\p0,x\p1
.endm
.macro K p0,p1
staddb w\p0,[x\p1]
.endm
.macro Fm
ld64b x0,[x17]
smulh x0,x20,x0
smulh x1,x21,x1
smulh x2,x22,x2
smulh x3,x23,x3
smulh x4,x24,x4
smulh x5,x25,x5
smulh x6,x26,x6
smulh x7,x27,x7
ld64b x8,[x16]
.endm
.macro H p0,p1
add x\p0,x\p0,#\p1
.endm
.macro C6 p0,p1,p2,p3,p4,p5
I \p0,\p1,\p2
madd x\p3,x\p1,x\p4,x\p3
G \p5,\p0
.endm
.macro s p0,p1,p2,p3,p4,p5,p6,p7
I \p0,\p1,\p2
add x\p3,x\p0,x\p3,lsr #\p4
madd x\p5,x\p1,x\p6,x\p7
.endm
.macro EZ p0,p1,p2,p3,p4,p5
smulh x\p0,x\p1,x\p2
N \p3,\p1,\p4
CN \p3,\p0,\p5
.endm
.macro Ax p0,p1,p2,p3,p4,p5
adds x\p0,x\p1,x\p2
asr x\p3,x\p2,#\p4
adc x\p2,x\p5,x\p3
.endm
.macro Q p0,p1,p2,p3
N \p0,\p1,\p2
I \p3,\p1,\p2
.endm
.macro Fn
cbz x14,1f
neg x16,x14
lsl x15,x19,x14
orr x13,x13,x15
p 17,19,16,15,20,14
stp x13,x17,[x5],#16
.endm
.macro k p0,p1
adds x\p0,x\p0,x\p1
.endm
.macro J p0,p1
ldr x\p0,[sp,#\p1]
.endm
.macro Ag
AE 0,8,1
AE 1,9,1
AE 2,10,1
AE 3,11,1
AE 4,12,1
AE 5,13,1
AE 6,14,1
AE 7,15,1
.endm
.macro C7 p0,p1,p2,p3,p4,p5
Ck \p0,\p1,\p2,\p3,\p4
Ck \p0,\p5,\p2,\p3,\p4
.endm
.macro Fp
mul x8,x20,x8
mul x9,x21,x9
mul x10,x22,x10
mul x11,x23,x11
mul x12,x24,x12
mul x13,x25,x13
Kq
st64b x0,[x28]
.endm
.macro W p0,p1
sub x\p0,x\p0,x\p1
.endm
.macro C8 p0,p1,p2,p3,p4,p5
Q \p0,\p1,\p2,\p3
subs x\p4,x\p4,x\p0
sbc x\p5,x\p5,x\p3
.endm
.macro Fq
D 19,20,16
D 21,22,32
D 23,24,48
D 25,26,64
D 27,28,80
.endm
.macro Ey
E 27,28,80
E 25,26,64
E 23,24,48
E 21,22,32
E 19,20,16
.endm
.macro O p0,p1
subs x\p0,x\p0,#\p1
.endm
.macro M p0,p1
ld64b x\p0,[x\p1]
.endm
.macro Kt
mul x16,x16,x30
smulh x17,x16,x19
.endm
.macro C9 p0,p1,p2,p3
CN \p0,\p1,\p2
I \p1,\p0,\p3
CN \p0,\p1,\p2
.endm
.macro Ku
I 13,7,11
I 14,8,10
V 13,14
I 14,8,11
adc x14,x14,xzr
I 15,7,10
k 12,15
N 15,8,11
V 13,15
adc x14,x14,xzr
.endm
.macro L p0,p1
str x\p0,[sp,#\p1]
.endm
.macro Ea
Ax 21,13,16,22,63,3
F 12,17,15,24
F 11,13,9,24
Q 1,11,6,3
C8 7,12,2,19,1,3
Ax 22,1,14,24,63,3
Q 1,12,5,3
C8 7,11,4,19,1,3
Ax 23,1,16,24,63,3
stp x20,x22,[x9,#16]
.endm
.macro Kw
cbz x1,.Lb
sub sp,sp,#192
D 29,30,160
add x29,sp,#160
D 27,28,80
D 19,20,96
D 21,22,112
D 23,24,128
D 25,26,144
A 4,2
.endm
.macro CA p0,p1,p2,p3
CN \p0,\p1,\p2
subs x\p1,x\p0,x\p3
csel x\p0,x\p1,x\p0,hs
.endm
.macro Cn
ldp x9,x14,[x9]
G 9,30
K 10,9
G 14,30
K 10,14
ldp x0,x1,[x0]
G 0,30
K 10,0
G 1,30
K 10,1
.endm
.macro Cp
cbz x14,1f
lsl x15,x19,x14
orr x13,x13,x15
str x13,[x5],#8
neg x15,x14
lsr x13,x19,x15
.endm
.macro Ak
stp x19,x20,[x5],#16
str x21,[x5],#8
.endm
.macro Cq
F 10,11,4,64
N 12,7,11
N 13,8,10
k 12,13
Ku
N 15,7,10
k 19,15
V 20,12
V 21,13
V 22,14
.endm
.macro CP
M 0,17
M 8,19
M 20,29
CU 16,0,20,8,28
CU 16,1,21,9,28
Kr
.endm
.macro Cr
Q 11,20,7,12
k 19,11
adc x20,x12,xzr
Q 11,22,8,12
adds x7,x21,x11
adc x8,x12,xzr
.endm
.macro Ct
C7 16,8,29,28,19,9
C7 16,10,29,28,19,11
C7 16,12,29,28,19,13
C7 16,14,29,28,19,15
.endm
.macro AF p0,p1,p2,p3,p4
ldp x\p0,x\p1,[x\p0,#\p2]
ldp x\p3,x\p4,[x\p3,#\p2]
.endm
.macro Ca
ldp x9,x14,[x9]
K 10,9
K 10,14
ldp x0,x1,[x0]
K 10,0
K 10,1
.endm
.macro AX p0,p1,p2,p3,p4,p5,p6
h \p0,\p1,\p2,\p3,\p4,\p5
ccmp x\p0,x\p4,#\p6,hs
.endm
.macro x p0,p1,p2,p3
add x\p0,x\p1,x\p2,lsl #\p3
.endm
.macro R p0,p1,p2
ldr x\p0,[x\p1],#\p2
.endm
.macro EE
Q 13,17,6,3
C8 7,1,2,19,13,3
Ax 20,13,14,22,63,3
Q 13,1,5,3
C8 7,17,4,19,13,3
.endm
.macro Ec
mov x12,#64
W 12,10
ldp x13,x14,[x11]
.endm
.macro T p0,p1
st64b x\p0,[x\p1]
.endm
.macro EF
C7 16,0,29,28,19,1
C7 16,2,29,28,19,3
C7 16,4,29,28,19,5
C7 16,6,29,28,19,7
.endm
.macro Ez
Q 1,13,6,3
C8 7,17,2,19,1,3
Ax 20,1,14,22,63,3
Q 1,17,5,3
C8 7,13,4,19,1,3
Ax 21,1,16,22,63,3
.endm
.macro Ed
ldp x9,x14,[x9]
G 9,24
K 10,9
G 14,24
K 10,14
ldp x0,x1,[x0]
G 0,24
K 10,0
G 1,24
K 10,1
.endm
.macro Kx p0,p1,p2,p3
N \p0,\p1,\p2
smulh x\p3,x\p1,x\p2
Kt
.endm
.macro F0
Q 16,15,10,17
k 14,16
adc x15,x17,xzr
extr x16,x15,x14,#58
I 17,16,13
CN 14,17,9
W 14,9
R 16,7,8
str x14,[x16,x20,lsl #3]
O 8,1
.endm
.macro AY p0
subs x\p0,x\p0,x9
.endm
.macro EG
Fn
p 13,20,16,15,21,14
str x13,[x5],#8
lsr x13,x21,x16
b 2f
.endm
.macro AZ p0,p1,p2,p3,p4,p5,p6,p7,p8
G \p0,\p1
madd x\p2,x\p3,x\p4,x\p5
C6 \p1,\p6,\p7,\p2,\p8,\p0
.endm
.macro Aq p0,p1,p2
stp x\p0,x\p1,[sp,#\p2]!
.endm
.macro Ky
Kp
lsr x13,x15,x16
.endm
.macro t p0,p1,p2
stp x\p0,x\p1,[x\p2],#16
.endm
.macro j p0,p1,p2,p3,p4,p5,p6,p7
F \p0,\p1,\p2,\p3
EZ \p4,\p5,\p1,\p6,\p0,\p7
.endm
.macro Cu
mov x11,#1
lsl x11,x11,x10
sub x11,x11,#1
.endm
.macro g p0,p1,p2
add x\p0,x\p1,x\p2
.endm
.macro F1
adc x16,x16,xzr
Q 11,24,9,12
adds x7,x23,x11
adc x8,x12,xzr
A 23,16
GD x19,x20,x21,x22,x23,x24
.endm
.macro m p0,p1,p2
ldr x\p0,[x\p1,#\p2]
.endm
.macro y p0,p1,p2,p3,p4,p5,p6,p7
p \p0,\p1,\p2,\p3,\p4,\p5
p \p6,\p4,\p2,\p3,\p7,\p5
.endm
.macro Ee
neg x29,x19
h 9,2,19,3,14,3
AY 14
h 0,8,29,3,1,11
EC
adr x12,9f
.endm
.macro C p0,p1
cbz x\p0,\p1
.endm
.macro F2
G 19,23
G 20,23
G 21,23
J 0,96
stp x19,x20,[x0]
str x21,[x0,#16]
Ey
ldp x29,x30,[sp],#112
.endm
.macro Kz
GA x19,x4,256,x9
GA x20,x4,272,x9
GA x21,x4,288,x9
G8 x22,x23,x4,304,x9
R 10,0,8
GA x19,x4,320,x16
GA x20,x4,336,x16
GA x21,x4,352,x16
GA x22,x4,368,x16
G8 x23,x24,x4,384,x16
.endm
.macro d p0,p1
O \p0,1
b.ne \p1
.endm
.macro n p0,p1,p2
ldp x\p0,x\p1,[x\p2]
.endm
.macro Ef
h 9,28,21,3,14,13
AY 14
h 0,27,29,3,1,25
EC
adr x12,9f
b .L4
.endm
.macro M1
s 17,9,22,16,56,0,21,8
CA 0,16,19,23
I 16,10,20
s 17,11,22,16,56,1,21,10
CA 1,16,19,23
I 16,12,20
s 17,13,22,16,56,2,21,12
CA 2,16,19,23
I 16,14,20
s 17,15,22,16,56,3,21,14
.endm
.macro Fr
s 17,9,22,16,56,4,21,8
CA 4,16,19,23
I 16,10,20
s 17,11,22,16,56,5,21,10
CA 5,16,19,23
I 16,12,20
s 17,13,22,16,56,6,21,12
CA 6,16,19,23
I 16,14,20
s 17,15,22,16,56,7,21,14
.endm
.macro l p0,p1,p2
str x\p0,[x\p1],#\p2
.endm
.macro Ft
h 0,8,19,3,1,11
subs x13,x1,x0
h 2,24,29,3,3,25
ccmp x2,x3,#0,ls
neg x29,x20
AX 4,8,20,3,5,11,0
AX 6,24,29,3,7,25,0
neg x29,x21
AX 9,8,21,3,14,11,0
AX 15,24,29,3,16,25,0
.endm
.macro Fu
add w10,w8,w3
sub w8,w8,w14
H 10,1
sub w11,w8,w1
add x8,x9,#1
and x10,x10,#0x1fffffffe
H 11,1
and x9,x8,#0x1fffffffe
add x10,x10,w14,uxtw
and x11,x11,#0x1fffffffe
.endm
.macro M2
G8 x19,x20,x4,160,x16
F 8,16,4,16
R 10,2,8
GA x19,x4,176,x8
G8 x20,x21,x4,192,x8
R 10,3,8
GA x19,x4,208,x16
GA x20,x4,224,x16
G8 x21,x22,x4,240,x16
F 9,16,4,32
.endm
.macro Eg
ccmp x2,x3,#0,hs
AX 4,23,12,3,5,24,0
AX 6,25,12,3,7,26,0
.endm
.macro F3
Fm
Fp
G 28,29
H 16,64
H 17,64
.endm
.macro CR p0,p1,p2,p3,p4
lsr x9,x\p0,#\p1
and x\p2,x\p0,#\p3
x \p4,0,9,3
.endm
.macro S p0,p1
cmp x\p0,x\p1
.endm
.macro F4
N 13,11,6
N 17,12,2
W 13,17
g 1,13,14
N 13,12,5
N 17,11,4
W 13,17
g 3,13,16
.endm
.macro u p0,p1
adc x\p0,x\p0,x\p1
.endm
.macro Fw
GA x19,x4,208,x6
GA x20,x4,224,x6
G8 x21,x22,x4,240,x6
Q 11,20,0,12
k 19,11
adc x20,x12,xzr
Q 11,22,3,12
adds x7,x21,x11
adc x8,x12,xzr
k 19,23
.endm
.macro c p0,p1
cmp x\p0,#\p1
.endm
.macro Ar p0,p1,p2
udiv x\p0,x\p1,x\p2
CN \p1,\p0,\p2
.endm
.macro F5
sbcs x6,x6,x13
sbcs x7,x7,x14
stp x6,x7,[x8],#16
.endm
.macro Fx
stp x21,x23,[x15,#16]
Ez
F 11,13,9,40
F 12,17,15,40
Q 1,11,6,3
C8 7,12,2,19,1,3
Ax 22,1,14,24,63,3
Q 1,12,5,3
C8 7,11,4,19,1,3
Ax 23,1,16,24,63,3
.endm
.macro AA p0,p1
I 16,3,\p0
V \p1,16
.endm
.macro M3 p0
N 16,3,9
V \p0,16
adc x0,xzr,xzr
.endm
.macro AG p0,p1
N 16,3,\p0
V \p1,16
.endm
.macro M4
F 15,16,4,16
F 17,26,4,32
F 27,25,4,48
x 2,8,23,3
x 3,11,23,3
x 4,15,23,3
x 5,16,23,3
x 6,17,23,3
x 7,26,23,3
x 28,27,23,3
.endm
.macro Ek
ldp x9,x14,[sp]
c 14,0
b.le 2f
adr x12,2f
.endm
.macro U p0,p1
mov x\p0,#\p1
.endm
.macro Ay p0,p1
adcs x\p0,x\p1,xzr
.endm
.macro Cw
k 19,22
b.mi 1f
W 19,23
.endm
.macro Cx
k 20,22
b.mi 2f
W 20,23
.endm
.macro Cy
k 21,22
b.mi 3f
W 21,23
.endm
.macro EK
E 11,12,96
E 13,14,112
c 9,2
.endm
.macro F6
J 20,184
H 20,32
L 20,184
J 1,104
add x9,x20,#32
S 9,1
.endm
.macro Fy
F 7,16,4,0
R 9,28,8
and x10,x7,x9,asr #63
G 9,10
subs x10,x9,x7
csel x19,x10,x9,hs
R 10,30,8
M2
R 10,6,8
Kz
.endm
.macro Cz p0
adc x\p0,xzr,xzr
.endm
.macro AK p0,p1
sub x\p0,x\p0,#\p1
.endm
.macro Em
I 16,8,20
I 17,9,22
.endm
.macro E0
Ey
ldp x29,x30,[sp],#96
.endm
.macro i p0,p1,p2
A \p0,\p1
A \p2,\p1
.endm
.macro Am p0
add sp,sp,#\p0
.endm
.macro Fz
AY 14
h 0,15,29,3,1,16
EC
adr x12,9f
.endm
.macro G0
AY 14
h 0,17,29,3,1,26
EC
adr x12,9f
.endm
.macro P p0
b.lo \p0
.endm
.macro z p0,p1,p2
sub x\p0,x\p1,x\p2
.endm
.macro CW p0,p1,p2,p3
str x\p0,[x\p1,x\p2,lsl #\p3]
.endm
.macro E1 p0
I 16,3,8
V \p0,16
I 16,3,9
.endm
.macro EM
c 14,0
b.le 1f
adr x12,1f
.endm
.macro G1
J 16,192
n 19,20,16
lsr x20,x20,#56
F 21,22,16,16
F 23,24,16,32
F 25,26,16,48
H 16,64
L 16,192
.endm
.macro CT p0
H \p0,64
M 8,\p0
.endm
.macro G2
m 13,6,32
H 6,48
Q 14,22,10,15
k 14,21
u 15,zr
.endm
.macro F7
A 27,0
A 28,1
A 29,2
F 19,20,3,0
F 21,22,3,16
.endm
.macro r p0,p1,p2,p3,p4,p5,p6,p7
C6 \p0,\p1,\p2,\p3,\p4,\p5
C9 \p3,\p5,\p6,\p7
.endm
.macro E2
Aq 29,30,-112
Fq
.endm
.macro EN
Ey
ldp x29,x30,[sp],#112
.endm
.macro Cd
mov w14,w8
b .L1
.endm
.macro Ap p0,p1,p2,p3
ldp x\p0,x\p1,[x\p2],#\p3
.endm
.macro CX p0
ccmp x\p0,#16,#0,eq
.endm
.macro EP
Fn
lsr x13,x20,x16
b 2f
.endm
.macro M5
m 21,0,16
A 0,3
W 19,2
W 20,2
W 21,2
A 22,1
A 23,2
n 24,30,5
mov w10,w6
F 8,11,4,0
.endm
.macro Az p0,p1,p2
adds x\p0,x\p1,x\p2
.endm
.macro G3
A 20,0
A 21,1
A 22,2
A 23,3
A 24,4
A 25,5
.endm
.macro G6
K 10,0
K 10,1
K 10,2
K 10,3
K 10,4
K 10,5
.endm
.macro AM p0,p1,p2,p3
stp x\p0,x\p1,[x\p2,#\p3]
.endm
.macro ER
I 16,12,20
I 17,13,22
.endm
.macro F8
J 27,136
J 28,120
.endm
.macro GF
H 20,64
H 21,64
H 22,64
H 23,64
H 24,64
.endm
.macro GG
N 11,13,6
N 12,17,2
W 11,12
g 1,11,14
N 11,17,5
N 12,13,4
W 11,12
g 3,11,16
.endm
.macro Aa p0,p1,p2,p3,p4,p5
Q \p0,\p1,\p2,\p3
k \p4,\p0
V \p5,\p3
.endm
.macro Ac p0,p1
and x\p0,x\p0,x\p1
.endm
.macro X p0
b.hs \p0
.endm
.macro CY p0,p1,p2,p3
ldr x\p0,[x\p1,x\p2,lsl #\p3]
.endm
.macro ET p0,p1
N 3,\p0,\p1
N 16,3,4
Az zr,\p0,16
.endm
.macro F9
p 8,13,10,9,14,12
p 13,14,10,9,15,12
.endm
.macro FA
O 11,2
stp xzr,xzr,[x17,#-8]
H 17,16
.endm
.macro E3 p0,p1,p2
mul x\p0,x\p1,x\p1
umulh x\p2,x\p1,x\p1
.endm
.macro CE p0,p1
H \p0,1
S \p0,1
P \p1
.endm
.macro GK
AE 8,0,1
AE 9,1,1
AE 10,2,1
AE 11,3,1
AE 12,4,1
AE 13,5,1
AE 14,6,1
AE 15,7,1
.endm
.macro M6
H 9,64
G 0,13
K 10,0
G 1,13
K 10,1
G 2,13
K 10,2
G 3,13
K 10,3
G 4,13
.endm
.macro C0 p0,p1,p2
extr x\p0,x\p0,x\p1,#\p2
.endm
.macro q p0,p1
mov w\p0,#\p1
.endm
.macro FC
F3
M 20,30
F3
AK 30,64
M 20,30
H 30,64
.endm
.macro E4
Ec
F 15,16,11,16
.endm
.macro EU
b.hs 9f
adr x12,9f
.endm
.macro GM
J 16,184
R 29,27,8
add x29,x29,x16,lsl #3
J 30,168
U 16,4
L 16,200
.endm
.macro Y p0
b.ne \p0
.endm
.macro C1 p0,p1
adc x\p0,x\p1,xzr
.endm
.macro AR p0,p1,p2
and x\p0,x\p1,x\p2
Ky
.endm
.macro C2 p0,p1,p2
madd x\p0,x\p1,x\p2,x\p0
.endm
.macro GN
and x10,x0,x9,asr #63
G 9,10
subs x10,x9,x0
csel x19,x10,x9,hs
.endm
.macro GP
n 19,20,26
lsr x20,x20,#56
F 21,22,26,16
F 23,24,26,32
H 26,64
.endm
.macro FE
add w9,w9,#1
l zr,8,8
cmp w9,#7
.endm
.macro FF p0,p1,p2,p3,p4,p5
j \p0,\p1,\p2,32,16,2,\p3,\p4
j \p0,\p1,\p2,48,16,3,\p5,\p4
j \p0,\p1,\p2,64,16,4,12,\p4
.endm
.macro GR
g 21,20,2
g 22,21,2
g 23,22,2
g 24,23,2
g 25,24,2
g 26,25,2
.endm
.macro Ce p0,p1
stp x\p0,x\p0,[sp,#\p1]
.endm
.macro CF p0,p1
ldp x\p0,x\p1,[x\p0]
.endm
.macro e p0,p1,p2,p3,p4,p5
A \p0,\p1
A \p2,\p3
A \p4,\p5
.endm
.macro FG
E 6,7,176
E 0,1,96
S 7,1
X .Ld
.endm
.macro E5
Aq 29,30,-96
Fq
.endm
.macro o p0
b.eq \p0
.endm
.macro GU
cmp w8,#1
add x10,x1,w14,uxtw
A 12,0
csinc w11,w8,wzr,gt
.endm
.macro GW
Az 7,21,11
Zd x8,x12,xzr
A 9,23
k 19,24
V 20,25
Ay 21,26
.endm
.macro C3 p0,p1
orr x\p0,x\p1,x\p0
.endm
.macro GX
n 6,7,8
Ap 13,14,12,16
V 6,13
V 7,14
stp x6,x7,[x8],#16
.endm
.macro En
F 2,3,0,0
m 30,0,16
.endm
.macro GY
E 23,24,48
E 21,22,32
E 19,20,16
ldp x29,x30,[sp],#80
.endm
.macro A8 p0,p1,p2
lsr x\p0,x\p1,x\p2
.endm
.macro E6 p0,p1
N 16,3,8
V \p0,16
M3 \p1
.endm
.macro GZ
Em
AZ 16,17,2,9,21,8,10,24,23
.endm
.macro C4 p0,p1
orr x\p0,x\p0,x\p1
.endm
.macro Gf
S 4,3
X .Lv
CY 6,0,4,3
adds x6,x6,#1
CW 6,0,4,3
H 4,1
.endm
.macro AC p0,p1
neg x\p0,x\p1
.endm
.macro Gg
M6
K 10,4
G 5,13
K 10,5
G 6,13
K 10,6
G 7,13
K 10,7
.endm
.macro Gk
E2
L 0,96
n 19,20,0
M5
M4
x 13,25,23,3
O 0,32
L 0,104
.endm
.macro A9 p0,p1,p2
lsr x\p0,x\p1,#\p2
.endm
.macro FK
EZ 16,9,30,17,29,19
G 1,17
.endm
.macro FM
cmp w8,#7
b.gt .L2
q 11,7
.endm
.macro Gm
m 10,4,48
Q 11,26,10,12
Az 7,25,11
adc x8,x12,xzr
.endm
.macro Gn
n 19,20,26
F 21,22,26,16
H 26,64
add x23,x19,x19
.endm
.macro v p0,p1
cbnz x\p0,\p1
.endm
.macro Gp
T 0,29
H 30,64
H 29,64
J 16,200
O 16,1
L 16,200
.endm
.macro FN
Az 7,23,11
adc x8,x12,xzr
.endm
.macro EW
Kw
A 5,3
L 5,8
.endm
.macro CG p0,p1
add x\p0,x\p1,x\p0
.endm
.macro Cf p0,p1,p2,p3
ldr x\p0,[x\p1,w\p2,uxtw #\p3]
.endm
.macro FP
Cz 22
G9 x19,x20,x21,x22
.endm
.macro Gq
Aq 29,30,-80
D 19,20,16
D 21,22,32
D 23,24,48
.endm
.macro FR
F 28,30,0,0
F 2,3,0,16
.endm
.macro FT
T 0,27
H 27,64
H 28,64
.endm
.macro FU
J 0,96
J 2,112
J 3,176
.endm
.macro E7 p0,p1
csel x\p0,x\p1,x\p0,hs
.endm
.macro Gr
J 9,0
J 10,8
E2
G3
e 19,6,26,7,27,9
A 28,10
.endm
.macro Aw p0,p1,p2
subs x\p0,x\p1,x\p2
.endm
.macro E8 p0,p1,p2,p3,p4
subs x\p0,x\p1,#\p2
b.le \p3
c \p0,\p4
.endm
.macro FW p0,p1,p2
AC 12,\p0
AX 0,8,\p0,3,1,\p1,0
h 2,\p2,\p0,3,3,16
.endm
.macro Ae p0,p1
A \p0,zr
b \p1
.endm
.macro Gu
p 22,23,10,15,24,11
p 23,24,10,15,25,11
.endm
.macro Gw
M 8,28
I 16,8,20
s 17,9,22,16,56,0,21,8
.endm
.macro EY p0
I 16,3,4
k \p0,16
.endm
.macro FX p0,p1,p2,p3
EZ 16,0,\p0,8,\p1,\p2
F \p1,\p0,\p3,16
EZ 16,1,\p0,9,\p1,\p2
.endm
.macro Ep
CT 28
I 16,8,20
.endm
.macro FY
R 16,27,8
CW 2,16,7,3
.endm
.macro Gx
E 6,7,48
E 4,5,32
E 2,3,16
Am 80
br x12
.endm
.macro Gy
GA x19,x4,176,x3
G8 x20,x21,x4,192,x3
.endm
.macro w p0,p1,p2,p3,p4
Kx \p0,\p1,\p2,\p3
W \p3,\p4
.endm
.macro Gz
p 8,13,10,9,14,12
p 9,14,10,11,15,12
.endm
.macro AP p0,p1
cmp w\p0,#\p1
.endm
.macro K0
cset w17,lo
S 11,12
cinc x17,x17,lo
.endm
.macro E9 p0
sub sp,sp,#\p0
.endm
.macro Z
ret
.endm
.macro K1
Cz 17
G 0,2
.endm
.macro K2
udiv x11,x9,x10
msub w9,w11,w10,w9
.endm
.macro FZ
E 10,11,16
J 12,32
.endm
.macro K3
M 8,30
Em
AZ 16,17,0,9,21,8,10,24,23
.endm
.macro Af p0,p1,p2
orr x\p0,x\p1,x\p2
.endm
.macro AW p0,p1
mov w\p0,w\p1
.endm
.macro CK p0,p1
ldr x\p0,[x\p1]
.endm
.macro CZ p0,p1,p2,p3,p4,p5,p6,p7
C7 \p0,\p1,\p2,\p3,\p4,\p5
C7 \p0,\p6,\p2,\p3,\p4,\p7
.endm
.macro K4
F 0,2,4,0
F 3,6,4,16
i 23,zr,24
.endm
.macro K5
G2
Q 16,23,11,17
k 14,16
u 15,17
.endm
.macro K6
CY 6,0,4,3
O 6,1
CW 6,0,4,3
H 4,1
.endm
.macro K7
k 19,26
V 20,27
Ay 21,28
Ay 22,10
.endm
.macro K8
k 19,27
V 20,28
Ay 21,10
Ay 22,11
.endm
.macro K9
AC 29,20
h 9,6,20,3,14,7
G0
b .Le
.endm
.macro KA
AC 29,20
h 9,4,20,3,14,5
Fz
b .Le
.endm
.macro KC
AC 29,21
h 9,6,21,3,14,7
G0
b .L4
.endm
.macro Fa p0,p1,p2,p3,p4,p5
j \p0,\p1,\p2,48,16,\p3,\p4,\p5
G 3,\p4
j \p0,\p1,\p2,64,16,12,\p4,\p5
.endm
.macro KE
Ap 6,7,9,16
stp x6,x7,[x8],#16
.endm
.macro Er
A 8,0
A 5,3
.endm
.macro KF
t 19,20,5
e 24,21,25,22,26,23
.endm
.macro Fc
A 22,23
A 23,24
.endm
.macro KG
sbcs x6,x6,x13
l 6,8,8
AK 5,1
.endm
.macro KK
Q 11,20,6,12
k 19,11
C1 20,12
.endm
.macro KM
J 10,8
z 0,5,10
lsr x0,x0,#3
.endm
.macro KN
GF
H 26,128
H 27,128
H 28,128
.endm
.macro KP
AW 4,zr
c 25,1
b.ge .Lu
b .La
.endm
.macro KR
M 0,9
H 9,64
G6
K 10,6
K 10,7
.endm
.macro EA p0,p1,p2
adds x\p0,x\p0,#\p1
o \p2
.endm
.macro KT
Aw 13,11,12
subs x13,x13,x17
.endm
.macro KU
M 0,9
T 0,10
H 9,64
H 10,64
.endm
.macro C5 p0,p1,p2,p3
g \p0,\p1,\p2
z \p3,\p1,\p2
.endm
.macro Et p0
V \p0,16
K1
k \p0,0
.endm
.macro Fd
J 1,104
c 1,32
.endm
.macro Fe
J 6,168
U 7,32
.endm
.macro Eu
J 26,128
F8
.endm
.macro KW
GZ
r 17,11,26,2,25,16,19,20
.endm
.macro KX
Ap 6,7,9,16
Ap 13,14,10,16
F5
.endm
.macro KY
D 2,3,16
D 4,5,32
D 6,7,48
.endm
.macro KZ
Az 30,29,20
b.mi 3f
W 30,21
.endm
.macro Ka
Az 19,30,20
b.mi 4f
W 19,21
.endm
.macro Kc
R 13,9,8
O 11,1
l 13,12,8
.endm
.macro Cg p0,p1
sub w\p0,w\p0,#\p1
.endm
.macro Kd
x 8,0,10,3
sub w9,w10,#1
.endm
.macro Ff
J 2,112
G 6,2
.endm
.macro Fg
G 0,13
K 10,0
.endm
.macro Ke
I 16,8,20
M1
CA 3,16,19,23
.endm
.macro Kf
AP 8,7
csel w8,w8,w11,gt
.endm
.macro Kg
ldr x0,[x0,#32]
m 6,4,0
.endm
.macro Kk
k 19,25
V 20,26
Ay 21,27
.endm
.macro Km
k 19,20
b.mi 1f
W 19,21
.endm
.macro Kn
h 9,4,19,3,14,5
Fz
b .L6
.endm
.macro Ew p0,p1,p2
ldr x\p0,[x\p1,w\p0,uxtw #\p2]
.endm
.macro Fk p0
u 0,zr
A \p0,1
U 1,0
.endm
.align 4
_F _w10_u_bitpack_modq_asm
C 1,.L3c
E9 128
D 29,30,112
add x29,sp,#112
D 19,20,32
D 21,22,48
D 23,24,64
D 25,26,80
D 27,28,96
E8 10,2,64,.L38,64
X .L29
Cu
b .LD
.L38:
Ae 11,.LD
.L29:
U 11,-1
.LD:
L 11,8
E8 10,2,128,.L0f,64
X .L0e
Cu
b .LC
.L0f:
Ae 11,.LC
.L0e:
U 11,-1
.LC:
L 11,16
E8 10,2,192,.L13,64
X .L12
Cu
b .LB
.L13:
Ae 11,.LB
.L12:
U 11,-1
.LB:
L 11,24
i 19,zr,20
e 25,2,26,3,27,4
A 28,5
c 25,128
b.ls .LA
c 25,192
b.hi .LZ
b .L00
.p2align 4
.LA:
CR 19,6,10,63,11
C 10,.L0c
Ec
m 15,11,16
y 21,13,10,9,14,12,22,15
b .L0b
.L0c:
n 21,22,11
.L0b:
J 9,8
Ac 22,9
e 6,27,7,28,8,26
.L0a:
n 9,10,6
G2
F0
Y .L0a
G 19,25
CE 20,.LA
b .LY
.p2align 4
.L00:
CR 19,6,10,63,11
C 10,.L09
E4
y 21,13,10,9,14,12,22,15
p 23,15,10,9,16,12
b .L08
.L09:
n 21,22,11
m 23,11,16
.L08:
E 9,10,8
Ac 22,9
Ac 23,10
e 6,27,7,28,8,26
.L07:
n 9,10,6
m 11,6,16
K5
F0
Y .L07
G 19,25
CE 20,.L00
b .LY
.p2align 4
.LZ:
CR 19,6,10,63,11
C 10,.L04
E4
m 17,11,32
y 21,13,10,9,14,12,22,15
y 23,15,10,9,16,12,24,17
b .L3e
.L04:
n 21,22,11
F 23,24,11,16
.L3e:
J 9,24
Ac 24,9
e 6,27,7,28,8,26
.L3d:
n 9,10,6
F 11,12,6,16
K5
Q 16,24,12,17
k 14,16
u 15,17
F0
Y .L3d
G 19,25
CE 20,.LZ
.LY:
E 19,20,32
E 21,22,48
E 23,24,64
E 25,26,80
E 27,28,96
E 29,30,112
Am 128
.L3c:
Z
Zz _w10_u_bitpack_modq_asm
_F _w10_r8_s0_fwd_ls64_asm
C 1,.L0U
Gq
D 25,26,64
e 26,0,25,1,19,2
F 20,21,3,0
F 22,23,3,16
F 24,29,3,32
.L0V:
M 0,26
C5 8,0,4,12
C5 9,1,5,13
C5 10,2,6,14
C5 11,3,7,15
C5 0,8,10,2
C5 1,9,11,3
Ck 16,3,21,20,19
C5 8,0,1,4
C5 10,2,3,6
Ck 16,14,21,20,19
C5 0,12,14,2
C5 9,13,15,11
Ck 16,9,23,22,19
Ck 16,11,29,24,19
C5 1,9,11,3
z 5,0,1
CG 1,0
z 7,2,3
CG 3,2
A 0,8
A 2,10
T 0,26
H 26,64
d 25,.L0V
E 25,26,64
GY
.L0U:
Z
Zz _w10_r8_s0_fwd_ls64_asm
_G _w10_r8_dit_x8_notk_ls64_asm
C 1,.L24
E2
A 19,3
A 20,0
GR
g 27,26,2
A 30,4
A 17,1
E9 64
.L0T:
M 0,20
M 8,24
F 28,29,30,48
Ct
Ag
T 0,20
T 8,24
M 0,22
F 28,29,30,16
EF
M 8,26
F 28,29,30,80
Ct
Ag
T 0,26
M 0,24
Ag
T 8,24
T 0,22
M 0,21
F 28,29,30,0
EF
M 8,25
F 28,29,30,64
Ct
Ag
T 0,21
T 8,25
M 0,23
F 28,29,30,32
EF
M 8,27
F 28,29,30,96
Ct
Ag
T 0,27
M 0,25
Ag
F 28,29,30,112
EF
T 0,23
M 0,24
Ag
T 0,24
st64b x8,[sp]
M 0,20
M 8,26
Ct
Ag
T 8,25
ld64b x8,[sp]
T 8,20
st64b x0,[sp]
M 0,22
M 8,23
Ag
T 8,22
T 0,26
M 0,21
M 8,27
Ag
F 28,29,30,128
Ct
F 28,29,30,144
EF
GK
T 8,23
M 8,25
GK
T 0,21
T 8,25
ld64b x0,[sp]
M 8,23
Ag
T 8,23
T 0,27
GF
H 25,64
H 26,64
H 27,64
d 17,.L0T
Am 64
EN
.L24:
Z
Zz _w10_r8_dit_x8_notk_ls64_asm
_G _w10_4ary_zpad_dif2_ls64_asm
C 5,.L21
Gr
.L22:
M 0,24
T 0,20
F 29,30,26,0
FX 30,29,19,26
FF 29,30,26,10,19,11
j 29,30,26,80,16,5,13,19
j 29,30,26,96,16,6,14,19
j 29,30,26,112,16,7,15,19
T 8,21
F 29,30,27,0
FX 30,29,19,27
FF 29,30,27,10,19,11
j 29,30,27,80,16,5,13,19
j 29,30,27,96,16,6,14,19
j 29,30,27,112,16,7,15,19
T 8,22
F 29,30,28,0
FX 30,29,19,28
FF 29,30,28,10,19,11
j 29,30,28,80,16,5,13,19
j 29,30,28,96,16,6,14,19
j 29,30,28,112,16,7,15,19
T 8,23
KN
d 25,.L22
EN
.L21:
Z
Zz _w10_4ary_zpad_dif2_ls64_asm
_G _w10_4ary_oprun_dit2_ls64_asm
C 5,.L1t
Gr
.L2h:
M 0,21
M 8,22
j 29,30,26,0,16,8,17,19
G 0,17
F 29,30,26,16
FK
j 29,30,26,32,16,10,17,19
G 2,17
Fa 29,30,26,11,17,19
G 4,17
j 29,30,26,80,16,13,17,19
G 5,17
j 29,30,26,96,16,14,17,19
G 6,17
j 29,30,26,112,16,15,17,19
G 7,17
M 8,23
j 29,30,27,0,16,8,17,19
G 0,17
F 29,30,27,16
FK
j 29,30,27,32,16,10,17,19
G 2,17
Fa 29,30,27,11,17,19
G 4,17
j 29,30,27,80,16,13,17,19
G 5,17
j 29,30,27,96,16,14,17,19
G 6,17
j 29,30,27,112,16,15,17,19
G 7,17
M 8,24
j 29,30,28,0,16,8,17,19
G 0,17
F 29,30,28,16
FK
j 29,30,28,32,16,10,17,19
G 2,17
Fa 29,30,28,11,17,19
G 4,17
j 29,30,28,80,16,13,17,19
G 5,17
j 29,30,28,96,16,14,17,19
G 6,17
j 29,30,28,112,16,15,17,19
G 7,17
T 0,20
KN
d 25,.L2h
EN
.L1t:
Z
Zz _w10_4ary_oprun_dit2_ls64_asm
_G _w10_mont_sqr6_asm
E5
e 28,0,27,2,26,3
F 4,5,1,0
F 6,7,1,16
F 8,9,1,32
U 0,0
U 1,0
U 2,0
Q 11,4,5,0
Aa 16,4,6,17,0,1
u 2,zr
A 12,0
U 0,0
Aa 16,4,7,17,1,2
u 0,zr
Aa 16,5,6,17,1,2
Fk 13
Aa 16,4,8,17,2,0
u 1,zr
Aa 16,5,7,17,2,0
u 1,zr
A 14,2
U 2,0
Aa 16,4,9,17,0,1
u 2,zr
Aa 16,5,8,17,0,1
u 2,zr
Aa 16,6,7,17,0,1
u 2,zr
A 15,0
U 0,0
Aa 16,5,9,17,1,2
u 0,zr
Aa 16,6,8,17,1,2
Fk 19
Aa 16,6,9,17,2,0
u 1,zr
Aa 16,7,8,17,2,0
u 1,zr
A 20,2
U 2,0
Aa 16,7,9,17,0,1
u 2,zr
A 21,0
U 0,0
Aa 16,8,9,17,1,2
Fk 22
A 23,2
A9 24,23,63
C0 23,22,63
C0 22,21,63
C0 21,20,63
C0 20,19,63
C0 19,15,63
C0 15,14,63
C0 14,13,63
C0 13,12,63
C0 12,11,63
lsl x11,x11,#1
E3 10,4,0
k 11,0
E3 0,5,1
V 12,0
V 13,1
E3 0,6,1
V 14,0
V 15,1
E3 0,7,1
V 19,0
V 20,1
E3 0,8,1
V 21,0
V 22,1
E3 0,9,1
V 23,0
u 24,1
F 4,5,27,0
F 6,7,27,16
F 8,9,27,32
U 2,0
ET 10,26
AG 5,11
N 16,3,6
V 12,16
AG 7,13
E6 14,15
EY 11
I 16,3,5
V 12,16
AA 6,13
AA 7,14
E1 15
V 19,16
Cz 17
k 19,0
C1 2,17
ET 11,26
N 16,3,5
V 12,16
AG 6,13
AG 7,14
E6 15,19
I 16,3,4
k 12,16
AA 5,13
AA 6,14
AA 7,15
E1 19
Et 20
C1 2,17
N 3,12,26
N 16,3,4
Az zr,12,16
AG 5,13
AG 6,14
AG 7,15
E6 19,20
EY 13
AA 5,14
AA 6,15
AA 7,19
E1 20
Et 21
C1 2,17
ET 13,26
AG 5,14
AG 6,15
AG 7,19
E6 20,21
EY 14
AA 5,15
AA 6,19
AA 7,20
E1 21
Et 22
C1 2,17
ET 14,26
AG 5,15
AG 6,19
AG 7,20
E6 21,22
EY 15
AA 5,19
AA 6,20
AA 7,21
E1 22
Et 23
C1 2,17
ET 15,26
AG 5,19
AG 6,20
AG 7,21
E6 22,23
EY 19
AA 5,20
AA 6,21
AA 7,22
E1 23
V 24,16
K1
k 24,0
C1 25,17
Aw 0,19,4
sbcs x1,x20,x5
sbcs x2,x21,x6
sbcs x3,x22,x7
sbcs x29,x23,x8
sbcs x30,x24,x9
sbcs xzr,x25,xzr
E7 19,0
E7 20,1
E7 21,2
E7 22,3
E7 23,29
E7 24,30
AM 19,20,28,0
AM 21,22,28,16
AM 23,24,28,32
E0
Z
Zz _w10_mont_sqr6_asm
.globl _w9_bingcd8_pornin_asm
.p2align 2
.type _w9_bingcd8_pornin_asm,@function
_w9_bingcd8_pornin_asm:
E9 224
n 8,10,1
L 30,128
n 9,11,2
D 28,27,144
D 26,25,160
F 12,14,1,16
D 24,23,176
F 13,15,2,16
D 22,21,192
F 16,3,1,32
D 20,19,208
F 17,4,2,32
D 8,10,64
F 5,6,1,48
stp x9,x11,[sp]
ldp x1,x2,[x2,#48]
D 12,14,80
D 5,6,112
C3 6,2
D 13,15,16
D 16,3,96
D 17,4,32
D 1,2,48
C 6,.L3b
q 14,8
b .L3
.L3b:
C4 1,5
C 1,.L06
q 14,7
b .L3
.L06:
Af 1,4,3
C 1,.L05
q 14,6
b .L3
.L05:
C3 16,17
C 16,.L1e
q 14,5
b .L3
.L1e:
C3 14,15
C 14,.L1T
q 14,4
b .L3
.L1T:
C3 12,13
C 12,.L0J
q 14,3
b .L3
.L0J:
C3 10,11
C 10,.L11
q 14,2
b .L3
.L11:
C3 8,9
C 8,.L26
q 14,1
.L3:
add x10,x0,#8
add x9,sp,#64
mov x2,sp
.L1:
ubfiz x8,x14,#3,#32
sub w16,w14,#1
lsl w22,w14,#6
ubfiz x4,x16,#3,#32
AW 15,14
A 1,zr
sub x24,x8,#8
neg w3,w14
g 17,10,8
AC 7,4
g 5,24,2
g 6,24,9
add x23,x15,#1
sub x21,x15,#1
neg w20,w22
A 16,15
AW 8,14
.L10:
h 19,6,1,3,25,5
C3 19,25
v 19,.L0Z
Cg 8,1
AK 17,8
add w3,w3,#1
H 7,8
AK 1,1
AK 23,1
Cg 22,64
AK 24,8
AP 8,1
AK 21,1
add w20,w20,#64
AK 16,1
b.ge .L10
b .L0t
.L0Z:
g 25,15,1
c 25,2
b.ls .L34
g 5,9,4
g 6,2,4
add w15,w15,w1
h 4,5,1,3,19,6
Af 5,19,4
clz x5,x5
C 5,.L1o
sub w6,w15,#2
Cg 15,3
mvn w26,w5
Cf 27,9,6,3
Cf 28,9,15,3
Ew 6,2,3
Ew 15,2,3
lsl x4,x4,x5
lsl x19,x19,x5
A9 30,27,1
lsr x28,x28,#1
A9 11,6,1
lsr x15,x15,#1
lsl x27,x27,x5
lsl x5,x6,x5
A8 6,30,26
lsr x28,x28,x26
lsr x11,x11,x26
lsr x26,x15,x26
C4 4,6
Af 15,27,28
C4 19,11
C3 26,5
S 4,19
X .L1n
.L0Y:
A 27,15
A 28,4
A 15,9
A 9,2
C 4,.L1m
.L0X:
A 2,zr
A 11,28
A 4,zr
q 5,1
A 30,19
q 6,1
.L0W:
Ar 13,30,11
madd x12,x13,x5,x2
S 30,12
P .Lz
A 2,12
C2 6,13,4
Ar 13,11,30
madd x12,x13,x6,x4
S 11,12
P .Lz
A 4,12
C2 5,13,2
b .L0W
.Lz:
Af 30,2,4
C 30,.L1B
.L1r:
Af 11,30,5
C4 11,6
lsr x11,x11,#31
v 11,.L9
Q 11,26,6,12
Q 13,27,2,3
Aw 1,11,13
sbc x12,x12,x3
N 11,19,6
N 13,28,2
W 11,13
g 16,11,12
Q 11,27,5,12
Q 13,26,4,3
Aw 17,11,13
sbc x12,x12,x3
N 11,28,5
N 13,19,4
W 11,13
g 14,11,12
Af 3,16,14
C 3,.L9
clz x11,x3
q 12,31
A9 13,1,1
AP 11,31
lsr x17,x17,#1
csel w12,w11,w12,lo
c 11,0
mvn w1,w12
lsl x3,x16,x12
lsl x12,x14,x12
lsr x13,x13,x1
lsr x1,x17,x1
C3 13,3
Af 11,12,1
csel x17,x16,x13,eq
csel x3,x14,x11,eq
C 17,.L9
C 3,.L9
A 14,zr
q 11,1
q 16,1
q 1,1
q 12,1
A 7,zr
U 20,4294967296
S 17,3
P .L1p
.L1q:
udiv x13,x17,x3
S 13,20
X .L7
CN 17,13,3
madd x19,x13,x11,x12
S 17,19
P .L7
S 19,20
X .L7
A 12,19
C2 16,13,7
C2 14,13,1
.L1p:
udiv x13,x3,x17
S 13,20
X .L7
CN 3,13,17
madd x19,x13,x12,x11
S 3,19
P .L7
S 19,20
X .L7
A 11,19
C2 7,13,16
C2 1,13,14
b .L1q
.L7:
Af 11,14,7
C 11,.L9
N 11,1,4
N 12,14,4
madd x4,x7,x6,x11
N 11,14,5
madd x6,x16,x6,x12
N 12,1,5
C2 11,16,2
madd x5,x7,x2,x12
A 2,11
.L9:
n 11,17,15
n 12,13,9
Q 1,12,6,3
Q 7,11,2,19
Aw 20,1,7
sbc x14,x3,x19
Q 1,11,5,3
Q 7,12,4,19
Aw 21,1,7
sbc x16,x3,x19
Q 11,13,6,12
C8 1,17,2,3,11,12
Ax 7,11,14,22,63,12
Q 11,17,5,12
C8 1,13,4,3,11,12
Ax 19,11,16,22,63,12
m 17,9,16
stp x20,x7,[x9]
m 1,15,16
AP 8,5
stp x21,x19,[x15]
b.le .L1z
AP 8,6
o .L0G
AP 8,7
o .L0F
AP 8,8
Y .L02
EE
Ea
Fx
AM 21,23,15,32
m 11,9,56
m 12,15,56
AM 20,22,9,32
Ez
F4
AM 21,3,15,48
A 2,15
AM 20,1,9,48
Cd
.L1o:
sub w5,w15,#2
Cf 15,9,5,3
Cf 26,2,5,3
S 4,19
P .L0Y
.L1n:
A 27,26
A 28,19
A 26,15
A 19,4
A 15,2
v 28,.L0X
.L1m:
i 4,zr,2
q 5,1
q 6,1
A 30,zr
v zr,.L1r
.L1B:
c 25,1
b.lt .L1y
g 2,9,24
.L1A:
R 4,2,-8
v 4,.L0I
AK 23,1
Cg 22,64
c 23,2
X .L1A
KP
.L1z:
AP 8,4
o .L0E
AP 8,5
Y .L02
EE
Ea
GG
A 2,15
AM 21,23,15,16
AW 14,8
str x1,[x9,#32]
str x3,[x15,#32]
b .L1
.L1y:
KP
.L0I:
clz x11,x4
sub w4,w22,w11
c 25,1
b.lt .La
.Lu:
CY 2,15,21,3
v 2,.L0H
AK 21,1
add w20,w20,#64
cmn x21,#2
P .Lu
b .La
.L0H:
clz x2,x2
cmn w20,w2
o .La
cbz w4,.L1K
neg w11,w20
sub w2,w11,w2
cmp w4,w2
b.ge .L0d
AW 5,2
A 2,9
A 9,15
b .L37
.L0G:
EE
Ea
m 11,9,40
m 12,15,40
AM 21,23,15,16
Ez
F4
AM 21,3,15,32
A 2,15
AM 20,1,9,32
Cd
.L0F:
EE
Ea
Fx
AM 21,23,15,32
GG
A 2,15
AM 20,22,9,32
AW 14,8
str x1,[x9,#48]
str x3,[x15,#48]
b .L1
.L0E:
EE
Ax 21,13,16,22,63,3
m 11,9,24
m 12,15,24
F4
AM 20,1,9,16
AM 21,3,15,16
b .L01
.L02:
N 11,17,6
N 12,1,2
W 11,12
g 13,11,14
N 11,1,5
N 12,17,4
W 11,12
g 3,11,16
str x13,[x9,#16]
str x3,[x15,#16]
.L01:
A 2,15
Cd
.L0d:
AW 5,4
AW 4,2
A 2,15
.L37:
AP 4,32
b.le .L1F
sub w15,w5,w4
AP 15,64
b.lt .L0l
subs w14,w4,#64
P .L0j
lsr w17,w14,#6
ands w14,w4,#0x3f
o .L0g
add w1,w17,#1
cmp w1,w8
X .L1E
Ew 1,2,3
b .L1D
.L0l:
cmp w5,w4
AW 4,8
b.le .LQ
sub w11,w15,#1
asr w15,w11,#6
ands w14,w11,#0x3f
o .L0S
sxtw x15,w15
q 11,64
i 3,zr,4
sub w17,w11,w14
A 1,2
.L0k:
R 11,1,8
CY 13,9,15,3
lsl x12,x11,x14
C4 12,4
Aw 4,13,12
subs x3,x4,x3
CW 3,9,15,3
H 15,1
cset w5,lo
S 13,12
A8 4,11,17
cinc x3,x5,lo
S 16,15
Y .L0k
Cd
.LQ:
Cg 4,1
Cf 11,9,4,3
Cf 12,2,4,3
S 11,12
Y .L0i
AP 4,0
b.gt .LQ
b .L1Q
.L0j:
CK 11,2
neg w12,w4
lsl x17,x11,x12
b .LO
.L0i:
i 14,zr,17
csel x15,x2,x9,hi
csel x9,x9,x2,hi
.L0h:
ldr x11,[x9,x14]
ldr x12,[x15,x14]
KT
str x13,[x9,x14]
H 14,8
K0
O 16,1
Y .L0h
b .L01
.L0g:
Ew 17,2,3
b .LO
.L0S:
sxtw x14,w15
A 17,zr
A 15,2
.L0R:
CY 11,9,14,3
R 12,15,8
KT
CW 13,9,14,3
H 14,1
K0
S 16,14
Y .L0R
Cd
.L1E:
A 1,zr
.L1D:
Cf 11,2,17,3
lsl x12,x1,#1
mvn w13,w14
lsr x11,x11,x14
lsl x12,x12,x13
Af 17,12,11
.LO:
sub w1,w15,#32
AW 14,8
lsr w15,w1,#6
cmp w15,w8
X .L1
A9 11,17,32
and w17,w1,#0x3f
H 11,1
udiv x14,x19,x11
cbz w17,.L0v
q 11,64
i 5,zr,4
A 6,zr
sub w1,w11,w17
A 3,2
.L1C:
R 11,3,8
lsl x12,x11,x17
C4 12,5
A8 5,11,1
N 13,12,14
umulh x12,x12,x14
k 13,4
CY 4,9,15,3
u 12,6
subs x13,x4,x13
CW 13,9,15,3
H 15,1
cinc x4,x12,lo
A 6,zr
S 16,15
Y .L1C
Cd
.L0v:
i 1,zr,3
A 17,2
.L0u:
R 11,17,8
CY 13,9,15,3
N 12,11,14
umulh x11,x11,x14
k 12,1
u 11,3
subs x12,x13,x12
CW 12,9,15,3
H 15,1
cinc x1,x11,lo
A 3,zr
S 16,15
Y .L0u
Cd
.L0t:
i 8,zr,15
i 14,zr,9
C zr,.LP
.LN:
q 11,64
q 12,-63
b .L0q
.L0s:
A 16,zr
q 17,1
q 1,1
C 15,.L30
.L0r:
Q 5,8,17,6
Q 7,10,15,19
Aw 2,5,7
sbc x6,x6,x19
N 5,9,17
N 7,13,15
W 5,7
g 14,5,6
Q 5,10,1,6
Q 7,8,16,19
Aw 3,5,7
sbc x6,x6,x19
N 5,13,1
N 7,9,16
W 5,7
g 4,5,6
e 13,4,10,3,8,2
.Ln:
Af 16,14,13
A 15,8
A 8,10
A 9,13
C 16,.L33
.L0q:
S 14,9
P .L0p
Y .LM
S 15,8
X .LM
.L0p:
A 13,14
A 10,15
C3 14,15
v 14,.L3a
b .LK
.LM:
A 13,9
A 10,8
A 9,14
A 8,15
Af 14,10,13
C 14,.LK
.L3a:
clz x16,x9
A9 14,10,1
mvn w15,w16
lsl x17,x13,x16
c 16,0
lsr x14,x14,x15
A 15,zr
C3 14,17
csel x14,x13,x14,eq
C 14,.L0s
z 17,11,16
lsl x1,x9,x16
c 16,0
lsr x17,x8,x17
Af 16,17,1
q 1,1
q 17,1
csel x2,x9,x16,eq
A 16,zr
.L39:
Ar 3,2,14
madd x4,x3,x1,x15
S 2,4
P .LL
A 15,4
C2 17,3,16
Ar 3,14,2
madd x4,x3,x17,x16
S 14,4
P .LL
A 16,4
C2 1,3,15
b .L39
.LL:
Af 14,16,15
v 14,.L0r
.L30:
C 13,.L2Y
tbnz x13,#63,.L2Z
add x14,x13,#1
cmp x9,x14,lsl #1
X .L2d
.L2Z:
subs x8,x8,x10
W 9,13
cset w14,lo
sub x14,x9,x14
b .Ln
.L2Y:
A9 13,10,32
C 13,.L0N
S 9,10
P .L2X
Ar 13,9,10
.L2X:
A 13,zr
v 9,.L2c
Ae 14,.Ln
.L2d:
udiv x14,x9,x14
I 15,14,10
N 16,14,10
madd x14,x14,x13,x15
subs x8,x8,x16
b .L2b
.L2c:
clz x14,x10
clz x15,x9
orr w14,w14,#0xffffffc0
sub w14,w14,w15
adds w15,w14,#127
sub w14,w12,w14
lsl x15,x10,x15
lsr x14,x10,x14
csel x14,xzr,x14,eq
subs x8,x8,x15
.L2b:
cset w15,lo
W 9,14
z 14,9,15
b .Ln
.LK:
A 10,8
b .L8
.La:
GU
.L2a:
Kc
Y .L2a
FM
csel w9,w8,w11,gt
AP 8,6
b.gt .L0P
AP 8,7
sub w9,w9,w14
csel w8,w8,w11,gt
sub w9,w9,w1
Fu
G 10,1
.L0Q:
FA
Y .L0Q
S 8,9
o .L2
.L0P:
Kd
.L0O:
FE
b.lt .L0O
b .L2
.L0N:
K2
C0 9,8,32
K2
bfi x8,x9,#32,#32
Ar 9,8,10
C 8,.LE
A 9,zr
.L0M:
Ar 11,10,8
C 10,.L36
Ar 11,8,10
v 8,.L0M
b .L35
.L36:
A 10,8
.L35:
b .L8
.L34:
add x8,x1,w14,uxtw
CK 15,9
c 8,2
o .L1L
CK 8,2
i 14,zr,9
v zr,.LN
.LP:
A 10,8
.L33:
C 15,.LE
A 9,zr
C 10,.L1R
.L32:
Ar 8,15,10
C 15,.L31
Ar 8,10,15
v 10,.L32
b .L1S
.L31:
A 15,10
.L1S:
A 10,15
b .L8
.L1R:
A 10,15
b .L8
.L1Q:
GU
.L1P:
Kc
Y .L1P
FM
csel w9,w8,w11,gt
sub w9,w9,w14
subs w9,w9,w1
o .L1N
Kf
Fu
G 10,1
.L1O:
FA
Y .L1O
S 8,9
o .L2
.L1N:
Kd
.L1M:
FE
b.lt .L1M
b .L2
.L1L:
m 14,9,8
n 8,9,2
Af 10,9,14
v 10,.LN
b .LP
.L1K:
AP 8,1
add x9,x1,w14,uxtw
A 11,0
csinc w10,w8,wzr,gt
.L1J:
R 12,15,8
O 10,1
l 12,11,8
Y .L1J
FM
csel w10,w8,w11,gt
sub w10,w10,w14
subs w10,w10,w1
o .L1H
Kf
add w9,w8,w3
sub w8,w8,w14
H 9,1
sub w11,w8,w1
add x8,x10,#1
and x9,x9,#0x1fffffffe
H 11,1
and x10,x8,#0x1fffffffe
add x9,x9,w14,uxtw
and x11,x11,#0x1fffffffe
G 9,1
.L1I:
FA
Y .L1I
S 8,10
o .L2
.L1H:
x 8,0,9,3
Cg 9,1
.L1G:
FE
b.lt .L1G
b .L2
.L1F:
CK 10,2
A 11,zr
W 9,7
.L28:
R 12,9,-8
Cg 8,1
AP 8,0
C0 11,12,32
udiv x13,x11,x10
msub w11,w13,w10,w11
bfi x12,x11,#32,#32
udiv x11,x12,x10
msub x11,x11,x10,x12
b.gt .L28
A 9,zr
C 11,.L8
.L23:
Ar 8,10,11
C 10,.L1s
Ar 8,11,10
v 11,.L23
b .L27
.L1s:
A 10,11
.L27:
b .L8
.L26:
A 10,zr
.LE:
A 9,zr
.L8:
stp x10,x9,[x0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
.L2:
E 20,19,208
J 30,128
E 22,21,192
E 24,23,176
E 26,25,160
E 28,27,144
Am 224
Z
.L25:
.size _w9_bingcd8_pornin_asm,.L25-_w9_bingcd8_pornin_asm
.addrsig
_F _w11_4step_tr8x8_fast_ls64_asm
E9 288
D 29,30,192
D 19,20,208
D 21,22,224
D 23,24,240
D 25,26,256
D 27,28,272
e 19,4,28,0,29,3
e 16,5,17,6,20,1
GR
g 27,26,2
add x30,sp,#63
and x30,x30,#-64
T 20,30
H 30,64
AF 20,0,0,21,1
AF 22,2,0,23,3
AF 24,4,0,25,5
AF 26,6,0,27,7
T 0,30
FC
AF 20,0,16,21,1
AF 22,2,16,23,3
AF 24,4,16,25,5
AF 26,6,16,27,7
T 0,30
FC
AF 20,0,32,21,1
AF 22,2,32,23,3
AF 24,4,32,25,5
AF 26,6,32,27,7
T 0,30
FC
AF 20,0,48,21,1
AF 22,2,48,23,3
AF 24,4,48,25,5
AF 26,6,48,27,7
T 0,30
F3
M 20,30
Fm
Fp
E 27,28,272
E 25,26,256
E 23,24,240
E 21,22,224
E 19,20,208
E 29,30,192
Am 288
Z
Zz _w11_4step_tr8x8_fast_ls64_asm
_F _w15_r3_dit_x8_ls64_asm
C 1,.L2i
E5
A 19,3
A 20,0
g 21,20,2
g 22,21,2
F 27,28,4,0
F 29,30,4,16
F 23,24,4,32
F 25,26,4,48
A 17,1
.p2align 4
.L20:
M 0,21
CZ 16,0,28,27,19,1,2,3
CZ 16,4,28,27,19,5,6,7
M 8,22
CZ 16,8,30,29,19,9,10,11
CZ 16,12,30,29,19,13,14,15
Ag
CZ 16,0,24,23,19,1,2,3
CZ 16,4,24,23,19,5,6,7
T 0,22
T 8,21
M 0,20
CG 8,0
CG 9,1
CG 10,2
CG 11,3
CG 12,4
CG 13,5
CG 14,6
CG 15,7
T 8,20
M 8,21
CZ 16,8,26,25,19,9,10,11
CZ 16,12,26,25,19,13,14,15
G 0,8
G 1,9
G 2,10
G 3,11
G 4,12
G 5,13
G 6,14
G 7,15
M 8,22
Ag
T 8,21
T 0,22
H 20,64
H 21,64
H 22,64
d 17,.L20
E0
.L2i:
Z
Zz _w15_r3_dit_x8_ls64_asm
_F w14_wrap_fold_eac_asm
C 0,.Li
C 1,.Li
C 3,.Li
S 2,3
P .Li
A 8,0
A 9,1
A9 5,3,2
C 5,.L0C
.L0D:
KE
KE
d 5,.L0D
.L0C:
and x5,x3,#3
C 5,.L15
.L0B:
R 6,9,8
l 6,8,8
d 5,.L0B
.L15:
A 10,3
.L0A:
S 10,2
X .L0y
z 11,2,10
S 11,3
csel x11,x3,x11,hi
x 12,1,10,3
A 8,0
U 4,0
A9 5,11,2
adds xzr,xzr,xzr
C 5,.L0w
.L0x:
GX
GX
H 4,4
AK 5,1
v 5,.L0x
.L0w:
and x5,x11,#3
C 5,.L17
.L1l:
CK 6,8
R 13,12,8
V 6,13
l 6,8,8
H 4,1
AK 5,1
v 5,.L1l
.L17:
b.cc .LW
.L18:
Gf
b.cs .L18
b .LW
.Lv:
U 4,0
.L14:
Gf
b.cs .L14
.LW:
G 10,11
b .L0A
.L0y:
Er
U 6,-1
.L0z:
R 7,8,8
Ac 6,7
d 5,.L0z
cmn x6,#1
Y .L16
Er
.L19:
l zr,8,8
d 5,.L19
.L16:
U 0,0
Z
.Li:
U 0,-1
Z
Zz w14_wrap_fold_eac_asm
_F w14_wrap_sub_eac_asm
C 0,.Lj
C 1,.Lj
C 2,.Lj
C 3,.Lj
e 8,0,9,1,10,2
A9 5,3,2
cmp xzr,xzr
C 5,.L1v
.L1w:
KX
KX
AK 5,1
v 5,.L1w
.L1v:
and x5,x3,#3
C 5,.L1a
.L1u:
R 6,9,8
R 13,10,8
KG
v 5,.L1u
.L1a:
b.cs .LX
U 4,0
.L1b:
S 4,3
X .LX
K6
b.cc .L1b
.LX:
Er
U 6,-1
.L1c:
R 7,8,8
Ac 6,7
d 5,.L1c
cmn x6,#1
Y .L1d
Er
.L1x:
l zr,8,8
d 5,.L1x
.L1d:
U 0,0
Z
.Lj:
U 0,-1
Z
Zz w14_wrap_sub_eac_asm
_F w14_cond_sub_mod_asm
C 0,.L5
C 1,.L5
C 3,.L5
S 2,3
P .L5
A 8,1
A 5,3
U 6,0
.L0K:
R 7,8,8
C4 6,7
d 5,.L0K
C 6,.L5
U 15,0
.L1f:
A 4,3
.L0o:
S 4,2
X .L0L
CY 6,0,4,3
v 6,.Lo
H 4,1
b .L0o
.L0L:
A 4,3
.L0m:
C 4,.Lo
AK 4,1
h 6,0,4,3,7,1
S 6,7
b.hi .Lo
P .L0n
b .L0m
.Lo:
c 15,3
X .L5
A 8,0
A 9,1
A9 5,3,2
cmp xzr,xzr
C 5,.L1h
.L1i:
n 6,7,8
Ap 13,14,9,16
F5
n 6,7,8
Ap 13,14,9,16
F5
AK 5,1
v 5,.L1i
.L1h:
and x5,x3,#3
C 5,.L1j
.L1g:
CK 6,8
R 13,9,8
KG
v 5,.L1g
.L1j:
b.cs .LR
A 4,3
.L1k:
S 4,2
X .LR
K6
b.cc .L1k
.LR:
H 15,1
b .L1f
.L0n:
A 0,15
Z
.L5:
U 0,-1
Z
Zz w14_cond_sub_mod_asm
_F _w11_garner_m4_u128_asm
EW
F 25,26,0,0
F 27,28,0,16
K4
.p2align 4
.L3f:
R 9,25,8
GN
R 10,26,8
G8 x19,x20,x4,160,x2
R 10,27,8
Gy
R 10,28,8
Fw
V 20,24
Cz 21
G9 x19,x20,x21,x22,1
t 19,20,5
A 23,21
A 24,22
O 1,1
Y .L3f
t 23,24,5
b .Lh
Zz _w11_garner_m4_u128_asm
_F _w11_garner_m5_u128_asm
EW
F 27,28,0,0
F 2,3,0,16
Kg
m 30,4,16
i 24,zr,25
A 26,zr
.p2align 4
.L3g:
G5 x27,x28,x2,x3,x0,x6,1
KK
Q 11,22,30,12
GW
FP
GB x19,x20,x21,x22,x23,1
KF
O 1,1
Y .L3g
t 24,25,5
l 26,5,8
b .Lh
Zz _w11_garner_m5_u128_asm
_F _w11_garner_m6_u192_asm
EW
FR
ldp x6,x0,[x0,#32]
i 25,zr,26
A 27,zr
.p2align 4
.L3h:
Fy
Cr
Kk
FP
Q 11,24,9,12
FN
GD x19,x20,x21,x22,x23,x24,1
Ak
e 25,22,26,23,27,24
O 1,1
Y .L3h
t 25,26,5
l 27,5,8
b .Lh
Zz _w11_garner_m6_u192_asm
_F _w11_garner_m7_u192_asm
EW
En
i 6,zr,26
i 27,zr,28
L zr,16
.p2align 4
.L3i:
G7 7
Cr
J 10,16
K7
Cz 16
Cq
F1
A 9,25
GC x19,x20,x21,x22,x23,x24,x25,1
Ak
e 26,22,27,23,28,24
L 25,16
CE 6,.L3i
J 10,16
t 26,27,5
t 28,10,5
b .Lh
Zz _w11_garner_m7_u192_asm
_F _w11_garner_m8_u192_asm
EW
En
i 6,zr,27
A 28,zr
Ce zr,16
L zr,32
.p2align 4
.L3j:
G7 8
Cr
FZ
K8
C1 16,12
Cq
F1
Gm
GE x19,x20,x21,x22,x23,x24,x25,x26,1
Ak
A 27,22
A 28,23
D 24,25,16
L 26,32
CE 6,.L3j
FZ
t 27,28,5
t 10,11,5
l 12,5,8
.Lh:
KM
E 25,26,144
E 23,24,128
E 21,22,112
E 19,20,96
E 27,28,80
E 29,30,160
Am 192
Z
.Lb:
A 0,zr
Z
Zz _w11_garner_m8_u192_asm
_F _w11_garner_crt_gen_asm
C 1,.L3N
E9 224
D 29,30,208
add x29,sp,#208
D 27,28,192
D 19,20,128
D 21,22,144
D 23,24,160
D 25,26,176
L 5,8
A9 9,2,6
and x10,x2,#63
U 11,64
W 11,10
U 12,1
lsl x12,x12,x10
AK 12,1
D 9,10,80
D 11,12,96
Ce zr,112
A 6,zr
c 3,5
P .L3y
o .L3z
c 3,7
P .L3A
o .L3B
b .L3C
.p2align 4
.L3y:
F 26,27,0,0
F 28,30,0,16
K4
A 25,zr
.p2align 4
.L3t:
R 9,26,8
GN
R 10,27,8
G8 x19,x20,x4,160,x2
R 10,28,8
Gy
R 10,30,8
Fw
V 20,24
Ay 21,25
FP
E 9,10,80
C 10,.L3Y
EK
P .L3D
o .L3I
EG
1:
Ak
2:
AR 15,22,12
3:
A8 23,22,10
i 24,zr,25
b .LF
.L3I:
EP
1:
t 19,20,5
2:
AR 15,21,12
3:
p 23,21,10,15,22,11
A8 24,22,10
Ae 25,.LF
.L3D:
Cp
b 2f
1:
l 19,5,8
2:
AR 15,20,12
3:
y 23,20,10,15,21,11,24,22
A8 25,22,10
.LF:
D 13,14,112
.Lp:
O 1,1
Y .L3t
D 23,24,16
L 25,32
U 9,3
b .Lc
.L3Y:
c 9,2
P .L3O
o .L3T
Ak
A 23,22
i 24,zr,25
b .Lp
.L3T:
t 19,20,5
e 23,21,24,22,25,zr
b .Lp
.L3O:
l 19,5,8
e 23,20,24,21,25,22
b .Lp
.p2align 4
.L3z:
FR
Kg
i 24,zr,25
i 26,zr,27
.p2align 4
.L3u:
G5 x28,x30,x2,x3,x0,x6
KK
Q 11,22,7,12
GW
Ay 22,27
Cz 23
Cq
u 23,zr
GB x19,x20,x21,x22,x23
E 9,10,80
C 10,.L3Z
EK
P .L3E
o .L3J
EG
1:
Ak
2:
AR 15,22,12
3:
p 24,22,10,15,23,11
A8 25,23,10
i 26,zr,27
b .LG
.L3J:
EP
1:
t 19,20,5
2:
AR 15,21,12
3:
y 24,21,10,15,22,11,25,23
A8 26,23,10
Ae 27,.LG
.L3E:
Cp
b 2f
1:
l 19,5,8
2:
AR 15,20,12
3:
y 24,20,10,15,21,11,25,22
p 26,22,10,15,23,11
A8 27,23,10
.LG:
D 13,14,112
.Lq:
O 1,1
Y .L3u
D 24,25,16
D 26,27,32
U 9,4
b .Lc
.L3Z:
c 9,2
P .L3P
o .L3U
Ak
A 24,22
A 25,23
i 26,zr,27
b .Lq
.L3U:
KF
Ae 27,.Lq
.L3P:
l 19,5,8
e 24,20,25,21,26,22
A 27,23
b .Lq
.p2align 4
.L3A:
FR
ldp x6,x0,[x0,#32]
Ce zr,32
i 25,zr,26
A 27,zr
.p2align 4
.L3v:
Fy
Cr
E 10,11,32
Kk
Ay 22,10
C1 16,11
Cq
F1
E 9,10,80
C 10,.L40
EK
P .L3F
o .L3K
EG
1:
Ak
2:
AR 15,22,12
3:
y 25,22,10,15,23,11,26,24
A8 27,24,10
i 22,zr,23
b .LH
.L3K:
EP
1:
t 19,20,5
2:
AR 15,21,12
3:
y 25,21,10,15,22,11,26,23
p 27,23,10,15,24,11
A8 22,24,10
Ae 23,.LH
.L3F:
Cp
b 2f
1:
l 19,5,8
2:
AR 15,20,12
3:
y 25,20,10,15,21,11,26,22
p 27,22,10,15,23,11
p 22,23,10,15,24,11
A8 23,24,10
.LH:
D 13,14,112
.Lr:
D 22,23,32
O 1,1
Y .L3v
E 19,20,32
D 25,26,16
D 27,19,32
L 20,48
U 9,5
b .Lc
.L40:
c 9,2
P .L3Q
o .L3V
Ak
e 25,22,26,23,27,24
i 22,zr,23
b .Lr
.L3V:
t 19,20,5
e 25,21,26,22,27,23
A 22,24
Ae 23,.Lr
.L3Q:
l 19,5,8
e 25,20,26,21,27,22
Fc
b .Lr
.p2align 4
.L3B:
En
Ce zr,16
L zr,32
i 26,zr,27
A 28,zr
.p2align 4
.L3w:
G7 7
Cr
FZ
K7
Ay 16,11
C1 17,12
Cq
V 16,zr
u 17,zr
Q 11,24,9,12
FN
e 23,16,24,17,9,25
G4 x19,x20,x21,x22,x23,x24,x25,1
GC x19,x20,x21,x22,x23,x24,x25
E 9,10,80
C 10,.L41
EK
P .L3G
o .L3L
EG
1:
Ak
2:
AR 15,22,12
3:
y 26,22,10,15,23,11,27,24
p 28,24,10,15,25,11
A8 22,25,10
i 23,zr,24
b .LI
.L3L:
EP
1:
t 19,20,5
2:
AR 15,21,12
3:
y 26,21,10,15,22,11,27,23
y 28,23,10,15,24,11,22,25
A8 23,25,10
A 24,zr
b .LI
.L3G:
Cp
b 2f
1:
l 19,5,8
2:
AR 15,20,12
3:
y 26,20,10,15,21,11,27,22
p 28,22,10,15,23,11
Gu
A8 24,25,10
.LI:
D 13,14,112
.Ls:
D 22,23,16
L 24,32
CE 6,.L3w
E 19,20,16
J 21,32
D 26,27,16
D 28,19,32
D 20,21,48
U 9,6
b .Lc
.L41:
c 9,2
P .L3R
o .L3W
Ak
e 26,22,27,23,28,24
A 22,25
i 23,zr,24
b .Ls
.L3W:
t 19,20,5
e 26,21,27,22,28,23
A 22,24
A 23,25
A 24,zr
b .Ls
.L3R:
l 19,5,8
e 26,20,27,21,28,22
Fc
A 24,25
b .Ls
.p2align 4
.L3C:
En
Ce zr,16
Ce zr,32
L zr,0
i 27,zr,28
.p2align 4
.L3x:
G7 8
Cr
E 10,11,16
E 12,13,32
J 14,0
K8
adcs x9,x12,xzr
Ay 16,13
C1 17,14
Cq
V 9,zr
V 16,zr
u 17,zr
m 10,4,32
Q 11,24,10,12
FN
A 23,9
A 24,16
A 9,17
G4 x19,x20,x21,x22,x23,x24,x9
Gm
A 25,9
GE x19,x20,x21,x22,x23,x24,x25,x26
E 9,10,80
C 10,.L42
EK
P .L3H
o .L3M
EG
1:
Ak
2:
AR 15,22,12
3:
y 27,22,10,15,23,11,28,24
y 21,24,10,15,25,11,22,26
A8 23,26,10
i 24,zr,25
b .LJ
.L3M:
EP
1:
t 19,20,5
2:
AR 15,21,12
3:
y 27,21,10,15,22,11,28,23
y 21,23,10,15,24,11,22,25
p 23,25,10,15,26,11
A8 24,26,10
Ae 25,.LJ
.L3H:
Cp
b 2f
1:
l 19,5,8
2:
AR 15,20,12
3:
y 27,20,10,15,21,11,28,22
p 21,22,10,15,23,11
Gu
p 24,25,10,15,26,11
A8 25,26,10
.LJ:
D 13,14,112
.Lt:
D 21,22,16
D 23,24,32
L 25,0
CE 6,.L3x
E 19,20,16
E 21,22,32
J 23,0
D 27,28,16
D 19,20,32
D 21,22,48
L 23,64
U 9,7
b .Lc
.L42:
c 9,2
P .L3S
o .L3X
Ak
e 27,22,28,23,21,24
A 22,25
A 23,26
i 24,zr,25
b .Lt
.L3X:
t 19,20,5
A 27,21
A 28,22
A 21,23
A 22,24
A 23,25
A 24,26
Ae 25,.Lt
.L3S:
l 19,5,8
A 27,20
A 28,21
A 21,22
Fc
A 24,25
A 25,26
b .Lt
.Lc:
E 13,14,112
add x10,sp,#16
.L3s:
R 19,10,8
Cp
b 2f
1:
l 19,5,8
2:
O 9,1
Y .L3s
C 14,.L3r
l 13,5,8
.L3r:
KM
E 25,26,176
E 23,24,160
E 21,22,144
E 19,20,128
E 27,28,192
E 29,30,208
Am 224
Z
.L3N:
A 0,zr
Z
Zz _w11_garner_crt_gen_asm
.align 4
_G _w10_pack_shoup_2w128_asm
C 2,.L47
Gq
D 27,28,64
F7
add x23,x19,x19
.L48:
M 8,28
Ke
Ep
Fr
CA 7,16,19,23
FT
d 29,.L48
E 27,28,64
GY
.L47:
Z
Zz _w10_pack_shoup_2w128_asm
_G _w10_pack_shoup_3w192_asm
C 2,.L49
E5
F7
F 23,24,3,32
A9 26,20,56
.L4a:
Gw
r 17,10,24,0,23,16,19,26
I 16,11,20
s 17,12,22,16,56,1,21,11
r 17,13,24,1,23,16,19,26
I 16,14,20
I 17,15,22
add x25,x17,x16,lsr #56
madd x2,x15,x21,x14
CT 28
I 17,8,24
C2 2,8,23
g 16,25,17
C9 2,16,19,26
I 16,9,20
s 17,10,22,16,56,3,21,9
r 17,11,24,3,23,16,19,26
I 16,12,20
s 17,13,22,16,56,4,21,12
r 17,14,24,4,23,16,19,26
A 25,15
CT 28
I 16,25,20
s 17,8,22,16,56,5,21,25
r 17,9,24,5,23,16,19,26
I 16,10,20
s 17,11,22,16,56,6,21,10
r 17,12,24,6,23,16,19,26
I 16,13,20
s 17,14,22,16,56,7,21,13
r 17,15,24,7,23,16,19,26
FT
d 29,.L4a
E0
.L49:
Z
Zz _w10_pack_shoup_3w192_asm
_G _w10_pack_shoup_4w256_asm
C 2,.L4b
E5
F7
F 23,24,3,32
F 25,26,3,48
A9 30,20,56
.L4c:
Gw
C6 17,10,24,0,23,16
r 17,11,26,0,25,16,19,30
I 16,12,20
s 17,13,22,16,56,1,21,12
C6 17,14,24,1,23,16
r 17,15,26,1,25,16,19,30
Ep
s 17,9,22,16,56,2,21,8
C6 17,10,24,2,23,16
r 17,11,26,2,25,16,19,30
I 16,12,20
s 17,13,22,16,56,3,21,12
C6 17,14,24,3,23,16
r 17,15,26,3,25,16,19,30
Ep
s 17,9,22,16,56,4,21,8
C6 17,10,24,4,23,16
r 17,11,26,4,25,16,19,30
I 16,12,20
s 17,13,22,16,56,5,21,12
C6 17,14,24,5,23,16
r 17,15,26,5,25,16,19,30
Ep
s 17,9,22,16,56,6,21,8
C6 17,10,24,6,23,16
r 17,11,26,6,25,16,19,30
I 16,12,20
s 17,13,22,16,56,7,21,12
C6 17,14,24,7,23,16
r 17,15,26,7,25,16,19,30
FT
d 29,.L4c
E0
.L4b:
Z
Zz _w10_pack_shoup_4w256_asm
_F w10_pw_mul_shoup_ls64
C 3,.L4g
E2
L 3,96
e 17,0,19,1,29,2
A 28,4
A9 30,3,3
C 30,.L4h
.p2align 4
.L4f:
CP
CP
CP
CP
CP
CP
CP
CP
d 30,.L4f
.L4h:
J 30,96
and x30,x30,#7
C 30,.L4d
.L4e:
CP
d 30,.L4e
.L4d:
EN
.L4g:
Z
Zz w10_pw_mul_shoup_ls64
_F _w10_4ary_pw_loo_asm
ldr x8,[sp]
J 9,8
C 9,.L45
J 10,16
J 11,24
E2
L 9,96
G3
e 26,6,27,7,28,8
A 19,10
A 30,11
A9 29,9,1
C 29,.L46
.p2align 4
.L44:
Ap 0,1,25,16
Ap 2,3,26,16
Ap 4,5,27,16
Ap 6,7,28,16
w 16,0,2,8,17
w 16,1,3,9,17
w 16,4,6,10,17
w 16,5,7,11,17
w 16,8,10,12,17
w 16,9,11,13,17
t 12,13,20
w 16,2,10,12,17
w 16,3,11,13,17
t 12,13,21
w 16,0,10,12,17
w 16,1,11,13,17
t 12,13,22
w 16,8,6,12,17
w 16,9,7,13,17
t 12,13,23
w 16,8,4,12,17
w 16,9,5,13,17
t 12,13,24
d 29,.L44
.L46:
J 9,96
tbz x9,#0,.L43
R 0,25,8
R 1,26,8
R 2,27,8
R 3,28,8
w 16,0,1,4,17
w 16,2,3,5,17
w 16,4,5,6,17
l 6,20,8
w 16,1,5,6,17
l 6,21,8
w 16,0,5,6,17
l 6,22,8
w 16,4,3,6,17
l 6,23,8
w 16,4,2,6,17
l 6,24,8
.L43:
EN
.L45:
Z
Zz _w10_4ary_pw_loo_asm
_F _w16_u_bitpack_shoup_asm
C 1,.LV
C 3,.LV
E9 1344
D 19,20,0
D 21,22,16
D 23,24,32
D 25,26,48
D 27,28,64
D 29,30,80
D 0,1,96
D 2,3,112
D 4,5,128
add x9,sp,#271
and x9,x9,#-64
L 9,168
Ce zr,176
E8 10,2,64,.L4T,64
X .L4S
Cu
b .LS
.L4T:
Ae 11,.LS
.L4S:
U 11,-1
.LS:
L 11,144
E8 10,2,128,.L4V,64
X .L4U
Cu
b .LT
.L4V:
Ae 11,.LT
.L4U:
U 11,-1
.LT:
L 11,152
E8 10,2,192,.L4X,64
X .L4W
Cu
b .LU
.L4X:
Ae 11,.LU
.L4W:
U 11,-1
.LU:
L 11,160
c 2,128
b.ls .L4k
c 2,192
b.hi .L4I
b .L4w
.p2align 4
.L4k:
Fd
P .L4q
.L4j:
FU
J 4,144
Fe
.L4l:
CR 3,6,10,63,11
C 10,.L4n
Ec
m 15,11,16
F9
b .L4o
.L4n:
n 8,13,11
.L4o:
Ac 13,4
stp x8,x13,[x6],#16
G 3,2
d 7,.L4l
L 3,176
Eu
J 29,184
lsl x29,x29,#3
.L4m:
Gn
R 24,27,8
G 24,29
J 30,168
U 25,4
.L4i:
M 8,30
Ke
CT 30
I 16,8,20
Fr
CA 7,16,19,23
T 0,24
H 30,64
H 24,64
d 25,.L4i
d 28,.L4m
F6
b.ls .L4j
.L4q:
FG
.L4p:
CR 6,6,10,63,11
C 10,.L4t
Ec
m 15,11,16
Gz
b .L4r
.L4t:
n 8,9,11
.L4r:
J 10,144
Ac 9,10
Eu
.L4s:
Gn
I 16,8,20
s 17,9,22,16,56,2,21,8
CA 2,16,19,23
FY
d 28,.L4s
Ff
CE 7,.L4p
b .Ld
.p2align 4
.L4w:
Fd
P .L4C
.L4v:
FU
E 4,5,144
Fe
.L4x:
CR 3,6,10,63,11
C 10,.L4z
E4
F9
p 14,15,10,9,16,12
b .L4A
.L4z:
n 8,13,11
m 14,11,16
.L4A:
Ac 13,4
Ac 14,5
stp x8,x13,[x6]
str x14,[x6,#16]
H 6,24
G 3,2
d 7,.L4x
L 3,176
Eu
.L4y:
GP
GM
.L4u:
K3
C9 0,16,19,20
I 16,11,20
I 17,12,22
AZ 16,17,1,12,21,11,13,24,23
C9 1,16,19,20
A 25,14
L 15,192
CT 30
J 17,192
A 2,25
A 3,17
I 16,2,20
I 17,3,22
G 16,17
C2 2,3,21
r 17,8,24,2,23,16,19,20
I 16,9,20
I 17,10,22
AZ 16,17,3,10,21,9,11,24,23
C9 3,16,19,20
ER
AZ 16,17,4,13,21,12,14,24,23
C9 4,16,19,20
A 25,15
CT 30
I 16,25,20
I 17,8,22
AZ 16,17,5,8,21,25,9,24,23
C9 5,16,19,20
I 16,10,20
I 17,11,22
AZ 16,17,6,11,21,10,12,24,23
C9 6,16,19,20
I 16,13,20
I 17,14,22
AZ 16,17,7,14,21,13,15,24,23
C9 7,16,19,20
Gp
Y .L4u
d 28,.L4y
F6
b.ls .L4v
.L4C:
FG
.L4B:
CR 6,6,10,63,11
C 10,.L4F
E4
Gz
lsr x10,x15,x10
lsl x11,x16,x12
C4 10,11
b .L4D
.L4F:
n 8,9,11
m 10,11,16
.L4D:
E 11,12,144
Ac 9,11
Ac 10,12
Eu
.L4E:
GP
GZ
C9 2,16,19,20
FY
d 28,.L4E
Ff
CE 7,.L4B
b .Ld
.p2align 4
.L4I:
Fd
P .L4O
.L4H:
FU
J 4,160
Fe
.L4J:
CR 3,6,10,63,11
C 10,.L4L
E4
m 17,11,32
F9
p 14,15,10,9,16,12
p 15,16,10,9,17,12
b .L4M
.L4L:
n 8,13,11
F 14,15,11,16
.L4M:
Ac 15,4
stp x8,x13,[x6]
AM 14,15,6,16
H 6,32
G 3,2
d 7,.L4J
L 3,176
J 16,128
L 16,192
F8
.L4K:
G1
GM
.L4G:
K3
r 17,11,26,0,25,16,19,20
ER
AZ 16,17,1,13,21,12,14,24,23
r 17,15,26,1,25,16,19,20
CT 30
KW
ER
AZ 16,17,3,13,21,12,14,24,23
r 17,15,26,3,25,16,19,20
CT 30
Em
AZ 16,17,4,9,21,8,10,24,23
r 17,11,26,4,25,16,19,20
ER
AZ 16,17,5,13,21,12,14,24,23
r 17,15,26,5,25,16,19,20
CT 30
Em
AZ 16,17,6,9,21,8,10,24,23
r 17,11,26,6,25,16,19,20
ER
AZ 16,17,7,13,21,12,14,24,23
r 17,15,26,7,25,16,19,20
Gp
Y .L4G
d 28,.L4K
F6
b.ls .L4H
.L4O:
FG
.L4N:
CR 6,6,10,63,11
C 10,.L4R
E4
m 17,11,32
p 8,13,10,9,14,12
y 9,14,10,11,15,12,3,16
A8 11,16,10
lsl x12,x17,x12
C4 11,12
A 10,3
b .L4P
.L4R:
n 8,9,11
ldp x10,x11,[x11,#16]
.L4P:
J 12,160
Ac 11,12
J 16,128
L 16,192
F8
.L4Q:
G1
KW
FY
d 28,.L4Q
Ff
CE 7,.L4N
.Ld:
E 27,28,64
E 25,26,48
E 23,24,32
E 21,22,16
E 19,20,0
E 29,30,80
Am 1344
.LV:
Z
Zz _w16_u_bitpack_shoup_asm
_F _w12_b15_apply_r0_128_ls64_asm
Aw 14,1,0
b.ls .L2E
AW 10,2
A 9,0
A 12,30
.L2s:
O 14,2048
P .L2n
.p2align 4
.L2I:
.rept 32
KR
.endr
C 14,.Ll
O 14,2048
X .L2I
.L2n:
H 14,2048
.L4Y:
O 14,64
P .L2m
.L2z:
KR
C 14,.Ll
O 14,64
X .L2z
.L2m:
H 14,64
.L2A:
R 0,9,8
K 10,0
O 14,8
Y .L2A
.Ll:
br x12
.L0:
c 14,64
X .L2s
O 14,16
P .L2O
.L2Q:
Ap 0,1,9,16
K 10,0
K 10,1
C 14,.Ll
O 14,16
X .L2Q
.L2O:
CK 0,9
K 10,0
br x12
.Ly:
Aq 0,1,-32
L 12,16
EM
b .L0
1:
Ek
b .L0
2:
J 12,16
Am 32
br x12
.L6:
Aq 0,1,-80
KY
L 12,64
EM
b .L0
1:
Ek
b .L0
2:
J 12,64
Gx
.L2k:
Aq 12,zr,-16
A 17,19
adr x12,1f
b .Lk
1:
A 17,27
adr x12,2f
b .Lk
2:
A 17,29
adr x12,3f
b .Lk
3:
A 17,30
ldp x12,xzr,[sp],#16
.Lk:
AC 13,17
h 9,8,17,3,14,11
AY 14
h 0,15,17,3,1,16
h 2,23,13,3,3,24
h 4,25,13,3,5,26
.L2w:
z 6,1,0
z 7,3,2
z 13,5,4
c 14,16
CX 6
CX 7
CX 13
Y .L2f
CF 9,14
CF 0,1
CF 2,3
CF 4,5
K 10,9
K 10,14
G6
br x12
.L2f:
Aq 0,6,-64
D 2,7,16
D 4,13,32
L 12,48
EM
b .L0
1:
E 9,14,0
c 14,0
b.le 2f
adr x12,2f
b .L0
2:
E 9,14,16
c 14,0
b.le 3f
adr x12,3f
b .L0
3:
E 9,14,32
c 14,0
b.le 4f
adr x12,4f
b .L0
4:
J 12,48
Am 64
br x12
.L2x:
Aq 2,3,-128
D 4,5,16
D 6,7,32
D 8,9,48
D 11,13,64
D 14,15,80
D 16,17,96
L 12,112
A 9,0
Aw 14,1,0
b.ls 1f
adr x12,1f
b .L0
1:
E 9,14,0
AY 14
b.ls 2f
adr x12,2f
b .L0
2:
E 9,14,16
AY 14
b.ls 3f
adr x12,3f
b .L0
3:
E 9,14,32
AY 14
b.ls 4f
adr x12,4f
b .L0
4:
E 9,14,48
AY 14
b.ls 5f
adr x12,5f
b .L0
5:
E 9,14,64
AY 14
b.ls 6f
adr x12,6f
b .L0
6:
E 9,14,80
AY 14
b.ls 7f
adr x12,7f
b .L0
7:
E 9,14,96
AY 14
b.ls 8f
adr x12,8f
b .L0
8:
J 12,112
Am 128
br x12
.L2E:
Z
Zz _w12_b15_apply_r0_128_ls64_asm
_F _w12_b15_apply_shift_128_ls64_asm
Aw 14,1,0
b.ls .L2B
AW 10,2
e 13,3,9,0,12,30
.L2t:
O 14,2048
P .L2o
.p2align 4
.L2N:
.rept 32
M 0,9
Gg
.endr
C 14,.Lm
O 14,2048
X .L2N
.L2o:
H 14,2048
.L4Z:
O 14,64
P .L2l
.L2y:
M 0,9
Gg
C 14,.Lm
O 14,64
X .L2y
.L2l:
H 14,64
.L2D:
R 0,9,8
Fg
O 14,8
Y .L2D
.Lm:
br x12
.Lf:
c 14,64
X .L2t
O 14,16
P .L2K
.L2L:
Ap 0,1,9,16
Fg
G 1,13
K 10,1
C 14,.Lm
O 14,16
X .L2L
.L2K:
CK 0,9
Fg
br x12
.Lx:
Aq 0,1,-32
L 12,16
EM
b .Lf
1:
Ek
b .Lf
2:
J 12,16
Am 32
br x12
.Le:
Aq 0,1,-80
D 12,13,64
A 13,24
b .L2e
.L4:
Aq 0,1,-80
D 12,13,64
A 13,30
.L2e:
KY
EM
b .Lf
1:
Ek
b .Lf
2:
E 12,13,64
Gx
.L2B:
Z
Zz _w12_b15_apply_shift_128_ls64_asm
_F _w12_b15_soa_snap_ls64_asm
C 2,.Lg
CK 15,1
CW 15,0,2,3
e 9,1,10,0,11,2
O 11,64
P .L2p
.p2align 4
.L2v:
.rept 8
KU
.endr
O 11,64
X .L2v
.L2p:
EA 11,64,.Lg
.L50:
O 11,8
P .L2q
.L2F:
KU
O 11,8
X .L2F
.L2q:
EA 11,8,.Lg
O 11,2
P .L2j
.L2C:
Ap 0,1,9,16
stp x0,x1,[x10],#16
O 11,2
X .L2C
.L2j:
EA 11,2,.Lg
CK 0,9
str x0,[x10]
.Lg:
Z
Zz _w12_b15_soa_snap_ls64_asm
_F _w12_b15_soa_z12_1span_line_asm
C 3,.L2G
E5
z 19,0,2
e 20,1,21,2,22,4
A 23,5
x 27,22,21,3
x 28,23,21,3
A 24,3
AW 10,6
A9 26,24,5
C 26,.L2M
.p2align 4
.L2W:
.rept 8
Az 25,19,20
b.mi 1f
W 25,21
1:
Az 29,25,20
b.mi 2f
W 29,21
2:
KZ
3:
AC 12,19
h 0,27,19,3,1,28
S 0,1
h 2,22,12,3,3,23
ccmp x2,x3,#0,hs
AC 12,25
AX 4,27,25,3,5,28,0
AX 6,22,12,3,7,23,0
AC 12,29
AX 8,27,29,3,9,28,0
AX 11,22,12,3,13,23,0
AC 12,30
AX 14,27,30,3,15,28,0
AX 16,22,12,3,17,23,0
EU
b .L2x
9:
Ka
4:
.endr
d 26,.L2W
.L2M:
ands x24,x24,#31
o .L2T
.L2U:
AC 25,19
h 9,27,19,3,14,28
AY 14
h 0,22,25,3,1,23
EC
adr x12,9f
b .Ly
8:
Ca
9:
Km
1:
O 24,1
Y .L2U
.L2T:
g 0,19,21
E0
.L2G:
Z
Zz _w12_b15_soa_z12_1span_line_asm
_F _w12_b15_soa_z12_2span_line_asm
C 3,.L2P
E5
z 19,0,2
e 20,1,21,2,22,3
F 23,24,4,0
F 25,26,4,16
x 8,23,21,3
x 11,24,21,3
x 15,25,21,3
x 16,26,21,3
AW 10,5
A9 28,22,5
C 28,.L2H
.p2align 4
.L2S:
.rept 8
Az 27,19,20
b.mi 1f
W 27,21
1:
Az 29,27,20
b.mi 2f
W 29,21
2:
KZ
3:
AC 12,19
h 0,8,19,3,1,11
S 0,1
h 2,15,19,3,3,16
Eg
FW 27,11,15
Eg
FW 29,11,15
Eg
FW 30,11,15
Eg
EU
b .L2k
9:
Ka
4:
.endr
d 28,.L2S
.L2H:
ands x22,x22,#31
o .L2V
.L2R:
AC 27,19
h 9,8,19,3,14,11
AY 14
h 0,15,19,3,1,16
ccmp x0,x1,#0,ls
h 2,23,27,3,3,24
ccmp x2,x3,#0,hs
AX 4,25,27,3,5,26,0
EU
b .L2w
9:
Km
1:
d 22,.L2R
.L2V:
g 0,19,21
E0
.L2P:
Z
Zz _w12_b15_soa_z12_2span_line_asm
_F _w12_b15_soa_z3_all1_line_asm
C 3,.L3l
E2
L 0,96
n 19,20,0
m 21,0,16
W 19,2
W 20,2
W 21,2
e 22,1,23,2,24,4
A 25,5
x 8,24,23,3
x 11,25,23,3
n 26,27,6
A 28,3
AW 10,7
O 28,32
P .L3k
.p2align 4
.L3p:
.rept 32
AC 29,19
Ft
EU
b .Lw
9:
Cw
1:
Cx
2:
Cy
3:
.endr
O 28,32
X .L3p
.L3k:
EA 28,32,.L3o
.L3m:
AC 29,19
Ft
EU
b .Lw
9:
Cw
1:
Cx
2:
Cy
3:
d 28,.L3m
.L3o:
F2
.L3l:
Z
.Lw:
z 17,3,2
c 13,16
CX 17
z 13,5,4
z 17,7,6
CX 13
CX 17
z 13,14,9
z 17,16,15
CX 13
CX 17
Y .L2g
CF 0,1
CF 2,3
K 10,0
K 10,1
K 10,2
K 10,3
CF 4,5
CF 6,7
G 4,26
K 10,4
G 5,26
K 10,5
G 6,26
K 10,6
G 7,26
K 10,7
CF 9,14
CF 15,16
G 9,27
K 10,9
G 14,27
K 10,14
G 15,27
K 10,15
G 16,27
K 10,16
br x12
.L2g:
Aq 4,5,-80
D 6,7,16
D 9,14,32
D 15,16,48
L 12,64
A 9,0
z 14,1,0
A 0,2
z 1,3,2
adr x12,.L2r
b .Ly
.L2r:
E 9,14,0
E 0,1,16
W 14,9
W 1,0
A 13,26
adr x12,.L2u
b .Lx
.L2u:
E 9,14,32
E 0,1,48
W 14,9
W 1,0
A 13,27
J 12,64
Am 80
b .Lx
Zz _w12_b15_soa_z3_all1_line_asm
_F _w12_b15_soa_z3_r0_2s_line_asm
C 3,.L3n
Gk
P .L03
.p2align 4
.L1V:
.rept 32
Ee
b .L6
8:
Ca
9:
Kn
8:
Ca
9:
K9
8:
Ed
9:
AC 29,21
Ef
8:
Cn
9:
Cw
1:
Cx
2:
Cy
3:
.endr
J 0,104
O 0,32
L 0,104
X .L1V
.L03:
J 0,104
EA 0,32,.L1Y
L 0,104
.L1W:
Ee
b .L6
8:
Ca
9:
Kn
8:
Ca
9:
K9
8:
Ed
9:
AC 29,21
Ef
8:
Cn
9:
Cw
1:
Cx
2:
Cy
3:
J 0,104
O 0,1
L 0,104
Y .L1W
.L1Y:
F2
.L3n:
Z
Zz _w12_b15_soa_z3_r0_2s_line_asm
_F _w12_b15_soa_z3_r2_2s_line_asm
C 3,.L3q
Gk
P .L2J
.p2align 4
.L1U:
.rept 32
Ee
b .L6
8:
Ca
9:
KA
8:
Ed
9:
KC
8:
Cn
9:
Ef
8:
Cn
9:
Cw
1:
Cx
2:
Cy
3:
.endr
J 0,104
O 0,32
L 0,104
X .L1U
.L2J:
J 0,104
EA 0,32,.L1Z
L 0,104
.L1X:
Ee
b .L6
8:
Ca
9:
KA
8:
Ed
9:
KC
8:
Cn
9:
Ef
8:
Cn
9:
Cw
1:
Cx
2:
Cy
3:
J 0,104
O 0,1
L 0,104
Y .L1X
.L1Z:
F2
.L3q:
Z
Zz _w12_b15_soa_z3_r2_2s_line_asm
_F _w12_b1_p2_nondiv_asm
F 1,2,0,0
F 3,4,0,16
F 5,6,0,32
eor x3,x3,x4
eor x3,x3,x5
eor x1,x1,x3
eor x2,x2,x3
eor x6,x6,x3
C4 1,2
C4 1,6
and x0,x1,#1
Z
Zz _w12_b1_p2_nondiv_asm
