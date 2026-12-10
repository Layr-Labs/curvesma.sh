Aq='2RRZySxfASt'
Ap='8DeIvyrz5rO5cl8UgDQuZ'
Ao='4QPgxfEDC0yd'
Al='6Kb9ARJZAYV5V4KnwS9VlzPIvp'
Ak='2xHBPHmaGBnVOcSt'
Aj='2VxvrHgzKrfzIqPF3naE18Ddrqtz'
Ai='1EQTmBIhJWrcfx'
Ah='4mhbF1QWNQf6je9r9y2HjtHgJ'
s='g'
BT='t4_geom'
BU='plan59'
BV='desc_sieve_hit8'
Am='descent'
An=sorted
AN=list
AB=OverflowError
o=int
p=float
q=tuple
j=False
g=pow
k='f'
a=abs
A3=s
U=.0
V=True
W=enumerate
X=round
S=max
M=len
I=sum
E=range
Az=BV
A_=BU
B0=BT
B1=Am
BA=An
AX=AN
BC=q
BD=p
BE=o
BF=j
BG=g
BI=a
BJ=A3
BK=V
BL=U
BM=X
BO=M
AI=I
BP=E
BQ=B0
BR=A_
BS=Az
AY=bytearray
BW=B1
AJ=W
w='r'
x=map
t=BE
BX=BD
y=BA
b=BO
n=any
c=all
BY=BL
d=bool
z=BG
Z=dict
N=BP
J=BC
AZ='boot_dp.b85'
Aa='model_bn254_v6'
AK=b'\n'
A7='v0'
AL=1.
BZ=BS
Ab=BY
Ba=BW
AM=BR
Ac=BQ
A8=BK
A9=None
u='ok'
A0='little'
Ad=BF
i=Ad
A1='lll_ir'
r='s20_rows'
AA=min
Bb=b'\x00\x00'
Ae='seed0'
Af='s16'
A2=A0
AO='boot_s16.b85'
Bc=AY
A4='n'
AP=i
R=Z
h=zip
AC=AJ
e='rec'
L=A9
O=t
P=AX
K=BI
f=Ab
l=AL
C=S
F=BM
G=b
B=AI
A=N
import base64 as Bt,json as AQ,lzma as AR,math as H,random as m
from math import log2 as T
from pathlib import Path as AS
import model_bn254_v6 as D,descent_bn254_v6 as Q
AD=20261123
AT=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
AE=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
AU={}
def ctx(u=L,full=AP):
	F=full;u=D.U_BN254 if u is L else u
	if u in AU and not F:return AU[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;J=36*u**4+36*u**3+18*u**2+6*u+1;B,Q=D._pmul_h,D._pinv_h;W=D.W_COEFFS;S=Q([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in AC(W)],A)
	def C(x,y):return[(B+C)%A for(B,C)in h(B(x[0],y[0],A),B(B(x[1],y[1],A),S,A))],[(B+C)%A for(B,C)in h(B(x[0],y[1],A),B(x[1],y[0],A))]
	def X(x):C=Q([(B-C)%A for(B,C)in h(B(x[0],x[0],A),B(B(x[1],x[1],A),S,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def M(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=C(A,A)
			if B=='1':A=C(A,x)
		return A
	H=[1,0,0,0,0,0],[0]*6;Y=lambda:M(C(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),X(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//J);E=(P(AE[0]),P(AE[1]))if u==D.U_BN254 and not F else Y();assert E!=H
	if F or u!=D.U_BN254:assert M(E,J)==H
	if F and u==D.U_BN254:assert E==(P(AE[0]),P(AE[1]))
	O=[];G=E
	for c in N(128):I=C(G,G);O.append((G,I,C(I,G)));G=C(I,I)
	def Z(x,e):
		if x is not E or e>>256:return M(x,e)
		A=H;B=0
		while e:
			D=e&3
			if D:A=O[B][D-1]if A is H else C(A,O[B][D-1])
			e>>=2;B+=1
		return A
	a=D.build_exact_int_geom(D.load_data()[Ac])[0];from fractions import Fraction as b;U=b(0xa8ccdee3ccdbd36d*K(u),D.U_BN254);V=R(u=u,p=A,r=J,pw=Z,gg=E,G6=a,i3=z(3,-1,A),ref=6*T(A)+6*T(K(u)),wa=U.numerator,wb=U.denominator)
	if not F:AU[u]=V
	return V
def Bu(c,j):return lattice_e(c,m.Random(AD+j).randrange(1,c[w]))
def lattice_e(c,e):
	C=c['p'];H,L=D._pmul_h,D._pinv_h;M=D.ZK_NUM;I=c['pw'](c['gg'],e);J=H(I[1],L(I[0],C),C);F=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for K in A(6):
		N=H(J,[A*c['i3']%C for A in M[K]],C);E=[1 if A==K else 0 for A in A(6)]
		for O in A(6):G=B(AT[O][A]*N[A]for A in A(6))%C;E.append(G-C if G>C//2 else G)
		F.append(E)
	Q.bareiss_lll_12d(F,c['G6'],c['wa'],c['wb'],AP,11,40,(9,10))
	for E in F:assert D._pmul_h(J,Y(E[:6],C),C)==Y(E[6:],C)
	return F
def Y(v,p):return[B(v[A]*D.ZK_NUM[A][C]for A in A(6))*z(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in h(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):E,J,C=D.ZK_NUM,D.W_COEFFS,D._mh_int;F=[B(v[A]*E[A][C]for A in A(6))for C in A(6)];G=[B(v[6+A]*E[A][C]for A in A(6))for C in A(6)];H=C(F,F);L=C(J,H);M=C(G,G);I=K(D._norm_Kh_exact([(c['u']+1)*L[A]+2*H[A]+M[A]for A in A(6)]));assert I%9**6==0;return I//9**6
AF=[L]
def s16(N):
	if AF[0]is L:
		B=P(D._primes_upto(1<<16))
		while G(B)>1:B=[B[A]*B[A+1]if A+1<G(B)else B[A]for A in A(0,G(B),2)]
		AF[0]=B[0]
	E=N;C=H.gcd(AF[0],E);F=1
	while C>1:
		while E%C==0:E//=C;F*=C
		C=H.gcd(C,E)
	return T(F)
AV=1560000000
C_LLL_CAP=AV
A5=41000000000
Bv=1
def dv_wc(u_l,d_l):B=u_l;A=d_l;D=C(1,B-A+1);return 17*D*A+68*D+8*B+8*A+60 if A>=2 else 19*D+8*B+68
def bareiss_lll_12d_counted(B_,G6,sa_num,sa_den):
	G=B_;F=[1]+[0]*12;U=[[0]*12 for A in A(12)];A2=[[H.sumprod(B,A[:6])for B in G6]for A in G];A3=[[H.sumprod(B,A[6:])for B in G6]for A in G];n=288000
	for D in A(12):
		A4,A5,N=A2[D],A3[D],U[D]
		for Q in A(D+1):
			o,A6=G[Q],U[Q];Y=H.sumprod(A4,o[:6])*sa_num+H.sumprod(A5,o[6:])*sa_den
			for B in A(Q):p=F[B+1]*Y-N[B]*A6[B];d=C(1,(K(p).bit_length()+63)//64);V=C(1,(F[B].bit_length()+63)//64);n+=12*V*V+dv_wc(d,V);Y=p//F[B]
			if Q<D:N[Q]=Y
			else:F[D+1]=Y
	q=C(1,(F[12].bit_length()+63)//64);I=C(n,6188*q*q)
	for(A7,A8)in((11,40),(9,10)):
		B=1
		while B<12:
			I+=20;E=U[B];R=G[B]
			for D in A(B-1,-1,-1):
				L=E[D]
				if not L:continue
				J=F[D+1];V=C(1,(J.bit_length()+63)//64);I+=8*V+28
				if L>0:
					if L<<1>J:S=((L<<1)+J)//(J<<1)
					else:continue
				elif-L<<1>J:S=-(((-L<<1)+J)//(J<<1))
				else:continue
				d=C(1,(K(L).bit_length()+64)//64);A9=C(1,(J.bit_length()+64)//64);r=K(S).bit_length();e=C(1,(r+63)//64);Z=G[D];a=U[D];s=C(K(A)for A in Z).bit_length();AA=C(1,(s+63)//64);I+=dv_wc(d,A9)+(109 if r<=127 and s<=127 else 60*e*AA+240)
				for Q in A(D):I+=5*e*C(1,(K(a[Q]).bit_length()+63)//64)+12
				I+=5*e*V+12
				if S==1:
					R[:]=P(x(O.__sub__,R,Z))
					if D:E[:D]=P(x(O.__sub__,E[:D],a[:D]))
				elif S==-1:
					R[:]=P(x(O.__add__,R,Z))
					if D:E[:D]=P(x(O.__add__,E[:D],a[:D]))
				else:
					R[:]=[R[A]-S*Z[A]for A in A(12)]
					if D:E[:D]=[E[A]-S*a[A]for A in A(D)]
				E[D]=L-S*J
			W,b,c,T=F[B],F[B-1],F[B+1],E[B-1];t=W.bit_length();u=b.bit_length();v=c.bit_length();AB=K(T).bit_length();M=C(1,(t+63)//64);f=C(1,(u+63)//64);g=C(1,(v+63)//64);X=C(1,(AB+63)//64);I+=15*M*M+5*(f*g+X*X)+20*(M+f+g+X)+40
			if A8*(b*c+T*T)<A7*W*W:
				G[B-1],G[B]=R,G[B-1];w=U[B-1]
				if B>1:w[:B-1],E[:B-1]=E[:B-1],w[:B-1]
				y=C(u,t,v)
				for D in A(B+1,12):N=U[D];h,i=N[B-1],N[B];z=h*T+i*b;A0=h*c-i*T;j=K(h).bit_length();k=K(i).bit_length();l=C(1,(j+63)//64);m=C(1,(k+63)//64);AC=C(1,(K(z).bit_length()+63)//64);AD=C(1,(K(A0).bit_length()+63)//64);I+=116 if y<=64 and C(j,k)<=191 else 207 if y<=128 and C(j,k)<=191 else C(44*C(l,m)*M,5*(l*X+m*f+l*g+m*X)+dv_wc(AC,M)+dv_wc(AD,M)+40);N[B-1]=z//W;N[B]=A0//W
				A1=b*c+T*T;I+=dv_wc(C(1,(A1.bit_length()+63)//64),M)+22*M+35;F[B]=A1//W;B=B-1 if B>1 else 1
			else:B+=1
	return G,I
Bw=bareiss_lll_12d_counted
def lattice_e_counted(c,e):
	C=c['p'];G,M=D._pmul_h,D._pinv_h;N=D.ZK_NUM;H=c['pw'](c['gg'],e);I=G(H[1],M(H[0],C),C);J=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for K in A(6):
		O=G(I,[A*c['i3']%C for A in N[K]],C);E=[1 if A==K else 0 for A in A(6)]
		for P in A(6):F=B(AT[P][A]*O[A]for A in A(6))%C;E.append(F-C if F>C//2 else F)
		J.append(E)
	L,Q=bareiss_lll_12d_counted(J,c['G6'],c['wa'],c['wb'])
	for E in L:assert D._pmul_h(I,Y(E[:6],C),C)==Y(E[6:],C)
	return L,Q
Bx=lattice_e_counted
AW={}
def sample_with_ir(j,u=L):
	B=ctx(u);H=m.Random(AD+j).randrange(1,B[w]);I,G=lattice_e_counted(B,H);A=I[0]
	if u is L:AW[j]=A
	if C(K(A)for A in A[:6]).bit_length()<128 and C(K(A)for A in A[6:]).bit_length()<160:
		E=ng(B,A)
		if E and D.is_ideal_primitive_oh(A[:6],A[6:]):return[1,1,[0],[F(100*(T(E)-B['ref']))],[0,0],[F(100*s16(E))]],G
	return[0,0,[],[],[0,0],[]],G
def sample(j,u=L):
	B=ctx(u);G=m.Random(AD+j).randrange(1,B[w]);A=lattice_e(B,G)[0]
	if u is L:AW[j]=A
	if C(K(A)for A in A[:6]).bit_length()<128 and C(K(A)for A in A[6:]).bit_length()<160:
		E=ng(B,A)
		if E and D.is_ideal_primitive_oh(A[:6],A[6:]):return[1,1,[0],[F(100*(T(E)-B['ref']))],[0,0],[F(100*s16(E))]]
	return[0,0,[],[],[0,0],[]]
def lll_eb_replay_audit(js):
	L=load();A=L[A1];D=G(A);I=B(A)/D;M=B((A-I)**2 for A in A)/(D-1);T=H.sqrt(M);N=1e-09;O=H.log(2./N);U=H.sqrt(2.*M*O/D)+7.*A5*O/(3.*(D-1));Q=I+U;V=[];J=[];K=[]
	for E in js:
		W,S=sample_with_ir(E);V.append(S)
		if W!=L[e][E]:J.append(E)
		if S!=A[E]:K.append(E)
	return R(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=Ab,replayed=P(js),rec_mismatches=J,ir_mismatches=K,n_iid=D,wc_bound=A5,univ_wc_ir=40692920651,legacy_swap_univ_wc_ir=40692920651,bsg_flow_univ_wc_ir=28998985006,mean_ir=F(I,1),std_ir=F(T,1),max_ir=C(A),min_ir=AA(A),delta=N,iid_surrogate_eb_envelope_1e9=F(Q,1),c_lll_eb_charged=AV,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=c(A<=A5 for A in A),ok=not J and not K and A5>=40692920651 and Q<=AV and c(A<=A5 for A in A))
By=lll_eb_replay_audit
v=[L]
def s20_split(N_):
	if v[0]is L:
		B=P(D._primes_upto(1<<20))
		def C(arr):
			B=P(arr)
			while G(B)>1:B=[B[A]*B[A+1]if A+1<G(B)else B[A]for A in A(0,G(B),2)]
			return B[0]
		v[0]=C([A for A in B if A<=1<<16]),C([A for A in B if A>1<<16])
	def E(val,P_):
		B=val;A=H.gcd(P_,B);C=1
		while A>1:
			while B%A==0:B//=A;C*=A
			A=H.gcd(A,B)
		return T(C)
	return E(N_,v[0][0]),E(N_,v[0][1])
def prod_s20_audit(js):
	i=load();N=i[r];O=ctx();Q=[]
	for I in js:
		E=AW.get(I)
		if E is L:j=m.Random(AD+I).randrange(1,O[w]);E=lattice_e(O,j)[0]
		k=1 if C(K(A)for A in E[:6]).bit_length()<128 and C(K(A)for A in E[6:]).bit_length()<160 and D.is_ideal_primitive_oh(E[:6],E[6:])else 0
		if k:Z=ng(O,E);l,n=s20_split(Z);a=[1,Z.bit_length(),F(100*l),F(100*n)]
		else:a=[0,0,0,0]
		if a!=N[I]:Q.append(I)
	o=m.Random(20261206);J=[];S=[];U=[];V=[];W=[]
	for(p,b,q,s)in N:
		if not p:continue
		J.append(q/1e2);S.append(s/1e2);W.append(o.randrange(1<<b-1,1<<b))
	if v[0]is L:s20_split(1)
	t,u=v[0]
	def d(vals,P_):
		E=[]
		for F in A(0,G(vals),1024):
			I=vals[F:F+1024];B=P(I)
			while G(B)>1:B=[B[A]*B[A+1]if A+1<G(B)else B[A]for A in A(0,G(B),2)]
			K=H.gcd(P_,B[0])
			for L in I:
				D=L;C=H.gcd(K,D);J=1
				while C>1:
					while D%C==0:D//=C;J*=C
					C=H.gcd(C,D)
				E.append(T(J))
		return E
	U=d(W,t);V=d(W,u)
	def M(arr):A=arr;C=G(A);D=B(A)/C;return F(D,4),F(H.sqrt(B((A-D)**2 for A in A)/(C-1)/C),4)
	e=[A+B for(A,B)in h(J,S)];f=[A+B for(A,B)in h(U,V)];g={str(A):R(prod=B(1 for B in e if B>=A),rand=B(1 for B in f if B>=A),ratio=F(B(1 for B in e if B>=A)/C(1,B(1 for B in f if B>=A)),3))for A in(15,25,35,45,55)};X,x=M(S);Y,y=M(V);z,A0=M(J);A1,A2=M(U);n_=G(J);mj,ms=B(J)/n_,B(S)/n_;r_=B((A-mj)*(B-ms)for(A,B)in h(J,S))/H.sqrt(B((A-mj)**2 for A in J)*B((A-ms)**2 for A in S));po,pc=An(e)[-10],An(f)[-10];pr=po/pc;return R(replayed=P(js),mismatches=Q,n_lattices=G(N),n_primitive_B0=n_,s16_prod=[z,A0],s16_rand=[A1,A2],s16_20_prod=[X,x],s16_20_rand=[Y,y],s16_20_ratio=F(X/C(1e-09,Y),4),interband_corr_s16_s16_20=F(r_,4),p98_joint_s20_obs_bits=F(po,4),p98_joint_s20_ctrl_bits=F(pc,4),p98_obs_over_ctrl=F(pr,4),tail_s20_survival=g,ok=not Q and X>=.75*Y and c(A['ratio']>=.95 for A in g.values())and K(r_)<.2 and pr>=.85)
def Bz(g):
	s16(1);A=H.gcd(AF[0],g)
	while A>1:
		while g%A==0:g//=A
		A=H.gcd(A,g)
	return g
def gate_norm_bits():
	from fractions import Fraction as E;G=[[E(A,3)for A in A]for A in D.ZK_NUM]
	def J(a,b):
		B=[E(0)]*11
		for G in A(6):
			for C in A(6):B[G+C]+=a[G]*b[C]
		for F in A(10,5,-1):
			H=B[F]
			if H:
				for C in A(6):B[F-6+C]-=H*D.H_COEFFS[C]
				B[F]=E(0)
		return B[:6]
	I=lambda q:[O(B(AT[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];F=[[I(J(G[B],G[A]))for A in A(6)]for B in A(6)];L=C(B(K(F[B][D][C])for B in A(6)for D in A(6))for C in A(6));M=H.sqrt(C(B(B(K(F[A][C][D])for A in A(6))**2 for D in A(6))for C in A(6)));N=I([E(A)for A in D.W_COEFFS]);P=C(B(K(B(N[A]*F[A][D][C]for A in A(6)))for D in A(6))for C in A(6));return 6.*(T(M)+T(((D.U_BN254+1)*P+2.)*2.**256+2.**320)+T(L))
def Bd(name,raw):
	M='ir0';S,Y,F=AR.decompress(__import__(Aa).b94d(raw)).partition(AK);D=AQ.loads(S);C=D[A4];J=F[:C];G=B(J)
	if name==AO:
		K=F[C:C+2*G];E=0;N=[]
		for H in J:N.append([O.from_bytes(K[2*(E+A):2*(E+A)+2],A2)+D[A7]for A in A(H)]);E+=H
		L={Af:N}
		if M in D:T=F[C+2*G:C+2*G+4*C];L[A1]=[O.from_bytes(T[4*A:4*A+4],A2)+D[M]for A in A(C)]
		if r in D:L[r]=D[r]
		return L
	U=F[C:2*C];V=F[2*C:3*C];W=F[3*C:3*C+G];K=F[3*C+G:3*C+3*G];E=0;P=[]
	for I in A(C):
		H=J[I];Q=0;R=[]
		for X in W[E:E+H]:Q+=X;R.append(Q)
		P.append([U[I]+D['a0'],V[I]+D['a1'],R,[O.from_bytes(K[2*(E+A):2*(E+A)+2],A2)+D[A7]for A in A(H)],D['xy'][I]]);E+=H
	return{Ae:D[Ae],A4:C,e:P}
def Ag(name):return Bd(name,(AS(__file__).resolve().parent/name).read_bytes())
AG=[L]
def load():
	if AG[0]is L:
		A=Ag(AZ);B=Ag(AO);D=B[Af];assert G(D)==G(A[e])==A[A4]
		for(C,E)in h(A[e],D):assert G(E)==G(C[2])==G(C[3]);C.append(E)
		if A1 in B:A[A1]=B[A1]
		if r in B:A[r]=B[r]
		AG[0]=A
	return AG[0]
def Be(js):
	J=__import__(Aa).b94d;K=AS(__file__).resolve().parent;S,T,F=AR.decompress(J((K/AZ).read_bytes())).partition(AK);G=AQ.loads(S);C=G[A4];I=F[:C];H=B(I);U,T,L=AR.decompress(J((K/AO).read_bytes())).partition(AK);M=AQ.loads(U);V=L[:M[A4]];W=L[C:C+2*H];X=F[C:2*C];Y=F[2*C:3*C];Z=F[3*C:3*C+H];a=F[3*C+H:3*C+3*H];N={}
	for D in js:
		E=B(I[:D]);P=I[D];Q=0;R=[]
		for b in Z[E:E+P]:Q+=b;R.append(Q)
		N[D]=[X[D]+G['a0'],Y[D]+G['a1'],R,[O.from_bytes(a[2*(E+A):2*(E+A)+2],A2)+G[A7]for A in A(P)],G['xy'][D],[O.from_bytes(W[2*(E+A):2*(E+A)+2],A2)+M[A7]for A in A(V[D])]]
	return N
def replay(js,full=AP):
	A=js
	if full:ctx(full=A8)
	A=P(A);C=Be(A)if AG[0]is L and G(A)<=8 else load()[e];B=[A for A in A if sample(A)!=C[A]];return R(replayed=A,mismatches=B,generator_recomputed=full,ok=not B)
def alpha16(S=L):S=S or load();M=[B(A[5])/1e2 for A in S[e]];E=[G(A[5])for A in S[e]];A=G(M);J=B(M)/B(E);P=B(E)/A;Q=H.sqrt(B((A-J*B)**2 for(A,B)in h(M,E))/(A-1)/A)/P;N=B(T(A)/(A-1)for A in D._primes_upto(1<<16));X=.08;I=[[2.**(X*A/1e2)for A in A[5]]for A in S[e]];K=B(E);O=B(x(B,I))/K;U=[(B(A)**2-B(A*A for A in A))/O**2 for A in I];V=[G(A)*(G(A)-1)for A in I];L=B(V);W=B(U)/L if L else f;Y=H.sqrt(B((A-W*B)**2 for(A,B)in h(U,V))/(A-1)/A)/(L/A)if L else f;Z=((K*O)**2-B(B(A)**2 for A in I))/O**2/(K*K-B(G(A)**2 for A in I));a=B(A[4][0]for A in S[e]);b=B(G(A[5])*(G(A[5])-1)//2 for A in S[e]);return R(kept_pairs=b,kept_pairs_sharing_a_prime_above_2_16=a,max_shared_rough_bits=C(A[4][1]for A in S[e]),kept=B(E),lattices=A,mean_kept=F(P,3),mean_s16=F(J,4),se_lattice=F(Q,4),e_uniform=F(N,4),alpha_emp=F(N-J,4),alpha_emp_plus_3se=F(N-J+3*Q,4),pair_moment_k008_within_lattice=F(W,4),pair_moment_k008_within_se=F(Y,4),pair_moment_k008_between_lattices=F(Z,4))
def Bf(n,lim=15000):
	if n%2==0:return 2
	for F in(1,3,5,7):
		B=2;C=D=G=1;I=0
		while C==1 and I<lim:
			M=B
			for N in A(D):B=(B*B+F)%n
			J=0
			while J<D and C==1 and I<lim:
				E=B;L=AA(128,D-J)
				for N in A(L):B=(B*B+F)%n;G=G*K(M-B)%n
				C=H.gcd(G,n);J+=L;I+=L
			D<<=1
		if C==n:
			while 1:
				E=(E*E+F)%n;C=H.gcd(K(M-E),n)
				if C>1:break
		if 1<C<n:return C
	return 0
def Bg(n,mp):
	E=[];B=[n]
	while B:
		A=B.pop()
		if A<=1:continue
		if D._isp(A):
			if A>mp:return i,()
			E.append(A);continue
		C=Bf(A,30000 if A<=mp else 15000)
		if C<=1 or C==A:return i,()
		B.append(C);B.append(A//C)
	return A8,E
A6=L
def matched_3g_accept_audit(u_val=-3,n_lat=300):
	V=n_lat;W=u_val;global A6;import functools as AS,fd_bounds as A0;from math import floor as AT,ceil as A1,sqrt;E,M,i,X,j,k,N=(13.,38.6,91,13,96,2,57.5)if W==-3 else(16.,47.5,91,13,96,2,74.);n=(M-E)/j;A2=(Q.BOOT_KM1,F(Q.BOOT_TAU15/132e1*N,2)),(Q.BOOT_KM,F(Q.BOOT_TAU2/132e1*N,2));P=J((E+A*n,B)for(A,B)in A2);AU,AV=A0.df_sg(E,M,i,X,j,k,N,A2);AW,AX=A0.df_sg(E,M,i,X,j,k,N,())
	@AS.lru_cache(L)
	def A3(m,fg=1):
		M,B=(AU,AV)if fg else(AW,AX);H=f
		for(F,I)in M.items():
			N=AA(G(I)-1,AT((m-F*B-F*E)/B))+1
			for J in A(C(0,N)):
				K=I[J]
				if K:L=m-F*E-J*B+Q.BOOT_ALPHA_G;H+=K*(D.rho(L/E)if L>0 else l)
		return H
	if A6 is L:
		Y=1<<17;Z=Bc(b'\x01')*(Y+1);Z[:2]=Bb
		for I in A(2,O(Y**.5)+1):
			if Z[I]:Z[I*I::I]=b'\x00'*((Y-I*I)//I+1)
		A4=[A for A in A(2,Y+1)if Z[A]];A6=[]
		for A5 in A(0,G(A4),256):
			A7=A4[A5:A5+256];A8=1
			for I in A7:A8*=I
			A6.append((A8,A7))
	o=ctx(W);AY=E+k*n;AZ=E+i*n;A9,Aa,Ab,AB,AC=2.**AY,2.**E,2.**AZ,2.**M,2.**N;a=[(2.**A,2.**B)for(A,B)in P];AD=m.Random(20261206+W);b=[];p=[];AE=[];AF=[];q=[];AG=[];AH=0;e=[0,0,0];g=[0,0,0];r=0;s=0;t=0;u=0;rO=rC=0
	for _ in A(V):
		Ac=lattice_e(o,AD.randrange(1,o[w]));h=[];S=Ac[0]
		if C(K(A)for A in S[:6]).bit_length()<128 and C(K(A)for A in S[6:]).bit_length()<160:
			AI=ng(o,S)
			if AI and D.is_ideal_primitive_oh(S[:6],S[6:]):h.append(AI)
		AH+=G(h)
		def AJ(nums,is_c=0):
			E=is_c;nonlocal r,s,t,u,rO,rC;L=1
			for C in nums:L*=C
			M=[]
			for(b,d)in A6:
				N=H.gcd(L,b)
				if N>1:M+=[A for A in d if N%A==0]
			Q=R=0;S=U=f
			for C in nums:
				V=T(C);S+=A3(A1(V),1);U+=A3(A1(V),0);D=F=C;K=[]
				for B in M:
					while F%B==0:
						F//=B;K.append(B)
						if B<=A9:D//=B
				if D>AC:continue
				(g if E else e)[0]+=1
				if F>1:
					h,i=Bg(F,O(AB))
					if not h:continue
					K.extend(i)
				D=C;I=[C]*G(P);J=W=0;Y=0
				for B in K:
					if B<=A9:D//=B
					for Z in A(G(P)):
						if B<=a[Z][0]:I[Z]//=B
					if B>AB:Y=1
					elif B>Ab:W+=1
					elif B>Aa:J+=1
				if I[0]<=a[0][1]:
					(g if E else e)[1]+=1
					if I[1]<=a[1][1]:(g if E else e)[2]+=1
				if not Y and D<=AC and J<=X and W<=1:
					R+=1
					if c(I[A]<=a[A][1]for A in A(G(P))):
						Q+=1;rr=D<=AC**.85 and J<=X-2 and c(I[A]<=a[A][1]**.85 for A in A(G(P)))
						if E:u+=1;s+=J<=2;rC+=rr
						else:t+=1;r+=J<=2;rO+=rr
			return Q,S,R,U
		Ad,Ae,Af,Ag=AJ(h,0);Ah,_,Ai,_=AJ([AD.randrange(C(2,O(A*.99)),O(A*1.01)+2)for A in h],1);b.append(Ad);p.append(Ae);AE.append(Af);AF.append(Ag);q.append(Ah);AG.append(Ai)
	U,v,AK,AL,x,AM=B(b),B(p),B(AE),B(AF),B(q),B(AG);AN=U/C(1e-30,v);Aj=m.Random(42);AO=[[Aj.randrange(V)for A in A(V)]for B in A(2000)];AP=y(B(b[A]for A in A)/C(1e-30,B(p[A]for A in A))for A in AO);AQ=y(B(b[A]for A in A)/C(1,B(q[A]for A in A))for A in AO);AR,Ak=AP[50],AP[1949];Al,Am=AQ[50],AQ[1949];z=l/Q.BA;rR=F(rO/C(1,rC),4);return R(u=W,sampling='zero_abort_1cand_B0_only_iid_uniform_e',bootstrap='paired_lattice_ratio_resample_o3_m3_and_o3_c3',lattices=V,kept=AH,LB=E,L_top=M,cap_A=X,ratio_Ltop_LB=F(M/E,3),n_gates=1+G(P),use_3g_obs=U,use_3g_ctrl=x,use_3g_mod=F(v,2),use_3g_obs_vs_mod=F(AN,4),use_3g_obs_vs_ctrl=F(U/C(1,x),4),use_3g_paired_boot_ci95=[F(AR,4),F(Ak,4)],use_3g_paired_ctrl_ci95=[F(Al,4),F(Am,4)],min_ratio_req=F(z,4),use_3g_rare_obs=rO,use_3g_rare_ctrl=rC,rare_rung_obs_vs_ctrl=rR,use_1g_obs=AK,use_1g_ctrl=AM,use_1g_mod=F(AL,2),ret_3g_vs_1g_obs=F(U/C(1,AK),4),ret_3g_vs_1g_ctrl=F(x/C(1,AM),4),ret_3g_vs_1g_mod=F(v/C(1e-30,AL),4),gate_surv_obs_vs_ctrl=[F(e[A]/C(1,g[A]),3)for A in A(3)],cap_A2_ret_obs_vs_ctrl=[F(r/C(1,t),3),F(s/C(1,u),3)],scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=d(U>=10 and AN>=z and AR>=z and rR>=z))
def prod_df_sg_bridge_audit(n_mc=4000):
	I=n_mc;import fd_bounds as n;from math import floor as o,log,factorial as p,sqrt;E,K,L,U,V=59.,175.,13,91,132e1;Z=(Q.BOOT_KM1,Q.BOOT_TAU15),(Q.BOOT_KM,Q.BOOT_TAU2);M={}
	for W in(96,192):X=W//96;q,P=n.df_sg(E,K,U*X,L,W,2*X,V,J((A*X,B)for(A,B)in Z));M[W]={A:B(I*(D.rho((A-B*E-H*P+Q.BOOT_ALPHA_G)/E)if A-B*E-H*P+Q.BOOT_ALPHA_G>0 else l)for(B,F)in q.items()for(H,I)in AC(F[:C(0,AA(G(F)-1,o((A-B*P-B*E)/P))+1)])if I)for A in(1800,1850,1900)}
	N=R(params=R(LB=E,L_top=K,cap_A=L,r_mid=U,tau1=V,n_gates=3,boot_alpha_g=Q.BOOT_ALPHA_G),df96_over_df192={str(A):F(M[96][A]/M[192][A],5)for A in(1800,1850,1900)});a=c(M[96][A]<M[192][A]for A in(1800,1850,1900))
	if I>0:
		r=log(K/E);s=E+U*(K-E)/96.;t=E+2*(K-E)/96.;v=[(E+A*(K-E)/96.,B)for(A,B)in Z];w=[r**A/p(A)for A in A(L+2)];x=K/E;y=m.Random(20261206);b={A:f for A in(1800,1850,1900)};e={A:f for A in(1800,1850,1900)};g={A:f for A in(1800,1850,1900)}
		for _ in A(I):
			z=[E*x**y.random()for A in A(L+1)]
			for Y in A(L+2):
				S=z[:Y];h=B(1 for A in S if A>s)
				if h>1 or Y-h>L:continue
				if B(A for A in S if A>t)>V:continue
				A0=c(B(A for A in S if A>C)<=A for(C,A)in v);A1=B(S);A2=w[Y]
				for H in(1800,1850,1900):
					i=H-A1+Q.BOOT_ALPHA_G;T=A2*(D.rho(i/E)if i>0 else l);g[H]+=T
					if A0:b[H]+=T;e[H]+=T*T
		j={}
		for H in(1800,1850,1900):O=b[H]/I;A3=sqrt(C(f,e[H]/I-O*O)/I);k=O/M[96][H];j[str(H)]=R(cont_over_df96=F(k,3),se_rel=F(A3/O,4),cont_3g_over_1g=F(O/(g[H]/I),4));a&=k>=1.75
		N['cont_mc']=j;N['n_mc']=I
	N['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';N[u]=d(a);return N
def _bh(v,m,i):return[[m if b==0 else 0 for b in N(12)]]+[[-v[b]*i%m-(m if-v[b]*i%m>m//2 else 0)if c==0 else 1 if c==b else 0 for c in N(12)]for b in N(1,12)]
def _q32_mk(Mv,path=L):
	import v20_lat_b2 as Hv
	path=path or str(AS(__file__).resolve().parent/'kernels_v32.s');BZ,AE=Hv.fp_prices_from_kernels(path);u_=BZ+[C(BZ[2:])];AP,Ba,Bb,Bc=AE[BV],AE['wheel_disp4'],AE['chord_chunk'],AE['emit9_step1'];Ap=Mv.C_LAT_APPLY+.06;c_={O(k):v for(k,v)in Mv.load_data()[Am]['cells'].items()};AT,s_,S2,BJ,v64,qc=Hv.AE,Hv.Al,1<<32,1<<40,(1<<64)-1,{};M1=S2-1;E0=J(AT[64<<11]if x==0 else AT[(64-x.bit_length())<<11|(x<<(11-x.bit_length()))]for x in N(2048))
	def tbl(Pl,Dm,Rv):
		J_=Rv*Rv;P_=[[0]*12 for _ in N(12)];K_,L_,M_,G_=[0]*12,[0]*12,[0]*12,[0]*12
		for a in N(12):
			for q in N(a+1,12):P_[q][a]=F((Dm[q][a]<<32)//Pl[a+1])
			K_[a]=O(AA(v64,(Pl[a+1]<<64)//(Pl[a]*J_)));L_[a]=O(((Pl[a]*J_<<38)+Pl[a+1]-1)//Pl[a+1])
		for c0 in N(11,-1,-1):M_[c0]=H.isqrt((Pl[c0]*J_+Pl[c0+1]-1)//Pl[c0+1])+1+B((M_[a]+1)//2 for a in N(c0+1,12))
		for a in N(12):G_[a]=F(B(M_[a]for a in N(a+1,12))+1)
		H0=K_[1]>>26;N0=(2*(G_[1]+s_(((1<<38)*L_[1]>>64)+1))>>32)+2;R0=G_[1]+8191;return P_,K_,L_,G_,H0,2*H0,O(2*R0*H0+(N0+1<<32)),O(2*R0*H0+(N0+3<<32))
	def dg(pv,Pl,Dm,Rv,B7_,rng,st_,d2_=1800.):
		_k=id(Pl),Rv;qt=qc.get(_k)
		if qt is L:K_,d_,R_,T_,AI_,AJ_,AK_,AL_=tbl(Pl,Dm,Rv);gr=J(J(K_[a+1+b][a]for b in N(11-a))for a in N(12));AQ_=J(K_[2+a][1]for a in N(10));AR_=J(K_[2+a][0]for a in N(10));qt=qc[_k]=K_,d_,R_,T_,AI_,AJ_,AK_,AL_,gr,AQ_,AR_
		else:K_,d_,R_,T_,AI_,AJ_,AK_,AL_,gr,AQ_,AR_=qt
		ex=c_[Rv]/pv<=d2_
		if ex:st_[1]+=1
		def al(t1):
			if t1>=BJ:st_[0]+=1;return s_(t1+1)
			if t1<2048:return E0[t1]
			b=t1.bit_length();return AT[(64-b)<<11|(t1>>b-11)]
		H_=[(1<<38,V,())];W_=p(u_[11]);C_=1.;sp=H.sumprod
		for a in N(11,1,-1):
			I_=[];f_=U;AM_=u_[a-1];g_=gr[a];AN_,AO_,F_=d_[a],R_[a],T_[a];ap=I_.append
			for(h,i,j_)in H_:
				G_=-sp(g_,j_)if g_ else 0
				if not-(1<<63)<=G_<1<<63:raise AB('i64')
				L_=al(h*AO_>>64)
				if not(-(1<<63)<=G_-F_-L_+M1 and G_+F_+L_<1<<63):raise AB('i64')
				k=0 if i else G_-F_-L_+M1>>32;l_=G_+F_+L_>>32;m_=l_-k+1
				if m_<=0:continue
				f_+=AM_*m_;df_=(k<<32)-G_
				for X in N(k,l_+1):
					n_=-df_ if df_<0 else df_;df_+=S2
					if n_<=F_:ap((h,i and X==0,X,j_))
					else:
						o=n_-F_>>13;q=h-(o*o*AN_>>64)
						if q>=0:ap((q,j,X,j_))
			W_+=C_*f_
			if not ex and G(I_)>B7_:H_=rng.sample(I_,B7_);C_*=G(I_)/B7_
			else:H_=I_
			if not H_:return U,W_
			H_=[(h,i,(X,)+j_)for(h,i,X,j_)in H_]
		r_=h8=d1=np=0;y_=U;AS_,z_,AT_=R_[1],T_[1],d_[1];AU_,A0_,Y_=R_[0],T_[0],K_[1][0];AV_=M1-z_;AW_=M1-A0_;AX_=u_[0]
		for(A1_,__,A2_)in H_:
			N_=-sp(AQ_,A2_);A3_=-sp(AR_,A2_)
			if not(-(1<<63)<=N_<1<<63 and-(1<<63)<=A3_<1<<63):raise AB('i64')
			A5_=al(A1_*AS_>>64);O_=N_+AV_-A5_>>32;A6_=N_+z_+A5_>>32
			if O_>A6_:continue
			A7_=A6_-O_;A8_=A7_+1;y_+=AX_*A8_;A9_=A7_*AK_+AL_
			if A9_>v64:raise AB('u64')
			P_=N_-(O_<<32);AC_=(-P_ if P_<0 else P_)>>13;Z_=A1_+(A9_>>32)-(AC_*AC_*AT_>>64);AD_=(S2-2*P_)*AI_>>32;AE_=A3_-Y_*O_;AF_=AE_+AW_;AG_=AE_+A0_
			for _ in N(A8_):
				if Z_<0:
					if AD_>=0:break
				else:
					AH_=al(Z_*AU_>>64);B_=(AG_+AH_>>32)-(AF_-AH_>>32)+1
					if B_>0:r_+=B_;h8+=(B_+7)>>3;d1+=(B_-1)>>7;np+=1
				Z_-=AD_;AD_+=AJ_;AF_-=Y_;AG_-=Y_
		b_=C_*r_;w_=AP*h8+Ap*r_;x_=Ba*np+Bb*d1+(Bc+Ap)*r_;Aa_=AP*H.ceil(b_/8.)if b_>0 else U;return b_,W_+C_*y_+C(C_*w_,C_*x_+Aa_)
	return c_,u_,BZ,AE,Ap,tbl,dg
def u13_post_selection_h5c_audit():
	p='live_d2_chains';from fractions import Fraction as b;AE=D.load_data()[Ac];U=D.load_witnesses()['pgf_campaign'];M=U['tower'];q,I,AF,AG,AH=O(M['u_t']),O(M['lb']),O(M['nA']),O(M['nB']),O(M['miss_fb_step']);AI,AJ,V=1<<I,1<<AF,1<<AG;c,e=D.ZK_NUM,D.W_COEFFS;AK=[-4-A if B==0 else-A for(B,A)in AC(e)];r=[b(A,3)for A in D.SIGMA_NUM];g=[[b(1)]+[b(0)]*5,r]
	for _ in A(4):g.append(D._pmul_h_q(g[-1],r))
	s=J(J(O(3*g[A][B])for A in A(6))for B in A(6));E=D._mh_k;t=H.sumprod
	def v(p):B=J(t(A,p)for A in s);F=J(t(A,B)for A in s);C=E(E(p,B,44),F,88);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def N(pa,pb):B=E(e,pa,44);return v(J(q*B[A]-pb[A]for A in A(6)))//729
	def S(pa,pb):B=E(AK,pb,44);return v(J(pa[A]+B[A]for A in A(6)))//729
	def W(xs):
		B=P(xs)
		while G(B)>1:B=[B[A]*B[A+1]if A+1<G(B)else B[A]for A in A(0,G(B),2)]
		return B[0]if B else 1
	h=D._primes_upto(AI);X=[A for A in h if A>2048];w=[B for(A,B)in AC(X)if A%AH==0];x=W(w);y=W(X);AM,AN=W([A for A in h if A<=256]),W([A for A in h if 256<A<=2048])
	def Y(nv):
		for B in(AM,AN,y):
			while nv>1:
				A=H.gcd(nv,B)
				if A==1:break
				nv//=A
		return nv
	def Z(cf):
		C=cf
		if C==1:return A8
		if C<1<<2*I:return C<=V
		if C>V*V or D._isp(C):return i
		E=[];F=[C]
		while F:
			A=F.pop()
			if A==1:continue
			if A<1<<2*I or D._isp(A):
				if A>V:return i
				E.append(A)
				if G(E)>2:return i
				continue
			H=D._brent(A)
			if H==A:return i
			F.extend((H,A//H))
		J=B(1 for A in E if A>AJ);return G(E)-J<=1 and J<=1
	AO=D.build_exact_int_geom(AE)[0];A0=[((A,1),)for A in A(12)]+[((B,1),(C,D))for B in A(12)for C in A(B+1,12)for D in(1,-1)]+[((B,1),(C,E),(D,F))for B in A(12)for C in A(B+1,12)for D in A(C+1,12)for E in(1,-1)for F in(1,-1)]
	def j(v,sv,qv):
		C=[1]
		for D in A(5):C.append(C[-1]*sv%qv)
		return B(v[D]*B(c[D][A]*C[A]for A in A(6))for D in A(6))*z(3,-1,qv)%qv
	def AP(c,sv,qv):
		C=[1]
		for D in A(5):C.append(C[-1]*sv%qv)
		return B(c[A]*C[A]for A in A(6))%qv
	def A1(sd,qv,sv,rh):
		E=qv;G=[j([1 if A==B else 0 for A in A(6)],sv,E)for B in A(6)];H=z(G[0],-1,E);D=[[0]*12 for A in A(12)];D[0][0]=E
		for C in A(1,6):D[C][C]=1;D[C][0]=-G[C]*H%E
		for C in A(6):D[6+C][6+C]=1;D[6+C][0]=rh*G[C]*H%E
		Q.bareiss_lll_12d(D,AO,121,25,i);F=[([B(C[A]*c[A][D]for A in A(6))for D in A(6)],[B(C[6+A]*c[A][D]for A in A(6))for D in A(6)])for C in D];return D,[A[0]for A in F]+[[-A for A in A[0]]for A in F],[A[1]for A in F]+[[-A for A in A[1]]for A in F]
	def _rels(pid):
		c,X,i,k=pid;l,F,I=A1(c,X,i,k);m,o=(S,N)if c==0 else(N,S)
		for _ix,C in AC(A0):
			if G(C)==3:K,M,s=C[0][0],C[1][0]+(0 if C[1][1]==1 else 12),C[2][0]+(0 if C[2][1]==1 else 12);O=J(F[K][A]+F[M][A]+F[s][A]for A in A(6));P=J(I[K][A]+I[M][A]+I[s][A]for A in A(6))
			elif G(C)==2:K,M=C[0][0],C[1][0]+(0 if C[1][1]==1 else 12);O=J(F[K][A]+F[M][A]for A in A(6));P=J(I[K][A]+I[M][A]for A in A(6))
			else:O,P=J(F[C[0][0]]),J(I[C[0][0]])
			if not n(O)or not n(P):continue
			T=J(A//3 for A in E(O,O,32));U=J(A//3 for A in E(P,P,32));d=m(T,U)
			if d<=0 or not Z(Y(d)):continue
			V=o(T,U)
			if V%X!=0:continue
			V//=X
			if V>0 and Z(Y(V)):yield _ix,C,l,T,U,d,V
	def k(pid,cside,cq):
		Q=cside;B=cq;R=D._ppow_h([0,1,0,0,0,0],B,B);R[1]=(R[1]-1)%B;p=D.H_COEFFS if not n(R)else D._pgcd(R,D.H_COEFFS,B);r=D._roots_mod(p,B)
		for(_,C,l,T,U,d,V)in _rels(pid):
			if(N(T,U)if Q==0 else S(T,U))%B!=0:continue
			a=[0]*12
			for(t,u)in C:
				f=l[t]
				for b in A(12):a[b]+=f[b]if u==1 else-f[b]
			for W in r:
				v,g=j(a[:6],W,B),j(a[6:],W,B)
				if g==0:continue
				H=v*z(g,-1,B)%B
				if H==0:continue
				h=AP(e,W,B)
				if Q==0 and(q*h*H*H-1)%B==0 or Q==1 and(H*H-4-h)%B==0:return Q,B,W,H
		return L
	A2={};A3=[(T(A)/I,l/A)for A in w];A4=[(T(A)/I,l/A)for A in X];AQ=2.*B(A for(B,A)in A3);AR=2.*B(A for(B,A)in A4);K=D.rho;_jv=j
	def AS(key):
		b=key;O=A2.get(b)
		if O is not L:return O
		_,qv,sv,rh=b;a=h=i=ve=0;j=k=f;sb=[0]*16
		for(ix_,C_,l_,T_,U_,W,F)in _rels(b):
			a+=1;sb[ix_&15]+=1;vv=[0]*12
			for(ti,ui)in C_:
				fi=l_[ti]
				for bi in A(12):vv[bi]+=fi[bi]if ui==1 else-fi[bi]
			va=[B(vv[u_]*c[u_][w_]for u_ in A(6))for w_ in A(6)];vb=[B(vv[6+u_]*c[u_][w_]for u_ in A(6))for w_ in A(6)]
			if(_jv(vv[:6],sv,qv)-rh*_jv(vv[6:],sv,qv))%qv!=0 or J(x_//3 for x_ in E(va,va,32))!=T_ or J(x_//3 for x_ in E(vb,vb,32))!=U_:ve+=1
			if H.gcd(W,x)>1 or H.gcd(F,x)>1:h+=1
			for z_ in(W,F):
				p=H.gcd(z_,y)
				if p>1:
					for A5 in X:
						if p%A5==0:i+=1
			d_,e_=T(W)/I,T(F)/I;q_,r_=l/C(K(d_),1e-300),l/C(K(e_),1e-300);j+=B((K(d_-A)*q_+K(e_-A)*r_)*B for(A,B)in A3);k+=B((K(d_-A)*q_+K(e_-A)*r_)*B for(A,B)in A4)
		sm=a/16.;sf=(B((u_-sm)**2 for u_ in sb)/15.)/C(1e-30,sm);O=a,h,i,j,a*AQ,k,a*AR,ve,sf;A2[b]=O;return O
	def a(id_list,mr=50):
		J=id_list;A=B=D=0;E=K=H=I=f
		for N in J:O,P,Q,S,T,U,V,_,_=AS(N);A+=O;B+=P;D+=Q;E+=S;K+=T;H+=U;I+=V
		L=B/C(1e-30,E);M=D/C(1e-30,H);return R(n_ideals=G(J),rels=A,omitted_as_hits=B,omitted_as_obs=F(B/A,4),omitted_as_kappa_ub=F(E/A,4),omitted_as_uncond=F(K/A,4),omitted_as_ratio=F(L,4),upper_fb_obs=F(D/A,4),upper_fb_kappa_ub=F(H/A,4),upper_fb_uncond=F(I/A,4),upper_fb_ratio=F(M,4),ok=d(A>=mr and L<AL and M<AL and D>I))
	A5=P(R.fromkeys(A for A in(k(J(A[0]),A[1],A[2])for A in U['live_d1_parents'])if A is not L));A6=[k(J(A[0]),A[1],A[2])for A in U[p]];A7=P(R.fromkeys(A for A in A6 if A is not L));A9=P(R.fromkeys(A for A in(k(A,B[3],B[4])for(A,B)in zip(A6,U[p])if A is not L)if A is not L));m=P(R.fromkeys(A5+A7+A9));AA,AB,AD,o=a(A5,50),a(A7,50),a(A9,50),a(m,200);rc=[A2[K][0]for K in m];zs=B(1 for K in rc if K==0);ve_tot=B(A2[K][7]for K in m);wfs=[A2[K][8]for K in m];wf_mean=B(wfs)/G(wfs);wf_max=C(wfs);c_,_,_,_,_,_,dg=_q32_mk(D);pt,st,rt=274877907281,2740201470,65418709918;fp=z(3,-1,pt);Cp=[1]
	for _ in A(5):Cp.append(Cp[-1]*st%pt)
	Pp=[B(c[x][y]*Cp[y]for y in A(6))*fp%pt for x in A(6)];Qv=Pp+[-rt*x%pt for x in Pp];Cb=[[1 if x==y else 0 for y in A(6)]for x in A(6)];Cc=(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);rg=__import__('random').Random(20261210);qs={K[1]for K in m};pn=[];cn=[];sq=[0,0];import v20_lat_b2 as Hv
	def _ev(Dm):
		Kv=[t(Dm[x],Qv)%pt for x in A(12)];F0=next(x for(x,y)in AC(Kv)if y);Cv=P(Kv);Cv[0],Cv[F0]=Cv[F0],Cv[0];_,Pl,D2=Q.bareiss_lll_12d(_bh(Cv,pt,z(Cv[0],-1,pt)),Cb,1,1,i,9,32,Cc,ret_dl=True);return C(.0,(dg(pt,Pl,D2,35,104,rg,sq)[1]-315e4)/(c_[35]/pt))
	for x0 in m[:6]:
		pn.append(_ev(A1(*x0)[0]));qb=x0[1].bit_length()
		while 1:
			qc=rg.randrange(1<<qb-1|1,1<<qb,2)
			if qc not in qs and D._isp(qc):
				rs=Hv.Y(qc)
				if rs:cn.append(_ev(A1(0,qc,rs[0],1)[0]));break
	mp=B(pn)/G(pn);mc=B(cn)/G(cn);AT=G(m)==11 and AA[u]and AB[u]and AD[u]and o[u]and zs==0 and ve_tot==0 and wf_max<=2. and mp<=Q.SIEVE_HIT;return R(ok=AT,unique_selected_children=G(m),selected_usable_rels=o['rels'],rel_vec_norm_errs=ve_tot,post_sel_zero_slots=zs,within_ideal_sub16_fano_mean=F(wf_mean,4),within_ideal_sub16_fano_max=F(wf_max,4),u13_post_sel_q32_net_ir=F(mp,3),u13_ctrl_q32_net_ir=F(mc,3),u13_post_sel_over_ctrl_q32_ratio=F(mp/C(1e-9,mc),4),d1_children=AA,d2_depth1_mids=AB,d2_depth2_children=AD,all_selected_children=o,scope='u13_deduplicated_selected_depth1_and_depth2_child_ideals_no_ctrl_dilution')
def _verify_tgcsr_ext32(m,Bv,Fv,Lv,rv_tail=357.34):
	import fd_bounds as U,re;l=AS(__file__).resolve().parent/'kernels_v32.s';V=U.AL(l)['tgcsr_ext32_loop'];o=not re.search('\\b[xw]18\\b','\n'.join(V));K=L=M=W=O=X=0;Y=1<<20;D=1<<16;I=D+1024;a=1<<14;p=1<<18;c=(1<<64)-1;e={}
	for C in N(4):
		for A in N(16):
			for(P,Q)in((0,m[C][2*A]),(32,m[C][2*A+1])):
				for E in N(4):e[Y+(C<<10)+64*A+P+8*E]=Q>>64*E&c
	J={A:0x5a00000000000000|A for A in N(19,31)};J[31]=p;q=[('z0',[]),('m1',[(0,4)]),('m8',[(A%4,4)for A in N(8)]),('s1',[(1,255)]),('s8',[((A+1)%4,(5,17,63,255)[A%4])for A in N(8)]),('mx',[(0,4),(1,5),(2,4),(3,255),(1,17),(0,4),(3,4),(2,99)])]
	for(F,R)in q:
		B=Z(e);G=[Fv.randrange(1<<300)for A in N(32)]
		for A in N(16):
			for(P,Q)in((0,G[2*A]),(32,G[2*A+1])):
				for E in N(4):B[D+64*A+P+8*E]=Q>>64*E&c
			B[I+16*A]=G[2*A]>>256;B[I+16*A+8]=G[2*A+1]>>256
		for(r,(C,S))in AJ(R):B[a+8*r]=C<<8|S
		s,B,H=U.A1(V,{0:a,1:b(R),2:D,3:Y,**J},B)
		if n(s[A]!=J[A]for A in J):K+=1
		if F=='z0':L=H
		elif F=='m1':M=H
		elif F=='m8':W=H
		elif F=='s1':O=H
		elif F=='s8':X=H
		T=AX(G)
		for(C,S)in R:
			for f in N(32):T[f]+=S*m[C][f]
		for A in N(16):
			t=AI(B.get(D+64*A+8*C,0)<<64*C for C in N(4))|B[I+16*A]<<256;u=AI(B.get(D+64*A+32+8*C,0)<<64*C for C in N(4))|B[I+16*A+8]<<256
			if t!=T[2*A]or u!=T[2*A+1]:K+=1
	g=M/32.;h=O/32.;i=W/256.;j=X/256.;k=rv_tail+6.*(6.+L)/32.;v=d(o and K==0 and L==2 and M>0 and O>0 and 4*(Bv-1)<1<<256 and i<=g<=Lv.C_M4_TG and j<=h<=Lv.C_SCALE_TG and k<=Lv.OP['c_tail_z6']);return v,g,h,i,j,k
_B2=[]
_AS=[]
_BC=((s,Ah,'YGNlxXfuHMYR1fQUfFJDRXNZ','3ZERPoLGd6DZ0ai1hIsC1T7bu'),((3,-1),),('10iv7','25wepEjiV'),('V1h','7U6Z','2batP','3BpdL',Ai,Ah),(s,Ai,'1hL4Xtx7GxXIXy','1oh06HNmwOIv6T')),((s,Aj,'1nWqAgZxIiAVWDpJQDaHPPDIIqA2','2OsUPsn1LxwJO0XCifI183VVHfZL'),((0,1),),('paN','1XaQGcji31F',Ak),('njB','1k9fJ','aVYH1','16hKqR','1q5EfN','5mP85Ad',Aj),('f',Ak,'5MOMt46RT5iCvd1','1DnUfWzjlCV51ZL3')),((s,Al,'2b5v640embPaBl7NnSFBCMwLEn','DU340vW4JNs3Dw50Ot5G7ncLb'),((0,-1),),('XBzazvcd',),('Vvuj','2I9Jcq3X10t',Ao,Al),(s,Ao,'3nlHOvZINODp','kaq2mmbHwxD')),((s,Ap,'21zq8AnkV3BAZzkgi2WA1','3vYZsVhlD1UDrYyWUBgbe'),((0,-1),),('o1SV','hAi4P','22B9523',Aq),('NcD','6oz6mR','JMMqsB3','21DOj4GB','PKMqZ4Z2NeEHp',Ap),('f',Aq,'1nMKRZhP1fU','2r6vk7zoqni'))
def verify_descent_b2_fp_dfs(Mv,path,fast=j):
	BW='.Ltop_2';Ao='.Lchord_split';A=Mv;import math as D,random as AO,descent_bn254_v6 as G,v20_lat_b2 as H,fd_bounds as AC,verify_bn254_v6 as BX,pt_verify as B;from pathlib import Path as Ca;from fractions import Fraction as BY;AD=fast==2;A4=bool(fast);F,O,r,s=H.Q,H.G,H.Ak,H.Al;t=D.sumprod;dp=D.prod;lg=D.log2;E12=E(12);E6=E(6);ep=H._eval_poly;ip=A._isp;BM=B.MEM;BR=B.R;Rn=AO.Random;rb=A.rand_below;AZ=A.ZK_NUM;c,u,BZ,AE,Ap,A_,dg_=_q32_mk(A,path);AP,Ba,Bb,Bc=AE[BV],AE['wheel_disp4'],AE['chord_chunk'],AE['emit9_step1'];AQ=315e4;v=(1<<64)-1;Bd=lambda u:u-(1<<64)if u>=1<<63 else u;Cb=[[1 if A==B else 0 for B in E6]for A in E6];Cc=(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);Aq=A.load_data();Be=Aq[Am][BU];Cd=A.build_exact_int_geom(Aq[BT])[0];_ws=A.load_witnesses();Ce=_ws['special_q'];l=A._mh_int;AR=lambda x:x if type(x)is o else A.b62d(x);Bf=lambda t:(t[0],AR(t[1]),AR(t[2]),AR(t[3]));Bg=lambda xs:q(AR(A)for A in xs)
	def _qv(B,d,e):
		f=g(3,-1,B);C=[1]
		for _ in E(5):C.append(C[-1]*d%B)
		P=[I(AZ[K][B]*C[B]for B in E6)*f%B for K in E6];return P+[-e*A%B for A in P]
	Bh=_bh
	def AF(sd,qv,sv,rv):P=_qv(qv,sv,rv);H=Bh(P,qv,g(P[0],-1,qv));G.bareiss_lll_12d(H,Cd,1,1,j,11,40,(9,10));return sd,qv,H
	def Cf(vec):D=[I(vec[B]*AZ[B][C]for B in E6)for C in E6];F=[I(vec[6+B]*AZ[B][C]for B in E6)for C in E6];B,C=l(D,D),l(F,F);G,H,J=l(B,B),l(C,C),l(B,C);K=[I(l(A.F_REC_COEFFS[B],l(G if B>=4 else J if B==2 else H,G if B==8 else J if B==6 else H))[C]for B in(8,6,4,2,0))for C in E6];L=l(A.W_COEFFS,B);M=[(A.U_BN254+1)*L[D]+2*B[D]+C[D]for D in E6];return a(A._norm_Kh_exact(K))//9**24,a(A._norm_Kh_exact(M))//9**6
	def Bi(sd,qv,sv,rv,vec):
		D=rv;C=sv;B=qv
		if B<=19 or D==0 or not ip(B)or ep(A.H_COEFFS,C,B)!=0:return j
		E=g(3,-1,B);F=ep(A.SIGMA_NUM,C,B)*E%B;J=ep(A.SIGMA_NUM,F,B)*E%B
		if M({C,F,J})!=3:return j
		K,G=BX._eval_zk_mod(vec[:6],C,B),BX._eval_zk_mod(vec[6:],C,B)
		if G==0 or(K-D*G)%B!=0:return j
		if sd==A3:return(((A.U_BN254+1)*ep(A.W_COEFFS,C,B)+2)*D*D+1)%B==0
		return I(ep(E,C,B)*g(D*D%B,A//2,B)for(A,E)in A.F_REC_COEFFS.items())%B==0
	def Ar(Bv):
		B=Bv;G=[]
		for C in H.Y(B):
			O=ep(A.W_COEFFS,C,B);J=-((A.U_BN254+1)%B*O+2)%B
			if J:
				D=H._sqrt_mod(g(J,-1,B),B)
				if D>0:G+=[(A3,B,C,D),(A3,B,C,B-D)]
			E=[0]*9
			for(P,Q)in A.F_REC_COEFFS.items():E[P]=ep(Q,C,B)
			if E[8]:
				I=g(E[8],-1,B);K=[E[0]*I%B,E[2]*I%B,E[4]*I%B,E[6]*I%B,1];F=A._ppowmod([0,1],B,K,B)
				if M(F)<2:F+=[0]*(2-M(F))
				F[1]=(F[1]-1)%B;L=A._pgcd(F,K,B)
				if M(L)>1:
					for N in A._roots_mod(L,B):
						if N==0:G.append((k,B,C,0))
						else:
							D=H._sqrt_mod(N,B)
							if D>0:G+=[(k,B,C,D),(k,B,C,B-D)]
		return G
	J=0;R=[];Bj=_BC[:2]if AD else _BC;P16=A._primes_upto(65536)
	def _tf(nv,ds):
		r_=AN(ds);z_=nv
		if z_>0:
			for pv in P16:
				while z_%pv==0:z_//=pv;r_.append(pv)
		return q(r_)
	for(Cg,Bk,d,e,Ch)in Bj:
		P,w,Bl,Bm=Bf(Cg);As,AS,Bn,Bo=Bf(Ch);d,e=Bg(d),Bg(e);C,C,Ci=AF(P,w,Bl,Bm);f=[0]*12
		for(At,Cj)in Bk:
			for Bp in E12:f[Bp]+=Cj*Ci[At][Bp]
		Ck=lg(w);Bq=next((A for A in Be if A[2]==P and A[0]<Ck<=A[1]),None)
		if Bq is None:J+=1;continue
		DW,DX,C,h,x,Au,Av,Br,C=Bq
		if not(0<I(A*A for(B,A)in Bk)<=Br*Br and any(f[:6])and any(f[6:])and D.gcd(*f)==1 and A.is_ideal_primitive_oh(f[:6],f[6:])):J+=1
		if not(Bi(P,w,Bl,Bm,f)and Bi(As,AS,Bn,Bo,f)):J+=1
		Cl,Cm=Cf(f);d,e=_tf(Cl,d),_tf(Cm,e)
		if dp(d)!=Cl or dp(e)!=Cm or not all(ip(B)for B in set(d+e)):J+=1
		if any(A in(5,7,11,13,17,19)for A in set(d+e)):J+=1
		Cn,Co=(d,e)if P==k else(e,d)
		if Cn.count(w)!=1 or w in Co:J+=1
		Bs=q(A for A in d if A!=w)if P==k else d;Bt=q(A for A in e if A!=w)if P==A3 else e;y=p(h);Aw=59.+x*(y-59.)/96. if y>59. else 59.;Cp=Au*Aw+Av*y+96.;Cq=D.ceil(Au*(BY(59)+(BY(x*(h-59),96)if y>59. else 0))+Av*h)
		for Bu in(Bs,Bt):
			if any(lg(A)>y for A in Bu):J+=1
			AT=[A for A in Bu if A>1<<59];Bv=lg(dp(AT))if AT else U
			if Bv>Cp or Bv>Cq:J+=1
			if I(1 for A in AT if lg(A)<=Aw)>Au:J+=1
			if I(1 for A in AT if Aw<lg(A)<=y)>Av:J+=1
		Cr=Bs if As==k else Bt
		if Cr.count(AS)!=1 or not 54.4<lg(AS)<=y:J+=1
		R.append(AF(As,AS,Bn,Bo))
	Ax=(1<<56)+1;Ay=Az=j
	while not(Ay and Az):
		if ip(Ax):
			for m in Ar(Ax):
				if m[0]==k and not Ay and m[3]>0:R.append(AF(*m));Ay=V
				elif m[0]==A3 and not Az and m[3]>0:R.append(AF(*m));Az=V
		Ax+=2
	for Cs in(2,11)if A4 else(2,5,8,11,14,17):AU=Ce[Cs];R.append(AF(AU[0],A.b62d(AU[1]),A.b62d(AU[2]),A.b62d(AU[3])))
	be_=0;_wb=_ws['boot']
	for(bi_,q_,s_,r_)in((18,0x2af33a41d01,0x27863b22347,0x1a71e22b57c),(17,0x2fb654309c7ecab,0x23e1922a24980c5,0x1286e662dfc5bca)):
		b0_=[AR(x_)for x_ in _wb[bi_][0].split()+_wb[bi_][1].split()]
		if not Bi(A3,q_,s_,r_,b0_):be_+=1
		R.append(AF(A3,q_,s_,r_))
	Bw={A[1]for A in R};AG=0;AH=0
	def Bx(bqt,idp):
		nonlocal AH,AG;b,N,O=bqt;c,B,d,e=idp
		if D.gcd(B,N)!=1:AG+=1
		Q=_qv(B,d,e);K=[t(O[A],Q)%B for A in E12];F=next((A for(A,B)in W(K)if B),-1)
		if F<0:AG+=1;F=0
		C=AN(K);C[0],C[F]=C[F],C[0];R=Bh(C,B,g(C[0],-1,B));h,T,L=G.bareiss_lll_12d(R,Cb,1,1,j,9,32,Cc,ret_dl=V)
		for H in E12:
			M=T[H+1];U=S(0,M.bit_length()-62);X=M>>U
			for Y in E(H+1,12):Z=(L[Y][H]<<32)//M;i=(L[Y][H]>>U<<32)//X if X else Z;AH=S(AH,a(Z-i))
		return c,B,b,N.bit_length(),R,T,L,O,Q,K,F
	T=0;B0=0;B1=0;AV=0
	def By(r2,C1,c0p,tb):
		G=r2;B=C1;nonlocal T,AV;H,J,K,C,c,d,e,f=tb;L=r(G,K[1])+1
		if L>1<<40:T+=1
		M=s(L);A=F(B+((1<<32)-1-C[1])-M)>>32;N=F(B+C[1]+M)>>32
		if A>N:return 0,[]
		I=N-A;D=G+(O(I*e+f)>>32)-r(O((a(F(B-(A<<32)))>>13)**2),J[1]);P=F((1<<32)-2*F(B-(A<<32)))*c>>32;Q=F(c0p-H[1][0]*A);R=F(Q+((1<<32)-1-C[0]));U=F(Q+C[0]);V=[]
		for g in E(I+1):
			W=A+g;h=G-r(O((S(0,a(F((W<<32)-B))-C[1])>>13)**2),J[1])
			if D<h:AV+=1
			if D>=0:
				X=r(O(D),K[0])+1
				if X>1<<40:T+=1
				Y=s(X);Z=F(R-Y)>>32;b=F(U+Y)>>32
				if b>=Z:V.append((W,Z,b))
			D-=P;P+=d;R-=H[1][0];U-=H[1][0]
		return I+1,V
	if not _B2:
		from itertools import combinations as cb,product as pr
		for i0 in E12:
			for c0 in(-2,-1,1,2):v0=[0]*12;v0[i0]=c0;_B2.append((q(v0),((i0,c0),)))
		for kk in(2,3,4):
			sg=q(pr((-1,1),repeat=kk))
			for ix in cb(E12,kk):
				for cs in sg:v0=[0]*12;nz=q(zip(ix,cs));[v0.__setitem__(a,b)for a,b in nz];_B2.append((q(v0),nz))
	if M(_B2)!=2*c[2]:T+=1
	B2=[];P=23
	while M(B2)<2:
		if ip(P)and P not in Bw:
			A5=[A for A in Ar(P)if A[3]>0]
			if A5:B2.append(A5[0])
		P+=2
	for(At,Ct)in W(B2[:1 if AD else 2]):
		C,B3,C,C,Cu,Cv,Cw,B_,C0,Cx,C1=Bx(R[At],Ct);C2=A_(Cv,Cw,2);N,h,x,Y,*C=C2;B4=set()
		for(z,B5)in _B2:
			C3=I(Cx[A]*B for(A,B)in B5)%B3==0;A6=[0]*12
			for(AW,Cy)in B5:
				Cz=B_[AW]
				for C4 in E12:A6[C4]+=Cy*Cz[C4]
			C_=t(C0,A6)%B3==0
			if C3!=C_:B1+=1
			if C3:B4.add(z if B5[0][1]>0 else q(-A for A in z))
		C5=[]
		def C6(k0,AG,az,xh):
			C=xh;A=k0;nonlocal T
			if A>=2:
				D=-F(I(N[A+1+B][A]*C for(B,C)in W(C)));H=r(AG,x[A])+1
				if H>1<<40:T+=1
				J=s(H);M=0 if az else F(D-Y[A]-J+(1<<32)-1)>>32;P=F(D+Y[A]+J)>>32
				for G in E(M,P+1):
					K=S(0,a(F((G<<32)-D))-Y[A])>>13;L=AG-r(O(K*K),h[A])
					if L>=0:C6(A-1,L,az and G==0,(G,)+C)
			else:
				Q=-F(I(N[2+A][1]*B for(A,B)in W(C)));R=-F(I(N[2+A][0]*B for(A,B)in W(C)))
				for(U,V,X)in By(AG,Q,R,C2)[1]:
					for Z in E(V,X+1):
						B=[I(B*C[A]for(B,C)in zip((Z,U)+C,Cu))for A in E12];B[0],B[C1]=B[C1],B[0]
						if any(B):C5.append(q(B))
		C6(11,1<<38,V,());C7=set()
		for z in C5:
			A6=[t(z,[B_[B][A]for B in E12])for A in E12]
			if t(C0,A6)%B3!=0:T+=1
			else:D0=next(A for A in z if A);C7.add(z if D0>0 else q(-A for A in z))
		if not B4:T+=1
		B0+=M(B4-C7)
	pc={}
	def gp(r_,j_):
		if(r_,j_)not in pc:pc[r_,j_]=p(AC.desc_b1_6d6d_cost(r_,j_,c[r_],G.SIEVE_HIT,G.SCAN,G.ZERO,V,24.,A.C_LIST_B1,A.C_B1C_ROW,A.C_HIT_LO,G.DA)[1])
		return pc[r_,j_]
	C8=((35,59.),(59,54.4),(70,59.))if AD else((35,59.),(59,54.4),(70,59.),(105,59.))if A4 else((35,59.),(45,59.),(58,59.),(59,54.4),(64,54.4),(68,54.4),(59,59.),(70,59.),(80,59.),(90,59.),(105,59.),(117,59.));Z=[(b,A7,gp(b,A7))for(b,A7)in C8]
	D1={25.2,26.5,27.8,3e1,32.2,33.6,35.,36.4,38.,4e1,42.5,45.5,48.5,51.5,54.4,56.7,59.}if A4 else{25.,26.,27.5,28.7,3e1,32.,33.2,34.5,35.8,37.2,39.,41.,43.,45.,47.5,5e1,52.2,54.4,56.7,59.};A8=An({B for(A,A,B)in Z}|{B for(A,B,A)in Z}|D1);B6=[o(D.floor(2.**A))for A in A8];L=5 if A4 else 6;B7=88 if A4 else 104;D2=12e2 if A4 else 18e2;B8=0;i=[];D3=Rn(20261277)
	for K in E(M(A8)-1):
		AX=B6[K]+1|1;B9=B6[K+1]-(1-(B6[K+1]&1));A0=(B9-AX)//2+1;C9=Rn(20261210^K<<8);A1=0;AY=[]
		while M(AY)<L:
			A1+=1;AJ=AX+2*rb(C9.getrandbits,A0)
			if AJ in(2,3,7,19)or AJ in Bw or not ip(AJ):continue
			A5=Ar(AJ)
			if not A5:continue
			BA=M(A5);m=A5[rb(C9.getrandbits,BA)];D4=R[(K*L+M(AY)+rb(D3.getrandbits,M(R)))%M(R)];AY.append((AJ,BA,Bx(D4,m)))
		i.append((A8[K],A8[K+1],AX,B9,A0,A1,AY))
	if not _AS:BB=Ca(path).read_text();_AS.append(B.AU(BB[BB.index('//@seg top_2'):BB.index('orbit_done:')],ext=('.Ltop_3',),sink=0,lazy=(),dl=()))
	AZ_=_AS[0];A9,Aa,Ab,Ac=1<<20,2<<20,3<<20,1<<28;D5,D6=BM.reg,BM.pg;BM.reg=[];BM.pg={};BM.add(A9,A9+65536);BM.add(Aa,Aa+16384);BM.add(Ab,Ab+16384);BM.add(Ac,Ac+(8<<40),lambda a:H.Al((a-Ac>>3)+1))
	for AW in E(-2048,2048):BM.wr(Aa+8192+AW,1,AW%3)
	BC=0;BD=0;CA=0;D7=Rn(20261211)
	for BE in E(min(M(i),4 if AD else 8)):
		C,C,CB=i[BE][6][0];CC=A_(CB[5],CB[6],59);N,h,x,Y,D8,D9,DA,DB=CC
		for BF in E(2 if AD else 3):
			BG=[D7.randint(-1,1)for A in E(9)];CD=1<<38 if BF==0 else 1<<34 if BF==1 else 25;BH=-I(N[3+A][2]*BG[A]for A in E(9));CE=-I(N[3+A][1]*BG[A]for A in E(9));CF=-I(N[3+A][0]*BG[A]for A in E(9));Ad=(BH>>32)+(0 if BF<2 else 5);CG=S(0,a(F(BH-(Ad<<32)))-Y[2])>>13;CH=CD-r(O(CG*CG),h[2])
			if CH>=0:CI,DC=By(CH,F(CE-N[2][1]*Ad),F(CF-N[2][0]*Ad),CC);CJ=[(A,B)for(C,A,B)in DC]
			else:CI,CJ=0,[]
			for(BI,DD)in((8,Aa+8192),(176,Ab),(184,Ab),(208,DA),(216,DB),(224,h[1]),(232,D8),(240,1<<32),(248,x[0]),(256,(1<<32)-1-Y[0]),(264,Y[0]),(272,Y[1]),(280,(1<<32)-1-Y[1]),(320,Y[2]),(328,h[2]),(336,CD),(344,CE),(352,N[2][1]),(360,x[1]),(368,N[2][0]),(376,CF),(160,0),(168,0),(384,0),(392,0),(432,0),(440,0)):BM.wr(A9+BI,8,DD&v)
			BM.wr(A9+3844,2,0)
			for DE in E(M(BR)):BR[DE]=0
			BR[0]=Ad&v;BR[2]=BH&v;BR[16]=Ac;BR[28]=D9&v;BR[29]=N[1][0]&v;BR[32]=A9;AZ_.clear();CK=[];CL=AZ_.run('.Lent_2',stops=(Ao,BW))
			while CL==Ao:CK.append((Bd(BR[6]),Bd(BR[7])));CL=AZ_.run('.Lk0_back',stops=(Ao,BW))
			if CK!=CJ:BC+=1
			if AE['top_2']+I(AZ_.hits)>u[1]+CI*u[0]:BD+=1
			CA+=1
	BM.reg,BM.pg=D5,D6;DF=Rn(20261212);stq_=[0,0]
	def DG(pv,Pl,Dm,Rv):return dg_(pv,Pl,Dm,Rv,B7,DF,stq_,D2)
	sn_=[]
	for p_s in(2147483647,35184372088777):
		for Cp_ in([g(D.isqrt(p_s)|1,x_,p_s)for x_ in E12],[g(x_+2,13,p_s)for x_ in E12],[g((p_s//5 if x_%2 else p_s//11)|1,x_+1,p_s)for x_ in E12]):
			_,Pl_,Dm_=G.bareiss_lll_12d(Bh(Cp_,p_s,g(Cp_[0],-1,p_s)),Cb,1,1,j,9,32,Cc,ret_dl=V);sn_.append(S(U,(DG(p_s,Pl_,Dm_,70)[1]-AQ)/(c[70]/p_s)))
	smx_=S(sn_);assert smx_<=G.SIEVE_HIT
	CM=An({A for(A,B,B)in Z});DH={A:(min(C for(B,D,C)in Z if B==A),S(C for(B,C,D)in Z if B==A))for A in CM};Ah={}
	for(BE,(DI,DJ,AX,B9,A0,A1,A2))in W(i):
		for BK in CM:
			DK,DL=DH[BK]
			if DI>=DK-1e-09 and DJ<=DL+1e-09:
				for(DM,(A6,BA,CN))in W(A2):Ah[BE,DM,BK]=DG(A6,CN[5],CN[6],BK)[1]
	BL=[]
	for BM_ in Be:
		if BM_[1]<=175. and BM_[7]>=35:Q=BM_[7];BL.append((Q,59.,c[Q]*2.*D.log(59./gp(Q,59.))))
	for Q in AN(AC.BOT_R_F)+AN(AC.BOT_R_G):BL.append((Q,54.4,c[Q]*2.*D.log(54.4/gp(Q,54.4))))
	AK=[U]*M(Z)
	for(Q,DN,DO)in BL:DP=[A for(A,(C,B,D))in W(Z)if a(B-DN)<1e-06];AK[min(DP,key=lambda idx:a(Z[idx][0]-Q))]+=DO
	DQ=I(AK);AK=[A/DQ for A in AK];CO=[];Ai=Aj=AL=CP=BO=CQ=U
	for(DR,(b,A7,AI))in W(Z):
		BP=A8.index(AI);BQ=A8.index(A7);DS=o(D.floor(2.**AI))+1|1;CR=o(D.floor(2.**A7));DT=CR-(1-(CR&1))
		if I(i[A][4]for A in E(BP,BQ))!=(DT-DS)//2+1:B8+=1
		CS=CT=Ak=U
		for K in E(BP,BQ):A0,A1,A2=i[K][4:];n=A0*(L-1.)/(A1-1.);CS+=n*I(B*(Ah[K,A,b]-AQ)for(A,(C,B,D))in W(A2))/L;CT+=n*I(B*S(U,Ah[K,A,b]-AQ)for(A,(C,B,D))in W(A2))/L;Ak+=c[b]*n*I(B/A for(A,B,C)in A2)/L
		BR_=S(U,CS/Ak);AM=CT/Ak;CU=U
		for K in E(BP,BQ):A0,A1,A2=i[K][4:];n=A0*(L-1.)/(A1-1.);CV=n*n/p(L-2);CW=[C*(S(U,Ah[K,A,b]-AQ)-AM*(c[b]/B))for(A,(B,C,D))in W(A2)];BS=I(CW)/L;DU=I((A-BS)**2 for A in CW)/(L-1);CU+=(n*n+CV)*(DU/L)+CV*(BS*BS)
		CX=D.sqrt(CU)/Ak;CY=AM+3.*CX;Ai=S(Ai,BR_);Aj=S(Aj,AM);AL=S(AL,CY);Al=AK[DR];CP+=Al*BR_;BO+=Al*AM;CQ+=Al*CX;CO.append(dict(R=b,J=A7,p1=AI,traffic_wt=X(Al,4),node_net=X(BR_,3),pw_clamp=X(AM,3),pw_clamp_3se=X(CY,3)))
	AA,Ae=stq_;CZ=BO+3.*CQ;DV=bool(J==0 and be_==0 and AG==0 and B1==0 and T==0 and B0==0 and AV==0 and BC==0 and BD==0 and B8==0 and AA==0 and Ae>0 and AH<=1 and u==H.FP_CL and AP==34 and Ai<=Aj<=AL<=G.SIEVE_HIT and CZ<=G.SIEVE_HIT and smx_<=G.SIEVE_HIT);return dict(ok=DV,fast=fast,zero_pt_stage4=V,pulled_back_special_q=V,exact_q32_body2_k0_recurrence=V,contiguous_strata_uniform_ht=V,fp_cl=u,hit8_blk_ir=AP,disp_ir=Ba,chunk_ir=Bb,emit_step_ir=Bc,apply_ir=X(Ap,3),dfs_fixed_ir=o(AQ),reached_child_ideals_verified=M(Bj),reached_child_errs=J,usable_parent_rel_errs=J,post_boot_gate_bases=2,boot_gate_errs=be_,structured_normal_trials=6,structured_normal_max_net=X(smx_,3),gl12_pullback_errs=AG,pullback_equiv_errs=B1,small_ball_errs=T,q32_missed_true_hits=B0,rec_dominates_direct_errs=AV,asm_recurrence_trials=CA,asm_chord_errs=BC,asm_ir_errs=BD,strata_count=M(i),draws_per_stratum=L,strata_partition_errs=B8,u40_overflow_errs=AA,exact_full_tree_runs=Ae,q32_table_max_ulp=AH,special_q_bases_tested=M(R),ideals_tested=M(i)*L,radii_checked=M(C8),max_node_net=X(Ai,3),max_node_net_plus_3se=X(AL,3),max_pw_clamp=X(Aj,3),max_pw_clamp_plus_3se=X(AL,3),traffic_weighted_node_net=X(CP,3),traffic_weighted_pw_clamp=X(BO,3),traffic_weighted_pw_clamp_plus_3se=X(CZ,3),sieve_hit_charged=G.SIEVE_HIT,scope='exact_body2_k0_recurrence_contiguous_strata_ht_and_certified_plan59_usable_parent_to_child_witnesses_conditional_basis_equivalence_declared_under_H5_B2',rows=CO)
def verify_cells_theta(desc_data,rmax=117):
	J=desc_data;B=rmax;from math import sumprod as X,pi,sqrt;A=B*B;H=[0]*(A+1);D=0
	while D*D<=A:H[D*D]+=1 if D==0 else 2;D+=1
	O=[A for(A,B)in AJ(H)if B];I=[0]*(A+1)
	for E in O:
		for K in O:
			if E+K>A:break
			I[E+K]+=H[E]*H[K]
	def P(a_,b_):B=lambda u_:t.from_bytes(b''.join(A.to_bytes(5,A0)for A in u_),A0);C=(B(a_)*B(b_)&(1<<40*(A+1))-1).to_bytes(5*(A+1),A0);return[t.from_bytes(C[5*A:5*A+5],A0)for A in N(A+1)]
	Q=P(P(I,I),I);L=[0]*(A+1);R=0
	for E in N(A+1):R+=Q[E];L[E]=R
	M={A:(X(Q[:A*A+1],L[A*A::-1])-1)//2 for A in N(2,B+1)};F={t(A):B for(A,B)in J['cells'].items()};C=y(A for A in F if 2<=A<=B);S=c(F[A]==M[A]for A in C);G=y({A[7]for A in J[AM]});T=c(type(A)is t and A in F and 2<=A<=B for A in G);U=Z(F);U[C[b(C)//2]]+=1;V=not c(U[A]==M[A]for A in C);W=c(L[A*A]<=pi**3/6.*(A+sqrt(6.)/2.)**6 for A in N(2,B+1));return Z(ok=S and T and V and W and b(C)>=b(G),na6_gauss_ub_ok=W,keys_checked=b(C),rmax=B,largest_key_checked=C[-1],all_keys_exact=S,plan_rows=b(J[AM]),plan_radii=b(G),plan_radius_min=G[0],plan_radius_max=G[-1],plan_radii_all_checked_keys=T,control_off_by_one_detected=V,unchecked_keys_above_rmax=[A for A in y(F)if A>B],cells4=F[4],cells4_theta=M[4])
def verify_descbk_constants(Mv,path,bare,fast=Ad):
	e='OMEGA_BITS';f='FIX_LLL';g='IDEAL';h='PAIR_SETUP';i='ZERO';j='SCAN';k='SIEVE_HIT';l='univ_boot_wc_ir_int';R='univ_pair_setup_p59_ir_int';G=bare;M=Mv;import re,stor_bound as A0;A=Q;A1=re.compile('^\\s+[a-z][a-z0-9.]*\\b');I={};J=A9;K=1
	for m in A0.ko(path):
		S=m.strip()
		if S.startswith('//@seg'):J=S.split()[1];I.setdefault(J,0);K=1;continue
		if S.startswith('//@end'):J=A9;K=1;continue
		D=m.split('//',1)[0].rstrip()
		if J is A9 or not D.strip()or D.endswith(':'):continue
		if D.strip().startswith('.rept'):K=t(D.strip().split()[1]);continue
		if D.strip().startswith('.endr'):K=1;continue
		if D.strip().startswith('.'):continue
		if A1.match(D):I[J]+=K
	T,U,V=I.get('desc_zero16',-1),I.get('desc_scan8_u8',-1),I.get(BZ,-1)/8.;B=verify_descent_b2_fp_dfs(M,path,fast=fast);W=2800;X=26994;O=31885;Y=3150000;o=T>0 and U>0 and T/1024.<=A.ZERO and U/256.<=A.SCAN;p=V>0 and V+M.C_LAT_APPLY<=A.SIEVE_HIT and B[u]and c(B[k]==0 for k in('q32_missed_true_hits','u40_overflow_errs','reached_child_errs','gl12_pullback_errs','usable_parent_rel_errs','rec_dominates_direct_errs','asm_chord_errs','asm_ir_errs','strata_partition_errs'))and B['max_node_net_plus_3se']<=A.SIEVE_HIT and B['max_pw_clamp_plus_3se']<=A.SIEVE_HIT and B['traffic_weighted_pw_clamp_plus_3se']<=A.SIEVE_HIT;q=max(BX(A[1])for A in M.load_data()[Ba][AM]);r=6.*q*45.*A.mul_L(max(4,H.ceil(q/64.)));s=r<A.IDEAL;v=W+X<=O and G[R]+O+Y<=A.PAIR_SETUP;w=G[l]<=A.FIX_LLL;P=1<<min(A.OMEGA_BITS,24);L=AY([1])*(P+1);L[0]=L[1]=0
	for E in N(2,H.isqrt(P)+1):
		if L[E]:L[E*E::E]=bytes(b(N(E*E,P+1,E)))
	F=P+1
	while n(F%A==0 for A in N(2,H.isqrt(F)+1)):F+=1
	def A2(nb):
		A=0;B=F
		while B<1<<nb:B*=F;A+=1
		return A
	a=Z(A.Al);x=L.count(1);y=A.OMEGA_BITS<=24 and x<=A.BL and b(a)>=40 and c(B>=A2(A[1])for(A,B)in a.items());C=A.DESCBK_TYPED;z=A.p==(A.SIEVE_HIT!=C[k])and A.r==(A.SCAN!=C[j]and A.ZERO!=C[i])and A.AN==(A.PAIR_SETUP!=C[h])and A.s==(A.IDEAL!=C[g])and A.v==(A.FIX_LLL!=C[f])and A.w==(A.OMEGA_BITS!=C[e]);return Z(ok=d(o and p and s and v and w and y and z),switches_on=Z(HIT=A.p,SCANZERO=A.r,PAIR=A.AN,IDEAL=A.s,FIXB=A.v,OMEGA=A.w),switches_match_constants=z,scan_zero=Z(ok=d(o),scan=A.SCAN,scan_typed=C[j],counted_scan_ops_per_256_cells=U,zero=A.ZERO,zero_typed=C[i],counted_zero_ops_per_1024_cells=T),sieve_hit=Z(ok=d(p),used=A.SIEVE_HIT,typed=C[k],counted_emit_ops=V,c_lat_apply=M.C_LAT_APPLY,zero_pt_direct_12d_fp_dfs=A8,pulled_back_q32_fp_dfs=B),ideal=Z(ok=d(s),used=A.IDEAL,typed=C[g],worst_case=r),pair_setup=Z(ok=d(v),used=A.PAIR_SETUP,typed=C[h],proved_lll_ir=G[R],pullback_wc_ir=W,table_setup_wc_ir=X,setup_total_wc_ir=W+X,table_setup_budget_ir=O,dfs_fixed_ir=Y,total_per_ideal_ir=G[R]+O+Y),boot_lll=Z(ok=d(w),used=A.FIX_LLL,typed=C[f],proved_ir=G[l]),omega=Z(ok=d(y),bits=A.OMEGA_BITS,typed_bits=C[e],primes_up_to_2_bits=x,tdiv_primes_charged=A.BL,smallest_prime_entering_ecm=F,ecm_targets_checked=b(a)))
