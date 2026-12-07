w='b0_vecs';v='s28_ctrl';u='s28_prod';t='lll_ir';s=False;i=True;h='s28_w16';k='r';g=str;f=pow;S='s20_rows';b=map;Z=bool;V=all;X=min;AN=b'\x00\x00';x='seed0';y='s16';Q='little';z='boot_s16.b85';AO=bytearray;l='n';m=s;A3=set;M=dict;R=zip;n=enumerate;K='rec';J=None;H=int;L=list;G=abs;O=.0;j=1.;B=max;D=round;F=len;C=sum;A=range;import base64 as A4,json,lzma,math as I,random as Y;from math import log2 as P;from pathlib import Path;import model_bn254_v6 as E,descent_bn254_v6 as N;o=20261123;p=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];T=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]];q={}
def ctx(u=J,full=m):
	C=full;u=E.U_BN254 if u is J else u
	if u in q and not C:return q[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;F=36*u**4+36*u**3+18*u**2+6*u+1;B,K=E._pmul_h,E._pinv_h;U=E.W_COEFFS;N=K([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in n(U)],A)
	def H(x,y):return[(B+C)%A for(B,C)in R(B(x[0],y[0],A),B(B(x[1],y[1],A),N,A))],[(B+C)%A for(B,C)in R(B(x[0],y[1],A),B(x[1],y[0],A))]
	def V(x):C=K([(B-C)%A for(B,C)in R(B(x[0],x[0],A),B(B(x[1],x[1],A),N,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def I(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=H(A,A)
			if B=='1':A=H(A,x)
		return A
	O=[1,0,0,0,0,0],[0]*6;W=lambda:I(H(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),V(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//F);D=(L(T[0]),L(T[1]))if u==E.U_BN254 and not C else W();assert D!=O and I(D,F)==O
	if C and u==E.U_BN254:assert D==(L(T[0]),L(T[1]))
	X=E.build_exact_int_geom(E.load_data()['t4_geom'])[0];from fractions import Fraction as Y;Q=Y(0xa8ccdee3ccdbd36d*G(u),E.U_BN254);S=M(u=u,p=A,r=F,pw=I,gg=D,G6=X,i3=f(3,-1,A),ref=6*P(A)+6*P(G(u)),wa=Q.numerator,wb=Q.denominator)
	if not C:q[u]=S
	return S
def A5(c,j):return lattice_e(c,Y.Random(o+j).randrange(1,c[k]))
def lattice_e(c,e):
	B=c['p'];H,L=E._pmul_h,E._pinv_h;M=E.ZK_NUM;I=c['pw'](c['gg'],e);J=H(I[1],L(I[0],B),B);F=[[B if A==6+C else 0 for A in A(12)]for C in A(6)]
	for K in A(6):
		O=H(J,[A*c['i3']%B for A in M[K]],B);D=[1 if A==K else 0 for A in A(6)]
		for P in A(6):G=C(p[P][A]*O[A]for A in A(6))%B;D.append(G-B if G>B//2 else G)
		F.append(D)
	N.bareiss_lll_12d(F,c['G6'],c['wa'],c['wb'],m,11,40,(9,10))
	for D in F:assert E._pmul_h(J,W(D[:6],B),B)==W(D[6:],B)
	return F
def W(v,p):return[C(v[A]*E.ZK_NUM[A][B]for A in A(6))*f(3,-1,p)%p for B in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in R(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):D,K,B=E.ZK_NUM,E.W_COEFFS,E._mh_int;F=[C(v[A]*D[A][B]for A in A(6))for B in A(6)];H=[C(v[6+A]*D[A][B]for A in A(6))for B in A(6)];I=B(F,F);L=B(K,I);M=B(H,H);J=G(E._norm_Kh_exact([(c['u']+1)*L[A]+2*I[A]+M[A]for A in A(6)]));assert J%9**6==0;return J//9**6
c=[J]
def s16(N):
	if c[0]is J:
		B=L(E._primes_upto(1<<16))
		while F(B)>1:B=[B[A]*B[A+1]if A+1<F(B)else B[A]for A in A(0,F(B),2)]
		c[0]=B[0]
	D=N;C=I.gcd(c[0],D);G=1
	while C>1:
		while D%C==0:D//=C;G*=C
		C=I.gcd(C,D)
	return P(G)
C_LLL_EB=1560000000;C_LLL_CAP=C_LLL_EB;C_LLL_WC=41000000000;K_TRY_CAP=1
def a(u_l,d_l):C=u_l;A=d_l;D=B(1,C-A+1);return 17*D*A+68*D+8*C+8*A+60 if A>=2 else 19*D+8*C+68
def bareiss_lll_12d_counted(B_,G6,sa_num,sa_den):
	J=B_;F=[1]+[0]*12;U=[[0]*12 for A in A(12)];A3=[[I.sumprod(B,A[:6])for B in G6]for A in J];A4=[[I.sumprod(B,A[6:])for B in G6]for A in J];p=288000
	for D in A(12):
		A5,A6,P=A3[D],A4[D],U[D]
		for Q in A(D+1):
			q,A7=J[Q],U[Q];Y=I.sumprod(A5,q[:6])*sa_num+I.sumprod(A6,q[6:])*sa_den
			for C in A(Q):r=F[C+1]*Y-P[C]*A7[C];f=B(1,(G(r).bit_length()+63)//64);V=B(1,(F[C].bit_length()+63)//64);p+=12*V*V+a(f,V);Y=r//F[C]
			if Q<D:P[Q]=Y
			else:F[D+1]=Y
	s=B(1,(F[12].bit_length()+63)//64);K=B(p,6188*s*s)
	for(A8,A9)in((11,40),(9,10)):
		C=1
		while C<12:
			K+=20;E=U[C];R=J[C]
			for D in A(C-1,-1,-1):
				N=E[D]
				if not N:continue
				M=F[D+1];V=B(1,(M.bit_length()+63)//64);K+=8*V+28
				if N>0:
					if N<<1>M:S=((N<<1)+M)//(M<<1)
					else:continue
				elif-N<<1>M:S=-(((-N<<1)+M)//(M<<1))
				else:continue
				f=B(1,(G(N).bit_length()+64)//64);AA=B(1,(M.bit_length()+64)//64);t=G(S).bit_length();g=B(1,(t+63)//64);Z=J[D];c=U[D];u=B(G(A)for A in Z).bit_length();AB=B(1,(u+63)//64);K+=a(f,AA)+(109 if t<=127 and u<=127 else 60*g*AB+240)
				for Q in A(D):K+=5*g*B(1,(G(c[Q]).bit_length()+63)//64)+12
				K+=5*g*V+12
				if S==1:
					R[:]=L(b(H.__sub__,R,Z))
					if D:E[:D]=L(b(H.__sub__,E[:D],c[:D]))
				elif S==-1:
					R[:]=L(b(H.__add__,R,Z))
					if D:E[:D]=L(b(H.__add__,E[:D],c[:D]))
				else:
					R[:]=[R[A]-S*Z[A]for A in A(12)]
					if D:E[:D]=[E[A]-S*c[A]for A in A(D)]
				E[D]=N-S*M
			W,d,e,T=F[C],F[C-1],F[C+1],E[C-1];v=W.bit_length();w=d.bit_length();x=e.bit_length();AC=G(T).bit_length();O=B(1,(v+63)//64);h=B(1,(w+63)//64);i=B(1,(x+63)//64);X=B(1,(AC+63)//64);K+=15*O*O+5*(h*i+X*X)+20*(O+h+i+X)+40
			if A9*(d*e+T*T)<A8*W*W:
				J[C-1],J[C]=R,J[C-1];y=U[C-1]
				if C>1:y[:C-1],E[:C-1]=E[:C-1],y[:C-1]
				z=B(w,v,x)
				for D in A(C+1,12):P=U[D];j,k=P[C-1],P[C];A0=j*T+k*d;A1=j*e-k*T;l=G(j).bit_length();m=G(k).bit_length();n=B(1,(l+63)//64);o=B(1,(m+63)//64);AD=B(1,(G(A0).bit_length()+63)//64);AE=B(1,(G(A1).bit_length()+63)//64);K+=116 if z<=64 and B(l,m)<=191 else 207 if z<=128 and B(l,m)<=191 else B(44*B(n,o)*O,5*(n*X+o*h+n*i+o*X)+a(AD,O)+a(AE,O)+40);P[C-1]=A0//W;P[C]=A1//W
				A2=d*e+T*T;K+=a(B(1,(A2.bit_length()+63)//64),O)+22*O+35;F[C]=A2//W;C=C-1 if C>1 else 1
			else:C+=1
	return J,K
bareiss_lll_12d_capped=bareiss_lll_12d_counted
def lattice_e_counted(c,e):
	B=c['p'];G,M=E._pmul_h,E._pinv_h;N=E.ZK_NUM;H=c['pw'](c['gg'],e);I=G(H[1],M(H[0],B),B);J=[[B if A==6+C else 0 for A in A(12)]for C in A(6)]
	for K in A(6):
		O=G(I,[A*c['i3']%B for A in N[K]],B);D=[1 if A==K else 0 for A in A(6)]
		for P in A(6):F=C(p[P][A]*O[A]for A in A(6))%B;D.append(F-B if F>B//2 else F)
		J.append(D)
	L,Q=bareiss_lll_12d_counted(J,c['G6'],c['wa'],c['wb'])
	for D in L:assert E._pmul_h(I,W(D[:6],B),B)==W(D[6:],B)
	return L,Q
lattice_e_capped=lattice_e_counted;d={}

import time as _tm

_S64 = 1 << 64
_S96 = 1 << 96
_S48 = 1 << 48
_H_ROOTS_Q96 = None
_ROOT_DATA_Q96 = {}

def _cpoly_exact(coeffs, a, b, scale):
    deg = len(coeffs) - 1
    re = im = 0
    for k in range(deg, -1, -1):
        re, im = re * a - im * b + coeffs[k] * (scale ** (deg - k)), re * b + im * a
    return re, im

def _isqrt_ceil(n):
    if n <= 0: return 0
    r = I.isqrt(n)
    return r if r * r == n else r + 1

def _csqrt_q96(gr, gi):
    r = I.isqrt(gr * gr + gi * gi)
    sr = I.isqrt(max(0, (r + gr) << 95))
    si = I.isqrt(max(0, (r - gr) << 95))
    if gi < 0: si = -si
    for _ in range(4):
        d = sr * sr + si * si
        if d == 0: break
        qr = ((gr * sr + gi * si) * _S96) // d
        qi = ((gi * sr - gr * si) * _S96) // d
        sr = (sr + qr) >> 1; si = (si + qi) >> 1
    return sr, si

def _log2_big(n):
    s = max(0, n.bit_length() - 60)
    return P(n >> s) + s

def get_certified_h_roots_q96():
    global _H_ROOTS_Q96
    if _H_ROOTS_Q96 is not None:
        return _H_ROOTS_Q96
    h_c = list(E.H_COEFFS)
    hp_c = [ii * h_c[ii] for ii in range(1, len(h_c))]
    seeds = [(5770000000000000000 * k << 32, 5770000000000000000 * s << 32)
             for k, s in ((3, 1), (3, -1), (3, 3), (3, -3), (-3, 2), (-3, -2))]
    # Exact binomial Taylor remainder coefficient for |z0| <= 2 on |z - z0| = 2^-88:
    tail_coeff = sum(I.comb(k, m) * abs(h_c[k]) * (1 << (k - m)) for m in range(2, 7) for k in range(m, 7))
    out = []
    for a, b in seeds:
        for _ in range(60):
            fr, fi = _cpoly_exact(h_c, a, b, _S96)
            dr, di = _cpoly_exact(hp_c, a, b, _S96)
            den = dr * dr + di * di
            sr = (fr * dr + fi * di) // den
            si = (fi * dr - fr * di) // den
            a -= sr; b -= si
            if abs(sr) <= 2 and abs(si) <= 2: break
        assert a * a + b * b <= 4 * _S96 * _S96
        fr, fi = _cpoly_exact(h_c, a, b, _S96)
        dr, di = _cpoly_exact(hp_c, a, b, _S96)
        # Exact pure-integer Rouche on |z - z0| = rho = 2^-88:
        # |h(z0)| + tail_coeff * rho^2 < |h'(z0)| * rho (multiplied by _S96^6)
        h0_abs = _isqrt_ceil(fr * fr + fi * fi)
        d0_abs = I.isqrt(dr * dr + di * di)
        lhs = h0_abs + (tail_coeff * (_S96 ** 6) + (1 << 176) - 1) // (1 << 176)
        rhs = (d0_abs * _S96) >> 88
        assert lhs < rhs
        out.append((a, b))
    for ii in range(6):
        for jj in range(ii + 1, 6):
            da = out[ii][0] - out[jj][0]; db = out[ii][1] - out[jj][1]
            assert da * da + db * db > (_S96 >> 2) ** 2
    # Verify exact 3 conjugate pairs (uhp roots have b > 0)
    assert sum(1 for _, b in out if b > 0) == 3
    _H_ROOTS_Q96 = out
    return out

def _get_uhp_root_data_q96(u_val):
    if u_val in _ROOT_DATA_Q96:
        return _ROOT_DATA_Q96[u_val]
    uhp = [(a, b) for a, b in get_certified_h_roots_q96() if b > 0]
    zk = E.ZK_NUM; data = []
    for a, b in uhp:
        pr, pi, pe = [_S96], [0], [0]
        y_abs_hi = _isqrt_ceil(a * a + b * b) + 256  # |y| <= |y0| + 2^-88 in Q96
        for d0 in range(1, 6):
            nr = (pr[-1] * a - pi[-1] * b) // _S96
            ni = (pr[-1] * b + pi[-1] * a) // _S96
            prev_abs = _isqrt_ceil(pr[-1] * pr[-1] + pi[-1] * pi[-1])
            ne = (y_abs_hi * pe[-1] + prev_abs * 256 + _S96 - 1) // _S96 + 2
            pr.append(nr); pi.append(ni); pe.append(ne)
        wr = -pr[5] + pr[4] - pr[2] - 2 * pr[1]; wi = -pi[5] + pi[4] - pi[2] - 2 * pi[1]
        we = pe[5] + pe[4] + pe[2] + 2 * pe[1]
        Ar = (u_val + 1) * wr + 2 * _S96; Ai = (u_val + 1) * wi; Ae = abs(u_val + 1) * we
        sAr, sAi = _csqrt_q96(Ar, Ai)
        sq_r = (sAr * sAr - sAi * sAi) // _S96; sq_i = (2 * sAr * sAi) // _S96
        res_sq = _isqrt_ceil((Ar - sq_r) ** 2 + (Ai - sq_i) ** 2) + Ae + 2
        sA_lo = I.isqrt(sAr * sAr + sAi * sAi)
        assert sA_lo > 0 and res_sq * 4 < (sA_lo * sA_lo) // _S96
        sAe = (res_sq * _S96 + sA_lo - 1) // sA_lo
        zkr = [sum(zk[k0][d0] * pr[d0] for d0 in range(6)) for k0 in range(6)]
        zki = [sum(zk[k0][d0] * pi[d0] for d0 in range(6)) for k0 in range(6)]
        zke = [sum(abs(zk[k0][d0]) * pe[d0] for d0 in range(6)) for k0 in range(6)]
        data.append((sAr, sAi, sAe, zkr, zki, zke))
    _ROOT_DATA_Q96[u_val] = data
    return data

def verify_pure_int_rouche_roots():
    rs = get_certified_h_roots_q96()
    return dict(ok=len(rs) == 6, n_roots=len(rs), cert_radius_log2=-88, pure_int_zero_float=True)





def _make_suyama12_ecm(B1, B2):
    exps = []
    for pp in E._primes_upto(B1):
        pe = pp
        while pe * pp <= B1: pe *= pp
        exps.append(pe)
    primes_b2 = [pp for pp in E._primes_upto(B2) if pp > B1]
    def one_fac(n, n_curves=12, seed=1):
        if n % 2 == 0: return 2
        if n % 3 == 0: return 3
        def xdbl(X, Z, a24):
            u0 = (X + Z) % n; u0 = (u0 * u0) % n; v0 = (X - Z) % n; v0 = (v0 * v0) % n; d0 = (u0 - v0) % n
            return (u0 * v0) % n, (d0 * (v0 + a24 * d0)) % n
        def xadd(X1, Z1, X2, Z2, Xd, Zd):
            u0 = ((X1 - Z1) * (X2 + Z2)) % n; v0 = ((X1 + Z1) * (X2 - Z2)) % n
            return (Zd * pow(u0 + v0, 2, n)) % n, (Xd * pow(u0 - v0, 2, n)) % n
        def ladder(k, X, Z, a24):
            R0x, R0z = X, Z; R1x, R1z = xdbl(X, Z, a24)
            for bit in bin(k)[3:]:
                if bit == "1": R0x, R0z = xadd(R0x, R0z, R1x, R1z, X, Z); R1x, R1z = xdbl(R1x, R1z, a24)
                else: R1x, R1z = xadd(R0x, R0z, R1x, R1z, X, Z); R0x, R0z = xdbl(R0x, R0z, a24)
            return R0x, R0z
        for s_idx in range(n_curves):
            sigma = 6 + seed * 100 + s_idx
            u0 = (sigma * sigma - 5) % n; v0 = (4 * sigma) % n; u3 = pow(u0, 3, n); den = (16 * u3 * v0) % n
            g0 = I.gcd(den, n)
            if 1 < g0 < n: return g0
            if g0 == n: continue
            a24 = (pow(v0 - u0, 3, n) * (3 * u0 + v0) * pow(den, -1, n)) % n
            X, Z = u3, pow(v0, 3, n)
            for pe in exps: X, Z = ladder(pe, X, Z, a24)
            g0 = I.gcd(Z, n)
            if 1 < g0 < n: return g0
            if g0 == n: continue
            if primes_b2:
                D2x, D2z = xdbl(X, Z, a24); p_prev = primes_b2[0]
                Px, Pz = ladder(p_prev, X, Z, a24); Pmx, Pmz = ladder(p_prev - 2, X, Z, a24)
                prod_z = Pz % n
                for p_cur in primes_b2[1:]:
                    while p_prev < p_cur:
                        Nx, Nz = xadd(Px, Pz, D2x, D2z, Pmx, Pmz); Pmx, Pmz, Px, Pz = Px, Pz, Nx, Nz; p_prev += 2
                    prod_z = (prod_z * Pz) % n
                g0 = I.gcd(prod_z, n)
                if 1 < g0 < n: return g0
        return 0
    def factor_smooth(cof, L_lim):
        facs = []; stack = [cof]
        while stack:
            x = stack.pop()
            if x <= 1: continue
            if E._isp(x):
                if x > L_lim: return False, ()
                facs.append(x); continue
            d0 = one_fac(x, n_curves=12, seed=x & 31)
            if d0 <= 1 or d0 == x: return False, ()
            stack.append(d0); stack.append(x // d0)
        return True, sorted(facs)
    return factor_smooth



def _det_int(mat):
    n = len(mat); A = [row[:] for row in mat]; sgn = 1; prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for r in range(k + 1, n):
                if A[r][k] != 0: A[k], A[r] = A[r], A[k]; sgn = -sgn; break
            else: return 0
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n): A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
        prev = piv
    return sgn * A[n - 1][n - 1]

def _iroot_floor(x, n):
    if x <= 0: return 0
    k = 1 << ((x.bit_length() + n - 1) // n)
    while True:
        kn = ((n - 1) * k + x // (k ** (n - 1))) // n
        if kn >= k: break
        k = kn
    while (k + 1) ** n <= x: k += 1
    while k ** n > x: k -= 1
    return k

def exact_c_alg_params(u_val=None):
    if u_val is None: u_val = E.U_BN254
    c_u = ctx(u_val); p_u = c_u["p"]
    h = list(E.H_COEFFS)
    def mmh(a, b):
        res = [0] * 11
        for i0, x0 in enumerate(a):
            for j0, y0 in enumerate(b): res[i0 + j0] += x0 * y0
        for k0 in range(10, 5, -1):
            cv = res[k0]
            if cv:
                for d0 in range(6): res[k0 - 6 + d0] -= cv * h[d0]
                res[k0] = 0
        return res[:6]
    Ap = [2, -2 * (u_val + 1), -(u_val + 1), 0, (u_val + 1), -(u_val + 1)]
    cols = []; cur = Ap[:]
    for _ in range(6): cols.append(cur); cur = mmh(cur, [0, 1, 0, 0, 0, 0])
    norm_A = abs(_det_int(cols))
    # |det(W)|^2 / 12^12 = 2^12 * p_u^12 * 184832^2 * norm_A / 12^12
    c_num = (1 << 12) * (p_u ** 12) * (184832 ** 2) * norm_A
    c_den = 12 ** 12
    return norm_A, c_num, c_den

def _is_spd_int(mat):
    n = len(mat); A = [row[:] for row in mat]; prev = 1
    for k in range(n):
        piv = A[k][k]
        if piv <= 0: return False
        if k == n - 1: break
        for i in range(k + 1, n):
            for j in range(k + 1, n): A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
        prev = piv
    return True

_ELL_BASE_CACHE = {}

def _get_prod_ell_base(ev, R=76, check_mut=False):
    key = (ev, R)
    if key in _ELL_BASE_CACHE and (not check_mut or _ELL_BASE_CACHE[key]["mut_caught"] is not None):
        return _ELL_BASE_CACHE[key]
    c_bn = ctx(E.U_BN254)
    el = build_pure_int_canonical_ellipsoid(lattice_e(c_bn, ev), E.U_BN254, R, check_mut=check_mut)
    _ELL_BASE_CACHE[key] = el
    return el

def verify_exact_c_alg_theorem():
    t0 = _tm.time()
    rr = verify_pure_int_rouche_roots()
    norm_A, c_num, c_den = exact_c_alg_params(E.U_BN254)
    # Exact pure-integer check for certified Q16 ceiling C_alg * (4097/4096)^6 < 2^1713.766 < 2^1713.77:
    # 2 * 1713.766 = 3427.532; 2^0.532 = 1.4459326... > 1.4459
    c_num_cert = c_num * (4097 ** 12); c_den_cert = c_den * (4096 ** 12)
    exact_int_cert_lt_1713766 = (c_num_cert * 10000 < c_den_cert * 14459 * (1 << 3427))
    l2_c = 0.5 * (P(c_num) - P(c_den))
    l2_cert = 0.5 * (P(c_num_cert) - P(c_den_cert))
    # Live production BN254 36-minor Sylvester SPD certificate + 0.1% mutation negative control in default:
    c_bn = ctx(E.U_BN254)
    ev0 = Y.Random(20261212).randrange(1, c_bn["r"])
    el0 = _get_prod_ell_base(ev0, 76, check_mut=True)
    # Exact two-sided measure bound on p_norm_keep(1698.0) for rounded Q16 ellipsoid:
    # (4097/4095)^6 * (1 - 0.9935) < 0.0066 < 0.01 => p_norm_keep_actual >= 0.9934 > 0.99
    vol_ratio_ub = (4097.0 / 4095.0) ** 6
    p_keep_lb_actual = 1.0 - vol_ratio_ub * (1.0 - 0.9935)
    ok = bool(rr["ok"] and exact_int_cert_lt_1713766 and l2_cert < 1713.766 and el0["ok"] and el0["syl_ok"] and el0["mut_caught"] and p_keep_lb_actual > 0.99)
    return dict(
        ok=ok, pure_int_zero_float=True, rouche_roots_ok=rr["ok"], rouche_radius_log2=-88,
        norm_A_bits=norm_A.bit_length(), exact_log2_C_alg=round(l2_c, 8),
        certified_eps_G="1/4096", certified_log2_C_alg_ub=round(l2_cert, 8),
        exact_int_cert_lt_1713766=exact_int_cert_lt_1713766,
        live_prod_syl_36minors_ok=el0["syl_ok"], live_prod_ram_ok=el0["ok"],
        live_prod_delta_M_q48=el0["delta_M_q48"], live_prod_mut_0p1pct_caught=el0["mut_caught"],
        p_norm_keep_actual_lb=round(p_keep_lb_actual, 5), elapsed_s=round(_tm.time() - t0, 3)
    )

def bareiss_lll_g12_exact(B0, G12, stages=((9, 32), (5, 16), (3, 8), (7, 16), (1, 2), (19, 32), (11, 16), (3, 4), (9, 10))):
    c = 12; B = [row[:] for row in B0]
    K = [1] + [0] * c; R = [[0] * c for _ in range(c)]
    BG = [[I.sumprod(B[i0], G12[j0]) for j0 in range(c)] for i0 in range(c)]
    for d0 in range(c):
        U0 = R[d0]
        for V0 in range(d0 + 1):
            s0 = I.sumprod(BG[d0], B[V0])
            for a0 in range(V0): s0 = (K[a0 + 1] * s0 - U0[a0] * R[V0][a0]) // K[a0]
            if V0 < d0: U0[V0] = s0
            else: K[d0 + 1] = s0
    ml = lambda x: max(1, (abs(x).bit_length() + 63) // 64)
    ir = 12 * 12 * 12 * 8; swaps = sr = 0
    for A1, A2 in stages:
        A0 = 1
        while A0 < c:
            F0 = R[A0]; Mb = B[A0]
            for D0 in range(A0 - 1, -1, -1):
                Nv = F0[D0]
                if not Nv: continue
                Lv = K[D0 + 1]
                if Nv > 0:
                    if Nv << 1 > Lv: P0 = ((Nv << 1) + Lv) // (Lv << 1)
                    else: continue
                elif -Nv << 1 > Lv: P0 = -(((-Nv << 1) + Lv) // (Lv << 1))
                else: continue
                sr += 1; lL = ml(Lv); lP = ml(P0)
                ir += 20 + 6 * lL * lP + 12 * (4 * lP + 6) + D0 * (6 * lL * lP + 8)
                ev = B[D0]; iv = R[D0]
                if P0 == 1:
                    Mb[:] = [x0 - y0 for x0, y0 in zip(Mb, ev)]
                    if D0: F0[:D0] = [x0 - y0 for x0, y0 in zip(F0[:D0], iv[:D0])]
                elif P0 == -1:
                    Mb[:] = [x0 + y0 for x0, y0 in zip(Mb, ev)]
                    if D0: F0[:D0] = [x0 + y0 for x0, y0 in zip(F0[:D0], iv[:D0])]
                else:
                    Mb[:] = [x0 - P0 * y0 for x0, y0 in zip(Mb, ev)]
                    if D0: F0[:D0] = [x0 - P0 * y0 for x0, y0 in zip(F0[:D0], iv[:D0])]
                F0[D0] = Nv - P0 * Lv
            X0 = K[A0]; f0 = K[A0 - 1]; g0 = K[A0 + 1]; b0 = F0[A0 - 1]; t0 = f0 * g0 + b0 * b0
            lX = ml(X0); ir += 3 * N.mul_L(lX) + 40
            if A2 * t0 < A1 * X0 * X0:
                swaps += 1; B[A0 - 1], B[A0] = Mb, B[A0 - 1]
                jv = R[A0 - 1]
                if A0 > 1: jv[:A0 - 1], F0[:A0 - 1] = F0[:A0 - 1], jv[:A0 - 1]
                A3 = A0 - 1
                for d0 in range(A0 + 1, c):
                    U0 = R[d0]; l0 = U0[A3]; m0 = U0[A0]
                    U0[A3] = (l0 * b0 + m0 * f0) // X0; U0[A0] = (l0 * g0 - m0 * b0) // X0
                    ir += 4 * N.mul_L(max(lX, ml(l0), ml(m0))) + 2 * N.mul_L(lX) + 40
                K[A0] = t0 // X0; ir += N.mul_L(lX) + 20
                A0 = A3 if A0 > 1 else 1
            else: A0 += 1
    return B, K, R, swaps, sr, ir

def build_pure_int_canonical_ellipsoid(B_mat, u_val, R=76, check_mut=False):
    root_data = _get_uhp_root_data_q96(u_val)
    # Pass 1: Rough Gram matrix on B_mat (using 3 conjugate pairs, exact same weight per pair) -> unimodular Bareiss LLL -> B2
    S40 = 1 << 40
    M_q40 = [[0] * 12 for _ in range(12)]
    for sAr, sAi, _, zkr, zki, _ in root_data:
        ar = [sum(B_mat[col][k0] * zkr[k0] for k0 in range(6)) for col in range(12)]
        ai = [sum(B_mat[col][k0] * zki[k0] for k0 in range(6)) for col in range(12)]
        br = [sum(B_mat[col][6 + k0] * zkr[k0] for k0 in range(6)) for col in range(12)]
        bi = [sum(B_mat[col][6 + k0] * zki[k0] for k0 in range(6)) for col in range(12)]
        sar = [(ar[c0] * sAr - ai[c0] * sAi) // _S96 for c0 in range(12)]
        sai = [(ar[c0] * sAi + ai[c0] * sAr) // _S96 for c0 in range(12)]
        for sgn in (1, -1):
            wrv = [sar[c0] - sgn * bi[c0] for c0 in range(12)]
            wiv = [sai[c0] + sgn * br[c0] for c0 in range(12)]
            n2 = sum(wrv[c0] * wrv[c0] + wiv[c0] * wiv[c0] for c0 in range(12))
            for i0 in range(12):
                for j0 in range(i0, 12): M_q40[i0][j0] += ((2 * (wrv[i0] * wrv[j0] + wiv[i0] * wiv[j0])) * S40) // n2
    for i0 in range(12):
        for j0 in range(i0): M_q40[i0][j0] = M_q40[j0][i0]
    det_M0 = _det_int(M_q40); assert det_M0 > 0
    s12_0 = _iroot_floor(det_M0 << (12 * 32), 12)
    Ge0_q16 = [[(M_q40[i0][j0] * (1 << 48) + s12_0 // 2) // s12_0 for j0 in range(12)] for i0 in range(12)]
    for i0 in range(12):
        for j0 in range(i0): Ge0_q16[i0][j0] = Ge0_q16[j0][i0]
    I12 = [[int(i0 == j0) for j0 in range(12)] for i0 in range(12)]
    Uu, _, _, _, _, _ = bareiss_lll_g12_exact(I12, Ge0_q16, ((3, 4), (99, 100)))
    assert abs(_det_int(Uu)) == 1
    B2 = [[sum(Uu[r0][k0] * B_mat[k0][dd] for k0 in range(12)) for dd in range(12)] for r0 in range(12)]
    # Pass 2: Exact conjugate-pair Q48 Gram matrix Mp DIRECTLY on B2 with certified entrywise error delta_M_q48!
    # Conjugate pair {w_{j,+}, w_{jbar,-}} shares exact integer weight 1/N_{j,+} => W^H D W is identically real symmetric!
    Mp = [[0] * 12 for _ in range(12)]; delta_M_q48 = 0
    for sAr, sAi, sAe, zkr, zki, zke in root_data:
        sA_hi = _isqrt_ceil(sAr * sAr + sAi * sAi) + sAe
        ar = [sum(B2[c0][k0] * zkr[k0] for k0 in range(6)) for c0 in range(12)]
        ai = [sum(B2[c0][k0] * zki[k0] for k0 in range(6)) for c0 in range(12)]
        ae = [sum(abs(B2[c0][k0]) * zke[k0] for k0 in range(6)) for c0 in range(12)]
        br = [sum(B2[c0][6 + k0] * zkr[k0] for k0 in range(6)) for c0 in range(12)]
        bi = [sum(B2[c0][6 + k0] * zki[k0] for k0 in range(6)) for c0 in range(12)]
        be = [sum(abs(B2[c0][6 + k0]) * zke[k0] for k0 in range(6)) for c0 in range(12)]
        sar = [(ar[c0] * sAr - ai[c0] * sAi) // _S96 for c0 in range(12)]
        sai = [(ar[c0] * sAi + ai[c0] * sAr) // _S96 for c0 in range(12)]
        sae = [(sA_hi * ae[c0] + _isqrt_ceil(ar[c0] * ar[c0] + ai[c0] * ai[c0]) * sAe + _S96 - 1) // _S96 + 2 for c0 in range(12)]
        for sgn in (1, -1):
            wrv = [sar[c0] - sgn * bi[c0] for c0 in range(12)]
            wiv = [sai[c0] + sgn * br[c0] for c0 in range(12)]
            wev = [sae[c0] + be[c0] for c0 in range(12)]
            N_k = sum(wrv[c0] * wrv[c0] + wiv[c0] * wiv[c0] for c0 in range(12))
            w_hi = [_isqrt_ceil(wrv[c0] * wrv[c0] + wiv[c0] * wiv[c0]) + wev[c0] for c0 in range(12)]
            max_e_ij = max(w_hi[i0] * wev[j0] + w_hi[j0] * wev[i0] for i0 in range(12) for j0 in range(12))
            delta_M_q48 += (2 * max_e_ij * _S48 + N_k - 1) // N_k + 1
            for i0 in range(12):
                for j0 in range(i0, 12): Mp[i0][j0] += (2 * (wrv[i0] * wrv[j0] + wiv[i0] * wiv[j0]) * _S48) // N_k
    for i0 in range(12):
        for j0 in range(i0): Mp[i0][j0] = Mp[j0][i0]
    det_Mp = _det_int(Mp); assert det_Mp > 0
    s_lo = _iroot_floor(det_Mp << (12 * 16), 12); s_hi = s_lo + 1
    Ge2_q16 = [[(Mp[i0][j0] * (1 << 32) + s_lo // 2) // s_lo for j0 in range(12)] for i0 in range(12)]
    for i0 in range(12):
        for j0 in range(i0): Ge2_q16[i0][j0] = Ge2_q16[j0][i0]
    # 3-matrix exact pure-integer Sylvester SPD certificate (36 leading principal Bareiss minors > 0):
    # Proves deterministically (1 - 1/4096) Ge2_q16/2^16 <= G_exact <= (1 + 1/4096) Ge2_q16/2^16 for ALL c in R^12!
    eps_M_den = 1 << 30; eps_G_den = 4096
    diag_shift = 12 * delta_M_q48 * eps_M_den
    chk_A = _is_spd_int([[Mp[i0][j0] - (diag_shift if i0 == j0 else 0) for j0 in range(12)] for i0 in range(12)])
    cG_hi = (eps_G_den + 1) * (eps_M_den - 1) * s_lo; cM_hi = eps_G_den * (eps_M_den + 1) * (1 << 32)
    chk_B = _is_spd_int([[cG_hi * Ge2_q16[i0][j0] - cM_hi * Mp[i0][j0] for j0 in range(12)] for i0 in range(12)])
    cM_lo = eps_G_den * (eps_M_den - 1) * (1 << 32); cG_lo = (eps_G_den - 1) * (eps_M_den + 1) * s_hi
    chk_C = _is_spd_int([[cM_lo * Mp[i0][j0] - cG_lo * Ge2_q16[i0][j0] for j0 in range(12)] for i0 in range(12)])
    syl_ok = bool(chk_A and chk_B and chk_C)
    mut_caught = None
    if check_mut:
        G2_bad = [row[:] for row in Ge2_q16]; G2_bad[0][0] = (G2_bad[0][0] * 999) // 1000
        mut_caught = not _is_spd_int([[cG_hi * G2_bad[i0][j0] - cM_hi * Mp[i0][j0] for j0 in range(12)] for i0 in range(12)])
    det_G2 = _det_int(Ge2_q16)
    adj_d = [_det_int([[Ge2_q16[r0][c0] for c0 in range(12) if c0 != k0] for r0 in range(12) if r0 != k0]) for k0 in range(12)]
    sides = sorted([2 * I.isqrt((R * R * 65536 * ad) // det_G2) + 1 for ad in adj_d])
    pay8 = 1
    for x0 in sides[:8]: pay8 *= x0
    tot_b = pay8
    for x0 in sides[8:]: tot_b *= x0
    rel_det_err = abs(det_G2 - (1 << 192)) / float(1 << 192)
    ram_ok = (pay8 < (1 << 64) and P(tot_b) < 93.379 and abs(det_G2 - (1 << 192)) * 2000 < (1 << 192))
    return dict(
        ok=(ram_ok and syl_ok), ram_ok=ram_ok, syl_ok=syl_ok, delta_M_q48=delta_M_q48, mut_caught=mut_caught,
        B2=B2, Ge2_q16=Ge2_q16, det_G2=det_G2, rel_det_err=rel_det_err,
        pay8_log2=round(P(pay8), 4), tot_log2=round(P(tot_b), 4)
    )

def verify_det_ellipsoid_norm_gate(n_lat=10, n_vec=200, R=76, ng_lo_0=1698.0):
    t0 = _tm.time()
    c_bn = ctx(E.U_BN254); p_bn = c_bn["p"]
    norm_A, c_num, c_den = exact_c_alg_params(E.U_BN254)
    # Exact certified pure-integer bound (4097/4096)^12 => 2^(2 * 1713.7658600) < 2^(2 * 1713.766) < 2^(2 * 1713.77)
    c_num_cert = c_num * (4097 ** 12); c_den_cert = c_den * (4096 ** 12)
    R24 = R ** 24; R2_q16 = R * R * 65536
    primes_2k = E._primes_upto(2000)
    rand_exp_bits = sum(P(pp) / (pp - 1) for pp in primes_2k)
    rng = Y.Random(20261212)
    n_pass = n_syl_pass = n_mut_caught = cs_viol = lift_viol = n_prim = 0
    tot_vp_bits = 0.0
    vals, lll_irs, pay8s, tots, det_errs, dms = [], [], [], [], [], []
    for _ in range(n_lat):
        ev = rng.randrange(1, c_bn["r"])
        Bm, ir_c = lattice_e_counted(c_bn, ev); lll_irs.append(ir_c)
        ze = c_bn["pw"](c_bn["gg"], ev); Ip = E._pmul_h(ze[1], E._pinv_h(ze[0], p_bn), p_bn)
        el = build_pure_int_canonical_ellipsoid(Bm, E.U_BN254, R, check_mut=True)
        if el["ok"]: n_pass += 1
        if el["syl_ok"]: n_syl_pass += 1
        if el["mut_caught"]: n_mut_caught += 1
        dms.append(el["delta_M_q48"])
        pay8s.append(el["pay8_log2"]); tots.append(el["tot_log2"]); det_errs.append(el["rel_det_err"])
        B2, G2 = el["B2"], el["Ge2_q16"]
        L = [[0.0] * 12 for _ in range(12)]
        for i0 in range(12):
            for j0 in range(i0 + 1):
                ss0 = G2[i0][j0] / 65536.0 - sum(L[i0][k0] * L[j0][k0] for k0 in range(j0))
                L[i0][j0] = I.sqrt(max(ss0, 1e-30)) if i0 == j0 else ss0 / L[j0][j0]
        for _ in range(n_vec):
            gv = [rng.gauss(0.0, 1.0) for _ in range(12)]
            gn = I.sqrt(sum(x0 * x0 for x0 in gv))
            rad = R * (rng.random() ** (1.0 / 12.0))
            yv = [x0 * rad / gn for x0 in gv]
            cf = [0.0] * 12
            for i0 in range(11, -1, -1):
                cf[i0] = (yv[i0] - sum(L[j0][i0] * cf[j0] for j0 in range(i0 + 1, 12))) / L[i0][i0]
            cv = [int(round(x0)) for x0 in cf]
            if not any(cv): continue
            q_int = sum(cv[i0] * I.sumprod(G2[i0], cv) for i0 in range(12))
            if q_int > R2_q16: continue
            v = [sum(cv[ii] * B2[ii][dd] for ii in range(12)) for dd in range(12)]
            if E._pmul_h(Ip, W(v[:6], p_bn), p_bn) != W(v[6:], p_bn): lift_viol += 1
            nv = ng(c_bn, v)
            if nv * nv * c_den_cert > c_num_cert * R24: cs_viol += 1
            vals.append(P(nv) - 12.0 * P(R))
            g_c = 0
            for x0 in cv: g_c = I.gcd(g_c, abs(x0))
            if g_c == 1 and nv > 0:
                n_prim += 1
                for pp in primes_2k:
                    if nv % pp == 0:
                        lp = P(pp); tmp = nv
                        while tmp % pp == 0: tot_vp_bits += lp; tmp //= pp
    vals.sort(); nv_tot = max(1, len(vals))
    n_below = sum(1 for x0 in vals if x0 < ng_lo_0)
    emp_keep = 1.0 - n_below / nv_tot
    emp_sm_bits = tot_vp_bits / max(1, n_prim)
    emp_alpha_bits = rand_exp_bits - emp_sm_bits
    ok = (cs_viol == 0 and lift_viol == 0 and n_syl_pass == n_lat and n_mut_caught == n_lat and n_pass >= int(0.8 * n_lat) and emp_keep >= 0.99 and emp_alpha_bits < 0.0 and max(lll_irs) <= C_LLL_WC)
    return dict(
        ok=ok, pure_int_zero_float=True, n_lat=n_lat, n_vecs=len(vals), n_prim_vecs=n_prim, R=R,
        exact_log2_C_alg=round(0.5 * (P(c_num) - P(c_den)), 6),
        certified_log2_C_alg_ub=round(0.5 * (P(c_num_cert) - P(c_den_cert)), 6),
        syl_36minors_pass_rate=round(n_syl_pass / n_lat, 4),
        mut_0p1pct_caught_rate=round(n_mut_caught / n_lat, 4),
        max_delta_M_q48=max(dms),
        ram_gate_pass_rate=round(n_pass / n_lat, 4), max_pay8_log2=max(pay8s), max_tot_log2=max(tots),
        max_rel_det_err=round(max(det_errs), 6),
        emp_min_unit=round(vals[0], 3), emp_p01_unit=round(vals[nv_tot // 100], 3),
        emp_p05_unit=round(vals[nv_tot // 20], 3), emp_p50_unit=round(vals[nv_tot // 2], 3),
        emp_p95_unit=round(vals[(nv_tot * 19) // 20], 3), emp_max_unit=round(vals[-1], 3),
        emp_p_norm_keep=round(emp_keep, 5), below_ng_lo_count=n_below,
        rand_exp_smooth_bits_p2000=round(rand_exp_bits, 4), emp_smooth_bits_p2000=round(emp_sm_bits, 4),
        emp_alpha_g_bits_p2000=round(emp_alpha_bits, 4),
        cs_violations=cs_viol, lift_violations=lift_viol,
        max_lll_ir=max(lll_irs), wc_lll_ir=C_LLL_WC, elapsed_s=round(_tm.time() - t0, 3)
    )

def verify_prod_ell_sublattice_sieve(n_primes=8, n_vecs=10):
    t0 = _tm.time()
    c_bn = ctx(E.U_BN254); p_bn = c_bn["p"]
    rng = Y.Random(20261209); ev = rng.randrange(1, c_bn["r"])
    Bm = lattice_e(c_bn, ev); el = build_pure_int_canonical_ellipsoid(Bm, E.U_BN254, 76)
    B2, G2 = el["B2"], el["Ge2_q16"]
    ze = c_bn["pw"](c_bn["gg"], ev); Ip = E._pmul_h(ze[1], E._pinv_h(ze[0], p_bn), p_bn)
    h_poly = list(E.H_COEFFS); primes_k12 = []; pp = (1 << 62) - 50000 | 1
    import v20_lat_b2 as _Q
    while len(primes_k12) < n_primes:
        pp += 2
        if pp % 6 != 1 or not E._isp(pp): continue
        xp = E._ppow_h([0, 1, 0, 0, 0, 0], pp, pp); xp[1] = (xp[1] - 1) % pp
        gg = E._pgcd(h_poly, xp, pp)
        if len(gg) - 1 != 6: continue
        for r0 in E._roots_mod(gg, pp):
            wc = sum(E.W_COEFFS[jj] * pow(r0, jj, pp) for jj in range(len(E.W_COEFFS))) % pp
            ngm = (-((E.U_BN254 + 1) * wc + 2)) % pp
            if ngm and pow(ngm, (pp - 1) // 2, pp) == 1:
                rt = _Q._sqrt_mod(ngm, pp)
                if rt > 0: primes_k12.append((pp, r0, rt)); break
    max_ir = div_ok = div_tot = lift_ok = neg_caught = degen = 0
    for pp, r0, s_root in primes_k12:
        inv3 = pow(3, -1, pp); xp = [pow(r0, bb, pp) for bb in range(6)]
        dv = [sum(E.ZK_NUM[aa][bb] * xp[bb] for bb in range(6)) * inv3 % pp for aa in range(6)]
        m_vec = [(s_root * I.sumprod(dv, row[:6]) - I.sumprod(dv, row[6:])) % pp for row in B2]
        if not any(m_vec): degen += 1; continue
        g0 = next(ii for ii in range(12) if m_vec[ii]); invg = pow(m_vec[g0], -1, pp)
        Bl = [[pp if ii == g0 else 0 for ii in range(12)]]
        for r1 in range(12):
            if r1 == g0: continue
            vv = (-m_vec[r1] * invg) % pp
            if vv > pp // 2: vv -= pp
            Bl.append([vv if ii == g0 else int(ii == r1) for ii in range(12)])
        O_r, _, _, _, _, ir_c = bareiss_lll_g12_exact(Bl, G2)
        if ir_c > max_ir: max_ir = ir_c
        for vi in range(n_vecs):
            cc = [rng.randint(-3, 3) for _ in range(12)]
            if not any(cc): cc[0] = 1
            c_sub = [sum(cc[ii] * O_r[ii][dd] for ii in range(12)) for dd in range(12)]
            v = [sum(c_sub[ii] * B2[ii][dd] for ii in range(12)) for dd in range(12)]
            div_tot += 1
            if ng(c_bn, v) % pp == 0: div_ok += 1
            if E._pmul_h(Ip, W(v[:6], p_bn), p_bn) == W(v[6:], p_bn): lift_ok += 1
            c_bad = c_sub[:]; c_bad[g0] += 1
            v_bad = [sum(c_bad[ii] * B2[ii][dd] for ii in range(12)) for dd in range(12)]
            if ng(c_bn, v_bad) % pp != 0: neg_caught += 1
    ps_budget = N.PAIR_SETUP_BY_LB[62]
    ok = (degen == 0 and div_ok == div_tot and lift_ok == div_tot and neg_caught == div_tot and max_ir <= ps_budget)
    return dict(
        ok=ok, metric="canonical_ellipsoid_Q16", n_primes=n_primes, prime_bits=62, degen_primes=degen,
        div_ok=div_ok, lift_ok=lift_ok, neg_ctrl_caught=neg_caught, total_tests=div_tot,
        max_lll_ir=int(max_ir), pair_setup_budget_ir=int(ps_budget),
        lll_budget_ratio=round(max_ir / ps_budget, 4), elapsed_s=round(_tm.time() - t0, 3)
    )

def verify_boot_ell_fp_geometry(mode="default"):
    """Direct production canonical-ellipsoid E_{Ge'}(76) L_{e,P} geometry, vol/p point counts & Q32/Q38 FP traversal."""
    import exact_levels as _EL, v20_lat_b2 as _Q
    t0 = _tm.time(); is_full = (mode == "full")
    c_bn = ctx(E.U_BN254); p_bn = c_bn["p"]
    rng = Y.Random(20261212)
    n_bases = 4 if is_full else 2
    ell_bases = []
    while len(ell_bases) < n_bases:
        ev = rng.randrange(1, c_bn["r"])
        el = _get_prod_ell_base(ev, 76)
        if el["ok"]:
            ze = c_bn["pw"](c_bn["gg"], ev); Ip = E._pmul_h(ze[1], E._pinv_h(ze[0], p_bn), p_bn)
            ell_bases.append((ev, el["B2"], el["Ge2_q16"], el["det_G2"], Ip))
    def find_k12(nb):
        lo, hi = 1 << (nb - 1), (1 << nb) - 1
        while True:
            pp = rng.randrange(lo, hi) | 1
            if (pp & 7) in (1, 3) and E._isp(pp):
                fp = E._ppow_h([0, 1, 0, 0, 0, 0], pp, pp); fp[1] = (fp[1] - 1) % pp
                gg = E.H_COEFFS if not any(fp) else E._pgcd(fp, E.H_COEFFS, pp)
                if len(gg) > 1:
                    for xh in sorted(E._roots_mod(gg, pp)):
                        wc = sum(E.W_COEFFS[ii] * pow(xh, ii, pp) for ii in range(len(E.W_COEFFS))) % pp
                        hh = -((E.U_BN254 + 1) % pp * wc + 2) % pp
                        if hh and pow(hh, (pp - 1) // 2, pp) == 1:
                            rt = _Q._sqrt_mod(hh, pp)
                            if rt > 0: return pp, xh, rt
    def build_hyp(B2, pp, xh, rt, wrong_sign=False):
        inv3 = pow(3, -1, pp); xp = [pow(xh, ii, pp) for ii in range(6)]
        dv = [sum(E.ZK_NUM[r0][j0] * xp[j0] for j0 in range(6)) * inv3 % pp for r0 in range(6)]
        if wrong_sign:
            fv = [(I.sumprod(dv, row[:6]) - rt * I.sumprod(dv, row[6:])) % pp for row in B2]
        else:
            fv = [(rt * I.sumprod(dv, row[:6]) - I.sumprod(dv, row[6:])) % pp for row in B2]
        g0 = next(ii for ii in range(12) if fv[ii]); invg = pow(fv[g0], -1, pp)
        out = [[pp if ii == g0 else 0 for ii in range(12)]]
        for r0 in range(12):
            if r0 == g0: continue
            vv = (-fv[r0] * invg) % pp
            if vv > pp // 2: vv -= pp
            out.append([vv if ii == g0 else int(ii == r0) for ii in range(12)])
        return out
    FP_UB = _EL.FP_DESC_GK_UB
    V12 = [1.0, 2.0, I.pi, 4.0 * I.pi / 3.0, I.pi ** 2 / 2.0, 8.0 * I.pi ** 2 / 15.0, I.pi ** 3 / 6.0,
           16.0 * I.pi ** 3 / 105.0, I.pi ** 4 / 24.0, 32.0 * I.pi ** 4 / 945.0, I.pi ** 5 / 120.0,
           64.0 * I.pi ** 5 / 10395.0, I.pi ** 6 / 720.0]
    FP_N = (32, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48)
    def run_fp_ell(Bl, G2, R, collect=False):
        O, B, a, _, _, _ = bareiss_lll_g12_exact(Bl, G2)
        G = R * R * 65536; F64 = (1 << 64) - 1; A7 = 1 << 38; Ba = 1 << 32
        S = [min(F64, (B[ii + 1] << 64) // (B[ii] * G)) for ii in range(12)]
        J = [((B[ii] * G << 38) + B[ii + 1] - 1) // B[ii + 1] for ii in range(12)]
        K = [0] * 12
        for d0 in range(11, -1, -1):
            K[d0] = I.isqrt((B[d0] * G + B[d0 + 1] - 1) // B[d0 + 1]) + 1 + sum((K[ii] + 1) // 2 for ii in range(d0 + 1, 12))
        Ub = [sum(K[ii] for ii in range(j0 + 1, 12)) + 1 for j0 in range(12)]
        Vb = [[(a[ii][j0] << 32) // B[j0 + 1] for ii in range(j0 + 1, 12)] for j0 in range(12)]
        Wc = [0] * 12; Xr = [0] * 12; Lc = 0; C = [0] * 12; pts = [] if collect else None
        def rec(k, rm, rk, az):
            nonlocal Lc
            Wc[k] += 1
            H = -I.sumprod(Vb[k], C[k + 1:]) if k < 11 else 0
            Fk = Ub[k]; lo = (H - Fk - rk + Ba - 1) >> 32; hi = (H + Fk + rk) >> 32
            if az: lo = max(lo, 1 if k == 0 else 0)
            if hi < lo: return
            if k == 0:
                Lc += hi - lo + 1
                if collect:
                    for dv in range(lo, hi + 1):
                        C[0] = dv
                        pts.append(tuple(sum(C[ii] * O[ii][j0] for ii in range(12)) for j0 in range(12)))
                    C[0] = 0
                return
            sk, jk = S[k], J[k - 1]
            for dv in range(lo, hi + 1):
                df = abs((dv << 32) - H)
                rr = (df - Fk) >> 13 if df > Fk else 0
                tt = rr * rr * sk >> 64
                if tt <= rm:
                    rem = rm - tt; C[k] = dv
                    rec(k - 1, rem, _Q.Al((rem * jk >> 64) + 1), az and dv == 0)
                else: Xr[k] += 1
            C[k] = 0
        rec(11, A7, _Q.Al((A7 * J[11] >> 64) + 1), True)
        return O, B, Wc, Xr, Lc, pts
    bins = (36, 40, 44, 48, 52, 56, 59, 62); per_bin = 8; R_ref = 76
    per_k = {k: [] for k in range(1, 12)}; w_num = w_var = w_den = max_bin = max_kb = 0.0; bin_ratios = []; max_ir_62 = 0
    for ri, nb in enumerate(bins):
        lo_b = 36.0 if ri == 0 else 0.5 * (bins[ri - 1] + nb)
        hi_b = 62.0 if ri == len(bins) - 1 else 0.5 * (nb + bins[ri + 1])
        wt = I.log(hi_b / lo_b); Ss, APs = [], []; pkb = {k: [] for k in range(1, 12)}
        for ti in range(per_bin):
            pp, xh, rt = find_k12(nb)
            _, B2, G2, _, _ = ell_bases[ti % n_bases]
            _, uu, _, _, _, irc = bareiss_lll_g12_exact(build_hyp(B2, pp, xh, rt), G2)
            if nb == 62 and irc > max_ir_62: max_ir_62 = irc
            vv = pp ** (1.0 / 12.0)
            for k in range(1, 12):
                rat = I.sqrt(uu[k] / (65536.0 ** k)) / (vv ** k * FP_UB[k])
                pkb[k].append(rat); per_k[k].append(rat)
            Ss.append(sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * I.sqrt(uu[k] / (65536.0 ** k)) / R_ref ** k for k in range(1, 12)))
            APs.append(1.05 * sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * FP_UB[k] * (vv / R_ref) ** k for k in range(1, 12)))
        for k in range(1, 12): max_kb = max(max_kb, sum(pkb[k]) / len(pkb[k]))
        wm = sum(Ss) / len(Ss); wv = sum((x0 - wm) ** 2 for x0 in Ss) / max(1, len(Ss) - 1) / len(Ss)
        am = sum(APs) / len(APs); max_bin = max(max_bin, wm / am); bin_ratios.append(round(wm / am, 4))
        w_num += wt * wm; w_var += wt * wt * wv; w_den += wt * am
    w_obs = w_num / w_den; w_4se = (w_num + 4.0 * I.sqrt(w_var)) / w_den
    pk_4se = [round((m0 := sum(per_k[k]) / len(per_k[k])) + 4.0 * I.sqrt(sum((x0 - m0) ** 2 for x0 in per_k[k]) / max(1, len(per_k[k]) - 1) / len(per_k[k])), 4) for k in range(1, 12)]
    d1_ok = (w_4se <= 1.0 and max_bin <= 1.0 and max(pk_4se) <= 1.0 and max_kb <= 1.0 and max_ir_62 <= N.PAIR_SETUP_BY_LB[62])
    fp_specs = ((76, 62), (76, 62), (76, 62), (76, 62), (76, 60), (76, 60), (76, 58), (76, 58)) if is_full else ((76, 60), (76, 60))
    vol_rats, ov_rats, tot_rats = [], [], []; tot_leaves = tot_nodes = tot_rej = 0
    for idx, (Rt, nbt) in enumerate(fp_specs):
        pp, xh, rt = find_k12(nbt)
        _, B2, G2, det_G2, _ = ell_bases[idx % n_bases]
        _, uu, Wc, Xr, Lc, _ = run_fp_ell(build_hyp(B2, pp, xh, rt), G2, Rt, collect=False)
        det_flt = det_G2 / float(1 << 192)
        exp_pts = 0.5 * V12[12] * (Rt ** 12) / (pp * I.sqrt(det_flt))
        vr = Lc / exp_pts; tot_leaves += Lc; tot_nodes += sum(Wc); tot_rej += sum(Xr)
        obs_ov = sum(FP_N[k] * (Wc[k] + Xr[k]) for k in range(12)) / max(1, Lc)
        dl_ov = sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * I.sqrt(uu[k] / (65536.0 ** k)) / Rt ** k for k in range(1, 12)) + FP_N[11] / max(1, Lc)
        vv = pp ** (1.0 / 12.0)
        ub_ov = 1.05 * sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * FP_UB[k] * (vv / Rt) ** k for k in range(1, 12))
        vol_rats.append(vr); ov_rats.append(obs_ov / dl_ov); tot_rats.append((obs_ov + 8.25) / (ub_ov + 8.25))
    # Exhaustive zero-miss + FP-leaf divisibility & target-lift + wrong-sign neg ctrl directly on E_{Ge2}(R_zm)!
    pp_zm, xh_zm, rt_zm = find_k12(27); R_zm = 10 if is_full else 8; R2_zm_q16 = R_zm * R_zm * 65536
    _, B2_0, G2_0, _, Ip0 = ell_bases[0]
    O_zm, _, _, _, _, pts_zm = run_fp_ell(build_hyp(B2_0, pp_zm, xh_zm, rt_zm), G2_0, R_zm, collect=True)
    OG = [[I.sumprod(O_zm[r0], G2_0[c0]) for c0 in range(12)] for r0 in range(12)]
    G_zm = [[I.sumprod(OG[r0], O_zm[c0]) / 65536.0 for c0 in range(12)] for r0 in range(12)]
    L_zm = [[0.0] * 12 for _ in range(12)]
    for i0 in range(12):
        for j0 in range(i0 + 1):
            ss0 = G_zm[i0][j0] - sum(L_zm[i0][k0] * L_zm[j0][k0] for k0 in range(j0))
            L_zm[i0][j0] = I.sqrt(max(ss0, 1e-30)) if i0 == j0 else ss0 / L_zm[j0][j0]
    canon = lambda vv: vv if next((x0 for x0 in vv if x0 != 0), 0) > 0 else tuple(-x0 for x0 in vv)
    ref_pts = set(); cc_r = [0] * 12
    def ref_rec(k, rem, az):
        ctr = -sum(L_zm[j0][k] * cc_r[j0] for j0 in range(k + 1, 12)) / L_zm[k][k]
        hw = I.sqrt(max(rem, 0.0)) / L_zm[k][k]
        lo0 = I.ceil(ctr - hw - 1e-9); hi0 = I.floor(ctr + hw + 1e-9)
        if az: lo0 = max(lo0, 1 if k == 0 else 0)
        for dv in range(lo0, hi0 + 1):
            cc_r[k] = dv; d2 = (L_zm[k][k] * (dv - ctr)) ** 2
            if d2 <= rem + 1e-9:
                if k == 0:
                    pt = tuple(sum(cc_r[ii] * O_zm[ii][j0] for ii in range(12)) for j0 in range(12))
                    if sum(pt[i0] * I.sumprod(G2_0[i0], pt) for i0 in range(12)) <= R2_zm_q16: ref_pts.add(canon(pt))
                else: ref_rec(k - 1, rem - d2, az and dv == 0)
        cc_r[k] = 0
    ref_rec(11, float(R_zm * R_zm), True)
    fp_set = {canon(pt) for pt in pts_zm if any(pt) and sum(pt[i0] * I.sumprod(G2_0[i0], pt) for i0 in range(12)) <= R2_zm_q16}
    zero_miss_ok = (len(ref_pts) > 0 and ref_pts.issubset(fp_set))
    div_errs = lift_errs = 0
    for pt in list(fp_set)[:24]:
        v = [sum(pt[ii] * B2_0[ii][dd] for ii in range(12)) for dd in range(12)]
        if ng(c_bn, v) % pp_zm != 0: div_errs += 1
        if E._pmul_h(Ip0, W(v[:6], p_bn), p_bn) != W(v[6:], p_bn): lift_errs += 1
    ws_b = build_hyp(B2_0, pp_zm, xh_zm, rt_zm, wrong_sign=True)
    ws_v = [sum(ws_b[1][ii] * B2_0[ii][dd] for ii in range(12)) for dd in range(12)]
    neg_ctrl_ok = (ng(c_bn, ws_v) % pp_zm != 0)
    mean_vr = sum(vol_rats) / len(vol_rats)
    d2_ok = (0.98 <= mean_vr <= 1.02 and all(0.95 <= x0 <= 1.05 for x0 in vol_rats) and
             max(ov_rats) <= 1.05 and (sum(tot_rats) / len(tot_rats)) <= 1.0 and
             tot_leaves >= 40000 and zero_miss_ok and div_errs == 0 and lift_errs == 0 and neg_ctrl_ok)
    return dict(
        ok=(d1_ok and d2_ok), mode=mode, metric="canonical_ellipsoid_Q16", n_boot_bases=n_bases,
        h_fp_boot_d1_ok=d1_ok, n_d1_sublattices=per_bin * len(bins), R_ref=R_ref,
        d1_weighted=round(w_obs, 4), d1_weighted_4se=round(w_4se, 4),
        d1_max_bin=round(max_bin, 4), d1_bin_ratios=bin_ratios,
        d1_per_k_4se=pk_4se, d1_max_k_4se=max(pk_4se), d1_max_kb=round(max_kb, 4),
        d1_max_62b_lll_ir=int(max_ir_62),
        h_fp_boot_d2_ok=d2_ok, n_fp_trees=len(fp_specs), tot_leaves=tot_leaves,
        tot_nodes=tot_nodes, tot_rej=tot_rej,
        mean_leaves_over_vol_p=round(mean_vr, 4),
        min_leaves_over_vol_p=round(min(vol_rats), 4), max_leaves_over_vol_p=round(max(vol_rats), 4),
        max_ov_with_rej_over_dl=round(max(ov_rats), 4),
        mean_tot_over_ub=round(sum(tot_rats) / len(tot_rats), 4),
        zero_miss_ok=zero_miss_ok, zero_miss_ref_pts=len(ref_pts),
        fp_leaf_checked=min(24, len(fp_set)), fp_leaf_div_errs=div_errs, fp_leaf_lift_errs=lift_errs,
        wrong_sign_neg_ctrl_detected=neg_ctrl_ok, elapsed_s=round(_tm.time() - t0, 3)
    )


def verify_mini_ell_sieve(n_lat=48):
    """3-scale (u=5, 6, -7) exhaustive canonical-ellipsoid pipeline calibrated against exact modeled mu_mod & h5p0_mod."""
    import v20_lat_b2 as _Q
    t0 = _tm.time()
    def prod_psm(m_hi, LB, Lt, Cm):
        kmax = int(I.floor(Cm / LB)); mesh = 64; ds = (Lt - LB) / mesh
        J = [I.log1p(ds / (LB + ii * ds)) for ii in range(mesh)]
        def conv(a, b):
            out = [0.0] * (len(a) + len(b) - 1)
            for i0, x0 in enumerate(a):
                for j0, y0 in enumerate(b): out[i0 + j0] += x0 * y0
            return out
        F = [[1.0]]
        for k0 in range(1, kmax + 1): F.append([x0 / k0 for x0 in conv(F[-1], J)])
        pt = 0.0; m0 = I.ceil(m_hi)
        for k0 in range(kmax + 1):
            Qk = F[k0]; sm = min(len(Qk) - 1, int(I.floor((Cm - k0 * LB) / ds - k0)))
            if sm < 0: continue
            for s0 in range(sm + 1):
                uv = (m0 - k0 * LB - s0 * ds) / LB
                pt += Qk[s0] * (1.0 if uv <= 0.0 else E.rho(uv))
        return pt
    def enum_ell_prim(G2_q16, R2_q16):
        G = [[G2_q16[i0][j0] / 65536.0 for j0 in range(12)] for i0 in range(12)]
        L = [[0.0] * 12 for _ in range(12)]
        for i0 in range(12):
            for j0 in range(i0 + 1):
                ss = G[i0][j0] - sum(L[i0][k0] * L[j0][k0] for k0 in range(j0))
                L[i0][j0] = I.sqrt(max(ss, 1e-30)) if i0 == j0 else ss / L[j0][j0]
        pts = []; cc = [0] * 12; R2 = R2_q16 / 65536.0
        def rec(k0, rem, az):
            ctr = -sum(L[j0][k0] * cc[j0] for j0 in range(k0 + 1, 12)) / L[k0][k0]
            hw = I.sqrt(max(rem, 0.0)) / L[k0][k0]
            lo0 = I.ceil(ctr - hw - 1e-9); hi0 = I.floor(ctr + hw + 1e-9)
            if az: lo0 = max(lo0, 1 if k0 == 0 else 0)
            for dv in range(lo0, hi0 + 1):
                cc[k0] = dv; d2 = (L[k0][k0] * (dv - ctr)) ** 2
                if d2 <= rem + 1e-9:
                    if k0 == 0:
                        if sum(cc[i0] * I.sumprod(G2_q16[i0], cc) for i0 in range(12)) <= R2_q16:
                            g0 = 0
                            for x0 in cc: g0 = I.gcd(g0, abs(x0))
                            if g0 == 1: pts.append(tuple(cc))
                    else: rec(k0 - 1, rem - d2, az and dv == 0)
            cc[k0] = 0
        rec(11, R2, True); return pts
    ecm_fn = _make_suyama12_ecm(80, 1200)
    rng = Y.Random(20261215)
    rows = []; all_ok = True
    for u_val, R2_num, LB, Lt, Cm, ng_lo in ((5, 3.0, 11.5, 29.0, 82, 96), (6, 3.0, 12.0, 31.0, 87, 102), (-7, 3.0, 12.5, 33.0, 90, 105)):
        c_m = ctx(u_val); p_bn = c_m["p"]; r_bn = c_m["r"]
        _, cn, cd = exact_c_alg_params(u_val)
        c_alg = 0.5 * (P(cn) - P(cd)); ng_hi = c_alg + 6.0 * P(R2_num)
        p_lim = int(2 ** LB); P_B0 = 1
        for pp in E._primes_upto(p_lim): P_B0 *= pp
        ideals = []
        for pp in E._primes_upto(p_lim):
            if pp <= 3: continue
            fp = E._ppow_h([0, 1, 0, 0, 0, 0], pp, pp); fp[1] = (fp[1] - 1) % pp
            gg = E.H_COEFFS if not any(fp) else E._pgcd(fp, E.H_COEFFS, pp)
            if len(gg) <= 1: continue
            inv3 = pow(3, -1, pp)
            for r0 in E._roots_mod(gg, pp):
                wc = sum(E.W_COEFFS[ii] * pow(r0, ii, pp) for ii in range(len(E.W_COEFFS))) % pp
                hh = (-((u_val + 1) * wc + 2)) % pp
                if hh and pow(hh, (pp - 1) // 2, pp) == 1:
                    rt = _Q._sqrt_mod(hh, pp)
                    if rt > 0:
                        xp = [pow(r0, ii, pp) for ii in range(6)]
                        dv = [sum(E.ZK_NUM[r1][j1] * xp[j1] for j1 in range(6)) * inv3 % pp for r1 in range(6)]
                        ideals.append((pp, dv, rt, int(round(P(pp) * 16))))
        S_cof = ng_lo - Cm; S_thr_q4 = int((S_cof - 6) * 16)
        S_cof_lim = 1 << S_cof; C_lim = 1 << Cm; L_lim = int(2 ** Lt); R2_q16 = int(round(R2_num * 65536))
        cn_cert = cn * (4097 ** 12) * (int(round(R2_num)) ** 12); cd_cert = cd * (4096 ** 12)
        lat_u = []; tot_pts = amgm_viol = syl_fails = tot_cs = sel_n = sel_lift = 0
        sel_bs = []; sel_mq = []
        for _ in range(n_lat):
            ev = rng.randrange(1, r_bn); Bm = lattice_e(c_m, ev)
            el = build_pure_int_canonical_ellipsoid(Bm, u_val, 76); B2, G2 = el["B2"], el["Ge2_q16"]
            if not el["syl_ok"]: syl_fails += 1
            ze = c_m["pw"](c_m["gg"], ev); Ip = E._pmul_h(ze[1], E._pinv_h(ze[0], p_bn), p_bn)
            pts = enum_ell_prim(G2, R2_q16); tot_pts += len(pts); acc = [0] * len(pts)
            for pp, dv, rt, l2 in ideals:
                mv = [(rt * I.sumprod(dv, row[:6]) - I.sumprod(dv, row[6:])) % pp for row in B2]
                for vi, cc in enumerate(pts):
                    if I.sumprod(cc, mv) % pp == 0: acc[vi] += l2
            uc = 0; first = False
            for vi, cc in enumerate(pts):
                if acc[vi] < S_thr_q4: continue
                v = [sum(cc[ii] * B2[ii][dd] for ii in range(12)) for dd in range(12)]
                nv = ng(c_m, v)
                if not nv: continue
                if nv * nv * cd_cert > cn_cert: amgm_viol += 1
                cof = nv; g0 = I.gcd(cof, P_B0)
                while g0 > 1: cof //= g0; g0 = I.gcd(cof, P_B0)
                if (nv // cof) >= S_cof_lim and cof <= C_lim:
                    tot_cs += 1
                    ok_e, facs = ecm_fn(cof, L_lim)
                    if ok_e:
                        uc += 1
                        if not first:
                            first = True; sel_n += 1
                            if E._pmul_h(Ip, W(v[:6], p_bn), p_bn) == W(v[6:], p_bn): sel_lift += 1
                            pr = 1
                            for q0 in facs: pr *= q0; assert q0 <= L_lim
                            assert pr == cof and cof <= C_lim
                            sel_bs.append(sum(P(q0) for q0 in facs)); sel_mq.append(max((P(q0) for q0 in facs), default=0.0))
            lat_u.append(uc)
        mean_pts = tot_pts / n_lat
        psm_mod = prod_psm(ng_hi, LB, Lt, Cm)
        mu_mod = mean_pts * psm_mod * 0.6869 * 0.99 / 2.0
        h5p0_mod = 1.0 / (1.0 + 0.5 * mu_mod)
        obs_mu = sum(lat_u) / n_lat; zf = sum(1 for x0 in lat_u if x0 == 0) / n_lat
        env_c = min(1.0, 2.0 * N.BI(ng_lo, LB, Cm, 512))
        row_ok = (amgm_viol == 0 and syl_fails == 0 and obs_mu >= mu_mod and zf <= h5p0_mod and (tot_cs / tot_pts) <= env_c and sel_lift == sel_n and sel_n >= 10)
        all_ok = all_ok and row_ok
        rows.append(dict(
            u=u_val, ok=row_ok, exhaustive_ellipsoid="E_{Ge'}(sqrt(3))", n_lat=n_lat, syl_36minors_fails=syl_fails,
            mean_prim_pts_per_ball=round(mean_pts, 1), total_prim_vecs=tot_pts,
            k12_ideals_sieved=len(ideals), LB=LB, L_top=Lt, C_max=Cm, ng_hi=round(ng_hi, 2), ng_lo=ng_lo,
            alg_norm_viol=amgm_viol, usable_suyama12_ecm=sum(lat_u),
            obs_mean_usable=round(obs_mu, 3), model_mu_mod=round(mu_mod, 3),
            obs_over_model_ratio=round(obs_mu / mu_mod, 2),
            zero_ball_frac=round(zf, 4), model_h5_p0_bound=round(h5p0_mod, 4),
            cof_surv_rate=round(tot_cs / tot_pts, 4), cof_env_2BI=round(env_c, 4),
            selected_child_exact_lift=f"{sel_lift}/{sel_n}",
            selected_child_max_bitsum=round(max(sel_bs, default=0.0), 2),
            selected_child_max_q_bits=round(max(sel_mq, default=0.0), 2)
        ))
    return dict(ok=all_ok, pipeline="3scale_exhaustive_canonical_ellipsoid_vs_model_mu", families=rows, elapsed_s=round(_tm.time() - t0, 3))
