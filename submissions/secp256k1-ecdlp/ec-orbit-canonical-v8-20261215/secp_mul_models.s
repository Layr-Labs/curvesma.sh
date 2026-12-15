	.file	"secp_mul_models.c"
	.text
	.globl	fe_mul_reduce                   // -- Begin function fe_mul_reduce
	.p2align	2
	.type	fe_mul_reduce,@function
fe_mul_reduce:                          // @fe_mul_reduce
	.cfi_startproc
// %bb.0:
	stp	x24, x23, [sp, #-48]!           // 16-byte Folded Spill
	.cfi_def_cfa_offset 48
	stp	x22, x21, [sp, #16]             // 16-byte Folded Spill
	stp	x20, x19, [sp, #32]             // 16-byte Folded Spill
	.cfi_offset w19, -8
	.cfi_offset w20, -16
	.cfi_offset w21, -24
	.cfi_offset w22, -32
	.cfi_offset w23, -40
	.cfi_offset w24, -48
	ldp	x14, x15, [x1]
	ldp	x11, x10, [x2]
	ldp	x12, x9, [x2, #16]
	umulh	x13, x11, x14
	mul	x4, x10, x14
	umulh	x18, x10, x14
	mul	x6, x12, x14
	adds	x13, x13, x4
	umulh	x5, x12, x14
	cinc	x18, x18, hs
	mul	x7, x9, x14
	adds	x18, x18, x6
	umulh	x2, x9, x14
	cinc	x5, x5, hs
	mul	x19, x11, x15
	adds	x5, x5, x7
	umulh	x16, x11, x15
	cinc	x2, x2, hs
	mul	x3, x10, x15
	adds	x13, x13, x19
	mul	x8, x11, x14
	cinc	x16, x16, hs
	umulh	x14, x10, x15
	adds	x16, x16, x18
	cset	w19, hs
	adds	x16, x16, x3
	mul	x20, x12, x15
	umulh	x17, x12, x15
	adc	x14, x19, x14
	umulh	x21, x9, x15
	adds	x14, x14, x5
	cset	w5, hs
	adds	x19, x14, x20
	mul	x22, x9, x15
	ldp	x23, x15, [x1, #16]
	adc	x14, x5, x17
	adds	x14, x14, x2
	mul	x24, x11, x23
	cset	w2, hs
	umulh	x1, x11, x23
	adds	x5, x14, x22
	adc	x2, x2, x21
	ldp	x22, x21, [sp, #16]             // 16-byte Folded Reload
	mul	x6, x10, x23
	adds	x14, x16, x24
	umulh	x4, x10, x23
	cinc	x16, x1, hs
	mul	x18, x12, x23
	adds	x16, x16, x19
	cset	w19, hs
	adds	x16, x16, x6
	umulh	x7, x12, x23
	adc	x4, x19, x4
	mul	x20, x9, x23
	adds	x4, x4, x5
	cset	w5, hs
	adds	x18, x4, x18
	umulh	x3, x9, x23
	adc	x5, x5, x7
	umulh	x17, x11, x15
	adds	x2, x5, x2
	cset	w5, hs
	adds	x2, x2, x20
	mul	x11, x11, x15
	ldp	x20, x19, [sp, #32]             // 16-byte Folded Reload
	adc	x3, x5, x3
	umulh	x1, x10, x15
	mul	x10, x10, x15
	adds	x11, x16, x11
	umulh	x4, x12, x15
	cinc	x17, x17, hs
	adds	x17, x17, x18
	mul	x12, x12, x15
	cset	w18, hs
	adds	x10, x17, x10
	umulh	x16, x9, x15
	adc	x18, x18, x1
	adds	x18, x18, x2
	mul	x15, x9, x15
	mov	x9, #977                        // =0x3d1
	cset	w1, hs
	movk	x9, #1, lsl #32
	adds	x12, x18, x12
	umulh	x17, x10, x9
	adc	x1, x1, x4
	adds	x1, x1, x3
	mul	x10, x10, x9
	cset	w2, hs
	adds	x15, x1, x15
	umulh	x18, x12, x9
	adc	x16, x2, x16
	mul	x12, x12, x9
	adds	x8, x8, x10
	mul	x10, x15, x9
	adcs	x13, x13, x17
	umulh	x1, x15, x9
	cset	w15, hs
	adds	x12, x13, x12
	mul	x13, x16, x9
	adc	x15, x15, x18
	adds	x14, x15, x14
	umulh	x15, x16, x9
	cset	w16, hs
	adds	x10, x14, x10
	adc	x14, x16, x1
	adds	x11, x14, x11
	cset	w14, hs
	adds	x11, x11, x13
	adc	x13, x14, x15
	mul	x14, x13, x9
	umulh	x13, x13, x9
	adds	x8, x14, x8
	add	x9, x8, x9
	adcs	x12, x12, x13
	mov	x13, #-977                      // =0xfffffffffffffc2f
	adcs	x10, x10, xzr
	movk	x13, #65534, lsl #32
	adcs	x11, x11, xzr
	cset	w14, hs
	cmp	x8, x13
	cset	w13, lo
	cmn	x12, #1
	csinc	w15, w13, wzr, eq
	cmn	x10, #1
	sub	x13, x12, x13
	csinc	w16, w15, wzr, eq
	cmn	x11, #1
	cset	w17, eq
	bic	w17, w17, w16
	orr	w14, w17, w14
	cmp	w14, #0
	csel	x8, x8, x9, eq
	csinc	x12, x12, x13, eq
	sub	x9, x10, x15
	stp	x8, x12, [x0]
	sub	x8, x11, x16
	csinc	x9, x10, x9, eq
	csinc	x8, x11, x8, eq
	stp	x9, x8, [x0, #16]
	ldp	x24, x23, [sp], #48             // 16-byte Folded Reload
	.cfi_def_cfa_offset 0
	.cfi_restore w19
	.cfi_restore w20
	.cfi_restore w21
	.cfi_restore w22
	.cfi_restore w23
	.cfi_restore w24
	ret
.Lfunc_end0:
	.size	fe_mul_reduce, .Lfunc_end0-fe_mul_reduce
	.cfi_endproc
                                        // -- End function
	.ident	"Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)"
	.section	".note.GNU-stack","",@progbits
	.addrsig
