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
DESCBK_NEW=Q(SIEVE_HIT=6.396289,SCAN=13/64,ZERO=10/256,PAIR_SETUP=11800291,IDEAL=2**24,FIX_LLL=40707314751,OMEGA_BITS=20)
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
	BN='ecm';A4=_b3;C1=pbits_fn;BO=rho_fn;AK=desc_data;J=59.;EL=6;U={P(A):B for(A,B)in AK[As].items()};C2=AK['omitted_law'];D3=AK['base_prim_c6'];EM=AK[AH];D4=M(AK[BH]);ET=M(AK['ea']);f=getattr(BO,'__globals__',{}).get('rho_tab_1024',lambda:[BO(A*T)for A in C(32770)])()
	def EU(u):
		if u<=A:return A
		C=ceil(u/T);return f[C]if C<D(f)else B
	def EV(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(f):return A/factorial(floor(u))
		return f[B]
	def FZ(rem,base):C=ceil(rem/(base*T));return A if C<=0 else f[C]if C<D(f)else B
	def D5(u,t):A=BO(u);return BO(u-t)/A if A>B else B
	def AL(fbits,nbits,success=.999):return C_(fbits,nbits,success,f)[0]
	def A5(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return AL(A,nbits,success)if A>lo_bits+1e-09 else B
	@V
	def EW(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=C1(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,I=H,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is H or L<B:B,I=L,J
		return B+DB(D)+12.*Bv(D)[0],I
	def Au(fbits,nbits,Ns):B=E(Ns,A);C,D=EW(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def EX(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V
	def D6(n,base,iA,mesh,kmax=Cs):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@V
	def EY(m,base,n,iA,mesh,alpha,kmax=Cs):
		H=kmax;E=base;W,I=D6(n,E,iA,mesh,H);Q=[[B,B]for A in C(H+1)];X=D(f)
		for((F,G),J)in W.items():
			L=F+G;R=K(D(J)-1,P(floor((m-L*I-L*E)/I)))if I>0 else D(J)-1
			if R<0:continue
			Y=(m-L*E+alpha)/(E*T);Z=I/(E*T);S=B
			for N in C(R+1):
				if J[N]:O=ceil(Y-N*Z);S+=J[N]*(A if O<=0 else f[O]if O<X else B)
			Q[F][G]=S
		U=[[B,B]for A in C(H+1)]
		for G in C(2):
			V=B
			for F in C(H+1):V+=Q[F][G];U[F][G]=V
		return M(M(A)for A in U)
	def Av(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return EU((m+C)/A)
		D=EY(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	@V
	def EZ(m,base,n,iA,kA,kB,mesh,alpha):
		J=alpha;C=base;m=floor(m)
		if n<=C:return EV((m+J)/C)
		R,E=D6(n,C,iA,mesh,kA);L=B;S=D(f);M=A/(C*T);U=E*M
		for((N,O),G)in R.items():
			if N>kA or O and not kB:continue
			Q=N+O;H=m-Q*C
			if H<0:continue
			V=K(D(G)-1,P(H/E))if E>0 else D(G)-1;W=(H-Q*E+J)*M
			for(X,I)in d(G[:V+1]):
				if I:F=W-X*U;L+=I if F<=1024. else I*(f[P(F)]if P(F)+1<S else A/factorial(P(F*T)))
		return K(L,A)
	def A6(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(floor(m),base,T,512))
	Ea=E(B,C2[Y][3]+C2[R][3]-A);Aa=Ea*D3
	def BP(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(floor((slack-A-m/128.)*ER));F,H,I,K=C2[side];C=lambda xg:EZ(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-ES[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(Av(m,jb,n,iA,kA,kB,c,B)*F)
	def Eb(nf,ng,n,iA,kA,kB,slack):C=slack;D=BP(Y,ceil(nf),n,iA,kA,kB,AZ,C);F=BP(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*Aa
	@V
	def g(u4,u_main,bskip=B,a0=300,a1=590):
		H=bskip;L=u4/4.;F=B
		for D in C(a0,a1):
			I=D/1e1;E=I+.1;M=2.**(log2_rels-E)*EL*D5(u_main,E/J);G=A if G_HI_ONE_ON and D>=544 else exp(-M*(A-(peel_h if D>=544 else .4)))
			if H>B and D>=P(F(10*CT_CUT)):G=K(A,G+H)
			F+=D5(L,E/J)*log(E/I)*G
		return F
	Aw,A7=nf_main/J,ng_main/J
	def Ec(nf,ng):return(g(ceil(4.*nf/J),Aw,B)if nf else B)+(g(ceil(4.*ng/J),A7,A4)if ng else B)
	Ed=2.*2.**DA(J);D7=E(A[1]for A in QBINS);D8=E(A[2]for A in QBINS);BQ={};C3={};C7={};Ab={};C8=CT_CUT;A8=P(I(10*C8));BR,BS,Ee,Ax,BT,D9,BU={},{},{},{},{},{},{}
	for(Fa,(O,BV,i))in((1,(C8,J,BOT_R)),):
		Ef=2.*2.**DA(O);Fb=2.*log(O/8.);DC=log2(U[i]);BW=(BV+DC)/12.;DD=(O+DC)/12.
		for b in(Y,R):
			Ay=C9=DE=B
			for((CA,Eg,Eh),(Ei,Ej))in X(QBINS,QBINS_LO):Ay+=CA*Av(DF*BW+Eg-(O if b==Y else B),O,O,0,0,0,c,AZ)*Av(12.*BW+LOG2U6+Eh-(O if b==R else B),O,O,0,0,0,c,ALPHA_G);DG=DF*DD+Ei-(BV if b==Y else B);DH=12.*DD+LOG2U6+Ej-(BV if b==R else B);C9+=DAG_SURV_X*CA*A6(DG,O,A3)*A6(DH,O,A3);DE+=DAG_SURV_X*CA*A6(DG,O,0)*A6(DH,O,0)
			Ac=DF*BW+D7-(O if b==Y else B);Ad=12.*BW+LOG2U6+D8-(O if b==R else B);Ae=U[i]*Ay*C6*(A-(A-t)*((Ac+Ad)/2e1))*E(B,A-g(ceil(4.*Ac/J),Aw,B,300,A8)-g(ceil(4.*Ad/J),A7,A4,300,A8));DI=AL(O,Ac,t);DJ=AL(O,Ad,t);DK=NORMS+TDIV+DI+DJ+2.*A5(O,O,A3,t)+IDEAL;DL=U[i]*(2.*log(O/8.)*SIEVE_HIT+SCAN+ZERO+(4.375+13.625/(.709*sqrt(i))if BOUND_CELL_Q2_ON else Cy))+Ef*PAIR_SETUP
			if U[i]*DK<DL+U[i]*(C9+Ay)*DK:CB=BN;Ae*=Aa;BX=U[i]
			else:CB='sieve';Ae*=E(B,A-BP(Y,ceil(Ac),O,0,0,0,AZ,A3,O)-BP(R,ceil(Ad),O,0,0,0,ALPHA_G,A3,O))*Aa;BX=U[i]*(C9+Ay)
			DM=NORMS+TDIV+Au(O,Ac,BX)+Au(O,Ad,BX)+IDEAL;DN=2.*BL*(ceil(E(Ac,Ad)/64.)*5.+1e1)+2.*A5(O,O,0,t)+DI+DJ;DO=K(U[i],U[i]*(DE+Ay));DP=(BK+U[i]*DM+DO*DN if CB==BN else BK+DL+BX*DM+DO*DN)+2**40;CC=E(C5,(A+BJ*Ae/AY)**-AY)if Ae>B else A;BR[b]=Ax[b]=CC;BS[b]=BT[b]=DP;Ee[b]=D9[b]=Ae;BU[b]=A;Ab[(O,BV),b]=Q(how=CB,R=i,mu=Ae,p0=CC,phi_dag=CC,c_det=A,W_log2=log2(DP/AI))
	def Af(s,lim):return E([C for((A,B),C)in BQ.items()if B==s and A[0]<lim-1e-09]+[B])
	def Ag(s,lim):return E([C for((A,B),C)in C3.items()if B==s and A[0]<lim-1e-09]+[B])
	def Ah(s,lim):return E([C for((A,B),C)in C7.items()if B==s and A[0]<lim-1e-09]+[B])
	for(x,BY,p,Az,A_,l,m,n,_)in EM:
		assert Az<=x and(Az<x or l==0 and m==0),f"non-decreasing DAG edge at ({x},{p})";e=N(Az);DQ=log2(U[n]);BZ=(BY+DQ)/12.;DR=(x+DQ)/12.;Ek=(e-J)/c if e>J else B;y=J+A_*Ek if e>J else J;CD=l*y+m*e+A3;CE=ceil(l*(F(P(J))+(F(A_*(Az-P(J)),c)if e>J else 0))+m*Az);A9=Ai=DS=B
		for((CF,El,Em),(En,Eo))in X(QBINS,QBINS_LO):Ep=DF*BZ+El-(x if p==Y else B);Eq=12.*BZ+LOG2U6+Em-(x if p==R else B);A9+=CF*Av(Ep,J,e,A_,l,m,c,AZ)*Av(Eq,J,e,A_,l,m,c,ALPHA_G);DT=DF*DR+En-(BY if p==Y else B);DU=12.*DR+LOG2U6+Eo-(BY if p==R else B);Ai+=DAG_SURV_X*CF*A6(DT,J,CD)*A6(DU,J,CD);DS+=DAG_SURV_X*CF*A6(DT,J,CE)*A6(DU,J,CE)
		AA=DF*BZ+D7-(x if p==Y else B);AB=12.*BZ+LOG2U6+D8-(x if p==R else B);Er=A-(A-t)*((AA+AB)/2e1+2.*(l+m));Es=g(ceil(4.*AA/J),Aw,B,300,A8)+g(ceil(4.*AB/J),A7,A4,300,A8);CG=g(ceil(4.*AA/J),Aw,B,A8,570);CH=g(ceil(4.*AB/J),A7,A4,A8,570);CI=g(ceil(4.*AA/J),Aw,B,570,590);CJ=g(ceil(4.*AB/J),A7,A4,570,590);B0=U[n]*A9*C6*Er*E(B,A-Es);DV=AL(J,AA,t);DW=AL(J,AB,t);DX=NORMS+TDIV+DV+DW+2.*(A5(J,y,CD,t)+(l+m)*PRIME)+IDEAL;DY=U[n]*(2.*log(J/8.)*SIEVE_HIT+SCAN+ZERO+(4.375+13.625/(.709*sqrt(n))if BOUND_CELL_Q2_ON else Cy))+Ed*PAIR_SETUP
		if U[n]*DX<DY+U[n]*(Ai+A9)*DX:CK=BN;B0*=Aa;Ba=U[n]
		else:CK='sieve';B0*=Eb(AA,AB,e,A_,l,m,A3);Ba=U[n]*(Ai+A9)
		DZ=NORMS+TDIV+Au(J,AA,Ba)+Au(J,AB,Ba)+IDEAL;Et=2.*BL*(ceil(E(AA,AB)/64.)*5.+1e1);Da=Et+2.*(A5(J,y,CE,t)+(l+m)*PRIME)+DV+DW;Db=K(U[n],U[n]*(DS+A9));Eu=(BK+U[n]*DZ+Db*Da if CK==BN else BK+DY+Ba*DZ+Db*Da)+2**40;Dc=E(C5,(A+BJ*B0/AY)**-AY)if B0>B else A;Ev=l*(Ag(Y,y)+Ag(R,y))+m*(Ag(Y,e)+Ag(R,e))+CG*BR[Y]+CH*BR[R]+CI*Ax[Y]+CJ*Ax[R];Dd=Dc+Ev;De=Eu+l*(Af(Y,y)+Af(R,y))+m*(Af(Y,e)+Af(R,e))+CG*BS[Y]+CH*BS[R]+CI*BT[Y]+CJ*BT[R];Df=A+l*(Ah(Y,y)+Ah(R,y))+m*(Ah(Y,e)+Ah(R,e))+CG+CH+CI*BU[Y]+CJ*BU[R];Bb=x,BY;BQ[Bb,p]=De;C3[Bb,p]=Dd;C7[Bb,p]=Df;Ab[Bb,p]=Q(how=CK,R=n,mu=B0,p0=Dc,phi_dag=Dd,c_det=Df,W_log2=log2(De/AI))
	AM,Dg,z,Fc=D4;B1,h=ET;Aj=(AM-J)/c;AC=J+Dg*Aj;Z=J+B1*Aj;import fd_bounds as Bc
	@V
	def Ew(base,n,iA,kA,mesh,kx_i,tau_i,km_i=0,tau2_i=j,km1_i=0,tau15_i=j):A=km1_i;B=tau2_i;C=tau_i;return Bc.df_3g(base,n,iA,kA,mesh,kx_i,C,A,tau15_i,km_i,B,_conv)if A else Bc.df_2g(base,n,iA,kA,mesh,kx_i,C,km_i,B,_conv)
	B2=BOOT_KM if BOOT_2GATE_ON else 0;B3=BOOT_TAU2 if BOOT_2GATE_ON else B;B4=J+B2*Aj if B2 else AC;r=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>B1 and BOOT_KM1<B2 and BOOT_TAU15>B3;CL=BOOT_KM1 if r else 0;Bd=BOOT_TAU15 if r else B;Be=J+CL*Aj if r else B4
	@V
	def AN(m):
		W,E=Ew(J,N(AM),Dg,z,c,B1,h,B2,B3,CL,Bd);O=B;P,I,M,X,Y=D(f),J*T,ceil,S.sumprod,f.__getitem__;Z,a,b,Q=AJ.sub,AJ.mul,AJ.truediv,At.repeat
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
				if H<A:O+=X(k(Y,k(M,k(b,k(Z,Q(F),k(a,C(H,A),Q(E))),Q(I)))),U[H:A])
		return O
	s=AK[Cr];u=Cv+LOG2U6;AD=ceil(s['ng_hi'])
	@V
	def CM(m):return D1*(A-.001*(m/2e1+2.*(z+1)))*C6*Aa*.5*E(B,A-g(ceil(4.*m/J),A7,A4,300,A8))
	@V
	def AE(m):return K(A,D2*BI(m-C4,Z,h,512))
	Ex=Bc.joint_u2(J,Aj,c,B1,B2,h,Z,_conv)if BOOT_2GATE_ON else[(0,A)];Ey=Bc.joint_u2(J,Aj,c,B1,CL,h,Z,_conv)if r else[(0,A)];Dh=AX.lru_cache(H)(lambda m_,t_:BI(m_,Z,t_,512))
	@V
	def B5(m):return K(AE(m),D2*G(B*Dh(m-K(h,A+8)-C4,K(h-A,Bd))for(A,B)in Ey))if r else B
	@V
	def B6(m):return K(B5(m)if r else AE(m),D2*G(B*Dh(m-K(h,A+8)-C4,K(h-A,B3))for(A,B)in Ex))if BOOT_2GATE_ON else B
	import model_bn254_v6 as Ez;Bf=Bv(1975)[0];E_=(1<<31)*Bf;Di=lambda da,db:Ez.ntt3_F(63*(da+db+1))+(da+db+1)*4.*Bf;F0=G((1<<31-A)*6.*Di(1<<A,1<<A)for A in C(32));F1=G((1<<32-A)*G(2.*Di(2<<A,2<<A)for A in C(A))for A in C(1,32));Bg=E_+F0+F1+(1<<32)*(1224500+2.*Bf)+61.*(1<<32)*Bf+1975.*IDEAL;B7=N(1<<59);assert Bg<B7 and log2(Bg)<=58.324;Ak=64;Dj=10611996;AO=Dj;Dk=0
	for Dl in C(2,Ak+1):
		while AO%Dl==0:AO//=Dl
	for v in C(1,Ak):
		CN=1
		for CO in C(1,Ak+1):CN=CN*(v*Ak+CO)%Dj
		if S.gcd(AO,CN%AO)>1:
			Dk+=1
			for Dm in C(v*Ak+1,(v+1)*Ak+1):
				while AO%Dm==0:AO//=Dm
	assert AO==1 and Dk==2;A0=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def F2(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=A0(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=A0(B,G,n)[:A]
		return B[:d]
	def Bh(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=F2(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=A0(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=A0(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	Al=13199;CP=[1]
	for CO in C(1,9):CP=A0(CP,[CO,1],Al)
	AP=[[[-A*8%Al,1]for A in C(8)]]
	while D(AP[-1])>1:AP.append([A0(AP[-1][2*A],AP[-1][2*A+1],Al)for A in C(0,D(AP[-1])//2)])
	CQ=[Bh(CP,AP[-1][0],Al)]
	for Dn in reversed(AP[:-1]):CQ=[Bh(CQ[A//2],Dn[A],Al)for A in C(D(Dn))]
	assert[A[0]for A in CQ]==[S.prod(A*8+B for B in C(1,9))%Al for A in C(8)];CR=Au(Z,AD,2.**Cu);Bi=AL(Z,AD,.999)+A5(Z,Be,h,.999)+(z+1)*PRIME if BOOT_2GATE_ON else AL(Z,AD,.999)+A5(Z,AC,h,.999)+(z+1)*PRIME+B7;Bj=A5(Be,B4,Bd,.999)if r else B;Bk=A5(B4,AC,B3,.999)if BOOT_2GATE_ON else B;CS=FIX_LLL+EN+144.*(NORMS+EO)+EQ;o=[];Am=[];AQ=[];CT=[];AF=[];Bl=[];Bm=[];CU=K(CM(A)for A in C(1,AD+1))
	for AR in s[AV]:Bn=[AN(ceil(u+A/1e2+.005))for A in AR[3]];CV=G(Bn);Ai=G(AE(floor(u+A/1e2-.005))for A in AR[3]);Do=G(B5(floor(u+A/1e2-.005))for A in AR[3]);Dp=G(B6(floor(u+A/1e2-.005))for A in AR[3]);o.append(CV);CT.append((CV*CV-G(A*A for A in Bn))/2.);AF.append(Ai);Bl.append(Do);Bm.append(Dp);Am.append(CS+D(Bn)*(CR+IDEAL+Cx)+Ai*Bi+Do*Bj+Dp*Bk);AQ.append(D(Bn))
	L=D(o);AG=G(o)/L;A1=G(Am)/L;Bo=G(CT)/L;Dq=G(AQ)/L;Bp=sqrt(G((A-AG)**2 for A in o)/(L-1));Bq=sqrt(G((A-A1)**2 for A in Am)/(L-1));Dr=Bp/sqrt(L);Ds=Bq/sqrt(L);F3=G(((A-AG)/Bp)**3 for A in o)/L;F4=G(((A-AG)/Bp)**4 for A in o)/L;F5=G(((A-A1)/Bq)**3 for A in Am)/L;F6=G(((A-A1)/Bq)**4 for A in Am)/L;Br=AG-3.*Dr;F7=A1+3.*Ds;Dt=Dq-3.*sqrt(G((A-Dq)**2 for A in AQ)/(L-1)/L);Du=sqrt(G((A-Bo)**2 for A in CT)/(L-1)/L);Dv=2.**Cw*(Bo+3.*Du)/(Br/BA);w=[ceil(u+B/1e2+.005)for A in s[AV]for B in A[3]];Dw=[(log2(AN(A))-log2(AN(A+8)))/8. for A in C(K(w)-80,E(w)+1,8)];Dx=K(Dw);Dy=E(Dw);Bs=CW=H
	for B8 in(Dx,Dy):
		B9=A
		for BB in s[C0]:B9*=(A-A/BB)/(A-BB**(B8-A))
		Dz=[G(AN(ceil(u+A/1e2+.005))*2.**(B8*(B/1e2+ALPHA_G))for(A,B)in X(A[3],A[5]))/B9 for A in s[AV]];CX=G(Dz)/G(o);D_=sqrt(G((A-CX*B)**2 for(A,B)in X(Dz,o))/(L-1)/L)/AG
		if Bs is H or CX-3.*D_<Bs-3.*CW:Bs,CW=CX,D_
	F8=W(AE(A)>=AE(A+1)for A in C(K(w)-2,E(w)+1))and W(AN(A)>=AN(A+1)for A in C(K(w),E(w)+1));An=AX.lru_cache(H)(lambda m:BI(m,Z,h,512));E0=[floor(u+B/1e2-.005)for A in s[AV]for B in A[3]];CY=[(log2(An(A))-log2(An(A+8)))/8. for A in C(K(E0)-90,E(E0)+1,8)];E1=K(CY);Bt=B
	for B8 in(K(CY),E(CY)):
		B9=A
		for BB in s[C0]:B9*=(A-A/BB)/(A-BB**(B8-A))
		E2=[G(AE(floor(u+A/1e2-.005))*2.**(B8*B/1e2)for(A,B)in X(A[3],A[5]))/B9 for A in s[AV]];E3=G(E2)/G(AF);F9=sqrt(G((A-E3*B)**2 for(A,B)in X(E2,AF))/(L-1)/L)/(G(AF)/L);Bt=E(Bt,E3+3.*F9)
	FA=2.**(A+1e1*E1)/Bt;Ao=[B]*161;Ao[0]=A;CZ={}
	for BC in s[C0]:
		if BC<=256:
			BD=[B]*161;Ca=A;E4=A/BC;FB=A-E4;v=0;FC=log2(BC)
			while Ca>1e-13:
				AS=P(I(v*FC))
				if AS>160:break
				Bh=FB*Ca
				for BE in C(161-AS):BD[BE+AS]+=Ao[BE]*Bh
				Ca*=E4;v+=1
			Ao=BD
		else:Bu=P(I(log2(BC)));CZ[Bu]=CZ.get(Bu,B)+A/BC
	for(Bu,E5)in a(CZ.items()):
		BD=[B]*161;Cb=exp(-E5);v=0
		while Cb>1e-14:
			AS=v*Bu
			if AS>160:break
			for BE in C(161-AS):BD[BE+AS]+=Ao[BE]*Cb
			v+=1;Cb*=E5/v
		Ao=BD
	Cc={}
	for(FD,A9)in d(Ao):
		if A9>1e-08:E6=FD+1&~1;Cc[E6]=Cc.get(E6,B)+A9
	E7=AW(Cc.items());Cd=AX.lru_cache(H)(lambda m:AN(m-ALPHA_G));FE=AX.lru_cache(H)(lambda m:G(B*Cd(m-A)for(A,B)in E7));FF=AX.lru_cache(H)(lambda m:G(B*An(m-A)for(A,B)in E7));Ce=[];Cf=[];Bw=[]
	for AR in s[AV]:
		E8=E9=A0=B
		for(EA,FG)in X(AR[3],AR[5]):Cg=ceil(u+EA/1e2+.005);Bx=floor(u+EA/1e2-.005);EB=P(I(FG/1e2))+1&~1;E8+=Cd(Cg-EB)*(Cd(Cg)/FE(Cg));E9+=An(Bx-EB)*(An(Bx)/FF(Bx));A0+=An(Bx)
		Ce.append(E8);Cf.append(E9);Bw.append(A0)
	EC=G(Ce)/G(o);FH=sqrt(G((A-EC*B)**2 for(A,B)in X(Ce,o))/(L-1)/L)/(G(o)/L);ED=G(Cf)/G(Bw);FI=sqrt(G((A-ED*B)**2 for(A,B)in X(Cf,Bw))/(L-1)/L)/(G(Bw)/L);EE=[CS+A*(CR+IDEAL+Cx)+4.*(B*Bi+C*Bj+D*Bk)for(A,B,C,D)in X(AQ,AF,Bl,Bm)];EF=G(EE)/L;EG=EF+3.*sqrt(G((A-EF)**2 for A in EE)/(L-1)/L);Ap=CU*(Br/BA)*(A-Dv);Fd=Br;FJ=Ec(B,AD);Fe=G(AF)/G(AQ);Aq=F7;BF=(2.**Cu+144.)/Dt*Aq;By=2.*EX(Z)+EP;Bz=z*Af(R,AC)+Af(R,N(AM));Ar=z*Ag(R,AC)+Ag(R,N(AM));B_=z*Ah(R,AC)+Ah(R,N(AM));BG=a(A[0]for A in BQ if A[1]==R);Ch=Q(on=q(Cz),rows=BG,w_vals=[BQ[A,R]for A in BG],phi_vals=[C3[A,R]for A in BG],c_vals=[C7[A,R]for A in BG],params=Q(LB=J,x_ea=Z,nA=AC,nB=N(AM),kA=z,tau=h));AT,AU,Ci=Bz,Ar,B_
	if Cz:FK,FL=(B4,BOOT_TAU2)if BOOT_2GATE_ON else(H,H);FM,FN=(Be,BOOT_TAU15)if r else(H,H);EH,EI,EJ=[D0(BG,Ch[A],J,Z,AC,N(AM),z,h,FK,FL,FM,FN)for A in(Cq,Cp,Co)];AT=K(BM(EH[0]),Bz);AU=K(BM(EI[0]),Ar);Ci=K(BM(EJ[0]),B_);Ch.update(w_cfg=EH[1],phi_cfg=EI[1],c_cfg=EJ[1])
	Cj=g(ceil(4.*AD/J),A7,A4,A8,570);Ck=g(ceil(4.*AD/J),A7,A4,570,590);Cl=Cj*BS[R]+Ck*BT[R];Cm=Cj*BR[R]+Ck*Ax[R];Cn=Cj+Ck*BU[R];AT+=Cl;Bz+=Cl;AU+=Cm;Ar+=Cm;Ci+=Cn;B_+=Cn;A2=A/(A-AU)if AU<A else H;FO=A/(A-Ar)if Ar<A else H;FP=A2/Ap;FQ=Aq/Ap+BF+AT+(B7 if BOOT_2GATE_ON else B);FR=By+A2*FQ;EK=2.*FR/AI;FS=CU*(Br/4.-2.**Cw*(Bo+3.*Du));FT=log2(2.*(By+A2*(Aq/FS+BF+AT))/AI);FU=log2(2.*(By+A2*(EG/Ap+BF*EG/Aq+AT))/AI);FV=log2(EK);FW=EK/2.**Ct;FX=log2(2.*A2*AT/AI);FY=log2(2.*(By+A2*(Aq/Ap+BF))/AI);return Q(ok=AU<=.6 and A2 is not H and A2<5. and Bg<B7,mode='pure_k1_boole_wald_iid_dp_boot',nodes=D(Ab),lb=J,nb_r=AY,nb_alpha=BJ,p0_floor=C5,base_prim=D3,counted_frac=Aa,two_log=FV,desc_cap_log2=Ct,markov_cap_fail=FW,two_dag=FX,two_boot_exp=FY,boot_split_ps_ir_log2=I(log2(Bg),3),boot_split_det_charge_log2=I(log2(B7),3),boot_cfg=AW(D4),boot_dp_lattices=L,boot_dp_mean_k=G(AQ)/L,boot_dp_E_mean=AG,boot_dp_E_se=Dr,boot_dp_E_cv=I(Bp/AG,4),boot_dp_E_min_ratio=I(K(o)/AG,4),boot_dp_E_skew=I(F3,3),boot_dp_E_kurt=I(F4,2),boot_dp_W_mean_log2=log2(A1),boot_dp_W_se_rel=Ds/A1,boot_dp_W_cv=I(Bq/A1,4),boot_dp_W_max_ratio=I(E(Am)/A1,4),boot_dp_W_skew=I(F5,3),boot_dp_W_kurt=I(F6,2),boot_dp_K_min=K(AQ),boot_dp_K_lo=Dt,boot_dp_Q_mean=Bo,boot_dp_pair_loss=Dv,boot_dp_strip_ir=CR,boot_dp_cst_min=CU,boot_dp_cst_used_min_max=[K(CM(A)for A in set(w)),E(CM(A)for A in set(w))],boot_dp_slope_lo=Dx,boot_dp_slope_hi=Dy,boot_dp_first_moment_factor=Bs,boot_dp_first_moment_factor_se=CW,boot_dp_surv_monotone=F8,boot_dp_ecm_ir=Bi,boot_dp_fix_ir=CS,boot_dp_surv_per_lattice=G(AF)/L,boot_charge=BA,boot_two_log_if_charge4=FT,boot_two_log_if_survivors_x4=FU,boot_dp_overshoot_share=BF/(Aq/Ap),boot_dp_ecm_share_of_W=G(A*Bi+B*Bj+C*Bk for(A,B,C)in X(AF,Bl,Bm))/L/A1,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(r),boot_3gate_b_mid1=Be,boot_3gate_tau15=Bd,boot_3gate_g15_surv=G(Bl)/L,boot_3gate_g15_ecm_ir=Bj,boot_2gate_b_mid=B4,boot_2gate_tau2=B3,boot_2gate_g2_surv=G(Bm)/L,boot_2gate_g2_ecm_ir=Bk,boot_2gate_mono=W(B6(A)>=B6(A+1)and B6(A)<=AE(A)and(not r or B5(A)>=B5(A+1)and B6(A)<=B5(A)<=AE(A))for A in C(K(w)-2,E(w)+1)),boot_dp_surv_slope_lo=E1,boot_dp_surv_smallprime_factor=Bt,boot_dp_surv_margin=FA,boot_dp_first_moment_exact_nl=I(EC,4),boot_dp_first_moment_exact_nl_se=I(FH,4),boot_dp_surv_exact_nl=I(ED,4),boot_dp_surv_exact_nl_se=I(FI,4),boot_dp_ng_hi=AD,boot_x_ea=I(Z,4),boot_root_retained_bytes_log2=I(log2(C1(0,Z,A)/8.),4),boot_root_bytes_log2=I(log2(8.*C1(0,Z,A)/8.),4),boot_prob=Ap,boot_miss=FJ,phi_dag_one=AU,p_boot_tree=AU,e_runs_per_log=A2,e_trials_per_log=FP,c_det_one=Ci,w_dag_one=AT,w_dag_one_wc=Bz,phi_dag_one_wc=Ar,e_runs_per_log_wc=FO,c_det_one_wc=B_,boot_knap=Ch,bot_jcut=C8,bot_r=(BOT_R,),bot_mu=D9,bot_p0=Ax,bbw=Cl,bbp=Cm,bbc=Cn,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,repeat_prob=B,mu_min=K(A['mu']for A in Ab.values()),p0_max=E(A['p0']for A in Ab.values()),p0_min=K(A['p0']for A in Ab.values()))
def bareiss_lll_12d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=H,ret_dl=J):
	q=S.sumprod;c=12;K=[1]+[0]*c;R=[[0]*c for A in C(c)];AG=[[q(B,A[:6])for B in G6]for A in B];AH=[[q(B,A[6:])for B in G6]for A in B]
	for d in C(c):
		AI=AG[d];AJ=AH[d];U=R[d]
		for V in C(d+1):
			A8=B[V];AK=R[V];r=q(AI,A8[:6])*sa_num+q(AJ,A8[6:])*sa_den
			for A in C(V):r=(K[A+1]*r-U[A]*AK[A])//K[A]
			if V<d:U[V]=r
			else:K[d+1]=r
	A9=(((dnum,dden),)+stage2 if isinstance(stage2[0],tuple)else((dnum,dden),stage2))if stage2 is not H else((dnum,dden),)
	if not track_stats:
		for(A0,A1)in A9:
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
				X=K[A];f=K[A-1];g=K[A+1];b=F[A-1];s=f*g+b*b
				if A1*s<A0*X*X:
					B[A-1],B[A]=M,B[A-1];j=R[A-1]
					if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
					A2=A-1
					for d in C(A+1,c):U=R[d];l=U[A2];m=U[A];U[A2]=(l*b+m*f)//X;U[A]=(l*g-m*b)//X
					K[A]=s//X;A=A2 if A>1 else 1
				else:A+=1
		return(B,K,R)if ret_dl else B
	AA=AW(K);A3=E(A.bit_length()for A in K[1:]);Y=E(Z(R[A][B]).bit_length()for A in C(c)for B in C(A));a=1<<Y;AL=G(A.bit_length()for A in K[1:12]);n=AB=A4=sb=0;AC=A5=O
	for(A0,A1)in A9:
		A=1;swb=J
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
				if swb:sb+=1
				e=B[D];i=R[D]
				if P==1:M[:]=k(int.__sub__,M,e)
				elif P==-1:M[:]=k(int.__add__,M,e)
				else:M[:]=[M[A]-P*e[A]for A in C(12)]
				t=N-P*L;F[D]=t
				if t>=a or t<=-a:Y=Z(t).bit_length();a=1<<Y
				for V in C(D):
					u=F[V]-P*i[V];F[V]=u
					if u>=a or u<=-a:Y=Z(u).bit_length();a=1<<Y
				AD=(Z(P).bit_length()+63)//64;A6=(L.bit_length()+63)//64;n+=12*A6*A6+(D+1)*5*AD*A6+240*AD
			for V in C(A):
				if 2*Z(F[V])>K[V+1]:A5=J
			X,f,g,b=K[A],K[A-1],K[A+1],F[A-1];h=(X.bit_length()+63)//64;n+=15*h*h
			if A1*(f*g+b*b)<A0*X*X:
				B[A-1],B[A]=M,B[A-1];j=R[A-1]
				if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
				for d in C(A+1,c):
					U=R[d];l,m=U[A-1],U[A];AN=l*b+m*f;AO=l*g-m*b;v,AP=AM(AN,X);w,AQ=AM(AO,X)
					if AP or AQ:A4+=1
					U[A-1]=v;U[A]=w;n+=44*h*h
					if v>=a or v<=-a:Y=Z(v).bit_length();a=1<<Y
					if w>=a or w<=-a:Y=Z(w).bit_length();a=1<<Y
				s=f*g+b*b;AE,AR=AM(s,X)
				if AR:A4+=1
				K[A]=AE;n+=12*h*h
				if AE>AA[A]:AC=J
				AB+=1;swb=A>1;A=A-1 if A>1 else 1
			else:swb=J;A+=1
	if not W(2*Z(R[A][B])<=K[B+1]for A in C(1,c)for B in C(A)):A5=J
	x=E(A.bit_length()for A in AA[1:]);T=(x+63)//64;o=(ceil(1.5*x+9)+63)//64;z=(x+9+63)//64;A7=(ceil(.5*x+9)+63)//64;p=ceil(AL/log2(1e1/9.));AS=11*(12*o*T+60*z*A7)+275*z*T;AT=12*o*T+60*z*A7+22*T;AU=15*T*T;AV=12*T*T+440*o*T;AF=(p+11)*AS+p*AT+(2*p+11)*AU+p*AV+6188*T*T;return B,Q(swaps=AB,swap_back_sr_updates=sb,s_max_det=p,monotone_d_ok=AC,inductive_sr_inv_ok=A5,exact_div_errors=A4,max_d_bits=A3,max_d_limbs=(A3+63)//64,max_lam_bits=Y,max_lam_limbs=(Y+63)//64,uniform_limbs=[T,o,z,A7],obs_within_uniform=(Y+63)//64<=o and(A3+63)//64<=T,measured_limb_ir_log2=I(log2(E(1,n)),2),wc_det_ir_int=AF,wc_det_ir_log2=ceil(log2(AF)*1e2)/1e2)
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
	import bisect,json,random;from pathlib import Path;import model_bn254_v6 as D;AD=D.load_data();v=AD[Ag];a=D.build_exact_int_geom(v)[0];A=D.P_BN254;k=U(3,-1,A);AE=D.load_witnesses();Ar=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];b=0xa8ccdee3ccdbd36d;AH=[D.b62d(A)for A in AE[BH][0][0].split()];AI=[[A if C==6+B else 0 for C in C(12)]for B in C(6)]
	for L in C(6):AJ=[1 if A==L else 0 for A in C(6)];w=[G(AJ[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];At=[3*B%A for B in D._pmul_h(AH,w,A)];Au=[G(Ar[B][A]*At[A]for A in C(6))*k%A for B in C(6)];AI.append(AJ+[B-A if B>A//2 else B for B in Au])
	def x(B_in,sn,sd,lim):G,A=bareiss_lll_12d(B_in,a,sn,sd,O,11,40);H,B=bareiss_lll_12d(G,a,sn,sd,O,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[Af],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=I(log2(2.**A[Ae]+2.**B[Ae]),2));B[AL]=A[AK]and A[AG]and A[AF]==0 and A[AC]and D<=A[Af]and B['two_stage_joint_wc_ir_log2']<lim;return H,B
	X,H=x(AI,b,1,4e1);y=verify_bareiss_910_cert(X,a,b,1)
	for AM in X:
		w=[G(AM[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];Av=[G(AM[6+A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)]
		if D._pmul_h(AH,w,A)!=Av:y=J
	AN=[[A7(A,B)for(A,B)in A]for A in v['EMB_ZK']];Aw=[A7(A,B)for(A,B)in v['EMB_W']];AO=M(M(A.real for A in A)for A in AN);AP=M(M(A.imag for A in A)for A in AN);BP=log2(AD[A1][As]['4']);Ax=random.Random(seed);c=[factorial(A)for A in C(13)];AQ=[]
	for e in C(2):
		for f in C(2):
			for g in C(5):
				if(Ay:=16-16*e-9*f-4*g)<0:continue
				for z in C(K(Ay,12-e-f-g)+1):
					if(AR:=z+g+f+e)==0:continue
					AQ.append((c[12]//(c[12-AR]*c[z]*c[g]*c[f]*c[e])*(1<<AR),(z,g,f,e)))
	Az=[];AS=0
	for(A_,m)in AQ:AS+=A_;Az.append(AS)
	h=[];A0=AW(X)
	for A2 in C(12):
		for L in C(A2+1,12):A0.append([X[A2][A]+X[L][A]for A in C(12)]);A0.append([X[A2][A]-X[L][A]for A in C(12)])
	for AT in A0:
		AU,AV=AT[:6],AT[6:];AX=E(0,E(E(Z(A)for A in AU),E(Z(A)for A in AV),1).bit_length()-40);AY=N(1<<AX);AZ=[A/AY for A in AU];Aa=[A/AY for A in AV];Ab=B
		for L in C(3):Ah=A7(S.sumprod(AO[L],AZ),S.sumprod(AP[L],AZ));Ai=A7(S.sumprod(AO[L],Aa),S.sumprod(AP[L],Aa));n=D.U_BN254*Aw[L]*Ah*Ah-Ai*Ai;Ab+=log2(n.real*n.real+n.imag*n.imag)+4.*AX
		h.append(Ab-Cv-LOG2U6)
	h.sort();H['live_boot0_144_offsets_min_med_max']=[I(h[0],2),I(h[72],2),I(h[-1],2)];H['boot0_exact_match']=y;p={}
	for(B0,B1)in((18,'sq162_g'),(23,'sq213_f')):
		m,B2,B3,B4=AE[Ad][B0];R,B5,B6=D.b62d(B2),D.b62d(B3),D.b62d(B4);B7=U(3,-1,R);A3=[1]
		for m in C(5):A3.append(A3[-1]*B5%R)
		Aj=[G(D.ZK_NUM[B][A]*A3[A]for A in C(6))*B7%R for B in C(6)];A4=Aj+[-B6*A%R for A in Aj];Ak=U(A4[0],-1,R);B8=[[R if A==0 else 0 for A in C(12)]]+[[-A4[A]*Ak%R-(R if-A4[A]*Ak%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];m,p[B1]=x(B8,1,1,34.)
	d=(1<<220)-1;B9=[Ax.randrange(-d//2,d//2)for A in C(11)];BA=[[d if A==0 else 0 for A in C(12)]]+[[B9[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];m,p['sq220_wc']=x(BA,1,1,34.)
	def BB(mat,k):
		B=[[F(mat[A][B])for B in C(k)]for A in C(k)];D=F(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			G=B[A][A];D*=G
			for H in C(A+1,k):
				J=B[H][A]/G
				for I in C(A,k):B[H][I]-=J*B[A][I]
		return D
	import fd_bounds as BC;Al,V,Y=BC.verify_g6_sylvester_eigs(a);T=[P(BB(a,A))for A in C(1,7)];BD=T+[T[5]*T[A-7]for A in C(7,13)]
	def A6(d12,ln,lx,q):return G(E(j,G(log2(ln[A])for A in C(A)),log2(d12)-2*(12-A)*log2(q)-G(log2(lx[A])for A in C(12-A)))for A in C(1,12))
	def q(J,ex,xm,b2,lm,st):
		H=E(A.bit_length()for A in J);I=G(A.bit_length()for A in J[:11]);Z=log2(J[11]);A,L,M,S=(H+63)//64,(ceil(1.5*H+9)+63)//64,(H+9+63)//64,(ceil(.5*H+9)+63)//64;up=[N(I)];ws=[];fx=0
		for(ix,(nu,de))in enumerate(st):
			al=log2(N(de)/N(nu))
			if ix==0:a=[0]+[A.bit_length()for A in J];bb=E(B,.5*(log2(b2)+H-log2(lm)))+8.
			else:pn,pd=st[ix-1];W_=log2(1./(N(pn)/N(pd)-.25));a=[0]+[K(J[A-1].bit_length(),ceil(A*(12-A)/2.*W_+A/12.*Z))for A in C(1,13)];bb=E(B,.5*(log2(b2)-log2(lm)+11.*W_))+8.
			cbb=ceil(E(1.,.5*(log2(4.*b2)-log2(lm))+8.));cb=(cbb+63)//64;X=(ceil(bb)+63)//64;D_=[0]+[(a[A]+63)//64 for A in C(1,13)];U_=[0]+[(ceil(a[A]+bb)+63)//64 for A in C(1,13)]
			dv=lambda u,dd:K(12*u*dd,(17*E(1,u-dd+1)*dd+68*E(1,u-dd+1)+8*u+8*dd+60)if dd>=2 else(19*E(1,u-dd+1)+8*u+68));vc=109 if ceil(bb)<=127 and cbb<=127 else 60*X*cb
			def sw(j):
				am=E(a[j-1],a[j],a[j+1]);ub=E(ceil(a[j]+bb),ceil(a[j+1]+bb))
				return 116 if am<=64 and ub<=191 else 207 if am<=128 and ub<=191 else 44*E(U_[j],U_[j+1])*D_[j]
			f=E(G(dv(U_[A],D_[A])+vc+G(5*X*D_[m]for m in C(1,A))for A in C(1,k+1))for k in C(1,12));f1=dv(U_[1],D_[1])+vc;fc=G(8*D_[A]+8 for A in C(1,11));g=E(12*D_[A]*D_[A]+(11-A)*sw(A)+22*D_[A]+(35 if E(a[A-1],a[A],a[A+1])<=128 and E(ceil(a[A]+bb),ceil(a[A+1]+bb))<=191 else 0)for A in C(1,12));lv=15*E(D_[A]*D_[A]for A in C(1,12));cs=f+fc+g+2*lv;fx+=10*f+f1+11*lv+6188*D_[12]*D_[12];ws.append((cs,al,cs/al))
			if ix<len(st)-1:W_=log2(1./(N(nu)/N(de)-.25));up.append(E(xm,G(K(J[A-1].bit_length(),A/12.*Z+A*(12-A)/2.*W_)for A in C(1,12))))
			else:up.append(xm)
		wm=[];cr=B
		for(cs,al,w_)in ws:cr=E(cr,w_);wm.append(cr)
		Q_=ceil(fx+G(wm[r]*E(B,up[r]-up[r+1])+ws[r][0]for r in C(len(st))))+ex;sm_=G(ceil(E(B,up[r]-up[r+1])/ws[r][1])for r in C(len(st)));return Q_,ceil(log2(Q_)*1e2)/1e2,H,sm_,[A,L,M,S]
	Am=E(a[A][A]for A in C(6));An=[A**(2*B)*T[B-1]for B in C(1,7)]+[A**12*T[5]*b**(B-6)*T[B-7]for B in C(7,13)];Ao=[d*d*BD[A-1]for A in C(1,13)];BE=[((1<<59)-1)**2]*12;BF=[1764**A*T[A-1]for A in C(1,7)]+[1764**6*T[5]*1000**(A-6)*T[A-7]for A in C(7,13)];i=S.isqrt(1<<127);Ap=[i*i*BF[A-1]for A in C(1,13)];s9=((11,40),(9,10));sp=((3,8),(1,2),(5,8),(11,16),(3,4));sb2=((3,4),(24,25));A8,A9,BG,BI,BJ=q(An,0,A6(An[11],o(V+[b*A for A in V]),o(Y+[b*A for A in Y],reverse=O),A),ceil(6*A*A*E(Y)+b*Am),N(K(V)),s9);AA,AB,BQ,BK,BL=q(Ao,0,A6(Ao[11],o(V+V),o(Y+Y,reverse=O),d),ceil(d*d*E(Y)+Am),N(K(V)),s9);r,s,BR,BS,BT=q(BE,13828,B,((1<<59)-1)**2+1,1.,sp);t,u,BU,BM,BN=q(Ap,0,A6(Ap[11],o([1000*A for A in V]+[1764*A for A in V]),o([1000*A for A in Y]+[1764*A for A in Y],reverse=O),i),3528*i*i*Am,1e3*K(V),sb2);_dp59=(1<<59)-1;_bp59=[[_dp59 if B==0 else 0 for B in C(12)]]+[[Ax.randrange(-_dp59//2,_dp59//2)if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];_,_ps=bareiss_lll_12d(_bp59,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,3,8,sp[1:]);_ps_ok=_ps[AK]and _ps[AG]and _ps[AF]==0 and _ps['swap_back_sr_updates']==0;Aq=Al and BG==H['max_d_bits']and A8<=2.**A9 and A9<=35.25 and A8<=FIX_LLL and AA<=2.**AB and AB<=30.23 and AA<2**36 and r<=2.**s and s<=23.50 and r<=PAIR_SETUP and t<=2.**u and u<=28.13 and t<2**28.13 and _ps_ok;BO=Aq and H[AK]and H[AG]and H[AF]==0 and H['swap_back_sr_updates']==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and y and W(A[AK]and A[AG]and A[AF]==0 and A['swap_back_sr_updates']==0 and A[AC]and A[AL]and A[Ac]<28. for A in p.values());return Q(ok=BO,zero_float_lll=O,unified_delta='9/10',input_uniform_wc=O,input_uniform_wc_proved=Aq,g6_lambda_min_gt_50k=Al,univ_boot_wc_ir_int=A8,univ_boot_wc_ir_log2=A9,univ_boot_s_max=BI,univ_boot_limbs=BJ,univ_sq220_wc_ir_int=AA,univ_sq220_wc_ir_log2=AB,univ_sq220_s_max=BK,univ_sq220_limbs=BL,univ_pair_setup_p59_ir_int=r,univ_pair_setup_p59_ir_log2=s,pair_setup_budget_log2=I(log2(PAIR_SETUP),3),pair_setup_p59_proved=r<=PAIR_SETUP and s<=23.50 and _ps_ok,univ_lat_b2_p61_ir_int=t,univ_lat_b2_p61_ir_log2=u,univ_lat_b2_p61_s_max=BM,univ_lat_b2_p61_limbs=BN,lat_b2_p61_proved=t<2**28.13 and u<=28.13,inductive_sr_inv_ok=O,all_step_lam_tracked=O,swap_back_sr_zero_ok=O,boot_p6=H,special_q_live=p)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;V=random.Random(seed);H=(1<<64)-1;b=S.gcd
	def BN(a_int,b_int,N_int,n0p):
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
	def BO(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&H,F>>64&H];I=[E&H,E>>64&H];J=[B&H,B>>64&H];A=[0,0,0]
		for K in C(2):L=G[K]*I[0]+A[0];M=L&H;R=L>>64;N=G[K]*I[1]+A[1]+R;S=N&H;T=A[2]+(N>>64);O=M*n0p&H;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&H;Q=T+(P>>64);A[1]=Q&H;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AU=AV=AW=O
	for e in C(32):
		F=V.getrandbits(318)|1<<318|1;BP=-U(F,-1,1<<64)&H;A7=V.randrange(F);A8=V.randrange(F)
		if BN(A7,A8,F,BP)!=A7*A8*U(1<<320,-1,F)%F:AU=J
		h=(1<<128)-1 if e==0 else(1<<127)+1 if e==1 else V.getrandbits(126)|1<<126|1;BQ=-U(h,-1,1<<64)&H;Ap=V.randrange(h);i=V.randrange(h)
		if BO(Ap,i,h,BQ)!=Ap*i*U(1<<128,-1,h)%h:AV=J
		f,M=A7|1,A8;AX=0
		while M>0:
			AX+=1
			if M&1==0:M>>=1
			else:
				if f<M:f,M=M,f
				if f==M:break
				f,M=M,f-M>>1
		if f!=b(A7|1,A8)or AX>640 or AX*138.+3e1>lehmer_gcd_ir(320):AW=J
	Aq=279;Ar=47<=mul_L(2)and Aq<=mul_L(5)and W(22*A*A+32*A+21<=mul_L(A)for A in C(6,101))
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
	BR=[A for A in C(2,180)if A9(A)];BS=[A**P(log(180)/log(A))for A in BR];AD=30;BT=[A for A in C(1,AD//2)if b(A,AD)==1]
	def At(arr,modN):
		C=arr;B=modN;A=b(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;E,F=0,D(C)-1
		while E+1<F:
			G=(E+F)//2;H=b(C[G],I)
			if 1<H<I:return H
			if H==1:E=G
			else:F=G
		return A if 1<A<B else 1
	Au=s=u=AY=AZ=Aa=Av=v=w=0
	for e in C(8):
		L=V.randrange(1<<16,(1<<17)-1)|1
		while not A9(L):L+=2
		X=V.randrange(1<<16,(1<<17)-1)|1
		while not A9(X)or X==L:X+=2
		Ab=V.randrange(1<<221,(1<<222)-1)|1
		while not A9(Ab):Ab+=2
		F=L*X*Ab
		for Ac in C(6,14):
			Au+=1;j=(Ac*Ac-5)%F;AE=4*Ac%F;BU=(AE-j)%F;Aw=16*j*j*j*AE%F;Ad=b(Aw,F)
			if Ad>1:
				if Ad in(L,X):
					s+=1;u+=1;Aa+=1
					if Ad==L:v+=1;w+=1
				continue
			y=U(BU,3,F)*(3*j+AE)*U(Aw,-1,F)%F;k,d=U(j,3,F),U(AE,3,F);l=[d]
			for BV in BS:k,d=AC(BV,k,d,y,F);l.append(l[-1]*d%F)
			BW=l[-1]%L==0;BX=l[-1]%X==0;BY,BZ=AA(k,d,y,F);AF={1:(k,d),2:(BY,BZ)}
			for z in C(3,AD//2):Ba,Bb=AF[z-1];Bc,Bd=AF[z-2];AF[z]=AB(Ba,Bb,k,d,Bc,Bd,F)
			Ae,Af=AC(AD,k,d,y,F);AG,AI=AC(6,Ae,Af,y,F);Ax,Ay=AC(5,Ae,Af,y,F);m=1;Ag=[1]
			for e in C(6,55):
				for z in BT:Be,Bf=AF[z];m=m*(AG*Bf-AI*Be)%F
				Ag.append(m);Bg,Bh=AB(AG,AI,Ae,Af,Ax,Ay,F);Ax,Ay,AG,AI=AG,AI,Bg,Bh
			g=BW or m%L==0;AJ=BX or m%X==0
			if not(g or AJ):continue
			s+=1
			if g:v+=1
			if g and AJ:AY+=1
			AK=At(l,F)
			if AK in(L,X):
				u+=1;Aa+=1
				if g and(AK==L or b(l[-1],F//AK)==L or b(m,F//AK)==L):w+=1
				if g and AJ:AZ+=1
			else:
				Ah=At(Ag,F)
				if Ah in(L,X):
					u+=1;Av+=1
					if g and(Ah==L or b(Ag[-1],F//Ah)==L):w+=1
					if g and AJ:AZ+=1
	Az=u/N(E(1,s));A_=w/N(E(1,v));import model_bn254_v6 as B0;n=B0.rho_tab_1024();A0=B0.load_data()[A1];Z=set();Bi=E(A[1]for A in QBINS);Bj=E(A[2]for A in QBINS);Bk={P(A):B for(A,B)in A0[As].items()}
	for(B1,Bl,B2,Bm,Bn,Bo,Bp,Bq,e)in A0[AH]:
		Ai=N(Bm);AL=59.+Bn*(Ai-59.)/c if Ai>59. else 59.;Br=log2(Bk[Bq]);B3=(Bl+Br)/12.;Bs=ceil(DF*B3+Bi-(B1 if B2==Y else B));Bt=ceil(12.*B3+LOG2U6+Bj-(B1 if B2==R else B));B4=ceil(Bo*AL+Bp*Ai);Bu=ceil(B4+A3);Z.add((59.,Bs));Z.add((59.,Bt))
		if AL>59.+1e-09:Z.add((I(AL,4),B4));Z.add((I(AL,4),Bu))
	Bv,Bw,C5,e=A0[BH];Bx,By=A0['ea'];B5=(Bv-59.)/c;Bz=I(59.+Bx*B5,4);B_=I(59.+Bw*B5,4);Z.add((Bz,ceil(A0[Cr]['ng_hi'])));Z.add((B_,By));o=N(A6);AM=0;Aj=O;B6=log2(AS);A2=.05;B7=D(n);B8=A5/T;Ak=P;AN={}
	for(p,C0)in a(Z):
		e,q,i,B9,BA=C_(p,C0,t,n)
		if B9 and B9>q:Aj=J
		AO=E(1,P(ceil((p-16.)/A2)));AP=p,q,i,BA
		if AP in AN:
			if AN[AP]<o:o=AN[AP]
			AM+=AO;continue
		BB=sqrt(q);C1=2./(BB*log(BB));BC=A/log2(q);BD=AT/BA;A4=N(A6)
		for BE in C(0,AO,20):
			BF=K(AO,BE+20);C2=x(K(p,16.+BF*A2),q,i,n,J)*BD
			for C3 in C(BE,BF):
				Al=16.+C3*A2;BG=p if Al+A2>p else Al+A2;BI=(Al-B6)*BC;BJ=(BG-B6)*BC;Am=BI-2. if BI>3. else A
				if Am<=A:BK=A
				else:BL=Ak(Am*B8);BK=n[BL]if BL+1<B7 else A/factorial(Ak(Am))
				if BJ<=A:An=A
				else:Ao=BJ*B8;r=Ak(Ao);An=n[r+1 if Ao>r else r]if(r+1 if Ao>r else r)<B7 else B
				AQ=A-BK/(An if An>1e-300 else 1e-300)*C1
				if AQ<B:AQ=B
				AR=C2*AQ
				if AR<1.05:AR=x(BG,q,i,n,J)*AQ*BD
				if AR<A4:A4=AR
		AN[AP]=A4
		if A4<o:o=A4
		AM+=AO
	BM=Aj and o>=A and D(Z)>=40 and AM>=50000;C4=AU and AV and AW and Ar and s>=45 and AY>=15 and v>=40 and Az>=.85 and A_>=.85 and BM;return Q(ok=C4,mont5_32_exact_ok=AU,mont2_32_exact_ok=AV,lehmer32_exact_ok=AW,cios5_exact_ir=Aq,mont5_budget_ir=MONT5,all_L_5_100_below_budget=Ar,suyama12_curves=Au,suyama12_smooth_hits=s,suyama12_isolated_single_prime=u,suyama12_multi_factor_hits=AY,suyama12_multi_factor_split=AZ,suyama12_p1_hits=v,suyama12_p1_isolated=w,suyama12_p1_cond_iso_rate=I(A_,4),suyama12_s1_iso=Aa,suyama12_s2_iso=Av,suyama12_per_curve_cond_iso_rate=I(Az,4),ecm_1rung_t2_ok=BM,ecm_1rung_targets=D(Z),ecm_1rung_intervals_checked=AM,ecm_1rung_min_iv_ratio=I(o,6),ecm_1rung_w_le_b1=Aj)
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
	R=bare;import re;t=re.compile(r'^\s+[a-z]\w*\b');J={};L=H;O=1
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
	AP=M.desc_apply_ceiling();V,X=J.get('desc_zero16',-1),J.get('desc_scan8_u8',-1);Y=J.get('desc_sieve_hit8',-1)/8/AP['unroll'];b=M.C_LAT_LEAF+M.PT_FB_EXC;c=V>0 and X>0 and V/256.<=ZERO and X/64.<=SCAN;d=Y>0 and AP['fits'] and b<=SIEVE_HIT;h=E(N(A[1])for A in M.load_data()[A1][AH]);j=6.*h*45.*mul_L(E(4,ceil(h/64.)));k=j<IDEAL;l=R[AR]<=PAIR_SETUP;m=R[AQ]<=FIX_LLL;T=1<<K(OMEGA_BITS,24);F=bytearray([1])*(T+1);F[0]=F[1]=0
	for B in C(2,S.isqrt(T)+1):
		if F[B]:F[B*B::B]=bytes(D(C(B*B,T+1,B)))
	I=T+1
	while any(I%A==0 for A in C(2,S.isqrt(I)+1)):I+=1
	def u(nb):
		A=0;B=I
		while B<1<<nb:B*=I;A+=1
		return A
	Z=Q(Al);n=OMEGA_BITS<=24 and G(F)<=BL and D(Z)>=40 and W(B>=u(A[1])for(A,B)in Z.items());o=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and AN==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=AO);return Q(ok=q(c and d and k and l and m and n and o),switches_on=Q(HIT=p,SCANZERO=r,PAIR=AN,IDEAL=s,FIXB=v,OMEGA=w),switches_match_constants=o,scan_zero=Q(ok=q(c),scan=SCAN,scan_typed=f,counted_scan_ops_per_64_cells=X,zero=ZERO,zero_typed=g,counted_zero_ops_per_256_cells=V),sieve_hit=Q(ok=q(d),used=SIEVE_HIT,typed=e,counted_emit_ops=Y,ceiling=AP,unaccelerated_leaf_price=b),ideal=Q(ok=q(k),used=IDEAL,typed=i,worst_case=j),pair_setup=Q(ok=q(l),used=PAIR_SETUP,typed=z,proved_ir=R[AR]),boot_lll=Q(ok=q(m),used=FIX_LLL,typed=A0,proved_ir=R[AQ]),omega=Q(ok=q(n),bits=OMEGA_BITS,typed_bits=AO,primes_up_to_2_bits=G(F),tdiv_primes_charged=BL,smallest_prime_entering_ecm=I,ecm_targets_checked=D(Z)))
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
def verify_boot_gate_knapsack(desc,desc_data):
	AE=desc_data;I=desc;from itertools import combinations_with_replacement as Ao;s=I['boot_knap'];Ap=s['params'];e=[M(A)for A in s['rows']];AV,Aq,v,_=AE[BH];AW,A1=AE['ea'];AX=AE[AH];g=N(K(A[0]for A in AX));A3=(AV-g)/c;A6=g+AW*A3;r=g+Aq*A3;h=N(AV);AY=Ap==Q(LB=g,x_ea=A6,nA=r,nB=h,kA=v,tau=A1)and I['lb']==g;AZ=e==a((A[0],A[1])for A in AX if A[2]==R)and e[0][0]==g and W(e[A][1]==e[A+1][0]for A in C(D(e)-1))and e[-1][1]>=h;A7=lambda vs,lim:E([B for((A,C),B)in X(e,vs)if A<lim-1e-09]+[B]);AF=lambda vs:v*A7(vs,r)+A7(vs,h);AG,AI,Ac=s[Cq],s[Cp],s[Co];Ad=abs(I[A4]-AF(AG)-I.get('bbw',B))<=1e-12*E(A,I[A4])and abs(I[A2]-AF(AI)-I.get('bbp',B))<=1e-12*E(A,I[A2])and abs(I[AD]-AF(Ac)-I.get('bbc',B))<=1e-12*E(A,I[AD])
	def y(rs,cfg,vs,val,xe,na,nb_,k,ta,fl,bm=H,t2=H,bm1=H,t15=H):K=bm1;C=na;I=cfg;B=floor if fl else N;J=[rs[A]for A in I['A']];A=rs[I[m]]if I[m]is not H else H;L=G(0 if A<xe else B(A)for(A,C)in J)+(B(E(A[0],C))if A else 0)<=B(ta);M=bm is H or G(0 if A<bm else B(A)for(A,C)in J)+(0 if not A or E(A[0],C)<bm else B(E(A[0],C)))<=B(t2);O=K is H or G(0 if A<K else B(A)for(A,C)in J)+(0 if not A or E(A[0],C)<K else B(E(A[0],C)))<=B(t15);return D(J)<=k and W(A<C for(A,B)in J)and(A is H or A[1]>C and A[0]<nb_)and L and M and O and G(F(vs[A])for A in I['A'])+(F(vs[I[m]])if A else 0)==val
	def t(rs,vs,xe,na,nb_,k,ta,fl,bm=H,t2=H,bm1=H,t15=H):
		K=bm1;B=na;M=[F(A)for A in vs];D=1
		for O in M:D=D*O.denominator//S.gcd(D,O.denominator)
		Q=[P(A*D)for A in M];I=floor if fl else N;A=lambda a,lo:0 if lo is H or a<lo else I(a);a=[(A(C,xe),A(C,K),A(C,bm),D)for((C,E),D)in X(rs,Q)if C<B];b=[(A(E(C,B),xe),A(E(C,B),K),A(E(C,B),bm),F)for((C,D),F)in X(rs,Q)if D>B and C<nb_]+[(0,0,0,0)];ta=I(ta);R=I(t15)if K is not H else 10**9;T=I(t2)if bm is not H else 10**9;L=0
		for c in C(k+1):
			for J in Ao(a,c):
				U=G(A[0]for A in J);V=G(A[1]for A in J);W=G(A[2]for A in J)
				if U<=ta and V<=R and W<=T:
					Y=G(A[3]for A in J)
					for(d,e,f,Z)in b:
						if U+d<=ta and V+e<=R and W+f<=T and Y+Z>L:L=Y+Z
		return F(L,D)
	AJ=AK=AL=O;Ae={};u=D0
	for(Ar,A8,Af,A9,AM)in(('w',AG,I[Ab],I[A4],I.get('bbw',j)),('phi',AI,I[Aa],I[A2],I.get('bbp',j)),('c_det',Ac,I['c_det_one'],I[AD],I.get('bbc',j))):Ag,Ah=(g+BOOT_KM*A3,BOOT_TAU2)if BOOT_2GATE_ON else(H,H);As=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>AW and BOOT_KM1<BOOT_KM and BOOT_TAU15>BOOT_TAU2;Ai,Aj=(g+BOOT_KM1*A3,BOOT_TAU15)if As else(H,H);U,f=u(e,A8,g,A6,r,h,v,A1,Ag,Ah,Ai,Aj);AJ&=abs(Af-((K(BM(U),A9-AM)if s['on']else A9-AM)+AM))<=1e-12*max(A5,abs(Af));AK&=y(e,f,A8,U,A6,r,h,v,A1,O,Ag,Ah,Ai,Aj);AL&=U<=F(v)*F(A7(A8,r))+F(A7(A8,h));Ae[Ar]=Q(bound=N(U),worst_row=A9,ratio=N(U)/A9,A_rows=[e[A]for A in a(f['A'])],B_row=e[f[m]]if f[m]is not H else H)
	AN=[A for A in C(D(e))if e[A][0]>=160];Ak=[e[A]for A in AN];i=[(5*A,5*A+5)for A in C(7)];w=[4.,2e1,7.,3e1,1e2,3.,4e1];Al=[(Ak,[AG[A]for A in AN],162.,r,h,4,660),(Ak,[AI[A]for A in AN],162.,r,h,4,580),(i,[4.,A,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(i,[4.,A,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(i,w,5.,2e1,3e1,3,41),(i,w,5.,2e1,3e1,3,33),(i,[.25]*7,3.,18.,3e1,3,41)];AA=AB=AO=O
	for(Y,b,T,L,V,Z,d)in Al:U,f=u(Y,b,Y[0][0],T,L,V,Z,d);AA&=U==t(Y,b,T,L,V,Z,d,J);AB&=y(Y,f,b,U,T,L,V,Z,d,J);AO&=U<u(Y,b,Y[0][0],T,L,V,Z,Z*L+V)[0]or b[0]==.25
	for(k,l,n,o)in((15.,25.,1e1,33.),(18.,22.,12.,35.),(15.,2e1,H,H)):U,f=u(i,w,j,5.,2e1,3e1,3,41,k,l,n,o);AA&=U==t(i,w,5.,2e1,3e1,3,41,O,k,l,n,o)and U>=t(i,w,5.,2e1,3e1,3,41,J,k,l,n,o);AB&=y(i,f,w,U,5.,2e1,3e1,3,41,O,k,l,n,o)
	z=48;AP=[20261126]
	def p(n):AP[0]=AP[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(AP[0]>>33)%n
	def AQ(bd,a,z,q):
		A=[A for A in bd if a<=A<=z]
		if A and p(2):return A[p(D(A))]
		B=ceil(a*q);return(B+p(floor(z*q)-B+1))/q
	A0=O;AR=AS=AT=0
	for _ in C(z):
		Am=[1+p(4)for A in C(5+p(4))];AU=[0]
		for At in Am:AU.append(AU[-1]+At)
		x=[A/2. for A in AU];Y=[(x[A],x[A+1])for A in C(D(Am))];An=x[-1];V=AQ(x,An/2.+.5,An,2);L=AQ(x,.5,V-.5,2);T=AQ(x,B,L,4);Z=1+p(3);d=(1+p(P(Z*L+V)))/2.;b=[(p(9)if p(5)else 0)/4. for A in Y];U,f=u(Y,b,B,T,L,V,Z,d);A0&=U==t(Y,b,T,L,V,Z,d,O)and U>=t(Y,b,T,L,V,Z,d,J)and y(Y,f,b,U,T,L,V,Z,d,O);AR+=U<u(Y,b,B,T,L,V,Z,Z*L+V)[0];AS+=f[m]is not H;AT+=any(A%1!=0 for A in(T,L,V,d))
		if _<16 and L-T>=2.:n=T+(L-T)/3.;k=T+2.*(L-T)/3.;o=d*.85;l=d*.65;AC,Au=u(Y,b,B,T,L,V,Z,d,k,l,n,o);A0&=AC==t(Y,b,T,L,V,Z,d,O,k,l,n,o)and AC>=t(Y,b,T,L,V,Z,d,J,k,l,n,o)and y(Y,Au,b,AC,T,L,V,Z,d,O,k,l,n,o)and AC<=U
	A0&=AR>=z//3 and AS>=z//4 and AT>=z//4;return Q(ok=q(AY and AZ and Ad and AJ and AK and AL and AA and AB and AO and A0),params_from_stored_data_ok=AY,rows_tile_ok=AZ,worst_row_rederived_ok=Ad,dp_reproduces_exported_ok=AJ,argmax_certificate_ok=AK,bound_le_worst_row_exact_ok=AL,equals_exhaustive_enumeration_ok=AA,reduced_argmax_certificates_ok=AB,reduced_budgets_bind_ok=AO,random_instances_ok=A0,random_instances=z,random_budget_binding=AR,random_with_B_child=AS,random_fractional_edges=AT,reduced_instances=D(Al),knap_on=s['on'],gate_binds=I[Ab]<I[A4]and I[Aa]<I[A2],bounds=Ae,tau=A1,kA=v,x_ea=A6,nA=r,nB=h)