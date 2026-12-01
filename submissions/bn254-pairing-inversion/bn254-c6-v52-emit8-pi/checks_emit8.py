"""checks_emit8.py -- evidence for EMIT8-SWEEP (LEVERS.md, Lemmas E1..E5), stdlib only: kernel counts, register scan
and executed sweeps of kernels_levers.s; the integer HB_theta upper bound; the row map (E2a); the
pooled price of the 16 x 256 ht_pool orbits (emit8_pool.b85) against the charged saving; capacity, dummy cursor, band
schedule (P8) and the metered per-orbit work; a live replay of orbits from their seeds."""
import json, lzma, base64, math, random
from fractions import Fraction
from math import isqrt, log2, sqrt
from operator import add
import ledger, ledger_tables
import checks_algebra, checks_lattice, checks_pt, checks_pt_aux

# kernel counts that price the emitter (kernels_levers.s); the two-part handoff of a page is charged, not counted
SEGMENTS = {'emit8_step': 6, 'emit8_last': 4, 'dummy_reset_m1': 4, 'dummy_reset_m0': 4, 'dummy_close': 2, 'sweep8_tier': 3, 'sweep8_entry': 1, 'sweep8_iter32': 42, 'sweep8_exit': 2,
			'sweep8_group': 35, 'sweep8_flush': 8, 'handoff32k': 33, 'sweepff_entry': 5, 'sweepff_row': 4, 'sweepff_call': 1, 'sweepff_next': 3, 'sweepff_exit': 2}
HANDOFF_32K_IR = 33 + 2 * 20.0  # counted handoff32k split + 2 x the parent's 20 Ir 16 KiB page send (Lemma E5)
RECV_PARTIAL_PAGE_IR = 50.0  # receiver cost of one partial page: the parent's end-of-band flush price (8 N_sc 50 in misc)
SLOW_STUB_IR = 4.0
ORBIT_SINK_IR = 2 * 4  # e8_entry_m1/m0 dummy-cursor resets (each <= once per orbit)  # .Lsw_slowK stub (add, bl, sub, b)
HB_IR_PER_ORBIT = 2.0 ** 28  # per-orbit HB work, charged on every phase-1 orbit; a bound by construction:
K_OVH = 4  # unmetered instructions per metered operation (loop control, addressing, moves, the budget check)
HB_FIXED_IR = 2 ** 18  # kernel mod p, Lam_a basis, rank-3 test, tier lookups, W2, S
METER_BUDGET = (HB_IR_PER_ORBIT - HB_FIXED_IR) / (1 + K_OVH)  # live meter cap: work <= (1 + K_OVH) metered + fixed
SETUP_IR = ledger.C_LAT_LLL  # a deferred orbit repeats its 12-D reduction (worst case univ_lat_b2_p61 <= C_LAT_LLL); its PT build runs once
CANON_PAIRS = 3  # raw a of one canonical row: <= 6 = 3 +-pairs (Lemma E2a)
HBT_NT, HBT_NG = 32, 2048  # HB_theta: theta intervals, radius grid (Lemma E2c)
N_TIERS = 16  # row tiers by q_a = 1764 F(a_c) / c, tier j = [u_j, u_{j+1}), u_j = QA_MAX j / 16
QA_MAX = (ledger_tables.QA_MAX_STOR + ledger_tables.DELTA) * (ledger_tables.R_A_MAX / Fraction(56883, 100)) ** 2  # C47 row domain 1764 F(a) <= 0.855 T12_MAX, in units of c
U_FF = Fraction(11, 100)  # tiers with u_{j+1} <= U_FF are full-flush tiers (the hottest ~0.2 % of rows)
BUDGET_B14 = 2046  # bit-14 tier: rows hold <= 2044 after a sweep, <= 2044 + 2046 = 4090 before the next
BUDGET_FF = 4090  # full-flush tier: rows hold 0 after a sweep, <= 4090 before the next
ROW_SLOTS_MAX = 4090  # record cap: the E5 split moves 2 records to indices n, n + 1 <= 4091 (index 4091 ends at 0x18 + 8 * 4092 = 0x7ff8 < 0x8000)
ROW_AFTER_SWEEP = 2044  # bit 14 of the cursor (slot + 0x18 + 8 n) is set iff n >= 2045
TAU_MAX = 0.6  # per-leaf overhead cap S(o) <= 0.6 Ir
N_ROWS = ledger_tables.N_SC - 1  # score rows in the tiers (the dummy cursor ptrs[0] is in no tier)
D_RUNS = 16 * 8  # draws per stratum (16 runs x 8 orbits), as in the ht_pool estimator
BD8F = 0.03  # emit8 per-leaf flush allowance inside x8_base (replaced by the counted slow path below)


def count_segments(path):
	counts, cur = {}, None
	for line in open(path, encoding='ascii'):
		s = line.strip()
		if s.startswith('//@seg'):
			cur = s.split()[1]; counts[cur] = 0; continue
		if s.startswith('//@end'):
			cur = None; continue
		body = line.split('//', 1)[0].strip()
		while body and (body.split()[0].endswith(':')):
			body = body.split(None, 1)[1] if len(body.split(None, 1)) > 1 else ''
		if cur is None or not body or body.startswith('.'):
			continue
		counts[cur] += 1
	return counts


# ---- tiers and sweep prices (Lemma E3') ----
def tiers():
	"""[(j, u_j, mode, w_j)]: tier lower edge, full-flush or bit-14, row share ((j+1)^3 - j^3)/16^3 (EXTRAP)."""
	out = []
	for j in range(N_TIERS):
		u_hi = QA_MAX * (j + 1) / N_TIERS
		out.append((j, QA_MAX * j / N_TIERS, 'ff' if u_hi <= U_FF else 'b14', Fraction((j + 1) ** 3 - j ** 3, N_TIERS ** 3)))
	return out


def row_ir(mode):
	"""Ir per row of one tier sweep: bit-14 42/32; full flush as if every row flushed: test/loop 7 + bl 1 + flush 8
	+ handoff (33 counted + 2 sends x 20) + receiver part 50."""
	if mode == 'b14':
		return SEGMENTS['sweep8_iter32'] / 32.0
	return (SEGMENTS['sweepff_row'] + SEGMENTS['sweepff_next'] + SEGMENTS['sweepff_call'] + SEGMENTS['sweep8_flush'] + HANDOFF_32K_IR + RECV_PARTIAL_PAGE_IR)


def sweep_fixed_ir(mode):
	"""Ir per sweep outside the row loop (entry, exit, <= 31 padding cursors of the 32-row alignment)."""
	if mode == 'b14':
		return SEGMENTS['sweep8_tier'] + SEGMENTS['sweep8_entry'] + SEGMENTS['sweep8_exit'] + 31 * row_ir('b14')
	return SEGMENTS['sweepff_entry'] + SEGMENTS['sweepff_exit'] + 31 * (SEGMENTS['sweepff_row'] + SEGMENTS['sweepff_next'])


def tier_sweep_ir(w, mode, rows_scale=1.0):
	return float(w) * N_ROWS * rows_scale * row_ir(mode) + sweep_fixed_ir(mode)


def full_sweep_ir_per_row():
	"""The band-closing sweep, per row: a full flush of every tier (every row charged as flushed)."""
	return sum(tier_sweep_ir(w, 'ff') for j, u, mode, w in tiers()) / N_ROWS


def flush_ir_per_leaf():
	"""bit-14 flush per leaf (>= 2045 records/page): group + stub + flush + handoff + receiver tail part (Lemma E5)."""
	return (SEGMENTS['sweep8_group'] + SLOW_STUB_IR + SEGMENTS['sweep8_flush'] + HANDOFF_32K_IR + RECV_PARTIAL_PAGE_IR) / 2045.0


