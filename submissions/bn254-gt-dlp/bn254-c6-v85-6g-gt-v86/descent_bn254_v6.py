y=zip
o=sorted
k=map
A5=1.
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
Ai='FIX_LLL'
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
BA=2.
BOOT_2GATE_ON=O
BOOT_3GATE_ON=O
BOOT_KM1=23
BOOT_TAU15=1075.
BOOT_KM=60
BOOT_TAU2=62e1
BOOT_SG_ON=O
BOOT_SG_GATES=(12,1278.),(18,1201.),(30,1058.),(43,854.75),(59,615.75)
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
DESCBK_NEW=Q(SIEVE_HIT=6.39,SCAN=13/64,ZERO=10/256,PAIR_SETUP=118e5,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20)
if p:SIEVE_HIT=DESCBK_NEW[Ak]
if r:SCAN=DESCBK_NEW['SCAN'];ZERO=DESCBK_NEW['ZERO']
if AN:PAIR_SETUP=DESCBK_NEW[Aj]
if s:IDEAL=DESCBK_NEW['IDEAL']
if v:FIX_LLL=DESCBK_NEW[Ai]
if w:OMEGA_BITS=DESCBK_NEW[Ah]
ER=4
ES=328,380
Cz=O
CT_CUT=54.4
BOT_R=72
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
	E=N(A6);K=0;L=6.*D+6.*X;T=3.*D+X;U=4.*D;O=A,d,G,D,h,W;B=Au.get(O)
	if B is H:Y=D+4.*W;B=M((E,F,H,I,J,B,K,L,1.15*(C+B*(3.*C+4.*M+A*Y)))for(E,F,H,I,J,A,B,K,L)in BC(A,d)for C in(AP(A,G,D,h,W),)for M in(Aq(A,G,D,h,W),));Au[O]=B
	for(Z,P,I,C,J,e,a,b,c)in B:
		Q=1.15*(P*L+I*C*T)+(C+2*J*F)*V;R=1.15*(P*L+(I+C)*U)+a*n+2.*J*F*V+c+(C+3.*F*I)*D+(1+(2*b+1+2*J)*F)*V;S=R if R<Q else Q
		if S<E:E=S;K=Z
	return E,K
Av={}
AA={}
def C_(fbits,nbits,success,rt):
	F=I(N(fbits),6),P(ceil(nbits)),N(success),OMEGA_BITS;Z=_ECM_BEST_C.get(F)
	if Z is not H:return Z
	G=I(F[0]+Ay,4);K=F[1];k=32*ceil((2*K+20)/64.)-10;a,c,l,m,d=B9(K,A8,b);n=E(b,ceil(K/64.));o=mul_L(n);L=K//OMEGA_BITS;Al[F]=L;p=(2.*Az*(K+L)+8./3.*L*K)*o;M=2*L*A_+p;e=12.*d+12.*L;f=log1p(-F[2]);S=H;C=N(A6);V=id(rt)
	for A in B4:
		q=B3(A);O=1.1*ceil(1.5*A)*(11.*a+1e1*e)+q*c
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
				r,s=BD(A,R,k,a,c,l,m,d,L,e);D=Y*(O+r)+M
				if D<C:C=D;S=D,A,R,s,U
	_ECM_BEST_C[F]=S;return S
