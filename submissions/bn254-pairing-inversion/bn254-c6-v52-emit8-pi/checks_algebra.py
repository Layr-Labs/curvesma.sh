import checks_descent as checks_descent
import checks_filter as checks_filter
import ledger
'---- from hx_z6 ----'
import json, math as AM, random, sys
from pathlib import Path
B = Path(__file__).resolve().parent
J = B / 'files' if (B / 'files').is_dir() else B
for D in (str(J), str(B)):
	if D not in sys.path:
		sys.path.insert(0, D)
S = next((A for B in range(2, 50) for A in [pow(B, (1000033 - 1) // 6, 1000033)] if (A * A - A + 1) % 1000033 == 0))

def O(v, chi=S, q=1000033):
	return (v[0] + v[1] * chi) % q

def v(rows, ncols, q):
	F = ncols
	B = [a[:] for a in rows]
	J = len(B)
	K = []
	D = 0
	for E in range(F):
		L = next((A for A in range(D, J) if B[A][E]), None)
		if L is None:
			continue
		B[D], B[L] = (B[L], B[D])
		S = pow(B[D][E], q - 2, q)
		M = [c * S % q for c in B[D]]
		B[D] = M
		for G in range(J):
			if G != D and B[G][E]:
				T = B[G][E]
				P = B[G]
				for I in range(E, F):
					if M[I]:
						P[I] = (P[I] - T * M[I]) % q
		K.append(E)
		D += 1
		if D == J:
			break
	V = set(K)
	X = [b for b in range(F) if b not in V]
	Q = []
	for N in X:
		O = [0] * F
		O[N] = 1
		for R, Y in enumerate(K):
			if B[R][N]:
				O[Y] = -B[R][N] % q
		Q.append(O)
	return (D, Q)

def Ac(rows, q):
	A = rows
	if not A:
		return 0
	return v(A, len(A[0]), q)[0]

def unplanted_two_sided_5sm_bw_check(seed=1, m_blk=10, n_blk=8):
	L = m_blk
	J = n_blk
	O, B, h = (1187, 593, 534)
	AB = B * B
	m = [3, 1, -7, 0, 1]
	x = [-1, -6, -2, 1]
	R = 5

	def n(c, x, mod):
		A = 0
		for B in reversed(c):
			A = (A * x + B) % mod
		return A
	assert n(m, h, O) == 0 and n(x, h, O) == 0

	def Ad(a, b, mod_p, q):
		G = mod_p
		E = len(G) - 1
		B = [0] * (len(a) + len(b) - 1)
		for H, I in enumerate(a):
			if I:
				for D, K in enumerate(b):
					B[H + D] = (B[H + D] + I * K) % q
		for F in range(len(B) - 1, E - 1, -1):
			J = B[F]
			if J:
				for D in range(E):
					B[F - E + D] = (B[F - E + D] - J * G[D]) % q
		return B[:E]

	def BK(base, exp, mod_p, q):
		D = mod_p
		F = len(D) - 1
		E = [1] + [0] * (F - 1)
		A = [aX % q for aX in base] + [0] * (F - len(base))
		B = exp
		while B:
			if B & 1:
				E = Ad(E, A, D, q)
			B >>= 1
			if B:
				A = Ad(A, A, D, q)
		return E

	def Ae(c, q):
		for B in range(q):
			if n(c, B, q) == 0:
				if sum((A * c[A] * pow(B, A - 1, q) for A in range(1, len(c)))) % q == 0:
					return False
		return True
	AN, BL = (B * B - 1, B - 1)

	def AC(a, b, poly_lo, eps):
		A = BK([a % AB, -b % AB], eps, poly_lo, AB)
		A[0] = (A[0] - 1) % AB
		assert all((A % B == 0 for A in A))
		return [aY // B % B for aY in A]
	Af = 229
	BM = [aa for aa in range(2, Af + 1) if all((aa % A for A in range(2, int(aa ** 0.5) + 1)))]
	y, z = ({}, {})
	for V in BM:
		if Ae(m, V):
			for i in range(V):
				if n(m, i, V) == 0:
					y[V, i] = len(y)
		if Ae(x, V):
			for i in range(V):
				if n(x, i, V) == 0:
					z[V, i] = len(z)
	BN = sorted({ap for ap, aq in y})
	BO = sorted({ar for ar, at in z})

	def Ag(val, plist):
		A = abs(val)
		if A == 0:
			return
		C = {}
		for B in plist:
			if A % B == 0:
				D = 0
				while A % B == 0:
					A //= B
					D += 1
				C[B] = D
				if A == 1:
					return C
		return C if A == 1 else None

	def BP(fb_d, poly_lo):
		F = poly_lo
		I = []
		for B, J in fb_d:
			K = int(round(AM.log2(B) * 4))
			I.append((B, J, K))
			D, E = (B * B, J)
			while D <= 128:
				L = n(F, E, D)
				M = sum((A * F[A] * pow(E, A - 1, B) for A in range(1, len(F)))) % B
				E = (E - L * pow(M, -1, B)) % D
				I.append((D, E, K))
				D *= B
		return I
	BQ = BP(z, x)
	K = []
	for D in range(1, 500):
		AO, BR = (-int(3.2 * D) - 10, int(4.2 * D) + 10)
		AP = BR - AO + 1
		A0 = bytearray(AP)
		for V, i, BS in BQ:
			BT = (D * i - AO) % V
			for S in range(BT, AP, V):
				Ah = A0[S] + BS
				A0[S] = Ah if Ah < 255 else 255
		BU = 0 if D <= 20 else max(0, int(12.0 * AM.log2(D)) - 20)
		for S in range(AP):
			if A0[S] < BU:
				continue
			F = AO + S
			if F == 0 or AM.gcd(abs(F), D) != 1 or (F - D * h) % O == 0:
				continue
			Ai = Ag(F * F * F - 2 * F * F * D - 6 * F * D * D - D * D * D, BO)
			if Ai is None:
				continue
			Aj = Ag(F ** 4 - 7 * F * F * D * D + F * D ** 3 + 3 * D ** 4, BN)
			if Aj is None:
				continue
			A1 = {y[aI, F * pow(D, -1, aI) % aI]: aJ for aI, aJ in Aj.items()}
			AD = {z[aK, F * pow(D, -1, aK) % aK]: aL for aK, aL in Ai.items()}
			K.append((F, D, A1, AD))
	o = len(y)
	Q = list(range(len(K)))
	while True:
		p = {}
		for P in Q:
			for M in K[P][2]:
				p[M] = p.get(M, 0) + 1
			for M in K[P][3]:
				p[o + M] = p.get(o + M, 0) + 1
		Ak = [au for au in Q if all((p[A] >= 2 for A in K[au][2])) and all((p[o + A] >= 2 for A in K[au][3]))]
		if len(Ak) == len(Q):
			break
		Q = Ak
	Al = sorted({aN for aM in Q for aN in K[aM][2]} | {o + aP for aO in Q for aP in K[aO][3]})
	q = {ac: ab for ab, ac in enumerate(Al)}
	I = len(Al)
	E = I + R
	AQ = [0] * I
	AE = []
	for P in Q:
		Am = [q[aQ] for aQ in K[P][2]] + [q[o + aR] for aR in K[P][3]]
		AE.append(Am)
		for T in Am:
			AQ[T] += 1
	AF = list(range(len(Q)))
	while len(AF) > E:
		An = [av for av in AF if all((AQ[A] >= 2 for A in AE[av]))]
		if not An:
			break
		Ao = max(An, key=lambda i: (len(AE[i]), i))
		AF.remove(Ao)
		for T in AE[Ao]:
			AQ[T] -= 1
	Ap = [Q[ad] for ad in AF]
	assert len(Ap) == E
	A2 = random.Random(2026 + seed)
	AR = [[A2.randrange(B) for aw in range(4)] for ae in range(3)]
	BV = [[A2.randrange(B) for ax in range(3)] for af in range(2)]
	r = [[0] * I for ag in range(E)]
	A3 = [[0] * E for ah in range(R)]
	for N, P in enumerate(Ap):
		F, D, A1, AD = K[P]
		for M, a in A1.items():
			r[N][q[M]] = a % B
		for M, a in AD.items():
			r[N][q[o + M]] = -a % B
		AS = AC(F, D, m, AN)
		A0 = AC(F, D, x, BL)
		for X in range(3):
			A3[X][N] = sum((AR[X][A] * AS[A] for A in range(4))) % B
		for X in range(2):
			A3[3 + X][N] = sum((BV[X][A] * A0[A] for A in range(3))) % B
	Aq, _ = v(r, I, B)
	AG = [r[ai] + [A3[aS][ai] for aS in range(R)] for ai in range(E)]
	AH, Ar = v(AG, E, B)
	BW = [r[aj] + [A3[aT][aj] for aT in range(R - 1)] for aj in range(E)]
	_, As = v(BW, E - 1, B)

	def At(x_live):
		return [sum((r[aZ][A] * x_live[A] for A in range(I))) % B for aZ in range(E)]
	BX = lambda x: At(x[:I])
	Y = -(-E // J) + 1 + -(-E // (128 * J))
	a = -(-E // L) + 1 + -(-E // (128 * L))
	Au = [[A2.randrange(B) for ay in range(I)] for ak in range(J - R)]
	BY = [A3[az] for az in range(R)] + [At(aA) for aA in Au]
	s = [BY]
	for _ in range(Y + a - 1):
		s.append([BX(aU) for aU in s[-1]])
	BZ = list(s[0][R:]) + [aC for aB in range(1, Y + 1) for aC in s[aB]]
	Av = Ac(BZ, B)

	def Aw(onepad):
		D = list(range(I))
		A2.shuffle(D)
		C = [[] for a0 in range(L)]
		for G, H in enumerate(D):
			C[G % L].append(H)
		for F in range(R):
			C[0 if onepad else F % L].append(I + F)
		return [[A2.randrange(1, B) if a2 in set(a1) else 0 for a2 in range(E)] for a1 in C]
	Ax = Aw(False)
	Ba = Aw(True)

	def Ay(X):
		D = []
		C = [a3[:] for a3 in X]
		for F in range(a):
			D.extend(C)
			C = [[sum((a4[A] * AG[A][a6] for A in range(E))) % B if a6 < I else 0 for a6 in range(E)] for a4 in C]
		return Ac([[sum((a5[A] * AG[A][a7] for A in range(E))) % B for a7 in range(E)] for a5 in D], B)
	Az = Ay(Ax)
	A_ = Ay(Ba)
	B0 = [[[sum((Ax[aD][A] * s[al][aV][A] for A in range(E))) % B for aV in range(J)] for aD in range(L)] for al in range(Y + a)]
	AI = []
	for N in range(a):
		for Bb in range(L):
			f = []
			for Z in range(Y + 1):
				f.extend(B0[N + Z][Bb])
			AI.append(f)
	Bc, _ = v(AI, (Y + 1) * J, B)
	t = Y + a
	c = J + L
	j = [[[1 if aE == am else 0] for aE in range(c)] for am in range(c)]
	b = [[[0] * t for aF in range(L)] for an in range(c)]
	for M in range(t):
		for N in range(L):
			for Z in range(J):
				b[Z][N][M] = B0[M][N][Z] % B
	for N in range(L):
		b[J + N][N][0] = -1 % B
	AJ = [0] * J + [1] * L
	for M in range(t):
		for N in range(L):
			AT = [aW for aW in range(c) if b[aW][N][M]]
			if not AT:
				continue
			d = min(AT, key=lambda c: (AJ[c], c))
			Bd = pow(b[d][N][M], -1, B)
			for T in AT:
				if T == d:
					continue
				B1 = b[T][N][M] * Bd % B
				for P in range(L):
					B2, B3 = (b[T][P], b[d][P])
					for AK in range(M, t):
						if B3[AK]:
							B2[AK] = (B2[AK] - B1 * B3[AK]) % B
				for f in range(c):
					A4, AU = (j[T][f], j[d][f])
					if len(A4) < len(AU):
						A4.extend([0] * (len(AU) - len(A4)))
					for B4, B5 in enumerate(AU):
						if B5:
							A4[B4] = (A4[B4] - B1 * B5) % B
			for P in range(L):
				b[d][P] = [0] + b[d][P][:-1]
			for f in range(c):
				j[d][f] = [0] + j[d][f]
			AJ[d] += 1
	B6 = all((b[B][C][D] == 0 for B in range(c) for C in range(L) for D in range(t)))
	B7 = [ao for ao in range(c) if AJ[ao] <= Y]
	AV = 0
	AW = True
	g = None
	B8 = None
	for T in B7:
		A5 = AJ[T]
		Be = [j[T][aG][A5] if A5 < len(j[T][aG]) else 0 for aG in range(R)]
		if not any(Be):
			continue
		AV += 1
		u = [0] * ((Y + 1) * J)
		for Z in range(A5 + 1):
			B9 = A5 - Z
			for BA in range(J):
				BB = j[T][BA]
				u[Z * J + BA] = BB[B9] if B9 < len(BB) else 0
		if not all((sum((D[A] * u[A] for A in range(len(u)))) % B == 0 for D in AI)):
			AW = False
		if g is None:
			Bf = u[:R]
			A6 = [0] * I
			for X in range(J - R):
				A7 = u[R + X]
				if A7:
					Bg = Au[X]
					for S in range(I):
						A6[S] = (A6[S] + A7 * Bg[S]) % B
			for Z in range(1, Y + 1):
				Bh = u[Z * J:(Z + 1) * J]
				Bi = s[Z - 1]
				for X in range(J):
					A7 = Bh[X]
					if A7:
						Bj = Bi[X]
						for S in range(I):
							A6[S] = (A6[S] + A7 * Bj[S]) % B
			BC = A6 + Bf
			if all((sum((AG[C][A] * BC[A] for A in range(E))) % B == 0 for C in range(E))):
				g = BC
				B8 = A5
	BD = False
	BE = []
	BF = {}
	BG = 0
	if g is not None:
		BH = g[:I]
		Bk = next((A for A in range(2, O) if pow(A, B, O) == 1))
		Bl = {pow(Bk, aH, O): aH for aH in range(B)}
		Bm = pow(2, -1, B)
		AL = set()
		for P in Q:
			F, D, A1, AD = K[P]
			Bn = pow((F - D * h) % O, 2, O)
			BI = Bl[Bn] * Bm % B
			if BI == 0:
				continue
			BG += 1
			AS = AC(F, D, m, AN)
			Bo = (sum((B * BH[q[A]] for A, B in A1.items())) + sum((g[I + B] * sum((AR[B][A] * AS[A] for A in range(4))) for B in range(3)))) % B
			AL.add(Bo * pow(BI, -1, B) % B)
		BE = sorted(AL)

		def BJ(ri):
			C, D, E, H = K[ri]
			F = AC(C, D, m, AN)
			return (sum((B * BH[q[A]] for A, B in E.items())) + sum((g[I + B] * sum((AR[B][A] * F[A] for A in range(4))) for B in range(3)))) % B
		AX, AY = (Q[0], Q[1])
		AZ = pow((K[AX][0] - K[AX][1] * h) % O, 2, O)
		Aa = pow((K[AY][0] - K[AY][1] * h) % O, 2, O)
		Ab = BJ(AY) * pow(BJ(AX), -1, B) % B
		BD = len(AL) == 1 and 0 not in AL and (pow(AZ, Ab, O) == Aa)
		BF = dict(g=AZ, z=Aa, recovered_x=Ab, g_pow_x_eq_z=pow(AZ, Ab, O) == Aa)
	Bp = Aq == I and AH == E - 1 and (len(Ar) == 1) and (len(As) == 0) and (Av == I) and (Az == AH) and (A_ < AH) and B6 and AW and (AV >= 1) and (g is not None) and BD
	return dict(ok=Bp, planted=False, p=O, r=B, m_root=h, s_sm=R, B=Af, raw_rels=len(K), purged_rels=len(Q), held_out_rels=len(Q) - E, N=I, D=E, m_blk=L, n_blk=J, d=Y, e=a, rank_M=Aq, rank_A=AH, ker_dim_5sm=len(Ar), neg_ctrl_4sm_ker_dim=len(As), rank_Cd=Av, rank_OeA=Az, control_one_block=A_, hankel_shape=[len(AI), (Y + 1) * J], hankel_rank=Bc, sigma_basis_order=t, sigma_basis_dim=c, sigma_basis_residual_zero=B6, sigma_basis_retained_cols=len(B7), sigma_basis_sm_nonzero_cols=AV, sigma_basis_chosen_deg=B8, sigma_basis_all_hf_zero=AW, hankel_recovered=g is not None, dlp_checked_rels=BG, dlp_all_purged_ratios=BE, dlp_live_check=BF)

def z6_schur_operator_check(log2U=12, seed=1):
	B, J = (1000033, S)
	assert (J * J - J + 1) % B == 0 and (pow(J, 3, B) + 1) % B == 0
	P = checks_filter.verify_live_filtsim_z6(log2U=log2U, seed=seed, W_target=160, check_kernel=False, export_hx=True)
	N = P['hx_export']
	T = N['rec_order']
	F = {p: o for o, p in enumerate(T)}
	W = N['live_col_set']
	X = {r: q for q, r in enumerate(W)}
	Y, K = (len(T), len(W))
	Z = N['live_rows_full'][:K + 5]
	g = len(Z)
	a = []
	for b, (h, i, Q) in enumerate(N['recorded_pivots']):
		assert F[h] == b
		j = -pow(O(i), -1, B) % B
		L, M = ([], [])
		for D, R in Q:
			E = O(R)
			if not E:
				continue
			if D in F:
				assert F[D] < b
				L.append((F[D], E))
			else:
				M.append((X[D], E))
		a.append((j, L, M))
	c = []
	for Q in Z:
		L, M = ([], [])
		for D, R in Q:
			E = O(R)
			if not E:
				continue
			if D in F:
				L.append((F[D], E))
			else:
				M.append((X[D], E))
		c.append((L, M))

	def d(x_live):
		C = x_live
		A = [0] * Y
		for D, (E, F, H) in enumerate(a):
			I = sum((C * A[B] for B, C in F)) + sum((B * C[A] for A, B in H))
			A[D] = E * (I % B) % B
		return [(sum((C * A[B] for B, C in y)) + sum((B * C[A] for A, B in z))) % B for y, z in c]
	m = [d([1 if x == s else 0 for x in range(K)]) for s in range(K)]
	n = random.Random(seed * 7919 + 31)
	e = [n.randrange(B) for t in range(K)]
	f = d(e) == [sum((m[A][u] * e[A] for A in range(K))) % B for u in range(g)]
	return dict(ok=f, Q=B, chi=J, filt_N_sw=P['N_sw'], filt_N_l=P['N_l'], filt_N_rec=Y, l_rec_strict_lower_tri=True, prod_eq_schur=f)

def run_hx_1d_kernel_z6(log2U=12, seed=1, m=10, n=8, s_sm=5):
	A = unplanted_two_sided_5sm_bw_check(seed=seed, m_blk=m, n_blk=n)
	B = z6_schur_operator_check(log2U=log2U, seed=seed)
	C = bool(A['ok'] and B['ok'])
	return dict(checks_ok=C, ok=C, source='unplanted_2sided_5sm_bw_F1187_dlp_plus_z6_schur', unplanted_5sm_bw=A, z6_schur_op=B)
if __name__ == '__main__':
	E = run_hx_1d_kernel_z6()
	print(json.dumps(E, separators=(',', ':')))
	if not E['checks_ok']:
		raise SystemExit(1)
'---- from model_bn254_v6 ----'
import base64 as o, json, lzma as q, math as T, random, sys
from math import log, log2, exp, sqrt, ceil, floor, pi, log1p, gamma
from fractions import Fraction as F
from decimal import Decimal as e, localcontext as A9
from collections import Counter
from array import array
h = 20000.0
G_LEAD_COEFFS = ledger.g_lead_coeffs(ledger.U_BN254)
SIGMA_NUM = [9, -4, -5, 1, 3, -2]
F_REC_COEFFS = {8: [1, 0, 0, 0, 0, 0], 6: [8, -10, -5, 0, 5, -5], 4: [30, -12, -6, 0, 6, -6], 2: [-4, 14, 7, 0, -7, 7], 0: [-5, 4, 2, 0, -2, 2]}
Z = None
_P17_G_CACHE = None

def load_witnesses():
	global Z
	if Z is None:
		Z = json.loads(q.decompress(o.b85decode(ledger.data_member('c6_witnesses.b85'))).decode())
	return Z
l = float(178747611399790)
TEXC_REL = 0.0001
EXACT_W2D = True

def P(a):
	while len(a) > 1 and a[-1] == 0:
		a.pop()
	return a

def f(a, b, mod):
	D = len(a)
	E = len(b)
	A = [0] * (D + E - 1)
	for F in range(D):
		G = a[F]
		if G:
			for H in range(E):
				I = b[H]
				if I:
					A[F + H] += G * I
	A = [aa % mod for aa in A]
	while len(A) > 1 and A[-1] == 0:
		A.pop()
	return A

def _pmod(a, b, mod):
	D = mod
	a = [aa % D for aa in a]
	n = len(a)
	while n > 1 and a[-1] == 0:
		a.pop()
		n -= 1
	A = len(b)
	while A > 1 and b[A - 1] % D == 0:
		A -= 1
	if n < A:
		return a
	G = b[A - 1] % D
	H = 1 if G == 1 else pow(G, -1, D)
	A1 = A - 1
	K = [b[ab] % D for ab in range(A1)]
	while n >= A and (not (n == 1 and a[0] == 0)):
		I = n - A
		E = a.pop() % D
		n -= 1
		if H != 1:
			E = E * H % D
		if E:
			for F in range(A1):
				a[I + F] -= E * K[F]
		while n > 1 and a[-1] % D == 0:
			a.pop()
			n -= 1
	if not a:
		return [0]
	a = [aa % D for aa in a]
	while len(a) > 1 and a[-1] == 0:
		a.pop()
	return a

def g(a, b, mod):
	A = mod
	a = P([aa % A for aa in a])
	b = P([ab % A for ab in b])
	G = [0] * max(1, len(a) - len(b) + 1)
	I = pow(b[-1], -1, A)
	while len(a) >= len(b) and (not (len(a) == 1 and a[0] == 0)):
		D = len(a) - len(b)
		H = a[-1] * I % A
		G[D] = H
		for F in range(len(b)):
			a[D + F] = (a[D + F] - H * b[F]) % A
		P(a)
	return (P(G), a)

def _pgcd(a, b, mod):
	A = mod
	a = P([ab % A for ab in a])
	b = P([ac % A for ac in b])
	while not (len(b) == 1 and b[0] == 0):
		a, b = (b, _pmod(a, b, A))
	C = pow(a[-1], -1, A)
	return [aa * C % A for aa in a]

def _ppowmod(base, e, m, mod):
	E = base
	A = mod
	if len(m) == 7 and len(E) <= 6 and (m[6] % A == 1) and (m[5] % A == A - 2) and (m[4] % A == 1) and (m[3] % A == 2) and (m[2] % A == 0) and (m[1] % A == A - 4) and (m[0] % A == 3):
		return P(_ppow_h(E, e, A))
	if len(m) == 3 and m[2] % A == 1:
		I, J = (-m[0] % A, -m[1] % A)
		F, G = (1, 0)
		C, D = (E[0] % A if E else 0, E[1] % A if len(E) > 1 else 0)
		while e > 0:
			if e & 1:
				M = G * D
				F, G = ((F * C + M * I) % A, (F * D + G * C + M * J) % A)
			M = D * D
			C, D = ((C * C + M * I) % A, (2 * C * D + M * J) % A)
			e >>= 1
		return [F, G] if G else [F]
	if len(m) == 4 and m[3] % A == 1:
		I, J, O = (-m[0] % A, -m[1] % A, -m[2] % A)
		F, G, N = (1, 0, 0)
		C, D, H = (E[0] % A if E else 0, E[1] % A if len(E) > 1 else 0, E[2] % A if len(E) > 2 else 0)
		while e > 0:
			if e & 1:
				K = N * H
				L = G * H + N * D + K * O
				F, G, N = ((F * C + L * I) % A, (F * D + G * C + K * I + L * J) % A, (F * H + G * D + N * C + K * J + L * O) % A)
			K = H * H
			L = 2 * D * H + K * O
			C, D, H = ((C * C + L * I) % A, (2 * C * D + K * I + L * J) % A, (2 * C * H + D * D + K * J + L * O) % A)
			e >>= 1
		return P([F, G, N])
	R = [1]
	Q = _pmod(E, m, A)
	while e > 0:
		if e & 1:
			R = _pmod(f(R, Q, A), m, A)
		Q = _pmod(f(Q, Q, A), m, A)
		e >>= 1
	return R

def i(f, mod):
	A = mod
	f = P([ac % A for ac in f])
	M = pow(f[-1], -1, A)
	f = [aa * M % A for aa in f]
	N = [ab * f[ab] % A for ab in range(1, len(f))]
	if len(_pgcd(f, N, A)) != 1:
		return
	H = []
	F = [0, 1]
	D = f[:]
	G = 1
	while len(D) - 1 >= 2 * G:
		F = _ppowmod(F, A, D, A)
		I = F[:] + [0] * max(0, 2 - len(F))
		I[1] = (I[1] - 1) % A
		K = _pgcd(I, D, A)
		L = len(K) - 1
		if L > 0:
			H.extend([G] * (L // G))
			D, O = g(D, K, A)
			F = _pmod(F, D, A)
		G += 1
	if len(D) - 1 > 0:
		H.append(len(D) - 1)
	return sorted(H)

def _roots_mod(f, mod):
	A = mod
	K = random.Random(12345)
	f = P([ab % A for ab in f])
	L = pow(f[-1], -1, A)
	f = [aa * L % A for aa in f]
	M = len(f) <= 7 and _pmod(ledger.H_COEFFS, f, A) == [0]
	H, D = ([], [f])
	while D:
		C = D.pop()
		E = len(C) - 1
		if E == 0:
			continue
		if E == 1:
			H.append(-C[0] % A)
			continue
		while True:
			I = checks_descent.rand_below(K.getrandbits, A)
			if M and 4 <= E <= 5:
				F = _pmod(_ppow_h([I, 1], (A - 1) // 2, A), C, A)
			else:
				F = _ppowmod([I, 1], (A - 1) // 2, C, A)
			F[0] = (F[0] - 1) % A
			G = _pgcd(F, C, A)
			if 0 < len(G) - 1 < E:
				N, Q = g(C, G, A)
				D.append(G)
				D.append(N)
				break
	return sorted(H)

def _isp(n):
	if n < 2:
		return False
	for D in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
		if n == D:
			return True
		if n % D == 0:
			return False
	B, E = (n - 1, 0)
	while B % 2 == 0:
		B >>= 1
		E += 1
	for F in (2, 7, 61) if n < 4759123141 else (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
		if F % n == 0:
			continue
		A = pow(F, B, n)
		if A in (1, n - 1):
			continue
		for G in range(E - 1):
			A = A * A % n
			if A == n - 1:
				break
		else:
			return False
	return True
AH = {ac: (1 << ac, 1 << ac - 1, (1 << ac) - 1, ac, 2 * ac, 3 * ac, 4 * ac, 5 * ac) for ac in (32, 44, 88)}

def _mh_int(a, b):
	E, F, G, H, I, J = a
	K, L, M, N, O, P = b
	W = E * K
	U = E * L + F * K
	V = E * M + F * L + G * K
	T = E * N + F * M + G * L + H * K
	R = E * O + F * N + G * M + H * L + I * K
	S = E * P + F * O + G * N + H * M + I * L + J * K
	A = F * P + G * O + H * N + I * M + J * L
	B = G * P + H * O + I * N + J * M
	C = H * P + I * O + J * N
	D = I * P + J * O
	Q = J * P
	if Q:
		D += 2 * Q
		C -= Q
		B -= 2 * Q
		S += 4 * Q
		R -= 3 * Q
	if D:
		C += 2 * D
		B -= D
		A -= 2 * D
		R += 4 * D
		T -= 3 * D
	if C:
		B += 2 * C
		A -= C
		S -= 2 * C
		T += 4 * C
		V -= 3 * C
	if B:
		A += 2 * B
		S -= B
		R -= 2 * B
		V += 4 * B
		U -= 3 * B
	if A:
		S += 2 * A
		R -= A
		T -= 2 * A
		U += 4 * A
		W -= 3 * A
	return (W, U, V, T, R, S)

def _pmul_h(a, b, mod):
	return [aa % mod for aa in _mh_int(a, b)]

def _ppow_h(a, e, mod):
	A = mod
	if e > 0 and len(a) >= 2 and (a[0] == 0) and (a[1] == 1) and (not any(a[2:])):
		D, E, F, G, H, I = (0, 1, 0, 0, 0, 0)
		for X in bin(e)[3:]:
			W = D * D
			T = 2 * D * E
			U = 2 * D * F + E * E
			R = 2 * (D * G + E * F)
			O = 2 * (D * H + E * G) + F * F
			P = 2 * (D * I + E * H + F * G)
			J = 2 * (E * I + F * H) + G * G
			K = 2 * (F * I + G * H)
			L = 2 * G * I + H * H
			M = 2 * H * I
			N = I * I
			if N:
				M += 2 * N
				L -= N
				K -= 2 * N
				P += 4 * N
				O -= 3 * N
			if M:
				L += 2 * M
				K -= M
				J -= 2 * M
				O += 4 * M
				R -= 3 * M
			if L:
				K += 2 * L
				J -= L
				P -= 2 * L
				R += 4 * L
				U -= 3 * L
			if K:
				J += 2 * K
				P -= K
				O -= 2 * K
				U += 4 * K
				T -= 3 * K
			if J:
				P += 2 * J
				O -= J
				R -= 2 * J
				T += 4 * J
				W -= 3 * J
			D, E, F, G, H, I = (W % A, T % A, U % A, R % A, O % A, P % A)
			if X == '1':
				Q = I
				D, E, F, G, H, I = (-3 * Q % A, (D + 4 * Q) % A, E, (F - 2 * Q) % A, (G - Q) % A, (H + 2 * Q) % A)
		return [D, E, F, G, H, I]
	V = [1, 0, 0, 0, 0, 0]
	S = [a[aa] % A if aa < len(a) else 0 for aa in range(6)]
	while e > 0:
		if e & 1:
			V = _pmul_h(V, S, A)
		S = _pmul_h(S, S, A)
		e >>= 1
	return V

def _pinv_h(a, mod):
	A = mod
	G, D = ([aa % A for aa in ledger.H_COEFFS], P([ab % A for ab in a]))
	F, H = ([0], [1])
	while not (len(D) == 1 and D[0] == 0):
		K, L = g(G, D, A)
		I = f(K, H, A)
		M = max(len(F), len(I))
		N = P([((F[ac] if ac < len(F) else 0) - (I[ac] if ac < len(I) else 0)) % A for ac in range(M)])
		G, D, F, H = (D, L, H, N)
	O = pow(G[0], -1, A)
	return ([ad * O % A for ad in F] + [0] * 6)[:6]

def _norm_Kh_exact(coeffs_int):
	B = [[F(0)] * 6 for aa in range(6)]
	G = [F(ab) for ab in coeffs_int]
	for A in range(6):
		for D in range(6):
			B[D][A] = G[D]
		L = G[5]
		J = [F(0)] + G[:5]
		for E in range(6):
			J[E] -= L * ledger.H_COEFFS[E]
		G = J
	H = F(1)
	for A in range(6):
		I = next((C for C in range(A, 6) if B[C][A] != 0))
		if I != A:
			B[A], B[I] = (B[I], B[A])
			H = -H
		K = B[A][A]
		H *= K
		for D in range(A + 1, 6):
			if B[D][A] != 0:
				M = B[D][A] / K
				for E in range(A, 6):
					B[D][E] -= M * B[A][E]
	return int(H)

def _pmul_h_q(a, b):
	A = [F(0)] * 11
	for E in range(6):
		for B in range(6):
			A[E + B] += a[E] * b[B]
	for D in range(10, 5, -1):
		G = A[D]
		if G:
			A[D] = F(0)
			for B in range(6):
				A[D - 6 + B] -= G * ledger.H_COEFFS[B]
	return A[:6]

def verify_tower_algebra_and_crt():
	k = pow(ledger.P_BN254, 12, ledger.R_BN254) == 1 and pow(ledger.P_BN254, 6, ledger.R_BN254) != 1 and (pow(ledger.P_BN254, 4, ledger.R_BN254) != 1)
	P = [0, 1, 0, 0, 0, 0]
	AU = pow(3, -1, ledger.P_BN254)
	AV = [aa * AU % ledger.P_BN254 for aa in SIGMA_NUM]
	AW = _ppow_h(P, ledger.P_BN254, ledger.P_BN254)
	l = _ppow_h(AW, ledger.P_BN254, ledger.P_BN254)
	m = _ppow_h(l, ledger.P_BN254, ledger.P_BN254)
	n = _ppow_h(m, ledger.P_BN254, ledger.P_BN254)
	AX = _ppow_h(_ppow_h(n, ledger.P_BN254, ledger.P_BN254), ledger.P_BN254, ledger.P_BN254)
	o = AX == P and l != P and (m != P)
	AY = n == AV
	p = [F(ab, 3) for ab in SIGMA_NUM]
	W = [[F(1)] + [F(0)] * 5, p]
	for _ in range(4):
		W.append(_pmul_h_q(W[-1], p))
	AZ = [sum((ledger.W_COEFFS[A] * W[A][ac] for A in range(6))) for ac in range(6)]
	q = AZ == [F(ah) for ah in ledger.W_COEFFS]
	r = [-ad % ledger.P_BN254 for ad in G_LEAD_COEFFS]
	Aa = _ppow_h(r, (ledger.P_BN254 - 1) // 2, ledger.P_BN254)
	X, R = (Aa, [1, 0, 0, 0, 0, 0])
	s = t = None
	for u in range(10):
		R = _pmul_h(R, X, ledger.P_BN254)
		if u == 5:
			s = R[:]
		if u == 9:
			t = R[:]
		X = _ppow_h(X, ledger.P_BN254, ledger.P_BN254)
	v = [ledger.P_BN254 - 1, 0, 0, 0, 0, 0]
	w = s == v
	x = AY and t == v
	A = pow(ledger.P_BN254, 10, ledger.R_BN254)
	Ab = 36 * ledger.U_BN254 ** 3 + 18 * ledger.U_BN254 ** 2 + 6 * ledger.U_BN254 + 2
	y = A == Ab and (A * A - A + 1) % ledger.R_BN254 == 0 and ((pow(A, 3, ledger.R_BN254) + 1) % ledger.R_BN254 == 0)
	Ac = _pinv_h(r, ledger.P_BN254)
	Y = [0] * 6
	Z = [1, 0, 0, 0, 0, 0]
	for b in (0, 2, 4, 6, 8):
		Ad = _pmul_h([ak % ledger.P_BN254 for ak in F_REC_COEFFS[b]], Z, ledger.P_BN254)
		Y = [(ai + aj) % ledger.P_BN254 for ai, aj in zip(Y, Ad)]
		Z = _pmul_h(Z, Ac, ledger.P_BN254)
	z = all((A == 0 for A in Y))
	A0, A1, A2 = (abs(_norm_Kh_exact(ledger.W_COEFFS)), abs(_norm_Kh_exact(F_REC_COEFFS[8])), abs(_norm_Kh_exact(F_REC_COEFFS[0])))
	A3 = i(ledger.H_COEFFS, ledger.R_BN254)
	A4 = _roots_mod(ledger.H_COEFFS, ledger.R_BN254)
	c, d = ([], [])
	for A6 in A4:
		Ae = sum((ledger.W_COEFFS[A] * pow(A6, A, ledger.R_BN254) for A in range(6))) % ledger.R_BN254
		c.append(i([1, 0, ((ledger.U_BN254 + 1) * Ae + 2) % ledger.R_BN254], ledger.R_BN254))
		A8 = [0] * 9
		for b, Af in F_REC_COEFFS.items():
			A8[b] = sum((Af[A] * pow(A6, A, ledger.R_BN254) for A in range(6))) % ledger.R_BN254
		d.append(i(A8, ledger.R_BN254))
	A9 = A3 == [1, 1, 1, 1, 1, 1] and len(A4) == 6 and (T.gcd(abs(_norm_Kh_exact(G_LEAD_COEFFS)), ledger.R_BN254) == 1) and all((A == [1, 1] for A in c)) and all((A == [2, 2, 2, 2] for A in d))
	e = ledger.load_data()['t4_geom']
	AA = e['SMAT']

	def AB(G):
		return max((abs(sum((AA[D][A] * G[D][E] * AA[E][B] for D in range(6) for E in range(6))) - G[A][B]) for A in range(6) for B in range(6)))
	AC, AD = (AB(e['GA']), AB(e['GB']))
	AE = T.gcd(ledger.R_BN254, pow(ledger.P_BN254, 6, ledger.R_BN254) - 1) == 1
	AF = [(17 * ae + 3) % ledger.P_BN254 for ae in range(6)]
	AG = [(29 * af + 11) % ledger.P_BN254 for af in range(6)]
	f = [(7 * ag + 5) % ledger.P_BN254 for ag in range(6)]
	AH = _pinv_h(AF, ledger.P_BN254)
	Ag = _pmul_h(AG, AH, ledger.P_BN254)
	Ah = _pmul_h(Ag, f, ledger.P_BN254)
	AI = _pmul_h(f, AH, ledger.P_BN254)
	AJ = _pmul_h(AI, AF, ledger.P_BN254) == f and _pmul_h(AI, AG, ledger.P_BN254) == Ah

	def Ai(n):
		B, D = (n - 1, 0)
		while B % 2 == 0:
			B //= 2
			D += 1
		for E in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
			if E % n == 0:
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
	S = 1
	for Aj in NTT3_PRIMES:
		S *= Aj

	def Ak(p):
		B = (1 << 64) - 1
		N = pow(1 << 64, 2, p)
		I = -pow(p, -1, 1 << 64) & B
		D = random.Random(p & 4294967295)
		L = [(p - 1, p - 1), (p - 2, p - 2), (2 * p - 1, 2 * p - 1), (p - 1, 2 * p - 1), (0, p - 1), (1, p - 2)] + [(D.randrange(2 * p), D.randrange(2 * p)) for al in range(32)]
		for E, F in L:
			G = E * F
			M = (G & B) * I & B
			H = G + M * p
			if H >= 1 << 128:
				return False
			A = H >> 64
			if A >= 2 * p:
				return False
			if A >= p:
				A -= p
			if A != E * F * pow(1 << 64, -1, p) % p:
				return False
		return True
	AL = all((Ak(A) for A in NTT3_PRIMES))

	def Al(p):
		I = (1 << 64) - 1
		F = random.Random((p ^ 21930) & 4294967295)
		for M in range(64):
			B = F.randrange(p)
			D = F.randrange(p)
			E = F.randrange(p)
			J = (E << 64) // p
			L = D * J >> 64
			A = D * E - L * p & I
			if A >= 2 * p:
				return False
			if A >= p:
				A -= p
			G = B + A
			if G >= p:
				G -= p
			H = B - A
			if H < 0:
				H += p
			if G != (B + D * E) % p or H != (B - D * E) % p:
				return False
		return True
	AM = all((Al(A) for A in NTT3_PRIMES))
	M, D, L = NTT3_PRIMES
	AN = pow(M, -1, D)
	AO = pow(M * D % L, -1, L)
	g = random.Random(20261120)
	h = True
	for _ in range(32):
		V = g.randrange(S)
		AP, Am, An = (V % M, V % D, V % L)
		Ao = (Am - AP) % D * AN % D
		AQ = AP + Ao * M
		Ap = (An - AQ % L) % L * AO % L
		Aq = AQ + Ap * M * D
		if Aq != V:
			h = False

	def j(arr, w_root, p, inv=False):
		r = w_root
		M = len(arr)
		A = 2 * p
		A3 = (1 << 64) - 1
		i = pow(r, -1, p) if inv else r

		def N(v, w, wp):
			C = v * wp >> 64
			B = v * w - C * p & A3
			if B >= A:
				return -1
			return B
		T = M
		a = []
		if T % 3 == 0:
			a.append(3)
			T //= 3
		while T % 4 == 0:
			a.append(4)
			T //= 4
		if T == 2:
			a.append(2)
			T //= 2
		F = [0] * M
		for s in range(M):
			t = s
			j = 0
			for S in reversed(a):
				j = j * S + t % S
				t //= S
			F[j] = arr[s] % p
		u = pow(i, M // 4, p)
		A4 = (u << 64) // p
		b = pow(i, M // 3, p) if M % 3 == 0 else 1
		v = (b << 64) // p
		k = b * b % p
		w = (k << 64) // p
		U = 1
		for S in a:
			I = U
			U *= S
			l = pow(i, M // U, p)
			D = 1
			V = []
			if S == 4:
				for x in range(I):
					P = D * D % p
					h = P * D % p
					V.append((D, (D << 64) // p, P, (P << 64) // p, h, (h << 64) // p))
					D = D * l % p
				for G in range(0, M, U):
					for E in range(I):
						D, c, P, m, h, A5 = V[E]
						W = F[G + E]
						Q = N(F[G + E + I], D, c)
						R = N(F[G + E + 2 * I], P, m)
						n = N(F[G + E + 3 * I], h, A5)
						if Q < 0 or R < 0 or n < 0:
							return
						X = W + R
						X = X - A if X >= A else X
						Y = W + A - R
						Y = Y - A if Y >= A else Y
						Z = Q + n
						Z = Z - A if Z >= A else Z
						o = N(Q + A - n, u, A4)
						if o < 0:
							return
						K = X + Z
						K = K - A if K >= A else K
						O = X + A - Z
						O = O - A if O >= A else O
						L = Y + o
						L = L - A if L >= A else L
						d = Y + A - o
						d = d - A if d >= A else d
						F[G + E], F[G + E + I], F[G + E + 2 * I], F[G + E + 3 * I] = (K, L, O, d)
			elif S == 2:
				for x in range(I):
					V.append((D, (D << 64) // p))
					D = D * l % p
				for G in range(0, M, U):
					for E in range(I):
						D, c = V[E]
						y = F[G + E]
						q = N(F[G + E + I], D, c)
						if q < 0:
							return
						K = y + q
						K = K - A if K >= A else K
						L = y + A - q
						L = L - A if L >= A else L
						F[G + E], F[G + E + I] = (K, L)
			else:
				for x in range(I):
					P = D * D % p
					V.append((D, (D << 64) // p, P, (P << 64) // p))
					D = D * l % p
				for G in range(0, M, U):
					for E in range(I):
						D, c, P, m = V[E]
						W = F[G + E]
						Q = N(F[G + E + I], D, c)
						R = N(F[G + E + 2 * I], P, m)
						if Q < 0 or R < 0:
							return
						e = Q + R
						e = e - A if e >= A else e
						K = W + e
						K = K - A if K >= A else K
						z = N(Q, b, v)
						A0 = N(R, k, w)
						A1 = N(Q, k, w)
						A2 = N(R, b, v)
						if min(z, A0, A1, A2) < 0:
							return
						f = z + A0
						f = f - A if f >= A else f
						L = W + f
						L = L - A if L >= A else L
						g = A1 + A2
						g = g - A if g >= A else g
						O = W + g
						O = O - A if O >= A else O
						F[G + E], F[G + E + I], F[G + E + 2 * I] = (K, L, O)
		if inv:
			A6 = pow(M, -1, p)
			return [an * A6 % p for an in F]
		return [am % p for am in F]

	def AR(n_len):
		A = n_len
		N = [g.randrange(1 << 64) for ao in range(A // 2)] + [0] * (A - A // 2)
		P = [g.randrange(1 << 64) for ap in range(A // 2)] + [0] * (A - A // 2)
		Q = [0] * A
		for E in range(A // 2):
			for R in range(A // 2):
				Q[E + R] += N[E] * P[R]
		F = []
		for B in NTT3_PRIMES:
			H = 2
			while pow(H, (B - 1) // 2, B) == 1 or pow(H, (B - 1) // 3, B) == 1:
				H += 1
			I = pow(H, (B - 1) // A, B)
			S = j(N, I, B, False)
			T = j(P, I, B, False)
			if S is None or T is None:
				return False
			X = [S[aq] * T[aq] % B for aq in range(A)]
			U = j(X, I, B, True)
			if U is None:
				return False
			F.append(U)
		for E in range(A):
			V, Y, Z = (F[0][E], F[1][E], F[2][E])
			a = (Y - V) % D * AN % D
			W = V + a * M
			b = (Z - W % L) % L * AO % L
			if W + b * M * D != Q[E]:
				return False
		return True
	AS = AR(16) and AR(24)
	AT = len(NTT3_PRIMES) == 3 and all((A < 1 << 62 and (A - 1) % (3 * (1 << 55)) == 0 and Ai(A) for A in NTT3_PRIMES)) and (S > (1 << 54) * ((1 << 64) - 1) ** 2) and AL and AM and h and AS
	Ar = k and o and w and x and q and y and z and A9 and AE and AJ and AT and (A0 == 216) and (A1 == 1) and (A2 == 729) and (AC < 1e-10) and (AD < 1e-10)
	return dict(ok=Ar, ord_r_p_12=k, h_irred_mod_p=o, g_rec_irred_mod_p6=w, tau_is_frob10=x, sigma_fixes_w_exact=q, chi_192bit_ok=y, f_rec_vanishes_at_inv_uw=z, gcd_r_p6_minus_1_is_1=AE, boot_identity_ok=AJ, ntt3_primes_verified=AT, ntt3_montgomery_no_carry_ok=AL, ntt3_shoup_butterfly_ok=AM, ntt3_garner_crt_ok=h, ntt3_r4_r3_shoup_conv_ok=AS, ntt3_prod_bits=round(log2(S), 3), norm_w=A0, norm_f_lead=A1, norm_f_const=A2, mod_r_h_degs=A3, mod_r_g_degs=c, mod_r_f_degs=d, mod_r_crt_all_deg2_ok=A9, sigma_iso_err_Ga=AC, sigma_iso_err_Gb=AD)

def build_exact_int_geom(T4=None):
	D = T4
	if D is None:
		D = ledger.load_data()['t4_geom']
	P, L, B = (D['GA'], D['UMATS'], D['SMAT'])

	def A(A, B):
		return [[sum((A[ah][C] * B[C][ai] for C in range(6))) for ai in range(6)] for ah in range(6)]

	def H(A):
		return [[A[ak][aj] for ak in range(6)] for aj in range(6)]
	M = 1 << 16
	E = [[round(P[aa][ad] * M) for ad in range(6)] for aa in range(6)]
	for J in range(6):
		for O in range(J + 1, 6):
			E[O][J] = E[J][O]
	K = A(B, B)
	Q = A(H(B), A(E, B))
	R = A(H(K), A(E, K))
	F = [[E[ab][ae] + Q[ab][ae] + R[ab][ae] for ae in range(6)] for ab in range(6)]
	assert A(H(B), A(F, B)) == F
	S = [[[A(H(ac), A(F, ac))[af][ag] - F[af][ag] for ag in range(6)] for af in range(6)] for ac in L]
	return (F, S, L, B, K, 3 * M)

def verify_exhaustive_fd(R2=50.0):
	A6 = ledger.load_data()['t4_geom']
	A7, Be, Ad, Bf, Bg, A8 = build_exact_int_geom(A6)

	def Ae(M):
		return tuple((tuple(M[B]) for B in range(6)))
	from math import sumprod as _sp
	Af, B6 = (Ae(Bf), Ae(Bg))
	B7 = tuple((Ae(A) for A in Ad))

	def A9(m, v):
		return (_sp(m[0], v), _sp(m[1], v), _sp(m[2], v), _sp(m[3], v), _sp(m[4], v), _sp(m[5], v))

	def B8(Mat, v):
		D = 0
		for A in range(6):
			B = v[A]
			if B:
				D += Mat[A][A] * B * B
				for E in range(A + 1, 6):
					if v[E]:
						D += 2 * Mat[A][E] * B * v[E]
		return D
	Ag = int(round(R2 * A8))
	from fractions import Fraction as A0
	from math import isqrt
	AA = [A0(0)] * 6
	A1 = [[A0(1 if aa == ai else 0) for ai in range(6)] for aa in range(6)]
	for P in range(6):
		g = A0(A7[P][P]) - sum((A1[P][A] * A1[P][A] * AA[A] for A in range(P)))
		assert g > 0
		AA[P] = g
		for q in range(P + 1, 6):
			A1[q][P] = (A0(A7[q][P]) - sum((A1[q][A] * A1[P][A] * AA[A] for A in range(P)))) / g
	AB, AL = ([], [0] * 6)

	def B9(idx, rem):
		A = idx
		B = sum((A1[B][A] * AL[B] for B in range(A + 1, 6)))
		D = rem / AA[A]
		E = A0(isqrt(D.numerator * D.denominator) + 1, D.denominator)
		J = AA[A]
		for F in range((-B - E).__floor__(), (-B + E).__ceil__() + 1):
			G = F + B
			H = rem - J * G * G
			if H >= 0:
				AL[A] = F
				if A == 0:
					if any(AL):
						AB.append(tuple(AL))
				else:
					B9(A - 1, H)
	B9(5, A0(Ag))

	def Bh(p):
		if (-p[0], -p[1], -p[2], -p[3], -p[4], -p[5]) < p:
			return False
		for E in range(6):
			F = B8(Be[E], p)
			if F < 0:
				return False
			if F == 0:
				D = A9(B7[E], p)
				for A in (D, A9(Af, D), A9(B6, D)):
					G = (-A[0], -A[1], -A[2], -A[3], -A[4], -A[5])
					if (G if G < A else A) < p:
						return False
		for I in (Af, B6):
			B = A9(I, p)
			H = (-B[0], -B[1], -B[2], -B[3], -B[4], -B[5])
			if (H if H < B else B) < p:
				return False
		return True
	Bi = set(AB)
	Ah = set()
	AC = []
	for AM in AB:
		if AM in Ah:
			continue
		Ai = [AM]
		Aj = {AM}
		Ah.add(AM)
		while Ai:
			Bj = Ai.pop()
			for Bk in B7 + (Af,):
				X = A9(Bk, Bj)
				for AD in (X, (-X[0], -X[1], -X[2], -X[3], -X[4], -X[5])):
					if AD in Bi and AD not in Aj:
						Aj.add(AD)
						Ah.add(AD)
						Ai.append(AD)
		AC.append(Aj)
	Ak = Al = Am = 0
	for Bl in AC:
		P = sum((1 for A in Bl if Bh(A)))
		if P == 1:
			Ak += 1
		elif P == 0:
			Al += 1
		else:
			Am += P - 1
	BA = max((abs(A7[A][B] / float(A8) - A6['GA'][A][B]) for A in range(6) for B in range(6)))

	def BB(a, b):
		B = [0] * 11
		for D in range(6):
			for A in range(6):
				B[D + A] += a[D] * b[A]
		for E in range(10, 5, -1):
			F = B[E]
			for A in range(6):
				B[E - 6 + A] -= F * ledger.H_COEFFS[A]
		return B[:6]

	def Bm(p):
		B, A = ([], list(p))
		for G in range(6):
			B.append(A)
			if G < 5:
				D = [0] + A[:5]
				E = A[5]
				if E:
					for F in range(6):
						D[F] -= E * ledger.H_COEFFS[F]
				A = D
		return sum((B[A][A] for A in range(6)))
	if _OHM_CACHE is None:
		is_ideal_primitive_oh([1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0])
	Bn = _OHM_CACHE
	Bo = all((BB(ledger.ZK_NUM[A], ledger.ZK_NUM[B]) == [3 * sum((Bn[A][B][C] * ledger.ZK_NUM[C][aD] for C in range(6))) for aD in range(6)] for A in range(6) for B in range(6)))
	Bp = [[1, 0, 1, -1, -3, -3], [0, 1, -1, 0, -1, -1], [0, 0, -1, 1, 1, 3], [0, 0, -1, -1, 0, 2], [0, 0, 1, 0, 1, -1], [0, 0, 0, 1, 1, 2]]
	Bq = [[sum((Bp[A][aj] * ledger.ZK_NUM[A][an] for A in range(6))) for an in range(6)] for aj in range(6)] == [[3 if ak == ao else 0 for ao in range(6)] for ak in range(6)]
	BC = ledger.det6_bareiss([[Bm(BB(ledger.ZK_NUM[al], ledger.ZK_NUM[ap])) // 9 for ap in range(6)] for al in range(6)])

	def r(a, p):
		A = [ay % p for ay in a]
		while len(A) > 1 and A[-1] == 0:
			A.pop()
		return A

	def AN(a, b):
		A = [0] * (len(a) + len(b) - 1)
		for C, D in enumerate(a):
			for E, F in enumerate(b):
				A[C + E] += D * F
		return A

	def An(a, b, p):
		a, b = (r(a, p), r(b, p))
		while b != [0]:
			A = a[:]
			D = pow(b[-1], -1, p)
			while len(A) >= len(b) and A != [0]:
				G = A[-1] * D % p
				F = len(A) - len(b)
				for E in range(len(b)):
					A[F + E] = (A[F + E] - G * b[E]) % p
				A = r(A, p)
			a, b = (b, A)
		D = pow(a[-1], -1, p)
		return [az * D % p for az in a]
	Ao = [1, 0, 1, 1]
	BD = AN(Ao, Ao)
	Br = r(BD, 2) == r(ledger.H_COEFFS, 2) and An(Ao, [(ledger.H_COEFFS[ar] - BD[ar]) // 2 for ar in range(7)], 2) == [1]
	AO = [14, 6, 18, 1]
	AP = [6, 1]
	BE = AN(AN(AP, AP), AN(AP, AO))
	Bs = r(BE, 19) == r(ledger.H_COEFFS, 19) and An(AO, [at * AO[at] for at in range(1, 4)], 19) == [1] and (sum((AO[A] * pow(13, A, 19) for A in range(4))) % 19 != 0) and (An(AP, [(ledger.H_COEFFS[au] - BE[au]) // 19 for au in range(7)], 19) == [1])
	Ap = Bo and Bq and (BC == -2 ** 9 * 19 ** 2) and Br and Bs
	from decimal import Decimal as D, Context as BF, ROUND_FLOOR as Bt, ROUND_CEILING as BG
	j, h = (BF(prec=55, rounding=Bt), BF(prec=55, rounding=BG))
	k, c, Y, Bu, R, W, AQ, BH = (j.add, h.add, j.subtract, h.subtract, j.multiply, h.multiply, j.divide, h.divide)
	A = lambda x: (D(x), D(x))
	S = lambda a, b: (k(a[0], b[0]), c(a[1], b[1]))
	Z = lambda a, b: (Y(a[0], b[1]), Bu(a[1], b[0]))
	L = lambda a, b: (min((R(A, B) for A in a for B in b)), max((W(A, B) for A in a for B in b)))
	d = lambda a: (D(0), max(W(a[0], a[0]), W(a[1], a[1]))) if a[0] <= 0 <= a[1] else (R(a[0], a[0]), W(a[1], a[1])) if a[0] > 0 else (R(a[1].copy_negate(), a[1].copy_negate()), W(a[0].copy_negate(), a[0].copy_negate()))

	def i(a, b):
		assert b[0] > 0 or b[1] < 0
		return (min((AQ(A, B) for A in a for B in b)), max((BH(A, B) for A in a for B in b)))

	def AR(a):
		A, B = (j.sqrt(a[0]), h.sqrt(a[1]))
		while W(A, A) > a[0]:
			A = j.next_minus(A)
		while R(B, B) < a[1]:
			B = h.next_plus(B)
		return (A, B)
	AE = D('1e-40')
	Bv, Bw = (Y(D(1), AE), c(D(1), AE))
	BI = lambda a: (Y(j.ln(a[0]), AE), c(h.ln(a[1]), AE))
	BJ = lambda a: (R(j.exp(a[0]), Bv), W(h.exp(a[1]), Bw))
	BK = lambda a, b: (S(a[0], b[0]), S(a[1], b[1]))
	Aq = lambda a, b: (Z(L(a[0], b[0]), L(a[1], b[1])), S(L(a[0], b[1]), L(a[1], b[0])))
	BL = [D(ab) for ab in ledger.H_COEFFS]
	BM = [D(ac * ledger.H_COEFFS[ac]) for ac in range(1, 7)]
	l = D('1e-40')
	s = []
	Ar = True
	for T in range(3):
		e, f = (D(str(A6['EMB_ZK'][T][1][0])), D(str(A6['EMB_ZK'][T][1][1])))
		for _ in range(7):
			AF, m = (BL[6], D(0))
			t, u = (BM[5], D(0))
			for F in range(5, -1, -1):
				AF, m = (k(Y(R(AF, e), R(m, f)), BL[F]), k(R(AF, f), R(m, e)))
			for F in range(4, -1, -1):
				t, u = (k(Y(R(t, e), R(u, f)), BM[F]), k(R(t, f), R(u, e)))
			BN = k(R(t, t), R(u, u))
			e = Y(e, AQ(k(R(AF, t), R(m, u)), BN))
			f = Y(f, AQ(Y(R(m, t), R(AF, u)), BN))
		AS = ((e, e), (f, f))
		b = [(A(0), A(0))] * 7
		b[0] = (A(ledger.H_COEFFS[6]), A(0))
		for A2 in range(5, -1, -1):
			for F in range(6, 0, -1):
				b[F] = BK(Aq(b[F], AS), b[F - 1])
			b[0] = BK(Aq(b[0], AS), (A(ledger.H_COEFFS[A2]), A(0)))
		As = AR(S(d(b[0][0]), d(b[0][1])))[1]
		At = W(l, l)
		for F in range(2, 7):
			As = c(As, W(AR(S(d(b[F][0]), d(b[F][1])))[1], At))
			At = W(At, l)
		if not As < R(AR(S(d(b[1][0]), d(b[1][1])))[0], l):
			Ar = False
		s.append(((Y(e, l), c(e, l)), (Y(f, l), c(f, l))))
	Bx = all((A[1][0] > D('0.05') for A in s)) and all((max(Y(s[A][0][0], s[B][0][0]).copy_abs(), Y(s[A][1][0], s[B][1][0]).copy_abs()) > D('0.05') for A in range(3) for B in range(A + 1, 3)))
	v = []
	for AS in s:
		AT = [(A(1), A(0))]
		for _ in range(5):
			AT.append(Aq(AT[-1], AS))
		n = []
		for F in range(6):
			w, x = (A(0), A(0))
			for A2 in range(6):
				if ledger.ZK_NUM[F][A2]:
					AG = A(ledger.ZK_NUM[F][A2])
					w = S(w, L(AG, AT[A2][0]))
					x = S(x, L(AG, AT[A2][1]))
			n.append((i(w, A(3)), i(x, A(3))))
		v.append(n)
	BO = i(A(str(A6['GA'][0][0])), A(3))
	AU = []
	for o in range(6):
		n = []
		for T in range(6):
			Au = A(0)
			for F in range(3):
				Au = S(Au, S(L(v[F][o][0], v[F][T][0]), L(v[F][o][1], v[F][T][1])))
			n.append(L(BO, Au))
		AU.append(n)
	BP = A('0.88')
	AV = [[A(1 if ad == am else 0) for am in range(6)] for ad in range(6)]
	Av = [A(0)] * 6
	BQ = True
	for P in range(6):
		g = Z(AU[P][P], BP)
		for F in range(P):
			g = Z(g, L(d(AV[P][F]), Av[F]))
		if g[0] <= 0:
			BQ = False
			break
		Av[P] = g
		for q in range(P + 1, 6):
			Aw = AU[q][P]
			for F in range(P):
				Aw = Z(Aw, L(L(AV[q][F], AV[P][F]), Av[F]))
			AV[q][P] = i(Aw, g)
	Ax = A(0)
	for o in range(6):
		for T in range(6):
			Ax = S(Ax, d(Z(i(A(A7[o][T]), A(A8)), AU[o][T])))
	AW = i(AR(Ax), BP)[1]
	AH = A('1e-4')
	A3 = []
	for m in range(6):
		n = []
		for T in range(3):
			w, x = (A(0), A(0))
			for F in range(6):
				if Ad[m][F][0]:
					AG = A(Ad[m][F][0])
					w = S(w, L(AG, v[T][F][0]))
					x = S(x, L(AG, v[T][F][1]))
			n.append(S(d(w), d(x)))
		A3.append(n)

	def BR(m):
		return S(Z(L(m[0][0], Z(L(m[1][1], m[2][2]), L(m[1][2], m[2][1]))), L(m[0][1], Z(L(m[1][0], m[2][2]), L(m[1][2], m[2][0])))), L(m[0][2], Z(L(m[1][0], m[2][1]), L(m[1][1], m[2][0]))))
	AX = []
	for o in range(6):
		for T in range(o + 1, 6):
			BS = [[Z(A3[o][av], A(1)) for av in range(3)], [Z(A3[T][aw], A(1)) for aw in range(3)], [A(1)] * 3]
			Ay = BR(BS)
			if Ay[0] <= D('1e-20') and Ay[1] >= D('-1e-20'):
				continue
			X = []
			for Az in range(3):
				AY = [ax[:] for ax in BS]
				AY[0][Az] = AY[1][Az] = (AH[1].copy_negate(), AH[0].copy_negate())
				AY[2][Az] = A(1)
				X.append(i(BR(AY), Ay))
			if all((A[0] > 0 for A in X)):
				BT = True
				for By in range(6):
					A_ = A(0)
					for F in range(3):
						A_ = S(A_, L(X[F], Z(A3[By][F], A(1))))
					if A_[1] < Y(AH[0].copy_negate(), D('1e-20')):
						BT = False
						break
				if BT:
					AX.append(X)
	B0 = min((min((A[0] for A in A)) for A in AX))
	B1 = BH(c(D(1), AH[1]), B0)
	Bz = c(h.ln(B1), AE)
	AZ = [BI(ae) for ae in A3[0]]
	A4 = [BI(af) for af in A3[2]]
	BU = Z(L(AZ[0], A4[1]), L(AZ[1], A4[0]))
	B_ = max((A.copy_abs() for A in i(A4[1], BU)))
	C0 = max((A.copy_abs() for A in i(A4[0], BU)))
	AI = int(ceil(float(W(W(c(B_, C0), D(2)), Bz)))) + 2
	C1 = {(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)}
	B2 = 0
	Aa = D('1e9')
	for BV in range(-AI, AI + 1):
		for BW in range(-AI, AI + 1):
			if (BV, BW) in C1:
				continue
			BX = [BJ(S(L(A(BV), AZ[aq]), L(A(BW), A4[aq]))) for aq in range(3)]
			if max((A[0] for A in BX)) >= B1:
				continue
			B2 += 1
			for X in AX:
				Ab = A(0)
				for T in range(3):
					Ab = S(Ab, L(X[T], Z(BX[T], A(1))))
				if Ab[0] < Aa:
					Aa = Ab[0]
	B3 = D(0)
	for BY in (D('-0.5'), D('0.5')):
		for BZ in (D('-0.5'), D('0.5')):
			Ac = A(0)
			for T in range(3):
				Ac = S(Ac, BJ(S(L((BY, BY), AZ[T]), L((BZ, BZ), A4[T]))))
			if Ac[1] > B3:
				B3 = Ac[1]
	Ba = W(W(BO[1], B3), D('1.01'))
	B4 = Ar and Bx and BQ and (len(AX) == 6) and (AW < D('3.0e-5')) and (R(AQ(Y(D(1), AW), c(D(1), AW)), k(D(1), AH[0])) > D('1.00004')) and (B0 > D('0.09')) and (B2 == 3) and (Aa > D('0.40'))
	Bb = int(W(Ba, D(A8)).to_integral_value(rounding=BG))

	def C2(vec):
		H = [sum((vec[A] * ledger.ZK_NUM[A][aA] for A in range(6))) for aA in range(6)]
		B, A = ([], H[:])
		for J in range(6):
			B.append(A)
			if J < 5:
				D = [0] + A[:5]
				E = A[5]
				if E:
					for F in range(6):
						D[F] -= E * ledger.H_COEFFS[F]
				A = D
		G = abs(ledger.det6_bareiss([[B[aC][aB] for aC in range(6)] for aB in range(6)]))
		assert G % 729 == 0
		return G // 729
	Bc = [ag for ag in AB if B8(A7, ag) <= Bb]
	B5 = [ah for ah in Bc if C2(ah) == 1]
	Bd = Ap and Bb < Ag and (set(B5) == {(1, 0, 0, 0, 0, 0), (-1, 0, 0, 0, 0, 0)})
	return dict(ok=Ak == len(AC) and Al == 0 and (Am == 0) and (len(AC) == 382) and (BA < 1e-05) and Ap and B4 and Bd, zero_float_geom=True, sigma_inv_exact=True, max_order_dedekind_ok=Ap, disc_Oh=BC, exact_frac_enum_ok=True, certified_interval_ok=B4, rouche_roots_ok=Ar, G_sym_scale=A8, G_sym_rel_err=float(f'{BA:.2e}'), unit_index1_proved=Bd, unit_box_R2_hi=round(float(Ba), 4), unit_box_pts=len(Bc), unit_box_units=len(B5), roots_of_unity_exact=len(B5), global_hexagon_proof_ok=B4, eps_G_hi=round(float(AW), 8), eps_inf=0.0001, V_min_lo=round(float(B0), 6), B_max_hi=round(float(B1), 4), M_box_bound=AI, inner_nonfacet_units=B2, min_nonfacet_gap_lo=round(float(Aa), 6), R2=R2, T_lim_int=Ag, nonzero_pts=len(AB), total_orbits=len(AC), exact1=Ak, missed_orbits=Al, duplicate_orbits=Am)
NTT3_PRIMES = (69 * (1 << 55) + 1, 57 * (1 << 55) + 1, 54 * (1 << 55) + 1)
KH_FG_CAP = 0.2
_OH_U = ((1, -1, -1, -1, 1, 0), (-1, 1, 1, 1, 0, 0), (1, 1, 0, 1, -1, 0), (0, 0, 1, 0, 0, 1), (-1, 0, 0, 0, 0, 1), (1, 0, 0, -1, 0, -1), (0, -1, 0, -1, 1, 0), (1, 0, 0, 0, 1, -1), (0, 1, 1, 1, 0, 1), (-3, 0, 2, 1, 0, 1), (0, 1, 0, 0, 0, 0), (1, 0, -1, 0, 0, 0), (-1, 2, 2, 1, 0, 1), (-1, 0, 0, 1, 0, 2), (-1, -1, -1, 0, -1, 1))
_OHM_CACHE = None
c = None

def is_ideal_primitive_oh(a, b):
	if T.gcd(*a, *b) > 1:
		return False
	global _OHM_CACHE, c
	if c is None:
		if _OHM_CACHE is None:
			F = [[[1 if ap == ak else 0 for ap in range(6)] for ak in range(6)] for af in range(6)]
			R = 0
			for E in range(1, 6):
				F[E][0] = F[0][E]
				for S in range(E, 6):
					F[E][S] = F[S][E] = _OH_U[R]
					R += 1
			_OHM_CACHE = F
		F = _OHM_CACHE
		c = [[[F[al][ac][ag] for al in range(6)] for ag in range(6)] for ac in range(6)]
	U = c
	V = T.sumprod
	N = [[V(a, U[aa][ad]) for ad in range(6)] for aa in range(6)]
	P = [[V(b, U[ab][ae]) for ae in range(6)] for ab in range(6)]
	M = T.gcd(ledger.det6_bareiss(N), ledger.det6_bareiss(P))
	if M == 1:
		return True
	A = [[am % M for am in ah] for ah in N + P] + [[M if an == ai else 0 for an in range(6)] for ai in range(6)] if M else N + P
	Y = len(A)
	J = 0
	for I in range(6):
		while True:
			L = [aj for aj in range(J, Y) if A[aj][I]]
			if not L:
				return False
			if len(L) == 1:
				D = L[0]
				if D != J:
					A[J], A[D] = (A[D], A[J])
				if abs(A[J][I]) != 1:
					return False
				J += 1
				break
			D = min(L, key=lambda i: abs(A[i][I]))
			if A[D][I] < 0:
				A[D] = [-ao for ao in A[D]]
			Z = A[D][I]
			d = A[D]
			for E in L:
				if E == D:
					continue
				W = A[E]
				e = W[I] // Z
				for X in range(I, 6):
					W[X] -= e * d[X]
	return True
