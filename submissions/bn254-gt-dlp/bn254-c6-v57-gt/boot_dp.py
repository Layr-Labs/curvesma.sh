A1=b'\x00\x00'
d='seed0'
c='s16'
b='little'
a='boot_s16.b85'
A0=bytearray
V='n'
U=False
n=set
X=dict
N=zip
T=enumerate
J='rec'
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
import base64 as e,json,lzma,math as H,random
from math import log2
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
f=20261123
W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
R={}
def ctx(u=O,full=U):
	C=full;u=M.U_BN254 if u is O else u
	if u in R and not C:return R[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;E=36*u**4+36*u**3+18*u**2+6*u+1;B,H=M._pmul_h,M._pinv_h;U=M.W_COEFFS;J=H([-((u+1)*j+(2 if i==0 else 0))%A for(i,j)in T(U)],A)
	def F(x,y):return[(k+l)%A for(k,l)in N(B(x[0],y[0],A),B(B(x[1],y[1],A),J,A))],[(m+o)%A for(m,o)in N(B(x[0],y[1],A),B(x[1],y[0],A))]
	def V(x):C=H([(p-q)%A for(p,q)in N(B(x[0],x[0],A),B(B(x[1],x[1],A),J,A))],A);return B(x[0],C,A),B([-r%A for r in x[1]],C,A)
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
def lattice(c,j):return lattice_e(c,random.Random(f+j).randrange(1,c['r']))
def lattice_e(c,e):
	C=c['p'];G,K=M._pmul_h,M._pinv_h;L=M.ZK_NUM;H=c['pw'](c['gg'],e);I=G(H[1],K(H[0],C),C);E=[[C if j==6+i else 0 for j in A(12)]for i in A(6)]
	for J in A(6):
		N=G(I,[l*c['i3']%C for l in L[J]],C);D=[1 if k==J else 0 for k in A(6)]
		for O in A(6):F=B(W[O][A]*N[A]for A in A(6))%C;D.append(F-C if F>C//2 else F)
		E.append(D)
	DESC.bareiss_lll_12d(E,c['G6'],c['wa'],c['wb'],U,11,40,(9,10))
	for D in E:assert M._pmul_h(I,Y(D[:6],C),C)==Y(D[6:],C)
	return E
def Y(v,p):return[B(v[A]*M.ZK_NUM[A][i]for A in A(6))*pow(3,-1,p)%p for i in A(6)]
def cands(B):return[B[i]for i in A(12)]+[[m+l*o for(m,o)in N(B[j],B[k])]for j in A(12)for k in A(j+1,12)for l in(1,-1)]
def ng(c,v):D,J,C=M.ZK_NUM,M.W_COEFFS,M._mh_int;E=[B(v[A]*D[A][i]for A in A(6))for i in A(6)];F=[B(v[6+A]*D[A][j]for A in A(6))for j in A(6)];G=C(E,E);K=C(J,G);L=C(F,F);H=I(M._norm_Kh_exact([(c['u']+1)*K[k]+2*G[k]+L[k]for k in A(6)]));assert H%9**6==0;return H//9**6
Q=[O]
def s16(N):
	if Q[0]is O:
		B=K(M._primes_upto(1<<16))
		while C(B)>1:B=[B[i]*B[i+1]if i+1<C(B)else B[i]for i in A(0,C(B),2)]
		Q[0]=B[0]
	E=N;D=H.gcd(Q[0],E);F=1
	while D>1:
		while E%D==0:E//=D;F*=D
		D=H.gcd(D,E)
	return log2(F)
def sample(j,u=O):
	K=ctx(u);L=n();B=[];O=0
	for(R,G)in T(cands(lattice(K,j))):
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
			J=H.gcd(B[Q][3],B[U][3])
			if J>1:
				J=g(J)
				if J>1:P+=1;N=E(N,J.bit_length())
	return[C(L),O,[i[0]for i in B],[k[1]for k in B],[P,N],[l[2]for l in B]]
def g(g):
	s16(1);A=H.gcd(Q[0],g)
	while A>1:
		while g%A==0:g//=A
		A=H.gcd(A,g)
	return g
def gate_norm_bits():
	from fractions import Fraction as D;F=[[D(k,3)for k in i]for i in M.ZK_NUM]
	def J(a,b):
		B=[D(0)]*11
		for F in A(6):
			for C in A(6):B[F+C]+=a[F]*b[C]
		for E in A(10,5,-1):
			G=B[E]
			if G:
				for C in A(6):B[E-6+C]-=G*M.H_COEFFS[C]
				B[E]=D(0)
		return B[:6]
	G=lambda q:[L(B(W[o][A]*(3*q[A])for A in A(6)))//3 for o in A(6)];C=[[G(J(F[j],F[l]))for l in A(6)]for j in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));N=H.sqrt(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));O=G([D(m)for m in M.W_COEFFS]);P=E(B(I(B(O[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(log2(N)+log2(((M.U_BN254+1)*P+2.)*2.**256+2.**320)+log2(K))
def h(name,raw):
	R,X,F=lzma.decompress(e.b85decode(raw)).partition(b'\n');E=json.loads(R);C=E[V];K=F[:C];H=B(K)
	if name==a:
		M=F[C:C+2*H];D=0;N=[]
		for G in K:N.append([L.from_bytes(M[2*(D+i):2*(D+i)+2],b)+E['v0']for i in A(G)]);D+=G
		return{c:N}
	S=F[C:2*C];T=F[2*C:3*C];U=F[3*C:3*C+H];M=F[3*C+H:3*C+3*H];D=0;O=[]
	for I in A(C):
		G=K[I];P=0;Q=[]
		for W in U[D:D+G]:P+=W;Q.append(P)
		O.append([S[I]+E['a0'],T[I]+E['a1'],Q,[L.from_bytes(M[2*(D+j):2*(D+j)+2],b)+E['v0']for j in A(G)],E['xy'][I]]);D+=G
	return{d:E[d],V:C,J:O}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:
		A=Z('boot_dp.b85');D=Z(a)[c];assert C(D)==C(A[J])==A[V]
		for(B,E)in N(A[J],D):assert C(E)==C(B[2])==C(B[3]);B.append(E)
		S[0]=A
	return S[0]
def replay(js,full=U):
	if full:ctx(full=True)
	B=load();A=[i for i in js if sample(i)!=B[J][i]];return X(replayed=K(js),mismatches=A,generator_recomputed=full,ok=not A)
def alpha16(S=O):S=S or load();L=[B(i[5])/1e2 for i in S[J]];F=[C(j[5])for j in S[J]];A=C(L);I=B(L)/B(F);R=B(F)/A;T=H.sqrt(B((A-I*B)**2 for(A,B)in N(L,F))/(A-1)/A)/R;O=B(log2(A)/(A-1)for A in M._primes_upto(1<<16));W=.08;G=[[2.**(W*o/1e2)for o in k[5]]for k in S[J]];K=B(F);P=B(map(B,G))/K;U=[(B(l)**2-B(A*A for A in l))/P**2 for l in G];Q=[C(m)*(C(m)-1)for m in G];V=B(U)/B(Q);Y=H.sqrt(B((A-V*B)**2 for(A,B)in N(U,Q))/(A-1)/A)/(B(Q)/A);Z=((K*P)**2-B(B(A)**2 for A in G))/P**2/(K*K-B(C(A)**2 for A in G));a=B(A[4][0]for A in S[J]);b=B(C(A[5])*(C(A[5])-1)//2 for A in S[J]);return X(kept_pairs=b,kept_pairs_sharing_a_prime_above_2_16=a,max_shared_rough_bits=E(A[4][1]for A in S[J]),kept=B(F),lattices=A,mean_kept=D(R,3),mean_s16=D(I,4),se_lattice=D(T,4),e_uniform=D(O,4),alpha_emp=D(O-I,4),alpha_emp_plus_3se=D(O-I+3*T,4),pair_moment_k008_within_lattice=D(V,4),pair_moment_k008_within_se=D(Y,4),pair_moment_k008_between_lattices=D(Z,4))
def rough_med_audit(js,max_p=1<<20):
	Q=max_p;T=A0(b'\x01')*(Q+1);T[:2]=A1
	for N in A(2,L(Q**.5)+1):
		if T[N]:T[N*N::N]=b'\x00'*((Q-N*N)//N+1)
	W=[o for o in A((1<<16)+1,Q+1)if T[o]];J=K(W)
	while C(J)>1:J=[J[p]*J[p+1]if p+1<C(J)else J[p]for p in A(0,C(J),2)]
	i=J[0];c=B(log2(A)/(A-F)for A in W);d=F
	for Y in W:d*=(F-F/Y)/(F-Y**.08/Y)
	e=ctx();R=[];Z=[];a=0;f=G
	for j in js:
		k=lattice(e,j);g=n();O=[]
		for S in cands(k):
			if E(I(A)for A in S[:6]).bit_length()>=128 or E(I(A)for A in S[6:]).bit_length()>=160:continue
			U=ng(e,S)
			if U==0:continue
			l=U not in g;g.add(U)
			if not l or not M.is_ideal_primitive_oh(S[:6],S[6:]):continue
			V=U;P=H.gcd(i,V);h=1
			while P>1:
				while V%P==0:V//=P;h*=P
				P=H.gcd(P,V)
			O.append(log2(h))
		a+=C(O);f+=B(O);R.append(B(O)/C(O));Z.append(B(2.**(.08*A)for A in O)/C(O))
	b=f/a;m=H.sqrt(B((A-b)**2 for A in R)/(C(R)-1)/C(R))if C(R)>1 else G;return X(lattices=K(js),kept_norms=a,band_bits=[16,L(D(log2(Q)))],mean=D(b,4),se=D(m,4),e_unif=D(c,4),alpha_med=D(c-b,4),moment_008_ratio=D(B(Z)/C(Z)/d,4),ok=True)
def joint_ea_mini_audit(u_val=-3,n_lat=60):
	c=u_val;import functools as A2;from math import log1p as A3,floor as o,ceil,sqrt;J,d,p,U,Y,q,W,BM,T2=(14.,2e1,72,4,96,16,64.,17.5,44.)if c==-3 else(16.,21.,72,4,96,16,8e1,19.,55.)
	def Z(a,b):
		A=[G]*(C(a)+C(b)-1)
		for(D,B)in T(a):
			if B:
				for(E,F)in T(b):A[D+E]+=B*F
		return A
	P=(d-J)/Y;r=[A3(P/(J+aa*P))for aa in A(Y)];AK=[r[ab]if ab<q else G for ab in A(Y)];AL=[r[ac]if q<=ac<p else G for ac in A(Y)];AM=[r[ad]if ad>=p else G for ad in A(Y)];s=[[F]];e=[[F]]
	for V in A(1,U+1):s.append([ah/V for ah in Z(s[-1],AK)]);e.append([ai/V for ai in Z(e[-1],AL)])
	A4={}
	for N in A(U+2):
		t=o((W+1e-09-N*J)/P-N)
		if t<0:continue
		A5=e[N][:t+1]if N<=U else[];a=Z(e[N-1],AM)[:t+1]if N>=1 else[]
		for f in A(U-N+2):
			Q=K(A5)if A5 and f<=U-N else[]
			if a and f<=U-N+1:
				if not Q:Q=K(a)
				else:AN=E(C(Q),C(a));Q=[(Q[am]if am<C(Q)else G)+(a[am]if am<C(a)else G)for am in A(AN)]
			if not Q or not any(Q):continue
			u=Z(s[f],Q);g=A4.setdefault(f+N,[])
			if C(g)<C(u):g.extend([G]*(C(u)-C(g)))
			for(h,AO)in T(u):g[h]+=AO
	R=J+q*P;A6=J+p*P
	@A2.lru_cache(O)
	def AP(m):
		E=G
		for(D,H)in A4.items():
			I=min(C(H)-1,o((m-D*P-D*J)/P))+1
			if I<=0:continue
			E+=B(H[A]*(M.rho((m-D*J-A*P+DESC.ALPHA_G)/J)if m-D*J-A*P+DESC.ALPHA_G>0 else F)for A in A(I))
		return E
	@A2.lru_cache(O)
	def PS(m,tau):
		if m<=tau:return F
		if tau<=R:return M.rho(m/R)if m>0 else F
		A7=64;i=(tau-R)/A7;AQ=[A3(i/(R+ae*i))for ae in A(A7)];v=[F];res=M.rho(m/R)if m>0 else F
		for V in A(1,L(tau//R)+1):
			v=[ag/V for ag in Z(v,AQ)]
			for(aj,ak)in T(v):
				if ak and V*R+aj*i<=tau+1e-09:dm=E(m-V*R-(aj+V)*i,G)/R;res+=ak*(F if dm<=F else M.rho(dm))
		return min(F,res)
	AR=lambda m:PS(m,W);nb=48;db=(BM-R)/nb;Pb=[A3(db/(R+ae*db))*1.0001 for ae in A(nb)];u2={G:F};cu=[F]
	for V in A(1,L(W//R)+2):
		cu=[ag/V for ag in Z(cu,Pb)]
		for(aj,ak)in T(cu):
			if ak>1e-12:
				u_=D((V*R+aj*db)*2.)/2.
				if u_<=W:u2[u_]=u2.get(u_,G)+ak
	ui=K(u2.items())
	@A2.lru_cache(O)
	def AT2(m):return min(AR(m),B(w_*PS(m-min(W,u_+.5),min(W-u_,T2))for(u_,w_)in ui))
	j=1<<L(d);k=A0(b'\x01')*(j+1);k[:2]=A1
	for S in A(2,L(j**.5)+1):
		if k[S]:k[S*S::S]=b'\x00'*((j-S*S)//S+1)
	A9=[af for af in A(2,j+1)if k[af]];AA=[]
	for h in A(0,C(A9),256):
		AB=A9[h:h+256];AC=1
		for S in AB:AC*=S
		AA.append((AC,AB))
	AD=ctx(c);AS=random.Random(20261123+c);AT,AU,AV,AW,AX,ABM,AT2V=2.**R,2.**J,2.**A6,2.**d,2.**W,2.**BM,2.**T2
	def AE(nums):
		D=1
		for B in nums:D*=B
		E=[]
		for(Q,R)in AA:
			F=H.gcd(D,Q)
			if F>1:E+=[an for an in R if F%an==0]
		I=J=I2=0;K=L=K2=G
		for B in nums:
			M=log2(B);K+=AR(o(M));L+=AP(ceil(M));K2+=AT2(o(M));N=N2=C=B;O=P=0
			for A in E:
				if C%A==0:
					while C%A==0:
						C//=A
						if A<=AT:N//=A
						if A<=ABM:N2//=A
						if A>AU:
							if A<=AV:O+=1
							elif A<=AW:P+=1
			if N<=AX:
				I+=1
				if N2<=AT2V:I2+=1
				if C==1 and O<=U and P<=1:J+=1
		return I,K,J,L,I2,K2
	w=[];x=[];y=[];z=[];w2=[];x2=[];AF=AG=AF2=AH=0
	for V in A(n_lat):
		AY=lattice_e(AD,V+1);AI=n();l=[]
		for b in cands(AY):
			if E(I(A)for A in b[:6]).bit_length()>=128 or E(I(A)for A in b[6:]).bit_length()>=160:continue
			m=ng(AD,b)
			if m==0:continue
			AZ=m not in AI;AI.add(m)
			if AZ and M.is_ideal_primitive_oh(b[:6],b[6:]):l.append(m)
		AH+=C(l);Aa,Ab,Ac,Ad,A2o,A2m=AE(l);w.append(Aa);x.append(Ab);y.append(Ac);z.append(Ad);w2.append(A2o);x2.append(A2m);Ae,_,Af,_,A2c,_=AE([AS.randrange(E(2,L(al*.99)),L(al*1.01)+2)for al in l]);AF+=Ae;AG+=Af;AF2+=A2c
	AJ=B(w)/B(x);Ag=B(y)/B(z);AJ2=B(w2)/B(x2);return X(u=c,lattices=n_lat,kept=AH,x_ea=D(R,2),tau=W,b_mid=BM,tau2=T2,LB=J,L_mid=D(A6,2),L_top=d,surv_obs=B(w),surv_ctrl=AF,surv_mod=D(B(x),1),surv_vs_mod=D(AJ,4),g2_obs=B(w2),g2_ctrl=AF2,g2_mod=D(B(x2),1),g2_vs_mod=D(AJ2,4),g2_vs_d2_mod=D(AJ2/2.,4),use_obs=B(y),use_ctrl=AG,use_mod=D(B(z),1),use_vs_mod=D(Ag,4),ok=AJ<=F and AJ2<=F)
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=O,tau2=O):
	from fractions import Fraction as q;fl=H.floor;w=C(rows);g2=b_mid is not O and tau2 is not O
	assert w and rows[0][0]==LB and LB<=x_ea<=nA<nB and(not g2 or x_ea<=b_mid<=nA)and all(rows[i][1]==rows[i+1][0]for i in A(w-1))and rows[-1][1]>=nB and C(vals)==w and all(v>=0 for v in vals)
	c=[float(a).as_integer_ratio()for a in vals];e=E(v.bit_length()-1 for(_,v)in c);r=[a<<e-b.bit_length()+1 for(a,b)in c];it=[(0 if h<x_ea else fl(h),0 if not g2 or h<b_mid else fl(h),r[i],i)for(i,(h,_))in T(rows)if h<nA];y=[x for x in it if not any(o[0]<=x[0]and o[1]<=x[1]and(o[2]>x[2]or o[2]==x[2]and(o[0],o[1],o[3])<(x[0],x[1],x[3]))for o in it)];l1=fl(tau);l2=fl(tau2)if g2 else 0;k=[{(0,0):(0,O)}]
	for _ in A(kA):
		pv=k[-1];cu=X(pv)
		for((u1,u2),(vl,_))in pv.items():
			for(w1,w2,rv,ix)in y:
				n1,n2=u1+w1,u2+w2
				if n1<=l1 and n2<=l2 and vl+rv>cu.get((n1,n2),(-1,O))[0]:cu[n1,n2]=(vl+rv,(u1,u2,ix))
		b2={};pc={}
		for(uk,st)in cu.items():b2.setdefault(uk[1],[]).append((uk[0],st))
		for(u2,ls)in b2.items():
			bv=-1
			for(u1,st)in sorted(ls):
				if st[0]>bv:pc[u1,u2]=st;bv=st[0]
		k.append(pc)
	bu=E(k[kA],key=lambda z:k[kA][z][0]);s=k[kA][bu][0];m=O
	for(ix,(h,j))in T(rows):
		if j>nA and h<nB:
			bw=fl(E(h,nA));b2=bw if g2 else 0
			for((u1,u2),(vl,_))in k[kA].items():
				if u1+bw<=l1 and u2+b2<=l2 and vl+r[ix]>s:s=vl+r[ix];m=ix;bu=(u1,u2)
	bl=[];cu=bu
	for i in A(kA,0,-1):
		st=k[i][cu]
		if st[1]is O or(cu in k[i-1]and k[i-1][cu][0]==st[0]):continue
		bl.append(st[1][2]);cu=st[1][:2]
	assert B(r[i]for i in bl)+(r[m]if m is not O else 0)==s;return q(s,1<<e),{'A':bl,'B':m}
def verify_boot_gate_knapsack(desc,desc_data,boot_2gate_on=True,c_mesh=96):
	from fractions import Fraction as q;from itertools import combinations_with_replacement as cw;fl,ce=H.floor,H.ceil;bg=boot_gate_knapsack;Z=True
	def ag(x):v=float(x);return H.nextafter(v,H.inf)if q(v)<x else v
	h=desc;j=h['boot_knap'];v=[tuple(a)for a in j['rows']];aj,ab,n,_=desc_data['boot'];ac,r=desc_data['ea'];ak=desc_data['plan59'];l=float(min(a[0]for a in ak));al=(aj-l)/c_mesh;s=l+ac*al;i=l+ab*al;e=float(aj);bm=j.get('b_mid');t2=j.get('tau2');am=j['params']==X(LB=l,x_ea=s,nA=i,nB=e,kA=n,tau=r)and h['lb']==l and(bm is O if not boot_2gate_on else I(bm-h['boot_2gate_b_mid'])<1e-9 and t2==h['boot_2gate_tau2']);an=v==sorted((a[0],a[1])for a in ak if a[2]=='g')and v[0][0]==l and all(v[k][1]==v[k+1][0]for k in A(C(v)-1))and v[-1][1]>=e;t=lambda vs,lm:E([ax for((aw,_),ax)in N(v,vs)if aw<lm-1e-9]+[G]);z=lambda vs:n*t(vs,i)+t(vs,e);a0,a1,ao=j['w_vals'],j['phi_vals'],j['c_vals'];ap=all(I(h[kw]-z(vs)-h.get(kb,G))<=1e-12*E(F,h[kw])for(kw,vs,kb)in(('w_dag_one_wc',a0,'bbw'),('phi_dag_one_wc',a1,'bbp'),('c_det_one_wc',ao,'bbc')))
	def ck(rs,cf,vs,vl,xe,na,nb,k,ta,f_,b0=O,t0=O):cf_=fl if f_ else float;hr=[rs[y]for y in cf['A']];br=rs[cf['B']]if cf['B']is not O else O;g2=b0 is not O and t0 is not O;return C(hr)<=k and all(y[0]<na for y in hr)and(br is O or br[1]>na and br[0]<nb)and B(0 if y[0]<xe else cf_(y[0])for y in hr)+(cf_(E(br[0],na))if br else 0)<=cf_(ta)and(not g2 or B(0 if y[0]<b0 else cf_(y[0])for y in hr)+(cf_(E(br[0],na))if br else 0)<=cf_(t0))and B(q(vs[y])for y in cf['A'])+(q(vs[cf['B']])if br else 0)==vl
	def bf(rs,vs,xe,na,nb,k,ta,f_,b0=O,t0=O):
		hs=[q(y)for y in vs];d=1
		for y in hs:d=d*y.denominator//H.gcd(d,y.denominator)
		js=[L(y*d)for y in hs];cf_=fl if f_ else float;g2=b0 is not O and t0 is not O;qs=[(0 if y<xe else cf_(y),0 if not g2 or y<b0 else cf_(y),u)for((y,_),u)in N(rs,js)if y<na];bs=[(cf_(E(y,na)),cf_(E(y,na))if g2 else 0,u)for((y,w),u)in N(rs,js)if w>na and y<nb]+[(0,0,0)];ta=cf_(ta);tb=cf_(t0)if g2 else 0;bd=0
		for kk in A(k+1):
			for cb in cw(qs,kk):
				l1=B(y[0]for y in cb);l2=B(y[1]for y in cb)
				if l1<=ta and l2<=tb:
					mv=B(y[2]for y in cb)
					for(u1,u2,ov)in bs:
						if l1+u1<=ta and l2+u2<=tb and mv+ov>bd:bd=mv+ov
		return q(bd,d)
	a4=a5=a6=Z;aq={}
	for(ad,u_,ae,v_,bb_)in(('w',a0,h['w_dag_one'],h['w_dag_one_wc'],h.get('bbw',G)),('phi',a1,h['phi_dag_one'],h['phi_dag_one_wc'],h.get('bbp',G)),('c_det',ao,h['c_det_one'],h['c_det_one_wc'],h.get('bbc',G))):w_,f_=bg(v,u_,l,s,i,e,n,r,bm,t2);a4&=I(ae-((min(ag(w_),v_-bb_)if j['on']else v_-bb_)+bb_))<=1e-12*E(F,I(ae));a5&=ck(v,f_,u_,w_,s,i,e,n,r,U,bm,t2);a6&=w_<=q(n)*q(t(u_,i))+q(t(u_,e));aq[ad]=X(bound=float(w_),worst_row=v_,ratio=float(w_)/v_,A_rows=[v[y]for y in sorted(f_['A'])],B_row=v[f_['B']]if f_['B']is not O else O)
	a7=[y for y in A(C(v))if v[y][0]>=120];at=[v[y]for y in a7];p_=[(5*y,5*y+5)for y in A(7)];au=[4.,20.,7.,30.,100.,3.,40.];av=[(at,[a0[y]for y in a7],122.,i,e,4,500,bm,420.),(at,[a1[y]for y in a7],122.,i,e,4,430,bm,360.),(p_,[4.,1.,7.,2.,9.,3.,6.],3.,18.,30.,3,41,O,O),(p_,[4.,1.,7.,50.,9.,3.,6.],3.,18.,30.,3,41,10.,25.),(p_,au,5.,20.,30.,3,41,12.,28.),(p_,au,5.,20.,30.,3,33,O,O),(p_,[.25]*7,3.,18.,30.,3,41,O,O)];a8=a9=ba=Z
	for(y_,b_,d_,l_,t_,z_,g_,b0,t0)in av:w_,f_=bg(y_,b_,y_[0][0],d_,l_,t_,z_,g_,b0,t0);a8&=w_==bf(y_,b_,d_,l_,t_,z_,g_,U,b0,t0);a9&=ck(y_,f_,b_,w_,d_,l_,t_,z_,g_,U,b0,t0);ba&=w_<bg(y_,b_,y_[0][0],d_,l_,t_,z_,z_*l_+t_)[0]or b_[0]==.25
	nq=48;ab_=[20261126]
	def hr(m_):ab_[0]=ab_[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(ab_[0]>>33)%m_
	def ae_(bd,x0,z0,q0):
		u_=[y for y in bd if x0<=y<=z0]
		if u_ and hr(2):return u_[hr(C(u_))]
		b_=ce(x0*q0);return(b_+hr(fl(z0*q0)-b_+1))/q0
	ok_=Z;af_=ag_=ah_=0
	for _ in A(nq):
		ax_=[1+hr(4)for _ in A(5+hr(4))];ai_=[0]
		for y in ax_:ai_.append(ai_[-1]+y)
		o_=[y/2. for y in ai_];y_=[(o_[y],o_[y+1])for y in A(C(ax_))];ay_=o_[-1];t_=ae_(o_,ay_/2.+.5,ay_,2);l_=ae_(o_,.5,t_-.5,2);d_=ae_(o_,G,l_,4);z_=1+hr(3);g_=(1+hr(L(z_*l_+t_)))/2.;b0=ae_(o_,d_,l_,4)if hr(2)else O;t0=(1+hr(E(1,L(g_))))/2. if b0 is not O else O;b_=[(hr(9)if hr(5)else 0)/4. for _ in y_];w_,f_=bg(y_,b_,G,d_,l_,t_,z_,g_,b0,t0);ok_&=w_==bf(y_,b_,d_,l_,t_,z_,g_,Z,b0,t0)and w_>=bf(y_,b_,d_,l_,t_,z_,g_,U,b0,t0)and ck(y_,f_,b_,w_,d_,l_,t_,z_,g_,Z,b0,t0);af_+=w_<bg(y_,b_,G,d_,l_,t_,z_,z_*l_+t_)[0];ag_+=f_['B']is not O;ah_+=any(y%1!=0 for y in(d_,l_,t_,g_))
	ok_&=af_>=nq//3 and ag_>=nq//4 and ah_>=nq//4;return X(ok=bool(am and an and ap and a4 and a5 and a6 and a8 and a9 and ba and ok_),params_from_stored_data_ok=am,rows_tile_ok=an,worst_row_rederived_ok=ap,dp_reproduces_exported_ok=a4,argmax_certificate_ok=a5,bound_le_worst_row_exact_ok=a6,equals_exhaustive_enumeration_ok=a8,reduced_argmax_certificates_ok=a9,reduced_budgets_bind_ok=ba,random_instances_ok=ok_,random_instances=nq,random_budget_binding=af_,random_with_B_child=ag_,random_fractional_edges=ah_,reduced_instances=C(av),knap_on=j['on'],gate_binds=h['w_dag_one']<h['w_dag_one_wc']and h['phi_dag_one']<h['phi_dag_one_wc'],bounds=aq,tau=r,kA=n,x_ea=s,nA=i,nB=e,b_mid=bm,tau2=t2)
