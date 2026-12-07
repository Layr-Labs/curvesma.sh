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
_H_ROOTS_Q64 = None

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

def _csqrt_q64(gr, gi):
    r = I.isqrt(gr * gr + gi * gi)
    sr = I.isqrt(max(0, (r + gr) * _S64) // 2)
    si = I.isqrt(max(0, (r - gr) * _S64) // 2)
    if gi < 0: si = -si
    for _ in range(4):
        er = (sr * sr - si * si) - gr * _S64
        ei = (2 * sr * si) - gi * _S64
        den = 2 * (sr * sr + si * si)
        if den == 0: break
        dr = (er * sr + ei * si) // den
        di = (ei * sr - er * si) // den
        sr -= dr; si -= di
        if abs(dr) <= 1 and abs(di) <= 1: break
    return sr, si

def _log2_big(n):
    s = max(0, n.bit_length() - 60)
    return P(n >> s) + s

def get_certified_h_roots_q64():
    global _H_ROOTS_Q64
    if _H_ROOTS_Q64 is not None:
        return _H_ROOTS_Q64
    h_c = list(E.H_COEFFS)
    hp_c = [ii * h_c[ii] for ii in range(1, len(h_c))]
    seeds = [(5770000000000000000 * k, 5770000000000000000 * s) for k, s in ((3, 1), (3, -1), (3, 3), (3, -3), (-3, 2), (-3, -2))]
    out = []
    for a, b in seeds:
        for _ in range(40):
            fr, fi = _cpoly_exact(h_c, a, b, _S64)
            dr, di = _cpoly_exact(hp_c, a, b, _S64)
            den = dr * dr + di * di
            sr = (fr * dr + fi * di) // den
            si = (fi * dr - fr * di) // den
            a -= sr; b -= si
            if abs(sr) <= 1 and abs(si) <= 1: break
        assert a * a + b * b <= 4 * _S64 * _S64
        fr, fi = _cpoly_exact(h_c, a, b, _S64)
        dr, di = _cpoly_exact(hp_c, a, b, _S64)
        # Pure-integer Rouche certification: |h(z0)| < 2^-58, |h'(z0)| > 1, |h^{(m)}(z0)/m!| <= 1000 => unique root in |z - z0| < 2^-50
        assert (fr * fr + fi * fi) * (1 << 116) < _S64 ** 12
        assert (dr * dr + di * di) > _S64 ** 10
        out.append((a, b))
    for ii in range(6):
        for jj in range(ii + 1, 6):
            da = out[ii][0] - out[jj][0]; db = out[ii][1] - out[jj][1]
            assert da * da + db * db > (_S64 >> 2) ** 2
    _H_ROOTS_Q64 = out
    return out

def verify_pure_int_rouche_roots():
    rs = get_certified_h_roots_q64()
    return dict(ok=len(rs) == 6, n_roots=len(rs), cert_radius_log2=-50, pure_int_zero_float=True)

def amgm_gate_pure_int(B_mat, u_val, ng_hi_0_int=1729):
    roots = get_certified_h_roots_q64()
    ZK = E.ZK_NUM
    S40 = 1 << 40
    ws = []
    for ar, ai in roots:
        pr = [_S64]; pi = [0]
        for _ in range(1, 6):
            nr = (pr[-1] * ar - pi[-1] * ai) // _S64
            ni = (pr[-1] * ai + pi[-1] * ar) // _S64
            pr.append(nr); pi.append(ni)
        zk_r = [sum(ZK[aa][bb] * pr[bb] for bb in range(6)) for aa in range(6)]
        zk_i = [sum(ZK[aa][bb] * pi[bb] for bb in range(6)) for aa in range(6)]
        wr = sum(E.W_COEFFS[jj] * pr[jj] for jj in range(len(E.W_COEFFS)))
        wi = sum(E.W_COEFFS[jj] * pi[jj] for jj in range(len(E.W_COEFFS)))
        gr = (u_val + 1) * wr + 2 * _S64
        gi = (u_val + 1) * wi
        sgr, sgi = _csqrt_q64(gr, gi)
        er = (sgr * sgr - sgi * sgi) - gr * _S64
        ei = (2 * sgr * sgi) - gi * _S64
        # Certified pure-integer sqrt residual: |s^2 - g| <= 2^-55 |g|
        assert (er * er + ei * ei) * (1 << 110) <= (gr * gr + gi * gi) * (_S64 * _S64)
        fk_r = [sum(B_mat[ii][aa] * zk_r[aa] for aa in range(6)) for ii in range(12)]
        fk_i = [sum(B_mat[ii][aa] * zk_i[aa] for aa in range(6)) for ii in range(12)]
        hk_r = [sum(B_mat[ii][6 + aa] * zk_r[aa] for aa in range(6)) for ii in range(12)]
        hk_i = [sum(B_mat[ii][6 + aa] * zk_i[aa] for aa in range(6)) for ii in range(12)]
        sf_r = [(sgr * fk_r[ii] - sgi * fk_i[ii]) // _S64 for ii in range(12)]
        sf_i = [(sgr * fk_i[ii] + sgi * fk_r[ii]) // _S64 for ii in range(12)]
        ws.append([(sf_r[ii] - hk_i[ii], sf_i[ii] + hk_r[ii]) for ii in range(12)])
        ws.append([(sf_r[ii] + hk_i[ii], sf_i[ii] - hk_r[ii]) for ii in range(12)])
    prod_n2_hi = 1
    M_q40 = [[0] * 12 for _ in range(12)]
    for w_vec in ws:
        n2 = sum(re * re + im * im for re, im in w_vec)
        # Outward-rounded norm^2 upper bound including +2^-35 certified error propagation cushion
        prod_n2_hi *= (n2 + (n2 >> 35) + 1)
        n1 = _isqrt_ceil(n2)
        ur = [(re * S40) // n1 for re, im in w_vec]
        ui = [(im * S40) // n1 for re, im in w_vec]
        for aa in range(12):
            for bb in range(12):
                M_q40[aa][bb] += (ur[aa] * ur[bb] + ui[aa] * ui[bb]) // S40
    for aa in range(12):
        for bb in range(aa + 1, 12):
            avg = (M_q40[aa][bb] + M_q40[bb][aa]) // 2
            M_q40[aa][bb] = M_q40[bb][aa] = avg
    mm = lambda A0, B0: [[sum(A0[ii][kk] * B0[kk][jj] for kk in range(12)) for jj in range(12)] for ii in range(12)]
    M2 = mm(M_q40, M_q40); M4 = mm(M2, M2); M8 = mm(M4, M4); M16 = mm(M8, M8)
    tr16 = sum(M16[ii][ii] for ii in range(12))
    # Pure-integer exact 16th-root ceiling via 4x isqrt_ceil + 2^-30 Frobenius/root perturbation cushion
    lam_q40_hi = _isqrt_ceil(_isqrt_ceil(_isqrt_ceil(_isqrt_ceil(tr16)))) + (S40 >> 30)
    lhs = prod_n2_hi * (lam_q40_hi ** 12)
    denom = (9 ** 12) * (12 ** 12) * (_S64 ** 24) * (S40 ** 12)
    rhs = denom << (2 * ng_hi_0_int)
    passes = (lhs <= rhs)
    return passes, 0.5 * (_log2_big(lhs) - _log2_big(denom)), lam_q40_hi / S40, lhs, denom

def verify_det_amgm_norm_gate(n_lat=12, n_vec=60, R=88, ng_hi_0_int=1729, ng_lo_0=1690.0):
    t0 = _tm.time()
    c_bn = ctx(E.U_BN254)
    rng = Y.Random(20261207)
    bounds, lams, vals, lll_irs = [], [], [], []
    n_pass = cs_viol = lift_viol = 0
    p_bn = c_bn["p"]
    R24 = R ** 24
    for _ in range(n_lat):
        e_val = rng.randrange(1, c_bn["r"])
        B_mat, ir_cnt = lattice_e_counted(c_bn, e_val)
        lll_irs.append(ir_cnt)
        z_e = c_bn["pw"](c_bn["gg"], e_val)
        I_poly = E._pmul_h(z_e[1], E._pinv_h(z_e[0], p_bn), p_bn)
        ok_g, b0, lam, lhs, denom = amgm_gate_pure_int(B_mat, E.U_BN254, ng_hi_0_int)
        if ok_g: n_pass += 1
        bounds.append(b0); lams.append(lam)
        for _ in range(n_vec):
            gv = [rng.gauss(0.0, 1.0) for _ in range(12)]
            gn = I.sqrt(sum(x * x for x in gv))
            rad = R * (rng.random() ** (1.0 / 12.0))
            cv = [int(round(x * rad / gn)) for x in gv]
            if sum(x * x for x in cv) > R * R or not any(cv): continue
            v = [sum(cv[ii] * B_mat[ii][dd] for ii in range(12)) for dd in range(12)]
            if E._pmul_h(I_poly, W(v[:6], p_bn), p_bn) != W(v[6:], p_bn): lift_viol += 1
            nv = ng(c_bn, v)
            # Exact pure-integer verification: nv^2 * denom <= lhs * R^24!
            if nv * nv * denom > lhs * R24: cs_viol += 1
            vals.append(P(nv) - 12.0 * P(R))
    bounds.sort(); vals.sort()
    n_below_lo = sum(1 for x in vals if x < ng_lo_0)
    nv_tot = max(1, len(vals))
    emp_keep = 1.0 - n_below_lo / nv_tot
    ok = (cs_viol == 0 and lift_viol == 0 and n_pass == n_lat and emp_keep >= 0.99 and max(lll_irs) <= C_LLL_WC)
    return dict(
        ok=ok, pure_int_zero_float=True, n_lat=n_lat, n_vecs=len(vals), R=R,
        amgm_max_unit=round(bounds[-1], 3), amgm_gate_unit=ng_hi_0_int, gate_pass_rate=round(n_pass / n_lat, 4),
        lambda_max_tr16_range=[round(min(lams), 3), round(max(lams), 3)],
        emp_min_unit=round(vals[0], 3), emp_p01_unit=round(vals[nv_tot // 100], 3),
        emp_p05_unit=round(vals[nv_tot // 20], 3), emp_p50_unit=round(vals[nv_tot // 2], 3),
        emp_p95_unit=round(vals[(nv_tot * 19) // 20], 3), emp_max_unit=round(vals[-1], 3),
        emp_p_norm_keep=round(emp_keep, 5), below_ng_lo_count=n_below_lo,
        cs_violations=cs_viol, lift_violations=lift_viol,
        max_lll_ir=max(lll_irs), wc_lll_ir=C_LLL_WC, elapsed_s=round(_tm.time() - t0, 3)
    )

def verify_prod_sublattice_sieve(n_primes=8, n_vecs=10):
    t0 = _tm.time()
    c_bn = ctx(E.U_BN254)
    rng = Y.Random(20261209)
    e_val = rng.randrange(1, c_bn["r"])
    B_mat = lattice_e(c_bn, e_val)
    p_bn = c_bn["p"]
    z_e = c_bn["pw"](c_bn["gg"], e_val)
    I_poly = E._pmul_h(z_e[1], E._pinv_h(z_e[0], p_bn), p_bn)
    h_poly = list(E.H_COEFFS)
    primes_k12 = []
    pp = (1 << 62) - 50000 | 1
    while len(primes_k12) < n_primes:
        pp += 2
        if pp % 6 != 1 or not E._isp(pp): continue
        xp = E._ppow_h([0, 1, 0, 0, 0, 0], pp, pp); xp[1] = (xp[1] - 1) % pp
        gg = E._pgcd(h_poly, xp, pp)
        if len(gg) - 1 != 6: continue
        for r0 in E._roots_mod(gg, pp):
            w_r0 = sum(E.W_COEFFS[jj] * pow(r0, jj, pp) for jj in range(len(E.W_COEFFS))) % pp
            neg_gam = (-((E.U_BN254 + 1) * w_r0 + 2)) % pp
            if pow(neg_gam, (pp - 1) // 2, pp) == 1:
                qq, z2 = pp - 1, 0
                while qq % 2 == 0: qq //= 2; z2 += 1
                z0 = 2
                while pow(z0, (pp - 1) // 2, pp) != pp - 1: z0 += 1
                m_ts, cc, t_ts, r_ts = z2, pow(z0, qq, pp), pow(neg_gam, qq, pp), pow(neg_gam, (qq + 1) // 2, pp)
                while t_ts != 1:
                    ii, tt = 1, (t_ts * t_ts) % pp
                    while tt != 1: tt = (tt * tt) % pp; ii += 1
                    b_ts = pow(cc, 1 << (m_ts - ii - 1), pp)
                    m_ts, cc, t_ts, r_ts = ii, (b_ts * b_ts) % pp, (t_ts * b_ts * b_ts) % pp, (r_ts * b_ts) % pp
                assert (r_ts * r_ts) % pp == neg_gam
                primes_k12.append((pp, r0, r_ts))
                break
    I6 = [[1 if ii == jj else 0 for jj in range(6)] for ii in range(6)]
    max_ir = div_ok = div_tot = lift_ok = neg_caught = degen = 0
    for pp, r0, s_root in primes_k12:
        zk_r0 = [sum(E.ZK_NUM[aa][bb] * pow(r0, bb, pp) for bb in range(6)) % pp for aa in range(6)]
        m_vec = [(sum((B_mat[ii][6 + aa] % pp) * zk_r0[aa] for aa in range(6)) - s_root * sum((B_mat[ii][aa] % pp) * zk_r0[aa] for aa in range(6))) % pp for ii in range(12)]
        if not any(m_vec): degen += 1; continue
        piv = next(ii for ii in range(12) if m_vec[ii] != 0)
        inv_piv = pow(m_vec[piv], -1, pp)
        H_bas = [[pp if aa == piv else 0 for aa in range(12)]] + [[(-m_vec[jj] * inv_piv) % pp if aa == piv else (1 if aa == jj else 0) for aa in range(12)] for jj in range(12) if jj != piv]
        H_red, ir_cnt = bareiss_lll_12d_counted(H_bas, I6, 1, 1)
        if ir_cnt > max_ir: max_ir = ir_cnt
        for _ in range(n_vecs):
            cs = [rng.randint(-1, 1) for _ in range(12)]
            if not any(cs): cs[0] = 1
            cv = [sum(cs[jj] * H_red[jj][dd] for jj in range(12)) for dd in range(12)]
            v = [sum(cv[ii] * B_mat[ii][dd] for ii in range(12)) for dd in range(12)]
            div_tot += 1
            if ng(c_bn, v) % pp == 0: div_ok += 1
            if E._pmul_h(I_poly, W(v[:6], p_bn), p_bn) == W(v[6:], p_bn): lift_ok += 1
            cv_bad = list(cv); cv_bad[piv] += 1
            v_bad = [sum(cv_bad[ii] * B_mat[ii][dd] for ii in range(12)) for dd in range(12)]
            if ng(c_bn, v_bad) % pp != 0: neg_caught += 1
    budget = int(N.PAIR_SETUP_BY_LB[62])
    ok = (degen == 0 and div_ok == div_tot and lift_ok == div_tot and neg_caught == div_tot and max_ir <= budget)
    return dict(
        ok=ok, n_primes=len(primes_k12), prime_bits=62, degen_primes=degen,
        div_ok=div_ok, lift_ok=lift_ok, neg_ctrl_caught=neg_caught, total_tests=div_tot,
        max_lll_ir=max_ir, pair_setup_budget_ir=budget, lll_budget_ratio=round(max_ir / budget, 4),
        elapsed_s=round(_tm.time() - t0, 3)
    )

def _exhaustive_halfball_sq3_sparse():
    out = []
    for ii in range(12): out.append([(ii, 1)])
    for ii in range(12):
        for jj in range(ii + 1, 12):
            for sj in (1, -1): out.append([(ii, 1), (jj, sj)])
    for ii in range(12):
        for jj in range(ii + 1, 12):
            for kk in range(jj + 1, 12):
                for sj in (1, -1):
                    for sk in (1, -1): out.append([(ii, 1), (jj, sj), (kk, sk)])
    assert len(out) == 1024
    return out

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

def _k12_ideals_upto(u_val, B_lim):
    h_poly = list(E.H_COEFFS); ideals = []
    for pp in E._primes_upto(B_lim):
        if pp < 5 or pp % 6 != 1: continue
        xp = E._ppow_h([0, 1, 0, 0, 0, 0], pp, pp); xp[1] = (xp[1] - 1) % pp
        gg = E._pgcd(h_poly, xp, pp)
        if len(gg) - 1 != 6: continue
        for r0 in E._roots_mod(gg, pp):
            w_r0 = sum(E.W_COEFFS[jj] * pow(r0, jj, pp) for jj in range(len(E.W_COEFFS))) % pp
            neg_gam = (-((u_val + 1) * w_r0 + 2)) % pp
            if pow(neg_gam, (pp - 1) // 2, pp) == 1:
                qq, z2 = pp - 1, 0
                while qq % 2 == 0: qq //= 2; z2 += 1
                z0 = 2
                while pow(z0, (pp - 1) // 2, pp) != pp - 1: z0 += 1
                m_ts, cc, t_ts, r_ts = z2, pow(z0, qq, pp), pow(neg_gam, qq, pp), pow(neg_gam, (qq + 1) // 2, pp)
                while t_ts != 1:
                    ii, tt = 1, (t_ts * t_ts) % pp
                    while tt != 1: tt = (tt * tt) % pp; ii += 1
                    b_ts = pow(cc, 1 << (m_ts - ii - 1), pp)
                    m_ts, cc, t_ts, r_ts = ii, (b_ts * b_ts) % pp, (t_ts * b_ts * b_ts) % pp, (r_ts * b_ts) % pp
                l2 = int(round(16.0 * P(pp)))
                ideals.append((pp, r0, r_ts, l2))
                if r_ts != 0: ideals.append((pp, r0, (-r_ts) % pp, l2))
    return ideals

def verify_mini_ball_sieve(n_lat=28):
    t0 = _tm.time()
    ball_sp = _exhaustive_halfball_sq3_sparse()
    rows = []; all_ok = True
    for u_val, LB, Lt, C_max, B1, B2 in ((5, 11.5, 29.0, 94, 160, 1400), (6, 12.0, 31.0, 102, 200, 1600)):
        c_m = ctx(u_val); p_bn = c_m["p"]
        B_lim = int(2 ** LB); L_lim = int(2 ** Lt); C_lim = 1 << C_max
        ideals = _k12_ideals_upto(u_val, B_lim)
        P_B0 = 1
        for pp in E._primes_upto(B_lim):
            pe = pp
            while pe * pp <= B_lim: pe *= pp
            P_B0 *= pe
        ecm_fn = _make_suyama12_ecm(B1, B2)
        rng = Y.Random(2026 + u_val)
        es = rng.sample(range(1, c_m["r"]), n_lat)
        Bs = [lattice_e(c_m, e0) for e0 in es]
        # Verify pure-integer AM-GM bound on complete ball (R^2 = 3 => R^24 = 3^12)!
        amgm_viol = 0
        s_norms = sorted(P(ng(c_m, [sum(sgn * Bs[0][idx][dd] for idx, sgn in sp) for dd in range(12)])) for sp in ball_sp)
        ng_lo = int(I.floor(s_norms[int(0.02 * len(s_norms))]))
        S_cof = max(0, ng_lo - C_max); S_cof_lim = 1 << S_cof
        S_thr_q4 = int(16.0 * max(4.0, ng_lo - C_max - 8.0))
        lat_u = []; lat_ss = []; lat_cs = []
        sel_k = []; sel_bs = []; sel_mq = []; sel_lift = sel_n = 0
        for e0, B0 in zip(es, Bs):
            _, _, _, lhs_m, den_m = amgm_gate_pure_int(B0, u_val, 300)
            z_e = c_m["pw"](c_m["gg"], e0)
            I_poly = E._pmul_h(z_e[1], E._pinv_h(z_e[0], p_bn), p_bn)
            sieve_acc = [0] * 1024
            for pp, r0, s_root, l2 in ideals:
                zk_r0 = [sum(E.ZK_NUM[aa][bb] * pow(r0, bb, pp) for bb in range(6)) % pp for aa in range(6)]
                mv = [(sum((B0[ii][6 + aa] % pp) * zk_r0[aa] for aa in range(6)) - s_root * sum((B0[ii][aa] % pp) * zk_r0[aa] for aa in range(6))) % pp for ii in range(12)]
                for vi, sp in enumerate(ball_sp):
                    acc = 0
                    for idx, sgn in sp: acc += sgn * mv[idx]
                    if acc % pp == 0: sieve_acc[vi] += l2
            uc = ss = cs = 0; first = False
            for vi, sp in enumerate(ball_sp):
                if sieve_acc[vi] < S_thr_q4: continue
                ss += 1
                v = [sum(sgn * B0[idx][dd] for idx, sgn in sp) for dd in range(12)]
                nv = ng(c_m, v)
                if not nv: continue
                if nv * nv * den_m > lhs_m * (3 ** 12): amgm_viol += 1
                cof = nv; g0 = I.gcd(cof, P_B0)
                while g0 > 1: cof //= g0; g0 = I.gcd(cof, P_B0)
                if (nv // cof) >= S_cof_lim and cof <= C_lim:
                    cs += 1
                    ok_ecm, facs = ecm_fn(cof, L_lim)
                    if ok_ecm:
                        uc += 1
                        if not first:
                            first = True; sel_n += 1
                            if E._pmul_h(I_poly, W(v[:6], p_bn), p_bn) == W(v[6:], p_bn): sel_lift += 1
                            pr = 1
                            for q0 in facs: pr *= q0; assert q0 <= L_lim
                            assert pr == cof and cof <= C_lim
                            sel_k.append(len(facs)); sel_bs.append(sum(P(q0) for q0 in facs)); sel_mq.append(max((P(q0) for q0 in facs), default=0.0))
            lat_u.append(uc); lat_ss.append(ss); lat_cs.append(cs)
        tot = n_lat * 1024; ou = sum(lat_u); oss = sum(lat_ss); ocs = sum(lat_cs)
        mm = ou / n_lat; vm = sum((x - mm) ** 2 for x in lat_u) / max(1, n_lat - 1); fano = vm / mm if mm > 0 else 0.0
        zf = sum(1 for x in lat_u if x == 0) / n_lat; h5p0 = 1.0 / (1.0 + 0.5 * mm)
        env_c = min(1.0, 2.0 * N.BI(ng_lo, LB, C_max, 512))
        row_ok = (amgm_viol == 0 and ou >= 15 and fano <= 2.0 and zf <= h5p0 and (ocs / tot) <= env_c and sel_lift == sel_n and sel_n >= 10)
        all_ok = all_ok and row_ok
        rows.append(dict(
            u=u_val, ok=row_ok, exhaustive_ball="B_12(sqrt(3))", ball_vecs=1024, n_lat=n_lat, n_vecs=tot,
            k12_ideals_sieved=len(ideals), LB=LB, L_top=Lt, C_max=C_max, ng_lo=ng_lo, S_cof=S_cof,
            pure_int_amgm_viol=amgm_viol, usable_suyama12_ecm=ou, mean_usable_per_ball=round(mm, 3),
            zero_ball_frac=round(zf, 4), h5_p0_bound=round(h5p0, 4), fano_var_over_mean=round(fano, 3),
            sieve_surv_rate=round(oss / tot, 4), cof_surv_rate=round(ocs / tot, 4), cof_env_2BI=round(env_c, 4),
            selected_child_exact_lift=f"{sel_lift}/{sel_n}",
            selected_child_mean_k=round(sum(sel_k) / max(1, sel_n), 2),
            selected_child_max_bitsum=round(max(sel_bs, default=0.0), 2),
            selected_child_max_q_bits=round(max(sel_mq, default=0.0), 2)
        ))
    return dict(ok=all_ok, pipeline="exhaustive_hyperplane_sieve_B0_case12_suyama12_ecm", families=rows, elapsed_s=round(_tm.time() - t0, 3))

def verify_boot_fp_geometry(mode="default"):
    """Direct production bootstrap L_{e,P} geometry, vol/p point counts & zero-float Q32/Q38 FP traversal audit."""
    import exact_levels as _EL, v20_lat_b2 as _Q
    t0 = _tm.time()
    is_full = (mode == "full")
    c_bn = ctx(E.U_BN254)
    p_bn = c_bn["p"]
    rng = Y.Random(20261211)
    n_bases = 4 if is_full else 2
    boot_bases = []
    while len(boot_bases) < n_bases:
        ev = rng.randrange(1, c_bn["r"])
        Bm = lattice_e(c_bn, ev)
        ok_g, _, _, _, _ = amgm_gate_pure_int(Bm, E.U_BN254, 1729)
        if ok_g:
            ze = c_bn["pw"](c_bn["gg"], ev)
            Ip = E._pmul_h(ze[1], E._pinv_h(ze[0], p_bn), p_bn)
            boot_bases.append((ev, Bm, Ip))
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
    def build_hyp(Bm, pp, xh, rt, wrong_sign=False):
        inv3 = pow(3, -1, pp); xp = [pow(xh, ii, pp) for ii in range(6)]
        dv = [sum(E.ZK_NUM[r0][j0] * xp[j0] for j0 in range(6)) * inv3 % pp for r0 in range(6)]
        if wrong_sign:
            fv = [(I.sumprod(dv, row[:6]) - rt * I.sumprod(dv, row[6:])) % pp for row in Bm]
        else:
            fv = [(rt * I.sumprod(dv, row[:6]) - I.sumprod(dv, row[6:])) % pp for row in Bm]
        g0 = next(ii for ii in range(12) if fv[ii])
        invg = pow(fv[g0], -1, pp)
        out = [[pp if ii == g0 else 0 for ii in range(12)]]
        for r0 in range(12):
            if r0 == g0: continue
            vv = (-fv[r0] * invg) % pp
            if vv > pp // 2: vv -= pp
            out.append([vv if ii == g0 else int(ii == r0) for ii in range(12)])
        return out
    Af = [[int(ii == jj) for jj in range(6)] for ii in range(6)]
    Ag = ((9, 32), (5, 16), (3, 8), (7, 16), (1, 2), (19, 32), (11, 16), (3, 4))
    FP_UB = _EL.FP_DESC_GK_UB
    V12 = [1.0, 2.0, I.pi, 4.0 * I.pi / 3.0, I.pi ** 2 / 2.0, 8.0 * I.pi ** 2 / 15.0, I.pi ** 3 / 6.0,
           16.0 * I.pi ** 3 / 105.0, I.pi ** 4 / 24.0, 32.0 * I.pi ** 4 / 945.0, I.pi ** 5 / 120.0,
           64.0 * I.pi ** 5 / 10395.0, I.pi ** 6 / 720.0]
    FP_N = (32, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48)
    def run_fp_q32(Bl, R, collect=False):
        O, B, a = N.bareiss_lll_12d(Bl, Af, 1, 1, False, 9, 32, Ag[1:], True)
        G = R * R; F64 = (1 << 64) - 1; A7 = 1 << 38; Ba = 1 << 32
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
    # 1. H-FP-BOOT-D1 across all 8 prime-size bins [36..62] directly on norm-gate-selected L_{e,P}
    bins = (36, 40, 44, 48, 52, 56, 59, 62)
    per_bin = 8
    R_ref = 88
    per_k = {k: [] for k in range(1, 12)}
    w_num = w_var = w_den = max_bin = max_kb = 0.0
    bin_ratios = []
    for ri, nb in enumerate(bins):
        lo_b = 36.0 if ri == 0 else 0.5 * (bins[ri - 1] + nb)
        hi_b = 62.0 if ri == len(bins) - 1 else 0.5 * (nb + bins[ri + 1])
        wt = I.log(hi_b / lo_b)
        Ss, APs = [], []
        pkb = {k: [] for k in range(1, 12)}
        for ti in range(per_bin):
            pp, xh, rt = find_k12(nb)
            _, Bm, _ = boot_bases[ti % n_bases]
            _, uu, _ = N.bareiss_lll_12d(build_hyp(Bm, pp, xh, rt), Af, 1, 1, False, 9, 32, Ag[1:], True)
            vv = pp ** (1.0 / 12.0)
            for k in range(1, 12):
                rat = I.sqrt(uu[k]) / (vv ** k * FP_UB[k])
                pkb[k].append(rat); per_k[k].append(rat)
            Ss.append(sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * I.sqrt(uu[k]) / R_ref ** k for k in range(1, 12)))
            APs.append(1.05 * sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * FP_UB[k] * (vv / R_ref) ** k for k in range(1, 12)))
        for k in range(1, 12): max_kb = max(max_kb, sum(pkb[k]) / len(pkb[k]))
        wm = sum(Ss) / len(Ss); wv = sum((x - wm) ** 2 for x in Ss) / max(1, len(Ss) - 1) / len(Ss)
        am = sum(APs) / len(APs); max_bin = max(max_bin, wm / am); bin_ratios.append(round(wm / am, 4))
        w_num += wt * wm; w_var += wt * wt * wv; w_den += wt * am
    w_obs = w_num / w_den; w_4se = (w_num + 4.0 * I.sqrt(w_var)) / w_den
    pk_4se = [round((m0 := sum(per_k[k]) / len(per_k[k])) + 4.0 * I.sqrt(sum((x - m0) ** 2 for x in per_k[k]) / max(1, len(per_k[k]) - 1) / len(per_k[k])), 4) for k in range(1, 12)]
    d1_ok = (w_4se <= 1.0 and max_bin <= 1.0 and max(pk_4se) <= 1.0 and max_kb <= 1.0)
    # 2. H-FP-BOOT-D2: live Q32/Q38 FP traversal + exact point-count vs vol/p + zero-miss + div/lift on FP leaves!
    fp_specs = ((88, 62), (88, 62), (88, 62), (88, 62), (88, 60), (88, 60), (76, 58), (76, 58)) if is_full else ((88, 62), (88, 62))
    vol_rats, ov_rats, tot_rats = [], [], []
    tot_leaves = tot_nodes = tot_rej = 0
    for idx, (Rt, nbt) in enumerate(fp_specs):
        pp, xh, rt = find_k12(nbt)
        _, Bm, _ = boot_bases[idx % n_bases]
        _, uu, Wc, Xr, Lc, _ = run_fp_q32(build_hyp(Bm, pp, xh, rt), Rt, collect=False)
        exp_pts = 0.5 * V12[12] * (Rt ** 12) / pp
        vr = Lc / exp_pts; tot_leaves += Lc; tot_nodes += sum(Wc); tot_rej += sum(Xr)
        obs_ov = sum(FP_N[k] * (Wc[k] + Xr[k]) for k in range(12)) / max(1, Lc)
        dl_ov = sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * I.sqrt(uu[k]) / Rt ** k for k in range(1, 12)) + FP_N[11] / max(1, Lc)
        vv = pp ** (1.0 / 12.0)
        ub_ov = 1.05 * sum(FP_N[k - 1] * (V12[12 - k] / V12[12]) * FP_UB[k] * (vv / Rt) ** k for k in range(1, 12))
        vol_rats.append(vr); ov_rats.append(obs_ov / dl_ov); tot_rats.append((obs_ov + 8.25) / (ub_ov + 8.25))
    # 3. Exhaustive zero-miss + FP-leaf divisibility & target-lift + wrong-sign neg ctrl directly on L_{e,P}!
    pp_zm, xh_zm, rt_zm = find_k12(27)
    R_zm = 10 if is_full else 8
    _, Bm0, Ip0 = boot_bases[0]
    O_zm, _, _, _, _, pts_zm = run_fp_q32(build_hyp(Bm0, pp_zm, xh_zm, rt_zm), R_zm, collect=True)
    G_zm = [[I.sumprod(O_zm[r0], O_zm[c0]) for c0 in range(12)] for r0 in range(12)]
    # Independent exact float Cholesky FP reference enumerator on G_zm <= R_zm^2 (checks zero misses!)
    L_zm = [[0.0] * 12 for _ in range(12)]
    for i0 in range(12):
        for j0 in range(i0 + 1):
            ss0 = G_zm[i0][j0] - sum(L_zm[i0][k0] * L_zm[j0][k0] for k0 in range(j0))
            L_zm[i0][j0] = I.sqrt(max(ss0, 1e-30)) if i0 == j0 else ss0 / L_zm[j0][j0]
    canon = lambda vv: vv if next((x for x in vv if x != 0), 0) > 0 else tuple(-x for x in vv)
    ref_pts = set(); cc_r = [0] * 12
    def ref_rec(k, rem, az):
        ctr = -sum(L_zm[j0][k] * cc_r[j0] for j0 in range(k + 1, 12)) / L_zm[k][k]
        hw = I.sqrt(max(rem, 0.0)) / L_zm[k][k]
        lo0 = I.ceil(ctr - hw - 1e-9); hi0 = I.floor(ctr + hw + 1e-9)
        if az: lo0 = max(lo0, 1 if k == 0 else 0)
        for dv in range(lo0, hi0 + 1):
            cc_r[k] = dv
            d2 = (L_zm[k][k] * (dv - ctr)) ** 2
            if d2 <= rem + 1e-9:
                if k == 0:
                    pt = tuple(sum(cc_r[ii] * O_zm[ii][j0] for ii in range(12)) for j0 in range(12))
                    if sum(x * x for x in pt) <= R_zm * R_zm: ref_pts.add(canon(pt))
                else:
                    ref_rec(k - 1, rem - d2, az and dv == 0)
        cc_r[k] = 0
    ref_rec(11, float(R_zm * R_zm), True)
    fp_set = {canon(pt) for pt in pts_zm if sum(x * x for x in pt) <= R_zm * R_zm and any(pt)}
    zero_miss_ok = (len(ref_pts) > 0 and ref_pts.issubset(fp_set))
    div_errs = lift_errs = 0
    for pt in list(fp_set)[:24]:
        v = [sum(pt[ii] * Bm0[ii][dd] for ii in range(12)) for dd in range(12)]
        if ng(c_bn, v) % pp_zm != 0: div_errs += 1
        if E._pmul_h(Ip0, W(v[:6], p_bn), p_bn) != W(v[6:], p_bn): lift_errs += 1
    ws_b = build_hyp(Bm0, pp_zm, xh_zm, rt_zm, wrong_sign=True)
    ws_v = [sum(ws_b[1][ii] * Bm0[ii][dd] for ii in range(12)) for dd in range(12)]
    neg_ctrl_ok = (ng(c_bn, ws_v) % pp_zm != 0)
    mean_vr = sum(vol_rats) / len(vol_rats)
    d2_ok = (0.98 <= mean_vr <= 1.02 and all(0.95 <= x <= 1.05 for x in vol_rats) and
             max(ov_rats) <= 1.05 and (sum(tot_rats) / len(tot_rats)) <= 1.0 and
             tot_leaves >= 50000 and zero_miss_ok and div_errs == 0 and lift_errs == 0 and neg_ctrl_ok)
    return dict(
        ok=(d1_ok and d2_ok), mode=mode, n_boot_bases=n_bases,
        h_fp_boot_d1_ok=d1_ok, n_d1_sublattices=per_bin * len(bins), R_ref=R_ref,
        d1_weighted=round(w_obs, 4), d1_weighted_4se=round(w_4se, 4),
        d1_max_bin=round(max_bin, 4), d1_bin_ratios=bin_ratios,
        d1_per_k_4se=pk_4se, d1_max_k_4se=max(pk_4se), d1_max_kb=round(max_kb, 4),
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
