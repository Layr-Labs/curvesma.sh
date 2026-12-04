.arch armv8.7-a+ls64
.text
//@seg r4_lazy8p_hoist_x4
.Lr4_8p:
.rept 2
ldp x5,x16,[x0]
ldp x6,x17,[x1]
ldp x7,x25,[x2]
ldp x8,x26,[x3]
umulh x15,x5,x30
msub x5,x15,x19,x5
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
add x28,x5,x20
sub x28,x28,x7
add x29,x6,x8
add x4,x6,x20
sub x4,x4,x8
umulh x15,x4,x23
mul x4,x4,x22
msub x4,x15,x19,x4
add x5,x27,x29
add x7,x27,x21
sub x7,x7,x29
add x6,x28,x4
add x8,x28,x20
sub x8,x8,x4
umulh x15,x16,x30
msub x16,x15,x19,x16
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
add x28,x16,x20
sub x28,x28,x25
add x29,x17,x26
add x4,x17,x20
sub x4,x4,x26
umulh x15,x4,x23
mul x4,x4,x22
msub x4,x15,x19,x4
add x16,x27,x29
add x25,x27,x21
sub x25,x25,x29
add x17,x28,x4
add x26,x28,x20
sub x26,x26,x4
stp x5,x16,[x0],#16
stp x6,x17,[x1],#16
stp x7,x25,[x2],#16
stp x8,x26,[x3],#16
.endr
cmp x0,x24
b.lo .Lr4_8p
//@end

//@seg r4_lazy7p_hoist_x4
.Lr4_7p:
.rept 2
ldp x5,x16,[x0]
ldp x6,x17,[x1]
ldp x7,x25,[x2]
ldp x8,x26,[x3]
umulh x15,x5,x30
msub x5,x15,x19,x5
subs x15,x5,x19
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
add x28,x5,x20
sub x28,x28,x7
add x29,x6,x8
add x4,x6,x20
sub x4,x4,x8
umulh x15,x4,x23
mul x4,x4,x22
msub x4,x15,x19,x4
add x5,x27,x29
add x7,x27,x21
sub x7,x7,x29
add x6,x28,x4
add x8,x28,x20
sub x8,x8,x4
umulh x15,x16,x30
msub x16,x15,x19,x16
subs x15,x16,x19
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
add x28,x16,x20
sub x28,x28,x25
add x29,x17,x26
add x4,x17,x20
sub x4,x4,x26
umulh x15,x4,x23
mul x4,x4,x22
msub x4,x15,x19,x4
add x16,x27,x29
add x25,x27,x21
sub x25,x25,x29
add x17,x28,x4
add x26,x28,x20
sub x26,x26,x4
stp x5,x16,[x0],#16
stp x6,x17,[x1],#16
stp x7,x25,[x2],#16
stp x8,x26,[x3],#16
.endr
cmp x0,x24
b.lo .Lr4_7p
//@end

