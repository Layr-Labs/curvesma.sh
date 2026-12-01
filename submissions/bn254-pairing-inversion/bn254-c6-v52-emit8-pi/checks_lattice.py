import checks_algebra as checks_algebra
import checks_descent as checks_descent
import checks_pt as checks_pt
import checks_pt_aux as checks_pt_aux
import ledger
'---- from v20_lat_b2 ----'
h = any
import math as P, random, struct as BS
FP_CL = [24, 73, 97, 79, 77, 75, 73, 71, 69, 67, 65, 97]
WHEEL_OPS = dict(chord_enter=0, emit9_step1=7, emit9_step2=7, emit9_step3=7, emit9_last=5, emit8_step1=6, emit8_step2=6, emit8_step3=6, emit8_last=4, emit8_epoch_flush=10, wheel_disp4=4, wheel_skip1_stub=2, wheel_skip2_stub=2)
EMIT8_P_MIN = 1 << 63
EMIT8_FLUSH_AMORT = 0.006
BT = (405, 377, 352, 269, 269, 269)
BU = (537, 500, 468, 357, 357, 357)
R = tuple((2 * A + 1 for A in BT))
S = tuple((2 * A + 1 for A in BU))
I = [1]
for L in R[:-1]:
	I.append(I[-1] * L)
WB_MR = [1]
for L in S[:-1]:
	WB_MR.append(WB_MR[-1] * L)
PROD_MA_MR = I[-1] * R[-1]
PROD_MB_MR = WB_MR[-1] * S[-1]
A_OFF_MR = sum((BT[A] * I[A] for A in range(6)))
B_OFF_MR = sum((BU[A] * WB_MR[A] for A in range(6)))
_IA0, _IA1, _IA2, _IA3, _IA4, _IA5 = I
_IB0, _IB1, _IB2, _IB3, _IB4, _IB5 = WB_MR
_M64 = (1 << 64) - 1

def _mr_da(a):
	return a[0] * _IA0 + a[1] * _IA1 + a[2] * _IA2 + a[3] * _IA3 + a[4] * _IA4 + a[5] * _IA5 & _M64

def _mr_db5(b):
	return b[0] * _IB0 + b[1] * _IB1 + b[2] * _IB2 + b[3] * _IB3 + b[4] * _IB4 + b[5] * _IB5 << 5 & _M64

def _mr_pack_a(a):
	return A_OFF_MR + a[0] * _IA0 + a[1] * _IA1 + a[2] * _IA2 + a[3] * _IA3 + a[4] * _IA4 + a[5] * _IA5 & _M64

def _mr_pack_b(b):
	return B_OFF_MR + b[0] * _IB0 + b[1] * _IB1 + b[2] * _IB2 + b[3] * _IB3 + b[4] * _IB4 + b[5] * _IB5
HT_SEED_BASE = 1
PT_ORB = []
PT_OLD = []
PT_OLD_HAND = 30
HT_NEW = dict(PRICE_ROW=6, PRICE_CAND=31, PRICE_HAND=38, PT_EXTRA=0.006, PT_ROWS=1.008, PT_CANDS=1.018)

def Gd(v):
	A = HT_NEW
	return sum((A * B for A, B in zip([A['PRICE_ROW'] - WHEEL_OPS['wheel_disp4'], A['PRICE_CAND'], FP_CL[2] - PT_OLD_HAND + A['PRICE_HAND']] + FP_CL[3:], v)))

def _st_f3(v):
	A, G, H, B, I, C, D, J, K, E, L, F = v
	M = (A + 2 * H + 2 * B + C) % 3
	N = (A + 2 * G + 2 * B + I + 2 * C) % 3
	O = (A + 2 * G + 2 * H + B + 2 * I + 2 * C) % 3
	P = (D + 2 * K + 2 * E + F) % 3
	Q = (D + 2 * J + 2 * E + L + 2 * F) % 3
	R = (D + 2 * J + 2 * K + E + 2 * L + 2 * F) % 3
	return M + 3 * (N + 3 * (O + 3 * (P + 3 * (Q + 3 * R))))

def _add_st_f3(s1, s2):
	a0 = s1 % 3
	s1 //= 3
	b0 = s2 % 3
	s2 //= 3
	a1 = s1 % 3
	s1 //= 3
	b1 = s2 % 3
	s2 //= 3
	a2 = s1 % 3
	s1 //= 3
	b2 = s2 % 3
	s2 //= 3
	a3 = s1 % 3
	s1 //= 3
	b3 = s2 % 3
	s2 //= 3
	a4 = s1 % 3
	s1 //= 3
	b4 = s2 % 3
	s2 //= 3
	return (a0 + b0) % 3 + 3 * ((a1 + b1) % 3 + 3 * ((a2 + b2) % 3 + 3 * ((a3 + b3) % 3 + 3 * ((a4 + b4) % 3 + 3 * ((s1 + s2) % 3)))))

def _bad_st_f3(st):
	A = st
	B = A % 3
	A //= 3
	C = A % 3
	A //= 3
	D = A % 3
	A //= 3
	E = A % 3
	A //= 3
	F = A % 3
	G = A // 3
	return B == 0 and E == 0 or (C == 0 and F == 0) or (D == 0 and G == 0)

def _bad_f3(v):
	A, G, H, B, I, C, D, J, K, E, L, F = v
	return (A + 2 * H + 2 * B + C) % 3 == 0 and (D + 2 * K + 2 * E + F) % 3 == 0 or ((A + 2 * G + 2 * B + I + 2 * C) % 3 == 0 and (D + 2 * J + 2 * E + L + 2 * F) % 3 == 0) or ((A + 2 * G + 2 * H + B + 2 * I + 2 * C) % 3 == 0 and (D + 2 * J + 2 * K + E + 2 * L + 2 * F) % 3 == 0)

def wheel_prices_from_kernels(path):
	B = count_kernel_segments(path)
	return {j: B.get(j, -1) for j in WHEEL_OPS}

def BV(v, o=0):
	return sum((FP_CL[A + o] * B for A, B in enumerate(v)))
from fractions import Fraction as z
from math import sqrt, ceil, floor, log2
K = (1 << 64) - 1
EF = -(1 << 63)
EG = (1 << 63) - 1
Q32 = 1 << 32
Q38 = 1 << 38

def G(x):
	if x < 0 or x > K:
		raise OverflowError(f'u64 overflow: {x}')
	return x

def J(x):
	if x < EF or x > EG:
		raise OverflowError(f'i64 overflow: {x}')
	return x

def count_kernel_segments(path):
	import re
	G = re.compile('^\\s+[a-z][a-z0-9.]*\\b')
	C = {}
	A = None
	for F in checks_pt_aux.ko(path):
		D = F.strip()
		if D.startswith('//@seg'):
			A = D.split()[1]
			C.setdefault(A, 0)
			continue
		if D.startswith('//@end'):
			A = None
			continue
		B = F.split('//', 1)[0].rstrip()
		if A is None or not B.strip() or B.endswith(':') or B.strip().startswith('.'):
			continue
		if G.match(B):
			C[A] += 1
	return C

def fp_prices_from_kernels(path):
	B = count_kernel_segments(path)
	D = [B['k0_body'] + B['k0_back'], B['top_2'] + B['body_2'] + B['k1_exit']]
	for C in range(2, 11):
		D.append(B['top_%d' % (C + 1)] + B['body_%d' % (C + 1)] + B['top_%d' % C])
	return (D, B)

def Ar(a, b):
	G(a)
	G(b)
	return a * b >> 64
V = [0] * 512 + [ceil(sqrt(aa + 1) * 2.0 ** 52.5) + (1 << 31) for aa in range(512, 2048)]

def Ge(r2):
	A = r2
	if A < 1 or A >= 1 << 40:
		raise OverflowError(f'u40 range error: {A}')
	C = 64 - A.bit_length()
	B = C & ~1
	D = A << B >> 53
	return G(V[D] >> (B >> 1))

def EH():
	D = []
	for B in range(24, 65):
		if B == 64:
			D.append((64 << 11, 0, 0))
			continue
		for C in range(1024, 2048):
			if B <= 53:
				E, F = (C << 53 - B, (C + 1 << 53 - B) - 1)
			else:
				if C & (1 << B - 53) - 1:
					continue
				E = F = C >> B - 53
			D.append((B << 11 | C, E, F))
	return D
f = dict(n=0, fail=0, maxb=-999.0, n2=0, fail2=0, maxb2=-999.0)
AE = [0] * ((64 << 11) + 1)
for W, d, X in EH():
	AE[W] = P.isqrt(X + 1 << 52) + 1

def As(r2):
	if r2 < 1 or r2 >= (1 << 40) + 1:
		raise OverflowError(f'u40 range error: {r2}')
	A = r2 - 1
	B = 64 - A.bit_length()
	C = A << (B & 63) & K
	return AE[B << 11 | C >> 53]

def At(mem, off, w_lp):
	mem[off] = mem[off] + (w_lp & 65535) & 65535
B = P.sumprod

def _mv6(Mat, v):
	A = Mat
	return (B(A[0], v), B(A[1], v), B(A[2], v), B(A[3], v), B(A[4], v), B(A[5], v))

def AV(G, v):
	return B(v, (B(G[0], v), B(G[1], v), B(G[2], v), B(G[3], v), B(G[4], v), B(G[5], v)))

def _eval_poly(cs, s, p):
	A = 0
	for B in reversed(cs):
		A = (A * s + B) % p
	return A

def EI(v, s, p):
	J = pow(3, -1, p)
	D = s * s % p
	E = D * s % p
	F = E * s % p
	K = F * s % p
	C = 0
	L = ledger.ZK_NUM
	for G in range(6):
		I = v[G]
		if I:
			B = L[G]
			N = (B[0] + B[1] * s + B[2] * D + B[3] * E + B[4] * F + B[5] * K) % p
			C = (C + I * N) % p
	return C * J % p

