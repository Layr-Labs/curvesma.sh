_Y0='clat_445_6625_bound_ok';_i=divmod;_j=bool;_b='clat_415_bound_ok';_c='clat_41_bound_ok';_e='clat_39_bound_ok';_h='ascii'
_A='PRICE_CAND';q=None;k=map;V=.0;t=tuple;Bs='emit9_step1';DT='chord_enter';DU='max_sa';EM='div_err';EL='t4_geom';T='top_%d';Bt='maxb';Bu='maxb2';Bw='lvs';Bx='wheel_disp4';By=bytearray;AO=list;B9=enumerate;AP=OverflowError;A7=dict;y=False;A0=zip;s=V;p=abs;n=int;j=min;h=any;g=t;a=float;J=True;O=1.;N=max;H=pow;F=round;E=q;D=len;C=sum;A=range;import math as P,random,struct as BB,stor_bound as I;Mt=[24,71,64,92,71,69,67,65,63,61,59,92];Je=A7(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2);ai=1<<39;ah=n(2.**66.5);_aI=84.55;ON=[[A/I._eJ for A in A]for A in I.G]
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
def Kv(d,a):
	B=d;J=H(3,-1,B);F=[1]
	for K in A(5):F.append(F[-1]*a%B)
	G=[C(M._w[D][A]*F[A]for A in A(6))*J%B for D in A(6)]
	if G[0]!=1:return E
	L=[[B,0,0,0,0,0]]+[[-G[C]%B]+[1 if A==C else 0 for A in A(1,6)]for C in A(1,6)];D,K=AL(L,ON)
	if abs(AM(D))!=B or any(C(D[A]*G[A]for A in A(6))%B for D in D):return E
	N=[[C(B[A]*I.G[A][D]for A in A(6))for D in A(6)]for B in D];return AN([[C(N[B][A]*D[E][A]for A in A(6))for E in A(6)]for B in A(6)])