//@seg r4_lazy_s0
.Lr4s0:
ldp x5,x6,[x0]
ldp x7,x8,[x0,#16]
add x9,x5,x7
add x10,x5,x20
sub x10,x10,x7
add x11,x6,x8
add x12,x6,x20
sub x12,x12,x8
umulh x15,x12,x23
mul x12,x12,x22
msub x12,x15,x19,x12
add x5,x9,x11
add x7,x9,x21
sub x7,x7,x11
add x6,x10,x12
add x8,x10,x20
sub x8,x8,x12
stp x5,x6,[x0],#16
stp x7,x8,[x0],#16
cmp x0,x24
b.lo .Lr4s0
//@end

//@seg r3_lazy_bfly
.Lr3l:
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
ldp x8,x9,[x3],#16
ldp x10,x11,[x3],#16
umulh x15,x5,x30
msub x5,x15,x19,x5
umulh x15,x6,x9
mul x6,x6,x8
msub x6,x15,x19,x6
umulh x15,x7,x11
mul x7,x7,x10
msub x7,x15,x19,x7
add x12,x6,x7
add x13,x6,x20
sub x13,x13,x7
add x6,x5,x12
umulh x15,x12,x22
mul x12,x12,x21
msub x12,x15,x19,x12
umulh x15,x13,x25
mul x13,x13,x23
msub x13,x15,x19,x13
add x5,x5,x12
add x7,x5,x13
add x8,x5,x20
sub x8,x8,x13
str x6,[x0],#8
str x7,[x1],#8
str x8,[x2],#8
cmp x0,x24
b.lo .Lr3l
//@end

.macro S8V2_MA a,b
mul x8,\a,\b
umulh x9,\a,\b
adds x5,x5,x8
adcs x6,x6,x9
adc x7,x7,xzr
.endm
.macro S8V2_SH off
str x5,[x4,#\off]
mov x5,x6
mov x6,x7
mov x7,#0
.endm
.macro S8V2_MR_STEP
mul x15,x5,x3
mul x16,x15,x19
mul x17,x15,x20
mul x27,x15,x21
mul x28,x15,x22
mul x29,x15,x23
mul x0,x15,x24
mul x1,x15,x25
mul x2,x15,x26
adds xzr,x5,x16
adcs x5,x6,x17
adcs x6,x7,x27
adcs x7,x8,x28
adcs x8,x9,x29
adcs x9,x10,x0
adcs x10,x11,x1
adcs x11,x12,x2
adcs x12,x13,xzr
adc x14,x14,xzr
umulh x16,x15,x19
umulh x17,x15,x20
umulh x27,x15,x21
umulh x28,x15,x22
umulh x29,x15,x23
umulh x0,x15,x24
umulh x1,x15,x25
umulh x2,x15,x26
adds x5,x5,x16
adcs x6,x6,x17
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x0
adcs x11,x11,x1
adcs x12,x12,x2
adc x14,x14,xzr
.endm
.macro S8V2_MR2 off
ldr x13,[x4,#\off]
adds x13,x13,x14
adc x14,xzr,xzr
S8V2_MR_STEP
.endm
//@seg sos8_sqr_v2_body
_sos8_sqr_v2_body:
ldp x19,x20,[x0,#0]
ldp x21,x22,[x0,#16]
ldp x23,x24,[x0,#32]
ldp x25,x26,[x0,#48]
mov x5,#0
mov x6,#0
mov x7,#0
S8V2_MA x19,x20
S8V2_SH 8
S8V2_MA x19,x21
S8V2_SH 16
S8V2_MA x19,x22
S8V2_MA x20,x21
S8V2_SH 24
S8V2_MA x19,x23
S8V2_MA x20,x22
S8V2_SH 32
S8V2_MA x19,x24
S8V2_MA x20,x23
S8V2_MA x21,x22
S8V2_SH 40
S8V2_MA x19,x25
S8V2_MA x20,x24
S8V2_MA x21,x23
S8V2_SH 48
S8V2_MA x19,x26
S8V2_MA x20,x25
S8V2_MA x21,x24
S8V2_MA x22,x23
S8V2_SH 56
S8V2_MA x20,x26
S8V2_MA x21,x25
S8V2_MA x22,x24
S8V2_SH 64
S8V2_MA x21,x26
S8V2_MA x22,x25
S8V2_MA x23,x24
S8V2_SH 72
S8V2_MA x22,x26
S8V2_MA x23,x25
S8V2_SH 80
S8V2_MA x23,x26
S8V2_MA x24,x25
S8V2_SH 88
S8V2_MA x24,x26
S8V2_SH 96
S8V2_MA x25,x26
S8V2_SH 104
str x5,[x4,#112]
mov x27,x2
mov x28,x3
mov x29,x4
ldp x8,x9,[x29,#0]
ldp x10,x11,[x29,#16]
ldp x12,x13,[x29,#32]
ldp x14,x15,[x29,#48]
ldp x0,x1,[x29,#64]
ldp x2,x3,[x29,#80]
ldp x4,x5,[x29,#96]
ldr x6,[x29,#112]
adds x9,x9,x9
adcs x10,x10,x10
adcs x11,x11,x11
adcs x12,x12,x12
adcs x13,x13,x13
adcs x14,x14,x14
adcs x15,x15,x15
adcs x0,x0,x0
adcs x1,x1,x1
adcs x2,x2,x2
adcs x3,x3,x3
adcs x4,x4,x4
adcs x5,x5,x5
adcs x6,x6,x6
adc x7,xzr,xzr
mul x8,x19,x19
umulh x16,x19,x19
adds x9,x9,x16
mul x16,x20,x20
adcs x10,x10,x16
umulh x16,x20,x20
adcs x11,x11,x16
mul x16,x21,x21
adcs x12,x12,x16
umulh x16,x21,x21
adcs x13,x13,x16
mul x16,x22,x22
adcs x14,x14,x16
umulh x16,x22,x22
adcs x15,x15,x16
mul x16,x23,x23
adcs x0,x0,x16
umulh x16,x23,x23
adcs x1,x1,x16
mul x16,x24,x24
adcs x2,x2,x16
umulh x16,x24,x24
adcs x3,x3,x16
mul x16,x25,x25
adcs x4,x4,x16
umulh x16,x25,x25
adcs x5,x5,x16
mul x16,x26,x26
adcs x6,x6,x16
umulh x16,x26,x26
adc x7,x7,x16
stp x0,x1,[x29,#64]
stp x2,x3,[x29,#80]
stp x4,x5,[x29,#96]
stp x6,x7,[x29,#112]
mov x5,x8
mov x6,x9
mov x7,x10
mov x8,x11
mov x9,x12
mov x10,x13
mov x11,x14
mov x12,x15
mov x4,x29
mov x3,x28
ldp x19,x20,[x27,#0]
ldp x21,x22,[x27,#16]
ldp x23,x24,[x27,#32]
ldp x25,x26,[x27,#48]
mov x14,#0
ldr x13,[x4,#64]
S8V2_MR_STEP
S8V2_MR2 72
S8V2_MR2 80
S8V2_MR2 88
S8V2_MR2 96
S8V2_MR2 104
S8V2_MR2 112
S8V2_MR2 120
ldr x17,[sp,#88]
subs x0,x5,x19
sbcs x1,x6,x20
sbcs x13,x7,x21
sbcs x15,x8,x22
sbcs x16,x9,x23
sbcs x27,x10,x24
sbcs x28,x11,x25
sbcs x29,x12,x26
sbcs xzr,x14,xzr
csel x5,x0,x5,hs
csel x6,x1,x6,hs
csel x7,x13,x7,hs
csel x8,x15,x8,hs
csel x9,x16,x9,hs
csel x10,x27,x10,hs
csel x11,x28,x11,hs
csel x12,x29,x12,hs
stp x5,x6,[x17,#0]
stp x7,x8,[x17,#16]
stp x9,x10,[x17,#32]
stp x11,x12,[x17,#48]
//@end

//@seg r4_lazy_q1
.Lr4_q1:
ldp x5,x6,[x0,#0]
ldp x7,x8,[x0,#16]
ldp x9,x10,[x1],#16
ldp x11,x12,[x1],#16
ldp x13,x14,[x1],#16
umulh x15,x5,x30
msub x5,x15,x19,x5
subs x15,x5,x19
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
add x28,x5,x20
sub x28,x28,x7
add x29,x6,x8
add x6,x6,x20
sub x6,x6,x8
umulh x15,x6,x23
mul x6,x6,x22
msub x6,x15,x19,x6
add x5,x27,x29
add x7,x27,x21
sub x7,x7,x29
add x8,x28,x20
sub x8,x8,x6
add x6,x28,x6
stp x5,x6,[x0],#16
stp x7,x8,[x0],#16
cmp x0,x24
b.lo .Lr4_q1
//@end

//@seg r2_lazy_bfly
.Lr2_lb:
ldr x5,[x0]
ldr x6,[x1]
ldp x9,x10,[x2],#16
umulh x15,x5,x30
msub x5,x15,x19,x5
subs x15,x5,x19
csel x5,x15,x5,hs
umulh x15,x6,x10
mul x6,x6,x9
msub x6,x15,x19,x6
add x7,x5,x6
add x8,x5,x20
sub x8,x8,x6
str x7,[x0],#8
str x8,[x1],#8
cmp x0,x24
b.lo .Lr2_lb
//@end

.macro q2_b
cmp x3,x0
adc x6,x6,x6
add x0,x0,x1
add x1,x1,x2
.endm
//@seg desc_bound_q2_bitmask64
_desc_bound_q2_bitmask64:
mov x6,#0
.Lq2w:
.rept 64
q2_b
.endr
str x6,[x4],#8
cmp x4,x5
b.lo .Lq2w
//@end
ret
//@seg desc_bound_q2_convex_fill64
_desc_bound_q2_convex_fill64:
cmp x3,x7
b.hi .Lq2f
cmp x4,x7
b.ls .Lq2f
cmp x5,x7
b.hi .Lq2f
cmp x6,x7
b.ls .Lq2f
mov x8,x2
mov x9,x2
mov x10,x2
mov x11,x2
mov x12,x2
mov x13,x2
mov x14,x2
mov x15,x2
.Lq2c:
st64b x8,[x0]
add x0,x0,#64
cmp x0,x1
b.lo .Lq2c
mov x0,#0
ret
.Lq2f:
mov x0,#1
//@end
ret
.macro m4m s,a0,a1,a2,a3
mul x11,\s,\a0
mul x12,\s,\a1
mul x13,\s,\a2
mul x14,\s,\a3
umulh x15,\s,\a0
umulh x16,\s,\a1
umulh x17,\s,\a2
umulh x27,\s,\a3
.endm
.macro m4i off,f
ldr x10,[x0,#\off]
m4m x10,x19,x20,x21,x22
.if \f
mov x5,x11
adds x6,x12,x15
adcs x7,x13,x16
adcs x8,x14,x17
adc x9,x27,xzr
.else
adds x5,x5,x11
adcs x6,x6,x12
adcs x7,x7,x13
adcs x8,x8,x14
adc x9,xzr,xzr
adds x6,x6,x15
adcs x7,x7,x16
adcs x8,x8,x17
adc x9,x9,x27
.endif
mul x10,x5,x3
m4m x10,x23,x24,x25,x26
adds xzr,x5,x11
adcs x5,x6,x12
adcs x6,x7,x13
adcs x7,x8,x14
adc x8,x9,xzr
adds x5,x5,x15
adcs x6,x6,x16
adcs x7,x7,x17
adc x8,x8,x27
.endm
.macro sv8
sub sp,sp,#80
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
str x27,[sp,#64]
.endm
.macro rs8
ldr x27,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#80
.endm
//@seg mont4_cios
_seg_mont4_cios:
sv8
ldp x19,x20,[x1,#0]
ldp x21,x22,[x1,#16]
ldp x23,x24,[x2,#0]
ldp x25,x26,[x2,#16]
m4i 0,1
m4i 8,0
m4i 16,0
m4i 24,0
subs x11,x5,x23
sbcs x12,x6,x24
sbcs x13,x7,x25
sbcs x14,x8,x26
csel x5,x11,x5,hs
csel x6,x12,x6,hs
csel x7,x13,x7,hs
csel x8,x14,x8,hs
stp x5,x6,[x4,#0]
stp x7,x8,[x4,#16]
rs8
//@end
ret
.macro acc4 rd,a0,a1,a2,a3,a4,h5,a5,h6,a6,h7,a7,h8,a8
.if \rd
mul x9,\a0,x3
.endif
mul x10,x9,x5
mul x11,x9,x6
mul x12,x9,x7
mul x13,x9,x8
umulh x14,x9,x5
umulh x15,x9,x6
umulh x16,x9,x7
umulh x17,x9,x8
.if \rd
adds xzr,\a0,x10
.else
adds \a0,\a0,x10
.endif
adcs \a1,\a1,x11
adcs \a2,\a2,x12
adcs \a3,\a3,x13
.if \h5
adcs \a4,\a4,xzr
.if \h6
adcs \a5,\a5,xzr
.if \h7
adcs \a6,\a6,xzr
.if \h8
adcs \a7,\a7,xzr
adc \a8,\a8,xzr
.else
adc \a7,\a7,xzr
.endif
.else
adc \a6,\a6,xzr
.endif
.else
adc \a5,\a5,xzr
.endif
.else
adc \a4,\a4,xzr
.endif
adds \a1,\a1,x14
adcs \a2,\a2,x15
adcs \a3,\a3,x16
.if \h5
adcs \a4,\a4,x17
.if \h6
adcs \a5,\a5,xzr
.if \h7
adcs \a6,\a6,xzr
.if \h8
adcs \a7,\a7,xzr
adc \a8,\a8,xzr
.else
adc \a7,\a7,xzr
.endif
.else
adc \a6,\a6,xzr
.endif
.else
adc \a5,\a5,xzr
.endif
.else
adc \a4,\a4,x17
.endif
.endm
//@seg s_sw_dot5_lazy
_seg_s_sw_dot5_lazy:
sv8
mov x19,#0
mov x20,#0
mov x21,#0
mov x22,#0
mov x23,#0
mov x24,#0
mov x25,#0
mov x26,#0
mov x27,#5
.Ld5l:
ldp x5,x6,[x1],#16
ldp x7,x8,[x1],#16
ldr x9,[x0],#8
acc4 0,x19,x20,x21,x22,x23,1,x24,1,x25,1,x26,0,xzr
ldr x9,[x0],#8
acc4 0,x20,x21,x22,x23,x24,1,x25,1,x26,0,xzr,0,xzr
ldr x9,[x0],#8
acc4 0,x21,x22,x23,x24,x25,1,x26,0,xzr,0,xzr,0,xzr
ldr x9,[x0],#8
acc4 0,x22,x23,x24,x25,x26,0,xzr,0,xzr,0,xzr,0,xzr
subs x27,x27,#1
b.ne .Ld5l
ldp x5,x6,[x2,#0]
ldp x7,x8,[x2,#16]
acc4 1,x19,x20,x21,x22,x23,1,x24,1,x25,1,x26,0,xzr
acc4 1,x20,x21,x22,x23,x24,1,x25,1,x26,0,xzr,0,xzr
acc4 1,x21,x22,x23,x24,x25,1,x26,0,xzr,0,xzr,0,xzr
acc4 1,x22,x23,x24,x25,x26,0,xzr,0,xzr,0,xzr,0,xzr
subs x10,x23,x5
sbcs x11,x24,x6
sbcs x12,x25,x7
sbcs x13,x26,x8
csel x23,x10,x23,hs
csel x24,x11,x24,hs
csel x25,x12,x25,hs
csel x26,x13,x26,hs
stp x23,x24,[x4,#0]
stp x25,x26,[x4,#16]
rs8
//@end
ret
//@seg s_sw_t_acc5_row
_seg_s_sw_t_acc5_row:
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
ldp x5,x6,[x1,#0]
ldp x7,x8,[x1,#16]
mov x28,#5
.Lswl:
ldp x19,x20,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
ldr x27,[x2,#64]
ldr x9,[x0],#8
acc4 0,x19,x20,x21,x22,x23,1,x24,1,x25,1,x26,1,x27
ldr x9,[x0],#8
acc4 0,x20,x21,x22,x23,x24,1,x25,1,x26,1,x27,0,xzr
ldr x9,[x0],#8
acc4 0,x21,x22,x23,x24,x25,1,x26,1,x27,0,xzr,0,xzr
ldr x9,[x0],#8
acc4 0,x22,x23,x24,x25,x26,1,x27,0,xzr,0,xzr,0,xzr
stp x19,x20,[x2,#0]
stp x21,x22,[x2,#16]
stp x23,x24,[x2,#32]
stp x25,x26,[x2,#48]
str x27,[x2,#64]
add x2,x2,#80
subs x28,x28,#1
b.ne .Lswl
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#96
//@end
ret
//@seg cx_muladd_u64
_seg_cx_muladd_u64:
stp x19,x20,[sp,#-16]!
ldp x4,x5,[x3,#0]
ldp x6,x7,[x3,#16]
ldp x8,x9,[x3,#32]
.Lcxl:
ldr x10,[x0],#8
ldp x11,x12,[x1],#16
ldp x13,x14,[x1],#16
mul x15,x10,x11
mul x16,x10,x12
mul x17,x10,x13
mul x19,x10,x14
umulh x11,x10,x11
umulh x12,x10,x12
umulh x13,x10,x13
umulh x14,x10,x14
adds x4,x4,x15
adcs x5,x5,x16
adcs x6,x6,x17
adcs x7,x7,x19
adcs x8,x8,xzr
adc x9,x9,xzr
adds x5,x5,x11
adcs x6,x6,x12
adcs x7,x7,x13
adcs x8,x8,x14
adc x9,x9,xzr
subs x2,x2,#1
b.ne .Lcxl
stp x4,x5,[x3,#0]
stp x6,x7,[x3,#16]
stp x8,x9,[x3,#32]
ldp x19,x20,[sp],#16
//@end
ret
