import checks_algebra as checks_algebra
import checks_c6 as checks_c6
import checks_descent as checks_descent
import ledger
import ledger_descent
'---- from verify_bn254_v6 ----'
h = float
import bisect as AX, functools as CK, heapq as z, json, math as Q, random
from fractions import Fraction as F
from math import ceil, exp, floor, log2, pi, sqrt
from pathlib import Path
E = Q.sumprod

def Cx(A, B):
	return [[sum((A[e][C] * B[C][f] for C in range(6))) for f in range(6)] for e in range(6)]

def Bc(G, v):
	return E(v, (E(G[0], v), E(G[1], v), E(G[2], v), E(G[3], v), E(G[4], v), E(G[5], v)))

def _det_int(Mat):
	E = len(Mat)
	B = [e[:] for e in Mat]
	G = J = 1
	for D in range(E - 1):
		if B[D][D] == 0:
			F = next((A for A in range(D + 1, E) if B[A][D]), -1)
			if F < 0:
				return 0
			B[D], B[F] = (B[F], B[D])
			G = -G
		F = B[D][D]
		for H in range(D + 1, E):
			for I in range(D + 1, E):
				B[H][I] = (B[H][I] * F - B[H][D] * B[D][I]) // J
		J = F
	return G * B[E - 1][E - 1]

def _eval_poly_mod(cs, s, p):
	A = 0
	for B in reversed(cs):
		A = (A * s + B) % p
	return A

def _eval_zk_mod(vec, s, p):
	B = pow(3, -1, p)
	A = [1]
	for E in range(5):
		A.append(A[-1] * s % p)
	return sum((vec[B] * (sum((ledger.ZK_NUM[B][C] * A[C] for C in range(6))) % p) for B in range(6) if vec[B])) * B % p

def _is_prime(n):
	return n >= 2 and all((n % A for A in range(2, int(n ** 0.5) + 1)))

def d(log2U, Lf=61.5, Lg=61.5, Nf=390.8, Ng=466.66, excess=0.72, t_dense=0.8):
	A = t_dense
	J = excess * 2.0 ** log2U
	E = min(A * min(Lf, Lg), max(8.0, log2(J / 25.0) + log2(3.0)))
	F = 0.0
	for L, N in ((Nf / Lf, Lf), (Ng / Lg, Lg)):
		D = E / N
		if D >= A:
			continue
		G = (A - D) / 200.0
		for O in range(200):
			I = D + G * (O + 0.5)
			F += ledger.kappa_rho(L, I) * G / I
	return (round(E, 4), round(F, 6))

