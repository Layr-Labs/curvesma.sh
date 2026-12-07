_D='s24_4096';_C=False;_B='lll_ir';_A='s20_rows';j=min;AB=b'\x00\x00';d='seed0';c='s16';b='little';a='boot_s16.b85';A0=bytearray;U='n';V=_C;n=set;X=dict;N=zip;T=enumerate;H='rec';O=None;L=int;K=list;I=abs;G=.0;F=1.;E=max;D=round;C=len;B=sum;A=range;import base64 as e,json,lzma,math as J,random;from math import log2;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;f=20261123;W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]];R={}
def ctx(u=O,full=V):
	C=full;u=M.U_BN254 if u is O else u
	if u in R and not C:return R[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;E=36*u**4+36*u**3+18*u**2+6*u+1;B,H=M._pmul_h,M._pinv_h;U=M.W_COEFFS;J=H([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in T(U)],A)
	def F(x,y):return[(B+C)%A for(B,C)in N(B(x[0],y[0],A),B(B(x[1],y[1],A),J,A))],[(B+C)%A for(B,C)in N(B(x[0],y[1],A),B(x[1],y[0],A))]
	def V(x):C=H([(B-C)%A for(B,C)in N(B(x[0],x[0],A),B(B(x[1],x[1],A),J,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def G(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=F(A,A)
			if B=='1':A=F(A,x)
		return A
	L=[1,0,0,0,0,0],[0]*6;W=lambda:G(F(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),V(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//E);D=(K(P[0]),K(P[1]))if u==M.U_BN254 and not C else W();assert D!=L and G(D,E)==L
	if C and u==M.U_BN254:assert D==(K(P[0]),K(P[1]))
	Y=M.build_exact_int_geom(M.load_data()['t4_geom'])[0];from fractions import Fraction as Z;Q=Z(0xa8ccdee3ccdbd36d*I(u),M.U_BN254);S=X(u=u,p=A,r=E,pw=G,gg=D,G6=Y,i3=pow(3,-1,A),ref=6*log2(A)+6*log2(I(u)),wa=Q.numerator,wb=Q.denominator)
	if not C:R[u]=S
	return S
def k(c,j):return lattice_e(c,random.Random(f+j).randrange(1,c['r']))
def lattice_e(c,e):
	C=c['p'];G,K=M._pmul_h,M._pinv_h;L=M.ZK_NUM;H=c['pw'](c['gg'],e);I=G(H[1],K(H[0],C),C);E=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for J in A(6):
		N=G(I,[A*c['i3']%C for A in L[J]],C);D=[1 if A==J else 0 for A in A(6)]
		for O in A(6):F=B(W[O][A]*N[A]for A in A(6))%C;D.append(F-C if F>C//2 else F)
		E.append(D)
	DESC.bareiss_lll_12d(E,c['G6'],c['wa'],c['wb'],V,11,40,(9,10))
	for D in E:assert M._pmul_h(I,Y(D[:6],C),C)==Y(D[6:],C)
	return E
def Y(v,p):return[B(v[A]*M.ZK_NUM[A][C]for A in A(6))*pow(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in N(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):D,J,C=M.ZK_NUM,M.W_COEFFS,M._mh_int;E=[B(v[A]*D[A][C]for A in A(6))for C in A(6)];F=[B(v[6+A]*D[A][C]for A in A(6))for C in A(6)];G=C(E,E);K=C(J,G);L=C(F,F);H=I(M._norm_Kh_exact([(c['u']+1)*K[A]+2*G[A]+L[A]for A in A(6)]));assert H%9**6==0;return H//9**6
Q=[O]
def s16(N):
	if Q[0]is O:
		B=K(M._primes_upto(1<<16))
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		Q[0]=B[0]
	E=N;D=J.gcd(Q[0],E);F=1
	while D>1:
		while E%D==0:E//=D;F*=D
		D=J.gcd(D,E)
	return log2(F)
C_LLL_EB=1220000000;C_LLL_CAP=C_LLL_EB;C_LLL_WC=34800000000;K_TRY_CAP=1
import fd_bounds as _FB
def dv_wc(u_l,d_l):return _FB._dv8(u_l,d_l)
def bareiss_lll_12d_counted(B_,G6,sa_num,sa_den):
	G=B_;F=[1]+[0]*12;U=[[0]*12 for A in A(12)];A1=[[J.sumprod(B,A[:6])for B in G6]for A in G];A2=[[J.sumprod(B,A[6:])for B in G6]for A in G];n=288000
	for C in A(12):
		A3,A4,P=A1[C],A2[C],U[C]
		for Q in A(C+1):
			o,A5=G[Q],U[Q];Y=J.sumprod(A3,o[:6])*sa_num+J.sumprod(A4,o[6:])*sa_den
			for B in A(Q):p=F[B+1]*Y-P[B]*A5[B];d=E(1,(I(p).bit_length()+63)//64);V=E(1,(F[B].bit_length()+63)//64);n+=_FB._lv8(V)+dv_wc(d,V);Y=p//F[B]
			if Q<C:P[Q]=Y
			else:F[C+1]=Y
	q=E(1,(F[12].bit_length()+63)//64);H=E(n,6188*q*q)
	for(A6,A7)in((11,40),(9,10)):
		B=1
		while B<12:
			H+=20;D=U[B];R=G[B]
			for C in A(B-1,-1,-1):
				N=D[C]
				if not N:continue
				M=F[C+1];V=E(1,(M.bit_length()+63)//64);H+=8*V+28
				if N>0:
					if N<<1>M:S=((N<<1)+M)//(M<<1)
					else:continue
				elif-N<<1>M:S=-(((-N<<1)+M)//(M<<1))
				else:continue
				d=E(1,(I(N).bit_length()+64)//64);A8=E(1,(M.bit_length()+64)//64);r=I(S).bit_length();e=E(1,(r+63)//64);Z=G[C];a=U[C];s=E(I(A)for A in Z).bit_length();A9=E(1,(s+63)//64);H+=dv_wc(d,A8)+(109 if r<=127 and s<=127 else 60*e*A9+240)
				for Q in A(C):H+=5*e*E(1,(I(a[Q]).bit_length()+63)//64)+12
				H+=5*e*V+12
				if S==1:
					R[:]=K(map(L.__sub__,R,Z))
					if C:D[:C]=K(map(L.__sub__,D[:C],a[:C]))
				elif S==-1:
					R[:]=K(map(L.__add__,R,Z))
					if C:D[:C]=K(map(L.__add__,D[:C],a[:C]))
				else:
					R[:]=[R[A]-S*Z[A]for A in A(12)]
					if C:D[:C]=[D[A]-S*a[A]for A in A(C)]
				D[C]=N-S*M
			W,b,c,T=F[B],F[B-1],F[B+1],D[B-1];t=W.bit_length();u=b.bit_length();v=c.bit_length();AA=I(T).bit_length();O=E(1,(t+63)//64);f=E(1,(u+63)//64);g=E(1,(v+63)//64);X=E(1,(AA+63)//64);H+=_FB._lv8(E(O,f,g,X))+20*(O+f+g+X)+40
			if A7*(b*c+T*T)<A6*W*W:
				G[B-1],G[B]=R,G[B-1];w=U[B-1]
				if B>1:w[:B-1],D[:B-1]=D[:B-1],w[:B-1]
				x=E(u,t,v)
				for C in A(B+1,12):P=U[C];h,i=P[B-1],P[B];y=h*T+i*b;z=h*c-i*T;j=I(h).bit_length();k=I(i).bit_length();l=E(1,(j+63)//64);m=E(1,(k+63)//64);H+=116 if x<=64 and E(j,k)<=191 else 207 if x<=128 and E(j,k)<=191 else _FB._sw8(E(l,m),E(O,f,g,X));P[B-1]=y//W;P[B]=z//W
				A0=b*c+T*T;H+=dv_wc(E(1,(A0.bit_length()+63)//64),O)+22*O+35;F[B]=A0//W;B=B-1 if B>1 else 1
			else:B+=1
	return G,H
bareiss_lll_12d_capped=bareiss_lll_12d_counted
def lattice_e_counted(c,e):
	C=c['p'];F,L=M._pmul_h,M._pinv_h;N=M.ZK_NUM;G=c['pw'](c['gg'],e);H=F(G[1],L(G[0],C),C);I=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for J in A(6):
		O=F(H,[A*c['i3']%C for A in N[J]],C);D=[1 if A==J else 0 for A in A(6)]
		for P in A(6):E=B(W[P][A]*O[A]for A in A(6))%C;D.append(E-C if E>C//2 else E)
		I.append(D)
	K,Q=bareiss_lll_12d_counted(I,c['G6'],c['wa'],c['wb'])
	for D in K:assert M._pmul_h(H,Y(D[:6],C),C)==Y(D[6:],C)
	return K,Q
lattice_e_capped=lattice_e_counted;_LIVE_B0={}
def sample_with_ir(j,u=O):
	B=ctx(u);G=random.Random(f+j).randrange(1,B['r']);H,F=lattice_e_counted(B,G);A=H[0]
	if u is O:_LIVE_B0[j]=A
	if E(I(A)for A in A[:6]).bit_length()<128 and E(I(A)for A in A[6:]).bit_length()<160:
		C=ng(B,A)
		if C and M.is_ideal_primitive_oh(A[:6],A[6:]):return[1,1,[0],[D(100*(log2(C)-B['ref']))],[0,0],[D(100*s16(C))]],F
	return[0,0,[],[],[0,0],[]],F
def sample(j,u=O):return sample_with_ir(j,u)[0]
def lll_eb_replay_audit(js):
	N=load();A=N[_B];F=C(A);I=B(A)/F;O=B((A-I)**2 for A in A)/(F-1);T=J.sqrt(O);P=1e-09;Q=J.log(2./P);U=J.sqrt(2.*O*Q/F)+7.*C_LLL_WC*Q/(3.*(F-1));R=I+U;V=[];L=[];M=[]
	for G in js:
		W,S=sample_with_ir(G);V.append(S)
		if W!=N[H][G]:L.append(G)
		if S!=A[G]:M.append(G)
	return X(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=.0,replayed=K(js),rec_mismatches=L,ir_mismatches=M,n_iid=F,wc_bound=C_LLL_WC,univ_wc_ir=34745179143,mean_ir=D(I,1),std_ir=D(T,1),max_ir=E(A),min_ir=j(A),delta=P,iid_surrogate_eb_envelope_1e9=D(R,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=all(A<=C_LLL_WC for A in A),ok=not L and not M and C_LLL_WC>=34745179143 and R<=C_LLL_EB and all(A<=C_LLL_WC for A in A))
lll_cap_replay_audit=lll_eb_replay_audit
def g(g):
	s16(1);A=J.gcd(Q[0],g)
	while A>1:
		while g%A==0:g//=A
		A=J.gcd(A,g)
	return g
def gate_norm_bits():
	from fractions import Fraction as D;F=[[D(A,3)for A in A]for A in M.ZK_NUM]
	def H(a,b):
		B=[D(0)]*11
		for F in A(6):
			for C in A(6):B[F+C]+=a[F]*b[C]
		for E in A(10,5,-1):
			G=B[E]
			if G:
				for C in A(6):B[E-6+C]-=G*M.H_COEFFS[C]
				B[E]=D(0)
		return B[:6]
	G=lambda q:[L(B(W[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];C=[[G(H(F[B],F[A]))for A in A(6)]for B in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));N=J.sqrt(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));O=G([D(A)for A in M.W_COEFFS]);P=E(B(I(B(O[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(log2(N)+log2(((M.U_BN254+1)*P+2.)*2.**256+2.**320)+log2(K))
def h(name,raw):
	N='ir0';V,f,E=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');D=json.loads(V);C=D[U];O=E[:C];G=B(O)
	if name==a:
		P=E[C:C+2*G];F=0;Q=[]
		for I in O:Q.append([L.from_bytes(P[2*(F+A):2*(F+A)+2],b)+D['v0']for A in A(I)]);F+=I
		K={c:Q}
		if N in D:W=E[C+2*G:C+2*G+4*C];K[_B]=[L.from_bytes(W[4*A:4*A+4],b)+D[N]for A in A(C)]
		if _A in D:K[_A]=D[_A]
		if _D in D:J=C+2*G+(4*C if N in D else 0);K[_D]=list(E[J:J+C]),[L.from_bytes(E[J+C+2*A:J+C+2*A+2],b)for A in A(C)],[L.from_bytes(E[J+3*C+2*A:J+3*C+2*A+2],b)for A in A(C)]
		return K
	X=E[C:2*C];Y=E[2*C:3*C];Z=E[3*C:3*C+G];P=E[3*C+G:3*C+3*G];F=0;R=[]
	for M in A(C):
		I=O[M];S=0;T=[]
		for e in Z[F:F+I]:S+=e;T.append(S)
		R.append([X[M]+D['a0'],Y[M]+D['a1'],T,[L.from_bytes(P[2*(F+A):2*(F+A)+2],b)+D['v0']for A in A(I)],D['xy'][M]]);F+=I
	return{d:D[d],U:C,H:R}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:
		A=Z('boot_dp.b85');B=Z(a);E=B[c];assert C(E)==C(A[H])==A[U]
		for(D,F)in N(A[H],E):assert C(F)==C(D[2])==C(D[3]);D.append(F)
		if _B in B:A[_B]=B[_B]
		if _A in B:A[_A]=B[_A]
		if _D in B:A[_D]=B[_D]
		S[0]=A
	return S[0]
def replay(js,full=V):
	if full:ctx(full=True)
	B=load();A=[A for A in js if sample(A)!=B[H][A]];return X(replayed=K(js),mismatches=A,generator_recomputed=full,ok=not A)
def alpha16(S=O):S=S or load();P=[B(A[5])/1e2 for A in S[H]];F=[C(A[5])for A in S[H]];A=C(P);K=B(P)/B(F);T=B(F)/A;U=J.sqrt(B((A-K*B)**2 for(A,B)in N(P,F))/(A-1)/A)/T;Q=B(log2(A)/(A-1)for A in M._primes_upto(1<<16));Z=.08;I=[[2.**(Z*A/1e2)for A in A[5]]for A in S[H]];L=B(F);R=B(map(B,I))/L;V=[(B(A)**2-B(A*A for A in A))/R**2 for A in I];W=[C(A)*(C(A)-1)for A in I];O=B(W);Y=B(V)/O if O else G;a=J.sqrt(B((A-Y*B)**2 for(A,B)in N(V,W))/(A-1)/A)/(O/A)if O else G;b=((L*R)**2-B(B(A)**2 for A in I))/R**2/(L*L-B(C(A)**2 for A in I));c=B(A[4][0]for A in S[H]);d=B(C(A[5])*(C(A[5])-1)//2 for A in S[H]);return X(kept_pairs=d,kept_pairs_sharing_a_prime_above_2_16=c,max_shared_rough_bits=E(A[4][1]for A in S[H]),kept=B(F),lattices=A,mean_kept=D(T,3),mean_s16=D(K,4),se_lattice=D(U,4),e_uniform=D(Q,4),alpha_emp=D(Q-K,4),alpha_emp_plus_3se=D(Q-K+3*U,4),pair_moment_k008_within_lattice=D(Y,4),pair_moment_k008_within_se=D(a,4),pair_moment_k008_between_lattices=D(b,4))
def _brent(n,lim=15000):
	if n%2==0:return 2
	for F in(1,3,5,7):
		B=2;C=D=G=1;H=0
		while C==1 and H<lim:
			M=B
			for N in A(D):B=(B*B+F)%n
			K=0
			while K<D and C==1 and H<lim:
				E=B;L=j(128,D-K)
				for N in A(L):B=(B*B+F)%n;G=G*I(M-B)%n
				C=J.gcd(G,n);K+=L;H+=L
			D<<=1
		if C==n:
			while 1:
				E=(E*E+F)%n;C=J.gcd(I(M-E),n)
				if C>1:break
		if 1<C<n:return C
	return 0
def _fs(n,mp):
	D=[];B=[n]
	while B:
		A=B.pop()
		if A<=1:continue
		if M._isp(A):
			if A>mp:return _C,()
			D.append(A);continue
		C=_brent(A,30000 if A<=mp else 15000)
		if C<=1 or C==A:return _C,()
		B.append(C);B.append(A//C)
	return True,D
_SC=O
def matched_3g_accept_audit(u_val=-3,n_lat=300):
	T=n_lat;U=u_val;global _SC;import functools as AL,fd_bounds as t;from math import floor as AM,ceil as u,sqrt;H,N,e,V,f,g,P=(10.5,31.1,96,22,96,0,58.3)if U==-3 else(14.,41.5,96,22,96,0,77.8);h=(N-H)/f;v=(DESC.BOOT_KM1,D(DESC.BOOT_TAU15/134e1*P,2)),(DESC.BOOT_KM,D(DESC.BOOT_TAU2/134e1*P,2));Q=tuple((H+A*h,B)for(A,B)in v);AN,AO=t.df_sg(H,N,e,V,f,g,P,v);AP,AQ=t.df_sg(H,N,e,V,f,g,P,())
	@AL.lru_cache(O)
	def w(m,fg=1):
		O,B=(AN,AO)if fg else(AP,AQ);I=G
		for(D,J)in O.items():
			P=j(C(J)-1,AM((m-D*B-D*H)/B))+1
			for K in A(E(0,P)):
				L=J[K]
				if L:N=m-D*H-K*B+DESC.BOOT_ALPHA_G;I+=L*(M.rho(N/H)if N>0 else F)
		return I
	if _SC is O:
		W=1<<17;Y=A0(b'\x01')*(W+1);Y[:2]=AB
		for K in A(2,L(W**.5)+1):
			if Y[K]:Y[K*K::K]=b'\x00'*((W-K*K)//K+1)
		x=[A for A in A(2,W+1)if Y[A]];_SC=[]
		for y in A(0,C(x),256):
			z=x[y:y+256];A1=1
			for K in z:A1*=K
			_SC.append((A1,z))
	i=ctx(U);AR=H+g*h;AS=H+e*h;A2,AT,AU,A3,A4=2.**AR,2.**H,2.**AS,2.**N,2.**P;Z=[(2.**A,2.**B)for(A,B)in Q];A5=random.Random(20261206+U);a=[];k=[];A6=[];A7=[];l=[];A8=[];A9=0;b=[0,0,0];c=[0,0,0];m=0;n=0;o=0;p=0;sm_=[0,0]
	for _ in A(T):
		AV=lattice_e(i,A5.randrange(1,i['r']));d=[];R=AV[0]
		if E(I(A)for A in R[:6]).bit_length()<128 and E(I(A)for A in R[6:]).bit_length()<160:
			AA=ng(i,R)
			if AA and M.is_ideal_primitive_oh(R[:6],R[6:]):d.append(AA)
		A9+=C(d)
		def AC(nums,is_c=0):
			F=is_c;nonlocal m,n,o,p;N=1
			for D in nums:N*=D
			O=[]
			for(d,e)in _SC:
				P=J.gcd(N,d)
				if P>1:O+=[A for A in e if P%A==0]
			R=S=0;T=U=G
			for D in nums:
				W=log2(D);T+=w(u(W),1);U+=w(u(W),0);E=H=D;M=[]
				for B in O:
					while H%B==0:
						H//=B;M.append(B)
						if B<=A2:E//=B
				if E>A4:
					if u_val==-3 and(H<=1 or _fs(H,L(A3))[0]):sm_[F]+=1
					continue
				(c if F else b)[0]+=1
				if H>1:
					f,g=_fs(H,L(A3))
					if not f:continue
					M.extend(g)
				if u_val==-3:sm_[F]+=1
				E=D;I=[D]*C(Q);K=X=0;Y=0
				for B in M:
					if B<=A2:E//=B
					for a in A(C(Q)):
						if B<=Z[a][0]:I[a]//=B
					if B>A3:Y=1
					elif B>AU:X+=1
					elif B>AT:K+=1
				if I[0]<=Z[0][1]:
					(c if F else b)[1]+=1
					if I[1]<=Z[1][1]:(c if F else b)[2]+=1
				if not Y and E<=A4 and K<=V and X<=1:
					S+=1
					if all(I[A]<=Z[A][1]for A in A(C(Q))):
						R+=1
						if F:p+=1;n+=K<=2
						else:o+=1;m+=K<=2
			return R,T,S,U
		AW,AX,AY,AZ=AC(d,0);Aa,_,Ab,_=AC([A5.randrange(E(2,L(A*.99)),L(A*1.01)+2)for A in d],1);a.append(AW);k.append(AX);A6.append(AY);A7.append(AZ);l.append(Aa);A8.append(Ab)
	S,q,AD,AE,r,AF=B(a),B(k),B(A6),B(A7),B(l),B(A8);AG=S/E(1e-30,q);Ac=random.Random(42);AH=[[Ac.randrange(T)for A in A(T)]for B in A(2000)];AI=sorted(B(a[A]for A in A)/E(1e-30,B(k[A]for A in A))for A in AH);AJ=sorted(B(a[A]for A in A)/E(1,B(l[A]for A in A))for A in AH);AK,Ad=AI[50],AI[1949];Ae,Af=AJ[50],AJ[1949];s=F/DESC.BA;return X(u=U,sampling='zero_abort_1cand_B0_only_iid_uniform_e',bootstrap='paired_lattice_ratio_resample_o3_m3_and_o3_c3',lattices=T,kept=A9,LB=H,L_top=N,cap_A=V,ratio_Ltop_LB=D(N/H,3),n_gates=1+C(Q),use_3g_obs=S,use_3g_ctrl=r,use_3g_mod=D(q,2),use_3g_obs_vs_mod=D(AG,4),use_3g_obs_vs_ctrl=D(S/E(1,r),4),use_3g_paired_boot_ci95=[D(AK,4),D(Ad,4)],use_3g_paired_ctrl_ci95=[D(Ae,4),D(Af,4)],min_ratio_req=D(s,4),use_1g_obs=AD,use_1g_ctrl=AF,use_1g_mod=D(AE,2),ret_3g_vs_1g_obs=D(S/E(1,AD),4),ret_3g_vs_1g_ctrl=D(r/E(1,AF),4),ret_3g_vs_1g_mod=D(q/E(1e-30,AE),4),gate_surv_obs_vs_ctrl=[D(b[A]/E(1,c[A]),3)for A in A(3)],cap_A2_ret_obs_vs_ctrl=[D(m/E(1,o),3),D(n/E(1,p),3)],cond_3g_given_sm=(X(sm_obs=sm_[0],sm_ctrl=sm_[1],p_obs=D(S/E(1,sm_[0]),4),p_ctrl=D(r/E(1,sm_[1]),4),ratio=D((S/E(1,sm_[0]))/E(1e-9,r/E(1,sm_[1])),4))if U==-3 else O),scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(S>=10 and AG>=s and AK>=s))
def prod_df_sg_bridge_audit(n_mc=4000):
	J=n_mc;import fd_bounds as i;from math import floor as k,log,factorial as l,sqrt;H,K,N,S,U=59.,175.,22,96,134e1;Y=(DESC.BOOT_KM1,DESC.BOOT_TAU15),(DESC.BOOT_KM,DESC.BOOT_TAU2);L={}
	for V in(96,192):Z=V//96;m,Q=i.df_sg(H,K,S*Z,N,V,0,U,tuple((A*Z,B)for(A,B)in Y));L[V]={A:B(I*(M.rho((A-B*H-G*Q+DESC.BOOT_ALPHA_G)/H)if A-B*H-G*Q+DESC.BOOT_ALPHA_G>0 else F)for(B,D)in m.items()for(G,I)in T(D[:E(0,j(C(D)-1,k((A-B*Q-B*H)/Q))+1)])if I)for A in(1800,1850,1900)}
	O=X(params=X(LB=H,L_top=K,cap_A=N,r_mid=S,tau1=U,n_gates=3,zero_count_cap=True,boot_alpha_g=DESC.BOOT_ALPHA_G),df96_over_df192={str(A):D(L[96][A]/L[192][A],5)for A in(1800,1850,1900)});a=all(L[96][A]<L[192][A]for A in(1800,1850,1900))
	if J>0:
		n=log(K/H);y=H+S*(K-H)/96.;o=H;p=[(H+A*(K-H)/96.,B)for(A,B)in Y];q=[n**A/l(A)for A in A(N+1)];r=K/H;s=random.Random(20261206);b={A:G for A in(1800,1850,1900)};c={A:G for A in(1800,1850,1900)};d={A:G for A in(1800,1850,1900)}
		for z in A(J):
			t=[H*r**s.random()for A in A(N)]
			for e in A(N+1):
				W=t[:e]
				if B(A for A in W if A>o)>U:continue
				u=all(B(A for A in W if A>C)<=A for(C,A)in p);v=B(W);w=q[e]
				for I in(1800,1850,1900):
					f=I-v+DESC.BOOT_ALPHA_G;R=w*(M.rho(f/H)if f>0 else F);d[I]+=R
					if u:b[I]+=R;c[I]+=R*R
		g={}
		for I in(1800,1850,1900):P=b[I]/J;x=sqrt(E(G,c[I]/J-P*P)/J);h=P/L[96][I];g[str(I)]=X(cont_over_df96=D(h,3),se_rel=D(x/P,4),cont_3g_over_1g=D(P/(d[I]/J),4));a&=h>=1.65
		O['cont_mc']=g;O['n_mc']=J
	O['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';O['ok']=bool(a);return O
def prod_s24_4096_audit(js=(0,1)):
	x=load();a,y,z=x[_D];l=ctx();d=[];g=1<<24;e=A0(b'\x01')*(g+1);e[:2]=AB
	for F in A(2,L(g**.5)+1):
		if e[F]:e[F*F::F]=b'\x00'*((g-F*F)//F+1)
	A1=[]
	for P in js:
		Y=_LIVE_B0.get(P)
		if Y is O:Y=lattice_e(l,random.Random(f+P).randrange(1,l['r']))[0]
		h=1 if E(I(A)for A in Y[:6]).bit_length()<128 and E(I(A)for A in Y[6:]).bit_length()<160 and M.is_ideal_primitive_oh(Y[:6],Y[6:])else 0;A1.append((P,h,ng(l,Y)if h else 0))
	for(P,h,A2)in A1:
		if not h:
			if a[P]!=0:d.append(P)
			continue
		if A2.bit_length()-1680!=a[P]:d.append(P);continue
		A3=A4=G;m=A2
		for F in A(2,g+1):
			if e[F]and m%F==0:
				n=0
				while m%F==0:m//=F;n+=1
				if F>1<<20:A4+=n*log2(F)
				elif F>1<<16:A3+=n*log2(F)
		if I(D(10*A3)-y[P])>1 or I(D(10*A4)-z[P])>1:d.append(P)
	Z=[]
	for P in A(C(a)):
		if a[P]==0:continue
		Z.append((a[P]+1680,x[H][P][5][0]/1e2,y[P]/1e1,z[P]/1e1))
	b=C(Z);AJ=random.Random(20261207);AK=[(2,1<<16),(1<<16,1<<20),(1<<20,1<<24)];i=[[G]*b for A in A(3)]
	for(A5,(AL,AM))in T(AK):
		o={}
		for F in A(AL+(1 if A5 else 0),AM+1):
			if e[F]:j=L(log2(F)*4);o[j]=o.get(j,G)+1./(F-1)
		for(j,A6)in o.items():
			AN=(j+.5)/4.;p=J.exp(-A6)
			for AO in A(b):
				A7=AJ.random()
				if A7>p:
					A8=p;A9=p;k=0
					while A7>A8 and k<12:k+=1;A9*=A6/k;A8+=A9
					i[A5][AO]+=k*AN
	c=[A[0]for A in Z];S=[A[1]for A in Z];U=[A[2]for A in Z];V=[A[3]for A in Z];AA,AC,AD=i[0],i[1],i[2]
	def W(a_):A=a_;E=B(A)/C(A);return[D(E,4),D(J.sqrt(B((A-E)**2 for A in A)/(C(A)-1)/C(A)),4)]
	def Q(a_,b_):A,F=B(a_)/C(a_),B(b_)/C(b_);G=J.sqrt(B((B-A)**2 for B in a_));H=J.sqrt(B((A-F)**2 for A in b_));return D(B((B-A)*(C-F)for(B,C)in N(a_,b_))/E(1e-30,G*H),4)
	q=[A+B+C for(A,B,C)in N(S,U,V)];r=[A+B+C for(A,B,C)in N(AA,AC,AD)];AP={str(A):X(u1=D(A/24.,2),prod=B(1 for B in q if B>=A),rand=B(1 for B in r if B>=A),ratio=D(B(1 for B in q if B>=A)/E(1,B(1 for B in r if B>=A)),3))for A in(24,48,72,84,96,108)};AQ=sorted(Z,key=lambda x:x[0]);AE=[]
	for s in A(4):R=AQ[s*b//4:(s+1)*b//4];AE.append(X(q=s+1,n=C(R),bl_range=[R[0][0],R[-1][0]],s16=D(B(A[1]for A in R)/C(R),3),s16_20=D(B(A[2]for A in R)/C(R),3),s20_24=D(B(A[3]for A in R)/C(R),3),joint_p=D(B(1 for A in R if A[1]>=16 and A[2]+A[3]>=20)/C(R),4)))
	AF,t,u,AG=W(S),W(U),W(V),W(q);AH,v,w,AI=W(AA),W(AC),W(AD),W(r);AR=not d and b==4028 and t[0]>=.85*v[0]and u[0]>=.85*w[0]and I(Q(c,S))<=.06 and I(Q(c,U))<=.06 and I(Q(c,V))<=.06 and I(Q(S,U))<=.06 and I(Q(S,V))<=.06 and I(Q(U,V))<=.06;return X(replayed=K(js),mismatches=d,n_lattices=C(a),n_primitive_B0=b,s16_prod=AF,s16_rand=AH,s16_20_prod=t,s16_20_rand=v,s20_24_prod=u,s20_24_rand=w,s24_tot_prod=AG,s24_tot_rand=AI,ratios=X(s16=D(AF[0]/AH[0],4),s16_20=D(t[0]/v[0],4),s20_24=D(u[0]/w[0],4),s24_tot=D(AG[0]/AI[0],4)),corrs=X(bl_s16=Q(c,S),bl_s20=Q(c,U),bl_s24=Q(c,V),s16_s20=Q(S,U),s16_s24=Q(S,V),s20_s24=Q(U,V)),u1_gate1_tails=AP,lll_norm_quartiles=AE,cond_s16_s24={str(x):X(n_b0=C(y),n_rnd=C(z),mean_ratio=D((B(y)/C(y))/E(1e-9,B(z)/C(z)),4),p16_ratio=D((B(1 for v in y if v>=16)/C(y))/E(1e-9,B(1 for v in z if v>=16)/C(z)),4))for x in(0,16,24,32,40,48)for y,z in[([A[2]+A[3]for A in Z if A[1]>=x],[AC[A]+AD[A]for A in A(b)if AA[A]>=x])]},ok=bool(AR))
