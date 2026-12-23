// P-256 Montgomery mul a*b*R^-1 mod p, R=2^256, SOS/Comba, inlined
// a=x0-x3 b=x4-x7 p1=x18 p3=x19 (hoisted consts; p0 not materialised); out x12 x8 x9 x10
	.text
	.globl mont_mul_inlined
mont_mul_inlined:
	mul x13, x0, x4
	umulh x14, x0, x4
	mul x20, x0, x5
	umulh x21, x0, x5
	adds x14, x14, x20
	adcs x15, x21, xzr
	adc x16, xzr, xzr
	mul x20, x1, x4
	umulh x21, x1, x4
	adds x14, x14, x20
	adcs x15, x15, x21
	adc x16, x16, xzr
	mul x20, x0, x6
	umulh x21, x0, x6
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, xzr, xzr
	mul x20, x1, x5
	umulh x21, x1, x5
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, x12, xzr
	mul x20, x2, x4
	umulh x21, x2, x4
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, x12, xzr
	mul x20, x0, x7
	umulh x21, x0, x7
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, xzr, xzr
	mul x20, x1, x6
	umulh x21, x1, x6
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x2, x5
	umulh x21, x2, x5
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x3, x4
	umulh x21, x3, x4
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x1, x7
	umulh x21, x1, x7
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, xzr, xzr
	mul x20, x2, x6
	umulh x21, x2, x6
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, x9, xzr
	mul x20, x3, x5
	umulh x21, x3, x5
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, x9, xzr
	mul x20, x2, x7
	umulh x21, x2, x7
	adds x8, x8, x20
	adcs x9, x9, x21
	adc x10, xzr, xzr
	mul x20, x3, x6
	umulh x21, x3, x6
	adds x8, x8, x20
	adcs x9, x9, x21
	adc x10, x10, xzr
	mul x20, x3, x7
	umulh x21, x3, x7
	adds x9, x9, x20
	adcs x10, x10, x21
	adc x11, xzr, xzr
	lsr x21, x13, #32
	mul x11, x13, x19
	umulh x20, x13, x19
	adds x14, x14, x13, lsl #32
	adcs x15, x15, x21
	adcs x16, x16, x11
	adcs x12, x12, x20
	adc x13, xzr, xzr
	lsr x21, x14, #32
	mul x11, x14, x19
	umulh x20, x14, x19
	adds x20, x20, x13
	adds x15, x15, x14, lsl #32
	adcs x16, x16, x21
	adcs x12, x12, x11
	adcs x8, x8, x20
	adc x14, xzr, xzr
	lsr x21, x15, #32
	mul x11, x15, x19
	umulh x20, x15, x19
	adds x20, x20, x14
	adds x16, x16, x15, lsl #32
	adcs x12, x12, x21
	adcs x8, x8, x11
	adcs x9, x9, x20
	adc x15, xzr, xzr
	lsr x21, x16, #32
	mul x11, x16, x19
	umulh x20, x16, x19
	adds x20, x20, x15
	adds x12, x12, x16, lsl #32
	adcs x8, x8, x21
	adcs x9, x9, x11
	adcs x10, x10, x20
	adc x16, xzr, xzr
	cbz x16, 1f
	adds x12, x12, #1
	sbcs x8, x8, x18
	sbcs x9, x9, xzr
	sbcs x10, x10, x19
	b 2f
1:
	cmp x10, x19
	b.lo 2f
	adds x13, x12, #1
	sbcs x14, x8, x18
	sbcs x15, x9, xzr
	sbcs x20, x10, x19
	b.cc 2f
	mov x12, x13
	mov x8, x14
	mov x9, x15
	mov x10, x20
2:
// output limbs: x12 x8 x9 x10 (canonical, in [0,p))
