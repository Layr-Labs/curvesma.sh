"""ledger_tables.py -- storage bound, rough-part survival, boot data and retention/class tables used by the
ledger (v50 stor_bound.py, c6_adaptive.psurv512, boot_dp loaders, v32_verify ledger helpers); see ledger.py."""
import ledger
import base64, bisect, functools, itertools, json, lzma, math, operator, random, re, sys
from array import array
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from math import ceil, exp, factorial, floor, gamma, isqrt, log, log1p, log2, pi, sqrt
from pathlib import Path
IR_PER_UNIT = 20000.0

def data_member(name):
	"""Bytes of one data file of the package (the v50 base85 data files, shipped unchanged)."""
	return (Path(__file__).resolve().parent / name).read_bytes()
GRAM_A = [[753729, 251243, 251243, 251244, 251242, 251244], [251243, 1163069, -455913, -455913, 517661, 517662], [251243, -455913, 1163069, 189495, 189494, -455913], [251244, -455913, 189495, 1542060, 127747, -394165], [251242, 517661, 189494, 127747, 1542058, 455914], [251244, 517662, -455913, -394165, 455914, 1542060]]
SIGMA_AUT = [[1, 0, 1, 0, 1, 0], [0, 0, -1, 0, -1, 1], [0, 1, -1, 0, 0, 1], [0, 0, 0, 0, -1, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0]]
G_SC = 196608
R_A_MAX = Fraction(572, 1)
W_A, W_B = (1764, 1000)
DELTA = Fraction(1, 200)
EPS_OR_MAX = Fraction(35, 10000)
QA_MAX_STOR, QB_MAX_STOR = (Fraction(17, 20), Fraction(17, 20))
SHELL_Q = (Fraction(45, 100), Fraction(85, 100))
K_STRIDES = (49, 52)
ROW_VBASE = 1 << 48
N_SEC = 423
SEC_ALIGN = 128
SEC_PAD = 1 + N_SEC * SEC_ALIGN
N_LIST = 1 << 30
N_B = 1 << 16
PAGE_BYTES = 1 << 14
S_SKEW = 1 << 15
BOX_A = (405, 377, 352, 269, 269, 269)
BOX_B = (537, 500, 468, 357, 357, 357)
DIMS_A = tuple((2 * t + 1 for t in BOX_A))
DIMS_B = tuple((2 * t + 1 for t in BOX_B))
Q_PACK_A = 1
for box_dim in DIMS_A:
	Q_PACK_A *= box_dim
Z_PACK_B = 1
for box_dim in DIMS_B:
	Z_PACK_B *= box_dim
M_B_TAB = 3 * Z_PACK_B
ROW_CAP = 1 << 52
ISQRT_LUT_BYTES = (1 << 37) * 8
WHEEL_TABS = 1 << 31
STAGEB = 1 << 25
STAGEB_G_SP = 64388
F_NODE_SP = 5880868228802566
LIST_POOL_CAP = 23 * (1 << 59)
PI_UP = Fraction(355, 113)

