_A='PRICE_CAND';q=None;k=map;V=.0;t=tuple;Bs='emit9_step1';DT='chord_enter';DU='max_sa';EM='div_err';EL='t4_geom';T='top_%d';Bt='maxb';Bu='maxb2';Bw='lvs';Bx='wheel_disp4';By=bytearray;AO=list;B9=enumerate;AP=OverflowError;A7=dict;y=False;A0=zip;s=V;p=abs;n=int;j=min;h=any;g=t;a=float;J=True;O=1.;N=max;H=pow;F=round;E=q;D=len;C=sum;A=range;import math as P,random,struct as BB,stor_bound as I;Mt=[24,71,64,92,71,69,67,65,63,61,59,92];OT=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2);Je=A7(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2);EMIT8_P_MIN=1<<39;EMIT8_P_MAX=n(2.**66.5);LQ=.006;E8_LOG2_V_LO=84.55;ON=[[A/I.G_SC for A in A]for A in I.G]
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
		if B&7 not in(1,3)or M.T.gcd(B,16294579238595022365)!=1 or not M.LE(B):continue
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
_W20_LIVE_CACHE={}
def _cnt_insns(block):
	import re
	n=0;ls=0
	for ln in block.splitlines():
		ln=ln.split('//',1)[0]
		for st in ln.split(';'):
			st=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',st).strip()
			if not st or st.startswith('.'):continue
			op=st.split()[0].lower()
			if op in('ul','us','we','wc','ec','oc','nb','nc','np','ckm','fn','ld64'):continue
			n+=1
			if op in('ld64b','st64b'):ls+=1
	return n,ls
