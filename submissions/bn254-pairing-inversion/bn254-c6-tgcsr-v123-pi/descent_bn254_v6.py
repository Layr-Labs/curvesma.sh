_B=1.
_A='FIX_LLL'
y=zip
o=sorted
k=map
A5=_B
j=.0
Aa='phi_dag_one'
Ab='w_dag_one'
AD='c_det_one_wc'
AQ='univ_boot_wc_ir_int'
AR='univ_pair_setup_p59_ir_int'
AU='n_zero'
Ac='two_stage_measured_ir_log2'
Ad='special_q'
Ae='measured_limb_ir_log2'
Af='s_max_det'
Ag='t4_geom'
Co='c_vals'
Cp='phi_vals'
Cq='w_vals'
Cr='boot_dp'
Ah='OMEGA_BITS'
Ai=_A
Aj='PAIR_SETUP'
Ak='SIEVE_HIT'
A2='phi_dag_one_wc'
A4='w_dag_one_wc'
AB='c_tail_z6'
AC='obs_within_uniform'
AF='exact_div_errors'
AG='inductive_sr_inv_ok'
AK='monotone_d_ok'
AL='two_stage_ok'
C0='primes16'
AM=divmod
n='little'
u='fano_v_over_m'
l='swaps'
BH='boot'
A6='inf'
A7=complex
A1='descent'
As='cells'
m='B'
h='mean'
AV='rec'
AH='plan59'
AW=list
q=bool
d=enumerate
a=o
Z=abs
Y='f'
X=y
U=pow
W=all
R='g'
O=True
P=int
Q=dict
M=tuple
N=float
J=False
K=min
H=None
I=round
G=sum
E=max
D=len
B=j
A=A5
C=range
import functools as AX,math as S,stor_bound as Aw
V=AX.lru_cache(H)
from math import exp,factorial,floor,ceil,log,log1p,log2,sqrt
from fractions import Fraction as F
import c6_adaptive as L
BE=L.psurv_iv_tab
BF=L.psurv_iv
BI=L.psurv512
def rand_below(getrandbits,n):
	B=getrandbits;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
