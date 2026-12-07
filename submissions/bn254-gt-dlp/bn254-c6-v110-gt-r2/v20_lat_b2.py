q=None
k=map
V=.0
t=tuple
Bs='emit9_step1'
DT='chord_enter'
DU='max_sa'
EM='div_err'
EL='t4_geom'
T='top_%d'
Bt='maxb'
Bu='maxb2'
Bw='lvs'
Bx='wheel_disp4'
By=bytearray
AO=list
B9=enumerate
AP=OverflowError
A7=dict
y=False
A0=zip
s=V
p=abs
n=int
j=min
h=any
g=t
a=float
J=True
O=1.
N=max
H=pow
F=round
E=q
D=len
C=sum
A=range
import math as P,random,struct as BB,stor_bound as I
FP_CL=[24,71,67,95,74,72,70,68,66,64,62,95]
PHI_F3=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2)
WHEEL_OPS=A7(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,emit8_epoch_flush=13,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2)
EMIT8_P_MIN=1<<41
EMIT8_P_MAX=1<<64
EMIT8_FLUSH_AMORT=.006
E8_LOG2_V_LO=88.2
_E8_G=[[A/I.G_SC for A in A]for A in I.G]
def AJ(n):
	if n<=0:return 0
	A=F(n**(O/3.))
	while(A+1)**3<=n:A+=1
	while A**3>n:A-=1
	return A
