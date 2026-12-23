// secp256k1 6-class canon, inlined: in x=x0-x3 y=x8-x11 c=x19
// x24=step base (beta at -32) x25=record; out xc in winner
// bank (branch final_x/final_bx/final_b2), yc even {y,p-y}
// stored [x25+32]; 129.833 expected, 162 worst
	.text
	.globl fe_canon_inlined
fe_canon_inlined:
// parity fold (exp 4, worst 10): tbz keeps even y; odd negates
	tbz x8, #0, yc_store
	adds x8, x8, x19
	b.cc yc_neg
	adds x9, x9, #1
	adcs x10, x10, xzr
	adcs x11, x11, xzr
yc_neg:
	subs x8, xzr, x8
	sbcs x9, xzr, x9
	sbcs x10, xzr, x10
	sbcs x11, xzr, x11
yc_store:
// yc store (2)
	stp x8, x9, [x25, #32]
	stp x10, x11, [x25, #48]
// beta load (2)
	ldp x4, x5, [x24, #-32]
	ldp x6, x7, [x24, #-16]
// beta*x (104/113): exact fe_mul.s text, bx -> x8-x11
	mul x8, x0, x4
	umulh x9, x0, x4
	mul x16, x0, x5
	umulh x17, x0, x5
	adds x9, x9, x16
	adcs x10, xzr, x17
	mul x16, x1, x4
	umulh x17, x1, x4
	adds x9, x9, x16
	adcs x10, x10, x17
	adc x11, xzr, xzr
	mul x16, x0, x6
	umulh x17, x0, x6
	adds x10, x10, x16
	adcs x11, x11, x17
	adc x12, xzr, xzr
	mul x16, x1, x5
	umulh x17, x1, x5
	adds x10, x10, x16
	adcs x11, x11, x17
	adc x12, x12, xzr
	mul x16, x2, x4
	umulh x17, x2, x4
	adds x10, x10, x16
	adcs x11, x11, x17
	adc x12, x12, xzr
	mul x16, x0, x7
	umulh x17, x0, x7
	adds x11, x11, x16
	adcs x12, x12, x17
	adc x13, xzr, xzr
	mul x16, x1, x6
	umulh x17, x1, x6
	adds x11, x11, x16
	adcs x12, x12, x17
	adc x13, x13, xzr
	mul x16, x2, x5
	umulh x17, x2, x5
	adds x11, x11, x16
	adcs x12, x12, x17
	adc x13, x13, xzr
	mul x16, x3, x4
	umulh x17, x3, x4
	adds x11, x11, x16
	adcs x12, x12, x17
	adc x13, x13, xzr
	mul x16, x1, x7
	umulh x17, x1, x7
	adds x12, x12, x16
	adcs x13, x13, x17
	adc x14, xzr, xzr
	mul x16, x2, x6
	umulh x17, x2, x6
	adds x12, x12, x16
	adcs x13, x13, x17
	adc x14, x14, xzr
	mul x16, x3, x5
	umulh x17, x3, x5
	adds x12, x12, x16
	adcs x13, x13, x17
	adc x14, x14, xzr
	mul x16, x2, x7
	umulh x17, x2, x7
	adds x13, x13, x16
	adcs x14, x14, x17
	adc x15, xzr, xzr
	mul x16, x3, x6
	umulh x17, x3, x6
	adds x13, x13, x16
	adcs x14, x14, x17
	adc x15, x15, xzr
	mul x16, x3, x7
	umulh x17, x3, x7
	adds x14, x14, x16
	adcs x15, x15, x17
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
	b.cc mul_cond_top
	adcs x10, x10, xzr
	adcs x11, x11, xzr
	b.cc mul_cond_top
	adds x8, x8, x19
	adcs x9, x9, xzr
	adcs x10, x10, xzr
	adcs x11, x11, xzr
	b mul_cond_done
mul_cond_top:
	cmn x11, #1
	b.ne mul_cond_done
	adds x13, x8, x19
	adcs x14, x9, xzr
	adcs x15, x10, xzr
	adcs x16, x11, xzr
	b.cc mul_cond_done
	mov x8, x13
	mov x9, x14
	mov x10, x15
	mov x11, x16
mul_cond_done:
// beta^2 x (13/18): s=x+bx, cf=x16, b2x'=[x12,x16,x17,x18]
	adds x12, x0, x8
	adcs x13, x1, x9
	adcs x14, x2, x10
	adcs x15, x3, x11
	adc x16, xzr, xzr
	adds x17, x12, x19
	b.cs b2_dcarry
	cbz x16, b2_neg
	adds x17, x17, x19
	b.cc b2_neg
	adds x13, x13, #1
	adcs x14, x14, xzr
	adcs x15, x15, xzr
	b b2_neg
b2_dcarry:
	adcs x13, x13, xzr
	adcs x14, x14, xzr
	adcs x15, x15, xzr
	cbnz x16, b2_kc
	b.cc b2_neg
b2_kc:
	adds x17, x17, x19
b2_neg:
	subs x12, xzr, x17
	sbcs x16, xzr, x13
	sbcs x17, xzr, x14
	sbcs x18, xzr, x15
// min winner-bank (4.833/17): top-limb branch, full compare
// on equal tops, no take movs, branch final_x/final_bx/final_b2
	cmp x11, x3
	b.hi min2_x
	b.lo min2_bx
	subs xzr, x8, x0
	sbcs xzr, x9, x1
	sbcs xzr, x10, x2
	sbcs xzr, x11, x3
	b.cs min2_x
min2_bx:
	cmp x18, x11
	b.hi final_bx
	b.lo final_b2
	subs xzr, x12, x8
	sbcs xzr, x16, x9
	sbcs xzr, x17, x10
	sbcs xzr, x18, x11
	b.cs final_bx
	b final_b2
min2_x:
	cmp x18, x3
	b.hi final_x
	b.lo final_b2
	subs xzr, x12, x0
	sbcs xzr, x16, x1
	sbcs xzr, x17, x2
	sbcs xzr, x18, x3
	b.cs final_x
	b final_b2
// out: xc winner bank, yc in record
