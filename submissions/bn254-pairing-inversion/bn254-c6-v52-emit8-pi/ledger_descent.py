"""ledger_descent.py -- Stage-4 descent and boot: plan59 DAG, ECM schedules, boot DP with the 2-gate
progressive ECM filter, gate knapsack -> the two_logs row (v50 descent_bn254_v6.evaluate_descent); see ledger.py."""
import ledger
import ledger_tables
import base64, bisect, functools, itertools, json, lzma, math, operator, random, re, sys
from array import array
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from math import ceil, exp, factorial, floor, gamma, isqrt, log, log1p, log2, pi, sqrt
from pathlib import Path
psurv512_descent = ledger_tables.psurv512_c6
RHO_STEP = 1.0 / 1024.0
MONT5 = 286.0
TORSION = 12
WHEELS = (30, 210, 2310, 30030, 510510)
ECM_T2_PAD = 0.05
SEPARATION = 0.6
MR_ROUNDS = 110
NEWTON_PP_IR = 2.0 ** 29
B_MIN_ECM = 32
SURV_DM = 10.0
NB_R = 1.0
LOG2_R6 = 6.0 * log2(21888242871839275222246405745257275088696311157297823662689037894645226208583)
LOG2U6 = 6.0 * log2(4965661367192848881)
QBINS = [(1 / 6, -0.1, -2.1), (1 / 6, 9.5, 1.2), (1 / 6, 15.85, 3.75), (1 / 6, 22.2, 6.35), (1 / 6, 29.0, 9.0), (1 / 6, 50.5, 18.5)]
QBINS_LO = [(-95.0, -55.0), (-10.0, -55.0), (0.0, -55.0), (8.0, -55.0), (14.0, -55.0), (20.0, -55.0)]
DAG_SURV_X = 1.0
BOOT_SETUP_IR = 2.0 ** 27
BOOT_VEC_IR = 2.0 ** 26
ROOT_FIXED_IR = 2.0 ** 70
BOOT_KEEP_IR = 8.0
ALPHA_F = -0.995
ALPHA_G = -0.946
BOUND_CELL = 24.0
SIEVE_LOG_RATIO = 2.0 * log(59.0 / 8.0)
SIEVE_HIT = 20.0
SCAN = 2.0
ZERO = 0.25
PAIR_SETUP = 2.0 ** 26.2
NODE_FIXED_IR = 2.0 ** 33
NORMS = 2.0 ** 20
TDIV = 2.0 ** 20
IDEAL = 2.0 ** 26
PRIME = 2.0 ** 23
use_new_sieve_hit = use_new_scan_zero = use_new_ideal = False
use_new_pair_setup = use_new_fix_lll = use_new_omega = True
TDIV20_PRIMES = 82025.0
FIX_LLL = 2.0 ** 40
OMEGA_BITS = max(1, B_MIN_ECM // 2)
_ECM_OMEGA = {}
TYPED_SIEVE_HIT, TYPED_SCAN, TYPED_ZERO, TYPED_PAIR_SETUP, TYPED_IDEAL, TYPED_FIX_LLL, TYPED_OMEGA_BITS = (SIEVE_HIT, SCAN, ZERO, PAIR_SETUP, IDEAL, FIX_LLL, OMEGA_BITS)
DESCBK_NEW = dict(SIEVE_HIT=TYPED_SIEVE_HIT, SCAN=TYPED_SCAN, ZERO=TYPED_ZERO, PAIR_SETUP=65888196.0, IDEAL=TYPED_IDEAL, FIX_LLL=960960331872.0, OMEGA_BITS=20)
if use_new_sieve_hit:
	SIEVE_HIT = DESCBK_NEW['SIEVE_HIT']
if use_new_scan_zero:
	SCAN = DESCBK_NEW['SCAN']
	ZERO = DESCBK_NEW['ZERO']
if use_new_pair_setup:
	PAIR_SETUP = DESCBK_NEW['PAIR_SETUP']
if use_new_ideal:
	IDEAL = DESCBK_NEW['IDEAL']
if use_new_fix_lll:
	FIX_LLL = DESCBK_NEW['FIX_LLL']
if use_new_omega:
	OMEGA_BITS = DESCBK_NEW['OMEGA_BITS']
DESCBK_TYPED = dict(SIEVE_HIT=TYPED_SIEVE_HIT, SCAN=TYPED_SCAN, ZERO=TYPED_ZERO, PAIR_SETUP=TYPED_PAIR_SETUP, IDEAL=TYPED_IDEAL, FIX_LLL=TYPED_FIX_LLL, OMEGA_BITS=TYPED_OMEGA_BITS)

def descbk_swap(state):
	"""Set the seven DESCBK descent constants: `state` is a dict of values, or a collection of names to put
    back to their typed values (all others take the DESCBK_NEW values). Returns the previous values."""
	global SIEVE_HIT, SCAN, ZERO, PAIR_SETUP, IDEAL, FIX_LLL, OMEGA_BITS
	previous = dict(SIEVE_HIT=SIEVE_HIT, SCAN=SCAN, ZERO=ZERO, PAIR_SETUP=PAIR_SETUP, IDEAL=IDEAL, FIX_LLL=FIX_LLL, OMEGA_BITS=OMEGA_BITS)
	new = state if isinstance(state, dict) else {k: (DESCBK_TYPED if k in state else DESCBK_NEW)[k] for k in DESCBK_TYPED}
	SIEVE_HIT, SCAN, ZERO, PAIR_SETUP, IDEAL, FIX_LLL, OMEGA_BITS = (new['SIEVE_HIT'], new['SCAN'], new['ZERO'], new['PAIR_SETUP'], new['IDEAL'], new['FIX_LLL'], new['OMEGA_BITS'])
	return previous
OMIT_HIST_RANGE = (328, 380)
KNAP_ON = True
BOOT_2GATE_ON = True
BOOT_2GATE_BMID = 146.0
BOOT_2GATE_TAU2 = 500
BOOT_CHARGE_BA = 2.0
SURV_ENVELOPE_D2 = 2.0
_B2G_NZ_CACHE = {}

def _build_boot_2gate_eval(lb, x_ea, b_mid, n_a, k_a, n_b, tau1, tau2, alpha_g, rho_tab):
	"""Builds the cached evaluator m_bits -> usable-mass for the 2-gate boot cascade: outward-rounded 0.5-bit DP over the four size segments [lb,x_ea],(x_ea,b_mid],(b_mid,n_a],(n_a,n_b] with at most k_a A-children, counting children against tau1 (Rung 1) and the >b_mid part against tau2 (Rung 2); the result sums DP mass times rho_tab (dimensionless expected usable count)."""
	key = (lb, x_ea, b_mid, n_a, k_a, n_b, tau1, tau2)
	nz_mass = _B2G_NZ_CACHE.get(key)
	if nz_mass is None:

		def _half_bit_cells(lo, hi):
			"""Splits [lo,hi] into half-bit cells; returns (lo2, hi2, log width) in half-bit units."""
			out = []
			cur = float(lo)
			while cur < hi - 1e-09:
				nxt = min(float(hi), floor(cur * 2.0) * 0.5 + 0.5)
				out.append((int(floor(cur * 2.0)), int(ceil(nxt * 2.0)), log(nxt / cur)))
				cur = nxt
			return out
		cells0, cells1, cells2, cells_b = (_half_bit_cells(lb, x_ea), _half_bit_cells(x_ea, b_mid), _half_bit_cells(b_mid, n_a), _half_bit_cells(n_a, n_b))
		len0, len1, len2 = (k_a * int(ceil(x_ea * 2.0)) + 1, int(tau1 * 2) + 1, int(tau2 * 2) + 1)

		def _count_dp(cells, k_max, len_max, use_hi):
			"""DP table dp[k][i]: weight of k cells whose half-bit lower (or upper, if use_hi) sizes sum to i."""
			dp = [[0.0] * len_max for _ in range(k_max + 1)]
			dp[0][0] = 1.0
			for k in range(1, k_max + 1):
				prev, cur = (dp[k - 1], dp[k])
				for lo_h, hi_h, wt in cells:
					step = hi_h if use_hi else lo_h
					for ix0 in range(len_max - step):
						if prev[ix0]:
							cur[ix0 + step] += wt * prev[ix0]
			return dp
		k2_max = min(k_a, int(tau2 // b_mid))
		dp0, dp1, dp2 = (_count_dp(cells0, k_a, len0, 0), _count_dp(cells1, k_a, len1, 1), _count_dp(cells2, k2_max, len2, 1))
		facts = [float(factorial(k)) for k in range(k_a + 1)]
		nz1 = [[(ix0, dp1[k][ix0] / facts[k]) for ix0 in range(len1) if dp1[k][ix0] > 0.0] for k in range(k_a + 1)]
		nz2 = [[(ix0, dp2[k][ix0] / facts[k]) for ix0 in range(len2) if dp2[k][ix0] > 0.0] for k in range(k2_max + 1)]
		nz2_b = []
		for k2 in range(k2_max + 1):
			row = [0.0] * len2
			fact_k = facts[k2]
			for _, hi_h, wt in cells_b:
				for ix0 in range(len2 - hi_h):
					if dp2[k2][ix0]:
						row[ix0 + hi_h] += dp2[k2][ix0] / fact_k * wt
			nz2_b.append([(ix0, row[ix0]) for ix0 in range(len2) if row[ix0] > 0.0])
		conv12 = [[0.0] * len1 for _ in range(k_a + 1)]
		for k2 in range(k2_max + 1):
			for k1 in range(k_a - k2 + 1):
				row = conv12[k1 + k2]
				k_tot = k1 + k2
				for nz2_sel, shift in ((nz2[k2], k_tot), (nz2_b[k2], k_tot + 1)):
					for ix2, val2 in nz2_sel:
						room = len1 - ix2
						for ix1, val1 in nz1[k1]:
							if ix1 < room:
								row[max(0, ix1 + ix2 - shift)] += val1 * val2
		cum0 = [[0.0] * len0 for _ in range(k_a + 1)]
		for k0 in range(k_a + 1):
			fact_k = facts[k0]
			for ix0 in range(len0):
				cum0[k0][ix0] = (cum0[k0 - 1][ix0] if k0 else 0.0) + dp0[k0][ix0] / fact_k
		tot = [0.0] * (len0 + len1)
		for k12 in range(k_a + 1):
			cum0_nz = [(ix0, cum0[k_a - k12][ix0]) for ix0 in range(len0) if cum0[k_a - k12][ix0] > 0.0]
			nz12 = [(ix0, conv12[k12][ix0]) for ix0 in range(len1) if conv12[k12][ix0] > 0.0]
			for ix0, val0 in cum0_nz:
				for ix12, val12 in nz12:
					tot[ix0 + ix12] += val0 * val12
		nz_mass = [(ix0, tot[ix0]) for ix0 in range(len0 + len1) if tot[ix0] > 0.0]
		_B2G_NZ_CACHE[key] = nz_mass
	inv_step = 1.0 / (lb * RHO_STEP)
	n_rho = len(rho_tab)

	@functools.lru_cache(None)
	def _eval_mass(m_bits):
		"""Usable mass of a boot vector of m_bits bits: sum over size-sum buckets of DP mass times a rho-table lower bound."""
		budget = m_bits + alpha_g
		acc = 0.0
		for ix0, coef in nz_mass:
			rem = budget - 0.5 * ix0
			if rem <= lb:
				acc += coef
			else:
				rho_ix = ceil(rem * inv_step)
				if rho_ix < n_rho:
					acc += coef * rho_tab[rho_ix]
		return acc
	return _eval_mass

def log2_pi_upper(lbits):
	"""log2 of an upper bound on the number of primes below 2^lbits (x/ln x * (1+1/ln x+2/ln^2 x))."""
	ln_x = lbits * ledger_tables.LN2
	return lbits - log2(ln_x) + log2(1.0 + 1.0 / ln_x + 2.0 / (ln_x * ln_x))

def mul_L(limbs):
	"""Instruction count (Ir) of one modular multiplication on `limbs` 64-bit limbs."""
	return 48.0 if limbs <= 2 else MONT5 if limbs <= 5 else 22.0 * limbs * limbs + 32.0 * limbs + 21.0

def mont_mul_ir_limbs(nbits):
	"""Returns (Ir per modular multiplication, limb count) for an nbits-bit modulus."""
	limbs = max(2, ceil(nbits / 64.0))
	return (mul_L(limbs), limbs)

def lehmer_gcd_ir(nbits):
	"""Ir of one Lehmer GCD on nbits-bit operands."""
	bits = nbits
	limbs = max(2, ceil(bits / 64.0))
	return 2.0 * bits * (23.0 * limbs + 23.0) + 4.0 * limbs + 10.0
gcd_ir = lehmer_gcd_ir

def pi_upper(x):
	"""Rosser-Schoenfeld-style upper bound 1.26 x/ln x on the number of primes up to x (7 for tiny x)."""
	return 1.26 * x / log(x) if x >= 17 else 7.0

def prime_powers_upper(x):
	"""Number of prime powers charged to ECM stage 1 up to x: pi_upper(x)+2 sqrt(x)."""
	return pi_upper(x) + 2.0 * sqrt(x)

@functools.lru_cache(None)
def _stage_ops(b1, b2, wheel):
	"""ECM stage-1/2 operation counts for bounds (b1,b2) and a given wheel: returns (1.1*(s1+s2), s1 ops, s2 ops, phi(wheel)/2, number of giant steps)."""
	wh = wheel
	s1_ops = ceil(1.5 * b1) * 11
	phi_w = wh
	for pr in (2, 3, 5, 7, 11, 13, 17):
		if wh % pr == 0:
			phi_w = phi_w // pr * (pr - 1)
	half_phi = phi_w // 2
	n_giant = ceil(b2 / wh) + 1
	s2_ops = 6 * (wh // 2 + n_giant) + 3 * half_phi * n_giant if b2 > b1 else 0
	return (1.1 * (s1_ops + s2_ops), s1_ops, s2_ops, half_phi, n_giant)

def _conv(a, b):
	"""Full convolution of two float lists, trimming leading/trailing zeros and using math.sumprod per output coefficient."""
	len_a, len_b = (len(a), len(b))
	out = [0.0] * (len_a + len_b - 1)
	a_lo = 0
	while a_lo < len_a and a[a_lo] == 0.0:
		a_lo += 1
	if a_lo == len_a:
		return out
	a_hi = len_a - 1
	while a_hi > a_lo and a[a_hi] == 0.0:
		a_hi -= 1
	b_lo = 0
	while b_lo < len_b and b[b_lo] == 0.0:
		b_lo += 1
	if b_lo == len_b:
		return out
	b_hi = len_b - 1
	while b_hi > b_lo and b[b_hi] == 0.0:
		b_hi -= 1
	short = a[a_lo:a_hi + 1]
	long = b[b_lo:b_hi + 1]
	n_s, n_l = (len(short), len(long))
	if n_s > n_l:
		short, long = (long, short)
		n_s, n_l = (n_l, n_s)
	short_rev = short[::-1]
	sumprod = math.sumprod
	offset = a_lo + b_lo
	for pos in range(n_s + n_l - 1):
		lo_i = 0 if pos < n_l else pos - n_l + 1
		hi_i = pos if pos < n_s - 1 else n_s - 1
		out[offset + pos] = sumprod(short_rev[n_s - 1 - hi_i:n_s - lo_i], long[pos - hi_i:pos - lo_i + 1])
	return out
B1_GRID = tuple(sorted({int(round(2.0 ** (h / 2.0))) for h in range(12, 74)}))
_SMOOTH_CACHE = {}
_ECM_BEST_C = {}

@functools.lru_cache(None)
def stage2_intervals(b1, b2, steps=256):
	"""Splits [log2 b1, log2 b2] into `steps` equal intervals; returns (log2 b1, tuple of (lo, hi, log(hi/lo)), suffix sums of the log widths)."""
	n_steps = steps
	lg_b1, lg_b2 = (log2(b1), log2(b2))
	if lg_b2 <= lg_b1:
		return (lg_b1, (), ())
	width = (lg_b2 - lg_b1) / n_steps
	ivs = tuple(((lg_b1 + width * k, lg_b1 + width * (k + 1), log((lg_b1 + width * (k + 1)) / (lg_b1 + width * k))) for k in range(n_steps)))
	suffix = [0.0] * (n_steps + 1)
	for k in range(n_steps - 1, -1, -1):
		suffix[k] = suffix[k + 1] + ivs[k][2]
	return (lg_b1, ivs, tuple(suffix))
_INTERVALS_CACHE = {}

def _intervals_cols(b1, b2, steps):
	"""Cached column-wise (lo, hi, log width) tuples of stage2_intervals(b1,b2,steps)."""
	key = (b1, b2, steps)
	cols = _INTERVALS_CACHE.get(key)
	if cols is None:
		lg_b1, ivs, suffix = stage2_intervals(b1, b2, steps)
		if ivs:
			cols = (lg_b1, tuple((lo for lo, _, _ in ivs)), tuple((hi for _, hi, _ in ivs)), tuple((lw for _, _, lw in ivs)), suffix)
		else:
			cols = (lg_b1, (), (), (), suffix)
		_INTERVALS_CACHE[key] = cols
	return cols

def ecm_p_smooth(fbits, b1, b2, rt, hi=False, steps=256):
	"""Probability that a ~(fbits - log2 12)-bit group order is B1/B2-smooth (stage 1 + large-prime stage 2), by a Dickman rho-table integral; hi=True rounds up (upper bound), else down (lower bound). Cached; returns a value below 1."""
	fb = fbits
	use_hi = hi
	key = (round(fb, 6), b1, b2, use_hi)
	res = _SMOOTH_CACHE.get(key)
	if res is not None:
		return res
	grp_bits = fb - log2(TORSION)
	lg_b1, los, his, logw, suffix = _intervals_cols(b1, b2, steps)
	n_rt = len(rt)
	u0 = grp_bits / lg_b1
	_sumprod = math.sumprod
	if use_hi:
		_floor = floor
		if u0 <= 1.0:
			prob = 1.0
		else:
			rt_ix = _floor(u0 / RHO_STEP)
			prob = rt[rt_ix] if rt_ix + 1 < n_rt else 1.0 / factorial(_floor(u0))
		if his:
			inv_step = 1.0 / (lg_b1 * RHO_STEP)
			n_iv = len(his)
			p_minus_b1 = grp_bits - lg_b1
			if his[0] >= p_minus_b1:
				prob += suffix[0]
			else:
				n_full = n_iv if his[-1] < p_minus_b1 else bisect_ix(p_minus_b1, his)
				rt_lim = lg_b1 * RHO_STEP * (n_rt - 1)
				if grp_bits - his[0] < rt_lim:
					prob += _sumprod(map(rt.__getitem__, map(_floor, map(operator.mul, map(operator.sub, itertools.repeat(grp_bits), his[:n_full]), itertools.repeat(inv_step)))), logw[:n_full])
				else:
					for i in range(n_full):
						rem = grp_bits - his[i]
						rt_ix2 = _floor(rem * inv_step)
						prob += (rt[rt_ix2] if rt_ix2 < n_rt else 1.0 / factorial(_floor(rem / lg_b1))) * logw[i]
				if n_full < n_iv:
					prob += suffix[n_full]
	else:
		_ceil = ceil
		if u0 <= 1.0:
			prob = 1.0
		else:
			rt_ix = _ceil(u0 / RHO_STEP)
			prob = rt[rt_ix] if rt_ix + 1 < n_rt else 0.0
		if los:
			inv_step = 1.0 / (lg_b1 * RHO_STEP)
			rt_lim = lg_b1 * RHO_STEP * (n_rt - 1)
			n_iv = len(los)
			p_minus_b1 = grp_bits - lg_b1
			if los[0] >= p_minus_b1:
				prob += suffix[0]
			else:
				n_full = n_iv if los[-1] < p_minus_b1 else bisect_ix(p_minus_b1, los)
				if grp_bits - los[0] <= rt_lim:
					prob += _sumprod(map(rt.__getitem__, map(_ceil, map(operator.mul, map(operator.sub, itertools.repeat(grp_bits), los[:n_full]), itertools.repeat(inv_step)))), logw[:n_full])
				else:
					for i in range(n_full):
						rem = grp_bits - los[i]
						if rem <= rt_lim:
							prob += rt[_ceil(rem * inv_step)] * logw[i]
				if n_full < n_iv:
					prob += suffix[n_full]
	res = min(prob, 1.0 - 1e-15)
	_SMOOTH_CACHE[key] = res
	return res

def bisect_ix(val, arr):
	"""bisect_left of val in a sorted array."""
	return bisect.bisect_left(arr, val)

def isolation_factor(fbits, b1, rt):
	"""Isolation factor 1 - rho(u-2)/rho(u) * 2/(sqrt(B1) ln sqrt(B1)): probability-like correction that the target prime, not a cofactor, is found by the curve."""
	gb = fbits - log2(TORSION)
	u = gb / log2(b1)
	n_rt = len(rt)
	u_m2 = max(u - 2.0, 1.0)
	rho_lo = 1.0 if u_m2 <= 1.0 else rt[floor(u_m2 / RHO_STEP)] if floor(u_m2 / RHO_STEP) + 1 < n_rt else 1.0 / factorial(floor(u_m2))
	rho_hi = 1.0 if u <= 1.0 else rt[ceil(u / RHO_STEP)] if ceil(u / RHO_STEP) < n_rt else 0.0
	sqrt_b1 = sqrt(b1)
	return max(0.0, 1.0 - rho_lo / max(rho_hi, 1e-300) * 2.0 / (sqrt_b1 * log(sqrt_b1)))

def modinv_ir(nbits):
	"""Ir of one modular inversion on nbits-bit operands."""
	bits = nbits
	limbs = max(1, ceil(bits / 64.0))
	return 2.0 * bits * (48.0 * limbs + 41.0) + 10.0 * limbs + 10.0
_BRANCH_CAPS_CACHE = {}

@functools.lru_cache(None)
def branch_caps_all(nbits, b_min=B_MIN_ECM, l_min=2):
	"""Worst-case (max over product-tree split branches) cost tuple for an nbits-bit modulus: (mul Ir, GCD Ir, inversion Ir, 64-bit words of the doubled modulus, limbs); cached per (b_min,l_min)."""
	lmin = l_min
	top = int(ceil(nbits)) - 1
	thr = max(1, int(b_min) - 1)
	key = (thr, lmin)
	tab = _BRANCH_CAPS_CACHE.get(key)
	if tab is None or len(tab) <= top:
		n_max = max(top, 2048)

		def cost5(bits):
			"""Base cost tuple (mul Ir, GCD Ir, inversion Ir, words, limbs) at `bits` bits with at least l_min limbs."""
			limbs = max(lmin, bits + 63 >> 6)
			return (mul_L(limbs), lehmer_gcd_ir(bits), modinv_ir(bits), 2 * bits + 20 + 63 >> 6, limbs)
		base5 = [cost5(sz) for sz in range(n_max + 2)]
		cap_mul = [0.0] * (n_max + 1)
		cap_gcd = [0.0] * (n_max + 1)
		cap_inv = [0.0] * (n_max + 1)
		cap_words = [0] * (n_max + 1)
		cap_limbs = [0] * (n_max + 1)
		for bits in range(n_max + 1):
			if bits < thr:
				cap_mul[bits], cap_gcd[bits], cap_inv[bits], cap_words[bits], cap_limbs[bits] = base5[max(1, bits + 1)]
				continue
			bits1 = bits + 1
			v_mul, v_gcd, v_inv, v_words, v_limbs = base5[bits1]
			rest = bits - thr
			if rest >= thr:
				splits = [thr]
				for gi in range(1, (bits1 >> 5) + 2):
					s32 = gi << 5
					for split in (s32 - 11, s32 - 10, s32 - 1, s32):
						if thr < split <= rest:
							splits.append(split)
				for split in splits:
					s_mul, s_gcd, s_inv, s_words, s_limbs = base5[split + 1]
					other = bits - split
					cand = s_mul + cap_mul[other]
					if cand > v_mul:
						v_mul = cand
					cand = s_gcd + cap_gcd[other]
					if cand > v_gcd:
						v_gcd = cand
					cand = s_inv + cap_inv[other]
					if cand > v_inv:
						v_inv = cand
					cand = s_words + cap_words[other]
					if cand > v_words:
						v_words = cand
					cand = s_limbs + cap_limbs[other]
					if cand > v_limbs:
						v_limbs = cand
			cap_mul[bits], cap_gcd[bits], cap_inv[bits], cap_words[bits], cap_limbs[bits] = (v_mul, v_gcd, v_inv, v_words, v_limbs)
		tab = [(cap_mul[ix], cap_gcd[ix], cap_inv[ix], cap_words[ix], cap_limbs[ix]) for ix in range(n_max + 1)]
		_BRANCH_CAPS_CACHE[key] = tab
	return tab[max(0, top)]
_NTT_TABLE = []

@functools.lru_cache(None)
def _ntt_ratio_max(lo, hi):
	"""Max over word sizes in [lo,hi] of NTT3 cost per word (endpoints plus tabulated sizes 2^h+1, 3*2^(h-1)+1)."""
	_ntt3_cost, _bisect_left, _q_keys, _q_ratios = _NTT_TABLE
	ratio = max(_ntt3_cost(lo) / float(lo), _ntt3_cost(hi) / float(hi))
	i_lo = _bisect_left(_q_keys, lo)
	i_hi = _bisect_left(_q_keys, hi + 1)
	if i_lo < i_hi:
		seg_max = max(_q_ratios[i_lo:i_hi])
		if seg_max > ratio:
			ratio = seg_max
	return ratio

@functools.lru_cache(None)
def poly_mul_ir(d, nb, mul_tree, s_sum_max, l_sum_max):
	"""Ir of one product-tree node multiplying two degree-d polynomials over nb-bit moduli: min(schoolbook, Kronecker-NTT3) estimate."""
	l_sum = l_sum_max
	mul = mul_tree
	if not _NTT_TABLE:
		import bisect as _bisect_mod
		qs = sorted(((sz, ledger.ntt3_F(sz) / float(sz)) for e in range(2, 54) for sz in ((1 << e) + 1, (3 << e - 1) + 1)))
		_NTT_TABLE.extend((ledger.ntt3_F, _bisect_mod.bisect_left, [k for k, _ in qs], [r for _, r in qs]))
	_ntt3_cost, _bisect_left, _q_keys, _q_ratios = _NTT_TABLE
	school_ir = float((d + 1) * (d + 1)) * (mul + 8.0 * l_sum + 12.0)
	ntt_words = 2 * (d + 1) * ceil((2 * nb + 20) / 64.0)
	ntt_words_min = 2 * (d + 1) * ceil((2 * B_MIN_ECM + 20) / 64.0)
	assert 1 << max(2, ceil(log2(ntt_words))) < 1 << 54 and d + 2 <= 1 << 20
	ntt_ratio = _ntt_ratio_max(ntt_words_min, ntt_words)
	ntt_ir = 2 * (d + 1) * s_sum_max * (ntt_ratio + 20.0) + (2 * d + 1) * (2.0 * mul + 20.0 * l_sum)
	return min(school_ir, ntt_ir)

@functools.lru_cache(None)
def _ptree_tree_ir(d, nb, mul_tree, s_sum_max, l_sum_max):
	"""Ir of a full product tree of depth log2(d): recursive halves plus poly_mul_ir at each node."""
	l_sum = l_sum_max
	s_sum = s_sum_max
	mul = mul_tree
	if d <= 1:
		return 0.0
	half = d // 2
	return _ptree_tree_ir(half, nb, mul, s_sum, l_sum) + _ptree_tree_ir(d - half, nb, mul, s_sum, l_sum) + poly_mul_ir(d - half, nb, mul, s_sum, l_sum)

@functools.lru_cache(None)
def _ecm_wbest(b1, b2, nbits, mul_ir, gcd_ir, inv_ir, words, limbs, omega, addsub_ir):
	"""Cheapest ECM stage-2 cost (Ir per curve) over the allowed wheels, as min of the standard baby-giant method and the Kronecker-NTT3 multipoint-evaluation method; returns (Ir, wheel)."""
	best_ir = float('inf')
	best_wheel = 0
	for wheel in WHEELS:
		if wheel > b1:
			break
		_, __, ___, half_phi, n_giant = _stage_ops(b1, b2, wheel)
		lg_hphi = ceil(log2(max(2, half_phi)))
		std_ir = 1.15 * ((wheel // 2 + n_giant) * (6.0 * mul_ir + 6.0 * addsub_ir) + half_phi * n_giant * (3.0 * mul_ir + addsub_ir)) + (n_giant + 2 * lg_hphi * omega) * gcd_ir
		blk = min(half_phi, n_giant)
		n_blk = ceil(max(half_phi, n_giant) / float(blk))
		n_poly = 1 + ceil(n_giant / float(blk))
		mpe_setup_ir = 1.15 * ((wheel // 2 + n_giant) * (6.0 * mul_ir + 6.0 * addsub_ir) + 4.0 * (half_phi + n_giant) * mul_ir) + n_poly * inv_ir + 2.0 * lg_hphi * omega * gcd_ir
		tree_ir = _ptree_tree_ir(blk, nbits, mul_ir, words, limbs)
		top_mul_ir = poly_mul_ir(blk, nbits, mul_ir, words, limbs)
		mpe_tree_ir = 1.15 * (tree_ir + n_blk * (3.0 * tree_ir + 4.0 * top_mul_ir + blk * (mul_ir + 4.0 * limbs)))
		lg_ngiant = ceil(log2(max(2, n_giant)))
		mpe_ir = mpe_setup_ir + mpe_tree_ir + (n_giant + 3.0 * omega * half_phi) * mul_ir + (1 + (2 * lg_ngiant + 1 + 2 * lg_hphi) * omega) * gcd_ir
		stage2_ir = mpe_ir if mpe_ir < std_ir else std_ir
		if stage2_ir < best_ir:
			best_ir = stage2_ir
			best_wheel = wheel
	return (best_ir, best_wheel)

def _ecm_best(fbits, nbits, success, rt):
	"""Optimal ECM schedule (B1 from B1_GRID, B2 = B1*k, wheel) to find a fbits-bit prime in an nbits-bit modulus with the given success probability: returns (total Ir, B1, B2, wheel, p1_eff) or None; cached."""
	key = (round(float(fbits), 6), int(ceil(nbits)), float(success), OMEGA_BITS)
	cached = _ECM_BEST_C.get(key)
	if cached is not None:
		return cached
	fb_pad = round(key[0] + ECM_T2_PAD, 4)
	nb = key[1]
	mul_ir, gcd_ir, inv_ir, words, limbs = branch_caps_all(nb, B_MIN_ECM, 2)
	limbs_nb = max(2, ceil(nb / 64.0))
	mul_nb_ir = mul_L(limbs_nb)
	omega = nb // OMEGA_BITS
	_ECM_OMEGA[key] = omega
	mr_ir = (2.0 * MR_ROUNDS * (nb + omega) + 8.0 / 3.0 * omega * nb) * mul_nb_ir
	fixed_ir = 2 * omega * NEWTON_PP_IR + mr_ir
	addsub_ir = 12.0 * limbs + 12.0 * omega
	log_fail = log1p(-key[2])
	best = None
	best_ir = float('inf')
	for b1 in B1_GRID:
		n_pp = prime_powers_upper(b1)
		s1_ir = 1.1 * ceil(1.5 * b1) * (11.0 * mul_ir + 10.0 * addsub_ir) + n_pp * gcd_ir
		if s1_ir + fixed_ir >= best_ir:
			continue
		iso = isolation_factor(fb_pad, b1, rt)
		if iso <= 0.0:
			continue
		p_est = ecm_p_smooth(fb_pad, b1, b1 * 3000, rt, False) * iso * SEPARATION
		if p_est <= 1e-12 or ceil(log_fail / log1p(-p_est)) * s1_ir + fixed_ir >= best_ir:
			continue
		for b2_mult in (3000, 1000, 500, 300, 200, 100, 50, 30, 10, 1):
			b2 = b1 * b2_mult
			p1_eff = ecm_p_smooth(fb_pad, b1, b2, rt, False) * iso * SEPARATION
			if p1_eff <= 1e-12:
				break
			n_curves = ceil(log_fail / log1p(-p1_eff))
			if n_curves * s1_ir + fixed_ir >= best_ir:
				break
			if b2_mult == 1:
				total_ir = n_curves * s1_ir + fixed_ir
				if total_ir < best_ir:
					best_ir = total_ir
					best = (total_ir, b1, b2, 0, p1_eff)
			elif b1 >= WHEELS[0]:
				s2_ir, s2_wheel = _ecm_wbest(b1, b2, nb, mul_ir, gcd_ir, inv_ir, words, limbs, omega, addsub_ir)
				total_ir = n_curves * (s1_ir + s2_ir) + fixed_ir
				if total_ir < best_ir:
					best_ir = total_ir
					best = (total_ir, b1, b2, s2_wheel, p1_eff)
	_ECM_BEST_C[key] = best
	return best

def boot_gate_knapsack(rows, vals, LB, x_ea, nA, nB, kA, tau):
	"""Exact integer DP maximum of a per-row cost vector over admissible boot roots (at most kA A-children in [LB,nA) charging floor(lo) against tau beyond x_ea, plus at most one B child in [nA,nB)); returns (Fraction maximum, dict(A=chosen child rows, B=B-child row))."""
	vl = vals
	k_a = kA
	n_a = nA
	rows_ = rows
	n_rows = len(rows_)
	assert n_rows and rows_[0][0] == LB and (LB <= x_ea <= n_a < nB) and all((rows_[x][1] == rows_[x + 1][0] for x in range(n_rows - 1))) and (rows_[-1][1] >= nB) and (len(vl) == n_rows) and all((x >= 0 for x in vl))
	ratios = [float(x).as_integer_ratio() for x in vl]
	den_bits = max((x.bit_length() - 1 for y, x in ratios))
	ival = [num << den_bits - den.bit_length() + 1 for num, den in ratios]
	items = []
	best_v = -1
	for wt, val, ix in sorted(((0 if x < x_ea else floor(x), -ival[y], y) for y, (x, z) in enumerate(rows_) if x < n_a)):
		if -val > best_v:
			items.append((wt, -val, ix))
			best_v = -val
	cap = floor(tau)
	dp = [[0] * (cap + 1)]
	for k in range(k_a):
		prev = dp[-1]
		cur = prev[:]
		for wt, val, ix in items:
			cur[wt:] = [cv if cv > pv + val else pv + val for cv, pv in zip(cur[wt:], prev)]
		dp.append(cur)
	best = dp[k_a][cap]
	b_row = None
	for ix, (lo, hi) in enumerate(rows_):
		if hi > n_a and lo < nB:
			wt = floor(max(lo, n_a))
			if wt <= cap and dp[k_a][cap - wt] + ival[ix] > best:
				best = dp[k_a][cap - wt] + ival[ix]
				b_row = ix
	rem = cap - (floor(max(rows_[b_row][0], n_a)) if b_row is not None else 0)
	chosen = []
	for lvl in range(k_a, 0, -1):
		for wt, val, ix in items:
			if wt <= rem and dp[lvl - 1][rem - wt] + val == dp[lvl][rem]:
				chosen.append(ix)
				rem -= wt
				break
	assert sum((ival[x] for x in chosen)) + (ival[b_row] if b_row is not None else 0) == best
	return (Fraction(best, 1 << den_bits), dict(A=chosen, B=b_row))

def float_ceil(x):
	"""Smallest float >= the exact Fraction x (rounds the float conversion outward)."""
	fl = float(x)
	return math.nextafter(fl, math.inf) if Fraction(fl) < x else fl

def evaluate_descent(desc_data, rho_fn, fft_F_fn, gbatch_cost_fn, pbits_fn, log2_rels, peel_h, nf_main=405.0, ng_main=469.0, b3_skip=0.0):
	"""Stage-4 descent + boot ledger: evaluates the 62-row plan59 DAG (per-node usable mass mu, p0, phi, work W in Ir, c_det, ECM-vs-sieve mode) and the Wald i.i.d. boot over the stored 256-lattice boot_dp records (E, W, Q, K statistics, 2-gate ECM cascade, survival and first-moment checks, gate knapsack); returns the dict of descent/boot numbers incl. two_log (log2 of the 2x expected work in 20000-Ir units), two_dag, two_boot_exp."""
	pbits_f = pbits_fn
	rho_f = rho_fn
	dd = desc_data
	lb = 59.0
	c6_orbit = 6
	cells = {int(key): val for key, val in dd['cells'].items()}
	omit_law = dd['omitted_law']
	base_prim = dd['base_prim_c6']
	plan = dd['plan59']
	boot_cfg = tuple(dd['boot'])
	ea_cfg = tuple(dd['ea'])
	rho_tab = getattr(rho_f, '__globals__', {}).get('rho_tab_1024', lambda: [rho_f(i * RHO_STEP) for i in range(32770)])()

	def rho_lower(u):
		"""Lower bound on rho(u): rho_tab at ceil(u/RHO_STEP) (1 if u<=1, 0 beyond the table)."""
		if u <= 1.0:
			return 1.0
		ix = ceil(u / RHO_STEP)
		return rho_tab[ix] if ix < len(rho_tab) else 0.0

	def rho_upper(u):
		"""Upper bound on rho(u): rho_tab at floor(u/RHO_STEP), falling back to 1/floor(u)! beyond the table."""
		if u <= 1.0:
			return 1.0
		ix = floor(u / RHO_STEP)
		if ix + 1 >= len(rho_tab):
			return 1.0 / factorial(floor(u))
		return rho_tab[ix]

	def rho_lower_ratio(rem, base):
		"""Lower bound on rho(rem/base) via the ceil index of rem/(base*RHO_STEP)."""
		ix = ceil(rem / (base * RHO_STEP))
		return 1.0 if ix <= 0 else rho_tab[ix] if ix < len(rho_tab) else 0.0

	def rho_ratio(u, t):
		"""Ratio rho(u-t)/rho(u), the conditional smoothness gain from removing a t-sized factor (0 if rho(u)=0)."""
		den = rho_f(u)
		return rho_f(u - t) / den if den > 0.0 else 0.0

	def ecm_cost(fbits, nbits, success=0.999):
		"""Ir of the optimal ECM schedule for a fbits-bit prime in an nbits-bit cofactor (index 0 of _ecm_best)."""
		return _ecm_best(fbits, nbits, success, rho_tab)[0]

	def ecm_cost_range(lo_bits, hi_bits, nbits, success=0.999, step=6.0):
		"""ECM Ir for the range (lo_bits, hi_bits]: ecm_cost at hi_bits if hi_bits exceeds lo_bits, else 0."""
		hb = hi_bits
		return ecm_cost(hb, nbits, success) if hb > lo_bits + 1e-09 else 0.0

	@functools.lru_cache(None)
	def batch_gcd_cost(fbits, nbits, log2_batch):
		"""Cached batch-GCD cost (Ir) over the product of all primes below 2^fbits against an nbits-bit cofactor, optimized over the tree depth L<=log2 logS; returns (Ir incl. one GCD and 12 Montgomery mults, best L)."""
		nb = nbits
		limbs = max(1, ceil(nb / 64.0))
		prod_bits = pbits_f(0, fbits, 1.0)
		lv_max = max(0, min(ceil(log2((ceil(prod_bits / 64.0) + 1) / limbs)), int(log2_batch)))
		best, best_lv = (None, 0)
		for lv in range(0, lv_max + 1):
			cost = gbatch_cost_fn(prod_bits, leaf=limbs, L=lv)
			if best is None or cost < best:
				best, best_lv = (cost, lv)
		return (best + gcd_ir(nb) + 12.0 * mont_mul_ir_limbs(nb)[0], best_lv)

	def strip_price(fbits, nbits, Ns):
		"""strip_price: batch-strip Ir per cofactor, batch_gcd_cost*(1+2^L/Ns) for Ns cofactors (partial-batch penalty)."""
		n_eff = max(Ns, 1.0)
		cost, lv = batch_gcd_cost(fbits, nbits, log2(n_eff))
		return cost * (1.0 + 2.0 ** lv / max(Ns, 1e-300))

	def prime_tree_ir(x_bits):
		"""Ir of building the product tree of all primes up to 2^x_bits (64-bit leaves; FFT multiply at each level)."""
		return sum((2.0 ** (x_bits - 6.0 + 0.53 - lvl - 1) * (fft_F_fn(2.0 ** (lvl + 1)) + 3.0 * 2.0 ** (lvl + 1)) for lvl in range(ceil(x_bits - 6.0 + 0.53))))

	@functools.lru_cache(None)
	def child_polys(n, base, iA, mesh, kmax=16):
		"""Cached polynomial tables (n_small, n_big in {0,1}) -> coefficients: distribution of the total log-size (in mesh steps of width dx) of n_small small children (cells below iA) and optionally one big child (cells >= iA), from exp-series convolutions of log1p(dx/(base+i dx)); returns (table, dx)."""
		ncell = mesh
		b0 = base
		dx = (n - b0) / ncell
		log_lo = [log1p(dx / (b0 + i * dx)) if i < iA else 0.0 for i in range(ncell)]
		log_hi = [log1p(dx / (b0 + i * dx)) if i >= iA else 0.0 for i in range(ncell)]
		pw = [[1.0]]
		for k in range(1, kmax + 1):
			pw.append([c / k for c in _conv(pw[-1], log_lo)])
		hi_pows = [[1.0], log_hi]
		table = {}
		for kk in range(kmax + 1):
			for jj in range(2):
				table[kk, jj] = pw[kk] if jj == 0 else _conv(pw[kk], hi_pows[1])
		return (table, dx)

	@functools.lru_cache(None)
	def usable_lo_table(m_bits, base, n, iA, mesh, alpha, kmax=16):
		"""Cached lower bound on the probability that an m_bits cofactor splits into at most k children of the allowed cell types: returns cumulative tables [k][n_big] using rho_lower."""
		kk = kmax
		b0 = base
		tbl, dx = child_polys(n, b0, iA, mesh, kk)
		acc = [[0.0, 0.0] for _ in range(kk + 1)]
		n_rho = len(rho_tab)
		for (n_small, n_big), poly in tbl.items():
			n_ch = n_small + n_big
			imax = min(len(poly) - 1, int(floor((m_bits - n_ch * dx - n_ch * b0) / dx))) if dx > 0 else len(poly) - 1
			if imax < 0:
				continue
			y0 = (m_bits - n_ch * b0 + alpha) / (b0 * RHO_STEP)
			zstep = dx / (b0 * RHO_STEP)
			tot = 0.0
			for j in range(imax + 1):
				if poly[j]:
					ix = ceil(y0 - j * zstep)
					tot += poly[j] * (1.0 if ix <= 0 else rho_tab[ix] if ix < n_rho else 0.0)
			acc[n_small][n_big] = tot
		cum = [[0.0, 0.0] for _ in range(kk + 1)]
		for n_big in range(2):
			run = 0.0
			for n_small in range(kk + 1):
				run += acc[n_small][n_big]
				cum[n_small][n_big] = run
		return tuple((tuple(row) for row in cum))

	def usable_lo(m_bits, base, n, iA, kA, kB, mesh, alpha):
		"""Lower bound on the usable mass of an m_bits-bit norm for kA small and kB big children (mu factor of one side); uses rho_lower when n<=base."""
		alpha_ = alpha
		b0 = base
		m_bits = ceil(m_bits)
		if n <= b0:
			return rho_lower((m_bits + alpha_) / b0)
		tbl = usable_lo_table(m_bits, b0, n, iA, mesh, alpha_, kA)
		return tbl[kA][0] + (tbl[kA][1] if kB else 0.0)

	def usable_hi(m_bits, base, n, iA, kA, kB, mesh, alpha):
		"""Upper-bound analog of usable_lo (floor/rho_upper, capped at 1): usable mass for kA/kB children of an m_bits norm."""
		alpha_ = alpha
		b0 = base
		m_bits = floor(m_bits)
		if n <= b0:
			return rho_upper((m_bits + alpha_) / b0)
		tbl, dx = child_polys(n, b0, iA, mesh, kA)
		acc = 0.0
		for (n_small, n_big), poly in tbl.items():
			if n_small > kA or (n_big and (not kB)):
				continue
			n_ch = n_small + n_big
			for j, coef in enumerate(poly):
				if coef and n_ch * b0 + j * dx <= m_bits:
					rem_bits = (m_bits - (n_ch * b0 + j * dx) - n_ch * dx + alpha_) / b0
					acc += coef * (1.0 if rem_bits <= 1.0 else rho_upper(rem_bits))
		return min(acc, 1.0)

	def surv_prob(m_bits, base, tau):
		"""Upper bound min(1, 2*psurv512) on the probability that an m_bits number has a base-rough part within tau bits (survivor of the early abort)."""
		if tau <= 0:
			return 0.0
		if tau >= m_bits:
			return 1.0
		return min(1.0, 2.0 * psurv512_descent(floor(m_bits), base, tau, 512))
	both_counted = max(0.0, omit_law['f'][3] + omit_law['g'][3] - 1.0)
	counted_frac = both_counted * base_prim

	def omitted_ratio(side, m_bits, n, iA, kA, kB, alpha, slack):
		"""Ratio of the omitted-law mass (norm excess beyond the slack, histogram plus 64-bit tail bins) to the usable mass, for one side ('f' or 'g')."""
		alpha_ = alpha
		slack_ix = int(floor((slack - 1.0 - m_bits / 128.0) * 4))
		norm, hist_omit, tail_omit, counted = omit_law[side]
		usable_hi_drop = lambda drop: usable_hi(max(m_bits - drop, 1.0), lb, n, iA, kA, kB, 96, alpha_) if m_bits - drop > 1.0 else 1.0
		omit_mass = sum(hist_omit[max(0, slack_ix - OMIT_HIST_RANGE[0]):]) * usable_hi_drop(128.0) + sum((wt * usable_hi_drop(64.0 * j) for j, wt in enumerate(tail_omit, 2)))
		return omit_mass / (usable_lo(m_bits, lb, n, iA, kA, kB, 96, alpha_) * norm)

	def counted_after_omit(nf, ng, n, iA, kA, kB, slack):
		"""Counted fraction after omissions: max(0, 1 - omitted_f - omitted_g) * counted_frac."""
		slack_ = slack
		om_f = omitted_ratio('f', ceil(nf), n, iA, kA, kB, ALPHA_F, slack_)
		om_g = omitted_ratio('g', ceil(ng), n, iA, kA, kB, ALPHA_G, slack_)
		return max(0.0, 1.0 - om_f - om_g) * counted_frac

	@functools.lru_cache(None)
	def peel_miss(u4, u_main, bskip=0.0):
		"""Cached peel-miss mass: sum over 0.1-bit prime-size bins in [30,lb) of rho-ratio density times the probability exp(-lambda(1-peel)) that a prime of that size has no relation left after peeling (b3 skip adds probability for bins >= 55 bits)."""
		skip = bskip
		u4_q = u4 / 4.0
		mass = 0.0
		for e10 in range(300, int(10 * lb)):
			bits = e10 / 10.0
			bits_hi = bits + 0.1
			lam = 2.0 ** (log2_rels - bits_hi) * c6_orbit * rho_ratio(u_main, bits_hi / lb)
			p_miss = exp(-lam * (1.0 - (peel_h if e10 >= 544 else 0.4)))
			if skip > 0.0 and e10 >= 550:
				p_miss = min(1.0, p_miss + skip)
			mass += rho_ratio(u4_q, bits_hi / lb) * log(bits_hi / bits) * p_miss
		return mass
	u_main_f, u_main_g = (nf_main / lb, ng_main / lb)

	def boot_miss_prob(nf, ng):
		"""Boot miss probability for norm sizes nf, ng: peel_miss(f) + peel_miss(g) (dimensionless)."""
		return (peel_miss(ceil(4.0 * nf / lb), u_main_f, 0.0) if nf else 0.0) + (peel_miss(ceil(4.0 * ng / lb), u_main_g, b3_skip) if ng else 0.0)
	n_pair_setups = 2.0 * 2.0 ** log2_pi_upper(lb)
	qbin_f_max = max((x[1] for x in QBINS))
	qbin_g_max = max((x[2] for x in QBINS))
	w_node = {}
	phi_node = {}
	cdet_node = {}
	node_info = {}

	def max_w_below(side, lim):
		"""Max work W (Ir) over already-evaluated DAG nodes of the given side with m_hi < lim."""
		return max([val for (nd, sd), val in w_node.items() if sd == side and nd[0] < lim - 1e-09] + [0.0])

	def max_phi_below(side, lim):
		"""Max failure probability phi over already-evaluated DAG nodes of the given side with m_hi < lim."""
		return max([val for (nd, sd), val in phi_node.items() if sd == side and nd[0] < lim - 1e-09] + [0.0])

	def max_cdet_below(side, lim):
		"""Max deterministic count c_det over already-evaluated DAG nodes of the given side with m_hi < lim."""
		return max([val for (nd, sd), val in cdet_node.items() if sd == side and nd[0] < lim - 1e-09] + [0.0])
	for m_hi, m_lo, side, child_max, i_split, ka_row, kb_row, row, _ in plan:
		assert child_max <= m_hi and (child_max < m_hi or (ka_row == 0 and kb_row == 0)), f'non-decreasing DAG edge at ({m_hi},{side})'
		child_f = float(child_max)
		log2_cells = log2(cells[row])
		coord_lo = (m_lo + log2_cells) / 12.0
		coord_hi = (m_hi + log2_cells) / 12.0
		dx_child = (child_f - lb) / 96 if child_f > lb else 0.0
		split_bits = lb + i_split * dx_child if child_f > lb else lb
		cof_tau = ka_row * split_bits + kb_row * child_f + 96.0
		cof_tau_int = ceil(ka_row * (Fraction(int(lb)) + (Fraction(i_split * (child_max - int(lb)), 96) if child_f > lb else 0)) + kb_row * child_max)
		r = surv_sum = surv_sum_int = 0.0
		for (q_wt, qb_f, qb_g), (qb_f_lo, qb_g_lo) in zip(QBINS, QBINS_LO):
			nf_use = 48 * coord_lo + qb_f - (m_hi if side == 'f' else 0.0)
			ng_use = 12.0 * coord_lo + LOG2U6 + qb_g - (m_hi if side == 'g' else 0.0)
			r += q_wt * usable_lo(nf_use, lb, child_f, i_split, ka_row, kb_row, 96, ALPHA_F) * usable_lo(ng_use, lb, child_f, i_split, ka_row, kb_row, 96, ALPHA_G)
			nf_sv = 48 * coord_hi + qb_f_lo - (m_lo if side == 'f' else 0.0)
			ng_sv = 12.0 * coord_hi + LOG2U6 + qb_g_lo - (m_lo if side == 'g' else 0.0)
			surv_sum += DAG_SURV_X * q_wt * surv_prob(nf_sv, lb, cof_tau) * surv_prob(ng_sv, lb, cof_tau)
			surv_sum_int += DAG_SURV_X * q_wt * surv_prob(nf_sv, lb, cof_tau_int) * surv_prob(ng_sv, lb, cof_tau_int)
		nf_max = 48 * coord_lo + qbin_f_max - (m_hi if side == 'f' else 0.0)
		ng_max = 12.0 * coord_lo + LOG2U6 + qbin_g_max - (m_hi if side == 'g' else 0.0)
		ecm_succ = 1.0 - (1.0 - 0.999) * ((nf_max + ng_max) / 20.0 + 2.0 * (ka_row + kb_row))
		miss_p = boot_miss_prob(nf_max, ng_max)
		mu = cells[row] * r * 0.6869 * ecm_succ * max(0.0, 1.0 - miss_p)
		ecm_f = ecm_cost(lb, nf_max, 0.999)
		ecm_g = ecm_cost(lb, ng_max, 0.999)
		cost_ecm_mode = NORMS + TDIV + ecm_f + ecm_g + 2.0 * (ecm_cost_range(lb, split_bits, cof_tau, 0.999) + (ka_row + kb_row) * PRIME) + IDEAL
		cost_sieve_fixed = cells[row] * (SIEVE_LOG_RATIO * SIEVE_HIT + SCAN + ZERO + BOUND_CELL) + n_pair_setups * PAIR_SETUP
		if cells[row] * cost_ecm_mode < cost_sieve_fixed + cells[row] * (surv_sum + r) * cost_ecm_mode:
			how = 'ecm'
			mu *= counted_frac
			n_proc = cells[row]
		else:
			how = 'sieve'
			mu *= counted_after_omit(nf_max, ng_max, child_f, i_split, ka_row, kb_row, 96.0)
			n_proc = cells[row] * (surv_sum + r)
		cost_proc = NORMS + TDIV + strip_price(lb, nf_max, n_proc) + strip_price(lb, ng_max, n_proc) + IDEAL
		tdiv20_ir = 2.0 * TDIV20_PRIMES * (ceil(max(nf_max, ng_max) / 64.0) * 5.0 + 10.0)
		cost_follow = tdiv20_ir + 2.0 * (ecm_cost_range(lb, split_bits, cof_tau_int, 0.999) + (ka_row + kb_row) * PRIME) + ecm_f + ecm_g
		n_follow = min(cells[row], cells[row] * (surv_sum_int + r))
		work_row = (NODE_FIXED_IR + cells[row] * cost_proc + n_follow * cost_follow if how == 'ecm' else NODE_FIXED_IR + cost_sieve_fixed + n_proc * cost_proc + n_follow * cost_follow) + 2 ** 40
		p0 = max(0.001, (1.0 + 0.5 * mu / NB_R) ** (-NB_R)) if mu > 0.0 else 1.0
		phi_kids = ka_row * (max_phi_below('f', split_bits) + max_phi_below('g', split_bits)) + kb_row * (max_phi_below('f', child_f) + max_phi_below('g', child_f))
		phi_row = p0 + phi_kids
		work_node = work_row + ka_row * (max_w_below('f', split_bits) + max_w_below('g', split_bits)) + kb_row * (max_w_below('f', child_f) + max_w_below('g', child_f))
		cdet_row = 1.0 + ka_row * (max_cdet_below('f', split_bits) + max_cdet_below('g', split_bits)) + kb_row * (max_cdet_below('f', child_f) + max_cdet_below('g', child_f))
		node = (m_hi, m_lo)
		w_node[node, side] = work_node
		phi_node[node, side] = phi_row
		cdet_node[node, side] = cdet_row
		node_info[node, side] = dict(how=how, R=row, mu=mu, p0=p0, phi_dag=phi_row, c_det=cdet_row, W_log2=log2(work_node / ledger_tables.IR_PER_UNIT))
	n_b, n_a_steps, k_a, k_b = boot_cfg
	x_ea_steps, tau1 = ea_cfg
	mesh_dx = (n_b - lb) / 96
	n_a = lb + n_a_steps * mesh_dx
	x_ea = lb + x_ea_steps * mesh_dx

	@functools.lru_cache(None)
	def boot_hist(base, n, iA, kA, mesh, kx_i, tau_i):
		"""Cached boot-root polynomial table: distribution of child-size sums for boot vectors with n_s0 children below kx, n_mid mid children (kx..iA) and at most one big child, truncated by the tau budget; returns (table keyed by child count, dx)."""
		b0 = base
		mesh_n = mesh
		k_max = kA
		dx = (n - b0) / mesh_n
		logs = [log1p(dx / (b0 + i * dx)) for i in range(mesh_n)]
		log_s0 = [logs[i] if i < kx_i else 0.0 for i in range(mesh_n)]
		log_mid = [logs[i] if kx_i <= i < iA else 0.0 for i in range(mesh_n)]
		log_big = [logs[i] if i >= iA else 0.0 for i in range(mesh_n)]
		pow_s0 = [[1.0]]
		pow_mid = [[1.0]]
		for kk in range(1, k_max + 1):
			pow_s0.append([c / kk for c in _conv(pow_s0[-1], log_s0)])
			pow_mid.append([c / kk for c in _conv(pow_mid[-1], log_mid)])
		out = {}
		for n_mid in range(k_max + 2):
			rmax = floor((tau_i + 1e-09 - n_mid * b0) / dx - n_mid)
			if rmax < 0:
				continue
			mid_only = pow_mid[n_mid][:rmax + 1] if n_mid <= k_max else []
			mid_big = _conv(pow_mid[n_mid - 1], log_big)[:rmax + 1] if n_mid >= 1 else []
			for n_s0 in range(k_max - n_mid + 2):
				comb = []
				if mid_only and n_s0 <= k_max - n_mid:
					comb = list(mid_only)
				if mid_big and n_s0 <= k_max - n_mid + 1:
					if not comb:
						comb = list(mid_big)
					else:
						ln = max(len(comb), len(mid_big))
						comb = [(comb[i] if i < len(comb) else 0.0) + (mid_big[i] if i < len(mid_big) else 0.0) for i in range(ln)]
				if not comb or not any(comb):
					continue
				prod = _conv(pow_s0[n_s0], comb)
				slot = out.setdefault(n_s0 + n_mid, [])
				if len(slot) < len(prod):
					slot.extend([0.0] * (len(prod) - len(slot)))
				for idx, val in enumerate(prod):
					slot[idx] += val
		return (out, dx)

	@functools.lru_cache(None)
	def usable_mass(m_bits):
		"""Cached usable mass of a boot vector of m_bits bits (1-gate model): sum over child configurations of poly mass times rho lower bound; replaced by the 2-gate evaluator when BOOT_2GATE_ON."""
		hist, dx = boot_hist(lb, float(n_b), n_a_steps, k_a, 96, x_ea_steps, tau1)
		mass = 0.0
		_n_rho = len(rho_tab)
		_step = lb * RHO_STEP
		_ceil = ceil
		_sumprod = math.sumprod
		_rho_get = rho_tab.__getitem__
		_op_sub = operator.sub
		_op_mul = operator.mul
		_op_div = operator.truediv
		_repeat = itertools.repeat
		for n_ch, poly in hist.items():
			n_terms = min(len(poly) - 1, floor((m_bits - n_ch * dx - n_ch * lb) / dx)) + 1
			if n_terms <= 0:
				continue
			budget = m_bits - n_ch * lb + ALPHA_G
			ix_pos = min(n_terms, 0 if budget <= 0.0 else _ceil(budget / dx))
			while ix_pos > 0 and (budget - (ix_pos - 1) * dx) / _step <= 0.0:
				ix_pos -= 1
			while ix_pos < n_terms and (budget - ix_pos * dx) / _step > 0.0:
				ix_pos += 1
			if ix_pos < n_terms:
				mass += sum(poly[ix_pos:n_terms])
			if ix_pos > 0:
				lim_bits = (_n_rho - 1) * _step
				ix_lim = 0 if budget <= lim_bits else min(ix_pos, floor((budget - lim_bits) / dx))
				while ix_lim > 0 and _ceil((budget - (ix_lim - 1) * dx) / _step) < _n_rho:
					ix_lim -= 1
				while ix_lim < ix_pos and _ceil((budget - ix_lim * dx) / _step) >= _n_rho:
					ix_lim += 1
				if ix_lim < ix_pos:
					mass += _sumprod(map(_rho_get, map(_ceil, map(_op_div, map(_op_sub, _repeat(budget), map(_op_mul, range(ix_lim, ix_pos), _repeat(dx))), _repeat(_step)))), poly[ix_lim:ix_pos])
		return mass
	bdp = dd['boot_dp']
	m_shift = LOG2_R6 + LOG2U6
	ng_hi = ceil(bdp['ng_hi'])

	@functools.lru_cache(None)
	def cst_factor(m_bits):
		"""Per-m constant of the boot usable mass: 0.9*(1-0.001(m/20+2(kA+1)))*0.6869*counted_frac*0.5*(1-boot_miss_prob(0,m))."""
		return 0.9 * (1.0 - 0.001 * (m_bits / 20.0 + 2.0 * (k_a + 1))) * 0.6869 * counted_frac * 0.5 * max(0.0, 1.0 - boot_miss_prob(0.0, m_bits))

	@functools.lru_cache(None)
	def surv1(m_bits):
		"""Survival upper bound at Rung 1: min(1, 2*psurv512(m-SURV_DM, x_ea, tau1))."""
		return min(1.0, SURV_ENVELOPE_D2 * psurv512_descent(m_bits - SURV_DM, x_ea, tau1, 512))
	mul1975 = mont_mul_ir_limbs(1975)[0]
	ps_a = (1 << 31) * mul1975
	ntt_mul_ir = lambda len_a, len_b: ledger.ntt3_F(63 * (len_a + len_b + 1)) + (len_a + len_b + 1) * 4.0 * mul1975
	ps_b = sum(((1 << 31 - x) * 6.0 * ntt_mul_ir(1 << x, 1 << x) for x in range(32)))
	ps_c = sum(((1 << 32 - x) * sum((2.0 * ntt_mul_ir(2 << j, 2 << j) for j in range(x))) for x in range(1, 32)))
	split_ir = ps_a + ps_b + ps_c + (1 << 32) * (1224500 + 2.0 * mul1975) + 61.0 * (1 << 32) * mul1975 + 1975.0 * IDEAL
	split_charge = float(1 << 59)
	assert split_ir < split_charge and log2(split_ir) <= 58.324
	blk = 64
	mod_q = 10611996
	rem_q = mod_q
	n_bad = 0
	for dv in range(2, blk + 1):
		while rem_q % dv == 0:
			rem_q //= dv
	for j in range(1, blk):
		prod_mod = 1
		for ii in range(1, blk + 1):
			prod_mod = prod_mod * (j * blk + ii) % mod_q
		if math.gcd(rem_q, prod_mod % rem_q) > 1:
			n_bad += 1
			for dv2 in range(j * blk + 1, (j + 1) * blk + 1):
				while rem_q % dv2 == 0:
					rem_q //= dv2
	assert rem_q == 1 and n_bad == 2
	poly_mul_mod = lambda a, b, n: [sum((a[j] * b[k - j] for j in range(max(0, k - len(b) + 1), min(len(a), k + 1)))) % n for k in range(len(a) + len(b) - 1)]

	def poly_inv_mod(coeffs, prec, mod):
		"""Newton inverse of the reversed polynomial `coeffs` modulo x^prec over Z/mod (test of the multipoint-evaluation arithmetic)."""
		inv = [1]
		cur = 1
		rev = coeffs[::-1]
		while cur < prec:
			cur <<= 1
			trunc = rev[:cur]
			assert len(trunc) + len(inv) - 1 <= 2 * cur + 1
			prod = poly_mul_mod(trunc, inv, mod)[:cur]
			corr = [((2 if i == 0 else 0) - prod[i]) % mod for i in range(len(prod))]
			assert len(inv) + len(corr) - 1 <= 2 * cur + 1
			inv = poly_mul_mod(inv, corr, mod)[:cur]
		return inv[:prec]

	def poly_rem_mod(a, b, mod):
		"""Polynomial remainder a mod b over Z/mod via Newton inverse (test of the multipoint-evaluation arithmetic)."""
		da, db = (len(a) - 1, len(b) - 1)
		if da < db:
			return a[:]
		dq = da - db + 1
		binv = poly_inv_mod(b, dq, mod)
		arev = a[::-1][:dq]
		assert len(arev) + len(binv) - 1 <= 2 * db + 1
		quot = poly_mul_mod(arev, binv, mod)[:dq][::-1]
		assert len(quot) + len(b) - 1 <= 2 * db + 1
		qb = poly_mul_mod(quot, b, mod)
		return [(a[i] - (qb[i] if i < len(qb) else 0)) % mod for i in range(db)]
	mpe_mod = 13199
	vanish = [1]
	for ii in range(1, 9):
		vanish = poly_mul_mod(vanish, [ii, 1], mpe_mod)
	sp_tree = [[[-i * 8 % mpe_mod, 1] for i in range(8)]]
	while len(sp_tree[-1]) > 1:
		sp_tree.append([poly_mul_mod(sp_tree[-1][2 * i], sp_tree[-1][2 * i + 1], mpe_mod) for i in range(0, len(sp_tree[-1]) // 2)])
	rem_level = [poly_rem_mod(vanish, sp_tree[-1][0], mpe_mod)]
	for level in reversed(sp_tree[:-1]):
		rem_level = [poly_rem_mod(rem_level[i // 2], level[i], mpe_mod) for i in range(len(level))]
	assert [poly[0] for poly in rem_level] == [math.prod((i * 8 + y for y in range(1, 9))) % mpe_mod for i in range(8)]
	strip_ir = strip_price(x_ea, ng_hi, 2.0 ** 44)
	_b2g_on = bool(BOOT_2GATE_ON)
	if _b2g_on:
		usable_mass = _build_boot_2gate_eval(lb, x_ea, BOOT_2GATE_BMID, n_a, k_a, float(n_b), tau1, BOOT_2GATE_TAU2, ALPHA_G, rho_tab)
		surv2 = functools.lru_cache(None)(lambda m_bits: min(1.0, SURV_ENVELOPE_D2 * psurv512_descent(m_bits - SURV_DM, BOOT_2GATE_BMID, BOOT_2GATE_TAU2, 512)))
		_r1_sch = _ecm_best(BOOT_2GATE_BMID, tau1, 0.999, rho_tab)
		_r2_sch = _ecm_best(n_a, BOOT_2GATE_TAU2, 0.999, rho_tab)
		ecm_r1_ir = ecm_cost(x_ea, ng_hi, 0.999) + _r1_sch[0]
		ecm_r2_ir = _r2_sch[0] + (k_a + 1) * PRIME + split_charge
		boot_ecm_ir = ecm_r1_ir + ecm_r2_ir
	else:
		surv2 = lambda m_bits: 0.0
		_r1_sch = _r2_sch = None
		boot_ecm_ir = ecm_cost(x_ea, ng_hi, 0.999) + ecm_cost_range(x_ea, n_a, tau1, 0.999) + (k_a + 1) * PRIME + split_charge
		ecm_r1_ir = boot_ecm_ir
		ecm_r2_ir = 0.0
	fix_ir = FIX_LLL + BOOT_SETUP_IR + 144.0 * (NORMS + BOOT_VEC_IR) + 64.0
	e_list = []
	w_list = []
	k_list = []
	q_list = []
	surv1_list = []
	surv2_list = []
	cst_min = min((cst_factor(x) for x in range(1, ng_hi + 1)))
	for rec in bdp['rec']:
		e_vec = [usable_mass(ceil(m_shift + c / 100.0 + 0.005)) for c in rec[3]]
		e_sum = sum(e_vec)
		surv_sum = sum((surv1(floor(m_shift + x / 100.0 - 0.005)) for x in rec[3]))
		surv2_sum = sum((surv2(floor(m_shift + x / 100.0 - 0.005)) for x in rec[3])) if _b2g_on else 0.0
		e_list.append(e_sum)
		q_list.append((e_sum * e_sum - sum((x * x for x in e_vec))) / 2.0)
		surv1_list.append(surv_sum)
		surv2_list.append(surv2_sum)
		w_list.append(fix_ir + len(e_vec) * (strip_ir + IDEAL + BOOT_KEEP_IR) + surv_sum * ecm_r1_ir + surv2_sum * ecm_r2_ir)
		k_list.append(len(e_vec))
	n_lat = len(e_list)
	e_mean = sum(e_list) / n_lat
	w_mean = sum(w_list) / n_lat
	q_mean = sum(q_list) / n_lat
	k_mean = sum(k_list) / n_lat
	e_sd = sqrt(sum(((x - e_mean) ** 2 for x in e_list)) / (n_lat - 1))
	w_sd = sqrt(sum(((x - w_mean) ** 2 for x in w_list)) / (n_lat - 1))
	e_se = e_sd / sqrt(n_lat)
	w_se = w_sd / sqrt(n_lat)
	e_skew = sum((((x - e_mean) / e_sd) ** 3 for x in e_list)) / n_lat
	e_kurt = sum((((x - e_mean) / e_sd) ** 4 for x in e_list)) / n_lat
	w_skew = sum((((x - w_mean) / w_sd) ** 3 for x in w_list)) / n_lat
	w_kurt = sum((((x - w_mean) / w_sd) ** 4 for x in w_list)) / n_lat
	e_lo = e_mean - 3.0 * e_se
	w_hi = w_mean + 3.0 * w_se
	k_lo = k_mean - 3.0 * sqrt(sum(((x - k_mean) ** 2 for x in k_list)) / (n_lat - 1) / n_lat)
	q_se = sqrt(sum(((x - q_mean) ** 2 for x in q_list)) / (n_lat - 1) / n_lat)
	pair_loss = 2.0 ** 30.0 * (q_mean + 3.0 * q_se) / (e_lo / BOOT_CHARGE_BA)
	m_up_list = [ceil(m_shift + c / 100.0 + 0.005) for rc in bdp['rec'] for c in rc[3]]
	slopes = [(log2(usable_mass(mm)) - log2(usable_mass(mm + 8))) / 8.0 for mm in range(min(m_up_list) - 80, max(m_up_list) + 1, 8)]
	slope_lo = min(slopes)
	slope_hi = max(slopes)
	fm_factor = fm_factor_se = None
	for slope in (slope_lo, slope_hi):
		sp_factor = 1.0
		for pr_a in bdp['primes16']:
			sp_factor *= (1.0 - 1.0 / pr_a) / (1.0 - pr_a ** (slope - 1.0))
		fm_vals = [sum((usable_mass(ceil(m_shift + x / 100.0 + 0.005)) * 2.0 ** (slope * (y / 100.0 + ALPHA_G)) for x, y in zip(rc[3], rc[5]))) / sp_factor for rc in bdp['rec']]
		fm_ratio = sum(fm_vals) / sum(e_list)
		fm_ratio_se = sqrt(sum(((x - fm_ratio * y) ** 2 for x, y in zip(fm_vals, e_list))) / (n_lat - 1) / n_lat) / e_mean
		if fm_factor is None or fm_ratio - 3.0 * fm_ratio_se < fm_factor - 3.0 * fm_factor_se:
			fm_factor, fm_factor_se = (fm_ratio, fm_ratio_se)
	_r2_mono = all((surv2(x) >= surv2(x + 1) for x in range(min(m_up_list) - 2, max(m_up_list) + 1))) if _b2g_on else child_f
	surv_monotone = all((surv1(x) >= surv1(x + 1) for x in range(min(m_up_list) - 2, max(m_up_list) + 1))) and all((usable_mass(x) >= usable_mass(x + 1) for x in range(min(m_up_list), max(m_up_list) + 1))) and _r2_mono
	psurv1 = functools.lru_cache(None)(lambda m_bits: psurv512_descent(m_bits, x_ea, tau1, 512))
	m_dn_list = [floor(m_shift + c / 100.0 - 0.005) for rc in bdp['rec'] for c in rc[3]]
	slopes_s = [(log2(psurv1(mm)) - log2(psurv1(mm + 8))) / 8.0 for mm in range(min(m_dn_list) - 90, max(m_dn_list) + 1, 8)]
	surv_slope_lo = min(slopes_s)
	surv_sp_factor = 0.0
	for slope in (min(slopes_s), max(slopes_s)):
		sp_factor = 1.0
		for pr_a in bdp['primes16']:
			sp_factor *= (1.0 - 1.0 / pr_a) / (1.0 - pr_a ** (slope - 1.0))
		sv_vals = [sum((surv1(floor(m_shift + x / 100.0 - 0.005)) * 2.0 ** (slope * y / 100.0) for x, y in zip(rc[3], rc[5]))) / sp_factor for rc in bdp['rec']]
		sv_ratio = sum(sv_vals) / sum(surv1_list)
		sv_ratio_se = sqrt(sum(((x - sv_ratio * y) ** 2 for x, y in zip(sv_vals, surv1_list))) / (n_lat - 1) / n_lat) / (sum(surv1_list) / n_lat)
		surv_sp_factor = max(surv_sp_factor, sv_ratio + 3.0 * sv_ratio_se)
	surv_margin = 2.0 ** (1.0 + 10.0 * surv_slope_lo) / surv_sp_factor
	if _b2g_on:
		psurv2 = functools.lru_cache(None)(lambda m_bits: psurv512_descent(m_bits, BOOT_2GATE_BMID, BOOT_2GATE_TAU2, 512))
		slopes_s2 = [(log2(psurv2(mm)) - log2(psurv2(mm + 8))) / 8.0 for mm in range(min(m_dn_list) - 90, max(m_dn_list) + 1, 8)]
		surv2_slope_lo = min(slopes_s2)
		surv2_sp_factor = 0.0
		for slope in (min(slopes_s2), max(slopes_s2)):
			sp_factor = 1.0
			for pr_a in bdp['primes16']:
				sp_factor *= (1.0 - 1.0 / pr_a) / (1.0 - pr_a ** (slope - 1.0))
			sv2_vals = [sum((surv2(floor(m_shift + x / 100.0 - 0.005)) * 2.0 ** (slope * y / 100.0) for x, y in zip(rc[3], rc[5]))) / sp_factor for rc in bdp['rec']]
			sv2_ratio = sum(sv2_vals) / sum(surv2_list)
			surv2_sp_factor = max(surv2_sp_factor, sv2_ratio + 3.0 * sqrt(sum(((x - sv2_ratio * y) ** 2 for x, y in zip(sv2_vals, surv2_list))) / (n_lat - 1) / n_lat) / (sum(surv2_list) / n_lat))
		surv2_margin = 2.0 ** (1.0 + 10.0 * surv2_slope_lo) / surv2_sp_factor
	else:
		psurv2 = None
		surv2_margin = surv_margin
	dist = [0.0] * 161
	dist[0] = 1.0
	big_pois = {}
	for pr_b in bdp['primes16']:
		if pr_b <= 256:
			dist_new = [0.0] * 161
			pw_prob = 1.0
			inv_p = 1.0 / pr_b
			geo_w = 1.0 - inv_p
			j = 0
			lg_p = log2(pr_b)
			while pw_prob > 1e-13:
				shift = int(round(j * lg_p))
				if shift > 160:
					break
				poly_rem_mod = geo_w * pw_prob
				for bi in range(161 - shift):
					dist_new[bi + shift] += dist[bi] * poly_rem_mod
				pw_prob *= inv_p
				j += 1
			dist = dist_new
		else:
			pbits_r = int(round(log2(pr_b)))
			big_pois[pbits_r] = big_pois.get(pbits_r, 0.0) + 1.0 / pr_b
	for pbits_r, lam in sorted(big_pois.items()):
		dist_new = [0.0] * 161
		pois = exp(-lam)
		j = 0
		while pois > 1e-14:
			shift = j * pbits_r
			if shift > 160:
				break
			for bi in range(161 - shift):
				dist_new[bi + shift] += dist[bi] * pois
			j += 1
			pois *= lam / j
		dist = dist_new
	even_dist = {}
	for bits_ix, r in enumerate(dist):
		if r > 1e-08:
			even_shift = bits_ix + 1 & ~1
			even_dist[even_shift] = even_dist.get(even_shift, 0.0) + r
	even_items = list(even_dist.items())
	usable_shift = functools.lru_cache(None)(lambda m_bits: usable_mass(m_bits - ALPHA_G))
	usable_smooth = functools.lru_cache(None)(lambda m_bits: sum((wt * usable_shift(m_bits - shift) for shift, wt in even_items)))
	psurv1_smooth = functools.lru_cache(None)(lambda m_bits: sum((wt * psurv1(m_bits - shift) for shift, wt in even_items)))
	psurv2_smooth = functools.lru_cache(None)(lambda m_bits: sum((wt * psurv2(m_bits - shift) for shift, wt in even_items))) if _b2g_on else None
	fm_nl_list = []
	sv_nl_list = []
	sv_raw_list = []
	sv2_nl_list = []
	sv2_raw_list = []
	for rec in bdp['rec']:
		fm_acc = sv_acc = poly_mul_mod = sv2_acc = sv2_raw_acc = 0.0
		for c3, c5 in zip(rec[3], rec[5]):
			m_up = ceil(m_shift + c3 / 100.0 + 0.005)
			m_dn = floor(m_shift + c3 / 100.0 - 0.005)
			shift_ev = int(round(c5 / 100.0)) + 1 & ~1
			fm_acc += usable_shift(m_up - shift_ev) * (usable_shift(m_up) / usable_smooth(m_up))
			sv_acc += psurv1(m_dn - shift_ev) * (psurv1(m_dn) / psurv1_smooth(m_dn))
			poly_mul_mod += psurv1(m_dn)
			if _b2g_on:
				sv2_acc += psurv2(m_dn - shift_ev) * (psurv2(m_dn) / psurv2_smooth(m_dn))
				sv2_raw_acc += psurv2(m_dn)
		fm_nl_list.append(fm_acc)
		sv_nl_list.append(sv_acc)
		sv_raw_list.append(poly_mul_mod)
		sv2_nl_list.append(sv2_acc)
		sv2_raw_list.append(sv2_raw_acc)
	fm_exact_nl = sum(fm_nl_list) / sum(e_list)
	fm_exact_nl_se = sqrt(sum(((x - fm_exact_nl * y) ** 2 for x, y in zip(fm_nl_list, e_list))) / (n_lat - 1) / n_lat) / (sum(e_list) / n_lat)
	sv_exact_nl = sum(sv_nl_list) / sum(sv_raw_list)
	sv_exact_nl_se = sqrt(sum(((x - sv_exact_nl * y) ** 2 for x, y in zip(sv_nl_list, sv_raw_list))) / (n_lat - 1) / n_lat) / (sum(sv_raw_list) / n_lat)
	if _b2g_on:
		sv2_exact_nl = sum(sv2_nl_list) / sum(sv2_raw_list)
		sv2_exact_nl_se = sqrt(sum(((x - sv2_exact_nl * y) ** 2 for x, y in zip(sv2_nl_list, sv2_raw_list))) / (n_lat - 1) / n_lat) / (sum(sv2_raw_list) / n_lat)
	else:
		sv2_exact_nl = sv_exact_nl
		sv2_exact_nl_se = sv_exact_nl_se
	w_list_x4 = [fix_ir + nk * (strip_ir + IDEAL + BOOT_KEEP_IR) + 4.0 * (s1 * ecm_r1_ir + s2 * ecm_r2_ir) for nk, s1, s2 in zip(k_list, surv1_list, surv2_list)]
	w_mean_x4 = sum(w_list_x4) / n_lat
	w_hi_x4 = w_mean_x4 + 3.0 * sqrt(sum(((x - w_mean_x4) ** 2 for x in w_list_x4)) / (n_lat - 1) / n_lat)
	boot_prob = cst_min * (e_lo / BOOT_CHARGE_BA) * (1.0 - pair_loss)
	e_lo_dup = e_lo
	boot_miss = boot_miss_prob(0.0, ng_hi)
	surv_per_kept = sum(surv1_list) / sum(k_list)
	w_ub = w_hi
	overshoot_ir = (2.0 ** 44 + 144.0) / k_lo * w_ub
	root_ir = 2.0 * prime_tree_ir(x_ea) + ROOT_FIXED_IR
	w_dag_wc = k_a * max_w_below('g', n_a) + max_w_below('g', float(n_b))
	phi_dag_wc = k_a * max_phi_below('g', n_a) + max_phi_below('g', float(n_b))
	cdet_wc = k_a * max_cdet_below('g', n_a) + max_cdet_below('g', float(n_b))
	rows_g = sorted((x[0] for x in w_node if x[1] == 'g'))
	knap = dict(on=bool(KNAP_ON), rows=rows_g, w_vals=[w_node[r, 'g'] for r in rows_g], phi_vals=[phi_node[r, 'g'] for r in rows_g], c_vals=[cdet_node[r, 'g'] for r in rows_g], params=dict(LB=lb, x_ea=x_ea, nA=n_a, nB=float(n_b), kA=k_a, tau=tau1))
	w_dag_one, phi_dag_one, c_det_one = (w_dag_wc, phi_dag_wc, cdet_wc)
	if KNAP_ON:
		knap_w, knap_phi, knap_c = [boot_gate_knapsack(rows_g, knap[key], lb, x_ea, n_a, float(n_b), k_a, tau1) for key in ('w_vals', 'phi_vals', 'c_vals')]
		w_dag_one = min(float_ceil(knap_w[0]), w_dag_wc)
		phi_dag_one = min(float_ceil(knap_phi[0]), phi_dag_wc)
		c_det_one = min(float_ceil(knap_c[0]), cdet_wc)
		knap.update(w_cfg=knap_w[1], phi_cfg=knap_phi[1], c_cfg=knap_c[1])
	runs_per_log = 1.0 / (1.0 - phi_dag_one) if phi_dag_one < 1.0 else float('inf')
	runs_per_log_wc = 1.0 / (1.0 - phi_dag_wc) if phi_dag_wc < 1.0 else float('inf')
	trials_per_log = runs_per_log / boot_prob
	per_run_ir = w_ub / boot_prob + overshoot_ir + w_dag_one
	total_ir = root_ir + runs_per_log * per_run_ir
	claim_units = 2.0 * total_ir / ledger_tables.IR_PER_UNIT
	e_lo_den = cst_min * (e_lo / 4.0 - 2.0 ** 30.0 * (q_mean + 3.0 * q_se))
	two_log_c4 = log2(2.0 * (root_ir + runs_per_log * (w_ub / e_lo_den + overshoot_ir + w_dag_one)) / ledger_tables.IR_PER_UNIT)
	two_log_s4 = log2(2.0 * (root_ir + runs_per_log * (w_hi_x4 / boot_prob + overshoot_ir * w_hi_x4 / w_ub + w_dag_one)) / ledger_tables.IR_PER_UNIT)
	two_log = log2(claim_units)
	markov_fail = claim_units / 2.0 ** 112.0
	two_dag = log2(2.0 * runs_per_log * w_dag_one / ledger_tables.IR_PER_UNIT)
	two_boot_exp = log2(2.0 * (root_ir + runs_per_log * (w_ub / boot_prob + overshoot_ir)) / ledger_tables.IR_PER_UNIT)
	return dict(ok=phi_dag_one <= 0.6 and runs_per_log < 5.0 and (split_ir < split_charge), mode='pure_k1_boole_wald_iid_dp_boot', nodes=len(node_info), lb=lb, nb_r=NB_R, nb_alpha=0.5, p0_floor=0.001, base_prim=base_prim, counted_frac=counted_frac, two_log=two_log, desc_cap_log2=112.0, markov_cap_fail=markov_fail, two_dag=two_dag, two_boot_exp=two_boot_exp, boot_split_ps_ir_log2=round(log2(split_ir), 3), boot_split_det_charge_log2=round(log2(split_charge), 3), boot_cfg=list(boot_cfg), boot_2gate_on=_b2g_on, boot_2gate_b_mid=BOOT_2GATE_BMID if _b2g_on else None, boot_2gate_tau2=BOOT_2GATE_TAU2 if _b2g_on else None, boot_2gate_r1_ecm_ir=ecm_r1_ir, boot_2gate_r2_ecm_ir=ecm_r2_ir, boot_2gate_r2_surv_per_lattice=sum(surv2_list) / n_lat if _b2g_on else 0.0, boot_2gate_r2_surv_monotone=_r2_mono, boot_2gate_r2_surv_margin=round(surv2_margin, 4), boot_2gate_r2_surv_exact_nl=round(sv2_exact_nl, 4), boot_2gate_r2_surv_exact_nl_se=round(sv2_exact_nl_se, 4), boot_2gate_r1_sched=dict(B1=_r1_sch[1], B2=_r1_sch[2], wheel=_r1_sch[3], p1_eff=_r1_sch[4]) if _r1_sch else None, boot_2gate_r2_sched=dict(B1=_r2_sch[1], B2=_r2_sch[2], wheel=_r2_sch[3], p1_eff=_r2_sch[4]) if _r2_sch else None, boot_dp_lattices=n_lat, boot_dp_mean_k=sum(k_list) / n_lat, boot_dp_E_mean=e_mean, boot_dp_E_se=e_se, boot_dp_E_cv=round(e_sd / e_mean, 4), boot_dp_E_min_ratio=round(min(e_list) / e_mean, 4), boot_dp_E_skew=round(e_skew, 3), boot_dp_E_kurt=round(e_kurt, 2), boot_dp_W_mean_log2=log2(w_mean), boot_dp_W_se_rel=w_se / w_mean, boot_dp_W_cv=round(w_sd / w_mean, 4), boot_dp_W_max_ratio=round(max(w_list) / w_mean, 4), boot_dp_W_skew=round(w_skew, 3), boot_dp_W_kurt=round(w_kurt, 2), boot_dp_K_min=min(k_list), boot_dp_K_lo=k_lo, boot_dp_Q_mean=q_mean, boot_dp_pair_loss=pair_loss, boot_dp_strip_ir=strip_ir, boot_dp_cst_min=cst_min, boot_dp_cst_used_min_max=[min((cst_factor(x) for x in set(m_up_list))), max((cst_factor(x) for x in set(m_up_list)))], boot_dp_slope_lo=slope_lo, boot_dp_slope_hi=slope_hi, boot_dp_first_moment_factor=fm_factor, boot_dp_first_moment_factor_se=fm_factor_se, boot_dp_surv_monotone=surv_monotone, boot_dp_ecm_ir=boot_ecm_ir, boot_dp_fix_ir=fix_ir, boot_dp_surv_per_lattice=sum(surv1_list) / n_lat, boot_charge=BOOT_CHARGE_BA, boot_two_log_if_charge4=two_log_c4, boot_two_log_if_survivors_x4=two_log_s4, boot_dp_overshoot_share=overshoot_ir / (w_ub / boot_prob), boot_dp_ecm_share_of_W=sum((s1v * ecm_r1_ir + s2v * ecm_r2_ir for s1v, s2v in zip(surv1_list, surv2_list))) / n_lat / w_mean, boot_dp_surv_slope_lo=surv_slope_lo, boot_dp_surv_smallprime_factor=surv_sp_factor, boot_dp_surv_margin=surv_margin, boot_dp_first_moment_exact_nl=round(fm_exact_nl, 4), boot_dp_first_moment_exact_nl_se=round(fm_exact_nl_se, 4), boot_dp_surv_exact_nl=round(sv_exact_nl, 4), boot_dp_surv_exact_nl_se=round(sv_exact_nl_se, 4), boot_dp_ng_hi=ng_hi, boot_x_ea=round(x_ea, 4), boot_root_retained_bytes_log2=round(log2(pbits_f(0, x_ea, 1.0) / 8.0), 4), boot_root_bytes_log2=round(log2(8.0 * pbits_f(0, x_ea, 1.0) / 8.0), 4), boot_prob=boot_prob, boot_miss=boot_miss, phi_dag_one=phi_dag_one, p_boot_tree=phi_dag_one, e_runs_per_log=runs_per_log, e_trials_per_log=trials_per_log, c_det_one=c_det_one, w_dag_one=w_dag_one, w_dag_one_wc=w_dag_wc, phi_dag_one_wc=phi_dag_wc, e_runs_per_log_wc=runs_per_log_wc, c_det_one_wc=cdet_wc, boot_knap=knap, p_node_abort=0.0, p_repeat_loss=0.0, p_descent_fail=0.0, repeat_prob=0.0, mu_min=min((x['mu'] for x in node_info.values())), p0_max=max((x['p0'] for x in node_info.values())))
