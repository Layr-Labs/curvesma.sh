j=min
AB=b'\x00\x00'
d='seed0'
c='s16'
b='little'
a='boot_s16.b85'
A0=bytearray
U='n'
V=False
n=set
X=dict
N=zip
T=enumerate
H='rec'
O=None
L=int
K=list
I=abs
G=.0
F=1.
E=max
D=round
C=len
B=sum
A=range
import base64 as e,json,lzma,math as J,random
from math import log2
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
f=20261123
W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
R={}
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
def sample(j,u=O):
	K=ctx(u);L=n();B=[];O=0
	for(R,G)in T(cands(k(K,j))):
		if E(I(A)for A in G[:6]).bit_length()>=128 or E(I(A)for A in G[6:]).bit_length()>=160:continue
		F=ng(K,G)
		if F==0:continue
		S=F not in L;L.add(F)
		if not M.is_ideal_primitive_oh(G[:6],G[6:]):continue
		O+=1
		if S:B.append((R,D(100*(log2(F)-K['ref'])),D(100*s16(F)),F))
	P=0;N=0
	for Q in A(C(B)):
		for U in A(Q+1,C(B)):
			H=J.gcd(B[Q][3],B[U][3])
			if H>1:
				H=g(H)
				if H>1:P+=1;N=E(N,H.bit_length())
	return[C(L),O,[A[0]for A in B],[A[1]for A in B],[P,N],[A[2]for A in B]]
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
	R,X,F=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');E=json.loads(R);C=E[U];K=F[:C];I=B(K)
	if name==a:
		M=F[C:C+2*I];D=0;N=[]
		for G in K:N.append([L.from_bytes(M[2*(D+A):2*(D+A)+2],b)+E['v0']for A in A(G)]);D+=G
		return{c:N}
	S=F[C:2*C];T=F[2*C:3*C];V=F[3*C:3*C+I];M=F[3*C+I:3*C+3*I];D=0;O=[]
	for J in A(C):
		G=K[J];P=0;Q=[]
		for W in V[D:D+G]:P+=W;Q.append(P)
		O.append([S[J]+E['a0'],T[J]+E['a1'],Q,[L.from_bytes(M[2*(D+A):2*(D+A)+2],b)+E['v0']for A in A(G)],E['xy'][J]]);D+=G
	return{d:E[d],U:C,H:O}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:
		A=Z('boot_dp.b85');D=Z(a)[c];assert C(D)==C(A[H])==A[U]
		for(B,E)in N(A[H],D):assert C(E)==C(B[2])==C(B[3]);B.append(E)
		S[0]=A
	return S[0]
def replay(js,full=V):
	if full:ctx(full=True)
	B=load();A=[A for A in js if sample(A)!=B[H][A]];return X(replayed=K(js),mismatches=A,generator_recomputed=full,ok=not A)
