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
FP_CL=[24,73,97,79,77,75,73,71,69,67,65,97]
PHI_F3=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2)
WHEEL_OPS=AI(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,emit8_epoch_flush=14,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2)
EMIT8_P_MIN=n(2.**43.5)
EMIT8_P_MAX=n(2.**60.5)
EMIT8_FLUSH_AMORT=.006
_E8_G=[[x/U.G_SC for x in r]for r in U.G]
def _icbrt(n):
	if n<=0:return 0
	x=F(n**(O/3.))
	while(x+1)**3<=n:x+=1
	while x**3>n:x-=1
	return x
def _e8_sh():
	from fractions import Fraction as Fr
	def si(l,h,st=100):d=(h-l)/st;return C(3.*(l+(i+.5)*d)**2*(1.005-(l+(i+.5)*d))**3*d for i in A(st))
	t=si(0.,.855,2000);qs=[.855*((m/64.)**(O/3.))for m in A(65)];sh=[];r2=[];Q9=10**9;C9=(171*Q9)**3;D9=64*200**3
	for m in A(64):
		l,h=qs[m],qs[m+1];sh.append(((h**3-l**3)/.855**3,si(l,h)/t));ql=_icbrt((m*C9)//D9)
		assert(ql*200)**3*64<=m*C9<((ql+1)*200)**3*64
		f_=(Fr(201,200)-Fr(ql,Q9))*U.B2;r2.append(-((-f_.numerator)//f_.denominator))
	return sh,r2
_E8_SH,_E8_R2=_e8_sh()
def _lll6(B,G):
	B=[BY(v)for v in B];Bs=[E]*6;GB=[E]*6;mu=[[s]*6 for _ in A(6)];n2=[s]*6;sp=P.sumprod
	def gs(s0=0):
		for i in A(s0,6):
			b=B[i];v=[a(x)for x in b];m=mu[i]
			for j in A(i):
				c=sp(b,GB[j])/n2[j];m[j]=c;u=Bs[j]
				for l in A(6):v[l]-=c*u[l]
			Bs[i]=v;g=[sp(r,v)for r in G];GB[i]=g;n2[i]=sp(v,g)
	k=1;gs(0)
	while k<6:
		for j in A(k-1,-1,-1):
			q=F(mu[k][j])
			if q:
				Bk,Bj=B[k],B[j]
				for l in A(6):Bk[l]-=q*Bj[l]
				gs(k)
		if n2[k]>=(.99-mu[k][k-1]**2)*n2[k-1]:k+=1
		else:B[k],B[k-1]=B[k-1],B[k];gs(k-1);k=N(k-1,1)
	return B,n2
def _det6(M):
	X=[r[:]for r in M];sg=1;pr=1
	for k in A(6):
		p=next((i for i in A(k,6)if X[i][k]),-1)
		if p<0:return 0
		if p!=k:X[k],X[p]=X[p],X[k];sg=-sg
		pv=X[k][k]
		for i in A(k+1,6):
			for j in A(k+1,6):X[i][j]=(X[i][j]*pv-X[i][k]*X[k][j])//pr
		pr=pv
	return sg*X[5][5]
def _bm6(M):
	X=[r[:]for r in M];Dm=[1];pr=1
	for k in A(6):
		pv=X[k][k]
		if pv<=0:return E
		Dm.append(pv)
		for i in A(k+1,6):
			for j in A(k+1,6):
				num=X[i][j]*pv-X[i][k]*X[k][j]
				if num%pr:return E
				X[i][j]=num//pr
		pr=pv
	return Dm
def _cert_fiber_D(pv,rt):
	i3=H(3,-1,pv);pw=[1]
	for _ in A(5):pw.append(pw[-1]*rt%pv)
	Tv=[C(M.ZK_NUM[i][j]*pw[j]for j in A(6))*i3%pv for i in A(6)]
	if Tv[0]!=1:return E
	B0=[[pv,0,0,0,0,0]]+[([(-Tv[i])%pv]+[1 if j==i else 0 for j in A(1,6)])for i in A(1,6)]
	B,_=_lll6(B0,_E8_G)
	if abs(_det6(B))!=pv or any(C(v[j]*Tv[j]for j in A(6))%pv for v in B):return E
	BG=[[C(v[a_]*U.G[a_][b_]for a_ in A(6))for b_ in A(6)]for v in B]
	return _bm6([[C(BG[i][b_]*B[j][b_]for b_ in A(6))for j in A(6)]for i in A(6)])
from operator import add as _op_ad
def m_gs_ell_dp(Dm,r2l,K=24,G=512):
	rm2=N(r2l);G1=G+1;d0,d1=Dm[0],Dm[1];dn0=G*d1;iq=P.isqrt
	dp=[iq((4*g*rm2*d0)//dn0)+1 for g in A(G1)]
	for ix in A(1,6):
		ni=Dm[ix+1]*G;di=4*K*K*Dm[ix]*rm2;ss=set()
		for j in A(K):
			sh=[];m=0
			while Q:
				c0=2*K*m+j;s0=(c0*c0*ni)//di
				if s0>G:break
				sh.append(s0);c1=2*K*(m+1)-j-1;s1=(c1*c1*ni)//di
				if s1<=G:sh.append(s1)
				m+=1
			sh.sort();ss.add(tuple(sh))
		nd=[0]*G1
		for sh in ss:
			if not sh:continue
			if D(sh)==1:s0=sh[0];nd[s0:]=map(N,nd[s0:],dp[:G1-s0])
			else:
				cu=[0]*G1
				for so in sh:cu[so:]=map(_op_ad,cu[so:],dp[:G1-so])
				nd=BY(map(N,nd,cu))
		dp=nd
	return[dp[o(G,(r2*G+rm2-1)//rm2)]for r2 in r2l]
_E8_FL_C={}
def e8_orbit_flush_ir(pv,rt):
	if not(EMIT8_P_MIN<=pv<=EMIT8_P_MAX)or rt is E:return E
	key=(pv,rt);v=_E8_FL_C.get(key)
	if key in _E8_FL_C:return v
	Dm=_cert_fiber_D(pv,rt)
	if Dm is E:_E8_FL_C[key]=E;return E
	ms=[3*x for x in m_gs_ell_dp(Dm,_E8_R2,K=24,G=512)]
	cp=[16375 if i<U.E8_INNER_SHELLS else 8183 for i in A(64)]
	tm=[(c+9)//4-8 for c in cp]
	if any(m>c-t+1 for m,c,t in A0(ms,cp,tm)):_E8_FL_C[key]=E;return E
	lo=(2.**91.889*1.5184/.34)/pv;fo=s
	for _i,((fa,fl),m,c,t)in enumerate(A0(_E8_SH,ms,cp,tm)):km=(c-t+1)//m;nm=fa*a(U.N_SC);lm=fl*lo;fo+=(nm/km)*(1.75 if _i<U.E8_INNER_SHELLS else 2.05)+(lm/t)*95.+(nm/a(1<<38))*45.5
	r=fo/lo
	if r>.98:r=E
	_E8_FL_C[key]=r;return r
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
HT_NEW=AI(PRICE_ROW=6,PRICE_CAND=27,PRICE_HAND=38,PT_EXTRA=.006,PT_ROWS=1.008,PT_CANDS=1.025)
def Gd(v):A=HT_NEW;return C(A*B for(A,B)in A0([A['PRICE_ROW']-WHEEL_OPS[CR],A['PRICE_CAND'],FP_CL[2]-PT_OLD_HAND+A['PRICE_HAND']]+FP_CL[3:],v))
def _st_f3(v):A,G,H,B,I,C,D,J,K,E,L,F=v;M=(A+2*H+2*B+C)%3;N=(A+2*G+2*B+I+2*C)%3;O=(A+2*G+2*H+B+2*I+2*C)%3;P=(D+2*K+2*E+F)%3;Q=(D+2*J+2*E+L+2*F)%3;R=(D+2*J+2*K+E+2*L+2*F)%3;return M+3*(N+3*(O+3*(P+3*(Q+3*R))))
def _add_st_f3(s1,s2):B=s2;A=s1;C=A%3;A//=3;D=B%3;B//=3;E=A%3;A//=3;F=B%3;B//=3;G=A%3;A//=3;H=B%3;B//=3;I=A%3;A//=3;J=B%3;B//=3;K=A%3;A//=3;L=B%3;B//=3;return(C+D)%3+3*((E+F)%3+3*((G+H)%3+3*((I+J)%3+3*((K+L)%3+3*((A+B)%3)))))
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
	D=a[3]-a[4]+a[5];M=(1,)if D>0 else(-1,)if D<0 else(1,-1);F=E;H=E
	for(B,G)in((a,b),(_mv6(S,a),_mv6(S,b)),(_mv6(S2,a),_mv6(S2,b))):
		I=1
		for J in EK:
			if G[J]!=0:I=1 if G[J]>0 else-1;break
		C=G if I==1 else(-G[0],-G[1],-G[2],-G[3],-G[4],-G[5]);N=C
		for K in M:
			A=B if K==1 else(-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]);L=(K*D,A[3],A[3],A[4],A[5],A[0],A[1],A[2])+N
			if F is E or L>F:F=L;H=A,C
	return H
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
	C=s_idx;A=M.OP['p_lat'];D=M.OP['lx2'];F=A+(D-A)*C/BW;G=A+(D-A)*(C+1)/BW;E=n(2.**F)|1;B=n(2.**G)
	if B&1==0:B-=1
	return E,(B-E)//2+1
def ht_stream(hb):
	K,B,B,B,B,L=M.build_exact_int_geom(M.load_data()[EL]);N=n(F(1764*463.0**2*L));C=[];D=[]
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
			W=_eval_poly(M.W_COEFFS,R,B);S=-((M.U_BN254+1)%B*W+2)%B
			if S!=0:
				E=_sqrt_mod(H(S,-1,B),B)
				if E>0:I.append((R,E))
		if I:X=D(I)//3;Y,E=F.choice(I);Z=E if F.randrange(2)==0 else B-E;break
	a=H(3,-1,B);J=[1]
	for b in A(5):J.append(J[-1]*Y%B)
	T=[C(M.ZK_NUM[D][A]*J[A]for A in A(6))*a%B for D in A(6)];U=T+[-Z*A%B for A in T];c=H(U[0],-1,B);K=[[B if A==0 else 0 for A in A(12)]]
	for V in A(1,12):
		L=-U[V]*c%B
		if L>B//2:L-=B
		K.append([L if A==0 else 1 if A==V else 0 for A in A(12)])
	b,d,e=DESC.bareiss_lll_12d(K,G_sym,1764,1000,A1,3,4,(24,25),Q);ht_orbit._last_rt=Y;return N,B,X,K,d,e,F
def _ht256(q,c,AQ,DM=0.,k_live=None):
	DN=BW;d=k_live or HT_K;FS=DN*d;DO=[];FT=0;C7=[];DP=[];FU=0;del PT_ORB[:];del PT_OLD[:];import pt_verify as I9;FV=[0];FW=HT_SEED_BASE;AD=P.sumprod
	for FX in A(DN):
		IA,AS=ht_stratum(FX);AT=0;AU=[];FY=[]
		for IB in A(d):
			FZ,C8,Fa,C9,V,DQ,Fb=ht_orbit(FW,FX,IB,IA,AS,q);AT+=FZ;FU+=FZ;PT_ORB.append((C8,[A[:]for A in C9],V,DQ,c));Aj=[2.**(log2(AQ[12-A]/AQ[12])+.5*(log2(V[A])-A*log2(c)))for A in A(1,12)];IC,KE=Aj[0],C(Aj[1:]);ID=[[(DQ[B][A]<<32)//V[A+1]if B>A else 0 for A in A(12)]for B in A(12)];IE=[o(K,(V[A+1]<<64)//(V[A]*c))for A in A(12)];BC=N(log2(V[A+1])-log2(V[A])-log2(c)for A in A(12));f['n']+=1;f['fail']+=BC>=0;f[CU]=N(f[CU],BC);IF=[((V[A]*c<<38)+V[A+1]-1)//V[A+1]for A in A(12)];DR=[0]*12
			for B in A(11,-1,-1):IG=P.isqrt((V[B]*c+V[B+1]-1)//V[B+1])+1;DR[B]=IG+C((DR[A]+1)//2 for A in A(B+1,12))
			Fc=[C(DR[A]for A in A(B+1,12))+1 for B in A(12)];IH=[V[A+1]/V[A]for A in A(12)];II=sqrt(a(c));IJ=[O/sqrt(IH[A])for A in A(12)];Fd=[[ID[A][B]for A in A(B+1,12)]for B in A(12)];KF=[[C9[A][B]for A in A(1,12)]for B in A(12)];DS=Ak=0;BJ=BK=CA=BL=BK9=BL9=s;IK=Fb.gauss;IL=Fb.random;IM=O/a(Q32);KG=C9[0];Fe=[((A[0]+2*A[2]+2*A[3]+A[5])%3,(A[0]+2*A[1]+2*A[3]+A[4]+2*A[5])%3,(A[0]+2*A[1]+2*A[2]+A[3]+2*A[4]+2*A[5])%3,(A[6]+2*A[8]+2*A[9]+A[11])%3,(A[6]+2*A[7]+2*A[9]+A[10]+2*A[11])%3,(A[6]+2*A[7]+2*A[8]+A[9]+2*A[10]+2*A[11])%3)for A in C9];Ff,Fg,Fh,Fi,Fj,Fk=Fe[0];IN=tuple(tuple(Fe[A][B]for A in A(1,12))for B in A(6));IO,IP,IQ,IR,IS,IT=IN;IU=IF[0];Fl=Fc[0];IV=Fd[0];Al=WHEEL_OPS;_fl8=e8_orbit_flush_ir(C8,ht_orbit._last_rt);DT=_fl8 is not E;AX=s if DT else .008;_ap8=1.251 if DT else 1.268;DU=a(Al[EO]);Fm=a(Al['emit8_step1'if DT else EP]);BM=a(Al['emit8_last'if DT else'emit9_last']);Fm9=a(Al[EP]);BM9=a(Al['emit9_last']);Am=a(Al[CR]);IW=a(Al['wheel_skip1_stub']);IX=a(Al['wheel_skip2_stub']);IY=P.isqrt((V[0]*c+V[1]-1)//V[1])+1;An=s if 2*IY+3<=128 else 2.
			_rF=[Fd[B][::-1]for B in A(12)];_r1=A(11,0,-1);_e11=O/11.;_iq=P.isqrt
			while Ak<160:
				DV=[IK(s,O)for _ in _r1];IZ=II*IL()**_e11/sqrt(AD(DV,DV));rc=[];DW=Q38;Fn=Q
				for B in _r1:
					AH=-AD(_rF[B],rc)if rc else 0;Fo=F(AH*IM+DV[B-1]*IZ*IJ[B]);rc.append(Fo);BE=p((Fo<<32)-AH);Fp=Fc[B]
					if BE>Fp:
						BF=BE-Fp>>13;BG=BF*BF*IE[B]>>64
						if BG>DW:Fn=A1;break
						DW-=BG
				if not Fn:continue
				Ao=rc[::-1];AR=-AD(IV,Ao);C6=(DW*IU>>64)+1;BH=_iq(C6<<52)+1;Ai=AR-Fl-BH+Q32-1>>32;BI=AR+Fl+BH>>32
				if Ai>BI:continue
				DX=AD(Ao,IO)%3;DY=AD(Ao,IP)%3;DZ=AD(Ao,IQ)%3;Da=AD(Ao,IR)%3;Db=AD(Ao,IS)%3;Dc=AD(Ao,IT)%3;CC=(DX==0 and Da==0 or DY==0 and Db==0 or DZ==0 and Dc==0)|((DX+Ff)%3==0 and(Da+Fi)%3==0 or(DY+Fg)%3==0 and(Db+Fj)%3==0 or(DZ+Fh)%3==0 and(Dc+Fk)%3==0)<<1|((DX+2*Ff)%3==0 and(Da+2*Fi)%3==0 or(DY+2*Fg)%3==0 and(Db+2*Fj)%3==0 or(DZ+2*Fh)%3==0 and(Dc+2*Fk)%3==0)<<2;AJ=BI-Ai+1;DS+=1;Ak+=AJ
				if CC==7:BJ+=DU+Am+An
				elif CC==0:CD=(AJ+127)//128;BJ+=DU+Am+An+(CD-1)*(Am+An+2e1);BK+=(AJ-1)*(Fm+AX)+(BM+AX);BK9+=(AJ-1)*(Fm9+.008)+(BM9+.008);CA+=AJ*(BM+AX)-1+((AJ-1)//9);BL+=AJ*_ap8;BL9+=AJ*1.272
				else:
					BJ+=DU+Am+An;CE=(CC|CC<<3)>>Ai%3&7;Fq=CE in(3,5,6);Ia,Ib=divmod(AJ,3);Ap=Ia*(1 if Fq else 2)+C(1 for A in A(Ib)if not CE>>A&1);CD=(AJ+127)//128;BN=s
					if Ap>=1:
						if CE&1==0:BN=s
						elif CE&2==0:BN=IW
						else:BN=IX
					BK+=BN+(CD-1)*(Am+An+BN+2e1);BK9+=BN+(CD-1)*(Am+An+BN+2e1);CA+=(CD-1)*(Am+An+2e1)
					if Ap>=1:BK+=(Ap-1)*(Fm+AX)+(BM+AX);BK9+=(Ap-1)*(Fm9+.008)+(BM9+.008);CA+=Ap*(BM+AX)+(-1+((Ap-1)//(3 if Fq else 6))if CE&1==0 else 2*((Ap-1)//(3 if Fq else 6)));BL+=Ap*_ap8;BL9+=Ap*1.272
			FT+=Ak;CF=BV(Aj)+IC*(BJ/DS);PT_OLD.append(CF+(BK9+BL9)/Ak)
			if I9.pt_cert(V,DQ,c)[0]:Fr=[Aj[0]*HT_NEW['PT_ROWS'],Aj[1]*HT_NEW['PT_CANDS']]+Aj[2:];CF=Gd(Fr)+Fr[0]*(BJ/DS)+HT_NEW['PT_EXTRA']*(BM+1.+AX+_ap8);Fs=(CA+BL)/Ak+(_fl8 if DT else s)
			else:FV[0]+=1;Fs=(BK+BL)/Ak+(_fl8 if DT else s)
			Ft=CF+Fs;DO.append(F(Ft,2));AU.append((C8,Fa,Ft));FY.append((C8,Fa,CF))
		C7.append((AS,AT,AU));DP.append((AS,AT,FY))
	Fu=BO=Fv=s
	for((AS,AT,AU),(_,_,Dd))in A0(C7,DP):A6=AS*(d-O)/(AT-O);Fu+=A6*C(B*C/A for(A,B,C)in AU)/d;Fv+=A6*C(B*C/A for(A,B,C)in Dd)/d;BO+=A6*C(B/A for(A,B,C)in AU)/d
	BP=Fu/BO;CG=Fv/BO;Fw=Fx=s
	for((AS,AT,AU),(_,_,Dd))in A0(C7,DP):A6=AS*(d-O)/(AT-O);Fy=[B/A*(C-BP)for(A,B,C)in AU];De=C(Fy)/d;Ic=C((A-De)**2 for A in Fy)/(d-1);CH=A6*A6/a(d-2);Fw+=(A6*A6+CH)*(Ic/d)+CH*(De*De);Fz=[B/A*(C-CG)for(A,B,C)in Dd];Df=C(Fz)/d;Id=C((A-Df)**2 for A in Fz)/(d-1);Fx+=(A6*A6+CH)*(Id/d)+CH*(Df*Df)
	Dg=sqrt(Fw)/BO;F_=sqrt(Fx)/BO;Ie=F(BP+3.*Dg,3);Dh=O+N(.03,DM/1e2);If=F(BP+(Dh-O)*(CG+3.*F_)+Dh*3.*Dg,3)
	return DN,d,FS,FT,DO,BP,Dg,CG,F_,Ie,Dh,If,FV,FW,C7,FU
def verify_ht_256orb(k_live=None):
	Bh=M.load_data()[EL];q,_,_,_,_,Ac=M.build_exact_int_geom(Bh);c=n(F(1764*463.0**2*Ac));AQ=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];DN,d,FS,FT,DO,BP,Dg,CG,F_,Ie,Dh,If,FV,FW,C7,FU=_ht256(q,c,AQ,0.,k_live=k_live)
	return AI(ok=Q,prod_256orb_strata=DN,prod_256orb_draws_per_stratum=d,prod_256orb_count=FS,prod_256orb_leaves_sampled=FT,prod_256orb_min_ir=o(DO),prod_256orb_max_ir=N(DO),prod_256orb_wmean_ht_ir=F(BP,3),prod_256orb_se_strat_ir=F(Dg,3),prod_256orb_gauss_wmean_ht_ir=F(CG,4),prod_256orb_gauss_se_strat_ir=F(F_,4),prod_256orb_exact_wmean_ht_ir=F(BP-CG,4),prod_256orb_wmean_plus_3se_ir=Ie,prod_256orb_extrap_factor=F(Dh,4),prod_256orb_extrap_upper_bound_ir=If,prod_256orb_exact_rejection_ht=Q,prod_256orb_uniform_random_root_choice=Q,prod_256orb_pt_fallback_orbits=FV[0],prod_256orb_run=FW,prod_256orb_strata_ht=C7)
def verify_v20_lat_b2_and_srt(seed=20261121):
	Bh=M.load_data()[EL];q,Eb,Ec,R,i,Ac=M.build_exact_int_geom(Bh);Ed=R[3]==[0,0,0,0,-1,0]and R[4]==[0,0,0,0,0,-1]and R[5]==[0,0,0,1,0,0];Cd,H5=Gh(q,Ac);H6=1000*Cd;B2=z(H6)*z(13,20)**11;Ee=n(F(1764*595.**2*Ac));Ce=n((z(Q38*Ee)/B2).__ceil__());Cf=(Q38*Ce>>64)+1;H7=P.isqrt(n((z(Ee)/B2).__ceil__()))+1;Ef=n((z(3,2)**11*H7).__ceil__());Cg=11*((1<<31)+1)*Ef;Eg=As(Cf);H8=Cg+11*Ef+1+Eg+Q32>>32;Ch=Eg+Q32>>13;Eh=Ch*Ch;t=sorted(EH(),key=lambda e:e[1]);H9=all(AE[t[A][0]]<=AE[t[A+1][0]]for A in A(D(t)-1))and all(t[A][2]+1==t[A+1][1]for A in A(D(t)-1))and t[0][1]==0 and t[-1][2]==(1<<40)-1;Ei=C(1 for(A,C,B)in t if AE[A]*AE[A]<=B+1<<52);Ej=C(1 for(A,B,C)in t if AE[A]>Ge(B+1));HA=N(AE[A]/(sqrt(B+O)*67108864.)-O for(A,B,C)in t);Ek=Cd==q[0][0]==753729 and H9 and B2>32*Ac and Ce<=K and Cf<1<<40 and Cg<1<<63 and H8<1<<22 and Ch<1<<32 and Eh<=K;Ci=random.Random(seed^20903);Cj=0;Bi=s
	for El in BY(A(1,2049))+[(1<<A)-1 for A in A(8,41)]+[1<<A for A in A(8,40)]+[1+M.rand_below(Ci.getrandbits,(1<<40)-1)for A in A(19000)]:
		Em=As(El);Ck=sqrt(El)*(1<<26)
		if Em<=Ck:Cj+=1
		En=(Em-Ck)/Ck
		if En>Bi:Bi=En
	Cl=0;Eo=[0]*256;Cm=[0]*256
	for Ep in A(4096):
		B3=Ci.randrange(256);Eq=65535 if Ep<16 else 32768 if Ep<32 else Ci.randrange(65536);At(Eo,B3,Eq);Cn=Cm[B3];Cn=Cn+(Eq&65535)&65535;Cm[B3]=Cn
		if Eo[B3]!=Cm[B3]:Cl+=1
	B4=[];X=101
	while D(B4)<6:
		if M._isp(X)and X not in(2,3,19):
			Er=[A for A in A(X)if _eval_poly(M.H_COEFFS,A,X)==0]
			if D(Er)>=3:
				Es=set();Bj=H(3,-1,X)
				for AB in Er:
					if AB in Es:continue
					AN=_eval_poly(M.SIGMA_NUM,AB,X)*Bj%X;Ad=_eval_poly(M.SIGMA_NUM,AN,X)*Bj%X
					if D({AB,AN,Ad})!=3:continue
					Es.update((AB,AN,Ad));Co=_eval_poly(M.W_COEFFS,AB,X);assert _eval_poly(M.W_COEFFS,AN,X)==Co and _eval_poly(M.W_COEFFS,Ad,X)==Co;Et=-((M.U_BN254+1)%X*Co+2)%X
					if Et==0:continue
					B5=_sqrt_mod(H(Et,-1,X),X)
					if B5>0:
						B4.append((X,(AB,AN,Ad),B5))
						if D(B4)==6:break
		X+=2
	def Eu(a,b,Wa,Wb):
		for B in A(6):
			C=Wa*AV(Eb[B],a)+Wb*AV(Eb[B],b)
			if C<0:return A1
			if C==0:
				D,E=_mv6(Ec[B],a),_mv6(Ec[B],b)
				if _canon_cone_ref(D,E,R,i)<_canon_cone_ref(a,b,R,i):return A1
		return Q
	def HB(a,b):
		D=_canon_cone_ref(a,b,R,i);A=0
		for(B,C)in((a,b),(_mv6(R,a),_mv6(R,b)),(_mv6(i,a),_mv6(i,b))):
			if _canon_cone_ref(B,C,R,i)==D:
				if B in(a,g(-A for A in a))and C in(b,g(-A for A in b)):A+=1
		return A
	Cp,Cq=1,1;Ae=18*Ac;Cr=[]
	for HC in A(-2,3):
		for HD in A(-2,3):
			for HE in A(-2,3):
				for HF in A(-2,3):
					for HG in A(-2,3):
						for HH in A(-3,4):
							Cs=HH,HG,HF,HE,HD,HC
							if not h(Cs):continue
							Ev=AV(q,Cs)
							if Ev<=Ae:Cr.append((Cs,Ev))
	Ct={};Ew={}
	for(HI,HJ)in Cr:
		for(HK,HL)in Cr:
			if HJ+HL>Ae:continue
			A2,A3=_canon_cone_ref(HI,HK,R,i)
			if(A2,A3)not in Ct:
				Bk=HB(A2,A3);Ct[A2,A3]=Bk
				if Eu(A2,A3,Cp,Cq):Ew[A2,A3]=Bk
	Cu=0;Ex=0;Ey=0
	for(j,(AB,AN,Ad),B5)in B4:
		Ez={};E_={}
		for((A2,A3),Bk)in Ct.items():
			Af=0
			for F0 in(AB,AN,Ad):
				u=EI(A2,F0,j);Ag=B5*EI(A3,F0,j)%j
				if u==Ag:Af+=1
				if u==(j-Ag)%j:Af+=1
			if Bk==3:Af//=3
			if Af:
				Ez[A2,A3]=Af
				if(A2,A3)in Ew:E_[A2,A3]=Af
		Bj=H(3,-1,j);Cv=[1]
		for _ in A(5):Cv.append(Cv[-1]*AB%j)
		F1=[C(M.ZK_NUM[B][A]*Cv[A]for A in A(6))*Bj%j for B in A(6)];F2=F1+[-B5*A%j for A in F1];HM=H(F2[0],-1,j);AO=[[j if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AP=-F2[U]*HM%j
			if AP>j//2:AP-=j
			AO.append([AP if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC.bareiss_lll_12d(AO,q,Cp,Cq,A1,9,10);HN=[[C(AO[B][C]*q[C][E]*AO[D][E]for C in A(6)for E in A(6))+C(AO[B][6+C]*q[C][E]*AO[D][6+E]for C in A(6)for E in A(6))for D in A(12)]for B in A(12)];v=[1]+[0]*12;Bl=[[0]*12 for A in A(12)]
		for U in A(12):
			for b in A(U+1):
				AC=HN[U][b]
				for B in A(b):AC=(v[B+1]*AC-Bl[U][B]*Bl[b][B])//v[B]
				if b<U:Bl[U][b]=AC
				else:v[U+1]=AC
		HO=[[J((Bl[B][A]<<32)//v[A+1])if B>A else 0 for A in A(12)]for B in A(12)];HP=[G(o(K,(v[A+1]<<64)//(v[A]*Ae)))for A in A(12)];HQ=[G(((v[A]*Ae<<38)+v[A+1]-1)//v[A+1])for A in A(12)];Cw=[0]*12
		for B in A(11,-1,-1):B6=P.isqrt((v[B]*Ae+v[B+1]-1)//v[B+1])+1;Cw[B]=B6+C((Cw[A]+1)//2 for A in A(B+1,12))
		HR=[C(Cw[A]for A in A(B+1,12))+1 for B in A(12)];Bm={};Bn={};F3=[0]*12
		def F4(k,rem,az,cur):
			H=rem;B=0
			for L in A(k+1,12):B=J(B-J(HO[L][k]*F3[L]))
			T=G(Ar(H,HQ[k])+1);M=As(T);F=HR[k];U=(1 if k==0 else 0)if az else J(B-F-M+Q32-1)>>32;V=J(B+F+M)>>32;N=AO[k];W=HP[k]
			for C in A(U,V+1):
				if k==0:
					O=[cur[A]+C*N[A]for A in A(12)];I,K=g(O[:6]),g(O[6:])
					if h(I)and h(K)and AV(q,I)+AV(q,K)<=Ae:
						D,E=_canon_cone_ref(I,K,R,i);Bm[D,E]=Bm.get((D,E),0)+1
						if Eu(D,E,Cp,Cq):Bn[D,E]=Bn.get((D,E),0)+1
				else:
					P=G(p(J((C<<32)-B)));X=P-F if P>F else 0;Q=X>>13;S=Ar(G(Q*Q),W)
					if S<=H:F3[k]=C;F4(k-1,H-S,az and C==0,[cur[A]+C*N[A]for A in A(12)])
		F4(11,Q38,Q,[0]*12)
		if Bm!=Ez or Bn!=E_:Cu+=1
		Ex+=C(Bm.values());Ey+=C(Bn.values())
	def F5(tb):
		A=1
		for B in EK:
			if tb[B]!=0:A=1 if tb[B]>0 else-1;break
		return g(A*B for B in tb)
	def HS(a,b):
		G,L=_mv6(R,a),_mv6(i,a);C=a[3]-a[4]+a[5];H=(1,)if C>0 else(-1,)if C<0 else(1,-1)
		if G==a:M=N(((A*C,A*a[3],A*a[3],A*a[4],A*a[5],A*a[0],A*a[1],A*a[2]),g(A*B for B in a))for A in H)[1];O=N(F5(A)for A in(b,_mv6(R,b),_mv6(i,b)));return 3,M,O
		F=E;D=0;I=E
		for(P,B)in((0,a),(1,G),(2,L)):
			for J in H:
				A=B if J==1 else(-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]);K=J*C,A[3],A[3],A[4],A[5],A[0],A[1],A[2]
				if F is E or K>F:F=K;D=P;I=A
		Q=b if D==0 else _mv6(R,b)if D==1 else _mv6(i,b);return D,I,F5(Q)
	F6={}
	def Cx(base,B0,l0,h0,T12_chk=E,verify_ref=Q,p_div=E,s0_div=E,rho_div=E):
		j=rho_div;h=s0_div;D=B0;k=verify_ref;B=p_div
		if l0>h0:return AI(lvs=0,fast=0,bnd=0,segs=0,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=0)
		F=h0-l0+1
		if not k and B is E:return AI(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=1)
		J=[base[A]+l0*D[A]for A in A(12)];L=_mr_pack_a(J[:6])&K;G=_mr_pack_b(J[6:])<<5&K;A3=_mr_da(D[:6]);A4=_mr_db5(D[6:]);l=N=m=0;n=E
		if B is not E:
			o=B,h,j;I=F6.get(o)
			if I is E:
				A5=H(3,-1,B);Q=[1]
				for AQ in A(5):Q.append(Q[-1]*h%B)
				p=[C(M.ZK_NUM[D][A]*Q[A]for A in A(6))*A5%B for D in A(6)];I=p+[-j*A%B for A in p];F6[o]=I
			n=1;S=P.sumprod(J,I)%B;A6=P.sumprod(D,I)%B
		A7,A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AJ=D;T,U,V,W,X,Y,Z,a,b,c,d,e=J;q,r,s,t,u,v=BT;w,x,y,z,A0,A1=BU
		for AR in A(F):
			if n is not E:
				if S!=0:m+=1
				S=(S+A6)%B
			if-q<=T<=q and-r<=U<=r and-s<=V<=s and-t<=W<=t and-u<=X<=u and-v<=Y<=v and-w<=Z<=w and-x<=a<=x and-y<=b<=y and-z<=c<=z and-A0<=d<=A0 and-A1<=e<=A1:
				f=T,U,V,W,X,Y;g=Z,a,b,c,d,e;AK=_mr_pack_a(f);O=_mr_pack_b(g)
				if L!=AK or G&31!=0 or G>>5!=O or L>=PROD_MA_MR or O>=PROD_MB_MR or O>=1<<59:N+=1
				if k:
					A2,AL,AM=HS(f,g);AN=(A2<<64|G)>>5&K
					if AN!=A2<<59|O:N+=1
					AO,AP=_canon_cone_ref(f,g,R,i)
					if AL!=AO or AM!=AP:l+=1
			else:N+=1
			T+=A7;U+=A8;V+=A9;W+=AA;X+=AB;Y+=AC;Z+=AD;a+=AE;b+=AF;c+=AG;d+=AH;e+=AJ;L=L+A3&K;G=G+A4&K
		return AI(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=l,ae=N,div_err=m,max_sa=1)
	Cy=[((1,0,0,0,0,0),(0,1,0,0,0,0)),((5,0,0,0,0,0),(1,2,-3,4,-1,2)),((-7,0,0,0,0,0),(0,0,1,-2,3,-4)),((1,1,1,0,0,0),(0,1,-1,2,0,-1))]
	for(Cz,HT)in[((0,1,0,0,0,0),(0,1,0,0,0,0)),((0,0,0,1,0,0),(1,-2,3,0,1,-1)),((1,0,1,0,1,0),(0,0,1,0,0,-2))]:HU=_mv6(R,Cz);HV=_mv6(i,Cz);C_=g(Cz[A]+HU[A]+HV[A]for A in A(6));assert _mv6(R,C_)==C_;Cy.append((C_,HT))
	Bo=0
	for(B7,F7)in Cy:
		F8=set();D0,D1=B7,F7
		for _ in A(3):
			for HW in(1,-1):
				for HX in(1,-1):F8.add(_canon_cone_ref(g(HW*A for A in D0),g(HX*A for A in D1),R,i))
			D0,D1=_mv6(R,D0),_mv6(R,D1)
		if D(F8)!=1:Bo+=1
		if B7[3]==0 and B7[4]==0 and B7[5]==0:
			F9=Cx(BY(B7)+BY(F7),[1,0,0,0,0,0,0,1,0,0,0,0],0,4,verify_ref=Q)
			if F9['mm']or F9['ae']:Bo+=1
	A4=random.Random(seed);c=n(F(1764*463.0**2*Ac));AQ=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];HY=sqrt(1764.**6*1e3**6*M._det_mat(Bh['GA'])**2)*Ac**6;Bp=49,51,53,55,57,59,61;D2=0;FA=0;Bq=0;Br=0;Bs=0;B8=0;Bt=0;Bu=0;Bv=0;D3=[];D4=[];D5=[];D6=[];D7=0;D8=0;D9=0;DA=0;FB=0;Bw=[];DB=999.;Bx=0;By=0;Bz=0;B_=0;C0=0
	for HZ in Bp:
		S=(1<<HZ)+1
		while Q:
			if M._isp(S):
				B9=_find_root_h(S)
				if B9 is not E:
					Ha=_eval_poly(M.W_COEFFS,B9,S);FC=-((M.U_BN254+1)%S*Ha+2)%S
					if FC!=0:
						C1=_sqrt_mod(H(FC,-1,S),S)
						if C1>0:break
			S+=2
		Hb=H(3,-1,S);DC=[1]
		for _ in A(5):DC.append(DC[-1]*B9%S)
		FD=[C(M.ZK_NUM[B][A]*DC[A]for A in A(6))*Hb%S for B in A(6)];FE=FD+[-C1*A%S for A in FD];Hc=H(FE[0],-1,S);A5=[[S if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AP=-FE[U]*Hc%S
			if AP>S//2:AP-=S
			A5.append([AP if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC.bareiss_lll_12d(A5,q,1764,1000,A1,3,4,(24,25));FF=[(_mv6(q,A[:6]),_mv6(q,A[6:]))for A in A5];Hd=[[1764*P.sumprod(FF[B][0],A5[A][:6])+1000*P.sumprod(FF[B][1],A5[A][6:])for A in A(12)]for B in A(12)];I=[1]+[0]*12;BA=[[0]*12 for A in A(12)]
		for U in A(12):
			for b in A(U+1):
				AC=Hd[U][b]
				for B in A(b):AC=(I[B+1]*AC-BA[U][B]*BA[b][B])//I[B]
				if b<U:BA[U][b]=AC
				else:I[U+1]=AC
		FG=o(I[A+1]/I[A]for A in A(12));DB=o(DB,log2(FG));assert FG>=a(B2)*.999999;Ah=n((42e2*S*HY/AQ[12])**(O/6.));DD=[[J((BA[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];FH=[G(o(K,(I[A+1]<<64)//(I[A]*Ah)))for A in A(12)];He=[G(((I[A]*Ah<<38)+I[A+1]-1)//I[A+1])for A in A(12)];DE=[0]*12
		for B in A(11,-1,-1):B6=P.isqrt((I[B]*Ah+I[B+1]-1)//I[B+1])+1;DE[B]=B6+C((DE[A]+1)//2 for A in A(B+1,12))
		Hf=[C(DE[A]for A in A(B+1,12))+1 for B in A(12)];C2=[0]*12;DF=[0]*12;C3=[0]*12;BB=[0];FI=[[DD[A][B]for A in A(B+1,12)]for B in A(12)];DG=(I[2]<<38)//(I[1]*Ah);Hg=2*DG;FJ=P.sumprod;Hh=[(_mr_da(A[:6]),_mr_db5(A[6:]))for A in A5];Hi=A_OFF_MR&K,B_OFF_MR<<5&K;AG=[_st_f3(A5[A])for A in A(12)];C4=[E]+[([A<<(3 if B==1 else 0)for A in A(729)],[t[A]<<(3 if B==1 else 0)for A in A(729)],[t[t[A]]<<(3 if B==1 else 0)for A in A(729)])for B in A(1,12)for t in([[_add_st_f3(A,AG[B])for A in A(729)]])];Hj=_add_st_f3(AG[0],AG[0]);Hk=[C4[1][1][A]|((1 if _bad_st_f3(A)else 0)|(2 if _bad_st_f3(_add_st_f3(A,AG[0]))else 0)|(4 if _bad_st_f3(_add_st_f3(A,Hj))else 0))for A in A(729)];Hl=[B for B in Hk for C in A(8)]+[0]*2360
		def DH(k,rem,az,cur,c0_passed=E,st_cur=0,bmask_passed=E,c21=E):
			X=bmask_passed;Y=st_cur;Z=c0_passed;C=cur;M=rem;H=c21;nonlocal Bq,Br,Bs,B8,C0,C0,Bu,Bv;C2[k]+=1;G=-FI[10][0]*C3[11]if k==10 else(-FJ(FI[k],C3[k+1:])if k<11 else 0)
			if G<EF or G>EG:raise AW(f"i64 ck overflow: {G}")
			if k==0 and Z is not E and Z!=G:C0+=1
			O=(M*He[k]>>64)+1
			if O<1 or O>=1<<40:raise AW(f"u40 r2 overflow: {O}")
			a=As(O);N=Hf[k];F=(1 if k==0 else 0)if az else G-N-a+Q32-1>>32;I=G+N+a>>32
			if F>I:return
			D=A5[k];J=Hh[k]
			if k==0:
				if H is not E:
					n=H[0]+F*J[0]&K;b=H[1]+F*J[1]&K;c=[C[A]+F*D[A]for A in A(12)]
					if n!=_mr_pack_a(c[:6])or b&31!=0 or b>>5!=_mr_pack_b(c[6:]):Bv+=1
				if X is not E:
					d=I-F+1;Bu+=d;e=_st_f3(C);f=_add_st_f3(e,AG[0]);o=_bad_st_f3(e),_bad_st_f3(f),_bad_st_f3(_add_st_f3(f,AG[0]));q,r=divmod(d,3);s=F%3
					for Q in(0,1,2):
						g=q+(1 if(Q-s)%3<r else 0)
						if g and bool(X>>Q&1)!=o[Q]:Bt+=g
				L=Cx(C,D,F,I,T12_chk=Ah,verify_ref=BB[0]<400,p_div=S,s0_div=B9,rho_div=C1);BB[0]+=L[CS];Bq+=L['mm'];Br+=L['ae'];Bs+=L[EM]
				if L[EN]>B8:B8=L[EN]
			elif k==1:
				R=I-F+1;t=(2*R*N*DG>>32)+2+R*R;u=(F<<32)-G;h=p(u)>>13;v=h*h*FH[1]>>64;P=M+t-v;i=((2*F+1)*Q32-2*G)*DG>>32;j=-FJ(FI[0][1:],C3[2:])-DD[1][0]*F;T=C4[1][F%3][Y]
				for B in A(F,I+1):
					T=Hl[T];DF[0]+=P<0
					if P>=0:C3[1]=B;DH(0,P,az and B==0,(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),j,0,T&7,(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					P-=i;i+=Hg;j-=DD[1][0]
			else:
				w=FH[k];U=C4[k][F%3][Y]
				for B in A(F,I+1):
					V=(B<<32)-G;l=-V if V<0 else V;x=l-N if l>N else 0;m=x>>13;W=m*m*w>>64;DF[k-1]+=W>M
					if W<=M:C3[k]=B;DH(k-1,M-W,az and B==0,C if B==0 else(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),E,U,E,H if B==0 else(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					U=C4[k][1][U]
		DH(11,Q38,Q,[0]*12,E,0,E,Hi);D2+=BB[0];FA+=C(C2);D3.append(F(C(C2)/N(1,BB[0]),3));FK=[2.**(log2(AQ[12-A]/AQ[12])+.5*(log2(I[A])-A*log2(Ah)))for A in A(1,12)];D4.append(F(C(FK),3));D5.append(F(BV([A+B for(A,B)in A0(C2,DF)])/N(1,BB[0]),2));D6.append(F(BV(FK),2));FL=[[J((BA[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];Hm=[G(o(K,(I[A+1]<<64)//(I[A]*c)))for A in A(12)];BC=N(log2(I[A+1])-log2(I[A])-log2(c)for A in A(12));f['n2']+=1;f['fail2']+=BC>=0;f[CT]=N(f[CT],BC);FM=[G(((I[A]*c<<38)+I[A+1]-1)//I[A+1])for A in A(12)]
		for Hn in FM:Bx=N(Bx,Hn.bit_length())
		DI=[0]*12
		for B in A(11,-1,-1):B6=P.isqrt((I[B]*c+I[B+1]-1)//I[B+1])+1;DI[B]=B6+C((DI[A]+1)//2 for A in A(B+1,12))
		C5=[C(DI[A]for A in A(B+1,12))+1 for B in A(12)];Ho=[I[A+1]/I[A]for A in A(12)];Hp=sqrt(a(c));DJ=0;Hq=0;Hr=0;Hs=0;Ht=0;Hu=0;Hv=0;Hw=0;FN=0
		while DJ<300:
			FO=[A4.gauss(s,O)for A in A(11)];Hx=C(A*A for A in FO);Hy=Hp*A4.random()**(O/11.)/sqrt(Hx);BD=[0]*12;DK=Q38;FP=Q
			for B in A(11,0,-1):
				AH=0
				for b in A(B+1,12):AH=J(AH-J(FL[b][B]*BD[b]))
				B_=N(B_,p(AH).bit_length());BD[B]=n(F(AH/a(Q32)+FO[B-1]*Hy/sqrt(Ho[B])));BE=G(p(J((BD[B]<<32)-AH)));Hz=BE-C5[B]if BE>C5[B]else 0;BF=Hz>>13;FQ=G(BF*BF);Bz=N(Bz,FQ.bit_length());BG=Ar(FQ,Hm[B])
				if BG>DK:FP=A1;break
				DK-=BG
			if not FP:continue
			AR=0
			for b in A(1,12):AR=J(AR-J(FL[b][0]*BD[b]))
			C6=G(Ar(DK,FM[0])+1);By=N(By,C6.bit_length());BH=As(C6);Ai=J(AR-C5[0]-BH+Q32-1)>>32;BI=J(AR+C5[0]+BH)>>32
			if Ai>BI:continue
			H_=[C(BD[A]*A5[A][B]for A in A(1,12))for B in A(12)];w=Cx(H_,A5[0],Ai,BI,T12_chk=c,verify_ref=Q,p_div=S,s0_div=B9,rho_div=C1)
			if w[CS]==0:continue
			Hq+=1;DJ+=w[CS];Hr+=w['fast'];Hs+=w['bnd'];Ht+=w['segs'];Hu+=w['bspl'];Hv+=w['fspl'];Hw+=w['cross'];FN+=w['clips'];D8+=w['mm'];D9+=w['ae'];DA+=w[EM]
		D7+=DJ;FB+=FN;DL=[2.**(log2(AQ[12-A]/AQ[12])+.5*(log2(I[A])-A*log2(c)))for A in A(1,12)];I0=DL[0];KD=C(DL[1:]);I1=BV(DL);I2=a(WHEEL_OPS[EO]+WHEEL_OPS[CR]);I3=I0*I2;I4=a(WHEEL_OPS[EP])+.015;I5=I1+I3+I4+M.C_LAT_APPLY;Bw.append(F(I5,2))
	I6=C(O/A for A in Bp);I7=F(C(O/A*B for(A,B)in A0(Bp,Bw))/I6,2);I8=N(Bw);FR=F(1e2*N(p(A-B)/o(A,B)for(A,B)in A0(D3,D4)),2);DM=F(1e2*N(p(A-B)/o(A,B)for(A,B)in A0(D5,D6)),2)
	DN,d,FS,FT,DO,BP,Dg,CG,F_,Ie,Dh,If,FV,FW,C7,FU=_ht256(q,c,AQ,DM)
	Ig=Bh['GA'];k=[Ig[B][:]+[O if B==A else s for A in A(6)]for B in A(6)]
	for x in A(6):
		G0=N(A(x,6),key=lambda r:p(k[r][x]));k[x],k[G0]=k[G0],k[x];Ih=k[x][x];k[x]=[A/Ih for A in k[x]]
		for BQ in A(6):
			if BQ!=x and k[BQ][x]:Ii=k[BQ][x];k[BQ]=[k[BQ][A]-Ii*k[x][A]for A in A(12)]
	G1=[sqrt(k[A][6+A])for A in A(6)];G2=[F(572.*sqrt(O+M.SC_GUARD_DELTA)*A,1)for A in G1];G3=[F(572.*sqrt(1.764*(O+M.SC_GUARD_DELTA))*A,1)for A in G1];G4=all(G2[A]<BT[A]+O for A in A(6))and all(G3[A]<BU[A]+O for A in A(6))and PROD_MB_MR<1<<59;Y=1024;Ij=16;Ik=16;KH=6;AY=[]
	for Il in A(0,4):
		for Im in A(-4,5):
			for In in A(-4,5):
				for Io in A(-2,3):
					CI=Io,0,0,Il,Im,In
					if h(CI):Ip=C(CI[B]*q[B][C]*CI[C]for B in A(6)for C in A(6));AY.append((Ip,CI))
					if D(AY)>=Y:break
				if D(AY)>=Y:break
			if D(AY)>=Y:break
		if D(AY)>=Y:break
	AY.sort(key=lambda x:x[0]);Di=[A for(B,A)in AY];G5=[Gg(A,EJ,Gf)for A in Di]
	def G6(pa_v):
		A=pa_v;B=A>>50&511;C=(A>>40&1023)-508;D=(A>>30&1023)-508;E=(A>>20&1023)-510
		if A>>10&1023!=512 or A&1023!=512 or not(0<=B<4 and 0<=C<9 and 0<=D<9 and 0<=E<5):return-1
		return B<<11|C<<7|D<<3|E
	CJ=[-1]*8192
	for(Iq,Ir)in BX(G5,1):Dj=G6(Ir);assert Dj>=0 and CJ[Dj]==-1;CJ[Dj]=Iq
	def Is(av):A=av;B=A[0]&65535|(A[1]&65535)<<16|(A[2]&65535)<<32|(A[3]&65535)<<48;C=A[4]&65535|(A[5]&65535)<<16;return G(B),G(C)
	def Aq(v):v&=65535;return v-65536 if v>=32768 else v
	G7=[E]+[Is(A)for A in Di]
	def G8(w0,w1,c_k,p_val,bias_val,inv_p):C=p_val;B=c_k;F=Aq(w0);H=Aq(w0>>16);I=Aq(w0>>32);K=Aq(w0>>48);L=Aq(w1);M=Aq(w1>>16);A=J(F*B[0]);A=J(A+J(H*B[1]));A=J(A+J(I*B[2]));A=J(A+J(K*B[3]));A=J(A+J(L*B[4]));A=J(A+J(M*B[5]));E=G(A+bias_val);N=Ar(E,inv_p);D=G(E-G(N*C));assert D<2*C;return D-C if D>=C else D
	Dk=0;Dl=0;CK=0
	for It in(42,46,48):
		Z=(1<<It)+1
		while Q:
			if M._isp(Z):
				Dm=_find_root_h(Z)
				if Dm is not E:
					Iu=_eval_poly(M.W_COEFFS,Dm,Z);G9=-((M.U_BN254+1)%Z*Iu+2)%Z
					if G9!=0:
						GA=_sqrt_mod(H(G9,-1,Z),Z)
						if GA>0:break
			Z+=2
		Iv=H(3,-1,Z);Dn=[1]
		for _ in A(5):Dn.append(Dn[-1]*Dm%Z)
		GB=[C(M.ZK_NUM[B][A]*Dn[A]for A in A(6))*Iv%Z for B in A(6)];GC=-H(GA,-1,Z)%Z;Iw=[A*GC%Z for A in GB];GD=G(3072*Z);Ix=G((1<<64)//Z);CK=N(CK,(2*GD).bit_length())
		for L in A(Y,0,-1):
			Do,Dp=G7[L];Iy=G8(Do,Dp,Iw,Z,GD,Ix);u=Di[L-1];Iz=C(u[A]*GB[A]for A in A(6))*GC%Z
			if Iy!=Iz:Dk+=1
			Dl+=1
	W=127
	while Q:
		if M._isp(W):
			Dq=_find_root_h(W)
			if Dq is not E:
				I_=_eval_poly(M.W_COEFFS,Dq,W);GE=-((M.U_BN254+1)%W*I_+2)%W
				if GE!=0:
					GF=_sqrt_mod(H(GE,-1,W),W)
					if GF>0:break
		W+=2
	J0=H(3,-1,W);Dr=[1]
	for _ in A(5):Dr.append(Dr[-1]*Dq%W)
	J1=[C(M.ZK_NUM[B][A]*Dr[A]for A in A(6))*J0%W for B in A(6)];J2=-H(GF,-1,W)%W;J3=[A*J2%W for A in J1];J4=G(3072*W);J5=G((1<<64)//W);T=16;BR=(W+T-1)//T;A7=[0]*(Y+1);Ds=[0]*BR;GG=[0]*(Y+1);J6=(1<<47)-1
	for L in A(Y,0,-1):Do,Dp=G7[L];B=G8(Do,Dp,J3,W,J4,J5);A7[L]=B;e=B//T;GG[L]=Ds[e];Ds[e]=(B&T-1)<<47|L
	Dt=0
	for e in A(BR):
		BZ=A4.randint(40,Y);GH=set();CL=Ds[e]
		while CL:
			L=CL&J6
			if L>BZ:break
			GH.add((CL>>47,L));CL=GG[L]
		J7={(A7[A]&T-1,A)for A in A(1,BZ+1)if A7[A]//T==e}
		if GH!=J7:Dt+=1
	A8=[0]*(BR+1)
	for L in A(1,Y+1):A8[A7[L]//T+1]+=1
	for e in A(BR):A8[e+1]+=A8[e]
	Au=[0]*Y;J8=A8[-1]
	for L in A(Y,0,-1):B=A7[L];e=B//T;A8[e+1]-=1;Au[A8[e+1]]=L<<17|B&T-1
	A8=A8[1:]+[J8];Du=0;AK=2048
	for e in A(BR):
		BZ=A4.randint(40,Y);GI=BZ<<17|15
		for CM in(1,-1):
			Dv=[0]*(T*AK);Dw=[0]*(T*AK);J9,GJ=A8[e],A8[e+1];AF=J9;CN=0 if CM>0 else(T-1)*AK
			while AF+4<=GJ:
				JA,JB,JC,GK=Au[AF],Au[AF+1],Au[AF+2],Au[AF+3]
				if GK>GI:break
				for Av in(JA,JB,JC,GK):A9=Av&15;Dx=CN+(A9<<11)if CM>0 else CN-(A9<<11);At(Dv,Dx+(Av>>16>>1),720)
				AF+=4
			while AF<GJ:
				Av=Au[AF];AF+=1
				if Av>GI:break
				A9=Av&15;Dx=CN+(A9<<11)if CM>0 else CN-(A9<<11);At(Dv,Dx+(Av>>16>>1),720)
			for L in A(1,BZ+1):
				if A7[L]//T==e:
					A9=A7[L]&T-1
					if CM<0:A9=T-1-A9
					Dw[A9*AK+L]=Dw[A9*AK+L]+720&65535
			if Dv!=Dw:Du+=1
	l=Ij;Aw=4;AA=0
	for GL in(0,1,(1<<34)+7,(1<<35)-1):
		if G(GL<<15)>=1<<50:AA+=1
		if G(GL<<14)>=1<<49:AA+=1
	for CO in(0,1,32768,(1<<28)-1):
		Dy=G((1<<35)-1<<29|CO)
		if Dy>>29!=(1<<35)-1 or Dy<<35&K!=G(CO<<35):AA+=1
		if G((Dy<<35&K)+((1<<49)-2)&K)!=(CO<<35)+((1<<49)-2):AA+=1
		if G((CO<<35)+((1<<49)-2))>=1<<64:AA+=1
	Dz=0;AZ=l*Ik*8;Ba=[0]*(AZ+1);Ax=[1]+[0]*(l-1)
	for Bb in A(AZ):
		if Bb&7==0:JD=o(A(l),key=lambda s:Ax[s]);D_=JD
		GM=Ax[D_];Ax[D_]=GM+1;Ba[Bb]=G(D_<<29|GM)
	Ba[AZ]=0
	if h(Ba[A]==0 for A in A(AZ)):Dz+=1
	GN=[[[0]*(Y+1)for A in A(Ax[B])]for B in A(l)];E0=[[[0]*(Y+1)for A in A(Ax[B])]for B in A(l)];E1=2041;JE=(1<<35)-1;Aa=[56]*l;E2=[CQ(16384)for A in A(l)];Bc=0;CP=0;Bd=0;GO=BS.Struct('<Q').pack_into;GP=BS.Struct('<Q').unpack_from;JF=BS.Struct('<QQ').pack_into;JG=BS.Struct('<QQ').unpack_from
	def GQ(sid_v,w_lp_v,cnt_v):
		C=sid_v;nonlocal Bd;B=E2[C];JF(B,0,cnt_v|w_lp_v<<16,0);D,H=JG(B,0);E=D&65535;I=D>>16&65535;assert 1<=E<=E1;Bd+=1;F=56;J=GN[C]
		for H in A(E):G=GP(B,F)[0];F+=8;At(J[G>>35],(G&JE)>>1,I)
	GR=M.rand_below;GS=A4.getrandbits
	for GT in A(224):
		E3=752+GT;JH=37000 if GT in(0,223)else 18
		for JI in A(JH):
			L=1+GR(GS,Y);Bb=AZ if JI%500==0 else GR(GS,AZ);JJ=G5[L-1];E4=Ba[Bb];r=E4>>29;GU=E4&(1<<29)-1
			if Bb<AZ:E0[r][GU][L]=E0[r][GU][L]+E3&65535
			JK=CJ[G6(JJ)];GV=G((E4<<35&K)+(JK<<1))
			if GV>=1<<64:AA+=1
			GO(E2[r],Aa[r],GV);Aa[r]+=8
			if Aa[r]&16384:
				if Aa[r]!=16384:AA+=1
				GQ(r,E3,E1);Aa[r]=56;Bc+=1
		for r in A(l):
			GW=Aa[r]-56>>3
			if GW:GQ(r,E3,GW);Aa[r]=56;CP+=1
	E2=E;CJ=E;Ba=E;CV=0
	for CW in A(l):
		JL=1 if CW==0 else 0
		for GX in A(JL,Ax[CW]):
			if GN[CW][GX]!=E0[CW][GX]:CV+=1
	GY=CV==0 and AA==0 and Bd==Bc+CP;JM=l;GZ=[CQ(16384)for A in A(Aw)];Ga=[CQ(16384)for A in A(Aw)];E5=[0]*Aw
	for Ay in A(1,Y+1):AL=A7[Ay]//T%Aw;Gb=E5[AL];GO(GZ[AL],Gb*8,Ay<<17|A7[Ay]&T-1);E5[AL]=Gb+1
	E6=0;Gc=[0]*(T*AK);E7=[0]*(T*AK)
	for Ay in A(1,Y+1):Gi=(A7[Ay]&T-1)*AK+Ay;E7[Gi]=E7[Gi]+720&65535
	for AL in A(Aw):
		Ga[AL][:]=GZ[AL]
		for JN in A(E5[AL]):Gj=GP(Ga[AL],JN*8)[0];At(Gc,((Gj&15)<<11)+(Gj>>16>>1),720)
	if Gc!=E7:E6+=1
	Gk=256;JO=l;E8=0;E9=[0]*l;EA=[A4.randint(1,64)for A in A(Gk)]
	for JP in EA:JQ=o(A(l),key=lambda s:E9[s]);E9[JQ]+=JP
	if N(E9)>C(EA)/a(l)+N(EA)+1e-09:E8+=1
	CX=Bh['GB'];JR=CX[0][0];AM=[[CX[B][A]-CX[B][0]*CX[0][A]/JR for A in A(1,6)]for B in A(1,6)];JS=sqrt(N(C((.5 if B>>C&1 else-.5)*AM[C][D]*(.5 if B>>D&1 else-.5)for C in A(5)for D in A(5))for B in A(32)));JT=8.*P.pi*P.pi/15./sqrt(M._det_mat(AM));m=[AM[B][:]+[O if B==A else s for A in A(5)]for B in A(5)]
	for y in A(5):
		Gl=N(A(y,5),key=lambda r:p(m[r][y]));m[y],m[Gl]=m[Gl],m[y];JU=m[y][y];m[y]=[A/JU for A in m[y]]
		for Be in A(5):
			if Be!=y and m[Be][y]:JV=m[Be][y];m[Be]=[m[Be][A]-JV*m[y][A]for A in A(10)]
	JW=[sqrt(m[A][5+A])for A in A(5)];EB=0;JX,JY,JZ,Ja,Jb=AM[0];Jc,Jd,Je,Jf=AM[1][1:];Jg,Jh,Ji=AM[2][2:];Jj,Jk=AM[3][3:];Jl=AM[4][4]
	for CY in(4.,8.,12.):
		Gm,Gn,Go,Gp,Gq=[n(floor(CY*JW[A]))for A in A(5)];Jm=CY*CY+1e-12;Gr=0
		for Az in A(-Gm,Gm+1):
			Jn=JX*Az*Az;Jo=2.*JY*Az;Jp=2.*JZ*Az;Jq=2.*Ja*Az;Jr=2.*Jb*Az
			for Bf in A(-Gn,Gn+1):
				Js=Jn+Bf*(Jo+Jc*Bf);Jt=Jp+2.*Jd*Bf;Ju=Jq+2.*Je*Bf;Jv=Jr+2.*Jf*Bf
				for CZ in A(-Go,Go+1):
					Jw=Js+CZ*(Jt+Jg*CZ);Jx=Ju+2.*Jh*CZ;Jy=Jv+2.*Ji*CZ
					for EC in A(-Gp,Gp+1):
						Jz=Jw+EC*(Jx+Jj*EC);J_=Jy+2.*Jk*EC
						for Gs in A(-Gq,Gq+1):
							if Jz+Gs*(J_+Jl*Gs)<=Jm:Gr+=1
		if Gr>JT*(CY+JS)**5:EB+=1
	def ED(a,b):
		C=[0]*11
		for D in A(6):
			for B in A(6):C[D+B]+=a[D]*b[B]
		for E in A(10,5,-1):
			F=C[E]
			if F:
				for B in A(6):C[E-6+B]-=F*M.H_COEFFS[B]
		return C[:6]
	def K0(M6):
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
	def Gt(a,b,u_val=M.U_BN254):
		D=[C(a[A]*M.ZK_NUM[A][B]for A in A(6))for B in A(6)];E=[C(b[A]*M.ZK_NUM[A][B]for A in A(6))for B in A(6)];F=ED(D,D);L=[(u_val+1)*A+2*B+C for(A,B,C)in A0(ED(M.W_COEFFS,F),F,ED(E,E))];G=[];B=L[:]
		for N in A(6):
			G.append(B)
			if N<5:
				H=[0]+B[:5];I=B[5]
				if I:
					for J in A(6):H[J]-=I*M.H_COEFFS[J]
				B=H
		K=p(K0([[G[A][B]for A in A(6)]for B in A(6)]));assert K%9**6==0;return K//9**6
	def Gu(P0,xs):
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
	A_=[]
	while D(A_)<64:
		u=[A4.randint(-220,220)for A in A(6)];Ab=[A4.randint(-300,300)for A in A(6)]
		if h(u)and h(Ab)and M.is_ideal_primitive_oh(u,Ab):A_.append(Gt(u,Ab))
	Gv=M._primes_upto(1<<14);Gw=1
	for B0 in Gv:Gw*=B0
	Gx=[]
	for Bg in A(0,64,16):Gx.extend(Gu(Gw,A_[Bg:Bg+16]))
	EE=0
	for(Gy,(K1,K2))in BX(Gx):
		Ca=A_[Gy]
		for B0 in Gv:
			while Ca%B0==0:Ca//=B0
		if Ca!=K1 or A_[Gy]//Ca!=K2:EE+=1
	def K3(n):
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
	def K4(n):
		if n&1==0:return 2
		_g=P.gcd
		for E in A(1,50):
			C=B=2;D=1
			while D==1:
				q=1;c0,b0=C,B
				for _ in A(32):C=(C*C+E)%n;B=(B*B+E)%n;B=(B*B+E)%n;q=q*(C-B)%n
				D=_g(q,n)
				if D==n:
					C,B=c0,b0;D=1
					while D==1:C=(C*C+E)%n;B=(B*B+E)%n;B=(B*B+E)%n;D=_g(p(C-B),n)
			if D!=n:return D
		return n
	def K5(n,small_ps):
		C={}
		for A in small_ps:
			if A*A>n:break
			while n%A==0:C[A]=C.get(A,0)+1;n//=A
		D=[n]if n>1 else[]
		while D:
			B=D.pop()
			if B==1:continue
			if K3(B):C[B]=C.get(B,0)+1
			else:E=K4(B);D.append(E);D.append(B//E)
		return C
	EQ=256;ER=1<<20;K6=M._primes_upto(1024);K7=M._primes_upto(EQ);Gz=1
	for B0 in K7:Gz*=B0
	B1=[]
	while D(B1)<320:
		u=[A4.randint(-4,4)for A in A(6)];Ab=[A4.randint(-6,6)for A in A(6)]
		if h(u)and h(Ab)and M.is_ideal_primitive_oh(u,Ab):
			Cb=Gt(u,Ab,u_val=5)
			if Cb>=1<<25:B1.append(Cb)
	G_=[]
	for Bg in A(0,D(B1),32):G_.extend(Gu(Gz,B1[Bg:Bg+32]))
	ES=0;H0=0;ET=0;H1=0;EU=0;EV=0;EW=1e9;EX=1e9
	for(Cb,(EY,_))in A0(B1,G_):
		K8=log2(Cb);Cc=K5(EY,K6);K9=C(floor(16.*log2(A))for A in Cc if EQ<=A<=ER);KA=h(B>=2 for(A,B)in Cc.items()if EQ<=A<=ER);KB=floor(ceil(K8)/8.);Ag=(KB+1)/16.;EZ=(log2(EY)if EY>1 else s)-K9/16.;Ea=[A for A in Cc if A>ER];H2=EZ<=Ag+.25
		if not Ea:
			if not KA:
				ES+=1;H3=Ag+.25-EZ
				if H3<EW:EW=H3
				if not H2:EU+=1
			else:H0+=1
		else:
			if D(Ea)==1 and Cc[Ea[0]]==1:ET+=1
			else:H1+=1
			H4=EZ-(Ag+.25)
			if H4<EX:EX=H4
			if H2:EV+=1
	KC=Ed and Ek and Cj==0 and Bi<=.0012 and Ei==0 and Ej==0 and Cl==0 and Du==0 and Cu==0 and Bo==0 and Dk==0 and Dl>=3000 and CK<64 and Dt==0 and CV==0 and AA==0 and Dz==0 and EB==0 and E6==0 and GY and E8==0 and Bc>=20 and Bd==Bc+CP and C0==0 and G4 and D2>=10000 and Bq==0 and Br==0 and Bs==0 and B8<=4 and Bt==0 and Bu>=10000 and Bv==0 and FR<=5. and DM<=5. and D7>=2000 and D8==0 and D9==0 and DA==0 and Bx<64 and By<40 and Bz<64 and B_<63 and EE==0 and ES>=10 and ET>=100 and EU==0 and EV==0;return AI(ok=KC,smat_cyclic_a345_ok=Ed,zero_float_fp_enum=Q,strict_u64_i64_umulh_checked=Q,zero_exception_64bit_q38_proved=Ek,cert_min_gsym_exact=Cd,cert_min_gsym_pts_le_5gsc=H5,uncond_min_bk_star_bits=F(log2(a(B2)),3),uncond_inv_max_bits=Ce.bit_length(),uncond_r2_q12_max_bits=Cf.bit_length(),uncond_ck_max_bits=Cg.bit_length(),uncond_d2_max_bits=Eh.bit_length(),isqrt_u40_lut7_errs=Cj,lut4_buckets=D(t),lut4_bucket_violations=Ei,lut4_buckets_above_lut7=Ej,lut4_max_overshoot_pct=F(HA*1e2,4),isqrt_u40_lut7_max_over_pct=F(Bi*1e2,4),staddh_16b_semantic_errs=Cl,b2_x4_prefix_staddh_errs=Du,orbits_6ideal_checked=D(B4),lattice_b2_mismatches=Cu,lattice_b2_raw_hits=Ex,lattice_b2_jvor_hits=Ey,complete_root_to_leaf_orbits=D(Bp),complete_root_to_leaf_leaves=D2,complete_root_to_leaf_nodes=FA,complete_root_to_leaf_mismatches=Bq,complete_root_to_leaf_apply_errs=Br,complete_root_to_leaf_div_errs=Bs,complete_root_to_leaf_max_sa_cones=B8,wheel_tree_leaves_checked=Bu,wheel_tree_state_errs=Bt,swar21_cur_errs=Bv,complete_scaled_nodes_per_leaf_obs=D3,complete_scaled_nodes_per_leaf_pred=D4,complete_scaled_max_rel_err_pct=FR,complete_scaled_fp_ir_obs=D5,complete_scaled_fp_ir_pred=D6,complete_scaled_fp_ir_max_rel_err_pct=DM,prod_exec_leaves=D7,prod_exec_mismatches=D8,prod_exec_apply_errs=D9,prod_exec_div_errs=DA,prod_exec_endpoint_clips=FB,prod_min_bk_star_bits=F(DB,2),prod_max_inv_b2_bits=Bx,prod_max_r2_q12_bits=By,prod_max_d2_bits=Bz,prod_max_ck_bits=B_,prod_12lvl_analytic_ir_per_leaf=Bw,prod_inv_bit_weighted_mean_ir=I7,prod_max_ir=I8,prod_256orb_strata=DN,prod_256orb_draws_per_stratum=d,prod_256orb_count=FS,prod_256orb_leaves_sampled=FT,prod_256orb_min_ir=o(DO),prod_256orb_max_ir=N(DO),prod_256orb_wmean_ht_ir=F(BP,3),prod_256orb_se_strat_ir=F(Dg,3),prod_256orb_gauss_wmean_ht_ir=F(CG,4),prod_256orb_gauss_se_strat_ir=F(F_,4),prod_256orb_exact_wmean_ht_ir=F(BP-CG,4),prod_256orb_wmean_plus_3se_ir=Ie,prod_256orb_extrap_factor=F(Dh,4),prod_256orb_extrap_upper_bound_ir=If,prod_256orb_exact_rejection_ht=Q,prod_256orb_uniform_random_root_choice=Q,prod_256orb_pt_fallback_orbits=FV[0],prod_256orb_run=FW,prod_256orb_strata_ht=C7,beta_ge1_census=AI(orbits_256=f['n'],ge1_256=f['fail'],max_log2_beta_256=F(f[CU],3),orbits_prod=f['n2'],ge1_prod=f['fail2'],max_log2_beta_prod=F(f[CT],3)),prod_256orb_avg_rej_tries=F(FU/a(FS),1),prod_budget_c_lat_leaf=M.C_LAT_LEAF,swar_tie_cases_checked=D(Cy),swar_tie_canon_errs=Bo,barrett_kta_18op_tested=Dl,barrett_kta_18op_errs=Dk,barrett_max_sp_bits=CK,desc_ai_prefix_chain_prime=W,desc_ai_prefix_chain_errs=Dt,score_node_replay_errs=CV,fabric_1hop_addr_errs=AA,b_tab_packing_errs=Dz,discrete_chord_bound_test_errs=EB,fabric_1hop_list_node_errs=E6,fabric_1hop_per_node_bytearray_zero_dict=Q,fabric_1hop_zero_frag_exact_ok=GY,score_nodes_sim=JM,greedy_bound_subbands=Gk,greedy_bound_nodes=JO,greedy_node_bound_errs=E8,fabric_1hop_list_nodes_sim=Aw,logp_bands_1_16b=224,lat_8b_direct_ptr_page_cap=E1,emit_full_pages_flushed=Bc,emit_tail_pages_flushed=CP,emit_pages_streamed=Bd,zero_hash_table_apply=Q,inc_c0_exact_errs=C0,swar_bounds_ok=G4,max_a_prod_coords=G2,max_b_prod_coords=G3,srt_p24_genuine_norms_checked=D(A_),srt_batch_mismatches=EE,e2e_factored_c6_norms_checked=D(B1),e2e_factored_smooth_sqfree=ES,e2e_factored_smooth_p2=H0,e2e_factored_1lp=ET,e2e_factored_multi_lp=H1,gate_0lp_fn=EU,gate_0lp_fp=EV,gate_0lp_min_smooth_margin_b=F(EW,4),gate_0lp_min_1lp_gap_b=F(EX,2))
def v_lb2_lll(Y,c1_,c2_):
	gm=Gh(Y,196608)[0]
	def _c(B,u,v):
		I=P.sumprod;d=[1]+[0]*12;L=[[0]*12 for _ in A(12)];O=[[I(r,x[:6])for r in Y]for x in B];Q_=[[I(r,x[6:])for r in Y]for x in B]
		for e in A(12):
			for j in A(e+1):
				z=I(O[e],B[j][:6])*1764+I(Q_[e],B[j][6:])*1000
				for k in A(j):
					t=d[k+1]*z-L[e][k]*L[j][k]
					if t%d[k]:return A1
					z=t//d[k]
				if j<e:L[e][j]=z
				else:d[e+1]=z
		return all(2*p(L[i][j])<=d[j+1]for i in A(1,12)for j in A(i))and all(v*(d[i-1]*d[i+1]+L[i][i-1]**2)>=u*d[i]**2 for i in A(1,12))
	b=(1<<63)+1
	while Q:
		if b&7 in(1,3)and M._isp(b):
			rt=_find_root_h(b)
			if rt is not E:
				sv=-((M.U_BN254+1)%b*_eval_poly(M.W_COEFFS,rt,b)+2)%b
				if sv:
					sq=_sqrt_mod(H(sv,-1,b),b)
					if sq>0:break
		b+=2
	w=[1]
	for _ in A(5):w.append(w[-1]*rt%b)
	T_=[C(M.ZK_NUM[r][j]*w[j]for j in A(6))*H(3,-1,b)%b for r in A(6)];U_=T_+[-sq*x%b for x in T_];ic=H(U_[0],-1,b)
	K0=[[b if j==0 else 0 for j in A(12)]]+[[-U_[r]*ic%b-(b if-U_[r]*ic%b>b//2 else 0)if j==0 else 1 if j==r else 0 for j in A(12)]for r in A(1,12)]
	B1,s1=DESC.bareiss_lll_12d(K0,Y,1764,1000,Q,3,4);k1=_c(B1,3,4);B2,s2=DESC.bareiss_lll_12d(B1,Y,1764,1000,Q,24,25);k2=_c(B2,24,25)
	ok=gm==753729 and k1 and k2 and all(s['monotone_d_ok']and s['inductive_sr_inv_ok']and s['exact_div_errors']==0 for s in(s1,s2))and s1['swaps']<=c1_ and s2['swaps']<=c2_
	return AI(ok=ok,lat_b2_delta='3/4->24/25',g6_min_exact=gm,p_orbit=b,stage1_swaps=s1['swaps'],stage2_swaps=s2['swaps'],stage1_cap=c1_,stage2_cap=c2_,cert_34_ok=k1,cert_2425_ok=k2)