T=zip
W='rec'
S=False
j=sorted
k=enumerate
R='r'
P=any
Q=list
K=dict
H=.0
G=int
I=max
D=None
E=len
C=round
B=range
A=sum
import base64 as b,itertools as X,json,lzma,math as M
from math import log2 as J
from pathlib import Path
import model_bn254_v6 as L,descent_bn254_v6 as g,boot_dp as O
U=18,20,22
N=[D]
def d():
	if N[0]is D:
		C=1<<I(U);F=bytearray(b'\x01')*(C+1);F[:2]=b'\x00\x00'
		for A in B(2,G(C**.5)+1):
			if F[A]:F[A*A::A]=b'\x00'*((C-A*A)//A+1)
		J=Q(X.compress(B(C+1),F));K=[]
		for H in B(0,E(J),256):
			L=1
			for A in J[H:H+256]:L*=A
			K.append((L,J[H:H+256]))
		N[0]=K
	return N[0]
def tower_ok(u):
	C=36*u**4+36*u**3+24*u**2+6*u+1;H=L._pmul_h
	if C<5 or P(C%A==0 for A in B(2,G(C**.5)+1)):return S
	def I(a,e):
		A=[1,0,0,0,0,0]
		for B in bin(e)[2:]:
			A=H(A,A,C)
			if B=='1':A=H(A,a,C)
		return A
	F=[0,1,0,0,0,0]
	for O in B(3):
		F=I(F,C);K=[(F[A]-(1 if A==1 else 0))%C for A in B(6)];M=[A%C for A in L.H_COEFFS];A,D=M,K
		while P(D):
			while D and D[-1]==0:D=D[:-1]
			if not D:break
			while E(A)>=E(D)and P(A):
				N=A[-1]*pow(D[-1],-1,C)%C;J=E(A)-E(D);A=[(A[B]-N*D[B-J])%C if B>=J else A[B]for B in B(E(A))]
				while A and A[-1]==0:A=A[:-1]
			A,D=D,A
		if E(A)>1:return S
	return I([-((u+1)*B+(2 if A==0 else 0))%C for(A,B)in k(L.W_COEFFS)],(C**6-1)//2)==[C-1,0,0,0,0,0]
def o(j,u,sizes=D):
	R=sizes;S=O.ctx(u);h=O.lattice_e(S,j+1);T=set();F=[]
	for K in O.cands(h):
		if I(abs(A)for A in K[:6]).bit_length()>=128 or I(abs(A)for A in K[6:]).bit_length()>=160:continue
		B=O.ng(S,K)
		if B==0:continue
		i=B not in T;T.add(B)
		if i and L.is_ideal_primitive_oh(K[:6],K[6:]):F.append(B)
	if R is not D:R+=[J(A)for A in F]
	V=1
	for B in F:V*=B
	W=[]
	for(k,l)in d():
		X=M.gcd(V,k)
		if X>1:W+=[A for A in l if X%A==0]
	Y=[];Z=H
	for B in F:
		N=B;a=1
		for G in W:
			if N%G==0:
				a=G
				while N%G==0:
					N//=G
					if G<1<<16:Z+=J(G)
		Y.append(a if N==1 else D)
	b=[]
	for c in U:e=[L.rho((J(A)+g.ALPHA_G)/c)for A in F];P=A(1 for A in Y if A is not D and A<1<<c);Q=A(e);f=(Q*Q-A(A*A for A in e))/2.;b.append([P,P*(P-1)//2,C(100*J(Q)),C(100*J(f))if f>0 else-10**9])
	return b+[[E(F),C(10*Z)]]
F=[D]
def Y(T):
	G=T['n'];F=E(U);D=[[[0,0,0,0]for A in B(F)]+[[0,0]]for A in B(G)]
	for C in B(F):
		for(A,H)in T['M%d'%C]:D[A][C][0]=H
		for(A,H)in T['C%d'%C]:D[A][C][1]=H
	for A in B(G):
		I=T['e2'][A];D[A][F-1][2]=I
		for C in B(F-1):D[A][C][2]=I+T['d%d'%C][A]
		for C in B(F):D[A][C][3]=T['g%d'%C][A]+2*D[A][C][2]
		D[A][F]=[T['K'][A],T['s'][A]]
	return K(p=T['p'],r=T[R],n=G,rec=D)
def Z(raw):
	L,U,G=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');H=json.loads(L);D=0
	def F(n):
		nonlocal D;A=[]
		for H in B(n):
			C=E=0
			while 1:
				F=G[D];D+=1;C|=(F&127)<<E;E+=7
				if F<128:break
			A.append(C)
		return A
	for A in H.values():
		C=A.pop('_n');M=A.pop('_r')
		for(E,N,O)in A.pop('_c2'):
			if O:A[E]=[G[D+A]+N for A in B(C)];D+=C
			else:A[E]=[A>>1^-(A&1)for A in F(C)]
		A['g1']=[A['g0'][B]+A['dg1'][B]for B in B(C)];A['g2']=[A['g1'][B]+A['dg2'][B]for B in B(C)];A['d0']=[2*A['d1'][B]+A['dd0'][B]for B in B(C)];A['s']=[M*A['K'][B]+A['ds'][B]for B in B(C)]
		for(E,I)in A.pop('_s'):
			P=F(I);Q=F(I);J=0;K=[]
			for(R,S)in T(P,Q):J+=R;K.append([J,S])
			A[E]=K
	return H
def load():
	if F[0]is D:
		A={}
		for G in j(Path(__file__).resolve().parent.glob('boot_mini*.b85')):
			for(B,C)in Z(G.read_bytes()).items():
				if B in A:
					for(H,E)in C.items():
						if isinstance(E,Q):A[B][H]+=E
				else:A[B]=C
		F[0]={A:Y(B)for(A,B)in A.items()}
	return F[0]
def replay(u,js):F=load()[str(u)];B=[];D=[A for A in js if o(A,u,sizes=B)!=F[W][A]];return K(u=u,replayed=Q(js),mismatches=D,kept_norm_bits_min_mean_max=[C(min(B),2),C(A(B)/E(B),2),C(I(B),2)],ok=not D)
def a(k):
	if k>300:return k-1.96*M.sqrt(k),k+1.96*M.sqrt(k)
	def A(n,m):
		A=C=M.exp(-m)
		for D in B(1,n+1):A*=m/D;C+=A
		return C
	def C(f,lo,hi):
		for C in B(80):
			A=(lo+hi)/2
			if f(A):hi=A
			else:lo=A
		return(lo+hi)/2
	D=H if k==0 else C(lambda m:1-A(k-1,m)>=.025,H,3.*k+50);return D,C(lambda m:A(k,m)<=.025,H,3.*k+50)
def V(k,num,den,nl):B=A(den);D=A(num)/B;F,G=a(k);E=M.sqrt(A((A-D*B)**2 for(A,B)in T(num,den))/(nl-1)/nl)/(B/nl);return[C(min(F/B,D-1.96*E),4),C(I(G/B,D+1.96*E),4)]
def stats():
	Y={};g=A(J(A)/(A-1)for A in L._primes_upto(1<<16))
	for(Z,M)in j(load().items(),key=lambda t:G(t[0])):
		B=M[W];I=E(B);a={}
		for(F,h)in k(U):N=[A[F][0]for A in B];O=[A[F][1]for A in B];P=[1 if A[F][0]>0 else 0 for A in B];S=[2.**(A[F][2]/1e2)for A in B];X=[2.**(A[F][3]/1e2)if A[F][3]>-10**8 else H for A in B];b=[A-B for(A,B)in T(S,X)];c,Q,d=A(S),A(X),A(b);a[str(h)]=K(kept_smooth=A(N),model_sum=C(c,2),first_moment_ratio=C(A(N)/c,4),first_moment_ci95=V(A(N),N,S,I),lattices_hit=A(P),bonferroni_indep=C(d,2),lattice_ratio=C(A(P)/d,4),lattice_ci95=V(A(P),P,b,I),pairs=A(O),pairs_model=C(Q,2),kappa_hat=C(A(O)/Q,4)if Q>0 else D,kappa_ci95=V(A(O),O,X,I)if Q>0 else D)
		e=A(A[3][0]for A in B);f=A(A[3][1]for A in B)/1e1/e;Y[Z]=K(lattices=I,classes_of_e=(M[R]-1)//2,exhaustive=I==(M[R]-1)//2,tower_ok=tower_ok(G(Z)),p=M['p'],kept=e,mean_s16=C(f,4),alpha_emp=C(g-f,4),by_L=a)
	return Y