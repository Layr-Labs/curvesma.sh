/* Inlinable AArch64 phase-1 checkpoint comparison, disjoint-field first.
 *
 * Logical fp(K) = (K0,K2,K3) = (x14,x16,x17). The private checkpoint slot
 * stores it physically as (K2,K0,K3), so x16 is checked first and the other
 * two words are adjacent. The marker remains all-ones in slot word 2 (K3).
 * x27=40 is a batch constant; x25=low length; x26=slot pointer; x21=table
 * address. x18,x19,x22 are dead scratch after decision/sign/address.
 * RETs are wrappers to be replaced by arrival continuation/cycle handling.
 */
	.text
	.p2align 2
	.globl checkpoint_mid_first
checkpoint_mid_first:
	ldr x18, [x26]
	cmp x18, x16
	b.ne .Lrefresh
	ldp x19, x22, [x26, #8]
	cmp x19, x14
	ccmp x22, x17, #0, eq
	b.eq .Lcycle
.Lrefresh:
	tst x25, #63
	b.ne .Ldone
	stp x16, x14, [x26]
	str x17, [x26, #16]
.Ldone:
	ret
.Lcycle:
	ret

/* Baseline for exact equivalence with the same physical slot order. */
	.globl checkpoint_mid_baseline
checkpoint_mid_baseline:
	ldp x18, x19, [x26]
	ldr x22, [x26, #16]
	cmp x18, x16
	ccmp x19, x14, #0, eq
	ccmp x22, x17, #0, eq
	b.eq .Lbaseline_cycle
	tst x25, #63
	b.ne .Lbaseline_done
	stp x16, x14, [x26]
	str x17, [x26, #16]
.Lbaseline_done:
	ret
.Lbaseline_cycle:
	ret
