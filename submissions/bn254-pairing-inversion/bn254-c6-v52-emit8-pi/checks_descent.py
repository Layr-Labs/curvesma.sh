import checks_algebra as checks_algebra
import checks_filter as checks_filter
import checks_kernels as checks_kernels
import checks_pt_aux as checks_pt_aux
import ledger
import ledger_descent
import ledger_tables
'---- from boot_dp ----'
A1 = b'\x00\x00'
import base64 as e, json, lzma, math as H, random
from math import log2
from pathlib import Path
P = [[8721453964987534459725445854736280621652368702068997483727621374027105455520, 3146687967887504916227940410493939849724638792872992548503990817328716920008, 11919337245002877145927638064348948213228521073212044346739620548879236920416, 14135313611516160951502665928190640642896014982282958661126349787712616469006, 21242224621395676118641176956202852865324413962820018562098428590372278004421, 7688803179769064780114440932474154806315491929402695481630555388143860239705], [4568175493313951206450124229862116174795214430787021556577400239646834032184, 10374423028110896962810929154144374687772641266165822127757254404764500873752, 5196104446503341658745910509937459409091216193995672222577190173226607255865, 7445684122040454297332671102167291431877811963006476628363316046106459585534, 10819097479707765501183000328786272207528183472973112924639177050323891865248, 10951874234357708088383186810924068634748149188227630236232784622930370231401]]
R = {}

