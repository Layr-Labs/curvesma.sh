_A='PRICE_CAND';q=None;k=map;V=.0;t=tuple;Bs='emit9_step1';DT='chord_enter';DU='max_sa';EM='div_err';EL='t4_geom';T='top_%d';Bt='maxb';Bu='maxb2';Bw='lvs';Bx='wheel_disp4';By=bytearray;AO=list;B9=enumerate;AP=OverflowError;A7=dict;y=False;A0=zip;s=V;p=abs;n=int;j=min;h=any;g=t;a=float;J=True;O=1.;N=max;H=pow;F=round;E=q;D=len;C=sum;A=range;import math as P,random,struct as BB,stor_bound as I;Mt=[24,71,64,92,71,69,67,65,63,61,59,92];OT=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2);Je=A7(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2);EMIT8_P_MIN=1<<39;EMIT8_P_MAX=n(2.**65.5);LQ=.006;E8_LOG2_V_LO=84.55;ON=[[A/I.G_SC for A in A]for A in I.G]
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
A1,_0=AK()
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
def Kv(pv,rt):
	B=pv;J=H(3,-1,B);F=[1]
	for K in A(5):F.append(F[-1]*rt%B)
	G=[C(M._w[D][A]*F[A]for A in A(6))*J%B for D in A(6)]
	if G[0]!=1:return E
	L=[[B,0,0,0,0,0]]+[[-G[C]%B]+[1 if A==C else 0 for A in A(1,6)]for C in A(1,6)];D,K=AL(L,ON)
	if abs(AM(D))!=B or any(C(D[A]*G[A]for A in A(6))%B for D in D):return E
	N=[[C(B[A]*I.G[A][D]for A in A(6))for D in A(6)]for B in D];return AN([[C(N[B][A]*D[E][A]for A in A(6))for E in A(6)]for B in A(6)])
