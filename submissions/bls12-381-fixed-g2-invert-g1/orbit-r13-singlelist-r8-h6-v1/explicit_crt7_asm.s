// Literal scalar ARMv8.0-A direct preweighted [0,7q)^7 explicit_crt7_fast_asm (514 dynamic insns <= 580 Ir charged)
	.text
	.globl	explicit_crt7_fast_asm          // -- Begin function explicit_crt7_fast_asm
	.p2align	2
explicit_crt7_fast_asm:                 // @explicit_crt7_fast_asm
	sub	sp, sp, #176
	stp	x29, x30, [sp, #80]             // 16-byte Folded Spill
	stp	x28, x27, [sp, #96]             // 16-byte Folded Spill
	stp	x26, x25, [sp, #112]            // 16-byte Folded Spill
	stp	x24, x23, [sp, #128]            // 16-byte Folded Spill
	stp	x22, x21, [sp, #144]            // 16-byte Folded Spill
	stp	x20, x19, [sp, #160]            // 16-byte Folded Spill
	ldp	x17, x15, [x0]
	mov	x8, xzr
	ldp	x16, x14, [x0, #16]
	mov	x25, xzr
	ldp	x13, x19, [x0, #64]
	add	x26, x1, #48
	ldp	x12, x21, [x0, #80]
	stp	x5, x3, [sp, #56]               // 16-byte Folded Spill
	stp	x16, x17, [sp, #40]             // 16-byte Folded Spill
	add	x7, x15, x14
	ldp	x17, x18, [x0, #32]
	str	x4, [sp, #72]                   // 8-byte Folded Spill
	ldp	x16, x6, [x0, #48]
	add	x22, x19, x21
	ldp	x5, x9, [x0, #96]
	stp	x12, x13, [sp, #8]              // 16-byte Folded Spill
	ldr	x13, [sp, #48]                  // 8-byte Folded Reload
	add	x20, x18, x6
	stp	x16, x17, [sp, #24]             // 16-byte Folded Spill
	add	x7, x7, x20
	add	x20, x22, x9
	mov	x0, x9
	add	x7, x7, x20
	mov	x20, #36028797018963968         // =0x80000000000000
	add	x7, x7, x20
	mov	w20, #48                        // =0x30
	lsr	x7, x7, #58
	umaddl	x2, w7, w20, x2
	ldp	x7, x20, [x2]
	ldp	x22, x23, [x2, #16]
	ldp	x24, x2, [x2, #32]
	ldp	x27, x28, [x1]
	ldp	x29, x30, [x1, #16]
	ldp	x16, x4, [x1, #32]
	mul	x3, x13, x27
	mul	x17, x13, x28
	mul	x9, x13, x29
	mul	x10, x13, x30
	mul	x11, x13, x16
	mul	x12, x13, x4
	adds	x7, x7, x3
	adcs	x20, x20, x17
	adcs	x22, x22, x9
	adcs	x23, x23, x10
	adcs	x24, x24, x11
	adcs	x2, x2, x12
	adc	x8, x8, xzr
	umulh	x3, x13, x27
	umulh	x17, x13, x28
	umulh	x9, x13, x29
	umulh	x10, x13, x30
	umulh	x11, x13, x16
	umulh	x12, x13, x4
	adds	x20, x20, x3
	adcs	x22, x22, x17
	adcs	x23, x23, x9
	adcs	x24, x24, x10
	adcs	x2, x2, x11
	adcs	x8, x8, x12
	adc	x25, x25, xzr
	mul	x3, x15, x27
	mul	x17, x15, x28
	mul	x9, x15, x29
	mul	x10, x15, x30
	mul	x11, x15, x16
	mul	x12, x15, x4
	adds	x20, x20, x3
	adcs	x22, x22, x17
	adcs	x23, x23, x9
	adcs	x24, x24, x10
	adcs	x2, x2, x11
	adcs	x8, x8, x12
	adc	x25, x25, xzr
	umulh	x3, x15, x27
	umulh	x17, x15, x28
	umulh	x9, x15, x29
	umulh	x10, x15, x30
	umulh	x11, x15, x16
	umulh	x12, x15, x4
	adds	x22, x22, x3
	adcs	x23, x23, x17
	adcs	x24, x24, x9
	adcs	x2, x2, x10
	adcs	x8, x8, x11
	adc	x25, x25, x12
	ldr	x13, [sp, #40]                  // 8-byte Folded Reload
	ldp	x10, x11, [x26]
	ldp	x12, x15, [x26, #16]
	ldp	x16, x17, [x26, #32]
	mul	x3, x13, x10
	mul	x4, x13, x11
	mul	x27, x13, x12
	mul	x28, x13, x15
	mul	x29, x13, x16
	mul	x30, x13, x17
	adds	x7, x7, x3
	adcs	x20, x20, x4
	adcs	x22, x22, x27
	adcs	x23, x23, x28
	adcs	x24, x24, x29
	adcs	x2, x2, x30
	adcs	x8, x8, xzr
	adc	x25, x25, xzr
	umulh	x3, x13, x10
	umulh	x4, x13, x11
	umulh	x27, x13, x12
	umulh	x28, x13, x15
	umulh	x29, x13, x16
	umulh	x30, x13, x17
	adds	x20, x20, x3
	adcs	x22, x22, x4
	adcs	x23, x23, x27
	adcs	x24, x24, x28
	adcs	x2, x2, x29
	adcs	x8, x8, x30
	adc	x25, x25, xzr
	mul	x3, x14, x10
	mul	x4, x14, x11
	mul	x27, x14, x12
	mul	x28, x14, x15
	mul	x29, x14, x16
	mul	x30, x14, x17
	adds	x20, x20, x3
	adcs	x22, x22, x4
	adcs	x23, x23, x27
	adcs	x24, x24, x28
	adcs	x2, x2, x29
	adcs	x8, x8, x30
	adc	x25, x25, xzr
	umulh	x3, x14, x10
	umulh	x4, x14, x11
	umulh	x27, x14, x12
	umulh	x28, x14, x15
	umulh	x29, x14, x16
	umulh	x30, x14, x17
	adds	x22, x22, x3
	adcs	x23, x23, x4
	adcs	x24, x24, x27
	adcs	x2, x2, x28
	adcs	x8, x8, x29
	adc	x25, x25, x30
	add	x9, x1, #96
	ldr	x13, [sp, #32]                  // 8-byte Folded Reload
	ldp	x11, x12, [x9]
	ldp	x14, x15, [x9, #16]
	ldp	x16, x17, [x9, #32]
	mul	x3, x13, x11
	mul	x4, x13, x12
	mul	x26, x13, x14
	mul	x27, x13, x15
	mul	x28, x13, x16
	mul	x29, x13, x17
	adds	x7, x7, x3
	adcs	x20, x20, x4
	adcs	x22, x22, x26
	adcs	x23, x23, x27
	adcs	x24, x24, x28
	adcs	x2, x2, x29
	adcs	x8, x8, xzr
	adc	x25, x25, xzr
	umulh	x3, x13, x11
	umulh	x4, x13, x12
	umulh	x26, x13, x14
	umulh	x27, x13, x15
	umulh	x28, x13, x16
	umulh	x29, x13, x17
	adds	x20, x20, x3
	adcs	x22, x22, x4
	adcs	x23, x23, x26
	adcs	x24, x24, x27
	adcs	x2, x2, x28
	adcs	x8, x8, x29
	adc	x25, x25, xzr
	mul	x3, x18, x11
	mul	x4, x18, x12
	mul	x26, x18, x14
	mul	x27, x18, x15
	mul	x28, x18, x16
	mul	x29, x18, x17
	adds	x20, x20, x3
	adcs	x22, x22, x4
	adcs	x23, x23, x26
	adcs	x24, x24, x27
	adcs	x2, x2, x28
	adcs	x8, x8, x29
	adc	x25, x25, xzr
	umulh	x3, x18, x11
	umulh	x4, x18, x12
	umulh	x26, x18, x14
	umulh	x27, x18, x15
	umulh	x28, x18, x16
	umulh	x29, x18, x17
	adds	x22, x22, x3
	adcs	x23, x23, x4
	adcs	x24, x24, x26
	adcs	x2, x2, x27
	adcs	x8, x8, x28
	adc	x25, x25, x29
	add	x10, x1, #144
	add	x9, x1, #192
	ldr	x28, [sp, #24]                  // 8-byte Folded Reload
	ldp	x11, x12, [x10]
	ldp	x13, x14, [x10, #16]
	ldp	x15, x16, [x10, #32]
	mul	x17, x28, x11
	mul	x18, x28, x12
	mul	x3, x28, x13
	mul	x4, x28, x14
	mul	x26, x28, x15
	mul	x27, x28, x16
	adds	x7, x7, x17
	adcs	x20, x20, x18
	adcs	x22, x22, x3
	adcs	x23, x23, x4
	adcs	x24, x24, x26
	adcs	x2, x2, x27
	adcs	x8, x8, xzr
	adc	x25, x25, xzr
	umulh	x17, x28, x11
	umulh	x18, x28, x12
	umulh	x3, x28, x13
	umulh	x4, x28, x14
	umulh	x26, x28, x15
	umulh	x27, x28, x16
	adds	x20, x20, x17
	adcs	x22, x22, x18
	adcs	x23, x23, x3
	adcs	x24, x24, x4
	adcs	x2, x2, x26
	adcs	x8, x8, x27
	adc	x25, x25, xzr
	mul	x17, x6, x11
	mul	x18, x6, x12
	mul	x3, x6, x13
	mul	x4, x6, x14
	mul	x26, x6, x15
	mul	x27, x6, x16
	adds	x20, x20, x17
	adcs	x22, x22, x18
	adcs	x23, x23, x3
	adcs	x24, x24, x4
	adcs	x2, x2, x26
	adcs	x8, x8, x27
	adc	x25, x25, xzr
	umulh	x17, x6, x11
	umulh	x18, x6, x12
	umulh	x3, x6, x13
	umulh	x4, x6, x14
	umulh	x26, x6, x15
	umulh	x27, x6, x16
	adds	x22, x22, x17
	adcs	x23, x23, x18
	adcs	x24, x24, x3
	adcs	x2, x2, x4
	adcs	x8, x8, x26
	adc	x25, x25, x27
	add	x10, x1, #240
	ldr	x27, [sp, #16]                  // 8-byte Folded Reload
	ldp	x11, x12, [x9]
	ldp	x13, x14, [x9, #16]
	ldp	x15, x16, [x9, #32]
	mul	x17, x27, x11
	mul	x18, x27, x12
	mul	x3, x27, x13
	mul	x4, x27, x14
	mul	x6, x27, x15
	mul	x26, x27, x16
	adds	x7, x7, x17
	adcs	x20, x20, x18
	adcs	x22, x22, x3
	adcs	x23, x23, x4
	adcs	x24, x24, x6
	adcs	x2, x2, x26
	adcs	x8, x8, xzr
	adc	x25, x25, xzr
	umulh	x17, x27, x11
	umulh	x18, x27, x12
	umulh	x3, x27, x13
	umulh	x4, x27, x14
	umulh	x6, x27, x15
	umulh	x26, x27, x16
	adds	x20, x20, x17
	adcs	x22, x22, x18
	adcs	x23, x23, x3
	adcs	x24, x24, x4
	adcs	x2, x2, x6
	adcs	x8, x8, x26
	adc	x25, x25, xzr
	mul	x17, x19, x11
	mul	x18, x19, x12
	mul	x3, x19, x13
	mul	x4, x19, x14
	mul	x6, x19, x15
	mul	x26, x19, x16
	adds	x20, x20, x17
	adcs	x22, x22, x18
	adcs	x23, x23, x3
	adcs	x24, x24, x4
	adcs	x2, x2, x6
	adcs	x8, x8, x26
	adc	x25, x25, xzr
	umulh	x17, x19, x11
	umulh	x18, x19, x12
	umulh	x3, x19, x13
	umulh	x4, x19, x14
	umulh	x6, x19, x15
	umulh	x26, x19, x16
	adds	x22, x22, x17
	adcs	x23, x23, x18
	adcs	x24, x24, x3
	adcs	x2, x2, x4
	adcs	x8, x8, x6
	adc	x25, x25, x26
	add	x9, x1, #288
	ldr	x19, [sp, #8]                   // 8-byte Folded Reload
	ldp	x11, x12, [x10]
	ldp	x13, x14, [x10, #16]
	ldp	x15, x16, [x10, #32]
	mul	x17, x19, x11
	mul	x18, x19, x12
	mul	x1, x19, x13
	mul	x3, x19, x14
	mul	x4, x19, x15
	mul	x6, x19, x16
	adds	x7, x7, x17
	adcs	x20, x20, x18
	adcs	x22, x22, x1
	adcs	x23, x23, x3
	adcs	x24, x24, x4
	adcs	x2, x2, x6
	adcs	x8, x8, xzr
	adc	x25, x25, xzr
	umulh	x17, x19, x11
	umulh	x18, x19, x12
	umulh	x1, x19, x13
	umulh	x3, x19, x14
	umulh	x4, x19, x15
	umulh	x6, x19, x16
	adds	x20, x20, x17
	adcs	x22, x22, x18
	adcs	x23, x23, x1
	adcs	x24, x24, x3
	adcs	x2, x2, x4
	adcs	x8, x8, x6
	adc	x25, x25, xzr
	mul	x17, x21, x11
	mul	x18, x21, x12
	mul	x1, x21, x13
	mul	x3, x21, x14
	mul	x4, x21, x15
	mul	x6, x21, x16
	adds	x20, x20, x17
	adcs	x22, x22, x18
	adcs	x23, x23, x1
	adcs	x24, x24, x3
	adcs	x2, x2, x4
	adcs	x8, x8, x6
	adc	x25, x25, xzr
	umulh	x17, x21, x11
	umulh	x18, x21, x12
	umulh	x1, x21, x13
	umulh	x3, x21, x14
	umulh	x4, x21, x15
	umulh	x6, x21, x16
	adds	x22, x22, x17
	adcs	x23, x23, x18
	adcs	x24, x24, x1
	adcs	x2, x2, x3
	adcs	x8, x8, x4
	adc	x25, x25, x6
	ldp	x10, x11, [x9]
	ldp	x12, x13, [x9, #16]
	ldp	x14, x15, [x9, #32]
	mul	x16, x5, x10
	mul	x17, x5, x11
	mul	x18, x5, x12
	mul	x1, x5, x13
	mul	x3, x5, x14
	mul	x4, x5, x15
	adds	x7, x7, x16
	adcs	x20, x20, x17
	adcs	x22, x22, x18
	adcs	x23, x23, x1
	adcs	x24, x24, x3
	adcs	x2, x2, x4
	adcs	x8, x8, xzr
	adc	x25, x25, xzr
	umulh	x16, x5, x10
	umulh	x17, x5, x11
	umulh	x18, x5, x12
	umulh	x1, x5, x13
	umulh	x3, x5, x14
	umulh	x4, x5, x15
	adds	x20, x20, x16
	adcs	x22, x22, x17
	adcs	x23, x23, x18
	adcs	x24, x24, x1
	adcs	x2, x2, x3
	adcs	x8, x8, x4
	adc	x25, x25, xzr
	mul	x16, x0, x10
	mul	x17, x0, x11
	mul	x18, x0, x12
	mul	x1, x0, x13
	mul	x3, x0, x14
	mul	x4, x0, x15
	adds	x20, x20, x16
	adcs	x22, x22, x17
	adcs	x23, x23, x18
	adcs	x24, x24, x1
	adcs	x2, x2, x3
	adcs	x8, x8, x4
	adc	x25, x25, xzr
	umulh	x16, x0, x10
	umulh	x17, x0, x11
	umulh	x18, x0, x12
	umulh	x1, x0, x13
	umulh	x3, x0, x14
	umulh	x4, x0, x15
	adds	x22, x22, x16
	adcs	x23, x23, x17
	adcs	x24, x24, x18
	adcs	x2, x2, x1
	adcs	x8, x8, x3
	adc	x25, x25, x4
	ldp	x28, x27, [sp, #96]             // 16-byte Folded Reload
	ldp	x6, x4, [sp, #64]               // 16-byte Folded Reload
	ldp	x9, x10, [x6]
	ldp	x11, x12, [x6, #16]
	ldp	x13, x14, [x6, #32]
	mul	x3, x7, x4
	mul	x15, x3, x9
	mul	x16, x3, x10
	mul	x17, x3, x11
	mul	x18, x3, x12
	mul	x0, x3, x13
	mul	x1, x3, x14
	cmn	x7, x15
	adcs	x7, x20, x16
	adcs	x20, x22, x17
	adcs	x22, x23, x18
	adcs	x23, x24, x0
	adcs	x24, x2, x1
	adcs	x2, x8, xzr
	adc	x8, x25, xzr
	umulh	x15, x3, x9
	umulh	x16, x3, x10
	umulh	x17, x3, x11
	umulh	x18, x3, x12
	umulh	x0, x3, x13
	umulh	x1, x3, x14
	adds	x7, x7, x15
	adcs	x20, x20, x16
	adcs	x22, x22, x17
	adcs	x23, x23, x18
	adcs	x24, x24, x0
	adcs	x2, x2, x1
	adc	x8, x8, xzr
	mul	x3, x7, x4
	mul	x15, x3, x9
	mul	x16, x3, x10
	mul	x17, x3, x11
	mul	x18, x3, x12
	mul	x0, x3, x13
	mul	x1, x3, x14
	cmn	x7, x15
	adcs	x7, x20, x16
	adcs	x20, x22, x17
	adcs	x22, x23, x18
	adcs	x23, x24, x0
	adcs	x24, x2, x1
	adc	x2, x8, xzr
	umulh	x15, x3, x9
	umulh	x16, x3, x10
	umulh	x17, x3, x11
	umulh	x18, x3, x12
	umulh	x0, x3, x13
	umulh	x1, x3, x14
	adds	x7, x7, x15
	adcs	x20, x20, x16
	adcs	x22, x22, x17
	adcs	x23, x23, x18
	adcs	x24, x24, x0
	adc	x2, x2, x1
	subs	x15, x7, x9
	sbcs	x16, x20, x10
	sbcs	x17, x22, x11
	sbcs	x18, x23, x12
	sbcs	x0, x24, x13
	sbcs	x1, x2, x14
	csel	x7, x15, x7, hs
	csel	x20, x16, x20, hs
	csel	x22, x17, x22, hs
	csel	x23, x18, x23, hs
	csel	x24, x0, x24, hs
	csel	x2, x1, x2, hs
	ldr	x8, [sp, #56]                   // 8-byte Folded Reload
	ldp	x26, x25, [sp, #112]            // 16-byte Folded Reload
	ldp	x29, x30, [sp, #80]             // 16-byte Folded Reload
	stp	x7, x20, [x8]
	ldp	x20, x19, [sp, #160]            // 16-byte Folded Reload
	stp	x22, x23, [x8, #16]
	ldp	x22, x21, [sp, #144]            // 16-byte Folded Reload
	stp	x24, x2, [x8, #32]
	ldp	x24, x23, [sp, #128]            // 16-byte Folded Reload
	add	sp, sp, #176
	ret
