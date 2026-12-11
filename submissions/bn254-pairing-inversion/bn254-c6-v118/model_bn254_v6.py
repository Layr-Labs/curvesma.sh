AA=reversed
B7=tuple
k=range
AB='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
C7='mem_1own'
C8='log2_Ns_cap'
C9='emitter_log2'
C6='score_node_log2'
CA='n_total'
CB='nonprim_bins'
AZ='bins_b62'
CC='pool_quad'
CD='descent'
AC=AA
B8='n_nonprim_in'
n='large'
m='sieve'
o='large_sf'
t='sieve_sf'
B9='bins'
BA=complex
Ab='t4_geom'
AD=sorted
AF='n_prim_in'
AG='GA'
Y='large_geo'
X='sieve_geo'
z='EMB_ZK'
q=enumerate
S='small'
p=B7
d='x4'
a=all
V=int
W=dict
U=abs
J=True
N=round
M=float
K=False
O=pow
H=sum
I=min
G=None
E=max
D=.0
B=len
A=1.
C=k
import base64 as Aa,json,lzma as AI,math as A4,random as A8,sys
from math import log as A7,log2 as F,exp as A6,sqrt as A2,ceil as T,floor as A5,pi,log1p as AJ,gamma
from fractions import Fraction as e
from decimal import Decimal as A9,localcontext as AU
from collections import Counter
from array import array
from pathlib import Path
import descent_bn254_v6 as A3
L=A4.log(2.)
Dr=.5772156649015329
h=2e4
U_BN254=0x44e992b44a6909f1
P_BN254=36*U_BN254**4+36*U_BN254**3+24*U_BN254**2+6*U_BN254+1
R_BN254=36*U_BN254**4+36*U_BN254**3+18*U_BN254**2+6*U_BN254+1
H_COEFFS=[3,-4,0,2,1,-2,1]
W_COEFFS=[0,-2,-1,0,1,-1]
def AL(u=U_BN254):return[(u+1)*B+(2 if A==0 else 0)for(A,B)in q(W_COEFFS)]
G_LEAD_COEFFS=AL(U_BN254)
SIGMA_NUM=[9,-4,-5,1,3,-2]
ZK_NUM=[[3,0,0,0,0,0],[0,3,0,0,0,0],[9,-4,-5,1,3,-2],[0,2,1,-2,0,1],[6,1,-1,-1,3,-1],[-6,6,6,0,-3,3]]
F_REC_COEFFS={8:[1,0,0,0,0,0],6:[8,-10,-5,0,5,-5],4:[30,-12,-6,0,6,-6],2:[-4,14,7,0,-7,7],0:[-5,4,2,0,-2,2]}
CONTENT_BITS=D
Ds=.683542
ALPHA_F_RAW=-.995
ALPHA_G_RAW=-1.026+.08
j=G
Z=G
_P17_G_CACHE=G
rand_below=A3.rand_below
AV={B:A for(A,B)in q(AB)}
def b62d(s):
	B=s.startswith('-');A=0
	for C in s[1:]if B else s:A=A*62+AV[C]
	return-A if B else A
AW=bytes((A-33)%256 for A in C(256))
def b94d(s):D=s[0]-33;A=s.translate(AW);F=V.to_bytes;E=b''.join(F((((((((((A[B]*94+A[B+1])*94+A[B+2])*94+A[B+3])*94+A[B+4])*94+A[B+5])*94+A[B+6])*94+A[B+7])*94+A[B+8])*94+A[B+9])*94+A[B+10],9,'big')for B in C(1,B(A),11));return E[:-D]if D else E
def load_data():
	K='after_by_set';L='abs_lens';M='bins_hdr';global j
	if j is G:
		V=Path(__file__).resolve().parent/'c6_data.b85';W,e,C=AI.decompress(b94d(V.read_bytes())).partition(b'\n');j=json.loads(W.decode());import boot_dp as N;D=N.load();D['off_hi']=E(B for A in D['rec']for B in A[3])/1e2+A;D['primes16']=list(_primes_upto(1<<16));D['ng_hi']=N.gate_norm_bits();j[CD]['boot_dp']=D;H=j[CC]
		if M in H and B9 not in H:
			B,X=H[M];Y=C[:B-1];Z=C[B-1:2*B-1];a=C[2*B-1:3*B-1];b=C[3*B-1:4*B-1];O=X;P=[]
			for F in k(B):
				if F:O+=Y[F-1]*50
				Q=a[F]|b[F]<<5;P.append([O/1e2,(Z[F]*50+42325)/1e2,Q,Q])
			H[B9]=P;I=j['adaptive_h5']
			if L in I and K not in I:
				R=I[L];S=sum(R);c=C[4*B-1:];d=[[c[B*S+A]for B in k(7)]for A in k(S)];J=0;T=[]
				for U in R:T.append(d[J:J+U]);J+=U
				I[K]=T
				if'plan59'not in j[CD]:
					f=c[7*S:];g=118;h=[]
					for F in k(240):
						l=g+f[F];p=g//2 if g%2==0 else g/2;q=l//2 if l%2==0 else l/2
						for m in(0,1):h.append([p,q,'fg'[m]]+[f[240+480*o+2*F+m]for o in k(6)])
						g=l
					j[CD]['plan59']=h
	return j
def AM(n):
	if not n:return'0'
	A=n<0;n=-n if A else n;B=[]
	while n:n,C=divmod(n,62);B.append(AB[C])
	return('-'if A else'')+''.join(AA(B))
def load_witnesses():
	global Z
	if Z is G:
		B=b94d((Path(__file__).resolve().parent/'c6_witnesses.b85').read_bytes());Z=json.loads(AI.decompress(B[28980:]).decode());A=V.from_bytes(B[:28980],'little');D=[];E=(1<<254)-1;F=(1<<113)-1;H=1<<112
		for K in C(24):I=[AM(A>>254*B&E)for B in C(6)];A>>=1524;J=[AM((A>>113*B&F)-H)for B in C(72)];A>>=8136;D.append([' '.join(I),' '.join(J)])
		Z['boot']=D
	return Z
C_HIT_LO=1.251
C_B1_ROW=32.7
C_B1C_ROW=21.15
C_SB_ENTER_X4=64.
Dt=3.5
Du=7.05
C_B2_INT_X4=2.84
DA=6.55
C_B2_BND_HIT=7.25
C_B2_BND_MISS=5.25
C_B2_BND1_HIT=5.25
C_B2_BND1_MISS=3.25
C_SCAN_ZERO=.198
Dv=167.
F0_67_ON=J
LA_MONT4_ON=J
SS49_SL_SRT_ON=J
F1_CASCADE_ON=J
GEN_2V_LS64_ON=J
F0_CACHE_ON=J
SPLIT_EXACT_ON=J
DB=8
C_SCAN_G8=773./4096.
C_LIST_B1=5.78
C_LIST_B2=14.76
C_B1_ROW_RUN=4.13
P_B1_SPLIT=32.
N_SEC_B1A=423
K_RAD_B1A=256
S_B1A_SEC=.738
RUNS_B1A_SEC=359.
N_SEC_B1B=12
K_RAD_B1B=32
S_B1B_SEC=.89
RUNS_B1B_SEC=12.
S_SC_SEC=.718
Dw=1.
Dx=1.
BB=1
Dy=21.9
Dz=4.75
D_=2.38
E0=.6
w=()
B2_PREFIX_MULT=1.
BC=D
C_LAT_EMIT=4.77
C_LAT_APPLY=1.27
C_LAT_LEAF=C_LAT_EMIT+C_LAT_APPLY
BD=9.3
PT_ON=J
PT_FB_EXC=.072
PT_GLOBAL_IR=2.**40
DF=D
Ac=46
BE=3e1*M(1<<59)
E1=46
l=M(0xa291ebe1c66e)
CE=38
E2=M(1<<CE)
E4=64
SC_GUARD_DELTA=.015
Ad=8
E5=D
C_LAT_LLL=2.**27.95
C_LAT_EXC=2.**26.15
PT_CERT_IR=131072.
PT_BUILD_IR=2.**27.47
QA_MAX=.85
QB_MAX=.85
B_A_SHELLS=2
K_B1_PREF=256
B1_PREF_COV=1.
_WKF=512./729.
x=125./27.
CF=8.
C_UNIT_5=5.87
C_GEN_1=38.
C_NORM_G=813e1
C_NORM_F=1666e1
C_SRT_G_LEAF=351e2
C_SB=68e3
E6=2.**23.45
E7=2.**22.12
A0=1.001
E8=2.
Ae,Af,Ag,r,s,AX,AE=8.5,12e2,504.,67108864,2.,3.,32768.
Ah=69.75,119.,9e1,151.5,371.,139.25,271.5
u=512.
Ai,Aj,Ak,Al,An=70368744177664.,56,33024.,67108864.,576
E9,E3=112.,84.
W_ROW=25.
NU_SW_CAP=5.2e-06
NU_L_CAP=5.2e-06
NC27=5.2e-07
EA=.999998
K5_LLA=A
TEXC_REL=4e-06
Ao=6.
LLA_ON=J
y=J
EB=J
SM_CRT_ON=J
CANON_EXACT_ON=J
K5_CAP=9.0
TAB_R_CAP=A
EC=D
ED=112.
DS=28.
EE=97.
EF=4e1
CG=27e1
CH=.0078125
EG=2.**80
EH=2.**80
EI=2.**80
EJ=2.**78
G2_OUTPUT_BOUND=69456896.
OP=W(lf=67.,lg=66.5,exc=.12,W=21,p_min=19,p_cut=37.,p_mid=43.,p_lat=43.,lx2=66.5,slack=86.,slack_b=G,w_sb=64,c_tail_z6=364.,margin=.005,work_allow=A)
F0_B_MAX=62.5
F1_SHARDS=8
R=G
def AN(kmax=42,nt=280):
	with AU()as N:
		N.prec=220;I,O=A9(0),A9(1);F=[G,[O]+[I]*(nt-1)]
		for J in C(2,kmax+1):
			K,A=F[J-1],[I]*nt
			for D in C(nt-1):A[D+1]=(K[D]+D*A[D])/(J*(D+1))
			A[0]=K[0]-H(A[1:]);F.append(A)
		L=[G]
		for A in F[1:]:
			P=E(U(A)for A in A)
			while B(A)>1 and U(A[-1])<P*A9('1e-18'):A=A[:-1]
			L.append(p(M(A)for A in AC(A)))
		return p(L)
A1={}
def rho(u):
	global R
	if u<=A:return A
	C=A1.get(u)
	if C is not G:return C
	if R is G:R=AN()
	E=V(u)
	if u>E:E+=1
	if E>=B(R):return D
	H=E-u;F=D
	for I in R[E]:F=F*H+I
	C=F if F>D else D
	if B(A1)<65536:A1[u]=C
	return C
b=G
def rho_tab_1024():
	global R,b
	if b is not G:return b
	if R is G:R=AN()
	F=R;B=[A]*1025
	for H in C(2,42):
		I=F[H]
		for J in C(1,1025):
			K=(1024-J)/1024.;E=D
			for L in I:E=E*K+L
			B.append(E if E>D else D)
	B.append(rho(41.+A/1024.));b=B;return B
def _rho_fast(u):
	if u<=A:return A
	D=rho_tab_1024();E=u*1024.;C=V(E)
	if C+1>=B(D):return rho(u)
	return D[C]+(E-C)*(D[C+1]-D[C])
