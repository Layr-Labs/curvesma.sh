w=True
j=min
AF=b'\x00\x00'
d='seed0'
c='s16'
b='little'
a='boot_s16.b85'
A0=bytearray
M='n'
i=False
n=set
X=dict
N=zip
T=enumerate
H='rec'
V=None
L=int
K=list
I=abs
G=.0
F=1.
E=max
J=round
C=len
B=sum
A=range
import base64 as e,json,lzma,math as O,random as AG
from math import log2 as U
from pathlib import Path
import model_bn254_v6 as D,descent_bn254_v6 as v
f=20261123
W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
R={}
def ctx(u=V,full=i):
	C=full;u=D.U_BN254 if u is V else u
	if u in R and not C:return R[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;F=36*u**4+36*u**3+18*u**2+6*u+1;B,J=D._pmul_h,D._pinv_h;S=D.W_COEFFS;L=J([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in T(S)],A)
	def G(x,y):return[(B+C)%A for(B,C)in N(B(x[0],y[0],A),B(B(x[1],y[1],A),L,A))],[(B+C)%A for(B,C)in N(B(x[0],y[1],A),B(x[1],y[0],A))]
	def W(x):C=J([(B-C)%A for(B,C)in N(B(x[0],x[0],A),B(B(x[1],x[1],A),L,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def H(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=G(A,A)
			if B=='1':A=G(A,x)
		return A
	M=[1,0,0,0,0,0],[0]*6;Y=lambda:H(G(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),W(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//F);E=(K(P[0]),K(P[1]))if u==D.U_BN254 and not C else Y();assert E!=M and H(E,F)==M
	if C and u==D.U_BN254:assert E==(K(P[0]),K(P[1]))
	Z=D.build_exact_int_geom(D.load_data()['t4_geom'])[0];from fractions import Fraction as a;O=a(0xa8ccdee3ccdbd36d*I(u),D.U_BN254);Q=X(u=u,p=A,r=F,pw=H,gg=E,G6=Z,i3=pow(3,-1,A),ref=6*U(A)+6*U(I(u)),wa=O.numerator,wb=O.denominator)
	if not C:R[u]=Q
	return Q
def k(c,j):return lattice_e(c,AG.Random(f+j).randrange(1,c['r']))
def lattice_e(c,e):
	C=c['p'];H,L=D._pmul_h,D._pinv_h;M=D.ZK_NUM;I=c['pw'](c['gg'],e);J=H(I[1],L(I[0],C),C);F=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for K in A(6):
		N=H(J,[A*c['i3']%C for A in M[K]],C);E=[1 if A==K else 0 for A in A(6)]
		for O in A(6):G=B(W[O][A]*N[A]for A in A(6))%C;E.append(G-C if G>C//2 else G)
		F.append(E)
	v.bareiss_lll_12d(F,c['G6'],c['wa'],c['wb'],i,11,40,(9,10))
	for E in F:assert D._pmul_h(J,Y(E[:6],C),C)==Y(E[6:],C)
	return F
def Y(v,p):return[B(v[A]*D.ZK_NUM[A][C]for A in A(6))*pow(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in N(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):E,K,C=D.ZK_NUM,D.W_COEFFS,D._mh_int;F=[B(v[A]*E[A][C]for A in A(6))for C in A(6)];G=[B(v[6+A]*E[A][C]for A in A(6))for C in A(6)];H=C(F,F);L=C(K,H);M=C(G,G);J=I(D._norm_Kh_exact([(c['u']+1)*L[A]+2*H[A]+M[A]for A in A(6)]));assert J%9**6==0;return J//9**6
Q=[V]
def s16(N):
	if Q[0]is V:
		B=K(D._primes_upto(1<<16))
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		Q[0]=B[0]
	F=N;E=O.gcd(Q[0],F);G=1
	while E>1:
		while F%E==0:F//=E;G*=E
		E=O.gcd(E,F)
	return U(G)
def sample(j,u=V):
	K=ctx(u);L=n();B=[];N=0
	for(R,G)in T(cands(k(K,j))):
		if E(I(A)for A in G[:6]).bit_length()>=128 or E(I(A)for A in G[6:]).bit_length()>=160:continue
		F=ng(K,G)
		if F==0:continue
		S=F not in L;L.add(F)
		if not D.is_ideal_primitive_oh(G[:6],G[6:]):continue
		N+=1
		if S:B.append((R,J(100*(U(F)-K['ref'])),J(100*s16(F)),F))
	P=0;M=0
	for Q in A(C(B)):
		for V in A(Q+1,C(B)):
			H=O.gcd(B[Q][3],B[V][3])
			if H>1:
				H=g(H)
				if H>1:P+=1;M=E(M,H.bit_length())
	return[C(L),N,[A[0]for A in B],[A[1]for A in B],[P,M],[A[2]for A in B]]
def g(g):
	s16(1);A=O.gcd(Q[0],g)
	while A>1:
		while g%A==0:g//=A
		A=O.gcd(A,g)
	return g
def gate_norm_bits():
	from fractions import Fraction as F;G=[[F(A,3)for A in A]for A in D.ZK_NUM]
	def J(a,b):
		B=[F(0)]*11
		for G in A(6):
			for C in A(6):B[G+C]+=a[G]*b[C]
		for E in A(10,5,-1):
			H=B[E]
			if H:
				for C in A(6):B[E-6+C]-=H*D.H_COEFFS[C]
				B[E]=F(0)
		return B[:6]
	H=lambda q:[L(B(W[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];C=[[H(J(G[B],G[A]))for A in A(6)]for B in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));M=O.sqrt(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));N=H([F(A)for A in D.W_COEFFS]);P=E(B(I(B(N[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(U(M)+U(((D.U_BN254+1)*P+2.)*2.**256+2.**320)+U(K))
def h(name,raw):
	S,X,F=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');E=json.loads(S);C=E[M];K=F[:C];I=B(K)
	if name==a:
		N=F[C:C+2*I];D=0;O=[]
		for G in K:O.append([L.from_bytes(N[2*(D+A):2*(D+A)+2],b)+E['v0']for A in A(G)]);D+=G
		return{c:O}
	T=F[C:2*C];U=F[2*C:3*C];V=F[3*C:3*C+I];N=F[3*C+I:3*C+3*I];D=0;P=[]
	for J in A(C):
		G=K[J];Q=0;R=[]
		for W in V[D:D+G]:Q+=W;R.append(Q)
		P.append([T[J]+E['a0'],U[J]+E['a1'],R,[L.from_bytes(N[2*(D+A):2*(D+A)+2],b)+E['v0']for A in A(G)],E['xy'][J]]);D+=G
	return{d:E[d],M:C,H:P}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[V]
def load():
	if S[0]is V:
		A=Z('boot_dp.b85');D=Z(a)[c];assert C(D)==C(A[H])==A[M]
		for(B,E)in N(A[H],D):assert C(E)==C(B[2])==C(B[3]);B.append(E)
		S[0]=A
	return S[0]
def replay(js,full=i):
	if full:ctx(full=w)
	B=load();A=[A for A in js if sample(A)!=B[H][A]];return X(replayed=K(js),mismatches=A,generator_recomputed=full,ok=not A)
def alpha16(S=V):S=S or load();L=[B(A[5])/1e2 for A in S[H]];F=[C(A[5])for A in S[H]];A=C(L);I=B(L)/B(F);R=B(F)/A;T=O.sqrt(B((A-I*B)**2 for(A,B)in N(L,F))/(A-1)/A)/R;M=B(U(A)/(A-1)for A in D._primes_upto(1<<16));Y=.08;G=[[2.**(Y*A/1e2)for A in A[5]]for A in S[H]];K=B(F);P=B(map(B,G))/K;V=[(B(A)**2-B(A*A for A in A))/P**2 for A in G];Q=[C(A)*(C(A)-1)for A in G];W=B(V)/B(Q);Z=O.sqrt(B((A-W*B)**2 for(A,B)in N(V,Q))/(A-1)/A)/(B(Q)/A);a=((K*P)**2-B(B(A)**2 for A in G))/P**2/(K*K-B(C(A)**2 for A in G));b=B(A[4][0]for A in S[H]);c=B(C(A[5])*(C(A[5])-1)//2 for A in S[H]);return X(kept_pairs=c,kept_pairs_sharing_a_prime_above_2_16=b,max_shared_rough_bits=E(A[4][1]for A in S[H]),kept=B(F),lattices=A,mean_kept=J(R,3),mean_s16=J(I,4),se_lattice=J(T,4),e_uniform=J(M,4),alpha_emp=J(M-I,4),alpha_emp_plus_3se=J(M-I+3*T,4),pair_moment_k008_within_lattice=J(W,4),pair_moment_k008_within_se=J(Z,4),pair_moment_k008_between_lattices=J(a,4))
def rough_med_audit(js,max_p=1<<20):
	Q=max_p;T=A0(b'\x01')*(Q+1);T[:2]=AF
	for M in A(2,L(Q**.5)+1):
		if T[M]:T[M*M::M]=b'\x00'*((Q-M*M)//M+1)
	Y=[A for A in A((1<<16)+1,Q+1)if T[A]];H=K(Y)
	while C(H)>1:H=[H[A]*H[A+1]if A+1<C(H)else H[A]for A in A(0,C(H),2)]
	j=H[0];d=B(U(A)/(A-F)for A in Y);e=F
	for Z in Y:e*=(F-F/Z)/(F-Z**.08/Z)
	f=ctx();R=[];a=[];b=0;g=G
	for l in js:
		m=k(f,l);h=n();N=[]
		for S in cands(m):
			if E(I(A)for A in S[:6]).bit_length()>=128 or E(I(A)for A in S[6:]).bit_length()>=160:continue
			V=ng(f,S)
			if V==0:continue
			o=V not in h;h.add(V)
			if not o or not D.is_ideal_primitive_oh(S[:6],S[6:]):continue
			W=V;P=O.gcd(j,W);i=1
			while P>1:
				while W%P==0:W//=P;i*=P
				P=O.gcd(P,W)
			N.append(U(i))
		b+=C(N);g+=B(N);R.append(B(N)/C(N));a.append(B(2.**(.08*A)for A in N)/C(N))
	c=g/b;p=O.sqrt(B((A-c)**2 for A in R)/(C(R)-1)/C(R))if C(R)>1 else G;return X(lattices=K(js),kept_norms=b,band_bits=[16,L(J(U(Q)))],mean=J(c,4),se=J(p,4),e_unif=J(d,4),alpha_med=J(d-c,4),moment_008_ratio=J(B(a)/C(a)/e,4),ok=w)
def joint_ea_mini_audit(u_val=-3,n_lat=60):
	a=u_val;import functools as x;from math import log1p as y,floor as b,ceil,sqrt;N,g,z,Y,c,A1,W,A2,A3=(14.,2e1,72,4,96,16,64.,17.5,44.)if a==-3 else(16.,21.,72,4,96,16,8e1,19.,55.)
	def Z(a,b):
		A=[G]*(C(a)+C(b)-1)
		for(D,B)in T(a):
			if B:
				for(E,F)in T(b):A[D+E]+=B*F
		return A
	Q=(g-N)/c;A4=[y(Q/(N+A*Q))for A in A(c)];Ad=[A4[A]if A<A1 else G for A in A(c)];Ae=[A4[A]if A1<=A<z else G for A in A(c)];Af=[A4[A]if A>=z else G for A in A(c)];A5=[[F]];h=[[F]]
	for i in A(1,Y+1):A5.append([A/i for A in Z(A5[-1],Ad)]);h.append([A/i for A in Z(h[-1],Ae)])
	AH={}
	for P in A(Y+2):
		A6=b((W+1e-09-P*N)/Q-P)
		if A6<0:continue
		AI=h[P][:A6+1]if P<=Y else[];d=Z(h[P-1],Af)[:A6+1]if P>=1 else[]
		for k in A(Y-P+2):
			R=K(AI)if AI and k<=Y-P else[]
			if d and k<=Y-P+1:
				if not R:R=K(d)
				else:Ag=E(C(R),C(d));R=[(R[A]if A<C(R)else G)+(d[A]if A<C(d)else G)for A in A(Ag)]
			if not R or not any(R):continue
			A7=Z(A5[k],R);l=AH.setdefault(k+P,[])
			if C(l)<C(A7):l.extend([G]*(C(A7)-C(l)))
			for(m,Ah)in T(A7):l[m]+=Ah
	H=N+A1*Q;AJ=N+z*Q
	@x.lru_cache(V)
	def Ai(m):
		H=G
		for(E,I)in AH.items():
			J=j(C(I)-1,b((m-E*Q-E*N)/Q))+1
			if J<=0:continue
			H+=B(I[A]*(D.rho((m-E*N-A*Q+v.ALPHA_G)/N)if m-E*N-A*Q+v.ALPHA_G>0 else F)for A in A(J))
		return H
	@x.lru_cache(V)
	def AK(m,tau):
		B=tau
		if m<=B:return F
		if B<=H:return D.rho(m/H)if m>0 else F
		K=64;C=(B-H)/K;Q=[y(C/(H+A*C))for A in A(K)];J=[F];M=D.rho(m/H)if m>0 else F
		for I in A(1,L(B//H)+1):
			J=[A/I for A in Z(J,Q)]
			for(N,O)in T(J):
				if O and I*H+N*C<=B+1e-09:P=E(m-I*H-(N+I)*C,G)/H;M+=O*(F if P<=F else D.rho(P))
		return j(F,M)
	AL=lambda m:AK(m,W);AM=48
	def AN(b_g,tau_g):
		C=(b_g-H)/AM;O=[y(C/(H+A*C))*1.0001 for A in A(AM)];D={G:F};E=[F]
		for M in A(1,L(W//H)+2):
			E=[A/M for A in Z(E,O)]
			for(P,N)in T(E):
				if N>1e-12:
					I=J((M*H+P*C)*2.)/2.
					if I<=W:D[I]=D.get(I,G)+N
		Q=K(D.items())
		@x.lru_cache(V)
		def R(m):return j(AL(m),B(B*AK(m-j(W,A+.5),j(W-A,tau_g))for(A,B)in Q))
		return R
	Aj=AN(A2,A3);M=((15.5,61.),(15.7,58.),(15.9,54.),(16.6,46.),(17.,41.),(17.5,29.),(17.9,22.),(18.1,16.))if a==-3 else((17.2,76.),(17.4,73.),(17.6,68.),(18.2,57.),(18.5,51.),(18.9,36.),(19.3,28.),(19.5,2e1));Ak=[AN(A,B)for(A,B)in M];AO=[(2.**A,2.**B)for(A,B)in M];o=1<<L(g);p=A0(b'\x01')*(o+1);p[:2]=AF
	for S in A(2,L(o**.5)+1):
		if p[S]:p[S*S::S]=b'\x00'*((o-S*S)//S+1)
	AP=[A for A in A(2,o+1)if p[A]];AQ=[]
	for m in A(0,C(AP),256):
		AR=AP[m:m+256];AS=1
		for S in AR:AS*=S
		AQ.append((AS,AR))
	AT=ctx(a);Al=AG.Random(20261123+a);Am,An,Ao,Ap,Aq,Ar,As=2.**H,2.**N,2.**AJ,2.**g,2.**W,2.**A2,2.**A3
	def AU(nums):
		J=1
		for E in nums:J*=E
		K=[]
		for(e,f)in AQ:
			L=O.gcd(J,e)
			if L>1:K+=[A for A in f if L%A==0]
		N=P=Q=0;R=S=T=G;V=[0]*C(M);W=[G]*C(M)
		for E in nums:
			F=U(E);R+=AL(b(F));S+=Ai(ceil(F));T+=Aj(b(F))
			for D in A(C(M)):W[D]+=Ak[D](b(F))
			X=Z=H=E;a=c=0;d=[E]*C(M)
			for B in K:
				if H%B==0:
					while H%B==0:
						H//=B
						if B<=Am:X//=B
						if B<=Ar:Z//=B
						for D in A(C(M)):
							if B<=AO[D][0]:d[D]//=B
						if B>An:
							if B<=Ao:a+=1
							elif B<=Ap:c+=1
			if X<=Aq:
				N+=1
				if Z<=As:Q+=1
				I=w
				for D in A(C(M)):
					I=I and d[D]<=AO[D][1]
					if I:V[D]+=1
				if H==1 and a<=Y and c<=1:P+=1
		return N,R,P,S,Q,T,V,W
	A8=[];A9=[];AA=[];AB=[];AC=[];AD=[];AV=AW=AX=AY=0;q=[0]*C(M);e=[G]*C(M)
	for i in A(n_lat):
		At=lattice_e(AT,i+1);AZ=n();r=[]
		for f in cands(At):
			if E(I(A)for A in f[:6]).bit_length()>=128 or E(I(A)for A in f[6:]).bit_length()>=160:continue
			s=ng(AT,f)
			if s==0:continue
			Au=s not in AZ;AZ.add(s)
			if Au and D.is_ideal_primitive_oh(f[:6],f[6:]):r.append(s)
		AY+=C(r);Av,Aw,Ax,Ay,Az,A_,B0,B1=AU(r);A8.append(Av);A9.append(Aw);AA.append(Ax);AB.append(Ay);AC.append(Az);AD.append(A_)
		for t in A(C(M)):q[t]+=B0[t];e[t]+=B1[t]
		B2,u,B3,u,B4,u,u,u=AU([Al.randrange(E(2,L(A*.99)),L(A*1.01)+2)for A in r]);AV+=B2;AW+=B3;AX+=B4
	Aa=B(A8)/B(A9);B5=B(AA)/B(AB);AE=B(AC)/B(AD);Ab=[X(gate=A+2,b_mid=M[A][0],tau=M[A][1],obs=q[A],mod=J(e[A],2),obs_vs_mod=J(q[A]/e[A],4)if e[A]>0 else G,ok=q[A]<=e[A])for A in A(C(M))];Ac=all(A['ok']for A in Ab);return X(u=a,lattices=n_lat,kept=AY,x_ea=J(H,2),tau=W,b_mid=A2,tau2=A3,LB=N,L_mid=J(AJ,2),L_top=g,surv_obs=B(A8),surv_ctrl=AV,surv_mod=J(B(A9),1),surv_vs_mod=J(Aa,4),g2_obs=B(AC),g2_ctrl=AX,g2_mod=J(B(AD),1),g2_vs_mod=J(AE,4),g2_vs_d2_mod=J(AE/2.,4),use_obs=B(AA),use_ctrl=AW,use_mod=J(B(AB),1),use_vs_mod=J(B5,4),cascade_6g=Ab,cascade_6g_ok=Ac,ok=Aa<=F and AE<=F and Ac)