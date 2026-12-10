// One-time per-G scratch/aperture initializer (MX=96, K=6, NIST P-256 passive-wire).
// ABI: x0 = G34_SCRATCH_K6 (0x2200_0701_0000). Preserves sp; SP=0 mod 64 (0 stack).
// Layout around x29 = x0 (backed [x0 - 16384, x0 + 16384)):
//   [x0 - 9728 .. -3585]: AP[0..95] ([SQ_T0, SQ_T2, Z_TRIG(j), Z_ACT+256..1024, SQ_T1])
//   [x0 - 3584 .. -513]:  PAIR_DESC[0..47] (+40 = &AP(2m+1), +48 = 0, +56 = &AP(2m); 1-insn sub!)
//   [x0 - 512  .. -129]:  bwd/fwd local scratch
//   [x0 - 128  .. -65]:   EM_NL_consts ([w2|1, w3, 0, 0, H_LATCH, HH_MASK, H_OVF_CUR, #32])
//   [x0 - 64   .. -49]:   [H_OVF_CUR, #32] (for cold CASP hit ldp [x29,#-64])
//   [x0 - 48   .. -17]:   [SQ_T0_BASE, SQ_T2_BASE, SQ_T1_BASE, x0]
//   [x0 + 0    .. +2047]: Unified P256_FOLD[0..17, 27..31] (+1152..+1663: inv_Q_h[0..15]; +1664..+1727: pair scratch)
//   [x0 + 2048 .. +2111]: R_{2k+1} 64-B spill slot (+2048..+2559 free scratch)
//   [x0 + 2560 .. +4095]: R_q_bar[0..47] (48 x 32 B)
//   [x0 + 4096 .. +4159]: K448[0..6] + 0 (floor(2^704 / p) - 2^448 for P256_FFAST_448)
.text
.p2align 2
.globl xframe_init
xframe_init:
// 1. EM_NL_consts at [x0 - 128], [H_OVF_CUR, #32] at [x0 - 64], SQ bases at [x0 - 48]
stp xzr,xzr,[x0,#-112]
mov x1,#0x0c00000000000000
movn x2,#0x080f
movk x2,#0x7101,lsl #48
stp x1,x2,[x0,#-96]
mov x1,#0x7200000000000000
mov x2,#32
stp x1,x2,[x0,#-80]
stp x1,x2,[x0,#-64]
mov x1,#0x7400000000000000
mov x2,#0x7800000000000000
mov x3,#0x7600000000000000
stp x1,x2,[x0,#-48]
stp x3,x0,[x0,#-32]

// 2. Unified P256_FOLD[0..17] at [x0 + 0..1151]: c * (2^256 - p) for c in 0..17, w4 = 0
// D = 2^256 - p = (1, 0xffffffff00000000, 0xffffffffffffffff, 0xfffffffe)
mov x4,#1
orr x5,xzr,#0xffffffff00000000
movn x6,#0
mov x7,#0xfffe
movk x7,#0xffff,lsl #16
mov x8,xzr
mov x9,xzr
mov x10,xzr
mov x11,xzr
mov x12,x0
mov x14,#18
1:
stp x8,x9,[x12]
stp x10,x11,[x12,#16]
stp xzr,xzr,[x12,#32]
stp xzr,xzr,[x12,#48]
adds x8,x8,x4
adcs x9,x9,x5
adcs x10,x10,x6
adc x11,x11,x7
add x12,x12,#64
subs x14,x14,#1
b.ne 1b

// 3. Unified P256_FOLD[31,30,29,28,27] (c = -1,-2,-3,-4,-5): k*p mod 2^256, w4 = -1
// p = (0xffffffffffffffff, 0xffffffff, 0, 0xffffffff00000001)
movn x4,#0
orr x5,xzr,#0xffffffff
mov x6,xzr
orr x7,xzr,#0xffffffff00000001
mov x8,x4
mov x9,x5
mov x10,x6
mov x11,x7
add x13,x0,#1984
mov x14,#5
3:
stp x8,x9,[x13]
stp x10,x11,[x13,#16]
stp x4,xzr,[x13,#32]
stp xzr,xzr,[x13,#48]
adds x8,x8,x4
adcs x9,x9,x5
adcs x10,x10,x6
adc x11,x11,x7
sub x13,x13,#64
subs x14,x14,#1
b.ne 3b

// 4. AP[0..95] at [x0 - 9728 .. -3585] (96 x 64-B per-X_j aperture lines)
mov x1,#0x7400000000000000
mov x2,#0x7800000000000000
mov x3,#0x0900000000000000
mov x4,#0x0900000000000000
add x4,x4,#0x6000
add x5,x4,#256
add x6,x4,#512
add x7,x4,#768
add x8,x4,#1024
mov x9,#0x7600000000000000
sub x11,x0,#4096
sub x11,x11,#4096
sub x11,x11,#1536
mov x12,#96
4:
stp x1,x2,[x11]
stp x3,x5,[x11,#16]
stp x6,x7,[x11,#32]
stp x8,x9,[x11,#48]
add x3,x3,#256
add x11,x11,#64
subs x12,x12,#1
b.ne 4b

// 5. PAIR_DESC[0..47] aperture pointers at [x0 - 3584 + 64*m + 40..56]
sub x11,x0,#3584
sub x13,x0,#4096
sub x13,x13,#4096
sub x13,x13,#1536
mov x12,#48
5:
add x14,x13,#64
str x14,[x11,#40]
stp xzr,x13,[x11,#48]
add x13,x13,#128
add x11,x11,#64
subs x12,x12,#1
b.ne 5b

// 6. K448[0..6] at [x0 + 4096] (floor(2^704 / p) - 2^448)
add x11,x0,#4096
movn x1,#8
movk x1,#0xfff7,lsl #32
movn x2,#6
movk x2,#0xfffd,lsl #32
stp x1,x2,[x11]
mov x1,#2
movk x1,#5,lsl #32
mov x2,#3
stp x1,x2,[x11,#16]
movn x1,#0
movk x1,#0xfffe,lsl #32
movn x2,#1
movk x2,#0xfffe,lsl #32
stp x1,x2,[x11,#32]
orr x1,xzr,#0xffffffff
stp x1,xzr,[x11,#48]
ret
