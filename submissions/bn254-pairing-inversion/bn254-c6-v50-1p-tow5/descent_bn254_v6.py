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
B=.0
A=1.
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
ECM_T2_PAD=.05
SEPARATION=.6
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
BA=4.
DAG_SURV_X=A
Bs=3e1
D3=2.**27
D4=2.**26
D5=2.**70
BOOT_KEEP_IR=8.
D6=64.
DF=48
ALPHA_F=-.995
ALPHA_G=-.946
BB=96.
Bt=.6869
c=96
A7=.999
BOUND_CELL=24.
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
p=r=s=J
t=v=w=Q
TDIV20_PRIMES=82025.
FIX_LLL=2.**40
OMEGA_BITS=E(1,B_MIN_ECM//2)
_ECM_OMEGA={}
e,f,g,z,i,A0,A1=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS
DESCBK_TYPED=O(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=A1)
DESCBK_NEW=O(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=65888196.,IDEAL=i,FIX_LLL=960960331872.,OMEGA_BITS=20)
if p:SIEVE_HIT=DESCBK_NEW[AH]
if r:SCAN=DESCBK_NEW['SCAN'];ZERO=DESCBK_NEW['ZERO']
if t:PAIR_SETUP=DESCBK_NEW[AI]
if s:IDEAL=DESCBK_NEW['IDEAL']
if v:FIX_LLL=DESCBK_NEW[AJ]
if w:OMEGA_BITS=DESCBK_NEW[AK]
D8=4
D9=328,380
KNAP_ON=Q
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
	D=(G-A)/B;H=M((A+D*B,A+D*(B+1),log((A+D*(B+1))/(A+D*B)))for B in C(B));E=[.0]*(B+1)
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
		b,__,___,C,B=_stage_ops(A,d,H);L=(C-1).bit_length()if C>2 else 1;O=1.15*((H//2+B)*(6.*D+6.*X)+C*B*(3.*D+X))+(B+2*L*F)*V;I=C if C<B else B;S=((C if C>B else B)+I-1)//I;T=1+(B+I-1)//I;a=(B-1).bit_length()if B>2 else 1;U=1.15*((H//2+B)*(6.*D+6.*X)+4.*(C+B)*D)+T*n+2.*L*F*V+(B+3.*F*C)*D+(1+(2*a+1+2*L)*F)*V;R=O
		if U<(O if O<J else J):P=_ptree_tree_ir(I,G,D,h,W);Y=AG(I,G,D,h,W);Q=U+1.15*(P+S*(3.*P+4.*Y+I*(D+4.*W)));R=Q if Q<O else O
		if R<J:J=R;M=H
	return J,M
def _ecm_best(fbits,nbits,success,rt):
	F=H(N(fbits),6),P(ceil(nbits)),N(success),OMEGA_BITS;V=_ECM_BEST_C.get(F)
	if V is not I:return V
	S=H(F[0]+ECM_T2_PAD,4);G=F[1];W,X,e,f,Y=branch_caps_all(G,B_MIN_ECM,b);g=E(b,ceil(G/64.));h=mul_L(g);K=G//OMEGA_BITS;_ECM_OMEGA[F]=K;i=(2.*MR_ROUNDS*(G+K)+8./3.*K*G)*h;L=2*K*NEWTON_PP_IR+i;Z=12.*Y+12.*K;a=log1p(-F[2]);O=I;C=N(Ah)
	for A in Ab:
		j=Aa(A);M=1.1*ceil(1.5*A)*(11.*W+1e1*Z)+j*X
		if M+L>=C:continue
		T=Ad(S,A,rt)
		if T<=B:continue
		c=x(S,A,A*3000,rt,J)*T*SEPARATION
		if c<=1e-12 or ceil(a/log1p(-c))*M+L>=C:continue
		for d in(3000,1000,500,300,200,100,50,30,10,1):
			Q=A*d;R=x(S,A,Q,rt,J)*T*SEPARATION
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
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau):
	V=vals;P=kA;Q=nA;B=rows;W=D(B);assert W and B[0][0]==LB and LB<=x_ea<=Q<nB and U(B[A][1]==B[A+1][0]for A in C(W-1))and B[-1][1]>=nB and D(V)==W and U(A>=0 for A in V);c=[N(A).as_integer_ratio()for A in V];e=E(A.bit_length()-1 for(B,A)in c);R=[A<<e-B.bit_length()+1 for(A,B)in c];Y=[];f=-1
	for(A,H,J)in a((0 if A<x_ea else floor(A),-R[B],B)for(B,(A,C))in d(B)if A<Q):
		if-H>f:Y.append((A,-H,J));f=-H
	L=floor(tau);K=[[0]*(L+1)]
	for k in C(P):
		g=K[-1];Z=g[:]
		for(A,H,J)in Y:Z[A:]=[A if A>B+H else B+H for(A,B)in X(Z[A:],g)]
		K.append(Z)
	S=K[P][L];M=I
	for(J,(h,j))in d(B):
		if j>Q and h<nB:
			A=floor(E(h,Q))
			if A<=L and K[P][L-A]+R[J]>S:S=K[P][L-A]+R[J];M=J
	T=L-(floor(E(B[M][0],Q))if M is not I else 0);b=[]
	for i in C(P,0,-1):
		for(A,H,J)in Y:
			if A<=T and K[i-1][T-A]+H==K[i][T]:b.append(J);T-=A;break
	assert G(R[A]for A in b)+(R[M]if M is not I else 0)==S;return F(S,1<<e),O(A=b,B=M)
def Ag(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,b3_skip=B):
	BH=pbits_fn;An=rho_fn;x=desc_data;J=59.;DJ=6;j={P(A):B for(A,B)in x[AQ].items()};BI=x['omitted_law'];C2=x['base_prim_c6'];DK=x[y];C3=M(x[Ai]);DL=M(x['ea']);e=getattr(An,'__globals__',{}).get('rho_tab_1024',lambda:[An(A*T)for A in C(32770)])()
	def DM(u):
		if u<=A:return A
		C=ceil(u/T);return e[C]if C<D(e)else B
	def C4(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(e):return A/factorial(floor(u))
		return e[B]
	def EN(rem,base):C=ceil(rem/(base*T));return A if C<=0 else e[C]if C<D(e)else B
	def C5(u,t):A=An(u);return An(u-t)/A if A>B else B
	def Ao(fbits,nbits,success=.999):return _ecm_best(fbits,nbits,success,e)[0]
	def BJ(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return Ao(A,nbits,success)if A>lo_bits+1e-09 else B
	@V.lru_cache(I)
	def DN(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=BH(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,H=I,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is I or L<B:B,H=L,J
		return B+DB(D)+12.*Bv(D)[0],H
	def BK(fbits,nbits,Ns):B=E(Ns,A);C,D=DN(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def DO(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V.lru_cache(I)
	def C6(n,base,iA,mesh,kmax=Bn):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@V.lru_cache(I)
	def DP(m,base,n,iA,mesh,alpha,kmax=Bn):
		H=kmax;E=base;W,I=C6(n,E,iA,mesh,H);Q=[[B,B]for A in C(H+1)];X=D(e)
		for((F,G),J)in W.items():
			L=F+G;R=K(D(J)-1,P(floor((m-L*I-L*E)/I)))if I>0 else D(J)-1
			if R<0:continue
			Y=(m-L*E+alpha)/(E*T);Z=I/(E*T);S=B
			for N in C(R+1):
				if J[N]:O=ceil(Y-N*Z);S+=J[N]*(A if O<=0 else e[O]if O<X else B)
			Q[F][G]=S
		U=[[B,B]for A in C(H+1)]
		for G in C(2):
			V=B
			for F in C(H+1):V+=Q[F][G];U[F][G]=V
		return M(M(A)for A in U)
	def BL(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return DM((m+C)/A)
		D=DP(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	_dlen=D(e)
	def DQ(m,base,n,iA,kA,kB,mesh,alpha):
		F=alpha;C=base;m=floor(m)
		if n<=C:return C4((m+F)/C)
		N,D0=C6(n,C,iA,mesh,kA);G=B;invC=1024./C;dC=D0*invC
		for((H,I),O)in N.items():
			if H>kA or(I and not kB):continue
			E0=H+I;lim=int((m-E0*C)/D0)if D0>0 else len(O)-1
			if lim<0:continue
			if lim>=len(O):lim=len(O)-1
			baseM=(m-E0*(C+D0)+F)*invC
			for J in range(lim+1):
				L=O[J]
				if L:
					u=baseM-J*dC
					if u<=1024.:G+=L
					else:
						idx=int(u)
						G+=L*(e[idx]if idx+1<_dlen else A/factorial(idx>>10))
		return K(G,A)
	def Ap(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*psurv512(floor(m),base,T,512))
	DR=E(B,BI[Y][3]+BI[R][3]-A);Aq=DR*C2
	def C7(side,m,n,iA,kA,kB,alpha,slack):B=alpha;D=P(floor((slack-A-m/128.)*D8));F,H,I,L=BI[side];C=lambda xg:DQ(E(m-xg,A),J,n,iA,kA,kB,c,B)if m-xg>A else A;K=G(H[E(0,D-D9[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return K/(BL(m,J,n,iA,kA,kB,c,B)*F)
	def DS(nf,ng,n,iA,kA,kB,slack):C=slack;D=C7(Y,ceil(nf),n,iA,kA,kB,ALPHA_F,C);F=C7(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*Aq
	@V.lru_cache(I)
	def C8(u4,u_main,bskip=B):
		G=bskip;L=u4/4.;H=B
		for E in C(300,P(10*J)):
			I=E/1e1;D=I+.1;M=2.**(log2_rels-D)*DJ*C5(u_main,D/J);F=exp(-M*(A-(peel_h if E>=544 else .4)))
			if G>B and E>=550:F=K(A,F+G)
			H+=C5(L,D/J)*log(D/I)*F
		return H
	DT,DU=nf_main/J,ng_main/J
	def BM(nf,ng):return(C8(ceil(4.*nf/J),DT,B)if nf else B)+(C8(ceil(4.*ng/J),DU,b3_skip)if ng else B)
	DV=2.*2.**DA(J);DW=E(A[1]for A in QBINS);DX=E(A[2]for A in QBINS);Ar={};BN={};BO={};As={}
	def AA(s,lim):return E([C for((A,B),C)in Ar.items()if B==s and A[0]<lim-1e-09]+[B])
	def AB(s,lim):return E([C for((A,B),C)in BN.items()if B==s and A[0]<lim-1e-09]+[B])
	def AC(s,lim):return E([C for((A,B),C)in BO.items()if B==s and A[0]<lim-1e-09]+[B])
	for(n,At,f,AS,AT,Z,b,g,_)in DK:
		assert AS<=n and(AS<n or Z==0 and b==0),f"non-decreasing DAG edge at ({n},{f})";Q=N(AS);C9=log2(j[g]);Au=(At+C9)/12.;CA=(n+C9)/12.;DY=(Q-J)/c if Q>J else B;o=J+AT*DY if Q>J else J;BP=Z*o+b*Q+BB;BQ=ceil(Z*(F(P(J))+(F(AT*(AS-P(J)),c)if Q>J else 0))+b*AS);r=AD=CB=B
		for((BR,DZ,Da),(Db,Dc))in X(QBINS,QBINS_LO):Dd=DF*Au+DZ-(n if f==Y else B);De=12.*Au+LOG2U6+Da-(n if f==R else B);r+=BR*BL(Dd,J,Q,AT,Z,b,c,ALPHA_F)*BL(De,J,Q,AT,Z,b,c,ALPHA_G);CC=DF*CA+Db-(At if f==Y else B);CD=12.*CA+LOG2U6+Dc-(At if f==R else B);AD+=DAG_SURV_X*BR*Ap(CC,J,BP)*Ap(CD,J,BP);CB+=DAG_SURV_X*BR*Ap(CC,J,BQ)*Ap(CD,J,BQ)
		AE=DF*Au+DW-(n if f==Y else B);AF=12.*Au+LOG2U6+DX-(n if f==R else B);Df=A-(A-A7)*((AE+AF)/2e1+2.*(Z+b));Dg=BM(AE,AF);AU=j[g]*r*Bt*Df*E(B,A-Dg);CE=Ao(J,AE,A7);CF=Ao(J,AF,A7);CG=NORMS+TDIV+CE+CF+2.*(BJ(J,o,BP,A7)+(Z+b)*PRIME)+IDEAL;CH=j[g]*(D7*SIEVE_HIT+SCAN+ZERO+BOUND_CELL)+DV*PAIR_SETUP
		if j[g]*CG<CH+j[g]*(AD+r)*CG:BS='ecm';AU*=Aq;Av=j[g]
		else:BS='sieve';AU*=DS(AE,AF,Q,AT,Z,b,BB);Av=j[g]*(AD+r)
		CI=NORMS+TDIV+BK(J,AE,Av)+BK(J,AF,Av)+IDEAL;Dh=2.*TDIV20_PRIMES*(ceil(E(AE,AF)/64.)*5.+1e1);CJ=Dh+2.*(BJ(J,o,BQ,A7)+(Z+b)*PRIME)+CE+CF;CK=K(j[g],j[g]*(CB+r));Di=(Bu+j[g]*CI+CK*CJ if BS=='ecm'else Bu+CH+Av*CI+CK*CJ)+2**40;CL=E(Bo,(A+B9*AU/Af)**-Af)if AU>B else A;Dj=Z*(AB(Y,o)+AB(R,o))+b*(AB(Y,Q)+AB(R,Q));CM=CL+Dj;CN=Di+Z*(AA(Y,o)+AA(R,o))+b*(AA(Y,Q)+AA(R,Q));CO=A+Z*(AC(Y,o)+AC(R,o))+b*(AC(Y,Q)+AC(R,Q));Aw=n,At;Ar[Aw,f]=CN;BN[Aw,f]=CM;BO[Aw,f]=CO;As[Aw,f]=O(how=BS,R=g,mu=AU,p0=CL,phi_dag=CM,c_det=CO,W_log2=log2(CN/A6))
	z,CP,s,EO=C3;CQ,AG=DL;CR=(z-J)/c;AH=J+CP*CR;h=J+CQ*CR
	@V.lru_cache(I)
	def Dk(base,n,iA,kA,mesh,kx_i,tau_i):
		O=base;I=mesh;H=kA;K=(n-O)/I;P=[log1p(K/(O+A*K))for A in C(I)];W=[P[A]if A<kx_i else B for A in C(I)];X=[P[A]if kx_i<=A<iA else B for A in C(I)];Y=[P[A]if A>=iA else B for A in C(I)];Q=[[A]];L=[[A]]
		for T in C(1,H+1):Q.append([A/T for A in _conv(Q[-1],W)]);L.append([A/T for A in _conv(L[-1],X)])
		U={}
		for F in C(H+2):
			R=floor((tau_i+1e-09-F*O)/K-F)
			if R<0:continue
			V=L[F][:R+1]if F<=H else[];J=_conv(L[F-1],Y)[:R+1]if F>=1 else[]
			for M in C(H-F+2):
				G=[]
				if V and M<=H-F:G=q(V)
				if J and M<=H-F+1:
					if not G:G=q(J)
					else:Z=E(D(G),D(J));G=[(G[A]if A<D(G)else B)+(J[A]if A<D(J)else B)for A in C(Z)]
				if not G or not any(G):continue
				S=_conv(Q[M],G);N=U.setdefault(M+F,[])
				if D(N)<D(S):N.extend([B]*(D(S)-D(N)))
				for(a,b)in d(S):N[a]+=b
		return U,K
	@V.lru_cache(I)
	def A0(m):
		W,E=Dk(J,N(z),CP,s,c,CQ,AG);O=B;P=D(e);I=J*T;M=ceil;X=S.sumprod;Y=e.__getitem__;Z=_op_d.sub;a=_op_d.mul;b=_op_d.truediv;Q=_it_d.repeat
		for(R,U)in W.items():
			L=K(D(U)-1,floor((m-R*E-R*J)/E))+1
			if L<=0:continue
			F=m-R*J;A=K(L,0 if F<=.0 else M(F/E))
			while A>0 and(F-(A-1)*E)/I<=.0:A-=1
			while A<L and(F-A*E)/I>.0:A+=1
			if A<L:O+=G(U[A:L])
			if A>0:
				V=(P-1)*I;H=0 if F<=V else K(A,floor((F-V)/E))
				while H>0 and M((F-(H-1)*E)/I)<P:H-=1
				while H<A and M((F-H*E)/I)>=P:H+=1
				if H<A:O+=X(map(Y,map(M,map(b,map(Z,Q(F),map(a,C(H,A),Q(E))),Q(I)))),U[H:A])
		return O
	l=x[Bw];t=Br+LOG2U6;AV=ceil(l['ng_hi'])
	@V.lru_cache(I)
	def BT(m):return D1*(A-.001*(m/2e1+2.*(s+1)))*Bt*Aq*.5*E(B,A-BM(B,m))
	@V.lru_cache(I)
	def Ax(m):return K(A,D2*psurv512(m-SURV_DM,h,AG,512))
	import model_bn254_v6 as Dl;Ay=Bv(1975)[0];Dm=(1<<31)*Ay;CS=lambda da,db:Dl.ntt3_F(63*(da+db+1))+(da+db+1)*4.*Ay;Dn=G((1<<31-A)*6.*CS(1<<A,1<<A)for A in C(32));Do=G((1<<32-A)*G(2.*CS(2<<A,2<<A)for A in C(A))for A in C(1,32));Az=Dm+Dn+Do+(1<<32)*(1224500+2.*Ay)+61.*(1<<32)*Ay+1975.*IDEAL;A_=N(1<<59);assert Az<A_ and log2(Az)<=58.324;AI=64;CT=10611996;A1=CT;CU=0
	for CV in C(2,AI+1):
		while A1%CV==0:A1//=CV
	for m in C(1,AI):
		BU=1
		for BV in C(1,AI+1):BU=BU*(m*AI+BV)%CT
		if S.gcd(A1,BU%A1)>1:
			CU+=1
			for CW in C(m*AI+1,(m+1)*AI+1):
				while A1%CW==0:A1//=CW
	assert A1==1 and CU==2;p=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def Dp(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=p(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=p(B,G,n)[:A]
		return B[:d]
	def B0(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=Dp(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=p(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=p(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	AJ=13199;BW=[1]
	for BV in C(1,9):BW=p(BW,[BV,1],AJ)
	A2=[[[-A*8%AJ,1]for A in C(8)]]
	while D(A2[-1])>1:A2.append([p(A2[-1][2*A],A2[-1][2*A+1],AJ)for A in C(0,D(A2[-1])//2)])
	BX=[B0(BW,A2[-1][0],AJ)]
	for CX in reversed(A2[:-1]):BX=[B0(BX[A//2],CX[A],AJ)for A in C(D(CX))]
	assert[A[0]for A in BX]==[S.prod(A*8+B for B in C(1,9))%AJ for A in C(8)];B1=BK(h,AV,2.**Bq);AW=Ao(h,AV,.999)+BJ(h,AH,AG,.999)+(s+1)*PRIME+A_;B2=FIX_LLL+D3+144.*(NORMS+D4)+D6;W=[];AK=[];A3=[];B3=[];i=[];BY=K(BT(A)for A in C(1,AV+1))
	for AX in l[A8]:B4=[A0(ceil(t+A/1e2+.005))for A in AX[3]];BZ=G(B4);AD=G(Ax(floor(t+A/1e2-.005))for A in AX[3]);W.append(BZ);B3.append((BZ*BZ-G(A*A for A in B4))/2.);i.append(AD);AK.append(B2+D(B4)*(B1+IDEAL+BOOT_KEEP_IR)+AD*AW);A3.append(D(B4))
	L=D(W);A4=G(W)/L;u=G(AK)/L;CY=G(B3)/L;Dq=G(A3)/L;B5=sqrt(G((A-A4)**2 for A in W)/(L-1));B6=sqrt(G((A-u)**2 for A in AK)/(L-1));Dr=B5/sqrt(L);Ds=B6/sqrt(L);Dt=G(((A-A4)/B5)**3 for A in W)/L;Du=G(((A-A4)/B5)**4 for A in W)/L;Dv=G(((A-u)/B6)**3 for A in AK)/L;Dw=G(((A-u)/B6)**4 for A in AK)/L;AL=4.5e-14;AY=9.5e-07;Dx=144.;CZ=AL*AL/2.;Ca=B2+144.*(B1+IDEAL+BOOT_KEEP_IR)+AY*AW;Cb=1e-08;Cc=S.log(2./(Cb/3.));Ba=lambda xs,cap:(lambda mu:sqrt(2.*G((A-mu)**2 for A in xs)/(L-1)*Cc/L)+7./3.*cap*Cc/(L-1))(G(xs)/L);Dy=G(1 for A in i if A>AY);Dz=G(1 for A in W if A>AL);C_a=[C<=AY and A<=AL for(A,C)in X(W,i)];Cd=[A if C else B for(A,C)in X(W,C_a)];Ce=[A if C else B for(A,C)in X(B3,C_a)];Ck0=[A if C else 0 for(A,C)in X(A3,C_a)];assert U(B<=A<=CZ for A in Ce)and U(B<=A<=AL for A in Cd);AZ=E(1e-30,G(Cd)/L-Ba(Cd,AL));D_=Ca;Cf=E(1.,G(Ck0)/L-Ba(Ck0,Dx));Bb=G(Ce)/L+Ba(Ce,CZ);EP=sqrt(G((A-CY)**2 for A in B3)/(L-1)/L);Cg=2.**Bs*Bb/(AZ/BA);v=[ceil(t+B/1e2+.005)for A in l[A8]for B in A[3]];Ch=[(log2(A0(A))-log2(A0(A+8)))/8. for A in C(K(v)-80,E(v)+1,8)];Ci=K(Ch);Cj=E(Ch);B7=Bc=I
	for Aa in(Ci,Cj):
		Ab=A
		for Ac in l[BC]:Ab*=(A-A/Ac)/(A-Ac**(Aa-A))
		Sf=[A for A in l[A8]if A[5]];Lf=D(Sf);Wf=W[:Lf];Ck=[G(A0(ceil(t+A/1e2+.005))*2.**(Aa*(B/1e2))for(A,B)in X(A[3],A[5]))/Ab for A in Sf];Bd=G(Ck)/G(Wf);Cl=sqrt(G((A-Bd*B)**2 for(A,B)in X(Ck,Wf))/(Lf-1)/Lf)/(G(Wf)/Lf)
		if B7 is I or Bd-3.*Cl<B7-3.*Bc:B7,Bc=Bd,Cl
	E0=U(Ax(A)>=Ax(A+1)for A in C(K(v)-2,E(v)+1))and U(A0(A)>=A0(A+1)for A in C(K(v),E(v)+1));AM=V.lru_cache(I)(lambda m:psurv512(m,h,AG,512));Cm=[floor(t+B/1e2-.005)for A in l[A8]for B in A[3]];Be=[(log2(AM(A))-log2(AM(A+8)))/8. for A in C(K(Cm)-90,E(Cm)+1,8)];Cn=K(Be);B8=B
	for Aa in(K(Be),E(Be)):
		Ab=A
		for Ac in l[BC]:Ab*=(A-A/Ac)/(A-Ac**(Aa-A))
		If=i[:Lf];Co=[G(Ax(floor(t+A/1e2-.005))*2.**(Aa*B/1e2)for(A,B)in X(A[3],A[5]))/Ab for A in Sf];Cp=G(Co)/G(If);E1=sqrt(G((A-Cp*B)**2 for(A,B)in X(Co,If))/(Lf-1)/Lf)/(G(If)/Lf);B8=E(B8,Cp+3.*E1)
	E2=2.**(A+1e1*Cn)/B8;AN=[B]*161;AN[0]=A;Bf={}
	for Ad in l[BC]:
		if Ad<=256:
			Ae=[B]*161;Bg=A;Cq=A/Ad;E3=A-Cq;m=0;E4=log2(Ad)
			while Bg>1e-13:
				A5=P(H(m*E4))
				if A5>160:break
				B0=E3*Bg
				for Aj in C(161-A5):Ae[Aj+A5]+=AN[Aj]*B0
				Bg*=Cq;m+=1
			AN=Ae
		else:BD=P(H(log2(Ad)));Bf[BD]=Bf.get(BD,B)+A/Ad
	for(BD,Cr)in a(Bf.items()):
		Ae=[B]*161;Bh=exp(-Cr);m=0
		while Bh>1e-14:
			A5=m*BD
			if A5>160:break
			for Aj in C(161-A5):Ae[Aj+A5]+=AN[Aj]*Bh
			m+=1;Bh*=Cr/m
		AN=Ae
	Bi={}
	for(E5,r)in d(AN):
		if r>1e-08:Cs=E5+1&~1;Bi[Cs]=Bi.get(Cs,B)+r
	Ct=q(Bi.items());Bj=A0;E6=V.lru_cache(I)(lambda m:G(B*Bj(m-A)for(A,B)in Ct));E7=V.lru_cache(I)(lambda m:G(B*AM(m-A)for(A,B)in Ct));Bk=[];Bl=[];BE=[]
	for AX in Sf:
		Cu=Cv=p=B
		for(Cw,E8)in X(AX[3],AX[5]):Bm=ceil(t+Cw/1e2+.005);BF=floor(t+Cw/1e2-.005);Cx=P(H(E8/1e2))+1&~1;Cu+=Bj(Bm-Cx)*(Bj(Bm)/E6(Bm));Cv+=AM(BF-Cx)*(AM(BF)/E7(BF));p+=AM(BF)
		Bk.append(Cu);Bl.append(Cv);BE.append(p)
	Cy=G(Bk)/G(Wf);E9=sqrt(G((A-Cy*B)**2 for(A,B)in X(Bk,Wf))/(Lf-1)/Lf)/(G(Wf)/Lf);Cz=G(Bl)/G(BE);EA=sqrt(G((A-Cz*B)**2 for(A,B)in X(Bl,BE))/(Lf-1)/Lf)/(G(BE)/Lf);C_=[B2+A*(B1+IDEAL+BOOT_KEEP_IR)+4.*B*AW for(A,B)in X(A3,i)];D0=G(C_)/L;DC=D0+3.*sqrt(G((A-D0)**2 for A in C_)/(L-1)/L);AO=BY*(AZ/BA)*(A-Cg);EQ=AZ;EB=BM(B,AV);ER=G(i)/G(A3);AP=D_;Ak=(2.**Bq+144.)/Cf*AP;BG=2.*DO(h)+D5;B_=s*AA(R,AH)+AA(R,N(z));Al=s*AB(R,AH)+AB(R,N(z));C0=s*AC(R,AH)+AC(R,N(z));Am=a(A[0]for A in Ar if A[1]==R);C1=O(on=k(KNAP_ON),rows=Am,w_vals=[Ar[A,R]for A in Am],phi_vals=[BN[A,R]for A in Am],c_vals=[BO[A,R]for A in Am],params=O(LB=J,x_ea=h,nA=AH,nB=N(z),kA=s,tau=AG));AR,A9,DD=B_,Al,C0
	if KNAP_ON:DE,DG,DH=[boot_gate_knapsack(Am,C1[A],J,h,AH,N(z),s,AG)for A in(Bx,By,Bz)];AR=K(Ag(DE[0]),B_);A9=K(Ag(DG[0]),Al);DD=K(Ag(DH[0]),C0);C1.update(w_cfg=DE[1],phi_cfg=DG[1],c_cfg=DH[1])
	P5=E(A9,.6);w=A/(A-P5)if P5<A else N(Ah);EC=A/(A-E(Al,.6))if E(Al,.6)<A else N(Ah);ED=w/AO;EE=AP/AO+Ak+AR;EF=BG+w*EE;DI=2.*EF/A6;EG=BY*(AZ/4.-2.**Bs*Bb);EH=log2(2.*(BG+w*(AP/EG+Ak+AR))/A6);EI=log2(2.*(BG+w*(DC/AO+Ak*DC/AP+AR))/A6);EJ=log2(DI);EK=DI/2.**Bp;EL=log2(2.*w*AR/A6);EM=log2(2.*(BG+w*(AP/AO+Ak))/A6);return O(ok=A9<=.6 and w<5. and Az<A_,mode='pure_k1_boole_finite32_empbern_dp_boot',t_max_runs=48,n_boot_max=1<<57,boot_dp_emp_bern=True,boot_dp_eb_delta=Cb,boot_dp_E_cap=AL,boot_dp_S_cap=AY,boot_dp_W_cap=Ca,boot_dp_E_lo=AZ,boot_dp_Q_hi=Bb,boot_dp_S_clipped=Dy,boot_dp_E_clipped=Dz,nodes=D(As),lb=J,nb_r=Af,nb_alpha=B9,p0_floor=Bo,base_prim=C2,counted_frac=Aq,two_log=EJ,desc_cap_log2=Bp,markov_cap_fail=EK,two_dag=EL,two_boot_exp=EM,boot_split_ps_ir_log2=H(log2(Az),3),boot_split_det_charge_log2=H(log2(A_),3),boot_cfg=q(C3),boot_dp_lattices=L,boot_dp_mean_k=G(A3)/L,boot_dp_E_mean=A4,boot_dp_E_se=Dr,boot_dp_E_cv=H(B5/A4,4),boot_dp_E_min_ratio=H(K(W)/A4,4),boot_dp_E_skew=H(Dt,3),boot_dp_E_kurt=H(Du,2),boot_dp_W_mean_log2=log2(u),boot_dp_W_se_rel=Ds/u,boot_dp_W_cv=H(B6/u,4),boot_dp_W_max_ratio=H(E(AK)/u,4),boot_dp_W_skew=H(Dv,3),boot_dp_W_kurt=H(Dw,2),boot_dp_K_min=K(A3),boot_dp_K_lo=Cf,boot_dp_Q_mean=CY,boot_dp_pair_loss=Cg,boot_dp_strip_ir=B1,boot_dp_cst_min=BY,boot_dp_cst_used_min_max=[K(BT(A)for A in set(v)),E(BT(A)for A in set(v))],boot_dp_slope_lo=Ci,boot_dp_slope_hi=Cj,boot_dp_first_moment_factor=B7,boot_dp_first_moment_factor_se=Bc,boot_dp_surv_monotone=E0,boot_dp_ecm_ir=AW,boot_dp_fix_ir=B2,boot_dp_surv_per_lattice=G(i)/L,boot_charge=BA,boot_alpha_g=.0,boot_two_log_if_charge4=EH,boot_two_log_if_survivors_x4=EI,boot_dp_overshoot_share=Ak/(AP/AO),boot_dp_ecm_share_of_W=G(A*AW for A in i)/L/u,boot_dp_surv_slope_lo=Cn,boot_dp_surv_smallprime_factor=B8,boot_dp_surv_margin=E2,boot_dp_first_moment_exact_nl=H(Cy,4),boot_dp_first_moment_exact_nl_se=H(E9,4),boot_dp_surv_exact_nl=H(Cz,4),boot_dp_surv_exact_nl_se=H(EA,4),boot_dp_ng_hi=AV,boot_x_ea=H(h,4),boot_root_retained_bytes_log2=H(log2(BH(0,h,A)/8.),4),boot_root_bytes_log2=H(log2(8.*BH(0,h,A)/8.),4),boot_prob=AO,boot_miss=EB,phi_dag_one=A9,phi_tree_cap=P5,p_boot_tree=P5,e_runs_per_log=w,e_trials_per_log=ED,c_det_one=DD,w_dag_one=AR,w_dag_one_wc=B_,phi_dag_one_wc=Al,e_runs_per_log_wc=EC,c_det_one_wc=C0,boot_knap=C1,p_node_abort=B,p_repeat_loss=B,p_descent_fail=2.*P5**48+96.*exp(-float(1<<57)*AO),repeat_prob=B,mu_min=K(A['mu']for A in As.values()),p0_max=E(A['p0']for A in As.values()))
def bareiss_lll_12d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=I,ret_dl=J):
	p=S.sumprod;d=12;M=[1]+[0]*d;V=[[0]*d for A in C(d)];AG=[[p(B,A[:6])for B in G6]for A in B];AH=[[p(B,A[6:])for B in G6]for A in B]
	for e in C(d):
		AI=AG[e];AJ=AH[e];X=V[e]
		for R in C(e+1):
			A8=B[R];AK=V[R];r=p(AI,A8[:6])*sa_num+p(AJ,A8[6:])*sa_den
			for F in C(R):r=(M[F+1]*r-X[F]*AK[F])//M[F]
			if R<e:X[R]=r
			else:M[e+1]=r
	A9=((dnum,dden),stage2)if stage2 is not I else((dnum,dden),)
	if not track_stats:
		def _sr(N,A,L):
			T=N[L];P=M[L+1];S2=T+T
			if S2>P:K=(S2+P)//(P+P)
			elif S2<-P:K=-((-S2+P)//(P+P))
			else:return
			D=B[L];i=V[L]
			if K==1:
				A[0]-=D[0];A[1]-=D[1];A[2]-=D[2];A[3]-=D[3];A[4]-=D[4];A[5]-=D[5];A[6]-=D[6];A[7]-=D[7];A[8]-=D[8];A[9]-=D[9];A[10]-=D[10];A[11]-=D[11]
				for R in C(L):N[R]-=i[R]
			elif K==-1:
				A[0]+=D[0];A[1]+=D[1];A[2]+=D[2];A[3]+=D[3];A[4]+=D[4];A[5]+=D[5];A[6]+=D[6];A[7]+=D[7];A[8]+=D[8];A[9]+=D[9];A[10]+=D[10];A[11]+=D[11]
				for R in C(L):N[R]+=i[R]
			else:
				A[0]-=K*D[0];A[1]-=K*D[1];A[2]-=K*D[2];A[3]-=K*D[3];A[4]-=K*D[4];A[5]-=K*D[5];A[6]-=K*D[6];A[7]-=K*D[7];A[8]-=K*D[8];A[9]-=K*D[9];A[10]-=K*D[10];A[11]-=K*D[11]
				for R in C(L):N[R]-=K*i[R]
			N[L]=T-K*P
		for(z,A0)in A9:
			F=1
			while F<d:
				N=V[F];A=B[F];Y=M[F];T=N[F-1]
				if T:
					S2=T+T
					if S2>Y or S2<-Y:
						K=(S2+Y)//(Y+Y)if S2>Y else-((-S2+Y)//(Y+Y));L=F-1;D=B[L];i=V[L]
						if K==1:
							A[0]-=D[0];A[1]-=D[1];A[2]-=D[2];A[3]-=D[3];A[4]-=D[4];A[5]-=D[5];A[6]-=D[6];A[7]-=D[7];A[8]-=D[8];A[9]-=D[9];A[10]-=D[10];A[11]-=D[11]
							for R in C(L):N[R]-=i[R]
						elif K==-1:
							A[0]+=D[0];A[1]+=D[1];A[2]+=D[2];A[3]+=D[3];A[4]+=D[4];A[5]+=D[5];A[6]+=D[6];A[7]+=D[7];A[8]+=D[8];A[9]+=D[9];A[10]+=D[10];A[11]+=D[11]
							for R in C(L):N[R]+=i[R]
						else:
							A[0]-=K*D[0];A[1]-=K*D[1];A[2]-=K*D[2];A[3]-=K*D[3];A[4]-=K*D[4];A[5]-=K*D[5];A[6]-=K*D[6];A[7]-=K*D[7];A[8]-=K*D[8];A[9]-=K*D[9];A[10]-=K*D[10];A[11]-=K*D[11]
							for R in C(L):N[R]-=K*i[R]
						N[L]=T-K*Y
				f=M[F-1];g=M[F+1];c=N[F-1];s=f*g+c*c
				if A0*s<z*Y*Y:
					B[F-1],B[F]=A,B[F-1];j=V[F-1]
					if F>1:j[:F-1],N[:F-1]=N[:F-1],j[:F-1]
					A1=F-1
					for e in C(F+1,d):X=V[e];k=X[A1];l=X[F];X[A1]=(k*c+l*f)//Y;X[F]=(k*g-l*c)//Y
					M[F]=s//Y;F=A1 if F>1 else 1
				else:
					for L in C(F-2,-1,-1):
						T=N[L]
						if T:
							P=M[L+1]
							if T+T>P or T+T<-P:_sr(N,A,L)
					F+=1
		return(B,M,V)if ret_dl else B
	AA=q(M);A3=E(A.bit_length()for A in M[1:]);a=E(Z(V[A][B]).bit_length()for A in C(d)for B in C(A));b=1<<a;AL=G(A.bit_length()for A in M[1:12]);m=AB=A4=0;AC=A5=Q
	for(z,A0)in A9:
		F=1
		while F<d:
			N=V[F];A=B[F]
			for L in C(F-1,-1,-1):
				T=N[L]
				if not T:continue
				P=M[L+1]
				if T>0:
					if T<<1>P:K=((T<<1)+P)//(P<<1)
					else:continue
				elif-T<<1>P:K=-(((-T<<1)+P)//(P<<1))
				else:continue
				D=B[L];i=V[L]
				if K==1:A[0]-=D[0];A[1]-=D[1];A[2]-=D[2];A[3]-=D[3];A[4]-=D[4];A[5]-=D[5];A[6]-=D[6];A[7]-=D[7];A[8]-=D[8];A[9]-=D[9];A[10]-=D[10];A[11]-=D[11]
				elif K==-1:A[0]+=D[0];A[1]+=D[1];A[2]+=D[2];A[3]+=D[3];A[4]+=D[4];A[5]+=D[5];A[6]+=D[6];A[7]+=D[7];A[8]+=D[8];A[9]+=D[9];A[10]+=D[10];A[11]+=D[11]
				else:A[0]-=K*D[0];A[1]-=K*D[1];A[2]-=K*D[2];A[3]-=K*D[3];A[4]-=K*D[4];A[5]-=K*D[5];A[6]-=K*D[6];A[7]-=K*D[7];A[8]-=K*D[8];A[9]-=K*D[9];A[10]-=K*D[10];A[11]-=K*D[11]
				t=T-K*P;N[L]=t
				if t>=b or t<=-b:a=Z(t).bit_length();b=1<<a
				for R in C(L):
					u=N[R]-K*i[R];N[R]=u
					if u>=b or u<=-b:a=Z(u).bit_length();b=1<<a
				AD=(Z(K).bit_length()+63)//64;A6=(P.bit_length()+63)//64;m+=12*A6*A6+(L+1)*5*AD*A6+240*AD
			for R in C(F):
				if 2*Z(N[R])>M[R+1]:A5=J
			Y,f,g,c=M[F],M[F-1],M[F+1],N[F-1];h=(Y.bit_length()+63)//64;m+=15*h*h
			if A0*(f*g+c*c)<z*Y*Y:
				B[F-1],B[F]=A,B[F-1];j=V[F-1]
				if F>1:j[:F-1],N[:F-1]=N[:F-1],j[:F-1]
				for e in C(F+1,d):
					X=V[e];k,l=X[F-1],X[F];AM=k*c+l*f;AN=k*g-l*c;v,AO=A2(AM,Y);w,AP=A2(AN,Y)
					if AO or AP:A4+=1
					X[F-1]=v;X[F]=w;m+=44*h*h
					if v>=b or v<=-b:a=Z(v).bit_length();b=1<<a
					if w>=b or w<=-b:a=Z(w).bit_length();b=1<<a
				s=f*g+c*c;AE,AQ=A2(s,Y)
				if AQ:A4+=1
				M[F]=AE;m+=12*h*h
				if AE>AA[F]:AC=J
				AB+=1;F=F-1 if F>1 else 1
			else:F+=1
	if not U(2*Z(V[A][B])<=M[B+1]for A in C(1,d)for B in C(A)):A5=J
	x=E(A.bit_length()for A in AA[1:]);W=(x+63)//64;n=(ceil(1.5*x+9)+63)//64;y=(x+9+63)//64;A7=(ceil(.5*x+9)+63)//64;o=ceil(AL/log2(1e1/9.));AR=11*(12*n*W+60*y*A7)+275*y*W;AS=12*n*W+60*y*A7+22*W;AT=15*W*W;AU=12*W*W+440*n*W;AF=(o+11)*AR+o*AS+(2*o+11)*AT+o*AU+6188*W*W;return B,O(swaps=AB,s_max_det=o,monotone_d_ok=AC,inductive_sr_inv_ok=A5,exact_div_errors=A4,max_d_bits=A3,max_d_limbs=(A3+63)//64,max_lam_bits=a,max_lam_limbs=(a+63)//64,uniform_limbs=[W,n,y,A7],obs_within_uniform=(a+63)//64<=n and(A3+63)//64<=W,measured_limb_ir_log2=H(log2(E(1,m)),2),wc_det_ir_int=AF,wc_det_ir_log2=ceil(log2(AF)*1e2)/1e2)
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
	import bisect,json,random;from pathlib import Path;import model_bn254_v6 as A;AB=A.load_data();s=AB[AT];Y=A.build_exact_int_geom(s)[0];D=A.P_BN254;f=W(3,-1,D);AC=A.load_witnesses();Ak=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];t=0xa8ccdee3ccdbd36d;AD=[A.b62d(B)for B in AC[Ai][0][0].split()];AE=[[D if B==6+A else 0 for B in C(12)]for A in C(6)]
	for L in C(6):AF=[1 if A==L else 0 for A in C(6)];u=[G(AF[B]*A.ZK_NUM[B][E]for B in C(6))*f%D for E in C(6)];Al=[3*A%D for A in A._pmul_h(AD,u,D)];Am=[G(Ak[B][A]*Al[A]for A in C(6))*f%D for B in C(6)];AE.append(AF+[A-D if A>D//2 else A for A in Am])
	def v(B_in,sn,sd,lim):G,A=bareiss_lll_12d(B_in,Y,sn,sd,Q,11,40);I,B=bareiss_lll_12d(G,Y,sn,sd,Q,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[AL],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=H(log2(2.**A[AM]+2.**B[AM]),2));B[A3]=A[A4]and A[A5]and A[A9]==0 and A[AA]and D<=A[AL]and B['two_stage_joint_wc_ir_log2']<lim;return I,B
	V,I=v(AE,t,1,4e1);w=verify_bareiss_910_cert(V,Y,t,1)
	for AG in V:
		u=[G(AG[B]*A.ZK_NUM[B][E]for B in C(6))*f%D for E in C(6)];An=[G(AG[6+B]*A.ZK_NUM[B][E]for B in C(6))*f%D for E in C(6)]
		if A._pmul_h(AD,u,D)!=An:w=J
	AH=[[j(A,B)for(A,B)in A]for A in s['EMB_ZK']];Ao=[j(A,B)for(A,B)in s['EMB_W']];AI=M(M(A.real for A in A)for A in AH);AJ=M(M(A.imag for A in A)for A in AH);BI=log2(AB[o][AQ]['4']);Ap=random.Random(seed);X=[factorial(A)for A in C(13)];AK=[]
	for a in C(2):
		for b in C(2):
			for c in C(5):
				if(Aq:=16-16*a-9*b-4*c)<0:continue
				for x in C(K(Aq,12-a-b-c)+1):
					if(AO:=x+c+b+a)==0:continue
					AK.append((X[12]//(X[12-AO]*X[x]*X[c]*X[b]*X[a])*(1<<AO),(x,c,b,a)))
	Ar=[];AP=0
	for(As,g)in AK:AP+=As;Ar.append(AP)
	d=[];y=q(V)
	for z in C(12):
		for L in C(z+1,12):y.append([V[z][A]+V[L][A]for A in C(12)]);y.append([V[z][A]-V[L][A]for A in C(12)])
	for AR in y:
		AS,AV=AR[:6],AR[6:];AW=E(0,E(E(Z(A)for A in AS),E(Z(A)for A in AV),1).bit_length()-40);AX=N(1<<AW);AY=[A/AX for A in AS];AZ=[A/AX for A in AV];Aa=B
		for L in C(3):Ab=j(S.sumprod(AI[L],AY),S.sumprod(AJ[L],AY));Ac=j(S.sumprod(AI[L],AZ),S.sumprod(AJ[L],AZ));h=A.U_BN254*Ao[L]*Ab*Ab-Ac*Ac;Aa+=log2(h.real*h.real+h.imag*h.imag)+4.*AW
		d.append(Aa-Br-LOG2U6)
	d.sort();I['live_boot0_144_offsets_min_med_max']=[H(d[0],2),H(d[72],2),H(d[-1],2)];I['boot0_exact_match']=w;i={}
	for(At,Au)in((18,'sq162_g'),(23,'sq213_f')):
		g,Av,Aw,Ax=AC[AU][At];R,Ay,Az=A.b62d(Av),A.b62d(Aw),A.b62d(Ax);A_=W(3,-1,R);A0=[1]
		for g in C(5):A0.append(A0[-1]*Ay%R)
		Ad=[G(A.ZK_NUM[D][B]*A0[B]for B in C(6))*A_%R for D in C(6)];A1=Ad+[-Az*A%R for A in Ad];Ae=W(A1[0],-1,R);B0=[[R if A==0 else 0 for A in C(12)]]+[[-A1[A]*Ae%R-(R if-A1[A]*Ae%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];g,i[Au]=v(B0,1,1,34.)
	e=(1<<220)-1;B1=[Ap.randrange(-e//2,e//2)for A in C(11)];B2=[[e if A==0 else 0 for A in C(12)]]+[[B1[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];g,i['sq220_wc']=v(B2,1,1,34.)
	def Af(mat,k):
		B=[[F(mat[A][B])for B in C(k)]for A in C(k)];D=F(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			G=B[A][A];D*=G
			for H in C(A+1,k):
				J=B[H][A]/G
				for I in C(A,k):B[H][I]-=J*B[A][I]
		return D
	B3=[[Y[A][B]-(50000 if A==B else 0)for B in C(6)]for A in C(6)];Ag=U(Af(B3,A)>0 for A in C(1,7));T=[P(Af(Y,A))for A in C(1,7)];B4=T+[T[5]*T[A-7]for A in C(7,13)]
	def k(d_arr,extra=0,den=10,num=9):I=d_arr;B=E(A.bit_length()for A in I);L=G(A.bit_length()for A in I[:11]);A,D,F,H=(B+63)//64,(ceil(1.5*B+9)+63)//64,(B+9+63)//64,(ceil(.5*B+9)+63)//64;C=ceil(L/log2(N(den)/N(num)));J=11*(12*D*A+60*F*H)+275*F*A;M=12*D*A+60*F*H+22*A;O=(C+11)*J+C*M+(2*C+11)*(15*A*A)+C*(12*A*A+440*D*A)+6188*A*A;K=O+11*J+11*(15*A*A)+6188*A*A+extra;return K,ceil(log2(K)*1e2)/1e2,B,C,[A,D,F,H]
	B5=[D**(2*A)*T[A-1]for A in C(1,7)]+[D**12*T[5]*t**(A-6)*T[A-7]for A in C(7,13)];B6=[e*e*B4[A-1]for A in C(1,13)];B7=[((1<<59)-1)**2]*12;B8=[1764**A*T[A-1]for A in C(1,7)]+[1764**6*T[5]*1000**(A-6)*T[A-7]for A in C(7,13)];Ah=(1<<62)-1;B9=[Ah*Ah*B8[A-1]for A in C(1,13)];A2,A6,BA,BB,BC=k(B5,0);A7,A8,BJ,BD,BE=k(B6,0);m,n,BK,BL,BM=k(B7,13828);p,r,BN,BF,BG=k(B9,0,100,99);Aj=Ag and BA==I['max_d_bits']and A2<=2.**A6 and A6<=39.81 and A2<=FIX_LLL and A7<=2.**A8 and A8<=32.89 and A7<2**36 and m<=2.**n and n<=25.98 and m<=PAIR_SETUP and p<=2.**r and r<=34.45 and p<2**34.5;BH=Aj and I[A4]and I[A5]and I[A9]==0 and I[AA]and I[A3]and I['wc_det_ir_log2']<4e1 and I[AN]<32. and w and U(A[A4]and A[A5]and A[A9]==0 and A[AA]and A[A3]and A[AN]<28. for A in i.values());return O(ok=BH,zero_float_lll=Q,unified_delta='9/10',input_uniform_wc=Q,input_uniform_wc_proved=Aj,g6_lambda_min_gt_50k=Ag,univ_boot_wc_ir_int=A2,univ_boot_wc_ir_log2=A6,univ_boot_s_max=BB,univ_boot_limbs=BC,univ_sq220_wc_ir_int=A7,univ_sq220_wc_ir_log2=A8,univ_sq220_s_max=BD,univ_sq220_limbs=BE,univ_pair_setup_p59_ir_int=m,univ_pair_setup_p59_ir_log2=n,pair_setup_budget_log2=H(log2(PAIR_SETUP),3),pair_setup_p59_proved=m<=PAIR_SETUP and n<=25.98,univ_lat_b2_p61_ir_int=p,univ_lat_b2_p61_ir_log2=r,univ_lat_b2_p61_s_max=BF,univ_lat_b2_p61_limbs=BG,lat_b2_p61_proved=p<2**34.5 and r<=34.45,inductive_sr_inv_ok=Q,all_step_lam_tracked=Q,boot_p6=I,special_q_live=i)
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
			a=(A-B)*(C+D)%N;b=(A+B)*(C-D)%N;c=(a+b)%N;d=(a-b)%N;u=Z*c*c%N;v=X*d*d%N
			if F=='1':A,B=u,v;p=(C+D)%N;q=(C-D)%N;r=p*p%N;t=q*q%N;w=(r-t)%N;C,D=r*t%N,w*(t+E*w)%N
			else:C,D=u,v;p=(A+B)%N;q=(A-B)%N;r=p*p%N;t=q*q%N;w=(r-t)%N;A,B=r*t%N,w*(t+E*w)%N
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
	for(Au,Be,Av,Bf,Bg,Bh,Bi,Bj,e)in w[y]:
		AZ=N(Bf);AG=59.+Bg*(AZ-59.)/c if AZ>59. else 59.;Bk=log2(Bd[Bj]);Aw=(Be+Bk)/12.;Bl=ceil(DF*Aw+Bb-(Au if Av==Y else B));Bm=ceil(12.*Aw+LOG2U6+Bc-(Au if Av==R else B));Ax=ceil(Bh*AG+Bi*AZ);Bn=ceil(Ax+BB);Z.add((59.,Bl));Z.add((59.,Bm))
		if AG>59.+1e-09:Z.add((H(AG,4),Ax));Z.add((H(AG,4),Bn))
	Bo,Bp,C0,e=w[Ai];Bq,Br=w['ea'];Ay=(Bo-59.)/c;Bs=H(59.+Bq*Ay,4);Bt=H(59.+Bp*Ay,4);Z.add((Bs,ceil(w[Bw]['ng_hi'])));Z.add((Bt,Br));AH=N(Ah);Aa=0;Ab=Q;Az=log2(TORSION);z=.05;A_=D(m);B0=1./T;Ac=P
	for(A0,Bu)in a(Z):
		e,A1,p,B1,Bv=_ecm_best(A0,Bu,A7,m)
		if B1 and B1>A1:Ab=J
		B2=sqrt(A1);Bx=2./(B2*log(B2));B3=A/log2(A1);B4=E(1,P(ceil((A0-16.)/z)));B5=SEPARATION/Bv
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
	import random,model_bn254_v6 as L;B=L.R_BN254;A=W(L.P_BN254,10,B);e=(1<<317)//B;M=(1<<64)-1;F=random.Random(seed);assert e<1<<64 and(A*A-A+1)%B==0
	def f(A):
		F=A<0;E=-A if F else A;G=[E>>64*A&M for A in C(5)];I=(G[4]<<3|G[3]>>61)&M;H=I*e>>64;D=E-H*B
		if D>=B:D-=B
		if D>=B:D-=B
		if D>=B or D<0:return-1,-1
		if F and D:D=B-D
		return D,E//B-H
	g=Q;h=0
	for v in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[F.randrange(-(1<<315),1<<315)for A in C(50)]:
		A7,a=f(v)
		if A7!=v%B or a<0 or a>2:g=J
		if a>h:h=a
	b=Q
	for T in C(8):
		R=[0,0,0];N=0
		for V in(1,-1):
			for S in(0,1,2):I=F.randrange(B);R[S]+=V*I;i=1 if S==0 else A if S==1 else(A-1)%B;N=(N+V*i*I)%B
		for(j,k)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(F.randrange(-255,256),F.randrange(-255,256))for A in C(8)]:I=F.randrange(B);A8,A9=1 if j>=0 else-1,1 if k>=0 else-1;R[0]+=A8*(Z(j)*I);R[1]+=A9*(Z(k)*I);N=(N+(j+k*A)*I)%B
		P=[f(A)[0]for A in R];l=(P[0]-P[2]+A*(P[1]+P[2]))%B
		if l!=N:b=J
	AA=5*(B-1)<1<<256;Y=128;m=[[F.randrange(B)for A in C(16)]for A in C(Y)];m[0]=[B-1]*16;c=[[[m[A][B]>>64*C&M for C in C(4)]for B in C(16)]for A in C(Y)];w=(1<<43)-128;x=U(w+A<<9<=(1<<64)-1 and w+A>>32>0 for A in C(Y))
	def X(cols):
		Q=cols;R=[[0,0,0,0,0]for A in C(16)];S=0;E=0;V=D(Q);L=0
		while L+15<=V:
			N=Q[L:L+15];E+=23
			for I in C(16):
				H=R[I];E+=3
				for W in(0,5,10):
					J=q(c[N[W]][I]);E+=2
					for T in C(1,5):
						U=c[N[W+T]][I];E+=6;A=0
						for B in C(4):F=J[B]+U[B]+A;J[B]=F&M;A=F>>64
						if A:S+=1
					A=0
					for B in C(4):F=H[B]+J[B]+A;H[B]=F&M;A=F>>64
					H[4]=H[4]+A&M;E+=5
				E+=3
			E+=2;L+=15
		O=V-L
		if O>0:
			N=Q[L:];E+=(O+1)//2+O
			for I in C(16):
				H=R[I];E+=3;P=0
				while P<O:
					X=K(5,O-P);J=q(c[N[P]][I]);E+=2
					for T in C(1,X):
						U=c[N[P+T]][I];E+=6;A=0
						for B in C(4):F=J[B]+U[B]+A;J[B]=F&M;A=F>>64
						if A:S+=1
					A=0
					for B in C(4):F=H[B]+J[B]+A;H[B]=F&M;A=F>>64
					H[4]=H[4]+A&M;E+=5;P+=X
				E+=3
		return[G(R[B][A]<<64*A for A in C(5))for B in C(16)],S,E
	y=0;n=0
	for z in[[0]*200]+[[F.randrange(Y)for A in C(A)]for A in C(0,35)]:
		AC,o,T=X(z);n+=o
		if AC!=[G(m[B][A]for B in z)for A in C(16)]:y+=1
	A0=X([0]*15)[2];p=A0/24e1;AD=U(X([0]*(15+A))[2]-X([0]*A)[2]==A0 for A in C(15));AE=E(X([0]*A)[2]-L.C_UNIT_5*16.*A for A in C(15));r=6.*AE/16.;s=323.+r;A1=0;AF=0;A2=F.getrandbits
	for T in C(64):
		A3=[[]for A in C(6)]
		for T in C(100):A3[rand_below(A2,6)].append(rand_below(A2,Y))
		for A4 in A3:T,o,AG=X(A4);n+=o;A1+=AG;AF+=D(A4)*16
	A5=A1/1024.;A6=H(p,4);t=AA and x and y==0 and n==0 and AD and p<=L.C_UNIT_5 and s<=L.OP[AB]and A5<=1e2*L.C_UNIT_5+r;AH=t;u=Q
	for T in C(12):
		R=[0,0,0];N=0
		for d in(1,2,3,4,5,17):
			for S in(0,1,2):
				V=F.choice((1,-1));I=F.randrange(B);i=1 if S==0 else A if S==1 else(A-1)%B
				if d<=4:
					for T in C(d):R[S]+=V*I
				else:R[S]+=V*(d*I)
				N=(N+V*d*i*I)%B
		P=[f(A)[0]for A in R];l=(P[0]-P[2]+A*(P[1]+P[2]))%B
		if l!=N:u=J
	return O(ok=g and b and t and u and s<=L.OP[AB],mu_r_hex=hex(e),barrett_5limb_exact_ok=g,barrett_max_q_err=h,z6_3bucket_2coord_row_ok=b,unit4_5entry_subblock_max=5,unit4_5limb_carry_ok=AH,unit4_8vec_ok=t,unit4_8vec_u64_idx_43b_ok=x,unit4_8vec_10blk_ir=H(p,4),unit4_8vec_realistic_ir=A6,unit4_8vec_w100_row_ir=H(A5,2),unit4_8vec_6bkt_tail_wc_ir=H(r,2),row_tail_total_wc_ir=H(s,2),unit4_v4_expand_ok=u,unit4_reg_exact_ir=A6,unit4_reg_ir=L.C_UNIT_5,gen1_reg_2coord_ir=42.,gen1_sign_split_42op_ok=b,row_tail_exact_ir=323,c_tail_budget_ir=L.OP[AB],zero_tabm_plain_sparse=Q)
def verify_deg8_dispersion_and_prod_yield(seed=20261120):
	Bb='live_d2';import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as Ap;AI=L.load_data();Bc=AI[AT];Bd=L.build_exact_int_geom(Bc)[0];Aq=L.ZK_NUM;x=L.W_COEFFS;AJ,Ar=Ap._eval_zk_mod,Ap._eval_poly_mod;As=L.load_witnesses();n=As['deg8_campaign'];e=n['tower'];Z,N,At,Be,Au,Bf,Bg,Bh=e['u_t'],e['p_t'],e['r_t'],e['lb'],e['nA'],e['nB'],e['kA'],e['kB'];g,Av,A8,Aw=1<<Be,1<<Au,1<<Bf,1<<2*Au;i=L._isp;Bi=L._ppow_h([0,1,0,0,0,0],N,N);Ax=L._ppow_h(Bi,N,N);Ay=L._ppow_h(Ax,N,N);Bj=L._ppow_h(Ay,N**3,N);z=[-((Z+1)*B+(2 if A==0 else 0))%N for(A,B)in d(x)];AK=z;AL=[1,0,0,0,0,0]
	for A9 in C(6):AL=L._pmul_h(AL,AK,N);AK=L._ppow_h(AK,N,N)
	AA=L._pmul_h(z,z,N);Bk=L._pmul_h(AA,z,N);Bl=L._pmul_h(AA,AA,N);Bm,Bn,Bo,Bp,Bq=[L.F_REC_COEFFS[A]for A in(8,6,4,2,0)];AM=[A%N for A in Bm]
	for(Br,Bs)in((Bn,z),(Bo,AA),(Bp,Bk),(Bq,Bl)):Bt=L._pmul_h([A%N for A in Br],Bs,N);AM=[(A+B)%N for(A,B)in X(AM,Bt)]
	Az=i(N)and i(At)and N==36*Z**4+36*Z**3+24*Z**2+6*Z+1 and At==36*Z**4+36*Z**3+18*Z**2+6*Z+1 and Bj==[0,1,0,0,0,0]and Ax!=[0,1,0,0,0,0]and Ay!=[0,1,0,0,0,0]and W(AL[0],(N-1)//2,N)==N-1 and AM==[0]*6;V=L._mh_int
	_sq,_mw,B2,Z1=L._mh_sq,L._mh_w,L._b2_norm,Z+1
	def _m3(a,b):x=V(a,b);return x[0]//3,x[1]//3,x[2]//3,x[3]//3,x[4]//3,x[5]//3
	def Bu(pa,pb):A=_sq(pa);D=_sq(pb);E=_mw(A);return A,D,B2((Z1*E[0]+2*A[0]+D[0],Z1*E[1]+2*A[1]+D[1],Z1*E[2]+2*A[2]+D[2],Z1*E[3]+2*A[3]+D[3],Z1*E[4]+2*A[4]+D[4],Z1*E[5]+2*A[5]+D[5]))//729
	def Bv(pa2,pb2):A=_sq(pa2);B=_sq(pb2);F=_m3(pa2,pb2);U=_mw((5*F[0]+6*B[0],5*F[1]+6*B[1],5*F[2]+6*B[2],5*F[3]+6*B[3],5*F[4]+6*B[4],5*F[5]+6*B[5]));W=_mw((7*F[0]+2*B[0],7*F[1]+2*B[1],7*F[2]+2*B[2],7*F[3]+2*B[3],7*F[4]+2*B[4],7*F[5]+2*B[5]));P=_m3(A,(A[0]+8*F[0]+30*B[0]+U[0],A[1]+8*F[1]+30*B[1]+U[1],A[2]+8*F[2]+30*B[2]+U[2],A[3]+8*F[3]+30*B[3]+U[3],A[4]+8*F[4]+30*B[4]+U[4],A[5]+8*F[5]+30*B[5]+U[5]));Q=_m3(B,(4*F[0]+5*B[0]+W[0],4*F[1]+5*B[1]+W[1],4*F[2]+5*B[2]+W[2],4*F[3]+5*B[3]+W[3],4*F[4]+5*B[4]+W[4],4*F[5]+5*B[5]+W[5]));return B2((P[0]-Q[0],P[1]-Q[1],P[2]-Q[2],P[3]-Q[3],P[4]-Q[4],P[5]-Q[5]))//729
	def AO(xs):
		A=xs
		while D(A)>1:A=[A[B]*A[B+1]if B+1<D(A)else A[B]for B in C(0,D(A),2)]
		return A[0]if A else 1
	AP=L._primes_upto(Av);B3=AO([A for A in AP if A<=g]);Bw,Bx=AO([A for A in AP if g<A<=8192]),AO([A for A in AP if 8192<A<=Av]);gg=g*g;A82=A8*A8;_gcd=S.gcd;_lim=[Av**(Bg-k)*A82 for k in C(Bg+1)]
	def AR(n):return L._brent(n)
	_b4c={}
	def _bmod(P,xs):
		if not xs:return[]
		t=[xs]
		while D(xs)>1:xs=[xs[A]*xs[A+1]if A+1<D(xs)else xs[A]for A in C(0,D(xs),2)];t.append(xs)
		r=[P%t[-1][0]]
		for v in t[-2::-1]:r=[r[A>>1]%B for(A,B)in d(v)]
		return r
	def _cnt(A,F):
		B=[A]
		while B:
			E=B.pop()
			if E<1048576 or i(E):
				F+=1
				if F>Bg:return-1
			else:x=AR(E);B.append(x);B.append(E//x)
		return F
	def _bsm(ns):
		u=[n for n in set(ns)if n not in _b4c]
		if not u:return
		r1=[]
		for n0 in u:
			n=n0;A=_gcd(n,B3)
			while A>1:n//=A;A=_gcd(n,A)
			if n==1 or n<gg or(n<=A8 and i(n)):_b4c[n0]=Q
			elif n>_lim[0]:_b4c[n0]=J
			else:r1.append((n0,n))
		if not r1:return
		r2=[]
		for((n0,n),rm)in X(r1,_bmod(Bw,[x[1]for x in r1])):
			F=0;A=_gcd(n,rm)
			while A>1:
				n//=A;F=_cnt(A,F)
				if F<0:_b4c[n0]=J;break
				if n==1:_b4c[n0]=Q;break
				A=_gcd(n,A)
			else:
				if n<67108864:_b4c[n0]=(F+1<=Bg)if n<=Av else(n<=A8)
				elif n>_lim[F]:_b4c[n0]=J
				else:r2.append((n0,n,F))
		if not r2:return
		for k0 in C(0,D(r2),256):
			ch=r2[k0:k0+256]
			for((n0,n,F),rm)in X(ch,_bmod(Bx,[x[1]for x in ch])):
				A=_gcd(n,rm)
				while A>1:
					n//=A;F=_cnt(A,F)
					if F<0:_b4c[n0]=J;break
					if n==1:_b4c[n0]=Q;break
					A=_gcd(n,A)
				else:
					if n<Aw:_b4c[n0]=n<=A8
					elif n>A82 or i(n):_b4c[n0]=J
					else:
						B=[n];G=0;ok=Q
						while B:
							x=B.pop()
							if x==1:continue
							if x<Aw or i(x):
								if x>A8:ok=J;break
								G+=1
								if G>Bh:ok=J;break
								continue
							y=AR(x)
							if y==x:ok=J;break
							B.append(y);B.append(x//y)
						_b4c[n0]=ok
	By=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def f(side,q,s,rho,first=J,rng=I):
		d=first;e=[AJ([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=W(e[0],-1,q);Q=[[0]*12 for A in C(12)];Q[0][0]=q
		for K in C(1,6):Q[K][K]=1;Q[K][0]=-e[K]*g%q
		for K in C(6):Q[6+K][6+K]=1;Q[6+K][0]=rho*e[K]*g%q
		bareiss_lll_12d(Q,Bd,1,1,J);Y=[([G(A[B]*Aq[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*Aq[B][D]for B in C(6))for D in C(6)])for A in Q];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];Z=0;h=set();a=I;c1=[]
		for sl in(C(0,D(By),32)if d==1 else(0,)):
			c1=[]
			for H in(By[sl:sl+32]if d==1 else By):
				if D(H)==1:R=H[0][0];b=M(S[R]);c=M(T[R])
				elif D(H)==2:R=H[0][0];X=H[1][0]+(0 if H[1][1]==1 else 12);A,B,E,F=S[R],S[X],T[R],T[X];b=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];c=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5]
				else:R=H[0][0];X=H[1][0]+(0 if H[1][1]==1 else 12);i=H[2][0]+(0 if H[2][1]==1 else 12);A,B,U,E,F,V=S[R],S[X],S[i],T[R],T[X],T[i];b=A[0]+B[0]+U[0],A[1]+B[1]+U[1],A[2]+B[2]+U[2],A[3]+B[3]+U[3],A[4]+B[4]+U[4],A[5]+B[5]+U[5];c=E[0]+F[0]+V[0],E[1]+F[1]+V[1],E[2]+F[2]+V[2],E[3]+F[3]+V[3],E[4]+F[4]+V[4],E[5]+F[5]+V[5]
				if not any(b)or not any(c):continue
				k,l,N=Bu(b,c)
				if side==0:
					if N%q!=0:continue
					N//=q
				if N>0:c1.append((H,k,l,N))
			_bsm([x[3]for x in c1]);c2=[]
			for(H,k,l,N)in c1:
				if not _b4c[N]:continue
				O=Bv(k,l)
				if side==1:
					if O%q!=0:continue
					O//=q
				if O>0:c2.append((H,N,O))
			_bsm([x[2]for x in c2])
			for(H,N,O)in c2:
				if(O,N)in h or not _b4c[O]:continue
				P=[0]*12
				for(m,n)in H:
					j=Q[m]
					for f in C(12):P[f]+=j[f]if n==1 else-j[f]
				if not L.is_ideal_primitive_oh(P[:6],P[6:]):continue
				if d==1:return P[:6],P[6:],O,N
				h.add((O,N));Z+=1
				if rng is not I:
					if rng.randrange(Z)==0:a=P[:6],P[6:],O,N
				elif a is I:a=P[:6],P[6:],O,N
		return I if d==1 else(Z,a)if d==2 else Z
	def A0(cside,cq,av,bv):
		I=cside;A=cq;C=L._ppowmod([0,1],A,L.H_COEFFS,A)
		if D(C)<2:C+=[0]*(2-D(C))
		C[1]=(C[1]-1)%A
		for E in L._roots_mod(L._pgcd(C,L.H_COEFFS,A),A):
			K,J=AJ(av,E,A),AJ(bv,E,A)
			if J==0:continue
			B=K*W(J,-1,A)%A
			if B==0:continue
			F=Ar(x,E,A)
			if I==0 and(((Z+1)*F+2)*B*B+1)%A==0:return 0,A,E,B
			if I==1:
				G=B*B%A;H=G*G%A;M=H*G%A;N=H*H%A
				if(N+(8+5*F)*M+(30+6*F)*H+(-4-7*F)*G+(-5-2*F))%A==0:return 1,A,E,B
	j=Q
	for(Bz,B5,B_,C0,C1)in n['live_ctrl']:
		if B5<=g or f(Bz,B5,B_,C0,J)!=C1:j=J
	for(B6,B7,AS,C2,B8,AW,C3)in n[Bb]:
		A1=f(*B6,first=1)
		if A1 is I or not g<AW<AS<B6[1]or(A1[2]if B7==1 else A1[3])%AS!=0:j=J;continue
		BA=A0(B7,AS,A1[0],A1[1])
		if BA is I:j=J;continue
		C4,A2=f(*BA,first=2)
		if C4!=C2 or A2 is I or(A2[2]if B8==1 else A2[3])%AW!=0:j=J;continue
		BB=A0(B8,AW,A2[0],A2[1])
		if BB is I or f(*BB,first=0)!=C3:j=J
	b=[[P(A)for A in A.split()]for A in n['compact_100'].split(';')];BC=U(A[1]>g for A in b)
	def p(rs):A=[A[3]for A in rs];F=D(A);C=G(A)/F;I=G((A-C)**2 for A in A)/(F-1);J=E(B,(I-C)/E(C*C,1e-12));return O(n=F,min=K(A),max=E(A),mean=H(C,2),fano_v_over_m=H(I/C,3),k_hat=H(J,4),n_zero=G(1 for A in A if A==0))
	AX,AY,AZ=p([A for A in b if A[0]==1 and A[2]==0]),p([A for A in b if A[0]==1 and A[2]==1]),p([A for A in b if A[0]==1]);Aa,Ab,Ac=p([A for A in b if A[0]==0 and A[2]==0]),p([A for A in b if A[0]==0 and A[2]==1]),p([A for A in b if A[0]==0]);Ad=L.rho_tab_1024();BD=D(Ad);C5=AI[o][y];BE={P(A):B for(A,B)in AI[o][AQ].items()};C6=log2(BE[4]);Ae={}
	def q(m,nA,nB,kA,kB,al):
		if nB<=59.:
			J=(m+al)/59.
			if J<=A:return A
			L=ceil(J*1024.);return Ad[L]if L<BD else B
		G=nA,nB,kA,kB
		if G not in Ae:
			D=(nB-59.)/24.;M=P(H(24.*(nA-59.)/(nB-59.)));R=[log1p(D/(59.+A*D))if A<M else B for A in C(24)];S=[log1p(D/(59.+A*D))if A>=M else B for A in C(24)];F=[[A]]
			for E in C(1,kA+1):F.append([A/E for A in _conv(F[-1],R)])
			Ae[G]=D,[(A+B,[(B,A)for(B,A)in d(F[A]if B==0 else _conv(F[A],S))if A])for A in C(kA+1)for B in C(kB+1)]
		D,T=Ae[G];N=B;O=1024./59.;U=D*O
		for(E,V)in T:
			W=(m-E*59.-E*D)/D if D>0 else 1e9;X=(m-E*59.+al)*O
			for(Q,Y)in V:
				if Q<=W:I=ceil(X-Q*U);N+=Y*(A if I<=0 else Ad[I]if I<BD else B)
		return K(A,N)
	c=[];k=[]
	for(BF,C7,A9,A9)in As[AU]:
		BG=L.b62d(C7);Ag=log2(BG);AB=_SQ_NORMS_CACHE.get((BF,BG));BH=next((A for A in C5 if A[2]==BF and A[0]<=Ag<=A[1]),I)
		if BH is I or not AB:continue
		BI,C8,AC,l,C9,r,s,CA,A9=BH;t=59.+C9*(l-59.)/96.;BJ=log2(BE[CA]);BK=(BJ-C6)/12.;BL=(C8+BJ)/12.;BM=G(A*q(48*BL+B-(BI if AC==Y else 0),t,l,r,s,ALPHA_F)*q(12*BL+LOG2U6+C-(BI if AC==R else 0),t,l,r,s,ALPHA_G)for(A,B,C)in QBINS);BN=BO=B
		for(CB,CC)in AB:BP=CB+48.*BK-(Ag if AC==Y else B);BQ=CC+12.*BK-(Ag if AC==R else B);BN+=q(BP,t,l,r,s,ALPHA_F)*q(BQ,t,l,r,s,ALPHA_G);BO+=q(BP,t,l,r,s,L.ALPHA_F_RAW)*q(BQ,t,l,r,s,L.ALPHA_G_RAW)
		c.append(BN/(D(AB)*BM));k.append(BO/(D(AB)*BM))
	Ah=G(c)/D(c);CD=G((A-Ah)**2 for A in c)/E(1,D(c)-1);CP=CD/(Ah*Ah);Ai=G(k)/D(k);CE=G((A-Ai)**2 for A in k)/E(1,D(k)-1);CQ=CE/(Ai*Ai);AD=a(c);BR=a(k);CF=G(A/(A+.5*(AZ[h]if B[0]==1 else Ac[h]))for B in b);Aj=Az and j and BC and D(b)==100 and AZ[AV]==0 and Ac[AV]==0 and E(AX[u],AY[u],Aa[u],Ab[u])<=1.5 and D(c)==24 and K(c)>=1.5 and K(k)>=2.5;AE=n.get('surv_100',[]);AF=[AE[A]for(A,B)in d(b)if B[2]==0]if AE else[];AG=[AE[A]for(A,B)in d(b)if B[2]==1]if AE else[];import random as CG;AH=CG.Random(seed+50);m=[0,0,0];A3=[0,0,0];A4=[[],[],[]]
	def v(n,lim):
		B=S.gcd(n,B3)
		while B>1:n//=B;B=S.gcd(n,B)
		D=[];C=[n]if n>1 else[]
		while C:
			A=C.pop()
			if A<=1:continue
			if i(A):
				if g<A<lim:D.append(A)
			else:E=AR(A);C.extend((E,A//E))
		return sorted(set(D),reverse=True)
	Ak=[tuple(A)for(A,*B)in n[Bb]]
	for T in C(25001,27600,2):
		if D(Ak)>=8:break
		if T%4!=3 or not i(T):continue
		w=L._ppowmod([0,1],T,L.H_COEFFS,T)
		if D(w)<2:w+=[0]*(2-D(w))
		w[1]=(w[1]-1)%T
		for BS in L._roots_mod(L._pgcd(w,L.H_COEFFS,T),T):
			CH=Ar(x,BS,T);Al=-((Z+1)*CH+2)%T
			if Al and W(Al,(T-1)//2,T)==1:
				BT=W(Al,(T+1)//4,T)
				if BT:Ak.append((0,T,BS,W(BT,-1,T)));break
	for Am in Ak:
		_,A5=f(*Am,first=2,rng=AH)
		if A5 is I:continue
		CI=[(1,A)for A in v(A5[2],Am[1])]+[(0,A)for A in v(A5[3],Am[1])]
		for(CJ,An)in CI[:2]:
			BU=A0(CJ,An,A5[0],A5[1])
			if BU is I:continue
			BV,A6=f(*BU,first=2,rng=AH);m[0]+=1;A3[0]+=BV==0;A4[0].append(BV)
			if A6 is I:continue
			CK=[(1,A)for A in v(A6[2],An)]+[(0,A)for A in v(A6[3],An)]
			for(CL,Ao)in CK[:2]:
				BW=A0(CL,Ao,A6[0],A6[1])
				if BW is I:continue
				BX,A7=f(*BW,first=2,rng=AH);m[1]+=1;A3[1]+=BX==0;A4[1].append(BX)
				if A7 is I:continue
				CM=[(1,A)for A in v(A7[2],Ao)]+[(0,A)for A in v(A7[3],Ao)]
				for(CN,CO)in CM[:2]:
					BY=A0(CN,CO,A7[0],A7[1])
					if BY is I:continue
					BZ,_=f(*BY,first=2,rng=AH);m[2]+=1;A3[2]+=BZ==0;A4[2].append(BZ)
	Ba=m[0]>=6 and m[1]>=4 and m[2]>=2 and G(A3)==0;Aj=Aj and Ba;return O(ok=Aj,live_depth3_reservoir_ok=Ba,res_nodes_by_depth=m,res_zeros_by_depth=A3,res_mean_M_by_depth=[H(G(A)/E(1,D(A)),2)for A in A4],res_min_M_by_depth=[K(A)if A else 0 for A in A4],tower_u5_p27631_r27481_deg8_frec_verified=Az,monic_m1_deg8_h5w_surv_ctrl_mean=H(G(AF)/E(1,D(AF)),2),monic_m1_deg8_h5w_surv_d1_mean=H(G(AG)/E(1,D(AG)),2),monic_m1_deg8_h5w_surv_d1_over_ctrl=H(G(AG)/E(1,D(AG))/E(1e-09,G(AF)/E(1,D(AF))),4),all_100_above_fb_1024=BC,live_6_deg8_ideals_and_2hop_d2_exact=j,nb_r=Af,nb_alpha=B9,b_fb=g,deg8_f_ctrl=AX,deg8_f_d1_k1=AY,deg8_f_all=AZ,deg2_g_ctrl=Aa,deg2_g_d1_k1=Ab,deg2_g_all=Ac,deg8_exp_p0_sum=H(CF,2),deg8_direct_oe_p0=B,f_d1_over_ctrl=H(AY[h]/AX[h],4),g_d1_over_ctrl=H(Ab[h]/Aa[h],4),prod_24_lattices_n=D(c),prod_mu_cons_over_mod_min=H(AD[0],2),prod_mu_cons_over_mod_p10=H(AD[2],2),prod_mu_cons_over_mod_p25=H(AD[6],2),prod_mu_cons_over_mod_med=H(AD[12],2),prod_mu_true_over_mod_min=H(BR[0],1),prod_mu_true_over_mod_med=H(BR[12],1))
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
	W,X,Y=J.get('desc_zero16',-1),J.get('desc_scan8_u8',-1),J.get('desc_sieve_hit',-1);b=M.C_LAT_EMIT_V43B+M.C_LAT_APPLY;c=W>0 and X>0 and W/256.<=ZERO and X/64.<=SCAN;d=Y>0 and Y+M.C_LAT_APPLY<=SIEVE_HIT and b<=SIEVE_HIT;h=E(N(A[1])for A in M.load_data()[o][y]);j=6.*h*45.*mul_L(E(4,ceil(h/64.)));l=j<IDEAL;m=R[AO]<=PAIR_SETUP;n=R[AP]<=FIX_LLL;T=1<<K(OMEGA_BITS,24);F=bytearray([1])*(T+1);F[0]=F[1]=0
	for B in C(2,S.isqrt(T)+1):
		if F[B]:F[B*B::B]=bytes(D(C(B*B,T+1,B)))
	H=T+1
	while any(H%A==0 for A in C(2,S.isqrt(H)+1)):H+=1
	def A2(nb):
		A=0;B=H
		while B<1<<nb:B*=H;A+=1
		return A
	Z=O(_ECM_OMEGA);q=OMEGA_BITS<=24 and G(F)<=TDIV20_PRIMES and D(Z)>=40 and U(B>=A2(A[1])for(A,B)in Z.items());u=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and t==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=A1);return O(ok=k(c and d and l and m and n and q and u),switches_on=O(HIT=p,SCANZERO=r,PAIR=t,IDEAL=s,FIXB=v,OMEGA=w),switches_match_constants=u,scan_zero=O(ok=k(c),scan=SCAN,scan_typed=f,counted_scan_ops_per_64_cells=X,zero=ZERO,zero_typed=g,counted_zero_ops_per_256_cells=W),sieve_hit=O(ok=k(d),used=SIEVE_HIT,typed=e,counted_emit_ops=Y,c_lat_apply=M.C_LAT_APPLY,unaccelerated_leaf_price=b),ideal=O(ok=k(l),used=IDEAL,typed=i,worst_case=j),pair_setup=O(ok=k(m),used=PAIR_SETUP,typed=z,proved_ir=R[AO]),boot_lll=O(ok=k(n),used=FIX_LLL,typed=A0,proved_ir=R[AP]),omega=O(ok=k(q),bits=OMEGA_BITS,typed_bits=A1,primes_up_to_2_bits=G(F),tdiv_primes_charged=TDIV20_PRIMES,smallest_prime_entering_ecm=H,ecm_targets_checked=D(Z)))
def verify_cells_theta(desc_data,rmax=117):
	L=desc_data;B=rmax;from math import sumprod as b;A=B*B;J=[0]*(A+1);F=0
	while F*F<=A:J[F*F]+=1 if F==0 else 2;F+=1
	Q=[A for(A,B)in d(J)if B];K=[0]*(A+1)
	for G in Q:
		for M in Q:
			if G+M>A:break
			K[G+M]+=J[G]*J[M]
	def R(a,b):B=lambda a:P.from_bytes(b''.join(A.to_bytes(5,n)for A in a),n);D=(B(a)*B(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),n);return[P.from_bytes(D[5*A:5*A+5],n)for A in C(A+1)]
	S=R(R(K,K),K);T=[0]*(A+1);V=0
	for G in C(A+1):V+=S[G];T[G]=V
	N={A:(b(S[:A*A+1],T[A*A::-1])-1)//2 for A in C(2,B+1)};H={P(A):B for(A,B)in L[AQ].items()};E=a(A for A in H if 2<=A<=B);W=U(H[A]==N[A]for A in E);I=a({A[7]for A in L[y]});X=U(type(A)is P and A in H and 2<=A<=B for A in I);Y=O(H);Y[E[D(E)//2]]+=1;Z=not U(Y[A]==N[A]for A in E);return O(ok=W and X and Z and D(E)>=D(I),keys_checked=D(E),rmax=B,largest_key_checked=E[-1],all_keys_exact=W,plan_rows=D(L[y]),plan_radii=D(I),plan_radius_min=I[0],plan_radius_max=I[-1],plan_radii_all_checked_keys=X,control_off_by_one_detected=Z,unchecked_keys_above_rmax=[A for A in a(H)if A>B],cells4=H[4],cells4_theta=N[4])
def verify_boot_gate_knapsack(desc,desc_data):
	x=desc_data;H=desc;from itertools import combinations_with_replacement as AZ;j=H['boot_knap'];Aa=j['params'];V=[M(A)for A in j['rows']];AJ,Ab,n,_=x[Ai];Ac,r=x['ea'];AK=x[y];l=N(K(A[0]for A in AK));AL=(AJ-l)/c;s=l+Ac*AL;i=l+Ab*AL;e=N(AJ);AM=Aa==O(LB=l,x_ea=s,nA=i,nB=e,kA=n,tau=r)and H['lb']==l;AN=V==a((A[0],A[1])for A in AK if A[2]==R)and V[0][0]==l and U(V[A][1]==V[A+1][0]for A in C(D(V)-1))and V[-1][1]>=e;t=lambda vs,lim:E([B for((A,C),B)in X(V,vs)if A<lim-1e-09]+[B]);z=lambda vs:n*t(vs,i)+t(vs,e);A0,A1,AO=j[Bx],j[By],j[Bz];AP=z(A0)==H[AC]and z(A1)==H[AD]and z(AO)==H[AR]
	def A2(rs,cfg,vs,val,xe,na,nb_,k,ta,fl):B=cfg;C=floor if fl else N;H=[rs[A]for A in B['A']];A=rs[B[m]]if B[m]is not I else I;return D(H)<=k and U(A<na for(A,B)in H)and(A is I or A[1]>na and A[0]<nb_)and G(0 if A<xe else C(A)for(A,B)in H)+(C(E(A[0],na))if A else 0)<=C(ta)and G(F(vs[A])for A in B['A'])+(F(vs[B[m]])if A else 0)==val
	def A3(rs,vs,xe,na,nb_,k,ta,fl):
		H=[F(A)for A in vs];A=1
		for I in H:A=A*I.denominator//S.gcd(A,I.denominator)
		J=[P(B*A)for B in H];B=floor if fl else N;Q=[(0 if A<xe else B(A),C)for((A,D),C)in X(rs,J)if A<na];R=[(B(E(A,na)),D)for((A,C),D)in X(rs,J)if C>na and A<nb_]+[(0,0)];ta=B(ta);D=0
		for T in C(k+1):
			for K in AZ(Q,T):
				L=G(A for(A,B)in K)
				if L<=ta:
					M=G(A for(B,A)in K)
					for(U,O)in R:
						if L+U<=ta and M+O>D:D=M+O
		return F(D,A)
	A4=A5=A6=Q;AQ={}
	for(Ad,u,Ae,v)in(('w',A0,H[AS],H[AC]),('phi',A1,H[AW],H[AD]),('c_det',AO,H['c_det_one'],H[AR])):W,f=boot_gate_knapsack(V,u,l,s,i,e,n,r);A4&=Ae==(K(Ag(W),v)if j['on']else v);A5&=A2(V,f,u,W,s,i,e,n,r,J);A6&=W<=F(n)*F(t(u,i))+F(t(u,e));AQ[Ad]=O(bound=N(W),worst_row=v,ratio=N(W)/v,A_rows=[V[A]for A in a(f['A'])],B_row=V[f[m]]if f[m]is not I else I)
	A7=[A for A in C(D(V))if V[A][0]>=120];AT=[V[A]for A in A7];p=[(5*A,5*A+5)for A in C(7)];AU=[4.,2e1,7.,3e1,1e2,3.,4e1];AV=[(AT,[A0[A]for A in A7],122.,i,e,4,500),(AT,[A1[A]for A in A7],122.,i,e,4,430),(p,[4.,A,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(p,[4.,A,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(p,AU,5.,2e1,3e1,3,41),(p,AU,5.,2e1,3e1,3,33),(p,[.25]*7,3.,18.,3e1,3,41)];A8=A9=AA=Q
	for(Y,b,d,L,T,Z,g)in AV:W,f=boot_gate_knapsack(Y,b,Y[0][0],d,L,T,Z,g);A8&=W==A3(Y,b,d,L,T,Z,g,J);A9&=A2(Y,f,b,W,d,L,T,Z,g,J);AA&=W<boot_gate_knapsack(Y,b,Y[0][0],d,L,T,Z,Z*L+T)[0]or b[0]==.25
	q=48;AB=[20261126]
	def h(n):AB[0]=AB[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(AB[0]>>33)%n
	def AE(bd,a,z,q):
		A=[A for A in bd if a<=A<=z]
		if A and h(2):return A[h(D(A))]
		B=ceil(a*q);return(B+h(floor(z*q)-B+1))/q
	w=Q;AF=AG=AH=0
	for _ in C(q):
		AX=[1+h(4)for A in C(5+h(4))];AI=[0]
		for Af in AX:AI.append(AI[-1]+Af)
		o=[A/2. for A in AI];Y=[(o[A],o[A+1])for A in C(D(AX))];AY=o[-1];T=AE(o,AY/2.+.5,AY,2);L=AE(o,.5,T-.5,2);d=AE(o,B,L,4);Z=1+h(3);g=(1+h(P(Z*L+T)))/2.;b=[(h(9)if h(5)else 0)/4. for A in Y];W,f=boot_gate_knapsack(Y,b,B,d,L,T,Z,g);w&=W==A3(Y,b,d,L,T,Z,g,Q)and W>=A3(Y,b,d,L,T,Z,g,J)and A2(Y,f,b,W,d,L,T,Z,g,Q);AF+=W<boot_gate_knapsack(Y,b,B,d,L,T,Z,Z*L+T)[0];AG+=f[m]is not I;AH+=any(A%1!=0 for A in(d,L,T,g))
	w&=AF>=q//3 and AG>=q//4 and AH>=q//4;return O(ok=k(AM and AN and AP and A4 and A5 and A6 and A8 and A9 and AA and w),params_from_stored_data_ok=AM,rows_tile_ok=AN,worst_row_rederived_ok=AP,dp_reproduces_exported_ok=A4,argmax_certificate_ok=A5,bound_le_worst_row_exact_ok=A6,equals_exhaustive_enumeration_ok=A8,reduced_argmax_certificates_ok=A9,reduced_budgets_bind_ok=AA,random_instances_ok=w,random_instances=q,random_budget_binding=AF,random_with_B_child=AG,random_fractional_edges=AH,reduced_instances=D(AV),knap_on=j['on'],gate_binds=H[AS]<H[AC]and H[AW]<H[AD],bounds=AQ,tau=r,kA=n,x_ea=s,nA=i,nB=e)