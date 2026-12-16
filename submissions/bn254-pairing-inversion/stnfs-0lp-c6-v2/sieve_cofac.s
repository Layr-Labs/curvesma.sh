	.build_version macos, 26, 0	sdk_version 27, 0
	.section	__TEXT,__text,regular,pure_instructions

	.globl	_sieve_line                     ; -- Begin function sieve_line
	.p2align	2
_sieve_line:                            ; void sieve_line(uint8_t *buf, uint64_t len, uint64_t stride, uint8_t logp)
	.cfi_startproc
	mov	x4, #0                          ; idx = 0
	cmp	x4, x1
	b.hs	L_sieve_done
L_sieve_loop:                           ; =>Sieve Inner Loop (6 insns/hit)
	ldrb	w5, [x0, x4]
	add	w5, w5, w3
	strb	w5, [x0, x4]
	add	x4, x4, x2
	cmp	x4, x1
	b.lo	L_sieve_loop
L_sieve_done:
	ret
	.cfi_endproc

	.globl	_sieve_scan                     ; -- Begin function sieve_scan
	.p2align	2
_sieve_scan:                            ; uint64_t sieve_scan(const uint8_t *buf, uint64_t len, uint8_t thresh, uint32_t *out)
	.cfi_startproc
	mov	x4, #0                          ; idx = 0
	mov	x5, #0                          ; count = 0
	cmp	x4, x1
	b.hs	L_scan_done
L_scan_loop:                            ; =>Threshold Scan Inner Loop (8 insns/pt)
	ldrb	w6, [x0, x4]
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

	.globl	_cofac_mul_8x64                 ; -- Begin function cofac_mul_8x64
	.p2align	2
_cofac_mul_8x64:                        ; uint64_t cofac_mul_8x64(uint64_t *acc, const uint64_t *a, uint64_t b_limb, uint64_t n_limbs)
	.cfi_startproc
	cmp	x3, #1
	b.lt	L_mul8_done
	mov	x4, #0                          ; carry = 0
L_mul8_loop:                            ; =>Multi-word 512-bit Cofactorization Limb-Mul-Add (11 insns/limb)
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
	b.ne	L_mul8_loop
L_mul8_done:
	mov	x0, x4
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