def kappa_rho(u,t):A=rho(u);return rho(u-t)/A if A>D else D
def _primes_upto(n):
	B=bytearray(b'\x01')*(n+1);B[:2]=b'\x00\x00'
	for A in C(2,V(A2(n))+1):
		if B[A]:B[A*A::A]=b'\x00'*((n-A*A)//A+1)
	return[A for A in C(2,n+1)if B[A]]
def v(weights,normalizer,length):
	H=weights;J=A4.sumprod;A=length;K=[A*H[A]for A in C(A,-1,-1)];G=[A6(-normalizer)]+[D]*A;B=1
	while B<=A and H[B]==D:B+=1
	F=A
	while F>=B and H[F]==D:F-=1
	if B>A:return G
	for E in C(B,A+1):I=0 if E<=F else E-F;G[E]=J(K[A-(E-I):A-B+1],G[I:E-B+1])/E
	return G
class Retention:
	def __init__(A,B_bits,X_bits,prime_min=2**14,step=.25,max_bits=600,tilt=.05,explicit_bits=14,power_terms=8,odd=1):
		e='_sf';f='_geo';Z=tilt;a=prime_min;O=X_bits;P=B_bits;G=step;A.B,A.X,A.minimum,A.step=P,O,a,G;A.tilt,A.length=Z,T(max_bits/G);A.names=S,X,Y,t,o;Q={B:[D]*(A.length+1)for B in A.names};B=Counter();R=I(M(explicit_bits),P)
		for g in _primes_upto(V(2**R)-1)[odd:]:
			U=F(g);h=N(U/G);W=A6(Z*h*G-L*U);p=[(S,K)]if g<a else[((m if U<O else n)+f,K),((m if U<O else n)+e,J)]
			for(i,j)in p:
				B[i]+=AJ(W)if j else-AJ(-W);b=W
				for c in C(1,A.length+1):
					k=c*h
					if k>A.length:break
					Q[i][k]+=(-1 if j and c%2==0 else 1)*b/c;b*=W
					if b<1e-25:break
		def d(left,right,pref):
			J=right;E=pref;F=left
			if F>=J:return
			H=G/4.;M=T((J-F)/H);H=(J-F)/M
			for V in C(M):
				K=F+(V+.5)*H;O=N(K/G)
				for D in C(1,power_terms+1):
					P=D*O
					if P>A.length:break
					I=A6(D*Z*O*G-(D-1)*L*K)*H/(D*K)
					if I<1e-25:break
					W=-1 if D%2==0 else 1;X=((E,I),)if E==S else((E+f,I),(E+e,W*I))
					for(R,U)in X:B[R]+=U;Q[R][P]+=U
		l=F(a);d(R,I(l,P),S);d(E(R,l),I(O,P),m);d(E(R,O),P,n);A.weights,A.normalizers=Q,{A:B[A]for A in A.names};q=[H(Q[B][A]for B in(S,X,Y))for A in C(A.length+1)];A.denominator=v(q,H(B[A]for A in(S,X,Y)),A.length);A.selection_normalizer=A6(B[t]+B[o]-B[X]-B[Y]);A._c={};A._ac={}
	def co(A,k):
		if k not in A._c:A._c[k]=v(A.weights[k],A.normalizers[k],A.length)
		return A._c[k]
	def two(A,n,a,b=9**9,win=G,sf=K):
		E=win;a=I(a,n)
		if a<0 or b<0:return D
		F=n,b,E,sf
		if F not in A._c:
			if F[1:]not in A._c:
				O=A.step;P=A.co(S);L=I(A.length,2048);H=[D]*(L+1);M=L
				while M>0 and P[M]<1e-22:M-=1
				for(N,Q)in q(A.co(o if sf else Y)[:I(b,L)+1]):
					if Q>1e-22 and(E is G or N*O<=E[2]or any(A.X*B-E[2]<=N*O<=E[1]*B+E[2]for B in C(1,E[0]+1))):
						for J in C(I(L-N,M)+1):H[N+J]+=Q*P[J]
				A._c[F[1:]]=H
			H=A._c[F[1:]];T=A.co(t if sf else X);K=array('d');J=D
			for R in C(I(n,B(H)-1)+1):J+=H[R]*T[n-R];K.append(J)
			A._c[F]=K
		K=A._c[F];return K[I(a,B(K)-1)]
	def cap(A,nb):return A5(T(nb)/F(A.minimum))
	def at(B,nb,sl,sb=G):
		F=nb,sl,sb;C=B._ac.get(F)
		if C is not G:return C
		H=N(nb/B.step);K=(B.cap(nb)+1)/16.;L=B.selection_normalizer*B.two(H,A5((sl-K)/B.step),9**9 if sb is G else A5((sb-K-.125)/B.step),G,J)/B.denominator[H];C=E(D,I(A,L));B._ac[F]=C;return C
	def survivor_upper(A,nb,sl,ex=D,sb=G,lb=G,kmax=4):B=N(nb/A.step);C=A5((sl+ex)/A.step);return(A.two(B,C)if sb is G else A.two(B,C,A5((sb+.25)/A.step),(kmax,lb,(A.cap(nb)+2)/16.+.25)))/A.denominator[B]
def P(a):
	while B(a)>1 and a[-1]==0:a.pop()
	return a
def f(a,b,mod):
	D=B(a);E=B(b);A=[0]*(D+E-1)
	for F in C(D):
		G=a[F]
		if G:
			for H in C(E):
				I=b[H]
				if I:A[F+H]+=G*I
	A=[A%mod for A in A]
	while B(A)>1 and A[-1]==0:A.pop()
	return A
def _pmod(a,b,mod):
	A=mod;a=[B%A for B in a];D=B(a)
	while D>1 and a[-1]==0:a.pop();D-=1
	E=B(b)
	while E>1 and b[E-1]%A==0:E-=1
	if D<E:return a
	G=b[E-1]%A;H=1 if G==1 else O(G,-1,A);I=E-1;K=[b[B]%A for B in C(I)]
	while D>=E and not(D==1 and a[0]==0):
		L=D-E;F=a.pop()%A;D-=1
		if H!=1:F=F*H%A
		if F:
			for J in C(I):a[L+J]-=F*K[J]
		while D>1 and a[-1]%A==0:a.pop();D-=1
	if not a:return[0]
	a=[B%A for B in a]
	while B(a)>1 and a[-1]==0:a.pop()
	return a
def g(a,b,mod):
	A=mod;a=P([B%A for B in a]);b=P([B%A for B in b]);G=[0]*E(1,B(a)-B(b)+1);I=O(b[-1],-1,A)
	while B(a)>=B(b)and not(B(a)==1 and a[0]==0):
		D=B(a)-B(b);H=a[-1]*I%A;G[D]=H
		for F in C(B(b)):a[D+F]=(a[D+F]-H*b[F])%A
		P(a)
	return P(G),a
def _pgcd(a,b,mod):
	A=mod;a=P([B%A for B in a]);b=P([B%A for B in b])
	while not(B(b)==1 and b[0]==0):a,b=b,_pmod(a,b,A)
	C=O(a[-1],-1,A);return[B*C%A for B in a]
def _ppowmod(base,e,m,mod):
	E=base;A=mod
	if B(m)==7 and B(E)<=6 and m[6]%A==1 and m[5]%A==A-2 and m[4]%A==1 and m[3]%A==2 and m[2]%A==0 and m[1]%A==A-4 and m[0]%A==3:return P(_ppow_h(E,e,A))
	if B(m)==3 and m[2]%A==1:
		K,L=-m[0]%A,-m[1]%A;F,G=1,0;C,D=E[0]%A if E else 0,E[1]%A if B(E)>1 else 0
		while e>0:
			if e&1:Q=G*D;F,G=(F*C+Q*K)%A,(F*D+G*C+Q*L)%A
			Q=D*D;C,D=(C*C+Q*K)%A,(2*C*D+Q*L)%A;e>>=1
		return[F,G]if G else[F]
	if B(m)==4 and m[3]%A==1:
		K,L,S=-m[0]%A,-m[1]%A,-m[2]%A;F,G,R=1,0,0;C,D,I=E[0]%A if E else 0,E[1]%A if B(E)>1 else 0,E[2]%A if B(E)>2 else 0
		while e>0:
			if e&1:M=R*I;N=G*I+R*D+M*S;F,G,R=(F*C+N*K)%A,(F*D+G*C+M*K+N*L)%A,(F*I+G*D+R*C+M*L+N*S)%A
			M=I*I;N=2*D*I+M*S;C,D,I=(C*C+N*K)%A,(2*C*D+M*K+N*L)%A,(2*C*I+D*D+M*L+N*S)%A;e>>=1
		return P([F,G,R])
	if B(m)>=5 and m[-1]%A==1:
		J=B(m)-1;V=[-m[B]%A for B in k(J)];H=_pmod(E,m,A);H+=[0]*(J-B(H));O=[1]+[0]*(J-1);T=k(J);W=k(2*J-2,J-1,-1)
		def U(u,v):
			C=[0]*(2*J-1)
			for D in T:
				if u[D]:
					for B in T:C[D+B]+=u[D]*v[B]
			for E in W:
				F=C[E]%A
				if F:
					for B in T:C[E-J+B]+=F*V[B]
			return[C[B]%A for B in T]
		while e:
			if e&1:O=U(O,H)
			e>>=1
			if e:H=U(H,H)
		return P(O)
	O=[1];H=_pmod(E,m,A)
	while e>0:
		if e&1:O=_pmod(f(O,H,A),m,A)
		e>>=1
		if e:H=_pmod(f(H,H,A),m,A)
	return O
def i(f,mod):
	A=mod;f=P([B%A for B in f]);L=O(f[-1],-1,A);f=[B*L%A for B in f];M=[B*f[B]%A for B in C(1,B(f))]
	if B(_pgcd(f,M,A))!=1:return
	H=[];F=[0,1];D=f[:];G=1
	while B(D)-1>=2*G:
		F=_ppowmod(F,A,D,A);I=F[:]+[0]*E(0,2-B(F));I[1]=(I[1]-1)%A;J=_pgcd(I,D,A);K=B(J)-1
		if K>0:H.extend([G]*(K//G));D,N=g(D,J,A);F=_pmod(F,D,A)
		G+=1
	if B(D)-1>0:H.append(B(D)-1)
	return AD(H)
def _roots_mod(f,mod):
	A=mod;K=A8.Random(12345);f=P([B%A for B in f]);L=O(f[-1],-1,A);f=[B*L%A for B in f];M=B(f)<=7 and _pmod(H_COEFFS,f,A)==[0];H,D=[],[f]
	while D:
		C=D.pop();E=B(C)-1
		if E==0:continue
		if E==1:H.append(-C[0]%A);continue
		while J:
			I=rand_below(K.getrandbits,A)
			if M and 4<=E<=5:F=_pmod(_ppow_h([I,1],(A-1)//2,A),C,A)
			else:F=_ppowmod([I,1],(A-1)//2,C,A)
			F[0]=(F[0]-1)%A;G=_pgcd(F,C,A)
			if 0<B(G)-1<E:N,Q=g(C,G,A);D.append(G);D.append(N);break
	return AD(H)
def _brent(n):
	if n&1==0:return 2
	L=A4.gcd
	for H in(1,2,3,5,7,11,13):
		A,I,B,F,K=2,32,1,1,1
		while B==1:
			D=A
			for M in C(F):A=(A*A+H)%n
			G=0
			while G<F and B==1:
				E=A;N=I if I<F-G else F-G
				for M in C(N):A=(A*A+H)%n;K=K*(D-A if D>A else A-D)%n
				B=L(K,n);G+=I
			F<<=1
		if B==n:
			while J:
				E=(E*E+H)%n;B=L(D-E if D>E else E-D,n)
				if B>1:break
		if 1<B<n:return B
	return n
def _isp(n):
	if n<2:return K
	if n<=53:return n in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)
	if A4.gcd(n,0x1c443f2f861d29c3a)!=1:return K
	B,D=n-1,0
	while B%2==0:B>>=1;D+=1
	for E in(2,7,61)if n<4759123141 else(2,325,9375,28178,450775,9780504,1795265022):
		if E%n==0:continue
		A=O(E,B,n)
		if A in(1,n-1):continue
		for F in C(D-1):
			A=A*A%n
			if A==n-1:break
		else:return K
	return J
AY={A:(1<<A,1<<A-1,(1<<A)-1,A,2*A,3*A,4*A,5*A)for A in(32,44,88)}
def _mh_k(a,b,S=44):
	B,F,G,C,Q,R,T,U=AY[S];A=(a[0]+(a[1]<<C)+(a[2]<<Q)+(a[3]<<R)+(a[4]<<T)+(a[5]<<U))*(b[0]+(b[1]<<C)+(b[2]<<Q)+(b[3]<<R)+(b[4]<<T)+(b[5]<<U));P=A&G
	if P>=F:P-=B;A+=B
	A>>=C;N=A&G
	if N>=F:N-=B;A+=B
	A>>=C;O=A&G
	if O>=F:O-=B;A+=B
	A>>=C;L=A&G
	if L>=F:L-=B;A+=B
	A>>=C;J=A&G
	if J>=F:J-=B;A+=B
	A>>=C;K=A&G
	if K>=F:K-=B;A+=B
	A>>=C;D=A&G
	if D>=F:D-=B;A+=B
	A>>=C;E=A&G
	if E>=F:E-=B;A+=B
	A>>=C;H=A&G
	if H>=F:H-=B;A+=B
	A>>=C;I=A&G
	if I>=F:I-=B;A+=B
	M=A>>C
	if M:I+=2*M;H-=M;E-=2*M;K+=4*M;J-=3*M
	if I:H+=2*I;E-=I;D-=2*I;J+=4*I;L-=3*I
	if H:E+=2*H;D-=H;K-=2*H;L+=4*H;O-=3*H
	if E:D+=2*E;K-=E;J-=2*E;O+=4*E;N-=3*E
	if D:K+=2*D;J-=D;L-=2*D;N+=4*D;P-=3*D
	return P,N,O,L,J,K
def _mh_int(a,b):
	E,F,G,H,I,J=a;K,L,M,N,O,P=b;W=E*K;U=E*L+F*K;V=E*M+F*L+G*K;T=E*N+F*M+G*L+H*K;R=E*O+F*N+G*M+H*L+I*K;S=E*P+F*O+G*N+H*M+I*L+J*K;A=F*P+G*O+H*N+I*M+J*L;B=G*P+H*O+I*N+J*M;C=H*P+I*O+J*N;D=I*P+J*O;Q=J*P
	if Q:D+=2*Q;C-=Q;B-=2*Q;S+=4*Q;R-=3*Q
	if D:C+=2*D;B-=D;A-=2*D;R+=4*D;T-=3*D
	if C:B+=2*C;A-=C;S-=2*C;T+=4*C;V-=3*C
	if B:A+=2*B;S-=B;R-=2*B;V+=4*B;U-=3*B
	if A:S+=2*A;R-=A;T-=2*A;U+=4*A;W-=3*A
	return W,U,V,T,R,S
def _pmul_h(a,b,mod):return[A%mod for A in _mh_int(a,b)]
def _ppow_h(a,e,mod):
	A=mod
	if e>0 and B(a)>=2 and a[0]==0 and a[1]==1 and not any(a[2:]):
		D,E,F,G,H,I=0,1,0,0,0,0
		for X in bin(e)[3:]:
			W=D*D;T=2*D*E;U=2*D*F+E*E;R=2*(D*G+E*F);O=2*(D*H+E*G)+F*F;P=2*(D*I+E*H+F*G);J=2*(E*I+F*H)+G*G;K=2*(F*I+G*H);L=2*G*I+H*H;M=2*H*I;N=I*I
			if N:M+=2*N;L-=N;K-=2*N;P+=4*N;O-=3*N
			if M:L+=2*M;K-=M;J-=2*M;O+=4*M;R-=3*M
			if L:K+=2*L;J-=L;P-=2*L;R+=4*L;U-=3*L
			if K:J+=2*K;P-=K;O-=2*K;U+=4*K;T-=3*K
			if J:P+=2*J;O-=J;R-=2*J;T+=4*J;W-=3*J
			D,E,F,G,H,I=W%A,T%A,U%A,R%A,O%A,P%A
			if X=='1':Q=I;D,E,F,G,H,I=-3*Q%A,(D+4*Q)%A,E,(F-2*Q)%A,(G-Q)%A,(H+2*Q)%A
		return[D,E,F,G,H,I]
	V=[1,0,0,0,0,0];S=[a[C]%A if C<B(a)else 0 for C in C(6)]
	while e>0:
		if e&1:V=_pmul_h(V,S,A)
		S=_pmul_h(S,S,A);e>>=1
	return V
def _pinv_h(a,mod):
	A=mod;G,D=[B%A for B in H_COEFFS],P([B%A for B in a]);F,H=[0],[1]
	while not(B(D)==1 and D[0]==0):J,K=g(G,D,A);I=f(J,H,A);L=E(B(F),B(I));M=P([((F[C]if C<B(F)else 0)-(I[C]if C<B(I)else 0))%A for C in C(L)]);G,D,F,H=D,K,H,M
	N=O(G[0],-1,A);return([B*N%A for B in F]+[0]*6)[:6]
def _norm_Kh_exact(coeffs_int):
	B=[[e(0)]*6 for A in C(6)];F=[e(A)for A in coeffs_int]
	for A in C(6):
		for D in C(6):B[D][A]=F[D]
		K=F[5];I=[e(0)]+F[:5]
		for E in C(6):I[E]-=K*H_COEFFS[E]
		F=I
	G=e(1)
	for A in C(6):
		H=next(C for C in C(A,6)if B[C][A]!=0)
		if H!=A:B[A],B[H]=B[H],B[A];G=-G
		J=B[A][A];G*=J
		for D in C(A+1,6):
			if B[D][A]!=0:
				L=B[D][A]/J
				for E in C(A,6):B[D][E]-=L*B[A][E]
	return V(G)
def _pmul_h_q(a,b):
	A=[e(0)]*11
	for E in C(6):
		for B in C(6):A[E+B]+=a[E]*b[B]
	for D in C(10,5,-1):
		F=A[D]
		if F:
			A[D]=e(0)
			for B in C(6):A[D-6+B]-=F*H_COEFFS[B]
	return A[:6]
def verify_tower_algebra_and_crt():
	k=O(P_BN254,12,R_BN254)==1 and O(P_BN254,6,R_BN254)!=1 and O(P_BN254,4,R_BN254)!=1;P=[0,1,0,0,0,0];AV=O(3,-1,P_BN254);AW=[A*AV%P_BN254 for A in SIGMA_NUM];AX=_ppow_h(P,P_BN254,P_BN254);l=_ppow_h(AX,P_BN254,P_BN254);m=_ppow_h(l,P_BN254,P_BN254);n=_ppow_h(m,P_BN254,P_BN254);AY=_ppow_h(_ppow_h(n,P_BN254,P_BN254),P_BN254,P_BN254);o=AY==P and l!=P and m!=P;AZ=n==AW;p=[e(A,3)for A in SIGMA_NUM];T=[[e(1)]+[e(0)]*5,p]
	for _ in C(4):T.append(_pmul_h_q(T[-1],p))
	Aa=[H(W_COEFFS[A]*T[A][B]for A in C(6))for B in C(6)];q=Aa==[e(A)for A in W_COEFFS];r=[-A%P_BN254 for A in G_LEAD_COEFFS];Ac=_ppow_h(r,(P_BN254-1)//2,P_BN254);V,Q=Ac,[1,0,0,0,0,0];s=t=G
	for u in C(10):
		Q=_pmul_h(Q,V,P_BN254)
		if u==5:s=Q[:]
		if u==9:t=Q[:]
		V=_ppow_h(V,P_BN254,P_BN254)
	v=[P_BN254-1,0,0,0,0,0];w=s==v;x=AZ and t==v;A=O(P_BN254,10,R_BN254);Ad=36*U_BN254**3+18*U_BN254**2+6*U_BN254+2;y=A==Ad and(A*A-A+1)%R_BN254==0 and(O(A,3,R_BN254)+1)%R_BN254==0;Ae=_pinv_h(r,P_BN254);X=[0]*6;Y=[1,0,0,0,0,0]
	for Z in(0,2,4,6,8):Af=_pmul_h([A%P_BN254 for A in F_REC_COEFFS[Z]],Y,P_BN254);X=[(A+B)%P_BN254 for(A,B)in zip(X,Af)];Y=_pmul_h(Y,Ae,P_BN254)
	z=a(A==0 for A in X);A0,A1,A2=U(_norm_Kh_exact(W_COEFFS)),U(_norm_Kh_exact(F_REC_COEFFS[8])),U(_norm_Kh_exact(F_REC_COEFFS[0]));A3=i(H_COEFFS,R_BN254);A5=_roots_mod(H_COEFFS,R_BN254);b,c=[],[]
	for A6 in A5:
		Ag=H(W_COEFFS[A]*O(A6,A,R_BN254)for A in C(6))%R_BN254;b.append(i([1,0,((U_BN254+1)*Ag+2)%R_BN254],R_BN254));A7=[0]*9
		for(Z,Ah)in F_REC_COEFFS.items():A7[Z]=H(Ah[A]*O(A6,A,R_BN254)for A in C(6))%R_BN254
		c.append(i(A7,R_BN254))
	A9=A3==[1,1,1,1,1,1]and B(A5)==6 and A4.gcd(U(_norm_Kh_exact(G_LEAD_COEFFS)),R_BN254)==1 and a(A==[1,1]for A in b)and a(A==[2,2,2,2]for A in c);d=load_data()[Ab];AA=d['SMAT']
	def AB(G):return E(U(H(AA[D][A]*G[D][E]*AA[E][B]for D in C(6)for E in C(6))-G[A][B])for A in C(6)for B in C(6))
	AD,AE=AB(d[AG]),AB(d['GB']);AF=A4.gcd(R_BN254,O(P_BN254,6,R_BN254)-1)==1;AH=[(17*A+3)%P_BN254 for A in C(6)];AI=[(29*A+11)%P_BN254 for A in C(6)];f=[(7*A+5)%P_BN254 for A in C(6)];AJ=_pinv_h(AH,P_BN254);Ai=_pmul_h(AI,AJ,P_BN254);Aj=_pmul_h(Ai,f,P_BN254);AK=_pmul_h(f,AJ,P_BN254);AL=_pmul_h(AK,AH,P_BN254)==f and _pmul_h(AK,AI,P_BN254)==Aj
	def Ak(n):
		B,D=n-1,0
		while B%2==0:B//=2;D+=1
		for E in(2,325,9375,28178,450775,9780504,1795265022):
			if E%n==0:continue
			A=O(E,B,n)
			if A in(1,n-1):continue
			for F in C(D-1):
				A=A*A%n
				if A==n-1:break
			else:return K
		return J
	R=1
	for Al in NTT3_PRIMES:R*=Al
	def Am(p):
		B=(1<<64)-1;N=O(1<<64,2,p);I=-O(p,-1,1<<64)&B;D=A8.Random(p&4294967295);L=[(p-1,p-1),(p-2,p-2),(2*p-1,2*p-1),(p-1,2*p-1),(0,p-1),(1,p-2)]+[(D.randrange(2*p),D.randrange(2*p))for A in C(32)]
		for(E,F)in L:
			G=E*F;M=(G&B)*I&B;H=G+M*p
			if H>=1<<128:return K
			A=H>>64
			if A>=2*p:return K
			if A>=p:A-=p
			if A!=E*F*O(1<<64,-1,p)%p:return K
		return J
	AM=a(Am(A)for A in NTT3_PRIMES)
	def An(p):
		I=(1<<64)-1;F=A8.Random((p^21930)&4294967295)
		for N in C(64):
			B=F.randrange(p);D=F.randrange(p);E=F.randrange(p);L=(E<<64)//p;M=D*L>>64;A=D*E-M*p&I
			if A>=2*p:return K
			if A>=p:A-=p
			G=B+A
			if G>=p:G-=p
			H=B-A
			if H<0:H+=p
			if G!=(B+D*E)%p or H!=(B-D*E)%p:return K
		return J
	AN=a(An(A)for A in NTT3_PRIMES);M,D,L=NTT3_PRIMES;AO=O(M,-1,D);AP=O(M*D%L,-1,L);g=A8.Random(20261120);h=J
	for _ in C(32):
		S=g.randrange(R);AQ,Ao,Ap=S%M,S%D,S%L;Aq=(Ao-AQ)%D*AO%D;AR=AQ+Aq*M;Ar=(Ap-AR%L)%L*AP%L;As=AR+Ar*M*D
		if As!=S:h=K
	def j(arr,w_root,p,inv=K):
		r=w_root;L=B(arr);A=2*p;A3=(1<<64)-1;i=O(r,-1,p)if inv else r
		def M(v,w,wp):
			C=v*wp>>64;B=v*w-C*p&A3
			if B>=A:return-1
			return B
		T=L;a=[]
		if T%3==0:a.append(3);T//=3
		while T%4==0:a.append(4);T//=4
		if T==2:a.append(2);T//=2
		F=[0]*L
		for s in C(L):
			t=s;j=0
			for S in AC(a):j=j*S+t%S;t//=S
			F[j]=arr[s]%p
		u=O(i,L//4,p);A4=(u<<64)//p;b=O(i,L//3,p)if L%3==0 else 1;v=(b<<64)//p;k=b*b%p;w=(k<<64)//p;U=1
		for S in a:
			H=U;U*=S;l=O(i,L//U,p);D=1;V=[]
			if S==4:
				for x in C(H):P=D*D%p;h=P*D%p;V.append((D,(D<<64)//p,P,(P<<64)//p,h,(h<<64)//p));D=D*l%p
				for G in C(0,L,U):
					for E in C(H):
						D,c,P,m,h,A5=V[E];W=F[G+E];Q=M(F[G+E+H],D,c);R=M(F[G+E+2*H],P,m);n=M(F[G+E+3*H],h,A5)
						if Q<0 or R<0 or n<0:return
						X=W+R;X=X-A if X>=A else X;Y=W+A-R;Y=Y-A if Y>=A else Y;Z=Q+n;Z=Z-A if Z>=A else Z;o=M(Q+A-n,u,A4)
						if o<0:return
						J=X+Z;J=J-A if J>=A else J;N=X+A-Z;N=N-A if N>=A else N;K=Y+o;K=K-A if K>=A else K;d=Y+A-o;d=d-A if d>=A else d;F[G+E],F[G+E+H],F[G+E+2*H],F[G+E+3*H]=J,K,N,d
			elif S==2:
				for x in C(H):V.append((D,(D<<64)//p));D=D*l%p
				for G in C(0,L,U):
					for E in C(H):
						D,c=V[E];y=F[G+E];q=M(F[G+E+H],D,c)
						if q<0:return
						J=y+q;J=J-A if J>=A else J;K=y+A-q;K=K-A if K>=A else K;F[G+E],F[G+E+H]=J,K
			else:
				for x in C(H):P=D*D%p;V.append((D,(D<<64)//p,P,(P<<64)//p));D=D*l%p
				for G in C(0,L,U):
					for E in C(H):
						D,c,P,m=V[E];W=F[G+E];Q=M(F[G+E+H],D,c);R=M(F[G+E+2*H],P,m)
						if Q<0 or R<0:return
						e=Q+R;e=e-A if e>=A else e;J=W+e;J=J-A if J>=A else J;z=M(Q,b,v);A0=M(R,k,w);A1=M(Q,k,w);A2=M(R,b,v)
						if I(z,A0,A1,A2)<0:return
						f=z+A0;f=f-A if f>=A else f;K=W+f;K=K-A if K>=A else K;g=A1+A2;g=g-A if g>=A else g;N=W+g;N=N-A if N>=A else N;F[G+E],F[G+E+H],F[G+E+2*H]=J,K,N
		if inv:A6=O(L,-1,p);return[A*A6%p for A in F]
		return[A%p for A in F]
	def AS(n_len):
		A=n_len;N=[g.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);P=[g.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);Q=[0]*A
		for E in C(A//2):
			for R in C(A//2):Q[E+R]+=N[E]*P[R]
		F=[]
		for B in NTT3_PRIMES:
			H=2
			while O(H,(B-1)//2,B)==1 or(B-1)%3==0 and O(H,(B-1)//3,B)==1:H+=1
			I=O(H,(B-1)//A,B);S=j(N,I,B,K);T=j(P,I,B,K)
			if S is G or T is G:return K
			X=[S[A]*T[A]%B for A in C(A)];U=j(X,I,B,J)
			if U is G:return K
			F.append(U)
		for E in C(A):
			V,Y,Z=F[0][E],F[1][E],F[2][E];a=(Y-V)%D*AO%D;W=V+a*M;b=(Z-W%L)%L*AP%L
			if W+b*M*D!=Q[E]:return K
		return J
	AT=AS(16)and AS(32);AU=B(NTT3_PRIMES)==3 and a(5*A<1<<63 and(A-1)%(1<<53)==0 and Ak(A)for A in NTT3_PRIMES)and R>(1<<52)*((1<<64)-1)**2 and AM and AN and h and AT;At=k and o and w and x and q and y and z and A9 and AF and AL and AU and A0==216 and A1==1 and A2==729 and AD<1e-10 and AE<1e-10;return W(ok=At,ord_r_p_12=k,h_irred_mod_p=o,g_rec_irred_mod_p6=w,tau_is_frob10=x,sigma_fixes_w_exact=q,chi_192bit_ok=y,f_rec_vanishes_at_inv_uw=z,gcd_r_p6_minus_1_is_1=AF,boot_identity_ok=AL,ntt3_primes_verified=AU,ntt3_montgomery_no_carry_ok=AM,ntt3_shoup_butterfly_ok=AN,ntt3_garner_crt_ok=h,ntt3_r4_r3_shoup_conv_ok=AT,ntt3_prod_bits=N(F(R),3),norm_w=A0,norm_f_lead=A1,norm_f_const=A2,mod_r_h_degs=A3,mod_r_g_degs=b,mod_r_f_degs=c,mod_r_crt_all_deg2_ok=A9,sigma_iso_err_Ga=AD,sigma_iso_err_Gb=AE)
def build_exact_int_geom(T4=G):
	D=T4
	if D is G:D=load_data()[Ab]
	P,L,B=D[AG],D['UMATS'],D['SMAT']
	def A(A,B):return[[H(A[D][C]*B[C][E]for C in C(6))for E in C(6)]for D in C(6)]
	def I(A):return[[A[C][B]for C in C(6)]for B in C(6)]
	M=1<<16;E=[[N(P[A][B]*M)for B in C(6)]for A in C(6)]
	for J in C(6):
		for O in C(J+1,6):E[O][J]=E[J][O]
	K=A(B,B);Q=A(I(B),A(E,B));R=A(I(K),A(E,K));F=[[E[A][B]+Q[A][B]+R[A][B]for B in C(6)]for A in C(6)];assert A(I(B),A(F,B))==F;S=[[[A(I(B),A(F,B))[D][C]-F[D][C]for C in C(6)]for D in C(6)]for B in L];return F,S,L,B,K,3*M
def verify_exhaustive_fd(R2=5e1):
	A6=load_data()[Ab];A7,Bj,Ag,Bk,Bl,A8=build_exact_int_geom(A6)
	def Ah(M):return p(p(M[A])for A in C(6))
	from math import sumprod as A2;Ai,B9=Ah(Bk),Ah(Bl);BA=p(Ah(A)for A in Ag)
	def A9(m,v):return A2(m[0],v),A2(m[1],v),A2(m[2],v),A2(m[3],v),A2(m[4],v),A2(m[5],v)
	def BB(Mat,v):
		D=0
		for A in C(6):
			B=v[A]
			if B:
				D+=Mat[A][A]*B*B
				for E in C(A+1,6):
					if v[E]:D+=2*Mat[A][E]*B*v[E]
		return D
	Aj=V(N(R2*A8));from fractions import Fraction as AL;from math import isqrt,lcm as BC;AA=[AL(0)]*6;s=[[AL(1 if A==B else 0)for B in C(6)]for A in C(6)]
	for P in C(6):
		h=AL(A7[P][P])-H(s[P][A]*s[P][A]*AA[A]for A in C(P));assert h>0;AA[P]=h
		for t in C(P+1,6):s[t][P]=(AL(A7[t][P])-H(s[t][A]*s[P][A]*AA[A]for A in C(P)))/h
	AM=[BC(*(s[B][A].denominator for B in C(A+1,6)))if A<5 else 1 for A in C(6)];Bm=[[V(s[B][A]*AM[A])for B in C(6)]for A in C(6)];BD=BC(*(AA[A].denominator*AM[A]**2 for A in C(6)));Bn=[V(AA[A]*(BD//AM[A]**2))for A in C(6)];AB,AN=[],[0]*6
	def BE(i,r):
		A=AM[i];D=Bn[i];B=H(Bm[i][A]*AN[A]for A in C(i+1,6));E=isqrt(r//D)
		for F in C((-B-E+A-1)//A,(-B+E)//A+1):
			AN[i]=F
			if i:BE(i-1,r-D*(F*A+B)**2)
			elif any(AN):AB.append(p(AN))
	BE(5,Aj*BD)
	def Bo(p):
		if(-p[0],-p[1],-p[2],-p[3],-p[4],-p[5])<p:return K
		for E in C(6):
			F=BB(Bj[E],p)
			if F<0:return K
			if F==0:
				D=A9(BA[E],p)
				for A in(D,A9(Ai,D),A9(B9,D)):
					G=-A[0],-A[1],-A[2],-A[3],-A[4],-A[5]
					if(G if G<A else A)<p:return K
		for I in(Ai,B9):
			B=A9(I,p);H=-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]
			if(H if H<B else B)<p:return K
		return J
	Bp=set(AB);Ak=set();AC=[]
	for AO in AB:
		if AO in Ak:continue
		Al=[AO];Am={AO};Ak.add(AO)
		while Al:
			Bq=Al.pop()
			for Br in BA+(Ai,):
				Y=A9(Br,Bq)
				for AD in(Y,(-Y[0],-Y[1],-Y[2],-Y[3],-Y[4],-Y[5])):
					if AD in Bp and AD not in Am:Am.add(AD);Ak.add(AD);Al.append(AD)
		AC.append(Am)
	An=Ao=Ap=0
	for Bs in AC:
		P=H(1 for A in Bs if Bo(A))
		if P==1:An+=1
		elif P==0:Ao+=1
		else:Ap+=P-1
	BF=E(U(A7[A][B]/M(A8)-A6[AG][A][B])for A in C(6)for B in C(6))
	def BG(a,b):
		B=[0]*11
		for D in C(6):
			for A in C(6):B[D+A]+=a[D]*b[A]
		for E in C(10,5,-1):
			F=B[E]
			for A in C(6):B[E-6+A]-=F*H_COEFFS[A]
		return B[:6]
	def Bt(p):
		B,A=[],list(p)
		for G in C(6):
			B.append(A)
			if G<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*H_COEFFS[F]
				A=D
		return H(B[A][A]for A in C(6))
	if _OHM_CACHE is G:is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	Bu=_OHM_CACHE;Bv=a(BG(ZK_NUM[A],ZK_NUM[B])==[3*H(Bu[A][B][C]*ZK_NUM[C][D]for C in C(6))for D in C(6)]for A in C(6)for B in C(6));Bw=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];Bx=[[H(Bw[A][B]*ZK_NUM[A][D]for A in C(6))for D in C(6)]for B in C(6)]==[[3 if A==B else 0 for B in C(6)]for A in C(6)];BH=AK([[Bt(BG(ZK_NUM[A],ZK_NUM[B]))//9 for B in C(6)]for A in C(6)])
	def u(a,p):
		A=[A%p for A in a]
		while B(A)>1 and A[-1]==0:A.pop()
		return A
	def AP(a,b):
		A=[0]*(B(a)+B(b)-1)
		for(C,D)in q(a):
			for(E,F)in q(b):A[C+E]+=D*F
		return A
	def Aq(a,b,p):
		a,b=u(a,p),u(b,p)
		while b!=[0]:
			A=a[:];D=O(b[-1],-1,p)
			while B(A)>=B(b)and A!=[0]:
				G=A[-1]*D%p;F=B(A)-B(b)
				for E in C(B(b)):A[F+E]=(A[F+E]-G*b[E])%p
				A=u(A,p)
			a,b=b,A
		D=O(a[-1],-1,p);return[A*D%p for A in a]
	Ar=[1,0,1,1];BI=AP(Ar,Ar);By=u(BI,2)==u(H_COEFFS,2)and Aq(Ar,[(H_COEFFS[A]-BI[A])//2 for A in C(7)],2)==[1];AQ=[14,6,18,1];AR=[6,1];BJ=AP(AP(AR,AR),AP(AR,AQ));Bz=u(BJ,19)==u(H_COEFFS,19)and Aq(AQ,[A*AQ[A]for A in C(1,4)],19)==[1]and H(AQ[A]*O(13,A,19)for A in C(4))%19!=0 and Aq(AR,[(H_COEFFS[A]-BJ[A])//19 for A in C(7)],19)==[1];As=Bv and Bx and BH==-2**9*19**2 and By and Bz;from decimal import Decimal as D,Context as BK,ROUND_FLOOR as B_,ROUND_CEILING as BL;k,i=BK(prec=55,rounding=B_),BK(prec=55,rounding=BL);l,d,Z,C0,Q,X,AS,BM=k.add,i.add,k.subtract,i.subtract,k.multiply,i.multiply,k.divide,i.divide;A=lambda x:(D(x),D(x));R=lambda a,b:(l(a[0],b[0]),d(a[1],b[1]));c=lambda a,b:(Z(a[0],b[1]),C0(a[1],b[0]));L=lambda a,b:(I(Q(A,B)for A in a for B in b),E(X(A,B)for A in a for B in b));e=lambda a:(D(0),E(X(a[0],a[0]),X(a[1],a[1])))if a[0]<=0<=a[1]else(Q(a[0],a[0]),X(a[1],a[1]))if a[0]>0 else(Q(a[1].copy_negate(),a[1].copy_negate()),X(a[0].copy_negate(),a[0].copy_negate()))
	def j(a,b):assert b[0]>0 or b[1]<0;return I(AS(A,B)for A in a for B in b),E(BM(A,B)for A in a for B in b)
	def AT(a):
		A,B=k.sqrt(a[0]),i.sqrt(a[1])
		while X(A,A)>a[0]:A=k.next_minus(A)
		while Q(B,B)<a[1]:B=i.next_plus(B)
		return A,B
	AE=D('1e-40');C1,C2=Z(D(1),AE),d(D(1),AE);BN=lambda a:(Z(k.ln(a[0]),AE),d(i.ln(a[1]),AE));BO=lambda a:(Q(k.exp(a[0]),C1),X(i.exp(a[1]),C2));BP=lambda a,b:(R(a[0],b[0]),R(a[1],b[1]));At=lambda a,b:(c(L(a[0],b[0]),L(a[1],b[1])),R(L(a[0],b[1]),L(a[1],b[0])));BQ=[D(A)for A in H_COEFFS];BR=[D(A*H_COEFFS[A])for A in C(1,7)];m=D('1e-40');v=[];Au=J
	for S in C(3):
		f,g=D(str(A6[z][S][1][0])),D(str(A6[z][S][1][1]))
		for _ in C(7):
			AF,n=BQ[6],D(0);w,x=BR[5],D(0)
			for F in C(5,-1,-1):AF,n=l(Z(Q(AF,f),Q(n,g)),BQ[F]),l(Q(AF,g),Q(n,f))
			for F in C(4,-1,-1):w,x=l(Z(Q(w,f),Q(x,g)),BR[F]),l(Q(w,g),Q(x,f))
			BS=l(Q(w,w),Q(x,x));f=Z(f,AS(l(Q(AF,w),Q(n,x)),BS));g=Z(g,AS(Z(Q(n,w),Q(AF,x)),BS))
		AU=(f,f),(g,g);b=[(A(0),A(0))]*7;b[0]=A(H_COEFFS[6]),A(0)
		for A3 in C(5,-1,-1):
			for F in C(6,0,-1):b[F]=BP(At(b[F],AU),b[F-1])
			b[0]=BP(At(b[0],AU),(A(H_COEFFS[A3]),A(0)))
		Av=AT(R(e(b[0][0]),e(b[0][1])))[1];Aw=X(m,m)
		for F in C(2,7):Av=d(Av,X(AT(R(e(b[F][0]),e(b[F][1])))[1],Aw));Aw=X(Aw,m)
		if not Av<Q(AT(R(e(b[1][0]),e(b[1][1])))[0],m):Au=K
		v.append(((Z(f,m),d(f,m)),(Z(g,m),d(g,m))))
	C3=a(A[1][0]>D('0.05')for A in v)and a(E(Z(v[A][0][0],v[B][0][0]).copy_abs(),Z(v[A][1][0],v[B][1][0]).copy_abs())>D('0.05')for A in C(3)for B in C(A+1,3));y=[]
	for AU in v:
		AV=[(A(1),A(0))]
		for _ in C(5):AV.append(At(AV[-1],AU))
		o=[]
		for F in C(6):
			A0,A1=A(0),A(0)
			for A3 in C(6):
				if ZK_NUM[F][A3]:AH=A(ZK_NUM[F][A3]);A0=R(A0,L(AH,AV[A3][0]));A1=R(A1,L(AH,AV[A3][1]))
			o.append((j(A0,A(3)),j(A1,A(3))))
		y.append(o)
	BT=j(A(str(A6[AG][0][0])),A(3));AW=[]
	for r in C(6):
		o=[]
		for S in C(6):
			Ax=A(0)
			for F in C(3):Ax=R(Ax,R(L(y[F][r][0],y[F][S][0]),L(y[F][r][1],y[F][S][1])))
			o.append(L(BT,Ax))
		AW.append(o)
	BU=A('0.88');AX=[[A(1 if B==C else 0)for C in C(6)]for B in C(6)];Ay=[A(0)]*6;BV=J
	for P in C(6):
		h=c(AW[P][P],BU)
		for F in C(P):h=c(h,L(e(AX[P][F]),Ay[F]))
		if h[0]<=0:BV=K;break
		Ay[P]=h
		for t in C(P+1,6):
			Az=AW[t][P]
			for F in C(P):Az=c(Az,L(L(AX[t][F],AX[P][F]),Ay[F]))
			AX[t][P]=j(Az,h)
	A_=A(0)
	for r in C(6):
		for S in C(6):A_=R(A_,e(c(j(A(A7[r][S]),A(A8)),AW[r][S])))
	AY=j(AT(A_),BU)[1];AI=A('1e-4');A4=[]
	for n in C(6):
		o=[]
		for S in C(3):
			A0,A1=A(0),A(0)
			for F in C(6):
				if Ag[n][F][0]:AH=A(Ag[n][F][0]);A0=R(A0,L(AH,y[S][F][0]));A1=R(A1,L(AH,y[S][F][1]))
			o.append(R(e(A0),e(A1)))
		A4.append(o)
	def BW(m):return R(c(L(m[0][0],c(L(m[1][1],m[2][2]),L(m[1][2],m[2][1]))),L(m[0][1],c(L(m[1][0],m[2][2]),L(m[1][2],m[2][0])))),L(m[0][2],c(L(m[1][0],m[2][1]),L(m[1][1],m[2][0]))))
	AZ=[]
	for r in C(6):
		for S in C(r+1,6):
			BX=[[c(A4[r][B],A(1))for B in C(3)],[c(A4[S][B],A(1))for B in C(3)],[A(1)]*3];B0=BW(BX)
			if B0[0]<=D('1e-20')and B0[1]>=D('-1e-20'):continue
			Y=[]
			for B1 in C(3):Aa=[A[:]for A in BX];Aa[0][B1]=Aa[1][B1]=AI[1].copy_negate(),AI[0].copy_negate();Aa[2][B1]=A(1);Y.append(j(BW(Aa),B0))
			if a(A[0]>0 for A in Y):
				BY=J
				for C4 in C(6):
					B2=A(0)
					for F in C(3):B2=R(B2,L(Y[F],c(A4[C4][F],A(1))))
					if B2[1]<Z(AI[0].copy_negate(),D('1e-20')):BY=K;break
				if BY:AZ.append(Y)
	B3=I(I(A[0]for A in A)for A in AZ);B4=BM(d(D(1),AI[1]),B3);C5=d(i.ln(B4),AE);Ac=[BN(A)for A in A4[0]];A5=[BN(A)for A in A4[2]];BZ=c(L(Ac[0],A5[1]),L(Ac[1],A5[0]));C6=E(A.copy_abs()for A in j(A5[1],BZ));C7=E(A.copy_abs()for A in j(A5[0],BZ));AJ=V(T(M(X(X(d(C6,C7),D(2)),C5))))+2;C8={(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)};B5=0;Ad=D('1e9')
	for Ba in C(-AJ,AJ+1):
		for Bb in C(-AJ,AJ+1):
			if(Ba,Bb)in C8:continue
			Bc=[BO(R(L(A(Ba),Ac[B]),L(A(Bb),A5[B])))for B in C(3)]
			if E(A[0]for A in Bc)>=B4:continue
			B5+=1
			for Y in AZ:
				Ae=A(0)
				for S in C(3):Ae=R(Ae,L(Y[S],c(Bc[S],A(1))))
				if Ae[0]<Ad:Ad=Ae[0]
	B6=D(0)
	for Bd in(D('-0.5'),D('0.5')):
		for Be in(D('-0.5'),D('0.5')):
			Af=A(0)
			for S in C(3):Af=R(Af,BO(R(L((Bd,Bd),Ac[S]),L((Be,Be),A5[S]))))
			if Af[1]>B6:B6=Af[1]
	Bf=X(X(BT[1],B6),D('1.01'));B7=Au and C3 and BV and B(AZ)==6 and AY<D('3.0e-5')and Q(AS(Z(D(1),AY),d(D(1),AY)),l(D(1),AI[0]))>D('1.00004')and B3>D('0.09')and B5==3 and Ad>D('0.40');Bg=V(X(Bf,D(A8)).to_integral_value(rounding=BL))
	def C9(vec):
		I=[H(vec[A]*ZK_NUM[A][B]for A in C(6))for B in C(6)];B,A=[],I[:]
		for J in C(6):
			B.append(A)
			if J<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*H_COEFFS[F]
				A=D
		G=U(AK([[B[C][A]for C in C(6)]for A in C(6)]));assert G%729==0;return G//729
	Bh=[A for A in AB if BB(A7,A)<=Bg];B8=[A for A in Bh if C9(A)==1];Bi=As and Bg<Aj and set(B8)=={(1,0,0,0,0,0),(-1,0,0,0,0,0)};return W(ok=An==B(AC)and Ao==0 and Ap==0 and B(AC)==382 and BF<1e-05 and As and B7 and Bi,zero_float_geom=J,sigma_inv_exact=J,max_order_dedekind_ok=As,disc_Oh=BH,exact_frac_enum_ok=J,certified_interval_ok=B7,rouche_roots_ok=Au,G_sym_scale=A8,G_sym_rel_err=M(f"{BF:.2e}"),unit_index1_proved=Bi,unit_box_R2_hi=N(M(Bf),4),unit_box_pts=B(Bh),unit_box_units=B(B8),roots_of_unity_exact=B(B8),global_hexagon_proof_ok=B7,eps_G_hi=N(M(AY),8),eps_inf=.0001,V_min_lo=N(M(B3),6),B_max_hi=N(M(B4),4),M_box_bound=AJ,inner_nonfacet_units=B5,min_nonfacet_gap_lo=N(M(Ad),6),R2=R2,T_lim_int=Aj,nonzero_pts=B(AB),total_orbits=B(AC),exact1=An,missed_orbits=Ao,duplicate_orbits=Ap)
def Q(log2x):C=log2x;B=C*L;return C-F(B)+F(A+A/B+2./(B*B))
def log2_U_z6(lf,lg):A=2.**Q(lf)/6.;B=2.**Q(lg)/6.;C=(2.**(.5*lf)/(.5*lf*L)+2.**(.5*lg)/(.5*lg*L))/6.;return F(A+B+C)
NTT3_PRIMES=161*(1<<53)+1,143*(1<<53)+1,140*(1<<53)+1
NTT3_SS49_PRIMES=2709*(1<<49)+1,2679*(1<<49)+1,2655*(1<<49)+1
NTT2_52_PRIMES=1352820*(1<<40)+1,1352670*(1<<40)+1
def AO(m,t=A,d=A):
	if m<=1:return 15e1*d
	if m>1<<56:return d*ntt3_F(m)if d>1 else 3.*ntt3_F(T(m/2.))+2e1*m
	A=E(2,T(F(m)));G=M(1<<A);sl=SS49_SL_SRT_ON;u4=152. if sl and A<=53 else u;L=44.2 if A>55 else 39.7 if A>53 else 28.27 if A>=5 else 29.85 if A>=3 else 30.5;B=t*L*G*A+d*((136. if A>55 else 133. if A>53 else 91.)*G+(u4*G if G>r else D))
	if sl and A<=49:od=A&1;B=I(B,G*(t*(27.5*A+16.*od)+d*(144.+(u4 if G>r else D))))
	if A>=3 and A-2<=54 and 3*(1<<A-2)>=m:
		H=3.*M(1<<A-2);C=A-2;u3=152. if sl and C<=51 else u;N=39.7 if C>51 else 28.27 if C>=5 else 29.85 if C>=3 else 30.5;B=I(B,t*N*H*C+d*((258. if C>51 else 181.)*H+(u3*H if H>r else D)))
		if sl and C<=49:od=C&1;B=I(B,H*(t*(27.5*C+16.*od+86.)+d*(144.+(u3 if H>r else D))))
	if A>=4 and A-3<=51 and 5*(1<<A-3)>=m:J=5.*M(1<<A-3);K=A-3;O=28.27 if K>=5 else 29.85 if K>=3 else 30.5;B=I(B,t*O*J*K+d*(212.*J+((152. if sl else u)*J if J>r else D)))
	return B
def ntt3_F(M_prod):return AO(T(E(M_prod,A)))
def BF(M_prod):return ntt3_F(M_prod)
def _kar_sb(n):return 6.*n*n+16.*n+2e1 if n<=16 else I(6.*n*n+16.*n+2e1,3.*_kar_sb((n+1)//2)+28.*n)
AP={}
def AQ(M_prod,two=K):
	O=two;G=T(E(M_prod,A));sl=bool(SS49_SL_SRT_ON);S=G,bool(O),sl;U=AP.get(S)
	if U is not None:return U
	V=E(1,T(G/2.));J=5./3. if O else A;D=2. if O else A;u4=152. if sl else u;C=AO(G,J,D)
	if V<=512:C=I(C,D*_kar_sb(V))
	if sl:
		P2=NTT3_SS49_PRIMES[0]*NTT3_SS49_PRIMES[1]
		for W in(52,50,48,46,44):
			H=T(G*64./W)
			if H<=1<<49 and H*((1<<W)-1)**2<P2:
				B=E(2,T(F(H)));P=16.*D*G;K=M(1<<B);od=B&1;C=I(C,2./3.*K*(J*(27.5*B+16.*od)+D*(144.+(u4 if K>r else .0)))+P)
				if B>=3 and 3*(1<<B-2)>=H:L=3.*M(1<<B-2);Q=B-2;od3=Q&1;C=I(C,2./3.*L*(J*(27.5*Q+16.*od3+86.)+D*(144.+(u4 if L>r else .0)))+P)
	X=NTT2_52_PRIMES[0]*NTT2_52_PRIMES[1]
	for W in(54,52,50,48,46,44):
		H=T(G*64./W)
		if H<=1<<40 and H*((1<<W)-1)**2<X:
			B=E(2,T(F(H)));P=16.*D*G;K=M(1<<B);Y=28.27 if B>=5 else 29.85 if B>=3 else 30.5;C=I(C,2./3.*J*Y*K*B+D*(48.*K+(u4*K if K>r else .0))+P)
			if B>=3 and 3*(1<<B-2)>=H:L=3.*M(1<<B-2);Q=B-2;Z=28.27 if Q>=5 else 29.85 if Q>=3 else 30.5;C=I(C,2./3.*J*Z*L*Q+D*(108.*L+(u4*L if L>r else .0))+P)
			if B>=4 and 5*(1<<B-3)>=H:N=5.*M(1<<B-3);R=B-3;a=28.27 if R>=5 else 29.85 if R>=3 else 30.5;C=I(C,2./3.*J*a*N*R+D*(129.*N+(u4*N if N>r else .0))+P)
	AP[S]=C;return C
def AR(M_prod):return AQ(M_prod,K)
def mul2_F(M_prod):return AQ(M_prod,J)
KH_SPLIT_CAP=.3
KH_F_CAP=.08
KH_G_CAP=.16
KH_FG_CAP=.2
def AS(lo,hi):return 1.000028*(2.**hi-(2.**lo if lo else 0))/L if lo==0 else 1.000028*2.**hi/L
def pbits(lo,hi,cap=G):A=lo;C=KH_SPLIT_CAP if cap is G else cap;B=.5*hi;F=AS(A,B)if not A or A<B else D;return F+C*AS(E(A,B)if A else B,hi)
AT={}
def AH(pb,leaf=9,L=G,c_leaf=AE,kg=1,kc=0):
	kg=kg if SS49_SL_SRT_ON else 1;kc=kc if(SS49_SL_SRT_ON and F0_CACHE_ON)else 0;J=c_leaf;D=leaf;K=T(pb/64.)
	if L is G:N=T(F((K+1)/(D*kg)));return I(AH(pb,D,A,J,kg,kc)for A in C(E(1,N-3),N+2))
	O=K,D,L,J,kg,kc,bool(SS49_SL_SRT_ON),bool(F0_CACHE_ON);A=AT.get(O)
	if A is not G:return A
	M=L+4;ls=D*kg;B=lambda j:ls*2**j;import stor_bound as _SB;cs_={j:v_ for j in C(L-kc+1,L+1)for v_ in(_SB.ntt_cached_spec(B(j)+M+2),)if v_ is not G}if kc else{};P=H(2**(L-A)*((cs_[A][0]if A in cs_ else AR(2*B(A-1)))+s*2*B(A-1))for A in C(1,L+1));Q=H(2**(L-A)*((cs_[A][1]if A in cs_ else AQ(B(A)+M,True))+2.*s*(B(A-1)+M))for A in C(1,L+1));sl=0.
	if kg>1:
		sz=[D]*kg;lv=[sz];ps_=0.
		while len(sz)>1:
			nx=[]
			for ix in C(0,len(sz),2):
				if ix+1<len(sz):a_,b_=sz[ix],sz[ix+1];ps_+=AR(a_+b_)+s*(a_+b_);nx.append(a_+b_)
				else:nx.append(sz[ix])
			lv.append(nx);sz=nx
		qs_=0.
		for li in C(len(lv)-1,0,-1):
			kd=lv[li-1]
			for ix in C(0,len(kd),2):
				if ix+1<len(kd):a_,b_=kd[ix],kd[ix+1];qs_+=AQ(a_+b_+M,True)+2.*s*(E(a_,b_)+M)
		sl=(ps_+qs_)/kg
	A=(P+Q+AX*AR(2*(E(K,B(L))+M)))/(kg*2**L)+sl+J;AT[O]=A;return A
def _det_mat(M):
	G=B(M);F=[A[:]for A in M];H=A
	for D in C(G):
		I=E(C(D,G),key=lambda r:U(F[r][D]))
		if I!=D:F[D],F[I]=F[I],F[D];H=-H
		J=F[D][D];H*=J
		for K in C(D+1,G):
			N=F[K][D]/J
			for L in C(D,G):F[K][L]-=N*F[D][L]
	return H
def EK(lf,lg,exc,nf=381.4,ng=464.3):
	O=log2_U_z6(lf,lg);E=[];bf=(2.**.05-2.**-.05)/L
	for(P,B)in((nf,lf),(ng,lg)):
		Q=P/B;R=V(N((B-2e1)*10))
		for S in C(R):I=2e1+S*.1;Fm=I+.05;J=kappa_rho(Q,Fm/B);E.append((2.**(O-Fm)*6.*J,J*bf/Fm))
	def T(e_val):
		def G(h):
			B=D;F=A-h
			for(G,H)in E:
				C=G*e_val*F
				if C<7e2:B+=H*A6(-C)
			return A-A6(-B)
		B=D
		for H in C(250):
			F=G(B)
			if U(F-B)<1e-11:return F
			B=F
		return B
	def K(e_val):
		C=e_val;F=T(C);G=C*(A-F);H=D
		for(I,J)in E:B=I*G;H+=J/I*(A-(A+B)*A6(-B)if B<7e2 else A)
		return F,G-H
	X,L_=K(exc);M,G=.01,A
	for Y in C(28):
		H=.5*(M+G)
		if K(H)[1]<=1e1*TEXC_REL:M=H
		else:G=H
	return W(h=X,exc_crit=G,surplus_u=L_,stalls=L_<=1e1*TEXC_REL)
Am={}
_DESC_CACHE={}
def EL(W_k,Rb,g00):
	K=W_k*A2(g00)/Rb;M=N=D;L=120
	for R in C(L):
		B=(R+.5)/L;O=5.*B**4/L;F=A2(E(D,A-B*B));N+=O*(32./35.)*F**7;P=D
		for S in C(4):
			G=-F-S/4.*K
			while G<F:
				H=E(-F,G);J=I(F,G+K)
				if J>H:Q=D if H<=D<=J else I(U(H),U(J));P+=(J-H)*E(D,A-B*B-Q*Q)**3
				G+=K
		M+=O*(P/4.)
	return M/N
def compute_ledger(track='bn254-gt-dlp',use_db=J,c_tail_z6=G,cap_scale=A,strict_per_owner=J,swar_probe=G,srt_g_cap=G):
	BG=srt_g_cap;BH=strict_per_owner;Ac=use_db;v=c_tail_z6;AE=swar_probe;l=cap_scale;Ad=load_data();K=Ad[CC];o=Ad[Ab];EM=Ad['filtsim_raw'];m,f,BI=OP['lf'],OP['lg'],OP['exc'];g,P,R,BJ=OP['p_min'],OP['p_cut'],OP['p_lat'],OP['lx2'];assert R==OP['p_mid']and BJ==f;A1,GD,BK=OP['slack'],OP['slack_b'],OP['w_sb']
	if v is G:v=OP['c_tail_z6']
	if AE is G:AE=D
	import v32_verify as AI;AJ=AI.get_ret2d_exact_w(sys.modules[__name__],pmin=g,B=f,odd=2,bstep=.25)if y else G;CI=G if y else AI.get_ret2d_u8(sys.modules[__name__],pmin=g,B=f,odd=2);CJ,BL=(AJ['get_rg_bin'],AJ['get_sf_bin'])if y else(CI['get_rg'],CI['get_sf_s0']);A6=AI.get_exact_23_classes();GE=A6['classes'];Ae=ALPHA_F_RAW+A6['ex_f_bits'];EN=ALPHA_G_RAW+A6['ex_g_bits'];EO=I(A,Ds/(K[AF]/M(K['n_in'])));AK=log2_U_z6(m,f);AL=AK+F(BI)+OP['margin'];AM=K['frac_reg'];EP=K['frac_reg_trunc'];CK=A/AM;AN=A/EP;CL=K['log2_V0']+F(AM);Z=K['n_in'];BM=K[B9];assert H(A[2]for A in BM)==K[AF]and H(A[1]for A in K[CB])==K[B8]and K[AF]+K[B8]==Z;p=rho_tab_1024();CM=B(p)-1;BN=A/m;CN=A/f;EQ=Dr/L;BO=[(B,C,A)for(B,C,A,D)in BM if A];CO={}
	for(ER,ES,ET)in BO:CO.setdefault(ES,[]).append((ER,ET))
	EU=B7(CO.items());CP=AD({A[0]for A in BO});CQ=AD({A[1]for A in BO});BP,CR,CS=A6['u_vf'],A6['u_vg'],A6['sparse_fg'];Af=B(BP);AO=A4.sumprod;from operator import itemgetter as EV;CT=[[]for A in C(Af)]
	for(EW,EX,EY)in CS:CT[EX].append((EW,EY))
	EZ=[(C,B7(A[0]for A in A),EV(*(A[1]for A in A))if B(A)>1 else A[0][1])for(C,A)in q(CT)if A]
	def CU(u,ln):
		if u<=A:return A
		E=u*1024.;B=V(E);I=p[B]+(E-B)*(p[B+1]-p[B])if B<CM else rho(u);D=u-A
		if D<=A:F=A
		else:G=D*1024.;C=V(G);F=p[C]+(G-C)*(p[C+1]-p[C])if C<CM else rho(D)
		H=I-EQ*F/ln;return H if H>1e-300 else 1e-300
	_B0=I(m,F0_B_MAX if F1_CASCADE_ON else 64.);_iB0=A/_B0;_f_tw=()
	if m>_B0:
		_de=(m-_B0)/8.;_ts=[_B0+(z_+.5)*_de for z_ in C(8)];_ws=[_de/t_ for t_ in _ts];_tw=list(zip(_ts,_ws))
		if F1_CASCADE_ON:
			_w2=[D]*15
			for i_ in C(8):
				for j_ in C(i_,8):_w2[i_+j_]+=(.5 if i_==j_ else A)*_ws[i_]*_ws[j_]
			_tw+=[(2.*_B0+(s_+A)*_de,_w2[s_])for s_ in C(15)];_de3=(m-_B0)/6.;_t3=[_B0+(z_+.5)*_de3 for z_ in C(6)];_w3=[_de3/t_ for t_ in _t3];_w3s=[D]*16
			for i_ in C(6):
				for j_ in C(i_,6):
					for k_ in C(j_,6):_w3s[i_+j_+k_]+=(A/6. if i_==j_==k_ else .5 if i_==j_ or j_==k_ else A)*_w3[i_]*_w3[j_]*_w3[k_]
			_tw+=[(3.*_B0+(s_+1.5)*_de3,_w3s[s_])for s_ in C(16)]
		_f_tw=B7(_tw)
	def _f_1lp(ln):
		if Ac:
			v_=CU(ln*_iB0,ln)
			if not _f_tw:return v_
			for t_,w_ in _f_tw:
				x_=ln-t_;u_=x_*_iB0
				if u_<=A:c_=A
				else:
					e_=u_*1024.;b_=V(e_);i_=p[b_]+(e_-b_)*(p[b_+1]-p[b_])if b_<CM else rho(u_);d_=u_-A
					if d_<=A:f_=A
					else:g_=d_*1024.;c0_=V(g_);f_=p[c0_]+(g_-c0_)*(p[c0_+1]-p[c0_])if c0_<CM else rho(d_)
					c_=i_-EQ*f_/x_;c_=c_ if c_>1e-300 else 1e-300
				v_+=w_*c_
			return I(CU(ln*BN,ln),v_)
		v_=rho(ln*_iB0)
		if not _f_tw:return v_
		for t_,w_ in _f_tw:v_+=w_*rho((ln-t_)*_iB0)
		return I(rho(ln*BN),v_)
	def AP(d):
		C=W=X=Y=a=D;H=48.*d;P=12.*d;k=.9986*EO;_fc={}
		def _gf(v_):
			r_=_fc.get(v_)
			if r_ is None:r_=_fc[v_]=_f_1lp(v_)
			return r_
		l={A:[_gf(A+H-B+Ae)for B in BP]for A in CP};b={};c={}
		for A in CQ:
			Q=A+P;J=[];K=[]
			for L in CR:
				e=A1-L
				if e<1e1:J.append(D);K.append(D);continue
				if y:R=CJ(Q,A1,L)
				else:m=I(484,E(10,T(Q-L)));R=CJ(m,e)
				S=Q-L+EN;f=(CU(S*CN,S)if Ac else rho(S*CN))*R;J.append(f);K.append(f*R)
			U=[D]*Af;V=[D]*Af
			for(M,N,G)in EZ:
				if isinstance(G,int):U[M]=N[0]*J[G];V[M]=N[0]*K[G]
				else:U[M]=AO(N,G(J));V[M]=AO(N,G(K))
			b[A]=U;c[A]=V
		for(A,n)in EU:
			o,p=b[A],c[A];q=A+P
			for(g,h)in n:i=l[g];B=AO(i,o);r=AO(i,p);s=r/B if B>D else D;B*=k;O=h*B;C+=O;W+=h*(B*B);X+=O*(g+H);Y+=O*q;a+=O*s
		j=C/Z;return CL+P+F(E(j,1e-300)),j,W/Z,X/C-CONTENT_BITS,Y/C,a/C
	A8,r=(-.46,-.30)if(Ac and F1_CASCADE_ON)else(-.36,-.28);AQ,A9=AP(A8)[0]-AL,AP(r)[0]-AL
	if AQ*A9>D:A8,r=-.75,-.02;AQ,A9=AP(A8)[0]-AL,AP(r)[0]-AL
	BQ=G
	for _ in C(9):
		Ag=r-A9*(r-A8)/(A9-AQ)if A9!=AQ else .5*(A8+r);BQ=AP(Ag);Ah=BQ[0]-AL
		if Ah<D:A8,AQ=Ag,Ah
		else:r,A9=Ag,Ah
		if U(Ah)<1e-10:break
	s=Ag;CV,BR,Ea,BS,BT,Eb=BQ;CW=A2(E(Ea-BR*BR,D)/Z)/E(BR,1e-300)/L;CX=A2((A-AM)/(K[CA]*AM))/L;BU=A2(CW*CW+CX*CX);CY=CL+12.*s;AR=2.**CY;t=o[AG];BV=o['GB'];GF=BV[0][0];Ec=_det_mat(t);Ed=_det_mat(BV);Ee=BV[0][0]/t[0][0];CZ=2.**s;AA=K['ra0']*CZ;AB=K['rb0_ga']*CZ;Ca=AB*A2(Ee);Ai=AA*A2(QA_MAX);Ef=Ca*A2(QB_MAX);Aj=A/6.*(pi**3/6.)*Ai**6/A2(Ec);Ak=.5*(pi**3/6.)*Ef**6/A2(Ed);S=Ak;i=Aj;BW=F(Aj);Cb=F(Ak);BX=t[0][0];Cc=[[t[A][B]-t[A][0]*t[0][B]/BX for B in C(1,6)]for A in C(1,6)];Eg=_det_mat(Cc);BY=2.*Ai/A2(BX);AS=A/6.*(8.*pi**2/15.)*Ai**5/A2(Eg);j=i/AS;O=B_A_SHELLS;Eh=[D,.45+SC_GUARD_DELTA,QA_MAX+SC_GUARD_DELTA];k=S/O;assert k+A<1<<51;Ei=1<<T(F(k+A));Cd=(BY+2.)*(2.*Ei)+k*4.;Ej=F(Cd);Ek=F(Ak*2.);Ce=E((2.**A/B for(D,A,B,C)in w if C=='ll'),default=D);Cf=E((2.**A/B for(D,A,B,C)in w if C==d),default=D);El=F(E(8.*(k+A)+32.*k+8.*Ce,48.*k+8.*(Cf+A))+8.25*S+Cd);Cg=F(E(8.*(k+A)+32.*k+8.*Ce,48.*k+8.*(Cf+A))+8.25*S);Al=t[0][0]/3.;Ch=E(U(BA(A,B))for(A,B)in o['EMB_W']);BZ=1.00003;Em=BZ*AA*AA/Al;En=BZ*AB*AB/Al;Eo=6.*F(E(H(D*(B*Em)**C*((A-B)*En)**(4-C)for(C,D)in q((3.,14.072,19.9,7.349,A)))for B in(A/5e2 for A in C(501))))-24.*F(3.);Ep=6.*F(BZ*E(((U_BN254+1)*Ch+2.)*(AA*AA*QA_MAX/Al),AB*AB*QB_MAX/Al)/3.);Ba=j/BK+A;Eq=0;Er=T(Ba*BK/j*1.005*1e3)/1e3;Bb=W(cr2=Ba*BK/j,sb_row=Ba,max_sb=Eq,frac_reg_analytic=.6586);_b0f=I(m,F0_B_MAX if F1_CASCADE_ON else 64.);_pbf0=pbits(0,_b0f,KH_F_CAP);_sl=SS49_SL_SRT_ON;Ci=AH(_pbf0,leaf=7,L=46 if _sl else(50 if F1_CASCADE_ON else 51),kg=18 if _sl else 1,kc=36);Cj=AH(_pbf0,leaf=6,L=46 if _sl else(50 if F1_CASCADE_ON else 51),kg=21 if _sl else 1,kc=36);_pbf1=(pbits(0,m,KH_F_CAP)-_pbf0)/F1_SHARDS if F1_CASCADE_ON else D;_F1_3=F1_SHARDS*AH(_pbf1,leaf=3,L=48 if _sl else 51,kg=21 if _sl else 1,kc=10)if F1_CASCADE_ON else D;_F1_4=F1_SHARDS*AH(_pbf1,leaf=4,L=47 if _sl else 50,kg=31 if _sl else 1,kc=10)if F1_CASCADE_ON else D;Ck=AH(pbits(0,g,KH_G_CAP if BG is G else BG),leaf=8,L=8 if BG is G else G,c_leaf=C_SRT_G_LEAF);Cl=Ci+64.,E6+E7;Es=Cj+64.;Cm=K[CB];Bc=Bd=Cn=D;An=0;Et={B:[I(A,E8*rho((B+48.*s-C+Ae)*BN))for C in BP]for B in CP}
	def _mv1_f1(ln_eff):
		if not F1_CASCADE_ON:return D
		c_=D;mv_=2./(_b0f*L)
		for(lo_,hi_,cf_)in((2.*_b0f,2.*m,_F1_3+4e3),(3.*_b0f,3.*m,_F1_4+4e3)):
			t_=lo_;pr_=D
			while t_<hi_-1e-9:dt_=I(A,hi_-t_);pr_+=dt_*mv_*I(A,E8*rho((ln_eff-(t_+dt_))/_b0f));t_+=dt_
			c_+=pr_*cf_
		return c_
	_F1t={B:[_mv1_f1(B+48.*s-C+Ae)for C in BP]for B in CP};Co={}
	for Ao in CQ:
		Cp=Ao+12.*s;Cq=[];Be=[]
		for Bf in CR:
			if y:Cr,Cs=BL(Cp,A1,Bf)
			else:Eu=I(484,E(10,A5(Cp-Bf)));Cr,Cs=BL(Eu,A1-Bf)
			Cq.append(Cr);Be.append(Cs)
		AT=AU=D;Ap=[D]*Af
		for(Bg,Ev,Bh)in CS:AT+=Bg*Cq[Bh];AU+=Bg*Be[Bh];Ap[Ev]+=Bg*Be[Bh]
		Co[Ao]=AT,AU,Ap
	for(Ct,Ao,AV,GG)in BM:
		An+=AV
		if not AV:continue
		AT,AU,Ap=Co[Ao];Ew=Es if F0_67_ON and Ct+48.*s+1.<=384. else Cl[0];Ex=AT*(C_NORM_G+Ck)+AU*(C_NORM_F+Ew)+AO(_F1t[Ct],Ap)+AO(Et[Ct],Ap)*Cl[1];Bc+=AV*Ex;Bd+=AV*AT;Cn+=AV*AU
	Aq=0;Bi=Cu=D
	for(Cv,Bj)in Cm:
		Aq+=Bj
		if y:Bk=AJ['get_sf_nonprim'](Cv+12.*s,A1)
		else:Ey=I(484,E(20,V(A5(Cv+12.*s))));Bk,_=BL(Ey,A1+A)
		Bi+=Bj*(Bk*C_NORM_G);Cu+=Bj*Bk
	assert An==K[AF]and Aq==K[B8]and An+Aq==Z;Bc+=Bi;Bd+=Cu;Bl=Bd/Z;Cw=Bc/Z+64.*Bl;Ez=Bi/Z;E_=Cn/Z;F0=C_HIT_LO if BH else 1.8;Cx=A0*(2.**Q(P_B1_SPLIT)-2.**Q(g));Cy=A0*(2.**Q(P)-2.**Q(P_B1_SPLIT));Cz=A0*(2.**Q(R)-2.**Q(P));F1=Cx+Cy+Cz;Bm=[QA_MAX,I(QA_MAX,A-Eh[1]+SC_GUARD_DELTA)];GH=H(i*(Bm[A]/QA_MAX)**3 for A in C(O));C_=H(AS*(Bm[A]/QA_MAX)**2.5 for A in C(O));D0=AN*S_B1A_SEC;F2=AN*S_B1B_SEC;F3=AN;D1=AN*S_SC_SEC;F4=AN*Dw;F5=C_B1_ROW+2.+C_B1_ROW_RUN*RUNS_B1A_SEC;F6=C_B1_ROW+2.+C_B1_ROW_RUN*RUNS_B1B_SEC;F7=C_SB_ENTER_X4+C_B1_ROW_RUN*E(D,Dx-A);F8=AI.b1_delta_save_per_cell(sys.modules[__name__],D0,g)if BH else D;D2=(_WKF*B1_PREF_COV*(D0*A7(P_B1_SPLIT/g)+F2*A7(P/P_B1_SPLIT))+F3*A7(R/P))*(F0*1.004+.06)+(Cx*i*F5+Cy*i*F6+Cz*i*C_B1C_ROW+F1*C_*28.)/AR-F8;F9=D;assert not w or w[0][0]==P and w[-1][1]==R;Bn=Bo=D3=Bp=Bq=D4=Ar=D
	for(As,At,n,Au)in w:
		AW=A0*(2.**Q(At)-2.**Q(As));FA=EL(n,Ai,BX)*F4
		for FB in C(O):D5=A2(Bm[FB]/QA_MAX);FC=j*D5;FD=AS*D5**5;D6=FC/M(n)+A;Bp+=AW*FD*(D6*F7 if Au==d else D6*Dt+Du)/AR
		FE=I(j,2.*n);FF=E(D,j-2.*n);FG=1.005*n;FH=C_B2_INT_X4 if Au==d else DA+BC;D7=I(A,2.*n/BY);Av=A-(A-D7*D7)**2.5;FI=(A-Av)*C_B2_BND1_HIT+Av*C_B2_BND_HIT+BC;FJ=(A-Av)*C_B2_BND1_MISS+Av*C_B2_BND_MISS+BC;FK=(FF*FH+FE*FI+FG*FJ)/j;Bq+=FA*A7(At/As)*FK;Bn+=AW;Bo+=AW;D8=A0*.5*(2.**(2.*At)/(2.*At*L-A)-2.**(2.*As)/(2.*As*L-A));FL=C_LIST_B2 if Au==d else Dy;FM=D_ if Au==d else E0;D4+=.5*AW*S*FL+O*BB*FM*(D8/n);Ar+=B2_PREFIX_MULT*2.*(8.*(S+O*BB)*(.5*AW)+O*BB*8.*(D8/n))
	FN=Bo;D9=A7(BJ/R);DC=(C_LAT_LEAF+PT_FB_EXC if PT_ON else BD+C_LAT_APPLY)+(AE if AE else D);DD=D9*DC*CK+DF;DE=2.*KH_G_CAP*(2.**Q(BJ)-2.**Q(R));DG=DE*(C_LAT_LLL+C_LAT_EXC+(PT_CERT_IR+PT_BUILD_IR if PT_ON else D))/AR;DH=1.05*D1*(C_SCAN_G8+(DB-1)*(C_SCAN_ZERO-C_SCAN_G8)/j)+1024.*Bl*1.05*D1;DI=D2+D3+Bp+Bq+DD+DG+DH+Cw;FO=F(AR*DI*OP['work_allow']/h);DJ=A0*.5*(2.**Q(P)-2.**Q(g));DK=A0*.5*(2.**Q(R)-2.**Q(P));Br=A0*.5*2.**(2.*P_B1_SPLIT)/(2.*P_B1_SPLIT*L-A);Bs=A0*.5*(2.**(2.*P)/(2.*P*L-A)-2.**(2.*P_B1_SPLIT)/(2.*P_B1_SPLIT*L-A));Bt=A0*.5*(2.**(2.*R)/(2.*R*L-A)-2.**(2.*P)/(2.*P*L-A));FP=(DJ+A)*(C_LIST_B1*S*x)+(DK+A)*(C_LIST_B1*S)+Dz*((Br*O*N_SEC_B1A*K_RAD_B1A+Bs*O*N_SEC_B1B*K_RAD_B1B)*CF+Bt*O);Aw=8.*S*DJ*x+8.*(Br*O*N_SEC_B1A*K_RAD_B1A+Bs*O*N_SEC_B1B*K_RAD_B1B)*CF;Ax=8.*S*DK+16.*Bt*O;FQ=C_LIST_B1;FR=M(79151674016786875);FS=M(0x182dba2118d3140c);DL=Aj*(A+SC_GUARD_DELTA)**3;Bu=Ak*(A+SC_GUARD_DELTA)**3;import stor_bound as AX;b=AX.main();assert b['ok'];u=M(AX.Y);DM=M(AX.N_B);Bv=M(AX.N_SC);FT=DL*(1e3+12.*F(DL))+Bu*(1e3+12.*F(Bu))+2.*FR+3.*FS+16.*M(1<<37)+16.*M(1<<27)+5e1*(6.*Bu+8.*i)+2e1*S+1.035*(u+DM)*S+128.*i+u*(4.4*i+8.4*C_)+128.*u*Bv;FU=F((FP+D4+FT)/h);FV=2.**b['score_rows_total_log2'];FW=2.**b[C6];DN=V(T(FW/E2));assert DN<1<<26;FX=b[C6];GI=2.**b[C9];FY=b[C9];DO=18.*S+256.*2.**R;DP=2.**b['SB1_log2'];assert 7.*DP<=.5*i;DQ=F(BE+E(2.**Cg,M(1<<57))+1072.*DP);assert DO<M(1<<57);DR=64.*S+65536.*2.**P+8.*2.**R;DT=448.*(Br*8.*N_SEC_B1A+Bs*8.*N_SEC_B1B)+56.*Bt*O if EB else D;DU=AD({g,P_B1_SPLIT,P,R}|{(A-.5)/.325 for A in C(6,22)if g<(A-.5)/.325<R});DV=H(E(1,T((8.*S*A0*.5*(2.**Q(B)-2.**Q(C))*(8. if B<=P else A)+8.*(A0*.5*(2.**(2.*B)/(2.*B*L-A)-2.**(2.*C)/(2.*C*L-A)))*O*(N_SEC_B1A*K_RAD_B1A*8. if B<=P_B1_SPLIT else N_SEC_B1B*K_RAD_B1B*8. if B<=P else 2.)+56.*(A0*.5*(2.**(2.*B)/(2.*B*L-A)-2.**(2.*C)/(2.*C*L-A)))*(64.*N_SEC_B1A if B<=P_B1_SPLIT else 64.*N_SEC_B1B if B<=P else O))/BE))for(C,B)in zip(DU[:-1],DU[1:]));assert DV<=AX.Y;assert(Aw*8/x+Ax+Ar+DT)/u+DR<BE;assert DQ<=b['list_node_log2'];GJ=6;DW=b['machine_total_log2'];FZ=DW;Fa=b;Fb=H(51e1*E(U(BA(o[z][B][A][0],o[z][B][A][1]))for B in C(3))for A in C(6));Fc=H((1022. if A==1 else 51e1)*E(U(BA(o[z][B][A][0],o[z][B][A][1]))for B in C(3))for A in C(6));Fd=6.*F(U_BN254*Ch*Fb**2+Fc**2);Fe=V(A5(Fd/R));DX=A2(E(H((.5 if A>>B&1 else-.5)*Cc[B][D]*(.5 if A>>D&1 else-.5)for B in C(5)for D in C(5))for A in C(32)));Ff=2.*AS*(1.0015+DX/Ca)**5
	def Fg(x):
		if B(x)>=12:C,D,E,F,G,H=x[6],x[7],x[8],x[9],x[10],x[11];assert U(C+(D+E+F+G)/H-A)<.0005;return C*C_UNIT_5+(D*2.*C_UNIT_5+E*3.*C_UNIT_5+F*4.*C_UNIT_5+G*C_GEN_1)/H
		if B(x)==8:return x[7]
		return x[6]*C_UNIT_5+(A-x[6])*C_GEN_1
	def Fh(key):
		F=EM[key];A=B(F)
		def C(idx):B=[A[idx]for A in F];C=H(B)/A;G=H((A-C)**2 for A in B)/(A-1)if A>1 else D;return C,A2(G/A),E(B)
		K,L,M=C(1);N,O,P=C(2);Q,G,Y=C(3);R,G,S=C(4);T,G,G=C(5);U,G,G=C(6);J=[Fg(A)for A in F];V=H(J)/A;X=I(A[14]for A in F)if B(F[0])>=15 else 0;Z_=H(A[14]for A in F)/(A*2.**int(key.rsplit('_',1)[1]))if B(F[0])>=15 else D;ZL=a(B(A)>=14 and A[12]==0 and A[13]==0 for A in F);return W(n=A,N_sw_U=K,N_sw_se=L,N_sw_max=M,N_l_U=N,N_l_se=O,N_l_max=P,ncols_U=Z_,zero_loss=ZL,k5_ev=Q,k5_exp=V,k5_exp_max=E(J),tab_r=R,tab_r_max=S,unit_frac=T,exp_unit=U,min_ncols=X)
	Fi='m184_z6_67.00_66.50_e0.1200_W21_';AY=[Fh(f"{Fi}{A}")for A in C(24,30)];assert a(A['n']>=4 and A['zero_loss']for A in AY);Fn,Fo,AJ,Fp,Fq_,Ay=AY;Az=NC27*l if LLA_ON else NU_SW_CAP*l;DY=Az if LLA_ON else NU_L_CAP*l;A_=K5_CAP*(K5_LLA if LLA_ON else A);B0=TAB_R_CAP;Bw=NU_L_CAP/NU_SW_CAP;DZ=AK+F(Az);B1=AK+F(DY);B2=5;B3=(NU_SW_CAP*l/Az*(2.*W_ROW*A_*B0+v+(Dv if LA_MONT4_ON else 286.))+2.*v)/Bw if LLA_ON else(W_ROW*A_*B0+v)/Bw
	def Da(lN,m,n):return(A+CH)*(2.**lN+(0 if LLA_ON else B2))*(A/m+A/n)+6.
	def Fq(lN_cap,m,n):A=Da(lN_cap,m,n);B=m+n;return F(4.*B**3*T(F(A))*(BF(18.*A)+64e1*A)/h)
	X=G
	for c in(256,384,512,640,768,1024,1536,2048):
		for Y in(24,32,40,48,64):
			AZ=2.**B1;Db=Da(B1,c,Y);Bx=AZ*(A/c+A/Y);Fr=Db/Bx;Fs=E(Bx,(A+CH)*(AZ+(0 if LLA_ON else B2))/Y+4.)/Bx;Ft=(B3+DS)*(Y/c+A)*Fr+(A/c+A/Y)*(B3+(B2*EE+(Y-B2)*EF)+CG)*Fs;Fu=(c+Y)*CG;Dc=F((AZ*AZ*Ft+AZ*Fu+EG+EH+EI+EJ+2.**20)/h);Dd=Fq(B1,c,Y);De=F(2.**Dc+2.**Dd)
			if X is G or De<X['both']:B4=2.**DZ;By=T(Y/8.);Df=NU_SW_CAP*l*2.**AK;Dg=B4*(256.*By+256.*By)+(2.*Df*W_ROW*16.+Df*(8.+Y*32.)if LLA_ON else B4*W_ROW*16.)+2.**55.04*By+65.*2.**53;Dh=(3.*(c+Y)*c+c*Y)*Db*32.;Fv=F(Dg+Dh);X=W(la=Dc,gen=Dd,both=De,m=c,n=Y,mem_1own=Fv,spmv_mem_log2=F(Dg),pm_basis_mem_log2=F(Dh),log2_N_cap=B1,log2_Ns_cap=DZ,c_prod=B3)
	Bz=m,f,BI
	if Bz not in Am:Am[Bz]=EK(m,f,BI,nf=BS,ng=BT)
	B_=Am[Bz];Di=CV-2.25*BU;C0=N(Di,3),N(B_['h'],6),m,f,A3.CT_CUT,A3.CT_CUT_G,A3.SPLIT_CUT_ON,A3.BOUND_CELL_Q2_ON,A3.G_HI_ONE_ON,A3.BOT_R,A3.SIEVE_HIT,A3.BOOT_SG_ON,A3.BOOT_3GATE_ON,A3.BOOT_2GATE_ON,bool(SS49_SL_SRT_ON),bool(F0_CACHE_ON),bool(SPLIT_EXACT_ON),A3.D1_6D6D_ON,A3.AX,A3.BOT_SUBBINS_ON,A3.KNAP_SC_ON,A3.BOOT_KM,A3.BOOT_TAU2,A3.SCAN,A3.ZERO,A3.PAIR_SETUP,A3.FIX_LLL,A3.IDEAL,A3.OMEGA_BITS,A3.BOT_LAM_SCALE,A3.DAG_SURV_X
	if C0 not in _DESC_CACHE:
		import gc as _gc;AI.A4.clear();del CJ,BL;_gc.collect()
		_DESC_CACHE[C0]=A3.evaluate_descent(Ad[CD],rho,BF,AH,pbits,log2_rels=Di,peel_h=B_['h'],nf_main=BS,ng_main=BT,lf_main=m,lg_main=f)
	C1=_DESC_CACHE[C0];Aa=CV+2.25*BU;AC=F(h);B5=E(m,f);Fw=(F(2.**Aa*6e3+2.**BW*2e2+2.**Cb*2e2)if CANON_EXACT_ON else BW+42.8)-AC;C2=R_BN254.bit_length();Fx=1695744+2**17+147456+184320+49152;Fy=92160+2**15+36864+46080+12288;Dj=A3.Bv((R_BN254*R_BN254).bit_length())[0];Fz=24*(2*(R_BN254*R_BN254).bit_length())*(6.*Dj+4e2)+12*(2*C2)*Dj+1e6;F_=Aa+F(Fz if SM_CRT_ON else 48*C2*Fx+12*C2*Fy)-AC;_f_fl=((18<<46)*Ci+((21<<46)*Cj if F0_67_ON else D)+((21<<48)*_F1_3+(31<<47)*_F1_4 if F1_CASCADE_ON else D))if _sl else((1<<50)*(Ci+(Cj if F0_67_ON else D))+((1<<51)*_F1_3+(1<<50)*_F1_4 if F1_CASCADE_ON else D));G0=F(2.**53+(PT_GLOBAL_IR if PT_ON else D)+64.*Bv+8.*Bv*6e3+2.**(Aa+30.4)+2.**(Aa+14.)+(2.**58 if LLA_ON else D)+8.*Bv*5e1+D9*CK*AR/2041.*28.+DM*(257552.+8192.*Ck)+_f_fl)-AC;G1=F(1.25506*2.**B5/(B5*L));G2=G1+23.4-AC;G3=AI.split_ntt3_parts(sys.modules[__name__],2.**Aa,m,f);Dk=F(G3['total_ir'])-AC+A;G4=T(B5-6.+.53);G5=H(2.**(B5-6.+.53-A-1)*(BF(2.**(A+1))+3.*2.**(A+1))for A in C(G4));G6=F(2.*G5)-AC;C3=W(collection=FO,chi_setup=65.712288,la=X['la'],gen=X['gen'],lists=FU,two_logs=C1['two_log'],canon=Fw,sm=F_,misc=G0,fb=G2,split=Dk,gtree=G6,cert=50.000001,verify=11.000001,wrapper=53.712288)
	if track=='bn254-pairing-inversion':C3['output']=F(G2_OUTPUT_BOUND/h)
	C4=F(H(2.**A for A in C3.values()));B4=T(2.**X[C8]);G7=2.**C4/2.**ED;Dl=W(main_matrix=(5. if LLA_ON else 4.)*B4/2.**64,filt_cap_h3_given_H3=EC,split_abort=2.**Dk/(2.**E9-2.**E3/h),descent_wald_retry=D,descent_node_abort=D,descent_repeat_ideal=D,unified_run_meter=G7,storage_cap_abort=E5,miller_rabin_64r=2.**69*2.**-128.,group_order_boot_and_sm=(8.+2.*(C1['e_trials_per_log']or D))/R_BN254,numerical_pure_int=D);Dm=A-H(Dl.values());Dn=f"{I(A5(Dm*1e6)/1e6,EA):.6f}";C5=e(Dn);B6=V(-(-(e(39,100)*2**64)//C5));G8=e(B6,2**64)*C5>=e(39,100);G9=e(B6-1,2**64)*C5<e(39,100);Do=T(C4*1e9)/1e9;Dp=F(A+M(e(B6,2**64))*2.**Do);Dq=T(Dp*1e9);GA=f"{Dq/1e9:.9f}";GB=a(AY[B][A]>AY[B+1][A]for A in('N_sw_U','N_l_U','ncols_U','N_sw_max')for B in C(5))and a(A['zero_loss']for A in AY);GC=Ay['N_sw_max']<NU_SW_CAP*l and Ay['N_l_max']<NU_L_CAP*l and Ay['k5_exp_max']<A_ and E(A['tab_r_max']for A in AY)<B0;return W(track=track,use_db=Ac,c_tail_z6=v,cap_scale=l,strict_per_owner=BH,swar_probe=AE,op=OP,pt=W(on=PT_ON,pt_fb_exc=PT_FB_EXC if PT_ON else D,pt_global_ir=PT_GLOBAL_IR if PT_ON else D,c_lat_use=DC,c_lat_emit=C_LAT_EMIT if PT_ON else BD,c_lat_apply=C_LAT_APPLY,c_lat_leaf=C_LAT_LEAF if PT_ON else BD+C_LAT_APPLY,cert_ir=PT_CERT_IR if PT_ON else D,build_ir=PT_BUILD_IR if PT_ON else D,build_ir_log2=F(PT_BUILD_IR),n_orb_lat=DE,lat_lll_c_per_orbit=C_LAT_LLL+C_LAT_EXC+(PT_CERT_IR+PT_BUILD_IR if PT_ON else D)),pool=W(n_total=K[CA],n_in=Z,n_prim_in=K[AF],frac_reg=AM,frac_reg_analytic=Bb['frac_reg_analytic']),geometry=W(log2_U=AK,log2_V=CY,se_bits=BU,log2_Vb=Cb,log2_Na=BW,log2_Na_shell=F(Aj/O),log2_N5=F(AS),L_b_avg=j,L_max=BY,Ra=N(AA,2),Rb_GA=N(AB,2),sb_row=Bb['sb_row'],max_sb=Bb['max_sb'],cr2_tight=Er,p_occ_b2=Bo/E(Bn,A),p_ent_b2=FN/E(Bn,A),nf_rel=BS,ng_rel=BT,r_g=Eb,sf=Bl,s0=E_,score_arena_log2=Ej,vb_score_log2=Ek,b0_blocks=O,n_sc_nodes_exp=E1,sc_block_exp=CE,sc_w_subband=E4,sc_guard_delta=SC_GUARD_DELTA,stor_bound=Fa,live_score_total_log2=N(F(FV),4),cs_blocks_max=DN,lat_8b_direct_ptr=J,delta5_blichfeldt=N(DX,6),n5_disc_ub_log2=N(F(Ff),4),list_1node_ram_log2=DQ,b1_lists_log2=N(F((Aw+Ax)/u),4),lists_8x_log2=N(F((Aw*8/x+Ax+Ar)/u),4),lists_node_max_log2=N(F((Aw*8/x+Ax+Ar+DT)/u+DR),4),b1_band_shards_total=DV,b1_build_scratch_log2=N(F(DO),4),emit_1own_ram_log2=FY,score_1node_ram_log2=FX,det_max_pf_lat=Fe,b2_1p_ram_log2=El,b2_build_1p_ram_log2=Cg,avg_b2_list_ir=N(FQ,3),ram_log2=DW,peak_global_ram_cap_log2=FZ,sup_nf_bits=N(Eo,2),sup_ng_bits=N(Ep,2)),per_cell=W(total=DI,rep_b0=F9,rep_lo=D2,probe=D3,occ_sb=Bp,hi_ap=Bq,lat_b2=DD,lat_lll=DG,scan_zero=DH,cof=Cw,cof_nonprim=N(Ez,6),n_prim_exact=An,n_nonprim_exact=Aq,nonprim_bins_n=B(Cm)),la=W(bw=[X['m'],X['n']],log2_N_cap=X['log2_N_cap'],log2_Ns_cap=X[C8],W_row=W_ROW,nu_sw_cap=Az,nu_l_cap=DY,k5_cap=A_,tab_r_cap=B0,pf_rl_cap=Bw,c_prod=B3,spmv_mem_log2=N(X['spmv_mem_log2'],4),pm_basis_mem_log2=N(X['pm_basis_mem_log2'],4),mem_1own_log2=X[C7],fits_1own=X[C7]<64.,h3_mode='fixed_instance_deterministic_4cap',ladder_all4_monotonic=GB,all_runs_29_below_4caps=GC,filtsim_cur24=Fn,filtsim_cur25=Fo,filtsim_cur26=AJ,filtsim_cur27=Fp,filtsim_cur28=Fq_,filtsim_cur29=Ay,peel=B_),descent=C1,rows=C3,trim_ir_log2=58. if LLA_ON else .0,exp_run=C4,exp_run_decl=f"{Do:.9f}",fail_terms=Dl,succ_exact=Dm,succ_decl=Dn,K_gate=B6,gate_passes=G8,gate_prev_fails=G9,claim_exact=Dp,claim_decl=GA,score_numerator=str(Dq))
_OH_U=(1,-1,-1,-1,1,0),(-1,1,1,1,0,0),(1,1,0,1,-1,0),(0,0,1,0,0,1),(-1,0,0,0,0,1),(1,0,0,-1,0,-1),(0,-1,0,-1,1,0),(1,0,0,0,1,-1),(0,1,1,1,0,1),(-3,0,2,1,0,1),(0,1,0,0,0,0),(1,0,-1,0,0,0),(-1,2,2,1,0,1),(-1,0,0,1,0,2),(-1,-1,-1,0,-1,1)
_OHM_CACHE=G
c=G
def AK(m):
	B=[A[:]for A in m];H=1;D=1
	for A in C(6):
		if B[A][A]==0:
			for E in C(A+1,6):
				if B[E][A]:B[A],B[E]=B[E],B[A];D=-D;break
			else:return 0
		I=B[A][A];J=B[A]
		for K in C(A+1,6):
			F=B[K];L=F[A]
			for G in C(A+1,6):F[G]=(F[G]*I-L*J[G])//H
		H=I
	return D*B[5][5]
def is_ideal_primitive_oh(a,b):
	if A4.gcd(*a,*b)>1:return K
	global _OHM_CACHE,c
	if c is G:
		if _OHM_CACHE is G:
			F=[[[1 if B==A else 0 for B in C(6)]for A in C(6)]for A in C(6)];Q=0
			for E in C(1,6):
				F[E][0]=F[0][E]
				for R in C(E,6):F[E][R]=F[R][E]=_OH_U[Q];Q+=1
			_OHM_CACHE=F
		F=_OHM_CACHE;c=[[[F[C][A][B]for C in C(6)]for B in C(6)]for A in C(6)]
	S=c;T=A4.sumprod;O=[[T(a,S[A][B])for B in C(6)]for A in C(6)];P=[[T(b,S[A][B])for B in C(6)]for A in C(6)];N=A4.gcd(AK(O),AK(P))
	if N==1:return J
	A=[[A%N for A in A]for A in O+P]+[[N if B==A else 0 for B in C(6)]for A in C(6)]if N else O+P;X=B(A);L=0
	for H in C(6):
		while J:
			M=[B for B in C(L,X)if A[B][H]]
			if not M:return K
			if B(M)==1:
				D=M[0]
				if D!=L:A[L],A[D]=A[D],A[L]
				if U(A[L][H])!=1:return K
				L+=1;break
			D=I(M,key=lambda i:U(A[i][H]))
			if A[D][H]<0:A[D]=[-A for A in A[D]]
			Y=A[D][H];Z=A[D]
			for E in M:
				if E==D:continue
				V=A[E];d=V[H]//Y
				for W in C(H,6):V[W]-=d*Z[W]
	return J