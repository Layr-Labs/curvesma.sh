// secp256k1 field sqr, normal form, inlined instance
// a=x0-x3 b=x4-x7 c=x19 (hoisted const); out x8-x11
	.text
	.globl fe_sqr_inlined
fe_sqr_inlined:
	mul x8, x0, x4
	umulh x9, x0, x4
	mul x16, x1, x4
	umulh x17, x1, x4
	adds x9, x9, x16
	adc x10, x17, xzr
	mul x16, x2, x4
	umulh x17, x2, x4
	adds x10, x10, x16
	adc x11, x17, xzr
	mul x16, x3, x4
	umulh x17, x3, x4
	adds x11, x11, x16
	adc x12, x17, xzr
	mul x16, x0, x5
	umulh x17, x0, x5
	adds x9, x9, x16
	adc x18, x17, xzr
	mul x16, x1, x5
	umulh x17, x1, x5
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x10, x10, x16
	adc x18, x17, xzr
	mul x16, x2, x5
	umulh x17, x2, x5
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x11, x11, x16
	adc x18, x17, xzr
	mul x16, x3, x5
	umulh x17, x3, x5
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x12, x12, x16
	adc x18, x17, xzr
	mov x13, x18
	mul x16, x0, x6
	umulh x17, x0, x6
	adds x10, x10, x16
	adc x18, x17, xzr
	mul x16, x1, x6
	umulh x17, x1, x6
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x11, x11, x16
	adc x18, x17, xzr
	mul x16, x2, x6
	umulh x17, x2, x6
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x12, x12, x16
	adc x18, x17, xzr
	mul x16, x3, x6
	umulh x17, x3, x6
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x13, x13, x16
	adc x18, x17, xzr
	mov x14, x18
	mul x16, x0, x7
	umulh x17, x0, x7
	adds x11, x11, x16
	adc x18, x17, xzr
	mul x16, x1, x7
	umulh x17, x1, x7
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x12, x12, x16
	adc x18, x17, xzr
	mul x16, x2, x7
	umulh x17, x2, x7
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x13, x13, x16
	adc x18, x17, xzr
	mul x16, x3, x7
	umulh x17, x3, x7
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x14, x14, x16
	adc x18, x17, xzr
	mov x15, x18
	mul x16, x12, x19
	umulh x17, x12, x19
	adds x8, x8, x16
	adc x18, x17, xzr
	mul x16, x13, x19
	umulh x17, x13, x19
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x9, x9, x16
	adc x18, x17, xzr
	mul x16, x14, x19
	umulh x17, x14, x19
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x10, x10, x16
	adc x18, x17, xzr
	mul x16, x15, x19
	umulh x17, x15, x19
	adds x16, x16, x18
	adcs x17, x17, xzr
	adds x11, x11, x16
	adc x18, x17, xzr
	mul x16, x18, x19
	umulh x17, x18, x19
	adds x8, x8, x16
	adcs x9, x9, x17
	adcs x10, x10, xzr
	adcs x11, x11, xzr
	adc x12, xzr, xzr
	adds x13, x8, x19
	adcs x14, x9, xzr
	adcs x15, x10, xzr
	adcs x16, x11, xzr
	adcs x17, x12, xzr
	csel x8, x13, x8, ne
	csel x9, x14, x9, ne
	csel x10, x15, x10, ne
	csel x11, x16, x11, ne
// output limbs: x8 x9 x10 x11 (canonical, in [0,p))
