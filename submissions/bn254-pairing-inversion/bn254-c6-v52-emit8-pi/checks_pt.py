import checks_algebra
import checks_descent
import ledger
import checks_lattice as checks_lattice
import checks_pt_aux as checks_pt_aux
import ledger_tables
'---- from pt_verify ----'
B_ = 'rows_skip'
A_ = 'C2'
h = enumerate
import random, re, time
from fractions import Fraction as Fr
from math import isqrt, log2
M = (1 << 64) - 1
j = (1 << 32) - 1
Q32 = 1 << 32
V = dict(CW=24, PB=28, CW3=22, EB=26)
PT_D1 = 39 * (1 << 64) // 10 ** 6 + 1
PT_GATES = (25, 35, 50)
PT_G = 1

def pt_cert(d, lam, T, gate=None, geo=None, isq=isqrt):
	Q = isq
	L = gate
	M = geo or V
	Z, o, R, p = (M['CW'], M['PB'], M['CW3'], M['EB'])
	L = L if L is not None else PT_GATES[PT_G] * (1 << 64) // 10000
	a = lambda n: Q(n - 1) + 1
	I = lambda a, b: -(-a // b)
	b = (1 << 64) - 1
	U = 1 << 32
	C = 12
	W = [min(b, (d[aa + 1] << 64) // (d[aa] * T)) for aa in range(C)]
	q = [((d[ab] * T << 38) + d[ab + 1] - 1) // d[ab + 1] for ab in range(C)]
	X = [0] * C
	for A in range(C - 1, -1, -1):
		X[A] = Q((d[A] * T + d[A + 1] - 1) // d[A + 1]) + 1 + sum(((A + 1) // 2 for A in X[A + 1:]))
	J = [sum(X[ac + 1:]) + 1 for ac in range(C)]
	c = lambda k, D: (max(D - J[k], 0) >> 13) ** 2 * W[k] >> 64
	Y = dict(C1=all((2 * abs(lam[A][C]) <= d[C + 1] for A in range(C) for C in range(A))), C2=all((1 << 39 <= W[A] < b and 0 < d[A + 1] < d[A] * T for A in range(3))), C3=c(1, 120 * U + 1) > 1 << 38 and c(2, 120 * U + 1) > 1 << 38)
	K = [0] * C
	e = 0
	for A in range(C - 1, 0, -1):
		K[A] = I(J[A] + Q((q[A] >> 26) + 1 << 52) + 1 + (1 << 25), U) + e
		e += K[A] + 1 >> 1
	f = sum(K[3:])
	g = f + K[2]
	r = g + K[1]
	h = (1 << Z) - 1 + g
	i = (1 << Z) - 1 + J[0] + r
	D = [ad + 1 for ad in W[:3]]
	F = [a(ae) for ae in D]
	j = I(D[1] * h * h + D[0] * i * i, 1 << 64)
	k = a(j)
	O = 8192 + J[1]
	l = (1 << 27) + 2 * O * F[1] + (2 * O * F[1] >> 30) + I(D[1] * O * O, 1 << 64) + 4 + (D[0] >> 12) + (D[0] >> 37) + 2 * F[0] + (2 * F[0] >> 12) + 5
	s = l + j + (k << 33) + I(k * l, 1 << 32) + 1
	t = ((1 << p) + (1 << o) << 26) + (F[2] << R + 1) + (F[2] >> 38 - R) + (D[2] >> 64 - 2 * R) + (1 << 26) + 3
	u = I(2 * (8192 + J[2] + f) * F[2] * 1003, 1000) + (1 << 27) + 2
	m = PT_D1 + u + t + s
	Y['gate'] = m <= L
	return (all(Y.values()), (m, 1 << 64), Y)
CERT = []

def CC(orbs, gates=PT_GATES):
	A = gates
	M = ledger.OP['p_lat']
	B = []
	N = {}
	D = dict(C1=0, C2=0, C3=0)
	G = {aa: 0 for aa in A}
	del CERT[:]
	for U, d, V, X, Y in orbs:
		Z, (J, e), F = pt_cert(V, X, Y, gate=1 << 64)
		B.append(J)
		CERT.append((Z, J))
		for O in D:
			D[O] += not F[O]
		b = int((log2(U) - M) // 1.5)
		Q = N.setdefault(b, [0] * (1 + len(A)))
		Q[0] += 1
		for c, R in h(A):
			T = not (F['C1'] and F[A_] and F['C3']) or J > R * (1 << 64) // 10000
			G[R] += T
			Q[1 + c] += T
	L = lambda e: round(e * 100 / (1 << 64), 5)
	return dict(n=len(B), eps_min_pct=L(min(B)), eps_mean_pct=L(sum(B) // len(B)), eps_max_pct=L(max(B)), fallbacks_at_gate_pct={ab / 100: G[ab] for ab in A}, gate_pct=A[PT_G] / 100, failed_checks=D, bands_1p5bit=[(M + 1.5 * ad, ac[0], ac[1:]) for ad, ac in sorted(N.items())], ok=D['C1'] + D[A_] + D['C3'] == 0 and G[A[PT_G]] == 0)

def pt_orb(o, full=1):
	O, G, C, N, I = o
	D = 12
	A = dict(p=O, B=G, d=C, lam=N, T=I)
	A['MU'] = [[(N[aa][ai] << 32) // C[ai + 1] if aa > ai else 0 for ai in range(D)] for aa in range(D)]
	A['EK'] = [min(M, (C[ab + 1] << 64) // (C[ab] * I)) for ab in range(D)]
	A['GW'] = [((C[ac] * I << 38) + C[ac + 1] - 1) // C[ac + 1] for ac in range(D)]
	J = [0] * D
	for F in range(D - 1, -1, -1):
		J[F] = isqrt((C[F] * I + C[F + 1] - 1) // C[F + 1]) + 1 + sum(((A + 1) // 2 for A in J[F + 1:]))
	A['GX'] = [sum(J[ad + 1:]) + 1 for ad in range(D)]
	A['c3'] = {}
	A['c4'] = {}
	A['c5'] = {}
	if not full:
		return A
	A['DA'] = [16 * checks_lattice._mr_da(G[ae][:6]) & M for ae in range(D)]
	A['DB'] = [sum((G[af][6 + A] * checks_lattice.WB_MR[A] for A in range(6))) & M for af in range(D)]
	A['A0'] = BT + 16 * checks_lattice.A_OFF_MR & M
	A['B0'] = checks_lattice.B_OFF_MR & M
	A['AE'] = [checks_lattice._st_f3(G[ag]) for ag in range(D)]
	K = checks_lattice._add_st_f3
	L = A['AE'][0]
	P = K(L, L)
	A['BMS'] = [(1 if checks_lattice._bad_st_f3(ah) else 0) | (2 if checks_lattice._bad_st_f3(K(ah, L)) else 0) | (4 if checks_lattice._bad_st_f3(K(ah, P)) else 0) for ah in range(729)]
	return A

def BN(O, k, D):
	return (max(D - O['GX'][k], 0) >> 13) ** 2 * O['EK'][k] >> 64

def BO(M):
	return isqrt(M << 52) + 1

def pt_geo(O, f1, bp, mut=0):
	C = mut
	F = ('g', f1, bp, C)
	if F in O['c3']:
		return O['c3'][F]
	G, H = (V['CW'], V['PB'])
	R = 1 << 38 - H
	T = ((bp + 1 << H) - 1 if C != 2 else bp << H) if bp < R - 1 else 1 << 38
	I = f1 << G
	L = I if C == 1 else (f1 + 1 << G) - 1
	M = O['GX'][0]
	U = O['GW'][0]
	N = O['MU'][1][0]
	A = []
	for D in (-1, 1):
		J = []
		for E in range(0 if D < 0 else 1, -121 if D < 0 else 121, D):
			K = E << 32
			W = 0 if I <= K <= L else min(abs(I - K), abs(L - K))
			P = T - BN(O, 1, W)
			if P < 0:
				break
			Q = BO((P * U >> 64) + 1)
			J.append((E, -N * E - M - Q + Q32 - 1, -N * E + M + Q - 1 + (0 if C == 1 else 1 << G)))
		A = J[::-1] + A if D < 0 else A + J
	O['c3'][F] = A
	return A

def pt_rows(O, f1, f0, bp, mut=0):
	B = (f1, f0, bp, mut)
	if B in O['c3']:
		return O['c3'][B]
	C = V['CW']
	A = [(aa, ab + (f0 << C) >> 32, ac + (f0 << C) >> 32) for aa, ab, ac in pt_geo(O, f1, bp, mut)]
	A = [ad for ad in A if ad[1] <= ad[2]]
	O['c3'][B] = A
	return A

def pt_e3(O, cell, b3, mut=0):
	E = cell
	F = (E, b3, mut)
	if F in O['c4']:
		return O['c4'][F]
	J, K, L = (V['CW3'], V['EB'], V['PB'])
	X = 1 << 38 - L
	M = E << J
	Q = (E + 1 << J) - 1
	R = (b3 + 1 << K) - 1 if b3 < 1 << 38 - K else 1 << 38
	A = []
	for D in (-1, 1):
		H = []
		for T in range(0 if D < 0 else 1, -121 if D < 0 else 121, D):
			I = T << 32
			Y = 0 if M <= I <= Q else min(abs(M - I), abs(Q - I))
			U = BN(O, 2, Y)
			if U > R:
				break
			H.append((T, max(min(R - U >> L, X - 1) - (mut == 3), 0)))
		A = H[::-1] + A if D < 0 else A + H
	assert all((A[B][0] + 1 == A[B + 1][0] for B in range(len(A) - 1)))
	W = (A[0][0], [aa for ab, aa in A]) if A else None
	O['c4'][F] = W
	return W

def pt_node_data(O, x, rem3):
	C = O['MU']
	A = lambda k: -sum((C[A][k] * x[A] for A in range(k + 1, 12)))
	return dict(x=list(x), C2=A(2), c1b=A(1), c0b=A(0), rem3=rem3)

def pt_cands(O, nd, mut=0):
	B = mut
	A, H, Q = (V['CW'], V['CW3'], V['EB'])
	C = O['MU']
	I = nd[A_]
	R = I >> 32
	D = pt_e3(O, I >> H & (1 << 32 - H) - 1, nd['rem3'] >> Q, B == 3 and 3)
	E = []
	S = B if B < 3 else 0
	if D is None:
		return E
	for T, J in h(D[1]):
		F = R + D[0] + T
		K = nd['c1b'] - C[2][1] * F
		U = nd['c0b'] - C[2][0] * F
		L = K >> 32
		M = U - C[1][0] * L
		N = K >> A & (1 << 32 - A) - 1
		P = M >> A & (1 << 32 - A) - 1
		E.append((F, (N, P, J), M >> 32, L, pt_rows(O, N, P, J, S)))
	return E

def D4(O, nd, mut=0):
	A = set()
	for C, K, D, E, F in pt_cands(O, nd, mut):
		for G, H, I in F:
			for J in range(H, I + 1):
				A.add((C, E + G, D + J))
	return A

def pt_ball(O, x, e=0):
	D, A, V = (O['d'], O['lam'], O['T'])
	E, F, C = (D[1], D[2], D[3])
	W = sum((Fr((D[C + 1] * x[C] + sum((A[B][C] * x[B] for B in range(C + 1, 12)))) ** 2, D[C] * D[C + 1]) for C in range(3, 12)))
	Y = E * F * C
	G = (Fr(V) * (1 + Fr(e, 1 << 64)) - W) * Y // 1
	J = set()
	if G < 0:
		return J
	G = int(G)
	L = sum((A[B][2] * x[B] for B in range(3, 12)))
	Q = isqrt(G // E)
	for I in range(-((L + Q) // C), (Q - L) // C + 1):
		M = G - (C * I + L) ** 2 * E
		if M < 0:
			continue
		N = A[2][1] * I + sum((A[B][1] * x[B] for B in range(3, 12)))
		R = isqrt(M // C)
		for P in range(-((N + R) // F), (R - N) // F + 1):
			S = M - (F * P + N) ** 2 * C
			if S < 0:
				continue
			T = A[1][0] * P + A[2][0] * I + sum((A[B][0] * x[B] for B in range(3, 12)))
			U = isqrt(S // (F * C))
			for Z in range(-((T + U) // E), (U - T) // E + 1):
				J.add((I, P, Z))
	return J

def CD(O, x, t):
	C, F = (O['d'], O['lam'])
	D = [t[2], t[1], t[0]] + list(x[3:])
	E = 0
	for A in range(12):
		E += Fr((C[A + 1] * D[A] + sum((F[B][A] * D[B] for B in range(A + 1, 12)))) ** 2, C[A] * C[A + 1])
	return E / O['T']

def pt_ch(O, x, k, rem):
	D = rem
	A, R, G = (O['d'], O['lam'], O['T'])
	S, T, I = (O['MU'], O['GW'], O['GX'])
	E = []
	if A[k + 1] >= G * A[k]:
		J = sum((R[A][k] * x[A] for A in range(k + 1, 12)))
		K = -J // A[k + 1]
		L = G * A[k] * A[k + 1]
		M = D * L
		for C in range(K - 1, K + 3):
			N = (1 << 38) * (A[k + 1] * C + J) ** 2
			if N <= M:
				E.append((C, -((N - M) // L)))
	else:
		F = -sum((S[A][k] * x[A] for A in range(k + 1, 12)))
		P = BO((D * T[k] >> 64) + 1)
		for C in range(F - I[k] - P + Q32 - 1 >> 32, (F + I[k] + P >> 32) + 1):
			Q = BN(O, k, abs((C << 32) - F))
			if Q <= D:
				E.append((C, D - Q))
	return E

def CE(O, n, seed, tries=300):
	J = random.Random(seed)
	D = []
	G = set()
	for L in range(tries):
		A = [0] * 12
		E = 1 << 38
		H = 1
		for I in range(11, 2, -1):
			F = pt_ch(O, A, I, E)
			if not F:
				H = 0
				break
			K, E = J.choices(F, [aa + 1 for ab, aa in F])[0]
			A[I] = K
		if H and tuple(A) not in G:
			G.add(tuple(A))
			D.append(pt_node_data(O, A, E))
			if len(D) >= n:
				break
	return D

def BP(r):
	A = r['rows_exec'] / max(r['rows_P'], 1)
	B = r['cands'] / max(r['cands_P'], 1)
	C = (r['N'] - r['E']) / max(r['E'], 1)
	r['unweighted_size_biased_sample'] = dict(rows=round(A, 5), cands=round(B, 5), extra=round(C, 5), note='NOT production means (nodes drawn with child weight budget+1, not by their share of the level-3 nodes): the production-weighted factors are derived by pt_pop in part pt')
	return r

def Ao(O, nodes, e, mut=0, kv=None):
	J = nodes
	A = dict(nodes=len(J), E=0, N=0, miss=0, over=0, rows=0, cands=0, maxover_ppm=0, empty_nodes=0, cands_P=0, rows_P=0, rows_exec=0)
	for B in J:
		F = pt_ball(O, B['x'])
		G = D4(O, B, mut)
		L = pt_ball(O, B['x'], e)
		I = pt_cands(O, B, mut)
		A['cands'] += len(I)
		A['rows'] += sum((len(A[4]) for A in I))
		A['rows_exec'] += sum((max(1, len(pt_pieces(A[4], kv))) for A in I))
		A['cands_P'] += len({aa[0] for aa in F})
		A['rows_P'] += len({ab[:2] for ab in F})
		A['E'] += len(F)
		A['N'] += len(G)
		A['miss'] += len(F - G)
		A['over'] += len(G - L)
		A['empty_nodes'] += not G
		for M in G - F:
			A['maxover_ppm'] = max(A['maxover_ppm'], int((CD(O, B['x'], M) - 1) * 10 ** 6))
	A['ok'] = A['miss'] == 0 and A['over'] == 0 and (A['E'] > 0)
	return BP(A)
R = [0] * 40
F = [0, 0, 0, 0]
CODEB = 105553116266496
STOPA = 105553116266480
A3 = 31232 << 32

class Fault(Exception):
	0

class AX(Exception):
	0

def Ap(v):
	v &= M
	return v - (1 << 64) if v >> 63 else v

def l(v):
	v &= j
	return v - (1 << 32) if v >> 31 else v

class D6:

	def __init__(A):
		A.reg = []
		A.pg = {}

	def add(A, lo, hi, fn=None):
		A.reg.append((lo, hi, fn))

	def chk(B, a, n, w):
		for C, D, A in B.reg:
			if C <= a and a + n <= D:
				if w and A:
					raise Fault('write to table %x' % a)
				return A
		raise Fault(('write %x' if w else 'read %x') % a)

	def rd(B, a, n):
		A = a & 4095
		C = B.pg.get(a >> 12)
		if C is not None and A + n <= 4096:
			return int.from_bytes(C[A:A + n], 'little')
		D = B.chk(a, n, 0)
		if D:
			return D(a)
		if C is None and A + n <= 4096:
			return 0
		return B.rd(a, 4096 - A) | B.rd(a + 4096 - A, n - 4096 + A) << 8 * (4096 - A)

	def wr(D, a, n, v):
		A = a & 4095
		C = D.pg.get(a >> 12)
		v &= (1 << 8 * n) - 1
		if C is not None and A + n <= 4096:
			C[A:A + n] = v.to_bytes(n, 'little')
			return
		D.chk(a, n, 1)
		while n:
			A = a & 4095
			B = min(n, 4096 - A)
			C = D.pg.setdefault(a >> 12, bytearray(4096))
			C[A:A + B] = (v & (1 << 8 * B) - 1).to_bytes(B, 'little')
			v >>= 8 * B
			a += B
			n -= B
MEM = D6()
EM = []
D7 = {'||': lambda a, b: int(bool(a or b)), '&&': lambda a, b: int(bool(a and b)), '|': lambda a, b: a | b, '^': lambda a, b: a ^ b, '&': lambda a, b: a & b, '==': lambda a, b: int(a == b), '!=': lambda a, b: int(a != b), '<': lambda a, b: int(a < b), '>': lambda a, b: int(a > b), '<=': lambda a, b: int(a <= b), '>=': lambda a, b: int(a >= b), '<<': lambda a, b: a << b, '>>': lambda a, b: a >> b, '+': lambda a, b: a + b, '-': lambda a, b: a - b, '*': lambda a, b: a * b, '/': lambda a, b: a // b, '%': lambda a, b: a % b}
BQ = {'||': 1, '&&': 1, '==': 2, '!=': 2, '<': 2, '>': 2, '<=': 2, '>=': 2, '+': 3, '-': 3, '|': 4, '&': 4, '^': 4, '*': 5, '/': 5, '%': 5, '<<': 5, '>>': 5}
CF = {}

def O(e, sym):
	B = CF.get(e)
	if B is None:
		D = re.findall('0x[0-9a-fA-F]+|\\d+|[A-Za-z_.$][\\w.$]*|<<|>>|<=|>=|==|!=|&&|\\|\\||[-+*/%&|^~!<>()]', e)
		A = [0]

		def F():
			B = D[A[0]]
			A[0] += 1
			if B == '(':
				C = E(0)
				A[0] += 1
				return C
			if B in '-~!':
				C = F()
				return (lambda S: -C(S)) if B == '-' else (lambda S: ~C(S)) if B == '~' else lambda S: int(not C(S))
			if B[0].isdigit():
				G = int(B, 0)
				return lambda S: G
			return lambda S: S[B]

		def E(m):
			B = F()
			while A[0] < len(D) and D[A[0]] in BQ and (BQ[D[A[0]]] > m):
				G = D[A[0]]
				A[0] += 1
				H = E(BQ[G])
				B = (lambda a, b, g: lambda S: g(a(S), b(S)))(B, H, D7[G])
			return B
		B = CF[e] = E(0)
	return B(sym)

def split(r):
	if '[' not in r:
		return [aa.strip() for aa in r.split(',')] if r.strip() else []
	C = []
	A = ''
	D = 0
	for B in r:
		D += (B == '[') - (B == ']')
		if B == ',' and D == 0:
			C.append(A.strip())
			A = ''
		else:
			A += B
	if A.strip():
		C.append(A.strip())
	return C

def J(t, d=0):
	if t in ('xzr', 'wzr'):
		return 33 if d else 31
	return 32 if t in ('sp', 'wsp') else int(t[1:])
AJ = {'eq': lambda: F[1], 'ne': lambda: not F[1], 'cs': lambda: F[2], 'hs': lambda: F[2], 'cc': lambda: not F[2], 'lo': lambda: not F[2], 'mi': lambda: F[0], 'pl': lambda: not F[0], 'vs': lambda: F[3], 'vc': lambda: not F[3], 'hi': lambda: F[2] and (not F[1]), 'ls': lambda: not F[2] or F[1], 'ge': lambda: F[0] == F[3], 'lt': lambda: F[0] != F[3], 'gt': lambda: not F[1] and F[0] == F[3], 'le': lambda: F[1] or F[0] != F[3], 'al': lambda: 1}
BR = {'eq': 'ne', 'ne': 'eq', 'cs': 'cc', 'cc': 'cs', 'hs': 'lo', 'lo': 'hs', 'mi': 'pl', 'pl': 'mi', 'hi': 'ls', 'ls': 'hi', 'ge': 'lt', 'lt': 'ge', 'gt': 'le', 'le': 'gt'}
CG = ('ldp x8, x10, [x2]', 'ldr x3, [x10, x5, lsl #3]')

def Aq(o, i, m):
	E = o[i]
	if E[0] == '#':
		F = int(E[1:], 0)
		if i + 1 < len(o):
			F <<= int(o[i + 1].split('#')[1])
		F &= m
		return lambda: F
	B = J(E)
	if i + 1 < len(o):
		D, A = (o[i + 1].split() + ['#0'])[:2]
		A = int(A[1:])
		if D == 'lsl':
			return lambda: R[B] << A & m
		if D == 'lsr':
			return lambda: (R[B] & m) >> A
		if D == 'asr':
			G = l if m == j else Ap
			return lambda: G(R[B]) >> A & m
		if D == 'sxtw':
			return lambda: l(R[B]) << A & m
		if D == 'uxtw':
			return lambda: (R[B] & j) << A & m
	return lambda: R[B] & m

def AY(o, k):
	D = o[k]
	A = J(D[1:].split(',')[0].split(']')[0].strip())
	B = [aa.strip() for aa in D[1:D.index(']')].split(',')]
	if len(o) > k + 1:
		E = int(o[k + 1][1:], 0)

		def F():
			B = R[A]
			R[A] = B + E & M
			return B
		return F
	if len(B) == 1:
		return lambda: R[A]
	if B[1][0] == '#':
		E = int(B[1][1:], 0)
		if D.endswith('!'):

			def F():
				B = R[A] + E & M
				R[A] = B
				return B
			return F
		return lambda: R[A] + E & M
	G = J(B[1])
	H = int(B[2].split('#')[1]) if len(B) > 2 and '#' in B[2] else 0
	I = B[2].split()[0] if len(B) > 2 else 'lsl'
	if I == 'sxtw':
		return lambda: R[A] + (l(R[G]) << H) & M
	if I == 'uxtw':
		return lambda: R[A] + ((R[G] & j) << H) & M
	return lambda: R[A] + (R[G] << H) & M

def D8(t, pc, A):
	V = pc
	D, x, p = t.partition(' ')
	B = split(p)
	if t in CG and A.sink:
		if t == CG[0]:

			def L():
				A = R[2] - BT
				if A < 0 or A & 15 or A >> 4 >= checks_lattice.PROD_MA_MR or (R[5] >= checks_lattice.PROD_MB_MR):
					raise Fault('emit address')
				EM.append((R[2], R[5]))
				R[8] = PTB
				R[10] = 0
		else:

			def L():
				R[3] = 0
		return L
	if D in ('b', 'bl'):

		def L():
			if D == 'bl':
				R[30] = CODEB + 4 * (V + 1)
			return A.pcof(B[0], V)
		return L
	if D[:2] == 'b.':
		T = AJ[D[2:]]

		def L():
			if T():
				return A.pcof(B[0], V)
		return L
	if D in ('cbz', 'cbnz'):
		H = J(B[0])
		E = j if B[0][0] == 'w' else M
		f = D == 'cbz'

		def L():
			if (R[H] & E == 0) == f:
				return A.pcof(B[1], V)
		return L
	if D in ('tbz', 'tbnz'):
		H = J(B[0])
		Q = int(B[1][1:], 0)
		f = D == 'tbz'

		def L():
			if (not R[H] >> Q & 1) == f:
				return A.pcof(B[2], V)
		return L
	if D in ('br', 'blr', 'ret'):
		H = J(B[0]) if B else 30

		def L():
			B = R[H]
			if D == 'blr':
				R[30] = CODEB + 4 * (V + 1)
			return A.ja(B)
		return L
	if D == 'adr':
		I = J(B[0], 1)

		def L():
			C = A.dadr(B[1])
			R[I] = CODEB + 4 * A.pcof(B[1], V) if C is None else C
		return L
	if D == 'nop':
		return lambda: None
	X = B[0][0] == 'w' if B else 0
	E = j if X else M
	O = l if X else Ap
	Q = 32 if X else 64
	if D in ('add', 'sub', 'adds', 'subs', 'cmp', 'cmn'):
		if D in ('cmp', 'cmn'):
			B = ['wzr' if X else 'xzr'] + B
			D = 'subs' if D == 'cmp' else 'adds'
		I = J(B[0], 1)
		H = J(B[1])
		P = Aq(B, 2, E)
		k = D[:3] == 'sub'
		if D[-1] != 's':
			if k:

				def L():
					R[I] = R[H] - P() & E
			else:

				def L():
					R[I] = R[H] + P() & E
			return L

		def L():
			A = R[H] & E
			B = P()
			if k:
				C = A - B & E
				F[2] = int(A >= B)
				F[3] = int(O(A) - O(B) != O(C))
			else:
				C = A + B & E
				F[2] = int(A + B > E)
				F[3] = int(O(A) + O(B) != O(C))
			F[0] = C >> Q - 1
			F[1] = int(C == 0)
			R[I] = C
		return L
	if D in ('and', 'orr', 'eor', 'ands', 'tst', 'bic'):
		if D == 'tst':
			B = ['wzr' if X else 'xzr'] + B
			D = 'ands'
		I = J(B[0], 1)
		H = J(B[1])
		P = Aq(B, 2, E)
		q = D == 'ands'

		def L():
			A = R[H] & E
			B = P()
			C = (A & B if D[:3] == 'and' else A | B if D == 'orr' else A ^ B if D == 'eor' else A & ~B) & E
			if q:
				F[0] = C >> Q - 1
				F[1] = int(C == 0)
				F[2] = F[3] = 0
			R[I] = C
		return L
	if D == 'mov':
		I = J(B[0], 1)
		if B[1][0] == '#':
			b = int(B[1][1:], 0) & E
			return lambda: R.__setitem__(I, b)
		H = J(B[1])
		return lambda: R.__setitem__(I, R[H] & E)
	if D in ('lsl', 'lsr', 'asr', 'ror') and B[2][0] == '#':
		I = J(B[0], 1)
		H = J(B[1])
		U = int(B[2][1:], 0)

		def L():
			A = R[H] & E
			R[I] = A << U & E if D == 'lsl' else A >> U if D == 'lsr' else O(A) >> U & E if D == 'asr' else (A >> U | A << Q - U) & E
		return L
	if D in ('ubfx', 'sbfx', 'bfi', 'bfxil', 'ubfiz', 'sxtw', 'uxtw'):
		I = J(B[0], 1)
		H = J(B[1])
		if D in ('sxtw', 'uxtw'):
			return lambda: R.__setitem__(I, (l(R[H]) if D == 'sxtw' else R[H] & j) & M)
		a = int(B[2][1:])
		g = int(B[3][1:])
		Z = (1 << g) - 1

		def L():
			A = R[H] & E
			if D == 'ubfx':
				R[I] = A >> a & Z
			elif D == 'sbfx':
				B = A >> a & Z
				R[I] = (B - (1 << g) if B >> g - 1 else B) & E
			elif D == 'bfi':
				R[I] = (R[I] & E & ~(Z << a) | (A & Z) << a) & E
			elif D == 'bfxil':
				R[I] = (R[I] & E & ~Z | A >> a & Z) & E
			else:
				R[I] = (A & Z) << a & E
		return L
	if D in ('mul', 'madd', 'msub', 'mneg', 'umulh', 'smulh', 'umull', 'smull'):
		I = J(B[0], 1)
		H = J(B[1])
		N = J(B[2])
		U = J(B[3]) if len(B) > 3 else 31

		def L():
			if D == 'umulh':
				R[I] = (R[H] & M) * (R[N] & M) >> 64
			elif D == 'smulh':
				R[I] = Ap(R[H]) * Ap(R[N]) >> 64 & M
			elif D == 'umull':
				R[I] = (R[H] & j) * (R[N] & j) & M
			elif D == 'smull':
				R[I] = l(R[H]) * l(R[N]) & M
			elif D == 'madd':
				R[I] = R[U] + (R[H] & E) * (R[N] & E) & E
			elif D == 'msub':
				R[I] = R[U] - (R[H] & E) * (R[N] & E) & E
			elif D == 'mul':
				R[I] = (R[H] & E) * (R[N] & E) & E
			else:
				R[I] = -(R[H] & E) * (R[N] & E) & E
		return L
	if D in ('csel', 'csinc', 'csneg', 'cneg', 'cset', 'cinc'):
		I = J(B[0], 1)
		if D == 'cset':
			H = N = 31
			T = AJ[BR[B[1]]]
			D = 'csinc'
		elif D == 'cinc':
			H = N = J(B[1])
			T = AJ[BR[B[2]]]
			D = 'csinc'
		elif D == 'cneg':
			H = N = J(B[1])
			T = AJ[BR[B[2]]]
			D = 'csneg'
		else:
			H = J(B[1])
			N = J(B[2])
			T = AJ[B[3]]

		def L():
			if T():
				R[I] = R[H] & E
			else:
				R[I] = (R[N] + 1 if D == 'csinc' else -R[N] if D == 'csneg' else R[N]) & E
		return L
	if D in ('sdiv', 'udiv'):
		I = J(B[0], 1)
		H = J(B[1])
		N = J(B[2])

		def L():
			C = R[H] & E
			A = R[N] & E
			if D == 'udiv':
				R[I] = C // A if A else 0
			else:
				F = O(C)
				B = O(A)
				R[I] = abs(F) // abs(B) * (1 if (F < 0) == (B < 0) else -1) & E if B else 0
		return L
	if D in ('neg', 'mvn', 'orn', 'eon', 'negs'):
		I = J(B[0], 1)
		if D in ('neg', 'mvn'):
			P = Aq(B, 1, E)
			return (lambda: R.__setitem__(I, -P() & E)) if D == 'neg' else lambda: R.__setitem__(I, ~P() & E)
		H = J(B[1])
		P = Aq(B, 2, E)
		return lambda: R.__setitem__(I, (R[H] & E | ~P() & E if D == 'orn' else R[H] & E ^ ~P() & E) & E)
	if D in ('lsl', 'lsr', 'asr', 'ror'):
		I = J(B[0], 1)
		H = J(B[1])
		N = J(B[2])

		def L():
			A = R[H] & E
			B = R[N] & Q - 1
			R[I] = A << B & E if D == 'lsl' else A >> B if D == 'lsr' else O(A) >> B & E if D == 'asr' else (A >> B | A << Q - B) & E
		return L
	if D in ('movz', 'movk'):
		I = J(B[0], 1)
		b = int(B[1][1:], 0)
		h = int(B[2].split('#')[1]) if len(B) > 2 else 0
		if D == 'movz':
			return lambda: R.__setitem__(I, b << h & E)
		return lambda: R.__setitem__(I, R[I] & E & ~(65535 << h) | b << h)
	if D in ('ccmp', 'ccmn'):
		H = J(B[0])
		T = AJ[B[3]]
		c = int(B[2][1:], 0)
		r = J(B[1]) if B[1][0] != '#' else 0
		s = int(B[1][1:], 0) & E if B[1][0] == '#' else 0
		v = B[1][0] == '#'

		def L():
			if T():
				A = R[H] & E
				B = s if v else R[r] & E
				if D == 'ccmp':
					C = A - B & E
					F[2] = int(A >= B)
					F[3] = int(O(A) - O(B) != O(C))
				else:
					C = A + B & E
					F[2] = int(A + B > E)
					F[3] = int(O(A) + O(B) != O(C))
				F[0] = C >> Q - 1
				F[1] = int(C == 0)
			else:
				F[0] = c >> 3 & 1
				F[1] = c >> 2 & 1
				F[2] = c >> 1 & 1
				F[3] = c & 1
		return L
	if D in ('rbit', 'clz'):
		I = J(B[0], 1)
		H = J(B[1])
		if D == 'clz':
			return lambda: R.__setitem__(I, Q - (R[H] & E).bit_length())
		return lambda: R.__setitem__(I, int(format(R[H] & E, '0%db' % Q)[::-1], 2))
	if D in ('ldr', 'ldrh', 'ldrb', 'ldrsw', 'ldrsh', 'ldrsb', 'str', 'strh', 'strb'):
		H = 4 if D == 'ldrsw' else 2 if D[3:] in ('h', 'sh') else 1 if D[3:] in ('b', 'sb') else 4 if X else 8
		I = J(B[0], D[0] == 'l')
		S = AY(B, 1)
		if D[0] == 'l':
			m = D[3:5] == 'sw' or D[3:5] == 'sh' or D[3:5] == 'sb'

			def L():
				A = MEM.rd(S(), H)
				if m and A >> 8 * H - 1:
					A -= 1 << 8 * H
				R[I] = A & E if not m else A & M
			return L

		def L():
			MEM.wr(S(), H, R[I])
		return L
	if D == 'ldpsw':
		I = J(B[0], 1)
		e = J(B[1], 1)
		S = AY(B, 2)

		def L():
			A = S()
			B = l(MEM.rd(A, 4)) & M
			C = l(MEM.rd(A + 4, 4)) & M
			R[I] = B
			R[e] = C
		return L
	if D in ('ldp', 'stp'):
		H = 4 if X else 8
		I = J(B[0], D == 'ldp')
		e = J(B[1], D == 'ldp')
		S = AY(B, 2)
		if D == 'ldp':

			def L():
				A = S()
				B = MEM.rd(A, H)
				C = MEM.rd(A + H, H)
				R[I] = B
				R[e] = C
			return L

		def L():
			A = S()
			MEM.wr(A, H, R[I])
			MEM.wr(A + H, H, R[e])
		return L
	if D in ('ldadd', 'staddb', 'stadd'):
		if D == 'ldadd':
			n = J(B[0])
			o = J(B[1], 1)
			S = AY(B, 2)
			i = 8 if B[0][0] == 'x' else 4
		else:
			n = J(B[0])
			o = 33
			S = AY(B, 1)
			i = 1 if D == 'staddb' else 8 if B[0][0] == 'x' else 4

		def L():
			A = S()
			B = MEM.rd(A, i)
			MEM.wr(A, i, B + R[n])
			R[o] = B
		return L
	raise Fault('unsupported instruction: ' + t)
D9 = ('b', 'bl', 'br', 'blr', 'ret', 'adr', 'cbz', 'cbnz', 'tbz', 'tbnz')
CH = {}

class A4:

	def __init__(A, text, ext=(), sink=0, over=None, lazy=('TOWER', 'SA'), dl=('CHAFL',)):
		A.mac = {}
		A.sym = {}
		A.code = []
		A.txt = []
		A.sg = []
		A.hits = []
		A.lab = {}
		A.alt = 0
		A.cs = None
		A.ext = set(ext)
		A.nl = {}
		A.dc = {}
		A.cls = {}
		A.sink = sink
		A.over = over or {}
		A.lazy = lazy
		A.dl = dl
		A.lz = {}
		A.lw = []
		A.by = []
		A.lp = {}
		A.bp = {}
		A.sc = 0
		A.nm = {}
		A.nn = {}
		A.labs = []
		A.ct = {}
		A.dq = []
		A.used = set()
		A.mm = {}
		A.fx = 0
		A.da = {}
		A.pd = None
		B = []
		for D in text.split('\n'):
			C = D.strip()
			if C[:6] == '//@seg':
				B.append('@seg ' + C.split()[1])
				continue
			if C[:6] == '//@end':
				B.append('@end')
				continue
			E = D.split('//', 1)[0].strip()
			if E:
				B.append(E)
		F = A.parse(B)
		A.sig = hash((repr(sorted(A.mac.items())), tuple((A for A in B if A[0] == '.'))))
		A.ex(F, {})

	def parse(K, L):
		F = []
		B = 0
		while B < len(L):
			M = L[B]
			B += 1
			E = M.split(None, 1)[0]
			H = M[len(E):].strip()
			if E in ('.macro', '.rept', '.irp'):
				I = B
				A = 0
				while 1:
					D = L[I].split(None, 1)[0]
					if D in ('.macro', '.rept', '.irp', '.irpc'):
						A += 1
					elif D in ('.endm', '.endr'):
						if A == 0:
							break
						A -= 1
					I += 1
				N = K.parse(L[B:I])
				B = I + 1
				if E == '.macro':
					P = split(H.replace(' ', ',', 1))
					K.mac[P[0]] = ([(aa.split('=')[0].split(':')[0], aa.split('=')[1] if '=' in aa else None, aa.endswith(':vararg')) for aa in P[1:]], N)
				elif E == '.rept':
					F.append(('r', H, N))
				else:
					Q = split(H)
					F.append(('i', Q[0], Q[1:], N))
			elif E in ('.if', '.ifdef', '.ifndef'):
				J = [(E, H, [])]
				A = 0
				while 1:
					O = L[B]
					B += 1
					D = O.split(None, 1)[0]
					if D in ('.if', '.ifdef', '.ifndef'):
						A += 1
					elif D == '.endif':
						if A == 0:
							break
						A -= 1
					elif A == 0 and D == '.elseif':
						J.append(('.if', O[7:].strip(), []))
						continue
					elif A == 0 and D == '.else':
						J.append(('.if', '1', []))
						continue
					J[-1][2].append(O)
				F.append(('c', [(ab, ac, K.parse(ad)) for ab, ac, ad in J]))
			else:
				F.append(('l', M))
		return F

	def sub(A, l, env):
		if '\\' not in l:
			return l
		return re.sub('\\\\(\\w+)(\\\\\\(\\))?', lambda m: str(env.get(m.group(1), m.group(0))), l)

	def pure(A, d):
		D = A.nm.get(d)
		if D is None:
			A.nm[d] = 0
			B = A.mac[d][1]
			D = A.nm[d] = 2 if len(B) == 1 and B[0][0] == 'l' and re.fullmatch('[\\w.$\\\\()]+:', B[0][1]) else int(any((A.need(B) for B in B)))
		return D

	def need(A, n):
		B = A.nn.get(id(n))
		if B is None:
			C = n[0]
			if C == 'l':
				D = n[1].split(None, 1)[0]
				B = D in A.mac and A.pure(D) > 0
			elif C == 'c':
				B = any((A.need(D) for B, B, C in n[1] for D in C))
			else:
				B = any((A.need(B) for B in n[2 if C == 'r' else 3]))
			A.nn[id(n)] = B
		return B

	def ex(A, N, e):
		for C in N:
			F = C[0]
			if F == 'l':
				A.line(C[1], e)
			elif A.sc and (not A.need(C)):
				continue
			elif F == 'c':
				for G, D, I in C[1]:
					D = A.sub(D, e)
					if O(D, A.sym) if G == '.if' else (D in A.sym or D in A.lab) == (G == '.ifdef'):
						A.ex(I, e)
						break
			elif F == 'r':
				for K in range(O(A.sub(C[1], e), A.sym)):
					A.ex(C[2], e)
			else:
				for J in C[2]:
					H = dict(e)
					H[C[1]] = J
					A.ex(C[3], H)

	def line(A, l, e):
		if '\\' in l:
			l = A.sub(l, e)
		H = A.cls.get(l)
		if H:
			if not A.sc:
				A.addn(H)
			return
		if l[0] == '@':
			if not A.sc:
				A.cs = l.split()[1] if l[1] == 's' else None
			return
		B = l.split(None, 1)[0]
		D = l[len(B):].strip()
		if B == '.error':
			raise ValueError('assembler .error: ' + D)
		if B in ('.set', '.equ'):
			E, J = split(D)
			A.sym[E] = A.over[E] if E in A.over else O(J, A.sym)
			A.fx += 1
			return
		if B == '.altmacro':
			A.alt = 1
			return
		if B == '.noaltmacro':
			A.alt = 0
			return
		if B in ('.long', '.byte') and A.pd and (not A.sc):
			A.da[A.pd] = (len(A.lw), len(A.by), len(A.dq))
			A.pd = None
		if B == '.long':
			if not A.sc:
				I = re.fullmatch('(\\S+)\\s*-\\s*(\\S+)', D)
				A.lw.append(I.groups() if I else O(D, A.sym))
				A.fx += 1
			return
		if B == '.byte':
			if not A.sc:
				A.by += [O(ae, A.sym) for ae in split(D)]
				A.fx += 1
			return
		if B[0] == '.' and B[-1] != ':' and (not re.match('\\.[A-Za-z_]\\w*:', l)):
			return
		F = re.match('([A-Za-z_.$][\\w.$]*|\\d+):\\s*(.*)$', l)
		if F:
			if not A.sc:
				A.defl(F.group(1))
			l = F.group(2)
			if not l:
				return
			B = l.split(None, 1)[0]
			D = l[len(B):].strip()
		if B in A.mac:
			A.call(B, D)
		elif not A.sc:
			A.add(l)

	def call(A, d, a):
		Q, H = A.mac[d]
		J = split(a)
		B = {}
		for D, (K, R, S) in h(Q):
			if S:
				B[K] = ','.join(J[D:])
				break
			F = J[D] if D < len(J) else R
			if F and F[0] == '%' and A.alt:
				F = str(O(F[1:], A.sym))
			B[K] = F
		if A.sc:
			L = A.pure(d)
			if L == 2:
				A.labs.append(A.sub(H[0][1], B)[:-1])
			elif L:
				A.ex(H, B)
			return
		if d in A.dl:
			if A.pd:
				A.da[A.pd] = (len(A.lw), len(A.by), len(A.dq))
				A.pd = None
			A.dq.append((d, tuple(B.values()), A.alt))
			return
		if d in A.lazy:
			M = dict(A.sym)
			D = (A.sig, d, tuple(B.items()))
			I = CH.get(D)
			if I is None:
				A.sc = 1
				A.labs = []
				try:
					A.ex(H, B)
				finally:
					A.sc = 0
					A.sym = dict(M)
				I = CH[D] = A.labs
			U = [d, B, M, I, A.alt]
			for F in I:
				A.lz[F] = U
			return
		D = (d, tuple(B.values()))
		if A.sc:
			A.ex(H, B)
			return
		N = A.mm.get(D)
		if N is not None:
			for P in N:
				A.addn((P, P.split(None, 1)[0], False))
			return
		V = A.fx
		W = len(A.code)
		A.ex(H, B)
		if A.fx == V:
			A.mm[D] = A.txt[W:]

	def defl(A, n):
		A.fx += 1
		A.pd = n
		if n.isdigit():
			A.nl.setdefault(int(n), []).append(len(A.code))
		else:
			A.lab[n] = len(A.code)
			A.lp[n] = len(A.lw)
			A.bp[n] = len(A.by)

	def add(B, l):
		A = re.sub('\\s*,\\s*', ', ', re.sub('\\s+', ' ', l))
		C = B.cls[l] = (A, A.split()[0], any((not re.fullmatch('-?(0x[0-9a-fA-F]+|\\d+)', A.strip()) for A in re.findall('#([^,\\]!]*)', A))))
		B.addn(C)

	def addn(A, c):
		B, D, E = c
		if E:
			B = re.sub('#([^,\\]!\\s][^,\\]!]*)', lambda m: '#' + str(O(m.group(1).strip(), A.sym)), B)
		if B not in A.dc or D in D9 or D[:2] == 'b.':
			A.dc[B] = D8(B, len(A.code), A)
		A.code.append(A.dc[B])
		A.txt.append(B)
		A.sg.append(A.cs)
		A.hits.append(0)
		A.pd = None

	def unit(A, n):
		B, D, F, H, I = A.lz[n]
		for J in H:
			A.lz.pop(J, None)
		K, L, M = (A.cs, A.sym, A.alt)
		A.cs = 'chain'
		A.alt = I
		A.sym = dict(F)
		A.sym['_gid'] = len(A.code)
		try:
			A.ex(A.mac[B][1], D)
		finally:
			A.cs, A.sym, A.alt = (K, L, M)

	def pcof(A, n, at=None):
		if n in A.lab:
			return A.lab[n]
		B = re.fullmatch('(\\d+)([bf])', n)
		if B:
			D = A.nl[int(B.group(1))]
			return max((A for A in D if A <= at)) if B.group(2) == 'b' else min((A for A in D if A > at))
		if n in A.lz:
			A.unit(n)
			return A.lab[n]
		if n in A.ext:
			A.lab[n] = len(A.code)
			A.code.append(lambda: (A for A in ()).throw(AX(n)))
			A.txt.append('@halt ' + n)
			A.sg.append(None)
			A.hits.append(0)
			return A.lab[n]
		raise Fault('undefined label ' + n)

	def ja(B, a):
		if a == STOPA:
			raise AX('ret')
		A = a - CODEB
		if A < 0 or A & 3 or A >> 2 >= len(B.code):
			raise Fault('branch to non-code %x' % a)
		return A >> 2

	def dadr(B, l):
		A = B.da.get(l)
		return None if A is None else A3 + 4 * (A[0] + 7 * B.sym['NMAXPOS'] * A[2]) + A[1]

	def cte(A, f, ell, fam, n):
		B = (f, ell, fam, n)
		if B not in A.ct:
			F = next((A for A in A.mac['CHAFAM'][1] if A[0] == 'r'))
			H = A.lw
			A.lw = []
			I = dict(A.sym)
			J = A.alt
			A.alt = A.dq[0][2]
			A.sym['_n'] = n
			try:
				A.ex(F[2], dict(f=str(f), ell=str(ell), fam=str(fam)))
			finally:
				D = A.lw
				A.lw = H
				A.sym = I
				A.alt = J
			assert len(D) == 1
			A.ct[B] = D[0][0] if D[0] else None
		return A.ct[B]

	def run(D, start, stops=(), mx=4 * 10 ** 6, hooks=None):
		I = stops
		E = D.pcof(start)
		C = D.code
		J = D.hits
		H = []
		for F in I:
			A = D.pcof(F)
			H.append((A, C[A]))
			C[A] = lambda n=F: (A for A in ()).throw(AX(n))
		for F, N in (hooks or {}).items():
			A = D.pcof(F)
			K = C[A]
			H.append((A, K))
			C[A] = lambda fn=N, o=K: (fn(), o())[1]
		try:
			try:
				for P in range(mx):
					J[E] += 1
					L = C[E]()
					E = E + 1 if L is None else L
			except AX as M:
				if str(M) in I:
					J[E] -= 1
				return str(M)
			raise Fault('step limit')
		finally:
			for A, O in H:
				C[A] = O

	def counts(C):
		A = {}
		for B, D in zip(C.sg, C.hits):
			if B:
				A[B] = A.get(B, 0) + D
		return A

	def clear(A):
		A.use()
		for D in range(len(A.hits)):
			A.hits[D] = 0

	def use(A):
		A.used |= {af.split()[0] for af, ag in zip(A.txt, A.hits) if ag and af[0] != '@'}
SPB = 1048576
AZ = SPB + 512
PTB = 10485760
EBB = 11534336
Aa = 28672 << 32
ORBA = 65536
GCA = 69632
DIRB, A5, AL, A6, g, A7, k, As = (1 << 44, 2 << 44, 3 << 44, 4 << 44, 5 << 44, 30720 << 32, 31744 << 32, 32256 << 32)
BT = 1 << 48
A8 = (26624 << 32, 27136 << 32)
Ab = {}

def pt_kv(A):
	B = A.sym
	C = dict(K=B['KKEY'], OFF=B['OFFKEY'], NMAXPOS=B['NMAXPOS'], NULLSLOT=B['NULLSLOT'], LASTADD=B['LASTADD'], SLOTN=B['SLOTN'], SPANK=B['SPANK'], REGBYTES=B['REGBYTES'])
	C.update(Ab)
	return C

def pt_pieces(rows, kv):
	B = []
	for E, A, C in rows:
		while A <= C:
			D = min(C, A + kv['NMAXPOS'] - 1)
			B.append((E, A, D))
			A = D + 1
	return B

def CJ(O, rows, kv):
	A = kv
	F, G = (A['K'], A['OFF'])
	H = pt_pieces(rows, A)
	I = []
	for J, (D, B, K) in h(H):
		E = B + G
		if not 0 <= E <= F - 3:
			E = G + B % 3
		I += [D * O['DA'][1] + B * O['DA'][0] & M, D * O['DB'][1] + B * O['DB'][0] & M, E + F * (K - B + (A['LASTADD'] if J == len(H) - 1 else 0)) + A['SPANK'] * (D % 3)]
	return I

def Au(A, fl, b, ph, sl, la, mut=0):
	C = (fl, b, ph, sl, la, mut)
	D = A.__dict__.setdefault('pc', {})
	if C in D:
		return D[C]
	F = A.sym['NMAXPOS']
	E = (b >> ph | b << 3 - ph) & 7
	J = A.lw[A.lp['cha_null'] + la][0]
	if mut == 1:
		E = 0
	G = A.by[A.bp['famof_tab'] + E]
	I = sum(((~E & 7) >> A % 3 & 1 for A in range(sl + 1))) if sl < F else 0
	D[C] = J if sl >= F or G == 255 or (not I) else A.cte(fl, la, G, I)
	return D[C]

def pt_mem(O, A, fl=8, tmut=0):
	F = fl
	D = pt_kv(A)
	J = A.sym
	K = checks_lattice._add_st_f3
	N = O['AE']
	H = [AL + 8]
	E = O['c5']
	E.clear()
	I, P, R, L = (J['NF'], J['PBITS'], J['NF3'], J['EBITS'])
	Q, U, S, V = (D['REGBYTES'], D['SPANK'], D['K'], D['LASTADD'])
	MEM.reg = []
	MEM.pg = {}
	MEM.add(SPB - 4096, SPB + 8192)
	MEM.add(AL, AL + (1 << 36))
	MEM.add(PTB, PTB + 4096)
	MEM.add(EBB, EBB + (1 << 24))
	MEM.add(As, As + 64)
	MEM.wr(As + 16, 8, S * (D['NULLSLOT'] + D['LASTADD']))

	def X(ws):
		A = H[0]
		for B, D in h(ws):
			MEM.wr(A + 8 * B, 8, D)
		H[0] += 8 * len(ws)
		return A

	def T(s, n):
		A = 0
		for C in range(n):
			A = K(A, s)
		return A

	def Y(u, c):
		A = [O['BMS'][K(u, T(N[1], (c + aa) % 3))] for aa in range(3)]
		return A[0] * 64 + A[1] * 8 + A[2]

	def Z(a):
		A = a - DIRB >> 3
		B = ('d', A)
		if B not in E:
			F = A & (1 << I) - 1
			G = A >> I & (1 << P) - 1
			H = A >> I + P
			C = pt_rows(O, H, F, G)
			E[B] = X(CJ(O, C, D)) if C else As
		return E[B]

	def a(a):
		D = a - A5 >> 3
		F = ('e', D)
		if F not in E:
			J, K = (D >> L + 1, D & (1 << L + 1) - 1)
			B = pt_e3(O, J, K) if J < 1 << R and K <= 1 << L else None
			A = H[0]
			if B is None:
				MEM.wr(A, 8, 0)
				MEM.wr(A + 8, 4, 1 << 31)
				H[0] += 16
			else:
				MEM.wr(A, 8, B[0] & M)
				for N, P in h(B[1]):
					MEM.wr(A + 8 + 4 * N, 4, P << I)
				MEM.wr(A + 8 + 4 * len(B[1]), 4, 1 << 31)
				H[0] += 8 + 4 * len(B[1]) + 4 + 7 & ~7
			E[F] = A
		return E[F]

	def c(a):
		B, A = divmod(a - g, 80)
		A >>= 3
		if A == 0:
			return g + 80 * K(B, N[2])
		C, D = divmod(A - 1, 3)
		return A8[F - 8] + Y(B, C) * Q + 8 * D

	def d(a):
		C, D = divmod(a - A8[F - 8], Q)
		B, E = divmod(D >> 3, U)
		if B > 2:
			raise Fault('tb index')
		G, H = divmod(E, S)
		I, J = divmod(G, V)
		return CODEB + 4 * A.pcof(Au(A, F, C >> 3 * (2 - B) & 7, H % 3, J, I, tmut))

	def e(a):
		A, B = divmod(a - A7 >> 3, 729)
		return g + 80 * K(B, T(N[2], A))

	def f(a):
		A = a - A6 >> 1
		B = (A + 2048) // 4096
		C = A - 4096 * B
		return 8 + 8 * (3 * (C % 3) + B % 3)
	MEM.add(DIRB, DIRB + (8 << 2 * I + P), Z)
	MEM.add(A5, A5 + (8 << R + L + 1), a)
	MEM.add(A8[F - 8], A8[F - 8] + 512 * Q, d)
	MEM.add(g, g + 58320, c)
	MEM.add(A7, A7 + 17496, e)
	MEM.add(k - (1 << 20), k + (1 << 20), lambda a: (a - k >> 1) % 3 * 729)
	MEM.add(A6 - (1 << 28), A6 + (1 << 28), f)

def BU(O, S, p0=EBB):
	C, A, B = (O['MU'], O['DA'], O['DB'])
	return [(S['FR_MU'], C[2][1]), (S['FR_MU'] + 8, C[2][0]), (S['FR_DA1'], A[1]), (S['FR_DA1'] + 8, B[1]), (S['FR_DA2'], A[2]), (S['FR_DA2'] + 8, B[2]), (S['FR_E3'], A5), (S['FR_M3X'], k), (S['FR_P2'], A7), (S['FR_MB'], A6), (S['FR_PTR0'], p0), (S['FR_PTRS'], PTB), (S['FR_3DA0'], 3 * A[0]), (S['FR_3DA0'] + 8, 3 * B[0])]

def DB(O, x):
	A = 0
	for C in range(3, 12):
		for D in range(x[C] % 3):
			A = checks_lattice._add_st_f3(A, O['AE'][C])
	return A

def pt_pk(O, base, x2, x1, x0):
	C = O['B']
	A = [base[aa] + x2 * C[2][aa] + x1 * C[1][aa] + x0 * C[0][aa] for aa in range(12)]
	return None if checks_lattice._bad_f3(A) else (BT + 16 * checks_lattice._mr_pack_a(A[:6]) & M, checks_lattice._mr_pack_b(A[6:]))

def DC(O, nd, kv, fl, p0=EBB):
	V = nd['x']
	W = [sum((V[A] * O['B'][A][aa] for A in range(3, 12))) for aa in range(12)]
	F = {}
	K = L = G = M = N = 0
	Q = pt_cands(O, nd)
	A = p0
	R = []
	for X, d, Y, Z, a in Q:
		A = p0
		S = pt_pieces(a, kv)
		K += max(1, len(S))
		for b, T, c in S:
			D = 0
			E = -1
			for U in range(T, c + 1):
				I = pt_pk(O, W, X, Z + b, Y + U)
				if I:
					F[I] = F.get(I, 0) + 1
					D += 1
					J = A
					A += 8
					if E < 0:
						E = U - T
					if fl == 9 and J >> 14 & 1:
						G += 1
						R.append(J - 16384 + 8)
						A = J - 16384 + 24
			if D:
				L += (2 if E > 0 else 0) + 4 * D + 2 * (D - 1) + (D if fl == 9 else 0)
				M += 1
				N += E > 0
	return (F, len(Q), K, L + 8 * G, G, A, R, M, N)

def DD(O, A, nd, fl=8, p0=EBB):
	I = nd
	A0 = pt_kv(A)
	S = I['x']
	A2, a, b = (O['MU'], O['DA'], O['DB'])
	P = A.sym
	for A3 in [aa for aa in MEM.pg if aa << 12 < AL]:
		del MEM.pg[A3]
	for A4 in range(len(R)):
		R[A4] = 0
	EM.clear()
	A.clear()
	J = lambda a, v: MEM.wr(a, 8, v & M)
	J(AZ + P['L3_AB'], O['A0'] + sum((S[A] * a[A] for A in range(4, 12))))
	J(AZ + P['L3_AB'] + 8, O['B0'] + sum((S[A] * b[A] for A in range(4, 12))))
	J(AZ + P['L3_D3'], a[3])
	J(AZ + P['L3_D3'] + 8, b[3])
	for A5, A6 in BU(O, P, p0):
		J(SPB + A5, A6)
	J(SPB + 480, 19088743)
	MEM.wr(SPB + P['FR_U3'], 2, DB(O, S))
	J(PTB, p0)
	R[17] = PTB
	R[26] = a[0]
	R[27] = b[0]
	R[28] = DIRB
	R[29] = A2[1][0] & M
	R[0] = S[3] & M
	R[2] = I[A_] & M
	R[6] = I['rem3']
	R[7] = I['c1b'] & M
	R[4] = I['c0b'] & M
	R[30] = AZ
	R[32] = SPB
	V, D, K, U, j, A7, A8, k, l = DC(O, I, A0, fl, p0)
	try:
		Y = A.run('pt_handoff3', mx=3 * (40 + 31 * D + 6 * K + U) + 2000)
		m = ''
	except Fault as A9:
		Y = 'fault'
		m = str(A9)
	L = {}
	for n in EM:
		L[n] = L.get(n, 0) + 1
	Z = A.hits
	d = A.txt
	e = sum((B for A, B in zip(d, Z) if A[0] != '@'))
	o = Z[A.lab['.Lp_top2']] - 1
	r = sum((B for A, B in zip(d, Z) if A == 'br x8'))
	F = DE(A)
	f = A.counts()
	s = f.get('chain', 0) + f.get('null_nl', 0) + f.get('null_last', 0)
	g = checks_lattice.HT_NEW
	h = t = 0
	if Y != 'fault' and I.get('ball') is not None:
		AA = [sum((S[A] * O['B'][A][ab] for A in range(3, 12))) for ab in range(12)]
		v = {AB for ac in I['ball'] if (AB := pt_pk(O, AA, ac[0], ac[1], ac[2]))}
		h = len(v - set(L))
		t = len(set(L) - v)
	w = len(EM)
	AC = s - F['row'] * (K - D) - F['last'] * D
	x = sum((B for A, B in zip(d, Z) if A == 'sub x3, x0, #4, lsl #12'))
	z = AC == 6 * w - 2 * k + 2 * l + (w if fl == 9 else 0) + 8 * x
	try:
		i = MEM.rd(PTB, 8) == A7 and all((MEM.rd(A, 8) == 2046 and MEM.rd(A + 8, 8) == 19088743 for A in A8))
	except Fault:
		i = False
	AD = Y == 'pt_l3_next' and L == V and (h == 0) and i and z and (x == j) and (o == D) and (r == K) and (e == F['pre'] + (F['node'] + F['row']) * D + F['row'] * (K - D) + F['last'] * D + U) and (s == U + F['row'] * (K - D) + F['last'] * D) and (e == g['PRICE_HAND'] - 1 + g['PRICE_CAND'] * D + g['PRICE_ROW'] * K + U)
	return dict(ok=bool(AD), end=Y, fault=m, leaves=len(EM), want=sum(V.values()), cands=D, rows=K, E=U, flushes=j, rows_emitting=k, rows_skip=l, ident=bool(z), dyn=e, c_run=o, R_run=r, ball_missing=h, state_ok=bool(i), extras=t, mismatch=0 if L == V else len(set(L.items()) ^ set(V.items())))

def DE(A):
	if hasattr(A, 'sh'):
		return A.sh
	B = lambda g: sum((1 for A in A.sg if A == g))
	D = A.lab['.Lp_top2']
	C = D
	while not A.txt[C].startswith('tbnz'):
		C += 1
	A.sh = dict(hand=B('handoff3a') + B('handoff3b') + B('handoff3c'), sent=C - D + 1, exit=B('l3_exit'), node=B('node_L2'), row=B('row_disp'), last=B('null_last'))
	A.sh['pre'] = A.sh['hand'] + A.sh['sent'] + A.sh['exit']
	return A.sh

def Z(O, A, nodes, fl=8, tmut=0, p0=EBB, keep=0, stop=0):
	pt_mem(O, A, fl, tmut)
	B = dict(nodes=0, ok=0, leaves=0, cands=0, rows=0, E=0, dyn=0, faults=0, bad=0, flushes=0, ball_missing=0, rows_emitting=0, rows_skip=0, flavour=fl)
	for G in nodes:
		C = DD(O, A, G, fl, p0)
		B['nodes'] += 1
		B['ok'] += C['ok']
		B['bad'] += not C['ok']
		B['faults'] += C['end'] == 'fault'
		for F in ('leaves', 'cands', 'rows', 'E', 'dyn', 'flushes', 'ball_missing', 'rows_emitting', B_):
			B[F] += C[F]
		if not C['ok'] and 'first_bad' not in B:
			B['first_bad'] = C
		if keep:
			B.setdefault('runs', []).append(C)
		if stop and (not C['ok']):
			break
	A.use()
	B['ok'] = B['bad'] == 0 and B['nodes'] > 0
	return B
CK, CL, CM, m, STKB = (1879048192, 1895825408, 1912602624, 1929379840, 1946157056)

def pt_bmem(O, A, fl=8, cell=(0, 1), bins=(0, 1), add=0):
	B = A.sym
	F, G, H, I = (B['NF'], B['PBITS'], B['NF3'], B['EBITS'])
	if not add:
		MEM.reg = []
		MEM.pg = {}
	for E, C in ((ORBA, 16384), (STKB, 8192), (536870912, B['S_SIZE'] + 8192), (AL, 1 << 36), (DIRB, 8 << 2 * F + G), (A5, 8 << H + I + 1), (g, 58320), (A7, 17496), (k - (1 << 20), 2 << 20), (CK, 65536), (CL, 1 << 19), (CM, 4096), (m, 4194304)):
		MEM.add(E, E + C)
	MEM.add(Aa, Aa + (8 << 40), lambda a: BO((a - Aa >> 3) + 1))
	J = lambda n, v: MEM.wr(ORBA + B[n], 8, v & M)
	for C, D in (('O_K1', O['GX'][1]), ('O_EK1', O['EK'][1]), ('O_GW0', O['GW'][0]), ('O_MU10', O['MU'][1][0]), ('O_K0', O['GX'][0]), ('O_DA1', O['DA'][1]), ('O_DB1', O['DB'][1]), ('O_LUT', Aa), ('O_DA0', O['DA'][0]), ('O_DB0', O['DB'][0]), ('O_MU21', O['MU'][2][1]), ('O_MU20', O['MU'][2][0]), ('O_DA2', O['DA'][2]), ('O_DB2', O['DB'][2]), ('O_K2', O['GX'][2]), ('O_EK2', O['EK'][2]), ('O_AE0', O['AE'][0]), ('O_AE1', O['AE'][1]), ('O_AE2', O['AE'][2]), ('O_FLAV', fl - 8), ('O_A0', O['A0']), ('O_B0', O['B0']), ('O_PTRS', PTB), ('O_PTR0', EBB), ('O_DIR', DIRB), ('O_E3', A5), ('O_ARENA', AL), ('O_REC', g), ('O_P2', A7), ('O_EMPTY', 74240), ('O_EMPTY3', 73984), ('O_SCR', 536870912), ('O_GLB', GCA), ('O_SENT', 73728), ('O_CELL0', cell[0]), ('O_CELL1', cell[1]), ('O_BIN0', bins[0]), ('O_BIN1', bins[1])):
		J(C, D)
	for C, D in (('G_M3X', k), ('G_MB', A6), ('G_TB8', A8[0]), ('G_TB9', A8[1]), ('G_LANE', CK), ('G_SOFL', CL), ('G_BAD', CM), ('G_SCR', m)):
		MEM.wr(GCA + B[C], 8, D)

def A9(A, lab, x0=0, x1=0, stops=(), hooks=None):
	for D in range(len(R)):
		R[D] = 0
	R[28] = ORBA
	R[30] = STOPA
	R[32] = STKB + 4096
	R[0] = x0
	R[1] = x1
	return A.run(lab, stops=stops, hooks=hooks)

def DG(kv, p):
	A = []
	for C in range(1200):
		A += [MEM.rd(p, 8), MEM.rd(p + 8, 8), MEM.rd(p + 16, 8)]
		p += 24
		if A[-1] % kv['SPANK'] // kv['K'] >= kv['LASTADD']:
			return A

def pt_pair_cost(O, A, f1, bp):
	F = pt_kv(A)
	Q = A.sym
	G = 1 << Q['NF']
	e = Q['CW']
	B = pt_geo(O, f1, bp)
	R = sum((1 for A, B, B in B if A <= 0))
	f = len(B) - R
	T = len(B)
	I = dict(pair_init=38, gen_neg=34 * R + 7, gn_to_gp=22, gen_pos=34 * f + 7)
	if not B:
		I.update(pair_post=14, pair_empty=1 + 3 * (G // 2) + 2)
		return I
	g = not (min((B for A, B, A in B)) >> 32 >= -F['OFF'] and max((B for A, A, B in B)) >> 32 <= F['K'] - 4 - F['OFF'])
	U = {0}
	for l, D, i in B:
		for j in (D, i):
			V = G - (j >> e & G - 1)
			if V <= G - 1:
				U.add(V)
	D = sorted(U)
	k = len({aa >> 3 for aa in D if aa})
	W = J = X = Y = 0
	for Z, b in h(D):
		K = (D[Z + 1] if Z + 1 < len(D) else G) - b
		L = pt_rows(O, f1, b, bp)
		c = pt_pieces(L, F)
		M = len(L)
		W += 8 + (K & 1) + 2 + (3 * (K >> 1) if K >> 1 else 0) + 2
		J += 2
		if not g:
			J += 1 + 17 * M + 11 * (T - M)
		else:
			N = {}
			for d, m, n in c:
				N[d] = N.get(d, 0) + 1
			X += sum((11 + 17 * A for A in N.values())) + 11 * (T - M) + 6 * sum((1 for B, A, C in c if not 0 <= A + F['OFF'] <= F['K'] - 3))
		Y += 7 if L else 4
	I.update(pair_post=19, bp_scan=5 * (G // 8) + 2 * k + 8 * (len(D) - 1), pair_arr_init=9, pair_arr=W + 3, rows_fast=J, rows_slow=X, rows_post=Y)
	return I

def Av(O, A, keys, fl=8, stop=0):
	P = A.sym
	I = pt_kv(A)
	L = P['NF']
	U = P['PBITS']
	pt_bmem(O, A, fl)
	C = dict(cases=0, bad=0, arrays=0, instr=0, count_dev=0, slow_pairs=0, empty_pairs=0)
	if A9(A, 'pt_empty_init') != 'ret':
		C['bad'] += 1
	if [MEM.rd(74240, 8), MEM.rd(74240 + 8, 8), MEM.rd(74240 + 16, 8)] != [0, 0, I['K'] * (I['NULLSLOT'] + I['LASTADD'])] or MEM.rd(73984, 8) != 0 or MEM.rd(73984 + 8, 4) != 1 << 31 or (MEM.rd(73728, 4) != 1 << 31):
		C['bad'] += 1
		C['empty_init_bad'] = 1
	for F, G in keys:
		A.clear()
		V = A9(A, 'pt_pair', F, G)
		J = A.counts()
		C['cases'] += 1
		K = V == 'ret'
		C['instr'] += sum(J.values())
		try:
			for Q in range(1 << L):
				R = pt_rows(O, G, Q, F)
				M = MEM.rd(DIRB + 8 * (G << L + U | F << L | Q), 8)
				W = CJ(O, R, I)
				C['arrays'] += 1
				K &= M == 74240 if not R else M != 74240 and DG(I, M) == W
				if stop and (not K):
					break
			N = pt_pair_cost(O, A, G, F)
			S = {aa: (J.get(aa, 0), N.get(aa, 0)) for aa in set(J) | set(N) if J.get(aa, 0) != N.get(aa, 0)}
			if S:
				C['count_dev'] += 1
				C.setdefault('dev_ex', (F, G, S))
			C['empty_pairs'] += not pt_geo(O, G, F)
			C['slow_pairs'] += J.get('rows_slow', 0) > 0
		except Fault as Y:
			K = False
			C['fault'] = str(Y)
		C['bad'] += not K
		if stop and (not K or C['count_dev']):
			break
	A.use()
	C['ok'] = C['bad'] == 0 and C['count_dev'] == 0 and (C['cases'] > 0)
	return C

def BV(O, A, cells, bins, fl=8):
	J = bins
	V = A.sym
	b = V['NF']
	W = V['EBITS']
	F = dict(cells=0, bad=0, lists=0, empty=0, instr=0, count_dev=0)
	c = (1 << W) + 1
	J = sorted(set(J) | {0, c - 1})
	i = pt_kv(A)
	for L in cells:
		pt_bmem(O, A, fl, cell=(L, L + 1))
		A9(A, 'pt_empty_init')
		f = iter(J[1:])
		j = [0]

		def g():
			A = next(f, None)
			if A is not None:
				R[7] += 8 * (A - 1 - R[9])
				R[9] = A - 1
		A.clear()
		h = A9(A, 'pt_e3_build', hooks={'.Le3_nx': g})
		P = A.counts()
		F['cells'] += 1
		S = h == 'ret'
		F['instr'] += sum(P.values())
		Y = 0
		I = dict(e3_build_cell=21, e3_cell=16, e3_cell_neg=1089, e3_cell_mid=2, e3_cell_pos=1080, e3_cell_end=5, e3_build_bin=0, e3_build_cand=0, e3_build_list_end=0, e3_build_empty=0, e3_build_next=3 * len(J) + 7 + 3)
		for Z in J:
			K = pt_e3(O, L, Z)
			N = len(K[1]) if K else 0
			T = MEM.rd(A5 + 8 * (L << W + 1 | Z), 8)
			F['lists'] += 1
			if not K:
				S &= T == 73984
				I['e3_build_bin'] += 15
				I['e3_build_empty'] += 1
				F['empty'] += 1
			else:
				S &= MEM.rd(T, 8) == K[0] & M and [MEM.rd(T + 8 + 4 * ac, 4) for ac in range(N + 1)] == [ad << b for ad in K[1]] + [1 << 31]
				I['e3_build_bin'] += 20 + 5 * (N - Y)
				I['e3_build_cand'] += 9 * N
				I['e3_build_list_end'] += 6
			Y = N
		U = {aa: (P.get(aa, 0), ab) for aa, ab in I.items() if P.get(aa, 0) != ab}
		F['count_dev'] += bool(U)
		if U:
			F.setdefault('dev_ex', U)
		F['bad'] += not S
	A.use()
	F['ok'] = F['bad'] == 0 and F['count_dev'] == 0 and (F['cells'] > 0)
	return F

def BX(O, A):
	F = A.sym
	pt_bmem(O, A)
	D = F['CHK_K1']
	B = []
	for G, H, I in (('O_K1', D, 0), ('O_K1', D + 1, 1), ('O_EK1', (1 << 39) - 1, 3), ('O_EK2', (1 << 39) - 1, 5), ('O_GW0', 1 << 63, 4)):
		pt_bmem(O, A)
		MEM.wr(ORBA + F[G], 8, H)
		A9(A, 'pt_orbit_check')
		B.append(R[0] == I)
	pt_bmem(O, A)
	A9(A, 'pt_orbit_check')
	B.append(R[0] == 0)
	return dict(ok=all(B), cases=len(B), CHK_K1=D)
BZ = int(round(1764 * 568.83 ** 2 * ledger_tables.G_SC))

def AM(txt, seg=None, mac=None):
	H = re.compile('^\\s+[a-z][a-z0-9.]*\\b')
	E = []
	C = None
	D = 0
	for F in txt.split('\n'):
		A = F.strip()
		if A[:6] == '//@seg':
			C = A.split()[1]
			continue
		if A[:6] == '//@end':
			C = None
			continue
		if A.startswith('.macro '):
			D = A.split()[1]
		elif A == '.endm':
			D = 0
		B = F.split('//', 1)[0].rstrip()
		if (seg and C == seg or (mac and D == mac)) and B.strip() and (not B.endswith(':')) and (not B.strip().startswith('.')) and H.match(B):
			E.append(B.strip())
	return E

def CN(txt):
	F = re.compile('^\\s+[a-z][a-z0-9.]*\\b')
	C = {}
	A = None
	for E in txt.split('\n'):
		D = E.strip()
		if D[:6] == '//@seg':
			A = D.split()[1]
			C.setdefault(A, 0)
			continue
		if D[:6] == '//@end':
			A = None
			continue
		B = E.split('//', 1)[0].rstrip()
		if A is None or not B.strip() or B.endswith(':') or B.strip().startswith('.'):
			continue
		if F.match(B):
			C[A] += 1
	return C

def Ax(d, fn='kernels_pt.s', txt=None, H=None):
	K = txt
	H = H or checks_lattice.HT_NEW
	C = K if K is not None else checks_pt_aux.ko(d + '/' + fn).read()
	B = CN(C)
	L = checks_lattice.count_kernel_segments(d + '/' + fn) if K is None else None
	R = AM(C, 'node_L2')
	M = 1 + next((A for A, B in h(R) if B.startswith('tbnz')))
	O = B['handoff3a'] + B['handoff3b'] + B['handoff3c']
	A = dict(row=B['row_disp'], node_L2=B['node_L2'], last_tail=B['null_last'], node=B['node_L2'] + B['null_last'], hand_segments=O, sentinel=M, exit=B['l3_exit'], jump_in=1, hand=1 + O + M + B['l3_exit'], empty_patch=B['node_L2'] + B['row_disp'] + B['null_last'])
	A['tails_are_the_segments'] = AM(C, mac='ROWDISP') == AM(C, 'row_disp') and AM(C, 'null_last') == ['b .Lp_top2'] and (AM(C, 'null_nl') == AM(C, 'row_disp')) and (' b .Lp_top2\n .endif\n .endm\n .macro LBLT' in C)
	F = I = 0
	for P in checks_pt_aux.ko(d + '/kernels_v32.s'):
		J = P.strip()
		if J.startswith('//@seg'):
			I = J.split()[1] == 'body_3'
			continue
		if J.startswith('//@end'):
			I = 0
		if I and J.startswith('stp x6, x7, [sp, #336]'):
			F = 1
		if I and F and re.match('\\s+[a-z][a-z0-9.]*\\b', P.split('//', 1)[0].rstrip()):
			F += 1
	A['removed_old_handoff_lines'] = F - 1 if F else 0
	A['l3_counted'] = checks_lattice.fp_prices_from_kernels(d + '/kernels_v32.s')[0][2] - A['removed_old_handoff_lines'] + A['hand']
	A['pkg_counter_agrees'] = L is None or all((L.get(A, 0) == B for A, B in B.items()))
	A['charged'] = dict(row=H['PRICE_ROW'], cand=H['PRICE_CAND'], hand=H['PRICE_HAND'], source='v20_lat_b2.HT_NEW')
	A['ok'] = bool(A['row'] == H['PRICE_ROW'] and A['node'] == H['PRICE_CAND'] and (A['hand'] == H['PRICE_HAND']) and (A['empty_patch'] == A['node'] + A['row']) and (A['removed_old_handoff_lines'] == checks_lattice.PT_OLD_HAND) and (A['l3_counted'] == checks_lattice.FP_CL[2] - checks_lattice.PT_OLD_HAND + H['PRICE_HAND']) and A['pkg_counter_agrees'] and A['tails_are_the_segments'])
	A['segment_ops'] = {aa: ab for aa, ab in sorted(B.items()) if aa[:2] in ('ha', 'no', 'ro', 'l3', 'nu')}
	return A

def pt_gen(pb):
	pass
	C = ledger
	A = (1 << pb) + 1
	while 1:
		if checks_algebra._isp(A):
			D = checks_lattice._find_root_h(A)
			if D is not None:
				P = checks_lattice._eval_poly(C.W_COEFFS, D, A)
				J = -((C.U_BN254 + 1) % A * P + 2) % A
				if J != 0:
					K = checks_lattice._sqrt_mod(pow(J, -1, A), A)
					if K > 0:
						break
		A += 2
	Q = pow(3, -1, A)
	E = [1]
	for R in range(5):
		E.append(E[-1] * D % A)
	L = [sum((C.ZK_NUM[aa][A] * E[A] for A in range(6))) * Q % A for aa in range(6)]
	M = L + [-K * ab % A for ab in L]
	S = pow(M[0], -1, A)
	F = [[A] + [0] * 11]
	for N in range(1, 12):
		I = -M[N] * S % A
		if I > A // 2:
			I -= A
		F.append([I if ac == 0 else 1 if ac == N else 0 for ac in range(12)])
	R, T, U = checks_descent.bareiss_lll_12d(F, checks_pt_aux.G6, 1764, 1000, False, 9, 10, (99, 100), True)
	return (A, F, T, U, BZ)

def DM(orbs, k):
	A = orbs
	D = sorted(range(len(A)), key=lambda i: A[i][0])
	E = len(D)
	return [A[D[min(E - 1, (2 * aa + 1) * E // (2 * k))]] for aa in range(k)] if k > 1 else [A[D[E // 2]]]

def DN(A):
	D = A.sym['NMAXPOS']
	E = A.mac['CHAFL'][1]
	F = next((A for A in A.mac['CHAFAM'][1] if A[0] == 'r'))
	return bool([aa[1] for aa in A.dq] == [('8', '0'), ('8', '1'), ('9', '0'), ('9', '1')] and [ab[1] for ab in E] == ['CHAFAM \\f, \\ell, %d' % ac for ac in range(7)] and (O(F[1], A.sym) == D) and (A.da.get('ct_base') == (0, 0, 0)) and (A.da.get('cha_null') == (0, 0, 4)) and (A.da.get('famof_tab') == (2, 0, 4)) and (len(A.by) == 8) and (A.by[7] == 255))

def CO(A):
	return all((A.sym.get(B) == C for B, C in V.items())) and DN(A)

def AN(t, q, ks):
	for A in ks:
		t[A] = t.get(A, 0) + q[A]

def CP(orbs):
	A = dict(pt_gate_pct=PT_GATES[PT_G] / 100, stor_bound_eps_or_max_pct=float(ledger_tables.EPS_OR_MAX) * 100, ok=Fr(PT_GATES[PT_G], 10000) == ledger_tables.EPS_OR_MAX)
	return (A, dict(orbit_T_is_production=all((A[4] == BZ for A in orbs)), ok=all((A[4] == BZ for A in orbs))))

def pt_light(d, orbs=None):
	try:
		return DO(d, orbs)
	except Exception as B:
		return dict(ok=False, error=type(B).__name__ + ': ' + str(B)[:300], prices=dict(ok=False))

def DO(d, orbs=None, n1=15, n2=4):
	M = orbs
	pass
	e = checks_pt_aux.main()['delta1_levels_11_to_2']
	assert Fr(PT_D1, 1 << 64) >= Fr(e) * (1 + Fr(1, 1 << 50)), 'PT_D1 below fd_bounds delta1'
	F = time.time()
	d = str(d)
	m = M is None and len(checks_lattice.PT_ORB) == 256
	M = M or list(checks_lattice.PT_ORB) or [pt_gen(ab) for ab in (47, 54, 60)]
	A = dict(geometry=dict(V), orbits=len(M))
	J = {}
	A['fd_delta1'] = e
	A['gate'], A['T'] = CP(M)
	A['cert'] = p = CC(M)
	J['cert'] = time.time() - F
	F = time.time()
	A['prices'] = q = Ax(d)
	J['prices'] = time.time() - F
	F = time.time()
	K = A4(checks_pt_aux.ko(d + '/kernels_pt.s').read(), ext=('.Ltop_3', 'pt_l3_next'), sink=1)
	r = pt_kv(K)
	J['asm'] = time.time() - F
	F = time.time()
	H = dict(nodes=0, E=0, N=0, miss=0, over=0, rows=0, cands=0, maxover_ppm=0, empty_nodes=0, cands_P=0, rows_P=0, rows_exec=0, per_orbit=[])
	for f, u in h(DM(M, 3)):
		O = pt_orb(u)
		A9, (b, g), w = pt_cert(O['d'], O['lam'], O['T'], gate=1 << 64)
		j = CE(O, n1, 1 + f)
		X = Ao(O, j, b, kv=r)
		AN(H, X, ('nodes', 'E', 'N', 'miss', 'over', 'rows', 'cands', 'empty_nodes', 'cands_P', 'rows_P', 'rows_exec'))
		H['maxover_ppm'] = max(H['maxover_ppm'], X['maxover_ppm'])
		H['per_orbit'].append(dict(log2p=round(log2(O['p']), 2), eps_cert_pct=round(b * 100 / g, 4), E=X['E'], size_biased=[X['unweighted_size_biased_sample'][ad] for ad in ('rows', 'cands', 'extra')], ok=X['ok']))
		if f == 1:
			R, y, c, A0 = (O, b, j, w)
	H['ok'] = H['miss'] == 0 and H['over'] == 0 and (H['E'] > 0) and all((A['ok'] for A in H['per_orbit']))
	A['t1'] = BP(H)
	A['orbit'] = dict(log2p=round(log2(R['p']), 3), eps_cert_pct=round(y * 100 / g, 5), checks=A0)
	J['t1'] = time.time() - F
	F = time.time()
	A['t2'] = A3 = Z(R, K, c[:n2], 8)
	A['t2']['geometry_matches_file'] = A5 = CO(K)
	A['t2_e9'] = A6 = Z(R, K, c[:2], 9, p0=EBB + 16384 - 24)
	J['t2'] = time.time() - F
	F = time.time()
	Ab['NMAXPOS'] = 7
	try:
		A['t2_chunked'] = k = Z(R, K, c[:2], 8)
		k['nmaxpos'] = 7
	finally:
		Ab.clear()
	J['t2_chunked'] = time.time() - F
	F = time.time()
	Y = random.Random(5)
	A7 = [(Y.choice([0, 1, Y.randrange(1024), 1023]), Y.randrange(1 << DP(K))) for aa in range(2)]
	S = A4(checks_pt_aux.ko(d + '/kernels_pt.s').read(), ext=('.Ltop_3', 'pt_l3_next'))
	A['t3'] = dict(gate=BX(R, S), pairs=Av(R, S, A7), e3=BV(R, S, [Y.randrange(1 << S.sym['NF3'])], [Y.randrange((1 << S.sym['EBITS']) + 1) for ac in range(8)]))
	A['t3']['ok'] = all((A['ok'] for A in A['t3'].values()))
	J['t3'] = time.time() - F
	if m:
		pass
		F = time.time()
		A['fallback'] = checks_pt_aux.pp_light(d, K.sym['CHK_K1'])
		J['fallback'] = time.time() - F
	A['mnemonics_executed'] = sorted(K.used | S.used)
	A['seconds'] = dict(((A, round(B, 3)) for A, B in J.items()))
	A['ok'] = bool(p['ok'] and q['ok'] and H['ok'] and A3['ok'] and A6['ok'] and k['ok'] and A5 and A['gate']['ok'] and A['T']['ok'] and A['t3']['ok'] and (A['fallback']['ok'] if A.get('fallback') else 1))
	return A

def DP(A):
	return A.sym['NF']
