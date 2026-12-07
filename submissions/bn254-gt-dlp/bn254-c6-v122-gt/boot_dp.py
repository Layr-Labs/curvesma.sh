_H='u55_rare';_G=True;_F='p59_64';_E='ir_step';_D='s24_4096';_C=False;_B='lll_ir';_A='s20_rows';j=min;AB=b'\x00\x00';d='seed0';c='s16';b='little';a='boot_s16.b85';A0=bytearray;U='n';V=_C;n=set;X=dict;N=zip;T=enumerate;H='rec';O=None;L=int;K=list;I=abs;G=.0;F=1.;E=max;D=round;C=len;B=sum;A=range;import base64 as e,json,lzma,math as J,random;from math import log2;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;f=20261123;W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]];R={}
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
C_LLL_EB=820000000;C_LLL_CAP=C_LLL_EB;C_LLL_WC=31200000000;K_TRY_CAP=1;import fd_bounds as _FB
def dv_wc(u_l,d_l):return _FB._dv8(u_l,d_l)
def exdv_wc(u_l,d_l):return _FB._exdv8(u_l,d_l)
def bareiss_lll_12d_counted(B_,G6,sa_num,sa_den):
	G=B_;F=[1]+[0]*12;T=[[0]*12 for A in A(12)];x=[[J.sumprod(B,A[:6])for B in G6]for A in G];y=[[J.sumprod(B,A[6:])for B in G6]for A in G];l=288000
	for C in A(12):
		z,A0,O=x[C],y[C],T[C]
		for P in A(C+1):
			m,A1=G[P],T[P];X=J.sumprod(z,m[:6])*sa_num+J.sumprod(A0,m[6:])*sa_den
			for B in A(P):n=F[B+1]*X-O[B]*A1[B];c=E(1,(I(n).bit_length()+63)//64);V=E(1,(F[B].bit_length()+63)//64);l+=_FB._lv8(V)+exdv_wc(c,V);X=n//F[B]
			if P<C:O[P]=X
			else:F[C+1]=X
	o=E(1,(F[12].bit_length()+63)//64);H=E(l,6188*o*o)
	for(A2,A3)in((11,40),(9,10)):
		B=1
		while B<12:
			H+=20;D=T[B];Q=G[B]
			for C in A(B-1,-1,-1):
				N=D[C]
				if not N:continue
				M=F[C+1];V=E(1,(M.bit_length()+63)//64);H+=8*V+28
				if N>0:
					if N<<1>M:R=((N<<1)+M)//(M<<1)
					else:continue
				elif-N<<1>M:R=-(((-N<<1)+M)//(M<<1))
				else:continue
				c=E(1,(I(N).bit_length()+64)//64);A4=E(1,(M.bit_length()+64)//64);p=I(R).bit_length();d=E(1,(p+63)//64);Y=G[C];Z=T[C];q=E(I(A)for A in Y).bit_length();A5=E(1,(q+63)//64);H+=dv_wc(c,A4)+(109 if p<=127 and q<=127 else 60*d*A5+240)
				for P in A(C):H+=5*d*E(1,(I(Z[P]).bit_length()+63)//64)+12
				H+=5*d*V+12
				if R==1:
					Q[:]=K(map(L.__sub__,Q,Y))
					if C:D[:C]=K(map(L.__sub__,D[:C],Z[:C]))
				elif R==-1:
					Q[:]=K(map(L.__add__,Q,Y))
					if C:D[:C]=K(map(L.__add__,D[:C],Z[:C]))
				else:
					Q[:]=[Q[A]-R*Y[A]for A in A(12)]
					if C:D[:C]=[D[A]-R*Z[A]for A in A(C)]
				D[C]=N-R*M
			U,a,b,S=F[B],F[B-1],F[B+1],D[B-1];r=U.bit_length();s=a.bit_length();t=b.bit_length();A6=I(S).bit_length();W=E(1,(r+63)//64);e=E(1,(s+63)//64);f=E(1,(t+63)//64);g=E(1,(A6+63)//64);H+=_FB._lv8(E(W,e,f,g))+20*(W+e+f+g)+40
			if A3*(a*b+S*S)<A2*U*U:
				G[B-1],G[B]=Q,G[B-1];u=T[B-1]
				if B>1:u[:B-1],D[:B-1]=D[:B-1],u[:B-1]
				v=E(s,r,t)
				for C in A(B+1,12):O=T[C];h,i=O[B-1],O[B];A7=h*S+i*a;A8=h*b-i*S;j=I(h).bit_length();k=I(i).bit_length();A9=E(1,(j+63)//64);AA=E(1,(k+63)//64);H+=116 if v<=64 and E(j,k)<=191 else 207 if v<=128 and E(j,k)<=191 else _FB._sw8(E(A9,AA),E(W,e,f,g));O[B-1]=A7//U;O[B]=A8//U
				w=a*b+S*S;H+=exdv_wc(E(1,(w.bit_length()+63)//64),W)+22*W+35;F[B]=w//U;B=B-1 if B>1 else 1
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
def lll_eb_replay_audit(js=(0,1,8192)):
	I=load();A=I[_B];G=C(A);O=I.get(_E,1);L=B(A)/G;P=B((A-L)**2 for A in A)/(G-1);U=J.sqrt(P);Q=1e-09;R=J.log(2./Q);V=J.sqrt(2.*P*R/G)+7.*C_LLL_WC*R/(3.*(G-1));S=L+V;W=[];M=[];N=[]
	for F in js:
		Y,T=sample_with_ir(F);W.append(T)
		if F<C(I[H])and Y!=I[H][F]:M.append(F)
		if not 0<=A[F]-T<O:N.append(F)
	return X(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=.0,replayed=K(js),rec_mismatches=M,ir_mismatches=N,ir_quant_step=O,n_iid=G,wc_bound=C_LLL_WC,univ_wc_ir=31174551370,mean_ir_ub=D(L,1),std_ir_ub=D(U,1),max_ir_ub=E(A),min_ir_ub=j(A),delta=Q,iid_surrogate_eb_envelope_1e9=D(S,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=all(A<=C_LLL_WC for A in A),ok=not M and not N and C_LLL_WC>=31174551370 and S<=C_LLL_EB and all(A<=C_LLL_WC for A in A))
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
	T='p59_n';O='ir0';f,l,E=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');D=json.loads(f);C=D[U];P=E[:C];F=B(P)
	if name==a:
		Q=E[C:C+2*F];I=0;V=[]
		for K in P:V.append([L.from_bytes(Q[2*(I+A):2*(I+A)+2],b)+D['v0']for A in A(K)]);I+=K
		J={c:V}
		if O in D:
			R=D.get('irs',0);W=D.get('irn',C)
			if R:S=E[C+2*F:C+2*F+W];J[_B]=[D[O]+R*A for A in S];J[_E]=R;M=W
			else:S=E[C+2*F:C+2*F+4*C];J[_B]=[L.from_bytes(S[4*A:4*A+4],b)+D[O]for A in A(C)];J[_E]=1;M=4*C
		else:M=0
		if _A in D:J[_A]=D[_A]
		if _D in D:G=C+2*F+M;J[_D]=list(E[G:G+C]),[L.from_bytes(E[G+C+2*A:G+C+2*A+2],b)for A in A(C)],[L.from_bytes(E[G+3*C+2*A:G+3*C+2*A+2],b)for A in A(C)];G+=5*C
		else:G=C+2*F+M
		if T in D:g,X=D[T],D['p59_nb'];J[_F]=[[L.from_bytes(E[G+(6*B+A)*X:G+(6*B+A+1)*X],b,signed=_G)for A in A(6)]for B in A(g)],D['p59_w'],D.get('p88_w',{}),D.get('p88_c',{})
		if _H in D:J[_H]=D[_H]
		return J
	h=E[C:2*C];i=E[2*C:3*C];j=E[3*C:3*C+F];Q=E[3*C+F:3*C+3*F];I=0;Y=[]
	for N in A(C):
		K=P[N];Z=0;e=[]
		for k in j[I:I+K]:Z+=k;e.append(Z)
		Y.append([h[N]+D['a0'],i[N]+D['a1'],e,[L.from_bytes(Q[2*(I+A):2*(I+A)+2],b)+D['v0']for A in A(K)],D['xy'][N]]);I+=K
	return{d:D[d],U:C,H:Y}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:
		B=Z('boot_dp.b85');A=Z(a);E=A[c];assert C(E)==C(B[H])==B[U]
		for(D,F)in N(B[H],E):assert C(F)==C(D[2])==C(D[3]);D.append(F)
		if _B in A:B[_B]=A[_B];B[_E]=A.get(_E,1)
		if _A in A:B[_A]=A[_A]
		if _D in A:B[_D]=A[_D]
		if _F in A:B[_F]=A[_F]
		if _H in A:B[_H]=A[_H]
		S[0]=B
	return S[0]
def replay(js,full=V):
	if full:ctx(full=_G)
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
	return _G,D
_SC=O
def matched_3g_accept_audit(u_val=-3,n_lat=300):
	g=u_val;W=n_lat;R=g;global _SC;import functools as AN,fd_bounds as w;from math import floor as AO,ceil as x,sqrt;H,Q,h,Y,i,k,S=(10.5,31.1,96,22,96,0,58.3)if R==-3 else(14.,41.5,96,22,96,0,77.8);l=(Q-H)/i;y=(DESC.BOOT_KM1,D(DESC.BOOT_TAU15/134e1*S,2)),(DESC.BOOT_KM,D(DESC.BOOT_TAU2/134e1*S,2));T=tuple((H+A*l,B)for(A,B)in y);AP,AQ=w.df_sg(H,Q,h,Y,i,k,S,y);AR,AS=w.df_sg(H,Q,h,Y,i,k,S,())
	@AN.lru_cache(O)
	def z(m,fg=1):
		O,B=(AP,AQ)if fg else(AR,AS);I=G
		for(D,J)in O.items():
			P=j(C(J)-1,AO((m-D*B-D*H)/B))+1
			for K in A(E(0,P)):
				L=J[K]
				if L:N=m-D*H-K*B+DESC.BOOT_ALPHA_G;I+=L*(M.rho(N/H)if N>0 else F)
		return I
	if _SC is O:
		Z=1<<14;a=A0(b'\x01')*(Z+1);a[:2]=AB
		for K in A(2,L(Z**.5)+1):
			if a[K]:a[K*K::K]=b'\x00'*((Z-K*K)//K+1)
		A1=[A for A in A(2,Z+1)if a[A]];_SC=[]
		for A2 in A(0,C(A1),256):
			A3=A1[A2:A2+256];A4=1
			for K in A3:A4*=K
			_SC.append((A4,A3))
	m=ctx(R);AT=H+k*l;AU=H+h*l;A5,AV,AW,n,A6=2.**AT,2.**H,2.**AU,2.**Q,2.**S;b=[(2.**A,2.**B)for(A,B)in T];A7=random.Random(20261206+R);c=[];o=[];A8=[];A9=[];p=[];AA=[];AC=0;d=[0,0,0];e=[0,0,0];q=0;r=0;s=0;t=0;N=[0,0]
	for _ in A(W):
		AX=lattice_e(m,A7.randrange(1,m['r']));f=[];U=AX[0]
		if E(I(A)for A in U[:6]).bit_length()<128 and E(I(A)for A in U[6:]).bit_length()<160:
			AD=ng(m,U)
			if AD and M.is_ideal_primitive_oh(U[:6],U[6:]):f.append(AD)
		AC+=C(f)
		def AE(nums,is_c=0):
			D=is_c;nonlocal q,r,s,t;O=1
			for E in nums:O*=E
			P=[]
			for(c,f)in _SC:
				Q=J.gcd(O,c)
				if Q>1:P+=[A for A in f if Q%A==0]
			R=S=0;U=V=G
			for E in nums:
				W=log2(E);U+=z(x(W),1);V+=z(x(W),0);H=F=E;M=[]
				for B in P:
					while F%B==0:
						F//=B;M.append(B)
						if B<=A5:H//=B
				if H>A6:
					if g==-3 and(F<=1 or _fs(F,L(n))[0]):N[D]+=1
					continue
				(e if D else d)[0]+=1
				if F>1:
					h,i=_fs(F,L(n))
					if not h:continue
					M.extend(i)
				if g==-3:N[D]+=1
				H=E;I=[E]*C(T);K=X=0;Z=0
				for B in M:
					if B<=A5:H//=B
					for a in A(C(T)):
						if B<=b[a][0]:I[a]//=B
					if B>n:Z=1
					elif B>AW:X+=1
					elif B>AV:K+=1
				if I[0]<=b[0][1]:
					(e if D else d)[1]+=1
					if I[1]<=b[1][1]:(e if D else d)[2]+=1
				if not Z and H<=A6 and K<=Y and X<=1:
					S+=1
					if all(I[A]<=b[A][1]for A in A(C(T))):
						R+=1
						if D:t+=1;r+=K<=2
						else:s+=1;q+=K<=2
			return R,U,S,V
		AY,AZ,Aa,Ab=AE(f,0);Ac,_,Ad,_=AE([A7.randrange(E(2,L(A*.99)),L(A*1.01)+2)for A in f],1);c.append(AY);o.append(AZ);A8.append(Aa);A9.append(Ab);p.append(Ac);AA.append(Ad)
	P,u,AF,AG,V,AH=B(c),B(o),B(A8),B(A9),B(p),B(AA);AI=P/E(1e-30,u);Ae=random.Random(42);AJ=[[Ae.randrange(W)for A in A(W)]for B in A(2000)];AK=sorted(B(c[A]for A in A)/E(1e-30,B(o[A]for A in A))for A in AJ);AL=sorted(B(c[A]for A in A)/E(1,B(p[A]for A in A))for A in AJ);AM,Af=AK[50],AK[1949];Ag,Ah=AL[50],AL[1949];v=F/DESC.BA;return X(u=R,sampling='zero_abort_1cand_B0_only_iid_uniform_e',bootstrap='paired_lattice_ratio_resample_o3_m3_and_o3_c3',lattices=W,kept=AC,LB=H,L_top=Q,cap_A=Y,ratio_Ltop_LB=D(Q/H,3),n_gates=1+C(T),use_3g_obs=P,use_3g_ctrl=V,use_3g_mod=D(u,2),use_3g_obs_vs_mod=D(AI,4),use_3g_obs_vs_ctrl=D(P/E(1,V),4),use_3g_paired_boot_ci95=[D(AM,4),D(Af,4)],use_3g_paired_ctrl_ci95=[D(Ag,4),D(Ah,4)],min_ratio_req=D(v,4),use_1g_obs=AF,use_1g_ctrl=AH,use_1g_mod=D(AG,2),ret_3g_vs_1g_obs=D(P/E(1,AF),4),ret_3g_vs_1g_ctrl=D(V/E(1,AH),4),ret_3g_vs_1g_mod=D(u/E(1e-30,AG),4),gate_surv_obs_vs_ctrl=[D(d[A]/E(1,e[A]),3)for A in A(3)],cap_A2_ret_obs_vs_ctrl=[D(q/E(1,s),3),D(r/E(1,t),3)],cond_3g_given_sm=X(sm_obs=N[0],sm_ctrl=N[1],p_obs=D(P/E(1,N[0]),4),p_ctrl=D(V/E(1,N[1]),4),ratio=D(P/E(1,N[0])/E(1e-09,V/E(1,N[1])),4))if R==-3 else O,scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(P>=8 and AI>=v and AM>=v))
def prod_df_sg_bridge_audit(n_mc=4000):
	J=n_mc;import fd_bounds as i;from math import floor as k,log,factorial as l,sqrt;H,K,N,S,U=59.,175.,22,96,134e1;Y=(DESC.BOOT_KM1,DESC.BOOT_TAU15),(DESC.BOOT_KM,DESC.BOOT_TAU2);L={}
	for V in(96,192):Z=V//96;m,Q=i.df_sg(H,K,S*Z,N,V,0,U,tuple((A*Z,B)for(A,B)in Y));L[V]={A:B(I*(M.rho((A-B*H-G*Q+DESC.BOOT_ALPHA_G)/H)if A-B*H-G*Q+DESC.BOOT_ALPHA_G>0 else F)for(B,D)in m.items()for(G,I)in T(D[:E(0,j(C(D)-1,k((A-B*Q-B*H)/Q))+1)])if I)for A in(1800,1850,1900)}
	O=X(params=X(LB=H,L_top=K,cap_A=N,r_mid=S,tau1=U,n_gates=3,zero_count_cap=_G,boot_alpha_g=DESC.BOOT_ALPHA_G),df96_over_df192={str(A):D(L[96][A]/L[192][A],5)for A in(1800,1850,1900)});a=all(L[96][A]<L[192][A]for A in(1800,1850,1900))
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
	import itertools as AK;y=load();a,z,A1=y[_D];j=ctx();c=[];d=1<<24;e=A0(b'\x01')*(d+1);e[:2]=AB
	for F in A(2,L(d**.5)+1):
		if e[F]:e[F*F::F]=b'\x00'*((d-F*F)//F+1)
	A2=K(AK.compress(A(d+1),e));A3=[]
	for P in js:
		Y=_LIVE_B0.get(P)
		if Y is O:Y=lattice_e(j,random.Random(f+P).randrange(1,j['r']))[0]
		g=1 if E(I(A)for A in Y[:6]).bit_length()<128 and E(I(A)for A in Y[6:]).bit_length()<160 and M.is_ideal_primitive_oh(Y[:6],Y[6:])else 0;A3.append((P,g,ng(j,Y)if g else 0))
	for(P,g,A4)in A3:
		if not g:
			if a[P]!=0:c.append(P)
			continue
		if A4.bit_length()-1680!=a[P]:c.append(P);continue
		A5=A6=G;k=A4
		for F in A2:
			if k%F==0:
				l=0
				while k%F==0:k//=F;l+=1
				if F>1<<20:A6+=l*log2(F)
				elif F>1<<16:A5+=l*log2(F)
		if I(D(10*A5)-z[P])>1 or I(D(10*A6)-A1[P])>1:c.append(P)
	S=[]
	for P in A(C(a)):
		if a[P]==0:continue
		S.append((a[P]+1680,y[H][P][5][0]/1e2,z[P]/1e1,A1[P]/1e1))
	Z=C(S);AL=random.Random(20261207);AS=[(2,1<<16),(1<<16,1<<20),(1<<20,1<<24)];h=[[G]*Z for A in A(3)];m=[{},{},{}]
	for F in A2:A7=0 if F<=1<<16 else 1 if F<=1<<20 else 2;A8=L(log2(F)*4);m[A7][A8]=m[A7].get(A8,G)+1./(F-1)
	for A9 in A(3):
		for(AM,AA)in m[A9].items():
			AN=(AM+.5)/4.;n=J.exp(-AA)
			for AO in A(Z):
				AC=AL.random()
				if AC>n:
					AD=n;AE=n;i=0
					while AC>AD and i<12:i+=1;AE*=AA/i;AD+=AE
					h[A9][AO]+=i*AN
	b=[A[0]for A in S];T=[A[1]for A in S];U=[A[2]for A in S];V=[A[3]for A in S];o,p,q=h[0],h[1],h[2]
	def W(a_):A=a_;E=B(A)/C(A);return[D(E,4),D(J.sqrt(B((A-E)**2 for A in A)/(C(A)-1)/C(A)),4)]
	def Q(a_,b_):A,F=B(a_)/C(a_),B(b_)/C(b_);G=J.sqrt(B((B-A)**2 for B in a_));H=J.sqrt(B((A-F)**2 for A in b_));return D(B((B-A)*(C-F)for(B,C)in N(a_,b_))/E(1e-30,G*H),4)
	r=[A+B+C for(A,B,C)in N(T,U,V)];s=[A+B+C for(A,B,C)in N(o,p,q)];AP={str(A):X(u1=D(A/24.,2),prod=B(1 for B in r if B>=A),rand=B(1 for B in s if B>=A),ratio=D(B(1 for B in r if B>=A)/E(1,B(1 for B in s if B>=A)),3))for A in(24,48,72,84,96,108)};AQ=sorted(S,key=lambda x:x[0]);AF=[]
	for t in A(4):R=AQ[t*Z//4:(t+1)*Z//4];AF.append(X(q=t+1,n=C(R),bl_range=[R[0][0],R[-1][0]],s16=D(B(A[1]for A in R)/C(R),3),s16_20=D(B(A[2]for A in R)/C(R),3),s20_24=D(B(A[3]for A in R)/C(R),3),joint_p=D(B(1 for A in R if A[1]>=16 and A[2]+A[3]>=20)/C(R),4)))
	AG,u,v,AH=W(T),W(U),W(V),W(r);AI,w,x,AJ=W(o),W(p),W(q),W(s);AR=not c and Z==4028 and u[0]>=.85*w[0]and v[0]>=.85*x[0]and I(Q(b,T))<=.06 and I(Q(b,U))<=.06 and I(Q(b,V))<=.06 and I(Q(T,U))<=.06 and I(Q(T,V))<=.06 and I(Q(U,V))<=.06;return X(replayed=K(js),mismatches=c,n_lattices=C(a),n_primitive_B0=Z,s16_prod=AG,s16_rand=AI,s16_20_prod=u,s16_20_rand=w,s20_24_prod=v,s20_24_rand=x,s24_tot_prod=AH,s24_tot_rand=AJ,ratios=X(s16=D(AG[0]/AI[0],4),s16_20=D(u[0]/w[0],4),s20_24=D(v[0]/x[0],4),s24_tot=D(AH[0]/AJ[0],4)),corrs=X(bl_s16=Q(b,T),bl_s20=Q(b,U),bl_s24=Q(b,V),s16_s20=Q(T,U),s16_s24=Q(T,V),s20_s24=Q(U,V)),u1_gate1_tails=AP,lll_norm_quartiles=AF,cond_s16_s24={str(H):X(n_b0=C(F),n_rnd=C(G),mean_ratio=D(B(F)/C(F)/E(1e-09,B(G)/C(G)),4),p16_ratio=D(B(1 for A in F if A>=16)/C(F)/E(1e-09,B(1 for A in G if A>=16)/C(G)),4))for H in(0,16,24,32,40,48)for(F,G)in[([A[2]+A[3]for A in S if A[1]>=H],[p[A]+q[A]for A in A(Z)if o[A]>=H])]},ok=bool(AR))
def _pock_prime(p,qs):
	if p<1<<64:return M._isp(p)
	if not qs or pow(2,p-1,p)!=1:return _C
	B=1
	for A in qs:
		if A>=1<<64 or not M._isp(A)or(p-1)%A!=0 or J.gcd(pow(2,(p-1)//A,p)-1,p)!=1:return _C
		B*=A
	return B*B>p
def prod_p59_p88_80_witness_audit():
	h=load();i,q,r,A6=h[_F];s,A7,A8=h[_D];S=ctx();F=S['p'];Q=M._pmul_h;t=M._pinv_h;A9=M.ZK_NUM;AA=S['i3'];AB=t([-((M.U_BN254+1)*B+(2 if A==0 else 0))%F for(A,B)in T(M.W_COEFFS)],F)
	def u(p,q):return[(A+B)%F for(A,B)in N(Q(p[0],q[0],F),Q(Q(p[1],q[1],F),AB,F))],[(A+B)%F for(A,B)in N(Q(p[0],q[1],F),Q(p[1],q[0],F))]
	Z=[S['gg']]
	for _ in A(254):Z.append(u(Z[-1],Z[-1]))
	R=0;O=0;U=[];V=[];Y=[];a=[];b=[];c=[];j=G;k=G;l=0
	for K in A(C(i)):
		m=random.Random(f+K).randrange(1,S['r']);d=[1,0,0,0,0,0],[0]*6;v=0
		while m:
			if m&1:d=u(d,Z[v])
			m>>=1;v+=1
		AC=Q(d[1],t(d[0],F),F);e=i[K];AD=[B(e[A]*A9[A][C]for A in A(6))*AA%F for C in A(6)];AE=Q(AC,AD,F);n=[w-F if(w:=B(W[C][A]*AE[A]for A in A(6))%F)>F//2 else w for C in A(6)];x=e+n
		if K in _LIVE_B0 and x!=_LIVE_B0[K]:R+=1
		AF=E(I(A)for A in e).bit_length()<128 and E(I(A)for A in n).bit_length()<160 and M.is_ideal_primitive_oh(e,n)
		if not AF:
			if s[K]!=0 or q[K]or str(K)in r:R+=1
			continue
		y=ng(S,x)
		if y.bit_length()-1680!=s[K]:R+=1;continue
		O+=1;g=y;z=G
		for L in q[K]:
			if g%L!=0 or not M._isp(L)or not 1<<24<L<=1<<59:R+=1
			else:
				g//=L;P=log2(L);z+=P;j=E(j,P)
				if P<=36:U.append(P)
				elif P<=48:V.append(P)
				else:Y.append(P)
		for L in r.get(str(K),()):
			if g%L!=0 or not 1<<59<L<=1<<88 or not _pock_prime(L,A6.get(str(L),())):R+=1
			else:
				g//=L;P=log2(L);a.append(D(P,2));k=E(k,P)
				if L>=1<<64:l+=1
		b.append(h[H][K][5][0]/1e2+A7[K]/1e1+A8[K]/1e1);c.append(z)
	A0,A1,A2=J.log(36/24)*O,J.log(48/36)*O,J.log(59/48)*O;o=J.log(59/24)*O;p=C(U)+C(V)+C(Y);A3=B(U)+B(V)+B(Y);A4,A5=B(b)/O,B(c)/O;AG=D(B((A-A4)*(B-A5)for(A,B)in N(b,c))/E(1e-30,J.sqrt(B((A-A4)**2 for A in b)*B((A-A5)**2 for A in c))),4);return X(n_lattices=C(i),n_primitive_B0=O,errs=R,verified_primes_p59=p,mertens_expected_cnt=D(o,2),cnt_ratio_lb=D(p/o,4),verified_bits_p59=D(A3,1),mertens_expected_bits=D(35.*O,1),bits_ratio_lb=D(A3/(35.*O),4),max_p59_bits=D(j,2),bands=X(b24_36=[C(U),D(A0,2),D(C(U)/A0,3)],b36_48=[C(V),D(A1,2),D(C(V)/A1,3)],b48_59=[C(Y),D(A2,2),D(C(Y)/A2,3)]),gate2_p59_88_verified=C(a),gate2_pocklington_gt64=l,gate2_prime_bits=sorted(a),max_gate2_bits=D(k,2),corr_s24_s24_59=AG,scope='one_sided_self_certifying_divisor_lower_bound_on_real_1711b_B0_norms_across_Gate1_2p59_and_Gate2_2p88_with_deterministic_Pocklington_proofs_above_2p64',ok=bool(R==0 and O==76 and p/o>=.95 and C(a)>=7 and l==3))
def _sm64(st):A=st+0x9e3779b97f4a7c15&0xffffffffffffffff;A=(A^A>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;A=(A^A>>27)*0x94d049bb133111eb&0xffffffffffffffff;return A^A>>31
def rare_tail_u55_audit(n_live=150):
	A3='n_total';c=n_live;import fd_bounds as A4;P=load()[_H];Q=ctx(P['u']);d=Q['r'];O=P['m_ref'];R=0;Z,q,r=O*(134e1/1711.),O*(11e2/1711.),O*(DESC.BOOT_TAU2/1711.);e=K(M._primes_upto(1<<16));A5=[A for A in e if A<=95];V=[(A,O/A,O/A*(59./175.),O/A*(88./175.),O/A*(131.5/175.))for A in(4.2,4.5,4.8)];a=[0,0,0]
	for(W,A6)in P['wits_3g']:
		Y=_sm64(202612070000+W)%(d-1)+1;H=lattice_e(Q,Y)[0]
		if not(E(I(A)for A in H[:6]).bit_length()<128 and E(I(A)for A in H[6:]).bit_length()<160 and M.is_ideal_primitive_oh(H[:6],H[6:])):R+=1;continue
		S=ng(Q,H);N=S;b=[]
		for B in e:
			while N%B==0:N//=B;b.append(B)
		for B in A6:
			if B<=1<<16 or N%B!=0 or not M._isp(B):R+=1
			else:
				while N%B==0:N//=B;b.append(B)
		if N!=1:R+=1;continue
		for(s,(A7,f,U,t,u))in T(V):
			if any(log2(A)>f for A in b):continue
			g=S;h=S;i=S
			for B in b:
				k=log2(B)
				if k<=U:g//=B
				if k<=t:h//=B
				if k<=u:i//=B
			if(g<=1 or log2(g)<=Z)and(h<=1 or log2(h)<=q)and(i<=1 or log2(i)<=r):a[s]+=1
	l=0
	for W in P['r4_idxs']:
		Y=_sm64(202612070000+W)%(d-1)+1;H=lattice_e(Q,Y)[0]
		if not(E(I(A)for A in H[:6]).bit_length()<128 and E(I(A)for A in H[6:]).bit_length()<160 and M.is_ideal_primitive_oh(H[:6],H[6:])):R+=1;continue
		N=ng(Q,H)
		for B in A5:
			while N%B==0:N//=B
		if N<=1 or log2(N)<=Z:l+=1
		else:R+=1
	A8=random.Random(20261207);v=0;w=0;m=0;A9=L(2.**V[0][2]);AA=J.prod(A for A in e if A<=A9)
	for W in A(c):
		Y=_sm64(202612070000+W)%(d-1)+1;H=lattice_e(Q,Y)[0]
		if not(E(I(A)for A in H[:6]).bit_length()<128 and E(I(A)for A in H[6:]).bit_length()<160 and M.is_ideal_primitive_oh(H[:6],H[6:])):continue
		m+=1;S=ng(Q,H);x=S.bit_length();AB=1<<x-1|A8.getrandbits(x-1)
		for(AC,AD)in((0,S),(1,AB)):
			N=AD;B=J.gcd(AA,N)
			while B>1:
				while N%B==0:N//=B
				B=J.gcd(B,N)
			if N<=1 or log2(N)<=Z:
				if AC==0:v+=1
				else:w+=1
	n=[]
	for(s,(A7,f,U,t,u))in T(V):
		AE=(DESC.BOOT_KM1,D(q,2)),(DESC.BOOT_KM,D(r,2));AF,o=A4.df_sg(U,f,96,22,96,0,Z,AE);y=G
		for(p,z)in AF.items():
			AG=j(C(z)-1,J.floor((O-p*o-p*U)/o))+1
			for A0 in A(E(0,AG)):
				A1=z[A0]
				if A1:A2=O-p*U-A0*o+DESC.BOOT_ALPHA_G;y+=A1*(M.rho(A2/U)if A2>0 else F)
		n.append(D(y*P[A3],2))
	return X(u=P['u'],m_ref=O,n_campaign=P[A3],errs=R,rungs=[X(u_sm=V[A][0],m_over_LB=D(O/V[A][2],2),verified_3g=a[A],df_sg_exp_3g=n[A],obs_over_mod=D(a[A]/n[A],3))for A in A(3)],m_over_LB_29_g1_verified=l,live_unbiased_n=c,live_prim=m,live_r0_obs_g1=v,live_r0_ctrl_g1=w,scope='live_self_certifying_replay_of_rare_tail_u55_3g_witnesses_at_P_1e-5_and_m_over_LB_29_plus_live_unbiased_two_sided_control',ok=bool(R==0 and a==[25,10,5]and l==6 and m>=L(.9*c)))