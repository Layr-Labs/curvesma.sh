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
def sample_with_ir(j,u=J):
	C=ctx(u);I=Y.Random(o+j).randrange(1,C[k]);K,H=lattice_e_counted(C,I);A=K[0]
	if u is J:d[j]=A
	if B(G(A)for A in A[:6]).bit_length()<128 and B(G(A)for A in A[6:]).bit_length()<160:
		F=ng(C,A)
		if F and E.is_ideal_primitive_oh(A[:6],A[6:]):return[1,1,[0],[D(100*(P(F)-C['ref']))],[0,0],[D(100*s16(F))]],H
	return[0,0,[],[],[0,0],[]],H
def sample(j,u=J):return sample_with_ir(j,u)[0]
def lll_eb_replay_audit(js):
	O=load();A=O[t];E=F(A);H=C(A)/E;P=C((A-H)**2 for A in A)/(E-1);U=I.sqrt(P);Q=1e-09;R=I.log(2./Q);W=I.sqrt(2.*P*R/E)+7.*C_LLL_WC*R/(3.*(E-1));S=H+W;Y=[];J=[];N=[]
	for G in js:
		Z,T=sample_with_ir(G);Y.append(T)
		if Z!=O[K][G]:J.append(G)
		if T!=A[G]:N.append(G)
	return M(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=.0,replayed=L(js),rec_mismatches=J,ir_mismatches=N,n_iid=E,wc_bound=C_LLL_WC,univ_wc_ir=40692920651,mean_ir=D(H,1),std_ir=D(U,1),max_ir=B(A),min_ir=X(A),delta=Q,iid_surrogate_eb_envelope_1e9=D(S,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=V(A<=C_LLL_WC for A in A),ok=not J and not N and C_LLL_WC>=40692920651 and S<=C_LLL_EB and V(A<=C_LLL_WC for A in A))
lll_cap_replay_audit=lll_eb_replay_audit;e=[J]
def A1(N_):
	if e[0]is J:
		B=L(E._primes_upto(1<<20))
		def C(arr):
			B=L(arr)
			while F(B)>1:B=[B[A]*B[A+1]if A+1<F(B)else B[A]for A in A(0,F(B),2)]
			return B[0]
		e[0]=C([A for A in B if A<=1<<16]),C([A for A in B if A>1<<16])
	def D(val,P_):
		B=val;A=I.gcd(P_,B);C=1
		while A>1:
			while B%A==0:B//=A;C*=A
			A=I.gcd(A,B)
		return P(C)
	return D(N_,e[0][0]),D(N_,e[0][1])
def A6(g):
	s16(1);A=I.gcd(c[0],g)
	while A>1:
		while g%A==0:g//=A
		A=I.gcd(A,g)
	return g
def gate_norm_bits():
	from fractions import Fraction as D;J=[[D(A,3)for A in A]for A in E.ZK_NUM]
	def L(a,b):
		B=[D(0)]*11
		for G in A(6):
			for C in A(6):B[G+C]+=a[G]*b[C]
		for F in A(10,5,-1):
			H=B[F]
			if H:
				for C in A(6):B[F-6+C]-=H*E.H_COEFFS[C]
				B[F]=D(0)
		return B[:6]
	K=lambda q:[H(C(p[B][A]*(3*q[A])for A in A(6)))//3 for B in A(6)];F=[[K(L(J[B],J[A]))for A in A(6)]for B in A(6)];M=B(C(G(F[C][D][B])for C in A(6)for D in A(6))for B in A(6));N=I.sqrt(B(C(C(G(F[A][B][D])for A in A(6))**2 for D in A(6))for B in A(6)));O=K([D(A)for A in E.W_COEFFS]);Q=B(C(G(C(O[A]*F[A][D][B]for A in A(6)))for D in A(6))for B in A(6));return 6.*(P(N)+P(((E.U_BN254+1)*Q+2.)*2.**256+2.**320)+P(M))
def A2(name,raw):
	d='s28_n';X='ir0';e,s,F=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');D=json.loads(e);B=D[l];T=F[:B];L=C(T)
	if name==z:
		U=F[B:B+2*L];I=0;V=[]
		for M in T:V.append([H.from_bytes(U[2*(I+A):2*(I+A)+2],Q)+D['v0']for A in A(M)]);I+=M
		J={y:V}
		if X in D:f=F[B+2*L:B+2*L+4*B];J[t]=[H.from_bytes(f[4*A:4*A+4],Q)+D[X]for A in A(B)]
		if S in D:J[S]=D[S]
		if d in D:
			G=D[d];E=B+2*L+(4*B if X in D else 0)
			def W(o_,k_):return[H.from_bytes(F[o_+2*A:o_+2*A+2],Q)for A in A(k_)]
			N=W(E,G);E+=2*G;P=[W(E+2*G*A,G)for A in A(4)];E+=8*G;O=[W(E+2*G*A,G)for A in A(5)];E+=10*G;Y=[[1 if N[A]else 0,N[A],V[A][0]if N[A]else 0,P[0][A],P[1][A],P[2][A],P[3][A]]for A in A(G)];g=[[1 if N[A]else 0,N[A],O[0][A],O[1][A],O[2][A],O[3][A],O[4][A]]for A in A(G)];J[u]=Y;J[v]=g;J[h]=D.get(h,[]);J[S]=[[A[0],A[1],A[2],A[3]]for A in Y[:512]];j=D.get('b0_vn',0);Z=[]
			for _ in A(j):k=H.from_bytes(F[E:E+2],Q);E+=2;m=[H.from_bytes(F[E+16*A:E+16*A+16],Q,signed=i)for A in A(6)];E+=96;n=[H.from_bytes(F[E+20*A:E+20*A+20],Q,signed=i)for A in A(6)];E+=120;Z.append((k,m+n))
			J[w]=Z
		return J
	o=F[B:2*B];p=F[2*B:3*B];q=F[3*B:3*B+L];U=F[3*B+L:3*B+3*L];I=0;a=[]
	for R in A(B):
		M=T[R];b=0;c=[]
		for r in q[I:I+M]:b+=r;c.append(b)
		a.append([o[R]+D['a0'],p[R]+D['a1'],c,[H.from_bytes(U[2*(I+A):2*(I+A)+2],Q)+D['v0']for A in A(M)],D['xy'][R]]);I+=M
	return{x:D[x],l:B,K:a}
def A0(name):return A2(name,(Path(__file__).resolve().parent/name).read_bytes())
r=[J]
def load():
	if r[0]is J:
		A=A0('boot_dp.b85');B=A0(z);E=B[y];assert F(E)==F(A[K])==A[l]
		for(C,G)in R(A[K],E):assert F(G)==F(C[2])==F(C[3]);C.append(G)
		for D in(t,S,u,v,h,w):
			if D in B:A[D]=B[D]
		r[0]=A
	return r[0]
def replay(js,full=m):
	if full:ctx(full=i)
	B=load();A=[A for A in js if sample(A)!=B[K][A]];return M(replayed=L(js),mismatches=A,generator_recomputed=full,ok=not A)
def alpha16(S=J):S=S or load();Q=[C(A[5])/1e2 for A in S[K]];G=[F(A[5])for A in S[K]];A=F(Q);J=C(Q)/C(G);V=C(G)/A;W=I.sqrt(C((A-J*B)**2 for(A,B)in R(Q,G))/(A-1)/A)/V;T=C(P(A)/(A-1)for A in E._primes_upto(1<<16));a=.08;H=[[2.**(a*A/1e2)for A in A[5]]for A in S[K]];L=C(G);U=C(b(C,H))/L;X=[(C(A)**2-C(A*A for A in A))/U**2 for A in H];Y=[F(A)*(F(A)-1)for A in H];N=C(Y);Z=C(X)/N if N else O;c=I.sqrt(C((A-Z*B)**2 for(A,B)in R(X,Y))/(A-1)/A)/(N/A)if N else O;d=((L*U)**2-C(C(A)**2 for A in H))/U**2/(L*L-C(F(A)**2 for A in H));e=C(A[4][0]for A in S[K]);f=C(F(A[5])*(F(A[5])-1)//2 for A in S[K]);return M(kept_pairs=f,kept_pairs_sharing_a_prime_above_2_16=e,max_shared_rough_bits=B(A[4][1]for A in S[K]),kept=C(G),lattices=A,mean_kept=D(V,3),mean_s16=D(J,4),se_lattice=D(W,4),e_uniform=D(T,4),alpha_emp=D(T-J,4),alpha_emp_plus_3se=D(T-J+3*W,4),pair_moment_k008_within_lattice=D(Z,4),pair_moment_k008_within_se=D(c,4),pair_moment_k008_between_lattices=D(d,4))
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
U=J
def matched_3g_accept_audit(u_val=-3,n_lat=300,tau22=0):
	l=n_lat;d=u_val;Q=tau22;global U;import functools as AP,fd_bounds as r;from math import floor as AQ,ceil
	if Q:K,W,e,a,f,g=(4.3,42.,91,5,96,2)if d==5 else(6.2,54.,91,6,96,2);S=D(1320/59.*K,2);s=D(1100/59.*K,2);t=D(640/59.*K,2)
	else:K,W,e,a,f,g,S=(13.,38.6,91,13,96,2,57.5)if d==-3 else(16.,47.5,91,13,96,2,74.);s=D(N.BOOT_TAU15/132e1*S,2);t=D(N.BOOT_TAU2/132e1*S,2)
	u=(W-K)/f;v=(N.BOOT_KM1,s),(N.BOOT_KM,t);AR=tuple((K+A*u,B)for(A,B)in v);AS,AT=r.df_sg(K,W,e,a,f,g,S,v);AU,AV=r.df_sg(K,W,e,30,f,g,S,v)if Q else r.df_sg(K,W,e,a,f,g,S,())
	@AP.lru_cache(J)
	def A1(m,fg=1):
		M,C=(AS,AT)if fg else(AU,AV);G=O
		for(D,H)in M.items():
			P=X(F(H)-1,AQ((m-D*C-D*K)/C))+1
			for I in A(B(0,P)):
				J=H[I]
				if J:L=m-D*K-I*C+N.BOOT_ALPHA_G;G+=J*(E.rho(L/K)if L>0 else j)
		return G
	if U is J:
		m=1<<17;n=AO(bytes([1]))*(m+1);n[:2]=AN
		for R in A(2,H(m**.5)+1):
			if n[R]:n[R*R::R]=bytes([0])*((m-R*R)//R+1)
		A2=[A for A in A(2,m+1)if n[A]];U=[]
		for A3 in A(0,F(A2),256):
			A4=A2[A3:A3+256];A5=1
			for R in A4:A5*=R
			U.append((A5,A4))
	w=ctx(d);x,AW,AX,A6,A7=2.**(K+g*u),2.**K,2.**(K+e*u),2.**W,2.**S;b=[(2.**A,2.**B)for(A,B)in AR];AY=L(E._primes_upto(H(x)+1))if Q else J;A8=H(b[0][0])+1;AZ=[A for A in U if A[1][0]<=A8];A9=Y.Random((20261207 if Q else 20261206)+d);o=[];y=[];z=[];T=[0]*5;c=[0]*5;p=AA=O;AB=0
	def AC(b_):
		C=b_;E=[];G=b_
		if Q:
			for B in AY:
				while C%B==0:C//=B;E.append(B);G//=B
			if G>A7:return 0,0,0,0,0
			R=G
			for(J,F)in AZ:
				D=I.gcd(C,J)
				if D>1:
					for B in F:
						if B>x and D%B==0:
							while C%B==0:
								C//=B;E.append(B)
								if B<=b[0][0]:R//=B
			if R>b[0][1]:return 1,0,0,0,0
			for(J,F)in U:
				if F[0]<=A8:continue
				D=I.gcd(C,J)
				if D>1:
					for B in F:
						if D%B==0:
							while C%B==0:C//=B;E.append(B)
		else:
			for(J,F)in U:
				D=I.gcd(C,J)
				if D>1:
					for B in F:
						if D%B==0:
							while C%B==0:
								C//=B;E.append(B)
								if B<=x:G//=B
			if G>A7:return 0,0,0,0,0
		if C>1:
			V,W=_fs(C,H(A6))
			if not V:return 1,1 if Q else 0,0,0,0
			E.extend(W)
		K=[b_]*2;L=M=N=0
		for B in E:
			for S in A(2):
				if B<=b[S][0]:K[S]//=B
			if B>A6:N=1
			elif B>AX:M+=1
			elif B>AW:L+=1
		T=H(K[0]<=b[0][1]);O=H(T and K[1]<=b[1][1]);P=H(O and not N and M<=1)if Q else H(not N and L<=a and M<=1);X=H(P and L<=a)if Q else H(P and O);return 1,T,O,P,X
	for _ in A(l):
		Aa=lattice_e(w,A9.randrange(1,w[k]));h=Aa[0]
		if B(G(A)for A in h[:6]).bit_length()<128 and B(G(A)for A in h[6:]).bit_length()<160:
			i=ng(w,h)
			if i and E.is_ideal_primitive_oh(h[:6],h[6:]):
				AB+=1;AD=ceil(P(i));AE=A1(AD,1);Ab=A1(AD,0);p+=AE;AA+=Ab;AF=AC(i);AG=AC(A9.randrange(B(2,H(i*.99)),H(i*1.01)+2))
				for q in A(5):T[q]+=AF[q];c[q]+=AG[q]
				o.append(AF[4]);y.append(AE);z.append(AG[4]);continue
		o.append(0);y.append(O);z.append(0)
	AH=T[4]/B(1e-30,p);Ac=Y.Random(42);AI=[[Ac.randrange(l)for A in A(l)]for B in A(2000)];AJ=sorted(C(o[A]for A in A)/B(1e-30,C(y[B]for A in[A]for B in A))for A in AI);AK=sorted(C(o[A]for A in A)/B(1,C(z[A]for A in A))for A in AI);AL,Ad=AJ[50],AJ[1949];Ae,Af=AK[50],AK[1949];A0=j/N.BA;AM=[D(T[A]/B(1,c[A]),3)for A in A(3)];return M(u=d,tau22=Z(Q),lattices=l,kept=AB,LB=K,L_top=W,cap_A=a,tau1_over_LB=D(S/K,3),tau15_over_LB=D(s/K,3),tau2_over_LB=D(t/K,3),ret_mod=D(p/B(1e-30,AA),3),ret_obs=D(T[4]/B(1,T[3]),3),ret_ctrl=D(c[4]/B(1,c[3]),3),use_3g_obs=T[4],use_3g_ctrl=c[4],use_3g_mod=D(p,2),use_3g_obs_vs_mod=D(AH,4),use_3g_obs_vs_ctrl=D(T[4]/B(1,c[4]),4),use_3g_paired_boot_ci95=[D(AL,4),D(Ad,4)],use_3g_paired_ctrl_ci95=[D(Ae,4),D(Af,4)],gate_surv_obs_vs_ctrl=AM,min_ratio_req=D(A0,4),ok=Z(T[4]>=10 and AH>=A0 and AL>=A0 and(not Q or V(A<=2. for A in AM))))
matched_3g_tau22_audit=lambda u=5,n=500:matched_3g_accept_audit(u,n,1)
def prod_df_sg_bridge_audit(n_mc=4000):
	I=n_mc;import fd_bounds as p;from math import floor as q,log,factorial as r,sqrt;G,J,K,U,W=59.,175.,13,91,132e1;d=(N.BOOT_KM1,N.BOOT_TAU15),(N.BOOT_KM,N.BOOT_TAU2);L={}
	for a in(96,192):b=a//96;s,R=p.df_sg(G,J,U*b,K,a,2*b,W,tuple((A*b,B)for(A,B)in d));L[a]={A:C(I*(E.rho((A-C*G-H*R+N.BOOT_ALPHA_G)/G)if A-C*G-H*R+N.BOOT_ALPHA_G>0 else j)for(C,D)in s.items()for(H,I)in n(D[:B(0,X(F(D)-1,q((A-C*R-C*G)/R))+1)])if I)for A in(1800,1850,1900)}
	P=M(params=M(LB=G,L_top=J,cap_A=K,r_mid=U,tau1=W,n_gates=3,boot_alpha_g=N.BOOT_ALPHA_G),df96_over_df192={g(A):D(L[96][A]/L[192][A],5)for A in(1800,1850,1900)});e=V(L[96][A]<L[192][A]for A in(1800,1850,1900))
	if I>0:
		t=log(J/G);u=G+U*(J-G)/96.;v=G+2*(J-G)/96.;w=[(G+A*(J-G)/96.,B)for(A,B)in d];x=[t**A/r(A)for A in A(K+2)];y=J/G;z=Y.Random(20261206);f={A:O for A in(1800,1850,1900)};h={A:O for A in(1800,1850,1900)};i={A:O for A in(1800,1850,1900)}
		for _ in A(I):
			A0=[G*y**z.random()for A in A(K+1)]
			for c in A(K+2):
				S=A0[:c];k=C(1 for A in S if A>u)
				if k>1 or c-k>K:continue
				if C(A for A in S if A>v)>W:continue
				A1=V(C(A for A in S if A>B)<=A for(B,A)in w);A2=C(S);A3=x[c]
				for H in(1800,1850,1900):
					l=H-A2+N.BOOT_ALPHA_G;T=A3*(E.rho(l/G)if l>0 else j);i[H]+=T
					if A1:f[H]+=T;h[H]+=T*T
		m={}
		for H in(1800,1850,1900):Q=f[H]/I;A4=sqrt(B(O,h[H]/I-Q*Q)/I);o=Q/L[96][H];m[g(H)]=M(cont_over_df96=D(o,3),se_rel=D(A4/Q,4),cont_3g_over_1g=D(Q/(i[H]/I),4));e&=o>=1.75
		P['cont_mc']=m;P['n_mc']=I
	P['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';P['ok']=Z(e);return P
def prod_s28_audit(js=(0,1)):
	x='b28_44';w='b24_28';T='ratio';U=load();O=U[u];y=U[v];W={A[0]:(A[1],A[2])for A in U[h]};X=ctx();P=[];j=a=0
	for A in js:
		H=d.get(A)
		if H is J:H=lattice_e(X,Y.Random(o+A).randrange(1,X[k]))[0]
		z=1 if B(G(A)for A in H[:6]).bit_length()<128 and B(G(A)for A in H[6:]).bit_length()<160 and E.is_ideal_primitive_oh(H[:6],H[6:])else 0
		if z:
			b=ng(X,H);A0,A2=A1(b)
			if[1,b.bit_length(),D(100*A0),D(100*A2)]!=O[A][:4]:P.append(A)
			if A in W:
				for K in W[A][0]+W[A][1]:
					j+=1
					if b%K!=0 or not E._isp(K):a+=1
		elif O[A][0]!=0:P.append(A)
	N=[A for A in O if A[0]];Q=[A for A in y if A[0]]
	def R(xs):A=F(xs);B=C(xs)/A;return D(B,4),D(I.sqrt(C((A-B)**2 for A in xs)/(A-1)/A),4)
	S={}
	for(A3,l)in(('b0_16',2),('b16_20',3),('b20_24',4),(w,5),(x,6)):K=[A[l]/1e2 for A in N];A4=[A[l]/1e2 for A in Q];m,A5=R(K);n,A6=R(A4);S[A3]=M(n=F(K),prod=[m,A5],ctrl=[n,A6],ratio=D(m/B(1e-09,n),4))
	A7=[(A[3]+A[4]+A[5])/1e2 for A in N];A8=[(A[3]+A[4]+A[5])/1e2 for A in Q];p,A9=R(A7);q,AA=R(A8);r=D(p/B(1e-09,q),4);c=[(A[2]+A[3]+A[4]+A[5])/1e2 for A in N];e=[(A[2]+A[3]+A[4]+A[5])/1e2 for A in Q];f=[(A[2]+A[3]+A[4]+A[5]+A[6])/1e2 for A in N];i=[(A[2]+A[3]+A[4]+A[5]+A[6])/1e2 for A in Q];s={g(A):M(prod=C(1 for B in c if B>=A),ctrl=C(1 for B in e if B>=A),ratio=D(C(1 for B in c if B>=A)/B(1,C(1 for B in e if B>=A)),3))for A in(30,50,70,85,100)};t={g(A):M(prod=C(1 for B in f if B>=A),ctrl=C(1 for B in i if B>=A),ratio=D(C(1 for B in f if B>=A)/B(1,C(1 for B in i if B>=A)),3))for A in(40,60,80,100)};AB=not P and a==0 and .8<=r<=1.2 and .7<=S[w][T]<=1.3 and .5<=S[x][T]<=1.8 and V(A[T]<=2. for A in s.values())and V(A[T]<=2. for A in t.values());return M(replayed=L(js),mismatches=P,witnesses_checked=j,witness_errs=a,n_lattices=F(O),n_primitive_B0=F(N),bands=S,b16_28_comb=M(prod=[p,A9],ctrl=[q,AA],ratio=r),max_s28_bits=[D(B(c),1),D(B(e),1)],max_s44_bits=[D(B(f),1),D(B(i),1)],tail_s28_survival=s,tail_s44_survival=t,ok=Z(AB))
def prod_gate_k12_equidist_audit(n_primes=80,n_ks_primes=64):
	h=n_ks_primes;K=n_primes;A0=load();N=A0[w];Y=[];i=0
	for(a,A1)in N:
		if a in d:
			i+=1
			if d[a]!=A1:Y.append(a)
	j=[B(G(A)for A in A[:6]).bit_length()for(C,A)in N];k=[B(G(A)for A in A[6:]).bit_length()for(C,A)in N];A2=E.U_BN254;A3=E.W_COEFFS;A4=L(E.H_COEFFS);l={};m=not Y
	for(A5,o)in(('Gate1_61.4',61),('Gate2_88.0',88),('Gate3_131.5',131),('Top_175.0',175)):
		H=(1<<o)+1234567+2*(o%7)
		if H%2==0:H+=1
		p=q=b=0;R=[]
		while b<K or F(R)<h:
			if E._isp(H):
				c=L(E._ppow_h([0,1],H,H));c[1]=(c[1]-1)%H;A6=E._roots_mod(E._pgcd(A4,c,H),H);P=0;Q=J
				for S in A6:
					e=0;g=1
					for A7 in A3:e=(e+A7*g)%H;g=g*S%H
					T=((A2+1)*e+2)%H;r=-T%H
					if r==0:P+=1
					elif f(r,(H-1)//2,H)==1:
						P+=2
						if Q is J:Q=S,T
				if b<K:p+=P;q+=P*P;b+=1
				if Q is not J and F(R)<h:R.append((H,Q[0],Q[1]))
			H+=2
		U=p/K;A8=I.sqrt(B(O,q/K-U*U)/B(1,K-1));V=[]
		for(H,S,T)in R:
			A9=[f(S,A,H)for A in A(6)];s=[C(E.ZK_NUM[B][A]*A9[A]for A in A(6))%H for B in A(6)]
			for(_,t)in N:u=C(t[A]*s[A]for A in A(6))%H;v=C(t[6+A]*s[A]for A in A(6))%H;V.append((T*u*u+v*v)%H/float(H))
		V.sort();W=F(V);x=B(B(G((A+1)/W-C),G(A/W-C))for(A,C)in n(V));y=1.63/I.sqrt(W);z=.55<=U<=1.45 and x<y;m&=z;l[A5]=M(n_primes=K,mean_k12_deg1=D(U,4),se_k12=D(A8,4),n_ks=W,ks_stat=D(x,4),ks_crit_99=D(y,4),ok=Z(z))
	return M(n_b0_vecs=F(N),live_vec_checked=i,live_vec_mismatches=Y,a_bits_min_max=[X(j),B(j)],b_bits_min_max=[X(k),B(k)],gates=l,ok=Z(m))