from operator import add as AS
def K9(h,i,K=24,G=512,cap=0):
	O=cap;Q=i;M=N(Q);H=G+1;d,e=h[0],h[1];f=G*e;g=P.isqrt;E=[g(4*A*M*d//f)+1 for A in A(H)]
	for U in A(1,6):
		if O and E[G]>O:return[O+1]*D(Q)
		V=h[U+1]*G;W=4*K*K*h[U]*M;X=set()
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
def Ko(d,e):
	if not ai<=d<=ah or e is E:return E
	B=d,e;O=KV.get(B)
	if B in KV:return O
	D=2.**_aI/d
	if j(B/D+16./A for(A,B)in AT)>1.02:KV[B]=E;return E
	F=Kv(d,e)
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
LM=U[-1]*R[-1];L5=C(BC[A]*U[A]for A in A(6));L4=C(BD[A]*NB[A]for A in A(6));A4,A5,A6,A9,AA,AB=U;AC,AD,AF,AG,AH,AI=NB;W=(1<<64)-1
def Nm(a):return a[0]*A4+a[1]*A5+a[2]*A6+a[3]*A9+a[4]*AA+a[5]*AB&W
J0=1;Lh=31;_ay=1<<58;Ju=700
def NJ(v):A,G,H,B,I,C,D,J,K,E,L,F=v;M=(A+2*H+2*B+C)%3;N=(A+2*G+2*B+I+2*C)%3;O=(A+2*G+2*H+B+2*I+2*C)%3;P=(D+2*K+2*E+F)%3;Q=(D+2*J+2*E+L+2*F)%3;R=(D+2*J+2*K+E+2*L+2*F)%3;return M+3*(N+3*(O+3*(P+3*(Q+3*R))))
def If(s1,s2):A=s2;B=s1;C=B%3;B//=3;D=A%3;A//=3;E=B%3;B//=3;F=A%3;A//=3;G=B%3;B//=3;H=A%3;A//=3;I=B%3;B//=3;J=A%3;A//=3;K=B%3;B//=3;L=A%3;A//=3;return(C+D)%3+3*((E+F)%3+3*((G+H)%3+3*((I+J)%3+3*((K+L)%3+3*((B+A)%3)))))
def Io(a):A=a;B=A%3;A//=3;C=A%3;A//=3;D=A%3;A//=3;E=A%3;A//=3;F=A%3;G=A//3;return B==0 and E==0 or C==0 and F==0 or D==0 and G==0
def J7(a):B=_Y(a);return{A:B.get(A,-1)for A in Je}
from fractions import Fraction as z;from math import sqrt,ceil,floor,log2;import model_bn254_v6 as M,descent_bn254_v6 as DESC;K=(1<<64)-1;DV=-(1<<63);DW=(1<<63)-1;A8=1<<32;AR=1<<38
def G(x):
	if x<0 or x>K:raise AP(f"u64 overflow: {x}")
	return x
def Q(x):
	if x<DV or x>DW:raise AP(f"i64 overflow: {x}")
	return x
def _Y(a):
	import re;G=re.compile('^\\s+[a-z][a-z0-9.]*\\b');C={};A=E
	for F in I.ko(a):
		D=F.strip()
		if D.startswith('//@seg'):A=D.split()[1];C.setdefault(A,0);continue
		if D.startswith('//@end'):A=E;continue
		B=F.split('//',1)[0].rstrip()
		if A is E or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if G.match(B):C[A]+=1
	return C
def Jn(a):
	from pathlib import Path as H;B=_Y(a);E=[B['k0_body']+B['k0_back'],B['top_2']+B['body_2']+B['k1_exit']];F=H(a).parent/'kernels_desc.s';G=0
	if F.is_file():
		C=_Y(str(F))
		if C.get('top_3\\()_w4',99)<=9 and C.get('body_3\\()_w4',99)<=12 and C.get('handoff3c_w4',99)<=11:G=3
	for D in A(2,11):E.append(B[T%(D+1)]+B['body_%d'%(D+1)]+B[T%D]-G)
	return E,B
AU=[0]*512+[ceil(sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)];f=A7(n=0,fail=0,maxb=-999.,n2=0,fail2=0,maxb2=-999.);AE=[0]*((64<<11)+1)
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
DZ=20,10,0,50,40,30;Z=512,512,512,512,512,512;Fh=512,512,512,0,512,512;b=51,30,20,10,0,41;c=1024,1024,512,512,512,512;EK=0,5,1,2,3,4;e=C(2*Z[A]<<DZ[A]for A in A(6));i=C(2*c[A]<<b[A]for A in A(6));o=32
def KT(hb,k,kd,l,m,i,lll=J):
	F=random.Random(hb<<20|k<<8|kd);O=0
	while J:
		O+=1;B=l+2*M.Ia(F.getrandbits,m)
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
	KT._last_rt=T
	if not lll:return O,B,Y,Z,q,q,F
	a=H(3,-1,B);K=[1]
	for b in A(5):K.append(K[-1]*T%B)
	U=[C(M._w[D][A]*K[A]for A in A(6))*a%B for D in A(6)];V=U+[-Z*A%B for A in U];c=H(V[0],-1,B);L=[[B if A==0 else 0 for A in A(12)]]
	for W in A(1,12):
		N=-V[W]*c%B
		if N>B//2:N-=B
		L.append([N if A==0 else 1 if A==W else 0 for A in A(12)])
	b,d,e=DESC._d(L,i,1764,1000,y,13,50,((3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16)),J);KT._last_rt=T;return O,B,Y,L,d,e,F
ab={}
def aa(e):
	import re;n=0;c=0
	for b in e.splitlines():
		b=b.split('//',1)[0]
		for a in b.split(';'):
			a=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',a).strip()
			if not a or a.startswith('.'):continue
			d=a.split()[0].lower()
			if d in('ul','us','we','wc','ec','oc','nb','nc','np','ckm','fn','ld64'):continue
			n+=1
			if d in('ld64b','st64b'):c+=1
	return n,c
def verify_w20_dmr_asm(ab):
	import re,hashlib,pt_pop as PP;from pathlib import Path;p=Path(ab);v=p.read_text(encoding=_h);sh=hashlib.sha256(v.encode(_h)).hexdigest();e,rf,g=re.search,re.findall,re.S
	def _cf(src):
		i=not e(r'\b[xw]18\b',src);j=not e(r'\badrp\b|\bgot\b',src,re.I);f=J
		for c in src.splitlines():
			c=c.split('//',1)[0]
			for a in c.split(';'):
				a=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',a).strip()
				if not a or a.startswith('.'):continue
				h=a.split(E,1)
				if D(h)>1 and e(r'(?<![\\A-Za-z0-9_])[vqdszh][0-9]+\b',h[1]):f=y
		g=rf(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',src);return i,j,f,all(not(n(d)<=n(b)<=n(d)+7)for(d,b)in g),D(g)
	nx,na,ns,j,T=_cf(v);j=j and T>=4;i={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',v,g)};sy=all(s in v for s in'b15_c3_build_b0row_ls64 w15_e8_owner_drain w20_s2_upper_level_loop_pb_batch w20_polx_init_p2_ring w21_polx_t6_get_stub_ptr _w20_srt_leaf_198_asm _w20_srt_leaf_383_asm _w20_srt_leaf_472_asm'.split());wr=rf(r'W22_DL3_FAST\s+(\w+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)',v);ts=set();c=0;K=D(wr)>=14
	for nm,c2,c1,c0,cr,nb in wr:
		b2,b1,b0,br=32-n(c2),32-n(c1),32-n(c0),38-n(cr)
		if n(nb)!=b2+b1+b0+br or(br+1)+b0+b1+b2>32 or nm not in(f'w22_dl3_fast_{b2}{b1}{b0}_{br}','w22_dl3_fast_8k'):K=y
		ts.add((b2,b1,b0,br))
		if n(nb)>c:c=n(nb)
	K=K and set(PP._XY).issubset(ts);e0=(1<<c)if c>0 else 0;b4=(1<<(c+1))if c>0 else 0;b7=K and c<=29 and(b4*1032<=I.A8);mu=e(r'\.Lw20um:(.*?)\.Lw20us:',v,g);nu,lu=aa(mu.group(1)if mu else'');uu=F((nu-1.+.09)*1.05,4);ul=F((nu-3.+.5)*1.05,4);b8=F((nu-1.+3.*N(1,lu)+.09)*1.05,4);L,o=aa(i.get('W22_END',''));o=N(1,o);q,_=aa(i.get('W22_LEAF',''));q=N(0,q-1);P=e(r'\.L_\\pb\\\(\)_mp:(.*?)\.L_\\pb\\\(\)_c001:',i.get('W22_DL3_FAST',''),g);l,e4=aa(P.group(1)if P else'');l=N(0,l-1);ar=.955*(l+.5+q+L)+.045*46.;lt=N(1,o+e4);ad=F(ar*1.05,4);c5=F((ar+3.*lt)*1.05,4);bd=31.5;e6=F(31.5+3.*o*1.05,4);H=all('x22'not in i.get(k,'')and'x30'not in i.get(k,'')for k in('WE1','WE5'));X=N(aa(i.get(k,''))[0]for k in('WE0','WK1','WK2','WK3'));d4,e1=aa(i.get('WTL0_A',''));e3,c8=aa(i.get('WTL0_B',''));x=N(d4,e3);c9=x+3*N(1,e1,c8);a6=2 if('WLT4_L'in i and'WTL04_A'in i)else 99
	def _t6(mn,nc):
		a=i.get(mn,'')
		if not a:return 99,99
		b=D(rf(r'\bWE0\b',a));d=D(rf(r'\bLD64_[02]\b',a));e,_=aa(a);c=e-b;return(c if b==nc else 99),(c+3*d if b==nc else 99)
	c6,c7=_t6('W21_T6_DAG_BODY',6);a7,b6=_t6('W21_T6_END_BODY',6);t,w=_t6('W21_T11_END_BODY',11);M,_=_t6('W21_T3_END_BODY',3);t6=_j(c6==4 and a7==2 and t==4 and M==1);Z=e(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',v,g);h=Z.group(1)if Z else'';dr=_j(h and'.rept 256'in h and('LD64_0'in h or'ld64b'in h)and'staddb'in h);d0,a1,d9=1.254,1.257,.375;z=lambda f:(p.parent/f).read_text(encoding=_h);a,A,B=z('kernels_pt.s'),z('kernels_w11_cof_b15.s'),z('kernels_w11_s4.s');px,pa,d8,f0,_=_cf(a);cx,c3,d5,d2,_=_cf(A);sx,sa,e5,d1,_=_cf(B);pm={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',a,g)};a3,d3=aa(pm.get('W21_T8F',''));S,e2=aa(pm.get('W21_T8R',''));Y=N(a3,S)/8.+.07;a0=F(Y*1.05,4);O=F((Y+3.*N(2,d3,e2)/8.+3./64.)*1.05,4);t8=_j('w21_b15_build_batch_fwd_ls64'in a and'w21_b15_build_batch_rev_ls64'in a and a3==11 and S==11 and a0<=PP._Yz and O<=PP._XO);r=e(r'\.Lpf_b64:(.*?)\.Lpf_b8:',a,g);u,_=aa(r.group(1)if r else'');C=D(rf(r'\bST64_0\b',r.group(1)if r else''));Q=e(r'\.Lcq_loop:(.*?)\.Lcq_skip:',a,g);a2=Q.group(1)if Q else'';U,_=aa(a2);R=_j('w21_pt_build_rem3_fill_ls64_asm'in a and'w21_pt_build_cost_q38_batch_asm'in a and u==18 and C==8 and 14<=U<=22 and not e(r'\b[us]div\b|\bfsqrt\b',a2)and'A8 w27_norm_f_ls64_asm'in z('kernels_w23.s')and'A8 w27_norm_g_split_ls64_asm'in z('kernels_w23.s'));a8=all(s in A for s in'_w20_b15_unfold_snap_ls64_asm _w20_b15_unfold_z12_1span_line_asm _w20_b15_unfold_z12_2span_line_asm _w20_b15_unfold_z3_all1_line_asm _w20_b15_unfold_z3_r0_2s_line_asm _w20_b15_unfold_z3_r2_2s_line_asm w20_scanzero_b1run_batch w20_scanzero_case_off'.split());a9=all(s in B for s in'w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr'.split());G=e(r'_w22_crt14_priv2x30_u384_ls64_asm:(.*?)\.Lw22c_ret:',a,g);cb=G.group(1)if G else'';V=e(r'\.Lw22c_p:(.*?)b\.ne \.Lw22c_p',cb,g);b5=e(r'\.Lw22c_w:(.*?)\.Lw22c_p:',cb,g);a5=e(r'b\.ne \.Lw22c_p(.*?)b\.ne \.Lw22c_w',cb,g);d6,c4=aa((V.group(1)+'b.ne .Lw22c_p')if V else'');e9,e7=aa(b5.group(1)if b5 else'');e8,d7=aa((a5.group(1)+'b.ne .Lw22c_w')if a5 else'');co=e9+14*d6+e8;cl=e7+14*c4+d7;b3=F(co*1.05,2);W=F((co+3*cl)*1.05,2);a4=_j(cb and cl==58 and 600<=co<=700 and b3<=PP._YD and W<=PP._Xs);b9=_j(px and pa and d8 and f0 and cx and c3 and d5 and d2 and sx and sa and e5 and d1 and t8 and R and a8 and a9 and a4);ok=_j(nx and na and ns and j and sy and b7 and H and dr and t6 and b9 and x==3 and X==4 and a6==2 and 23.70<=ad<=24.5 and ar>=.955*(l+.5+q+L)+.045*46.-1e-9 and uu<=21.2);return A7(ok=ok,dmr_sha256=sh[:16],no_x18=nx,no_adrp=na,no_simd=ns,no_ls64_overlap=j,ls64_ops_checked=T,syms_ok=sy,wt_ok=K,we1_ok=H,cells_ok=b7,max_nb=c,max_cells_mir=e0,max_cells_unmir=b4,dr_ok=dr,t6_ok=t6,t8_ok=t8,pt_rem3_ok=R,b15u_ok=a8,s4_20_ok=a9,crt14_ok=a4,crt14_ops=co,crt14_ls64=cl,crt14_billed=b3,crt14_nols64=W,t8_ls64=a0,t8_nols64=O,a_dl3=ad,a_dl3_nols64=c5,b_dl3=bd,b_dl3_nols64=e6,u_up=uu,u_up_nols64=b8,ul_up=ul,pp3i_emit=X,pp3i_pkt=x,pp3i_pkt_nols64=c9,t4_oh=a6,c6=c6,c6_nols64=c7,c6e=a7,c6e_nols64=b6,c11e=t,c11e_nols64=w,c3e=M,dr_lo=d0,dr_hi=a1,dr_nols64_add=d9,rem3_b64_ops=u,cost_q38_ops=U)
def ae(hs,F,G,B=3.,to=2.,c6=4.,c6e=2.,c11e=4.):
	if not F:return V
	e=b=0
	for k in G.values():
		q,t=_i(k,3);e+=q
		if t==2:e+=1
		elif t==1:b+=1
	a=AO(hs);c=V;h=0;z=C(a[1:17])
	if e==0 and b==0:
		for L in A(1,13):
			if a[L]==z and a[L]>=11 and(a[L]-11)%6==0:return((a[L]-11)//6)*c6+c11e
	for L in A(1,13):
		if a[L]>=6:q,a[L]=_i(a[L],6);c+=q*c6;h+=q
	for p in A(6):
		s=a[2*p+1]+a[2*p+2]
		if s>=5:
			g,u=_i(s,6)
			if u==5:c+=(g+1)*c6;h+=(g+1);s=0
			else:c+=g*c6;h+=g;s=u
		a[2*p+1]=s;a[2*p+2]=0
	f=C(a[1:17]);y=C(a[1:7])
	if f==0 and e==0 and b==0:return(c-(c6-c6e))if h>0 else V
	i=1e18;o=B+2.
	for w in A(2 if y>=4 else 1):
		n,r=_i(f-4*w,3);v=b
		if r==2:n+=1
		elif r==1:v+=1
		d,j=_i(v,2);m=n+e
		if w:l=(c+to)if(m+d+j==0)else(c+B*m+o*d+B*j+to)
		else:x=c+B*m+o*d;l=(x+B-2.)if j else(x-2.)
		if l<i:i=l
	return i
aq=(0,1,2)*4;_AT=E
def am():
	global _AT
	if _AT is E:a=g((b,b.bit_count(),g((L//6)*b.bit_count()+(b&((1<<(L%6))-1)).bit_count()for L in A(17)))for b in A(64));_AT=g(g(a[C(1<<j for j in A(6)if not((cm>>(j%3))&1)and((ps^(p0 if(j&1)else 0))!=0))]for cm in A(8)for ps in A(64))for p0 in A(64))
	return _AT
def ap():
	W=[0,0,0]
	for i,r in B9(M._w):
		p=[x&1 for x in r]
		if(p[0]^p[3]^p[4]^p[5])&1:W[0]|=(1<<i)
		if(p[1]^p[4]^p[5])&1:W[1]|=(1<<i)
		if(p[2]^p[3]^p[4])&1:W[2]|=(1<<i)
	return g(W)
def an(a2,a1,a5,x2,x1,a4,Lc,al,M6,a3,a6,Dc,st,sk=E):
	f,H,cr,a0,d,n,a,Dm,b,w,S,U,L,F,T,I,R,Q,D,W,y,P,mg,lm,z,m,sq,o,V,J=st
	if sk is E and a2>d and a5>d:
		q=-a1//H
		if a2+q*(a1+q*f)>d and a2+(q+1)*(a1+(q+1)*f)>d:return M6,0
	X=Z=0;h=E;l=A;Y=l(6)
	if sk is not E:G=(l(0,sk[0]),l(sk[1],Lc))
	elif Lc>8 and(di:=a1*a1-4*f*(a2-n))>0:sd=sq(di);jl=N(0,j(Lc,o((-a1-sd)/H)+2));jh=N(jl,j(Lc,o((-a1+sd)/H)-1));G=(l(0,jl),l(jh,Lc))
	else:G=(l(Lc),)
	for rg in G:
		for s in rg:
			if not((al>>(s%6))&1):continue
			r=a2+s*(a1+s*f)
			if r>d:X+=1
			elif r>n:
				if h is E:
					p=Dc[0]
					if p is E:u=[J(m_,a3)for m_ in Dm];p=g((1764*m(a3,u[k]),3528*m(T,u[k]),3528*m(I,u[k]),w[k+1],S[k+1],U[k+1],3528*m(R,u[k]),L[k+1],F[k+1])for k in Y);Dc[0]=p
					h=[t[0]+x2*(t[1]+x2*t[3])+x1*(t[2]+x2*t[4]+x1*t[5])for t in p];i=[t[6]+x2*t[7]+x1*t[8]for t in p]
				e=a4+s;v=h[0]+e*(i[0]+e*b[0]);C=h[1]+e*(i[1]+e*b[1]);B=h[2]+e*(i[2]+e*b[2]);M=h[3]+e*(i[3]+e*b[3]);K=h[4]+e*(i[4]+e*b[4]);x=h[5]+e*(i[5]+e*b[5])
				if(v<0 or C<0 or B<0 or M<0 or K<0 or x<0)and not z((v*a,C*a,B*a,M*a,K*a,x*a),O-r*a,mg,lm):
					X+=1;pb=V([a6[c]+x2*Q[c]+x1*D[c]+e*W[c]for c in Y]);qb=1000*m(pb,y)
					if r+qb<=cr and qb<=d and all(qv+1000*m(pb,P[k])>=0 for k,qv in B9((v,C,B,M,K,x))):Z+=1
	return X,Z
af={}
def aj(v,i):
	k=(i,t(sorted(v.items())))
	if k in af:return af[k]
	sx='nols64'if i else'ls64';d=lambda s:a(v[f'w5_polx_p_{s}_{sx}']);j,m,e,o,p=(5. if i else 2.),(10. if i else 4.),(10. if i else 4.),(6. if i else 3.),(5. if i else 2.);u=((6,m),(10,d('t10d')),(13,d('t13d')),(20,d('t20d')),(27,d('t27d')));q=((6,j),(7,d('t7e')),(10,d('t10e')),(11,e),(14,d('t14e')),(17,d('t17e')),(21,d('t21e')));c=1e18;h=[c]*161;h[0]=V
	for b in A(1,161):
		f=c
		for g,l in u:
			if b>=g and h[b-g]+l<f:f=h[b-g]+l
		h[b]=f
	n=[c]*161;n[0]=V
	for b in A(1,161):
		f=c
		for g,l in q:
			if b>=g and h[b-g]+l<f:f=h[b-g]+l
		n[b]=f
	r=(h,n,o,p,m,j,e);af[k]=r;return r
def ac(hs,X,gc,Y,nl):
	if not X:return V
	n,p,h,H,e,s,t=Y;f=1e17;x=ae(hs,X,gc,h,H,e,s,t);q=g=0
	for a in gc.values():
		T,M=_i(a,3);q+=T
		if M==2:q+=1
		elif M==1:g+=1
	b=AO(hs);r=C(b[1:17])
	if q==0 and g==0 and r>0:
		for d in A(1,17):
			if b[d]==r and r<161 and p[r]<f:return p[r]if p[r]<x else x
	o=V;N=[y]*17
	for d in A(1,17):
		a=b[d]
		if a>=6:
			if a<161:
				z=0;Q=1e18
				for E in A(j(6,a+1)):
					u=a-E
					if u>=6 and n[u]<f and n[u]+(E/3.)*h<Q:Q=n[u]+(E/3.)*h;z=u
				if z>=6:
					o+=n[z];b[d]=a-z
					if b[d]==0:N[d]=J
			else:
				K,I=_i(a,27);o+=K*n[27];b[d]=I
				if b[d]>=6:k,B=_i(b[d],6);o+=k*e;b[d]=B
	L=0
	for m in A(8):
		l=b[2*m+1]+b[2*m+2]
		if l>=5:
			k,B=_i(l,6)
			if B==5:o+=(k+1)*e;L+=k+1;l=0
			else:o+=k*e;L+=k;l=B
		b[2*m+1]=l;b[2*m+2]=0
	c=C(b[1:17]);D=C(b[1:7])
	if c==0 and q==0 and g==0:
		v=(e-s)if L>0 else V
		for d in A(1,17):
			if N[d]and hs[d]<161 and p[hs[d]]<f:
				O=n[hs[d]]-p[hs[d]]
				if O>v:v=O
		i=o-v;return i if i<x else x
	G=1e18;U=h+2.
	for P in A(2 if D>=4 else 1):
		S,w=_i(c-4*P,3);F=g
		if w==2:S+=1
		elif w==1:F+=1
		W,R=_i(F,2);v=S+q
		if P:i=(o+H)if(v+W+R==0)else(o+h*v+U*W+h*R+H)
		else:O=o+h*v+U*W;i=(O+h-2.)if R else(O-2.)
		if i<G:G=i
	return G if G<x else x
def ak(af,ad,sr,aa,ag,st,ab=E):
	M3,l4,i1,h3,h8,i7,j2,l6,j1,h7,i8,k6,h1,k7,P,h9,i3,g0,L,g1,e1,e2,gw,D0,iq,i4,j9,d4,k2,l2,l3,E2,g6,c9,PO,PN,EI,TO,C6,i6,g7,g5,g2,c3,dp,k3,U=ag;R_,E_,K,O_,N_=A,E,V,O,N;B2,B1,B0,BR=af;s2,s1,s0=32-B2,32-B1,32-B0;m2,m1,m0=(1<<B2)-1,(1<<B1)-1,(1<<B0)-1;sl=37-BR;g8=d9=d3=f5=e3=f4=c8=f6=K;sL=gm=zt=zh=en=et=ed=fn=0;l8=EI+dp;b6=an;a8=ae
	if aa:_,a5,a6,h5=aa;b9,b3=32-a5,32-a6;l5,j4=(1<<a5)-1,(1<<a6)-1;a9=37-h5;x=(B1==a5);a7=(B0==a6)
	else:a9=0;x=a7=J
	for tL,bc,b7,b5,eb,l7,k0,j5,Dc,dc,C2,S2,g4,M1,e8,M0,p0,p1,p2,p3,p4,p5,j7,re in ad:
		if sr:
			if tL==0:en+=1
			zt+=1
			if re>=(1<<37):zh+=1
		r3=((re>>sl)+1)<<sl
		if r3<re:r3=re
		f2=((C2-(S2<<32))>>s2)&m2;f1=((g4-(M1<<32))>>s1)&m1;f0=((e8-(M0<<32))>>s0)&m0;c4,d7=f2<<s2,((f2+1)<<s2)-1;f8,e7=f1<<s1,((f1+1)<<s1)-1;d6,e6=f0<<s0,((f0+1)<<s0)-1
		if aa:
			j=((re>>a9)+1)<<a9
			if j<re:j=re
			a4=r3 if r3>=j else j
			if x:W,T=f8,e7
			else:e5=((g4-(M1<<32))>>b9)&l5;W,T=e5<<b9,((e5+1)<<b9)-1
			if a7:Y,a0=d6,e6
			else:d0=((e8-(M0<<32))>>b3)&j4;Y,a0=d0<<b3,((d0+1)<<b3)-1
			b4=p=b1=h6=f3=0;h2=[0]*17;a1={};M=K;i0=a1.get
		else:a4,j=r3,0
		cL=f=b8=G=z=0;hs=[0]*17;gc={};v=K;bg=bc.get;gg=gc.get;dg=dc.get
		for d5 in(-1,1):
			i5=0 if d5<0 else 1
			for t2 in R_(121):
				c=i5+d5*t2;v2=c<<32;d2=(c4-v2)if v2<c4 else((v2-d7)if v2>d7 else 0);c2=0 if d2<=g1 else((((d2-g1)>>13)**2)*e2)>>64
				if c2>a4:break
				r2=r3-c2;b0=j-c2;e4=a4-c2;k=f8-P*c;Q=e7-P*c;d=k if x else W-P*c;s=Q if x else T-P*c;l1=(d if d<k else k)>>32;t=S2+c;n=t%3;k1=(c%3)*9;m3=(M3[p0+n*h8]*3+M3[p3+n*l6])*9;k4=(M3[p1+n*i7]*3+M3[p4+n*j1])*9;i2=(M3[p2+n*j2]*3+M3[p5+n*h7])*9;h4=j7^(h1 if(t&1)else 0);g9=-h9*c;j3=eb+t*(l7+t*i4);c7=k0+t*k2;e9=j5+t*l2
				for I in(-1,1):
					k8=0 if I<0 else 1
					for t1 in R_(121):
						F=l1+k8+I*t1;o=F<<32;d1=(k-o)if o<k else((o-Q)if o>Q else 0);c1=0 if d1<=L else((((d1-L)>>13)**2)*e1)>>64
						if x:w=c1
						else:e0=(d-o)if o<d else((o-s)if o>s else 0);w=0 if e0<=L else((((e0-L)>>13)**2)*e1)>>64
						if c1>e4 and w>e4:
							if(I<0 and o<k and o<d)or(I>0 and o>Q and o>s):break
							continue
						D=M1+F;cs=g9-i3*F;o1=o2=False
						if c1<=r2:rd=iq(((((r2-c1)*gw)>>64)+1)<<52)+1;l0=(d6+cs-g0-rd+D0-1)>>32;h0=(e6+cs+g0+rd)>>32;o1=l0<=h0
						if aa and w<=b0:
							if a7 and w==c1 and b0==r2:B,q,o2=l0,h0,o1
							else:f7=iq(((((b0-w)*gw)>>64)+1)<<52)+1;B=(Y+cs-g0-f7+D0-1)>>32;q=(a0+cs+g0+f7)>>32;o2=B<=q
						if not(o1 or o2):continue
						u=bg((t<<20)|(D&0xFFFFF));c0=(D%3)*3;l9=h4^(k6 if(D&1)else 0);k9=j3+D*(c7+D*j9);Z=e9+D*l3;ka=m3+c0;kb=k4+c0;kc=i2+c0;i9=((1,l0,h0),(2,B,q))if(o1 and o2 and(l0!=B or h0!=q))else(((3,l0,h0),)if(o1 and o2)else(((1,l0,h0),)if o1 else((2,B,q),)));e=E_
						for fg,i,a2 in i9:
							a=M0+i;a3=M0+a2;b=a3-a+1
							if u is not E_:
								ao=a if a>u[0]else u[0];bo=a3 if a3<u[1]else u[1]
								if ao<=bo:
									dL=bo-ao+1
									if fg&1:cL+=dL
									if fg&2:b4+=dL
							b2=a%3;al,j8,f9=k7[((l4[ka+b2]|i1[kb+b2]|h3[kc+b2])<<6)|(l9^(i8 if(a&1)else 0))];C=f9[b]if b<=16 else(b//6)*j8+f9[b%6]
							if C:
								m=k9+a*(Z+a*d4);h=Z+a*E2;r=m+(b-1)*(h+(b-1)*d4);g=l=0
								if m>c9 or r>c9:
									if m>g6 and r>g6 and(h>=0 or h+(b-1)*E2<=0):g=C
									elif fg==3:g,l=b6(m,h,r,t,D,a,b,al,C,b7,b5,Dc,st)
									elif fg==2 and e is not E_ and i<=e[0]and e[1]<=a2:k5,j6=b6(m,h,r,t,D,a,b,al,C,b7,b5,Dc,st,(e[0]-i,e[1]-i+1));g,l=e[2]+k5,e[3]+j6
									else:
										dk=(t,D,a,b);rv=dg(dk)
										if rv is E_:rv=b6(m,h,r,t,D,a,b,al,C,b7,b5,Dc,st);dc[dk]=rv
										g,l=rv
								if fg==1:e=(i,a2,g,l)
								H=l8*C;xk=0 if b<=16 else(((k1+(F%3)*3+(i%3))<<10)|(b if b<1023 else 1023))
								if C<=16:X,n1=1,1
								else:X=(C+15)>>4;n1=X&1
								if fg&1:
									f+=1
									if b<=16:hs[b]+=1
									else:gc[xk]=gg(xk,0)+1
									G+=C;v+=(2. if b8==0 else 4.)+H if X==1 else(3.*X if n1==0 else 3.*X+(-1. if b8==0 else 1.))+H;b8^=n1;z+=g;fn+=l
								if fg&2:
									p+=1
									if b<=16:h2[b]+=1
									else:a1[xk]=i0(xk,0)+1
									h6+=C;M+=(2. if b1==0 else 4.)+H if X==1 else(3.*X if n1==0 else 3.*X+(-1. if b1==0 else 1.))+H;b1^=n1;f3+=g;fn+=l
		if cL<tL:gm+=(tL-cL)
		cv=(3.*f+(O_ if(f&1)==0 else K))if f>0 else K;g3=ac(hs,f,gc,ab[0],y)if ab else a8(hs,f,gc,PO,TO,C6,g7,g2);d8=G-z
		if sr:et+=G;ed+=z;j0=ac(hs,f,gc,ab[1],J)if ab else a8(hs,f,gc,PN,TO+3.,i6,g5,c3);d9+=v-(cv-j0)-dp*z+k3*d8
		bd=v-(cv-g3)-dp*z;g8+=bd;f5+=v-(cv-g3);d3+=bd+2.*G+2.*d8;e3+=v;sL+=tL
		if aa:
			if b4<tL:gm+=(tL-b4)
			c5=(3.*p+(O_ if(p&1)==0 else K))if p>0 else K;S=a8(h2,p,a1,PO,TO,C6,g7,g2);f4+=M-(c5-S)-dp*f3;c8+=M-(c5-S);f6+=M
	R=N_(1,sL);r1=(U+g8/R,U+d9/R,U+d3/R,U+f5/R,U+e3/R);c6=(gm,zt,zh,en,et,ed,fn);return(r1,(U+f4/R,K,K,U+c8/R,U+f6/R),c6)if aa else(r1,E_,c6)
def verify_w20_b2_live(ad,ac=24,aa=10,nodes_per_orb=24,hb=20261223,spot_draws=None,force_v22=False):
	k5,p,z,a2=ad,ac,aa,nodes_per_orb;import pt_pop as PP;a1=verify_w20_dmr_asm(k5);ai=M.load_data().get('w23_clat');d6=_j(PP._XB);b=_j(ai and PP._Xb and not force_v22 and p==24 and z==10 and a2==24 and hb==20261223 and d6);h=_j(PP._X9 and not force_v22);z=11 if(not b and h and p==24 and z==10 and a2==24 and hb==20261223)else z;a8=spot_draws if spot_draws is not E else(2 if b else z);ck=(a1['dmr_sha256'],p,z,a2,hb,b,h,a8,d6)
	if ck in ab:r=A7(ab[ck]);H,K,b0=((PP._Yu,PP._Yv,PP._Yw)if(h and d6)else(PP._Yr,PP._Ys,PP._Yt)if h else(PP._Yl,PP._Ym,PP._Yn));BH=(PP._XN if d6 else PP._Y9);r[_b]=r['clat_415_u3']<=H;r[_c]=r['clat_41_u3']<=K;r[_e]=r['clat_39_u3']<=b0;r['clat_445_6625_bound']=BH;r[_Y0]=(r['clat_445_6625_u3']<=BH)if h else J;r['ok']=_j(a1['ok']and r['grand_miss']==0 and r['live_drain_fn']==0 and r.get('w23_spot_ok',J)and r[_b]and r[_c]and r[_e]and r[_Y0]);return r
	WP=ap();at=am()
	def _p2v(v):
		w=x=0
		for k in A(3):
			c=WP[k];a=b=0
			for i in A(6):
				if(c>>i)&1:a^=(v[i]&1);b^=(v[6+i]&1)
			w|=(a<<k);x|=(b<<k)
		return w|(x<<3)
	Dd=M.load_data()[EL];Em,Dm,_,_,_,Gd=M._a(Dd);mg,lm=PP._bI(Dd);R6=A(6);m7=PP._sy(Em);k9=g(PP._sy(m_)for m_ in Dm);k0=PP._pq;cr=n(F(1764*a(I.R_A_MAX)**2*Gd));G=a(cr);g9=.85*G;e0=.69*G;n2=log2(cr);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];st=[(39.,41.),(41.,41.5)]+[(41.5+s*(25./p),41.5+(s+1)*(25./p))for s in A(p)];ag=a1.__getitem__;B,f7,UU,UL,R,d9,f0,j7,n9,l1=(ag(k)for k in'a_dl3 b_dl3 u_up ul_up a_dl3_nols64 b_dl3_nols64 u_up_nols64 dr_lo dr_hi dr_nols64_add'.split());g2,e9=27.2423,28.5;c6=(aj(PP._bT,y),aj(PP._bT,J))if h else E
	if h:B,f7,UU,UL,R,d9,f0=PP._YN,PP._cR,PP._dk,PP._cQ,PP._Y2,PP._bd,PP._bj
	g0=1.0005 if h else 1.;PO,PN,EI,TO,C6,j2,o1,g8,m0,d7=(a(ag(k))for k in'pp3i_pkt pp3i_pkt_nols64 pp3i_emit t4_oh c6 c6_nols64 c6e c6e_nols64 c11e c11e_nols64'.split());e1=PP._bK;a6=PP._bo;U=PP._XY;PS=1<<21;D0=1<<32;AF=a(1<<38);iq=P.isqrt;m=P.sumprod;sq=sqrt;ce=ceil;b1=floor;l2=log2;i9=O/9.;m9=PP._bi;g4=O/G;M3=aq;Y=lambda m_,v_:(m(m_[0],v_),m(m_[1],v_),m(m_[2],v_),m(m_[3],v_),m(m_[4],v_),m(m_[5],v_));Ms=(Em,)+g(Dm);gm=a3=f6=f3=en=et=ed=0;ps=[];wc=ai if b else E;e=wc['nd']if b else z
	for si,(ae,af)in B9(st):
		Li=n(2.**ae)|1;hp=n(2.**af)
		if(hp&1)==0:hp-=1
		i1=(hp-Li)//2+1;pa=.5*(ae+af);ti=15
		for k,l5 in B9(e1):
			if pa<=l5:ti=k;break
		dw=[];k1=([0,F((si+1)*(e-1)/(2+p))]if a8==2 else[F(i*(e-1)/N(1,a8-1))for i in A(a8)])if b else A(z)
		for kd in k1:
			_,pv,_,u,S,h_,g6=KT(hb,si if si<2 else si+2,kd,Li,i1,Em);rt=KT._last_rt;e7=l2(pv);Z=[2.**(l2(Vb[12-k]/Vb[12])+.5*(l2(S[k])-k*n2))for k in A(1,12)];mq=[[(h_[i][j]<<32)//S[j+1]if i>j else 0 for j in A(12)]for i in A(12)];mf=[[h_[i][j]/S[j+1]if i>j else V for j in A(12)]for i in A(12)];W=[S[k+1]/S[k]for k in A(12)];EK=[j((1<<64)-1,(S[k+1]<<64)//(S[k]*cr))for k in A(12)];GW=[((S[k]*cr<<38)+S[k+1]-1)//S[k+1]for k in A(12)];A9=[0]*12
			for k in A(11,-1,-1):bw=iq((S[k]*cr+S[k+1]-1)//S[k+1])+1;A9[k]=bw+C((A9[q]+1)//2 for q in A(k+1,12))
			GX=[C(A9[q]for q in A(k+1,12))+1 for k in A(12)];Aq=[((v[0]+2*v[2]+2*v[3]+v[5])%3,(v[0]+2*v[1]+2*v[3]+v[4]+2*v[5])%3,(v[0]+2*v[1]+2*v[2]+v[3]+v[4]+v[5])%3,(v[6]+2*v[8]+2*v[9]+v[11])%3,(v[6]+2*v[7]+2*v[9]+v[10]+v[11])%3,(v[6]+2*v[7]+2*v[8]+v[9]+v[10]+v[11])%3)for v in u];Pv=[_p2v(v)for v in u];m5=[[Aq[11-q][cc]for q in A(9)]for cc in A(6)];k3=[Pv[11-q]for q in A(9)];s0,s1,s2,s3,s4,s5=Aq[0];l8,h2,i7,l6,j0,h7=Aq[1];i2,j3,j6,n8,j5,i0=Aq[2]
			def _mt(sa,sb,b1a,b1b):return g((1 if u0==0 and v0==0 else 0)|(2 if M3[u0+sa]==0 and M3[v0+sb]==0 else 0)|(4 if M3[u0+sa+sa]==0 and M3[v0+sb+sb]==0 else 0)for u_ in(0,1,2)for v_ in(0,1,2)for r1 in(0,1,2)for r0 in(0,1,2)for u0 in(M3[u_+r1*b1a+r0*sa],)for v0 in(M3[v_+r1*b1b+r0*sb],))
			n5=_mt(s0,s3,l8,l6);i5=_mt(s1,s4,h2,j0);h4=_mt(s2,s5,i7,h7);e8,l7,h3=Pv[0],Pv[1],Pv[2];m2=at[e8];g3,e3,e5=mq[2][1],mq[2][0],mq[1][0];h5,k6,h6=mf[2][1],mf[2][0],mf[1][0];f4,g1,l9=W[2],W[1],W[0];h9,h8,k7=O/f4,O/g1,O/l9;dp=j7 if e7<=53. else n9;c2=Ko(pv,rt)if e7<=53. else E;fl=c2 if(c2 is not E and c2>=V)else V;l3=[O/sq(W[k])for k in A(12)];mr=[[mq[i][k]for i in A(11,k,-1)]for k in A(12)];a9=[[mf[i][k]for i in A(11,k,-1)]for k in A(12)];a7,a4,T=u[0][:6],u[1][:6],u[2][:6];k2,i8,j8=u[0][6:],u[1][6:],u[2][6:];b6=[];c5=[];d6=[];c0=[];c7=[];c9=[]
			for m_ in Ms:v2=Y(m_,T);v1=Y(m_,a4);v0=Y(m_,a7);b6.append(1764*m(T,v2));c5.append(1764*m(a4,v1));d6.append(1764*m(a7,v0));c0.append(3528*m(T,v1));c7.append(3528*m(T,v0));c9.append(3528*m(a4,v0))
			i6,k4,b9,k8,m8,n0=b6[0],c5[0],d6[0],c0[0],c7[0],c9[0];E2=2*b9;Ua=g(g(u[11-q][c]for q in A(9))for c in A(12));j4=sq(G)+.5*sq(C(W[3:12]));o3=[];g7=e6=0;t=g6.gauss;o0=g6.random
			while g7<a2 and e6<a2*40:
				e6+=1;gv=(t(0,1),t(0,1),t(0,1),t(0,1),t(0,1),t(0,1),t(0,1),t(0,1),t(0,1));j1=j4*(o0()**i9)/sq(m(gv,gv));X=[];rf=G;ok=J
				for ik in A(9):
					k=11-ik;cf=-m(a9[k],X)if ik else V;xk=F(cf+gv[ik]*j1*l3[k]);X.append(xk);dk=xk-cf;rf-=dk*dk*W[k]
					if rf<=V:ok=y;break
				if not ok:continue
				g7+=1;b8=-m(a9[2][:9],X);n7=-m(a9[1][:9],X);j9=-m(a9[0][:9],X);r2=sq(rf*h9);tL=0;bc={}
				for x2 in A(ce(b8-r2),b1(b8+r2)+1):
					d2=x2-b8;d5=rf-d2*d2*f4
					if d5<V:continue
					c8=n7-h5*x2;r1=sq(d5*h8)
					for x1 in A(ce(c8-r1),b1(c8+r1)+1):
						d1=x1-c8;g5=d5-d1*d1*g1
						if g5<V:continue
						f2=j9-k6*x2-h6*x1;r0=sq(g5*k7);l0=ce(f2-r0);h0=b1(f2+r0)
						if l0<=h0:tL+=(h0-l0+1);bc[(x2<<20)|(x1&0xFFFFF)]=(l0,h0)
				d4=[m(X,Ua[c])for c in R6];n6=[m(X,Ua[6+c])for c in R6];ve=Y(Em,d4);C2=-m(mr[2][:9],X);m6=-m(mr[1][:9],X);i4=-m(mr[0][:9],X);S2=C2>>32;b3=m6-g3*S2;M1=b3>>32;b4=i4-e3*S2-e5*M1;M0=b4>>32;f5=0
				for q in A(9):
					if X[q]&1:f5^=k3[q]
				re=ce(rf/G*AF)+PS
				if re>(1<<38)-1:re=(1<<38)-1
				o3.append((tL,bc,d4,n6,1764*m(d4,ve),3528*m(T,ve),3528*m(a4,ve),3528*m(a7,ve),[E],{},C2,S2,b3,M1,b4,M0,*(m(m5[q],X)%3 for q in R6),f5,re))
			b2=C(Z[3:11]);b7=(b2-Z[3])+Z[10];Q=B*Z[2]+f7*Z[3]+g0*(UU*b2+UL*b7);L=g2*Z[2]+e9*Z[3]+UU*b2+UL*b7;f8=R*Z[2]+d9*Z[3]+g0*(f0*b2+UL*b7);a5=(M3,n5,i5,h4,i2,j3,j6,n8,j5,i0,e8,l7,h3,m2,g3,e3,e5,GX[0],GX[1],GX[2],EK[1],EK[2],GW[0],D0,iq,i6,k4,b9,k8,m8,n0,E2,g9,e0,PO,PN,EI,TO,C6,j2,o1,g8,m0,d7,dp,l1,fl);a0=(b9,E2,cr,G,g9,e0,g4,Dm,g(d6[1:]),b6,c0,c5,c7,c9,T,a4,a7,j8,i8,k2,m7,k9,mg,lm,m9,m,sq,b1,k0,Y)
			if b:a_,_,s_=ak(U[ti],o3,J,E,a5,a0,c6);b_=a_
			elif U[ti]==a6[ti]:a_,b_,s_=ak(U[ti],o3,J,E,a5,a0,c6);b_=a_
			elif U[ti][0]==a6[ti][0]:a_,b_,s_=ak(U[ti],o3,J,a6[ti],a5,a0,c6)
			else:a_,_,d3=ak(U[ti],o3,J,E,a5,a0,c6);b_,_,d0=ak(a6[ti],o3,y,E,a5,a0,c6);s_=g(x+w for x,w in A0(d3,d0))
			gm+=s_[0];f6+=s_[1];f3+=s_[2];en+=s_[3];et+=s_[4];ed+=s_[5];a3+=s_[6];dw.append((kd,(a_[0]+Q,a_[1]+f8,a_[2]+Q,a_[3]+Q,a_[0]+L,b_[0]+Q,b_[0]+L,b_[3]+L,b_[4]+L,Z[2])))
		ps.append((ae,af,dw))
	f=J;o=0;l=0
	if b:
		b5,d3,d0=wc['step'],wc['s1'],wc['s2'];rw=wc['rows'];f=_j(wc['sha_ok']and wc['hb']==hb and wc['ns']==p and D(rw)==(2+p)*e)
		for si,(ae,af,dw)in B9(ps):
			for kd,d_ in dw:
				r0,r1,r2=rw[si*e+kd];o+=1;l=N(l,kd)
				if not(d_[0]-1e-6<=r0<=d_[0]+b5+1e-6 and d_[1]-1e-6<=r1<=d_[1]+d3+1e-6 and d_[2]-1e-6<=r2<=d_[2]+d0+1e-6):f=y
		f=f and l>=e-1
		def _agg(pl,col):
			a=h=i=V
			for g,(l,m,_)in B9(ps):
				b=N(pl,l);c=j(66.25,m)
				if c<=b:continue
				w=P.log(c/b);a+=w;k=[x[col]for x in rw[g*e:(g+1)*e]];ms=C(k)/e;n=C((x-ms)**2 for x in k)/(e-1)/e;h+=w*ms;i+=w*w*n
			d=h/a;f=sq(i)/a;return F(d,5),F(f,5),F(d+3.*f,5)
		m4,s4,u4=_agg(41.5,0);m1,s1,u1=_agg(41.,0);m3,s3,u3=_agg(39.,0);n4=_agg(41.5,1)[2];n1=_agg(41.,1)[2];n3=_agg(39.,1)[2];l4=_agg(41.5,2)[2];ar,au,ah=_agg(44.5,0);an=_agg(44.5,1)[2];ao=_agg(44.5,2)[2];av,aw,ax=_agg(47.5,0)[2],_agg(47.5,1)[2],_agg(47.5,2)[2];h1=e2=f9=f1=uv=u4;mv=m4;p1=PP._ae;p3=PP._a6
	else:
		def _agg(pl,col):
			a=g=h=V
			for k,l,m in ps:
				b=N(pl,k);c=j(66.25,l)
				if c<=b:continue
				w=P.log(c/b);a+=w;i=[d[1][col]for d in m];ms=C(i)/z;n=C((x-ms)**2 for x in i)/(z-1)/z;g+=w*ms;h+=w*w*n
			e=g/a;f=sq(h)/a;return F(e,5),F(f,5),F(e+3.*f,5)
		m4,s4,u4=_agg(41.5,0);m1,s1,u1=_agg(41.,0);m3,s3,u3=_agg(39.,0);n4=_agg(41.5,1)[2];n1=_agg(41.,1)[2];n3=_agg(39.,1)[2];l4=_agg(41.5,2)[2];ar,au,ah=_agg(44.5,0);an=_agg(44.5,1)[2];ao=_agg(44.5,2)[2];av,aw,ax=_agg(47.5,0)[2],_agg(47.5,1)[2],_agg(47.5,2)[2];h1=_agg(41.5,3)[2];e2=_agg(41.5,4)[2];f9=_agg(41.5,5)[2];f1=_agg(41.5,6)[2];mv,_,uv=_agg(41.5,7);p1=_agg(41.,8)[2];p3=_agg(39.,8)[2]
	H,K,b0=((PP._Yu,PP._Yv,PP._Yw)if(h and d6)else(PP._Yr,PP._Ys,PP._Yt)if h else(PP._Yl,PP._Ym,PP._Yn));BH=(PP._XN if d6 else PP._Y9);c4=u4<=H;c1=u1<=K;c3=u3<=b0;al=(ah<=BH)if h else J;d8=A7(ok=_j(a1['ok']and gm==0 and a3==0 and f and c4 and c1 and c3 and al),asm=a1,n_lattices=(2+p)*e,w23_spot_lattices=o,w23_spot_max_kd=l,w23_spot_ok=f,nodes_per_orb=a2,grand_miss=gm,live_drain_fn=a3,emitted_tot=et,emitted_dummy_frac=F(ed/N(1,et),5),empty_nodes=en,z2_hi_frac=F(f3/N(1,f6),5),clat_415_mu=m4,clat_415_se=s4,clat_415_u3=u4,clat_415_bound=H,clat_415_bound_ok=c4,clat_41_mu=m1,clat_41_se=s1,clat_41_u3=u1,clat_41_bound=K,clat_41_bound_ok=c1,clat_39_mu=m3,clat_39_se=s3,clat_39_u3=u3,clat_39_bound=b0,clat_39_bound_ok=c3,clat_415_nols64_u3=n4,clat_41_nols64_u3=n1,clat_39_nols64_u3=n3,clat_415_nolse_u3=l4,clat_445_6625_mu=ar,clat_445_6625_se=au,clat_445_6625_u3=ah,clat_445_6625_nols64_u3=an,clat_445_6625_nolse_u3=ao,clat_445_6625_bound=BH,clat_445_6625_bound_ok=al,clat_475_6625_u3=av,clat_475_6625_nols64_u3=aw,clat_475_6625_nolse_u3=ax,clat_415_no_da_u3=h1,clat_415_no_dl3_u3=e2,clat_415_no_topt_u3=f9,clat_415_da_only_u3=f1,clat_415_v21_mu=mv,clat_415_v21_u3=uv,clat_41_nopp3i_u3=p1,clat_39_nopp3i_u3=p3);ab[ck]=A7(d8);return d8
def _aq(B):return[((v[0]+2*v[2]+2*v[3]+v[5])%3,(v[0]+2*v[1]+2*v[3]+v[4]+2*v[5])%3,(v[0]+2*v[1]+2*v[2]+v[3]+v[4]+v[5])%3,(v[6]+2*v[8]+2*v[9]+v[11])%3,(v[6]+2*v[7]+2*v[9]+v[10]+v[11])%3,(v[6]+2*v[7]+2*v[8]+v[9]+v[10]+v[11])%3)for v in B]
def _m3(a,b,c,d):return g((u==0 and v==0)|(2*(aq[u+a]==0 and aq[v+b]==0))|(4*(aq[u+a+a]==0 and aq[v+b+b]==0))for x in(0,1,2)for y in(0,1,2)for r in(0,1,2)for s in(0,1,2)for u in(aq[x+r*c+s*a],)for v in(aq[y+r*d+s*b],))
def _p2(v,W):
	a=b=0
	for k in A(3):
		w=W[k];x=y=0
		for i in A(6):
			if w>>i&1:x^=v[i]&1;y^=v[6+i]&1
		a|=x<<k;b|=y<<k
	return a|b<<3
def _w27_lll(B,G,lk=0):
	m=D(B);B=[r[:]for r in B];d=[1]+[0]*m;l=[[0]*m for _ in A(m)];o=P.sumprod;f=0;s=A(m)
	def gs(i):
		b=[o(G[a],B[i])for a in s];g=l[i]
		for j in A(i+1):
			u=o(b,B[j]);c=l[j]
			for t in A(j):u=(d[t+1]*u-g[t]*c[t])//d[t]
			if j<i:g[j]=u
			else:d[i+1]=u
	k=N(1,lk)
	while k<m:
		while f<=k:gs(f);f+=1
		for j in A(k-1,-1,-1):
			if 2*p(l[k][j])>d[j+1]:
				q=(2*l[k][j]+d[j+1])//(2*d[j+1])
				if q:
					y,x=B[k],B[j]
					for i in s:y[i]-=q*x[i]
					l[k][j]-=q*d[j+1]
					for t in A(j):l[k][t]-=q*l[j][t]
		if k>lk and 4*d[k+1]*d[k-1]<3*d[k]**2-4*l[k][k-1]**2:
			B[k],B[k-1]=B[k-1],B[k];b,e=l[k],l[k-1]
			for j in A(k-1):b[j],e[j]=e[j],b[j]
			h=b[k-1];n=d[k];c=d[k+1];z=(d[k-1]*c+h*h)//n
			for i in A(k+1,f):
				g=l[i];v,w=g[k-1],g[k]
				g[k-1]=(d[k-1]*w+h*v)//n
				g[k]=(c*v-h*w)//n
			d[k]=z;k=N(k-1,lk+1)
		else:k+=1
	while f<m:gs(f);f+=1
	return B,d,l
_W27LC={}
def _Zc(dp,ds=36,no=12,hb=20261225,w29=y,sp=2):
	import pt_pop as PP;em=PP._Zb(dp);ck=(str(dp),ds,no,hb,w29,sp);cL,cN,cV=(PP._Z9_L,PP._Z9_N,PP._Z9_V)if w29 else(PP._Y8,PP._XH,PP._XI)
	if not w29 and ck in _W27LC:r=A7(_W27LC[ck]);r['ok']=_j(em['ok']and r['grand_miss']==0 and r['u3_ls64']<=cL and r['u3_nols64']<=cN and r['u3_nolse']<=cV);return r
	dt=M.load_data();ws=I._Z9h()if w29 else I._Zh();wF=[(x['wt'],x['W_s'],x['n_strips'])for x in ws['shells']];Em=M._a(dt[EL])[0];G2=[[0]*12 for _ in A(12)]
	for i in A(6):
		for k in A(6):G2[i][k]=1764*I.G[i][k];G2[6+i][6+k]=1000*I.G[i][k]
	R2=n(F(1764.*(309.62 if w29 else 309.5)**2*I._eJ));lR=log2(R2);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];WP=ap();at=am();M3=aq
	def bb(pv,rt,rx,mu,l7,b7c):
		i3=H(3,-1,pv);wv=[C(M._w[i][k]*H(rt,k,pv)for k in A(6))*i3%pv for i in A(6)];cv=wv+[-rx*x%pv for x in wv];si=[1,0,6,7,8,9,10,11];i0=H(cv[1],-1,pv);rc=lambda z:z-pv if z>pv//2 else z;G8=[[G2[i][k]for k in si]for i in si];G8[1][1]+=mu*G2[0][0]
		if l7:
			if not b7c:s7=[1,6,7,8,9,10,11];b7c.append(_w27_lll([[pv]+[0]*6]+[[rc(-cv[x]*i0%pv)]+[1 if k==q else 0 for k in A(1,7)]for q,x in B9(s7[1:],1)],[[G2[i][k]for k in s7]for i in s7])[0])
			Bs=_w27_lll([[r[0],0]+r[1:]for r in b7c[0]]+[[rc(-cv[0]*i0%pv),1,0,0,0,0,0,0]],G8,l7)[0]
		else:Bs=_w27_lll([[pv]+[0]*7]+[[rc(-cv[x]*i0%pv)]+[1 if k==q else 0 for k in A(1,8)]for q,x in B9(si[1:],1)],G8)[0]
		B1=[]
		for r in Bs:
			v=[0]*12
			for q,x in B9(si):v[x]=r[q]
			B1.append(v)
		for x in(2,3,4,5):v=[0]*12;v[1]=rc(-cv[x]*i0%pv);v[x]=1;B1.append(v)
		B1,D1,L1=_w27_lll(B1,G2,4);return B1,D1,L1,[(Vb[12-k]/Vb[12])*2.**(.5*(log2(D1[k])-k*lR))for k in A(1,12)]
	def s4(B1,D1,L1,sd):
		fl=floor;ce=ceil;sq=sqrt;sp_=P.sumprod;B3,B2,S,B0,BR=(5,5,4,4,8)if w29 else PP._Y4;rg=random.Random(sd);bs=[a(D1[k+1])/a(D1[k])for k in A(12)];mf=[[a(L1[i][k])/a(D1[k+1])if i>k else V for k in A(12)]for i in A(12)];iB=[O/sq(bs[k])for k in A(12)];cr=a(R2);Rb=sq(cr)+.5*sq(C(bs[4:12]));i3,i2,i1,i0=[O/bs[k]for k in(3,2,1,0)];T,U,W=bs[3],bs[2],bs[1];e5,e4,e3,e2,e1,e0=mf[3][2],mf[3][1],mf[3][0],mf[2][1],mf[2][0],mf[1][0];w3,w2,w1,w0=[2.**(-b)for b in(B3,B2,S,B0)];dr=cr*2.**(-BR);av=[B1[k][0]for k in A(4)];t,a8,a9,aa=av;Aq=_aq(B1);Pv=[_p2(v,WP)for v in B1];h=[[mf[11-q][k]for q in A(8)]for k in A(12)];a4=[B1[11-q][0]for q in A(8)];a5=[[Aq[11-q][c]for q in A(8)]for c in A(6)];a6=[Pv[11-q]for q in A(8)];s0,s1,s2,s3,ab,s5=Aq[0];j2,j3,j4,j5,j6,j7=Aq[1];j8,j9,k0,k1,k2,k3=Aq[2];k4,k5,k6,k9=_m3(s0,s3,j2,j5),_m3(s1,ab,j3,j6),_m3(s2,s5,j4,j7),at[Pv[0]];a7=Aq[3];ac,af,ag,ah=Pv[3],Pv[2],Pv[1],Pv[0];tt=tm=ms=gt=K=0;fi=fc=sc=sx=dl=dn=V;ga=rg.gauss;ra=rg.random
		while gt<no and K<no*50:
			K+=1;gv=(ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1));rd=Rb*(ra()**.125)/sq(sp_(gv,gv));xh=[];rf=cr;ok=J
			for ik in A(8):
				k=11-ik;cf=-sp_(h[k][:ik],xh)if ik else V;xk=F(cf+gv[ik]*rd*iB[k]);xh.append(xk);d=xk-cf;rf-=d*d*bs[k]
				if rf<=V:ok=y;break
			if not ok:continue
			gt+=1;ai=sp_(a4,xh);c3=-sp_(h[3],xh);c2=-sp_(h[2],xh);c1=-sp_(h[1],xh);c0=-sp_(h[0],xh);aj=[sp_(a5[c],xh)%3 for c in A(6)];X=0
			for q in A(8):
				if xh[q]&1:X^=a6[q]
			ts={};u=0;r3=sq(rf*i3)
			for x3 in A(ce(c3-r3),fl(c3+r3)+1):
				d=x3-c3;r2=rf-d*d*T
				if r2<V:continue
				z2=c2-e5*x3;h2=sq(r2*i2)
				for x2 in A(ce(z2-h2),fl(z2+h2)+1):
					d=x2-z2;r1=r2-d*d*U
					if r1<V:continue
					z1=c1-e4*x3-e2*x2;h1=sq(r1*i1)
					for x1 in A(ce(z1-h1),fl(z1+h1)+1):
						d=x1-z1;r0=r1-d*d*W
						if r0<V:continue
						z0=c0-e3*x3-e1*x2-e0*x1;h0=sq(r0*i0);B=ce(z0-h0);G=fl(z0+h0)
						if B<=G:ts[(x3,x2,x1)]=(B,G);u+=G-B+1
			if not u:continue
			S3=fl(c3);S2=fl(c2-e5*S3);S1=fl(c1-e4*S3-e2*S2);S0=fl(c0-e3*S3-e1*S2-e0*S1);q3,q2,q1,q0=[j((1<<b)-1,n(r*(1<<b)))for r,b in((c3-S3,B3),(c2-e5*S3-S2,B2),(c1-e4*S3-e2*S2-S1,S),(c0-e3*S3-e1*S2-e0*S1-S0,B0))];L3,H3,L2,H2,ar,H1,L0,H0=q3*w3,(q3+1)*w3,q2*w2,(q2+1)*w2,q1*w1,(q1+1)*w1,q0*w0,(q0+1)*w0;rq=ce(rf/dr)*dr;m6=0;an=10**9;ax=-10**9;rn=[];r3=sq(rq*i3);ak=ts.pop
			if not w29:hs=[[0]*17 for _ in A(6)];gc=[{}for _ in A(6)];nr=[0]*6
			for d3 in A(ce(L3-r3),fl(H3+r3)+1):
				Y=V if L3<=d3<=H3 else(L3-d3 if d3<L3 else d3-H3);r2=rq-Y*Y*T
				if r2<V:continue
				x3=S3+d3;l2=L2-e5*d3;h2=H2-e5*d3;z2=sq(r2*i2);a3=x3%3;p3=[(aj[c]+a3*a7[c])%3 for c in A(6)];au=X^(ac if x3&1 else 0);aw=ai+x3*aa;ay=(d3%3)*2
				for d2 in A(ce(l2-z2),fl(h2+z2)+1):
					Z=V if l2<=d2<=h2 else(l2-d2 if d2<l2 else d2-h2);r1=r2-Z*Z*U
					if r1<V:continue
					x2=S2+d2;l1=ar-e4*d3-e2*d2;h1=H1-e4*d3-e2*d2;z1=sq(r1*i1);a1=x2%3;o0=(M3[p3[0]+a1*j8]*3+M3[p3[3]+a1*k1])*9;o3=(M3[p3[1]+a1*j9]*3+M3[p3[4]+a1*k2])*9;o4=(M3[p3[2]+a1*k0]*3+M3[p3[5]+a1*k3])*9;o5=au^(af if x2&1 else 0);m2=d2%3;aB=aw+x2*a9
					for d1 in A(ce(l1-z1),fl(h1+z1)+1):
						a2=V if l1<=d1<=h1 else(l1-d1 if d1<l1 else d1-h1);r0=r1-a2*a2*W
						if r0<V:continue
						l0=L0-e3*d3-e1*d2-e0*d1;h0=H0-e3*d3-e1*d2-e0*d1;z0=sq(r0*i0);u0=ce(l0-z0);v0=fl(h0+z0)
						if u0<=v0:
							x1=S1+d1;xl=S0+u0;o=S0+v0;Lc=o-xl+1
							if not w29:
								ba=aB+x1*a8;v1=ba+xl*t;v2=ba+o*t
								if v1<an:an=v1
								if v2<an:an=v2
								if v1>ax:ax=v1
								if v2>ax:ax=v2
							it=ak((x3,x2,x1),E)
							if it is not E:
								g,f=it
								if xl>g:ms+=(f if f<xl-1 else xl-1)-g+1
								if o<f:ms+=f-(g if g>o+1 else o+1)+1
							f5=(x1%3)*3;f8=xl%3;al,p8,j5=k9[((k4[o0+f5+f8]|k5[o3+f5+f8]|k6[o4+f5+f8])<<6)|(o5^(ag if x1&1 else 0)^(ah if xl&1 else 0))];cn=j5[Lc]if Lc<=16 else Lc//6*p8+j5[Lc%6]
							if cn:
								m6+=cn
								if not w29:
									g3=ay+(d1&1);nr[g3]+=1
									if Lc<=16:hs[g3][Lc]+=1
									else:xk=((m2*9+(d1%3)*3+u0%3)<<10)|j(Lc,1023);gc[g3][xk]=gc[g3].get(xk,0)+1
									rn.append((v1,t,Lc,g3,m2,d1%3,u0%3))
			if ts:ms+=C(f-g+1 for g,f in ts.values())
			tt+=u;tm+=m6
			if w29:fi+=O;dl+=ce(m6/7.);continue
			az,aA=[C(ae(hs[k],nr[k],gc[k],u_,1.,v_,1.,v_)for k in A(6)if nr[k])for u_,v_ in((3.,2.6),(6.,5.2))];ao=ax-an;l=p=E;s=E
			for wt,Ws,ns in wF:
				e=N(V,O-ao/a(Ws))if ns>1 else O
				if e>V:fi+=wt*e;dl+=wt*e*az;dn+=wt*e*aA
				if e<O:
					wc=wt*(O-e)
					if l is E:
						by={};s=set()
						def ad(s_,g3,sl,m2,m1,m0):
							s.add(s_);ky=(s_,g3);e_=by.get(ky)
							if e_ is E:
								h_=[0]*17;g_={}
								if sl<=16:h_[sl]=1
								else:g_[((m2*9+m1*3+m0)<<10)|j(sl,1023)]=1
								by[ky]=[h_,g_,1]
							else:
								if sl<=16:e_[0][sl]+=1
								else:xk=((m2*9+m1*3+m0)<<10)|j(sl,1023);g_=e_[1];g_[xk]=g_.get(xk,0)+1
								e_[2]+=1
						for a0,sa,Lc,g3,m2,m1,m0 in rn:
							if sa==0 or a0>>3==(a0+(Lc-1)*sa)>>3:ad(a0>>3,g3,Lc,m2,m1,m0)
							else:
								kc=0
								while kc<Lc:ca=a0+kc*sa;s_=ca>>3;ke=j(Lc,kc+(((s_+1)*8-1-ca)//sa if sa>0 else(ca-s_*8)//(-sa))+1);ad(s_,g3,ke-kc,m2,m1,(m0+kc)%3);kc=ke
						l=p=V
						for h_,g_,n_ in by.values():
							if not g_ and n_<=3:l+=1.;p+=4.
							else:l+=ae(h_,n_,g_,3.,1.,2.6,1.,2.6);p+=ae(h_,n_,g_,6.,1.,5.2,1.,5.2)
					dg=Ws//8;nt=j(ns,D({s_//dg for s_ in s}));fc+=wc;sc+=wc*nt;sx+=wc*N(0,D(s)-nt);dl+=wc*l;dn+=wc*p
		t_=N(1,tt);return ms,tm/t_,fi/t_,fc/t_,sc/t_,sx/t_,dl/t_,dn/t_
	if w29:
		w9=dt['w29_slab'];rw=w9['rows'];lo0=w9['lo0'];rc_=dt['w23_clat']['rows'];ndc=dt['w23_clat']['nd'];pbc=[(39.,41.),(41.,41.5)]+[(41.5+s*(25./24),41.5+(s+1)*(25./24))for s in A(24)];cands=[(0,4),(0,16),(0,64),(0,256),(0,1024),(1,4),(1,16),(1,64),(1,256),(2,4),(2,16),(2,64),(2,256),(3,16),(3,64),(4,16)];st=g((lo0+i,lo0+i+1,3.8,4.18,6.6)for i in A(8))
	else:cands=[(0,16),(0,64),(0,256),(1,16),(2,16)];st=((40.5,41.5,3.844,4.203,6.673),(41.5,42.5,3.796,4.157,6.589),(42.5,43.5,3.796,4.157,6.589),(43.5,44.5,3.837,4.208,6.656))
	def rs(si):
		lo,hi,el,en,ev=st[si];Li,Hi=n(2.**lo)|1,n(2.**hi)|1;xl,xn,xv=[],[],[];gm=n8=0;mm=J
		if w29:
			md=lo+.5
			for ci,(a_,b_)in B9(pbc):
				if a_<=md<b_:el,en,ev=g(C(rc_[ci*ndc+k_][c_]for k_ in A(ndc))/ndc for c_ in A(3));break
			ks=A(ds)if sp>=ds else([0,F((si+1)*(ds-1)/9.)]if sp==2 else[F(i*(ds-1)/N(1,sp-1))for i in A(sp)])
		else:ks=A(ds)
		for kd in ks:
			_,pv,_,rx,_,_,_=KT(hb,si+140,kd,Li,(Hi-Li)//2+1,Em,lll=y);rt=KT._last_rt;bl,bn,bv=el,en,ev;us=y;b7c=[]
			for l7,mu in cands:
				B8,D8,L8,Z8=bb(pv,rt,rx,mu,l7,b7c);ms,m6,fi,fc,sc,sx,dl,dn=s4(B8,D8,L8,92000+si*50+kd);gm+=ms;z4=C(Z8[4:11]);z5=C(Z8[5:11]);ul=29.4*Z8[3]+27.3*Z8[4]+1.0005*(18.9945*z4+17.325*z5);un=33.6*Z8[3]+30.45*Z8[4]+1.0005*(22.1445*z4+17.325*z5)
				if w29:cl=ul+15.75*fi+2.1*m6+3.15*dl;cn=un+15.75*fi+2.1*m6+6.30*dl;cv=un+15.75*fi+4.2*m6+6.30*dl
				else:oh=24.*fi+22.1*fc+26.6*sc+3.2*sx;cl=ul+oh+2.1*m6+1.05*dl;cn=un+oh+2.1*m6+1.05*dn;cv=un+oh+4.2*m6+1.05*dn
				if cl<bl:bl=cl;us=J
				bn=j(bn,cn);bv=j(bv,cv)
			if w29:r0,r1,r2=rw[si*ds+kd];mm&=_j(r0-w9['step']-1e-4<=bl<=r0+1e-4 and r1-w9['s1']-1e-4<=bn<=r1+1e-4 and r2-w9['s2']-1e-4<=bv<=r2+1e-4)
			n8+=us;xl.append(bl);xn.append(bn);xv.append(bv)
		return si,gm,n8,xl,xn,xv,mm
	rr=[rs(si)for si in A(D(st))];gm=n8=0;mm=J;wt=ml=vl=mn=vn=mv=vv=V
	for si,g_,n_,xl,xn,xv,m_ in rr:
		gm+=g_;n8+=n_;mm&=m_;w=P.log(st[si][1]/st[si][0]);wt+=w
		src=((g(x[0]for x in rw[si*ds:(si+1)*ds]),0),(g(x[1]for x in rw[si*ds:(si+1)*ds]),1),(g(x[2]for x in rw[si*ds:(si+1)*ds]),2))if w29 else((xl,0),(xn,1),(xv,2))
		for m,fl in src:
			m_=C(m)/D(m);v_=C((x-m_)**2 for x in m)/(D(m)-1)/D(m)
			if fl==0:ml+=w*m_;vl+=w*w*v_
			elif fl==1:mn+=w*m_;vn+=w*w*v_
			else:mv+=w*m_;vv+=w*w*v_
	L,Q,R=F(ml/wt+3.*sqrt(vl)/wt,5),F(mn/wt+3.*sqrt(vn)/wt,5),F(mv/wt+3.*sqrt(vv)/wt,5)
	if w29:
		u_=I._Yb;gi=I.mm(u_,I.mm(I.AN(I.G),I.L(u_)));mx=I.AN(gi);gi2=[a(I.AN([[mx[i][j_]for j_ in A(2)]for i in A(2)])[i][i])for i in A(2)];sg0,sg1=sqrt(gi2[0]),sqrt(gi2[1]);mo3=I.AN([[gi[i][j_]for j_ in A(3,6)]for i in A(3,6)]);c3o=I.c(mo3);Af=[[z(mx[i][j_])for j_ in A(6)]for i in A(6)];df=[z(0)]*6;uf=[[z(0)]*6 for _ in A(6)]
		for i in A(6):
			df[i]=Af[i][i]
			for j_ in A(i+1,6):uf[i][j_]=Af[i][j_]/df[i]
			for r_ in A(i+1,6):
				for c_ in A(i+1,6):Af[r_][c_]-=Af[r_][i]*Af[i][c_]/df[i]
		sd2=sqrt(a(df[2]));Rf=a(z(1764,1000)*z(I._eJ,1)*z(92,1));stp=sqrt(Rf)/4096.;h3e=a(c3o.h)+stp+.5*sd2;sbh=_j(ws['h3e0']>=ws['h3o']+sqrt(ws['Rf0'])/4096.+.5*ws['sd2']-.05 and h3e>=a(c3o.h)+stp+.5*sd2-1e-6);Rp3=(sqrt(Rf)+h3e)**2;I3=lambda p_:(4.*P.pi/3./sqrt(a(I.det(mo3))))*(Rp3**(1.5+p_))*1.5*P.gamma(1.5)*P.gamma(p_+1.)/P.gamma(2.5+p_);c2_,c1_,c0_=4.*sg0*sg1,6.*(sg0+sg1),9.;cs1=C(1.-(b_/32.)**2 for b_ in A(32))/32.;csh=C(sqrt(1.-(b_/32.)**2)for b_ in A(32))/32.;ub=((ceil((2./sd2*cs1*c2_)*I3(1.5)+(2./sd2*csh*c1_+c2_)*I3(1.)+(2./sd2*c0_+c1_)*I3(.5)+c0_*I3(0.))+63)//64)*64;dff=[a(df[i])for i in A(6)];uff=[[a(uf[i][j_])for j_ in A(6)]for i in A(6)];ex=bd=0;r5=sqrt(Rf/dff[5])
		for x5 in A(ceil(-r5),floor(r5)+1):
			rs5=Rf-dff[5]*x5*x5
			if rs5<V:continue
			c4=-uff[4][5]*x5;r4=sqrt(rs5/dff[4])
			for x4 in A(ceil(c4-r4),floor(c4+r4)+1):
				rs4=rs5-dff[4]*(x4-c4)**2
				if rs4<V:continue
				c3=-uff[3][4]*x4-uff[3][5]*x5;r3=sqrt(rs4/dff[3])
				for x3 in A(ceil(c3-r3),floor(c3+r3)+1):
					rs3=rs4-dff[3]*(x3-c3)**2
					if rs3<V:continue
					r3p=(j(4096,ceil(sqrt(rs3)/stp))*stp+.5*sd2)**2;r2p=sqrt(r3p/dff[2]);c2=-uff[2][3]*x3-uff[2][4]*x4-uff[2][5]*x5;ic2=floor(c2+.5)
					for x2 in A(ceil(ic2-r2p),floor(ic2+r2p)+1):
						rt_=rs3-dff[2]*(x2-c2)**2;rk=r3p*(1.-(j(31,n(p(x2-ic2)/N(1e-9,r2p)*32.))/32.)**2)
						if rt_>=V and rk<rt_-1e-9:bd+=1
						ex+=(2*(n(sqrt(rk*gi2[0]))+1)+1)*(2*(n(sqrt(rk*gi2[1]))+1)+1)
		return A7(ok=_j(em['ok']and em['fastpush_ok']and w9['sha_ok']and ws['ok']and sbh and bd==0 and ub>=ex and gm==0 and mm and L<=cL and Q<=cN and R<=cV),sha_ok=w9['sha_ok'],fastpush_ok=em['fastpush_ok'],kband_pt_ok=_j(sbh and bd==0 and ub>=ex),kband_ub_ex=F(ub/ex,3),spot_lat=8*j(sp,ds),grand_miss=gm,row_match=mm,mu_ls64=F(ml/wt,5),u3_ls64=L,cap_ls64=cL,u3_nols64=Q,cap_nols64=cN,u3_nolse=R,cap_nolse=cV,max_node_log2=ws['max_node_log2'],ns=ws['n_strips'],W_s=ws['W_s'])
	r=A7(ok=_j(em['ok']and gm==0 and L<=cL and Q<=cN and R<=cV),n_lattices=4*ds,o4_nodes=4*ds*no,grand_miss=gm,pct_8d=F(100.*n8/(4*ds),1),mu_ls64=F(ml/wt,5),u3_ls64=L,cap_ls64=cL,u3_nols64=Q,cap_nols64=cN,u3_nolse=R,cap_nolse=cV,W_s=ws['W_s'],max_node_log2=ws['max_node_log2'],asm_emu=em);_W27LC[ck]=A7(r);return r
def _Z9s(dp,sp=2,hb=20261225):return _Zc(dp,96,16,hb,J,sp)
