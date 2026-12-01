// kernels_sigma.s -- SIGMA-LITE (proof.md section 11). Same conventions as kernels_v32.s: one //@seg per loop, 1 Ir per executed
// instruction (ret excluded), live-emulated and counted by sigma_lite.verify_sigma with v25_verify's emulator. No x18;
// x30 is never written. Both loops run on the list node that holds the three lists of the sigma-orbit.
	.arch armv8.7-a+ls64
	.text

// sigma_list8: derive the sigma(q) list from the q list word for word, 8 words per 64 B block: out[i] = PI_TAB[in[i]].
// Words are score addresses ROW_VBASE + b_off (entries) or the C[0] sink ROW_VBASE + 0 (64 B padding); x25 = PI_BIAS =
// PI_TAB - 8 * ROW_VBASE (mod 2^64), so word w reads PI_TAB[w - ROW_VBASE]; PI_TAB[b_off(b)] = ROW_VBASE + b_off(sigma b),
// PI_TAB[0] = ROW_VBASE. The sigma^2(q) list is a second pass over the sigma(q) list.
// In: x19 in, x20 out (both 64 B aligned), x21 in end, x25 PI_BIAS. Written: x0..x15, x19, x20. 14 ops / 8 words.
//@seg sigma_list8
sigma_list8:
.Lsl8:
ld64b x0,[x19]
ldr x8,[x25,x0,lsl #3]
ldr x9,[x25,x1,lsl #3]
ldr x10,[x25,x2,lsl #3]
ldr x11,[x25,x3,lsl #3]
ldr x12,[x25,x4,lsl #3]
ldr x13,[x25,x5,lsl #3]
ldr x14,[x25,x6,lsl #3]
ldr x15,[x25,x7,lsl #3]
st64b x8,[x20]
add x19,x19,#64
add x20,x20,#64
cmp x19,x21
b.lo .Lsl8
ret
//@end

// sigma_rebase8: the derived list's START table (the one b1c_row reads, 8 B per bucket + end word) = the q list's table
// + (LBASE_j - LBASE_q), 8 words per 64 B block. In: x19 in, x20 out, x21 in end, x25 = LBASE_j - LBASE_q (mod 2^64).
// Written: x0..x15, x19, x20. 14 ops / 8 table words.
//@seg sigma_rebase8
sigma_rebase8:
.Lsr8:
ld64b x0,[x19]
add x8,x0,x25
add x9,x1,x25
add x10,x2,x25
add x11,x3,x25
add x12,x4,x25
add x13,x5,x25
add x14,x6,x25
add x15,x7,x25
st64b x8,[x20]
add x19,x19,#64
add x20,x20,#64
cmp x19,x21
b.lo .Lsr8
ret
//@end
