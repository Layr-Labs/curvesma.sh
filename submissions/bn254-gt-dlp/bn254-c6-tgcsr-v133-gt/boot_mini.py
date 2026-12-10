V=zip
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
import base64 as T,itertools as X,json,lzma,math as J
from math import log2
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC,boot_dp as L
O=18,20,22
N=[D]
def d():
	if N[0]is D:
		C=1<<I(O);F=bytearray(b'\x01')*(C+1);F[:2]=b'\x00\x00'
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
	C=36*u**4+36*u**3+24*u**2+6*u+1;H=M._pmul_h
	if C<5 or P(C%A==0 for A in B(2,G(C**.5)+1)):return S
	def I(a,e):
		A=[1,0,0,0,0,0]
		for B in bin(e)[2:]:
			A=H(A,A,C)
			if B=='1':A=H(A,a,C)
		return A
	F=[0,1,0,0,0,0]
	for O in B(3):
		F=I(F,C);K=[(F[A]-(1 if A==1 else 0))%C for A in B(6)];L=[A%C for A in M.H_COEFFS];A,D=L,K
		while P(D):
			while D and D[-1]==0:D=D[:-1]
			if not D:break
			while E(A)>=E(D)and P(A):
				N=A[-1]*pow(D[-1],-1,C)%C;J=E(A)-E(D);A=[(A[B]-N*D[B-J])%C if B>=J else A[B]for B in B(E(A))]
				while A and A[-1]==0:A=A[:-1]
			A,D=D,A
		if E(A)>1:return S
	return I([-((u+1)*B+(2 if A==0 else 0))%C for(A,B)in k(M.W_COEFFS)],(C**6-1)//2)==[C-1,0,0,0,0,0]
def o(j,u,sizes=D):
	R=sizes;S=L.ctx(u);f=L.lattice_e(S,j+1);T=set();F=[]
	for K in L.cands(f):
		if I(abs(A)for A in K[:6]).bit_length()>=128 or I(abs(A)for A in K[6:]).bit_length()>=160:continue
		B=L.ng(S,K)
		if B==0:continue
		g=B not in T;T.add(B)
		if g and M.is_ideal_primitive_oh(K[:6],K[6:]):F.append(B)
	if R is not D:R+=[log2(A)for A in F]
	U=1
	for B in F:U*=B
	V=[]
	for(h,i)in d():
		W=J.gcd(U,h)
		if W>1:V+=[A for A in i if W%A==0]
	X=[];Y=H
	for B in F:
		N=B;Z=1
		for G in V:
			if N%G==0:
				Z=G
				while N%G==0:
					N//=G
					if G<1<<16:Y+=log2(G)
		X.append(Z if N==1 else D)
	a=[]
	for b in O:c=[M.rho((log2(A)+DESC.ALPHA_G)/b)for A in F];P=A(1 for A in X if A is not D and A<1<<b);Q=A(c);e=(Q*Q-A(A*A for A in c))/2.;a.append([P,P*(P-1)//2,C(100*log2(Q)),C(100*log2(e))if e>0 else-10**9])
	return a+[[E(F),C(10*Y)]]
def a(k):
	if k>300:return k-1.96*J.sqrt(k),k+1.96*J.sqrt(k)
	def A(n,m):
		A=C=J.exp(-m)
		for D in B(1,n+1):A*=m/D;C+=A
		return C
	def C(f,lo,hi):
		for C in B(80):
			A=(lo+hi)/2
			if f(A):hi=A
			else:lo=A
		return(lo+hi)/2
	D=H if k==0 else C(lambda m:1-A(k-1,m)>=.025,H,3.*k+50);return D,C(lambda m:A(k,m)<=.025,H,3.*k+50)
def U(k,num,den,nl):B=A(den);D=A(num)/B;F,G=a(k);E=J.sqrt(A((A-D*B)**2 for(A,B)in V(num,den))/(nl-1)/nl)/(B/nl);return[C(min(F/B,D-1.96*E),4),C(I(G/B,D+1.96*E),4)]
def regen_stats(u,j0=0,n=60):
	N=j0;import random as h;Z=L.ctx(u);P=(Z[R]-1)//2;N=max(0,G(N));n=min(max(2,G(n)),60,P);a=sorted(h.Random(20261123+N).sample(B(P),n));F=[o(A,u)for A in a];I=E(F);i=A(log2(A)/(A-1)for A in M._primes_upto(1<<16));b={}
	for(J,j)in k(O):Q=[A[J][0]for A in F];S=[A[J][1]for A in F];T=[1 if A[J][0]>0 else 0 for A in F];X=[2.**(A[J][2]/1e2)for A in F];Y=[2.**(A[J][3]/1e2)if A[J][3]>-10**8 else H for A in F];c=[A-B for(A,B)in V(X,Y)];d,W,e=A(X),A(Y),A(c);b[str(j)]=K(kept_smooth=A(Q),model_sum=C(d,2),first_moment_ratio=C(A(Q)/d,4),first_moment_ci95=U(A(Q),Q,X,I),lattices_hit=A(T),bonferroni_indep=C(e,2),lattice_ratio=C(A(T)/e,4),lattice_ci95=U(A(T),T,c,I),pairs=A(S),pairs_model=C(W,2),kappa_hat=C(A(S)/W,4)if W>0 else D,kappa_ci95=U(A(S),S,Y,I)if W>0 else D)
	f=A(A[3][0]for A in F);g=A(A[3][1]for A in F)/1e1/f;return K(u=u,j0=N,j_seed=20261123+N,sampling='deterministic_uniform_e_classes',js=a,n=I,lattices=I,classes_of_e=P,exhaustive=I==P,regenerated=True,tower_ok=tower_ok(u),p=Z['p'],kept=f,mean_s16=C(g,4),alpha_emp=C(i-g,4),by_L=b)
