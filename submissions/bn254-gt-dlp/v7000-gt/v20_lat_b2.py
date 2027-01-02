_q2=getattr
eX=1764.
eD=False;eE=1.05;eF=41.5;eG=1764;eH=1e-6;eI=3528;eJ=1000;eK=44.5;eL=1e-4;eM=5.32;eN=30.45;eO='u3_nolse';eP='w23_clat';eQ='mids';eR='rows';eS='step'
from math import sqrt as ez,ceil as eA,floor as eB,log2 as eC;ey=tuple;dH=68.25;RA_PHYS=295.24;dL=1.0005;e1=20261223;e4='pp3i_pkt pp3i_pkt_nols64 pp3i_emit t4_oh c6 c6_nols64 c6e c6e_nols64 c11e c11e_nols64';e9='max_node_log2';ea='sha_ok';eq='n_strips';es='W29_PKT7D_ON';eu='grand_miss';ev='shells';ew='u3_nols64'
_k='kernels_w27.s';_m='kernels_w23.s';_n=eu;_o='W28_B2_ON';dU='clat_445_6625_bound_ok';_i=divmod;_j=bool;_b='clat_415_bound_ok';_c='clat_41_bound_ok';_e='clat_39_bound_ok';_h='ascii';_A='PRICE_CAND';q=None;k=map;V=.0;t=ey;Bs='emit9_step1';DT='chord_enter';DU='max_sa';EM='div_err';EL='t4_geom';T='top_%d';Bt='maxb';Bu='maxb2';Bw='lvs';Bx='wheel_disp4';By=bytearray;AO=list;B9=enumerate;AP=OverflowError;A7=dict;y=False;A0=zip;s=V;p=abs;n=int;j=min;h=any;g=t;a=float;J=True;O=1.;N=max;H=pow;F=round;E=q;D=len;C=sum;A=range;import math as P,random,struct as BB,stor_bound as I;Mt=[24,71,64,92,71,69,67,65,63,61,59,92];Je=A7(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2);ai=1<<39;ah=n(2.**66.5);I4=83.48;dY=[[A/I.Hx for A in A]for A in I.G]
eT=random.Random;eU=P.sumprod;eV=P.gamma;eW=P.isqrt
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
def dX(d,a):
	B=d;J=H(3,-1,B);F=[1]
	for K in A(5):F.append(F[-1]*a%B)
	G=[C(M._w[D][A]*F[A]for A in A(6))*J%B for D in A(6)]
	if G[0]!=1:return E
	L=[[B,0,0,0,0,0]]+[[-G[C]%B]+[1 if A==C else 0 for A in A(1,6)]for C in A(1,6)];D,K=AL(L,dY)
	if abs(AM(D))!=B or any(C(D[A]*G[A]for A in A(6))%B for D in D):return E
	N=[[C(B[A]*I.G[A][D]for A in A(6))for D in A(6)]for B in D];return AN([[C(N[B][A]*D[E][A]for A in A(6))for E in A(6)]for B in A(6)])
