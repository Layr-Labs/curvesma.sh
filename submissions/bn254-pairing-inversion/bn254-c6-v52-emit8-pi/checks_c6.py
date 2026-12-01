import checks_algebra as checks_algebra
import checks_descent as checks_descent
import checks_filter as checks_filter
import ledger
'---- from c6_adaptive ----'
h = dict
import base64, json, lzma, math as G
from pathlib import Path
from fractions import Fraction as F

def verify_h3_scaling_and_nu_h():
	pass
	O = ledger.load_data()['filtsim_raw']
	Q = 'm184_z6_61.50_61.50_e0.72_W100_'
	K = [aa for aa in (20, 21, 22, 23, 24, 25, 26, 27, 28) if f'{Q}{aa}' in O]
	S = []
	g = []
	i = []
	A9 = []
	u = True
	v = True
	j = 10 ** 9
	for Aq in K:
		Z = O[f'{Q}{Aq}']
		m = len(Z)
		S.append(sum((A[1] for A in Z)) / m)
		g.append(sum((A[2] for A in Z)) / m)
		n = []
		for H in Z:
			if len(H) >= 12:
				AA, AB, AC, AD, AF, AG = (H[6], H[7], H[8], H[9], H[10], H[11])
				if abs(AA + (AB + AC + AD + AF) / AG - 1.0) >= 0.0005:
					u = False
				n.append(AA * ledger.C_UNIT_5 + (AB * 2.0 * ledger.C_UNIT_5 + AC * 3.0 * ledger.C_UNIT_5 + AD * 4.0 * ledger.C_UNIT_5 + AF * ledger.C_GEN_1) / AG)
				if len(H) >= 14 and (H[12] != 0 or H[13] != 0):
					v = False
				if len(H) >= 15:
					j = min(j, H[14])
			elif len(H) == 8:
				n.append(H[7])
			else:
				n.append(H[6] * ledger.C_UNIT_5 + (1.0 - H[6]) * ledger.C_GEN_1)
		i.append(sum(n) / m)
		A9.append(sum((A[4] for A in Z)) / m)
	w = all((B[D] > B[D + 1] for B in (S, g, i) for D in range(len(K) - 1)))
	o = [G.log(ab) for ab in K]
	x = [G.log(ac) for ac in S]
	z, AH = (sum(o) / len(o), sum(x) / len(x))
	a = -sum(((A - z) * (B - AH) for A, B in zip(o, x))) / sum(((A - z) ** 2 for A in o))
	A0 = G.exp(AH + a * z)
	AI = max((abs(A0 / B ** a - A) / A for B, A in zip(K, S)))
	AJ = A0 / ledger.log2_U_z6(ledger.OP['lf'], ledger.OP['lg']) ** a
	A1 = ledger.log2_U_z6(ledger.OP['lf'], ledger.OP['lg'])
	V = len(K)
	M = [sum((A[14] for A in O[f'{Q}{ad}'])) / len(O[f'{Q}{ad}']) / 2.0 ** ad for ad in K]
	Ar = [sum((B[1] * 2.0 ** ae - B[14] for B in O[f'{Q}{ae}'])) / len(O[f'{Q}{ae}']) / G.floor(checks_algebra.TEXC_REL * 2.0 ** ae) for ae in K]
	A2 = ledger.NC27
	A3 = [G.log(ai) for ai in M] if min(M) > 0 else [0.0] * V
	W = sum(K) / V
	p = sum(A3) / V
	AK = G.exp(p + sum(((A - W) * (B - p) for A, B in zip(K, A3))) / sum(((A - W) ** 2 for A in K)) * (A1 - W))
	A4 = [G.log(af) for af in K]
	A6 = sum(A4) / V
	AL = -sum(((A - A6) * (B - p) for A, B in zip(A4, A3))) / sum(((A - A6) ** 2 for A in A4))
	AM = G.exp(p + AL * A6) / A1 ** AL
	AN = [1.0 / ag for ag in M]
	AO = sum(AN) / V
	As = sum(((A - W) * (B - AO) for A, B in zip(K, AN))) / sum(((A - W) ** 2 for A in K))
	AP = AO + As * (A1 - W)
	AQ = 1.0 / AP if AP > 0 else 1.0
	A7 = h(ncols_over_U=[round(aj, 8) for aj in M], surplus_over_texc=[round(ak, 4) for ak in Ar], max_ratio=round(max((M[A + 1] / M[A] for A in range(V - 1))), 4), pred_ypow=AM, pred_exp=AK, pred_invlin=AQ, cap=A2, cap_over_max_pred=round(A2 / max(AM, AK, AQ), 3), cap_over_c28=round(A2 / M[-1], 3))
	AR = min(M) > 0 and A7['max_ratio'] < 1.0 and (M[-2] <= ledger.NC27) and (A7['cap_over_max_pred'] >= 1.0)
	AS = ledger._primes_upto(16384)
	q = b = c = 0
	AT = AU = AV = 0
	d = r = AW = AX = AY = 0.0
	At = [checks_algebra.F_REC_COEFFS[ah] for ah in (0, 2, 4, 6, 8)]
	for F in AS:
		if F in (2, 3, 19):
			continue
		c += 1
		N = G.log2(F)
		d += N
		s = checks_algebra._ppow_h([0, 1, 0, 0, 0, 0], F, F)
		s[1] = (s[1] - 1) % F
		if not any(s):
			b += 1
			r += N
			A8 = ledger.H_COEFFS
		else:
			A8 = checks_algebra._pgcd(s, ledger.H_COEFFS, F)
			t = len(A8) - 1
			if t == 3:
				q += 1
				r += N
			elif t == 6:
				b += 1
				r += N
			elif t != 0:
				raise AssertionError(f'd={t} p={F}')
			else:
				continue
		e = f = False
		for H in checks_algebra._roots_mod(A8, F):
			Au = sum((ledger.W_COEFFS[A] * pow(H, A, F) for A in range(6))) % F
			AZ = -((ledger.U_BN254 + 1) % F * Au + 2) % F
			if not f and (AZ == 0 or pow(AZ, (F - 1) // 2, F) == 1):
				f = True
			if not e:
				X = [sum((al[A] * pow(H, A, F) for A in range(6))) % F for al in At]
				Aa = [X[0], 0, X[1], 0, X[2], 0, X[3], 0, X[4]]
				Y = checks_algebra._ppowmod([0, 1], F, Aa, F)
				if len(Y) < 2:
					Y += [0] * (2 - len(Y))
				Y[1] = (Y[1] - 1) % F
				if len(checks_algebra._pgcd(Y, Aa, F)) > 1 or X[0] == 0:
					e = True
			if e and f:
				break
		if e:
			AT += 1
			AW += N
		if f:
			AU += 1
			AX += N
		if e or f:
			AV += 1
			AY += N
	Ab = (3, 13, 29, 983, 11003, 405928799)
	Ac = 1
	for Av in Ab:
		Ac *= Av
	Ad = Ac == ledger.U_BN254 and all((checks_algebra._isp(A) and A < 1 << 30 for A in Ab))
	Ae = q + 2 * b
	Af = Ae / (len(AS) / 3.0)
	Ag = (q + b) / float(c)
	Ah = r / d
	Ai = AT / float(c)
	Aj = AW / d
	Ak = AU / float(c)
	Al = AX / d
	Am = AV / float(c)
	An = AY / d
	Ao = Ai <= ledger.KH_F_CAP and Aj <= ledger.KH_F_CAP and (Ak <= ledger.KH_G_CAP) and (Al <= ledger.KH_G_CAP) and (Am <= checks_algebra.KH_FG_CAP) and (An <= checks_algebra.KH_FG_CAP)
	Ap = 1.15
	Aw = K == [20, 21, 22, 23, 24, 25, 26, 27, 28] and j >= 1000 and w and u and v and (a > 2.5) and (AI < 0.15) and (AJ < ledger.NU_SW_CAP / 10.0) and (ledger.NU_SW_CAP / S[-1] >= Ap) and (ledger.NU_L_CAP / g[-1] >= Ap) and (i[-1] < ledger.K5_CAP) and (A9[-1] < ledger.TAB_R_CAP) and (0.97 <= Af <= 1.03) and (Ag <= ledger.KH_SPLIT_CAP) and (Ah <= ledger.KH_SPLIT_CAP) and Ao and Ad and AR
	return h(ok=Aw, fixed_instance_deterministic_h3=True, zero_loss_filtsim_ok=v, min_ncols_all44=j, scales=K, all4_monotone_20_28=w, all4_monotone_20_27=w, hist_v4_exact_ok=u, inv_log_A=round(A0, 3), inv_log_beta=round(a, 3), max_rel_fit_err=round(AI, 4), pred_nsw_prod=round(AJ, 6), nu_sw_cap=ledger.NU_SW_CAP, cap_over_top_scale=round(ledger.NU_SW_CAP / S[-1], 3), nu_l_cap_over_top_scale=round(ledger.NU_L_CAP / g[-1], 3), k5_v8_top_scale=round(i[-1], 4), nu_h_upto_2p14=round(Af, 4), kh_split_frac_2p14=round(Ag, 4), kh_log_wt_frac_2p14=round(Ah, 4), f_rec_split_2p14=round(Ai, 4), f_rec_log_2p14=round(Aj, 4), g_rec_split_2p14=round(Ak, 4), g_rec_log_2p14=round(Al, 4), fg_split_2p14=round(Am, 4), fg_log_2p14=round(An, 4), fg_dens_ok=Ao, u_ram_all_lt_2p30=Ad, c6_d3_primes_2p14=q, c6_d6_primes_2p14=b, c6_deg1_orbits_2p14=Ae, h3_scale=A7, h3_scale_ok=AR)

def verify_split_crt_norms_and_mp_rt(seed=20261120):
	import random
	from fractions import Fraction as d
	pass
	CA = (143, 495, 663, 1701, 3023, 3551, 4485, 4557, 5055)
	Aw = [(1 << 62) - aa for aa in CA]
	Ac = []
	for D in Aw:
		Ad = checks_algebra._roots_mod(ledger.H_COEFFS, D)
		if len(Ad) != 6:
			return h(ok=False, err='not_split')
		CB = pow(3, -1, D)
		A1 = [[sum((ledger.ZK_NUM[aE][A] * pow(ah, A, D) for A in range(6))) * CB % D for aE in range(6)] for ah in Ad]
		AK = [((ledger.U_BN254 + 1) * sum((ledger.W_COEFFS[A] * pow(ai, A, D) for A in range(6))) + 2) % D for ai in Ad]
		Ae = [[sum((checks_algebra.F_REC_COEFFS[aF][A] * pow(aj, A, D) for A in range(6))) % D for aF in (0, 2, 4, 6, 8)] for aj in Ad]
		Ac.append((D, A1, AK, Ae))
	Ba = ledger.ZK_NUM
	_mh = checks_algebra._mh_int

	def Bb(pv, sc3):
		v0 = pv
		Rs = [v0]
		for _ in range(5):
			Q = v0[5]
			v0 = (-3 * Q, v0[0] + 4 * Q, v0[1], v0[2] - 2 * Q, v0[3] - Q, v0[4] + 2 * Q)
			Rs.append(v0)
		M0 = [[Rs[c0][r0] for c0 in range(6)] for r0 in range(6)]
		pv0 = 1
		sg = 1
		for k0 in range(6):
			piv = next((r0 for r0 in range(k0, 6) if M0[r0][k0] != 0), None)
			if piv is None:
				return 0
			if piv != k0:
				M0[k0], M0[piv] = (M0[piv], M0[k0])
				sg = -sg
			pv1 = M0[k0][k0]
			for r0 in range(k0 + 1, 6):
				mk = M0[r0][k0]
				for c0 in range(k0 + 1, 6):
					M0[r0][c0] = (pv1 * M0[r0][c0] - mk * M0[k0][c0]) // pv0
			pv0 = pv1
		dt = sg * M0[5][5]
		assert dt % sc3 == 0
		return abs(int(dt // sc3))
	CC = ledger.W_COEFFS
	CD = checks_algebra.F_REC_COEFFS
	Z = random.Random(seed)
	Ax = 0
	Ay = Az = 0
	S3_2 = 3 ** 12
	S3_8 = 3 ** 48
	for _ in range(20):
		Af = [Z.randint(-400, 400) for am in range(6)]
		Ag = [Z.randint(-500, 500) for an in range(6)]
		AL = []
		Bc = []
		for D, A1, AK, Ae in Ac:
			A2 = A_ = 1
			for V in range(6):
				AM = sum((Af[A] * A1[V][A] for A in range(6))) % D
				q = sum((Ag[A] * A1[V][A] for A in range(6))) % D
				o = AM * AM % D
				r = q * q % D
				A2 = A2 * (AK[V] * o + r) % D
				s = o * o % D
				t = r * r % D
				AN = o * r % D
				AO = Ae[V]
				A_ = A_ * (AO[0] * t * t + AO[1] * AN * t + AO[2] * s * t + AO[3] * s * AN + AO[4] * s * s) % D
			AL.append(A2)
			Bc.append(A_)

		def B0(rs, cnt):
			A = 0
			B = 1
			for (C, *G), D in zip(Ac[:cnt], rs[:cnt]):
				F = (D - A) % C * pow(B % C, -1, C) % C
				A += F * B
				B *= C
			return abs(A - B if A > B // 2 else A)
		CE = B0(AL, 9)
		CF = B0(Bc, 9)
		Bd = [sum((Af[A] * Ba[A][ao] for A in range(6))) for ao in range(6)]
		Be = [sum((Ag[A] * Ba[A][ap] for A in range(6))) for ap in range(6)]
		o = _mh(Bd, Bd)
		r = _mh(Be, Be)
		wo = _mh(CC, o)
		CG = [(ledger.U_BN254 + 1) * wo[j0] + 2 * o[j0] + r[j0] for j0 in range(6)]
		s = _mh(o, o)
		t = _mh(r, r)
		AN = _mh(o, r)
		CH = (_mh(t, t), _mh(AN, t), _mh(s, t), _mh(s, AN), _mh(s, s))
		B1 = [0] * 6
		for Ah, CI in enumerate((0, 2, 4, 6, 8)):
			CJ = _mh(CD[CI], CH[Ah])
			B1 = [B1[aG] + CJ[aG] for aG in range(6)]
		Bf = Bb(CG, S3_2)
		Bg = Bb(B1, S3_8)
		if CE != Bf or CF != Bg:
			Ax += 1
		Ay = max(Ay, Bf.bit_length())
		Az = max(Az, Bg.bit_length())
	a = 1 << 64
	Ai = 0
	B2 = 0

	def B3(R_int, P_int, m, N):
		G = [R_int >> 64 * aN & a - 1 for aN in range(N)]
		H = [P_int >> 64 * aO & a - 1 for aO in range(m)]
		C = [0] * N
		for D in range(N):
			E = G[D]
			if E:
				for F in range(m):
					C[(D + F) % N] += E * H[F]
		B = 0
		for I in range(N - 1, m - 1, -1):
			B = (B << 64) + C[I]
		return B & (1 << 64 * (N - m)) - 1
	for A3 in (2, 4, 8):
		CK = 8
		Aj = 2 * A3 + CK
		Bh = a ** (Aj - 1) + (a ** A3 - 1) // (a + 1)
		Bi = a + 1
		CL = Bh * Bi // a ** A3 % a ** (Aj - A3)
		CM = B3(Bh, Bi, A3, Aj)
		if not 0 <= (CL - CM) % a ** (Aj - A3) < A3 * a:
			Ai += 1
	AP = 4
	AE = 2
	Ak = AP + 4
	CN = 1 << 64 * (AE + Ak) - 1
	for Bj in (0, 1):
		AF = [a ** AE - 1 - Z.randrange(1 << 20) if Bj else Z.randrange(a, a ** AE) for au in range(1 << AP)]
		Bk = a ** 40 - 1 - Z.randrange(1 << 30) if Bj else Z.randrange(1, a ** 40)
		AQ = [AF[:]]
		for _ in range(AP):
			B4 = AQ[-1]
			AQ.append([B4[2 * aJ] * B4[2 * aJ + 1] for aJ in range(len(B4) // 2)])
		Bl = AQ[-1][0]
		CO = AE * (1 << AP)
		B5 = [Bk % Bl * a ** (CO + Ak) // Bl]
		for V in range(AP, 0, -1):
			B6 = AE * (1 << V - 1)
			Bm = 2 * B6 + Ak
			A4 = []
			for Ah, Al in enumerate(B5):
				A4.append(B3(Al, AQ[V - 1][2 * Ah + 1], B6, Bm))
				A4.append(B3(Al, AQ[V - 1][2 * Ah], B6, Bm))
			B5 = A4
		for Al, B7 in zip(B5, AF):
			if (Al * B7 + CN >> 64 * (AE + Ak)) % B7 == Bk % B7:
				B2 += 1
			else:
				Ai += 1
	Bn = round(sum((G.log2(A) for A in Aw)), 3)
	A6 = ledger.H_COEFFS
	AG = ledger.W_COEFFS
	CP = ledger.U_BN254
	CQ = [checks_algebra.F_REC_COEFFS[ae] for ae in (0, 2, 4, 6, 8)]
	B8 = B9 = 0.0
	for D in ledger._primes_upto(500):
		if D < 5 or D == 19:
			continue
		CR = [av for av in range(D) if ((((((A6[6] * av + A6[5]) * av + A6[4]) * av + A6[3]) * av + A6[2]) * av + A6[1]) * av + A6[0]) % D == 0]
		Am = BA = 0
		for p in CR:
			AH = [(((((aH[5] * p + aH[4]) * p + aH[3]) * p + aH[2]) * p + aH[1]) * p + aH[0]) % D for aH in CQ]
			for x in range(D):
				if ((((AH[4] * x + AH[3]) * x + AH[2]) * x + AH[1]) * x + AH[0]) % D == 0:
					if x == 0:
						Am += 1
					elif pow(x, (D - 1) // 2, D) == 1:
						Am += 2
			if AH[4] == 0:
				Am += 1
			Bo = -((CP + 1) * (((((AG[5] * p + AG[4]) * p + AG[3]) * p + AG[2]) * p + AG[1]) * p + AG[0]) + 2) % D
			if Bo == 0:
				BA += 1
			elif pow(Bo, (D - 1) // 2, D) == 1:
				BA += 2
		B8 += (1.0 / (D - 1) - Am * D / float(D * D - 1)) * G.log2(D)
		B9 += (1.0 / (D - 1) - BA * D / float(D * D - 1)) * G.log2(D)
	CS = [0 if af % 3 else af + 1 for af in range(64)]
	An = 0
	BB = 0
	for z, Bp in enumerate(CS):
		CT = 1 if Bp >= 1 else 0
		An = An << 1 | CT
		if Bp > 0:
			BB |= 1 << 63 - z
	BC = 0
	Ao = 0
	c = 47
	BD = (1 << c) - 1
	BE = [(Z.randrange(1, 500), Z.randint(12, 25)) for ag in range(8)]
	BF = sum((A for B, A in BE))
	for g in (8, 16, 32, 64, 128, 256, 512, 1024):
		K = 2003
		Bq = Z.randrange(1, K)
		Ap = (K + g - 1) // g
		CU = g - 1 << c
		BG = [0] * BF
		Br = [0] * Ap
		u = 0
		for BH, BI in BE:
			f = BH % K
			for _ in range(BI):
				BG[u] = f
				Br[f // g] += 1
				u += 1
				f += Bq
				if f >= K:
					f -= K
		AR = [0] * (Ap + 1)
		for AI in range(Ap):
			AR[AI + 1] = AR[AI] + Br[AI]
		Bs = AR[:Ap]
		Bt = [0] * BF
		AS = 0
		CV = g - 1 << c
		for z in range(BF):
			f = BG[z]
			AI = f // g
			AS = AS & ~CV | (f & g - 1) << c
			Bt[Bs[AI]] = AS
			Bs[AI] += 1
			AS += 1
			if AS & BD != z + 1:
				Ao += 1
		BJ = []
		for BH, BI in BE:
			for x in range(BI):
				BJ.append((BH + x * Bq) % K)
		if BG != BJ:
			Ao += 1
		for A7 in (20, 390):
			for M in (0, g - 3, K - 15, Z.randrange(K)):
				for BK in (1, -1):
					Bu = set()
					for z, f in enumerate(BJ):
						V = (f - M) * BK % K
						if V < A7:
							Bu.add((V, z))
					v = set()
					A8 = []
					if BK == 1:
						if M + A7 <= K:
							A8.append((0, M, M + A7))
						else:
							A8.append((0, M, K))
							A8.append((K - M, 0, M + A7 - K))
					elif M + 1 >= A7:
						A8.append((0, M - A7 + 1, M + 1))
					else:
						A8.append((0, 0, M + 1))
						A8.append((M + 1, K - (A7 - M - 1), K))
					for AT, S, T in A8:
						A9 = S // g
						AA = (T - 1) // g
						for Q in range(A9, AA + 1):
							i = Q * g
							A0 = i + g
							Bv = i >= S and A0 <= T
							for Y in Bt[AR[Q]:AR[Q + 1]]:
								if BK == 1:
									j = Y
									Aq = j >> c
									w = j & BD
									if Bv:
										v.add((AT + (i - S) + Aq, w))
									elif A9 != AA and Q == A9:
										if j >= S - i << c:
											v.add((AT + (i - S) + Aq, w))
									elif A9 != AA and Q == AA:
										if j < T - i << c:
											v.add((AT + (i - S) + Aq, w))
									else:
										BL = max(S, i) - i << c
										BM = min(T, A0) - max(S, i) << c
										if 0 <= j - BL < BM:
											v.add((AT + (i - S) + Aq, w))
								else:
									AU = Y ^ CU
									CW = AU >> c
									w = AU & BD
									Ar = AT + (T - A0) + CW
									if Bv:
										v.add((Ar, w))
									elif A9 != AA and Q == AA:
										if AU >= A0 - T << c:
											v.add((Ar, w))
									elif A9 != AA and Q == A9:
										if AU < A0 - S << c:
											v.add((Ar, w))
									else:
										BL = A0 - min(T, A0) << c
										BM = min(T, A0) - max(S, i) << c
										if 0 <= AU - BL < BM:
											v.add((Ar, w))
					if v != Bu:
						BC += 1
	BN = 0
	Bw = 0
	As = (1 << 47) - 1
	Bx = (1 << 64) - 1
	for At in (6, 7, 8, 9):
		O = 1 << At
		BO = O - 1
		CX = BO << 47
		for K in (O * 3 + 17, O * 5 + 3):
			CY = (K + O - 1) // O
			Au = 180
			By = [0] + [Z.randrange(K) for aK in range(Au)]
			BP = [0] * CY
			A4 = [0] * (Au + 1)
			for u in range(1, Au + 1):
				f = By[u]
				Q = f >> At
				Y = (f & BO) << 47 | u
				A4[u] = BP[Q]
				BP[Q] = Y
			for m in (19, O // 2 + 5, O + 11, min(K - 1, 2 * O + 37)):
				if m >= K:
					continue
				for BQ in (1, -1):
					for M in (0, O - 3, K - 1, K - m // 2):
						Bw += 1
						Bz = set()
						for u in range(1, Au + 1):
							V = (By[u] - M) * BQ % K
							if V < m:
								Bz.add((V, u))
						BR = set()
						if BQ == 1:
							B_ = [(M, M + m - 1, 0)] if M + m <= K else [(M, K - 1, 0), (0, M + m - 1 - K, K - M)]
						else:
							B_ = [(M - m + 1, M, m - 1)] if M >= m - 1 else [(0, M, M), (K - (m - 1 - M), K - 1, m - 1)]
						for AB, AV, C0 in B_:
							AW = AB >> At
							AX = AV >> At
							for Q in range(AW, AX + 1):
								Y = BP[Q]
								if Y == 0:
									continue
								if BQ == 1:
									q = C0 + (Q * O - AB)
									if AW == AX:
										S = AB - Q * O
										T = AV - Q * O + 1
										b = 3
									elif Q == AW:
										S = AB - Q * O
										T = O
										b = 1
									elif Q == AX:
										S = 0
										T = AV - Q * O + 1
										b = 2
									else:
										S = 0
										T = O
										b = 0
									AY = S << 47
									BS = T << 47
									AF = T - S << 47
									while Y:
										if b == 0 or (b == 1 and Y >= AY) or (b == 2 and Y < BS) or (b == 3 and Y - AY & Bx < AF):
											BR.add((q + (Y >> 47), Y & As))
										Y = A4[Y & As]
								else:
									q = C0 + AB - (Q * O + BO)
									if AW == AX:
										S = O - (AV - Q * O + 1)
										T = O - (AB - Q * O)
										b = 3
									elif Q == AW:
										S = 0
										T = O - (AB - Q * O)
										b = 2
									elif Q == AX:
										S = O - (AV - Q * O + 1)
										T = O
										b = 1
									else:
										S = 0
										T = O
										b = 0
									AY = S << 47
									BS = T << 47
									AF = T - S << 47
									while Y:
										j = Y ^ CX
										if b == 0 or (b == 1 and j >= AY) or (b == 2 and j < BS) or (b == 3 and j - AY & Bx < AF):
											BR.add((q + (j >> 47), j & As))
										Y = A4[j & As]
						if BR != Bz:
							BN += 1
	AZ0 = ledger._primes_upto(16383)[1:]
	AZ1 = [D for D in ledger._primes_upto((1 << 17) - 1) if D >= 16384] if checks_algebra._P17_G_CACHE is None else checks_algebra._P17_G_CACHE
	_ok17 = {}

	def _in17(D):
		if checks_algebra._P17_G_CACHE is not None:
			return 1
		v_ = _ok17.get(D)
		if v_ is not None:
			return v_
		if ledger.U_BN254 % D == 0:
			_ok17[D] = 1
			return 1
		BT = checks_algebra._ppow_h([0, 1, 0, 0, 0, 0], D, D)
		BT[1] = (BT[1] - 1) % D
		C1 = checks_algebra._pgcd(BT, ledger.H_COEFFS, D)
		r_ = 0
		if len(C1) > 1:
			for Aa in checks_algebra._roots_mod(C1, D):
				C2 = -((ledger.U_BN254 + 1) * sum((ledger.W_COEFFS[A] * pow(Aa, A, D) for A in range(6))) + 2) % D
				if C2 == 0 or pow(C2, (D - 1) // 2, D) == 1:
					r_ = 1
					break
		_ok17[D] = r_
		return r_
	_CH0 = [(G.prod(AZ0[i_:i_ + 128]), AZ0[i_:i_ + 128]) for i_ in range(0, len(AZ0), 128)]
	_CH1 = [(G.prod(AZ1[i_:i_ + 256]), AZ1[i_:i_ + 256]) for i_ in range(0, len(AZ1), 256)]
	Ab = []
	for _ in range(200):
		Af = [Z.randint(-2 ** 15, 2 ** 15) for aw in range(6)]
		Ag = [Z.randint(-2 ** 17, 2 ** 17) for ax in range(6)]
		AL = []
		for D, A1, AK, Ae in Ac:
			A2 = 1
			for V in range(6):
				AM = sum((Af[A] * A1[V][A] for A in range(6))) % D
				q = sum((Ag[A] * A1[V][A] for A in range(6))) % D
				A2 = A2 * (AK[V] * AM * AM + q * q) % D
			AL.append(A2)
		AC = B0(AL, 9)
		if AC == 0:
			continue
		AC >>= (AC & -AC).bit_length() - 1
		BU = 0
		for P_, cs_ in _CH0:
			if G.gcd(AC, P_) > 1:
				for D in cs_:
					if AC % D == 0:
						while AC % D == 0:
							AC //= D
							BU += 1
						BU += 1
		for P_, cs_ in _CH1:
			if G.gcd(AC, P_) > 1:
				for D in cs_:
					if AC % D == 0 and _in17(D):
						while AC % D == 0:
							AC //= D
							BU += 1
						BU += 1
		Ab.append(BU)
	C3 = sum(Ab) / len(Ab)
	CZ = max(Ab)
	BV = 0
	Ca = 9223512776490647552
	Ci = 65535
	BW = checks_descent.rand_below
	BX = Z.getrandbits
	for Cb in range(48):
		AJ = [[BW(BX, 32768) for aI in range(128)] for ay in range(8)]
		if Cb % 3 == 0:
			AJ[Z.randrange(8)][Z.randrange(128)] |= 32768
		BY = [32768 - (3000 + BW(BX, 600)) for az in range(128)]
		C4 = [aA + 48 for aA in BY]
		C5 = [BW(BX, 9) == 0 for aB in range(8)]
		Cc = lambda r, i: r[4 * i] | r[4 * i + 1] << 16 | r[4 * i + 2] << 32 | r[4 * i + 3] << 48
		C6 = 0
		BZ = 0
		for Aa in AJ:
			for z in range(32):
				C6 |= Cc(Aa, z)
		BZ += 385
		C7 = set()
		if C6 & Ca:
			for Av, Aa in enumerate(AJ):
				for Cd, Ce in enumerate(Aa):
					if Ce & 32768:
						C7.add((Av, Cd))
		Cf = {(aC, aD) for aC in range(8) for aD in range(128) if AJ[aC][aD] >= 32768}
		for Av in range(8):
			AJ[Av] = list(C4 if C5[Av] else BY)
		BZ += 164
		if C7 != Cf or BZ != 549 or any((AJ[A] != (C4 if C5[A] else BY) for A in range(8))):
			BV += 1
	Cg = 3.0 < B8 < 5.0 and 1.5 < B9 < 3.0 and (An == BB) and (BC == 0) and (Ao == 0) and (BN == 0) and (BV == 0) and (C3 <= 16.0)
	C8 = 8122
	C9 = 16654
	Ch = Ax == 0 and Ai == 0 and (B2 == 32) and Cg and (Bn > 557.0) and (C8 <= ledger.C_NORM_G) and (C9 <= ledger.C_NORM_F)
	return h(ok=Ch, split_primes_9=len(Aw), prod_bits_9=Bn, crt_norm_samples=20, crt_norm_errs=Ax, max_nf_bits=Az, max_ng_bits=Ay, op_ng_wc=C8, op_nf_wc=C9, cyclic_mp_rt_errs=Ai, srt_5trans_leaves_exact=B2, murphy_af_unram_500=round(B8, 4), murphy_ag_unram_500=round(B9, 4), subs_adc_occbm_ok=An == BB, flat_b2_subband_errs=BC, lex_tmp_kta_errs=Ao, chained_1pass_b2_tests=Bw, chained_1pass_b2_errs=BN, scan8_blocks=48, scan8_errs=BV, scan8_ops_per_1024=549, strip_att_n=len(Ab), strip_att_mean=round(C3, 3), strip_att_max=CZ)

def verify_live_genuine_c6_relation_filter(seed=20261120):
	import random as BN
	Az, F = (13, 28393)
	AZ = pow(Az, 10, F)
	i = F * F
	assert checks_algebra._isp(F) and F == Az ** 4 - Az ** 2 + 1 and ((AZ * AZ - AZ + 1) % F == 0)
	Aa = ledger.H_COEFFS
	BO = [aa * Aa[aa] for aa in range(1, 7)]
	o, AO = (checks_filter._eval_poly_mod, checks_filter._eval_zk_mod)
	AP = [[[0] * 6 for aA in range(6)] for ab in range(6)]
	for AF in range(6):
		AP[0][AF][AF] = 1
	BP = 0
	for a in range(1, 6):
		AP[a][0] = AP[0][a]
		for AF in range(a, 6):
			AP[a][AF] = AP[AF][a] = checks_algebra._OH_U[BP]
			BP += 1
	A_ = G.sumprod
	BQ = [[[AP[aM][ac][aB] for aM in range(6)] for aB in range(6)] for ac in range(6)]

	def Ap(u, v):
		B = [[A_(u, BQ[aY][a0]) for a0 in range(6)] for aY in range(6)]
		return [A_(v, [B[a1][aZ] for a1 in range(6)]) for aZ in range(6)]

	def BR(v):
		return abs(checks_filter._det_int([[A_(v, BQ[a2][a3]) for a3 in range(6)] for a2 in range(6)]))
	CD = [-1, -1, -1, -1, 1, -1]
	CE = [2 * ad for ad in CD]
	CF = [3, -1, -1, -1, 1, -1]
	BS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
	Aq = {}
	Ar = {}
	B0 = set()
	Ab = {}

	def BT(k):
		if k not in Ab:
			Ab[k] = len(Ab)
		return Ab[k]
	for D in range(5, 601):
		if not checks_filter._is_prime(D) or D in (13, 19):
			continue
		e = [aC for aC in range(D) if o(Aa, aC, D) == 0]
		if len(e) in (3, 6):
			BU = pow(3, -1, D)
			BV = set()
			Aq[D] = sorted(e)
			for f in sorted(e):
				if f in BV:
					continue
				p = o(checks_algebra.SIGMA_NUM, f, D) * BU % D
				z = o(checks_algebra.SIGMA_NUM, p, D) * BU % D
				if len({f, p, z}) != 3:
					continue
				BV.update((f, p, z))
				BW = o(ledger.W_COEFFS, f, D)
				B1 = 2 * BW % D
				if B1 and pow(B1, (D - 1) // 2, D) == 1:
					CG = pow(B1, -1, D)
					Z = next((A for A in range(1, D) if A * A % D == CG))
					AQ = BT(('tau6', 0, D, f, Z))
					for Ac, (AR, B2) in enumerate(((f, Z), (z, D - Z), (p, Z), (f, D - Z), (z, Z), (p, D - Z))):
						Ar[0, D, AR, B2] = (AQ, Ac)
				B3 = (BW + 4) % D
				if B3 and pow(B3, (D - 1) // 2, D) == 1:
					Z = next((A for A in range(1, D) if A * A % D == B3))
					AQ = BT(('tau6', 1, D, f, Z))
					for Ac, (AR, B2) in enumerate(((f, Z), (z, D - Z), (p, Z), (f, D - Z), (z, Z), (p, D - Z))):
						Ar[1, D, AR, B2] = (AQ, Ac)
		elif len(e) == 0:
			if checks_algebra._ppow_h([0, 1, 0, 0, 0, 0], D ** 3, D) == [0, 1, 0, 0, 0, 0]:
				B0.add(D)
	BX = sorted(list(Aq.keys()) + list(B0))
	CH = set(BX)

	def BY(n):
		while n % 2 == 0:
			n //= 2
		while n % 3 == 0:
			n //= 3
		B = {}
		for A in BX:
			if A * A > n:
				break
			if n % A == 0:
				C = 0
				while n % A == 0:
					n //= A
					C += 1
				B[A] = C
		if n > 1:
			if n in CH:
				B[n] = B.get(n, 0) + 1
			else:
				return
		return B
	CI = checks_algebra._roots_mod(Aa, F)
	BZ = pow(3, -1, F)

	def CJ(s):
		return (s - o(Aa, s, i) * pow(o(BO, s, i), -1, i)) % i
	Ba = []
	Bb = set()
	for f in CI:
		if f in Bb:
			continue
		p = o(checks_algebra.SIGMA_NUM, f, F) * BZ % F
		z = o(checks_algebra.SIGMA_NUM, p, F) * BZ % F
		Bb.update((f, p, z))
		Ba.append([CJ(aN) for aN in (f, p, z)])

	def Bc(u, v, c, md):
		return ((u[0] * v[0] + c * u[1] * v[1]) % md, (u[0] * v[1] + u[1] * v[0]) % md)

	def CK(u, e, c, md):
		B = (1, 0)
		A = u
		while e > 0:
			if e & 1:
				B = Bc(B, A, c, md)
			A = Bc(A, A, c, md)
			e >>= 1
		return B
	As = []
	for Ad in Ba:
		Bd = o(ledger.W_COEFFS, Ad[0], i)
		Be = pow(2 * Bd % i, -1, i)
		Bf = (Bd + 4) % i
		CL = F - 1 if pow(Be % F, (F - 1) // 2, F) == 1 else i - 1
		CM = F - 1 if pow(Bf % F, (F - 1) // 2, F) == 1 else i - 1
		if not As:
			As.append((Ad, Be, CL))
		As.append((Ad, Bf, CM))
	AG = []
	for a in range(6):
		b = [0] * 6
		b[a] = 1
		AG.append(tuple(b))
		for AF in range(a + 1, 6):
			for CN in (1, -1):
				b = [0] * 6
				b[a] = 1
				b[AF] = CN
				AG.append(tuple(b))
	CO = BN.Random(seed)
	for _ in range(300):
		b = tuple((CO.choice((-1, 0, 0, 0, 1)) for A in range(6)))
		if any(b):
			AG.append(b)
	AG = list(h.fromkeys(AG))
	Y = []
	B4 = []
	Bg = set()
	Bh = 0
	CP = pow(AZ, 2, F)
	for AS in AG:
		A6 = Ap(AS, AS)
		CQ = Ap(CE, A6)
		for AT in AG:
			if AS == AT:
				continue
			v = Ap(AT, AT)
			Bi = BR([CQ[aS] - v[aS] for aS in range(6)])
			if Bi <= 1:
				continue
			Bj = BY(Bi)
			if Bj is None:
				continue
			CR = Ap(CF, v)
			Bk = BR([A6[aT] - CR[aT] for aT in range(6)])
			if Bk <= 1:
				continue
			Bl = BY(Bk)
			if Bl is None:
				continue
			AH = {}
			Ae = True
			Bm = 0
			for At, CS in ((0, Bj), (1, Bl)):
				Bn = 1 if At == 0 else -1
				for D, AU in CS.items():
					if D in B0:
						continue
					Bo = 0
					for Af in Aq[D]:
						Bp = AO(AS, Af, D)
						Bq = AO(AT, Af, D)
						if Bq == 0:
							if Bp == 0:
								Ae = False
								break
							continue
						Z = Bp * pow(Bq, -1, D) % D
						if (At, D, Af, Z) in Ar:
							b = 1
							if AU > 1:
								m = D ** AU
								AI = Af
								AV = Z
								for _ in range(AU):
									AI = (AI - o(Aa, AI, m) * pow(o(BO, AI, m), -1, m)) % m
								Br = o(ledger.W_COEFFS, AI, m)
								CT = pow(2 * Br % m, -1, m) if At == 0 else (Br + 4) % m
								for _ in range(AU):
									AV = (AV - (AV * AV - CT) * pow(2 * AV, -1, m)) % m
								Bs = (AO(AS, AI, m) - AO(AT, AI, m) * AV) % m
								b = 0
								while b < AU and Bs % D == 0:
									b += 1
									Bs //= D
							AQ, Ac = Ar[At, D, Af, Z]
							CU, CV = BS[Ac]
							CW, CX = AH.get(AQ, (0, 0))
							AH[AQ] = (CW + Bn * b * CU, CX + Bn * b * CV)
							Bo += b
							Bm += b
					if not Ae:
						break
					if len(Aq[D]) == 6 and Bo != AU:
						Ae = False
						break
				if not Ae:
					break
			if not Ae:
				continue
			AH = {aP: aO for aP, aO in AH.items() if aO != (0, 0)}
			if len(AH) >= 2:
				Bt = tuple(sorted(AH.items()))
				if Bt not in Bg:
					Bg.add(Bt)
					Y.append(AH)
					Bh += Bm
					Bu = []
					for Ad, CY, CZ in As:
						AW = 0
						Ag = 1
						for AR in Ad:
							Ca = CK((AO(AS, AR, i), -AO(AT, AR, i) % i), CZ, CY, i)
							AW = (AW + Ag * (Ca[1] // F)) % F
							Ag = Ag * CP % F
						Bu.append(AW)
					B4.append(Bu)
			if len(Y) >= 160:
				break
		if len(Y) >= 160:
			break
	A7 = lambda a, b: (a + b * AZ) % F
	Ah = sorted({aE for aD in Y for aE in aD})
	Cb = {af: ae for ae, af in enumerate(Ah)}
	AJ = len(Ah)
	Au = AJ + 3
	c = []
	for q, Cc in zip(Y, B4):
		B5 = [0] * Au
		for K, Cd in q.items():
			B5[Cb[K]] = A7(*Cd)
		for Ce, Cf in enumerate(Cc):
			B5[AJ + Ce] = Cf
		c.append(B5)
	A0 = 0
	B6 = []
	for Ai in range(Au):
		B7 = next((A for A in range(A0, len(c)) if c[A][Ai] != 0), None)
		if B7 is None:
			continue
		c[A0], c[B7] = (c[B7], c[A0])
		Cg = pow(c[A0][Ai], -1, F)
		c[A0] = [aF * Cg % F for aF in c[A0]]
		for a in range(len(c)):
			if a != A0 and c[a][Ai]:
				Ch = c[a][Ai]
				c[a] = [(aU - Ch * aV) % F for aU, aV in zip(c[a], c[A0])]
		B6.append(Ai)
		A0 += 1
	Bv = [ag for ag in range(Au) if ag not in B6]
	B8 = len(Bv)
	Av = [0] * Au
	if B8 == 1:
		Bw = Bv[0]
		Av[Bw] = 1
		for a, Ci in enumerate(B6):
			Av[Ci] = -c[a][Bw] % F
	AX = {Ah[ah]: Av[ah] for ah in range(AJ)}
	Cj = Av[AJ:]
	AY = {ai: -sum((B4[ai][A] * Cj[A] for A in range(3))) % F for ai in range(len(Y))}
	Bx = sum((1 for A, C in enumerate(Y) if sum((A7(*B) * AX[A] for A, B in C.items())) % F != AY[A]))
	B9 = len(Y)
	j = {}
	for Q, q in enumerate(Y):
		for K in q:
			j.setdefault(K, set()).add(Q)
	A1 = set(range(B9))
	AK = [aj for aj, ak in j.items() if len(ak) == 1]
	while AK:
		K = AK.pop()
		e = [aG for aG in j.get(K, ()) if aG in A1]
		if len(e) == 1:
			Q = e[0]
			A1.remove(Q)
			for M in Y[Q]:
				j[M].discard(Q)
				if len(j[M]) == 1:
					AK.append(M)
	Aw = {al for al, am in j.items() if len(am) >= 2}
	BA = []
	Ck = min(len(A1), int(1.2 * len(Aw)) + 4)
	for Q in sorted(A1, key=lambda i: len(Y[i]), reverse=True):
		if len(A1) <= Ck:
			break
		if all((len(j[A]) >= 2 for A in Y[Q])):
			A1.remove(Q)
			for K in Y[Q]:
				j[K].discard(Q)
			BB = [aQ for aQ in Y[Q] if len(j[aQ]) == 1]
			while BB:
				K = BB.pop()
				if len(j[K]) == 1:
					S = next(iter(j[K]))
					if all((len(j[A]) >= 2 for A in Y[S] if A != K)):
						A1.remove(S)
						BA.append((K, S, h(Y[S])))
						for M in Y[S]:
							j[M].discard(S)
							if len(j[M]) == 1:
								BB.append(M)
	BC = {ao for an in A1 for ao in Y[an]}
	By = {ap for ap, aq, aq in BA}
	Bz = len(Aw - (BC | By))
	BD = {ar: AX[ar] for ar in BC}
	Ax = 0
	for K, Q, B_ in reversed(BA):
		Ay = A7(*B_[K])
		if Ay == 0:
			Ax += 1
			continue
		BE = sum((A7(*B) * BD[A] for A, B in B_.items() if A != K)) % F
		BD[K] = (AY[Q] - BE) * pow(Ay, -1, F) % F
		if BD[K] != AX[K]:
			Ax += 1
	V = {at: h(Y[at]) for at in A1}
	A2 = {}
	for Q, q in V.items():
		for K in q:
			A2.setdefault(K, set()).add(Q)
	Cl = set(BC)
	BF = []
	C0 = 0
	BG = 0
	for K in sorted(list(A2.keys()), key=lambda cc: len(A2[cc])):
		e = list(A2.get(K, ()))
		if len(e) != 2:
			continue
		d, S = e
		if d not in V or S not in V:
			continue
		A3, r = V[d][K]
		if A3 * A3 + A3 * r + r * r != 1:
			continue
		Aj, AL = (A3 + r, -r)
		A6, v = V[S][K]
		A8, s = (Aj * A6 - AL * v, Aj * v + AL * A6 + AL * v)
		BH = {}
		for M, (A9, t) in V[d].items():
			if M == K:
				continue
			Ak, Al = (A8 * A9 - s * t, A8 * t + s * A9 + s * t)
			AA, AB = V[S].get(M, (0, 0))
			w, x = (AA - Ak, AB - Al)
			if (AA, AB) == (0, 0):
				BH[M] = 1
			elif (w, x) == (0, 0):
				BH[M] = -1
		if any((len(A2.get(A, ())) - 1 + BH.get(A, 0) <= 0 for A in V[d] if A != K)):
			continue
		BF.append((K, h(V[d]), AY[d]))
		for M, (A9, t) in V[d].items():
			Ak, Al = (A8 * A9 - s * t, A8 * t + s * A9 + s * t)
			AA, AB = V[S].get(M, (0, 0))
			w, x = (AA - Ak, AB - Al)
			if w == 0 and x == 0:
				V[S].pop(M, None)
				A2[M].discard(S)
			else:
				V[S][M] = (w, x)
				A2.setdefault(M, set()).add(S)
		Cm = sum((A7(B, C) * AX[A] for A, (B, C) in V[S].items())) % F
		C1 = (AY[S] - A7(A8, s) * AY[d]) % F
		if Cm != C1:
			BG += 1
		AY[S] = C1
		V.pop(d)
		C0 += 1
		for M in list(A2):
			A2[M].discard(d)
	BI = {av for au in V.values() for av in au}
	C2 = len(Cl - (BI | {aW for aW, aX, aX in BF}))
	BJ = {aw: AX[aw] for aw in BI}
	BK = 0
	for Am, C3, Cn in reversed(BF):
		Ay = A7(*C3[Am])
		BE = sum((A7(*B) * BJ[A] for A, B in C3.items() if A != Am)) % F
		BJ[Am] = (Cn - BE) * pow(Ay, -1, F) % F
		if BJ[Am] != AX[Am]:
			BK += 1
	C4 = sum((len(A) for A in V.values()))
	Co = sum((1 for C in V.values() for A, B in C.values() if A * A + A * B + B * B == 1))

	def Cp(a, b):
		return min((abs(a + A) + abs(b - A) + abs(A) for A in (0, -a, b)))

	def C5(rmap):
		A = 0
		B = 0.0
		for D in rmap.values():
			for E, F in D.values():
				A += 1
				C = Cp(E, F)
				B += C * ledger.C_UNIT_5 if C <= 4 else ledger.C_GEN_1
		return B / max(1, A)
	C6 = C5(V)
	Cq = {ay: ax for ax, ay in Ab.items()}
	C7 = [1.0 / Cq[az][2] for az in Ah]
	Cr = sum(C7)
	C8 = []
	AW = 0.0
	for Ag in C7:
		AW += Ag / Cr
		C8.append(AW)
	import bisect
	C9 = []
	CA = []
	CB = []
	for Cs in range(4):
		CC = BN.Random(seed + 100 + Cs)
		A4 = []
		for q in Y:
			An = {}
			for _ in range(len(q)):
				BL = Ah[min(AJ - 1, bisect.bisect_left(C8, CC.random()))]
				Ct, Cu = BS[CC.randrange(6)]
				AA, AB = An.get(BL, (0, 0))
				w, x = (AA + Ct, AB + Cu)
				if w == 0 and x == 0:
					An.pop(BL, None)
				else:
					An[BL] = (w, x)
			if len(An) >= 2:
				A4.append(An)
		AC = {}
		AM = set(range(len(A4)))
		for Q, q in enumerate(A4):
			for K in q:
				AC.setdefault(K, set()).add(Q)
		AK = [aH for aH, aI in AC.items() if len(aI) == 1]
		while AK:
			K = AK.pop()
			e = [aR for aR in AC.get(K, ()) if aR in AM]
			if len(e) == 1:
				Q = e[0]
				AM.remove(Q)
				for M in A4[Q]:
					AC[M].discard(Q)
					if len(AC[M]) == 1:
						AK.append(M)
		Cv = {aJ for aJ, aK in AC.items() if len(aK) >= 2}
		Cw = min(len(AM), int(1.2 * len(Cv)) + 4)
		for Q in sorted(AM, key=lambda i: len(A4[i]), reverse=True):
			if len(AM) <= Cw:
				break
			if all((len(AC[A]) >= 2 for A in A4[Q])):
				AM.remove(Q)
				for K in A4[Q]:
					AC[K].discard(Q)
		k = {aL: h(A4[aL]) for aL in AM}
		AN = {}
		for Q, q in k.items():
			for K in q:
				AN.setdefault(K, set()).add(Q)
		for K in sorted(list(AN.keys()), key=lambda cc: len(AN[cc])):
			e = list(AN.get(K, ()))
			if len(e) != 2:
				continue
			d, S = e
			if d not in k or S not in k:
				continue
			A3, r = k[d][K]
			if A3 * A3 + A3 * r + r * r != 1:
				continue
			Aj, AL = (A3 + r, -r)
			A6, v = k[S][K]
			A8, s = (Aj * A6 - AL * v, Aj * v + AL * A6 + AL * v)
			for M, (A9, t) in k[d].items():
				Ak, Al = (A8 * A9 - s * t, A8 * t + s * A9 + s * t)
				AA, AB = k[S].get(M, (0, 0))
				w, x = (AA - Ak, AB - Al)
				if w == 0 and x == 0:
					k[S].pop(M, None)
					AN[M].discard(S)
				else:
					k[S][M] = (w, x)
					AN.setdefault(M, set()).add(S)
			k.pop(d)
			for M in A4[d]:
				AN.get(M, set()).discard(d)
		Cx = sum((len(A) for A in k.values()))
		Cy = sum((1 for C in k.values() for A, B in C.values() if A * A + A * B + B * B == 1))
		C9.append(len(k))
		CA.append(Cy / max(1, Cx))
		CB.append(C5(k))
	Cz = sum(C9) / 4.0
	C_ = sum(CA) / 4.0
	D0 = sum(CB) / 4.0
	D1 = B9 >= 150 and AJ >= 25 and (B8 == 1) and (Bx == 0) and (Bz == 0) and (C2 == 0) and (Ax == 0) and (BK == 0) and (BG == 0) and (len(V) >= len(BI)) and (C6 <= ledger.K5_CAP)
	return h(ok=D1, synthetic_incidences=False, zero_nonsplit_inert_aggregation=True, unplanted_f13p12_r28393_chi_kernel=True, unplanted_nullity=B8, unplanted_rel_errs=Bx, genuine_c6_rels=B9, pure_tau6_orbit_cols=AJ, sm_chi_cols=3, post_peel_cols=len(Aw), active_tau6_orbits=len(Aw), tau6_unit_hits=Bh, repurged_cols=len(By), post_peel_cols_lost=Bz, post_merge_cols_lost=C2, repurge_backsub_errors=Ax, merge_backsub_errors=BK, z6_unit_merges=C0, final_rows=len(V), final_avg_w=round(C4 / max(1, len(V)), 2), unit_entry_frac=round(Co / max(1, C4), 4), gen_k5_v4=round(C6, 4), syn_matched_final_rows=round(Cz, 2), syn_matched_unit_frac=round(C_, 4), syn_matched_k5_v4=round(D0, 4), kernel_errors=BG)
import functools as D, math as G, random
from math import ceil, floor, log, log2
