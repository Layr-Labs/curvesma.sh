EP='emit9_step1'
EO='chord_enter'
EN='max_sa'
EM='div_err'
EL='t4_geom'
T='top_%d'
CU='maxb'
CT='maxb2'
CS='lvs'
CR='wheel_disp4'
CQ=bytearray
BY=list
BX=enumerate
AW=OverflowError
AI=dict
A1=False
A0=zip
s=.0
p=abs
n=int
o=min
h=any
g=tuple
a=float
Q=True
O=1.
N=max
H=pow
F=round
E=None
D=len
C=sum
A=range
import math as P,random,struct as BS,stor_bound as U
FP_CL=[24,71,70,108,77,75,73,71,69,67,65,108]
PHI_F3=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2)
WHEEL_OPS=AI(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,emit8_epoch_flush=13,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2)
EMIT8_P_MIN=1<<41
EMIT8_P_MAX=1<<66
EMIT8_FLUSH_AMORT=.006
E8_LOG2_V_LO=88.05
_E8_G=[[A/U.G_SC for A in A]for A in U.G]
def _icbrt(n):
	if n<=0:return 0
	A=F(n**(O/3.))
	while(A+1)**3<=n:A+=1
	while A**3>n:A-=1
	return A
def _e8_sh():
	from fractions import Fraction as E
	def F(l,h,st=100):B=(h-l)/st;return C(3.*(l+(A+.5)*B)**2*(1.005-(l+(A+.5)*B))**3*B for A in A(st))
	P=F(.0,.855,2000);G=[.855*(A/64.)**(O/3.)for A in A(65)];H=[];I=[];J=10**9;K=(171*J)**3;Q=64*200**3
	for B in A(64):L,M=G[B],G[B+1];H.append(((M**3-L**3)/.855**3,F(L,M)/P));D=_icbrt(B*K//Q);assert(D*200)**3*64<=B*K<((D+1)*200)**3*64;N=(E(201,200)-E(D,J))*U.B2;I.append(-(-N.numerator//N.denominator))
	return H,I
_E8_SH,_E8_R2=_e8_sh()
def _lll6(B,G):
	B=[BY(A)for A in B];K=[E]*6;L=[E]*6;H=[[s]*6 for A in A(6)];D=[s]*6;I=P.sumprod
	def J(s0=0):
		for C in A(s0,6):
			J=B[C];E=[a(A)for A in J];P=H[C]
			for F in A(C):
				M=I(J,L[F])/D[F];P[F]=M;Q=K[F]
				for N in A(6):E[N]-=M*Q[N]
			K[C]=E;O=[I(A,E)for A in G];L[C]=O;D[C]=I(E,O)
	C=1;J(0)
	while C<6:
		for M in A(C-1,-1,-1):
			O=F(H[C][M])
			if O:
				R,S=B[C],B[M];HC,HM=H[C],H[M]
				for Q in A(6):R[Q]-=O*S[Q]
				HC[M]-=O
				for Q in A(M):HC[Q]-=O*HM[Q]
		if D[C]>=(.99-H[C][C-1]**2)*D[C-1]:C+=1
		else:B[C],B[C-1]=B[C-1],B[C];J(C-1);C=N(C-1,1)
	return B,D
def _det6(M):
	B=[A[:]for A in M];E=1;H=1
	for C in A(6):
		D=next((A for A in A(C,6)if B[A][C]),-1)
		if D<0:return 0
		if D!=C:B[C],B[D]=B[D],B[C];E=-E
		I=B[C][C]
		for F in A(C+1,6):
			for G in A(C+1,6):B[F][G]=(B[F][G]*I-B[F][C]*B[C][G])//H
		H=I
	return E*B[5][5]
def _bm6(M):
	C=[A[:]for A in M];I=[1];F=1
	for B in A(6):
		D=C[B][B]
		if D<=0:return E
		I.append(D)
		for G in A(B+1,6):
			for H in A(B+1,6):
				J=C[G][H]*D-C[G][B]*C[B][H]
				if J%F:return E
				C[G][H]=J//F
		F=D
	return I
def _cert_fiber_D(pv,rt):
	B=pv;I=H(3,-1,B);F=[1]
	for J in A(5):F.append(F[-1]*rt%B)
	G=[C(M.ZK_NUM[D][A]*F[A]for A in A(6))*I%B for D in A(6)]
	if G[0]!=1:return E
	K=[[B,0,0,0,0,0]]+[[-G[C]%B]+[1 if A==C else 0 for A in A(1,6)]for C in A(1,6)];D,J=_lll6(K,_E8_G)
	if abs(_det6(D))!=B or any(C(D[A]*G[A]for A in A(6))%B for D in D):return E
	L=[[C(B[A]*U.G[A][D]for A in A(6))for D in A(6)]for B in D];return _bm6([[C(L[B][A]*D[E][A]for A in A(6))for E in A(6)]for B in A(6)])
from operator import add as _op_ad
def m_gs_ell_dp(Dm,r2l,K=24,G=512,cap=0):
	H=N(r2l);E=G+1;Y,Z=Dm[0],Dm[1];a=G*Z;b=P.isqrt;I=[b(4*A*H*Y//a)+1 for A in A(E)]
	for O in A(1,6):
		if cap and I[G]>cap:return[cap+1]*D(r2l)
		R=Dm[O+1]*G;S=4*K*K*Dm[O]*H;T=set()
		for U in A(K):
			B=[];J=0
			while Q:
				V=2*K*J+U;C=V*V*R//S
				if C>G:break
				B.append(C);W=2*K*(J+1)-U-1;X=W*W*R//S
				if X<=G:B.append(X)
				J+=1
			B.sort();T.add(tuple(B))
		F=[0]*E
		for B in T:
			if not B:continue
			if D(B)==1:C=B[0];F[C:]=map(N,F[C:],I[:E-C])
			else:
				L=[0]*E
				for M in B:L[M:]=map(_op_ad,L[M:],I[:E-M])
				F=BY(map(N,F,L))
		I=F
	return[I[o(G,(A*G+H-1)//H)]for A in r2l]
_E8_FL_C={}
_E8_P=[16375 if A0_ < U.E8_INNER_SHELLS else 8183 for A0_ in A(64)]
_E8_GS=(120,248,504,1016,2040,4088)
_E8_LB=[(G_,C(P.ceil(Q_*a(U.N_SC)/(F_-G_+1))*2.75+P.ceil(Q_*a(U.N_SC)/a(1<<38))*45.5+98. for((Q_,_),F_)in A0(_E8_SH,_E8_P)))for G_ in _E8_GS]
def e8_orbit_flush_ir(pv,rt):
	if not EMIT8_P_MIN<=pv<=EMIT8_P_MAX or rt is E:return E
	B=pv,rt;N=_E8_FL_C.get(B)
	if B in _E8_FL_C:return N
	I=2.**E8_LOG2_V_LO/pv
	if o(J0/I+98./G0 for(G0,J0)in _E8_LB)>.98:_E8_FL_C[B]=E;return E
	H=_cert_fiber_D(pv,rt)
	if H is E:_E8_FL_C[B]=E;return E
	O=[3*A for A in m_gs_ell_dp(H,_E8_R2,K=24,G=512,cap=5420)];D=E
	for G in _E8_GS:
		J=s;W=Q
		for((Q_,_),K,F)in A0(_E8_SH,O,_E8_P):
			if K>F-G+1:W=A1;break
			T=(F-G+1)//K;L=Q_*a(U.N_SC);J+=ceil(L/T)*2.75+ceil(L/a(1<<38))*45.5+98.
		if not W:continue
		M=J/I+98./G
		if D is E or M<D:D=M
	if D is not E and D>.98:D=E
	_E8_FL_C[B]=D;return D
BT=405,377,352,269,269,269
BU=537,500,468,357,357,357
R=g(2*A+1 for A in BT)
S=g(2*A+1 for A in BU)
I=[1]
for L in R[:-1]:I.append(I[-1]*L)
WB_MR=[1]
for L in S[:-1]:WB_MR.append(WB_MR[-1]*L)
PROD_MA_MR=I[-1]*R[-1]
PROD_MB_MR=WB_MR[-1]*S[-1]
A_OFF_MR=C(BT[A]*I[A]for A in A(6))
B_OFF_MR=C(BU[A]*WB_MR[A]for A in A(6))
_IA0,_IA1,_IA2,_IA3,_IA4,_IA5=I
_IB0,_IB1,_IB2,_IB3,_IB4,_IB5=WB_MR
_M64=(1<<64)-1
def _mr_da(a):return a[0]*_IA0+a[1]*_IA1+a[2]*_IA2+a[3]*_IA3+a[4]*_IA4+a[5]*_IA5&_M64
def _mr_db5(b):return b[0]*_IB0+b[1]*_IB1+b[2]*_IB2+b[3]*_IB3+b[4]*_IB4+b[5]*_IB5<<5&_M64
def _mr_pack_a(a):return A_OFF_MR+a[0]*_IA0+a[1]*_IA1+a[2]*_IA2+a[3]*_IA3+a[4]*_IA4+a[5]*_IA5&_M64
def _mr_pack_b(b):return B_OFF_MR+b[0]*_IB0+b[1]*_IB1+b[2]*_IB2+b[3]*_IB3+b[4]*_IB4+b[5]*_IB5
HT_SEED_BASE=1
PT_ORB=[]
PT_OLD=[]
PT_OLD_HAND=30
HT_NEW=AI(PRICE_ROW=6,PRICE_CAND=26,PRICE_HAND=38,PT_EXTRA=.0065,PT_ROWS=1.011,PT_CANDS=1.032)
def Gd(v):A=HT_NEW;return C(A*B for(A,B)in A0([A['PRICE_ROW']-WHEEL_OPS[CR],A['PRICE_CAND'],FP_CL[2]-PT_OLD_HAND+A['PRICE_HAND']]+FP_CL[3:],v))
def _st_f3(v):A,G,H,B,I,C,D,J,K,E,L,F=v;M=(A+2*H+2*B+C)%3;N=(A+2*G+2*B+I+2*C)%3;O=(A+2*G+2*H+B+2*I+2*C)%3;P=(D+2*K+2*E+F)%3;Q=(D+2*J+2*E+L+2*F)%3;R=(D+2*J+2*K+E+2*L+2*F)%3;return M+3*(N+3*(O+3*(P+3*(Q+3*R))))
def _add_st_f3(s1,s2):A=s2;B=s1;C=B%3;B//=3;D=A%3;A//=3;E=B%3;B//=3;F=A%3;A//=3;G=B%3;B//=3;H=A%3;A//=3;I=B%3;B//=3;J=A%3;A//=3;K=B%3;B//=3;L=A%3;A//=3;return(C+D)%3+3*((E+F)%3+3*((G+H)%3+3*((I+J)%3+3*((K+L)%3+3*((B+A)%3)))))
def _bad_st_f3(st):A=st;B=A%3;A//=3;C=A%3;A//=3;D=A%3;A//=3;E=A%3;A//=3;F=A%3;G=A//3;return B==0 and E==0 or C==0 and F==0 or D==0 and G==0
def _bad_f3(v):A,G,H,B,I,C,D,J,K,E,L,F=v;return(A+2*H+2*B+C)%3==0 and(D+2*K+2*E+F)%3==0 or(A+2*G+2*B+I+2*C)%3==0 and(D+2*J+2*E+L+2*F)%3==0 or(A+2*G+2*H+B+2*I+2*C)%3==0 and(D+2*J+2*K+E+2*L+2*F)%3==0
def wheel_prices_from_kernels(path):B=count_kernel_segments(path);return{A:B.get(A,-1)for A in WHEEL_OPS}
def BV(v,o=0):return C(FP_CL[A+o]*B for(A,B)in BX(v))
from fractions import Fraction as z
from math import sqrt,ceil,floor,log2
import model_bn254_v6 as M,descent_bn254_v6 as DESC
K=(1<<64)-1
EF=-(1<<63)
EG=(1<<63)-1
Q32=1<<32
Q38=1<<38
def G(x):
	if x<0 or x>K:raise AW(f"u64 overflow: {x}")
	return x
def J(x):
	if x<EF or x>EG:raise AW(f"i64 overflow: {x}")
	return x
def count_kernel_segments(path):
	import re;G=re.compile('^\\s+[a-z][a-z0-9.]*\\b');C={};A=E
	for F in U.ko(path):
		D=F.strip()
		if D.startswith('//@seg'):A=D.split()[1];C.setdefault(A,0);continue
		if D.startswith('//@end'):A=E;continue
		B=F.split('//',1)[0].rstrip()
		if A is E or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if G.match(B):C[A]+=1
	return C
def fp_prices_from_kernels(path):
	B=count_kernel_segments(path);D=[B['k0_body']+B['k0_back'],B['top_2']+B['body_2']+B['k1_exit']]
	for C in A(2,11):D.append(B[T%(C+1)]+B['body_%d'%(C+1)]+B[T%C])
	return D,B
def Ar(a,b):G(a);G(b);return a*b>>64
V=[0]*512+[ceil(sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
def Ge(r2):
	A=r2
	if A<1 or A>=1<<40:raise AW(f"u40 range error: {A}")
	C=64-A.bit_length();B=C&~1;D=A<<B>>53;return G(V[D]>>(B>>1))
def EH():
	D=[]
	for B in A(24,65):
		if B==64:D.append((64<<11,0,0));continue
		for C in A(1024,2048):
			if B<=53:E,F=C<<53-B,(C+1<<53-B)-1
			else:
				if C&(1<<B-53)-1:continue
				E=F=C>>B-53
			D.append((B<<11|C,E,F))
	return D
f=AI(n=0,fail=0,maxb=-999.,n2=0,fail2=0,maxb2=-999.)
AE=[0]*((64<<11)+1)
for(W,d,X)in EH():AE[W]=P.isqrt(X+1<<52)+1
def As(r2):
	if r2<1 or r2>=(1<<40)+1:raise AW(f"u40 range error: {r2}")
	A=r2-1;B=64-A.bit_length();C=A<<(B&63)&K;return AE[B<<11|C>>53]
def At(mem,off,w_lp):mem[off]=mem[off]+(w_lp&65535)&65535
B=P.sumprod
def _mv6(Mat,v):A=Mat;return B(A[0],v),B(A[1],v),B(A[2],v),B(A[3],v),B(A[4],v),B(A[5],v)
def AV(G,v):return B(v,(B(G[0],v),B(G[1],v),B(G[2],v),B(G[3],v),B(G[4],v),B(G[5],v)))
def _eval_poly(cs,s,p):
	A=0
	for B in reversed(cs):A=(A*s+B)%p
	return A
def EI(v,s,p):
	J=H(3,-1,p);D=s*s%p;E=D*s%p;F=E*s%p;K=F*s%p;C=0;L=M.ZK_NUM
	for G in A(6):
		I=v[G]
		if I:B=L[G];N=(B[0]+B[1]*s+B[2]*D+B[3]*E+B[4]*F+B[5]*K)%p;C=(C+I*N)%p
	return C*J%p
def _sqrt_mod(n,p):
	n%=p
	if n==0:return 0
	if H(n,(p-1)//2,p)!=1:return-1
	if p%4==3:A=H(n,(p+1)//4,p);return o(A,p-A)
	B,J=p-1,0
	while B&1==0:B>>=1;J+=1
	E=2
	while H(E,(p-1)//2,p)!=p-1:E+=1
	K,F,C,A=J,H(E,B,p),H(n,B,p),H(n,(B+1)//2,p)
	while C!=1:
		D,G=C,0
		while D!=1:D=D*D%p;G+=1
		I=H(F,1<<K-G-1,p);K=G;F=I*I%p;C=C*F%p;A=A*I%p
	return o(A,p-A)
def Y(p):
	def L(a,b):
		B,C=D(a),D(b);E=[0]*(B+C-1)
		for F in A(B):
			G=a[F]
			if G:
				for H in A(C):E[F+H]+=G*b[H]
		return[A%p for A in E]
	def I(a,m):
		a=a[:];B=D(m);E=1 if m[-1]==1 else H(m[-1],-1,p)
		while D(a)>=B:
			G=a[-1]if E==1 else a[-1]*E%p;F=D(a)-B
			for C in A(B):a[F+C]=(a[F+C]-G*m[C])%p
			while a and a[-1]==0:a.pop()
		return a
	def T(a,b):
		a=a[:];C=D(b);I=H(b[-1],-1,p);B=[0]*(D(a)-C+1)
		while D(a)>=C:
			G=a[-1]*I%p;E=D(a)-C;B[E]=G
			for F in A(C):a[E+F]=(a[E+F]-G*b[F])%p
			while a and a[-1]==0:a.pop()
		while B and B[-1]==0:B.pop()
		return B
	def N(b,e,m):
		if D(m)==7 and m==J:
			A=M._ppow_h(b,e,p)
			while A and A[-1]==0:A.pop()
			return A
		B=[1]
		while e:
			if e&1:B=I(L(B,b),m)
			b=I(L(b,b),m);e>>=1
		return B
	def O(a,b):
		while b:a,b=b,I(a,b)
		if a:A=H(a[-1],-1,p);a=[B*A%p for B in a]
		return a
	J=[A%p for A in M.H_COEFFS];C=N([0,1],p,J)
	if D(C)<2:C+=[0]*(2-D(C))
	C[1]=(C[1]-1)%p
	while C and C[-1]==0:C.pop()
	P=O(J,C)
	if D(P)<4:return[]
	U=random.Random(p);G=[P];F=[]
	while G:
		B=G.pop()
		if D(B)==2:F.append(-B[0]*H(B[1],-1,p)%p)
		elif D(B)==3:R=H(2*B[2],-1,p);S=_sqrt_mod((B[1]*B[1]-4*B[2]*B[0])%p,p);F.append((-B[1]+S)*R%p);F.append((-B[1]-S)*R%p)
		else:
			while Q:
				V=U.randrange(p);E=N([V,1],(p-1)//2,B)
				if E:E[0]=(E[0]-1)%p
				while E and E[-1]==0:E.pop()
				K=O(B,E)
				if 1<D(K)<D(B):G.append(K);G.append(T(B,K));break
	F.sort();return F
def _find_root_h(p):A=Y(p);return A[0]if A else E
EJ=20,10,0,50,40,30
Z=512,512,512,512,512,512
Gf=512,512,512,0,512,512
b=51,30,20,10,0,41
c=1024,1024,512,512,512,512
EK=0,5,1,2,3,4
e=C(2*Z[A]<<EJ[A]for A in A(6))
i=C(2*c[A]<<b[A]for A in A(6))
def Gg(v,sh,bi):
	C=0
	for B in A(6):C|=v[B]+bi[B]<<sh[B]
	return C
def _cone_of(v):
	A,B,C=v[3],-v[4],v[5];F=A+B+C
	if F==0:return-1
	if F>0:G=1
	else:G=0;A,B,C=-A,-B,-C
	if A>B and A>C:E,D=0,v[6]
	elif B>A and B>C:E,D=1,v[6]+v[8]+v[10]
	elif C>A and C>B:E,D=2,v[6]+v[7]+v[10]
	else:return-1
	if D==0:return-1
	return E<<2|G<<1|n(D>0)
def _canon_cone_ref(a,b,S,S2):
	D=a[3]-a[4]+a[5];M=(1,)if D>0 else(-1,)if D<0 else(1,-1);F=E;G=E
	for(C,A)in((a,b),(_mv6(S,a),_mv6(S,b)),(_mv6(S2,a),_mv6(S2,b))):
		H=1
		for I in EK:
			if A[I]!=0:H=1 if A[I]>0 else-1;break
		J=A if H==1 else(-A[0],-A[1],-A[2],-A[3],-A[4],-A[5]);N=J
		for K in M:
			B=C if K==1 else(-C[0],-C[1],-C[2],-C[3],-C[4],-C[5]);L=(K*D,B[3],B[3],B[4],B[5],B[0],B[1],B[2])+N
			if F is E or L>F:F=L;G=B,J
	return G
def Gh(G_sym,G_SC):
	G=G_sym;E=[z(0)]*6;D=[[z(1 if B==A else 0)for A in A(6)]for B in A(6)]
	for B in A(6):
		H=z(G[B][B])-C(D[B][A]*D[B][A]*E[A]for A in A(B));assert H>0;E[B]=H
		for I in A(B+1,6):D[I][B]=(z(G[I][B])-C(D[I][A]*D[B][A]*E[A]for A in A(B)))/H
	M=5*G_SC;F=[0]*6;J=[10**18];K=[0]
	def L(idx,rem):
		B=idx;H=C(D[A][B]*F[A]for A in A(B+1,6));I=rem/E[B];M=z(P.isqrt(I.numerator*I.denominator)+1,I.denominator);S=E[B]
		for N in A((-H-M).__floor__(),(-H+M).__ceil__()+1):
			O=N+H;Q=rem-S*O*O
			if Q>=0:
				F[B]=N
				if B==0:
					if h(F):
						R=AV(G,F);K[0]+=1
						if R<J[0]:J[0]=R
				else:L(B-1,Q)
	L(5,z(M));return J[0],K[0]
BW=32
HT_K=8
def ht_stratum(s_idx):
	C=s_idx;A=M.OP['p_lat'];D=M.OP.get('p_pt',M.OP['lx2']);F=A+(D-A)*C/BW;G=A+(D-A)*(C+1)/BW;E=n(2.**F)|1;B=n(2.**G)
	if B&1==0:B-=1
	return E,(B-E)//2+1
def ht_stream(hb):
	K,B,B,B,B,L=M.build_exact_int_geom(M.load_data()[EL]);N=n(F(1764*384.**2*L));C=[];D=[]
	for E in A(BW):
		O,G=ht_stratum(E);H=0;I=[]
		for P in A(HT_K):Q,J,R,S,T,U,B=ht_orbit(hb,E,P,O,G,K);H+=Q;I.append((J,R));D.append((J,[A[:]for A in S],T,U,N))
		C.append((G,H,I))
	return C,D
def ht_orbit(hb,s_idx,kd,L_i,M_s,G_sym):
	F=random.Random(hb<<20|s_idx<<8|kd);N=0
	while Q:
		N+=1;B=L_i+2*M.rand_below(F.getrandbits,M_s)
		if B&7 not in(1,3)or not M._isp(B):continue
		G=M._ppow_h([0,1,0,0,0,0],B,B);G[1]=(G[1]-1)%B;O=M.H_COEFFS if not h(G)else M._pgcd(G,M.H_COEFFS,B)
		if D(O)<=1:continue
		P=M._roots_mod(O,B)
		if not P:continue
		I=[];f=M.U_BN254%B
		for R in P:
			X=_eval_poly(M.W_COEFFS,R,B);S=-((M.U_BN254+1)%B*X+2)%B
			if S!=0:
				E=_sqrt_mod(H(S,-1,B),B)
				if E>0:I.append((R,E))
		if I:Y=D(I)//3;T,E=F.choice(I);Z=E if F.randrange(2)==0 else B-E;break
	a=H(3,-1,B);J=[1]
	for b in A(5):J.append(J[-1]*T%B)
	U=[C(M.ZK_NUM[D][A]*J[A]for A in A(6))*a%B for D in A(6)];V=U+[-Z*A%B for A in U];c=H(V[0],-1,B);K=[[B if A==0 else 0 for A in A(12)]]
	for W in A(1,12):
		L=-V[W]*c%B
		if L>B//2:L-=B
		K.append([L if A==0 else 1 if A==W else 0 for A in A(12)])
	b,d,e=DESC.bareiss_lll_12d(K,G_sym,1764,1000,A1,3,4,(24,25),Q);ht_orbit._last_rt=T;return N,B,Y,K,d,e,F
def _ht256(q,c,AQ,DM=.0,k_live=None):
	BA='emit9_last';A2=BW;D=k_live or HT_K;BB=A2*D;AS=[];AT=0;k=[];A3=[];AU=0;del PT_ORB[:];del PT_OLD[:];import pt_verify as BC;AV=[0];AW=HT_SEED_BASE;J=P.sumprod
	for AX in A(A2):
		BD,R=ht_stratum(AX);S=0;T=[];AY=[]
		for BE in A(D):
			AZ,l,Aa,m,B,A4,Ab=ht_orbit(AW,AX,BE,BD,R,q);S+=AZ;AU+=AZ;PT_ORB.append((l,[A[:]for A in m],B,A4,c));Z=[2.**(log2(AQ[12-A]/AQ[12])+.5*(log2(B[A])-A*log2(c)))for A in A(1,12)];BF,Bp=Z[0],C(Z[1:]);BG=[[(A4[C][A]<<32)//B[A+1]if C>A else 0 for A in A(12)]for C in A(12)];BH=[o(K,(B[A+1]<<64)//(B[A]*c))for A in A(12)];Ac=N(log2(B[A+1])-log2(B[A])-log2(c)for A in A(12));f['n']+=1;f['fail']+=Ac>=0;f[CU]=N(f[CU],Ac);BI=[((B[A]*c<<38)+B[A+1]-1)//B[A+1]for A in A(12)];A5=[0]*12
			for G in A(11,-1,-1):BJ=P.isqrt((B[G]*c+B[G+1]-1)//B[G+1])+1;A5[G]=BJ+C((A5[A]+1)//2 for A in A(G+1,12))
			Ad=[C(A5[A]for A in A(B+1,12))+1 for B in A(12)];BK=[B[A+1]/B[A]for A in A(12)];BL=sqrt(a(c));BM=[O/sqrt(BK[A])for A in A(12)];Ae=[[BG[A][B]for A in A(B+1,12)]for B in A(12)];Bq=[[m[A][B]for A in A(1,12)]for B in A(12)];A6=b=0;e=n=r=t=u=A7=s;BN=Ab.gauss;BO=Ab.random;BP=O/a(Q32);Br=m[0];Af=[((A[0]+2*A[2]+2*A[3]+A[5])%3,(A[0]+2*A[1]+2*A[3]+A[4]+2*A[5])%3,(A[0]+2*A[1]+2*A[2]+A[3]+2*A[4]+2*A[5])%3,(A[6]+2*A[8]+2*A[9]+A[11])%3,(A[6]+2*A[7]+2*A[9]+A[10]+2*A[11])%3,(A[6]+2*A[7]+2*A[8]+A[9]+2*A[10]+2*A[11])%3)for A in m];Ag,Ah,Ai,Aj,Ak,Al=Af[0];BQ=tuple(tuple(Af[A][B]for A in A(1,12))for B in A(6));BR,BS,BT,BU,BX,BY=BQ;BZ=BI[0];Am=Ad[0];Ba=Ae[0];M=WHEEL_OPS;A8=e8_orbit_flush_ir(l,ht_orbit._last_rt);d=A8 is not E;U=s if d else .008;A9=1.251 if d else 1.268;AA=a(M[EO]);An=a(M['emit8_step1'if d else EP]);g=a(M['emit8_last'if d else BA]);Ao=a(M[EP]);Ap=a(M[BA]);V=a(M[CR]);Bb=a(M['wheel_skip1_stub']);Bc=a(M['wheel_skip2_stub']);Bd=P.isqrt((B[0]*c+B[1]-1)//B[1])+1;W=s if 2*Bd+3<=128 else 2.;Be=[Ae[A][::-1]for A in A(12)];Aq=A(11,0,-1);Bf=O/11.;Bg=P.isqrt
			while b<160:
				AB=[BN(s,O)for A in Aq];Bh=BL*BO()**Bf/sqrt(J(AB,AB));v=[];AC=Q38;Ar=Q
				for G in Aq:
					As=-J(Be[G],v)if v else 0;At=F(As*BP+AB[G-1]*Bh*BM[G]);v.append(At);Au=p((At<<32)-As);Av=Ad[G]
					if Au>Av:
						Aw=Au-Av>>13;Ax=Aw*Aw*BH[G]>>64
						if Ax>AC:Ar=A1;break
						AC-=Ax
				if not Ar:continue
				X=v[::-1];Ay=-J(Ba,X);Bi=(AC*BZ>>64)+1;Az=Bg(Bi<<52)+1;AD=Ay-Am-Az+Q32-1>>32;A_=Ay+Am+Az>>32
				if AD>A_:continue
				AE=J(X,BR)%3;AF=J(X,BS)%3;AG=J(X,BT)%3;AH=J(X,BU)%3;AI=J(X,BX)%3;AJ=J(X,BY)%3;w=(AE==0 and AH==0 or AF==0 and AI==0 or AG==0 and AJ==0)|((AE+Ag)%3==0 and(AH+Aj)%3==0 or(AF+Ah)%3==0 and(AI+Ak)%3==0 or(AG+Ai)%3==0 and(AJ+Al)%3==0)<<1|((AE+2*Ag)%3==0 and(AH+2*Aj)%3==0 or(AF+2*Ah)%3==0 and(AI+2*Ak)%3==0 or(AG+2*Ai)%3==0 and(AJ+2*Al)%3==0)<<2;H=A_-AD+1;A6+=1;b+=H
				if w==7:e+=AA+V+W
				elif w==0:h=(H+127)//128;e+=AA+V+W+(h-1)*(V+W+2e1);n+=(H-1)*(An+U)+(g+U);u+=(H-1)*(Ao+.008)+(Ap+.008);r+=H*(g+U)-1+(H-1)//9;t+=H*A9;A7+=H*1.272
				else:
					e+=AA+V+W;i=(w|w<<3)>>AD%3&7;AK=i in(3,5,6);Bj,Bk=divmod(H,3);L=Bj*(1 if AK else 2)+C(1 for A in A(Bk)if not i>>A&1);h=(H+127)//128;Y=s
					if L>=1:
						if i&1==0:Y=s
						elif i&2==0:Y=Bb
						else:Y=Bc
					n+=Y+(h-1)*(V+W+Y+2e1);u+=Y+(h-1)*(V+W+Y+2e1);r+=(h-1)*(V+W+2e1)
					if L>=1:n+=(L-1)*(An+U)+(g+U);u+=(L-1)*(Ao+.008)+(Ap+.008);r+=L*(g+U)+(-1+(L-1)//(3 if AK else 6)if i&1==0 else 2*((L-1)//(3 if AK else 6)));t+=L*A9;A7+=L*1.272
			AT+=b;x=BV(Z)+BF*(e/A6);PT_OLD.append(x+(u+A7)/b)
			if BC.pt_cert(B,A4,c)[0]:B0=[Z[0]*HT_NEW['PT_ROWS'],Z[1]*HT_NEW['PT_CANDS']]+Z[2:];x=Gd(B0)+B0[0]*(e/A6)+HT_NEW['PT_EXTRA']*(g+1.+U+A9);B1=(r+t)/b+(A8 if d else s)
			else:AV[0]+=1;B1=(n+t)/b+(A8 if d else s)
			B2=x+B1;AS.append(F(B2,2));T.append((l,Aa,B2));AY.append((l,Aa,x))
		k.append((R,S,T));A3.append((R,S,AY))
	B3=j=B4=s
	for((R,S,T),(_,_,AL))in A0(k,A3):I=R*(D-O)/(S-O);B3+=I*C(B*C/A for(A,B,C)in T)/D;B4+=I*C(B*C/A for(A,B,C)in AL)/D;j+=I*C(B/A for(A,B,C)in T)/D
	y=B3/j;AM=B4/j;B5=B6=s
	for((R,S,T),(_,_,AL))in A0(k,A3):I=R*(D-O)/(S-O);B7=[B/A*(C-y)for(A,B,C)in T];AN=C(B7)/D;Bl=C((A-AN)**2 for A in B7)/(D-1);z=I*I/a(D-2);B5+=(I*I+z)*(Bl/D)+z*(AN*AN);B8=[B/A*(C-AM)for(A,B,C)in AL];AO=C(B8)/D;Bm=C((A-AO)**2 for A in B8)/(D-1);B6+=(I*I+z)*(Bm/D)+z*(AO*AO)
	AP=sqrt(B5)/j;B9=sqrt(B6)/j;Bn=F(y+3.*AP,3);AR=O+N(.03,DM/1e2);Bo=F(y+(AR-O)*(AM+3.*B9)+AR*3.*AP,3);return A2,D,BB,AT,AS,y,AP,AM,B9,Bn,AR,Bo,AV,AW,k,AU
def verify_ht_256orb(k_live=None):G=M.load_data()[EL];H,B,B,B,B,I=M.build_exact_int_geom(G);J=n(F(1764*384.**2*I));K=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];L,R,S,T,C,D,U,E,V,W,X,Y,Z,a,b,c=_ht256(H,J,K,.0,k_live=k_live);return AI(ok=Q,prod_256orb_strata=L,prod_256orb_draws_per_stratum=R,prod_256orb_count=S,prod_256orb_leaves_sampled=T,prod_256orb_min_ir=o(C),prod_256orb_max_ir=N(C),prod_256orb_wmean_ht_ir=F(D,3),prod_256orb_se_strat_ir=F(U,3),prod_256orb_gauss_wmean_ht_ir=F(E,4),prod_256orb_gauss_se_strat_ir=F(V,4),prod_256orb_exact_wmean_ht_ir=F(D-E,4),prod_256orb_wmean_plus_3se_ir=W,prod_256orb_extrap_factor=F(X,4),prod_256orb_extrap_upper_bound_ir=Y,prod_256orb_exact_rejection_ht=Q,prod_256orb_uniform_random_root_choice=Q,prod_256orb_pt_fallback_orbits=Z[0],prod_256orb_run=a,prod_256orb_strata_ht=b)
def verify_v20_lat_b2_and_srt(seed=20261121):
	B6=M.load_data()[EL];l,DP,DQ,R,c,AN=M.build_exact_int_geom(B6);DR=R[3]==[0,0,0,0,-1,0]and R[4]==[0,0,0,0,0,-1]and R[5]==[0,0,0,1,0,0];Bq,Fd=Gh(l,AN);Fe=1000*Bq;Ah=z(Fe)*z(13,20)**11;DS=n(F(1764*595.**2*AN));Br=n((z(Q38*DS)/Ah).__ceil__());Bs=(Q38*Br>>64)+1;Ff=P.isqrt(n((z(DS)/Ah).__ceil__()))+1;DT=n((z(3,2)**11*Ff).__ceil__());Bt=11*((1<<31)+1)*DT;DU=As(Bs);Fg=Bt+11*DT+1+DU+Q32>>32;Bu=DU+Q32>>13;DV=Bu*Bu;m=sorted(EH(),key=lambda e:e[1]);Fh=all(AE[m[A][0]]<=AE[m[A+1][0]]for A in A(D(m)-1))and all(m[A][2]+1==m[A+1][1]for A in A(D(m)-1))and m[0][1]==0 and m[-1][2]==(1<<40)-1;DW=C(1 for(A,C,B)in m if AE[A]*AE[A]<=B+1<<52);DX=C(1 for(A,B,C)in m if AE[A]>Ge(B+1));Fi=N(AE[A]/(sqrt(B+O)*67108864.)-O for(A,B,C)in m);DY=Bq==l[0][0]==753729 and Fh and Ah>32*AN and Br<=K and Bs<1<<40 and Bt<1<<63 and Fg<1<<22 and Bu<1<<32 and DV<=K;Bv=random.Random(seed^20903);Bw=0;B7=s
	for DZ in BY(A(1,2049))+[(1<<A)-1 for A in A(8,41)]+[1<<A for A in A(8,40)]+[1+M.rand_below(Bv.getrandbits,(1<<40)-1)for A in A(19000)]:
		Da=As(DZ);Bx=sqrt(DZ)*(1<<26)
		if Da<=Bx:Bw+=1
		Db=(Da-Bx)/Bx
		if Db>B7:B7=Db
	By=0;Dc=[0]*256;Bz=[0]*256
	for Dd in A(4096):
		Ai=Bv.randrange(256);De=65535 if Dd<16 else 32768 if Dd<32 else Bv.randrange(65536);At(Dc,Ai,De);B_=Bz[Ai];B_=B_+(De&65535)&65535;Bz[Ai]=B_
		if Dc[Ai]!=Bz[Ai]:By+=1
	Aj=[];W=101
	while D(Aj)<6:
		if M._isp(W)and W not in(2,3,19):
			Df=[A for A in A(W)if _eval_poly(M.H_COEFFS,A,W)==0]
			if D(Df)>=3:
				Dg=set();B8=H(3,-1,W)
				for A7 in Df:
					if A7 in Dg:continue
					AF=_eval_poly(M.SIGMA_NUM,A7,W)*B8%W;AO=_eval_poly(M.SIGMA_NUM,AF,W)*B8%W
					if D({A7,AF,AO})!=3:continue
					Dg.update((A7,AF,AO));C1=_eval_poly(M.W_COEFFS,A7,W);assert _eval_poly(M.W_COEFFS,AF,W)==C1 and _eval_poly(M.W_COEFFS,AO,W)==C1;Dh=-((M.U_BN254+1)%W*C1+2)%W
					if Dh==0:continue
					Ak=_sqrt_mod(H(Dh,-1,W),W)
					if Ak>0:
						Aj.append((W,(A7,AF,AO),Ak))
						if D(Aj)==6:break
		W+=2
	def Di(a,b,Wa,Wb):
		for B in A(6):
			C=Wa*AV(DP[B],a)+Wb*AV(DP[B],b)
			if C<0:return A1
			if C==0:
				D,E=_mv6(DQ[B],a),_mv6(DQ[B],b)
				if _canon_cone_ref(D,E,R,c)<_canon_cone_ref(a,b,R,c):return A1
		return Q
	def Fj(a,b):
		D=_canon_cone_ref(a,b,R,c);A=0
		for(B,C)in((a,b),(_mv6(R,a),_mv6(R,b)),(_mv6(c,a),_mv6(c,b))):
			if _canon_cone_ref(B,C,R,c)==D:
				if B in(a,g(-A for A in a))and C in(b,g(-A for A in b)):A+=1
		return A
	C2,C3=1,1;AP=18*AN;C4=[]
	for Fk in A(-2,3):
		for Fl in A(-2,3):
			for Fm in A(-2,3):
				for Fn in A(-2,3):
					for Fo in A(-2,3):
						for Fp in A(-3,4):
							C5=Fp,Fo,Fn,Fm,Fl,Fk
							if not h(C5):continue
							Dj=AV(l,C5)
							if Dj<=AP:C4.append((C5,Dj))
	C6={};Dk={}
	for(Fq,Fr)in C4:
		for(Fs,Ft)in C4:
			if Fr+Ft>AP:continue
			w,x=_canon_cone_ref(Fq,Fs,R,c)
			if(w,x)not in C6:
				B9=Fj(w,x);C6[w,x]=B9
				if Di(w,x,C2,C3):Dk[w,x]=B9
	C7=0;Dl=0;Dm=0
	for(d,(A7,AF,AO),Ak)in Aj:
		Dn={};Do={}
		for((w,x),B9)in C6.items():
			AQ=0
			for Dp in(A7,AF,AO):
				q=EI(w,Dp,d);AR=Ak*EI(x,Dp,d)%d
				if q==AR:AQ+=1
				if q==(d-AR)%d:AQ+=1
			if B9==3:AQ//=3
			if AQ:
				Dn[w,x]=AQ
				if(w,x)in Dk:Do[w,x]=AQ
		B8=H(3,-1,d);C8=[1]
		for _ in A(5):C8.append(C8[-1]*A7%d)
		Dq=[C(M.ZK_NUM[B][A]*C8[A]for A in A(6))*B8%d for B in A(6)];Dr=Dq+[-Ak*A%d for A in Dq];Fu=H(Dr[0],-1,d);AG=[[d if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AH=-Dr[U]*Fu%d
			if AH>d//2:AH-=d
			AG.append([AH if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC.bareiss_lll_12d(AG,l,C2,C3,A1,9,10);Fv=[[C(AG[B][C]*l[C][E]*AG[D][E]for C in A(6)for E in A(6))+C(AG[B][6+C]*l[C][E]*AG[D][6+E]for C in A(6)for E in A(6))for D in A(12)]for B in A(12)];r=[1]+[0]*12;BA=[[0]*12 for A in A(12)]
		for U in A(12):
			for Z in A(U+1):
				A8=Fv[U][Z]
				for B in A(Z):A8=(r[B+1]*A8-BA[U][B]*BA[Z][B])//r[B]
				if Z<U:BA[U][Z]=A8
				else:r[U+1]=A8
		Fw=[[J((BA[B][A]<<32)//r[A+1])if B>A else 0 for A in A(12)]for B in A(12)];Fx=[G(o(K,(r[A+1]<<64)//(r[A]*AP)))for A in A(12)];Fy=[G(((r[A]*AP<<38)+r[A+1]-1)//r[A+1])for A in A(12)];C9=[0]*12
		for B in A(11,-1,-1):Al=P.isqrt((r[B]*AP+r[B+1]-1)//r[B+1])+1;C9[B]=Al+C((C9[A]+1)//2 for A in A(B+1,12))
		Fz=[C(C9[A]for A in A(B+1,12))+1 for B in A(12)];BB={};BC={};Ds=[0]*12
		def Dt(k,rem,az,cur):
			H=rem;B=0
			for L in A(k+1,12):B=J(B-J(Fw[L][k]*Ds[L]))
			T=G(Ar(H,Fy[k])+1);M=As(T);F=Fz[k];U=(1 if k==0 else 0)if az else J(B-F-M+Q32-1)>>32;V=J(B+F+M)>>32;N=AG[k];W=Fx[k]
			for C in A(U,V+1):
				if k==0:
					O=[cur[A]+C*N[A]for A in A(12)];I,K=g(O[:6]),g(O[6:])
					if h(I)and h(K)and AV(l,I)+AV(l,K)<=AP:
						D,E=_canon_cone_ref(I,K,R,c);BB[D,E]=BB.get((D,E),0)+1
						if Di(D,E,C2,C3):BC[D,E]=BC.get((D,E),0)+1
				else:
					P=G(p(J((C<<32)-B)));X=P-F if P>F else 0;Q=X>>13;S=Ar(G(Q*Q),W)
					if S<=H:Ds[k]=C;Dt(k-1,H-S,az and C==0,[cur[A]+C*N[A]for A in A(12)])
		Dt(11,Q38,Q,[0]*12)
		if BB!=Dn or BC!=Do:C7+=1
		Dl+=C(BB.values());Dm+=C(BC.values())
	def Du(tb):
		A=1
		for B in EK:
			if tb[B]!=0:A=1 if tb[B]>0 else-1;break
		return g(A*B for B in tb)
	def F_(a,b):
		G,L=_mv6(R,a),_mv6(c,a);C=a[3]-a[4]+a[5];H=(1,)if C>0 else(-1,)if C<0 else(1,-1)
		if G==a:M=N(((A*C,A*a[3],A*a[3],A*a[4],A*a[5],A*a[0],A*a[1],A*a[2]),g(A*B for B in a))for A in H)[1];O=N(Du(A)for A in(b,_mv6(R,b),_mv6(c,b)));return 3,M,O
		F=E;D=0;I=E
		for(P,B)in((0,a),(1,G),(2,L)):
			for J in H:
				A=B if J==1 else(-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]);K=J*C,A[3],A[3],A[4],A[5],A[0],A[1],A[2]
				if F is E or K>F:F=K;D=P;I=A
		Q=b if D==0 else _mv6(R,b)if D==1 else _mv6(c,b);return D,I,Du(Q)
	Dv={}
	def CA(base,B0,l0,h0,T12_chk=E,verify_ref=Q,p_div=E,s0_div=E,rho_div=E):
		i=rho_div;j=s0_div;D=B0;k=verify_ref;B=p_div
		if l0>h0:return AI(lvs=0,fast=0,bnd=0,segs=0,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=0)
		F=h0-l0+1
		if not k and B is E:return AI(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=1)
		J=[base[A]+l0*D[A]for A in A(12)];L=_mr_pack_a(J[:6])&K;G=_mr_pack_b(J[6:])<<5&K;A3=_mr_da(D[:6]);A4=_mr_db5(D[6:]);l=N=m=0;n=E
		if B is not E:
			o=B,j,i;I=Dv.get(o)
			if I is E:
				A5=H(3,-1,B);Q=[1]
				for AQ in A(5):Q.append(Q[-1]*j%B)
				p=[C(M.ZK_NUM[D][A]*Q[A]for A in A(6))*A5%B for D in A(6)];I=p+[-i*A%B for A in p];Dv[o]=I
			n=1;S=P.sumprod(J,I)%B;A6=P.sumprod(D,I)%B
		A7,A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AJ=D;T,U,V,W,X,Y,Z,a,b,d,e,f=J;q,r,s,t,u,v=BT;w,x,y,z,A0,A1=BU
		for AR in A(F):
			if n is not E:
				if S!=0:m+=1
				S=(S+A6)%B
			if-q<=T<=q and-r<=U<=r and-s<=V<=s and-t<=W<=t and-u<=X<=u and-v<=Y<=v and-w<=Z<=w and-x<=a<=x and-y<=b<=y and-z<=d<=z and-A0<=e<=A0 and-A1<=f<=A1:
				g=T,U,V,W,X,Y;h=Z,a,b,d,e,f;AK=_mr_pack_a(g);O=_mr_pack_b(h)
				if L!=AK or G&31!=0 or G>>5!=O or L>=PROD_MA_MR or O>=PROD_MB_MR or O>=1<<59:N+=1
				if k:
					A2,AL,AM=F_(g,h);AN=(A2<<64|G)>>5&K
					if AN!=A2<<59|O:N+=1
					AO,AP=_canon_cone_ref(g,h,R,c)
					if AL!=AO or AM!=AP:l+=1
			else:N+=1
			T+=A7;U+=A8;V+=A9;W+=AA;X+=AB;Y+=AC;Z+=AD;a+=AE;b+=AF;d+=AG;e+=AH;f+=AJ;L=L+A3&K;G=G+A4&K
		return AI(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=l,ae=N,div_err=m,max_sa=1)
	CB=[((1,0,0,0,0,0),(0,1,0,0,0,0)),((5,0,0,0,0,0),(1,2,-3,4,-1,2)),((-7,0,0,0,0,0),(0,0,1,-2,3,-4)),((1,1,1,0,0,0),(0,1,-1,2,0,-1))]
	for(CC,G0)in[((0,1,0,0,0,0),(0,1,0,0,0,0)),((0,0,0,1,0,0),(1,-2,3,0,1,-1)),((1,0,1,0,1,0),(0,0,1,0,0,-2))]:G1=_mv6(R,CC);G2=_mv6(c,CC);CD=g(CC[A]+G1[A]+G2[A]for A in A(6));assert _mv6(R,CD)==CD;CB.append((CD,G0))
	BD=0
	for(Am,Dw)in CB:
		Dx=set();CE,CF=Am,Dw
		for _ in A(3):
			for G3 in(1,-1):
				for G4 in(1,-1):Dx.add(_canon_cone_ref(g(G3*A for A in CE),g(G4*A for A in CF),R,c))
			CE,CF=_mv6(R,CE),_mv6(R,CF)
		if D(Dx)!=1:BD+=1
		if Am[3]==0 and Am[4]==0 and Am[5]==0:
			Dy=CA(BY(Am)+BY(Dw),[1,0,0,0,0,0,0,1,0,0,0,0],0,4,verify_ref=Q)
			if Dy['mm']or Dy['ae']:BD+=1
	y=random.Random(seed);AA=n(F(1764*384.**2*AN));AS=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];G5=sqrt(1764.**6*1e3**6*M._det_mat(B6['GA'])**2)*AN**6;BE=49,51,53,55,57,59,61;CG=0;Dz=0;BF=0;BG=0;BH=0;An=0;D_=0;BI=0;BJ=0;CH=[];CI=[];CJ=[];CK=[];CL=0;CM=0;CN=0;CO=0;E0=0;BK=[];CP=999.;BL=0;BM=0;BN=0;BO=0;C0=0
	for G6 in BE:
		S=(1<<G6)+1
		while Q:
			if M._isp(S):
				Ao=_find_root_h(S)
				if Ao is not E:
					G7=_eval_poly(M.W_COEFFS,Ao,S);E1=-((M.U_BN254+1)%S*G7+2)%S
					if E1!=0:
						BP=_sqrt_mod(H(E1,-1,S),S)
						if BP>0:break
			S+=2
		G8=H(3,-1,S);CV=[1]
		for _ in A(5):CV.append(CV[-1]*Ao%S)
		E2=[C(M.ZK_NUM[B][A]*CV[A]for A in A(6))*G8%S for B in A(6)];E3=E2+[-BP*A%S for A in E2];G9=H(E3[0],-1,S);A2=[[S if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AH=-E3[U]*G9%S
			if AH>S//2:AH-=S
			A2.append([AH if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC.bareiss_lll_12d(A2,l,1764,1000,A1,3,4,(24,25));E4=[(_mv6(l,A[:6]),_mv6(l,A[6:]))for A in A2];GA=[[1764*P.sumprod(E4[B][0],A2[A][:6])+1000*P.sumprod(E4[B][1],A2[A][6:])for A in A(12)]for B in A(12)];I=[1]+[0]*12;Ap=[[0]*12 for A in A(12)]
		for U in A(12):
			for Z in A(U+1):
				A8=GA[U][Z]
				for B in A(Z):A8=(I[B+1]*A8-Ap[U][B]*Ap[Z][B])//I[B]
				if Z<U:Ap[U][Z]=A8
				else:I[U+1]=A8
		E5=o(I[A+1]/I[A]for A in A(12));CP=o(CP,log2(E5));assert E5>=a(Ah)*.999999;AT=n((42e2*S*G5/AS[12])**(O/6.));CW=[[J((Ap[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];E6=[G(o(K,(I[A+1]<<64)//(I[A]*AT)))for A in A(12)];GB=[G(((I[A]*AT<<38)+I[A+1]-1)//I[A+1])for A in A(12)];CX=[0]*12
		for B in A(11,-1,-1):Al=P.isqrt((I[B]*AT+I[B+1]-1)//I[B+1])+1;CX[B]=Al+C((CX[A]+1)//2 for A in A(B+1,12))
		GC=[C(CX[A]for A in A(B+1,12))+1 for B in A(12)];BQ=[0]*12;CY=[0]*12;Aq=[0]*12;Au=[0];CZ=[[CW[A][B]for A in A(B+1,12)]for B in A(12)];Ca=(I[2]<<38)//(I[1]*AT);GD=2*Ca;E7=P.sumprod;GE=[(_mr_da(A[:6]),_mr_db5(A[6:]))for A in A2];GF=A_OFF_MR&K,B_OFF_MR<<5&K;AU=[_st_f3(A2[A])for A in A(12)];BR=[E]+[([A<<(3 if B==1 else 0)for A in A(729)],[C[A]<<(3 if B==1 else 0)for A in A(729)],[C[C[A]]<<(3 if B==1 else 0)for A in A(729)])for B in A(1,12)for C in[[_add_st_f3(A,AU[B])for A in A(729)]]];GG=_add_st_f3(AU[0],AU[0]);GH=[BR[1][1][A]|((1 if _bad_st_f3(A)else 0)|(2 if _bad_st_f3(_add_st_f3(A,AU[0]))else 0)|(4 if _bad_st_f3(_add_st_f3(A,GG))else 0))for A in A(729)];GI=[B for B in GH for C in A(8)]+[0]*2360
		def Cb(k,rem,az,cur,c0_passed=E,st_cur=0,bmask_passed=E,c21=E):
			X=bmask_passed;Y=st_cur;Z=c0_passed;C=cur;M=rem;H=c21;nonlocal BF,BG,BH,An,C0,C0,BI,BJ;BQ[k]+=1;G=-CZ[10][0]*Aq[11]if k==10 else-E7(CZ[k],Aq[k+1:])if k<11 else 0
			if G<EF or G>EG:raise AW(f"i64 ck overflow: {G}")
			if k==0 and Z is not E and Z!=G:C0+=1
			O=(M*GB[k]>>64)+1
			if O<1 or O>=1<<40:raise AW(f"u40 r2 overflow: {O}")
			a=As(O);N=GC[k];F=(1 if k==0 else 0)if az else G-N-a+Q32-1>>32;I=G+N+a>>32
			if F>I:return
			D=A2[k];J=GE[k]
			if k==0:
				if H is not E:
					n=H[0]+F*J[0]&K;b=H[1]+F*J[1]&K;c=[C[A]+F*D[A]for A in A(12)]
					if n!=_mr_pack_a(c[:6])or b&31!=0 or b>>5!=_mr_pack_b(c[6:]):BJ+=1
				if X is not E:
					d=I-F+1;BI+=d;e=_st_f3(C);f=_add_st_f3(e,AU[0]);o=_bad_st_f3(e),_bad_st_f3(f),_bad_st_f3(_add_st_f3(f,AU[0]));q,r=divmod(d,3);s=F%3
					for Q in(0,1,2):
						g=q+(1 if(Q-s)%3<r else 0)
						if g and bool(X>>Q&1)!=o[Q]:y+=g
				L=CA(C,D,F,I,T12_chk=AT,verify_ref=Au[0]<400,p_div=S,s0_div=Ao,rho_div=BP);Au[0]+=L[CS];BF+=L['mm'];BG+=L['ae'];BH+=L[EM]
				if L[EN]>An:An=L[EN]
			elif k==1:
				R=I-F+1;t=(2*R*N*Ca>>32)+2+R*R;u=(F<<32)-G;h=p(u)>>13;v=h*h*E6[1]>>64;P=M+t-v;i=((2*F+1)*Q32-2*G)*Ca>>32;j=-E7(CZ[0][1:],Aq[2:])-CW[1][0]*F;T=BR[1][F%3][Y]
				for B in A(F,I+1):
					T=GI[T];CY[0]+=P<0
					if P>=0:Aq[1]=B;Cb(0,P,az and B==0,(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),j,0,T&7,(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					P-=i;i+=GD;j-=CW[1][0]
			else:
				w=E6[k];U=BR[k][F%3][Y]
				for B in A(F,I+1):
					V=(B<<32)-G;l=-V if V<0 else V;x=l-N if l>N else 0;m=x>>13;W=m*m*w>>64;CY[k-1]+=W>M
					if W<=M:Aq[k]=B;Cb(k-1,M-W,az and B==0,C if B==0 else(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),E,U,E,H if B==0 else(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					U=BR[k][1][U]
		Cb(11,Q38,Q,[0]*12,E,0,E,GF);CG+=Au[0];Dz+=C(BQ);CH.append(F(C(BQ)/N(1,Au[0]),3));E8=[2.**(log2(AS[12-A]/AS[12])+.5*(log2(I[A])-A*log2(AT)))for A in A(1,12)];CI.append(F(C(E8),3));CJ.append(F(BV([A+B for(A,B)in A0(BQ,CY)])/N(1,Au[0]),2));CK.append(F(BV(E8),2));E9=[[J((Ap[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];GJ=[G(o(K,(I[A+1]<<64)//(I[A]*AA)))for A in A(12)];EA=N(log2(I[A+1])-log2(I[A])-log2(AA)for A in A(12));f['n2']+=1;f['fail2']+=EA>=0;f[CT]=N(f[CT],EA);EB=[G(((I[A]*AA<<38)+I[A+1]-1)//I[A+1])for A in A(12)]
		for GK in EB:BL=N(BL,GK.bit_length())
		Cc=[0]*12
		for B in A(11,-1,-1):Al=P.isqrt((I[B]*AA+I[B+1]-1)//I[B+1])+1;Cc[B]=Al+C((Cc[A]+1)//2 for A in A(B+1,12))
		BW=[C(Cc[A]for A in A(B+1,12))+1 for B in A(12)];GL=[I[A+1]/I[A]for A in A(12)];GM=sqrt(a(AA));Cd=0;GN=0;GO=0;GP=0;GQ=0;GR=0;GS=0;GT=0;EC=0
		while Cd<300:
			ED=[y.gauss(s,O)for A in A(11)];GU=C(A*A for A in ED);GV=GM*y.random()**(O/11.)/sqrt(GU);Av=[0]*12;Ce=Q38;EE=Q
			for B in A(11,0,-1):
				Aw=0
				for Z in A(B+1,12):Aw=J(Aw-J(E9[Z][B]*Av[Z]))
				BO=N(BO,p(Aw).bit_length());Av[B]=n(F(Aw/a(Q32)+ED[B-1]*GV/sqrt(GL[B])));EQ=G(p(J((Av[B]<<32)-Aw)));GW=EQ-BW[B]if EQ>BW[B]else 0;ER=GW>>13;ES=G(ER*ER);BN=N(BN,ES.bit_length());ET=Ar(ES,GJ[B])
				if ET>Ce:EE=A1;break
				Ce-=ET
			if not EE:continue
			BZ=0
			for Z in A(1,12):BZ=J(BZ-J(E9[Z][0]*Av[Z]))
			EU=G(Ar(Ce,EB[0])+1);BM=N(BM,EU.bit_length());EV=As(EU);EW=J(BZ-BW[0]-EV+Q32-1)>>32;EX=J(BZ+BW[0]+EV)>>32
			if EW>EX:continue
			GX=[C(Av[A]*A2[A][B]for A in A(1,12))for B in A(12)];t=CA(GX,A2[0],EW,EX,T12_chk=AA,verify_ref=Q,p_div=S,s0_div=Ao,rho_div=BP)
			if t[CS]==0:continue
			GN+=1;Cd+=t[CS];GO+=t['fast'];GP+=t['bnd'];GQ+=t['segs'];GR+=t['bspl'];GS+=t['fspl'];GT+=t['cross'];EC+=t['clips'];CM+=t['mm'];CN+=t['ae'];CO+=t[EM]
		CL+=Cd;E0+=EC;Cf=[2.**(log2(AS[12-A]/AS[12])+.5*(log2(I[A])-A*log2(AA)))for A in A(1,12)];GY=Cf[0];IU=C(Cf[1:]);GZ=BV(Cf);Ga=a(WHEEL_OPS[EO]+WHEEL_OPS[CR]);Gb=GY*Ga;Gc=a(WHEEL_OPS[EP])+.015;Gd=GZ+Gb+Gc+M.C_LAT_APPLY;BK.append(F(Gd,2))
	Gi=C(O/A for A in BE);Gj=F(C(O/A*B for(A,B)in A0(BE,BK))/Gi,2);Gk=N(BK);EY=F(1e2*N(p(A-B)/o(A,B)for(A,B)in A0(CH,CI)),2);Cg=F(1e2*N(p(A-B)/o(A,B)for(A,B)in A0(CJ,CK)),2);Gl,Gm,EZ,Gn,Ea,Eb,Go,Ec,Gp,Gq,Gr,Gs,Gt,Gu,Gv,Gw=_ht256(l,AA,AS,Cg);Gx=B6['GA'];e=[Gx[B][:]+[O if B==A else s for A in A(6)]for B in A(6)]
	for u in A(6):
		Ed=N(A(u,6),key=lambda r:p(e[r][u]));e[u],e[Ed]=e[Ed],e[u];Gy=e[u][u];e[u]=[A/Gy for A in e[u]]
		for Ax in A(6):
			if Ax!=u and e[Ax][u]:Gz=e[Ax][u];e[Ax]=[e[Ax][A]-Gz*e[u][A]for A in A(12)]
	Ee=[sqrt(e[A][6+A])for A in A(6)];Ef=[F(572.*sqrt(O+M.SC_GUARD_DELTA)*A,1)for A in Ee];Eg=[F(572.*sqrt(1.764*(O+M.SC_GUARD_DELTA))*A,1)for A in Ee];Eh=all(Ef[A]<BT[A]+O for A in A(6))and all(Eg[A]<BU[A]+O for A in A(6))and PROD_MB_MR<1<<59;X=1024;G_=16;H0=16;IV=6;AJ=[]
	for H1 in A(0,4):
		for H2 in A(-4,5):
			for H3 in A(-4,5):
				for H4 in A(-2,3):
					Ba=H4,0,0,H1,H2,H3
					if h(Ba):H5=C(Ba[B]*l[B][C]*Ba[C]for B in A(6)for C in A(6));AJ.append((H5,Ba))
					if D(AJ)>=X:break
				if D(AJ)>=X:break
			if D(AJ)>=X:break
		if D(AJ)>=X:break
	AJ.sort(key=lambda x:x[0]);Ch=[A for(B,A)in AJ];Ei=[Gg(A,EJ,Gf)for A in Ch]
	def Ej(pa_v):
		A=pa_v;B=A>>50&511;C=(A>>40&1023)-508;D=(A>>30&1023)-508;E=(A>>20&1023)-510
		if A>>10&1023!=512 or A&1023!=512 or not(0<=B<4 and 0<=C<9 and 0<=D<9 and 0<=E<5):return-1
		return B<<11|C<<7|D<<3|E
	Bb=[-1]*8192
	for(H6,H7)in BX(Ei,1):Ci=Ej(H7);assert Ci>=0 and Bb[Ci]==-1;Bb[Ci]=H6
	def H8(av):A=av;B=A[0]&65535|(A[1]&65535)<<16|(A[2]&65535)<<32|(A[3]&65535)<<48;C=A[4]&65535|(A[5]&65535)<<16;return G(B),G(C)
	def AX(v):v&=65535;return v-65536 if v>=32768 else v
	Ek=[E]+[H8(A)for A in Ch]
	def El(w0,w1,c_k,p_val,bias_val,inv_p):C=p_val;B=c_k;F=AX(w0);H=AX(w0>>16);I=AX(w0>>32);K=AX(w0>>48);L=AX(w1);M=AX(w1>>16);A=J(F*B[0]);A=J(A+J(H*B[1]));A=J(A+J(I*B[2]));A=J(A+J(K*B[3]));A=J(A+J(L*B[4]));A=J(A+J(M*B[5]));E=G(A+bias_val);N=Ar(E,inv_p);D=G(E-G(N*C));assert D<2*C;return D-C if D>=C else D
	Cj=0;Ck=0;Bc=0
	for H9 in(42,46,48):
		Y=(1<<H9)+1
		while Q:
			if M._isp(Y):
				Cl=_find_root_h(Y)
				if Cl is not E:
					HA=_eval_poly(M.W_COEFFS,Cl,Y);Em=-((M.U_BN254+1)%Y*HA+2)%Y
					if Em!=0:
						En=_sqrt_mod(H(Em,-1,Y),Y)
						if En>0:break
			Y+=2
		HB=H(3,-1,Y);Cm=[1]
		for _ in A(5):Cm.append(Cm[-1]*Cl%Y)
		Eo=[C(M.ZK_NUM[B][A]*Cm[A]for A in A(6))*HB%Y for B in A(6)];Ep=-H(En,-1,Y)%Y;HC=[A*Ep%Y for A in Eo];Eq=G(3072*Y);HD=G((1<<64)//Y);Bc=N(Bc,(2*Eq).bit_length())
		for L in A(X,0,-1):
			Cn,Co=Ek[L];HE=El(Cn,Co,HC,Y,Eq,HD);q=Ch[L-1];HF=C(q[A]*Eo[A]for A in A(6))*Ep%Y
			if HE!=HF:Cj+=1
			Ck+=1
	V=127
	while Q:
		if M._isp(V):
			Cp=_find_root_h(V)
			if Cp is not E:
				HG=_eval_poly(M.W_COEFFS,Cp,V);Er=-((M.U_BN254+1)%V*HG+2)%V
				if Er!=0:
					Es=_sqrt_mod(H(Er,-1,V),V)
					if Es>0:break
		V+=2
	HH=H(3,-1,V);Cq=[1]
	for _ in A(5):Cq.append(Cq[-1]*Cp%V)
	HI=[C(M.ZK_NUM[B][A]*Cq[A]for A in A(6))*HH%V for B in A(6)];HJ=-H(Es,-1,V)%V;HK=[A*HJ%V for A in HI];HL=G(3072*V);HM=G((1<<64)//V);T=16;Ay=(V+T-1)//T;A3=[0]*(X+1);Cr=[0]*Ay;Et=[0]*(X+1);HN=(1<<47)-1
	for L in A(X,0,-1):Cn,Co=Ek[L];B=El(Cn,Co,HK,V,HL,HM);A3[L]=B;b=B//T;Et[L]=Cr[b];Cr[b]=(B&T-1)<<47|L
	Cs=0
	for b in A(Ay):
		Az=y.randint(40,X);Eu=set();Bd=Cr[b]
		while Bd:
			L=Bd&HN
			if L>Az:break
			Eu.add((Bd>>47,L));Bd=Et[L]
		HO={(A3[A]&T-1,A)for A in A(1,Az+1)if A3[A]//T==b}
		if Eu!=HO:Cs+=1
	A4=[0]*(Ay+1)
	for L in A(1,X+1):A4[A3[L]//T+1]+=1
	for b in A(Ay):A4[b+1]+=A4[b]
	AY=[0]*X;HP=A4[-1]
	for L in A(X,0,-1):B=A3[L];b=B//T;A4[b+1]-=1;AY[A4[b+1]]=L<<17|B&T-1
	A4=A4[1:]+[HP];Ct=0;AB=2048
	for b in A(Ay):
		Az=y.randint(40,X);Ev=Az<<17|15
		for Be in(1,-1):
			Cu=[0]*(T*AB);Cv=[0]*(T*AB);HQ,Ew=A4[b],A4[b+1];A9=HQ;Bf=0 if Be>0 else(T-1)*AB
			while A9+4<=Ew:
				HR,HS,HT,Ex=AY[A9],AY[A9+1],AY[A9+2],AY[A9+3]
				if Ex>Ev:break
				for AZ in(HR,HS,HT,Ex):A5=AZ&15;Cw=Bf+(A5<<11)if Be>0 else Bf-(A5<<11);At(Cu,Cw+(AZ>>16>>1),720)
				A9+=4
			while A9<Ew:
				AZ=AY[A9];A9+=1
				if AZ>Ev:break
				A5=AZ&15;Cw=Bf+(A5<<11)if Be>0 else Bf-(A5<<11);At(Cu,Cw+(AZ>>16>>1),720)
			for L in A(1,Az+1):
				if A3[L]//T==b:
					A5=A3[L]&T-1
					if Be<0:A5=T-1-A5
					Cv[A5*AB+L]=Cv[A5*AB+L]+720&65535
			if Cu!=Cv:Ct+=1
	i=G_;Aa=4;A6=0
	for Ey in(0,1,(1<<34)+7,(1<<35)-1):
		if G(Ey<<15)>=1<<50:A6+=1
		if G(Ey<<14)>=1<<49:A6+=1
	for Bg in(0,1,32768,(1<<28)-1):
		Cx=G((1<<35)-1<<29|Bg)
		if Cx>>29!=(1<<35)-1 or Cx<<35&K!=G(Bg<<35):A6+=1
		if G((Cx<<35&K)+((1<<49)-2)&K)!=(Bg<<35)+((1<<49)-2):A6+=1
		if G((Bg<<35)+((1<<49)-2))>=1<<64:A6+=1
	Cy=0;AK=i*H0*8;A_=[0]*(AK+1);Ab=[1]+[0]*(i-1)
	for B0 in A(AK):
		if B0&7==0:HU=o(A(i),key=lambda s:Ab[s]);Cz=HU
		Ez=Ab[Cz];Ab[Cz]=Ez+1;A_[B0]=G(Cz<<29|Ez)
	A_[AK]=0
	if h(A_[A]==0 for A in A(AK)):Cy+=1
	E_=[[[0]*(X+1)for A in A(Ab[B])]for B in A(i)];C_=[[[0]*(X+1)for A in A(Ab[B])]for B in A(i)];D0=2041;HV=(1<<35)-1;AL=[56]*i;D1=[CQ(16384)for A in A(i)];B1=0;Bh=0;B2=0;F0=BS.Struct('<Q').pack_into;F1=BS.Struct('<Q').unpack_from;HW=BS.Struct('<QQ').pack_into;HX=BS.Struct('<QQ').unpack_from
	def F2(sid_v,w_lp_v,cnt_v):
		C=sid_v;nonlocal B2;B=D1[C];HW(B,0,cnt_v|w_lp_v<<16,0);D,H=HX(B,0);E=D&65535;I=D>>16&65535;assert 1<=E<=D0;B2+=1;F=56;J=E_[C]
		for H in A(E):G=F1(B,F)[0];F+=8;At(J[G>>35],(G&HV)>>1,I)
	F3=M.rand_below;F4=y.getrandbits
	for F5 in A(224):
		D2=752+F5;HY=37000 if F5 in(0,223)else 18
		for HZ in A(HY):
			L=1+F3(F4,X);B0=AK if HZ%500==0 else F3(F4,AK);Ha=Ei[L-1];D3=A_[B0];k=D3>>29;F6=D3&(1<<29)-1
			if B0<AK:C_[k][F6][L]=C_[k][F6][L]+D2&65535
			Hb=Bb[Ej(Ha)];F7=G((D3<<35&K)+(Hb<<1))
			if F7>=1<<64:A6+=1
			F0(D1[k],AL[k],F7);AL[k]+=8
			if AL[k]&16384:
				if AL[k]!=16384:A6+=1
				F2(k,D2,D0);AL[k]=56;B1+=1
		for k in A(i):
			F8=AL[k]-56>>3
			if F8:F2(k,D2,F8);AL[k]=56;Bh+=1
	D1=E;Bb=E;A_=E;Bi=0
	for Bj in A(i):
		Hc=1 if Bj==0 else 0
		for F9 in A(Hc,Ab[Bj]):
			if E_[Bj][F9]!=C_[Bj][F9]:Bi+=1
	FA=Bi==0 and A6==0 and B2==B1+Bh;Hd=i;FB=[CQ(16384)for A in A(Aa)];FC=[CQ(16384)for A in A(Aa)];D4=[0]*Aa
	for Ac in A(1,X+1):AC=A3[Ac]//T%Aa;FD=D4[AC];F0(FB[AC],FD*8,Ac<<17|A3[Ac]&T-1);D4[AC]=FD+1
	D5=0;FE=[0]*(T*AB);D6=[0]*(T*AB)
	for Ac in A(1,X+1):FF=(A3[Ac]&T-1)*AB+Ac;D6[FF]=D6[FF]+720&65535
	for AC in A(Aa):
		FC[AC][:]=FB[AC]
		for He in A(D4[AC]):FG=F1(FC[AC],He*8)[0];At(FE,((FG&15)<<11)+(FG>>16>>1),720)
	if FE!=D6:D5+=1
	FH=256;Hf=i;D7=0;D8=[0]*i;D9=[y.randint(1,64)for A in A(FH)]
	for Hg in D9:Hh=o(A(i),key=lambda s:D8[s]);D8[Hh]+=Hg
	if N(D8)>C(D9)/a(i)+N(D9)+1e-09:D7+=1
	Bk=B6['GB'];Hi=Bk[0][0];AD=[[Bk[B][A]-Bk[B][0]*Bk[0][A]/Hi for A in A(1,6)]for B in A(1,6)];Hj=sqrt(N(C((.5 if B>>C&1 else-.5)*AD[C][D]*(.5 if B>>D&1 else-.5)for C in A(5)for D in A(5))for B in A(32)));Hk=8.*P.pi*P.pi/15./sqrt(M._det_mat(AD));j=[AD[B][:]+[O if B==A else s for A in A(5)]for B in A(5)]
	for v in A(5):
		FI=N(A(v,5),key=lambda r:p(j[r][v]));j[v],j[FI]=j[FI],j[v];Hl=j[v][v];j[v]=[A/Hl for A in j[v]]
		for B3 in A(5):
			if B3!=v and j[B3][v]:Hm=j[B3][v];j[B3]=[j[B3][A]-Hm*j[v][A]for A in A(10)]
	Hn=[sqrt(j[A][5+A])for A in A(5)];DA=0;Ho,Hp,Hq,Hr,Hs=AD[0];Ht,Hu,Hv,Hw=AD[1][1:];Hx,Hy,Hz=AD[2][2:];H_,I0=AD[3][3:];I1=AD[4][4]
	for Bl in(4.,8.,12.):
		FJ,FK,FL,FM,FN=[n(floor(Bl*Hn[A]))for A in A(5)];I2=Bl*Bl+1e-12;FO=0
		for Ad in A(-FJ,FJ+1):
			I3=Ho*Ad*Ad;I4=2.*Hp*Ad;I5=2.*Hq*Ad;I6=2.*Hr*Ad;I7=2.*Hs*Ad
			for B4 in A(-FK,FK+1):
				I8=I3+B4*(I4+Ht*B4);I9=I5+2.*Hu*B4;IA=I6+2.*Hv*B4;IB=I7+2.*Hw*B4
				for Bm in A(-FL,FL+1):
					IC=I8+Bm*(I9+Hx*Bm);ID=IA+2.*Hy*Bm;IE=IB+2.*Hz*Bm
					for DB in A(-FM,FM+1):
						IF=IC+DB*(ID+H_*DB);IG=IE+2.*I0*DB
						for FP in A(-FN,FN+1):
							if IF+FP*(IG+I1*FP)<=I2:FO+=1
		if FO>Hk*(Bl+Hj)**5:DA+=1
	def DC(a,b):
		C=[0]*11
		for D in A(6):
			for B in A(6):C[D+B]+=a[D]*b[B]
		for E in A(10,5,-1):
			F=C[E]
			if F:
				for B in A(6):C[E-6+B]-=F*M.H_COEFFS[B]
		return C[:6]
	def IH(M6):
		B=[A[:]for A in M6];D=1;H=1
		for C in A(5):
			if B[C][C]==0:
				E=next((A for A in A(C+1,6)if B[A][C]!=0),-1)
				if E<0:return 0
				B[C],B[E]=B[E],B[C];D=-D
			I=B[C][C]
			for F in A(C+1,6):
				for G in A(C+1,6):B[F][G]=(B[F][G]*I-B[F][C]*B[C][G])//H
			H=I
		return D*B[5][5]
	def FQ(a,b,u_val=M.U_BN254):
		D=[C(a[A]*M.ZK_NUM[A][B]for A in A(6))for B in A(6)];E=[C(b[A]*M.ZK_NUM[A][B]for A in A(6))for B in A(6)];F=DC(D,D);L=[(u_val+1)*A+2*B+C for(A,B,C)in A0(DC(M.W_COEFFS,F),F,DC(E,E))];G=[];B=L[:]
		for N in A(6):
			G.append(B)
			if N<5:
				H=[0]+B[:5];I=B[5]
				if I:
					for J in A(6):H[J]-=I*M.H_COEFFS[J]
				B=H
		K=p(IH([[G[A][B]for A in A(6)]for B in A(6)]));assert K%9**6==0;return K//9**6
	def FR(P0,xs):
		B=[BY(xs)]
		while D(B[-1])>1:C=B[-1];B.append([C[A]*C[A+1]if A+1<D(C)else C[A]for A in A(0,D(C),2)])
		G=[P0%B[-1][0]]
		for J in A(D(B)-2,-1,-1):G=[G[A>>1]%B for(A,B)in BX(B[J])]
		H=[]
		for(I,K)in A0(xs,G):
			E=I;F=P.gcd(E,K)
			while F>1:E//=F;F=P.gcd(E,F)
			H.append((E,I//E))
		return H
	Ae=[]
	while D(Ae)<64:
		q=[y.randint(-220,220)for A in A(6)];AM=[y.randint(-300,300)for A in A(6)]
		if h(q)and h(AM)and M.is_ideal_primitive_oh(q,AM):Ae.append(FQ(q,AM))
	FS=M._primes_upto(1<<14);FT=1
	for Af in FS:FT*=Af
	FU=[]
	for B5 in A(0,64,16):FU.extend(FR(FT,Ae[B5:B5+16]))
	DD=0
	for(FV,(II,IJ))in BX(FU):
		Bn=Ae[FV]
		for Af in FS:
			while Bn%Af==0:Bn//=Af
		if Bn!=II or Ae[FV]//Bn!=IJ:DD+=1
	def IK(n):
		if n<2:return A1
		for D in(2,3,5,7,11,13,17,19,23,29,31,37):
			if n==D:return Q
			if n%D==0:return A1
		C=n-1;E=0
		while C&1==0:C>>=1;E+=1
		for F in(2,3,5,7,11,13,17,19,23,29,31,37):
			if F>=n:continue
			B=H(F,C,n)
			if B in(1,n-1):continue
			for G in A(E-1):
				B=B*B%n
				if B==n-1:break
			else:return A1
		return Q
	def IL(n):
		if n&1==0:return 2
		G=P.gcd
		for E in A(1,50):
			C=B=2;D=1
			while D==1:
				F=1;H,I=C,B
				for J in A(32):C=(C*C+E)%n;B=(B*B+E)%n;B=(B*B+E)%n;F=F*(C-B)%n
				D=G(F,n)
				if D==n:
					C,B=H,I;D=1
					while D==1:C=(C*C+E)%n;B=(B*B+E)%n;B=(B*B+E)%n;D=G(p(C-B),n)
			if D!=n:return D
		return n
	def IM(n,small_ps):
		C={}
		for A in small_ps:
			if A*A>n:break
			while n%A==0:C[A]=C.get(A,0)+1;n//=A
		D=[n]if n>1 else[]
		while D:
			B=D.pop()
			if B==1:continue
			if IK(B):C[B]=C.get(B,0)+1
			else:E=IL(B);D.append(E);D.append(B//E)
		return C
	DE=256;DF=1<<20;IN=M._primes_upto(1024);IO=M._primes_upto(DE);FW=1
	for Af in IO:FW*=Af
	Ag=[]
	while D(Ag)<320:
		q=[y.randint(-4,4)for A in A(6)];AM=[y.randint(-6,6)for A in A(6)]
		if h(q)and h(AM)and M.is_ideal_primitive_oh(q,AM):
			Bo=FQ(q,AM,u_val=5)
			if Bo>=1<<25:Ag.append(Bo)
	FX=[]
	for B5 in A(0,D(Ag),32):FX.extend(FR(FW,Ag[B5:B5+32]))
	DG=0;FY=0;DH=0;FZ=0;DI=0;DJ=0;DK=1e9;DL=1e9
	for(Bo,(DM,_))in A0(Ag,FX):
		IP=log2(Bo);Bp=IM(DM,IN);IQ=C(floor(16.*log2(A))for A in Bp if DE<=A<=DF);IR=h(B>=2 for(A,B)in Bp.items()if DE<=A<=DF);IS=floor(ceil(IP)/8.);AR=(IS+1)/16.;DN=(log2(DM)if DM>1 else s)-IQ/16.;DO=[A for A in Bp if A>DF];Fa=DN<=AR+.25
		if not DO:
			if not IR:
				DG+=1;Fb=AR+.25-DN
				if Fb<DK:DK=Fb
				if not Fa:DI+=1
			else:FY+=1
		else:
			if D(DO)==1 and Bp[DO[0]]==1:DH+=1
			else:FZ+=1
			Fc=DN-(AR+.25)
			if Fc<DL:DL=Fc
			if Fa:DJ+=1
	IT=DR and DY and Bw==0 and B7<=.0012 and DW==0 and DX==0 and By==0 and Ct==0 and C7==0 and BD==0 and Cj==0 and Ck>=3000 and Bc<64 and Cs==0 and Bi==0 and A6==0 and Cy==0 and DA==0 and D5==0 and FA and D7==0 and B1>=20 and B2==B1+Bh and C0==0 and Eh and CG>=10000 and BF==0 and BG==0 and BH==0 and An<=4 and D_==0 and BI>=10000 and BJ==0 and EY<=5. and Cg<=5. and CL>=2000 and CM==0 and CN==0 and CO==0 and BL<64 and BM<40 and BN<64 and BO<63 and DD==0 and DG>=10 and DH>=100 and DI==0 and DJ==0;return AI(ok=IT,smat_cyclic_a345_ok=DR,zero_float_fp_enum=Q,strict_u64_i64_umulh_checked=Q,zero_exception_64bit_q38_proved=DY,cert_min_gsym_exact=Bq,cert_min_gsym_pts_le_5gsc=Fd,uncond_min_bk_star_bits=F(log2(a(Ah)),3),uncond_inv_max_bits=Br.bit_length(),uncond_r2_q12_max_bits=Bs.bit_length(),uncond_ck_max_bits=Bt.bit_length(),uncond_d2_max_bits=DV.bit_length(),isqrt_u40_lut7_errs=Bw,lut4_buckets=D(m),lut4_bucket_violations=DW,lut4_buckets_above_lut7=DX,lut4_max_overshoot_pct=F(Fi*1e2,4),isqrt_u40_lut7_max_over_pct=F(B7*1e2,4),staddh_16b_semantic_errs=By,b2_x4_prefix_staddh_errs=Ct,orbits_6ideal_checked=D(Aj),lattice_b2_mismatches=C7,lattice_b2_raw_hits=Dl,lattice_b2_jvor_hits=Dm,complete_root_to_leaf_orbits=D(BE),complete_root_to_leaf_leaves=CG,complete_root_to_leaf_nodes=Dz,complete_root_to_leaf_mismatches=BF,complete_root_to_leaf_apply_errs=BG,complete_root_to_leaf_div_errs=BH,complete_root_to_leaf_max_sa_cones=An,wheel_tree_leaves_checked=BI,wheel_tree_state_errs=D_,swar21_cur_errs=BJ,complete_scaled_nodes_per_leaf_obs=CH,complete_scaled_nodes_per_leaf_pred=CI,complete_scaled_max_rel_err_pct=EY,complete_scaled_fp_ir_obs=CJ,complete_scaled_fp_ir_pred=CK,complete_scaled_fp_ir_max_rel_err_pct=Cg,prod_exec_leaves=CL,prod_exec_mismatches=CM,prod_exec_apply_errs=CN,prod_exec_div_errs=CO,prod_exec_endpoint_clips=E0,prod_min_bk_star_bits=F(CP,2),prod_max_inv_b2_bits=BL,prod_max_r2_q12_bits=BM,prod_max_d2_bits=BN,prod_max_ck_bits=BO,prod_12lvl_analytic_ir_per_leaf=BK,prod_inv_bit_weighted_mean_ir=Gj,prod_max_ir=Gk,prod_256orb_strata=Gl,prod_256orb_draws_per_stratum=Gm,prod_256orb_count=EZ,prod_256orb_leaves_sampled=Gn,prod_256orb_min_ir=o(Ea),prod_256orb_max_ir=N(Ea),prod_256orb_wmean_ht_ir=F(Eb,3),prod_256orb_se_strat_ir=F(Go,3),prod_256orb_gauss_wmean_ht_ir=F(Ec,4),prod_256orb_gauss_se_strat_ir=F(Gp,4),prod_256orb_exact_wmean_ht_ir=F(Eb-Ec,4),prod_256orb_wmean_plus_3se_ir=Gq,prod_256orb_extrap_factor=F(Gr,4),prod_256orb_extrap_upper_bound_ir=Gs,prod_256orb_exact_rejection_ht=Q,prod_256orb_uniform_random_root_choice=Q,prod_256orb_pt_fallback_orbits=Gt[0],prod_256orb_run=Gu,prod_256orb_strata_ht=Gv,beta_ge1_census=AI(orbits_256=f['n'],ge1_256=f['fail'],max_log2_beta_256=F(f[CU],3),orbits_prod=f['n2'],ge1_prod=f['fail2'],max_log2_beta_prod=F(f[CT],3)),prod_256orb_avg_rej_tries=F(Gw/a(EZ),1),prod_budget_c_lat_leaf=M.C_LAT_LEAF,swar_tie_cases_checked=D(CB),swar_tie_canon_errs=BD,barrett_kta_18op_tested=Ck,barrett_kta_18op_errs=Cj,barrett_max_sp_bits=Bc,desc_ai_prefix_chain_prime=V,desc_ai_prefix_chain_errs=Cs,score_node_replay_errs=Bi,fabric_1hop_addr_errs=A6,b_tab_packing_errs=Cy,discrete_chord_bound_test_errs=DA,fabric_1hop_list_node_errs=D5,fabric_1hop_per_node_bytearray_zero_dict=Q,fabric_1hop_zero_frag_exact_ok=FA,score_nodes_sim=Hd,greedy_bound_subbands=FH,greedy_bound_nodes=Hf,greedy_node_bound_errs=D7,fabric_1hop_list_nodes_sim=Aa,logp_bands_1_16b=224,lat_8b_direct_ptr_page_cap=D0,emit_full_pages_flushed=B1,emit_tail_pages_flushed=Bh,emit_pages_streamed=B2,zero_hash_table_apply=Q,inc_c0_exact_errs=C0,swar_bounds_ok=Eh,max_a_prod_coords=Ef,max_b_prod_coords=Eg,srt_p24_genuine_norms_checked=D(Ae),srt_batch_mismatches=DD,e2e_factored_c6_norms_checked=D(Ag),e2e_factored_smooth_sqfree=DG,e2e_factored_smooth_p2=FY,e2e_factored_1lp=DH,e2e_factored_multi_lp=FZ,gate_0lp_fn=DI,gate_0lp_fp=DJ,gate_0lp_min_smooth_margin_b=F(DK,4),gate_0lp_min_1lp_gap_b=F(DL,2))