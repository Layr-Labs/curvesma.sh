// NIST P-256 field arithmetic, R_SQ=2^114 SQ_SQR/SQ_MUL, fe_inv, P256_FFAST_448, and yround/WORDS.
// Curve: y^2 = x^3 - 3x + b mod p, p = 2^256 - 2^224 + 2^192 + 2^96 - 1.
// Scaling: R_SQ = 2^114 mod p. In R_SQ-form (a_bar = 2^114 * a mod p):
//   SQ_SQR(a_bar) = 4 * SQ_TBL_RAW(a_bar, 0) = 2^-114 * a_bar^2 = (a^2)_bar (44 insns hot, 0 carry drops).
//   SQ_MUL(a_bar, b_bar) = SQ_TBL_RAW(a_bar+b_bar) - SQ_TBL_RAW(a_bar-b_bar) = 2^-114 * a_bar*b_bar = (a*b)_bar (90 insns hot, 0 carry drops).
// Strict SP = 0 mod 64 invariant across all stack frames.
.text
.p2align 2

// Canonical [0, p) reduction of (a0..a3) in [0, 2^256), using scratch t0..t5.
.macro P256_RED_CAN a0,a1,a2,a3,t0,t1,t2,t3,t4,t5
orr \t4,xzr,#0xffffffff
orr \t5,xzr,#0xffffffff00000001
adds \t0,\a0,#1
sbcs \t1,\a1,\t4
sbcs \t2,\a2,xzr
sbcs \t3,\a3,\t5
csel \a0,\t0,\a0,hs
csel \a1,\t1,\a1,hs
csel \a2,\t2,\a2,hs
csel \a3,\t3,\a3,hs
.endm

// Canonical [0, p) addition (d0..d3) = (a0..a3) + (b0..b3) mod p (inputs in [0, p); scratch t0..t5).
.macro P256_ADD_CAN d0,d1,d2,d3,a0,a1,a2,a3,b0,b1,b2,b3,t0,t1,t2,t3,t4,t5
adds \d0,\a0,\b0
adcs \d1,\a1,\b1
adcs \d2,\a2,\b2
adcs \d3,\a3,\b3
cset \t5,hs
orr \t4,xzr,#0xffffffff
adds \t0,\d0,#1
sbcs \t1,\d1,\t4
sbcs \t2,\d2,xzr
orr \t4,xzr,#0xffffffff00000001
sbcs \t3,\d3,\t4
sbcs \t5,\t5,xzr
csel \d0,\t0,\d0,hs
csel \d1,\t1,\d1,hs
csel \d2,\t2,\d2,hs
csel \d3,\t3,\d3,hs
.endm

// Canonical [0, p) subtraction (d0..d3) = (a0..a3) - (b0..b3) mod p (inputs in [0, p); scratch t0..t5).
.macro P256_SUB_CAN d0,d1,d2,d3,a0,a1,a2,a3,b0,b1,b2,b3,t0,t1,t2,t3,t4,t5
subs \d0,\a0,\b0
sbcs \d1,\a1,\b1
sbcs \d2,\a2,\b2
sbcs \d3,\a3,\b3
b.hs 9f
orr \t4,xzr,#0xffffffff
orr \t5,xzr,#0xffffffff00000001
subs \d0,\d0,#1
adcs \d1,\d1,\t4
adcs \d2,\d2,xzr
adc \d3,\d3,\t5
9:
.endm

// Branchless canonical [0, p) subtraction for constant-time / uniform-count paths (inputs in [0, p), 16 insns).
// Saves borrow flag in t4 (0 if a >= b, -1 if a < b) before forming d + p, then restores Z via tst t4, t4.
.macro P256_SUB_CAN_BL d0,d1,d2,d3,a0,a1,a2,a3,b0,b1,b2,b3,t0,t1,t2,t3,t4,t5
subs \d0,\a0,\b0
sbcs \d1,\a1,\b1
sbcs \d2,\a2,\b2
sbcs \d3,\a3,\b3
sbc \t4,xzr,xzr
orr \t5,xzr,#0xffffffff
subs \t0,\d0,#1
adcs \t1,\d1,\t5
adcs \t2,\d2,xzr
orr \t5,xzr,#0xffffffff00000001
adc \t3,\d3,\t5
tst \t4,\t4
csel \d0,\d0,\t0,eq
csel \d1,\d1,\t1,eq
csel \d2,\d2,\t2,eq
csel \d3,\d3,\t3,eq
.endm

