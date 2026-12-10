_R='boot_dp.b85'
_Q='model_bn254_v6'
_P=b'\n'
_O='v0'
_N=1.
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
F=_N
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
	E=full;u=M.U_BN254 if u is O else u
	if u in R and not E:return R[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;J=36*u**4+36*u**3+18*u**2+6*u+1;B,S=M._pmul_h,M._pinv_h;Y=M.W_COEFFS;U=S([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in T(Y)],A)
	def C(x,y):return[(B+C)%A for(B,C)in N(B(x[0],y[0],A),B(B(x[1],y[1],A),U,A))],[(B+C)%A for(B,C)in N(B(x[0],y[1],A),B(x[1],y[0],A))]
	def Z(x):C=S([(B-C)%A for(B,C)in N(B(x[0],x[0],A),B(B(x[1],x[1],A),U,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def L(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=C(A,A)
			if B=='1':A=C(A,x)
		return A
	G=[1,0,0,0,0,0],[0]*6;a=lambda:L(C(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),Z(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//J);D=(K(P[0]),K(P[1]))if u==M.U_BN254 and not E else a();assert D!=G
	if E or u!=M.U_BN254:assert L(D,J)==G
	if E and u==M.U_BN254:assert D==(K(P[0]),K(P[1]))
	Q=[];F=D
	for e in range(128):H=C(F,F);Q.append((F,H,C(H,F)));F=C(H,H)
	def b(x,e):
		if x is not D or e>>256:return L(x,e)
		A=G;B=0
		while e:
			E=e&3
			if E:A=Q[B][E-1]if A is G else C(A,Q[B][E-1])
			e>>=2;B+=1
		return A
	c=M.build_exact_int_geom(M.load_data()[_I])[0];from fractions import Fraction as d;V=d(0xa8ccdee3ccdbd36d*I(u),M.U_BN254);W=X(u=u,p=A,r=J,pw=b,gg=D,G6=c,i3=pow(3,-1,A),ref=6*log2(A)+6*log2(I(u)),wa=V.numerator,wb=V.denominator)
	if not E:R[u]=W
	return W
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
def sample(j,u=O):
	B=ctx(u);F=random.Random(f+j).randrange(1,B['r']);A=lattice_e(B,F)[0]
	if u is O:_LIVE_B0[j]=A
	if E(I(A)for A in A[:6]).bit_length()<128 and E(I(A)for A in A[6:]).bit_length()<160:
		C=ng(B,A)
		if C and M.is_ideal_primitive_oh(A[:6],A[6:]):return[1,1,[0],[D(100*(log2(C)-B['ref']))],[0,0],[D(100*s16(C))]]
	return[0,0,[],[],[0,0],[]]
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
	O='ir0';T,e,F=lzma.decompress(__import__(_Q).b94d(raw)).partition(_P);D=json.loads(T);C=D[U];K=F[:C];G=B(K)
	if name==a:
		M=F[C:C+2*G];E=0;P=[]
		for I in K:P.append([L.from_bytes(M[2*(E+A):2*(E+A)+2],b)+D[_O]for A in A(I)]);E+=I
		N={c:P}
		if O in D:V=F[C+2*G:C+2*G+4*C];N[_B]=[L.from_bytes(V[4*A:4*A+4],b)+D[O]for A in A(C)]
		if _A in D:N[_A]=D[_A]
		return N
	W=F[C:2*C];X=F[2*C:3*C];Y=F[3*C:3*C+G];M=F[3*C+G:3*C+3*G];E=0;Q=[]
	for J in A(C):
		I=K[J];R=0;S=[]
		for Z in Y[E:E+I]:R+=Z;S.append(R)
		Q.append([W[J]+D['a0'],X[J]+D['a1'],S,[L.from_bytes(M[2*(E+A):2*(E+A)+2],b)+D[_O]for A in A(I)],D['xy'][J]]);E+=I
	return{d:D[d],U:C,H:Q}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:
		A=Z(_R);B=Z(a);E=B[c];assert C(E)==C(A[H])==A[U]
		for(D,F)in N(A[H],E):assert C(F)==C(D[2])==C(D[3]);D.append(F)
		if _B in B:A[_B]=B[_B]
		if _A in B:A[_A]=B[_A]
		S[0]=A
	return S[0]
def _rec_at(js):
	J=__import__(_Q).b94d;K=Path(__file__).resolve().parent;S,T,F=lzma.decompress(J((K/_R).read_bytes())).partition(_P);G=json.loads(S);C=G[U];I=F[:C];H=B(I);V,T,M=lzma.decompress(J((K/a).read_bytes())).partition(_P);N=json.loads(V);W=M[:N[U]];X=M[C:C+2*H];Y=F[C:2*C];Z=F[2*C:3*C];c=F[3*C:3*C+H];d=F[3*C+H:3*C+3*H];O={}
	for D in js:
		E=B(I[:D]);P=I[D];Q=0;R=[]
		for e in c[E:E+P]:Q+=e;R.append(Q)
		O[D]=[Y[D]+G['a0'],Z[D]+G['a1'],R,[L.from_bytes(d[2*(E+A):2*(E+A)+2],b)+G[_O]for A in A(P)],G['xy'][D],[L.from_bytes(X[2*(E+A):2*(E+A)+2],b)+N[_O]for A in A(W[D])]]
	return O
def replay(js,full=V):
	A=js
	if full:ctx(full=_H)
	A=K(A);D=_rec_at(A)if S[0]is O and C(A)<=8 else load()[H];B=[A for A in A if sample(A)!=D[A]];return X(replayed=A,mismatches=B,generator_recomputed=full,ok=not B)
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
		M=B/E(1e-30,H);N=F/E(1e-30,I);return X(n_ideals=C(K),rels=A,omitted_as_hits=B,omitted_as_obs=D(B/A,4),omitted_as_kappa_ub=D(H/A,4),omitted_as_uncond=D(L/A,4),omitted_as_ratio=D(M,4),upper_fb_obs=D(F/A,4),upper_fb_kappa_ub=D(I/A,4),upper_fb_uncond=D(J/A,4),upper_fb_ratio=D(N,4),ok=bool(A>=mr and M<_N and N<_N and F>J))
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
_B2_C=[]
def verify_descent_b2_fp_dfs(Mv,path,fast=False):
	G=fast;A=Mv;import v20_lat_b2 as C,fd_bounds as At,verify_bn254_v6 as AI;R,v,AJ,w=C.Q,C.G,C.Ak,C.Al;S=J.sumprod;AK,h=C.fp_prices_from_kernels(path);i=AK+[max(AK[2:])];j,AL,AM,AN=h[_M],h['wheel_disp4'],h['chord_chunk'],h['emit9_step1'];x=A.C_LAT_APPLY+.06;y=315e4;Au=[[1 if A==B else 0 for B in range(6)]for A in range(6)];Av=(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);AO=A.load_data();T={int(A):B for(A,B)in AO[_K]['cells'].items()};Aw=A.build_exact_int_geom(AO[_I])[0];AP=A.load_witnesses()['special_q']
	def k(sd,qv,sv,rv):
		B=qv;H=pow(3,-1,B);C=[1]
		for I in range(5):C.append(C[-1]*sv%B)
		E=[sum(A.ZK_NUM[D][B]*C[B]for B in range(6))*H%B for D in range(6)];D=E+[-rv*A%B for A in E];F=pow(D[0],-1,B);G=[[B if A==0 else 0 for A in range(12)]]+[[-D[A]*F%B-(B if-D[A]*F%B>B//2 else 0)if C==0 else 1 if C==A else 0 for C in range(12)]for A in range(1,12)];DESC.bareiss_lll_12d(G,Aw,1,1,_D,11,40,(9,10));return sd,B,G
	def z(pb,ps,skip_q=()):
		D=ps;G,H=[],[];B=(1<<59)-500003 if pb==59 else(1<<pb)+3 if pb<=12 else(1<<pb)+1001;B|=1
		while(len(G)<D or len(H)<D)and B<1<<59:
			if B not in skip_q and A._isp(B)and B not in(2,3,7,19):
				for J in C.Y(B):
					if len(H)<D:
						P=C._eval_poly(A.W_COEFFS,J,B);L=-((A.U_BN254+1)%B*P+2)%B
						if L:
							I=C._sqrt_mod(pow(L,-1,B),B)
							if I>0:H.append(('g',B,J,I))
					if len(G)<D:
						E=[0]*9
						for(Q,R)in A.F_REC_COEFFS.items():E[Q]=C._eval_poly(R,J,B)
						if E[8]:
							K=pow(E[8],-1,B);M=[E[0]*K%B,E[2]*K%B,E[4]*K%B,E[6]*K%B,1];F=A._ppowmod([0,1],B,M,B)
							if len(F)<2:F+=[0]*(2-len(F))
							F[1]=(F[1]-1)%B;N=A._pgcd(F,M,B)
							if len(N)>1:
								for O in A._roots_mod(N,B):
									if O>0:
										I=C._sqrt_mod(O,B)
										if I>0:G.append(('f',B,J,I));break
					if len(G)>=D and len(H)>=D:break
			B+=2
		return G[:D]+H[:D]
	A0=(0,((3,1),(6,1),(8,1)),'g',0x40eaa82fd1842b0b,0x3adbbe6240b5d38b,0x1ac3c0fe9a19bfda),(1,((4,1),(5,-1),(9,1)),'f',0x79f25e3e2998d742fb5b71f13dd3aab9b17093d8a29,0x6ffd7ee08d6a94b53993c6a9dffcb12eedc0f785d34,0x31eb01cbba72f4a9de6ef5c6a894dabf4ce39e01fa7);M=0;I=[];X=G==2
	for(Ax,AQ,AR,B,U,V)in A0[:1]if X else A0:
		l=AP[Ax];Ay,AS,Az,A_=l[0],A.b62d(l[1]),A.b62d(l[2]),A.b62d(l[3]);Y,Y,B0=k(Ay,AS,Az,A_);m=[0]*12
		for(B1,A1)in AQ:
			for AT in range(12):m[AT]+=A1*B0[B1][AT]
		if not(sum(A*A for(B,A)in AQ)<=16 and J.gcd(*m)==1 and B!=AS and 1<<59<B<1<<175 and A._isp(B)):M+=1
		if C._eval_poly(A.H_COEFFS,U,B)!=0:M+=1
		B2,AU=AI._eval_zk_mod(m[:6],U,B),AI._eval_zk_mod(m[6:],U,B)
		if AU==0 or(B2-V*AU)%B!=0:M+=1
		if AR=='g':
			if(((A.U_BN254+1)*C._eval_poly(A.W_COEFFS,U,B)+2)*V*V+1)%B!=0:M+=1
		elif sum(C._eval_poly(D,U,B)*pow(V*V%B,A//2,B)for(A,D)in A.F_REC_COEFFS.items())%B!=0:M+=1
		I.append(k(AR,B,U,V))
	for(B3,B4,B5,B6)in z(56,1):I.append(k(B3,B4,B5,B6))
	if not X:
		for B7 in(5,12)if G else(2,5,8,11,14,17):n=AP[B7];I.append(k(n[0],A.b62d(n[1]),A.b62d(n[2]),A.b62d(n[3])))
	AV={A[1]for A in I};Z=0;a=0
	def AW(bqt,idp):
		nonlocal Z,a;W,K,L=bqt;X,B,Y,b=idp
		if J.gcd(B,K)!=1:Z+=1
		c=pow(3,-1,B);F=[1]
		for d in range(5):F.append(F[-1]*Y%B)
		M=[sum(A.ZK_NUM[C][B]*F[B]for B in range(6))*c%B for C in range(6)];N=M+[-b*A%B for A in M];G=[S(L[A],N)%B for A in range(12)];D=next((A for(A,B)in enumerate(G)if B),-1)
		if D<0:Z+=1;D=0
		C=list(G);C[0],C[D]=C[D],C[0];O=pow(C[0],-1,B);P=[[B if A==0 else 0 for A in range(12)]]+[[-C[A]*O%B-(B if-C[A]*O%B>B//2 else 0)if D==0 else 1 if D==A else 0 for D in range(12)]for A in range(1,12)];d,Q,H=DESC.bareiss_lll_12d(P,Au,1,1,_D,9,32,Av,ret_dl=_H)
		for E in range(12):
			I=Q[E+1];R=max(0,I.bit_length()-62);T=I>>R
			for U in range(E+1,12):V=(H[U][E]<<32)//I;e=(H[U][E]>>R<<32)//T if T else V;a=max(a,abs(V-e))
		return X,B,W,K.bit_length(),P,Q,H,L,N,G,D
	def AX(Pl,Dm,Rv):
		B=Pl;D=Rv*Rv;F=[[0]*12 for A in range(12)];G=[0]*12;H=[0]*12;E=[0]*12;I=[0]*12
		for A in range(12):
			for K in range(A+1,12):F[K][A]=R((Dm[K][A]<<32)//B[A+1])
			G[A]=v(min((1<<64)-1,(B[A+1]<<64)//(B[A]*D)));H[A]=v(((B[A]*D<<38)+B[A+1]-1)//B[A+1])
		for C in range(11,-1,-1):E[C]=J.isqrt((B[C]*D+B[C+1]-1)//B[C+1])+1+sum((E[A]+1)//2 for A in range(C+1,12))
		for A in range(12):I[A]=R(sum(E[A]for A in range(A+1,12))+1)
		return F,G,H,I
	N=0;A2=0;A3=0;o=_B2_C
	if not o:
		def AY(ix,rm,cu,nz):
			if ix==12:
				if rm<4:o.append((cu,nz))
				return
			B=J.isqrt(rm)
			for A in range(-B,B+1):AY(ix+1,rm-A*A,cu+(A,),nz+((ix,A),)if A else nz)
		AY(0,4,(),())
	if len(o)!=2*T[2]:N+=1
	for(B8,B9)in enumerate(z(4,1,AV)[:1 if X else 2]):
		Y,A4,Y,Y,BA,BB,BC,AZ,Aa,BD,Ab=AW(I[B8],B9);BE,BF,BG,BH=AX(BB,BC,2);A5=set()
		for(D,A6)in o:
			Ac=sum(BD[A]*B for(A,B)in A6)%A4==0;p=[0]*12
			for(BI,K)in A6:
				BJ=AZ[BI]
				for Ad in range(12):p[Ad]+=K*BJ[Ad]
			BK=S(Aa,p)%A4==0
			if Ac!=BK:A3+=1
			if Ac:A5.add(D if A6[0][1]>0 else tuple(-A for A in D))
		A7=[]
		def Ae(k0,AG,az,xh):
			A=k0;nonlocal N;D=-R(sum(BE[A+1+B][A]*C for(B,C)in enumerate(xh)));E=AJ(AG,BG[A])+1
			if E>1<<40:N+=1
			F=w(E);I=(1 if A==0 else 0)if az else R(D-BH[A]-F+(1<<32)-1)>>32;J=R(D+BH[A]+F)>>32
			for C in range(I,J+1):
				if A==0:B=[sum(B*C[A]for(B,C)in zip((C,)+xh,BA))for A in range(12)];B[0],B[Ab]=B[Ab],B[0];A7.append(tuple(B))
				else:
					K=abs(R((C<<32)-D));G=max(0,K-BH[A])>>13;H=AG-AJ(v(G*G),BF[A])
					if H>=0:Ae(A-1,H,az and C==0,(C,)+xh)
		Ae(11,1<<38,_H,());A8=set()
		for D in A7:
			p=[S(D,[AZ[B][A]for B in range(12)])for A in range(12)]
			if not any(D)or S(Aa,p)%A4!=0:N+=1
			else:A1=next(A for A in D if A);A8.add(D if A1>0 else tuple(-A for A in D))
		if len(A8)!=len(A7)or not A5:N+=1
		A2+=len(A5-A8)
	Af=(29,39,49,59)if G else(23,30,38,45,52,59);BL=1 if G else 2;BM=2 if X else 3 if G else 2;A9=48 if G else 56;BN=12e2 if G else 18e2;Ag=((35,59.),(59,54.4),(70,59.))if X else((35,59.),(59,54.4),(70,59.),(105,59.))if G else((35,59.),(45,59.),(58,59.),(59,54.4),(64,54.4),(68,54.4),(59,59.),(70,59.),(80,59.),(90,59.),(105,59.),(117,59.));AA={};Ah=0
	for Ai in Af:
		Aj=[]
		for BO in z(Ai,BL,AV):
			for Y in range(BM):Aj.append(AW(I[Ah%len(I)],BO));Ah+=1
		AA[Ai]=Aj
	BP=__import__('random').Random(20261210);b=0;q=0;Ak,Al,Am=-(1<<63),1<<63,1<<40
	def BQ(pv,Pl,Dm,Rv):
		f='i64';nonlocal b,q;V,g,W,h=AX(Pl,Dm,Rv);X=T[Rv]/pv<=BN
		if X:q+=1
		D=[(1<<38,_H,())];K=float(i[11]);E=_N
		for B in range(11,0,-1):
			F=[];Y=_L;k=i[B-1];Z=[V[B+1+A][B]for A in range(11-B)];l,m,n=g[B],W[B],h[B]
			for(L,M,N)in D:
				C=-S(Z,N)if Z else 0
				if not Ak<=C<Al:raise OverflowError(f)
				G=(L*m>>64)+1
				if G>Am:b+=1
				H=w(G)
				if not(Ak<=C-n-H+(1<<32)-1 and C+n+H<Al):raise OverflowError(f)
				O=0 if M else C-n-H+(1<<32)-1>>32;P=C+n+H>>32;A=P-O+1
				if A<=0:continue
				Y+=k*A
				for R in range(O,P+1):
					Q=(R<<32)-C
					if Q<0:Q=-Q
					I=Q-n;I=I>>13 if I>0 else 0;a=L-(I*I*l>>64)
					if a>=0:F.append((a,M and R==0,(R,)+N))
			K+=E*Y
			if not X and len(F)>A9 and B>1:D=BP.sample(F,A9);E*=len(F)/A9
			else:D=F
			if not D:return _L,K
		c=_L;d=_L;e=_L;o=W[0];p=[V[1+A][0]for A in range(11)]
		for(L,M,N)in D:
			C=-S(p,N)
			if not Ak<=C<Al:raise OverflowError(f)
			G=(L*o>>64)+1
			if G>Am:b+=1
			H=w(G);Bz=h[0]
			if not(Ak<=C-Bz-H+(1<<32)-1 and C+Bz+H<Al):raise OverflowError(f)
			O=1 if M else C-Bz-H+(1<<32)-1>>32;P=C+Bz+H>>32;A=P-O+1
			if A>0:c+=A;d+=j*((A+7)//8)+x*A;e+=AL+AM*((A-1)//128)+AN*A+x*A
		U=E*c;r=j*J.ceil(U/8.)if U>0 else _L;return U,max(K+E*d,K+E*e+r)
	AB=AC=r=s=_L;An=[]
	for(O,c)in Ag:
		AD,t,AD,AD,AD=At.desc_b1_6d6d_cost(O,c,T[O],DESC.SIEVE_HIT,DESC.SCAN,DESC.ZERO,_H,24.,A.C_LIST_B1,A.C_B1C_ROW,A.C_HIT_LO,DESC.DA);P,AE=[],[]
		for BR in Af:
			d=AA[BR];Ao=[BQ(A[1],A[5],A[6],O)for A in d];BS=sum(J.log2(A[1])for A in d)/len(d);BT=[max(_N,A)for(C,A)in Ao];BU=[max(_L,B-y)/(T[O]/A[1])for(A,(C,B))in zip(d,Ao)];D=sum(BT)/len(BT);BW=J.sqrt(sum((A-D)**2 for A in BT)/(len(BT)*(len(BT)-1)));P.append((BS,J.log(D),BW/D));D=sum(BU)/len(BU);BW=J.sqrt(sum((A-D)**2 for A in BU)/(len(BU)*(len(BU)-1)));AE.append((BS,D,BW))
		AF=(c-t)/4e2;AG=J.log(c/t);Ap=2.*2.**DESC.DA(c)*y/(T[O]*2.*AG);E=[A[0]for A in P];W=[_L]*len(E);f=_L;g=[_L]*len(E)
		for BX in range(400):
			L=t+(BX+.5)*AF;u=AF/L/AG;Q=2.**L/(T[O]*L*AG)*AF
			if L<=E[0]:W[0]+=u;H=J.exp(P[0][1]+(E[0]-L)*J.log(2.));f+=Q*H;g[0]+=Q*H
			elif L>=E[-1]:W[-1]+=u;H=J.exp(P[-1][1]);f+=Q*H;g[-1]+=Q*H
			else:
				for F in range(len(E)-1):
					if E[F]<=L<=E[F+1]:K=(L-E[F])/(E[F+1]-E[F]);W[F]+=u*(_N-K);W[F+1]+=u*K;H=J.exp(P[F][1]*(_N-K)+P[F+1][1]*K);f+=Q*H;g[F]+=Q*H*(_N-K);g[F+1]+=Q*H*K;break
		BY=J.sqrt(sum((A*B[2])**2 for(A,B)in zip(g,P)));AH=sum(A*B[1]for(A,B)in zip(W,AE));BZ=J.sqrt(sum((A*B[2])**2 for(A,B)in zip(W,AE)));Aq=max(_L,f-Ap);Ar=max(_L,f+3.*BY-Ap);As=AH+3.*BZ;AB=max(AB,Aq);AC=max(AC,AH);r=max(r,Ar);s=max(s,As);An.append(dict(R=O,J=c,p1=t,node_net=round(Aq,3),node_net_3se=round(Ar,3),pw_clamp=round(AH,3),pw_clamp_3se=round(As,3)))
	Ba=bool(M==0 and Z==0 and A3==0 and N==0 and A2==0 and b==0 and q>0 and a<=1 and i==C.FP_CL and j==34 and r<=DESC.SIEVE_HIT and s<=DESC.SIEVE_HIT);return dict(ok=Ba,fast=G,zero_pt_stage4=_H,pulled_back_special_q=_H,exact_q32_integer_stepper=_H,fp_cl=i,hit8_blk_ir=j,disp_ir=AL,chunk_ir=AM,emit_step_ir=AN,apply_ir=round(x,3),dfs_fixed_ir=int(y),reached_child_ideals_verified=len(A0),reached_child_errs=M,gl12_pullback_errs=Z,pullback_equiv_errs=A3,small_ball_errs=N,q32_missed_true_hits=A2,u40_overflow_errs=b,exact_full_tree_runs=q,q32_table_max_ulp=a,special_q_bases_tested=len(I),ideals_tested=sum(len(A)for A in AA.values()),radii_checked=len(Ag),max_node_net=round(AB,3),max_node_net_plus_3se=round(r,3),max_pw_clamp=round(AC,3),max_pw_clamp_plus_3se=round(s,3),sieve_hit_charged=DESC.SIEVE_HIT,rows=An)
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
def verify_descbk_constants(Mv,path,bare,fast=_D):
	Y='OMEGA_BITS';Z='FIX_LLL';a='IDEAL';b='PAIR_SETUP';c='ZERO';d='SCAN';e='SIEVE_HIT';f='univ_boot_wc_ir_int';P='univ_pair_setup_p59_ir_int';G=bare;M=Mv;import re,stor_bound as r;A=DESC;s=re.compile('^\\s+[a-z][a-z0-9.]*\\b');H={};I=_G;K=1
	for g in r.ko(path):
		Q=g.strip()
		if Q.startswith('//@seg'):I=Q.split()[1];H.setdefault(I,0);K=1;continue
		if Q.startswith('//@end'):I=_G;K=1;continue
		D=g.split('//',1)[0].rstrip()
		if I is _G or not D.strip()or D.endswith(':'):continue
		if D.strip().startswith('.rept'):K=int(D.strip().split()[1]);continue
		if D.strip().startswith('.endr'):K=1;continue
		if D.strip().startswith('.'):continue
		if s.match(D):H[I]+=K
	R,S,T=H.get('desc_zero16',-1),H.get('desc_scan8_u8',-1),H.get(_M,-1)/8.;C=verify_descent_b2_fp_dfs(M,path,fast=fast);U=2800;V=26994;N=31885;W=3150000;h=R>0 and S>0 and R/1024.<=A.ZERO and S/256.<=A.SCAN;i=T>0 and T+M.C_LAT_APPLY<=A.SIEVE_HIT and C[_F]and C['q32_missed_true_hits']==0 and C['u40_overflow_errs']==0 and C['reached_child_errs']==0 and C['gl12_pullback_errs']==0 and C['max_node_net_plus_3se']<=A.SIEVE_HIT and C['max_pw_clamp_plus_3se']<=A.SIEVE_HIT;j=max(float(A[1])for A in M.load_data()[_K][_J]);k=6.*j*45.*A.mul_L(max(4,J.ceil(j/64.)));l=k<A.IDEAL;m=U+V<=N and G[P]+N+W<=A.PAIR_SETUP;n=G[f]<=A.FIX_LLL;O=1<<min(A.OMEGA_BITS,24);L=bytearray([1])*(O+1);L[0]=L[1]=0
	for E in range(2,J.isqrt(O)+1):
		if L[E]:L[E*E::E]=bytes(len(range(E*E,O+1,E)))
	F=O+1
	while any(F%A==0 for A in range(2,J.isqrt(F)+1)):F+=1
	def t(nb):
		A=0;B=F
		while B<1<<nb:B*=F;A+=1
		return A
	X=dict(A.Al);o=L.count(1);p=A.OMEGA_BITS<=24 and o<=A.BL and len(X)>=40 and all(B>=t(A[1])for(A,B)in X.items());B=A.DESCBK_TYPED;q=A.p==(A.SIEVE_HIT!=B[e])and A.r==(A.SCAN!=B[d]and A.ZERO!=B[c])and A.AN==(A.PAIR_SETUP!=B[b])and A.s==(A.IDEAL!=B[a])and A.v==(A.FIX_LLL!=B[Z])and A.w==(A.OMEGA_BITS!=B[Y]);return dict(ok=bool(h and i and l and m and n and p and q),switches_on=dict(HIT=A.p,SCANZERO=A.r,PAIR=A.AN,IDEAL=A.s,FIXB=A.v,OMEGA=A.w),switches_match_constants=q,scan_zero=dict(ok=bool(h),scan=A.SCAN,scan_typed=B[d],counted_scan_ops_per_256_cells=S,zero=A.ZERO,zero_typed=B[c],counted_zero_ops_per_1024_cells=R),sieve_hit=dict(ok=bool(i),used=A.SIEVE_HIT,typed=B[e],counted_emit_ops=T,c_lat_apply=M.C_LAT_APPLY,zero_pt_direct_12d_fp_dfs=_H,pulled_back_q32_fp_dfs=C),ideal=dict(ok=bool(l),used=A.IDEAL,typed=B[a],worst_case=k),pair_setup=dict(ok=bool(m),used=A.PAIR_SETUP,typed=B[b],proved_lll_ir=G[P],pullback_wc_ir=U,table_setup_wc_ir=V,setup_total_wc_ir=U+V,table_setup_budget_ir=N,dfs_fixed_ir=W,total_per_ideal_ir=G[P]+N+W),boot_lll=dict(ok=bool(n),used=A.FIX_LLL,typed=B[Z],proved_ir=G[f]),omega=dict(ok=bool(p),bits=A.OMEGA_BITS,typed_bits=B[Y],primes_up_to_2_bits=o,tdiv_primes_charged=A.BL,smallest_prime_entering_ecm=F,ecm_targets_checked=len(X)))