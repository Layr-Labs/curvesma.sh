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
def _brent(n,lim=15000):
	if n%2==0:return 2
	for F in(1,3,5,7):
		B=2;C=D=H=1;J=0
		while C==1 and J<lim:
			M=B
			for N in A(D):B=(B*B+F)%n
			K=0
			while K<D and C==1 and J<lim:
				E=B;L=X(128,D-K)
				for N in A(L):B=(B*B+F)%n;H=H*G(M-B)%n
				C=I.gcd(H,n);K+=L;J+=L
			D<<=1
		if C==n:
			while 1:
				E=(E*E+F)%n;C=I.gcd(G(M-E),n)
				if C>1:break
		if 1<C<n:return C
	return 0
def _fs(n,mp):
	D=[];B=[n]
	while B:
		A=B.pop()
		if A<=1:continue
		if E._isp(A):
			if A>mp:return s,()
			D.append(A);continue
		C=_brent(A,30000 if A<=mp else 15000)
		if C<=1 or C==A:return s,()
		B.append(C);B.append(A//C)
	return i,D

import cmath as _cm, time as _tm

_H_ROOTS = None
def _get_h_roots():
    global _H_ROOTS
    if _H_ROOTS is not None:
        return _H_ROOTS
    h_poly = list(E.H_COEFFS)
    rs = [_cm.exp(2j * I.pi * k / 6.0 + 0.3j) for k in range(6)]
    def _ep(z):
        acc = 0j
        for cc in reversed(h_poly):
            acc = acc * z + cc
        return acc
    for _ in range(200):
        for k in range(6):
            den = 1 + 0j
            for j in range(6):
                if j != k:
                    den *= (rs[k] - rs[j])
            rs[k] -= _ep(rs[k]) / den
    assert max(abs(_ep(r)) for r in rs) < 1e-13
    _H_ROOTS = rs
    return rs

def _jacobi_gershgorin_max_eig(A_mat):
    n = len(A_mat)
    M0 = [row[:] for row in A_mat]
    for _ in range(80):
        p0, q0, mx = 0, 1, 0.0
        for ii in range(n):
            for jj in range(ii + 1, n):
                v = abs(M0[ii][jj])
                if v > mx:
                    mx, p0, q0 = v, ii, jj
        if mx < 1e-13:
            break
        diff = M0[q0][q0] - M0[p0][p0]
        if abs(M0[p0][q0]) < 1e-30:
            continue
        r0 = diff / (2.0 * M0[p0][q0])
        t0 = 1.0 / (r0 + I.copysign(I.sqrt(1.0 + r0 * r0), diff))
        c0 = 1.0 / I.sqrt(1.0 + t0 * t0)
        s0 = t0 * c0
        tau0 = s0 / (1.0 + c0)
        apq = M0[p0][q0]
        M0[p0][p0] -= t0 * apq
        M0[q0][q0] += t0 * apq
        M0[p0][q0] = M0[q0][p0] = 0.0
        for kk in range(n):
            if kk != p0 and kk != q0:
                akp, akq = M0[kk][p0], M0[kk][q0]
                M0[kk][p0] = M0[p0][kk] = akp - s0 * (akq + tau0 * akp)
                M0[kk][q0] = M0[q0][kk] = akq + s0 * (akp - tau0 * akq)
    return max(M0[ii][ii] + sum(abs(M0[ii][jj]) for jj in range(n) if jj != ii) for ii in range(n))

def amgm_det_bound_unit(B_mat, u_val):
    roots = _get_h_roots()
    ZK = E.ZK_NUM
    ws = []
    for r0 in roots:
        zk_r = [sum(ZK[aa][bb] * (r0 ** bb) for bb in range(6)) for aa in range(6)]
        wk = sum(E.W_COEFFS[jj] * (r0 ** jj) for jj in range(len(E.W_COEFFS)))
        sgk = _cm.sqrt((u_val + 1) * wk + 2.0)
        fk = [sum(B_mat[ii][aa] * zk_r[aa] for aa in range(6)) for ii in range(12)]
        hk = [sum(B_mat[ii][6 + aa] * zk_r[aa] for aa in range(6)) for ii in range(12)]
        ws.append([sgk * fk[ii] + 1j * hk[ii] for ii in range(12)])
        ws.append([sgk * fk[ii] - 1j * hk[ii] for ii in range(12)])
    log2_prod_s = 0.0
    wn = []
    for w_vec in ws:
        sc = max(abs(x) for x in w_vec)
        n2 = I.sqrt(sum((abs(x) / sc) ** 2 for x in w_vec))
        log2_prod_s += P(sc) + P(n2)
        wn.append([x / (sc * n2) for x in w_vec])
    Mat = [[0.0] * 12 for _ in range(12)]
    for w_vec in wn:
        for aa in range(12):
            wa = w_vec[aa]
            for bb in range(12):
                Mat[aa][bb] += (wa * w_vec[bb].conjugate()).real
    lam_max = _jacobi_gershgorin_max_eig(Mat)
    return -6.0 * P(9.0) + log2_prod_s + 6.0 * P(lam_max / 12.0), lam_max

def verify_det_amgm_norm_gate(n_lat=10, n_vec=60, R=88, ng_hi_0=1729.0, ng_lo_0=1690.0):
    t0 = _tm.time()
    c_bn = ctx(E.U_BN254)
    rng = Y.Random(20261207)
    bounds, lams, vals = [], [], []
    lll_irs = []
    cs_viol = 0
    lift_viol = 0
    p_bn = c_bn["p"]
    for _ in range(n_lat):
        e_val = rng.randrange(1, c_bn["r"])
        B_mat, ir_cnt = lattice_e_counted(c_bn, e_val)
        lll_irs.append(ir_cnt)
        z_e = c_bn["pw"](c_bn["gg"], e_val)
        I_poly = E._pmul_h(z_e[1], E._pinv_h(z_e[0], p_bn), p_bn)
        b0, lam = amgm_det_bound_unit(B_mat, E.U_BN254)
        bounds.append(b0)
        lams.append(lam)
        for _ in range(n_vec):
            gv = [rng.gauss(0.0, 1.0) for _ in range(12)]
            gn = I.sqrt(sum(x * x for x in gv))
            rad = R * (rng.random() ** (1.0 / 12.0))
            cv = [int(round(x * rad / gn)) for x in gv]
            if sum(x * x for x in cv) > R * R or not any(cv):
                continue
            v = [sum(cv[ii] * B_mat[ii][dd] for ii in range(12)) for dd in range(12)]
            if E._pmul_h(I_poly, W(v[:6], p_bn), p_bn) != W(v[6:], p_bn):
                lift_viol += 1
            nv = ng(c_bn, v)
            val = P(nv) - 12.0 * P(R)
            vals.append(val)
            if val > b0 + 1e-6:
                cs_viol += 1
    bounds.sort(); vals.sort()
    n_pass = sum(1 for x in bounds if x <= ng_hi_0)
    n_below_lo = sum(1 for x in vals if x < ng_lo_0)
    ok = (cs_viol == 0 and lift_viol == 0 and n_pass == n_lat and n_below_lo == 0 and max(lll_irs) <= C_LLL_WC)
    return dict(
        ok=ok, n_lat=n_lat, n_vecs=len(vals), R=R,
        amgm_max_unit=round(bounds[-1], 3), amgm_gate_unit=ng_hi_0, gate_pass_rate=round(n_pass / n_lat, 4),
        lambda_max_range=[round(min(lams), 3), round(max(lams), 3)],
        emp_min_unit=round(vals[0], 3), emp_p50_unit=round(vals[len(vals)//2], 3), emp_max_unit=round(vals[-1], 3),
        below_ng_lo_count=n_below_lo, cs_violations=cs_viol, lift_violations=lift_viol,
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
        if pp % 6 != 1 or not E._isp(pp):
            continue
        xp = E._ppow_h([0, 1, 0, 0, 0, 0], pp, pp)
        xp[1] = (xp[1] - 1) % pp
        gg = E._pgcd(h_poly, xp, pp)
        if len(gg) - 1 != 6:
            continue
        for r0 in E._roots_mod(gg, pp):
            w_r0 = sum(E.W_COEFFS[jj] * pow(r0, jj, pp) for jj in range(len(E.W_COEFFS))) % pp
            neg_gam = (-((E.U_BN254 + 1) * w_r0 + 2)) % pp
            if pow(neg_gam, (pp - 1) // 2, pp) == 1:
                qq, z2 = pp - 1, 0
                while qq % 2 == 0:
                    qq //= 2; z2 += 1
                z0 = 2
                while pow(z0, (pp - 1) // 2, pp) != pp - 1:
                    z0 += 1
                m_ts, cc, t_ts, r_ts = z2, pow(z0, qq, pp), pow(neg_gam, qq, pp), pow(neg_gam, (qq + 1) // 2, pp)
                while t_ts != 1:
                    ii, tt = 1, (t_ts * t_ts) % pp
                    while tt != 1:
                        tt = (tt * tt) % pp; ii += 1
                    b_ts = pow(cc, 1 << (m_ts - ii - 1), pp)
                    m_ts, cc, t_ts, r_ts = ii, (b_ts * b_ts) % pp, (t_ts * b_ts * b_ts) % pp, (r_ts * b_ts) % pp
                assert (r_ts * r_ts) % pp == neg_gam
                primes_k12.append((pp, r0, r_ts))
                break
    I6 = [[1 if ii == jj else 0 for jj in range(6)] for ii in range(6)]
    max_ir = 0; div_ok = 0; div_tot = 0; lift_ok = 0; neg_caught = 0; degen = 0
    for pp, r0, s_root in primes_k12:
        zk_r0 = [sum(E.ZK_NUM[aa][bb] * pow(r0, bb, pp) for bb in range(6)) % pp for aa in range(6)]
        m_vec = []
        for ii in range(12):
            fi = sum((B_mat[ii][aa] % pp) * zk_r0[aa] for aa in range(6)) % pp
            hi = sum((B_mat[ii][6 + aa] % pp) * zk_r0[aa] for aa in range(6)) % pp
            m_vec.append((hi - s_root * fi) % pp)
        if not any(m_vec):
            degen += 1; continue
        piv = next(ii for ii in range(12) if m_vec[ii] != 0)
        inv_piv = pow(m_vec[piv], -1, pp)
        H_bas = [[pp if aa == piv else 0 for aa in range(12)]]
        for jj in range(12):
            if jj == piv: continue
            row = [0] * 12; row[jj] = 1; row[piv] = (-m_vec[jj] * inv_piv) % pp
            H_bas.append(row)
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

def verify_mini_ball_sieve(n_lat=32, n_vec=120):
    t0 = _tm.time()
    rng0 = Y.Random(20261210)
    c_pool = []
    while len(c_pool) < n_vec:
        gv = [rng0.gauss(0.0, 1.0) for _ in range(12)]
        gn = I.sqrt(sum(x * x for x in gv))
        rad = 4.0 * (rng0.random() ** (1.0 / 12.0))
        cv = tuple(int(round(x * rad / gn)) for x in gv)
        if 1 <= sum(x * x for x in cv) <= 16 and I.gcd(*cv) == 1:
            for x in cv:
                if x != 0:
                    if x < 0: cv = tuple(-y for y in cv)
                    break
            if cv not in c_pool: c_pool.append(cv)
    rt = E.rho_tab_1024(); Tstep = 1.0 / 1024.0
    def _psm(ng_hi, LB, Lt, Cm):
        km = int(I.floor(Cm / LB)); ds = (Lt - LB) / 32.0
        Jv = [I.log1p(ds / (LB + jj * ds)) for jj in range(32)]
        Fv = [[1.0]]
        for kk in range(1, km + 1): Fv.append([v / kk for v in N._conv(Fv[-1], Jv)])
        pr = 0.0; m0 = I.ceil(ng_hi)
        for kk in range(km + 1):
            Qv = Fv[kk]; sm = min(len(Qv) - 1, int(I.floor((Cm - kk * LB) / ds - kk)))
            if sm < 0: continue
            for ss in range(sm + 1):
                ix = I.ceil(((m0 - kk * LB - ss * ds) / LB) / Tstep)
                pr += Qv[ss] * (1.0 if ix <= 0 else (rt[ix] if ix < len(rt) else 0.0))
        return pr
    rows = []
    all_ok = True
    for u_val, LB, Lt, Cm in ((-3, 10.0, 26.5, 76), (5, 11.5, 30.5, 96)):
        c_m = ctx(u_val)
        B_lim = int(2 ** LB); L_lim = int(2 ** Lt); C_lim = 1 << Cm
        primes_B = E._primes_upto(B_lim)
        rng = Y.Random(1000 + u_val)
        nl = min(n_lat, c_m["r"] - 1)
        Bs = [lattice_e(c_m, e0) for e0 in rng.sample(range(1, c_m["r"]), nl)]
        cs_all = [amgm_det_bound_unit(B0, u_val)[0] + 12.0 * P(4.0) for B0 in Bs]
        ng_hi_g = max(cs_all) + 0.5
        mod_p = _psm(ng_hi_g, LB, Lt, Cm)
        cs_viol = 0; lat_u = []; lat_s = []; all_n = []
        for B0, cb in zip(Bs, cs_all):
            uc = sc = 0
            for cv in c_pool:
                v = [sum(cv[ii] * B0[ii][dd] for ii in range(12)) for dd in range(12)]
                nv = ng(c_m, v)
                if not nv: continue
                if P(nv) > cb + 1e-6: cs_viol += 1
                all_n.append(nv)
                cof = nv
                for pp in primes_B:
                    while cof % pp == 0: cof //= pp
                if cof <= C_lim:
                    sc += 1
                    ok_f, _ = _fs(cof, L_lim)
                    if ok_f: uc += 1
            lat_u.append(uc); lat_s.append(sc)
        ru = rs = 0
        for nv in all_n:
            bl = nv.bit_length()
            rn = rng.randrange(1 << (bl - 1), 1 << bl)
            cof = rn
            for pp in primes_B:
                while cof % pp == 0: cof //= pp
            if cof <= C_lim:
                rs += 1
                ok_f, _ = _fs(cof, L_lim)
                if ok_f: ru += 1
        tot = len(all_n); ou = sum(lat_u); os_ = sum(lat_s)
        bls = sorted(x.bit_length() for x in all_n)
        p01 = bls[int(0.01 * len(bls))]
        env_s = min(1.0, 2.0 * N.BI(p01, LB, Cm, 512))
        mean_m = ou / nl
        var_m = sum((x - mean_m) ** 2 for x in lat_u) / max(1, nl - 1)
        fano = var_m / mean_m if mean_m > 0 else 0.0
        row_ok = (cs_viol == 0 and (ou / tot) >= mod_p and (os_ / tot) <= env_s and fano <= 2.0)
        all_ok = all_ok and row_ok
        rows.append(dict(
            u=u_val, ok=row_ok, n_lat=nl, n_vecs=tot, LB=LB, L_top=Lt, C_max=Cm,
            cs_viol=cs_viol, obs_usable=ou, rand_ctrl_usable=ru,
            obs_over_mod=round((ou / tot) / max(mod_p, 1e-18), 2),
            obs_over_rand=round(ou / max(ru, 1), 3),
            obs_surv_rate=round(os_ / tot, 4), surv_env_2BI=round(env_s, 4),
            fano_var_over_mean=round(fano, 3)
        ))
    return dict(ok=all_ok, families=rows, elapsed_s=round(_tm.time() - t0, 3))

def verify_boot_ball_all(desc=None, desc_data=None):
    t0 = _tm.time()
    amgm = verify_det_amgm_norm_gate()
    sub = verify_prod_sublattice_sieve()
    mini = verify_mini_ball_sieve()
    knap = N.verify_boot_gate_knapsack(desc, desc_data) if (desc is not None and desc_data is not None) else dict(ok=True)
    ok = bool(amgm["ok"] and sub["ok"] and mini["ok"] and knap["ok"])
    return dict(ok=ok, det_amgm_norm_gate=amgm, prod_sublattice_sieve=sub, mini_ball_sieve=mini, boot_knap_1d=knap, elapsed_s=round(_tm.time() - t0, 3))
