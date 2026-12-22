// Literal scalar ARMv8.0-A 121/128/128/4-bit fwd_modq7_asm (433 dynamic insns <= 500 Ir charged)
	.text
	.globl	fwd_modq7_asm                   // -- Begin function fwd_modq7_asm
	.p2align	2
fwd_modq7_asm:                          // @fwd_modq7_asm
	stp	x22, x21, [sp, #-32]!           // 16-byte Folded Spill
	stp	x20, x19, [sp, #16]             // 16-byte Folded Spill
	ldp	x13, x12, [x0]
	ldp	x8, x9, [x0, #16]
	ldp	x10, x11, [x0, #32]
	extr	x15, x8, x12, #57
	extr	x16, x9, x8, #57
	extr	x17, x10, x9, #57
	extr	x18, x11, x10, #57
	lsr	x0, x11, #57
	and	x14, x12, #0x1ffffffffffffff
	ldp	x7, x19, [x1]
	mul	x10, x15, x7
	umulh	x11, x15, x7
	mul	x4, x15, x19
	umulh	x12, x15, x19
	adds	x11, x11, x4
	mul	x4, x16, x7
	adc	x12, x12, xzr
	adds	x11, x11, x4
	umulh	x5, x16, x7
	adc	x12, x12, xzr
	mul	x4, x16, x19
	umulh	x3, x16, x19
	adds	x12, x12, x5
	adc	x3, x3, xzr
	adds	x12, x12, x4
	adc	x3, x3, xzr
	ldp	x7, x19, [x1, #16]
	mul	x4, x17, x7
	umulh	x5, x17, x7
	adds	x10, x10, x4
	adcs	x11, x11, x5
	mul	x4, x17, x19
	umulh	x5, x17, x19
	adcs	x12, x12, x5
	adc	x3, x3, xzr
	adds	x11, x11, x4
	mul	x4, x18, x7
	umulh	x5, x18, x7
	adcs	x12, x12, x5
	adc	x3, x3, xzr
	adds	x11, x11, x4
	mul	x4, x18, x19
	umulh	x5, x18, x19
	adcs	x12, x12, x4
	adc	x3, x3, x5
	ldp	x7, x19, [x1, #32]
	mul	x4, x0, x7
	umulh	x5, x0, x7
	madd	x5, x0, x19, x5
	adds	x10, x10, x4
	adcs	x11, x11, x5
	adcs	x12, x12, x13
	adc	x3, x3, x14
	ldr	x20, [x1, #48]
	neg	x4, x10
	mul	x5, x4, x20
	umulh	x6, x4, x20
	cmp	x10, #1
	adcs	x11, x11, x5
	adcs	x12, x12, x6
	adc	x3, x3, xzr
	neg	x4, x11
	mul	x5, x4, x20
	umulh	x6, x4, x20
	cmp	x11, #1
	adcs	x8, x12, x5
	adc	x9, x3, x6
	stp	x8, x9, [x2]
	add	x10, x1, #64
	ldp	x20, x21, [x10]
	mul	x12, x15, x20
	umulh	x3, x15, x20
	mul	x6, x15, x21
	umulh	x4, x15, x21
	adds	x3, x3, x6
	mul	x6, x16, x20
	adc	x4, x4, xzr
	adds	x3, x3, x6
	umulh	x7, x16, x20
	adc	x4, x4, xzr
	mul	x6, x16, x21
	umulh	x5, x16, x21
	adds	x4, x4, x7
	adc	x5, x5, xzr
	adds	x4, x4, x6
	adc	x5, x5, xzr
	ldp	x20, x21, [x10, #16]
	mul	x6, x17, x20
	umulh	x7, x17, x20
	adds	x12, x12, x6
	adcs	x3, x3, x7
	mul	x6, x17, x21
	umulh	x7, x17, x21
	adcs	x4, x4, x7
	adc	x5, x5, xzr
	adds	x3, x3, x6
	mul	x6, x18, x20
	umulh	x7, x18, x20
	adcs	x4, x4, x7
	adc	x5, x5, xzr
	adds	x3, x3, x6
	mul	x6, x18, x21
	umulh	x7, x18, x21
	adcs	x4, x4, x6
	adc	x5, x5, x7
	ldp	x20, x21, [x10, #32]
	mul	x6, x0, x20
	umulh	x7, x0, x20
	madd	x7, x0, x21, x7
	adds	x12, x12, x6
	adcs	x3, x3, x7
	adcs	x4, x4, x13
	adc	x5, x5, x14
	ldr	x22, [x10, #48]
	neg	x6, x12
	mul	x7, x6, x22
	umulh	x19, x6, x22
	cmp	x12, #1
	adcs	x3, x3, x7
	adcs	x4, x4, x19
	adc	x5, x5, xzr
	neg	x6, x3
	mul	x7, x6, x22
	umulh	x19, x6, x22
	cmp	x3, #1
	adcs	x8, x4, x7
	adc	x11, x5, x19
	add	x9, x1, #128
	stp	x8, x11, [x2, #16]
	ldp	x19, x20, [x9]
	mul	x11, x15, x19
	umulh	x12, x15, x19
	mul	x5, x15, x20
	umulh	x3, x15, x20
	adds	x12, x12, x5
	mul	x5, x16, x19
	adc	x3, x3, xzr
	adds	x12, x12, x5
	umulh	x6, x16, x19
	adc	x3, x3, xzr
	mul	x5, x16, x20
	umulh	x4, x16, x20
	adds	x3, x3, x6
	adc	x4, x4, xzr
	adds	x3, x3, x5
	adc	x4, x4, xzr
	ldp	x19, x20, [x9, #16]
	mul	x5, x17, x19
	umulh	x6, x17, x19
	adds	x11, x11, x5
	adcs	x12, x12, x6
	mul	x5, x17, x20
	umulh	x6, x17, x20
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x19
	umulh	x6, x18, x19
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x20
	umulh	x6, x18, x20
	adcs	x3, x3, x5
	adc	x4, x4, x6
	ldp	x19, x20, [x9, #32]
	mul	x5, x0, x19
	umulh	x6, x0, x19
	madd	x6, x0, x20, x6
	adds	x11, x11, x5
	adcs	x12, x12, x6
	adcs	x3, x3, x13
	adc	x4, x4, x14
	ldr	x21, [x9, #48]
	neg	x5, x11
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x11, #1
	adcs	x12, x12, x6
	adcs	x3, x3, x7
	adc	x4, x4, xzr
	neg	x5, x12
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x12, #1
	adcs	x8, x3, x6
	adc	x10, x4, x7
	add	x9, x1, #192
	stp	x8, x10, [x2, #32]
	ldp	x19, x20, [x9]
	mul	x11, x15, x19
	umulh	x12, x15, x19
	mul	x5, x15, x20
	umulh	x3, x15, x20
	adds	x12, x12, x5
	mul	x5, x16, x19
	adc	x3, x3, xzr
	adds	x12, x12, x5
	umulh	x6, x16, x19
	adc	x3, x3, xzr
	mul	x5, x16, x20
	umulh	x4, x16, x20
	adds	x3, x3, x6
	adc	x4, x4, xzr
	adds	x3, x3, x5
	adc	x4, x4, xzr
	ldp	x19, x20, [x9, #16]
	mul	x5, x17, x19
	umulh	x6, x17, x19
	adds	x11, x11, x5
	adcs	x12, x12, x6
	mul	x5, x17, x20
	umulh	x6, x17, x20
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x19
	umulh	x6, x18, x19
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x20
	umulh	x6, x18, x20
	adcs	x3, x3, x5
	adc	x4, x4, x6
	ldp	x19, x20, [x9, #32]
	mul	x5, x0, x19
	umulh	x6, x0, x19
	madd	x6, x0, x20, x6
	adds	x11, x11, x5
	adcs	x12, x12, x6
	adcs	x3, x3, x13
	adc	x4, x4, x14
	ldr	x21, [x9, #48]
	neg	x5, x11
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x11, #1
	adcs	x12, x12, x6
	adcs	x3, x3, x7
	adc	x4, x4, xzr
	neg	x5, x12
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x12, #1
	adcs	x8, x3, x6
	adc	x10, x4, x7
	add	x9, x1, #256
	stp	x8, x10, [x2, #48]
	ldp	x19, x20, [x9]
	mul	x11, x15, x19
	umulh	x12, x15, x19
	mul	x5, x15, x20
	umulh	x3, x15, x20
	adds	x12, x12, x5
	mul	x5, x16, x19
	adc	x3, x3, xzr
	adds	x12, x12, x5
	umulh	x6, x16, x19
	adc	x3, x3, xzr
	mul	x5, x16, x20
	umulh	x4, x16, x20
	adds	x3, x3, x6
	adc	x4, x4, xzr
	adds	x3, x3, x5
	adc	x4, x4, xzr
	ldp	x19, x20, [x9, #16]
	mul	x5, x17, x19
	umulh	x6, x17, x19
	adds	x11, x11, x5
	adcs	x12, x12, x6
	mul	x5, x17, x20
	umulh	x6, x17, x20
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x19
	umulh	x6, x18, x19
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x20
	umulh	x6, x18, x20
	adcs	x3, x3, x5
	adc	x4, x4, x6
	ldp	x19, x20, [x9, #32]
	mul	x5, x0, x19
	umulh	x6, x0, x19
	madd	x6, x0, x20, x6
	adds	x11, x11, x5
	adcs	x12, x12, x6
	adcs	x3, x3, x13
	adc	x4, x4, x14
	ldr	x21, [x9, #48]
	neg	x5, x11
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x11, #1
	adcs	x12, x12, x6
	adcs	x3, x3, x7
	adc	x4, x4, xzr
	neg	x5, x12
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x12, #1
	adcs	x8, x3, x6
	adc	x10, x4, x7
	add	x9, x1, #320
	stp	x8, x10, [x2, #64]
	ldp	x19, x20, [x9]
	mul	x11, x15, x19
	umulh	x12, x15, x19
	mul	x5, x15, x20
	umulh	x3, x15, x20
	adds	x12, x12, x5
	mul	x5, x16, x19
	adc	x3, x3, xzr
	adds	x12, x12, x5
	umulh	x6, x16, x19
	adc	x3, x3, xzr
	mul	x5, x16, x20
	umulh	x4, x16, x20
	adds	x3, x3, x6
	adc	x4, x4, xzr
	adds	x3, x3, x5
	adc	x4, x4, xzr
	ldp	x19, x20, [x9, #16]
	mul	x5, x17, x19
	umulh	x6, x17, x19
	adds	x11, x11, x5
	adcs	x12, x12, x6
	mul	x5, x17, x20
	umulh	x6, x17, x20
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x19
	umulh	x6, x18, x19
	adcs	x3, x3, x6
	adc	x4, x4, xzr
	adds	x12, x12, x5
	mul	x5, x18, x20
	umulh	x6, x18, x20
	adcs	x3, x3, x5
	adc	x4, x4, x6
	ldp	x19, x20, [x9, #32]
	mul	x5, x0, x19
	umulh	x6, x0, x19
	madd	x6, x0, x20, x6
	adds	x11, x11, x5
	adcs	x12, x12, x6
	adcs	x3, x3, x13
	adc	x4, x4, x14
	ldr	x21, [x9, #48]
	neg	x5, x11
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x11, #1
	adcs	x12, x12, x6
	adcs	x3, x3, x7
	adc	x4, x4, xzr
	neg	x5, x12
	mul	x6, x5, x21
	umulh	x7, x5, x21
	cmp	x12, #1
	adcs	x8, x3, x6
	adc	x10, x4, x7
	add	x9, x1, #384
	stp	x8, x10, [x2, #80]
	ldp	x7, x19, [x9]
	mul	x11, x15, x7
	umulh	x12, x15, x7
	mul	x4, x15, x19
	umulh	x1, x15, x19
	adds	x12, x12, x4
	mul	x4, x16, x7
	adc	x1, x1, xzr
	adds	x12, x12, x4
	umulh	x5, x16, x7
	adc	x1, x1, xzr
	mul	x4, x16, x19
	umulh	x3, x16, x19
	adds	x1, x1, x5
	adc	x3, x3, xzr
	adds	x1, x1, x4
	adc	x3, x3, xzr
	ldp	x7, x19, [x9, #16]
	mul	x4, x17, x7
	umulh	x5, x17, x7
	adds	x11, x11, x4
	adcs	x12, x12, x5
	mul	x4, x17, x19
	umulh	x5, x17, x19
	adcs	x1, x1, x5
	adc	x3, x3, xzr
	adds	x12, x12, x4
	mul	x4, x18, x7
	umulh	x5, x18, x7
	adcs	x1, x1, x5
	adc	x3, x3, xzr
	adds	x12, x12, x4
	mul	x4, x18, x19
	umulh	x5, x18, x19
	adcs	x1, x1, x4
	adc	x3, x3, x5
	ldp	x7, x19, [x9, #32]
	mul	x4, x0, x7
	umulh	x5, x0, x7
	madd	x5, x0, x19, x5
	adds	x11, x11, x4
	adcs	x12, x12, x5
	adcs	x1, x1, x13
	adc	x3, x3, x14
	ldr	x20, [x9, #48]
	neg	x4, x11
	mul	x5, x4, x20
	umulh	x6, x4, x20
	cmp	x11, #1
	adcs	x12, x12, x5
	adcs	x1, x1, x6
	adc	x3, x3, xzr
	neg	x4, x12
	mul	x5, x4, x20
	umulh	x6, x4, x20
	cmp	x12, #1
	adcs	x8, x1, x5
	adc	x10, x3, x6
	ldp	x20, x19, [sp, #16]             // 16-byte Folded Reload
	stp	x8, x10, [x2, #96]
	ldp	x22, x21, [sp], #32             // 16-byte Folded Reload
	ret
