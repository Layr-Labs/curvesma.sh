_Y0='clat_445_6625_bound_ok'
_i=divmod;_j=bool
_b='clat_415_bound_ok';_c='clat_41_bound_ok';_e='clat_39_bound_ok';_h='ascii'
_A='PRICE_CAND';q=None;k=map;V=.0;t=tuple;Bs='emit9_step1';DT='chord_enter';DU='max_sa';EM='div_err';EL='t4_geom';T='top_%d';Bt='maxb';Bu='maxb2';Bw='lvs';Bx='wheel_disp4';By=bytearray;AO=list;B9=enumerate;AP=OverflowError;A7=dict;y=False;A0=zip;s=V;p=abs;n=int;j=min;h=any;g=t;a=float;J=True;O=1.;N=max;H=pow;F=round;E=q;D=len;C=sum;A=range;import math as P,random,struct as BB,stor_bound as I;Mt=[24,71,64,92,71,69,67,65,63,61,59,92];Je=A7(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2);ai=1<<39;ah=n(2.**66.5);_aI=84.28;ON=[[A/I._eJ for A in A]for A in I.G]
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
		nx_=not e(r'\b[xw]18\b',src);na_=not e(r'\badrp\b|\bgot\b',src,re.I);ns_=J
		for ln in src.splitlines():
			ln=ln.split('//',1)[0]
			for st in ln.split(';'):
				st=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',st).strip()
				if not st or st.startswith('.'):continue
				tk=st.split(E,1)
				if D(tk)>1 and e(r'(?<![\\A-Za-z0-9_])[vqdszh][0-9]+\b',tk[1]):ns_=y
		lp=rf(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',src);return nx_,na_,ns_,all(not(n(d)<=n(b)<=n(d)+7)for(d,b)in lp),D(lp)
	nx,na,ns,j,T=_cf(v);j=j and T>=4;i={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',v,g)};sy=all(s in v for s in'b15_c3_build_b0row_ls64 w15_e8_owner_drain w20_s2_upper_level_loop_pb_batch w20_polx_init_p2_ring w21_polx_t6_get_stub_ptr _w20_srt_leaf_198_asm _w20_srt_leaf_383_asm _w20_srt_leaf_472_asm'.split());wr=rf(r'W22_DL3_FAST\s+(\w+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)',v);ts=set();c=0;K=D(wr)>=14
	for nm,c2,c1,c0,cr,nb in wr:
		b2,b1,b0,br=32-n(c2),32-n(c1),32-n(c0),38-n(cr)
		if n(nb)!=b2+b1+b0+br or(br+1)+b0+b1+b2>32 or nm not in(f'w22_dl3_fast_{b2}{b1}{b0}_{br}','w22_dl3_fast_8k'):K=y
		ts.add((b2,b1,b0,br))
		if n(nb)>c:c=n(nb)
	K=K and set(PP.W22_G_CFGS_OPT).issubset(ts);e0=(1<<c)if c>0 else 0;b4=(1<<(c+1))if c>0 else 0;b7=K and c<=29 and(b4*1032<=I.A8);mu=e(r'\.Lw20um:(.*?)\.Lw20us:',v,g);nu,lu=aa(mu.group(1)if mu else'');uu=F((nu-1.+.09)*1.05,4);ul=F((nu-3.+.5)*1.05,4);b8=F((nu-1.+3.*N(1,lu)+.09)*1.05,4);L,o=aa(i.get('W22_END',''));o=N(1,o);q,_=aa(i.get('W22_LEAF',''));q=N(0,q-1);P=e(r'\.L_\\pb\\\(\)_mp:(.*?)\.L_\\pb\\\(\)_c001:',i.get('W22_DL3_FAST',''),g);l,e4=aa(P.group(1)if P else'');l=N(0,l-1);ar=.955*(l+.5+q+L)+.045*46.;lt=N(1,o+e4);ad=F(ar*1.05,4);c5=F((ar+3.*lt)*1.05,4);bd=31.5;e6=F(31.5+3.*o*1.05,4);H=all('x22'not in i.get(k,'')and'x30'not in i.get(k,'')for k in('WE1','WE5'));X=N(aa(i.get(k,''))[0]for k in('WE0','WK1','WK2','WK3'));d4,e1=aa(i.get('WTL0_A',''));e3,c8=aa(i.get('WTL0_B',''));x=N(d4,e3);c9=x+3*N(1,e1,c8);a6=2 if('WLT4_L'in i and'WTL04_A'in i)else 99
	def _t6(mn,nc):
		b_=i.get(mn,'')
		if not b_:return 99,99
		ne=D(rf(r'\bWE0\b',b_));nl=D(rf(r'\bLD64_[02]\b',b_));nt,_=aa(b_);d_=nt-ne;return(d_ if ne==nc else 99),(d_+3*nl if ne==nc else 99)
	c6,c7=_t6('W21_T6_DAG_BODY',6);a7,b6=_t6('W21_T6_END_BODY',6);t,w=_t6('W21_T11_END_BODY',11);M,_=_t6('W21_T3_END_BODY',3);t6=_j(c6==4 and a7==2 and t==4 and M==1);Z=e(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',v,g);h=Z.group(1)if Z else'';dr=_j(h and'.rept 256'in h and('LD64_0'in h or'ld64b'in h)and'staddb'in h);d0,a1,d9=1.254,1.257,.375;z=lambda f:(p.parent/f).read_text(encoding=_h);a,A,B=z('kernels_pt.s'),z('kernels_w11_cof_b15.s'),z('kernels_w11_s4.s');px,pa,d8,f0,_=_cf(a);cx,c3,d5,d2,_=_cf(A);sx,sa,e5,d1,_=_cf(B);pm={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',a,g)};a3,d3=aa(pm.get('W21_T8F',''));S,e2=aa(pm.get('W21_T8R',''));Y=N(a3,S)/8.+.07;a0=F(Y*1.05,4);O=F((Y+3.*N(2,d3,e2)/8.+3./64.)*1.05,4);t8=_j('w21_b15_build_batch_fwd_ls64'in a and'w21_b15_build_batch_rev_ls64'in a and a3==11 and S==11 and a0<=PP.W21_B15_BLD and O<=PP.W21_B15_BLD_NOLS64);r=e(r'\.Lpf_b64:(.*?)\.Lpf_b8:',a,g);u,_=aa(r.group(1)if r else'');C=D(rf(r'\bST64_0\b',r.group(1)if r else''));Q=e(r'\.Lcq_loop:(.*?)\.Lcq_skip:',a,g);a2=Q.group(1)if Q else'';U,_=aa(a2);R=_j('w21_pt_build_rem3_fill_ls64_asm'in a and'w21_pt_build_cost_q38_batch_asm'in a and u==18 and C==8 and 14<=U<=22 and not e(r'\b[us]div\b|\bfsqrt\b',a2)and'A8 w27_norm_f_ls64_asm'in z('kernels_w23.s')and'A8 w27_norm_g_split_ls64_asm'in z('kernels_w23.s'));a8=all(s in z('kernels_w27.s')for s in'w26_b15_unfold_z12_1span_dir_asm w26_b15_unfold_z12_2span_dir_asm w26_b15_unfold_z3_all1_dir_asm w26_b15_unfold_z3_r0_2s_dir_asm w26_b15_unfold_z3_r2_2s_dir_asm'.split());a9=all(s in B for s in'w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr'.split());G=e(r'_w22_crt14_priv2x30_u384_ls64_asm:(.*?)\.Lw22c_ret:',a,g);cb=G.group(1)if G else'';V=e(r'\.Lw22c_p:(.*?)b\.ne \.Lw22c_p',cb,g);b5=e(r'\.Lw22c_w:(.*?)\.Lw22c_p:',cb,g);a5=e(r'b\.ne \.Lw22c_p(.*?)b\.ne \.Lw22c_w',cb,g);d6,c4=aa((V.group(1)+'b.ne .Lw22c_p')if V else'');e9,e7=aa(b5.group(1)if b5 else'');e8,d7=aa((a5.group(1)+'b.ne .Lw22c_w')if a5 else'');co=e9+14*d6+e8;cl=e7+14*c4+d7;b3=F(co*1.05,2);W=F((co+3*cl)*1.05,2);a4=_j(cb and cl==58 and 600<=co<=700 and b3<=PP.W22_G14_CRT and W<=PP.W22_G14_CRT_NOLS64);b9=_j(px and pa and d8 and f0 and cx and c3 and d5 and d2 and sx and sa and e5 and d1 and t8 and R and a8 and a9 and a4);ok=_j(nx and na and ns and j and sy and b7 and H and dr and t6 and b9 and x==3 and X==4 and a6==2 and 23.70<=ad<=24.5 and ar>=.955*(l+.5+q+L)+.045*46.-1e-9 and uu<=21.2);return A7(ok=ok,dmr_sha256=sh[:16],no_x18=nx,no_adrp=na,no_simd=ns,no_ls64_overlap=j,ls64_ops_checked=T,syms_ok=sy,wt_ok=K,we1_ok=H,cells_ok=b7,max_nb=c,max_cells_mir=e0,max_cells_unmir=b4,dr_ok=dr,t6_ok=t6,t8_ok=t8,pt_rem3_ok=R,b15u_ok=a8,s4_20_ok=a9,crt14_ok=a4,crt14_ops=co,crt14_ls64=cl,crt14_billed=b3,crt14_nols64=W,t8_ls64=a0,t8_nols64=O,a_dl3=ad,a_dl3_nols64=c5,b_dl3=bd,b_dl3_nols64=e6,u_up=uu,u_up_nols64=b8,ul_up=ul,pp3i_emit=X,pp3i_pkt=x,pp3i_pkt_nols64=c9,t4_oh=a6,c6=c6,c6_nols64=c7,c6e=a7,c6e_nols64=b6,c11e=t,c11e_nols64=w,c3e=M,dr_lo=d0,dr_hi=a1,dr_nols64_add=d9,rem3_b64_ops=u,cost_q38_ops=U)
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
	if _AT is E:a=g((al,al.bit_count(),g((L//6)*al.bit_count()+(al&((1<<(L%6))-1)).bit_count()for L in A(17)))for al in A(64));_AT=g(g(a[C(1<<j for j in A(6)if not((cm>>(j%3))&1)and((ps^(p0 if(j&1)else 0))!=0))]for cm in A(8)for ps in A(64))for p0 in A(64))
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
def ak(af,ad,sr,aa,ag,st,ab=E,cw=E):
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
		cL=f=b8=G=z=0;hs=[0]*17;gc={};v=K;bg=bc.get;gg=gc.get;dg=dc.get;g7d={};g8d={}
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
									if cw is not E:
										_cd,_lk,_u0,_u1,_u2,_wF=cw;_gk=(t,D)if _lk==1 else((t,)if _lk==2 else 0)
										if _cd==7:g7d[_gk]=g7d.get(_gk,0)+C
										elif _cd==8:
											_ba=b7[0]+t*_u2+D*_u1;_ls=g8d.setdefault(_gk,[])
											if _u0==0:_ls.append((_ba,C))
											else:
												for _so in R_(b):
													if(al>>(_so%6))&1:_ls.append((_ba+(a+_so)*_u0,1))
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
		if cw is not E:
			_cd,_lk,_u0,_u1,_u2,_wF=cw;j0=ac(hs,f,gc,ab[1],J)if ab else a8(hs,f,gc,PN,TO+3.,i6,g5,c3)
			if _cd==0:_el,_en,_ev=EI*G,EI*G,(EI+2.)*G
			elif _cd==7:_el,_en,_ev=sum(_w29_ce(c,0)for c in g7d.values()),sum(_w29_ce(c,1)for c in g7d.values()),sum(_w29_ce(c,2)for c in g7d.values())
			else:_el,_en,_ev=_w29_8c(g8d,_wF)
			g8+=g3+_el+dp*d8;d9+=j0+_en+(dp+k3)*d8;d3+=g3+_ev+(dp+2.)*d8;sL+=tL
		else:
			if sr:et+=G;ed+=z;j0=ac(hs,f,gc,ab[1],J)if ab else a8(hs,f,gc,PN,TO+3.,i6,g5,c3);d9+=v-(cv-j0)-dp*z+k3*d8
			bd=v-(cv-g3)-dp*z;g8+=bd;f5+=v-(cv-g3);d3+=bd+2.*G+2.*d8;e3+=v;sL+=tL
		if aa:
			if b4<tL:gm+=(tL-b4)
			c5=(3.*p+(O_ if(p&1)==0 else K))if p>0 else K;S=a8(h2,p,a1,PO,TO,C6,g7,g2);f4+=M-(c5-S)-dp*f3;c8+=M-(c5-S);f6+=M
	R=N_(1,sL);r1=(U+g8/R,U+d9/R,U+d3/R,U+f5/R,U+e3/R);c6=(gm,zt,zh,en,et,ed,fn);return(r1,(U+f4/R,K,K,U+c8/R,U+f6/R),c6)if aa else(r1,E_,c6)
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
	m=D(B);B=[r[:]for r in B];d=[1]+[0]*m;l=[[0]*m for _ in A(m)];sp=P.sumprod;gv=0;rm=A(m)
	def gs(i):
		bi=[sp(G[a],B[i])for a in rm];li=l[i]
		for j in A(i+1):
			u=sp(bi,B[j]);lj=l[j]
			for t in A(j):u=(d[t+1]*u-li[t]*lj[t])//d[t]
			if j<i:li[j]=u
			else:d[i+1]=u
	k=N(1,lk)
	while k<m:
		while gv<=k:gs(gv);gv+=1
		for j in A(k-1,-1,-1):
			if 2*p(l[k][j])>d[j+1]:
				q=(2*l[k][j]+d[j+1])//(2*d[j+1])
				if q:
					bk,bj=B[k],B[j]
					for i in rm:bk[i]-=q*bj[i]
					l[k][j]-=q*d[j+1]
					for t in A(j):l[k][t]-=q*l[j][t]
		if k>lk and 4*d[k+1]*d[k-1]<3*d[k]**2-4*l[k][k-1]**2:
			B[k],B[k-1]=B[k-1],B[k];lk_,lk1=l[k],l[k-1]
			for j in A(k-1):lk_[j],lk1[j]=lk1[j],lk_[j]
			lm=lk_[k-1];dk=d[k];dk1=d[k+1];bn=(d[k-1]*dk1+lm*lm)//dk
			for i in A(k+1,gv):
				li=l[i];t0,t1=li[k-1],li[k]
				li[k-1]=(d[k-1]*t1+lm*t0)//dk
				li[k]=(dk1*t0-lm*t1)//dk
			d[k]=bn;k=N(k-1,lk+1)
		else:k+=1
	while gv<m:gs(gv);gv+=1
	return B,d,l
_W27LC={}
def verify_w27_slab8d_live(dp,ds=36,no=12,hb=20261225):
	import pt_pop as PP,os,json as _js;em=PP.w27_verify_slab8d_asm_emu(dp);ck=(str(dp),ds,no,hb);cL,cN,cV=PP.W27_CLAT_LO,PP.W27_CLAT_LO_NOLS64,PP.W27_CLAT_LO_NOLSE
	if ck in _W27LC:r=A7(_W27LC[ck]);r['ok']=_j(em['ok']and r['grand_miss']==0 and r['u3_ls64']<=cL and r['u3_nols64']<=cN and r['u3_nolse']<=cV);return r
	ws=I.w27_slab8d_shells();wF=[(x['wt'],x['W_s'],x['n_strips'])for x in ws['shells']];Em=M._a(M.load_data()[EL])[0];G2=[[0]*12 for _ in A(12)]
	for i in A(6):
		for k in A(6):G2[i][k]=1764*I.G[i][k];G2[6+i][6+k]=1000*I.G[i][k]
	R2=n(F(1764.*309.0**2*I._eJ));lR=log2(R2);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];WP=ap();at=am();M3=aq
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
		fl=floor;ce=ceil;sq=sqrt;sp=P.sumprod;B3,B2,B1_,B0,BR=PP.W27_POLX4D_CFG;rg=random.Random(sd);bs=[a(D1[k+1])/a(D1[k])for k in A(12)];mf=[[a(L1[i][k])/a(D1[k+1])if i>k else V for k in A(12)]for i in A(12)];iB=[O/sq(bs[k])for k in A(12)];cr=a(R2);Rb=sq(cr)+.5*sq(C(bs[4:12]));i3,i2,i1,i0=[O/bs[k]for k in(3,2,1,0)];b3_,b2_,b1_=bs[3],bs[2],bs[1];e5,e4,e3,e2,e1,e0=mf[3][2],mf[3][1],mf[3][0],mf[2][1],mf[2][0],mf[1][0];w3,w2,w1,w0=[2.**(-b)for b in(B3,B2,B1_,B0)];dr=cr*2.**(-BR);av=[B1[k][0]for k in A(4)];av0,av1,av2,av3=av;Aq=_aq(B1);Pv=[_p2(v,WP)for v in B1];mf_r=[[mf[11-q][k]for q in A(8)]for k in A(12)];b1_0=[B1[11-q][0]for q in A(8)];aq_r=[[Aq[11-q][c]for q in A(8)]for c in A(6)];pv_r=[Pv[11-q]for q in A(8)];s0,s1,s2,s3,s4_,s5=Aq[0];j2,j3,j4,j5,j6,j7=Aq[1];j8,j9,k0,k1,k2,k3=Aq[2];k4,k5,k6,k9=_m3(s0,s3,j2,j5),_m3(s1,s4_,j3,j6),_m3(s2,s5,j4,j7),at[Pv[0]];aq3=Aq[3];pv3,pv2,pv1,pv0=Pv[3],Pv[2],Pv[1],Pv[0];tt=tm=ms=gt=at_=0;fi=fc=sc=sx=dl=dn=V;ga=rg.gauss;ra=rg.random
		while gt<no and at_<no*50:
			at_+=1;gv=(ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1),ga(0,1));rd=Rb*(ra()**.125)/sq(sp(gv,gv));xh=[];rf=cr;ok=J
			for ik in A(8):
				k=11-ik;cf=-sp(mf_r[k][:ik],xh)if ik else V;xk=F(cf+gv[ik]*rd*iB[k]);xh.append(xk);df_=xk-cf;rf-=df_*df_*bs[k]
				if rf<=V:ok=y;break
			if not ok:continue
			gt+=1;ab_=sp(b1_0,xh);c3=-sp(mf_r[3],xh);c2=-sp(mf_r[2],xh);c1=-sp(mf_r[1],xh);c0=-sp(mf_r[0],xh);p3o=[sp(aq_r[c],xh)%3 for c in A(6)];p2o=0
			for q in A(8):
				if xh[q]&1:p2o^=pv_r[q]
			ts={};tcnt=0;r3=sq(rf*i3)
			for x3 in A(ce(c3-r3),fl(c3+r3)+1):
				df_=x3-c3;r2=rf-df_*df_*b3_
				if r2<V:continue
				z2=c2-e5*x3;h2=sq(r2*i2)
				for x2 in A(ce(z2-h2),fl(z2+h2)+1):
					df_=x2-z2;r1=r2-df_*df_*b2_
					if r1<V:continue
					z1=c1-e4*x3-e2*x2;h1=sq(r1*i1)
					for x1 in A(ce(z1-h1),fl(z1+h1)+1):
						df_=x1-z1;r0=r1-df_*df_*b1_
						if r0<V:continue
						z0=c0-e3*x3-e1*x2-e0*x1;h0=sq(r0*i0);l0_=ce(z0-h0);h0_=fl(z0+h0)
						if l0_<=h0_:ts[(x3,x2,x1)]=(l0_,h0_);tcnt+=h0_-l0_+1
			if not tcnt:continue
			S3=fl(c3);S2=fl(c2-e5*S3);S1=fl(c1-e4*S3-e2*S2);S0=fl(c0-e3*S3-e1*S2-e0*S1);q3,q2,q1,q0=[j((1<<b)-1,n(r*(1<<b)))for r,b in((c3-S3,B3),(c2-e5*S3-S2,B2),(c1-e4*S3-e2*S2-S1,B1_),(c0-e3*S3-e1*S2-e0*S1-S0,B0))];L3,H3,L2,H2,L1_,H1,L0,H0=q3*w3,(q3+1)*w3,q2*w2,(q2+1)*w2,q1*w1,(q1+1)*w1,q0*w0,(q0+1)*w0;rq=ce(rf/dr)*dr;hs=[[0]*17 for _ in A(6)];gc=[{}for _ in A(6)];nr=[0]*6;m6=0;an=10**9;ax=-10**9;rn=[];r3=sq(rq*i3);tpop=ts.pop
			for d3 in A(ce(L3-r3),fl(H3+r3)+1):
				ds3=V if L3<=d3<=H3 else(L3-d3 if d3<L3 else d3-H3);r2=rq-ds3*ds3*b3_
				if r2<V:continue
				x3=S3+d3;l2=L2-e5*d3;h2=H2-e5*d3;z2=sq(r2*i2);a3=x3%3;p3=[(p3o[c]+a3*aq3[c])%3 for c in A(6)];p23=p2o^(pv3 if x3&1 else 0);ba3=ab_+x3*av3;g3b=(d3%3)*2
				for d2 in A(ce(l2-z2),fl(h2+z2)+1):
					ds2=V if l2<=d2<=h2 else(l2-d2 if d2<l2 else d2-h2);r1=r2-ds2*ds2*b2_
					if r1<V:continue
					x2=S2+d2;l1=L1_-e4*d3-e2*d2;h1=H1-e4*d3-e2*d2;z1=sq(r1*i1);a1=x2%3;o0=(M3[p3[0]+a1*j8]*3+M3[p3[3]+a1*k1])*9;o3=(M3[p3[1]+a1*j9]*3+M3[p3[4]+a1*k2])*9;o4=(M3[p3[2]+a1*k0]*3+M3[p3[5]+a1*k3])*9;o5=p23^(pv2 if x2&1 else 0);m2=d2%3;ba2=ba3+x2*av2
					for d1 in A(ce(l1-z1),fl(h1+z1)+1):
						ds1=V if l1<=d1<=h1 else(l1-d1 if d1<l1 else d1-h1);r0=r1-ds1*ds1*b1_
						if r0<V:continue
						l0=L0-e3*d3-e1*d2-e0*d1;h0=H0-e3*d3-e1*d2-e0*d1;z0=sq(r0*i0);u0=ce(l0-z0);v0=fl(h0+z0)
						if u0<=v0:
							x1=S1+d1;xl=S0+u0;xh0=S0+v0;Lc=xh0-xl+1;ba=ba2+x1*av1;v1=ba+xl*av0;v2=ba+xh0*av0
							if v1<an:an=v1
							if v2<an:an=v2
							if v1>ax:ax=v1
							if v2>ax:ax=v2
							it=tpop((x3,x2,x1),E)
							if it is not E:
								tlo,thi=it
								if xl>tlo:ms+=(thi if thi<xl-1 else xl-1)-tlo+1
								if xh0<thi:ms+=thi-(tlo if tlo>xh0+1 else xh0+1)+1
							f5=(x1%3)*3;f8=xl%3;al,p8,j5=k9[((k4[o0+f5+f8]|k5[o3+f5+f8]|k6[o4+f5+f8])<<6)|(o5^(pv1 if x1&1 else 0)^(pv0 if xl&1 else 0))];cn=j5[Lc]if Lc<=16 else Lc//6*p8+j5[Lc%6]
							if cn:
								m6+=cn;g3=g3b+(d1&1);nr[g3]+=1
								if Lc<=16:hs[g3][Lc]+=1
								else:xk=((m2*9+(d1%3)*3+u0%3)<<10)|j(Lc,1023);gc[g3][xk]=gc[g3].get(xk,0)+1
								rn.append((v1,av0,Lc,g3,m2,d1%3,u0%3))
			if ts:ms+=C(thi-tlo+1 for tlo,thi in ts.values())
			tt+=tcnt;tm+=m6;dil,din=[C(ae(hs[k],nr[k],gc[k],u_,1.,v_,1.,v_)for k in A(6)if nr[k])for u_,v_ in((3.,2.6),(6.,5.2))];sp_=ax-an;dcl=dcn=E;ss_=E
			for wt,Ws,ns in wF:
				pi_=N(V,O-sp_/a(Ws))if ns>1 else O
				if pi_>V:fi+=wt*pi_;dl+=wt*pi_*dil;dn+=wt*pi_*din
				if pi_<O:
					wc=wt*(O-pi_)
					if dcl is E:
						by={};ss_=set()
						def ad(s_,g3,sl,m2,m1,m0):
							ss_.add(s_);ky=(s_,g3);e_=by.get(ky)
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
						dcl=dcn=V
						for h_,g_,n_ in by.values():
							if not g_ and n_<=3:dcl+=1.;dcn+=4.
							else:dcl+=ae(h_,n_,g_,3.,1.,2.6,1.,2.6);dcn+=ae(h_,n_,g_,6.,1.,5.2,1.,5.2)
					dg=Ws//8;nt=j(ns,D({s_//dg for s_ in ss_}));fc+=wc;sc+=wc*nt;sx+=wc*N(0,D(ss_)-nt);dl+=wc*dcl;dn+=wc*dcn
		t_=N(1,tt);return ms,tm/t_,fi/t_,fc/t_,sc/t_,sx/t_,dl/t_,dn/t_
	wd=M.load_data()['w27_slab8d'];ds=wd['ds'];rw=wd['rows'];lm_=wd['lm'];st_,s1_,s2_=wd['st'],wd['s1'],wd['s2'];a1=verify_w20_dmr_asm(dp);Dd=M.load_data()[EL];Em,Dm,_,_,_,Gd=M._a(Dd);mg,lm=PP._bI(Dd);c6d=(aj(PP._bT,y),aj(PP._bT,J));m7=PP._sy(Em);k9=g(PP._sy(m_)for m_ in Dm);stl=((40.5,41.5),(41.5,42.5),(42.5,43.5),(43.5,44.5));gm=0;sok=_j(wd['sha_ok']and D(rw)==4*ds);nsp=0
	for si,(lo,hi)in B9(stl):
		Li,Hi=n(2.**lo)|1,n(2.**hi)|1;pa=.5*(lo+hi);ti=next((k for k,l5 in B9(PP._bK)if pa<=l5),15)
		for ki,kd in B9((0,ds//3,2*ds//3,ds-1)):
			mid=lm_[si*4+ki];_,pv,_,rx,_,_,_=KT(hb,si+140,kd,Li,(Hi-Li)//2+1,Em,lll=y);rt=KT._last_rt
			if mid<14:l7,mu=_W29SB[mid];B8,D8,L8,Z8=bb(pv,rt,rx,mu,l7,[]);ms,m6,fi,fc,sc,sx,dl,dn=s4(B8,D8,L8,92000+si*500+kd);z4=C(Z8[4:11]);z5=C(Z8[5:11]);ul=29.4*Z8[3]+27.3*Z8[4]+1.0005*(PP.W28_U_UP*z4+PP.W28_UL_UP*z5);oh=24.*fi+22.1*fc+26.6*sc+3.2*sx;vl=ul+oh+2.1*m6+1.05*dl;gm+=ms
			else:sdm,lk,mu=_W29M[mid-13];u0,S0,h0=_w29_cb(pv,rt,rx,sdm,lk,mu,G2);vl,_,_,g_=_w29_one(u0,S0,h0,pv,ti,sdm,lk,92000+si*500+kd,16,309.,a1,PP,Em,Dm,Gd,mg,lm,WP,at,c6d,m7,k9,wF);gm+=g_
			rl,rn,rv=rw[si*ds+kd];nsp+=1
			if not(vl-1e-6<=rl<=vl+st_+1e-6 and rn>=vl-1e-6 and rv>=vl-1e-6):sok=y
	def _agl(ci,qs):
		wt=wm=wv=V
		for si,(lo,hi)in B9(stl):w=P.log(hi/lo);wt+=w;xs=[x[ci]for x in rw[si*ds:(si+1)*ds]];ms=C(xs)/ds;sd=sqrt(C((x-ms)**2 for x in xs)/(ds-1))+.5*qs;wm+=w*ms;wv+=w*w*(sd*sd/ds)
		return F(wm/wt,5),F(wm/wt+3.*sqrt(wv)/wt,5)
	ml,u3l=_agl(0,st_);_,u3n=_agl(1,st_+s1_);_,u3v=_agl(2,st_+s2_);r=A7(ok=_j(em['ok']and gm==0 and sok and u3l<=cL and u3n<=cN and u3v<=cV),n_lattices=4*ds,spot_lattices=nsp,spot_ok=sok,o4_nodes=4*ds*no,grand_miss=gm,pct_8d=wd['pct_8d'],mu_ls64=ml,u3_ls64=u3l,cap_ls64=cL,u3_nols64=u3n,cap_nols64=cN,u3_nolse=u3v,cap_nolse=cV,W_s=ws['W_s'],max_node_log2=ws['max_node_log2'],asm_emu=em);_W27LC[ck]=A7(r);return r

def _w29_ce(k,m):
	if k<=0:return V
	if k==1:return 6. if m==2 else 4.
	if m==0:
		if k<=8:return(0,4,5,7,8,10,11,13,11)[k]*1.05
		q,r=divmod(k,8);return(11+15*q+12*((r>>2)&1)+6*((r>>1)&1)+4*(r&1))*1.05
	if m==1:
		if k<=8:return(0,4,5,7,8,10,11,13,14)[k]*1.05
		q,r=divmod(k,4);return(11+13*q+6*((r>>1)&1)+4*(r&1))*1.05
	if k<=8:return(0,6,7,9,10,12,13,15,16)[k]*1.05
	q,r=divmod(k,4);return(13+13*q+6*((r>>1)&1)+4*(r&1))*1.05
def _w29_8c(g8d,wF):
	d=e=i=V
	for b in g8d.values():
		g=C(c for _,c in b)
		if g==1:d+=4.;e+=4.;i+=6.;continue
		k=N(x for x,_ in b)-j(x for x,_ in b)
		if k==0:d+=_w29_ce(g,0);e+=_w29_ce(g,1);i+=_w29_ce(g,2);continue
		f={}
		for x,c in b:f[x>>3]=f.get(x>>3,0)+c
		h=C(w*(N(V,O-k/a(m))if l>1 else O)for w,m,l in wF)
		d+=2.1+h*_w29_ce(g,0)+(O-h)*C(_w29_ce(c,0)for c in f.values());e+=2.1+h*_w29_ce(g,1)+(O-h)*C(_w29_ce(c,1)for c in f.values());i+=2.1+h*_w29_ce(g,2)+(O-h)*C(_w29_ce(c,2)for c in f.values())
	return d,e,i
_W29M=((0,0,0),(7,1,0),(7,2,0),(8,1,16),(8,1,64),(8,1,256),(8,2,16),(8,2,64),(8,2,256),(0,0,-1))
_W29SB=((0,4),(0,16),(0,64),(0,256),(0,1024),(1,16),(1,64),(2,16),(1,4),(1,256),(2,4),(2,64),(2,256),(3,16))
def _w29_cb(pv,rt,rx,sd,lk,mu,G2):
	l=H(3,-1,pv);b=[C(M._w[i][k]*H(rt,k,pv)for k in A(6))*l%pv for i in A(6)];h=b+[-rx*x%pv for x in b];c=lambda z:z-pv if z>pv//2 else z;e=H(h[1],-1,pv);d=[1,6,7,8,9,10,11]if sd==7 else[1,0,6,7,8,9,10,11];a=D(d);f=[[pv]+[0]*(a-1)]+[[c(-h[x]*e%pv)]+[1 if k==q else 0 for k in A(1,a)]for q,x in B9(d[1:],1)];j=[[G2[i][k]for k in d]for i in d]
	if sd==8 and mu:j[1][1]+=mu*G2[0][0]
	f=_w27_lll(f,j,0)[0];g=[]
	for r in f:
		v=[0]*12
		for q,x in B9(d):v[x]=r[q]
		g.append(v)
	for x in((0,2,3,4,5)if sd==7 else(2,3,4,5)):v=[0]*12;v[1]=c(-h[x]*e%pv);v[x]=1;g.append(v)
	return _w27_lll(g,G2,lk)
def _w29_dq(u0,S0,h0,G2,cr,PP):
	n2=log2(cr);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)]
	def qf(S):Z=[2.**(log2(Vb[12-k]/Vb[12])+.5*(log2(S[k])-k*n2))for k in A(1,12)];b2=C(Z[3:11]);return PP.W25_A_DL3*Z[2]+PP._cR*Z[3]+1.0005*(PP.W28_U_UP*b2+PP.W28_UL_UP*(b2-Z[3]+Z[10]))
	B=[r[:]for r in u0];d,l=S0,h0;s=qf(d)
	for _ in A(2):
		w=[[V]*12 for _ in A(12)];e=[[V]*12 for _ in A(12)];b2=[V]*12
		for r in A(12):
			m=[a(x)for x in B[r]]
			for c in A(r):
				if b2[c]>0:n=C(m[q]*C(G2[q][b]*w[c][b]for b in A(12))for q in A(12))/b2[c];e[r][c]=n;m=[m[q]-n*w[c][q]for q in A(12)]
			w[r]=m;b2[r]=C(m[q]*C(G2[q][b]*m[b]for b in A(12))for q in A(12))
		g=y
		for k in A(1,12):
			z=C(B[k][q]*C(G2[q][b]*B[k][b]for b in A(12))for q in A(12))
			for i in A(k):
				if z<.99*b2[i]:
					f=[r[:]for r in B];v=f.pop(k);f.insert(i,v);f,p,t=_w27_lll(f,G2,0);o=qf(p)
					if o<s-1e-6:B,d,l,s=f,p,t,o;g=J;break
				z-=(e[k][i]**2)*b2[i]
			if g:break
		if g:continue
		h=E
		for i in A(9):
			for u in A(i+1,j(12,i+6)):
				for F in(-1,1):
					D=[B[i][q]+F*B[u][q]for q in A(12)];f=[r[:]for r in B];f[u]=D;f.insert(i,f.pop(u));f,p,t=_w27_lll(f,G2,0);o=qf(p)
					if o<s-1e-6:s=o;h=(f,p,t)
		if h is not E:B,d,l=h
		else:break
	return B,d,l
def _w29_one(u,S,h_,pv,ti,cd,lk,sd,n_o,ra_v,a1,PP,Em,Dm,Gd,mg,lm,WP,at,c6d,m7,k9,wF,nopp=y):
	M3=aq;s=n(F(1764.*ra_v**2*Gd));G=a(s);g9=.85*G;e0=.69*G;n2=log2(s);D=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];a2,f7,UU,UL,Rn,dn,fn=PP.W25_A_DL3,PP._cR,PP.W28_U_UP,PP.W28_UL_UP,PP.W25_A_DL3_NOLS64,PP._bd,PP.W28_U_UP_NOLS64;h=a1.__getitem__;PO,PN,EI,TO,C6,j2,o1,g8,m0,d7=(a(h(k))for k in'pp3i_pkt pp3i_pkt_nols64 pp3i_emit t4_oh c6 c6_nols64 c6e c6e_nols64 c11e c11e_nols64'.split());dp=a(h('dr_lo'))if log2(pv)<=53. else a(h('dr_hi'));a3=PP.W28_DR_NOLS64_ADD;iq=P.isqrt;m=P.sumprod;f=sqrt;d=ceil;b1=floor;i9=O/9.;Y=lambda m_,v_:(m(m_[0],v_),m(m_[1],v_),m(m_[2],v_),m(m_[3],v_),m(m_[4],v_),m(m_[5],v_));Ms=(Em,)+g(Dm);Z=[2.**(log2(D[12-k]/D[12])+.5*(log2(S[k])-k*n2))for k in A(1,12)];R=[[(h_[i][j]<<32)//S[j+1]if i>j else 0 for j in A(12)]for i in A(12)];mf=[[h_[i][j]/S[j+1]if i>j else V for j in A(12)]for i in A(12)];W=[S[k+1]/S[k]for k in A(12)];EK=[j((1<<64)-1,(S[k+1]<<64)//(S[k]*s))for k in A(12)];GW=[((S[k]*s<<38)+S[k+1]-1)//S[k+1]for k in A(12)];A9=[0]*12
	for k in A(11,-1,-1):A9[k]=iq((S[k]*s+S[k+1]-1)//S[k+1])+1+C((A9[q]+1)//2 for q in A(k+1,12))
	GX=[C(A9[q]for q in A(k+1,12))+1 for k in A(12)];Aq=_aq(u);U=[_p2(v,WP)for v in u];m5=[[Aq[11-q][cc]for q in A(9)]for cc in A(6)];k3=[U[11-q]for q in A(9)];s0,r,z,s3,L,s5=Aq[0];l8,h2,i7,l6,j0,h7=Aq[1];i2,j3,j6,n8,j5,i0=Aq[2];n5=_m3(s0,s3,l8,l6);i5=_m3(r,L,h2,j0);h4=_m3(z,s5,i7,h7);e8,l7,h3=U[0],U[1],U[2];m2=at[e8];g3,e3,e5=R[2][1],R[2][0],R[1][0];h5,k6,h6=mf[2][1],mf[2][0],mf[1][0];f4,g1,l9=W[2],W[1],W[0];h9,h8,k7=O/f4,O/g1,O/l9;l3=[O/f(W[k])for k in A(12)];I=[[R[i][k]for i in A(11,k,-1)]for k in A(12)];Q=[[mf[i][k]for i in A(11,k,-1)]for k in A(12)];a7,B,T=u[0][:6],u[1][:6],u[2][:6];k2,i8,j8=u[0][6:],u[1][6:],u[2][6:];b6=[];c5=[];d6=[];c0=[];c7=[];c9=[]
	for m_ in Ms:M=Y(m_,T);v1=Y(m_,B);v0=Y(m_,a7);b6.append(1764*m(T,M));c5.append(1764*m(B,v1));d6.append(1764*m(a7,v0));c0.append(3528*m(T,v1));c7.append(3528*m(T,v0));c9.append(3528*m(B,v0))
	i6,k4,b9,k8,m8,n0=b6[0],c5[0],d6[0],c0[0],c7[0],c9[0];E2=2*b9;Ua=g(g(u[11-q][c]for q in A(9))for c in A(12));j4=f(G)+.5*f(C(W[3:12]));rg=random.Random(sd);o3=[];g7=e6=0
	while g7<n_o and e6<n_o*40:
		e6+=1;gv=g(rg.gauss(0,1)for _ in A(9));j1=j4*(rg.random()**i9)/f(m(gv,gv));X=[];H=G;e=J
		for ik in A(9):
			k=11-ik;cf=-m(Q[k],X)if ik else V;xk=F(cf+gv[ik]*j1*l3[k]);X.append(xk);dk=xk-cf;H-=dk*dk*W[k]
			if H<=V:e=y;break
		if not e:continue
		g7+=1;p=-m(Q[2][:9],X);n7=-m(Q[1][:9],X);j9=-m(Q[0][:9],X);r2=f(H*h9);tL=0;x={}
		for x2 in A(d(p-r2),b1(p+r2)+1):
			d2=x2-p;d5=H-d2*d2*f4
			if d5<V:continue
			c8=n7-h5*x2;t=f(d5*h8)
			for x1 in A(d(c8-t),b1(c8+t)+1):
				d1=x1-c8;g5=d5-d1*d1*g1
				if g5<V:continue
				f2=j9-k6*x2-h6*x1;r0=f(g5*k7);l0=d(f2-r0);o=b1(f2+r0)
				if l0<=o:tL+=o-l0+1;x[(x2<<20)|(x1&0xFFFFF)]=(l0,o)
		d4=[m(X,Ua[c])for c in A(6)];n6=[m(X,Ua[6+c])for c in A(6)];w=Y(Em,d4);C2=-m(I[2][:9],X);m6=-m(I[1][:9],X);i4=-m(I[0][:9],X);S2=C2>>32;b3=m6-g3*S2;M1=b3>>32;b4=i4-e3*S2-e5*M1;M0=b4>>32;f5=0
		for q in A(9):
			if X[q]&1:f5^=k3[q]
		b=j((1<<38)-1,d(H/G*a(1<<38))+(1<<21));o3.append((tL,x,d4,n6,1764*m(d4,w),3528*m(T,w),3528*m(B,w),3528*m(a7,w),[E],{},C2,S2,b3,M1,b4,M0,*(m(m5[q],X)%3 for q in A(6)),f5,b))
	l=C(Z[3:11]);b7=l-Z[3]+Z[10];N=a2*Z[2]+f7*Z[3]+1.0005*(UU*l+UL*b7);Qn=Rn*Z[2]+dn*Z[3]+1.0005*(fn*l+UL*b7);a5=(M3,n5,i5,h4,i2,j3,j6,n8,j5,i0,e8,l7,h3,m2,g3,e3,e5,GX[0],GX[1],GX[2],EK[1],EK[2],GW[0],1<<32,iq,i6,k4,b9,k8,m8,n0,E2,g9,e0,PO,PN,EI,TO,C6,j2,o1,g8,m0,d7,dp,a3,V);a0=(b9,E2,s,G,g9,e0,O/G,Dm,g(d6[1:]),b6,c0,c5,c7,c9,T,B,a7,j8,i8,k2,m7,k9,mg,lm,PP._bi,m,f,b1,PP._pq,Y);t,_,K=ak(PP.W22_G_CFGS_OPT[ti],o3,J,E,a5,a0,c6d,E if nopp else(cd,lk,u[0][0],u[1][0],u[2][0],wF));return(t[3]+N,t[1]+Qn,t[2]+N,K[0])if nopp else(t[0]+N,t[1]+Qn,t[2]+N,K[0])
_W29HC={}
def verify_w20_b2_live(ad,ac=24,aa=10,nodes_per_orb=24,hb=20261223,spot_draws=None,force_v22=False):
	import pt_pop as PP;u=verify_w20_dmr_asm(ad);B=M.load_data()['w23_clat'];nd=B['nd'];rw=B['rows'];b1=B['hm'];c,H,Y=B['st'],B['s1'],B['s2'];a3=1 if spot_draws is E else j(spot_draws,2);ck=(u['dmr_sha256'],B['sha16'],nd,a3,force_v22)
	if ck not in _W29HC:
		Dd=M.load_data()[EL];q,R,_,_,_,W=M._a(Dd);mg,lm=PP._bI(Dd);WP=ap();b=am();O=(aj(PP._bT,y),aj(PP._bT,J));m7=PP._sy(q);k9=g(PP._sy(l)for l in R);T=[(x['wt'],x['W_s'],x['n_strips'])for x in I.w27_slab8d_shells()['shells']];m=[[0]*12 for _ in A(12)]
		for i in A(6):
			for k in A(6):m[i][k]=1764*q[i][k];m[6+i][6+k]=1000*q[i][k]
		v=n(F(1764.*a(I.R_A_MAX)**2*W));sts=[(39.,41.),(41.,41.5)]+[(41.5+s*(25./24),41.5+(s+1)*(25./24))for s in A(24)];gm=0;Q=_j(B['sha_ok']and D(rw)==26*nd);a0=0;b2=[(0,0)]if a3==1 else[(0,0),(1,nd-1)]
		if force_v22:
			np_=[]
			for si,(plo,phi)in B9(sts):
				S=n(2.**plo)|1;L=n(2.**phi)
				if(L&1)==0:L-=1
				i1=(L-S)//2+1;pa=.5*(plo+phi);h=next((k for k,l5 in B9(PP._bK)if pa<=l5),15)
				for z in A(4):_,e,_,K,G,p,_=KT(hb,si if si<2 else si+2,z,S,i1,q,lll=J);b0,_,_,g_=_w29_one(K,G,p,e,h,0,0,20261226+si*10007+z,24,a(I.R_A_MAX),u,PP,q,R,W,mg,lm,WP,b,O,m7,k9,T,nopp=J);gm+=g_;np_.append(b0)
			def _anp(pl):
				wt=wm=wv=V
				for si,(plo,phi)in B9(sts):
					a_=N(pl,plo);b_=j(66.5,phi)
					if b_<=a_:continue
					w=P.log(b_/a_);wt+=w;xs=np_[si*4:(si+1)*4];ms=C(xs)/4.;sd=sqrt(C((x-ms)**2 for x in xs)/3.);wm+=w*ms;wv+=w*w*(sd*sd/4.)
				return F(wm/wt+3.*sqrt(wv)/wt,5)
			_W29HC[ck]=A7(asm=u,ok=_j(u['ok']and gm==0),grand_miss=gm,clat_41_nopp3i_u3=_anp(41.),clat_39_nopp3i_u3=_anp(39.));return A7(_W29HC[ck])
		for si,(plo,phi)in B9(sts):
			S=n(2.**plo)|1;L=n(2.**phi)
			if(L&1)==0:L-=1
			i1=(L-S)//2+1;pa=.5*(plo+phi);h=next((k for k,l5 in B9(PP._bK)if pa<=l5),15)
			for ki,z in b2:
				a9=b1[si*2+ki];a2,U,mu=_W29M[a9];_,e,_,rx,_,_,_=KT(hb,si if si<2 else si+2,z,S,i1,q,lll=y);o=KT._last_rt
				if a2==0:
					_,_,_,K,G,p,_=KT(hb,si if si<2 else si+2,z,S,i1,q,lll=J)
					if mu<0:K,G,p=_w29_dq(K,G,p,m,v,PP)
				else:K,G,p=_w29_cb(e,o,rx,a2,U,mu,m)
				vl,vn,vv,g_=_w29_one(K,G,p,e,h,a2,U,20261226+si*10007+z,24,a(I.R_A_MAX),u,PP,q,R,W,mg,lm,WP,b,O,m7,k9,T);gm+=g_;rl,d,rv=rw[si*nd+z];a0+=1
				if not(vl-1e-6<=rl<=vl+c+1e-6 and vn-1e-6<=d<=vn+c+H+1e-6 and vv-1e-6<=rv<=vv+c+Y+1e-6):Q=y
		def _ag(pl,hi_,ci,qs):
			wt=wm=wv=V
			for si,(plo,phi)in B9(sts):
				a_=N(pl,plo);b_=j(hi_,phi)
				if b_<=a_:continue
				w=P.log(b_/a_);wt+=w;xs=[x[ci]for x in rw[si*nd:(si+1)*nd]];ms=C(xs)/nd;sd=sqrt(C((x-ms)**2 for x in xs)/(nd-1))+.5*qs;wm+=w*ms;wv+=w*w*(sd*sd/nd)
			mu=wm/wt;se=sqrt(wv)/wt;return F(mu,5),F(se,5),F(mu+3.*se,5)
		m4,s4,u4=_ag(41.5,66.5,0,c);m1,t,u1=_ag(41.,66.5,0,c);m3,s3,f=_ag(39.,66.5,0,c);n4=_ag(41.5,66.5,1,c+H)[2];n1=_ag(41.,66.5,1,c+H)[2];n3=_ag(39.,66.5,1,c+H)[2];l4=_ag(41.5,66.5,2,c+Y)[2];a4,a6,a7=_ag(44.5,66.25,0,c);a8=_ag(44.5,66.25,1,c+H)[2];a5=_ag(44.5,66.25,2,c+Y)[2]
		_W29HC[ck]=A7(asm=u,n_lattices=26*nd,w23_spot_lattices=a0,w23_spot_ok=Q,grand_miss=gm,live_drain_fn=0,clat_415_mu=m4,clat_415_se=s4,clat_415_u3=u4,clat_41_mu=m1,clat_41_se=t,clat_41_u3=u1,clat_39_mu=m3,clat_39_se=s3,clat_39_u3=f,clat_415_nols64_u3=n4,clat_41_nols64_u3=n1,clat_39_nols64_u3=n3,clat_415_nolse_u3=l4,clat_445_6625_mu=a4,clat_445_6625_se=a6,clat_445_6625_u3=a7,clat_445_6625_nols64_u3=a8,clat_445_6625_nolse_u3=a5)
	r=A7(_W29HC[ck])
	if force_v22:return r
	Z=r['clat_415_u3']<=PP.W25_CLAT_415;c1=r['clat_41_u3']<=PP.W25_CLAT_410;c3=r['clat_39_u3']<=PP.W25_CLAT_39;X=r['clat_445_6625_u3']<=PP.W27_CLAT_HI;r.update(clat_415_bound=PP.W25_CLAT_415,clat_415_bound_ok=Z,clat_41_bound=PP.W25_CLAT_410,clat_41_bound_ok=c1,clat_39_bound=PP.W25_CLAT_39,clat_39_bound_ok=c3,clat_445_6625_bound=PP.W27_CLAT_HI,clat_445_6625_bound_ok=X,ok=_j(u['ok']and r['grand_miss']==0 and r['w23_spot_ok']and Z and c1 and c3 and X));return r