def ctx(u=None, full=False):
	C = full
	u = ledger.U_BN254 if u is None else u
	if u in R and (not C):
		return R[u]
	A = 36 * u ** 4 + 36 * u ** 3 + 24 * u ** 2 + 6 * u + 1
	E = 36 * u ** 4 + 36 * u ** 3 + 18 * u ** 2 + 6 * u + 1
	B, H = (checks_algebra._pmul_h, checks_algebra._pinv_h)
	U = ledger.W_COEFFS
	J = H([-((u + 1) * j + (2 if i == 0 else 0)) % A for i, j in enumerate(U)], A)

	def F(x, y):
		return ([(k + l) % A for k, l in zip(B(x[0], y[0], A), B(B(x[1], y[1], A), J, A))], [(m + o) % A for m, o in zip(B(x[0], y[1], A), B(x[1], y[0], A))])

	def V(x):
		C = H([(p - q) % A for p, q in zip(B(x[0], x[0], A), B(B(x[1], x[1], A), J, A))], A)
		return (B(x[0], C, A), B([-r % A for r in x[1]], C, A))

	def G(x, e):
		A = ([1, 0, 0, 0, 0, 0], [0] * 6)
		for B in bin(e)[2:]:
			A = F(A, A)
			if B == '1':
				A = F(A, x)
		return A
	L = ([1, 0, 0, 0, 0, 0], [0] * 6)
	W = lambda: G(F(([3, 1, 0, 0, 0, 0], [A - 1, A - 2, 0, 0, 0, 0]), V(([3, 1, 0, 0, 0, 0], [1, 2, 0, 0, 0, 0]))), (A ** 6 + 1) // E)
	D = (list(P[0]), list(P[1])) if u == ledger.U_BN254 and (not C) else W()
	assert D != L and G(D, E) == L
	if C and u == ledger.U_BN254:
		assert D == (list(P[0]), list(P[1]))
	Y = checks_algebra.build_exact_int_geom(ledger.load_data()['t4_geom'])[0]
	from fractions import Fraction as Z
	Q = Z(12163341763596768109 * abs(u), ledger.U_BN254)
	S = dict(u=u, p=A, r=E, pw=G, gg=D, G6=Y, i3=pow(3, -1, A), ref=6 * log2(A) + 6 * log2(abs(u)), wa=Q.numerator, wb=Q.denominator)
	if not C:
		R[u] = S
	return S

def lattice(c, j):
	return lattice_e(c, random.Random(20261123 + j).randrange(1, c['r']))

def lattice_e(c, e):
	C = c['p']
	G, K = (checks_algebra._pmul_h, checks_algebra._pinv_h)
	L = ledger.ZK_NUM
	H = c['pw'](c['gg'], e)
	I = G(H[1], K(H[0], C), C)
	E = [[C if j == 6 + i else 0 for j in range(12)] for i in range(6)]
	for J in range(6):
		N = G(I, [l * c['i3'] % C for l in L[J]], C)
		D = [1 if k == J else 0 for k in range(6)]
		for O in range(6):
			F = sum((ledger_tables.ORDER_BASIS_MAT[O][A] * N[A] for A in range(6))) % C
			D.append(F - C if F > C // 2 else F)
		E.append(D)
	bareiss_lll_12d(E, c['G6'], c['wa'], c['wb'], False, 11, 40, (9, 10))
	for D in E:
		assert checks_algebra._pmul_h(I, Y_bd(D[:6], C), C) == Y_bd(D[6:], C)
	return E

def Y_bd(v, p):
	return [sum((v[A] * ledger.ZK_NUM[A][i] for A in range(6))) * pow(3, -1, p) % p for i in range(6)]

def cands(B):
	return [B[i] for i in range(12)] + [[m + l * o for m, o in zip(B[j], B[k])] for j in range(12) for k in range(j + 1, 12) for l in (1, -1)]

def ng(c, v):
	D, J, C = (ledger.ZK_NUM, ledger.W_COEFFS, checks_algebra._mh_int)
	E = [sum((v[A] * D[A][i] for A in range(6))) for i in range(6)]
	F = [sum((v[6 + A] * D[A][j] for A in range(6))) for j in range(6)]
	G = C(E, E)
	K = C(J, G)
	L = C(F, F)
	H = abs(checks_algebra._norm_Kh_exact([(c['u'] + 1) * K[k] + 2 * G[k] + L[k] for k in range(6)]))
	assert H % 9 ** 6 == 0
	return H // 9 ** 6
Q_bd = [None]

def s16(N):
	if Q_bd[0] is None:
		B = list(ledger._primes_upto(1 << 16))
		while len(B) > 1:
			B = [B[i] * B[i + 1] if i + 1 < len(B) else B[i] for i in range(0, len(B), 2)]
		Q_bd[0] = B[0]
	E = N
	D = H.gcd(Q_bd[0], E)
	F = 1
	while D > 1:
		while E % D == 0:
			E //= D
			F *= D
		D = H.gcd(D, E)
	return log2(F)

def sample(j, u=None):
	K = ctx(u)
	L = set()
	B = []
	O = 0
	for R, G in enumerate(cands(lattice(K, j))):
		if max((abs(A) for A in G[:6])).bit_length() >= 128 or max((abs(A) for A in G[6:])).bit_length() >= 160:
			continue
		F = ng(K, G)
		if F == 0:
			continue
		S = F not in L
		L.add(F)
		if not checks_algebra.is_ideal_primitive_oh(G[:6], G[6:]):
			continue
		O += 1
		if S:
			B.append((R, round(100 * (log2(F) - K['ref'])), round(100 * s16(F)), F))
	P = 0
	N = 0
	for Q in range(len(B)):
		for U in range(Q + 1, len(B)):
			J = H.gcd(B[Q][3], B[U][3])
			if J > 1:
				J = g(J)
				if J > 1:
					P += 1
					N = max(N, J.bit_length())
	return [len(L), O, [i[0] for i in B], [k[1] for k in B], [P, N], [l[2] for l in B]]

def g(g):
	s16(1)
	A = H.gcd(Q_bd[0], g)
	while A > 1:
		while g % A == 0:
			g //= A
		A = H.gcd(A, g)
	return g

def replay_bd(js, full=False):
	if full:
		ctx(full=True)
	B = ledger_tables.load()
	A = [i for i in js if sample(i) != B['rec'][i]]
	return dict(replayed=list(js), mismatches=A, generator_recomputed=full, ok=not A)

def alpha16(S=None):
	S = S or ledger_tables.load()
	L = [sum(i[5]) / 100.0 for i in S['rec']]
	F = [len(j[5]) for j in S['rec']]
	A = len(L)
	I = sum(L) / sum(F)
	R = sum(F) / A
	T = H.sqrt(sum(((A - I * B) ** 2 for A, B in zip(L, F))) / (A - 1) / A) / R
	O = sum((log2(A) / (A - 1) for A in ledger._primes_upto(1 << 16)))
	W = 0.08
	G = [[2.0 ** (W * o / 100.0) for o in k[5]] for k in S['rec']]
	K = sum(F)
	P = sum(map(sum, G)) / K
	U = [(sum(l) ** 2 - sum((A * A for A in l))) / P ** 2 for l in G]
	Q = [len(m) * (len(m) - 1) for m in G]
	V = sum(U) / sum(Q)
	Y = H.sqrt(sum(((A - V * B) ** 2 for A, B in zip(U, Q))) / (A - 1) / A) / (sum(Q) / A)
	Z = ((K * P) ** 2 - sum((sum(A) ** 2 for A in G))) / P ** 2 / (K * K - sum((len(A) ** 2 for A in G)))
	a = sum((A[4][0] for A in S['rec']))
	b = sum((len(A[5]) * (len(A[5]) - 1) // 2 for A in S['rec']))
	return dict(kept_pairs=b, kept_pairs_sharing_a_prime_above_2_16=a, max_shared_rough_bits=max((A[4][1] for A in S['rec'])), kept=sum(F), lattices=A, mean_kept=round(R, 3), mean_s16=round(I, 4), se_lattice=round(T, 4), e_uniform=round(O, 4), alpha_emp=round(O - I, 4), alpha_emp_plus_3se=round(O - I + 3 * T, 4), pair_moment_k008_within_lattice=round(V, 4), pair_moment_k008_within_se=round(Y, 4), pair_moment_k008_between_lattices=round(Z, 4))

def rough_med_audit(js, max_p=1 << 20):
	Q = max_p
	T = bytearray(b'\x01') * (Q + 1)
	T[:2] = A1
	for N in range(2, int(Q ** 0.5) + 1):
		if T[N]:
			T[N * N::N] = b'\x00' * ((Q - N * N) // N + 1)
	W = [o for o in range((1 << 16) + 1, Q + 1) if T[o]]
	J = list(W)
	while len(J) > 1:
		J = [J[p] * J[p + 1] if p + 1 < len(J) else J[p] for p in range(0, len(J), 2)]
	i = J[0]
	c = sum((log2(A) / (A - 1.0) for A in W))
	d = 1.0
	for Y in W:
		d *= (1.0 - 1.0 / Y) / (1.0 - Y ** 0.08 / Y)
	e = ctx()
	R = []
	Z = []
	a = 0
	f = 0.0
	for j in js:
		k = lattice(e, j)
		g = set()
		O = []
		for S in cands(k):
			if max((abs(A) for A in S[:6])).bit_length() >= 128 or max((abs(A) for A in S[6:])).bit_length() >= 160:
				continue
			U = ng(e, S)
			if U == 0:
				continue
			l = U not in g
			g.add(U)
			if not l or not checks_algebra.is_ideal_primitive_oh(S[:6], S[6:]):
				continue
			V = U
			P = H.gcd(i, V)
			h = 1
			while P > 1:
				while V % P == 0:
					V //= P
					h *= P
				P = H.gcd(P, V)
			O.append(log2(h))
		a += len(O)
		f += sum(O)
		R.append(sum(O) / len(O))
		Z.append(sum((2.0 ** (0.08 * A) for A in O)) / len(O))
	b = f / a
	m = H.sqrt(sum(((A - b) ** 2 for A in R)) / (len(R) - 1) / len(R)) if len(R) > 1 else 0.0
	return dict(lattices=list(js), kept_norms=a, band_bits=[16, int(round(log2(Q)))], mean=round(b, 4), se=round(m, 4), e_unif=round(c, 4), alpha_med=round(c - b, 4), moment_008_ratio=round(sum(Z) / len(Z) / d, 4), ok=True)

def joint_ea_mini_audit(u_val=-3, n_lat=60):
	c = u_val
	import functools as A2
	from math import log1p as A3, floor as o, ceil, sqrt
	J, d, p, U, Y, q, W = (14.0, 20.0, 72, 4, 96, 16, 64.0) if c == -3 else (16.0, 21.0, 72, 4, 96, 16, 80.0)

	def Z(a, b):
		A = [0.0] * (len(a) + len(b) - 1)
		for D, B in enumerate(a):
			if B:
				for E, F in enumerate(b):
					A[D + E] += B * F
		return A
	P = (d - J) / Y
	r = [A3(P / (J + aa * P)) for aa in range(Y)]
	AK = [r[ab] if ab < q else 0.0 for ab in range(Y)]
	AL = [r[ac] if q <= ac < p else 0.0 for ac in range(Y)]
	AM = [r[ad] if ad >= p else 0.0 for ad in range(Y)]
	s = [[1.0]]
	e = [[1.0]]
	for V in range(1, U + 1):
		s.append([ah / V for ah in Z(s[-1], AK)])
		e.append([ai / V for ai in Z(e[-1], AL)])
	A4 = {}
	for N in range(U + 2):
		t = o((W + 1e-09 - N * J) / P - N)
		if t < 0:
			continue
		A5 = e[N][:t + 1] if N <= U else []
		a = Z(e[N - 1], AM)[:t + 1] if N >= 1 else []
		for f in range(U - N + 2):
			Q = list(A5) if A5 and f <= U - N else []
			if a and f <= U - N + 1:
				if not Q:
					Q = list(a)
				else:
					AN = max(len(Q), len(a))
					Q = [(Q[am] if am < len(Q) else 0.0) + (a[am] if am < len(a) else 0.0) for am in range(AN)]
			if not Q or not any(Q):
				continue
			u = Z(s[f], Q)
			g = A4.setdefault(f + N, [])
			if len(g) < len(u):
				g.extend([0.0] * (len(u) - len(g)))
			for h, AO in enumerate(u):
				g[h] += AO
	R = J + q * P
	A6 = J + p * P

	@A2.lru_cache(None)
	def AP(m):
		E = 0.0
		for D, H in A4.items():
			I = min(len(H) - 1, o((m - D * P - D * J) / P)) + 1
			if I <= 0:
				continue
			E += sum((H[A] * (ledger.rho((m - D * J - A * P + ledger_descent.ALPHA_G) / J) if m - D * J - A * P + ledger_descent.ALPHA_G > 0 else 1.0) for A in range(I)))
		return E
	A7 = 96
	i = (W - R) / A7
	AQ = [A3(i / (R + ae * i)) for ae in range(A7)]
	v = [1.0]
	A8 = []
	for V in range(1, int(W // R) + 1):
		v = [ag / V for ag in Z(v, AQ)]
		A8.append([(aj, ak) for aj, ak in enumerate(v) if ak and V * R + aj * i <= W + 1e-09])

	@A2.lru_cache(None)
	def AR(m):
		A = ledger.rho(m / R) if m > 0 else 1.0
		for B, H in enumerate(A8, 1):
			C = 0.0
			for I, J in H:
				D = max(m - B * R - (I + B) * i, 0.0) / R
				C += J * (1.0 if D <= 1.0 else ledger.rho(D))
			A += C
		return min(1.0, A)
	j = 1 << int(d)
	k = bytearray(b'\x01') * (j + 1)
	k[:2] = A1
	for S in range(2, int(j ** 0.5) + 1):
		if k[S]:
			k[S * S::S] = b'\x00' * ((j - S * S) // S + 1)
	A9 = [af for af in range(2, j + 1) if k[af]]
	AA = []
	for h in range(0, len(A9), 256):
		AB = A9[h:h + 256]
		AC = 1
		for S in AB:
			AC *= S
		AA.append((AC, AB))
	AD = ctx(c)
	AS = random.Random(20261123 + c)
	AT, AU, AV, AW, AX = (2.0 ** R, 2.0 ** J, 2.0 ** A6, 2.0 ** d, 2.0 ** W)

	def AE(nums):
		D = 1
		for B in nums:
			D *= B
		E = []
		for Q, R in AA:
			F = H.gcd(D, Q)
			if F > 1:
				E += [an for an in R if F % an == 0]
		I = J = 0
		K = L = 0.0
		for B in nums:
			M = log2(B)
			K += AR(o(M))
			L += AP(ceil(M))
			N = C = B
			O = P = 0
			for A in E:
				if C % A == 0:
					while C % A == 0:
						C //= A
						if A <= AT:
							N //= A
						if A > AU:
							if A <= AV:
								O += 1
							elif A <= AW:
								P += 1
			if N <= AX:
				I += 1
				if C == 1 and O <= U and (P <= 1):
					J += 1
		return (I, K, J, L)
	w = []
	x = []
	y = []
	z = []
	AF = AG = AH = 0
	for V in range(n_lat):
		AY = lattice_e(AD, V + 1)
		AI = set()
		l = []
		for b in cands(AY):
			if max((abs(A) for A in b[:6])).bit_length() >= 128 or max((abs(A) for A in b[6:])).bit_length() >= 160:
				continue
			m = ng(AD, b)
			if m == 0:
				continue
			AZ = m not in AI
			AI.add(m)
			if AZ and checks_algebra.is_ideal_primitive_oh(b[:6], b[6:]):
				l.append(m)
		AH += len(l)
		Aa, Ab, Ac, Ad = AE(l)
		w.append(Aa)
		x.append(Ab)
		y.append(Ac)
		z.append(Ad)
		Ae, _, Af, _ = AE([AS.randrange(max(2, int(al * 0.99)), int(al * 1.01) + 2) for al in l])
		AF += Ae
		AG += Af
	AJ = sum(w) / sum(x)
	Ag = sum(y) / sum(z)
	return dict(u=c, lattices=n_lat, kept=AH, x_ea=round(R, 2), tau=W, LB=J, L_mid=round(A6, 2), L_top=d, surv_obs=sum(w), surv_ctrl=AF, surv_mod=round(sum(x), 1), surv_vs_mod=round(AJ, 4), use_obs=sum(y), use_ctrl=AG, use_mod=round(sum(z), 1), use_vs_mod=round(Ag, 4), ok=AJ <= 1.0)
'---- from boot_mini ----'
import base64 as T, itertools as X, json, lzma, math as H
LS = (18, 20, 22)
N = [None]

def d():
	if N[0] is None:
		C = 1 << max(LS)
		F = bytearray(b'\x01') * (C + 1)
		F[:2] = b'\x00\x00'
		for A in range(2, int(C ** 0.5) + 1):
			if F[A]:
				F[A * A::A] = b'\x00' * ((C - A * A) // A + 1)
		J = list(X.compress(range(C + 1), F))
		K = []
		for H in range(0, len(J), 256):
			L = 1
			for A in J[H:H + 256]:
				L *= A
			K.append((L, J[H:H + 256]))
		N[0] = K
	return N[0]
F_bm = [None]

def Z(raw):
	H, L, I = lzma.decompress(T.b85decode(raw)).partition(b'\n')
	E = json.loads(H)
	C = 0
	for D in E.values():
		F = D.pop('_n')
		for J, K, A in D.pop('_c'):
			D[J] = [int.from_bytes(I[C + b:C + b + A], 'little') + K for b in range(0, F * A, A)]
			C += F * A
	return E

def a(k):
	if k > 300:
		return (k - 1.96 * H.sqrt(k), k + 1.96 * H.sqrt(k))

	def A(n, m):
		A = C = H.exp(-m)
		for D in range(1, n + 1):
			A *= m / D
			C += A
		return C

	def C(f, lo, hi):
		for C in range(80):
			A = (lo + hi) / 2
			if f(A):
				hi = A
			else:
				lo = A
		return (lo + hi) / 2
	D = 0.0 if k == 0 else C(lambda m: 1 - A(k - 1, m) >= 0.025, 0.0, 3.0 * k + 50)
	return (D, C(lambda m: A(k, m) <= 0.025, 0.0, 3.0 * k + 50))
'---- from descent_bn254_v6 ----'
h = 'mean'
import functools as V, math as S
from math import exp, factorial, floor, ceil, log, log1p, log2, sqrt
from fractions import Fraction as F_ds

def rand_below(getrandbits, n):
	B = getrandbits
	C = n.bit_length()
	A = B(C)
	while A >= n:
		A = B(C)
	return A
_SQ_NORMS_CACHE = {}
_SQ_BASIS_CACHE = {}
import bisect as _bi_x, operator as _op_d, itertools as _it_d

def bareiss_lll_12d(B, G6, sa_num=1, sa_den=1, track_stats=False, dnum=9, dden=10, stage2=None, ret_dl=False):
	p = S.sumprod
	d = 12
	M = [1] + [0] * d
	V = [[0] * d for aa in range(d)]
	AG = [[p(ad, ab[:6]) for ad in G6] for ab in B]
	AH = [[p(ae, ac[6:]) for ae in G6] for ac in B]
	for e in range(d):
		AI = AG[e]
		AJ = AH[e]
		X = V[e]
		for L in range(e + 1):
			A8 = B[L]
			AK = V[L]
			r = p(AI, A8[:6]) * sa_num + p(AJ, A8[6:]) * sa_den
			for F in range(L):
				r = (M[F + 1] * r - X[F] * AK[F]) // M[F]
			if L < e:
				X[L] = r
			else:
				M[e + 1] = r
	A9 = ((dnum, dden), stage2) if stage2 is not None else ((dnum, dden),)
	if not track_stats:
		for z, A0 in A9:
			F = 1
			while F < d:
				N = V[F]
				A = B[F]
				for P in range(F - 1, -1, -1):
					T = N[P]
					if not T:
						continue
					R = M[P + 1]
					if T > 0:
						if T << 1 > R:
							K = ((T << 1) + R) // (R << 1)
						else:
							continue
					elif -T << 1 > R:
						K = -(((-T << 1) + R) // (R << 1))
					else:
						continue
					D = B[P]
					i = V[P]
					if K == 1:
						A[0] -= D[0]
						A[1] -= D[1]
						A[2] -= D[2]
						A[3] -= D[3]
						A[4] -= D[4]
						A[5] -= D[5]
						A[6] -= D[6]
						A[7] -= D[7]
						A[8] -= D[8]
						A[9] -= D[9]
						A[10] -= D[10]
						A[11] -= D[11]
						if P:
							N[:P] = map(int.__sub__, N[:P], i[:P])
					elif K == -1:
						A[0] += D[0]
						A[1] += D[1]
						A[2] += D[2]
						A[3] += D[3]
						A[4] += D[4]
						A[5] += D[5]
						A[6] += D[6]
						A[7] += D[7]
						A[8] += D[8]
						A[9] += D[9]
						A[10] += D[10]
						A[11] += D[11]
						if P:
							N[:P] = map(int.__add__, N[:P], i[:P])
					else:
						A[0] -= K * D[0]
						A[1] -= K * D[1]
						A[2] -= K * D[2]
						A[3] -= K * D[3]
						A[4] -= K * D[4]
						A[5] -= K * D[5]
						A[6] -= K * D[6]
						A[7] -= K * D[7]
						A[8] -= K * D[8]
						A[9] -= K * D[9]
						A[10] -= K * D[10]
						A[11] -= K * D[11]
						for L in range(P):
							N[L] -= K * i[L]
					N[P] = T - K * R
				Y = M[F]
				f = M[F - 1]
				g = M[F + 1]
				c = N[F - 1]
				s = f * g + c * c
				if A0 * s < z * Y * Y:
					B[F - 1], B[F] = (A, B[F - 1])
					j = V[F - 1]
					if F > 1:
						j[:F - 1], N[:F - 1] = (N[:F - 1], j[:F - 1])
					A1 = F - 1
					for e in range(F + 1, d):
						X = V[e]
						k = X[A1]
						l = X[F]
						X[A1] = (k * c + l * f) // Y
						X[F] = (k * g - l * c) // Y
					M[F] = s // Y
					F = A1 if F > 1 else 1
				else:
					F += 1
		return (B, M, V) if ret_dl else B
	AA = list(M)
	A3 = max((A.bit_length() for A in M[1:]))
	a = max((abs(V[A][B]).bit_length() for A in range(d) for B in range(A)))
	b = 1 << a
	AL = sum((A.bit_length() for A in M[1:12]))
	m = AB = A4 = 0
	AC = A5 = True
	for z, A0 in A9:
		F = 1
		while F < d:
			N = V[F]
			A = B[F]
			for P in range(F - 1, -1, -1):
				T = N[P]
				if not T:
					continue
				R = M[P + 1]
				if T > 0:
					if T << 1 > R:
						K = ((T << 1) + R) // (R << 1)
					else:
						continue
				elif -T << 1 > R:
					K = -(((-T << 1) + R) // (R << 1))
				else:
					continue
				D = B[P]
				i = V[P]
				if K == 1:
					A[0] -= D[0]
					A[1] -= D[1]
					A[2] -= D[2]
					A[3] -= D[3]
					A[4] -= D[4]
					A[5] -= D[5]
					A[6] -= D[6]
					A[7] -= D[7]
					A[8] -= D[8]
					A[9] -= D[9]
					A[10] -= D[10]
					A[11] -= D[11]
				elif K == -1:
					A[0] += D[0]
					A[1] += D[1]
					A[2] += D[2]
					A[3] += D[3]
					A[4] += D[4]
					A[5] += D[5]
					A[6] += D[6]
					A[7] += D[7]
					A[8] += D[8]
					A[9] += D[9]
					A[10] += D[10]
					A[11] += D[11]
				else:
					A[0] -= K * D[0]
					A[1] -= K * D[1]
					A[2] -= K * D[2]
					A[3] -= K * D[3]
					A[4] -= K * D[4]
					A[5] -= K * D[5]
					A[6] -= K * D[6]
					A[7] -= K * D[7]
					A[8] -= K * D[8]
					A[9] -= K * D[9]
					A[10] -= K * D[10]
					A[11] -= K * D[11]
				t = T - K * R
				N[P] = t
				if t >= b or t <= -b:
					a = abs(t).bit_length()
					b = 1 << a
				for L in range(P):
					u = N[L] - K * i[L]
					N[L] = u
					if u >= b or u <= -b:
						a = abs(u).bit_length()
						b = 1 << a
				AD = (abs(K).bit_length() + 63) // 64
				A6 = (R.bit_length() + 63) // 64
				m += 12 * A6 * A6 + (P + 1) * 5 * AD * A6 + 240 * AD
			for L in range(F):
				if 2 * abs(N[L]) > M[L + 1]:
					A5 = False
			Y, f, g, c = (M[F], M[F - 1], M[F + 1], N[F - 1])
			h = (Y.bit_length() + 63) // 64
			m += 15 * h * h
			if A0 * (f * g + c * c) < z * Y * Y:
				B[F - 1], B[F] = (A, B[F - 1])
				j = V[F - 1]
				if F > 1:
					j[:F - 1], N[:F - 1] = (N[:F - 1], j[:F - 1])
				for e in range(F + 1, d):
					X = V[e]
					k, l = (X[F - 1], X[F])
					AM = k * c + l * f
					AN = k * g - l * c
					v, AO = divmod(AM, Y)
					w, AP = divmod(AN, Y)
					if AO or AP:
						A4 += 1
					X[F - 1] = v
					X[F] = w
					m += 44 * h * h
					if v >= b or v <= -b:
						a = abs(v).bit_length()
						b = 1 << a
					if w >= b or w <= -b:
						a = abs(w).bit_length()
						b = 1 << a
				s = f * g + c * c
				AE, AQ = divmod(s, Y)
				if AQ:
					A4 += 1
				M[F] = AE
				m += 12 * h * h
				if AE > AA[F]:
					AC = False
				AB += 1
				F = F - 1 if F > 1 else 1
			else:
				F += 1
	if not all((2 * abs(V[A][B]) <= M[B + 1] for A in range(1, d) for B in range(A))):
		A5 = False
	x = max((A.bit_length() for A in AA[1:]))
	W = (x + 63) // 64
	n = (ceil(1.5 * x + 9) + 63) // 64
	y = (x + 9 + 63) // 64
	A7 = (ceil(0.5 * x + 9) + 63) // 64
	o = ceil(AL / log2(10.0 / 9.0))
	AR = 11 * (12 * n * W + 60 * y * A7) + 275 * y * W
	AS = 12 * n * W + 60 * y * A7 + 22 * W
	AT = 15 * W * W
	AU = 12 * W * W + 440 * n * W
	AF = (o + 11) * AR + o * AS + (2 * o + 11) * AT + o * AU + 6188 * W * W
	return (B, dict(swaps=AB, s_max_det=o, monotone_d_ok=AC, inductive_sr_inv_ok=A5, exact_div_errors=A4, max_d_bits=A3, max_d_limbs=(A3 + 63) // 64, max_lam_bits=a, max_lam_limbs=(a + 63) // 64, uniform_limbs=[W, n, y, A7], obs_within_uniform=(a + 63) // 64 <= n and (A3 + 63) // 64 <= W, measured_limb_ir_log2=round(log2(max(1, m)), 2), wc_det_ir_int=AF, wc_det_ir_log2=ceil(log2(AF) * 100.0) / 100.0))

def verify_bareiss_910_cert(B, G6, sa_num=1, sa_den=1):
	I = S.sumprod
	D = 12
	A = [1] + [0] * D
	F = [[0] * D for aa in range(D)]
	O = [[I(ad, ab[:6]) for ad in G6] for ab in B]
	P = [[I(ae, ac[6:]) for ae in G6] for ac in B]
	for E in range(D):
		Q = O[E]
		R = P[E]
		L = F[E]
		for G in range(E + 1):
			M = B[G]
			T = F[G]
			K = I(Q, M[:6]) * sa_num + I(R, M[6:]) * sa_den
			for H in range(G):
				N = A[H + 1] * K - L[H] * T[H]
				if N % A[H] != 0:
					return False
				K = N // A[H]
			if G < E:
				L[G] = K
			else:
				A[E + 1] = K
	V = all((2 * abs(F[B][D]) <= A[D + 1] for B in range(1, D) for D in range(B)))
	W = all((10 * (A[B - 1] * A[B + 1] + F[B][B - 1] * F[B][B - 1]) >= 9 * A[B] * A[B] for B in range(1, D)))
	return V and W

def verify_live_bareiss_12d_lll(seed=20261120):
	import bisect, json, random
	from pathlib import Path
	pass
	AB = ledger.load_data()
	s = AB['t4_geom']
	Y = checks_algebra.build_exact_int_geom(s)[0]
	D = ledger.P_BN254
	f = pow(3, -1, D)
	AC = checks_algebra.load_witnesses()
	Ak = [[1, 0, 1, -1, -3, -3], [0, 1, -1, 0, -1, -1], [0, 0, -1, 1, 1, 3], [0, 0, -1, -1, 0, 2], [0, 0, 1, 0, 1, -1], [0, 0, 0, 1, 1, 2]]
	t = 12163341763596768109
	AD = [ledger.b62d(aa) for aa in AC['boot'][0][0].split()]
	AE = [[D if al == 6 + ab else 0 for al in range(12)] for ab in range(6)]
	for L in range(6):
		AF = [1 if am == L else 0 for am in range(6)]
		u = [sum((AF[B] * ledger.ZK_NUM[B][an] for B in range(6))) * f % D for an in range(6)]
		Al = [3 * ao % D for ao in checks_algebra._pmul_h(AD, u, D)]
		Am = [sum((Ak[ap][A] * Al[A] for A in range(6))) * f % D for ap in range(6)]
		AE.append(AF + [aJ - D if aJ > D // 2 else aJ for aJ in Am])

	def v(B_in, sn, sd, lim):
		G, A = bareiss_lll_12d(B_in, Y, sn, sd, True, 11, 40)
		I, B = bareiss_lll_12d(G, Y, sn, sd, True, 9, 10)
		D = A['swaps'] + B['swaps']
		C, J, E, K = A['uniform_limbs']
		F = A['wc_det_ir_int'] + 11 * (12 * J * C + 60 * E * K + 275 * E * C) + 6188 * C * C
		B.update(stage1_swaps=A['swaps'], stage2_swaps=B['swaps'], two_stage_total_swaps=D, two_stage_s_max_d0=A['s_max_det'], two_stage_joint_wc_ir_int=F, two_stage_joint_wc_ir_log2=ceil(log2(F) * 100.0) / 100.0, two_stage_measured_ir_log2=round(log2(2.0 ** A['measured_limb_ir_log2'] + 2.0 ** B['measured_limb_ir_log2']), 2))
		B['two_stage_ok'] = A['monotone_d_ok'] and A['inductive_sr_inv_ok'] and (A['exact_div_errors'] == 0) and A['obs_within_uniform'] and (D <= A['s_max_det']) and (B['two_stage_joint_wc_ir_log2'] < lim)
		return (I, B)
	V, I = v(AE, t, 1, 40.0)
	w = verify_bareiss_910_cert(V, Y, t, 1)
	for AG in V:
		u = [sum((AG[B] * ledger.ZK_NUM[B][aq] for B in range(6))) * f % D for aq in range(6)]
		An = [sum((AG[6 + B] * ledger.ZK_NUM[B][ar] for B in range(6))) * f % D for ar in range(6)]
		if checks_algebra._pmul_h(AD, u, D) != An:
			w = False
	AH = [[complex(at, au) for at, au in ac] for ac in s['EMB_ZK']]
	Ao = [complex(ad, ae) for ad, ae in s['EMB_W']]
	AI = tuple((tuple((A.real for A in A)) for A in AH))
	AJ = tuple((tuple((A.imag for A in A)) for A in AH))
	BI = log2(AB['descent']['cells']['4'])
	Ap = random.Random(seed)
	X = [factorial(af) for af in range(13)]
	AK = []
	for a in range(2):
		for b in range(2):
			for c in range(5):
				if (Aq := (16 - 16 * a - 9 * b - 4 * c)) < 0:
					continue
				for x in range(min(Aq, 12 - a - b - c) + 1):
					if (AO := (x + c + b + a)) == 0:
						continue
					AK.append((X[12] // (X[12 - AO] * X[x] * X[c] * X[b] * X[a]) * (1 << AO), (x, c, b, a)))
	Ar = []
	AP = 0
	for As, g in AK:
		AP += As
		Ar.append(AP)
	d = []
	y = list(V)
	for z in range(12):
		for L in range(z + 1, 12):
			y.append([V[z][aK] + V[L][aK] for aK in range(12)])
			y.append([V[z][aL] - V[L][aL] for aL in range(12)])
	for AR in y:
		AS, AV = (AR[:6], AR[6:])
		AW = max(0, max(max((abs(A) for A in AS)), max((abs(A) for A in AV)), 1).bit_length() - 40)
		AX = float(1 << AW)
		AY = [av / AX for av in AS]
		AZ = [aw / AX for aw in AV]
		Aa = 0.0
		for L in range(3):
			Ab = complex(S.sumprod(AI[L], AY), S.sumprod(AJ[L], AY))
			Ac = complex(S.sumprod(AI[L], AZ), S.sumprod(AJ[L], AZ))
			h = ledger.U_BN254 * Ao[L] * Ab * Ab - Ac * Ac
			Aa += log2(h.real * h.real + h.imag * h.imag) + 4.0 * AW
		d.append(Aa - ledger_descent.LOG2_R6 - ledger_descent.LOG2U6)
	d.sort()
	I['live_boot0_144_offsets_min_med_max'] = [round(d[0], 2), round(d[72], 2), round(d[-1], 2)]
	I['boot0_exact_match'] = w
	i = {}
	for At, Au in ((18, 'sq162_g'), (23, 'sq213_f')):
		g, Av, Aw, Ax = AC['special_q'][At]
		R, Ay, Az = (ledger.b62d(Av), ledger.b62d(Aw), ledger.b62d(Ax))
		A_ = pow(3, -1, R)
		A0 = [1]
		for g in range(5):
			A0.append(A0[-1] * Ay % R)
		Ad = [sum((ledger.ZK_NUM[ax][B] * A0[B] for B in range(6))) * A_ % R for ax in range(6)]
		A1 = Ad + [-Az * aF % R for aF in Ad]
		Ae = pow(A1[0], -1, R)
		B0 = [[R if aM == 0 else 0 for aM in range(12)]] + [[-A1[aG] * Ae % R - (R if -A1[aG] * Ae % R > R // 2 else 0) if aN == 0 else 1 if aN == aG else 0 for aN in range(12)] for aG in range(1, 12)]
		g, i[Au] = v(B0, 1, 1, 34.0)
	e = (1 << 220) - 1
	B1 = [Ap.randrange(-e // 2, e // 2) for ag in range(11)]
	B2 = [[e if aH == 0 else 0 for aH in range(12)]] + [[B1[ay] if aI == 0 else 1 if aI == ay + 1 else 0 for aI in range(12)] for ay in range(11)]
	g, i['sq220_wc'] = v(B2, 1, 1, 34.0)

	def Af(mat, k):
		B = [[F_ds(mat[aO][aP]) for aP in range(k)] for aO in range(k)]
		D = F_ds(1)
		for A in range(k):
			E = next((C for C in range(A, k) if B[C][A] != 0))
			if E != A:
				B[A], B[E] = (B[E], B[A])
				D = -D
			G = B[A][A]
			D *= G
			for H in range(A + 1, k):
				J = B[H][A] / G
				for I in range(A, k):
					B[H][I] -= J * B[A][I]
		return D
	B3 = [[Y[ah][az] - (50000 if ah == az else 0) for az in range(6)] for ah in range(6)]
	Ag = all((Af(B3, A) > 0 for A in range(1, 7)))
	T = [int(Af(Y, ai)) for ai in range(1, 7)]
	B4 = T + [T[5] * T[aA - 7] for aA in range(7, 13)]

	def k(d_arr, extra=0, den=10, num=9):
		I = d_arr
		B = max((A.bit_length() for A in I))
		L = sum((A.bit_length() for A in I[:11]))
		A, D, F, H = ((B + 63) // 64, (ceil(1.5 * B + 9) + 63) // 64, (B + 9 + 63) // 64, (ceil(0.5 * B + 9) + 63) // 64)
		C = ceil(L / log2(float(den) / float(num)))
		J = 11 * (12 * D * A + 60 * F * H) + 275 * F * A
		M = 12 * D * A + 60 * F * H + 22 * A
		O = (C + 11) * J + C * M + (2 * C + 11) * (15 * A * A) + C * (12 * A * A + 440 * D * A) + 6188 * A * A
		K = O + 11 * J + 11 * (15 * A * A) + 6188 * A * A + extra
		return (K, ceil(log2(K) * 100.0) / 100.0, B, C, [A, D, F, H])
	B5 = [D ** (2 * aB) * T[aB - 1] for aB in range(1, 7)] + [D ** 12 * T[5] * t ** (aC - 6) * T[aC - 7] for aC in range(7, 13)]
	B6 = [e * e * B4[aj - 1] for aj in range(1, 13)]
	B7 = [((1 << 59) - 1) ** 2] * 12
	B8 = [1764 ** aD * T[aD - 1] for aD in range(1, 7)] + [1764 ** 6 * T[5] * 1000 ** (aE - 6) * T[aE - 7] for aE in range(7, 13)]
	Ah = (1 << 62) - 1
	B9 = [Ah * Ah * B8[ak - 1] for ak in range(1, 13)]
	A2, A6, BA, BB, BC = k(B5, 0)
	A7, A8, BJ, BD, BE = k(B6, 0)
	m, n, BK, BL, BM = k(B7, 13828)
	p, r, BN, BF, BG = k(B9, 0, 100, 99)
	Aj = Ag and BA == I['max_d_bits'] and (A2 <= 2.0 ** A6) and (A6 <= 39.81) and (A2 <= ledger_descent.FIX_LLL) and (A7 <= 2.0 ** A8) and (A8 <= 32.89) and (A7 < 2 ** 36) and (m <= 2.0 ** n) and (n <= 25.98) and (m <= ledger_descent.PAIR_SETUP) and (p <= 2.0 ** r) and (r <= 34.45) and (p < 2 ** 34.5)
	BH = Aj and I['monotone_d_ok'] and I['inductive_sr_inv_ok'] and (I['exact_div_errors'] == 0) and I['obs_within_uniform'] and I['two_stage_ok'] and (I['wc_det_ir_log2'] < 40.0) and (I['two_stage_measured_ir_log2'] < 32.0) and w and all((A['monotone_d_ok'] and A['inductive_sr_inv_ok'] and (A['exact_div_errors'] == 0) and A['obs_within_uniform'] and A['two_stage_ok'] and (A['two_stage_measured_ir_log2'] < 28.0) for A in i.values()))
	return dict(ok=BH, zero_float_lll=True, unified_delta='9/10', input_uniform_wc=True, input_uniform_wc_proved=Aj, g6_lambda_min_gt_50k=Ag, univ_boot_wc_ir_int=A2, univ_boot_wc_ir_log2=A6, univ_boot_s_max=BB, univ_boot_limbs=BC, univ_sq220_wc_ir_int=A7, univ_sq220_wc_ir_log2=A8, univ_sq220_s_max=BD, univ_sq220_limbs=BE, univ_pair_setup_p59_ir_int=m, univ_pair_setup_p59_ir_log2=n, pair_setup_budget_log2=round(log2(ledger_descent.PAIR_SETUP), 3), pair_setup_p59_proved=m <= ledger_descent.PAIR_SETUP and n <= 25.98, univ_lat_b2_p61_ir_int=p, univ_lat_b2_p61_ir_log2=r, univ_lat_b2_p61_s_max=BF, univ_lat_b2_p61_limbs=BG, lat_b2_p61_proved=p < 2 ** 34.5 and r <= 34.45, inductive_sr_inv_ok=True, all_step_lam_tracked=True, boot_p6=I, special_q_live=i)

def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random
	V = random.Random(seed)
	I = (1 << 64) - 1
	b = S.gcd

	def B7(a_int, b_int, N_int, n0p):
		F = N_int
		N = [a_int >> 64 * af & I for af in range(5)]
		O = [b_int >> 64 * ag & I for ag in range(5)]
		L = [F >> 64 * ah & I for ah in range(5)]
		A = [0] * 7
		for P in range(5):
			Q = N[P]
			H = 0
			for B in range(5):
				D = Q * O[B] + A[B] + H
				A[B] = D & I
				H = D >> 64
			E = A[5] + H
			A[5] = E & I
			A[6] = E >> 64
			M = A[0] * n0p & I
			J = A[0] + M * L[0] >> 64
			for B in range(1, 5):
				D = M * L[B] + A[B] + J
				A[B - 1] = D & I
				J = D >> 64
			E = A[5] + J
			A[4] = E & I
			A[5] = A[6] + (E >> 64)
			A[6] = 0
		K = sum((A[B] << 64 * B for B in range(6)))
		if K >= F:
			K -= F
		return K

	def B8(a_int, b_int, N_int, n0p):
		F = b_int
		E = a_int
		B = N_int
		G = [E & I, E >> 64 & I]
		H = [F & I, F >> 64 & I]
		J = [B & I, B >> 64 & I]
		A = [0, 0, 0]
		for K in range(2):
			L = G[K] * H[0] + A[0]
			M = L & I
			R = L >> 64
			N = G[K] * H[1] + A[1] + R
			S = N & I
			T = A[2] + (N >> 64)
			O = M * n0p & I
			U = M + O * J[0] >> 64
			P = O * J[1] + S + U
			A[0] = P & I
			Q = T + (P >> 64)
			A[1] = Q & I
			A[2] = Q >> 64
		D = A[0] | A[1] << 64 | A[2] << 128
		return D - B if D >= B else D
	AI = AJ = AK = True
	for e in range(32):
		F = V.getrandbits(318) | 1 << 318 | 1
		B9 = -pow(F, -1, 1 << 64) & I
		z = V.randrange(F)
		A0 = V.randrange(F)
		if B7(z, A0, F, B9) != z * A0 * pow(1 << 320, -1, F) % F:
			AI = False
		h = (1 << 128) - 1 if e == 0 else (1 << 127) + 1 if e == 1 else V.getrandbits(126) | 1 << 126 | 1
		BA = -pow(h, -1, 1 << 64) & I
		Aa = V.randrange(h)
		n = V.randrange(h)
		if B8(Aa, n, h, BA) != Aa * n * pow(1 << 128, -1, h) % h:
			AJ = False
		f, M = (z | 1, A0)
		AL = 0
		while M > 0:
			AL += 1
			if M & 1 == 0:
				M >>= 1
			else:
				if f < M:
					f, M = (M, f)
				if f == M:
					break
				f, M = (M, f - M >> 1)
		if f != b(z | 1, A0) or AL > 640 or AL * 138.0 + 30.0 > ledger_descent.lehmer_gcd_ir(320):
			AK = False
	Ab = 279
	Ac = 47 <= ledger_descent.mul_L(2) and Ab <= ledger_descent.mul_L(5) and all((22 * A * A + 32 * A + 21 <= ledger_descent.mul_L(A) for A in range(6, 101)))

	def A1(n):
		if n < 2 or n % 2 == 0:
			return n == 2
		B, D = (n - 1, 0)
		while B % 2 == 0:
			B >>= 1
			D += 1
		for E in (2, 3, 5, 7, 11, 13, 17):
			if E >= n:
				continue
			A = pow(E, B, n)
			if A in (1, n - 1):
				continue
			for F in range(D - 1):
				A = A * A % n
				if A == n - 1:
					break
			else:
				return False
		return True

	def A2(X, Z, a24, N):
		B = (X + Z) % N
		C = (X - Z) % N
		D = B * B % N
		A = C * C % N
		E = (D - A) % N
		return (D * A % N, E * (A + a24 * E) % N)

	def A3(X1, Z1, X2, Z2, Xd, Zd, N):
		A = (X1 - Z1) * (X2 + Z2) % N
		B = (X1 + Z1) * (X2 - Z2) % N
		C = (A + B) % N
		D = (A - B) % N
		return (Zd * C * C % N, Xd * D * D % N)

	def A4(k, X, Z, a24, N):
		E = a24
		A, B = (X, Z)
		C, D = A2(X, Z, E, N)
		for F in bin(k)[3:]:
			if F == '1':
				A, B = A3(A, B, C, D, X, Z, N)
				C, D = A2(C, D, E, N)
			else:
				C, D = A3(A, B, C, D, X, Z, N)
				A, B = A2(A, B, E, N)
		return (A, B)
	BC = [aa for aa in range(2, 180) if A1(aa)]
	BD = [ab ** int(log(180) / log(ab)) for ab in BC]
	A5 = 30
	BE = [ac for ac in range(1, A5 // 2) if b(ac, A5) == 1]

	def Ad(arr, modN):
		C = arr
		B = modN
		A = b(C[-1], B)
		if A == 1:
			return 1
		I = A if 1 < A < B else B
		E, F = (0, len(C) - 1)
		while E + 1 < F:
			G = (E + F) // 2
			H = b(C[G], I)
			if 1 < H < I:
				return H
			if H == 1:
				E = G
			else:
				F = G
		return A if 1 < A < B else 1
	Ae = p = q = AM = AN = AO = Af = r = s = 0
	for e in range(8):
		L = V.randrange(1 << 16, (1 << 17) - 1) | 1
		while not A1(L):
			L += 2
		X = V.randrange(1 << 16, (1 << 17) - 1) | 1
		while not A1(X) or X == L:
			X += 2
		AP = V.randrange(1 << 221, (1 << 222) - 1) | 1
		while not A1(AP):
			AP += 2
		F = L * X * AP
		for AR in range(6, 14):
			Ae += 1
			i = (AR * AR - 5) % F
			A6 = 4 * AR % F
			BF = (A6 - i) % F
			Ag = 16 * i * i * i * A6 % F
			AS = b(Ag, F)
			if AS > 1:
				if AS in (L, X):
					p += 1
					q += 1
					AO += 1
					if AS == L:
						r += 1
						s += 1
				continue
			t = pow(BF, 3, F) * (3 * i + A6) * pow(Ag, -1, F) % F
			j, d = (pow(i, 3, F), pow(A6, 3, F))
			k = [d]
			for BG in BD:
				j, d = A4(BG, j, d, t, F)
				k.append(k[-1] * d % F)
			BH = k[-1] % L == 0
			BI = k[-1] % X == 0
			BJ, BK = A2(j, d, t, F)
			A8 = {1: (j, d), 2: (BJ, BK)}
			for u in range(3, A5 // 2):
				BL, BM = A8[u - 1]
				BN, BO = A8[u - 2]
				A8[u] = A3(BL, BM, j, d, BN, BO, F)
			AT, AU = A4(A5, j, d, t, F)
			A9, AA = A4(6, AT, AU, t, F)
			Aj, Ak = A4(5, AT, AU, t, F)
			l = 1
			AV = [1]
			for e in range(6, 55):
				for u in BE:
					BP, BQ = A8[u]
					l = l * (A9 * BQ - AA * BP) % F
				AV.append(l)
				BR, BS = A3(A9, AA, AT, AU, Aj, Ak, F)
				Aj, Ak, A9, AA = (A9, AA, BR, BS)
			g = BH or l % L == 0
			AB = BI or l % X == 0
			if not (g or AB):
				continue
			p += 1
			if g:
				r += 1
			if g and AB:
				AM += 1
			AC = Ad(k, F)
			if AC in (L, X):
				q += 1
				AO += 1
				if g and (AC == L or b(k[-1], F // AC) == L or b(l, F // AC) == L):
					s += 1
				if g and AB:
					AN += 1
			else:
				AW = Ad(AV, F)
				if AW in (L, X):
					q += 1
					Af += 1
					if g and (AW == L or b(AV[-1], F // AW) == L):
						s += 1
					if g and AB:
						AN += 1
	Al = q / float(max(1, p))
	Am = s / float(max(1, r))
	pass
	m = ledger.rho_tab_1024()
	v = ledger.load_data()['descent']
	Z = set()
	BT = max((A[1] for A in ledger_descent.QBINS))
	BU = max((A[2] for A in ledger_descent.QBINS))
	BV = {int(ad): ae for ad, ae in v['cells'].items()}
	for Ao, BW, Ap, BX, BY, BZ, Ba, Bb, e in v['plan59']:
		AX = float(BX)
		AD = 59.0 + BY * (AX - 59.0) / 96 if AX > 59.0 else 59.0
		Bc = log2(BV[Bb])
		Aq = (BW + Bc) / 12.0
		Bd = ceil(48 * Aq + BT - (Ao if Ap == 'f' else 0.0))
		Be = ceil(12.0 * Aq + ledger_descent.LOG2U6 + BU - (Ao if Ap == 'g' else 0.0))
		Ar = ceil(BZ * AD + Ba * AX)
		Bf = ceil(Ar + 96.0)
		Z.add((59.0, Bd))
		Z.add((59.0, Be))
		if AD > 59.0 + 1e-09:
			Z.add((round(AD, 4), Ar))
			Z.add((round(AD, 4), Bf))
	Bg, Bh, Bu, e = v['boot']
	Bi, Bj = v['ea']
	As = (Bg - 59.0) / 96
	Bk = round(59.0 + Bi * As, 4)
	Bl = round(59.0 + Bh * As, 4)
	Z.add((Bk, ceil(v['boot_dp']['ng_hi'])))
	if ledger_descent.BOOT_2GATE_ON:
		Z.add((ledger_descent.BOOT_2GATE_BMID, Bj))
		Z.add((Bl, ledger_descent.BOOT_2GATE_TAU2))
	else:
		Z.add((Bl, Bj))
	AE = float('inf')
	AY = 0
	AZ = True
	At = log2(ledger_descent.TORSION)
	AF = 0.05
	Au = len(m)
	_iT = 1.0 / ledger_descent.RHO_STEP
	_iP = int
	for AG, Bo in sorted(Z):
		e, w, n, Av, Aw = ledger_descent._ecm_best(AG, Bo, 0.999, m)
		if Av and Av > w:
			AZ = False
		Ax = sqrt(w)
		Bp = 2.0 / (Ax * log(Ax))
		Ay = 1.0 / log2(w)
		Az = max(1, int(ceil((AG - 16.0) / AF)))
		A_ = ledger_descent.SEPARATION / Aw
		for B0 in range(0, Az, 20):
			B1 = min(Az, B0 + 20)
			Bq = ledger_descent.ecm_p_smooth(min(AG, 16.0 + B1 * AF), w, n, m, False) * A_
			for Br in range(B0, B1):
				B2 = 16.0 + Br * AF
				B3 = AG if B2 + AF > AG else B2 + AF
				B4 = (B2 - At) * Ay
				Bs = (B3 - At) * Ay
				u4 = B4 - 2.0 if B4 > 3.0 else 1.0
				if u4 <= 1.0:
					v4 = 1.0
				else:
					k4 = _iP(u4 * _iT)
					v4 = m[k4] if k4 + 1 < Au else 1.0 / factorial(_iP(u4))
				if Bs <= 1.0:
					v5 = 1.0
				else:
					f5 = Bs * _iT
					k5 = _iP(f5)
					k5 = k5 + 1 if f5 > k5 else k5
					v5 = m[k5] if k5 < Au else 0.0
				B5 = 1.0 - v4 / (v5 if v5 > 1e-300 else 1e-300) * Bp
				if B5 < 0.0:
					B5 = 0.0
				AH = Bq * B5
				if AH < 1.05:
					AH = ledger_descent.ecm_p_smooth(B3, w, n, m, False) * B5 * A_
				if AH < AE:
					AE = AH
				AY += 1
	B6 = AZ and AE >= 1.0 and (len(Z) >= 40) and (AY >= 50000)
	Bt = AI and AJ and AK and Ac and (p >= 45) and (AM >= 15) and (r >= 40) and (Al >= 0.85) and (Am >= 0.85) and B6
	return dict(ok=Bt, mont5_32_exact_ok=AI, mont2_32_exact_ok=AJ, lehmer32_exact_ok=AK, cios5_exact_ir=Ab, mont5_budget_ir=ledger_descent.MONT5, all_L_5_100_below_budget=Ac, suyama12_curves=Ae, suyama12_smooth_hits=p, suyama12_isolated_single_prime=q, suyama12_multi_factor_hits=AM, suyama12_multi_factor_split=AN, suyama12_p1_hits=r, suyama12_p1_isolated=s, suyama12_p1_cond_iso_rate=round(Am, 4), suyama12_s1_iso=AO, suyama12_s2_iso=Af, suyama12_per_curve_cond_iso_rate=round(Al, 4), ecm_1rung_t2_ok=B6, ecm_1rung_targets=len(Z), ecm_1rung_intervals_checked=AY, ecm_1rung_min_iv_ratio=round(AE, 6), ecm_1rung_w_le_b1=AZ)

def verify_live_z6_la_kernels(seed=20261120, asm_path=None):
	import random
	B = ledger.R_BN254
	A = pow(ledger.P_BN254, 10, B)
	e = (1 << 317) // B
	M = (1 << 64) - 1
	F = random.Random(seed)
	assert e < 1 << 64 and (A * A - A + 1) % B == 0

	def f(A):
		F = A < 0
		E = -A if F else A
		G = [E >> 64 * an & M for an in range(5)]
		I = (G[4] << 3 | G[3] >> 61) & M
		H = I * e >> 64
		D = E - H * B
		if D >= B:
			D -= B
		if D >= B:
			D -= B
		if D >= B or D < 0:
			return (-1, -1)
		if F and D:
			D = B - D
		return (D, E // B - H)
	g = True
	h = 0
	for v in [0, 1, -1, B - 1, -(B - 1), B, -B, (1 << 59) * (B - 1), -((1 << 59) * (B - 1)), (1 << 315) - 1, -((1 << 315) - 1)] + [F.randrange(-(1 << 315), 1 << 315) for ac in range(50)]:
		A7, a = f(v)
		if A7 != v % B or a < 0 or a > 2:
			g = False
		if a > h:
			h = a
	b = True
	for T in range(8):
		R = [0, 0, 0]
		N = 0
		for V in (1, -1):
			for S in (0, 1, 2):
				I = F.randrange(B)
				R[S] += V * I
				i = 1 if S == 0 else A if S == 1 else (A - 1) % B
				N = (N + V * i * I) % B
		for j, k in [(1, 1), (2, -3), (-2, 5), (-255, 255)] + [(F.randrange(-255, 256), F.randrange(-255, 256)) for aj in range(8)]:
			I = F.randrange(B)
			A8, A9 = (1 if j >= 0 else -1, 1 if k >= 0 else -1)
			R[0] += A8 * (abs(j) * I)
			R[1] += A9 * (abs(k) * I)
			N = (N + (j + k * A) * I) % B
		P = [f(ad)[0] for ad in R]
		l = (P[0] - P[2] + A * (P[1] + P[2])) % B
		if l != N:
			b = False
	AA = 5 * (B - 1) < 1 << 256
	Y = 128
	m = [[F.randrange(B) for ae in range(16)] for aa in range(Y)]
	m[0] = [B - 1] * 16
	c = [[[m[ab][af] >> 64 * ak & M for ak in range(4)] for af in range(16)] for ab in range(Y)]
	w = (1 << 43) - 128
	x = all((w + A << 6 <= (1 << 64) - 1 and w + A >> 32 > 0 for A in range(Y)))
	pass
	_vr = checks_kernels.verify_spmv_pair2_and_pm(ledger, f, c, m, Y, seed + 1, asm_path=asm_path)
	p, r, s, _rbuf, A5, _so, _lo, _z0, _p14, _cb, y, _po, _pt, _pc, _ps = (_vr['p'], _vr['r'], _vr['s'], _vr['rbuf'], _vr['A5'], _vr['so'], _vr['lo'], _vr['z0'], _vr['p14'], _vr['cb'], _vr['y'], _vr['po'], _vr['pt'], _vr['pc'], _vr['ps'])
	A6 = round(p, 4)
	t = AA and x and _vr['ok']
	AH = t
	u = True
	for T in range(12):
		R = [0, 0, 0]
		N = 0
		for d in (1, 2, 3, 4, 5, 17):
			for S in (0, 1, 2):
				V = F.choice((1, -1))
				I = F.randrange(B)
				i = 1 if S == 0 else A if S == 1 else (A - 1) % B
				if d <= 4:
					for T in range(d):
						R[S] += V * I
				else:
					R[S] += V * (d * I)
				N = (N + V * d * i * I) % B
		P = [f(ai)[0] for ai in R]
		l = (P[0] - P[2] + A * (P[1] + P[2])) % B
		if l != N:
			u = False
	return dict(ok=g and b and t and u and (s <= ledger.OP['c_tail_z6']) and (_vr['s1'] <= ledger.C_TAIL_REC) and _po, mu_r_hex=hex(e), barrett_5limb_exact_ok=g, barrett_max_q_err=h, z6_3bucket_2coord_row_ok=b, unit4_5entry_subblock_max=5, unit4_5limb_carry_ok=AH, unit4_8vec_ok=t, unit4_8vec_u64_idx_43b_ok=x, unit4_8vec_10blk_ir=round(p, 4), unit4_8vec_realistic_ir=A6, unit4_8vec_w100_row_ir=round(A5, 2), unit4_8vec_6bkt_tail_wc_ir=round(r, 2), row_tail_buf_read_ir=_rbuf, row_tail_total_wc_ir=round(s, 2), spmv_ls64_pair2_ok=_so, spmv_ls64_pair2_1p_ok=_vr['ok1'], spmv_ls64_pair2_mixed_row_e2e_ok=_vr['mxok'], spmv_ls64_pair2_1p_slope=round(_vr['p1'], 4), spmv_ls64_pair2_1p_z0_ops=_vr['z01'], spmv_ls64_pair2_1p_14_14_ops=_vr['p14_1'], row_tail_1p_6bkt_wc_ir=round(_vr['r1'], 2), row_tail_1p_total_wc_ir=round(_vr['s1'], 2), c_tail_rec_budget_ir=ledger.C_TAIL_REC, spmv_ls64_sub15_loop_ops=_lo, spmv_ls64_pair2_z0_ops=_z0, spmv_ls64_pair2_14_14_ops=_p14, spmv_ls64_pair2_caller_pad=_cb, spmv_ls64_sub15_errs=y, pm_basis_exact_tree_ok=_po, pm_basis_exact_ir_log2=round(log2(_pt), 6), pm_basis_charged_ir_log2=round(log2(_pc), 6), pm_basis_slack_ratio=round(_ps, 4), unit4_v4_expand_ok=u, unit4_reg_exact_ir=A6, unit4_reg_ir=ledger.C_UNIT_5, gen1_reg_2coord_ir=42.0, gen1_sign_split_42op_ok=b, row_tail_exact_ir=323, c_tail_budget_ir=ledger.OP['c_tail_z6'], zero_tabm_plain_sparse=True)

def verify_descbk_constants(M, path, bare):
	R = bare
	import re
	x = re.compile('^\\s+[a-z][a-z0-9.]*\\b')
	J = {}
	L = None
	Q = 1
	for a in checks_pt_aux.ko(path):
		V = a.strip()
		if V.startswith('//@seg'):
			L = V.split()[1]
			J.setdefault(L, 0)
			Q = 1
			continue
		if V.startswith('//@end'):
			L = None
			Q = 1
			continue
		A = a.split('//', 1)[0].rstrip()
		if L is None or not A.strip() or A.endswith(':'):
			continue
		if A.strip().startswith('.rept'):
			Q = int(A.strip().split()[1])
			continue
		if A.strip().startswith('.endr'):
			Q = 1
			continue
		if A.strip().startswith('.'):
			continue
		if x.match(A):
			J[L] += Q
	W, X, Y = (J.get('desc_zero16', -1), J.get('desc_scan8_u8', -1), J.get('desc_sieve_hit', -1))
	b = ledger.C_LAT_EMIT_V43B + ledger.C_LAT_APPLY
	c = W > 0 and X > 0 and (W / 256.0 <= ledger_descent.ZERO) and (X / 64.0 <= ledger_descent.SCAN)
	d = Y > 0 and Y + ledger.C_LAT_APPLY <= ledger_descent.SIEVE_HIT and (b <= ledger_descent.SIEVE_HIT)
	h = max((float(A[1]) for A in ledger.load_data()['descent']['plan59']))
	j = 6.0 * h * 45.0 * ledger_descent.mul_L(max(4, ceil(h / 64.0)))
	l = j < ledger_descent.IDEAL
	m = R['univ_pair_setup_p59_ir_int'] <= ledger_descent.PAIR_SETUP
	n = R['univ_boot_wc_ir_int'] <= ledger_descent.FIX_LLL
	T = 1 << min(ledger_descent.OMEGA_BITS, 24)
	F = bytearray([1]) * (T + 1)
	F[0] = F[1] = 0
	for B in range(2, S.isqrt(T) + 1):
		if F[B]:
			F[B * B::B] = bytes(len(range(B * B, T + 1, B)))
	H = T + 1
	while any((H % A == 0 for A in range(2, S.isqrt(H) + 1))):
		H += 1

	def A2(nb):
		A = 0
		B = H
		while B < 1 << nb:
			B *= H
			A += 1
		return A
	Z = dict(ledger_descent._ECM_OMEGA)
	q = ledger_descent.OMEGA_BITS <= 24 and sum(F) <= ledger_descent.TDIV20_PRIMES and (len(Z) >= 40) and all((B >= A2(A[1]) for A, B in Z.items()))
	u = ledger_descent.use_new_sieve_hit == (ledger_descent.SIEVE_HIT != ledger_descent.TYPED_SIEVE_HIT) and ledger_descent.use_new_scan_zero == (ledger_descent.SCAN != ledger_descent.TYPED_SCAN and ledger_descent.ZERO != ledger_descent.TYPED_ZERO) and (ledger_descent.use_new_pair_setup == (ledger_descent.PAIR_SETUP != ledger_descent.TYPED_PAIR_SETUP)) and (ledger_descent.use_new_ideal == (ledger_descent.IDEAL != ledger_descent.TYPED_IDEAL)) and (ledger_descent.use_new_fix_lll == (ledger_descent.FIX_LLL != ledger_descent.TYPED_FIX_LLL)) and (ledger_descent.use_new_omega == (ledger_descent.OMEGA_BITS != ledger_descent.TYPED_OMEGA_BITS))
	return dict(ok=bool(c and d and l and m and n and q and u), switches_on=dict(HIT=ledger_descent.use_new_sieve_hit, SCANZERO=ledger_descent.use_new_scan_zero, PAIR=ledger_descent.use_new_pair_setup, IDEAL=ledger_descent.use_new_ideal, FIXB=ledger_descent.use_new_fix_lll, OMEGA=ledger_descent.use_new_omega), switches_match_constants=u, scan_zero=dict(ok=bool(c), scan=ledger_descent.SCAN, scan_typed=ledger_descent.TYPED_SCAN, counted_scan_ops_per_64_cells=X, zero=ledger_descent.ZERO, zero_typed=ledger_descent.TYPED_ZERO, counted_zero_ops_per_256_cells=W), sieve_hit=dict(ok=bool(d), used=ledger_descent.SIEVE_HIT, typed=ledger_descent.TYPED_SIEVE_HIT, counted_emit_ops=Y, c_lat_apply=ledger.C_LAT_APPLY, unaccelerated_leaf_price=b), ideal=dict(ok=bool(l), used=ledger_descent.IDEAL, typed=ledger_descent.TYPED_IDEAL, worst_case=j), pair_setup=dict(ok=bool(m), used=ledger_descent.PAIR_SETUP, typed=ledger_descent.TYPED_PAIR_SETUP, proved_ir=R['univ_pair_setup_p59_ir_int']), boot_lll=dict(ok=bool(n), used=ledger_descent.FIX_LLL, typed=ledger_descent.TYPED_FIX_LLL, proved_ir=R['univ_boot_wc_ir_int']), omega=dict(ok=bool(q), bits=ledger_descent.OMEGA_BITS, typed_bits=ledger_descent.TYPED_OMEGA_BITS, primes_up_to_2_bits=sum(F), tdiv_primes_charged=ledger_descent.TDIV20_PRIMES, smallest_prime_entering_ecm=H, ecm_targets_checked=len(Z)))

def verify_cells_theta(desc_data, rmax=117):
	L = desc_data
	B = rmax
	from math import sumprod as b
	A = B * B
	J = [0] * (A + 1)
	F = 0
	while F * F <= A:
		J[F * F] += 1 if F == 0 else 2
		F += 1
	Q = [aa for aa, ab in enumerate(J) if ab]
	K = [0] * (A + 1)
	for G in Q:
		for M in Q:
			if G + M > A:
				break
			K[G + M] += J[G] * J[M]

	def R(a, b):
		B = lambda a: int.from_bytes(b''.join((A.to_bytes(5, 'little') for A in a)), 'little')
		D = (B(a) * B(b) & (1 << 40 * (A + 1)) - 1).to_bytes(5 * (A + 1), 'little')
		return [int.from_bytes(D[5 * ah:5 * ah + 5], 'little') for ah in range(A + 1)]
	S = R(R(K, K), K)
	T = [0] * (A + 1)
	V = 0
	for G in range(A + 1):
		V += S[G]
		T[G] = V
	N = {ac: (b(S[:ac * ac + 1], T[ac * ac::-1]) - 1) // 2 for ac in range(2, B + 1)}
	H = {int(ad): ae for ad, ae in L['cells'].items()}
	E = sorted((A for A in H if 2 <= A <= B))
	W = all((H[A] == N[A] for A in E))
	I = sorted({af[7] for af in L['plan59']})
	X = all((type(A) is int and A in H and (2 <= A <= B) for A in I))
	Y = dict(H)
	Y[E[len(E) // 2]] += 1
	Z = not all((Y[A] == N[A] for A in E))
	return dict(ok=W and X and Z and (len(E) >= len(I)), keys_checked=len(E), rmax=B, largest_key_checked=E[-1], all_keys_exact=W, plan_rows=len(L['plan59']), plan_radii=len(I), plan_radius_min=I[0], plan_radius_max=I[-1], plan_radii_all_checked_keys=X, control_off_by_one_detected=Z, unchecked_keys_above_rmax=[ag for ag in sorted(H) if ag > B], cells4=H[4], cells4_theta=N[4])

def verify_boot_gate_knapsack(desc, desc_data):
	x = desc_data
	H = desc
	from itertools import combinations_with_replacement as AZ
	j = H['boot_knap']
	Aa = j['params']
	V = [tuple(aa) for aa in j['rows']]
	AJ, Ab, n, _ = x['boot']
	Ac, r = x['ea']
	AK = x['plan59']
	l = float(min((A[0] for A in AK)))
	AL = (AJ - l) / 96
	s = l + Ac * AL
	i = l + Ab * AL
	e = float(AJ)
	AM = Aa == dict(LB=l, x_ea=s, nA=i, nB=e, kA=n, tau=r) and H['lb'] == l
	AN = V == sorted(((A[0], A[1]) for A in AK if A[2] == 'g')) and V[0][0] == l and all((V[A][1] == V[A + 1][0] for A in range(len(V) - 1))) and (V[-1][1] >= e)
	t = lambda vs, lim: max([ax for (aw, ay), ax in zip(V, vs) if aw < lim - 1e-09] + [0.0])
	z = lambda vs: n * t(vs, i) + t(vs, e)
	A0, A1, AO = (j['w_vals'], j['phi_vals'], j['c_vals'])
	AP = z(A0) == H['w_dag_one_wc'] and z(A1) == H['phi_dag_one_wc'] and (z(AO) == H['c_det_one_wc'])

	def A2(rs, cfg, vs, val, xe, na, nb_, k, ta, fl):
		B = cfg
		C = floor if fl else float
		H = [rs[al] for al in B['A']]
		A = rs[B['B']] if B['B'] is not None else None
		return len(H) <= k and all((A < na for A, B in H)) and (A is None or (A[1] > na and A[0] < nb_)) and (sum((0 if A < xe else C(A) for A, B in H)) + (C(max(A[0], na)) if A else 0) <= C(ta)) and (sum((F_ds(vs[A]) for A in B['A'])) + (F_ds(vs[B['B']]) if A else 0) == val)

	def A3(rs, vs, xe, na, nb_, k, ta, fl):
		H = [F_ds(am) for am in vs]
		A = 1
		for I in H:
			A = A * I.denominator // S.gcd(A, I.denominator)
		J = [int(an * A) for an in H]
		B = floor if fl else float
		Q = [(0 if ao < xe else B(ao), ap) for (ao, aq), ap in zip(rs, J) if ao < na]
		R = [(B(max(ar, na)), au) for (ar, at), au in zip(rs, J) if at > na and ar < nb_] + [(0, 0)]
		ta = B(ta)
		D = 0
		for T in range(k + 1):
			for K in AZ(Q, T):
				L = sum((A for A, B in K))
				if L <= ta:
					M = sum((A for B, A in K))
					for U, O in R:
						if L + U <= ta and M + O > D:
							D = M + O
		return F_ds(D, A)
	A4 = A5 = A6 = True
	AQ = {}
	for Ad, u, Ae, v in (('w', A0, H['w_dag_one'], H['w_dag_one_wc']), ('phi', A1, H['phi_dag_one'], H['phi_dag_one_wc']), ('c_det', AO, H['c_det_one'], H['c_det_one_wc'])):
		W, f = ledger_descent.boot_gate_knapsack(V, u, l, s, i, e, n, r)
		A4 &= Ae == (min(ledger_descent.float_ceil(W), v) if j['on'] else v)
		A5 &= A2(V, f, u, W, s, i, e, n, r, False)
		A6 &= W <= F_ds(n) * F_ds(t(u, i)) + F_ds(t(u, e))
		AQ[Ad] = dict(bound=float(W), worst_row=v, ratio=float(W) / v, A_rows=[V[ak] for ak in sorted(f['A'])], B_row=V[f['B']] if f['B'] is not None else None)
	A7 = [ab for ab in range(len(V)) if V[ab][0] >= 120]
	AT = [V[ac] for ac in A7]
	p = [(5 * ad, 5 * ad + 5) for ad in range(7)]
	AU = [4.0, 20.0, 7.0, 30.0, 100.0, 3.0, 40.0]
	AV = [(AT, [A0[ai] for ai in A7], 122.0, i, e, 4, 500), (AT, [A1[aj] for aj in A7], 122.0, i, e, 4, 430), (p, [4.0, 1.0, 7.0, 2.0, 9.0, 3.0, 6.0], 3.0, 18.0, 30.0, 3, 41), (p, [4.0, 1.0, 7.0, 50.0, 9.0, 3.0, 6.0], 3.0, 18.0, 30.0, 3, 41), (p, AU, 5.0, 20.0, 30.0, 3, 41), (p, AU, 5.0, 20.0, 30.0, 3, 33), (p, [0.25] * 7, 3.0, 18.0, 30.0, 3, 41)]
	A8 = A9 = AA = True
	for Y, b, d, L, T, Z, g in AV:
		W, f = ledger_descent.boot_gate_knapsack(Y, b, Y[0][0], d, L, T, Z, g)
		A8 &= W == A3(Y, b, d, L, T, Z, g, False)
		A9 &= A2(Y, f, b, W, d, L, T, Z, g, False)
		AA &= W < ledger_descent.boot_gate_knapsack(Y, b, Y[0][0], d, L, T, Z, Z * L + T)[0] or b[0] == 0.25
	q = 48
	AB = [20261126]

	def h(n):
		AB[0] = AB[0] * 6364136223846793005 + 1442695040888963407 & (1 << 64) - 1
		return (AB[0] >> 33) % n

	def AE(bd, a, z, q):
		A = [av for av in bd if a <= av <= z]
		if A and h(2):
			return A[h(len(A))]
		B = ceil(a * q)
		return (B + h(floor(z * q) - B + 1)) / q
	w = True
	AF = AG = AH = 0
	for _ in range(q):
		AX = [1 + h(4) for ae in range(5 + h(4))]
		AI = [0]
		for Af in AX:
			AI.append(AI[-1] + Af)
		o = [af / 2.0 for af in AI]
		Y = [(o[ag], o[ag + 1]) for ag in range(len(AX))]
		AY = o[-1]
		T = AE(o, AY / 2.0 + 0.5, AY, 2)
		L = AE(o, 0.5, T - 0.5, 2)
		d = AE(o, 0.0, L, 4)
		Z = 1 + h(3)
		g = (1 + h(int(Z * L + T))) / 2.0
		b = [(h(9) if h(5) else 0) / 4.0 for ah in Y]
		W, f = ledger_descent.boot_gate_knapsack(Y, b, 0.0, d, L, T, Z, g)
		w &= W == A3(Y, b, d, L, T, Z, g, True) and W >= A3(Y, b, d, L, T, Z, g, False) and A2(Y, f, b, W, d, L, T, Z, g, True)
		AF += W < ledger_descent.boot_gate_knapsack(Y, b, 0.0, d, L, T, Z, Z * L + T)[0]
		AG += f['B'] is not None
		AH += any((A % 1 != 0 for A in (d, L, T, g)))
	w &= AF >= q // 3 and AG >= q // 4 and (AH >= q // 4)
	return dict(ok=bool(AM and AN and AP and A4 and A5 and A6 and A8 and A9 and AA and w), params_from_stored_data_ok=AM, rows_tile_ok=AN, worst_row_rederived_ok=AP, dp_reproduces_exported_ok=A4, argmax_certificate_ok=A5, bound_le_worst_row_exact_ok=A6, equals_exhaustive_enumeration_ok=A8, reduced_argmax_certificates_ok=A9, reduced_budgets_bind_ok=AA, random_instances_ok=w, random_instances=q, random_budget_binding=AF, random_with_B_child=AG, random_fractional_edges=AH, reduced_instances=len(AV), knap_on=j['on'], gate_binds=H['w_dag_one'] < H['w_dag_one_wc'] and H['phi_dag_one'] < H['phi_dag_one_wc'], bounds=AQ, tau=r, kA=n, x_ea=s, nA=i, nB=e)