from operator import add as AS
def dV(h,i,K=24,G=512,cap=0):
	O=cap;Q=i;M=N(Q);H=G+1;d,e=h[0],h[1];f=G*e;g=eW;E=[g(4*A*M*d//f)+1 for A in A(H)]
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
dQ={};A2=[139255 if A<I.Mn else 8183 for A in A(64)];A3=64,120,248,504,1016,2040,4088,8184,16376,32760;AT=[(A,C(P.ceil(B*a(I.Ny)/(C-A+1))*1.34+P.ceil(B*a(I.Ny)/a(1<<38))*45.5+16. for((B,D),C)in A0(A1,A2)))for A in A3]
def dW(d,e):
	if not ai<=d<=ah or e is E:return E
	B=d,e;O=dQ.get(B)
	if B in dQ:return O
	D=2.**I4/d
	if j(B/D+16./A for(A,B)in AT)>1.02:dQ[B]=E;return E
	F=dX(d,e)
	if F is E:dQ[B]=E;return E
	P=[3*A for A in dV(F,_0,K=12,G=128,cap=69627)];A=E
	for C in A3:
		G=s;H=J
		for((Q,S),K,L)in A0(A1,P,A2):
			if K>L-C+1:H=y;break
			R=(L-C+1)//K;M=Q*a(I.Ny);G+=eA(M/R)*1.34+eA(M/a(1<<38))*45.5+16.
		if not H:continue
		N=G/D+16./C
		if A is E or N<A:A=N
	if A is not E and A>1.02:A=E
	dQ[B]=A;return A
BC=408,380,355,271,271,271;BD=540,503,470,359,359,359;R=g(2*A+1 for A in BC);S=g(2*A+1 for A in BD);U=[1]
for L in R[:-1]:U.append(U[-1]*L)
NB=[1]
for L in S[:-1]:NB.append(NB[-1]*L)
LM=U[-1]*R[-1];L5=C(BC[A]*U[A]for A in A(6));L4=C(BD[A]*NB[A]for A in A(6));A4,A5,A6,A9,AA,AB=U;AC,AD,AF,AG,AH,AI=NB;W=(1<<64)-1
def Nm(a):return a[0]*A4+a[1]*A5+a[2]*A6+a[3]*A9+a[4]*AA+a[5]*AB&W
J0=1;Lh=31;Hf=1<<58;Ju=700
def NJ(v):A,G,H,B,I,C,D,J,K,E,L,F=v;M=(A+2*H+2*B+C)%3;N=(A+2*G+2*B+I+2*C)%3;O=(A+2*G+2*H+B+2*I+2*C)%3;P=(D+2*K+2*E+F)%3;Q=(D+2*J+2*E+L+2*F)%3;R=(D+2*J+2*K+E+2*L+2*F)%3;return M+3*(N+3*(O+3*(P+3*(Q+3*R))))
def If(b,a):A=a;B=b;C=B%3;B//=3;D=A%3;A//=3;E=B%3;B//=3;F=A%3;A//=3;G=B%3;B//=3;H=A%3;A//=3;I=B%3;B//=3;J=A%3;A//=3;K=B%3;B//=3;L=A%3;A//=3;return(C+D)%3+3*((E+F)%3+3*((G+H)%3+3*((I+J)%3+3*((K+L)%3+3*((B+A)%3)))))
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
	import re;G=lambda s:re.match('^\\s+[a-z][a-z0-9.]*\\b',s);C={};A=E
	for F in I.ko(a):
		D=F.strip()
		if D.startswith('//@seg'):A=D.split()[1];C.setdefault(A,0);continue
		if D.startswith('//@end'):A=E;continue
		B=F.split('//',1)[0].rstrip()
		if A is E or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if G(B):C[A]+=1
	return C
def Jn(a):
	from pathlib import Path as H;B=_Y(a);E=[B['k0_body']+B['k0_back'],B['top_2']+B['body_2']+B['k1_exit']];F=H(a).parent/'kernels_desc.s';G=0
	if F.is_file():
		C=_Y(str(F))
		if C.get('top_3\\()_w4',99)<=9 and C.get('body_3\\()_w4',99)<=12 and C.get('handoff3c_w4',99)<=11:G=3
	for D in A(2,11):E.append(B[T%(D+1)]+B['body_%d'%(D+1)]+B[T%D]-G)
	return E,B
from array import array as _qa;AU=[0]*512+[eA(ez(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)];f=A7(n=0,fail=0,maxb=-999.,n2=0,fail2=0,maxb2=-999.);AE=_qa('Q',[0])*((64<<11)+1)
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
for(AV,d,X)in DX():AE[AV]=eW(X+1<<52)+1
B=eU
def _N(a,s,p):
	A=0
	for B in reversed(a):A=(A*s+B)%p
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
	U=eT(p);G=[Q];F=[]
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
def dP(hb,z,E,l,m,i,lll=J):
	c=eT(hb<<20|z<<8|E);g=0
	while J:
		g+=1;B=l+2*M.Ia(c.getrandbits,m)
		if B&7 not in(1,3)or not M.LE(B):continue
		d=M._Q([0,1,0,0,0,0],B,B);d[1]=(d[1]-1)%B;k=M._f if not h(d)else M.K6(d,M._f,B)
		if D(k)<=1:continue
		n=M._0(k,B)
		if not n:continue
		e=[];F=M._g%B
		for o in n:
			t=_N(M._l,o,B);p=-((M._g+1)%B*t+2)%B
			if p!=0:
				b=Ic(H(p,-1,B),B)
				if b>0:e.append((o,b))
		if e:s=D(e)//3;j,b=c.choice(e);Z=b if c.randrange(2)==0 else B-b;break
	dP._z1=j
	if not lll:return g,B,s,Z,q,q,c
	a=H(3,-1,B);K=[1]
	for u in A(5):K.append(K[-1]*j%B)
	U=[C(M._w[D][A]*K[A]for A in A(6))*a%B for D in A(6)];r=U+[-Z*A%B for A in U];v=H(r[0],-1,B);f=[[B if A==0 else 0 for A in A(12)]]
	for W in A(1,12):
		N=-r[W]*v%B
		if N>B//2:N-=B
		f.append([N if A==0 else 1 if A==W else 0 for A in A(12)])
	u,w,x=DESC._d(f,i,eG,eJ,y,13,50,((3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16)),J);dP._z1=j;return g,B,s,f,w,x,c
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
def FS(ax):
	import re,hashlib,pt_pop as PP;from pathlib import Path;p=Path(ax);v=p.read_text(encoding=_h);ba=hashlib.sha256(v.encode(_h)).hexdigest();e,rf,g=re.search,re.findall,re.S
	def _cf(c):
		k=not e(r'\b[xw]18\b',c);j=not e(r'\badrp\b|\bgot\b',c,re.I);h=J
		for f in c.splitlines():
			f=f.split('//',1)[0]
			for a in f.split(';'):
				a=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',a).strip()
				if not a or a.startswith('.'):continue
				g=a.split(E,1)
				if D(g)>1 and e(r'(?<![\\A-Za-z0-9_])[vqdszh][0-9]+\b',g[1]):h=y
		i=rf(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',c);return k,j,h,all(not(n(d)<=n(b)<=n(d)+7)for(d,b)in i),D(i)
	ak,ai,aj,l,U=_cf(v);l=l and U>=4;i={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',v,g)};am=all(s in v for s in'b15_c3_build_b0row_ls64 w15_e8_owner_drain w20_s2_upper_level_loop_pb_batch w20_polx_init_p2_ring w21_polx_t6_get_stub_ptr _w20_srt_leaf_198_asm _w20_srt_leaf_383_asm _w20_srt_leaf_472_asm'.split());ar=rf(r'W22_DL3_FAST\s+(\w+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)',v);ap=set();c=0;h=D(ar)>=14
	for b5,aE,aD,aC,aM,H in ar:
		x,w,u,A=32-n(aE),32-n(aD),32-n(aC),38-n(aM)
		if n(H)!=x+w+u+A or(A+1)+u+w+x>32 or b5 not in(f'w22_dl3_fast_{x}{w}{u}_{A}','w22_dl3_fast_8k'):h=y
		ap.add((x,w,u,A))
		if n(H)>c:c=n(H)
	h=h and set(PP.FD).issubset(ap);aW=(1<<c)if c>0 else 0;ad=(1<<(c+1))if c>0 else 0;ae=h and c<=29 and(ad*1032<=I.A8);ah=e(r'\.Lw20um:(.*?)\.Lw20us:',v,g);K,b4=aa(ah.group(1)if ah else'');aq=F((K-1.+.09)*eE,4);bc=F((K-3.+.5)*eE,4);az=F((K-1.+3.*N(1,b4)+.09)*eE,4);M,q=aa(i.get('W22_END',''));q=N(1,q);r,_=aa(i.get('W22_LEAF',''));r=N(0,r-1);Q=e(r'\.L_\\pb\\\(\)_mp:(.*?)\.L_\\pb\\\(\)_c001:',i.get('W22_DL3_FAST',''),g);o,a_=aa(Q.group(1)if Q else'');o=N(0,o-1);G=.955*(o+.5+r+M)+.045*46.;b3=N(1,q+a_);ab=F(G*eE,4);aG=F((G+3.*b3)*eE,4);aB=eN;b1=F(eN+3.*q*eE,4);L=all('x22'not in i.get(k,'')and'x30'not in i.get(k,'')for k in('WE1','WE5'));X=N(aa(i.get(k,''))[0]for k in('WE0','WK1','WK2','WK3'));aS,aX=aa(i.get('WTL0_A',''));aZ,aI=aa(i.get('WTL0_B',''));C=N(aS,aZ);aJ=C+3*N(1,aX,aI);a6=2 if('WLT4_L'in i and'WTL04_A'in i)else 99
	def _t6(d,h):
		a=i.get(d,'')
		if not a:return 99,99
		b=D(rf(r'\bWE0\b',a));e=D(rf(r'\bLD64_[02]\b',a));f,g=aa(a);c=f-b;return(c if b==h else 99),(c+3*e if b==h else 99)
	af,aH=_t6('W21_T6_DAG_BODY',6);a7,ay=_t6('W21_T6_END_BODY',6);a0,av=_t6('W21_T11_END_BODY',11);O,_=_t6('W21_T3_END_BODY',3);an=_j(af==3 and a7==2 and a0==4 and O==1);Z=e(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',v,g);j=Z.group(1)if Z else'';ag=_j(j and'.rept 256'in j and('LD64_0'in j or'ld64b'in j)and'staddb'in j);aO,aw,aV=1.254,1.257,.375;z=lambda f:(p.parent/f).read_text(encoding=_h);a,at,B=z('kernels_pt.s'),z('kernels_w11_cof_b15.s'),z('kernels_w11_s4.s');b8,b7,aU,b2,_=_cf(a);aN,aF,aT,aQ,_=_cf(at);bb,b9,b0,aP,_=_cf(B);al={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',a,g)};a4,aR=aa(al.get('W21_T8F',''));T,aY=aa(al.get('W21_T8R',''));Y=N(a4,T)/8.+.07;a2=F(Y*eE,4);P=F((Y+3.*N(2,aR,aY)/8.+3./64.)*eE,4);ao=_j('w21_b15_build_batch_fwd_ls64'in a and'w21_b15_build_batch_rev_ls64'in a and a4==11 and T==11 and a2<=PP.W21_B15_BLD and P<=PP.HA);t=e(r'\.Lpf_b64:(.*?)\.Lpf_b8:',a,g);a1,_=aa(t.group(1)if t else'');au=D(rf(r'\bST64_0\b',t.group(1)if t else''));R=e(r'\.Lcq_loop:(.*?)\.Lcq_skip:',a,g);a3=R.group(1)if R else'';V,_=aa(a3);S=_j('w21_pt_build_rem3_fill_ls64_asm'in a and'w21_pt_build_cost_q38_batch_asm'in a and a1==18 and au==8 and 14<=V<=22 and not e(r'\b[us]div\b|\bfsqrt\b',a3)and'w27_norm_f_ls64_asm'in z(_m)and'w27_norm_g_split_ls64_asm'in z(_m));a8=all(s in z(_k)for s in'w32_b15_unfold_full8_ls64_asm w32_b15_unfold_8tab_dir_asm w27_scanzero_12x8_ls64_asm w27_scanzero_64l_nols64_asm w30_polx_7d_get_stub_ptr .Lqj'.split());a9=all(s in B for s in'w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr'.split());aL,aK,ac,W=674,58,707.7,890.4;a5=_j('w32_crt14_p51_priv52_u384_ls64_asm'in z(_k)and ac<=PP.W22_G14_CRT and W<=PP.FI);aA=_j(b8 and b7 and aU and b2 and aN and aF and aT and aQ and bb and b9 and b0 and aP and ao and S and a8 and a9 and a5);b6=_j(ak and ai and aj and l and am and ae and L and ag and an and aA and C==2 and X==4 and a6==2 and 22.65<=ab<=24.5 and G>=.955*(o+.5+r+M)+.045*46.-1e-9 and aq<=21.2);return A7(ok=b6,dmr_sha256=ba[:16],no_x18=ak,no_adrp=ai,no_simd=aj,no_ls64_overlap=l,ls64_ops_checked=U,syms_ok=am,wt_ok=h,we1_ok=L,cells_ok=ae,max_nb=c,max_cells_mir=aW,max_cells_unmir=ad,dr_ok=ag,t6_ok=an,t8_ok=ao,pt_rem3_ok=S,b15u_ok=a8,s4_20_ok=a9,crt14_ok=a5,crt14_ops=aL,crt14_ls64=aK,crt14_billed=ac,crt14_nols64=W,t8_ls64=a2,t8_nols64=P,a_dl3=ab,a_dl3_nols64=aG,b_dl3=aB,b_dl3_nols64=b1,u_up=aq,u_up_nols64=az,ul_up=bc,pp3i_emit=X,pp3i_pkt=C,pp3i_pkt_nols64=aJ,t4_oh=a6,c6=af,c6_nols64=aH,c6e=a7,c6e_nols64=ay,c11e=a0,c11e_nols64=av,c3e=O,dr_lo=aO,dr_hi=aw,dr_nols64_add=aV,rem3_b64_ops=a1,cost_q38_ops=V)
def ae(D,F,G,B=3.,u=2.,c6=4.,c6e=2.,c11e=4.):
	if not F:return V
	e=b=0
	for z in G.values():
		l,t=_i(z,3);e+=l
		if t==2:e+=1
		elif t==1:b+=1
	a=AO(D);d=V;j=0;H=C(a[1:17])
	if e==0 and b==0:
		for c in A(1,13):
			if a[c]==H and a[c]>=11 and(a[c]-11)%6==0:return((a[c]-11)//6)*c6+c11e
	for c in A(1,13):
		if a[c]>=6:l,a[c]=_i(a[c],6);d+=l*c6;j+=l
	for k in A(6):
		g=a[2*k+1]+a[2*k+2]
		if g>=5:
			h,v=_i(g,6)
			if v==5:d+=(h+1)*c6;j+=(h+1);g=0
			else:d+=h*c6;j+=h;g=v
		a[2*k+1]=g;a[2*k+2]=0
	f=C(a[1:17]);E=C(a[1:7])
	if f==0 and e==0 and b==0:return(d-(c6-c6e))if j>0 else V
	i=1e18;r=B+2.
	for x in A(2 if E>=4 else 1):
		n,s=_i(f-4*x,3);w=b
		if s==2:n+=1
		elif s==1:w+=1
		m,o=_i(w,2);q=n+e
		if x:p=(d+u)if(q+m+o==0)else(d+B*q+r*m+B*o+u)
		else:y=d+B*q+r*m;p=(y+B-2.)if o else(y-2.)
		if p<i:i=p
	return i
aq=(0,1,2)*4;I9=E
def am():
	global I9
	if I9 is E:a=g((al,al.bit_count(),g((L//6)*al.bit_count()+(al&((1<<(L%6))-1)).bit_count()for L in A(17)))for al in A(64));I9=g(g(a[C(1<<j for j in A(6)if not((cm>>(j%3))&1)and((ps^(p0 if(j&1)else 0))!=0))]for cm in A(8)for ps in A(64))for p0 in A(64))
	return I9
def ap():
	W=[0,0,0]
	for i,r in B9(M._w):
		p=[x&1 for x in r]
		if(p[0]^p[3]^p[4]^p[5])&1:W[0]|=(1<<i)
		if(p[1]^p[4]^p[5])&1:W[1]|=(1<<i)
		if(p[2]^p[3]^p[4])&1:W[2]|=(1<<i)
	return g(W)
def an(o,b,af,q,x,aa,n,al,ae,S,ab,P,ao,sk=E):
	r,B,ag,ap,h,K,e,a8,f,a7,a3,a5,Z,W,a4,X,a2,a1,V,a6,ac,a0,ak,aj,ad,m,an,M,a9,Y=ao
	if sk is E and o>h and af>h:
		s=-b//B
		if o+s*(b+s*r)>h and o+(s+1)*(b+(s+1)*r)>h:return ae,0
	C=J=0;d=E;l=A;L=l(6)
	if sk is not E:I=(l(0,sk[0]),l(sk[1],n))
	elif n>8 and(ah:=b*b-4*r*(o-K))>0:T=an(ah);Q=N(0,j(n,M((-b-T)/B)+2));ai=N(Q,j(n,M((-b+T)/B)-1));I=(l(0,Q),l(ai,n))
	else:I=(l(n),)
	for am in I:
		for w in am:
			if not((al>>(w%6))&1):continue
			u=o+w*(b+w*r)
			if u>h:C+=1
			elif u>K:
				if d is E:
					p=P[0]
					if p is E:v=[Y(a,S)for a in a8];p=g((eG*m(S,v[k]),eI*m(a4,v[k]),eI*m(X,v[k]),a7[k+1],a3[k+1],a5[k+1],eI*m(a2,v[k]),Z[k+1],W[k+1])for k in L);P[0]=p
					d=[t[0]+q*(t[1]+q*t[3])+x*(t[2]+q*t[4]+x*t[5])for t in p];i=[t[6]+q*t[7]+x*t[8]for t in p]
				a=aa+w;G=d[0]+a*(i[0]+a*f[0]);z=d[1]+a*(i[1]+a*f[1]);y=d[2]+a*(i[2]+a*f[2]);F=d[3]+a*(i[3]+a*f[3]);D=d[4]+a*(i[4]+a*f[4]);H=d[5]+a*(i[5]+a*f[5])
				if(G<0 or z<0 or y<0 or F<0 or D<0 or H<0)and not ad((G*e,z*e,y*e,F*e,D*e,H*e),O-u*e,ak,aj):
					C+=1;U=a9([ab[c]+q*a1[c]+x*V[c]+a*a6[c]for c in L]);R=eJ*m(U,ac)
					if u+R<=ag and R<=h and all(a+eJ*m(U,a0[k])>=0 for k,a in B9((G,z,y,F,D,H))):J+=1
	return C,J
af={}
def aj(v,i):
	k=(i,t(sorted(v.items())))
	if k in af:return af[k]
	w='nols64'if i else'ls64';d=lambda s:a(v[f'w5_polx_p_{s}_{w}']);j,m,e,o,p=(5. if i else 2.),(9. if i else 3.),(10. if i else 4.),(6. if i else 3.),(5. if i else 2.);u=((6,m),(10,d('t10d')),(13,d('t13d')),(20,d('t20d')),(27,d('t27d')));q=((6,j),(7,d('t7e')),(10,d('t10e')),(11,e),(14,d('t14e')),(17,d('t17e')),(21,d('t21e')));c=1e18;h=[c]*161;h[0]=V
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
def ac(k,P,T,Z,_b):
	if not P:return V
	i,q,e,G,n,R,_a=Z;F=1e17;m=ae(k,P,T,e,G,n,R,_a);r=v=0
	for d in T.values():
		Y,K=_i(d,3);r+=Y
		if K==2:r+=1
		elif K==1:v+=1
	b=AO(k);l=C(b[1:17])
	if r==0 and v==0 and l>0:
		for a in A(1,17):
			if b[a]==l and l<161 and q[l]<F:return q[l]if q[l]<m else m
	c=V;I=[y]*17
	for a in A(1,17):
		d=b[a]
		if d>=6:
			if d<161:
				x=0;M=1e18
				for E in A(j(6,d+1)):
					s=d-E
					if s>=6 and i[s]<F and i[s]+(E/3.)*e<M:M=i[s]+(E/3.)*e;x=s
				if x>=6:
					c+=i[x];b[a]=d-x
					if b[a]==0:I[a]=J
			else:
				X,W=_i(d,27);c+=X*i[27];b[a]=W
				if b[a]>=6:h,t=_i(b[a],6);c+=h*n;b[a]=t
	z=0
	for w in A(8):
		p=b[2*w+1]+b[2*w+2]
		if p>=5:
			h,t=_i(p,6)
			if t==5:c+=(h+1)*n;z+=h+1;p=0
			else:c+=h*n;z+=h;p=t
		b[2*w+1]=p;b[2*w+2]=0
	Q=C(b[1:17]);U=C(b[1:7])
	if Q==0 and r==0 and v==0:
		f=(n-R)if z>0 else V
		for a in A(1,17):
			if I[a]and k[a]<161 and q[k[a]]<F:
				o=i[k[a]]-q[k[a]]
				if o>f:f=o
		g=c-f;return g if g<m else m
	u=1e18;O=e+2.
	for L in A(2 if U>=4 else 1):
		N,S=_i(Q-4*L,3);H=v
		if S==2:N+=1
		elif S==1:H+=1
		B,D=_i(H,2);f=N+r
		if L:g=(c+G)if(f+B+D==0)else(c+e*f+O*B+e*D+G)
		else:o=c+e*f+O*B;g=(o+e-2.)if D else(o-2.)
		if g<u:u=g
	return u if u<m else m
def _w9c(v,r,u=0):
	if not v and not u:return V
	x=r==2;A,E,s,m,f,o=(13,12,10,9,7,6)if x else(11,10,8,7,5,4);C=3 if r==0 else 6;y=14 if r==0 else 17;t=13 if x else 12;b=c=0;d=u;i=g=h=l=0
	for e in v:
		if e>=14:
			b+=1;c+=t;w,k=_i(e-6,8)
			if w:c+=w*y
			if k:b+=1;c+=11 if k==7 else k+(k+1)//2
		elif e>=7:b+=1;c+=t;p=e-6;b+=1;c+=11 if p==7 else p+(p+1)//2
		elif e==6:b+=1;c+=A
		elif e==5:l+=1
		elif e==4:h+=1
		elif e==3:g+=1
		elif e==2:i+=1
		elif e==1:d+=1
	if l:b+=l;c+=l*E
	a=j(h,d);h-=a;d-=a;b+=a+h;c+=a*(s+o)+h*s;a=j(g,i);g-=a;i-=a;b+=a;c+=a*(m+f);a=j(g,d);g-=a;d-=a;b+=a+g;c+=a*(m+o)+g*m;n,B=_i(i,2);b+=n;c+=n*(f+f)
	if B:q=j(2,d);d-=q;b+=1;c+=f+q*o
	z=(c+(b-1)*C+1)*eE if b else V;D=((4.*d+2.*d/7.+(3. if b else 1.))if r==0 else((5. if r==1 else 7.)*d+(6. if b else 1.)))if d>0 else V;return z+D
def ak(cb,bX,ak,aa,bY,_P,_l=E,lk7=0,ar=(0,0),bs=eD):
	K,cr,ck,cd,ch,bB,bF,ct,bE,cg,bC,bS,cc,bT,_h,ci,cm,_n,_f,aQ,bh,b4,aW,aA,aY,by,bM,ba,bP,cp,cq,aB,aU,a6,aD,bx,bw,_V,az,bA,aV,b8,aR,b1,k,bp,i=bY;b6,q,g,aC,_s=A,E,V,O,N;ay,_S,_R,bu=cb;_O,_N,_M=32-ay,32-_S,32-_R;cG,cE,cD=(1<<ay)-1,(1<<_S)-1,(1<<_R)-1;bl=37-bu;ab=ah=af=_8=ai=_7=ad=_9=g;aj=_K=bn=bm=aJ=_5=_4=_J=0;cv=bw+k;_C=an;_3=ae
	if aa:cQ,_0,_1,cf=aa;_F,_z=32-_0,32-_1;cs,bH=(1<<_0)-1,(1<<_1)-1;_v=37-cf;W=(_S==_0);_2=(_R==_1)
	else:_v=0;W=_2=J
	for p,bZ,_D,_B,b7,cu,bN,bI,_T,be,bv,aE,aT,_U,aI,_j,cI,cJ,cK,cL,cM,cN,bK,s in bX:
		if ak:
			if p==0:aJ+=1
			bn+=1
			if s>=(1<<37):bm+=1
		F=((s>>bl)+1)<<bl
		if F<s:F=s
		aM=((bv-(aE<<32))>>_O)&cG;aL=((aT-(_U<<32))>>_N)&cE;aK=((aI-(_j<<32))>>_M)&cD;a3,bo=aM<<_O,((aM+1)<<_O)-1;aO,aH=aL<<_N,((aL+1)<<_N)-1;bc,bk=aK<<_M,((aK+1)<<_M)-1
		if aa:
			z=((s>>_v)+1)<<_v
			if z<s:z=s
			_Z=F if F>=z else z
			if W:av,au=aO,aH
			else:bj=((aT-(_U<<32))>>_F)&cs;av,au=bj<<_F,((bj+1)<<_F)-1
			if _2:aw,aF=bc,bk
			else:a7=((aI-(_j<<32))>>_z)&bH;aw,aF=a7<<_z,((a7+1)<<_z)-1
			_A=P=_x=_t=_6=0;aX=[0]*17;_W={};_g=g;cj=_W.get
		else:_Z,z=F,0
		_H=o=_E=a1=v=0;Y=[0]*17;L={};T=g;b0=bZ.get;ca=L.get;b3=be.get;br={}if lk7 else q;bq={}if(lk7 and aa)else q;_u=bt=0;dq,dt=ar
		def _g7(c,d,f,b,a,j,e):
			if lk7==1:
				if dq==0:c[(d,f)]=c.get((d,f),0)+e;return 0
				return e
			if dq==0 and dt==0:c[d]=c.get(d,0)+e
			elif dq==0:g=(d,f*dt);c[g]=c.get(g,0)+e
			else:
				i=f*dt+b*dq
				for h in b6(a):
					if(j>>(h%6))&1:g=(d,i+h*dq);c[g]=c.get(g,0)+1
			return 0
		for bb in(-1,1):
			bz=0 if bb<0 else 1
			for cP in b6(121):
				l=bz+bb*cP;_p=l<<32;a9=(a3-_p)if _p<a3 else((_p-bo)if _p>bo else 0);_k=0 if a9<=aQ else((((a9-aQ)>>13)**2)*b4)>>64
				if _k>_Z:break
				_L=F-_k;_w=z-_k;bi=_Z-_k;B=aO-_h*l;_i=aH-_h*l;I=B if W else av-_h*l;_Q=_i if W else au-_h*l;d2=(I if I<B else B)>>32;d=aE+l;H=d%3;bO=(l%3)*9;cH=(K[cI+H*ch]*3+K[cL+H*ct])*9;bQ=(K[cJ+H*bB]*3+K[cM+H*bE])*9;cl=(K[cK+H*bF]*3+K[cN+H*cg])*9;ce=bK^(cc if(d&1)else 0);b9=-ci*l;bG=b7+d*(cu+d*by);b2=bN+d*bP;b5=bI+d*cp
				for _e in(-1,1):
					bU=0 if _e<0 else 1
					_c=d2+bU-_e
					for cO in b6(121):
						_c+=_e;c=_c<<32;a8=(B-c)if c<B else((c-_i)if c>_i else 0);X=0 if a8<=_f else((((a8-_f)>>13)**2)*bh)>>64
						if W:U=X
						else:bg=(I-c)if c<I else((c-_Q)if c>_Q else 0);U=0 if bg<=_f else((((bg-_f)>>13)**2)*bh)>>64
						if X>bi and U>bi:
							if(_e<0 and c<B and c<I)or(_e>0 and c>_i and c>_Q):break
							continue
						f=_U+_c;_m=b9-cm*_c;D=_a=eD
						if X<=_L:a0=aY(((((_L-X)*aW)>>64)+1)<<52)+1;u=(bc+_m-_n-a0+aA-1)>>32;t=(bk+_m+_n+a0)>>32;D=u<=t
						if aa and U<=_w:
							if _2 and U==X and _w==_L:M,Q,_a=u,t,D
							else:aN=aY(((((_w-U)*aW)>>64)+1)<<52)+1;M=(aw+_m-_n-aN+aA-1)>>32;Q=(aF+_m+_n+aN)>>32;_a=M<=Q
						if not(D or _a):continue
						S=b0((d<<20)|(f&0xFFFFF));_G=(f%3)*3;cC=ce^(bS if(f&1)else 0);bV=bG+f*(b2+f*bM);ax=b5+f*cq;bW=cH+_G;cn=bQ+_G;co=cl+_G;cF=((1,u,t),(2,M,Q))if(D and _a and(u!=M or t!=Q))else(((3,u,t),)if(D and _a)else(((1,u,t),)if D else((2,M,Q),)));m=q
						for r,x,_X in cF:
							b=_j+x;_Y=_j+_X;a=_Y-b+1
							if S is not q:
								aG=b if b>S[0]else S[0];a2=_Y if _Y<S[1]else S[1]
								if aG<=a2:
									bd=a2-aG+1
									if r&1:_H+=bd
									if r&2:_A+=bd
							_y=b%3;_b,bL,aP=bT[((cr[bW+_y]|ck[cn+_y]|cd[co+_y])<<6)|(cC^(bC if(b&1)else 0))];e=aP[a]if a<=16 else(a//6)*bL+aP[a%6]
							if e:
								G=bV+b*(ax+b*ba);w=ax+b*aB;R=G+(a-1)*(w+(a-1)*ba);n=C=0
								if G>a6 or R>a6:
									if G>aU and R>aU and(w>=0 or w+(a-1)*aB<=0):n=e
									elif r==3:n,C=_C(G,w,R,d,f,b,a,_b,e,_D,_B,_T,_P)
									elif r==2 and m is not q and x<=m[0]and m[1]<=_X:bR,bJ=_C(G,w,R,d,f,b,a,_b,e,_D,_B,_T,_P,(m[0]-x,m[1]-x+1));n,C=m[2]+bR,m[3]+bJ
									else:
										bf=(d,f,b,a);_o=b3(bf)
										if _o is q:_o=_C(G,w,R,d,f,b,a,_b,e,_D,_B,_T,_P);be[bf]=_o
										n,C=_o
								if r==1:m=(x,_X,n,C)
								_d=cv*e;_q=0 if a<=16 else(((bO+(_c%3)*3+(x%3))<<10)|(a if a<1023 else 1023))
								if e<=16:j,Z=1,1
								else:j=(e+15)>>4;Z=j&1
								if r&1:
									o+=1
									if lk7:_u+=_g7(br,d,f,b,a,_b,e)
									if a<=16:Y[a]+=1
									else:L[_q]=ca(_q,0)+1
									a1+=e;T+=(2. if _E==0 else 4.)+_d if j==1 else(3.*j if Z==0 else 3.*j+(-1. if _E==0 else 1.))+_d;_E^=Z;v+=n;_J+=C
								if r&2:
									P+=1
									if lk7:bt+=_g7(bq,d,f,b,a,_b,e)
									if a<=16:aX[a]+=1
									else:_W[_q]=cj(_q,0)+1
									_t+=e;_g+=(2. if _x==0 else 4.)+_d if j==1 else(3.*j if Z==0 else 3.*j+(-1. if _x==0 else 1.))+_d;_x^=Z;_6+=n;_J+=C
		if _H<p:_K+=(p-_H)
		ag=a1-v
		if lk7:
			dz=AO(br.values());dG=[a for a in dz if a>=3]if(bs and ar==(0,0))else[];ap=[a for a in dz if a<3]if(bs and ar==(0,0))else dz;am=sum(dG);al=_s(0,ag-am);cz=sum(eM+eE*_t8c(a,0)for a in dG);cA=sum(eM+eE*_t8c(a,1)for a in dG);cB=sum(eM+eE*_t8c(a,2)for a in dG);aq=cz+_w9c(ap,0,_u);cx=cA+_w9c(ap,1,_u);cy=cB+_w9c(ap,2,_u)
			if ak:_5+=a1;_4+=v;ah+=cx+(k+bp)*al
			_r=aq+k*al;ab+=_r;_8+=aq+k*_s(0,a1-am);af+=cy+(k+2.)*al;ai+=aq+k*_s(0,a1-am);aj+=p
		else:
			_I=(3.*o+(aC if(o&1)==0 else g))if o>0 else g;aS=ac(Y,o,L,_l[0],y)if _l else _3(Y,o,L,aD,_V,az,aV,aR)
			if ak:_5+=a1;_4+=v;bD=ac(Y,o,L,_l[1],J)if _l else _3(Y,o,L,bx,_V+3.,bA,b8,b1);ah+=T-(_I-bD)-k*v+bp*ag
			_r=T-(_I-aS)-k*v;ab+=_r;_8+=T-(_I-aS);af+=_r+2.*a1+2.*ag;ai+=T;aj+=p
		if aa:
			if _A<p:_K+=(p-_A)
			if lk7:cw=AO(bq.values());ao=_w9c(cw,0,bt);_7+=ao+k*(_t-_6);ad+=ao+k*_t;_9+=ao+k*_t
			else:a4=(3.*P+(aC if(P&1)==0 else g))if P>0 else g;at=_3(aX,P,_W,aD,_V,az,aV,aR);_7+=_g-(a4-at)-k*_6;ad+=_g-(a4-at);_9+=_g
	h=_s(1,aj);aZ=(i+ab/h,i+ah/h,i+af/h,i+_8/h,i+ai/h);a5=(_K,bn,bm,aJ,_5,_4,_J);return(aZ,(i+_7/h,g,g,i+ad/h,i+_9/h),a5)if aa else(aZ,q,a5)
_EVC={}
def _ev1(L,p,cw,b,s,e7,bz,WP,aV,aa,ab,aG,bc,aO,bd,aS,_5,Q,u,_c,_A,_W,f,ae,T,ac,_D,_e,ad,_L,af,aB,aX,dN,aD,bg):
	assert s<=int(F(eG*RA_PHYS**2*196608))+1 and RA_PHYS<300.,'sb_hl_leak'
	t=a(s);_Y=.85*t;_E=.69*t;m=eU;P=lambda a,b:(m(a[0],b),m(a[1],b),m(a[2],b),m(a[3],b),m(a[4],b),m(a[5],b));_ep=_EVC.get((tuple(p),tuple(tuple(_r)for _r in cw),s,e7,tuple(bz)))
	if _ep is None:
		e=[2.**(eC(bz[12-k]/bz[12])+.5*(eC(p[k])-k*e7))for k in A(1,12)];D=[[(cw[i][k]<<32)//p[k+1]if i>k else 0 for k in A(12)]for i in A(12)];aY=[[cw[i][k]/p[k+1]if i>k else V for k in A(12)]for i in A(12)];d=[p[k+1]/p[k]for k in A(12)];_Q=[j((1<<64)-1,(p[k+1]<<64)//(p[k]*s))for k in A(12)];_x=[((p[k]*s<<38)+p[k+1]-1)//p[k+1]for k in A(12)];b1=[0]*12
		for k in A(11,-1,-1):b1[k]=eW((p[k]*s+p[k+1]-1)//p[k+1])+1+C((b1[q]+1)//2 for q in A(k+1,12))
		_f=[C(b1[q]for q in A(k+1,12))+1 for k in A(12)]
		if len(_EVC)>128:_EVC.clear()
		_EVC[(tuple(p),tuple(tuple(_r)for _r in cw),s,e7,tuple(bz))]=(e,D,aY,d,_Q,_x,b1,_f)
	else:e,D,aY,d,_Q,_x,b1,_f=_ep
	if _x[0]>=(1<<63)or _x[0]<=0:return E
	_f=_f;K=_aq(L);o=[dZ(v,WP)for v in L];e6=[[K[11-q][c]for q in A(9)]for c in A(6)];aL=[o[11-q]for q in A(9)];a9,_6,ba,_7,_8,bb=K[0];aQ,ah,au,bf,aw,al=K[1];ap,az,a1,a6,a0,ao=K[2];be,at,cF=dS(a9,_7,aQ,bf),dS(_6,_8,ah,aw),dS(ba,bb,au,al);_N,_F,_G=D[2][1],D[2][0],D[1][0];ai,aM,aj=aY[2][1],aY[2][0],aY[1][0];_J,_M,aR=d[2],d[1],d[0];an,am,aN=O/_J,O/_M,O/aR;aP=[O/ez(d[k])for k in A(12)];_v=[[D[i][k]for i in A(11,k,-1)]for k in A(12)];I=[[aY[i][k]for i in A(11,k,-1)]for k in A(12)];W,N,B=L[0][:6],L[1][:6],L[2][:6];aK,av,a2=L[0][6:],L[1][6:],L[2][6:];_h,_l,G,_k,_m,_o=[],[],[],[],[],[]
	for _y in aG:_9=P(_y,B);_B=P(_y,N);_z=P(_y,W);_h.append(eG*m(B,_9));_l.append(eG*m(N,_B));G.append(eG*m(W,_z));_k.append(eI*m(B,_B));_m.append(eI*m(B,_z));_o.append(eI*m(N,_z))
	by=g(g(L[11-q][c]for q in A(9))for c in A(12));aZ=ez(t)+.5*ez(C(d[3:12]));n=[];_X=_H=0;a7=_W.random
	def h(_m=0.,_s=1.,_W=_W,_P=globals()['P']):
		z=_W.gauss_next
		if z is None:
			_xp=_W.random()*6.283185307179586;_gr=_P.sqrt(-2.*_P.log(1.-_W.random()));z=_P.cos(_xp)*_gr;_W.gauss_next=_P.sin(_xp)*_gr
		else:_W.gauss_next=None
		return _m+z*_s
	while _X<_A and _H<_A*40:
		_H+=1;_r=(h(0,1),h(0,1),h(0,1),h(0,1),h(0,1),h(0,1),h(0,1),h(0,1),h(0,1));ax=aZ*(a7()**(O/9.))/ez(m(_r,_r));r=[];M=t;_Z=J
		for _t in A(9):
			k=11-_t;_V=-m(I[k],r)if _t else V;_1=F(_V+_r[_t]*ax*aP[k]);r.append(_1);M-=(_1-_V)**2*d[k]
			if M<=V:_Z=y;break
		if not _Z:continue
		_X+=1;_j=-m(I[2][:9],r);a5=-m(I[1][:9],r);a3=-m(I[0][:9],r);_C=ez(M*an);_0=0;_U={}
		for U in A(eA(_j-_C),eB(_j+_C)+1):
			_q=M-(U-_j)**2*_J
			if _q<V:continue
			_n=a5-ai*U;_3=ez(_q*am)
			for _w in A(eA(_n-_3),eB(_n+_3)+1):
				_O=_q-(_w-_n)**2*_M
				if _O<V:continue
				_I=a3-aM*U-aj*_w;_2=ez(_O*aN);_u=eA(_I-_2);_s=eB(_I+_2)
				if _u<=_s:_0+=(_s-_u+1);_U[(U<<20)|(_w&0xFFFFF)]=(_u,_s)
		_p=[m(r,by[c])for c in A(6)];a4=[m(r,by[6+c])for c in A(6)];Y=P(aa,_p);_P=-m(_v[2][:9],r);aU=-m(_v[1][:9],r);ar=-m(_v[0][:9],r);_g=_P>>32;_S=aU-_N*_g;_R=_S>>32;_T=ar-_F*_g-_G*_R;aF=_T>>32;_K=0
		for q in A(9):
			if r[q]&1:_K^=aL[q]
		n.append((_0,_U,_p,a4,eG*m(_p,Y),eI*m(B,Y),eI*m(N,Y),eI*m(W,Y),[E],{},_P,_g,_S,_R,_T,aF,*(m(e6[q],r)%3 for q in A(6)),_K,j((1<<38)-1,eA(M/t*a(1<<38))+(1<<21))))
	_a=C(e[3:11]);_i=(_a-e[3])+e[10];Z=f*e[2]+ae*e[3]+_L*(_D*_a+_e*_i);X=af*e[2]+aB*e[3]+_D*_a+_e*_i;aC=T*e[2]+ac*e[3]+_L*(ad*_a+_e*_i);bA=_5.__getitem__;aI,aH,aE,aJ,aA,ay,a8,ag,aT,aW=(a(bA(k))for k in e4.split());import pt_pop as PP;S=(aq,be,at,cF,ap,az,a1,a6,a0,ao,o[0],o[1],o[2],aV[o[0]],_N,_F,_G,_f[0],_f[1],_f[2],_Q[1],_Q[2],_x[0],1<<32,eW,_h[0],_l[0],G[0],_k[0],_m[0],_o[0],2*G[0],_Y,_E,aI,aH,aE,aJ,aA,ay,a8,ag,aT,aW,aX,dN,aD);R=(G[0],2*G[0],s,t,_Y,_E,O/t,ab,g(G[1:]),_h,_k,_l,_m,_o,B,N,W,a2,av,aK,bc,aO,bd,aS,PP.Kv,m,ez,eB,PP.MD,P);H=(bg==0 and b>0 and PP._w29_on(globals()['M']));_b=(0,0)if H else((L[0][0],L[1][0])if b else(0,0))
	if u==_c:l,z,_d=ak(u,n,J,E,S,R,Q,b,_b,H);z=l
	elif u[0]==_c[0]:l,z,_d=ak(u,n,J,_c,S,R,Q,b,_b,H)
	else:l,_4,di=ak(u,n,J,E,S,R,Q,b,_b,H);z,_4,df=ak(_c,n,y,E,S,R,Q,b,_b,H);_d=g(x+w for x,w in A0(di,df))
	return(l[0]+Z,l[1]+aC,l[2]+Z,l[3]+Z,l[0]+X,z[0]+Z,z[0]+X,z[3]+X,z[4]+X,e[2]),_d
def _aq(B):return[((v[0]+2*v[2]+2*v[3]+v[5])%3,(v[0]+2*v[1]+2*v[3]+v[4]+2*v[5])%3,(v[0]+2*v[1]+2*v[2]+v[3]+v[4]+v[5])%3,(v[6]+2*v[8]+2*v[9]+v[11])%3,(v[6]+2*v[7]+2*v[9]+v[10]+v[11])%3,(v[6]+2*v[7]+2*v[8]+v[9]+v[10]+v[11])%3)for v in B]
def dS(a,b,c,d):return g((u==0 and v==0)|(2*(aq[u+a]==0 and aq[v+b]==0))|(4*(aq[u+a+a]==0 and aq[v+b+b]==0))for x in(0,1,2)for y in(0,1,2)for r in(0,1,2)for s in(0,1,2)for u in(aq[x+r*c+s*a],)for v in(aq[y+r*d+s*b],))
def dZ(v,W):
	a=b=0
	for k in A(3):
		w=W[k];x=y=0
		for i in A(6):
			if w>>i&1:x^=v[i]&1;y^=v[6+i]&1
		a|=x<<k;b|=y<<k
	return a|b<<3
def dR(B,G,v=0):
	k=D(B);B=[r[:]for r in B];d=[1]+[0]*k;l=[[0]*k for _ in A(k)];x=eU;c=0;y=A(k);F=(k==12 and G[0][6]==0 and G[6][0]==0 and G[0][11]==0 and G[11][0]==0)
	if F:H=[r[:6]for r in G[:6]];I=[r[6:]for r in G[6:]]
	def gs(i):
		bi=B[i]
		if F:b0,b1=bi[:6],bi[6:];g=[x(r,b0)for r in H]+[x(r,b1)for r in I]
		else:g=[x(G[a],bi)for a in y]
		f=l[i]
		for b in A(i+1):
			e=x(g,B[b]);h=l[b]
			for c in A(b):e=(d[c+1]*e-f[c]*h[c])//d[c]
			if b<i:f[b]=e
			else:d[i+1]=e
	b=N(1,v)
	while b<k:
		while c<=b:gs(c);c+=1
		m=l[b];u=B[b]
		for j in A(b-1,-1,-1):
			s=m[j];p=d[j+1]
			if(s if s>=0 else-s)<<1>p:
				e=((s<<1)+p)//(p<<1)
				if e:
					w=B[j];t=l[j]
					if e==1:
						for i in y:u[i]-=w[i]
						m[j]-=p
						for o in A(j):m[o]-=t[o]
					elif e==-1:
						for i in y:u[i]+=w[i]
						m[j]+=p
						for o in A(j):m[o]+=t[o]
					else:
						for i in y:u[i]-=e*w[i]
						m[j]-=e*p
						for o in A(j):m[o]-=e*t[o]
		if b>v and 4*d[b+1]*d[b-1]<3*d[b]**2-4*m[b-1]**2:
			B[b],B[b-1]=B[b-1],B[b];h,E=m,l[b-1]
			for j in A(b-1):h[j],E[j]=E[j],h[j]
			f=h[b-1];g=d[b];C=d[b+1];J=(d[b-1]*C+f*f)//g
			for i in A(b+1,c):q=l[i];n,z=q[b-1],q[b];q[b-1]=(d[b-1]*z+f*n)//g;q[b]=(C*n-f*z)//g
			d[b]=J;b=N(b-1,v+1)
		else:b+=1
	while c<k:gs(c);c+=1
	return B,d,l
dT={};_W9C={}
def _t8c(b,m=0):
	if b<=0:return V
	c,p,d,a=(1.,2.,18.,3.)if m==0 else((4.,2.,20.,5.)if m==1 else(4.,4.,36.,5.))
	if b<=7:return p*b+c
	q,r=_i(b,8);k=(q-1)//16;e=q-16*k;return c+k*a+p*r+d*q+(1. if r and e<16 else V)
def _ssk(ap_,D1,bN,_n,Y,R2,WP,_f,X,dm):
	fl=eB;ce=eA;sq=ez;B=eU;bs=X[:dm];w=eT(_n);L=[a(D1[k+1])/a(D1[k])for k in A(12)];R=[[a(bN[i][k])/a(D1[k+1])if i>k else V for k in A(12)]for i in A(12)];_c=[O/sq(L[k])for k in A(12)];r=a(R2);P=12-dm;h=sq(r)+.5*sq(C(L[dm:12]));iL=[O/L[k]for k in A(dm)];l=[2.**(-b)for b in bs];m=r*2.**(-X[dm]);a9=_aq(ap_);a0=[dZ(v,WP)for v in ap_];af=[[R[11-q][k]for q in A(P)]for k in A(12)];cN=[[a9[11-q][c]for q in A(P)]for c in A(6)];_d=[a0[11-q]for q in A(P)];_e,_j,_k,_l,cF,_m=a9[0];_p,_q,_r,_g,cr,_s=a9[1];ct,cu,cv,cw,cx,cy=a9[2];cz,bP,bQ,bR=dS(_e,_l,_p,_g),dS(_j,cF,_q,cr),dS(_k,_m,_r,_s),_f[a0[0]];M3=aq;d=f=aA=z=D=0;G=H=_a=W=_b=V;_h=w.random
	def a1(_m=0.,_s=1.,_W=w,_P=globals()['P']):
		z=_W.gauss_next
		if z is None:
			_xp=_W.random()*6.283185307179586;_gr=_P.sqrt(-2.*_P.log(1.-_W.random()));z=_P.cos(_xp)*_gr;_W.gauss_next=_P.sin(_xp)*_gr
		else:_W.gauss_next=None
		return _m+z*_s
	while z<Y and D<Y*50:
		D+=1;s=g(a1(0,1)for _ in A(P));_i=h*(_h()**(O/P))/sq(B(s,s));t=[];o=r;I=J
		for p in A(P):
			k=11-p;K=-B(af[k][:p],t)if p else V;M=F(K+s[p]*_i*_c[k]);t.append(M);Q=M-K;o-=Q*Q*L[k]
			if o<=V:I=y;break
		if not I:continue
		z+=1;ag=[-B(af[k],t)for k in A(dm)];_o=[B(cN[c],t)%3 for c in A(6)];S=0
		for q in A(P):
			if t[q]&1:S^=_d[q]
		aF={};aT=0;vv=[0]*dm
		def et(k,e,c):
			nonlocal aT;d=sq(e*iL[k]);b,a=ce(c-d),fl(c+d)
			if k==0:
				if b<=a:aF[g(vv[1:])]=(b,a);aT+=a-b+1
				return
			h=L[k]
			for f in A(b,a+1):
				if(i:=e-(f-c)**2*h)>=V:vv[k]=f;et(k-1,i,ag[k-1]-C(R[a][k-1]*vv[a]for a in A(k,dm)))
		et(dm-1,o,ag[dm-1])
		if not aT:continue
		x=[0]*dm;lb=[V]*dm;hb=[V]*dm
		for k in A(dm-1,-1,-1):Z=ag[k]-C(R[a][k]*x[a]for a in A(k+1,dm));x[k]=fl(Z);T=bs[dm-1-k];U=j((1<<T)-1,n((Z-x[k])*(1<<T)));lb[k]=U*l[dm-1-k];hb[k]=(U+1)*l[dm-1-k]
		bo=ce(o/m)*m;be=0;cJ=aF.pop;ee=[0]*dm
		def eb(k,s,h,m,Uc,pc):
			nonlocal be,aA;t=sq(s*iL[k]);p,n=ce(h-t),fl(m+t)
			if k==0:
				if p<=n:
					v=x[1]+ee[1];b=x[0]+p;a=x[0]+n;j=a-b+1;q=cJ(g(x[a]+ee[a]for a in A(1,dm)),E)
					if q is not E:
						l,i=q
						if b>l:aA+=(i if i<b-1 else b-1)-l+1
						if a<i:aA+=i-(l if l>a+1 else a+1)+1
					d=(x[2]+ee[2])%3;F=(M3[Uc[0]+d*ct]*3+M3[Uc[3]+d*cw])*9;G=(M3[Uc[1]+d*cu]*3+M3[Uc[4]+d*cx])*9;H=(M3[Uc[2]+d*cv]*3+M3[Uc[5]+d*cy])*9;o=(v%3)*3+b%3;I,y,f=bR[((cz[F+o]|bP[G+o]|bQ[H+o])<<6)|(pc^(a0[1]if v&1 else 0)^(a0[0]if b&1 else 0))];be+=f[j]if j<=16 else j//6*y+f[j%6]
				return
			B=L[k]
			for e in A(p,n+1):
				r=V if h<=e<=m else(h-e if e<h else e-m)
				if(D:=s-r*r*B)<V:continue
				ee[k]=e;vk=x[k]+e;w=[(Uc[c]+(vk%3)*a9[k][c])%3 for c in A(6)]if k>=3 else Uc;z=pc^(a0[k]if(k>=2 and vk&1)else 0);u=C(R[a][k-1]*ee[a]for a in A(k,dm));eb(k-1,D,lb[k-1]-u,hb[k-1]-u,w,z)
		eb(dm-1,bo,lb[dm-1],hb[dm-1],_o,S)
		if aF:aA+=C(a-b+1 for b,a in aF.values())
		d+=aT;f+=be;G+=O;H+=ce(be/7.);_a+=_t8c(be,0);W+=_t8c(be,1);_b+=_t8c(be,2)
	u=N(1,d);return aA,f/u,G/u,H/u,_a/u,W/u,_b/u
