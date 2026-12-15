	.file	"mont_sparse_fixed.c"
	.text
	.globl	fe_montmul_sparse               // -- Begin function fe_montmul_sparse
	.p2align	2
	.type	fe_montmul_sparse,@function
fe_montmul_sparse:                      // @fe_montmul_sparse
	.cfi_startproc
// %bb.0:
	stp	x20, x19, [sp, #-16]!           // 16-byte Folded Spill
	.cfi_def_cfa_offset 16
	.cfi_offset w19, -8
	.cfi_offset w20, -16
	ldp	x9, x17, [x2]
	ldp	x10, x8, [x1]
	ldp	x12, x11, [x1, #16]
	umulh	x13, x10, x9
	mul	x16, x8, x9
	umulh	x15, x8, x9
	mul	x1, x12, x9
	adds	x16, x16, x13
	mul	x14, x10, x9
	cinc	x13, x15, hs
	umulh	x18, x12, x9
	adds	x15, x13, x1
	mul	x4, x11, x9
	lsr	x7, x14, #32
	umulh	x3, x11, x9
	mov	x9, #-4294967295                // =0xffffffff00000001
	cinc	x13, x18, hs
	lsl	x18, x14, #32
	umulh	x5, x14, x9
	adds	x4, x13, x4
	sub	x14, x14, x18
	mul	x1, x17, x10
	cinc	x13, x3, hs
	adds	x3, x16, x18
	adcs	x18, x15, x7
	umulh	x6, x17, x10
	adcs	x14, x14, xzr
	mul	x7, x17, x8
	cinc	x15, x5, hs
	adds	x4, x14, x4
	cinc	x15, x15, hs
	umulh	x19, x17, x8
	adds	x16, x13, x15
	adds	x14, x3, x1
	mul	x5, x17, x12
	cinc	x1, x6, hs
	adds	x18, x18, x7
	umulh	x20, x17, x12
	cinc	x3, x19, hs
	adds	x18, x18, x1
	mul	x6, x17, x11
	cinc	x1, x3, hs
	adds	x3, x4, x5
	umulh	x4, x17, x11
	cinc	x17, x20, hs
	adds	x1, x3, x1
	cinc	x17, x17, hs
	umulh	x5, x14, x9
	adds	x6, x17, x6
	ldp	x3, x17, [x2, #16]
	cinc	x4, x4, hs
	adds	x16, x6, x16
	lsl	x6, x14, #32
	cinc	x4, x4, hs
	cmn	x13, x15
	lsr	x13, x14, #32
	cinc	x15, x4, hs
	adds	x18, x18, x6
	mul	x7, x3, x10
	sub	x14, x14, x6
	adcs	x13, x1, x13
	umulh	x2, x3, x10
	adcs	x14, x14, xzr
	cinc	x5, x5, hs
	adds	x14, x14, x16
	mul	x1, x3, x8
	cinc	x16, x5, hs
	adds	x6, x15, x16
	umulh	x4, x3, x8
	adds	x18, x18, x7
	cinc	x2, x2, hs
	mul	x7, x3, x12
	adds	x1, x2, x1
	umulh	x5, x3, x12
	cinc	x4, x4, hs
	adds	x13, x1, x13
	mul	x2, x3, x11
	cinc	x1, x4, hs
	adds	x1, x1, x7
	umulh	x3, x3, x11
	cinc	x4, x5, hs
	adds	x14, x1, x14
	lsl	x5, x18, #32
	cinc	x4, x4, hs
	umulh	x1, x18, x9
	adds	x2, x4, x2
	umulh	x4, x17, x10
	cinc	x3, x3, hs
	adds	x2, x2, x6
	cinc	x3, x3, hs
	cmn	x15, x16
	lsr	x15, x18, #32
	cinc	x16, x3, hs
	adds	x13, x13, x5
	mul	x10, x17, x10
	sub	x18, x18, x5
	adcs	x14, x14, x15
	adcs	x15, x18, xzr
	umulh	x3, x17, x8
	cinc	x18, x1, hs
	adds	x15, x15, x2
	mul	x8, x17, x8
	cinc	x18, x18, hs
	adds	x2, x16, x18
	umulh	x1, x17, x12
	adds	x10, x13, x10
	cinc	x13, x4, hs
	mul	x12, x17, x12
	adds	x8, x13, x8
	mul	x13, x17, x11
	cinc	x3, x3, hs
	adds	x8, x8, x14
	cinc	x14, x3, hs
	umulh	x11, x17, x11
	mov	w17, #-2                        // =0xfffffffe
	adds	x12, x14, x12
	cinc	x14, x1, hs
	adds	x12, x12, x15
	umulh	x9, x10, x9
	cinc	x14, x14, hs
	lsr	x15, x10, #32
	adds	x13, x14, x13
	lsl	x14, x10, #32
	cinc	x11, x11, hs
	adds	x13, x13, x2
	cinc	x11, x11, hs
	cmn	x16, x18
	sub	x10, x10, x14
	cinc	x11, x11, hs
	adds	x8, x8, x14
	mov	w14, #-1                        // =0xffffffff
	adcs	x12, x12, x15
	mov	x15, #4294967296                // =0x100000000
	adcs	x10, x10, xzr
	cinc	x9, x9, hs
	adds	x10, x10, x13
	cinc	x9, x9, hs
	adds	x9, x11, x9
	cset	w11, hs
	adds	x13, x8, #1
	csel	x15, x14, x15, hs
	subs	x15, x12, x15
	cset	w16, lo
	subs	x16, x10, x16
	csel	x14, x17, x14, lo
	adds	x14, x9, x14
	csinc	w11, w11, wzr, lo
	cmp	w11, #0
	csel	x8, x13, x8, ne
	csel	x11, x15, x12, ne
	csel	x9, x14, x9, ne
	stp	x8, x11, [x0]
	csel	x8, x16, x10, ne
	stp	x8, x9, [x0, #16]
	ldp	x20, x19, [sp], #16             // 16-byte Folded Reload
	.cfi_def_cfa_offset 0
	.cfi_restore w19
	.cfi_restore w20
	ret
.Lfunc_end0:
	.size	fe_montmul_sparse, .Lfunc_end0-fe_montmul_sparse
	.cfi_endproc
                                        // -- End function
	.ident	"Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)"
	.section	".note.GNU-stack","",@progbits
	.addrsig
