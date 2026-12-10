_M='desc_sieve_hit8'
_L=.0
_K='descent'
_J='plan59'
_I='t4_geom'
_H=True
_G=None
_F='ok'
_E='little'
_D=False
_C=_D
_B='lll_ir'
_A='s20_rows'
j=min
AB=b'\x00\x00'
d='seed0'
c='s16'
b=_E
a='boot_s16.b85'
A0=bytearray
U='n'
V=_C
n=set
X=dict
N=zip
T=enumerate
H='rec'
O=_G
L=int
K=list
I=abs
G=_L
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
	Y=M.build_exact_int_geom(M.load_data()[_I])[0];from fractions import Fraction as Z;Q=Z(0xa8ccdee3ccdbd36d*I(u),M.U_BN254);S=X(u=u,p=A,r=E,pw=G,gg=D,G6=Y,i3=pow(3,-1,A),ref=6*log2(A)+6*log2(I(u)),wa=Q.numerator,wb=Q.denominator)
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
C_LLL_EB=1560000000
C_LLL_CAP=C_LLL_EB
C_LLL_WC=41000000000
K_TRY_CAP=1
def dv_wc(u_l,d_l):B=u_l;A=d_l;C=E(1,B-A+1);return 17*C*A+68*C+8*B+8*A+60 if A>=2 else 19*C+8*B+68
def bareiss_lll_12d_counted(B_,G6,sa_num,sa_den):
	G=B_;F=[1]+[0]*12;U=[[0]*12 for A in A(12)];A1=[[J.sumprod(B,A[:6])for B in G6]for A in G];A2=[[J.sumprod(B,A[6:])for B in G6]for A in G];n=288000
	for C in A(12):
		A3,A4,P=A1[C],A2[C],U[C]
		for Q in A(C+1):
			o,A5=G[Q],U[Q];Y=J.sumprod(A3,o[:6])*sa_num+J.sumprod(A4,o[6:])*sa_den
			for B in A(Q):p=F[B+1]*Y-P[B]*A5[B];d=E(1,(I(p).bit_length()+63)//64);V=E(1,(F[B].bit_length()+63)//64);n+=12*V*V+dv_wc(d,V);Y=p//F[B]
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
			W,b,c,T=F[B],F[B-1],F[B+1],D[B-1];t=W.bit_length();u=b.bit_length();v=c.bit_length();AA=I(T).bit_length();O=E(1,(t+63)//64);f=E(1,(u+63)//64);g=E(1,(v+63)//64);X=E(1,(AA+63)//64);H+=15*O*O+5*(f*g+X*X)+20*(O+f+g+X)+40
			if A7*(b*c+T*T)<A6*W*W:
				G[B-1],G[B]=R,G[B-1];w=U[B-1]
				if B>1:w[:B-1],D[:B-1]=D[:B-1],w[:B-1]
				x=E(u,t,v)
				for C in A(B+1,12):P=U[C];h,i=P[B-1],P[B];y=h*T+i*b;z=h*c-i*T;j=I(h).bit_length();k=I(i).bit_length();l=E(1,(j+63)//64);m=E(1,(k+63)//64);AB=E(1,(I(y).bit_length()+63)//64);AC=E(1,(I(z).bit_length()+63)//64);H+=116 if x<=64 and E(j,k)<=191 else 207 if x<=128 and E(j,k)<=191 else E(44*E(l,m)*O,5*(l*X+m*f+l*g+m*X)+dv_wc(AB,O)+dv_wc(AC,O)+40);P[B-1]=y//W;P[B]=z//W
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
lattice_e_capped=lattice_e_counted
_LIVE_B0={}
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
	return X(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=_L,replayed=K(js),rec_mismatches=L,ir_mismatches=M,n_iid=F,wc_bound=C_LLL_WC,univ_wc_ir=40692920651,legacy_swap_univ_wc_ir=40692920651,bsg_flow_univ_wc_ir=28998985006,mean_ir=D(I,1),std_ir=D(T,1),max_ir=E(A),min_ir=j(A),delta=P,iid_surrogate_eb_envelope_1e9=D(R,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=all(A<=C_LLL_WC for A in A),ok=not L and not M and C_LLL_WC>=40692920651 and R<=C_LLL_EB and all(A<=C_LLL_WC for A in A))
lll_cap_replay_audit=lll_eb_replay_audit
_P20=[O]
def s20_split(N_):
	if _P20[0]is O:
		B=K(M._primes_upto(1<<20))
		def D(arr):
			B=K(arr)
			while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
			return B[0]
		_P20[0]=D([A for A in B if A<=1<<16]),D([A for A in B if A>1<<16])
	def E(val,P_):
		B=val;A=J.gcd(P_,B);C=1
		while A>1:
			while B%A==0:B//=A;C*=A
			A=J.gcd(A,B)
		return log2(C)
	return E(N_,_P20[0][0]),E(N_,_P20[0][1])
def prod_s20_audit(js):
	h=load();P=h[_A];Q=ctx();R=[]
	for G in js:
		F=_LIVE_B0.get(G)
		if F is O:i=random.Random(f+G).randrange(1,Q['r']);F=lattice_e(Q,i)[0]
		j=1 if E(I(A)for A in F[:6]).bit_length()<128 and E(I(A)for A in F[6:]).bit_length()<160 and M.is_ideal_primitive_oh(F[:6],F[6:])else 0
		if j:Z=ng(Q,F);k,l=s20_split(Z);a=[1,Z.bit_length(),D(100*k),D(100*l)]
		else:a=[0,0,0,0]
		if a!=P[G]:R.append(G)
	m=random.Random(20261206);H=[];S=[];T=[];U=[];V=[]
	for(n,b,o,p)in P:
		if not n:continue
		H.append(o/1e2);S.append(p/1e2);V.append(m.randrange(1<<b-1,1<<b))
	if _P20[0]is O:s20_split(1)
	q,r=_P20[0]
	def c(vals,P_):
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
	T=c(V,q);U=c(V,r)
	def L(arr):A=arr;E=C(A);F=B(A)/E;return D(F,4),D(J.sqrt(B((A-F)**2 for A in A)/(E-1)/E),4)
	d=[A+B for(A,B)in N(H,S)];e=[A+B for(A,B)in N(T,U)];g={str(A):X(prod=B(1 for B in d if B>=A),rand=B(1 for B in e if B>=A),ratio=D(B(1 for B in d if B>=A)/E(1,B(1 for B in e if B>=A)),3))for A in(15,25,35,45,55)};W,s=L(S);Y,t=L(U);u,v=L(H);w,x=L(T);return X(replayed=K(js),mismatches=R,n_lattices=C(P),n_primitive_B0=C(H),s16_prod=[u,v],s16_rand=[w,x],s16_20_prod=[W,s],s16_20_rand=[Y,t],s16_20_ratio=D(W/E(1e-09,Y),4),tail_s20_survival=g,ok=not R and W>=.75*Y and all(A['ratio']>=.95 for A in g.values()))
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
	O='ir0';T,e,F=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');D=json.loads(T);C=D[U];K=F[:C];G=B(K)
	if name==a:
		M=F[C:C+2*G];E=0;P=[]
		for I in K:P.append([L.from_bytes(M[2*(E+A):2*(E+A)+2],b)+D['v0']for A in A(I)]);E+=I
		N={c:P}
		if O in D:V=F[C+2*G:C+2*G+4*C];N[_B]=[L.from_bytes(V[4*A:4*A+4],b)+D[O]for A in A(C)]
		if _A in D:N[_A]=D[_A]
		return N
	W=F[C:2*C];X=F[2*C:3*C];Y=F[3*C:3*C+G];M=F[3*C+G:3*C+3*G];E=0;Q=[]
	for J in A(C):
		I=K[J];R=0;S=[]
		for Z in Y[E:E+I]:R+=Z;S.append(R)
		Q.append([W[J]+D['a0'],X[J]+D['a1'],S,[L.from_bytes(M[2*(E+A):2*(E+A)+2],b)+D['v0']for A in A(I)],D['xy'][J]]);E+=I
	return{d:D[d],U:C,H:Q}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:
		A=Z('boot_dp.b85');B=Z(a);E=B[c];assert C(E)==C(A[H])==A[U]
		for(D,F)in N(A[H],E):assert C(F)==C(D[2])==C(D[3]);D.append(F)
		if _B in B:A[_B]=B[_B]
		if _A in B:A[_A]=B[_A]
		S[0]=A
	return S[0]
def replay(js,full=V):
	if full:ctx(full=_H)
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
	return _H,D
_SC=O
def matched_3g_accept_audit(u_val=-3,n_lat=300):
	T=n_lat;U=u_val;global _SC;import functools as AL,fd_bounds as t;from math import floor as AM,ceil as u,sqrt;H,N,e,V,f,g,P=(13.,38.6,91,13,96,2,57.5)if U==-3 else(16.,47.5,91,13,96,2,74.);h=(N-H)/f;v=(DESC.BOOT_KM1,D(DESC.BOOT_TAU15/132e1*P,2)),(DESC.BOOT_KM,D(DESC.BOOT_TAU2/132e1*P,2));Q=tuple((H+A*h,B)for(A,B)in v);AN,AO=t.df_sg(H,N,e,V,f,g,P,v);AP,AQ=t.df_sg(H,N,e,V,f,g,P,())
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
	i=ctx(U);AR=H+g*h;AS=H+e*h;A2,AT,AU,A3,A4=2.**AR,2.**H,2.**AS,2.**N,2.**P;Z=[(2.**A,2.**B)for(A,B)in Q];A5=random.Random(20261206+U);a=[];k=[];A6=[];A7=[];l=[];A8=[];A9=0;b=[0,0,0];c=[0,0,0];m=0;n=0;o=0;p=0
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
				if E>A4:continue
				(c if F else b)[0]+=1
				if H>1:
					f,g=_fs(H,L(A3))
					if not f:continue
					M.extend(g)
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
	S,q,AD,AE,r,AF=B(a),B(k),B(A6),B(A7),B(l),B(A8);AG=S/E(1e-30,q);Ac=random.Random(42);AH=[[Ac.randrange(T)for A in A(T)]for B in A(2000)];AI=sorted(B(a[A]for A in A)/E(1e-30,B(k[A]for A in A))for A in AH);AJ=sorted(B(a[A]for A in A)/E(1,B(l[A]for A in A))for A in AH);AK,Ad=AI[50],AI[1949];Ae,Af=AJ[50],AJ[1949];s=F/DESC.BA;return X(u=U,sampling='zero_abort_1cand_B0_only_iid_uniform_e',bootstrap='paired_lattice_ratio_resample_o3_m3_and_o3_c3',lattices=T,kept=A9,LB=H,L_top=N,cap_A=V,ratio_Ltop_LB=D(N/H,3),n_gates=1+C(Q),use_3g_obs=S,use_3g_ctrl=r,use_3g_mod=D(q,2),use_3g_obs_vs_mod=D(AG,4),use_3g_obs_vs_ctrl=D(S/E(1,r),4),use_3g_paired_boot_ci95=[D(AK,4),D(Ad,4)],use_3g_paired_ctrl_ci95=[D(Ae,4),D(Af,4)],min_ratio_req=D(s,4),use_1g_obs=AD,use_1g_ctrl=AF,use_1g_mod=D(AE,2),ret_3g_vs_1g_obs=D(S/E(1,AD),4),ret_3g_vs_1g_ctrl=D(r/E(1,AF),4),ret_3g_vs_1g_mod=D(q/E(1e-30,AE),4),gate_surv_obs_vs_ctrl=[D(b[A]/E(1,c[A]),3)for A in A(3)],cap_A2_ret_obs_vs_ctrl=[D(m/E(1,o),3),D(n/E(1,p),3)],scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(S>=10 and AG>=s and AK>=s))
def prod_df_sg_bridge_audit(n_mc=4000):
	J=n_mc;import fd_bounds as k;from math import floor as l,log,factorial as m,sqrt;H,K,L,U,V=59.,175.,13,91,132e1;a=(DESC.BOOT_KM1,DESC.BOOT_TAU15),(DESC.BOOT_KM,DESC.BOOT_TAU2);N={}
	for W in(96,192):Y=W//96;n,Q=k.df_sg(H,K,U*Y,L,W,2*Y,V,tuple((A*Y,B)for(A,B)in a));N[W]={A:B(I*(M.rho((A-B*H-G*Q+DESC.BOOT_ALPHA_G)/H)if A-B*H-G*Q+DESC.BOOT_ALPHA_G>0 else F)for(B,D)in n.items()for(G,I)in T(D[:E(0,j(C(D)-1,l((A-B*Q-B*H)/Q))+1)])if I)for A in(1800,1850,1900)}
	O=X(params=X(LB=H,L_top=K,cap_A=L,r_mid=U,tau1=V,n_gates=3,boot_alpha_g=DESC.BOOT_ALPHA_G),df96_over_df192={str(A):D(N[96][A]/N[192][A],5)for A in(1800,1850,1900)});b=all(N[96][A]<N[192][A]for A in(1800,1850,1900))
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
					g=I-x+DESC.BOOT_ALPHA_G;S=y*(M.rho(g/H)if g>0 else F);e[I]+=S
					if w:c[I]+=S;d[I]+=S*S
		h={}
		for I in(1800,1850,1900):P=c[I]/J;z=sqrt(E(G,d[I]/J-P*P)/J);i=P/N[96][I];h[str(I)]=X(cont_over_df96=D(i,3),se_rel=D(z/P,4),cont_3g_over_1g=D(P/(e[I]/J),4));b&=i>=1.75
		O['cont_mc']=h;O['n_mc']=J
	O['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';O[_F]=bool(b);return O
def u13_post_selection_h5c_audit():
	k='live_d2_chains';from fractions import Fraction as b;A5=M.load_data()[_I];S=M.load_witnesses()['pgf_campaign'];P=S['tower'];l,I,A6,A7,A8=L(P['u_t']),L(P['lb']),L(P['nA']),L(P['nB']),L(P['miss_fb_step']);A9,AA,U=1<<I,1<<A6,1<<A7;c,d=M.ZK_NUM,M.W_COEFFS;AB=[-4-A if B==0 else-A for(B,A)in T(d)];m=[b(A,3)for A in M.SIGMA_NUM];e=[[b(1)]+[b(0)]*5,m]
	for _ in A(4):e.append(M._pmul_h_q(e[-1],m))
	n=tuple(tuple(L(3*e[A][B])for A in A(6))for B in A(6));H=M._mh_k;o=J.sumprod
	def p(p):B=tuple(o(A,p)for A in n);E=tuple(o(A,B)for A in n);C=H(H(p,B,44),E,88);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def Q(pa,pb):B=H(d,pa,44);return p(tuple(l*B[A]-pb[A]for A in A(6)))//729
	def R(pa,pb):B=H(AB,pb,44);return p(tuple(pa[A]+B[A]for A in A(6)))//729
	def V(xs):
		B=K(xs)
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		return B[0]if B else 1
	f=M._primes_upto(A9);Y=[A for A in f if A>2048];q=[B for(A,B)in T(Y)if A%A8==0];r=V(q);s=V(Y);AC,AD=V([A for A in f if A<=256]),V([A for A in f if 256<A<=2048])
	def Z(nv):
		for B in(AC,AD,s):
			while nv>1:
				A=J.gcd(nv,B)
				if A==1:break
				nv//=A
		return nv
	def a(cf):
		D=cf
		if D==1:return _H
		if D<1<<2*I:return D<=U
		if D>U*U or M._isp(D):return _C
		E=[];F=[D]
		while F:
			A=F.pop()
			if A==1:continue
			if A<1<<2*I or M._isp(A):
				if A>U:return _C
				E.append(A)
				if C(E)>2:return _C
				continue
			G=M._brent(A)
			if G==A:return _C
			F.extend((G,A//G))
		H=B(1 for A in E if A>AA);return C(E)-H<=1 and H<=1
	AE=M.build_exact_int_geom(A5)[0];t=[((A,1),)for A in A(12)]+[((B,1),(C,D))for B in A(12)for C in A(B+1,12)for D in(1,-1)]+[((B,1),(C,E),(D,F))for B in A(12)for C in A(B+1,12)for D in A(C+1,12)for E in(1,-1)for F in(1,-1)]
	def g(v,sv,qv):
		C=[1]
		for D in A(5):C.append(C[-1]*sv%qv)
		return B(v[D]*B(c[D][A]*C[A]for A in A(6))for D in A(6))*pow(3,-1,qv)%qv
	def AF(c,sv,qv):
		C=[1]
		for D in A(5):C.append(C[-1]*sv%qv)
		return B(c[A]*C[A]for A in A(6))%qv
	def u(sd,qv,sv,rh):
		E=qv;G=[g([1 if A==B else 0 for A in A(6)],sv,E)for B in A(6)];H=pow(G[0],-1,E);D=[[0]*12 for A in A(12)];D[0][0]=E
		for C in A(1,6):D[C][C]=1;D[C][0]=-G[C]*H%E
		for C in A(6):D[6+C][6+C]=1;D[6+C][0]=rh*G[C]*H%E
		DESC.bareiss_lll_12d(D,AE,121,25,_C);F=[([B(C[A]*c[A][D]for A in A(6))for D in A(6)],[B(C[6+A]*c[A][D]for A in A(6))for D in A(6)])for C in D];return D,[A[0]for A in F]+[[-A for A in A[0]]for A in F],[A[1]for A in F]+[[-A for A in A[1]]for A in F]
	def h(pid,cside,cq):
		N=cside;B=cq;b,W,i,j=pid;k,E,G=u(b,W,i,j);m,n=(R,Q)if b==0 else(Q,R);P=M._ppow_h([0,1,0,0,0,0],B,B);P[1]=(P[1]-1)%B;o=M.H_COEFFS if not any(P)else M._pgcd(P,M.H_COEFFS,B);p=M._roots_mod(o,B)
		for D in t:
			if C(D)==3:I,J,q=D[0][0],D[1][0]+(0 if D[1][1]==1 else 12),D[2][0]+(0 if D[2][1]==1 else 12);K=tuple(E[I][A]+E[J][A]+E[q][A]for A in A(6));L=tuple(G[I][A]+G[J][A]for A in A(6))
			elif C(D)==2:I,J=D[0][0],D[1][0]+(0 if D[1][1]==1 else 12);K=tuple(E[I][A]+E[J][A]for A in A(6));L=tuple(G[I][A]+G[J][A]for A in A(6))
			else:K,L=tuple(E[D[0][0]]),tuple(G[D[0][0]])
			if not any(K)or not any(L):continue
			S=tuple(A//3 for A in H(K,K,32));T=tuple(A//3 for A in H(L,L,32));c=m(S,T)
			if c<=0 or not a(Z(c)):continue
			U=n(S,T)
			if U%W!=0:continue
			U//=W
			if U<=0 or not a(Z(U)):continue
			if(Q(S,T)if N==0 else R(S,T))%B!=0:continue
			X=[0]*12
			for(r,s)in D:
				e=k[r]
				for Y in A(12):X[Y]+=e[Y]if s==1 else-e[Y]
			for V in p:
				v,f=g(X[:6],V,B),g(X[6:],V,B)
				if f==0:continue
				F=v*pow(f,-1,B)%B
				if F==0:continue
				h=AF(d,V,B)
				if N==0 and(l*h*F*F-1)%B==0 or N==1 and(F*F-4-h)%B==0:return N,B,V,F
		return O
	v={};w=[(log2(A)/I,F/A)for A in q];x=[(log2(A)/I,F/A)for A in Y];AG=2.*B(A for(B,A)in w);AH=2.*B(A for(B,A)in x);N=M.rho
	def AI(key):
		b=key;M=v.get(b)
		if M is not O:return M
		f,c,p,q=b;X=g=h=0;i=j=G;_,L,P=u(f,c,p,q);y,z=(R,Q)if f==0 else(Q,R)
		for D in t:
			if C(D)==3:S,T,A0=D[0][0],D[1][0]+(0 if D[1][1]==1 else 12),D[2][0]+(0 if D[2][1]==1 else 12);U=tuple(L[S][A]+L[T][A]+L[A0][A]for A in A(6));V=tuple(P[S][A]+P[T][A]for A in A(6))
			elif C(D)==2:S,T=D[0][0],D[1][0]+(0 if D[1][1]==1 else 12);U=tuple(L[S][A]+L[T][A]for A in A(6));V=tuple(P[S][A]+P[T][A]for A in A(6))
			else:U,V=tuple(L[D[0][0]]),tuple(P[D[0][0]])
			if not any(U)or not any(V):continue
			k=tuple(A//3 for A in H(U,U,32));l=tuple(A//3 for A in H(V,V,32));W=y(k,l)
			if W<=0 or not a(Z(W)):continue
			K=z(k,l)
			if K%c!=0:continue
			K//=c
			if K<=0 or not a(Z(K)):continue
			X+=1
			if J.gcd(W,r)>1 or J.gcd(K,r)>1:g+=1
			for A1 in(W,K):
				m=J.gcd(A1,s)
				if m>1:
					for A2 in Y:
						if m%A2==0:h+=1
			d,e=log2(W)/I,log2(K)/I;n,o=F/E(N(d),1e-300),F/E(N(e),1e-300);i+=B((N(d-A)*n+N(e-A)*o)*B for(A,B)in w);j+=B((N(d-A)*n+N(e-A)*o)*B for(A,B)in x)
		M=X,g,h,i,X*AG,j,X*AH;v[b]=M;return M
	def W(id_list,mr=50):
		K=id_list;A=B=F=0;H=L=I=J=G
		for O in K:P,Q,R,S,T,U,V=AI(O);A+=P;B+=Q;F+=R;H+=S;L+=T;I+=U;J+=V
		M=B/E(1e-30,H);N=F/E(1e-30,I);return X(n_ideals=C(K),rels=A,omitted_as_hits=B,omitted_as_obs=D(B/A,4),omitted_as_kappa_ub=D(H/A,4),omitted_as_uncond=D(L/A,4),omitted_as_ratio=D(M,4),upper_fb_obs=D(F/A,4),upper_fb_kappa_ub=D(I/A,4),upper_fb_uncond=D(J/A,4),upper_fb_ratio=D(N,4),ok=bool(A>=mr and M<1. and N<1. and F>J))
	y=K(X.fromkeys(A for A in(h(tuple(A[0]),A[1],A[2])for A in S['live_d1_parents'])if A is not O));z=[h(tuple(A[0]),A[1],A[2])for A in S[k]];A0=K(X.fromkeys(A for A in z if A is not O));A1=K(X.fromkeys(A for A in(h(A,B[3],B[4])for(A,B)in zip(z,S[k])if A is not O)if A is not O));i=K(X.fromkeys(y+A0+A1));A2,A3,A4,j=W(y,50),W(A0,50),W(A1,50),W(i,200);AJ=C(i)==11 and A2[_F]and A3[_F]and A4[_F]and j[_F];return X(ok=AJ,unique_selected_children=C(i),selected_usable_rels=j['rels'],d1_children=A2,d2_depth1_mids=A3,d2_depth2_children=A4,all_selected_children=j,scope='u13_deduplicated_selected_depth1_and_depth2_child_ideals_no_ctrl_dilution')
def _verify_tgcsr_ext32(m,Bv,Fv,Lv,rv_tail=357.34):
	import fd_bounds as T,re;h=Path(__file__).resolve().parent/'kernels_v32.s';U=T.AL(h)['tgcsr_ext32_loop'];i=not re.search('\\b[xw]18\\b','\n'.join(U));K=L=M=V=N=W=0;X=1<<20;D=1<<16;I=D+1024;Y=1<<14;j=1<<18;Z=(1<<64)-1;a={}
	for C in range(4):
		for A in range(16):
			for(O,P)in((0,m[C][2*A]),(32,m[C][2*A+1])):
				for E in range(4):a[X+(C<<10)+64*A+O+8*E]=P>>64*E&Z
	J={A:0x5a00000000000000|A for A in range(19,31)};J[31]=j;k=[('z0',[]),('m1',[(0,4)]),('m8',[(A%4,4)for A in range(8)]),('s1',[(1,255)]),('s8',[((A+1)%4,(5,17,63,255)[A%4])for A in range(8)]),('mx',[(0,4),(1,5),(2,4),(3,255),(1,17),(0,4),(3,4),(2,99)])]
	for(F,Q)in k:
		B=dict(a);G=[Fv.randrange(1<<300)for A in range(32)]
		for A in range(16):
			for(O,P)in((0,G[2*A]),(32,G[2*A+1])):
				for E in range(4):B[D+64*A+O+8*E]=P>>64*E&Z
			B[I+16*A]=G[2*A]>>256;B[I+16*A+8]=G[2*A+1]>>256
		for(l,(C,R))in enumerate(Q):B[Y+8*l]=C<<8|R
		n,B,H=T.A1(U,{0:Y,1:len(Q),2:D,3:X,**J},B)
		if any(n[A]!=J[A]for A in J):K+=1
		if F=='z0':L=H
		elif F=='m1':M=H
		elif F=='m8':V=H
		elif F=='s1':N=H
		elif F=='s8':W=H
		S=list(G)
		for(C,R)in Q:
			for b in range(32):S[b]+=R*m[C][b]
		for A in range(16):
			o=sum(B.get(D+64*A+8*C,0)<<64*C for C in range(4))|B[I+16*A]<<256;p=sum(B.get(D+64*A+32+8*C,0)<<64*C for C in range(4))|B[I+16*A+8]<<256
			if o!=S[2*A]or p!=S[2*A+1]:K+=1
	c=M/32.;d=N/32.;e=V/256.;f=W/256.;g=rv_tail+6.*(6.+L)/32.;q=bool(i and K==0 and L==2 and M>0 and N>0 and 4*(Bv-1)<1<<256 and e<=c<=Lv.C_M4_TG and f<=d<=Lv.C_SCALE_TG and g<=Lv.OP['c_tail_z6']);return q,c,d,e,f,g
def verify_descent_b2_fp_dfs(Mv,path,fast=False):
	H=fast;B=Mv;import v20_lat_b2 as F,fd_bounds as A2;g,O=F.fp_prices_from_kernels(path);P=g+[max(g[2:])];Q,h,i,j=O[_M],O['wheel_disp4'],O['chord_chunk'],O['emit9_step1'];Y=B.C_LAT_APPLY+.06;Z=315e4;A3=[[1 if A==B else 0 for B in range(6)]for A in range(6)];A4=(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);I={int(A):B for(A,B)in B.load_data()[_K]['cells'].items()}
	def k(pb,ps):
		E=ps;J,K=[],[];A=(1<<59)-500000 if pb==59 else(1<<pb)+1;A+=1-(A&1)
		while(len(J)<E or len(K)<E)and A<1<<59:
			if B._isp(A)and A not in(2,3,7,19):
				for M in F.Y(A):
					if len(K)<E:
						N=F._eval_poly(B.W_COEFFS,M,A);L=-((B.U_BN254+1)%A*N+2)%A
						if L:
							D=F._sqrt_mod(pow(L,-1,A),A)
							if D>0:K.append(('g',A,M,D))
					if len(J)<E:
						G=[0]*9
						for(e,f)in B.F_REC_COEFFS.items():G[e]=F._eval_poly(f,M,A)
						if G[8]:
							O=pow(G[8],-1,A);U=[G[0]*O%A,G[2]*O%A,G[4]*O%A,G[6]*O%A,1];I=B._ppowmod([0,1],A,U,A)
							if len(I)<2:I+=[0]*(2-len(I))
							I[1]=(I[1]-1)%A;V=B._pgcd(I,U,A)
							if len(V)>1:
								for H in B._roots_mod(V,A):
									if H>0:
										D=F._sqrt_mod(H,A)
										if D>0:J.append(('f',A,M,D));break
					if len(J)>=E and len(K)>=E:break
			A+=2
		W=[];R=0
		for(g,C,X,Y)in J[:E]+K[:E]:
			h=pow(3,-1,C);S=[1]
			for i in range(5):S.append(S[-1]*X%C)
			N=[sum(B.ZK_NUM[D][A]*S[A]for A in range(6))*h%C for D in range(6)];H=N+[-Y*A%C for A in N];Z=pow(H[0],-1,C);a=[[C if A==0 else 0 for A in range(12)]]+[[-H[A]*Z%C-(C if-H[A]*Z%C>C//2 else 0)if B==0 else 1 if B==A else 0 for B in range(12)]for A in range(1,12)];i,P,D=DESC.bareiss_lll_12d(a,A3,1,1,_D,9,32,A4,ret_dl=_H)
			for Q in range(12):
				T=P[Q+1];b=max(0,T.bit_length()-62);c=T>>b
				for L in range(Q+1,12):d=(D[L][Q]<<32)//T;j=(D[L][Q]>>b<<32)//c if c else d;R=max(R,abs(d-j))
			W.append((g,C,X,Y,a,H,[[D[B][A]/P[A+1]if B>A else _L for A in range(12)]for B in range(12)],[P[A+1]/P[A]for A in range(12)],R))
		return W
	A5=k(7,1);R=0
	for(AO,A6,AP,C,A7,A8,A9,l,S)in A5:
		E=[]
		def m(k,rm,az,xh):
			B=-sum(A9[k+1+A][k]*B for(A,B)in enumerate(xh));C=J.sqrt(max(_L,rm/l[k]))+1e-09;G=(1 if k==0 else 0)if az else J.ceil(B-C);H=J.floor(B+C)
			for A in range(G,H+1):
				D=(A-B)**2*l[k]
				if D<=rm+1e-09:
					if k==0:
						F=[sum(A*C[B]for(A,C)in zip((A,)+xh,A7))for B in range(12)]
						if sum(A*A for A in F)<=9:E.append(tuple(F))
					else:m(k-1,rm-D,az and A==0,(A,)+xh)
		m(11,9.,_H,())
		for AA in E:
			if sum(A8[A]*AA[A]for A in range(12))%A6!=0:R+=1
		AB={A if next(A for A in A if A)>0 else tuple(-A for A in A)for A in E}
		if len(AB)!=len(E)or not E:R+=1
	a=(29,36,44,51,59)if H else(22,29,35,41,47,52,56,59);n=3 if H else 5;b=72 if H else 110;AC=25e2 if H else 6e3;o=((35,59.),(59,54.4),(68,54.4),(70,59.),(105,59.))if H else((35,59.),(45,59.),(58,59.),(59,54.4),(64,54.4),(68,54.4),(59,59.),(70,59.),(80,59.),(90,59.),(105,59.),(117,59.));p={A:k(A,n)for A in a};q=max(B[8]for A in p.values()for B in A);AD=__import__('random').Random(20261210)
	def AE(pv,mu,bs,Rv):
		a=(Rv+.01)**2;C=[(a,_H,())];K=float(P[11]);D=1.;c=I[Rv]/pv<=AC
		for E in range(11,0,-1):
			F=[];T=bs[E];U=_L;d=P[E-1]
			for(G,L,M)in C:
				B=-sum(mu[E+1+A][E]*B for(A,B)in enumerate(M));H=J.sqrt(max(_L,G/T))+1e-12;N=0 if L else J.ceil(B-H);O=J.floor(B+H);A=O-N+1
				if A<=0:continue
				U+=d*A
				for R in range(N,O+1):
					V=(R-B)**2*T
					if V<=G:F.append((G-V,L and R==0,(R,)+M))
			K+=D*U
			if not c and len(F)>b and E>1:C=AD.sample(F,b);D*=len(F)/b
			else:C=F
			if not C:return _L,K
		W=X=Z=_L;e=bs[0]
		for(G,L,M)in C:
			B=-sum(mu[1+A][0]*B for(A,B)in enumerate(M));H=J.sqrt(max(_L,G/e))+1e-12;N=1 if L else J.ceil(B-H);O=J.floor(B+H);A=O-N+1
			if A>0:W+=A;X+=Q*((A+7)//8)+Y*A;Z+=h+i*((A-1)//128)+j*A+Y*A
		S=D*W;f=Q*J.ceil(S/8.)if S>0 else _L;return S,max(K+D*X,K+D*Z+f)
	c=d=T=U=_L;r=[]
	for(C,K)in o:
		S,V,S,S,S=A2.desc_b1_6d6d_cost(C,K,I[C],DESC.SIEVE_HIT,DESC.SCAN,DESC.ZERO,_H,24.,B.C_LIST_B1,B.C_B1C_ROW,B.C_HIT_LO,DESC.DA);W,e=[],[]
		for AF in a:
			L=p[AF];s=[AE(A[1],A[6],A[7],C)for A in L];AG=sum(J.log2(A[1])for A in L)/len(L);AH=[B/(I[C]/A[1])for(A,(D,B))in zip(L,s)];AI=[max(_L,B-Z)/(I[C]/A[1])for(A,(D,B))in zip(L,s)]
			for(E,M)in((W,AH),(e,AI)):t=sum(M)/len(M);AJ=J.sqrt(sum((A-t)**2 for A in M)/(len(M)*(len(M)-1)));E.append((AG,t,AJ))
		u=(K-V)/4e2;v=J.log(K/V);w=2.*2.**DESC.DA(K)*Z/(I[C]*2.*v);A=[A[0]for A in W];D=[_L]*len(A)
		for AK in range(400):
			N=V+(AK+.5)*u;X=u/N/v
			if N<=A[0]:D[0]+=X
			elif N>=A[-1]:D[-1]+=X
			else:
				for G in range(len(A)-1):
					if A[G]<=N<=A[G+1]:x=(N-A[G])/(A[G+1]-A[G]);D[G]+=X*(1.-x);D[G+1]+=X*x;break
		y=sum(A*B[1]for(A,B)in zip(D,W));AL=J.sqrt(sum((A*B[2])**2 for(A,B)in zip(D,W)));f=sum(A*B[1]for(A,B)in zip(D,e));AM=J.sqrt(sum((A*B[2])**2 for(A,B)in zip(D,e)));z=max(_L,y-w);A0=max(_L,y+3.*AL-w);A1=f+3.*AM;c=max(c,z);d=max(d,f);T=max(T,A0);U=max(U,A1);r.append(dict(R=C,J=K,p1=V,node_net=round(z,3),node_net_3se=round(A0,3),pw_clamp=round(f,3),pw_clamp_3se=round(A1,3)))
	AN=bool(R==0 and q<=1 and P==F.FP_CL and Q==34 and T<=DESC.SIEVE_HIT and U<=DESC.SIEVE_HIT);return dict(ok=AN,fast=H,zero_pt_stage4=_H,fp_cl=P,hit8_blk_ir=Q,disp_ir=h,chunk_ir=i,emit_step_ir=j,apply_ir=round(Y,3),dfs_fixed_ir=int(Z),small_ball_errs=R,q32_table_max_ulp=q,ideals_tested=len(a)*2*n,radii_checked=len(o),max_node_net=round(c,3),max_node_net_plus_3se=round(T,3),max_pw_clamp=round(d,3),max_pw_clamp_plus_3se=round(U,3),sieve_hit_charged=DESC.SIEVE_HIT,rows=r)
def verify_cells_theta(desc_data,rmax=117):
	J=desc_data;B=rmax;from math import sumprod as W,pi,sqrt;A=B*B;H=[0]*(A+1);D=0
	while D*D<=A:H[D*D]+=1 if D==0 else 2;D+=1
	N=[A for(A,B)in enumerate(H)if B];I=[0]*(A+1)
	for E in N:
		for K in N:
			if E+K>A:break
			I[E+K]+=H[E]*H[K]
	def O(a_,b_):B=lambda u_:int.from_bytes(b''.join(A.to_bytes(5,_E)for A in u_),_E);C=(B(a_)*B(b_)&(1<<40*(A+1))-1).to_bytes(5*(A+1),_E);return[int.from_bytes(C[5*A:5*A+5],_E)for A in range(A+1)]
	P=O(O(I,I),I);L=[0]*(A+1);Q=0
	for E in range(A+1):Q+=P[E];L[E]=Q
	M={A:(W(P[:A*A+1],L[A*A::-1])-1)//2 for A in range(2,B+1)};F={int(A):B for(A,B)in J['cells'].items()};C=sorted(A for A in F if 2<=A<=B);R=all(F[A]==M[A]for A in C);G=sorted({A[7]for A in J[_J]});S=all(type(A)is int and A in F and 2<=A<=B for A in G);T=dict(F);T[C[len(C)//2]]+=1;U=not all(T[A]==M[A]for A in C);V=all(L[A*A]<=pi**3/6.*(A+sqrt(6.)/2.)**6 for A in range(2,B+1));return dict(ok=R and S and U and V and len(C)>=len(G),na6_gauss_ub_ok=V,keys_checked=len(C),rmax=B,largest_key_checked=C[-1],all_keys_exact=R,plan_rows=len(J[_J]),plan_radii=len(G),plan_radius_min=G[0],plan_radius_max=G[-1],plan_radii_all_checked_keys=S,control_off_by_one_detected=U,unchecked_keys_above_rmax=[A for A in sorted(F)if A>B],cells4=F[4],cells4_theta=M[4])
def verify_descbk_constants(Mv,path,bare):
	W='OMEGA_BITS';X='FIX_LLL';Y='IDEAL';Z='PAIR_SETUP';a='ZERO';b='SCAN';c='SIEVE_HIT';d='univ_boot_wc_ir_int';P='univ_pair_setup_p59_ir_int';G=bare;L=Mv;import re,stor_bound as p;A=DESC;q=re.compile('^\\s+[a-z][a-z0-9.]*\\b');H={};I=_G;K=1
	for e in p.ko(path):
		Q=e.strip()
		if Q.startswith('//@seg'):I=Q.split()[1];H.setdefault(I,0);K=1;continue
		if Q.startswith('//@end'):I=_G;K=1;continue
		C=e.split('//',1)[0].rstrip()
		if I is _G or not C.strip()or C.endswith(':'):continue
		if C.strip().startswith('.rept'):K=int(C.strip().split()[1]);continue
		if C.strip().startswith('.endr'):K=1;continue
		if C.strip().startswith('.'):continue
		if q.match(C):H[I]+=K
	R,S,T=H.get('desc_zero16',-1),H.get('desc_scan8_u8',-1),H.get(_M,-1)/8.;M=verify_descent_b2_fp_dfs(L,path,fast=_D);f=26994;N=31885;U=3150000;g=R>0 and S>0 and R/1024.<=A.ZERO and S/256.<=A.SCAN;h=T>0 and T+L.C_LAT_APPLY<=A.SIEVE_HIT and M[_F]and M['max_node_net_plus_3se']<=A.SIEVE_HIT and M['max_pw_clamp_plus_3se']<=A.SIEVE_HIT;i=max(float(A[1])for A in L.load_data()[_K][_J]);j=6.*i*45.*A.mul_L(max(4,J.ceil(i/64.)));k=j<A.IDEAL;l=f<=N and G[P]+N+U<=A.PAIR_SETUP;m=G[d]<=A.FIX_LLL;O=1<<min(A.OMEGA_BITS,24);E=bytearray([1])*(O+1);E[0]=E[1]=0
	for D in range(2,J.isqrt(O)+1):
		if E[D]:E[D*D::D]=bytes(len(range(D*D,O+1,D)))
	F=O+1
	while any(F%A==0 for A in range(2,J.isqrt(F)+1)):F+=1
	def r(nb):
		A=0;B=F
		while B<1<<nb:B*=F;A+=1
		return A
	V=dict(A.Al);n=A.OMEGA_BITS<=24 and sum(E)<=A.BL and len(V)>=40 and all(B>=r(A[1])for(A,B)in V.items());B=A.DESCBK_TYPED;o=A.p==(A.SIEVE_HIT!=B[c])and A.r==(A.SCAN!=B[b]and A.ZERO!=B[a])and A.AN==(A.PAIR_SETUP!=B[Z])and A.s==(A.IDEAL!=B[Y])and A.v==(A.FIX_LLL!=B[X])and A.w==(A.OMEGA_BITS!=B[W]);return dict(ok=bool(g and h and k and l and m and n and o),switches_on=dict(HIT=A.p,SCANZERO=A.r,PAIR=A.AN,IDEAL=A.s,FIXB=A.v,OMEGA=A.w),switches_match_constants=o,scan_zero=dict(ok=bool(g),scan=A.SCAN,scan_typed=B[b],counted_scan_ops_per_256_cells=S,zero=A.ZERO,zero_typed=B[a],counted_zero_ops_per_1024_cells=R),sieve_hit=dict(ok=bool(h),used=A.SIEVE_HIT,typed=B[c],counted_emit_ops=T,c_lat_apply=L.C_LAT_APPLY,zero_pt_direct_12d_fp_dfs=_H,matched_oh_fp_dfs=M),ideal=dict(ok=bool(k),used=A.IDEAL,typed=B[Y],worst_case=j),pair_setup=dict(ok=bool(l),used=A.PAIR_SETUP,typed=B[Z],proved_lll_ir=G[P],table_setup_wc_ir=f,table_setup_budget_ir=N,dfs_fixed_ir=U,total_per_ideal_ir=G[P]+N+U),boot_lll=dict(ok=bool(m),used=A.FIX_LLL,typed=B[X],proved_ir=G[d]),omega=dict(ok=bool(n),bits=A.OMEGA_BITS,typed_bits=B[W],primes_up_to_2_bits=sum(E),tdiv_primes_charged=A.BL,smallest_prime_entering_ecm=F,ecm_targets_checked=len(V)))