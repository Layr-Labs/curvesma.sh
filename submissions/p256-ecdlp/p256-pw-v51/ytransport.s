// Sub-banked K_S=54 (N_SUB=1,024) P-256 Y-leaf transport (MX=96, K=6, 16 hexads, CH=2^20, Q_ACC_REC=1,024 B).
// Strict SP = 0 mod 64 invariant across all frames (bwd borrows SP as 4,096-B aligned YVIEW pointer).
// Node-local state YS = 34 TiB + 0x7100000:
//   YS[0..15]    = saved caller (sp, x30)
//   YS[48]       = w2 base (m, c'low9, k-1)
//   YS[56]       = coin failure flag
//   YS[64..88]   = fwd / fe_inv_bar / bwd function pointers
//   YS[96..127]  = NIST P-256 subgroup order r
//   YS[128..159] = running R_SQ-scaled acc_bar
//   YS[160..191] = running R_SQ-scaled inv_acc_bar
//   YS[192..207] = 128-bit lifetime fixup meter (lo, hi)
//   YS[208..223] = 128-bit threshold DELTA_F - 2*FIX_BATCH (lo, hi)
//   YS[224..296] = sub-slice chunk state (owner_sub_base, bank_slot, k, cur_sub, cur_off, rem_cap, start_sub, end_sub, chunk_tot, stop_flag)
// G_SUB_CONST = 34 TiB + 0x8000000 (1,024 x 2,048-B: +0..+511 16 sextic Q_g_bar consts, +512..+2047 48 quartic R_q_bar consts).
// G_SUB_META  = 34 TiB + 0x8200000 (1,024 x 16-B (take, off)).
.text
.p2align 2
.globl yconsume
yconsume:
sub sp,sp,#64
stp x2,x3,[sp]
str x30,[sp,#16]
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
stp x0,x1,[x16,#224]
str x3,[x16,#240]
stp xzr,xzr,[x16,#248]
mov x4,#0x1ffffff
str x4,[x16,#264]
1:
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
ldp x8,x9,[x16,#248]
ldr x10,[x16,#264]
cmp x8,#1024
b.hs 2f
cbz x10,2f
bl ychunk
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
ldr x11,[x16,#56]
cbnz x11,2f
ldp x8,x9,[x16,#192]
ldp x10,x11,[x16,#208]
subs xzr,x10,x8
sbcs xzr,x11,x9
b.hs 1b
2:
ldp x2,x3,[sp]
stlr x3,[x2]
dmb ish
ldr x30,[sp,#16]
add sp,sp,#64
ret

.globl ycoin
ycoin:
mov x17,#8
1:
mrs x24,rndr
mrs x25,rndr
mrs x26,rndr
mrs x27,rndr
orr x8,x24,x25
orr x9,x26,x27
orr x8,x8,x9
cbz x8,2f
ldp x4,x5,[x16,#96]
ldp x6,x7,[x16,#112]
subs xzr,x24,x4
sbcs xzr,x25,x5
sbcs xzr,x26,x6
sbcs xzr,x27,x7
b.lo 3f
2:
subs x17,x17,#1
b.ne 1b
mov x0,#1
ret
3:
mov x0,#0
ret

.globl ychunk
ychunk:
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
mov x9,sp
stp x9,x30,[x16]
ldp x8,x9,[x16,#192]
ldp x10,x11,[x16,#208]
subs xzr,x10,x8
sbcs xzr,x11,x9
b.lo yc_ret
bl ycoin
cbnz x0,yc_coin_fail
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
stp x24,x25,[x16,#128]
stp x26,x27,[x16,#144]
ldr x8,[x16,#248]
str x8,[x16,#272]
str x8,[x16,#280]
str xzr,[x16,#288]
yc_fwd_loop:
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
ldr x19,[x16,#248]
cmp x19,#1024
b.hs yc_fwd_done
ldr x20,[x16,#264]
cbz x20,yc_fwd_done
ldp x10,x11,[x16,#224]
orr x10,x10,x19,lsl #9
mov x12,#0x0c00000000000000
add x12,x12,#0xa40
dsb sy
stp x10,x11,[x12]
ldp x8,x9,[x12,#0x40]
ldr x13,[x16,#240]
orr x13,x13,#0x8000000000000000
cmp x9,x13
b.ne yc_fatal
and x1,x8,#0x1ffffff
mov x14,#0x2000000
tst x8,#0x8000000000000000
csel x1,x14,x1,ne
ldr x21,[x16,#256]
cmp x1,x21
b.lo yc_sub_empty
subs x1,x1,x21
b.eq yc_sub_empty
cmp x1,x20
csel x1,x1,x20,lo
ldr x22,[x16,#288]
mov x14,#1048576
cbz x22,yc_sub_take
add x15,x22,x1
cmp x14,x15
b.lo yc_fwd_done
yc_sub_take:
cmp x1,x14
csel x0,x1,x14,lo
mov x15,#0x8200000
movk x15,#0x2200,lsl #32
add x15,x15,x19,lsl #4
stp x0,x21,[x15]
add x22,x22,x0
str x22,[x16,#288]
sub x20,x20,x0
str x20,[x16,#264]
cmp x0,x1
b.lo yc_sub_partial
add x8,x19,#1
str x8,[x16,#248]
str xzr,[x16,#256]
str x8,[x16,#280]
b yc_call_fwd
yc_sub_partial:
add x8,x21,x0
str x8,[x16,#256]
add x8,x19,#1
str x8,[x16,#280]
b yc_call_fwd_stop
yc_sub_empty:
mov x15,#0x8200000
movk x15,#0x2200,lsl #32
add x15,x15,x19,lsl #4
stp xzr,xzr,[x15]
add x8,x19,#1
str x8,[x16,#248]
str xzr,[x16,#256]
str x8,[x16,#280]
b yc_fwd_loop
yc_call_fwd:
mov x23,#0
b yc_do_fwd
yc_call_fwd_stop:
mov x23,#1
yc_do_fwd:
str x23,[x16,#296]
// Call fwd(x0=take, x1=YVIEW+(off<<12), x3=Q_ACC_anchor - 1024*take, x28=G_SUB_CONST+2048*sub, x24..x27=acc_bar)
mov x1,#0x260000000000
add x1,x1,x21,lsl #12
mov x3,#0x2a0000000000
mov x5,#1
orr x5,x5,x19,lsl #1
add x3,x3,x5,lsl #31
sub x3,x3,x0,lsl #10
mov x28,#0x8000000
movk x28,#0x2200,lsl #32
add x28,x28,x19,lsl #11
ldp x24,x25,[x16,#128]
ldp x26,x27,[x16,#144]
ldr x16,[x16,#64]
blr x16
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
stp x24,x25,[x16,#128]
stp x26,x27,[x16,#144]
ldp x8,x9,[x16,#192]
adds x8,x8,x0
adc x9,x9,xzr
stp x8,x9,[x16,#192]
ldr x23,[x16,#296]
cbz x23,yc_fwd_loop
yc_fwd_done:
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
ldr x22,[x16,#288]
cbz x22,yc_ret
add x0,x16,#160
add x1,x16,#128
ldr x16,[x16,#72]
blr x16
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
ldr x19,[x16,#280]
yc_bwd_loop:
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
ldr x20,[x16,#272]
cmp x20,x19
b.hs yc_ret
sub x19,x19,#1
str x19,[x16,#280]
mov x15,#0x8200000
movk x15,#0x2200,lsl #32
add x15,x15,x19,lsl #4
ldp x0,x21,[x15]
cbz x0,yc_bwd_loop
ldp x10,x11,[x16,#224]
orr x10,x10,x19,lsl #9
mov x12,#0x0c00000000000000
add x12,x12,#0xa40
dsb sy
stp x10,x11,[x12]
// Reload 48 quartic R_q_bar constants (1,536 B = 24 x 64-B) from G_SUB_CONST+2048*sub+512 into G34_SCRATCH_K6+2560 (6x unrolled):
mov x2,#0x8000000
movk x2,#0x2200,lsl #32
add x2,x2,x19,lsl #11
add x2,x2,#512
mov x3,#0x7010000
movk x3,#0x2200,lsl #32
add x3,x3,#2560
mov x4,#4
yc_rel_r:
ld64b x6,[x2]
st64b x6,[x3]
add x2,x2,#64
add x3,x3,#64
ld64b x6,[x2]
st64b x6,[x3]
add x2,x2,#64
add x3,x3,#64
ld64b x6,[x2]
st64b x6,[x3]
add x2,x2,#64
add x3,x3,#64
ld64b x6,[x2]
st64b x6,[x3]
add x2,x2,#64
add x3,x3,#64
ld64b x6,[x2]
st64b x6,[x3]
add x2,x2,#64
add x3,x3,#64
ld64b x6,[x2]
st64b x6,[x3]
add x2,x2,#64
add x3,x3,#64
subs x4,x4,#1
b.ne yc_rel_r
// Setup bwd: x0=take, sp=YVIEW+((off+take-1)<<12) (4096-B aligned -> SP=0 mod 64!), x6=Q_ACC_anchor,
// x24..x27=inv_acc_bar, x3=w2_base.
add x4,x21,x0
sub x4,x4,#1
mov x1,#0x260000000000
add x4,x1,x4,lsl #12
mov sp,x4
mov x6,#0x2a0000000000
mov x5,#1
orr x5,x5,x19,lsl #1
add x6,x6,x5,lsl #31
ldp x24,x25,[x16,#160]
ldp x26,x27,[x16,#176]
ldr x3,[x16,#48]
ldr x16,[x16,#80]
blr x16
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
stp x24,x25,[x16,#160]
stp x26,x27,[x16,#176]
ldp x8,x9,[x16,#192]
adds x8,x8,x0
adc x9,x9,xzr
stp x8,x9,[x16,#192]
ldr x19,[x16,#280]
b yc_bwd_loop
yc_ret:
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
ldp x4,x30,[x16]
mov sp,x4
ret
yc_coin_fail:
mov x16,#0x7100000
movk x16,#0x2200,lsl #32
str x0,[x16,#56]
ldp x4,x30,[x16]
mov sp,x4
ret
yc_fatal:
udf #1
