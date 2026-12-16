	.build_version macos, 26, 0	sdk_version 27, 0
	.section	__TEXT,__text,regular,pure_instructions

	.globl	_sieve_line                     ; -- Begin function sieve_line
	.p2align	2
_sieve_line:                            ; void sieve_line(uint8_t *buf, uint64_t len, uint64_t stride, uint8_t logp)
	.cfi_startproc
	mov	x4, #0                          ; idx = 0
	cmp	x4, x1
	b.hs	L_sieve_done
L_sieve_loop:                           ; =>Sieve Inner Loop (4 insns/hit)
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
L_scan_loop:                            ; =>Threshold Scan Inner Loop (7 insns/pt)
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

	.globl	_cofac_rho_step                 ; -- Begin function cofac_rho_step
	.p2align	2
_cofac_rho_step:                        ; uint64_t cofac_rho_step(uint64_t x, uint64_t n, uint64_t ninv, uint64_t c, uint64_t steps)
	.cfi_startproc
	cmp	x4, #1
	b.lt	L_rho_done
L_rho_loop:                             ; =>64-bit Montgomery Pollard-Rho Step (10 insns/step)
	mul	x5, x0, x0                      ; lo(x*x)
	umulh	x6, x0, x0                      ; hi(x*x)
	mul	x7, x5, x2                      ; m = lo * ninv
	umulh	x8, x7, x1                      ; hi(m * n)
	mul	x7, x7, x1                      ; lo(m * n)
	adds	x5, x5, x7
	adc	x6, x6, x8
	sub	x9, x6, x1
	cmp	x6, x1
	csel	x0, x9, x6, hs
	add	x0, x0, x3                      ; + c
	subs	x4, x4, #1
	b.ne	L_rho_loop
L_rho_done:
	ret
	.cfi_endproc

	.globl	_bw_vec_axpy                    ; -- Begin function bw_vec_axpy
	.p2align	2
_bw_vec_axpy:                           ; void bw_vec_axpy(uint64_t *dst, const uint64_t *src, uint64_t coeff, uint64_t n_limbs)
	.cfi_startproc
	cmp	x3, #1
	b.lt	L_bw_done
	mov	x4, #0                          ; carry = 0
L_bw_loop:                              ; =>Block Wiedemann 64-bit Vector AXPY (8 insns/limb)
	ldr	x5, [x1], #8
	ldr	x6, [x0]
	mul	x7, x5, x2
	umulh	x8, x5, x2
	adds	x6, x6, x7
	adcs	x4, x8, x4
	str	x6, [x0], #8
	subs	x3, x3, #1
	b.ne	L_bw_loop
L_bw_done:
	ret
	.cfi_endproc

.subsections_via_symbols