# ---- Lemma E2c: worst-centre UPPER BOUND on lattice points (integer arithmetic on exact rationals) ----
HB_PHRASE = 'worst-centre upper bound HB_theta (integer arithmetic on exact rationals)'
def hb_theta_table(d, C, M, NT=HBT_NT, NG=HBT_NG):
	"""Lemma E2c: T[g] >= max over centres of the lattice points within radius^2 g C / NG; GS norms r_k = d[k+1]/d[k]
	(Bareiss integers, level 0 first). Level 0: floor(2 sqrt(rem/r_0)) + 1; level k: max over NT theta-intervals of the
	sum over sorted integer distances (>= m/(2 NT)) of level k-1 at the remaining radius, rounded up to the grid.
	Integer arithmetic; every operation is charged to the meter M (5 Ir per element of a shifted add, 3 per max)."""
	C = Fraction(C); cn, cd = C.numerator, C.denominator
	num, den = M.mul(4 * cn, d[0]), M.mul(NG * cd, d[1])
	tab = []
	for g in range(NG + 1):
		M.charge(64)  # isqrt of <= 2 words + 1
		tab.append(isqrt(M.div(M.mul(g, num), den)) + 1)
	for k in range(1, len(d) - 1):
		sn, sd = M.mul(M.mul(d[k + 1], NG), cd), M.mul(M.mul(d[k], 4 * NT * NT), cn)
		new = [0] * (NG + 1)
		for i in range(NT):
			offs = []
			j = 0
			while True:
				ma, mb = 2 * NT * j + i, 2 * NT * (j + 1) - i - 1
				ea, eb = M.div(M.mul(sn, ma * ma), sd), M.div(M.mul(sn, mb * mb), sd)
				if M.cmp(ea, NG) > 0 and M.cmp(eb, NG) > 0:
					break
				offs += [e for e in (ea, eb) if e <= NG]
				j += 1
			s_ = [0] * (NG + 1)
			for e in offs:
				M.charge(5 * (NG + 1 - e))
				s_[e:] = map(add, s_[e:], tab[:NG + 1 - e])
			M.charge(3 * (NG + 1))
			new = list(map(max, new, s_))
		tab = new
	return tab


