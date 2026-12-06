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
		l=k(e,j);g=n();_ns=[]
		for S in cands(l):
			if E(I(A)for A in S[:6]).bit_length()>=128 or E(I(A)for A in S[6:]).bit_length()>=160:continue
			U=ng(e,S)
			if U==0:continue
			m=U not in g;g.add(U)
			if not m or not M.is_ideal_primitive_oh(S[:6],S[6:]):continue
			_ns.append(U)
		_gl=J.gcd(i,J.prod(_ns))if _ns else 1;O=[]
		for U in _ns:
			V=U;P=J.gcd(_gl,V);h=1
			while P>1:
				while V%P==0:V//=P;h*=P
				P=J.gcd(P,V)
			O.append(log2(h))
		a+=C(O);f+=B(O);R.append(B(O)/C(O));Z.append(B(2.**(.08*A)for A in O)/C(O))
	b=f/a;o=J.sqrt(B((A-b)**2 for A in R)/(C(R)-1)/C(R))if C(R)>1 else G;return X(lattices=K(js),kept_norms=a,band_bits=[16,L(D(log2(Q)))],mean=D(b,4),se=D(o,4),e_unif=D(c,4),alpha_med=D(c-b,4),moment_008_ratio=D(B(Z)/C(Z)/d,4),ok=True)
