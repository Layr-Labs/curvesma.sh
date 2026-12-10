// NIST P-256 K=6 MX=96 (16 hexads, 48 mined pairs, 96 X's) zero-fold passive-wire fwd & fused bwd+CASP kernels.
// Exact 6-table non-overlapping middle-m SQ_TBL_RAW (31 insns, sgn in {-9..+9}), unfolded 77-insn LF_SQ_MUL_UF,
// zero-fold BWD_RPAIR / BWD_PAIR_EVAL / BWD_PAIR_TAIL / P256_INC_BODY, reordered MontMul1 + exact c_I*d_m correction,
// 5-bank Z_TRIG/Z_ACT (17x Z_0 for c_z in {-9..+7}, 5x ZZ2_W2 for x7 in {0..4}), 3-channel MUL_F192_3CH + c*r,
// and 2x direct lock-free CASP into half-zeroed HH_INLINE with single-word 3-in-1 packed 60-bit q_60 (EMIT=5/leaf).
// Strict SP = 0 mod 64 invariant everywhere (bwd borrows SP as 4,096-B aligned YVIEW cursor).
.text
.p2align 2

// Raw 6-table non-overlapping middle-m SQ_TBL_RAW #1 (31 insns):
// Inputs: (x10..x13)=x256, x16=sgn in {-9..+9}, sq0=SQ_T0_BASE, sq2=SQ_T2_BASE.
// Outputs: (x7, x2, x28, x5) + x9*2^256 (x9 in {0..4}).
// Preserves: x0, x1, x4, x8, x20..x27, x29, x30, sp (clobbers x19 via ld64b x12,[x10]).
.macro LF_SQ_RAW_1 sq0,sq2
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

