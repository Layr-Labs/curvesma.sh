// EMIT8-SWEEP lattice-B2 emitter (LEVERS.md); segments counted 1 Ir / instruction. Leaf = the parent's E8 body
// without page test; row capacity by the per-orbit bound M_j(o) and per-tier sweeps (LEVERS.md, Lemmas E2-E5).
	.arch armv8.7-a+ls64
	.equ O_PTRS,176                 // orbit descriptor offsets, equal to kernels_pt.s (checked by checks_emit8)
	.equ O_PTR0,184
	.text
// ---------------------------------------------------------------- emit8 leaf (= parent E8 1 / E8 0)
//@seg emit8_step
	.global e8_step_ref
e8_step_ref:
	ldp x8,x10,[x2]
	ldr x3,[x10,x5,lsl #3]
	ldadd x1,x0,[x8]
	str x3,[x0]
	add x2,x2,x26
	add x5,x5,x27
//@end
//@seg emit8_last
	ldp x8,x10,[x2]
	ldr x3,[x10,x5,lsl #3]
	ldadd x1,x0,[x8]
	str x3,[x0]
//@end
	ret
// ---------------------------------------------------------------- dummy-cursor resets (Lemma E4)
// The dummy row's cursor is the word ptrs[0] (= [ORBA + O_PTRS]); the parent's node_L2 resets it to [ORBA + O_PTR0]
// for every L2 candidate. The two entries that bypass node_L2 (m = 1, 0) reset it the same way first (x0 = ORBA).
e8_entry_m1:
//@seg dummy_reset_m1
	ldr x9,[x0,#O_PTRS]
	ldr x3,[x0,#O_PTR0]
	str x3,[x9]
	b pt_entry_m1
//@end
e8_entry_m0:
//@seg dummy_reset_m0
	ldr x9,[x0,#O_PTRS]
	ldr x3,[x0,#O_PTR0]
	str x3,[x9]
	b pt_entry_m0
//@end
end_of_dummy_stubs:
// phase-1 close (Lemma E3, step 4), after the closing full flush: the dummy cursor back to its parent initial value
// (the dummy slot + 0x18; its records are never read). Record {&ptrs[0], dummy slot + 0x18} at TT - 16 (x1 = TT).
	.global dummy_reset_close
dummy_reset_close:
//@seg dummy_close
	ldp x9,x3,[x1,#-16]
	str x3,[x9]
//@end
	ret
// ---------------------------------------------------------------- per-tier sweep entries (Lemma E3')
// Tier table TT (x1): 16 B per tier {&ptrs[lo_j], &ptrs[hi_j]}; ptrs is 256 B aligned and every tier range is a
// multiple of 32 cursors; padding cursors hold PAD = slot+0x18 of an unused 32 KiB-aligned slot (bit 14 clear, low 15
// bits 0x18: never flushed by either sweep). x0 = tier index j.
	.global sweep8_tier
sweep8_tier:
//@seg sweep8_tier
	add x9,x1,x0,lsl #4
	ldp x20,x21,[x9]
	b sweep8_ls64
//@end
// full-flush tier: flush every non-empty row of tier j (cursor & 0x7fff != 0x18), leaving every row empty.
	.global sweepff_tier
sweepff_tier:
//@seg sweepff_entry
	mov x24,x30                     // keep the caller's return address: the flush below is called with bl
	add x9,x1,x0,lsl #4
	ldp x20,x21,[x9]
	sub x23,x21,x20                 // byte length of the tier (> 0)
	mov x14,#0
//@end
//@seg sweepff_row
.Lff_top:
	ldr x13,[x20,x14]
	and x9,x13,#0x7fff
	cmp x9,#0x18
	b.eq .Lff_next
//@end
//@seg sweepff_call
	bl .Lsw_flush
//@end
//@seg sweepff_next
.Lff_next:
	add x14,x14,#8
	cmp x14,x23
	b.lo .Lff_top
//@end
//@seg sweepff_exit
	mov x30,x24
	ret
//@end
// ---------------------------------------------------------------- bit-14 sweep, fast path (ld64b, 8 cursors / op)
// x20 = &ptrs[lo] (64 B aligned), x21 = &ptrs[hi].  4 groups of 8 rows per iteration.
	.global sweep8_ls64
sweep8_ls64:
//@seg sweep8_entry
	mov x24,x30                     // keep the caller's return address: the slow path below uses bl
//@end
//@seg sweep8_iter32
.Lsw_top:
	ld64b x0,[x20]
	orr x8,x0,x1
	orr x9,x2,x3
	orr x10,x4,x5
	orr x11,x6,x7
	orr x8,x8,x9
	orr x10,x10,x11
	orr x8,x8,x10
	tbnz x8,#14,.Lsw_slow0
.Lsw_r0:
	add x12,x20,#64
	ld64b x0,[x12]
	orr x8,x0,x1
	orr x9,x2,x3
	orr x10,x4,x5
	orr x11,x6,x7
	orr x8,x8,x9
	orr x10,x10,x11
	orr x8,x8,x10
	tbnz x8,#14,.Lsw_slow1
.Lsw_r1:
	add x12,x20,#128
	ld64b x0,[x12]
	orr x8,x0,x1
	orr x9,x2,x3
	orr x10,x4,x5
	orr x11,x6,x7
	orr x8,x8,x9
	orr x10,x10,x11
	orr x8,x8,x10
	tbnz x8,#14,.Lsw_slow2
.Lsw_r2:
	add x12,x20,#192
	ld64b x0,[x12]
	orr x8,x0,x1
	orr x9,x2,x3
	orr x10,x4,x5
	orr x11,x6,x7
	orr x8,x8,x9
	orr x10,x10,x11
	orr x8,x8,x10
	tbnz x8,#14,.Lsw_slow3
.Lsw_r3:
	add x20,x20,#256
	cmp x20,x21
	b.lo .Lsw_top
//@end
//@seg sweep8_exit
	mov x30,x24
	ret
//@end
// slow path: re-test the 8 cursors of the group (x0..x7 still loaded), flush full ones.
.Lsw_slow1: add x20,x20,#64
	bl .Lsw_group
	sub x20,x20,#64
	b .Lsw_r1
.Lsw_slow2: add x20,x20,#128
	bl .Lsw_group
	sub x20,x20,#128
	b .Lsw_r2
.Lsw_slow3: add x20,x20,#192
	bl .Lsw_group
	sub x20,x20,#192
	b .Lsw_r3
.Lsw_slow0:
	bl .Lsw_group
	b .Lsw_r0
//@seg sweep8_group
.Lsw_group:
	mov x22,x30
	tbz x0,#14,1f
	mov x13,x0
	mov x14,#0
	bl .Lsw_flush
1:	tbz x1,#14,1f
	mov x13,x1
	mov x14,#8
	bl .Lsw_flush
1:	tbz x2,#14,1f
	mov x13,x2
	mov x14,#16
	bl .Lsw_flush
1:	tbz x3,#14,1f
	mov x13,x3
	mov x14,#24
	bl .Lsw_flush
1:	tbz x4,#14,1f
	mov x13,x4
	mov x14,#32
	bl .Lsw_flush
1:	tbz x5,#14,1f
	mov x13,x5
	mov x14,#40
	bl .Lsw_flush
1:	tbz x6,#14,1f
	mov x13,x6
	mov x14,#48
	bl .Lsw_flush
1:	tbz x7,#14,1f
	mov x13,x7
	mov x14,#56
	bl .Lsw_flush
1:	mov x30,x22
	ret
//@end
// per flushed row: x13 = cursor, x14 = byte offset of the cursor from x20 -> x15 = slot, x16 = n, x17 = tag
//@seg sweep8_flush
.Lsw_flush:
	and x15,x13,#0xffffffffffff8000
	sub x16,x13,x15
	sub x16,x16,#0x18
	lsr x16,x16,#3
	ldr x17,[sp,#480]
	add x9,x15,#0x18
	str x9,[x20,x14]
	b handoff32k
//@end
// Lemma E5 (x15 = slot, x16 = n <= 4090, x17 = tag). n <= 2044: one part {n, tag} + records. n > 2044: all writes
// first: header {2044, tag} at slot+8; records 2044, 2045 (if present) moved to index max(n, 2046) and after; header
// {n - 2044, tag} at record 2044 (slot+0x3ff8). Then part 1 (header + records [0, 2044)) and part 2 (header + records
// [2046, n + moved)) are disjoint and each <= 16 KiB; both are sent, nothing is written after a send.
//@seg handoff32k
handoff32k:
	mov x25,x30
	cmp x16,#2044
	b.hi 3f
	stp x16,x17,[x15,#8]
	add x9,x15,#8
	bl .Lsend16k
	b 1f
3:	mov x10,#2044
	stp x10,x17,[x15,#8]
	add x11,x15,#0x18
	ldr x12,[x11,x10,lsl #3]
	mov x13,#2046
	cmp x16,x13
	b.lo 4f
	mov x13,x16
4:	str x12,[x11,x13,lsl #3]
	cmp x16,#2045
	b.ls 5f
	add x10,x10,#1
	ldr x12,[x11,x10,lsl #3]
	add x13,x13,#1
	str x12,[x11,x13,lsl #3]
5:	sub x10,x16,#2044
	add x9,x15,#0x3000
	add x9,x9,#0xff8
	stp x10,x17,[x9]
	add x9,x15,#8
	bl .Lsend16k
	add x9,x15,#0x3000
	add x9,x9,#0xff8
	bl .Lsend16k
1:	mov x30,x25
	ret
//@end
.Lsend16k:
	ret
end_of_emit8_kernels:
