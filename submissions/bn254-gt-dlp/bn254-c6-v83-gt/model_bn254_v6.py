import functools
Bs='mem_1own'
Br='log2_Ns_cap'
Bq='emitter_log2'
Bp='score_node_log2'
Bo='n_total'
Bn='nonprim_bins'
A8='bins_b62'
Bm='pool_quad'
Bl='descent'
A7=reversed
Ap='n_nonprim_in'
n='large'
m='sieve'
k='large_sf'
j='sieve_sf'
Ao='bins'
An=complex
AK='t4_geom'
AG=sorted
A1='n_prim_in'
A5='GA'
Y='large_geo'
X='sieve_geo'
z='EMB_ZK'
y=enumerate
S='small'
p=tuple
d='x4'
a=all
V=int
U=dict
Q=abs
O=True
N=round
M=float
K=False
J=pow
I=sum
H=min
G=None
E=max
D=.0
B=len
A=1.
C=range
import base64 as o,json,lzma as q,math as T,random,sys
from math import log,log2,exp,sqrt,ceil,floor,pi,log1p,gamma
from fractions import Fraction as F
from decimal import Decimal as e,localcontext as A9
from collections import Counter
from array import array
from pathlib import Path
import descent_bn254_v6 as DESC
L=T.log(2.)
D6=.5772156649015329
h=2e4
U_BN254=0x44e992b44a6909f1
P_BN254=36*U_BN254**4+36*U_BN254**3+24*U_BN254**2+6*U_BN254+1
R_BN254=36*U_BN254**4+36*U_BN254**3+18*U_BN254**2+6*U_BN254+1
H_COEFFS=[3,-4,0,2,1,-2,1]
W_COEFFS=[0,-2,-1,0,1,-1]
def AA(u=U_BN254):return[(u+1)*B+(2 if A==0 else 0)for(A,B)in y(W_COEFFS)]
G_LEAD_COEFFS=AA(U_BN254)
SIGMA_NUM=[9,-4,-5,1,3,-2]
ZK_NUM=[[3,0,0,0,0,0],[0,3,0,0,0,0],[9,-4,-5,1,3,-2],[0,2,1,-2,0,1],[6,1,-1,-1,3,-1],[-6,6,6,0,-3,3]]
F_REC_COEFFS={8:[1,0,0,0,0,0],6:[8,-10,-5,0,5,-5],4:[30,-12,-6,0,6,-6],2:[-4,14,7,0,-7,7],0:[-5,4,2,0,-2,2]}
CONTENT_BITS=D
D7=.683542
ALPHA_F_RAW=-.995
ALPHA_G_RAW=-1.026+.08
W=G
Z=G
_P17_G_CACHE=G
rand_below=DESC.rand_below
AB={B:A for(A,B)in y('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')}
def b62d(s):
	B=s.startswith('-');A=0
	for C in s[1:]if B else s:A=A*62+AB[C]
	return-A if B else A

_B94T=bytes((i-33)%256 for i in C(256))
def b94d(s):
	p=s[0]-33;t=s.translate(_B94T);tb=V.to_bytes;o=b''.join(tb(((((((((((t[i]*94+t[i+1])*94+t[i+2])*94+t[i+3])*94+t[i+4])*94+t[i+5])*94+t[i+6])*94+t[i+7])*94+t[i+8])*94+t[i+9])*94+t[i+10]),9,'big')for i in C(1,B(t),11))
	return o[:-p]if p else o
def load_data():
	global W
	if W is G:
		J=Path(__file__).resolve().parent/'c6_data.b85';_hb,_,_tb=q.decompress(b94d(J.read_bytes())).partition(b'\n');W=json.loads(_hb.decode());import boot_dp as D;B=D.load();B['off_hi']=E(B for A in B['rec']for B in A[3])/1e2+A;B['primes16']=list(_primes_upto(1<<16));B['ng_hi']=D.gate_norm_bits();W[Bl]['boot_dp']=B;C=W[Bm]
		if'bins_hdr'in C and Ao not in C:
			_nb,_f0=C['bins_hdr'];_dl=_tb[:_nb-1];_mb=_tb[_nb-1:2*_nb-1];_nl=_tb[2*_nb-1:3*_nb-1];_nh=_tb[3*_nb-1:4*_nb-1];F=_f0;H=[]
			for _ix in range(_nb):
				if _ix:F+=_dl[_ix-1]*50
				I=_nl[_ix]|(_nh[_ix]<<5);H.append([F/1e2,(_mb[_ix]*50+42325)/1e2,I,I])
			C[Ao]=H;_ah=W['adaptive_h5']
			if'abs_lens'in _ah and'after_by_set'not in _ah:
				_al=_ah['abs_lens'];_an=sum(_al);_at=_tb[4*_nb-1:];_ar=[[_at[ci*_an+j]for ci in range(7)]for j in range(_an)];_p0=0;_ao=[]
				for _ln in _al:_ao.append(_ar[_p0:_p0+_ln]);_p0+=_ln
				_ah['after_by_set']=_ao
	return W
def _b62e(n):
	if not n:return'0'
	g=n<0;n=-n if g else n;r=[]
	while n:n,k=divmod(n,62);r.append('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'[k])
	return('-'if g else'')+''.join(reversed(r))
def load_witnesses():
	global Z
	if Z is G:
		A=b94d((Path(__file__).resolve().parent/'c6_witnesses.b85').read_bytes());Z=json.loads(q.decompress(A[28980:]).decode());v=V.from_bytes(A[:28980],'little');bt=[];m0=(1<<254)-1;m1=(1<<113)-1;s1=1<<112
		for _ in C(24):a0=[_b62e((v>>254*i)&m0)for i in C(6)];v>>=1524;a1=[_b62e(((v>>113*i)&m1)-s1)for i in C(72)];v>>=8136;bt.append([' '.join(a0),' '.join(a1)])
		Z['boot']=bt
	return Z
C_HIT_LO=1.251
C_B1_ROW=32.7
C_B1C_ROW=25.7
C_SB_ENTER_X4=64.
D8=3.5
D9=7.05
C_B2_INT_X4=2.84
DA=6.55
C_B2_BND_HIT=7.25
C_B2_BND_MISS=5.25
C_B2_BND1_HIT=5.25
C_B2_BND1_MISS=3.25
C_SCAN_ZERO=.375
LA_MONT4_IR=162.
F0_67_ON=O
LA_MONT4_ON=O
DB=8
C_SCAN_G8=773./4096.
C_LIST_B1=6.33
C_LIST_B2=14.76
C_B1_ROW_RUN=6.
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
S_LB2_SEC=1.
RUNS_LB2_SEC=1.
N_SEC_ALLOC=1
Be=21.9
DC=4.75
DD=2.75
DE=.6
w=()
B2_PREFIX_MULT=1.
Al=D
C_LAT_EMIT=4.811
C_LAT_APPLY=1.26
C_LAT_LEAF=C_LAT_EMIT+C_LAT_APPLY
C_LAT_EMIT_V43B=9.3
PT_ON=O
PT_FB_EXC=.054
PT_GLOBAL_IR=2.**40
DF=D
AC=46
Bf=3e1*M(1<<59)
Bg=47
l=M(0xa291ebe1c66e)
Bh=38
DG=M(1<<Bh)
DH=64
SC_GUARD_DELTA=.005
DI=8
DJ=D
C_LAT_LLL=288e6
C_LAT_LLL_2BLO=318e6
C_LAT_LLL_2BHI=328e6
C_LAT_EXC=60e6
C_LAT_EXC_2B=235e6
PT_CERT_IR=131072.
PT_BUILD_IR=2.**29.50
QA_MAX=.85
QB_MAX=.85
B_A_SHELLS=2
K_B1_PREF=256
B1_PREF_COV=1.
_WKF=512./729.
x=125./27.
Bi=8.
C_UNIT_5=5.87
C_GEN_1=42.
C_NORM_G=813e1
C_NORM_F=1666e1
C_SRT_G_LEAF=351e2
C_SB=68e3
DK=2.**23.45
DL=2.**22.12
A0=1.001
DM=2.
AI,AL,AM,r,s,AD,AE=8.5,12e2,504.,67108864,2.,3.,32768.
NTT3=69.75,119.,9e1,151.5,371.,139.25,271.5
u=512.
AN,AO,AP,AQ,AR=70368744177664.,56,33024.,67108864.,576
DN,DO=112.,84.
W_ROW=20.5
NU_SW_CAP=2.6e-6
NU_L_CAP=2.6e-6
NC27=2.7e-7
DP=.999999
K5_LLA=A
TEXC_REL=2e-06
TEXC_LA=6.
LLA_ON=O
EXACT_W2D=O
LS64_ON=O
SM_CRT_ON=O
CANON_EXACT_ON=O
K5_CAP=11.2
TAB_R_CAP=A
DQ=D
DR=112.
DS=28.
DT=97.
DU=4e1
Bj=27e1
Bk=.0078125
DV=2.**80
DW=2.**80
DX=2.**80
DY=2.**78
G2_OUTPUT_BOUND=69456896.
OP=U(lf=66.,lg=66.,exc=.0300,W=14,p_min=19,p_cut=36.,p_mid=41.,p_lat=41.,p_pt=62.,p_exc=64.25,lx2=66.,slack=88.,slack_b=G,w_sb=64,c_tail_z6=364.,margin=.005,work_allow=A)
R=G
def t(kmax=42,nt=280):
	with A9()as N:
		N.prec=220;H,O=e(0),e(1);F=[G,[O]+[H]*(nt-1)]
		for J in C(2,kmax+1):
			K,A=F[J-1],[H]*nt
			for D in C(nt-1):A[D+1]=(K[D]+D*A[D])/(J*(D+1))
			A[0]=K[0]-I(A[1:]);F.append(A)
		L=[G]
		for A in F[1:]:
			P=E(Q(A)for A in A)
			while B(A)>1 and Q(A[-1])<P*e('1e-18'):A=A[:-1]
			L.append(p(M(A)for A in A7(A)))
		return p(L)
_RC={}
def rho(u):
	global R
	if u<=A:return A
	C=_RC.get(u)
	if C is not G:return C
	if R is G:R=t()
	E=V(u)
	if u>E:E+=1
	if E>=B(R):return D
	H=E-u;F=D
	for I in R[E]:F=F*H+I
	C=F if F>D else D
	if B(_RC)<65536:_RC[u]=C
	return C
b=G
def rho_tab_1024():
	global R,b
	if b is not G:return b
	if R is G:R=t()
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
	for A in C(2,V(sqrt(n))+1):
		if B[A]:B[A*A::A]=b'\x00'*((n-A*A)//A+1)
	return[A for A in C(2,n+1)if B[A]]
def v(weights,normalizer,length):
	H=weights;J=T.sumprod;A=length;K=[A*H[A]for A in C(A,-1,-1)];G=[exp(-normalizer)]+[D]*A;B=1
	while B<=A and H[B]==D:B+=1
	F=A
	while F>=B and H[F]==D:F-=1
	if B>A:return G
	for E in C(B,A+1):I=0 if E<=F else E-F;G[E]=J(K[A-(E-I):A-B+1],G[I:E-B+1])/E
	return G
class Retention:
	def __init__(A,B_bits,X_bits,prime_min=2**14,step=.25,max_bits=600,tilt=.05,explicit_bits=14,power_terms=8,odd=1):
		l='_sf';i='_geo';U=tilt;W=prime_min;G=X_bits;J=B_bits;F=step;A.B,A.X,A.minimum,A.step=J,G,W,F;A.tilt,A.length=U,ceil(max_bits/F);A.names=S,X,Y,j,k;P={B:[D]*(A.length+1)for B in A.names};B=Counter();Q=H(M(explicit_bits),J)
		for c in _primes_upto(V(2**Q)-1)[odd:]:
			R=log2(c);d=N(R/F);T=exp(U*d*F-L*R);o=[(S,K)]if c<W else[((m if R<G else n)+i,K),((m if R<G else n)+l,O)]
			for(e,f)in o:
				B[e]+=log1p(T)if f else-log1p(-T);Z=T
				for a in C(1,A.length+1):
					g=a*d
					if g>A.length:break
					P[e][g]+=(-1 if f and a%2==0 else 1)*Z/a;Z*=T
					if Z<1e-25:break
		def b(left,right,pref):
			J=right;E=pref;G=left
			if G>=J:return
			H=F/4.;M=ceil((J-G)/H);H=(J-G)/M
			for V in C(M):
				K=G+(V+.5)*H;O=N(K/F)
				for D in C(1,power_terms+1):
					Q=D*O
					if Q>A.length:break
					I=exp(D*U*O*F-(D-1)*L*K)*H/(D*K)
					if I<1e-25:break
					W=-1 if D%2==0 else 1;X=((E,I),)if E==S else((E+i,I),(E+l,W*I))
					for(R,T)in X:B[R]+=T;P[R][Q]+=T
		h=log2(W);b(Q,H(h,J),S);b(E(Q,h),H(G,J),m);b(E(Q,G),J,n);A.weights,A.normalizers=P,{A:B[A]for A in A.names};p=[I(P[B][A]for B in(S,X,Y))for A in C(A.length+1)];A.denominator=v(p,I(B[A]for A in(S,X,Y)),A.length);A.selection_normalizer=exp(B[j]+B[k]-B[X]-B[Y]);A._c={};A._ac={}
	def co(A,k):
		if k not in A._c:A._c[k]=v(A.weights[k],A.normalizers[k],A.length)
		return A._c[k]
	def two(A,n,a,b=9**9,win=G,sf=K):
		E=win;a=H(a,n)
		if a<0 or b<0:return D
		F=n,b,E,sf
		if F not in A._c:
			if F[1:]not in A._c:
				O=A.step;P=A.co(S);L=H(A.length,2048);I=[D]*(L+1);M=L
				while M>0 and P[M]<1e-22:M-=1
				for(N,Q)in y(A.co(k if sf else Y)[:H(b,L)+1]):
					if Q>1e-22 and(E is G or N*O<=E[2]or any(A.X*B-E[2]<=N*O<=E[1]*B+E[2]for B in C(1,E[0]+1))):
						for J in C(H(L-N,M)+1):I[N+J]+=Q*P[J]
				A._c[F[1:]]=I
			I=A._c[F[1:]];T=A.co(j if sf else X);K=array('d');J=D
			for R in C(H(n,B(I)-1)+1):J+=I[R]*T[n-R];K.append(J)
			A._c[F]=K
		K=A._c[F];return K[H(a,B(K)-1)]
	def cap(A,nb):return floor(ceil(nb)/log2(A.minimum))
	def at(B,nb,sl,sb=G):
		F=nb,sl,sb;C=B._ac.get(F)
		if C is not G:return C
		I=N(nb/B.step);J=(B.cap(nb)+1)/16.;K=B.selection_normalizer*B.two(I,floor((sl-J)/B.step),9**9 if sb is G else floor((sb-J-.125)/B.step),G,O)/B.denominator[I];C=E(D,H(A,K));B._ac[F]=C;return C
	def survivor_upper(A,nb,sl,ex=D,sb=G,lb=G,kmax=4):B=N(nb/A.step);C=floor((sl+ex)/A.step);return(A.two(B,C)if sb is G else A.two(B,C,floor((sb+.25)/A.step),(kmax,lb,(A.cap(nb)+2)/16.+.25)))/A.denominator[B]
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
	G=b[E-1]%A;H=1 if G==1 else J(G,-1,A);I=E-1;L=[b[B]%A for B in C(I)]
	while D>=E and not(D==1 and a[0]==0):
		M=D-E;F=a.pop()%A;D-=1
		if H!=1:F=F*H%A
		if F:
			for K in C(I):a[M+K]-=F*L[K]
		while D>1 and a[-1]%A==0:a.pop();D-=1
	if not a:return[0]
	a=[B%A for B in a]
	while B(a)>1 and a[-1]==0:a.pop()
	return a
def g(a,b,mod):
	A=mod;a=P([B%A for B in a]);b=P([B%A for B in b]);G=[0]*E(1,B(a)-B(b)+1);I=J(b[-1],-1,A)
	while B(a)>=B(b)and not(B(a)==1 and a[0]==0):
		D=B(a)-B(b);H=a[-1]*I%A;G[D]=H
		for F in C(B(b)):a[D+F]=(a[D+F]-H*b[F])%A
		P(a)
	return P(G),a
def _pgcd(a,b,mod):
	A=mod;a=P([B%A for B in a]);b=P([B%A for B in b])
	while not(B(b)==1 and b[0]==0):a,b=b,_pmod(a,b,A)
	C=J(a[-1],-1,A);return[B*C%A for B in a]
def _ppowmod(base,e,m,mod):
	E=base;A=mod
	if B(m)==7 and B(E)<=6 and m[6]%A==1 and m[5]%A==A-2 and m[4]%A==1 and m[3]%A==2 and m[2]%A==0 and m[1]%A==A-4 and m[0]%A==3:return P(_ppow_h(E,e,A))
	if B(m)==3 and m[2]%A==1:
		I,J=-m[0]%A,-m[1]%A;F,G=1,0;C,D=E[0]%A if E else 0,E[1]%A if B(E)>1 else 0
		while e>0:
			if e&1:M=G*D;F,G=(F*C+M*I)%A,(F*D+G*C+M*J)%A
			M=D*D;C,D=(C*C+M*I)%A,(2*C*D+M*J)%A;e>>=1
		return[F,G]if G else[F]
	if B(m)==4 and m[3]%A==1:
		I,J,O=-m[0]%A,-m[1]%A,-m[2]%A;F,G,N=1,0,0;C,D,H=E[0]%A if E else 0,E[1]%A if B(E)>1 else 0,E[2]%A if B(E)>2 else 0
		while e>0:
			if e&1:K=N*H;L=G*H+N*D+K*O;F,G,N=(F*C+L*I)%A,(F*D+G*C+K*I+L*J)%A,(F*H+G*D+N*C+K*J+L*O)%A
			K=H*H;L=2*D*H+K*O;C,D,H=(C*C+L*I)%A,(2*C*D+K*I+L*J)%A,(2*C*H+D*D+K*J+L*O)%A;e>>=1
		return P([F,G,N])
	if B(m)>=5 and m[-1]%A==1:
		d=B(m)-1;mc=[-m[k]%A for k in range(d)];Q=_pmod(E,m,A);Q+=[0]*(d-B(Q));R=[1]+[0]*(d-1);rg=range(d);r2=range(2*d-2,d-1,-1)
		def mm(u,v):
			w=[0]*(2*d-1)
			for i_ in rg:
				if u[i_]:
					for j_ in rg:w[i_+j_]+=u[i_]*v[j_]
			for k_ in r2:
				c_=w[k_]%A
				if c_:
					for j_ in rg:w[k_-d+j_]+=c_*mc[j_]
			return[w[j_]%A for j_ in rg]
		while e:
			if e&1:R=mm(R,Q)
			e>>=1
			if e:Q=mm(Q,Q)
		return P(R)
	R=[1];Q=_pmod(E,m,A)
	while e>0:
		if e&1:R=_pmod(f(R,Q,A),m,A)
		e>>=1
		if e:Q=_pmod(f(Q,Q,A),m,A)
	return R
def i(f,mod):
	A=mod;f=P([B%A for B in f]);M=J(f[-1],-1,A);f=[B*M%A for B in f];N=[B*f[B]%A for B in C(1,B(f))]
	if B(_pgcd(f,N,A))!=1:return
	H=[];F=[0,1];D=f[:];G=1
	while B(D)-1>=2*G:
		F=_ppowmod(F,A,D,A);I=F[:]+[0]*E(0,2-B(F));I[1]=(I[1]-1)%A;K=_pgcd(I,D,A);L=B(K)-1
		if L>0:H.extend([G]*(L//G));D,O=g(D,K,A);F=_pmod(F,D,A)
		G+=1
	if B(D)-1>0:H.append(B(D)-1)
	return AG(H)
def _roots_mod(f,mod):
	A=mod;K=random.Random(12345);f=P([B%A for B in f]);L=J(f[-1],-1,A);f=[B*L%A for B in f];M=B(f)<=7 and _pmod(H_COEFFS,f,A)==[0];H,D=[],[f]
	while D:
		C=D.pop();E=B(C)-1
		if E==0:continue
		if E==1:H.append(-C[0]%A);continue
		while O:
			I=rand_below(K.getrandbits,A)
			if M and 4<=E<=5:F=_pmod(_ppow_h([I,1],(A-1)//2,A),C,A)
			else:F=_ppowmod([I,1],(A-1)//2,C,A)
			F[0]=(F[0]-1)%A;G=_pgcd(F,C,A)
			if 0<B(G)-1<E:N,Q=g(C,G,A);D.append(G);D.append(N);break
	return AG(H)
def _brent(n):
	if n&1==0:return 2
	K=T.gcd
	for H in(1,2,3,5,7,11,13):
		A,I,B,F,J=2,32,1,1,1
		while B==1:
			D=A
			for L in C(F):A=(A*A+H)%n
			G=0
			while G<F and B==1:
				E=A;M=I if I<F-G else F-G
				for L in C(M):A=(A*A+H)%n;J=J*(D-A if D>A else A-D)%n
				B=K(J,n);G+=I
			F<<=1
		if B==n:
			while O:
				E=(E*E+H)%n;B=K(D-E if D>E else E-D,n)
				if B>1:break
		if 1<B<n:return B
	return n
def _isp(n):
	if n<2:return K
	if n<=53:return n in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)
	if T.gcd(n,0x1c443f2f861d29c3a)!=1:return K
	B,D=n-1,0
	while B%2==0:B>>=1;D+=1
	for E in(2,7,61)if n<4759123141 else(2,325,9375,28178,450775,9780504,1795265022):
		if E%n==0:continue
		A=J(E,B,n)
		if A in(1,n-1):continue
		for F in C(D-1):
			A=A*A%n
			if A==n-1:break
		else:return K
	return O
AH={A:(1<<A,1<<A-1,(1<<A)-1,A,2*A,3*A,4*A,5*A)for A in(32,44,88)}
def _mh_k(a,b,S=44):
	B,F,G,C,Q,R,T,U=AH[S];A=(a[0]+(a[1]<<C)+(a[2]<<Q)+(a[3]<<R)+(a[4]<<T)+(a[5]<<U))*(b[0]+(b[1]<<C)+(b[2]<<Q)+(b[3]<<R)+(b[4]<<T)+(b[5]<<U));P=A&G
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
	while not(B(D)==1 and D[0]==0):K,L=g(G,D,A);I=f(K,H,A);M=E(B(F),B(I));N=P([((F[C]if C<B(F)else 0)-(I[C]if C<B(I)else 0))%A for C in C(M)]);G,D,F,H=D,L,H,N
	O=J(G[0],-1,A);return([B*O%A for B in F]+[0]*6)[:6]
def _norm_Kh_exact(coeffs_int):
	B=[[F(0)]*6 for A in C(6)];G=[F(A)for A in coeffs_int]
	for A in C(6):
		for D in C(6):B[D][A]=G[D]
		L=G[5];J=[F(0)]+G[:5]
		for E in C(6):J[E]-=L*H_COEFFS[E]
		G=J
	H=F(1)
	for A in C(6):
		I=next(C for C in C(A,6)if B[C][A]!=0)
		if I!=A:B[A],B[I]=B[I],B[A];H=-H
		K=B[A][A];H*=K
		for D in C(A+1,6):
			if B[D][A]!=0:
				M=B[D][A]/K
				for E in C(A,6):B[D][E]-=M*B[A][E]
	return V(H)
def _pmul_h_q(a,b):
	A=[F(0)]*11
	for E in C(6):
		for B in C(6):A[E+B]+=a[E]*b[B]
	for D in C(10,5,-1):
		G=A[D]
		if G:
			A[D]=F(0)
			for B in C(6):A[D-6+B]-=G*H_COEFFS[B]
	return A[:6]
def verify_tower_algebra_and_crt():
	k=J(P_BN254,12,R_BN254)==1 and J(P_BN254,6,R_BN254)!=1 and J(P_BN254,4,R_BN254)!=1;P=[0,1,0,0,0,0];AU=J(3,-1,P_BN254);AV=[A*AU%P_BN254 for A in SIGMA_NUM];AW=_ppow_h(P,P_BN254,P_BN254);l=_ppow_h(AW,P_BN254,P_BN254);m=_ppow_h(l,P_BN254,P_BN254);n=_ppow_h(m,P_BN254,P_BN254);AX=_ppow_h(_ppow_h(n,P_BN254,P_BN254),P_BN254,P_BN254);o=AX==P and l!=P and m!=P;AY=n==AV;p=[F(A,3)for A in SIGMA_NUM];W=[[F(1)]+[F(0)]*5,p]
	for _ in C(4):W.append(_pmul_h_q(W[-1],p))
	AZ=[I(W_COEFFS[A]*W[A][B]for A in C(6))for B in C(6)];q=AZ==[F(A)for A in W_COEFFS];r=[-A%P_BN254 for A in G_LEAD_COEFFS];Aa=_ppow_h(r,(P_BN254-1)//2,P_BN254);X,R=Aa,[1,0,0,0,0,0];s=t=G
	for u in C(10):
		R=_pmul_h(R,X,P_BN254)
		if u==5:s=R[:]
		if u==9:t=R[:]
		X=_ppow_h(X,P_BN254,P_BN254)
	v=[P_BN254-1,0,0,0,0,0];w=s==v;x=AY and t==v;A=J(P_BN254,10,R_BN254);Ab=36*U_BN254**3+18*U_BN254**2+6*U_BN254+2;y=A==Ab and(A*A-A+1)%R_BN254==0 and(J(A,3,R_BN254)+1)%R_BN254==0;Ac=_pinv_h(r,P_BN254);Y=[0]*6;Z=[1,0,0,0,0,0]
	for b in(0,2,4,6,8):Ad=_pmul_h([A%P_BN254 for A in F_REC_COEFFS[b]],Z,P_BN254);Y=[(A+B)%P_BN254 for(A,B)in zip(Y,Ad)];Z=_pmul_h(Z,Ac,P_BN254)
	z=a(A==0 for A in Y);A0,A1,A2=Q(_norm_Kh_exact(W_COEFFS)),Q(_norm_Kh_exact(F_REC_COEFFS[8])),Q(_norm_Kh_exact(F_REC_COEFFS[0]));A3=i(H_COEFFS,R_BN254);A4=_roots_mod(H_COEFFS,R_BN254);c,d=[],[]
	for A6 in A4:
		Ae=I(W_COEFFS[A]*J(A6,A,R_BN254)for A in C(6))%R_BN254;c.append(i([1,0,((U_BN254+1)*Ae+2)%R_BN254],R_BN254));A8=[0]*9
		for(b,Af)in F_REC_COEFFS.items():A8[b]=I(Af[A]*J(A6,A,R_BN254)for A in C(6))%R_BN254
		d.append(i(A8,R_BN254))
	A9=A3==[1,1,1,1,1,1]and B(A4)==6 and T.gcd(Q(_norm_Kh_exact(G_LEAD_COEFFS)),R_BN254)==1 and a(A==[1,1]for A in c)and a(A==[2,2,2,2]for A in d);e=load_data()[AK];AA=e['SMAT']
	def AB(G):return E(Q(I(AA[D][A]*G[D][E]*AA[E][B]for D in C(6)for E in C(6))-G[A][B])for A in C(6)for B in C(6))
	AC,AD=AB(e[A5]),AB(e['GB']);AE=T.gcd(R_BN254,J(P_BN254,6,R_BN254)-1)==1;AF=[(17*A+3)%P_BN254 for A in C(6)];AG=[(29*A+11)%P_BN254 for A in C(6)];f=[(7*A+5)%P_BN254 for A in C(6)];AH=_pinv_h(AF,P_BN254);Ag=_pmul_h(AG,AH,P_BN254);Ah=_pmul_h(Ag,f,P_BN254);AI=_pmul_h(f,AH,P_BN254);AJ=_pmul_h(AI,AF,P_BN254)==f and _pmul_h(AI,AG,P_BN254)==Ah
	def Ai(n):
		B,D=n-1,0
		while B%2==0:B//=2;D+=1
		for E in(2,325,9375,28178,450775,9780504,1795265022):
			if E%n==0:continue
			A=J(E,B,n)
			if A in(1,n-1):continue
			for F in C(D-1):
				A=A*A%n
				if A==n-1:break
			else:return K
		return O
	S=1
	for Aj in NTT3_PRIMES:S*=Aj
	def Ak(p):
		B=(1<<64)-1;N=J(1<<64,2,p);I=-J(p,-1,1<<64)&B;D=random.Random(p&4294967295);L=[(p-1,p-1),(p-2,p-2),(2*p-1,2*p-1),(p-1,2*p-1),(0,p-1),(1,p-2)]+[(D.randrange(2*p),D.randrange(2*p))for A in C(32)]
		for(E,F)in L:
			G=E*F;M=(G&B)*I&B;H=G+M*p
			if H>=1<<128:return K
			A=H>>64
			if A>=2*p:return K
			if A>=p:A-=p
			if A!=E*F*J(1<<64,-1,p)%p:return K
		return O
	AL=a(Ak(A)for A in NTT3_PRIMES)
	def Al(p):
		I=(1<<64)-1;F=random.Random((p^21930)&4294967295)
		for M in C(64):
			B=F.randrange(p);D=F.randrange(p);E=F.randrange(p);J=(E<<64)//p;L=D*J>>64;A=D*E-L*p&I
			if A>=2*p:return K
			if A>=p:A-=p
			G=B+A
			if G>=p:G-=p
			H=B-A
			if H<0:H+=p
			if G!=(B+D*E)%p or H!=(B-D*E)%p:return K
		return O
	AM=a(Al(A)for A in NTT3_PRIMES);M,D,L=NTT3_PRIMES;AN=J(M,-1,D);AO=J(M*D%L,-1,L);g=random.Random(20261120);h=O
	for _ in C(32):
		V=g.randrange(S);AP,Am,An=V%M,V%D,V%L;Ao=(Am-AP)%D*AN%D;AQ=AP+Ao*M;Ap=(An-AQ%L)%L*AO%L;Aq=AQ+Ap*M*D
		if Aq!=V:h=K
	def j(arr,w_root,p,inv=K):
		r=w_root;M=B(arr);A=2*p;A3=(1<<64)-1;i=J(r,-1,p)if inv else r
		def N(v,w,wp):
			C=v*wp>>64;B=v*w-C*p&A3
			if B>=A:return-1
			return B
		T=M;a=[]
		if T%3==0:a.append(3);T//=3
		while T%4==0:a.append(4);T//=4
		if T==2:a.append(2);T//=2
		F=[0]*M
		for s in C(M):
			t=s;j=0
			for S in A7(a):j=j*S+t%S;t//=S
			F[j]=arr[s]%p
		u=J(i,M//4,p);A4=(u<<64)//p;b=J(i,M//3,p)if M%3==0 else 1;v=(b<<64)//p;k=b*b%p;w=(k<<64)//p;U=1
		for S in a:
			I=U;U*=S;l=J(i,M//U,p);D=1;V=[]
			if S==4:
				for x in C(I):P=D*D%p;h=P*D%p;V.append((D,(D<<64)//p,P,(P<<64)//p,h,(h<<64)//p));D=D*l%p
				for G in C(0,M,U):
					for E in C(I):
						D,c,P,m,h,A5=V[E];W=F[G+E];Q=N(F[G+E+I],D,c);R=N(F[G+E+2*I],P,m);n=N(F[G+E+3*I],h,A5)
						if Q<0 or R<0 or n<0:return
						X=W+R;X=X-A if X>=A else X;Y=W+A-R;Y=Y-A if Y>=A else Y;Z=Q+n;Z=Z-A if Z>=A else Z;o=N(Q+A-n,u,A4)
						if o<0:return
						K=X+Z;K=K-A if K>=A else K;O=X+A-Z;O=O-A if O>=A else O;L=Y+o;L=L-A if L>=A else L;d=Y+A-o;d=d-A if d>=A else d;F[G+E],F[G+E+I],F[G+E+2*I],F[G+E+3*I]=K,L,O,d
			elif S==2:
				for x in C(I):V.append((D,(D<<64)//p));D=D*l%p
				for G in C(0,M,U):
					for E in C(I):
						D,c=V[E];y=F[G+E];q=N(F[G+E+I],D,c)
						if q<0:return
						K=y+q;K=K-A if K>=A else K;L=y+A-q;L=L-A if L>=A else L;F[G+E],F[G+E+I]=K,L
			else:
				for x in C(I):P=D*D%p;V.append((D,(D<<64)//p,P,(P<<64)//p));D=D*l%p
				for G in C(0,M,U):
					for E in C(I):
						D,c,P,m=V[E];W=F[G+E];Q=N(F[G+E+I],D,c);R=N(F[G+E+2*I],P,m)
						if Q<0 or R<0:return
						e=Q+R;e=e-A if e>=A else e;K=W+e;K=K-A if K>=A else K;z=N(Q,b,v);A0=N(R,k,w);A1=N(Q,k,w);A2=N(R,b,v)
						if H(z,A0,A1,A2)<0:return
						f=z+A0;f=f-A if f>=A else f;L=W+f;L=L-A if L>=A else L;g=A1+A2;g=g-A if g>=A else g;O=W+g;O=O-A if O>=A else O;F[G+E],F[G+E+I],F[G+E+2*I]=K,L,O
		if inv:A6=J(M,-1,p);return[A*A6%p for A in F]
		return[A%p for A in F]
	def AR(n_len):
		A=n_len;N=[g.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);P=[g.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);Q=[0]*A
		for E in C(A//2):
			for R in C(A//2):Q[E+R]+=N[E]*P[R]
		F=[]
		for B in NTT3_PRIMES:
			H=2
			while J(H,(B-1)//2,B)==1 or(B-1)%3==0 and J(H,(B-1)//3,B)==1:H+=1
			I=J(H,(B-1)//A,B);S=j(N,I,B,K);T=j(P,I,B,K)
			if S is G or T is G:return K
			X=[S[A]*T[A]%B for A in C(A)];U=j(X,I,B,O)
			if U is G:return K
			F.append(U)
		for E in C(A):
			V,Y,Z=F[0][E],F[1][E],F[2][E];a=(Y-V)%D*AN%D;W=V+a*M;b=(Z-W%L)%L*AO%L
			if W+b*M*D!=Q[E]:return K
		return O
	AS=AR(16)and AR(32);AT=B(NTT3_PRIMES)==3 and a(5*A<1<<63 and(A-1)%(1<<53)==0 and Ai(A)for A in NTT3_PRIMES)and S>(1<<52)*((1<<64)-1)**2 and AL and AM and h and AS;Ar=k and o and w and x and q and y and z and A9 and AE and AJ and AT and A0==216 and A1==1 and A2==729 and AC<1e-10 and AD<1e-10;return U(ok=Ar,ord_r_p_12=k,h_irred_mod_p=o,g_rec_irred_mod_p6=w,tau_is_frob10=x,sigma_fixes_w_exact=q,chi_192bit_ok=y,f_rec_vanishes_at_inv_uw=z,gcd_r_p6_minus_1_is_1=AE,boot_identity_ok=AJ,ntt3_primes_verified=AT,ntt3_montgomery_no_carry_ok=AL,ntt3_shoup_butterfly_ok=AM,ntt3_garner_crt_ok=h,ntt3_r4_r3_shoup_conv_ok=AS,ntt3_prod_bits=N(log2(S),3),norm_w=A0,norm_f_lead=A1,norm_f_const=A2,mod_r_h_degs=A3,mod_r_g_degs=c,mod_r_f_degs=d,mod_r_crt_all_deg2_ok=A9,sigma_iso_err_Ga=AC,sigma_iso_err_Gb=AD)
def build_exact_int_geom(T4=G):
	D=T4
	if D is G:D=load_data()[AK]
	P,L,B=D[A5],D['UMATS'],D['SMAT']
	def A(A,B):return[[I(A[D][C]*B[C][E]for C in C(6))for E in C(6)]for D in C(6)]
	def H(A):return[[A[C][B]for C in C(6)]for B in C(6)]
	M=1<<16;E=[[N(P[A][B]*M)for B in C(6)]for A in C(6)]
	for J in C(6):
		for O in C(J+1,6):E[O][J]=E[J][O]
	K=A(B,B);Q=A(H(B),A(E,B));R=A(H(K),A(E,K));F=[[E[A][B]+Q[A][B]+R[A][B]for B in C(6)]for A in C(6)];assert A(H(B),A(F,B))==F;S=[[[A(H(B),A(F,B))[D][C]-F[D][C]for C in C(6)]for D in C(6)]for B in L];return F,S,L,B,K,3*M
def verify_exhaustive_fd(R2=5e1):
	A6=load_data()[AK];A7,Bi,Af,Bj,Bk,A8=build_exact_int_geom(A6)
	def Ag(M):return p(p(M[A])for A in C(6))
	from math import sumprod as A1;Ah,B8=Ag(Bj),Ag(Bk);B9=p(Ag(A)for A in Af)
	def A9(m,v):return A1(m[0],v),A1(m[1],v),A1(m[2],v),A1(m[3],v),A1(m[4],v),A1(m[5],v)
	def BA(Mat,v):
		D=0
		for A in C(6):
			B=v[A]
			if B:
				D+=Mat[A][A]*B*B
				for E in C(A+1,6):
					if v[E]:D+=2*Mat[A][E]*B*v[E]
		return D
	Ai=V(N(R2*A8));from fractions import Fraction as AL;from math import isqrt,lcm as BB;AA=[AL(0)]*6;q=[[AL(1 if A==B else 0)for B in C(6)]for A in C(6)]
	for P in C(6):
		g=AL(A7[P][P])-I(q[P][A]*q[P][A]*AA[A]for A in C(P));assert g>0;AA[P]=g
		for r in C(P+1,6):q[r][P]=(AL(A7[r][P])-I(q[r][A]*q[P][A]*AA[A]for A in C(P)))/g
	AM=[BB(*(q[B][A].denominator for B in C(A+1,6)))if A<5 else 1 for A in C(6)];Bl=[[V(q[B][A]*AM[A])for B in C(6)]for A in C(6)];BC=BB(*(AA[A].denominator*AM[A]**2 for A in C(6)));Bm=[V(AA[A]*(BC//AM[A]**2))for A in C(6)];AB,AN=[],[0]*6
	def BD(i,r):
		A=AM[i];D=Bm[i];B=I(Bl[i][A]*AN[A]for A in C(i+1,6));E=isqrt(r//D)
		for F in C((-B-E+A-1)//A,(-B+E)//A+1):
			AN[i]=F
			if i:BD(i-1,r-D*(F*A+B)**2)
			elif any(AN):AB.append(p(AN))
	BD(5,Ai*BC)
	def Bn(p):
		if(-p[0],-p[1],-p[2],-p[3],-p[4],-p[5])<p:return K
		for E in C(6):
			F=BA(Bi[E],p)
			if F<0:return K
			if F==0:
				D=A9(B9[E],p)
				for A in(D,A9(Ah,D),A9(B8,D)):
					G=-A[0],-A[1],-A[2],-A[3],-A[4],-A[5]
					if(G if G<A else A)<p:return K
		for I in(Ah,B8):
			B=A9(I,p);H=-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]
			if(H if H<B else B)<p:return K
		return O
	Bo=set(AB);Aj=set();AC=[]
	for AO in AB:
		if AO in Aj:continue
		Ak=[AO];Al={AO};Aj.add(AO)
		while Ak:
			Bp=Ak.pop()
			for Bq in B9+(Ah,):
				X=A9(Bq,Bp)
				for AD in(X,(-X[0],-X[1],-X[2],-X[3],-X[4],-X[5])):
					if AD in Bo and AD not in Al:Al.add(AD);Aj.add(AD);Ak.append(AD)
		AC.append(Al)
	Am=An=Ao=0
	for Br in AC:
		P=I(1 for A in Br if Bn(A))
		if P==1:Am+=1
		elif P==0:An+=1
		else:Ao+=P-1
	BE=E(Q(A7[A][B]/M(A8)-A6[A5][A][B])for A in C(6)for B in C(6))
	def BF(a,b):
		B=[0]*11
		for D in C(6):
			for A in C(6):B[D+A]+=a[D]*b[A]
		for E in C(10,5,-1):
			F=B[E]
			for A in C(6):B[E-6+A]-=F*H_COEFFS[A]
		return B[:6]
	def Bs(p):
		B,A=[],list(p)
		for G in C(6):
			B.append(A)
			if G<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*H_COEFFS[F]
				A=D
		return I(B[A][A]for A in C(6))
	if _OHM_CACHE is G:is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	Bt=_OHM_CACHE;Bu=a(BF(ZK_NUM[A],ZK_NUM[B])==[3*I(Bt[A][B][C]*ZK_NUM[C][D]for C in C(6))for D in C(6)]for A in C(6)for B in C(6));Bv=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];Bw=[[I(Bv[A][B]*ZK_NUM[A][D]for A in C(6))for D in C(6)]for B in C(6)]==[[3 if A==B else 0 for B in C(6)]for A in C(6)];BG=AJ([[Bs(BF(ZK_NUM[A],ZK_NUM[B]))//9 for B in C(6)]for A in C(6)])
	def s(a,p):
		A=[A%p for A in a]
		while B(A)>1 and A[-1]==0:A.pop()
		return A
	def AP(a,b):
		A=[0]*(B(a)+B(b)-1)
		for(C,D)in y(a):
			for(E,F)in y(b):A[C+E]+=D*F
		return A
	def Ap(a,b,p):
		a,b=s(a,p),s(b,p)
		while b!=[0]:
			A=a[:];D=J(b[-1],-1,p)
			while B(A)>=B(b)and A!=[0]:
				G=A[-1]*D%p;F=B(A)-B(b)
				for E in C(B(b)):A[F+E]=(A[F+E]-G*b[E])%p
				A=s(A,p)
			a,b=b,A
		D=J(a[-1],-1,p);return[A*D%p for A in a]
	Aq=[1,0,1,1];BH=AP(Aq,Aq);Bx=s(BH,2)==s(H_COEFFS,2)and Ap(Aq,[(H_COEFFS[A]-BH[A])//2 for A in C(7)],2)==[1];AQ=[14,6,18,1];AR=[6,1];BI=AP(AP(AR,AR),AP(AR,AQ));By=s(BI,19)==s(H_COEFFS,19)and Ap(AQ,[A*AQ[A]for A in C(1,4)],19)==[1]and I(AQ[A]*J(13,A,19)for A in C(4))%19!=0 and Ap(AR,[(H_COEFFS[A]-BI[A])//19 for A in C(7)],19)==[1];Ar=Bu and Bw and BG==-2**9*19**2 and Bx and By;from decimal import Decimal as D,Context as BJ,ROUND_FLOOR as Bz,ROUND_CEILING as BK;j,h=BJ(prec=55,rounding=Bz),BJ(prec=55,rounding=BK);k,c,Y,B_,R,W,AS,BL=j.add,h.add,j.subtract,h.subtract,j.multiply,h.multiply,j.divide,h.divide;A=lambda x:(D(x),D(x));S=lambda a,b:(k(a[0],b[0]),c(a[1],b[1]));Z=lambda a,b:(Y(a[0],b[1]),B_(a[1],b[0]));L=lambda a,b:(H(R(A,B)for A in a for B in b),E(W(A,B)for A in a for B in b));d=lambda a:(D(0),E(W(a[0],a[0]),W(a[1],a[1])))if a[0]<=0<=a[1]else(R(a[0],a[0]),W(a[1],a[1]))if a[0]>0 else(R(a[1].copy_negate(),a[1].copy_negate()),W(a[0].copy_negate(),a[0].copy_negate()))
	def i(a,b):assert b[0]>0 or b[1]<0;return H(AS(A,B)for A in a for B in b),E(BL(A,B)for A in a for B in b)
	def AT(a):
		A,B=j.sqrt(a[0]),h.sqrt(a[1])
		while W(A,A)>a[0]:A=j.next_minus(A)
		while R(B,B)<a[1]:B=h.next_plus(B)
		return A,B
	AE=D('1e-40');C0,C1=Y(D(1),AE),c(D(1),AE);BM=lambda a:(Y(j.ln(a[0]),AE),c(h.ln(a[1]),AE));BN=lambda a:(R(j.exp(a[0]),C0),W(h.exp(a[1]),C1));BO=lambda a,b:(S(a[0],b[0]),S(a[1],b[1]));As=lambda a,b:(Z(L(a[0],b[0]),L(a[1],b[1])),S(L(a[0],b[1]),L(a[1],b[0])));BP=[D(A)for A in H_COEFFS];BQ=[D(A*H_COEFFS[A])for A in C(1,7)];l=D('1e-40');t=[];At=O
	for T in C(3):
		e,f=D(str(A6[z][T][1][0])),D(str(A6[z][T][1][1]))
		for _ in C(7):
			AF,m=BP[6],D(0);u,v=BQ[5],D(0)
			for F in C(5,-1,-1):AF,m=k(Y(R(AF,e),R(m,f)),BP[F]),k(R(AF,f),R(m,e))
			for F in C(4,-1,-1):u,v=k(Y(R(u,e),R(v,f)),BQ[F]),k(R(u,f),R(v,e))
			BR=k(R(u,u),R(v,v));e=Y(e,AS(k(R(AF,u),R(m,v)),BR));f=Y(f,AS(Y(R(m,u),R(AF,v)),BR))
		AU=(e,e),(f,f);b=[(A(0),A(0))]*7;b[0]=A(H_COEFFS[6]),A(0)
		for A2 in C(5,-1,-1):
			for F in C(6,0,-1):b[F]=BO(As(b[F],AU),b[F-1])
			b[0]=BO(As(b[0],AU),(A(H_COEFFS[A2]),A(0)))
		Au=AT(S(d(b[0][0]),d(b[0][1])))[1];Av=W(l,l)
		for F in C(2,7):Au=c(Au,W(AT(S(d(b[F][0]),d(b[F][1])))[1],Av));Av=W(Av,l)
		if not Au<R(AT(S(d(b[1][0]),d(b[1][1])))[0],l):At=K
		t.append(((Y(e,l),c(e,l)),(Y(f,l),c(f,l))))
	C2=a(A[1][0]>D('0.05')for A in t)and a(E(Y(t[A][0][0],t[B][0][0]).copy_abs(),Y(t[A][1][0],t[B][1][0]).copy_abs())>D('0.05')for A in C(3)for B in C(A+1,3));w=[]
	for AU in t:
		AV=[(A(1),A(0))]
		for _ in C(5):AV.append(As(AV[-1],AU))
		n=[]
		for F in C(6):
			x,A0=A(0),A(0)
			for A2 in C(6):
				if ZK_NUM[F][A2]:AG=A(ZK_NUM[F][A2]);x=S(x,L(AG,AV[A2][0]));A0=S(A0,L(AG,AV[A2][1]))
			n.append((i(x,A(3)),i(A0,A(3))))
		w.append(n)
	BS=i(A(str(A6[A5][0][0])),A(3));AW=[]
	for o in C(6):
		n=[]
		for T in C(6):
			Aw=A(0)
			for F in C(3):Aw=S(Aw,S(L(w[F][o][0],w[F][T][0]),L(w[F][o][1],w[F][T][1])))
			n.append(L(BS,Aw))
		AW.append(n)
	BT=A('0.88');AX=[[A(1 if B==C else 0)for C in C(6)]for B in C(6)];Ax=[A(0)]*6;BU=O
	for P in C(6):
		g=Z(AW[P][P],BT)
		for F in C(P):g=Z(g,L(d(AX[P][F]),Ax[F]))
		if g[0]<=0:BU=K;break
		Ax[P]=g
		for r in C(P+1,6):
			Ay=AW[r][P]
			for F in C(P):Ay=Z(Ay,L(L(AX[r][F],AX[P][F]),Ax[F]))
			AX[r][P]=i(Ay,g)
	Az=A(0)
	for o in C(6):
		for T in C(6):Az=S(Az,d(Z(i(A(A7[o][T]),A(A8)),AW[o][T])))
	AY=i(AT(Az),BT)[1];AH=A('1e-4');A3=[]
	for m in C(6):
		n=[]
		for T in C(3):
			x,A0=A(0),A(0)
			for F in C(6):
				if Af[m][F][0]:AG=A(Af[m][F][0]);x=S(x,L(AG,w[T][F][0]));A0=S(A0,L(AG,w[T][F][1]))
			n.append(S(d(x),d(A0)))
		A3.append(n)
	def BV(m):return S(Z(L(m[0][0],Z(L(m[1][1],m[2][2]),L(m[1][2],m[2][1]))),L(m[0][1],Z(L(m[1][0],m[2][2]),L(m[1][2],m[2][0])))),L(m[0][2],Z(L(m[1][0],m[2][1]),L(m[1][1],m[2][0]))))
	AZ=[]
	for o in C(6):
		for T in C(o+1,6):
			BW=[[Z(A3[o][B],A(1))for B in C(3)],[Z(A3[T][B],A(1))for B in C(3)],[A(1)]*3];A_=BV(BW)
			if A_[0]<=D('1e-20')and A_[1]>=D('-1e-20'):continue
			X=[]
			for B0 in C(3):Aa=[A[:]for A in BW];Aa[0][B0]=Aa[1][B0]=AH[1].copy_negate(),AH[0].copy_negate();Aa[2][B0]=A(1);X.append(i(BV(Aa),A_))
			if a(A[0]>0 for A in X):
				BX=O
				for C3 in C(6):
					B1=A(0)
					for F in C(3):B1=S(B1,L(X[F],Z(A3[C3][F],A(1))))
					if B1[1]<Y(AH[0].copy_negate(),D('1e-20')):BX=K;break
				if BX:AZ.append(X)
	B2=H(H(A[0]for A in A)for A in AZ);B3=BL(c(D(1),AH[1]),B2);C4=c(h.ln(B3),AE);Ab=[BM(A)for A in A3[0]];A4=[BM(A)for A in A3[2]];BY=Z(L(Ab[0],A4[1]),L(Ab[1],A4[0]));C5=E(A.copy_abs()for A in i(A4[1],BY));C6=E(A.copy_abs()for A in i(A4[0],BY));AI=V(ceil(M(W(W(c(C5,C6),D(2)),C4))))+2;C7={(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)};B4=0;Ac=D('1e9')
	for BZ in C(-AI,AI+1):
		for Ba in C(-AI,AI+1):
			if(BZ,Ba)in C7:continue
			Bb=[BN(S(L(A(BZ),Ab[B]),L(A(Ba),A4[B])))for B in C(3)]
			if E(A[0]for A in Bb)>=B3:continue
			B4+=1
			for X in AZ:
				Ad=A(0)
				for T in C(3):Ad=S(Ad,L(X[T],Z(Bb[T],A(1))))
				if Ad[0]<Ac:Ac=Ad[0]
	B5=D(0)
	for Bc in(D('-0.5'),D('0.5')):
		for Bd in(D('-0.5'),D('0.5')):
			Ae=A(0)
			for T in C(3):Ae=S(Ae,BN(S(L((Bc,Bc),Ab[T]),L((Bd,Bd),A4[T]))))
			if Ae[1]>B5:B5=Ae[1]
	Be=W(W(BS[1],B5),D('1.01'));B6=At and C2 and BU and B(AZ)==6 and AY<D('3.0e-5')and R(AS(Y(D(1),AY),c(D(1),AY)),k(D(1),AH[0]))>D('1.00004')and B2>D('0.09')and B4==3 and Ac>D('0.40');Bf=V(W(Be,D(A8)).to_integral_value(rounding=BK))
	def C8(vec):
		H=[I(vec[A]*ZK_NUM[A][B]for A in C(6))for B in C(6)];B,A=[],H[:]
		for J in C(6):
			B.append(A)
			if J<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*H_COEFFS[F]
				A=D
		G=Q(AJ([[B[C][A]for C in C(6)]for A in C(6)]));assert G%729==0;return G//729
	Bg=[A for A in AB if BA(A7,A)<=Bf];B7=[A for A in Bg if C8(A)==1];Bh=Ar and Bf<Ai and set(B7)=={(1,0,0,0,0,0),(-1,0,0,0,0,0)};return U(ok=Am==B(AC)and An==0 and Ao==0 and B(AC)==382 and BE<1e-05 and Ar and B6 and Bh,zero_float_geom=O,sigma_inv_exact=O,max_order_dedekind_ok=Ar,disc_Oh=BG,exact_frac_enum_ok=O,certified_interval_ok=B6,rouche_roots_ok=At,G_sym_scale=A8,G_sym_rel_err=M(f"{BE:.2e}"),unit_index1_proved=Bh,unit_box_R2_hi=N(M(Be),4),unit_box_pts=B(Bg),unit_box_units=B(B7),roots_of_unity_exact=B(B7),global_hexagon_proof_ok=B6,eps_G_hi=N(M(AY),8),eps_inf=.0001,V_min_lo=N(M(B2),6),B_max_hi=N(M(B3),4),M_box_bound=AI,inner_nonfacet_units=B4,min_nonfacet_gap_lo=N(M(Ac),6),R2=R2,T_lim_int=Ai,nonzero_pts=B(AB),total_orbits=B(AC),exact1=Am,missed_orbits=An,duplicate_orbits=Ao)
def log2_li(log2x):C=log2x;B=C*L;return C-log2(B)+log2(A+A/B+2./(B*B))
def log2_U_z6(lf,lg):A=2.**log2_li(lf)/6.;B=2.**log2_li(lg)/6.;C=(2.**(.5*lf)/(.5*lf*L)+2.**(.5*lg)/(.5*lg*L))/6.;return log2(A+B+C)
NTT3_PRIMES=161*(1<<53)+1,143*(1<<53)+1,140*(1<<53)+1
NTT2_52_PRIMES=1677690*(1<<40)+1,1677600*(1<<40)+1
@functools.lru_cache(None)
def A2(m,t=A,d=A):
	if m<=1:return 15e1*d
	if m>1<<56:return d*ntt3_F(m)if d>1 else 3.*ntt3_F(ceil(m/2.))+2e1*m
	A=E(2,ceil(log2(m)));B=M(1<<A);C=44.2 if A>55 else 39.7 if A>53 else 29.55 if A>=5 else 29.85 if A>=3 else 30.5;Z=t*C*B*A+d*(15e1*B+(u*B if B>r else D))
	if A<=53:
		if A>=3 and 3*(1<<A-2)>=m:K3=3.*M(1<<A-2);O3=A-2;C3=29.55 if O3>=5 else 29.85 if O3>=3 else 30.5;Z=H(Z,t*C3*K3*O3+d*(328.*K3+(u*K3 if K3>r else D)))
		if A>=4 and 5*(1<<A-3)>=m:K5=5.*M(1<<A-3);O5=A-3;C5=29.55 if O5>=5 else 29.85 if O5>=3 else 30.5;Z=H(Z,t*C5*K5*O5+d*(387.4*K5+(u*K5 if K5>r else D)))
	return Z
def ntt3_F(M_prod):return A2(ceil(E(M_prod,A)))
def fft_F(M_prod):return ntt3_F(M_prod)
def _kar_sb(n):return 6.*n*n+16.*n+2e1 if n<=16 else H(6.*n*n+16.*n+2e1,3.*_kar_sb((n+1)//2)+28.*n)
@functools.lru_cache(None)
def A3(M_prod,two=K):
	G=ceil(E(M_prod,A));Q=E(1,ceil(G/2.));I=5./3. if two else A;D=2. if two else A;C=A2(G,I,D)
	if Q<=512:C=H(C,D*_kar_sb(Q))
	S=NTT2_52_PRIMES[0]*NTT2_52_PRIMES[1]
	for R in(54,52,50,48,46,44):
		F=ceil(G*64./R)
		if F<=1<<40 and F*((1<<R)-1)**2<S:
			B=E(2,ceil(log2(F)));N=16.*D*G;J=M(1<<B);T=29.55 if B>=5 else 29.85 if B>=3 else 30.5;C=H(C,2./3.*I*T*J*B+D*(81.*J+(u*J if J>r else .0))+N)
			if B>=3 and 3*(1<<B-2)>=F:K=3.*M(1<<B-2);O=B-2;U=29.55 if O>=5 else 29.85 if O>=3 else 30.5;C=H(C,2./3.*I*U*K*O+D*(153.*K+(u*K if K>r else .0))+N)
			if B>=4 and 5*(1<<B-3)>=F:L=5.*M(1<<B-3);P=B-3;V=29.55 if P>=5 else 29.85 if P>=3 else 30.5;C=H(C,2./3.*I*V*L*P+D*(193.*L+(u*L if L>r else .0))+N)
	return C
def mul_F(M_prod):return A3(M_prod,K)
def mul2_F(M_prod):return A3(M_prod,O)
KH_SPLIT_CAP=.3
KH_F_CAP=.08
KH_G_CAP=.16
KH_FG_CAP=.2
def A4(lo,hi):return 1.000028*(2.**hi-(2.**lo if lo else 0))/L if lo==0 else 1.000028*2.**hi/L
def pbits(lo,hi,cap=G):A=lo;C=KH_SPLIT_CAP if cap is G else cap;B=.5*hi;F=A4(A,B)if not A or A<B else D;return F+C*A4(E(A,B)if A else B,hi)
A6={}
def AF(pb,leaf=9,L=G,c_leaf=AE):
	F=c_leaf;D=leaf;J=ceil(pb/64.)
	if L is G:
		if D in(6,7)and J>(1<<55):L=51
		else:M=ceil(log2((J+1)/D));return H(AF(pb,D,A,F)for A in C(E(1,M-3),M+2))
	N=J,D,L,F;A=A6.get(N)
	if A is not G:return A
	K=L+4;B=lambda j:D*2**j;O=I(2**(L-A)*(mul_F(2*B(A-1))+s*2*B(A-1))for A in C(1,L+1));P=I(2**(L-A)*(mul2_F(B(A)+K)+2.*s*(B(A-1)+K))for A in C(1,L+1));BL=B(L)
	if J>BL and D in(6,7):BC=(1<<54)-K-2;q_=ceil(J/BC);R_=AD*A2(2*(BC+1),1.,1.)+A2(2*(BC+1),1./3.,0.)+A2(BL+K,1./3.,0.)+q_*(A2(2*(BC+1),2./3.,1.)+A2(BL+K,2./3.,1.)+16.*BL)
	else:R_=AD*mul_F(2*(E(J,BL)+K))
	A=(O+P+R_)/2**L+F;A6[N]=A;return A
def _det_mat(M):
	G=B(M);F=[A[:]for A in M];H=A
	for D in C(G):
		I=E(C(D,G),key=lambda r:Q(F[r][D]))
		if I!=D:F[D],F[I]=F[I],F[D];H=-H
		J=F[D][D];H*=J
		for K in C(D+1,G):
			N=F[K][D]/J
			for L in C(D,G):F[K][L]-=N*F[D][L]
	return H
def DZ(lf,lg,exc,nf=403.5,ng=468.2):
	O=log2_U_z6(lf,lg);E=[]
	for(P,B)in((nf,lf),(ng,lg)):
		R=P/B;S=V(N((B-3e1)*10))
		for T in C(S):I=3e1+T*.1;F=I+.1;J=kappa_rho(R,F/B);E.append((2.**(O-F)*6.*J,J*log(F/I)))
	def W(e_val):
		def G(h):
			B=D;F=A-h
			for(G,H)in E:
				C=G*e_val
				if C<1e2:B+=H*exp(-C*F)
			return A-exp(-B)
		B=A
		for H in C(100):
			F=G(B)
			if Q(F-B)<1e-10:return F
			B=F
		return B
	def K(e_val):
		C=e_val;F=W(C);G=C*(A-F);H=D
		for(I,J)in E:B=I*G;H+=J/I*(A-(A+B)*exp(-B)if B<1e2 else A)
		return F,G-H
	X,L=K(exc);M,G=.01,A
	for Y in C(24):
		H=.5*(M+G)
		if K(H)[1]<=1e1*TEXC_REL:M=H
		else:G=H
	return U(h=X,exc_crit=G,surplus_u=L,stalls=L<=1e1*TEXC_REL)
Am={}
_DESC_CACHE={}
def Da(W_k,Rb,g00):
	K=W_k*sqrt(g00)/Rb;M=N=D;L=120
	for S in C(L):
		B=(S+.5)/L;O=5.*B**4/L;F=sqrt(E(D,A-B*B));N+=O*(32./35.)*F**7;P=D
		for T in C(4):
			G=-F-T/4.*K
			while G<F:
				I=E(-F,G);J=H(F,G+K)
				if J>I:R=D if I<=D<=J else H(Q(I),Q(J));P+=(J-I)*E(D,A-B*B-R*R)**3
				G+=K
		M+=O*(P/4.)
	return M/N
def compute_ledger(track='bn254-gt-dlp',use_db=O,c_tail_z6=G,cap_scale=A,strict_per_owner=O,swar_probe=G,srt_g_cap=G):
	B1=srt_g_cap;B2=strict_per_owner;AS=use_db;r=c_tail_z6;A7=swar_probe;j=cap_scale;AT=load_data();J=AT[Bm];l=AT[AK];E2=AT['filtsim_raw'];m,c,B3=OP['lf'],OP['lg'],OP['exc'];e,P,R,B4=OP['p_min'],OP['p_cut'],OP['p_lat'],OP['lx2'];assert R==OP['p_mid']and B4==c;s,Fp,B5=OP['slack'],OP['slack_b'],OP['w_sb']
	if r is G:r=OP['c_tail_z6']
	if A7 is G:A7=D
	import v32_verify as A8;A9=A8.get_ret2d_exact_w(sys.modules[__name__],pmin=e,B=c,odd=2,bstep=.25)if EXACT_W2D else G;C7=G if EXACT_W2D else A8.get_ret2d_u8(sys.modules[__name__],pmin=e,B=c,odd=2);C8,B6=(A9['get_rg_bin'],A9['get_sf_bin'])if EXACT_W2D else(C7['get_rg'],C7['get_sf_s0']);t=A8.get_exact_23_classes();Fq=t['classes'];AU=ALPHA_F_RAW+t['ex_f_bits'];E3=ALPHA_G_RAW+t['ex_g_bits'];E4=H(A,D7/(J[A1]/M(J['n_in'])));AA=log2_U_z6(m,c);AB=AA+log2(B3)+OP['margin'];AC=J['frac_reg'];E5=J['frac_reg_trunc'];C9=A/AC;AD=A/E5;CA=J['log2_V0']+log2(AC);Y=J['n_in'];B7=J[Ao];assert I(A[2]for A in B7)==J[A1]and I(A[1]for A in J[Bn])==J[Ap]and J[A1]+J[Ap]==Y;n=rho_tab_1024();CB=B(n)-1;B8=A/m;CC=A/c;E6=D6/L;B9=[(B,C,A)for(B,C,A,D)in B7 if A];CD={}
	for(E7,E8,E9)in B9:CD.setdefault(E8,[]).append((E7,E9))
	EA=tuple(CD.items());CE=AG({A[0]for A in B9});CF=AG({A[1]for A in B9});BA,CG,CH=t['u_vf'],t['u_vg'],t['sparse_fg'];BB=B(BA);BC=T.sumprod
	from operator import itemgetter as _ig
	_chb=[[]for _ in C(BB)]
	for(a0,b0,c0)in CH:_chb[b0].append((a0,c0))
	_ch_fast=[(b0,tuple(x[0]for x in rw),_ig(*(x[1]for x in rw))if B(rw)>1 else rw[0][1])for(b0,rw)in y(_chb)if rw]
	def CI(u,ln):
		if u<=A:return A
		E=u*1024.;B=V(E);I=n[B]+(E-B)*(n[B+1]-n[B])if B<CB else rho(u);D=u-A
		if D<=A:F=A
		else:G=D*1024.;C=V(G);F=n[C]+(G-C)*(n[C+1]-n[C])if C<CB else rho(D)
		H=I-E6*F/ln;return H if H>1e-300 else 1e-300
	def AE(d):
		C=P=Q=R=S=D;F=48.*d;J=12.*d;i=.9986*E4;j={A:[CI((A+F-B+AU)*B8,A+F-B+AU)if AS else rho((A+F-B+AU)*B8)for B in BA]for A in CE};T={};U={}
		for A in CF:
			K=A+J;L=[];M=[]
			for G in CG:
				V=s-G
				if V<1e1:L.append(D);M.append(D);continue
				if EXACT_W2D:N=C8(K,s,G)
				else:k=H(484,E(10,ceil(K-G)));N=C8(k,V)
				O=K-G+E3;W=(CI(O*CC,O)if AS else rho(O*CC))*N;L.append(W);M.append(W*N)
			X=[D]*BB;Z=[D]*BB
			for(b0,ws,gt)in _ch_fast:
				if isinstance(gt,int):X[b0]=ws[0]*L[gt];Z[b0]=ws[0]*M[gt]
				else:X[b0]=BC(ws,gt(L));Z[b0]=BC(ws,gt(M))
			T[A]=X;U[A]=Z
		for(A,l)in EA:
			m,n=T[A],U[A];o=A+J
			for(e,f)in l:g=j[e];B=BC(g,m);p=BC(g,n);q=p/B if B>D else D;B*=i;I=f*B;C+=I;P+=f*(B*B);Q+=I*(e+F);R+=I*o;S+=I*q
		h=C/Y;return CA+J+log2(E(h,1e-300)),h,P/Y,Q/C-CONTENT_BITS,R/C,S/C
	u,o=(-.64121,-.64120)if AS else(-.65,-.58);AH,v=AE(u)[0]-AB,AE(o)[0]-AB
	if AH*v>D:u,o=-.75,-.02;AH,v=AE(u)[0]-AB,AE(o)[0]-AB
	BD=G
	for _ in C(9):
		AV=o-v*(o-u)/(v-AH)if v!=AH else .5*(u+o);BD=AE(AV);AW=BD[0]-AB
		if AW<D:u,AH=AV,AW
		else:o,v=AV,AW
		if Q(AW)<1e-10:break
	A2=AV;CJ,BE,EB,BF,BG,EC=BD;CK=sqrt(E(EB-BE*BE,D)/Y)/E(BE,1e-300)/L;CL=sqrt((A-AC)/(J[Bo]*AC))/L;BH=sqrt(CK*CK+CL*CL);CM=CA+12.*A2;AI=2.**CM;p=l[A5];BI=l['GB'];Fr=BI[0][0];ED=_det_mat(p);EE=_det_mat(BI);EF=BI[0][0]/p[0][0];CN=2.**A2;A3=J['ra0']*CN;A4=J['rb0_ga']*CN;CO=A4*sqrt(EF);AX=A3*sqrt(QA_MAX);EG=CO*sqrt(QB_MAX);AY=A/6.*(pi**3/6.)*AX**6/sqrt(ED);AZ=.5*(pi**3/6.)*EG**6/sqrt(EE);S=AZ;f=AY;CP=log2(AY);EH=log2(AZ);BJ=p[0][0];CQ=[[p[A][B]-p[A][0]*p[0][B]/BJ for B in C(1,6)]for A in C(1,6)];EI=_det_mat(CQ);BK=2.*AX/sqrt(BJ);AJ=A/6.*(8.*pi**2/15.)*AX**5/sqrt(EI);g=f/AJ;K=B_A_SHELLS;EJ=[D,.455,.855];i=S/K;assert i+A<1<<51;EK=1<<ceil(log2(i+A));CR=(BK+2.)*(2.*EK)+i*4.;EL=log2(CR);EM=log2(AZ*2.);CS=E((2.**A/B for(D,A,B,C)in w if C=='ll'),default=D);CT=E((2.**A/B for(D,A,B,C)in w if C==d),default=D);EN=log2(E(8.*(i+A)+32.*i+8.*CS,48.*i+8.*(CT+A))+8.25*S+CR);CU=log2(E(8.*(i+A)+32.*i+8.*CS,48.*i+8.*(CT+A))+8.25*S);Aa=p[0][0]/3.;CV=E(Q(An(A,B))for(A,B)in l['EMB_W']);BL=1.00003;EO=BL*A3*A3/Aa;EP=BL*A4*A4/Aa;EQ=6.*log2(E(I(D*(B*EO)**C*((A-B)*EP)**(4-C)for(C,D)in y((3.,14.072,19.9,7.349,A)))for B in(A/5e2 for A in C(501))))-24.*log2(3.);ER=6.*log2(BL*E(((U_BN254+1)*CV+2.)*(A3*A3*QA_MAX/Aa),A4*A4*QB_MAX/Aa)/3.);BM=g/B5+A;ES=0;ET=ceil(BM*B5/g*1.005*1e3)/1e3;BN=U(cr2=BM*B5/g,sb_row=BM,max_sb=ES,frac_reg_analytic=.6586);CW=AF(pbits(0,m,KH_F_CAP),leaf=7,L=G);CW6=AF(pbits(0,m,KH_F_CAP),leaf=6,L=G);CX=AF(pbits(0,e,KH_G_CAP if B1 is G else B1),leaf=8,L=8 if B1 is G else G,c_leaf=C_SRT_G_LEAF);CY=CW+64.,DK+DL;CY6=CW6+64.;CZ=J[Bn];BO=BP=Ca=D;Ab=0;EU={B:[H(A,DM*rho((B+48.*A2-C+AU)*B8))for C in BA]for B in CE};Cb={}
	for Ac in CF:
		Cc=Ac+12.*A2;Cd=[];BQ=[]
		for BR in CG:
			if EXACT_W2D:Ce,Cf=B6(Cc,s,BR)
			else:EV=H(484,E(10,floor(Cc-BR)));Ce,Cf=B6(EV,s-BR)
			Cd.append(Ce);BQ.append(Cf)
		AL=AM=D;Ad=[D]*BB
		for(BS,EW,BT)in CH:AL+=BS*Cd[BT];AM+=BS*BQ[BT];Ad[EW]+=BS*BQ[BT]
		Cb[Ac]=AL,AM,Ad
	for(EX,Ac,AN,Fs)in B7:
		Ab+=AN
		if not AN:continue
		AL,AM,Ad=Cb[Ac];_cf=CY6 if F0_67_ON and EX+48.*A2+1.<=384. else CY[0];EY=AL*(C_NORM_G+CX)+AM*(C_NORM_F+_cf)+BC(EU[EX],Ad)*CY[1];BO+=AN*EY;BP+=AN*AL;Ca+=AN*AM
	Ae=0;BU=Cg=D
	for(Ch,BV)in CZ:
		Ae+=BV
		if EXACT_W2D:BW=A9['get_sf_nonprim'](Ch+12.*A2,s)
		else:EZ=H(484,E(20,V(floor(Ch+12.*A2))));BW,_=B6(EZ,s+A)
		BU+=BV*(BW*C_NORM_G);Cg+=BV*BW
	assert Ab==J[A1]and Ae==J[Ap]and Ab+Ae==Y;BO+=BU;BP+=Cg;BX=BP/Y;Ci=BO/Y+64.*BX;Ea=BU/Y;Eb=Ca/Y;Ec=C_HIT_LO if B2 else 1.8;Cj=A0*(2.**log2_li(P_B1_SPLIT)-2.**log2_li(e));Ck=A0*(2.**log2_li(P)-2.**log2_li(P_B1_SPLIT));Cl=A0*(2.**log2_li(R)-2.**log2_li(P));Ed=Cj+Ck+Cl;BY=[QA_MAX,H(QA_MAX,A-EJ[1]+SC_GUARD_DELTA)];Ft=I(f*(BY[A]/QA_MAX)**3 for A in C(K));Cm=I(AJ*(BY[A]/QA_MAX)**2.5 for A in C(K));Cn=AD*S_B1A_SEC;Ee=AD*S_B1B_SEC;Ef=AD;Co=AD*S_SC_SEC;Eg=AD*S_LB2_SEC;Eh=C_B1_ROW+2.+C_B1_ROW_RUN*RUNS_B1A_SEC;Ei=C_B1_ROW+2.+C_B1_ROW_RUN*RUNS_B1B_SEC;Ej=C_SB_ENTER_X4+C_B1_ROW_RUN*E(D,RUNS_LB2_SEC-A);Ek=A8.b1_delta_save_per_cell(sys.modules[__name__],Cn,e)if B2 else D;Cp=(_WKF*B1_PREF_COV*(Cn*log(P_B1_SPLIT/e)+Ee*log(P/P_B1_SPLIT))+Ef*log(R/P))*(Ec*1.004+.06)+(Cj*f*Eh+Ck*f*Ei+Cl*f*C_B1C_ROW+Ed*Cm*28.)/AI-Ek;El=D;assert not w or w[0][0]==P and w[-1][1]==R;BZ=Ba=Cq=Bb=Bc=Cr=Af=D
	for(Ag,Ah,k,Ai)in w:
		AO=A0*(2.**log2_li(Ah)-2.**log2_li(Ag));Em=Da(k,AX,BJ)*Eg
		for En in C(K):Cs=sqrt(BY[En]/QA_MAX);Eo=g*Cs;Ep=AJ*Cs**5;Ct=Eo/M(k)+A;Bb+=AO*Ep*(Ct*Ej if Ai==d else Ct*D8+D9)/AI
		Eq=H(g,2.*k);Er=E(D,g-2.*k);Es=1.005*k;Et=C_B2_INT_X4 if Ai==d else DA+Al;Cu=H(A,2.*k/BK);Aj=A-(A-Cu*Cu)**2.5;Eu=(A-Aj)*C_B2_BND1_HIT+Aj*C_B2_BND_HIT+Al;Ev=(A-Aj)*C_B2_BND1_MISS+Aj*C_B2_BND_MISS+Al;Ew=(Er*Et+Eq*Eu+Es*Ev)/g;Bc+=Em*log(Ah/Ag)*Ew;BZ+=AO;Ba+=AO;Cv=A0*.5*(2.**(2.*Ah)/(2.*Ah*L-A)-2.**(2.*Ag)/(2.*Ag*L-A));Ex=C_LIST_B2 if Ai==d else Be;Ey=DD if Ai==d else DE;Cr+=.5*AO*S*Ex+K*N_SEC_ALLOC*Ey*(Cv/k);Af+=B2_PREFIX_MULT*2.*(8.*(S+K*N_SEC_ALLOC)*(.5*AO)+K*N_SEC_ALLOC*8.*(Cv/k))
	Ez=Ba;P_PT=H(B4,OP.get('p_pt',B4));P_EX=H(B4,E(P_PT,OP.get('p_exc',B4)));Cw_a=log(P_PT/R);Cw_b=log(B4/P_PT);Cw=Cw_a+Cw_b;Cx=(C_LAT_LEAF+PT_FB_EXC if PT_ON else C_LAT_EMIT_V43B+C_LAT_APPLY)+(A7 if A7 else D);Cx_b=(C_LAT_EMIT_V43B+C_LAT_APPLY)+(A7 if A7 else D);Cy=(Cw_a*Cx+Cw_b*Cx_b)*C9+DF;Cz_a=2.*KH_G_CAP*(2.**log2_li(P_PT)-2.**log2_li(R));Cz_b1=2.*KH_G_CAP*(2.**log2_li(P_EX)-2.**log2_li(P_PT));Cz_b2=2.*KH_G_CAP*(2.**log2_li(B4)-2.**log2_li(P_EX));Cz=Cz_a+Cz_b1+Cz_b2;C_=(Cz_a*(C_LAT_LLL+C_LAT_EXC+(PT_CERT_IR+PT_BUILD_IR if PT_ON else D))+Cz_b1*(C_LAT_LLL_2BLO+C_LAT_EXC)+Cz_b2*(C_LAT_LLL_2BHI+C_LAT_EXC_2B))/AI;D0=1.05*Co*(C_SCAN_G8+(DB-1)*(C_SCAN_ZERO-C_SCAN_G8)/g)+1024.*BX*1.05*Co;D1=Cp+Cq+Bb+Bc+Cy+C_+D0+Ci;E_=log2(AI*D1*OP['work_allow']/h);D2=A0*.5*(2.**log2_li(P)-2.**log2_li(e));D3=A0*.5*(2.**log2_li(R)-2.**log2_li(P));Bd=A0*.5*2.**(2.*P_B1_SPLIT)/(2.*P_B1_SPLIT*L-A);Bt=A0*.5*(2.**(2.*P)/(2.*P*L-A)-2.**(2.*P_B1_SPLIT)/(2.*P_B1_SPLIT*L-A));Bu=A0*.5*(2.**(2.*R)/(2.*R*L-A)-2.**(2.*P)/(2.*P*L-A));F0=(D2+A)*(C_LIST_B1*S*x)+(D3+A)*(C_LIST_B1*S)+DC*((Bd*K*N_SEC_B1A*K_RAD_B1A+Bt*K*N_SEC_B1B*K_RAD_B1B)*Bi+Bu*K);Ak=8.*S*D2*x+8.*(Bd*K*N_SEC_B1A*K_RAD_B1A+Bt*K*N_SEC_B1B*K_RAD_B1B)*Bi;Aq=8.*S*D3+16.*Bu*K;F1=C_LIST_B1;F2=M(79151674016786875);F3=M(0x182dba2118d3140c);D4=AY*(A+SC_GUARD_DELTA)**3;Bv=AZ*(A+SC_GUARD_DELTA)**3;import stor_bound as AP;Z=AP.main();assert Z['ok'];q=M(AP.Y);D5=M(AP.N_B);Bw=M(AP.N_SC);F4=D4*(1e3+12.*log2(D4))+Bv*(1e3+12.*log2(Bv))+2.*F2+3.*F3+16.*M(1<<37)+16.*M(1<<27)+5e1*(6.*Bv+8.*f)+2e1*S+1.035*(q+D5)*S+128.*f+q*(4.4*f+8.4*Cm)+128.*q*Bw;F5=log2((F0+Cr+F4)/h);F6=2.**Z['score_rows_total_log2'];F7=2.**Z[Bp];DI=V(ceil(F7/DG));assert DI<1<<26;F8=Z[Bp];Fu=2.**Z[Bq];F9=Z[Bq];Db=18.*S+256.*2.**R;Dc=2.**Z['SB1_log2'];assert 7.*Dc<=.5*f;Dd=log2(Bf+E(2.**CU,M(1<<57))+1072.*Dc);assert Db<M(1<<57);De=64.*S+65536.*2.**P+8.*2.**R;Df=448.*(Bd*8.*N_SEC_B1A+Bt*8.*N_SEC_B1B)+56.*Bu*K if LS64_ON else D;Dg=AG({e,P_B1_SPLIT,P,R}|{(A-.5)/.325 for A in C(6,22)if e<(A-.5)/.325<R});Dh=I(E(1,ceil((8.*S*A0*.5*(2.**log2_li(B)-2.**log2_li(C))*(8. if B<=P else A)+8.*(A0*.5*(2.**(2.*B)/(2.*B*L-A)-2.**(2.*C)/(2.*C*L-A)))*K*(N_SEC_B1A*K_RAD_B1A*8. if B<=P_B1_SPLIT else N_SEC_B1B*K_RAD_B1B*8. if B<=P else 2.)+56.*(A0*.5*(2.**(2.*B)/(2.*B*L-A)-2.**(2.*C)/(2.*C*L-A)))*(64.*N_SEC_B1A if B<=P_B1_SPLIT else 64.*N_SEC_B1B if B<=P else K))/Bf))for(C,B)in zip(Dg[:-1],Dg[1:]));assert Dh<=AP.Y;assert(Ak*8/x+Aq+Af+Df)/q+De<Bf;assert Dd<=Z['list_node_log2'];Fv=6;Di=Z['machine_total_log2'];FA=Di;FB=Z;FC=I(51e1*E(Q(An(l[z][B][A][0],l[z][B][A][1]))for B in C(3))for A in C(6));FD=I((1022. if A==1 else 51e1)*E(Q(An(l[z][B][A][0],l[z][B][A][1]))for B in C(3))for A in C(6));FE=6.*log2(U_BN254*CV*FC**2+FD**2);FF=V(floor(FE/R));Dj=sqrt(E(I((.5 if A>>B&1 else-.5)*CQ[B][D]*(.5 if A>>D&1 else-.5)for B in C(5)for D in C(5))for A in C(32)));FG=2.*AJ*(1.0015+Dj/CO)**5
	def FH(x):
		if B(x)>=12:C,D,E,F,G,H=x[6],x[7],x[8],x[9],x[10],x[11];assert Q(C+(D+E+F+G)/H-A)<.0005;return C*C_UNIT_5+(D*2.*C_UNIT_5+E*3.*C_UNIT_5+F*4.*C_UNIT_5+G*C_GEN_1)/H
		if B(x)==8:return x[7]
		return x[6]*C_UNIT_5+(A-x[6])*C_GEN_1
	def FI(key):
		F=E2[key];A=B(F)
		def C(idx):B=[A[idx]for A in F];C=I(B)/A;G=I((A-C)**2 for A in B)/(A-1)if A>1 else D;return C,sqrt(G/A),E(B)
		K,L,M=C(1);N,O,P=C(2);Q,G,Y=C(3);R,G,S=C(4);T,G,G=C(5);V,G,G=C(6);J=[FH(A)for A in F];W=I(J)/A;X=H(A[14]for A in F)if B(F[0])>=15 else 0;return U(n=A,N_sw_U=K,N_sw_se=L,N_sw_max=M,N_l_U=N,N_l_se=O,N_l_max=P,k5_ev=Q,k5_exp=W,k5_exp_max=E(J),tab_r=R,tab_r_max=S,unit_frac=T,exp_unit=V,min_ncols=X)
	FJ='m184_z6_66.00_66.00_e0.0300_W14_';AQ=[FI(f"{FJ}{A}")for A in C(20,29)];assert a(A['n']>=4 for A in AQ);FK,FL,FM,FN,FO,FP,A9,FQ,Ar=AQ;As=NC27*j if LLA_ON else NU_SW_CAP*j;Dk=As if LLA_ON else NU_L_CAP*j;At=K5_CAP*(K5_LLA if LLA_ON else A);Au=TAB_R_CAP;Bx=NU_L_CAP/NU_SW_CAP;Dl=AA+log2(As);Av=AA+log2(Dk);Aw=5;Ax=(NU_SW_CAP*j/As*(2.*W_ROW*At*Au+r+(LA_MONT4_IR if LA_MONT4_ON else 286.))+2.*r)/Bx if LLA_ON else(W_ROW*At*Au+r)/Bx
	def Dm(lN,m,n):return(A+Bk)*(2.**lN+(0 if LLA_ON else Aw))*(A/m+A/n)+6.
	def FR(lN_cap,m,n):A=Dm(lN_cap,m,n);B=m+n;return log2(4.*B**3*ceil(log2(A))*(fft_F(18.*A)+64e1*A)/h)
	W=G
	for b in(256,384,512,640,768,1024):
		for X in(24,32,40,48):
			AR=2.**Av;Dn=Dm(Av,b,X);By=AR*(A/b+A/X);FS=Dn/By;FT=E(By,(A+Bk)*(AR+(0 if LLA_ON else Aw))/X+4.)/By;FU=(Ax+DS)*(X/b+A)*FS+(A/b+A/X)*(Ax+(Aw*DT+(X-Aw)*DU)+Bj)*FT;FV=(b+X)*Bj;Do=log2((AR*AR*FU+AR*FV+DV+DW+DX+DY+2.**20)/h);Dp=FR(Av,b,X);Dq=log2(2.**Do+2.**Dp)
			if W is G or Dq<W['both']:Ay=2.**Dl;Bz=ceil(X/8.);Dr=NU_SW_CAP*j*2.**AA;Ds=Ay*(256.*Bz+256.*Bz)+(2.*Dr*W_ROW*8.+Dr*(8.+X*32.)if LLA_ON else Ay*W_ROW*8.)+2.**55.04*Bz+65.*2.**53;Dt=(3.*(b+X)*b+b*X)*Dn*32.;FW=log2(Ds+Dt);W=U(la=Do,gen=Dp,both=Dq,m=b,n=X,mem_1own=FW,spmv_mem_log2=log2(Ds),pm_basis_mem_log2=log2(Dt),log2_N_cap=Av,log2_Ns_cap=Dl,c_prod=Ax)
	B_=m,c,B3
	if B_ not in Am:Am[B_]=DZ(m,c,B3,nf=BF,ng=BG)
	C0=Am[B_];Du=CJ-2.25*BH;C1=N(Du,3),N(C0['h'],4),m,c,DESC.CT_CUT,DESC.BOUND_CELL_Q2_ON,DESC.G_HI_ONE_ON,DESC.BOT_R,DESC.SIEVE_HIT
	if C1 not in _DESC_CACHE:_DESC_CACHE[C1]=DESC.evaluate_descent(AT[Bl],rho,fft_F,AF,pbits,log2_rels=Du,peel_h=C0['h'],nf_main=BF,ng_main=BG,lf_main=m,lg_main=c)
	C2=_DESC_CACHE[C1];Az=CJ+2.25*BH;A6=log2(h);A_=E(m,c);FX=(log2(2.**Az*6e3+2.**CP*2e2+2.**EH*2e2)if CANON_EXACT_ON else CP+42.8)-A6;C3=R_BN254.bit_length();FY=1695744+2**17+147456+184320+49152;FZ=92160+2**15+36864+46080+12288;Dv=DESC.Bv((R_BN254*R_BN254).bit_length())[0];Fa=24*(2*(R_BN254*R_BN254).bit_length())*(6.*Dv+4e2)+12*(2*C3)*Dv+1e6;Fb=Az+log2(Fa if SM_CRT_ON else 48*C3*FY+12*C3*FZ)-A6;Fc=log2(2.**53+(PT_GLOBAL_IR if PT_ON else D)+64.*Bw+2.**(Az+30.4)+2.**(Az+14.)+5e2*2.**Az+(2.**57 if LLA_ON else D)+8.*Bw*5e1+Cw*C9*AI/2041.*28.+D5*(257552.+8192.*CX)+(1<<50)*(CW+(CW6 if F0_67_ON else D)))-A6;Fd=log2(1.25506*2.**A_/(A_*L));Fe=Fd+23.4-A6;Ff=A8.split_ntt3_parts(sys.modules[__name__],2.**Az,m,c);Dw=log2(Ff['total_ir'])-A6+A;Fg=ceil(A_-6.+.53);Fh=I(2.**(A_-6.+.53-A-1)*(fft_F(2.**(A+1))+3.*2.**(A+1))for A in C(Fg));Fi=log2(2.*Fh)-A6;C4=U(collection=E_,chi_setup=65.712288,la=W['la'],gen=W['gen'],lists=F5,two_logs=C2['two_log'],canon=FX,sm=Fb,misc=Fc,fb=Fe,split=Dw,gtree=Fi,cert=50.000001,verify=11.000001,wrapper=53.712288)
	if track=='bn254-pairing-inversion':C4['output']=log2(G2_OUTPUT_BOUND/h)
	C5=log2(I(2.**A for A in C4.values()));Ay=ceil(2.**W[Br]);Fj=2.**C5/2.**DR;Dx=U(main_matrix=(5. if LLA_ON else 4.)*Ay/2.**64,filt_cap_h3_given_H3=DQ,split_abort=2.**Dw/(2.**DN-2.**DO/h),descent_wald_retry=D,descent_node_abort=D,descent_repeat_ideal=D,unified_run_meter=Fj,storage_cap_abort=DJ,miller_rabin_64r=2.**69*2.**-128.,group_order_boot_and_sm=(8.+2.*C2['e_trials_per_log'])/R_BN254,numerical_pure_int=D);Dy=A-I(Dx.values());Dz=f"{H(floor(Dy*1e6)/1e6,DP):.6f}";C6=F(Dz);B0=V(-(-(F(39,100)*2**64)//C6));Fk=F(B0,2**64)*C6>=F(39,100);Fl=F(B0-1,2**64)*C6<F(39,100);D_=ceil(C5*1e9)/1e9;E0=log2(A+M(F(B0,2**64))*2.**D_);E1=ceil(E0*1e9);Fm=f"{E1/1e9:.9f}";Fn=a(AQ[B][A]>AQ[B+1][A]for A in('N_sw_U','N_l_U')for B in C(8));Fo=Ar['N_sw_max']<NU_SW_CAP*j and Ar['N_l_max']<NU_L_CAP*j and Ar['k5_exp_max']<At and E(A['tab_r_max']for A in AQ)<Au;return U(track=track,use_db=AS,c_tail_z6=r,cap_scale=j,strict_per_owner=B2,swar_probe=A7,op=OP,pt=U(on=PT_ON,pt_fb_exc=PT_FB_EXC if PT_ON else D,pt_global_ir=PT_GLOBAL_IR if PT_ON else D,c_lat_use=Cx,c_lat_emit=C_LAT_EMIT if PT_ON else C_LAT_EMIT_V43B,c_lat_apply=C_LAT_APPLY,c_lat_leaf=C_LAT_LEAF if PT_ON else C_LAT_EMIT_V43B+C_LAT_APPLY,cert_ir=PT_CERT_IR if PT_ON else D,build_ir=PT_BUILD_IR if PT_ON else D,build_ir_log2=log2(PT_BUILD_IR),n_orb_lat=Cz,lat_lll_c_per_orbit=C_LAT_LLL+C_LAT_EXC+(PT_CERT_IR+PT_BUILD_IR if PT_ON else D)),pool=U(n_total=J[Bo],n_in=Y,n_prim_in=J[A1],frac_reg=AC,frac_reg_analytic=BN['frac_reg_analytic']),geometry=U(log2_U=AA,log2_V=CM,se_bits=BH,log2_Vb=EH,log2_Na=CP,log2_Na_shell=log2(AY/K),log2_N5=log2(AJ),L_b_avg=g,L_max=BK,Ra=N(A3,2),Rb_GA=N(A4,2),sb_row=BN['sb_row'],max_sb=BN['max_sb'],cr2_tight=ET,p_occ_b2=Ba/E(BZ,A),p_ent_b2=Ez/E(BZ,A),nf_rel=BF,ng_rel=BG,r_g=EC,sf=BX,s0=Eb,score_arena_log2=EL,vb_score_log2=EM,b0_blocks=K,n_sc_nodes_exp=Bg,sc_block_exp=Bh,sc_w_subband=DH,sc_guard_delta=SC_GUARD_DELTA,stor_bound=FB,live_score_total_log2=N(log2(F6),4),cs_blocks_max=DI,lat_8b_direct_ptr=O,delta5_blichfeldt=N(Dj,6),n5_disc_ub_log2=N(log2(FG),4),list_1node_ram_log2=Dd,b1_lists_log2=N(log2((Ak+Aq)/q),4),lists_8x_log2=N(log2((Ak*8/x+Aq+Af)/q),4),lists_node_max_log2=N(log2((Ak*8/x+Aq+Af+Df)/q+De),4),b1_band_shards_total=Dh,b1_build_scratch_log2=N(log2(Db),4),emit_1own_ram_log2=F9,score_1node_ram_log2=F8,det_max_pf_lat=FF,b2_1p_ram_log2=EN,b2_build_1p_ram_log2=CU,avg_b2_list_ir=N(F1,3),ram_log2=Di,peak_global_ram_cap_log2=FA,sup_nf_bits=N(EQ,2),sup_ng_bits=N(ER,2)),per_cell=U(total=D1,rep_b0=El,rep_lo=Cp,probe=Cq,occ_sb=Bb,hi_ap=Bc,lat_b2=Cy,lat_lll=C_,scan_zero=D0,cof=Ci,cof_nonprim=N(Ea,6),n_prim_exact=Ab,n_nonprim_exact=Ae,nonprim_bins_n=B(CZ)),la=U(bw=[W['m'],W['n']],log2_N_cap=W['log2_N_cap'],log2_Ns_cap=W[Br],W_row=W_ROW,nu_sw_cap=As,nu_l_cap=Dk,k5_cap=At,tab_r_cap=Au,pf_rl_cap=Bx,c_prod=Ax,spmv_mem_log2=N(W['spmv_mem_log2'],4),pm_basis_mem_log2=N(W['pm_basis_mem_log2'],4),mem_1own_log2=W[Bs],fits_1own=W[Bs]<64.,h3_mode='fixed_instance_deterministic_4cap',ladder_all4_monotonic=Fn,all_runs_28_below_4caps=Fo,filtsim_cur20=FK,filtsim_cur21=FL,filtsim_cur22=FM,filtsim_cur23=FN,filtsim_cur24=FO,filtsim_cur25=FP,filtsim_cur26=A9,filtsim_cur27=FQ,filtsim_cur28=Ar,peel=C0),descent=C2,rows=C4,trim_ir_log2=57. if LLA_ON else .0,exp_run=C5,exp_run_decl=f"{D_:.9f}",fail_terms=Dx,succ_exact=Dy,succ_decl=Dz,K_gate=B0,gate_passes=Fk,gate_prev_fails=Fl,claim_exact=E0,claim_decl=Fm,score_numerator=str(E1))
_OH_U=(1,-1,-1,-1,1,0),(-1,1,1,1,0,0),(1,1,0,1,-1,0),(0,0,1,0,0,1),(-1,0,0,0,0,1),(1,0,0,-1,0,-1),(0,-1,0,-1,1,0),(1,0,0,0,1,-1),(0,1,1,1,0,1),(-3,0,2,1,0,1),(0,1,0,0,0,0),(1,0,-1,0,0,0),(-1,2,2,1,0,1),(-1,0,0,1,0,2),(-1,-1,-1,0,-1,1)
_OHM_CACHE=G
c=G
def AJ(m):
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
	if T.gcd(*a,*b)>1:return K
	global _OHM_CACHE,c
	if c is G:
		if _OHM_CACHE is G:
			F=[[[1 if B==A else 0 for B in C(6)]for A in C(6)]for A in C(6)];R=0
			for E in C(1,6):
				F[E][0]=F[0][E]
				for S in C(E,6):F[E][S]=F[S][E]=_OH_U[R];R+=1
			_OHM_CACHE=F
		F=_OHM_CACHE;c=[[[F[C][A][B]for C in C(6)]for B in C(6)]for A in C(6)]
	U=c;V=T.sumprod;N=[[V(a,U[A][B])for B in C(6)]for A in C(6)];P=[[V(b,U[A][B])for B in C(6)]for A in C(6)];M=T.gcd(AJ(N),AJ(P))
	if M==1:return O
	A=[[A%M for A in A]for A in N+P]+[[M if B==A else 0 for B in C(6)]for A in C(6)]if M else N+P;Y=B(A);J=0
	for I in C(6):
		while O:
			L=[B for B in C(J,Y)if A[B][I]]
			if not L:return K
			if B(L)==1:
				D=L[0]
				if D!=J:A[J],A[D]=A[D],A[J]
				if Q(A[J][I])!=1:return K
				J+=1;break
			D=H(L,key=lambda i:Q(A[i][I]))
			if A[D][I]<0:A[D]=[-A for A in A[D]]
			Z=A[D][I];d=A[D]
			for E in L:
				if E==D:continue
				W=A[E];e=W[I]//Z
				for X in C(I,6):W[X]-=e*d[X]
	return O