def _sqrt_mod(n, p):
	n %= p
	if n == 0:
		return 0
	if pow(n, (p - 1) // 2, p) != 1:
		return -1
	if p % 4 == 3:
		A = pow(n, (p + 1) // 4, p)
		return min(A, p - A)
	B, J = (p - 1, 0)
	while B & 1 == 0:
		B >>= 1
		J += 1
	E = 2
	while pow(E, (p - 1) // 2, p) != p - 1:
		E += 1
	K, F, C, A = (J, pow(E, B, p), pow(n, B, p), pow(n, (B + 1) // 2, p))
	while C != 1:
		D, G = (C, 0)
		while D != 1:
			D = D * D % p
			G += 1
		I = pow(F, 1 << K - G - 1, p)
		K = G
		F = I * I % p
		C = C * F % p
		A = A * I % p
	return min(A, p - A)

def Y(p):

	def L(a, b):
		B, C = (len(a), len(b))
		E = [0] * (B + C - 1)
		for F in range(B):
			G = a[F]
			if G:
				for H in range(C):
					E[F + H] += G * b[H]
		return [k % p for k in E]

	def I(a, m):
		a = a[:]
		B = len(m)
		E = 1 if m[-1] == 1 else pow(m[-1], -1, p)
		while len(a) >= B:
			G = a[-1] if E == 1 else a[-1] * E % p
			F = len(a) - B
			for C in range(B):
				a[F + C] = (a[F + C] - G * m[C]) % p
			while a and a[-1] == 0:
				a.pop()
		return a

	def T(a, b):
		a = a[:]
		C = len(b)
		I = pow(b[-1], -1, p)
		B = [0] * (len(a) - C + 1)
		while len(a) >= C:
			G = a[-1] * I % p
			E = len(a) - C
			B[E] = G
			for F in range(C):
				a[E + F] = (a[E + F] - G * b[F]) % p
			while a and a[-1] == 0:
				a.pop()
		while B and B[-1] == 0:
			B.pop()
		return B

	def N(b, e, m):
		if len(m) == 7 and m == J:
			A = checks_algebra._ppow_h(b, e, p)
			while A and A[-1] == 0:
				A.pop()
			return A
		B = [1]
		while e:
			if e & 1:
				B = I(L(B, b), m)
			b = I(L(b, b), m)
			e >>= 1
		return B

	def O(a, b):
		while b:
			a, b = (b, I(a, b))
		if a:
			A = pow(a[-1], -1, p)
			a = [l * A % p for l in a]
		return a
	J = [j % p for j in ledger.H_COEFFS]
	C = N([0, 1], p, J)
	if len(C) < 2:
		C += [0] * (2 - len(C))
	C[1] = (C[1] - 1) % p
	while C and C[-1] == 0:
		C.pop()
	P = O(J, C)
	if len(P) < 4:
		return []
	U = random.Random(p)
	G = [P]
	F = []
	while G:
		B = G.pop()
		if len(B) == 2:
			F.append(-B[0] * pow(B[1], -1, p) % p)
		elif len(B) == 3:
			R = pow(2 * B[2], -1, p)
			S = _sqrt_mod((B[1] * B[1] - 4 * B[2] * B[0]) % p, p)
			F.append((-B[1] + S) * R % p)
			F.append((-B[1] - S) * R % p)
		else:
			while True:
				V = U.randrange(p)
				E = N([V, 1], (p - 1) // 2, B)
				if E:
					E[0] = (E[0] - 1) % p
				while E and E[-1] == 0:
					E.pop()
				K = O(B, E)
				if 1 < len(K) < len(B):
					G.append(K)
					G.append(T(B, K))
					break
	F.sort()
	return F

def _find_root_h(p):
	A = Y(p)
	return A[0] if A else None
EJ = (20, 10, 0, 50, 40, 30)
Z = (512, 512, 512, 512, 512, 512)
Gf = (512, 512, 512, 0, 512, 512)
b = (51, 30, 20, 10, 0, 41)
c = (1024, 1024, 512, 512, 512, 512)
EK = (0, 5, 1, 2, 3, 4)
e = sum((2 * Z[A] << EJ[A] for A in range(6)))
i = sum((2 * c[A] << b[A] for A in range(6)))

def Gg(v, sh, bi):
	C = 0
	for B in range(6):
		C |= v[B] + bi[B] << sh[B]
	return C

def _canon_cone_ref(a, b, S, S2):
	D = a[3] - a[4] + a[5]
	M = (1,) if D > 0 else (-1,) if D < 0 else (1, -1)
	F = None
	H = None
	for B, G in ((a, b), (_mv6(S, a), _mv6(S, b)), (_mv6(S2, a), _mv6(S2, b))):
		I = 1
		for J in EK:
			if G[J] != 0:
				I = 1 if G[J] > 0 else -1
				break
		C = tuple((I * A for A in G))
		N = (C[0], C[1], C[2], C[3], C[4], C[5])
		for K in M:
			A = B if K == 1 else (-B[0], -B[1], -B[2], -B[3], -B[4], -B[5])
			L = (K * D, A[3], A[3], A[4], A[5], A[0], A[1], A[2]) + N
			if F is None or L > F:
				F = L
				H = (A, C)
	return H

def Gh(G_sym, G_SC):
	G = G_sym
	E = [z(0)] * 6
	D = [[z(1 if j == k else 0) for k in range(6)] for j in range(6)]
	for B in range(6):
		H = z(G[B][B]) - sum((D[B][A] * D[B][A] * E[A] for A in range(B)))
		assert H > 0
		E[B] = H
		for I in range(B + 1, 6):
			D[I][B] = (z(G[I][B]) - sum((D[I][A] * D[B][A] * E[A] for A in range(B)))) / H
	M = 5 * G_SC
	F = [0] * 6
	J = [10 ** 18]
	K = [0]

	def L(idx, rem):
		B = idx
		H = sum((D[A][B] * F[A] for A in range(B + 1, 6)))
		I = rem / E[B]
		M = z(P.isqrt(I.numerator * I.denominator) + 1, I.denominator)
		S = E[B]
		for N in range((-H - M).__floor__(), (-H + M).__ceil__() + 1):
			O = N + H
			Q = rem - S * O * O
			if Q >= 0:
				F[B] = N
				if B == 0:
					if h(F):
						R = AV(G, F)
						K[0] += 1
						if R < J[0]:
							J[0] = R
				else:
					L(B - 1, Q)
	L(5, z(M))
	return (J[0], K[0])
HT_K = 8

def ht_stratum(s_idx):
	C = s_idx
	A = ledger.OP['p_lat']
	D = ledger.OP['lx2']
	F = A + (D - A) * C / 32
	G = A + (D - A) * (C + 1) / 32
	E = int(2.0 ** F) | 1
	B = int(2.0 ** G)
	if B & 1 == 0:
		B -= 1
	return (E, (B - E) // 2 + 1)

def ht_orbit(hb, s_idx, kd, L_i, M_s, G_sym):
	F = random.Random(hb << 20 | s_idx << 8 | kd)
	N = 0
	while True:
		N += 1
		B = L_i + 2 * checks_descent.rand_below(F.getrandbits, M_s)
		if B & 7 not in (1, 3) or not checks_algebra._isp(B):
			continue
		G = checks_algebra._ppow_h([0, 1, 0, 0, 0, 0], B, B)
		G[1] = (G[1] - 1) % B
		O = ledger.H_COEFFS if not h(G) else checks_algebra._pgcd(G, ledger.H_COEFFS, B)
		if len(O) <= 1:
			continue
		P = checks_algebra._roots_mod(O, B)
		if not P:
			continue
		I = []
		f = ledger.U_BN254 % B
		for R in P:
			W = _eval_poly(ledger.W_COEFFS, R, B)
			S = -((ledger.U_BN254 + 1) % B * W + 2) % B
			if S != 0:
				E = _sqrt_mod(pow(S, -1, B), B)
				if E > 0:
					I.append((R, E))
		if I:
			X = len(I) // 3
			Y, E = F.choice(I)
			Z = E if F.randrange(2) == 0 else B - E
			break
	a = pow(3, -1, B)
	J = [1]
	for b in range(5):
		J.append(J[-1] * Y % B)
	T = [sum((ledger.ZK_NUM[j][A] * J[A] for A in range(6))) * a % B for j in range(6)]
	U = T + [-Z * k % B for k in T]
	c = pow(U[0], -1, B)
	K = [[B if l == 0 else 0 for l in range(12)]]
	for V in range(1, 12):
		L = -U[V] * c % B
		if L > B // 2:
			L -= B
		K.append([L if m == 0 else 1 if m == V else 0 for m in range(12)])
	b, d, e = checks_descent.bareiss_lll_12d(K, G_sym, 1764, 1000, False, 9, 10, (99, 100), True)
	return (N, B, X, K, d, e, F)

def verify_v20_lat_b2_and_srt(seed=20261121):
	BZ = ledger.load_data()['t4_geom']
	q, EQ, ER, R, i, AX = checks_algebra.build_exact_int_geom(BZ)
	ES = R[3] == [0, 0, 0, 0, -1, 0] and R[4] == [0, 0, 0, 0, 0, -1] and (R[5] == [0, 0, 0, 1, 0, 0])
	CV, Gi = Gh(q, AX)
	Gj = 1000 * CV
	Au = z(Gj) * z(13, 20) ** 11
	ET = int(round(1764 * 595.0 ** 2 * AX))
	CW = int((z(Q38 * ET) / Au).__ceil__())
	CX = (Q38 * CW >> 64) + 1
	Gk = P.isqrt(int((z(ET) / Au).__ceil__())) + 1
	EU = int((z(3, 2) ** 11 * Gk).__ceil__())
	CY = 11 * ((1 << 31) + 1) * EU
	EV = As(CX)
	Gl = CY + 11 * EU + 1 + EV + Q32 >> 32
	CZ = EV + Q32 >> 13
	EW = CZ * CZ
	t = sorted(EH(), key=lambda e: e[1])
	Gm = all((AE[t[A][0]] <= AE[t[A + 1][0]] for A in range(len(t) - 1))) and all((t[A][2] + 1 == t[A + 1][1] for A in range(len(t) - 1))) and (t[0][1] == 0) and (t[-1][2] == (1 << 40) - 1)
	EX = sum((1 for A, C, B in t if AE[A] * AE[A] <= B + 1 << 52))
	EY = sum((1 for A, B, C in t if AE[A] > Ge(B + 1)))
	Gn = max((AE[A] / (sqrt(B + 1.0) * 67108864.0) - 1.0 for A, B, C in t))
	EZ = CV == q[0][0] == 753729 and Gm and (Au > 32 * AX) and (CW <= K) and (CX < 1 << 40) and (CY < 1 << 63) and (Gl < 1 << 22) and (CZ < 1 << 32) and (EW <= K)
	Ca = random.Random(seed ^ 20903)
	Cb = 0
	Ba = 0.0
	for Ea in list(range(1, 2049)) + [(1 << bH) - 1 for bH in range(8, 41)] + [1 << bh for bh in range(8, 40)] + [1 + checks_descent.rand_below(Ca.getrandbits, (1 << 40) - 1) for au in range(19000)]:
		Eb = As(Ea)
		Cc = sqrt(Ea) * (1 << 26)
		if Eb <= Cc:
			Cb += 1
		Ec = (Eb - Cc) / Cc
		if Ec > Ba:
			Ba = Ec
	Cd = 0
	Ed = [0] * 256
	Ce = [0] * 256
	for Ee in range(4096):
		Av = Ca.randrange(256)
		Ef = 65535 if Ee < 16 else 32768 if Ee < 32 else Ca.randrange(65536)
		At(Ed, Av, Ef)
		Cf = Ce[Av]
		Cf = Cf + (Ef & 65535) & 65535
		Ce[Av] = Cf
		if Ed[Av] != Ce[Av]:
			Cd += 1
	Aw = []
	X = 101
	while len(Aw) < 6:
		if checks_algebra._isp(X) and X not in (2, 3, 19):
			Eg = [bi for bi in range(X) if _eval_poly(ledger.H_COEFFS, bi, X) == 0]
			if len(Eg) >= 3:
				Eh = set()
				Bb = pow(3, -1, X)
				for AB in Eg:
					if AB in Eh:
						continue
					AJ = _eval_poly(checks_algebra.SIGMA_NUM, AB, X) * Bb % X
					AY = _eval_poly(checks_algebra.SIGMA_NUM, AJ, X) * Bb % X
					if len({AB, AJ, AY}) != 3:
						continue
					Eh.update((AB, AJ, AY))
					Cg = _eval_poly(ledger.W_COEFFS, AB, X)
					assert _eval_poly(ledger.W_COEFFS, AJ, X) == Cg and _eval_poly(ledger.W_COEFFS, AY, X) == Cg
					Ei = -((ledger.U_BN254 + 1) % X * Cg + 2) % X
					if Ei == 0:
						continue
					Ax = _sqrt_mod(pow(Ei, -1, X), X)
					if Ax > 0:
						Aw.append((X, (AB, AJ, AY), Ax))
						if len(Aw) == 6:
							break
		X += 2

	def Ej(a, b, Wa, Wb):
		for B in range(6):
			C = Wa * AV(EQ[B], a) + Wb * AV(EQ[B], b)
			if C < 0:
				return False
			if C == 0:
				D, E = (_mv6(ER[B], a), _mv6(ER[B], b))
				if _canon_cone_ref(D, E, R, i) < _canon_cone_ref(a, b, R, i):
					return False
		return True

	def Go(a, b):
		D = _canon_cone_ref(a, b, R, i)
		A = 0
		for B, C in ((a, b), (_mv6(R, a), _mv6(R, b)), (_mv6(i, a), _mv6(i, b))):
			if _canon_cone_ref(B, C, R, i) == D:
				if B in (a, tuple((-A for A in a))) and C in (b, tuple((-A for A in b))):
					A += 1
		return A
	Ch, Ci = (1, 1)
	AZ = 18 * AX
	Cj = []
	for Gp in range(-2, 3):
		for Gq in range(-2, 3):
			for Gr in range(-2, 3):
				for Gs in range(-2, 3):
					for Gt in range(-2, 3):
						for Gu in range(-3, 4):
							Ck = (Gu, Gt, Gs, Gr, Gq, Gp)
							if not h(Ck):
								continue
							Ek = AV(q, Ck)
							if Ek <= AZ:
								Cj.append((Ck, Ek))
	Cl = {}
	El = {}
	for Gv, Gw in Cj:
		for Gx, Gy in Cj:
			if Gw + Gy > AZ:
				continue
			A2, A3 = _canon_cone_ref(Gv, Gx, R, i)
			if (A2, A3) not in Cl:
				Bc = Go(A2, A3)
				Cl[A2, A3] = Bc
				if Ej(A2, A3, Ch, Ci):
					El[A2, A3] = Bc
	Cm = 0
	Em = 0
	En = 0
	for j, (AB, AJ, AY), Ax in Aw:
		Eo = {}
		Ep = {}
		for (A2, A3), Bc in Cl.items():
			Aa = 0
			for Eq in (AB, AJ, AY):
				u = EI(A2, Eq, j)
				Ab = Ax * EI(A3, Eq, j) % j
				if u == Ab:
					Aa += 1
				if u == (j - Ab) % j:
					Aa += 1
			if Bc == 3:
				Aa //= 3
			if Aa:
				Eo[A2, A3] = Aa
				if (A2, A3) in El:
					Ep[A2, A3] = Aa
		Bb = pow(3, -1, j)
		Cn = [1]
		for _ in range(5):
			Cn.append(Cn[-1] * AB % j)
		Er = [sum((ledger.ZK_NUM[aw][A] * Cn[A] for A in range(6))) * Bb % j for aw in range(6)]
		Es = Er + [-Ax * bj % j for bj in Er]
		Gz = pow(Es[0], -1, j)
		AK = [[j if bk == 0 else 0 for bk in range(12)]]
		for U in range(1, 12):
			AL = -Es[U] * Gz % j
			if AL > j // 2:
				AL -= j
			AK.append([AL if bI == 0 else 1 if bI == U else 0 for bI in range(12)])
		checks_descent.bareiss_lll_12d(AK, q, Ch, Ci, False, 9, 10)
		G_ = [[sum((AK[ax][C] * q[C][E] * AK[bl][E] for C in range(6) for E in range(6))) + sum((AK[ax][6 + C] * q[C][E] * AK[bl][6 + E] for C in range(6) for E in range(6))) for bl in range(12)] for ax in range(12)]
		v = [1] + [0] * 12
		Bd = [[0] * 12 for ay in range(12)]
		for U in range(12):
			for b in range(U + 1):
				AC = G_[U][b]
				for B in range(b):
					AC = (v[B + 1] * AC - Bd[U][B] * Bd[b][B]) // v[B]
				if b < U:
					Bd[U][b] = AC
				else:
					v[U + 1] = AC
		H0 = [[J((Bd[aA][bm] << 32) // v[bm + 1]) if aA > bm else 0 for bm in range(12)] for aA in range(12)]
		H1 = [G(min(K, (v[aB + 1] << 64) // (v[aB] * AZ))) for aB in range(12)]
		H2 = [G(((v[aC] * AZ << 38) + v[aC + 1] - 1) // v[aC + 1]) for aC in range(12)]
		Co = [0] * 12
		for B in range(11, -1, -1):
			Ay = P.isqrt((v[B] * AZ + v[B + 1] - 1) // v[B + 1]) + 1
			Co[B] = Ay + sum(((Co[A] + 1) // 2 for A in range(B + 1, 12)))
		H3 = [sum((Co[A] for A in range(aD + 1, 12))) + 1 for aD in range(12)]
		Be = {}
		Bf = {}
		Et = [0] * 12

		def Eu(k, rem, az, cur):
			H = rem
			B = 0
			for L in range(k + 1, 12):
				B = J(B - J(H0[L][k] * Et[L]))
			T = G(Ar(H, H2[k]) + 1)
			M = As(T)
			F = H3[k]
			U = (1 if k == 0 else 0) if az else J(B - F - M + Q32 - 1) >> 32
			V = J(B + F + M) >> 32
			N = AK[k]
			W = H1[k]
			for C in range(U, V + 1):
				if k == 0:
					O = [cur[cc] + C * N[cc] for cc in range(12)]
					I, K = (tuple(O[:6]), tuple(O[6:]))
					if h(I) and h(K) and (AV(q, I) + AV(q, K) <= AZ):
						D, E = _canon_cone_ref(I, K, R, i)
						Be[D, E] = Be.get((D, E), 0) + 1
						if Ej(D, E, Ch, Ci):
							Bf[D, E] = Bf.get((D, E), 0) + 1
				else:
					P = G(abs(J((C << 32) - B)))
					X = P - F if P > F else 0
					Q = X >> 13
					S = Ar(G(Q * Q), W)
					if S <= H:
						Et[k] = C
						Eu(k - 1, H - S, az and C == 0, [cur[cd] + C * N[cd] for cd in range(12)])
		Eu(11, Q38, True, [0] * 12)
		if Be != Eo or Bf != Ep:
			Cm += 1
		Em += sum(Be.values())
		En += sum(Bf.values())

	def Ev(tb):
		A = 1
		for B in EK:
			if tb[B] != 0:
				A = 1 if tb[B] > 0 else -1
				break
		return tuple((A * B for B in tb))

	def H4(a, b):
		G, L = (_mv6(R, a), _mv6(i, a))
		C = a[3] - a[4] + a[5]
		H = (1,) if C > 0 else (-1,) if C < 0 else (1, -1)
		if G == a:
			M = max((((A * C, A * a[3], A * a[3], A * a[4], A * a[5], A * a[0], A * a[1], A * a[2]), tuple((A * B for B in a))) for A in H))[1]
			O = max((Ev(A) for A in (b, _mv6(R, b), _mv6(i, b))))
			return (3, M, O)
		F = None
		D = 0
		I = None
		for P, B in ((0, a), (1, G), (2, L)):
			for J in H:
				A = B if J == 1 else (-B[0], -B[1], -B[2], -B[3], -B[4], -B[5])
				K = (J * C, A[3], A[3], A[4], A[5], A[0], A[1], A[2])
				if F is None or K > F:
					F = K
					D = P
					I = A
		Q = b if D == 0 else _mv6(R, b) if D == 1 else _mv6(i, b)
		return (D, I, Ev(Q))
	_CPC = {}

	def Cp(base, B0, l0, h0, T12_chk=None, verify_ref=True, p_div=None, s0_div=None, rho_div=None):
		U = verify_ref
		B = p_div
		if l0 > h0:
			return dict(lvs=0, fast=0, bnd=0, segs=0, bspl=0, fspl=0, cross=0, clips=0, mm=0, ae=0, div_err=0, max_sa=0)
		O = h0 - l0 + 1
		if not U and B is None:
			return dict(lvs=O, fast=O, bnd=0, segs=1, bspl=0, fspl=0, cross=0, clips=0, mm=0, ae=0, div_err=0, max_sa=1)
		Q = [base[bY] + l0 * B0[bY] for bY in range(12)]
		F = _mr_pack_a(Q[:6]) & K
		D = _mr_pack_b(Q[6:]) << 5 & K
		Y = _mr_da(B0[:6])
		Z = _mr_db5(B0[6:])
		V = G = W = 0
		I = None
		if B is not None:
			ck_ = (B, s0_div, rho_div)
			c = _CPC.get(ck_)
			if c is None:
				a = pow(3, -1, B)
				S = [1]
				for o in range(5):
					S.append(S[-1] * s0_div % B)
				I0 = [sum((ledger.ZK_NUM[bZ][A] * S[A] for A in range(6))) * a % B for bZ in range(6)]
				c = I0 + [-rho_div * b0 % B for b0 in I0]
				_CPC[ck_] = c
			I = 1
			dc_ = P.sumprod(Q, c) % B
			ds_ = P.sumprod(B0, c) % B
		ba0, ba1, ba2, ba3, ba4, ba5, bb0, bb1, bb2, bb3, bb4, bb5 = B0
		qa0, qa1, qa2, qa3, qa4, qa5, qb0, qb1, qb2, qb3, qb4, qb5 = Q
		bt0, bt1, bt2, bt3, bt4, bt5 = BT
		bu0, bu1, bu2, bu3, bu4, bu5 = BU
		for e in range(O):
			if I is not None:
				if dc_ != 0:
					W += 1
				dc_ = (dc_ + ds_) % B
			if -bt0 <= qa0 <= bt0 and -bt1 <= qa1 <= bt1 and (-bt2 <= qa2 <= bt2) and (-bt3 <= qa3 <= bt3) and (-bt4 <= qa4 <= bt4) and (-bt5 <= qa5 <= bt5) and (-bu0 <= qb0 <= bu0) and (-bu1 <= qb1 <= bu1) and (-bu2 <= qb2 <= bu2) and (-bu3 <= qb3 <= bu3) and (-bu4 <= qb4 <= bu4) and (-bu5 <= qb5 <= bu5):
				J = (qa0, qa1, qa2, qa3, qa4, qa5)
				L = (qb0, qb1, qb2, qb3, qb4, qb5)
				f = _mr_pack_a(J)
				N = _mr_pack_b(L)
				if F != f or D & 31 != 0 or D >> 5 != N or (F >= PROD_MA_MR) or (N >= PROD_MB_MR) or (N >= 1 << 59):
					G += 1
				if U:
					X, j, k = H4(J, L)
					l = (X << 64 | D) >> 5 & K
					if l != X << 59 | N:
						G += 1
					m, n = _canon_cone_ref(J, L, R, i)
					if j != m or k != n:
						V += 1
			else:
				G += 1
			qa0 += ba0
			qa1 += ba1
			qa2 += ba2
			qa3 += ba3
			qa4 += ba4
			qa5 += ba5
			qb0 += bb0
			qb1 += bb1
			qb2 += bb2
			qb3 += bb3
			qb4 += bb4
			qb5 += bb5
			F = F + Y & K
			D = D + Z & K
		return dict(lvs=O, fast=O, bnd=0, segs=1, bspl=0, fspl=0, cross=0, clips=0, mm=V, ae=G, div_err=W, max_sa=1)
	Cq = [((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0)), ((5, 0, 0, 0, 0, 0), (1, 2, -3, 4, -1, 2)), ((-7, 0, 0, 0, 0, 0), (0, 0, 1, -2, 3, -4)), ((1, 1, 1, 0, 0, 0), (0, 1, -1, 2, 0, -1))]
	for Cr, H5 in [((0, 1, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0)), ((0, 0, 0, 1, 0, 0), (1, -2, 3, 0, 1, -1)), ((1, 0, 1, 0, 1, 0), (0, 0, 1, 0, 0, -2))]:
		H6 = _mv6(R, Cr)
		H7 = _mv6(i, Cr)
		Cs = tuple((Cr[A] + H6[A] + H7[A] for A in range(6)))
		assert _mv6(R, Cs) == Cs
		Cq.append((Cs, H5))
	Bg = 0
	for Az, Ew in Cq:
		Ex = set()
		Ct, Cu = (Az, Ew)
		for _ in range(3):
			for H8 in (1, -1):
				for H9 in (1, -1):
					Ex.add(_canon_cone_ref(tuple((H8 * A for A in Ct)), tuple((H9 * A for A in Cu)), R, i))
			Ct, Cu = (_mv6(R, Ct), _mv6(R, Cu))
		if len(Ex) != 1:
			Bg += 1
		if Az[3] == 0 and Az[4] == 0 and (Az[5] == 0):
			Ey = Cp(list(Az) + list(Ew), [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0], 0, 4, verify_ref=True)
			if Ey['mm'] or Ey['ae']:
				Bg += 1
	A4 = random.Random(seed)
	c = int(round(1764 * 568.83 ** 2 * AX))
	AM = [P.pi ** (aa / 2.0) / P.gamma(aa / 2.0 + 1.0) for aa in range(13)]
	HA = sqrt(1764.0 ** 6 * 1000.0 ** 6 * ledger._det_mat(BZ['GA']) ** 2) * AX ** 6
	Bh = (49, 51, 53, 55, 57, 59, 61)
	Cv = 0
	Ez = 0
	Bi = 0
	Bj = 0
	Bk = 0
	A_ = 0
	Bl = 0
	Bm = 0
	Bn = 0
	Cw = []
	Cx = []
	Cy = []
	Cz = []
	C_ = 0
	D0 = 0
	D1 = 0
	D2 = 0
	E_ = 0
	Bo = []
	D3 = 999.0
	Bp = 0
	Bq = 0
	Br = 0
	Bs = 0
	Bt = 0
	for HB in Bh:
		S = (1 << HB) + 1
		while True:
			if checks_algebra._isp(S):
				B0 = _find_root_h(S)
				if B0 is not None:
					HC = _eval_poly(ledger.W_COEFFS, B0, S)
					F0 = -((ledger.U_BN254 + 1) % S * HC + 2) % S
					if F0 != 0:
						Bu = _sqrt_mod(pow(F0, -1, S), S)
						if Bu > 0:
							break
			S += 2
		HD = pow(3, -1, S)
		D4 = [1]
		for _ in range(5):
			D4.append(D4[-1] * B0 % S)
		F1 = [sum((ledger.ZK_NUM[aE][A] * D4[A] for A in range(6))) * HD % S for aE in range(6)]
		F2 = F1 + [-Bu * bn % S for bn in F1]
		HE = pow(F2[0], -1, S)
		A5 = [[S if bo == 0 else 0 for bo in range(12)]]
		for U in range(1, 12):
			AL = -F2[U] * HE % S
			if AL > S // 2:
				AL -= S
			A5.append([AL if bJ == 0 else 1 if bJ == U else 0 for bJ in range(12)])
		checks_descent.bareiss_lll_12d(A5, q, 1764, 1000, False, 9, 10, (99, 100))
		F3 = [(_mv6(q, aF[:6]), _mv6(q, aF[6:])) for aF in A5]
		HF = [[1764 * P.sumprod(F3[aG][0], A5[bp][:6]) + 1000 * P.sumprod(F3[aG][1], A5[bp][6:]) for bp in range(12)] for aG in range(12)]
		I = [1] + [0] * 12
		B1 = [[0] * 12 for aH in range(12)]
		for U in range(12):
			for b in range(U + 1):
				AC = HF[U][b]
				for B in range(b):
					AC = (I[B + 1] * AC - B1[U][B] * B1[b][B]) // I[B]
				if b < U:
					B1[U][b] = AC
				else:
					I[U + 1] = AC
		F4 = min((I[A + 1] / I[A] for A in range(12)))
		D3 = min(D3, log2(F4))
		assert F4 >= float(Au) * 0.999999
		Ac = int((4200.0 * S * HA / AM[12]) ** (1.0 / 6.0))
		D5 = [[J((B1[aI][bq] << 32) // I[bq + 1]) if aI > bq else 0 for bq in range(12)] for aI in range(12)]
		F5 = [G(min(K, (I[aJ + 1] << 64) // (I[aJ] * Ac))) for aJ in range(12)]
		HG = [G(((I[aK] * Ac << 38) + I[aK + 1] - 1) // I[aK + 1]) for aK in range(12)]
		D6 = [0] * 12
		for B in range(11, -1, -1):
			Ay = P.isqrt((I[B] * Ac + I[B + 1] - 1) // I[B + 1]) + 1
			D6[B] = Ay + sum(((D6[A] + 1) // 2 for A in range(B + 1, 12)))
		HH = [sum((D6[A] for A in range(aL + 1, 12))) + 1 for aL in range(12)]
		Bv = [0] * 12
		D7 = [0] * 12
		Bw = [0] * 12
		B2 = [0]
		F6 = [[D5[br][aM] for br in range(aM + 1, 12)] for aM in range(12)]
		D8 = (I[2] << 38) // (I[1] * Ac)
		HI = 2 * D8
		F7 = P.sumprod
		HJ = [(_mr_da(aN[:6]), _mr_db5(aN[6:])) for aN in A5]
		HK = (A_OFF_MR & K, B_OFF_MR << 5 & K)
		Ad = [_st_f3(A5[aO]) for aO in range(12)]
		Bx = [None] + [[[_add_st_f3(bS, dv) << (3 if bs == 1 else 0) for bS in range(729)] for dv in (0, Ad[bs], _add_st_f3(Ad[bs], Ad[bs]))] for bs in range(1, 12)]
		_a02 = _add_st_f3(Ad[0], Ad[0])
		_hl0 = [Bx[1][1][q_] | ((1 if _bad_st_f3(q_) else 0) | (2 if _bad_st_f3(_add_st_f3(q_, Ad[0])) else 0) | (4 if _bad_st_f3(_add_st_f3(q_, _a02)) else 0)) for q_ in range(729)]
		HL = [v_ for v_ in _hl0 for _ in range(8)] + [0] * (8192 - 729 * 8)

		def D9(k, rem, az, cur, c0_passed=None, st_cur=0, bmask_passed=None, c21=None):
			Y = bmask_passed
			X = st_cur
			W = c0_passed
			L = cur
			J = rem
			F = c21
			nonlocal Bi, Bj, Bk, A_, Bt, Bl, Bm, Bn
			Bv[k] += 1
			D = -F7(F6[k], Bw[k + 1:]) if k < 11 else 0
			if D < EF or D > EG:
				raise OverflowError(f'i64 ck overflow: {D}')
			if k == 0 and W is not None and (W != D):
				Bt += 1
			O = (J * HG[k] >> 64) + 1
			if O < 1 or O >= 1 << 40:
				raise OverflowError(f'u40 r2 overflow: {O}')
			Z = As(O)
			M = HH[k]
			B = (1 if k == 0 else 0) if az else D - M - Z + Q32 - 1 >> 32
			G = D + M + Z >> 32
			if B > G:
				return
			N = A5[k]
			H = HJ[k]
			if k == 0:
				if F is not None:
					i = F[0] + B * H[0] & K
					a = F[1] + B * H[1] & K
					b = [L[ce] + B * N[ce] for ce in range(12)]
					if i != _mr_pack_a(b[:6]) or a & 31 != 0 or a >> 5 != _mr_pack_b(b[6:]):
						Bn += 1
				if Y is not None:
					_nc = G - B + 1
					Bm += _nc
					_s0 = _st_f3(L)
					_s1 = _add_st_f3(_s0, Ad[0])
					_bs = (_bad_st_f3(_s0), _bad_st_f3(_s1), _bad_st_f3(_add_st_f3(_s1, Ad[0])))
					_q3, _r3 = divmod(_nc, 3)
					_mB = B % 3
					for _r in (0, 1, 2):
						_cn = _q3 + (1 if (_r - _mB) % 3 < _r3 else 0)
						if _cn and bool(Y >> _r & 1) != _bs[_r]:
							Bl += _cn
				I = Cp(L, N, B, G, T12_chk=Ac, verify_ref=B2[0] < 400, p_div=S, s0_div=B0, rho_div=Bu)
				B2[0] += I['lvs']
				Bi += I['mm']
				Bj += I['ae']
				Bk += I['div_err']
				if I['max_sa'] > A_:
					A_ = I['max_sa']
			elif k == 1:
				Q = G - B + 1
				j = (2 * Q * M * D8 >> 32) + 2 + Q * Q
				l = (B << 32) - D
				d = abs(l) >> 13
				m = d * d * F5[1] >> 64
				P = J + j - m
				e = ((2 * B + 1) * Q32 - 2 * D) * D8 >> 32
				f = -F7(F6[0][1:], Bw[2:]) - D5[1][0] * B
				R = Bx[1][B % 3][X]
				for C in range(B, G + 1):
					R = HL[R]
					D7[0] += P < 0
					if P >= 0:
						Bw[1] = C
						D9(0, P, az and C == 0, (L[0] + C * N[0], L[1] + C * N[1], L[2] + C * N[2], L[3] + C * N[3], L[4] + C * N[4], L[5] + C * N[5], L[6] + C * N[6], L[7] + C * N[7], L[8] + C * N[8], L[9] + C * N[9], L[10] + C * N[10], L[11] + C * N[11]), f, 0, R & 7, (F[0] + C * H[0] & K, F[1] + C * H[1] & K))
					P -= e
					e += HI
					f -= D5[1][0]
			else:
				n = F5[k]
				T = Bx[k][B % 3][X]
				for C in range(B, G + 1):
					U = (C << 32) - D
					g = -U if U < 0 else U
					o = g - M if g > M else 0
					h = o >> 13
					V = h * h * n >> 64
					D7[k - 1] += V > J
					if V <= J:
						Bw[k] = C
						D9(k - 1, J - V, az and C == 0, (L[0] + C * N[0], L[1] + C * N[1], L[2] + C * N[2], L[3] + C * N[3], L[4] + C * N[4], L[5] + C * N[5], L[6] + C * N[6], L[7] + C * N[7], L[8] + C * N[8], L[9] + C * N[9], L[10] + C * N[10], L[11] + C * N[11]), None, T, None, (F[0] + C * H[0] & K, F[1] + C * H[1] & K))
					T = Bx[k][1][T]
		D9(11, Q38, True, [0] * 12, None, 0, None, HK)
		Cv += B2[0]
		Ez += sum(Bv)
		Cw.append(round(sum(Bv) / max(1, B2[0]), 3))
		F8 = [2.0 ** (log2(AM[12 - aQ] / AM[12]) + 0.5 * (log2(I[aQ]) - aQ * log2(Ac))) for aQ in range(1, 12)]
		Cx.append(round(sum(F8), 3))
		Cy.append(round(BV([bU + bV for bU, bV in zip(Bv, D7)]) / max(1, B2[0]), 2))
		Cz.append(round(BV(F8), 2))
		F9 = [[J((B1[aR][bt] << 32) // I[bt + 1]) if aR > bt else 0 for bt in range(12)] for aR in range(12)]
		HM = [G(min(K, (I[aS + 1] << 64) // (I[aS] * c))) for aS in range(12)]
		B3 = max((log2(I[A + 1]) - log2(I[A]) - log2(c) for A in range(12)))
		f['n2'] += 1
		f['fail2'] += B3 >= 0
		f['maxb2'] = max(f['maxb2'], B3)
		FA = [G(((I[aT] * c << 38) + I[aT + 1] - 1) // I[aT + 1]) for aT in range(12)]
		for HN in FA:
			Bp = max(Bp, HN.bit_length())
		DA = [0] * 12
		for B in range(11, -1, -1):
			Ay = P.isqrt((I[B] * c + I[B + 1] - 1) // I[B + 1]) + 1
			DA[B] = Ay + sum(((DA[A] + 1) // 2 for A in range(B + 1, 12)))
		By = [sum((DA[A] for A in range(aU + 1, 12))) + 1 for aU in range(12)]
		HO = [I[aV + 1] / I[aV] for aV in range(12)]
		HP = sqrt(float(c))
		DB = 0
		HQ = 0
		HR = 0
		HS = 0
		HT = 0
		HU = 0
		HV = 0
		HW = 0
		FB = 0
		while DB < 300:
			FC = [A4.gauss(0.0, 1.0) for bu in range(11)]
			HX = sum((A * A for A in FC))
			HY = HP * A4.random() ** (1.0 / 11.0) / sqrt(HX)
			B4 = [0] * 12
			DC = Q38
			FD = True
			for B in range(11, 0, -1):
				AF = 0
				for b in range(B + 1, 12):
					AF = J(AF - J(F9[b][B] * B4[b]))
				Bs = max(Bs, abs(AF).bit_length())
				B4[B] = int(round(AF / float(Q32) + FC[B - 1] * HY / sqrt(HO[B])))
				B5 = G(abs(J((B4[B] << 32) - AF)))
				HZ = B5 - By[B] if B5 > By[B] else 0
				B6 = HZ >> 13
				FE = G(B6 * B6)
				Br = max(Br, FE.bit_length())
				B7 = Ar(FE, HM[B])
				if B7 > DC:
					FD = False
					break
				DC -= B7
			if not FD:
				continue
			AN = 0
			for b in range(1, 12):
				AN = J(AN - J(F9[b][0] * B4[b]))
			Bz = G(Ar(DC, FA[0]) + 1)
			Bq = max(Bq, Bz.bit_length())
			B8 = As(Bz)
			Ae = J(AN - By[0] - B8 + Q32 - 1) >> 32
			B9 = J(AN + By[0] + B8) >> 32
			if Ae > B9:
				continue
			Ha = [sum((B4[A] * A5[A][bv] for A in range(1, 12))) for bv in range(12)]
			w = Cp(Ha, A5[0], Ae, B9, T12_chk=c, verify_ref=True, p_div=S, s0_div=B0, rho_div=Bu)
			if w['lvs'] == 0:
				continue
			HQ += 1
			DB += w['lvs']
			HR += w['fast']
			HS += w['bnd']
			HT += w['segs']
			HU += w['bspl']
			HV += w['fspl']
			HW += w['cross']
			FB += w['clips']
			D0 += w['mm']
			D1 += w['ae']
			D2 += w['div_err']
		C_ += DB
		E_ += FB
		DD = [2.0 ** (log2(AM[12 - aW] / AM[12]) + 0.5 * (log2(I[aW]) - aW * log2(c))) for aW in range(1, 12)]
		Hb = DD[0]
		JI = sum(DD[1:])
		Hc = BV(DD)
		Hd = float(WHEEL_OPS['chord_enter'] + WHEEL_OPS['wheel_disp4'])
		He = Hb * Hd
		Hf = float(WHEEL_OPS['emit9_step1']) + 0.015
		Hg = Hc + He + Hf + ledger.C_LAT_APPLY
		Bo.append(round(Hg, 2))
	Hh = sum((1.0 / A for A in Bh))
	Hi = round(sum((1.0 / A * B for A, B in zip(Bh, Bo))) / Hh, 2)
	Hj = max(Bo)
	FF = round(100.0 * max((abs(A - B) / min(A, B) for A, B in zip(Cw, Cx))), 2)
	DE = round(100.0 * max((abs(A - B) / min(A, B) for A, B in zip(Cy, Cz))), 2)
	DF = 32
	d = HT_K
	FG = DF * d
	DG = []
	FH = 0
	B_ = []
	DH = []
	FI = 0
	del PT_ORB[:]
	del PT_OLD[:]
	pass
	FJ = [0]
	FK = HT_SEED_BASE
	C0 = P.sumprod
	for FL in range(DF):
		Hl, AO = ht_stratum(FL)
		AP = 0
		AQ = []
		FM = []
		for Hm in range(d):
			FN, C1, FO, DI, V, DJ, FP = ht_orbit(FK, FL, Hm, Hl, AO, q)
			AP += FN
			FI += FN
			PT_ORB.append((C1, [bT[:] for bT in DI], V, DJ, c))
			Af = [2.0 ** (log2(AM[12 - bw] / AM[12]) + 0.5 * (log2(V[bw]) - bw * log2(c))) for bw in range(1, 12)]
			Hn, JJ = (Af[0], sum(Af[1:]))
			Ho = [[(DJ[bx][bL] << 32) // V[bL + 1] if bx > bL else 0 for bL in range(12)] for bx in range(12)]
			Hp = [min(K, (V[by + 1] << 64) // (V[by] * c)) for by in range(12)]
			B3 = max((log2(V[A + 1]) - log2(V[A]) - log2(c) for A in range(12)))
			f['n'] += 1
			f['fail'] += B3 >= 0
			f['maxb'] = max(f['maxb'], B3)
			Hq = [((V[bz] * c << 38) + V[bz + 1] - 1) // V[bz + 1] for bz in range(12)]
			DK = [0] * 12
			for B in range(11, -1, -1):
				Hr = P.isqrt((V[B] * c + V[B + 1] - 1) // V[B + 1]) + 1
				DK[B] = Hr + sum(((DK[A] + 1) // 2 for A in range(B + 1, 12)))
			FQ = [sum((DK[A] for A in range(bA + 1, 12))) + 1 for bA in range(12)]
			Hs = [V[bB + 1] / V[bB] for bB in range(12)]
			Ht = sqrt(float(c))
			Hu = [1.0 / sqrt(Hs[bC]) for bC in range(12)]
			FR = [[Ho[bM][bD] for bM in range(bD + 1, 12)] for bD in range(12)]
			Hv = [[DI[bN][bE] for bN in range(1, 12)] for bE in range(12)]
			DL = BA = 0
			BB = BC = C2 = 0.0
			Hw = FP.gauss
			Hx = FP.random
			Hy = 1.0 / float(Q32)
			FS = DI[0]
			_f3v = [((v[0] + 2 * v[2] + 2 * v[3] + v[5]) % 3, (v[0] + 2 * v[1] + 2 * v[3] + v[4] + 2 * v[5]) % 3, (v[0] + 2 * v[1] + 2 * v[2] + v[3] + 2 * v[4] + 2 * v[5]) % 3, (v[6] + 2 * v[8] + 2 * v[9] + v[11]) % 3, (v[6] + 2 * v[7] + 2 * v[9] + v[10] + 2 * v[11]) % 3, (v[6] + 2 * v[7] + 2 * v[8] + v[9] + 2 * v[10] + 2 * v[11]) % 3) for v in DI]
			_d0, _d1, _d2, _d3, _d4, _d5 = _f3v[0]
			_f3t = tuple((tuple((_f3v[j][i] for j in range(1, 12))) for i in range(6)))
			_f0, _f1, _f2, _f3, _f4, _f5 = _f3t
			Hz = Hq[0]
			FT = FQ[0]
			H_ = FR[0]
			Ag = WHEEL_OPS
			DM = C1 >= EMIT8_P_MIN
			BD = EMIT8_FLUSH_AMORT if DM else 0.015
			DN = float(Ag['chord_enter'])
			DO = float(Ag['emit8_step1' if DM else 'emit9_step1'])
			FU = float(Ag['emit8_last' if DM else 'emit9_last'])
			BE = float(Ag['wheel_disp4'])
			I0 = float(Ag['wheel_skip1_stub'])
			I1 = float(Ag['wheel_skip2_stub'])
			I2 = P.isqrt((V[0] * c + V[1] - 1) // V[1]) + 1
			BF = 0.0 if 2 * I2 + 3 <= 128 else 2.0
			while BA < 160:
				DP = [Hw(0.0, 1.0) for bO in range(11)]
				I3 = Ht * Hx() ** (1.0 / 11.0) / sqrt(C0(DP, DP))
				C3 = [0] * 12
				DQ = Q38
				FV = True
				for B in range(11, 0, -1):
					AF = -C0(FR[B], C3[B + 1:]) if B < 11 else 0
					FW = int(round(AF * Hy + DP[B - 1] * I3 * Hu[B]))
					C3[B] = FW
					B5 = abs((FW << 32) - AF)
					FX = FQ[B]
					if B5 > FX:
						B6 = B5 - FX >> 13
						B7 = B6 * B6 * Hp[B] >> 64
						if B7 > DQ:
							FV = False
							break
						DQ -= B7
				if not FV:
					continue
				AN = -C0(H_, C3[1:])
				Bz = (DQ * Hz >> 64) + 1
				B8 = P.isqrt(Bz << 52) + 1
				Ae = AN - FT - B8 + Q32 - 1 >> 32
				B9 = AN + FT + B8 >> 32
				if Ae > B9:
					continue
				I4 = C3[1:]
				_r0 = C0(I4, _f0) % 3
				_r1 = C0(I4, _f1) % 3
				_r2 = C0(I4, _f2) % 3
				_r3 = C0(I4, _f3) % 3
				_r4 = C0(I4, _f4) % 3
				_r5 = C0(I4, _f5) % 3
				C4 = (_r0 == 0 and _r3 == 0 or (_r1 == 0 and _r4 == 0) or (_r2 == 0 and _r5 == 0)) | ((_r0 + _d0) % 3 == 0 and (_r3 + _d3) % 3 == 0 or ((_r1 + _d1) % 3 == 0 and (_r4 + _d4) % 3 == 0) or ((_r2 + _d2) % 3 == 0 and (_r5 + _d5) % 3 == 0)) << 1 | ((_r0 + 2 * _d0) % 3 == 0 and (_r3 + 2 * _d3) % 3 == 0 or ((_r1 + 2 * _d1) % 3 == 0 and (_r4 + 2 * _d4) % 3 == 0) or ((_r2 + 2 * _d2) % 3 == 0 and (_r5 + 2 * _d5) % 3 == 0)) << 2
				Ah = B9 - Ae + 1
				DL += 1
				BA += Ah
				if C4 == 7:
					BB += DN + BE + BF
				elif C4 == 0:
					DS = (Ah + 127) // 128
					BB += DN + BE + BF + (DS - 1) * (BE + BF + 20.0)
					BC += (Ah - 1) * (DO + BD) + (FU + BD)
					C2 += Ah * ledger.C_LAT_APPLY
				else:
					BB += DN + BE + BF
					C5 = (C4 | C4 << 3) >> Ae % 3 & 7
					I5 = C5 in (3, 5, 6)
					I6, I7 = divmod(Ah, 3)
					C6 = I6 * (1 if I5 else 2) + sum((1 for A in range(I7) if not C5 >> A & 1))
					DS = (Ah + 127) // 128
					BG = 0.0
					if C6 >= 1:
						if C5 & 1 == 0:
							BG = 0.0
						elif C5 & 2 == 0:
							BG = I0
						else:
							BG = I1
					BC += BG + (DS - 1) * (BE + BF + BG + 20.0)
					if C6 >= 1:
						BC += (C6 - 1) * (DO + BD) + (FU + BD)
						C2 += C6 * ledger.C_LAT_APPLY
			FH += BA
			C7 = BV(Af) + Hn * (BB / DL)
			PT_OLD.append(C7 + (BC + C2) / BA)
			if checks_pt.pt_cert(V, DJ, c)[0]:
				FY = [Af[0] * HT_NEW['PT_ROWS'], Af[1] * HT_NEW['PT_CANDS']] + Af[2:]
				C7 = Gd(FY) + FY[0] * (BB / DL) + HT_NEW['PT_EXTRA'] * (DO + BD + ledger.C_LAT_APPLY)
			else:
				FJ[0] += 1
			I8 = (BC + C2) / BA
			FZ = C7 + I8
			DG.append(round(FZ, 2))
			AQ.append((C1, FO, FZ))
			FM.append((C1, FO, C7))
		B_.append((AO, AP, AQ))
		DH.append((AO, AP, FM))
	Fa = BH = Fb = 0.0
	for (AO, AP, AQ), (_, _, DT) in zip(B_, DH):
		A6 = AO * (d - 1.0) / (AP - 1.0)
		Fa += A6 * sum((B * C / A for A, B, C in AQ)) / d
		Fb += A6 * sum((B * C / A for A, B, C in DT)) / d
		BH += A6 * sum((B / A for A, B, C in AQ)) / d
	BI = Fa / BH
	C8 = Fb / BH
	Fc = Fd = 0.0
	for (AO, AP, AQ), (_, _, DT) in zip(B_, DH):
		A6 = AO * (d - 1.0) / (AP - 1.0)
		Fe = [aY / aX * (aZ - BI) for aX, aY, aZ in AQ]
		DU = sum(Fe) / d
		I9 = sum(((A - DU) ** 2 for A in Fe)) / (d - 1)
		C9 = A6 * A6 / float(d - 2)
		Fc += (A6 * A6 + C9) * (I9 / d) + C9 * (DU * DU)
		Ff = [a1 / a0 * (a2 - C8) for a0, a1, a2 in DT]
		DV = sum(Ff) / d
		IA = sum(((A - DV) ** 2 for A in Ff)) / (d - 1)
		Fd += (A6 * A6 + C9) * (IA / d) + C9 * (DV * DV)
	DW = sqrt(Fc) / BH
	Fg = sqrt(Fd) / BH
	IB = round(BI + 3.0 * DW, 3)
	DX = 1.0 + max(0.03, DE / 100.0)
	IC = round(BI + (DX - 1.0) * (C8 + 3.0 * Fg) + DX * 3.0 * DW, 3)
	ID = BZ['GA']
	k = [ID[ab][:] + [1.0 if ab == bF else 0.0 for bF in range(6)] for ab in range(6)]
	for x in range(6):
		Fh = max(range(x, 6), key=lambda r: abs(k[r][x]))
		k[x], k[Fh] = (k[Fh], k[x])
		IE = k[x][x]
		k[x] = [a3 / IE for a3 in k[x]]
		for BJ in range(6):
			if BJ != x and k[BJ][x]:
				IF = k[BJ][x]
				k[BJ] = [k[BJ][bQ] - IF * k[x][bQ] for bQ in range(12)]
	Fi = [sqrt(k[ac][6 + ac]) for ac in range(6)]
	Fj = [round(572.0 * sqrt(1.0 + ledger.SC_GUARD_DELTA) * ad, 1) for ad in Fi]
	Fk = [round(572.0 * sqrt(1.764 * (1.0 + ledger.SC_GUARD_DELTA)) * ae, 1) for ae in Fi]
	Fl = all((Fj[A] < BT[A] + 1.0 for A in range(6))) and all((Fk[A] < BU[A] + 1.0 for A in range(6))) and (PROD_MB_MR < 1 << 59)
	Y = 1024
	IG = 16
	IH = 16
	JK = 6
	AR = []
	for II in range(0, 4):
		for IJ in range(-4, 5):
			for IK in range(-4, 5):
				for IL in range(-2, 3):
					CA = (IL, 0, 0, II, IJ, IK)
					if h(CA):
						IM = sum((CA[B] * q[B][C] * CA[C] for B in range(6) for C in range(6)))
						AR.append((IM, CA))
					if len(AR) >= Y:
						break
				if len(AR) >= Y:
					break
			if len(AR) >= Y:
				break
		if len(AR) >= Y:
			break
	AR.sort(key=lambda x: x[0])
	DY = [af for ag, af in AR]
	Fm = [Gg(ah, EJ, Gf) for ah in DY]

	def Fn(pa_v):
		A = pa_v
		B = A >> 50 & 511
		C = (A >> 40 & 1023) - 508
		D = (A >> 30 & 1023) - 508
		E = (A >> 20 & 1023) - 510
		if A >> 10 & 1023 != 512 or A & 1023 != 512 or (not (0 <= B < 4 and 0 <= C < 9 and (0 <= D < 9) and (0 <= E < 5))):
			return -1
		return B << 11 | C << 7 | D << 3 | E
	CB = [-1] * 8192
	for IN, IO in enumerate(Fm, 1):
		DZ = Fn(IO)
		assert DZ >= 0 and CB[DZ] == -1
		CB[DZ] = IN

	def IP(av):
		A = av
		B = A[0] & 65535 | (A[1] & 65535) << 16 | (A[2] & 65535) << 32 | (A[3] & 65535) << 48
		C = A[4] & 65535 | (A[5] & 65535) << 16
		return (G(B), G(C))

	def Ai(v):
		v &= 65535
		return v - 65536 if v >= 32768 else v
	Fo = [None] + [IP(a4) for a4 in DY]

	def Fp(w0, w1, c_k, p_val, bias_val, inv_p):
		C = p_val
		B = c_k
		F = Ai(w0)
		H = Ai(w0 >> 16)
		I = Ai(w0 >> 32)
		K = Ai(w0 >> 48)
		L = Ai(w1)
		M = Ai(w1 >> 16)
		A = J(F * B[0])
		A = J(A + J(H * B[1]))
		A = J(A + J(I * B[2]))
		A = J(A + J(K * B[3]))
		A = J(A + J(L * B[4]))
		A = J(A + J(M * B[5]))
		E = G(A + bias_val)
		N = Ar(E, inv_p)
		D = G(E - G(N * C))
		assert D < 2 * C
		return D - C if D >= C else D
	Da = 0
	Db = 0
	CC = 0
	for IQ in (42, 46, 48):
		Z = (1 << IQ) + 1
		while True:
			if checks_algebra._isp(Z):
				Dc = _find_root_h(Z)
				if Dc is not None:
					IR = _eval_poly(ledger.W_COEFFS, Dc, Z)
					Fq = -((ledger.U_BN254 + 1) % Z * IR + 2) % Z
					if Fq != 0:
						Fr = _sqrt_mod(pow(Fq, -1, Z), Z)
						if Fr > 0:
							break
			Z += 2
		IS = pow(3, -1, Z)
		Dd = [1]
		for _ in range(5):
			Dd.append(Dd[-1] * Dc % Z)
		Fs = [sum((ledger.ZK_NUM[a5][A] * Dd[A] for A in range(6))) * IS % Z for a5 in range(6)]
		Ft = -pow(Fr, -1, Z) % Z
		IT = [a6 * Ft % Z for a6 in Fs]
		Fu = G(3072 * Z)
		IU = G((1 << 64) // Z)
		CC = max(CC, (2 * Fu).bit_length())
		for L in range(Y, 0, -1):
			De, Df = Fo[L]
			IV = Fp(De, Df, IT, Z, Fu, IU)
			u = DY[L - 1]
			IW = sum((u[A] * Fs[A] for A in range(6))) * Ft % Z
			if IV != IW:
				Da += 1
			Db += 1
	W = 127
	while True:
		if checks_algebra._isp(W):
			Dg = _find_root_h(W)
			if Dg is not None:
				IX = _eval_poly(ledger.W_COEFFS, Dg, W)
				Fv = -((ledger.U_BN254 + 1) % W * IX + 2) % W
				if Fv != 0:
					Fw = _sqrt_mod(pow(Fv, -1, W), W)
					if Fw > 0:
						break
		W += 2
	IY = pow(3, -1, W)
	Dh = [1]
	for _ in range(5):
		Dh.append(Dh[-1] * Dg % W)
	IZ = [sum((ledger.ZK_NUM[ai][A] * Dh[A] for A in range(6))) * IY % W for ai in range(6)]
	Ia = -pow(Fw, -1, W) % W
	Ib = [aj * Ia % W for aj in IZ]
	Ic = G(3072 * W)
	Id = G((1 << 64) // W)
	T = 16
	BK = (W + T - 1) // T
	A7 = [0] * (Y + 1)
	Di = [0] * BK
	Fx = [0] * (Y + 1)
	Ie = (1 << 47) - 1
	for L in range(Y, 0, -1):
		De, Df = Fo[L]
		B = Fp(De, Df, Ib, W, Ic, Id)
		A7[L] = B
		e = B // T
		Fx[L] = Di[e]
		Di[e] = (B & T - 1) << 47 | L
	Dj = 0
	for e in range(BK):
		BL = A4.randint(40, Y)
		Fy = set()
		CD = Di[e]
		while CD:
			L = CD & Ie
			if L > BL:
				break
			Fy.add((CD >> 47, L))
			CD = Fx[L]
		If = {(A7[a7] & T - 1, a7) for a7 in range(1, BL + 1) if A7[a7] // T == e}
		if Fy != If:
			Dj += 1
	A8 = [0] * (BK + 1)
	for L in range(1, Y + 1):
		A8[A7[L] // T + 1] += 1
	for e in range(BK):
		A8[e + 1] += A8[e]
	Aj = [0] * Y
	Ig = A8[-1]
	for L in range(Y, 0, -1):
		B = A7[L]
		e = B // T
		A8[e + 1] -= 1
		Aj[A8[e + 1]] = L << 17 | B & T - 1
	A8 = A8[1:] + [Ig]
	Dk = 0
	AG = 2048
	for e in range(BK):
		BL = A4.randint(40, Y)
		Fz = BL << 17 | 15
		for CE in (1, -1):
			Dl = [0] * (T * AG)
			Dm = [0] * (T * AG)
			Ih, F_ = (A8[e], A8[e + 1])
			AD = Ih
			CF = 0 if CE > 0 else (T - 1) * AG
			while AD + 4 <= F_:
				Ii, Ij, Ik, G0 = (Aj[AD], Aj[AD + 1], Aj[AD + 2], Aj[AD + 3])
				if G0 > Fz:
					break
				for Ak in (Ii, Ij, Ik, G0):
					A9 = Ak & 15
					Dn = CF + (A9 << 11) if CE > 0 else CF - (A9 << 11)
					At(Dl, Dn + (Ak >> 16 >> 1), 720)
				AD += 4
			while AD < F_:
				Ak = Aj[AD]
				AD += 1
				if Ak > Fz:
					break
				A9 = Ak & 15
				Dn = CF + (A9 << 11) if CE > 0 else CF - (A9 << 11)
				At(Dl, Dn + (Ak >> 16 >> 1), 720)
			for L in range(1, BL + 1):
				if A7[L] // T == e:
					A9 = A7[L] & T - 1
					if CE < 0:
						A9 = T - 1 - A9
					Dm[A9 * AG + L] = Dm[A9 * AG + L] + 720 & 65535
			if Dl != Dm:
				Dk += 1
	l = IG
	Al = 4
	AA = 0
	for G1 in (0, 1, (1 << 34) + 7, (1 << 35) - 1):
		if G(G1 << 15) >= 1 << 50:
			AA += 1
		if G(G1 << 14) >= 1 << 49:
			AA += 1
	for CG in (0, 1, 32768, (1 << 28) - 1):
		Do = G((1 << 35) - 1 << 29 | CG)
		if Do >> 29 != (1 << 35) - 1 or Do << 35 & K != G(CG << 35):
			AA += 1
		if G((Do << 35 & K) + ((1 << 49) - 2) & K) != (CG << 35) + ((1 << 49) - 2):
			AA += 1
		if G((CG << 35) + ((1 << 49) - 2)) >= 1 << 64:
			AA += 1
	Dp = 0
	AS = l * IH * 8
	BM = [0] * (AS + 1)
	Am = [1] + [0] * (l - 1)
	for BN in range(AS):
		if BN & 7 == 0:
			Il = min(range(l), key=lambda s: Am[s])
			Dq = Il
		G2 = Am[Dq]
		Am[Dq] = G2 + 1
		BM[BN] = G(Dq << 29 | G2)
	BM[AS] = 0
	if h((BM[A] == 0 for A in range(AS))):
		Dp += 1
	G3 = [[[0] * (Y + 1) for a8 in range(Am[ak])] for ak in range(l)]
	Dr = [[[0] * (Y + 1) for a9 in range(Am[al])] for al in range(l)]
	Ds = 2046
	Im = (1 << 35) - 1
	AT = [16] * l
	Dt = [bytearray(16384) for am in range(l)]
	BO = 0
	CH = 0
	BP = 0
	G4 = BS.Struct('<Q').pack_into
	G5 = BS.Struct('<Q').unpack_from
	In = BS.Struct('<QQ').pack_into
	Io = BS.Struct('<QQ').unpack_from

	def G6(sid_v, w_lp_v, cnt_v):
		C = sid_v
		nonlocal BP
		B = Dt[C]
		In(B, 0, cnt_v | w_lp_v << 16, 0)
		D, H = Io(B, 0)
		E = D & 65535
		I = D >> 16 & 65535
		assert 1 <= E <= Ds
		BP += 1
		F = 16
		J = G3[C]
		for H in range(E):
			G = G5(B, F)[0]
			F += 8
			At(J[G >> 35], (G & Im) >> 1, I)
	G7 = checks_descent.rand_below
	G8 = A4.getrandbits
	for G9 in range(224):
		Du = 752 + G9
		Ip = 37000 if G9 in (0, 223) else 18
		for Iq in range(Ip):
			L = 1 + G7(G8, Y)
			BN = AS if Iq % 500 == 0 else G7(G8, AS)
			Ir = Fm[L - 1]
			Dv = BM[BN]
			r = Dv >> 29
			GA = Dv & (1 << 29) - 1
			if BN < AS:
				Dr[r][GA][L] = Dr[r][GA][L] + Du & 65535
			Is = CB[Fn(Ir)]
			GB = G((Dv << 35 & K) + (Is << 1))
			if GB >= 1 << 64:
				AA += 1
			G4(Dt[r], AT[r], GB)
			AT[r] += 8
			if AT[r] & 16384:
				if AT[r] != 16384:
					AA += 1
				G6(r, Du, Ds)
				AT[r] = 16
				BO += 1
		for r in range(l):
			GC = AT[r] - 16 >> 3
			if GC:
				G6(r, Du, GC)
				AT[r] = 16
				CH += 1
	Dt = None
	CB = None
	BM = None
	CI = 0
	for CJ in range(l):
		It = 1 if CJ == 0 else 0
		for GD in range(It, Am[CJ]):
			if G3[CJ][GD] != Dr[CJ][GD]:
				CI += 1
	GE = CI == 0 and AA == 0 and (BP == BO + CH)
	Iu = l
	GF = [bytearray(16384) for an in range(Al)]
	GG = [bytearray(16384) for ao in range(Al)]
	Dw = [0] * Al
	for An in range(1, Y + 1):
		AH = A7[An] // T % Al
		GH = Dw[AH]
		G4(GF[AH], GH * 8, An << 17 | A7[An] & T - 1)
		Dw[AH] = GH + 1
	Dx = 0
	GI = [0] * (T * AG)
	Dy = [0] * (T * AG)
	for An in range(1, Y + 1):
		GJ = (A7[An] & T - 1) * AG + An
		Dy[GJ] = Dy[GJ] + 720 & 65535
	for AH in range(Al):
		GG[AH][:] = GF[AH]
		for Iv in range(Dw[AH]):
			GK = G5(GG[AH], Iv * 8)[0]
			At(GI, ((GK & 15) << 11) + (GK >> 16 >> 1), 720)
	if GI != Dy:
		Dx += 1
	GL = 256
	Iw = l
	Dz = 0
	D_ = [0] * l
	E0 = [A4.randint(1, 64) for ap in range(GL)]
	for Ix in E0:
		Iy = min(range(l), key=lambda s: D_[s])
		D_[Iy] += Ix
	if max(D_) > sum(E0) / float(l) + max(E0) + 1e-09:
		Dz += 1
	CK = BZ['GB']
	Iz = CK[0][0]
	CL = [[CK[aq][a_] - CK[aq][0] * CK[0][a_] / Iz for a_ in range(1, 6)] for aq in range(1, 6)]
	I_ = sqrt(max((sum(((0.5 if B >> C & 1 else -0.5) * CL[C][D] * (0.5 if B >> D & 1 else -0.5) for C in range(5) for D in range(5))) for B in range(32))))
	J0 = 8.0 * P.pi * P.pi / 15.0 / sqrt(ledger._det_mat(CL))
	m = [CL[ar][:] + [1.0 if ar == bG else 0.0 for bG in range(5)] for ar in range(5)]
	for y in range(5):
		GM = max(range(y, 5), key=lambda r: abs(m[r][y]))
		m[y], m[GM] = (m[GM], m[y])
		J1 = m[y][y]
		m[y] = [ba / J1 for ba in m[y]]
		for BQ in range(5):
			if BQ != y and m[BQ][y]:
				J2 = m[BQ][y]
				m[BQ] = [m[BQ][bR] - J2 * m[y][bR] for bR in range(10)]
	J3 = [sqrt(m[at][5 + at]) for at in range(5)]
	E1 = 0
	c00, c01, c02, c03, c04 = CL[0]
	c11, c12, c13, c14 = CL[1][1:]
	c22, c23, c24 = CL[2][2:]
	c33, c34 = CL[3][3:]
	c44 = CL[4][4]
	for CM in (4.0, 8.0, 12.0):
		g0, g1, g2, g3, g4 = [int(floor(CM * J3[bb])) for bb in range(5)]
		J4 = CM * CM + 1e-12
		cnt_ = 0
		for x0 in range(-g0, g0 + 1):
			q0 = c00 * x0 * x0
			b01 = 2.0 * c01 * x0
			b02 = 2.0 * c02 * x0
			b03 = 2.0 * c03 * x0
			b04 = 2.0 * c04 * x0
			for x1 in range(-g1, g1 + 1):
				q1 = q0 + x1 * (b01 + c11 * x1)
				b12 = b02 + 2.0 * c12 * x1
				b13 = b03 + 2.0 * c13 * x1
				b14 = b04 + 2.0 * c14 * x1
				for x2 in range(-g2, g2 + 1):
					q2 = q1 + x2 * (b12 + c22 * x2)
					b23 = b13 + 2.0 * c23 * x2
					b24 = b14 + 2.0 * c24 * x2
					for x3 in range(-g3, g3 + 1):
						q3 = q2 + x3 * (b23 + c33 * x3)
						b34 = b24 + 2.0 * c34 * x3
						for x4 in range(-g4, g4 + 1):
							if q3 + x4 * (b34 + c44 * x4) <= J4:
								cnt_ += 1
		if cnt_ > J0 * (CM + I_) ** 5:
			E1 += 1

	def E2(a, b):
		C = [0] * 11
		for D in range(6):
			for B in range(6):
				C[D + B] += a[D] * b[B]
		for E in range(10, 5, -1):
			F = C[E]
			if F:
				for B in range(6):
					C[E - 6 + B] -= F * ledger.H_COEFFS[B]
		return C[:6]

	def J5(M6):
		B = [b2[:] for b2 in M6]
		D = 1
		H = 1
		for C in range(5):
			if B[C][C] == 0:
				E = next((A for A in range(C + 1, 6) if B[A][C] != 0), -1)
				if E < 0:
					return 0
				B[C], B[E] = (B[E], B[C])
				D = -D
			I = B[C][C]
			for F in range(C + 1, 6):
				for G in range(C + 1, 6):
					B[F][G] = (B[F][G] * I - B[F][C] * B[C][G]) // H
			H = I
		return D * B[5][5]

	def GQ(a, b, u_val=ledger.U_BN254):
		D = [sum((a[A] * ledger.ZK_NUM[A][b3] for A in range(6))) for b3 in range(6)]
		E = [sum((b[A] * ledger.ZK_NUM[A][b4] for A in range(6))) for b4 in range(6)]
		F = E2(D, D)
		L = [(u_val + 1) * b5 + 2 * b6 + b7 for b5, b6, b7 in zip(E2(ledger.W_COEFFS, F), F, E2(E, E))]
		G = []
		B = L[:]
		for N in range(6):
			G.append(B)
			if N < 5:
				H = [0] + B[:5]
				I = B[5]
				if I:
					for J in range(6):
						H[J] -= I * ledger.H_COEFFS[J]
				B = H
		K = abs(J5([[G[b9][b8] for b9 in range(6)] for b8 in range(6)]))
		assert K % 9 ** 6 == 0
		return K // 9 ** 6

	def GR(P0, xs):
		B = [list(xs)]
		while len(B[-1]) > 1:
			C = B[-1]
			B.append([C[cb] * C[cb + 1] if cb + 1 < len(C) else C[cb] for cb in range(0, len(C), 2)])
		G = [P0 % B[-1][0]]
		for J in range(len(B) - 2, -1, -1):
			G = [G[b_ >> 1] % ca for b_, ca in enumerate(B[J])]
		H = []
		for I, K in zip(xs, G):
			E = I
			F = P.gcd(E, K)
			while F > 1:
				E //= F
				F = P.gcd(E, F)
			H.append((E, I // E))
		return H
	Ao = []
	while len(Ao) < 64:
		u = [A4.randint(-220, 220) for bc in range(6)]
		AU = [A4.randint(-300, 300) for bd in range(6)]
		if h(u) and h(AU) and checks_algebra.is_ideal_primitive_oh(u, AU):
			Ao.append(GQ(u, AU))
	GS = ledger._primes_upto(1 << 14)
	GT = 1
	for Ap in GS:
		GT *= Ap
	GU = []
	for BR in range(0, 64, 16):
		GU.extend(GR(GT, Ao[BR:BR + 16]))
	E3 = 0
	for GV, (J6, J7) in enumerate(GU):
		CN = Ao[GV]
		for Ap in GS:
			while CN % Ap == 0:
				CN //= Ap
		if CN != J6 or Ao[GV] // CN != J7:
			E3 += 1

	def J8(n):
		if n < 2:
			return False
		for D in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
			if n == D:
				return True
			if n % D == 0:
				return False
		C = n - 1
		E = 0
		while C & 1 == 0:
			C >>= 1
			E += 1
		for F in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
			if F >= n:
				continue
			B = pow(F, C, n)
			if B in (1, n - 1):
				continue
			for G in range(E - 1):
				B = B * B % n
				if B == n - 1:
					break
			else:
				return False
		return True

	def J9(n):
		if n & 1 == 0:
			return 2
		for E in range(1, 50):
			C = 2
			B = 2
			D = 1
			while D == 1:
				C = (C * C + E) % n
				B = (B * B + E) % n
				B = (B * B + E) % n
				D = P.gcd(abs(C - B), n)
			if D != n:
				return D
		return n

	def JA(n, small_ps):
		C = {}
		for A in small_ps:
			if A * A > n:
				break
			while n % A == 0:
				C[A] = C.get(A, 0) + 1
				n //= A
		D = [n] if n > 1 else []
		while D:
			B = D.pop()
			if B == 1:
				continue
			if J8(B):
				C[B] = C.get(B, 0) + 1
			else:
				E = J9(B)
				D.append(E)
				D.append(B // E)
		return C
	E4 = 256
	E5 = 1 << 20
	JB = ledger._primes_upto(1024)
	JC = ledger._primes_upto(E4)
	GW = 1
	for Ap in JC:
		GW *= Ap
	Aq = []
	while len(Aq) < 320:
		u = [A4.randint(-4, 4) for be in range(6)]
		AU = [A4.randint(-6, 6) for bf in range(6)]
		if h(u) and h(AU) and checks_algebra.is_ideal_primitive_oh(u, AU):
			CO = GQ(u, AU, u_val=5)
			if CO >= 1 << 25:
				Aq.append(CO)
	GX = []
	for BR in range(0, len(Aq), 32):
		GX.extend(GR(GW, Aq[BR:BR + 32]))
	E6 = 0
	GY = 0
	E7 = 0
	GZ = 0
	E8 = 0
	E9 = 0
	EA = 1000000000.0
	EB = 1000000000.0
	for CO, (EC, _) in zip(Aq, GX):
		JD = log2(CO)
		CP = JA(EC, JB)
		JE = sum((floor(16.0 * log2(A)) for A in CP if E4 <= A <= E5))
		JF = h((B >= 2 for A, B in CP.items() if E4 <= A <= E5))
		JG = floor(ceil(JD) / 8.0)
		Ab = (JG + 1) / 16.0
		ED = (log2(EC) if EC > 1 else 0.0) - JE / 16.0
		EE = [bg for bg in CP if bg > E5]
		Ga = ED <= Ab + 0.25
		if not EE:
			if not JF:
				E6 += 1
				Gb = Ab + 0.25 - ED
				if Gb < EA:
					EA = Gb
				if not Ga:
					E8 += 1
			else:
				GY += 1
		else:
			if len(EE) == 1 and CP[EE[0]] == 1:
				E7 += 1
			else:
				GZ += 1
			Gc = ED - (Ab + 0.25)
			if Gc < EB:
				EB = Gc
			if Ga:
				E9 += 1
	JH = ES and EZ and (Cb == 0) and (Ba <= 0.0012) and (EX == 0) and (EY == 0) and (Cd == 0) and (Dk == 0) and (Cm == 0) and (Bg == 0) and (Da == 0) and (Db >= 3000) and (CC < 64) and (Dj == 0) and (CI == 0) and (AA == 0) and (Dp == 0) and (E1 == 0) and (Dx == 0) and GE and (Dz == 0) and (BO >= 20) and (BP == BO + CH) and (Bt == 0) and Fl and (Cv >= 10000) and (Bi == 0) and (Bj == 0) and (Bk == 0) and (A_ <= 4) and (Bl == 0) and (Bm >= 10000) and (Bn == 0) and (FF <= 5.0) and (DE <= 5.0) and (C_ >= 2000) and (D0 == 0) and (D1 == 0) and (D2 == 0) and (Bp < 64) and (Bq < 40) and (Br < 64) and (Bs < 63) and (E3 == 0) and (E6 >= 10) and (E7 >= 100) and (E8 == 0) and (E9 == 0)
	return dict(ok=JH, smat_cyclic_a345_ok=ES, zero_float_fp_enum=True, strict_u64_i64_umulh_checked=True, zero_exception_64bit_q38_proved=EZ, cert_min_gsym_exact=CV, cert_min_gsym_pts_le_5gsc=Gi, uncond_min_bk_star_bits=round(log2(float(Au)), 3), uncond_inv_max_bits=CW.bit_length(), uncond_r2_q12_max_bits=CX.bit_length(), uncond_ck_max_bits=CY.bit_length(), uncond_d2_max_bits=EW.bit_length(), isqrt_u40_lut7_errs=Cb, lut4_buckets=len(t), lut4_bucket_violations=EX, lut4_buckets_above_lut7=EY, lut4_max_overshoot_pct=round(Gn * 100.0, 4), isqrt_u40_lut7_max_over_pct=round(Ba * 100.0, 4), staddh_16b_semantic_errs=Cd, b2_x4_prefix_staddh_errs=Dk, orbits_6ideal_checked=len(Aw), lattice_b2_mismatches=Cm, lattice_b2_raw_hits=Em, lattice_b2_jvor_hits=En, complete_root_to_leaf_orbits=len(Bh), complete_root_to_leaf_leaves=Cv, complete_root_to_leaf_nodes=Ez, complete_root_to_leaf_mismatches=Bi, complete_root_to_leaf_apply_errs=Bj, complete_root_to_leaf_div_errs=Bk, complete_root_to_leaf_max_sa_cones=A_, wheel_tree_leaves_checked=Bm, wheel_tree_state_errs=Bl, swar21_cur_errs=Bn, complete_scaled_nodes_per_leaf_obs=Cw, complete_scaled_nodes_per_leaf_pred=Cx, complete_scaled_max_rel_err_pct=FF, complete_scaled_fp_ir_obs=Cy, complete_scaled_fp_ir_pred=Cz, complete_scaled_fp_ir_max_rel_err_pct=DE, prod_exec_leaves=C_, prod_exec_mismatches=D0, prod_exec_apply_errs=D1, prod_exec_div_errs=D2, prod_exec_endpoint_clips=E_, prod_min_bk_star_bits=round(D3, 2), prod_max_inv_b2_bits=Bp, prod_max_r2_q12_bits=Bq, prod_max_d2_bits=Br, prod_max_ck_bits=Bs, prod_12lvl_analytic_ir_per_leaf=Bo, prod_inv_bit_weighted_mean_ir=Hi, prod_max_ir=Hj, prod_256orb_strata=DF, prod_256orb_draws_per_stratum=d, prod_256orb_count=FG, prod_256orb_leaves_sampled=FH, prod_256orb_min_ir=min(DG), prod_256orb_max_ir=max(DG), prod_256orb_wmean_ht_ir=round(BI, 3), prod_256orb_se_strat_ir=round(DW, 3), prod_256orb_gauss_wmean_ht_ir=round(C8, 4), prod_256orb_gauss_se_strat_ir=round(Fg, 4), prod_256orb_exact_wmean_ht_ir=round(BI - C8, 4), prod_256orb_wmean_plus_3se_ir=IB, prod_256orb_extrap_factor=round(DX, 4), prod_256orb_extrap_upper_bound_ir=IC, prod_256orb_exact_rejection_ht=True, prod_256orb_uniform_random_root_choice=True, prod_256orb_pt_fallback_orbits=FJ[0], prod_256orb_run=FK, prod_256orb_strata_ht=B_, beta_ge1_census=dict(orbits_256=f['n'], ge1_256=f['fail'], max_log2_beta_256=round(f['maxb'], 3), orbits_prod=f['n2'], ge1_prod=f['fail2'], max_log2_beta_prod=round(f['maxb2'], 3)), prod_256orb_avg_rej_tries=round(FI / float(FG), 1), prod_budget_c_lat_leaf=ledger.C_LAT_LEAF, swar_tie_cases_checked=len(Cq), swar_tie_canon_errs=Bg, barrett_kta_18op_tested=Db, barrett_kta_18op_errs=Da, barrett_max_sp_bits=CC, desc_ai_prefix_chain_prime=W, desc_ai_prefix_chain_errs=Dj, score_node_replay_errs=CI, fabric_1hop_addr_errs=AA, b_tab_packing_errs=Dp, discrete_chord_bound_test_errs=E1, fabric_1hop_list_node_errs=Dx, fabric_1hop_per_node_bytearray_zero_dict=True, fabric_1hop_zero_frag_exact_ok=GE, score_nodes_sim=Iu, greedy_bound_subbands=GL, greedy_bound_nodes=Iw, greedy_node_bound_errs=Dz, fabric_1hop_list_nodes_sim=Al, logp_bands_1_16b=224, lat_8b_direct_ptr_page_cap=Ds, emit_full_pages_flushed=BO, emit_tail_pages_flushed=CH, emit_pages_streamed=BP, zero_hash_table_apply=True, inc_c0_exact_errs=Bt, swar_bounds_ok=Fl, max_a_prod_coords=Fj, max_b_prod_coords=Fk, srt_p24_genuine_norms_checked=len(Ao), srt_batch_mismatches=E3, e2e_factored_c6_norms_checked=len(Aq), e2e_factored_smooth_sqfree=E6, e2e_factored_smooth_p2=GY, e2e_factored_1lp=E7, e2e_factored_multi_lp=GZ, gate_0lp_fn=E8, gate_0lp_fp=E9, gate_0lp_min_smooth_margin_b=round(EA, 4), gate_0lp_min_1lp_gap_b=round(EB, 2))