def hb_at(tab, Cx, C):
	"""Bound at radius^2 Cx <= C from the table (Cx rounded up to the grid; the table is non-decreasing)."""
	if Cx < 0:
		return 0
	q = Fraction(Cx) * HBT_NG / Fraction(C)
	return tab[min(-((-q.numerator) // q.denominator), HBT_NG)]


def row_bounds(tab, cp, c, rk3):
	"""M_j(o) = 3 HB_theta(o, cp - u_j c) + 3 per tier (6 HB_theta if rank < 3; not selected)."""
	out = []
	for j, u, mode, w in tiers():
		hb = hb_at(tab, Fraction(cp) - u * c, cp)
		out.append(CANON_PAIRS * hb + CANON_PAIRS if rk3 == 3 else 2 * CANON_PAIRS * hb)
	return out


def sweep_charge(M, rows_scale=1.0):
	"""Sweep Ir of one orbit: next-fit per tier, #sweeps_j <= 2 sum M_j / budget_j + 1 (the +1 is the closing sweep, misc)."""
	tot = 0.0
	for (j, u, mode, w), m in zip(tiers(), M):
		bud = BUDGET_FF if mode == 'ff' else BUDGET_B14
		tot += tier_sweep_ir(w, mode, rows_scale) * 2.0 * m / bud
	return tot


def selection(M):
	return all(m <= (BUDGET_FF if mode == 'ff' else BUDGET_B14) for (j, u, mode, w), m in zip(tiers(), M))


def leaves_per_orbit(ng_log2):
	"""N_G/2: Gaussian leaf count, one sign per +-pair (proof 8.1)."""
	return 2.0 ** (ng_log2 - 1.0)


def emit8_overhead(M, ng_log2, af2, rows_scale=1.0):
	"""S(o): per-leaf share of the tier sweeps, the per-orbit HB_theta work and the two dummy-cursor resets."""
	return (sweep_charge(M, rows_scale) + HB_IR_PER_ORBIT + ORBIT_SINK_IR) / leaves_per_orbit(ng_log2)


# ---- data ----
def load_table():
	return json.loads(lzma.decompress(base64.b85decode(ledger.data_member('emit8_pool.b85'))))


def pooled(strata):
	"""The parent's stratified ratio estimator (checks_pt_aux.verify_ht_pool): strata = [(L, N, [(p, w, x)])]."""
	f = s = 0.0
	ent = []
	for L, N, rows in strata:
		F = L * (D_RUNS - 1.0) / (N - 1.0)
		ent.append((F, rows))
		f += F * sum(w * x / p for p, w, x in rows) / D_RUNS
		s += F * sum(w / p for p, w, x in rows) / D_RUNS
	R = f / s
	g = 0.0
	for F, rows in ent:
		h = [w / p * (x - R) for p, w, x in rows]
		U = sum(h) / D_RUNS
		var = sum((a - U) ** 2 for a in h) / (D_RUNS - 1)
		i = F * F / (D_RUNS - 2.0)
		g += (F * F + i) * (var / D_RUNS) + i * U * U
	return R, sqrt(g) / s


def pool_rows(tab):
	"""Per stratum: (L, N, rows), row = dict(p, w, x9, x8, j) over the 16 runs (j = run-major index into the table)."""
	ht = checks_pt_aux._ht_load(ledger.data_member('ht_pool.b85'))
	runs, kd = ht['runs'], ht['L']
	out = []
	for s_i in range(len(kd)):
		L = runs[0][s_i][0]
		N = sum(run[s_i][1] for run in runs)
		rows = []
		for r_i, run in enumerate(runs):
			for o_i, (af, ag, ah) in enumerate(run[s_i][2]):
				j = (r_i * len(kd) + s_i) * 8 + o_i
				x9 = ah / 1e6
				rows.append(dict(p=kd[s_i] + 2 * af, w=ag, x9=x9, x8=x9 - tab['d_e4'][j] / 1e4, j=j))
		out.append((L, N, rows))
	return out


def pool_stats(strata):
	b = pooled([(L, N, [(o['p'], o['w'], o['x9']) for o in rows]) for L, N, rows in strata])
	r8 = pooled([(L, N, [(o['p'], o['w'], o['x8']) for o in rows]) for L, N, rows in strata])
	dl = pooled([(L, N, [(o['p'], o['w'], o['x9'] - o['x8']) for o in rows]) for L, N, rows in strata])
	return b, r8, dl


GAUSS_UB = 1.4742  # live Gaussian-heuristic upper bound of the emit9 HT pool (ht_pool check: live_gauss_ub)


def pooled_bound(r8):
	return r8[0] + 0.03 * GAUSS_UB + 1.03 * 3.0 * r8[1]


# ---- live replay of single ht_pool orbits (exact port of the production HT loop + the emit8 accounting) ----
def _kernel_modp(B, p):
	n = 12; A = [[x % p for x in row] for row in B]; piv = []; r = 0
	for col in range(n):
		k = next((i for i in range(r, n) if A[i][col]), None)
		if k is None:
			continue
		A[r], A[k] = A[k], A[r]; inv = pow(A[r][col], -1, p); A[r] = [x * inv % p for x in A[r]]
		for i in range(n):
			if i != r and A[i][col]:
				f = A[i][col]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
		piv.append(col); r += 1
	free = [j for j in range(n) if j not in piv]
	assert len(free) == 1
	u = [0] * n; u[free[0]] = 1
	for i, pc in enumerate(piv):
		u[pc] = (-A[i][free[0]]) % p
	return u


class _Budget(Exception):
	pass


def _w(a, b):
	return max(abs(a).bit_length(), abs(b).bit_length()) // 64 + 1


class _Meter:
	"""Live meter of the per-orbit HB work: every integer operation is charged as executed (schoolbook, actual word
	lengths); the budget check runs inside every charge; exhaustion raises _Budget (the orbit is deferred)."""
	def __init__(m, budget=float('inf')):
		m.ir = m.n = 0; m.budget = budget
	def charge(m, c):
		m.ir += c; m.n += 1
		if m.ir > m.budget:
			raise _Budget()
	def mul(m, a, b):
		m.charge(_mul(_w(a, b))); return a * b
	def div(m, a, b):  # exact or floor division
		m.charge(_div(_w(a, b))); return a // b
	def add(m, a, b):
		m.charge(_w(a, b) + 1); return a + b
	def cmp(m, a, b):
		m.charge(_w(a, b) + 1); return (a > b) - (a < b)


def _lll_gram(Bs, G, M, dn=99, dd=100):
	"""Integral LLL (Cohen 2.6.7), delta = dn/dd; every integer operation (products, sums, comparisons) goes through
	the meter M. Returns the reduced basis and the Bareiss integers d[0..n] (GS norms d[k+1]/d[k])."""
	n = len(Bs); Bs = [list(b) for b in Bs]
	def ip(x, y):
		acc = 0
		for i in range(n):
			for j in range(n):
				if x[i] and y[j]:
					acc = M.add(acc, M.mul(M.mul(x[i], G[i][j]), y[j]))
		return acc
	d = [1] + [0] * n; lam = [[0] * n for _ in range(n)]
	d[1] = ip(Bs[0], Bs[0]); k, kmax = 1, 0
	def red(k, l):
		L2 = M.add(lam[k][l], lam[k][l])
		if M.cmp(abs(L2), d[l + 1]) > 0:
			q = M.div(M.add(L2, d[l + 1]), M.add(d[l + 1], d[l + 1]))
			Bs[k] = [M.add(a, -M.mul(q, b)) for a, b in zip(Bs[k], Bs[l])]
			lam[k][l] = M.add(lam[k][l], -M.mul(q, d[l + 1]))
			for i in range(l):
				lam[k][i] = M.add(lam[k][i], -M.mul(q, lam[l][i]))
	while k < n:
		if k > kmax:
			kmax = k
			for j in range(k + 1):
				u = ip(Bs[k], Bs[j])
				for i in range(j):
					u = M.div(M.add(M.mul(d[i + 1], u), -M.mul(lam[k][i], lam[j][i])), d[i])
				if j < k:
					lam[k][j] = u
				else:
					d[k + 1] = u
		red(k, k - 1)
		if M.cmp(M.mul(dd, M.mul(d[k + 1], d[k - 1])), M.add(M.mul(dn, M.mul(d[k], d[k])), -M.mul(dd, M.mul(lam[k][k - 1], lam[k][k - 1])))) < 0:
			Bs[k], Bs[k - 1] = Bs[k - 1], Bs[k]
			for j in range(k - 1):
				lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
			L = lam[k][k - 1]
			B = M.div(M.add(M.mul(d[k - 1], d[k + 1]), M.mul(L, L)), d[k])
			for i in range(k + 1, kmax + 1):
				t = lam[i][k]
				lam[i][k] = M.div(M.add(M.mul(d[k + 1], lam[i][k - 1]), -M.mul(L, t)), d[k])
				lam[i][k - 1] = M.div(M.add(M.mul(B, t), M.mul(L, lam[i][k])), d[k + 1])
			d[k] = B
			k = max(1, k - 1)
		else:
			for l in range(k - 2, -1, -1):
				red(k, l)
			k += 1
	return Bs, d


def _fp_bound(r, cc):
	"""Fincke-Pohst level product bound on the points with Q <= cc (EXACT, any centre)."""
	out = 1
	for ri in r:
		out *= isqrt((4 * cc / ri).__floor__()) + 1
	return out


def lam_a(u6, p, q):
	"""Initial basis (rows) of Lam_a = {b : (0, b) in L_o} = {b : u_b . b = 0 mod p} under 1000 F."""
	G = [[1000 * q[i][j] for j in range(6)] for i in range(6)]
	j0 = next(j for j in range(6) if u6[j] % p)
	inv = pow(u6[j0], -1, p)
	Bs = []
	for j in range(6):
		v = [0] * 6
		if j == j0:
			v[j0] = p
		else:
			v[j] = 1; v[j0] = (-u6[j] * inv) % p
		Bs.append(v)
	return Bs, G, j0, inv


# ---- derived price of the per-orbit EMIT8 work (charged HB_IR_PER_ORBIT must be >= its maximum over the pool) ----
def _mul(w):
	return 4 * w * w + 4  # schoolbook w x w words: mul + umulh + 2 adds per word pair


def _div(w):
	return 12 * w * w + 20  # exact / floor division of <= 2w words by w words (schoolbook)



def rank_q(M):
	A = [[Fraction(x) for x in row] for row in M]; rk = 0
	for col in range(len(A[0])):
		piv = next((i for i in range(rk, len(A)) if A[i][col] != 0), None)
		if piv is None:
			continue
		A[rk], A[piv] = A[piv], A[rk]
		for i in range(len(A)):
			if i != rk and A[i][col] != 0:
				f = A[i][col] / A[rk][col]; A[i] = [x - f * y for x, y in zip(A[i], A[rk])]
		rk += 1
	return rk


def geometry():
	g = checks_algebra.build_exact_int_geom(ledger.load_data()['t4_geom'])
	q, Rm, Im, AX = g[0], g[3], g[4], g[5]
	c = int(round(1764 * 568.83 ** 2 * AX))
	return q, c, Fraction(c) * Fraction(201, 200), Rm, Im


def price_orbit(o, p8_log2=None, rows_scale=1.0, ng_shift=0.0, sel=None):
	"""EMIT8 price of one orbit (LEVERS.md band schedule): (x8, selected, S). p > 2^P8: x9; selected: emit8 price;
	rejected (or HB budget exhausted): deferred, reduction repeated, x9 + (HB_IR + C_LAT_LLL)/(N_G/2)."""
	p8 = ledger_tables.EMIT8_P8_LOG2 if p8_log2 is None else p8_log2
	if log2(o['p']) > p8:
		return o['x9'], False, 0.0
	if o['hb_ir'] >= METER_BUDGET:  # meter exhausted: deferred, the HB work stopped at the cap
		return o['x9'] + (HB_IR_PER_ORBIT + SETUP_IR) / leaves_per_orbit(o['ng'] + ng_shift), False, 0.0
	ng = o['ng'] + ng_shift
	S = emit8_overhead(o['M'], ng, o['af2'], rows_scale)
	x8 = o['x8_base'] + (flush_ir_per_leaf() - BD8F) * (o['sv'] + (0.006 if o['ptok'] else 0.0)) + S
	use8 = o['ptok'] and o['rk3'] == 3 and selection(o['M']) and o['w2'] <= ROW_SLOTS_MAX and S <= TAU_MAX
	if sel is not None:  # stresses: the nominal selection is kept, only the amortisation changes
		use8 = sel
	if use8:
		return x8, True, S
	return o['x9'] + (HB_IR_PER_ORBIT + SETUP_IR) / leaves_per_orbit(ng), False, S


def replay_orbit(run, s_idx, k_idx, geom, keep=False):
	"""Regenerate orbit (run, stratum, k) of ht_pool and price it with emit9 (x9) and EMIT8-SWEEP (x8)."""
	W = checks_lattice
	q, c, cp = geom[:3]
	Hl, AO = W.ht_stratum(s_idx)
	FN, p, w, DI, V, DJ, FP = W.ht_orbit(run, s_idx, k_idx, Hl, AO, q)
	u = _kernel_modp(DI, p)
	Bs, G6, j0, inv = lam_a(u[6:], p, q)
	rk3 = rank_q([row[:6] for row in DI[:3]])
	met = _Meter(METER_BUDGET)
	try:  # the live, metered HB work; exhaustion defers the orbit
		Bs, dB = _lll_gram(Bs, G6, met)
		tab = hb_theta_table(dB, cp, met)
		M = row_bounds(tab, cp, c, rk3)
	except _Budget:
		tab, M = None, [1 << 30] * N_TIERS
	hb_ir = met.ir
	r12 = [Fraction(V[i + 1], V[i]) for i in range(12)]
	w2 = _fp_bound(r12[:2], cp)  # leaves of one L2 candidate (levels 1, 0; any centre)
	AM = [math.pi ** (a / 2.0) / math.gamma(a / 2.0 + 1.0) for a in range(13)]
	ng = math.pi ** 6 / math.gamma(7.0) * float(c) ** 6 / math.sqrt(float(V[12]) / float(V[0]))
	Af = [2.0 ** (log2(AM[12 - bw] / AM[12]) + 0.5 * (log2(V[bw]) - bw * log2(c))) for bw in range(1, 12)]
	Q32, Q38, K64 = W.Q32, W.Q38, (1 << 64) - 1
	C0 = math.sumprod
	Ho = [[(DJ[bx][bL] << 32) // V[bL + 1] if bx > bL else 0 for bL in range(12)] for bx in range(12)]
	Hp = [min(K64, (V[by + 1] << 64) // (V[by] * c)) for by in range(12)]
	Hq = [((V[bz] * c << 38) + V[bz + 1] - 1) // V[bz + 1] for bz in range(12)]
	DK = [0] * 12
	for B in range(11, -1, -1):
		Hr = isqrt((V[B] * c + V[B + 1] - 1) // V[B + 1]) + 1
		DK[B] = Hr + sum((DK[a] + 1) // 2 for a in range(B + 1, 12))
	FQ = [sum(DK[a] for a in range(bA + 1, 12)) + 1 for bA in range(12)]
	Hs = [V[b + 1] / V[b] for b in range(12)]
	Ht = sqrt(float(c)); Hu = [1.0 / sqrt(Hs[b]) for b in range(12)]
	FR = [[Ho[bM][bD] for bM in range(bD + 1, 12)] for bD in range(12)]
	f3v = [((v[0] + 2 * v[2] + 2 * v[3] + v[5]) % 3, (v[0] + 2 * v[1] + 2 * v[3] + v[4] + 2 * v[5]) % 3,
			(v[0] + 2 * v[1] + 2 * v[2] + v[3] + 2 * v[4] + 2 * v[5]) % 3, (v[6] + 2 * v[8] + 2 * v[9] + v[11]) % 3,
			(v[6] + 2 * v[7] + 2 * v[9] + v[10] + 2 * v[11]) % 3, (v[6] + 2 * v[7] + 2 * v[8] + v[9] + 2 * v[10] + 2 * v[11]) % 3) for v in DI]
	d = f3v[0]; f = tuple(tuple(f3v[j][i] for j in range(1, 12)) for i in range(6))
	Hz = Hq[0]; FT = FQ[0]; H_ = FR[0]
	Ag = W.WHEEL_OPS
	BD = 0.015; DN = float(Ag['chord_enter']); DO = float(Ag['emit9_step1']); FU = float(Ag['emit9_last'])
	BE = float(Ag['wheel_disp4']); I0 = float(Ag['wheel_skip1_stub']); I1 = float(Ag['wheel_skip2_stub'])
	I2 = isqrt((V[0] * c + V[1] - 1) // V[1]) + 1; BF = 0.0 if 2 * I2 + 3 <= 128 else 2.0
	E8S, E8L = float(SEGMENTS['emit8_step']), float(SEGMENTS['emit8_last'])
	C_APPLY = ledger.C_LAT_APPLY
	Hw, Hx, Hy = FP.gauss, FP.random, 1.0 / float(Q32)
	DL = BA = 0; BB = BC = BC8 = C2 = 0.0; SV = 0
	while BA < 160:
		DP = [Hw(0.0, 1.0) for _ in range(11)]
		I3 = Ht * Hx() ** (1.0 / 11.0) / sqrt(C0(DP, DP)); C3 = [0] * 12; DQ = Q38; ok = True
		for B in range(11, 0, -1):
			AF = -C0(FR[B], C3[B + 1:]) if B < 11 else 0
			FW = int(round(AF * Hy + DP[B - 1] * I3 * Hu[B])); C3[B] = FW
			B5 = abs((FW << 32) - AF); FX = FQ[B]
			if B5 > FX:
				B6 = B5 - FX >> 13; B7 = B6 * B6 * Hp[B] >> 64
				if B7 > DQ:
					ok = False; break
				DQ -= B7
		if not ok:
			continue
		AN = -C0(H_, C3[1:]); Bz = (DQ * Hz >> 64) + 1; B8 = isqrt(Bz << 52) + 1
		Ae = AN - FT - B8 + Q32 - 1 >> 32; B9 = AN + FT + B8 >> 32
		if Ae > B9:
			continue
		I4 = C3[1:]; rr = [C0(I4, f[k]) % 3 for k in range(6)]
		C4 = ((rr[0] == 0 and rr[3] == 0) or (rr[1] == 0 and rr[4] == 0) or (rr[2] == 0 and rr[5] == 0)) | \
			((((rr[0] + d[0]) % 3 == 0 and (rr[3] + d[3]) % 3 == 0) or ((rr[1] + d[1]) % 3 == 0 and (rr[4] + d[4]) % 3 == 0) or ((rr[2] + d[2]) % 3 == 0 and (rr[5] + d[5]) % 3 == 0)) << 1) | \
			((((rr[0] + 2 * d[0]) % 3 == 0 and (rr[3] + 2 * d[3]) % 3 == 0) or ((rr[1] + 2 * d[1]) % 3 == 0 and (rr[4] + 2 * d[4]) % 3 == 0) or ((rr[2] + 2 * d[2]) % 3 == 0 and (rr[5] + 2 * d[5]) % 3 == 0)) << 2)
		Ah = B9 - Ae + 1; DL += 1; BA += Ah
		if C4 == 7:
			BB += DN + BE + BF
		elif C4 == 0:
			DS = (Ah + 127) // 128; BB += DN + BE + BF + (DS - 1) * (BE + BF + 20.0)
			BC += (Ah - 1) * (DO + BD) + (FU + BD); C2 += Ah * C_APPLY
			BC8 += (Ah - 1) * (E8S + BD8F) + (E8L + BD8F); SV += Ah
		else:
			BB += DN + BE + BF; C5 = (C4 | C4 << 3) >> Ae % 3 & 7; I5 = C5 in (3, 5, 6); I6, I7 = divmod(Ah, 3)
			C6 = I6 * (1 if I5 else 2) + sum(1 for a in range(I7) if not C5 >> a & 1); DS = (Ah + 127) // 128; BG = 0.0
			if C6 >= 1:
				BG = 0.0 if C5 & 1 == 0 else I0 if C5 & 2 == 0 else I1
			BC += BG + (DS - 1) * (BE + BF + BG + 20.0)
			BC8 += BG + (DS - 1) * (BE + BF + BG + 20.0)
			if C6 >= 1:
				BC += (C6 - 1) * (DO + BD) + (FU + BD); C2 += C6 * C_APPLY
				BC8 += (C6 - 1) * (E8S + BD8F) + (E8L + BD8F); SV += C6
	BV = sum(W.FP_CL[a] * b for a, b in enumerate(Af))
	C7 = BV + Af[0] * (BB / DL)
	ptok = checks_pt.pt_cert(V, DJ, c)[0]
	pt_full = bool(ptok) and checks_pt_aux.Ap((p, DI, V, DJ, c), 3972)  # proof.md 8.3: pt_cert AND orbit_check
	if ptok:
		FY = [Af[0] * W.HT_NEW['PT_ROWS'], Af[1] * W.HT_NEW['PT_CANDS']] + Af[2:]
		C7 = W.Gd(FY) + FY[0] * (BB / DL) + W.HT_NEW['PT_EXTRA'] * (DO + BD + C_APPLY)
	x9 = C7 + (BC + C2) / BA
	C7e8 = C7 + (W.HT_NEW['PT_EXTRA'] * (E8S + BD8F - DO - BD) if ptok else 0.0)
	x8_base = C7e8 + (BC8 + C2) / BA
	parts = dict(hb_ir=hb_ir, p=p, x9=x9, x8_base=x8_base, sv=SV / BA, ptok=pt_full, M=M, ng=log2(ng), af2=Af[2], w2=w2, rk3=rk3)
	x8, use8, S = price_orbit(parts)
	out = dict(p=p, w=w, x9=x9, x8=x8, use_emit8=use8, hbt0=hb_at(tab, cp, cp) if tab else -1, hbt2=hb_at(tab, Fraction(cp) - tiers()[2][1] * c, cp) if tab else -1,
			   rk3=rk3, M=M, w2=w2, S=S, hb_ir=hb_ir, parts=parts)
	if keep:
		out.update(DI=DI, u=u, Bs=Bs, G6=G6, j0=j0, inv=inv)
	return out


# ---- Lemma E2a / E2b falsifiers: the row map and exact canonical-row multiplicities ----
def canon_structure(geom, n=300, seed=1):
	"""Lemma E2a on random (a, b): the row is independent of b, lies in {+-S^k a} and is constant on it."""
	q, c, cp, Rm, Im = geom
	mv = checks_lattice._mv6
	row = lambda a, b: checks_lattice._canon_cone_ref(tuple(a), tuple(b), Rm, Im)[0]
	rng = random.Random(seed)
	bad = dict(tested=0, b_dependent=0, outside_orbit=0, not_class_function=0)
	for _ in range(n):
		a = tuple(rng.randint(-40, 40) for _ in range(6))
		if not any(a):
			continue
		b, b2 = tuple(rng.randint(-40, 40) for _ in range(6)), tuple(rng.randint(-40, 40) for _ in range(6))
		bad['tested'] += 1
		rw = row(a, b)
		if row(a, b2) != rw or row(a, tuple(-x for x in b)) != rw:
			bad['b_dependent'] += 1
		orb = set()
		for s in (1, -1):
			x = tuple(s * t for t in a)
			for _k in range(3):
				orb.add(x); x = tuple(mv(Rm, x))
		if tuple(rw) not in orb:
			bad['outside_orbit'] += 1
		if any(row(x, b) != rw for x in orb):
			bad['not_class_function'] += 1
	bad['ok'] = bad['tested'] > 0 and bad['b_dependent'] == bad['outside_orbit'] == bad['not_class_function'] == 0
	return bad


def replay(run, picks, tab, strata, geom):
	errs, out = [], []
	for s_i, k in picks:
		o = replay_orbit(run, s_i, k, geom)
		j = ((run - 1) * 32 + s_i) * 8 + k
		row = next(x for x in strata[s_i][2] if x['j'] == j)
		ok = (o['p'] == row['p'] and o['w'] == row['w'] and abs(o['x9'] - row['x9']) <= 1.0e-6 and -5.0e-5 <= row['x8'] - o['x8'] <= 1.5e-4
			  and o['hbt0'] == tab['hbt0'][j] and o['hbt2'] == tab['hbt2'][j] and o['rk3'] == tab['rk3'][j] and o['use_emit8'] == bool(tab['use'][j]) and math.ceil(log2(o['hb_ir']) * 10) == tab['hb_ir_e1'][j] and o['w2'] == tab['w2'][j])
		rec = dict(stratum=s_i, k=k, log2p=round(log2(o['p']), 2), x9=round(o['x9'], 6), x8=round(o['x8'], 6), hbt0=o['hbt0'], M=o['M'], rk3=o['rk3'],
				   w2=o['w2'], S=round(o['S'], 4), emit8=o['use_emit8'])
		if not ok:
			errs.append((s_i, k))
		out.append(rec)
	return dict(run=run, orbits=out, mismatches=errs, ok=not errs)


# ---- executed control flow of the sweeps (fast path, slow path, flush, handoff, return) and register scan ----
def _parse_function(path, start, end, text=None):
	"""Instructions from label start to label end; labels -> index; numeric local labels (1f / 1b)."""
	ins, labels, local = [], {}, []
	on = False
	for raw in (text.splitlines() if text is not None else open(path, encoding='ascii')):
		line = raw.split('//', 1)[0].strip()
		if not line or line.startswith('.global') or line.startswith('.arch') or line.startswith('.text'):
			continue
		while True:
			head, sep, rest = line.partition(':')
			if sep and ' ' not in head and '\t' not in head and '[' not in head and ',' not in head:
				if head == start:
					on = True
				if head == end and on:
					return ins, labels, local
				if on:
					if head.isdigit():
						local.append((head, len(ins)))
					else:
						labels[head] = len(ins)
				line = rest.strip()
				if not line:
					break
				continue
			break
		if on and line:
			ins.append(line.replace('\t', ' '))
	return ins, labels, local


def register_scan(path):
	"""No x18/w18; x30 written only by bl and the restores from x24/x22; x22/x24 written only by those saves."""
	import re
	ins, labels, local = _parse_function(path, 'e8_step_ref', 'end_of_emit8_kernels')
	uses18, bad30, bad_save = [], [], []
	written = set()
	for s in ins:
		op, _, args = s.partition(' ')
		regs = re.findall(r'\b([xw])(\d+)\b', args)
		if any(int(n) == 18 for _k, n in regs):
			uses18.append(s)
		a = [x.strip() for x in args.split(',')] if args else []
		dst = []
		if op in ('ldp', 'ld64b'):
			dst = [a[0], a[1]] if op == 'ldp' else ['x%d' % (int(a[0][1:]) + k) for k in range(8)]
		elif op in ('ldadd',):
			dst = [a[1]]
		elif op in ('mov', 'add', 'sub', 'and', 'orr', 'lsr', 'ldr'):
			dst = [a[0]]
		written.update(dst)
		if 'x30' in dst and s.replace(' ', '') not in ('movx30,x24', 'movx30,x22', 'movx30,x25'):
			bad30.append(s)
		if any(r in dst for r in ('x22', 'x24', 'x25')) and s.replace(' ', '') not in ('movx24,x30', 'movx22,x30', 'movx25,x30'):
			bad_save.append(s)
	return dict(ok=not uses18 and not bad30 and not bad_save, x18_uses=uses18, bad_x30_writes=bad30, bad_save_writes=bad_save,
				written=sorted(written, key=lambda t: int(t[1:])))


class _Exit(Exception):
	pass


def _run(path, entry, R0, mem, max_steps=400000, sends=None, text=None):
	ins, labels, local = _parse_function(path, 'e8_step_ref' if text is None else entry, 'end_of_emit8_kernels' if text is None else 'end_e9', text)
	M64 = (1 << 64) - 1
	R = list(R0)
	SP = 0x10000
	CALLER = 0xCA11E7
	R[30] = CALLER
	def reg(t):
		t = t.strip()
		return 0 if t == 'xzr' else (SP if t == 'sp' else R[int(t[1:])])
	def setr(t, v):
		R[int(t.strip()[1:])] = v & M64
	def imm(t):
		t = t.strip().lstrip('#')
		return int(t, 16) if t.lower().startswith('0x') else int(t)
	def target(t, pc):
		t = t.strip()
		if t[:-1].isdigit() and t[-1] in 'fb':
			cand = [i for nm, i in local if nm == t[:-1]]
			return min(i for i in cand if i > pc) if t[-1] == 'f' else max(i for i in cand if i <= pc)
		if t not in labels:
			raise _Exit(t)
		return labels[t]
	def addr(m):
		parts = [x.strip() for x in m.strip('[] ').split(',')]
		base = reg(parts[0])
		if len(parts) == 1:
			return base
		off = imm(parts[1]) if parts[1].startswith('#') else reg(parts[1])
		return base + (off << imm(parts[2].split()[1]) if len(parts) == 3 else off)
	def operand(a, i):
		v = imm(a[i]) if a[i].startswith('#') else reg(a[i])
		if len(a) > i + 1 and a[i + 1].startswith('lsl'):
			v <<= imm(a[i + 1].split()[1])
		return v
	pc, steps, flags, count, done = labels[entry], 0, None, {}, False
	sent, was = [], 0
	try:
		while steps < max_steps:
			steps += 1
			op, _, args = ins[pc].partition(' ')
			a = [x.strip() for x in args.split(',')] if args else []
			count[pc] = count.get(pc, 0) + 1
			nxt = pc + 1
			if op == 'ld64b':
				base = addr(args.split(',', 1)[1]); r0 = int(a[0][1:])
				for k in range(8): R[r0 + k] = mem.get(base + 8 * k, 0)
			elif op == 'orr': setr(a[0], reg(a[1]) | reg(a[2]))
			elif op == 'and': setr(a[0], reg(a[1]) & imm(a[2]))
			elif op == 'add': setr(a[0], reg(a[1]) + operand(a, 2))
			elif op == 'sub': setr(a[0], reg(a[1]) - operand(a, 2))
			elif op == 'lsr': setr(a[0], reg(a[1]) >> imm(a[2]))
			elif op == 'mov': setr(a[0], imm(a[1]) if a[1].startswith('#') else reg(a[1]))
			elif op == 'cmp': flags = (reg(a[0]), operand(a, 1))
			elif op == 'b.lo':
				if flags[0] < flags[1]: nxt = target(a[0], pc)
			elif op == 'b.hs':
				if flags[0] >= flags[1]: nxt = target(a[0], pc)
			elif op == 'b.hi':
				if flags[0] > flags[1]: nxt = target(a[0], pc)
			elif op == 'b.ls':
				if flags[0] <= flags[1]: nxt = target(a[0], pc)
			elif op == 'b.eq':
				if flags[0] == flags[1]: nxt = target(a[0], pc)
			elif op == 'tbnz':
				if reg(a[0]) >> imm(a[1]) & 1: nxt = target(a[2], pc)
			elif op == 'tbz':
				if not reg(a[0]) >> imm(a[1]) & 1: nxt = target(a[2], pc)
			elif op == 'b': nxt = target(a[0], pc)
			elif op == 'bl':
				R[30] = pc + 1; nxt = target(a[0], pc)
				if a[0] == '.Lsend16k' and sends is not None:  # part handed off: its bytes must not be written afterwards
					b0 = R[9]; sends.append((b0, mem.get(b0), mem.get(b0 + 8), [mem.get(b0 + 16 + 8 * k) for k in range(mem.get(b0, 0))]))
					sent.append((b0, b0 + 16 + 8 * mem.get(b0, 0)))
			elif op == 'ret':
				if R[30] == CALLER:
					done = True; break
				nxt = R[30]
			elif op == 'ldr': setr(a[0], mem.get(addr(args.split(',', 1)[1]), 0))
			elif op == 'str':
				w = addr(args.split(',', 1)[1]); mem[w] = reg(a[0]); was += any(lo <= w < hi for lo, hi in sent)
			elif op == 'ldadd':
				w = addr(args.split(',', 2)[2]); old = mem.get(w, 0); mem[w] = old + reg(a[0]); setr(a[1], old)
			elif op == 'ldp':
				base = addr(args.split(',', 2)[2]); setr(a[0], mem.get(base, 0)); setr(a[1], mem.get(base + 8, 0))
			elif op == 'stp':
				base = addr(args.split(',', 2)[2]); mem[base] = reg(a[0]); mem[base + 8] = reg(a[1]); was += any(lo <= base + 8 and base < hi for lo, hi in sent)
			else:
				raise ValueError(ins[pc])
			pc = nxt
	except _Exit as e:
		done = 'exit:' + e.args[0]
	if sends is not None:
		sends.append(('write_after_send', was))
	return done, count, labels, R


def dummy_entries(path, pt_path):
	"""Lemma E4 on the real dummy word ptrs[0] in the parent emulator: m1/m0 stubs reset it; node_L2 resets it per candidate."""
	P = checks_pt
	txt = open(path).read()
	stub = [l for l in txt[txt.index('e8_entry_m1:'):txt.index('end_of_dummy_stubs:')].splitlines(True) if not l.lstrip().startswith(('//', '.global'))]
	K = P.A4(checks_pt_aux.ko(pt_path).read() + '\n' + ''.join(stub), ext=('.Ltop_3', 'pt_l3_next'), sink=1)
	u = checks_lattice.PT_ORB[0] if checks_lattice.PT_ORB else P.pt_gen(54)
	O = P.pt_orb(u)
	S, out, rd, R = K.sym, {}, lambda a: P.MEM.rd(a, 8), P.R
	DIRTY = 0x7F00000000
	for m, skip in (('m1', '.Le1_skip'), ('m0', '.Le0_skip')):
		P.pt_bmem(O, K, 8)
		ptw, p0 = rd(P.ORBA + S['O_PTRS']), rd(P.ORBA + S['O_PTR0'])
		P.MEM.add(ptw, ptw + 4096)
		P.MEM.wr(ptw, 8, DIRTY)
		end = P.A9(K, 'e8_entry_' + m, x0=P.ORBA, stops=('pt_pair',))
		ok = end == 'pt_pair' and rd(ptw) == p0 and R[28] == P.ORBA
		K.lab['_ret'] = (R[30] - P.CODEB) // 4  # resume after pt_pair
		try:
			end = K.run('_ret', stops=('pt_rows', skip))
		finally:
			del K.lab['_ret']
		out['e8_entry_' + m] = (ok and end in ('pt_rows', skip) and R[28] == P.ORBA and R[15] == rd(P.ORBA + S['O_SCR'])
								and R[22] == rd(P.ORBA + S['O_ARENA']) and R[26] == rd(P.ORBA + S['O_DA0']) and R[24] == rd(P.ORBA + S['O_EMPTY']))
	r = [Fraction(O['d'][i + 1], O['d'][i]) for i in range(2)]
	w2 = _fp_bound(r, Fraction(O['T']) * Fraction(201, 200))
	seen = []
	orig = K.run
	def run(start, **kw):
		P.MEM.wr(P.PTB, 8, DIRTY)
		return orig(start, hooks={'.Lp_top2': lambda: seen.append(rd(P.PTB))}, **kw)
	K.run = run
	try:
		res = P.Z(O, K, P.CE(O, 15, 1)[:1], 8, keep=1)['runs'][0]
	finally:
		K.run = orig
	adv = [(x - P.EBB) // 8 for x in seen[1:] + [rd(P.PTB)]]
	out['node_L2_reset'] = res['ok'] and seen[:1] == [DIRTY] and len(seen) > 1 and max(adv) <= w2
	return dict(ok=all(out.values()), **out, candidates=len(seen), dummy_max_leaves=max(adv), w2=w2)


def emit9_after_close(v32_path, mem, dum_cur, dum, row_cur, row_slot, tag):
	"""Phase 2: the parent's emit9_step1 + .Lfl_s1 (kernels_v32.s): 2,047 dummy stores (flush at slot + 0x4000), 3 on a row."""
	t = open(v32_path).read()
	i = t.index('emit9_step1:'); j = t.index('//@end', i); k = t.index('.Lfl_s1:'); l = t.index('//@end', k)
	txt = t[i:j] + 'b .Lcont_s1\n' + t[k:l] + 'end_e9:\n'  # fall-through of tbnz = .Lcont_s1 (the next label in the file)
	mem[0x10000 + 480] = tag
	ATAB, BPL, SC = 0x60000000, 0x61000000, 0x62000000
	mem[ATAB], mem[ATAB + 8], mem[ATAB + 16], mem[ATAB + 24] = dum_cur, BPL, row_cur, BPL
	for n in range(2047):
		mem[BPL] = SC + n
		R = [0] * 32; R[1], R[2], R[5], R[26], R[27] = 8, ATAB, 0, 0, 0
		done, count, labels, R = _run(v32_path, 'emit9_step1', R, mem, text=txt)
		if done != 'exit:.Lcont_s1':
			return dict(ok=False, at=n)
	dum_ok = mem.get(dum + 8) == 2046 and mem.get(dum + 16) == tag and mem[dum_cur] == dum + 0x18 + 8 and mem[dum + 0x18] == SC + 2046
	for n in range(3):
		mem[BPL] = SC + 9000 + n
		R = [0] * 32; R[1], R[2], R[5], R[26], R[27] = 8, ATAB + 16, 0, 0, 0
		_run(v32_path, 'emit9_step1', R, mem, text=txt)
	row_ok = [mem.get(row_slot + 0x18 + 8 * n) for n in range(3)] == [SC + 9000 + n for n in range(3)] and mem[row_cur] == row_slot + 0x18 + 24
	return dict(ok=dum_ok and row_ok, dummy_flush_at_0x4000=dum_ok, real_row=row_ok)


def emulate_sweeps(path, tag=0x5EED):
	"""Run both tier sweeps (64-row tiers, cursors 0..4090 records, the dummy cursor ptrs[0] in no tier) and the closing
	full flush: return reached, exactly the expected rows flushed (header, reset, E5 split), the rest untouched."""
	PTRS, TT, SLOT0, PAD = 0x200000, 0x300000, 0x40000000, 0x7FFF0000 + 0x18
	n_t = 64
	counts_by_row = {}
	mem = {0x10000 + 480: tag}
	rng = random.Random(7)
	SINK = 0x30000000
	mem[PTRS] = SINK + 0x18 + 8 * 300000  # dummy cursor ptrs[0], in no tier: never touched by a sweep
	for i in range(32, 3 * n_t + 64):
		slot = SLOT0 + i * 0x8000
		t = (i - 32) // n_t
		if t == 0:
			n = rng.choice([0, 0, 1, 7, 2044, 2045, 4090])
		elif t == 1:
			n = rng.choice([0, 5, 2044, 2045, 2046, 3000, 4090])
		else:
			n = rng.choice([0, 1, 100, 2044])
		if t < 2 and (i - 32) % n_t < 4:  # payload rows: n = 2045, 2046, 2047, 4090 with numbered records
			n = (2045, 2046, 2047, 4090)[(i - 32) % n_t]
			for k in range(n):
				mem[slot + 0x18 + 8 * k] = slot + k
		counts_by_row[i] = n
		mem[PTRS + 8 * i] = slot + 0x18 + 8 * n if t < 3 else PAD
	for i in range(1, 32):
		mem[PTRS + 8 * i] = PAD
	for t in range(3):
		mem[TT + 16 * t] = PTRS + 8 * (32 + n_t * t); mem[TT + 16 * t + 8] = PTRS + 8 * (32 + n_t * (t + 1))
	before = dict(mem)
	sends = []
	split_max = 0
	res = {}
	ok = True
	fast_total = 0
	for t, entry in ((0, 'sweepff_tier'), (1, 'sweep8_tier'), (2, 'sweep8_tier')):
		R = [0] * 32; R[0], R[1] = t, TT
		done, count, labels, R = _run(path, entry, R, mem, sends=sends)
		if t > 0:
			top = labels['.Lsw_top']
			fast = sum(count.get(i, 0) for i in range(top, top + 42))
			fast_total += fast
			ok &= fast >= 42 * (n_t // 32)
		flushed = []
		errs = 0
		for i in range(32 + n_t * t, 32 + n_t * (t + 1)):
			slot = SLOT0 + i * 0x8000; n = counts_by_row[i]
			want = n > 0 if t == 0 else n >= 2045
			c = mem[PTRS + 8 * i]
			if want:
				flushed.append(i)
				got = [x for x in sends if x[0] != 'write_after_send' and x[0] & ~0x7fff == slot]
				m2 = [slot + 2044 + k for k in range(min(n, 2046) - 2044)]  # moved records (E5)
				want = [(slot + 8, n, list(range(slot, slot + n)))] if n <= 2044 else [(slot + 8, 2044, list(range(slot, slot + 2044))), (slot + 0x3ff8, n - 2044, list(range(slot + 2046, slot + n)) + m2)]
				errs += c != slot + 0x18 or [(x[0], x[1]) for x in got] != [(w[0], w[1]) for w in want] or any(x[2] != tag or 16 + 8 * x[1] > 16384 for x in got)
				if (i - 32) % n_t < 4:  # payload of every part
					errs += [x[3] for x in got] != [w[2] for w in want]
				split_max = max([split_max] + [16 + 8 * x[1] for x in got])
			else:
				errs += c != before[PTRS + 8 * i] or (slot + 8) in mem
		res['tier%d' % t] = dict(entry=entry, returned_to_caller=done, flushed=len(flushed), row_errors=errs)
		ok &= done and errs == 0
	for t in range(3):  # phase-1 close: full flush of every tier; every row empty, every record delivered once
		R = [0] * 32; R[0], R[1] = t, TT
		done, count, labels, R = _run(path, 'sweepff_tier', R, mem, sends=sends)
		ok &= done
	got_n = {}
	for x in sends:
		if x[0] != 'write_after_send':
			got_n[x[0] & ~0x7fff] = got_n.get(x[0] & ~0x7fff, 0) + x[1]
	closed = all(mem[PTRS + 8 * i] == SLOT0 + i * 0x8000 + 0x18 and got_n.get(SLOT0 + i * 0x8000, 0) == counts_by_row[i] for i in range(32, 32 + 3 * n_t))
	ok &= closed
	outside = sum(mem[PTRS + 8 * i] != before[PTRS + 8 * i] for i in list(range(32)) + list(range(32 + 3 * n_t, 64 + 3 * n_t)))
	ok &= outside == 0
	was = sum(x[1] for x in sends if x[0] == 'write_after_send')
	ok &= was == 0
	DUM = 0x38000000  # dummy slot; phase-1 left its cursor dirty (beyond 0x4000)
	mem[TT - 16], mem[TT - 8] = PTRS, DUM + 0x18
	R = [0] * 32; R[1] = TT
	done, count, labels, R = _run(path, 'dummy_reset_close', R, mem)
	ok &= done and mem[PTRS] == DUM + 0x18
	e9 = emit9_after_close(path.replace('kernels_levers.s', 'kernels_v32.s'), mem, PTRS, DUM, PTRS + 8 * 32, SLOT0 + 32 * 0x8000, tag)
	ok &= e9['ok']
	return dict(ok=bool(ok), emit9_after_close=e9, closed_empty_all_delivered=closed, write_after_send=was, tiers=res, untouched_outside_incl_dummy=outside == 0, fast_path_ir=fast_total, handoff_part_bytes_max=split_max, parts_sent=sum(1 for x in sends if x[0] != 'write_after_send'))


# ---- the evidence bundle ----
def verify_emit8(kernels_path, ht_run=5, picks=((8, 0), (22, 5)), canon_n=120):
	counts = count_segments(kernels_path)
	import re
	eq = lambda f, d: {m[0]: int(m[1], 0) for m in re.findall(r'\.(?:equ|set)\s+(O_\w+)\s*,\s*(\w+)', open(f).read()) if m[0] in d}
	own = eq(kernels_path, ('O_PTRS', 'O_PTR0'))
	offs_ok = own == eq(kernels_path.replace('kernels_levers.s', 'kernels_pt.s'), own) and own == {'O_PTRS': 176, 'O_PTR0': 184}
	kernels_ok = all(counts.get(k) == v for k, v in SEGMENTS.items()) and offs_ok
	tab = load_table()
	strata = pool_rows(tab)
	base, r8, delta = pool_stats(strata)
	saving = ledger_tables.EMIT8_LEAF_SAVING
	leaf8 = ledger.C_LAT_LEAF - saving
	bound8 = pooled_bound(r8)
	J = len(tab['d_e4'])
	sel = [j for j in range(J) if tab['use'][j]]
	ff_bud_ok = all(CANON_PAIRS * tab['hbt0'][j] + CANON_PAIRS <= BUDGET_FF and CANON_PAIRS * tab['hbt2'][j] + CANON_PAIRS <= BUDGET_B14 and tab['rk3'][j] == 3 for j in sel)
	tier_modes = [m for j_, u, m, w in tiers()]
	capacity_ok = (ROW_AFTER_SWEEP + BUDGET_B14 <= ROW_SLOTS_MAX and BUDGET_FF <= ROW_SLOTS_MAX and 0x18 + 8 * (ROW_SLOTS_MAX + 2) <= 0x8000
				   and 0x18 + 8 * ROW_AFTER_SWEEP < 0x4000 <= 0x18 + 8 * (ROW_AFTER_SWEEP + 1) and tier_modes[:2] == ['ff', 'ff'] and tier_modes[2] == 'b14' and ff_bud_ok)
	w2_sel_max = max((tab['w2'][j] for j in sel), default=0)
	window_ok = w2_sel_max <= ROW_SLOTS_MAX
	# stored float-guided search diagnostic (every pool orbit, sampled rows): observed <= bound
	p_of = {o['j']: o['p'] for L, N, rows in strata for o in rows}
	low = [j for j in range(J) if log2(p_of[j]) <= ledger_tables.EMIT8_P8_LOG2]
	hb_ir_max_log2 = max(tab['hb_ir_e1'][j] for j in low) / 10.0
	schedule_ok = (tab['p8_log2'] == ledger_tables.EMIT8_P8_LOG2 and all(log2(p_of[j]) <= ledger_tables.EMIT8_P8_LOG2 for j in sel)
				   and hb_ir_max_log2 < log2(METER_BUDGET))
	fixed_ok = (ledger_tables.EMIT8_FULL_SWEEP_IR_PER_ROW >= full_sweep_ir_per_row() and ledger_tables.EMIT8_BANDS == 8
				and ledger_tables.EMIT8_FIXED_IR == ledger_tables.N_SC * (ledger_tables.EMIT8_TIER_BUILD_IR_PER_ROW + ledger_tables.EMIT8_BANDS * ledger_tables.EMIT8_FULL_SWEEP_IR_PER_ROW))
	sweeps = emulate_sweeps(kernels_path)
	sweeps['dummy_entries'] = dummy_entries(kernels_path, kernels_path.replace('kernels_levers.s', 'kernels_pt.s'))
	sweeps['ok'] = sweeps['ok'] and sweeps['dummy_entries']['ok']
	regs = register_scan(kernels_path)
	geom = geometry()
	canon = canon_structure(geom, n=canon_n)
	live = replay(ht_run, picks, tab, strata, geom)
	dm3 = delta[0] - 3.0 * delta[1]
	ok = (kernels_ok and abs(base[0] - 6.9284) < 5e-5 and dm3 >= saving and bound8 <= leaf8 and window_ok and capacity_ok and fixed_ok and schedule_ok
		  and sweeps['ok'] and regs['ok'] and canon['ok'] and live['ok'])
	return dict(ok=ok, kernel_counts=counts, kernels_ok=kernels_ok, orbits=J, emit8_orbits=len(sel),
				pooled_R_emit9=[round(base[0], 4), round(base[1], 4)], pooled_R_emit8=[round(r8[0], 4), round(r8[1], 4)],
				paired_delta=[round(delta[0], 4), round(delta[1], 4)], delta_minus_3se=round(dm3, 4),
				leaf_saving_charged=saving, c_lat_leaf_emit8=round(leaf8, 4), pooled_bound_emit8=round(bound8, 4),
				tier_row_ir=dict(b14=row_ir('b14'), ff=row_ir('ff')), full_sweep_ir_per_row=round(full_sweep_ir_per_row(), 4),
				flush_ir_per_leaf=round(flush_ir_per_leaf(), 5), capacity_ok=capacity_ok,
				max_hbt0_emit8=max((tab['hbt0'][j] for j in sel), default=0), max_hbt2_emit8=max((tab['hbt2'][j] for j in sel), default=0),
				dummy_w2_max_selected=w2_sel_max, dummy_window_ok=window_ok,
				
				fixed_charges_ok=fixed_ok, schedule=dict(ok=schedule_ok, p8_log2=ledger_tables.EMIT8_P8_LOG2, orbits_below_p8=len(low), hb_ir_max_log2=hb_ir_max_log2, hb_ir_charged_log2=log2(HB_IR_PER_ORBIT), meter_budget_log2=round(log2(METER_BUDGET), 3), defer_bytes_log2=round(log2(ledger_tables.EMIT8_DEFER_BYTES), 4)), sweep_control_flow=sweeps, register_scan=regs, row_map_E2a=canon, live_replay=live)


def _p_list(tab):
	out = [0] * len(tab['d_e4'])
	for L, N, rows in pool_rows(tab):
		for o in rows:
			out[o['j']] = o['p']
	return out


def render_keys():
	"""Numbers quoted in LEVERS.md / Claim 0 (render step): pooled prices and bounds from the shipped table."""
	tab = load_table()
	strata = pool_rows(tab)
	b, r8, dl = pool_stats(strata)
	leaf8 = ledger.C_LAT_LEAF - ledger_tables.EMIT8_LEAF_SAVING
	sel = [j for j in range(len(tab['d_e4'])) if tab['use'][j]]
	return dict(emit8_saving=f'{ledger_tables.EMIT8_LEAF_SAVING:.3f}', emit8_leaf=f'{leaf8:.3f}', emit8_flush=f'{flush_ir_per_leaf():.4f}',
				emit8_orbits=f"{len(sel):,}", emit8_R9=f'{b[0]:.4f} +/- {b[1]:.4f}', emit8_R8=f'{r8[0]:.4f} +/- {r8[1]:.4f}',
				emit8_delta=f'{dl[0]:.4f} +/- {dl[1]:.4f}', emit8_dm3=f'{dl[0] - 3 * dl[1]:.4f}', emit8_bound=f'{pooled_bound(r8):.4f}',
				emit8_ff_row=f'{row_ir("ff"):.0f}', emit8_full_sweep=f'{full_sweep_ir_per_row():.4f}', emit8_close_log2=f'{math.ceil(log2(ledger_tables.N_SC * ledger_tables.EMIT8_BANDS * ledger_tables.EMIT8_FULL_SWEEP_IR_PER_ROW) * 100) / 100:.2f}',
				emit8_hbt0_max=f"{max(tab['hbt0'][j] for j in sel):,}", emit8_hbt2_max=f"{max(tab['hbt2'][j] for j in sel):,}",
				emit8_p8_next=f"{tab['p8_next'][0]:g}", emit8_dm3_next=f"{tab['p8_next'][1]:.4f}",
				emit8_stress_tiers=f"{tab['stress_dm3']['tiers_x1.02']:.4f}", emit8_stress_ng=f"{tab['stress_dm3']['ng_x0.9']:.4f}",
				emit8_hb_phrase=HB_PHRASE, emit8_p8=f"{ledger_tables.EMIT8_P8_LOG2:.4f}".rstrip('0').rstrip('.'),
				emit8_hbir_max=f"{max(tab['hb_ir_e1'][j] for j, pp in enumerate(_p_list(tab)) if log2(pp) <= ledger_tables.EMIT8_P8_LOG2) / 10.0:.1f}",
				emit8_hbir_true=f"{math.ceil(log2((1 + K_OVH) * 2.0 ** (max(tab['hb_ir_e1']) / 10.0) + HB_FIXED_IR) * 10) / 10:.1f}", emit8_meter_budget=f"{math.floor(log2(METER_BUDGET) * 100) / 100:.2f}",
				emit8_fixed_log2=f"{math.ceil(log2(ledger_tables.EMIT8_FIXED_IR) * 100) / 100:.2f}",
				emit8_defer_log2=f"{math.ceil(log2(ledger_tables.EMIT8_DEFER_BYTES) * 100) / 100:.2f}", emit8_setup_log2=f"{math.ceil(log2(SETUP_IR) * 100) / 100:.2f}",
				emit8_price_sel=f"{ledger.C_LAT_LEAF - ledger_tables.EMIT8_LEAF_SAVING:.3f}", emit8_price_use=f"{ledger.C_LAT_LEAF - ledger_tables.EMIT8_LEAF_SAVING + ledger.PT_FB_EXC:.3f}", emit8_flush_terms=f"(35 + 4 + 8 + {HANDOFF_32K_IR:.0f} + {RECV_PARTIAL_PAGE_IR:.0f})/2045")
