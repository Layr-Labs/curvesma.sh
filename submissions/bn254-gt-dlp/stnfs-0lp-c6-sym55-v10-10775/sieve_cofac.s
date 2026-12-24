	.build_version macos, 26, 0	sdk_version 27, 0
	.section	__TEXT,__text,regular,pure_instructions

	.globl	_sieve_line                     ; -- Begin function sieve_line
	.p2align	2
_sieve_line:                            ; void sieve_line(uint16_t *buf, uint64_t len, uint64_t stride, uint16_t logp)
	.cfi_startproc
	mov	x4, #0                          ; idx = 0
	cmp	x4, x1
	b.hs	L_sieve_done
L_sieve_loop:                           ; =>Sieve Inner Loop (6 insns/hit)
	ldrh	w5, [x0, x4, lsl #1]
	add	w5, w5, w3
	strh	w5, [x0, x4, lsl #1]
	add	x4, x4, x2
	cmp	x4, x1
	b.lo	L_sieve_loop
L_sieve_done:
	ret
	.cfi_endproc

	.globl	_sieve_scan                     ; -- Begin function sieve_scan
	.p2align	2
_sieve_scan:                            ; uint64_t sieve_scan(const uint16_t *buf, uint64_t len, uint16_t thresh, uint32_t *out)
	.cfi_startproc
	mov	x4, #0                          ; idx = 0
	mov	x5, #0                          ; count = 0
	cmp	x4, x1
	b.hs	L_scan_done
L_scan_loop:                            ; =>Threshold Scan Inner Loop (8 insns/pt)
	ldrh	w6, [x0, x4, lsl #1]
	cmp	w6, w2
	b.lo	L_scan_next
	str	w4, [x3, x5, lsl #2]
	add	x5, x5, #1
L_scan_next:
	add	x4, x4, #1
	cmp	x4, x1
	b.lo	L_scan_loop
L_scan_done:
	mov	x0, x5
	ret
	.cfi_endproc

	.globl	_cofac_mont_mul_8               ; -- Begin function cofac_mont_mul_8
	.p2align	2
_cofac_mont_mul_8:                      ; void cofac_mont_mul_8(uint64_t *t, const uint64_t *a, const uint64_t *b, const uint64_t *n, uint64_t n0inv, uint64_t *diff)
	.cfi_startproc
	stp	x19, x20, [sp, #-32]!
	stp	x21, x22, [sp, #16]
	str	xzr, [x0]
	str	xzr, [x0, #8]
	str	xzr, [x0, #16]
	str	xzr, [x0, #24]
	str	xzr, [x0, #32]
	str	xzr, [x0, #40]
	str	xzr, [x0, #48]
	str	xzr, [x0, #56]
	str	xzr, [x0, #64]
	str	xzr, [x0, #72]
	mov	x9, #0
L_cios_outer:
	ldr	x10, [x2, x9, lsl #3]
	mov	x11, #0
	mov	x12, #0
L_cios_mul_loop:                        ; =>CIOS Inner Multiply-Add Loop (12 insns/limb)
	ldr	x13, [x1, x12, lsl #3]
	ldr	x14, [x0, x12, lsl #3]
	mul	x15, x13, x10
	umulh	x16, x13, x10
	adds	x14, x14, x11
	adc	x11, x16, xzr
	adds	x14, x14, x15
	adc	x11, x11, xzr
	str	x14, [x0, x12, lsl #3]
	add	x12, x12, #1
	cmp	x12, #8
	b.lo	L_cios_mul_loop
	ldr	x16, [x0, #64]
	adds	x16, x16, x11
	adc	x19, xzr, xzr
	str	x16, [x0, #64]
	str	x19, [x0, #72]
	ldr	x13, [x0]
	mul	x14, x13, x4
	ldr	x16, [x3]
	mul	x19, x16, x14
	umulh	x15, x16, x14
	adds	x13, x13, x19
	adc	x15, x15, xzr
	mov	x12, #1
L_cios_red_loop:                        ; =>CIOS Inner Montgomery Reduction + Shift Loop (13 insns/limb)
	ldr	x16, [x3, x12, lsl #3]
	ldr	x17, [x0, x12, lsl #3]
	mul	x19, x16, x14
	umulh	x20, x16, x14
	adds	x17, x17, x15
	adc	x15, x20, xzr
	adds	x17, x17, x19
	adc	x15, x15, xzr
	sub	x18, x12, #1
	str	x17, [x0, x18, lsl #3]
	add	x12, x12, #1
	cmp	x12, #8
	b.lo	L_cios_red_loop
	ldr	x16, [x0, #64]
	ldr	x19, [x0, #72]
	adds	x16, x16, x15
	adc	x19, x19, xzr
	str	x16, [x0, #56]
	str	x19, [x0, #64]
	str	xzr, [x0, #72]
	add	x9, x9, #1
	cmp	x9, #8
	b.lo	L_cios_outer
L_cios_sub_unrolled:
	subs	xzr, xzr, xzr
	ldr	x13, [x0]
	ldr	x14, [x3]
	sbcs	x15, x13, x14
	str	x15, [x5]
	ldr	x13, [x0, #8]
	ldr	x14, [x3, #8]
	sbcs	x15, x13, x14
	str	x15, [x5, #8]
	ldr	x13, [x0, #16]
	ldr	x14, [x3, #16]
	sbcs	x15, x13, x14
	str	x15, [x5, #16]
	ldr	x13, [x0, #24]
	ldr	x14, [x3, #24]
	sbcs	x15, x13, x14
	str	x15, [x5, #24]
	ldr	x13, [x0, #32]
	ldr	x14, [x3, #32]
	sbcs	x15, x13, x14
	str	x15, [x5, #32]
	ldr	x13, [x0, #40]
	ldr	x14, [x3, #40]
	sbcs	x15, x13, x14
	str	x15, [x5, #40]
	ldr	x13, [x0, #48]
	ldr	x14, [x3, #48]
	sbcs	x15, x13, x14
	str	x15, [x5, #48]
	ldr	x13, [x0, #56]
	ldr	x14, [x3, #56]
	sbcs	x15, x13, x14
	str	x15, [x5, #56]
	ldr	x16, [x0, #64]
	sbcs	xzr, x16, xzr
L_cios_csel_unrolled:
	ldr	x13, [x0]
	ldr	x14, [x5]
	csel	x13, x14, x13, cs
	str	x13, [x0]
	ldr	x13, [x0, #8]
	ldr	x14, [x5, #8]
	csel	x13, x14, x13, cs
	str	x13, [x0, #8]
	ldr	x13, [x0, #16]
	ldr	x14, [x5, #16]
	csel	x13, x14, x13, cs
	str	x13, [x0, #16]
	ldr	x13, [x0, #24]
	ldr	x14, [x5, #24]
	csel	x13, x14, x13, cs
	str	x13, [x0, #24]
	ldr	x13, [x0, #32]
	ldr	x14, [x5, #32]
	csel	x13, x14, x13, cs
	str	x13, [x0, #32]
	ldr	x13, [x0, #40]
	ldr	x14, [x5, #40]
	csel	x13, x14, x13, cs
	str	x13, [x0, #40]
	ldr	x13, [x0, #48]
	ldr	x14, [x5, #48]
	csel	x13, x14, x13, cs
	str	x13, [x0, #48]
	ldr	x13, [x0, #56]
	ldr	x14, [x5, #56]
	csel	x13, x14, x13, cs
	str	x13, [x0, #56]
	ldp	x21, x22, [sp, #16]
	ldp	x19, x20, [sp], #32
	ret
	.cfi_endproc

	.globl	_la_mont_mul_4                  ; -- Begin function la_mont_mul_4
	.p2align	2
_la_mont_mul_4:                         ; void la_mont_mul_4(uint64_t *t, const uint64_t *a, const uint64_t *b, const uint64_t *n, uint64_t n0inv, uint64_t *diff)
	.cfi_startproc
	stp	x19, x20, [sp, #-32]!
	stp	x21, x22, [sp, #16]
	str	xzr, [x0]
	str	xzr, [x0, #8]
	str	xzr, [x0, #16]
	str	xzr, [x0, #24]
	str	xzr, [x0, #32]
	str	xzr, [x0, #40]
	mov	x9, #0
L_la4_outer:
	ldr	x10, [x2, x9, lsl #3]
	mov	x11, #0
	mov	x12, #0
L_la4_mul_loop:
	ldr	x13, [x1, x12, lsl #3]
	ldr	x14, [x0, x12, lsl #3]
	mul	x15, x13, x10
	umulh	x16, x13, x10
	adds	x14, x14, x11
	adc	x11, x16, xzr
	adds	x14, x14, x15
	adc	x11, x11, xzr
	str	x14, [x0, x12, lsl #3]
	add	x12, x12, #1
	cmp	x12, #4
	b.lo	L_la4_mul_loop
	ldr	x16, [x0, #32]
	adds	x16, x16, x11
	adc	x19, xzr, xzr
	str	x16, [x0, #32]
	str	x19, [x0, #40]
	ldr	x13, [x0]
	mul	x14, x13, x4
	ldr	x16, [x3]
	mul	x19, x16, x14
	umulh	x15, x16, x14
	adds	x13, x13, x19
	adc	x15, x15, xzr
	mov	x12, #1
L_la4_red_loop:
	ldr	x16, [x3, x12, lsl #3]
	ldr	x17, [x0, x12, lsl #3]
	mul	x19, x16, x14
	umulh	x20, x16, x14
	adds	x17, x17, x15
	adc	x15, x20, xzr
	adds	x17, x17, x19
	adc	x15, x15, xzr
	sub	x18, x12, #1
	str	x17, [x0, x18, lsl #3]
	add	x12, x12, #1
	cmp	x12, #4
	b.lo	L_la4_red_loop
	ldr	x16, [x0, #32]
	ldr	x19, [x0, #40]
	adds	x16, x16, x15
	adc	x19, x19, xzr
	str	x16, [x0, #24]
	str	x19, [x0, #32]
	str	xzr, [x0, #40]
	add	x9, x9, #1
	cmp	x9, #4
	b.lo	L_la4_outer
L_la4_sub_unrolled:
	subs	xzr, xzr, xzr
	ldr	x13, [x0]
	ldr	x14, [x3]
	sbcs	x15, x13, x14
	str	x15, [x5]
	ldr	x13, [x0, #8]
	ldr	x14, [x3, #8]
	sbcs	x15, x13, x14
	str	x15, [x5, #8]
	ldr	x13, [x0, #16]
	ldr	x14, [x3, #16]
	sbcs	x15, x13, x14
	str	x15, [x5, #16]
	ldr	x13, [x0, #24]
	ldr	x14, [x3, #24]
	sbcs	x15, x13, x14
	str	x15, [x5, #24]
	ldr	x16, [x0, #32]
	sbcs	xzr, x16, xzr
L_la4_csel_unrolled:
	ldr	x13, [x0]
	ldr	x14, [x5]
	csel	x13, x14, x13, cs
	str	x13, [x0]
	ldr	x13, [x0, #8]
	ldr	x14, [x5, #8]
	csel	x13, x14, x13, cs
	str	x13, [x0, #8]
	ldr	x13, [x0, #16]
	ldr	x14, [x5, #16]
	csel	x13, x14, x13, cs
	str	x13, [x0, #16]
	ldr	x13, [x0, #24]
	ldr	x14, [x5, #24]
	csel	x13, x14, x13, cs
	str	x13, [x0, #24]
	ldp	x21, x22, [sp, #16]
	ldp	x19, x20, [sp], #32
	ret
	.cfi_endproc

	.globl	_bw_vec_axpy                    ; -- Begin function bw_vec_axpy
	.p2align	2
_bw_vec_axpy:                           ; uint64_t bw_vec_axpy(uint64_t *dst, const uint64_t *src, uint64_t coeff, uint64_t n_limbs)
	.cfi_startproc
	cmp	x3, #1
	b.lt	L_bw_done
	mov	x4, #0                          ; carry = 0
L_bw_loop:                              ; =>Block Wiedemann 64-bit Vector AXPY with full carry propagation (11 insns/limb)
	ldr	x5, [x1], #8
	ldr	x6, [x0]
	mul	x7, x5, x2
	umulh	x8, x5, x2
	adds	x6, x6, x4
	adc	x4, x8, xzr
	adds	x6, x6, x7
	adc	x4, x4, xzr
	str	x6, [x0], #8
	subs	x3, x3, #1
	b.ne	L_bw_loop
L_bw_done:
	mov	x0, x4
	ret
	.cfi_endproc

.subsections_via_symbols
