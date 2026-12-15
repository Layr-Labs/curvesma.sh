	.file	"fr_mont.c"
	.text
	.globl	fr_montmul                      // -- Begin function fr_montmul
	.p2align	2
	.type	fr_montmul,@function
fr_montmul:                             // @fr_montmul
	.cfi_startproc
// %bb.0:
	sub	sp, sp, #144
	.cfi_def_cfa_offset 144
	stp	x26, x25, [sp, #80]             // 16-byte Folded Spill
	stp	x24, x23, [sp, #96]             // 16-byte Folded Spill
	stp	x22, x21, [sp, #112]            // 16-byte Folded Spill
	stp	x20, x19, [sp, #128]            // 16-byte Folded Spill
	.cfi_offset w19, -8
	.cfi_offset w20, -16
	.cfi_offset w21, -24
	.cfi_offset w22, -32
	.cfi_offset w23, -40
	.cfi_offset w24, -48
	.cfi_offset w25, -56
	.cfi_offset w26, -64
	movi	v0.2d, #0000000000000000
	ldp	x11, x12, [x1]
	ldp	x13, x14, [x1, #16]
	mov	x15, #23550                     // =0x5bfe
	mov	x17, #55301                     // =0xd805
	mov	x18, #10235                     // =0x27fb
	mov	x1, #32072                      // =0x7d48
	mov	x3, #33464                      // =0x82b8
	movk	x15, #65534, lsl #16
	mov	x16, #-23550                    // =0xffffffffffffa402
	movk	x17, #2465, lsl #16
	movk	x18, #63070, lsl #16
	movk	x1, #10653, lsl #16
	movk	x3, #54882, lsl #16
	add	x10, sp, #32
	movk	x15, #41986, lsl #32
	movk	x16, #1, lsl #16
	movk	x17, #55304, lsl #32
	movk	x18, #20466, lsl #32
	movk	x1, #42835, lsl #32
	movk	x3, #56164, lsl #32
	mov	x8, xzr
	mov	x9, #-4294967295                // =0xffffffff00000001
	orr	x10, x10, #0x8
	movk	x15, #21437, lsl #48
	movk	x16, #44099, lsl #48
	movk	x17, #13113, lsl #48
	movk	x18, #49956, lsl #48
	movk	x1, #29677, lsl #48
	movk	x3, #25204, lsl #48
	str	xzr, [sp, #64]
	stp	q0, q0, [sp, #32]
.LBB0_1:                                // =>This Inner Loop Header: Depth=1
	ldr	x4, [x2, x8]
	ldp	x21, x23, [sp, #32]
	add	x8, x8, #8
	mul	x6, x4, x11
	umulh	x5, x4, x11
	mul	x19, x4, x12
	adds	x6, x6, x21
	umulh	x7, x4, x12
	cinc	x5, x5, hs
	mul	x22, x4, x13
	adds	x5, x5, x23
	add	x23, x6, x6, lsl #32
	cset	w24, hs
	adds	x5, x5, x19
	umulh	x20, x4, x13
	ldp	x19, x25, [sp, #48]
	adc	x7, x24, x7
	neg	x23, x23
	umulh	x21, x4, x14
	adds	x7, x7, x19
	mul	x4, x4, x14
	cset	w19, hs
	adds	x7, x7, x22
	adc	x19, x19, x20
	umulh	x24, x23, x9
	adds	x19, x19, x25
	cset	w25, hs
	mul	x20, x6, x16
	adds	x4, x19, x4
	neg	x19, x6
	umulh	x22, x23, x15
	adc	x21, x25, x21
	adds	x19, x6, x19
	cinc	x24, x24, hs
	str	x19, [sp, #32]
	mul	x25, x6, x18
	adds	x5, x24, x5
	cset	w24, hs
	adds	x5, x5, x20
	umulh	x26, x23, x17
	adc	x20, x24, x22
	mul	x6, x6, x3
	adds	x7, x20, x7
	cset	w22, hs
	adds	x7, x7, x25
	umulh	x20, x23, x1
	stp	x5, x7, [sp, #40]
	adc	x22, x22, x26
	adds	x4, x22, x4
	cset	w5, hs
	adds	x4, x4, x6
	str	x4, [sp, #56]
	adc	x5, x5, x20
	cmp	x8, #32
	add	x4, x21, x5
	str	x4, [sp, #64]
	ldp	q0, q1, [x10]
	str	xzr, [sp, #64]
	stp	q0, q1, [sp, #32]
	b.ne	.LBB0_1
// %bb.2:
	ldp	x8, x10, [sp, #32]
	mov	w9, #-1                         // =0xffffffff
	mov	x11, #41986                     // =0xa402
	mov	x12, #10235                     // =0x27fb
	movk	x11, #1, lsl #16
	movk	x12, #63070, lsl #16
	adds	x8, x8, x9
	movk	x11, #23549, lsl #32
	movk	x12, #10231, lsl #32
	ngc	x9, xzr
	movk	x11, #44098, lsl #48
	movk	x12, #52422, lsl #48
	asr	x9, x9, #63
	ldp	x20, x19, [sp, #128]            // 16-byte Folded Reload
	ldp	x22, x21, [sp, #112]            // 16-byte Folded Reload
	adds	x10, x9, x10
	ldp	x24, x23, [sp, #96]             // 16-byte Folded Reload
	cinc	x9, x9, hs
	adds	x10, x10, x11
	sbc	x9, x9, xzr
	ldp	x11, x13, [sp, #48]
	asr	x9, x9, #63
	stp	x8, x10, [sp]
	mov	x10, sp
	ldp	x26, x25, [sp, #80]             // 16-byte Folded Reload
	adds	x11, x9, x11
	cinc	x9, x9, hs
	adds	x11, x11, x12
	mov	x12, #33464                     // =0x82b8
	sbc	x9, x9, xzr
	movk	x12, #54882, lsl #16
	asr	x9, x9, #63
	movk	x12, #22700, lsl #32
	movk	x12, #35858, lsl #48
	adds	x13, x9, x13
	cinc	x8, x9, hs
	adds	x9, x13, x12
	sbcs	xzr, x8, xzr
	add	x8, sp, #32
	stp	x11, x9, [sp, #16]
	csel	x8, x8, x10, mi
	ldp	q0, q1, [x8]
	stp	q0, q1, [x0]
	add	sp, sp, #144
	.cfi_def_cfa_offset 0
	.cfi_restore w19
	.cfi_restore w20
	.cfi_restore w21
	.cfi_restore w22
	.cfi_restore w23
	.cfi_restore w24
	.cfi_restore w25
	.cfi_restore w26
	ret
.Lfunc_end0:
	.size	fr_montmul, .Lfunc_end0-fr_montmul
	.cfi_endproc
                                        // -- End function
	.ident	"Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)"
	.section	".note.GNU-stack","",@progbits
	.addrsig