// Raw 6-table non-overlapping middle-m SQ_TBL_RAW #2 (31 insns):
// Inputs: (x10..x13)=x256, x16=sgn in {-9..+9}, sq0=SQ_T0_BASE, sq2=SQ_T2_BASE.
// Outputs: (x0, x1, x4, x8) + x24*2^256 (x24 in {0..4}).
// Preserves: (x7, x2, x28, x5, x9), x20..x23, x25..x27, x29, x30, sp (clobbers x19 via ld64b x12,[x10]).
.macro LF_SQ_RAW_2 sq0,sq2
extr x14,x13,x12,#13
lsr x15,x13,#13
adds x14,x10,x14
adc x15,x11,x15
st64b x10,[\sq0]
ld64b x10,[\sq0]
ldp x3,x6,[\sq0,#64]
ldp x8,x24,[\sq0,#80]
adds x0,x11,x3
adcs x1,x12,x6
adcs x4,x13,x8
adcs x8,x14,x24
cset x24,hs
ld64b x12,[x10]
adds x0,x0,x12
adcs x1,x1,x13
adcs x4,x4,x14
adcs x8,x8,x15
adc x24,x24,xzr
ld64b x10,[x18]
adds x0,x0,x10
adcs x1,x1,x11
adcs x4,x4,x12
adcs x8,x8,x13
adc x24,x24,xzr
ld64b x10,[\sq2]
adds x0,x0,x10
adcs x1,x1,x11
adcs x4,x4,x12
adcs x8,x8,x13
adc x24,x24,xzr
.endm

// Exact signed fold of (r0..r3) + c_net*2^256 (c_net in {-5..+4}) into [0, 2^256) (9 insns hot).
// Uses unified P256_FOLD[0..31] at [x29 + 0..2047]. Clobbers x0..x7, x14; preserves x8..x13 (except r0..r3), x15..x30, sp.
.macro LF_FOLD_SIGNED r0,r1,r2,r3,c_net
and x14,\c_net,#31
add x14,x29,x14,lsl #6
ld64b x0,[x14]
adds \r0,\r0,x0
adcs \r1,\r1,x1
adcs \r2,\r2,x2
adcs \r3,\r3,x3
adc x4,x4,xzr
cbnz x4,lf_fs_\@
lf_fs_ok_\@:
.pushsection .text.cold
lf_fs_\@:
ldr x14,[x29,#-176]
add x14,x14,#1
str x14,[x29,#-176]
tbz x4,#63,lf_fsp_\@
add x14,x29,#1984
ld64b x0,[x14]
adds \r0,\r0,x0
adcs \r1,\r1,x1
adcs \r2,\r2,x2
adc \r3,\r3,x3
b lf_fs_ok_\@
lf_fsp_\@:
add x14,x29,#64
ld64b x0,[x14]
adds \r0,\r0,x0
adcs \r1,\r1,x1
adcs \r2,\r2,x2
adc \r3,\r3,x3
b lf_fs_ok_\@
.popsection
.endm

// Exact positive fold of (r0..r3) + c*2^256 (c in {0..17}) using unified P256_FOLD at [x29 + 0] (7 insns hot).
// Clobbers x3, x8..x15; preserves x0..x2, x4..x7, x16..x30, sp.
.macro LF_FOLD_POS r0,r1,r2,r3,c
add x3,x29,\c,lsl #6
ld64b x8,[x3]
adds \r0,\r0,x8
adcs \r1,\r1,x9
adcs \r2,\r2,x10
adcs \r3,\r3,x11
b.hs lf_fp_\@
lf_fp_ok_\@:
.pushsection .text.cold
lf_fp_\@:
ldr x3,[x29,#-176]
add x3,x3,#1
str x3,[x29,#-176]
add x3,x29,#64
ld64b x8,[x3]
adds \r0,\r0,x8
adcs \r1,\r1,x9
adcs \r2,\r2,x10
adc \r3,\r3,x11
b lf_fp_ok_\@
.popsection
.endm

// Exact zero-fold SQ_MUL_UF (77 insns): (o0..o3) + co*2^256 = 2^-114 * ((x0,x1,x4,x8)+ca*2^256) * ((x20..x23)+cb*2^256) (mod p).
// Output carry co in {-5..+4}. Preserves x19..x23 (unless output), x25..x27 (unless output), x29, x30, sp.
.macro LF_SQ_MUL_UF o0,o1,o2,o3,co,ca,cb
adds x10,x0,x20
adcs x11,x1,x21
adcs x12,x4,x22
adcs x13,x8,x23
adc x16,\ca,\cb
LF_SQ_RAW_1 x26,x27
subs x10,x0,x20
sbcs x11,x1,x21
sbcs x12,x4,x22
sbcs x13,x8,x23
sbc x16,\ca,\cb
LF_SQ_RAW_2 x26,x27
subs \o0,x7,x0
sbcs \o1,x2,x1
sbcs \o2,x28,x4
sbcs \o3,x5,x8
sbc \co,x9,x24
.endm

// Exact folded SQ_MUL_F (86 insns hot): (o0..o3) = 2^-114 * ((x0,x1,x4,x8)+ca*2^256) * ((x20..x23)+cb*2^256) mod p in [0, 2^256).
.macro LF_SQ_MUL_F o0,o1,o2,o3,ca,cb
LF_SQ_MUL_UF \o0,\o1,\o2,\o3,x24,\ca,\cb
LF_FOLD_SIGNED \o0,\o1,\o2,\o3,x24
.endm

// Helper: 2-poly 5-limb add from [bp] (64B = colA + colB) into (x16..x19,x7) and (x0,x2,x5,x6,c2).
.macro LF_AD5 a,b,d,e,c,f,g,h,i,o
adds \o,\a,\f
adcs \b,\b,\g
adcs \d,\d,\h
adcs \e,\e,\i
adc \c,\c,xzr
.endm

.macro LF_ZB0N bp
ld64b x8,[\bp]
LF_AD5 x16,x17,x18,x19,x7,x8,x9,x10,x11,x16
LF_AD5 x0,x2,x5,x6,x30,x12,x13,x14,x15,x0
.endm

.macro LF_ZB0N_28 bp
ld64b x8,[\bp]
LF_AD5 x16,x17,x18,x19,x7,x8,x9,x10,x11,x16
LF_AD5 x0,x2,x5,x6,x28,x12,x13,x14,x15,x0
.endm

.macro LF_ZB0N_R bp
ld64b x8,[\bp]
LF_AD5 x20,x21,x22,x23,x25,x8,x9,x10,x11,x20
LF_AD5 x0,x1,x2,x3,x4,x12,x13,x14,x15,x0
.endm

// ============================================================================
// FWD: K=6 MX=96 forward product (8 FWD_BLKs = 16 hexads per Y).
// Live across all 8 blocks: x20..x23=acc_bar, x25=Q_ACC, x26..x27=SQ_T0/T2, x30=Y_VIEW.
// Q_ACC record layout (64 B): [Q_h (32 B), acc_prev (32 B)] -> single st64b x16,[x25]!
// ABI: x0=n_Y (>=0), x1=Y_VIEW base (4096-B aligned), x3=Q_ACC_start (Q_ACC_anchor - 1024*n_Y),
//      x28=G_SUB_CONST+2048*sub (16 Q_g_bar consts at +0..+511), x24..x27=running acc_bar.
// Returns: x0 = fixup_cnt, x24..x27 = updated acc_bar. Preserves x19..x23, x28, x29, x30, sp.
// ============================================================================
.macro FWD_BLK_P256 co,pa
ldr x28,[x29,#-192]
add x4,x28,#\co
ld64b x8,[x4]
ldp x16,x17,[x30,#128]
ldp x18,x19,[x30,#144]
adds x0,x16,x12
adcs x2,x17,x13
adcs x5,x18,x14
adcs x6,x19,x15
cset x28,hs
adds x16,x16,x8
adcs x17,x17,x9
adcs x18,x18,x10
adcs x19,x19,x11
cset x7,hs
add x4,x30,#\pa
ldp x3,x24,[x4]
LF_ZB0N_28 x3
LF_ZB0N_28 x24
ldp x3,x24,[x4,#16]
LF_ZB0N_28 x3
LF_ZB0N_28 x24
ldp x3,x24,[x4,#32]
LF_ZB0N_28 x3
LF_ZB0N_28 x24
ldp x3,x24,[x4,#48]
LF_ZB0N_28 x3
LF_ZB0N_28 x24
ldp x3,x24,[x4,#64]
LF_ZB0N_28 x3
LF_ZB0N_28 x24
ldp x3,x24,[x4,#80]
LF_ZB0N_28 x3
LF_ZB0N_28 x24
// Fold Q_{2k} in (x16..x19) and Q_{2k+1} in (x0,x2,x5,x6) (7 insns each, unified [x29+0]!)
LF_FOLD_POS x16,x17,x18,x19,x7
LF_FOLD_POS x0,x2,x5,x6,x28
stp x0,x2,[x29,#-160]
stp x5,x6,[x29,#-144]
// Write [Q_{2k}, acc_bar] in ONE st64b x16,[x25], read Q_{2k} into (x0,x1,x4,x8) + advance x25+=64 via post-indexed ldp!
st64b x16,[x25]
ldp x4,x8,[x25,#16]
ldp x0,x1,[x25],#64
LF_SQ_MUL_F x20,x21,x22,x23,xzr,xzr
// Load Q_{2k+1} into (x16..x19), write [Q_{2k+1}, acc_bar_next] in ONE st64b x16,[x25], reload Q_{2k+1} + advance x25+=64!
ldp x16,x17,[x29,#-160]
ldp x18,x19,[x29,#-144]
st64b x16,[x25]
ldp x4,x8,[x25,#16]
ldp x0,x1,[x25],#64
LF_SQ_MUL_F x20,x21,x22,x23,xzr,xzr
.endm

.macro FWD96_ONE
mov x4,#0x0c00000000000000
add x4,x4,#0x9c0
add x5,x30,#192
ld64b x8,[x5]
st64b x8,[x4]
add x5,x30,#256
add x4,x4,#64
ld64b x8,[x5]
st64b x8,[x4]
FWD_BLK_P256 0,320
FWD_BLK_P256 64,448
FWD_BLK_P256 128,576
FWD_BLK_P256 192,704
FWD_BLK_P256 256,832
FWD_BLK_P256 320,960
FWD_BLK_P256 384,1088
FWD_BLK_P256 448,1216
add x30,x30,#4096
.endm

.globl fwd
fwd:
stp x19,x20,[sp,#-128]!
stp x21,x22,[sp,#16]
stp x23,x29,[sp,#32]
stp x28,x30,[sp,#48]
cbz x0,fwd_ret
mov x29,#0x7010000
movk x29,#0x2200,lsl #32
str xzr,[x29,#-176]
stp x0,x28,[x29,#-200]
mov x20,x24
mov x21,x25
mov x22,x26
mov x23,x27
mov x25,x3
mov x30,x1
ldp x26,x27,[x29,#-48]
1:
FWD96_ONE
ldr x0,[x29,#-200]
subs x0,x0,#1
str x0,[x29,#-200]
b.ne 1b
mov x24,x20
mov x25,x21
mov x26,x22
mov x27,x23
ldr x0,[x29,#-176]
fwd_ret:
ldp x28,x30,[sp,#48]
ldp x23,x29,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#128
ret

// ============================================================================
// BWD: Fused K=6 MX=96 zero-fold backward unwind + 31-insn SQ_TBL + 5-bank Z + MUL_F192_3CH + 2x CASP!
// ============================================================================
.macro MUL_F192_3CH v0,v1,v2,v3,r0,r1,r2,r3,r4,r5,r6,o2,o1,o0,t
umulh \o2,\v0,\r5
madd \o2,\v0,\r6,\o2
umulh \t,\v1,\r4
madd \o2,\v1,\r5,\o2
add \o2,\o2,\t
umulh \t,\v2,\r3
madd \o2,\v2,\r4,\o2
add \o2,\o2,\t
umulh \t,\v3,\r2
madd \o2,\v3,\r3,\o2
add \o2,\o2,\t
umulh \o1,\v0,\r4
madd \o1,\v0,\r5,\o1
umulh \t,\v1,\r3
madd \o1,\v1,\r4,\o1
add \o1,\o1,\t
umulh \t,\v2,\r2
madd \o1,\v2,\r3,\o1
add \o1,\o1,\t
umulh \t,\v3,\r1
madd \o1,\v3,\r2,\o1
add \o1,\o1,\t
umulh \o0,\v0,\r3
madd \o0,\v0,\r4,\o0
umulh \t,\v1,\r2
madd \o0,\v1,\r3,\o0
add \o0,\o0,\t
umulh \t,\v2,\r1
madd \o0,\v2,\r2,\o0
add \o0,\o0,\t
umulh \t,\v3,\r0
madd \o0,\v3,\r1,\o0
add \o0,\o0,\t
.endm

// Direct lock-free CASP cold handlers (HH_H = 7 - 1 = 6; HH_HL = 6 - 1 = 5; HH_D = 3 insns).
// Stores 32-B R2_OVERFLOW record: [x12+0]=t0, [x12+8]=t1, [x12+16]=q_60, [x12+24]=s (bucket addr).
.macro P256_HH_M zlbl,dlbl,elbl,rlbl,q60
.pushsection .text.cold
\zlbl:
ldp x20,x13,[x29,#-64]
ldadd x13,x12,[x20]
tbz x12,#63,\dlbl
stp x10,x11,[x12]
stp \q60,x5,[x12,#16]
\elbl:
ldp x12,x13,[x29,#-112]
b \rlbl
\dlbl:
str xzr,[x20]
dsb sy
b \elbl
.popsection
.endm

.macro P256_HH_P zlbl,dlbl,elbl,rlbl,q60
.pushsection .text.cold
\zlbl:
ldp x20,x13,[x29,#-64]
ldadd x13,x12,[x20]
tbz x12,#63,\dlbl
stp x10,x11,[x12]
stp \q60,x5,[x12,#16]
\elbl:
b \rlbl
\dlbl:
str xzr,[x20]
dsb sy
b \elbl
.popsection
.endm

// Zero-fold P-256 incidence body (122 insns hot, 0 cold fold sites, 0 carry drops, JPATH=0):
// Entry: z=(x8,x9,x10,x11), c_z=x28 (in {-9..+7}), x19=&AP(j), x29=G34_SCRATCH_K6, sp=Y_base.
.macro P256_INC_BODY
ld64b x20,[x19]
extr x4,x11,x10,#13
lsr x5,x11,#13
adds x12,x8,x4
adc x13,x9,x5
mov x14,x28
st64b x8,[x20]
ld64b x0,[x20]
ldp x5,x6,[x20,#64]
ldp x14,x15,[x20,#80]
adds x1,x1,x5
adcs x2,x2,x6
adcs x3,x3,x14
adcs x4,x4,x15
cset x7,hs
ld64b x12,[x0]
adds x1,x1,x12
adcs x2,x2,x13
adcs x3,x3,x14
adcs x4,x4,x15
adc x7,x7,xzr
ld64b x12,[x27]
adds x1,x1,x12
adcs x2,x2,x13
adcs x3,x3,x14
adcs x4,x4,x15
adc x7,x7,xzr
ld64b x12,[x21]
adds x12,x1,x12
adcs x13,x2,x13
adcs x14,x3,x14
adcs x15,x4,x15
adc x7,x7,xzr
st64b x8,[x22]
stp x28,x7,[x22,#64]
ld64b x2,[x22]
ld64b x10,[x23]
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
ld64b x6,[x24]
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
ld64b x10,[x25]
adds x6,x6,x10
adcs x7,x7,x11
adcs x8,x8,x12
adcs x9,x9,x13
cset x20,hs
add x2,x2,x14
add x3,x3,x15
add x4,x4,x16
ld64b x10,[x26]
adds x6,x6,x10
adcs x7,x7,x11
adcs x8,x8,x12
adcs x9,x9,x13
adc x20,x20,xzr
add x2,x2,x14
add x3,x3,x15
add x4,x4,x16
ld64b x12,[sp]
MUL_F192_3CH x6,x7,x8,x9,x12,x13,x14,x15,x16,x17,x18,x21,x22,x23,x5
madd x21,x20,x14,x21
madd x22,x20,x13,x22
madd x23,x20,x12,x23
ld64b x10,[x19]
add x6,x2,x21
add x7,x3,x22
add x8,x4,x23
stp x6,x7,[x14]
bic x5,x15,x8,lsr #13
bfi x6,x7,#20,#20
bfi x6,x8,#44,#20
casp x12,x13,x10,x11,[x5]
cbnz x12,hh_m_\@
str x6,[x5,#2048]
ret_m_\@:
sub x2,x2,x21
sub x3,x3,x22
sub x4,x4,x23
stp x2,x3,[x14]
bic x5,x15,x4,lsr #13
bfi x2,x3,#20,#20
bfi x2,x4,#44,#20
casp x12,x13,x10,x11,[x5]
cbnz x12,hh_p_\@
str x2,[x5,#2048]
ret_p_\@:
P256_HH_M hh_m_\@,hd_m_\@,he_m_\@,ret_m_\@,x6
P256_HH_P hh_p_\@,hd_p_\@,he_p_\@,ret_p_\@,x2
.endm

// Unrolled hexad unwind step (170 insns): inv_acc in (x20..x23, c_inv=x25), live Q_ACC cursor in x30, SQ_T0/T2 in (x26,x27).
// Stores inv_Q_h[0..15] in unused P256_FOLD[18..25] gap [x29+1152..+1663] = [x30_pair - 512 .. -1].
.macro BWD_QSTEP ho
ldp x0,x1,[x30,#-32]
ldp x4,x8,[x30,#-16]
LF_SQ_MUL_F x10,x11,x12,x13,xzr,x25
add x3,x29,#\ho
stp x10,x11,[x3]
stp x12,x13,[x3,#16]
ldp x4,x8,[x30,#-48]
ldp x0,x1,[x30,#-64]!
LF_SQ_MUL_UF x20,x21,x22,x23,x25,xzr,x25
.endm

// Zero-fold BWD_RPAIR (99 insns): accumulates unfolded R_{2k} directly LIVE in (x20..x23, x25) with zero movs,
// and spills unfolded R_{2k+1} + c + SQ_T0/T2 in ONE st64b x0,[x28] to [x29+2048].
.macro BWD_RPAIR r_const_off,yv_off
add x5,x29,#\r_const_off
ld64b x8,[x5]
ldp x20,x21,[sp,#96]
ldp x22,x23,[sp,#112]
adds x0,x20,x12
adcs x1,x21,x13
adcs x2,x22,x14
adcs x3,x23,x15
cset x4,hs
adds x20,x20,x8
adcs x21,x21,x9
adcs x22,x22,x10
adcs x23,x23,x11
cset x25,hs
add x5,sp,#\yv_off
ldp x6,x7,[x5]
ldp x16,x17,[x5,#16]
ldp x18,x19,[x5,#32]
ldr x28,[x5,#48]
LF_ZB0N_R x6
LF_ZB0N_R x7
LF_ZB0N_R x16
LF_ZB0N_R x17
LF_ZB0N_R x18
LF_ZB0N_R x19
LF_ZB0N_R x28
ldp x6,x7,[x29,#-48]
add x28,x29,#2048
st64b x0,[x28]
.endm

// Zero-fold reordered BWD_PAIR_TAIL (363 insns):
// Entry: I_m in (x0,x1,x4,x8), c_I in x25 (in {-5..+4}), SQ_T0/T2 in (x26,x27), x3 = &PAIR_DESC[m], x30 = x29 + 1664.
// PAIR_DESC[m] word 5 (x17) = &AP(2m+1), word 7 (x19) = &AP(2m). In-place 64-B scratch at [x30] (P256_FOLD[26], unused).
.macro BWD_PAIR_TAIL
ld64b x12,[x3]
ldp x20,x21,[sp,#64]
ldp x22,x23,[sp,#80]
subs x20,x20,x12
sbcs x21,x21,x13
sbcs x22,x22,x14
sbcs x23,x23,x15
sbc x24,xzr,xzr
mul x2,x0,x16
umulh x10,x0,x16
mul x3,x1,x16
umulh x11,x1,x16
mul x5,x4,x16
umulh x9,x4,x16
mul x6,x8,x16
umulh x7,x8,x16
adds x3,x3,x10
adcs x5,x5,x11
adcs x6,x6,x9
adc x7,x7,xzr
lsl x10,x2,#32
lsr x11,x2,#32
adds x12,x3,x10
adcs x13,x5,x11
adcs x14,x6,x2
adcs x15,x7,x2
adc x18,xzr,xzr
subs x14,x14,x10
sbcs x15,x15,x11
sbc x18,x18,xzr
mul x10,x16,x25
smulh x11,x16,x25
adds x15,x15,x10
adc x16,x18,x11
st64b x12,[x30]
LF_SQ_MUL_UF x20,x21,x22,x23,x24,x25,x24
ld64b x12,[x30]
mov x25,x17
st64b x20,[x30]
subs x8,x20,x12
sbcs x9,x21,x13
sbcs x10,x22,x14
sbcs x11,x23,x15
sbc x28,x24,x16
P256_INC_BODY
ldp x8,x9,[x30]
ldp x10,x11,[x30,#16]
ldp x28,x19,[x30,#32]
P256_INC_BODY
.endm

// Pair 2k (R_{2k} LIVE in x20..x23, c_R in x25; inv_Q_h direct at [x30+ho0..ho1]; PAIR_DESC[m] at x29 - psub):
.macro BWD_PAIR_LIVE ho0,ho1,psub
ldp x0,x1,[x30,#\ho0]
ldp x4,x8,[x30,#\ho1]
ldp x26,x27,[x29,#-48]
LF_SQ_MUL_UF x0,x1,x4,x8,x25,xzr,x25
sub x3,x29,#\psub
BWD_PAIR_TAIL
.endm

// Pair 2k+1 (R_{2k+1} + c + SQ_T0/T2 loaded via ONE ld64b x20,[x3] from [x29+2048]; inv_Q_h direct at [x30+ho0..ho1]):
.macro BWD_PAIR_SPILL ho0,ho1,psub
ldp x0,x1,[x30,#\ho0]
ldp x4,x8,[x30,#\ho1]
add x3,x29,#2048
ld64b x20,[x3]
LF_SQ_MUL_UF x0,x1,x4,x8,x25,xzr,x24
sub x3,x29,#\psub
BWD_PAIR_TAIL
.endm

// Unwind all 16 hexads for one Y (sp = Y_base, Q_ACC cursor in [x29-208], unfolded inv_acc in [x29-256..-224]):
.macro BWD_ONE_Y
ldr x4,[sp,#160]
str x4,[x29,#-120]
mov x4,#0x0c00000000000000
add x4,x4,#0x9c0
add x5,sp,#192
ld64b x8,[x5]
st64b x8,[x4]
ldp x20,x21,[x29,#-256]
ldp x22,x23,[x29,#-240]
ldr x25,[x29,#-224]
ldp x26,x27,[x29,#-48]
ldr x30,[x29,#-208]
BWD_QSTEP 1632
BWD_QSTEP 1600
BWD_QSTEP 1568
BWD_QSTEP 1536
BWD_QSTEP 1504
BWD_QSTEP 1472
BWD_QSTEP 1440
BWD_QSTEP 1408
BWD_QSTEP 1376
BWD_QSTEP 1344
BWD_QSTEP 1312
BWD_QSTEP 1280
BWD_QSTEP 1248
BWD_QSTEP 1216
BWD_QSTEP 1184
BWD_QSTEP 1152
str x30,[x29,#-208]
add x30,x29,#1664
stp x20,x21,[x29,#-256]
stp x22,x23,[x29,#-240]
str x25,[x29,#-224]
// Hexad pair 0 (hexads 0,1; pairs 0..5):
BWD_RPAIR 2560,1344
BWD_PAIR_LIVE -512,-496,3584
BWD_PAIR_SPILL -512,-496,3520
BWD_RPAIR 2624,1408
BWD_PAIR_LIVE -512,-496,3456
BWD_PAIR_SPILL -480,-464,3392
BWD_RPAIR 2688,1472
BWD_PAIR_LIVE -480,-464,3328
BWD_PAIR_SPILL -480,-464,3264
// Hexad pair 1 (hexads 2,3; pairs 6..11):
BWD_RPAIR 2752,1536
BWD_PAIR_LIVE -448,-432,3200
BWD_PAIR_SPILL -448,-432,3136
BWD_RPAIR 2816,1600
BWD_PAIR_LIVE -448,-432,3072
BWD_PAIR_SPILL -416,-400,3008
BWD_RPAIR 2880,1664
BWD_PAIR_LIVE -416,-400,2944
BWD_PAIR_SPILL -416,-400,2880
// Hexad pair 2 (hexads 4,5; pairs 12..17):
BWD_RPAIR 2944,1728
BWD_PAIR_LIVE -384,-368,2816
BWD_PAIR_SPILL -384,-368,2752
BWD_RPAIR 3008,1792
BWD_PAIR_LIVE -384,-368,2688
BWD_PAIR_SPILL -352,-336,2624
BWD_RPAIR 3072,1856
BWD_PAIR_LIVE -352,-336,2560
BWD_PAIR_SPILL -352,-336,2496
// Hexad pair 3 (hexads 6,7; pairs 18..23):
BWD_RPAIR 3136,1920
BWD_PAIR_LIVE -320,-304,2432
BWD_PAIR_SPILL -320,-304,2368
BWD_RPAIR 3200,1984
BWD_PAIR_LIVE -320,-304,2304
BWD_PAIR_SPILL -288,-272,2240
BWD_RPAIR 3264,2048
BWD_PAIR_LIVE -288,-272,2176
BWD_PAIR_SPILL -288,-272,2112
// Hexad pair 4 (hexads 8,9; pairs 24..29):
BWD_RPAIR 3328,2112
BWD_PAIR_LIVE -256,-240,2048
BWD_PAIR_SPILL -256,-240,1984
BWD_RPAIR 3392,2176
BWD_PAIR_LIVE -256,-240,1920
BWD_PAIR_SPILL -224,-208,1856
BWD_RPAIR 3456,2240
BWD_PAIR_LIVE -224,-208,1792
BWD_PAIR_SPILL -224,-208,1728
// Hexad pair 5 (hexads 10,11; pairs 30..35):
BWD_RPAIR 3520,2304
BWD_PAIR_LIVE -192,-176,1664
BWD_PAIR_SPILL -192,-176,1600
BWD_RPAIR 3584,2368
BWD_PAIR_LIVE -192,-176,1536
BWD_PAIR_SPILL -160,-144,1472
BWD_RPAIR 3648,2432
BWD_PAIR_LIVE -160,-144,1408
BWD_PAIR_SPILL -160,-144,1344
// Hexad pair 6 (hexads 12,13; pairs 36..41):
BWD_RPAIR 3712,2496
BWD_PAIR_LIVE -128,-112,1280
BWD_PAIR_SPILL -128,-112,1216
BWD_RPAIR 3776,2560
BWD_PAIR_LIVE -128,-112,1152
BWD_PAIR_SPILL -96,-80,1088
BWD_RPAIR 3840,2624
BWD_PAIR_LIVE -96,-80,1024
BWD_PAIR_SPILL -96,-80,960
// Hexad pair 7 (hexads 14,15; pairs 42..47):
BWD_RPAIR 3904,2688
BWD_PAIR_LIVE -64,-48,896
BWD_PAIR_SPILL -64,-48,832
BWD_RPAIR 3968,2752
BWD_PAIR_LIVE -64,-48,768
BWD_PAIR_SPILL -32,-16,704
BWD_RPAIR 4032,2816
BWD_PAIR_LIVE -32,-16,640
BWD_PAIR_SPILL -32,-16,576
.endm

// Top-level bwd:
// ABI: x0=n_Y (>=1), sp=YVIEW+((off+n_Y-1)<<12) (4096-B aligned), x6=Q_ACC_anchor,
//      x24..x27=inv_acc_bar, x3=w2_base (bit 0 set inside).
// Returns: x0=fixup_cnt, x24..x27=updated inv_acc_bar in [0, 2^256). Preserves x30, caller sp restored by ychunk.
.globl bwd
bwd:
mov x29,#0x7010000
movk x29,#0x2200,lsl #32
stp x19,x20,[x29,#-512]
stp x21,x22,[x29,#-496]
stp x23,x30,[x29,#-480]
orr x3,x3,#1
str x3,[x29,#-128]
stp x24,x25,[x29,#-256]
stp x26,x27,[x29,#-240]
str xzr,[x29,#-224]
stp x6,x0,[x29,#-208]
str xzr,[x29,#-176]
bwd_loop:
BWD_ONE_Y
sub sp,sp,#4096
ldr x0,[x29,#-200]
subs x0,x0,#1
str x0,[x29,#-200]
b.ne bwd_loop
dsb sy
ldp x24,x25,[x29,#-256]
ldp x26,x27,[x29,#-240]
ldr x15,[x29,#-224]
LF_FOLD_SIGNED x24,x25,x26,x27,x15
ldp x23,x30,[x29,#-480]
ldp x21,x22,[x29,#-496]
ldp x19,x20,[x29,#-512]
ldr x0,[x29,#-176]
ret
