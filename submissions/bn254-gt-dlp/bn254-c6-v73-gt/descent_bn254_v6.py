_B=1.
_A=.0
AW='phi_dag_one'
AS='w_dag_one'
AR='c_det_one_wc'
AP='univ_boot_wc_ir_int'
AO='univ_pair_setup_p59_ir_int'
AV='n_zero'
AN='two_stage_measured_ir_log2'
AU='special_q'
AM='measured_limb_ir_log2'
AL='s_max_det'
AT='t4_geom'
Bz='c_vals'
By='phi_vals'
Bx='w_vals'
Bw='boot_dp'
AK='OMEGA_BITS'
AJ='FIX_LLL'
AI='PAIR_SETUP'
AH='SIEVE_HIT'
AD='phi_dag_one_wc'
AC='w_dag_one_wc'
AB='c_tail_z6'
AA='obs_within_uniform'
A9='exact_div_errors'
A5='inductive_sr_inv_ok'
A4='monotone_d_ok'
A3='two_stage_ok'
BC='primes16'
A2=divmod
n='little'
u='fano_v_over_m'
l='swaps'
Ai='boot'
Ah='inf'
j=complex
o='descent'
AQ='cells'
m='B'
h='mean'
A8='rec'
y='plan59'
q=list
k=bool
d=enumerate
a=sorted
Z=abs
Y='f'
X=zip
W=pow
U=all
R='g'
Q=True
P=int
O=dict
M=tuple
N=float
J=False
K=min
I=None
H=round
G=sum
E=max
D=len
B=_A
A=_B
C=range
import functools as V,math as S,stor_bound as AX
from math import exp,factorial,floor,ceil,log,log1p,log2,sqrt
from fractions import Fraction as F
import c6_adaptive as L
psurv_iv_tab=L.psurv_iv_tab
psurv_iv=L.psurv_iv
psurv512=L.psurv512
def rand_below(getrandbits,n):
	B=getrandbits;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
