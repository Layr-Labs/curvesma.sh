"""ledger.py -- readable ledger of the BN254 pairing-inversion package (clean-v2).

This module is the single source of every number in the package: `compute_ledger()` returns the itemized
rows (log2 units of 20,000 Ir), the per-cell sieve terms, geometry/storage, LA, the Stage-4 descent dict,
the failure terms, the exact rational success gate K and the claim string. It is a documented,
semantics-preserving re-implementation of the v50 path model_bn254_v6.compute_ledger + descent_bn254_v6
.evaluate_descent + stor_bound.main + the v32/boot_dp/c6_adaptive helpers it calls; the tests in the build
tree check every returned field against the v50 runner evidence (max deviation 0).

Sections (in order): STORAGE BOUND, ROUGH-PART SURVIVAL, BOOT DATA, RETENTION AND CLASS TABLES,
STAGE-4 DESCENT AND BOOT, MAIN LEDGER. Protected inputs: full parameters (OP), the 0.39 success threshold,
IR_PER_UNIT = 20,000 Ir per unit. Switches used by audit.py parts: PT_ON, LLA_ON, LA_LS64_ON,
BOOT_2GATE_ON, descbk_swap(), DAG_SURV_X and the compute_ledger keyword arguments.
Pure standard library; data files are read via ledger_tables.data_member(). The code is split over
ledger_tables.py, ledger_descent.py and ledger.py (64 KiB per-file limit).
"""
import ledger_descent
import ledger_tables
import base64, bisect, functools, itertools, json, lzma, math, operator, random, re, sys
from array import array
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from math import ceil, exp, factorial, floor, gamma, isqrt, log, log1p, log2, pi, sqrt
from pathlib import Path
U_BN254 = 4965661367192848881
P_BN254 = 36 * U_BN254 ** 4 + 36 * U_BN254 ** 3 + 24 * U_BN254 ** 2 + 6 * U_BN254 + 1
R_BN254 = 36 * U_BN254 ** 4 + 36 * U_BN254 ** 3 + 18 * U_BN254 ** 2 + 6 * U_BN254 + 1
H_COEFFS = [3, -4, 0, 2, 1, -2, 1]
W_COEFFS = [0, -2, -1, 0, 1, -1]

def g_lead_coeffs(u=U_BN254):
	"""Coefficient list (in y, degree <= 5) of the g leading coefficient (u+1)*w + 2 in K_h, with w = W_COEFFS."""
	return [(u + 1) * w_coeff + (2 if i == 0 else 0) for i, w_coeff in enumerate(W_COEFFS)]
ZK_NUM = [[3, 0, 0, 0, 0, 0], [0, 3, 0, 0, 0, 0], [9, -4, -5, 1, 3, -2], [0, 2, 1, -2, 0, 1], [6, 1, -1, -1, 3, -1], [-6, 6, 6, 0, -3, 3]]
CONTENT_BITS = 0.0
ALPHA_F_RAW = -0.995
ALPHA_G_RAW = -1.026 + 0.08
_DATA_CACHE = None
B62_DIGITS = {ch: idx for idx, ch in enumerate('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')}

def b62d(s):
	"""Decode a base-62 string (optional leading '-') into an int; used to unpack pool_quad bins_b62."""
	neg = s.startswith('-')
	val = 0
	for ch in s[1:] if neg else s:
		val = val * 62 + B62_DIGITS[ch]
	return -val if neg else val

def load_data():
	"""Lazily load and cache the c6_data.b85 JSON (descent plan, pool_quad, t4_geom, filtsim_raw); also attaches the boot_dp record and expands pool_quad bins from base-62."""
	global _DATA_CACHE
	if _DATA_CACHE is None:
		_DATA_CACHE = json.loads(lzma.decompress(base64.b85decode(ledger_tables.data_member('c6_data.b85'))).decode())
		pass
		boot = ledger_tables.load()
		boot['off_hi'] = max((v for rec in boot['rec'] for v in rec[3])) / 100.0 + 1.0
		boot['primes16'] = list(_primes_upto(1 << 16))
		boot['ng_hi'] = ledger_tables.gate_norm_bits()
		_DATA_CACHE['descent']['boot_dp'] = boot
		pool = _DATA_CACHE['pool_quad']
		if 'bins_b62' in pool and 'bins' not in pool:
			a_cum = 0
			bins = []
			for entry in pool['bins_b62'].split(';'):
				a_delta, b_off, n_prim_s, n_np_s = entry.split()
				a_cum += b62d(a_delta)
				n_prim = b62d(n_prim_s)
				bins.append([a_cum / 100.0, (b62d(b_off) + 42000) / 100.0, n_prim, n_prim + b62d(n_np_s)])
			pool['bins'] = bins
	return _DATA_CACHE
C_HIT_LO = 1.83
C_B1_ROW = 49.0
C_SB_ENTER_X4 = 64.0
C_B2_INT_X4 = 2.84
C_B2_BND_HIT = 7.25
C_B2_BND_MISS = 5.25
C_B2_BND1_HIT = 5.25
C_B2_BND1_MISS = 3.25
C_SCAN_ZERO = 0.4
C_SCAN_G8 = 197.0 / 1024.0
C_LIST_B1 = 9.02
C_LIST_B2 = 14.76
C_B1_ROW_RUN = 6.0
P_B1_SPLIT = 35.0
N_SEC_B1A = 423
K_RAD_B1A = 256
S_B1A_SEC = 0.738
RUNS_B1A_SEC = 359.0
N_SEC_B1B = 12
K_RAD_B1B = 32
S_B1B_SEC = 0.89
RUNS_B1B_SEC = 12.0
S_SC_SEC = 0.718
S_LB2_SEC = 1.0
RUNS_LB2_SEC = 1.0
N_SEC_ALLOC = 1
B2_WINDOWS = ()
B2_PREFIX_MULT = 1.0
B2_SB_EXTRA = 0.0
C_LAT_EMIT = 5.681
C_LAT_APPLY = 1.331
C_LAT_LEAF = C_LAT_EMIT + C_LAT_APPLY
C_LAT_EMIT_V43B = 9.3
PT_ON = True
PT_FB_EXC = 0.025
PT_GLOBAL_IR = 2.0 ** 40
LAT_B2_EXTRA = 0.0
SHARD_BYTES_CAP = 23.0 * float(1 << 59)
CS_BLOCK_BYTES = float(1 << 38)
SC_GUARD_DELTA = 0.005
STORAGE_CAP_ABORT = 0.0
C_LAT_LLL = 2.0 ** 34.5
C_LAT_EXC = 2.0 ** 31.2
PT_CERT_IR = 131072.0
PT_BUILD_IR = 2.0 ** 31.6
QA_MAX = 0.85
QB_MAX = 0.85
B_A_SHELLS = 2
B1_PREF_COV = 1.0
_WKF = 512.0 / 729.0
B1_LIST_WHEEL_X = 125.0 / 27.0
C_UNIT_5 = 5.58
C_TAIL_REC = 696.0
LA_LS64_ON = True
C_GEN_1 = 42.0
C_NORM_G = 8400.0
C_NORM_F = 16800.0
C_SRT_G_LEAF = 45250.0
C_F_POST_A = 2.0 ** 23.45
C_F_POST_B = 2.0 ** 22.12
_UNUSED_8_5, _UNUSED_1200, _UNUSED_504, NTT_MEM_THRESHOLD, AF_LIMB_OVERHEAD, AF_FINAL_MULS, AF_LEAF_IR = (8.5, 1200.0, 504.0, 67108864, 2.0, 3.0, 32768.0)
_UNUSED_2P46, _UNUSED_56, _UNUSED_33024, _UNUSED_2P26, _UNUSED_576 = (70368744177664.0, 56, 33024.0, 67108864.0, 576)
SPLIT_T_BITS, SPLIT_T0_BITS = (112.0, 84.0)
W_ROW = 100.5
NU_SW_CAP = 0.000207
NU_L_CAP = 0.000205
NC27 = 6.1e-05
K5_LLA = 1.25
TEXC_LA = 6.0
LLA_ON = True
LS64_ON = True
K5_CAP = 7.45
TAB_R_CAP = 1.0
FILT_CAP_H3_ABORT = 0.0
LA_FIXED_IR_A = 2.0 ** 80
LA_FIXED_IR_B = 2.0 ** 80
LA_FIXED_IR_C = 2.0 ** 80
LA_FIXED_IR_D = 2.0 ** 78
G2_OUTPUT_BOUND = 69456896.0
OP = dict(lf=61.5, lg=61.5, exc=0.72, W=100, p_min=24, p_cut=40.0, p_mid=44.0, p_lat=44.0, lx2=61.5, slack=112.6, slack_b=None, w_sb=64, c_tail_z6=465.0, margin=0.005, work_allow=1.0)
_RHO_COEFFS = None

def dickman_coeffs(kmax=42, nt=280):
	"""Coefficients (float, per unit interval k <= kmax) of the Dickman rho function via a 220-digit Decimal recurrence; rho is evaluated by Horner in (k - u)."""
	with localcontext() as ctx:
		ctx.prec = 220
		zero, one = (Decimal(0), Decimal(1))
		coef = [None, [one] + [zero] * (nt - 1)]
		for k in range(2, kmax + 1):
			prev, cur = (coef[k - 1], [zero] * nt)
			for d in range(nt - 1):
				cur[d + 1] = (prev[d] + d * cur[d]) / (k * (d + 1))
			cur[0] = prev[0] - sum(cur[1:])
			coef.append(cur)
		out = [None]
		for cur in coef[1:]:
			scale = max((abs(c) for c in cur))
			while len(cur) > 1 and abs(cur[-1]) < scale * Decimal('1e-18'):
				cur = cur[:-1]
			out.append(tuple((float(c) for c in reversed(cur))))
		return tuple(out)
_RHO_CACHE = {}

def rho(u):
	"""Dickman rho(u): smoothness probability of a number with smoothness ratio u, from the cached coefficient tables (cached per u)."""
	global _RHO_COEFFS
	if u <= 1.0:
		return 1.0
	res = _RHO_CACHE.get(u)
	if res is not None:
		return res
	if _RHO_COEFFS is None:
		_RHO_COEFFS = dickman_coeffs()
	k = int(u)
	if u > k:
		k += 1
	if k >= len(_RHO_COEFFS):
		return 0.0
	frac = k - u
	val = 0.0
	for c in _RHO_COEFFS[k]:
		val = val * frac + c
	res = val if val > 0.0 else 0.0
	if len(_RHO_CACHE) < 8192:
		_RHO_CACHE[u] = res
	return res