def AK():
	from fractions import Fraction as E
	def F(l,h,st=100):B=(h-l)/st;return C(3.*(l+(A+.5)*B)**2*(1.005-(l+(A+.5)*B))**3*B for A in A(st))
	Q=F(V,.855,2000);G=[.855*(A/64.)**(O/3.)for A in A(65)];H=[];J=[];K=10**9;L=(171*K)**3;R=64*200**3
	for B in A(64):M,N=G[B],G[B+1];H.append(((N**3-M**3)/.855**3,F(M,N)/Q));D=AJ(B*L//R);assert(D*200)**3*64<=B*L<((D+1)*200)**3*64;P=(E(201,200)-E(D,K))*I.B2;J.append(-(-P.numerator//P.denominator))
	return H,J
A1,_E8_R2=AK()
def AL(B,G):
	B=[AO(A)for A in B];M=[E]*6;O=[E]*6;D=[[s]*6 for A in A(6)];H=[s]*6;L=P.sumprod
	def Q(s0=0):
		for C in A(s0,6):
			I=B[C];E=[a(A)for A in I];P=D[C]
			for F in A(C):
				J=L(I,O[F])/H[F];P[F]=J;Q=M[F]
				for K in A(6):E[K]-=J*Q[K]
			M[C]=E;N=[L(A,E)for A in G];O[C]=N;H[C]=L(E,N)
	C=1;Q(0)
	while C<6:
		for I in A(C-1,-1,-1):
			K=F(D[C][I])
			if K:
				S,T=B[C],B[I];R,U=D[C],D[I]
				for J in A(6):S[J]-=K*T[J]
				R[I]-=K
				for J in A(I):R[J]-=K*U[J]
		if H[C]>=(.99-D[C][C-1]**2)*H[C-1]:C+=1
		else:B[C],B[C-1]=B[C-1],B[C];Q(C-1);C=N(C-1,1)
	return B,H
def AM(M):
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
def AN(M):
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
	B=pv;J=H(3,-1,B);F=[1]
	for K in A(5):F.append(F[-1]*rt%B)
	G=[C(M.ZK_NUM[D][A]*F[A]for A in A(6))*J%B for D in A(6)]
	if G[0]!=1:return E
	L=[[B,0,0,0,0,0]]+[[-G[C]%B]+[1 if A==C else 0 for A in A(1,6)]for C in A(1,6)];D,K=AL(L,_E8_G)
	if abs(AM(D))!=B or any(C(D[A]*G[A]for A in A(6))%B for D in D):return E
	N=[[C(B[A]*I.G[A][D]for A in A(6))for D in A(6)]for B in D];return AN([[C(N[B][A]*D[E][A]for A in A(6))for E in A(6)]for B in A(6)])
from operator import add as AS
def m_gs_ell_dp(Dm,r2l,K=24,G=512,cap=0):
	M=cap;L=r2l;I=N(L);E=G+1;a,b=Dm[0],Dm[1];c=G*b;d=P.isqrt;F=[d(4*A*I*a//c)+1 for A in A(E)]
	for S in A(1,6):
		if M and F[G]>M:return[M+1]*D(L)
		T=Dm[S+1]*G;U=4*K*K*Dm[S]*I;V=set()
		for W in A(K):
			B=[];O=0
			while J:
				X=2*K*O+W;C=X*X*T//U
				if C>G:break
				B.append(C);Y=2*K*(O+1)-W-1;Z=Y*Y*T//U
				if Z<=G:B.append(Z)
				O+=1
			B.sort();V.add(t(B))
		H=[0]*E
		for B in V:
			if not B:continue
			_lb=D(B)
			if _lb==1:C=B[0];H[C:]=k(N,H[C:],F[:E-C])
			elif _lb==2:
				R0,R1=B
				if R0<R1:H[R0:R1]=k(N,H[R0:R1],F[:R1-R0])
				H[R1:]=k(N,H[R1:],k(AS,F[R1-R0:E-R0],F[:E-R1]))
			else:
				Q=[0]*E
				for R in B:Q[R:]=k(AS,Q[R:],F[:E-R])
				H=AO(k(N,H,Q))
		F=H
	return[F[j(G,(A*G+I-1)//I)]for A in L]
_E8_FL_C={}
A2=[57335 if A<I.E8_INNER_SHELLS else 8183 for A in A(64)]
A3=64,120,248,504,1016,2040,4088,8184,16376
AT=[(A,C(P.ceil(B*a(I.N_SC)/(C-A+1))*4.+P.ceil(B*a(I.N_SC)/a(1<<38))*45.5+26. for((B,D),C)in A0(A1,A2)))for A in A3]
def e8_orbit_flush_ir(pv,rt):
	if not EMIT8_P_MIN<=pv<=EMIT8_P_MAX or rt is E:return E
	B=pv,rt;O=_E8_FL_C.get(B)
	if B in _E8_FL_C:return O
	D=2.**E8_LOG2_V_LO/pv
	if j(B/D+26./A for(A,B)in AT)>1.02:_E8_FL_C[B]=E;return E
	F=_cert_fiber_D(pv,rt)
	if F is E:_E8_FL_C[B]=E;return E
	P=[3*A for A in m_gs_ell_dp(F,_E8_R2,K=24,G=512,cap=28667)];A=E
	for C in A3:
		G=s;H=J
		for((Q,S),K,L)in A0(A1,P,A2):
			if K>L-C+1:H=y;break
			R=(L-C+1)//K;M=Q*a(I.N_SC);G+=ceil(M/R)*4.+ceil(M/a(1<<38))*45.5+26.
		if not H:continue
		N=G/D+26./C
		if A is E or N<A:A=N
	if A is not E and A>1.02:A=E
	_E8_FL_C[B]=A;return A
BC=408,380,355,271,271,271
BD=540,503,470,359,359,359
R=g(2*A+1 for A in BC)
S=g(2*A+1 for A in BD)
U=[1]
for L in R[:-1]:U.append(U[-1]*L)
WB_MR=[1]
for L in S[:-1]:WB_MR.append(WB_MR[-1]*L)
PROD_MA_MR=U[-1]*R[-1]
PROD_MB_MR=WB_MR[-1]*S[-1]
A_OFF_MR=C(BC[A]*U[A]for A in A(6))
B_OFF_MR=C(BD[A]*WB_MR[A]for A in A(6))
A4,A5,A6,A9,AA,AB=U
AC,AD,AF,AG,AH,AI=WB_MR
W=(1<<64)-1
def _mr_da(a):return a[0]*A4+a[1]*A5+a[2]*A6+a[3]*A9+a[4]*AA+a[5]*AB&W
def _mr_db5(b):return b[0]*AC+b[1]*AD+b[2]*AF+b[3]*AG+b[4]*AH+b[5]*AI<<5&W
def _mr_pack_a(a):return A_OFF_MR+a[0]*A4+a[1]*A5+a[2]*A6+a[3]*A9+a[4]*AA+a[5]*AB&W
def _mr_pack_b(b):return B_OFF_MR+b[0]*AC+b[1]*AD+b[2]*AF+b[3]*AG+b[4]*AH+b[5]*AI
HT_SEED_BASE=1
PT_ORB=[]
PT_OLD=[]
PT_OLD_HAND=31
HT_NEW=A7(PRICE_ROW=5,PRICE_CAND=23,PRICE_HAND=32,PT_EXTRA=.011,PT_ROWS=1.013,PT_CANDS=1.027)
def BH(v):A=HT_NEW;return C(A*B for(A,B)in A0([A['PRICE_ROW']-WHEEL_OPS[Bx],A['PRICE_CAND'],FP_CL[2]-9-PT_OLD_HAND+A['PRICE_HAND']]+FP_CL[3:],v))
def _st_f3(v):A,G,H,B,I,C,D,J,K,E,L,F=v;M=(A+2*H+2*B+C)%3;N=(A+2*G+2*B+I+2*C)%3;O=(A+2*G+2*H+B+2*I+2*C)%3;P=(D+2*K+2*E+F)%3;Q=(D+2*J+2*E+L+2*F)%3;R=(D+2*J+2*K+E+2*L+2*F)%3;return M+3*(N+3*(O+3*(P+3*(Q+3*R))))
def _add_st_f3(s1,s2):A=s2;B=s1;C=B%3;B//=3;D=A%3;A//=3;E=B%3;B//=3;F=A%3;A//=3;G=B%3;B//=3;H=A%3;A//=3;I=B%3;B//=3;J=A%3;A//=3;K=B%3;B//=3;L=A%3;A//=3;return(C+D)%3+3*((E+F)%3+3*((G+H)%3+3*((I+J)%3+3*((K+L)%3+3*((B+A)%3)))))
def _bad_st_f3(st):A=st;B=A%3;A//=3;C=A%3;A//=3;D=A%3;A//=3;E=A%3;A//=3;F=A%3;G=A//3;return B==0 and E==0 or C==0 and F==0 or D==0 and G==0
def _bad_f3(v):A,G,H,B,I,C,D,J,K,E,L,F=v;return(A+2*H+2*B+C)%3==0 and(D+2*K+2*E+F)%3==0 or(A+2*G+2*B+I+2*C)%3==0 and(D+2*J+2*E+L+2*F)%3==0 or(A+2*G+2*H+B+2*I+2*C)%3==0 and(D+2*J+2*K+E+2*L+2*F)%3==0
def wheel_prices_from_kernels(path):B=count_kernel_segments(path);return{A:B.get(A,-1)for A in WHEEL_OPS}
def BE(v,o=0):return C(FP_CL[A+o]*B for(A,B)in B9(v))
from fractions import Fraction as z
from math import sqrt,ceil,floor,log2
import model_bn254_v6 as M,descent_bn254_v6 as DESC
K=(1<<64)-1
DV=-(1<<63)
DW=(1<<63)-1
A8=1<<32
AR=1<<38
def G(x):
	if x<0 or x>K:raise AP(f"u64 overflow: {x}")
	return x
def Q(x):
	if x<DV or x>DW:raise AP(f"i64 overflow: {x}")
	return x
def count_kernel_segments(path):
	import re;G=re.compile('^\\s+[a-z][a-z0-9.]*\\b');C={};A=E
	for F in I.ko(path):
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
def Ak(a,b):G(a);G(b);return a*b>>64
AU=[0]*512+[ceil(sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
def Fg(r2):
	A=r2
	if A<1 or A>=1<<40:raise AP(f"u40 range error: {A}")
	C=64-A.bit_length();B=C&~1;D=A<<B>>53;return G(AU[D]>>(B>>1))
def DX():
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
f=A7(n=0,fail=0,maxb=-999.,n2=0,fail2=0,maxb2=-999.)
AE=[0]*((64<<11)+1)
for(AV,d,X)in DX():AE[AV]=P.isqrt(X+1<<52)+1
def Al(r2):
	if r2<1 or r2>=(1<<40)+1:raise AP(f"u40 range error: {r2}")
	A=r2-1;B=64-A.bit_length();C=A<<(B&63)&K;return AE[B<<11|C>>53]
def An(mem,off,w_lp):mem[off]=mem[off]+(w_lp&65535)&65535
B=P.sumprod
def _mv6(Mat,v):A=Mat;return B(A[0],v),B(A[1],v),B(A[2],v),B(A[3],v),B(A[4],v),B(A[5],v)
def AQ(G,v):return B(v,(B(G[0],v),B(G[1],v),B(G[2],v),B(G[3],v),B(G[4],v),B(G[5],v)))
def _eval_poly(cs,s,p):
	A=0
	for B in reversed(cs):A=(A*s+B)%p
	return A
def DY(v,s,p):
	J=H(3,-1,p);D=s*s%p;E=D*s%p;F=E*s%p;K=F*s%p;C=0;L=M.ZK_NUM
	for G in A(6):
		I=v[G]
		if I:B=L[G];N=(B[0]+B[1]*s+B[2]*D+B[3]*E+B[4]*F+B[5]*K)%p;C=(C+I*N)%p
	return C*J%p
def _sqrt_mod(n,p):
	n%=p
	if n==0:return 0
	if H(n,(p-1)//2,p)!=1:return-1
	if p%4==3:A=H(n,(p+1)//4,p);return j(A,p-A)
	B,J=p-1,0
	while B&1==0:B>>=1;J+=1
	E=2
	while H(E,(p-1)//2,p)!=p-1:E+=1
	K,F,C,A=J,H(E,B,p),H(n,B,p),H(n,(B+1)//2,p)
	while C!=1:
		D,G=C,0
		while D!=1:D=D*D%p;G+=1
		I=H(F,1<<K-G-1,p);K=G;F=I*I%p;C=C*F%p;A=A*I%p
	return j(A,p-A)
def Y(p):
	def N(a,b):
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
	def O(b,e,m):
		if D(m)==7 and m==K:
			A=M._ppow_h(b,e,p)
			while A and A[-1]==0:A.pop()
			return A
		B=[1]
		while e:
			if e&1:B=I(N(B,b),m)
			b=I(N(b,b),m);e>>=1
		return B
	def P(a,b):
		while b:a,b=b,I(a,b)
		if a:A=H(a[-1],-1,p);a=[B*A%p for B in a]
		return a
	K=[A%p for A in M.H_COEFFS];C=O([0,1],p,K)
	if D(C)<2:C+=[0]*(2-D(C))
	C[1]=(C[1]-1)%p
	while C and C[-1]==0:C.pop()
	Q=P(K,C)
	if D(Q)<4:return[]
	U=random.Random(p);G=[Q];F=[]
	while G:
		B=G.pop()
		if D(B)==2:F.append(-B[0]*H(B[1],-1,p)%p)
		elif D(B)==3:R=H(2*B[2],-1,p);S=_sqrt_mod((B[1]*B[1]-4*B[2]*B[0])%p,p);F.append((-B[1]+S)*R%p);F.append((-B[1]-S)*R%p)
		else:
			while J:
				V=U.randrange(p);E=O([V,1],(p-1)//2,B)
				if E:E[0]=(E[0]-1)%p
				while E and E[-1]==0:E.pop()
				L=P(B,E)
				if 1<D(L)<D(B):G.append(L);G.append(T(B,L));break
	F.sort();return F
def _find_root_h(p):A=Y(p);return A[0]if A else E
DZ=20,10,0,50,40,30
Z=512,512,512,512,512,512
Fh=512,512,512,0,512,512
b=51,30,20,10,0,41
c=1024,1024,512,512,512,512
EK=0,5,1,2,3,4
e=C(2*Z[A]<<DZ[A]for A in A(6))
i=C(2*c[A]<<b[A]for A in A(6))
def Fi(v,sh,bi):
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
def Fj(G_sym,G_SC):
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
						R=AQ(G,F);K[0]+=1
						if R<J[0]:J[0]=R
				else:L(B-1,Q)
	L(5,z(M));return J[0],K[0]
o=32
HT_K=8
def AW(s_idx):
	C=s_idx;A=M.OP['p_lat'];D=M.OP['lx2'];F=A+(D-A)*C/o;G=A+(D-A)*(C+1)/o;E=n(2.**F)|1;B=n(2.**G)
	if B&1==0:B-=1
	return E,(B-E)//2+1
def ht_stream(hb):
	K,B,B,B,B,L=M.build_exact_int_geom(M.load_data()[EL]);N=n(F(1764*389.**2*L));C=[];D=[]
	for E in A(o):
		O,G=AW(E);H=0;I=[]
		for P in A(HT_K):Q,J,R,S,T,U,B=ht_orbit(hb,E,P,O,G,K);H+=Q;I.append((J,R));D.append((J,[A[:]for A in S],T,U,N))
		C.append((G,H,I))
	return C,D
def ht_orbit(hb,s_idx,kd,L_i,M_s,G_sym):
	F=random.Random(hb<<20|s_idx<<8|kd);O=0
	while J:
		O+=1;B=L_i+2*M.rand_below(F.getrandbits,M_s)
		if B&7 not in(1,3)or not M._isp(B):continue
		G=M._ppow_h([0,1,0,0,0,0],B,B);G[1]=(G[1]-1)%B;P=M.H_COEFFS if not h(G)else M._pgcd(G,M.H_COEFFS,B)
		if D(P)<=1:continue
		Q=M._roots_mod(P,B)
		if not Q:continue
		I=[];f=M.U_BN254%B
		for R in Q:
			X=_eval_poly(M.W_COEFFS,R,B);S=-((M.U_BN254+1)%B*X+2)%B
			if S!=0:
				E=_sqrt_mod(H(S,-1,B),B)
				if E>0:I.append((R,E))
		if I:Y=D(I)//3;T,E=F.choice(I);Z=E if F.randrange(2)==0 else B-E;break
	a=H(3,-1,B);K=[1]
	for b in A(5):K.append(K[-1]*T%B)
	U=[C(M.ZK_NUM[D][A]*K[A]for A in A(6))*a%B for D in A(6)];V=U+[-Z*A%B for A in U];c=H(V[0],-1,B);L=[[B if A==0 else 0 for A in A(12)]]
	for W in A(1,12):
		N=-V[W]*c%B
		if N>B//2:N-=B
		L.append([N if A==0 else 1 if A==W else 0 for A in A(12)])
	b,d,e=DESC.bareiss_lll_12d(L,G_sym,1764,1000,y,5,16,((3,8),(1,2),(5,8),(3,4),(7,8),(24,25)),J,64);ht_orbit._last_rt=T;return O,B,Y,L,d,e,F
def Da(q,c,AQ,DM=V,k_live=q):
	AX='emit9_last';A4=o;D=k_live or HT_K;BI=A4*D;AY=[];AZ=0;l=[];A5=[];Aa=0;del PT_ORB[:];del PT_OLD[:];import pt_verify as BJ;Ab=[0];Ac=HT_SEED_BASE;L=P.sumprod
	for Ad in A(A4):
		BK,R=AW(Ad);S=0;T=[];Ae=[]
		for BL in A(D):
			Af,m,Ag,n,B,A6,Ah=ht_orbit(Ac,Ad,BL,BK,R,q);S+=Af;Aa+=Af;PT_ORB.append((m,[A[:]for A in n],B,A6,c));Z=[2.**(log2(AQ[12-A]/AQ[12])+.5*(log2(B[A])-A*log2(c)))for A in A(1,12)];BM,Bw=Z[0],C(Z[1:]);BN=[[(A6[C][A]<<32)//B[A+1]if C>A else 0 for A in A(12)]for C in A(12)];BO=[j(K,(B[A+1]<<64)//(B[A]*c))for A in A(12)];Ai=N(log2(B[A+1])-log2(B[A])-log2(c)for A in A(12));f['n']+=1;f['fail']+=Ai>=0;f[Bt]=N(f[Bt],Ai);BP=[((B[A]*c<<38)+B[A+1]-1)//B[A+1]for A in A(12)];A7=[0]*12
			for G in A(11,-1,-1):BQ=P.isqrt((B[G]*c+B[G+1]-1)//B[G+1])+1;A7[G]=BQ+C((A7[A]+1)//2 for A in A(G+1,12))
			Aj=[C(A7[A]for A in A(B+1,12))+1 for B in A(12)];BR=[B[A+1]/B[A]for A in A(12)];BS=sqrt(a(c));BT=[O/sqrt(BR[A])for A in A(12)];Ak=[[BN[A][B]for A in A(B+1,12)]for B in A(12)];By=[[n[A][B]for A in A(1,12)]for B in A(12)];A9=b=0;e=r=u=v=w=AA=s;BU=Ah.gauss;BV=Ah.random;BW=O/a(A8);Bz=n[0];Al=[((A[0]+2*A[2]+2*A[3]+A[5])%3,(A[0]+2*A[1]+2*A[3]+A[4]+2*A[5])%3,(A[0]+2*A[1]+2*A[2]+A[3]+2*A[4]+2*A[5])%3,(A[6]+2*A[8]+2*A[9]+A[11])%3,(A[6]+2*A[7]+2*A[9]+A[10]+2*A[11])%3,(A[6]+2*A[7]+2*A[8]+A[9]+2*A[10]+2*A[11])%3)for A in n];Am,An,Ao,Ap,Aq,Ar=Al[0];BX=t(t(Al[A][B]for A in A(1,12))for B in A(6));BY,BZ,Ba,Bb,Bc,Bd=BX;Be=BP[0];As=Aj[0];Bf=Ak[0];Q=WHEEL_OPS;AB=e8_orbit_flush_ir(m,ht_orbit._last_rt);d=AB is not E;U=s if d else .008;AC=1.251 if d else 1.272;AD=a(Q[DT]);At=a(Q['emit8_step1'if d else Bs]);g=a(Q['emit8_last'if d else AX]);Au=a(Q[Bs]);Av=a(Q[AX]);V=a(Q[Bx]);Bg=a(Q['wheel_skip1_stub']);Bh=a(Q['wheel_skip2_stub']);Bi=P.isqrt((B[0]*c+B[1]-1)//B[1])+1;W=s if 2*Bi+3<=128 else 2.;Bj=[Ak[A][::-1]for A in A(12)];Aw=A(11,0,-1);Bk=O/11.;Bl=P.isqrt
			while b<160:
				AE=[BU(s,O)for A in Aw];Bm=BS*BV()**Bk/sqrt(L(AE,AE));x=[];AF=AR;Ax=J
				for G in Aw:
					Ay=-L(Bj[G],x)if x else 0;Az=F(Ay*BW+AE[G-1]*Bm*BT[G]);x.append(Az);A_=p((Az<<32)-Ay);B0=Aj[G]
					if A_>B0:
						B1=A_-B0>>13;B2=B1*B1*BO[G]>>64
						if B2>AF:Ax=y;break
						AF-=B2
				if not Ax:continue
				X=x[::-1];B3=-L(Bf,X);Bn=(AF*Be>>64)+1;B4=Bl(Bn<<52)+1;AG=B3-As-B4+A8-1>>32;B5=B3+As+B4>>32
				if AG>B5:continue
				AH=L(X,BY)%3;AI=L(X,BZ)%3;AJ=L(X,Ba)%3;AK=L(X,Bb)%3;AL=L(X,Bc)%3;AM=L(X,Bd)%3;z=(AH==0 and AK==0 or AI==0 and AL==0 or AJ==0 and AM==0)|((AH+Am)%3==0 and(AK+Ap)%3==0 or(AI+An)%3==0 and(AL+Aq)%3==0 or(AJ+Ao)%3==0 and(AM+Ar)%3==0)<<1|((AH+2*Am)%3==0 and(AK+2*Ap)%3==0 or(AI+2*An)%3==0 and(AL+2*Aq)%3==0 or(AJ+2*Ao)%3==0 and(AM+2*Ar)%3==0)<<2;H=B5-AG+1;A9+=1;b+=H
				if z==7:e+=AD+V+W
				elif z==0:h=(H+127)//128;e+=AD+V+W+(h-1)*(V+W+2e1);r+=(H-1)*(At+U)+(g+U);w+=(H-1)*(Au+.008)+(Av+.008);u+=H*(g+U)-1+(H-1)//9;v+=H*AC;AA+=H*1.272
				else:
					e+=AD+V+W;i=(z|z<<3)>>AG%3&7;AN=i in(3,5,6);Bo,Bp=divmod(H,3);M=Bo*(1 if AN else 2)+C(1 for A in A(Bp)if not i>>A&1);h=(H+127)//128;Y=s
					if M>=1:
						if i&1==0:Y=s
						elif i&2==0:Y=Bg
						else:Y=Bh
					r+=Y+(h-1)*(V+W+Y+2e1);w+=Y+(h-1)*(V+W+Y+2e1);u+=(h-1)*(V+W+2e1)
					if M>=1:r+=(M-1)*(At+U)+(g+U);w+=(M-1)*(Au+.008)+(Av+.008);u+=M*(g+U)+(-1+(M-1)//(3 if AN else 6)if i&1==0 else 2*((M-1)//(3 if AN else 6)));v+=M*AC;AA+=M*1.272
			AZ+=b;A1=BE(Z)+BM*(e/A9);PT_OLD.append(A1+(w+AA)/b)
			if BJ.pt_cert(B,A6,c)[0]:B6=[Z[0]*HT_NEW['PT_ROWS'],Z[1]*HT_NEW['PT_CANDS']]+Z[2:];A1=BH(B6)+B6[0]*(e/A9)+HT_NEW['PT_EXTRA']*(g+1.+U+AC);B7=(u+v)/b+(AB if d else s)
			else:Ab[0]+=1;B7=(r+v)/b+(AB if d else s)
			B8=A1+B7;AY.append(F(B8,2));T.append((m,Ag,B8));Ae.append((m,Ag,A1))
		l.append((R,S,T));A5.append((R,S,Ae))
	B9=k=BA=s
	for((R,S,T),(_,_,AO))in A0(l,A5):I=R*(D-O)/(S-O);B9+=I*C(B*C/A for(A,B,C)in T)/D;BA+=I*C(B*C/A for(A,B,C)in AO)/D;k+=I*C(B/A for(A,B,C)in T)/D
	A2=B9/k;AP=BA/k;BB=BC=s
	for((R,S,T),(_,_,AO))in A0(l,A5):I=R*(D-O)/(S-O);BD=[B/A*(C-A2)for(A,B,C)in T];AS=C(BD)/D;Bq=C((A-AS)**2 for A in BD)/(D-1);A3=I*I/a(D-2);BB+=(I*I+A3)*(Bq/D)+A3*(AS*AS);BF=[B/A*(C-AP)for(A,B,C)in AO];AT=C(BF)/D;Br=C((A-AT)**2 for A in BF)/(D-1);BC+=(I*I+A3)*(Br/D)+A3*(AT*AT)
	AU=sqrt(BB)/k;BG=sqrt(BC)/k;Bu=F(A2+3.*AU,3);AV=O+N(.03,DM/1e2);Bv=F(A2+(AV-O)*(AP+3.*BG)+AV*3.*AU,3);return A4,D,BI,AZ,AY,A2,AU,AP,BG,Bu,AV,Bv,Ab,Ac,l,Aa,A5
def verify_ht_256orb(k_live=q):G=M.load_data()[EL];H,B,B,B,B,I=M.build_exact_int_geom(G);K=n(F(1764*389.**2*I));L=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];Q,R,S,T,C,D,U,E,W,X,Y,Z,a,b,c,d,e_=Da(H,K,L,V,k_live=k_live);return A7(ok=J,prod_256orb_strata=Q,prod_256orb_draws_per_stratum=R,prod_256orb_count=S,prod_256orb_leaves_sampled=T,prod_256orb_min_ir=j(C),prod_256orb_max_ir=N(C),prod_256orb_wmean_ht_ir=F(D,3),prod_256orb_se_strat_ir=F(U,3),prod_256orb_gauss_wmean_ht_ir=F(E,4),prod_256orb_gauss_se_strat_ir=F(W,4),prod_256orb_exact_wmean_ht_ir=F(D-E,4),prod_256orb_wmean_plus_3se_ir=X,prod_256orb_extrap_factor=F(Y,4),prod_256orb_extrap_upper_bound_ir=Z,prod_256orb_exact_rejection_ht=J,prod_256orb_uniform_random_root_choice=J,prod_256orb_pt_fallback_orbits=a[0],prod_256orb_run=b,prod_256orb_strata_ht=c,prod_256orb_strata_gauss=e_)
def verify_v20_lat_b2_and_srt(seed=20261121):
	BA=M.load_data()[EL];l,DS,Db,R,c,AS=M.build_exact_int_geom(BA);Dc=R[3]==[0,0,0,0,-1,0]and R[4]==[0,0,0,0,0,-1]and R[5]==[0,0,0,1,0,0];Bv,Fk=Fj(l,AS);Fl=1000*Bv;Am=z(Fl)*z(13,20)**11;Dd=n(F(1764*595.**2*AS));Bz=n((z(AR*Dd)/Am).__ceil__());B_=(AR*Bz>>64)+1;Fm=P.isqrt(n((z(Dd)/Am).__ceil__()))+1;De=n((z(3,2)**11*Fm).__ceil__());C1=11*((1<<31)+1)*De;Df=Al(B_);Fn=C1+11*De+1+Df+A8>>32;C2=Df+A8>>13;Dg=C2*C2;o=sorted(DX(),key=lambda e:e[1]);Fo=all(AE[o[A][0]]<=AE[o[A+1][0]]for A in A(D(o)-1))and all(o[A][2]+1==o[A+1][1]for A in A(D(o)-1))and o[0][1]==0 and o[-1][2]==(1<<40)-1;Dh=C(1 for(A,C,B)in o if AE[A]*AE[A]<=B+1<<52);Di=C(1 for(A,B,C)in o if AE[A]>Fg(B+1));Fp=N(AE[A]/(sqrt(B+O)*67108864.)-O for(A,B,C)in o);Dj=Bv==l[0][0]==753729 and Fo and Am>32*AS and Bz<=K and B_<1<<40 and C1<1<<63 and Fn<1<<22 and C2<1<<32 and Dg<=K;C3=random.Random(seed^20903);C4=0;BF=s
	for Dk in AO(A(1,2049))+[(1<<A)-1 for A in A(8,41)]+[1<<A for A in A(8,40)]+[1+M.rand_below(C3.getrandbits,(1<<40)-1)for A in A(19000)]:
		Dl=Al(Dk);C5=sqrt(Dk)*(1<<26)
		if Dl<=C5:C4+=1
		Dm=(Dl-C5)/C5
		if Dm>BF:BF=Dm
	C6=0;Dn=[0]*256;C7=[0]*256
	for Do in A(4096):
		Ao=C3.randrange(256);Dp=65535 if Do<16 else 32768 if Do<32 else C3.randrange(65536);An(Dn,Ao,Dp);C8=C7[Ao];C8=C8+(Dp&65535)&65535;C7[Ao]=C8
		if Dn[Ao]!=C7[Ao]:C6+=1
	Ap=[];W=101
	while D(Ap)<6:
		if M._isp(W)and W not in(2,3,19):
			Dq=[A for A in A(W)if _eval_poly(M.H_COEFFS,A,W)==0]
			if D(Dq)>=3:
				Dr=set();BG=H(3,-1,W)
				for A9 in Dq:
					if A9 in Dr:continue
					AH=_eval_poly(M.SIGMA_NUM,A9,W)*BG%W;AT=_eval_poly(M.SIGMA_NUM,AH,W)*BG%W
					if D({A9,AH,AT})!=3:continue
					Dr.update((A9,AH,AT));C9=_eval_poly(M.W_COEFFS,A9,W);assert _eval_poly(M.W_COEFFS,AH,W)==C9 and _eval_poly(M.W_COEFFS,AT,W)==C9;Ds=-((M.U_BN254+1)%W*C9+2)%W
					if Ds==0:continue
					Aq=_sqrt_mod(H(Ds,-1,W),W)
					if Aq>0:
						Ap.append((W,(A9,AH,AT),Aq))
						if D(Ap)==6:break
		W+=2
	def Dt(a,b,Wa,Wb):
		for B in A(6):
			C=Wa*AQ(DS[B],a)+Wb*AQ(DS[B],b)
			if C<0:return y
			if C==0:
				D,E=_mv6(Db[B],a),_mv6(Db[B],b)
				if _canon_cone_ref(D,E,R,c)<_canon_cone_ref(a,b,R,c):return y
		return J
	def Fq(a,b):
		D=_canon_cone_ref(a,b,R,c);A=0
		for(B,C)in((a,b),(_mv6(R,a),_mv6(R,b)),(_mv6(c,a),_mv6(c,b))):
			if _canon_cone_ref(B,C,R,c)==D:
				if B in(a,g(-A for A in a))and C in(b,g(-A for A in b)):A+=1
		return A
	CA,CB=1,1;AU=18*AS;CC=[]
	for Fr in A(-2,3):
		for Fs in A(-2,3):
			for Ft in A(-2,3):
				for Fu in A(-2,3):
					for Fv in A(-2,3):
						for Fw in A(-3,4):
							CD=Fw,Fv,Fu,Ft,Fs,Fr
							if not h(CD):continue
							Du=AQ(l,CD)
							if Du<=AU:CC.append((CD,Du))
	CE={};Dv={}
	for(Fx,Fy)in CC:
		for(Fz,F_)in CC:
			if Fy+F_>AU:continue
			w,x=_canon_cone_ref(Fx,Fz,R,c)
			if(w,x)not in CE:
				BH=Fq(w,x);CE[w,x]=BH
				if Dt(w,x,CA,CB):Dv[w,x]=BH
	CF=0;Dw=0;Dx=0
	for(d,(A9,AH,AT),Aq)in Ap:
		Dy={};Dz={}
		for((w,x),BH)in CE.items():
			AV=0
			for D_ in(A9,AH,AT):
				q=DY(w,D_,d);AW=Aq*DY(x,D_,d)%d
				if q==AW:AV+=1
				if q==(d-AW)%d:AV+=1
			if BH==3:AV//=3
			if AV:
				Dy[w,x]=AV
				if(w,x)in Dv:Dz[w,x]=AV
		BG=H(3,-1,d);CG=[1]
		for _ in A(5):CG.append(CG[-1]*A9%d)
		E0=[C(M.ZK_NUM[B][A]*CG[A]for A in A(6))*BG%d for B in A(6)];E1=E0+[-Aq*A%d for A in E0];G0=H(E1[0],-1,d);AI=[[d if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AJ=-E1[U]*G0%d
			if AJ>d//2:AJ-=d
			AI.append([AJ if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC.bareiss_lll_12d(AI,l,CA,CB,y,9,10);G1=[[C(AI[B][C]*l[C][E]*AI[D][E]for C in A(6)for E in A(6))+C(AI[B][6+C]*l[C][E]*AI[D][6+E]for C in A(6)for E in A(6))for D in A(12)]for B in A(12)];r=[1]+[0]*12;BI=[[0]*12 for A in A(12)]
		for U in A(12):
			for Z in A(U+1):
				AA=G1[U][Z]
				for B in A(Z):AA=(r[B+1]*AA-BI[U][B]*BI[Z][B])//r[B]
				if Z<U:BI[U][Z]=AA
				else:r[U+1]=AA
		G2=[[Q((BI[B][A]<<32)//r[A+1])if B>A else 0 for A in A(12)]for B in A(12)];G3=[G(j(K,(r[A+1]<<64)//(r[A]*AU)))for A in A(12)];G4=[G(((r[A]*AU<<38)+r[A+1]-1)//r[A+1])for A in A(12)];CH=[0]*12
		for B in A(11,-1,-1):Ar=P.isqrt((r[B]*AU+r[B+1]-1)//r[B+1])+1;CH[B]=Ar+C((CH[A]+1)//2 for A in A(B+1,12))
		G5=[C(CH[A]for A in A(B+1,12))+1 for B in A(12)];BJ={};BK={};E2=[0]*12
		def E3(k,rem,az,cur):
			H=rem;B=0
			for K in A(k+1,12):B=Q(B-Q(G2[K][k]*E2[K]))
			T=G(Ak(H,G4[k])+1);L=Al(T);F=G5[k];U=(1 if k==0 else 0)if az else Q(B-F-L+A8-1)>>32;V=Q(B+F+L)>>32;M=AI[k];W=G3[k]
			for C in A(U,V+1):
				if k==0:
					N=[cur[A]+C*M[A]for A in A(12)];I,J=g(N[:6]),g(N[6:])
					if h(I)and h(J)and AQ(l,I)+AQ(l,J)<=AU:
						D,E=_canon_cone_ref(I,J,R,c);BJ[D,E]=BJ.get((D,E),0)+1
						if Dt(D,E,CA,CB):BK[D,E]=BK.get((D,E),0)+1
				else:
					O=G(p(Q((C<<32)-B)));X=O-F if O>F else 0;P=X>>13;S=Ak(G(P*P),W)
					if S<=H:E2[k]=C;E3(k-1,H-S,az and C==0,[cur[A]+C*M[A]for A in A(12)])
		E3(11,AR,J,[0]*12)
		if BJ!=Dy or BK!=Dz:CF+=1
		Dw+=C(BJ.values());Dx+=C(BK.values())
	def E4(tb):
		A=1
		for B in EK:
			if tb[B]!=0:A=1 if tb[B]>0 else-1;break
		return g(A*B for B in tb)
	def G6(a,b):
		G,L=_mv6(R,a),_mv6(c,a);C=a[3]-a[4]+a[5];H=(1,)if C>0 else(-1,)if C<0 else(1,-1)
		if G==a:M=N(((A*C,A*a[3],A*a[3],A*a[4],A*a[5],A*a[0],A*a[1],A*a[2]),g(A*B for B in a))for A in H)[1];O=N(E4(A)for A in(b,_mv6(R,b),_mv6(c,b)));return 3,M,O
		F=E;D=0;I=E
		for(P,B)in((0,a),(1,G),(2,L)):
			for J in H:
				A=B if J==1 else(-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]);K=J*C,A[3],A[3],A[4],A[5],A[0],A[1],A[2]
				if F is E or K>F:F=K;D=P;I=A
		Q=b if D==0 else _mv6(R,b)if D==1 else _mv6(c,b);return D,I,E4(Q)
	E5={}
	def CI(base,B0,l0,h0,T12_chk=E,verify_ref=J,p_div=E,s0_div=E,rho_div=E):
		i=rho_div;j=s0_div;D=B0;k=verify_ref;B=p_div
		if l0>h0:return A7(lvs=0,fast=0,bnd=0,segs=0,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=0)
		F=h0-l0+1
		if not k and B is E:return A7(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=1)
		J=[base[A]+l0*D[A]for A in A(12)];L=_mr_pack_a(J[:6])&K;G=_mr_pack_b(J[6:])<<5&K;A3=_mr_da(D[:6]);A4=_mr_db5(D[6:]);l=N=m=0;n=E
		if B is not E:
			o=B,j,i;I=E5.get(o)
			if I is E:
				A5=H(3,-1,B);Q=[1]
				for AQ in A(5):Q.append(Q[-1]*j%B)
				p=[C(M.ZK_NUM[D][A]*Q[A]for A in A(6))*A5%B for D in A(6)];I=p+[-i*A%B for A in p];E5[o]=I
			n=1;S=P.sumprod(J,I)%B;A6=P.sumprod(D,I)%B
		A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AI,AJ=D;T,U,V,W,X,Y,Z,a,b,d,e,f=J;q,r,s,t,u,v=BC;w,x,y,z,A0,A1=BD
		for AR in A(F):
			if n is not E:
				if S!=0:m+=1
				S=(S+A6)%B
			if-q<=T<=q and-r<=U<=r and-s<=V<=s and-t<=W<=t and-u<=X<=u and-v<=Y<=v and-w<=Z<=w and-x<=a<=x and-y<=b<=y and-z<=d<=z and-A0<=e<=A0 and-A1<=f<=A1:
				g=T,U,V,W,X,Y;h=Z,a,b,d,e,f;AK=_mr_pack_a(g);O=_mr_pack_b(h)
				if L!=AK or G&31!=0 or G>>5!=O or L>=PROD_MA_MR or O>=PROD_MB_MR or O>=1<<59:N+=1
				if k:
					A2,AL,AM=G6(g,h);AN=(A2<<64|G)>>5&K
					if AN!=A2<<59|O:N+=1
					AO,AP=_canon_cone_ref(g,h,R,c)
					if AL!=AO or AM!=AP:l+=1
			else:N+=1
			T+=A8;U+=A9;V+=AA;W+=AB;X+=AC;Y+=AD;Z+=AE;a+=AF;b+=AG;d+=AH;e+=AI;f+=AJ;L=L+A3&K;G=G+A4&K
		return A7(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=l,ae=N,div_err=m,max_sa=1)
	CJ=[((1,0,0,0,0,0),(0,1,0,0,0,0)),((5,0,0,0,0,0),(1,2,-3,4,-1,2)),((-7,0,0,0,0,0),(0,0,1,-2,3,-4)),((1,1,1,0,0,0),(0,1,-1,2,0,-1))]
	for(CK,G7)in[((0,1,0,0,0,0),(0,1,0,0,0,0)),((0,0,0,1,0,0),(1,-2,3,0,1,-1)),((1,0,1,0,1,0),(0,0,1,0,0,-2))]:G8=_mv6(R,CK);G9=_mv6(c,CK);CL=g(CK[A]+G8[A]+G9[A]for A in A(6));assert _mv6(R,CL)==CL;CJ.append((CL,G7))
	BL=0
	for(As,E6)in CJ:
		E7=set();CM,CN=As,E6
		for _ in A(3):
			for GA in(1,-1):
				for GB in(1,-1):E7.add(_canon_cone_ref(g(GA*A for A in CM),g(GB*A for A in CN),R,c))
			CM,CN=_mv6(R,CM),_mv6(R,CN)
		if D(E7)!=1:BL+=1
		if As[3]==0 and As[4]==0 and As[5]==0:
			E8=CI(AO(As)+AO(E6),[1,0,0,0,0,0,0,1,0,0,0,0],0,4,verify_ref=J)
			if E8['mm']or E8['ae']:BL+=1
	A1=random.Random(seed);AC=n(F(1764*389.**2*AS));AX=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];GC=sqrt(1764.**6*1e3**6*M._det_mat(BA['GA'])**2)*AS**6;BM=49,51,53,55,57,59,61;CO=0;E9=0;BN=0;BO=0;BP=0;At=0;EA=0;BQ=0;BR=0;CP=[];CQ=[];CR=[];CS=[];CT=0;CU=0;CV=0;CW=0;EB=0;BS=[];CX=999.;BT=0;BU=0;BV=0;BW=0;C0=0
	for GD in BM:
		S=(1<<GD)+1
		while J:
			if M._isp(S):
				Au=_find_root_h(S)
				if Au is not E:
					GE=_eval_poly(M.W_COEFFS,Au,S);EC=-((M.U_BN254+1)%S*GE+2)%S
					if EC!=0:
						BX=_sqrt_mod(H(EC,-1,S),S)
						if BX>0:break
			S+=2
		GF=H(3,-1,S);CY=[1]
		for _ in A(5):CY.append(CY[-1]*Au%S)
		ED=[C(M.ZK_NUM[B][A]*CY[A]for A in A(6))*GF%S for B in A(6)];EE=ED+[-BX*A%S for A in ED];GG=H(EE[0],-1,S);A2=[[S if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AJ=-EE[U]*GG%S
			if AJ>S//2:AJ-=S
			A2.append([AJ if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC.bareiss_lll_12d(A2,l,1764,1000,y,3,4,(24,25));EF=[(_mv6(l,A[:6]),_mv6(l,A[6:]))for A in A2];GH=[[1764*P.sumprod(EF[B][0],A2[A][:6])+1000*P.sumprod(EF[B][1],A2[A][6:])for A in A(12)]for B in A(12)];I=[1]+[0]*12;Av=[[0]*12 for A in A(12)]
		for U in A(12):
			for Z in A(U+1):
				AA=GH[U][Z]
				for B in A(Z):AA=(I[B+1]*AA-Av[U][B]*Av[Z][B])//I[B]
				if Z<U:Av[U][Z]=AA
				else:I[U+1]=AA
		EG=j(I[A+1]/I[A]for A in A(12));CX=j(CX,log2(EG));assert EG>=a(Am)*.999999;AY=n((42e2*S*GC/AX[12])**(O/6.));CZ=[[Q((Av[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];EH=[G(j(K,(I[A+1]<<64)//(I[A]*AY)))for A in A(12)];GI=[G(((I[A]*AY<<38)+I[A+1]-1)//I[A+1])for A in A(12)];Ca=[0]*12
		for B in A(11,-1,-1):Ar=P.isqrt((I[B]*AY+I[B+1]-1)//I[B+1])+1;Ca[B]=Ar+C((Ca[A]+1)//2 for A in A(B+1,12))
		GJ=[C(Ca[A]for A in A(B+1,12))+1 for B in A(12)];BY=[0]*12;Cb=[0]*12;Aw=[0]*12;Ax=[0];Cc=[[CZ[A][B]for A in A(B+1,12)]for B in A(12)];Cd=(I[2]<<38)//(I[1]*AY);GK=2*Cd;EI=P.sumprod;GL=[(_mr_da(A[:6]),_mr_db5(A[6:]))for A in A2];GM=A_OFF_MR&K,B_OFF_MR<<5&K;AZ=[_st_f3(A2[A])for A in A(12)];BZ=[E]+[([A<<(3 if B==1 else 0)for A in A(729)],[C[A]<<(3 if B==1 else 0)for A in A(729)],[C[C[A]]<<(3 if B==1 else 0)for A in A(729)])for B in A(1,12)for C in[[_add_st_f3(A,AZ[B])for A in A(729)]]];GN=_add_st_f3(AZ[0],AZ[0]);GO=[BZ[1][1][A]|((1 if _bad_st_f3(A)else 0)|(2 if _bad_st_f3(_add_st_f3(A,AZ[0]))else 0)|(4 if _bad_st_f3(_add_st_f3(A,GN))else 0))for A in A(729)];GP=[B for B in GO for C in A(8)]+[0]*2360
		def Ce(k,rem,az,cur,c0_passed=E,st_cur=0,bmask_passed=E,c21=E):
			X=bmask_passed;Y=st_cur;Z=c0_passed;C=cur;M=rem;H=c21;nonlocal BN,BO,BP,At,C0,C0,BQ,BR;BY[k]+=1;G=-Cc[10][0]*Aw[11]if k==10 else-EI(Cc[k],Aw[k+1:])if k<11 else 0
			if G<DV or G>DW:raise AP(f"i64 ck overflow: {G}")
			if k==0 and Z is not E and Z!=G:C0+=1
			O=(M*GI[k]>>64)+1
			if O<1 or O>=1<<40:raise AP(f"u40 r2 overflow: {O}")
			a=Al(O);N=GJ[k];F=(1 if k==0 else 0)if az else G-N-a+A8-1>>32;I=G+N+a>>32
			if F>I:return
			D=A2[k];J=GL[k]
			if k==0:
				if H is not E:
					n=H[0]+F*J[0]&K;b=H[1]+F*J[1]&K;c=[C[A]+F*D[A]for A in A(12)]
					if n!=_mr_pack_a(c[:6])or b&31!=0 or b>>5!=_mr_pack_b(c[6:]):BR+=1
				if X is not E:
					d=I-F+1;BQ+=d;e=_st_f3(C);f=_add_st_f3(e,AZ[0]);o=_bad_st_f3(e),_bad_st_f3(f),_bad_st_f3(_add_st_f3(f,AZ[0]));q,r=divmod(d,3);s=F%3
					for Q in(0,1,2):
						g=q+(1 if(Q-s)%3<r else 0)
						if g and bool(X>>Q&1)!=o[Q]:y+=g
				L=CI(C,D,F,I,T12_chk=AY,verify_ref=Ax[0]<400,p_div=S,s0_div=Au,rho_div=BX);Ax[0]+=L[Bw];BN+=L['mm'];BO+=L['ae'];BP+=L[EM]
				if L[DU]>At:At=L[DU]
			elif k==1:
				R=I-F+1;t=(2*R*N*Cd>>32)+2+R*R;u=(F<<32)-G;h=p(u)>>13;v=h*h*EH[1]>>64;P=M+t-v;i=((2*F+1)*A8-2*G)*Cd>>32;j=-EI(Cc[0][1:],Aw[2:])-CZ[1][0]*F;T=BZ[1][F%3][Y]
				for B in A(F,I+1):
					T=GP[T];Cb[0]+=P<0
					if P>=0:Aw[1]=B;Ce(0,P,az and B==0,(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),j,0,T&7,(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					P-=i;i+=GK;j-=CZ[1][0]
			else:
				w=EH[k];U=BZ[k][F%3][Y]
				for B in A(F,I+1):
					V=(B<<32)-G;l=-V if V<0 else V;x=l-N if l>N else 0;m=x>>13;W=m*m*w>>64;Cb[k-1]+=W>M
					if W<=M:Aw[k]=B;Ce(k-1,M-W,az and B==0,C if B==0 else(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),E,U,E,H if B==0 else(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					U=BZ[k][1][U]
		Ce(11,AR,J,[0]*12,E,0,E,GM);CO+=Ax[0];E9+=C(BY);CP.append(F(C(BY)/N(1,Ax[0]),3));EJ=[2.**(log2(AX[12-A]/AX[12])+.5*(log2(I[A])-A*log2(AY)))for A in A(1,12)];CQ.append(F(C(EJ),3));CR.append(F(BE([A+B for(A,B)in A0(BY,Cb)])/N(1,Ax[0]),2));CS.append(F(BE(EJ),2));EN=[[Q((Av[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];GQ=[G(j(K,(I[A+1]<<64)//(I[A]*AC)))for A in A(12)];EO=N(log2(I[A+1])-log2(I[A])-log2(AC)for A in A(12));f['n2']+=1;f['fail2']+=EO>=0;f[Bu]=N(f[Bu],EO);EP=[G(((I[A]*AC<<38)+I[A+1]-1)//I[A+1])for A in A(12)]
		for GR in EP:BT=N(BT,GR.bit_length())
		Cf=[0]*12
		for B in A(11,-1,-1):Ar=P.isqrt((I[B]*AC+I[B+1]-1)//I[B+1])+1;Cf[B]=Ar+C((Cf[A]+1)//2 for A in A(B+1,12))
		Ba=[C(Cf[A]for A in A(B+1,12))+1 for B in A(12)];GS=[I[A+1]/I[A]for A in A(12)];GT=sqrt(a(AC));Cg=0;GU=0;GV=0;GW=0;GX=0;GY=0;GZ=0;Ga=0;EQ=0
		while Cg<300:
			ER=[A1.gauss(s,O)for A in A(11)];Gb=C(A*A for A in ER);Gc=GT*A1.random()**(O/11.)/sqrt(Gb);Ay=[0]*12;Ch=AR;ES=J
			for B in A(11,0,-1):
				Az=0
				for Z in A(B+1,12):Az=Q(Az-Q(EN[Z][B]*Ay[Z]))
				BW=N(BW,p(Az).bit_length());Ay[B]=n(F(Az/a(A8)+ER[B-1]*Gc/sqrt(GS[B])));ET=G(p(Q((Ay[B]<<32)-Az)));Gd=ET-Ba[B]if ET>Ba[B]else 0;EU=Gd>>13;EV=G(EU*EU);BV=N(BV,EV.bit_length());EW=Ak(EV,GQ[B])
				if EW>Ch:ES=y;break
				Ch-=EW
			if not ES:continue
			Bb=0
			for Z in A(1,12):Bb=Q(Bb-Q(EN[Z][0]*Ay[Z]))
			EX=G(Ak(Ch,EP[0])+1);BU=N(BU,EX.bit_length());EY=Al(EX);EZ=Q(Bb-Ba[0]-EY+A8-1)>>32;Ea=Q(Bb+Ba[0]+EY)>>32
			if EZ>Ea:continue
			Ge=[C(Ay[A]*A2[A][B]for A in A(1,12))for B in A(12)];t=CI(Ge,A2[0],EZ,Ea,T12_chk=AC,verify_ref=J,p_div=S,s0_div=Au,rho_div=BX)
			if t[Bw]==0:continue
			GU+=1;Cg+=t[Bw];GV+=t['fast'];GW+=t['bnd'];GX+=t['segs'];GY+=t['bspl'];GZ+=t['fspl'];Ga+=t['cross'];EQ+=t['clips'];CU+=t['mm'];CV+=t['ae'];CW+=t[EM]
		CT+=Cg;EB+=EQ;Ci=[2.**(log2(AX[12-A]/AX[12])+.5*(log2(I[A])-A*log2(AC)))for A in A(1,12)];Gf=Ci[0];IX=C(Ci[1:]);Gg=BE(Ci);Gh=a(WHEEL_OPS[DT]+WHEEL_OPS[Bx]);Gi=Gf*Gh;Gj=a(WHEEL_OPS[Bs])+.015;Gk=Gg+Gi+Gj+M.C_LAT_APPLY;BS.append(F(Gk,2))
	Gl=C(O/A for A in BM);Gm=F(C(O/A*B for(A,B)in A0(BM,BS))/Gl,2);Gn=N(BS);Eb=F(1e2*N(p(A-B)/j(A,B)for(A,B)in A0(CP,CQ)),2);Cj=F(1e2*N(p(A-B)/j(A,B)for(A,B)in A0(CR,CS)),2);Go,Gp,Ec,Gq,Ed,Ee,Gr,Ef,Gs,Gt,Gu,Gv,Gw,Gx,Gy,Gz,G_g=Da(l,AC,AX,Cj);G_=BA['GA'];e=[G_[B][:]+[O if B==A else s for A in A(6)]for B in A(6)]
	for u in A(6):
		Eg=N(A(u,6),key=lambda r:p(e[r][u]));e[u],e[Eg]=e[Eg],e[u];H0=e[u][u];e[u]=[A/H0 for A in e[u]]
		for A_ in A(6):
			if A_!=u and e[A_][u]:H1=e[A_][u];e[A_]=[e[A_][A]-H1*e[u][A]for A in A(12)]
	Eh=[sqrt(e[A][6+A])for A in A(6)];Ei=[F(572.*sqrt(O+M.SC_GUARD_DELTA)*A,1)for A in Eh];Ej=[F(572.*sqrt(1.764*(O+M.SC_GUARD_DELTA))*A,1)for A in Eh];Ek=all(Ei[A]<BC[A]+O for A in A(6))and all(Ej[A]<BD[A]+O for A in A(6))and PROD_MB_MR<1<<59;X=1024;H2=16;H3=16;IY=6;AK=[]
	for H4 in A(0,4):
		for H5 in A(-4,5):
			for H6 in A(-4,5):
				for H7 in A(-2,3):
					Bc=H7,0,0,H4,H5,H6
					if h(Bc):H8=C(Bc[B]*l[B][C]*Bc[C]for B in A(6)for C in A(6));AK.append((H8,Bc))
					if D(AK)>=X:break
				if D(AK)>=X:break
			if D(AK)>=X:break
		if D(AK)>=X:break
	AK.sort(key=lambda x:x[0]);Ck=[A for(B,A)in AK];El=[Fi(A,DZ,Fh)for A in Ck]
	def Em(pa_v):
		A=pa_v;B=A>>50&511;C=(A>>40&1023)-508;D=(A>>30&1023)-508;E=(A>>20&1023)-510
		if A>>10&1023!=512 or A&1023!=512 or not(0<=B<4 and 0<=C<9 and 0<=D<9 and 0<=E<5):return-1
		return B<<11|C<<7|D<<3|E
	Bd=[-1]*8192
	for(H9,HA)in B9(El,1):Cl=Em(HA);assert Cl>=0 and Bd[Cl]==-1;Bd[Cl]=H9
	def HB(av):A=av;B=A[0]&65535|(A[1]&65535)<<16|(A[2]&65535)<<32|(A[3]&65535)<<48;C=A[4]&65535|(A[5]&65535)<<16;return G(B),G(C)
	def Aa(v):v&=65535;return v-65536 if v>=32768 else v
	En=[E]+[HB(A)for A in Ck]
	def Eo(w0,w1,c_k,p_val,bias_val,inv_p):C=p_val;B=c_k;F=Aa(w0);H=Aa(w0>>16);I=Aa(w0>>32);J=Aa(w0>>48);K=Aa(w1);L=Aa(w1>>16);A=Q(F*B[0]);A=Q(A+Q(H*B[1]));A=Q(A+Q(I*B[2]));A=Q(A+Q(J*B[3]));A=Q(A+Q(K*B[4]));A=Q(A+Q(L*B[5]));E=G(A+bias_val);M=Ak(E,inv_p);D=G(E-G(M*C));assert D<2*C;return D-C if D>=C else D
	Cm=0;Cn=0;Be=0
	for HC in(42,46,48):
		Y=(1<<HC)+1
		while J:
			if M._isp(Y):
				Co=_find_root_h(Y)
				if Co is not E:
					HD=_eval_poly(M.W_COEFFS,Co,Y);Ep=-((M.U_BN254+1)%Y*HD+2)%Y
					if Ep!=0:
						Eq=_sqrt_mod(H(Ep,-1,Y),Y)
						if Eq>0:break
			Y+=2
		HE=H(3,-1,Y);Cp=[1]
		for _ in A(5):Cp.append(Cp[-1]*Co%Y)
		Er=[C(M.ZK_NUM[B][A]*Cp[A]for A in A(6))*HE%Y for B in A(6)];Es=-H(Eq,-1,Y)%Y;HF=[A*Es%Y for A in Er];Et=G(3072*Y);HG=G((1<<64)//Y);Be=N(Be,(2*Et).bit_length())
		for L in A(X,0,-1):
			Cq,Cr=En[L];HH=Eo(Cq,Cr,HF,Y,Et,HG);q=Ck[L-1];HI=C(q[A]*Er[A]for A in A(6))*Es%Y
			if HH!=HI:Cm+=1
			Cn+=1
	V=127
	while J:
		if M._isp(V):
			Cs=_find_root_h(V)
			if Cs is not E:
				HJ=_eval_poly(M.W_COEFFS,Cs,V);Eu=-((M.U_BN254+1)%V*HJ+2)%V
				if Eu!=0:
					Ev=_sqrt_mod(H(Eu,-1,V),V)
					if Ev>0:break
		V+=2
	HK=H(3,-1,V);Ct=[1]
	for _ in A(5):Ct.append(Ct[-1]*Cs%V)
	HL=[C(M.ZK_NUM[B][A]*Ct[A]for A in A(6))*HK%V for B in A(6)];HM=-H(Ev,-1,V)%V;HN=[A*HM%V for A in HL];HO=G(3072*V);HP=G((1<<64)//V);T=16;B0=(V+T-1)//T;A3=[0]*(X+1);Cu=[0]*B0;Ew=[0]*(X+1);HQ=(1<<47)-1
	for L in A(X,0,-1):Cq,Cr=En[L];B=Eo(Cq,Cr,HN,V,HO,HP);A3[L]=B;b=B//T;Ew[L]=Cu[b];Cu[b]=(B&T-1)<<47|L
	Cv=0
	for b in A(B0):
		B1=A1.randint(40,X);Ex=set();Bf=Cu[b]
		while Bf:
			L=Bf&HQ
			if L>B1:break
			Ex.add((Bf>>47,L));Bf=Ew[L]
		HR={(A3[A]&T-1,A)for A in A(1,B1+1)if A3[A]//T==b}
		if Ex!=HR:Cv+=1
	A4=[0]*(B0+1)
	for L in A(1,X+1):A4[A3[L]//T+1]+=1
	for b in A(B0):A4[b+1]+=A4[b]
	Ab=[0]*X;HS=A4[-1]
	for L in A(X,0,-1):B=A3[L];b=B//T;A4[b+1]-=1;Ab[A4[b+1]]=L<<17|B&T-1
	A4=A4[1:]+[HS];Cw=0;AD=2048
	for b in A(B0):
		B1=A1.randint(40,X);Ey=B1<<17|15
		for Bg in(1,-1):
			Cx=[0]*(T*AD);Cy=[0]*(T*AD);HT,Ez=A4[b],A4[b+1];AB=HT;Bh=0 if Bg>0 else(T-1)*AD
			while AB+4<=Ez:
				HU,HV,HW,E_=Ab[AB],Ab[AB+1],Ab[AB+2],Ab[AB+3]
				if E_>Ey:break
				for Ac in(HU,HV,HW,E_):A5=Ac&15;Cz=Bh+(A5<<11)if Bg>0 else Bh-(A5<<11);An(Cx,Cz+(Ac>>16>>1),720)
				AB+=4
			while AB<Ez:
				Ac=Ab[AB];AB+=1
				if Ac>Ey:break
				A5=Ac&15;Cz=Bh+(A5<<11)if Bg>0 else Bh-(A5<<11);An(Cx,Cz+(Ac>>16>>1),720)
			for L in A(1,B1+1):
				if A3[L]//T==b:
					A5=A3[L]&T-1
					if Bg<0:A5=T-1-A5
					Cy[A5*AD+L]=Cy[A5*AD+L]+720&65535
			if Cx!=Cy:Cw+=1
	i=H2;Ad=4;A6=0
	for F0 in(0,1,(1<<34)+7,(1<<35)-1):
		if G(F0<<15)>=1<<50:A6+=1
		if G(F0<<14)>=1<<49:A6+=1
	for Bi in(0,1,32768,(1<<28)-1):
		C_=G((1<<35)-1<<29|Bi)
		if C_>>29!=(1<<35)-1 or C_<<35&K!=G(Bi<<35):A6+=1
		if G((C_<<35&K)+((1<<49)-2)&K)!=(Bi<<35)+((1<<49)-2):A6+=1
		if G((Bi<<35)+((1<<49)-2))>=1<<64:A6+=1
	D0=0;AL=i*H3*8;B2=[0]*(AL+1);Ae=[1]+[0]*(i-1)
	for B3 in A(AL):
		if B3&7==0:HX=j(A(i),key=lambda s:Ae[s]);D1=HX
		F1=Ae[D1];Ae[D1]=F1+1;B2[B3]=G(D1<<29|F1)
	B2[AL]=0
	if h(B2[A]==0 for A in A(AL)):D0+=1
	F2=[[[0]*(X+1)for A in A(Ae[B])]for B in A(i)];D2=[[[0]*(X+1)for A in A(Ae[B])]for B in A(i)];D3=2041;HY=(1<<35)-1;AM=[56]*i;D4=[By(16384)for A in A(i)];B4=0;Bj=0;B5=0;F3=BB.Struct('<Q').pack_into;F4=BB.Struct('<Q').unpack_from;HZ=BB.Struct('<QQ').pack_into;Ha=BB.Struct('<QQ').unpack_from
	def F5(sid_v,w_lp_v,cnt_v):
		C=sid_v;nonlocal B5;B=D4[C];HZ(B,0,cnt_v|w_lp_v<<16,0);D,H=Ha(B,0);E=D&65535;I=D>>16&65535;assert 1<=E<=D3;B5+=1;F=56;J=F2[C]
		for H in A(E):G=F4(B,F)[0];F+=8;An(J[G>>35],(G&HY)>>1,I)
	F6=M.rand_below;F7=A1.getrandbits
	for F8 in A(224):
		D5=752+F8;Hb=37000 if F8 in(0,223)else 18
		for Hc in A(Hb):
			L=1+F6(F7,X);B3=AL if Hc%500==0 else F6(F7,AL);Hd=El[L-1];D6=B2[B3];m=D6>>29;F9=D6&(1<<29)-1
			if B3<AL:D2[m][F9][L]=D2[m][F9][L]+D5&65535
			He=Bd[Em(Hd)];FA=G((D6<<35&K)+(He<<1))
			if FA>=1<<64:A6+=1
			F3(D4[m],AM[m],FA);AM[m]+=8
			if AM[m]&16384:
				if AM[m]!=16384:A6+=1
				F5(m,D5,D3);AM[m]=56;B4+=1
		for m in A(i):
			FB=AM[m]-56>>3
			if FB:F5(m,D5,FB);AM[m]=56;Bj+=1
	D4=E;Bd=E;B2=E;Bk=0
	for Bl in A(i):
		Hf=1 if Bl==0 else 0
		for FC in A(Hf,Ae[Bl]):
			if F2[Bl][FC]!=D2[Bl][FC]:Bk+=1
	FD=Bk==0 and A6==0 and B5==B4+Bj;Hg=i;FE=[By(16384)for A in A(Ad)];FF=[By(16384)for A in A(Ad)];D7=[0]*Ad
	for Af in A(1,X+1):AF=A3[Af]//T%Ad;FG=D7[AF];F3(FE[AF],FG*8,Af<<17|A3[Af]&T-1);D7[AF]=FG+1
	D8=0;FH=[0]*(T*AD);D9=[0]*(T*AD)
	for Af in A(1,X+1):FI=(A3[Af]&T-1)*AD+Af;D9[FI]=D9[FI]+720&65535
	for AF in A(Ad):
		FF[AF][:]=FE[AF]
		for Hh in A(D7[AF]):FJ=F4(FF[AF],Hh*8)[0];An(FH,((FJ&15)<<11)+(FJ>>16>>1),720)
	if FH!=D9:D8+=1
	FK=256;Hi=i;DA=0;DB=[0]*i;DC=[A1.randint(1,64)for A in A(FK)]
	for Hj in DC:Hk=j(A(i),key=lambda s:DB[s]);DB[Hk]+=Hj
	if N(DB)>C(DC)/a(i)+N(DC)+1e-09:DA+=1
	Bm=BA['GB'];Hl=Bm[0][0];AG=[[Bm[B][A]-Bm[B][0]*Bm[0][A]/Hl for A in A(1,6)]for B in A(1,6)];Hm=sqrt(N(C((.5 if B>>C&1 else-.5)*AG[C][D]*(.5 if B>>D&1 else-.5)for C in A(5)for D in A(5))for B in A(32)));Hn=8.*P.pi*P.pi/15./sqrt(M._det_mat(AG));k=[AG[B][:]+[O if B==A else s for A in A(5)]for B in A(5)]
	for v in A(5):
		FL=N(A(v,5),key=lambda r:p(k[r][v]));k[v],k[FL]=k[FL],k[v];Ho=k[v][v];k[v]=[A/Ho for A in k[v]]
		for B6 in A(5):
			if B6!=v and k[B6][v]:Hp=k[B6][v];k[B6]=[k[B6][A]-Hp*k[v][A]for A in A(10)]
	Hq=[sqrt(k[A][5+A])for A in A(5)];DD=0;Hr,Hs,Ht,Hu,Hv=AG[0];Hw,Hx,Hy,Hz=AG[1][1:];H_,I0,I1=AG[2][2:];I2,I3=AG[3][3:];I4=AG[4][4]
	for Bn in(4.,8.,12.):
		FM,FN,FO,FP,FQ=[n(floor(Bn*Hq[A]))for A in A(5)];I5=Bn*Bn+1e-12;FR=0
		for Ag in A(-FM,FM+1):
			I6=Hr*Ag*Ag;I7=2.*Hs*Ag;I8=2.*Ht*Ag;I9=2.*Hu*Ag;IA=2.*Hv*Ag
			for B7 in A(-FN,FN+1):
				IB=I6+B7*(I7+Hw*B7);IC=I8+2.*Hx*B7;ID=I9+2.*Hy*B7;IE=IA+2.*Hz*B7
				for Bo in A(-FO,FO+1):
					IF=IB+Bo*(IC+H_*Bo);IG=ID+2.*I0*Bo;IH=IE+2.*I1*Bo
					for DE in A(-FP,FP+1):
						II=IF+DE*(IG+I2*DE);IJ=IH+2.*I3*DE
						for FS in A(-FQ,FQ+1):
							if II+FS*(IJ+I4*FS)<=I5:FR+=1
		if FR>Hn*(Bn+Hm)**5:DD+=1
	def DF(a,b):
		C=[0]*11
		for D in A(6):
			for B in A(6):C[D+B]+=a[D]*b[B]
		for E in A(10,5,-1):
			F=C[E]
			if F:
				for B in A(6):C[E-6+B]-=F*M.H_COEFFS[B]
		return C[:6]
	def IK(M6):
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
	def FT(a,b,u_val=M.U_BN254):
		D=[C(a[A]*M.ZK_NUM[A][B]for A in A(6))for B in A(6)];E=[C(b[A]*M.ZK_NUM[A][B]for A in A(6))for B in A(6)];F=DF(D,D);L=[(u_val+1)*A+2*B+C for(A,B,C)in A0(DF(M.W_COEFFS,F),F,DF(E,E))];G=[];B=L[:]
		for N in A(6):
			G.append(B)
			if N<5:
				H=[0]+B[:5];I=B[5]
				if I:
					for J in A(6):H[J]-=I*M.H_COEFFS[J]
				B=H
		K=p(IK([[G[A][B]for A in A(6)]for B in A(6)]));assert K%9**6==0;return K//9**6
	def FU(P0,xs):
		B=[AO(xs)]
		while D(B[-1])>1:C=B[-1];B.append([C[A]*C[A+1]if A+1<D(C)else C[A]for A in A(0,D(C),2)])
		G=[P0%B[-1][0]]
		for J in A(D(B)-2,-1,-1):G=[G[A>>1]%B for(A,B)in B9(B[J])]
		H=[]
		for(I,K)in A0(xs,G):
			E=I;F=P.gcd(E,K)
			while F>1:E//=F;F=P.gcd(E,F)
			H.append((E,I//E))
		return H
	Ah=[]
	while D(Ah)<64:
		q=[A1.randint(-220,220)for A in A(6)];AN=[A1.randint(-300,300)for A in A(6)]
		if h(q)and h(AN)and M.is_ideal_primitive_oh(q,AN):Ah.append(FT(q,AN))
	FV=M._primes_upto(1<<14);FW=1
	for Ai in FV:FW*=Ai
	FX=[]
	for B8 in A(0,64,16):FX.extend(FU(FW,Ah[B8:B8+16]))
	DG=0
	for(FY,(IL,IM))in B9(FX):
		Bp=Ah[FY]
		for Ai in FV:
			while Bp%Ai==0:Bp//=Ai
		if Bp!=IL or Ah[FY]//Bp!=IM:DG+=1
	def IN(n):
		if n<2:return y
		for D in(2,3,5,7,11,13,17,19,23,29,31,37):
			if n==D:return J
			if n%D==0:return y
		C=n-1;E=0
		while C&1==0:C>>=1;E+=1
		for F in(2,3,5,7,11,13,17,19,23,29,31,37):
			if F>=n:continue
			B=H(F,C,n)
			if B in(1,n-1):continue
			for G in A(E-1):
				B=B*B%n
				if B==n-1:break
			else:return y
		return J
	def IO(n):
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
	def IP(n,small_ps):
		C={}
		for A in small_ps:
			if A*A>n:break
			while n%A==0:C[A]=C.get(A,0)+1;n//=A
		D=[n]if n>1 else[]
		while D:
			B=D.pop()
			if B==1:continue
			if IN(B):C[B]=C.get(B,0)+1
			else:E=IO(B);D.append(E);D.append(B//E)
		return C
	DH=256;DI=1<<20;IQ=M._primes_upto(1024);IR=M._primes_upto(DH);FZ=1
	for Ai in IR:FZ*=Ai
	Aj=[]
	while D(Aj)<320:
		q=[A1.randint(-4,4)for A in A(6)];AN=[A1.randint(-6,6)for A in A(6)]
		if h(q)and h(AN)and M.is_ideal_primitive_oh(q,AN):
			Bq=FT(q,AN,u_val=5)
			if Bq>=1<<25:Aj.append(Bq)
	Fa=[]
	for B8 in A(0,D(Aj),32):Fa.extend(FU(FZ,Aj[B8:B8+32]))
	DJ=0;Fb=0;DK=0;Fc=0;DL=0;DM=0;DN=1e9;DO=1e9
	for(Bq,(DP,_))in A0(Aj,Fa):
		IS=log2(Bq);Br=IP(DP,IQ);IT=C(floor(16.*log2(A))for A in Br if DH<=A<=DI);IU=h(B>=2 for(A,B)in Br.items()if DH<=A<=DI);IV=floor(ceil(IS)/8.);AW=(IV+1)/16.;DQ=(log2(DP)if DP>1 else s)-IT/16.;DR=[A for A in Br if A>DI];Fd=DQ<=AW+.25
		if not DR:
			if not IU:
				DJ+=1;Fe=AW+.25-DQ
				if Fe<DN:DN=Fe
				if not Fd:DL+=1
			else:Fb+=1
		else:
			if D(DR)==1 and Br[DR[0]]==1:DK+=1
			else:Fc+=1
			Ff=DQ-(AW+.25)
			if Ff<DO:DO=Ff
			if Fd:DM+=1
	IW=Dc and Dj and C4==0 and BF<=.0012 and Dh==0 and Di==0 and C6==0 and Cw==0 and CF==0 and BL==0 and Cm==0 and Cn>=3000 and Be<64 and Cv==0 and Bk==0 and A6==0 and D0==0 and DD==0 and D8==0 and FD and DA==0 and B4>=20 and B5==B4+Bj and C0==0 and Ek and CO>=10000 and BN==0 and BO==0 and BP==0 and At<=4 and EA==0 and BQ>=10000 and BR==0 and Eb<=5. and Cj<=5. and CT>=2000 and CU==0 and CV==0 and CW==0 and BT<64 and BU<40 and BV<64 and BW<63 and DG==0 and DJ>=10 and DK>=100 and DL==0 and DM==0;return A7(ok=IW,smat_cyclic_a345_ok=Dc,zero_float_fp_enum=J,strict_u64_i64_umulh_checked=J,zero_exception_64bit_q38_proved=Dj,cert_min_gsym_exact=Bv,cert_min_gsym_pts_le_5gsc=Fk,uncond_min_bk_star_bits=F(log2(a(Am)),3),uncond_inv_max_bits=Bz.bit_length(),uncond_r2_q12_max_bits=B_.bit_length(),uncond_ck_max_bits=C1.bit_length(),uncond_d2_max_bits=Dg.bit_length(),isqrt_u40_lut7_errs=C4,lut4_buckets=D(o),lut4_bucket_violations=Dh,lut4_buckets_above_lut7=Di,lut4_max_overshoot_pct=F(Fp*1e2,4),isqrt_u40_lut7_max_over_pct=F(BF*1e2,4),staddh_16b_semantic_errs=C6,b2_x4_prefix_staddh_errs=Cw,orbits_6ideal_checked=D(Ap),lattice_b2_mismatches=CF,lattice_b2_raw_hits=Dw,lattice_b2_jvor_hits=Dx,complete_root_to_leaf_orbits=D(BM),complete_root_to_leaf_leaves=CO,complete_root_to_leaf_nodes=E9,complete_root_to_leaf_mismatches=BN,complete_root_to_leaf_apply_errs=BO,complete_root_to_leaf_div_errs=BP,complete_root_to_leaf_max_sa_cones=At,wheel_tree_leaves_checked=BQ,wheel_tree_state_errs=EA,swar21_cur_errs=BR,complete_scaled_nodes_per_leaf_obs=CP,complete_scaled_nodes_per_leaf_pred=CQ,complete_scaled_max_rel_err_pct=Eb,complete_scaled_fp_ir_obs=CR,complete_scaled_fp_ir_pred=CS,complete_scaled_fp_ir_max_rel_err_pct=Cj,prod_exec_leaves=CT,prod_exec_mismatches=CU,prod_exec_apply_errs=CV,prod_exec_div_errs=CW,prod_exec_endpoint_clips=EB,prod_min_bk_star_bits=F(CX,2),prod_max_inv_b2_bits=BT,prod_max_r2_q12_bits=BU,prod_max_d2_bits=BV,prod_max_ck_bits=BW,prod_12lvl_analytic_ir_per_leaf=BS,prod_inv_bit_weighted_mean_ir=Gm,prod_max_ir=Gn,prod_256orb_strata=Go,prod_256orb_draws_per_stratum=Gp,prod_256orb_count=Ec,prod_256orb_leaves_sampled=Gq,prod_256orb_min_ir=j(Ed),prod_256orb_max_ir=N(Ed),prod_256orb_wmean_ht_ir=F(Ee,3),prod_256orb_se_strat_ir=F(Gr,3),prod_256orb_gauss_wmean_ht_ir=F(Ef,4),prod_256orb_gauss_se_strat_ir=F(Gs,4),prod_256orb_exact_wmean_ht_ir=F(Ee-Ef,4),prod_256orb_wmean_plus_3se_ir=Gt,prod_256orb_extrap_factor=F(Gu,4),prod_256orb_extrap_upper_bound_ir=Gv,prod_256orb_exact_rejection_ht=J,prod_256orb_uniform_random_root_choice=J,prod_256orb_pt_fallback_orbits=Gw[0],prod_256orb_run=Gx,prod_256orb_strata_ht=Gy,prod_256orb_strata_gauss=G_g,beta_ge1_census=A7(orbits_256=f['n'],ge1_256=f['fail'],max_log2_beta_256=F(f[Bt],3),orbits_prod=f['n2'],ge1_prod=f['fail2'],max_log2_beta_prod=F(f[Bu],3)),prod_256orb_avg_rej_tries=F(Gz/a(Ec),1),prod_budget_c_lat_leaf=M.C_LAT_LEAF,swar_tie_cases_checked=D(CJ),swar_tie_canon_errs=BL,barrett_kta_18op_tested=Cn,barrett_kta_18op_errs=Cm,barrett_max_sp_bits=Be,desc_ai_prefix_chain_prime=V,desc_ai_prefix_chain_errs=Cv,score_node_replay_errs=Bk,fabric_1hop_addr_errs=A6,b_tab_packing_errs=D0,discrete_chord_bound_test_errs=DD,fabric_1hop_list_node_errs=D8,fabric_1hop_per_node_bytearray_zero_dict=J,fabric_1hop_zero_frag_exact_ok=FD,score_nodes_sim=Hg,greedy_bound_subbands=FK,greedy_bound_nodes=Hi,greedy_node_bound_errs=DA,fabric_1hop_list_nodes_sim=Ad,logp_bands_1_16b=224,lat_8b_direct_ptr_page_cap=D3,emit_full_pages_flushed=B4,emit_tail_pages_flushed=Bj,emit_pages_streamed=B5,zero_hash_table_apply=J,inc_c0_exact_errs=C0,swar_bounds_ok=Ek,max_a_prod_coords=Ei,max_b_prod_coords=Ej,srt_p24_genuine_norms_checked=D(Ah),srt_batch_mismatches=DG,e2e_factored_c6_norms_checked=D(Aj),e2e_factored_smooth_sqfree=DJ,e2e_factored_smooth_p2=Fb,e2e_factored_1lp=DK,e2e_factored_multi_lp=Fc,gate_0lp_fn=DL,gate_0lp_fp=DM,gate_0lp_min_smooth_margin_b=F(DN,4),gate_0lp_min_1lp_gap_b=F(DO,2))
_KLIM_D=t(1<<b for b in(0,44,87,130,172,213,254,295,335,374,414,452,490))
def deep64_post(Bm,Km,Rm,cap=64):
	sw=0;r=1
	def sr(z):
		Fv,Mv=Rm[z],Bm[z]
		for d in A(z-1,-1,-1):
			Nv=Fv[d]
			if not Nv:continue
			Lv=Km[d+1]
			if Nv>0:
				if Nv<<1>Lv:Q=((Nv<<1)+Lv)//(Lv<<1)
				else:continue
			elif-Nv<<1>Lv:Q=-(((-Nv<<1)+Lv)//(Lv<<1))
			else:continue
			Mv[:]=[x-Q*y for x,y in A0(Mv,Bm[d])]
			if d:Fv[:d]=[x-Q*y for x,y in A0(Fv[:d],Rm[d][:d])]
			Fv[d]=Nv-Q*Lv
	while r<12 and sw<cap:
		sr(r);Fv=Rm[r];Ns=[0]*(r+1);Ns[r]=Km[r+1]
		for u in A(r-1,-1,-1):q_,rm_=divmod(Ns[u+1]*Km[u]+Fv[u]*Fv[u],Km[u+1]);assert rm_==0;Ns[u]=q_
		ti=-1
		for i in A(r):
			if 1000*Ns[i]<999*Km[i+1]:
				if r-i<=cap-sw and all(Ns[u]<_KLIM_D[u+1]for u in A(i,r)):ti=i
				break
		if ti>=0:
			for u in A(r,ti,-1):
				X,f_,g_,Fj=Km[u],Km[u-1],Km[u+1],Rm[u];b=Fj[u-1];kn,rm=divmod(f_*g_+b*b,X);assert rm==0;Bm[u-1],Bm[u]=Bm[u],Bm[u-1];Fm=Rm[u-1]
				if u>1:Fm[:u-1],Fj[:u-1]=Fj[:u-1],Fm[:u-1]
				for d in A(u+1,12):Uv=Rm[d];l_,m_=Uv[u-1],Uv[u];v1,r1=divmod(l_*b+m_*f_,X);v2,r2=divmod(l_*g_-m_*b,X);assert r1==0 and r2==0;Uv[u-1],Uv[u]=v1,v2
				Km[u]=kn;sw+=1
			r=ti if ti>1 else 1
		else:r+=1
	for r in A(1,12):sr(r)