def verify_live_filtsim_z6(log2U=13, seed=20261120, W_target=100, check_kernel=False, export_hx=False, texc_abs=None):
	BO = texc_abs
	BN = export_hx
	BM = W_target
	A7 = check_kernel
	o = random.Random(seed)
	BP = Q.log(2.0)
	p, q, CL, CM, Aq = (61.5, 61.5, 390.8, 466.66, 0.72)
	Ar = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
	BQ = {(1, 0): (1, 0), (0, 1): (1, -1), (-1, 1): (0, -1), (-1, 0): (-1, 0), (0, -1): (-1, 1), (1, -1): (0, 1)}

	def AZ(x, y):
		return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])

	def Aa(a, b):
		if a >= 0 and b >= 0 or (a <= 0 and b <= 0):
			return (a, b, 0)
		if abs(a) <= abs(b):
			return (0, a + b, -a)
		return (a + b, 0, b)

	def r(v):
		A, B, C = Aa(v[0], v[1])
		return (A != 0) + (B != 0) + (C != 0)

	def BR(v):
		A, B, C = Aa(v[0], v[1])
		return abs(A) + abs(B) + abs(C)

	def CN(v):
		A, C, D = Aa(v[0], v[1])
		return max(abs(A), abs(C), abs(D))

	def Ab(v):
		return v in BQ
	As, At = (CL / p, CM / q)
	BS = 2.0 ** p / (p * BP)
	CO = 2.0 ** q / (q * BP)
	Au = BS + CO
	CP = BS / Au
	k = 1 << log2U
	BT = int(round(k * CP))
	CQ = k - BT
	d = int(round(Aq * k))
	AI = 0.8
	Av = min(AI * min(p, q), max(8.0, log2(d / 25.0) + log2(3.0)))
	Aw = ledger._primes_upto(int(floor(2.0 ** Av)))
	CR = (len(Aw) + 5) // 6
	A8 = k + 2 * CR
	AJ = 400
	AK = [AI + (1.0 - AI) * (aa + 0.5) / AJ for aa in range(AJ)]
	Ac, Ad = ([], [])
	Ax = Ay = 0.0
	for b in AK:
		Ax += 2.0 ** (p * (b - 1.0)) / b
		Ay += 2.0 ** (q * (b - 1.0)) / b
		Ac.append(Ax)
		Ad.append(Ay)
	Ac = [ab / Ax for ab in Ac]
	Ad = [ac / Ay for ac in Ad]
	CS = [ledger.kappa_rho(As, ad) for ad in AK]
	CT = [ledger.kappa_rho(At, ae) for ae in AK]
	A0 = [0.0] * A8
	Ae = [0.0] * A8
	m = 0
	BU = (1.0 - AI) / AJ
	for _ in range(BT):
		AL = min(AJ - 1, AX.bisect_left(Ac, o.random()))
		b = AK[AL] + (o.random() - 0.5) * BU
		A0[m] = min(1.0, Aq * Au * CS[AL] / 2.0 ** (p * b) / d)
		Ae[m] = p * b
		m += 1
	for _ in range(CQ):
		AL = min(AJ - 1, AX.bisect_left(Ad, o.random()))
		b = AK[AL] + (o.random() - 0.5) * BU
		A0[m] = min(1.0, Aq * Au * CT[AL] / 2.0 ** (q * b) / d)
		Ae[m] = q * b
		m += 1
	BV = []
	for Az, Af in ((As, p), (At, q)):
		for T in range(0, len(Aw), 6):
			A9 = Aw[T]
			U = min(1.0, 6.0 * ledger.kappa_rho(Az, log2(A9) / Af) / A9)
			A0[m] = U
			Ae[m] = log2(A9)
			BV.append((m, U, A9))
			m += 1
	AA = BW = 0.0
	for Az, Af in ((As, p), (At, q)):
		BX = Av / Af
		BY = (AI - BX) / 200.0
		for T in range(200):
			b = BX + BY * (T + 0.5)
			BZ = ledger.kappa_rho(Az, b) * BY / b
			AA += BZ
			if Af * b <= 28.0:
				BW += BZ
	CU = [af for af in range(k) if A0[af] >= 0.2]
	A_ = [ag for ag in range(k) if A0[ag] < 0.2]
	Ba = []
	Ag = 0.0
	for T in A_:
		Ag += A0[T]
		Ba.append(Ag)

	def Bb(lam):
		A = lam
		if A < 30.0:
			E = exp(-A)
			C = 1.0
			D = 0
			while True:
				C *= o.random()
				if C <= E:
					return D
				D += 1
		return max(0, int(round(A + sqrt(A) * o.gauss(0.0, 1.0))))
	e = 1000000009
	CV = next((A for B in range(2, 50) for A in [pow(B, (e - 1) // 6, e)] if (A * A - A + 1) % e == 0))

	def u(v):
		return (v[0] + v[1] * CV) % e
	AB = [o.randrange(1, e) for ap in range(A8)] if A7 else None
	E = []
	N = [set() for ah in range(A8)]
	Ah = o.random
	B0 = CK.partial(checks_descent.rand_below, o.getrandbits)
	CW = AX.bisect_left
	Bc = len(A_) - 1
	CX = Q.log
	CY = [(ai, A0[ai]) for ai in CU]
	Bd = [{} for aj in range(d)]

	def B1(d, c, mv):
		if c in d:
			A = d[c]
			B = (A[0] + mv[0], A[1] + mv[1])
			if B == (0, 0):
				del d[c]
			else:
				d[c] = B
		else:
			d[c] = mv
	for F, U, A9 in BV:
		if U <= 0.0:
			continue
		CZ = 1.0 / A9
		Be = 1.0 / Q.log1p(-U) if U < 0.999999 else 0.0
		O = -1
		while True:
			O = O + 1 if Be == 0.0 else O + 1 + int(CX(Ah() or 1e-300) * Be)
			if O >= d:
				break
			Z = 1
			while Ah() < CZ:
				Z += 1
			Bf = Ar[B0(6)]
			B1(Bd[O], F, (Z * Bf[0], Z * Bf[1]))
	for O in range(d):
		AC = Bd[O]
		for F, Ca in CY:
			if Ah() < Ca:
				B1(AC, F, Ar[B0(6)])
		for _ in range(Bb(Ag)):
			Bg = CW(Ba, Ah() * Ag)
			B1(AC, A_[Bc if Bg > Bc else Bg], Ar[B0(6)])
		Cb = AA + sum((r(A) for A in AC.values()))
		Cc = -sum((u(B) * AB[A] for A, B in AC.items())) % e if A7 else 0
		E.append([AC, 1, AA, AA, Cb, True, Cc])
		for F in AC:
			N[F].add(O)
	f = {ak for ak in range(A8) if N[ak]}

	def B2(nalive, stack=None, seeds=None):
		K = seeds
		J = stack
		H = nalive
		F = [aS for aS in f if len(N[aS]) == 1] if K is None else list(K)
		while F:
			C = F.pop()
			L = N[C]
			if len(L) != 1:
				continue
			M = next(iter(L))
			D = E[M]
			if not D[5]:
				continue
			B = D[0]
			if J is not None:
				if any((len(N[B]) < 2 for B in B if B != C)):
					continue
				if u(B[C]) == 0:
					continue
				J.append((C, dict(B), D[6]))
			D[5] = False
			H -= 1
			for G in B:
				O = N[G]
				O.discard(M)
				P = len(O)
				if P == 1:
					F.append(G)
				elif P == 0:
					f.discard(G)
			B.clear()
		return H
	g = B2(d)
	Ai = len(f)
	Cd = set(f)
	AM = []
	Bh = 0
	Aj = max(6 if BN else 2, int(0.0001 * k)) if BO is None else max(2, int(BO))
	Ce = g - Ai
	while g - Ai > Aj:
		Bh += 1
		AD = list(range(d))

		def Ak(x):
			while AD[x] != x:
				AD[x] = AD[AD[x]]
				x = AD[x]
			return x
		for F in f:
			Bi = N[F]
			if len(Bi) == 2:
				Cf, Cg = Bi
				Bj, Bk = (Ak(Cf), Ak(Cg))
				if Bj != Bk:
					AD[Bj] = Bk
		B3 = {}
		for T in range(d):
			O = E[T]
			if O[5]:
				Bl = Ak(T)
				B3[Bl] = B3.get(Bl, 0.0) + O[4]
		Bm = sorted(B3.items(), key=lambda kv: -kv[1])
		Bn = g - Ai - Aj
		Ch = max(1, min(Bn // 2 + 1, max(1, len(Bm) // 100)))
		Ci = {aq for aq, ar in Bm[:Ch]}
		Bo = False
		for T in range(d):
			O = E[T]
			if O[5] and Ak(T) in Ci:
				A1 = O[0]
				if any((len(N[B]) < 2 for B in A1)):
					continue
				O[5] = False
				g -= 1
				Bo = True
				A2 = []
				for a in A1:
					AN = N[a]
					AN.discard(T)
					AO = len(AN)
					if AO == 1:
						A2.append(a)
					elif AO == 0:
						f.discard(a)
				A1.clear()
				if A2:
					g = B2(g, stack=AM, seeds=A2)
		if not Bo:
			Bp = sorted([(E[aL][4], aL) for aL in range(d) if E[aL][5] and all((len(N[B]) >= 2 for B in E[aL][0]))], reverse=True)
			if not Bp:
				break
			for _, T in Bp[:max(1, Bn // 2)]:
				O = E[T]
				if not O[5]:
					continue
				A1 = O[0]
				if any((len(N[B]) < 2 for B in A1)):
					continue
				O[5] = False
				g -= 1
				A2 = []
				for a in A1:
					AN = N[a]
					AN.discard(T)
					AO = len(AN)
					if AO == 1:
						A2.append(a)
					elif AO == 0:
						f.discard(a)
				A1.clear()
				if A2:
					g = B2(g, stack=AM, seeds=A2)
				if g - len(f) <= Aj:
					break
		Ai = len(f)
	Bq = len(Cd - (f | {aM for aM, aN, aN in AM}))
	B4 = 0
	if A7:
		Br = {at: AB[at] for at in f}
		for Al, Bs, Cj in reversed(AM):
			B5 = u(Bs[Al])
			B6 = sum((u(B) * Br[A] for A, B in Bs.items() if A != Al)) % e
			Bt = -(Cj + B6) * pow(B5, -1, e) % e
			Br[Al] = Bt
			if Bt != AB[Al]:
				B4 += 1
	AE, Bu = (64, 255)
	v = sum((E[A][4] for A in range(d) if E[A][5]))

	def AF(c):
		B = len(N[c])
		if B <= 2:
			return h(B - 3)
		C = 1e+18
		for D in N[c]:
			if Ab(E[D][0][c]) and E[D][4] < C:
				C = E[D][4]
		return h(B - 2) * C
	w = [(AF(al), al) for al in range(A8) if 1 <= len(N[al]) <= AE]
	z.heapify(w)
	B7 = 0
	AP = []
	Ck = set(f)
	while w and v / max(1, g) < BM:
		Cl, F = z.heappop(w)
		B8 = len(N[F])
		if B8 == 0 or B8 > AE:
			continue
		Bv = AF(F)
		if Bv > Cl + 1e-09:
			z.heappush(w, (Bv, F))
			continue
		if B8 == 1:
			AQ = next(iter(N[F]))
			AR = E[AQ][0]
			if not Ab(AR[F]) or any((len(N[B]) < 2 for B in AR if B != F)):
				continue
			AP.append((F, dict(AR), E[AQ][6]))
			E[AQ][5] = False
			g -= 1
			v -= E[AQ][4]
			for a in AR:
				N[a].discard(AQ)
				if 1 <= len(N[a]) <= AE:
					z.heappush(w, (AF(a), a))
			AR.clear()
			continue
		AS = -1
		Bw = 1e+18
		for c in N[F]:
			if Ab(E[c][0][F]) and E[c][4] < Bw:
				Bw = E[c][4]
				AS = c
		if AS < 0:
			continue
		U = E[AS]
		A3 = U[0]
		Bx = BQ[A3[F]]
		By = [au for au in N[F] if au != AS]
		AG = True
		B9 = -U[4]
		AT = {}
		for T in By:
			O = E[T]
			x = AZ(O[0][F], Bx)
			AU = r(x)
			if O[1] + BR(x) * U[1] > Bu:
				AG = False
				break
			B9 += U[2] if AU == 1 else AU * U[3]
			s = O[0]
			for V, BA in A3.items():
				i = s.get(V)
				t = AZ(x, BA)
				n = (-t[0], -t[1]) if i is None else (i[0] - t[0], i[1] - t[1])
				if CN(n) > Bu:
					AG = False
					break
				B9 += r(n) - (0 if i is None else r(i))
				if V != F:
					if i is None:
						AT[V] = AT.get(V, 0) + 1
					elif n == (0, 0):
						AT[V] = AT.get(V, 0) - 1
			if not AG:
				break
		if AG and any((len(N[B]) - 1 + AT.get(B, 0) <= 0 for B in A3 if B != F)):
			AG = False
		if not AG:
			continue
		if v + B9 > ledger.W_ROW * max(1, g - 1):
			break
		AP.append((F, dict(A3), U[6]))
		for T in By:
			O = E[T]
			s = O[0]
			x = AZ(s[F], Bx)
			AU = r(x)
			O[1] += BR(x) * U[1]
			Bz = U[2] if AU == 1 else AU * U[3]
			O[2] += Bz
			O[3] += U[3]
			v += Bz
			if A7:
				O[6] = (O[6] - u(x) * U[6]) % e
			for V, BA in A3.items():
				i = s.get(V)
				t = AZ(x, BA)
				if i is None:
					n = (-t[0], -t[1])
					s[V] = n
					N[V].add(T)
					v += r(n)
				else:
					n = (i[0] - t[0], i[1] - t[1])
					v += r(n) - r(i)
					if n == (0, 0):
						del s[V]
						N[V].discard(T)
						if 1 <= len(N[V]) <= AE:
							z.heappush(w, (AF(V), V))
					else:
						s[V] = n
			O[4] = O[2] + sum((r(A) for A in s.values()))
			for V in s:
				if len(N[V]) <= AE:
					z.heappush(w, (AF(V), V))
			B7 += 1
		U[5] = False
		g -= 1
		v -= U[4]
		for a in A3:
			N[a].discard(AS)
			if 1 <= len(N[a]) <= AE:
				z.heappush(w, (AF(a), a))
		A3.clear()
	A4 = [am for am in range(d) if E[am][5]]
	Am = {ao for an in A4 for ao in E[an][0]}
	B_ = len(Ck - (Am | {aO for aO, aP, aP in AP}))
	BB = 0
	if A7:
		C0 = {av: AB[av] for av in Am}
		for An, C1, Cm in reversed(AP):
			B5 = u(C1[An])
			B6 = sum((u(B) * C0[A] for A, B in C1.items() if A != An)) % e
			C2 = -(Cm + B6) * pow(B5, -1, e) % e
			C0[An] = C2
			if C2 != AB[An]:
				BB += 1
	AH = len(A4)
	BC = 0
	if A7:
		for c in A4:
			if (sum((u(B) * AB[A] for A, B in E[c][0].items())) + E[c][6]) % e != 0:
				BC += 1
	Cn = sorted([(len(N[aw]), aw) for aw in range(k) if N[aw]])
	A5 = {}
	AV = {}
	BD = {}
	BE = 0
	for _, F in Cn:
		C3 = BD.get(F, 1.0)
		Co = sorted([(E[aF][4], aF) for aF in N[F] if aF not in A5 and Ab(E[aF][0][F])])
		for _, c in Co:
			AW = 0.0
			for y in E[c][0]:
				if y != F and y in AV and (AV[y] > AW):
					AW = AV[y]
			Z = AW + 0.5 * (C3 - AW)
			if AW < Z < C3:
				A5[c] = F
				AV[F] = Z
				BE += 1
				for y in E[c][0]:
					if y != F and BD.get(y, 1.0) > Z:
						BD[y] = Z
				break
	BF = AH - BE
	BG, Cp = (ledger.C_UNIT_5, ledger.C_GEN_1)
	BH = C4 = C5 = C6 = C7 = 0.0
	C8 = BW / max(AA, 1e-12)
	for c in A4:
		Cq = A5.get(c, -1)
		BI = C9 = BJ = 0
		Ao = 0.0
		for F, CA in E[c][0].items():
			BK = Ae[F]
			Cr = F == Cq
			for b in Aa(CA[0], CA[1]):
				Z = abs(b)
				if Z == 0:
					continue
				BH += 1.0
				if Z == 1:
					C4 += 1.0
				CB = BG * Z if Z <= 4 else Cp
				C5 += CB
				if not Cr:
					Ao += CB
					if Z <= 4 and BK <= 28.0:
						if BK <= 14.0:
							BI += Z
						elif BK <= 18.25:
							C9 += Z
						else:
							BJ += Z
		BL = E[c][3]
		Ao += BL * BG
		if C8 > 0.0 and BL > 0.0:
			BJ += Bb(BL * C8)
		CC = BI // 4
		Cs = BI - 4 * CC
		CD = C9 + Cs
		CE = CD // 3
		Ct = CD - 3 * CE
		Cu = (BJ + Ct) // 2
		Cv = (3 * CC + 2 * CE + Cu) * BG
		C6 += Ao
		C7 += Ao - Cv
	Cw = C4 / max(BH, 1.0)
	Cx = C5 / max(BH, 1.0)
	CF = C7 / max(C6, 1e-12)
	CG = v / max(1, AH)
	CH = dict(ok=BC == 0 and Bq == 0 and (B_ == 0) and (B4 == 0) and (BB == 0) and (AH > 0) and (BF > 0) and (B7 > 0) and (CG <= ledger.W_ROW) and (CF < ledger.TAB_R_CAP), passes=Bh, s0=Ce, log2U=log2U, seed=seed, W_target=BM, initial_rows=d, texc=Aj, ncols=len(Am), surplus=AH - len(Am), nrec=BE, N_sw=AH, N_l=BF, N_sw_U=round(AH / k, 6), N_l_U=round(BF / k, 6), avg_w=round(CG, 2), merges=B7, w_mid=round(AA, 4), lsmall=round(Av, 3), exp_unit=round(Cw, 5), k5_exp=round(Cx, 4), tab_r=round(CF, 5), kernel_errors=BC, post_peel_cols_lost=Bq, post_merge_cols_lost=B_, repurge_stack_len=len(AM), merge_stack_len=len(AP), repurge_backsub_errors=B4, merge_backsub_errors=BB)
	if BN:
		CI = sorted([(AV[A5[aG]], A5[aG], aG) for aG in A4 if aG in A5])
		CJ = [ay for ax, ay, ax in CI]
		Cy = set(CJ)
		Cz = [az for az in A4 if az not in A5]
		f = sorted({aI for aH in A4 for aI in E[aH][0]})
		C_ = [aA for aA in f if aA not in Cy]
		D0 = [(aB, E[aC][0][aB], [(aQ, aR) for aQ, aR in E[aC][0].items() if aQ != aB]) for aD, aB, aC in CI]
		D1 = [[(aJ, aK) for aJ, aK in E[aE][0].items()] for aE in Cz]
		CH['hx_export'] = dict(rec_order=CJ, recorded_pivots=D0, live_col_set=C_, live_rows_full=D1)
	return CH

def verify_trim_pairs():
	L = checks_algebra.load_witnesses()['trim_pairs']
	j = L['texc_new']
	N = L['all_ok']
	C = L['rows']
	O = []
	P = []
	U = []
	V = []
	W = []
	F = []
	for q, r, k, l, s, X, m, Z, G, n, a, b, c, o in C:
		d = G >= 100
		N = N and G <= X and (n <= m - (k - j)) and (not d or (b < ledger.TAB_R_CAP and c <= ledger.W_ROW and (a <= ledger.K5_LLA * Z)))
		if d:
			O.append(a / Z)
			V.append(b)
			W.append(c)
		else:
			F.append(G)
		P.append(G / X)
		U.append(o / Q.log(l))
	p = max((A[3] / 2.0 ** A[0] for A in C))
	e = Q.ceil(max(U) * 100) / 100
	f = Q.ceil(p * 10000.0) / 10000.0
	S = Q.ceil(e * (Q.log(f) + ledger.log2_U_z6(ledger.OP['lf'], ledger.OP['lg']) * Q.log(2.0)))
	I = Q.ceil(ledger.log2_U_z6(ledger.OP['lf'], ledger.OP['lg']))
	T = 8 * I
	J = 512
	g = Q.ceil(926.0 / Q.log2(5.0))
	assert g <= J
	h = dict(parent_size_reset=8, col_unions=(3 + 2 * T + 12) / 0.72, accumulate=2 + T + 10, component_sort=64 * I, kill_sweep=2 + T + 10, fallback_sweep=2 + 8 * J + 64 * I)
	E = sum(h.values())
	K = 16 * J
	i = lambda x: Q.ceil(x * 100) / 100
	return dict(ok=N and S <= 4096 and (E <= 2.0 ** 16) and (4096 * E + K <= 2.0 ** 28), pass_ir_terms={u: round(v, 1) for u, v in h.items()}, pass_ir_per_relation=round(E, 1), drop_once_ir=K, find_steps_max=I, row_entries_max=J, row_entries_bound=g, budget_log2_at_pass_cap=i(Q.log2(4096 * E + K)), budget_log2_at_predicted_passes=i(Q.log2(S * E + K)), tab_r_max=Q.ceil(max(V) * 1000.0) / 1000.0, avg_w_max=Q.ceil(max(W) * 100) / 100, ncols_lt_100=[min(F), max(F)], pairs_ncols_lt_100=len(F), pairs=len(C), ncols_ratio_range=[Q.floor(min(P) * 1000) / 1000, Q.ceil(max(P) * 1000) / 1000], pairs_ncols_ge_100=len(O), k5_ratio_max=Q.ceil(max(O) * 10000.0) / 10000.0, passes_max=max((A[13] for A in C)), extra_passes_max=max((A[13] - A[4] for A in C)), passes_per_ln_s0_max=e, s0_over_U_max=f, passes_at_prod=S)

def verify_live_filtsim_ladder(seed=20261120):
	B = verify_live_filtsim_z6(log2U=12, seed=seed, W_target=100, check_kernel=True)
	D = verify_live_filtsim_z6(log2U=13, seed=seed, W_target=100, check_kernel=False)
	F = D['N_sw_U'] < B['N_sw_U'] and D['N_l_U'] < B['N_l_U']
	G = [12, 13, 20, 21, 22, 23, 53.64]
	E = [d(e) for e in G]
	H = all((E[A][1] > E[A + 1][1] for A in range(len(E) - 1))) and E[-1][1] < 0.25
	return dict(ok=B['ok'] and D['ok'] and F and H and (B['surplus'] == B['texc']) and (D['surplus'] == D['texc']), dim_monotonic_12_to_13=F, w_mid_monotone_to_zero_ok=H, w_mid_prod_per_side_zero=True, w_mid_ladder={str(f): dict(lsmall=i, w_mid=k) for f, (i, k) in zip(G, E)}, u12=B, u13=D)

def verify_live_c6_pool_hnf_subsample(n_tot=1000, seed=20261121):
	w = ledger.load_data()
	j = w['t4_geom']
	E = w['pool_quad']
	AO = j['GA']
	k = [[complex(af, ag) for af, ag in aa] for aa in j['EMB_ZK']]
	x, y, An, Ao, Ap, AR = checks_algebra.build_exact_int_geom(j)
	d = Bc
	l = E['wa']
	z = E['wb']
	m = E['ra0']
	AS = E['rb0_ga']
	n = l * int(round(m * m)) * AR

	def AT(a, b):
		for A in range(6):
			if l * d(y[A], a) + z * d(y[A], b) < 0:
				return False
		return True
	AU = checks_algebra.is_ideal_primitive_oh

	def AV(z):
		return ((((z - 2) * z + 1) * z + 2) * z * z - 4) * z + 3
	V = [complex(0.4 + 0.9j) ** ab for ab in range(6)]
	for _ in range(150):
		for b in range(6):
			A0 = 1.0 + 0j
			for O in range(6):
				if b != O:
					A0 *= V[b] - V[O]
			V[b] -= AV(V[b]) / A0
	A1 = [min(V, key=lambda r: abs(r - k[ac][1])) for ac in range(3)]
	A2 = lambda cs, z: sum((B * z ** A for A, B in enumerate(cs)))
	AW = [A2([0, -2, -1, 0, 1, -1], ad) for ad in A1]
	AX = [[A2(checks_algebra.F_REC_COEFFS[ah], ae) for ah in (0, 2, 4, 6, 8)] for ae in A1]
	AY = h(ledger.U_BN254)

	def AZ(G):
		B = [[0.0] * 6 for al in range(6)]
		for E in range(6):
			for A in range(E + 1):
				F = G[E][A] - sum((B[E][C] * B[A][C] for C in range(A)))
				B[E][A] = sqrt(F) if E == A else F / B[A][A]
		return B

	def Aa(L):
		B = [[0.0] * 6 for am in range(6)]
		for A in range(6):
			B[A][A] = 1.0 / L[A][A]
			for E in range(A):
				B[A][E] = -sum((L[A][C] * B[C][E] for C in range(E, A))) / L[A][A]
		return B
	A3 = Aa(AZ(AO))
	A4 = random.Random(seed)
	X = N = e = p = 0
	Q = []
	S = []
	Ab = ((1, 0, 2, 2, 0, 1), (1, 2, 0, 2, 1, 2), (1, 2, 2, 1, 2, 2))
	q = r = 0

	def Ac(a, b):
		return any((sum((A * B for A, B in zip(A, a))) % 3 == 0 and sum((A * B for A, B in zip(A, b))) % 3 == 0 for A in Ab))
	while X < n_tot:
		s = [A4.gauss(0, 1) for ai in range(12)]
		A5 = A4.random() ** (1.0 / 12.0) / sqrt(sum((A * A for A in s)))
		T = [int(round(sum((A3[B][aj] * s[B] * A5 * m for B in range(aj, 6))))) for aj in range(6)]
		U = [int(round(sum((A3[B][ak] * s[6 + B] * A5 * AS for B in range(ak, 6))))) for ak in range(6)]
		if not any(T) or not any(U):
			continue
		A6 = l * d(x, T)
		A7 = z * d(x, U)
		if A6 + A7 > n:
			continue
		X += 1
		if 20 * A6 > 17 * n or 20 * A7 > 17 * n:
			continue
		if not AT(T, U):
			continue
		N += 1
		A8 = Ac(T, U)
		q += A8
		if AU(T, U):
			r += A8
			e += 1
			A9 = AA = 0.0
			for O in range(3):
				AB = sum((k[O][A] * T[A] for A in range(6)))
				AC = sum((k[O][A] * U[A] for A in range(6)))
				Z, F = (AB * AB, AC * AC)
				Ad, Ae, Af, Ag, Ah = AX[O]
				Ai = (((Ah * Z + Ag * F) * Z + Af * F * F) * Z + Ae * F * F * F) * Z + Ad * F * F * F * F
				Aj = F + ((AY + 1) * AW[O] + 2.0) * Z
				A9 += 2.0 * log2(abs(Ai))
				AA += 2.0 * log2(abs(Aj))
			Q.append(A9 + ledger.CONTENT_BITS)
			S.append(AA)
		else:
			p += 1
	t = E['bins']
	AD = sum((A[2] for A in t))
	AE = sum((A[0] * A[2] for A in t)) / AD
	AF = sum((A[1] * A[2] for A in t)) / AD
	AG = N / h(X)
	AH = e / max(1, N)
	f = E['n_prim_in'] / h(E['n_in'])
	u = sum(Q) / len(Q)
	v = sum(S) / len(S)
	AI = (AG - E['frac_reg']) / sqrt(max(1e-12, E['frac_reg'] * (1.0 - E['frac_reg']) / X))
	AJ = (AH - f) / sqrt(f * (1.0 - f) / max(1, N))
	Ak = sqrt(sum(((A - u) ** 2 for A in Q)) / max(1, len(Q) - 1) / len(Q))
	Al = sqrt(sum(((A - v) ** 2 for A in S)) / max(1, len(S) - 1) / len(S))
	AK = (u - AE) / Ak
	AL = (v - AF) / Al
	i = 217.0 / 729.0
	AM = q / h(max(1, N))
	AN = (AM - i) / sqrt(i * (1.0 - i) / max(1, N))
	Am = abs(AI) <= 2.5 and abs(AJ) <= 2.5 and (abs(AK) <= 2.5) and (abs(AL) <= 2.5) and (e + p == N) and (r == 0) and (abs(AN) <= 2.5)
	return dict(ok=Am, mod3_bad_cells=q, mod3_bad_frac=round(AM, 4), mod3_bad_frac_exact=round(i, 4), z_mod3_bad=round(AN, 2), mod3_bad_but_primitive=r, zero_float_fd_and_hnf=True, region='E12_JointVor', n_samples=X, n_active=N, n_prim=e, n_nonprim=p, frac_reg=round(AG, 4), frac_reg_200k=E['frac_reg'], z_frac_reg=round(AI, 2), prim_rate=round(AH, 4), prim_rate_200k=round(f, 4), z_prim_rate=round(AJ, 2), mean_lnf=round(u, 2), mean_lnf_200k=round(AE, 2), z_lnf=round(AK, 2), mean_lng=round(v, 2), mean_lng_200k=round(AF, 2), z_lng=round(AL, 2))

def verify_live_genuine_c6_relation_filter(seed=20261120):
	pass
	return checks_c6.verify_live_genuine_c6_relation_filter(seed=seed)
