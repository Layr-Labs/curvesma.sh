_E='t4_geom';_D='rec_svp';_C=False;_A='s20_rows';j=min;AB=b'\x00\x00';d='seed0';c='s16';b='little';a='boot_s16.b85';A0=bytearray;U='n';V=_C;n=set;X=dict;N=zip;T=enumerate;H='rec';O=None;L=int;K=list;I=abs;G=.0;F=1.;E=max;D=round;C=len;B=sum;A=range;import base64 as e,json,lzma,math as J,random;from math import log2;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;f=20261123;W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]];R={} # PUBLIC_HEX: BN254
def ctx(u=O,full=V):
	C=full;u=M._g if u is O else u
	if u in R and not C:return R[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;E=36*u**4+36*u**3+18*u**2+6*u+1;B,H=M._R,M.LG;U=M._l;J=H([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in T(U)],A)
	def F(x,y):return[(B+C)%A for(B,C)in N(B(x[0],y[0],A),B(B(x[1],y[1],A),J,A))],[(B+C)%A for(B,C)in N(B(x[0],y[1],A),B(x[1],y[0],A))]
	def V(x):C=H([(B-C)%A for(B,C)in N(B(x[0],x[0],A),B(B(x[1],x[1],A),J,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def G(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=F(A,A)
			if B=='1':A=F(A,x)
		return A
	L=[1,0,0,0,0,0],[0]*6;W=lambda:G(F(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),V(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//E);D=(K(P[0]),K(P[1]))if u==M._g and not C else W();assert D!=L and G(D,E)==L
	if C and u==M._g:assert D==(K(P[0]),K(P[1]))
	Y=M._a(M.load_data()[_E])[0];from fractions import Fraction as Z;Q=Z(0xa8ccdee3ccdbd36d*I(u),M._g);S=X(u=u,p=A,r=E,pw=G,gg=D,G6=Y,i3=pow(3,-1,A),ref=6*log2(A)+6*log2(I(u)),wa=Q.numerator,wb=Q.denominator)
	if not C:R[u]=S
	return S
def k(c,j):return Kf(c,random.Random(f+j).randrange(1,c['r']))
def Kf(c,e):
	C=c['p'];G,K=M._R,M.LG;L=M._w;H=c['pw'](c['gg'],e);I=G(H[1],K(H[0],C),C);E=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for J in A(6):
		N=G(I,[A*c['i3']%C for A in L[J]],C);D=[1 if A==J else 0 for A in A(6)]
		for O in A(6):F=B(W[O][A]*N[A]for A in A(6))%C;D.append(F-C if F>C//2 else F)
		E.append(D)
	DESC._d(E,c['G6'],c['wa'],c['wb'],V,11,40,(9,10))
	for D in E:assert M._R(I,Y(D[:6],C),C)==Y(D[6:],C)
	return E
def Y(v,p):return[B(v[A]*M._w[A][C]for A in A(6))*pow(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in N(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):D,J,C=M._w,M._l,M.LH;E=[B(v[A]*D[A][C]for A in A(6))for C in A(6)];F=[B(v[6+A]*D[A][C]for A in A(6))for C in A(6)];G=C(E,E);K=C(J,G);L=C(F,F);H=I(M.Iu([(c['u']+1)*K[A]+2*G[A]+L[A]for A in A(6)]));assert H%9**6==0;return H//9**6
Q=[O]
def s16(N):
	if Q[0]is O:
		B=K(M._j(1<<16))
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		Q[0]=B[0]
	E=N;D=J.gcd(Q[0],E);F=1
	while D>1:
		while E%D==0:E//=D;F*=D
		D=J.gcd(D,E)
	return log2(F)
_0=225000000;Ai=30010000000;Ao=2;Ap=16384,91097473.62,1103294.77,95563360,86654560;Aj=[O];Ak={}
def sample(j,u=O):
	H=ctx(u);Y=random.Random(f+j).randrange(1,H['r']);L=Kf(H,Y)
	if u is O:Ak[j]=L[0]
	Z=K(L)+[[L[B][A]+D*L[C][A]for A in A(12)]for B in A(6)for C in A(B+1,6)for D in(1,-1)];Q=n();N=[];R=[];S=[];F=[];U=0
	for(a,G)in T(Z):
		if E(I(A)for A in G[:6]).bit_length()<128 and E(I(A)for A in G[6:]).bit_length()<160:
			U+=1;B=ng(H,G)
			if B and B not in Q and M._b(G[:6],G[6:]):
				Q.add(B);N.append(a);R.append(D(100*(log2(B)-H['ref'])));S.append(D(100*s16(B)));F.append(g(B))
				if C(N)>=Ao:break
	V=0;P=0
	for W in A(C(F)):
		b=F[W]
		for c in A(W+1,C(F)):
			X=J.gcd(b,F[c])
			if X>1:V+=1;P=E(P,D(100*log2(X)))
	return[min(255,U),C(N),N,R,[V,P],S]
def Aq(M_,c_):
	a='EMB_W';b='EMB_ZK';G=M_
	if Aj[0]is O:T=M.load_data()[_E];c=1<<40;d=M._g+1;Aj[0]=tuple(tuple(L(D(A*c))for(A,B)in A)for A in T[b]),tuple(tuple(L(D(A*c))for(B,A)in A)for A in T[b]),tuple(L(D(d*A+2.))for(A,B)in T[a]),tuple(L(D(d*A))for(B,A)in T[a])
	e,f,g,h=Aj[0];U=[[B(e[D][A]*(G[C][A]>>64)for A in A(6))>>40 for D in A(3)]for C in A(12)];V=[[B(f[D][A]*(G[C][A]>>64)for A in A(6))>>40 for D in A(3)]for C in A(12)];W=[[B(e[D][A]*(G[C][6+A]>>96)for A in A(6))>>40 for D in A(3)]for C in A(12)];X=[[B(f[D][A]*(G[C][6+A]>>96)for A in A(6))>>40 for D in A(3)]for C in A(12)]
	def Z(ar,ai,br,bi):
		G=1
		for B in A(3):C,D,E,F=ar[B],ai[B],br[B],bi[B];H=C*C-D*D;I=2*C*D;M=g[B]*H-h[B]*I+(E*E-F*F<<64);N=g[B]*I+h[B]*H+(2*E*F<<64);J=M>>128;K=N>>128;L=J*J+K*K;G*=L if L else 1
		return G
	Y=[(Z(U[A],V[A],W[A],X[A]),(A,))for A in A(12)]
	for H in A(12):
		for J in A(H+1,12):
			for K in(1,-1):
				i=[U[H][A]+K*U[J][A]for A in A(3)];j=[V[H][A]+K*V[J][A]for A in A(3)];k=[W[H][A]+K*W[J][A]for A in A(3)];l=[X[H][A]+K*X[J][A]for A in A(3)];Y.append((Z(i,j,k,l),(H,K,J)))
				for N in A(J+1,12):
					for P in(1,-1):Y.append((Z([i[A]+P*U[N][A]for A in A(3)],[j[A]+P*V[N][A]for A in A(3)],[k[A]+P*W[N][A]for A in A(3)],[l[A]+P*X[N][A]for A in A(3)]),(H,K,J,P,N)))
	Y.sort();m=n();Q=[];o=[]
	for(p,F)in Y[:128]:
		R=G[F[0]][:]if C(F)==1 else[G[F[0]][A]+F[1]*G[F[2]][A]for A in A(12)]if C(F)==3 else[G[F[0]][A]+F[1]*G[F[2]][A]+F[3]*G[F[4]][A]for A in A(12)]
		if E(I(A)for A in R[:6]).bit_length()<128 and E(I(A)for A in R[6:]).bit_length()<160:
			S=ng(c_,R)
			if S and S not in m and M._b(R[:6],R[6:]):
				m.add(S);Q.append((D(100*(log2(S)-c_['ref']))+22000+49)//50*50-22000);o.append(D(100*s16(S))//100*100)
				if C(Q)>=2:break
	return[0,C(Q),[0,1][:C(Q)],Q,[0,0],o]
def Al(j_,u=O):
	D=ctx(u);L=random.Random(f+j_).randrange(1,D['r']);C=D['p'];H,N=M._R,M.LG;O=M._w;I=D['pw'](D['gg'],L);J=H(I[1],N(I[0],C),C);F=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for K in A(6):
		P=H(J,[A*D['i3']%C for A in O[K]],C);E=[1 if A==K else 0 for A in A(6)]
		for Q in A(6):G=B(W[Q][A]*P[A]for A in A(6))%C;E.append(G-C if G>C//2 else G)
		F.append(E)
	DESC._d(F,D['G6'],D['wa'],D['wb'],False,11,40,(19,20))
	for E in F:assert M._R(J,Y(E[:6],C),C)==Y(E[6:],C)
	return Aq(F,D),0
def JL(js):
	D=load();B,E,F,N,R=Ap;G=F*F;C=2e-10;I=J.log(2./C);O=E+J.sqrt(2.*G*I/B)+7.*Ai*I/(3.*(B-1));K=J.log(3./C);P=E+J.sqrt(2.*G*K/B)+3.*Ai*K/(B-1);L=[];M=[]
	for A in(0,1,2,3):
		Q,S=Al(A)
		if Q!=D[_D][A]:M.append(A)
	for A in js:
		if sample(A)!=D[H][A]:L.append(A)
	return X(mode='zero_abort_boot_w6_sf64_K2_pure_int_svp1024',delta=C,ok=not L and not M and Ai>=29998985006 and O<=_0 and P<=_0 and N<=Ai)
Ag=[O]
def Am(N_):
	if Ag[0]is O:
		B=K(M._j(1<<20))
		def D(arr):
			B=K(arr)
			while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
			return B[0]
		Ag[0]=D([A for A in B if A<=1<<16]),D([A for A in B if A>1<<16])
	def E(val,P_):
		B=val;A=J.gcd(P_,B);C=1
		while A>1:
			while B%A==0:B//=A;C*=A
			A=J.gcd(A,B)
		return log2(C)
	return E(N_,Ag[0][0]),E(N_,Ag[0][1])
def Mz(js):
	d=load();U=d[_A];L=ctx();V=[]
	for G in js:
		F=Ak.get(G)
		if F is O:e=random.Random(f+G).randrange(1,L['r']);F=Kf(L,e)[0]
		g=1 if E(I(A)for A in F[:6]).bit_length()<128 and E(I(A)for A in F[6:]).bit_length()<160 and M._b(F[:6],F[6:])else 0
		if g:W=ng(L,F);h,i=Am(W);Y=[1,W.bit_length(),D(100*h),D(100*i)]
		else:Y=[0,0,0,0]
		if Y!=U[G]:V.append(G)
	j=random.Random(20261206);P=[];Q=[];R=[];S=[];T=[]
	for(k,Z,l,m)in U:
		if not k:continue
		P.append(l/1e2);Q.append(m/1e2);T.append(j.randrange(1<<Z-1,1<<Z))
	if Ag[0]is O:Am(1)
	n,o=Ag[0]
	def a(vals,P_):
		F=[]
		for G in A(0,C(vals),1024):
			H=vals[G:G+1024];B=K(H)
			while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
			L=J.gcd(P_,B[0])
			for M in H:
				E=M;D=J.gcd(L,E);I=1
				while D>1:
					while E%D==0:E//=D;I*=D
					D=J.gcd(D,E)
				F.append(log2(I))
		return F
	R=a(T,n);S=a(T,o)
	def H(arr):A=arr;E=C(A);F=B(A)/E;return D(F,4),D(J.sqrt(B((A-F)**2 for A in A)/(E-1)/E),4)
	b=[A+B for(A,B)in N(P,Q)];c=[A+B for(A,B)in N(R,S)];p={str(A):X(prod=B(1 for B in b if B>=A),rand=B(1 for B in c if B>=A),ratio=D(B(1 for B in b if B>=A)/E(1,B(1 for B in c if B>=A)),3))for A in(15,25,35,45,55)};q,s=H(Q);r,t=H(S);u,v=H(P);w,x=H(R);return X(ok=not V and q>=.75*r and all(A['ratio']>=.95 for A in p.values()))
def g(g):
	s16(1);A=J.gcd(Q[0],g)
	while A>1:
		while g%A==0:g//=A
		A=J.gcd(A,g)
	return g
def MA():
	from fractions import Fraction as D;F=[[D(A,3)for A in A]for A in M._w]
	def H(a,b):
		B=[D(0)]*11
		for F in A(6):
			for C in A(6):B[F+C]+=a[F]*b[C]
		for E in A(10,5,-1):
			G=B[E]
			if G:
				for C in A(6):B[E-6+C]-=G*M._f[C]
				B[E]=D(0)
		return B[:6]
	G=lambda q:[L(B(W[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];C=[[G(H(F[B],F[A]))for A in A(6)]for B in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));N=J.sqrt(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));O=G([D(A)for A in M._l]);P=E(B(I(B(O[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(log2(N)+log2(((M._g+1)*P+2.)*2.**256+2.**320)+log2(K))
def h(name,raw):
	import struct as G;D=lzma.decompress(M.b94d(raw),format=lzma.FORMAT_RAW,filters=[{'id':lzma.FILTER_LZMA2}]);I,c,e=G.unpack('<4sII',D[:12]);B=12
	if I==b'BD4\x00':Q,C,E=G.unpack('<III',D[4:16]);B=16;R=D[B:B+C];F=D[B+C:B+2*C];J=D[B+2*C:B+3*C];K=D[B+3*C:B+5*C];L=D[B+5*C:B+7*C];B+=7*C;N=D[B:B+2*C];B+=2*C;O=D[B:B+2*C];B+=2*C;P=[[N[2*A]<<8|O[2*A],N[2*A+1]<<8|O[2*A+1]]for A in A(C)];S=[[F[A]+J[A]+2-R[A],2,[F[A],F[A]+J[A]+1],[(K[2*A]<<8|L[2*A])-20000,(K[2*A+1]<<8|L[2*A+1])-20000],[0,0],P[A]]for A in A(C)];T=D[B:B+E];V=D[B+E:B+2*E];W=D[B+2*E:B+3*E];X=D[B+3*E:B+4*E];B+=4*E;Y=[[1,V[A]+1650,P[A][0],W[A]<<8|X[A]]if T[A]else[0,0,0,0]for A in A(E)];Z=D[B:B+2*C];B+=2*C;a=D[B:B+2*C];b=[[0,2,[0,1],[Z[A*C+B]*50-22000 for A in A(2)],[0,0],[a[A*C+B]*100 for A in A(2)]]for B in A(C)];return{d:Q,U:C,H:S,_A:Y,_D:b}
	raise ValueError(I)
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:S[0]=Z('boot_dp.b85')
	return S[0]
def replay(js,full=V):
	if full:ctx(full=True)
	A=load();B=[B for B in js if sample(B)!=A[H][B]];C=[B for B in js if _D in A and Al(B)[0]!=A[_D][B]];return X(ok=not B and not C)
def OD(S=O):S=S or load();L=[B(A[5])/1e2 for A in S[H]];E=[C(A[5])for A in S[H]];A=C(L);P=B(L)/B(E);T=B(E)/A;Y=J.sqrt(B((A-P*B)**2 for(A,B)in N(L,E))/(A-1)/A)/T;U=B(log2(A)/(A-1)for A in M._j(1<<16));V=.08;F=[[2.**(V*A/1e2)for A in A[5]]for A in S[H]];I=B(E);O=B(map(B,F))/I;Q=[(B(A)**2-B(A*A for A in A))/O**2 for A in F];R=[C(A)*(C(A)-1)for A in F];K=B(R);W=B(Q)/K if K else G;Z=J.sqrt(B((A-W*B)**2 for(A,B)in N(Q,R))/(A-1)/A)/(K/A)if K else G;a=((I*O)**2-B(B(A)**2 for A in F))/O**2/(I*I-B(C(A)**2 for A in F));b=B(A[4][0]for A in S[H]);c=B(C(A[5])*(C(A[5])-1)//2 for A in S[H]);return X(kept=B(E),lattices=A,alpha_emp=D(U-P,4))
def MR(n,lim=15000):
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
		if M.LE(A):
			if A>mp:return _C,()
			D.append(A);continue
		C=MR(A,30000 if A<=mp else 15000)
		if C<=1 or C==A:return _C,()
		B.append(C);B.append(A//C)
	return True,D
Ah=O
def Jk(u_val=-3,n_lat=300):
	R=n_lat;S=u_val;global Ah;import functools as AE,fd_bounds as l;from math import floor as AF,ceil as m,sqrt;H,T,c,d,e,f,N=(13.,38.6,91,13,96,2,57.5)if S==-3 else(16.,47.5,91,13,96,2,74.);g=(T-H)/e;n=(DESC.JC,D(DESC.Jo/132e1*N,2)),(DESC.KF,D(DESC.Jy/132e1*N,2));P=tuple((H+A*g,B)for(A,B)in n);AG,AH=l.Nb(H,T,c,d,e,f,N,n);AI,AJ=l.Nb(H,T,c,d,e,f,N,())
	@AE.lru_cache(O)
	def o(m,fg=1):
		O,B=(AG,AH)if fg else(AI,AJ);I=G
		for(D,J)in O.items():
			P=j(C(J)-1,AF((m-D*B-D*H)/B))+1
			for K in A(E(0,P)):
				L=J[K]
				if L:N=m-D*H-K*B+DESC.Id;I+=L*(M.rho(N/H)if N>0 else F)
		return I
	if Ah is O:
		U=1<<17;V=A0(b'\x01')*(U+1);V[:2]=AB
		for K in A(2,L(U**.5)+1):
			if V[K]:V[K*K::K]=b'\x00'*((U-K*K)//K+1)
		p=[A for A in A(2,U+1)if V[A]];Ah=[]
		for q in A(0,C(p),256):
			r=p[q:q+256];s=1
			for K in r:s*=K
			Ah.append((s,r))
	h=ctx(S);AK=H+f*g;AL=H+c*g;t,AM,AN,u,v=2.**AK,2.**H,2.**AL,2.**T,2.**N;W=[(2.**A,2.**B)for(A,B)in P];w=random.Random(20261206+S);Y=[];i=[];x=[];y=[];k=[];z=[];A1=0;Z=[0,0,0];a=[0,0,0];A2=0;A3=0;A4=0;A5=0
	for _ in A(R):
		AO=Kf(h,w.randrange(1,h['r']));b=[];Q=AO[0]
		if E(I(A)for A in Q[:6]).bit_length()<128 and E(I(A)for A in Q[6:]).bit_length()<160:
			A6=ng(h,Q)
			if A6 and M._b(Q[:6],Q[6:]):b.append(A6)
		A1+=C(b)
		def A7(nums,is_c=0):
			F=is_c;nonlocal A2,A3,A4,A5;N=1
			for D in nums:N*=D
			O=[]
			for(c,e)in Ah:
				Q=J.gcd(N,c)
				if Q>1:O+=[A for A in e if Q%A==0]
			R=S=0;T=U=G
			for D in nums:
				V=log2(D);T+=o(m(V),1);U+=o(m(V),0);E=H=D;M=[]
				for B in O:
					while H%B==0:
						H//=B;M.append(B)
						if B<=t:E//=B
				if E>v:continue
				(a if F else Z)[0]+=1
				if H>1:
					f,g=_fs(H,L(u))
					if not f:continue
					M.extend(g)
				E=D;I=[D]*C(P);K=X=0;Y=0
				for B in M:
					if B<=t:E//=B
					for b in A(C(P)):
						if B<=W[b][0]:I[b]//=B
					if B>u:Y=1
					elif B>AN:X+=1
					elif B>AM:K+=1
				if I[0]<=W[0][1]:
					(a if F else Z)[1]+=1
					if I[1]<=W[1][1]:(a if F else Z)[2]+=1
				if not Y and E<=v and K<=d and X<=1:
					S+=1
					if all(I[A]<=W[A][1]for A in A(C(P))):
						R+=1
						if F:A5+=1;A3+=K<=2
						else:A4+=1;A2+=K<=2
			return R,T,S,U
		AP,AQ,AR,AS=A7(b,0);AT,_,AU,_=A7([w.randrange(E(2,L(A*.99)),L(A*1.01)+2)for A in b],1);Y.append(AP);i.append(AQ);x.append(AR);y.append(AS);k.append(AT);z.append(AU)
	A8,AV,AZ,Aa,Ab,Ac=B(Y),B(i),B(x),B(y),B(k),B(z);AW=A8/E(1e-30,AV);AX=random.Random(42);A9=[[AX.randrange(R)for A in A(R)]for B in A(2000)];AA=sorted(B(Y[A]for A in A)/E(1e-30,B(i[A]for A in A))for A in A9);AC=sorted(B(Y[A]for A in A)/E(1,B(k[A]for A in A))for A in A9);AY,Ad=AA[50],AA[1949];Ae,Af=AC[50],AC[1949];AD=F/DESC.BA;return X(u=S,lattices=R,kept=A1,LB=H,n_gates=1+C(P),gate_surv_obs_vs_ctrl=[D(Z[A]/E(1,a[A]),3)for A in A(3)],scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(A8>=10 and AW>=AD and AY>=AD))
def Ky(n_mc=4000):
	J=n_mc;import fd_bounds as k;from math import floor as l,log,factorial as m,sqrt;H,K,L,U,V=59.,175.,13,91,132e1;a=(DESC.JC,DESC.Jo),(DESC.KF,DESC.Jy);N={}
	for W in(96,192):Y=W//96;n,Q=k.Nb(H,K,U*Y,L,W,2*Y,V,tuple((A*Y,B)for(A,B)in a));N[W]={A:B(I*(M.rho((A-B*H-G*Q+DESC.Id)/H)if A-B*H-G*Q+DESC.Id>0 else F)for(B,D)in n.items()for(G,I)in T(D[:E(0,j(C(D)-1,l((A-B*Q-B*H)/Q))+1)])if I)for A in(1800,1850,1900)}
	O=X(params=X(LB=H,L_top=K,cap_A=L,r_mid=U,tau1=V,n_gates=3),df96_over_df192={str(A):D(N[96][A]/N[192][A],5)for A in(1800,1850,1900)});b=all(N[96][A]<N[192][A]for A in(1800,1850,1900))
	if J>0:
		o=log(K/H);p=H+U*(K-H)/96.;q=H+2*(K-H)/96.;r=[(H+A*(K-H)/96.,B)for(A,B)in a];s=[o**A/m(A)for A in A(L+2)];t=K/H;u=random.Random(20261206);c={A:G for A in(1800,1850,1900)};d={A:G for A in(1800,1850,1900)};e={A:G for A in(1800,1850,1900)}
		for _ in A(J):
			v=[H*t**u.random()for A in A(L+1)]
			for Z in A(L+2):
				R=v[:Z];f=B(1 for A in R if A>p)
				if f>1 or Z-f>L:continue
				if B(A for A in R if A>q)>V:continue
				w=all(B(A for A in R if A>C)<=A for(C,A)in r);x=B(R);y=s[Z]
				for I in(1800,1850,1900):
					g=I-x+DESC.Id;S=y*(M.rho(g/H)if g>0 else F);e[I]+=S
					if w:c[I]+=S;d[I]+=S*S
		h={}
		for I in(1800,1850,1900):P=c[I]/J;z=sqrt(E(G,d[I]/J-P*P)/J);i=P/N[96][I];h[str(I)]=X(cont_over_df96=D(i,3),se_rel=D(z/P,4),cont_3g_over_1g=D(P/(e[I]/J),4));b&=i>=1.75
		O['cont_mc']=h;O['n_mc']=J
	O['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';O['ok']=bool(b);return O
from pathlib import Path
def Ln(m,Bv,Fv,Lv,rv=357.34):
	import fd_bounds as N,re;O=N.AL(Path(__file__).resolve().parent/'kernels_v32.s')['tgcsr_ext32_loop'];b=not re.search('\\b[xw]18\\b','\n'.join(O));I=J=K=P=L=Q=0;R,C,S,c,T=1<<20,1<<16,1<<14,1<<18,(1<<64)-1;G=C+1024;d={R+(A<<10)+64*B+D+8*C:E>>64*C&T for A in range(4)for B in range(16)for(D,E)in((0,m[A][2*B]),(32,m[A][2*B+1]))for C in range(4)};H={A:0x5a00000000000000|A for A in range(19,31)};H[31]=c
	for(D,M)in(('z0',[]),('m1',[(0,4)]),('m8',[(A%4,4)for A in range(8)]),('s1',[(1,255)]),('s8',[((A+1)%4,(5,17,63,255)[A%4])for A in range(8)]),('mx',[(0,4),(1,5),(2,4),(3,255),(1,17),(0,4),(3,4),(2,99)])):
		B=dict(d);E=[Fv.randrange(1<<300)for A in range(32)]
		for A in range(16):
			for(e,f)in((0,E[2*A]),(32,E[2*A+1])):
				for U in range(4):B[C+64*A+e+8*U]=f>>64*U&T
			B[G+16*A]=E[2*A]>>256;B[G+16*A+8]=E[2*A+1]>>256
		for(g,(h,i))in enumerate(M):B[S+8*g]=h<<8|i
		j,B,F=N.A1(O,{0:S,1:len(M),2:C,3:R,**H},B);I+=any(j[A]!=H[A]for A in H)
		if D=='z0':J=F
		elif D=='m1':K=F
		elif D=='m8':P=F
		elif D=='s1':L=F
		elif D=='s8':Q=F
		V=[E[A]+sum(C*m[B][A]for(B,C)in M)for A in range(32)]
		for A in range(16):I+=(sum(B.get(C+64*A+8*D,0)<<64*D for D in range(4))|B[G+16*A]<<256!=V[2*A])+(sum(B.get(C+64*A+32+8*D,0)<<64*D for D in range(4))|B[G+16*A+8]<<256!=V[2*A+1])
	W,X,Y,Z,a=K/32.,L/32.,P/256.,Q/256.,rv+6.*(6.+J)/32.;k=bool(b and I==0 and J==2 and K>0 and L>0 and 4*(Bv-1)<1<<256 and Y<=W<=Lv.C_M4_TG and Z<=X<=Lv.C_SCALE_TG and a<=Lv.OP['c_tail_z6']);return k,dict(tgcsr_m4_n1_wc_ir=round(W,5),tgcsr_m4_n8_ir=round(Y,5),tgcsr_scale_n1_wc_ir=round(X,5),tgcsr_scale_n8_ir=round(Z,5),row_tail_with_tgcsr_6bkt_wc_ir=round(a,3))
_mV=zip;_mW='rec';_mS=False;_mj=sorted;_mk=enumerate;_mR='r';_mP=any;_mQ=list;_mK=dict;_mH=.0;_mG=int;_mI=max;_mD=None;_mE=len;_mC=round;_mB=range;_mA=sum;import base64 as _mT,itertools as _mX,json as _mjson,lzma as _mlzma,math as _mJ;from math import log2 as _mlog2;from pathlib import Path as _mPath;import model_bn254_v6 as _mM,descent_bn254_v6 as _mDESC,boot_dp as _mL;_mO=18,20,22;_mN=[_mD]
def _md():
	if _mN[0]is _mD:
		C=1<<_mI(_mO);F=bytearray(b'\x01')*(C+1);F[:2]=b'\x00\x00'
		for A in _mB(2,_mG(C**.5)+1):
			if F[A]:F[A*A::A]=b'\x00'*((C-A*A)//A+1)
		J=_mQ(_mX.compress(_mB(C+1),F));K=[]
		for H in _mB(0,_mE(J),256):
			L=1
			for A in J[H:H+256]:L*=A
			K.append((L,J[H:H+256]))
		_mN[0]=K
	return _mN[0]
def _mtower_ok(u):
	C=36*u**4+36*u**3+24*u**2+6*u+1;H=_mM._R
	if C<5 or _mP(C%A==0 for A in _mB(2,_mG(C**.5)+1)):return _mS
	def I(a,e):
		A=[1,0,0,0,0,0]
		for B in bin(e)[2:]:
			A=H(A,A,C)
			if B=='1':A=H(A,a,C)
		return A
	F=[0,1,0,0,0,0]
	for O in _mB(3):
		F=I(F,C);K=[(F[A]-(1 if A==1 else 0))%C for A in _mB(6)];L=[A%C for A in _mM._f];A,D=L,K
		while _mP(D):
			while D and D[-1]==0:D=D[:-1]
			if not D:break
			while _mE(A)>=_mE(D)and _mP(A):
				N=A[-1]*pow(D[-1],-1,C)%C;J=_mE(A)-_mE(D);A=[(A[B]-N*D[B-J])%C if B>=J else A[B]for B in _mB(_mE(A))]
				while A and A[-1]==0:A=A[:-1]
			A,D=D,A
		if _mE(A)>1:return _mS
	return I([-((u+1)*B+(2 if A==0 else 0))%C for(A,B)in _mk(_mM._l)],(C**6-1)//2)==[C-1,0,0,0,0,0]
def _mo(j,u,sizes=_mD):
	R=sizes;S=_mL.ctx(u);f=_mL.Kf(S,j+1);T=set();F=[]
	for K in _mL.cands(f):
		if _mI(abs(A)for A in K[:6]).bit_length()>=128 or _mI(abs(A)for A in K[6:]).bit_length()>=160:continue
		B=_mL.ng(S,K)
		if B==0:continue
		g=B not in T;T.add(B)
		if g and _mM._b(K[:6],K[6:]):F.append(B)
	if R is not _mD:R+=[_mlog2(A)for A in F]
	U=1
	for B in F:U*=B
	V=[]
	for(h,i)in _md():
		W=_mJ.gcd(U,h)
		if W>1:V+=[A for A in i if W%A==0]
	X=[];Y=_mH
	for B in F:
		N=B;Z=1
		for G in V:
			if N%G==0:
				Z=G
				while N%G==0:
					N//=G
					if G<1<<16:Y+=_mlog2(G)
		X.append(Z if N==1 else _mD)
	a=[]
	for b in _mO:c=[_mM.rho((_mlog2(A)+_mDESC.L8)/b)for A in F];P=_mA(1 for A in X if A is not _mD and A<1<<b);Q=_mA(c);e=(Q*Q-_mA(A*A for A in c))/2.;a.append([P,P*(P-1)//2,_mC(100*_mlog2(Q)),_mC(100*_mlog2(e))if e>0 else-10**9])
	return a+[[_mE(F),_mC(10*Y)]]
_mF=[_mD]
def _mY(T):
	G=T['n'];F=_mE(_mO);D=[[[0,0,0,0]for A in _mB(F)]+[[0,0]]for A in _mB(G)]
	for C in _mB(F):
		for(A,H)in T['M%d'%C]:D[A][C][0]=H
		for(A,H)in T['C%d'%C]:D[A][C][1]=H
	for A in _mB(G):
		I=T['e2'][A];D[A][F-1][2]=I
		for C in _mB(F-1):D[A][C][2]=I+T['d%d'%C][A]
		for C in _mB(F):D[A][C][3]=T['g%d'%C][A]+2*D[A][C][2]
		D[A][F]=[T['K'][A],T['s'][A]]
	return _mK(p=T['p'],r=T[_mR],n=G,rec=D)
def _mZ(raw):
	L,T,G=_mlzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');H=_mjson.loads(L);D=0
	def F(n):
		nonlocal D;A=[]
		for H in _mB(n):
			C=E=0
			while 1:
				F=G[D];D+=1;C|=(F&127)<<E;E+=7
				if F<128:break
			A.append(C)
		return A
	for A in H.values():
		C=A.pop('_n');M=A.pop('_r')
		for(E,N,O)in A.pop('_c2'):
			if O:A[E]=[G[D+A]+N for A in _mB(C)];D+=C
			else:A[E]=[A>>1^-(A&1)for A in F(C)]
		A['g1']=[A['g0'][B]+A['dg1'][B]for B in _mB(C)];A['g2']=[A['g1'][B]+A['dg2'][B]for B in _mB(C)];A['d0']=[2*A['d1'][B]+A['dd0'][B]for B in _mB(C)];A['s']=[M*A['K'][B]+A['ds'][B]for B in _mB(C)]
		for(E,I)in A.pop('_s'):
			P=F(I);Q=F(I);J=0;K=[]
			for(R,S)in _mV(P,Q):J+=R;K.append([J,S])
			A[E]=K
	return H
def _mload():
	if _mF[0]is _mD:
		A={}
		for G in _mj(_mPath(__file__).resolve().parent.glob('boot_mini*.b85')):
			for(B,C)in _mZ(G.read_bytes()).items():
				if B in A:
					for(H,E)in C.items():
						if isinstance(E,_mQ):A[B][H]+=E
				else:A[B]=C
		_mF[0]={A:_mY(B)for(A,B)in A.items()}
	return _mF[0]
def _mreplay(u,js):B=_mload()[str(u)];C=[];A=[A for A in js if _mo(A,u,sizes=C)!=B[_mW][A]];return _mK(u=u,ok=not A)
def _ma(k):
	if k>300:return k-1.96*_mJ.sqrt(k),k+1.96*_mJ.sqrt(k)
	def A(n,m):
		A=C=_mJ.exp(-m)
		for D in _mB(1,n+1):A*=m/D;C+=A
		return C
	def C(f,lo,hi):
		for C in _mB(80):
			A=(lo+hi)/2
			if f(A):hi=A
			else:lo=A
		return(lo+hi)/2
	D=_mH if k==0 else C(lambda m:1-A(k-1,m)>=.025,_mH,3.*k+50);return D,C(lambda m:A(k,m)<=.025,_mH,3.*k+50)
def _mU(k,num,den,nl):B=_mA(den);D=_mA(num)/B;F,G=_ma(k);E=_mJ.sqrt(_mA((A-D*B)**2 for(A,B)in _mV(num,den))/(nl-1)/nl)/(B/nl);return[_mC(min(F/B,D-1.96*E),4),_mC(_mI(G/B,D+1.96*E),4)]
def _ml():
	X={};f=_mA(_mlog2(A)/(A-1)for A in _mM._j(1<<16))
	for(Y,J)in _mj(_mload().items(),key=lambda t:_mG(t[0])):
		B=J[_mW];I=_mE(B);Z={}
		for(F,g)in _mk(_mO):L=[A[F][0]for A in B];N=[A[F][1]for A in B];P=[1 if A[F][0]>0 else 0 for A in B];S=[2.**(A[F][2]/1e2)for A in B];T=[2.**(A[F][3]/1e2)if A[F][3]>-10**8 else _mH for A in B];a=[A-B for(A,B)in _mV(S,T)];b,Q,c=_mA(S),_mA(T),_mA(a);Z[str(g)]=_mK(kept_smooth=_mA(L),model_sum=_mC(b,2),first_moment_ratio=_mC(_mA(L)/b,4),first_moment_ci95=_mU(_mA(L),L,S,I),lattices_hit=_mA(P),bonferroni_indep=_mC(c,2),lattice_ratio=_mC(_mA(P)/c,4),lattice_ci95=_mU(_mA(P),P,a,I),pairs=_mA(N),pairs_model=_mC(Q,2),kappa_hat=_mC(_mA(N)/Q,4)if Q>0 else _mD,kappa_ci95=_mU(_mA(N),N,T,I)if Q>0 else _mD)
		d=_mA(A[3][0]for A in B);e=_mA(A[3][1]for A in B)/1e1/d;X[Y]=_mK(lattices=I,classes_of_e=(J[_mR]-1)//2,exhaustive=I==(J[_mR]-1)//2,tower_ok=_mtower_ok(_mG(Y)),p=J['p'],kept=d,mean_s16=_mC(e,4),alpha_emp=_mC(f-e,4),by_L=Z)
	return X
def Ni(u,j0=0,n=60):
	import random as f;Y=_mL.ctx(u);T=(Y[_mR]-1)//2;j0=max(0,_mG(j0));n=min(max(2,_mG(n)),60,T);Z=sorted(f.Random(20261123+j0).sample(_mB(T),n));F=[_mo(A,u)for A in Z];I=_mE(F);g=_mA(_mlog2(A)/(A-1)for A in _mM._j(1<<16));a={}
	for(J,h)in _mk(_mO):N=[A[J][0]for A in F];P=[A[J][1]for A in F];Q=[1 if A[J][0]>0 else 0 for A in F];W=[2.**(A[J][2]/1e2)for A in F];X=[2.**(A[J][3]/1e2)if A[J][3]>-10**8 else _mH for A in F];b=[A-B for(A,B)in _mV(W,X)];c,S,d=_mA(W),_mA(X),_mA(b);a[str(h)]=_mK(kept_smooth=_mA(N),model_sum=_mC(c,2),first_moment_ratio=_mC(_mA(N)/c,4),first_moment_ci95=_mU(_mA(N),N,W,I),lattices_hit=_mA(Q),bonferroni_indep=_mC(d,2),lattice_ratio=_mC(_mA(Q)/d,4),lattice_ci95=_mU(_mA(Q),Q,b,I),pairs=_mA(P),pairs_model=_mC(S,2),kappa_hat=_mC(_mA(P)/S,4)if S>0 else _mD,kappa_ci95=_mU(_mA(P),P,X,I)if S>0 else _mD)
	e=_mA(A[3][0]for A in F);i=_mA(A[3][1]for A in F)/1e1/e;return _mK(u=u,j0=j0,js=Z,n=I,lattices=I,exhaustive=I==T,tower_ok=_mtower_ok(u),p=Y['p'],kept=e,alpha_emp=_mC(g-i,4),by_L=a)