from operator import add as AS
def K9(Dm,r2l,K=24,G=512,cap=0):
	O=cap;Q=r2l;M=N(Q);H=G+1;d,e=Dm[0],Dm[1];f=G*e;g=P.isqrt;E=[g(4*A*M*d//f)+1 for A in A(H)]
	for U in A(1,6):
		if O and E[G]>O:return[O+1]*D(Q)
		V=Dm[U+1]*G;W=4*K*K*Dm[U]*M;X=set()
		for Y in A(K):
			B=[];R=0
			while J:
				Z=2*K*R+Y;I=Z*Z*V//W
				if I>G:break
				B.append(I);a=2*K*(R+1)-Y-1;b=a*a*V//W
				if b<=G:B.append(b)
				R+=1
			B.sort();X.add(t(B))
		C=[0]*H
		for B in X:
			if not B:continue
			c=D(B)
			if c==1:I=B[0];C[I:]=k(N,C[I:],E[:H-I])
			elif c==2:
				L,F=B
				if L<F:C[L:F]=k(N,C[L:F],E[:F-L])
				C[F:]=k(N,C[F:],k(AS,E[F-L:H-L],E[:H-F]))
			else:
				S=[0]*H
				for T in B:S[T:]=k(AS,S[T:],E[:H-T])
				C=AO(k(N,C,S))
		E=C
	return[E[j(G,(A*G+M-1)//M)]for A in Q]
KV={};A2=[139255 if A<I.Mn else 8183 for A in A(64)];A3=64,120,248,504,1016,2040,4088,8184,16376,32760;AT=[(A,C(P.ceil(B*a(I.Ny)/(C-A+1))*1.34+P.ceil(B*a(I.Ny)/a(1<<38))*45.5+16. for((B,D),C)in A0(A1,A2)))for A in A3]
def Ko(pv,rt):
	if not EMIT8_P_MIN<=pv<=EMIT8_P_MAX or rt is E:return E
	B=pv,rt;O=KV.get(B)
	if B in KV:return O
	D=2.**E8_LOG2_V_LO/pv
	if j(B/D+16./A for(A,B)in AT)>1.02:KV[B]=E;return E
	F=Kv(pv,rt)
	if F is E:KV[B]=E;return E
	P=[3*A for A in K9(F,_0,K=24,G=512,cap=69627)];A=E
	for C in A3:
		G=s;H=J
		for((Q,S),K,L)in A0(A1,P,A2):
			if K>L-C+1:H=y;break
			R=(L-C+1)//K;M=Q*a(I.Ny);G+=ceil(M/R)*1.34+ceil(M/a(1<<38))*45.5+16.
		if not H:continue
		N=G/D+16./C
		if A is E or N<A:A=N
	if A is not E and A>1.02:A=E
	KV[B]=A;return A
BC=408,380,355,271,271,271;BD=540,503,470,359,359,359;R=g(2*A+1 for A in BC);S=g(2*A+1 for A in BD);U=[1]
for L in R[:-1]:U.append(U[-1]*L)
NB=[1]
for L in S[:-1]:NB.append(NB[-1]*L)
LM=U[-1]*R[-1];LK=NB[-1]*S[-1];L5=C(BC[A]*U[A]for A in A(6));L4=C(BD[A]*NB[A]for A in A(6));A4,A5,A6,A9,AA,AB=U;AC,AD,AF,AG,AH,AI=NB;W=(1<<64)-1
def Nm(a):return a[0]*A4+a[1]*A5+a[2]*A6+a[3]*A9+a[4]*AA+a[5]*AB&W
def Ne(b):return b[0]*AC+b[1]*AD+b[2]*AF+b[3]*AG+b[4]*AH+b[5]*AI<<5&W
def KZ(a):return L5+a[0]*A4+a[1]*A5+a[2]*A6+a[3]*A9+a[4]*AA+a[5]*AB&W
def KY(b):return L4+b[0]*AC+b[1]*AD+b[2]*AF+b[3]*AG+b[4]*AH+b[5]*AI
J0=1;MS=[];NN=[];Lh=31;PT_SPLIT=1<<58;Op=A7(CW=26,PB=28,CW3=24,EB=26);Oo=A7(CW=28,PB=30,CW3=26,EB=28);N6=150;Ju=700;HT_NEW=A7(PRICE_ROW=5,PRICE_CAND=23,PRICE_HAND=32,PT_EXTRA=.012,PT_ROWS=1.016,PT_CANDS=1.032);Nw=A7(PRICE_ROW=5,PRICE_CAND=23,PRICE_HAND=32,PT_EXTRA=.075,PT_ROWS=1.075,PT_CANDS=1.1)
def BH(v,ht=E,up=E):A=ht or HT_NEW;return C(A*B for(A,B)in A0([A['PRICE_ROW']-Je[Bx],A[_A],Mt[2]-9-Lh+A['PRICE_HAND']]+([up]*8 if up else Mt[3:]),v))
def NJ(v):A,G,H,B,I,C,D,J,K,E,L,F=v;M=(A+2*H+2*B+C)%3;N=(A+2*G+2*B+I+2*C)%3;O=(A+2*G+2*H+B+2*I+2*C)%3;P=(D+2*K+2*E+F)%3;Q=(D+2*J+2*E+L+2*F)%3;R=(D+2*J+2*K+E+2*L+2*F)%3;return M+3*(N+3*(O+3*(P+3*(Q+3*R))))
def If(s1,s2):A=s2;B=s1;C=B%3;B//=3;D=A%3;A//=3;E=B%3;B//=3;F=A%3;A//=3;G=B%3;B//=3;H=A%3;A//=3;I=B%3;B//=3;J=A%3;A//=3;K=B%3;B//=3;L=A%3;A//=3;return(C+D)%3+3*((E+F)%3+3*((G+H)%3+3*((I+J)%3+3*((K+L)%3+3*((B+A)%3)))))
def Io(st):A=st;B=A%3;A//=3;C=A%3;A//=3;D=A%3;A//=3;E=A%3;A//=3;F=A%3;G=A//3;return B==0 and E==0 or C==0 and F==0 or D==0 and G==0
def NS(v):A,G,H,B,I,C,D,J,K,E,L,F=v;return(A+2*H+2*B+C)%3==0 and(D+2*K+2*E+F)%3==0 or(A+2*G+2*B+I+2*C)%3==0 and(D+2*J+2*E+L+2*F)%3==0 or(A+2*G+2*H+B+2*I+2*C)%3==0 and(D+2*J+2*K+E+2*L+2*F)%3==0
def J7(path):B=_Y(path);return{A:B.get(A,-1)for A in Je}
def BE(v,o=0):return C(Mt[A+o]*B for(A,B)in B9(v))
from fractions import Fraction as z;from math import sqrt,ceil,floor,log2;import model_bn254_v6 as M,descent_bn254_v6 as DESC;K=(1<<64)-1;DV=-(1<<63);DW=(1<<63)-1;A8=1<<32;AR=1<<38
def G(x):
	if x<0 or x>K:raise AP(f"u64 overflow: {x}")
	return x
def Q(x):
	if x<DV or x>DW:raise AP(f"i64 overflow: {x}")
	return x
def _Y(path):
	import re;G=re.compile('^\\s+[a-z][a-z0-9.]*\\b');C={};A=E
	for F in I.ko(path):
		D=F.strip()
		if D.startswith('//@seg'):A=D.split()[1];C.setdefault(A,0);continue
		if D.startswith('//@end'):A=E;continue
		B=F.split('//',1)[0].rstrip()
		if A is E or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if G.match(B):C[A]+=1
	return C
def Jn(path):
	from pathlib import Path as H;B=_Y(path);E=[B['k0_body']+B['k0_back'],B['top_2']+B['body_2']+B['k1_exit']];F=H(path).parent/'kernels_desc.s';G=0
	if F.is_file():
		C=_Y(str(F))
		if C.get('top_3\\()_w4',99)<=9 and C.get('body_3\\()_w4',99)<=12 and C.get('handoff3c_w4',99)<=11:G=3
	for D in A(2,11):E.append(B[T%(D+1)]+B['body_%d'%(D+1)]+B[T%D]-G)
	return E,B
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
f=A7(n=0,fail=0,maxb=-999.,n2=0,fail2=0,maxb2=-999.);AE=[0]*((64<<11)+1)
for(AV,d,X)in DX():AE[AV]=P.isqrt(X+1<<52)+1
def Al(r2):
	if r2<1 or r2>=(1<<40)+1:raise AP(f"u40 range error: {r2}")
	A=r2-1;B=64-A.bit_length();C=A<<(B&63)&K;return AE[B<<11|C>>53]
def An(mem,off,w_lp):mem[off]=mem[off]+(w_lp&65535)&65535
B=P.sumprod
def Lo(Mat,v):A=Mat;return B(A[0],v),B(A[1],v),B(A[2],v),B(A[3],v),B(A[4],v),B(A[5],v)
def AQ(G,v):return B(v,(B(G[0],v),B(G[1],v),B(G[2],v),B(G[3],v),B(G[4],v),B(G[5],v)))
def _N(cs,s,p):
	A=0
	for B in reversed(cs):A=(A*s+B)%p
	return A
def DY(v,s,p):
	J=H(3,-1,p);D=s*s%p;E=D*s%p;F=E*s%p;K=F*s%p;C=0;L=M._w
	for G in A(6):
		I=v[G]
		if I:B=L[G];N=(B[0]+B[1]*s+B[2]*D+B[3]*E+B[4]*F+B[5]*K)%p;C=(C+I*N)%p
	return C*J%p
def Ic(n,p):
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
			A=M._Q(b,e,p)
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
	K=[A%p for A in M._f];C=O([0,1],p,K)
	if D(C)<2:C+=[0]*(2-D(C))
	C[1]=(C[1]-1)%p
	while C and C[-1]==0:C.pop()
	Q=P(K,C)
	if D(Q)<4:return[]
	U=random.Random(p);G=[Q];F=[]
	while G:
		B=G.pop()
		if D(B)==2:F.append(-B[0]*H(B[1],-1,p)%p)
		elif D(B)==3:R=H(2*B[2],-1,p);S=Ic((B[1]*B[1]-4*B[2]*B[0])%p,p);F.append((-B[1]+S)*R%p);F.append((-B[1]-S)*R%p)
		else:
			while J:
				V=U.randrange(p);E=O([V,1],(p-1)//2,B)
				if E:E[0]=(E[0]-1)%p
				while E and E[-1]==0:E.pop()
				L=P(B,E)
				if 1<D(L)<D(B):G.append(L);G.append(T(B,L));break
	F.sort();return F
def Iw(p):A=Y(p);return A[0]if A else E
DZ=20,10,0,50,40,30;Z=512,512,512,512,512,512;Fh=512,512,512,0,512,512;b=51,30,20,10,0,41;c=1024,1024,512,512,512,512;EK=0,5,1,2,3,4;e=C(2*Z[A]<<DZ[A]for A in A(6));i=C(2*c[A]<<b[A]for A in A(6))
def Fi(v,sh,bi):
	C=0
	for B in A(6):C|=v[B]+bi[B]<<sh[B]
	return C
def _T(a,b,S,S2):
	D=a[3]-a[4]+a[5];M=(1,)if D>0 else(-1,)if D<0 else(1,-1);F=E;G=E
	for(C,A)in((a,b),(Lo(S,a),Lo(S,b)),(Lo(S2,a),Lo(S2,b))):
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
o=32;Oz=8
def AW(s_idx):
	C=s_idx;A=M.OP['p_lat'];D=M.OP['lx2'];F=A+(D-A)*C/o;G=A+(D-A)*(C+1)/o;E=n(2.**F)|1;B=n(2.**G)
	if B&1==0:B-=1
	return E,(B-E)//2+1
def NZ(hb):
	L,B,B,B,B,N=M._a(M.load_data()[EL]);O=n(F(1764*float(I.R_A_MAX)**2*N));C=[];D=[]
	for E in A(o):
		P,G=AW(E);H=0;J=[]
		for Q in A(Oz):R,K,S,T,U,V,B=KT(hb,E,Q,P,G,L);H+=R;J.append((K,S));D.append((K,[A[:]for A in T],U,V,O))
		C.append((G,H,J))
	return C,D
def KT(hb,s_idx,kd,L_i,M_s,G_sym):
	F=random.Random(hb<<20|s_idx<<8|kd);O=0
	while J:
		O+=1;B=L_i+2*M.Ia(F.getrandbits,M_s)
		if B&7 not in(1,3)or not M.LE(B):continue
		G=M._Q([0,1,0,0,0,0],B,B);G[1]=(G[1]-1)%B;P=M._f if not h(G)else M.K6(G,M._f,B)
		if D(P)<=1:continue
		Q=M._0(P,B)
		if not Q:continue
		I=[];f=M._g%B
		for R in Q:
			X=_N(M._l,R,B);S=-((M._g+1)%B*X+2)%B
			if S!=0:
				E=Ic(H(S,-1,B),B)
				if E>0:I.append((R,E))
		if I:Y=D(I)//3;T,E=F.choice(I);Z=E if F.randrange(2)==0 else B-E;break
	a=H(3,-1,B);K=[1]
	for b in A(5):K.append(K[-1]*T%B)
	U=[C(M._w[D][A]*K[A]for A in A(6))*a%B for D in A(6)];V=U+[-Z*A%B for A in U];c=H(V[0],-1,B);L=[[B if A==0 else 0 for A in A(12)]]
	for W in A(1,12):
		N=-V[W]*c%B
		if N>B//2:N-=B
		L.append([N if A==0 else 1 if A==W else 0 for A in A(12)])
	b,d,e=DESC._d(L,G_sym,1764,1000,y,13,50,((3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16)),J);KT._last_rt=T;return O,B,Y,L,d,e,F
def Da(q,c,AQ,DM=V,k_live=q):
	import model_bn254_v6 as Aa;Ab=Aa.W4_PT_DIET_ON;Ac='emit9_last';A6=o;D=k_live or Oz;BO=A6*D;Ad=[];Ae=0;r=[];A7=[];Af=0;del MS[:];del NN[:];import pt_verify as BP;Ag=[0];Ah=J0;L=P.sumprod
	for Ai in A(A6):
		BQ,R=AW(Ai);S=0;T=[];Aj=[]
		for BR in A(D):
			Ak,g,Al,u,B,h,Am=KT(Ah,Ai,BR,BQ,R,q);S+=Ak;Af+=Ak;MS.append((g,[A[:]for A in u],B,h,c));Z=[2.**(log2(AQ[12-A]/AQ[12])+.5*(log2(B[A])-A*log2(c)))for A in A(1,12)];BS,C6=Z[0],C(Z[1:]);BT=[[(h[C][A]<<32)//B[A+1]if C>A else 0 for A in A(12)]for C in A(12)];BU=[j(K,(B[A+1]<<64)//(B[A]*c))for A in A(12)];An=N(log2(B[A+1])-log2(B[A])-log2(c)for A in A(12));f['n']+=1;f['fail']+=An>=0;f[Bt]=N(f[Bt],An);BV=[((B[A]*c<<38)+B[A+1]-1)//B[A+1]for A in A(12)];A9=[0]*12
			for G in A(11,-1,-1):BW=P.isqrt((B[G]*c+B[G+1]-1)//B[G+1])+1;A9[G]=BW+C((A9[A]+1)//2 for A in A(G+1,12))
			Ao=[C(A9[A]for A in A(B+1,12))+1 for B in A(12)];BX=[B[A+1]/B[A]for A in A(12)];BY=sqrt(a(c));BZ=[O/sqrt(BX[A])for A in A(12)];Ap=[[BT[A][B]for A in A(B+1,12)]for B in A(12)];C7=[[u[A][B]for A in A(1,12)]for B in A(12)];AA=b=0;i=v=w=x=z=AB=s;Ba=Am.gauss;Bb=Am.random;Bc=O/a(A8);C8=u[0];Aq=[((A[0]+2*A[2]+2*A[3]+A[5])%3,(A[0]+2*A[1]+2*A[3]+A[4]+2*A[5])%3,(A[0]+2*A[1]+2*A[2]+A[3]+2*A[4]+2*A[5])%3,(A[6]+2*A[8]+2*A[9]+A[11])%3,(A[6]+2*A[7]+2*A[9]+A[10]+2*A[11])%3,(A[6]+2*A[7]+2*A[8]+A[9]+2*A[10]+2*A[11])%3)for A in u];Ar,As,At,Au,Av,Aw=Aq[0];Bd=t(t(Aq[A][B]for A in A(1,12))for B in A(6));Be,Bf,Bg,Bh,Bi,Bj=Bd;Bk=BV[0];Ax=Ao[0];Bl=Ap[0];Q=Je;AC=Ko(g,KT._last_rt);d=AC is not E;U=s if d else .008;AD=1.251 if d else 1.26 if Ab else 1.272;AE=a(Q[DT]);Ay=a(Q['emit8_step1'if d else Bs]);k=a(Q['emit8_last'if d else Ac]);Az=a(Q[Bs]);A_=a(Q[Ac]);V=a(Q[Bx]);Bm=a(Q['wheel_skip1_stub']);Bn=a(Q['wheel_skip2_stub']);Bo=P.isqrt((B[0]*c+B[1]-1)//B[1])+1;W=s if 2*Bo+3<=128 else 2.;Bp=[Ap[A][::-1]for A in A(12)];B0=A(11,0,-1);Bq=O/11.;Br=P.isqrt
			while b<160:
				AF=[Ba(s,O)for A in B0];Bu=BY*Bb()**Bq/sqrt(L(AF,AF));A1=[];AG=AR;B1=J
				for G in B0:
					B2=-L(Bp[G],A1)if A1 else 0;B3=F(B2*Bc+AF[G-1]*Bu*BZ[G]);A1.append(B3);B4=p((B3<<32)-B2);B5=Ao[G]
					if B4>B5:
						B6=B4-B5>>13;B7=B6*B6*BU[G]>>64
						if B7>AG:B1=y;break
						AG-=B7
				if not B1:continue
				X=A1[::-1];B8=-L(Bl,X);Bv=(AG*Bk>>64)+1;B9=Br(Bv<<52)+1;AH=B8-Ax-B9+A8-1>>32;BA=B8+Ax+B9>>32
				if AH>BA:continue
				AI=L(X,Be)%3;AJ=L(X,Bf)%3;AK=L(X,Bg)%3;AL=L(X,Bh)%3;AM=L(X,Bi)%3;AN=L(X,Bj)%3;A2=(AI==0 and AL==0 or AJ==0 and AM==0 or AK==0 and AN==0)|((AI+Ar)%3==0 and(AL+Au)%3==0 or(AJ+As)%3==0 and(AM+Av)%3==0 or(AK+At)%3==0 and(AN+Aw)%3==0)<<1|((AI+2*Ar)%3==0 and(AL+2*Au)%3==0 or(AJ+2*As)%3==0 and(AM+2*Av)%3==0 or(AK+2*At)%3==0 and(AN+2*Aw)%3==0)<<2;H=BA-AH+1;AA+=1;b+=H
				if A2==7:i+=AE+V+W
				elif A2==0:l=(H+127)//128;i+=AE+V+W+(l-1)*(V+W+2e1);v+=(H-1)*(Ay+U)+(k+U);z+=(H-1)*(Az+.008)+(A_+.008);w+=H*(k+U)-1+(H-1)//9;x+=H*AD;AB+=H*1.272
				else:
					i+=AE+V+W;m=(A2|A2<<3)>>AH%3&7;AO=m in(3,5,6);Bw,By=divmod(H,3);M=Bw*(1 if AO else 2)+C(1 for A in A(By)if not m>>A&1);l=(H+127)//128;Y=s
					if M>=1:
						if m&1==0:Y=s
						elif m&2==0:Y=Bm
						else:Y=Bn
					v+=Y+(l-1)*(V+W+Y+2e1);z+=Y+(l-1)*(V+W+Y+2e1);w+=(l-1)*(V+W+2e1)
					if M>=1:v+=(M-1)*(Ay+U)+(k+U);z+=(M-1)*(Az+.008)+(A_+.008);w+=M*(k+U)+(-1+(M-1)//(3 if AO else 6)if m&1==0 else 2*((M-1)//(3 if AO else 6)));x+=M*AD;AB+=M*1.272
			Ae+=b;A3=BE(Z)+BS*(i/AA);NN.append(A3+(z+AB)/b);AP=g>=PT_SPLIT;Bz=Oo if AP else Op;B_=(Ju if AP else N6)*(1<<64)//10000;e=Nw if AP else HT_NEW
			if BP.K8(B,h,c,gate=B_,geo=Bz)[0]:BB=[Z[0]*e['PT_ROWS'],Z[1]*e['PT_CANDS']]+Z[2:];AS=p(h[2][1])/a(B[2]);C0=p(h[2][0])/a(B[1]);BC=getattr(Aa,'W5_S2_V3_PT58_ON',False);C1={**e,_A:15.+AS}if BC else{**e,_A:16.+12.*AS+4.*(O-AS)*C0}if Ab else e;A3=BH(BB,C1,43. if BC else E)+BB[0]*(i/AA)+e['PT_EXTRA']*(k+1.+U+AD);BD=(w+x)/b+(AC if d else s)
			else:Ag[0]+=1;BD=(v+x)/b+(AC if d else s)
			BF=A3+BD;Ad.append(F(BF,2));T.append((g,Al,BF));Aj.append((g,Al,A3))
		r.append((R,S,T));A7.append((R,S,Aj))
	BG=n=BI=s
	for((R,S,T),(_,_,AT))in A0(r,A7):I=R*(D-O)/(S-O);BG+=I*C(B*C/A for(A,B,C)in T)/D;BI+=I*C(B*C/A for(A,B,C)in AT)/D;n+=I*C(B/A for(A,B,C)in T)/D
	A4=BG/n;AU=BI/n;BJ=BK=s
	for((R,S,T),(_,_,AT))in A0(r,A7):I=R*(D-O)/(S-O);BL=[B/A*(C-A4)for(A,B,C)in T];AV=C(BL)/D;C2=C((A-AV)**2 for A in BL)/(D-1);A5=I*I/a(D-2);BJ+=(I*I+A5)*(C2/D)+A5*(AV*AV);BM=[B/A*(C-AU)for(A,B,C)in AT];AX=C(BM)/D;C3=C((A-AX)**2 for A in BM)/(D-1);BK+=(I*I+A5)*(C3/D)+A5*(AX*AX)
	AY=sqrt(BJ)/n;BN=sqrt(BK)/n;C4=F(A4+3.*AY,3);AZ=O+N(.03,DM/1e2);C5=F(A4+(AZ-O)*(AU+3.*BN)+AZ*3.*AY,3);return A6,D,BO,Ae,Ad,A4,AY,AU,BN,C4,AZ,C5,Ag,Ah,r,Af
def LU(k_live=q):D=M.load_data()[EL];E,B,B,B,B,G=M._a(D);H=n(F(1764*float(I.R_A_MAX)**2*G));K=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];X,L,N,Y,Z,Q,a,C,R,b,S,c,T,U,W,d=Da(E,H,K,V,k_live=k_live);return A7(ok=J,prod_256orb_draws_per_stratum=L,prod_256orb_count=N,prod_256orb_gauss_wmean_ht_ir=F(C,4),prod_256orb_gauss_se_strat_ir=F(R,4),prod_256orb_exact_wmean_ht_ir=F(Q-C,4),prod_256orb_extrap_factor=F(S,4),prod_256orb_exact_rejection_ht=J,prod_256orb_uniform_random_root_choice=J,prod_256orb_pt_fallback_orbits=T[0],prod_256orb_run=U,prod_256orb_strata_ht=W)
def J8(seed=20261121):
	Q0=BB.Struct
	B4=M.load_data()[EL];l,Cw,Cx,R,c,AS=M._a(B4);FM=R[3]==[0,0,0,0,-1,0]and R[4]==[0,0,0,0,0,-1]and R[5]==[0,0,0,1,0,0];Cy,IK=Fj(l,AS);FN=1000*Cy;B5=z(FN)*z(13,20)**11;Cz=n(F(1764*595.**2*AS));Bc=n((z(AR*Cz)/B5).__ceil__());Bd=(AR*Bc>>64)+1;FO=P.isqrt(n((z(Cz)/B5).__ceil__()))+1;C_=n((z(3,2)**11*FO).__ceil__());Be=11*((1<<31)+1)*C_;D0=Al(Bd);FP=Be+11*C_+1+D0+A8>>32;Bf=D0+A8>>13;D1=Bf*Bf;v=sorted(DX(),key=lambda e:e[1]);FQ=all(AE[v[A][0]]<=AE[v[A+1][0]]for A in A(D(v)-1))and all(v[A][2]+1==v[A+1][1]for A in A(D(v)-1))and v[0][1]==0 and v[-1][2]==(1<<40)-1;FR=C(1 for(A,C,B)in v if AE[A]*AE[A]<=B+1<<52);FS=C(1 for(A,B,C)in v if AE[A]>Fg(B+1));IL=N(AE[A]/(sqrt(B+O)*67108864.)-O for(A,B,C)in v);FT=Cy==l[0][0]==753729 and FQ and B5>32*AS and Bc<=K and Bd<1<<40 and Be<1<<63 and FP<1<<22 and Bf<1<<32 and D1<=K;Bg=random.Random(seed^20903);D2=0;Bh=s
	for D3 in AO(A(1,2049))+[(1<<A)-1 for A in A(8,41)]+[1<<A for A in A(8,40)]+[1+M.Ia(Bg.getrandbits,(1<<40)-1)for A in A(19000)]:
		D4=Al(D3);Bi=sqrt(D3)*(1<<26)
		if D4<=Bi:D2+=1
		D5=(D4-Bi)/Bi
		if D5>Bh:Bh=D5
	D6=0;D7=[0]*256;Bj=[0]*256
	for D8 in A(4096):
		Ah=Bg.randrange(256);D9=65535 if D8<16 else 32768 if D8<32 else Bg.randrange(65536);An(D7,Ah,D9);Bk=Bj[Ah];Bk=Bk+(D9&65535)&65535;Bj[Ah]=Bk
		if D7[Ah]!=Bj[Ah]:D6+=1
	B6=[];V=101
	while D(B6)<6:
		if M.LE(V)and V not in(2,3,19):
			DA=[A for A in A(V)if _N(M._f,A,V)==0]
			if D(DA)>=3:
				DB=set();B7=H(3,-1,V)
				for A6 in DA:
					if A6 in DB:continue
					AH=_N(M.Ij,A6,V)*B7%V;AT=_N(M.Ij,AH,V)*B7%V
					if D({A6,AH,AT})!=3:continue
					DB.update((A6,AH,AT));Bl=_N(M._l,A6,V);assert _N(M._l,AH,V)==Bl and _N(M._l,AT,V)==Bl;DC=-((M._g+1)%V*Bl+2)%V
					if DC==0:continue
					Ai=Ic(H(DC,-1,V),V)
					if Ai>0:
						B6.append((V,(A6,AH,AT),Ai))
						if D(B6)==6:break
		V+=2
	def DD(a,b,Wa,Wb):
		for B in A(6):
			C=Wa*AQ(Cw[B],a)+Wb*AQ(Cw[B],b)
			if C<0:return y
			if C==0:
				D,E=Lo(Cx[B],a),Lo(Cx[B],b)
				if _T(D,E,R,c)<_T(a,b,R,c):return y
		return J
	def FU(a,b):
		D=_T(a,b,R,c);A=0
		for(B,C)in((a,b),(Lo(R,a),Lo(R,b)),(Lo(c,a),Lo(c,b))):
			if _T(B,C,R,c)==D:
				if B in(a,g(-A for A in a))and C in(b,g(-A for A in b)):A+=1
		return A
	Bm,Bn=1,1;AU=18*AS;Bo=[]
	for FV in A(-2,3):
		for FW in A(-2,3):
			for FX in A(-2,3):
				for FY in A(-2,3):
					for FZ in A(-2,3):
						for Fa in A(-3,4):
							Bp=Fa,FZ,FY,FX,FW,FV
							if not h(Bp):continue
							DE=AQ(l,Bp)
							if DE<=AU:Bo.append((Bp,DE))
	Bq={};DF={}
	for(Fb,Fc)in Bo:
		for(Fd,Fe)in Bo:
			if Fc+Fe>AU:continue
			w,x=_T(Fb,Fd,R,c)
			if(w,x)not in Bq:
				B8=FU(w,x);Bq[w,x]=B8
				if DD(w,x,Bm,Bn):DF[w,x]=B8
	DG=0;Ff=0;Fk=0
	for(d,(A6,AH,AT),Ai)in B6:
		DH={};DI={}
		for((w,x),B8)in Bq.items():
			AV=0
			for DJ in(A6,AH,AT):
				o=DY(w,DJ,d);AW=Ai*DY(x,DJ,d)%d
				if o==AW:AV+=1
				if o==(d-AW)%d:AV+=1
			if B8==3:AV//=3
			if AV:
				DH[w,x]=AV
				if(w,x)in DF:DI[w,x]=AV
		B7=H(3,-1,d);Br=[1]
		for _ in A(5):Br.append(Br[-1]*A6%d)
		DK=[C(M._w[B][A]*Br[A]for A in A(6))*B7%d for B in A(6)];DL=DK+[-Ai*A%d for A in DK];Fl=H(DL[0],-1,d);AI=[[d if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AJ=-DL[U]*Fl%d
			if AJ>d//2:AJ-=d
			AI.append([AJ if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC._d(AI,l,Bm,Bn,y,9,10);Fm=[[C(AI[B][C]*l[C][E]*AI[D][E]for C in A(6)for E in A(6))+C(AI[B][6+C]*l[C][E]*AI[D][6+E]for C in A(6)for E in A(6))for D in A(12)]for B in A(12)];q=[1]+[0]*12;BA=[[0]*12 for A in A(12)]
		for U in A(12):
			for Z in A(U+1):
				A9=Fm[U][Z]
				for B in A(Z):A9=(q[B+1]*A9-BA[U][B]*BA[Z][B])//q[B]
				if Z<U:BA[U][Z]=A9
				else:q[U+1]=A9
		Fn=[[Q((BA[B][A]<<32)//q[A+1])if B>A else 0 for A in A(12)]for B in A(12)];Fo=[G(j(K,(q[A+1]<<64)//(q[A]*AU)))for A in A(12)];Fp=[G(((q[A]*AU<<38)+q[A+1]-1)//q[A+1])for A in A(12)];Bt=[0]*12
		for B in A(11,-1,-1):Aj=P.isqrt((q[B]*AU+q[B+1]-1)//q[B+1])+1;Bt[B]=Aj+C((Bt[A]+1)//2 for A in A(B+1,12))
		Fq=[C(Bt[A]for A in A(B+1,12))+1 for B in A(12)];BF={};BG={};DM=[0]*12
		def DN(k,rem,az,cur):
			H=rem;B=0
			for K in A(k+1,12):B=Q(B-Q(Fn[K][k]*DM[K]))
			T=G(Ak(H,Fp[k])+1);L=Al(T);F=Fq[k];U=(1 if k==0 else 0)if az else Q(B-F-L+A8-1)>>32;V=Q(B+F+L)>>32;M=AI[k];W=Fo[k]
			for C in A(U,V+1):
				if k==0:
					N=[cur[A]+C*M[A]for A in A(12)];I,J=g(N[:6]),g(N[6:])
					if h(I)and h(J)and AQ(l,I)+AQ(l,J)<=AU:
						D,E=_T(I,J,R,c);BF[D,E]=BF.get((D,E),0)+1
						if DD(D,E,Bm,Bn):BG[D,E]=BG.get((D,E),0)+1
				else:
					O=G(p(Q((C<<32)-B)));X=O-F if O>F else 0;P=X>>13;S=Ak(G(P*P),W)
					if S<=H:DM[k]=C;DN(k-1,H-S,az and C==0,[cur[A]+C*M[A]for A in A(12)])
		DN(11,AR,J,[0]*12)
		if BF!=DH or BG!=DI:DG+=1
		Ff+=C(BF.values());Fk+=C(BG.values())
	def DO(tb):
		A=1
		for B in EK:
			if tb[B]!=0:A=1 if tb[B]>0 else-1;break
		return g(A*B for B in tb)
	def Fr(a,b):
		G,L=Lo(R,a),Lo(c,a);C=a[3]-a[4]+a[5];H=(1,)if C>0 else(-1,)if C<0 else(1,-1)
		if G==a:M=N(((A*C,A*a[3],A*a[3],A*a[4],A*a[5],A*a[0],A*a[1],A*a[2]),g(A*B for B in a))for A in H)[1];O=N(DO(A)for A in(b,Lo(R,b),Lo(c,b)));return 3,M,O
		F=E;D=0;I=E
		for(P,B)in((0,a),(1,G),(2,L)):
			for J in H:
				A=B if J==1 else(-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]);K=J*C,A[3],A[3],A[4],A[5],A[0],A[1],A[2]
				if F is E or K>F:F=K;D=P;I=A
		Q=b if D==0 else Lo(R,b)if D==1 else Lo(c,b);return D,I,DO(Q)
	DP={}
	def Bv(base,B0,l0,h0,T12_chk=E,verify_ref=J,p_div=E,s0_div=E,rho_div=E):
		i=rho_div;j=s0_div;D=B0;k=verify_ref;B=p_div
		if l0>h0:return A7(lvs=0,fast=0,bnd=0,segs=0,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=0)
		F=h0-l0+1
		if not k and B is E:return A7(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=0,ae=0,div_err=0,max_sa=1)
		J=[base[A]+l0*D[A]for A in A(12)];L=KZ(J[:6])&K;G=KY(J[6:])<<5&K;A3=Nm(D[:6]);A4=Ne(D[6:]);l=N=m=0;n=E
		if B is not E:
			o=B,j,i;I=DP.get(o)
			if I is E:
				A5=H(3,-1,B);Q=[1]
				for AQ in A(5):Q.append(Q[-1]*j%B)
				p=[C(M._w[D][A]*Q[A]for A in A(6))*A5%B for D in A(6)];I=p+[-i*A%B for A in p];DP[o]=I
			n=1;S=P.sumprod(J,I)%B;A6=P.sumprod(D,I)%B
		A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AI,AJ=D;T,U,V,W,X,Y,Z,a,b,d,e,f=J;q,r,s,t,u,v=BC;w,x,y,z,A0,A1=BD
		for AR in A(F):
			if n is not E:
				if S!=0:m+=1
				S=(S+A6)%B
			if-q<=T<=q and-r<=U<=r and-s<=V<=s and-t<=W<=t and-u<=X<=u and-v<=Y<=v and-w<=Z<=w and-x<=a<=x and-y<=b<=y and-z<=d<=z and-A0<=e<=A0 and-A1<=f<=A1:
				g=T,U,V,W,X,Y;h=Z,a,b,d,e,f;AK=KZ(g);O=KY(h)
				if L!=AK or G&31!=0 or G>>5!=O or L>=LM or O>=LK or O>=1<<59:N+=1
				if k:
					A2,AL,AM=Fr(g,h);AN=(A2<<64|G)>>5&K
					if AN!=A2<<59|O:N+=1
					AO,AP=_T(g,h,R,c)
					if AL!=AO or AM!=AP:l+=1
			else:N+=1
			T+=A8;U+=A9;V+=AA;W+=AB;X+=AC;Y+=AD;Z+=AE;a+=AF;b+=AG;d+=AH;e+=AI;f+=AJ;L=L+A3&K;G=G+A4&K
		return A7(lvs=F,fast=F,bnd=0,segs=1,bspl=0,fspl=0,cross=0,clips=0,mm=l,ae=N,div_err=m,max_sa=1)
	DQ=[((1,0,0,0,0,0),(0,1,0,0,0,0)),((5,0,0,0,0,0),(1,2,-3,4,-1,2)),((-7,0,0,0,0,0),(0,0,1,-2,3,-4)),((1,1,1,0,0,0),(0,1,-1,2,0,-1))]
	for(Bz,Fs)in[((0,1,0,0,0,0),(0,1,0,0,0,0)),((0,0,0,1,0,0),(1,-2,3,0,1,-1)),((1,0,1,0,1,0),(0,0,1,0,0,-2))]:Ft=Lo(R,Bz);Fu=Lo(c,Bz);B_=g(Bz[A]+Ft[A]+Fu[A]for A in A(6));assert Lo(R,B_)==B_;DQ.append((B_,Fs))
	C1=0
	for(Am,DR)in DQ:
		DS=set();C2,C3=Am,DR
		for _ in A(3):
			for Fv in(1,-1):
				for Fw in(1,-1):DS.add(_T(g(Fv*A for A in C2),g(Fw*A for A in C3),R,c))
			C2,C3=Lo(R,C2),Lo(R,C3)
		if D(DS)!=1:C1+=1
		if Am[3]==0 and Am[4]==0 and Am[5]==0:
			Db=Bv(AO(Am)+AO(DR),[1,0,0,0,0,0,0,1,0,0,0,0],0,4,verify_ref=J)
			if Db['mm']or Db['ae']:C1+=1
	A1=random.Random(seed);AC=n(F(1764*364.**2*AS));AX=[P.pi**(A/2.)/P.gamma(A/2.+O)for A in A(13)];Fx=sqrt(1764.**6*1e3**6*M.Lr(B4['GA'])**2)*AS**6;C4=49,51,53,55,57,59,61;Dc=0;Fy=0;C5=0;C6=0;C7=0;BH=0;Fz=0;C8=0;C9=0;Dd=[];De=[];Df=[];Dg=[];Dh=0;Di=0;Dj=0;Dk=0;F_=0;CA=[];Dl=999.;CB=0;CC=0;CD=0;CE=0;C0=0
	for G0 in C4:
		S=(1<<G0)+1
		while J:
			if M.LE(S):
				Ao=Iw(S)
				if Ao is not E:
					G1=_N(M._l,Ao,S);Dm=-((M._g+1)%S*G1+2)%S
					if Dm!=0:
						BI=Ic(H(Dm,-1,S),S)
						if BI>0:break
			S+=2
		G2=H(3,-1,S);CF=[1]
		for _ in A(5):CF.append(CF[-1]*Ao%S)
		Dn=[C(M._w[B][A]*CF[A]for A in A(6))*G2%S for B in A(6)];Do=Dn+[-BI*A%S for A in Dn];G3=H(Do[0],-1,S);A2=[[S if A==0 else 0 for A in A(12)]]
		for U in A(1,12):
			AJ=-Do[U]*G3%S
			if AJ>S//2:AJ-=S
			A2.append([AJ if A==0 else 1 if A==U else 0 for A in A(12)])
		DESC._d(A2,l,1764,1000,y,13,50,((3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16)));Dp=[(Lo(l,A[:6]),Lo(l,A[6:]))for A in A2];G4=[[1764*P.sumprod(Dp[B][0],A2[A][:6])+1000*P.sumprod(Dp[B][1],A2[A][6:])for A in A(12)]for B in A(12)];I=[1]+[0]*12;Ap=[[0]*12 for A in A(12)]
		for U in A(12):
			for Z in A(U+1):
				A9=G4[U][Z]
				for B in A(Z):A9=(I[B+1]*A9-Ap[U][B]*Ap[Z][B])//I[B]
				if Z<U:Ap[U][Z]=A9
				else:I[U+1]=A9
		Dq=j(I[A+1]/I[A]for A in A(12));Dl=j(Dl,log2(Dq));assert Dq>=a(B5)*.999999;AY=n((42e2*S*Fx/AX[12])**(O/6.));CG=[[Q((Ap[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];Dr=[G(j(K,(I[A+1]<<64)//(I[A]*AY)))for A in A(12)];G5=[G(((I[A]*AY<<38)+I[A+1]-1)//I[A+1])for A in A(12)];CH=[0]*12
		for B in A(11,-1,-1):Aj=P.isqrt((I[B]*AY+I[B+1]-1)//I[B+1])+1;CH[B]=Aj+C((CH[A]+1)//2 for A in A(B+1,12))
		G6=[C(CH[A]for A in A(B+1,12))+1 for B in A(12)];BJ=[0]*12;CI=[0]*12;Aq=[0]*12;Ar=[0];CJ=[[CG[A][B]for A in A(B+1,12)]for B in A(12)];CK=(I[2]<<38)//(I[1]*AY);G7=2*CK;Ds=P.sumprod;G8=[(Nm(A[:6]),Ne(A[6:]))for A in A2];G9=L5&K,L4<<5&K;AZ=[NJ(A2[A])for A in A(12)];BK=[E]+[([A<<(3 if B==1 else 0)for A in A(729)],[C[A]<<(3 if B==1 else 0)for A in A(729)],[C[C[A]]<<(3 if B==1 else 0)for A in A(729)])for B in A(1,12)for C in[[If(A,AZ[B])for A in A(729)]]];GA=If(AZ[0],AZ[0]);GB=[BK[1][1][A]|((1 if Io(A)else 0)|(2 if Io(If(A,AZ[0]))else 0)|(4 if Io(If(A,GA))else 0))for A in A(729)];GC=[B for B in GB for C in A(8)]+[0]*2360
		def CL(k,rem,az,cur,c0_passed=E,st_cur=0,bmask_passed=E,c21=E):
			X=bmask_passed;Y=st_cur;Z=c0_passed;C=cur;M=rem;H=c21;nonlocal C5,C6,C7,BH,C0,C0,C8,C9;BJ[k]+=1;G=-CJ[10][0]*Aq[11]if k==10 else-Ds(CJ[k],Aq[k+1:])if k<11 else 0
			if G<DV or G>DW:raise AP(f"i64 ck overflow: {G}")
			if k==0 and Z is not E and Z!=G:C0+=1
			O=(M*G5[k]>>64)+1
			if O<1 or O>=1<<40:raise AP(f"u40 r2 overflow: {O}")
			a=Al(O);N=G6[k];F=(1 if k==0 else 0)if az else G-N-a+A8-1>>32;I=G+N+a>>32
			if F>I:return
			D=A2[k];J=G8[k]
			if k==0:
				if H is not E:
					n=H[0]+F*J[0]&K;b=H[1]+F*J[1]&K;c=[C[A]+F*D[A]for A in A(12)]
					if n!=KZ(c[:6])or b&31!=0 or b>>5!=KY(c[6:]):C9+=1
				if X is not E:
					d=I-F+1;C8+=d;e=NJ(C);f=If(e,AZ[0]);o=Io(e),Io(f),Io(If(f,AZ[0]));q,r=divmod(d,3);s=F%3
					for Q in(0,1,2):
						g=q+(1 if(Q-s)%3<r else 0)
						if g and bool(X>>Q&1)!=o[Q]:y+=g
				L=Bv(C,D,F,I,T12_chk=AY,verify_ref=Ar[0]<400,p_div=S,s0_div=Ao,rho_div=BI);Ar[0]+=L[Bw];C5+=L['mm'];C6+=L['ae'];C7+=L[EM]
				if L[DU]>BH:BH=L[DU]
			elif k==1:
				R=I-F+1;t=(2*R*N*CK>>32)+2+R*R;u=(F<<32)-G;h=p(u)>>13;v=h*h*Dr[1]>>64;P=M+t-v;i=((2*F+1)*A8-2*G)*CK>>32;j=-Ds(CJ[0][1:],Aq[2:])-CG[1][0]*F;T=BK[1][F%3][Y]
				for B in A(F,I+1):
					T=GC[T];CI[0]+=P<0
					if P>=0:Aq[1]=B;CL(0,P,az and B==0,(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),j,0,T&7,(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					P-=i;i+=G7;j-=CG[1][0]
			else:
				w=Dr[k];U=BK[k][F%3][Y]
				for B in A(F,I+1):
					V=(B<<32)-G;l=-V if V<0 else V;x=l-N if l>N else 0;m=x>>13;W=m*m*w>>64;CI[k-1]+=W>M
					if W<=M:Aq[k]=B;CL(k-1,M-W,az and B==0,C if B==0 else(C[0]+B*D[0],C[1]+B*D[1],C[2]+B*D[2],C[3]+B*D[3],C[4]+B*D[4],C[5]+B*D[5],C[6]+B*D[6],C[7]+B*D[7],C[8]+B*D[8],C[9]+B*D[9],C[10]+B*D[10],C[11]+B*D[11]),E,U,E,H if B==0 else(H[0]+B*J[0]&K,H[1]+B*J[1]&K))
					U=BK[k][1][U]
		CL(11,AR,J,[0]*12,E,0,E,G9);Dc+=Ar[0];Fy+=C(BJ);Dd.append(F(C(BJ)/N(1,Ar[0]),3));Dt=[2.**(log2(AX[12-A]/AX[12])+.5*(log2(I[A])-A*log2(AY)))for A in A(1,12)];De.append(F(C(Dt),3));Df.append(F(BE([A+B for(A,B)in A0(BJ,CI)])/N(1,Ar[0]),2));Dg.append(F(BE(Dt),2));Du=[[Q((Ap[B][A]<<32)//I[A+1])if B>A else 0 for A in A(12)]for B in A(12)];GD=[G(j(K,(I[A+1]<<64)//(I[A]*AC)))for A in A(12)];Dv=N(log2(I[A+1])-log2(I[A])-log2(AC)for A in A(12));f['n2']+=1;f['fail2']+=Dv>=0;f[Bu]=N(f[Bu],Dv);Dw=[G(((I[A]*AC<<38)+I[A+1]-1)//I[A+1])for A in A(12)]
		for GE in Dw:CB=N(CB,GE.bit_length())
		CM=[0]*12
		for B in A(11,-1,-1):Aj=P.isqrt((I[B]*AC+I[B+1]-1)//I[B+1])+1;CM[B]=Aj+C((CM[A]+1)//2 for A in A(B+1,12))
		BL=[C(CM[A]for A in A(B+1,12))+1 for B in A(12)];GF=[I[A+1]/I[A]for A in A(12)];GG=sqrt(a(AC));CN=0;GH=0;GI=0;GJ=0;GK=0;GL=0;GM=0;GN=0;Dx=0
		while CN<300:
			Dy=[A1.gauss(s,O)for A in A(11)];GO=C(A*A for A in Dy);GP=GG*A1.random()**(O/11.)/sqrt(GO);As=[0]*12;CO=AR;Dz=J
			for B in A(11,0,-1):
				At=0
				for Z in A(B+1,12):At=Q(At-Q(Du[Z][B]*As[Z]))
				CE=N(CE,p(At).bit_length());As[B]=n(F(At/a(A8)+Dy[B-1]*GP/sqrt(GF[B])));D_=G(p(Q((As[B]<<32)-At)));GQ=D_-BL[B]if D_>BL[B]else 0;E0=GQ>>13;E1=G(E0*E0);CD=N(CD,E1.bit_length());E2=Ak(E1,GD[B])
				if E2>CO:Dz=y;break
				CO-=E2
			if not Dz:continue
			BM=0
			for Z in A(1,12):BM=Q(BM-Q(Du[Z][0]*As[Z]))
			E3=G(Ak(CO,Dw[0])+1);CC=N(CC,E3.bit_length());E4=Al(E3);E5=Q(BM-BL[0]-E4+A8-1)>>32;E6=Q(BM+BL[0]+E4)>>32
			if E5>E6:continue
			GR=[C(As[A]*A2[A][B]for A in A(1,12))for B in A(12)];r=Bv(GR,A2[0],E5,E6,T12_chk=AC,verify_ref=J,p_div=S,s0_div=Ao,rho_div=BI)
			if r[Bw]==0:continue
			GH+=1;CN+=r[Bw];GI+=r['fast'];GJ+=r['bnd'];GK+=r['segs'];GL+=r['bspl'];GM+=r['fspl'];GN+=r['cross'];Dx+=r['clips'];Di+=r['mm'];Dj+=r['ae'];Dk+=r[EM]
		Dh+=CN;F_+=Dx;CP=[2.**(log2(AX[12-A]/AX[12])+.5*(log2(I[A])-A*log2(AC)))for A in A(1,12)];GS=CP[0];IM=C(CP[1:]);GT=BE(CP);GU=a(Je[DT]+Je[Bx]);GV=GS*GU;GW=a(Je[Bs])+.015;GX=GT+GV+GW+M.C_LAT_APPLY;CA.append(F(GX,2))
	GY=C(O/A for A in C4);IN=F(C(O/A*B for(A,B)in A0(C4,CA))/GY,2);IO=N(CA);GZ=F(1e2*N(p(A-B)/j(A,B)for(A,B)in A0(Dd,De)),2);E7=F(1e2*N(p(A-B)/j(A,B)for(A,B)in A0(Df,Dg)),2);IP,Ga,Gb,IQ,IR,Gc,IS,E8,Gd,IT,Ge,IU,Gf,Gg,Gh,IV=Da(l,AC,AX,E7);Gi=B4['GA'];e=[Gi[B][:]+[O if B==A else s for A in A(6)]for B in A(6)]
	for t in A(6):
		E9=N(A(t,6),key=lambda r:p(e[r][t]));e[t],e[E9]=e[E9],e[t];Gj=e[t][t];e[t]=[A/Gj for A in e[t]]
		for Au in A(6):
			if Au!=t and e[Au][t]:Gk=e[Au][t];e[Au]=[e[Au][A]-Gk*e[t][A]for A in A(12)]
	EA=[sqrt(e[A][6+A])for A in A(6)];EB=a(__import__('stor_bound').R_A_MAX);Gl=[F(EB*sqrt(O+M.Ie)*A,1)for A in EA];Gm=[F(EB*sqrt(1.764*(O+M.Ie))*A,1)for A in EA];Gn=all(Gl[A]<BC[A]+O for A in A(6))and all(Gm[A]<BD[A]+O for A in A(6))and LK<1<<59;W=1024;Go=16;Gp=16;IW=6;AK=[]
	for Gq in A(0,4):
		for Gr in A(-4,5):
			for Gs in A(-4,5):
				for Gt in A(-2,3):
					BN=Gt,0,0,Gq,Gr,Gs
					if h(BN):Gu=C(BN[B]*l[B][C]*BN[C]for B in A(6)for C in A(6));AK.append((Gu,BN))
					if D(AK)>=W:break
				if D(AK)>=W:break
			if D(AK)>=W:break
		if D(AK)>=W:break
	AK.sort(key=lambda x:x[0]);CQ=[A for(B,A)in AK];EC=[Fi(A,DZ,Fh)for A in CQ]
	def ED(pa_v):
		A=pa_v;B=A>>50&511;C=(A>>40&1023)-508;D=(A>>30&1023)-508;E=(A>>20&1023)-510
		if A>>10&1023!=512 or A&1023!=512 or not(0<=B<4 and 0<=C<9 and 0<=D<9 and 0<=E<5):return-1
		return B<<11|C<<7|D<<3|E
	BO=[-1]*8192
	for(Gv,Gw)in B9(EC,1):CR=ED(Gw);assert CR>=0 and BO[CR]==-1;BO[CR]=Gv
	def Gx(av):A=av;B=A[0]&65535|(A[1]&65535)<<16|(A[2]&65535)<<32|(A[3]&65535)<<48;C=A[4]&65535|(A[5]&65535)<<16;return G(B),G(C)
	def Aa(v):v&=65535;return v-65536 if v>=32768 else v
	EE=[E]+[Gx(A)for A in CQ]
	def EF(w0,w1,c_k,p_val,bias_val,inv_p):C=p_val;B=c_k;F=Aa(w0);H=Aa(w0>>16);I=Aa(w0>>32);J=Aa(w0>>48);K=Aa(w1);L=Aa(w1>>16);A=Q(F*B[0]);A=Q(A+Q(H*B[1]));A=Q(A+Q(I*B[2]));A=Q(A+Q(J*B[3]));A=Q(A+Q(K*B[4]));A=Q(A+Q(L*B[5]));E=G(A+bias_val);M=Ak(E,inv_p);D=G(E-G(M*C));assert D<2*C;return D-C if D>=C else D
	EG=0;EH=0;CS=0
	for Gy in(42,46,48):
		X=(1<<Gy)+1
		while J:
			if M.LE(X):
				CT=Iw(X)
				if CT is not E:
					Gz=_N(M._l,CT,X);EI=-((M._g+1)%X*Gz+2)%X
					if EI!=0:
						EJ=Ic(H(EI,-1,X),X)
						if EJ>0:break
			X+=2
		G_=H(3,-1,X);CU=[1]
		for _ in A(5):CU.append(CU[-1]*CT%X)
		EN=[C(M._w[B][A]*CU[A]for A in A(6))*G_%X for B in A(6)];EO=-H(EJ,-1,X)%X;H0=[A*EO%X for A in EN];EP=G(3072*X);H1=G((1<<64)//X);CS=N(CS,(2*EP).bit_length())
		for L in A(W,0,-1):
			CV,CW=EE[L];H2=EF(CV,CW,H0,X,EP,H1);o=CQ[L-1];H3=C(o[A]*EN[A]for A in A(6))*EO%X
			if H2!=H3:EG+=1
			EH+=1
	Y=127
	while J:
		if M.LE(Y):
			CX=Iw(Y)
			if CX is not E:
				H4=_N(M._l,CX,Y);EQ=-((M._g+1)%Y*H4+2)%Y
				if EQ!=0:
					ER=Ic(H(EQ,-1,Y),Y)
					if ER>0:break
		Y+=2
	H5=H(3,-1,Y);CY=[1]
	for _ in A(5):CY.append(CY[-1]*CX%Y)
	H6=[C(M._w[B][A]*CY[A]for A in A(6))*H5%Y for B in A(6)];H7=-H(ER,-1,Y)%Y;H8=[A*H7%Y for A in H6];H9=G(3072*Y);HA=G((1<<64)//Y);T=16;Av=(Y+T-1)//T;A3=[0]*(W+1);CZ=[0]*Av;ES=[0]*(W+1);HB=(1<<47)-1
	for L in A(W,0,-1):CV,CW=EE[L];B=EF(CV,CW,H8,Y,H9,HA);A3[L]=B;b=B//T;ES[L]=CZ[b];CZ[b]=(B&T-1)<<47|L
	ET=0
	for b in A(Av):
		Aw=A1.randint(40,W);EU=set();BP=CZ[b]
		while BP:
			L=BP&HB
			if L>Aw:break
			EU.add((BP>>47,L));BP=ES[L]
		HC={(A3[A]&T-1,A)for A in A(1,Aw+1)if A3[A]//T==b}
		if EU!=HC:ET+=1
	A4=[0]*(Av+1)
	for L in A(1,W+1):A4[A3[L]//T+1]+=1
	for b in A(Av):A4[b+1]+=A4[b]
	Ab=[0]*W;HD=A4[-1]
	for L in A(W,0,-1):B=A3[L];b=B//T;A4[b+1]-=1;Ab[A4[b+1]]=L<<17|B&T-1
	A4=A4[1:]+[HD];EV=0;AD=2048
	for b in A(Av):
		Aw=A1.randint(40,W);EW=Aw<<17|15
		for BQ in(1,-1):
			Ca=[0]*(T*AD);Cb=[0]*(T*AD);HE,EX=A4[b],A4[b+1];AA=HE;BR=0 if BQ>0 else(T-1)*AD
			while AA+4<=EX:
				HF,HG,HH,EY=Ab[AA],Ab[AA+1],Ab[AA+2],Ab[AA+3]
				if EY>EW:break
				for Ac in(HF,HG,HH,EY):A5=Ac&15;Cc=BR+(A5<<11)if BQ>0 else BR-(A5<<11);An(Ca,Cc+(Ac>>16>>1),720)
				AA+=4
			while AA<EX:
				Ac=Ab[AA];AA+=1
				if Ac>EW:break
				A5=Ac&15;Cc=BR+(A5<<11)if BQ>0 else BR-(A5<<11);An(Ca,Cc+(Ac>>16>>1),720)
			for L in A(1,Aw+1):
				if A3[L]//T==b:
					A5=A3[L]&T-1
					if BQ<0:A5=T-1-A5
					Cb[A5*AD+L]=Cb[A5*AD+L]+720&65535
			if Ca!=Cb:EV+=1
	i=Go;Ax=4;AB=0
	for EZ in(0,1,(1<<34)+7,(1<<35)-1):
		if G(EZ<<15)>=1<<50:AB+=1
		if G(EZ<<14)>=1<<49:AB+=1
	for BS in(0,1,32768,(1<<28)-1):
		Cd=G((1<<35)-1<<29|BS)
		if Cd>>29!=(1<<35)-1 or Cd<<35&K!=G(BS<<35):AB+=1
		if G((Cd<<35&K)+((1<<49)-2)&K)!=(BS<<35)+((1<<49)-2):AB+=1
		if G((BS<<35)+((1<<49)-2))>=1<<64:AB+=1
	Ea=0;AL=i*Gp*8;Ay=[0]*(AL+1);Ad=[1]+[0]*(i-1)
	for Az in A(AL):
		if Az&7==0:HI=j(A(i),key=lambda s:Ad[s]);Ce=HI
		Eb=Ad[Ce];Ad[Ce]=Eb+1;Ay[Az]=G(Ce<<29|Eb)
	Ay[AL]=0
	if h(Ay[A]==0 for A in A(AL)):Ea+=1
	Ec=[[[0]*(W+1)for A in A(Ad[B])]for B in A(i)];Cf=[[[0]*(W+1)for A in A(Ad[B])]for B in A(i)];Ed=2041;HJ=(1<<35)-1;AM=[56]*i;Cg=[By(16384)for A in A(i)];BT=0;Ch=0;BU=0;Ee=Q0('<Q').pack_into;Ef=Q0('<Q').unpack_from;HK=Q0('<QQ').pack_into;HL=Q0('<QQ').unpack_from
	def Eg(sid_v,w_lp_v,cnt_v):
		C=sid_v;nonlocal BU;B=Cg[C];HK(B,0,cnt_v|w_lp_v<<16,0);D,H=HL(B,0);E=D&65535;I=D>>16&65535;assert 1<=E<=Ed;BU+=1;F=56;J=Ec[C]
		for H in A(E):G=Ef(B,F)[0];F+=8;An(J[G>>35],(G&HJ)>>1,I)
	Eh=M.Ia;Ei=A1.getrandbits
	for Ej in A(224):
		Ci=752+Ej;HM=37000 if Ej in(0,223)else 18
		for HN in A(HM):
			L=1+Eh(Ei,W);Az=AL if HN%500==0 else Eh(Ei,AL);HO=EC[L-1];Cj=Ay[Az];m=Cj>>29;Ek=Cj&(1<<29)-1
			if Az<AL:Cf[m][Ek][L]=Cf[m][Ek][L]+Ci&65535
			HP=BO[ED(HO)];El=G((Cj<<35&K)+(HP<<1))
			if El>=1<<64:AB+=1
			Ee(Cg[m],AM[m],El);AM[m]+=8
			if AM[m]&16384:
				if AM[m]!=16384:AB+=1
				Eg(m,Ci,Ed);AM[m]=56;BT+=1
		for m in A(i):
			Em=AM[m]-56>>3
			if Em:Eg(m,Ci,Em);AM[m]=56;Ch+=1
	Cg=E;BO=E;Ay=E;Ck=0
	for BV in A(i):
		HQ=1 if BV==0 else 0
		for En in A(HQ,Ad[BV]):
			if Ec[BV][En]!=Cf[BV][En]:Ck+=1
	HR=Ck==0 and AB==0 and BU==BT+Ch;IX=i;Eo=[By(16384)for A in A(Ax)];Ep=[By(16384)for A in A(Ax)];Cl=[0]*Ax
	for Ae in A(1,W+1):AF=A3[Ae]//T%Ax;Eq=Cl[AF];Ee(Eo[AF],Eq*8,Ae<<17|A3[Ae]&T-1);Cl[AF]=Eq+1
	Er=0;Es=[0]*(T*AD);Cm=[0]*(T*AD)
	for Ae in A(1,W+1):Et=(A3[Ae]&T-1)*AD+Ae;Cm[Et]=Cm[Et]+720&65535
	for AF in A(Ax):
		Ep[AF][:]=Eo[AF]
		for HS in A(Cl[AF]):Eu=Ef(Ep[AF],HS*8)[0];An(Es,((Eu&15)<<11)+(Eu>>16>>1),720)
	if Es!=Cm:Er+=1
	HT=256;IY=i;Ev=0;Cn=[0]*i;Co=[A1.randint(1,64)for A in A(HT)]
	for HU in Co:HV=j(A(i),key=lambda s:Cn[s]);Cn[HV]+=HU
	if N(Cn)>C(Co)/a(i)+N(Co)+1e-09:Ev+=1
	BW=B4['GB'];HW=BW[0][0];AG=[[BW[B][A]-BW[B][0]*BW[0][A]/HW for A in A(1,6)]for B in A(1,6)];HX=sqrt(N(C((.5 if B>>C&1 else-.5)*AG[C][D]*(.5 if B>>D&1 else-.5)for C in A(5)for D in A(5))for B in A(32)));HY=8.*P.pi*P.pi/15./sqrt(M.Lr(AG));k=[AG[B][:]+[O if B==A else s for A in A(5)]for B in A(5)]
	for u in A(5):
		Ew=N(A(u,5),key=lambda r:p(k[r][u]));k[u],k[Ew]=k[Ew],k[u];HZ=k[u][u];k[u]=[A/HZ for A in k[u]]
		for A_ in A(5):
			if A_!=u and k[A_][u]:Ha=k[A_][u];k[A_]=[k[A_][A]-Ha*k[u][A]for A in A(10)]
	Hb=[sqrt(k[A][5+A])for A in A(5)];Ex=0;Hc,Hd,He,Hf,Hg=AG[0];Hh,Hi,Hj,Hk=AG[1][1:];Hl,Hm,Hn=AG[2][2:];Ho,Hp=AG[3][3:];Hq=AG[4][4]
	for BX in(4.,8.,12.):
		Ey,Ez,E_,F0,F1=[n(floor(BX*Hb[A]))for A in A(5)];Hr=BX*BX+1e-12;F2=0
		for Af in A(-Ey,Ey+1):
			Hs=Hc*Af*Af;Ht=2.*Hd*Af;Hu=2.*He*Af;Hv=2.*Hf*Af;Hw=2.*Hg*Af
			for B0 in A(-Ez,Ez+1):
				Hx=Hs+B0*(Ht+Hh*B0);Hy=Hu+2.*Hi*B0;Hz=Hv+2.*Hj*B0;H_=Hw+2.*Hk*B0
				for BY in A(-E_,E_+1):
					I0=Hx+BY*(Hy+Hl*BY);I1=Hz+2.*Hm*BY;I2=H_+2.*Hn*BY
					for Cp in A(-F0,F0+1):
						I3=I0+Cp*(I1+Ho*Cp);I4=I2+2.*Hp*Cp
						for F3 in A(-F1,F1+1):
							if I3+F3*(I4+Hq*F3)<=Hr:F2+=1
		if F2>HY*(BX+HX)**5:Ex+=1
	def Cq(a,b):
		C=[0]*11
		for D in A(6):
			for B in A(6):C[D+B]+=a[D]*b[B]
		for E in A(10,5,-1):
			F=C[E]
			if F:
				for B in A(6):C[E-6+B]-=F*M._f[B]
		return C[:6]
	def I5(M6):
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
	def F4(a,b,u_val=M._g):
		D=[C(a[A]*M._w[A][B]for A in A(6))for B in A(6)];E=[C(b[A]*M._w[A][B]for A in A(6))for B in A(6)];F=Cq(D,D);L=[(u_val+1)*A+2*B+C for(A,B,C)in A0(Cq(M._l,F),F,Cq(E,E))];G=[];B=L[:]
		for N in A(6):
			G.append(B)
			if N<5:
				H=[0]+B[:5];I=B[5]
				if I:
					for J in A(6):H[J]-=I*M._f[J]
				B=H
		K=p(I5([[G[A][B]for A in A(6)]for B in A(6)]));assert K%9**6==0;return K//9**6
	def F5(P0,xs):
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
	B1=[]
	while D(B1)<64:
		o=[A1.randint(-220,220)for A in A(6)];AN=[A1.randint(-300,300)for A in A(6)]
		if h(o)and h(AN)and M._b(o,AN):B1.append(F4(o,AN))
	F6=M._j(1<<14);F7=1
	for Ag in F6:F7*=Ag
	F8=[]
	for B2 in A(0,64,16):F8.extend(F5(F7,B1[B2:B2+16]))
	F9=0
	for(FA,(I6,I7))in B9(F8):
		BZ=B1[FA]
		for Ag in F6:
			while BZ%Ag==0:BZ//=Ag
		if BZ!=I6 or B1[FA]//BZ!=I7:F9+=1
	def I8(n):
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
	def I9(n):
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
	def IA(n,small_ps):
		C={}
		for A in small_ps:
			if A*A>n:break
			while n%A==0:C[A]=C.get(A,0)+1;n//=A
		D=[n]if n>1 else[]
		while D:
			B=D.pop()
			if B==1:continue
			if I8(B):C[B]=C.get(B,0)+1
			else:E=I9(B);D.append(E);D.append(B//E)
		return C
	Cr=256;Cs=1<<20;IB=M._j(1024);IC=M._j(Cr);FB=1
	for Ag in IC:FB*=Ag
	B3=[]
	while D(B3)<320:
		o=[A1.randint(-4,4)for A in A(6)];AN=[A1.randint(-6,6)for A in A(6)]
		if h(o)and h(AN)and M._b(o,AN):
			Ba=F4(o,AN,u_val=5)
			if Ba>=1<<25:B3.append(Ba)
	FC=[]
	for B2 in A(0,D(B3),32):FC.extend(F5(FB,B3[B2:B2+32]))
	FD=0;ID=0;FE=0;IE=0;FF=0;FG=0;FH=1e9;FI=1e9
	for(Ba,(Ct,_))in A0(B3,FC):
		IF=log2(Ba);Bb=IA(Ct,IB);IG=C(floor(16.*log2(A))for A in Bb if Cr<=A<=Cs);IH=h(B>=2 for(A,B)in Bb.items()if Cr<=A<=Cs);II=floor(ceil(IF)/8.);AW=(II+1)/16.;Cu=(log2(Ct)if Ct>1 else s)-IG/16.;Cv=[A for A in Bb if A>Cs];FJ=Cu<=AW+.25
		if not Cv:
			if not IH:
				FD+=1;FK=AW+.25-Cu
				if FK<FH:FH=FK
				if not FJ:FF+=1
			else:ID+=1
		else:
			if D(Cv)==1 and Bb[Cv[0]]==1:FE+=1
			else:IE+=1
			FL=Cu-(AW+.25)
			if FL<FI:FI=FL
			if FJ:FG+=1
	IJ=FM and FT and D2==0 and Bh<=.0012 and FR==0 and FS==0 and D6==0 and EV==0 and DG==0 and C1==0 and EG==0 and EH>=3000 and CS<64 and ET==0 and Ck==0 and AB==0 and Ea==0 and Ex==0 and Er==0 and HR and Ev==0 and BT>=20 and BU==BT+Ch and C0==0 and Gn and Dc>=10000 and C5==0 and C6==0 and C7==0 and BH<=4 and Fz==0 and C8>=10000 and C9==0 and GZ<=5. and E7<=5. and Dh>=2000 and Di==0 and Dj==0 and Dk==0 and CB<64 and CC<40 and CD<64 and CE<63 and F9==0 and FD>=10 and FE>=100 and FF==0 and FG==0;return A7(ok=IJ,uncond_inv_max_bits=Bc.bit_length(),uncond_r2_q12_max_bits=Bd.bit_length(),uncond_ck_max_bits=Be.bit_length(),uncond_d2_max_bits=D1.bit_length(),prod_256orb_draws_per_stratum=Ga,prod_256orb_count=Gb,prod_256orb_gauss_wmean_ht_ir=F(E8,4),prod_256orb_gauss_se_strat_ir=F(Gd,4),prod_256orb_exact_wmean_ht_ir=F(Gc-E8,4),prod_256orb_extrap_factor=F(Ge,4),prod_256orb_exact_rejection_ht=J,prod_256orb_uniform_random_root_choice=J,prod_256orb_pt_fallback_orbits=Gf[0],prod_256orb_run=Gg,prod_256orb_strata_ht=Gh)