// Raw 6-table non-overlapping middle-m SQ_TBL_RAW (31 insns):
// Inputs: (x10..x13) = x256, x16 = sgn in {-9..+9} (low 5 bits signed), sq0 = SQ_T0_BASE, sq2 = SQ_T2_BASE.
// Output: (x7, x2, x28, x5) + x9*2^256 == 2^-116 * (x256 + sgn*2^256)^2 (mod p), x9 in {0..4}.
// Preserves: x0, x1, x4, x8, x20..x27, x29, x30, sp.
.macro P256_SQ_TBL_RAW_H sq0,sq2
extr x14,x13,x12,#13
lsr x15,x13,#13
adds x14,x10,x14
adc x15,x11,x15
st64b x10,[\sq0]
ld64b x10,[\sq0]
ldp x2,x3,[\sq0,#64]
ldp x5,x6,[\sq0,#80]
adds x7,x11,x2
adcs x2,x12,x3
adcs x28,x13,x5
adcs x5,x14,x6
cset x9,hs
ld64b x12,[x10]
adds x7,x7,x12
adcs x2,x2,x13
adcs x28,x28,x14
adcs x5,x5,x15
adc x9,x9,xzr
ld64b x10,[x18]
adds x7,x7,x10
adcs x2,x2,x11
adcs x28,x28,x12
adcs x5,x5,x13
adc x9,x9,xzr
ld64b x10,[\sq2]
adds x7,x7,x10
adcs x2,x2,x11
adcs x28,x28,x12
adcs x5,x5,x13
adc x9,x9,xzr
.endm

// Exact R_SQ=2^114 squaring (44 insns hot, 0 carry drops, caller-saved fold load x0..x7):
// Input: (x10..x13) in [0, 2^256), sq0=x26, sq2=x27, fbase = G34_SCRATCH_K6 (unified P256_FOLD at +0).
// Output: (x10..x13) = 2^-114 * x^2 mod p in [0, 2^256).
// Preserves: x20..x27, x29, x30, sp. (Clobbers x0..x9, x14..x19, x28; fe_sqr_bar_f saves/restores x19, x20.)
.macro P256_SQ_SQR_NC_H sq0,sq2,fbase
mov x16,xzr
P256_SQ_TBL_RAW_H \sq0,\sq2
extr x9,x9,x5,#62
extr x13,x5,x28,#62
extr x12,x28,x2,#62
extr x11,x2,x7,#62
lsl x10,x7,#2
add x14,\fbase,x9,lsl #6
ld64b x0,[x14]
adds x10,x10,x0
adcs x11,x11,x1
adcs x12,x12,x2
adcs x13,x13,x3
b.lo 9f
add x14,\fbase,#64
ld64b x0,[x14]
adds x10,x10,x0
adcs x11,x11,x1
adcs x12,x12,x2
adc x13,x13,x3
9:
.endm

// Exact signed fold of (r0..r3) + c_net*2^256 (c_net in {-5..+4}) into [0, 2^256) (9 insns hot, 0 carry drops).
// Uses unified P256_FOLD[0..31] at [fbase + 0..2047]. Scratch: t0..t7 (t0 even <=22, fbase/c_net not in t0..t7).
.macro P256_FOLD_SIGNED_M r0,r1,r2,r3,c_net,fbase,ta,t0,t1,t2,t3,t4
and \ta,\c_net,#31
add \ta,\fbase,\ta,lsl #6
ld64b \t0,[\ta]
adds \r0,\r0,\t0
adcs \r1,\r1,\t1
adcs \r2,\r2,\t2
adcs \r3,\r3,\t3
adc \t4,\t4,xzr
cbz \t4,9f
tbz \t4,#63,8f
add \ta,\fbase,#1984
ld64b \t0,[\ta]
adds \r0,\r0,\t0
adcs \r1,\r1,\t1
adcs \r2,\r2,\t2
adc \r3,\r3,\t3
b 9f
8:
add \ta,\fbase,#64
ld64b \t0,[\ta]
adds \r0,\r0,\t0
adcs \r1,\r1,\t1
adcs \r2,\r2,\t2
adc \r3,\r3,\t3
9:
.endm

// Exact R_SQ=2^114 multiplication: (x10..x13) = 2^-114 * a * b mod p in [0, 2^256) (90 insns hot).
// Inputs: (x0,x1,x4,x8) = a in [0, 2^256), (x20..x23) = b in [0, 2^256), x26=SQ_T0, x27=SQ_T2, x25=G34_SCRATCH_K6.
// Output: (x10..x13) in [0, 2^256). Clobbers x0..x19,x24,x28. Preserves x20..x23,x25..x27,x29,x30,sp.
.macro P256_SQ_MUL_REG_H
adds x10,x0,x20
adcs x11,x1,x21
adcs x12,x4,x22
adcs x13,x8,x23
adc x16,xzr,xzr
P256_SQ_TBL_RAW_H x26,x27
// Save S_s=(x7,x2,x28,x5) and c_s=x9 in [x25,#-192] or regs! Wait: x24 is free, use [x25,#-192] or registers!
// Even better: compute d = a - b while S_s lives in [x25,#-192] (or keep S_s in registers? Wait: x0,x1,x4,x8 are dead after d=a-b!)
subs x10,x0,x20
sbcs x11,x1,x21
sbcs x12,x4,x22
sbcs x13,x8,x23
sbc x16,xzr,xzr
mov x0,x7
mov x1,x2
mov x4,x28
mov x8,x5
mov x24,x9
P256_SQ_TBL_RAW_H x26,x27
subs x10,x0,x7
sbcs x11,x1,x2
sbcs x12,x4,x28
sbcs x13,x8,x5
sbc x9,x24,x9
P256_FOLD_SIGNED_M x10,x11,x12,x13,x9,x25,x3,x14,x15,x16,x17,x18
.endm

// Callable helpers for fe_inv and yround:
// ABI: x25 = G34_SCRATCH_K6, x26 = SQ_T0_BASE, x27 = SQ_T2_BASE live.
.globl fe_sqr_bar_h
fe_sqr_bar_h:
P256_SQ_SQR_NC_H x26,x27,x25
ret

.globl fe_sqr_k_bar_h
fe_sqr_k_bar_h:
1:
P256_SQ_SQR_NC_H x26,x27,x25
subs x24,x24,#1
b.ne 1b
ret

// Callable fe_mul_bar_h: (x10..x13) = 2^-114 * (x10..x13) * [x2] mod p in [0, 2^256).
// Preserves x25,x26,x27,x29,x30,sp.
.globl fe_mul_bar_h
fe_mul_bar_h:
mov x0,x10
mov x1,x11
mov x4,x12
mov x8,x13
ldp x20,x21,[x2]
ldp x22,x23,[x2,#16]
P256_SQ_MUL_REG_H
ret

// Callable fe_mul_bar_f: [x0] = 2^-114 * [x1] * [x2] mod p in canonical [0, p).
// Preserves x19..x30, sp. Strict SP=0 mod 64.
.globl fe_mul_bar_f
fe_mul_bar_f:
stp x19,x20,[sp,#-128]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x0,x30,[sp,#80]
mov x25,#0x7010000
movk x25,#0x2200,lsl #32
mov x26,#0x7400000000000000
mov x27,#0x7800000000000000
ldp x4,x8,[x1,#16]
ldp x0,x1,[x1]
ldp x20,x21,[x2]
ldp x22,x23,[x2,#16]
P256_SQ_MUL_REG_H
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldr x0,[sp,#80]
stp x10,x11,[x0]
stp x12,x13,[x0,#16]
ldr x30,[sp,#88]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#128
ret

// Callable fe_sqr_bar_f: [x0] = 2^-114 * [x1]^2 mod p in canonical [0, p).
.globl fe_sqr_bar_f
fe_sqr_bar_f:
stp x25,x26,[sp,#-64]!
stp x27,x28,[sp,#16]
stp x0,x30,[sp,#32]
stp x19,x20,[sp,#48]
mov x25,#0x7010000
movk x25,#0x2200,lsl #32
mov x26,#0x7400000000000000
mov x27,#0x7800000000000000
ldp x10,x11,[x1]
ldp x12,x13,[x1,#16]
P256_SQ_SQR_NC_H x26,x27,x25
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldr x0,[sp,#32]
stp x10,x11,[x0]
stp x12,x13,[x0,#16]
ldp x19,x20,[sp,#48]
ldr x30,[sp,#40]
ldp x27,x28,[sp,#16]
ldp x25,x26,[sp],#64
ret

// Callable constant-time canonical reduction: [x0] = [x1] mod p for [x1] in [0, 2^256) (15 insns, 0 stack).
.globl fe_red_ct
fe_red_ct:
ldp x6,x7,[x1]
ldp x8,x9,[x1,#16]
P256_RED_CAN x6,x7,x8,x9,x10,x11,x12,x13,x4,x5
stp x6,x7,[x0]
stp x8,x9,[x0,#16]
ret

// Callable constant-time canonical addition: [x0] = ([x1] + [x2]) mod p for inputs in [0, p) (23 insns <= 28, 0 stack).
.globl fe_add_ct
fe_add_ct:
ldp x6,x7,[x1]
ldp x8,x9,[x1,#16]
ldp x10,x11,[x2]
ldp x12,x13,[x2,#16]
P256_ADD_CAN x6,x7,x8,x9,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x4,x5
stp x6,x7,[x0]
stp x8,x9,[x0,#16]
ret

// Callable constant-time canonical subtraction: [x0] = ([x1] - [x2]) mod p for inputs in [0, p) (23 insns <= 28, 0 stack).
.globl fe_sub_ct
fe_sub_ct:
ldp x6,x7,[x1]
ldp x8,x9,[x1,#16]
ldp x10,x11,[x2]
ldp x12,x13,[x2,#16]
P256_SUB_CAN_BL x6,x7,x8,x9,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x4,x5
stp x6,x7,[x0]
stp x8,x9,[x0,#16]
ret

// Exact R_SQ=2^114 inversion fe_inv_bar: [x0] = (2^114)^2 * [x1]^-1 = ([x1]/2^114)^-1 * 2^114 mod p in canonical [0, p).
// Uses 255 hoisted 43-insn SQ_SQR + 13 91-insn SQ_MUL (~13,100 insns total). Strict SP=0 mod 64 (320-B frame).
.globl fe_inv_bar
fe_inv_bar:
sub sp,sp,#320
stp x19,x20,[sp,#224]
stp x21,x22,[sp,#240]
stp x23,x24,[sp,#256]
stp x25,x26,[sp,#272]
stp x27,x28,[sp,#288]
stp x29,x30,[sp,#304]
stp x1,x0,[sp,#192]
mov x25,#0x7010000
movk x25,#0x2200,lsl #32
mov x26,#0x7400000000000000
mov x27,#0x7800000000000000
ldp x10,x11,[x1]
ldp x12,x13,[x1,#16]
// t2 = x^(2^2 - 1) -> [sp+0]
bl fe_sqr_bar_h
ldr x2,[sp,#192]
bl fe_mul_bar_h
stp x10,x11,[sp]
stp x12,x13,[sp,#16]
// t4 = x^(2^4 - 1) -> [sp+32]
mov x24,#2
bl fe_sqr_k_bar_h
mov x2,sp
bl fe_mul_bar_h
stp x10,x11,[sp,#32]
stp x12,x13,[sp,#48]
// t8 = x^(2^8 - 1) -> [sp+64]
mov x24,#4
bl fe_sqr_k_bar_h
add x2,sp,#32
bl fe_mul_bar_h
stp x10,x11,[sp,#64]
stp x12,x13,[sp,#80]
// t16 = x^(2^16 - 1) -> [sp+96]
mov x24,#8
bl fe_sqr_k_bar_h
add x2,sp,#64
bl fe_mul_bar_h
stp x10,x11,[sp,#96]
stp x12,x13,[sp,#112]
// t32 = x^(2^32 - 1) -> [sp+128]
mov x24,#16
bl fe_sqr_k_bar_h
add x2,sp,#96
bl fe_mul_bar_h
stp x10,x11,[sp,#128]
stp x12,x13,[sp,#144]
// r = t32^(2^32) * x
mov x24,#32
bl fe_sqr_k_bar_h
ldr x2,[sp,#192]
bl fe_mul_bar_h
// r = r^(2^128) * t32
mov x24,#128
bl fe_sqr_k_bar_h
add x2,sp,#128
bl fe_mul_bar_h
// r = r^(2^32) * t32
mov x24,#32
bl fe_sqr_k_bar_h
add x2,sp,#128
bl fe_mul_bar_h
// r = r^(2^16) * t16
mov x24,#16
bl fe_sqr_k_bar_h
add x2,sp,#96
bl fe_mul_bar_h
// r = r^(2^8) * t8
mov x24,#8
bl fe_sqr_k_bar_h
add x2,sp,#64
bl fe_mul_bar_h
// r = r^(2^4) * t4
mov x24,#4
bl fe_sqr_k_bar_h
add x2,sp,#32
bl fe_mul_bar_h
// r = r^(2^2) * t2
mov x24,#2
bl fe_sqr_k_bar_h
mov x2,sp
bl fe_mul_bar_h
// r = r^(2^2) * x
mov x24,#2
bl fe_sqr_k_bar_h
ldr x2,[sp,#192]
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldr x0,[sp,#200]
stp x10,x11,[x0]
stp x12,x13,[x0,#16]
ldp x29,x30,[sp,#304]
ldp x27,x28,[sp,#288]
ldp x25,x26,[sp,#272]
ldp x23,x24,[sp,#256]
ldp x21,x22,[sp,#240]
ldp x19,x20,[sp,#224]
add sp,sp,#320
ret

// Exact 4x7 schoolbook P256_FFAST_448: computes floor(((v << 448) + v * K448) >> 256) (7 limbs in [0, 1] ULP of floor(v*2^448/p)).
// ABI: x0 = dst (64-B aligned, writes r0..r6 at [x0..x0+48], leaves [x0+56] = G34_SCRATCH_K6 - 128),
//      x1 = &v (4 canonical limbs in [0, p)), x2 = &K448 (at G34_SCRATCH_K6 + 4096).
// Preserves x19..x30, sp. Strict SP=0 mod 64 (128-B frame).
.globl p256_ffast_448
p256_ffast_448:
stp x19,x20,[sp,#-128]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x0,x30,[sp,#80]
ldp x19,x20,[x1]
ldp x21,x22,[x1,#16]
ld64b x8,[x2]
// 4x7 product v(x19..x22) * K448(x8..x14) into 11 limbs; we only need limbs 4..10 (plus carries from 0..3).
// Accumulate row by row (4 rows x 7 cols) in [sp+0..87] (wait: keep limbs 0..10 in regs + 4 words on stack!).
// Row 0: x19 * (x8..x14) -> (x0..x7) = 8 limbs!
mul x0,x19,x8
umulh x1,x19,x8
mul x2,x19,x9
umulh x3,x19,x9
adds x1,x1,x2
mul x2,x19,x10
umulh x4,x19,x10
adcs x2,x3,x2
mul x3,x19,x11
umulh x5,x19,x11
adcs x3,x4,x3
mul x4,x19,x12
umulh x6,x19,x12
adcs x4,x5,x4
mul x5,x19,x13
umulh x7,x19,x13
adcs x5,x6,x5
mul x6,x19,x14
umulh x15,x19,x14
adcs x6,x7,x6
adc x7,x15,xzr
// Now x0..x7 hold limbs 0..7. Limb 0 is final (discarded after carries? No, limb 0 needs no more adds, only 1..7!).
// Shift window: x0 is dead, accumulate Row 1 (x20 * x8..x14) into limbs 1..8 = (x1..x7, x23):
mov x23,xzr
mov x24,xzr
mov x25,xzr
// Macro for adding 1-limb*7-limb product into 8 accumulator regs (a0..a7) using scratch (x15,x16,x17,x18,x26,x27,x28,x0):
.macro FFAST_ROW m,a0,a1,a2,a3,a4,a5,a6,a7
mul x15,\m,x8
umulh x16,\m,x8
mul x17,\m,x9
umulh x18,\m,x9
adds x16,x16,x17
mul x17,\m,x10
umulh x26,\m,x10
adcs x17,x18,x17
mul x18,\m,x11
umulh x27,\m,x11
adcs x18,x26,x18
mul x26,\m,x12
umulh x28,\m,x12
adcs x26,x27,x26
mul x27,\m,x13
umulh x0,\m,x13
adcs x27,x28,x27
mul x28,\m,x14
adcs x28,x0,x28
umulh x0,\m,x14
adc x0,x0,xzr
adds \a0,\a0,x15
adcs \a1,\a1,x16
adcs \a2,\a2,x17
adcs \a3,\a3,x18
adcs \a4,\a4,x26
adcs \a5,\a5,x27
adcs \a6,\a6,x28
adc \a7,\a7,x0
.endm
FFAST_ROW x20,x1,x2,x3,x4,x5,x6,x7,x23
FFAST_ROW x21,x2,x3,x4,x5,x6,x7,x23,x24
FFAST_ROW x22,x3,x4,x5,x6,x7,x23,x24,x25
// Now limbs 4..10 of (v * K448) are (x4, x5, x6, x7, x23, x24, x25)!
// Add (v << 448) >> 256 = (v << 192) = (x19, x20, x21, x22) starting at limb 3 of output (i.e. x7, x23, x24, x25)!
adds x7,x7,x19
adcs x23,x23,x20
adcs x24,x24,x21
adc x25,x25,x22
ldr x0,[sp,#80]
stp x4,x5,[x0]
stp x6,x7,[x0,#16]
stp x23,x24,[x0,#32]
mov x1,#0x7010000
movk x1,#0x2200,lsl #32
sub x1,x1,#128
stp x25,x1,[x0,#48]
ldr x30,[sp,#88]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#128
ret

// Phase-0 mining map: [x0] = 2^-50 * [x1] mod p in canonical [0, p).
// Uses 1-word P-256 MontRed of (x << 14): (x * 2^14) * 2^-64 = x * 2^-50 mod p (33 insns, 0 stack).
.globl p256_mine_scale
p256_mine_scale:
ldp x2,x3,[x1]
ldp x4,x5,[x1,#16]
lsr x6,x5,#50
extr x5,x5,x4,#50
extr x4,x4,x3,#50
extr x3,x3,x2,#50
lsl x2,x2,#14
// 1-word P-256 MontRed of (x2,x3,x4,x5,x6) -> (t0..t3) + c*2^256 (c in {0,1}):
lsl x7,x2,#32
lsr x8,x2,#32
adds x9,x3,x7
adcs x10,x4,x8
adcs x11,x5,x2
adcs x12,x6,x2
adc x13,xzr,xzr
subs x11,x11,x7
sbcs x12,x12,x8
sbc x13,x13,xzr
// Fold c=x13 in {0,1} and canonicalize [0, p):
orr x7,xzr,#0xffffffff
orr x8,xzr,#0xffffffff00000001
adds x2,x9,#1
sbcs x3,x10,x7
sbcs x4,x11,xzr
sbcs x5,x12,x8
sbcs x13,x13,xzr
csel x9,x2,x9,hs
csel x10,x3,x10,hs
csel x11,x4,x11,hs
csel x12,x5,x12,hs
stp x9,x10,[x0]
stp x11,x12,[x0,#16]
ret

// K6_32/K6_8 base-pointer & T_LATCH extraction for P-256 Y_VIEW (4,096 B at x8):
//   [x8+0..63]:    F_fast (7 limbs + &EM_NL_consts)
//   [x8+64..127]:  x_Y[0..3] (standard!), x_Y^4_bar[0..3] (R_SQ-scaled!)
//   [x8+128..191]: x_Y^6_bar[0..3] (R_SQ-scaled!), [w3, 0, 0, 0]
//   [x8+192..319]: 128-B K6 T_LATCH (FAM 300..307 at +192, FAM 308..311 + 4 zeros at +256)
//   [x8+320..1343]: 8 FWD_BLK pointer blocks (each 128 B: 12 ptrs + 4 zeros)
//   [x8+1344..2879]: 24 R_PAIR pointer blocks (each 64 B: 7 K6_32 ptrs + 0)
// FAM 300..306 (K6_32, 7x102b=714b): x_Y[201:0], x_Y^2[255:0], x_Y^3[255:0] (standard canonical x_Y, x_Y^2, x_Y^3!).
// FAM 307..311 (K6_8, 103,103,102,102,102=512b): x_Y^4[255:0], x_Y^5[255:0] (standard canonical x_Y^4, x_Y^5!).
// Row offsets: K6_32 has 2,048-B rows (64x32B = 16 Q + 48 R), R=45 -> row<<11; K6_8 has 512-B rows (16x32B = 16 Q), R=47 -> row<<9.
.macro OFFS_K6_X1
mov x14,#0xf800000000000000
bfi x14,x10,#11,#45
str x14,[x8,#320]
extr x16,x11,x10,#45
ubfx x15,x16,#0,#57
str x15,[x8,#192]
extr x16,x12,x11,#38
mov x14,#0xf900000000000000
bfi x14,x16,#11,#45
str x14,[x8,#328]
extr x16,x13,x12,#17
and x15,x16,#0x1fffffffffffffc
str x15,[x8,#200]
.endm

.macro OFFS_K6_X2 w0,w1,w2,w3,t0,t1,t2
ldr \t1,[x8,#200]
bfi \t1,\w0,#0,#2
str \t1,[x8,#200]
mov \t0,#0x0100000000000000
lsr \t2,\w0,#2
bfi \t0,\t2,#11,#45
extr \t2,\w1,\w0,#47
ubfx \t1,\t2,#0,#57
extr \t2,\w2,\w1,#40
mov x17,#0x0200000000000000
bfi x17,\t2,#11,#45
stp \t0,x17,[x8,#336]
extr \t2,\w3,\w2,#21
ubfx x17,\t2,#0,#57
stp \t1,x17,[x8,#208]
lsr \t2,\w3,#14
mov \t0,#0x0300000000000000
bfi \t0,\t2,#11,#45
str \t0,[x8,#352]
lsr \t1,\w3,#7
and \t1,\t1,#0x01f0000000000000
str \t1,[x8,#224]
.endm

.macro OFFS_K6_X3 w0,w1,w2,w3,t0,t1,t2
ldr \t1,[x8,#224]
bfi \t1,\w0,#0,#52
str \t1,[x8,#224]
extr \t2,\w1,\w0,#52
mov \t0,#0x0400000000000000
bfi \t0,\t2,#11,#45
extr \t2,\w2,\w1,#33
ubfx \t1,\t2,#0,#57
extr \t2,\w3,\w2,#26
mov x17,#0x0500000000000000
bfi x17,\t2,#11,#45
stp \t0,x17,[x8,#360]
lsr x17,\w3,#7
stp \t1,x17,[x8,#232]
.endm

.macro OFFS_K6_X4 w0,w1,w2,w3,t0,t1,t2
mov \t0,#0x0600000000000000
bfi \t0,\w0,#9,#47
extr \t2,\w1,\w0,#47
ubfx \t1,\t2,#0,#56
extr \t2,\w2,\w1,#39
mov x17,#0x0d00000000000000
bfi x17,\t2,#9,#47
stp \t0,x17,[x8,#376]
extr \t2,\w3,\w2,#22
ubfx x17,\t2,#0,#56
stp \t1,x17,[x8,#248]
lsr \t1,\w3,#14
str \t1,[x8,#264]
.endm

.macro OFFS_K6_X5 w0,w1,w2,w3,t0,t1,t2
mov \t0,#0x0e00000000000000
bfi \t0,\w0,#9,#47
ldr \t1,[x8,#264]
lsr \t2,\w0,#47
bfi \t1,\t2,#50,#5
str \t1,[x8,#264]
extr \t2,\w1,\w0,#52
mov x17,#0x0f00000000000000
bfi x17,\t2,#9,#47
stp \t0,x17,[x8,#392]
extr \t2,\w2,\w1,#35
ubfx \t1,\t2,#0,#55
extr \t2,\w3,\w2,#26
mov \t0,#0x0700000000000000
bfi \t0,\t2,#9,#47
str \t0,[x8,#408]
lsr x17,\w3,#9
stp \t1,x17,[x8,#272]
stp xzr,xzr,[x8,#288]
stp xzr,xzr,[x8,#304]
.endm

// Expand col-0 K6 pointers at [x8+320..415] into 8 FWD blocks ([x8+320..1343], 128B each, +64/blk)
// and 24 R_PAIR blocks ([x8+1344..2879], 64B each, 7 K6_32 ptrs + 0, cols 16..63 -> +512..+1984 in steps of +64!).
.globl expand_k6_p256
expand_k6_p256:
add x9,x8,#320
ld64b x10,[x9]
ldp x18,x19,[x9,#64]
ldp x20,x21,[x9,#80]
// Zero tail of block 0 ([x8+416..447])
stp xzr,xzr,[x9,#96]
stp xzr,xzr,[x9,#112]
// Blocks 1..7 (7 iterations, stride +64 per 2-Q pair across cols 0..15):
mov x22,#7
1:
add x10,x10,#64
add x11,x11,#64
add x12,x12,#64
add x13,x13,#64
add x14,x14,#64
add x15,x15,#64
add x16,x16,#64
add x17,x17,#64
add x18,x18,#64
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x9,x9,#128
st64b x10,[x9]
stp x18,x19,[x9,#64]
stp x20,x21,[x9,#80]
stp xzr,xzr,[x9,#96]
stp xzr,xzr,[x9,#112]
subs x22,x22,#1
b.ne 1b
// Now x10..x16 point to col-14 of K6_32 (offset +448). Next +64 is col-16 (+512 = first R_PAIR!).
// Write 24 R_PAIR blocks at [x8+1344..2879] (cols 16..63, 24 pairs x 64B):
add x9,x8,#1344
mov x17,xzr
mov x22,#24
2:
add x10,x10,#64
add x11,x11,#64
add x12,x12,#64
add x13,x13,#64
add x14,x14,#64
add x15,x15,#64
add x16,x16,#64
st64b x10,[x9]
add x9,x9,#64
subs x22,x22,#1
b.ne 2b
ret

// Direct lock-free G -> B frame allocator (inlined in WORDS):
// Input: x14 = y_tag = x_Y[255:202], x29 = CB base ([x29,#2240..2287]: YVIEW, k, c', u, group_first, G_YDROP).
// Output: x8 = YVIEW + (idx<<12) (or G_YDROP on bit-63 saturation); stamps w3 at [x8,#160] and increments u.
.macro YALLOC_B_P256
add x18,x29,#2240
ldp x8,x15,[x18]
ldp x16,x17,[x18,#16]
ldp x9,x3,[x18,#32]
and x0,x16,#0x1ff
orr x0,x0,x14,lsl #9
sub x1,x15,x9
and x1,x1,#0xffffffff
mov x2,#0x0c00000000000000
add x2,x2,#0xa80
dsb sy
stp x0,x1,[x2,#-64]
mov x0,#1
ldadd x0,x0,[x2]
and x1,x0,#0x1ffffff
add x8,x8,x1,lsl #12
tst x0,#0x8000000000000000
csel x8,x3,x8,ne
lsr x16,x16,#9
orr x16,x16,x17,lsl #44
str x16,[x8,#160]
add x17,x17,#1
str x17,[x18,#24]
.endm

// Complete P-256 WORDS builder: given canonical (x_Y, y_Y) at [sp+448] and [sp+480],
// allocates direct-B Y_VIEW slot x8 via YALLOC_B_P256 and writes all 45 live 64-B lines ([0..2879]):
//   [0..63] F_fast(2*y_Y), [64..127] (x_Y, x_Y^4_bar), [128..191] (x_Y^6_bar, w3, 0, 0),
//   [192..319] K6 T_LATCH, [320..1343] 8 FWD ptr blocks, [1344..2879] 24 R_PAIR ptr blocks.
// Note: [sp+512] = R_SQ = 2^114 mod p, [sp+544] = R_SQ2 = 2^228 mod p, [sp+576] = 1 (4 limbs).
// Preserves x25=G34_SCRATCH_K6, x26=SQ_T0, x27=SQ_T2, x29=CB, sp.
.globl p256_words_emit
p256_words_emit:
stp x19,x20,[sp,#-192]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x28,x30,[sp,#48]
// Caller's frame is at sp+192: x_Y=[sp+640], y_Y=[sp+672], R_SQ=[sp+704], R_SQ2=[sp+736], ONE=[sp+768].
add x24,sp,#640
ldp x10,x11,[x24]
ldp x12,x13,[x24,#16]
lsr x14,x13,#10
YALLOC_B_P256
str x8,[sp,#64]
// Store x_Y at [x8+64] and emit OFFS_K6_X1:
add x24,sp,#640
ldp x10,x11,[x24]
ldp x12,x13,[x24,#16]
stp x10,x11,[x8,#64]
stp x12,x13,[x8,#80]
OFFS_K6_X1
// Compute x1_bar = SQ_MUL(x_Y, R_SQ2) -> [sp+96]
add x24,sp,#640
ldp x10,x11,[x24]
ldp x12,x13,[x24,#16]
add x2,sp,#736
bl fe_mul_bar_h
stp x10,x11,[sp,#96]
stp x12,x13,[sp,#112]
// x2_bar = SQ_SQR(x1_bar) -> [sp+128]; x2_std = SQ_MUL(x2_bar, 1) -> canonical -> OFFS_K6_X2
bl fe_sqr_bar_h
stp x10,x11,[sp,#128]
stp x12,x13,[sp,#144]
add x2,sp,#768
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldr x8,[sp,#64]
OFFS_K6_X2 x10,x11,x12,x13,x14,x15,x16
// x3_bar = SQ_MUL(x2_bar, x1_bar) -> [sp+160]; x3_std -> canonical -> OFFS_K6_X3
ldp x10,x11,[sp,#128]
ldp x12,x13,[sp,#144]
add x2,sp,#96
bl fe_mul_bar_h
stp x10,x11,[sp,#160]
stp x12,x13,[sp,#176]
add x2,sp,#768
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldr x8,[sp,#64]
OFFS_K6_X3 x10,x11,x12,x13,x14,x15,x16
// x4_bar = SQ_SQR(x2_bar) -> store x4_bar at [x8+96] AND x4_std -> canonical -> OFFS_K6_X4
ldp x10,x11,[sp,#128]
ldp x12,x13,[sp,#144]
bl fe_sqr_bar_h
ldr x8,[sp,#64]
stp x10,x11,[x8,#96]
stp x12,x13,[x8,#112]
add x2,sp,#768
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldr x8,[sp,#64]
OFFS_K6_X4 x10,x11,x12,x13,x14,x15,x16
// x5_bar = SQ_MUL(x4_bar, x1_bar); x5_std -> canonical -> OFFS_K6_X5
ldp x10,x11,[x8,#96]
ldp x12,x13,[x8,#112]
add x2,sp,#96
bl fe_mul_bar_h
add x2,sp,#768
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldr x8,[sp,#64]
OFFS_K6_X5 x10,x11,x12,x13,x14,x15,x16
// x6_bar = SQ_SQR(x3_bar) -> store x6_bar at [x8+128]
ldp x10,x11,[sp,#160]
ldp x12,x13,[sp,#176]
bl fe_sqr_bar_h
ldr x8,[sp,#64]
stp x10,x11,[x8,#128]
stp x12,x13,[x8,#144]
stp xzr,xzr,[x8,#168]
str xzr,[x8,#184]
// Expand 8 FWD blocks + 24 R_PAIR blocks:
bl expand_k6_p256
// Compute 2*y_Y mod p -> [sp+96] and write 7-limb F_fast(2*y_Y) + &EM_NL_consts at [x8+0..63]:
add x24,sp,#672
ldp x10,x11,[x24]
ldp x12,x13,[x24,#16]
P256_ADD_CAN x10,x11,x12,x13,x10,x11,x12,x13,x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#96]
stp x12,x13,[sp,#112]
ldr x0,[sp,#64]
add x1,sp,#96
add x2,x25,#4096
bl p256_ffast_448
ldp x28,x30,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#192
ret

// Affine EC chain forward product (17 steps per chain, R_SQ-scaled product).
// Chain block x29 (2,304 B): [0..63]=C=(xC,yC), [64..1087]=16 step offsets [1..16]S, [1088..1151]=[33]S,
// [1152..2239]=17 pairs (prefix_prod_bar, dx_bar), [-128..-97]=prev chain's final prod_bar, [2240..2287]=YALLOC meta.
// Note: chain inputs C and step table are stored in canonical R_SQ-scaled form (x_bar, y_bar) so all 17 steps run
// natively at 44-insn SQ_SQR and 90-insn SQ_MUL!
.globl yfwd_chain
yfwd_chain:
stp x19,x20,[sp,#-128]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x28,x30,[sp,#48]
// Step 0: [33]S at x29+1088, out at x29+1152, prev prod at x29-128
add x8,x29,#1152
add x1,x29,#1088
ldp x14,x15,[x1]
ldp x16,x17,[x1,#16]
ldp x18,x19,[x29]
ldp x20,x21,[x29,#16]
P256_SUB_CAN x14,x15,x16,x17,x14,x15,x16,x17,x18,x19,x20,x21,x0,x1,x2,x3,x4,x5
stp x14,x15,[x8,#32]
stp x16,x17,[x8,#48]
ldp x10,x11,[x29,#-128]
ldp x12,x13,[x29,#-112]
add x2,x8,#32
bl fe_mul_bar_h
add x8,x29,#1152
stp x10,x11,[x8]
stp x12,x13,[x8,#16]
// Steps 1..16: offx = 64..1024, offp = 1216..2176
add x19,x29,#64
add x28,x29,#1216
mov x21,#16
1:
stp x21,x19,[sp,#64]
stp x28,x10,[sp,#80]
stp x11,x12,[sp,#96]
str x13,[sp,#112]
ldp x14,x15,[x19]
ldp x16,x17,[x19,#16]
ldp x18,x20,[x29]
ldp x22,x23,[x29,#16]
P256_SUB_CAN x14,x15,x16,x17,x14,x15,x16,x17,x18,x20,x22,x23,x0,x1,x2,x3,x4,x5
stp x14,x15,[x28,#32]
stp x16,x17,[x28,#48]
ldr x10,[sp,#88]
ldp x11,x12,[sp,#96]
ldr x13,[sp,#112]
add x2,x28,#32
bl fe_mul_bar_h
ldp x28,x1,[sp,#80]
stp x10,x11,[x28]
stp x12,x13,[x28,#16]
ldp x21,x19,[sp,#64]
add x19,x19,#64
add x28,x28,#64
subs x21,x21,#1
b.ne 1b
ldp x28,x30,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#128
ret

// Affine point step in R_SQ-scaled coordinates: op_y is P256_SUB_CAN (for C+S) or P256_ADD_CAN (for C-S);
// a0..a3, b0..b3 select (xC - x3) for C+S or (x3 - xC) for C-S.
.macro P256_POINT_STEP_CORE op_y,a0,a1,a2,a3,b0,b1,b2,b3
ldp x10,x11,[x19,#32]
ldp x12,x13,[x19,#48]
ldp x14,x15,[x29,#32]
ldp x16,x17,[x29,#48]
\op_y x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
add x2,sp,#32
bl fe_mul_bar_h
stp x10,x11,[sp,#96]
stp x12,x13,[sp,#112]
bl fe_sqr_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldp x14,x15,[sp,#224]
ldp x16,x17,[sp,#240]
P256_SUB_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#128]
stp x12,x13,[sp,#144]
ldp x14,x15,[x29]
ldp x16,x17,[x29,#16]
P256_SUB_CAN x10,x11,x12,x13,\a0,\a1,\a2,\a3,\b0,\b1,\b2,\b3,x0,x1,x2,x3,x4,x5
add x2,sp,#96
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldp x14,x15,[x29,#32]
ldp x16,x17,[x29,#48]
P256_SUB_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
.endm

.macro P256_POINT_EMIT_BAR op_y,a0,a1,a2,a3,b0,b1,b2,b3
P256_POINT_STEP_CORE \op_y,\a0,\a1,\a2,\a3,\b0,\b1,\b2,\b3
add x2,sp,#576
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#480]
stp x12,x13,[sp,#496]
ldp x10,x11,[sp,#128]
ldp x12,x13,[sp,#144]
add x2,sp,#576
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#448]
stp x12,x13,[sp,#464]
bl p256_words_emit
.endm

// Ordinary ybwd_chain: unwinds 17 batched inversions, emits 33 Y_VIEW frames (16 pairs + C), advances C <- C + [33]S.
// Caller frame sp has: [sp+0]=running inv_bar, [sp+512]=R_SQ, [sp+544]=R_SQ2, [sp+576]=ONE.
.globl ybwd_chain
ybwd_chain:
str x30,[sp,#368]
add x19,x29,#1024
add x28,x29,#2176
mov x21,#16
1:
stp x21,x19,[sp,#320]
str x28,[sp,#336]
// inv_dx = inv_all * prev_prod
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
sub x2,x28,#64
bl fe_mul_bar_h
stp x10,x11,[sp,#32]
stp x12,x13,[sp,#48]
// inv_all_next = inv_all * dx
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
ldr x28,[sp,#336]
add x2,x28,#32
bl fe_mul_bar_h
stp x10,x11,[sp]
stp x12,x13,[sp,#16]
// sum_x = (xC_bar + xS_bar) mod p -> [sp+224]
ldr x19,[sp,#328]
ldp x10,x11,[x29]
ldp x12,x13,[x29,#16]
ldp x14,x15,[x19]
ldp x16,x17,[x19,#16]
P256_ADD_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#224]
stp x12,x13,[sp,#240]
// Emit C + [j]S and C - [j]S:
P256_POINT_EMIT_BAR P256_SUB_CAN,x14,x15,x16,x17,x10,x11,x12,x13
ldr x19,[sp,#328]
P256_POINT_EMIT_BAR P256_ADD_CAN,x10,x11,x12,x13,x14,x15,x16,x17
ldp x21,x19,[sp,#320]
ldr x28,[sp,#336]
sub x19,x19,#64
sub x28,x28,#64
subs x21,x21,#1
b.ne 1b
// Final step 0: [33]S at x29+1088, prev_prod at x29-128, dx at x29+1184:
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
sub x2,x29,#128
bl fe_mul_bar_h
stp x10,x11,[sp,#32]
stp x12,x13,[sp,#48]
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
add x2,x29,#1184
bl fe_mul_bar_h
stp x10,x11,[sp]
stp x12,x13,[sp,#16]
// Emit center point C: unscale C_bar -> [sp+448..511] and emit!
ldp x10,x11,[x29]
ldp x12,x13,[x29,#16]
add x2,sp,#576
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#448]
stp x12,x13,[sp,#464]
ldp x10,x11,[x29,#32]
ldp x12,x13,[x29,#48]
add x2,sp,#576
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#480]
stp x12,x13,[sp,#496]
bl p256_words_emit
// Advance C_bar <- C_bar + [33]S_bar:
add x19,x29,#1088
ldp x10,x11,[x29]
ldp x12,x13,[x29,#16]
ldp x14,x15,[x19]
ldp x16,x17,[x19,#16]
P256_ADD_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#224]
stp x12,x13,[sp,#240]
P256_POINT_STEP_CORE P256_SUB_CAN,x14,x15,x16,x17,x10,x11,x12,x13
stp x10,x11,[x29,#32]
stp x12,x13,[x29,#48]
ldp x10,x11,[sp,#128]
ldp x12,x13,[sp,#144]
stp x10,x11,[x29]
stp x12,x13,[x29,#16]
ldr x30,[sp,#368]
ret

// Phase-0 mining ybwd_chain_m: emits 33 scaled x-coordinates m(X) = 2^-50 * x(X) mod p (at [x8+384..415], stride 512B),
// advances C_bar <- C_bar + [33]S_bar.
.macro P256_MINE_EMIT_X
add x2,sp,#576
bl fe_mul_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#448]
stp x12,x13,[sp,#464]
ldr x8,[x29,#2288]
add x0,x8,#384
add x1,sp,#448
bl p256_mine_scale
ldr x8,[x29,#2288]
add x8,x8,#512
str x8,[x29,#2288]
.endm

.globl ybwd_chain_m
ybwd_chain_m:
str x30,[sp,#368]
add x19,x29,#1024
add x28,x29,#2176
mov x21,#16
1:
stp x21,x19,[sp,#320]
str x28,[sp,#336]
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
sub x2,x28,#64
bl fe_mul_bar_h
stp x10,x11,[sp,#32]
stp x12,x13,[sp,#48]
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
ldr x28,[sp,#336]
add x2,x28,#32
bl fe_mul_bar_h
stp x10,x11,[sp]
stp x12,x13,[sp,#16]
ldr x19,[sp,#328]
ldp x10,x11,[x29]
ldp x12,x13,[x29,#16]
ldp x14,x15,[x19]
ldp x16,x17,[x19,#16]
P256_ADD_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#224]
stp x12,x13,[sp,#240]
// x(C + [j]S) only (no y needed for mining!)
ldp x10,x11,[x19,#32]
ldp x12,x13,[x19,#48]
ldp x14,x15,[x29,#32]
ldp x16,x17,[x29,#48]
P256_SUB_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
add x2,sp,#32
bl fe_mul_bar_h
bl fe_sqr_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldp x14,x15,[sp,#224]
ldp x16,x17,[sp,#240]
P256_SUB_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
P256_MINE_EMIT_X
// x(C - [j]S) only
ldr x19,[sp,#328]
ldp x10,x11,[x19,#32]
ldp x12,x13,[x19,#48]
ldp x14,x15,[x29,#32]
ldp x16,x17,[x29,#48]
P256_ADD_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
add x2,sp,#32
bl fe_mul_bar_h
bl fe_sqr_bar_h
P256_RED_CAN x10,x11,x12,x13,x0,x1,x2,x3,x4,x5
ldp x14,x15,[sp,#224]
ldp x16,x17,[sp,#240]
P256_SUB_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
P256_MINE_EMIT_X
ldp x21,x19,[sp,#320]
ldr x28,[sp,#336]
sub x19,x19,#64
sub x28,x28,#64
subs x21,x21,#1
b.ne 1b
// Final step 0 + emit x(C) + advance C <- C + [33]S:
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
sub x2,x29,#128
bl fe_mul_bar_h
stp x10,x11,[sp,#32]
stp x12,x13,[sp,#48]
ldp x10,x11,[sp]
ldp x12,x13,[sp,#16]
add x2,x29,#1184
bl fe_mul_bar_h
stp x10,x11,[sp]
stp x12,x13,[sp,#16]
ldp x10,x11,[x29]
ldp x12,x13,[x29,#16]
P256_MINE_EMIT_X
add x19,x29,#1088
ldp x10,x11,[x29]
ldp x12,x13,[x29,#16]
ldp x14,x15,[x19]
ldp x16,x17,[x19,#16]
P256_ADD_CAN x10,x11,x12,x13,x10,x11,x12,x13,x14,x15,x16,x17,x0,x1,x2,x3,x4,x5
stp x10,x11,[sp,#224]
stp x12,x13,[sp,#240]
P256_POINT_STEP_CORE P256_SUB_CAN,x14,x15,x16,x17,x10,x11,x12,x13
stp x10,x11,[x29,#32]
stp x12,x13,[x29,#48]
ldp x10,x11,[sp,#128]
ldp x12,x13,[sp,#144]
stp x10,x11,[x29]
stp x12,x13,[x29,#16]
ldr x30,[sp,#368]
ret

// Top-level P-256 yround dispatcher (sp frame >= 1024 B, SP=0 mod 64).
// [sp+424]=CB_start, [sp+416]=CB_end, [sp+1016]=mode (1=ordinary, 0=mining),
// [sp+512]=R_SQ, [sp+544]=R_SQ2, [sp+576]=ONE.
.globl yround
yround:
str x30,[sp,#400]
mov x25,#0x7010000
movk x25,#0x2200,lsl #32
mov x26,#0x7400000000000000
mov x27,#0x7800000000000000
ldr x29,[sp,#424]
1:
bl yfwd_chain
add x29,x29,#2304
ldr x9,[sp,#416]
cmp x29,x9
b.ne 1b
sub x1,x29,#128
mov x0,sp
bl fe_inv_bar
ldr x9,[sp,#1016]
cbz x9,3f
2:
sub x29,x29,#2304
bl ybwd_chain
ldr x9,[sp,#424]
cmp x29,x9
b.ne 2b
ldr x30,[sp,#400]
ret
3:
sub x29,x29,#2304
bl ybwd_chain_m
ldr x9,[sp,#424]
cmp x29,x9
b.ne 3b
ldr x30,[sp,#400]
ret