def alpha16(S=O):S=S or load();L=[B(A[5])/1e2 for A in S[H]];F=[C(A[5])for A in S[H]];A=C(L);I=B(L)/B(F);R=B(F)/A;T=J.sqrt(B((A-I*B)**2 for(A,B)in N(L,F))/(A-1)/A)/R;O=B(log2(A)/(A-1)for A in M._primes_upto(1<<16));W=.08;G=[[2.**(W*A/1e2)for A in A[5]]for A in S[H]];K=B(F);P=B(map(B,G))/K;U=[(B(A)**2-B(A*A for A in A))/P**2 for A in G];Q=[C(A)*(C(A)-1)for A in G];V=B(U)/B(Q);Y=J.sqrt(B((A-V*B)**2 for(A,B)in N(U,Q))/(A-1)/A)/(B(Q)/A);Z=((K*P)**2-B(B(A)**2 for A in G))/P**2/(K*K-B(C(A)**2 for A in G));a=B(A[4][0]for A in S[H]);b=B(C(A[5])*(C(A[5])-1)//2 for A in S[H]);return X(kept_pairs=b,kept_pairs_sharing_a_prime_above_2_16=a,max_shared_rough_bits=E(A[4][1]for A in S[H]),kept=B(F),lattices=A,mean_kept=D(R,3),mean_s16=D(I,4),se_lattice=D(T,4),e_uniform=D(O,4),alpha_emp=D(O-I,4),alpha_emp_plus_3se=D(O-I+3*T,4),pair_moment_k008_within_lattice=D(V,4),pair_moment_k008_within_se=D(Y,4),pair_moment_k008_between_lattices=D(Z,4))
def rough_med_audit(js,max_p=1<<20):
	Q=max_p;T=A0(b'\x01')*(Q+1);T[:2]=AB
	for N in A(2,L(Q**.5)+1):
		if T[N]:T[N*N::N]=b'\x00'*((Q-N*N)//N+1)
	W=[A for A in A((1<<16)+1,Q+1)if T[A]];H=K(W)
	while C(H)>1:H=[H[A]*H[A+1]if A+1<C(H)else H[A]for A in A(0,C(H),2)]
	i=H[0];c=B(log2(A)/(A-F)for A in W);d=F
	for Y in W:d*=(F-F/Y)/(F-Y**.08/Y)
	e=ctx();R=[];Z=[];a=0;f=G
	for j in js:
		l=k(e,j);g=n();O=[]
		for S in cands(l):
			if E(I(A)for A in S[:6]).bit_length()>=128 or E(I(A)for A in S[6:]).bit_length()>=160:continue
			U=ng(e,S)
			if U==0:continue
			m=U not in g;g.add(U)
			if not m or not M.is_ideal_primitive_oh(S[:6],S[6:]):continue
			V=U;P=J.gcd(i,V);h=1
			while P>1:
				while V%P==0:V//=P;h*=P
				P=J.gcd(P,V)
			O.append(log2(h))
		a+=C(O);f+=B(O);R.append(B(O)/C(O));Z.append(B(2.**(.08*A)for A in O)/C(O))
	b=f/a;o=J.sqrt(B((A-b)**2 for A in R)/(C(R)-1)/C(R))if C(R)>1 else G;return X(lattices=K(js),kept_norms=a,band_bits=[16,L(D(log2(Q)))],mean=D(b,4),se=D(o,4),e_unif=D(c,4),alpha_med=D(c-b,4),moment_008_ratio=D(B(Z)/C(Z)/d,4),ok=True)
def joint_ea_mini_audit(u_val=-3,n_lat=60):
	c=u_val;import functools as p;from math import log1p as q,floor as d,ceil,sqrt;N,e,r,V,Z,s,U,t,u=(14.,2e1,72,4,96,16,64.,17.5,44.)if c==-3 else(16.,21.,72,4,96,16,8e1,19.,55.)
	def Y(a,b):
		A=[G]*(C(a)+C(b)-1)
		for(D,B)in T(a):
			if B:
				for(E,F)in T(b):A[D+E]+=B*F
		return A
	Q=(e-N)/Z;v=[q(Q/(N+A*Q))for A in A(Z)];AV=[v[A]if A<s else G for A in A(Z)];AW=[v[A]if s<=A<r else G for A in A(Z)];AX=[v[A]if A>=r else G for A in A(Z)];w=[[F]];f=[[F]]
	for W in A(1,V+1):w.append([A/W for A in Y(w[-1],AV)]);f.append([A/W for A in Y(f[-1],AW)])
	AC={}
	for P in A(V+2):
		x=d((U+1e-09-P*N)/Q-P)
		if x<0:continue
		AD=f[P][:x+1]if P<=V else[];a=Y(f[P-1],AX)[:x+1]if P>=1 else[]
		for g in A(V-P+2):
			R=K(AD)if AD and g<=V-P else[]
			if a and g<=V-P+1:
				if not R:R=K(a)
				else:AY=E(C(R),C(a));R=[(R[A]if A<C(R)else G)+(a[A]if A<C(a)else G)for A in A(AY)]
			if not R or not any(R):continue
			y=Y(w[g],R);h=AC.setdefault(g+P,[])
			if C(h)<C(y):h.extend([G]*(C(y)-C(h)))
			for(i,AZ)in T(y):h[i]+=AZ
	H=N+s*Q;AE=N+r*Q
	@p.lru_cache(O)
	def Aa(m):
		E=G
		for(D,H)in AC.items():
			I=j(C(H)-1,d((m-D*Q-D*N)/Q))+1
			if I<=0:continue
			E+=B(H[A]*(M.rho((m-D*N-A*Q+DESC.ALPHA_G)/N)if m-D*N-A*Q+DESC.ALPHA_G>0 else F)for A in A(I))
		return E
	@p.lru_cache(O)
	def AF(m,tau):
		B=tau
		if m<=B:return F
		if B<=H:return M.rho(m/H)if m>0 else F
		J=64;C=(B-H)/J;Q=[q(C/(H+A*C))for A in A(J)];I=[F];K=M.rho(m/H)if m>0 else F
		for D in A(1,L(B//H)+1):
			I=[A/D for A in Y(I,Q)]
			for(N,O)in T(I):
				if O and D*H+N*C<=B+1e-09:P=E(m-D*H-(N+D)*C,G)/H;K+=O*(F if P<=F else M.rho(P))
		return j(F,K)
	AG=lambda m:AF(m,U);AH=48;z=(t-H)/AH;Ab=[q(z/(H+A*z))*1.0001 for A in A(AH)];A1={G:F};A2=[F]
	for W in A(1,L(U//H)+2):
		A2=[A/W for A in Y(A2,Ab)]
		for(Ac,AI)in T(A2):
			if AI>1e-12:
				A3=D((W*H+Ac*z)*2.)/2.
				if A3<=U:A1[A3]=A1.get(A3,G)+AI
	Ad=K(A1.items())
	@p.lru_cache(O)
	def Ae(m):return j(AG(m),B(B*AF(m-j(U,A+.5),j(U-A,u))for(A,B)in Ad))
	k=1<<L(e);l=A0(b'\x01')*(k+1);l[:2]=AB
	for S in A(2,L(k**.5)+1):
		if l[S]:l[S*S::S]=b'\x00'*((k-S*S)//S+1)
	AJ=[A for A in A(2,k+1)if l[A]];AK=[]
	for i in A(0,C(AJ),256):
		AL=AJ[i:i+256];AM=1
		for S in AL:AM*=S
		AK.append((AM,AL))
	AN=ctx(c);Af=random.Random(20261123+c);Ag,Ah,Ai,Aj,Ak,Al,Am=2.**H,2.**N,2.**AE,2.**e,2.**U,2.**t,2.**u
	def AO(nums):
		E=1
		for B in nums:E*=B
		F=[]
		for(T,U)in AK:
			H=J.gcd(E,T)
			if H>1:F+=[A for A in U if H%A==0]
		I=K=L=0;M=N=O=G
		for B in nums:
			D=log2(B);M+=AG(d(D));N+=Aa(ceil(D));O+=Ae(d(D));P=Q=C=B;R=S=0
			for A in F:
				if C%A==0:
					while C%A==0:
						C//=A
						if A<=Ag:P//=A
						if A<=Al:Q//=A
						if A>Ah:
							if A<=Ai:R+=1
							elif A<=Aj:S+=1
			if P<=Ak:
				I+=1
				if Q<=Am:L+=1
				if C==1 and R<=V and S<=1:K+=1
		return I,M,K,N,L,O
	A4=[];A5=[];A6=[];A7=[];A8=[];A9=[];AP=AQ=AR=AS=0
	for W in A(n_lat):
		An=lattice_e(AN,W+1);AT=n();m=[]
		for b in cands(An):
			if E(I(A)for A in b[:6]).bit_length()>=128 or E(I(A)for A in b[6:]).bit_length()>=160:continue
			o=ng(AN,b)
			if o==0:continue
			Ao=o not in AT;AT.add(o)
			if Ao and M.is_ideal_primitive_oh(b[:6],b[6:]):m.append(o)
		AS+=C(m);Ap,Aq,Ar,As,At,Au=AO(m);A4.append(Ap);A5.append(Aq);A6.append(Ar);A7.append(As);A8.append(At);A9.append(Au);Av,_,Aw,_,Ax,_=AO([Af.randrange(E(2,L(A*.99)),L(A*1.01)+2)for A in m]);AP+=Av;AQ+=Aw;AR+=Ax
	AU=B(A4)/B(A5);Ay=B(A6)/B(A7);AA=B(A8)/B(A9);return X(u=c,lattices=n_lat,kept=AS,x_ea=D(H,2),tau=U,b_mid=t,tau2=u,LB=N,L_mid=D(AE,2),L_top=e,surv_obs=B(A4),surv_ctrl=AP,surv_mod=D(B(A5),1),surv_vs_mod=D(AU,4),g2_obs=B(A8),g2_ctrl=AR,g2_mod=D(B(A9),1),g2_vs_mod=D(AA,4),g2_vs_d2_mod=D(AA/2.,4),use_obs=B(A6),use_ctrl=AQ,use_mod=D(B(A7),1),use_vs_mod=D(Ay,4),ok=AU<=F and AA<=F)