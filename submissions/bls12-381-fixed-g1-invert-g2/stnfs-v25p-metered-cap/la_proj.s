// la_proj.s: Block Wiedemann projection dot product, AArch64 (hand-written, general registers only).
// proj_mac(acc[9], x, v, count): acc += sum_t x[t] * v[t] as an exact 576-bit integer;
// x[t], v[t] are 4-limb (256-bit) little-endian integers < r. One Barrett reduction mod r per
// finished dot product (outside this loop). 576 bits hold 2^64 products of two 255-bit values.
// x0 = acc, x1 = x stream, x2 = v stream, x3 = count (>= 1; copied to x27, the loop counter).
	.text
	.globl	proj_mac
	.p2align	2
proj_mac:
	stp	x19, x20, [sp, #-80]!
	stp	x21, x22, [sp, #16]
	stp	x23, x24, [sp, #32]
	stp	x25, x26, [sp, #48]
	str	x27, [sp, #64]
	mov	x27, x3
	ldp	x17, x19, [x0]
	ldp	x20, x21, [x0, #16]
	ldp	x22, x23, [x0, #32]
	ldp	x24, x25, [x0, #48]
	ldr	x26, [x0, #64]
.Lloop:
	ldp	x3, x4, [x1], #16
	ldp	x5, x6, [x1], #16
	ldp	x7, x8, [x2], #16
	ldp	x9, x10, [x2], #16
	mul	x11, x3, x7
	umulh	x12, x3, x7
	mul	x16, x3, x8
	adds	x12, x12, x16
	umulh	x13, x3, x8
	mul	x16, x3, x9
	adcs	x13, x13, x16
	umulh	x14, x3, x9
	mul	x16, x3, x10
	adcs	x14, x14, x16
	umulh	x15, x3, x10
	adc	x15, x15, xzr
	adds	x17, x17, x11
	adcs	x19, x19, x12
	adcs	x20, x20, x13
	adcs	x21, x21, x14
	adcs	x22, x22, x15
	adcs	x23, x23, xzr
	adcs	x24, x24, xzr
	adcs	x25, x25, xzr
	adc	x26, x26, xzr
	mul	x11, x4, x7
	umulh	x12, x4, x7
	mul	x16, x4, x8
	adds	x12, x12, x16
	umulh	x13, x4, x8
	mul	x16, x4, x9
	adcs	x13, x13, x16
	umulh	x14, x4, x9
	mul	x16, x4, x10
	adcs	x14, x14, x16
	umulh	x15, x4, x10
	adc	x15, x15, xzr
	adds	x19, x19, x11
	adcs	x20, x20, x12
	adcs	x21, x21, x13
	adcs	x22, x22, x14
	adcs	x23, x23, x15
	adcs	x24, x24, xzr
	adcs	x25, x25, xzr
	adc	x26, x26, xzr
	mul	x11, x5, x7
	umulh	x12, x5, x7
	mul	x16, x5, x8
	adds	x12, x12, x16
	umulh	x13, x5, x8
	mul	x16, x5, x9
	adcs	x13, x13, x16
	umulh	x14, x5, x9
	mul	x16, x5, x10
	adcs	x14, x14, x16
	umulh	x15, x5, x10
	adc	x15, x15, xzr
	adds	x20, x20, x11
	adcs	x21, x21, x12
	adcs	x22, x22, x13
	adcs	x23, x23, x14
	adcs	x24, x24, x15
	adcs	x25, x25, xzr
	adc	x26, x26, xzr
	mul	x11, x6, x7
	umulh	x12, x6, x7
	mul	x16, x6, x8
	adds	x12, x12, x16
	umulh	x13, x6, x8
	mul	x16, x6, x9
	adcs	x13, x13, x16
	umulh	x14, x6, x9
	mul	x16, x6, x10
	adcs	x14, x14, x16
	umulh	x15, x6, x10
	adc	x15, x15, xzr
	adds	x21, x21, x11
	adcs	x22, x22, x12
	adcs	x23, x23, x13
	adcs	x24, x24, x14
	adcs	x25, x25, x15
	adc	x26, x26, xzr
	subs	x27, x27, #1
	b.ne	.Lloop
.Ldone:
	stp	x17, x19, [x0]
	stp	x20, x21, [x0, #16]
	stp	x22, x23, [x0, #32]
	stp	x24, x25, [x0, #48]
	str	x26, [x0, #64]
	ldr	x27, [sp, #64]
	ldp	x25, x26, [sp, #48]
	ldp	x23, x24, [sp, #32]
	ldp	x21, x22, [sp, #16]
	ldp	x19, x20, [sp], #80
	ret
