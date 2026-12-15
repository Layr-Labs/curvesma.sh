	.file	"mont_sparse.c"
	.text
	.globl	fe_montmul_sparse               // -- Begin function fe_montmul_sparse
	.p2align	2
	.type	fe_montmul_sparse,@function
fe_montmul_sparse:                      // @fe_montmul_sparse
	.cfi_startproc
// %bb.0:
	str	x25, [sp, #-64]!                // 8-byte Folded Spill
	.cfi_def_cfa_offset 64
	stp	x24, x23, [sp, #16]             // 16-byte Folded Spill
	stp	x22, x21, [sp, #32]             // 16-byte Folded Spill
	stp	x20, x19, [sp, #48]             // 16-byte Folded Spill
	.cfi_offset w19, -8
	.cfi_offset w20, -16
	.cfi_offset w21, -24
	.cfi_offset w22, -32
	.cfi_offset w23, -40
	.cfi_offset w24, -48
	.cfi_offset w25, -64
	ldp	x8, x17, [x2]
	ldp	x11, x9, [x1]
	ldp	x12, x10, [x1, #16]
	umulh	x16, x11, x8
	mul	x4, x9, x8
	mul	x18, x11, x8
	umulh	x3, x9, x8
	adds	x4, x4, x16
	mul	x5, x12, x8
	lsl	x22, x18, #32
	lsr	x23, x18, #32
	umulh	x1, x12, x8
	cinc	x3, x3, hs
	umulh	x6, x10, x8
	adds	x5, x5, x3
	mul	x7, x10, x8
	cinc	x24, x1, hs
	adds	x25, x4, x22
	sub	x1, x18, x22
	mneg	x19, x11, x8
	mov	x8, #-4294967295                // =0xffffffff00000001
	adcs	x5, x5, x23
	adcs	x4, x1, xzr
	umulh	x20, x18, x8
	mul	x21, x11, x17
	umulh	x13, x11, x17
	adc	x19, x20, x19
	adds	x7, x7, x24
	mul	x15, x9, x17
	adc	x18, x18, x6
	adds	x20, x4, x7
	adc	x6, x18, x19
	adds	x18, x21, x25
	umulh	x14, x9, x17
	cinc	x13, x13, hs
	mul	x3, x12, x17
	adds	x15, x15, x5
	umulh	x16, x12, x17
	cinc	x14, x14, hs
	adds	x13, x15, x13
	mul	x4, x10, x17
	cinc	x14, x14, hs
	adds	x15, x3, x20
	umulh	x1, x10, x17
	ldp	x19, x17, [x2, #16]
	cinc	x16, x16, hs
	adds	x14, x15, x14
	lsl	x15, x18, #32
	umulh	x7, x18, x8
	cinc	x16, x16, hs
	adds	x4, x4, x6
	lsr	x6, x18, #32
	mul	x21, x11, x19
	cinc	x1, x1, hs
	adds	x13, x13, x15
	sub	x15, x18, x15
	umulh	x2, x11, x19
	adcs	x14, x14, x6
	neg	x6, x18
	adcs	x15, x15, xzr
	mul	x3, x9, x19
	adc	x6, x7, x6
	adds	x16, x4, x16
	adc	x18, x18, x1
	adds	x15, x15, x16
	umulh	x5, x9, x19
	adc	x18, x18, x6
	adds	x13, x21, x13
	cinc	x2, x2, hs
	neg	x7, x13
	mul	x22, x12, x19
	adds	x14, x3, x14
	umulh	x20, x12, x19
	cinc	x3, x5, hs
	adds	x14, x14, x2
	lsl	x5, x13, #32
	mul	x16, x10, x19
	cinc	x2, x3, hs
	adds	x15, x22, x15
	ldp	x22, x21, [sp, #32]             // 16-byte Folded Reload
	umulh	x23, x10, x19
	cinc	x3, x20, hs
	adds	x15, x15, x2
	umulh	x1, x13, x8
	cinc	x3, x3, hs
	adds	x16, x16, x18
	lsr	x18, x13, #32
	umulh	x4, x11, x17
	ldp	x20, x19, [sp, #48]             // 16-byte Folded Reload
	cinc	x6, x23, hs
	adds	x14, x14, x5
	sub	x5, x13, x5
	mul	x11, x11, x17
	adcs	x15, x15, x18
	adcs	x5, x5, xzr
	ldp	x24, x23, [sp, #16]             // 16-byte Folded Reload
	umulh	x2, x9, x17
	adc	x1, x1, x7
	adds	x16, x16, x3
	adc	x13, x13, x6
	adds	x16, x5, x16
	mul	x9, x9, x17
	adc	x13, x13, x1
	adds	x11, x11, x14
	umulh	x18, x12, x17
	cinc	x1, x4, hs
	mul	x12, x12, x17
	adds	x9, x9, x15
	mul	x14, x10, x17
	cinc	x15, x2, hs
	adds	x9, x9, x1
	cinc	x15, x15, hs
	umulh	x10, x10, x17
	adds	x12, x12, x16
	cinc	x16, x18, hs
	adds	x12, x12, x15
	lsl	x15, x11, #32
	umulh	x8, x11, x8
	cinc	x16, x16, hs
	adds	x13, x14, x13
	lsr	x14, x11, #32
	cinc	x10, x10, hs
	adds	x9, x9, x15
	sub	x15, x11, x15
	adcs	x12, x12, x14
	neg	x14, x11
	adcs	x15, x15, xzr
	stp	x9, x12, [x0]
	adc	x8, x8, x14
	adds	x13, x13, x16
	adc	x9, x11, x10
	adds	x10, x15, x13
	adc	x8, x9, x8
	stp	x10, x8, [x0, #16]
	ldr	x25, [sp], #64                  // 8-byte Folded Reload
	.cfi_def_cfa_offset 0
	.cfi_restore w19
	.cfi_restore w20
	.cfi_restore w21
	.cfi_restore w22
	.cfi_restore w23
	.cfi_restore w24
	.cfi_restore w25
	ret
.Lfunc_end0:
	.size	fe_montmul_sparse, .Lfunc_end0-fe_montmul_sparse
	.cfi_endproc
                                        // -- End function
	.ident	"Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)"
	.section	".note.GNU-stack","",@progbits
	.addrsig