Ax=log(2.)
AI=2e4
T=A/1024.
Cs=16
MONT5=286.
AS=12
WHEELS=30,210,2310,30030,510510
Ay=.05
AT=.6
Az=110
A_=2.**29
A8=32
b=2
D1=.9
D2=2.
C4=1e1
AY=A
BJ=.5
C5=.001
Ct=112.
Cu=44
Cv=6.*log2(0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47)
LOG2U6=6.*log2(0x44e992b44a6909f1)
QBINS=[(1/6,-.1,-2.1),(1/6,9.5,1.2),(1/6,15.85,3.75),(1/6,22.2,6.35),(1/6,29.,9.),(1/6,50.5,18.5)]
QBINS_LO=[(-95.,-55.),(-1e1,-55.),(B,-55.),(8.,-55.),(14.,-55.),(2e1,-55.)]
BA=6.
BOOT_2GATE_ON=O
BOOT_3GATE_ON=O
BOOT_KM1=24
BOOT_TAU15=11e2
BOOT_KM=60
BOOT_TAU2=64e1
BOOT_SG_ON=J
BOOT_SG_GATES=(12,1278.),(19,1215.),(23,1138.),(40,968.),(46,862.),(62,621.),(73,486.),(76,349.)
BOOT_ALPHA_G=.0
BOOT_1CAND_CAP_ON=O
C_LLL_CAP=156e7
BOOT_K_TRY=1
BOT_SUBBINS_ON=O
DAG_SURV_X=A
Cw=3e1
EN=2.**27
EO=2.**26
EP=2.**70
Cx=8.
EQ=64.
DF=48
AZ=-.995
ALPHA_G=-.946
A3=96.
C6=.6869
c=96
t=.999
Cy=24.
BOUND_CELL_Q2_ON=O
DESC_B1_6D6D_ON=O
G_HI_ONE_ON=O
BG=2.*log(59./8.)
SIEVE_HIT=2e1
SCAN=2.
ZERO=.25
PAIR_SETUP=2.**26.2
BK=2.**33
NORMS=2.**20
TDIV=2.**20
IDEAL=2.**26
PRIME=2.**23
p=r=s=AN=v=w=O
BL=82025.
FIX_LLL=2.**40
OMEGA_BITS=E(1,A8//2)
Al={}
e,f,g,z,i,A0,AO=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS
DESCBK_TYPED=Q(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=AO)
DESCBK_NEW=Q(SIEVE_HIT=6.48,SCAN=43/256,ZERO=34/1024,PAIR_SETUP=5619e3,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20)
if p:SIEVE_HIT=DESCBK_NEW[Ak]
if r:SCAN=DESCBK_NEW['SCAN'];ZERO=DESCBK_NEW['ZERO']
if AN:PAIR_SETUP=DESCBK_NEW[Aj]
if s:IDEAL=DESCBK_NEW['IDEAL']
if v:FIX_LLL=DESCBK_NEW[Ai]
if w:OMEGA_BITS=DESCBK_NEW[Ah]
ER=4
ES=328,380
Cz=O
BOOT_KNAP_S4_ON=O
CT_CUT=54.4
BOT_R=72
H5_BLIND_T=4
H5_BLIND_SHIFT=2e1
def DA(l):B=l*Ax;return l-log2(B)+log2(A+A/B+2./(B*B))
def mul_L(L):return 48. if L<=2 else MONT5 if L<=5 else 22.*L*L+32.*L+21.
def Bv(nbits):A=E(b,ceil(nbits/64.));return mul_L(A),A
def lehmer_gcd_ir(nbits):A=nbits;B=E(b,ceil(A/64.));return 2.*A*(23.*B+23.)+4.*B+1e1
DB=lehmer_gcd_ir
def B1(x):return 1.26*x/log(x)if x>=17 else 7.
def B3(x):return B1(x)+2.*sqrt(x)
@V
def _stage_ops(b1,b2,wheel):
	A=wheel;E=ceil(1.5*b1)*11;B=A
	for C in(2,3,5,7,11,13,17):
		if A%C==0:B=B//C*(C-1)
	F=B//2;D=ceil(b2/A)+1;G=6*(A//2+D)+3*F*D if b2>b1 else 0;return 1.1*(E+G),E,G,F,D
def _conv(a,b):
	I,J=D(a),D(b);K=[B]*(I+J-1);E=0
	while E<I and a[E]==B:E+=1
	if E==I:return K
	L=I-1
	while L>E and a[L]==B:L-=1
	F=0
	while F<J and b[F]==B:F+=1
	if F==J:return K
	M=J-1
	while M>F and b[M]==B:M-=1
	N=a[E:L+1];O=b[F:M+1];A,H=D(N),D(O)
	if A>H:N,O=O,N;A,H=H,A
	R=N[::-1];T=S.sumprod;U=E+F
	for G in C(A+H-1):P=0 if G<H else G-H+1;Q=G if G<A-1 else A-1;K[U+G]=T(R[A-1-Q:A-P],O[G-Q:G-P+1])
	return K
B4=M(a({P(I(2.**(A/2.)))for A in C(12,74)}))
AE={}
_ECM_BEST_C={}
_SQ_NORMS_CACHE={}
_SQ_BASIS_CACHE={}
@V
def B5(b1,b2,steps=256):
	B=steps;A,G=log2(b1),log2(b2)
	if G<=A:return A,(),()
	D=(G-A)/B;H=M((A+D*B,A+D*(B+1),log((A+D*(B+1))/(A+D*B)))for B in C(B));E=[j]*(B+1)
	for F in C(B-1,-1,-1):E[F]=E[F+1]+H[F][2]
	return A,H,M(E)
An={}
def B6(b1,b2,steps):
	C=steps;D=b1,b2,C;A=An.get(D)
	if A is H:
		E,B,F=B5(b1,b2,C)
		if B:A=E,M(A for(A,B,B)in B),M(B for(A,B,A)in B),M(B for(A,A,B)in B),F
		else:A=E,(),(),(),F
		An[D]=A
	return A
def x(fbits,b1,b2,rt,hi=J,steps=256):
	N=rt;e=fbits;f=hi;g=I(e,6),b1,b2,f;P=AE.get(g)
	if P is not H:return P
	G=e-log2(AS);J,L,M,a,b=B6(b1,b2,steps);Q=D(N);R=G/J;h=S.sumprod
	if f:
		U=floor
		if R<=A:E=A
		else:V=U(R/T);E=N[V]if V+1<Q else A/factorial(U(R))
		if M:
			W=A/(J*T);X=D(M);O=G-J
			if M[0]>=O:E+=b[0]
			else:
				F=X if M[-1]<O else Ao(O,M);c=J*T*(Q-1)
				if G-M[0]<c:E+=h(k(N.__getitem__,k(U,k(AJ.mul,k(AJ.sub,At.repeat(G),M[:F]),At.repeat(W)))),a[:F])
				else:
					for Y in C(F):Z=G-M[Y];i=U(Z*W);E+=(N[i]if i<Q else A/factorial(U(Z/J)))*a[Y]
				if F<X:E+=b[F]
	else:
		d=ceil
		if R<=A:E=A
		else:V=d(R/T);E=N[V]if V+1<Q else B
		if L:
			W=A/(J*T);c=J*T*(Q-1);X=D(L);O=G-J
			if L[0]>=O:E+=b[0]
			else:
				F=X if L[-1]<O else Ao(O,L)
				if G-L[0]<=c:E+=h(k(N.__getitem__,k(d,k(AJ.mul,k(AJ.sub,At.repeat(G),L[:F]),At.repeat(W)))),a[:F])
				else:
					for Y in C(F):
						Z=G-L[Y]
						if Z<=c:E+=N[d(Z*W)]*a[Y]
				if F<X:E+=b[F]
	P=K(E,A-1e-15);AE[g]=P;return P
import bisect as B7,operator as AJ,itertools as At
def Ao(PF,arr):return B7.bisect_left(arr,PF)
def B8(fbits,b1,rt):I=fbits-log2(AS);C=I/log2(b1);G=D(rt);F=E(C-2.,A);J=A if F<=A else rt[floor(F/T)]if floor(F/T)+1<G else A/factorial(floor(F));K=A if C<=A else rt[ceil(C/T)]if ceil(C/T)<G else B;H=sqrt(b1);return E(B,A-J/E(K,1e-300)*2./(H*log(H)))
def modinv_ir(nbits):A=nbits;B=E(1,ceil(A/64.));return 2.*A*(48.*B+41.)+1e1*B+1e1
Ap={}
@V
def B9(nbits,b_min=A8,l_min=b):
	a=l_min;T=P(ceil(nbits))-1;I=E(1,P(b_min)-1);b=I,a;J=Ap.get(b)
	if J is H or D(J)<=T:
		G=E(T,1400)
		def f(b):A=E(a,b+63>>6);return mul_L(A),lehmer_gcd_ir(b),modinv_ir(b),2*b+20+63>>6,A
		U=[f(A)for A in C(G+2)];M=[B]*(G+1);N=[B]*(G+1);O=[B]*(G+1);Q=[0]*(G+1);R=[0]*(G+1)
		for A in C(G+1):
			if A<I:M[A],N[A],O[A],Q[A],R[A]=U[E(1,A+1)];continue
			c=A+1;V,W,X,Y,Z=U[c];d=A-I
			if d>=I:
				e=[I]
				for g in C(1,(c>>5)+2):
					S=g<<5
					for K in(S-11,S-10,S-1,S):
						if I<K<=d:e.append(K)
				for K in e:
					h,i,j,k,l=U[K+1];L=A-K;F=h+M[L]
					if F>V:V=F
					F=i+N[L]
					if F>W:W=F
					F=j+O[L]
					if F>X:X=F
					F=k+Q[L]
					if F>Y:Y=F
					F=l+R[L]
					if F>Z:Z=F
			M[A],N[A],O[A],Q[A],R[A]=V,W,X,Y,Z
		J=[(M[A],N[A],O[A],Q[A],R[A])for A in C(G+1)];Ap[b]=J
	return J[E(0,T)]
A9=[]
@V
def BB(F,A):
	C,D,G,K=A9;B=E(C(F)/N(F),C(A)/N(A));H=D(G,F);I=D(G,A+1)
	if H<I:
		J=E(K[H:I])
		if J>B:B=J
	return B
@V
def Aq(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;B=mul_tree
	if not A9:import model_bn254_v6 as D,bisect as H;F=o((A,D.ntt3_F(A)/N(A))for B in C(2,54)for A in((1<<B)+1,(3<<B-1)+1));A9.extend((D.ntt3_F,H.bisect_left,[A for(A,B)in F],[A for(B,A)in F]))
	O,P,Q,R=A9;I=N((d+1)*(d+1))*(B+8.*A+12.);G=2*(d+1)*ceil((2*nb+20)/64.);J=2*(d+1)*ceil((2*A8+20)/64.);assert 1<<E(2,ceil(log2(G)))<1<<54 and d+2<=1<<20;L=BB(J,G);M=2*(d+1)*s_sum_max*(L+2e1)+(2*d+1)*(2.*B+2e1*A);return K(I,M)
@V
def AP(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;C=s_sum_max;D=mul_tree
	if d<=1:return B
	E=d//2;return AP(E,nb,D,C,A)+AP(d-E,nb,D,C,A)+Aq(d-E,nb,D,C,A)
Ar={}
def BC(A,d):
	I=A,d;C=Ar.get(I)
	if C is not H:return C
	J=[]
	for D in WHEELS:
		if D>A:break
		L,L,L,F,B=_stage_ops(A,d,D);O=ceil(log2(E(2,F)));G=K(F,B);P=ceil(E(F,B)/N(G));Q=1+ceil(B/N(G));R=ceil(log2(E(2,B)));J.append((D,D//2+B,F,B,O,G,P,Q,R))
	C=M(J);Ar[I]=C;return C
Au={}
@V
def BD(A,d,G,D,V,n,h,W,F,X):
	E=N(A6);K=0;T=1.15*(6.*D+6.*X);U=1.15*(3.*D+X);Y=4.6*D;L=A,d,G,D,h,W;B=Au.get(L);I=2.*F*V;Z=V+F*V
	if B is H:a=D+4.*W;B=M((E,F,H,I,J,B,K,L,1.15*(C+B*(3.*C+4.*M+A*a)))for(E,F,H,I,J,A,B,K,L)in BC(A,d)for C in(AP(A,G,D,h,W),)for M in(Aq(A,G,D,h,W),));Au[L]=B
	for(b,c,J,C,O,i,e,f,g)in B:
		P=c*T+O*I;Q=P+J*C*U+C*V;R=P+O*I+(J+C)*Y+e*n+g+(C+3.*F*J)*D+Z+f*I;S=R if R<Q else Q
		if S<E:E=S;K=b
	return E,K
Av={}
AA={}
_B3C={A:(ceil(1.5*A)*1.1,B3(A))for A in B4}
def C_(fbits,nbits,success,rt):
	F=I(N(fbits),6),P(ceil(nbits)),N(success),OMEGA_BITS;Z=_ECM_BEST_C.get(F)
	if Z is not H:return Z
	G=I(F[0]+Ay,4);K=F[1];k=32*ceil((2*K+20)/64.)-10;a,c,l,m,d=B9(K,A8,b);n=E(b,ceil(K/64.));o=mul_L(n);L=K//OMEGA_BITS;Al[F]=L;p=(2.*Az*(K+L)+8./3.*L*K)*o;M=2*L*A_+p;e=12.*d+12.*L;f=log1p(-F[2]);S=H;C=N(A6);V=id(rt);q=11.*a+1e1*e
	for A in B4:
		r,s=_B3C[A];O=r*q+s*c
		if O+M>=C:continue
		g=G,A,V;Q=Av.get(g)
		if Q is H:Q=Av[g]=B8(G,A,rt)
		if Q<=B:continue
		h=G,A,A*3000,V;W=AA.get(h)
		if W is H:W=AA[h]=x(G,A,A*3000,rt,J)
		i=W*Q*AT
		if i<=1e-12 or ceil(f/log1p(-i))*O+M>=C:continue
		for T in(1,3000,1000,500,300,200,100,50,30,10):
			R=A*T;j=G,A,R,V;X=AA.get(j)
			if X is H:X=AA[j]=x(G,A,R,rt,J)
			U=X*Q*AT
			if U<=1e-12:
				if T==1:continue
				break
			Y=ceil(f/log1p(-U))
			if Y*O+M>=C:
				if T==1:continue
				break
			if T==1:
				D=Y*O+M
				if D<C:C=D;S=D,A,R,0,U
			elif A>=WHEELS[0]:
				t,u=BD(A,R,k,a,c,l,m,d,L,e);D=Y*(O+t)+M
				if D<C:C=D;S=D,A,R,u,U
	_ECM_BEST_C[F]=S;return S
def D0(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=H,tau2=H,b_mid1=H,tau15=H):import fd_bounds as A;return A.boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid,tau2,b_mid1,tau15)
def BM(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B):
	Es='W_log2';Be='ecm';A4=_b3;CI=pbits_fn;Bf=rho_fn;AP=desc_data;J=59.;Et=6;b={P(A):B for(A,B)in AP[As].items()};CJ=AP['omitted_law'];DM=AP['base_prim_c6'];Eu=AP[AH];DN=M(AP[BH]);Ev=M(AP['ea']);o=getattr(Bf,'__globals__',{}).get('rho_tab_1024',lambda:[Bf(A*T)for A in C(32770)])()
	def Ew(u):
		if u<=A:return A
		C=ceil(u/T);return o[C]if C<D(o)else B
	def Ex(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(o):return A/factorial(floor(u))
		return o[B]
	def GA(rem,base):C=ceil(rem/(base*T));return A if C<=0 else o[C]if C<D(o)else B
	def DO(u,t):A=Bf(u);return Bf(u-t)/A if A>B else B
	def Al(fbits,nbits,success=.999):return C_(fbits,nbits,success,o)[0]
	def Am(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return Al(A,nbits,success)if A>lo_bits+1e-09 else B
	@V
	def Ey(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=CI(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,I=H,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is H or L<B:B,I=L,J
		return B+DB(D)+12.*Bv(D)[0],I
	def BB(fbits,nbits,Ns):B=E(Ns,A);C,D=Ey(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def Ez(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V
	def CK(n,base,iA,mesh,kmax=Cs):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@V
	def DP(m,base,n,iA,mesh,alpha,kmax=Cs):
		U=kmax;J=base;e,V=CK(n,J,iA,mesh,U);Z=[[B,B]for A in C(U+1)];L=D(o);f,g,h,i,a=S.sumprod,o.__getitem__,AJ.sub,AJ.mul,At.repeat
		for((N,O),Q)in e.items():
			X=N+O;b=K(D(Q)-1,P(floor((m-X*V-X*J)/V)))if V>0 else D(Q)-1
			if b<0:continue
			F=(m-X*J+alpha)/(J*T);I=V/(J*T);W=B;R=b+1
			if I>B:
				E=K(R,0 if F<=B else ceil(F/I))
				while E>0 and F-(E-1)*I<=B:E-=1
				while E<R and F-E*I>B:E+=1
				if E<R:W+=G(Q[E:R])
				if E>0:
					H=0 if F<=L-1 else K(E,floor((F-(L-1))/I))
					while H>0 and ceil(F-(H-1)*I)<L:H-=1
					while H<E and ceil(F-H*I)>=L:H+=1
					if H<E:W+=f(k(g,k(ceil,k(h,a(F),k(i,C(H,E),a(I))))),Q[H:E])
			else:Y=ceil(F);W=(A if Y<=0 else o[Y]if Y<L else B)*G(Q[:R])
			Z[N][O]=W
		c=[[B,B]for A in C(U+1)]
		for O in C(2):
			d=B
			for N in C(U+1):d+=Z[N][O];c[N][O]=d
		return M(M(A)for A in c)
	def BC(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return Ew((m+C)/A)
		D=DP(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	@V
	def DQ(m,base,n,iA,kA,kB,mesh,alpha):
		V=alpha;L=base;m=floor(m)
		if n<=L:return Ex((m+V)/L)
		b,Q=CK(n,L,iA,mesh,kA);M=B;N=D(o);W=A/(L*T);I=Q*W;c,d,e,f,X=S.sumprod,o.__getitem__,AJ.sub,AJ.mul,At.repeat
		for((Y,Z),J)in b.items():
			if Y>kA or Z and not kB:continue
			a=Y+Z;R=m-a*L
			if R<0:continue
			g=K(D(J)-1,P(R/Q))if Q>0 else D(J)-1;E=(R-a*Q+V)*W;O=g+1
			if I>B:
				F=K(O,0 if E<=1024. else ceil((E-1024.)/I))
				while F>0 and E-(F-1)*I<=1024.:F-=1
				while F<O and E-F*I>1024.:F+=1
				if F<O:M+=G(J[F:O])
				if F>0:
					H=0 if E<N-1 else K(F,floor((E-(N-1))/I))
					while H>0 and P(E-(H-1)*I)+1<N:H-=1
					while H<F and P(E-H*I)+1>=N:H+=1
					if H>0:
						for U in C(H):
							if J[U]:M+=J[U]*(A/factorial(P((E-U*I)*T)))
					if H<F:M+=c(k(d,k(P,k(e,X(E),k(f,C(H,F),X(I))))),J[H:F])
			else:M+=G(J[:O])*(A if E<=1024. else o[P(E)]if P(E)+1<N else A/factorial(P(E*T)))
		return K(M,A)
	def AE(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(floor(m),base,T,512))
	E_=E(B,CJ[Y][3]+CJ[R][3]-A);An=E_*DM
	def Bg(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(floor((slack-A-m/128.)*ER));F,H,I,K=CJ[side];C=lambda xg:DQ(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-ES[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(BC(m,jb,n,iA,kA,kB,c,B)*F)
	def F0(nf,ng,n,iA,kA,kB,slack):C=slack;D=Bg(Y,ceil(nf),n,iA,kA,kB,AZ,C);F=Bg(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*An
	@V
	def y(u4,u_main,bskip=B,a0=300,a1=590):
		H=bskip;L=u4/4.;F=B
		for D in C(a0,a1):
			I=D/1e1;E=I+.1;M=2.**(log2_rels-E)*Et*DO(u_main,E/J);G=A if G_HI_ONE_ON and D>=544 else exp(-M*(A-(peel_h if D>=544 else .4)))
			if H>B and D>=P(F(10*CT_CUT)):G=K(A,G+H)
			F+=DO(L,E/J)*log(E/I)*G
		return F
	Ao,A5=nf_main/J,ng_main/J
	def F1(nf,ng):return(y(ceil(4.*nf/J),Ao,B)if nf else B)+(y(ceil(4.*ng/J),A5,A4)if ng else B)
	F2=2.*2.**DA(J);DR=E(A[1]for A in QBINS);DS=E(A[2]for A in QBINS);BD={};DT={};DU={};AF={};U=CT_CUT;r=P(I(10*U));DV,CL,F3,Bh,CM,CN,DW={},{},{},{},{},{},{};import fd_bounds as Bi;u={Y:[],R:[]};CO=1e99;CP=B
	for(O,CQ)in((Y,[(r+A,r+A+1,B)for(A,B)in enumerate(Bi.BOT_R_F)]),(R,[(r+A,r+A+1,B)for(A,B)in enumerate(Bi.BOT_R_G)]))if BOT_SUBBINS_ON else((Y,[(r,590,BOT_R)]),(R,[(r,590,BOT_R)])):
		for(Ap,AG,f)in CQ:
			Aq=Ap/1e1;Bj=AG/1e1;F4=2.*2.**DA(U);DX=log2(b[f]);Bk=(Bj+DX)/12.;DY=(Aq+DX)/12.;BE=CR=DZ=B
			for((CS,F5,F6),(F7,F8))in X(QBINS,QBINS_LO):BE+=CS*BC(DF*Bk+F5-(Aq if O==Y else B),U,U,0,0,0,c,AZ)*BC(12.*Bk+LOG2U6+F6-(Aq if O==R else B),U,U,0,0,0,c,ALPHA_G);Da=DF*DY+F7-(Bj if O==Y else B);Db=12.*DY+LOG2U6+F8-(Bj if O==R else B);CR+=DAG_SURV_X*CS*AE(Da,U,A3)*AE(Db,U,A3);DZ+=DAG_SURV_X*CS*AE(Da,U,0)*AE(Db,U,0)
			Ar=DF*Bk+DR-(Aq if O==Y else B);Au=12.*Bk+LOG2U6+DS-(Aq if O==R else B);A6=b[f]*BE*C6*(A-(A-t)*((Ar+Au)/2e1))*E(B,A-y(ceil(4.*Ar/J),Ao,B,300,r)-y(ceil(4.*Au/J),A5,A4,300,r));Dc=Al(U,Ar,t);Dd=Al(U,Au,t);De=NORMS+TDIV+Dc+Dd+2.*Am(U,U,A3,t)+IDEAL;import model_bn254_v6 as AQ;Df=b[f]*(Bi.desc_b1_6d6d_cost(f,U,b[f],SIEVE_HIT,SCAN,ZERO,BOUND_CELL_Q2_ON,Cy,AQ.C_LIST_B1,AQ.C_B1C_ROW,AQ.C_HIT_LO,DA)[0]if DESC_B1_6D6D_ON else 2.*log(U/8.)*SIEVE_HIT+SCAN+ZERO+(.21875+148./(.7087*f)if BOUND_CELL_Q2_ON else Cy))+F4*PAIR_SETUP
			if b[f]*De<Df+b[f]*(CR+BE)*De:CT=Be;A6*=An;Bl=b[f]
			else:CT='sieve';A6*=E(B,A-Bg(Y,ceil(Ar),U,0,0,0,AZ,A3,U)-Bg(R,ceil(Au),U,0,0,0,ALPHA_G,A3,U))*An;Bl=b[f]*(CR+BE)
			Dg=NORMS+TDIV+BB(U,Ar,Bl)+BB(U,Au,Bl)+IDEAL;Dh=2.*BL*(ceil(E(Ar,Au)/64.)*5.+1e1)+2.*Am(U,U,0,t)+Dc+Dd;Di=K(b[f],b[f]*(DZ+BE));Bm=(BK+b[f]*Dg+Di*Dh if CT==Be else BK+Df+Bl*Dg+Di*Dh)+2**40;A7=E(C5,(A+BJ*A6/AY)**-AY)if A6>B else A;u[O].append((Ap,AG,f,A7,Bm,A6));CO=K(CO,A6);CP=E(CP,A7);AF[(Aq,Bj),O]=Q(how=CT,R=f,mu=A6,p0=A7,phi_dag=A7,c_det=A,W_log2=log2(Bm/AI))
		DV[O]=Bh[O]=u[O][-1][3];CL[O]=CM[O]=u[O][-1][4];F3[O]=CN[O]=K(A[5]for A in u[O]);DW[O]=A
	def AR(u4,um,bs,sd):
		A=sd
		if BOT_SUBBINS_ON:
			F=G=H=B
			for(I,J,K,L,M,K)in u[A]:C=y(u4,um,bs,I,J);F+=C*M;G+=C*L;H+=C
			return F,G,H
		D=y(u4,um,bs,r,570);E=y(u4,um,bs,570,590);return D*CL[A]+E*CM[A],D*DV[A]+E*Bh[A],D+E*DW[A]
	from bisect import bisect_left as CQ;AK={Y:[],R:[]};Av={Y:[],R:[]};Dj={Y:[],R:[]};Dk={Y:[],R:[]}
	def Bn(arr,xs,lim):A=CQ(xs,lim-1e-09);return arr[A-1]if A else B
	def l(s,lim):return Bn(Av[s],AK[s],lim)
	def Aw(s,lim):return Bn(Dj[s],AK[s],lim)
	def Ax(s,lim):return Bn(Dk[s],AK[s],lim)
	CU=[]
	for(g,z,Z,BF,BG,h,i,p,_)in Eu:
		assert BF<=g and(BF<g or h==0 and i==0),f"non-decreasing DAG edge at ({g},{Z})";e=N(BF);Dl=log2(b[p]);Bo=(z+Dl)/12.;Dm=(g+Dl)/12.;F9=(e-J)/c if e>J else B;m=J+BG*F9 if e>J else J;CV=h*m+i*e+A3;CW=ceil(h*(F(P(J))+(F(BG*(BF-P(J)),c)if e>J else 0))+i*BF);AL=CX=Dn=B
		for((CY,FA,FB),(FC,FD))in X(QBINS,QBINS_LO):FE=DF*Bo+FA-(g if Z==Y else B);FF=12.*Bo+LOG2U6+FB-(g if Z==R else B);AL+=CY*BC(FE,J,e,BG,h,i,c,AZ)*BC(FF,J,e,BG,h,i,c,ALPHA_G);Do=DF*Dm+FC-(z if Z==Y else B);Dp=12.*Dm+LOG2U6+FD-(z if Z==R else B);CX+=DAG_SURV_X*CY*AE(Do,J,CV)*AE(Dp,J,CV);Dn+=DAG_SURV_X*CY*AE(Do,J,CW)*AE(Dp,J,CW)
		v=DF*Bo+DR-(g if Z==Y else B);w=12.*Bo+LOG2U6+DS-(g if Z==R else B);FG=A-(A-t)*((v+w)/2e1+2.*(h+i));FH=y(ceil(4.*v/J),Ao,B,300,r)+y(ceil(4.*w/J),A5,A4,300,r);BN,FI,FJ=AR(ceil(4.*v/J),Ao,B,Y);BO,FK,FL=AR(ceil(4.*w/J),A5,A4,R);BP=b[p]*AL*C6*FG*E(B,A-FH);Dq=Al(J,v,t);Dr=Al(J,w,t);Ds=NORMS+TDIV+Dq+Dr+2.*(Am(J,m,CV,t)+(h+i)*PRIME)+IDEAL;import model_bn254_v6 as AQ;Dt=b[p]*(Bi.desc_b1_6d6d_cost(p,J,b[p],SIEVE_HIT,SCAN,ZERO,BOUND_CELL_Q2_ON,Cy,AQ.C_LIST_B1,AQ.C_B1C_ROW,AQ.C_HIT_LO,DA)[0]if DESC_B1_6D6D_ON else 2.*log(J/8.)*SIEVE_HIT+SCAN+ZERO+(.21875+148./(.7087*p)if BOUND_CELL_Q2_ON else Cy))+F2*PAIR_SETUP
		if b[p]*Ds<Dt+b[p]*(CX+AL)*Ds:CZ=Be;BP*=An;Bp=b[p]
		else:CZ='sieve';BP*=F0(v,w,e,BG,h,i,A3);Bp=b[p]*(CX+AL)
		Du=NORMS+TDIV+BB(J,v,Bp)+BB(J,w,Bp)+IDEAL;FM=2.*BL*(ceil(E(v,w)/64.)*5.+1e1);Dv=FM+2.*(Am(J,m,CW,t)+(h+i)*PRIME)+Dq+Dr;Dw=K(b[p],b[p]*(Dn+AL));Ay=(BK+b[p]*Du+Dw*Dv if CZ==Be else BK+Dt+Bp*Du+Dw*Dv)+2**40;AS=E(C5,(A+BJ*BP/AY)**-AY)if BP>B else A;FN=h*(Aw(Y,m)+Aw(R,m))+i*(Aw(Y,e)+Aw(R,e))+FI+FK;Bq=AS+FN;A8=Ay+h*(l(Y,m)+l(R,m))+i*(l(Y,e)+l(R,e))+BN+BO;Br=A+h*(Ax(Y,m)+Ax(R,m))+i*(Ax(Y,e)+Ax(R,e))+FJ+FL;AT=g,z;BD[AT,Z]=A8;DT[AT,Z]=Bq;DU[AT,Z]=Br;AF[AT,Z]=Q(how=CZ,R=p,mu=BP,p0=AS,phi_dag=Bq,c_det=Br,W_log2=log2(A8/AI));Ca=AK[Z];A9=Av[Z];Bs=Dj[Z];Bt=Dk[Z];assert not Ca or g>=Ca[-1];Ca.append(g);A9.append(A8 if not A9 or A8>A9[-1]else A9[-1]);Bs.append(Bq if not Bs or Bq>Bs[-1]else Bs[-1]);Bt.append(Br if not Bt or Br>Bt[-1]else Bt[-1]);CU.append((g,z,Z,h,i,m,e,v,w,Ay,AS))
	Dx={Y:u[Y][:],R:u[R][:]};Dy=_B+1e-12
	for GB in C(24):
		FO={Y:AK[Y][:],R:AK[R][:]};FP={Y:Av[Y][:],R:Av[R][:]};Dz=lambda sd,lm:Bn(FP[sd],FO[sd],lm)
		for O in(Y,R):
			D_=[]
			for(Ap,AG,f,A7,Bm,A6)in Dx[O]:E0=Bm*Dy+H5_BLIND_T*A7*1.05*Dz(O,K(215.,AG/1e1+H5_BLIND_SHIFT)+.01);D_.append((Ap,AG,f,A7,E0,A6));AF[(Ap/1e1,AG/1e1),O][Es]=log2(E0/AI)
			u[O]=D_;CL[O]=CM[O]=u[O][-1][4]
		AK={Y:[],R:[]};Av={Y:[],R:[]}
		for(g,z,Z,h,i,m,e,v,w,Ay,AS)in CU:BN=AR(ceil(4.*v/J),Ao,B,Y)[0];BO=AR(ceil(4.*w/J),A5,A4,R)[0];FQ=Ay*Dy+H5_BLIND_T*AS*1.05*Dz(Z,K(215.,z+H5_BLIND_SHIFT)+.01);A8=FQ+h*(l(Y,m)+l(R,m))+i*(l(Y,e)+l(R,e))+BN+BO;AT=g,z;BD[AT,Z]=A8;AF[AT,Z][Es]=log2(A8/AI);AK[Z].append(g);A9=Av[Z];A9.append(A8 if not A9 or A8>A9[-1]else A9[-1])
	AU=1e9
	for O in(Y,R):
		for((Ap,AG,f,A7,FR,_),(_,_,_,_,FS,_))in X(Dx[O],u[O]):AU=K(AU,FS/(FR+H5_BLIND_T*A7*1.05*l(O,K(215.,AG/1e1+H5_BLIND_SHIFT)+.01)))
	for(g,z,Z,h,i,m,e,v,w,Ay,AS)in CU:BN=AR(ceil(4.*v/J),Ao,B,Y)[0];BO=AR(ceil(4.*w/J),A5,A4,R)[0];FT=Ay+h*(l(Y,m)+l(R,m))+i*(l(Y,e)+l(R,e))+BN+BO+H5_BLIND_T*AS*1.05*l(Z,K(215.,z+H5_BLIND_SHIFT)+.01);AU=K(AU,BD[(g,z),Z]/FT)
	assert AU>=_B;CK.cache_clear();DP.cache_clear();DQ.cache_clear();Aa,Cb,AM,GC=DN;BQ,AA=Ev;Ab=(Aa-J)/c;Az=J+Cb*Ab;s=J+BQ*Ab;import fd_bounds as Cc;BR=BOOT_KM if BOOT_2GATE_ON else 0;Bu=BOOT_TAU2 if BOOT_2GATE_ON else B;E1=J+BR*Ab if BR else Az;BS=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>BQ and BOOT_KM1<BR and BOOT_TAU15>Bu;E2=BOOT_KM1 if BS else 0;E3=BOOT_TAU15 if BS else B;FU=J+E2*Ab if BS else E1;E4=bool(BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES);BT=M(BOOT_SG_GATES)if E4 else((E2,E3),(BR,Bu))if BS else((BR,Bu),)if BOOT_2GATE_ON else();E5,FV=Cc.df_sg(J,N(Aa),Cb,AM,c,BQ,AA,BT);Cd={}
	@V
	def Ac(m):
		Y,E=E5,FV;U=B;O,H,M,Z,a=D(o),J*T,ceil,S.sumprod,o.__getitem__;b,c,d,V=AJ.sub,AJ.mul,AJ.truediv,At.repeat
		for(W,X)in Y.items():
			P=K(D(X)-1,floor((m-W*E-W*J)/E))+1
			if P<=0:continue
			A=m-W*J+BOOT_ALPHA_G;F=K(P,0 if A<=j else M(A/E))
			while F>0 and(A-(F-1)*E)/H<=j:F-=1
			while F<P and(A-F*E)/H>j:F+=1
			if F<P:U+=G(X[F:P])
			if F>0:
				Q=(O-1)*H;L=0 if A<=Q else K(F,floor((A-Q)/E))
				while L>0 and M((A-(L-1)*E)/H)<O:L-=1
				while L<F and M((A-L*E)/H)>=O:L+=1
				if L<F:
					R=Cd.get(A)
					if R is None:
						I=0 if A<=Q else floor((A-Q)/E)
						while I>0 and M((A-(I-1)*E)/H)<O:I-=1
						while M((A-I*E)/H)>=O:I+=1
						N=0 if A<=j else M(A/E)
						while N>0 and(A-(N-1)*E)/H<=j:N-=1
						while(A-N*E)/H>j:N+=1
						R=I,list(k(a,k(M,k(d,k(b,V(A),k(c,C(I,N),V(E))),V(H)))));Cd[A]=R
					I,e=R;U+=Z(e[L-I:F-I],X[L:F])
		return U
	A0=AP[Cr];AN=Cv+LOG2U6;Ad=ceil(A0['ng_hi'])
	@V
	def Ce(m):return D1*(A-.001*(m/2e1+2.*(AM+1)))*C6*An*.5*E(B,A-y(ceil(4.*m/J),A5,A4,300,r))
	@V
	def Bw(m):return K(A,D2*BI(m-C4,s,AA,512))
	E6=AX.lru_cache(H)(lambda m_,t_:BI(m_,s,t_,512));E7=[BQ]+[A[0]for A in BT]+[Cb];Bx=[AA]+[A[1]for A in BT];Cf=[J+A*Ab for A in E7];n=D(Bx);FW=[H]+[Cc.joint_u2(J,Ab,c,BQ,E7[A],AA,s,_conv)for A in C(1,n)];FX=[H]+[[(K(AA,B+8)+C4,K(AA-B,Bx[A]),C)for(B,C)in FW[A]]for A in C(1,n)]
	@V
	def A_(ix,m):
		if ix==0:return Bw(m)
		C=A_(ix-1,m);A=B
		for(D,E,F)in FX[ix]:A+=F*E6(m-D,E)
		return K(C,D2*A)
	import model_bn254_v6 as FY;By=Bv(1975)[0];FZ=(1<<31)*By;E8=lambda da,db:FY.ntt3_F(63*(da+db+1))+(da+db+1)*4.*By;Fa=G((1<<31-A)*6.*E8(1<<A,1<<A)for A in C(32));Fb=G((1<<32-A)*G(2.*E8(2<<A,2<<A)for A in C(A))for A in C(1,32));Bz=FZ+Fa+Fb+(1<<32)*(1224500+2.*By)+61.*(1<<32)*By+1975.*IDEAL;BU=N(1<<59);assert Bz<BU and log2(Bz)<=58.324;B0=64;E9=10611996;Ae=E9;EA=0
	for EB in C(2,B0+1):
		while Ae%EB==0:Ae//=EB
	for A1 in C(1,B0):
		Cg=1
		for Ch in C(1,B0+1):Cg=Cg*(A1*B0+Ch)%E9
		if S.gcd(Ae,Cg%Ae)>1:
			EA+=1
			for EC in C(A1*B0+1,(A1+1)*B0+1):
				while Ae%EC==0:Ae//=EC
	assert Ae==1 and EA==2;AB=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def Fc(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=AB(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=AB(B,G,n)[:A]
		return B[:d]
	def B_(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=Fc(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=AB(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=AB(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	B1=13199;Ci=[1]
	for Ch in C(1,9):Ci=AB(Ci,[Ch,1],B1)
	Af=[[[-A*8%B1,1]for A in C(8)]]
	while D(Af[-1])>1:Af.append([AB(Af[-1][2*A],Af[-1][2*A+1],B1)for A in C(0,D(Af[-1])//2)])
	Cj=[B_(Ci,Af[-1][0],B1)]
	for ED in reversed(Af[:-1]):Cj=[B_(Cj[A//2],ED[A],B1)for A in C(D(ED))]
	assert[A[0]for A in Cj]==[S.prod(A*8+B for B in C(1,9))%B1 for A in C(8)];Ck=BB(s,Ad,2.**Cu);Ag=[Al(s,Ad,.999)+Am(s,Cf[1],Bx[0],.999)+(AM+1)*PRIME+(B if BOOT_2GATE_ON else BU)]+[Am(Cf[A],Cf[A+1],Bx[A],.999)for A in C(1,n)];Fd=Ag[0];Fe=Ag[1]if n>1 else B;Ff=Ag[-1]if n>2 else B;Cl=(C_LLL_CAP if BOOT_1CAND_CAP_ON and FIX_LLL<=DESCBK_NEW[_A]else FIX_LLL)+EN+(BOOT_K_TRY if BOOT_1CAND_CAP_ON else 144.)*(NORMS+EO)+EQ;x=[];B2=[];Ah=[];Cm=[];B3=[];B4=[[]for A in C(n)];Cn=K(Ce(A)for A in C(1,Ad+1))
	for BV in A0[AV]:
		C1=[Ac(ceil(AN+A/1e2+.005))for A in BV[3]];D0=G(C1);Fg=[floor(AN+A/1e2-.005)for A in BV[3]];D3=[G(A_(A,B)for B in Fg)for A in C(n)];x.append(D0);Cm.append((D0*D0-G(A*A for A in C1))/2.);B3.append(D3[0])
		for EE in C(n):B4[EE].append(D3[EE])
		B2.append(Cl+D(C1)*(Ck+IDEAL+Cx)+G(D3[A]*Ag[A]for A in C(n)));Ah.append(D(C1))
	L=D(x);AO=G(x)/L;AC=G(B2)/L;C2=G(Cm)/L;EF=G(Ah)/L;C3=sqrt(G((A-AO)**2 for A in x)/(L-1));C7=sqrt(G((A-AC)**2 for A in B2)/(L-1));EG=C3/sqrt(L);EH=C7/sqrt(L);Fh=G(((A-AO)/C3)**3 for A in x)/L;Fi=G(((A-AO)/C3)**4 for A in x)/L;Fj=G(((A-AC)/C7)**3 for A in B2)/L;Fk=G(((A-AC)/C7)**4 for A in B2)/L;C8=AO-3.*EG;Fl=AC+3.*EH;EI=EF-3.*sqrt(G((A-EF)**2 for A in Ah)/(L-1)/L);EJ=sqrt(G((A-C2)**2 for A in Cm)/(L-1)/L);EK=2.**Cw*(C2+3.*EJ)/(C8/BA);A2=[ceil(AN+B/1e2+.005)for A in A0[AV]for B in A[3]];EL=[(log2(Ac(A))-log2(Ac(A+8)))/8. for A in C(K(A2)-80,E(A2)+1,8)];EM=K(EL);ET=E(EL);C9=D4=H
	for BW in(EM,ET):
		BX=A
		for BY in A0[C0]:BX*=(A-A/BY)/(A-BY**(BW-A))
		EU=[G(Ac(ceil(AN+A/1e2+.005))*2.**(BW*(B/1e2+BOOT_ALPHA_G))for(A,B)in X(A[3],A[5]))/BX for A in A0[AV]];D5=G(EU)/G(x);EV=sqrt(G((A-D5*B)**2 for(A,B)in X(EU,x))/(L-1)/L)/AO
		if C9 is H or D5-3.*EV<C9-3.*D4:C9,D4=D5,EV
	Fm=W(Bw(A)>=Bw(A+1)for A in C(K(A2)-2,E(A2)+1))and W(Ac(A)>=Ac(A+1)for A in C(K(A2),E(A2)+1));B5=AX.lru_cache(H)(lambda m:BI(m,s,AA,512));EW=[floor(AN+B/1e2-.005)for A in A0[AV]for B in A[3]];D6=[(log2(B5(A))-log2(B5(A+8)))/8. for A in C(K(EW)-90,E(EW)+1,8)];EX=K(D6);CA=B
	for BW in(K(D6),E(D6)):
		BX=A
		for BY in A0[C0]:BX*=(A-A/BY)/(A-BY**(BW-A))
		EY=[G(Bw(floor(AN+A/1e2-.005))*2.**(BW*B/1e2)for(A,B)in X(A[3],A[5]))/BX for A in A0[AV]];EZ=G(EY)/G(B3);Fn=sqrt(G((A-EZ*B)**2 for(A,B)in X(EY,B3))/(L-1)/L)/(G(B3)/L);CA=E(CA,EZ+3.*Fn)
	Fo=2.**(A+1e1*EX)/CA;B6=[B]*161;B6[0]=A;D7={}
	for BZ in A0[C0]:
		if BZ<=256:
			Ba=[B]*161;D8=A;Ea=A/BZ;Fp=A-Ea;A1=0;Fq=log2(BZ)
			while D8>1e-13:
				Ai=P(I(A1*Fq))
				if Ai>160:break
				B_=Fp*D8
				for Bb in C(161-Ai):Ba[Bb+Ai]+=B6[Bb]*B_
				D8*=Ea;A1+=1
			B6=Ba
		else:CB=P(I(log2(BZ)));D7[CB]=D7.get(CB,B)+A/BZ
	for(CB,Eb)in a(D7.items()):
		Ba=[B]*161;D9=exp(-Eb);A1=0
		while D9>1e-14:
			Ai=A1*CB
			if Ai>160:break
			for Bb in C(161-Ai):Ba[Bb+Ai]+=B6[Bb]*D9
			A1+=1;D9*=Eb/A1
		B6=Ba
	DC={}
	for(Fr,AL)in d(B6):
		if AL>1e-08:Ec=Fr+1&~1;DC[Ec]=DC.get(Ec,B)+AL
	Ed=AW(DC.items());DD=AX.lru_cache(H)(lambda m:Ac(m-BOOT_ALPHA_G));Fs=AX.lru_cache(H)(lambda m:G(B*DD(m-A)for(A,B)in Ed));Ft=AX.lru_cache(H)(lambda m:G(B*B5(m-A)for(A,B)in Ed));DE=[];DG=[];CC=[]
	for BV in A0[AV]:
		Ee=Ef=AB=B
		for(Eg,Fu)in X(BV[3],BV[5]):DH=ceil(AN+Eg/1e2+.005);CD=floor(AN+Eg/1e2-.005);Eh=P(I(Fu/1e2))+1&~1;Ee+=DD(DH-Eh)*(DD(DH)/Fs(DH));Ef+=B5(CD-Eh)*(B5(CD)/Ft(CD));AB+=B5(CD)
		DE.append(Ee);DG.append(Ef);CC.append(AB)
	Ei=G(DE)/G(x);Fv=sqrt(G((A-Ei*B)**2 for(A,B)in X(DE,x))/(L-1)/L)/(G(x)/L);Ej=G(DG)/G(CC);Fw=sqrt(G((A-Ej*B)**2 for(A,B)in X(DG,CC))/(L-1)/L)/(G(CC)/L);Cd.clear();E5.clear();E6.cache_clear();Ek=[Cl+Ah[A]*(Ck+IDEAL+Cx)+4.*G(B4[B][A]*Ag[B]for B in C(n))for A in C(L)];El=G(Ek)/L;Em=El+3.*sqrt(G((A-El)**2 for A in Ek)/(L-1)/L);B7=Cn*(C8/BA)*(A-EK);GD=C8;Fx=F1(B,Ad);GE=G(B3)/G(Ah);B8=Fl;Bc=(2.**Cu+144.)/EI*B8;CE=2.*Ez(s)+EP;CF=AM*l(R,Az)+l(R,N(Aa));B9=AM*Aw(R,Az)+Aw(R,N(Aa));CG=AM*Ax(R,Az)+Ax(R,N(Aa));Bd=a(A[0]for A in BD if A[1]==R);DI=Q(on=q(Cz),rows=Bd,w_vals=[BD[A,R]for A in Bd],phi_vals=[DT[A,R]for A in Bd],c_vals=[DU[A,R]for A in Bd],params=Q(LB=J,x_ea=s,nA=Az,nB=N(Aa),kA=AM,tau=AA));Aj,Ak,DJ=CF,B9,CG
	if Cz:Fy=M((J+A*Ab,B)for(A,B)in BT);En=2 if BOOT_KNAP_S4_ON else 1;Eo,Ep,Eq=[Cc.boot_gate_knapsack_sg(Bd,DI[A],J,s,Az,N(Aa),AM,AA,Fy,sc=En)for A in(Cq,Cp,Co)];Aj=K(BM(Eo[0]),CF);Ak=K(BM(Ep[0]),B9);DJ=K(BM(Eq[0]),CG);DI.update(w_cfg=Eo[1],phi_cfg=Ep[1],c_cfg=Eq[1],sc=En)
	DK,DL,CH=AR(ceil(4.*Ad/J),A5,A4,R);Fz=abs(CH-y(ceil(4.*Ad/J),A5,A4,r,590));Aj+=DK;CF+=DK;Ak+=DL;B9+=DL;DJ+=CH;CG+=CH;AD=A/(A-Ak)if Ak<A else H;F_=A/(A-B9)if B9<A else H;G0=AD/B7;G1=B8/B7+Bc+Aj+(BU if BOOT_2GATE_ON else B);G2=CE+AD*G1;Er=2.*G2/AI;G3=Cn*(C8/(2.*BA)-2.**Cw*(C2+3.*EJ));G4=log2(2.*(CE+AD*(B8/G3+Bc+Aj))/AI);G5=log2(2.*(CE+AD*(Em/B7+Bc*Em/B8+Aj))/AI);G6=log2(Er);G7=Er/2.**Ct;G8=log2(2.*AD*Aj/AI);G9=log2(2.*(CE+AD*(B8/B7+Bc))/AI);return Q(ok=Ak<=.6 and AD is not H and AD<5. and Bz<BU,mode='pure_k1_boole_wald_iid_dp_boot',nodes=D(AF),lb=J,nb_r=AY,nb_alpha=BJ,p0_floor=C5,base_prim=DM,counted_frac=An,two_log=G6,desc_cap_log2=Ct,markov_cap_fail=G7,two_dag=G8,two_boot_exp=G9,boot_split_ps_ir_log2=I(log2(Bz),3),boot_split_det_charge_log2=I(log2(BU),3),boot_cfg=AW(DN),boot_dp_lattices=L,boot_dp_mean_k=G(Ah)/L,boot_dp_E_mean=AO,boot_dp_E_se=EG,boot_dp_E_cv=I(C3/AO,4),boot_dp_E_min_ratio=I(K(x)/AO,4),boot_dp_E_skew=I(Fh,3),boot_dp_E_kurt=I(Fi,2),boot_dp_W_mean_log2=log2(AC),boot_dp_W_se_rel=EH/AC,boot_dp_W_cv=I(C7/AC,4),boot_dp_W_max_ratio=I(E(B2)/AC,4),boot_dp_W_skew=I(Fj,3),boot_dp_W_kurt=I(Fk,2),boot_dp_K_min=K(Ah),boot_dp_K_lo=EI,boot_dp_Q_mean=C2,boot_dp_pair_loss=EK,boot_dp_strip_ir=Ck,boot_dp_cst_min=Cn,boot_dp_cst_used_min_max=[K(Ce(A)for A in set(A2)),E(Ce(A)for A in set(A2))],boot_dp_slope_lo=EM,boot_dp_slope_hi=ET,boot_dp_first_moment_factor=C9,boot_dp_first_moment_factor_se=D4,boot_dp_surv_monotone=Fm,boot_dp_ecm_ir=Fd,boot_dp_fix_ir=Cl,boot_dp_surv_per_lattice=G(B3)/L,boot_charge=BA,boot_two_log_if_charge12=G4,boot_two_log_if_survivors_x4=G5,h5_blind_on=True,h5_blind_trials=H5_BLIND_T,h5_blind_fb_bits=[19,20],h5_blind_shift_bits=H5_BLIND_SHIFT,h5_blind_fixed_point_ok=bool(AU>=_B),h5_blind_min_ratio=I(AU,9),boot_dp_overshoot_share=Bc/(B8/B7),boot_dp_ecm_share_of_W=G(G(B4[A][B]*Ag[A]for A in C(n))for B in C(L))/L/AC,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(BS),boot_sg_on=q(E4),boot_sg_n_gates=n,boot_sg_gates=[list(A)for A in BT],boot_sg_surv_per_lat=[G(A)/L for A in B4],boot_sg_ecm_per_lat=Ag,boot_3gate_b_mid1=FU,boot_3gate_tau15=E3,boot_3gate_g15_surv=G(B4[1])/L if n>1 else B,boot_3gate_g15_ecm_ir=Fe,boot_2gate_b_mid=E1,boot_2gate_tau2=Bu,boot_2gate_g2_surv=G(B4[-1])/L if n>2 else B,boot_2gate_g2_ecm_ir=Ff,boot_2gate_mono=W(A_(A,B)>=A_(A,B+1)and(A==0 or A_(A,B)<=A_(A-1,B))for A in C(n)for B in C(K(A2)-2,E(A2)+1)),bot_subbins_on=q(BOT_SUBBINS_ON),bot_subbins_n=D(u[Y])+D(u[R]),bot_subbins_part_err=Fz,bot_subbins_mu_min=CO if BOT_SUBBINS_ON else K(CN.values()),bot_subbins_p0_max=CP if BOT_SUBBINS_ON else E(Bh.values()),boot_dp_surv_slope_lo=EX,boot_dp_surv_smallprime_factor=CA,boot_dp_surv_margin=Fo,boot_dp_first_moment_exact_nl=I(Ei,4),boot_dp_first_moment_exact_nl_se=I(Fv,4),boot_dp_surv_exact_nl=I(Ej,4),boot_dp_surv_exact_nl_se=I(Fw,4),boot_dp_ng_hi=Ad,boot_x_ea=I(s,4),boot_root_retained_bytes_log2=I(log2(CI(0,s,A)/8.),4),boot_root_bytes_log2=I(log2(8.*CI(0,s,A)/8.),4),boot_prob=B7,boot_miss=Fx,phi_dag_one=Ak,p_boot_tree=Ak,e_runs_per_log=AD,e_trials_per_log=G0,c_det_one=DJ,w_dag_one=Aj,w_dag_one_wc=CF,phi_dag_one_wc=B9,e_runs_per_log_wc=F_,c_det_one_wc=CG,boot_knap=DI,bot_jcut=U,bot_r=(BOT_R,),bot_mu=CN,bot_p0=Bh,bbw=DK,bbp=DL,bbc=CH,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,repeat_prob=B,mu_min=K(A['mu']for A in AF.values()),p0_max=E(A['p0']for A in AF.values()),p0_min=K(A['p0']for A in AF.values()))
def bareiss_lll_12d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=H,ret_dl=J):
	q=stage2;r=S.sumprod;c=12;K=[1]+[0]*c;R=[[0]*c for A in C(c)];AJ=[[r(B,A[:6])for B in G6]for A in B];AK=[[r(B,A[6:])for B in G6]for A in B]
	for d in C(c):
		AL=AJ[d];AN=AK[d];U=R[d]
		for V in C(d+1):
			AA=B[V];AO=R[V];s=r(AL,AA[:6])*sa_num+r(AN,AA[6:])*sa_den
			for A in C(V):s=(K[A+1]*s-U[A]*AO[A])//K[A]
			if V<d:U[V]=s
			else:K[d+1]=s
	AB=(((dnum,dden),)+q if isinstance(q[0],tuple)else((dnum,dden),q))if q is not H else((dnum,dden),)
	if not track_stats:
		for(A1,A2)in AB:
			A=1
			while A<c:
				F=R[A];M=B[A]
				for D in C(A-1,-1,-1):
					N=F[D]
					if not N:continue
					L=K[D+1]
					if N>0:
						if N<<1>L:P=((N<<1)+L)//(L<<1)
						else:continue
					elif-N<<1>L:P=-(((-N<<1)+L)//(L<<1))
					else:continue
					e=B[D];i=R[D]
					if P==1:M[:]=k(int.__sub__,M,e);F[:D]=k(int.__sub__,F[:D],i[:D])if D else[]
					elif P==-1:M[:]=k(int.__add__,M,e);F[:D]=k(int.__add__,F[:D],i[:D])if D else[]
					else:M[:]=[A-P*B for(A,B)in y(M,e)];F[:D]=[A-P*B for(A,B)in y(F[:D],i[:D])]if D else[]
					F[D]=N-P*L
				X=K[A];f=K[A-1];g=K[A+1];b=F[A-1];t=f*g+b*b
				if A2*t<A1*X*X:
					B[A-1],B[A]=M,B[A-1];j=R[A-1]
					if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
					A3=A-1
					for d in C(A+1,c):U=R[d];l=U[A3];m=U[A];U[A3]=(l*b+m*f)//X;U[A]=(l*g-m*b)//X
					K[A]=t//X;A=A3 if A>1 else 1
				else:A+=1
		return(B,K,R)if ret_dl else B
	AC=AW(K);A4=E(A.bit_length()for A in K[1:]);Y=E(Z(R[A][B]).bit_length()for A in C(c)for B in C(A));a=1<<Y;AP=G(A.bit_length()for A in K[1:12]);n=AD=A5=AE=0;AF=A6=O
	for(A1,A2)in AB:
		A=1;A7=J
		while A<c:
			F=R[A];M=B[A]
			for D in C(A-1,-1,-1):
				N=F[D]
				if not N:continue
				L=K[D+1]
				if N>0:
					if N<<1>L:P=((N<<1)+L)//(L<<1)
					else:continue
				elif-N<<1>L:P=-(((-N<<1)+L)//(L<<1))
				else:continue
				if A7:AE+=1
				e=B[D];i=R[D]
				if P==1:M[:]=k(int.__sub__,M,e)
				elif P==-1:M[:]=k(int.__add__,M,e)
				else:M[:]=[M[A]-P*e[A]for A in C(12)]
				u=N-P*L;F[D]=u
				if u>=a or u<=-a:Y=Z(u).bit_length();a=1<<Y
				for V in C(D):
					v=F[V]-P*i[V];F[V]=v
					if v>=a or v<=-a:Y=Z(v).bit_length();a=1<<Y
				AG=(Z(P).bit_length()+63)//64;A8=(L.bit_length()+63)//64;n+=12*A8*A8+(D+1)*5*AG*A8+240*AG
			for V in C(A):
				if 2*Z(F[V])>K[V+1]:A6=J
			X,f,g,b=K[A],K[A-1],K[A+1],F[A-1];h=(X.bit_length()+63)//64;n+=15*h*h
			if A2*(f*g+b*b)<A1*X*X:
				B[A-1],B[A]=M,B[A-1];j=R[A-1]
				if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
				for d in C(A+1,c):
					U=R[d];l,m=U[A-1],U[A];AQ=l*b+m*f;AR=l*g-m*b;w,AS=AM(AQ,X);x,AT=AM(AR,X)
					if AS or AT:A5+=1
					U[A-1]=w;U[A]=x;n+=44*h*h
					if w>=a or w<=-a:Y=Z(w).bit_length();a=1<<Y
					if x>=a or x<=-a:Y=Z(x).bit_length();a=1<<Y
				t=f*g+b*b;AH,AU=AM(t,X)
				if AU:A5+=1
				K[A]=AH;n+=12*h*h
				if AH>AC[A]:AF=J
				AD+=1;A7=A>1;A=A-1 if A>1 else 1
			else:A7=J;A+=1
	if not W(2*Z(R[A][B])<=K[B+1]for A in C(1,c)for B in C(A)):A6=J
	z=E(A.bit_length()for A in AC[1:]);T=(z+63)//64;o=(ceil(1.5*z+9)+63)//64;A0=(z+9+63)//64;A9=(ceil(.5*z+9)+63)//64;p=ceil(AP/log2(1e1/9.));AV=11*(12*o*T+60*A0*A9)+275*A0*T;AX=12*o*T+60*A0*A9+22*T;AY=15*T*T;AZ=12*T*T+440*o*T;AI=(p+11)*AV+p*AX+(2*p+11)*AY+p*AZ+6188*T*T;return B,Q(swaps=AD,swap_back_sr_updates=AE,s_max_det=p,monotone_d_ok=AF,inductive_sr_inv_ok=A6,exact_div_errors=A5,max_d_bits=A4,max_d_limbs=(A4+63)//64,max_lam_bits=Y,max_lam_limbs=(Y+63)//64,uniform_limbs=[T,o,A0,A9],obs_within_uniform=(Y+63)//64<=o and(A4+63)//64<=T,measured_limb_ir_log2=I(log2(E(1,n)),2),wc_det_ir_int=AI,wc_det_ir_log2=ceil(log2(AI)*1e2)/1e2)
def verify_bareiss_910_cert(B,G6,sa_num=1,sa_den=1):
	I=S.sumprod;D=12;A=[1]+[0]*D;F=[[0]*D for A in C(D)];O=[[I(B,A[:6])for B in G6]for A in B];P=[[I(B,A[6:])for B in G6]for A in B]
	for E in C(D):
		Q=O[E];R=P[E];L=F[E]
		for G in C(E+1):
			M=B[G];T=F[G];K=I(Q,M[:6])*sa_num+I(R,M[6:])*sa_den
			for H in C(G):
				N=A[H+1]*K-L[H]*T[H]
				if N%A[H]!=0:return J
				K=N//A[H]
			if G<E:L[G]=K
			else:A[E+1]=K
	U=W(2*Z(F[B][D])<=A[D+1]for B in C(1,D)for D in C(B));V=W(10*(A[B-1]*A[B+1]+F[B][B-1]*F[B][B-1])>=9*A[B]*A[B]for B in C(1,D));return U and V
def verify_live_bareiss_12d_lll(seed=20261120):
	w='swap_back_sr_updates';import bisect,json,random;from pathlib import Path;import model_bn254_v6 as D;AI=D.load_data();x=AI[Ag];b=D.build_exact_int_geom(x)[0];A=D.P_BN254;k=U(3,-1,A);AJ=D.load_witnesses();Az=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];c=0xa8ccdee3ccdbd36d;AM=[D.b62d(A)for A in AJ[BH][0][0].split()];AN=[[A if C==6+B else 0 for C in C(12)]for B in C(6)]
	for L in C(6):AO=[1 if A==L else 0 for A in C(6)];y=[G(AO[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];A_=[3*B%A for B in D._pmul_h(AM,y,A)];B0=[G(Az[B][A]*A_[A]for A in C(6))*k%A for B in C(6)];AN.append(AO+[B-A if B>A//2 else B for B in B0])
	def z(B_in,sn,sd,lim):G,A=bareiss_lll_12d(B_in,b,sn,sd,O,11,40);H,B=bareiss_lll_12d(G,b,sn,sd,O,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[Af],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=I(log2(2.**A[Ae]+2.**B[Ae]),2));B[AL]=A[AK]and A[AG]and A[AF]==0 and A[AC]and D<=A[Af]and B['two_stage_joint_wc_ir_log2']<lim;return H,B
	a,H=z(AN,c,1,4e1);A0=verify_bareiss_910_cert(a,b,c,1)
	for AP in a:
		y=[G(AP[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];B1=[G(AP[6+A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)]
		if D._pmul_h(AM,y,A)!=B1:A0=J
	AQ=[[A7(A,B)for(A,B)in A]for A in x['EMB_ZK']];B2=[A7(A,B)for(A,B)in x['EMB_W']];AR=M(M(A.real for A in A)for A in AQ);AS=M(M(A.imag for A in A)for A in AQ);BX=log2(AI[A1][As]['4']);AT=random.Random(seed);d=[factorial(A)for A in C(13)];AU=[]
	for e in C(2):
		for f in C(2):
			for g in C(5):
				if(B3:=16-16*e-9*f-4*g)<0:continue
				for A2 in C(K(B3,12-e-f-g)+1):
					if(AV:=A2+g+f+e)==0:continue
					AU.append((d[12]//(d[12-AV]*d[A2]*d[g]*d[f]*d[e])*(1<<AV),(A2,g,f,e)))
	B4=[];AX=0
	for(B5,m)in AU:AX+=B5;B4.append(AX)
	h=[];A3=AW(a)
	for A4 in C(12):
		for L in C(A4+1,12):A3.append([a[A4][A]+a[L][A]for A in C(12)]);A3.append([a[A4][A]-a[L][A]for A in C(12)])
	for AY in A3:
		AZ,Aa=AY[:6],AY[6:];Ab=E(0,E(E(Z(A)for A in AZ),E(Z(A)for A in Aa),1).bit_length()-40);Ah=N(1<<Ab);Ai=[A/Ah for A in AZ];Aj=[A/Ah for A in Aa];Ak=B
		for L in C(3):Al=A7(S.sumprod(AR[L],Ai),S.sumprod(AS[L],Ai));Am=A7(S.sumprod(AR[L],Aj),S.sumprod(AS[L],Aj));n=D.U_BN254*B2[L]*Al*Al-Am*Am;Ak+=log2(n.real*n.real+n.imag*n.imag)+4.*Ab
		h.append(Ak-Cv-LOG2U6)
	h.sort();H['live_boot0_144_offsets_min_med_max']=[I(h[0],2),I(h[72],2),I(h[-1],2)];H['boot0_exact_match']=A0;p={}
	for(B6,B7)in((18,'sq162_g'),(23,'sq213_f')):
		m,B8,B9,BA=AJ[Ad][B6];R,BB,BC=D.b62d(B8),D.b62d(B9),D.b62d(BA);BD=U(3,-1,R);A5=[1]
		for m in C(5):A5.append(A5[-1]*BB%R)
		An=[G(D.ZK_NUM[B][A]*A5[A]for A in C(6))*BD%R for B in C(6)];A6=An+[-BC*A%R for A in An];Ao=U(A6[0],-1,R);BE=[[R if A==0 else 0 for A in C(12)]]+[[-A6[A]*Ao%R-(R if-A6[A]*Ao%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];m,p[B7]=z(BE,1,1,34.)
	X=(1<<220)-1;BF=[AT.randrange(-X//2,X//2)for A in C(11)];BG=[[X if A==0 else 0 for A in C(12)]]+[[BF[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];m,p['sq220_wc']=z(BG,1,1,34.)
	def BI(mat,k):
		B=[[F(mat[A][B])for B in C(k)]for A in C(k)];D=F(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			G=B[A][A];D*=G
			for H in C(A+1,k):
				J=B[H][A]/G
				for I in C(A,k):B[H][I]-=J*B[A][I]
		return D
	import fd_bounds as Ap;Aq,T,Y=Ap.verify_g6_sylvester_eigs(b);V=[P(BI(b,A))for A in C(1,7)];BJ=V+[V[5]*V[A-7]for A in C(7,13)];BK=0,1,4/3,2,4,8,64/3,64,256
	def A8(d12,ln,lx,q,em=0):return G(E(j,G(log2(ln[A])for A in C(A)),log2(d12)-2*(12-A)*log2(q)-G(log2(lx[A])for A in C(12-A)),A*log2(em)-log2(BK[A])if em and A<=8 else j)for A in C(1,12))
	def q(J,ex,xm,b2,lm,st):
		M=st;I=E(A.bit_length()for A in J);f=G(A.bit_length()for A in J[:11]);X=log2(J[11]);g,h,i,j=(I+63)//64,(ceil(1.5*I+9)+63)//64,(I+9+63)//64,(ceil(.5*I+9)+63)//64;L=[N(f)];O=[];Y=0
		for(P,(Z,a))in enumerate(M):
			S=log2(N(a)/N(Z))
			if P==0:A=[0]+[A.bit_length()for A in J];F=E(B,.5*(log2(b2)+I-log2(lm)))+8.
			else:k,l=M[P-1];Q=log2(_B/(N(k)/N(l)-.25));A=[0]+[K(J[A-1].bit_length(),ceil(A*(12-A)/2.*Q+A/12.*X))for A in C(1,13)];F=E(B,.5*(log2(b2)-log2(lm)+11.*Q))+8.
			b=ceil(E(_B,.5*(log2(4.*b2)-log2(lm))+8.));m=(b+63)//64;R=(ceil(F)+63)//64;D=[0]+[(A[B]+63)//64 for B in C(1,13)];H=[0]+[(ceil(A[B]+F)+63)//64 for B in C(1,13)];n=lambda u,dd:49 if dd==2 and u<=3 else 20 if dd==1 and u<=2 else K(12*u*dd,17*E(1,u-dd+1)*dd+68*E(1,u-dd+1)+8*u+8*dd+60 if dd>=2 else 19*E(1,u-dd+1)+8*u+68);o=86 if ceil(F)<=127 and b<=127 else 60*R*m
			def p(j):C=E(A[j-1],A[j],A[j+1]);B=E(ceil(A[j]+F),ceil(A[j+1]+F));return 80 if C<=64 and B<=127 else 116 if C<=64 and B<=191 else 126 if E(A[j-1],A[j])<=64 and A[j+1]<=128 and B<=191 else 159 if A[j-1]<=64 and E(A[j],A[j+1])<=128 and B<=191 and B+E(A[j],A[j+1])<=254 else 180 if C<=128 and B<=191 else 236 if C<=128 and B<=255 else K(44*E(H[j],H[j+1])*D[j],Ap.bsg_wc_allz(E(H[j],H[j+1]),(C+64)//64))
			q=0,10,19,28,28,37,46,57,57,66,75,86;r=lambda k_:K(G(5*R*D[A]for A in C(1,k_)),q[k_-1])if R<=2 and W(D[A]<=2 for A in C(1,k_))else G(5*R*D[A]for A in C(1,k_));c=[0]+[G(n(H[A],D[A])+o+r(A)for A in C(1,A+1))for A in C(1,12)];s=[0]+[G(9 if D[A]==1 and H[A]<=2 else 12 if D[A]<=2 and H[A]<=3 else 8*D[A]+8 for A in C(1,A+1))for A in C(1,12)];t=[0]+[12*D[B]*D[B]+(11-B)*p(B)+22*D[B]+(44 if D[B]==2 else 26 if D[B]==1 else 0)+(35 if E(A[B-1],A[B],A[B+1])<=128 and E(ceil(A[B]+F),ceil(A[B+1]+F))<=255 else 12*D[B]+35)for B in C(1,12)];T=[0]+[15*D[A]*D[A]for A in C(1,12)];U=E(t[A]+c[A]+T[A]+(s[A-1]+T[A-1]if A>1 else 0)for A in C(1,12));Y+=G(c[1:])+G(T[1:])+(6188*D[12]*D[12]if P==0 else 0);O.append((U,S,U/S))
			if P<len(M)-1:Q=log2(_B/(N(Z)/N(a)-.25));L.append(E(xm,G(K(J[A-1].bit_length(),A/12.*X+A*(12-A)/2.*Q)for A in C(1,12))))
			else:L.append(xm)
		d=[];V=B
		for(U,S,u)in O:V=E(V,u);d.append(V)
		e=ceil(Y+G(d[A]*E(B,L[A]-L[A+1])+O[A][0]for A in C(len(M))))+ex;v=G(ceil(E(B,L[A]-L[A+1])/O[A][1])for A in C(len(M)));return e,ceil(log2(e)*1e2)/1e2,I,v,[g,h,i,j]
	A9=E(b[A][A]for A in C(6));Ar=[A**(2*B)*V[B-1]for B in C(1,7)]+[A**12*V[5]*c**(B-6)*V[B-7]for B in C(7,13)];At=[X*X*BJ[A-1]for A in C(1,13)];BL=[((1<<59)-1)**2]*12;BM=[1764**A*V[A-1]for A in C(1,7)]+[1764**6*V[5]*1000**(A-6)*V[A-7]for A in C(7,13)];i=1<<64;Au=[i*i*BM[A-1]for A in C(1,13)];Av=(11,40),(9,10);Aw=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);BN=(5,16),(3,8),(1,2),(5,8),(3,4),(7,8),(24,25);AA,AB,BO,BP,BQ=q(Ar,0,A8(Ar[11],o(T+[c*A for A in T]),o(Y+[c*A for A in Y],reverse=O),A),ceil(6*A*A*E(Y)+c*A9),N(K(T)),Av);AD,AE,BY,BR,BS=q(At,0,A8(At[11],o(T+T),o(Y+Y,reverse=O),X),ceil(X*X*E(Y)+A9),N(K(T)),Av);r,s,BZ,Ba,Bb=q(BL,13828,B,((1<<59)-1)**2+1,_B,Aw);t,u,Bc,BT,BU=q(Au,0,A8(Au[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in Y]+[1764*A for A in Y],reverse=O),i,2083306956),3528*i*i*A9,1e3*K(T),BN);AH=(1<<59)-1;BV=[[AH if A==0 else 0 for A in C(12)]]+[[AT.randrange(-AH//2,AH//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,v=bareiss_lll_12d(BV,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,9,32,Aw[1:]);Ax=v[AK]and v[AG]and v[AF]==0 and v[w]==0;Ay=Aq and BO==H['max_d_bits']and AA<=2.**AB and AB<=35.25 and AA<=FIX_LLL and AD<=2.**AE and AE<=30.23 and AD<2**36 and r<=2.**s and s<=22.45 and r<=PAIR_SETUP and t<=2.**u and u<=27.34 and t<2**27.34 and Ax;BW=Ay and H[AK]and H[AG]and H[AF]==0 and H[w]==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and A0 and W(A[AK]and A[AG]and A[AF]==0 and A[w]==0 and A[AC]and A[AL]and A[Ac]<28. for A in p.values());return Q(ok=BW,zero_float_lll=O,unified_delta='9/10',input_uniform_wc=O,input_uniform_wc_proved=Ay,g6_lambda_min_gt_50k=Aq,univ_boot_wc_ir_int=AA,univ_boot_wc_ir_log2=AB,univ_boot_s_max=BP,univ_boot_limbs=BQ,univ_sq220_wc_ir_int=AD,univ_sq220_wc_ir_log2=AE,univ_sq220_s_max=BR,univ_sq220_limbs=BS,univ_pair_setup_p59_ir_int=r,univ_pair_setup_p59_ir_log2=s,pair_setup_budget_log2=I(log2(PAIR_SETUP),3),pair_setup_p59_proved=r<=PAIR_SETUP and s<=22.45 and Ax,univ_lat_b2_p61_ir_int=t,univ_lat_b2_p61_ir_log2=u,univ_lat_b2_p61_s_max=BT,univ_lat_b2_p61_limbs=BU,lat_b2_p61_proved=t<2**27.34 and u<=27.34,inductive_sr_inv_ok=O,all_step_lam_tracked=O,swap_back_sr_zero_ok=O,boot_p6=H,special_q_live=p)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;X=random.Random(seed);H=(1<<64)-1;b=S.gcd
	def Bb(a_int,b_int,N_int,n0p):
		F=N_int;N=[a_int>>64*A&H for A in C(5)];O=[b_int>>64*A&H for A in C(5)];L=[F>>64*A&H for A in C(5)];A=[0]*7
		for P in C(5):
			Q=N[P];I=0
			for B in C(5):D=Q*O[B]+A[B]+I;A[B]=D&H;I=D>>64
			E=A[5]+I;A[5]=E&H;A[6]=E>>64;M=A[0]*n0p&H;J=A[0]+M*L[0]>>64
			for B in C(1,5):D=M*L[B]+A[B]+J;A[B-1]=D&H;J=D>>64
			E=A[5]+J;A[4]=E&H;A[5]=A[6]+(E>>64);A[6]=0
		K=G(A[B]<<64*B for B in C(6))
		if K>=F:K-=F
		return K
	def Bc(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&H,F>>64&H];I=[E&H,E>>64&H];J=[B&H,B>>64&H];A=[0,0,0]
		for K in C(2):L=G[K]*I[0]+A[0];M=L&H;R=L>>64;N=G[K]*I[1]+A[1]+R;S=N&H;T=A[2]+(N>>64);O=M*n0p&H;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&H;Q=T+(P>>64);A[1]=Q&H;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AU=AV=AW=O
	for e in C(32):
		F=X.getrandbits(318)|1<<318|1;Bd=-U(F,-1,1<<64)&H;A7=X.randrange(F);A8=X.randrange(F)
		if Bb(A7,A8,F,Bd)!=A7*A8*U(1<<320,-1,F)%F:AU=J
		h=(1<<128)-1 if e==0 else(1<<127)+1 if e==1 else X.getrandbits(126)|1<<126|1;Be=-U(h,-1,1<<64)&H;Aq=X.randrange(h);i=X.randrange(h)
		if Bc(Aq,i,h,Be)!=Aq*i*U(1<<128,-1,h)%h:AV=J
		f,V=A7|1,A8;AX=0
		while V>0:
			AX+=1
			if V&1==0:V>>=1
			else:
				if f<V:f,V=V,f
				if f==V:break
				f,V=V,f-V>>1
		if f!=b(A7|1,A8)or AX>640 or AX*138.+3e1>lehmer_gcd_ir(320):AW=J
	Ar=279;At=47<=mul_L(2)and Ar<=mul_L(5)and W(22*A*A+32*A+21<=mul_L(A)for A in C(6,101))
	def A9(n):
		if n<2 or n%2==0:return n==2
		B,D=n-1,0
		while B%2==0:B>>=1;D+=1
		for E in(2,3,5,7,11,13,17):
			if E>=n:continue
			A=U(E,B,n)
			if A in(1,n-1):continue
			for F in C(D-1):
				A=A*A%n
				if A==n-1:break
			else:return J
		return O
	def AA(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def AB(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def AC(k,X,Z,a24,N):
		E=a24;A,B=X,Z;C,D=AA(X,Z,E,N)
		for F in bin(k)[3:]:
			if F=='1':A,B=AB(A,B,C,D,X,Z,N);C,D=AA(C,D,E,N)
			else:C,D=AB(A,B,C,D,X,Z,N);A,B=AA(A,B,E,N)
		return A,B
	Bf=[A for A in C(2,180)if A9(A)];Bg=[A**P(log(180)/log(A))for A in Bf];AD=30;Bh=[A for A in C(1,AD//2)if b(A,AD)==1]
	def Au(arr,modN):
		C=arr;B=modN;A=b(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;E,F=0,D(C)-1
		while E+1<F:
			G=(E+F)//2;H=b(C[G],I)
			if 1<H<I:return H
			if H==1:E=G
			else:F=G
		return A if 1<A<B else 1
	Av=s=u=AY=AZ=Aa=Aw=v=w=0
	for e in C(8):
		L=X.randrange(1<<16,(1<<17)-1)|1
		while not A9(L):L+=2
		Z=X.randrange(1<<16,(1<<17)-1)|1
		while not A9(Z)or Z==L:Z+=2
		Ab=X.randrange(1<<221,(1<<222)-1)|1
		while not A9(Ab):Ab+=2
		F=L*Z*Ab
		for Ac in C(6,14):
			Av+=1;j=(Ac*Ac-5)%F;AE=4*Ac%F;Bi=(AE-j)%F;Ax=16*j*j*j*AE%F;Ad=b(Ax,F)
			if Ad>1:
				if Ad in(L,Z):
					s+=1;u+=1;Aa+=1
					if Ad==L:v+=1;w+=1
				continue
			y=U(Bi,3,F)*(3*j+AE)*U(Ax,-1,F)%F;k,d=U(j,3,F),U(AE,3,F);l=[d]
			for Bj in Bg:k,d=AC(Bj,k,d,y,F);l.append(l[-1]*d%F)
			Bk=l[-1]%L==0;Bl=l[-1]%Z==0;Bm,Bn=AA(k,d,y,F);AF={1:(k,d),2:(Bm,Bn)}
			for z in C(3,AD//2):Bo,Bp=AF[z-1];Bq,Br=AF[z-2];AF[z]=AB(Bo,Bp,k,d,Bq,Br,F)
			Ae,Af=AC(AD,k,d,y,F);AG,AI=AC(6,Ae,Af,y,F);Ay,Az=AC(5,Ae,Af,y,F);m=1;Ag=[1]
			for e in C(6,55):
				for z in Bh:Bs,Bt=AF[z];m=m*(AG*Bt-AI*Bs)%F
				Ag.append(m);Bu,Bv=AB(AG,AI,Ae,Af,Ay,Az,F);Ay,Az,AG,AI=AG,AI,Bu,Bv
			g=Bk or m%L==0;AJ=Bl or m%Z==0
			if not(g or AJ):continue
			s+=1
			if g:v+=1
			if g and AJ:AY+=1
			AK=Au(l,F)
			if AK in(L,Z):
				u+=1;Aa+=1
				if g and(AK==L or b(l[-1],F//AK)==L or b(m,F//AK)==L):w+=1
				if g and AJ:AZ+=1
			else:
				Ah=Au(Ag,F)
				if Ah in(L,Z):
					u+=1;Aw+=1
					if g and(Ah==L or b(Ag[-1],F//Ah)==L):w+=1
					if g and AJ:AZ+=1
	A_=u/N(E(1,s));B0=w/N(E(1,v));import model_bn254_v6 as B1;n=B1.rho_tab_1024();A0=B1.load_data()[A1];M=set();B2=E(A[1]for A in QBINS);B3=E(A[2]for A in QBINS);B4={P(A):B for(A,B)in A0[As].items()}
	for(B5,Bw,B6,Bx,By,Bz,B_,C0,e)in A0[AH]:
		Ai=N(Bx);AL=59.+By*(Ai-59.)/c if Ai>59. else 59.;C1=log2(B4[C0]);B7=(Bw+C1)/12.;C2=ceil(DF*B7+B2-(B5 if B6==Y else B));C3=ceil(12.*B7+LOG2U6+B3-(B5 if B6==R else B));B8=ceil(Bz*AL+B_*Ai);C4=ceil(B8+A3);M.add((59.,C2));M.add((59.,C3))
		if AL>59.+1e-09:M.add((I(AL,4),B8));M.add((I(AL,4),C4))
	C5,B9,CJ,e=A0[BH];BA,BB=A0['ea'];Aj=(C5-59.)/c;C6=I(59.+BA*Aj,4);C7=I(59.+B9*Aj,4);M.add((C6,ceil(A0[Cr]['ng_hi'])));M.add((C7,BB));BC=BOOT_SG_GATES if BOOT_2GATE_ON and BOOT_SG_ON else((BOOT_KM1,BOOT_TAU15),(BOOT_KM,BOOT_TAU2))if BOOT_2GATE_ON and BOOT_3GATE_ON else((BOOT_KM,BOOT_TAU2),)if BOOT_2GATE_ON else();C8=[BA]+[A[0]for A in BC]+[B9];BD=[BB]+[A[1]for A in BC]
	for BE in C(D(BD)):M.add((I(59.+C8[BE+1]*Aj,4),BD[BE]))
	if BOT_SUBBINS_ON:
		import fd_bounds as BF
		for(BG,C9)in((Y,BF.BOT_R_F),(R,BF.BOT_R_G)):
			for(CA,CB)in enumerate(C9):BI=P(I(10*CT_CUT))+CA;BJ=BI/1e1;CC=(BI+1)/1e1;CD=log2(B4[CB]);BK=(CC+CD)/12.;M.add((CT_CUT,ceil(DF*BK+B2-(BJ if BG==Y else B))));M.add((CT_CUT,ceil(12.*BK+LOG2U6+B3-(BJ if BG==R else B))))
	o=N(A6);AM=0;Ak=O;BL=log2(AS);A2=.05;BM=D(n);BN=A5/T;Al=P;AN={}
	for(p,CE)in a(M):
		e,q,i,BO,BP=C_(p,CE,t,n)
		if BO and BO>q:Ak=J
		AO=E(1,P(ceil((p-16.)/A2)));AP=p,q,i,BP
		if AP in AN:
			if AN[AP]<o:o=AN[AP]
			AM+=AO;continue
		BQ=sqrt(q);CF=2./(BQ*log(BQ));BR=A/log2(q);BS=AT/BP;A4=N(A6)
		for BT in C(0,AO,20):
			BU=K(AO,BT+20);CG=x(K(p,16.+BU*A2),q,i,n,J)*BS
			for CH in C(BT,BU):
				Am=16.+CH*A2;BV=p if Am+A2>p else Am+A2;BW=(Am-BL)*BR;BX=(BV-BL)*BR;An=BW-2. if BW>3. else A
				if An<=A:BY=A
				else:BZ=Al(An*BN);BY=n[BZ]if BZ+1<BM else A/factorial(Al(An))
				if BX<=A:Ao=A
				else:Ap=BX*BN;r=Al(Ap);Ao=n[r+1 if Ap>r else r]if(r+1 if Ap>r else r)<BM else B
				AQ=A-BY/(Ao if Ao>1e-300 else 1e-300)*CF
				if AQ<B:AQ=B
				AR=CG*AQ
				if AR<1.05:AR=x(BV,q,i,n,J)*AQ*BS
				if AR<A4:A4=AR
		AN[AP]=A4
		if A4<o:o=A4
		AM+=AO
	Ba=Ak and o>=A and D(M)>=40 and AM>=50000;CI=AU and AV and AW and At and s>=45 and AY>=15 and v>=40 and A_>=.85 and B0>=.85 and Ba;return Q(ok=CI,mont5_32_exact_ok=AU,mont2_32_exact_ok=AV,lehmer32_exact_ok=AW,cios5_exact_ir=Ar,mont5_budget_ir=MONT5,all_L_5_100_below_budget=At,suyama12_curves=Av,suyama12_smooth_hits=s,suyama12_isolated_single_prime=u,suyama12_multi_factor_hits=AY,suyama12_multi_factor_split=AZ,suyama12_p1_hits=v,suyama12_p1_isolated=w,suyama12_p1_cond_iso_rate=I(B0,4),suyama12_s1_iso=Aa,suyama12_s2_iso=Aw,suyama12_per_curve_cond_iso_rate=I(A_,4),ecm_1rung_t2_ok=Ba,ecm_1rung_targets=D(M),ecm_1rung_intervals_checked=AM,ecm_1rung_min_iv_ratio=I(o,6),ecm_1rung_w_le_b1=Ak)
def verify_live_z6_la_kernels(seed=20261120):
	import random,model_bn254_v6 as A;B=A.R_BN254;H=U(A.P_BN254,10,B);g=(1<<317)//B;V=(1<<64)-1;F=random.Random(seed);assert g<1<<64 and(H*H-H+1)%B==0
	def h(A):
		F=A<0;E=-A if F else A;G=[E>>64*A&V for A in C(5)];I=(G[4]<<3|G[3]>>61)&V;H=I*g>>64;D=E-H*B
		if D>=B:D-=B
		if D>=B:D-=B
		if D>=B or D<0:return-1,-1
		if F and D:D=B-D
		return D,E//B-H
	i=O;j=0
	for u in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[F.randrange(-(1<<315),1<<315)for A in C(50)]:
		A6,Y=h(u)
		if A6!=u%B or Y<0 or Y>2:i=J
		if Y>j:j=Y
	a=O
	for b in C(8):
		P=[0,0,0];M=0
		for S in(1,-1):
			for R in(0,1,2):L=F.randrange(B);P[R]+=S*L;k=1 if R==0 else H if R==1 else(H-1)%B;M=(M+S*k*L)%B
		for(l,m)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(F.randrange(-255,256),F.randrange(-255,256))for A in C(8)]:L=F.randrange(B);A7,A8=1 if l>=0 else-1,1 if m>=0 else-1;P[0]+=A7*(Z(l)*L);P[1]+=A8*(Z(m)*L);M=(M+(l+m*H)*L)%B
		N=[h(A)[0]for A in P];n=(N[0]-N[2]+H*(N[1]+N[2]))%B
		if n!=M:a=J
	A9=5*(B-1)<1<<256;X=128;c=[[F.randrange(B)for A in C(32)]for A in C(X)];c[0]=[B-1]*32;d=[[[c[A][B]>>64*C&V for C in C(4)]for B in C(32)]for A in C(X)];v=(1<<43)-128;w=W(v+A<<10<=(1<<64)-1 and v+A>>32>0 for A in C(X))
	def T(Q):
		L=[[0]*5 for A in C(32)];M=0;B=0;N=D(Q);H=0
		def I(J,U,k=0):
			nonlocal M;A=0
			for B in C(4):D=J[B]+U[B]+A;J[B]=D&V;A=D>>64
			if k:J[4]=J[4]+A&V
			else:M+=A
		while H<N:
			A=K(15,N-H);J=Q[H:H+A];B+=31 if A==15 else(A+1)//2*2+A
			for F in C(0,32,2):
				T,U=L[F],L[F+1];B+=5+(A+1)//2;E=0
				while E<A:
					O=K(5,A-E);P,R=AW(d[J[E]][F]),AW(d[J[E]][F+1]);B+=2
					for S in C(1,O):I(P,d[J[E+S]][F]);I(R,d[J[E+S]][F+1]);B+=10
					I(T,P,1);I(U,R,1);B+=10;E+=O
				B+=5
			B+=2 if A==15 else 0;H+=A
		return[G(L[B][A]<<64*A for A in C(5))for B in C(32)],M,B
	x=0;o=0
	for y in[[0]*200]+[[F.randrange(X)for A in C(A)]for A in C(0,35)]:
		AA,p,b=T(y);o+=p
		if AA!=[G(c[B][A]for B in y)for A in C(32)]:x+=1
	z=T([0]*15)[2];q=z/48e1;AC=W(T([0]*(15+A))[2]-T([0]*A)[2]==z for A in C(15));AD=E(T([0]*B)[2]-A.C_UNIT_5*32.*B for B in C(15));r=6.*AD/32.;e=323.+r;A0=0;A1=F.getrandbits
	for _ in C(64):
		A2=[[]for A in C(6)]
		for _ in C(100):A2[rand_below(A1,6)].append(rand_below(A1,X))
		for AE in A2:b,p,AF=T(AE);o+=p;A0+=AF
	A3=A0/2048.;A4=I(q,4);s=A9 and w and x==0 and o==0 and AC and q<=A.C_UNIT_5 and e<=A.OP[AB]and A3<=1e2*A.C_UNIT_5+r;AG=s;t=O
	for b in C(12):
		P=[0,0,0];M=0
		for f in(1,2,3,4,5,17):
			for R in(0,1,2):
				S=F.choice((1,-1));L=F.randrange(B);k=1 if R==0 else H if R==1 else(H-1)%B
				if f<=4:
					for b in C(f):P[R]+=S*L
				else:P[R]+=S*(f*L)
				M=(M+S*f*k*L)%B
		N=[h(A)[0]for A in P];n=(N[0]-N[2]+H*(N[1]+N[2]))%B
		if n!=M:t=J
	import boot_dp as AH;A5,AI,AJ,AK,AL,AM=AH._verify_tgcsr_ext32(c,B,F,A,e);return Q(ok=i and a and s and t and A5 and e<=A.OP[AB],mu_r_hex=hex(g),barrett_5limb_exact_ok=i,barrett_max_q_err=j,z6_3bucket_2coord_row_ok=a,unit4_5entry_subblock_max=5,unit4_5limb_carry_ok=AG,unit4_8vec_ok=s,unit4_8vec_u64_idx_43b_ok=w,unit4_8vec_10blk_ir=I(q,4),unit4_8vec_realistic_ir=A4,unit4_8vec_w100_row_ir=I(A3,2),unit4_8vec_6bkt_tail_wc_ir=I(r,2),row_tail_total_wc_ir=I(e,2),row_tail_with_tgcsr_6bkt_wc_ir=I(AM,3),unit4_v4_expand_ok=t,unit4_reg_exact_ir=A4,unit4_reg_ir=A.C_UNIT_5,tgcsr_ext32_loop_ok=A5,tgcsr_m4_n1_wc_ir=I(AI,5),tgcsr_m4_n8_ir=I(AK,5),tgcsr_m4_charged_ir=A.C_M4_TG,tgcsr_scale_n1_wc_ir=I(AJ,5),tgcsr_scale_n8_ir=I(AL,5),tgcsr_scale_charged_ir=A.C_SCALE_TG,gen1_reg_2coord_ir=42.,gen1_sign_split_42op_ok=a,row_tail_exact_ir=323,c_tail_budget_ir=A.OP[AB],zero_tabm_plain_sparse=O)
def verify_deg8_dispersion_and_prod_yield(seed=20261120):
	import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as AS;A6=L.load_data();BA=A6[Ag];BB=L.build_exact_int_geom(BA)[0];AT=L.ZK_NUM;t=L.W_COEFFS;A7,BC=AS._eval_zk_mod,AS._eval_poly_mod;AV=L.load_witnesses();o=AV['deg8_campaign'];c=o['tower'];V,N,AW,BD,AX,BE,BF,BG=c['u_t'],c['p_t'],c['r_t'],c['lb'],c['nA'],c['nB'],c['kA'],c['kB'];i,Aa,v,Ab=1<<BD,1<<AX,1<<BE,1<<2*AX;p=L._isp;BH=L._ppow_h([0,1,0,0,0,0],N,N);Ac=L._ppow_h(BH,N,N);Ae=L._ppow_h(Ac,N,N);BI=L._ppow_h(Ae,N**3,N);q=[-((V+1)*B+(2 if A==0 else 0))%N for(A,B)in d(t)];A8=q;A9=[1,0,0,0,0,0]
	for w in C(6):A9=L._pmul_h(A9,A8,N);A8=L._ppow_h(A8,N,N)
	x=L._pmul_h(q,q,N);BK=L._pmul_h(x,q,N);BL=L._pmul_h(x,x,N);BM,BN,BO,BP,BQ=[L.F_REC_COEFFS[A]for A in(8,6,4,2,0)];AA=[A%N for A in BM]
	for(BR,BS)in((BN,q),(BO,x),(BP,BK),(BQ,BL)):BT=L._pmul_h([A%N for A in BR],BS,N);AA=[(A+B)%N for(A,B)in X(AA,BT)]
	Af=p(N)and p(AW)and N==36*V**4+36*V**3+24*V**2+6*V+1 and AW==36*V**4+36*V**3+18*V**2+6*V+1 and BI==[0,1,0,0,0,0]and Ac!=[0,1,0,0,0,0]and Ae!=[0,1,0,0,0,0]and U(A9[0],(N-1)//2,N)==N-1 and AA==[0]*6;Ah=[F(A,3)for A in L.SIGMA_NUM];AB=[[F(1)]+[F(0)]*5,Ah]
	for w in C(4):AB.append(L._pmul_h_q(AB[-1],Ah))
	Ai=M(M(P(3*AB[B][A])for B in C(6))for A in C(6));T=L._mh_int;Aj=S.sumprod
	def Ak(p):B=M(Aj(A,p)for A in Ai);E=M(Aj(A,B)for A in Ai);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BU(pa,pb):A=M(A//3 for A in T(pa,pa));D=M(A//3 for A in T(pb,pb));E=T(t,A);return A,D,Ak(M((V+1)*E[B]+2*A[B]+D[B]for B in C(6)))//729
	def BV(pa2,pb2):D=pb2;E=pa2;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));N=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(t,N);return Ak(M(L[A]+O[A]for A in C(6)))//729
	def AC(xs):
		A=xs
		while D(A)>1:A=[A[B]*A[B+1]if B+1<D(A)else A[B]for B in C(0,D(A),2)]
		return A[0]if A else 1
	AD=L._primes_upto(Aa);BW=AC([A for A in AD if A<=i]);BX,BY=AC([A for A in AD if i<A<=8192]),AC([A for A in AD if 8192<A<=Aa])
	def Al(n):return L._brent(n)
	def Am(n):
		A=S.gcd(n,BW)
		while A>1:n//=A;A=S.gcd(n,A)
		if n==1:return O
		F=0
		for H in(BX,BY):
			A=H
			while n>1:
				A=S.gcd(n,A)
				if A==1:break
				n//=A;B=[A]
				while B:
					E=B.pop()
					if E<1<<20 or p(E):
						F+=1
						if F>BF:return J
					else:D=Al(E);B.append(D);B.append(E//D)
		if n==1:return O
		if n<Ab:return n<=v
		if n>v*v or p(n):return J
		B=[n];G=0
		while B:
			C=B.pop()
			if C==1:continue
			if C<Ab or p(C):
				if C>v:return J
				G+=1
				if G>BG:return J
				continue
			D=Al(C)
			if D==C:return J
			B.append(D);B.append(C//D)
		return O
	BZ=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def y(side,q,s,rho,first=J):
		b=first;c=[A7([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=U(c[0],-1,q);N=[[0]*12 for A in C(12)];N[0][0]=q
		for K in C(1,6):N[K][K]=1;N[K][0]=-c[K]*g%q
		for K in C(6):N[6+K][6+K]=1;N[6+K][0]=rho*c[K]*g%q
		bareiss_lll_12d(N,BB,1,1,J);Y=[([G(A[B]*AT[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AT[B][D]for B in C(6))for D in C(6)])for A in N];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];d=0;h=set();e=H
		for I in BZ:
			if D(I)==1:O=I[0][0];Z=M(S[O]);a=M(T[O])
			elif D(I)==2:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);A,B,E,F=S[O],S[X],T[O],T[X];Z=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];a=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5]
			else:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);i=I[2][0]+(0 if I[2][1]==1 else 12);A,B,V,E,F,W=S[O],S[X],S[i],T[O],T[X],T[i];Z=A[0]+B[0]+V[0],A[1]+B[1]+V[1],A[2]+B[2]+V[2],A[3]+B[3]+V[3],A[4]+B[4]+V[4],A[5]+B[5]+V[5];a=E[0]+F[0]+W[0],E[1]+F[1]+W[1],E[2]+F[2]+W[2],E[3]+F[3]+W[3],E[4]+F[4]+W[4],E[5]+F[5]+W[5]
			if not any(Z)or not any(a):continue
			k,l,P=BU(Z,a)
			if side==0:
				if P%q!=0:continue
				P//=q
			if P<=0 or not Am(P):continue
			Q=BV(k,l)
			if side==1:
				if Q%q!=0:continue
				Q//=q
			if Q<=0 or(Q,P)in h or not Am(Q):continue
			R=[0]*12
			for(m,n)in I:
				j=N[m]
				for f in C(12):R[f]+=j[f]if n==1 else-j[f]
			if not L.is_ideal_primitive_oh(R[:6],R[6:]):continue
			if b==1:return R[:6],R[6:],Q,P
			if e is H:e=R[:6],R[6:],Q,P
			h.add((Q,P));d+=1
		return H if b==1 else(d,e)if b==2 else d
	def An(cside,cq,av,bv):
		I=cside;A=cq;C=L._ppowmod([0,1],A,L.H_COEFFS,A)
		if D(C)<2:C+=[0]*(2-D(C))
		C[1]=(C[1]-1)%A
		for E in L._roots_mod(L._pgcd(C,L.H_COEFFS,A),A):
			K,J=A7(av,E,A),A7(bv,E,A)
			if J==0:continue
			B=K*U(J,-1,A)%A
			if B==0:continue
			F=BC(t,E,A)
			if I==0 and(((V+1)*F+2)*B*B+1)%A==0:return 0,A,E,B
			if I==1:
				G=B*B%A;H=G*G%A;M=H*G%A;N=H*H%A
				if(N+(8+5*F)*M+(30+6*F)*H+(-4-7*F)*G+(-5-2*F))%A==0:return 1,A,E,B
	e=O
	for(Ba,Ao,Bb,Bc,Bd)in o['live_ctrl']:
		if Ao<=i or y(Ba,Ao,Bb,Bc,J)!=Bd:e=J
	for(Ap,Aq,AE,Be,Ar,AF,Bf)in o['live_d2']:
		r=y(*Ap,first=1)
		if r is H or not i<AF<AE<Ap[1]or(r[2]if Aq==1 else r[3])%AE!=0:e=J;continue
		At=An(Aq,AE,r[0],r[1])
		if At is H:e=J;continue
		Bg,s=y(*At,first=2)
		if Bg!=Be or s is H or(s[2]if Ar==1 else s[3])%AF!=0:e=J;continue
		Au=An(Ar,AF,s[0],s[1])
		if Au is H or y(*Au,first=0)!=Bf:e=J
	Z=[[P(A)for A in A.split()]for A in o['compact_100'].split(';')];Av=W(A[1]>i for A in Z)
	def j(rs):A=[A[3]for A in rs];F=D(A);C=G(A)/F;H=G((A-C)**2 for A in A)/(F-1);J=E(B,(H-C)/E(C*C,1e-12));return Q(n=F,min=K(A),max=E(A),mean=I(C,2),fano_v_over_m=I(H/C,3),k_hat=I(J,4),n_zero=G(1 for A in A if A==0))
	AG,AI,AJ=j([A for A in Z if A[0]==1 and A[2]==0]),j([A for A in Z if A[0]==1 and A[2]==1]),j([A for A in Z if A[0]==1]);AK,AL,AM=j([A for A in Z if A[0]==0 and A[2]==0]),j([A for A in Z if A[0]==0 and A[2]==1]),j([A for A in Z if A[0]==0]);AN=L.rho_tab_1024();Aw=D(AN);Bh=A6[A1][AH];Ax={P(A):B for(A,B)in A6[A1][As].items()};Bi=log2(Ax[4]);AO={}
	def k(m,nA,nB,kA,kB,al):
		if nB<=59.:
			J=(m+al)/59.
			if J<=A:return A
			L=ceil(J*1024.);return AN[L]if L<Aw else B
		G=nA,nB,kA,kB
		if G not in AO:
			D=(nB-59.)/24.;M=P(I(24.*(nA-59.)/(nB-59.)));R=[log1p(D/(59.+A*D))if A<M else B for A in C(24)];S=[log1p(D/(59.+A*D))if A>=M else B for A in C(24)];F=[[A]]
			for E in C(1,kA+1):F.append([A/E for A in _conv(F[-1],R)])
			AO[G]=D,[(A+B,[(B,A)for(B,A)in d(F[A]if B==0 else _conv(F[A],S))if A])for A in C(kA+1)for B in C(kB+1)]
		D,T=AO[G];N=B;O=1024./59.;U=D*O
		for(E,V)in T:
			W=(m-E*59.-E*D)/D if D>0 else 1e9;X=(m-E*59.+al)*O
			for(Q,Y)in V:
				if Q<=W:H=ceil(X-Q*U);N+=Y*(A if H<=0 else AN[H]if H<Aw else B)
		return K(A,N)
	b=[];f=[]
	for(Ay,Bj,w,w)in AV[Ad]:
		Az=L.b62d(Bj);AP=log2(Az);z=_SQ_NORMS_CACHE.get((Ay,Az));A_=next((A for A in Bh if A[2]==Ay and A[0]<=AP<=A[1]),H)
		if A_ is H or not z:continue
		B0,Bk,A0,g,Bl,l,m,Bm,w=A_;n=59.+Bl*(g-59.)/96.;B1=log2(Ax[Bm]);B2=(B1-Bi)/12.;B3=(Bk+B1)/12.;B4=G(A*k(48*B3+B-(B0 if A0==Y else 0),n,g,l,m,AZ)*k(12*B3+LOG2U6+C-(B0 if A0==R else 0),n,g,l,m,ALPHA_G)for(A,B,C)in QBINS);B5=B6=B
		for(Bn,Bo)in z:B7=Bn+48.*B2-(AP if A0==Y else B);B8=Bo+12.*B2-(AP if A0==R else B);B5+=k(B7,n,g,l,m,AZ)*k(B8,n,g,l,m,ALPHA_G);B6+=k(B7,n,g,l,m,L.ALPHA_F_RAW)*k(B8,n,g,l,m,L.ALPHA_G_RAW)
		b.append(B5/(D(z)*B4));f.append(B6/(D(z)*B4))
	AQ=G(b)/D(b);Bp=G((A-AQ)**2 for A in b)/E(1,D(b)-1);Bt=Bp/(AQ*AQ);AR=G(f)/D(f);Bq=G((A-AR)**2 for A in f)/E(1,D(f)-1);Bu=Bq/(AR*AR);A2=a(b);B9=a(f);Br=G(A/(A+.5*(AJ[h]if B[0]==1 else AM[h]))for B in Z);Bs=Af and e and Av and D(Z)==100 and AJ[AU]==0 and AM[AU]==0 and E(AG[u],AI[u],AK[u],AL[u])<=1.5 and D(b)==24 and K(b)>=1.5 and K(f)>=1.5;A3=o.get('surv_100',[]);A4=[A3[A]for(A,B)in d(Z)if B[2]==0]if A3 else[];A5=[A3[A]for(A,B)in d(Z)if B[2]==1]if A3 else[];return Q(ok=Bs,tower_u5_p27631_r27481_deg8_frec_verified=Af,monic_m1_deg8_h5w_surv_ctrl_mean=I(G(A4)/E(1,D(A4)),2),monic_m1_deg8_h5w_surv_d1_mean=I(G(A5)/E(1,D(A5)),2),monic_m1_deg8_h5w_surv_d1_over_ctrl=I(G(A5)/E(1,D(A5))/E(1e-09,G(A4)/E(1,D(A4))),4),all_100_above_fb_1024=Av,live_6_deg8_ideals_and_2hop_d2_exact=e,nb_r=AY,nb_alpha=BJ,b_fb=i,deg8_f_ctrl=AG,deg8_f_d1_k1=AI,deg8_f_all=AJ,deg2_g_ctrl=AK,deg2_g_d1_k1=AL,deg2_g_all=AM,deg8_exp_p0_sum=I(Br,2),deg8_direct_oe_p0=B,f_d1_over_ctrl=I(AI[h]/AG[h],4),g_d1_over_ctrl=I(AL[h]/AK[h],4),prod_24_lattices_n=D(b),prod_mu_cons_over_mod_min=I(A2[0],2),prod_mu_cons_over_mod_p10=I(A2[2],2),prod_mu_cons_over_mod_p25=I(A2[6],2),prod_mu_cons_over_mod_med=I(A2[12],2),prod_mu_true_over_mod_min=I(B9[0],1),prod_mu_true_over_mod_med=I(B9[12],1))
def verify_v40_descent(M,segs):return L.verify_v43_descent(__import__(__name__),M,segs)
def descbk_swap(s):global SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;B=Q(SIEVE_HIT=SIEVE_HIT,SCAN=SCAN,ZERO=ZERO,PAIR_SETUP=PAIR_SETUP,IDEAL=IDEAL,FIX_LLL=FIX_LLL,OMEGA_BITS=OMEGA_BITS);A=s if isinstance(s,Q)else{A:(DESCBK_TYPED if A in s else DESCBK_NEW)[A]for A in DESCBK_TYPED};SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS=A[Ak],A['SCAN'],A['ZERO'],A[Aj],A['IDEAL'],A[Ai],A[Ah];return B
def verify_descbk_constants(M,path,bare):import boot_dp as A;return A.verify_descbk_constants(M,path,bare)
def verify_cells_theta(desc_data,rmax=117):import boot_dp as A;return A.verify_cells_theta(desc_data,rmax)
def verify_boot_gate_knapsack(desc,desc_data):
	A=desc_data;import fd_bounds as B
	def C(LB,Aj):
		if BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES:return M((LB+A*Aj,B)for(A,B)in BOOT_SG_GATES)
		B=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>A['ea'][0]and BOOT_KM1<BOOT_KM and BOOT_TAU15>BOOT_TAU2;return((LB+BOOT_KM1*Aj,BOOT_TAU15),(LB+BOOT_KM*Aj,BOOT_TAU2))if B else((LB+BOOT_KM*Aj,BOOT_TAU2),)if BOOT_2GATE_ON else()
	return B.verify_boot_gate_knapsack_sg(desc,A,C)
def verify_h5_fb_ideal_blinding():import boot_dp as A;return A.verify_h5_fb_ideal_blinding()
