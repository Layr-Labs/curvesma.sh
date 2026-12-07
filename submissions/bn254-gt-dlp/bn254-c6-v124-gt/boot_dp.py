_P='ball64';_O='sylv512';_N=.0;_M='little';_L=None;_K='r';_J=_N;_I=1.;_H='amgm512';_G=True;_F='p59_64';_E='ir_step';_D='s24_4096';_C=False;_B='lll_ir';_A='s20_rows';j=min;AB=b'\x00\x00';d='seed0';c='s16';b=_M;a='boot_s16.b85';A0=bytearray;U='n';V=_C;n=set;X=dict;N=zip;T=enumerate;H='rec';O=_L;L=int;K=list;I=abs;G=_J;F=_I;E=max;D=round;C=len;B=sum;A=range;import base64 as e,functools as _FT,json,lzma,math as J,random;from math import log2;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;f=20261123;W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]];R={}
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
def k(c,j):return lattice_e(c,random.Random(f+j).randrange(1,c[_K]))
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
C_LLL_EB=820000000;C_LLL_CAP=C_LLL_EB;C_LLL_WC=31200000000;K_TRY_CAP=1;import fd_bounds as _FB;_LIVE_B0={}
def sample(j,u=O):
	B=ctx(u);G=random.Random(f+j).randrange(1,B[_K]);A=lattice_e(B,G)[0]
	if u is O:_LIVE_B0[j]=A
	if E(I(A)for A in A[:6]).bit_length()<128 and E(I(A)for A in A[6:]).bit_length()<160:
		C=ng(B,A)
		if C and M.is_ideal_primitive_oh(A[:6],A[6:]):return[1,1,[0],[D(100*(log2(C)-B['ref']))],[0,0],[D(100*s16(C))]]
	return[0,0,[],[],[0,0],[]]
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
	Z='ball64_off';e='sylv512_off';f='p59_n';Q='ir0';n,y,E=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');D=json.loads(n);C=D[U];R=E[:C];F=B(R)
	if name==a:
		S=E[C:C+2*F];J=0;g=[]
		for K in R:g.append([L.from_bytes(S[2*(J+A):2*(J+A)+2],b)+D['v0']for A in A(K)]);J+=K
		G={c:g}
		if Q in D:
			T=D.get('irs',0);h=D.get('irn',C)
			if T:V=E[C+2*F:C+2*F+h];G[_B]=[D[Q]+T*A for A in V];G[_E]=T;O=h
			else:V=E[C+2*F:C+2*F+4*C];G[_B]=[L.from_bytes(V[4*A:4*A+4],b)+D[Q]for A in A(C)];G[_E]=1;O=4*C
		else:O=0
		if _A in D:G[_A]=D[_A]
		if _D in D:I=C+2*F+O;G[_D]=list(E[I:I+C]),[L.from_bytes(E[I+C+2*A:I+C+2*A+2],b)for A in A(C)],[L.from_bytes(E[I+3*C+2*A:I+3*C+2*A+2],b)for A in A(C)];I+=5*C
		else:I=C+2*F+O
		if f in D:o,i=D[f],D['p59_nb'];G[_F]=[[L.from_bytes(E[I+(6*B+A)*i:I+(6*B+A+1)*i],b,signed=_G)for A in A(6)]for B in A(o)],D['p59_w'],D.get('p88_w',{}),D.get('p88_c',{})
		if e in D:W=D[e];X=D['sylv512_n'];G[_O]=[16800+L.from_bytes(E[W+2*A:W+2*A+2],b)for A in A(X)],[17900+E[W+2*X+A]for A in A(X)]
		if Z in D:
			p=D[Z];q=D['ball64_n'];N=D['ball64_k'];j=[];r=4+4*N
			for Y in A(q):M=p+Y*r;s=L.from_bytes(E[M:M+4],b);t=[16500+L.from_bytes(E[M+4+2*A:M+6+2*A],b)for A in A(N)];u=[L.from_bytes(E[M+4+2*N+2*A:M+6+2*N+2*A],b)for A in A(N)];j.append((s,t,u))
			G[_P]=j
		return G
	v=E[C:2*C];Y=E[2*C:3*C];w=E[3*C:3*C+F];S=E[3*C+F:3*C+3*F];J=0;k=[]
	for P in A(C):
		K=R[P];l=0;m=[]
		for x in w[J:J+K]:l+=x;m.append(l)
		k.append([v[P]+D['a0'],Y[P]+D['a1'],m,[L.from_bytes(S[2*(J+A):2*(J+A)+2],b)+D['v0']for A in A(K)],D['xy'][P]]);J+=K
	return{d:D[d],U:C,H:k}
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
		if _O in A:B[_O]=A[_O]
		if _P in A:B[_P]=A[_P]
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
def prod_s24_4096_audit(js=(0,1)):
	import itertools as AK;y=load();a,z,A1=y[_D];j=ctx();c=[];d=1<<24;e=A0(b'\x01')*(d+1);e[:2]=AB
	for F in A(2,L(d**.5)+1):
		if e[F]:e[F*F::F]=b'\x00'*((d-F*F)//F+1)
	A2=K(AK.compress(A(d+1),e));A3=[]
	for P in js:
		Y=_LIVE_B0.get(P)
		if Y is O:Y=lattice_e(j,random.Random(f+P).randrange(1,j[_K]))[0]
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
	for F in A2:A7=0 if F<=1<<16 else 1 if F<=1<<20 else 2;A8=L(log2(F)*4);m[A7][A8]=m[A7].get(A8,G)+_I/(F-1)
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
		m=random.Random(f+K).randrange(1,S[_K]);d=[1,0,0,0,0,0],[0]*6;v=0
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
@_FT.lru_cache(_L)
def _theta_b11_b12(rad):
	E=rad;F=E*E
	def C(a_,b_):B=L.from_bytes(b''.join(A.to_bytes(10,_M)for A in a_),_M);C=L.from_bytes(b''.join(A.to_bytes(10,_M)for A in b_),_M);D=(B*C).to_bytes(10*(2*F+2),_M);return[L.from_bytes(D[10*A:10*A+10],_M)for A in A(F+1)]
	D=[0]*(F+1);D[0]=1
	for I in A(1,E+1):D[I*I]=2
	J=C(D,D);G=C(J,D);K=C(G,J);H=C(G,G);return B(C(H,K)),B(C(H,H))
@_FT.lru_cache(_L)
def _df_sg_ball(xb,tb):A=j(24,J.ceil(tb/59.));return _FB.df_sg(59.,xb,48,A,48,0,tb,())
def _rho_lo_ball(u):
	if u<=_I:return _I
	A=M.rho_tab_1024();B=J.ceil(u*1024.);return A[B]if B<C(A)else _J
@_FT.lru_cache(_L)
def _p0_real(mlo,mhi,xb,tb):
	if tb<0 or mlo<=0:return _J
	L,B=_df_sg_ball(xb,tb);F=_J
	for(D,G)in L.items():
		M=j(C(G)-1,J.floor((mlo-D*B-D*59.)/B))+1
		for H in A(E(0,M)):
			I=G[H]
			if I:K=mhi-D*59.-H*B;F+=I*(_rho_lo_ball(K/59.)if K>_J else _I)
	return F
@_FT.lru_cache(_L)
def _p1_real_strict(k,xb,ab,smin):
	B=xb;G=float(k);H=float(k+1);E=float(k-smin);I=_p0_real(G,H,B,E);K=L(D(ab-B));M=(ab-B)/K
	for N in A(K):
		F=B+N*M;C=F+M
		if E>C:I+=_p0_real(G-C,H-F,B,E-C)*J.log(C/F)*.999
	return I
@_FT.lru_cache(_L)
def _ps_ball_max(mc,sm,a3):B=sm;import c6_adaptive as C;D=E(C.psurv512(A,59.,float(A-(B-a3)),512)for A in A(1500,mc+1));F=E(C.psurv512(A,59.,float(A-(B-a3)),512)for A in A(B-a3,1500));G=E(C.psurv512(A,59.,float(A-B),512)for A in A(1500,mc+1));H=E(C.psurv512(A,59.,float(A-B),512)for A in A(B,1500));return D,F,G,H
def sylvester_pd(M_,lam):
	C=[[-M_[B][A]+(lam if B==A else 0)for A in A(12)]for B in A(12)];G=1
	for B in A(12):
		D=C[B][B]
		if D<=0:return _C
		for E in A(B+1,12):
			H=C[E][B]
			for F in A(B+1,12):C[E][F]=(D*C[E][F]-H*C[B][F])//G
		G=D
	return _G
def cert_lmax_r80(B_,G6,wa,wb):
	C=[[0]*12 for A in A(12)]
	for F in A(12):
		I=[B(G6[C][A]*B_[F][A]for A in A(6))for C in A(6)];K=[B(G6[C][A]*B_[F][6+A]for A in A(6))for C in A(6)]
		for G in A(12):C[F][G]=B(I[A]*B_[G][A]for A in A(6))*wa+B(K[A]*B_[G][6+A]for A in A(6))*wb
	D=[1.]*12
	for O in A(40):H=[B(C[E][A]*D[A]for A in A(12))for E in A(12)];M=J.sqrt(B(A*A for A in H));D=[A/M for A in H]
	N=B(D[E]*B(C[E][A]*D[A]for A in A(12))for E in A(12));E=L(N*1.0005)+1
	while not sylvester_pd(C,E):E=L(E*1.005)+1
	return 6.*log2(E*64e2*1.0001/(753729.*wb))
def boot_ball_eval(env):
	for L in(-5,-1,0,1,2,7,13):assert L**6-2*L**5+L**4+2*L**3-4*L+3==(L**3-L**2+1)**2+2*(L-1)**2
	h='BM';c='Ac';B='g';A=env;N=A['U'];F=DESC.BOOT_BALL_R;G=DESC.BOOT_BALL_MCAP;K=DESC.BOOT_BALL_X;R=DESC.BOOT_BALL_A;d=DESC.BOOT_BALL_SMIN;Y=G-d;i=DESC.BOOT_BALL_A3;u,A5=_theta_b11_b12(F);assert(A5-1)//2==N[F];e=_I-3.*u/N[F];v=_p1_real_strict(G-1,K,R,d);P=J.ceil(Y/59.);k=A['BP'](B,G,K,48,P,0,DESC.ALPHA_G,float(i),59.);assert k<.001;A6=_I-(_I-.999)*(G/2e1+2.*(P+1));A7=A[_K](J.ceil(4.*G/59.),A['AA'],A['A8'],300,A['l']);A8=.9*A6*DESC.C6*A['Ab']*E(_J,_I-A7)*(_I-k);S=e*N[F]*A8*(v/DESC.BOOT_BALL_BA);A9=S/(_I+DESC.BOOT_BALL_C2*S);l=DESC.BOOT_BALL_PAMGM*A9;Z=_I/l;AA=_FB.desc_b1_6d6d_cost(F,59.,N[F],DESC.SIEVE_HIT,DESC.SCAN,DESC.ZERO,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA)[0]if DESC.DESC_B1_6D6D_ON else 2.*J.log(59./8.)*DESC.SIEVE_HIT+DESC.SCAN+DESC.ZERO+(.21875+148./(.7087*F)if DESC.BOUND_CELL_Q2_ON else 24.);w=DESC.FIX_LLL;m=N[F]*AA+A['Ep']*DESC.PAIR_SETUP+w;AB,AC,AD,AE=_ps_ball_max(G,d,i);AF=DESC.BOOT_BALL_D2*(AB+(_I-e)*AC);AG=DESC.BOOT_BALL_D2*(AD+(_I-e)*AE);x=N[F]*AF;AH=N[F]*AG;n=x*(DESC.NORMS+DESC.TDIV+A['Ax'](59.,G,E(_I,x))+DESC.IDEAL);o=AH*(A['AU'](K,Y,.999)+(P+1)*DESC.PRIME);U=m+n+o;f=P*A['Ag'](B,K)+A['Ag'](B,R);V=P*A['Ah'](B,K)+A['Ah'](B,R);g=P*A['Ai'](B,K)+A['Ai'](B,R);a=A['BG'];AI=A['C8'];AJ=A['DD'];AK=A['DE'];p=X(on=bool(A['Cz']),rows=a,w_vals=[AI[A,B]for A in a],phi_vals=[AJ[A,B]for A in a],c_vals=[AK[A,B]for A in a],params=X(LB=59.,x_ea=59.,nA=K,nB=R,kA=P,tau=float(Y)));Q,T,q=f,V,g
	if A['Cz']:y=2 if DESC.BOOT_KNAP_S4_ON else 1;z,A0,A1=[_FB.boot_gate_knapsack_sg(a,p[A],59.,59.,K,R,P,float(Y),(),sc=y)for A in('w_vals','phi_vals','c_vals')];Q=j(A[h](z[0]),f);T=j(A[h](A0[0]),V);q=j(A[h](A1[0]),g);p.update(w_cfg=z[1],phi_cfg=A0[1],c_cfg=A1[1],sc=y)
	r,s,t=A['CG'](J.ceil(4.*G/59.),A['AA'],A['A8'],B);Q+=r;f+=r;T+=s;V+=s;q+=t;g+=t;H=_I/(_I-T)if T<_I else O;AL=_I/(_I-V)if V<_I else O;I=2e4;W=A['B6'];b=A['Bz'];A2=A['Bm'];A3=112.;AM=Z*U+Q+W;AN=b+H*AM;A4=2.*AN/I;AO=S/2./(_I+DESC.BOOT_BALL_C2*(S/2.));AP=_I/(DESC.BOOT_BALL_PAMGM*AO);AQ=m+4.*(n+o);AR=S/(_I+4.*DESC.BOOT_BALL_C2*S);AS=_I/(DESC.BOOT_BALL_PAMGM*AR);return X(ok=bool(T<=.6 and H is not O and H<5. and A2<W),mode='pure_k1_boole_wald_sieve_ball_1lp_boot',nodes=C(A[c]),lb=59.,nb_r=_I,nb_alpha=.5,p0_floor=.001,base_prim=A['D5'],counted_frac=A['Ab'],two_log=log2(A4),desc_cap_log2=A3,markov_cap_fail=A4/2.**A3,two_dag=log2(2.*H*Q/I),two_boot_exp=log2(2.*(b+H*Z*U)/I),boot_split_ps_ir_log2=D(log2(A2),3),boot_split_det_charge_log2=D(log2(W),3),boot_ball_on=_G,boot_ball_R=F,boot_ball_U=N[F],boot_ball_B11=u,boot_ball_f_good=D(e,6),boot_ball_mcap=G,boot_ball_x=K,boot_ball_A=R,boot_ball_smin=d,boot_ball_tau=Y,boot_ball_a3=i,boot_ball_bp_g=k,boot_ball_d2=DESC.BOOT_BALL_D2,boot_ball_ba=DESC.BOOT_BALL_BA,boot_ball_c2=DESC.BOOT_BALL_C2,boot_ball_pamgm=DESC.BOOT_BALL_PAMGM,boot_ball_p_ref=v,boot_ball_mu_1ball=S,boot_ball_p_trial=l,boot_ball_e_trials=Z,boot_ball_c_sieve_u=D(log2(m/I),3),boot_ball_c_t1_u=D(log2(E(_I,n)/I),3),boot_ball_c_t2_u=D(log2(E(_I,o)/I),3),boot_ball_c_ball_u=D(log2(U/I),3),boot_charge=DESC.BOOT_BALL_BA,boot_two_log_if_charge16=log2(2.*(b+H*(AP*U+Q+W))/I),boot_two_log_if_survivors_x4=log2(2.*(b+H*(Z*AQ+Q+W))/I),boot_two_log_if_c2_x4=log2(2.*(b+H*(AS*U+Q+W))/I),boot_dp_lattices=A['L_dp'],boot_dp_fix_ir=w,boot_dp_W_mean_log2=log2(U),boot_2gate_on=_C,boot_3gate_on=_C,boot_sg_on=_C,boot_sg_n_gates=1,boot_2gate_mono=_G,bot_subbins_on=bool(DESC.BOT_SUBBINS_ON),bot_subbins_n=C(A['AB']['f'])+C(A['AB'][B]),bot_subbins_part_err=A['Fm'],bot_subbins_mu_min=A['CA']if DESC.BOT_SUBBINS_ON else j(A['C9'].values()),bot_subbins_p0_max=A['CB']if DESC.BOT_SUBBINS_ON else E(A['BR'].values()),boot_dp_ng_hi=G,boot_x_ea=59.,boot_root_retained_bytes_log2=D(log2(A['C3'](0,59.,_I)/8.),4),boot_root_bytes_log2=D(log2(8.*A['C3'](0,59.,_I)/8.),4),boot_prob=l,boot_miss=A['Eo'](_J,G),phi_dag_one=T,p_boot_tree=T,e_runs_per_log=H,e_trials_per_log=H*Z,c_det_one=q,w_dag_one=Q,w_dag_one_wc=f,phi_dag_one_wc=V,e_runs_per_log_wc=AL,c_det_one_wc=g,boot_knap=p,bot_jcut=A['O'],bot_r=(DESC.BOT_R,),bot_mu=A['C9'],bot_p0=A['BR'],bbw=r,bbp=s,bbc=t,p_node_abort=_J,p_repeat_loss=_J,p_descent_fail=_J,repeat_prob=_J,mu_min=j(A['mu']for A in A[c].values()),p0_max=E(A['p0']for A in A[c].values()),p0_min=j(A['p0']for A in A[c].values()))
def sieve_ball_amgm_and_mono_audit(js=(0,170,340,511)):
	H,I=load()[_O];L=C(H);G=ctx();a=G['G6'];b=G['wa'];c=G['wb'];Q=0
	for R in js:
		d=random.Random(f+R).randrange(1,G[_K]);T=lattice_e(G,d);e=J.floor(log2(ng(G,T[0]))*1e1);g=J.ceil(cert_lmax_r80(T,a,b,c)*1e1)
		if e!=H[R]or g!=I[R]:Q+=1
	O=DESC.BOOT_BALL_MCAP;h=B(1 for A in H if A>=16800);i=B(1 for A in I if A<=O*10);P=B(1 for(A,B)in N(H,I)if A>=16800 and B<=O*10);U=all(A**6-2*A**5+A**4+2*A**3-4*A+3==(A**3-A**2+1)**2+2*(A-1)**2 for A in A(-10,11));V,k=_theta_b11_b12(80);S=(k-1)//2;W=1.-3.*V/S;F=[_p1_real_strict(A,DESC.BOOT_BALL_X,DESC.BOOT_BALL_A,DESC.BOOT_BALL_SMIN)for A in A(1500,O)];Y=B(1 for A in A(C(F)-1)if F[A]<F[A+1]);Z=F.index(j(F))+1500;l=bool(Q==0 and U and L==512 and P>=510 and P/L>=DESC.BOOT_BALL_PAMGM and S==M.load_data()['descent']['cells']['80']and Y==0 and Z==O-1 and W>=.89417);return X(n_lattices=L,replayed=K(js),errs=Q,sos_totally_complex_ok=U,b0_min_bits=D(j(H)/1e1,1),sylv80_max_bits=D(E(I)/1e1,1),pass_b0_ge_1680=h,pass_sylv80_le_mcap=i,pass_both=P,p_amgm_obs=D(P/L,4),p_amgm_charged=DESC.BOOT_BALL_PAMGM,U80=S,B11_80=V,f_good_uncond=D(W,6),mono_intervals=C(F),mono_bad=Y,mono_min_k=Z,p_ref=F[-1],ok=l)
def _gen_full12d_vecs(seed,n_v,lim,r2_lo,r2_hi,split_halves=_G):
	H=random.Random(seed);E=[]
	while C(E)<n_v:
		D=[H.randint(-lim,lim)for A in A(12)];I=B(A*A for A in D)
		if r2_lo<=I<=r2_hi and(not split_halves or any(D[:6])and any(D[6:]))and J.gcd(*D)==1:
			for F in D:
				if F:
					if F<0:D=[-A for A in D]
					break
			G=tuple(D)
			if G not in E:E.append(G)
	return E
def _bprod(arr):
	B=K(arr)
	while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
	return B[0]
@_FT.lru_cache(4)
def _mk_tree(p_hi):
	D=K(M._primes_upto(p_hi));E=[A for A in D if A<=4096];J=_bprod(E)if E else 1;B=[A for A in D if A>4096];F=[]
	if B:
		G=512
		for H in A(0,C(B),G):I=B[H:H+G];F.append((_bprod(I),I))
	return J,F
def _strip_tree(vals,p_hi):
	O,K=_mk_tree(p_hi);E=[]
	for P in vals:
		B=P;F=J.gcd(O,B)
		while F>1:
			while B%F==0:B//=F
			F=J.gcd(F,B)
		E.append(B)
	if K:
		L=1
		for B in E:L*=B
		M=[]
		for(Q,R)in K:
			B=J.gcd(L,Q)
			if B>1:
				H=[R]
				while H:
					D=H.pop()
					if C(D)<=16:
						for G in D:
							if B%G==0:M.append(G)
					else:
						I=C(D)//2
						if J.gcd(B,_bprod(D[:I]))>1:H.append(D[:I])
						if J.gcd(B,_bprod(D[I:]))>1:H.append(D[I:])
		for N in A(C(E)):
			B=E[N]
			for G in M:
				while B%G==0:B//=G
			E[N]=B
	return E
def prod_ball_pairs_audit(replay_js=(0,)):
	h=replay_js;import c6_adaptive as x;I=load()[_P];y=_gen_full12d_vecs(2026120788,32,30,900,6400,_G);Z=ctx();Q=0;a=0;i=0
	for j in h:
		z=random.Random(f+j).randrange(1,Z[_K]);A0=lattice_e(Z,z);N,R,O=I[j];S=[];k=0
		for(G,A1)in T(y):
			b=[B(A1[A]*A0[A][C]for A in A(12))for C in A(12)]
			if M.is_ideal_primitive_oh(b[:6],b[6:]):k|=1<<G
			S.append(ng(Z,b))
		if k!=N:Q+=1
		U=_strip_tree(S,1<<24)
		for G in A(32):
			A2=D(log2(S[G])*1e1);A3=D((log2(S[G])-(log2(U[G])if U[G]>1 else _N))*1e2)
			if A2!=R[G]or A3!=O[G]:Q+=1
		for H in A(32):
			for V in A(H+1,32):
				i+=1
				if J.gcd(U[H],U[V])>1:a+=1
	F=[];c=[];l=m=W=_N;n=.08
	for(N,R,O)in I:
		for d in A(32):
			if N>>d&1:F.append(O[d]/1e2);c.append(R[d]/1e1)
	Y=B(F)/C(F);A4=B((A-Y)**2 for A in F)/C(F);o=B(2.**(n*A)for A in F)/C(F)
	for(N,R,O)in I:
		P=[O[A]/1e2 for A in A(32)if N>>A&1];p=[2.**(n*A)for A in P]
		for H in A(C(P)):
			for V in A(H+1,C(P)):l+=p[H]*p[V];m+=(P[H]-Y)*(P[V]-Y);W+=1
	q=l/W/(o*o);r=m/W/A4;e=B(c)/C(c);s={};t=_G
	for g in(60,84,108,132):u=B(1 for A in F if A>=g)/C(F);v=x.psurv512(L(D(e)),24.,e-g);w=u/E(v,1e-12);s[str(g)]=X(obs=D(u,5),ps512=D(v,5),ratio=D(w,3));t&=w<DESC.BOOT_BALL_D2
	A5=bool(Q==0 and a==0 and C(I)==64 and C(F)>=1300 and q<1.5 and abs(r)<.05 and t);return X(n_balls=C(I),vecs_per_ball=32,prim_vecs=C(F),prim_pairs=L(W),replayed_balls=K(h),replayed_pairs=i,replayed_shared_gt24=a,errs=Q,m_mean=D(e,1),mean_s24=D(Y,3),corr_within=D(r,4),M2_within_b008=D(q,4),tails_vs_ps512=s,ok=A5)
def mini_sieve_ball_audit(n_balls=50):
	F=n_balls;import c6_adaptive as o;p=_gen_full12d_vecs(2026120704,256,2,6,16,_C);q={};r=_G
	def s(m,lb,xb,tb):
		B=lb
		if tb<0:return _N
		N=j(20,J.ceil(tb/B));O,D=_FB.df_sg(B,xb,32,N,32,0,tb,());G=_N
		for(F,H)in O.items():
			P=j(C(H)-1,J.floor((m-F*D-F*B)/D))+1
			for I in A(E(0,P)):
				K=H[I]
				if K:L=m-F*B-I*D;G+=K*(M.rho(L/B)if L>0 else 1.)
		return G
	def AI(m,lb,xb,ab,tb):
		C=s(m,lb,xb,tb);D=(ab-xb)/8.
		for F in A(8):
			E=xb+F*D;B=E+D
			if tb>B:C+=s(m-B,lb,xb,tb-B)*J.log(B/E)
		return C
	for(W,I)in((-3,14.5),(5,17.5)):
		Y=D(I*146./59.,2);S=D(I*175./59.,2);T=ctx(W);Z=random.Random(20261207+W);d=[]
		for t in A(5):
			e=lattice_e(T,Z.randrange(1,T[_K]))
			for f in p[:40]:
				K=[B(f[A]*e[A][C]for A in A(12))for C in A(12)]
				if M.is_ideal_primitive_oh(K[:6],K[6:]):
					G=ng(T,K)
					if G>1:d.append(log2(G))
		u=sorted(d)[C(d)//2];O=D(.425*u,1);g=D(.062*u,1);Z=random.Random(20261210+W);P=[];h=[];v=[];w=[];i=[];a=0;x=L(2.**I)+1
		for t in A(F):
			e=lattice_e(T,Z.randrange(1,T[_K]));y=set();b=[];k=[]
			for f in p:
				K=[B(f[A]*e[A][C]for A in A(12))for C in A(12)]
				if not M.is_ideal_primitive_oh(K[:6],K[6:]):continue
				G=ng(T,K)
				if G<=1 or G in y:continue
				y.add(G);b.append(G);z=G.bit_length();k.append(1<<z-1|Z.getrandbits(z-1))
			a+=C(b);AJ=_strip_tree(b,x);AK=_strip_tree(k,x);A0=A1=A2=A3=0
			for(G,Q)in N(b,AJ):
				A4=log2(G);i.append(A4);A5=A4-(log2(Q)if Q>1 else _N)
				if A5>=O-g:A2+=1
				if A5>=O:
					A3+=1;l,V=_fs(Q,L(2.**S))
					if l and B(1 for A in V if A>2.**Y)<=1 and all(A<=2.**S for A in V):A0+=1
			for(AL,Q)in N(k,AK):
				if log2(AL)-(log2(Q)if Q>1 else _N)>=O:
					l,V=_fs(Q,L(2.**S))
					if l and B(1 for A in V if A>2.**Y)<=1 and all(A<=2.**S for A in V):A1+=1
			P.append(A0);h.append(A1);v.append(A2);w.append(A3)
		A6=B(P);A7=B(A*(A-1)//2 for A in P);A8=B(1 for A in P if A>=2);H=A6/F;c=B(h)/F;AM=B(A*(A-1)for A in P)/F/(H*H)if H>0 else _N;AN=B(A*(A-1)for A in h)/F/(c*c)if c>0 else _N;AO=random.Random(42);U=[]
		for t in A(2000):A9=[P[AO.randrange(F)]for A in A(F)];m=B(A9)/F;U.append(B(A*(A-1)for A in A9)/F/(m*m)if m>0 else _N)
		U.sort();R=B(i)/C(i);AA=a/F;n=AA*AI(R,I,Y,S,R-O);AB=B(v)/a;AC=B(w)/a;AD=o.psurv512(L(D(R)),I,R-(O-g));AE=o.psurv512(L(D(R)),I,R-O);AF=B(1 for A in P if A>=1)/F;AG=H/(1.+DESC.BOOT_BALL_C2*H);AH=bool(A7>=10 and A8>=5 and U[50]>_N and U[1949]<DESC.BOOT_BALL_C2 and H>=n/DESC.BOOT_BALL_BA and AF>=AG and AB<DESC.BOOT_BALL_D2*AD and AC<DESC.BOOT_BALL_D2*AE);r&=AH;q[f"u_{W}"]=X(n_balls=F,prim_per_ball=D(AA,1),m_mean=D(R,1),LB=I,x=Y,A=S,S_min=O,A3=g,hits=A6,balls_ge2=A8,pair_events=A7,mu_obs=D(H,3),mu_mod=D(n,3),mu_ratio=D(H/E(n,1e-12),3),mu_ctrl=D(c,3),C2_obs=D(AM,3),C2_ci95=[D(U[50],3),D(U[1949],3)],C2_ctrl=D(AN,3),p_hit_obs=D(AF,3),pz_lb_c2=D(AG,3),t1_surv_ratio=D(AB/E(AD,1e-12),3),t2_surv_ratio=D(AC/E(AE,1e-12),3),ok=AH)
	return X(towers=q,ok=r)