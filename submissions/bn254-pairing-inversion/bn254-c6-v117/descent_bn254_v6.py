Aw=isinstance
Au=enumerate
y=zip
o=sorted
k=map
Av=1.
j=.0
BI='phi_dag_one'
BJ='w_dag_one'
BK='c_det_one_wc'
AT='univ_boot_wc_ir_int'
AU='univ_pair_setup_p59_ir_int'
AV='n_zero'
AW='two_stage_measured_ir_log2'
AZ='special_q'
Aa='measured_limb_ir_log2'
Ab='s_max_det'
Ac='t4_geom'
D9='c_vals'
DC='phi_vals'
DD='w_vals'
DE='boot_dp'
Ad='OMEGA_BITS'
Aj='FIX_LLL'
Ak='PAIR_SETUP'
Al='SIEVE_HIT'
BM='phi_dag_one_wc'
BN='w_dag_one_wc'
AG='c_tail_z6'
AI='obs_within_uniform'
A7='exact_div_errors'
A8='inductive_sr_inv_ok'
A9='monotone_d_ok'
AL='two_stage_ok'
CA='primes16'
AJ=divmod
n='little'
u='fano_v_over_m'
l='swaps'
CB='boot'
AA='inf'
AB=complex
A1='descent'
B2='cells'
m='B'
h='mean'
Ae='rec'
Af='plan59'
AO=list
q=bool
d=Au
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
F=len
B=j
A=Av
C=range
import functools as Ag,math as V,stor_bound as Ax
A2=Ag.lru_cache(H)
from math import exp,factorial as AP,floor as A3,ceil as D,log as A5,log1p as AQ,log2 as L,sqrt as A4
from fractions import Fraction as A6
import c6_adaptive as S
BO=S.psurv_iv_tab
BP=S.psurv_iv
B3=S.psurv512
def rand_below(getrandbits,n):
	B=getrandbits;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
