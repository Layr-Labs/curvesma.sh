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
		m=not rs(r'\b[xw]18\b',src);r=not rs(r'\badrp\b|\bgot\b',src,re.I);l=J
		for ln in src.splitlines():
			ln=ln.split('//',1)[0]
			for st in ln.split(';'):
				st=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',st).strip()
				if not st or st.startswith('.'):continue
				tk=st.split(E,1)
				if D(tk)>1 and rs(r'(?<![\\A-Za-z0-9_])[vqdszh][0-9]+\b',tk[1]):l=y
		lp=rf(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',src)
		return m,r,l,all(not(n(d)<=n(b)<=n(d)+7)for(d,b)in lp),D(lp)
	nx,na,ns,v,a7=_cf(tx);v=v and a7>=4
	mc={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',tx,rS)}
	sy=all(s in tx for s in'b15_c3_build_b0row_ls64 w15_e8_owner_drain w20_s2_upper_level_loop_pb_batch w20_polx_init_p2_ring w21_polx_t6_get_stub_ptr _w20_srt_leaf_198_asm _w20_srt_leaf_383_asm _w20_srt_leaf_472_asm'.split())
	wr=rf(r'W22_DL3_FAST\s+(\w+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)',tx);ts=set();r=0;wt=D(wr)>=14
	for nm,c2,c1,c0,cr,nb in wr:
		b2,b1,b0,br=32-n(c2),32-n(c1),32-n(c0),38-n(cr)
		if n(nb)!=b2+b1+b0+br or(br+1)+b0+b1+b2>32 or nm not in(f'w22_dl3_fast_{b2}{b1}{b0}_{br}','w22_dl3_fast_8k'):wt=y
		ts.add((b2,b1,b0,br))
		if n(nb)>r:r=n(nb)
	wt=wt and set(PP.W22_G_CFGS_OPT).issubset(ts);e5=(1<<r)if r>0 else 0;a8=(1<<(r+1))if r>0 else 0;a9=wt and r<=29 and(a8*1032<=I.A8)
	mu=rs(r'\.Lw20um:(.*?)\.Lw20us:',tx,rS);nu,lu=_cnt_insns(mu.group(1)if mu else'');uu=F((nu-1.+.09)*1.05,4);ul=F((nu-3.+.5)*1.05,4);e6=F((nu-1.+3.*N(1,lu)+.09)*1.05,4)
	e7,w=_cnt_insns(mc.get('W22_END',''));w=N(1,w);a2,_=_cnt_insns(mc.get('W22_LEAF',''));a2=N(0,a2-1)
	b3=rs(r'\.L_\\pb\\\(\)_mp:(.*?)\.L_\\pb\\\(\)_c001:',mc.get('W22_DL3_FAST',''),rS);a3,e8=_cnt_insns(b3.group(1)if b3 else'');a3=N(0,a3-1)
	ar=.955*(a3+.5+a2+e7)+.045*46.;lt=N(1,w+e8);ad=F(ar*1.05,4);e9=F((ar+3.*lt)*1.05,4);bd=31.5;f0=F(31.5+3.*w*1.05,4)
	b4=all('x22'not in mc.get(k,'')and'x30'not in mc.get(k,'')for k in('WE1','WE5'))
	b5=N(_cnt_insns(mc.get(k,''))[0]for k in('WE0','WK1','WK2','WK3'));f1,f2=_cnt_insns(mc.get('WTL0_A',''));f3,f4=_cnt_insns(mc.get('WTL0_B',''));a4=N(f1,f3);f5=a4+3*N(1,f2,f4);b6=2 if('WLT4_L'in mc and'WTL04_A'in mc)else 99
	def _t6(mn,nc):
		b_=mc.get(mn,'')
		if not b_:return 99,99
		ne=D(rf(r'\bWE0\b',b_));nl=D(rf(r'\bLD64_[02]\b',b_));nt,_=_cnt_insns(b_);d_=nt-ne;return(d_ if ne==nc else 99),(d_+3*nl if ne==nc else 99)
	c6,f6=_t6('W21_T6_DAG_BODY',6);b7,b8=_t6('W21_T6_END_BODY',6);a0,a5=_t6('W21_T11_END_BODY',11);b9,_=_t6('W21_T3_END_BODY',3);t6=bool(c6==4 and b7==2 and a0==4 and b9==1)
	c3=rs(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',tx,rS);u=c3.group(1)if c3 else'';dr=bool(u and'.rept 256'in u and('LD64_0'in u or'ld64b'in u)and'staddb'in u);f7,c4,f8=1.254,1.257,.375
	a6=lambda f:(p.parent/f).read_text(encoding='ascii');l,cs_,ss_=a6('kernels_pt.s'),a6('kernels_w11_cof_b15.s'),a6('kernels_w11_s4.s')
	px,pa,f9,g0,_=_cf(l);cx,g1,g2,g3,_=_cf(cs_);sx,sa,g4,g5,_=_cf(ss_)
	pm={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',l,rS)};c5,g6=_cnt_insns(pm.get('W21_T8F',''));c7,g7=_cnt_insns(pm.get('W21_T8R',''));c8=N(c5,c7)/8.+.07;c9=F(c8*1.05,4);d0=F((c8+3.*N(2,g6,g7)/8.+3./64.)*1.05,4)
	t8=bool('w21_b15_build_batch_fwd_ls64'in l and'w21_b15_build_batch_rev_ls64'in l and c5==11 and c7==11 and c9<=PP.W21_B15_BLD and d0<=PP.W21_B15_BLD_NOLS64)
	x=rs(r'\.Lpf_b64:(.*?)\.Lpf_b8:',l,rS);a1,_=_cnt_insns(x.group(1)if x else'');d1=D(rf(r'\bST64_0\b',x.group(1)if x else''));d2=rs(r'\.Lcq_loop:(.*?)\.Lcq_skip:',l,rS);d3=d2.group(1)if d2 else'';d4,_=_cnt_insns(d3)
	d5=bool('w21_pt_build_rem3_fill_ls64_asm'in l and'w21_pt_build_cost_q38_batch_asm'in l and a1==18 and d1==8 and 14<=d4<=22 and not rs(r'\b[us]div\b|\bfsqrt\b',d3)and'_w20_norm_f_full_asm'in l and'_w20_norm_g_full_asm'in l)
	d6=all(s in cs_ for s in'_w20_b15_unfold_snap_ls64_asm _w20_b15_unfold_z12_1span_line_asm _w20_b15_unfold_z12_2span_line_asm _w20_b15_unfold_z3_all1_line_asm _w20_b15_unfold_z3_r0_2s_line_asm _w20_b15_unfold_z3_r2_2s_line_asm w20_scanzero_b1run_batch w20_scanzero_case_off'.split())
	d7=all(s in ss_ for s in'w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr'.split())
	d8=rs(r'_w22_crt14_priv2x30_u384_ls64_asm:(.*?)\.Lw22c_ret:',l,rS);cb=d8.group(1)if d8 else'';d9=rs(r'\.Lw22c_p:(.*?)b\.ne \.Lw22c_p',cb,rS);e0=rs(r'\.Lw22c_w:(.*?)\.Lw22c_p:',cb,rS);e1=rs(r'b\.ne \.Lw22c_p(.*?)b\.ne \.Lw22c_w',cb,rS)
	g8,g9=_cnt_insns((d9.group(1)+'b.ne .Lw22c_p')if d9 else'');h0,h1=_cnt_insns(e0.group(1)if e0 else'');h2,h3=_cnt_insns((e1.group(1)+'b.ne .Lw22c_w')if e1 else'');co=h0+14*g8+h2;cl=h1+14*g9+h3;e2=F(co*1.05,2);e3=F((co+3*cl)*1.05,2)
	e4=bool(cb and cl==58 and 600<=co<=700 and e2<=PP.W22_G14_CRT and e3<=PP.W22_G14_CRT_NOLS64)
	h4=bool(px and pa and f9 and g0 and cx and g1 and g2 and g3 and sx and sa and g4 and g5 and t8 and d5 and d6 and d7 and e4)
	ok=bool(nx and na and ns and v and sy and a9 and b4 and dr and t6 and h4 and a4==3 and b5==4 and b6==2 and ad<=24.5 and uu<=21.2)
	return A7(ok=ok,dmr_sha256=sh[:16],no_x18=nx,no_adrp=na,no_simd=ns,no_ls64_overlap=v,ls64_ops_checked=a7,syms_ok=sy,wt_ok=wt,we1_ok=b4,cells_ok=a9,max_nb=r,max_cells_mir=e5,max_cells_unmir=a8,dr_ok=dr,t6_ok=t6,t8_ok=t8,pt_rem3_ok=d5,b15u_ok=d6,s4_20_ok=d7,crt14_ok=e4,crt14_ops=co,crt14_ls64=cl,crt14_billed=e2,crt14_nols64=e3,t8_ls64=c9,t8_nols64=d0,a_dl3=ad,a_dl3_nols64=e9,b_dl3=bd,b_dl3_nols64=f0,u_up=uu,u_up_nols64=e6,ul_up=ul,pp3i_emit=b5,pp3i_pkt=a4,pp3i_pkt_nols64=f5,t4_oh=b6,c6=c6,c6_nols64=f6,c6e=b7,c6e_nols64=b8,c11e=a0,c11e_nols64=a5,c3e=b9,dr_lo=f7,dr_hi=c4,dr_nols64_add=f8,rem3_b64_ops=a1,cost_q38_ops=d4)
def _eval_w21_t6t7(hs,tot,gc,po=3.,to=2.,c6=4.,c6e=2.,c11e=4.):
	if not tot:return V
	ng=l=0
	for v in gc.values():
		q,r2=divmod(v,3);ng+=q
		if r2==2:ng+=1
		elif r2==1:l+=1
	rm=AO(hs);pr=V;nt=0;th=C(rm[1:17])
	if ng==0 and l==0:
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
	u=C(rm[1:17]);l6=C(rm[1:7])
	if u==0 and ng==0 and l==0:return(pr-(c6-c6e))if nt>0 else V
	bs=1e18;oh=po+2.
	for e4 in A(2 if l6>=4 else 1):
		ne,r=divmod(u-4*e4,3);s1=l
		if r==2:ne+=1
		elif r==1:s1+=1
		m,sr=divmod(s1,2);n3=ne+ng
		if e4:op=(pr+to)if(n3+m+sr==0)else(pr+po*n3+oh*m+po*sr+to)
		else:bc=pr+po*n3+oh*m;op=(bc+po-2.)if sr else(bc-2.)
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
_AL6=g(g(r for r in A(6)if(a>>r)&1)for a in A(64))
def _cd0(qa0,ba0,qae,x2,x1,x0l,Lc,al,M6,bva,bvb,Dc,st,sk=E):
	u,E2,cr,a6,m,v,l,Dm,r,M22,M21,M11,M20,M10,u2a,u1a,u0a,x,a0,a1,a2,D21,mg,lm,a3,sp,sq,w,a4,a5=st
	if sk is E and qa0>m and qae>m:
		jm=-ba0//E2
		if qa0+jm*(ba0+jm*u)>m and qa0+(jm+1)*(ba0+(jm+1)*u)>m:return M6,0
	nd=fn=0;ak=E;R_=A;R6=R_(6);ar=_AL6[al]
	if sk is not E:js=((0,sk[0]),(sk[1],Lc))
	elif Lc>8 and(di:=ba0*ba0-4*u*(qa0-v))>0:sd=sq(di);jl=N(0,j(Lc,w((-ba0-sd)/E2)+2));jh=N(jl,j(Lc,w((-ba0+sd)/E2)-1));js=((0,jl),(jh,Lc))
	else:js=((0,Lc),)
	for lo_,hi_ in js:
		if hi_<=lo_:continue
		for r_ in ar:
			k0=lo_+((r_-lo_)%6)
			for k_ in R_(k0,hi_,6):
				qa=qa0+k_*(ba0+k_*u)
				if qa>m:nd+=1
				elif qa>v:
					if ak is E:
						dd=Dc[0]
						if dd is E:mv=[a5(m_,bva)for m_ in Dm];dd=g((1764*sp(bva,mv[k]),3528*sp(u2a,mv[k]),3528*sp(u1a,mv[k]),M22[k+1],M21[k+1],M11[k+1],3528*sp(u0a,mv[k]),M20[k+1],M10[k+1])for k in R6);Dc[0]=dd
						ak=[t[0]+x2*(t[1]+x2*t[3])+x1*(t[2]+x2*t[4]+x1*t[5])for t in dd];bk=[t[6]+x2*t[7]+x1*t[8]for t in dd]
					x0=x0l+k_;q0=ak[0]+x0*(bk[0]+x0*r[0]);q1=ak[1]+x0*(bk[1]+x0*r[1]);q2=ak[2]+x0*(bk[2]+x0*r[2]);q3=ak[3]+x0*(bk[3]+x0*r[3]);q4=ak[4]+x0*(bk[4]+x0*r[4]);q5=ak[5]+x0*(bk[5]+x0*r[5])
					if(q0<0 or q1<0 or q2<0 or q3<0 or q4<0 or q5<0)and not a3((q0*l,q1*l,q2*l,q3*l,q4*l,q5*l),O-qa*l,mg,lm):
						nd+=1;pb=a4([bvb[c]+x2*x[c]+x1*a0[c]+x0*a1[c]for c in R6]);qb=1000*sp(pb,a2)
						if qa+qb<=cr and qb<=m and all(qv+1000*sp(pb,D21[k])>=0 for k,qv in B9((q0,q1,q2,q3,q4,q5))):fn+=1
	return nd,fn
def _r3(cfg,orbs,sr,cfg2,ctx,st):
	M3,k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,l1,l2,l3,b6,l4,l5,g0,b7,f9,e1,e2,gw,D0,iq,l6,l7,g1,l8,l9,m3,E2,g2,g3,PO,PN,EI,TO,C6,m4,g4,g5,g6,g7,dp,m5,fl=ctx
	R_,E_,V_,O_,N_=A,E,V,O,N;B2,B1,B0,BR=cfg;s2,s1,s0=32-B2,32-B1,32-B0;m2,m1,m0=(1<<B2)-1,(1<<B1)-1,(1<<B0)-1;sl=37-BR;g8=g9=h1=h3=h4=h5=h6=h7=V_;sL=gm=zt=zh=en=et=ed=fn=0;m6=EI+dp;d4=_cd0;d5=_eval_w21_t6t7
	if cfg2:_,d6,d7,m7=cfg2;d8,d9=32-d6,32-d7;m8,m9=(1<<d6)-1,(1<<d7)-1;e0=37-m7;a6=(B1==d6);e3=(B0==d7)
	else:e0=0;a6=e3=J
	for tL,bc,e4,e5,eb,n0,n2,n3,Dc,dc,C2,S2,h8,M1,h9,M0,p0,p1,p2,p3,p4,p5,n4,re in orbs:
		if sr:
			if tL==0:en+=1
			zt+=1
			if re>=(1<<37):zh+=1
		r3=((re>>sl)+1)<<sl
		if r3<re:r3=re
		f2=((C2-(S2<<32))>>s2)&m2;f1=((h8-(M1<<32))>>s1)&m1;f0=((h9-(M0<<32))>>s0)&m0;i0,i1=f2<<s2,((f2+1)<<s2)-1;i2,i3=f1<<s1,((f1+1)<<s1)-1;i4,i5=f0<<s0,((f0+1)<<s0)-1
		if cfg2:
			w=((re>>e0)+1)<<e0
			if w<re:w=re
			e6=r3 if r3>=w else w
			if a6:c6,c7=i2,i3
			else:i6=((h8-(M1<<32))>>d8)&m8;c6,c7=i6<<d8,((i6+1)<<d8)-1
			if e3:c8,c9=i4,i5
			else:i7=((h9-(M0<<32))>>d9)&m9;c8,c9=i7<<d9,((i7+1)<<d9)-1
			e7=a7=e8=n5=i8=0;h2=[0]*17;e9={};b8=V_;n6=e9.get
		else:e6,w=r3,0
		cL=x=f3=b9=a8=0;hs=[0]*17;gc={};a9=V_;bg=bc.get;gg=gc.get;dg=dc.get
		for i9 in(-1,1):
			n7=0 if i9<0 else 1
			for t2 in R_(121):
				m=n7+i9*t2;v2=m<<32;d2=(i0-v2)if v2<i0 else((v2-i1)if v2>i1 else 0);c2=0 if d2<=f9 else((((d2-f9)>>13)**2)*e2)>>64
				if c2>e6:break
				r2=r3-c2;f4=w-c2;j0=e6-c2;a0=i2-b6*m;c0=i3-b6*m;r=a0 if a6 else c6-b6*m;b0=c0 if a6 else c7-b6*m;n8=(r if r<a0 else a0)>>32;x2=S2+m;a1=x2%3;n9=(m%3)*9
				o0=(M3[p0+a1*k3]*3+M3[p3+a1*k6])*9;o3=(M3[p1+a1*k4]*3+M3[p4+a1*k7])*9;o4=(M3[p2+a1*k5]*3+M3[p5+a1*k8])*9
				o5=n4^(l2 if(x2&1)else 0);o6=-l4*m;o7=eb+x2*(n0+x2*l6);j1=n2+x2*l8;j2=n3+x2*l9
				for c3 in(-1,1):
					o8=0 if c3<0 else 1
					for t1 in R_(121):
						c4=n8+o8+c3*t1;v1=c4<<32;d1=(a0-v1)if v1<a0 else((v1-c0)if v1>c0 else 0);c1=0 if d1<=b7 else((((d1-b7)>>13)**2)*e1)>>64
						if a6:b1=c1
						else:j3=(r-v1)if v1<r else((v1-b0)if v1>b0 else 0);b1=0 if j3<=b7 else((((j3-b7)>>13)**2)*e1)>>64
						if c1>j0 and b1>j0:
							if(c3<0 and v1<a0 and v1<r)or(c3>0 and v1>c0 and v1>b0):break
							continue
						x1=M1+c4;cs=o6-l5*c4;o1=o2=False
						if c1<=r2:rd=iq(((((r2-c1)*gw)>>64)+1)<<52)+1;l0=(i4+cs-g0-rd+D0-1)>>32;h0=(i5+cs+g0+rd)>>32;o1=l0<=h0
						if cfg2 and b1<=f4:
							if e3 and b1==c1 and f4==r2:b2,b3,o2=l0,h0,o1
							else:j4=iq(((((f4-b1)*gw)>>64)+1)<<52)+1;b2=(c8+cs-g0-j4+D0-1)>>32;b3=(c9+cs+g0+j4)>>32;o2=b2<=b3
						if not(o1 or o2):continue
						b4=bg((x2<<20)|(x1&0xFFFFF));f5=(x1%3)*3;o9=o5^(l1 if(x1&1)else 0);p6=o7+x1*(j1+x1*l7);d0=j2+x1*m3;ka=o0+f5;kb=o3+f5;kc=o4+f5
						p7=((1,l0,h0),(2,b2,b3))if(o1 and o2 and(l0!=b2 or h0!=b3))else(((3,l0,h0),)if(o1 and o2)else(((1,l0,h0),)if o1 else((2,b2,b3),)))
						u=E_
						for fg,a2,f6 in p7:
							l=M0+a2;f7=M0+f6;Lc=f7-l+1
							if b4 is not E_:
								ao=l if l>b4[0]else b4[0];bo=f7 if f7<b4[1]else b4[1]
								if ao<=bo:
									dL=bo-ao+1
									if fg&1:cL+=dL
									if fg&2:e7+=dL
							f8=l%3;al,p8,j5=l3[((k0[ka+f8]|k1[kb+f8]|k2[kc+f8])<<6)|(o9^(k9 if(l&1)else 0))]
							M6=j5[Lc]if Lc<=16 else(Lc//6)*p8+j5[Lc%6]
							if M6:
								a3=p6+l*(d0+l*g1);a4=d0+l*E2;b5=a3+(Lc-1)*(a4+(Lc-1)*g1);v=a5=0
								if a3>g3 or b5>g3:
									if a3>g2 and b5>g2 and(a4>=0 or a4+(Lc-1)*E2<=0):v=M6
									elif fg==3:v,a5=d4(a3,a4,b5,x2,x1,l,Lc,al,M6,e4,e5,Dc,st)
									elif fg==2 and u is not E_ and a2<=u[0]and u[1]<=f6:p9,q0=d4(a3,a4,b5,x2,x1,l,Lc,al,M6,e4,e5,Dc,st,(u[0]-a2,u[1]-a2+1));v,a5=u[2]+p9,u[3]+q0
									else:
										dk=(x2,x1,l,Lc);rv=dg(dk)
										if rv is E_:rv=d4(a3,a4,b5,x2,x1,l,Lc,al,M6,e4,e5,Dc,st);dc[dk]=rv
										v,a5=rv
								if fg==1:u=(a2,f6,v,a5)
								c5=m6*M6;xk=0 if Lc<=16 else(((n9+(c4%3)*3+(a2%3))<<10)|(Lc if Lc<1023 else 1023))
								if M6<=16:nc,n1=1,1
								else:nc=(M6+15)>>4;n1=nc&1
								if fg&1:
									x+=1
									if Lc<=16:hs[Lc]+=1
									else:gc[xk]=gg(xk,0)+1
									b9+=M6;a9+=(2. if f3==0 else 4.)+c5 if nc==1 else(3.*nc if n1==0 else 3.*nc+(-1. if f3==0 else 1.))+c5;f3^=n1;a8+=v;fn+=a5
								if fg&2:
									a7+=1
									if Lc<=16:h2[Lc]+=1
									else:e9[xk]=n6(xk,0)+1
									n5+=M6;b8+=(2. if e8==0 else 4.)+c5 if nc==1 else(3.*nc if n1==0 else 3.*nc+(-1. if e8==0 else 1.))+c5;e8^=n1;i8+=v;fn+=a5
		if cL<tL:gm+=(tL-cL)
		cv=(3.*x+(O_ if(x&1)==0 else V_))if x>0 else V_;j6=d5(hs,x,gc,PO,TO,C6,g4,g6);j7=b9-a8
		if sr:et+=b9;ed+=a8;q1=d5(hs,x,gc,PN,TO+3.,m4,g5,g7);g9+=a9-(cv-q1)-dp*a8+m5*j7
		bd=a9-(cv-j6)-dp*a8;g8+=bd;h3+=a9-(cv-j6);h1+=bd+2.*b9+2.*j7;h4+=a9;sL+=tL
		if cfg2:
			if e7<tL:gm+=(tL-e7)
			j8=(3.*a7+(O_ if(a7&1)==0 else V_))if a7>0 else V_;d3=d5(h2,a7,e9,PO,TO,C6,g4,g6);h5+=b8-(j8-d3)-dp*i8;h6+=b8-(j8-d3);h7+=b8
	d_=N_(1,sL);r1=(fl+g8/d_,fl+g9/d_,fl+h1/d_,fl+h3/d_,fl+h4/d_);j9=(gm,zt,zh,en,et,ed,fn)
	return(r1,(fl+h5/d_,V_,V_,fl+h6/d_,fl+h7/d_),j9)if cfg2 else(r1,E_,j9)
def _cb(r,PP,ao):
	for k,b in(('clat_415',PP.W22_CLAT_415),('clat_41',PP.W22_CLAT_410),('clat_39',PP.W22_CLAT_39),('clat_415_6625',PP.W24_CLAT_415),('clat_41_6625',PP.W24_CLAT_410),('clat_39_6625',PP.W24_CLAT_39)):r[k+'_bound']=b;r[k+'_bound_ok']=r[k+'_u3']<=b
	r['ok']=bool(ao and r['grand_miss']==0 and r['live_drain_fn']==0 and all(r[k+'_bound_ok']for k in('clat_415','clat_41','clat_39','clat_415_6625','clat_41_6625','clat_39_6625')));return r
def verify_w20_b2_live(dmr_path,n_strata=24,draws_per_s=10,nodes_per_orb=24,hb=20261223,need_v21=J):
	h1,a2,nd_,a6=dmr_path,n_strata,draws_per_s,nodes_per_orb;import pt_pop as PP
	a3=verify_w20_dmr_asm(h1);ck=(a3['dmr_sha256'],a2,nd_,a6,hb,bool(need_v21));d8=(a3['dmr_sha256'],a2,nd_,a6,hb,J)
	if d8 in _W20_LIVE_CACHE or ck in _W20_LIVE_CACHE:return _cb(A7(_W20_LIVE_CACHE.get(d8,_W20_LIVE_CACHE.get(ck))),PP,a3['ok'])
	WP=_dp2();at=_gat()
	def _p2v(v):
		ma=mb=0
		for k in A(3):
			wa=WP[k];pa=pb=0
			for i in A(6):
				if(wa>>i)&1:pa^=(v[i]&1);pb^=(v[6+i]&1)
			ma|=(pa<<k);mb|=(pb<<k)
		return ma|(mb<<3)
	Dd=M.load_data()[EL];Em,Dm,_,_,_,Gd=M._a(Dd);mg,lm=PP.w22_unit_eigs(Dd);R6=A(6);h2=PP._sy(Em);h3=g(PP._sy(m_)for m_ in Dm);h4=PP._pq
	cr=n(F(1764*a(I.R_A_MAX)**2*Gd));m=a(cr);d9=.85*m;e0=.69*m;h5=log2(cr);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];st=[(39.,41.),(41.,41.5)]+[(41.5+s*(25./a2),41.5+(s+1)*(25./a2))for s in A(a2)]
	ag=a3.__getitem__;h6,h7,UU,UL,h8,h9,i0,i1,i2,i3=(ag(k)for k in'a_dl3 b_dl3 u_up ul_up a_dl3_nols64 b_dl3_nols64 u_up_nols64 dr_lo dr_hi dr_nols64_add'.split());e1,e2=27.2423,28.5
	PO,PN,EI,TO,C6,i4,i5,e3,i6,e4=(a(ag(k))for k in'pp3i_pkt pp3i_pkt_nols64 pp3i_emit t4_oh c6 c6_nols64 c6e c6e_nols64 c11e c11e_nols64'.split())
	e5=PP.W21_PT16_CUTS;b1=PP.W21_G_CFGS;a7=PP.W22_G_CFGS_OPT;PS=1<<21;D0=1<<32;AF=a(1<<38);iq=P.isqrt;sp=P.sumprod;sq=sqrt;ce=ceil;b2=floor;l2=log2;i9=O/9.;i7=PP.w22_lp_feasible;e6=O/m;M3=_M3;a8=lambda m_,v_:(sp(m_[0],v_),sp(m_[1],v_),sp(m_[2],v_),sp(m_[3],v_),sp(m_[4],v_),sp(m_[5],v_));Ms=(Em,)+g(Dm);gm=a9=e7=e8=en=et=ed=0;ps=[]
	for si,(plo,phi)in B9(st):
		Li=n(2.**plo)|1;hp=n(2.**phi)
		if(hp&1)==0:hp-=1
		i8=(hp-Li)//2+1;pa=.5*(plo+phi);ti=15
		for k,j0 in B9(e5):
			if pa<=j0:ti=k;break
		dw=[]
		for kd in A(nd_):
			_,pv,_,u,B_,h_,e9=KT(hb,si if si<2 else si+2,kd,Li,i8,Em);rt=KT._last_rt;f0=l2(pv)
			Z=[2.**(l2(Vb[12-k]/Vb[12])+.5*(l2(B_[k])-k*h5))for k in A(1,12)];mq=[[(h_[i][j]<<32)//B_[j+1]if i>j else 0 for j in A(12)]for i in A(12)];mf=[[h_[i][j]/B_[j+1]if i>j else V for j in A(12)]for i in A(12)];a4=[B_[k+1]/B_[k]for k in A(12)];EK=[j((1<<64)-1,(B_[k+1]<<64)//(B_[k]*cr))for k in A(12)];GW=[((B_[k]*cr<<38)+B_[k+1]-1)//B_[k+1]for k in A(12)];A9=[0]*12
			for k in A(11,-1,-1):bw=iq((B_[k]*cr+B_[k+1]-1)//B_[k+1])+1;A9[k]=bw+C((A9[q]+1)//2 for q in A(k+1,12))
			GX=[C(A9[q]for q in A(k+1,12))+1 for k in A(12)];Aq=[((v[0]+2*v[2]+2*v[3]+v[5])%3,(v[0]+2*v[1]+2*v[3]+v[4]+2*v[5])%3,(v[0]+2*v[1]+2*v[2]+v[3]+v[4]+v[5])%3,(v[6]+2*v[8]+2*v[9]+v[11])%3,(v[6]+2*v[7]+2*v[9]+v[10]+v[11])%3,(v[6]+2*v[7]+2*v[8]+v[9]+v[10]+v[11])%3)for v in u];Pv=[_p2v(v)for v in u];Aht=[[Aq[11-q][cc]for q in A(9)]for cc in A(6)];j1=[Pv[11-q]for q in A(9)];s0,s1,s2,s3,s4,s5=Aq[0];j2,j3,j4,j5,j6,j7=Aq[1];j8,j9,k0,k1,k2,k3=Aq[2]
			def _mt(sa,sb,b1a,b1b):return g((1 if u0==0 and v0==0 else 0)|(2 if M3[u0+sa]==0 and M3[v0+sb]==0 else 0)|(4 if M3[u0+sa+sa]==0 and M3[v0+sb+sb]==0 else 0)for u_ in(0,1,2)for v_ in(0,1,2)for r1 in(0,1,2)for r0 in(0,1,2)for u0 in(M3[u_+r1*b1a+r0*sa],)for v0 in(M3[v_+r1*b1b+r0*sb],))
			k4=_mt(s0,s3,j2,j5);k5=_mt(s1,s4,j3,j6);k6=_mt(s2,s5,j4,j7);f1,k7,k8=Pv[0],Pv[1],Pv[2];k9=at[f1];f2,f3,f4=mq[2][1],mq[2][0],mq[1][0];l1,l3,l5=mf[2][1],mf[2][0],mf[1][0];f5,f6,l6=a4[2],a4[1],a4[0];l7,l8,l9=O/f5,O/f6,O/l6;dp=i1 if f0<=53. else i2;c0=Ko(pv,rt)if f0<=53. else E;fl=c0 if(c0 is not E and c0>=V)else V;m0=[O/sq(a4[k])for k in A(12)];mr=[[mq[i][k]for i in A(11,k,-1)]for k in A(12)];b3=[[mf[i][k]for i in A(11,k,-1)]for k in A(12)];b4,b0,a5=u[0][:6],u[1][:6],u[2][:6];m2,m5,m6=u[0][6:],u[1][6:],u[2][6:];c2=[];c5=[];c6=[];c7=[];c8=[];c9=[]
			for m_ in Ms:v2=a8(m_,a5);v1=a8(m_,b0);v0=a8(m_,b4);c2.append(1764*sp(a5,v2));c5.append(1764*sp(b0,v1));c6.append(1764*sp(b4,v0));c7.append(3528*sp(a5,v1));c8.append(3528*sp(a5,v0));c9.append(3528*sp(b0,v0))
			m7,m8,d0,m9,n0,n2=c2[0],c5[0],c6[0],c7[0],c8[0],c9[0];E2=2*d0;Ua=g(g(u[11-q][c]for q in A(9))for c in A(12));n5=sq(m)+.5*sq(C(a4[3:12]));o3=[];f7=f8=0;l=e9.gauss;n6=e9.random
			while f7<a6 and f8<a6*40:
				f8+=1;gv=(l(0,1),l(0,1),l(0,1),l(0,1),l(0,1),l(0,1),l(0,1),l(0,1),l(0,1));n7=n5*(n6()**i9)/sq(sp(gv,gv));xh=[];rf=m;ok=J
				for ik in A(9):
					k=11-ik;cf=-sp(b3[k],xh)if ik else V;xk=F(cf+gv[ik]*n7*m0[k]);xh.append(xk);dk=xk-cf;rf-=dk*dk*a4[k]
					if rf<=V:ok=y;break
				if not ok:continue
				f7+=1;d3=-sp(b3[2][:9],xh);n8=-sp(b3[1][:9],xh);n9=-sp(b3[0][:9],xh);r2=sq(rf*l7);tL=0;bc={}
				for x2 in A(ce(d3-r2),b2(d3+r2)+1):
					d2=x2-d3;d4=rf-d2*d2*f5
					if d4<V:continue
					d5=n8-l1*x2;r1=sq(d4*l8)
					for x1 in A(ce(d5-r1),b2(d5+r1)+1):
						d1=x1-d5;f9=d4-d1*d1*f6
						if f9<V:continue
						g0=n9-l3*x2-l5*x1;r0=sq(f9*l9);l0=ce(g0-r0);h0=b2(g0+r0)
						if l0<=h0:tL+=(h0-l0+1);bc[(x2<<20)|(x1&0xFFFFF)]=(l0,h0)
				d6=[sp(xh,Ua[c])for c in R6];o0=[sp(xh,Ua[6+c])for c in R6];ve=a8(Em,d6);C2=-sp(mr[2][:9],xh);o1=-sp(mr[1][:9],xh);o2=-sp(mr[0][:9],xh);S2=C2>>32;b8=o1-f2*S2;M1=b8>>32;b9=o2-f3*S2-f4*M1;M0=b9>>32;g1=0
				for q in A(9):
					if xh[q]&1:g1^=j1[q]
				re=ce(rf/m*AF)+PS
				if re>(1<<38)-1:re=(1<<38)-1
				o3.append((tL,bc,d6,o0,1764*sp(d6,ve),3528*sp(a5,ve),3528*sp(b0,ve),3528*sp(b4,ve),[E],{},C2,S2,b8,M1,b9,M0,*(sp(Aht[q],xh)%3 for q in R6),g1,re))
			b5=C(Z[3:11]);d7=(b5-Z[3])+Z[10];a0=h6*Z[2]+h7*Z[3]+UU*b5+UL*d7;a1=e1*Z[2]+e2*Z[3]+UU*b5+UL*d7;g2=h8*Z[2]+h9*Z[3]+i0*b5+UL*d7
			b6=(M3,k4,k5,k6,j8,j9,k0,k1,k2,k3,f1,k7,k8,k9,f2,f3,f4,GX[0],GX[1],GX[2],EK[1],EK[2],GW[0],D0,iq,m7,m8,d0,m9,n0,n2,E2,d9,e0,PO,PN,EI,TO,C6,i4,i5,e3,i6,e4,dp,i3,fl);b7=(d0,E2,cr,m,d9,e0,e6,Dm,g(c6[1:]),c2,c7,c5,c8,c9,a5,b0,b4,m6,m5,m2,h2,h3,mg,lm,i7,sp,sq,b2,h4,a8)
			if not need_v21 or a7[ti]==b1[ti]:a_,b_,s_=_r3(a7[ti],o3,J,E,b6,b7);b_=a_
			elif a7[ti][0]==b1[ti][0]:a_,b_,s_=_r3(a7[ti],o3,J,b1[ti],b6,b7)
			else:a_,_,o4=_r3(a7[ti],o3,J,E,b6,b7);b_,_,o5=_r3(b1[ti],o3,y,E,b6,b7);s_=g(x+w for x,w in A0(o4,o5))
			gm+=s_[0];e7+=s_[1];e8+=s_[2];en+=s_[3];et+=s_[4];ed+=s_[5];a9+=s_[6];dw.append((a_[0]+a0,a_[1]+g2,a_[2]+a0,a_[3]+a0,a_[0]+a1,b_[0]+a0,b_[0]+a1,b_[3]+a1,b_[4]+a1))
		ps.append((plo,phi,dw))
	def _agg(pl,col,uhi=66.5):
		wt=wm=wv=V
		for l,m,dw in ps:
			a_=N(pl,l);b_=j(uhi,m)
			if b_<=a_:continue
			w=P.log(b_/a_);wt+=w;xs=[d[col]for d in dw];ms=C(xs)/nd_;vs=C((x-ms)**2 for x in xs)/(nd_-1)/nd_;wm+=w*ms;wv+=w*w*vs
		mu=wm/wt;se=sq(wv)/wt;return F(mu,5),F(se,5),F(mu+3.*se,5)
	m4,s4,u4=_agg(41.5,0);m1,s1,u1=_agg(41.,0);m3,s3,u3=_agg(39.,0);n4=_agg(41.5,1)[2];n1=_agg(41.,1)[2];n3=_agg(39.,1)[2];l4=_agg(41.5,2)[2];o6=_agg(41.5,3)[2];o7=_agg(41.5,4)[2];o8=_agg(41.5,5)[2];o9=_agg(41.5,6)[2];mv,_,uv=_agg(41.5,7);p1=_agg(41.,8)[2];p3=_agg(39.,8)[2]
	p0,p2,g3=_agg(41.5,0,66.25);p4,p5,g4=_agg(41.,0,66.25);p6,p7,g5=_agg(39.,0,66.25);p8=_agg(41.5,1,66.25)[2];p9=_agg(41.,1,66.25)[2];q0=_agg(39.,1,66.25)[2];q1=_agg(41.5,2,66.25)[2]
	g9=_cb(A7(asm=a3,n_lattices=(2+a2)*nd_,nodes_per_orb=a6,grand_miss=gm,live_drain_fn=a9,emitted_tot=et,emitted_dummy_frac=F(ed/N(1,et),5),empty_nodes=en,z2_hi_frac=F(e8/N(1,e7),5),clat_415_mu=m4,clat_415_se=s4,clat_415_u3=u4,clat_41_mu=m1,clat_41_se=s1,clat_41_u3=u1,clat_39_mu=m3,clat_39_se=s3,clat_39_u3=u3,clat_415_nols64_u3=n4,clat_41_nols64_u3=n1,clat_39_nols64_u3=n3,clat_415_nolse_u3=l4,clat_415_no_da_u3=o6,clat_415_no_dl3_u3=o7,clat_415_no_topt_u3=o8,clat_415_da_only_u3=o9,clat_415_v21_mu=mv,clat_415_v21_u3=uv,clat_41_nopp3i_u3=p1,clat_39_nopp3i_u3=p3,clat_415_6625_mu=p0,clat_415_6625_se=p2,clat_415_6625_u3=g3,clat_41_6625_mu=p4,clat_41_6625_se=p5,clat_41_6625_u3=g4,clat_39_6625_mu=p6,clat_39_6625_se=p7,clat_39_6625_u3=g5,clat_415_6625_nols64_u3=p8,clat_41_6625_nols64_u3=p9,clat_39_6625_nols64_u3=q0,clat_415_6625_nolse_u3=q1),PP,a3['ok'])
	_W20_LIVE_CACHE[ck]=A7(g9);return g9