AY=log(2.)
A6=2e4
T=A/1024.
Bn=16
MONT5=286.
TORSION=12
WHEELS=30,210,2310,30030,510510
_EP=.05
_SP=.6
MR_ROUNDS=110
NEWTON_PP_IR=2.**29
B_MIN_ECM=32
b=2
D1=.9
D2=2.
SURV_DM=1e1
Af=A
B9=.5
Bo=.001
Bp=112.
Bq=44
Br=6.*log2(0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47)
LOG2U6=6.*log2(0x44e992b44a6909f1)
QBINS=[(1/6,-.1,-2.1),(1/6,9.5,1.2),(1/6,15.85,3.75),(1/6,22.2,6.35),(1/6,29.,9.),(1/6,50.5,18.5)]
QBINS_LO=[(-95.,-55.),(-1e1,-55.),(B,-55.),(8.,-55.),(14.,-55.),(2e1,-55.)]
BA=2.
BOOT_2GATE_ON=Q
BOOT_3GATE_ON=J
BOOT_KM1=22
BOOT_TAU15=1000.0
BOOT_KM=56
BOOT_TAU2=570.0
DET_MISS_ON=Q
DET_MISS_K_BOOT=22
FACT_R_MAX=5
EPS_LO_DET=2e-4
G_HI_ONE_ON=Q
BOUND_CELL_Q2_ON=Q
DAG_SURV_X=1.
Bs=3e1
D3=2.**27
D4=2.**26
D5=2.**70
_BKI=8.
D6=64.
DF=48
ALPHA_F=-.995
ALPHA_G=-.946
ALPHA_BOOT=8.8
BB=96.
Bt=.6869
c=96
A7=.999
_BC0=24.
D7=2.*log(59./8.)
SIEVE_HIT=2e1
SCAN=2.
ZERO=.25
PAIR_SETUP=2.**26.2
Bu=2.**33
NORMS=2.**20
TDIV=2.**20
IDEAL=2.**26
PRIME=2.**23
p=r=s=Q
t=v=w=Q
_T20=82025.
FIX_LLL=2.**40
OMEGA_BITS=E(1,B_MIN_ECM//2)
_ECM_OMEGA={}
e,f,g,z,i,A0,A1=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS
DESCBK_TYPED=O(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=A1)
DESCBK_NEW=O(SIEVE_HIT=10.6,SCAN=13/64,ZERO=10/256,PAIR_SETUP=203e5,IDEAL=2**24,FIX_LLL=170e9,OMEGA_BITS=20)
if p:SIEVE_HIT=DESCBK_NEW[AH]
if r:SCAN=DESCBK_NEW['SCAN'];ZERO=DESCBK_NEW['ZERO']
if t:PAIR_SETUP=DESCBK_NEW[AI]
if s:IDEAL=DESCBK_NEW['IDEAL']
if v:FIX_LLL=DESCBK_NEW[AJ]
if w:OMEGA_BITS=DESCBK_NEW[AK]
D8=4
D9=328,380
KNAP_ON=Q
CT_CUT=54.4
BOT_R=73
def DA(l):B=l*AY;return l-log2(B)+log2(A+A/B+2./(B*B))
def mul_L(L):return 48. if L<=2 else MONT5 if L<=5 else 22.*L*L+32.*L+21.
def Bv(nbits):A=E(b,ceil(nbits/64.));return mul_L(A),A
def lehmer_gcd_ir(nbits):A=nbits;B=E(b,ceil(A/64.));return 2.*A*(23.*B+23.)+4.*B+1e1
DB=lehmer_gcd_ir
def AZ(x):return 1.26*x/log(x)if x>=17 else 7.
def Aa(x):return AZ(x)+2.*sqrt(x)
@V.lru_cache(I)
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
Ab=M(a({P(H(2.**(A/2.)))for A in C(12,74)}))
AE={}
_ECM_BEST_C={}
_SQ_NORMS_CACHE={}
_SQ_BASIS_CACHE={}
@V.lru_cache(I)
def Ac(b1,b2,steps=256):
	B=steps;A,G=log2(b1),log2(b2)
	if G<=A:return A,(),()
	D=(G-A)/B;H=M((A+D*B,A+D*(B+1),log((A+D*(B+1))/(A+D*B)))for B in C(B));E=[_A]*(B+1)
	for F in C(B-1,-1,-1):E[F]=E[F+1]+H[F][2]
	return A,H,M(E)
_AC_F={}
def _acf(b1,b2,steps):
	C=steps;D=b1,b2,C;A=_AC_F.get(D)
	if A is I:
		E,B,F=Ac(b1,b2,C)
		if B:A=E,M(A for(A,B,B)in B),M(B for(A,B,A)in B),M(B for(A,A,B)in B),F
		else:A=E,(),(),(),F
		_AC_F[D]=A
	return A
def x(fbits,b1,b2,rt,hi=J,steps=256):
	N=rt;e=fbits;f=hi;g=H(e,6),b1,b2,f;P=AE.get(g)
	if P is not I:return P
	G=e-log2(TORSION);J,L,M,a,b=_acf(b1,b2,steps);Q=D(N);R=G/J;h=S.sumprod
	if f:
		U=floor
		if R<=A:E=A
		else:V=U(R/T);E=N[V]if V+1<Q else A/factorial(U(R))
		if M:
			W=A/(J*T);X=D(M);O=G-J
			if M[0]>=O:E+=b[0]
			else:
				F=X if M[-1]<O else P_int(O,M);c=J*T*(Q-1)
				if G-M[0]<c:E+=h(map(N.__getitem__,map(U,map(_op_d.mul,map(_op_d.sub,_it_d.repeat(G),M[:F]),_it_d.repeat(W)))),a[:F])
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
				F=X if L[-1]<O else P_int(O,L)
				if G-L[0]<=c:E+=h(map(N.__getitem__,map(d,map(_op_d.mul,map(_op_d.sub,_it_d.repeat(G),L[:F]),_it_d.repeat(W)))),a[:F])
				else:
					for Y in C(F):
						Z=G-L[Y]
						if Z<=c:E+=N[d(Z*W)]*a[Y]
				if F<X:E+=b[F]
	P=K(E,A-1e-15);AE[g]=P;return P
import bisect as _bi_x,operator as _op_d,itertools as _it_d
def P_int(PF,arr):return _bi_x.bisect_left(arr,PF)
def Ad(fbits,b1,rt):I=fbits-log2(TORSION);C=I/log2(b1);G=D(rt);F=E(C-2.,A);J=A if F<=A else rt[floor(F/T)]if floor(F/T)+1<G else A/factorial(floor(F));K=A if C<=A else rt[ceil(C/T)]if ceil(C/T)<G else B;H=sqrt(b1);return E(B,A-J/E(K,1e-300)*2./(H*log(H)))
def modinv_ir(nbits):A=nbits;B=E(1,ceil(A/64.));return 2.*A*(48.*B+41.)+1e1*B+1e1
AF={}
@V.lru_cache(I)
def branch_caps_all(nbits,b_min=B_MIN_ECM,l_min=b):
	a=l_min;T=P(ceil(nbits))-1;H=E(1,P(b_min)-1);b=H,a;J=AF.get(b)
	if J is I or D(J)<=T:
		G=E(T,2048)
		def f(b):A=E(a,b+63>>6);return mul_L(A),lehmer_gcd_ir(b),modinv_ir(b),2*b+20+63>>6,A
		U=[f(A)for A in C(G+2)];M=[B]*(G+1);N=[B]*(G+1);O=[B]*(G+1);Q=[0]*(G+1);R=[0]*(G+1)
		for A in C(G+1):
			if A<H:M[A],N[A],O[A],Q[A],R[A]=U[E(1,A+1)];continue
			c=A+1;V,W,X,Y,Z=U[c];d=A-H
			if d>=H:
				e=[H]
				for g in C(1,(c>>5)+2):
					S=g<<5
					for K in(S-11,S-10,S-1,S):
						if H<K<=d:e.append(K)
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
		J=[(M[A],N[A],O[A],Q[A],R[A])for A in C(G+1)];AF[b]=J
	return J[E(0,T)]
_AG_NTT=[]
@V.lru_cache(I)
def _AG_M(F,A):
	C,D,G,K=_AG_NTT;B=E(C(F)/N(F),C(A)/N(A));H=D(G,F);I=D(G,A+1)
	if H<I:
		J=E(K[H:I])
		if J>B:B=J
	return B
@V.lru_cache(I)
def AG(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;B=mul_tree
	if not _AG_NTT:import model_bn254_v6 as D,bisect as H;F=sorted((A,D.ntt3_F(A)/N(A))for B in C(2,54)for A in((1<<B)+1,(3<<B-1)+1));_AG_NTT.extend((D.ntt3_F,H.bisect_left,[A for(A,B)in F],[A for(B,A)in F]))
	O,P,Q,R=_AG_NTT;I=N((d+1)*(d+1))*(B+8.*A+12.);G=2*(d+1)*ceil((2*nb+20)/64.);J=2*(d+1)*ceil((2*B_MIN_ECM+20)/64.);assert 1<<E(2,ceil(log2(G)))<1<<54 and d+2<=1<<20;L=_AG_M(J,G);M=2*(d+1)*s_sum_max*(L+2e1)+(2*d+1)*(2.*B+2e1*A);return K(I,M)
@V.lru_cache(I)
def _ptree_tree_ir(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;C=s_sum_max;D=mul_tree
	if d<=1:return B
	E=d//2;return _ptree_tree_ir(E,nb,D,C,A)+_ptree_tree_ir(d-E,nb,D,C,A)+AG(d-E,nb,D,C,A)
@V.lru_cache(I)
def _ecm_wbest(A,d,G,D,V,n,h,W,F,X):
	J=N(Ah);M=0
	for H in WHEELS:
		if H>A:break
		b,__,___,C,B=_stage_ops(A,d,H);L=ceil(log2(E(2,C)));O=1.15*((H//2+B)*(6.*D+6.*X)+C*B*(3.*D+X))+(B+2*L*F)*V;I=K(C,B);S=ceil(E(C,B)/N(I));T=1+ceil(B/N(I));U=1.15*((H//2+B)*(6.*D+6.*X)+4.*(C+B)*D)+T*n+2.*L*F*V;P=_ptree_tree_ir(I,G,D,h,W);Y=AG(I,G,D,h,W);Z=1.15*(P+S*(3.*P+4.*Y+I*(D+4.*W)));a=ceil(log2(E(2,B)));Q=U+Z+(B+3.*F*C)*D+(1+(2*a+1+2*L)*F)*V;R=Q if Q<O else O
		if R<J:J=R;M=H
	return J,M
def _ecm_best(fbits,nbits,success,rt):
	F=H(N(fbits),6),P(ceil(nbits)),N(success),OMEGA_BITS;V=_ECM_BEST_C.get(F)
	if V is not I:return V
	S=H(F[0]+_EP,4);G=F[1];W,X,e,f,Y=branch_caps_all(G,B_MIN_ECM,b);g=E(b,ceil(G/64.));h=mul_L(g);K=G//OMEGA_BITS;_ECM_OMEGA[F]=K;i=(2.*MR_ROUNDS*(G+K)+8./3.*K*G)*h;L=2*K*NEWTON_PP_IR+i;Z=12.*Y+12.*K;a=log1p(-F[2]);O=I;C=N(Ah)
	for A in Ab:
		j=Aa(A);M=1.1*ceil(1.5*A)*(11.*W+1e1*Z)+j*X
		if M+L>=C:continue
		T=Ad(S,A,rt)
		if T<=B:continue
		c=x(S,A,A*3000,rt,J)*T*_SP
		if c<=1e-12 or ceil(a/log1p(-c))*M+L>=C:continue
		for d in(3000,1000,500,300,200,100,50,30,10,1):
			Q=A*d;R=x(S,A,Q,rt,J)*T*_SP
			if R<=1e-12:break
			U=ceil(a/log1p(-R))
			if U*M+L>=C:break
			if d==1:
				D=U*M+L
				if D<C:C=D;O=D,A,Q,0,R
			elif A>=WHEELS[0]:
				k,l=_ecm_wbest(A,Q,G,W,X,e,f,Y,K,Z);D=U*(M+k)+L
				if D<C:C=D;O=D,A,Q,l,R
	_ECM_BEST_C[F]=O;return O
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=I,tau2=I,b_mid1=I,tau15=I):import fd_bounds as A;return A.boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid,tau2,b_mid1,tau15)
def Ag(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B):
	BF='ecm';A2=_b3;C4=pbits_fn;BG=rho_fn;AI=desc_data;J=59.;EE=6;W={P(A):B for(A,B)in AI[AQ].items()};C5=AI['omitted_law'];Co=AI['base_prim_c6'];EF=AI[y];Cp=M(AI[Ai]);EG=M(AI['ea']);o=getattr(BG,'__globals__',{}).get('rho_tab_1024',lambda:[BG(A*T)for A in C(32770)])()
	def EH(u):
		if u<=A:return A
		C=ceil(u/T);return o[C]if C<D(o)else B
	def Cq(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(o):return A/factorial(floor(u))
		return o[B]
	def FL(rem,base):C=ceil(rem/(base*T));return A if C<=0 else o[C]if C<D(o)else B
	def Cr(u,t):A=BG(u);return BG(u-t)/A if A>B else B
	def AJ(fbits,nbits,success=.999):return _ecm_best(fbits,nbits,success,o)[0]
	def A3(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return AJ(A,nbits,success)if A>lo_bits+1e-09 else B
	@V.lru_cache(I)
	def EI(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=C4(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,H=I,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is I or L<B:B,H=L,J
		return B+DB(D)+12.*Bv(D)[0],H
	def Ap(fbits,nbits,Ns):B=E(Ns,A);C,D=EI(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def EJ(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V.lru_cache(I)
	def Cs(n,base,iA,mesh,kmax=Bn):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@V.lru_cache(I)
	def EK(m,base,n,iA,mesh,alpha,kmax=Bn):
		H=kmax;E=base;W,I=Cs(n,E,iA,mesh,H);Q=[[B,B]for A in C(H+1)];X=D(o)
		for((F,G),J)in W.items():
			L=F+G;R=K(D(J)-1,P(floor((m-L*I-L*E)/I)))if I>0 else D(J)-1
			if R<0:continue
			Y=(m-L*E+alpha)/(E*T);Z=I/(E*T);S=B
			for N in C(R+1):
				if J[N]:O=ceil(Y-N*Z);S+=J[N]*(A if O<=0 else o[O]if O<X else B)
			Q[F][G]=S
		U=[[B,B]for A in C(H+1)]
		for G in C(2):
			V=B
			for F in C(H+1):V+=Q[F][G];U[F][G]=V
		return M(M(A)for A in U)
	def Aq(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return EH((m+C)/A)
		D=EK(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	def EL(m,base,n,iA,kA,kB,mesh,alpha):
		F=alpha;C=base;m=floor(m)
		if n<=C:return Cq((m+F)/C)
		N,D=Cs(n,C,iA,mesh,kA);G=B
		for((H,I),O)in N.items():
			if H>kA or I and not kB:continue
			E=H+I
			for(J,L)in d(O):
				if L and E*C+J*D<=m:M=(m-(E*C+J*D)-E*D+F)/C;G+=L*(A if M<=A else Cq(M))
		return K(G,A)
	def A4(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*psurv512(floor(m),base,T,512))
	EM=E(B,C5[Y][3]+C5[R][3]-A);AU=EM*Co
	def BH(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(floor((slack-A-m/128.)*D8));F,H,I,K=C5[side];C=lambda xg:EL(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-D9[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(Aq(m,jb,n,iA,kA,kB,c,B)*F)
	def EN(nf,ng,n,iA,kA,kB,slack):C=slack;D=BH(Y,ceil(nf),n,iA,kA,kB,ALPHA_F,C);F=BH(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*AU
	@V.lru_cache(I)
	def f(u4,u_main,bskip=B,a0=300,a1=590):
		H=bskip;L=u4/4.;E=B
		for F in C(a0,a1):
			I=F/1e1;D=I+.1;M=2.**(log2_rels-D)*EE*Cr(u_main,D/J);G=(A if G_HI_ONE_ON else exp(-M*(A-peel_h)))if F>=544 else exp(-M*.6)
			if H>B and F>=P(E(10*CT_CUT)):G=K(A,G+H)
			E+=Cr(L,D/J)*log(D/I)*G
		return E
	import fd_bounds as _FB
	_tmf=lambda u4,k,rm:_FB.tail_markov_fact(u4,k,rm,BG)
	Ar,A5=nf_main/J,ng_main/J
	def EO(nf,ng):return(f(ceil(4.*nf/J),Ar,B)if nf else B)+(f(ceil(4.*ng/J),A5,A2)if ng else B)
	EP=2.*2.**DA(J);Ct=E(A[1]for A in QBINS);Cu=E(A[2]for A in QBINS);BI={};C6={};C7={};AV={};C8=CT_CUT;A9=P(H(10*C8));BJ,BK,EQ,As,BL,Cv,BM={},{},{},{},{},{},{}
	for(FM,(Q,BN,h))in((1,(C8,J,BOT_R)),):
		ER=2.*2.**DA(Q);FN=2.*log(Q/8.);Cw=log2(W[h]);BO=(BN+Cw)/12.;Cx=(Q+Cw)/12.
		for b in(Y,R):
			At=C9=Cy=B
			for((CA,ES,ET),(EU,EV))in X(QBINS,QBINS_LO):At+=CA*Aq(DF*BO+ES-(Q if b==Y else B),Q,Q,0,0,0,c,ALPHA_F)*Aq(12.*BO+LOG2U6+ET-(Q if b==R else B),Q,Q,0,0,0,c,ALPHA_G);Cz=DF*Cx+EU-(BN if b==Y else B);C_=12.*Cx+LOG2U6+EV-(BN if b==R else B);C9+=DAG_SURV_X*CA*A4(Cz,Q,BB)*A4(C_,Q,BB);Cy+=DAG_SURV_X*CA*A4(Cz,Q,0)*A4(C_,Q,0)
			AW=DF*BO+Ct-(Q if b==Y else B);AX=12.*BO+LOG2U6+Cu-(Q if b==R else B);AY=W[h]*At*Bt*(A-(A-A7)*((AW+AX)/2e1))*(A-EPS_LO_DET);D0=AJ(Q,AW,A7);D7=AJ(Q,AX,A7);DC=NORMS+TDIV+D0+D7+2.*A3(Q,Q,BB,A7)+IDEAL;DD=W[h]*(2.*log(Q/8.)*SIEVE_HIT+SCAN+ZERO+(4.5+30./(.7*sqrt(h))if BOUND_CELL_Q2_ON else _BC0))+ER*PAIR_SETUP
			if W[h]*DC<DD+W[h]*(C9+At)*DC:CB=BF;AY*=AU;BP=W[h]
			else:CB='sieve';AY*=E(B,A-BH(Y,ceil(AW),Q,0,0,0,ALPHA_F,BB,Q)-BH(R,ceil(AX),Q,0,0,0,ALPHA_G,BB,Q))*AU;BP=W[h]*(C9+At)
			DE=NORMS+TDIV+Ap(Q,AW,BP)+Ap(Q,AX,BP)+IDEAL;DG=2.*_T20*(ceil(E(AW,AX)/64.)*5.+1e1)+2.*A3(Q,Q,0,A7)+D0+D7;DH=K(W[h],W[h]*(Cy+At));DI=(Bu+W[h]*DE+DH*DG if CB==BF else Bu+DD+BP*DE+DH*DG)+2**40;CC=E(Bo,(A+B9*AY/Af)**-Af)if AY>B else A;BJ[b]=As[b]=CC;BK[b]=BL[b]=DI;EQ[b]=Cv[b]=AY;BM[b]=A;AV[(Q,BN),b]=O(how=CB,R=h,mu=AY,p0=CC,phi_dag=CC,c_det=A,W_log2=log2(DI/A6))
	def AZ(s,lim):return E([C for((A,B),C)in BI.items()if B==s and A[0]<lim-1e-09]+[B])
	def Aa(s,lim):return E([C for((A,B),C)in C6.items()if B==s and A[0]<lim-1e-09]+[B])
	def Ab(s,lim):return E([C for((A,B),C)in C7.items()if B==s and A[0]<lim-1e-09]+[B])
	for _rw in EF:
		v,BQ,n,Au,Av,i,j,l,_=_rw[:9];Aug,Avg,ig,jg=_rw[9:13]if D(_rw)>=13 else(Au,Av,i,j);_kf,_kg=(_rw[13],_rw[14])if DET_MISS_ON and D(_rw)>=15 else((_rw[13],0)if DET_MISS_ON and D(_rw)==14 else(0,0));_kd=_kf+_kg
		assert Au<=v and(Au<v or i==0 and j==0)and Aug<=v and(Aug<v or ig==0 and jg==0),f"non-decreasing DAG edge at ({v},{n})";e=N(Au);eg=N(Aug);DJ=log2(W[l]);BR=(BQ+DJ)/12.;DK=(v+DJ)/12.;EW=(e-J)/c if e>J else B;w=J+Av*EW if e>J else J;EWg=(eg-J)/c if eg>J else B;wg=J+Avg*EWg if eg>J else J;CD=i*w+j*e+BB;CDg=ig*wg+jg*eg+BB;CE=ceil(i*(F(P(J))+(F(Av*(Au-P(J)),c)if e>J else 0))+j*Au);CEg=ceil(ig*(F(P(J))+(F(Avg*(Aug-P(J)),c)if eg>J else 0))+jg*Aug);AA=Ac=DL=B
		for((CF,EX,EY),(EZ,Ea))in X(QBINS,QBINS_LO):Eb=DF*BR+EX-(v if n==Y else B);Ec=12.*BR+LOG2U6+EY-(v if n==R else B);AA+=CF*Aq(Eb,J,e,Av,i,j,c,ALPHA_F)*Aq(Ec,J,eg,Avg,ig,jg,c,ALPHA_G);DM=DF*DK+EZ-(BQ if n==Y else B);DN=12.*DK+LOG2U6+Ea-(BQ if n==R else B);Ac+=DAG_SURV_X*CF*A4(DM,J,CD)*A4(DN,J,CDg);DL+=DAG_SURV_X*CF*A4(DM,J,CE)*A4(DN,J,CEg)
		AB=DF*BR+Ct-(v if n==Y else B);AC=12.*BR+LOG2U6+Cu-(v if n==R else B);Ed=A-(A-A7)*((AB+AC)/2e1+i+j+ig+jg);Ee=EPS_LO_DET;CG=f(ceil(4.*AB/J),Ar,B,A9,570);CH=f(ceil(4.*AC/J),A5,A2,A9,570);CI=f(ceil(4.*AB/J),Ar,B,570,590);CJ=f(ceil(4.*AC/J),A5,A2,570,590);_mt=CG+CH+CI+CJ;_bp=E(BJ[Y],BJ[R],As[Y],As[R]);_bw=E(BK[Y],BK[R],BL[Y],BL[R]);_ml=(_tmf(ceil(4.*AB/J),_kf,FACT_R_MAX)+_tmf(ceil(4.*AC/J),_kg,FACT_R_MAX))if(_kd>0 and D(_rw)>=15)else(_mt/(_kd+1)if _kd>0 else B);Aw=W[l]*AA*Bt*Ed*E(B,A-Ee-_ml);DO=AJ(J,AB,A7);DP=AJ(J,AC,A7);DQ=NORMS+TDIV+DO+DP+A3(J,w,CD,A7)+A3(J,wg,CDg,A7)+(i+j+ig+jg)*PRIME+IDEAL;DR=W[l]*(2.*log(J/8.)*SIEVE_HIT+SCAN+ZERO+(4.5+30./(.7*sqrt(l))if BOUND_CELL_Q2_ON else _BC0))+EP*PAIR_SETUP
		if W[l]*DQ<DR+W[l]*(Ac+AA)*DQ:CK=BF;Aw*=AU;BS=W[l]
		else:CK='sieve';Aw*=E(B,A-BH(Y,ceil(AB),e,Av,i,j,ALPHA_F,BB)-BH(R,ceil(AC),eg,Avg,ig,jg,ALPHA_G,BB))*AU;BS=W[l]*(Ac+AA)
		DS=NORMS+TDIV+Ap(J,AB,BS)+Ap(J,AC,BS)+IDEAL;Ef=2.*_T20*(ceil(E(AB,AC)/64.)*5.+1e1);DT=Ef+A3(J,w,CE,A7)+A3(J,wg,CEg,A7)+(i+j+ig+jg)*PRIME+DO+DP;DU=K(W[l],W[l]*(DL+AA));Eg=(Bu+W[l]*DS+DU*DT if CK==BF else Bu+DR+BS*DS+DU*DT)+2**40;DV=E(Bo,(A+B9*Aw/Af)**-Af)if Aw>B else A;_kc=_kd if _kd>0 else _mt;Eh=i*Aa(Y,w)+ig*Aa(R,wg)+j*Aa(Y,e)+jg*Aa(R,eg)+(_kc*_bp if _kd>0 else CG*BJ[Y]+CH*BJ[R]+CI*As[Y]+CJ*As[R]);DW=DV+Eh;DX=Eg+i*AZ(Y,w)+ig*AZ(R,wg)+j*AZ(Y,e)+jg*AZ(R,eg)+(_kc*_bw if _kd>0 else CG*BK[Y]+CH*BK[R]+CI*BL[Y]+CJ*BL[R]);DY=A+i*Ab(Y,w)+ig*Ab(R,wg)+j*Ab(Y,e)+jg*Ab(R,eg)+_kc;BT=v,BQ;BI[BT,n]=DX;C6[BT,n]=DW;C7[BT,n]=DY;AV[BT,n]=O(how=CK,R=l,mu=Aw,p0=DV,phi_dag=DW,c_det=DY,W_log2=log2(DX/A6),k_miss=_kd)
	AK,DZ,x,FO=Cp;Ax,g=EG;Ad=(AK-J)/c;AD=J+DZ*Ad;Z=J+Ax*Ad;import fd_bounds as BU
	@V.lru_cache(I)
	def Ei(base,n,iA,kA,mesh,kx_i,tau_i,km_i=0,tau2_i=_A,km1_i=0,tau15_i=_A):A=km1_i;B=tau2_i;C=tau_i;return BU.df_3g(base,n,iA,kA,mesh,kx_i,C,A,tau15_i,km_i,B,_conv)if A else BU.df_2g(base,n,iA,kA,mesh,kx_i,C,km_i,B,_conv)
	Ay=BOOT_KM if BOOT_2GATE_ON else 0;Az=BOOT_TAU2 if BOOT_2GATE_ON else B;A_=J+Ay*Ad if Ay else AD;p=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>Ax and BOOT_KM1<Ay and BOOT_TAU15>Az;CL=BOOT_KM1 if p else 0;BV=BOOT_TAU15 if p else B;BW=J+CL*Ad if p else A_
	@V.lru_cache(I)
	def AL(m):
		W,E=Ei(J,N(AK),DZ,x,c,Ax,g,Ay,Az,CL,BV);O=B;P,I,M,X,Y=D(o),J*T,ceil,S.sumprod,o.__getitem__;Z,a,b,Q=_op_d.sub,_op_d.mul,_op_d.truediv,_it_d.repeat
		for(R,U)in W.items():
			L=K(D(U)-1,floor((m-R*E-R*J)/E))+1
			if L<=0:continue
			F=m-R*J+ALPHA_BOOT;A=K(L,0 if F<=_A else M(F/E))
			while A>0 and(F-(A-1)*E)/I<=_A:A-=1
			while A<L and(F-A*E)/I>_A:A+=1
			if A<L:O+=G(U[A:L])
			if A>0:
				V=(P-1)*I;H=0 if F<=V else K(A,floor((F-V)/E))
				while H>0 and M((F-(H-1)*E)/I)<P:H-=1
				while H<A and M((F-H*E)/I)>=P:H+=1
				if H<A:O+=X(map(Y,map(M,map(b,map(Z,Q(F),map(a,C(H,A),Q(E))),Q(I)))),U[H:A])
		return O
	r=AI[Bw];s=Br;AE=ceil(r['ng_hi'])
	@V.lru_cache(I)
	def CM(m):return D1*(A-.001*(m/2e1+2.*(x+1)))*Bt*AU*.5*E(B,A-EPS_LO_DET-(_tmf(ceil(4.*m/J),DET_MISS_K_BOOT,FACT_R_MAX)if DET_MISS_ON and DET_MISS_K_BOOT>0 else B))
	@V.lru_cache(I)
	def AF(m):return K(A,D2*psurv512(m-SURV_DM,Z,g,512))
	Ej=BU.joint_u2(J,Ad,c,Ax,Ay,g,Z,_conv)if BOOT_2GATE_ON else[(0,A)];Ek=BU.joint_u2(J,Ad,c,Ax,CL,g,Z,_conv)if p else[(0,A)];Da=V.lru_cache(I)(lambda m_,t_:psurv512(m_,Z,t_,512))
	@V.lru_cache(I)
	def B0(m):return K(AF(m),D2*G(B*Da(m-K(g,A+8)-SURV_DM,K(g-A,BV))for(A,B)in Ek))if p else B
	@V.lru_cache(I)
	def B1(m):return (K(B0(m),D2*G(B*Da(m-K(g,A+8)-SURV_DM,K(g-A,Az))for(A,B)in Ej))if p else AF(m))if BOOT_2GATE_ON else B
	import model_bn254_v6 as El;BX=Bv(1975)[0];Em=(1<<31)*BX;Db=lambda da,db:El.ntt3_F(63*(da+db+1))+(da+db+1)*4.*BX;En=G((1<<31-A)*6.*Db(1<<A,1<<A)for A in C(32));Eo=G((1<<32-A)*G(2.*Db(2<<A,2<<A)for A in C(A))for A in C(1,32));BY=Em+En+Eo+(1<<32)*(1224500+2.*BX)+61.*(1<<32)*BX+1975.*IDEAL;B2=N(1<<59);assert BY<B2 and log2(BY)<=58.324;Ae=64;Dc=10611996;AM=Dc;Dd=0
	for De in C(2,Ae+1):
		while AM%De==0:AM//=De
	for t in C(1,Ae):
		CN=1
		for CO in C(1,Ae+1):CN=CN*(t*Ae+CO)%Dc
		if S.gcd(AM,CN%AM)>1:
			Dd+=1
			for Df in C(t*Ae+1,(t+1)*Ae+1):
				while AM%Df==0:AM//=Df
	assert AM==1 and Dd==2;z=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def Ep(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=z(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=z(B,G,n)[:A]
		return B[:d]
	def BZ(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=Ep(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=z(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=z(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	Ah=13199;CP=[1]
	for CO in C(1,9):CP=z(CP,[CO,1],Ah)
	AN=[[[-A*8%Ah,1]for A in C(8)]]
	while D(AN[-1])>1:AN.append([z(AN[-1][2*A],AN[-1][2*A+1],Ah)for A in C(0,D(AN[-1])//2)])
	CQ=[BZ(CP,AN[-1][0],Ah)]
	for Dg in reversed(AN[:-1]):CQ=[BZ(CQ[A//2],Dg[A],Ah)for A in C(D(Dg))]
	assert[A[0]for A in CQ]==[S.prod(A*8+B for B in C(1,9))%Ah for A in C(8)];CR=Ap(Z,AE,2.**Bq);Ba=AJ(Z,AE,.999)+A3(Z,BW,g,.999)+(x+1)*PRIME if BOOT_2GATE_ON else AJ(Z,AE,.999)+A3(Z,AD,g,.999)+(x+1)*PRIME+B2;Bb=A3(BW,A_,BV,.999)if p else B;Bc=A3(A_,AD,Az,.999)if BOOT_2GATE_ON else B;CS=FIX_LLL+D3+144.*(NORMS+D4)+D6;m=[];Aj=[];AO=[];CT=[];AG=[];Bd=[];Be=[];CU=K(CM(A)for A in C(1,AE+1))
	for AP in r[A8]:Bf=[AL(ceil(s+A/1e2+.005))for A in AP[3]];CV=G(Bf);Ac=G(AF(floor(s+A/1e2-.005))for A in AP[3]);Dh=G(B0(floor(s+A/1e2-.005))for A in AP[3]);Di=G(B1(floor(s+A/1e2-.005))for A in AP[3]);m.append(CV);CT.append((CV*CV-G(A*A for A in Bf))/2.);AG.append(Ac);Bd.append(Dh);Be.append(Di);Aj.append(CS+D(Bf)*(CR+IDEAL+_BKI)+Ac*Ba+Dh*Bb+Di*Bc);AO.append(D(Bf))
	L=D(m);AH=G(m)/L;A0=G(Aj)/L;Bg=G(CT)/L;Dj=G(AO)/L;Bh=sqrt(G((A-AH)**2 for A in m)/(L-1));Bi=sqrt(G((A-A0)**2 for A in Aj)/(L-1));Dk=Bh/sqrt(L);Dl=Bi/sqrt(L);Eq=G(((A-AH)/Bh)**3 for A in m)/L;Er=G(((A-AH)/Bh)**4 for A in m)/L;Es=G(((A-A0)/Bi)**3 for A in Aj)/L;Et=G(((A-A0)/Bi)**4 for A in Aj)/L;Bj=AH-3.*Dk;Eu=A0+3.*Dl;Dm=Dj-3.*sqrt(G((A-Dj)**2 for A in AO)/(L-1)/L);Dn=sqrt(G((A-Bg)**2 for A in CT)/(L-1)/L);Do=2.**Bs*(Bg+3.*Dn)/(Bj/BA);u=[ceil(s+B/1e2+.005)for A in r[A8]for B in A[3]];Dp=[(log2(AL(A))-log2(AL(A+8)))/8. for A in C(K(u)-80,E(u)+1,8)];Dq=K(Dp);Dr=E(Dp);Bk=CW=I
	for B3 in(Dq,Dr):
		B4=A
		for B5 in r[BC]:B4*=(A-A/B5)/(A-B5**(B3-A))
		Ds=[G(AL(ceil(s+A/1e2+.005))*2.**(B3*(B/1e2+ALPHA_BOOT))for(A,B)in X(A[3],A[5]))/B4 for A in r[A8]];CX=G(Ds)/G(m);Dt=sqrt(G((A-CX*B)**2 for(A,B)in X(Ds,m))/(L-1)/L)/AH
		if Bk is I or CX-3.*Dt<Bk-3.*CW:Bk,CW=CX,Dt
	Ev=U(AF(A)>=AF(A+1)for A in C(K(u)-2,E(u)+1))and U(AL(A)>=AL(A+1)for A in C(K(u),E(u)+1));Ak=V.lru_cache(I)(lambda m:psurv512(m,Z,g,512));Du=[floor(s+B/1e2-.005)for A in r[A8]for B in A[3]];CY=[(log2(Ak(A))-log2(Ak(A+8)))/8. for A in C(K(Du)-90,E(Du)+1,8)];Dv=K(CY);Bl=B
	for B3 in(K(CY),E(CY)):
		B4=A
		for B5 in r[BC]:B4*=(A-A/B5)/(A-B5**(B3-A))
		Dw=[G(AF(floor(s+A/1e2-.005))*2.**(B3*B/1e2)for(A,B)in X(A[3],A[5]))/B4 for A in r[A8]];Dx=G(Dw)/G(AG);Ew=sqrt(G((A-Dx*B)**2 for(A,B)in X(Dw,AG))/(L-1)/L)/(G(AG)/L);Bl=E(Bl,Dx+3.*Ew)
	Ex=2.**(A+1e1*Dv)/Bl;Al=[B]*161;Al[0]=A;CZ={}
	for B6 in r[BC]:
		if B6<=256:
			B7=[B]*161;Ca=A;Dy=A/B6;Ey=A-Dy;t=0;Ez=log2(B6)
			while Ca>1e-13:
				AR=P(H(t*Ez))
				if AR>160:break
				BZ=Ey*Ca
				for B8 in C(161-AR):B7[B8+AR]+=Al[B8]*BZ
				Ca*=Dy;t+=1
			Al=B7
		else:Bm=P(H(log2(B6)));CZ[Bm]=CZ.get(Bm,B)+A/B6
	for(Bm,Dz)in a(CZ.items()):
		B7=[B]*161;Cb=exp(-Dz);t=0
		while Cb>1e-14:
			AR=t*Bm
			if AR>160:break
			for B8 in C(161-AR):B7[B8+AR]+=Al[B8]*Cb
			t+=1;Cb*=Dz/t
		Al=B7
	Cc={}
	for(E_,AA)in d(Al):
		if AA>1e-08:D_=E_+1&~1;Cc[D_]=Cc.get(D_,B)+AA
	E0=q(Cc.items());Cd=V.lru_cache(I)(lambda m:AL(m-ALPHA_BOOT));F0=V.lru_cache(I)(lambda m:G(B*Cd(m-A)for(A,B)in E0));F1=V.lru_cache(I)(lambda m:G(B*Ak(m-A)for(A,B)in E0));Ce=[];Cf=[];B_=[]
	for AP in r[A8]:
		E1=E2=z=B
		for(E3,F2)in X(AP[3],AP[5]):Cg=ceil(s+E3/1e2+.005);C0=floor(s+E3/1e2-.005);E4=P(H(F2/1e2))+1&~1;E1+=Cd(Cg-E4)*(Cd(Cg)/F0(Cg));E2+=Ak(C0-E4)*(Ak(C0)/F1(C0));z+=Ak(C0)
		Ce.append(E1);Cf.append(E2);B_.append(z)
	E5=G(Ce)/G(m);F3=sqrt(G((A-E5*B)**2 for(A,B)in X(Ce,m))/(L-1)/L)/(G(m)/L);E6=G(Cf)/G(B_);F4=sqrt(G((A-E6*B)**2 for(A,B)in X(Cf,B_))/(L-1)/L)/(G(B_)/L);E7=[CS+A*(CR+IDEAL+_BKI)+4.*(B*Ba+C*Bb+D*Bc)for(A,B,C,D)in X(AO,AG,Bd,Be)];E8=G(E7)/L;E9=E8+3.*sqrt(G((A-E8)**2 for A in E7)/(L-1)/L);Am=CU*(Bj/BA)*(A-Do);FP=Bj;F5=EO(B,AE);FQ=G(AG)/G(AO);An=Eu;BD=(2.**Bq+144.)/Dm*An;C1=2.*EJ(Z)+D5;C2=x*AZ(Y,AD)+AZ(Y,N(AK));Ao=x*Aa(Y,AD)+Aa(Y,N(AK));C3=x*Ab(Y,AD)+Ab(Y,N(AK));BE=a(A[0]for A in BI if A[1]==Y);Ch=O(on=k(KNAP_ON),rows=BE,w_vals=[BI[A,Y]for A in BE],phi_vals=[C6[A,Y]for A in BE],c_vals=[C7[A,Y]for A in BE],params=O(LB=J,x_ea=Z,nA=AD,nB=N(AK),kA=x,tau=g));AS,AT,Ci=C2,Ao,C3
	if KNAP_ON:F6,F7=(A_,BOOT_TAU2)if BOOT_2GATE_ON else(I,I);F8,F9=(BW,BOOT_TAU15)if p else(I,I);EA,EB,EC=[boot_gate_knapsack(BE,Ch[A],J,Z,AD,N(AK),x,g,F6,F7,F8,F9)for A in(Bx,By,Bz)];AS=K(Ag(EA[0]),C2);AT=K(Ag(EB[0]),Ao);Ci=K(Ag(EC[0]),C3);Ch.update(w_cfg=EA[1],phi_cfg=EB[1],c_cfg=EC[1])
	Cj=f(ceil(4.*AE/J),Ar,B,A9,570);Ck=f(ceil(4.*AE/J),Ar,B,570,590);_cb=DET_MISS_K_BOOT if DET_MISS_ON and DET_MISS_K_BOOT>0 else(Cj+Ck);Cl=_cb*E(BK[Y],BL[Y]);Cm=_cb*E(BJ[Y],As[Y]);Cn=_cb;AS+=Cl;C2+=Cl;AT+=Cm;Ao+=Cm;Ci+=Cn;C3+=Cn;A1=A/(A-AT)if AT<A else I;FA=A/(A-Ao)if Ao<A else I;FB=A1/Am;FC=An/Am+BD+AS+(B2 if BOOT_2GATE_ON else B);FD=C1+A1*FC;ED=2.*FD/A6;FE=CU*(Bj/4.-2.**Bs*(Bg+3.*Dn));FF=log2(2.*(C1+A1*(An/FE+BD+AS))/A6);FG=log2(2.*(C1+A1*(E9/Am+BD*E9/An+AS))/A6);FH=log2(ED);FI=ED/2.**Bp;FJ=log2(2.*A1*AS/A6);FK=log2(2.*(C1+A1*(An/Am+BD))/A6);return O(ok=AT<=.6 and A1 is not I and A1<5. and BY<B2,mode='pure_k1_boole_wald_iid_dp_boot',nodes=D(AV),lb=J,nb_r=Af,nb_alpha=B9,p0_floor=Bo,base_prim=Co,counted_frac=AU,two_log=FH,desc_cap_log2=Bp,markov_cap_fail=FI,two_dag=FJ,two_boot_exp=FK,boot_split_ps_ir_log2=H(log2(BY),3),boot_split_det_charge_log2=H(log2(B2),3),boot_cfg=q(Cp),boot_dp_lattices=L,boot_dp_mean_k=G(AO)/L,boot_dp_E_mean=AH,boot_dp_E_se=Dk,boot_dp_E_cv=H(Bh/AH,4),boot_dp_E_min_ratio=H(K(m)/AH,4),boot_dp_E_skew=H(Eq,3),boot_dp_E_kurt=H(Er,2),boot_dp_W_mean_log2=log2(A0),boot_dp_W_se_rel=Dl/A0,boot_dp_W_cv=H(Bi/A0,4),boot_dp_W_max_ratio=H(E(Aj)/A0,4),boot_dp_W_skew=H(Es,3),boot_dp_W_kurt=H(Et,2),boot_dp_K_min=K(AO),boot_dp_K_lo=Dm,boot_dp_Q_mean=Bg,boot_dp_pair_loss=Do,boot_dp_strip_ir=CR,boot_dp_cst_min=CU,boot_dp_cst_used_min_max=[K(CM(A)for A in set(u)),E(CM(A)for A in set(u))],boot_dp_slope_lo=Dq,boot_dp_slope_hi=Dr,boot_dp_first_moment_factor=Bk,boot_dp_first_moment_factor_se=CW,boot_dp_surv_monotone=Ev,boot_dp_ecm_ir=Ba,boot_dp_fix_ir=CS,boot_dp_surv_per_lattice=G(AG)/L,boot_charge=BA,boot_two_log_if_charge4=FF,boot_two_log_if_survivors_x4=FG,boot_dp_overshoot_share=BD/(An/Am),boot_dp_ecm_share_of_W=G(A*Ba+B*Bb+C*Bc for(A,B,C)in X(AG,Bd,Be))/L/A0,boot_2gate_on=k(BOOT_2GATE_ON),boot_3gate_on=k(p),boot_3gate_b_mid1=BW,boot_3gate_tau15=BV,boot_3gate_g15_surv=G(Bd)/L,boot_3gate_g15_ecm_ir=Bb,boot_2gate_b_mid=A_,boot_2gate_tau2=Az,boot_2gate_g2_surv=G(Be)/L,boot_2gate_g2_ecm_ir=Bc,boot_2gate_mono=U(B1(A)>=B1(A+1)and B1(A)<=AF(A)and(not p or B0(A)>=B0(A+1)and B1(A)<=B0(A)<=AF(A))for A in C(K(u)-2,E(u)+1)),boot_dp_surv_slope_lo=Dv,boot_dp_surv_smallprime_factor=Bl,boot_dp_surv_margin=Ex,boot_dp_first_moment_exact_nl=H(E5,4),boot_dp_first_moment_exact_nl_se=H(F3,4),boot_dp_surv_exact_nl=H(E6,4),boot_dp_surv_exact_nl_se=H(F4,4),boot_dp_ng_hi=AE,boot_x_ea=H(Z,4),boot_root_retained_bytes_log2=H(log2(C4(0,Z,A)/8.),4),boot_root_bytes_log2=H(log2(8.*C4(0,Z,A)/8.),4),boot_prob=Am,boot_miss=F5,phi_dag_one=AT,p_boot_tree=AT,e_runs_per_log=A1,e_trials_per_log=FB,c_det_one=Ci,w_dag_one=AS,w_dag_one_wc=C2,phi_dag_one_wc=Ao,e_runs_per_log_wc=FA,c_det_one_wc=C3,boot_knap=Ch,bot_jcut=C8,det_miss_on=k(DET_MISS_ON),det_miss_k_boot=DET_MISS_K_BOOT if DET_MISS_ON else 0,fact_r_max=FACT_R_MAX,dag_surv_x=DAG_SURV_X,eps_lo_det=EPS_LO_DET,stage3_lo_markov_fail_ub=f(ceil(4.*AE/J),Ar,B,300,A9)/EPS_LO_DET,boot_g2_full_g1_billed=k(BOOT_2GATE_ON and not p),g_hi_one_on=k(G_HI_ONE_ON),bound_cell_q2_on=k(BOUND_CELL_Q2_ON),bot_r=(BOT_R,),bot_mu=Cv,bot_p0=As,bbw=Cl,bbp=Cm,bbc=Cn,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,repeat_prob=B,mu_min=K(A['mu']for A in AV.values()),p0_max=E(A['p0']for A in AV.values()),p0_min=K(A['p0']for A in AV.values()))
def bareiss_lll_12d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=I,ret_dl=J):
	p=S.sumprod;c=12;F=[1]+[0]*c;T=[[0]*c for A in C(c)];AG=[[p(B,A[:6])for B in G6]for A in B];AH=[[p(B,A[6:])for B in G6]for A in B]
	for d in C(c):
		AI=AG[d];AJ=AH[d];W=T[d]
		for M in C(d+1):
			A8=B[M];AK=T[M];r=p(AI,A8[:6])*sa_num+p(AJ,A8[6:])*sa_den
			for A in C(M):r=(F[A+1]*r-W[A]*AK[A])//F[A]
			if M<d:W[M]=r
			else:F[d+1]=r
	A9=((dnum,dden),stage2)if stage2 is not I else((dnum,dden),)
	if not track_stats:
		for(z,A0)in A9:
			A=1
			while A<c:
				K=T[A];N=B[A]
				for D in C(A-1,-1,-1):
					P=K[D]
					if not P:continue
					L=F[D+1]
					if P>0:
						if P<<1>L:R=((P<<1)+L)//(L<<1)
						else:continue
					elif-P<<1>L:R=-(((-P<<1)+L)//(L<<1))
					else:continue
					e=B[D];i=T[D]
					if R==1:
						N[:]=map(int.__sub__,N,e)
						if D:K[:D]=map(int.__sub__,K[:D],i[:D])
					elif R==-1:
						N[:]=map(int.__add__,N,e)
						if D:K[:D]=map(int.__add__,K[:D],i[:D])
					else:
						N[:]=[N[A]-R*e[A]for A in C(12)]
						for M in C(D):K[M]-=R*i[M]
					K[D]=P-R*L
				X=F[A];f=F[A-1];g=F[A+1];b=K[A-1];s=f*g+b*b
				if A0*s<z*X*X:
					B[A-1],B[A]=N,B[A-1];j=T[A-1]
					if A>1:j[:A-1],K[:A-1]=K[:A-1],j[:A-1]
					A1=A-1
					for d in C(A+1,c):W=T[d];k=W[A1];l=W[A];W[A1]=(k*b+l*f)//X;W[A]=(k*g-l*b)//X
					F[A]=s//X;A=A1 if A>1 else 1
				else:A+=1
		return(B,F,T)if ret_dl else B
	AA=q(F);A3=E(A.bit_length()for A in F[1:]);Y=E(Z(T[A][B]).bit_length()for A in C(c)for B in C(A));a=1<<Y;AL=G(A.bit_length()for A in F[1:12]);m=AB=A4=0;AC=A5=Q
	for(z,A0)in A9:
		A=1
		while A<c:
			K=T[A];N=B[A]
			for D in C(A-1,-1,-1):
				P=K[D]
				if not P:continue
				L=F[D+1]
				if P>0:
					if P<<1>L:R=((P<<1)+L)//(L<<1)
					else:continue
				elif-P<<1>L:R=-(((-P<<1)+L)//(L<<1))
				else:continue
				e=B[D];i=T[D]
				if R==1:N[:]=map(int.__sub__,N,e)
				elif R==-1:N[:]=map(int.__add__,N,e)
				else:N[:]=[N[A]-R*e[A]for A in C(12)]
				t=P-R*L;K[D]=t
				if t>=a or t<=-a:Y=Z(t).bit_length();a=1<<Y
				for M in C(D):
					u=K[M]-R*i[M];K[M]=u
					if u>=a or u<=-a:Y=Z(u).bit_length();a=1<<Y
				AD=(Z(R).bit_length()+63)//64;A6=(L.bit_length()+63)//64;m+=12*A6*A6+(D+1)*5*AD*A6+240*AD
			for M in C(A):
				if 2*Z(K[M])>F[M+1]:A5=J
			X,f,g,b=F[A],F[A-1],F[A+1],K[A-1];h=(X.bit_length()+63)//64;m+=15*h*h
			if A0*(f*g+b*b)<z*X*X:
				B[A-1],B[A]=N,B[A-1];j=T[A-1]
				if A>1:j[:A-1],K[:A-1]=K[:A-1],j[:A-1]
				for d in C(A+1,c):
					W=T[d];k,l=W[A-1],W[A];AM=k*b+l*f;AN=k*g-l*b;v,AO=A2(AM,X);w,AP=A2(AN,X)
					if AO or AP:A4+=1
					W[A-1]=v;W[A]=w;m+=44*h*h
					if v>=a or v<=-a:Y=Z(v).bit_length();a=1<<Y
					if w>=a or w<=-a:Y=Z(w).bit_length();a=1<<Y
				s=f*g+b*b;AE,AQ=A2(s,X)
				if AQ:A4+=1
				F[A]=AE;m+=12*h*h
				if AE>AA[A]:AC=J
				AB+=1;A=A-1 if A>1 else 1
			else:A+=1
	if not U(2*Z(T[A][B])<=F[B+1]for A in C(1,c)for B in C(A)):A5=J
	x=E(A.bit_length()for A in AA[1:]);V=(x+63)//64;n=(ceil(1.5*x+9)+63)//64;y=(x+9+63)//64;A7=(ceil(.5*x+9)+63)//64;o=ceil(AL/log2(1e1/9.));AR=11*(12*n*V+60*y*A7)+275*y*V;AS=12*n*V+60*y*A7+22*V;AT=15*V*V;AU=12*V*V+440*n*V;AF=(o+11)*AR+o*AS+(2*o+11)*AT+o*AU+6188*V*V;return B,O(swaps=AB,s_max_det=o,monotone_d_ok=AC,inductive_sr_inv_ok=A5,exact_div_errors=A4,max_d_bits=A3,max_d_limbs=(A3+63)//64,max_lam_bits=Y,max_lam_limbs=(Y+63)//64,uniform_limbs=[V,n,y,A7],obs_within_uniform=(Y+63)//64<=n and(A3+63)//64<=V,measured_limb_ir_log2=H(log2(E(1,m)),2),wc_det_ir_int=AF,wc_det_ir_log2=ceil(log2(AF)*1e2)/1e2)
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
	V=U(2*Z(F[B][D])<=A[D+1]for B in C(1,D)for D in C(B));W=U(10*(A[B-1]*A[B+1]+F[B][B-1]*F[B][B-1])>=9*A[B]*A[B]for B in C(1,D));return V and W
def verify_live_bareiss_12d_lll(seed=20261120):
	import bisect,json,random;from pathlib import Path;import model_bn254_v6 as A;AF=A.load_data();v=AF[AT];c=A.build_exact_int_geom(v)[0];D=A.P_BN254;i=W(3,-1,D);AG=A.load_witnesses();Ap=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];d=0xa8ccdee3ccdbd36d;AH=[A.b62d(B)for B in AG[Ai][0][0].split()];AI=[[D if B==6+A else 0 for B in C(12)]for A in C(6)]
	for L in C(6):AJ=[1 if A==L else 0 for A in C(6)];w=[G(AJ[B]*A.ZK_NUM[B][E]for B in C(6))*i%D for E in C(6)];Aq=[3*A%D for A in A._pmul_h(AH,w,D)];Ar=[G(Ap[B][A]*Aq[A]for A in C(6))*i%D for B in C(6)];AI.append(AJ+[A-D if A>D//2 else A for A in Ar])
	def x(B_in,sn,sd,lim):G,A=bareiss_lll_12d(B_in,c,sn,sd,Q,11,40);I,B=bareiss_lll_12d(G,c,sn,sd,Q,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[AL],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=H(log2(2.**A[AM]+2.**B[AM]),2));B[A3]=A[A4]and A[A5]and A[A9]==0 and A[AA]and D<=A[AL]and B['two_stage_joint_wc_ir_log2']<lim;return I,B
	V,I=x(AI,d,1,4e1);y=verify_bareiss_910_cert(V,c,d,1)
	for AK in V:
		w=[G(AK[B]*A.ZK_NUM[B][E]for B in C(6))*i%D for E in C(6)];As=[G(AK[6+B]*A.ZK_NUM[B][E]for B in C(6))*i%D for E in C(6)]
		if A._pmul_h(AH,w,D)!=As:y=J
	AO=[[j(A,B)for(A,B)in A]for A in v['EMB_ZK']];At=[j(A,B)for(A,B)in v['EMB_W']];AP=M(M(A.real for A in A)for A in AO);AR=M(M(A.imag for A in A)for A in AO);BL=log2(AF[o][AQ]['4']);Au=random.Random(seed);X=[factorial(A)for A in C(13)];AS=[]
	for e in C(2):
		for f in C(2):
			for g in C(5):
				if(Av:=16-16*e-9*f-4*g)<0:continue
				for z in C(K(Av,12-e-f-g)+1):
					if(AV:=z+g+f+e)==0:continue
					AS.append((X[12]//(X[12-AV]*X[z]*X[g]*X[f]*X[e])*(1<<AV),(z,g,f,e)))
	Aw=[];AW=0
	for(Ax,k)in AS:AW+=Ax;Aw.append(AW)
	h=[];A0=q(V)
	for A1 in C(12):
		for L in C(A1+1,12):A0.append([V[A1][A]+V[L][A]for A in C(12)]);A0.append([V[A1][A]-V[L][A]for A in C(12)])
	for AX in A0:
		AY,AZ=AX[:6],AX[6:];Aa=E(0,E(E(Z(A)for A in AY),E(Z(A)for A in AZ),1).bit_length()-40);Ab=N(1<<Aa);Ac=[A/Ab for A in AY];Ad=[A/Ab for A in AZ];Ae=B
		for L in C(3):Af=j(S.sumprod(AP[L],Ac),S.sumprod(AR[L],Ac));Ag=j(S.sumprod(AP[L],Ad),S.sumprod(AR[L],Ad));m=A.U_BN254*At[L]*Af*Af-Ag*Ag;Ae+=log2(m.real*m.real+m.imag*m.imag)+4.*Aa
		h.append(Ae-Br-LOG2U6)
	h.sort();I['live_boot0_144_offsets_min_med_max']=[H(h[0],2),H(h[72],2),H(h[-1],2)];I['boot0_exact_match']=y;n={}
	for(Ay,Az)in((18,'sq162_g'),(23,'sq213_f')):
		k,A_,B0,B1=AG[AU][Ay];R,B2,B3=A.b62d(A_),A.b62d(B0),A.b62d(B1);B4=W(3,-1,R);A2=[1]
		for k in C(5):A2.append(A2[-1]*B2%R)
		Ah=[G(A.ZK_NUM[D][B]*A2[B]for B in C(6))*B4%R for D in C(6)];A6=Ah+[-B3*A%R for A in Ah];Aj=W(A6[0],-1,R);B5=[[R if A==0 else 0 for A in C(12)]]+[[-A6[A]*Aj%R-(R if-A6[A]*Aj%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];k,n[Az]=x(B5,1,1,34.)
	Y=(1<<220)-1;B6=[Au.randrange(-Y//2,Y//2)for A in C(11)];B7=[[Y if A==0 else 0 for A in C(12)]]+[[B6[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];k,n['sq220_wc']=x(B7,1,1,34.)
	def B8(mat,k):
		B=[[F(mat[A][B])for B in C(k)]for A in C(k)];D=F(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			G=B[A][A];D*=G
			for H in C(A+1,k):
				J=B[H][A]/G
				for I in C(A,k):B[H][I]-=J*B[A][I]
		return D
	import fd_bounds as B9;Ak,a,b=B9.verify_g6_sylvester_eigs(c);T=[P(B8(c,A))for A in C(1,7)];BA=T+[T[5]*T[A-7]for A in C(7,13)]
	def A7(d12,ln,lx,q):return G(E(_A,G(log2(ln[A])for A in C(A)),log2(d12)-2*(12-A)*log2(q)-G(log2(lx[A])for A in C(12-A)))for A in C(1,12))
	def p(d_arr,extra=0,den=10,num=9,xm=_A,s1n=0,s1d=0):B=s1n;J=d_arr;C=E(A.bit_length()for A in J);F=G(A.bit_length()for A in J[:11]);A,H,I,L=(C+63)//64,(ceil(1.5*C+9)+63)//64,(C+9+63)//64,(ceil(.5*C+9)+63)//64;M=5.5*J[11].bit_length()+143.*log2(_B/(N(B)/N(s1d)-.25))if B else F;D=ceil(E(_A,F-M)/log2(N(s1d)/N(B)))+ceil(E(_A,K(F,M)-xm)/log2(N(den)/N(num)))if B else ceil(E(_A,F-xm)/log2(N(den)/N(num)));O=11*(12*H*A+60*I*L)+275*I*A;Q=12*H*A+60*I*L+22*A;R=(D+11)*O+D*Q+(2*D+11)*(15*A*A)+D*(12*A*A+440*H*A)+6188*A*A;P=R+(11*O+11*(15*A*A)+6188*A*A if B else 0)+extra;return P,ceil(log2(P)*1e2)/1e2,C,D,[A,H,I,L]
	Al=[D**(2*A)*T[A-1]for A in C(1,7)]+[D**12*T[5]*d**(A-6)*T[A-7]for A in C(7,13)];Am=[Y*Y*BA[A-1]for A in C(1,13)];BB=[((1<<59)-1)**2]*12;BC=[1764**A*T[A-1]for A in C(1,7)]+[1764**6*T[5]*1000**(A-6)*T[A-7]for A in C(7,13)];A8=(1<<64)-1;An=[A8*A8*BC[A-1]for A in C(1,13)];AB,AC,BD,BE,BF=p(Al,0,10,9,A7(Al[11],sorted(a+[d*A for A in a]),sorted(b+[d*A for A in b],reverse=Q),D),11,40);AD,AE,BM,BG,BH=p(Am,0,10,9,A7(Am[11],sorted(a+a),sorted(b+b,reverse=Q),Y),11,40);r,s,BN,BO,BP=p(BB,13828,4,3,_A,1,2);t,u,BQ,BI,BJ=p(An,0,25,24,A7(An[11],sorted([1000*A for A in a]+[1764*A for A in a]),sorted([1000*A for A in b]+[1764*A for A in b],reverse=Q),A8),3,4);Ao=Ak and BD==I['max_d_bits']and AB<=2.**AC and AC<=38.54 and AB<=402e9 and AD<=2.**AE and AE<=32.02 and AD<2**36 and r<=2.**s and s<=24.28 and r<=PAIR_SETUP and t<=2.**u and u<=30.64 and t<2**30.64;BK=Ao and I[A4]and I[A5]and I[A9]==0 and I[AA]and I[A3]and I['wc_det_ir_log2']<4e1 and I[AN]<32. and y and U(A[A4]and A[A5]and A[A9]==0 and A[AA]and A[A3]and A[AN]<28. for A in n.values());return O(ok=BK,zero_float_lll=Q,unified_delta='9/10',input_uniform_wc=Q,input_uniform_wc_proved=Ao,g6_lambda_min_gt_50k=Ak,univ_boot_wc_ir_int=AB,univ_boot_wc_ir_log2=AC,univ_boot_s_max=BE,univ_boot_limbs=BF,univ_sq220_wc_ir_int=AD,univ_sq220_wc_ir_log2=AE,univ_sq220_s_max=BG,univ_sq220_limbs=BH,univ_pair_setup_p59_ir_int=r,univ_pair_setup_p59_ir_log2=s,pair_setup_budget_log2=H(log2(PAIR_SETUP),3),pair_setup_p59_proved=r<=PAIR_SETUP and s<=24.28,univ_lat_b2_p61_ir_int=t,univ_lat_b2_p61_ir_log2=u,univ_lat_b2_p61_s_max=BI,univ_lat_b2_p61_limbs=BJ,lat_b2_p61_proved=t<2**30.64 and u<=30.64,inductive_sr_inv_ok=Q,all_step_lam_tracked=Q,boot_p6=I,special_q_live=n)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;V=random.Random(seed);I=(1<<64)-1;b=S.gcd
	def BG(a_int,b_int,N_int,n0p):
		F=N_int;N=[a_int>>64*A&I for A in C(5)];O=[b_int>>64*A&I for A in C(5)];L=[F>>64*A&I for A in C(5)];A=[0]*7
		for P in C(5):
			Q=N[P];H=0
			for B in C(5):D=Q*O[B]+A[B]+H;A[B]=D&I;H=D>>64
			E=A[5]+H;A[5]=E&I;A[6]=E>>64;M=A[0]*n0p&I;J=A[0]+M*L[0]>>64
			for B in C(1,5):D=M*L[B]+A[B]+J;A[B-1]=D&I;J=D>>64
			E=A[5]+J;A[4]=E&I;A[5]=A[6]+(E>>64);A[6]=0
		K=G(A[B]<<64*B for B in C(6))
		if K>=F:K-=F
		return K
	def BH(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&I,F>>64&I];H=[E&I,E>>64&I];J=[B&I,B>>64&I];A=[0,0,0]
		for K in C(2):L=G[K]*H[0]+A[0];M=L&I;R=L>>64;N=G[K]*H[1]+A[1]+R;S=N&I;T=A[2]+(N>>64);O=M*n0p&I;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&I;Q=T+(P>>64);A[1]=Q&I;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AK=AL=AM=Q
	for e in C(32):
		F=V.getrandbits(318)|1<<318|1;BI=-W(F,-1,1<<64)&I;A2=V.randrange(F);A3=V.randrange(F)
		if BG(A2,A3,F,BI)!=A2*A3*W(1<<320,-1,F)%F:AK=J
		h=(1<<128)-1 if e==0 else(1<<127)+1 if e==1 else V.getrandbits(126)|1<<126|1;BJ=-W(h,-1,1<<64)&I;Ag=V.randrange(h);p=V.randrange(h)
		if BH(Ag,p,h,BJ)!=Ag*p*W(1<<128,-1,h)%h:AL=J
		f,M=A2|1,A3;AN=0
		while M>0:
			AN+=1
			if M&1==0:M>>=1
			else:
				if f<M:f,M=M,f
				if f==M:break
				f,M=M,f-M>>1
		if f!=b(A2|1,A3)or AN>640 or AN*138.+3e1>lehmer_gcd_ir(320):AM=J
	Aj=279;Ak=47<=mul_L(2)and Aj<=mul_L(5)and U(22*A*A+32*A+21<=mul_L(A)for A in C(6,101))
	def A4(n):
		if n<2 or n%2==0:return n==2
		B,D=n-1,0
		while B%2==0:B>>=1;D+=1
		for E in(2,3,5,7,11,13,17):
			if E>=n:continue
			A=W(E,B,n)
			if A in(1,n-1):continue
			for F in C(D-1):
				A=A*A%n
				if A==n-1:break
			else:return J
		return Q
	def A5(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def A6(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def A8(k,X,Z,a24,N):
		E=a24;A,B=X,Z;C,D=A5(X,Z,E,N)
		for F in bin(k)[3:]:
			if F=='1':A,B=A6(A,B,C,D,X,Z,N);C,D=A5(C,D,E,N)
			else:C,D=A6(A,B,C,D,X,Z,N);A,B=A5(A,B,E,N)
		return A,B
	BK=[A for A in C(2,180)if A4(A)];BL=[A**P(log(180)/log(A))for A in BK];A9=30;BM=[A for A in C(1,A9//2)if b(A,A9)==1]
	def Al(arr,modN):
		C=arr;B=modN;A=b(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;E,F=0,D(C)-1
		while E+1<F:
			G=(E+F)//2;H=b(C[G],I)
			if 1<H<I:return H
			if H==1:E=G
			else:F=G
		return A if 1<A<B else 1
	Am=q=r=AO=AP=AR=An=s=t=0
	for e in C(8):
		L=V.randrange(1<<16,(1<<17)-1)|1
		while not A4(L):L+=2
		X=V.randrange(1<<16,(1<<17)-1)|1
		while not A4(X)or X==L:X+=2
		AS=V.randrange(1<<221,(1<<222)-1)|1
		while not A4(AS):AS+=2
		F=L*X*AS
		for AT in C(6,14):
			Am+=1;i=(AT*AT-5)%F;AA=4*AT%F;BN=(AA-i)%F;Ao=16*i*i*i*AA%F;AU=b(Ao,F)
			if AU>1:
				if AU in(L,X):
					q+=1;r+=1;AR+=1
					if AU==L:s+=1;t+=1
				continue
			u=W(BN,3,F)*(3*i+AA)*W(Ao,-1,F)%F;j,d=W(i,3,F),W(AA,3,F);k=[d]
			for BO in BL:j,d=A8(BO,j,d,u,F);k.append(k[-1]*d%F)
			BP=k[-1]%L==0;BQ=k[-1]%X==0;BR,BS=A5(j,d,u,F);AB={1:(j,d),2:(BR,BS)}
			for v in C(3,A9//2):BT,BU=AB[v-1];BV,BW=AB[v-2];AB[v]=A6(BT,BU,j,d,BV,BW,F)
			AV,AW=A8(A9,j,d,u,F);AC,AD=A8(6,AV,AW,u,F);Ap,Aq=A8(5,AV,AW,u,F);l=1;AX=[1]
			for e in C(6,55):
				for v in BM:BX,BY=AB[v];l=l*(AC*BY-AD*BX)%F
				AX.append(l);BZ,Ba=A6(AC,AD,AV,AW,Ap,Aq,F);Ap,Aq,AC,AD=AC,AD,BZ,Ba
			g=BP or l%L==0;AE=BQ or l%X==0
			if not(g or AE):continue
			q+=1
			if g:s+=1
			if g and AE:AO+=1
			AF=Al(k,F)
			if AF in(L,X):
				r+=1;AR+=1
				if g and(AF==L or b(k[-1],F//AF)==L or b(l,F//AF)==L):t+=1
				if g and AE:AP+=1
			else:
				AY=Al(AX,F)
				if AY in(L,X):
					r+=1;An+=1
					if g and(AY==L or b(AX[-1],F//AY)==L):t+=1
					if g and AE:AP+=1
	Ar=r/N(E(1,q));As=t/N(E(1,s));import model_bn254_v6 as At;m=At.rho_tab_1024();w=At.load_data()[o];Z=set();Bb=E(A[1]for A in QBINS);Bc=E(A[2]for A in QBINS);Bd={P(A):B for(A,B)in w[AQ].items()}
	for _rw in w[y]:
		Au,Be,Av,Bf,Bg,Bh,Bi,Bj,e=_rw[:9];Bfg,Bgg,Bhg,Big=_rw[9:13]if D(_rw)>=13 else(Bf,Bg,Bh,Bi)
		AZ=N(Bf);AG=59.+Bg*(AZ-59.)/c if AZ>59. else 59.;AZg=N(Bfg);AGg=59.+Bgg*(AZg-59.)/c if AZg>59. else 59.;Bk=log2(Bd[Bj]);Aw=(Be+Bk)/12.;Bl=ceil(DF*Aw+Bb-(Au if Av==Y else B));Bm=ceil(12.*Aw+LOG2U6+Bc-(Au if Av==R else B));Ax=ceil(Bh*AG+Bi*AZ);Bn=ceil(Ax+BB);Axg=ceil(Bhg*AGg+Big*AZg);Bng=ceil(Axg+BB);Z.add((59.,Bl));Z.add((59.,Bm))
		if AG>59.+1e-09:Z.add((H(AG,4),Ax));Z.add((H(AG,4),Bn))
		if AGg>59.+1e-09:Z.add((H(AGg,4),Axg));Z.add((H(AGg,4),Bng))
	Bo,Bp,C0,e=w[Ai];Bq,Br=w['ea'];Ay=(Bo-59.)/c;Bs=H(59.+Bq*Ay,4);Bt=H(59.+Bp*Ay,4);Z.add((Bs,ceil(w[Bw]['ng_hi'])));Z.add((Bt,Br));AH=N(Ah);Aa=0;Ab=Q;Az=log2(TORSION);z=.05;A_=D(m);B0=_B/T;Ac=P
	for(A0,Bu)in a(Z):
		e,A1,p,B1,Bv=_ecm_best(A0,Bu,A7,m)
		if B1 and B1>A1:Ab=J
		B2=sqrt(A1);Bx=2./(B2*log(B2));B3=A/log2(A1);B4=E(1,P(ceil((A0-16.)/z)));B5=_SP/Bv
		for B6 in C(0,B4,20):
			B7=K(B4,B6+20);By=x(K(A0,16.+B7*z),A1,p,m,J)*B5
			for Bz in C(B6,B7):
				Ad=16.+Bz*z;B8=A0 if Ad+z>A0 else Ad+z;B9=(Ad-Az)*B3;BA=(B8-Az)*B3;Ae=B9-2. if B9>3. else A
				if Ae<=A:BC=A
				else:BD=Ac(Ae*B0);BC=m[BD]if BD+1<A_ else A/factorial(Ac(Ae))
				if BA<=A:Af=A
				else:BE=BA*B0;n=Ac(BE);n=n+1 if BE>n else n;Af=m[n]if n<A_ else B
				AI=A-BC/(Af if Af>1e-300 else 1e-300)*Bx
				if AI<B:AI=B
				AJ=By*AI
				if AJ<1.05:AJ=x(B8,A1,p,m,J)*AI*B5
				if AJ<AH:AH=AJ
				Aa+=1
	BF=Ab and AH>=A and D(Z)>=40 and Aa>=50000;B_=AK and AL and AM and Ak and q>=45 and AO>=15 and s>=40 and Ar>=.85 and As>=.85 and BF;return O(ok=B_,mont5_32_exact_ok=AK,mont2_32_exact_ok=AL,lehmer32_exact_ok=AM,cios5_exact_ir=Aj,mont5_budget_ir=MONT5,all_L_5_100_below_budget=Ak,suyama12_curves=Am,suyama12_smooth_hits=q,suyama12_isolated_single_prime=r,suyama12_multi_factor_hits=AO,suyama12_multi_factor_split=AP,suyama12_p1_hits=s,suyama12_p1_isolated=t,suyama12_p1_cond_iso_rate=H(As,4),suyama12_s1_iso=AR,suyama12_s2_iso=An,suyama12_per_curve_cond_iso_rate=H(Ar,4),ecm_1rung_t2_ok=BF,ecm_1rung_targets=D(Z),ecm_1rung_intervals_checked=Aa,ecm_1rung_min_iv_ratio=H(AH,6),ecm_1rung_w_le_b1=Ab)
def verify_live_z6_la_kernels(seed=20261120):
	import random,model_bn254_v6 as L;B=L.R_BN254;A=W(L.P_BN254,10,B);e=(1<<317)//B;V=(1<<64)-1;F=random.Random(seed);assert e<1<<64 and(A*A-A+1)%B==0
	def f(A):
		F=A<0;E=-A if F else A;G=[E>>64*A&V for A in C(5)];I=(G[4]<<3|G[3]>>61)&V;H=I*e>>64;D=E-H*B
		if D>=B:D-=B
		if D>=B:D-=B
		if D>=B or D<0:return-1,-1
		if F and D:D=B-D
		return D,E//B-H
	g=Q;h=0
	for v in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[F.randrange(-(1<<315),1<<315)for A in C(50)]:
		A6,Y=f(v)
		if A6!=v%B or Y<0 or Y>2:g=J
		if Y>h:h=Y
	a=Q
	for b in C(8):
		P=[0,0,0];M=0
		for S in(1,-1):
			for R in(0,1,2):I=F.randrange(B);P[R]+=S*I;i=1 if R==0 else A if R==1 else(A-1)%B;M=(M+S*i*I)%B
		for(j,k)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(F.randrange(-255,256),F.randrange(-255,256))for A in C(8)]:I=F.randrange(B);A7,A8=1 if j>=0 else-1,1 if k>=0 else-1;P[0]+=A7*(Z(j)*I);P[1]+=A8*(Z(k)*I);M=(M+(j+k*A)*I)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:a=J
	A9=5*(B-1)<1<<256;X=128;m=[[F.randrange(B)for A in C(32)]for A in C(X)];m[0]=[B-1]*32;c=[[[m[A][B]>>64*C&V for C in C(4)]for B in C(32)]for A in C(X)];w=(1<<43)-128;x=U(w+A<<10<=(1<<64)-1 and w+A>>32>0 for A in C(X))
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
					O=K(5,A-E);P,R=q(c[J[E]][F]),q(c[J[E]][F+1]);B+=2
					for S in C(1,O):I(P,c[J[E+S]][F]);I(R,c[J[E+S]][F+1]);B+=10
					I(T,P,1);I(U,R,1);B+=10;E+=O
				B+=5
			B+=2 if A==15 else 0;H+=A
		return[G(L[B][A]<<64*A for A in C(5))for B in C(32)],M,B
	y=0;n=0
	for z in[[0]*200]+[[F.randrange(X)for A in C(A)]for A in C(0,35)]:
		AA,o,b=T(z);n+=o
		if AA!=[G(m[B][A]for B in z)for A in C(32)]:y+=1
	A0=T([0]*15)[2];p=A0/48e1;AC=U(T([0]*(15+A))[2]-T([0]*A)[2]==A0 for A in C(15));AD=E(T([0]*A)[2]-L.C_UNIT_5*32.*A for A in C(15));r=6.*AD/32.;s=323.+r;A1=0;A2=F.getrandbits
	for _ in C(64):
		A3=[[]for A in C(6)]
		for _ in C(100):A3[rand_below(A2,6)].append(rand_below(A2,X))
		for AE in A3:b,o,AF=T(AE);n+=o;A1+=AF
	A4=A1/2048.;A5=H(p,4);t=A9 and x and y==0 and n==0 and AC and p<=L.C_UNIT_5 and s<=L.OP[AB]and A4<=1e2*L.C_UNIT_5+r;AG=t;u=Q
	for b in C(12):
		P=[0,0,0];M=0
		for d in(1,2,3,4,5,17):
			for R in(0,1,2):
				S=F.choice((1,-1));I=F.randrange(B);i=1 if R==0 else A if R==1 else(A-1)%B
				if d<=4:
					for b in C(d):P[R]+=S*I
				else:P[R]+=S*(d*I)
				M=(M+S*d*i*I)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:u=J
	return O(ok=g and a and t and u and s<=L.OP[AB],mu_r_hex=hex(e),barrett_5limb_exact_ok=g,barrett_max_q_err=h,z6_3bucket_2coord_row_ok=a,unit4_5entry_subblock_max=5,unit4_5limb_carry_ok=AG,unit4_8vec_ok=t,unit4_8vec_u64_idx_43b_ok=x,unit4_8vec_10blk_ir=H(p,4),unit4_8vec_realistic_ir=A5,unit4_8vec_w100_row_ir=H(A4,2),unit4_8vec_6bkt_tail_wc_ir=H(r,2),row_tail_total_wc_ir=H(s,2),unit4_v4_expand_ok=u,unit4_reg_exact_ir=A5,unit4_reg_ir=L.C_UNIT_5,gen1_reg_2coord_ir=42.,gen1_sign_split_42op_ok=a,row_tail_exact_ir=323,c_tail_budget_ir=L.OP[AB],zero_tabm_plain_sparse=Q)
def verify_deg8_dispersion_and_prod_yield(seed=20261120):
	import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as AW;A7=L.load_data();BA=A7[AT];BB=L.build_exact_int_geom(BA)[0];AX=L.ZK_NUM;v=L.W_COEFFS;A8,BC=AW._eval_zk_mod,AW._eval_poly_mod;AY=L.load_witnesses();p=AY['deg8_campaign'];c=p['tower'];V,N,AZ,BD,Aa,BE,BF,BG=c['u_t'],c['p_t'],c['r_t'],c['lb'],c['nA'],c['nB'],c['kA'],c['kB'];i,Ab,w,Ac=1<<BD,1<<Aa,1<<BE,1<<2*Aa;q=L._isp;BH=L._ppow_h([0,1,0,0,0,0],N,N);Ad=L._ppow_h(BH,N,N);Ae=L._ppow_h(Ad,N,N);BI=L._ppow_h(Ae,N**3,N);r=[-((V+1)*B+(2 if A==0 else 0))%N for(A,B)in d(v)];A9=r;AA=[1,0,0,0,0,0]
	for x in C(6):AA=L._pmul_h(AA,A9,N);A9=L._ppow_h(A9,N,N)
	z=L._pmul_h(r,r,N);BJ=L._pmul_h(z,r,N);BK=L._pmul_h(z,z,N);BL,BM,BN,BO,BP=[L.F_REC_COEFFS[A]for A in(8,6,4,2,0)];AB=[A%N for A in BL]
	for(BQ,BR)in((BM,r),(BN,z),(BO,BJ),(BP,BK)):BS=L._pmul_h([A%N for A in BQ],BR,N);AB=[(A+B)%N for(A,B)in X(AB,BS)]
	Ag=q(N)and q(AZ)and N==36*V**4+36*V**3+24*V**2+6*V+1 and AZ==36*V**4+36*V**3+18*V**2+6*V+1 and BI==[0,1,0,0,0,0]and Ad!=[0,1,0,0,0,0]and Ae!=[0,1,0,0,0,0]and W(AA[0],(N-1)//2,N)==N-1 and AB==[0]*6;Ah=[F(A,3)for A in L.SIGMA_NUM];AC=[[F(1)]+[F(0)]*5,Ah]
	for x in C(4):AC.append(L._pmul_h_q(AC[-1],Ah))
	Ai=M(M(P(3*AC[B][A])for B in C(6))for A in C(6));T=L._mh_int;Aj=S.sumprod
	def Ak(p):B=M(Aj(A,p)for A in Ai);E=M(Aj(A,B)for A in Ai);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BT(pa,pb):A=M(A//3 for A in T(pa,pa));D=M(A//3 for A in T(pb,pb));E=T(v,A);return A,D,Ak(M((V+1)*E[B]+2*A[B]+D[B]for B in C(6)))//729
	def BU(pa2,pb2):D=pb2;E=pa2;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));N=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(v,N);return Ak(M(L[A]+O[A]for A in C(6)))//729
	def AD(xs):
		A=xs
		while D(A)>1:A=[A[B]*A[B+1]if B+1<D(A)else A[B]for B in C(0,D(A),2)]
		return A[0]if A else 1
	AE=L._primes_upto(Ab);BV=AD([A for A in AE if A<=i]);BW,BX=AD([A for A in AE if i<A<=8192]),AD([A for A in AE if 8192<A<=Ab])
	def Al(n):return L._brent(n)
	def Am(n):
		A=S.gcd(n,BV)
		while A>1:n//=A;A=S.gcd(n,A)
		if n==1:return Q
		F=0
		for H in(BW,BX):
			A=H
			while n>1:
				A=S.gcd(n,A)
				if A==1:break
				n//=A;B=[A]
				while B:
					E=B.pop()
					if E<1<<20 or q(E):
						F+=1
						if F>BF:return J
					else:D=Al(E);B.append(D);B.append(E//D)
		if n==1:return Q
		if n<Ac:return n<=w
		if n>w*w or q(n):return J
		B=[n];G=0
		while B:
			C=B.pop()
			if C==1:continue
			if C<Ac or q(C):
				if C>w:return J
				G+=1
				if G>BG:return J
				continue
			D=Al(C)
			if D==C:return J
			B.append(D);B.append(C//D)
		return Q
	BY=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def A0(side,q,s,rho,first=J):
		b=first;c=[A8([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=W(c[0],-1,q);N=[[0]*12 for A in C(12)];N[0][0]=q
		for K in C(1,6):N[K][K]=1;N[K][0]=-c[K]*g%q
		for K in C(6):N[6+K][6+K]=1;N[6+K][0]=rho*c[K]*g%q
		bareiss_lll_12d(N,BB,1,1,J);Y=[([G(A[B]*AX[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AX[B][D]for B in C(6))for D in C(6)])for A in N];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];d=0;h=set();e=I
		for H in BY:
			if D(H)==1:O=H[0][0];Z=M(S[O]);a=M(T[O])
			elif D(H)==2:O=H[0][0];X=H[1][0]+(0 if H[1][1]==1 else 12);A,B,E,F=S[O],S[X],T[O],T[X];Z=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];a=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5]
			else:O=H[0][0];X=H[1][0]+(0 if H[1][1]==1 else 12);i=H[2][0]+(0 if H[2][1]==1 else 12);A,B,U,E,F,V=S[O],S[X],S[i],T[O],T[X],T[i];Z=A[0]+B[0]+U[0],A[1]+B[1]+U[1],A[2]+B[2]+U[2],A[3]+B[3]+U[3],A[4]+B[4]+U[4],A[5]+B[5]+U[5];a=E[0]+F[0]+V[0],E[1]+F[1]+V[1],E[2]+F[2]+V[2],E[3]+F[3]+V[3],E[4]+F[4]+V[4],E[5]+F[5]+V[5]
			if not any(Z)or not any(a):continue
			k,l,P=BT(Z,a)
			if side==0:
				if P%q!=0:continue
				P//=q
			if P<=0 or not Am(P):continue
			Q=BU(k,l)
			if side==1:
				if Q%q!=0:continue
				Q//=q
			if Q<=0 or(Q,P)in h or not Am(Q):continue
			R=[0]*12
			for(m,n)in H:
				j=N[m]
				for f in C(12):R[f]+=j[f]if n==1 else-j[f]
			if not L.is_ideal_primitive_oh(R[:6],R[6:]):continue
			if b==1:return R[:6],R[6:],Q,P
			if e is I:e=R[:6],R[6:],Q,P
			h.add((Q,P));d+=1
		return I if b==1 else(d,e)if b==2 else d
	def An(cside,cq,av,bv):
		I=cside;A=cq;C=L._ppowmod([0,1],A,L.H_COEFFS,A)
		if D(C)<2:C+=[0]*(2-D(C))
		C[1]=(C[1]-1)%A
		for E in L._roots_mod(L._pgcd(C,L.H_COEFFS,A),A):
			K,J=A8(av,E,A),A8(bv,E,A)
			if J==0:continue
			B=K*W(J,-1,A)%A
			if B==0:continue
			F=BC(v,E,A)
			if I==0 and(((V+1)*F+2)*B*B+1)%A==0:return 0,A,E,B
			if I==1:
				G=B*B%A;H=G*G%A;M=H*G%A;N=H*H%A
				if(N+(8+5*F)*M+(30+6*F)*H+(-4-7*F)*G+(-5-2*F))%A==0:return 1,A,E,B
	e=Q
	for(BZ,Ao,Ba,Bb,Bc)in p['live_ctrl']:
		if Ao<=i or A0(BZ,Ao,Ba,Bb,J)!=Bc:e=J
	for(Ap,Aq,AF,Bd,Ar,AG,Be)in p['live_d2']:
		s=A0(*Ap,first=1)
		if s is I or not i<AG<AF<Ap[1]or(s[2]if Aq==1 else s[3])%AF!=0:e=J;continue
		As=An(Aq,AF,s[0],s[1])
		if As is I:e=J;continue
		Bf,t=A0(*As,first=2)
		if Bf!=Bd or t is I or(t[2]if Ar==1 else t[3])%AG!=0:e=J;continue
		At=An(Ar,AG,t[0],t[1])
		if At is I or A0(*At,first=0)!=Be:e=J
	Z=[[P(A)for A in A.split()]for A in p['compact_100'].split(';')];Au=U(A[1]>i for A in Z)
	def j(rs):A=[A[3]for A in rs];F=D(A);C=G(A)/F;I=G((A-C)**2 for A in A)/(F-1);J=E(B,(I-C)/E(C*C,1e-12));return O(n=F,min=K(A),max=E(A),mean=H(C,2),fano_v_over_m=H(I/C,3),k_hat=H(J,4),n_zero=G(1 for A in A if A==0))
	AH,AI,AJ=j([A for A in Z if A[0]==1 and A[2]==0]),j([A for A in Z if A[0]==1 and A[2]==1]),j([A for A in Z if A[0]==1]);AK,AL,AM=j([A for A in Z if A[0]==0 and A[2]==0]),j([A for A in Z if A[0]==0 and A[2]==1]),j([A for A in Z if A[0]==0]);AN=L.rho_tab_1024();Av=D(AN);Bg=A7[o][y];Aw={P(A):B for(A,B)in A7[o][AQ].items()};Bh=log2(Aw[4]);AO={}
	def k(m,nA,nB,kA,kB,al):
		if nB<=59.:
			J=(m+al)/59.
			if J<=A:return A
			L=ceil(J*1024.);return AN[L]if L<Av else B
		G=nA,nB,kA,kB
		if G not in AO:
			D=(nB-59.)/24.;M=P(H(24.*(nA-59.)/(nB-59.)));R=[log1p(D/(59.+A*D))if A<M else B for A in C(24)];S=[log1p(D/(59.+A*D))if A>=M else B for A in C(24)];F=[[A]]
			for E in C(1,kA+1):F.append([A/E for A in _conv(F[-1],R)])
			AO[G]=D,[(A+B,[(B,A)for(B,A)in d(F[A]if B==0 else _conv(F[A],S))if A])for A in C(kA+1)for B in C(kB+1)]
		D,T=AO[G];N=B;O=1024./59.;U=D*O
		for(E,V)in T:
			W=(m-E*59.-E*D)/D if D>0 else 1e9;X=(m-E*59.+al)*O
			for(Q,Y)in V:
				if Q<=W:I=ceil(X-Q*U);N+=Y*(A if I<=0 else AN[I]if I<Av else B)
		return K(A,N)
	b=[];f=[]
	for(Ax,Bi,x,x)in AY[AU]:
		Ay=L.b62d(Bi);AP=log2(Ay);A1=_SQ_NORMS_CACHE.get((Ax,Ay));Az=next((A for A in Bg if A[2]==Ax and A[0]<=AP<=A[1]),I)
		if Az is I or not A1:continue
		A_,Bj,A2,g,Bk,l,m,Bl,x=Az[:9];_gg,_Bkg,_lg,_mg=Az[9:13]if D(Az)>=13 else(g,Bk,l,m);n=59.+Bk*(g-59.)/96.;_ng=59.+_Bkg*(_gg-59.)/96.;B0=log2(Aw[Bl]);B1=(B0-Bh)/12.;B2=(Bj+B0)/12.;B3=G(A*k(48*B2+B-(A_ if A2==Y else 0),n,g,l,m,ALPHA_F)*k(12*B2+LOG2U6+C-(A_ if A2==R else 0),_ng,_gg,_lg,_mg,ALPHA_G)for(A,B,C)in QBINS);B4=B5=B
		for(Bm,Bn)in A1:B6=Bm+48.*B1-(AP if A2==Y else B);B7=Bn+12.*B1-(AP if A2==R else B);B4+=k(B6,n,g,l,m,ALPHA_F)*k(B7,_ng,_gg,_lg,_mg,ALPHA_G);B5+=k(B6,n,g,l,m,L.ALPHA_F_RAW)*k(B7,_ng,_gg,_lg,_mg,L.ALPHA_G_RAW)
		b.append(B4/(D(A1)*B3));f.append(B5/(D(A1)*B3))
	AR=G(b)/D(b);Bo=G((A-AR)**2 for A in b)/E(1,D(b)-1);Bs=Bo/(AR*AR);AS=G(f)/D(f);Bp=G((A-AS)**2 for A in f)/E(1,D(f)-1);Bt=Bp/(AS*AS);A3=a(b);B8=a(f);Bq=G(A/(A+.5*(AJ[h]if B[0]==1 else AM[h]))for B in Z);Br=Ag and e and Au and D(Z)==100 and AJ[AV]==0 and AM[AV]==0 and E(AH[u],AI[u],AK[u],AL[u])<=1.5 and D(b)==24 and K(b)>=1.5 and K(f)>=2.5;A4=p.get('surv_100',[]);A5=[A4[A]for(A,B)in d(Z)if B[2]==0]if A4 else[];A6=[A4[A]for(A,B)in d(Z)if B[2]==1]if A4 else[];return O(ok=Br,tower_u5_p27631_r27481_deg8_frec_verified=Ag,monic_m1_deg8_h5w_surv_ctrl_mean=H(G(A5)/E(1,D(A5)),2),monic_m1_deg8_h5w_surv_d1_mean=H(G(A6)/E(1,D(A6)),2),monic_m1_deg8_h5w_surv_d1_over_ctrl=H(G(A6)/E(1,D(A6))/E(1e-09,G(A5)/E(1,D(A5))),4),all_100_above_fb_1024=Au,live_6_deg8_ideals_and_2hop_d2_exact=e,nb_r=Af,nb_alpha=B9,b_fb=i,deg8_f_ctrl=AH,deg8_f_d1_k1=AI,deg8_f_all=AJ,deg2_g_ctrl=AK,deg2_g_d1_k1=AL,deg2_g_all=AM,deg8_exp_p0_sum=H(Bq,2),deg8_direct_oe_p0=B,f_d1_over_ctrl=H(AI[h]/AH[h],4),g_d1_over_ctrl=H(AL[h]/AK[h],4),prod_24_lattices_n=D(b),prod_mu_cons_over_mod_min=H(A3[0],2),prod_mu_cons_over_mod_p10=H(A3[2],2),prod_mu_cons_over_mod_p25=H(A3[6],2),prod_mu_cons_over_mod_med=H(A3[12],2),prod_mu_true_over_mod_min=H(B8[0],1),prod_mu_true_over_mod_med=H(B8[12],1))
def verify_v40_descent(M,segs):return L.verify_v43_descent(__import__(__name__),M,segs)
def descbk_swap(s):global SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;B=O(SIEVE_HIT=SIEVE_HIT,SCAN=SCAN,ZERO=ZERO,PAIR_SETUP=PAIR_SETUP,IDEAL=IDEAL,FIX_LLL=FIX_LLL,OMEGA_BITS=OMEGA_BITS);A=s if isinstance(s,O)else{A:(DESCBK_TYPED if A in s else DESCBK_NEW)[A]for A in DESCBK_TYPED};SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS=A[AH],A['SCAN'],A['ZERO'],A[AI],A['IDEAL'],A[AJ],A[AK];return B
def verify_descbk_constants(M,path,bare):
	R=bare;import re;x=re.compile('^\\s+[a-z][a-z0-9.]*\\b');J={};L=I;Q=1
	for a in AX.ko(path):
		V=a.strip()
		if V.startswith('//@seg'):L=V.split()[1];J.setdefault(L,0);Q=1;continue
		if V.startswith('//@end'):L=I;Q=1;continue
		A=a.split('//',1)[0].rstrip()
		if L is I or not A.strip()or A.endswith(':'):continue
		if A.strip().startswith('.rept'):Q=P(A.strip().split()[1]);continue
		if A.strip().startswith('.endr'):Q=1;continue
		if A.strip().startswith('.'):continue
		if x.match(A):J[L]+=Q
	W,X,Y=J.get('desc_zero16',-1),J.get('desc_scan8_u8',-1),J.get('desc_sieve_hit',-1);b=M.C_LAT_LEAF+M.PT_FB_EXC;c=W>0 and X>0 and W/256.<=ZERO and X/64.<=SCAN;d=Y>0 and Y+M.C_LAT_APPLY<=SIEVE_HIT and b<=SIEVE_HIT;h=E(N(A[1])for A in M.load_data()[o][y]);j=6.*h*45.*mul_L(E(4,ceil(h/64.)));l=j<IDEAL;import boot_dp as _BD;m=R[AO]<=PAIR_SETUP;_o48=_BD.verify_o48_order_and_l2()['univ_boot_o48_wc_ir_int'];n=_o48<=FIX_LLL;T=1<<K(OMEGA_BITS,24);F=bytearray([1])*(T+1);F[0]=F[1]=0
	for B in C(2,S.isqrt(T)+1):
		if F[B]:F[B*B::B]=bytes(D(C(B*B,T+1,B)))
	H=T+1
	while any(H%A==0 for A in C(2,S.isqrt(H)+1)):H+=1
	def A2(nb):
		A=0;B=H
		while B<1<<nb:B*=H;A+=1
		return A
	Z=O(_ECM_OMEGA);q=OMEGA_BITS<=24 and G(F)<=_T20 and D(Z)>=40 and U(B>=A2(A[1])for(A,B)in Z.items());u=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and t==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=A1);return O(ok=k(c and d and l and m and n and q and u),switches_on=O(HIT=p,SCANZERO=r,PAIR=t,IDEAL=s,FIXB=v,OMEGA=w),switches_match_constants=u,scan_zero=O(ok=k(c),scan=SCAN,scan_typed=f,counted_scan_ops_per_64_cells=X,zero=ZERO,zero_typed=g,counted_zero_ops_per_256_cells=W),sieve_hit=O(ok=k(d),used=SIEVE_HIT,typed=e,counted_emit_ops=Y,c_lat_apply=M.C_LAT_APPLY,unaccelerated_leaf_price=b),ideal=O(ok=k(l),used=IDEAL,typed=i,worst_case=j),pair_setup=O(ok=k(m),used=PAIR_SETUP,typed=z,proved_ir=R[AO]),boot_lll=O(ok=k(n),used=FIX_LLL,typed=A0,proved_ir=_o48),omega=O(ok=k(q),bits=OMEGA_BITS,typed_bits=A1,primes_up_to_2_bits=G(F),tdiv_primes_charged=_T20,smallest_prime_entering_ecm=H,ecm_targets_checked=D(Z)))
def verify_cells_theta(desc_data,rmax=117):
	L=desc_data;B=rmax;from math import sumprod as c,pi as e;A=B*B;J=[0]*(A+1);F=0
	while F*F<=A:J[F*F]+=1 if F==0 else 2;F+=1
	R=[A for(A,B)in d(J)if B];K=[0]*(A+1)
	for G in R:
		for M in R:
			if G+M>A:break
			K[G+M]+=J[G]*J[M]
	def S(a,b):B=lambda a:P.from_bytes(b''.join(A.to_bytes(5,n)for A in a),n);D=(B(a)*B(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),n);return[P.from_bytes(D[5*A:5*A+5],n)for A in C(A+1)]
	T=S(S(K,K),K);N=[0]*(A+1);V=0
	for G in C(A+1):V+=T[G];N[G]=V
	Q={A:(c(T[:A*A+1],N[A*A::-1])-1)//2 for A in C(2,B+1)};H={P(A):B for(A,B)in L[AQ].items()};E=a(A for A in H if 2<=A<=B);W=U(H[A]==Q[A]for A in E);I=a({A[7]for A in L[y]});X=U(type(A)is P and A in H and 2<=A<=B for A in I);Y=O(H);Y[E[D(E)//2]]+=1;Z=not U(Y[A]==Q[A]for A in E);b=U(N[A*A]<=e**3/6.*(A+sqrt(6.)/2.)**6 for A in C(2,B+1));return O(ok=W and X and Z and b and D(E)>=D(I),na6_gauss_ub_ok=b,keys_checked=D(E),rmax=B,largest_key_checked=E[-1],all_keys_exact=W,plan_rows=D(L[y]),plan_radii=D(I),plan_radius_min=I[0],plan_radius_max=I[-1],plan_radii_all_checked_keys=X,control_off_by_one_detected=Z,unchecked_keys_above_rmax=[A for A in a(H)if A>B],cells4=H[4],cells4_theta=Q[4])
def verify_boot_gate_knapsack(desc,desc_data):
	A9=desc_data;H=desc;from itertools import combinations_with_replacement as An;r=H['boot_knap'];Ao=r['params'];e=[M(A)for A in r['rows']];AT,Ap,t,_=A9[Ai];AU,A0=A9['ea'];AV=A9[y];g=N(K(A[0]for A in AV));A1=(AT-g)/c;A2=g+AU*A1;q=g+Ap*A1;h=N(AT);AX=Ao==O(LB=g,x_ea=A2,nA=q,nB=h,kA=t,tau=A0)and H['lb']==g;AY=e==a((A[0],A[1])for A in AV if A[2]==R)and e[0][0]==g and U(e[A][1]==e[A+1][0]for A in C(D(e)-1))and e[-1][1]>=h;A3=lambda vs,lim:E([B for((A,C),B)in X(e,vs)if A<lim-1e-09]+[B]);AA=lambda vs:t*A3(vs,q)+A3(vs,h);AB,AE,AZ=r[Bx],r[By],r[Bz];Aa=abs(H[AC]-AA(AB)-H.get('bbw',_A))<=1e-12*max(_B,H[AC])and abs(H[AD]-AA(AE)-H.get('bbp',_A))<=1e-12*max(_B,H[AD])and abs(H[AR]-AA(AZ)-H.get('bbc',_A))<=1e-12*max(_B,H[AR])
	def w(rs,cfg,vs,val,xe,na,nb_,k,ta,fl,bm=I,t2=I,bm1=I,t15=I):K=bm1;C=na;H=cfg;B=floor if fl else N;J=[rs[A]for A in H['A']];A=rs[H[m]]if H[m]is not I else I;L=G(0 if A<xe else B(A)for(A,C)in J)+(B(E(A[0],C))if A else 0)<=B(ta);M=bm is I or G(0 if A<bm else B(A)for(A,C)in J)+(0 if not A or E(A[0],C)<bm else B(E(A[0],C)))<=B(t2);O=K is I or G(0 if A<K else B(A)for(A,C)in J)+(0 if not A or E(A[0],C)<K else B(E(A[0],C)))<=B(t15);return D(J)<=k and U(A<C for(A,B)in J)and(A is I or A[1]>C and A[0]<nb_)and L and M and O and G(F(vs[A])for A in H['A'])+(F(vs[H[m]])if A else 0)==val
	def s(rs,vs,xe,na,nb_,k,ta,fl,bm=I,t2=I,bm1=I,t15=I):
		K=bm1;B=na;M=[F(A)for A in vs];D=1
		for O in M:D=D*O.denominator//S.gcd(D,O.denominator)
		Q=[P(A*D)for A in M];H=floor if fl else N;A=lambda a,lo:0 if lo is I or a<lo else H(a);a=[(A(C,xe),A(C,K),A(C,bm),D)for((C,E),D)in X(rs,Q)if C<B];b=[(A(E(C,B),xe),A(E(C,B),K),A(E(C,B),bm),F)for((C,D),F)in X(rs,Q)if D>B and C<nb_]+[(0,0,0,0)];ta=H(ta);R=H(t15)if K is not I else 10**9;T=H(t2)if bm is not I else 10**9;L=0
		for c in C(k+1):
			for J in An(a,c):
				U=G(A[0]for A in J);V=G(A[1]for A in J);W=G(A[2]for A in J)
				if U<=ta and V<=R and W<=T:
					Y=G(A[3]for A in J)
					for(d,e,f,Z)in b:
						if U+d<=ta and V+e<=R and W+f<=T and Y+Z>L:L=Y+Z
		return F(L,D)
	AF=AG=AH=Q;Ab={}
	for(Aq,A4,Ac,A5,AI)in(('w',AB,H[AS],H[AC],H.get('bbw',_A)),('phi',AE,H[AW],H[AD],H.get('bbp',_A)),('c_det',AZ,H['c_det_one'],H[AR],H.get('bbc',_A))):Ad,Ae=(g+BOOT_KM*A1,BOOT_TAU2)if BOOT_2GATE_ON else(I,I);Ar=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>AU and BOOT_KM1<BOOT_KM and BOOT_TAU15>BOOT_TAU2;Af,Ah=(g+BOOT_KM1*A1,BOOT_TAU15)if Ar else(I,I);V,f=boot_gate_knapsack(e,A4,g,A2,q,h,t,A0,Ad,Ae,Af,Ah);AF&=abs(Ac-((K(Ag(V),A5-AI)if r['on']else A5-AI)+AI))<=1e-12*max(_B,abs(Ac));AG&=w(e,f,A4,V,A2,q,h,t,A0,Q,Ad,Ae,Af,Ah);AH&=V<=F(t)*F(A3(A4,q))+F(A3(A4,h));Ab[Aq]=O(bound=N(V),worst_row=A5,ratio=N(V)/A5,A_rows=[e[A]for A in a(f['A'])],B_row=e[f[m]]if f[m]is not I else I)
	AJ=[A for A in C(D(e))if e[A][0]>=120];Aj=[e[A]for A in AJ];i=[(5*A,5*A+5)for A in C(7)];u=[4.,2e1,7.,3e1,1e2,3.,4e1];Ak=[(Aj,[AB[A]for A in AJ],122.,q,h,4,500),(Aj,[AE[A]for A in AJ],122.,q,h,4,430),(i,[4.,A,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(i,[4.,A,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(i,u,5.,2e1,3e1,3,41),(i,u,5.,2e1,3e1,3,33),(i,[.25]*7,3.,18.,3e1,3,41)];A6=A7=AK=Q
	for(Y,b,T,L,W,Z,d)in Ak:V,f=boot_gate_knapsack(Y,b,Y[0][0],T,L,W,Z,d);A6&=V==s(Y,b,T,L,W,Z,d,J);A7&=w(Y,f,b,V,T,L,W,Z,d,J);AK&=V<boot_gate_knapsack(Y,b,Y[0][0],T,L,W,Z,Z*L+W)[0]or b[0]==.25
	for(j,l,n,o)in((15.,25.,1e1,33.),(18.,22.,12.,35.),(15.,2e1,I,I)):V,f=boot_gate_knapsack(i,u,_A,5.,2e1,3e1,3,41,j,l,n,o);A6&=V==s(i,u,5.,2e1,3e1,3,41,Q,j,l,n,o)and V>=s(i,u,5.,2e1,3e1,3,41,J,j,l,n,o);A7&=w(i,f,u,V,5.,2e1,3e1,3,41,Q,j,l,n,o)
	x=48;AL=[20261126]
	def p(n):AL[0]=AL[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(AL[0]>>33)%n
	def AM(bd,a,z,q):
		A=[A for A in bd if a<=A<=z]
		if A and p(2):return A[p(D(A))]
		B=ceil(a*q);return(B+p(floor(z*q)-B+1))/q
	z=Q;AN=AO=AP=0
	for _ in C(x):
		Al=[1+p(4)for A in C(5+p(4))];AQ=[0]
		for As in Al:AQ.append(AQ[-1]+As)
		v=[A/2. for A in AQ];Y=[(v[A],v[A+1])for A in C(D(Al))];Am=v[-1];W=AM(v,Am/2.+.5,Am,2);L=AM(v,.5,W-.5,2);T=AM(v,B,L,4);Z=1+p(3);d=(1+p(P(Z*L+W)))/2.;b=[(p(9)if p(5)else 0)/4. for A in Y];V,f=boot_gate_knapsack(Y,b,B,T,L,W,Z,d);z&=V==s(Y,b,T,L,W,Z,d,Q)and V>=s(Y,b,T,L,W,Z,d,J)and w(Y,f,b,V,T,L,W,Z,d,Q);AN+=V<boot_gate_knapsack(Y,b,B,T,L,W,Z,Z*L+W)[0];AO+=f[m]is not I;AP+=any(A%1!=0 for A in(T,L,W,d))
		if _<16 and L-T>=2.:n=T+(L-T)/3.;j=T+2.*(L-T)/3.;o=d*.85;l=d*.65;A8,At=boot_gate_knapsack(Y,b,B,T,L,W,Z,d,j,l,n,o);z&=A8==s(Y,b,T,L,W,Z,d,Q,j,l,n,o)and A8>=s(Y,b,T,L,W,Z,d,J,j,l,n,o)and w(Y,At,b,A8,T,L,W,Z,d,Q,j,l,n,o)and A8<=V
	z&=AN>=x//3 and AO>=x//4 and AP>=x//4;return O(ok=k(AX and AY and Aa and AF and AG and AH and A6 and A7 and AK and z),params_from_stored_data_ok=AX,rows_tile_ok=AY,worst_row_rederived_ok=Aa,dp_reproduces_exported_ok=AF,argmax_certificate_ok=AG,bound_le_worst_row_exact_ok=AH,equals_exhaustive_enumeration_ok=A6,reduced_argmax_certificates_ok=A7,reduced_budgets_bind_ok=AK,random_instances_ok=z,random_instances=x,random_budget_binding=AN,random_with_B_child=AO,random_fractional_edges=AP,reduced_instances=D(Ak),knap_on=r['on'],gate_binds=H[AS]<H[AC]and H[AW]<H[AD],bounds=Ab,tau=A0,kA=t,x_ea=A2,nA=q,nB=h)