Ay=A5(2.)
AR=2e4
T=A/1024.
DG=16
MONT5=286.
AX=16
WHEELS=30,210,2310,30030,510510
Az=.05
AY=.6
A_=110
B0=2.**29
AC=32
b=2
D1=.9
D2=2.
BY=1e1
Ah=A
BZ=.5
CC=.001
Ct=112.
DH=44
DI=6.*L(0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47)
LOG2U6=6.*L(0x44e992b44a6909f1)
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
BOOT_SG_GATES=(12,1278.),(18,1215.),(23,1133.),(41,958.),(49,857.),(62,606.),(73,466.),(78,335.)
DAG_SURV_X=A
DJ=3e1
EV=2.**27
EW=2.**26
EX=2.**70
DK=8.
EY=64.
DF=48
Ai=-.995
ALPHA_G=-.946
AH=96.
C6=.6869
c=96
t=.999
DL=24.
BOUND_CELL_Q2_ON=O
G_HI_ONE_ON=O
BQ=2.*A5(59./8.)
SIEVE_HIT=2e1
SCAN=2.
ZERO=.25
PAIR_SETUP=2.**26.2
Ba=2.**33
NORMS=2.**20
TDIV=2.**20
IDEAL=2.**26
PRIME=2.**23
p=r=s=AK=v=w=O
BL=82025.
FIX_LLL=2.**40
OMEGA_BITS=E(1,AC//2)
Am={}
e,f,g,z,i,A0,AM=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS
DESCBK_TYPED=Q(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=AM)
LAT_LLL_STAGES=(5,16),(3,8),(1,2),(5,8),(3,4),(7,8),(15,16),(24,25)
DESCBK_NEW=Q(SIEVE_HIT=6.12,SCAN=83/512,ZERO=34/1024,PAIR_SETUP=1e7,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20)
if p:SIEVE_HIT=DESCBK_NEW[Al]
if r:SCAN=DESCBK_NEW['SCAN'];ZERO=DESCBK_NEW['ZERO']
if AK:PAIR_SETUP=DESCBK_NEW[Ak]
if s:IDEAL=DESCBK_NEW['IDEAL']
if v:FIX_LLL=DESCBK_NEW[Aj]
if w:OMEGA_BITS=DESCBK_NEW[Ad]
EZ=4
Ea=328,380
DM=O
SPLIT_CUT_ON=O
CT_CUT=53.3
CT_CUT_G=53.7
BOT_LAM_SCALE=1.
BOT_R=93
BOT_SUBBINS_ON=O
B4=72,73,73,73,74,74,74,75,75,75,75,76,76,76,76,77,78,78,78,78,78,79,80,80,80,80,81,81,81,81,82,82,82,82,84,84,84,84,85,84,86,86,86,86,86,86,87,85,88,87,88,86,86,87,89,86,88
B5=74,75,75,75,76,76,77,77,77,78,78,78,79,79,79,79,80,80,81,81,82,82,82,83,83,83,84,84,84,85,85,85,85,85,86,85,85,87,85,87,88,85,87,89,87,88,88,88,89,90,88,90,88
D1_6D6D_ON=O
import exact_levels as _EL
_D1_COST_C=_EL._D1_COST_C
def _d1_sieve_ir(R,J_bits,K_sh=64):return _EL._d1_sieve_ir(R,J_bits,D1_6D6D_ON,SIEVE_HIT,SCAN,ZERO,K_sh)
def verify_d1_5d_row_cert():return _EL.verify_d1_5d_row_cert(D1_6D6D_ON,SIEVE_HIT,SCAN,ZERO)
KNAP_SC_ON=O
KNAP_SC=2
def DA(l):B=l*Ay;return l-L(B)+L(A+A/B+2./(B*B))
def mul_L(L):return 48. if L<=2 else 167. if L<=4 else MONT5 if L<=5 else 11.5*L*L+85.*L+4e1
def Bv(nbits):A=E(b,D(nbits/64.));return mul_L(A),A
def lehmer_gcd_ir(nbits):A=nbits;B=E(b,D(A/64.));return 2.*A*(23.*B+23.)+4.*B+1e1
DB=lehmer_gcd_ir
def B1(x):return 1.26*x/A5(x)if x>=17 else 7.
def B7(x):return B1(x)+2.*A4(x)
@A2
def _stage_ops(b1,b2,wheel):
	A=wheel;F=D(1.5*b1)*11;B=A
	for C in(2,3,5,7,11,13,17):
		if A%C==0:B=B//C*(C-1)
	G=B//2;E=D(b2/A)+1;H=6*(A//2+E)+3*G*E if b2>b1 else 0;return 1.1*(F+H),F,H,G,E
def _conv(a,b):
	I,J=F(a),F(b);K=[B]*(I+J-1);D=0
	while D<I and a[D]==B:D+=1
	if D==I:return K
	L=I-1
	while L>D and a[L]==B:L-=1
	E=0
	while E<J and b[E]==B:E+=1
	if E==J:return K
	M=J-1
	while M>E and b[M]==B:M-=1
	N=a[D:L+1];O=b[E:M+1];A,H=F(N),F(O)
	if A>H:N,O=O,N;A,H=H,A
	R=N[::-1];S=V.sumprod;T=D+E
	for G in C(A+H-1):P=0 if G<H else G-H+1;Q=G if G<A-1 else A-1;K[T+G]=S(R[A-1-Q:A-P],O[G-Q:G-P+1])
	return K
B8=M(a({P(I(2.**(A/2.)))for A in C(12,74)}))
AE={}
_ECM_BEST_C={}
_SQ_NORMS_CACHE={}
_SQ_BASIS_CACHE={}
@A2
def B9(b1,b2,steps=256):
	B=steps;A,G=L(b1),L(b2)
	if G<=A:return A,(),()
	D=(G-A)/B;H=M((A+D*B,A+D*(B+1),A5((A+D*(B+1))/(A+D*B)))for B in C(B));E=[j]*(B+1)
	for F in C(B-1,-1,-1):E[F]=E[F+1]+H[F][2]
	return A,H,M(E)
An={}
def BB(b1,b2,steps):
	C=steps;D=b1,b2,C;A=An.get(D)
	if A is H:
		E,B,F=B9(b1,b2,C)
		if B:A=E,M(A for(A,B,B)in B),M(B for(A,B,A)in B),M(B for(A,A,B)in B),F
		else:A=E,(),(),(),F
		An[D]=A
	return A
def x(fbits,b1,b2,rt,hi=J,steps=256):
	P=rt;g=fbits;h=hi;i=I(g,6),b1,b2,h;R=AE.get(i)
	if R is not H:return R
	J=g-L(AX);M,N,O,c,d=BB(b1,b2,steps);S=F(P);U=J/M;j=V.sumprod
	if h:
		W=A3
		if U<=A:E=A
		else:X=W(U/T);E=P[X]if X+1<S else A/AP(W(U))
		if O:
			Y=A/(M*T);Z=F(O);Q=J-M
			if O[0]>=Q:E+=d[0]
			else:
				G=Z if O[-1]<Q else Ao(Q,O);e=M*T*(S-1)
				if J-O[0]<e:E+=j(k(P.__getitem__,k(W,k(AS.mul,k(AS.sub,B6.repeat(J),O[:G]),B6.repeat(Y)))),c[:G])
				else:
					for a in C(G):b=J-O[a];l=W(b*Y);E+=(P[l]if l<S else A/AP(W(b/M)))*c[a]
				if G<Z:E+=d[G]
	else:
		f=D
		if U<=A:E=A
		else:X=f(U/T);E=P[X]if X+1<S else B
		if N:
			Y=A/(M*T);e=M*T*(S-1);Z=F(N);Q=J-M
			if N[0]>=Q:E+=d[0]
			else:
				G=Z if N[-1]<Q else Ao(Q,N)
				if J-N[0]<=e:E+=j(k(P.__getitem__,k(f,k(AS.mul,k(AS.sub,B6.repeat(J),N[:G]),B6.repeat(Y)))),c[:G])
				else:
					for a in C(G):
						b=J-N[a]
						if b<=e:E+=P[f(b*Y)]*c[a]
				if G<Z:E+=d[G]
	R=K(E,A-1e-15);AE[i]=R;return R
import bisect as BC,operator as AS,itertools as B6
def Ao(PF,arr):return BC.bisect_left(arr,PF)
def BD(fbits,b1,rt):J=fbits-L(AX);C=J/L(b1);H=F(rt);G=E(C-2.,A);K=A if G<=A else rt[A3(G/T)]if A3(G/T)+1<H else A/AP(A3(G));M=A if C<=A else rt[D(C/T)]if D(C/T)<H else B;I=A4(b1);return E(B,A-K/E(M,1e-300)*2./(I*A5(I)))
def modinv_ir(nbits):A=nbits;B=E(1,D(A/64.));return 2.*A*(48.*B+41.)+1e1*B+1e1
Ap={}
@A2
def BE(nbits,b_min=AC,l_min=b):
	c=l_min;U=P(D(nbits))-1;J=E(1,P(b_min)-1);b=J,c;K=Ap.get(b)
	if K is H or F(K)<=U:
		I=E(U,1400)
		def g(b):A=E(c,b+63>>6);return mul_L(A),lehmer_gcd_ir(b),modinv_ir(b),2*b+20+63>>6,A
		V=[g(A)for A in C(I+2)];N=[B]*(I+1);O=[B]*(I+1);Q=[B]*(I+1);R=[0]*(I+1);S=[0]*(I+1)
		for A in C(I+1):
			if A<J:N[A],O[A],Q[A],R[A],S[A]=V[E(1,A+1)];continue
			d=A+1;W,X,Y,Z,a=V[d];e=A-J
			if e>=J:
				f=[J]
				for h in C(1,(d>>5)+2):
					T=h<<5
					for L in(T-11,T-10,T-1,T):
						if J<L<=e:f.append(L)
				for L in f:
					i,j,k,l,m=V[L+1];M=A-L;G=i+N[M]
					if G>W:W=G
					G=j+O[M]
					if G>X:X=G
					G=k+Q[M]
					if G>Y:Y=G
					G=l+R[M]
					if G>Z:Z=G
					G=m+S[M]
					if G>a:a=G
			N[A],O[A],Q[A],R[A],S[A]=W,X,Y,Z,a
		K=[(N[A],O[A],Q[A],R[A],S[A])for A in C(I+1)];Ap[b]=K
	return K[E(0,U)]
AD=[]
@A2
def BF(F,A):
	C,D,G,K=AD;B=E(C(F)/N(F),C(A)/N(A));H=D(G,F);I=D(G,A+1)
	if H<I:
		J=E(K[H:I])
		if J>B:B=J
	return B
@A2
def Aq(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;B=mul_tree
	if not AD:import model_bn254_v6 as F,bisect as I;G=o((A,F.ntt3_F(A)/N(A))for B in C(2,54)for A in((1<<B)+1,(3<<B-1)+1));AD.extend((F.ntt3_F,I.bisect_left,[A for(A,B)in G],[A for(B,A)in G]))
	Q,R,S,T=AD;J=N((d+1)*(d+1))*(B+8.*A+12.);H=2*(d+1)*D((2*nb+20)/64.);M=2*(d+1)*D((2*AC+20)/64.);assert 1<<E(2,D(L(H)))<1<<54 and d+2<=1<<20;O=BF(M,H);P=2*(d+1)*s_sum_max*(O+2e1)+(2*d+1)*(2.*B+2e1*A);return K(J,P)
@A2
def AN(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;C=s_sum_max;D=mul_tree
	if d<=1:return B
	E=d//2;return AN(E,nb,D,C,A)+AN(d-E,nb,D,C,A)+Aq(d-E,nb,D,C,A)
Ar={}
def BG(A,d):
	J=A,d;C=Ar.get(J)
	if C is not H:return C
	O=[]
	for F in WHEELS:
		if F>A:break
		P,P,P,G,B=_stage_ops(A,d,F);Q=D(L(E(2,G)));I=K(G,B);R=D(E(G,B)/N(I));S=1+D(B/N(I));T=D(L(E(2,B)));O.append((F,F//2+B,G,B,Q,I,R,S,T))
	C=M(O);Ar[J]=C;return C
As={}
@A2
def BH(A,d,G,D,V,n,h,W,F,X):
	E=N(AA);K=0;L=6.*D+6.*X;T=3.*D+X;U=4.*D;O=A,d,G,D,h,W;B=As.get(O)
	if B is H:Y=D+4.*W;B=M((E,F,H,I,J,B,K,L,1.15*(C+B*(3.*C+4.*M+A*Y)))for(E,F,H,I,J,A,B,K,L)in BG(A,d)for C in(AN(A,G,D,h,W),)for M in(Aq(A,G,D,h,W),));As[O]=B
	for(Z,P,I,C,J,e,a,b,c)in B:
		Q=1.15*(P*L+I*C*T)+(C+2*J*F)*V;R=1.15*(P*L+(I+C)*U)+a*n+2.*J*F*V+c+(C+3.*F*I)*D+(1+(2*b+1+2*J)*F)*V;S=R if R<Q else Q
		if S<E:E=S;K=Z
	return E,K
At={}
AF={}
def DN(fbits,nbits,success,rt):
	G=I(N(fbits),6),P(D(nbits)),N(success),OMEGA_BITS;a=_ECM_BEST_C.get(G)
	if a is not H:return a
	K=I(G[0]+Az,4);L=G[1];l=32*D((2*L+20)/64.)-10;c,d,m,n,e=BE(L,AC,b);o=E(b,D(L/64.));p=mul_L(o);M=L//OMEGA_BITS;Am[G]=M;q=(2.*A_*(L+M)+8./3.*M*L)*p;O=2*M*B0+q;f=12.*e+12.*M;g=AQ(-G[2]);T=H;C=N(AA);W=id(rt)
	for A in B8:
		r=B7(A);Q=1.1*D(1.5*A)*(11.*c+1e1*f)+r*d+(64.*c+d if AX==16 else B)
		if Q+O>=C:continue
		h=K,A,W;R=At.get(h)
		if R is H:R=At[h]=BD(K,A,rt)
		if R<=B:continue
		i=K,A,A*3000,W;X=AF.get(i)
		if X is H:X=AF[i]=x(K,A,A*3000,rt,J)
		j=X*R*AY
		if j<=1e-12 or D(g/AQ(-j))*Q+O>=C:continue
		for U in(1,3000,1000,500,300,200,100,50,30,10):
			S=A*U;k=K,A,S,W;Y=AF.get(k)
			if Y is H:Y=AF[k]=x(K,A,S,rt,J)
			V=Y*R*AY
			if V<=1e-12:
				if U==1:continue
				break
			Z=D(g/AQ(-V))
			if Z*Q+O>=C:
				if U==1:continue
				break
			if U==1:
				F=Z*Q+O
				if F<C:C=F;T=F,A,S,0,V
			elif A>=WHEELS[0]:
				s,t=BH(A,S,l,c,d,m,n,e,M,f);F=Z*(Q+s)+O
				if F<C:C=F;T=F,A,S,t,V
	_ECM_BEST_C[G]=T;return T
def Eb(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=H,tau2=H,b_mid1=H,tau15=H):import fd_bounds as A;return A.boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid,tau2,b_mid1,tau15)
def CD(x):A=N(x);return V.nextafter(A,V.inf)if A6(A)<x else A
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B,lf_main=64.,lg_main=64.):
	A8=P(I(10*CT_CUT));A8G=P(I(10*(CT_CUT_G if SPLIT_CUT_ON else CT_CUT)))
	Bb='ecm';w=_b3;CE=pbits_fn;Bc=rho_fn;AT=desc_data;J=59.;Ec=6;Z={P(A):B for(A,B)in AT[B2].items()};CF=AT['omitted_law'];DO=AT['base_prim_c6'];Ed=AT[Af];DP=M(AT[CB]);Ee=M(AT['ea']);i=getattr(Bc,'__globals__',{}).get('rho_tab_1024',lambda:[Bc(A*T)for A in C(32770)])()
	def Ef(u):
		if u<=A:return A
		C=D(u/T);return i[C]if C<F(i)else B
	def Eg(u):
		if u<=A:return A
		B=A3(u/T)
		if B+1>=F(i):return A/AP(A3(u))
		return i[B]
	def Fo(rem,base):C=D(rem/(base*T));return A if C<=0 else i[C]if C<F(i)else B
	def CG(u,t):A=Bc(u);return Bc(u-t)/A if A>B else B
	def AI(fbits,nbits,success=.999):return DN(fbits,nbits,success,i)[0]
	def A7(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return AI(A,nbits,success)if A>lo_bits+1e-09 else B
	@A2
	def Eh(fbits,nbits,logS):
		F=nbits;G=E(1,D(F/64.));I=CE(0,fbits,A);O=E(0,K(D(L((D(I/64.)+1)/G)),P(logS)));B,J=H,0
		for M in C(0,O+1):
			N=gbatch_cost_fn(I,leaf=G,L=M)
			if B is H or N<B:B,J=N,M
		return B+DB(F)+12.*Bv(F)[0],J
	def B7(fbits,nbits,Ns):B=E(Ns,A);C,D=Eh(fbits,nbits,L(B));return C*(A+2.**D/E(Ns,1e-300))
	def Ei(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(D(x-6.+.53)))
	@Ag.lru_cache(128)
	def DQ(n,base,iA,mesh,kmax=DG):
		F=mesh;G=base;D=(n-G)/F;K=[AQ(D/(G+A*D))if A<iA else B for A in C(F)];L=[AQ(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@Ag.lru_cache(4096)
	def Ej(m,base,n,iA,mesh,alpha,kmax=DG):
		I=kmax;E=base;X,J=DQ(n,E,iA,mesh,I);R=[[B,B]for A in C(I+1)];Y=F(i)
		for((G,H),L)in X.items():
			N=G+H;S=K(F(L)-1,P(A3((m-N*J-N*E)/J)))if J>0 else F(L)-1
			if S<0:continue
			Z=(m-N*E+alpha)/(E*T);a=J/(E*T);U=B
			for O in C(S+1):
				if L[O]:Q=D(Z-O*a);U+=L[O]*(A if Q<=0 else i[Q]if Q<Y else B)
			R[G][H]=U
		V=[[B,B]for A in C(I+1)]
		for H in C(2):
			W=B
			for G in C(I+1):W+=R[G][H];V[G][H]=W
		return M(M(A)for A in V)
	def B8(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=D(m)
		if n<=A:return Ef((m+C)/A)
		E=Ej(m,A,n,iA,mesh,C,kA);return E[kA][0]+(E[kA][1]if kB else B)
	@Ag.lru_cache(4096)
	def Ek(m,base,n,iA,kA,kB,mesh,alpha):
		J=alpha;C=base;m=A3(m)
		if n<=C:return Eg((m+J)/C)
		R,D=DQ(n,C,iA,mesh,kA);L=B;S=F(i);M=A/(C*T);U=D*M
		for((N,O),G)in R.items():
			if N>kA or O and not kB:continue
			Q=N+O;H=m-Q*C
			if H<0:continue
			V=K(F(G)-1,P(H/D))if D>0 else F(G)-1;W=(H-Q*D+J)*M
			for(X,I)in d(G[:V+1]):
				if I:E=W-X*U;L+=I if E<=1024. else I*(i[P(E)]if P(E)+1<S else A/AP(P(E*T)))
		return K(L,A)
	def AJ(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*B3(A3(m),base,T,512))
	El=E(B,CF[Y][3]+CF[R][3]-A);Aj=El*DO
	def Bd(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(A3((slack-A-m/128.)*EZ));F,H,I,K=CF[side];C=lambda xg:Ek(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-Ea[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(B8(m,jb,n,iA,kA,kB,c,B)*F)
	def Em(nf,ng,n,iA,kA,kB,slack):C=slack;F=Bd(Y,D(nf),n,iA,kA,kB,Ai,C);G=Bd(R,D(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-F-G)*Aj
	@A2
	def g(u4,u_main,bskip=B,a0=200,a1=590,lm=64.,jb=J,ac=H):
		H_=bskip;L=u4/4.;F=B;ac_=A8 if ac is H else ac
		for D in C(a0,a1):
			I=D/1e1;E=I+.1;M=2.**(log2_rels-E)*Ec*CG(u_main,E/lm);l_=M*(A-peel_h)*BOT_LAM_SCALE;G=A if G_HI_ONE_ON and D>=ac_ else(A if l_<=B else max(.005,min(A,2./(l_*l_))))
			if H_>B and D>=ac_:G=K(A,G+H_)
			F+=CG(L,E/jb)*A5(E/I)*G
		return F
	Ak,x=nf_main/lf_main,ng_main/lg_main
	def En(nf,ng):return(g(D(4.*nf/J),Ak,B,200,590,lf_main,J,A8)if nf else B)+(g(D(4.*ng/J),x,w,200,590,lg_main,J,A8G)if ng else B)
	Eo=2.*2.**DA(J);DR=E(A[1]for A in QBINS);DS=E(A[2]for A in QBINS);Be={};CH={};CI={};Al={};S=CT_CUT;SG=CT_CUT_G if SPLIT_CUT_ON else CT_CUT;NBOT=590-A8;NBOTG=590-A8G;B5u=B5 if F(B5)==NBOTG else((B5[0],)*(NBOTG-F(B5))+B5 if NBOTG>F(B5)else B5[-NBOTG:]);B9,BB,DT,Am,BC,CJ,BD={},{},{},{},{},{},{};BE=BOT_SUBBINS_ON and G_HI_ONE_ON and F(B4)==NBOT and F(B5u)==NBOTG;CK={Y:[],R:[]};CL={Y:[],R:[]};DU={Y:[],R:[]};DV={Y:[],R:[]};BF=B
	def DW(a_lo,a_hi,l,f):
		M=a_hi;C=a_lo;q=2.**DA(S)+2.**DA(SG);W=L(Z[l]);N=(M+W)/12.;a=(C+W)/12.;I=P=b=B
		for((T,r,s),(u,v))in X(QBINS,QBINS_LO):I+=T*B8(DF*N+r-(C if f==Y else B),S,S,0,0,0,c,Ai)*B8(12.*N+LOG2U6+s-(C if f==R else B),SG,SG,0,0,0,c,ALPHA_G);d=DF*a+u-(M if f==Y else B);e=12.*a+LOG2U6+v-(M if f==R else B);P+=DAG_SURV_X*T*AJ(d,S,AH)*AJ(e,SG,AH);b+=DAG_SURV_X*T*AJ(d,S,0)*AJ(e,SG,0)
		F=DF*N+DR-(C if f==Y else B);G=12.*N+LOG2U6+DS-(C if f==R else B);H=Z[l]*I*C6*(A-(A-t)*((F+G)/2e1))*E(B,A-g(D(4.*F/S),Ak,B,200,A8,lf_main,S,A8)-g(D(4.*G/SG),x,w,200,A8G,lg_main,SG,A8G));h=AI(S,F,t);i=AI(SG,G,t);j=NORMS+TDIV+h+i+A7(S,S,AH,t)+A7(SG,SG,AH,t)+IDEAL;k=Z[l]*(_d1_sieve_ir(l,E(S,SG))+SCAN+ZERO+(4.375+13.7/(.709*A4(l))if BOUND_CELL_Q2_ON else DL))+q*PAIR_SETUP
		if Z[l]*j<k+Z[l]*(P+I)*j:U=Bb;H*=Aj;O=Z[l]
		else:U='sieve';H*=E(B,A-Bd(Y,D(F),S,0,0,0,Ai,AH,S)-Bd(R,D(G),SG,0,0,0,ALPHA_G,AH,SG))*Aj;O=Z[l]*(P+I)
		m=NORMS+TDIV+B7(S,F,O)+B7(SG,G,O)+IDEAL;n=2.*BL*(D(E(F,G)/64.)*5.+1e1)+A7(S,S,0,t)+A7(SG,SG,0,t)+h+i;o=K(Z[l],Z[l]*(b+I));p=(Ba+Z[l]*m+o*n if U==Bb else Ba+k+O*m+o*n)+2**40;V=E(CC,(A+BZ*H/Ah)**-Ah)if H>B else A;Al[(C,M),f]=Q(how=U,R=l,mu=H,p0=V,phi_dag=V,c_det=A,W_log2=L(p/AR));return V,p,H,A
	if BE:
		for(U,Ar_,a0_)in((Y,B4,A8),(R,B5u,A8G)):
			for Bf in C(590-a0_):CM,CN,CO,CP=DW((a0_+Bf)/1e1,(a0_+1+Bf)/1e1,Ar_[Bf],U);CK[U].append(CM);CL[U].append(CN);DU[U].append(CP);DV[U].append(CO)
		for U in(Y,R):B9[U]=Am[U]=E(CK[U]);BB[U]=BC[U]=E(CL[U]);DT[U]=CJ[U]=K(DV[U]);BD[U]=A
	else:
		for U in(Y,R):CM,CN,CO,CP=DW(S if U==Y else SG,J,BOT_R,U);B9[U]=Am[U]=CM;BB[U]=BC[U]=CN;DT[U]=CJ[U]=CO;BD[U]=CP
	@A2
	def CQ(u4,u_main,bskip,f):
		nonlocal BF;M=u4/4.;F=G=H=I=B;lm_=lf_main if f==Y else lg_main;a0_=A8 if f==Y else A8G
		for A in C(590-a0_):K=(a0_+A)/1e1;L=K+.1;D=CG(M,L/J)*A5(L/K);I+=D;F+=D*CL[f][A];G+=D*CK[f][A];H+=D*DU[f][A]
		BF=E(BF,abs(I-g(u4,u_main,bskip,a0_,590,lm_,J,a0_)));return F,G,H
	def An(s,lim):return E([C for((A,B),C)in Be.items()if B==s and A[0]<lim-1e-09]+[B])
	def Ao(s,lim):return E([C for((A,B),C)in CH.items()if B==s and A[0]<lim-1e-09]+[B])
	def Ap(s,lim):return E([C for((A,B),C)in CI.items()if B==s and A[0]<lim-1e-09]+[B])
	for(A9,Bg,s,BG,BH,l,m,n,_)in Ed:
		assert BG<=A9 and(BG<A9 or l==0 and m==0),f"non-decreasing DAG edge at ({A9},{s})";h=N(BG);DX=L(Z[n]);Bh=(Bg+DX)/12.;DY=(A9+DX)/12.;Es=(h-J)/c if h>J else B;AA=J+BH*Es if h>J else J;CR=l*AA+m*h+AH;CS=D(l*(A6(P(J))+(A6(BH,c)*(A6(BG)-P(J))if h>J else 0))+m*A6(BG));AK=Aq=DZ=B
		for((CT,Et,Eu),(Ev,Ew))in X(QBINS,QBINS_LO):Ex=DF*Bh+Et-(A9 if s==Y else B);Ey=12.*Bh+LOG2U6+Eu-(A9 if s==R else B);AK+=CT*B8(Ex,J,h,BH,l,m,c,Ai)*B8(Ey,J,h,BH,l,m,c,ALPHA_G);Da=DF*DY+Ev-(Bg if s==Y else B);Db=12.*DY+LOG2U6+Ew-(Bg if s==R else B);Aq+=DAG_SURV_X*CT*AJ(Da,J,CR)*AJ(Db,J,CR);DZ+=DAG_SURV_X*CT*AJ(Da,J,CS)*AJ(Db,J,CS)
		AB=DF*Bh+DR-(A9 if s==Y else B);AC=12.*Bh+LOG2U6+DS-(A9 if s==R else B);Ez=A-(A-t)*((AB+AC)/2e1+2.*(l+m));E_=g(D(4.*AB/J),Ak,B,200,A8,lf_main,J,A8)+g(D(4.*AC/J),x,w,200,A8G,lg_main,J,A8G);BI=Z[n]*AK*C6*Ez*E(B,A-E_);Dc=AI(J,AB,t);Dd=AI(J,AC,t);De=NORMS+TDIV+Dc+Dd+2.*(A7(J,AA,CR,t)+(l+m)*PRIME)+IDEAL;Df=Z[n]*(_d1_sieve_ir(n,J)+SCAN+ZERO+(4.375+13.7/(.709*A4(n))if BOUND_CELL_Q2_ON else DL))+Eo*PAIR_SETUP
		if Z[n]*De<Df+Z[n]*(Aq+AK)*De:CU=Bb;BI*=Aj;Bi=Z[n]
		else:CU='sieve';BI*=Em(AB,AC,h,BH,l,m,AH);Bi=Z[n]*(Aq+AK)
		Dg=NORMS+TDIV+B7(J,AB,Bi)+B7(J,AC,Bi)+IDEAL;F0=2.*BL*(D(E(AB,AC)/64.)*5.+1e1);Dh=F0+2.*(A7(J,AA,CS,t)+(l+m)*PRIME)+Dc+Dd;Di=K(Z[n],Z[n]*(DZ+AK));F1=(Ba+Z[n]*Dg+Di*Dh if CU==Bb else Ba+Df+Bi*Dg+Di*Dh)+2**40;Dj=E(CC,(A+BZ*BI/Ah)**-Ah)if BI>B else A
		if BE:F2,F3,F4=CQ(D(4.*AB/J),Ak,B,Y);F5,F6,F7=CQ(D(4.*AC/J),x,w,R);Dk,Dl,Dm=F2+F5,F3+F6,F4+F7
		else:CV=g(D(4.*AB/J),Ak,B,A8,570,lf_main,J,A8);CW=g(D(4.*AC/J),x,w,A8G,570,lg_main,J,A8G);CX=g(D(4.*AB/J),Ak,B,570,590,lf_main,J,A8);CY=g(D(4.*AC/J),x,w,570,590,lg_main,J,A8G);Dl=CV*B9[Y]+CW*B9[R]+CX*Am[Y]+CY*Am[R];Dk=CV*BB[Y]+CW*BB[R]+CX*BC[Y]+CY*BC[R];Dm=CV+CW+CX*BD[Y]+CY*BD[R]
		F8=l*(Ao(Y,AA)+Ao(R,AA))+m*(Ao(Y,h)+Ao(R,h))+Dl;Dn=Dj+F8;Do=F1+l*(An(Y,AA)+An(R,AA))+m*(An(Y,h)+An(R,h))+Dk;Dp=A+l*(Ap(Y,AA)+Ap(R,AA))+m*(Ap(Y,h)+Ap(R,h))+Dm;Bj=A9,Bg;Be[Bj,s]=Do;CH[Bj,s]=Dn;CI[Bj,s]=Dp;Al[Bj,s]=Q(how=CU,R=n,mu=BI,p0=Dj,phi_dag=Dn,c_det=Dp,W_log2=L(Do/AR))
	DQ.cache_clear();Ej.cache_clear();Ek.cache_clear();AD,CZ,o,Fp=DP;AU,e=Ee;AV=(AD-J)/c;y=J+CZ*AV;b=J+AU*AV;import fd_bounds as AW,gc;gc.collect()
	@A2
	def F9(base,n,iA,kA,mesh,kx_i,tau_i,km_i=0,tau2_i=j,km1_i=0,tau15_i=j):A=km1_i;B=tau2_i;C=tau_i;return AW.df_3g(base,n,iA,kA,mesh,kx_i,C,A,tau15_i,km_i,B,_conv)if A else AW.df_2g(base,n,iA,kA,mesh,kx_i,C,km_i,B,_conv)
	BJ=BOOT_KM if BOOT_2GATE_ON else 0;BK=BOOT_TAU2 if BOOT_2GATE_ON else B;BM=J+BJ*AV if BJ else y;u=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>AU and BOOT_KM1<BJ and BOOT_TAU15>BK;Ca=BOOT_KM1 if u else 0;Bk=BOOT_TAU15 if u else B;Bl=J+Ca*AV if u else BM;f=BOOT_SG_ON and BOOT_2GATE_ON and BOOT_3GATE_ON and bool(BOOT_SG_GATES);Ar=[(AU,N(e))]+[(P(A),N(B))for(A,B)in BOOT_SG_GATES]if f else[];FA=AW.df_sg(J,N(AD),CZ,o,c,Ar)if f else H
	@A2
	def AX(m):
		X,E=FA if f else F9(J,N(AD),CZ,o,c,AU,e,BJ,BK,Ca,Bk);P=B;Q,L,O,Y,Z=F(i),J*T,D,V.sumprod,i.__getitem__;a,b,d,R=AS.sub,AS.mul,AS.truediv,B6.repeat
		for(S,U)in X.items():
			M=K(F(U)-1,A3((m-S*E-S*J)/E))+1
			if M<=0:continue
			H=m-S*J+ALPHA_G;A=K(M,0 if H<=j else O(H/E))
			while A>0 and(H-(A-1)*E)/L<=j:A-=1
			while A<M and(H-A*E)/L>j:A+=1
			if A<M:P+=G(U[A:M])
			if A>0:
				W=(Q-1)*L;I=0 if H<=W else K(A,A3((H-W)/E))
				while I>0 and O((H-(I-1)*E)/L)<Q:I-=1
				while I<A and O((H-I*E)/L)>=Q:I+=1
				if I<A:P+=Y(k(Z,k(O,k(d,k(a,R(H),k(b,C(I,A),R(E))),R(L)))),U[I:A])
		return P
	z=AT[DE];v=DI+LOG2U6;A0=D(z['ng_hi'])
	@A2
	def Cb(m):return D1*(A-.001*(m/2e1+2.*(o+1)))*C6*Aj*.5*E(B,A-g(D(4.*m/J),x,w,200,A8G,lg_main,J,A8G))
	@A2
	def AL(m):return K(A,D2*B3(m-BY,b,e,512))
	FB=AW.joint_u2(J,AV,c,AU,BJ,e,b,_conv)if BOOT_2GATE_ON and not f else[(0,A)];FC=AW.joint_u2(J,AV,c,AU,Ca,e,b,_conv)if u and not f else[(0,A)];Dq=Ag.lru_cache(H)(lambda m_,t_:B3(m_,b,t_,512))
	@A2
	def BN(m):return K(AL(m),D2*G(B*Dq(m-K(e,A+8)-BY,K(e-A,Bk))for(A,B)in FC))if u else B
	@A2
	def BO(m):return K(BN(m)if u else AL(m),D2*G(B*Dq(m-K(e,A+8)-BY,K(e-A,BK))for(A,B)in FB))if BOOT_2GATE_ON else B
	import model_bn254_v6 as FD;Bm=Bv(1975)[0];FE=(1<<31)*Bm;Dr=lambda da,db:FD.ntt3_F(63*(da+db+1))+(da+db+1)*4.*Bm;FF=G((1<<31-A)*6.*Dr(1<<A,1<<A)for A in C(32));FG=G((1<<32-A)*G(2.*Dr(2<<A,2<<A)for A in C(A))for A in C(1,32));Bn=FE+FF+FG+(1<<32)*(1224500+2.*Bm)+61.*(1<<32)*Bm+1975.*IDEAL;BP=N(1<<59);assert Bn<BP and L(Bn)<=58.324;As=64;Ds=10611996;AY=Ds;Dt=0
	for Du in C(2,As+1):
		while AY%Du==0:AY//=Du
	for A1 in C(1,As):
		Cc=1
		for Cd in C(1,As+1):Cc=Cc*(A1*As+Cd)%Ds
		if V.gcd(AY,Cc%AY)>1:
			Dt+=1
			for Dv in C(A1*As+1,(A1+1)*As+1):
				while AY%Dv==0:AY//=Dv
	assert AY==1 and Dt==2;AE=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-F(b)+1),K(F(a),A+1)))%n for A in C(F(a)+F(b)-1)]
	def FH(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;D=H[:A];assert F(D)+F(B)-1<=2*A+1;E=AE(D,B,n)[:A];G=[((2 if A==0 else 0)-E[A])%n for A in C(F(E))];assert F(B)+F(G)-1<=2*A+1;B=AE(B,G,n)[:A]
		return B[:d]
	def Bo(a,b,n):
		D,A=F(a)-1,F(b)-1
		if D<A:return a[:]
		B=D-A+1;E=FH(b,B,n);G=a[::-1][:B];assert F(G)+F(E)-1<=2*A+1;H=AE(G,E,n)[:B][::-1];assert F(H)+F(b)-1<=2*A+1;I=AE(H,b,n);return[(a[A]-(I[A]if A<F(I)else 0))%n for A in C(A)]
	At=13199;Ce=[1]
	for Cd in C(1,9):Ce=AE(Ce,[Cd,1],At)
	AZ=[[[-A*8%At,1]for A in C(8)]]
	while F(AZ[-1])>1:AZ.append([AE(AZ[-1][2*A],AZ[-1][2*A+1],At)for A in C(0,F(AZ[-1])//2)])
	Cf=[Bo(Ce,AZ[-1][0],At)]
	for Dw in reversed(AZ[:-1]):Cf=[Bo(Cf[A//2],Dw[A],At)for A in C(F(Dw))]
	assert[A[0]for A in Cf]==[V.prod(A*8+B for B in C(1,9))%At for A in C(8)];Cg=B7(b,A0,2.**DH)
	if f:Bp,Bq,BQ,Au=AW.sg_setup(J,AV,c,AU,e,b,y,A0,o,PRIME,AI,A7,B3,D2,BY,_conv,Ar);Ch,Ci,Cj=Au[0],Au[1],Au[-1]
	else:Ch=AI(b,A0,.999)+A7(b,Bl,e,.999)+(o+1)*PRIME if BOOT_2GATE_ON else AI(b,A0,.999)+A7(b,y,e,.999)+(o+1)*PRIME+BP;Ci=A7(Bl,BM,Bk,.999)if u else B;Cj=A7(BM,y,BK,.999)if BOOT_2GATE_ON else B
	Ck=FIX_LLL+EV+144.*(NORMS+EW)+EY;p=[];Av=[];Aa=[];Cl=[];Aw=[];Cm=[];Cn=[];Co=[[]for A in Ar];Cp=[];Cq=K(Cb(A)for A in C(1,A0+1))
	for AM in z[Ae]:
		Br=[AX(D(v+A/1e2+.005))for A in AM[3]];Cr=G(Br);Aq=G(AL(A3(v+A/1e2-.005))for A in AM[3]);p.append(Cr);Cl.append((Cr*Cr-G(A*A for A in Br))/2.);Aw.append(Aq);Aa.append(F(Br))
		if f:
			Bs=[G(A(A3(v+B/1e2-.005))for B in AM[3])for A in BQ]
			for(FI,FJ)in d(Bs):Co[FI].append(FJ)
			Cm.append(Bs[1]);Cn.append(Bs[-1]);Cs=G(A*B for(A,B)in X(Bs,Au))
		else:Dx=G(BN(A3(v+A/1e2-.005))for A in AM[3]);Dy=G(BO(A3(v+A/1e2-.005))for A in AM[3]);Cm.append(Dx);Cn.append(Dy);Cs=Aq*Ch+Dx*Ci+Dy*Cj
		Cp.append(Cs);Av.append(Ck+F(Br)*(Cg+IDEAL+DK)+Cs)
	O=F(p);AN=G(p)/O;AF=G(Av)/O;Bt=G(Cl)/O;Dz=G(Aa)/O;Bu=A4(G((A-AN)**2 for A in p)/(O-1));Bw=A4(G((A-AF)**2 for A in Av)/(O-1));D_=Bu/A4(O);E0=Bw/A4(O);FK=G(((A-AN)/Bu)**3 for A in p)/O;FL=G(((A-AN)/Bu)**4 for A in p)/O;FM=G(((A-AF)/Bw)**3 for A in Av)/O;FN=G(((A-AF)/Bw)**4 for A in Av)/O;Bx=AN-3.*D_;FO=AF+3.*E0;E1=Dz-3.*A4(G((A-Dz)**2 for A in Aa)/(O-1)/O);E2=A4(G((A-Bt)**2 for A in Cl)/(O-1)/O);E3=2.**DJ*(Bt+3.*E2)/(Bx/BA);r=[D(v+B/1e2+.005)for A in z[Ae]for B in A[3]];E4=[(L(AX(A))-L(AX(A+8)))/8. for A in C(K(r)-80,E(r)+1,8)];E5=K(E4);E6=E(E4);By=Cu=H
	for BR in(E5,E6):
		BS=A
		for BT in z[CA]:BS*=(A-A/BT)/(A-BT**(BR-A))
		E7=[G(AX(D(v+A/1e2+.005))*2.**(BR*(B/1e2+ALPHA_G))for(A,B)in X(A[3],A[5]))/BS for A in z[Ae]];Cv=G(E7)/G(p);E8=A4(G((A-Cv*B)**2 for(A,B)in X(E7,p))/(O-1)/O)/AN
		if By is H or Cv-3.*E8<By-3.*Cu:By,Cu=Cv,E8
	FP=W(AL(A)>=AL(A+1)for A in C(K(r)-2,E(r)+1))and W(AX(A)>=AX(A+1)for A in C(K(r),E(r)+1));Ax=Ag.lru_cache(H)(lambda m:B3(m,b,e,512));E9=[A3(v+B/1e2-.005)for A in z[Ae]for B in A[3]];Cw=[(L(Ax(A))-L(Ax(A+8)))/8. for A in C(K(E9)-90,E(E9)+1,8)];EA=K(Cw);Bz=B
	for BR in(K(Cw),E(Cw)):
		BS=A
		for BT in z[CA]:BS*=(A-A/BT)/(A-BT**(BR-A))
		EB=[G(AL(A3(v+A/1e2-.005))*2.**(BR*B/1e2)for(A,B)in X(A[3],A[5]))/BS for A in z[Ae]];EC=G(EB)/G(Aw);FQ=A4(G((A-EC*B)**2 for(A,B)in X(EB,Aw))/(O-1)/O)/(G(Aw)/O);Bz=E(Bz,EC+3.*FQ)
	FR=2.**(A+1e1*EA)/Bz;Ay=[B]*161;Ay[0]=A;Cx={}
	for BU in z[CA]:
		if BU<=256:
			BV=[B]*161;Cy=A;ED=A/BU;FS=A-ED;A1=0;FT=L(BU)
			while Cy>1e-13:
				Ab=P(I(A1*FT))
				if Ab>160:break
				Bo=FS*Cy
				for BW in C(161-Ab):BV[BW+Ab]+=Ay[BW]*Bo
				Cy*=ED;A1+=1
			Ay=BV
		else:B_=P(I(L(BU)));Cx[B_]=Cx.get(B_,B)+A/BU
	for(B_,EE)in a(Cx.items()):
		BV=[B]*161;Cz=exp(-EE);A1=0
		while Cz>1e-14:
			Ab=A1*B_
			if Ab>160:break
			for BW in C(161-Ab):BV[BW+Ab]+=Ay[BW]*Cz
			A1+=1;Cz*=EE/A1
		Ay=BV
	C_={}
	for(FU,AK)in d(Ay):
		if AK>1e-08:EF=FU+1&~1;C_[EF]=C_.get(EF,B)+AK
	EG=AO(C_.items());D0=Ag.lru_cache(H)(lambda m:AX(m-ALPHA_G));FV=Ag.lru_cache(H)(lambda m:G(B*D0(m-A)for(A,B)in EG));FW=Ag.lru_cache(H)(lambda m:G(B*Ax(m-A)for(A,B)in EG));D3=[];D4=[];C0=[]
	for AM in z[Ae]:
		EH=EI=AE=B
		for(EJ,FX)in X(AM[3],AM[5]):D5=D(v+EJ/1e2+.005);C1=A3(v+EJ/1e2-.005);EK=P(I(FX/1e2))+1&~1;EH+=D0(D5-EK)*(D0(D5)/FV(D5));EI+=Ax(C1-EK)*(Ax(C1)/FW(C1));AE+=Ax(C1)
		D3.append(EH);D4.append(EI);C0.append(AE)
	EL=G(D3)/G(p);FY=A4(G((A-EL*B)**2 for(A,B)in X(D3,p))/(O-1)/O)/(G(p)/O);EM=G(D4)/G(C0);FZ=A4(G((A-EM*B)**2 for(A,B)in X(D4,C0))/(O-1)/O)/(G(C0)/O);EN=[Ck+A*(Cg+IDEAL+DK)+4.*B for(A,B)in X(Aa,Cp)];EO=G(EN)/O;EP=EO+3.*A4(G((A-EO)**2 for A in EN)/(O-1)/O);Az=Cq*(Bx/BA)*(A-E3);Fq=Bx;Fa=En(B,A0);Fr=G(Aw)/G(Aa);A_=FO;BX=(2.**DH+144.)/E1*A_;C2=2.*Ei(b)+EX;C3=o*An(R,y)+An(R,N(AD));B0=o*Ao(R,y)+Ao(R,N(AD));C4=o*Ap(R,y)+Ap(R,N(AD));B1=a(A[0]for A in Be if A[1]==R);C5=Q(on=q(DM),rows=B1,w_vals=[Be[A,R]for A in B1],phi_vals=[CH[A,R]for A in B1],c_vals=[CI[A,R]for A in B1],params=Q(LB=J,x_ea=b,nA=y,nB=N(AD),kA=o,tau=e));Ac,Ad,D6=C3,B0,C4
	if DM:Fb=KNAP_SC if KNAP_SC_ON else 1;EQ,ER,ES=[AW.boot_gate_knapsack_sg(B1,C5[A],J,y,N(AD),o,Bp,Bq,sc=Fb)for A in(DD,DC,D9)]if f else[Eb(B1,C5[A],J,b,y,N(AD),o,e,BM if BOOT_2GATE_ON else H,BOOT_TAU2 if BOOT_2GATE_ON else H,Bl if u else H,BOOT_TAU15 if u else H)for A in(DD,DC,D9)];Ac=K(CD(EQ[0]),C3);Ad=K(CD(ER[0]),B0);D6=K(CD(ES[0]),C4);C5.update(w_cfg=EQ[1],phi_cfg=ER[1],c_cfg=ES[1])
	ET=W(BQ[A](B)>=BQ[A](B+1)and BQ[A](B)<=BQ[A-1](B)for A in C(1,F(Ar))for B in C(K(r)-2,E(r)+1))if f else W(BO(A)>=BO(A+1)and BO(A)<=AL(A)and(not u or BN(A)>=BN(A+1)and BO(A)<=BN(A)<=AL(A))for A in C(K(r)-2,E(r)+1));Fc=[Q(gate=A+1,k=Ar[A][0],b_bits=I(Bp[A],4),tau=Bq[A],surv_per_lattice=G(Co[A])/O,ecm_ir=Au[A],stage_ir_per_lattice=G(Co[A])/O*Au[A])for A in C(F(Ar))]if f else[]
	if BE:C7,C8,C9=CQ(D(4.*A0/J),x,w,R)
	else:D7=g(D(4.*A0/J),x,w,A8G,570,lg_main,J,A8G);D8=g(D(4.*A0/J),x,w,570,590,lg_main,J,A8G);C7=D7*BB[R]+D8*BC[R];C8=D7*B9[R]+D8*Am[R];C9=D7+D8*BD[R]
	Ac+=C7;C3+=C7;Ad+=C8;B0+=C8;D6+=C9;C4+=C9;AG=A/(A-Ad)if Ad<A else H;Fd=A/(A-B0)if B0<A else H;Fe=AG/Az if AG is not H and Az>B else H;Ff=(A_/Az if Az>B else 1e300)+BX+Ac+(BP if BOOT_2GATE_ON else B);Fg=C2+AG*Ff if AG is not H else 1e300;EU=2.*Fg/AR;Fh=Cq*(Bx/4.-2.**DJ*(Bt+3.*E2));Fi=L(2.*(C2+AG*(A_/Fh+BX+Ac))/AR)if AG is not H and Fh>B else 999.;Fj=L(2.*(C2+AG*(EP/Az+BX*EP/A_+Ac))/AR)if AG is not H and Az>B else 999.;Fk=L(EU)if AG is not H and Az>B else 999.;Fl=EU/2.**Ct if AG is not H and Az>B else A;Fm=L(2.*AG*Ac/AR)if AG is not H else 999.;Fn=L(2.*(C2+AG*(A_/Az+BX))/AR)if AG is not H and Az>B else 999.;return Q(ok=Ad<=.6 and AG is not H and AG<5. and Az>B and Bn<BP and BF<=1e-12,mode='pure_k1_boole_wald_iid_dp_boot',nodes=F(Al),lb=J,nb_r=Ah,nb_alpha=BZ,p0_floor=CC,base_prim=DO,counted_frac=Aj,two_log=Fk,desc_cap_log2=Ct,markov_cap_fail=Fl,two_dag=Fm,two_boot_exp=Fn,boot_split_ps_ir_log2=I(L(Bn),3),boot_split_det_charge_log2=I(L(BP),3),boot_cfg=AO(DP),boot_dp_lattices=O,boot_dp_mean_k=G(Aa)/O,boot_dp_E_mean=AN,boot_dp_E_se=D_,boot_dp_E_cv=I(Bu/AN,4),boot_dp_E_min_ratio=I(K(p)/AN,4),boot_dp_E_skew=I(FK,3),boot_dp_E_kurt=I(FL,2),boot_dp_W_mean_log2=L(AF),boot_dp_W_se_rel=E0/AF,boot_dp_W_cv=I(Bw/AF,4),boot_dp_W_max_ratio=I(E(Av)/AF,4),boot_dp_W_skew=I(FM,3),boot_dp_W_kurt=I(FN,2),boot_dp_K_min=K(Aa),boot_dp_K_lo=E1,boot_dp_Q_mean=Bt,boot_dp_pair_loss=E3,boot_dp_strip_ir=Cg,boot_dp_cst_min=Cq,boot_dp_cst_used_min_max=[K(Cb(A)for A in set(r)),E(Cb(A)for A in set(r))],boot_dp_slope_lo=E5,boot_dp_slope_hi=E6,boot_dp_first_moment_factor=By,boot_dp_first_moment_factor_se=Cu,boot_dp_surv_monotone=FP,boot_dp_ecm_ir=Ch,boot_dp_fix_ir=Ck,boot_dp_surv_per_lattice=G(Aw)/O,boot_charge=BA,boot_two_log_if_charge4=Fi,boot_two_log_if_survivors_x4=Fj,boot_dp_overshoot_share=BX/(A_/Az)if Az>B else B,boot_dp_ecm_share_of_W=G(Cp)/O/AF,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(u),boot_6gate_on=q(f),boot_6gate_mono=ET,boot_sg_gates=Fc,boot_3gate_b_mid1=Bp[1]if f else Bl,boot_3gate_tau15=Bq[1]if f else Bk,boot_3gate_g15_surv=G(Cm)/O,boot_3gate_g15_ecm_ir=Ci,boot_2gate_b_mid=Bp[-1]if f else BM,boot_2gate_tau2=Bq[-1]if f else BK,boot_2gate_g2_surv=G(Cn)/O,boot_2gate_g2_ecm_ir=Cj,boot_2gate_mono=ET,boot_dp_surv_slope_lo=EA,boot_dp_surv_smallprime_factor=Bz,boot_dp_surv_margin=FR,boot_dp_first_moment_exact_nl=I(EL,4),boot_dp_first_moment_exact_nl_se=I(FY,4),boot_dp_surv_exact_nl=I(EM,4),boot_dp_surv_exact_nl_se=I(FZ,4),boot_dp_ng_hi=A0,boot_x_ea=I(b,4),boot_root_retained_bytes_log2=I(L(CE(0,b,A)/8.),4),boot_root_bytes_log2=I(L(8.*CE(0,b,A)/8.),4),boot_prob=Az,boot_miss=Fa,phi_dag_one=Ad,p_boot_tree=Ad,e_runs_per_log=AG,e_trials_per_log=Fe,c_det_one=D6,w_dag_one=Ac,w_dag_one_wc=C3,phi_dag_one_wc=B0,e_runs_per_log_wc=Fd,c_det_one_wc=C4,boot_knap=C5,bot_jcut=S,bot_jcut_g=SG,bot_ek_model='ek_molloy_cooper_2core_floored_2overlam2',bot_lam_scale=BOT_LAM_SCALE,bot_subbins_on=q(BE),bot_part_err=BF,bot_r=AO(B4+B5u)if BE else(BOT_R,),bot_mu=CJ,bot_p0=Am,bbw=C7,bbp=C8,bbc=C9,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,repeat_prob=B,mu_min=K(A['mu']for A in Al.values()),p0_max=E(A['p0']for A in Al.values()),p0_min=K(A['p0']for A in Al.values()))
def bareiss_lll_12d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=H,ret_dl=J):
	s=stage2;t=V.sumprod;e=12;M=[1]+[0]*e;T=[[0]*e for A in C(e)];AM=[[t(B,A[:6])for B in G6]for A in B];AN=[[t(B,A[6:])for B in G6]for A in B]
	for f in C(e):
		AP=AM[f];AQ=AN[f];X=T[f]
		for Y in C(f+1):
			AC=B[Y];AR=T[Y];u=t(AP,AC[:6])*sa_num+t(AQ,AC[6:])*sa_den
			for A in C(Y):u=(M[A+1]*u-X[A]*AR[A])//M[A]
			if Y<f:X[Y]=u
			else:M[f+1]=u
	AD=(((dnum,dden),)+s if Aw(s[0],tuple)else((dnum,dden),s))if s is not H else((dnum,dden),)
	if not track_stats:
		for(A3,A4)in AD:
			A=1
			while A<e:
				K=T[A];P=B[A]
				for F in C(A-1,-1,-1):
					R=K[F]
					if not R:continue
					N=M[F+1]
					if R>0:
						if R<<1>N:S=((R<<1)+N)//(N<<1)
						else:continue
					elif-R<<1>N:S=-(((-R<<1)+N)//(N<<1))
					else:continue
					g=B[F];l=T[F]
					if S==1:P[:]=[A-B for(A,B)in y(P,g)];K[:F]=[A-B for(A,B)in y(K[:F],l[:F])]if F else[]
					elif S==-1:P[:]=[A+B for(A,B)in y(P,g)];K[:F]=[A+B for(A,B)in y(K[:F],l[:F])]if F else[]
					else:P[:]=[A-S*B for(A,B)in y(P,g)];K[:F]=[A-S*B for(A,B)in y(K[:F],l[:F])]if F else[]
					K[F]=R-S*N
				a=M[A];h=M[A-1];i=M[A+1];d=K[A-1];v=h*i+d*d
				if A4*v<A3*a*a:
					B[A-1],B[A]=P,B[A-1];m=T[A-1]
					if A>1:m[:A-1],K[:A-1]=K[:A-1],m[:A-1]
					A5=A-1
					for f in C(A+1,e):X=T[f];n=X[A5];o=X[A];X[A5]=(n*d+o*h)//a;X[A]=(n*i-o*d)//a
					M[A]=v//a;A=A5 if A>1 else 1
				else:A+=1
		return(B,M,T)if ret_dl else B
	AE=AO(M);A6=E(A.bit_length()for A in M[1:]);b=E(Z(T[A][B]).bit_length()for A in C(e)for B in C(A));c=1<<b;AS=G(A.bit_length()for A in M[1:12]);p=AF=A7=AG=0;AH=A8=O
	for(A3,A4)in AD:
		A=1;A9=J
		while A<e:
			K=T[A];P=B[A]
			for F in C(A-1,-1,-1):
				R=K[F]
				if not R:continue
				N=M[F+1]
				if R>0:
					if R<<1>N:S=((R<<1)+N)//(N<<1)
					else:continue
				elif-R<<1>N:S=-(((-R<<1)+N)//(N<<1))
				else:continue
				if A9:AG+=1
				g=B[F];l=T[F]
				if S==1:P[:]=k(int.__sub__,P,g)
				elif S==-1:P[:]=k(int.__add__,P,g)
				else:P[:]=[P[A]-S*g[A]for A in C(12)]
				w=R-S*N;K[F]=w
				if w>=c or w<=-c:b=Z(w).bit_length();c=1<<b
				for Y in C(F):
					x=K[Y]-S*l[Y];K[Y]=x
					if x>=c or x<=-c:b=Z(x).bit_length();c=1<<b
				AI=(Z(S).bit_length()+63)//64;AA=(N.bit_length()+63)//64;p+=12*AA*AA+(F+1)*5*AI*AA+240*AI
			for Y in C(A):
				if 2*Z(K[Y])>M[Y+1]:A8=J
			a,h,i,d=M[A],M[A-1],M[A+1],K[A-1];j=(a.bit_length()+63)//64;p+=15*j*j
			if A4*(h*i+d*d)<A3*a*a:
				B[A-1],B[A]=P,B[A-1];m=T[A-1]
				if A>1:m[:A-1],K[:A-1]=K[:A-1],m[:A-1]
				for f in C(A+1,e):
					X=T[f];n,o=X[A-1],X[A];AT=n*d+o*h;AU=n*i-o*d;z,AV=AJ(AT,a);A0,AW=AJ(AU,a)
					if AV or AW:A7+=1
					X[A-1]=z;X[A]=A0;p+=44*j*j
					if z>=c or z<=-c:b=Z(z).bit_length();c=1<<b
					if A0>=c or A0<=-c:b=Z(A0).bit_length();c=1<<b
				v=h*i+d*d;AK,AX=AJ(v,a)
				if AX:A7+=1
				M[A]=AK;p+=12*j*j
				if AK>AE[A]:AH=J
				AF+=1;A9=A>1;A=A-1 if A>1 else 1
			else:A9=J;A+=1
	if not W(2*Z(T[A][B])<=M[B+1]for A in C(1,e)for B in C(A)):A8=J
	A1=E(A.bit_length()for A in AE[1:]);U=(A1+63)//64;q=(D(1.5*A1+9)+63)//64;A2=(A1+9+63)//64;AB=(D(.5*A1+9)+63)//64;r=D(AS/L(1e1/9.));AY=11*(12*q*U+60*A2*AB)+275*A2*U;AZ=12*q*U+60*A2*AB+22*U;Aa=15*U*U;Ab=12*U*U+440*q*U;AL=(r+11)*AY+r*AZ+(2*r+11)*Aa+r*Ab+6188*U*U;return B,Q(swaps=AF,swap_back_sr_updates=AG,s_max_det=r,monotone_d_ok=AH,inductive_sr_inv_ok=A8,exact_div_errors=A7,max_d_bits=A6,max_d_limbs=(A6+63)//64,max_lam_bits=b,max_lam_limbs=(b+63)//64,uniform_limbs=[U,q,A2,AB],obs_within_uniform=(b+63)//64<=q and(A6+63)//64<=U,measured_limb_ir_log2=I(L(E(1,p)),2),wc_det_ir_int=AL,wc_det_ir_log2=D(L(AL)*1e2)/1e2)
def verify_bareiss_910_cert(B,G6,sa_num=1,sa_den=1):
	I=V.sumprod;D=12;A=[1]+[0]*D;F=[[0]*D for A in C(D)];O=[[I(B,A[:6])for B in G6]for A in B];P=[[I(B,A[6:])for B in G6]for A in B]
	for E in C(D):
		Q=O[E];R=P[E];L=F[E]
		for G in C(E+1):
			M=B[G];S=F[G];K=I(Q,M[:6])*sa_num+I(R,M[6:])*sa_den
			for H in C(G):
				N=A[H+1]*K-L[H]*S[H]
				if N%A[H]!=0:return J
				K=N//A[H]
			if G<E:L[G]=K
			else:A[E+1]=K
	T=W(2*Z(F[B][D])<=A[D+1]for B in C(1,D)for D in C(B));U=W(10*(A[B-1]*A[B+1]+F[B][B-1]*F[B][B-1])>=9*A[B]*A[B]for B in C(1,D));return T and U
def verify_live_bareiss_12d_lll(seed=20261120):
	y='swap_back_sr_updates';import bisect,json,random;from pathlib import Path;import model_bn254_v6 as F;AN=F.load_data();z=AN[Ac];c=F.build_exact_int_geom(z)[0];A=F.P_BN254;m=U(3,-1,A);AQ=F.load_witnesses();B0=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];d=0xa8ccdee3ccdbd36d;AR=[F.b62d(A)for A in AQ[CB][0][0].split()];AS=[[A if C==6+B else 0 for C in C(12)]for B in C(6)]
	for R in C(6):AT=[1 if A==R else 0 for A in C(6)];A0=[G(AT[A]*F.ZK_NUM[A][B]for A in C(6))*m%A for B in C(6)];B1=[3*B%A for B in F._pmul_h(AR,A0,A)];B3=[G(B0[B][A]*B1[A]for A in C(6))*m%A for B in C(6)];AS.append(AT+[B-A if B>A//2 else B for B in B3])
	def A2(B_in,sn,sd,lim):H,A=bareiss_lll_12d(B_in,c,sn,sd,O,11,40);J,B=bareiss_lll_12d(H,c,sn,sd,O,9,10);E=A[l]+B[l];C,K,F,M=A['uniform_limbs'];G=A['wc_det_ir_int']+11*(12*K*C+60*F*M+275*F*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=E,two_stage_s_max_d0=A[Ab],two_stage_joint_wc_ir_int=G,two_stage_joint_wc_ir_log2=D(L(G)*1e2)/1e2,two_stage_measured_ir_log2=I(L(2.**A[Aa]+2.**B[Aa]),2));B[AL]=A[A9]and A[A8]and A[A7]==0 and A[AI]and E<=A[Ab]and B['two_stage_joint_wc_ir_log2']<lim;return J,B
	b,H=A2(AS,d,1,4e1);A3=verify_bareiss_910_cert(b,c,d,1)
	for AU in b:
		A0=[G(AU[A]*F.ZK_NUM[A][B]for A in C(6))*m%A for B in C(6)];B4=[G(AU[6+A]*F.ZK_NUM[A][B]for A in C(6))*m%A for B in C(6)]
		if F._pmul_h(AR,A0,A)!=B4:A3=J
	AV=[[AB(A,B)for(A,B)in A]for A in z['EMB_ZK']];B5=[AB(A,B)for(A,B)in z['EMB_W']];AX=M(M(A.real for A in A)for A in AV);AY=M(M(A.imag for A in A)for A in AV);BZ=L(AN[A1][B2]['4']);Ad=random.Random(seed);e=[AP(A)for A in C(13)];Ae=[]
	for f in C(2):
		for g in C(2):
			for h in C(5):
				if(B6:=16-16*f-9*g-4*h)<0:continue
				for A4 in C(K(B6,12-f-g-h)+1):
					if(Af:=A4+h+g+f)==0:continue
					Ae.append((e[12]//(e[12-Af]*e[A4]*e[h]*e[g]*e[f])*(1<<Af),(A4,h,g,f)))
	B7=[];Ag=0
	for(B8,n)in Ae:Ag+=B8;B7.append(Ag)
	i=[];A5=AO(b)
	for AA in C(12):
		for R in C(AA+1,12):A5.append([b[AA][A]+b[R][A]for A in C(12)]);A5.append([b[AA][A]-b[R][A]for A in C(12)])
	for Ah in A5:
		Ai,Aj=Ah[:6],Ah[6:];Ak=E(0,E(E(Z(A)for A in Ai),E(Z(A)for A in Aj),1).bit_length()-40);Al=N(1<<Ak);Am=[A/Al for A in Ai];An=[A/Al for A in Aj];Ao=B
		for R in C(3):Ap=AB(V.sumprod(AX[R],Am),V.sumprod(AY[R],Am));Aq=AB(V.sumprod(AX[R],An),V.sumprod(AY[R],An));p=F.U_BN254*B5[R]*Ap*Ap-Aq*Aq;Ao+=L(p.real*p.real+p.imag*p.imag)+4.*Ak
		i.append(Ao-DI-LOG2U6)
	i.sort();H['live_boot0_144_offsets_min_med_max']=[I(i[0],2),I(i[72],2),I(i[-1],2)];H['boot0_exact_match']=A3;q={}
	for(B9,BA)in((18,'sq162_g'),(23,'sq213_f')):
		n,BB,BC,BD=AQ[AZ][B9];S,BE,BF=F.b62d(BB),F.b62d(BC),F.b62d(BD);BG=U(3,-1,S);AC=[1]
		for n in C(5):AC.append(AC[-1]*BE%S)
		Ar=[G(F.ZK_NUM[B][A]*AC[A]for A in C(6))*BG%S for B in C(6)];AD=Ar+[-BF*A%S for A in Ar];As=U(AD[0],-1,S);BH=[[S if A==0 else 0 for A in C(12)]]+[[-AD[A]*As%S-(S if-AD[A]*As%S>S//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];n,q[BA]=A2(BH,1,1,34.)
	Y=(1<<220)-1;BI=[Ad.randrange(-Y//2,Y//2)for A in C(11)];BJ=[[Y if A==0 else 0 for A in C(12)]]+[[BI[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];n,q['sq220_wc']=A2(BJ,1,1,34.)
	def BK(mat,k):
		B=[[A6(mat[A][B])for B in C(k)]for A in C(k)];D=A6(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			F=B[A][A];D*=F
			for G in C(A+1,k):
				I=B[G][A]/F
				for H in C(A,k):B[G][H]-=I*B[A][H]
		return D
	import fd_bounds as BL;At,T,a=BL.verify_g6_sylvester_eigs(c);X=[P(BK(c,A))for A in C(1,7)];BM=X+[X[5]*X[A-7]for A in C(7,13)]
	def AE(d12,ln,lx,q):return G(E(j,G(L(ln[A])for A in C(A)),L(d12)-2*(12-A)*L(q)-G(L(lx[A])for A in C(12-A)))for A in C(1,12))
	def r(J,ex,xm,b2,lm,st):
		P=st;M=E(A.bit_length()for A in J);j=G(A.bit_length()for A in J[:11]);X=L(J[11]);k,l,m,n=(M+63)//64,(D(1.5*M+9)+63)//64,(M+9+63)//64,(D(.5*M+9)+63)//64;O=[N(j)];Q=[];Y=0;Z=0,10,19,28,28,37,46,55,57,66,75,84,86
		for(T,(a,b))in Au(P):
			U=L(N(b)/N(a))
			if T==0:A=[0]+[A.bit_length()for A in J];H=E(B,.5*(L(b2)+M-L(lm)))+8.
			else:o,p=P[T-1];R=L(1./(N(o)/N(p)-.25));A=[0]+[K(J[A-1].bit_length(),D(A*(12-A)/2.*R+A/12.*X))for A in C(1,13)];H=E(B,.5*(L(b2)-L(lm)+11.*R))+8.
			c=D(E(1.,.5*(L(4.*b2)-L(lm))+8.));q=(c+63)//64;I=(D(H)+63)//64;F=[0]+[(A[B]+63)//64 for B in C(1,13)];S=[0]+[(D(A[B]+H)+63)//64 for B in C(1,13)]
			def d(u,dd):
				A=dd
				if A==1 and u<=2:return 22
				if A==1 and u==3 and I<=2:return 35
				if A==2 and u<=3:return 35 if I==1 else 51
				if A==2 and u==4 and I<=2:return 60
				return K(12*u*A,17*E(1,u-A+1)*A+68*E(1,u-A+1)+8*u+8*A+60 if A>=2 else 19*E(1,u-A+1)+8*u+68)
			e=86 if D(H)<=127 and c<=127 else 60*I*q
			def r(jj):
				B=jj
				if B<=1:return 0
				if D(H)<=127:
					E=G(1 for B in C(1,B)if D(A[B]+H)<=127)
					if E==B-1:return K(Z[E],G(5*I*F[A]for A in C(1,B)))
					J=G(5*I*F[B]for B in C(1,B)if D(A[B]+H)>127);return K(Z[E]+J,G(5*I*F[A]for A in C(1,B)))
				return G(5*I*F[A]for A in C(1,B))
			def s(j):
				C=E(A[j-1],A[j],A[j+1]);B=E(D(A[j]+H),D(A[j+1]+H))
				if C<=64 and B<=127:return 80
				if C<=64 and B<=191:return 116
				if E(A[j-1],A[j])<=64 and A[j+1]<=128 and B<=191:return 126
				if C<=128 and B<=191:return 184
				if C<=128 and B<=255:return 266
				return 44*E(S[j],S[j+1])*F[j]
			f=E(G(d(S[A],F[A])+e+r(A)for A in C(1,A+1))for A in C(1,12));t=d(S[1],F[1])+e;u=G(8*F[A]+8 for A in C(1,11));v=E(12*F[B]*F[B]+(11-B)*s(B)+22*F[B]+(35 if E(A[B-1],A[B],A[B+1])<=128 and E(D(A[B]+H),D(A[B+1]+H))<=255 else 0)+(44 if F[B]==1 else 70 if F[B]==2 else 0)for B in C(1,12));g=15*E(F[A]*F[A]for A in C(1,12));V=f+u+v+2*g;Y+=10*f+t+11*g+6188*F[12]*F[12]+770;Q.append((V,U,V/U))
			if T<len(P)-1:R=L(1./(N(a)/N(b)-.25));O.append(E(xm,G(K(J[A-1].bit_length(),A/12.*X+A*(12-A)/2.*R)for A in C(1,12))))
			else:O.append(xm)
		h=[];W=B
		for(V,U,w)in Q:W=E(W,w);h.append(W)
		i=D(Y+G(h[A]*E(B,O[A]-O[A+1])+Q[A][0]for A in C(len(P))))+ex;x=G(D(E(B,O[A]-O[A+1])/Q[A][1])for A in C(len(P)));return i,D(L(i)*1e2)/1e2,M,x,[k,l,m,n]
	AF=E(c[A][A]for A in C(6));Av=[A**(2*B)*X[B-1]for B in C(1,7)]+[A**12*X[5]*d**(B-6)*X[B-7]for B in C(7,13)];Aw=[Y*Y*BM[A-1]for A in C(1,13)];BN=[((1<<59)-1)**2]*12;BO=[1764**A*X[A-1]for A in C(1,7)]+[1764**6*X[5]*1000**(A-6)*X[A-7]for A in C(7,13)];k=1<<67;Ax=[k*k*BO[A-1]for A in C(1,13)];Ay=(11,40),(9,10);s=(21,64),(13,32),(1,2),(19,32),(21,32),(45,64),(47,64),(3,4);BP=LAT_LLL_STAGES;AG,AH,BQ,BR,BS=r(Av,0,AE(Av[11],o(T+[d*A for A in T]),o(a+[d*A for A in a],reverse=O),A),D(6*A*A*E(a)+d*AF),N(K(T)),Ay);AJ,AK,Ba,BT,BU=r(Aw,0,AE(Aw[11],o(T+T),o(a+a,reverse=O),Y),D(Y*Y*E(a)+AF),N(K(T)),Ay);t,u,Bb,Bc,Bd=r(BN,13828,B,((1<<59)-1)**2+1,1.,s);v,w,Be,BV,BW=r(Ax,0,AE(Ax[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in a]+[1764*A for A in a],reverse=O),k),3528*k*k*AF,1e3*K(T),BP);AM=(1<<59)-1;BX=[[AM if A==0 else 0 for A in C(12)]]+[[Ad.randrange(-AM//2,AM//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,x=bareiss_lll_12d(BX,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,s[0][0],s[0][1],s[1:]);Az=x[A9]and x[A8]and x[A7]==0 and x[y]==0;A_=At and BQ==H['max_d_bits']and AG<=2.**AH and AH<=35.26 and AG<=FIX_LLL and AJ<=2.**AK and AK<=30.25 and AJ<2**36 and t<=2.**u and u<=23.26 and t<=PAIR_SETUP and v<=2.**w and w<=27.95 and v<2**27.95 and Az;BY=A_ and H[A9]and H[A8]and H[A7]==0 and H[y]==0 and H[AI]and H[AL]and H['wc_det_ir_log2']<4e1 and H[AW]<32. and A3 and W(A[A9]and A[A8]and A[A7]==0 and A[y]==0 and A[AI]and A[AL]and A[AW]<28. for A in q.values());return Q(ok=BY,zero_float_lll=O,unified_delta='9/10',input_uniform_wc=O,input_uniform_wc_proved=A_,g6_lambda_min_gt_50k=At,univ_boot_wc_ir_int=AG,univ_boot_wc_ir_log2=AH,univ_boot_s_max=BR,univ_boot_limbs=BS,univ_sq220_wc_ir_int=AJ,univ_sq220_wc_ir_log2=AK,univ_sq220_s_max=BT,univ_sq220_limbs=BU,univ_pair_setup_p59_ir_int=t,univ_pair_setup_p59_ir_log2=u,pair_setup_budget_log2=I(L(PAIR_SETUP),3),pair_setup_p59_proved=t<=PAIR_SETUP and u<=23.5 and Az,univ_lat_b2_p61_ir_int=v,univ_lat_b2_p61_ir_log2=w,univ_lat_b2_p61_s_max=BV,univ_lat_b2_p61_limbs=BW,lat_b2_p61_proved=v<2**28.13 and w<=28.13,inductive_sr_inv_ok=O,all_step_lam_tracked=O,swap_back_sr_zero_ok=O,boot_p6=H,special_q_live=q)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;b=random.Random(seed);M=(1<<64)-1;e=V.gcd
	def Bf(a_int,b_int,N_int,n0p):
		F=N_int;N=[a_int>>64*A&M for A in C(5)];O=[b_int>>64*A&M for A in C(5)];K=[F>>64*A&M for A in C(5)];A=[0]*7
		for P in C(5):
			Q=N[P];H=0
			for B in C(5):D=Q*O[B]+A[B]+H;A[B]=D&M;H=D>>64
			E=A[5]+H;A[5]=E&M;A[6]=E>>64;L=A[0]*n0p&M;I=A[0]+L*K[0]>>64
			for B in C(1,5):D=L*K[B]+A[B]+I;A[B-1]=D&M;I=D>>64
			E=A[5]+I;A[4]=E&M;A[5]=A[6]+(E>>64);A[6]=0
		J=G(A[B]<<64*B for B in C(6))
		if J>=F:J-=F
		return J
	def Bg(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&M,F>>64&M];H=[E&M,E>>64&M];I=[B&M,B>>64&M];A=[0,0,0]
		for J in C(2):K=G[J]*H[0]+A[0];L=K&M;R=K>>64;N=G[J]*H[1]+A[1]+R;S=N&M;T=A[2]+(N>>64);O=L*n0p&M;U=L+O*I[0]>>64;P=O*I[1]+S+U;A[0]=P&M;Q=T+(P>>64);A[1]=Q&M;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AZ=Aa=Ab=O
	for g in C(32):
		H=b.getrandbits(318)|1<<318|1;Bh=-U(H,-1,1<<64)&M;A9=b.randrange(H);AB=b.randrange(H)
		if Bf(A9,AB,H,Bh)!=A9*AB*U(1<<320,-1,H)%H:AZ=J
		j=(1<<128)-1 if g==0 else(1<<127)+1 if g==1 else b.getrandbits(126)|1<<126|1;Bi=-U(j,-1,1<<64)&M;Aw=b.randrange(j);k=b.randrange(j)
		if Bg(Aw,k,j,Bi)!=Aw*k*U(1<<128,-1,j)%j:Aa=J
		h,Z=A9|1,AB;Ac=0
		while Z>0:
			Ac+=1
			if Z&1==0:Z>>=1
			else:
				if h<Z:h,Z=Z,h
				if h==Z:break
				h,Z=Z,h-Z>>1
		if h!=e(A9|1,AB)or Ac>640 or Ac*138.+3e1>lehmer_gcd_ir(320):Ab=J
	Ax=279;Ay=47<=mul_L(2)and 167<=mul_L(4)and Ax<=mul_L(5)and W(11.5*A*A+85*A+40<=mul_L(A)for A in C(6,101))
	def AC(n):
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
	def AD(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def AE(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def AF(k,X,Z,a24,N):
		E=a24;A,B=X,Z;C,D=AD(X,Z,E,N)
		for F in bin(k)[3:]:
			if F=='1':A,B=AE(A,B,C,D,X,Z,N);C,D=AD(C,D,E,N)
			else:C,D=AE(A,B,C,D,X,Z,N);A,B=AD(A,B,E,N)
		return A,B
	Bj=[A for A in C(2,180)if AC(A)];Bk=[A**P(A5(180)/A5(A))for A in Bj];AG=30;Bl=[A for A in C(1,AG//2)if e(A,AG)==1]
	def Az(arr,modN):
		C=arr;B=modN;A=e(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;D,E=0,F(C)-1
		while D+1<E:
			G=(D+E)//2;H=e(C[G],I)
			if 1<H<I:return H
			if H==1:D=G
			else:E=G
		return A if 1<A<B else 1
	A_=v=w=Ad=Ae=Ag=B0=y=z=0
	for g in C(8):
		S=b.randrange(1<<16,(1<<17)-1)|1
		while not AC(S):S+=2
		d=b.randrange(1<<16,(1<<17)-1)|1
		while not AC(d)or d==S:d+=2
		Ah=b.randrange(1<<221,(1<<222)-1)|1
		while not AC(Ah):Ah+=2
		H=S*d*Ah
		for Ai in C(6,14):
			A_+=1;l=(Ai*Ai-5)%H;AI=4*Ai%H;Bm=(AI-l)%H;B1=16*l*l*l*AI%H;Aj=e(B1,H)
			if Aj>1:
				if Aj in(S,d):
					v+=1;w+=1;Ag+=1
					if Aj==S:y+=1;z+=1
				continue
			A0=U(Bm,3,H)*(3*l+AI)*U(B1,-1,H)%H;m,f=U(l,3,H),U(AI,3,H);n=[f]
			for Bn in Bk:m,f=AF(Bn,m,f,A0,H);n.append(n[-1]*f%H)
			Bo=n[-1]%S==0;Bp=n[-1]%d==0;Bq,Br=AD(m,f,A0,H);AJ={1:(m,f),2:(Bq,Br)}
			for A2 in C(3,AG//2):Bs,Bt=AJ[A2-1];Bu,Bv=AJ[A2-2];AJ[A2]=AE(Bs,Bt,m,f,Bu,Bv,H)
			Ak,Al=AF(AG,m,f,A0,H);AK,AL=AF(6,Ak,Al,A0,H);B3,B6=AF(5,Ak,Al,A0,H);o=1;Am=[1]
			for g in C(6,55):
				for A2 in Bl:Bw,Bx=AJ[A2];o=o*(AK*Bx-AL*Bw)%H
				Am.append(o);By,Bz=AE(AK,AL,Ak,Al,B3,B6,H);B3,B6,AK,AL=AK,AL,By,Bz
			i=Bo or o%S==0;AM=Bp or o%d==0
			if not(i or AM):continue
			v+=1
			if i:y+=1
			if i and AM:Ad+=1
			AN=Az(n,H)
			if AN in(S,d):
				w+=1;Ag+=1
				if i and(AN==S or e(n[-1],H//AN)==S or e(o,H//AN)==S):z+=1
				if i and AM:Ae+=1
			else:
				An=Az(Am,H)
				if An in(S,d):
					w+=1;B0+=1
					if i and(An==S or e(Am[-1],H//An)==S):z+=1
					if i and AM:Ae+=1
	B7=w/N(E(1,v));B8=z/N(E(1,y));import model_bn254_v6 as B9;p=B9.rho_tab_1024();A3=B9.load_data()[A1];X=set();BA=E(A[1]for A in QBINS);BB=E(A[2]for A in QBINS);BC={P(A):B for(A,B)in A3[B2].items()}
	for(BD,B_,BE,C0,C1,C2,C3,C4,g)in A3[Af]:
		Ao=N(C0);AO=59.+C1*(Ao-59.)/c if Ao>59. else 59.;C5=L(BC[C4]);BF=(B_+C5)/12.;C6=D(DF*BF+BA-(BD if BE==Y else B));C7=D(12.*BF+LOG2U6+BB-(BD if BE==R else B));BG=D(C2*AO+C3*Ao);C8=D(BG+AH);X.add((59.,C6));X.add((59.,C7))
		if AO>59.+1e-09:X.add((I(AO,4),BG));X.add((I(AO,4),C8))
	C9,BH,CM,g=A3[CB];BI,BJ=A3['ea'];A6=(C9-59.)/c;CA=I(59.+BI*A6,4);CC=I(59.+BH*A6,4);X.add((CA,D(A3[DE]['ng_hi'])));X.add((CC,BJ))
	if BOT_SUBBINS_ON:
		_sg=CT_CUT_G if SPLIT_CUT_ON else CT_CUT
		for(BL,Ar_,Ac_)in((Y,B4,CT_CUT),(R,B5,_sg)):
			a0_=P(I(10*Ac_))
			if F(Ar_)==590-a0_:
				for AQ in C(F(Ar_)):BK=(a0_+AQ)/1e1;CD=(a0_+1+AQ)/1e1;CF=L(BC[Ar_[AQ]]);BM=(CD+CF)/12.;X.add((CT_CUT,D(DF*BM+BA-(BK if BL==Y else B))));X.add((_sg,D(12.*BM+LOG2U6+BB-(BK if BL==R else B))))
	if BOOT_SG_ON and BOOT_SG_GATES:
		CG=[59.+BI*A6]+[59.+A*A6 for(A,B)in BOOT_SG_GATES]+[59.+BH*A6];BN=[BJ]+[A for(B,A)in BOOT_SG_GATES]
		for BO in C(F(BN)):X.add((I(CG[BO+1],4),D(BN[BO])))
	q=N(AA);AR=0;Ap=O;BP=L(AX);A7=.05;BQ=F(p);BR=Av/T;Aq=P;AS={}
	for(r,CH)in a(X):
		g,s,k,BS,BT=DN(r,CH,t,p)
		if BS and BS>s:Ap=J
		AT=E(1,P(D((r-16.)/A7)));AU=r,s,k,BT
		if AU in AS:
			if AS[AU]<q:q=AS[AU]
			AR+=AT;continue
		BU=A4(s);CI=2./(BU*A5(BU));BV=A/L(s);BW=AY/BT;A8=N(AA)
		for BX in C(0,AT,20):
			BY=K(AT,BX+20);CJ=x(K(r,16.+BY*A7),s,k,p,J)*BW
			for CK in C(BX,BY):
				Ar=16.+CK*A7;BZ=r if Ar+A7>r else Ar+A7;Ba=(Ar-BP)*BV;Bb=(BZ-BP)*BV;As=Ba-2. if Ba>3. else A
				if As<=A:Bc=A
				else:Bd=Aq(As*BR);Bc=p[Bd]if Bd+1<BQ else A/AP(Aq(As))
				if Bb<=A:At=A
				else:Au=Bb*BR;u=Aq(Au);At=p[u+1 if Au>u else u]if(u+1 if Au>u else u)<BQ else B
				AV=A-Bc/(At if At>1e-300 else 1e-300)*CI
				if AV<B:AV=B
				AW=CJ*AV
				if AW<1.05:AW=x(BZ,s,k,p,J)*AV*BW
				if AW<A8:A8=AW
		AS[AU]=A8
		if A8<q:q=A8
		AR+=AT
	_b16=_EL.verify_bblp16_rank1_family(AD,AC);_b16_ok=_b16['ok']
	Be=Ap and q>=A and F(X)>=40 and AR>=50000 and _b16_ok;CL=AZ and Aa and Ab and Ay and v>=45 and Ad>=15 and y>=40 and B7>=.85 and B8>=.85 and Be;return Q(ok=CL,mont5_32_exact_ok=AZ,mont2_32_exact_ok=Aa,lehmer32_exact_ok=Ab,cios5_exact_ir=Ax,mont5_budget_ir=MONT5,all_L_5_100_below_budget=Ay,suyama12_curves=A_,suyama12_smooth_hits=v,suyama12_isolated_single_prime=w,suyama12_multi_factor_hits=Ad,suyama12_multi_factor_split=Ae,suyama12_p1_hits=y,suyama12_p1_isolated=z,suyama12_p1_cond_iso_rate=I(B8,4),suyama12_s1_iso=Ag,suyama12_s2_iso=B0,suyama12_per_curve_cond_iso_rate=I(B7,4),bblp16_torsion_exact_ok=_b16_ok,bblp16_rank1_family=_b16,ecm_1rung_t2_ok=Be,ecm_1rung_targets=F(X),ecm_1rung_intervals_checked=AR,ecm_1rung_min_iv_ratio=I(q,6),ecm_1rung_w_le_b1=Ap)
def verify_live_z6_la_kernels(seed=20261120):
	import random,model_bn254_v6 as L;B=L.R_BN254;A=U(L.P_BN254,10,B);e=(1<<317)//B;V=(1<<64)-1;D=random.Random(seed);assert e<1<<64 and(A*A-A+1)%B==0
	def f(A):
		F=A<0;E=-A if F else A;G=[E>>64*A&V for A in C(5)];I=(G[4]<<3|G[3]>>61)&V;H=I*e>>64;D=E-H*B
		if D>=B:D-=B
		if D>=B:D-=B
		if D>=B or D<0:return-1,-1
		if F and D:D=B-D
		return D,E//B-H
	g=O;h=0
	for u in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[D.randrange(-(1<<315),1<<315)for A in C(50)]:
		A5,Y=f(u)
		if A5!=u%B or Y<0 or Y>2:g=J
		if Y>h:h=Y
	a=O
	for b in C(8):
		P=[0,0,0];M=0
		for S in(1,-1):
			for R in(0,1,2):H=D.randrange(B);P[R]+=S*H;i=1 if R==0 else A if R==1 else(A-1)%B;M=(M+S*i*H)%B
		for(j,k)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(D.randrange(-255,256),D.randrange(-255,256))for A in C(8)]:H=D.randrange(B);A6,A7=1 if j>=0 else-1,1 if k>=0 else-1;P[0]+=A6*(Z(j)*H);P[1]+=A7*(Z(k)*H);M=(M+(j+k*A)*H)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:a=J
	A8=5*(B-1)<1<<256;X=128;m=[[D.randrange(B)for A in C(32)]for A in C(X)];m[0]=[B-1]*32;c=[[[m[A][B]>>64*C&V for C in C(4)]for B in C(32)]for A in C(X)];v=(1<<43)-128;w=W(v+A<<10<=(1<<64)-1 and v+A>>32>0 for A in C(X))
	def T(Q):
		L=[[0]*5 for A in C(32)];M=0;B=0;N=F(Q);H=0
		def I(J,U,k=0):
			nonlocal M;A=0
			for B in C(4):D=J[B]+U[B]+A;J[B]=D&V;A=D>>64
			if k:J[4]=J[4]+A&V
			else:M+=A
		while H<N:
			A=K(15,N-H);J=Q[H:H+A];B+=31 if A==15 else(A+1)//2*2+A
			for E in C(0,32,2):
				T,U=L[E],L[E+1];B+=5+(A+1)//2;D=0
				while D<A:
					O=K(5,A-D);P,R=AO(c[J[D]][E]),AO(c[J[D]][E+1]);B+=2
					for S in C(1,O):I(P,c[J[D+S]][E]);I(R,c[J[D+S]][E+1]);B+=10
					I(T,P,1);I(U,R,1);B+=10;D+=O
				B+=5
			B+=2 if A==15 else 0;H+=A
		return[G(L[B][A]<<64*A for A in C(5))for B in C(32)],M,B
	x=0;n=0
	for y in[[0]*200]+[[D.randrange(X)for A in C(A)]for A in C(0,35)]:
		A9,o,b=T(y);n+=o
		if A9!=[G(m[B][A]for B in y)for A in C(32)]:x+=1
	z=T([0]*15)[2];p=z/48e1;AA=W(T([0]*(15+A))[2]-T([0]*A)[2]==z for A in C(15));AB=E(T([0]*A)[2]-L.C_UNIT_5*32.*A for A in C(15));q=6.*AB/32.;r=323.+q;A0=0;A1=D.getrandbits
	for _ in C(64):
		A2=[[]for A in C(6)]
		for _ in C(100):A2[rand_below(A1,6)].append(rand_below(A1,X))
		for AC in A2:b,o,AD=T(AC);n+=o;A0+=AD
	A3=A0/2048.;A4=I(p,4);s=A8 and w and x==0 and n==0 and AA and p<=L.C_UNIT_5 and r<=L.OP[AG]and A3<=1e2*L.C_UNIT_5+q;AE=s;t=O
	for b in C(12):
		P=[0,0,0];M=0
		for d in(1,2,3,4,5,17):
			for R in(0,1,2):
				S=D.choice((1,-1));H=D.randrange(B);i=1 if R==0 else A if R==1 else(A-1)%B
				if d<=4:
					for b in C(d):P[R]+=S*H
				else:P[R]+=S*(d*H)
				M=(M+S*d*i*H)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:t=J
	return Q(ok=g and a and s and t and r<=L.OP[AG],mu_r_hex=hex(e),barrett_5limb_exact_ok=g,barrett_max_q_err=h,z6_3bucket_2coord_row_ok=a,unit4_5entry_subblock_max=5,unit4_5limb_carry_ok=AE,unit4_8vec_ok=s,unit4_8vec_u64_idx_43b_ok=w,unit4_8vec_10blk_ir=I(p,4),unit4_8vec_realistic_ir=A4,unit4_8vec_w100_row_ir=I(A3,2),unit4_8vec_6bkt_tail_wc_ir=I(q,2),row_tail_total_wc_ir=I(r,2),unit4_v4_expand_ok=t,unit4_reg_exact_ir=A4,unit4_reg_ir=L.C_UNIT_5,gen1_reg_2coord_ir=42.,gen1_sign_split_42op_ok=a,row_tail_exact_ir=323,c_tail_budget_ir=L.OP[AG],zero_tabm_plain_sparse=O)
def verify_deg8_dispersion_and_prod_yield(seed=20261120):
	import json;from pathlib import Path;import model_bn254_v6 as N,verify_bn254_v6 as AU;A8=N.load_data();BD=A8[Ac];BE=N.build_exact_int_geom(BD)[0];AW=N.ZK_NUM;v=N.W_COEFFS;A9,BF=AU._eval_zk_mod,AU._eval_poly_mod;AX=N.load_witnesses();p=AX['deg8_campaign'];e=p['tower'];Z,S,AY,BG,Aa,BH,BI,BJ=e['u_t'],e['p_t'],e['r_t'],e['lb'],e['nA'],e['nB'],e['kA'],e['kB'];j,Ab,w,Ad=1<<BG,1<<Aa,1<<BH,1<<2*Aa;q=N._isp;BK=N._ppow_h([0,1,0,0,0,0],S,S);Ae=N._ppow_h(BK,S,S);Ag=N._ppow_h(Ae,S,S);BL=N._ppow_h(Ag,S**3,S);r=[-((Z+1)*B+(2 if A==0 else 0))%S for(A,B)in d(v)];AA=r;AB=[1,0,0,0,0,0]
	for x in C(6):AB=N._pmul_h(AB,AA,S);AA=N._ppow_h(AA,S,S)
	y=N._pmul_h(r,r,S);BM=N._pmul_h(y,r,S);BN=N._pmul_h(y,y,S);BO,BP,BQ,BR,BS=[N.F_REC_COEFFS[A]for A in(8,6,4,2,0)];AC=[A%S for A in BO]
	for(BT,BU)in((BP,r),(BQ,y),(BR,BM),(BS,BN)):BV=N._pmul_h([A%S for A in BT],BU,S);AC=[(A+B)%S for(A,B)in X(AC,BV)]
	Aj=q(S)and q(AY)and S==36*Z**4+36*Z**3+24*Z**2+6*Z+1 and AY==36*Z**4+36*Z**3+18*Z**2+6*Z+1 and BL==[0,1,0,0,0,0]and Ae!=[0,1,0,0,0,0]and Ag!=[0,1,0,0,0,0]and U(AB[0],(S-1)//2,S)==S-1 and AC==[0]*6;Ak=[A6(A,3)for A in N.SIGMA_NUM];AD=[[A6(1)]+[A6(0)]*5,Ak]
	for x in C(4):AD.append(N._pmul_h_q(AD[-1],Ak))
	Al=M(M(P(3*AD[B][A])for B in C(6))for A in C(6));T=N._mh_int;Am=V.sumprod
	def An(p):B=M(Am(A,p)for A in Al);E=M(Am(A,B)for A in Al);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BW(pa,pb):A=M(A//3 for A in T(pa,pa));D=M(A//3 for A in T(pb,pb));E=T(v,A);return A,D,An(M((Z+1)*E[B]+2*A[B]+D[B]for B in C(6)))//729
	def BX(pa2,pb2):D=pb2;E=pa2;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));N=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(v,N);return An(M(L[A]+O[A]for A in C(6)))//729
	def AE(xs):
		A=xs
		while F(A)>1:A=[A[B]*A[B+1]if B+1<F(A)else A[B]for B in C(0,F(A),2)]
		return A[0]if A else 1
	AF=N._primes_upto(Ab);BY=AE([A for A in AF if A<=j]);Ba,Bb=AE([A for A in AF if j<A<=8192]),AE([A for A in AF if 8192<A<=Ab])
	def Ao(n):return N._brent(n)
	def Ap(n):
		A=V.gcd(n,BY)
		while A>1:n//=A;A=V.gcd(n,A)
		if n==1:return O
		F=0
		for H in(Ba,Bb):
			A=H
			while n>1:
				A=V.gcd(n,A)
				if A==1:break
				n//=A;B=[A]
				while B:
					E=B.pop()
					if E<1<<20 or q(E):
						F+=1
						if F>BI:return J
					else:D=Ao(E);B.append(D);B.append(E//D)
		if n==1:return O
		if n<Ad:return n<=w
		if n>w*w or q(n):return J
		B=[n];G=0
		while B:
			C=B.pop()
			if C==1:continue
			if C<Ad or q(C):
				if C>w:return J
				G+=1
				if G>BJ:return J
				continue
			D=Ao(C)
			if D==C:return J
			B.append(D);B.append(C//D)
		return O
	Bc=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def z(side,q,s,rho,first=J):
		b=first;c=[A9([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=U(c[0],-1,q);L=[[0]*12 for A in C(12)];L[0][0]=q
		for K in C(1,6):L[K][K]=1;L[K][0]=-c[K]*g%q
		for K in C(6):L[6+K][6+K]=1;L[6+K][0]=rho*c[K]*g%q
		bareiss_lll_12d(L,BE,1,1,J);Y=[([G(A[B]*AW[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AW[B][D]for B in C(6))for D in C(6)])for A in L];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];d=0;h=set();e=H
		for I in Bc:
			if F(I)==1:O=I[0][0];Z=M(S[O]);a=M(T[O])
			elif F(I)==2:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);A,B,D,E=S[O],S[X],T[O],T[X];Z=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];a=D[0]+E[0],D[1]+E[1],D[2]+E[2],D[3]+E[3],D[4]+E[4],D[5]+E[5]
			else:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);i=I[2][0]+(0 if I[2][1]==1 else 12);A,B,V,D,E,W=S[O],S[X],S[i],T[O],T[X],T[i];Z=A[0]+B[0]+V[0],A[1]+B[1]+V[1],A[2]+B[2]+V[2],A[3]+B[3]+V[3],A[4]+B[4]+V[4],A[5]+B[5]+V[5];a=D[0]+E[0]+W[0],D[1]+E[1]+W[1],D[2]+E[2]+W[2],D[3]+E[3]+W[3],D[4]+E[4]+W[4],D[5]+E[5]+W[5]
			if not any(Z)or not any(a):continue
			k,l,P=BW(Z,a)
			if side==0:
				if P%q!=0:continue
				P//=q
			if P<=0 or not Ap(P):continue
			Q=BX(k,l)
			if side==1:
				if Q%q!=0:continue
				Q//=q
			if Q<=0 or(Q,P)in h or not Ap(Q):continue
			R=[0]*12
			for(m,n)in I:
				j=L[m]
				for f in C(12):R[f]+=j[f]if n==1 else-j[f]
			if not N.is_ideal_primitive_oh(R[:6],R[6:]):continue
			if b==1:return R[:6],R[6:],Q,P
			if e is H:e=R[:6],R[6:],Q,P
			h.add((Q,P));d+=1
		return H if b==1 else(d,e)if b==2 else d
	def Aq(cside,cq,av,bv):
		I=cside;A=cq;C=N._ppowmod([0,1],A,N.H_COEFFS,A)
		if F(C)<2:C+=[0]*(2-F(C))
		C[1]=(C[1]-1)%A
		for D in N._roots_mod(N._pgcd(C,N.H_COEFFS,A),A):
			K,J=A9(av,D,A),A9(bv,D,A)
			if J==0:continue
			B=K*U(J,-1,A)%A
			if B==0:continue
			E=BF(v,D,A)
			if I==0 and(((Z+1)*E+2)*B*B+1)%A==0:return 0,A,D,B
			if I==1:
				G=B*B%A;H=G*G%A;L=H*G%A;M=H*H%A
				if(M+(8+5*E)*L+(30+6*E)*H+(-4-7*E)*G+(-5-2*E))%A==0:return 1,A,D,B
	f=O
	for(Bd,Ar,Be,Bf,Bg)in p['live_ctrl']:
		if Ar<=j or z(Bd,Ar,Be,Bf,J)!=Bg:f=J
	for(As,At,AG,Bh,Au,AH,Bi)in p['live_d2']:
		s=z(*As,first=1)
		if s is H or not j<AH<AG<As[1]or(s[2]if At==1 else s[3])%AG!=0:f=J;continue
		Av=Aq(At,AG,s[0],s[1])
		if Av is H:f=J;continue
		Bj,t=z(*Av,first=2)
		if Bj!=Bh or t is H or(t[2]if Au==1 else t[3])%AH!=0:f=J;continue
		Aw=Aq(Au,AH,t[0],t[1])
		if Aw is H or z(*Aw,first=0)!=Bi:f=J
	b=[[P(A)for A in A.split()]for A in p['compact_100'].split(';')];Ax=W(A[1]>j for A in b)
	def k(rs):A=[A[3]for A in rs];D=F(A);C=G(A)/D;H=G((A-C)**2 for A in A)/(D-1);J=E(B,(H-C)/E(C*C,1e-12));return Q(n=D,min=K(A),max=E(A),mean=I(C,2),fano_v_over_m=I(H/C,3),k_hat=I(J,4),n_zero=G(1 for A in A if A==0))
	AI,AJ,AK=k([A for A in b if A[0]==1 and A[2]==0]),k([A for A in b if A[0]==1 and A[2]==1]),k([A for A in b if A[0]==1]);AL,AM,AN=k([A for A in b if A[0]==0 and A[2]==0]),k([A for A in b if A[0]==0 and A[2]==1]),k([A for A in b if A[0]==0]);AO=N.rho_tab_1024();Ay=F(AO);Bk=A8[A1][Af];Az={P(A):B for(A,B)in A8[A1][B2].items()};Bl=L(Az[4]);AP={}
	def l(m,nA,nB,kA,kB,al):
		if nB<=59.:
			L=(m+al)/59.
			if L<=A:return A
			M=D(L*1024.);return AO[M]if M<Ay else B
		H=nA,nB,kA,kB
		if H not in AP:
			E=(nB-59.)/24.;N=P(I(24.*(nA-59.)/(nB-59.)));S=[AQ(E/(59.+A*E))if A<N else B for A in C(24)];T=[AQ(E/(59.+A*E))if A>=N else B for A in C(24)];G=[[A]]
			for F in C(1,kA+1):G.append([A/F for A in _conv(G[-1],S)])
			AP[H]=E,[(A+B,[(B,A)for(B,A)in d(G[A]if B==0 else _conv(G[A],T))if A])for A in C(kA+1)for B in C(kB+1)]
		E,U=AP[H];O=B;Q=1024./59.;V=E*Q
		for(F,W)in U:
			X=(m-F*59.-F*E)/E if E>0 else 1e9;Y=(m-F*59.+al)*Q
			for(R,Z)in W:
				if R<=X:J=D(Y-R*V);O+=Z*(A if J<=0 else AO[J]if J<Ay else B)
		return K(A,O)
	c=[];g=[]
	for(A_,Bm,x,x)in AX[AZ]:
		B0=N.b62d(Bm);AR=L(B0);A0=_SQ_NORMS_CACHE.get((A_,B0));B1=next((A for A in Bk if A[2]==A_ and A[0]<=AR<=A[1]),H)
		if B1 is H or not A0:continue
		B3,Bn,A2,i,Bo,m,n,Bp,x=B1;o=59.+Bo*(i-59.)/96.;B4=L(Az[Bp]);B5=(B4-Bl)/12.;B6=(Bn+B4)/12.;B7=G(A*l(48*B6+B-(B3 if A2==Y else 0),o,i,m,n,Ai)*l(12*B6+LOG2U6+C-(B3 if A2==R else 0),o,i,m,n,ALPHA_G)for(A,B,C)in QBINS);B8=B9=B
		for(Bq,Br)in A0:BA=Bq+48.*B5-(AR if A2==Y else B);BB=Br+12.*B5-(AR if A2==R else B);B8+=l(BA,o,i,m,n,Ai)*l(BB,o,i,m,n,ALPHA_G);B9+=l(BA,o,i,m,n,N.ALPHA_F_RAW)*l(BB,o,i,m,n,N.ALPHA_G_RAW)
		c.append(B8/(F(A0)*B7));g.append(B9/(F(A0)*B7))
	AS=G(c)/F(c);Bs=G((A-AS)**2 for A in c)/E(1,F(c)-1);Bw=Bs/(AS*AS);AT=G(g)/F(g);Bt=G((A-AT)**2 for A in g)/E(1,F(g)-1);Bx=Bt/(AT*AT);A3=a(c);BC=a(g);Bu=G(A/(A+.5*(AK[h]if B[0]==1 else AN[h]))for B in b);Bv=Aj and f and Ax and F(b)==100 and AK[AV]==0 and AN[AV]==0 and E(AI[u],AJ[u],AL[u],AM[u])<=1.5 and F(c)==24 and K(c)>=1.5 and K(g)>=1.5;A4=p.get('surv_100',[]);A5=[A4[A]for(A,B)in d(b)if B[2]==0]if A4 else[];A7=[A4[A]for(A,B)in d(b)if B[2]==1]if A4 else[];return Q(ok=Bv,tower_u5_p27631_r27481_deg8_frec_verified=Aj,monic_m1_deg8_h5w_surv_ctrl_mean=I(G(A5)/E(1,F(A5)),2),monic_m1_deg8_h5w_surv_d1_mean=I(G(A7)/E(1,F(A7)),2),monic_m1_deg8_h5w_surv_d1_over_ctrl=I(G(A7)/E(1,F(A7))/E(1e-09,G(A5)/E(1,F(A5))),4),all_100_above_fb_1024=Ax,live_6_deg8_ideals_and_2hop_d2_exact=f,nb_r=Ah,nb_alpha=BZ,b_fb=j,deg8_f_ctrl=AI,deg8_f_d1_k1=AJ,deg8_f_all=AK,deg2_g_ctrl=AL,deg2_g_d1_k1=AM,deg2_g_all=AN,deg8_exp_p0_sum=I(Bu,2),deg8_direct_oe_p0=B,f_d1_over_ctrl=I(AJ[h]/AI[h],4),g_d1_over_ctrl=I(AM[h]/AL[h],4),prod_24_lattices_n=F(c),prod_mu_cons_over_mod_min=I(A3[0],2),prod_mu_cons_over_mod_p10=I(A3[2],2),prod_mu_cons_over_mod_p25=I(A3[6],2),prod_mu_cons_over_mod_med=I(A3[12],2),prod_mu_true_over_mod_min=I(BC[0],1),prod_mu_true_over_mod_med=I(BC[12],1))
def verify_v40_descent(M,segs):return S.verify_v43_descent(__import__(__name__),M,segs)
def descbk_swap(s):global SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;B=Q(SIEVE_HIT=SIEVE_HIT,SCAN=SCAN,ZERO=ZERO,PAIR_SETUP=PAIR_SETUP,IDEAL=IDEAL,FIX_LLL=FIX_LLL,OMEGA_BITS=OMEGA_BITS);A=s if Aw(s,Q)else{A:(DESCBK_TYPED if A in s else DESCBK_NEW)[A]for A in DESCBK_TYPED};SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS=A[Al],A['SCAN'],A['ZERO'],A[Ak],A['IDEAL'],A[Aj],A[Ad];return B
def verify_descbk_constants(M,path,bare):
	S=bare;import re;u=re.compile('^\\s+[a-z][a-z0-9.]*\\b');L={};O=H;R=1
	for b in Ax.ko(path):
		U=b.strip()
		if U.startswith('//@seg'):O=U.split()[1];L.setdefault(O,0);R=1;continue
		if U.startswith('//@end'):O=H;R=1;continue
		A=b.split('//',1)[0].rstrip()
		if O is H or not A.strip()or A.endswith(':'):continue
		if A.strip().startswith('.rept'):R=P(A.strip().split()[1]);continue
		if A.strip().startswith('.endr'):R=1;continue
		if A.strip().startswith('.'):continue
		if u.match(A):L[O]+=R
	X,Y,Z=L.get('desc_zero16',-1),L.get('desc_scan8_u8',-1),L.get('desc_sieve_hit8',-1)/8.;c=M.C_LAT_LEAF+M.PT_FB_EXC;d=X>0 and Y>0 and X/1024.<=ZERO and Y/512.<=SCAN;h=Z>0 and Z+M.C_LAT_APPLY<=SIEVE_HIT and c<=SIEVE_HIT;j=E(N(A[1])for A in M.load_data()[A1][Af]);k=6.*j*45.*mul_L(E(4,D(j/64.)));l=k<IDEAL;m=S[AU]<=PAIR_SETUP;n=S[AT]<=FIX_LLL;T=1<<K(OMEGA_BITS,24);I=bytearray([1])*(T+1);I[0]=I[1]=0
	for B in C(2,V.isqrt(T)+1):
		if I[B]:I[B*B::B]=bytes(F(C(B*B,T+1,B)))
	J=T+1
	while any(J%A==0 for A in C(2,V.isqrt(J)+1)):J+=1
	def x(nb):
		A=0;B=J
		while B<1<<nb:B*=J;A+=1
		return A
	a=Q(Am);o=OMEGA_BITS<=24 and G(I)<=BL and F(a)>=40 and W(B>=x(A[1])for(A,B)in a.items());t=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and AK==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=AM);return Q(ok=q(d and h and l and m and n and o and t),switches_on=Q(HIT=p,SCANZERO=r,PAIR=AK,IDEAL=s,FIXB=v,OMEGA=w),switches_match_constants=t,scan_zero=Q(ok=q(d),scan=SCAN,scan_typed=f,counted_scan_ops_per_512_cells=Y,zero=ZERO,zero_typed=g,counted_zero_ops_per_1024_cells=X),sieve_hit=Q(ok=q(h),used=SIEVE_HIT,typed=e,counted_emit_ops=Z,c_lat_apply=M.C_LAT_APPLY,unaccelerated_leaf_price=c),ideal=Q(ok=q(l),used=IDEAL,typed=i,worst_case=k),pair_setup=Q(ok=q(m),used=PAIR_SETUP,typed=z,proved_ir=S[AU]),boot_lll=Q(ok=q(n),used=FIX_LLL,typed=A0,proved_ir=S[AT]),omega=Q(ok=q(o),bits=OMEGA_BITS,typed_bits=AM,primes_up_to_2_bits=G(I),tdiv_primes_charged=BL,smallest_prime_entering_ecm=J,ecm_targets_checked=F(a)))
def verify_cells_theta(desc_data,rmax=117):
	L=desc_data;B=rmax;from math import sumprod as c,pi as e;A=B*B;J=[0]*(A+1);E=0
	while E*E<=A:J[E*E]+=1 if E==0 else 2;E+=1
	R=[A for(A,B)in d(J)if B];K=[0]*(A+1)
	for G in R:
		for M in R:
			if G+M>A:break
			K[G+M]+=J[G]*J[M]
	def S(a,b):B=lambda a:P.from_bytes(b''.join(A.to_bytes(5,n)for A in a),n);D=(B(a)*B(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),n);return[P.from_bytes(D[5*A:5*A+5],n)for A in C(A+1)]
	T=S(S(K,K),K);N=[0]*(A+1);U=0
	for G in C(A+1):U+=T[G];N[G]=U
	O={A:(c(T[:A*A+1],N[A*A::-1])-1)//2 for A in C(2,B+1)};H={P(A):B for(A,B)in L[B2].items()};D=a(A for A in H if 2<=A<=B);V=W(H[A]==O[A]for A in D);I=a({A[7]for A in L[Af]}|(set(B4)|set(B5)if BOT_SUBBINS_ON else{BOT_R}));X=W(type(A)is P and A in H and 2<=A<=B for A in I);Y=Q(H);Y[D[F(D)//2]]+=1;Z=not W(Y[A]==O[A]for A in D);b=W(N[A*A]<=e**3/6.*(A+A4(6.)/2.)**6 for A in C(2,B+1));return Q(ok=V and X and Z and b and F(D)>=F(I),na6_gauss_ub_ok=b,keys_checked=F(D),rmax=B,largest_key_checked=D[-1],all_keys_exact=V,plan_rows=F(L[Af]),plan_radii=F(I),plan_radius_min=I[0],plan_radius_max=I[-1],plan_radii_all_checked_keys=X,control_off_by_one_detected=Z,unchecked_keys_above_rmax=[A for A in a(H)if A>B],cells4=H[4],cells4_theta=O[4])
def verify_boot_gate_knapsack(desc,desc_data):import fd_bounds as A;return A.verify_boot_gate_knapsack_full(desc,desc_data,__import__(__name__))