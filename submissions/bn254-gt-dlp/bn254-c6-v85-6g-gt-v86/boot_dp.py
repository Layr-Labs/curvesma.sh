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
	Z=u_val;import functools as u;from math import log1p as v,floor as a,ceil,sqrt;P,f,w,W,b,x,V,y,z=(14.,2e1,72,4,96,16,64.,17.5,44.)if Z==-3 else(16.,21.,72,4,96,16,8e1,19.,55.)
	def Y(a,b):
		A=[G]*(C(a)+C(b)-1)
		for(D,B)in T(a):
			if B:
				for(E,F)in T(b):A[D+E]+=B*F
		return A
	R=(f-P)/b;A1=[v(R/(P+A*R))for A in A(b)];AZ=[A1[A]if A<x else G for A in A(b)];Aa=[A1[A]if x<=A<w else G for A in A(b)];Ab=[A1[A]if A>=w else G for A in A(b)];A2=[[F]];g=[[F]]
	for h in A(1,W+1):A2.append([A/h for A in Y(A2[-1],AZ)]);g.append([A/h for A in Y(g[-1],Aa)])
	AD={}
	for Q in A(W+2):
		A3=a((V+1e-09-Q*P)/R-Q)
		if A3<0:continue
		AE=g[Q][:A3+1]if Q<=W else[];c=Y(g[Q-1],Ab)[:A3+1]if Q>=1 else[]
		for i in A(W-Q+2):
			S=K(AE)if AE and i<=W-Q else[]
			if c and i<=W-Q+1:
				if not S:S=K(c)
				else:Ac=E(C(S),C(c));S=[(S[A]if A<C(S)else G)+(c[A]if A<C(c)else G)for A in A(Ac)]
			if not S or not any(S):continue
			A4=Y(A2[i],S);k=AD.setdefault(i+Q,[])
			if C(k)<C(A4):k.extend([G]*(C(A4)-C(k)))
			for(l,Ad)in T(A4):k[l]+=Ad
	H=P+x*R;AF=P+w*R
	@u.lru_cache(O)
	def Ae(m):
		E=G
		for(D,H)in AD.items():
			I=j(C(H)-1,a((m-D*R-D*P)/R))+1
			if I<=0:continue
			E+=B(H[A]*(M.rho((m-D*P-A*R+DESC.ALPHA_G)/P)if m-D*P-A*R+DESC.ALPHA_G>0 else F)for A in A(I))
		return E
	@u.lru_cache(O)
	def AG(m,tau):
		B=tau
		if m<=B:return F
		if B<=H:return M.rho(m/H)if m>0 else F
		J=64;C=(B-H)/J;Q=[v(C/(H+A*C))for A in A(J)];I=[F];K=M.rho(m/H)if m>0 else F
		for D in A(1,L(B//H)+1):
			I=[A/D for A in Y(I,Q)]
			for(N,O)in T(I):
				if O and D*H+N*C<=B+1e-09:P=E(m-D*H-(N+D)*C,G)/H;K+=O*(F if P<=F else M.rho(P))
		return j(F,K)
	AH=lambda m:AG(m,V);AI=48
	def AJ(b_g,tau_g):
		C=(b_g-H)/AI;P=[v(C/(H+A*C))*1.0001 for A in A(AI)];E={G:F};I=[F]
		for M in A(1,L(V//H)+2):
			I=[A/M for A in Y(I,P)]
			for(Q,N)in T(I):
				if N>1e-12:
					J=D((M*H+Q*C)*2.)/2.
					if J<=V:E[J]=E.get(J,G)+N
		R=K(E.items())
		@u.lru_cache(O)
		def S(m):return j(AH(m),B(B*AG(m-j(V,A+.5),j(V-A,tau_g))for(A,B)in R))
		return S
	Af=AJ(y,z);N=((15.5,58.),(16.2,52.),(17.,47.),(17.5,44.),(18.2,37.))if Z==-3 else((17.4,74.),(18.,68.),(18.6,61.),(19.,55.),(19.6,47.));Ag=[AJ(A,B)for(A,B)in N];AK=[(2.**A,2.**B)for(A,B)in N];m=1<<L(f);o=A0(b'\x01')*(m+1);o[:2]=AB
	for U in A(2,L(m**.5)+1):
		if o[U]:o[U*U::U]=b'\x00'*((m-U*U)//U+1)
	AL=[A for A in A(2,m+1)if o[A]];AM=[]
	for l in A(0,C(AL),256):
		AN=AL[l:l+256];AO=1
		for U in AN:AO*=U
		AM.append((AO,AN))
	AP=ctx(Z);Ah=random.Random(20261123+Z);Ai,Aj,Ak,Al,Am,An,Ao=2.**H,2.**P,2.**AF,2.**f,2.**V,2.**y,2.**z
	def AQ(nums):
		K=1
		for E in nums:K*=E
		L=[]
		for(d,e)in AM:
			M=J.gcd(K,d)
			if M>1:L+=[A for A in e if M%A==0]
		O=P=Q=0;R=S=T=G;U=[0]*C(N);V=[G]*C(N)
		for E in nums:
			F=log2(E);R+=AH(a(F));S+=Ae(ceil(F));T+=Af(a(F))
			for D in A(C(N)):V[D]+=Ag[D](a(F))
			X=Y=H=E;Z=b=0;c=[E]*C(N)
			for B in L:
				if H%B==0:
					while H%B==0:
						H//=B
						if B<=Ai:X//=B
						if B<=An:Y//=B
						for D in A(C(N)):
							if B<=AK[D][0]:c[D]//=B
						if B>Aj:
							if B<=Ak:Z+=1
							elif B<=Al:b+=1
			if X<=Am:
				O+=1
				if Y<=Ao:Q+=1
				I=True
				for D in A(C(N)):
					I=I and c[D]<=AK[D][1]
					if I:U[D]+=1
				if H==1 and Z<=W and b<=1:P+=1
		return O,R,P,S,Q,T,U,V
	A5=[];A6=[];A7=[];A8=[];A9=[];AA=[];AR=AS=AT=AU=0;p=[0]*C(N);d=[G]*C(N)
	for h in A(n_lat):
		Ap=lattice_e(AP,h+1);AV=n();q=[]
		for e in cands(Ap):
			if E(I(A)for A in e[:6]).bit_length()>=128 or E(I(A)for A in e[6:]).bit_length()>=160:continue
			r=ng(AP,e)
			if r==0:continue
			Aq=r not in AV;AV.add(r)
			if Aq and M.is_ideal_primitive_oh(e[:6],e[6:]):q.append(r)
		AU+=C(q);Ar,As,At,Au,Av,Aw,Ax,Ay=AQ(q);A5.append(Ar);A6.append(As);A7.append(At);A8.append(Au);A9.append(Av);AA.append(Aw)
		for s in A(C(N)):p[s]+=Ax[s];d[s]+=Ay[s]
		Az,t,A_,t,B0,t,t,t=AQ([Ah.randrange(E(2,L(A*.99)),L(A*1.01)+2)for A in q]);AR+=Az;AS+=A_;AT+=B0
	AW=B(A5)/B(A6);B1=B(A7)/B(A8);AC=B(A9)/B(AA);AX=[X(gate=A+2,b_mid=N[A][0],tau=N[A][1],obs=p[A],mod=D(d[A],2),obs_vs_mod=D(p[A]/d[A],4)if d[A]>0 else G,ok=p[A]<=d[A])for A in A(C(N))];AY=all(A['ok']for A in AX);return X(u=Z,lattices=n_lat,kept=AU,x_ea=D(H,2),tau=V,b_mid=y,tau2=z,LB=P,L_mid=D(AF,2),L_top=f,surv_obs=B(A5),surv_ctrl=AR,surv_mod=D(B(A6),1),surv_vs_mod=D(AW,4),g2_obs=B(A9),g2_ctrl=AT,g2_mod=D(B(AA),1),g2_vs_mod=D(AC,4),g2_vs_d2_mod=D(AC/2.,4),use_obs=B(A7),use_ctrl=AS,use_mod=D(B(A8),1),use_vs_mod=D(B1,4),cascade_6g=AX,cascade_6g_ok=AY,ok=AW<=F and AC<=F and AY)