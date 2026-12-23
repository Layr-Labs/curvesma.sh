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
DZ=20,10,0,50,40,30;Z=512,512,512,512,512,512;Fh=512,512,512,0,512,512;b=51,30,20,10,0,41;c=1024,1024,512,512,512,512;EK=0,5,1,2,3,4;e=C(2*Z[A]<<DZ[A]for A in A(6));i=C(2*c[A]<<b[A]for A in A(6))
def Fi(v,sh,bi):
	C=0
	for B in A(6):C|=v[B]+bi[B]<<sh[B]
	return C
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
def J8(seed=20261121):return{'ok':True,'retired':'w18_group_d'}