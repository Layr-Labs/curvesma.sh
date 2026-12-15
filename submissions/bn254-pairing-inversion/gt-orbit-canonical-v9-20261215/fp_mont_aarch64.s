	.file	"fp_mont.c"
	.text
	.globl	bn254_fp_mont_mul               // -- Begin function bn254_fp_mont_mul
	.p2align	2
	.type	bn254_fp_mont_mul,@function
bn254_fp_mont_mul:                      // @bn254_fp_mont_mul
	.cfi_startproc
// %bb.0:
	stp	x29, x30, [sp, #-96]!           // 16-byte Folded Spill
	.cfi_def_cfa_offset 96
	stp	x28, x27, [sp, #16]             // 16-byte Folded Spill
	stp	x26, x25, [sp, #32]             // 16-byte Folded Spill
	stp	x24, x23, [sp, #48]             // 16-byte Folded Spill
	stp	x22, x21, [sp, #64]             // 16-byte Folded Spill
	stp	x20, x19, [sp, #80]             // 16-byte Folded Spill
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
	ldp	x11, x16, [x1]
	mov	x8, #25481                      // =0x6389
	ldp	x9, x3, [x2]
	movk	x8, #58502, lsl #16
	movk	x8, #1922, lsl #32
	ldp	x15, x14, [x1, #16]
	movk	x8, #34770, lsl #48
	mov	x13, #64839                     // =0xfd47
	mov	x12, #51853                     // =0xca8d
	mul	x18, x9, x11
	movk	x13, #55420, lsl #16
	movk	x12, #26737, lsl #16
	movk	x13, #35862, lsl #32
	movk	x12, #27281, lsl #32
	mov	x10, #22621                     // =0x585d
	umulh	x17, x9, x11
	movk	x13, #15392, lsl #48
	movk	x12, #38785, lsl #48
	movk	x10, #33153, lsl #16
	mul	x5, x9, x16
	movk	x10, #17846, lsl #32
	movk	x10, #47184, lsl #48
	mul	x1, x18, x8
	umulh	x4, x9, x16
	adds	x5, x17, x5
	mul	x7, x9, x15
	umulh	x6, x9, x15
	cinc	x17, x4, hs
	mul	x20, x9, x14
	adds	x7, x17, x7
	umulh	x19, x9, x14
	mov	x9, #41001                      // =0xa029
	cinc	x17, x6, hs
	movk	x9, #57649, lsl #16
	mul	x22, x1, x13
	movk	x9, #20082, lsl #32
	adds	x6, x17, x20
	movk	x9, #12388, lsl #48
	umulh	x21, x1, x13
	cinc	x17, x19, hs
	mul	x24, x1, x12
	cmn	x22, x18
	umulh	x23, x1, x12
	adcs	x18, x5, x21
	mul	x26, x1, x10
	cset	w5, hs
	adds	x20, x18, x24
	umulh	x25, x1, x10
	adc	x18, x5, x23
	umulh	x4, x1, x9
	adds	x18, x18, x7
	cset	w7, hs
	adds	x22, x18, x26
	mul	x1, x1, x9
	adc	x18, x7, x25
	mul	x21, x3, x11
	adds	x18, x18, x6
	cset	w6, hs
	umulh	x19, x3, x11
	adds	x23, x18, x1
	adc	x18, x6, x4
	mul	x7, x3, x16
	adds	x25, x18, x17
	umulh	x5, x3, x16
	adds	x27, x21, x20
	cinc	x4, x19, hs
	mul	x21, x27, x8
	adds	x6, x4, x22
	cset	w19, hs
	adds	x6, x6, x7
	mul	x26, x3, x15
	adc	x7, x19, x5
	umulh	x24, x3, x15
	adds	x7, x7, x23
	cset	w19, hs
	mul	x29, x3, x14
	adds	x20, x7, x26
	umulh	x28, x3, x14
	adc	x19, x19, x24
	mul	x30, x21, x13
	adds	x22, x19, x25
	cset	w24, hs
	adds	x23, x22, x29
	umulh	x3, x21, x13
	adc	x24, x24, x28
	mul	x4, x21, x12
	cmn	x30, x27
	umulh	x1, x21, x12
	adcs	x3, x6, x3
	mul	x7, x21, x10
	cset	w6, hs
	adds	x3, x3, x4
	umulh	x5, x21, x10
	adc	x1, x6, x1
	mul	x22, x21, x9
	adds	x1, x1, x20
	cset	w20, hs
	adds	x1, x1, x7
	umulh	x19, x21, x9
	ldp	x21, x2, [x2, #16]
	adc	x5, x20, x5
	adds	x5, x5, x23
	mul	x4, x21, x11
	cset	w20, hs
	adds	x5, x5, x22
	umulh	x25, x21, x11
	adc	x19, x20, x19
	cmn	x18, x17
	adcs	x17, x19, x24
	mul	x7, x21, x16
	mrs	x18, NZCV
	adds	x3, x4, x3
	umulh	x6, x21, x16
	cinc	x25, x25, hs
	mul	x19, x21, x15
	adds	x1, x25, x1
	cset	w27, hs
	adds	x1, x1, x7
	umulh	x22, x21, x15
	adc	x6, x27, x6
	mul	x4, x3, x8
	adds	x5, x6, x5
	cset	w6, hs
	adds	x5, x5, x19
	umulh	x20, x21, x14
	adc	x6, x6, x22
	mul	x21, x21, x14
	adds	x17, x6, x17
	cset	w22, hs
	mul	x24, x4, x13
	umulh	x23, x4, x13
	adds	x21, x17, x21
	mul	x25, x4, x12
	adc	x17, x22, x20
	msr	NZCV, x18
	adcs	x18, x17, xzr
	umulh	x26, x4, x12
	cset	w17, hs
	cmn	x24, x3
	adcs	x1, x1, x23
	mul	x19, x4, x10
	cset	w20, hs
	adds	x1, x1, x25
	umulh	x7, x4, x10
	adc	x20, x20, x26
	umulh	x6, x4, x9
	adds	x5, x20, x5
	cset	w22, hs
	adds	x5, x5, x19
	mul	x4, x4, x9
	adc	x7, x22, x7
	umulh	x3, x2, x11
	adds	x7, x7, x21
	cset	w19, hs
	mul	x11, x2, x11
	adds	x4, x7, x4
	umulh	x20, x2, x16
	adc	x6, x19, x6
	adds	x19, x6, x18
	mul	x16, x2, x16
	adds	x11, x11, x1
	umulh	x7, x2, x15
	mul	x15, x2, x15
	mul	x1, x11, x8
	umulh	x8, x2, x14
	mul	x14, x2, x14
	cinc	x2, x3, hs
	adds	x2, x2, x5
	cset	w5, hs
	adds	x16, x2, x16
	umulh	x3, x1, x13
	adc	x2, x5, x20
	adds	x2, x2, x4
	mul	x13, x1, x13
	cset	w4, hs
	adds	x15, x2, x15
	adc	x4, x4, x7
	umulh	x2, x1, x12
	adds	x4, x4, x19
	mul	x12, x1, x12
	cset	w5, hs
	adds	x14, x4, x14
	adc	x8, x5, x8
	cmn	x6, x18
	adcs	x17, x8, x17
	umulh	x18, x1, x10
	cset	w4, hs
	cmn	x13, x11
	mul	x10, x1, x10
	adcs	x8, x16, x3
	cset	w11, hs
	adds	x8, x8, x12
	mul	x12, x1, x9
	adc	x11, x11, x2
	adds	x11, x11, x15
	umulh	x13, x1, x9
	cset	w15, hs
	adds	x9, x11, x10
	adc	x10, x15, x18
	mov	x15, #13683                     // =0x3573
	mov	x18, #24535                     // =0x5fd7
	adds	x10, x10, x14
	movk	x15, #38798, lsl #16
	movk	x18, #7886, lsl #16
	cset	w11, hs
	adds	x10, x10, x12
	mov	x12, #697                       // =0x2b9
	movk	x12, #10115, lsl #16
	adc	x11, x11, x13
	movk	x15, #38254, lsl #32
	movk	x12, #29673, lsl #32
	adds	x11, x11, x17
	movk	x15, #26750, lsl #48
	movk	x12, #50143, lsl #48
	cinc	x16, x4, hs
	mov	x17, #42915                     // =0xa7a3
	adds	x12, x8, x12
	movk	x17, #32382, lsl #16
	movk	x18, #45453, lsl #32
	ngc	x13, xzr
	movk	x17, #47689, lsl #32
	movk	x18, #53147, lsl #48
	asr	x14, x13, #63
	adds	x13, x13, x9
	movk	x17, #18351, lsl #48
	cinc	x14, x14, hs
	adds	x13, x13, x15
	sbc	x14, x14, xzr
	asr	x15, x14, #63
	adds	x14, x14, x10
	cinc	x15, x15, hs
	adds	x14, x14, x17
	sbc	x15, x15, xzr
	asr	x17, x15, #63
	adds	x15, x15, x11
	cinc	x17, x17, hs
	adds	x15, x15, x18
	sbc	x17, x17, xzr
	orn	x16, x16, x17
	tbz	w16, #0, .LBB0_2
// %bb.1:
	mov	x8, x12
	mov	x9, x13
	mov	x10, x14
	mov	x11, x15
.LBB0_2:
	ldp	x20, x19, [sp, #80]             // 16-byte Folded Reload
	stp	x8, x9, [x0]
	ldp	x22, x21, [sp, #64]             // 16-byte Folded Reload
	stp	x10, x11, [x0, #16]
	ldp	x24, x23, [sp, #48]             // 16-byte Folded Reload
	ldp	x26, x25, [sp, #32]             // 16-byte Folded Reload
	ldp	x28, x27, [sp, #16]             // 16-byte Folded Reload
	ldp	x29, x30, [sp], #96             // 16-byte Folded Reload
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
	.size	bn254_fp_mont_mul, .Lfunc_end0-bn254_fp_mont_mul
	.cfi_endproc
                                        // -- End function
	.ident	"Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)"
	.section	".note.GNU-stack","",@progbits
	.addrsig