def D0(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=H,tau2=H,b_mid1=H,tau15=H):import fd_bounds as A;return A.boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid,tau2,b_mid1,tau15)
def BM(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B):
	BS='ecm';A9=_b3;C7=pbits_fn;BT=rho_fn;AN=desc_data;J=59.;Ec=6;U={P(A):B for(A,B)in AN[As].items()};C8=AN['omitted_law'];DH=AN['base_prim_c6'];Ed=AN[AH];DI=M(AN[BH]);Ee=M(AN['ea']);h=getattr(BT,'__globals__',{}).get('rho_tab_1024',lambda:[BT(A*T)for A in C(32770)])()
	def Ef(u):
		if u<=A:return A
		C=ceil(u/T);return h[C]if C<D(h)else B
	def Eg(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(h):return A/factorial(floor(u))
		return h[B]
	def Fk(rem,base):C=ceil(rem/(base*T));return A if C<=0 else h[C]if C<D(h)else B
	def DJ(u,t):A=BT(u);return BT(u-t)/A if A>B else B
	def AA(fbits,nbits,success=.999):return C_(fbits,nbits,success,h)[0]
	def A0(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return AA(A,nbits,success)if A>lo_bits+1e-09 else B
	@V
	def Eh(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=C7(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,I=H,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is H or L<B:B,I=L,J
		return B+DB(D)+12.*Bv(D)[0],I
	def A_(fbits,nbits,Ns):B=E(Ns,A);C,D=Eh(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def Ei(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V
	def DK(n,base,iA,mesh,kmax=Cs):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@V
	def Ej(m,base,n,iA,mesh,alpha,kmax=Cs):
		H=kmax;E=base;W,I=DK(n,E,iA,mesh,H);Q=[[B,B]for A in C(H+1)];X=D(h)
		for((F,G),J)in W.items():
			L=F+G;R=K(D(J)-1,P(floor((m-L*I-L*E)/I)))if I>0 else D(J)-1
			if R<0:continue
			Y=(m-L*E+alpha)/(E*T);Z=I/(E*T);S=B
			for N in C(R+1):
				if J[N]:O=ceil(Y-N*Z);S+=J[N]*(A if O<=0 else h[O]if O<X else B)
			Q[F][G]=S
		U=[[B,B]for A in C(H+1)]
		for G in C(2):
			V=B
			for F in C(H+1):V+=Q[F][G];U[F][G]=V
		return M(M(A)for A in U)
	def B0(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return Ef((m+C)/A)
		D=Ej(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	@V
	def Ek(m,base,n,iA,kA,kB,mesh,alpha):
		J=alpha;C=base;m=floor(m)
		if n<=C:return Eg((m+J)/C)
		R,E=DK(n,C,iA,mesh,kA);L=B;S=D(h);M=A/(C*T);U=E*M
		for((N,O),G)in R.items():
			if N>kA or O and not kB:continue
			Q=N+O;H=m-Q*C
			if H<0:continue
			V=K(D(G)-1,P(H/E))if E>0 else D(G)-1;W=(H-Q*E+J)*M
			for(X,I)in d(G[:V+1]):
				if I:F=W-X*U;L+=I if F<=1024. else I*(h[P(F)]if P(F)+1<S else A/factorial(P(F*T)))
		return K(L,A)
	def AB(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(floor(m),base,T,512))
	El=E(B,C8[Y][3]+C8[R][3]-A);Ad=El*DH
	def BU(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(floor((slack-A-m/128.)*ER));F,H,I,K=C8[side];C=lambda xg:Ek(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-ES[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(B0(m,jb,n,iA,kA,kB,c,B)*F)
	def Em(nf,ng,n,iA,kA,kB,slack):C=slack;D=BU(Y,ceil(nf),n,iA,kA,kB,AZ,C);F=BU(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*Ad
	@V
	def i(u4,u_main,bskip=B,a0=300,a1=590):
		H=bskip;L=u4/4.;F=B
		for D in C(a0,a1):
			I=D/1e1;E=I+.1;M=2.**(log2_rels-E)*Ec*DJ(u_main,E/J);G=A if G_HI_ONE_ON and D>=544 else exp(-M*(A-(peel_h if D>=544 else .4)))
			if H>B and D>=P(F(10*CT_CUT)):G=K(A,G+H)
			F+=DJ(L,E/J)*log(E/I)*G
		return F
	B1,AC=nf_main/J,ng_main/J
	def En(nf,ng):return(i(ceil(4.*nf/J),B1,B)if nf else B)+(i(ceil(4.*ng/J),AC,A9)if ng else B)
	Eo=2.*2.**DA(J);DL=E(A[1]for A in QBINS);DM=E(A[2]for A in QBINS);BV={};C9={};CA={};Ae={};CB=CT_CUT;AD=P(I(10*CB));BW,BX,Ep,B2,BY,DN,BZ={},{},{},{},{},{},{}
	for(Fl,(O,Ba,l))in((1,(CB,J,BOT_R)),):
		Eq=2.*2.**DA(O);Fm=2.*log(O/8.);DO=log2(U[l]);Bb=(Ba+DO)/12.;DP=(O+DO)/12.
		for f in(Y,R):
			B3=CC=DQ=B
			for((CD,Er,Es),(Et,Eu))in X(QBINS,QBINS_LO):B3+=CD*B0(DF*Bb+Er-(O if f==Y else B),O,O,0,0,0,c,AZ)*B0(12.*Bb+LOG2U6+Es-(O if f==R else B),O,O,0,0,0,c,ALPHA_G);DR=DF*DP+Et-(Ba if f==Y else B);DS=12.*DP+LOG2U6+Eu-(Ba if f==R else B);CC+=DAG_SURV_X*CD*AB(DR,O,A3)*AB(DS,O,A3);DQ+=DAG_SURV_X*CD*AB(DR,O,0)*AB(DS,O,0)
			Af=DF*Bb+DL-(O if f==Y else B);Ag=12.*Bb+LOG2U6+DM-(O if f==R else B);Ah=U[l]*B3*C6*(A-(A-t)*((Af+Ag)/2e1))*E(B,A-i(ceil(4.*Af/J),B1,B,300,AD)-i(ceil(4.*Ag/J),AC,A9,300,AD));DT=AA(O,Af,t);DU=AA(O,Ag,t);DV=NORMS+TDIV+DT+DU+2.*A0(O,O,A3,t)+IDEAL;DW=U[l]*(2.*log(O/8.)*SIEVE_HIT+SCAN+ZERO+(4.375+13.7/(.709*sqrt(l))if BOUND_CELL_Q2_ON else Cy))+Eq*PAIR_SETUP
			if U[l]*DV<DW+U[l]*(CC+B3)*DV:CE=BS;Ah*=Ad;Bc=U[l]
			else:CE='sieve';Ah*=E(B,A-BU(Y,ceil(Af),O,0,0,0,AZ,A3,O)-BU(R,ceil(Ag),O,0,0,0,ALPHA_G,A3,O))*Ad;Bc=U[l]*(CC+B3)
			DX=NORMS+TDIV+A_(O,Af,Bc)+A_(O,Ag,Bc)+IDEAL;DY=2.*BL*(ceil(E(Af,Ag)/64.)*5.+1e1)+2.*A0(O,O,0,t)+DT+DU;DZ=K(U[l],U[l]*(DQ+B3));Da=(BK+U[l]*DX+DZ*DY if CE==BS else BK+DW+Bc*DX+DZ*DY)+2**40;CF=E(C5,(A+BJ*Ah/AY)**-AY)if Ah>B else A;BW[f]=B2[f]=CF;BX[f]=BY[f]=Da;Ep[f]=DN[f]=Ah;BZ[f]=A;Ae[(O,Ba),f]=Q(how=CE,R=l,mu=Ah,p0=CF,phi_dag=CF,c_det=A,W_log2=log2(Da/AI))
	def Ai(s,lim):return E([C for((A,B),C)in BV.items()if B==s and A[0]<lim-1e-09]+[B])
	def Aj(s,lim):return E([C for((A,B),C)in C9.items()if B==s and A[0]<lim-1e-09]+[B])
	def Ak(s,lim):return E([C for((A,B),C)in CA.items()if B==s and A[0]<lim-1e-09]+[B])
	for(A1,Bd,u,B4,B5,m,n,o,_)in Ed:
		assert B4<=A1 and(B4<A1 or m==0 and n==0),f"non-decreasing DAG edge at ({A1},{u})";g=N(B4);Db=log2(U[o]);Be=(Bd+Db)/12.;Dc=(A1+Db)/12.;Ev=(g-J)/c if g>J else B;A2=J+B5*Ev if g>J else J;CG=m*A2+n*g+A3;CH=ceil(m*(F(P(J))+(F(B5*(B4-P(J)),c)if g>J else 0))+n*B4);AE=Al=Dd=B
		for((CI,Ew,Ex),(Ey,Ez))in X(QBINS,QBINS_LO):E_=DF*Be+Ew-(A1 if u==Y else B);F0=12.*Be+LOG2U6+Ex-(A1 if u==R else B);AE+=CI*B0(E_,J,g,B5,m,n,c,AZ)*B0(F0,J,g,B5,m,n,c,ALPHA_G);De=DF*Dc+Ey-(Bd if u==Y else B);Df=12.*Dc+LOG2U6+Ez-(Bd if u==R else B);Al+=DAG_SURV_X*CI*AB(De,J,CG)*AB(Df,J,CG);Dd+=DAG_SURV_X*CI*AB(De,J,CH)*AB(Df,J,CH)
		AF=DF*Be+DL-(A1 if u==Y else B);AG=12.*Be+LOG2U6+DM-(A1 if u==R else B);F1=A-(A-t)*((AF+AG)/2e1+2.*(m+n));F2=i(ceil(4.*AF/J),B1,B,300,AD)+i(ceil(4.*AG/J),AC,A9,300,AD);CJ=i(ceil(4.*AF/J),B1,B,AD,570);CK=i(ceil(4.*AG/J),AC,A9,AD,570);CL=i(ceil(4.*AF/J),B1,B,570,590);CM=i(ceil(4.*AG/J),AC,A9,570,590);B6=U[o]*AE*C6*F1*E(B,A-F2);Dg=AA(J,AF,t);Dh=AA(J,AG,t);Di=NORMS+TDIV+Dg+Dh+2.*(A0(J,A2,CG,t)+(m+n)*PRIME)+IDEAL;Dj=U[o]*(2.*log(J/8.)*SIEVE_HIT+SCAN+ZERO+(4.375+13.7/(.709*sqrt(o))if BOUND_CELL_Q2_ON else Cy))+Eo*PAIR_SETUP
		if U[o]*Di<Dj+U[o]*(Al+AE)*Di:CN=BS;B6*=Ad;Bf=U[o]
		else:CN='sieve';B6*=Em(AF,AG,g,B5,m,n,A3);Bf=U[o]*(Al+AE)
		Dk=NORMS+TDIV+A_(J,AF,Bf)+A_(J,AG,Bf)+IDEAL;F3=2.*BL*(ceil(E(AF,AG)/64.)*5.+1e1);Dl=F3+2.*(A0(J,A2,CH,t)+(m+n)*PRIME)+Dg+Dh;Dm=K(U[o],U[o]*(Dd+AE));F4=(BK+U[o]*Dk+Dm*Dl if CN==BS else BK+Dj+Bf*Dk+Dm*Dl)+2**40;Dn=E(C5,(A+BJ*B6/AY)**-AY)if B6>B else A;F5=m*(Aj(Y,A2)+Aj(R,A2))+n*(Aj(Y,g)+Aj(R,g))+CJ*BW[Y]+CK*BW[R]+CL*B2[Y]+CM*B2[R];Do=Dn+F5;Dp=F4+m*(Ai(Y,A2)+Ai(R,A2))+n*(Ai(Y,g)+Ai(R,g))+CJ*BX[Y]+CK*BX[R]+CL*BY[Y]+CM*BY[R];Dq=A+m*(Ak(Y,A2)+Ak(R,A2))+n*(Ak(Y,g)+Ak(R,g))+CJ+CK+CL*BZ[Y]+CM*BZ[R];Bg=A1,Bd;BV[Bg,u]=Dp;C9[Bg,u]=Do;CA[Bg,u]=Dq;Ae[Bg,u]=Q(how=CN,R=o,mu=B6,p0=Dn,phi_dag=Do,c_det=Dq,W_log2=log2(Dp/AI))
	A4,CO,p,Fn=DI;AO,b=Ee;AP=(A4-J)/c;x=J+CO*AP;Z=J+AO*AP;import fd_bounds as AQ
	@V
	def F6(base,n,iA,kA,mesh,kx_i,tau_i,km_i=0,tau2_i=j,km1_i=0,tau15_i=j):A=km1_i;B=tau2_i;C=tau_i;return AQ.df_3g(base,n,iA,kA,mesh,kx_i,C,A,tau15_i,km_i,B,_conv)if A else AQ.df_2g(base,n,iA,kA,mesh,kx_i,C,km_i,B,_conv)
	B7=BOOT_KM if BOOT_2GATE_ON else 0;B8=BOOT_TAU2 if BOOT_2GATE_ON else B;B9=J+B7*AP if B7 else x;v=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>AO and BOOT_KM1<B7 and BOOT_TAU15>B8;CP=BOOT_KM1 if v else 0;Bh=BOOT_TAU15 if v else B;Bi=J+CP*AP if v else B9;e=BOOT_SG_ON and BOOT_2GATE_ON and BOOT_3GATE_ON and bool(BOOT_SG_GATES);Am=[(AO,N(b))]+[(P(A),N(B))for(A,B)in BOOT_SG_GATES]if e else[];F7=AQ.df_sg(J,N(A4),CO,p,c,Am)if e else H
	@V
	def AR(m):
		W,E=F7 if e else F6(J,N(A4),CO,p,c,AO,b,B7,B8,CP,Bh);O=B;P,I,M,X,Y=D(h),J*T,ceil,S.sumprod,h.__getitem__;Z,a,d,Q=AJ.sub,AJ.mul,AJ.truediv,At.repeat
		for(R,U)in W.items():
			L=K(D(U)-1,floor((m-R*E-R*J)/E))+1
			if L<=0:continue
			F=m-R*J+ALPHA_G;A=K(L,0 if F<=j else M(F/E))
			while A>0 and(F-(A-1)*E)/I<=j:A-=1
			while A<L and(F-A*E)/I>j:A+=1
			if A<L:O+=G(U[A:L])
			if A>0:
				V=(P-1)*I;H=0 if F<=V else K(A,floor((F-V)/E))
				while H>0 and M((F-(H-1)*E)/I)<P:H-=1
				while H<A and M((F-H*E)/I)>=P:H+=1
				if H<A:O+=X(k(Y,k(M,k(d,k(Z,Q(F),k(a,C(H,A),Q(E))),Q(I)))),U[H:A])
		return O
	y=AN[Cr];w=Cv+LOG2U6;A5=ceil(y['ng_hi'])
	@V
	def CQ(m):return D1*(A-.001*(m/2e1+2.*(p+1)))*C6*Ad*.5*E(B,A-i(ceil(4.*m/J),AC,A9,300,AD))
	@V
	def AK(m):return K(A,D2*BI(m-C4,Z,b,512))
	F8=AQ.joint_u2(J,AP,c,AO,B7,b,Z,_conv)if BOOT_2GATE_ON and not e else[(0,A)];F9=AQ.joint_u2(J,AP,c,AO,CP,b,Z,_conv)if v and not e else[(0,A)];Dr=AX.lru_cache(H)(lambda m_,t_:BI(m_,Z,t_,512))
	@V
	def BB(m):return K(AK(m),D2*G(B*Dr(m-K(b,A+8)-C4,K(b-A,Bh))for(A,B)in F9))if v else B
	@V
	def BC(m):return K(BB(m)if v else AK(m),D2*G(B*Dr(m-K(b,A+8)-C4,K(b-A,B8))for(A,B)in F8))if BOOT_2GATE_ON else B
	import model_bn254_v6 as FA;Bj=Bv(1975)[0];FB=(1<<31)*Bj;Ds=lambda da,db:FA.ntt3_F(63*(da+db+1))+(da+db+1)*4.*Bj;FC=G((1<<31-A)*6.*Ds(1<<A,1<<A)for A in C(32));FD=G((1<<32-A)*G(2.*Ds(2<<A,2<<A)for A in C(A))for A in C(1,32));Bk=FB+FC+FD+(1<<32)*(1224500+2.*Bj)+61.*(1<<32)*Bj+1975.*IDEAL;BD=N(1<<59);assert Bk<BD and log2(Bk)<=58.324;An=64;Dt=10611996;AS=Dt;Du=0
	for Dv in C(2,An+1):
		while AS%Dv==0:AS//=Dv
	for z in C(1,An):
		CR=1
		for CS in C(1,An+1):CR=CR*(z*An+CS)%Dt
		if S.gcd(AS,CR%AS)>1:
			Du+=1
			for Dw in C(z*An+1,(z+1)*An+1):
				while AS%Dw==0:AS//=Dw
	assert AS==1 and Du==2;A6=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def FE(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=A6(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=A6(B,G,n)[:A]
		return B[:d]
	def Bl(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=FE(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=A6(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=A6(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	Ao=13199;CT=[1]
	for CS in C(1,9):CT=A6(CT,[CS,1],Ao)
	AT=[[[-A*8%Ao,1]for A in C(8)]]
	while D(AT[-1])>1:AT.append([A6(AT[-1][2*A],AT[-1][2*A+1],Ao)for A in C(0,D(AT[-1])//2)])
	CU=[Bl(CT,AT[-1][0],Ao)]
	for Dx in reversed(AT[:-1]):CU=[Bl(CU[A//2],Dx[A],Ao)for A in C(D(Dx))]
	assert[A[0]for A in CU]==[S.prod(A*8+B for B in C(1,9))%Ao for A in C(8)];CV=A_(Z,A5,2.**Cu)
	if e:Bm,Bn,BE,Ap=AQ.sg_setup(J,AP,c,AO,b,Z,x,A5,p,PRIME,AA,A0,BI,D2,C4,_conv,Am);CW,CX,CY=Ap[0],Ap[1],Ap[-1]
	else:CW=AA(Z,A5,.999)+A0(Z,Bi,b,.999)+(p+1)*PRIME if BOOT_2GATE_ON else AA(Z,A5,.999)+A0(Z,x,b,.999)+(p+1)*PRIME+BD;CX=A0(Bi,B9,Bh,.999)if v else B;CY=A0(B9,x,B8,.999)if BOOT_2GATE_ON else B
	CZ=FIX_LLL+EN+144.*(NORMS+EO)+EQ;r=[];Aq=[];AU=[];Ca=[];Ar=[];Cb=[];Cc=[];Cd=[[]for A in Am];Ce=[];Cf=K(CQ(A)for A in C(1,A5+1))
	for AL in y[AV]:
		Bo=[AR(ceil(w+A/1e2+.005))for A in AL[3]];Cg=G(Bo);Al=G(AK(floor(w+A/1e2-.005))for A in AL[3]);r.append(Cg);Ca.append((Cg*Cg-G(A*A for A in Bo))/2.);Ar.append(Al);AU.append(D(Bo))
		if e:
			Bp=[G(A(floor(w+B/1e2-.005))for B in AL[3])for A in BE]
			for(FF,FG)in d(Bp):Cd[FF].append(FG)
			Cb.append(Bp[1]);Cc.append(Bp[-1]);Ch=G(A*B for(A,B)in X(Bp,Ap))
		else:Dy=G(BB(floor(w+A/1e2-.005))for A in AL[3]);Dz=G(BC(floor(w+A/1e2-.005))for A in AL[3]);Cb.append(Dy);Cc.append(Dz);Ch=Al*CW+Dy*CX+Dz*CY
		Ce.append(Ch);Aq.append(CZ+D(Bo)*(CV+IDEAL+Cx)+Ch)
	L=D(r);AM=G(r)/L;A7=G(Aq)/L;Bq=G(Ca)/L;D_=G(AU)/L;Br=sqrt(G((A-AM)**2 for A in r)/(L-1));Bs=sqrt(G((A-A7)**2 for A in Aq)/(L-1));E0=Br/sqrt(L);E1=Bs/sqrt(L);FH=G(((A-AM)/Br)**3 for A in r)/L;FI=G(((A-AM)/Br)**4 for A in r)/L;FJ=G(((A-A7)/Bs)**3 for A in Aq)/L;FK=G(((A-A7)/Bs)**4 for A in Aq)/L;Bt=AM-3.*E0;FL=A7+3.*E1;E2=D_-3.*sqrt(G((A-D_)**2 for A in AU)/(L-1)/L);E3=sqrt(G((A-Bq)**2 for A in Ca)/(L-1)/L);E4=2.**Cw*(Bq+3.*E3)/(Bt/BA);s=[ceil(w+B/1e2+.005)for A in y[AV]for B in A[3]];E5=[(log2(AR(A))-log2(AR(A+8)))/8. for A in C(K(s)-80,E(s)+1,8)];E6=K(E5);E7=E(E5);Bu=Ci=H
	for BF in(E6,E7):
		BG=A
		for BN in y[C0]:BG*=(A-A/BN)/(A-BN**(BF-A))
		E8=[G(AR(ceil(w+A/1e2+.005))*2.**(BF*(B/1e2+ALPHA_G))for(A,B)in X(A[3],A[5]))/BG for A in y[AV]];Cj=G(E8)/G(r);E9=sqrt(G((A-Cj*B)**2 for(A,B)in X(E8,r))/(L-1)/L)/AM
		if Bu is H or Cj-3.*E9<Bu-3.*Ci:Bu,Ci=Cj,E9
	FM=W(AK(A)>=AK(A+1)for A in C(K(s)-2,E(s)+1))and W(AR(A)>=AR(A+1)for A in C(K(s),E(s)+1));Au=AX.lru_cache(H)(lambda m:BI(m,Z,b,512));EA=[floor(w+B/1e2-.005)for A in y[AV]for B in A[3]];Ck=[(log2(Au(A))-log2(Au(A+8)))/8. for A in C(K(EA)-90,E(EA)+1,8)];EB=K(Ck);Bw=B
	for BF in(K(Ck),E(Ck)):
		BG=A
		for BN in y[C0]:BG*=(A-A/BN)/(A-BN**(BF-A))
		EC=[G(AK(floor(w+A/1e2-.005))*2.**(BF*B/1e2)for(A,B)in X(A[3],A[5]))/BG for A in y[AV]];ED=G(EC)/G(Ar);FN=sqrt(G((A-ED*B)**2 for(A,B)in X(EC,Ar))/(L-1)/L)/(G(Ar)/L);Bw=E(Bw,ED+3.*FN)
	FO=2.**(A+1e1*EB)/Bw;Av=[B]*161;Av[0]=A;Cl={}
	for BO in y[C0]:
		if BO<=256:
			BP=[B]*161;Cm=A;EE=A/BO;FP=A-EE;z=0;FQ=log2(BO)
			while Cm>1e-13:
				Aa=P(I(z*FQ))
				if Aa>160:break
				Bl=FP*Cm
				for BQ in C(161-Aa):BP[BQ+Aa]+=Av[BQ]*Bl
				Cm*=EE;z+=1
			Av=BP
		else:Bx=P(I(log2(BO)));Cl[Bx]=Cl.get(Bx,B)+A/BO
	for(Bx,EF)in a(Cl.items()):
		BP=[B]*161;Cn=exp(-EF);z=0
		while Cn>1e-14:
			Aa=z*Bx
			if Aa>160:break
			for BQ in C(161-Aa):BP[BQ+Aa]+=Av[BQ]*Cn
			z+=1;Cn*=EF/z
		Av=BP
	D3={}
	for(FR,AE)in d(Av):
		if AE>1e-08:EG=FR+1&~1;D3[EG]=D3.get(EG,B)+AE
	EH=AW(D3.items());D4=AX.lru_cache(H)(lambda m:AR(m-ALPHA_G));FS=AX.lru_cache(H)(lambda m:G(B*D4(m-A)for(A,B)in EH));FT=AX.lru_cache(H)(lambda m:G(B*Au(m-A)for(A,B)in EH));D5=[];D6=[];By=[]
	for AL in y[AV]:
		EI=EJ=A6=B
		for(EK,FU)in X(AL[3],AL[5]):D7=ceil(w+EK/1e2+.005);Bz=floor(w+EK/1e2-.005);EL=P(I(FU/1e2))+1&~1;EI+=D4(D7-EL)*(D4(D7)/FS(D7));EJ+=Au(Bz-EL)*(Au(Bz)/FT(Bz));A6+=Au(Bz)
		D5.append(EI);D6.append(EJ);By.append(A6)
	EM=G(D5)/G(r);FV=sqrt(G((A-EM*B)**2 for(A,B)in X(D5,r))/(L-1)/L)/(G(r)/L);ET=G(D6)/G(By);FW=sqrt(G((A-ET*B)**2 for(A,B)in X(D6,By))/(L-1)/L)/(G(By)/L);EU=[CZ+A*(CV+IDEAL+Cx)+4.*B for(A,B)in X(AU,Ce)];EV=G(EU)/L;EW=EV+3.*sqrt(G((A-EV)**2 for A in EU)/(L-1)/L);Aw=Cf*(Bt/BA)*(A-E4);Fo=Bt;FX=En(B,A5);Fp=G(Ar)/G(AU);Ax=FL;BR=(2.**Cu+144.)/E2*Ax;B_=2.*Ei(Z)+EP;C1=p*Ai(R,x)+Ai(R,N(A4));Ay=p*Aj(R,x)+Aj(R,N(A4));C2=p*Ak(R,x)+Ak(R,N(A4));Az=a(A[0]for A in BV if A[1]==R);C3=Q(on=q(Cz),rows=Az,w_vals=[BV[A,R]for A in Az],phi_vals=[C9[A,R]for A in Az],c_vals=[CA[A,R]for A in Az],params=Q(LB=J,x_ea=Z,nA=x,nB=N(A4),kA=p,tau=b));Ab,Ac,D8=C1,Ay,C2
	if Cz:EX,EY,EZ=[AQ.boot_gate_knapsack_sg(Az,C3[A],J,x,N(A4),p,Bm,Bn)for A in(Cq,Cp,Co)]if e else[D0(Az,C3[A],J,Z,x,N(A4),p,b,B9 if BOOT_2GATE_ON else H,BOOT_TAU2 if BOOT_2GATE_ON else H,Bi if v else H,BOOT_TAU15 if v else H)for A in(Cq,Cp,Co)];Ab=K(BM(EX[0]),C1);Ac=K(BM(EY[0]),Ay);D8=K(BM(EZ[0]),C2);C3.update(w_cfg=EX[1],phi_cfg=EY[1],c_cfg=EZ[1])
	Ea=W(BE[A](B)>=BE[A](B+1)and BE[A](B)<=BE[A-1](B)for A in C(1,D(Am))for B in C(K(s)-2,E(s)+1))if e else W(BC(A)>=BC(A+1)and BC(A)<=AK(A)and(not v or BB(A)>=BB(A+1)and BC(A)<=BB(A)<=AK(A))for A in C(K(s)-2,E(s)+1));FY=[Q(gate=A+1,k=Am[A][0],b_bits=I(Bm[A],4),tau=Bn[A],surv_per_lattice=G(Cd[A])/L,ecm_ir=Ap[A],stage_ir_per_lattice=G(Cd[A])/L*Ap[A])for A in C(D(Am))]if e else[];D9=i(ceil(4.*A5/J),AC,A9,AD,570);DC=i(ceil(4.*A5/J),AC,A9,570,590);DD=D9*BX[R]+DC*BY[R];DE=D9*BW[R]+DC*B2[R];DG=D9+DC*BZ[R];Ab+=DD;C1+=DD;Ac+=DE;Ay+=DE;D8+=DG;C2+=DG;A8=A/(A-Ac)if Ac<A else H;FZ=A/(A-Ay)if Ay<A else H;Fa=A8/Aw;Fb=Ax/Aw+BR+Ab+(BD if BOOT_2GATE_ON else B);Fc=B_+A8*Fb;Eb=2.*Fc/AI;Fd=Cf*(Bt/4.-2.**Cw*(Bq+3.*E3));Fe=log2(2.*(B_+A8*(Ax/Fd+BR+Ab))/AI);Ff=log2(2.*(B_+A8*(EW/Aw+BR*EW/Ax+Ab))/AI);Fg=log2(Eb);Fh=Eb/2.**Ct;Fi=log2(2.*A8*Ab/AI);Fj=log2(2.*(B_+A8*(Ax/Aw+BR))/AI);return Q(ok=Ac<=.6 and A8 is not H and A8<5. and Bk<BD,mode='pure_k1_boole_wald_iid_dp_boot',nodes=D(Ae),lb=J,nb_r=AY,nb_alpha=BJ,p0_floor=C5,base_prim=DH,counted_frac=Ad,two_log=Fg,desc_cap_log2=Ct,markov_cap_fail=Fh,two_dag=Fi,two_boot_exp=Fj,boot_split_ps_ir_log2=I(log2(Bk),3),boot_split_det_charge_log2=I(log2(BD),3),boot_cfg=AW(DI),boot_dp_lattices=L,boot_dp_mean_k=G(AU)/L,boot_dp_E_mean=AM,boot_dp_E_se=E0,boot_dp_E_cv=I(Br/AM,4),boot_dp_E_min_ratio=I(K(r)/AM,4),boot_dp_E_skew=I(FH,3),boot_dp_E_kurt=I(FI,2),boot_dp_W_mean_log2=log2(A7),boot_dp_W_se_rel=E1/A7,boot_dp_W_cv=I(Bs/A7,4),boot_dp_W_max_ratio=I(E(Aq)/A7,4),boot_dp_W_skew=I(FJ,3),boot_dp_W_kurt=I(FK,2),boot_dp_K_min=K(AU),boot_dp_K_lo=E2,boot_dp_Q_mean=Bq,boot_dp_pair_loss=E4,boot_dp_strip_ir=CV,boot_dp_cst_min=Cf,boot_dp_cst_used_min_max=[K(CQ(A)for A in set(s)),E(CQ(A)for A in set(s))],boot_dp_slope_lo=E6,boot_dp_slope_hi=E7,boot_dp_first_moment_factor=Bu,boot_dp_first_moment_factor_se=Ci,boot_dp_surv_monotone=FM,boot_dp_ecm_ir=CW,boot_dp_fix_ir=CZ,boot_dp_surv_per_lattice=G(Ar)/L,boot_charge=BA,boot_two_log_if_charge4=Fe,boot_two_log_if_survivors_x4=Ff,boot_dp_overshoot_share=BR/(Ax/Aw),boot_dp_ecm_share_of_W=G(Ce)/L/A7,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(v),boot_6gate_on=q(e),boot_6gate_mono=Ea,boot_sg_gates=FY,boot_3gate_b_mid1=Bm[1]if e else Bi,boot_3gate_tau15=Bn[1]if e else Bh,boot_3gate_g15_surv=G(Cb)/L,boot_3gate_g15_ecm_ir=CX,boot_2gate_b_mid=Bm[-1]if e else B9,boot_2gate_tau2=Bn[-1]if e else B8,boot_2gate_g2_surv=G(Cc)/L,boot_2gate_g2_ecm_ir=CY,boot_2gate_mono=Ea,boot_dp_surv_slope_lo=EB,boot_dp_surv_smallprime_factor=Bw,boot_dp_surv_margin=FO,boot_dp_first_moment_exact_nl=I(EM,4),boot_dp_first_moment_exact_nl_se=I(FV,4),boot_dp_surv_exact_nl=I(ET,4),boot_dp_surv_exact_nl_se=I(FW,4),boot_dp_ng_hi=A5,boot_x_ea=I(Z,4),boot_root_retained_bytes_log2=I(log2(C7(0,Z,A)/8.),4),boot_root_bytes_log2=I(log2(8.*C7(0,Z,A)/8.),4),boot_prob=Aw,boot_miss=FX,phi_dag_one=Ac,p_boot_tree=Ac,e_runs_per_log=A8,e_trials_per_log=Fa,c_det_one=D8,w_dag_one=Ab,w_dag_one_wc=C1,phi_dag_one_wc=Ay,e_runs_per_log_wc=FZ,c_det_one_wc=C2,boot_knap=C3,bot_jcut=CB,bot_r=(BOT_R,),bot_mu=DN,bot_p0=B2,bbw=DD,bbp=DE,bbc=DG,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,repeat_prob=B,mu_min=K(A['mu']for A in Ae.values()),p0_max=E(A['p0']for A in Ae.values()),p0_min=K(A['p0']for A in Ae.values()))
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
					if P==1:M[:]=[A-B for(A,B)in y(M,e)];F[:D]=[A-B for(A,B)in y(F[:D],i[:D])]if D else[]
					elif P==-1:M[:]=[A+B for(A,B)in y(M,e)];F[:D]=[A+B for(A,B)in y(F[:D],i[:D])]if D else[]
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
	AH='swap_back_sr_updates';import bisect,json,random;from pathlib import Path;import model_bn254_v6 as D;AI=D.load_data();w=AI[Ag];b=D.build_exact_int_geom(w)[0];A=D.P_BN254;k=U(3,-1,A);AJ=D.load_witnesses();Ay=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];c=0xa8ccdee3ccdbd36d;AM=[D.b62d(A)for A in AJ[BH][0][0].split()];AN=[[A if C==6+B else 0 for C in C(12)]for B in C(6)]
	for L in C(6):AO=[1 if A==L else 0 for A in C(6)];x=[G(AO[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];Az=[3*B%A for B in D._pmul_h(AM,x,A)];A_=[G(Ay[B][A]*Az[A]for A in C(6))*k%A for B in C(6)];AN.append(AO+[B-A if B>A//2 else B for B in A_])
	def y(B_in,sn,sd,lim):G,A=bareiss_lll_12d(B_in,b,sn,sd,O,11,40);H,B=bareiss_lll_12d(G,b,sn,sd,O,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[Af],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=I(log2(2.**A[Ae]+2.**B[Ae]),2));B[AL]=A[AK]and A[AG]and A[AF]==0 and A[AC]and D<=A[Af]and B['two_stage_joint_wc_ir_log2']<lim;return H,B
	a,H=y(AN,c,1,4e1);z=verify_bareiss_910_cert(a,b,c,1)
	for AP in a:
		x=[G(AP[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];B0=[G(AP[6+A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)]
		if D._pmul_h(AM,x,A)!=B0:z=J
	AQ=[[A7(A,B)for(A,B)in A]for A in w['EMB_ZK']];B1=[A7(A,B)for(A,B)in w['EMB_W']];AR=M(M(A.real for A in A)for A in AQ);AS=M(M(A.imag for A in A)for A in AQ);BW=log2(AI[A1][As]['4']);AT=random.Random(seed);d=[factorial(A)for A in C(13)];AU=[]
	for e in C(2):
		for f in C(2):
			for g in C(5):
				if(B2:=16-16*e-9*f-4*g)<0:continue
				for A0 in C(K(B2,12-e-f-g)+1):
					if(AV:=A0+g+f+e)==0:continue
					AU.append((d[12]//(d[12-AV]*d[A0]*d[g]*d[f]*d[e])*(1<<AV),(A0,g,f,e)))
	B3=[];AX=0
	for(B4,m)in AU:AX+=B4;B3.append(AX)
	h=[];A2=AW(a)
	for A3 in C(12):
		for L in C(A3+1,12):A2.append([a[A3][A]+a[L][A]for A in C(12)]);A2.append([a[A3][A]-a[L][A]for A in C(12)])
	for AY in A2:
		AZ,Aa=AY[:6],AY[6:];Ab=E(0,E(E(Z(A)for A in AZ),E(Z(A)for A in Aa),1).bit_length()-40);Ah=N(1<<Ab);Ai=[A/Ah for A in AZ];Aj=[A/Ah for A in Aa];Ak=B
		for L in C(3):Al=A7(S.sumprod(AR[L],Ai),S.sumprod(AS[L],Ai));Am=A7(S.sumprod(AR[L],Aj),S.sumprod(AS[L],Aj));n=D.U_BN254*B1[L]*Al*Al-Am*Am;Ak+=log2(n.real*n.real+n.imag*n.imag)+4.*Ab
		h.append(Ak-Cv-LOG2U6)
	h.sort();H['live_boot0_144_offsets_min_med_max']=[I(h[0],2),I(h[72],2),I(h[-1],2)];H['boot0_exact_match']=z;p={}
	for(B5,B6)in((18,'sq162_g'),(23,'sq213_f')):
		m,B7,B8,B9=AJ[Ad][B5];R,BA,BB=D.b62d(B7),D.b62d(B8),D.b62d(B9);BC=U(3,-1,R);A4=[1]
		for m in C(5):A4.append(A4[-1]*BA%R)
		An=[G(D.ZK_NUM[B][A]*A4[A]for A in C(6))*BC%R for B in C(6)];A5=An+[-BB*A%R for A in An];Ao=U(A5[0],-1,R);BD=[[R if A==0 else 0 for A in C(12)]]+[[-A5[A]*Ao%R-(R if-A5[A]*Ao%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];m,p[B6]=y(BD,1,1,34.)
	X=(1<<220)-1;BE=[AT.randrange(-X//2,X//2)for A in C(11)];BF=[[X if A==0 else 0 for A in C(12)]]+[[BE[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];m,p['sq220_wc']=y(BF,1,1,34.)
	def BG(mat,k):
		B=[[F(mat[A][B])for B in C(k)]for A in C(k)];D=F(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			G=B[A][A];D*=G
			for H in C(A+1,k):
				J=B[H][A]/G
				for I in C(A,k):B[H][I]-=J*B[A][I]
		return D
	import fd_bounds as BI;Ap,T,Y=BI.verify_g6_sylvester_eigs(b);V=[P(BG(b,A))for A in C(1,7)];BJ=V+[V[5]*V[A-7]for A in C(7,13)]
	def A6(d12,ln,lx,q):return G(E(j,G(log2(ln[A])for A in C(A)),log2(d12)-2*(12-A)*log2(q)-G(log2(lx[A])for A in C(12-A)))for A in C(1,12))
	def q(J,ex,xm,b2,lm,st):
		L=st;H=E(A.bit_length()for A in J);g=G(A.bit_length()for A in J[:11]);U=log2(J[11]);h,i,j,k=(H+63)//64,(ceil(1.5*H+9)+63)//64,(H+9+63)//64,(ceil(.5*H+9)+63)//64;I=[N(g)];M=[];V=0
		for(Q,(W,X))in enumerate(L):
			R=log2(N(X)/N(W))
			if Q==0:A=[0]+[A.bit_length()for A in J];F=E(B,.5*(log2(b2)+H-log2(lm)))+8.
			else:l,m=L[Q-1];O=log2(1./(N(l)/N(m)-.25));A=[0]+[K(J[A-1].bit_length(),ceil(A*(12-A)/2.*O+A/12.*U))for A in C(1,13)];F=E(B,.5*(log2(b2)-log2(lm)+11.*O))+8.
			Y=ceil(E(1.,.5*(log2(4.*b2)-log2(lm))+8.));n=(Y+63)//64;Z=(ceil(F)+63)//64;D=[0]+[(A[B]+63)//64 for B in C(1,13)];P=[0]+[(ceil(A[B]+F)+63)//64 for B in C(1,13)];a=lambda u,dd:K(12*u*dd,17*E(1,u-dd+1)*dd+68*E(1,u-dd+1)+8*u+8*dd+60 if dd>=2 else 19*E(1,u-dd+1)+8*u+68);b=109 if ceil(F)<=127 and Y<=127 else 60*Z*n
			def o(j):B=E(A[j-1],A[j],A[j+1]);C=E(ceil(A[j]+F),ceil(A[j+1]+F));return 116 if B<=64 and C<=191 else 207 if B<=128 and C<=191 else 44*E(P[j],P[j+1])*D[j]
			c=E(G(a(P[A],D[A])+b+G(5*Z*D[A]for A in C(1,A))for A in C(1,A+1))for A in C(1,12));p=a(P[1],D[1])+b;q=G(8*D[A]+8 for A in C(1,11));r=E(12*D[B]*D[B]+(11-B)*o(B)+22*D[B]+(35 if E(A[B-1],A[B],A[B+1])<=128 and E(ceil(A[B]+F),ceil(A[B+1]+F))<=191 else 0)for B in C(1,12));d=15*E(D[A]*D[A]for A in C(1,12));S=c+q+r+2*d;V+=10*c+p+11*d+6188*D[12]*D[12];M.append((S,R,S/R))
			if Q<len(L)-1:O=log2(1./(N(W)/N(X)-.25));I.append(E(xm,G(K(J[A-1].bit_length(),A/12.*U+A*(12-A)/2.*O)for A in C(1,12))))
			else:I.append(xm)
		e=[];T=B
		for(S,R,s)in M:T=E(T,s);e.append(T)
		f=ceil(V+G(e[A]*E(B,I[A]-I[A+1])+M[A][0]for A in C(len(L))))+ex;t=G(ceil(E(B,I[A]-I[A+1])/M[A][1])for A in C(len(L)));return f,ceil(log2(f)*1e2)/1e2,H,t,[h,i,j,k]
	A8=E(b[A][A]for A in C(6));Aq=[A**(2*B)*V[B-1]for B in C(1,7)]+[A**12*V[5]*c**(B-6)*V[B-7]for B in C(7,13)];Ar=[X*X*BJ[A-1]for A in C(1,13)];BK=[((1<<59)-1)**2]*12;BL=[1764**A*V[A-1]for A in C(1,7)]+[1764**6*V[5]*1000**(A-6)*V[A-7]for A in C(7,13)];i=S.isqrt(1<<127);At=[i*i*BL[A-1]for A in C(1,13)];Au=(11,40),(9,10);Av=(3,8),(1,2),(5,8),(11,16),(3,4);BM=(3,4),(24,25);A9,AA,BN,BO,BP=q(Aq,0,A6(Aq[11],o(T+[c*A for A in T]),o(Y+[c*A for A in Y],reverse=O),A),ceil(6*A*A*E(Y)+c*A8),N(K(T)),Au);AB,AD,BX,BQ,BR=q(Ar,0,A6(Ar[11],o(T+T),o(Y+Y,reverse=O),X),ceil(X*X*E(Y)+A8),N(K(T)),Au);r,s,BY,BZ,Ba=q(BK,13828,B,((1<<59)-1)**2+1,1.,Av);t,u,Bb,BS,BT=q(At,0,A6(At[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in Y]+[1764*A for A in Y],reverse=O),i),3528*i*i*A8,1e3*K(T),BM);AE=(1<<59)-1;BU=[[AE if A==0 else 0 for A in C(12)]]+[[AT.randrange(-AE//2,AE//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,v=bareiss_lll_12d(BU,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,3,8,Av[1:]);Aw=v[AK]and v[AG]and v[AF]==0 and v[AH]==0;Ax=Ap and BN==H['max_d_bits']and A9<=2.**AA and AA<=35.25 and A9<=FIX_LLL and AB<=2.**AD and AD<=30.23 and AB<2**36 and r<=2.**s and s<=23.5 and r<=PAIR_SETUP and t<=2.**u and u<=28.13 and t<2**28.13 and Aw;BV=Ax and H[AK]and H[AG]and H[AF]==0 and H[AH]==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and z and W(A[AK]and A[AG]and A[AF]==0 and A[AH]==0 and A[AC]and A[AL]and A[Ac]<28. for A in p.values());return Q(ok=BV,zero_float_lll=O,unified_delta='9/10',input_uniform_wc=O,input_uniform_wc_proved=Ax,g6_lambda_min_gt_50k=Ap,univ_boot_wc_ir_int=A9,univ_boot_wc_ir_log2=AA,univ_boot_s_max=BO,univ_boot_limbs=BP,univ_sq220_wc_ir_int=AB,univ_sq220_wc_ir_log2=AD,univ_sq220_s_max=BQ,univ_sq220_limbs=BR,univ_pair_setup_p59_ir_int=r,univ_pair_setup_p59_ir_log2=s,pair_setup_budget_log2=I(log2(PAIR_SETUP),3),pair_setup_p59_proved=r<=PAIR_SETUP and s<=23.5 and Aw,univ_lat_b2_p61_ir_int=t,univ_lat_b2_p61_ir_log2=u,univ_lat_b2_p61_s_max=BS,univ_lat_b2_p61_limbs=BT,lat_b2_p61_proved=t<2**28.13 and u<=28.13,inductive_sr_inv_ok=O,all_step_lam_tracked=O,swap_back_sr_zero_ok=O,boot_p6=H,special_q_live=p)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;X=random.Random(seed);H=(1<<64)-1;b=S.gcd
	def BS(a_int,b_int,N_int,n0p):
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
	def BT(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&H,F>>64&H];I=[E&H,E>>64&H];J=[B&H,B>>64&H];A=[0,0,0]
		for K in C(2):L=G[K]*I[0]+A[0];M=L&H;R=L>>64;N=G[K]*I[1]+A[1]+R;S=N&H;T=A[2]+(N>>64);O=M*n0p&H;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&H;Q=T+(P>>64);A[1]=Q&H;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AV=AW=AX=O
	for e in C(32):
		F=X.getrandbits(318)|1<<318|1;BU=-U(F,-1,1<<64)&H;A8=X.randrange(F);A9=X.randrange(F)
		if BS(A8,A9,F,BU)!=A8*A9*U(1<<320,-1,F)%F:AV=J
		h=(1<<128)-1 if e==0 else(1<<127)+1 if e==1 else X.getrandbits(126)|1<<126|1;BV=-U(h,-1,1<<64)&H;Aq=X.randrange(h);i=X.randrange(h)
		if BT(Aq,i,h,BV)!=Aq*i*U(1<<128,-1,h)%h:AW=J
		f,M=A8|1,A9;AY=0
		while M>0:
			AY+=1
			if M&1==0:M>>=1
			else:
				if f<M:f,M=M,f
				if f==M:break
				f,M=M,f-M>>1
		if f!=b(A8|1,A9)or AY>640 or AY*138.+3e1>lehmer_gcd_ir(320):AX=J
	Ar=279;At=47<=mul_L(2)and Ar<=mul_L(5)and W(22*A*A+32*A+21<=mul_L(A)for A in C(6,101))
	def AA(n):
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
	def AB(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def AC(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def AD(k,X,Z,a24,N):
		E=a24;A,B=X,Z;C,D=AB(X,Z,E,N)
		for F in bin(k)[3:]:
			if F=='1':A,B=AC(A,B,C,D,X,Z,N);C,D=AB(C,D,E,N)
			else:C,D=AC(A,B,C,D,X,Z,N);A,B=AB(A,B,E,N)
		return A,B
	BW=[A for A in C(2,180)if AA(A)];BX=[A**P(log(180)/log(A))for A in BW];AE=30;BY=[A for A in C(1,AE//2)if b(A,AE)==1]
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
	Av=s=u=AZ=Aa=Ab=Aw=v=w=0
	for e in C(8):
		L=X.randrange(1<<16,(1<<17)-1)|1
		while not AA(L):L+=2
		Z=X.randrange(1<<16,(1<<17)-1)|1
		while not AA(Z)or Z==L:Z+=2
		Ac=X.randrange(1<<221,(1<<222)-1)|1
		while not AA(Ac):Ac+=2
		F=L*Z*Ac
		for Ad in C(6,14):
			Av+=1;j=(Ad*Ad-5)%F;AF=4*Ad%F;BZ=(AF-j)%F;Ax=16*j*j*j*AF%F;Ae=b(Ax,F)
			if Ae>1:
				if Ae in(L,Z):
					s+=1;u+=1;Ab+=1
					if Ae==L:v+=1;w+=1
				continue
			y=U(BZ,3,F)*(3*j+AF)*U(Ax,-1,F)%F;k,d=U(j,3,F),U(AF,3,F);l=[d]
			for Ba in BX:k,d=AD(Ba,k,d,y,F);l.append(l[-1]*d%F)
			Bb=l[-1]%L==0;Bc=l[-1]%Z==0;Bd,Be=AB(k,d,y,F);AG={1:(k,d),2:(Bd,Be)}
			for z in C(3,AE//2):Bf,Bg=AG[z-1];Bh,Bi=AG[z-2];AG[z]=AC(Bf,Bg,k,d,Bh,Bi,F)
			Af,Ag=AD(AE,k,d,y,F);AI,AJ=AD(6,Af,Ag,y,F);Ay,Az=AD(5,Af,Ag,y,F);m=1;Ah=[1]
			for e in C(6,55):
				for z in BY:Bj,Bk=AG[z];m=m*(AI*Bk-AJ*Bj)%F
				Ah.append(m);Bl,Bm=AC(AI,AJ,Af,Ag,Ay,Az,F);Ay,Az,AI,AJ=AI,AJ,Bl,Bm
			g=Bb or m%L==0;AK=Bc or m%Z==0
			if not(g or AK):continue
			s+=1
			if g:v+=1
			if g and AK:AZ+=1
			AL=Au(l,F)
			if AL in(L,Z):
				u+=1;Ab+=1
				if g and(AL==L or b(l[-1],F//AL)==L or b(m,F//AL)==L):w+=1
				if g and AK:Aa+=1
			else:
				Ai=Au(Ah,F)
				if Ai in(L,Z):
					u+=1;Aw+=1
					if g and(Ai==L or b(Ah[-1],F//Ai)==L):w+=1
					if g and AK:Aa+=1
	A_=u/N(E(1,s));B0=w/N(E(1,v));import model_bn254_v6 as B1;n=B1.rho_tab_1024();A0=B1.load_data()[A1];V=set();Bn=E(A[1]for A in QBINS);Bo=E(A[2]for A in QBINS);Bp={P(A):B for(A,B)in A0[As].items()}
	for(B2,Bq,B3,Br,Bs,Bt,Bu,Bv,e)in A0[AH]:
		Aj=N(Br);AM=59.+Bs*(Aj-59.)/c if Aj>59. else 59.;Bw=log2(Bp[Bv]);B4=(Bq+Bw)/12.;Bx=ceil(DF*B4+Bn-(B2 if B3==Y else B));By=ceil(12.*B4+LOG2U6+Bo-(B2 if B3==R else B));B5=ceil(Bt*AM+Bu*Aj);Bz=ceil(B5+A3);V.add((59.,Bx));V.add((59.,By))
		if AM>59.+1e-09:V.add((I(AM,4),B5));V.add((I(AM,4),Bz))
	B_,B6,C8,e=A0[BH];B7,B8=A0['ea'];A2=(B_-59.)/c;C0=I(59.+B7*A2,4);C1=I(59.+B6*A2,4);V.add((C0,ceil(A0[Cr]['ng_hi'])));V.add((C1,B8))
	if BOOT_SG_ON and BOOT_SG_GATES:
		C2=[59.+B7*A2]+[59.+A*A2 for(A,B)in BOOT_SG_GATES]+[59.+B6*A2];B9=[B8]+[A for(B,A)in BOOT_SG_GATES]
		for BA in C(D(B9)):V.add((I(C2[BA+1],4),ceil(B9[BA])))
	o=N(A6);AN=0;Ak=O;BB=log2(AS);A4=.05;BC=D(n);BD=A5/T;Al=P;AO={}
	for(p,C3)in a(V):
		e,q,i,BE,BF=C_(p,C3,t,n)
		if BE and BE>q:Ak=J
		AP=E(1,P(ceil((p-16.)/A4)));AQ=p,q,i,BF
		if AQ in AO:
			if AO[AQ]<o:o=AO[AQ]
			AN+=AP;continue
		BG=sqrt(q);C4=2./(BG*log(BG));BI=A/log2(q);BJ=AT/BF;A7=N(A6)
		for BK in C(0,AP,20):
			BL=K(AP,BK+20);C5=x(K(p,16.+BL*A4),q,i,n,J)*BJ
			for C6 in C(BK,BL):
				Am=16.+C6*A4;BM=p if Am+A4>p else Am+A4;BN=(Am-BB)*BI;BO=(BM-BB)*BI;An=BN-2. if BN>3. else A
				if An<=A:BP=A
				else:BQ=Al(An*BD);BP=n[BQ]if BQ+1<BC else A/factorial(Al(An))
				if BO<=A:Ao=A
				else:Ap=BO*BD;r=Al(Ap);Ao=n[r+1 if Ap>r else r]if(r+1 if Ap>r else r)<BC else B
				AR=A-BP/(Ao if Ao>1e-300 else 1e-300)*C4
				if AR<B:AR=B
				AU=C5*AR
				if AU<1.05:AU=x(BM,q,i,n,J)*AR*BJ
				if AU<A7:A7=AU
		AO[AQ]=A7
		if A7<o:o=A7
		AN+=AP
	BR=Ak and o>=A and D(V)>=40 and AN>=50000;C7=AV and AW and AX and At and s>=45 and AZ>=15 and v>=40 and A_>=.85 and B0>=.85 and BR;return Q(ok=C7,mont5_32_exact_ok=AV,mont2_32_exact_ok=AW,lehmer32_exact_ok=AX,cios5_exact_ir=Ar,mont5_budget_ir=MONT5,all_L_5_100_below_budget=At,suyama12_curves=Av,suyama12_smooth_hits=s,suyama12_isolated_single_prime=u,suyama12_multi_factor_hits=AZ,suyama12_multi_factor_split=Aa,suyama12_p1_hits=v,suyama12_p1_isolated=w,suyama12_p1_cond_iso_rate=I(B0,4),suyama12_s1_iso=Ab,suyama12_s2_iso=Aw,suyama12_per_curve_cond_iso_rate=I(A_,4),ecm_1rung_t2_ok=BR,ecm_1rung_targets=D(V),ecm_1rung_intervals_checked=AN,ecm_1rung_min_iv_ratio=I(o,6),ecm_1rung_w_le_b1=Ak)
def verify_live_z6_la_kernels(seed=20261120):
	import random,model_bn254_v6 as L;B=L.R_BN254;A=U(L.P_BN254,10,B);e=(1<<317)//B;V=(1<<64)-1;F=random.Random(seed);assert e<1<<64 and(A*A-A+1)%B==0
	def f(A):
		F=A<0;E=-A if F else A;G=[E>>64*A&V for A in C(5)];I=(G[4]<<3|G[3]>>61)&V;H=I*e>>64;D=E-H*B
		if D>=B:D-=B
		if D>=B:D-=B
		if D>=B or D<0:return-1,-1
		if F and D:D=B-D
		return D,E//B-H
	g=O;h=0
	for u in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[F.randrange(-(1<<315),1<<315)for A in C(50)]:
		A5,Y=f(u)
		if A5!=u%B or Y<0 or Y>2:g=J
		if Y>h:h=Y
	a=O
	for b in C(8):
		P=[0,0,0];M=0
		for S in(1,-1):
			for R in(0,1,2):H=F.randrange(B);P[R]+=S*H;i=1 if R==0 else A if R==1 else(A-1)%B;M=(M+S*i*H)%B
		for(j,k)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(F.randrange(-255,256),F.randrange(-255,256))for A in C(8)]:H=F.randrange(B);A6,A7=1 if j>=0 else-1,1 if k>=0 else-1;P[0]+=A6*(Z(j)*H);P[1]+=A7*(Z(k)*H);M=(M+(j+k*A)*H)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:a=J
	A8=5*(B-1)<1<<256;X=128;m=[[F.randrange(B)for A in C(32)]for A in C(X)];m[0]=[B-1]*32;c=[[[m[A][B]>>64*C&V for C in C(4)]for B in C(32)]for A in C(X)];v=(1<<43)-128;w=W(v+A<<10<=(1<<64)-1 and v+A>>32>0 for A in C(X))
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
					O=K(5,A-E);P,R=AW(c[J[E]][F]),AW(c[J[E]][F+1]);B+=2
					for S in C(1,O):I(P,c[J[E+S]][F]);I(R,c[J[E+S]][F+1]);B+=10
					I(T,P,1);I(U,R,1);B+=10;E+=O
				B+=5
			B+=2 if A==15 else 0;H+=A
		return[G(L[B][A]<<64*A for A in C(5))for B in C(32)],M,B
	x=0;n=0
	for y in[[0]*200]+[[F.randrange(X)for A in C(A)]for A in C(0,35)]:
		A9,o,b=T(y);n+=o
		if A9!=[G(m[B][A]for B in y)for A in C(32)]:x+=1
	z=T([0]*15)[2];p=z/48e1;AA=W(T([0]*(15+A))[2]-T([0]*A)[2]==z for A in C(15));AC=E(T([0]*A)[2]-L.C_UNIT_5*32.*A for A in C(15));q=6.*AC/32.;r=323.+q;A0=0;A1=F.getrandbits
	for _ in C(64):
		A2=[[]for A in C(6)]
		for _ in C(100):A2[rand_below(A1,6)].append(rand_below(A1,X))
		for AD in A2:b,o,AE=T(AD);n+=o;A0+=AE
	A3=A0/2048.;A4=I(p,4);s=A8 and w and x==0 and n==0 and AA and p<=L.C_UNIT_5 and r<=L.OP[AB]and A3<=1e2*L.C_UNIT_5+q;AF=s;t=O
	for b in C(12):
		P=[0,0,0];M=0
		for d in(1,2,3,4,5,17):
			for R in(0,1,2):
				S=F.choice((1,-1));H=F.randrange(B);i=1 if R==0 else A if R==1 else(A-1)%B
				if d<=4:
					for b in C(d):P[R]+=S*H
				else:P[R]+=S*(d*H)
				M=(M+S*d*i*H)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:t=J
	return Q(ok=g and a and s and t and r<=L.OP[AB],mu_r_hex=hex(e),barrett_5limb_exact_ok=g,barrett_max_q_err=h,z6_3bucket_2coord_row_ok=a,unit4_5entry_subblock_max=5,unit4_5limb_carry_ok=AF,unit4_8vec_ok=s,unit4_8vec_u64_idx_43b_ok=w,unit4_8vec_10blk_ir=I(p,4),unit4_8vec_realistic_ir=A4,unit4_8vec_w100_row_ir=I(A3,2),unit4_8vec_6bkt_tail_wc_ir=I(q,2),row_tail_total_wc_ir=I(r,2),unit4_v4_expand_ok=t,unit4_reg_exact_ir=A4,unit4_reg_ir=L.C_UNIT_5,gen1_reg_2coord_ir=42.,gen1_sign_split_42op_ok=a,row_tail_exact_ir=323,c_tail_budget_ir=L.OP[AB],zero_tabm_plain_sparse=O)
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
def verify_descbk_constants(M,path,bare):
	R=bare;import re;t=re.compile('^\\s+[a-z][a-z0-9.]*\\b');J={};L=H;O=1
	for a in Aw.ko(path):
		U=a.strip()
		if U.startswith('//@seg'):L=U.split()[1];J.setdefault(L,0);O=1;continue
		if U.startswith('//@end'):L=H;O=1;continue
		A=a.split('//',1)[0].rstrip()
		if L is H or not A.strip()or A.endswith(':'):continue
		if A.strip().startswith('.rept'):O=P(A.strip().split()[1]);continue
		if A.strip().startswith('.endr'):O=1;continue
		if A.strip().startswith('.'):continue
		if t.match(A):J[L]+=O
	V,X,Y=J.get('desc_zero16',-1),J.get('desc_scan8_u8',-1),J.get('desc_sieve_hit8',-1)/8.;b=M.C_LAT_LEAF+M.PT_FB_EXC;c=V>0 and X>0 and V/256.<=ZERO and X/64.<=SCAN;d=Y>0 and Y+M.C_LAT_APPLY<=SIEVE_HIT and b<=SIEVE_HIT;h=E(N(A[1])for A in M.load_data()[A1][AH]);j=6.*h*45.*mul_L(E(4,ceil(h/64.)));k=j<IDEAL;l=R[AR]<=PAIR_SETUP;m=R[AQ]<=FIX_LLL;T=1<<K(OMEGA_BITS,24);F=bytearray([1])*(T+1);F[0]=F[1]=0
	for B in C(2,S.isqrt(T)+1):
		if F[B]:F[B*B::B]=bytes(D(C(B*B,T+1,B)))
	I=T+1
	while any(I%A==0 for A in C(2,S.isqrt(I)+1)):I+=1
	def u(nb):
		A=0;B=I
		while B<1<<nb:B*=I;A+=1
		return A
	Z=Q(Al);n=OMEGA_BITS<=24 and G(F)<=BL and D(Z)>=40 and W(B>=u(A[1])for(A,B)in Z.items());o=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and AN==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=AO);return Q(ok=q(c and d and k and l and m and n and o),switches_on=Q(HIT=p,SCANZERO=r,PAIR=AN,IDEAL=s,FIXB=v,OMEGA=w),switches_match_constants=o,scan_zero=Q(ok=q(c),scan=SCAN,scan_typed=f,counted_scan_ops_per_64_cells=X,zero=ZERO,zero_typed=g,counted_zero_ops_per_256_cells=V),sieve_hit=Q(ok=q(d),used=SIEVE_HIT,typed=e,counted_emit_ops=Y,c_lat_apply=M.C_LAT_APPLY,unaccelerated_leaf_price=b),ideal=Q(ok=q(k),used=IDEAL,typed=i,worst_case=j),pair_setup=Q(ok=q(l),used=PAIR_SETUP,typed=z,proved_ir=R[AR]),boot_lll=Q(ok=q(m),used=FIX_LLL,typed=A0,proved_ir=R[AQ]),omega=Q(ok=q(n),bits=OMEGA_BITS,typed_bits=AO,primes_up_to_2_bits=G(F),tdiv_primes_charged=BL,smallest_prime_entering_ecm=I,ecm_targets_checked=D(Z)))
def verify_cells_theta(desc_data,rmax=117):
	L=desc_data;B=rmax;from math import sumprod as c,pi as e;A=B*B;J=[0]*(A+1);F=0
	while F*F<=A:J[F*F]+=1 if F==0 else 2;F+=1
	R=[A for(A,B)in d(J)if B];K=[0]*(A+1)
	for G in R:
		for M in R:
			if G+M>A:break
			K[G+M]+=J[G]*J[M]
	def S(a,b):B=lambda a:P.from_bytes(b''.join(A.to_bytes(5,n)for A in a),n);D=(B(a)*B(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),n);return[P.from_bytes(D[5*A:5*A+5],n)for A in C(A+1)]
	T=S(S(K,K),K);N=[0]*(A+1);U=0
	for G in C(A+1):U+=T[G];N[G]=U
	O={A:(c(T[:A*A+1],N[A*A::-1])-1)//2 for A in C(2,B+1)};H={P(A):B for(A,B)in L[As].items()};E=a(A for A in H if 2<=A<=B);V=W(H[A]==O[A]for A in E);I=a({A[7]for A in L[AH]});X=W(type(A)is P and A in H and 2<=A<=B for A in I);Y=Q(H);Y[E[D(E)//2]]+=1;Z=not W(Y[A]==O[A]for A in E);b=W(N[A*A]<=e**3/6.*(A+sqrt(6.)/2.)**6 for A in C(2,B+1));return Q(ok=V and X and Z and b and D(E)>=D(I),na6_gauss_ub_ok=b,keys_checked=D(E),rmax=B,largest_key_checked=E[-1],all_keys_exact=V,plan_rows=D(L[AH]),plan_radii=D(I),plan_radius_min=I[0],plan_radius_max=I[-1],plan_radii_all_checked_keys=X,control_off_by_one_detected=Z,unchecked_keys_above_rmax=[A for A in a(H)if A>B],cells4=H[4],cells4_theta=O[4])
def verify_boot_gate_knapsack(desc,desc_data):import fd_bounds as A;return A.verify_boot_gate_knapsack_full(desc,desc_data,__import__(__name__))