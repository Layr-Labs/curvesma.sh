// NIST P-256 passive-wire routing, Phase-0/4 H<->G protocol, 1920x+48 8-insn 3-in-1 SWP HH_OVF ovf_scan,
// half-zeroed DC ZVA zero16384, and exact branchless P-256 table builders (zero Dirichlet search).
// Strict SP = 0 mod 64 across all stack frames.
.macro GENERIC_COMMIT cmd
stp x0,x30,[sp,#-128]!
stp x16,x17,[sp,#16]
mov x18,#\cmd
str x18,[sp,#32]
ldp x16,x17,[x0]
stp x16,x17,[sp,#48]
ldp x16,x17,[x0,#16]
stp x16,x17,[sp,#64]
ldp x16,x17,[x0,#32]
stp x16,x17,[sp,#80]
add x0,sp,#16
bl generic_send
ldp x0,x30,[sp],#128
.endm
.text
.p2align 2

.globl gate
gate:
subs xzr,x0,x2
sbcs xzr,x1,x3
cset x0,lo
ret

.globl dlv
dlv:
ldp x1,x2,[x0]
ldp x3,x4,[x0,#16]
ldp x5,x6,[x0,#32]
stp x3,x4,[x2]
stp x5,x6,[x2,#16]
staddl x28,[x29]
ret

.globl tinit
tinit:
1:
str x2,[x1],#8
subs x0,x0,#1
b.ne 1b
ret

.globl wcnt
wcnt:
1:
ldaxr x2,[x0]
cmp x2,x1
b.eq 2f
wfe
b 1b
2:
ret

// ============================================================================
// Half-zeroed HH_INLINE / HH_OVF 4-KiB-stride DC ZVA zeroing (256 TiB/H + 8 TiB/H).
// ============================================================================
.macro Z1
dc zva,x1
add x1,x1,#4096
.endm
.macro Z8
Z1
Z1
Z1
Z1
Z1
Z1
Z1
Z1
.endm
.macro Z64
Z8
Z8
Z8
Z8
Z8
Z8
Z8
Z8
.endm
.macro Z512
Z64
Z64
Z64
Z64
Z64
Z64
Z64
Z64
.endm
.macro Z2048
Z512
Z512
Z512
Z512
.endm
.macro Z8192
Z2048
Z2048
Z2048
Z2048
.endm
.globl zero16384
zero16384:
1:
Z8192
Z8192
subs x0,x0,#4194304
b.ne 1b
ret

// ============================================================================
// Direct H <-> G Request / Reply Protocol (no relay tier R).
// Phase 4 (reqh): G_id = (w3[43:0] << 14) | w2[16:3] (58 bits; bit 0 is ordinary occupancy tag; bits [62:17] hold 46-bit k-1).
// Phase 0 (reqh0): G_id = w2[57:0] (bit 63 is mining occupancy tag).
// ============================================================================
.globl dlvq
dlvq:
ldp x1,x2,[x0]
ldp x3,x4,[x0,#16]
ldp x5,x6,[x0,#32]
ldadd x9,x8,[x10]
cmp x8,x11
b.hs 2f
stp x2,x3,[x8]
stp x4,x5,[x8,#16]
str x6,[x8,#32]
b 1f
2:
str x11,[x10]
1:
ldr x1,[x29]
adds x1,x1,x28
stlr x1,[x29]
b.lo 3f
add x7,x29,#2048
ldr x2,[x7]
add x2,x2,#1
stlr x2,[x7]
3:
ret

.macro REQPUT_P4
CONST x16,16
ldp x16,x17,[x16,#24]
mov x11,#1
stp x11,x16,[x0]
stp x17,x2,[x0,#16]
stp x3,x13,[x0,#32]
ubfx x16,x2,#3,#14
ubfx x17,x3,#0,#44
orr x16,x16,x17,lsl #14
mov x17,#0
GENERIC_COMMIT 1
add x13,x13,#0x4000
.endm

.macro REQPUT_P0
CONST x16,16
ldp x16,x17,[x16,#24]
mov x11,#1
stp x11,x16,[x0]
stp x17,x2,[x0,#16]
stp x3,x13,[x0,#32]
ubfx x16,x2,#0,#58
mov x17,#0
GENERIC_COMMIT 1
add x13,x13,#1536
.endm

.globl reqh
reqh:
1:
ldp x14,x15,[x12],#16
ldp x2,x3,[x14]
REQPUT_P4
ldp x2,x3,[x15]
REQPUT_P4
subs x9,x9,#1
b.ne 1b
ret

.globl reqh0
reqh0:
1:
ldp x14,x15,[x12],#16
ldp x2,x3,[x14]
REQPUT_P0
ldp x2,x3,[x15]
REQPUT_P0
subs x9,x9,#1
b.ne 1b
ret

.globl sendh_from_req
sendh_from_req:
ldp x7,x6,[x10]
ldr x8,[x10,#32]
.globl sendh
sendh:
1:
ldp x2,x3,[x1],#16
ldp x4,x5,[x1],#16
stp xzr,x8,[x0]
stp x2,x3,[x0,#16]
str x4,[x0,#32]
str x5,[x0,#40]
mov x16,x7
orr x17,x6,#0x2000000
GENERIC_COMMIT 0
dmb ish
add x8,x8,#32
subs x9,x9,#1
b.ne 1b
ret

// ============================================================================
// Phase-0 Single-Pool Global Mining (xemit_ovf, ovf_scan_p0, hh_ovf_clr, pfilt, ptick, psel_global).
// Filters m(X) = 2^-50 * x(X) mod p < 2^248 (stored at [x1,#384..#415]) and emits 171 contiguous bits m[247:77]:
//   d1 = m[120:77], d2 = m[164:121], p[63:19] = m[209:165], q[63:26] = m[247:210].
// ============================================================================
.globl xemit_ovf
xemit_ovf:
orr x2,x2,#0x8000000000000000
mov x5,#32
mov x19,#0x7200000000000000
mov x20,#0x0c00000000000000
1:
ldp x11,x12,[x1,#400]
tst x12,#0xff00000000000000
b.ne 2f
ldr x10,[x1,#392]
lsl x15,x10,#7
extr x14,x11,x10,#37
stp x15,x14,[x20]
extr x13,x12,x11,#18
lsl x12,x12,#8
ldadd x5,x18,[x19]
tbz x18,#63,3f
stp x2,x3,[x18]
stp x12,x13,[x18,#16]
2:
add x3,x3,#4
add x1,x1,#512
subs x7,x7,#1
b.ne 1b
dsb sy
and x2,x2,#0x7fffffffffffffff
ret
3:
str xzr,[x19]
dsb sy
b 2b

.macro OVF_REC_P0
ldp x6,x7,[x24],#32
bic x8,x16,x7,lsr #15
swp x24,x11,[x8]
cbnz x11,ovf_p0_chain\@
ovf_p0_done\@:
.pushsection .text.hit
ovf_p0_chain\@:
tbnz x11,#3,ovf_p0_firsttag\@
stp x11,x24,[x13,#16]!
str x13,[x8]
ldp x22,x23,[x11,#-32]
eor x12,x22,x6
cbhs x12,x20,ovf_p0_ret\@
eor x12,x23,x7
lsr x12,x12,#19
cbnz x12,ovf_p0_ret\@
cmp x14,x15
b.hs ovf_p0_ret\@
sub x12,x11,#48
sub x18,x24,#48
stp x12,x18,[x14],#16
str x14,[x9,#-160]
b ovf_p0_ret\@
ovf_p0_firsttag\@:
stp x11,x24,[x13,#16]!
str x13,[x8]
ldp x11,x19,[x11]
ldp x22,x23,[x19,#-32]
eor x12,x22,x6
cbhs x12,x20,ovf_p0_loop\@
eor x12,x23,x7
lsr x12,x12,#19
cbnz x12,ovf_p0_loop\@
cmp x14,x15
b.hs ovf_p0_ret\@
sub x12,x19,#48
sub x18,x24,#48
stp x12,x18,[x14],#16
str x14,[x9,#-160]
b ovf_p0_loop\@
ovf_p0_loop\@:
tbnz x11,#3,ovf_p0_middle\@
ldp x22,x23,[x11,#-32]
eor x12,x22,x6
cbhs x12,x20,ovf_p0_ret\@
eor x12,x23,x7
lsr x12,x12,#19
cbnz x12,ovf_p0_ret\@
cmp x14,x15
b.hs ovf_p0_ret\@
sub x12,x11,#48
sub x18,x24,#48
stp x12,x18,[x14],#16
str x14,[x9,#-160]
ovf_p0_ret\@:
b ovf_p0_done\@
ovf_p0_middle\@:
ldp x11,x19,[x11]
ldp x22,x23,[x19,#-32]
eor x12,x22,x6
cbhs x12,x20,ovf_p0_loop\@
eor x12,x23,x7
lsr x12,x12,#19
cbnz x12,ovf_p0_loop\@
cmp x14,x15
b.hs ovf_p0_ret\@
sub x12,x19,#48
sub x18,x24,#48
stp x12,x18,[x14],#16
str x14,[x9,#-160]
b ovf_p0_loop\@
.popsection
.endm

.globl ovf_scan_p0
ovf_scan_p0:
dsb sy
mov x9,#0x80000000000000
ldp x14,x15,[x9,#-160]
ldp x13,x25,[x9,#-144]
movn x16,#0x080f
movk x16,#0x0fff,lsl #32
movk x16,#0x7000,lsl #48
mov x20,#1
lsl x20,x20,#26
mov x0,#0x7200000000000000
ldr x1,[x0]
movn x2,#31
tbz x1,#63,0f
cmp x1,x2
b.lo 1f
0:
str xzr,[x0]
mov x1,x2
1:
ldr x24,[x9,#-128]
cmp x24,x1
b.hs 9f
str x1,[x9,#-128]
sub x3,x1,x24
lsr x3,x3,#5
add x24,x24,#16
2:
OVF_REC_P0
subs x3,x3,#1
b.ne 2b
9:
str x13,[x9,#-144]
dsb sy
ret

.globl hh_ovf_clr
hh_ovf_clr:
mov x0,#0x7200000000000000
ldr x1,[x0]
movn x2,#31
tbz x1,#63,0f
cmp x1,x2
b.lo 3f
0:
mov x1,x2
3:
mov x24,#0xfff8000000000000
cmp x24,x1
b.hs 2f
movn x16,#0x080f
movk x16,#0x0fff,lsl #32
movk x16,#0x7000,lsl #48
1:
ldr x7,[x24,#24]
bic x8,x16,x7,lsr #15
str xzr,[x8]
add x24,x24,#32
cmp x24,x1
b.lo 1b
2:
dsb sy
ret

.globl pfilt
pfilt:
ldp x4,x5,[x0]
ldp x6,x7,[x0,#16]
add x12,x0,#1536
ldp x8,x9,[x12]
ldp x10,x11,[x12,#16]
subs x12,x8,x4
sbcs x13,x9,x5
sbcs x14,x10,x6
sbcs x15,x11,x7
b.hs 1f
subs x12,x4,x8
sbcs x13,x5,x9
sbcs x14,x6,x10
sbcs x15,x7,x11
mov x4,x8
mov x5,x9
mov x6,x10
mov x7,x11
1:
orr x13,x13,x14
orr x13,x13,x15
cbnz x13,0f
cbz x12,0f
tbnz x12,#63,0f
orr x14,x4,x5
orr x15,x6,x7
orr x14,x14,x15
cbz x14,0f
ldp x8,x9,[x18]
ldp x12,x13,[x8]
ldp x14,x15,[x9]
eor x12,x12,x14
cbnz x12,2f
eor x8,x13,x15
tst x8,#3
b.ne 2f
mov x8,#0x2009
movk x8,#0x0080,lsl #16
movk x8,#0x0802,lsl #32
movk x8,#0x8020,lsl #48
lsr x13,x13,#7
lsr x15,x15,#7
umulh x13,x13,x8
umulh x15,x15,x8
lsr x13,x13,#9
lsr x15,x15,#9
cmp x13,x15
b.eq 0f
2:
mov x0,#1
ret
0:
mov x0,#0
ret

.globl ptick
ptick:
stp x25,x26,[sp,#-64]!
stp x27,x28,[sp,#16]
stp x29,x30,[sp,#32]
mov x25,x1
mov x26,x2
mov x27,x18
mov x28,#0
mov x29,#2
2:
mov x0,x25
mov x18,x27
bl pfilt
cbz x0,3f
ldp x4,x5,[x27]
stp x29,x19,[x21]
stp x24,x20,[x21,#16]
stp x4,x5,[x21,#32]
stp xzr,xzr,[x21,#48]
mov x0,x21
blr x22
add x28,x28,#1
3:
add x25,x25,#3072
add x27,x27,#16
add x20,x20,#1
subs x26,x26,#1
b.ne 2b
mov x3,x28
ldp x29,x30,[sp,#32]
ldp x27,x28,[sp,#16]
ldp x25,x26,[sp],#64
ret

.globl psel_global
psel_global:
stp x19,x20,[sp,#-128]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x28,x0
mov x7,#0x800000
cmp x1,x7
csel x29,x1,x7,lo
mov x23,x2
mov x27,x3
mov x26,x4
mov x24,x5
mov x25,x6
mov x22,#0
mov x21,#0x2009
movk x21,#0x0080,lsl #16
movk x21,#0x0802,lsl #32
movk x21,#0x8020,lsl #48
cbz x29,pg_fail
cbz x27,pg_ok
pg_loop:
ldp x8,x9,[x28]
ldp x10,x11,[x28,#16]
orr x14,x8,x9
orr x15,x10,x11
orr x14,x14,x15
cbz x14,pg_next
ldp x12,x13,[x28,#32]
ldp x14,x15,[x28,#48]
subs x0,x12,x8
sbcs x1,x13,x9
sbcs x2,x14,x10
sbcs x3,x15,x11
b.lo pg_next
orr x1,x1,x2
orr x1,x1,x3
cbnz x1,pg_next
cbz x0,pg_next
tbnz x0,#63,pg_next
ldp x16,x17,[x28,#64]
ldp x19,x20,[x28,#80]
cbz x16,pg_next
cbz x19,pg_next
lsr x7,x17,#7
umulh x7,x7,x21
lsr x7,x7,#9
and x17,x17,#3
orr x17,x17,x7,lsl #2
lsr x7,x20,#7
umulh x7,x7,x21
lsr x7,x7,#9
and x20,x20,#3
orr x20,x20,x7,lsl #2
eor x7,x16,x19
eor x0,x17,x20
orr x7,x7,x0
cbz x7,pg_next
eor x7,x16,x17
and x7,x7,x26
pg_chu:
add x0,x24,x7,lsl #4
ldp x2,x3,[x0]
cbz x2,pg_chu_ok
eor x2,x2,x16
eor x3,x3,x17
orr x2,x2,x3
cbz x2,pg_next
add x7,x7,#1
and x7,x7,x26
b pg_chu
pg_chu_ok:
eor x7,x19,x20
and x7,x7,x26
pg_chv:
add x1,x24,x7,lsl #4
ldp x2,x3,[x1]
cbz x2,pg_chv_ok
eor x2,x2,x19
eor x3,x3,x20
orr x2,x2,x3
cbz x2,pg_next
add x7,x7,#1
and x7,x7,x26
b pg_chv
pg_chv_ok:
eor x7,x8,x9
eor x7,x7,x10
eor x7,x7,x11
and x7,x7,x26
pg_a0:
add x2,x25,x7,lsl #5
ldp x4,x5,[x2]
ldp x6,x3,[x2,#16]
orr x18,x4,x5
orr x30,x6,x3
orr x18,x18,x30
cbz x18,pg_a0_ok
eor x4,x4,x8
eor x5,x5,x9
eor x6,x6,x10
eor x3,x3,x11
orr x4,x4,x5
orr x6,x6,x3
orr x4,x4,x6
cbz x4,pg_next
add x7,x7,#1
and x7,x7,x26
b pg_a0
pg_a0_ok:
eor x7,x12,x13
eor x7,x7,x14
eor x7,x7,x15
and x7,x7,x26
pg_a1:
add x3,x25,x7,lsl #5
ldp x4,x5,[x3]
ldp x6,x18,[x3,#16]
orr x30,x4,x5
orr x30,x30,x6
orr x30,x30,x18
cbz x30,pg_a1_ok
eor x4,x4,x12
eor x5,x5,x13
eor x6,x6,x14
eor x18,x18,x15
orr x4,x4,x5
orr x6,x6,x18
orr x4,x4,x6
cbz x4,pg_next
add x7,x7,#1
and x7,x7,x26
b pg_a1
pg_a1_ok:
stp x16,x17,[x0]
cmp x1,x0
b.ne pg_ins_chv
sub x7,x1,x24
lsr x7,x7,#4
pg_adv_chv:
add x7,x7,#1
and x7,x7,x26
add x1,x24,x7,lsl #4
ldr x4,[x1]
cbnz x4,pg_adv_chv
pg_ins_chv:
stp x19,x20,[x1]
stp x8,x9,[x2]
stp x10,x11,[x2,#16]
cmp x3,x2
b.ne pg_ins_a1
sub x7,x3,x25
lsr x7,x7,#5
pg_adv_a1:
add x7,x7,#1
and x7,x7,x26
add x3,x25,x7,lsl #5
ldp x4,x5,[x3]
ldp x6,x18,[x3,#16]
orr x4,x4,x5
orr x6,x6,x18
orr x4,x4,x6
cbnz x4,pg_adv_a1
pg_ins_a1:
stp x12,x13,[x3]
stp x14,x15,[x3,#16]
mov x4,x28
mov x5,#8
pg_copy:
ldp x6,x7,[x4],#16
stp x6,x7,[x23],#16
subs x5,x5,#1
b.ne pg_copy
add x22,x22,#1
cmp x22,x27
b.eq pg_ok
pg_next:
add x28,x28,#128
subs x29,x29,#1
b.ne pg_loop
pg_fail:
mov x0,#0
b pg_ret
pg_ok:
mov x0,#1
pg_ret:
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#128
ret

// ============================================================================
// End-of-group H overflow scanner: 1920x+48 compacted 8-insn SWP HH_OVF ovf_scan.
// Single-word 3-in-1 q_60 = (L_0[19:0] << 44) | (L_2[43:40] << 40) | (L_1[19:0] << 20) | L_2[19:0];
// R2_OVERFLOW stores [t0, t1, q_60, s] (32 B).
// Fast path checks |(q_60_A - q_60_B) mod 2^64| < 37<<44 (x17=37<<44, x20=74<<44).
// Shared cold 3-channel verifier checks full 44-bit x8 (on HH_OVF hits), non-wrapping |L_2[19:0]| <= 26,
// |L_1[19:0]| <= 26, and mod-2^20 |L_0[19:0]| <= 36 -> KB_168 (8 strips).
// OVF_SCAN_REC = 15401/1920 = 8.021354, OVF_CHAIN_VISIT = 7, OVF_VER = 26, OVF_INL_HIT = 29, OVF_LS1 = 32.
// ============================================================================
.macro OVF_REC idx
ldp x6,x8,[x24],#32
ldr x12,[x8,#2048]
sub x12,x12,x6
add x12,x12,x17
cbhi x20,x12,ovf_ih_\idx
ovf_ai_\idx:
and x10,x8,x16
swp x24,x11,[x10]
cbnz x11,ovf_chain_\idx
ovf_done_\idx:
.endm

.macro OVF_CHAIN_FAST idx
ovf_chain_\idx:
tbnz x11,#3,ovf_firsttag_\idx
stp x11,x24,[x13,#16]!
str x13,[x10]
ldr x22,[x11,#-32]
sub x12,x22,x6
add x12,x12,x17
cbhs x12,x20,ovf_done_\idx
b ovf_emit1_\idx
.endm

.macro OVF_CHAIN_HIT idx
ovf_emit1_\idx:
adr x12,ovf_done_\idx
b ovf_emit11_shared
ovf_firsttag_\idx:
stp x11,x24,[x13,#16]!
str x13,[x10]
ldp x11,x19,[x11]
ldr x22,[x19,#-32]
sub x12,x22,x6
add x12,x12,x17
cbhs x12,x20,ovf_loop_\idx
adr x12,ovf_loop_\idx
b ovf_emit19_shared
ovf_loop_\idx:
tbnz x11,#3,ovf_middle_\idx
ldr x22,[x11,#-32]
sub x12,x22,x6
add x12,x12,x17
cbhs x12,x20,ovf_ret_\idx
adr x12,ovf_done_\idx
b ovf_emit11_shared
ovf_ret_\idx:
b ovf_done_\idx
ovf_middle_\idx:
ldp x11,x19,[x11]
ldr x22,[x19,#-32]
sub x12,x22,x6
add x12,x12,x17
cbhs x12,x20,ovf_loop_\idx
adr x12,ovf_loop_\idx
b ovf_emit19_shared
.endm

.macro OVF_IHTRAMP idx
ovf_ih_\idx:
b ovf_ih_cold_\idx
.endm

.macro OVF_IH idx
.pushsection .text.cold
ovf_ih_cold_\idx:
adr x12,ovf_ai_\idx
b ovf_ih_shared
.popsection
.endm

.macro OVF_CHUNK48_H p
OVF_CHAIN_HIT \p_0
OVF_CHAIN_HIT \p_1
OVF_CHAIN_HIT \p_2
OVF_CHAIN_HIT \p_3
OVF_CHAIN_HIT \p_4
OVF_CHAIN_HIT \p_5
OVF_CHAIN_HIT \p_6
OVF_CHAIN_HIT \p_7
OVF_CHAIN_HIT \p_8
OVF_CHAIN_HIT \p_9
OVF_CHAIN_HIT \p_10
OVF_CHAIN_HIT \p_11
OVF_CHAIN_HIT \p_12
OVF_CHAIN_HIT \p_13
OVF_CHAIN_HIT \p_14
OVF_CHAIN_HIT \p_15
OVF_CHAIN_HIT \p_16
OVF_CHAIN_HIT \p_17
OVF_CHAIN_HIT \p_18
OVF_CHAIN_HIT \p_19
OVF_CHAIN_HIT \p_20
OVF_CHAIN_HIT \p_21
OVF_CHAIN_HIT \p_22
OVF_CHAIN_HIT \p_23
OVF_CHAIN_FAST \p_0
OVF_CHAIN_FAST \p_1
OVF_CHAIN_FAST \p_2
OVF_CHAIN_FAST \p_3
OVF_CHAIN_FAST \p_4
OVF_CHAIN_FAST \p_5
OVF_CHAIN_FAST \p_6
OVF_CHAIN_FAST \p_7
OVF_CHAIN_FAST \p_8
OVF_CHAIN_FAST \p_9
OVF_CHAIN_FAST \p_10
OVF_CHAIN_FAST \p_11
OVF_CHAIN_FAST \p_12
OVF_CHAIN_FAST \p_13
OVF_CHAIN_FAST \p_14
OVF_CHAIN_FAST \p_15
OVF_CHAIN_FAST \p_16
OVF_CHAIN_FAST \p_17
OVF_CHAIN_FAST \p_18
OVF_CHAIN_FAST \p_19
OVF_CHAIN_FAST \p_20
OVF_CHAIN_FAST \p_21
OVF_CHAIN_FAST \p_22
OVF_CHAIN_FAST \p_23
OVF_IHTRAMP \p_0
OVF_IHTRAMP \p_1
OVF_IHTRAMP \p_2
OVF_IHTRAMP \p_3
OVF_IHTRAMP \p_4
OVF_IHTRAMP \p_5
OVF_IHTRAMP \p_6
OVF_IHTRAMP \p_7
OVF_IHTRAMP \p_8
OVF_IHTRAMP \p_9
OVF_IHTRAMP \p_10
OVF_IHTRAMP \p_11
OVF_IHTRAMP \p_12
OVF_IHTRAMP \p_13
OVF_IHTRAMP \p_14
OVF_IHTRAMP \p_15
OVF_IHTRAMP \p_16
OVF_IHTRAMP \p_17
OVF_IHTRAMP \p_18
OVF_IHTRAMP \p_19
OVF_IHTRAMP \p_20
OVF_IHTRAMP \p_21
OVF_IHTRAMP \p_22
OVF_IHTRAMP \p_23
ovf_chk_\p:
OVF_REC \p_0
OVF_REC \p_1
OVF_REC \p_2
OVF_REC \p_3
OVF_REC \p_4
OVF_REC \p_5
OVF_REC \p_6
OVF_REC \p_7
OVF_REC \p_8
OVF_REC \p_9
OVF_REC \p_10
OVF_REC \p_11
OVF_REC \p_12
OVF_REC \p_13
OVF_REC \p_14
OVF_REC \p_15
OVF_REC \p_16
OVF_REC \p_17
OVF_REC \p_18
OVF_REC \p_19
OVF_REC \p_20
OVF_REC \p_21
OVF_REC \p_22
OVF_REC \p_23
OVF_REC \p_24
OVF_REC \p_25
OVF_REC \p_26
OVF_REC \p_27
OVF_REC \p_28
OVF_REC \p_29
OVF_REC \p_30
OVF_REC \p_31
OVF_REC \p_32
OVF_REC \p_33
OVF_REC \p_34
OVF_REC \p_35
OVF_REC \p_36
OVF_REC \p_37
OVF_REC \p_38
OVF_REC \p_39
OVF_REC \p_40
OVF_REC \p_41
OVF_REC \p_42
OVF_REC \p_43
OVF_REC \p_44
OVF_REC \p_45
OVF_REC \p_46
OVF_REC \p_47
.endm

.macro OVF_CHUNK48_T p
OVF_IHTRAMP \p_24
OVF_IHTRAMP \p_25
OVF_IHTRAMP \p_26
OVF_IHTRAMP \p_27
OVF_IHTRAMP \p_28
OVF_IHTRAMP \p_29
OVF_IHTRAMP \p_30
OVF_IHTRAMP \p_31
OVF_IHTRAMP \p_32
OVF_IHTRAMP \p_33
OVF_IHTRAMP \p_34
OVF_IHTRAMP \p_35
OVF_IHTRAMP \p_36
OVF_IHTRAMP \p_37
OVF_IHTRAMP \p_38
OVF_IHTRAMP \p_39
OVF_IHTRAMP \p_40
OVF_IHTRAMP \p_41
OVF_IHTRAMP \p_42
OVF_IHTRAMP \p_43
OVF_IHTRAMP \p_44
OVF_IHTRAMP \p_45
OVF_IHTRAMP \p_46
OVF_IHTRAMP \p_47
OVF_CHAIN_FAST \p_24
OVF_CHAIN_FAST \p_25
OVF_CHAIN_FAST \p_26
OVF_CHAIN_FAST \p_27
OVF_CHAIN_FAST \p_28
OVF_CHAIN_FAST \p_29
OVF_CHAIN_FAST \p_30
OVF_CHAIN_FAST \p_31
OVF_CHAIN_FAST \p_32
OVF_CHAIN_FAST \p_33
OVF_CHAIN_FAST \p_34
OVF_CHAIN_FAST \p_35
OVF_CHAIN_FAST \p_36
OVF_CHAIN_FAST \p_37
OVF_CHAIN_FAST \p_38
OVF_CHAIN_FAST \p_39
OVF_CHAIN_FAST \p_40
OVF_CHAIN_FAST \p_41
OVF_CHAIN_FAST \p_42
OVF_CHAIN_FAST \p_43
OVF_CHAIN_FAST \p_44
OVF_CHAIN_FAST \p_45
OVF_CHAIN_FAST \p_46
OVF_CHAIN_FAST \p_47
OVF_CHAIN_HIT \p_24
OVF_CHAIN_HIT \p_25
OVF_CHAIN_HIT \p_26
OVF_CHAIN_HIT \p_27
OVF_CHAIN_HIT \p_28
OVF_CHAIN_HIT \p_29
OVF_CHAIN_HIT \p_30
OVF_CHAIN_HIT \p_31
OVF_CHAIN_HIT \p_32
OVF_CHAIN_HIT \p_33
OVF_CHAIN_HIT \p_34
OVF_CHAIN_HIT \p_35
OVF_CHAIN_HIT \p_36
OVF_CHAIN_HIT \p_37
OVF_CHAIN_HIT \p_38
OVF_CHAIN_HIT \p_39
OVF_CHAIN_HIT \p_40
OVF_CHAIN_HIT \p_41
OVF_CHAIN_HIT \p_42
OVF_CHAIN_HIT \p_43
OVF_CHAIN_HIT \p_44
OVF_CHAIN_HIT \p_45
OVF_CHAIN_HIT \p_46
OVF_CHAIN_HIT \p_47
.endm

.macro OVF_CHUNK48 p,nx
OVF_CHUNK48_H \p
b \nx
OVF_CHUNK48_T \p
.endm

.macro OVF_CHUNK48_LAST p
OVF_CHUNK48_H \p
subs x3,x3,x21
b.hs ovf_chk_c0
b 2f
OVF_CHUNK48_T \p
.endm

.macro OVF_CHUNK48_SINGLE p
OVF_CHUNK48_H \p
subs x3,x3,#1536
b.hs ovf_chk_\p
b 3f
OVF_CHUNK48_T \p
.endm

.macro OVF_IH48 p
OVF_IH \p_0
OVF_IH \p_1
OVF_IH \p_2
OVF_IH \p_3
OVF_IH \p_4
OVF_IH \p_5
OVF_IH \p_6
OVF_IH \p_7
OVF_IH \p_8
OVF_IH \p_9
OVF_IH \p_10
OVF_IH \p_11
OVF_IH \p_12
OVF_IH \p_13
OVF_IH \p_14
OVF_IH \p_15
OVF_IH \p_16
OVF_IH \p_17
OVF_IH \p_18
OVF_IH \p_19
OVF_IH \p_20
OVF_IH \p_21
OVF_IH \p_22
OVF_IH \p_23
OVF_IH \p_24
OVF_IH \p_25
OVF_IH \p_26
OVF_IH \p_27
OVF_IH \p_28
OVF_IH \p_29
OVF_IH \p_30
OVF_IH \p_31
OVF_IH \p_32
OVF_IH \p_33
OVF_IH \p_34
OVF_IH \p_35
OVF_IH \p_36
OVF_IH \p_37
OVF_IH \p_38
OVF_IH \p_39
OVF_IH \p_40
OVF_IH \p_41
OVF_IH \p_42
OVF_IH \p_43
OVF_IH \p_44
OVF_IH \p_45
OVF_IH \p_46
OVF_IH \p_47
.endm

.globl ovf_scan0
ovf_scan0:
mov x9,#0x80000000000000
ldp x14,x15,[x9,#-160]
ldp x13,x25,[x9,#-144]
movn x16,#0x080f
movk x16,#0x0fff,lsl #32
movk x16,#0x7000,lsl #48
mov x17,#37
lsl x17,x17,#44
mov x20,#74
lsl x20,x20,#44
mov x21,#61440
ret

.globl ovf_scan
ovf_scan:
dsb sy
mov x0,#0x7200000000000000
ldr x1,[x0]
movn x2,#31
tbz x1,#63,0f
cmp x1,x2
b.lo 1f
0:
str xzr,[x0]
mov x1,x2
1:
ldr x24,[x9,#-128]
cmp x24,x1
b.hs 9f
str x1,[x9,#-128]
sub x3,x1,x24
add x24,x24,#16
subs x3,x3,x21
b.lo 2f
b ovf_chk_c0
OVF_CHUNK48 c0,ovf_chk_c1
OVF_CHUNK48 c1,ovf_chk_c2
OVF_CHUNK48 c2,ovf_chk_c3
OVF_CHUNK48 c3,ovf_chk_c4
OVF_CHUNK48 c4,ovf_chk_c5
OVF_CHUNK48 c5,ovf_chk_c6
OVF_CHUNK48 c6,ovf_chk_c7
OVF_CHUNK48 c7,ovf_chk_c8
OVF_CHUNK48 c8,ovf_chk_c9
OVF_CHUNK48 c9,ovf_chk_c10
OVF_CHUNK48 c10,ovf_chk_c11
OVF_CHUNK48 c11,ovf_chk_c12
OVF_CHUNK48 c12,ovf_chk_c13
OVF_CHUNK48 c13,ovf_chk_c14
OVF_CHUNK48 c14,ovf_chk_c15
OVF_CHUNK48 c15,ovf_chk_c16
OVF_CHUNK48 c16,ovf_chk_c17
OVF_CHUNK48 c17,ovf_chk_c18
OVF_CHUNK48 c18,ovf_chk_c19
OVF_CHUNK48 c19,ovf_chk_c20
OVF_CHUNK48 c20,ovf_chk_c21
OVF_CHUNK48 c21,ovf_chk_c22
OVF_CHUNK48 c22,ovf_chk_c23
OVF_CHUNK48 c23,ovf_chk_c24
OVF_CHUNK48 c24,ovf_chk_c25
OVF_CHUNK48 c25,ovf_chk_c26
OVF_CHUNK48 c26,ovf_chk_c27
OVF_CHUNK48 c27,ovf_chk_c28
OVF_CHUNK48 c28,ovf_chk_c29
OVF_CHUNK48 c29,ovf_chk_c30
OVF_CHUNK48 c30,ovf_chk_c31
OVF_CHUNK48 c31,ovf_chk_c32
OVF_CHUNK48 c32,ovf_chk_c33
OVF_CHUNK48 c33,ovf_chk_c34
OVF_CHUNK48 c34,ovf_chk_c35
OVF_CHUNK48 c35,ovf_chk_c36
OVF_CHUNK48 c36,ovf_chk_c37
OVF_CHUNK48 c37,ovf_chk_c38
OVF_CHUNK48 c38,ovf_chk_c39
OVF_CHUNK48_LAST c39
2:
add x3,x3,x21
subs x3,x3,#1536
b.lo 3f
b ovf_chk_s0
OVF_CHUNK48_SINGLE s0
3:
add x3,x3,#1536
cbz x3,9f
4:
OVF_REC tail
subs x3,x3,#32
b.ne 4b
9:
str x13,[x9,#-144]
ret
OVF_IHTRAMP tail
OVF_CHAIN_FAST tail
OVF_CHAIN_HIT tail
.pushsection .text.hit
ovf_emit11_shared:
ldr x23,[x11,#-24]
cmp x23,x8
b.ne 7f
and x23,x22,#0xfffff
and x18,x6,#0xfffff
sub x23,x23,x18
add x23,x23,#26
cmp x23,#53
b.hs 7f
ubfx x23,x22,#20,#20
ubfx x18,x6,#20,#20
sub x23,x23,x18
add x23,x23,#26
cmp x23,#53
b.hs 7f
lsr x23,x22,#44
lsr x18,x6,#44
sub x23,x23,x18
add x23,x23,#36
and x23,x23,#0xfffff
cmp x23,#73
b.hs 7f
cmp x14,x15
b.hs 7f
sub x23,x11,#48
sub x18,x24,#48
stp x23,x18,[x14],#16
str x14,[x9,#-160]
7:
br x12
ovf_emit19_shared:
ldr x23,[x19,#-24]
cmp x23,x8
b.ne 6f
and x23,x22,#0xfffff
and x18,x6,#0xfffff
sub x23,x23,x18
add x23,x23,#26
cmp x23,#53
b.hs 6f
ubfx x23,x22,#20,#20
ubfx x18,x6,#20,#20
sub x23,x23,x18
add x23,x23,#26
cmp x23,#53
b.hs 6f
lsr x23,x22,#44
lsr x18,x6,#44
sub x23,x23,x18
add x23,x23,#36
and x23,x23,#0xfffff
cmp x23,#73
b.hs 6f
cmp x14,x15
b.hs 6f
sub x23,x19,#48
sub x18,x24,#48
stp x23,x18,[x14],#16
str x14,[x9,#-160]
6:
br x12
.popsection
.pushsection .text.cold
ovf_ih_shared:
ldr x22,[x8,#2048]
and x23,x22,#0xfffff
and x18,x6,#0xfffff
sub x23,x23,x18
add x23,x23,#26
cmp x23,#53
b.hs 8f
ubfx x23,x22,#20,#20
ubfx x18,x6,#20,#20
sub x23,x23,x18
add x23,x23,#26
cmp x23,#53
b.hs 8f
lsr x23,x22,#44
lsr x18,x6,#44
sub x23,x23,x18
add x23,x23,#36
and x23,x23,#0xfffff
cmp x23,#73
b.hs 8f
cmp x14,x15
b.hs 8f
sub x18,x24,#48
stp x8,x18,[x14],#16
str x14,[x9,#-160]
8:
br x12
.popsection
OVF_IH48 c0
OVF_IH48 c1
OVF_IH48 c2
OVF_IH48 c3
OVF_IH48 c4
OVF_IH48 c5
OVF_IH48 c6
OVF_IH48 c7
OVF_IH48 c8
OVF_IH48 c9
OVF_IH48 c10
OVF_IH48 c11
OVF_IH48 c12
OVF_IH48 c13
OVF_IH48 c14
OVF_IH48 c15
OVF_IH48 c16
OVF_IH48 c17
OVF_IH48 c18
OVF_IH48 c19
OVF_IH48 c20
OVF_IH48 c21
OVF_IH48 c22
OVF_IH48 c23
OVF_IH48 c24
OVF_IH48 c25
OVF_IH48 c26
OVF_IH48 c27
OVF_IH48 c28
OVF_IH48 c29
OVF_IH48 c30
OVF_IH48 c31
OVF_IH48 c32
OVF_IH48 c33
OVF_IH48 c34
OVF_IH48 c35
OVF_IH48 c36
OVF_IH48 c37
OVF_IH48 c38
OVF_IH48 c39
OVF_IH48 s0
OVF_IH tail

// ============================================================================
// Exact Branchless NIST P-256 Table Builders (zero Dirichlet search, strict SP=0 mod 64).
// ============================================================================

// 1. tbld_p256_lin (K6_32 & K6_8): canonical P-256 linear step, 16x unrolled (137/8 = 17.125 insns/row).
// ABI: x0=dst (32-B aligned), x1=n (multiple of 16), x2=&v0[0..3], x3=&step[0..3], x4=row_stride (2048 or 512).
.macro P256_LIN_ROW
stp x8,x9,[x0]
stp x10,x11,[x0,#16]
add x0,x0,x4
adds x8,x8,x12
adcs x9,x9,x13
adcs x10,x10,x14
adcs x11,x11,x15
cset x20,hs
adds x16,x8,#1
sbcs x17,x9,x5
sbcs x18,x10,xzr
sbcs x19,x11,x6
sbcs x20,x20,xzr
csel x8,x16,x8,hs
csel x9,x17,x9,hs
csel x10,x18,x10,hs
csel x11,x19,x11,hs
.endm
.globl tbld_p256_lin
tbld_p256_lin:
stp x19,x20,[sp,#-64]!
ldp x8,x9,[x2]
ldp x10,x11,[x2,#16]
ldp x12,x13,[x3]
ldp x14,x15,[x3,#16]
orr x5,xzr,#0xffffffff
orr x6,xzr,#0xffffffff00000001
lsr x1,x1,#4
cbz x1,2f
1:
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
P256_LIN_ROW
subs x1,x1,#1
b.ne 1b
2:
dsb sy
ldp x19,x20,[sp],#64
ret

// 2. tbld_p256_z_torus (Z_0 & Z_1): 320-bit fixed-point 3-channel torus (64-B row [E2, E1, E0, 0..0], 16x unrolled, 57/8 = 7.125 insns/row).
// ABI: x0=dst (64-B aligned), x1=n (multiple of 16), x2=&init5 ([f0, f1, E0, E1, E2]), x3=&step5 ([sf0, sf1, sE0, sE1, sE2]).
.macro P256_ZTOR_ROW
st64b x8,[x0]
add x0,x0,#64
adds x6,x6,x16
adcs x7,x7,x17
adcs x10,x10,x18
adcs x9,x9,x19
adc x8,x8,x20
.endm
.globl tbld_p256_z_torus
tbld_p256_z_torus:
stp x19,x20,[sp,#-64]!
ldp x6,x7,[x2]
ldp x10,x9,[x2,#16]
ldr x8,[x2,#32]
mov x11,xzr
mov x12,xzr
mov x13,xzr
mov x14,xzr
mov x15,xzr
ldp x16,x17,[x3]
ldp x18,x19,[x3,#16]
ldr x20,[x3,#32]
lsr x1,x1,#4
cbz x1,2f
1:
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
P256_ZTOR_ROW
subs x1,x1,#1
b.ne 1b
2:
dsb sy
ldp x19,x20,[sp],#64
ret

// 3. tbld_p256_z2_u_torus (Z2_0, Z2_1, ZZ2_W2): canonical U + 320-bit torus E (64-B row [U0..U3, E2, E1, E0, 0], 16x unrolled, 169/8 = 21.125 insns/row).
// ABI: x0=dst (64-B aligned), x1=n (multiple of 16), x2=&desc (144 B: U0..3 +0, Us0..3 +32, Einit5 +64, Estep5 +104).
.macro P256_Z2U_ROW
st64b x8,[x0]
add x0,x0,#64
adds x20,x20,x22
adcs x21,x21,x23
adcs x14,x14,x24
adcs x13,x13,x25
adc x12,x12,x26
adds x8,x8,x16
adcs x9,x9,x17
adcs x10,x10,x18
adcs x11,x11,x19
cset x7,hs
adds x3,x8,#1
sbcs x4,x9,x27
sbcs x5,x10,xzr
sbcs x6,x11,x28
sbcs x7,x7,xzr
csel x8,x3,x8,hs
csel x9,x4,x9,hs
csel x10,x5,x10,hs
csel x11,x6,x11,hs
.endm
.globl tbld_p256_z2_u_torus
tbld_p256_z2_u_torus:
stp x19,x20,[sp,#-128]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
ldp x8,x9,[x2]
ldp x10,x11,[x2,#16]
ldp x16,x17,[x2,#32]
ldp x18,x19,[x2,#48]
ldp x20,x21,[x2,#64]
ldp x14,x13,[x2,#80]
ldr x12,[x2,#96]
mov x15,xzr
ldp x22,x23,[x2,#104]
ldp x24,x25,[x2,#120]
ldr x26,[x2,#136]
orr x27,xzr,#0xffffffff
orr x28,xzr,#0xffffffff00000001
lsr x1,x1,#4
cbz x1,2f
1:
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
P256_Z2U_ROW
subs x1,x1,#1
b.ne 1b
2:
dsb sy
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#128
ret

// 4. tbld_p256_sq_quad (SQ_0, SQ_1, SQ_2): exact 2nd-order canonical P-256 finite difference (64-B row [v0..v3, 0, 0, w6, w7], 16x unrolled, 241/8 = 30.125 insns/row).
// ABI: x0=dst (64-B aligned), x1=n (multiple of 16), x2=&desc (112 B: v0..3 +0, d0..3 +32, s2_0..3 +64, w6 +96, w7 +104).
.macro P256_SQQ_ROW
st64b x8,[x0]
add x0,x0,#64
adds x8,x8,x16
adcs x9,x9,x17
adcs x10,x10,x18
adcs x11,x11,x19
cset x7,hs
adds x3,x8,#1
sbcs x4,x9,x27
sbcs x5,x10,xzr
sbcs x6,x11,x28
sbcs x7,x7,xzr
csel x8,x3,x8,hs
csel x9,x4,x9,hs
csel x10,x5,x10,hs
csel x11,x6,x11,hs
adds x16,x16,x20
adcs x17,x17,x21
adcs x18,x18,x22
adcs x19,x19,x23
cset x7,hs
adds x3,x16,#1
sbcs x4,x17,x27
sbcs x5,x18,xzr
sbcs x6,x19,x28
sbcs x7,x7,xzr
csel x16,x3,x16,hs
csel x17,x4,x17,hs
csel x18,x5,x18,hs
csel x19,x6,x19,hs
.endm
.globl tbld_p256_sq_quad
tbld_p256_sq_quad:
stp x19,x20,[sp,#-128]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
ldp x8,x9,[x2]
ldp x10,x11,[x2,#16]
mov x12,xzr
mov x13,xzr
ldp x14,x15,[x2,#96]
ldp x16,x17,[x2,#32]
ldp x18,x19,[x2,#48]
ldp x20,x21,[x2,#64]
ldp x22,x23,[x2,#80]
orr x27,xzr,#0xffffffff
orr x28,xzr,#0xffffffff00000001
lsr x1,x1,#4
cbz x1,2f
1:
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
P256_SQQ_ROW
subs x1,x1,#1
b.ne 1b
2:
dsb sy
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#128
ret

// 5. tbld_sq_m0 (SQ_M0 & SQ_M1): 16x-unrolled 16-B linear builder (25/8 = 3.125 insns/row, 0 stack).
// ABI: x0=dst (16-B aligned), x1=n (multiple of 16), x2=init_lo, x3=init_hi, x4=step_lo (<2^64).
.macro SQM0_ROW
stp x2,x3,[x0],#16
adds x2,x2,x4
adc x3,x3,xzr
.endm
.globl tbld_sq_m0
tbld_sq_m0:
lsr x1,x1,#4
cbz x1,2f
1:
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
SQM0_ROW
subs x1,x1,#1
b.ne 1b
2:
dsb sy
ret

// 6. tbld_p256_sq_m2 (SQ_M2): canonical P-256 64-B row [SQ_T0+192, v0..v3, SQ_T1, SQ_T2, 0] (16x unrolled, 129/8 = 16.125 insns/row).
// ABI: x0=dst (64-B aligned), x1=n (multiple of 16), x2=&v0[0..3], x3=&step[0..3].
.macro P256_SQM2_ROW
st64b x8,[x0]
add x0,x0,#64
adds x9,x9,x16
adcs x10,x10,x17
adcs x11,x11,x18
adcs x12,x12,x19
cset x7,hs
adds x2,x9,#1
sbcs x3,x10,x20
sbcs x4,x11,xzr
sbcs x5,x12,x21
sbcs x7,x7,xzr
csel x9,x2,x9,hs
csel x10,x3,x10,hs
csel x11,x4,x11,hs
csel x12,x5,x12,hs
.endm
.globl tbld_p256_sq_m2
tbld_p256_sq_m2:
stp x19,x20,[sp,#-64]!
str x21,[sp,#16]
mov x8,#0x7400000000000000
add x8,x8,#192
ldp x9,x10,[x2]
ldp x11,x12,[x2,#16]
mov x13,#0x7600000000000000
mov x14,#0x7800000000000000
mov x15,xzr
ldp x16,x17,[x3]
ldp x18,x19,[x3,#16]
orr x20,xzr,#0xffffffff
orr x21,xzr,#0xffffffff00000001
lsr x1,x1,#4
cbz x1,2f
1:
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
P256_SQM2_ROW
subs x1,x1,#1
b.ne 1b
2:
dsb sy
ldr x21,[sp,#16]
ldp x19,x20,[sp],#64
ret
