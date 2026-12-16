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

	.globl	_cofac_mont_mul_8               ; -- Begin function cofac_mont_mul_8
	.p2align	2
_cofac_mont_mul_8:                      ; void cofac_mont_mul_8(uint64_t *t, const uint64_t *a, const uint64_t *b, const uint64_t *n, uint64_t n0inv, uint64_t *diff)
	.cfi_startproc
	stp	x19, x20, [sp, #-32]!
	stp	x21, x22, [sp, #16]
	mov	x9, #0                          ; i = 0
L_cios_outer:                           ; =>Outer CIOS Loop over 8 limbs
	ldr	x10, [x2, x9, lsl #3]           ; b[i]
	mov	x11, #0                         ; carry_mul = 0
	mov	x12, #0                         ; j = 0
L_cios_mul_loop:                        ; =>CIOS Inner Multiply-Add Loop (11 insns/limb)
	ldr	x13, [x1, x12, lsl #3]          ; a[j]
	ldr	x14, [x0, x12, lsl #3]          ; t[j]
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
	ldr	x16, [x0, #64]                  ; t[8] += carry_mul
	adds	x16, x16, x11
	adc	x19, xzr, xzr
	str	x16, [x0, #64]
	str	x19, [x0, #72]                  ; t[9]
	ldr	x13, [x0]                       ; t[0]
	mul	x14, x13, x4                    ; m = t[0] * n0inv mod 2^64
	ldr	x16, [x3]                       ; n[0]
	mul	x19, x16, x14
	umulh	x15, x16, x14
	adds	x13, x13, x19                   ; t[0] + (m*n[0])_lo == 0 mod 2^64
	adc	x15, x15, xzr                   ; carry_red
	mov	x12, #1                         ; j = 1
L_cios_red_loop:                        ; =>CIOS Inner Montgomery Reduction + Shift Loop (13 insns/limb)
	ldr	x16, [x3, x12, lsl #3]          ; n[j]
	ldr	x17, [x0, x12, lsl #3]          ; t[j]
	mul	x19, x16, x14
	umulh	x20, x16, x14
	adds	x17, x17, x15
	adc	x15, x20, xzr
	adds	x17, x17, x19
	adc	x15, x15, xzr
	sub	x18, x12, #1
	str	x17, [x0, x18, lsl #3]          ; t[j-1] = shifted limb (div by 2^64)
	add	x12, x12, #1
	cmp	x12, #8
	b.lo	L_cios_red_loop
	ldr	x16, [x0, #64]                  ; t[8]
	ldr	x19, [x0, #72]                  ; t[9]
	adds	x16, x16, x15
	adc	x19, x19, xzr
	str	x16, [x0, #56]                  ; t[7] = (t[8] + carry_red)_lo
	str	x19, [x0, #64]                  ; t[8] = t[9] + carry_out
	str	xzr, [x0, #72]                  ; t[9] = 0
	add	x9, x9, #1
	cmp	x9, #8
	b.lo	L_cios_outer
	mov	x12, #0                         ; final conditional subtraction: diff = t - n
	subs	xzr, xzr, xzr                   ; set C=1 (no borrow)
L_cios_sub_loop:                        ; =>Final Subtract Loop (6 insns/limb)
	ldr	x13, [x0, x12, lsl #3]
	ldr	x14, [x3, x12, lsl #3]
	sbcs	x15, x13, x14
	str	x15, [x5, x12, lsl #3]
	add	x12, x12, #1
	cmp	x12, #8
	b.lo	L_cios_sub_loop
	ldr	x16, [x0, #64]                  ; t[8]
	sbcs	xzr, x16, xzr                   ; borrow_out = 1 iff t < n (C=0)
	mov	x12, #0
L_cios_csel_loop:                       ; =>Conditional Select Loop (7 insns/limb)
	ldr	x13, [x0, x12, lsl #3]
	ldr	x14, [x5, x12, lsl #3]
	csel	x13, x14, x13, cs               ; select diff if C=1 (t >= n), else t
	str	x13, [x0, x12, lsl #3]
	add	x12, x12, #1
	cmp	x12, #8
	b.lo	L_cios_csel_loop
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
