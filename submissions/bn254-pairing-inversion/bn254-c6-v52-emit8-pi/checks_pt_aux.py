import checks_algebra as checks_algebra
import checks_lattice as checks_lattice
import checks_pt as checks_pt
import ledger
import ledger_tables
'---- from fd_bounds ----'
import math as B, random, sys, time
from fractions import Fraction as Fr
Q32 = 1 << 32
Q38 = 1 << 38
V_fd = (1 << 64) - 1
C = Fr(753729000) * Fr(13, 20) ** 11
TMAX = int(2.0 ** 46.803) + 2
KAPPA = Fr(99, 100) - Fr(1, 4)
H = C / TMAX
LUT = [0] * 512 + [B.ceil(B.sqrt(o + 1) * 2.0 ** 52.5) + (1 << 31) for o in range(512, 2048)]

def sqrt_up(q, p=60):
	q = Fr(q)
	A = q.numerator << 2 * p
	C = -(-A // q.denominator)
	return Fr(B.isqrt(C) + 1, 1 << p)

def sqrt_dn(q, p=60):
	q = Fr(q)
	return Fr(B.isqrt((q.numerator << 2 * p) // q.denominator), 1 << p)

def c():
	F = 0
	G = Fr(0)
	K = 0
	for B in range(0, 63, 2):
		H, M = (max(1, 1 << max(0, 62 - B)), min(1 << 40, 1 << 64 - B))
		if B == 62:
			H = 1
		if H >= M:
			continue
		for C in range(512, 2048):
			Q = -(-(C << 53) >> B) if B <= 53 else -(-(C << 53) // (1 << B))
			R = -(-(C + 1 << 53) // (1 << B)) - 1
			I, J = (max(Q, H), min(R, M - 1))
			if I > J:
				continue
			for N in (I, J):
				O = 64 - N.bit_length() & ~1
				if O != B or N << O >> 53 != C:
					F += 1
			K += 1
			E = LUT[C] >> (B >> 1)
			if E * E <= J << 52:
				F += 1
			P = Fr(E * E, I << 52)
			if P > G:
				G = P
	return (F, G, K)

def d(LAM, kappa=KAPPA, beta_lo=H, grid=400):
	Y = kappa
	U = grid
	I = beta_lo
	M = sqrt_up(LAM)
	D = [None] * 12
	for G in range(0, 11):
		Z = {k: sqrt_up(Fr(1) / Y ** (k - G)) for k in range(G + 1, 12)}
		O = {}
		for H in range(11, G, -1):
			O[H] = Z[H] + Fr(3, 2) + sum(((O[A] + 1) / 2 for A in range(H + 1, 12)))
		V = {}
		for H in range(11, G, -1):
			d = sum((O[A] for A in range(H + 1, 12))) + 1
			V[H] = sum((V[A] for A in range(H + 1, 12))) / 2 + d / Q32 + M * (Z[H] + Fr(1, 64) + Fr(1, 1 << 20))
		e = sum(O.values()) + 1
		f = sum(V.values())
		D[G] = (e + f) / Q32
	D[11] = Fr(1, Q32)
	W = {}
	for G in range(2, 12):
		X = 1 + (1 << 19) * D[G]
		W[G] = ((1 << 20) * X * (1 + Fr(1, 1 << 37)) + 2 * X * X + 2) / Q38
	a = sum(W.values())
	C = M * sqrt_up(1 + Fr(1, 4096) + Fr(1, 1 << 38)) + D[1]

	def P(b):
		A = sqrt_up(Fr(1) / b)
		B = Fr(1) / b
		E = (2 * C * A + 1) ** 2 + 937 * (2 * C * A) + 1 + (1 + Fr(1, 1 << 26)) * C * C * B + 2 * C * A + 4 + (1 << 20) * C
		return E / Q38 + D[1] * (6 * C + 2 + D[1])

	def b(Fv, b0):
		A = (1 + Fv) * (1 + Fr(1, Q38)) + b0 / 4096
		return a + (M * sqrt_up(A) + D[0]) ** 2 - 1
	F = [I * (Fr(1) / I) ** Fr(j, U) if False else None for j in range(0)]
	F = []
	h = sqrt_dn(sqrt_dn(sqrt_dn(Fr(1) / I)))
	g = Fr(1) + Fr(1, U // 8 if U >= 16 else 2)
	Q = I
	while Q < 1:
		F.append(Q)
		Q = Q * g
	F.append(Fr(1))
	K = None
	for R in range(len(F) - 1):
		c = b(P(F[R]), min(Fr(1), F[R + 1] / Y))
		if K is None or c > K[0]:
			K = (c, F[R], F[R + 1])
	S = {}
	S['R1K1_max_log2'] = B.log2((1 << 39) * (2 * C + 1) * Q32 * D[1] + (1 << 33))
	S['r2_0_max_log2'] = B.log2((1 + P(I)) * (Fr(4096) / I + Fr(1, 1 << 26)) + 1)
	S['dr1_max_log2'] = B.log2(Q38 * (2 * C + 2) + Q38)
	return dict(sL=M, z=D, e=W, D1=a, W=C, Fb=P, eps_at=b, eps=K[0], eps_where=K[1:], F_lo=P(I), npts=len(F), WR=S)
G6 = [[753729, 251243, 251243, 251244, 251242, 251244], [251243, 1163069, -455913, -455913, 517661, 517662], [251243, -455913, 1163069, 189495, 189494, -455913], [251244, -455913, 189495, 1542060, 127747, -394165], [251242, 517661, 189494, 127747, 1542058, 455914], [251244, 517662, -455913, -394165, 455914, 1542060]]
P = Fr(74, 100)
I = 3 << 12

def U(M):
	M = [[Fr(b) for b in a] for a in M]
	D = Fr(1)
	for B in range(len(M)):
		D *= M[B][B]
		for C in range(B + 1, len(M)):
			E = M[C][B] / M[B][B]
			M[C] = [j - E * k for j, k in zip(M[C], M[B])]
	return D

def e():
	H = Fr(1 << 124) * Fr(1764) ** 6 * Fr(1000) ** 6 * U(G6) ** 2
	I = Fr(1764) * Fr(56880, 100) ** 2 * 196608 - 1
	F = []
	for E in range(12):
		G = C ** E
		for J in range(E, 12):
			G *= max(C, P ** (J - E) * I)
		F.append(B.log2(G / H))
	return F

def exact_nodes_bound(UB, eta_max, lem):
	C = 1 + UB['D1'] + Fr(12, 1 << 38)

	def F(b):
		A = 2 * sqrt_up(UB['sL'] ** 2 * (C / b + Fr(1, 4096) + C / (1 << 38))) + 2 * eta_max + Fr(1, 1 << 31)
		return A.numerator // A.denominator + 1
	D = 0
	for B in range(12):
		if lem[B] > 0:
			continue
		E = 1
		for G in range(B + 1, 12):
			E *= F(P ** (G - B))
		D += E
	return D

def f(UB, eta_max, lem):
	C = 1 + UB['D1'] + Fr(12, 1 << 38)

	def F(b):
		A = 2 * sqrt_up(UB['sL'] ** 2 * (C / b + Fr(1, 4096) + C / (1 << 38))) + 2 * eta_max + Fr(1, 1 << 31)
		return A.numerator // A.denominator + 1
	D = 0
	for B in range(12):
		if lem[B] > 0:
			continue
		for G in range(B + 1, 12):
			E = 1
			for H in range(G + 1, 12):
				E *= F(P ** (H - B))
			D += E
	return D
X_fd = int(2.0 ** 31.2)

def direct_q12_lut_certificate():
	D = (Fr(1) + Fr(1, 1 << 26)) ** 2
	E = 0
	for F in (0, 1, 2, 3, 7, 15, 63, 1024, (1 << 20) - 1, (1 << 36) - 1, (1 << 37) - 1):
		C = F + 1
		A = B.isqrt(C << 52) + 1
		if A * A <= C << 52 or Fr(A * A, C << 52) > D:
			E += 1
	return (E, D)

def g(eps_or):
	D = sqrt_up(1 + eps_or)
	F = [sqrt_up(Fr(1) / KAPPA ** a) for a in range(12)]
	B = [Fr(0)] * 12
	for C in range(11, -1, -1):
		B[C] = D + Fr(1, 2) + sum((Fr(1, 2) * B[A] * F[A - C] for A in range(C + 1, 12)))
	G = Fr(1) / sqrt_dn(H)
	return [B[b] * G for b in range(12)]

def h_fd(eps_or):
	H = eps_or
	F = 6
	B = [[Fr(G6[a][k]) for k in range(F)] + [Fr(int(a == l)) for l in range(F)] for a in range(F)]
	for C in range(F):
		L = next((A for A in range(C, F) if B[A][C] != 0))
		B[C], B[L] = (B[L], B[C])
		T = B[C][C]
		B[C] = [j / T for j in B[C]]
		for G in range(F):
			if G != C and B[G][C]:
				U = B[G][C]
				B[G] = [B[G][m] - U * B[C][m] for m in range(2 * F)]
	M = max((B[A][F + A] for A in range(F)))
	V = sqrt_up((1 + H) * Fr(TMAX, 1000) * M)
	W = sqrt_up(1 + H)
	N = [sqrt_up(Fr(1) / KAPPA ** b) for b in range(12)]
	I = [Fr(0)] * 12
	for J in range(11, -1, -1):
		I[J] = W + Fr(1, 2) + sum((Fr(1, 2) * I[A] * N[A - J] for A in range(J + 1, 12)))
	K = Fr(1) + H
	for O in range(1, 12):
		P = Fr(0)
		for X in range(O):
			Q = sum((Fr(1, 2) * I[A] * N[A - X] for A in range(O, 12)))
			P += Q * Q
		S = 1 + H + P
		if S > K:
			K = S
	Y = (sqrt_up(K) + sqrt_up(Fr(5, 4))) * sqrt_up(Fr(TMAX, 1000) * M)
	return (V, Y)

def exact_node_ops():
	A = lambda a, b: 4 * a * b + 2 * (a + b)
	B = lambda n: A(1, n) + 9 * n + 10
	C = 8 * (A(8, 1) + 27) + B(9)
	D = A(1, 8) + 27 + A(9, 9) + 57 + 57 + 10
	E = 57 + B(16) + 100
	return C + A(1, 16) + 4 * D + 3 * E + 20

def i_fd():
	C = None
	M = sqrt_up(Fr(1) / H) + Fr(3, 2)
	D = {}
	for G in range(11, 1, -1):
		D[G] = M + sum(((D[A] + 1) / 2 for A in range(G + 1, 12)))
	I = (sum(D.values()) + 1) / Q32
	for B in range(1, 65):
		for K in (Fr(4), Fr(1 << 38)):
			for F in (Fr(0), I):
				L = K * F * (B - 1) - 2 * B * F + 1 + Fr((3 * B + 1) * (B - 1), 4)
				if C is None or L < C[0]:
					C = (L, K, F, B)
	return C + (I,)

def main():
	j = time.time()
	Y, k, l = c()
	Z, a = direct_q12_lut_certificate()
	C = d(a)
	N = i_fd()
	R = B.log2((1 + C['D1']) * (Fr(4096) / H + Fr(1, 1 << 26)) + 1)
	C['WR']['r2_k1_max_log2'] = R
	S = g(max(C['eps'], ledger_tables.EPS_OR_MAX))
	m = max((B.log2(A) for A in S))
	P = dict(lut7_buckets=l, lut7_outward_errs=Y, lut7_lambda=float(k), lut_direct_q12_errs=Z, lut_direct_q12_lambda=float(a), lut_direct_q12_in_bounds_ok=C['WR']['r2_0_max_log2'] < 37.0 and R < 37.0, uncond_xmax_max_log2=round(m, 3), uncond_xmax_lt_2p22=max(S) < 1 << 22, beta_lo_log2=B.log2(H), z_max_log2=B.log2(max(C['z'][:11])), delta1_levels_11_to_2=float(C['D1']), F_beta_lo=float(C['F_lo']), eps_or_bound=float(C['eps']), word_widths=C['WR'], pad1_min_slack=float(N[0]))
	E = e()
	J = exact_nodes_bound(C, N[4], E)
	U = f(C, N[4], E)
	b = exact_node_ops()
	n, V = h_fd(max(C['eps'], ledger_tables.EPS_OR_MAX))
	P.update(lemma_e_log2_margin_k0_k3=[round(o, 3) for o in E[:4]], exact_levels_possible=[p for p in range(12) if E[p] <= 0], exact_nodes_per_orbit_max=J, exact_nodes_log2=round(B.log2(J), 3), exact_node_ops=b, exact_node_price_charged=I, exact_per_orbit_ir_log2=round(B.log2(J * I), 3), fp_nodes_above_exact_max=U, exact_level_work_ir=J * I + U * 99, exact_level_allowance_ir=X_fd, swar21_leaf_coord_ub=round(float(n), 2), swar21_max_coord_ub=round(float(V), 2), swar21_zero_overflow_ok=V < 1 << 20)
	P['ok'] = Y == 0 and Z == 0 and (C['WR']['r2_0_max_log2'] < 37.0) and (R < 37.0) and (max(S) < 1 << 22) and (C['eps'] <= ledger_tables.EPS_OR_MAX) and (N[0] > 0) and (min(E[:3]) > 0) and (2 * b <= I) and (J * I + U * 99 <= X_fd) and (V < 1 << 20)
	P['seconds'] = round(time.time() - j, 3)
	return P
if __name__ == '__main__':
	import json
	S = main()
	print(json.dumps(S, default=str))
	sys.exit(0 if S['ok'] else 1)
'---- from pt_pop ----'
h_pp = 'entry_m0'
import random, lzma, base64
from math import isqrt, log, log2, exp, sqrt, erfc, ceil
TAB = b'{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;2-}NSX}@wmq)4#w>~$@73}J-LU*%b^!uyFC({I06XKXg&<kj{NTJGkvl;~h$>cJZx!~HY%kzy$!1E53@U~)Zvsm;@;K|fRvbZUR5?1;IAK)#izh5XMt8pyv^qH1>N9=~9-eH|FKS|?)eju|9n)jkyZcWovB$b|KT-W8_^#4W5e4u$m$cH5b*KE0}@7i%csuZU<Os*?s5Ca{Cy1>$!^o+004iox}o=fxI2bb5p-yCENOdZ?kHVjp*Z;hC&EMUG88S<m^w!FsqZZ2pc%SrJCGZ$7BvBUB52ho>0AM!W0gx+@OEQcjUZ!~9Ttc^u7iClX~Elpnw<8~ErI=6xZL`=nlv?di;o)U@E&a#(B?@AqTCUp_|K|Uhd#Mz)q#{XKiFr89%a>IZ~C;o|c{uZMbq^R^m2Ye!2bR5Z~!j7?Gq`@n~j{f$jat1H8Tq7)``L|po)<B?Ue;hCv1&nCPy*7N%Rp`tHegd(ssb&BFL8b&|53Al<6{fJmeCZWxDIB$Fz;|V$;*w6d@5A1gD}=U<?t^5wV&AWOTVt<rWk4z;oghU1mqzEh{kQcIwm0``iS4Y7pm^@pbw7-Gf{OH0Pj0F%%ny}4ce7?*msWXWbsSDEeRi-&BER3p^$UC!PvuP034dYlTO1gB9lE?{$=tUt@BqK|^ZjtKl?cs-dCnTWfEmF02}Y}tf?kuhyaBwc8$}PJ8`CDiybRdpbPpGqbE}-2x*r9!iXuUhT(vP6s_jJ+6@%!qq>Vop@<!@y=Ya0bB-F*^F>QjNDT19LK2X>w%8w%I7IgvB<h43HzteH$3U4fllyf6@*U}oq-L`BD06chi*jQ(Sk-=PZK9qGcS*e2hq`)&jtjSvnY0iS8-w|+Vw$c%~9`J;L!&%s=Yqm!>SnFxi+|NgPU!Yor{CE;r=F<Q!vk;V$BXHHcgB(BSC>|zvk7?}q|JcX;VH04yWmpTqg=GCvq(8o!JiV#{+d(k~3QHxzE~LTYG8sL{uOf+zg&I?wOlxpv2<|<>t85wJN9sUpC;{sP!ii~-q^lXH*9VFk=UrXqHP-m2q4UiWT4R)Fidyq@OS~2yW~>3`9b&mkaq2f()~z<xs(R-IEZOMz1_tALl3sKY-9el_0o~-VH7)YhEodG2atY^?Y7mIqNK;|ka{BqM1BoeaiwB%&WLUwBI!-DV2yAwR3Si%-MZ<>ZMK#K@(}t7ZP%}WU`}$=+UJLh-u+3KON$cVbxI@CQ)oOjj=hC-s@9ELU-UM4Bie{WX8xeiGtfH^gkricmorNBu&Z9Qk-;Cw5$VRSJJY!9o52I3-k2}+UsY6SB4j;sA*a)<GCDUqUE4Xd&(etL6m-5337WTNl$pwqRG8Sbh<JS(b3J3ANUR)o%{Q_xvZw9*5Xz@*$HMpjJjQG_5derPC(ZgF~1`ZFb;G?tkbhr^Han9&XqgC^Wl=uXADjy|y(fg>+FJ+Y)YFE)M$#Im*K<F&X41l<EGO(EwQGlUT>z9@ehWnLI%}q)XaJat<!fHJtBHo+dkiK?|de~5|Ou~<)WkDwJsy(DJ!7L7=rcqjq)2Iw=^)s-A9ll{Px{2h=BV?UK5!E$5Na+VmnG}HT@{2l$OQbyC9KQ~`c&%3X0D~LKo8pg!8LF<0Ca*8kP;Fn@3C@f{HPj_j?wP2A7R{0TJcH(gDfaN7Gu2<VRRsTk_0ML5t4l~wKdj4qNad_MFw}#2$l2TgFrNF$&iuQvNB$OmpV>el0g*&$vU=<}FuJG<ktz>%_5wD23l^x*DU3e{^~3~OO=B42kAzLMctc-E?42}%yne)GcS1H&89F=Zc8d)C`5@%e@k>MD^f)DpR?4D3FL<~dQtOGu1f?VP(NM-&f|I}EqpMsd49wDBq#U~gDvF+#VB)u<wa1z+gpbZ%36h81u`@JenbxuAup>$tPXZtJG)U)TV+aM?1EO?u$`;!>oNjSh5vtcT5`9H?xI-^Me^qr}u?)-Y=CmR#ZYkVuj|QNImsTN?@r4n|s9g}i)S6?*4>!OJQGjFs4ZKQIZ|9#gb=>kuZcPB_eC3E6p?a|5_@-QlZA5XVceL)#GJEq;X5-6x>EBWYuaG}!_HjZw<i*HqXO_>TT;)@3;x}o1`31<rAjBtpEEeOz9Hon@;ue)$#2#EEcC^M{&zQUoMP*=@y!%OFTWV%n`oNn{%)OIFcL)4hlMYAO*rKTnOgb)L!mOs~w4vJ=$Ny&e;JRIQU$Wfr&G0j>-VIj<B;Dx);Efyh@ssD|6b#UHGdL;rBfOi)8NbC&H$ZpO1Gpe{VJmrb?jzY>mLluUDy)FxL^KDGLUiG#h)*jslBSnXZtk&tgZw{-`Ah^<qcQwYU<e(F4UD!Ml(G~*!}U71!K9y^V>6BeaWW+_ML(i_HO9(oS7G+zxjsOCPt6sx{#nHSuMu5pVVD5ZOR3>!*)2KWkz}ACR953`5fV2f4DgIBbss=9vCN-8oK<vsh9zWfg3^|x0E$od-n?z1tYHtlkI|`xs1n1V2WWD`R~9m=!oAc<hPQspK%(>d(-FvZNYA{N1eV+y+5&Psrs~*K$B5!GbiP*yGX{Q-9!@9B_h<5BP7D@#3BC{|i<<40TilAK>8Cg1M3?|6IS%k?Y~;aYIq;0ugIw-t>1b<IB#-yH2i0%DYFFk5o*0e#oOcrKySzT?b2ywoQ3_^Q-j5u)lZAnGV}$sNw<`Jr(>ORYuL##jQGNWPd$>k-DC1x=u4UNMSgcr<po=kJyQ}t@8GXEms05?#T<7HI0Lf0`C1$ktX!t$HMEJRyf2avMQS9*Mho!>(ZnWW{*IC6kfHImp>~D$(q+@}6Z_4V%E0D)oq()73D)xzpewbi3r0{Qm(Bv=S4x8{%)Gyf|l5+bLy(hQ9I47DNlgcI}J0Mu=9H&d{ej7^ITc|UomuRgGVoZ+}IC1(S>lV^yw`fZb3gw;77C*ji%Bo|0aVXgANYWD)OWGOgBhPeW^V1M>85N($0Z+Hv<6%?5fnA*YbyBHx$2cYMFj3ZT1hQc-r_5Ay-5*f8(+gK~|IJa&?2Yn8cmIVlsMDztSB}02e(C<ST4}5D`w9P~Cs<4VS}RQ<Q$+~fhhus0IO>43!OA!7LeqQ<pn8C<ljMM<pGg9g<NTaaT)t%7beRh5Zp%QZcrBN%UB^HkGfeJaxd*jdV;x)P27^c|mI!_fZ=i^0l1-p~!6&MpwFJsY(k%29r5IN24vE#5AUb`<30^gmRh%$GmuJ=3H-EX9xFH$7+2N8qZ^S=Xg)`(N&d7wgLZnP&H;=ebCK+`xFz3ss41Mse(SM<*(+e&Tc=BJ3^mb(o;4yXlKQXUIl1H9Mp&q7aZq^Zel7HDBTmsT7{%O6vq?`-GYval-G^is6Bb2V?2syr4tcuH>i~y?n9vdCWv{?r*$}#@Gjj;+bY6mn_9i+GJbcYGfGZd9V&liHMnjgN^lEB^Tw&Bgp?mNoFI)#k?U7AjZ8i`A+AH@jrUH8is6Gj6B4Xv9L0|Kd5?G`$R*uXNI^s__@k2CxCF*s*5LGy=v(cU6dRtN|s%mot*=3~KIglGVu{Vyt@7HGo3)ULSw9JIz|P>x0ZD@V@Ikn{JWIasR9nqQW>zgH|fdz%o?AbIZ+9%bsqoxO99a0YJw?4Opy9XS9Ap-Ho<3U^O11x8tlp3#i?6ML?HD%>KMx|S7YdVq0>P6ocyRl-W$m!q130%y-5&<3U-!T4g@nuh0BBl4!(Of*qSGjIZO4MbmF<YSj}=~4eD+7cg~+uk&u=c(V9Us+NJEav5rL^HKu_zk@*wJT5<N9PYa7NXup1%FGH3fL0ie$pronJggPA*Km~%c|$OboYEPq!ygywF^{|;hJE2nQ}5T^Jf1nKRxH0Ini`d{5y;LG37B`IM#%P=#^Yiq}BN0ea+Cfr!)zu1e;_CZB@Edz-m17{K+G&?)A6)$0y*QI7Sa*Znd@=G1#yW*&^X&;V}5BW=keC7gV;rkxggp0apt=_bw+~qX(L+>Exlgc{Gigr9gZ1<1kGymwP#o18-|wm8L~^XDWX$nieb6e4>8uFH@IHawwKq>r-<|!_Sb4Y&`IL{BCkDGLP1sgj*v%z&Ywe-*0l@!j4szk$FgxX`;;byLWf&=DiqVD2Ue!uZW%cEL+)!@hz~W35MY(1}w<%tb4dfwpAQhggt4zz~>#fEtU5zacas+AZ_SXH>r<u|EBvqkMzTajc}jsbfhiM$kKtZ0;rdQ&gq_(Y;(g*+_lL&YVjliNU&T_n#F`^1d^9Pj1A~4EOlh6HoF(b0^f@N{FR?%4IEC0u5^x_kQcovDBjr+H^lUjsctLmFFMd;-j(TjNEhWieY=0sc;VMUj@k@bOYQ_^m{%TNPjNwX0HV&#s_^5T<zTm(z-Z1l5P{$p`9+9s@gEf-+DSiowRMcL!#jm1)32N3#VKH)H5q2u?uxVo!fgK$uTsQkcNuP*C!zX*gM-Mpc?-@x###%7>=X#<QWx?rk3+eq$kG7{E9!)a__Z<F@CgOSMMxPH4eYc&bND$hu^Pt*Of&ZdF$Zz26S)Zq>dFr;>r6_1anA^|8O#?|(z5x6;-jXu=Pi<Gh&GyHiByLjyqu|$79~RoVD~f#GxfFiJ#&_QX*8y$;iFb7V!m0oi$&&-pY-(Z3U<gGhs6YeBN4p!aJN167U^e3kB4y^eGO-j<$WtZ`6{(jXZf_`VY{S|^Jqw;ZoF_i`SMte{h$IG9w`x`Q5RtyZE09Z=dx?cKg8S%@#vumo-v6xB(T%Wk8OHi$H~G@kc$aKwqeZne<oVp#hCL2G9M8%k0pVRTP8ThVm!-Cxla4L^V{MfFA>3V`XF6b&0w+L$=*8b7w+$BJk71XY2br<7!m~99CBI);b+N@Bfxq$BP9nKlKiZ-pIxUBSoM65mnpY&yVlM7Hd{z&R{awJu<sC;_G%%ivp^72PKm%FXc9WQ(08_jaHLb4u!Nmi?3o^s6MvElhb!{Z${sU|1*X^~Kr~@=QuFyr6;tG0haYqblJrcl?zbTbB%aI$3EgL(WC#Ey{H6cf-F^5VGS0($oXxbe{u%u5y!_^V;Jukz<GID%YK*M)id=Y(uUPMbW61RIdx3VNwk&jfZ`TBnO~7d{m={{t9-P%;?O<Xj|3h*8JdP|>QabS)g|KTZ<mna`UM<-@?zKpPw(A<D?47?)Wim^z48`VcN}_$78Zs5sWODyL66sg{z5?B)&V~`-2n8E}MVOmIC)`GAr3fHV_tRAA^x^5J1xQYx1bHeG64;64t)#xw2HCY1<;iEIN#KfJl#1I7heuOAJcL}(%8-=n?!V!eRWR)E851^cWzow@n)w7h?21U7G^kv_bWXa&W9kh8d=-cvY54H34e(%nG4YEQ2DdTmq&94kkL>qebt$Y!O|73=p5zzITklB^?hAx+%<X@9^TL|Vc{6mKp=wB|bfW3_@70>ZdS#}u0kb515QXq172c3EXxGFH{tPR6i~gLrcfI8%za)h1ZpaQr>#Gadh@x9;);H#VP`a6jrS)lY5H*<`Kz<tU`sxvtx$Hr8_mR+SKw(&Z7S-_1%EN<gs-Qn)xVa;LpI(HCfoPgFwXtdlmFjJZPTbM<=GDODPqD$cG<!&?Vy39e?U8=i5xjl4dmXK|%Zf*uWh29_OQfmpR^F}ei@N7t=b2#<I<<l9EuavBX5Hdc^y8B7@tvaFpA8ZJq)p2MTZ~6lJc3l^&SE>NOl1*EICMz8*$!0hO!8w&$IHa;m1jHa4(yYJ#7@{aT)_+YG5yPhbN777{L13r>4I&n?*ot-DGta@fKpK6E+wi7<S#llw@i5JS}jiQ-+`EUw7S|*i6$zNS9&A<$%5<3uYj#HTh2S|W(Bcq2LPpsjQk_3IeAMYl9vk7GTA~jMh<*d9{m7ICBQ-CsPKML{q;nNu<4fRIO6EH?ovAqSK&OAc?;eQsyBkyzoXo)J{w)wf|C8S%5z9A)+yt#Kg{dyHuDv=Q{es6(?~{I!FXGo7Q{U!LIEBtt|S+6?Kx>mMYWlretW`7@Q&8Ij&(PRDS}&-d|cD=f@JHU+m&TYoibTo;+MFptPrxZE7ndkI>C5xfMzhrHWV$a=#eb^N>ouwyiwzB(^`@$Q+S7>U}|c9yXsz=b13TJ8-rWD9&>8^)jgZizOqPVEz+i?Qr!o!h|an?@Y8I@Uu<!haFg%3C?C2gG*h?K+y2jjlKNUcKTt(k`rdU9$f;cnctt<lpSjn&zJ;)8&~5KaYBUpBj!NuZs!MZGyPUL$<`Nw31=2j{oK9ZpS;fpp)w*scKM`JQWk4~e@P%m;*$zR^aqx7``t}&8_M~=@Ks}kleX;u^J*K;HK03XN>r3wEP*O%2j7&$W=BQkOVVylC1KL^MTskUNh8slgz5ZI;uxs*0Oh3Jtr|(5CqT0FMP24H7{6@}<7{X%v#pEgOnxStyEr$!tEKow`9%m0<X7<aAj!~gIH&yGdCq0YG#xMXSe0(ty=(=&K6Ed&S>9WO#0en=LpDzZ!G~FV3cOa8q4+a1II-XDw=YMBl)b3@;Gu;+0;kLl@cFd$YB7)SoUSKtBF4D2Efm^T^X{ko4YkTfAn@3~uPtl-GZNyA{mb{>jC`;ev%L<7GuL#V?vDbT%h|rL7!F~1wNLUO4;ft*zv*n@xT*<?)b!$wkd%Fmo*p&mWstxEW;Wi)h<=z(7C%udq+4Ok?tpI*TGZ=SxT5rz!7+#;+GnKhgE>|4NOuN=0+@jDS!`w5WQX|YbJ!5P&@UN16K$MU6ZX>pg{?9CMcWc4)$=K?ZWWEkXg9oasGshf9Wu*NQh-9K{HYBRqosh9n6ZkT#D0gTb%eunjB$4K@eM*t2PB9ZHnISArSuV!k0jHU93DUS|Q{kYb$?s-A%Rr#A@wFUI_4a4^?#@FS_Uc5~L~G)a0a!QqB(Nn?uA-wE7qh7FLZs<w^eN9#L7$FZ;Tgb2iQi~w{NoQ4<HA_JFbV+iWl}3sJ5A_HmP+nif#Gz3!PBftf6R%Cb)Z!{OF~?%NrLZ}47s3y^Lb!wGIDG~*0eSJwr{y-?_GWnLfM~jxcbjsQp~oTcpvGI(|TmZ#OYuI8txzy%!v?>9JS(ed}Qb`BOYX@g(HtLwU2aiHqlL_*Y9$cAzTT5_oCpaF$w|-WTMz<Gl$glVs&cNyb3rhy5ayD29x9-7PVhn#C3uEJi#a#eUBFn48A<TH;}v~Do@6MSa6q7`T=)1bh7e4+DM%I%&GOIFpg<r>jIAfOyOKxPPY%y+heUWpq98VB9uNVP8stE&tIpK5VQdvRWeYLiUYbM08m=XLb?hT;o3cP$`1P{#|O%ikk+>n>k#_kpKHNB>7?G<xeA@5Ep!IRI;R5345bTU7Xvc>GT!7l;f+46$_1EyhL+3c>%=bl_a3DcACZX=mY4<}ecD?;^jF%JgQIUHzTmPG&vDmZwvB$HpZNNJ6zMOE#qs32dkwq<jV5z#h%60bXNa(Xsb(&Pq%B4<BmIBlCszkOLfWmLfq*zg&B+uddD*En_!fKVl(KzP2^*1n%#^>rG8=eVC)W|upvu<041*O7Z(-VJEEIVE(<7A%m{5Skb{W~4^tt~_^+**W_tDR8T7jWtCvx(K9KHzT$~l01Q}Y2WN7#W*RWedPz*{mvmyzT9>)fYV!l){<R9k8Q^y$}(2E7fG00HzafIt8MOeJKlvBYQl0ssI200dcD'

def pp_ht(st, dr):
	return AF(st, [[(ab * ac, ab) for ab, ac in aa] for aa in dr])

def AF(st, dr):
	I = G = 0.0
	J = []
	for (P, Q), F in zip(st, dr):
		B = len(F)
		C = P * (B - 1.0) / (Q - 1.0)
		J.append(C)
		I += C * sum((A for A, B in F)) / B
		G += C * sum((A for B, A in F)) / B
	if G <= 0:
		return (0.0, 0.0)
	L = I / G
	M = 0.0
	for C, F in zip(J, dr):
		B = len(F)
		N = [aa - L * ab for aa, ab in F]
		H = sum(N) / B
		O = C * C / (B - 2.0)
		M += (C * C + O) * (sum(((A - H) ** 2 for A in N)) / (B - 1) / B) + O * H * H
	return (L, sqrt(M) / G)

def N(p):
	return int((log2(p) - ledger.OP['p_lat']) // 1.5)
x = (('rows', 'PT_ROWS', 1.0), ('cands', 'PT_CANDS', 1.0), ('extra', 'PT_EXTRA', 0.0))

def AH(v):
	return max(1, abs(v).bit_length() + 63 >> 6)

def V_pp(op, x, y):
	A, B = (AH(x), AH(y))
	if op in ('add', 'neg', 'cmp', 'shift'):
		return 4 * max(A, B) + (3 if op == 'neg' else 2)
	if op == 'mul':
		return 8 * A * B + 4 * (A + B) + 4
	if op == 'div':
		return 6 * A + 8 if B == 1 else (A - B + 1) * (12 * B + 14) + 4 * (A + B) + 8 if A >= B else 6
	C = (A + 1) // 2
	return 4 * C + 8 + (ceil(log2(64 * C)) + 1) * (V_pp('div', x, 1 << 64 * C - 1) + V_pp('add', x, x) + V_pp('shift', x, 0) + V_pp('cmp', x, x))

class CI:
	__slots__ = ('v',)
	T = {}

	def __init__(A, v):
		A.v = v

def M(op, f):
	A = op

	def B(a, b, rev=0):
		B = a.v if isinstance(a, CI) else a
		C = b.v if isinstance(b, CI) else b
		if rev:
			B, C = (C, B)
		if not (A == 'add' and (type(b) is int and b == 0 or (type(a) is int and a == 0))):
			CI.T[A] = CI.T.get(A, 0) + V_pp(A, B, C if A != 'shift' else 0)
		return f(B, C)
	return B

def X_pp(op, f, res):
	A = M(op, f)
	return lambda a, b: res(A(a, b))
Y = lambda r: CI(r)
CI.__add__ = X_pp('add', lambda x, y: x + y, Y)
CI.__radd__ = lambda a, b: CI(M('add', lambda x, y: x + y)(a, b, 1)) if 0 else CI(M('add', lambda x, y: y + x)(a, b))
CI.__sub__ = X_pp('add', lambda x, y: x - y, Y)
CI.__rsub__ = lambda a, b: CI(M('add', lambda x, y: y - x)(a, b))
CI.__mul__ = X_pp('mul', lambda x, y: x * y, Y)
CI.__rmul__ = lambda a, b: CI(M('mul', lambda x, y: y * x)(a, b))
CI.__floordiv__ = X_pp('div', lambda x, y: x // y, Y)
CI.__rfloordiv__ = lambda a, b: CI(M('div', lambda x, y: y // x)(a, b))
CI.__lshift__ = X_pp('shift', lambda x, y: x << y, Y)
CI.__rshift__ = X_pp('shift', lambda x, y: x >> y, Y)
CI.__pow__ = lambda a, e: CI(M('mul', lambda x, y: x * x)(a, a))
CI.__neg__ = lambda a: CI(M('neg', lambda x, y: -x)(a, a))
CI.__abs__ = lambda a: CI(M('neg', lambda x, y: abs(x))(a, a))
for Al, Am in (('lt', lambda x, y: x < y), ('le', lambda x, y: x <= y), ('gt', lambda x, y: x > y), ('ge', lambda x, y: x >= y)):
	setattr(CI, '__%s__' % Al, M('cmp', Am))

def Ap(o, chk):
	A = checks_pt.pt_orb(o, 0)
	return bool(A['GX'][1] <= chk and A['EK'][1] >= 1 << 39 and (A['EK'][2] >= 1 << 39) and (A['GW'][0] < 1 << 63))

def AI(cert, orbs, chk):
	return [(bool(aa) and Ap(ac, chk), ab) for (aa, ab), ac in zip(cert, orbs)]
Aq = (125, 140, 145, 148, 150, 152, 175, 250)

def Ar():
	A = lzma.decompress(base64.b85decode(TAB))
	return (A[:4096], A[4096:])

def As(neff):
	return -log(0.5 * erfc(3.78 / sqrt(2.0))) / neff

def At(n):
	A = n + 1.0
	return A * (1.0 - 1.0 / (9.0 * A) + 3.78 / (3.0 * sqrt(A))) ** 3

def AJ(d, live=None, full=1):
	pass
	r, s = Ar()
	t = _ht_load(ledger.data_member('ht_pool.b85'))
	u, e = (t['L'], t['runs'])
	AB = len(e)
	v = len(u)
	w = [(e[0][aa][0], sum((B[aa][1] for B in e))) for aa in range(v)]
	L = [[(u[ab] + 2 * aq, ar, r[256 * ao + 8 * ab + ap], s[256 * ao + 8 * ab + ap], at / 1000000.0) for ao in range(AB) for ap, (aq, ar, at) in enumerate(e[ao][ab][2])] for ab in range(v)]
	j = []
	for (R, AC), x in zip(w, L):
		z = len(x)
		AD = R * (z - 1.0) / (AC - 1.0)
		j += [AD * av / au / z for au, av, aw, ax, ay in x]
	A0 = sum(j) ** 2 / sum((A * A for A in j))
	V = checks_pt.PT_GATES[checks_pt.PT_G] * 5
	H = dict(draws=sum((len(A) for A in L)), n_eff=round(A0, 1), gates={}, bands={}, z=3.78)

	def M(val, dom=None, valx=None):
		return pp_ht(w, [[(aI / aG if dom is None or dom(aG, aF) else 0.0, valx(aF, aH, aJ) if valx else val(aF, aH)) for aG, aI, aF, aH, aJ in aE] for aE in L])
	AE = checks_pt.PT_GATES[checks_pt.PT_G] * 5
	R = ledger
	AS = R.C_LAT_LEAF
	for g in Aq if full else (AE,):
		k = sum((B > g for A in L for C, D, B, E, F in A))
		h, m = M(lambda e, o, g=g: 1.0 if e > g else 0.0)
		X = As(A0) if k == 0 else h + 3.78 * m
		Q, Y = M(None, None, lambda e, o, u, g=g: max(o / 16.0 - u, 0.0) if e > g else 0.0)
		H['gates'][round(g * 0.002, 3)] = dict(events=k, weighted_fraction=round(h, 5), se=round(m, 5), bound=round(X, 5), zero_event_bound=k == 0, excess_mean=round(Q, 5), excess_se=round(Y, 5))
	AT = H['gates'][round(V * 0.002, 3)]
	for X in sorted({N(aD) for aC in L for aD, aB, aB, aB, aB in aC}) if full else [N(2.0 ** (ledger.OP['lx2'] - 1e-09))]:
		i = [az for aA in L for az in aA if N(az[0]) == X]
		h, m = M(lambda e, o: 1.0 if e > V else 0.0, lambda p, e, b=X: N(p) == b)
		H['bands'][round(ledger.OP['p_lat'] + 1.5 * X, 1)] = dict(draws=len(i), events=sum((A[2] > V for A in i)), eps_max_pct=round(max((A[2] for A in i)) * 0.002, 4), weighted_fraction=round(h, 5), old_price_max=round(max((A[3] for A in i)) / 16.0, 3))
	AF = N(2.0 ** max(H['bands']))
	A1, A5 = M(lambda e, o: o / 16.0, lambda p, e: N(p) >= AF)
	AG, AH = M(lambda e, o: o / 16.0)
	H['old_price'] = dict(top_band_from_log2p=max(H['bands']), top_wmean=round(A1, 3), top_se=round(A5, 3), top_bound=round(A1 + 3.78 * A5, 3), all_wmean=round(AG, 4), all_se=round(AH, 4), max_orbit=round(max((B[3] for A in L for B in A)) / 16.0, 3))
	A6 = [ae / 16.0 for ac in L for af, ag, ad, ae, ah in ac if ad > 150]
	A7 = [ak for ai in L for al, am, aj, an, ak in ai if aj > 150]
	a = len(A6)
	AI, AJ = M(lambda e, o: 1.0 if e > 150 else 0.0)
	AK, AM = M(lambda e, o: o / 16.0, lambda p, e: e > 150)
	Q, Y = M(None, None, lambda e, o, u: max(o / 16.0 - u, 0.0) if e > 150 else 0.0)
	AN, AO = M(None, lambda p, e: e > 150, lambda e, o, u: u)
	n = At(a) / a if a else 0.0
	H['stress'] = dict(gate_pct=round(150 * 0.002, 3), events=a, weighted_fraction=round(AI, 5), se=round(AJ, 5), cond_price=round(AK, 3), cond_se=round(AM, 3), max_price=round(max(A6 or [0.0]), 3), own_price=round(AN, 3), own_se=round(AO, 3), own_min=round(min(A7 or [0.0]), 3), own_max=round(max(A7 or [0.0]), 3), excess_mean=round(Q, 5), excess_se=round(Y, 5), excess_bound=round(Q + 3.78 * Y, 5), poisson_factor=round(n, 3), excess_poisson=round(Q * n, 5), bound=round(max(Q + 3.78 * Y, Q * n), 5))
	H['declared'] = dict(PT_FB_EXC=R.PT_FB_EXC, gate_pct=round(V * 0.002, 2), stress_gate_pct=round(150 * 0.002, 3))
	H['excess_ok'] = bool(a >= 5 and H['stress']['bound'] <= R.PT_FB_EXC)
	H['PT_FB_EXC_over_bound'] = round(R.PT_FB_EXC / max(H['stress']['bound'], 1e-12), 2)
	H['statement'] = 'F_S = production-weighted mean (the pool estimator over the %d stored draws) of (P_old - x)+ 1[e > stress gate %.2f %%], an upper bound of the fallback excess at the design gate %.2f %% (proof.md 8.3); bound = max(estimate + 3.78 SE, estimate x the Poisson upper-limit factor of the number of events); a statistic of 16 stored runs, not an algorithmic guarantee' % (H['draws'], 150 * 0.002, V * 0.002)
	if live:
		o, A8, A9 = live
		p = 0
		for AP, (AQ, AR) in enumerate(A8):
			p += (255 if not AQ else -(-AR * 50000 >> 64)) != r[256 * (o - 1) + AP]
		H['row_check'] = dict(hb=o, orbits=len(A8), eps_mismatch=p)
		if A9:
			H['row_check']['old_price_mismatch'] = sum((abs(ceil(16 * B - 1e-09) - s[256 * (o - 1) + A]) > 1 for A, B in enumerate(A9)))
		H['row_ok'] = bool(p == 0 and (not H['row_check'].get('old_price_mismatch')))
	return H

def AK(O, A, SEG):
	B = SEG
	C = A.sym
	F = (1 << C['PBITS']) - 1
	I = sum(checks_pt.pt_pair_cost(O, A, 0, F).values())
	J = len(checks_pt.pt_geo(O, 0, F))
	H = checks_pt.pt_e3(O, 0, 1 << C['EBITS'])
	K = max(0, 1 - H[0]) if H else 0
	return 16 + 5 * K + B['pin_regs'] + 2 * (B['entry_go'] + B['pin_regs'] + I + 14 + 17 * J) + B['entry_m1'] + B[h_pp]

def pp_light(d, chk):
	B = AI(checks_pt.CERT, checks_lattice.PT_ORB, chk)
	E = list(checks_lattice.PT_OLD)
	if len(B) != 256 or len(E) != 256:
		return dict(ok=False, error='no replayed run')
	A = AJ(d, (checks_lattice.HT_SEED_BASE, B, E), 0)
	A['ok'] = bool(A['excess_ok'] and A['row_ok'])
	return A
'---- from stor_bound ----'
import sys
from fractions import Fraction as F_sb
from itertools import product
from math import isqrt, log2
assert ledger_tables.matmul(ledger_tables.transpose(ledger_tables.SIGMA_AUT), ledger_tables.matmul(ledger_tables.GRAM_A, ledger_tables.SIGMA_AUT)) == ledger_tables.GRAM_A, 'G not S-invariant'
assert ledger_tables.matmul(ledger_tables.SIGMA_AUT, ledger_tables.SIGMA_SQ) == [[int(ab == af) for af in range(6)] for ab in range(6)]
assert ledger_tables.DELTA >= ledger_tables.EPS_OR_MAX
assert (1 + ledger_tables.EPS_OR_MAX) * ledger_tables.W_A * ledger_tables.G_SC * F_sb(56883, 100) ** 2 <= (1 + ledger_tables.DELTA) * ledger_tables.T12_MAX
if __name__ == '__main__':
	import json, time as q
	A8 = q.time()
	i_sb = ledger_tables.storage_bound()
	i_sb['seconds'] = round(q.time() - A8, 3)
	print(json.dumps(i_sb, indent=1, default=str))
	sys.exit(0 if i_sb['ok'] else 1)

def ko(p):
	import io
	return io.StringIO('\n'.join((A if A == '' or A[:2] == '//' or A[-1] == ':' or (A[0] == ' ') else ' ' + A.replace(',', ', ') for A in open(p, encoding='ascii').read().split('\n'))))
'---- from v25_verify ----'
h_v25 = list
from builtins import eval as C9
import math, random, re
from bisect import bisect_left
from pathlib import Path
from math import log, log2, sqrt, ceil, exp
F_v25 = (1 << 64) - 1
D = re.compile
K = {}

def verify_nonprim_hnf_witnesses():
	X = ledger.load_data()['pool_quad']
	if checks_algebra._OHM_CACHE is None:
		checks_algebra.is_ideal_primitive_oh([1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0])
	O = checks_algebra._OHM_CACHE

	def D(u, v):
		return [sum((u[B] * v[C] * O[B][C][ac] for B in range(6) for C in range(6))) for ac in range(6)]

	def F(v):
		return [[sum((v[A] * O[A][ad][ae] for A in range(6))) for ae in range(6)] for ad in range(6)]

	def P(rows):
		B = [af[:] for af in rows]
		I = 1
		E = 0
		for F in range(6):
			while True:
				G = [ag for ag in range(E, len(B)) if B[ag][F] != 0]
				if len(G) == 1:
					D = G[0]
					if D != E:
						B[E], B[D] = (B[D], B[E])
					if B[E][F] < 0:
						B[E] = [-ai for ai in B[E]]
					I *= B[E][F]
					E += 1
					break
				D = min(G, key=lambda i: abs(B[i][F]))
				if B[D][F] < 0:
					B[D] = [-ah for ah in B[D]]
				K = B[D][F]
				L = B[D]
				for H in G:
					if H == D:
						continue
					M = B[H][F] // K
					N = B[H]
					for J in range(F, 6):
						N[J] -= M * L[J]
		return I
	Q = [-1, -1, -1, -1, 1, -1]
	assert [sum((Q[A] * ledger.ZK_NUM[A][aa] for A in range(6))) // 3 for aa in range(6)] == ledger.W_COEFFS
	R = True
	H = []
	for Y, I, J in X['nonprim_witnesses']:
		B = P(F(I) + F(J))
		S = D(I, I)
		Z = D(J, J)
		a = D(Q, S)
		U = abs(P(F([Z[ab] + (ledger.U_BN254 + 1) * a[ab] + 2 * S[ab] for ab in range(6)])))
		K = U % (B * B) == 0
		b = U // (B * B) if K else 0
		L = 0
		N = b
		while N > 0 and N & 1 == 0:
			L += 1
			N >>= 1
		W = B == Y and K and (L in (0, 3, 6))
		R &= W
		H.append(dict(N_I=B, divides_Ng_sq=K, v2_NJ=L, ok=W))
	return dict(ok=R, n_checked=len(H), witnesses=H)

def _ht_load(raw):
	import json, lzma, base64 as Q
	S, Y, K = lzma.decompress(Q.b85decode(raw)).partition(b'\n')
	F = json.loads(S)
	H, G, I, L, O = (F['R'], F['G'], F['kw'], F['stw'], F['iuw'])
	M = len(I)
	B = 0
	J = H * M
	D = H * G
	T = [int.from_bytes(K[B + aa:B + aa + L], 'little') for aa in range(0, J * L, L)]
	B += J * L
	P = []
	for N in range(M):
		U = [K[B + ad * D:B + ad * D + D] for ad in range(I[N])]
		B += I[N] * D
		P.append([sum((U[A][af] << 8 * (I[N] - 1 - A) for A in range(I[N]))) for af in range(D)])
	V = K[B:B + J * G]
	B += J * G
	D = J * G
	W = [K[B + ab * D:B + ab * D + D] for ab in range(O)]
	X = [sum((W[A][ac] << 8 * (O - 1 - A) for A in range(O))) + F['iu0'] for ac in range(D)]
	return {'L': F['L'], 'runs': [[[F['M'][ag], T[ae * M + ag], [[P[ag][ae * G + ah], V[(ag * H + ae) * G + ah], X[(ag * H + ae) * G + ah]] for ah in range(G)]] for ag in range(M)] for ae in range(H)]}

def verify_ht_pool(lat, extrap_factor=None):
	W = extrap_factor
	H = lat
	import json, lzma, base64
	X = _ht_load(ledger.data_member('ht_pool.b85'))
	B, K = (X['runs'], X['L'])
	Z = H['prod_256orb_run']
	s = H['prod_256orb_strata_ht']
	t = B[Z - 1]
	P = 0
	for u, ((L, N, a), (w, x, b)) in enumerate(zip(t, s)):
		if L != w or N != x or len(a) != len(b):
			P += 1
			continue
		for (y, z, A0), (A1, A2, A3) in zip(a, b):
			if K[u] + 2 * y != A1 or z != A2 or abs(A0 - A3 * 1000000.0) > 1.0:
				P += 1
	D = 8 * len(B)
	e = [(B[0][aa][0], sum((B[aa][1] for B in B)), [(K[aa] + 2 * af, ag, ah / 1000000.0) for ae in B for af, ag, ah in ae[aa][2]]) for aa in range(len(K))]
	f = S = 0.0
	for L, N, Q in e:
		F = L * (D - 1.0) / (N - 1.0)
		f += F * sum((B * C / A for A, B, C in Q)) / D
		S += F * sum((B / A for A, B, C in Q)) / D
	R = f / S
	g = 0.0
	for L, N, Q in e:
		F = L * (D - 1.0) / (N - 1.0)
		h = [ac / ab * (ad - R) for ab, ac, ad in Q]
		U = sum(h) / D
		A4 = sum(((A - U) ** 2 for A in h)) / (D - 1)
		i = F * F / (D - 2.0)
		g += (F * F + i) * (A4 / D) + i * U * U
	V = sqrt(g) / S
	O = W if W is not None else H['prod_256orb_extrap_factor']
	j = H['prod_256orb_gauss_wmean_ht_ir']
	m = H['prod_256orb_gauss_se_strat_ir']
	n = j + 3.0 * m
	A5 = O * (R + 3.0 * V)
	o = R + (O - 1.0) * n + O * 3.0 * V

	def A6(strata, Kd):
		I = strata
		A = Kd
		K = D = 0.0
		for F, G, C in I:
			B = F * (A - 1.0) / (G - 1.0)
			K += B * sum((B * C / A for A, B, C in C)) / A
			D += B * sum((B / A for A, B, C in C)) / A
		L = K / D
		M = 0.0
		for F, G, C in I:
			B = F * (A - 1.0) / (G - 1.0)
			N = [aq / ap * (ar - L) for ap, aq, ar in C]
			H = sum(N) / A
			M += (B * B + B * B / (A - 2.0)) * (sum(((A - H) ** 2 for A in N)) / (A - 1) / A) + B * B / (A - 2.0) * H * H
		return (L, sqrt(M) / D)
	p = []
	q = []
	for A7 in B:
		r, A8 = A6([(aj, ak, [(K[ai] + 2 * am, an, ao / 1000000.0) for am, an, ao in al]) for ai, (aj, ak, al) in enumerate(A7)], 8)
		p.append(round(r, 3))
		q.append(round(O * (r + 3.0 * A8), 3))
	A9 = P == 0 and o <= ledger.C_LAT_LEAF and (len(B) == 16) and all((len(A) == 32 for A in B))
	return dict(ok=A9, runs=len(B), orbits=sum((len(B[D][2]) for B in B for D in range(len(K)))), replay_run=Z, replay_errs=P, pooled_R=round(R, 4), pooled_SE=round(V, 4), extrap_factor=O, live_gauss_wmean=round(j, 4), live_gauss_se=round(m, 4), live_gauss_ub=round(n, 4), pooled_bound_uniform_103=round(A5, 4), pooled_bound=round(o, 4), c_lat_leaf=ledger.C_LAT_LEAF, per_run_R=p, per_run_bound_uniform_103=q)