def verify_w20_dmr_asm(dp_):
	import re,hashlib,pt_pop as PP
	from pathlib import Path
	p=Path(dp_);tx=p.read_text(encoding='ascii');sh=hashlib.sha256(tx.encode('ascii')).hexdigest();rs,rf,rS=re.search,re.findall,re.S
	def _cf(src):
		nx_=not rs(r'\b[xw]18\b',src);na_=not rs(r'\badrp\b|\bgot\b',src,re.I);ns_=J
		for ln in src.splitlines():
			ln=ln.split('//',1)[0]
			for st in ln.split(';'):
				st=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',st).strip()
				if not st or st.startswith('.'):continue
				tk=st.split(E,1)
				if D(tk)>1 and rs(r'(?<![\\A-Za-z0-9_])[vqdszh][0-9]+\b',tk[1]):ns_=y
		lp=rf(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',src)
		return nx_,na_,ns_,all(not(n(d)<=n(b)<=n(d)+7)for(d,b)in lp),D(lp)
	nx,na,ns,nlo,nls=_cf(tx);nlo=nlo and nls>=4
	mc={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',tx,rS)}
	sy=all(s in tx for s in'b15_c3_build_b0row_ls64 w15_e8_owner_drain w20_s2_upper_level_loop_pb_batch w20_polx_init_p2_ring w21_polx_t6_get_stub_ptr _w20_srt_leaf_198_asm _w20_srt_leaf_383_asm _w20_srt_leaf_472_asm'.split())
	wr=rf(r'W22_DL3_FAST\s+(\w+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)',tx);ts=set();mnb=0;wt=D(wr)>=14
	for nm,c2,c1,c0,cr,nb in wr:
		b2,b1,b0,br=32-n(c2),32-n(c1),32-n(c0),38-n(cr)
		if n(nb)!=b2+b1+b0+br or(br+1)+b0+b1+b2>32 or nm not in(f'w22_dl3_fast_{b2}{b1}{b0}_{br}','w22_dl3_fast_8k'):wt=y
		ts.add((b2,b1,b0,br))
		if n(nb)>mnb:mnb=n(nb)
	wt=wt and set(PP.W22_G_CFGS_OPT).issubset(ts);mcm=(1<<mnb)if mnb>0 else 0;mcu=(1<<(mnb+1))if mnb>0 else 0;ce_=wt and mnb<=29 and(mcu*1032<=I.A8)
	mu=rs(r'\.Lw20um:(.*?)\.Lw20us:',tx,rS);nu,lu=_cnt_insns(mu.group(1)if mu else'');uu=F((nu-1.+.09)*1.05,4);ul=F((nu-3.+.5)*1.05,4);uun=F((nu-1.+3.*N(1,lu)+.09)*1.05,4)
	nse,lse=_cnt_insns(mc.get('W22_END',''));lse=N(1,lse);nsl,_=_cnt_insns(mc.get('W22_LEAF',''));nsl=N(0,nsl-1)
	mmp=rs(r'\.L_\\pb\\\(\)_mp:(.*?)\.L_\\pb\\\(\)_c001:',mc.get('W22_DL3_FAST',''),rS);nmh,lmh=_cnt_insns(mmp.group(1)if mmp else'');nmh=N(0,nmh-1)
	ar=.955*(nmh+.5+nsl+nse)+.045*46.;lt=N(1,lse+lmh);ad=F(ar*1.05,4);adn=F((ar+3.*lt)*1.05,4);bd=31.5;bdn=F(31.5+3.*lse*1.05,4)
	we1=all('x22'not in mc.get(k,'')and'x30'not in mc.get(k,'')for k in('WE1','WE5'))
	pem=N(_cnt_insns(mc.get(k,''))[0]for k in('WE0','WK1','WK2','WK3'));nta,lta=_cnt_insns(mc.get('WTL0_A',''));ntb,ltb=_cnt_insns(mc.get('WTL0_B',''));ppk=N(nta,ntb);ppn=ppk+3*N(1,lta,ltb);t4o=2 if('WLT4_L'in mc and'WTL04_A'in mc)else 99
	def _t6(mn,nc):
		b_=mc.get(mn,'')
		if not b_:return 99,99
		ne=D(rf(r'\bWE0\b',b_));nl=D(rf(r'\bLD64_[02]\b',b_));nt,_=_cnt_insns(b_);d_=nt-ne;return(d_ if ne==nc else 99),(d_+3*nl if ne==nc else 99)
	c6,c6n=_t6('W21_T6_DAG_BODY',6);c6e,c6en=_t6('W21_T6_END_BODY',6);c11e,c11en=_t6('W21_T11_END_BODY',11);c3e,_=_t6('W21_T3_END_BODY',3);t6=bool(c6==4 and c6e==2 and c11e==4 and c3e==1)
	mdr=rs(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',tx,rS);drb=mdr.group(1)if mdr else'';dr=bool(drb and'.rept 256'in drb and('LD64_0'in drb or'ld64b'in drb)and'staddb'in drb);dlo,dhi_,dna=1.254,1.257,.375
	rd_=lambda f:(p.parent/f).read_text(encoding='ascii');ps_,cs_,ss_=rd_('kernels_pt.s'),rd_('kernels_w11_cof_b15.s'),rd_('kernels_w11_s4.s')
	px,pa,p_s,plo,_=_cf(ps_);cx,ca_,c_s,clo,_=_cf(cs_);sx,sa,s_s,slo,_=_cf(ss_)
	pm={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',ps_,rS)};ntf,ltf=_cnt_insns(pm.get('W21_T8F',''));ntr,ltr=_cnt_insns(pm.get('W21_T8R',''));t8r=N(ntf,ntr)/8.+.07;t8l=F(t8r*1.05,4);t8n=F((t8r+3.*N(2,ltf,ltr)/8.+3./64.)*1.05,4)
	t8=bool('w21_b15_build_batch_fwd_ls64'in ps_ and'w21_b15_build_batch_rev_ls64'in ps_ and ntf==11 and ntr==11 and t8l<=PP.W21_B15_BLD and t8n<=PP.W21_B15_BLD_NOLS64)
	mpf=rs(r'\.Lpf_b64:(.*?)\.Lpf_b8:',ps_,rS);npfb,_=_cnt_insns(mpf.group(1)if mpf else'');lpfb=D(rf(r'\bST64_0\b',mpf.group(1)if mpf else''));mcq=rs(r'\.Lcq_loop:(.*?)\.Lcq_skip:',ps_,rS);cqb=mcq.group(1)if mcq else'';ncq,_=_cnt_insns(cqb)
	pr3=bool('w21_pt_build_rem3_fill_ls64_asm'in ps_ and'w21_pt_build_cost_q38_batch_asm'in ps_ and npfb==18 and lpfb==8 and 14<=ncq<=22 and not rs(r'\b[us]div\b|\bfsqrt\b',cqb)and'_w20_norm_f_full_asm'in ps_ and'_w20_norm_g_full_asm'in ps_)
	b15=all(s in cs_ for s in'_w20_b15_unfold_snap_ls64_asm _w20_b15_unfold_z12_1span_line_asm _w20_b15_unfold_z12_2span_line_asm _w20_b15_unfold_z3_all1_line_asm _w20_b15_unfold_z3_r0_2s_line_asm _w20_b15_unfold_z3_r2_2s_line_asm w20_scanzero_b1run_batch w20_scanzero_case_off'.split())
	s4o=all(s in ss_ for s in'w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr'.split())
	mcr=rs(r'_w22_crt14_priv2x30_u384_ls64_asm:(.*?)\.Lw22c_ret:',ps_,rS);cb=mcr.group(1)if mcr else'';mcp=rs(r'\.Lw22c_p:(.*?)b\.ne \.Lw22c_p',cb,rS);mcw=rs(r'\.Lw22c_w:(.*?)\.Lw22c_p:',cb,rS);mce=rs(r'b\.ne \.Lw22c_p(.*?)b\.ne \.Lw22c_w',cb,rS)
	ncp,lcp=_cnt_insns((mcp.group(1)+'b.ne .Lw22c_p')if mcp else'');ncw,lcw=_cnt_insns(mcw.group(1)if mcw else'');nce,lce=_cnt_insns((mce.group(1)+'b.ne .Lw22c_w')if mce else'');co=ncw+14*ncp+nce;cl=lcw+14*lcp+lce;cbl=F(co*1.05,2);cnl=F((co+3*cl)*1.05,2)
	c14=bool(cb and cl==58 and 600<=co<=700 and cbl<=PP.W22_G14_CRT and cnl<=PP.W22_G14_CRT_NOLS64)
	sib=bool(px and pa and p_s and plo and cx and ca_ and c_s and clo and sx and sa and s_s and slo and t8 and pr3 and b15 and s4o and c14)
	ok=bool(nx and na and ns and nlo and sy and ce_ and we1 and dr and t6 and sib and ppk==3 and pem==4 and t4o==2 and ad<=24.5 and uu<=21.2)
	return A7(ok=ok,dmr_sha256=sh[:16],no_x18=nx,no_adrp=na,no_simd=ns,no_ls64_overlap=nlo,ls64_ops_checked=nls,syms_ok=sy,wt_ok=wt,we1_ok=we1,cells_ok=ce_,max_nb=mnb,max_cells_mir=mcm,max_cells_unmir=mcu,dr_ok=dr,t6_ok=t6,t8_ok=t8,pt_rem3_ok=pr3,b15u_ok=b15,s4_20_ok=s4o,crt14_ok=c14,crt14_ops=co,crt14_ls64=cl,crt14_billed=cbl,crt14_nols64=cnl,t8_ls64=t8l,t8_nols64=t8n,a_dl3=ad,a_dl3_nols64=adn,b_dl3=bd,b_dl3_nols64=bdn,u_up=uu,u_up_nols64=uun,ul_up=ul,pp3i_emit=pem,pp3i_pkt=ppk,pp3i_pkt_nols64=ppn,t4_oh=t4o,c6=c6,c6_nols64=c6n,c6e=c6e,c6e_nols64=c6en,c11e=c11e,c11e_nols64=c11en,c3e=c3e,dr_lo=dlo,dr_hi=dhi_,dr_nols64_add=dna,rem3_b64_ops=npfb,cost_q38_ops=ncq)
def _eval_w21_t6t7(hs,tot,gc,po=3.,to=2.,c6=4.,c6e=2.,c11e=4.):
	if not tot:return V
	ng=s1g=0
	for cnt in gc.values():
		q,r2=divmod(cnt,3);ng+=q
		if r2==2:ng+=1
		elif r2==1:s1g+=1
	rm=AO(hs);pr=V;nt=0;th=C(rm[1:17])
	if ng==0 and s1g==0:
		for L in A(1,13):
			if rm[L]==th and rm[L]>=11 and(rm[L]-11)%6==0:return((rm[L]-11)//6)*c6+c11e
	for L in A(1,13):
		if rm[L]>=6:q,rm[L]=divmod(rm[L],6);pr+=q*c6;nt+=q
	for p in A(6):
		s=rm[2*p+1]+rm[2*p+2]
		if s>=5:
			q6,r6=divmod(s,6)
			if r6==5:pr+=(q6+1)*c6;nt+=(q6+1);s=0
			else:pr+=q6*c6;nt+=q6;s=r6
		rm[2*p+1]=s;rm[2*p+2]=0
	l16=C(rm[1:17]);l6=C(rm[1:7])
	if l16==0 and ng==0 and s1g==0:return(pr-(c6-c6e))if nt>0 else V
	bs=1e18;oh=po+2.
	for e4 in A(2 if l6>=4 else 1):
		ne,r=divmod(l16-4*e4,3);s1=s1g
		if r==2:ne+=1
		elif r==1:s1+=1
		np_,sr=divmod(s1,2);n3=ne+ng
		if e4:op=(pr+to)if(n3+np_+sr==0)else(pr+po*n3+oh*np_+po*sr+to)
		else:bc=pr+po*n3+oh*np_;op=(bc+po-2.)if sr else(bc-2.)
		if op<bs:bs=op
	return bs
_M3=(0,1,2)*4;_AT=E
def _gat():
	global _AT
	if _AT is E:
		b6=g((al,al.bit_count(),g((L//6)*al.bit_count()+(al&((1<<(L%6))-1)).bit_count()for L in A(17)))for al in A(64))
		_AT=g(g(b6[C(1<<j for j in A(6)if not((cm>>(j%3))&1)and((ps^(p0 if(j&1)else 0))!=0))]for cm in A(8)for ps in A(64))for p0 in A(64))
	return _AT
def _dp2():
	W=[0,0,0]
	for i,r in B9(M._w):
		p=[x&1 for x in r]
		if(p[0]^p[3]^p[4]^p[5])&1:W[0]|=(1<<i)
		if(p[1]^p[4]^p[5])&1:W[1]|=(1<<i)
		if(p[2]^p[3]^p[4])&1:W[2]|=(1<<i)
	return g(W)
_AL_R=g(g(r for r in A(6)if(al>>r)&1)for al in A(64));_IQ52=g(P.isqrt(x<<52)+1 for x in A(4096))
def _cd0(qa0,ba0,qae,x2,x1,x0l,Lc,al,M6,bva,bvb,Dc,st,sk=E):
	E00,E2,c85,c69=st[0],st[1],st[4],st[5]
	if sk is E and qa0>c85 and qae>c85:
		jm=-ba0//E2
		if qa0+jm*(ba0+jm*E00)>c85 and qa0+(jm+1)*(ba0+(jm+1)*E00)>c85:return M6,0
	nd=fn=0;ak=E;R_=A;rs=_AL_R[al]
	if sk is not E:ivs=((0,sk[0]),(sk[1],Lc))
	elif Lc>8 and(di:=ba0*ba0-4*E00*(qa0-c69))>0:sd=st[26](di);fl_=st[27];jl=N(0,j(Lc,fl_((-ba0-sd)/E2)+2));jh=N(jl,j(Lc,fl_((-ba0+sd)/E2)-1));ivs=((0,jl),(jh,Lc))
	else:ivs=((0,Lc),)
	for lo,hi in ivs:
		if lo>=hi:continue
		lm6=lo%6
		for r in rs:
			dr=r-lm6
			k0=lo+(dr if dr>=0 else dr+6)
			for k_ in R_(k0,hi,6):
				qa=qa0+k_*(ba0+k_*E00)
				if qa>c85:nd+=1
				elif qa>c69:
					if ak is E:
						_,_,cr,_,c85,c69,icrf,Dm,D00,M22,M21,M11,M20,M10,u2a,u1a,u0a,u2b,u1b,u0b,G21,D21,mg,lm,lpf,sp,_,_,pq_,mv6=st;R6=R_(6);dd=Dc[0]
						if dd is E:mv=[mv6(m_,bva)for m_ in Dm];dd=g((1764*sp(bva,mv[k]),3528*sp(u2a,mv[k]),3528*sp(u1a,mv[k]),M22[k+1],M21[k+1],M11[k+1],3528*sp(u0a,mv[k]),M20[k+1],M10[k+1])for k in R6);Dc[0]=dd
						ak=[t[0]+x2*(t[1]+x2*t[3])+x1*(t[2]+x2*t[4]+x1*t[5])for t in dd];bk=[t[6]+x2*t[7]+x1*t[8]for t in dd]
					x0=x0l+k_;q0=ak[0]+x0*(bk[0]+x0*D00[0]);q1=ak[1]+x0*(bk[1]+x0*D00[1]);q2=ak[2]+x0*(bk[2]+x0*D00[2]);q3=ak[3]+x0*(bk[3]+x0*D00[3]);q4=ak[4]+x0*(bk[4]+x0*D00[4]);q5=ak[5]+x0*(bk[5]+x0*D00[5])
					if(q0<0 or q1<0 or q2<0 or q3<0 or q4<0 or q5<0)and not lpf((q0*icrf,q1*icrf,q2*icrf,q3*icrf,q4*icrf,q5*icrf),O-qa*icrf,mg,lm):
						nd+=1;pb=pq_([bvb[c]+x2*u2b[c]+x1*u1b[c]+x0*u0b[c]for c in R6]);qb=1000*sp(pb,G21)
						if qa+qb<=cr and qb<=c85 and all(qv+1000*sp(pb,D21[k])>=0 for k,qv in B9((q0,q1,q2,q3,q4,q5))):fn+=1
	return nd,fn
def _r3(cfg,orbs,sr,cfg2,ctx,st):
	M3,T03,T14,T25,a20,a21,a22,a23,a24,a25,p20,p21,p22,atl,u21,u20,u10,g0,g1_,g2_,e1,e2,gw,D0,iq,E22,E11,E00,E21,E20,E10,E2,c85,c69,PO,PN,EI,TO,C6,C6N,C6E,C6EN,C11,C11N,dp,DNA,fl=ctx
	R_,E_,V_,O_,N_=A,E,V,O,N;iq52=_IQ52;B2,B1,B0,BR=cfg;s2,s1,s0=32-B2,32-B1,32-B0;m2,m1,m0=(1<<B2)-1,(1<<B1)-1,(1<<B0)-1;sl=37-BR;spu=snl=sls=snd=snp=sp2=sd2=sn2=V_;sL=gm=zt=zh=en=et=ed=fn=0;edp=EI+dp;cd0=_cd0;ev6=_eval_w21_t6t7
	if cfg2:_,B12,B02,BR2=cfg2;s12,s02=32-B12,32-B02;m12,m02=(1<<B12)-1,(1<<B02)-1;sl2=37-BR2;sb1=(B1==B12);sb0=(B0==B02)
	else:sl2=0;sb1=sb0=J
	if not cfg2:
		for tL,bc,bva,bvb,eb,eb2,eb1,eb0,Dc,dc,C2,S2,c10,M1,c00,M0,p0,p1,p2,p3,p4,p5,pp2,re in orbs:
			if sr:
				if tL==0:en+=1
				zt+=1
				if re>=(1<<37):zh+=1
			r3=((re>>sl)+1)<<sl
			if r3<re:r3=re
			f2=((C2-(S2<<32))>>s2)&m2;f1=((c10-(M1<<32))>>s1)&m1;f0=((c00-(M0<<32))>>s0)&m0;C2l,C2h=f2<<s2,((f2+1)<<s2)-1;C1l,C1h=f1<<s1,((f1+1)<<s1)-1;C0l,C0h=f0<<s0,((f0+1)<<s0)-1
			cL=tot=par=nem=ndm=0;hs=[0]*17;gc={};npu=V_;bg=bc.get;gg=gc.get;dg=dc.get
			for d_2 in(-1,1):
				st2=0 if d_2<0 else 1
				for t2 in R_(121):
					dx2=st2+d_2*t2;v2=dx2<<32;d2=(C2l-v2)if v2<C2l else((v2-C2h)if v2>C2h else 0);c2=0 if d2<=g2_ else((((d2-g2_)>>13)**2)*e2)>>64
					if c2>r3:break
					r2=r3-c2;c1l=C1l-u21*dx2;c1h=C1h-u21*dx2;m1b=c1l>>32;x2=S2+dx2;r23=x2%3;d23=(dx2%3)*9
					q03=(M3[p0+r23*a20]*3+M3[p3+r23*a23])*9;q14=(M3[p1+r23*a21]*3+M3[p4+r23*a24])*9;q25=(M3[p2+r23*a22]*3+M3[p5+r23*a25])*9;t29=((T03[q03]|T14[q14]|T25[q25])<<6,(T03[q03+1]|T14[q14+1]|T25[q25+1])<<6,(T03[q03+2]|T14[q14+2]|T25[q25+2])<<6,(T03[q03+3]|T14[q14+3]|T25[q25+3])<<6,(T03[q03+4]|T14[q14+4]|T25[q25+4])<<6,(T03[q03+5]|T14[q14+5]|T25[q25+5])<<6,(T03[q03+6]|T14[q14+6]|T25[q25+6])<<6,(T03[q03+7]|T14[q14+7]|T25[q25+7])<<6,(T03[q03+8]|T14[q14+8]|T25[q25+8])<<6)
					px2=pp2^(p22 if(x2&1)else 0);cs2=-u20*dx2;ex2=eb+x2*(eb2+x2*E22);ex21=eb1+x2*E21;ex20=eb0+x2*E20
					for d_1 in(-1,1):
						st1=0 if d_1<0 else 1
						for t1 in R_(121):
							dx1=m1b+st1+d_1*t1;v1=dx1<<32;d1=(c1l-v1)if v1<c1l else((v1-c1h)if v1>c1h else 0);c1=0 if d1<=g1_ else((((d1-g1_)>>13)**2)*e1)>>64
							if c1>r2:
								if(d_1<0 and v1<c1l)or(d_1>0 and v1>c1h):break
								continue
							x1=M1+dx1;cs=cs2-u10*dx1;xv=(((r2-c1)*gw)>>64)+1;rd=iq52[xv]if xv<4096 else iq(xv<<52)+1;l0=(C0l+cs-g0-rd+D0-1)>>32;h0=(C0h+cs+g0+rd)>>32
							if l0>h0:continue
							bce=bg((x2<<20)|(x1&0xFFFFF));x0l=M0+l0;x0h=M0+h0;Lc=x0h-x0l+1
							if bce is not E_:
								ao=x0l if x0l>bce[0]else bce[0];bo=x0h if x0h<bce[1]else bce[1]
								if ao<=bo:cL+=bo-ao+1
							r13=(x1%3)*3;r03=x0l%3;al,abc,r17=atl[t29[r13+r03]|(px2^(p21 if(x1&1)else 0)^(p20 if(x0l&1)else 0))]
							M6=r17[Lc]if Lc<=16 else(Lc//6)*abc+r17[Lc%6]
							if M6:
								ex1=ex2+x1*(ex21+x1*E11);ex10=ex20+x1*E10;qa0=ex1+x0l*(ex10+x0l*E00);ba0=ex10+x0l*E2;qae=qa0+(Lc-1)*(ba0+(Lc-1)*E00);ndl=fnl=0
								if qa0>c69 or qae>c69:
									if qa0>c85 and qae>c85 and(ba0>=0 or ba0+(Lc-1)*E2<=0):ndl=M6
									else:
										dk=(x2,x1,x0l,Lc);rv=dg(dk)
										if rv is E_:rv=cd0(qa0,ba0,qae,x2,x1,x0l,Lc,al,M6,bva,bvb,Dc,st);dc[dk]=rv
										ndl,fnl=rv
								eim=edp*M6
								if M6<=16:nc,n1=1,1
								else:nc=(M6+15)>>4;n1=nc&1
								tot+=1
								if Lc<=16:hs[Lc]+=1
								else:xk=((d23+(dx1%3)*3+(l0%3))<<10)|(Lc if Lc<1023 else 1023);gc[xk]=gg(xk,0)+1
								nem+=M6;npu+=(2. if par==0 else 4.)+eim if nc==1 else(3.*nc if n1==0 else 3.*nc+(-1. if par==0 else 1.))+eim;par^=n1;ndm+=ndl;fn+=fnl
			if cL<tL:gm+=(tL-cL)
			cv=(3.*tot+(O_ if(tot&1)==0 else V_))if tot>0 else V_;ce4=ev6(hs,tot,gc,PO,TO,C6,C6E,C11);lm_=nem-ndm
			if sr:et+=nem;ed+=ndm;cnl=ev6(hs,tot,gc,PN,TO+3.,C6N,C6EN,C11N);snl+=npu-(cv-cnl)-dp*ndm+DNA*lm_
			bd=npu-(cv-ce4)-dp*ndm;spu+=bd;snd+=npu-(cv-ce4);sls+=bd+2.*nem+2.*lm_;snp+=npu;sL+=tL
		d_=N_(1,sL);return(fl+spu/d_,fl+snl/d_,fl+sls/d_,fl+snd/d_,fl+snp/d_),E_,(gm,zt,zh,en,et,ed,fn)
	for tL,bc,bva,bvb,eb,eb2,eb1,eb0,Dc,dc,C2,S2,c10,M1,c00,M0,p0,p1,p2,p3,p4,p5,pp2,re in orbs:
		if sr:
			if tL==0:en+=1
			zt+=1
			if re>=(1<<37):zh+=1
		r3=((re>>sl)+1)<<sl
		if r3<re:r3=re
		f2=((C2-(S2<<32))>>s2)&m2;f1=((c10-(M1<<32))>>s1)&m1;f0=((c00-(M0<<32))>>s0)&m0;C2l,C2h=f2<<s2,((f2+1)<<s2)-1;C1l,C1h=f1<<s1,((f1+1)<<s1)-1;C0l,C0h=f0<<s0,((f0+1)<<s0)-1
		if cfg2:
			r32=((re>>sl2)+1)<<sl2
			if r32<re:r32=re
			r3m=r3 if r3>=r32 else r32
			if sb1:C1l2,C1h2=C1l,C1h
			else:f12=((c10-(M1<<32))>>s12)&m12;C1l2,C1h2=f12<<s12,((f12+1)<<s12)-1
			if sb0:C0l2,C0h2=C0l,C0h
			else:f02=((c00-(M0<<32))>>s02)&m02;C0l2,C0h2=f02<<s02,((f02+1)<<s02)-1
			cL2=t2_=pa2=ne2=nd2=df2=0;h2=E_;g2s=E_;np2=V_;gg2=E_
		else:r3m,r32=r3,0
		cL=tot=par=nem=ndm=0;hs=[0]*17;gc={};npu=V_;bg=bc.get;gg=gc.get;dg=dc.get
		for d_2 in(-1,1):
			st2=0 if d_2<0 else 1
			for t2 in R_(121):
				dx2=st2+d_2*t2;v2=dx2<<32;d2=(C2l-v2)if v2<C2l else((v2-C2h)if v2>C2h else 0);c2=0 if d2<=g2_ else((((d2-g2_)>>13)**2)*e2)>>64
				if c2>r3m:break
				r2=r3-c2;r22=r32-c2;r2m=r3m-c2;c1l=C1l-u21*dx2;c1h=C1h-u21*dx2;c1l2=c1l if sb1 else C1l2-u21*dx2;c1h2=c1h if sb1 else C1h2-u21*dx2;m1b=(c1l2 if c1l2<c1l else c1l)>>32;x2=S2+dx2;r23=x2%3;d23=(dx2%3)*9
				q03=(M3[p0+r23*a20]*3+M3[p3+r23*a23])*9;q14=(M3[p1+r23*a21]*3+M3[p4+r23*a24])*9;q25=(M3[p2+r23*a22]*3+M3[p5+r23*a25])*9
				px2=pp2^(p22 if(x2&1)else 0);cs2=-u20*dx2;ex2=eb+x2*(eb2+x2*E22);ex21=eb1+x2*E21;ex20=eb0+x2*E20
				for d_1 in(-1,1):
					st1=0 if d_1<0 else 1
					for t1 in R_(121):
						dx1=m1b+st1+d_1*t1;v1=dx1<<32;d1=(c1l-v1)if v1<c1l else((v1-c1h)if v1>c1h else 0);c1=0 if d1<=g1_ else((((d1-g1_)>>13)**2)*e1)>>64
						if sb1:c12=c1
						else:d12=(c1l2-v1)if v1<c1l2 else((v1-c1h2)if v1>c1h2 else 0);c12=0 if d12<=g1_ else((((d12-g1_)>>13)**2)*e1)>>64
						if c1>r2m and c12>r2m:
							if(d_1<0 and v1<c1l and v1<c1l2)or(d_1>0 and v1>c1h and v1>c1h2):break
							continue
						x1=M1+dx1;cs=cs2-u10*dx1;o1=o2=False
						if c1<=r2:rd=iq(((((r2-c1)*gw)>>64)+1)<<52)+1;l0=(C0l+cs-g0-rd+D0-1)>>32;h0=(C0h+cs+g0+rd)>>32;o1=l0<=h0
						if cfg2 and c12<=r22:
							if sb0 and c12==c1 and r22==r2:l02,h02,o2=l0,h0,o1
							else:rd2=iq(((((r22-c12)*gw)>>64)+1)<<52)+1;l02=(C0l2+cs-g0-rd2+D0-1)>>32;h02=(C0h2+cs+g0+rd2)>>32;o2=l02<=h02
						if not(o1 or o2):continue
						bce=bg((x2<<20)|(x1&0xFFFFF));r13=(x1%3)*3;px1=px2^(p21 if(x1&1)else 0);ex1=ex2+x1*(ex21+x1*E11);ex10=ex20+x1*E10;ka=q03+r13;kb=q14+r13;kc=q25+r13
						its=((1,l0,h0),(2,l02,h02))if(o1 and o2 and(l0!=l02 or h0!=h02))else(((3,l0,h0),)if(o1 and o2)else(((1,l0,h0),)if o1 else((2,l02,h02),)))
						p1_=E_
						for fg,lo_,hi_ in its:
							x0l=M0+lo_;x0h=M0+hi_;Lc=x0h-x0l+1
							if bce is not E_:
								ao=x0l if x0l>bce[0]else bce[0];bo=x0h if x0h<bce[1]else bce[1]
								if ao<=bo:
									dL=bo-ao+1
									if fg&1:cL+=dL
									if fg&2:cL2+=dL
							r03=x0l%3;al,abc,r17=atl[((T03[ka+r03]|T14[kb+r03]|T25[kc+r03])<<6)|(px1^(p20 if(x0l&1)else 0))]
							M6=r17[Lc]if Lc<=16 else(Lc//6)*abc+r17[Lc%6]
							if M6:
								qa0=ex1+x0l*(ex10+x0l*E00);ba0=ex10+x0l*E2;qae=qa0+(Lc-1)*(ba0+(Lc-1)*E00);ndl=fnl=0
								if qa0>c69 or qae>c69:
									if qa0>c85 and qae>c85 and(ba0>=0 or ba0+(Lc-1)*E2<=0):ndl=M6
									elif fg==3:ndl,fnl=cd0(qa0,ba0,qae,x2,x1,x0l,Lc,al,M6,bva,bvb,Dc,st)
									elif fg==2 and p1_ is not E_ and lo_<=p1_[0]and p1_[1]<=hi_:e1_,e2_=cd0(qa0,ba0,qae,x2,x1,x0l,Lc,al,M6,bva,bvb,Dc,st,(p1_[0]-lo_,p1_[1]-lo_+1));ndl,fnl=p1_[2]+e1_,p1_[3]+e2_
									else:
										dk=(x2,x1,x0l,Lc);rv=dg(dk)
										if rv is E_:rv=cd0(qa0,ba0,qae,x2,x1,x0l,Lc,al,M6,bva,bvb,Dc,st);dc[dk]=rv
										ndl,fnl=rv
								if fg==1:p1_=(lo_,hi_,ndl,fnl)
								eim=edp*M6;xk=0 if Lc<=16 else(((d23+(dx1%3)*3+(lo_%3))<<10)|(Lc if Lc<1023 else 1023))
								if M6<=16:nc,n1=1,1
								else:nc=(M6+15)>>4;n1=nc&1
								if fg==3 and not df2:
									tot+=1
									if Lc<=16:hs[Lc]+=1
									else:gc[xk]=gg(xk,0)+1
									nem+=M6;npu+=(2. if par==0 else 4.)+eim if nc==1 else(3.*nc if n1==0 else 3.*nc+(-1. if par==0 else 1.))+eim;par^=n1;ndm+=ndl;fn+=2*fnl
								else:
									if not df2:df2=1;t2_,pa2,ne2,nd2,np2=tot,par,nem,ndm,npu;h2=hs[:];g2s=A7(gc);gg2=g2s.get
									if fg&1:
										tot+=1
										if Lc<=16:hs[Lc]+=1
										else:gc[xk]=gg(xk,0)+1
										nem+=M6;npu+=(2. if par==0 else 4.)+eim if nc==1 else(3.*nc if n1==0 else 3.*nc+(-1. if par==0 else 1.))+eim;par^=n1;ndm+=ndl;fn+=fnl
									if fg&2:
										t2_+=1
										if Lc<=16:h2[Lc]+=1
										else:g2s[xk]=gg2(xk,0)+1
										ne2+=M6;np2+=(2. if pa2==0 else 4.)+eim if nc==1 else(3.*nc if n1==0 else 3.*nc+(-1. if pa2==0 else 1.))+eim;pa2^=n1;nd2+=ndl;fn+=fnl
		if cL<tL:gm+=(tL-cL)
		cv=(3.*tot+(O_ if(tot&1)==0 else V_))if tot>0 else V_;ce4=ev6(hs,tot,gc,PO,TO,C6,C6E,C11);lm_=nem-ndm
		if sr:et+=nem;ed+=ndm;cnl=ev6(hs,tot,gc,PN,TO+3.,C6N,C6EN,C11N);snl+=npu-(cv-cnl)-dp*ndm+DNA*lm_
		bd=npu-(cv-ce4)-dp*ndm;spu+=bd;snd+=npu-(cv-ce4);sls+=bd+2.*nem+2.*lm_;snp+=npu;sL+=tL
		if cfg2:
			if cL2<tL:gm+=(tL-cL2)
			if not df2:sp2+=bd;sd2+=npu-(cv-ce4);sn2+=npu
			else:cv2=(3.*t2_+(O_ if(t2_&1)==0 else V_))if t2_>0 else V_;ce42=ev6(h2,t2_,g2s,PO,TO,C6,C6E,C11);sp2+=np2-(cv2-ce42)-dp*nd2;sd2+=np2-(cv2-ce42);sn2+=np2
	d_=N_(1,sL);r1=(fl+spu/d_,fl+snl/d_,fl+sls/d_,fl+snd/d_,fl+snp/d_);st_=(gm,zt,zh,en,et,ed,fn)
	return(r1,(fl+sp2/d_,V_,V_,fl+sd2/d_,fl+sn2/d_),st_)if cfg2 else(r1,E_,st_)
def verify_w20_b2_live(dmr_path,n_strata=24,draws_per_s=10,nodes_per_orb=24,hb=20261223,v21_cmp=True):
	dp_,ns_,nd_,np_=dmr_path,n_strata,draws_per_s,nodes_per_orb;import pt_pop as PP
	asm=verify_w20_dmr_asm(dp_);ck=(asm['dmr_sha256'],ns_,nd_,np_,hb,bool(v21_cmp))
	if not v21_cmp and(asm['dmr_sha256'],ns_,nd_,np_,hb,True)in _W20_LIVE_CACHE:ck=(asm['dmr_sha256'],ns_,nd_,np_,hb,True)
	if ck in _W20_LIVE_CACHE:
		r=A7(_W20_LIVE_CACHE[ck]);r['clat_415_bound_ok']=r['clat_415_u3']<=PP.W22_CLAT_415;r['clat_41_bound_ok']=r['clat_41_u3']<=PP.W22_CLAT_410;r['clat_39_bound_ok']=r['clat_39_u3']<=PP.W22_CLAT_39;r['ok']=bool(asm['ok']and r['grand_miss']==0 and r['live_drain_fn']==0 and r['clat_415_bound_ok']and r['clat_41_bound_ok']and r['clat_39_bound_ok']);return r
	WP=_dp2();at=_gat()
	def _p2v(v):
		ma=mb=0
		for k in A(3):
			wa=WP[k];pa=pb=0
			for i in A(6):
				if(wa>>i)&1:pa^=(v[i]&1);pb^=(v[6+i]&1)
			ma|=(pa<<k);mb|=(pb<<k)
		return ma|(mb<<3)
	Dd=M.load_data()[EL];Em,Dm,_,_,_,Gd=M._a(Dd);mg,lm=PP.w22_unit_eigs(Dd);R6=A(6);G21=PP._sy(Em);D21=g(PP._sy(m_)for m_ in Dm);pq_=PP._pq
	cr=n(F(1764*a(I.R_A_MAX)**2*Gd));crf=a(cr);c85=.85*crf;c69=.69*crf;lcr=log2(cr);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];st=[(39.,41.),(41.,41.5)]+[(41.5+s*(25./ns_),41.5+(s+1)*(25./ns_))for s in A(ns_)]
	ag=asm.__getitem__;AD_,BD_,UU,UL,ANL,BNL,UNL,DLO,DHI,DNA=(ag(k)for k in'a_dl3 b_dl3 u_up ul_up a_dl3_nols64 b_dl3_nols64 u_up_nols64 dr_lo dr_hi dr_nols64_add'.split());AD21,BD21=27.2423,28.5
	PO,PN,EI,TO,C6,C6N,C6E,C6EN,C11,C11N=(a(ag(k))for k in'pp3i_pkt pp3i_pkt_nols64 pp3i_emit t4_oh c6 c6_nols64 c6e c6e_nols64 c11e c11e_nols64'.split())
	cuts=PP.W21_PT16_CUTS;c21=PP.W21_G_CFGS;c22=PP.W22_G_CFGS_OPT;PS=1<<21;D0=1<<32;AF=a(1<<38);iq=P.isqrt;sp=P.sumprod;sq=sqrt;ce=ceil;fl_=floor;l2=log2;i9=O/9.;lpf=PP.w22_lp_feasible;icrf=O/crf;M3=_M3;mv6=lambda m_,v_:(sp(m_[0],v_),sp(m_[1],v_),sp(m_[2],v_),sp(m_[3],v_),sp(m_[4],v_),sp(m_[5],v_));Ms=(Em,)+g(Dm);gm=ldfn=z2t=z2h=en=et=ed=0;ps=[]
	for si,(plo,phi)in B9(st):
		Li=n(2.**plo)|1;hp=n(2.**phi)
		if(hp&1)==0:hp-=1
		Ms_=(hp-Li)//2+1;pa=.5*(plo+phi);ti=15
		for k,cut in B9(cuts):
			if pa<=cut:ti=k;break
		dw=[]
		for kd in A(nd_):
			_,pv,_,u,B_,h_,rng=KT(hb,si if si<2 else si+2,kd,Li,Ms_,Em);rt=KT._last_rt;plg=l2(pv)
			Z=[2.**(l2(Vb[12-k]/Vb[12])+.5*(l2(B_[k])-k*lcr))for k in A(1,12)];mq=[[(h_[i][j]<<32)//B_[j+1]if i>j else 0 for j in A(12)]for i in A(12)];mf=[[h_[i][j]/B_[j+1]if i>j else V for j in A(12)]for i in A(12)];bs2=[B_[k+1]/B_[k]for k in A(12)];EK=[j((1<<64)-1,(B_[k+1]<<64)//(B_[k]*cr))for k in A(12)];GW=[((B_[k]*cr<<38)+B_[k+1]-1)//B_[k+1]for k in A(12)];A9=[0]*12
			for k in A(11,-1,-1):bw=iq((B_[k]*cr+B_[k+1]-1)//B_[k+1])+1;A9[k]=bw+C((A9[q]+1)//2 for q in A(k+1,12))
			GX=[C(A9[q]for q in A(k+1,12))+1 for k in A(12)];Aq=[((v[0]+2*v[2]+2*v[3]+v[5])%3,(v[0]+2*v[1]+2*v[3]+v[4]+2*v[5])%3,(v[0]+2*v[1]+2*v[2]+v[3]+v[4]+v[5])%3,(v[6]+2*v[8]+2*v[9]+v[11])%3,(v[6]+2*v[7]+2*v[9]+v[10]+v[11])%3,(v[6]+2*v[7]+2*v[8]+v[9]+v[10]+v[11])%3)for v in u];Pv=[_p2v(v)for v in u];Aht=[[Aq[11-q][cc]for q in A(9)]for cc in A(6)];Pht=[Pv[11-q]for q in A(9)];s0,s1,s2,s3,s4,s5=Aq[0];a10,a11,a12,a13,a14,a15=Aq[1];a20,a21,a22,a23,a24,a25=Aq[2]
			def _mt(sa,sb,b1a,b1b):return g((1 if u0==0 and v0==0 else 0)|(2 if M3[u0+sa]==0 and M3[v0+sb]==0 else 0)|(4 if M3[u0+sa+sa]==0 and M3[v0+sb+sb]==0 else 0)for u_ in(0,1,2)for v_ in(0,1,2)for r1 in(0,1,2)for r0 in(0,1,2)for u0 in(M3[u_+r1*b1a+r0*sa],)for v0 in(M3[v_+r1*b1b+r0*sb],))
			T03=_mt(s0,s3,a10,a13);T14=_mt(s1,s4,a11,a14);T25=_mt(s2,s5,a12,a15);p20,p21,p22=Pv[0],Pv[1],Pv[2];atl=at[p20];u21,u20,u10=mq[2][1],mq[2][0],mq[1][0];f21,f20,f10=mf[2][1],mf[2][0],mf[1][0];b22,b21,b20=bs2[2],bs2[1],bs2[0];i22,i21,i20=O/b22,O/b21,O/b20;dp=DLO if plg<=53. else DHI;flr=Ko(pv,rt)if plg<=53. else E;fl=flr if(flr is not E and flr>=V)else V;isB=[O/sq(bs2[k])for k in A(12)];mr=[[mq[i][k]for i in A(11,k,-1)]for k in A(12)];mfr=[[mf[i][k]for i in A(11,k,-1)]for k in A(12)];u0a,u1a,u2a=u[0][:6],u[1][:6],u[2][:6];u0b,u1b,u2b=u[0][6:],u[1][6:],u[2][6:];M22=[];M11=[];M00=[];M21=[];M20=[];M10=[]
			for m_ in Ms:v2=mv6(m_,u2a);v1=mv6(m_,u1a);v0=mv6(m_,u0a);M22.append(1764*sp(u2a,v2));M11.append(1764*sp(u1a,v1));M00.append(1764*sp(u0a,v0));M21.append(3528*sp(u2a,v1));M20.append(3528*sp(u2a,v0));M10.append(3528*sp(u1a,v0))
			E22,E11,E00,E21,E20,E10=M22[0],M11[0],M00[0],M21[0],M20[0],M10[0];E2=2*E00;Ua=g(g(u[11-q][c]for q in A(9))for c in A(12));Rb3=sq(crf)+.5*sq(C(bs2[3:12]));o3=[];got=att=0;gs_=rng.gauss;rn_=rng.random
			mfr2,mfr1,mfr0=mfr[2][:9],mfr[1][:9],mfr[0][:9];mr2,mr1,mr0=mr[2][:9],mr[1][:9],mr[0][:9]
			while got<np_ and att<np_*40:
				att+=1;gv=(gs_(0,1),gs_(0,1),gs_(0,1),gs_(0,1),gs_(0,1),gs_(0,1),gs_(0,1),gs_(0,1),gs_(0,1));rad=Rb3*(rn_()**i9)/sq(sp(gv,gv));xh=[];rf=crf;ok=J
				for ik in A(9):
					k=11-ik;cf=-sp(mfr[k],xh)if ik else V;xk=F(cf+gv[ik]*rad*isB[k]);xh.append(xk);dk=xk-cf;rf-=dk*dk*bs2[k]
					if rf<=V:ok=y;break
				if not ok:continue
				got+=1;c2f=-sp(mfr2,xh);c10=-sp(mfr1,xh);c00=-sp(mfr0,xh);r2=sq(rf*i22);tL=0;bc={}
				for x2 in A(ce(c2f-r2),fl_(c2f+r2)+1):
					d2=x2-c2f;r2f=rf-d2*d2*b22
					if r2f<V:continue
					c1f=c10-f21*x2;r1=sq(r2f*i21)
					for x1 in A(ce(c1f-r1),fl_(c1f+r1)+1):
						d1=x1-c1f;r1f=r2f-d1*d1*b21
						if r1f<V:continue
						c0f=c00-f20*x2-f10*x1;r0=sq(r1f*i20);l0=ce(c0f-r0);h0=fl_(c0f+r0)
						if l0<=h0:tL+=(h0-l0+1);bc[(x2<<20)|(x1&0xFFFFF)]=(l0,h0)
				bva=[sp(xh,Ua[c])for c in R6];bvb=[sp(xh,Ua[6+c])for c in R6];ve=mv6(Em,bva);C2=-sp(mr2,xh);c1b=-sp(mr1,xh);c0b=-sp(mr0,xh);S2=C2>>32;c1_0=c1b-u21*S2;M1=c1_0>>32;c0_0=c0b-u20*S2-u10*M1;M0=c0_0>>32;pp2=0
				for q in A(9):
					if xh[q]&1:pp2^=Pht[q]
				re=ce(rf/crf*AF)+PS
				if re>(1<<38)-1:re=(1<<38)-1
				o3.append((tL,bc,bva,bvb,1764*sp(bva,ve),3528*sp(u2a,ve),3528*sp(u1a,ve),3528*sp(u0a,ve),[E],{},C2,S2,c1_0,M1,c0_0,M0,*(sp(Aht[q],xh)%3 for q in R6),pp2,re))
			z34=C(Z[3:11]);z41=(z34-Z[3])+Z[10];up22=AD_*Z[2]+BD_*Z[3]+UU*z34+UL*z41;up21=AD21*Z[2]+BD21*Z[3]+UU*z34+UL*z41;upnl=ANL*Z[2]+BNL*Z[3]+UNL*z34+UL*z41
			ctx=(M3,T03,T14,T25,a20,a21,a22,a23,a24,a25,p20,p21,p22,atl,u21,u20,u10,GX[0],GX[1],GX[2],EK[1],EK[2],GW[0],D0,iq,E22,E11,E00,E21,E20,E10,E2,c85,c69,PO,PN,EI,TO,C6,C6N,C6E,C6EN,C11,C11N,dp,DNA,fl);stc=(E00,E2,cr,crf,c85,c69,icrf,Dm,g(M00[1:]),M22,M21,M11,M20,M10,u2a,u1a,u0a,u2b,u1b,u0b,G21,D21,mg,lm,lpf,sp,sq,fl_,pq_,mv6)
			if not v21_cmp or c22[ti]==c21[ti]:a_,b_,s_=_r3(c22[ti],o3,J,E,ctx,stc);b_=a_
			elif c22[ti][0]==c21[ti][0]:a_,b_,s_=_r3(c22[ti],o3,J,c21[ti],ctx,stc)
			else:a_,_,s1_=_r3(c22[ti],o3,J,E,ctx,stc);b_,_,s2_=_r3(c21[ti],o3,y,E,ctx,stc);s_=g(x+w for x,w in A0(s1_,s2_))
			gm+=s_[0];z2t+=s_[1];z2h+=s_[2];en+=s_[3];et+=s_[4];ed+=s_[5];ldfn+=s_[6];dw.append((a_[0]+up22,a_[1]+upnl,a_[2]+up22,a_[3]+up22,a_[0]+up21,b_[0]+up22,b_[0]+up21,b_[3]+up21,b_[4]+up21))
		ps.append((plo,phi,dw))
	def _agg(pl,col):
		wt=wm=wv=V
		for plo,phi,dw in ps:
			a_=N(pl,plo);b_=j(66.5,phi)
			if b_<=a_:continue
			w=P.log(b_/a_);wt+=w;xs=[d[col]for d in dw];ms=C(xs)/nd_;vs=C((x-ms)**2 for x in xs)/(nd_-1)/nd_;wm+=w*ms;wv+=w*w*vs
		mu=wm/wt;se=sq(wv)/wt;return F(mu,5),F(se,5),F(mu+3.*se,5)
	m4,s4,u4=_agg(41.5,0);m1,s1,u1=_agg(41.,0);m3,s3,u3=_agg(39.,0);n4=_agg(41.5,1)[2];n1=_agg(41.,1)[2];n3=_agg(39.,1)[2];l4=_agg(41.5,2)[2];nd0=_agg(41.5,3)[2];nl_=_agg(41.5,4)[2];nt_=_agg(41.5,5)[2];da_=_agg(41.5,6)[2];mv,_,uv=_agg(41.5,7);p1=_agg(41.,8)[2];p3=_agg(39.,8)[2]
	c4=u4<=PP.W22_CLAT_415;c1=u1<=PP.W22_CLAT_410;c3=u3<=PP.W22_CLAT_39
	res=A7(ok=bool(asm['ok']and gm==0 and ldfn==0 and c4 and c1 and c3),asm=asm,n_lattices=(2+ns_)*nd_,nodes_per_orb=np_,grand_miss=gm,live_drain_fn=ldfn,emitted_tot=et,emitted_dummy_frac=F(ed/N(1,et),5),empty_nodes=en,z2_hi_frac=F(z2h/N(1,z2t),5),clat_415_mu=m4,clat_415_se=s4,clat_415_u3=u4,clat_415_bound=PP.W22_CLAT_415,clat_415_bound_ok=c4,clat_41_mu=m1,clat_41_se=s1,clat_41_u3=u1,clat_41_bound=PP.W22_CLAT_410,clat_41_bound_ok=c1,clat_39_mu=m3,clat_39_se=s3,clat_39_u3=u3,clat_39_bound=PP.W22_CLAT_39,clat_39_bound_ok=c3,clat_415_nols64_u3=n4,clat_41_nols64_u3=n1,clat_39_nols64_u3=n3,clat_415_nolse_u3=l4,clat_415_no_da_u3=nd0,clat_415_no_dl3_u3=nl_,clat_415_no_topt_u3=nt_,clat_415_da_only_u3=da_,clat_415_v21_mu=mv,clat_415_v21_u3=uv,clat_41_nopp3i_u3=p1,clat_39_nopp3i_u3=p3)
	_W20_LIVE_CACHE[ck]=A7(res);return res
