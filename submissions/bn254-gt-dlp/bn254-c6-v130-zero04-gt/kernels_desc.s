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
.Ldr_\k:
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
.Ldr_3:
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
.altmacro
.macro DX_T k
.Ldx_\k:
mov x3,#\k
b .L48
.endm
//@seg d_exact_tramp
.set _dxk,11
.rept 9
DX_T %_dxk
.set _dxk,_dxk-1
.endr
//@end
.noaltmacro
.macro S5L o
ldr x4,[x14,#\o]
ldr x5,[x15,#\o]
subs x6,x4,x5
cset x7,lo
subs x6,x6,x0
cinc x0,x7,lo
str x6,[x13,#\o]
.endm
.macro NEG3
subs x10,xzr,x10
cset x7,ne
subs x11,xzr,x11
cset x8,ne
subs x11,x11,x7
cinc x8,x8,lo
sub x12,xzr,x12
sub x12,x12,x8
.endm
.macro CPY5
ldp x4,x5,[x13]
stp x4,x5,[x14]
ldp x4,x5,[x13,#16]
stp x4,x5,[x14,#16]
ldr x4,[x13,#32]
str x4,[x14,#32]
.endm
//@seg d_exact
.L78:
cmp x4,#64
b.hs .L30
cbz x4,.L24
mov x5,#64
sub x5,x5,x4
lsr x0,x10,x4
lsl x7,x11,x5
orr x0,x0,x7
ret
.L24:
mov x0,x10
ret
.L30:
sub x4,x4,#64
cbz x4,.L27
mov x5,#64
sub x5,x5,x4
lsr x0,x11,x4
lsl x7,x12,x5
orr x0,x0,x7
ret
.L27:
mov x0,x11
ret
.L76:
lsr x5,x4,#6
and x4,x4,#63
add x8,sp,#3936
ldr x0,[x8,x5,lsl #3]
cbz x4,.L7
add x5,x5,#1
cmp x5,#5
b.hs .L11
ldr x7,[x8,x5,lsl #3]
mov x9,#64
sub x9,x9,x4
lsr x0,x0,x4
lsl x7,x7,x9
orr x0,x0,x7
ret
.L11:
lsr x0,x0,x4
.L7:
ret
.L43:
ldp x4,x5,[x24,#32]
ldp x6,x7,[x24,#48]
add x11,sp,#4032
mul x8,x1,x4
umulh x9,x1,x4
str x8,[x11]
mul x8,x1,x5
umulh x10,x1,x5
adds x8,x8,x9
cinc x9,x10,hs
str x8,[x11,#8]
mul x8,x1,x6
umulh x10,x1,x6
adds x8,x8,x9
cinc x9,x10,hs
str x8,[x11,#16]
mul x8,x1,x7
umulh x10,x1,x7
adds x8,x8,x9
cinc x9,x10,hs
stp x8,x9,[x11,#24]
ret
.L82:
ldr x4,[x14,#32]
ldr x5,[x15,#32]
cmp x4,x5
b.ne .L16
ldr x4,[x14,#24]
ldr x5,[x15,#24]
cmp x4,x5
b.ne .L16
ldr x4,[x14,#16]
ldr x5,[x15,#16]
cmp x4,x5
b.ne .L16
ldr x4,[x14,#8]
ldr x5,[x15,#8]
cmp x4,x5
b.ne .L16
ldr x4,[x14]
ldr x5,[x15]
cmp x4,x5
.L16:
ret
.L77:
mov x0,#0
ldr x4,[x14]
ldr x5,[x15]
subs x6,x4,x5
cset x0,lo
str x6,[x13]
S5L 8
S5L 16
S5L 24
S5L 32
ret
.L84:
str x30,[sp,#3832]
mul x4,x2,x2
umulh x5,x2,x2
mul x8,x2,x3
umulh x9,x2,x3
adds x5,x5,x8
cset x10,hs
adds x5,x5,x8
cinc x10,x10,hs
mul x6,x3,x3
umulh x7,x3,x3
adds x6,x6,x9
cset x11,hs
adds x6,x6,x9
cinc x11,x11,hs
adds x6,x6,x10
cinc x11,x11,hs
add x7,x7,x11
add x15,sp,#4032
lsl x8,x4,#38
lsr x9,x4,#26
lsl x10,x5,#38
orr x9,x9,x10
stp x8,x9,[x15]
lsr x8,x5,#26
lsl x10,x6,#38
orr x8,x8,x10
lsr x9,x6,#26
lsl x10,x7,#38
orr x9,x9,x10
stp x8,x9,[x15,#16]
lsr x8,x7,#26
str x8,[x15,#32]
add x13,sp,#3936
add x14,sp,#3984
bl .L77
cbnz x0,.L4
add x13,sp,#3936
add x14,sp,#3888
CPY5
ldr x4,[x24,#64]
add x4,x4,#20
bl .L76
ldr x5,[x24,#72]
udiv x12,x0,x5
.L19:
lsl x1,x12,#20
bl .L43
add x14,sp,#3888
add x15,sp,#4032
bl .L82
b.hs .L20
sub x12,x12,#1
b .L19
.L20:
add x13,sp,#3936
add x14,sp,#3888
add x15,sp,#4032
bl .L77
ldr x4,[x24,#64]
bl .L76
ldr x5,[x24,#72]
udiv x0,x0,x5
lsl x12,x12,#20
add x12,x12,x0
.L85:
mov x1,x12
bl .L43
add x14,sp,#3888
add x15,sp,#4032
bl .L82
b.hs .L86
sub x12,x12,#1
b .L85
.L86:
add x13,sp,#3936
add x14,sp,#3888
add x15,sp,#4032
bl .L77
ldp x4,x5,[x24,#32]
ldp x6,x7,[x24,#48]
add x15,sp,#4032
stp x4,x5,[x15]
stp x6,x7,[x15,#16]
str xzr,[x15,#32]
add x14,sp,#3936
bl .L82
b.lo .L21
add x12,x12,#1
mov x1,x12
bl .L43
b .L86
.L21:
mov x0,#1
mov x1,x12
ldr x30,[sp,#3832]
ret
.L4:
mov x0,#0
mov x1,#0
ldr x30,[sp,#3832]
ret
.Lx_eval:
str x30,[sp,#3824]
mov x10,#0
mov x11,#0
mov x12,#0
add x13,x20,#1
.L34:
cmp x13,#12
b.ge .L42
cmp x13,#4
b.ge .L61
cmp x13,#3
b.eq .L80
add x8,sp,#3784
ldr x9,[x8,x13,lsl #3]
b .L67
.L80:
ldr x9,[sp,#24]
b .L67
.L61:
add x8,sp,#32
ldr x9,[x8,x13,lsl #3]
.L67:
cbz x9,.L36
add x8,x24,#128
lsl x7,x13,#4
add x8,x8,x7
ldp x4,x5,[x8]
lsr x14,x9,#63
lsr x15,x5,#63
eor x14,x14,x15
cmp x9,#0
cneg x9,x9,mi
cbz x15,.L64
subs x4,xzr,x4
cset x7,ne
sub x5,xzr,x5
sub x5,x5,x7
.L64:
mul x6,x4,x9
umulh x15,x4,x9
mul x7,x5,x9
umulh x8,x5,x9
adds x7,x7,x15
cinc x8,x8,hs
cbnz x14,.L25
adds x10,x10,x6
cset x15,hs
adds x11,x11,x7
cset x14,hs
adds x11,x11,x15
cinc x14,x14,hs
add x12,x12,x8
add x12,x12,x14
b .L36
.L25:
subs x10,x10,x6
cset x15,lo
subs x11,x11,x7
cset x14,lo
subs x11,x11,x15
cinc x14,x14,lo
sub x12,x12,x8
sub x12,x12,x14
.L36:
add x13,x13,#1
b .L34
.L42:
NEG3
lsr x19,x12,#63
cbz x19,.L63
NEG3
.L63:
ldr x4,[x24,#16]
bl .L78
ldr x5,[x24,#24]
udiv x17,x0,x5
.L50:
ldp x4,x5,[x24]
mul x6,x17,x4
umulh x7,x17,x4
mul x8,x17,x5
umulh x9,x17,x5
adds x7,x7,x8
cinc x9,x9,hs
cmp x12,x9
b.hi .L47
b.lo .L38
cmp x11,x7
b.hi .L47
b.lo .L38
cmp x10,x6
b.hs .L47
.L38:
sub x17,x17,#1
b .L50
.L47:
subs x2,x10,x6
cset x14,lo
subs x3,x11,x7
cset x15,lo
subs x3,x3,x14
cinc x15,x15,lo
sub x13,x12,x9
sub x13,x13,x15
.L66:
ldp x4,x5,[x24]
cbnz x13,.L35
cmp x3,x5
b.hi .L35
b.lo .L39
cmp x2,x4
b.lo .L39
.L35:
add x17,x17,#1
subs x2,x2,x4
cset x14,lo
subs x3,x3,x5
cset x15,lo
subs x3,x3,x14
cinc x15,x15,lo
sub x13,x13,x15
b .L66
.L39:
cbz x19,.L69
orr x14,x2,x3
cbz x14,.L29
neg x17,x17
sub x17,x17,#1
ldp x4,x5,[x24]
subs x2,x4,x2
cset x14,lo
sub x3,x5,x3
sub x3,x3,x14
b .L69
.L29:
neg x17,x17
.L69:
add x8,sp,#3840
str x17,[x8]
stp x2,x3,[x8,#8]
mov x1,x21
bl .L43
add x13,sp,#4032
add x14,sp,#3984
CPY5
mov x23,#0
mov x19,#0
cmp x20,#0
cset x14,eq
str x14,[sp,#3864]
add x8,sp,#3840
ldp x2,x3,[x8,#8]
orr x4,x2,x3
cbnz x4,.L88
mov x4,#1
lsl x4,x4,#38
cmp x21,x4
b.ne .L88
ldr x4,[x24,#80]
cbz x4,.L88
ldr x17,[sp,#3840]
sub x5,x17,#1
cbz x22,.L74
ldr x14,[sp,#3864]
cmp x5,x14
b.lt .L88
.L74:
mov x19,x5
str xzr,[x25,#56]
mov x23,#1
.L88:
ldr x17,[sp,#3840]
cbz x22,.L55
ldr x14,[sp,#3864]
cmp x17,x14
b.lt .L89
.L55:
add x8,sp,#3840
ldp x2,x3,[x8,#8]
bl .L84
cbz x0,.L89
ldr x17,[sp,#3840]
cbnz x23,.L72
mov x19,x17
str x1,[x25,#56]
mov x23,#1
b .L89
.L72:
str x1,[x25,#8]
mov x23,#2
.L89:
ldr x17,[sp,#3840]
add x5,x17,#1
cbz x22,.L68
ldr x14,[sp,#3864]
cmp x5,x14
b.lt .L73
.L68:
ldp x4,x5,[x24]
add x8,sp,#3840
ldp x6,x7,[x8,#8]
subs x2,x4,x6
cset x8,lo
sub x3,x5,x7
sub x3,x3,x8
bl .L84
cbz x0,.L73
ldr x17,[sp,#3840]
add x5,x17,#1
cbz x23,.L57
cmp x23,#1
b.eq .L71
str x1,[x25,#16]
mov x23,#3
b .L73
.L57:
mov x19,x5
str x1,[x25,#56]
mov x23,#1
b .L73
.L71:
str x1,[x25,#8]
mov x23,#2
.L73:
ldr x30,[sp,#3824]
ret
.L48:
mov x20,x3
cmp x20,#3
b.ne .L81
ldr x4,[sp,#16]
tst x4,#7
b.ne .L83
.L81:
ldr x24,[sp,#8]
add x24,x24,x20,lsl #9
add x25,sp,#3008
add x25,x25,x20,lsl #6
ldr x4,[x25]
cbnz x4,.L46
ldr x21,[x30,#16]
mov x22,#1
add x13,x20,#1
add x8,sp,#32
.L62:
cmp x13,#12
b.ge .L58
ldr x9,[x8,x13,lsl #3]
cbz x9,.L60
mov x22,#0
b .L58
.L60:
add x13,x13,#1
b .L62
.L58:
str x22,[x25,#24]
bl .Lx_eval
cbz x23,.L22
ldr x8,[x24,#88]
add x30,sp,x8
add x4,x19,x23
sub x4,x4,#1
str x4,[x30,#96]
sub x5,x23,#1
str x5,[x25]
mov x0,x19
ldr x19,[x25,#56]
b .L28
.L46:
sub x4,x4,#1
str x4,[x25]
ldr x19,[x25,#8]
ldr x5,[x25,#16]
str x5,[x25,#8]
ldr x8,[x24,#88]
add x30,sp,x8
.L28:
cmp x20,#3
b.eq .L87
add x8,sp,#32
str x0,[x8,x20,lsl #3]
b .L70
.L87:
str x0,[sp,#24]
.L70:
cmp x20,#4
b.lt .L51
ldr x4,[sp]
sub x5,x20,#1
lsr x4,x4,x5
tbz x4,#0,.L51
ldr x8,[x24,#96]
add x9,sp,x8
str x19,[x9,#16]
ldp x12,x13,[x30,#80]
ldp x14,x15,[x30,#128]
madd x12,x0,x14,x12
madd x13,x0,x15,x13
stp x12,x13,[x9,#80]
mov x30,x9
ldr x9,[x24,#112]
br x9
.L51:
ldr x10,[sp,#8]
sub x11,x20,#1
add x11,x10,x11,lsl #9
add x11,x11,#360
mov x14,#0
add x13,x20,#1
add x8,sp,#32
.L52:
cmp x13,#12
b.ge .L49
ldr x9,[x8,x13,lsl #3]
ldr x7,[x11,x13,lsl #3]
msub x14,x7,x9,x14
add x13,x13,#1
b .L52
.L49:
str x14,[x30,#24]
cmp x20,#3
b.ne .L15
add x11,x10,#512
add x11,x11,#360
add x12,x10,#360
mov x14,#0
mov x15,#0
mov x13,#4
.L44:
cmp x13,#12
b.ge .L40
ldr x9,[x8,x13,lsl #3]
ldr x7,[x11,x13,lsl #3]
msub x14,x7,x9,x14
ldr x7,[x12,x13,lsl #3]
msub x15,x7,x9,x15
add x13,x13,#1
b .L44
.L40:
stp x14,x15,[x30,#40]
.L15:
ldr x12,[x24,#104]
ld64b x4,[x30]
mov x6,x19
br x12
.L22:
ldr x9,[x24,#120]
br x9
.L83:
ldr x21,[x30,#16]
mov x22,#1
mov x13,#4
add x8,sp,#32
.L79:
cmp x13,#12
b.ge .L26
ldr x9,[x8,x13,lsl #3]
cbz x9,.L17
mov x22,#0
b .L26
.L17:
add x13,x13,#1
b .L79
.L26:
mov x20,#3
.L5:
ldr x24,[sp,#8]
add x24,x24,x20,lsl #9
add x25,sp,#3008
add x25,x25,x20,lsl #6
str x22,[x25,#24]
str x21,[x25,#32]
ldr x4,[sp,#16]
lsr x4,x4,x20
tbz x4,#0,.L45
bl .Lx_eval
cbz x23,.L41
add x4,x19,x23
sub x4,x4,#1
stp x19,x4,[x25,#40]
sub x5,x23,#1
str x5,[x25]
mov x0,x19
ldr x19,[x25,#56]
b .L14
.L45:
mov x10,#0
add x13,x20,#1
.L23:
cmp x13,#12
b.ge .L2
cmp x13,#4
b.ge .L8
cmp x13,#3
b.eq .L12
add x8,sp,#3784
ldr x9,[x8,x13,lsl #3]
b .L3
.L12:
ldr x9,[sp,#24]
b .L3
.L8:
add x8,sp,#32
ldr x9,[x8,x13,lsl #3]
.L3:
add x8,x24,#360
ldr x7,[x8,x13,lsl #3]
msub x10,x7,x9,x10
add x13,x13,#1
b .L23
.L2:
str x10,[x25,#56]
ldr x9,[x24,#320]
umulh x12,x21,x9
ldr x13,[x16,x12,lsl #3]
ldr x11,[x24,#328]
add x5,x10,x11
add x5,x5,x13
asr x5,x5,#32
cbnz x22,.L37
mov x4,#1
lsl x4,x4,#32
sub x4,x4,#1
sub x4,x4,x11
add x4,x10,x4
sub x4,x4,x13
asr x4,x4,#32
b .L33
.L37:
cmp x20,#0
cset x4,eq
.L33:
cmp x4,x5
b.gt .L41
stp x4,x5,[x25,#40]
mov x0,x4
.L0:
cbz x20,.L1
ldr x10,[x25,#56]
subs x3,x10,x0,lsl #32
cneg x3,x3,mi
ldr x4,[x24,#328]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
ldr x5,[x24,#336]
umulh x3,x3,x5
ldr x6,[x25,#32]
subs x19,x6,x3
b.lo .L13
b .L14
.L1:
mov x19,#0
.L14:
cmp x20,#3
b.eq .L32
add x8,sp,#3784
str x0,[x8,x20,lsl #3]
b .L10
.L32:
str x0,[sp,#24]
.L10:
cbz x20,.L18
ldr x22,[x25,#24]
cbz x0,.L31
mov x22,#0
.L31:
mov x21,x19
sub x20,x20,#1
b .L5
.L18:
ldr x10,[sp,#8]
ldr x2,[x10,#456]
ldr x5,[x10,#464]
mov x13,#0
.L53:
cmp x13,#12
b.ge .L54
cmp x13,#4
b.ge .L65
cmp x13,#3
b.eq .L75
add x8,sp,#3784
ldr x9,[x8,x13,lsl #3]
b .L56
.L75:
ldr x9,[sp,#24]
b .L56
.L65:
add x8,sp,#32
ldr x9,[x8,x13,lsl #3]
.L56:
add x8,x10,x13,lsl #9
ldp x6,x7,[x8,#344]
madd x2,x9,x6,x2
madd x5,x9,x7,x5
add x13,x13,#1
b .L53
.L54:
mov x1,#8
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.L59
.L6:
.L13:
ldr x24,[sp,#8]
add x24,x24,x20,lsl #9
add x25,sp,#3008
add x25,x25,x20,lsl #6
ldp x0,x1,[x25,#40]
add x0,x0,#1
cmp x0,x1
b.gt .L41
str x0,[x25,#40]
ldr x4,[sp,#16]
lsr x4,x4,x20
tbz x4,#0,.L0
ldr x4,[x25]
sub x4,x4,#1
str x4,[x25]
ldr x19,[x25,#8]
ldr x5,[x25,#16]
str x5,[x25,#8]
b .L14
.L41:
cmp x20,#3
b.eq .L9
add x20,x20,#1
b .L13
.L9:
b .Ldt_4
.L59:
adr x9,.L6
b .Ld_e9_fl
//@end
//@seg d_epi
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
