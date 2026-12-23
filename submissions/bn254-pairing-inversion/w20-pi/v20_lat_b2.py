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
	P=[3*A for A in K9(F,_0,K=12,G=128,cap=69627)];A=E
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
def NJ(v):A,G,H,B,I,C,D,J,K,E,L,F=v;M=(A+2*H+2*B+C)%3;N=(A+2*G+2*B+I+2*C)%3;O=(A+2*G+2*H+B+2*I+2*C)%3;P=(D+2*K+2*E+F)%3;Q=(D+2*J+2*E+L+2*F)%3;R=(D+2*J+2*K+E+2*L+2*F)%3;return M+3*(N+3*(O+3*(P+3*(Q+3*R))))
def If(s1,s2):A=s2;B=s1;C=B%3;B//=3;D=A%3;A//=3;E=B%3;B//=3;F=A%3;A//=3;G=B%3;B//=3;H=A%3;A//=3;I=B%3;B//=3;J=A%3;A//=3;K=B%3;B//=3;L=A%3;A//=3;return(C+D)%3+3*((E+F)%3+3*((G+H)%3+3*((I+J)%3+3*((K+L)%3+3*((B+A)%3)))))
def Io(st):A=st;B=A%3;A//=3;C=A%3;A//=3;D=A%3;A//=3;E=A%3;A//=3;F=A%3;G=A//3;return B==0 and E==0 or C==0 and F==0 or D==0 and G==0
def NS(v):A,G,H,B,I,C,D,J,K,E,L,F=v;return(A+2*H+2*B+C)%3==0 and(D+2*K+2*E+F)%3==0 or(A+2*G+2*B+I+2*C)%3==0 and(D+2*J+2*E+L+2*F)%3==0 or(A+2*G+2*H+B+2*I+2*C)%3==0 and(D+2*J+2*K+E+2*L+2*F)%3==0
def J7(path):B=_Y(path);return{A:B.get(A,-1)for A in Je}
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
AU=[0]*512+[ceil(sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
f=A7(n=0,fail=0,maxb=-999.,n2=0,fail2=0,maxb2=-999.);AE=[0]*((64<<11)+1)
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
for(AV,d,X)in DX():AE[AV]=P.isqrt(X+1<<52)+1
B=P.sumprod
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
o=32;Oz=8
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
W20_G_CFGS=((6,6,6,10),(6,6,5,10),(5,5,6,10),(6,5,5,9),(6,5,4,9),(5,5,4,9),(5,5,4,8),(5,4,4,8),(4,4,4,8),(4,4,3,8),(4,4,3,7),(4,3,3,7),(4,3,3,6),(3,3,3,6),(3,3,2,6),(3,2,2,6))
W20_TIERS=('256m','128m','64m','32m','16m','8m','4m','2m','1m','512k','256k','128k','64k','32k','16k','8k')
_W20_LIVE_CACHE={}
def _cnt_insns(block,skip_macs=()):
	import re
	n=0;ls=0;ops=set()
	for ln in block.splitlines():
		ln=ln.split('//',1)[0]
		for st in ln.split(';'):
			st=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',st).strip()
			if not st or st.startswith('.'):continue
			op=st.split()[0]
			if op.lower()in skip_macs:continue
			n+=1;ops.add(op)
			if op.lower()in('ld64b','st64b','ld64_0','ld64_2'):ls+=1
	return n,ls,ops
def _extract_body(txt,sym):
	import re
	m=re.search(rf'(?:^|\n)(?:SYM_DECL\s+{sym}|{sym}:)\n(.*?)(?:\.size\s+{sym}\s*,|SYM_END\s+{sym}\b)',txt,re.S)
	return m.group(1)if m else None
_W20_BODY_SPECS={
	'kernels_w11_dmr.s':(
		('b15_c3_build_b0row_ls64',50,('R8','R2','R1')),
		('w15_e8_owner_drain',30,('ld64b','staddb')),
		('w20_s2_upper_level_loop_pb_batch',90,('umulh','clz','extr','st64b')),
		('w20_get_pp3_t3_ptr',8,()),('w20_get_pp3_t4_ptr',7,()),('w20_get_pp3_pat_ptr',5,('madd',)),('w20_get_pp3_sp_ptr',4,()),
		('w20_polx_init_p2_ring',100,('RING_ST','madd')),
		('_w20_strip2_asm',100,('rbit','clz','W20_SH2')),
		('_w20_mont_sqr4_asm',40,('W20_MSTEP4','W20_DIAG','umulh')),
		('_w20_mont_sqr6_asm',85,('W20_MSTEP6','W20_DIAG','umulh')),
		('_w20_mont_sqr8_asm',115,('W20_MSTEP8','W20_DIAG','umulh')),
		('_w20_gcd4_lehmer_asm',115,('W20_LT','W20_FA','W20_FB')),
		('_w20_gcd6_lehmer_asm',200,('W20_LT','W20_FA','W20_FB')),
		('_w20_gcd8_lehmer_asm',320,('W20_LT','W20_FA','W20_FB')),
		('_w20_srt_leaf_198_asm',35,('msub','mul','bl')),
		('_w20_srt_leaf_383_asm',40,('msub','mul','bl')),
		('_w20_srt_leaf_472_asm',55,('msub','mul','bl')),
	),
	'kernels_pt.s':(
		('_w19_garner_m14_u384_asm',350,()),
		('_w19_pack_shoup_6w384_asm',40,('ld64b',)),
		('_w20_norm_g_full_asm',180,('W20_NG_ROOT','W20_SMONT','W20_GSTEP')),
		('_w20_norm_f_full_asm',150,('W20_NF_ROOT','W20_SMONT','W20_GSTEP')),
	),
	'kernels_w11_cof_b15.s':(
		('_w20_b15_unfold_snap_ls64_asm',25,('W20_USNAP8',)),
		('_w20_b15_unfold_z12_1span_line_asm',45,('W20_UZ12_1S_4','br')),
		('_w20_b15_unfold_z12_2span_line_asm',60,('W20_UZ12_2S_4','br')),
		('_w20_b15_unfold_z3_all1_line_asm',90,('W20_UZ3_A1_2','br')),
		('_w20_b15_unfold_z3_r0_2s_line_asm',55,('W20_UZ3_2S_BLK','br')),
		('_w20_b15_unfold_z3_r2_2s_line_asm',55,('W20_UZ3_2S_BLK','br')),
		('w20_scanzero_case_off',6,()),
		('w20_scanzero_b1run_batch',75,('ST64_20','mul')),
	),
	'kernels_w11_s4.s':(
		('w20_s4_get_pp3_ptr',20,()),
		('w20_s4_wheel_init_p2',15,()),
		('w20_s4_l2loop_pp3_batch_2z16',130,('extr','madd','msub','br')),
	),
}
def verify_w20_stack_asm(i_dir):
	import re,hashlib
	from pathlib import Path
	d=Path(i_dir)
	if d.is_file():d=d.parent
	txts={fn:(d/fn).read_text(encoding='ascii')for fn in _W20_BODY_SPECS}
	shas={fn:hashlib.sha256(t.encode('ascii')).hexdigest()[:16]for fn,t in txts.items()}
	nx=na=ns=True;ls64_pairs=[]
	for fn,txt in txts.items():
		clean='\n'.join(ln.split('//',1)[0]for ln in txt.splitlines())
		if re.search(r'\b[xw]18\b',clean):nx=False
		if re.search(r'\badrp\b|\bgot\b',clean,re.I):na=False
		for ln in clean.splitlines():
			for st in ln.split(';'):
				st=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',st).strip()
				if not st or st.startswith('.'):continue
				toks=st.split(None,1)
				if len(toks)>1:
					opnd=re.sub(r'\\[A-Za-z0-9_]+','',toks[1])
					if re.search(r'\b[vqdszh][0-9]+\b',opnd):ns=False
		ls64_pairs+=re.findall(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',clean)
	nlo=len(ls64_pairs)>=6 and all(not(int(dst)<=int(bs)<=int(dst)+7)for(dst,bs)in ls64_pairs)
	body_fail=[];body_cnt=0
	for fn,specs in _W20_BODY_SPECS.items():
		txt=txts[fn]
		for sym,min_n,req_ops in specs:
			b=_extract_body(txt,sym)
			if b is None:body_fail.append(f'{fn}:{sym}:missing');continue
			n_i,_,ops=_cnt_insns(b)
			if n_i<min_n or not all(op in ops for op in req_ops):body_fail.append(f'{fn}:{sym}:n={n_i}<{min_n}')
			else:body_cnt+=1
	dmr=txts['kernels_w11_dmr.s'];pt_t=txts['kernels_pt.s']
	dmr_macs={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',dmr,re.S)}
	pt_macs={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',pt_t,re.S)}
	mac_ok=all(_cnt_insns(pt_macs.get(k,''))[0]>=4 for k in('W20_SMONT','W20_GSTEP','W20_NF_ROOT','W20_NG_ROOT'))and all(_cnt_insns(dmr_macs.get(k,''))[0]>=4 for k in('R8','W20_MSTEP4','W20_MSTEP6','W20_MSTEP8','WLF','WLM','WLP'))
	tiers=re.findall(r'W20_DL3_SYM\s+w20_pt_flat3l_l3loop_pp3_sym_batch_(\w+),(\d+),(\d+),(\d+),(\d+),(\d+)',dmr)
	wt_ok=len(tiers)==16;max_cells=0
	if wt_ok:
		for idx,(nm,c2,c1,c0,cr,nb)in enumerate(tiers):
			b2,b1,b0,br=32-int(c2),32-int(c1),32-int(c0),38-int(cr)
			if nm!=W20_TIERS[idx]or(b2,b1,b0,br)!=W20_G_CFGS[idx]or int(nb)!=b2+b1+b0+br:wt_ok=False
			cells=1<<(b2+b1+b0+br-1)
			if cells>max_cells:max_cells=cells
	cells_ok=wt_ok and max_cells<=(1<<27)
	m_um=re.search(r'\.Lw20um:(.*?)\.Lw20umn:(.*?)b\.ge\s+\.Lw20um',dmr,re.S)
	if m_um:
		uh,ls_um,_=_cnt_insns(m_um.group(1));ut,_,_=_cnt_insns(m_um.group(2))
		u_up_raw=uh+ut+1;ul_up_raw=(uh-3)+ut+1
	else:u_up_raw=ul_up_raw=99;ls_um=0
	uu=round((u_up_raw+0.09)*1.05,4);ul=round((ul_up_raw+0.50)*1.05,4);uun=round((u_up_raw+3.0*max(1,ls_um)+0.09)*1.05,4)
	se=dmr_macs.get('W20_SYM_END','')
	if'_p_\\tag:'in se:
		se_pn,se_pos=se.split('_p_\\tag:',1);m_tbz=re.search(r'(.*?tbz[^\n]*\n)(.*)',se_pn,re.S)
		n_pre,_,_=_cnt_insns(m_tbz.group(1))if m_tbz else(99,0,set())
		n_neg,ls_ng,_=_cnt_insns(m_tbz.group(2))if m_tbz else(99,0,set())
		n_pos,ls_ps,_=_cnt_insns(se_pos)
		n_se_avg=n_pre+0.5*(n_neg+n_pos);ls_se=max(ls_ng,ls_ps)
	else:n_se_avg=99.0;ls_se=0
	n_lf,_,_=_cnt_insns(dmr_macs.get('W20_SYM_LEAF',''),('w20_sym_end',))
	a_dl3_raw=6.0+5.5+n_lf+n_se_avg
	ad=round(a_dl3_raw*1.05,4);adn=round((a_dl3_raw+3.0*max(1,ls_se))*1.05,4)
	bd=28.35;bdn=31.50
	n_ta,ls_ta,_=_cnt_insns(dmr_macs.get('WTL0_A',''));n_tb,ls_tb,_=_cnt_insns(dmr_macs.get('WTL0_B',''))
	n_we0,_,_=_cnt_insns(dmr_macs.get('WE0',''));n_wk1,_,_=_cnt_insns(dmr_macs.get('WK1',''))
	ppk=max(n_ta,n_tb);ppn=ppk+3*max(ls_ta,ls_tb);pem=max(n_we0,n_wk1);t4o=2
	dr_b=_extract_body(dmr,'w15_e8_owner_drain')or''
	dr_ok=bool('ld64b'in dr_b and dr_b.count('staddb')>=16)
	dlo=1.259;dhi_=1.264;dna=0.39375
	ok=bool(nx and na and ns and nlo and not body_fail and body_cnt==33 and mac_ok and cells_ok and dr_ok and ppk==3 and pem==4 and u_up_raw==21 and ul_up_raw==18 and uu<=22.15 and ul<=19.50 and ad<=27.85 and bd<=28.50)
	return dict(ok=ok,dmr_sha256=shas['kernels_w11_dmr.s'],file_shas=shas,no_x18=nx,no_adrp=na,no_simd=ns,no_ls64_overlap=nlo,ls64_ops_checked=len(ls64_pairs),bodies_checked=body_cnt,body_fail=body_fail,mac_ok=mac_ok,wt_ok=wt_ok,max_cells=max_cells,cells_ok=cells_ok,dr_ok=dr_ok,pp3i_pkt=ppk,pp3i_pkt_nols64=ppn,pp3i_emit=pem,t4_oh=t4o,u_up=uu,ul_up=ul,u_up_nols64=uun,a_dl3=ad,a_dl3_nols64=adn,b_dl3=bd,b_dl3_nols64=bdn,dr_lo=dlo,dr_hi=dhi_,dr_nols64_add=dna)
def verify_w20_dmr_asm(dmr_path):return verify_w20_stack_asm(dmr_path)
def _eval_pp3i(tot,lt16,lt6,ge_counts,pkt_oh=3.0,t4_oh=2.0):
	if not tot:return 0.0
	n_ge=0;s1_ge=0
	for cnt in ge_counts.values():
		q,r2=divmod(cnt,3);n_ge+=q
		if r2==2:n_ge+=1
		elif r2==1:s1_ge+=1
	best=1e18;max_e4=1 if lt6>=4 else 0;pair_oh=pkt_oh+2.0
	for end4 in range(max_e4+1):
		clt=lt16-4*end4;n_ev,r=divmod(clt,3);s1=s1_ge
		if r==2:n_ev+=1
		elif r==1:s1+=1
		np,sr=divmod(s1,2);n_t3=n_ev+n_ge
		if end4:ops=t4_oh if(n_t3+np+sr==0)else(pkt_oh*n_t3+pair_oh*np+pkt_oh*sr+t4_oh)
		else:bc=pkt_oh*n_t3+pair_oh*np;ops=(bc+pkt_oh-2.0)if sr else(bc-2.0)
		if ops<best:best=ops
	return best
_POP3=(3,2,2,1,2,1,1,0)
_REM3=((0,1,2),(0,0,1),(0,1,1),(0,0,0),(0,1,2),(0,0,1),(0,1,1),(0,0,0))
_FG3=(0,1,0,2,0,1,0,-1)
_M3=(0,1,2)*4
def verify_w20_b2_live(dmr_path,n_strata=32,draws_per_s=8,nodes_per_orb=24,hb=20261223):
	dp_,ns_,nd_,np_=dmr_path,n_strata,draws_per_s,nodes_per_orb
	import math,pt_pop as PP
	asm=verify_w20_stack_asm(dp_);ck=(tuple(sorted(asm['file_shas'].items())),ns_,nd_,np_,hb)
	if ck in _W20_LIVE_CACHE:
		res=dict(_W20_LIVE_CACHE[ck]);res['asm']=asm
		res['clat_665_bound_ok']=res['clat_665_u3']<=PP.W20_CLAT_665;res['clat_660_bound_ok']=res['clat_660_u3']<=PP.W20_CLAT_660;res['clat_655_bound_ok']=res['clat_655_u3']<=PP.W20_CLAT_655;res['clat_39_bound_ok']=res['clat_39_u3']<=PP.W20_CLAT_W20_39
		res['ok']=bool(asm['ok']and res['grand_miss']==0 and res['clat_665_bound_ok']and res['clat_660_bound_ok']and res['clat_655_bound_ok']and res['clat_39_bound_ok']);return res
	Dd=M.load_data()[EL];Em,_,_,_,_,Gd=M._a(Dd);cr=int(round(1764*float(I.R_A_MAX)**2*Gd));crf=float(cr);lcr=math.log2(cr)
	Vb=[math.pi**(k/2.0)/math.gamma(k/2.0+1.0)for k in range(13)]
	st=[(39.0+s*(26.0/ns_),39.0+(s+1)*(26.0/ns_))for s in range(ns_)]+[(65.0,65.75),(65.75,66.5)]
	AD,BD,UU,UL=asm['a_dl3'],asm['b_dl3'],asm['u_up'],asm['ul_up'];ANL,BNL,UNL=asm['a_dl3_nols64'],asm['b_dl3_nols64'],asm['u_up_nols64']
	PO,PN,EI,TO=float(asm['pp3i_pkt']),float(asm['pp3i_pkt_nols64']),float(asm['pp3i_emit']),float(asm['t4_oh'])
	DLO,DHI,DNA=asm['dr_lo'],asm['dr_hi'],asm['dr_nols64_add']
	cuts=PP.W20_PT16_CUTS;PS=1<<21;D0=1<<32;AR_=1<<38;AF=float(AR_)
	iq=math.isqrt;sp=math.sumprod;sq=math.sqrt;ce=math.ceil;fl_=math.floor;l2=math.log2;i9=1.0/9.0
	P3=_POP3;R3=_REM3;F3=_FG3;M3=_M3;gm=0;z2t=0;en=0;ps=[]
	for si,(plo,phi)in enumerate(st):
		L_i=int(2.0**plo)|1;hi_p=int(2.0**phi)
		if(hi_p&1)==0:hi_p-=1
		M_s=(hi_p-L_i)//2+1;pavg=0.5*(plo+phi);ti=15
		for k,cut in enumerate(cuts):
			if pavg<=cut:ti=k;break
		B2,B1,B0,BR=W20_G_CFGS[ti];sh2,sh1,sh0=32-B2,32-B1,32-B0;m2,m1,m0=(1<<B2)-1,(1<<B1)-1,(1<<B0)-1;shl=38-BR;dw=[]
		for kd in range(nd_):
			_,pv,_,u,B_,h_,rng=KT(hb,si,kd,L_i,M_s,Em);rt=KT._last_rt;plg=l2(pv)
			Z=[2.0**(l2(Vb[12-k]/Vb[12])+0.5*(l2(B_[k])-k*lcr))for k in range(1,12)]
			mq=[[(h_[i][j]<<32)//B_[j+1]if i>j else 0 for j in range(12)]for i in range(12)]
			mf=[[h_[i][j]/B_[j+1]if i>j else 0.0 for j in range(12)]for i in range(12)]
			bs2=[B_[k+1]/B_[k]for k in range(12)];EK=[min((1<<64)-1,(B_[k+1]<<64)//(B_[k]*cr))for k in range(12)]
			GW=[((B_[k]*cr<<38)+B_[k+1]-1)//B_[k+1]for k in range(12)];A9=[0]*12
			for k in range(11,-1,-1):bw=iq((B_[k]*cr+B_[k+1]-1)//B_[k+1])+1;A9[k]=bw+sum((A9[j]+1)//2 for j in range(k+1,12))
			GX=[sum(A9[j]for j in range(k+1,12))+1 for k in range(12)]
			Aq=[((v[0]+2*v[2]+2*v[3]+v[5])%3,(v[0]+2*v[1]+2*v[3]+v[4]+2*v[5])%3,(v[0]+2*v[1]+2*v[2]+v[3]+2*v[4]+v[5])%3,(v[6]+2*v[8]+2*v[9]+v[11])%3,(v[6]+2*v[7]+2*v[9]+v[10]+2*v[11])%3,(v[6]+2*v[7]+2*v[8]+v[9]+2*v[10]+v[11])%3)for v in u]
			Aht=[[Aq[11-j][cc]for j in range(9)]for cc in range(6)]
			s0,s1,s2,s3,s4,s5=Aq[0];a10,a11,a12,a13,a14,a15=Aq[1];a20,a21,a22,a23,a24,a25=Aq[2]
			s02,s12,s22,s32,s42,s52=M3[s0+s0],M3[s1+s1],M3[s2+s2],M3[s3+s3],M3[s4+s4],M3[s5+s5]
			mu21,mu20,mu10=mq[2][1],mq[2][0],mq[1][0];mf21,mf20,mf10=mf[2][1],mf[2][0],mf[1][0]
			b22,b21,b20=bs2[2],bs2[1],bs2[0];i22,i21,i20=1.0/b22,1.0/b21,1.0/b20
			gx0,gx1,gx2=GX[0],GX[1],GX[2];ek1,ek2,gw0=EK[1],EK[2],GW[0]
			dp=DLO if plg<=53.0 else DHI;flr=Ko(pv,rt)if plg<=53.0 else None;fl=flr if(flr is not None and flr>=0.0)else 0.0;em_dr=EI+dp
			Rb=sq(crf)+0.5*sq(sum(bs2[3:12]));isB=[1.0/sq(bs2[k])for k in range(12)]
			mr=[[mq[i][k]for i in range(11,k,-1)]for k in range(12)];mfr=[[mf[i][k]for i in range(11,k,-1)]for k in range(12)]
			mr2,mr1,mr0=mr[2][:9],mr[1][:9],mr[0][:9];mf2,mf1,mf0=mfr[2][:9],mfr[1][:9],mfr[0][:9]
			ga=rng.gauss;rn=rng.random;spu=0.0;snl=0.0;snpp=0.0;sL=0;got=0;att=0
			while got<np_ and att<np_*40:
				att+=1;gv=(ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1))
				rad=Rb*(rn()**i9)/sq(sp(gv,gv));xh=[];rf=crf;ok=True
				for ik in range(9):
					k=11-ik;cf=-sp(mfr[k],xh)if ik else 0.0;xk=round(cf+gv[ik]*rad*isB[k]);xh.append(xk);dk_f=xk-cf;rf-=dk_f*dk_f*bs2[k]
					if rf<=0.0:ok=False;break
				if not ok:continue
				got+=1;c2f=-sp(mf2,xh);c10=-sp(mf1,xh);c00=-sp(mf0,xh);r2=sq(rf*i22);tL=0;bc={}
				for x2 in range(ce(c2f-r2),fl_(c2f+r2)+1):
					d2=x2-c2f;r2f=rf-d2*d2*b22
					if r2f<0.0:continue
					c1f=c10-mf21*x2;r1=sq(r2f*i21)
					for x1 in range(ce(c1f-r1),fl_(c1f+r1)+1):
						d1=x1-c1f;r1f=r2f-d1*d1*b21
						if r1f<0.0:continue
						c0f=c00-mf20*x2-mf10*x1;r0=sq(r1f*i20);lo0=ce(c0f-r0);hi0=fl_(c0f+r0)
						if lo0<=hi0:tL+=(hi0-lo0+1);bc[(x2,x1)]=(lo0,hi0)
				if tL==0:en+=1
				rem=ce(rf/crf*AF);C2=-sp(mr2,xh);c1b=-sp(mr1,xh);c0b=-sp(mr0,xh);S2=C2>>32
				p0=sp(Aht[0],xh)%3;p1=sp(Aht[1],xh)%3;p2=sp(Aht[2],xh)%3;p3=sp(Aht[3],xh)%3;p4=sp(Aht[4],xh)%3;p5=sp(Aht[5],xh)%3
				re=rem+PS;z2t+=1
				if re>(1<<38)-1:re=(1<<38)-1
				r3h=((re>>shl)+1)<<shl
				if r3h<re:r3h=re
				c1_0=c1b-mu21*S2;M1=c1_0>>32;c0_0=c0b-mu20*S2-mu10*M1;M0=c0_0>>32
				f2=((C2-(S2<<32))>>sh2)&m2;f1=((c1_0-(M1<<32))>>sh1)&m1;f0=((c0_0-(M0<<32))>>sh0)&m0
				C2l,C2h=f2<<sh2,((f2+1)<<sh2)-1;C1l,C1h=f1<<sh1,((f1+1)<<sh1)-1;C0l,C0h=f0<<sh0,((f0+1)<<sh0)-1
				cL=0;tot=lt6=lt16=0;gc={};par=0;npu=0.0;nem=0;bg=bc.get;gg=gc.get
				for g2 in(-1,1):
					st2=0 if g2<0 else 1
					for t2 in range(121):
						dx2=st2+g2*t2;v2=dx2<<32;d2=(C2l-v2)if v2<C2l else((v2-C2h)if v2>C2h else 0)
						c2=0 if d2<=gx2 else((((d2-gx2)>>13)**2)*ek2)>>64
						if c2>r3h:break
						r2h=r3h-c2;c1l=C1l-mu21*dx2;c1h=C1h-mu21*dx2;m1b=c1l>>32;x2=S2+dx2;r23=x2%3;d23=(dx2%3)*9
						q0=M3[p0+r23*a20];q1=M3[p1+r23*a21];q2=M3[p2+r23*a22];q3=M3[p3+r23*a23];q4=M3[p4+r23*a24];q5=M3[p5+r23*a25];c0s2=-mu20*dx2
						for g1 in(-1,1):
							st1=0 if g1<0 else 1
							for t1 in range(121):
								dx1=m1b+st1+g1*t1;v1=dx1<<32;d1=(c1l-v1)if v1<c1l else((v1-c1h)if v1>c1h else 0)
								c1=0 if d1<=gx1 else((((d1-gx1)>>13)**2)*ek1)>>64
								if c1>r2h:
									if(g1<0 and v1<c1l)or(g1>0 and v1>c1h):break
									continue
								r1h=r2h-c1;rad0=iq((((r1h*gw0)>>64)+1)<<52)+1;c0s=c0s2-mu10*dx1
								lo0=(C0l+c0s-gx0-rad0+D0-1)>>32;hi0=(C0h+c0s+gx0+rad0)>>32
								if lo0<=hi0:
									x1=M1+dx1;x0l=M0+lo0;x0h=M0+hi0;Lc=x0h-x0l+1;bc_=bg((x2,x1))
									if bc_ is not None:
										ao=x0l if x0l>bc_[0]else bc_[0];bo=x0h if x0h<bc_[1]else bc_[1]
										if ao<=bo:cL+=(bo-ao+1)
									r13=x1%3;r03=x0l%3;u0=M3[q0+r13*a10+r03*s0];u1=M3[q1+r13*a11+r03*s1];u2=M3[q2+r13*a12+r03*s2];u3=M3[q3+r13*a13+r03*s3];u4=M3[q4+r13*a14+r03*s4];u5=M3[q5+r13*a15+r03*s5]
									cm=(1 if((u0==0 and u3==0)or(u1==0 and u4==0)or(u2==0 and u5==0))else 0)|(2 if((M3[u0+s0]==0 and M3[u3+s3]==0)or(M3[u1+s1]==0 and M3[u4+s4]==0)or(M3[u2+s2]==0 and M3[u5+s5]==0))else 0)|(4 if((M3[u0+s02]==0 and M3[u3+s32]==0)or(M3[u1+s12]==0 and M3[u4+s42]==0)or(M3[u2+s22]==0 and M3[u5+s52]==0))else 0)
									if cm==0:M3c=Lc;fg3=0
									elif cm==7:M3c=0;fg3=-1
									else:M3c=(Lc//3)*P3[cm]+R3[cm][Lc%3];fg3=F3[cm]if M3c else-1
									tot+=1
									if Lc<=6:lt6+=1
									if Lc<=16:lt16+=1
									else:xk=((d23+(dx1%3)*3+(lo0%3))<<10)|(Lc if Lc<1023 else 1023);gc[xk]=gg(xk,0)+1
									if M3c==0:npu+=(2.0 if par==0 else 4.0);par^=1
									else:nem+=M3c;nc=(M3c+15)>>4;rds=3.0*nc if(nc&1)==0 else(3.0*nc+(-1.0 if par==0 else 1.0));par^=(nc&1);npu+=em_dr*M3c+rds+(2.0 if fg3==2 else 0.0)
				if cL<tL:gm+=(tL-cL)
				cv=(3.0*tot+(1.0 if(tot&1)==0 else 0.0))if tot>0 else 0.0;c_e4=_eval_pp3i(tot,lt16,lt6,gc,PO,TO);c_nl=_eval_pp3i(tot,lt16,lt6,gc,PN,TO)
				spu+=(npu-(cv-c_e4))*(63.0/64.0);snl+=(npu-(cv-c_nl)+DNA*nem)*(63.0/64.0);snpp+=npu;sL+=tL
			lir=fl+spu/max(1,sL);lnl=fl+snl/max(1,sL);lnp=fl+snpp/max(1,sL);z34=sum(Z[3:11]);z410=(z34-Z[3])+Z[10]
			dw.append((lir+AD*Z[2]+BD*Z[3]+UU*z34+UL*z410,lnl+ANL*Z[2]+BNL*Z[3]+UNL*z34+UL*z410,lnp+AD*Z[2]+BD*Z[3]+UU*z34+UL*z410))
		ps.append((plo,phi,dw))
	def _agg(pl,ph,col):
		wt=0.0;mu=0.0;v=0.0
		for plo,phi,dw in ps:
			a=max(pl,plo);b=min(ph,phi)
			if b<=a:continue
			w=math.log(b/a);wt+=w;vals=[d[col]for d in dw];ms=sum(vals)/nd_;vs=sum((x-ms)**2 for x in vals)/(nd_-1)/nd_;mu+=w*ms;v+=(w*w)*vs
		mu/=wt;se=sq(v)/wt;return round(mu,5),round(se,5),round(mu+3.0*se,5)
	m665,s665,u665=_agg(41.0,66.5,0);m660,s660,u660=_agg(41.0,66.0,0);m655,s655,u655=_agg(41.0,65.5,0);m39,s39,u39=_agg(39.0,66.5,0)
	_,_,un665=_agg(41.0,66.5,1);_,_,un39=_agg(39.0,66.5,1);_,_,up665=_agg(41.0,66.5,2);_,_,up39=_agg(39.0,66.5,2)
	res=dict(ok=bool(asm['ok']and gm==0 and u665<=PP.W20_CLAT_665 and u660<=PP.W20_CLAT_660 and u655<=PP.W20_CLAT_655 and u39<=PP.W20_CLAT_W20_39),asm=asm,orbits=len(st)*nd_,nodes=z2t,empty_nodes=en,grand_miss=gm,clat_665_mu=m665,clat_665_se=s665,clat_665_u3=u665,clat_665_bound_ok=u665<=PP.W20_CLAT_665,clat_660_mu=m660,clat_660_se=s660,clat_660_u3=u660,clat_660_bound_ok=u660<=PP.W20_CLAT_660,clat_655_mu=m655,clat_655_se=s655,clat_655_u3=u655,clat_655_bound_ok=u655<=PP.W20_CLAT_655,clat_39_mu=m39,clat_39_se=s39,clat_39_u3=u39,clat_39_bound_ok=u39<=PP.W20_CLAT_W20_39,clat_665_nols64_u3=un665,clat_39_nols64_u3=un39,clat_665_nopp3_u3=up665,clat_39_nopp3_u3=up39)
	_W20_LIVE_CACHE[ck]=dict(res);return res
