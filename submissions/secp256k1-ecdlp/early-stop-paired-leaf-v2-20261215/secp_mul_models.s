	.file	"secp_mul_models.c"
	.text
	.globl	fe_montmul_sparse               // -- Begin function fe_montmul_sparse
	.p2align	2
	.type	fe_montmul_sparse,@function
fe_montmul_sparse:                      // @fe_montmul_sparse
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
	ldp	x15, x17, [x2]
	mov	x9, #13617                      // =0x3531
	ldp	x10, x8, [x1]
	movk	x9, #53797, lsl #16
	movk	x9, #2333, lsl #32
	ldp	x14, x12, [x1, #16]
	movk	x9, #55352, lsl #48
	mov	x13, #-977                      // =0xfffffffffffffc2f
	mov	x11, #-1                        // =0xffffffffffffffff
	mul	x16, x15, x10
	movk	x13, #65534, lsl #32
	umulh	x18, x15, x10
	mul	x4, x8, x15
	mul	x5, x16, x9
	umulh	x3, x8, x15
	adds	x18, x4, x18
	mul	x6, x14, x15
	umulh	x1, x14, x15
	cinc	x3, x3, hs
	mul	x7, x12, x15
	adds	x3, x6, x3
	mul	x20, x5, x13
	cinc	x1, x1, hs
	umulh	x19, x5, x13
	adds	x4, x7, x1
	mneg	x21, x16, x9
	cmn	x20, x16
	umulh	x5, x5, x11
	cinc	x16, x19, hs
	umulh	x15, x12, x15
	adds	x18, x21, x18
	mul	x22, x17, x10
	cinc	x20, x5, hs
	adds	x18, x18, x16
	cinc	x16, x20, hs
	adds	x3, x3, x21
	umulh	x6, x17, x10
	cinc	x23, x5, hs
	adds	x3, x3, x16
	cinc	x16, x23, hs
	adds	x4, x4, x21
	mul	x20, x8, x17
	cinc	x5, x5, hs
	adds	x23, x4, x16
	cinc	x16, x5, hs
	cmn	x7, x1
	umulh	x19, x8, x17
	adc	x16, x16, x15
	adds	x15, x22, x18
	mul	x18, x15, x9
	mul	x24, x14, x17
	umulh	x21, x14, x17
	mul	x7, x12, x17
	umulh	x4, x12, x17
	cinc	x17, x6, hs
	adds	x3, x20, x3
	cinc	x19, x19, hs
	adds	x6, x3, x17
	mul	x5, x18, x13
	cinc	x17, x19, hs
	adds	x20, x24, x23
	cinc	x21, x21, hs
	adds	x20, x20, x17
	umulh	x1, x18, x13
	cinc	x21, x21, hs
	adds	x16, x7, x16
	cinc	x4, x4, hs
	adds	x7, x16, x21
	mneg	x3, x15, x9
	ldp	x19, x17, [x2, #16]
	cmn	x5, x15
	umulh	x18, x18, x11
	cinc	x15, x1, hs
	mul	x22, x19, x10
	adds	x1, x3, x6
	umulh	x2, x19, x10
	cinc	x6, x18, hs
	adds	x15, x1, x15
	cinc	x1, x6, hs
	adds	x6, x20, x3
	mul	x20, x8, x19
	cinc	x23, x18, hs
	adds	x1, x6, x1
	cinc	x6, x23, hs
	adds	x3, x7, x3
	umulh	x5, x8, x19
	cinc	x18, x18, hs
	adds	x3, x3, x6
	cinc	x18, x18, hs
	cmn	x16, x21
	mul	x16, x14, x19
	adc	x18, x18, x4
	adds	x15, x22, x15
	mul	x4, x15, x9
	cinc	x2, x2, hs
	adds	x1, x20, x1
	cinc	x5, x5, hs
	adds	x1, x1, x2
	umulh	x7, x14, x19
	cinc	x5, x5, hs
	adds	x16, x16, x3
	umulh	x6, x12, x19
	mul	x19, x12, x19
	cinc	x3, x7, hs
	adds	x16, x16, x5
	mul	x22, x4, x13
	cinc	x3, x3, hs
	umulh	x21, x4, x13
	adds	x18, x19, x18
	mneg	x2, x15, x9
	cinc	x6, x6, hs
	adds	x7, x18, x3
	cmn	x22, x15
	umulh	x4, x4, x11
	cinc	x15, x21, hs
	ldp	x22, x21, [sp, #16]             // 16-byte Folded Reload
	umulh	x5, x17, x10
	adds	x1, x2, x1
	mul	x10, x17, x10
	cinc	x20, x4, hs
	adds	x15, x1, x15
	cinc	x1, x20, hs
	adds	x16, x16, x2
	umulh	x19, x8, x17
	cinc	x20, x4, hs
	adds	x16, x16, x1
	cinc	x1, x20, hs
	adds	x2, x7, x2
	mul	x8, x8, x17
	cinc	x4, x4, hs
	adds	x1, x2, x1
	cinc	x2, x4, hs
	cmn	x18, x3
	umulh	x7, x14, x17
	adc	x18, x2, x6
	adds	x10, x10, x15
	mul	x15, x10, x9
	cinc	x3, x5, hs
	adds	x8, x8, x16
	mul	x14, x14, x17
	cinc	x16, x19, hs
	adds	x8, x8, x3
	cinc	x16, x16, hs
	ldp	x20, x19, [sp, #32]             // 16-byte Folded Reload
	umulh	x2, x12, x17
	mul	x12, x12, x17
	adds	x14, x14, x1
	umulh	x17, x15, x13
	cinc	x1, x7, hs
	adds	x14, x14, x16
	mul	x13, x15, x13
	mneg	x9, x10, x9
	umulh	x11, x15, x11
	cinc	x15, x1, hs
	adds	x12, x12, x18
	cinc	x16, x2, hs
	adds	x18, x12, x15
	cmn	x13, x10
	cinc	x10, x17, hs
	adds	x8, x9, x8
	cinc	x13, x11, hs
	adds	x8, x8, x10
	cinc	x10, x13, hs
	adds	x13, x14, x9
	cinc	x14, x11, hs
	adds	x10, x13, x10
	cinc	x13, x14, hs
	adds	x9, x18, x9
	stp	x8, x10, [x0]
	cinc	x11, x11, hs
	adds	x9, x9, x13
	cinc	x8, x11, hs
	cmn	x12, x15
	adc	x8, x8, x16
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
	.size	fe_montmul_sparse, .Lfunc_end0-fe_montmul_sparse
	.cfi_endproc
                                        // -- End function
	.globl	fe_mul_reduce                   // -- Begin function fe_mul_reduce
	.p2align	2
	.type	fe_mul_reduce,@function
fe_mul_reduce:                          // @fe_mul_reduce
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
	ldp	x15, x16, [x1]
	mov	x8, #977                        // =0x3d1
	ldp	x12, x11, [x2]
	movk	x8, #1, lsl #32
	ldp	x13, x10, [x2, #16]
	umulh	x14, x12, x15
	mul	x5, x11, x15
	umulh	x3, x11, x15
	mul	x7, x13, x15
	adds	x14, x14, x5
	umulh	x6, x13, x15
	cinc	x3, x3, hs
	mul	x19, x10, x15
	adds	x3, x3, x7
	umulh	x2, x10, x15
	cinc	x6, x6, hs
	mul	x20, x12, x16
	adds	x6, x6, x19
	umulh	x17, x12, x16
	cinc	x2, x2, hs
	mul	x4, x11, x16
	adds	x14, x14, x20
	mul	x9, x12, x15
	cinc	x17, x17, hs
	umulh	x15, x11, x16
	adds	x17, x17, x3
	cset	w20, hs
	adds	x17, x17, x4
	mul	x21, x13, x16
	umulh	x18, x13, x16
	adc	x15, x20, x15
	umulh	x22, x10, x16
	adds	x15, x15, x6
	cset	w6, hs
	adds	x20, x15, x21
	mul	x23, x10, x16
	ldp	x24, x16, [x1, #16]
	adc	x15, x6, x18
	adds	x15, x15, x2
	mul	x25, x12, x24
	cset	w2, hs
	umulh	x1, x12, x24
	adds	x6, x15, x23
	adc	x2, x2, x22
	mul	x7, x11, x24
	adds	x15, x17, x25
	umulh	x5, x11, x24
	cinc	x17, x1, hs
	mul	x3, x13, x24
	adds	x17, x17, x20
	cset	w20, hs
	adds	x17, x17, x7
	umulh	x19, x13, x24
	adc	x5, x20, x5
	mul	x21, x10, x24
	adds	x5, x5, x6
	cset	w6, hs
	adds	x3, x5, x3
	umulh	x4, x10, x24
	adc	x6, x6, x19
	umulh	x18, x12, x16
	adds	x2, x6, x2
	cset	w6, hs
	adds	x2, x2, x21
	mul	x12, x12, x16
	adc	x4, x6, x4
	umulh	x1, x11, x16
	mul	x11, x11, x16
	adds	x12, x17, x12
	umulh	x5, x13, x16
	cinc	x18, x18, hs
	adds	x18, x18, x3
	mul	x13, x13, x16
	umulh	x17, x10, x16
	mul	x10, x10, x16
	cset	w16, hs
	adds	x11, x18, x11
	adc	x16, x16, x1
	umulh	x18, x11, x8
	adds	x16, x16, x2
	cset	w1, hs
	adds	x13, x16, x13
	mul	x11, x11, x8
	adc	x1, x1, x5
	adds	x1, x1, x4
	umulh	x16, x13, x8
	cset	w2, hs
	adds	x10, x1, x10
	adc	x17, x2, x17
	mul	x13, x13, x8
	adds	x2, x9, x11
	umulh	x1, x10, x8
	adcs	x9, x14, x18
	cset	w11, hs
	mul	x10, x10, x8
	adds	x9, x9, x13
	mul	x13, x17, x8
	adc	x11, x11, x16
	adds	x11, x11, x15
	umulh	x14, x17, x8
	cset	w15, hs
	adds	x11, x11, x10
	adc	x10, x15, x1
	adds	x10, x10, x12
	cset	w12, hs
	adds	x10, x10, x13
	adc	x12, x12, x14
	mul	x13, x12, x8
	umulh	x12, x12, x8
	adds	x8, x13, x2
	cinc	x12, x12, hs
	cbz	x12, .LBB1_4
// %bb.1:
	adds	x9, x12, x9
	b.lo	.LBB1_4
// %bb.2:
	cmn	x11, #1
	add	x11, x11, #1
	b.ne	.LBB1_4
// %bb.3:
	add	x10, x10, #1
.LBB1_4:
	ldp	x20, x19, [sp, #48]             // 16-byte Folded Reload
	stp	x8, x9, [x0]
	ldp	x22, x21, [sp, #32]             // 16-byte Folded Reload
	stp	x11, x10, [x0, #16]
	ldp	x24, x23, [sp, #16]             // 16-byte Folded Reload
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
.Lfunc_end1:
	.size	fe_mul_reduce, .Lfunc_end1-fe_mul_reduce
	.cfi_endproc
                                        // -- End function
	.ident	"Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)"
	.section	".note.GNU-stack","",@progbits
	.addrsig
