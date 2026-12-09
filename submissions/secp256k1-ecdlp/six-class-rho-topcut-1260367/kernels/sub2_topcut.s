	.text
	.p2align 2
	.globl t_sub2_topcut
	.type t_sub2_topcut, %function
t_sub2_topcut:
	stp x19, x20, [sp, #-96]!
	stp x21, x22, [sp, #16]
	stp x23, x24, [sp, #32]
	stp x25, x26, [sp, #48]
	stp x27, x28, [sp, #64]
	stp x29, x30, [sp, #80]
	mov x4, #977
	movk x4, #1, lsl #32
	ldp x5, x6, [x1, #0]
	ldp x7, x8, [x1, #16]
	ldp x9, x10, [x2, #0]
	ldp x11, x12, [x2, #16]
	ldp x13, x14, [x3, #0]
	ldp x15, x16, [x3, #16]
	subs x5, x5, x9
	sbcs x6, x6, x10
	sbcs x7, x7, x11
	sbcs x8, x8, x12
	csel x18, x4, xzr, lo
	subs x5, x5, x13
	sbcs x6, x6, x14
	sbcs x7, x7, x15
	sbcs x8, x8, x16
	csel x16, x4, xzr, lo
	add x18, x18, x16
	subs x5, x5, x18
	sbcs x6, x6, xzr
	sbcs x7, x7, xzr
	stp x5, x6, [x0, #0]
	stp x7, x8, [x0, #16]
	ldp x29, x30, [sp, #80]
	ldp x27, x28, [sp, #64]
	ldp x25, x26, [sp, #48]
	ldp x23, x24, [sp, #32]
	ldp x21, x22, [sp, #16]
	ldp x19, x20, [sp], #96
	ret