def joint_ea_mini_audit(u_val=-3,n_lat=60):
	c=u_val;import functools as p;from math import log1p as q,floor as d,ceil,sqrt
	N,e,r,V,Z,s,U=(7.2,7.2*174./59.,87,13,96,2,76.)if c==-3 else(10.6,10.6*174./59.,87,13,96,2,98.)
	_gsk=((23,62.),(60,42.))if c==-3 else((23,76.),(60,56.))
	def Y(a,b):
		A_=[G]*(C(a)+C(b)-1)
		for D_,B_ in T(a):
			if B_:
				for E_,F_ in T(b):A_[D_+E_]+=B_*F_
		return A_
	import fd_bounds as _FB;Q=(e-N)/Z;_gs=tuple((N+k_*Q,t_)for k_,t_ in _gsk);AC,_Edf=_FB.df_sg(N,e,r,V,Z,s,U,_gsk)
	H=N+s*Q;AE=N+r*Q
	@p.lru_cache(O)
	def Aa(m):
		E_=G
		for D_,H_ in AC.items():
			I_=j(C(H_)-1,d((m-D_*_Edf-D_*N)/_Edf))+1
			if I_<=0:continue
			E_+=B(H_[a]*(M.rho((m-D_*N-a*_Edf+DESC.ALPHA_G)/N)if m-D_*N-a*_Edf+DESC.ALPHA_G>0 else F)for a in A(I_))
		return E_
	@p.lru_cache(O)
	def AF(m,tau):
		if m<=tau:return F
		if tau<=H:return M.rho(m/H)if m>0 else F
		J_=64;C_=(tau-H)/J_;Q_=[q(C_/(H+a*C_))for a in A(J_)];I_=[F];K_=M.rho(m/H)if m>0 else F
		for D_ in A(1,L(tau//H)+1):
			I_=[a/D_ for a in Y(I_,Q_)]
			for N_,O_ in T(I_):
				if O_ and D_*H+N_*C_<=tau+1e-09:P_=E(m-D_*H-(N_+D_)*C_,G)/H;K_+=O_*(F if P_<=F else M.rho(P_))
		return j(F,K_)
	AG=lambda m:AF(m,U);_ng=C(_gs);_jts=[]
	for(_bt,_tt)in _gs:
		AH=48;z=(_bt-H)/AH;Ab=[q(z/(H+a*z))*1.0001 for a in A(AH)];A1={G:F};A2=[F]
		for W in A(1,L(U//H)+2):
			A2=[a/W for a in Y(A2,Ab)]
			for Ac,AI in T(A2):
				if AI>1e-12:
					A3=D((W*H+Ac*z)*2.)/2.
					if A3<=U:A1[A3]=A1.get(A3,G)+AI
		_jts.append((_bt,_tt,K(A1.items())))
	@p.lru_cache(O)
	def _Ag(ix,m):
		_p=AG(m)if ix==0 else _Ag(ix-1,m);_bt,_tt,_ad=_jts[ix]
		return j(_p,B(b*AF(m-j(U,a+.5),j(U-a,_tt))for a,b in _ad))
	def _bf(n_):
		if n_%2==0:return 2
		for cc in(1,3,5,7,11,13,17,19,23):
			yy=2;rr=qq=gg=1
			while gg==1:
				xx=yy
				for _ in A(rr):yy=(yy*yy+cc)%n_
				kk=0
				while kk<rr and gg==1:
					ys=yy;lm=j(128,rr-kk)
					for _ in A(lm):yy=(yy*yy+cc)%n_;qq=qq*I(xx-yy)%n_
					gg=J.gcd(qq,n_);kk+=lm
				rr<<=1
			if gg==n_:
				while True:
					ys=(ys*ys+cc)%n_;gg=J.gcd(I(xx-ys),n_)
					if gg>1:break
			if 1<gg<n_:return gg
		return n_
	def _ff(n_):
		fs=[];st=[n_]
		while st:
			xx=st.pop()
			if xx==1:continue
			if M._isp(xx):fs.append(xx);continue
			dd=_bf(xx);st.append(dd);st.append(xx//dd)
		return fs
	Ag,Ah,Ai,Aj,Ak=2.**H,2.**N,2.**AE,2.**e,2.**U;_gb=[(2.**a,2.**b)for a,b in _gs]
	k=E(1<<16,L(_gb[0][0])+1);l=A0(b'\x01')*(k+1);l[:2]=AB
	for S in A(2,L(k**.5)+1):
		if l[S]:l[S*S::S]=b'\x00'*((k-S*S)//S+1)
	AJ=[a for a in A(2,k+1)if l[a]]
	def _mp(ps):
		ou=[]
		for i in A(0,C(ps),64):
			ch=ps[i:i+64];pr=1
			for S in ch:pr*=S
			ou.append((pr,ch))
		return ou
	AK0=_mp([a for a in AJ if a<=Ag]);AK1=_mp([a for a in AJ if Ag<a<=_gb[0][0]]);AK2=_mp([a for a in AJ if _gb[0][0]<a<=j(k,_gb[1][0])])
	AN=ctx(c);Af=random.Random(20261123+c)
	def AO(nums):
		E_=1
		for b_ in nums:E_*=b_
		F0=[]
		for T_,U_ in AK0:
			H_=J.gcd(E_,T_)
			if H_>1:F0+=[a for a in U_ if H_%a==0]
		I_=K_=0;M_=N_=G;_go=[0]*_ng;_gm=[G]*_ng;g0s=[]
		for b_ in nums:
			D_=log2(b_);M_+=AG(d(D_));N_+=Aa(ceil(D_))
			for ix in A(_ng):_gm[ix]+=_Ag(ix,d(D_))
			P_=b_;R0=0
			for a in F0:
				if P_%a==0:
					while P_%a==0:
						P_//=a
						if a>Ah:R0+=1
			if P_<=Ak:I_+=1;g0s.append((P_,R0))
		if g0s:
			E1=1
			for P_,_ in g0s:E1*=P_
			F1=[]
			for T_,U_ in AK1:
				H_=J.gcd(E1,T_)
				if H_>1:F1+=[a for a in U_ if H_%a==0]
			g1s=[]
			for P_,R0 in g0s:
				q1=P_;R1=R0
				for a in F1:
					if q1%a==0:
						while q1%a==0:q1//=a;R1+=1
				if q1<=_gb[0][1]:_go[0]+=1;g1s.append((q1,R1))
			if g1s:
				E2=1
				for q1,_ in g1s:E2*=q1
				F2=[]
				for T_,U_ in AK2:
					H_=J.gcd(E2,T_)
					if H_>1:F2+=[a for a in U_ if H_%a==0]
				for q1,R1 in g1s:
					q2=q1;R2=R1
					for a in F2:
						if q2%a==0:
							while q2%a==0:q2//=a;R2+=1
					S2=0;ok_=True
					for fp in _ff(q2):
						if fp<=_gb[1][0]:q2//=fp
						if fp<=Ai:R2+=1
						elif fp<=Aj:S2+=1
						else:ok_=False
					if q2<=_gb[1][1]:
						_go[1]+=1
						if ok_ and R2<=V and S2<=1:K_+=1
		return I_,M_,K_,N_,_go,_gm
	A4=[];A5=[];A6=[];A7=[];_GO=[0]*_ng;_GM=[G]*_ng;_GC=[0]*_ng;AP=AQ=AS=0
	for W in A(n_lat):
		An=lattice_e(AN,Af.randrange(1,AN['r']));AT=n();m=[]
		for b in cands(An):
			if E(I(a)for a in b[:6]).bit_length()>=128 or E(I(a)for a in b[6:]).bit_length()>=160:continue
			o=ng(AN,b)
			if o==0:continue
			Ao=o not in AT;AT.add(o)
			if Ao and M.is_ideal_primitive_oh(b[:6],b[6:]):m.append(o)
		AS+=C(m);Ap,Aq,Ar,As,_go,_gm=AO(m);A4.append(Ap);A5.append(Aq);A6.append(Ar);A7.append(As)
		for ix in A(_ng):_GO[ix]+=_go[ix];_GM[ix]+=_gm[ix]
		Av,_,Aw,_,_gc,_=AO([Af.randrange(E(2,L(a*.99)),L(a*1.01)+2)for a in m]);AP+=Av;AQ+=Aw
		for ix in A(_ng):_GC[ix]+=_gc[ix]
	AU=B(A4)/B(A5);Um=B(A7);Uo=B(A6);Ay=Uo/Um;_se=sqrt(B((A6[i]-Ay*A7[i])**2 for i in A(n_lat))*n_lat/E(1,n_lat-1))/E(1e-30,Um);_lo95=Ay-1.96*_se;_gr=[D(_GO[ix]/_GM[ix],4)for ix in A(_ng)];_gok=all(a<=F for a in _gr);_inv_ba=F/DESC.BA;_uok=Uo>=8 and Ay>=_inv_ba and _lo95>=_inv_ba
	return X(u=c,sampling='iid_uniform_random_e_in_1_to_r_minus_1',lattices=n_lat,kept=AS,x_ea=D(H,2),tau=U,LB=N,L_mid=D(AE,2),L_top=D(e,3),ratio_top_base=D(e/N,4),V_A_factors=V,n_inter_gates=_ng,inter_gates=[X(b=D(_gs[ix][0],2),tau=_gs[ix][1],obs=_GO[ix],ctrl=_GC[ix],mod=D(_GM[ix],1),obs_vs_mod=_gr[ix],obs_vs_d2_mod=D(_gr[ix]/2.,4))for ix in A(_ng)],surv_obs=B(A4),surv_ctrl=AP,surv_mod=D(B(A5),1),surv_vs_mod=D(AU,4),g2_obs=_GO[-1],g2_ctrl=_GC[-1],g2_mod=D(_GM[-1],1),g2_vs_mod=_gr[-1],g2_vs_d2_mod=D(_gr[-1]/2.,4),use_obs=Uo,use_ctrl=AQ,use_mod=D(Um,2),use_vs_mod=D(Ay,4),use_se=D(_se,4),use_lo95_vs_mod=D(_lo95,4),min_use_ratio_req=D(_inv_ba,4),use_ok=_uok,ok=AU<=F and _gok and _uok)

def _brent(n,lim=15000):
	if n%2==0:return 2
	for c in(1,3,5,7):
		y=2;g=r=q=1;it=0
		while g==1 and it<lim:
			x=y
			for _ in A(r):y=(y*y+c)%n
			k=0
			while k<r and g==1 and it<lim:
				ys=y;st=j(128,r-k)
				for _ in A(st):y=(y*y+c)%n;q=q*I(x-y)%n
				g=J.gcd(q,n);k+=st;it+=st
			r<<=1
		if g==n:
			while 1:
				ys=(ys*ys+c)%n;g=J.gcd(I(x-ys),n)
				if g>1:break
		if 1<g<n:return g
	return 0
def _fs(n,mp):
	rs=[];st=[n]
	while st:
		v=st.pop()
		if v<=1:continue
		if M._isp(v):
			if v>mp:return False,()
			rs.append(v);continue
		d=_brent(v,30000 if v<=mp else 15000)
		if d<=1 or d==v:return False,()
		st.append(d);st.append(v//d)
	return True,rs
_SC=O
def matched_9g_accept_audit(u_val=-3,n_lat=80):
	global _SC;import functools as p,fd_bounds as FB;from math import floor as d,ceil,sqrt
	N,e,r,V,Z,s,U=(13.,38.4,87,13,96,2,58.)if u_val==-3 else(16.,47.2,87,13,96,2,75.)
	Q=(e-N)/Z;gk=tuple((E(s+1,j(r-1,round(a/87.*r))),D(b/1340.*U,2))for a,b in DESC.BOOT_SG_GATES);gs=tuple((N+a*Q,b)for a,b in gk);W9,E9=FB.df_sg(N,e,r,V,Z,s,U,gk);W1,E1=FB.df_sg(N,e,r,V,Z,s,U,())
	@p.lru_cache(O)
	def Aa(m,fg=1):
		W_,E_=(W9,E9)if fg else(W1,E1);t=G
		for k,ar in W_.items():
			l=j(C(ar)-1,d((m-k*E_-k*N)/E_))+1
			for ix in A(E(0,l)):
				v=ar[ix]
				if v:rm=m-k*N-ix*E_+DESC.ALPHA_G;t+=v*(M.rho(rm/N)if rm>0 else F)
		return t
	if _SC is O:
		k_=1<<17;sv=A0(b'\x01')*(k_+1);sv[:2]=AB
		for S in A(2,L(k_**.5)+1):
			if sv[S]:sv[S*S::S]=b'\x00'*((k_-S*S)//S+1)
		ps=[a for a in A(2,k_+1)if sv[a]];_SC=[]
		for i in A(0,C(ps),256):
			ch=ps[i:i+256];pr=1
			for S in ch:pr*=S
			_SC.append((pr,ch))
	AN=ctx(u_val);H=N+s*Q;AE=N+r*Q;Ag,Ah,Ai,Aj,Ak=2.**H,2.**N,2.**AE,2.**e,2.**U;gb=[(2.**a,2.**b)for a,b in gs];rng=random.Random(20261206+u_val);o9=[];m9=[];o1=[];m1=[];c9=[];c1=[];kp=0
	for _ in A(n_lat):
		An=lattice_e(AN,rng.randrange(1,AN['r']));AT=n();ns=[]
		for b in cands(An):
			if E(I(a)for a in b[:6]).bit_length()>=128 or E(I(a)for a in b[6:]).bit_length()>=160:continue
			o=ng(AN,b)
			if o and o not in AT:
				AT.add(o)
				if M.is_ideal_primitive_oh(b[:6],b[6:]):ns.append(o)
		kp+=C(ns)
		def ev(nums):
			Pa=1
			for b_ in nums:Pa*=b_
			ps=[]
			for pr,ch in _SC:
				g_=J.gcd(Pa,pr)
				if g_>1:ps+=[a for a in ch if g_%a==0]
			k9=k1=0;s9=s1=G
			for b_ in nums:
				D_=log2(b_);s9+=Aa(ceil(D_),1);s1+=Aa(ceil(D_),0);P_=rm=b_;fs=[]
				for a in ps:
					while rm%a==0:
						rm//=a;fs.append(a)
						if a<=Ag:P_//=a
				if P_>Ak:continue
				if rm>1:
					oks,fb=_fs(rm,L(Aj))
					if not oks:continue
					fs.extend(fb)
				P_=b_;qs=[b_]*C(gs);R_=S_=0;bb=0
				for a in fs:
					if a<=Ag:P_//=a
					for ix in A(C(gs)):
						if a<=gb[ix][0]:qs[ix]//=a
					if a>Aj:bb=1
					elif a>Ai:S_+=1
					elif a>Ah:R_+=1
				if not bb and P_<=Ak and R_<=V and S_<=1:
					k1+=1
					if all(qs[ix]<=gb[ix][1]for ix in A(C(gs))):k9+=1
			return k9,s9,k1,s1
		k9,s9,k1,s1=ev(ns);kc9,_,kc1,_=ev([rng.randrange(E(2,L(a*.99)),L(a*1.01)+2)for a in ns]);o9.append(k9);m9.append(s9);o1.append(k1);m1.append(s1);c9.append(kc9);c1.append(kc1)
	s9o,s9m,s1o,s1m,s9c,s1c=B(o9),B(m9),B(o1),B(m1),B(c9),B(c1);r9=s9o/s9m;br=random.Random(42);bt=sorted(B(o9[br.randrange(n_lat)]for _ in A(n_lat))/s9m for _ in A(2000));lo,hi=bt[50],bt[1949];_ib=F/DESC.BA
	return X(u=u_val,sampling='iid_uniform_random_e_in_1_to_r_minus_1',lattices=n_lat,kept=kp,LB=N,L_top=e,cap_A=V,ratio_Ltop_LB=D(e/N,3),tau1=U,tau1_over_LB=D(U/N,3),n_gates=1+C(gs),use_9g_obs=s9o,use_9g_ctrl=s9c,use_9g_mod=D(s9m,2),use_9g_obs_vs_mod=D(r9,4),use_9g_obs_vs_ctrl=D(s9o/E(1,s9c),4),use_9g_boot_ci95=[D(lo,4),D(hi,4)],min_ratio_req=D(_ib,4),use_1g_obs=s1o,use_1g_ctrl=s1c,use_1g_mod=D(s1m,2),ret_9g_vs_1g_obs=D(s9o/E(1,s1o),4),ret_9g_vs_1g_ctrl=D(s9c/E(1,s1c),4),ret_9g_vs_1g_mod=D(s9m/s1m,4),scope='miniature_corroboration_only_prod_transfer_via_H_EB1_and_prod_df_sg_bridge',ok=bool(s9o>=20 and r9>=_ib and lo>=_ib))
def prod_df_sg_bridge_audit(n_mc=20000):
	import fd_bounds as FB;from math import floor as d,log,factorial,sqrt
	b,n,kA,t1=59.,174.,13,1340.;ms_r={}
	for ms in(96,192):
		sc=ms//96;W,E_=FB.df_sg(b,n,87*sc,kA,ms,2*sc,t1,tuple((k*sc,t)for k,t in DESC.BOOT_SG_GATES))
		ms_r[ms]={m:B(v*(M.rho((m-k*b-ix*E_+DESC.ALPHA_G)/b)if m-k*b-ix*E_+DESC.ALPHA_G>0 else F)for k,ar in W.items()for ix,v in T(ar[:E(0,j(C(ar)-1,d((m-k*E_-k*b)/E_))+1)])if v)for m in(1800,1850,1900)}
	out=X(params=X(LB=b,L_top=n,cap_A=kA,tau1=t1,n_gates=9),df96_over_df192={str(m):D(ms_r[96][m]/ms_r[192][m],5)for m in(1800,1850,1900)})
	ok=all(ms_r[96][m]<ms_r[192][m]for m in(1800,1850,1900))
	if n_mc>0:
		Lam=log(n/b);nA=b+87*(n-b)/96.;xea=b+2*(n-b)/96.;gc=[(b+k*(n-b)/96.,t)for k,t in DESC.BOOT_SG_GATES];wt=[Lam**k/factorial(k)for k in A(15)];rn=n/b;rng=random.Random(20261206);s9={m:G for m in(1800,1850,1900)};s9q={m:G for m in(1800,1850,1900)};s1={m:G for m in(1800,1850,1900)}
		for _ in A(n_mc):
			xs=[b*(rn**rng.random())for _ in A(14)]
			for K_ in A(15):
				sub=xs[:K_];nb=B(1 for x in sub if x>nA)
				if nb>1 or K_-nb>kA:continue
				if B(x for x in sub if x>xea)>t1:continue
				ok9=all(B(x for x in sub if x>c_)<=t_ for c_,t_ in gc);sx=B(sub);wk=wt[K_]
				for m in(1800,1850,1900):
					rm=m-sx+DESC.ALPHA_G;v=wk*(M.rho(rm/b)if rm>0 else F);s1[m]+=v
					if ok9:s9[m]+=v;s9q[m]+=v*v
		mc={}
		for m in(1800,1850,1900):
			mu=s9[m]/n_mc;se=sqrt(E(G,s9q[m]/n_mc-mu*mu)/n_mc);rat=mu/ms_r[96][m];mc[str(m)]=X(cont_over_df96=D(rat,3),se_rel=D(se/mu,4),cont_9g_over_1g=D(mu/(s1[m]/n_mc),4));ok&=rat>=1.75
		out['cont_mc']=mc;out['n_mc']=n_mc
	out['ok']=bool(ok);return out
