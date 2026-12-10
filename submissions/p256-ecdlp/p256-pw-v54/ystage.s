// Sub-banked K_S=54 (N_BANK=2^68) full-horizon direct lock-free G->B archive + direct B->YVIEW consumption:
// 32 banks x 2^26 chains per 63-bit owner_sub. Each chain slot reserves 2^37 B (128 GiB = 2^25 x 4,096-B frames).
// B_DATA[0, 2^63), B_META[2^63, 2^63+2^31), B_CTRL 2^63+2^33, B_CODE_GENERIC 2^63+2^34; disjoint.
// Phase 1 (Produce): G latches 68-bit (owner_sub=(y_tag<<9)|(c&0x1ff), bank_slot=(bank<<26)|slot) into B_LATCH (0x0c00_0000_0000_0a40),
//   atomically allocates a unique 4,096-B frame via LDADD #1 on B_META_AP (0x0c00_0000_0000_0a80)
//   (initialized by ybank_begin to 2^63 - 2^25; unconditional wrap-free proof 2^44 * L_CHAIN < 2^63,
//   bit-63 saturation clamps branchlessly to local 4,096-B G_YDROP sink), and p256_words_emit writes all live
//   lines directly into YVIEW + (idx << 12) (38 TiB remote aperture into B_DATA[slot]).
// Phase 2 (Consume): B is sealed read-only; yowner_round/yaccept_scalar forward (owner_sub_base, bank_slot, k)
//   to yconsume/ychunk, which sweeps all 1,024 sub-banks via B_LATCH and reads YVIEW (38 TiB) directly with zero per-Y copies.
// Remaining control/command blocks (member_offer, command_source, archive_control) keep 4-page 16-KiB
// per-flag 2-KiB ARMv8 ERG-isolated Normal-LDAXR / Device-doorbell semantics:
//   Page 0 ([+0..+4095], Normal Outer-Shareable): ERG 0 ACK +16, ERG 1 READY +2048;
//   Page 1 ([+4096..+8191], Normal Outer-Shareable): ERG 2 CMD_READY +4120, ERG 3 DRIVER_FLAG +6144;
//   Page 2 ([+8192..+12287], Normal): 2,048-B outbound payload staging buffer;
//   Page 3 ([+12288..+16383], Device-nGnRnE): +12288 SEND_TRIGGER, +12296 ACK_OUT, +12304 CMD_ACK_OUT.
.text
// Direct lock-free G -> B frame allocator (25 insns; +1 bl = 26 insns/Y).
// Input: x14 = y_tag (top 54 bits of x_Y), x29 = CB base ([x29,#2240..2287]: YVIEW=38TiB, k, c', u, group_first, G_YDROP).
// Output: x8 = YVIEW + (idx << 12) (or G_YDROP if bit-63 saturated); stamps w3 at [x8,#160] and increments u.
// Preserves: x4, x10..x13, x19..x30, sp.
.globl yalloc_b
yalloc_b:
add x18,x29,#2240
ldp x8,x15,[x18]
ldp x16,x17,[x18,#16]
ldp x9,x3,[x18,#32]
and x0,x16,#0x1ff
orr x0,x0,x14,lsl #9
sub x1,x15,x9
and x1,x1,#0xffffffff
mov x2,#0x0c00000000000000
add x2,x2,#0xa40
dsb sy
stp x0,x1,[x2]
add x2,x2,#0x40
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
ret
yfatal:
udf #1

// Metadata setup on each used bank: x0=first absolute round, x1=active slots.
// Initializes each B_META[slot].cur = 2^63 - 2^25 (0x7fff_ffff_fe00_0000) and tag = valid|k.
// Payload is never zeroed (4 insns/slot + 11 fixed).
.globl ybank_begin
ybank_begin:
mov x16,#0x200000000
movk x16,#0x8000,lsl #48
mov x18,#0x8000000000000000
mov x9,#0x2000000
sub x9,x18,x9
orr x0,x0,#0x8000000000000000
cbz x1,ybank_initialized
ybank_initloop:
stp x9,x0,[x18],#16
add x0,x0,#1
subs x1,x1,#1
b.ne ybank_initloop
ybank_initialized:
dsb sy
str xzr,[x16,#104]
dsb sy
ret
.globl ybank_seal
ybank_seal:
mov x16,#0x200000000
movk x16,#0x8000,lsl #48
dsb sy
mov x8,#1
str x8,[x16,#104]
dsb sy
ret

// Sealed read-only B_DATA[slot] is exposed directly at YVIEW=38TiB in owner and each member via B_LATCH.
// A group-local fixed 32:1 offer path uses only member5; no global bank route.
// count,epoch are in local descriptor CTRL+128; first member/count at +144; (bank_route,slot) at +184.
.text
.globl yoffer_scalar
yoffer_scalar:
sub sp,sp,#64
stp x19,x30,[sp,#48]
stp x20,x21,[sp,#32]
stp x22,x23,[sp,#16]
stp x24,x25,[sp]
mov x19,#0x7300000
movk x19,#0x2200,lsl #32
ldp x20,x21,[x19,#128]
ldp x22,x23,[x19,#144]
ldp x24,x25,[x19,#184]
add x14,x19,#16
yo_loop:
str x22,[x19]
ldr x8,[x19]
cmp x8,x22
b.ne yo_fatal
dsb sy
add x9,x19,#8192
stp x20,x21,[x9]
stp x24,x25,[x9,#16]
str xzr,[x19,#16]
dsb sy
mov x8,#1
str x8,[x19,#12288]
dsb sy
yo_wait:
ldaxr x8,[x14]
cbnz x8,yo_returned
wfe
b yo_wait
yo_returned:
cmp x8,#1
b.ne yo_fatal
dsb sy
add x22,x22,#1
subs x23,x23,#1
b.ne yo_loop
ldp x24,x25,[sp]
ldp x22,x23,[sp,#16]
ldp x20,x21,[sp,#32]
ldp x19,x30,[sp,#48]
add sp,sp,#64
ret
yo_fatal:
udf #2

.globl yaccept_scalar
yaccept_scalar:
stp x19,x30,[sp,#-64]!
mov x19,#0x7300000
movk x19,#0x2200,lsl #32
add x14,x19,#2048
ya_wait:
ldaxr x8,[x14]
cbnz x8,ya_ready
wfe
b ya_wait
ya_ready:
str xzr,[x14]
dsb sy
add x9,x19,#8192
ldp x1,x3,[x9]
ldp x0,x1,[x9,#16]
// Published epoch is the absolute k, not local round. Boot fields are m,c'low9.
ldr x8,[x19,#160]
ldr x9,[x19,#168]
sub x10,x3,#1
and x10,x10,#0x3fffffffffff
lsl x10,x10,#17
orr x10,x10,x8,lsl #3
orr x10,x10,x9,lsl #8
mov x11,#0x7100000
movk x11,#0x2200,lsl #32
str x10,[x11,#48]
mov x2,#0x7120000
movk x2,#0x2200,lsl #32
bl yconsume
// yconsume may clobber every GPR; restore control base from stack.
ldr x19,[sp]
// Saved x19 is caller's value, not control. Materialize explicitly.
mov x19,#0x7300000
movk x19,#0x2200,lsl #32
dsb sy
mov x8,#1
str x8,[x19,#12296]
dsb sy
ldp x19,x30,[sp],#64
ret

// Scalar control commands. G source CMDCTRL=34TiB+0x7600000. Descriptor
//128B is ordinary memory. Route is the root84-bit(role,endpoint) split64/20.
// Header: opcode,arg0,arg1,arg2,return_lo,return_hi,0,0; payload64B.
// Opcode1 begin,2 seal,3 release,4 replay,5 CN coins,6 main token.
.globl ycmd_send
ycmd_send:
stp x19,x30,[sp,#-64]!
mov x19,#0x7600000
movk x19,#0x2200,lsl #32
stp x1,x2,[x19]
ldp x8,x9,[x19]
cmp x8,x1
b.ne yfatal
cmp x9,x2
b.ne yfatal
dsb sy
mov x10,x0
add x11,x19,#8192
ld64b x0,[x10]
st64b x0,[x11]
add x10,x10,#64
add x11,x11,#64
ld64b x0,[x10]
st64b x0,[x11]
str xzr,[x19,#16]
dsb sy
mov x8,#1
str x8,[x19,#12288]
dsb sy
add x14,x19,#16
yc_wait:
ldaxr x8,[x14]
cbnz x8,yc_sent
wfe
b yc_wait
yc_sent:
cmp x8,#1
b.ne yfatal
dsb sy
ldp x19,x30,[sp],#64
ret

// Command entries are separate from payload entries; clears precede replay.
.globl ycmd_bank
ycmd_bank:
mov x16,#0x200000000
add x16,x16,#4096
movk x16,#0x8000,lsl #48
mov x17,#0x10000
movk x17,#1,lsl #32
movk x17,#0x8000,lsl #48
mov x15,#3
b yc_receive
.globl ycmd_gen
ycmd_gen:
mov x16,#0x7600000
add x16,x16,#4096
movk x16,#0x2200,lsl #32
mov x17,#0x7610000
movk x17,#0x2200,lsl #32
mov x15,#0
yc_receive:
sub sp,sp,#128
stp x19,x30,[sp,#64]
stp x16,x17,[sp]
str x15,[sp,#48]
add x14,x16,#24
yc_recvwait:
ldaxr x8,[x14]
cbnz x8,yc_ready
wfe
b yc_recvwait
yc_ready:
str xzr,[x16,#24]
dsb sy
ldp x19,x0,[x17]
ldp x1,x2,[x17,#16]
ldp x8,x9,[x17,#32]
stp x8,x9,[sp,#16]
stp x0,x2,[sp,#32]
cmp x19,#5
b.hs yc_generator
cmp x15,#3
b.ne yfatal
sub x18,x16,#4096
cmp x19,#1
b.eq yc_begin
ldr x8,[x18,#104]
ldr x9,[x18,#112]
cmp x9,x0
b.ne yfatal
cmp x19,#2
b.eq yc_seal
cmp x19,#3
b.ne yfatal
cmp x8,#1
b.ne yfatal
mov x8,#2
str x8,[x18,#104]
b yc_ack
yc_begin:
mov x8,#0x8000000
cmp x8,x1
b.lo yfatal
ldr x8,[x18,#104]
cmp x8,#2
b.ne yfatal
str x2,[x18,#112]
bl ybank_begin
b yc_ack
yc_seal:
cbnz x8,yfatal
bl ybank_seal
b yc_ack
yc_generator:
cbnz x15,yfatal
cmp x19,#6
b.eq yc_token
cmp x19,#5
b.ne yfatal
// localc' boot field at command-receiverCTRL+104.
ldr x8,[x16,#104]
cmp x8,x1
b.ne yfatal
cbz x0,yfatal
sub x0,x0,#1
lsr x8,x0,#46
cbnz x8,yfatal
mov x10,#0x540000000000
add x10,x10,x0,lsl #6
add x11,x17,#64
ld64b x0,[x11]
st64b x0,[x10]
b yc_ack
yc_token:
// arg0=token kind, arg1=epoch; STLR clears main PE's LDAXR monitor on ERG-3 DRIVER_FLAG (CMDCTRL+2048 = BASE+6144).
cbz x0,yfatal
cmp x0,#6
b.hs yfatal
stp x1,x2,[x16,#88]
ldp x8,x9,[sp,#16]
stp x8,x9,[x16,#112]
dsb sy
add x14,x16,#2048
stlr x0,[x14]
yc_ack:
dsb sy
ldr x16,[sp]
ldp x8,x9,[sp,#16]
stp x8,x9,[x16,#32]
ldp x10,x11,[x16,#32]
cmp x8,x10
b.ne yfatal
cmp x9,x11
b.ne yfatal
dsb sy
mov x8,#1
str x8,[x16,#8208]
dsb sy
ldp x19,x30,[sp,#64]
add sp,sp,#128
ret

// Perpetual dispatchers: 2 added instructions/service, including CALL+loop.
.globl ybank_command_dispatch
ybank_command_dispatch:
bl ycmd_bank
b ybank_command_dispatch
.globl ygen_command_dispatch
ygen_command_dispatch:
bl ycmd_gen
b ygen_command_dispatch
.globl ymember_offer_dispatch
ymember_offer_dispatch:
bl yaccept_scalar
b ymember_offer_dispatch

// One owner round: x0=absolute k, x1=group_first_k, x2=owner sigma.
// Computes 63-bit sub-cluster base ((sigma>>9)<<19)|(sigma&0x1ff) and 32-bit (bank<<26)|slot,
// consumes all N_SUB=1,024 sealed read-only sub-banks via yconsume, and offers once to M_G-1 members.
.globl yowner_round
yowner_round:
sub sp,sp,#64
stp x19,x30,[sp]
stp x0,x1,[sp,#16]
str x2,[sp,#32]
and x8,x2,#0x1ff
lsr x9,x2,#9
orr x10,x8,x9,lsl #19
sub x11,x0,x1
and x11,x11,#0xffffffff
mov x19,#0x7300000
movk x19,#0x2200,lsl #32
mov x12,#1024
stp x12,x0,[x19,#128]
stp x10,x11,[x19,#184]
// Set absolute record w2 base and consume all 1,024 sub-slices directly from YVIEW (38 TiB).
sub x12,x0,#1
and x12,x12,#0x3fffffffffff
lsl x12,x12,#17
orr x12,x12,x8,lsl #8
mov x13,#0x7100000
movk x13,#0x2200,lsl #32
str x12,[x13,#48]
mov x3,x0
mov x0,x10
mov x1,x11
mov x2,#0x7120000
movk x2,#0x2200,lsl #32
bl yconsume
// yconsume may clobber all GPRs; count/k/route/slot persist at member_offer+128/+184.
mov x19,#0x7300000
movk x19,#0x2200,lsl #32
mov x8,#1
mov x9,#31
stp x8,x9,[x19,#144]
str xzr,[x19,#176]
bl yoffer_scalar
mov x19,#0x7300000
movk x19,#0x2200,lsl #32
dsb sy
mov x8,#1
str x8,[x19,#176]
dsb sy
ldp x19,x30,[sp]
add sp,sp,#64
ret

// CHAIN_SET consumes exactly the64B CN pair at84TiB+64(k-1).
// x0=CB pointer,x1=absolute k,x2=c',x3=groupfirst,x4=returnlo,x5=returnhi,
// x6=YR framebase. No coin draw is repeated in this metadata initializer.
.globl ychain_metadata
ychain_metadata:
str x6,[x0,#2240]
str x1,[x0,#2248]
str x2,[x0,#2256]
str xzr,[x0,#2264]
str x3,[x0,#2272]
str x4,[x0,#2280]
str x5,[x0,#2288]
sub x8,x1,#1
mov x9,#0x540000000000
add x9,x9,x8,lsl #6
str x9,[x0,#2296]
ret

// First assigned k in inclusive[first,last] for physical member m; no division
// oracle. x0=first,x1=last,x2=m. Return x0=first_k,x1=number of chains.
.globl yassigned
yassigned:
sub x8,x0,#1
sub x8,x2,x8
and x8,x8,#31
add x0,x0,x8
cmp x1,x0
b.lo yassigned_empty
sub x1,x1,x0
lsr x1,x1,#5
add x1,x1,#1
ret
yassigned_empty:
mov x1,#0
ret

// Increment a production endpoint66-bit counter; a true64bit carry is counted.
.globl ynext_endpoint
ynext_endpoint:
adds x0,x0,#1
adc x1,x1,xzr
ret

// Publish one 64-B (c,s) pair to all 32 members of c' (M_G=32); self delivery
// also runs the scalar command processor and is charged. x0=k,x1=c',x2=pair.
.globl ycoins_publish
ycoins_publish:
sub sp,sp,#64
stp x19,x30,[sp,#32]
stp x20,x21,[sp,#16]
stp x22,x23,[sp]
mov x20,x0
mov x21,x1
mov x22,x2
mov x19,#0x7620000
movk x19,#0x2200,lsl #32
mov x8,#5
stp x8,x20,[x19]
stp x21,xzr,[x19,#16]
mov x8,#0x7600000
movk x8,#0x2200,lsl #32
ldp x9,x10,[x8,#64]
stp x9,x10,[x19,#32]
stp xzr,xzr,[x19,#48]
ld64b x0,[x22]
add x8,x19,#64
st64b x0,[x8]
mov x23,#0
ycoins_next:
lsl x1,x21,#5
orr x1,x1,x23
lsr x2,x21,#59
mov x0,x19
bl ycmd_send
add x23,x23,#1
cmp x23,#32
b.ne ycoins_next
ldp x22,x23,[sp]
ldp x20,x21,[sp,#16]
ldp x19,x30,[sp,#32]
add sp,sp,#64
ret

// Eight bounded attempts, full 256-bit P-256 subgroup range (P_COIN_FAIL < 2^-255.99);
// x1=0 permits zero for c, x1=1 excludes zero for s. Input x0 points to four scalar words; result 0/1.
.globl ycoin_one
ycoin_one:
mov x15,#0x7100000
movk x15,#0x2200,lsl #32
ldp x10,x11,[x15,#96]
ldp x12,x13,[x15,#112]
mov x8,#8
ycoin_try:
mrs x4,rndr
mrs x5,rndr
mrs x6,rndr
mrs x7,rndr
cbz x1,ycoin_range
orr x9,x4,x5
orr x14,x6,x7
orr x9,x9,x14
cbz x9,ycoin_retry
ycoin_range:
subs xzr,x4,x10
sbcs xzr,x5,x11
sbcs xzr,x6,x12
sbcs xzr,x7,x13
b.lo ycoin_accept
ycoin_retry:
subs x8,x8,#1
b.ne ycoin_try
mov x0,#1
ret
ycoin_accept:
stp x4,x5,[x0]
stp x6,x7,[x0,#16]
mov x0,#0
ret
.globl ydraw_pair
ydraw_pair:
stp x19,x30,[sp,#-64]!
mov x19,x0
mov x1,#0
bl ycoin_one
cbnz x0,ydraw_done
add x0,x19,#32
mov x1,#1
bl ycoin_one
ydraw_done:
ldp x19,x30,[sp],#64
ret

// Production driver state atG34+0x7640000:
// c',m,first,last,returnlo,returnhi,next_k,remaining,n,b,Y_iter,
// CHAIN_SET pointer,yround pointer,YSP; callerSP/LR at128/136.
// CHAIN_SET(x0=CB,x1=CN64) is the self-contained 2*GEN_MUL + 17*CHAIN_ADD
// primitive specified and priced in callbacks.md Section 6. yround is in p256_fe.s.
.globl yproduce_group
yproduce_group:
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
mov x8,sp
stp x8,x30,[x19,#128]
ldp x0,x1,[x19,#16]
ldr x2,[x19,#8]
bl yassigned
stp x0,x1,[x19,#48]
cbz x1,yg_success
yg_batch:
mov x8,#256
ldr x9,[x19,#56]
cmp x9,x8
csel x8,x9,x8,lo
str x8,[x19,#64]
str xzr,[x19,#72]
yg_prepare:
mov x0,#0x7630000
movk x0,#0x2200,lsl #32
bl ydraw_pair
cbnz x0,yg_failure
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
ldr x8,[x19,#72]
ldr x0,[x19,#48]
add x0,x0,x8,lsl #5
ldr x1,[x19]
mov x2,#0x7630000
movk x2,#0x2200,lsl #32
bl ycoins_publish
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
ldr x8,[x19,#72]
add x9,x8,x8,lsl #3
mov x0,#0x2000000
movk x0,#0x2200,lsl #32
add x0,x0,x9,lsl #8
ldr x9,[x19,#48]
add x9,x9,x8,lsl #5
sub x9,x9,#1
mov x1,#0x540000000000
add x1,x1,x9,lsl #6
ldr x16,[x19,#88]
blr x16
// All primitive registers may be clobbered; recompute from persistent state.
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
ldr x8,[x19,#72]
add x9,x8,x8,lsl #3
mov x0,#0x2000000
movk x0,#0x2200,lsl #32
add x0,x0,x9,lsl #8
ldr x1,[x19,#48]
add x1,x1,x8,lsl #5
ldr x2,[x19]
ldr x3,[x19,#16]
mov x4,#0x7210000
movk x4,#0x2200,lsl #32
mov x5,xzr
mov x6,#0x260000000000
bl ychain_metadata
ldr x8,[x19,#72]
add x8,x8,#1
str x8,[x19,#72]
ldr x9,[x19,#64]
cmp x8,x9
b.lo yg_prepare
ldr x10,[x19,#104]
mov x8,#0x2000000
movk x8,#0x2200,lsl #32
str x8,[x10,#424]
sub x11,x8,#128
add x12,x10,#512
ldp x13,x14,[x12]
ldp x15,x16,[x12,#16]
stp x13,x14,[x11]
stp x15,x16,[x11,#16]
add x9,x9,x9,lsl #3
add x8,x8,x9,lsl #8
str x8,[x10,#416]
mov x8,#1
str x8,[x10,#1016]
mov x8,#15887
str x8,[x19,#80]
yg_round:
ldr x10,[x19,#104]
mov sp,x10
ldr x16,[x19,#96]
blr x16
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
ldr x8,[x19,#128]
mov sp,x8
ldr x8,[x19,#80]
subs x8,x8,#1
str x8,[x19,#80]
b.ne yg_round
ldr x8,[x19,#64]
ldp x0,x1,[x19,#48]
add x0,x0,x8,lsl #5
sub x1,x1,x8
stp x0,x1,[x19,#48]
cbnz x1,yg_batch
yg_success:
dsb sy
mov x0,#0
b yg_return
yg_failure:
mov x0,#1
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
yg_return:
ldp x8,x30,[x19,#128]
mov sp,x8
ret

// Blocking work-token call, separate command ACK and DONE token.
// x0/1=destination84bits low/high,x2=kind1generate2owner4fin,
// x3=first absolute k,x4=last. DONE kind3 echoes first andstatus0/1.
.globl ytoken_call
ytoken_call:
sub sp,sp,#64
stp x19,x30,[sp]
stp x0,x1,[sp,#16]
str x3,[sp,#32]
mov x19,#0x7620000
movk x19,#0x2200,lsl #32
mov x8,#6
stp x8,x2,[x19]
stp x3,x4,[x19,#16]
mov x8,#0x7600000
movk x8,#0x2200,lsl #32
ldp x9,x10,[x8,#64]
stp x9,x10,[x19,#32]
stp xzr,xzr,[x19,#48]
ldp x1,x2,[sp,#16]
mov x0,x19
bl ycmd_send
mov x19,#0x7600000
movk x19,#0x2200,lsl #32
add x19,x19,#4096
add x14,x19,#2048
yt_donewait:
ldaxr x8,[x14]
cbnz x8,yt_done
wfe
b yt_donewait
yt_done:
cmp x8,#3
b.ne yfatal
ldr x8,[x19,#88]
ldr x9,[sp,#32]
cmp x8,x9
b.ne yfatal
ldr x0,[x19,#96]
str xzr,[x14]
dsb sy
ldp x19,x30,[sp]
add sp,sp,#64
ret

// One already dispatched main-token service. Main returns only after its
// work and its explicit DONE command ACK. CMD delivery processor is distinct.
.globl yworker_once
yworker_once:
sub sp,sp,#64
stp x19,x30,[sp]
mov x19,#0x7600000
movk x19,#0x2200,lsl #32
add x19,x19,#4096
add x14,x19,#2048
yw_wait:
ldaxr x8,[x14]
cbnz x8,yw_ready
wfe
b yw_wait
yw_ready:
ldp x9,x10,[x19,#88]
ldp x11,x12,[x19,#112]
stp x11,x12,[sp,#16]
stp x9,x10,[sp,#32]
str xzr,[x14]
dsb sy
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
stp x9,x10,[x19,#16]
cmp x8,#1
b.eq yw_generate
cmp x8,#2
b.eq yw_owner
cmp x8,#4
b.eq yw_fin
cmp x8,#5
b.ne yfatal
// Phase-0 callback is the self-contained mining driver specified in callbacks.md Section 6.3.
// It reads this G's fixed identity from STATE and returns status 0/1 in x0.
ldr x16,[x19,#176]
blr x16
cbnz x0,yw_done
yw_fin:
// Direct-home G->H: all CASP/LDADD/STP writes reach H PoC before DONE (no relay fin1).
dsb sy
mov x0,#0
b yw_done
yw_generate:
bl yproduce_group
b yw_done
yw_owner:
ldr x8,[x19,#8]
cbnz x8,yfatal
bl yowner_group
yw_done:
// x0 is run failure status. Do not redraw after an eight-attempt coin failure.
mov x19,#0x7620000
movk x19,#0x2200,lsl #32
mov x8,#6
mov x9,#3
stp x8,x9,[x19]
ldr x8,[sp,#32]
stp x8,x0,[x19,#16]
mov x8,#0x7600000
movk x8,#0x2200,lsl #32
ldp x9,x10,[x8,#64]
stp x9,x10,[x19,#32]
stp xzr,xzr,[x19,#48]
ldp x1,x2,[sp,#16]
mov x0,x19
bl ycmd_send
ldp x19,x30,[sp]
add sp,sp,#64
ret
.globl yworker_dispatch
yworker_dispatch:
bl yworker_once
b yworker_dispatch

// Owner consumes every k before its 32 G finals (M_G=32). No H partial-final or RCB
// reset occurs here. All 31 remote fin calls use main work tokens and DONE.
.globl yowner_group
yowner_group:
sub sp,sp,#128
stp x19,x30,[sp]
mov x19,#0x7640000
movk x19,#0x2200,lsl #32
ldr x8,[x19]
ldp x9,x10,[x19,#16]
stp x8,x9,[sp,#16]
stp x9,x10,[sp,#32]
yog_round:
ldr x0,[sp,#32]
ldr x1,[sp,#24]
ldr x2,[sp,#16]
bl yowner_round
ldp x8,x9,[sp,#32]
add x8,x8,#1
str x8,[sp,#32]
cmp x9,x8
b.hs yog_round
// The owner itself completes its local direct-home PoC writes before waking members.
dsb sy
mov x8,#1
str x8,[sp,#48]
yog_fin:
ldr x8,[sp,#16]
ldr x9,[sp,#48]
lsl x0,x8,#5
orr x0,x0,x9
lsr x1,x8,#59
mov x2,#4
ldr x3,[sp,#24]
ldr x4,[sp,#40]
bl ytoken_call
cbnz x0,yog_return
ldr x8,[sp,#48]
add x8,x8,#1
str x8,[sp,#48]
cmp x8,#32
b.ne yog_fin
mov x0,#0
yog_return:
ldp x19,x30,[sp]
add sp,sp,#128
ret

// All 2^58 production endpoints, stride 1 generation or 32 owners (M_G=32).
// x0=kind,x1=first,x2=last,x3=stride. No H-final/Phase4 inside this sweep.
.globl yworker_sweep
yworker_sweep:
sub sp,sp,#128
stp x19,x30,[sp]
stp x0,x1,[sp,#16]
stp x2,x3,[sp,#32]
stp xzr,xzr,[sp,#48]
yws_next:
ldp x0,x1,[sp,#48]
ldp x2,x3,[sp,#16]
ldr x4,[sp,#32]
bl ytoken_call
cbnz x0,yws_return
ldp x8,x9,[sp,#48]
ldr x10,[sp,#40]
adds x8,x8,x10
adc x9,x9,xzr
stp x8,x9,[sp,#48]
cbnz x9,yfatal
mov x11,#0x400000000000000
cmp x8,x11
b.lo yws_next
cmp x8,x11
b.ne yfatal
mov x0,#0
yws_return:
ldp x19,x30,[sp]
add sp,sp,#128
ret

// Active banks only: all 2^63 sub-cluster owners (owner_sub in [0, 2^63)), b=0..ceil(q/2^26)-1.
// x0=command 1 begin 2 seal 3 release, x1=first, x2=last.
.globl ybank_sweep
ybank_sweep:
sub sp,sp,#128
stp x19,x30,[sp]
stp x0,x1,[sp,#16]
str x2,[sp,#32]
sub x8,x2,x1
add x8,x8,#1
mov x9,#0x80000000
cmp x9,x8
b.lo yfatal
str x8,[sp,#40]
str xzr,[sp,#48]
ybs_owner:
str xzr,[sp,#56]
ybs_bank:
mov x19,#0x7620000
movk x19,#0x2200,lsl #32
ldp x8,x9,[sp,#16]
cmp x8,#1
b.ne ybs_notbegin
ldr x10,[sp,#56]
lsl x10,x10,#26
ldr x11,[sp,#40]
sub x11,x11,x10
mov x12,#0x4000000
cmp x11,x12
csel x11,x11,x12,lo
add x10,x9,x10
stp x8,x10,[x19]
stp x11,x9,[x19,#16]
b ybs_header
ybs_notbegin:
stp x8,x9,[x19]
stp xzr,xzr,[x19,#16]
ybs_header:
// Dedicated controller G-id 2^58: (low64,high20)=(2^58,0).
mov x8,#0x400000000000000
stp x8,xzr,[x19,#32]
stp xzr,xzr,[x19,#48]
ldr x8,[sp,#48]
ldr x9,[sp,#56]
lsl x1,x8,#5
orr x1,x1,x9
lsr x2,x8,#59
orr x2,x2,#0x3000000
mov x0,x19
bl ycmd_send
ldr x8,[sp,#56]
add x8,x8,#1
str x8,[sp,#56]
lsl x9,x8,#26
ldr x10,[sp,#40]
cmp x9,x10
b.lo ybs_bank
ldr x8,[sp,#48]
add x8,x8,#1
str x8,[sp,#48]
tbz x8,#63,ybs_owner
ldp x19,x30,[sp]
add sp,sp,#128
ret

// One entered group. Root invokes this only after the preceding whole-group
// stop decision continues. Return failure 1 exits the opened run with no output.
// Whole-group H-final / Phase-4 / stop runs on the root controller AFTER successful RET
// (fully specified and priced in callbacks.md Section 6.4); no future group's coins or
// archive are generated by this function.
.globl ygroup_run
ygroup_run:
sub sp,sp,#64
stp x19,x30,[sp]
stp x0,x1,[sp,#16]
mov x2,x1
mov x1,x0
mov x0,#1
bl ybank_sweep
mov x0,#1
ldp x1,x2,[sp,#16]
mov x3,#1
bl yworker_sweep
cbnz x0,ygr_return
mov x0,#2
ldp x1,x2,[sp,#16]
bl ybank_sweep
mov x0,#2
ldp x1,x2,[sp,#16]
mov x3,#32
bl yworker_sweep
cbnz x0,ygr_return
mov x0,#3
ldp x1,x2,[sp,#16]
bl ybank_sweep
mov x0,#0
ygr_return:
ldp x19,x30,[sp]
add sp,sp,#64
ret

// One-time local scalar initialization; code/map delivery is separately
// charged in cold reserve. x0/1=G endpoint low/high (controller 2^58,0 allowed),
// x2=CHAIN_SET, x3=yround, x4=unused(0), x5=persistent YSP base.
.globl yboot_g
yboot_g:
cbnz x1,yfatal
mov x8,#0x400000000000000
cmp x8,x0
b.lo yfatal
ybg_valid:
lsr x8,x0,#5
orr x8,x8,x1,lsl #59
and x9,x0,#31
mov x10,#0x7640000
movk x10,#0x2200,lsl #32
stp x8,x9,[x10]
stp x0,x1,[x10,#32]
stp x2,x3,[x10,#88]
stp x5,x4,[x10,#104]
mov x10,#0x7600000
movk x10,#0x2200,lsl #32
stp x0,x1,[x10,#64]
str xzr,[x10,#16]
str xzr,[x10,#2048]
str xzr,[x10,#4120]
str xzr,[x10,#6144]
str x8,[x10,#4200]
mov x10,#0x7300000
movk x10,#0x2200,lsl #32
and x8,x8,#0x1ff
stp x9,x8,[x10,#160]
str xzr,[x10,#16]
str xzr,[x10,#2048]
str xzr,[x10,#48]
mov x10,#0x7620000
movk x10,#0x2200,lsl #32
stp xzr,xzr,[x10]
stp xzr,xzr,[x10,#16]
stp xzr,xzr,[x10,#32]
stp xzr,xzr,[x10,#48]
stp xzr,xzr,[x10,#64]
stp xzr,xzr,[x10,#80]
stp xzr,xzr,[x10,#96]
stp xzr,xzr,[x10,#112]
dsb sy
ret
.globl yboot_bank
yboot_bank:
lsr x8,x1,#4
cbnz x8,yfatal
mov x16,#0x200000000
movk x16,#0x8000,lsl #48
stp x0,x1,[x16,#224]
str xzr,[x16,#16]
str xzr,[x16,#2048]
str xzr,[x16,#56]
str xzr,[x16,#96]
mov x8,#2
str x8,[x16,#104]
str xzr,[x16,#112]
str xzr,[x16,#4120]
dsb sy
ret
.globl yboot_controller
yboot_controller:
mov x8,#0x7640000
movk x8,#0x2200,lsl #32
str x0,[x8,#168]
ret

// Cold Phase0 entry. yworker_once kind5 runs the fixed G mining primitive,
// then DSB SY before sending DONE; the next G is not started before DONE.
// All H R2_OVERFLOW buffers remain live until the root's whole-Phase0 drain.
.globl yboot_mining
yboot_mining:
mov x8,#0x7640000
movk x8,#0x2200,lsl #32
str x0,[x8,#176]
ret
.globl yphase0_mine
yphase0_mine:
mov x0,#5
mov x1,#0
mov x2,#0
mov x3,#1
b yworker_sweep

// Local H reset AFTER whole-Phase0 drain and hh_ovf_clr cleanup of touched HH_OVF words
// (Phase 0 xemit_ovf never touches HH_INLINE, so ZERO_INIT runs only once at startup).
// Caller holds H quiescent until this returns; no concurrent remote CASP/LDADD.
// x0=R2_OVERFLOW start (0xfff8_0000_0000_0000); x1=H_SP_HDR end (0x0080_0000_0000_0000);
// x2=cand_base; x3=nx_base (0xfff3_ffff_ffff_fff8 = NX_OVF_BASE - 8).
.globl yhome_reset
yhome_reset:
dsb sy
mov x4,#0x7200000000000000
str x0,[x4]
str x0,[x1,#-128]
str x2,[x1,#-160]
str x3,[x1,#-144]
dsb sy
ret