def round_up96(val):
	"""Rounds a rational up to the next multiple of 2^-96, returning an exact Fraction (outward rounding for upper bounds)."""
	val = Fraction(val)
	return Fraction(-((-val.numerator << 96) // val.denominator), 1 << 96)

def sqrt_up(val):
	"""Upper bound on sqrt(val): exact integer square root at 2^-96 resolution, rounded up, as a Fraction."""
	val = Fraction(val)
	assert val >= 0
	target = (val.numerator << 2 * 96) // val.denominator + 1
	root = isqrt(target)
	root += root * root < target
	return Fraction(root, 1 << 96)

def sqrt_dn(val):
	"""Lower bound on sqrt(val): integer square root at 2^-96 resolution, rounded down, as a Fraction."""
	val = Fraction(val)
	return Fraction(isqrt((val.numerator << 2 * 96) // val.denominator), 1 << 96)

def det_frac(mat):
	"""Exact determinant of a square matrix over the rationals by Gaussian elimination with Fractions."""
	mat = [[Fraction(x) for x in row] for row in mat]
	n = len(mat)
	result = Fraction(1)
	for col in range(n):
		piv = next((r for r in range(col, n) if mat[r][col] != 0))
		if piv != col:
			mat[col], mat[piv] = (mat[piv], mat[col])
			result = -result
		result *= mat[col][col]
		for row in range(col + 1, n):
			ratio = mat[row][col] / mat[col][col]
			mat[row] = [mat[row][c] - ratio * mat[col][c] for c in range(n)]
	return result

def inv_frac(mat):
	"""Exact inverse of a square rational matrix by Gauss-Jordan elimination on the augmented matrix."""
	n = len(mat)
	aug = [[Fraction(mat[i][j]) for j in range(n)] + [Fraction(int(i == j2)) for j2 in range(n)] for i in range(n)]
	for col in range(n):
		piv = next((r for r in range(col, n) if aug[r][col] != 0))
		aug[col], aug[piv] = (aug[piv], aug[col])
		pv = aug[col][col]
		aug[col] = [x / pv for x in aug[col]]
		for row in range(n):
			if row != col and aug[row][col]:
				fac = aug[row][col]
				aug[row] = [aug[row][x] - fac * aug[col][x] for x in range(2 * n)]
	return [row[n:] for row in aug]
matmul = lambda mat, mat2: [[sum((mat[i][t] * mat2[t][j] for t in range(len(mat2)))) for j in range(len(mat2[0]))] for i in range(len(mat))]
transpose = lambda mat: [list(i) for i in zip(*mat)]

def corner_norm_sq(gram):
	"""Maximum over all sign vectors s in {+-1}^n of s^T M s / 4, i.e. the squared corner (half-diagonal) norm of the unit box of the Gram matrix M."""
	n = len(gram)
	return max((Fraction(sum((signs[i] * gram[i][j] * signs[j] for i in range(n) for j in range(n))), 4) for signs in product((1, -1), repeat=n)))
BALL_VOL_UP = {6: round_up96(PI_UP ** 3 / 6), 5: round_up96(8 * PI_UP ** 2 / 15), 4: round_up96(PI_UP ** 2 / 2), 3: round_up96(4 * PI_UP / 3), 2: round_up96(PI_UP)}

class LatticeBallBound:
	"""Upper-bound estimator for the number of lattice points in a ball of a given Gram matrix: volume bound of the ball padded by the box half-diagonal h."""

	def __init__(self, gram):
		"""Stores the lattice dimension n, the corner radius h = sqrt_up(corner_norm_sq(gram)) and 1/sqrt(det(gram)) rounded up."""
		self.n = len(gram)
		self.h = sqrt_up(corner_norm_sq(gram))
		self.isd = round_up96(1 / sqrt_dn(det_frac(gram)))

	def vol(self, r2, pad=True):
		"""Upper bound on the volume (in lattice units) of a ball of squared radius r2, optionally padded by the corner radius h."""
		radius = sqrt_up(r2) + (self.h if pad else 0)
		return round_up96(BALL_VOL_UP[self.n] * radius ** self.n * self.isd)
assert matmul(transpose(SIGMA_AUT), matmul(GRAM_A, SIGMA_AUT)) == GRAM_A, 'G not S-invariant'
SIGMA_SQ = matmul(SIGMA_AUT, SIGMA_AUT)
assert matmul(SIGMA_AUT, SIGMA_SQ) == [[int(i == j) for j in range(6)] for i in range(6)]
for test_vec in ([1, 2, 3, 4, 5, 6], [0, 0, 0, 7, -2, 5]):
	expected_perm = (test_vec[3], -test_vec[4], test_vec[5])
	s_image = [sum((SIGMA_AUT[i][j] * test_vec[j] for j in range(6))) for i in range(6)]
	assert (s_image[3], -s_image[4], s_image[5]) == (expected_perm[1], expected_perm[2], expected_perm[0])
assert DELTA >= EPS_OR_MAX
T12_MAX = W_A * G_SC * R_A_MAX ** 2
assert (1 + EPS_OR_MAX) * W_A * G_SC * Fraction(56883, 100) ** 2 <= (1 + DELTA) * T12_MAX
R2_A = T12_MAX / W_A
R2_B = T12_MAX / W_B
LAT6 = LatticeBallBound(GRAM_A)

def unit_vec(idx):
	"""Standard basis vector e_idx of length 6 as a list of ints."""
	return [int(idx == j) for j in range(6)]

def add(*vecs):
	"""Componentwise sum of equal-length integer vectors."""
	return [sum(col) for col in zip(*vecs)]

def neg(v):
	"""Componentwise negation of an integer vector."""
	return [-x for x in v]
A_SUBLATTICES = {'s_x=0': ([0, 0, 0, 1, -1, 1], [unit_vec(0), unit_vec(1), unit_vec(2), add(unit_vec(3), unit_vec(4)), add(unit_vec(4), unit_vec(5))]), 'x0=x1': ([0, 0, 0, 1, 1, 0], [unit_vec(0), unit_vec(1), unit_vec(2), add(unit_vec(3), neg(unit_vec(4))), unit_vec(5)]), 'x1=x2': ([0, 0, 0, 0, 1, 1], [unit_vec(0), unit_vec(1), unit_vec(2), unit_vec(3), add(unit_vec(4), neg(unit_vec(5)))]), 'x2=x0': ([0, 0, 0, 1, 0, -1], [unit_vec(0), unit_vec(1), unit_vec(2), add(unit_vec(3), unit_vec(5)), unit_vec(4)])}
SUBLAT_A_BOUNDS = []
for sub_name, (normal_vec, sub_basis) in A_SUBLATTICES.items():
	assert all((sum((u * v for u, v in zip(normal_vec, t))) == 0 for t in sub_basis))
	complement_vec = next((unit_vec(t) for t in range(6) if abs(sum((u * v for u, v in zip(normal_vec, unit_vec(t))))) == 1))
	assert abs(det_frac(transpose(sub_basis + [complement_vec]))) == 1
	basis_t = transpose(sub_basis)
	SUBLAT_A_BOUNDS.append(LatticeBallBound(matmul(transpose(basis_t), matmul(GRAM_A, basis_t))))
LAT3_A = LatticeBallBound([row[:3] for row in GRAM_A[:3]])
LAT5_B = LatticeBallBound([row[1:] for row in GRAM_A[1:]])

def count_a_up(s):
	"""Upper bound on the number of a-side lattice points up to symmetry (Burnside count over the order-6 group: full 6-dim ball + 4 fixed sublattices + 3-dim sublattice, divided by 6) for squared radius s*R2_A."""
	r2 = s * R2_A
	return round_up96((LAT6.vol(r2) + sum((lat.vol(r2) for lat in SUBLAT_A_BOUNDS)) + LAT3_A.vol(r2)) / 6)

def count_b_up(s):
	"""Upper bound on the number of b-side lattice points up to sign: (6-dim ball + 5-dim ball + 2)/2 at squared radius s*R2_B."""
	r2 = s * R2_B
	return round_up96((LAT6.vol(r2) + LAT5_B.vol(r2) + 2) / 2)

def cb_rows_up(u):
	"""Row count bound (integer, plus 1 and the sector padding SEC_PAD) for the b-side shell with normalized radius min(u, QB_MAX)+DELTA; CB0/CB1 in the storage report."""
	return int(count_b_up(min(u, QB_MAX_STOR) + DELTA)) + 1 + SEC_PAD
GRAM_SCHUR5 = [[Fraction(GRAM_A[i][j]) - Fraction(GRAM_A[i][0] * GRAM_A[0][j], GRAM_A[0][0]) for j in range(1, 6)] for i in range(1, 6)]
LAT5_SCHUR = LatticeBallBound(GRAM_SCHUR5)
SUBLAT5_BOUNDS = []
for sub_name, (normal_vec, sub_basis) in A_SUBLATTICES.items():
	sub_basis5 = [vec[1:] for vec in sub_basis if vec[0] == 0]
	assert len(sub_basis5) == 4
	basis5_t = transpose(sub_basis5)
	SUBLAT5_BOUNDS.append(LatticeBallBound(matmul(transpose(basis5_t), matmul(GRAM_SCHUR5, basis5_t))))
LAT2_A = LatticeBallBound([row[:2] for row in GRAM_SCHUR5[:2]])

def sa_orbit_up(s):
	"""Upper bound on the per-score-node a-orbit count SA(s): cnt_a_up(s)/64 plus the 5-dim Schur-complement orbit bound C5, at squared radius s*R2_A."""
	r2 = s * R2_A
	c5_up = round_up96((LAT5_SCHUR.vol(r2) + sum((lat.vol(r2) for lat in SUBLAT5_BOUNDS)) + LAT2_A.vol(r2)) / 6)
	return round_up96(count_a_up(s) / 64 + c5_up)
Ha_EXACT = int(count_a_up(QA_MAX_STOR + DELTA)) + 1
N_SC = 1 + Ha_EXACT
# EMIT8-SWEEP (LEVERS.md): saving <= Delta - 3 SE (checks_emit8); relabel + closing full flushes in misc.
EMIT8_ON = True
EMIT8_LEAF_SAVING = 0.423
EMIT8_BANDS = 8
EMIT8_TIER_BUILD_IR_PER_ROW = 256.0
EMIT8_FULL_SWEEP_IR_PER_ROW = 140.0
# band phases split at 2^EMIT8_P8_LOG2; deferral ids: <= 12 orbits/prime (6 roots of H x 2 signs) x pi(x) < 1.26 x/ln x, 16 B.
EMIT8_P8_LOG2 = 57.125
EMIT8_DEFER_BYTES = 16 * ceil(12 * 1.26 * 2.0 ** EMIT8_P8_LOG2 / (EMIT8_P8_LOG2 * log(2.0)))
EMIT8_FIXED_IR = N_SC * (EMIT8_TIER_BUILD_IR_PER_ROW + EMIT8_BANDS * EMIT8_FULL_SWEEP_IR_PER_ROW)

def storage_bound():
	"""Exact-rational storage bound: checks box/sink conditions and returns a dict of per-node byte sizes (log2), machine_total (bytes, must be < 2^99) and boolean checks; STORAGE.md describes it."""
	cb0 = cb_rows_up(SHELL_Q[0])
	cb1 = cb_rows_up(SHELL_Q[1])
	k0, k1 = K_STRIDES
	assert cb0 <= 1 << k0 and cb1 <= 1 << k1
	s0_cap = 1 << k0
	s1_cap = 1 << k1
	sa_max = sa_orbit_up(QA_MAX_STOR)
	qa_hi = min(QA_MAX_STOR, Fraction(1) - SHELL_Q[0] + DELTA)
	sa_hi = sa_orbit_up(qa_hi)
	score_rows_total = round_up96(64 * (sa_max * Fraction(s0_cap) + sa_hi * Fraction(s1_cap - s0_cap)))
	eb_plus = int(count_b_up(QB_MAX_STOR + DELTA)) + 1
	ea_plus = Ha_EXACT
	assert ea_plus <= int(64 * sa_max)
	gram_inv = inv_frac(GRAM_A)
	amax_vec = [sqrt_up((QA_MAX_STOR + DELTA) * R2_A * gram_inv[i][i]) for i in range(6)]
	bmax_vec = [sqrt_up((QB_MAX_STOR + DELTA) * R2_B * gram_inv[i][i]) for i in range(6)]
	a_box_lim = [sqrt_up((Fraction(1) + DELTA) * R2_A * gram_inv[i][i]) for i in range(6)]
	b_box_lim = [sqrt_up((Fraction(1) + DELTA) * R2_B * gram_inv[i][i]) for i in range(6)]
	box_ok = all((a_box_lim[i] < Fraction(BOX_A[i] + 1) for i in range(6))) and all((b_box_lim[i] < Fraction(BOX_B[i] + 1) for i in range(6))) and (16 * Q_PACK_A < 1 << 64) and (Z_PACK_B < 1 << 59)
	sink_ok = cb1 <= ROW_CAP and cb0 <= 1 << k0 and (cb1 <= 1 << k1) and (eb_plus < ROW_CAP) and (ROW_VBASE + s0_cap + s1_cap < 1 << 64)
	epoch_buf_bytes = PAGE_BYTES
	max_rows_per_cs = 1
	stageb_leaf = 8 * (1 << 13)
	stageb_g_bytes = STAGEB_G_SP * 8 + (13 + 1) * stageb_leaf * 8 + sum(((1 << 13 - i) * (8 * (1 << i) + 13 + 4) for i in range(13 + 1))) * 8 + 8 * max(STAGEB_G_SP, stageb_leaf) * 8 + 24 * (1 << 13)
	f_leaf = 7 * (1 << 50)
	f_node_bytes = F_NODE_SP * 8 + (50 + 1) * f_leaf * 8 + sum(((1 << 50 - i) * (7 * (1 << i) + 50 + 4) for i in range(50 + 1))) * 8 + 8 * max(F_NODE_SP, f_leaf) * 8 + 24 * (1 << 50) + N_B * PAGE_BYTES
	b_node = 16 * eb_plus + STAGEB + (1 << 30)
	score_node = round_up96(Fraction(s0_cap + s1_cap) + (N_LIST + 1) * PAGE_BYTES + (1 << 20))
	score_node_blocks = -(-score_node.numerator // score_node.denominator >> 38) + 1
	emitter_bytes = 16 * Q_PACK_A + 8 * M_B_TAB + N_SC * (S_SKEW + 8) + 32 * eb_plus + (1 << 14) + ISQRT_LUT_BYTES + WHEEL_TABS + (EMIT8_DEFER_BYTES if EMIT8_ON else 0)
	list_scratch = Fraction(2) ** 57 if 56.5 <= 57 else None
	list_node_bytes = LIST_POOL_CAP + list_scratch + N_SC * (PAGE_BYTES + 32) + 1072 * sa_max
	machine_total = round_up96(score_rows_total + N_SC * ((N_LIST + 1) * PAGE_BYTES + (1 << 20)) + N_LIST * list_node_bytes + N_B * b_node + emitter_bytes + f_node_bytes + Fraction(2) ** 64 + Fraction(2) ** 64 + Fraction(2) ** 60)
	log2f = lambda val: float(log2(Fraction(val).numerator) - log2(Fraction(val).denominator)) + 5e-07
	levels = [(k0, round(float(SHELL_Q[0] + DELTA), 7), round(log2f(sa_max), 4)), (k1, round(float(SHELL_Q[1] + DELTA), 7), round(log2f(sa_hi), 4))]
	report = dict(T12_MAX_log2=log2f(T12_MAX), corner_h_a=float(LAT6.h / sqrt_dn(R2_A)), corner_h_b=float(LAT6.h / sqrt_dn(R2_B)), CB0_log2=log2f(cb0), CB1_log2=log2f(cb1), kappa_max=k1, Ea_plus_log2=log2f(ea_plus), Eb_plus_log2=log2f(eb_plus), SA1_log2=log2f(sa_max), SB1_log2=log2f(sa_max), n_sc_nodes=N_SC, n_list_nodes=N_LIST, n_bcoord_nodes=N_B, max_rows_per_Cs=max_rows_per_cs, epoch_buf_bytes=epoch_buf_bytes, skew_stride_bytes=S_SKEW, row_vbase=ROW_VBASE, stageb_g_L=13, stageb_g_bytes=stageb_g_bytes, stageb_cap_bytes=STAGEB, bcoord_node_log2=log2f(b_node), f_node_L=50, f_node_log2=log2f(f_node_bytes), levels=levels, score_rows_total_log2=log2f(score_rows_total), score_node_log2=log2f(score_node), score_node_blocks_log2=log2f(score_node_blocks), emitter_log2=log2f(emitter_bytes), list_node_log2=log2f(list_node_bytes), list_pool_cap_log2=log2f(LIST_POOL_CAP), machine_total_log2=log2f(machine_total), box_ok=box_ok, sink_ok=sink_ok, amax=[round(float(v), 2) for v in amax_vec], bmax=[round(float(v), 2) for v in bmax_vec])
	checks = dict(delta_ge_eps_or=DELTA >= EPS_OR_MAX, box_ok=box_ok, sink_ok=sink_ok, shell0_fits_2_49=cb0 <= 1 << k0, shell1_fits_2_52=cb1 <= 1 << k1, stageb_g_fits_ok=stageb_g_bytes <= STAGEB, bcoord_node_lt_2_64=b_node < 1 << 64, f_node_lt_2_64=f_node_bytes < 1 << 64, score_node_lt_2_64=score_node < Fraction(2) ** 64, row_block_fits_26_bits=score_node_blocks < 1 << 26, row_block_fits_29_bits=score_node_blocks < 1 << 29, max_rec_addr_lt_2_64=ROW_VBASE + s0_cap + s1_cap < 1 << 64, a_tab_16b_and_3plane_btab_ok=16 * Q_PACK_A + 8 * M_B_TAB < 1 << 64, emitter_lt_2_64=emitter_bytes < 2 ** 64, list_node_lt_2_64=list_node_bytes < 2 ** 64, machine_lt_2_100=machine_total < Fraction(2) ** 100)
	report['checks'] = checks
	report['ok'] = all(checks.values())
	return report

@functools.lru_cache(None)
def psurv_iv_tab(u_max=45.0, mesh=512):
	"""Builds outward-rounded (nextafter) grid tables, step 1/m, for the Dickman rho function (upper and lower bounds, plus reversed copies) and the Buchstab omega function up to u_max; returns (m, step_up, step_dn, rho_up, rho_dn, omega_up, omega_dn, rho_up_rev, rho_dn_rev)."""
	nextafter = math.nextafter
	n_grid = int(ceil(u_max * mesh)) + 2
	step_up = nextafter(1.0 / mesh, math.inf)
	step_dn = nextafter(1.0 / mesh, 0.0)
	rho_up = [1.0] * (mesh + 1)
	rho_dn = [1.0] * (mesh + 1)
	block = 32
	blk_sum_up = []
	blk_sum_dn = []
	suffix_up = [0.0] * (n_grid + 1)
	suffix_dn = [0.0] * (n_grid + 1)

	def close_block(blk):
		"""Closes one block of J=32 grid points: fills the within-block suffix sums of the upper/lower rho tables and appends the block totals."""
		start = blk * block
		acc_up = acc_dn = 0.0
		for k in range(start + block - 1, start - 1, -1):
			acc_up = nextafter(acc_up + rho_up[k], math.inf)
			acc_dn = nextafter(acc_dn + rho_dn[k], 0.0)
			suffix_up[k] = acc_up
			suffix_dn[k] = acc_dn
		blk_sum_up.append(acc_up)
		blk_sum_dn.append(acc_dn)
	for bi in range(mesh // block):
		close_block(bi)
	run_up = rho_up[mesh]
	run_dn = rho_dn[mesh]
	for idx in range(mesh + 1, n_grid + 1):
		if idx <= 2 * mesh:
			rho_closed = 1.0 - log(idx / mesh)
			val_up = nextafter(nextafter(rho_closed, math.inf), math.inf)
			val_dn = max(0.0, nextafter(nextafter(rho_closed, 0.0), 0.0))
		else:
			blk_hi = idx // block
			blk_lo = (idx - mesh) // block
			if idx == blk_hi * block:
				sum_up = math.fsum(blk_sum_up[blk_lo:blk_hi])
				sum_dn = math.fsum(blk_sum_dn[blk_lo + 1:blk_hi]) + suffix_dn[idx - mesh + 1]
			else:
				sum_up = run_up + suffix_up[idx - mesh] + math.fsum(blk_sum_up[blk_lo + 1:blk_hi])
				lo_idx = idx - mesh + 1
				sum_dn = run_dn + math.fsum(blk_sum_dn[blk_lo + 1:blk_hi]) if lo_idx == (blk_lo + 1) * block else run_dn + suffix_dn[lo_idx] + math.fsum(blk_sum_dn[blk_lo + 1:blk_hi])
			val_up = sum_up / idx
			val_dn = sum_dn / (idx - 1)
			val_up = nextafter(val_up, math.inf, steps=16)
			val_dn = nextafter(val_dn, 0.0, steps=16)
			val_dn = max(0.0, val_dn)
		rho_up.append(val_up)
		rho_dn.append(val_dn)
		if (idx + 1) % block == 0:
			close_block((idx + 1) // block - 1)
			run_up = run_dn = 0.0
		else:
			run_up = nextafter(run_up + val_up, math.inf)
			run_dn = nextafter(run_dn + val_dn, 0.0)
	omega_up = [0.0] * n_grid
	omega_dn = [0.0] * n_grid
	cum_up = [1.0] * (n_grid + 1)
	cum_dn = [1.0] * (n_grid + 1)
	for jdx in range(mesh, n_grid):
		val_up = mesh / float(jdx) if jdx < 2 * mesh else cum_up[jdx + 1 - mesh] * mesh / float(jdx)
		val_dn = mesh / float(jdx + 1) if jdx < 2 * mesh else cum_dn[jdx - mesh] * mesh / float(jdx + 1)
		for rep in range(4):
			val_up = nextafter(val_up, math.inf)
			val_dn = nextafter(val_dn, 0.0)
		omega_up[jdx] = val_up
		omega_dn[jdx] = max(0.0, val_dn)
		cum_up_next = cum_up[jdx] + step_up * val_up
		cum_dn_next = cum_dn[jdx] + step_dn * val_dn
		for rep in range(4):
			cum_up_next = nextafter(cum_up_next, math.inf)
			cum_dn_next = nextafter(cum_dn_next, 0.0)
		cum_up[jdx + 1] = cum_up_next
		cum_dn[jdx + 1] = cum_dn_next
	return (mesh, step_up, step_dn, tuple(rho_up), tuple(rho_dn), tuple(omega_up), tuple(omega_dn), tuple(rho_up[::-1]), tuple(rho_dn[::-1]))

@functools.lru_cache(None)
def psurv_iv(m_bits, b_bits, t_bits, mesh=512):
	"""Interval (lo, hi) bound on the survival probability for an m_bits-bit integer with smoothness bound b_bits and cofactor threshold t_bits, evaluated on the mesh-512 rho/omega tables with outward rounding."""
	size_bits = m_bits
	if t_bits < 0.0:
		return (0.0, 0.0)
	if size_bits <= t_bits:
		return (1.0, 1.0)
	u = size_bits / b_bits
	f_u = t_bits / b_bits
	u_max = max(45.0, ceil(u) + 2.0)
	grid, step_up, step_dn, rho_up, rho_dn, om_up, om_dn, rho_up_rev, rho_dn_rev = psurv_iv_tab(u_max, mesh)
	s_lo = int(floor(u * grid))
	s_hi = int(ceil(u * grid))
	x_eff = min(u, f_u)
	n_tab = len(rho_up)
	hi_val = rho_up[s_lo]
	lo_val = rho_dn[s_hi] if s_hi < n_tab else 0.0
	if x_eff <= 1.0:
		return (min(1.0, lo_val), min(1.0, hi_val))
	x_hi = int(ceil(x_eff * grid))
	x_lo = int(floor(x_eff * grid))
	sumprod = math.sumprod
	cut_hi = s_lo - 1 if s_lo - 1 < x_hi else x_hi
	acc_hi = 0.0
	if cut_hi > grid:
		acc_hi += sumprod(rho_up_rev[n_tab - s_lo + grid:n_tab - s_lo + cut_hi], om_up[grid:cut_hi])
	if x_hi > (cut_hi if cut_hi > grid else grid):
		acc_hi += math.fsum(om_up[max(grid, cut_hi):x_hi])
	cut_lo = grid if s_hi - grid < n_tab else s_hi - n_tab + 1
	m_lo = s_hi if s_hi < x_lo else x_lo
	acc_lo = 0.0
	if m_lo > cut_lo:
		acc_lo += sumprod(rho_dn_rev[n_tab - 1 - s_hi + cut_lo:n_tab - 1 - s_hi + m_lo], om_dn[cut_lo:m_lo])
	if x_lo > (m_lo if m_lo > cut_lo else cut_lo):
		acc_lo += math.fsum(om_dn[max(cut_lo, m_lo):x_lo])
	nextafter = math.nextafter
	for rep in range(8):
		acc_hi = nextafter(acc_hi, math.inf)
		acc_lo = nextafter(acc_lo, 0.0)
	return (min(1.0, max(0.0, nextafter(lo_val + nextafter(step_dn * max(0.0, acc_lo), 0.0), 0.0))), min(1.0, nextafter(hi_val + nextafter(step_up * acc_hi, math.inf), math.inf)))

def psurv512_c6(m_bits, b_bits, t_bits, mesh=512):
	"""Upper end psurv512_hi of psurv_iv: outward-rounded survival probability used for the boot survivor counts (mesh 512)."""
	return psurv_iv(m_bits, b_bits, t_bits, mesh)[1]
ORDER_BASIS_MAT = [[1, 0, 1, -1, -3, -3], [0, 1, -1, 0, -1, -1], [0, 0, -1, 1, 1, 3], [0, 0, -1, -1, 0, 2], [0, 0, 1, 0, 1, -1], [0, 0, 0, 1, 1, 2]]

def gate_norm_bits():
	"""log2 bound on the post-norm gate for g (ng_hi): 6*(log2 of the L2 structure-constant norm + log2((U_BN254+1)*P+2)*2^256+2^320) + log2 of the L1 norm), from the 6-dim order structure constants over Z[1/3]."""
	from fractions import Fraction as Frac
	basis_frac = [[Frac(k, 3) for k in i] for i in ledger.ZK_NUM]

	def mul_mod_poly(pa, pb):
		"""Multiplies two length-6 polynomials (Fractions) and reduces modulo the defining polynomial H_COEFFS, returning 6 coefficients."""
		prod = [Frac(0)] * 11
		for i in range(6):
			for j in range(6):
				prod[i + j] += pa[i] * pb[j]
		for deg in range(10, 5, -1):
			lead = prod[deg]
			if lead:
				for j in range(6):
					prod[deg - 6 + j] -= lead * ledger.H_COEFFS[j]
				prod[deg] = Frac(0)
		return prod[:6]
	to_order_basis = lambda vec: [int(sum((ORDER_BASIS_MAT[row][i] * (3 * vec[i]) for i in range(6)))) // 3 for row in range(6)]
	struct_const = [[to_order_basis(mul_mod_poly(basis_frac[j], basis_frac[l])) for l in range(6)] for j in range(6)]
	l1_bound = max((sum((abs(struct_const[i][j][col]) for i in range(6) for j in range(6))) for col in range(6)))
	l2_bound = math.sqrt(max((sum((sum((abs(struct_const[i][col][j]) for i in range(6))) ** 2 for j in range(6))) for col in range(6))))
	w_vec = to_order_basis([Frac(m) for m in ledger.W_COEFFS])
	p_bound = max((sum((abs(sum((w_vec[i] * struct_const[i][j][col] for i in range(6)))) for j in range(6))) for col in range(6)))
	return 6.0 * (log2(l2_bound) + log2(((ledger.U_BN254 + 1) * p_bound + 2.0) * 2.0 ** 256 + 2.0 ** 320) + log2(l1_bound))

def decode_blob(name, raw):
	"""Decodes a base85+lzma blob: JSON header, then either the s16 vectors (boot_s16.b85) or the boot records (seed0, n, rec list with a0/a1 offsets, prefix-summed lists, 16-bit values, xy)."""
	header_json, sep, payload = lzma.decompress(base64.b85decode(raw)).partition(b'\n')
	hdr = json.loads(header_json)
	n_rec = hdr['n']
	counts = payload[:n_rec]
	total = sum(counts)
	if name == 'boot_s16.b85':
		val_bytes = payload[n_rec:n_rec + 2 * total]
		pos = 0
		s16 = []
		for cnt in counts:
			s16.append([int.from_bytes(val_bytes[2 * (pos + i):2 * (pos + i) + 2], 'little') + hdr['v0'] for i in range(cnt)])
			pos += cnt
		return {'s16': s16}
	a0_bytes = payload[n_rec:2 * n_rec]
	a1_bytes = payload[2 * n_rec:3 * n_rec]
	delta_bytes = payload[3 * n_rec:3 * n_rec + total]
	val_bytes = payload[3 * n_rec + total:3 * n_rec + 3 * total]
	pos = 0
	recs = []
	for i in range(n_rec):
		cnt = counts[i]
		acc = 0
		cum = []
		for dlt in delta_bytes[pos:pos + cnt]:
			acc += dlt
			cum.append(acc)
		recs.append([a0_bytes[i] + hdr['a0'], a1_bytes[i] + hdr['a1'], cum, [int.from_bytes(val_bytes[2 * (pos + j):2 * (pos + j) + 2], 'little') + hdr['v0'] for j in range(cnt)], hdr['xy'][i]])
		pos += cnt
	return {'seed0': hdr['seed0'], 'n': n_rec, 'rec': recs}

def read_blob(name):
	"""Reads the named data file next to this module and decodes it with decode_blob."""
	return decode_blob(name, data_member(name))
_BOOT_CACHE = [None]

def load():
	"""Loads and caches the boot data (boot_dp.b85 records with the boot_s16.b85 vectors appended to each record)."""
	if _BOOT_CACHE[0] is None:
		boot = read_blob('boot_dp.b85')
		s16 = read_blob('boot_s16.b85')['s16']
		assert len(s16) == len(boot['rec']) == boot['n']
		for rec, s16_row in zip(boot['rec'], s16):
			assert len(s16_row) == len(rec[2]) == len(rec[3])
			rec.append(s16_row)
		_BOOT_CACHE[0] = boot
	return _BOOT_CACHE[0]
LN2 = math.log(2.0)
LOG2_3 = log2(3.0)
U64_MASK = (1 << 64) - 1
_EW_CACHE = {}

def get_ret2d_exact_w(pmin=24, B=61.5, odd=2, scale=0.35, bstep=0.5, max_bits=488):
	"""Builds the exact 2D (bit-bin, integer weight) score retention tables for the rg and sf ensembles (bstep-wide bins, weight scale) and returns a dict of closures get_rg_wt/get_sf_wt/get_rg_bin/get_sf_bin/get_sf_nonprim/segs plus the 1D retention objects and padding; results cached by parameters."""
	cache_key = (pmin, B, odd, scale, bstep, max_bits)
	if cache_key in _EW_CACHE:
		return _EW_CACHE[cache_key]
	max_nbits = max_bits
	n_bins = ceil(max_nbits / bstep)
	w_max = ceil(max((int(floor(scale * (pmin + k * 0.01) + 0.5)) / (pmin + k * 0.01) for k in range(int((B - pmin) * 100) + 1))) * (max_nbits + 2)) + 2
	ret_rg = ledger.Retention(B, B, prime_min=1 << pmin, explicit_bits=14, step=bstep, max_bits=max_nbits, tilt=0.04, odd=odd)
	ret_sf = ledger.Retention(float(max_nbits), B, prime_min=1 << pmin, explicit_bits=14, step=bstep, max_bits=max_nbits + 1, tilt=0.005, odd=odd)

	def build_table(tilt, signed):
		"""Builds the (bin x weight) probability table ar for tilt tv by dynamic programming over prime-size segments (signed prime-power terms if sf), returning (table, total mass Y)."""
		coef = [{} for _ in range(n_bins + 1)]
		mass = 0.0
		z_breaks = sorted(set([float(pmin), float(B)] + [(k - 0.5) / scale for k in range(int(floor(scale * pmin + 0.5)), int(ceil(scale * B + 0.5)) + 2) if pmin < (k - 0.5) / scale < B]))
		for lo_edge, hi_edge in zip(z_breaks[:-1], z_breaks[1:]):
			weight = int(floor(scale * 0.5 * (lo_edge + hi_edge) + 0.5))
			n_steps = max(4, int(ceil((hi_edge - lo_edge) / 0.05)))
			step = (hi_edge - lo_edge) / n_steps
			for k in range(n_steps):
				prime_bits = lo_edge + (k + 0.5) * step
				bin_idx = round(prime_bits / bstep)
				if bin_idx > n_bins:
					continue
				term = exp(tilt * bin_idx * bstep) * step / prime_bits
				mass += term
				coef[bin_idx][weight] = coef[bin_idx].get(weight, 0.0) + term
				for mult in range(2, 5):
					bin_m = mult * bin_idx
					if bin_m > n_bins:
						break
					term_m = exp(mult * tilt * bin_idx * bstep - (mult - 1) * LN2 * prime_bits) * step / (mult * prime_bits)
					if term_m <= 1e-25:
						break
					if signed:
						sign = -1.0 if mult % 2 == 0 else 1.0
						mass += sign * term_m
						w_capped = min(w_max, mult * weight)
						coef[bin_m][w_capped] = coef[bin_m].get(w_capped, 0.0) + sign * term_m
					else:
						mass += term_m
						for u_idx in range(1, mult + 1):
							w_capped = min(w_max, u_idx * weight)
							coef[bin_m][w_capped] = coef[bin_m].get(w_capped, 0.0) + math.comb(mult, u_idx) * (1.0 if u_idx % 2 == 1 else -1.0) * term_m
		bin_terms = [(k, tuple(((wt, k * cf) for wt, cf in coef[k].items()))) for k in range(1, n_bins + 1) if coef[k]]
		table = [[0.0] * (w_max + 1) for _ in range(n_bins + 1)]
		table[0][0] = exp(-mass)
		wrange = [(0, 0)] + [(w_max + 1, -1)] * n_bins
		for t_bin in range(bin_terms[0][0], n_bins + 1):
			row = table[t_bin]
			inv_t = 1.0 / t_bin
			w_lo, w_hi = (w_max + 1, -1)
			for v_bin, items in bin_terms:
				if v_bin > t_bin:
					break
				prev_row = table[t_bin - v_bin]
				p_lo, p_hi = wrange[t_bin - v_bin]
				if p_lo > p_hi:
					continue
				for dweight, coef_x in items:
					end_w = p_hi if p_hi + dweight <= w_max else w_max - dweight
					if p_lo <= end_w:
						slice_lo = p_lo + dweight
						lo_edge = end_w + 1 + dweight
						row[slice_lo:lo_edge] = map(operator.add, row[slice_lo:lo_edge], map(operator.mul, prev_row[p_lo:end_w + 1], itertools.repeat(coef_x)))
						if p_lo + dweight < w_lo:
							w_lo = p_lo + dweight
						if end_w + dweight > w_hi:
							w_hi = end_w + dweight
					if p_hi + dweight > w_max:
						tail = sum(prev_row[max(p_lo, w_max + 1 - dweight):p_hi + 1])
						if tail:
							row[w_max] += coef_x * tail
							w_lo = min(w_lo, w_max)
							w_hi = w_max
			if w_lo <= w_hi:
				for w_idx in range(w_lo, w_hi + 1):
					row[w_idx] *= inv_t
				while w_lo <= w_hi and abs(row[w_lo]) < 1e-26:
					w_lo += 1
				while w_hi >= w_lo and abs(row[w_hi]) < 1e-26:
					w_hi -= 1
				wrange[t_bin] = (w_lo, w_hi)
		return (table, mass)
	tab_rg, mass_rg = build_table(0.04, True)
	tab_sf, mass_sf = build_table(0.005, False)
	norm_rg = exp(mass_rg - ret_rg.normalizers['sieve_geo'])
	rg_small = ret_rg.co('small')
	sf_small = ret_sf.co('small')
	sf_large = ret_sf.co('large_geo')
	sf_conv = [0.0] * (n_bins + 1)
	sf_small_top = n_bins
	while sf_small_top > 0 and sf_small[sf_small_top] < 1e-22:
		sf_small_top -= 1
	for idx_l, val_l in enumerate(sf_large):
		if val_l > 1e-22:
			for idx_s in range(min(n_bins - idx_l, sf_small_top) + 1):
				sf_conv[idx_l + idx_s] += val_l * sf_small[idx_s]
	def suffix_sums(tab):
		"""out[b][w] = tab[b][w] + ... + tab[b][w_max] (reverse running sum, written back at every w; out[b][w_max + 1] = 0)."""
		out = []
		for bin_i in range(n_bins + 1):
			col = [0.0] * (w_max + 2)
			acc = 0.0
			for w_i in range(w_max, -1, -1):
				acc += tab[bin_i][w_i]
				col[w_i] = acc
			out.append(col)
		return out
	suffix_rg = suffix_sums(tab_rg)
	suffix_sf = suffix_sums(tab_sf)
	den_rg, den_sf = (ret_rg.denominator, ret_sf.denominator)
	rg_cache, sf_cache, sf_cap_cache, sf_exact_cache = ({}, {}, {}, {})
	bin_top, bin_min, bin_min_np, pad = (round((max_nbits - 4) / bstep), round(10 / bstep), round(20 / bstep), 0.02 + 0.5 * bstep)

	def get_rg_wt(bin_idx, thresh):
		"""Retention for the rg ensemble at bin ki and weight threshold th (clipped to [0,1], cached)."""
		if thresh <= 0:
			return 1.0
		if thresh > w_max:
			return 0.0
		val = rg_cache.get((bin_idx, thresh))
		if val is not None:
			return val
		total = 0.0
		for small_bin in range(bin_idx + 1):
			coef = rg_small[small_bin]
			if coef > 1e-22:
				total += coef * suffix_rg[bin_idx - small_bin][thresh]
		val = max(0.0, min(1.0, total * norm_rg / den_rg[bin_idx]))
		rg_cache[bin_idx, thresh] = val
		return val

	def get_sf_wt(bin_idx, thresh):
		"""Retention for the sf ensemble at bin ki and weight threshold th: returns (value, value capped by the exact 0-weight retention), cached."""
		if thresh <= 0:
			if bin_idx not in sf_exact_cache:
				sf_exact_cache[bin_idx] = ret_sf.two(bin_idx, bin_idx, 0, None, False) / den_sf[bin_idx]
			return (1.0, sf_exact_cache[bin_idx])
		if thresh > w_max:
			return (0.0, 0.0)
		cached = sf_cache.get((bin_idx, thresh))
		if cached is not None:
			return (cached, sf_cap_cache[bin_idx, thresh])
		if bin_idx not in sf_exact_cache:
			sf_exact_cache[bin_idx] = ret_sf.two(bin_idx, bin_idx, 0, None, False) / den_sf[bin_idx]
		total = 0.0
		for conv_bin in range(bin_idx + 1):
			conv_val = sf_conv[conv_bin]
			if conv_val > 1e-22:
				total += conv_val * suffix_sf[bin_idx - conv_bin][thresh]
		lo_val = total / den_sf[bin_idx]
		capped = sf_exact_cache[bin_idx] if sf_exact_cache[bin_idx] < lo_val else lo_val
		sf_cache[bin_idx, thresh] = lo_val
		sf_cap_cache[bin_idx, thresh] = capped
		return (lo_val, capped)

	def segs(t_bits, offset, half_width, err_bits=0.02):
		"""Splits the target window [T0-hw-eb, T0+hw+eb] (bits, shifted by sl) into at most two segments with constant integer weight threshold."""
		lo, hi = (t_bits - half_width - err_bits, t_bits + half_width + err_bits)
		th_lo, th_hi = (int(floor(scale * (lo - offset) + 0.5)), int(floor(scale * (hi - offset) + 0.5)))
		if th_lo == th_hi:
			return ((lo, hi, th_lo),)
		split = offset + (th_lo + 0.5) / scale
		return ((lo, split, th_lo), (split, hi, th_hi))

	def get_rg_bin(t_bits, offset, l0_bits, half_width=0.25, err_bits=0.02):
		"""Worst-case (minimum) rg retention over the bins and weight segments covering target T0 with half-width hw and error budget eb."""
		pad_bits = err_bits + 0.5 * bstep
		worst = 1.0
		for seg_lo, seg_hi, thresh in segs(t_bits, offset, half_width, err_bits):
			for bin_idx in range(min(bin_top, max(bin_min, int(floor((seg_lo - pad_bits - l0_bits) / bstep)))), min(bin_top, max(bin_min, int(ceil((seg_hi + pad_bits - l0_bits) / bstep)))) + 1):
				worst = min(worst, get_rg_wt(bin_idx, thresh))
		return worst

	def get_sf_bin(t_bits, offset, l0_bits, half_width=0.25, err_bits=0.02):
		"""Worst-case (maximum) sf retention and capped sf retention over the bins and weight segments covering target T0."""
		pad_bits = err_bits + 0.5 * bstep
		worst_val = worst_cap = 0.0
		for seg_lo, seg_hi, thresh in segs(t_bits, offset, half_width, err_bits):
			for bin_idx in range(min(bin_top, max(bin_min, int(floor((seg_lo - pad_bits - l0_bits) / bstep)))), min(bin_top, max(bin_min, int(ceil((seg_hi + pad_bits - l0_bits) / bstep)))) + 1):
				val, cap = get_sf_wt(bin_idx, thresh)
				worst_val = max(worst_val, val)
				worst_cap = max(worst_cap, cap)
		return (worst_val, worst_cap)

	def get_sf_nonprim(e_bits, offset, half_width=0.25, err_bits=0.02):
		"""Maximum sf retention over the non-primitive bins around E0 (bits) for the weight threshold implied by shift sl."""
		pad_bits = err_bits + 0.5 * bstep
		th_np = int(floor(scale * (e_bits - half_width - err_bits - (offset + 1.0)) + 0.5))
		return max((get_sf_wt(bin_idx, th_np)[0] for bin_idx in range(min(bin_top, max(bin_min_np, int(floor((e_bits - half_width - pad_bits) / bstep)))), min(bin_top, max(bin_min_np, int(ceil((e_bits + half_width + pad_bits + 1.0) / bstep)))) + 1)))
	bin_350 = min(n_bins, round(350 / bstep))
	result = dict(tab_sf=tab_sf, suffix_sf=suffix_sf, get_rg_wt=get_rg_wt, get_sf_wt=get_sf_wt, get_rg_bin=get_rg_bin, get_sf_bin=get_sf_bin, get_sf_nonprim=get_sf_nonprim, segs=segs, ret_1d_rg=ret_rg, ret_1d_sf=ret_sf, scale=scale, bstep=bstep, W_MAX=w_max, pad=pad, sv_rg_sum_350=sum(tab_rg[bin_350]), sv_rg_ref_350=ret_rg.co('sieve_sf')[bin_350], sv_sf_sum_350=sum(tab_sf[bin_350]), sv_sf_ref_350=ret_sf.co('sieve_geo')[bin_350])
	_EW_CACHE[cache_key] = result
	return result
_EXACT_23_CACHE = None

def get_exact_23_classes():
	"""Builds the exact 2-adic x 3-adic class distribution (truncated at 12) as tuples (probability, f bits, g bits), merging classes below 1e-5 probability into a zero class; returns classes, unique values, sparse index form, exact and truncated expected bits; cached."""
	global _EXACT_23_CACHE
	if _EXACT_23_CACHE is not None:
		return _EXACT_23_CACHE
	max_exp = 6
	coef_dist = {(0, 0): Fraction(1, 2)}
	rest = Fraction(1, 2)
	for exp3 in range(1, max_exp):
		pr = Fraction(1, 3 ** exp3)
		coef_dist[2, exp3] = pr
		rest -= pr
	coef_dist[2, max_exp] = rest
	assert sum(coef_dist.values()) == 1

	def convolve(dist1, dist2):
		"""Convolves two discrete distributions over pairs of integer exponents (adds exponents, multiplies exact Fraction probabilities)."""
		out = {}
		for (a1, b1), p1 in dist1.items():
			for (a2, b2), p2 in dist2.items():
				key = (a1 + a2, b1 + b2)
				out[key] = out.get(key, Fraction(0)) + p1 * p2
		return out
	dist3 = convolve(convolve(coef_dist, coef_dist), coef_dist)
	dist_extra = {(0, 0): Fraction(27, 28), (6, 0): Fraction(1, 28)}
	joint = convolve(dist3, dist_extra)
	assert sum(joint.values()) == 1
	joint_trunc = {}
	for (f_exp3, g_exp3), p_class in joint.items():
		exp3 = (min(f_exp3, 12), min(g_exp3, 12))
		joint_trunc[exp3] = joint_trunc.get(exp3, Fraction(0)) + p_class
	cases = ((Fraction(7, 9), 0, 0), (Fraction(1, 9), 6, 0), (Fraction(7, 72), 0, 6), (Fraction(1, 72), 0, 9))
	ex_f_c0, ex_g_c0 = (Fraction(2, 3), Fraction(17, 24))
	ex_f_c3, ex_g_c3 = (Fraction(45, 14), Fraction(9, 4))
	ex_f_bits = float(ex_f_c0) + float(ex_f_c3) * LOG2_3
	ex_g_bits = float(ex_g_c0) + float(ex_g_c3) * LOG2_3
	classes = []
	p_small = 0.0
	p_total = Fraction(0)
	trunc_f = 0.0
	trunc_g = 0.0
	for p_case, f_off, g_off in cases:
		for (f_exp3, g_exp3), p_pair in sorted(joint_trunc.items()):
			p_class = p_case * p_pair
			p_total += p_class
			p_float = float(p_class)
			if f_off == 0 and g_off == 0 and (f_exp3 == 0) and (g_exp3 == 0) or p_float < 1e-05:
				p_small += p_float
			else:
				f_bits = f_off + f_exp3 * LOG2_3
				g_bits = g_off + g_exp3 * LOG2_3
				trunc_f += p_float * f_bits
				trunc_g += p_float * g_bits
				classes.append((p_float, f_bits, g_bits))
	classes.insert(0, (p_small, 0.0, 0.0))
	u_vf = sorted({c[1] for c in classes})
	u_vg = sorted({c[2] for c in classes})
	idx_f = {val: pos for pos, val in enumerate(u_vf)}
	idx_g = {val: pos for pos, val in enumerate(u_vg)}
	sparse_fg = tuple(((cls, idx_f[i_f], idx_g[i_g]) for cls, i_f, i_g in classes))
	assert p_total == 1
	assert trunc_f <= ex_f_bits + 1e-12 and trunc_g <= ex_g_bits + 1e-12
	_EXACT_23_CACHE = dict(classes=tuple(classes), u_vf=tuple(u_vf), u_vg=tuple(u_vg), sparse_fg=sparse_fg, ex_f_bits=ex_f_bits, ex_g_bits=ex_g_bits, trunc_f_bits=trunc_f, trunc_g_bits=trunc_g, n_classes=len(classes))
	return _EXACT_23_CACHE

def split_ntt3_parts(n_inputs, log_f, log_g):
	"""Instruction-count (Ir) cost and log2 RAM of the deterministic Kronecker-NTT3 split for the f and g sides over n_inputs inputs with chunk size 2^46; returns per-side costs, total_ir and ram_log2."""
	chunk = float(1 << 46)
	n_chunks = ceil(n_inputs / chunk)
	out = {}
	total_ir = 0.0
	ram_max = 0.0
	for side, kh_cap, log_size, limb_bits, n_coef in (('f', ledger.KH_F_CAP, log_f, 448, 7), ('g', ledger.KH_G_CAP, log_g, 512, 8)):
		pbits_val = ledger.pbits(0, log_size, kh_cap)
		n_limbs = ceil(pbits_val / 64.0)
		err_bound = 1.25506 * 2.0 ** (0.5 * log_size) / (0.5 * log_size * LN2) + kh_cap * 1.25506 * 2.0 ** log_size / (log_size * LN2)
		err_bits = ceil(log2(err_bound))
		n_groups = limb_bits // 24
		ntt_len = (n_coef + n_groups) * chunk
		ntt_log = ceil(log2(ntt_len))
		cost_fwd = 3.0 * (ledger.ntt3_F(n_limbs) + ledger.ntt3_F(ntt_len))
		cost_pointwise = ntt_log * (ledger.ntt3_F(ntt_len) + ledger.mul2_F(ntt_len) + 16.0 * ntt_len)
		cost_eval = n_groups * chunk * (2.0 * (2.0 * limb_bits * (12.0 * n_coef + 16.0)) + 20000.0)
		cost_misc = n_groups * chunk * 100.0
		cost_prep = err_bits * (ledger.ntt3_F(n_limbs) + 16.0 * n_limbs)
		cost_io = n_inputs * 600000.0
		cost_copy = n_inputs * 35.0 * 2.0 ** 19
		cost_side = n_chunks * err_bits * (cost_fwd + cost_pointwise + cost_eval + cost_misc) + cost_prep + cost_io + cost_copy
		out[side] = cost_side
		total_ir += cost_side
		len_log = max(2, ceil(log2(n_limbs)))
		pow2_len = float(1 << len_log)
		tq_len = 3.0 * float(1 << len_log - 2)
		ntt_size = tq_len if len_log >= 3 and tq_len >= n_limbs else pow2_len
		ram_max = max(ram_max, 28.0 * ntt_size + 24.0 * n_limbs + 32.0 * ntt_len + 8.0 * chunk)
	out['total_ir'] = total_ir
	out['ram_log2'] = log2(ram_max)
	return out

def b1_delta_save_per_cell(raw_mult, p_min=24.0, p_hi=29.5):
	"""Expected Ir saving per cell from the B1 hit-rate model: integrates over prime sizes in [p_min, p_hi] bits the amount by which the modelled row cost falls below C_HIT_LO, scaled by _WKF * B1_PREF_COV * raw_mult."""
	p_lo = p_min
	binom_w = [math.comb(3, m) * (2.0 / 9.0) ** m * (2.0 / 3.0) ** (3 - m) / (512.0 / 729.0) for m in range(4)]
	saved = 0.0
	n_steps = int(round((p_hi - p_lo) * 4))
	step = (p_hi - p_lo) / n_steps
	for i in range(n_steps):
		p_mid = p_lo + (i + 0.5) * step
		p_edge = 2.0 ** (p_mid + 0.5 * step)
		exp_hits = sum((binom_w[j] * exp(-2.0 ** 32 * (2.0 / 3.0) ** j / p_edge) for j in range(4)))
		cost_row = 2.48 + 80.0 * exp_hits
		if cost_row < ledger.C_HIT_LO:
			saved += (ledger.C_HIT_LO - cost_row) * log((p_mid + 0.5 * step) / (p_mid - 0.5 * step))
	return ledger._WKF * ledger.B1_PREF_COV * raw_mult * saved
