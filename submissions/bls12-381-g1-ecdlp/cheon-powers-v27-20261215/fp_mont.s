	.file	"fp_mont.c"
	.text
	.globl	fe_montmul                      // -- Begin function fe_montmul
	.p2align	2
	.type	fe_montmul,@function
fe_montmul:                             // @fe_montmul
	.cfi_startproc
// %bb.0:
	sub	sp, sp, #208
	.cfi_def_cfa_offset 208
	stp	x29, x30, [sp, #112]            // 16-byte Folded Spill
	stp	x28, x27, [sp, #128]            // 16-byte Folded Spill
	stp	x26, x25, [sp, #144]            // 16-byte Folded Spill
	stp	x24, x23, [sp, #160]            // 16-byte Folded Spill
	stp	x22, x21, [sp, #176]            // 16-byte Folded Spill
	stp	x20, x19, [sp, #192]            // 16-byte Folded Spill
	.cfi_offset w19, -8
	.cfi_offset w20, -16
	.cfi_offset w21, -24
	.cfi_offset w22, -32
	.cfi_offset w23, -40
	.cfi_offset w24, -48
	.cfi_offset w25, -56
	.cfi_offset w26, -64
	.cfi_offset w27, -72
	.cfi_offset w28, -80
	.cfi_offset w30, -88
	.cfi_offset w29, -96
	mov	x4, #7572                       // =0x1d94
	mov	x5, #4799                       // =0x12bf
	mov	x6, #51139                      // =0xc7c3
	mov	x7, #44247                      // =0xacd7
	mov	x19, #63867                     // =0xf97b
	mov	x20, #59034                     // =0xe69a
	mov	x21, #19506                     // =0x4c32
	ldp	x10, x11, [x1, #32]
	ldp	x12, x13, [x1]
	movk	x4, #14721, lsl #16
	ldp	x14, x15, [x1, #16]
	movk	x5, #62341, lsl #16
	movk	x6, #60723, lsl #16
	movk	x7, #17227, lsl #16
	movk	x19, #12183, lsl #16
	movk	x20, #14719, lsl #16
	movk	x21, #40882, lsl #16
	movk	x4, #49566, lsl #32
	movk	x5, #19332, lsl #32
	movk	x6, #2724, lsl #32
	movk	x7, #42934, lsl #32
	movk	x19, #14453, lsl #32
	movk	x20, #4586, lsl #32
	movk	x21, #27123, lsl #32
	mov	x8, xzr
	add	x9, sp, #56
	movk	x4, #19655, lsl #48
	movk	x5, #25719, lsl #48
	movk	x6, #10888, lsl #48
	movk	x7, #19227, lsl #48
	movk	x19, #10643, lsl #48
	movk	x20, #6657, lsl #48
	movk	x21, #1158, lsl #48
	str	x0, [sp]                        // 8-byte Spill
	stp	xzr, xzr, [sp, #96]
	stp	xzr, xzr, [sp, #80]
	stp	xzr, xzr, [sp, #64]
	str	xzr, [sp, #56]
.LBB0_1:                                // =>This Inner Loop Header: Depth=1
	ldr	x24, [x2, x8]
	ldp	x0, x17, [sp, #56]
	mov	x18, #-844437815230468          // =0xfffcfffcfffcfffc
	mov	x3, #-21845                     // =0xffffffffffffaaab
	add	x8, x8, #8
	mul	x22, x24, x12
	movk	x18, #65533
	movk	x3, #47614, lsl #48
	movk	x18, #35315, lsl #48
	umulh	x23, x24, x12
	mul	x26, x24, x13
	adds	x22, x22, x0
	umulh	x25, x24, x13
	cinc	x23, x23, hs
	mul	x28, x24, x14
	adds	x17, x23, x17
	umulh	x27, x24, x14
	mul	x23, x22, x18
	cset	w18, hs
	adds	x17, x17, x26
	ldp	x26, x1, [sp, #72]
	adc	x18, x18, x25
	mul	x30, x24, x15
	adds	x18, x18, x26
	umulh	x29, x24, x15
	cset	w26, hs
	adds	x18, x18, x28
	adc	x26, x26, x27
	mul	x0, x24, x10
	adds	x1, x26, x1
	umulh	x26, x23, x3
	mov	x3, #-1319895041                // =0xffffffffb153ffff
	cset	w27, hs
	movk	x3, #65534, lsl #32
	adds	x1, x1, x30
	umulh	x16, x24, x10
	ldp	x28, x30, [sp, #88]
	movk	x3, #7851, lsl #48
	adc	x27, x27, x29
	umulh	x29, x23, x3
	mov	x3, #3                          // =0x3
	movk	x3, #60423, lsl #16
	adds	x27, x27, x28
	umulh	x25, x24, x11
	movk	x3, #60426, lsl #32
	cset	w28, hs
	adds	x0, x27, x0
	movk	x3, #1551, lsl #48
	mul	x24, x24, x11
	adc	x16, x28, x16
	adds	x16, x16, x30
	mul	x27, x22, x3
	mov	x3, #63012                      // =0xf624
	cset	w30, hs
	movk	x3, #63152, lsl #16
	movk	x3, #53920, lsl #32
	adds	x16, x16, x24
	neg	x24, x22
	movk	x3, #26416, lsl #48
	adc	x25, x30, x25
	cmn	x22, x24
	umulh	x28, x23, x3
	cinc	x24, x26, hs
	mul	x3, x22, x4
	adds	x17, x24, x17
	cset	w24, hs
	adds	x17, x17, x27
	mul	x27, x22, x6
	adc	x24, x24, x29
	adds	x18, x24, x18
	umulh	x26, x23, x5
	cset	w29, hs
	adds	x18, x18, x3
	adc	x3, x29, x28
	mul	x28, x22, x19
	stp	x17, x18, [sp, #64]
	adds	x1, x3, x1
	umulh	x24, x23, x7
	cset	w3, hs
	adds	x1, x1, x27
	adc	x3, x3, x26
	mul	x22, x22, x21
	adds	x0, x3, x0
	umulh	x3, x23, x20
	cset	w23, hs
	adds	x0, x0, x28
	adc	x23, x23, x24
	stp	x1, x0, [sp, #80]
	adds	x16, x23, x16
	cset	w17, hs
	adds	x16, x16, x22
	adc	x17, x17, x3
	cmp	x8, #48
	add	x17, x25, x17
	stp	x16, x17, [sp, #96]
	ldp	x18, x16, [x9, #8]
	stp	x18, x16, [sp, #56]
	ldp	x17, x16, [x9, #24]
	stp	x17, x16, [sp, #72]
	ldp	x18, x16, [x9, #40]
	str	xzr, [sp, #104]
	stp	x18, x16, [sp, #88]
	b.ne	.LBB0_1
// %bb.2:
	ldp	x8, x10, [sp, #56]
	mov	x9, #21845                      // =0x5555
	movk	x9, #17921, lsl #48
	mov	x11, #281479271743489           // =0x1000100010001
	mov	x12, #2524                      // =0x9dc
	movk	x11, #20140, lsl #16
	movk	x12, #2383, lsl #16
	mov	x14, #21289                     // =0x5329
	adds	x8, x8, x9
	movk	x11, #57684, lsl #48
	movk	x12, #11615, lsl #32
	ngc	x9, xzr
	movk	x12, #39119, lsl #48
	movk	x14, #48308, lsl #16
	asr	x9, x9, #63
	movk	x14, #22601, lsl #32
	movk	x14, #46308, lsl #48
	ldp	x20, x19, [sp, #192]            // 16-byte Folded Reload
	adds	x10, x9, x10
	ldp	x22, x21, [sp, #176]            // 16-byte Folded Reload
	cinc	x9, x9, hs
	adds	x10, x10, x11
	sbc	x9, x9, xzr
	ldp	x11, x13, [sp, #72]
	asr	x9, x9, #63
	stp	x8, x10, [sp, #8]
	mov	x8, #6502                       // =0x1966
	movk	x8, #50816, lsl #16
	ldp	x24, x23, [sp, #160]            // 16-byte Folded Reload
	adds	x11, x9, x11
	movk	x8, #60949, lsl #32
	cinc	x9, x9, hs
	adds	x11, x11, x12
	mov	x12, #60737                     // =0xed41
	sbc	x9, x9, xzr
	movk	x12, #3194, lsl #16
	movk	x8, #58878, lsl #48
	asr	x9, x9, #63
	movk	x12, #46203, lsl #32
	movk	x12, #39816, lsl #48
	ldp	x26, x25, [sp, #144]            // 16-byte Folded Reload
	adds	x13, x9, x13
	ldp	x28, x27, [sp, #128]            // 16-byte Folded Reload
	cinc	x9, x9, hs
	adds	x12, x13, x12
	sbc	x9, x9, xzr
	ldp	x13, x15, [sp, #88]
	asr	x9, x9, #63
	stp	x11, x12, [sp, #24]
	ldr	x12, [sp]                       // 8-byte Reload
	ldp	x29, x30, [sp, #112]            // 16-byte Folded Reload
	adds	x13, x9, x13
	cinc	x9, x9, hs
	adds	x13, x13, x14
	sbc	x9, x9, xzr
	asr	x9, x9, #63
	adds	x10, x9, x15
	cinc	x9, x9, hs
	adds	x8, x10, x8
	add	x10, sp, #8
	sbcs	xzr, x9, xzr
	add	x9, sp, #56
	stp	x13, x8, [sp, #40]
	csel	x9, x9, x10, mi
	ldp	x8, x10, [x9, #32]
	stp	x8, x10, [x12, #32]
	ldp	x11, x8, [x9]
	ldp	x10, x9, [x9, #16]
	stp	x11, x8, [x12]
	stp	x10, x9, [x12, #16]
	add	sp, sp, #208
	.cfi_def_cfa_offset 0
	.cfi_restore w19
	.cfi_restore w20
	.cfi_restore w21
	.cfi_restore w22
	.cfi_restore w23
	.cfi_restore w24
	.cfi_restore w25
	.cfi_restore w26
	.cfi_restore w27
	.cfi_restore w28
	.cfi_restore w30
	.cfi_restore w29
	ret
.Lfunc_end0:
	.size	fe_montmul, .Lfunc_end0-fe_montmul
	.cfi_endproc
                                        // -- End function
	.ident	"Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)"
	.section	".note.GNU-stack","",@progbits
	.addrsig