_RHO_TAB = None

def rho_tab_1024():
	"""Table of rho on a 1/1024 grid for u in [1, 42] (index 1024*u), used for fast linear interpolation."""
	global _RHO_COEFFS, _RHO_TAB
	if _RHO_TAB is not None:
		return _RHO_TAB
	if _RHO_COEFFS is None:
		_RHO_COEFFS = dickman_coeffs()
	coef = _RHO_COEFFS
	tab = [1.0] * 1025
	for k in range(2, 42):
		poly = coef[k]
		for j in range(1, 1025):
			frac = (1024 - j) / 1024.0
			val = 0.0
			for c in poly:
				val = val * frac + c
			tab.append(val if val > 0.0 else 0.0)
	tab.append(rho(41.0 + 1.0 / 1024.0))
	_RHO_TAB = tab
	return tab

def kappa_rho(u, t):
	"""Conditional smoothness ratio rho(u - t)/rho(u): chance a rho-smooth number is also t-bits-lower smooth."""
	base = rho(u)
	return rho(u - t) / base if base > 0.0 else 0.0

def _primes_upto(n):
	"""List of all primes <= n by a bytearray sieve."""
	sieve = bytearray(b'\x01') * (n + 1)
	sieve[:2] = b'\x00\x00'
	for i in range(2, int(sqrt(n)) + 1):
		if sieve[i]:
			sieve[i * i::i] = b'\x00' * ((n - i * i) // i + 1)
	return [p for p in range(2, n + 1) if sieve[p]]

def exp_series(weights, normalizer, length):
	"""Coefficients of exp(sum_k weights[k] x^k - normalizer) up to x^length via the E*g_E = sum k*w_k*g_{E-k} recurrence."""
	w = weights
	sumprod_fn = math.sumprod
	n = length
	kw_rev = [k * w[k] for k in range(n, -1, -1)]
	coefs = [exp(-normalizer)] + [0.0] * n
	first = 1
	while first <= n and w[first] == 0.0:
		first += 1
	last = n
	while last >= first and w[last] == 0.0:
		last -= 1
	if first > n:
		return coefs
	for i in range(first, n + 1):
		lo = 0 if i <= last else i - last
		coefs[i] = sumprod_fn(kw_rev[n - (i - lo):n - first + 1], coefs[lo:i - first + 1]) / i
	return coefs

class Retention:
	"""Prime-factor retention model for smooth-part bookkeeping: tabulates small/sieve/large prime generating series (geometric and signed variants) over bit-length bins of width `step`, and exposes survival fractions after sieving."""

	def __init__(self, B_bits, X_bits, prime_min=2 ** 14, step=0.25, max_bits=600, tilt=0.05, explicit_bits=14, power_terms=8, odd=1):
		"""Build the generating-series weights per prime class from explicit primes (below 2^explicit_bits) plus a midpoint-integral tail up to B_bits, and the normalised denominator series."""
		tilt_val = tilt
		prime_min_val = prime_min
		x_bits_val = X_bits
		b_bits_val = B_bits
		step_val = step
		self.B, self.X, self.minimum, self.step = (b_bits_val, x_bits_val, prime_min_val, step_val)
		self.tilt, self.length = (tilt_val, ceil(max_bits / step_val))
		self.names = ('small', 'sieve_geo', 'large_geo', 'sieve_sf', 'large_sf')
		wts = {nm_a: [0.0] * (self.length + 1) for nm_a in self.names}
		norm = Counter()
		explicit_cap = min(float(explicit_bits), b_bits_val)
		for prime in _primes_upto(int(2 ** explicit_cap) - 1)[odd:]:
			lg_p = log2(prime)
			bin_idx = round(lg_p / step_val)
			t_p = exp(tilt_val * bin_idx * step_val - ledger_tables.LN2 * lg_p)
			classes = [('small', False)] if prime < prime_min_val else [(('sieve' if lg_p < x_bits_val else 'large') + '_geo', False), (('sieve' if lg_p < x_bits_val else 'large') + '_sf', True)]
			for cls, is_sf in classes:
				norm[cls] += log1p(t_p) if is_sf else -log1p(-t_p)
				pow_t = t_p
				for k_pow in range(1, self.length + 1):
					slot = k_pow * bin_idx
					if slot > self.length:
						break
					wts[cls][slot] += (-1 if is_sf and k_pow % 2 == 0 else 1) * pow_t / k_pow
					pow_t *= t_p
					if pow_t < 1e-25:
						break

		def add_range(left, right, pref):
			"""Add the integral (prime-density 1/(k ln 2)) contribution of primes in bit range [left, right) to class `pref` using a midpoint rule and up to power_terms powers."""
			hi = right
			cls0 = pref
			lo = left
			if lo >= hi:
				return
			dx = step_val / 4.0
			n_sub = ceil((hi - lo) / dx)
			dx = (hi - lo) / n_sub
			for sub in range(n_sub):
				mid = lo + (sub + 0.5) * dx
				bin_idx = round(mid / step_val)
				for power in range(1, power_terms + 1):
					slot = power * bin_idx
					if slot > self.length:
						break
					term = exp(power * tilt_val * bin_idx * step_val - (power - 1) * ledger_tables.LN2 * mid) * dx / (power * mid)
					if term < 1e-25:
						break
					sgn = -1 if power % 2 == 0 else 1
					targets = ((cls0, term),) if cls0 == 'small' else ((cls0 + '_geo', term), (cls0 + '_sf', sgn * term))
					for cls_name, val in targets:
						norm[cls_name] += val
						wts[cls_name][slot] += val
		log2_pmin = log2(prime_min_val)
		add_range(explicit_cap, min(log2_pmin, b_bits_val), 'small')
		add_range(max(explicit_cap, log2_pmin), min(x_bits_val, b_bits_val), 'sieve')
		add_range(max(explicit_cap, x_bits_val), b_bits_val, 'large')
		self.weights, self.normalizers = (wts, {nm_b: norm[nm_b] for nm_b in self.names})
		den_w = [sum((wts[nm][i] for nm in ('small', 'sieve_geo', 'large_geo'))) for i in range(self.length + 1)]
		self.denominator = exp_series(den_w, sum((norm[nm] for nm in ('small', 'sieve_geo', 'large_geo'))), self.length)
		self.selection_normalizer = exp(norm['sieve_sf'] + norm['large_sf'] - norm['sieve_geo'] - norm['large_geo'])
		self._c = {}
		self._ac = {}

	def co(self, k):
		"""Coefficient series (cached) of exp(weights[k] - normalizer) for one prime class k."""
		if k not in self._c:
			self._c[k] = exp_series(self.weights[k], self.normalizers[k], self.length)
		return self._c[k]

	def two(self, target, a_cap, b_cap=9 ** 9, win=None, sf=False):
		"""Cumulative convolution of the large-prime and small-prime series with the sieve series, giving the mass up to bit slot a at total size n (cached by (n, b, window, sf))."""
		window = win
		a_cap = min(a_cap, target)
		if a_cap < 0 or b_cap < 0:
			return 0.0
		key = (target, b_cap, window, sf)
		if key not in self._c:
			if key[1:] not in self._c:
				step = self.step
				small = self.co('small')
				lim = min(self.length, 2048)
				conv = [0.0] * (lim + 1)
				small_top = lim
				while small_top > 0 and small[small_top] < 1e-22:
					small_top -= 1
				for idx_l, w_large in enumerate(self.co('large_sf' if sf else 'large_geo')[:min(b_cap, lim) + 1]):
					if w_large > 1e-22 and (window is None or idx_l * step <= window[2] or any((self.X * mult - window[2] <= idx_l * step <= window[1] * mult + window[2] for mult in range(1, window[0] + 1)))):
						for j in range(min(lim - idx_l, small_top) + 1):
							conv[idx_l + j] += w_large * small[j]
				self._c[key[1:]] = conv
			conv = self._c[key[1:]]
			sieve_co = self.co('sieve_sf' if sf else 'sieve_geo')
			out = array('d')
			j = 0.0
			for r in range(min(target, len(conv) - 1) + 1):
				j += conv[r] * sieve_co[target - r]
				out.append(j)
			self._c[key] = out
		out = self._c[key]
		return out[min(a_cap, len(out) - 1)]

	def cap(self, nb):
		"""Largest number of primes of size >= minimum that fit in nb bits: floor(ceil(nb)/log2(minimum))."""
		return floor(ceil(nb) / log2(self.minimum))

	def at(self, nb, sl, sb=None):
		"""Probability (clamped to [0,1]) that a cofactor of nb bits has its sf-part retained at sieve limit sl (and optional bound sb), cached."""
		key = (nb, sl, sb)
		res = self._ac.get(key)
		if res is not None:
			return res
		nb_idx = round(nb / self.step)
		pad = (self.cap(nb) + 1) / 16.0
		val = self.selection_normalizer * self.two(nb_idx, floor((sl - pad) / self.step), 9 ** 9 if sb is None else floor((sb - pad - 0.125) / self.step), None, True) / self.denominator[nb_idx]
		res = max(0.0, min(1.0, val))
		self._ac[key] = res
		return res

	def survivor_upper(self, nb, sl, ex=0.0, sb=None, lb=None, kmax=4):
		"""Upper bound on the survivor fraction for nb-bit cofactors at limit sl+ex, optionally with a windowed (kmax, lb) large-prime restriction."""
		nb_idx = round(nb / self.step)
		sl_idx = floor((sl + ex) / self.step)
		return (self.two(nb_idx, sl_idx) if sb is None else self.two(nb_idx, sl_idx, floor((sb + 0.25) / self.step), (kmax, lb, (self.cap(nb) + 2) / 16.0 + 0.25))) / self.denominator[nb_idx]

def log2_li(log2x):
	"""log2 of the logarithmic-integral-style prime count 2^x/(x ln 2)*(1 + 1/(x ln 2) + 2/(x ln 2)^2), x = log2 of the bound."""
	x = log2x
	ln_x = x * ledger_tables.LN2
	return x - log2(ln_x) + log2(1.0 + 1.0 / ln_x + 2.0 / (ln_x * ln_x))

def log2_U_z6(lf, lg):
	"""log2 of the number of candidate primes-of-degree-1 relations scale U = (pi_f + pi_g + smooth tail)/6 for f/g bounds 2^lf, 2^lg (tau_6 orbit count)."""
	u_f = 2.0 ** log2_li(lf) / 6.0
	u_g = 2.0 ** log2_li(lg) / 6.0
	u_sqrt = (2.0 ** (0.5 * lf) / (0.5 * lf * ledger_tables.LN2) + 2.0 ** (0.5 * lg) / (0.5 * lg * ledger_tables.LN2)) / 6.0
	return log2(u_f + u_g + u_sqrt)

def ntt_cost(m, t_fac=1.0, d_fac=1.0):
	"""Instruction cost (Ir) of one NTT-based product of size m (best of 2^k and 3*2^k transform sizes; t scales transform cost, d scales pointwise cost; +512/point over the 2^26 memory threshold)."""
	if m <= 1:
		return 220.0 * d_fac
	if m > 1 << 55:
		return d_fac * ntt3_F(m) if d_fac > 1 else 3.0 * ntt3_F(ceil(m / 2.0)) + 20.0 * m
	lg = max(2, ceil(log2(m)))
	size = float(1 << lg)
	pow2_cost = t_fac * 46.5 * size * lg + d_fac * (220.0 * size + (512.0 * size if size > NTT_MEM_THRESHOLD else 0.0))
	size3 = 3.0 * float(1 << lg - 2)
	return min(pow2_cost, t_fac * 46.5 * size3 * (lg - 2) + d_fac * (364.0 * size3 + (512.0 * size3 if size3 > NTT_MEM_THRESHOLD else 0.0))) if size3 >= m and lg >= 3 else pow2_cost

def ntt3_F(M_prod):
	"""NTT cost of a product of M_prod limbs (A2_md of ceil(M_prod))."""
	return ntt_cost(ceil(max(M_prod, 1.0)))

def fft_F(M_prod):
	"""Alias of ntt3_F (FFT cost of a product of M_prod limbs)."""
	return ntt3_F(M_prod)

def _karatsuba_ir(n):
	"""Karatsuba/schoolbook Ir cost of an n-limb product (schoolbook 6n^2+16n+20 below 16 limbs, else recursive 3x half + 28n)."""
	return 6.0 * n * n + 16.0 * n + 20.0 if n <= 16 else min(6.0 * n * n + 16.0 * n + 20.0, 3.0 * _karatsuba_ir((n + 1) // 2) + 28.0 * n)

def mul_cost(M_prod, two=False):
	"""Ir cost of multiplying/squaring-pair of M_prod 64-bit limbs: minimum of NTT, Karatsuba (<= 512 half-limbs), and 52-bit-limb small NTT variants (sizes 2^k, 3*2^k, 5*2^k); two=True prices the paired (double) transform."""
	n = ceil(max(M_prod, 1.0))
	half = max(1, ceil(n / 2.0))
	t_fac = 5.0 / 3.0 if two else 1.0
	d_fac = 2.0 if two else 1.0
	best = ntt_cost(n, t_fac, d_fac)
	if half <= 512:
		best = min(best, d_fac * _karatsuba_ir(half))
	n_limbs52 = ceil(n * 64.0 / 52.0)
	if n_limbs52 <= 1 << 18:
		lg = max(2, ceil(log2(n_limbs52)))
		conv_cost = 16.0 * d_fac * n
		size = float(1 << lg)
		best = min(best, 2.0 / 3.0 * (t_fac * 46.5 * size * lg + d_fac * 220.0 * size) + conv_cost)
		if lg >= 3 and 3 * (1 << lg - 2) >= n_limbs52:
			size3 = 3.0 * float(1 << lg - 2)
			best = min(best, 2.0 / 3.0 * (t_fac * 46.5 * size3 * (lg - 2) + d_fac * 364.0 * size3) + conv_cost)
		if lg >= 4 and 5 * (1 << lg - 3) >= n_limbs52:
			size5 = 5.0 * float(1 << lg - 3)
			best = min(best, 2.0 / 3.0 * (t_fac * 46.5 * size5 * (lg - 3) + d_fac * 420.0 * size5) + conv_cost)
	return best

def mul_F(M_prod):
	"""Ir cost of one multiplication of M_prod limbs."""
	return mul_cost(M_prod, False)

def mul2_F(M_prod):
	"""Ir cost of the paired (two-transform) multiplication of M_prod limbs."""
	return mul_cost(M_prod, True)
KH_SPLIT_CAP = 0.3
KH_F_CAP = 0.08
KH_G_CAP = 0.17

def primorial_bits(lo, hi):
	"""Number of bits of the primorial over (2^lo, 2^hi]: 1.000028*(2^hi - 2^lo)/ln 2 (theta(x)/ln2 with the Chebyshev margin)."""
	return 1.000028 * (2.0 ** hi - (2.0 ** lo if lo else 0)) / ledger_tables.LN2 if lo == 0 else 1.000028 * 2.0 ** hi / ledger_tables.LN2

def pbits(lo, hi, cap=None):
	"""Bits of the smooth-prime product to 2^hi: primes <= 2^(hi/2) fully plus a Chebotarev cap fraction of the upper half (KH_SPLIT_CAP default)."""
	lo0 = lo
	cap_v = KH_SPLIT_CAP if cap is None else cap
	mid = 0.5 * hi
	low_part = primorial_bits(lo0, mid) if not lo0 or lo0 < mid else 0.0
	return low_part + cap_v * primorial_bits(max(lo0, mid) if lo0 else mid, hi)
_AF_CACHE = {}

def batch_tree_ir(pb, leaf=9, L=None, c_leaf=AF_LEAF_IR):
	"""Ir cost of the batch cofactor product/remainder tree for pb bits of primes with leaf size `leaf` words and L levels (picks best L in a window if None; cached in _AF_CACHE)."""
	c_leaf_v = c_leaf
	leaf_v = leaf
	n_words = ceil(pb / 64.0)
	if L is None:
		levels_est = ceil(log2((n_words + 1) / leaf_v))
		return min((batch_tree_ir(pb, leaf_v, lvl, c_leaf_v) for lvl in range(max(1, levels_est - 3), levels_est + 2)))
	cache_key = (n_words, leaf_v, L, c_leaf_v)
	cost = _AF_CACHE.get(cache_key)
	if cost is not None:
		return cost
	pad = L + 4
	size_at = lambda lvl: leaf_v * 2 ** lvl
	prod_cost = sum((2 ** (L - lvl) * (mul_F(2 * size_at(lvl - 1)) + AF_LIMB_OVERHEAD * 2 * size_at(lvl - 1)) for lvl in range(1, L + 1)))
	rem_cost = sum((2 ** (L - lvl) * (mul2_F(size_at(lvl) + pad) + 2.0 * AF_LIMB_OVERHEAD * (size_at(lvl - 1) + pad)) for lvl in range(1, L + 1)))
	cost = (prod_cost + rem_cost + AF_FINAL_MULS * mul_F(2 * (max(n_words, size_at(L)) + pad))) / 2 ** L + c_leaf_v
	_AF_CACHE[cache_key] = cost
	return cost

def _det_mat(mat):
	"""Floating-point determinant by Gaussian elimination with partial pivoting."""
	n = len(mat)
	a = [row[:] for row in mat]
	det = 1.0
	for col in range(n):
		piv = max(range(col, n), key=lambda row_i: abs(a[row_i][col]))
		if piv != col:
			a[col], a[piv] = (a[piv], a[col])
			det = -det
		pivot = a[col][col]
		det *= pivot
		for row in range(col + 1, n):
			factor = a[row][col] / pivot
			for c2 in range(col, n):
				a[row][c2] -= factor * a[col][c2]
	return det

def peel_stall(lf, lg, exc, nf=403.5, ng=468.2):
	"""Peeling fixed point: solves h = 1 - exp(-sum over 0.1-bit prime-size bins of rate*weight*exp(-rate*exc*(1-h))) for singleton-ideal removal at excess exc; returns h, the critical excess exc_crit (h crosses 0.75) and whether it stalls."""
	log2_u = log2_U_z6(lf, lg)
	terms = []
	for n_side, l_side in ((nf, lf), (ng, lg)):
		u_ratio = n_side / l_side
		n_steps = int(round((l_side - 30.0) * 10))
		for step_i in range(n_steps):
			lo_bits = 30.0 + step_i * 0.1
			hi_bits = lo_bits + 0.1
			kappa = kappa_rho(u_ratio, hi_bits / l_side)
			terms.append((2.0 ** (log2_u - hi_bits) * 6.0 * kappa, kappa * log(hi_bits / lo_bits)))

	def fixed_point(e_val):
		"""Fixed-point iteration (<= 100 steps, tol 1e-10) of the peel map starting at h = 1 for a given excess e_val."""

		def peel_step(h):
			"""One peel map step: h -> 1 - exp(-sum weight*exp(-rate*e_val*(1-h)))."""
			acc = 0.0
			one_minus_h = 1.0 - h
			for rate, weight in terms:
				rate_e = rate * e_val
				if rate_e < 100.0:
					acc += weight * exp(-rate_e * one_minus_h)
			return 1.0 - exp(-acc)
		h_cur = 1.0
		for it in range(100):
			h_new = peel_step(h_cur)
			if abs(h_new - h_cur) < 1e-10:
				return h_new
			h_cur = h_new
		return h_cur
	h = fixed_point(exc)
	lo_exc, hi_exc = (0.5, 1.0)
	for _it in range(24):
		mid = 0.5 * (lo_exc + hi_exc)
		if fixed_point(mid) > 0.75:
			lo_exc = mid
		else:
			hi_exc = mid
	return dict(h=h, exc_crit=hi_exc, stalls=h > 0.75)
_PEEL_CACHE = {}
_DESC_CACHE = {}

def sb_slab_occupancy(W_k, Rb, g00):
	"""Occupied fraction of the 5-D ball (radius Rb, Gram entry g00) covered by width-W_k slab grids averaged over 4 phase offsets; midpoint rule over 120 radial shells."""
	slab_w = W_k * sqrt(g00) / Rb
	occ = tot = 0.0
	n_steps = 120
	for step_i in range(n_steps):
		r_frac = (step_i + 0.5) / n_steps
		wgt = 5.0 * r_frac ** 4 / n_steps
		f_h = sqrt(max(0.0, 1.0 - r_frac * r_frac))
		tot += wgt * (32.0 / 35.0) * f_h ** 7
		occ_r = 0.0
		for phase in range(4):
			pos = -f_h - phase / 4.0 * slab_w
			while pos < f_h:
				seg_lo = max(-f_h, pos)
				seg_hi = min(f_h, pos + slab_w)
				if seg_hi > seg_lo:
					gap = 0.0 if seg_lo <= 0.0 <= seg_hi else min(abs(seg_lo), abs(seg_hi))
					occ_r += (seg_hi - seg_lo) * max(0.0, 1.0 - r_frac * r_frac - gap * gap) ** 3
				pos += slab_w
		occ += wgt * (occ_r / 4.0)
	return occ / tot

def compute_ledger(track='bn254-gt-dlp', use_db=True, c_tail_z6=None, cap_scale=1.0, strict_per_owner=True, swar_probe=None, srt_g_cap=None):
	"""Compute the full expected-work ledger (log2 units of 20,000 Ir) of the BN254 (6,2) STNFS plan: pool/yield solve for the shift q, per-cell collection costs, lists/storage, LA, descent, itemised rows, failure terms, exact rational gate K and the declared claim."""
	data = load_data()
	pool = data['pool_quad']
	geom = data['t4_geom']
	filtsim_raw = data['filtsim_raw']
	lf, lg, exc = (OP['lf'], OP['lg'], OP['exc'])
	p_min, p_cut, p_lat, lx2 = (OP['p_min'], OP['p_cut'], OP['p_lat'], OP['lx2'])
	assert p_lat == OP['p_mid'] and lx2 == lg
	slack, slack_b, w_sb = (OP['slack'], OP['slack_b'], OP['w_sb'])
	if c_tail_z6 is None:
		c_tail_z6 = OP['c_tail_z6']
	if swar_probe is None:
		swar_probe = 0.0
	ret2d_then_fs26 = ledger_tables.get_ret2d_exact_w(pmin=p_min, B=lg, odd=2, bstep=0.5)
	get_rg_bin, get_sf_bin = (ret2d_then_fs26['get_rg_bin'], ret2d_then_fs26['get_sf_bin'])
	classes23 = ledger_tables.get_exact_23_classes()
	class_list = classes23['classes']
	alpha_f = ALPHA_F_RAW + classes23['ex_f_bits']
	alpha_g = ALPHA_G_RAW + classes23['ex_g_bits']
	prim_factor = min(1.0, 0.683542 / (pool['n_prim_in'] / float(pool['n_in'])))
	log2_U = log2_U_z6(lf, lg)
	log2_target = log2_U + log2(exc) + OP['margin']
	frac_reg = pool['frac_reg']
	frac_reg_trunc = pool['frac_reg_trunc']
	inv_frac_reg = 1.0 / frac_reg
	inv_frac_trunc = 1.0 / frac_reg_trunc
	log2_V_base = pool['log2_V0'] + log2(frac_reg)
	n_in = pool['n_in']
	bins = pool['bins']
	assert sum((x[2] for x in bins)) == pool['n_prim_in'] and sum((x[1] for x in pool['nonprim_bins'])) == pool['n_nonprim_in'] and (pool['n_prim_in'] + pool['n_nonprim_in'] == n_in)
	rho_tab = rho_tab_1024()
	rho_tab_top = len(rho_tab) - 1
	inv_lf = 1.0 / lf
	inv_lg = 1.0 / lg
	euler_log2 = 0.5772156649015329 / ledger_tables.LN2
	active_bins = [(a_bin_c, b_bin_c, n_prim_c) for a_bin_c, b_bin_c, n_prim_c, n_all_c in bins if n_prim_c]
	a_bins = sorted({rec_a[0] for rec_a in active_bins})
	b_bins = sorted({rec_b[1] for rec_b in active_bins})
	u_vf, u_vg, sparse_fg = (classes23['u_vf'], classes23['u_vg'], classes23['sparse_fg'])
	n_uf = len(u_vf)
	sumprod = math.sumprod

	def rho_debruijn(u, ln):
		"""Smoothness probability with de Bruijn first-order correction: rho(u) - gamma*rho(u-1)/ln (floored at 1e-300), using the 1024-grid table."""
		if u <= 1.0:
			return 1.0
		u_scaled = u * 1024.0
		i_lo = int(u_scaled)
		rho_u = rho_tab[i_lo] + (u_scaled - i_lo) * (rho_tab[i_lo + 1] - rho_tab[i_lo]) if i_lo < rho_tab_top else rho(u)
		u_m1 = u - 1.0
		if u_m1 <= 1.0:
			rho_um1 = 1.0
		else:
			um1_scaled = u_m1 * 1024.0
			j_lo = int(um1_scaled)
			rho_um1 = rho_tab[j_lo] + (um1_scaled - j_lo) * (rho_tab[j_lo + 1] - rho_tab[j_lo]) if j_lo < rho_tab_top else rho(u_m1)
		corrected = rho_u - euler_log2 * rho_um1 / ln
		return corrected if corrected > 1e-300 else 1e-300

	def yield_at_shift(d):
		"""Yield at radius-shift d (units of bits: 48*d on f, 12*d on g): returns (log2 relations, mean retention h, second moment, mean f-norm bits, mean g-norm bits, mean rg)."""
		sum_h = sum_h2 = sum_nf = sum_ng = sum_rg = 0.0
		shift_f = 48.0 * d
		shift_g = 12.0 * d
		prim_corr = 0.9986 * prim_factor
		rho_f_tab = {a_key: [rho_debruijn((a_key + shift_f - uvf + alpha_f) * inv_lf, a_key + shift_f - uvf + alpha_f) if use_db else rho((a_key + shift_f - uvf + alpha_f) * inv_lf) for uvf in u_vf] for a_key in a_bins}
		ret_g = {}
		ret_g_rg = {}
		for b_bin in b_bins:
			ng_shifted = b_bin + shift_g
			g_vals = []
			g_vals_rg = []
			for uvg in u_vg:
				room = slack - uvg
				if room < 10.0:
					g_vals.append(0.0)
					g_vals_rg.append(0.0)
					continue
				rg = get_rg_bin(ng_shifted, slack, uvg)
				ng_adj = ng_shifted - uvg + alpha_g
				g_term = (rho_debruijn(ng_adj * inv_lg, ng_adj) if use_db else rho(ng_adj * inv_lg)) * rg
				g_vals.append(g_term)
				g_vals_rg.append(g_term * rg)
			acc_g = [0.0] * n_uf
			acc_g_rg = [0.0] * n_uf
			for wt, fi, gi in sparse_fg:
				acc_g[fi] += wt * g_vals[gi]
				acc_g_rg[fi] += wt * g_vals_rg[gi]
			ret_g[b_bin] = acc_g
			ret_g_rg[b_bin] = acc_g_rg
		for a_bin, b_bin, cnt in active_bins:
			rho_f = rho_f_tab[a_bin]
			ret = sumprod(rho_f, ret_g[b_bin])
			ret_rg = sumprod(rho_f, ret_g_rg[b_bin])
			rg_mean = ret_rg / ret if ret > 0.0 else 0.0
			ret *= prim_corr
			wret = cnt * ret
			sum_h += wret
			sum_h2 += cnt * (ret * ret)
			sum_nf += wret * (a_bin + shift_f)
			sum_ng += wret * (b_bin + shift_g)
			sum_rg += wret * rg_mean
		h_mean = sum_h / n_in
		return (log2_V_base + shift_g + log2(max(h_mean, 1e-300)), h_mean, sum_h2 / n_in, sum_nf / sum_h - CONTENT_BITS, sum_ng / sum_h, sum_rg / sum_h)
	q_lo, q_hi = (-0.07, -0.03)
	f_lo, f_hi = (yield_at_shift(q_lo)[0] - log2_target, yield_at_shift(q_hi)[0] - log2_target)
	for _ in range(9):
		q_new = q_hi - f_hi * (q_hi - q_lo) / (f_hi - f_lo) if f_hi != f_lo else 0.5 * (q_lo + q_hi)
		f_new = yield_at_shift(q_new)[0] - log2_target
		if f_new < 0.0:
			q_lo, f_lo = (q_new, f_new)
		else:
			q_hi, f_hi = (q_new, f_new)
		if abs(f_new) < 1e-10:
			break
	shift_q = q_new
	log2_rels, h_ret, h2, nf_rel, ng_rel, r_g = yield_at_shift(shift_q)
	se_samp = sqrt(max(h2 - h_ret * h_ret, 0.0) / n_in) / max(h_ret, 1e-300) / ledger_tables.LN2
	se_frac = sqrt((1.0 - frac_reg) / (pool['n_total'] * frac_reg)) / ledger_tables.LN2
	se_bits = sqrt(se_samp * se_samp + se_frac * se_frac)
	log2_V = log2_V_base + 12.0 * shift_q
	n_cells = 2.0 ** log2_V
	gram_a = geom['GA']
	gram_b = geom['GB']
	gb00 = gram_b[0][0]
	det_ga = _det_mat(gram_a)
	det_gb = _det_mat(gram_b)
	gb_ga_ratio = gram_b[0][0] / gram_a[0][0]
	scale_q = 2.0 ** shift_q
	Ra = pool['ra0'] * scale_q
	Rb_GA = pool['rb0_ga'] * scale_q
	Rb_ga_m = Rb_GA * sqrt(gb_ga_ratio)
	Ra_eff = Ra * sqrt(QA_MAX)
	Rb_eff = Rb_ga_m * sqrt(QB_MAX)
	Na_ball = 1.0 / 6.0 * (pi ** 3 / 6.0) * Ra_eff ** 6 / sqrt(det_ga)
	Vb_ball = 0.5 * (pi ** 3 / 6.0) * Rb_eff ** 6 / sqrt(det_gb)
	Vb = Vb_ball
	Na = Na_ball
	log2_Na = log2(Na_ball)
	log2_Vb = log2(Vb_ball)
	ga00 = gram_a[0][0]
	gram_schur = [[gram_a[row_i][col_j] - gram_a[row_i][0] * gram_a[0][col_j] / ga00 for col_j in range(1, 6)] for row_i in range(1, 6)]
	det_schur = _det_mat(gram_schur)
	L_max = 2.0 * Ra_eff / sqrt(ga00)
	N5 = 1.0 / 6.0 * (8.0 * pi ** 2 / 15.0) * Ra_eff ** 5 / sqrt(det_schur)
	L_b_avg = Na / N5
	n_shells = B_A_SHELLS
	shell_edges = [0.0, 0.455, 0.855]
	vb_per_shell = Vb / n_shells
	assert vb_per_shell + 1.0 < 1 << 51
	score_slots = 1 << ceil(log2(vb_per_shell + 1.0))
	score_arena = (L_max + 2.0) * (2.0 * score_slots) + vb_per_shell * 4.0
	score_arena_log2 = log2(score_arena)
	vb_score_log2 = log2(Vb_ball * 2.0)
	w_ll_max = max((2.0 ** x / y for w, x, y, z in B2_WINDOWS if z == 'll'), default=0.0)
	w_x4_max = max((2.0 ** x / y for w, x, y, z in B2_WINDOWS if z == 'x4'), default=0.0)
	b2_1p_ram_log2 = log2(max(8.0 * (vb_per_shell + 1.0) + 32.0 * vb_per_shell + 8.0 * w_ll_max, 48.0 * vb_per_shell + 8.0 * (w_x4_max + 1.0)) + 8.25 * Vb + score_arena)
	b2_build_1p_ram_log2 = log2(max(8.0 * (vb_per_shell + 1.0) + 32.0 * vb_per_shell + 8.0 * w_ll_max, 48.0 * vb_per_shell + 8.0 * (w_x4_max + 1.0)) + 8.25 * Vb)
	c0_gram = gram_a[0][0] / 3.0
	emb_w_max = max((abs(complex(x, y)) for x, y in geom['EMB_W']))
	gram_eps = 1.00003
	S_a_bound = gram_eps * Ra * Ra / c0_gram
	S_b_bound = gram_eps * Rb_GA * Rb_GA / c0_gram
	sup_nf_bits = 6.0 * log2(max((sum((w * (y * S_a_bound) ** z * ((1.0 - y) * S_b_bound) ** (4 - z) for z, w in enumerate((3.0, 14.072, 19.9, 7.349, 1.0)))) for y in (x / 500.0 for x in range(501))))) - 24.0 * log2(3.0)
	sup_ng_bits = 6.0 * log2(gram_eps * max(((U_BN254 + 1) * emb_w_max + 2.0) * (Ra * Ra * QA_MAX / c0_gram), Rb_GA * Rb_GA * QB_MAX / c0_gram) / 3.0)
	sb_row = L_b_avg / w_sb + 1.0
	max_sb = 0
	cr2_tight = ceil(sb_row * w_sb / L_b_avg * 1.005 * 1000.0) / 1000.0
	sb_info = dict(cr2=sb_row * w_sb / L_b_avg, sb_row=sb_row, max_sb=max_sb, frac_reg_analytic=0.6586)
	batch_f = batch_tree_ir(pbits(0, lf, KH_F_CAP), leaf=7, L=50)
	batch_g = batch_tree_ir(pbits(0, p_min, KH_G_CAP if srt_g_cap is None else srt_g_cap), leaf=8, L=13 if srt_g_cap is None else None, c_leaf=C_SRT_G_LEAF)
	f_cost = (batch_f + 64.0, C_F_POST_A + C_F_POST_B)
	nonprim_bins = pool['nonprim_bins']
	cof_sum = sf_sum = s0_sum = 0.0
	n_prim_seen = 0
	rho2_tab = {a_key: [min(1.0, 2.0 * rho((a_key + 48.0 * shift_q - uvf + alpha_f) * inv_lf)) for uvf in u_vf] for a_key in a_bins}
	sf_by_b = {}
	for b_bin in b_bins:
		b_shifted = b_bin + 12.0 * shift_q
		sg_list = []
		sf_list = []
		for uvg in u_vg:
			sg_v, sf_v = get_sf_bin(b_shifted, slack, uvg)
			sg_list.append(sg_v)
			sf_list.append(sf_v)
		surv_g = surv_f = 0.0
		surv_f_vec = [0.0] * n_uf
		for wt, fi, gi in sparse_fg:
			surv_g += wt * sg_list[gi]
			surv_f += wt * sf_list[gi]
			surv_f_vec[fi] += wt * sf_list[gi]
		sf_by_b[b_bin] = (surv_g, surv_f, surv_f_vec)
	for a_bin, b_bin, n_prim_bin, n_all_bin in bins:
		n_prim_seen += n_prim_bin
		if not n_prim_bin:
			continue
		surv_g, surv_f, surv_f_vec = sf_by_b[b_bin]
		cof_bin = surv_g * (C_NORM_G + batch_g) + surv_f * (C_NORM_F + f_cost[0]) + sumprod(rho2_tab[a_bin], surv_f_vec) * f_cost[1]
		cof_sum += n_prim_bin * cof_bin
		sf_sum += n_prim_bin * surv_g
		s0_sum += n_prim_bin * surv_f
	n_nonprim_seen = 0
	cof_np_sum = sf_np_sum = 0.0
	for b_bin_np, n_np in nonprim_bins:
		n_nonprim_seen += n_np
		sf_np = ret2d_then_fs26['get_sf_nonprim'](b_bin_np + 12.0 * shift_q, slack)
		cof_np_sum += n_np * (sf_np * C_NORM_G)
		sf_np_sum += n_np * sf_np
	assert n_prim_seen == pool['n_prim_in'] and n_nonprim_seen == pool['n_nonprim_in'] and (n_prim_seen + n_nonprim_seen == n_in)
	cof_sum += cof_np_sum
	sf_sum += sf_np_sum
	sf = sf_sum / n_in
	cof = cof_sum / n_in + 64.0 * sf
	cof_np = cof_np_sum / n_in
	s0 = s0_sum / n_in
	c_hit = C_HIT_LO if strict_per_owner else 1.8
	n_primes_b1a = 1.001 * (2.0 ** log2_li(P_B1_SPLIT) - 2.0 ** log2_li(p_min))
	n_primes_b1b = 1.001 * (2.0 ** log2_li(p_cut) - 2.0 ** log2_li(P_B1_SPLIT))
	n_primes_b1c = 1.001 * (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(p_cut))
	n_primes_b1 = n_primes_b1a + n_primes_b1b + n_primes_b1c
	qa_shell = [QA_MAX, min(QA_MAX, 1.0 - shell_edges[1] + SC_GUARD_DELTA)]
	na_shell_sum = sum((Na * (qa_shell[y] / QA_MAX) ** 3 for y in range(n_shells)))
	n5_shell_sum = sum((N5 * (qa_shell[y] / QA_MAX) ** 2.5 for y in range(n_shells)))
	cellmult_b1a = inv_frac_trunc * S_B1A_SEC
	cellmult_b1b = inv_frac_trunc * S_B1B_SEC
	cellmult_b1c = inv_frac_trunc
	cellmult_sc = inv_frac_trunc * S_SC_SEC
	cellmult_lb2 = inv_frac_trunc * S_LB2_SEC
	C_B1A_ROW = C_B1_ROW + 2.0 + C_B1_ROW_RUN * RUNS_B1A_SEC
	C_B1B_ROW = C_B1_ROW + 2.0 + C_B1_ROW_RUN * RUNS_B1B_SEC
	C_B1C_ROW = C_B1_ROW + 2.0 + C_B1_ROW_RUN
	C_SB_ENTER_EFF = C_SB_ENTER_X4 + C_B1_ROW_RUN * max(0.0, RUNS_LB2_SEC - 1.0)
	b1_delta_save = ledger_tables.b1_delta_save_per_cell(cellmult_b1a, p_min) if strict_per_owner else 0.0
	rep_lo = (_WKF * B1_PREF_COV * (cellmult_b1a * log(P_B1_SPLIT / p_min) + cellmult_b1b * log(p_cut / P_B1_SPLIT)) + cellmult_b1c * log(p_lat / p_cut)) * (c_hit * 1.004 + 0.06) + (n_primes_b1a * Na * C_B1A_ROW + n_primes_b1b * Na * C_B1B_ROW + n_primes_b1c * Na * C_B1C_ROW + n_primes_b1 * n5_shell_sum * 64.0) / n_cells - b1_delta_save
	rep_b0 = 0.0
	assert not B2_WINDOWS or (B2_WINDOWS[0][0] == p_cut and B2_WINDOWS[-1][1] == p_lat)
	p_total_b2 = p_occ_sum = probe = occ_sb = hi_ap = b2_list_ir = b2_list_bytes = 0.0
	for w_lo, w_hi, w_g, w_kind in B2_WINDOWS:
		n_primes_w = 1.001 * (2.0 ** log2_li(w_hi) - 2.0 ** log2_li(w_lo))
		sb_occ = sb_slab_occupancy(w_g, Ra_eff, ga00) * cellmult_lb2
		for shell in range(n_shells):
			shell_scale = sqrt(qa_shell[shell] / QA_MAX)
			Lb_shell = L_b_avg * shell_scale
			N5_shell = N5 * shell_scale ** 5
			sb_per_row = Lb_shell / float(w_g) + 1.0
			occ_sb += n_primes_w * N5_shell * (sb_per_row * C_SB_ENTER_EFF if w_kind == 'x4' else sb_per_row * 3.5 + 7.05) / n_cells
		len_bnd = min(L_b_avg, 2.0 * w_g)
		len_int = max(0.0, L_b_avg - 2.0 * w_g)
		len_edge = 1.005 * w_g
		c_int = C_B2_INT_X4 if w_kind == 'x4' else 6.55 + B2_SB_EXTRA
		x_bnd = min(1.0, 2.0 * w_g / L_max)
		p_hit_bnd = 1.0 - (1.0 - x_bnd * x_bnd) ** 2.5
		c_bnd_hit = (1.0 - p_hit_bnd) * C_B2_BND1_HIT + p_hit_bnd * C_B2_BND_HIT + B2_SB_EXTRA
		c_bnd_miss = (1.0 - p_hit_bnd) * C_B2_BND1_MISS + p_hit_bnd * C_B2_BND_MISS + B2_SB_EXTRA
		c_b2_sb = (len_int * c_int + len_bnd * c_bnd_hit + len_edge * c_bnd_miss) / L_b_avg
		hi_ap += sb_occ * log(w_hi / w_lo) * c_b2_sb
		p_total_b2 += n_primes_w
		p_occ_sum += n_primes_w
		n_pairs_w = 1.001 * 0.5 * (2.0 ** (2.0 * w_hi) / (2.0 * w_hi * ledger_tables.LN2 - 1.0) - 2.0 ** (2.0 * w_lo) / (2.0 * w_lo * ledger_tables.LN2 - 1.0))
		c_list_b2 = C_LIST_B2 if w_kind == 'x4' else 21.9
		c_alloc_b2 = 2.75 if w_kind == 'x4' else 0.6
		b2_list_ir += 0.5 * n_primes_w * Vb * c_list_b2 + n_shells * N_SEC_ALLOC * c_alloc_b2 * (n_pairs_w / w_g)
		b2_list_bytes += B2_PREFIX_MULT * 2.0 * (8.0 * (Vb + n_shells * N_SEC_ALLOC) * (0.5 * n_primes_w) + n_shells * N_SEC_ALLOC * 8.0 * (n_pairs_w / w_g))
	p_ent_sum = p_occ_sum
	ln_ratio = log(lx2 / p_lat)
	c_lat_use = (C_LAT_LEAF - (ledger_tables.EMIT8_LEAF_SAVING if ledger_tables.EMIT8_ON else 0.0) + PT_FB_EXC if PT_ON else C_LAT_EMIT_V43B + C_LAT_APPLY) + (swar_probe if swar_probe else 0.0)
	lat_b2 = ln_ratio * c_lat_use * inv_frac_reg + LAT_B2_EXTRA
	n_orb_lat = 2.0 * KH_G_CAP * (2.0 ** log2_li(lx2) - 2.0 ** log2_li(p_lat))
	lat_lll = n_orb_lat * (C_LAT_LLL + C_LAT_EXC + (PT_CERT_IR + PT_BUILD_IR if PT_ON else 0.0)) / n_cells
	scan_zero = 1.05 * cellmult_sc * (C_SCAN_G8 + (8 - 1) * (C_SCAN_ZERO - C_SCAN_G8) / L_b_avg) + 1024.0 * sf * 1.05 * cellmult_sc
	total_cell = rep_lo + probe + occ_sb + hi_ap + lat_b2 + lat_lll + scan_zero + cof
	collection = log2(n_cells * total_cell * OP['work_allow'] / ledger_tables.IR_PER_UNIT)
	n_pr_ab = 1.001 * 0.5 * (2.0 ** log2_li(p_cut) - 2.0 ** log2_li(p_min))
	n_pr_c = 1.001 * 0.5 * (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(p_cut))
	n_pair_b1a = 1.001 * 0.5 * 2.0 ** (2.0 * P_B1_SPLIT) / (2.0 * P_B1_SPLIT * ledger_tables.LN2 - 1.0)
	n_pair_b1b = 1.001 * 0.5 * (2.0 ** (2.0 * p_cut) / (2.0 * p_cut * ledger_tables.LN2 - 1.0) - 2.0 ** (2.0 * P_B1_SPLIT) / (2.0 * P_B1_SPLIT * ledger_tables.LN2 - 1.0))
	n_pair_b1c = 1.001 * 0.5 * (2.0 ** (2.0 * p_lat) / (2.0 * p_lat * ledger_tables.LN2 - 1.0) - 2.0 ** (2.0 * p_cut) / (2.0 * p_cut * ledger_tables.LN2 - 1.0))
	b1_list_ir = (n_pr_ab + 1.0) * (C_LIST_B1 * Vb * B1_LIST_WHEEL_X) + (n_pr_c + 1.0) * (C_LIST_B1 * Vb) + 4.75 * ((n_pair_b1a * n_shells * N_SEC_B1A * K_RAD_B1A + n_pair_b1b * n_shells * N_SEC_B1B * K_RAD_B1B) * 8.0 + n_pair_b1c * n_shells)
	b1_bytes_ab = 8.0 * Vb * n_pr_ab * B1_LIST_WHEEL_X + 8.0 * (n_pair_b1a * n_shells * N_SEC_B1A * K_RAD_B1A + n_pair_b1b * n_shells * N_SEC_B1B * K_RAD_B1B) * 8.0
	b1_bytes_c = 8.0 * Vb * n_pr_c + 8.0 * n_pair_b1c * n_shells
	avg_b2_list_ir = C_LIST_B1
	const_ew = float(79151674016786875)
	const_ex = float(1742253282175423500)
	Na_guard = Na_ball * (1.0 + SC_GUARD_DELTA) ** 3
	Vb_guard = Vb_ball * (1.0 + SC_GUARD_DELTA) ** 3
	stor_out = ledger_tables.storage_bound()
	assert stor_out['ok']
	n_list_shards = float(ledger_tables.N_LIST)
	n_b_nodes = float(ledger_tables.N_B)
	n_sc_nodes = float(ledger_tables.N_SC)
	lists_fixed_ir = Na_guard * (1000.0 + 12.0 * log2(Na_guard)) + Vb_guard * (1000.0 + 12.0 * log2(Vb_guard)) + 2.0 * const_ew + 3.0 * const_ex + 16.0 * float(1 << 37) + 16.0 * float(1 << 27) + 50.0 * (6.0 * Vb_guard + 8.0 * Na) + 20.0 * Vb + 1.035 * (n_list_shards + n_b_nodes) * Vb + 128.0 * Na + n_list_shards * (4.4 * Na + 8.4 * n5_shell_sum)
	lists = log2((b1_list_ir + b2_list_ir + lists_fixed_ir) / ledger_tables.IR_PER_UNIT)
	score_rows_total = 2.0 ** stor_out['score_rows_total_log2']
	score_node_bytes = 2.0 ** stor_out['score_node_log2']
	cs_blocks_max = int(ceil(score_node_bytes / CS_BLOCK_BYTES))
	assert cs_blocks_max < 1 << 26
	score_node_log2 = stor_out['score_node_log2']
	emitter_bytes = 2.0 ** stor_out['emitter_log2']
	emitter_log2 = stor_out['emitter_log2']
	b1_scratch = 18.0 * Vb + 256.0 * 2.0 ** p_lat
	sb1_bytes = 2.0 ** stor_out['SB1_log2']
	assert 7.0 * sb1_bytes <= 0.5 * Na
	list_1node_ram_log2 = log2(SHARD_BYTES_CAP + max(2.0 ** b2_build_1p_ram_log2, float(1 << 57)) + n_sc_nodes * 16416.0 + 1072.0 * sb1_bytes)
	assert b1_scratch < float(1 << 57)
	lists_node_extra = 64.0 * Vb + 65536.0 * 2.0 ** p_cut + 8.0 * 2.0 ** p_lat
	p64_bytes = 8.0 * 56.0 * (n_pair_b1a * 8.0 * N_SEC_B1A + n_pair_b1b * 8.0 * N_SEC_B1B) + 56.0 * n_pair_b1c * n_shells if LS64_ON else 0.0
	b1_cuts = sorted({p_min, P_B1_SPLIT, p_cut, p_lat} | {(wheel_k - 0.5) / 0.35 for wheel_k in range(8, 20) if p_min < (wheel_k - 0.5) / 0.35 < p_lat})
	b1_band_shards = sum((max(1, ceil((8.0 * Vb * 1.001 * 0.5 * (2.0 ** log2_li(hi_cut) - 2.0 ** log2_li(lo_cut)) * (8.0 if hi_cut <= p_cut else 1.0) + 8.0 * (1.001 * 0.5 * (2.0 ** (2.0 * hi_cut) / (2.0 * hi_cut * ledger_tables.LN2 - 1.0) - 2.0 ** (2.0 * lo_cut) / (2.0 * lo_cut * ledger_tables.LN2 - 1.0))) * n_shells * (N_SEC_B1A * K_RAD_B1A * 8.0 if hi_cut <= P_B1_SPLIT else N_SEC_B1B * K_RAD_B1B * 8.0 if hi_cut <= p_cut else 1.0) + 56.0 * (1.001 * 0.5 * (2.0 ** (2.0 * hi_cut) / (2.0 * hi_cut * ledger_tables.LN2 - 1.0) - 2.0 ** (2.0 * lo_cut) / (2.0 * lo_cut * ledger_tables.LN2 - 1.0))) * (64.0 * N_SEC_B1A if hi_cut <= P_B1_SPLIT else 64.0 * N_SEC_B1B if hi_cut <= p_cut else n_shells)) / SHARD_BYTES_CAP)) for lo_cut, hi_cut in zip(b1_cuts[:-1], b1_cuts[1:])))
	assert b1_band_shards <= ledger_tables.N_LIST
	assert (b1_bytes_ab * 8 / B1_LIST_WHEEL_X + b1_bytes_c + b2_list_bytes + p64_bytes) / n_list_shards + lists_node_extra < SHARD_BYTES_CAP
	assert list_1node_ram_log2 <= stor_out['list_node_log2']
	six_unused = 6
	ram_log2 = stor_out['machine_total_log2']
	peak_global_ram_log2 = ram_log2
	stor_bound = stor_out
	emb_sum_a = sum((510.0 * max((abs(complex(geom['EMB_ZK'][y][x][0], geom['EMB_ZK'][y][x][1])) for y in range(3))) for x in range(6)))
	emb_sum_b = sum(((1022.0 if x == 1 else 510.0) * max((abs(complex(geom['EMB_ZK'][y][x][0], geom['EMB_ZK'][y][x][1])) for y in range(3))) for x in range(6)))
	log2_pf_bound = 6.0 * log2(U_BN254 * emb_w_max * emb_sum_a ** 2 + emb_sum_b ** 2)
	det_max_pf_lat = int(floor(log2_pf_bound / p_lat))
	delta5 = sqrt(max((sum(((0.5 if x >> y & 1 else -0.5) * gram_schur[y][w] * (0.5 if x >> w & 1 else -0.5) for y in range(5) for w in range(5))) for x in range(32))))
	n5_disc_ub = 2.0 * N5 * (1.0015 + delta5 / Rb_ga_m) ** 5

	def k5_expected(rec):
		"""Expected K5 (relation-weight factor) per column for one filtsim record: unit fraction at C_UNIT_5, 2-4 unit columns, and generic C_GEN_1 columns."""
		if len(rec) >= 12:
			unit_frac, n_cols2, n_cols3, n_cols4, n_gen, n_nonunit = (rec[6], rec[7], rec[8], rec[9], rec[10], rec[11])
			assert abs(unit_frac + (n_cols2 + n_cols3 + n_cols4 + n_gen) / n_nonunit - 1.0) < 0.0005
			return unit_frac * C_UNIT_5 + (n_cols2 * 2.0 * C_UNIT_5 + n_cols3 * 3.0 * C_UNIT_5 + n_cols4 * 4.0 * C_UNIT_5 + n_gen * C_GEN_1) / n_nonunit
		if len(rec) == 8:
			return rec[7]
		return rec[6] * C_UNIT_5 + (1.0 - rec[6]) * C_GEN_1

	def filtsim_stats(key):
		"""Aggregate the filtsim runs of one key into mean/SE/max of N_sw, N_l, k5, tab_r, unit fraction and min ncols."""
		runs = filtsim_raw[key]
		n_runs = len(runs)

		def col_stats(idx):
			"""Mean, standard error and maximum over runs of record column idx."""
			vals = [r_[idx] for r_ in runs]
			mean = sum(vals) / n_runs
			var = sum(((v - mean) ** 2 for v in vals)) / (n_runs - 1) if n_runs > 1 else 0.0
			return (mean, sqrt(var / n_runs), max(vals))
		n_sw_u, n_sw_se, n_sw_max = col_stats(1)
		n_l_u, n_l_se, n_l_max = col_stats(2)
		k5_ev, se_ignored, k5_col_max = col_stats(3)
		tab_r, se_ignored, tab_r_max = col_stats(4)
		unit_frac, se_ignored, se_ignored = col_stats(5)
		exp_unit, se_ignored, se_ignored = col_stats(6)
		k5_vals = [k5_expected(rec) for rec in runs]
		k5_exp = sum(k5_vals) / n_runs
		min_ncols = min((rec[14] for rec in runs)) if len(runs[0]) >= 15 else 0
		return dict(n=n_runs, N_sw_U=n_sw_u, N_sw_se=n_sw_se, N_sw_max=n_sw_max, N_l_U=n_l_u, N_l_se=n_l_se, N_l_max=n_l_max, k5_ev=k5_ev, k5_exp=k5_exp, k5_exp_max=max(k5_vals), tab_r=tab_r, tab_r_max=tab_r_max, unit_frac=unit_frac, exp_unit=exp_unit, min_ncols=min_ncols)
	filtsim_prefix = 'm184_z6_61.50_61.50_e0.72_W100_'
	filtsim_runs = [filtsim_stats(f'{filtsim_prefix}{scale_exp}') for scale_exp in range(20, 29)]
	assert all((x['n'] >= 4 for x in filtsim_runs))
	fs20, fs21, fs22, fs23, fs24, fs25, ret2d_then_fs26, fs27, fs28 = filtsim_runs
	nu_sw_cap = NC27 * cap_scale + TEXC_LA / 2.0 ** log2_U if LLA_ON else NU_SW_CAP * cap_scale
	nu_l_cap = nu_sw_cap if LLA_ON else NU_L_CAP * cap_scale
	k5_cap = K5_CAP * (K5_LLA if LLA_ON else 1.0)
	tab_r_cap = TAB_R_CAP
	pf_rl_cap = NU_L_CAP / NU_SW_CAP
	log2_Ns_cap = log2_U + log2(nu_sw_cap)
	log2_N_cap = log2_U + log2(nu_l_cap)
	n_sm_cols = 5
	c_prod = (W_ROW * k5_cap * tab_r_cap + c_tail_z6) / pf_rl_cap
	c_prod_rec = (W_ROW * (2.0 * k5_cap) * tab_r_cap + C_TAIL_REC) / pf_rl_cap if LA_LS64_ON else c_prod

	def bw_len(log2_N, blk_m, blk_n):
		"""Number of block-Wiedemann sequence terms for N = 2^log2_N unknowns and blocks (blk_m, blk_n), including the 1/128 slack and +6 pad."""
		return (1.0 + 0.0078125) * (2.0 ** log2_N + n_sm_cols) * (1.0 / blk_m + 1.0 / blk_n) + 6.0

	def bw_gen_log2(log2_N, blk_m, blk_n):
		"""log2 (units of 20,000 Ir) of the shifted sigma-basis (PM-basis) generator cost for the BW sequence of Cr."""
		seq_len = bw_len(log2_N, blk_m, blk_n)
		dim = blk_m + blk_n
		return log2(4.0 * dim ** 3 * ceil(log2(seq_len)) * (fft_F(18.0 * seq_len) + 640.0 * seq_len) / ledger_tables.IR_PER_UNIT)
	la_best = None
	for bw_m in (768,) if LLA_ON else (256, 512, 768, 1024):
		for bw_n in (32,) if LLA_ON else (24, 32, 40, 48):
			n_cap = 2.0 ** log2_N_cap
			seq_len = bw_len(log2_N_cap, bw_m, bw_n)
			base_len = n_cap * (1.0 / bw_m + 1.0 / bw_n)
			len_ratio = seq_len / base_len
			rec_ratio = max(base_len, (1.0 + 0.0078125) * (n_cap + n_sm_cols) / bw_n + 4.0) / base_len
			la_per_N2 = (c_prod + 28.0) * (bw_n / bw_m + 1.0) * len_ratio + (1.0 / bw_m + 1.0 / bw_n) * (c_prod_rec + (n_sm_cols * 97.0 + (bw_n - n_sm_cols) * 40.0) + 270.0) * rec_ratio
			la_per_N = (bw_m + bw_n) * 270.0 + (80.0 * W_ROW if LA_LS64_ON else 0.0)
			la_log2 = log2((n_cap * n_cap * la_per_N2 + n_cap * la_per_N + LA_FIXED_IR_A + LA_FIXED_IR_B + LA_FIXED_IR_C + LA_FIXED_IR_D + 2.0 ** 20) / ledger_tables.IR_PER_UNIT)
			gen_log2 = bw_gen_log2(log2_N_cap, bw_m, bw_n)
			both_log2 = log2(2.0 ** la_log2 + 2.0 ** gen_log2)
			if la_best is None or both_log2 < la_best['both']:
				Ns_cap = 2.0 ** log2_Ns_cap
				s_words = ceil(bw_n / 8.0)
				spmv_mem = Ns_cap * (256.0 * s_words + 256.0 * s_words + W_ROW * 8.0 + (32.0 * W_ROW + 96.0 if LA_LS64_ON else 0.0)) + 2.0 ** 55.04 * s_words + 65.0 * 2.0 ** 53
				pm_basis_mem = (3.0 * (bw_m + bw_n) * bw_m + bw_m * bw_n) * seq_len * 32.0
				mem_1own_log2 = log2(spmv_mem + pm_basis_mem)
				la_best = dict(la=la_log2, gen=gen_log2, both=both_log2, m=bw_m, n=bw_n, mem_1own=mem_1own_log2, spmv_mem_log2=log2(spmv_mem), pm_basis_mem_log2=log2(pm_basis_mem), log2_N_cap=log2_N_cap, log2_Ns_cap=log2_Ns_cap, c_prod=c_prod)
	peel_key = (lf, lg, exc)
	if peel_key not in _PEEL_CACHE:
		_PEEL_CACHE[peel_key] = peel_stall(lf, lg, exc, nf=nf_rel, ng=ng_rel)
	peel = _PEEL_CACHE[peel_key]
	log2_rels_lo = log2_rels - 2.25 * se_bits
	desc_key = (round(log2_rels_lo, 3), round(peel['h'], 4))
	if desc_key not in _DESC_CACHE:
		_DESC_CACHE[desc_key] = ledger_descent.evaluate_descent(data['descent'], rho, fft_F, batch_tree_ir, pbits, log2_rels=log2_rels_lo, peel_h=peel['h'], nf_main=nf_rel, ng_main=ng_rel)
	desc = _DESC_CACHE[desc_key]
	log2_rels_hi = log2_rels + 2.25 * se_bits
	log2_unit = log2(ledger_tables.IR_PER_UNIT)
	lmax = max(lf, lg)
	canon = log2_Na + 42.8 - log2_unit
	r_bits = R_BN254.bit_length()
	sm_const_f = 1695744 + 2 ** 17 + 147456 + 184320 + 49152
	sm_const_g = 92160 + 2 ** 15 + 36864 + 46080 + 12288
	sm = log2_rels_hi + log2(48 * r_bits * sm_const_f + 12 * r_bits * sm_const_g) - log2_unit
	misc = log2(2.0 ** 53 + (PT_GLOBAL_IR if PT_ON else 0.0) + 64.0 * n_sc_nodes + 2.0 ** (log2_rels_hi + 30.4) + 2.0 ** (log2_rels_hi + 14.0) + (2.0 ** (log2_rels_hi + 28.0) if LLA_ON else 0.0) + 8.0 * n_sc_nodes * 50.0 + ln_ratio * inv_frac_reg * n_cells / 2046.0 * 28.0 + n_b_nodes * (257552.0 + 8192.0 * batch_g) + (1 << 50) * batch_f + n_list_shards * n_sc_nodes * 4130.0 + (ledger_tables.EMIT8_FIXED_IR if ledger_tables.EMIT8_ON else 0.0)) - log2_unit
	log2_fb_count = log2(1.25506 * 2.0 ** lmax / (lmax * ledger_tables.LN2))
	fb = log2_fb_count + 23.4 - log2_unit
	split_parts = ledger_tables.split_ntt3_parts(2.0 ** log2_rels_hi, lf, lg)
	split = log2(split_parts['total_ir']) - log2_unit + 1.0
	gtree_levels = ceil(lmax - 6.0 + 0.53)
	gtree_ir = sum((2.0 ** (lmax - 6.0 + 0.53 - x - 1) * (fft_F(2.0 ** (x + 1)) + 3.0 * 2.0 ** (x + 1)) for x in range(gtree_levels)))
	gtree = log2(2.0 * gtree_ir) - log2_unit
	rows = dict(collection=collection, chi_setup=65.712288, la=la_best['la'], gen=la_best['gen'], lists=lists, two_logs=desc['two_log'], canon=canon, sm=sm, misc=misc, fb=fb, split=split, gtree=gtree, cert=50.000001, verify=11.000001, wrapper=53.712288)
	if track == 'bn254-pairing-inversion':
		rows['output'] = log2(G2_OUTPUT_BOUND / ledger_tables.IR_PER_UNIT)
	log2_exp_run = log2(sum((2.0 ** x for x in rows.values())))
	Ns_cap = ceil(2.0 ** la_best['log2_Ns_cap'])
	run_meter = 2.0 ** log2_exp_run / 2.0 ** 112.0
	fail_terms = dict(main_matrix=4.0 * Ns_cap / 2.0 ** 64, filt_cap_h3_given_H3=FILT_CAP_H3_ABORT, split_abort=2.0 ** split / (2.0 ** SPLIT_T_BITS - 2.0 ** SPLIT_T0_BITS / ledger_tables.IR_PER_UNIT), descent_wald_retry=0.0, descent_node_abort=0.0, descent_repeat_ideal=0.0, unified_run_meter=run_meter, storage_cap_abort=STORAGE_CAP_ABORT, miller_rabin_64r=2.0 ** 69 * 2.0 ** (-128.0), group_order_boot_and_sm=(8.0 + 2.0 * desc['e_trials_per_log']) / R_BN254, numerical_pure_int=0.0)
	succ_exact = 1.0 - sum(fail_terms.values())
	succ_decl = f'{min(floor(succ_exact * 1000000.0) / 1000000.0, 0.999998):.6f}'
	succ_frac = Fraction(succ_decl)
	K_gate = int(-(-(Fraction(39, 100) * 2 ** 64) // succ_frac))
	gate_passes = Fraction(K_gate, 2 ** 64) * succ_frac >= Fraction(39, 100)
	gate_prev_fails = Fraction(K_gate - 1, 2 ** 64) * succ_frac < Fraction(39, 100)
	exp_run_decl_f = ceil(log2_exp_run * 1000000000.0) / 1000000000.0
	claim_exact = log2(1.0 + float(Fraction(K_gate, 2 ** 64)) * 2.0 ** exp_run_decl_f)
	score_numerator = ceil(claim_exact * 1000000000.0)
	claim_decl = f'{score_numerator / 1000000000.0:.9f}'
	ladder_monotonic = all((filtsim_runs[y][x] > filtsim_runs[y + 1][x] for x in ('N_sw_U', 'N_l_U', 'k5_exp') for y in range(8)))
	runs_below_caps = fs28['N_sw_max'] < NU_SW_CAP * cap_scale and fs28['N_l_max'] < NU_L_CAP * cap_scale and (fs28['k5_exp_max'] < K5_CAP) and (fs28['k5_exp_max'] < k5_cap) and (max((x['tab_r_max'] for x in filtsim_runs)) < tab_r_cap)
	return dict(track=track, use_db=use_db, c_tail_z6=c_tail_z6, cap_scale=cap_scale, strict_per_owner=strict_per_owner, swar_probe=swar_probe, op=OP, pt=dict(on=PT_ON, emit8_on=ledger_tables.EMIT8_ON, emit8_leaf_saving=ledger_tables.EMIT8_LEAF_SAVING if ledger_tables.EMIT8_ON else 0.0, pt_fb_exc=PT_FB_EXC if PT_ON else 0.0, pt_global_ir=PT_GLOBAL_IR if PT_ON else 0.0, c_lat_use=c_lat_use, c_lat_emit=C_LAT_EMIT if PT_ON else C_LAT_EMIT_V43B, c_lat_apply=C_LAT_APPLY, c_lat_leaf=C_LAT_LEAF if PT_ON else C_LAT_EMIT_V43B + C_LAT_APPLY, cert_ir=PT_CERT_IR if PT_ON else 0.0, build_ir=PT_BUILD_IR if PT_ON else 0.0, build_ir_log2=log2(PT_BUILD_IR), n_orb_lat=n_orb_lat, lat_lll_c_per_orbit=C_LAT_LLL + C_LAT_EXC + (PT_CERT_IR + PT_BUILD_IR if PT_ON else 0.0)), pool=dict(n_total=pool['n_total'], n_in=n_in, n_prim_in=pool['n_prim_in'], frac_reg=frac_reg, frac_reg_analytic=sb_info['frac_reg_analytic']), geometry=dict(log2_U=log2_U, log2_V=log2_V, se_bits=se_bits, log2_Vb=log2_Vb, log2_Na=log2_Na, log2_Na_shell=log2(Na_ball / n_shells), log2_N5=log2(N5), L_b_avg=L_b_avg, L_max=L_max, Ra=round(Ra, 2), Rb_GA=round(Rb_GA, 2), sb_row=sb_info['sb_row'], max_sb=sb_info['max_sb'], cr2_tight=cr2_tight, p_occ_b2=p_occ_sum / max(p_total_b2, 1.0), p_ent_b2=p_ent_sum / max(p_total_b2, 1.0), nf_rel=nf_rel, ng_rel=ng_rel, r_g=r_g, sf=sf, s0=s0, score_arena_log2=score_arena_log2, vb_score_log2=vb_score_log2, b0_blocks=n_shells, n_sc_nodes_exp=47, sc_block_exp=38, sc_w_subband=64, sc_guard_delta=SC_GUARD_DELTA, stor_bound=stor_bound, live_score_total_log2=round(log2(score_rows_total), 4), cs_blocks_max=cs_blocks_max, lat_8b_direct_ptr=True, delta5_blichfeldt=round(delta5, 6), n5_disc_ub_log2=round(log2(n5_disc_ub), 4), list_1node_ram_log2=list_1node_ram_log2, b1_lists_log2=round(log2((b1_bytes_ab + b1_bytes_c) / n_list_shards), 4), lists_8x_log2=round(log2((b1_bytes_ab * 8 / B1_LIST_WHEEL_X + b1_bytes_c + b2_list_bytes) / n_list_shards), 4), lists_node_max_log2=round(log2((b1_bytes_ab * 8 / B1_LIST_WHEEL_X + b1_bytes_c + b2_list_bytes + p64_bytes) / n_list_shards + lists_node_extra), 4), b1_band_shards_total=b1_band_shards, b1_build_scratch_log2=round(log2(b1_scratch), 4), emit_1own_ram_log2=emitter_log2, score_1node_ram_log2=score_node_log2, det_max_pf_lat=det_max_pf_lat, b2_1p_ram_log2=b2_1p_ram_log2, b2_build_1p_ram_log2=b2_build_1p_ram_log2, avg_b2_list_ir=round(avg_b2_list_ir, 3), ram_log2=ram_log2, peak_global_ram_cap_log2=peak_global_ram_log2, sup_nf_bits=round(sup_nf_bits, 2), sup_ng_bits=round(sup_ng_bits, 2)), per_cell=dict(total=total_cell, rep_b0=rep_b0, rep_lo=rep_lo, probe=probe, occ_sb=occ_sb, hi_ap=hi_ap, lat_b2=lat_b2, lat_lll=lat_lll, scan_zero=scan_zero, cof=cof, cof_nonprim=round(cof_np, 6), n_prim_exact=n_prim_seen, n_nonprim_exact=n_nonprim_seen, nonprim_bins_n=len(nonprim_bins)), la=dict(bw=[la_best['m'], la_best['n']], log2_N_cap=la_best['log2_N_cap'], log2_Ns_cap=la_best['log2_Ns_cap'], W_row=W_ROW, nu_sw_cap=nu_sw_cap, nu_l_cap=nu_l_cap, k5_base_cap=K5_CAP, k5_cap=k5_cap, tab_r_cap=tab_r_cap, pf_rl_cap=pf_rl_cap, c_prod=c_prod, c_prod_rec=c_prod_rec, c_tail_rec=C_TAIL_REC, spmv_mem_log2=round(la_best['spmv_mem_log2'], 4), pm_basis_mem_log2=round(la_best['pm_basis_mem_log2'], 4), mem_1own_log2=la_best['mem_1own'], fits_1own=la_best['mem_1own'] < 64.0, h3_mode='fixed_instance_deterministic_4cap', ladder_all4_monotonic=ladder_monotonic, all_runs_28_below_4caps=runs_below_caps, filtsim_cur20=fs20, filtsim_cur21=fs21, filtsim_cur22=fs22, filtsim_cur23=fs23, filtsim_cur24=fs24, filtsim_cur25=fs25, filtsim_cur26=ret2d_then_fs26, filtsim_cur27=fs27, filtsim_cur28=fs28, peel=peel), descent=desc, rows=rows, trim_ir_log2=log2_rels_hi + 28.0, exp_run=log2_exp_run, exp_run_decl=f'{exp_run_decl_f:.9f}', fail_terms=fail_terms, succ_exact=succ_exact, succ_decl=succ_decl, K_gate=K_gate, gate_passes=gate_passes, gate_prev_fails=gate_prev_fails, claim_exact=claim_exact, claim_decl=claim_decl, score_numerator=str(score_numerator))

def det6_bareiss(mat_in):
	"""Exact integer determinant of a 6x6 matrix by fraction-free Bareiss elimination (row swaps tracked in the sign)."""
	mat = [row[:] for row in mat_in]
	prev_piv = 1
	sign = 1
	for k in range(6):
		if mat[k][k] == 0:
			for r in range(k + 1, 6):
				if mat[r][k]:
					mat[k], mat[r] = (mat[r], mat[k])
					sign = -sign
					break
			else:
				return 0
		pivot = mat[k][k]
		prow = mat[k]
		for i in range(k + 1, 6):
			row = mat[i]
			lead = row[k]
			for j in range(k + 1, 6):
				row[j] = (row[j] * pivot - lead * prow[j]) // prev_piv
		prev_piv = pivot
	return sign * mat[5][5]
data_member = ledger_tables.data_member
