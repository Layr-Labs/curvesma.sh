from math import sqrt as es,ceil as eu,floor as ev,log2 as ew;eq=tuple;dH='pp3i_pkt pp3i_pkt_nols64 pp3i_emit t4_oh c6 c6_nols64 c6e c6e_nols64 c11e c11e_nols64';dL='max_node_log2';e1='sha_ok';e4='n_strips';e9='W29_PKT7D_ON';ea='shells'
_k='kernels_w27.s';_m='kernels_w23.s';_n='grand_miss';_o='W28_B2_ON';dU='clat_445_6625_bound_ok';_i=divmod;_j=bool;_b='clat_415_bound_ok';_c='clat_41_bound_ok';_e='clat_39_bound_ok';_h='ascii';_A='PRICE_CAND';q=None;k=map;V=.0;t=eq;Bs='emit9_step1';DT='chord_enter';DU='max_sa';EM='div_err';EL='t4_geom';T='top_%d';Bt='maxb';Bu='maxb2';Bw='lvs';Bx='wheel_disp4';By=bytearray;AO=list;B9=enumerate;AP=OverflowError;A7=dict;y=False;A0=zip;s=V;p=abs;n=int;j=min;h=any;g=t;a=float;J=True;O=1.;N=max;H=pow;F=round;E=q;D=len;C=sum;A=range;import math as P,random,struct as BB,stor_bound as I;Mt=[24,71,64,92,71,69,67,65,63,61,59,92];Je=A7(chord_enter=0,emit9_step1=7,emit9_step2=7,emit9_step3=7,emit9_last=5,emit8_step1=6,emit8_step2=6,emit8_step3=6,emit8_last=4,wheel_disp4=4,wheel_skip1_stub=2,wheel_skip2_stub=2);ai=1<<39;ah=n(2.**66.5);I4=83.61;dY=[[A/I.Hx for A in A]for A in I.G]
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
			R=(L-C+1)//K;M=Q*a(I.Ny);G+=eu(M/R)*1.34+eu(M/a(1<<38))*45.5+16.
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
from array import array as _qa;AU=[0]*512+[eu(es(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)];f=A7(n=0,fail=0,maxb=-999.,n2=0,fail2=0,maxb2=-999.);AE=_qa('Q',[0])*((64<<11)+1)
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
def dP(hb,z,E,l,m,i,lll=J):
	c=random.Random(hb<<20|z<<8|E);g=0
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
	dP._last_rt=j
	if not lll:return g,B,s,Z,q,q,c
	a=H(3,-1,B);K=[1]
	for u in A(5):K.append(K[-1]*j%B)
	U=[C(M._w[D][A]*K[A]for A in A(6))*a%B for D in A(6)];r=U+[-Z*A%B for A in U];v=H(r[0],-1,B);f=[[B if A==0 else 0 for A in A(12)]]
	for W in A(1,12):
		N=-r[W]*v%B
		if N>B//2:N-=B
		f.append([N if A==0 else 1 if A==W else 0 for A in A(12)])
	u,w,x=DESC._d(f,i,1764,1000,y,13,50,((3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16)),J);dP._last_rt=j;return g,B,s,f,w,x,c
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
	h=h and set(PP.FD).issubset(ap);aW=(1<<c)if c>0 else 0;ad=(1<<(c+1))if c>0 else 0;ae=h and c<=29 and(ad*1032<=I.A8);ah=e(r'\.Lw20um:(.*?)\.Lw20us:',v,g);K,b4=aa(ah.group(1)if ah else'');aq=F((K-1.+.09)*1.05,4);bc=F((K-3.+.5)*1.05,4);az=F((K-1.+3.*N(1,b4)+.09)*1.05,4);M,q=aa(i.get('W22_END',''));q=N(1,q);r,_=aa(i.get('W22_LEAF',''));r=N(0,r-1);Q=e(r'\.L_\\pb\\\(\)_mp:(.*?)\.L_\\pb\\\(\)_c001:',i.get('W22_DL3_FAST',''),g);o,a_=aa(Q.group(1)if Q else'');o=N(0,o-1);G=.955*(o+.5+r+M)+.045*46.;b3=N(1,q+a_);ab=F(G*1.05,4);aG=F((G+3.*b3)*1.05,4);aB=30.45;b1=F(30.45+3.*q*1.05,4);L=all('x22'not in i.get(k,'')and'x30'not in i.get(k,'')for k in('WE1','WE5'));X=N(aa(i.get(k,''))[0]for k in('WE0','WK1','WK2','WK3'));aS,aX=aa(i.get('WTL0_A',''));aZ,aI=aa(i.get('WTL0_B',''));C=N(aS,aZ);aJ=C+3*N(1,aX,aI);a6=2 if('WLT4_L'in i and'WTL04_A'in i)else 99
	def _t6(d,h):
		a=i.get(d,'')
		if not a:return 99,99
		b=D(rf(r'\bWE0\b',a));e=D(rf(r'\bLD64_[02]\b',a));f,g=aa(a);c=f-b;return(c if b==h else 99),(c+3*e if b==h else 99)
	af,aH=_t6('W21_T6_DAG_BODY',6);a7,ay=_t6('W21_T6_END_BODY',6);a0,av=_t6('W21_T11_END_BODY',11);O,_=_t6('W21_T3_END_BODY',3);an=_j(af==3 and a7==2 and a0==4 and O==1);Z=e(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',v,g);j=Z.group(1)if Z else'';ag=_j(j and'.rept 256'in j and('LD64_0'in j or'ld64b'in j)and'staddb'in j);aO,aw,aV=1.254,1.257,.375;z=lambda f:(p.parent/f).read_text(encoding=_h);a,at,B=z('kernels_pt.s'),z('kernels_w11_cof_b15.s'),z('kernels_w11_s4.s');b8,b7,aU,b2,_=_cf(a);aN,aF,aT,aQ,_=_cf(at);bb,b9,b0,aP,_=_cf(B);al={m.group(1):m.group(2)for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',a,g)};a4,aR=aa(al.get('W21_T8F',''));T,aY=aa(al.get('W21_T8R',''));Y=N(a4,T)/8.+.07;a2=F(Y*1.05,4);P=F((Y+3.*N(2,aR,aY)/8.+3./64.)*1.05,4);ao=_j('w21_b15_build_batch_fwd_ls64'in a and'w21_b15_build_batch_rev_ls64'in a and a4==11 and T==11 and a2<=PP.W21_B15_BLD and P<=PP.HA);t=e(r'\.Lpf_b64:(.*?)\.Lpf_b8:',a,g);a1,_=aa(t.group(1)if t else'');au=D(rf(r'\bST64_0\b',t.group(1)if t else''));R=e(r'\.Lcq_loop:(.*?)\.Lcq_skip:',a,g);a3=R.group(1)if R else'';V,_=aa(a3);S=_j('w21_pt_build_rem3_fill_ls64_asm'in a and'w21_pt_build_cost_q38_batch_asm'in a and a1==18 and au==8 and 14<=V<=22 and not e(r'\b[us]div\b|\bfsqrt\b',a3)and'w27_norm_f_ls64_asm'in z(_m)and'w27_norm_g_split_ls64_asm'in z(_m));a8=all(s in z(_k)for s in'w32_b15_unfold_full8_ls64_asm w32_b15_unfold_8tab_dir_asm w27_scanzero_12x8_ls64_asm w27_scanzero_64l_nols64_asm w30_polx_7d_get_stub_ptr .Lqj'.split());a9=all(s in B for s in'w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr'.split());aL,aK,ac,W=674,58,707.7,890.4;a5=_j('w32_crt14_p51_priv52_u384_ls64_asm'in z(_k)and ac<=PP.W22_G14_CRT and W<=PP.FI);aA=_j(b8 and b7 and aU and b2 and aN and aF and aT and aQ and bb and b9 and b0 and aP and ao and S and a8 and a9 and a5);b6=_j(ak and ai and aj and l and am and ae and L and ag and an and aA and C==2 and X==4 and a6==2 and 22.65<=ab<=24.5 and G>=.955*(o+.5+r+M)+.045*46.-1e-9 and aq<=21.2);return A7(ok=b6,dmr_sha256=ba[:16],no_x18=ak,no_adrp=ai,no_simd=aj,no_ls64_overlap=l,ls64_ops_checked=U,syms_ok=am,wt_ok=h,we1_ok=L,cells_ok=ae,max_nb=c,max_cells_mir=aW,max_cells_unmir=ad,dr_ok=ag,t6_ok=an,t8_ok=ao,pt_rem3_ok=S,b15u_ok=a8,s4_20_ok=a9,crt14_ok=a5,crt14_ops=aL,crt14_ls64=aK,crt14_billed=ac,crt14_nols64=W,t8_ls64=a2,t8_nols64=P,a_dl3=ab,a_dl3_nols64=aG,b_dl3=aB,b_dl3_nols64=b1,u_up=aq,u_up_nols64=az,ul_up=bc,pp3i_emit=X,pp3i_pkt=C,pp3i_pkt_nols64=aJ,t4_oh=a6,c6=af,c6_nols64=aH,c6e=a7,c6e_nols64=ay,c11e=a0,c11e_nols64=av,c3e=O,dr_lo=aO,dr_hi=aw,dr_nols64_add=aV,rem3_b64_ops=a1,cost_q38_ops=V)
def ae(D,F,G,B=3.,to=2.,c6=4.,c6e=2.,c11e=4.):
	if not F:return V
	e=b=0
	for k in G.values():
		q,t=_i(k,3);e+=q
		if t==2:e+=1
		elif t==1:b+=1
	a=AO(D);c=V;h=0;z=C(a[1:17])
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
					if p is E:v=[Y(m_,S)for m_ in a8];p=g((1764*m(S,v[k]),3528*m(a4,v[k]),3528*m(X,v[k]),a7[k+1],a3[k+1],a5[k+1],3528*m(a2,v[k]),Z[k+1],W[k+1])for k in L);P[0]=p
					d=[t[0]+q*(t[1]+q*t[3])+x*(t[2]+q*t[4]+x*t[5])for t in p];i=[t[6]+q*t[7]+x*t[8]for t in p]
				a=aa+w;G=d[0]+a*(i[0]+a*f[0]);z=d[1]+a*(i[1]+a*f[1]);y=d[2]+a*(i[2]+a*f[2]);F=d[3]+a*(i[3]+a*f[3]);D=d[4]+a*(i[4]+a*f[4]);H=d[5]+a*(i[5]+a*f[5])
				if(G<0 or z<0 or y<0 or F<0 or D<0 or H<0)and not ad((G*e,z*e,y*e,F*e,D*e,H*e),O-u*e,ak,aj):
					C+=1;U=a9([ab[c]+q*a1[c]+x*V[c]+a*a6[c]for c in L]);R=1000*m(U,ac)
					if u+R<=ag and R<=h and all(qv+1000*m(U,a0[k])>=0 for k,qv in B9((G,z,y,F,D,H))):J+=1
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
def ac(hs,O,S,Y,a0):
	if not O:return V
	i,p,e,z,n,Q,Z=Y;F=1e17;l=ae(hs,O,S,e,z,n,Q,Z);q=u=0
	for d in S.values():
		X,H=_i(d,3);q+=X
		if H==2:q+=1
		elif H==1:u+=1
	b=AO(hs);k=C(b[1:17])
	if q==0 and u==0 and k>0:
		for a in A(1,17):
			if b[a]==k and k<161 and p[k]<F:return p[k]if p[k]<l else l
	c=V;I=[y]*17
	for a in A(1,17):
		d=b[a]
		if d>=6:
			if d<161:
				w=0;L=1e18
				for x in A(j(6,d+1)):
					r=d-x
					if r>=6 and i[r]<F and i[r]+(x/3.)*e<L:L=i[r]+(x/3.)*e;w=r
				if w>=6:
					c+=i[w];b[a]=d-w
					if b[a]==0:I[a]=J
			else:
				W,U=_i(d,27);c+=W*i[27];b[a]=U
				if b[a]>=6:h,s=_i(b[a],6);c+=h*n;b[a]=s
	B=0
	for v in A(8):
		o=b[2*v+1]+b[2*v+2]
		if o>=5:
			h,s=_i(o,6)
			if s==5:c+=(h+1)*n;B+=h+1;o=0
			else:c+=h*n;B+=h;o=s
		b[2*v+1]=o;b[2*v+2]=0
	P=C(b[1:17]);T=C(b[1:7])
	if P==0 and q==0 and u==0:
		f=(n-Q)if B>0 else V
		for a in A(1,17):
			if I[a]and hs[a]<161 and p[hs[a]]<F:
				m=i[hs[a]]-p[hs[a]]
				if m>f:f=m
		g=c-f;return g if g<l else l
	t=1e18;N=e+2.
	for K in A(2 if T>=4 else 1):
		M,R=_i(P-4*K,3);G=u
		if R==2:M+=1
		elif R==1:G+=1
		E,D=_i(G,2);f=M+q
		if K:g=(c+z)if(f+E+D==0)else(c+e*f+N*E+e*D+z)
		else:m=c+e*f+N*E;g=(m+e-2.)if D else(m-2.)
		if g<t:t=g
	return t if t<l else l
def _w9c(t,r,s1=0):
	if not t and not s1:return V
	v=r==2;w,z,q,l,f,m=(13,12,10,9,7,6)if v else(11,10,8,7,5,4);y=3 if r==0 else 6;B=14 if r==0 else 17;s=13 if v else 12;b=d=0;c=s1;i=e=g=k=0
	for A in t:
		if A>=14:
			b+=1;d+=s;u,h=_i(A-6,8)
			if u:d+=u*B
			if h:b+=1;d+=11 if h==7 else h+(h+1)//2
		elif A>=7:b+=1;d+=s;p=A-6;b+=1;d+=11 if p==7 else p+(p+1)//2
		elif A==6:b+=1;d+=w
		elif A==5:k+=1
		elif A==4:g+=1
		elif A==3:e+=1
		elif A==2:i+=1
		elif A==1:c+=1
	if k:b+=k;d+=k*z
	a=j(g,c);g-=a;c-=a;b+=a+g;d+=a*(q+m)+g*q;a=j(e,i);e-=a;i-=a;b+=a;d+=a*(l+f);a=j(e,c);e-=a;c-=a;b+=a+e;d+=a*(l+m)+e*l;n,x=_i(i,2);b+=n;d+=n*(f+f)
	if x:o=j(2,c);c-=o;b+=1;d+=f+o*m
	C=(d+(b-1)*y+1)*1.05 if b else V;D=((4.*c+2.*c/7.+(3. if b else 1.))if r==0 else((5. if r==1 else 7.)*c+(6. if b else 1.)))if c>0 else V;return C+D
def ak(cb,ca,c2,aa,cc,aV,ab=E,lk7=0,u01=(0,0),ds8=False):
	x,d5,cx,cp,cu,cD,cI,d7,cH,ct,cE,cW,co,cX,a6,cv,cz,ag,a4,bP,bv,ci,bW,b2,bY,cA,cP,bl,cS,d3,d4,b3,bT,bg,b5,c9,c7,aq,b1,cC,bU,cl,bQ,cf,af,cT,i=cc;b6,U,g,b4,c8=A,E,V,O,N;b0,am,al,c5=cb;aU,aT,aS=32-b0,32-am,32-al;dd,dc,db=(1<<b0)-1,(1<<am)-1,(1<<al)-1;c1=37-c5;bV=bq=bk=bK=bw=bJ=bf=bL=g;c0=aQ=c4=c3=bD=bE=bC=aP=0;d9=c7+af;aI=an;az=ae
	if aa:dn,aw,ax,cr=aa;aL,aF=32-aw,32-ax;d6,cK=(1<<aw)-1,(1<<ax)-1;aA=37-cr;S=(am==aw);ay=(al==ax)
	else:aA=0;S=ay=J
	for G,cd,aJ,aH,ck,d8,cQ,cL,ao,bs,c6,b7,bS,ap,bB,a8,df,dg,dh,di,dj,dk,cN,p in ca:
		if c2:
			if G==0:bD+=1
			c4+=1
			if p>=(1<<37):c3+=1
		F=((p>>c1)+1)<<c1
		if F<p:F=p
		bH=((c6-(b7<<32))>>aU)&dd;bG=((bS-(ap<<32))>>aT)&dc;bF=((bB-(a8<<32))>>aS)&db;bc,bo=bH<<aU,((bH+1)<<aU)-1;bN,bA=bG<<aT,((bG+1)<<aT)-1;bn,bz=bF<<aS,((bF+1)<<aS)-1
		if aa:
			s=((p>>aA)+1)<<aA
			if s<p:s=p
			av=F if F>=s else s
			if S:aY,aX=bN,bA
			else:by=((bS-(ap<<32))>>aL)&d6;aY,aX=by<<aL,((by+1)<<aL)-1
			if ay:aZ,b8=bn,bz
			else:bh=((bB-(a8<<32))>>aF)&cK;aZ,b8=bh<<aF,((bh+1)<<aF)-1
			aG=K=aD=cs=bI=0;bX=[0]*17;ar={};a5=g;cw=ar.get
		else:av,s=F,0
		aN=m=aK=a1=T=0;X=[0]*17;z={};Q=g;ce=cd.get;cn=z.get;ch=bs.get;dr={}if lk7 else U;do={}if(lk7 and aa)else U;ds=dw=0;dq,dt=u01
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
		for bm in(-1,1):
			cB=0 if bm<0 else 1
			for dm in b6(121):
				k=cB+bm*dm;ai=k<<32;bj=(bc-ai)if ai<bc else((ai-bo)if ai>bo else 0);a9=0 if bj<=bP else((((bj-bP)>>13)**2)*ci)>>64
				if a9>av:break
				aR=F-a9;aC=s-a9;bx=av-a9;t=bN-a6*k;a7=bA-a6*k;I=t if S else aY-a6*k;ak=a7 if S else aX-a6*k;d2=(I if I<t else t)>>32;d=b7+k;w=d%3;cR=(k%3)*9;de=(x[df+w*cu]*3+x[di+w*d7])*9;cU=(x[dg+w*cD]*3+x[dj+w*cH])*9;cy=(x[dh+w*cI]*3+x[dk+w*ct])*9;cq=cN^(co if(d&1)else 0);cm=-cv*k;cJ=ck+d*(d8+d*cA);cg=cQ+d*cS;cj=cL+d*d3
				for a3 in(-1,1):
					cY=0 if a3<0 else 1
					for dl in b6(121):
						a0=d2+cY+a3*dl;c=a0<<32;bi=(t-c)if c<t else((c-a7)if c>a7 else 0);W=0 if bi<=a4 else((((bi-a4)>>13)**2)*bv)>>64
						if S:R=W
						else:bu=(I-c)if c<I else((c-ak)if c>ak else 0);R=0 if bu<=a4 else((((bu-a4)>>13)**2)*bv)>>64
						if W>bx and R>bx:
							if(a3<0 and c<t and c<I)or(a3>0 and c>a7 and c>ak):break
							continue
						f=ap+a0;ad=cm-cz*a0;D=Z=False
						if W<=aR:b_=bY(((((aR-W)*bW)>>64)+1)<<52)+1;C=(bn+ad-ag-b_+b2-1)>>32;B=(bz+ad+ag+b_)>>32;D=C<=B
						if aa and R<=aC:
							if ay and R==W and aC==aR:H,L,Z=C,B,D
							else:bM=bY(((((aC-R)*bW)>>64)+1)<<52)+1;H=(aZ+ad-ag-bM+b2-1)>>32;L=(b8+ad+ag+bM)>>32;Z=H<=L
						if not(D or Z):continue
						P=ce((d<<20)|(f&0xFFFFF));aM=(f%3)*3;da=cq^(cW if(f&1)else 0);cZ=cJ+f*(cg+f*cP);a_=cj+f*d4;c_=de+aM;d0=cU+aM;d1=cy+aM;cF=((1,C,B),(2,H,L))if(D and Z and(C!=H or B!=L))else(((3,C,B),)if(D and Z)else(((1,C,B),)if D else((2,H,L),)));l=U
						for o,r,at in cF:
							b=a8+r;au=a8+at;a=au-b+1
							if P is not U:
								b9=b if b>P[0]else P[0];bb=au if au<P[1]else P[1]
								if b9<=bb:
									br=bb-b9+1
									if o&1:aN+=br
									if o&2:aG+=br
							aE=b%3;aB,cO,bO=cX[((d5[c_+aE]|cx[d0+aE]|cp[d1+aE])<<6)|(da^(cE if(b&1)else 0))];e=bO[a]if a<=16 else(a//6)*cO+bO[a%6]
							if e:
								v=cZ+b*(a_+b*bl);q=a_+b*b3;M=v+(a-1)*(q+(a-1)*bl);n=u=0
								if v>bg or M>bg:
									if v>bT and M>bT and(q>=0 or q+(a-1)*b3<=0):n=e
									elif o==3:n,u=aI(v,q,M,d,f,b,a,aB,e,aJ,aH,ao,aV)
									elif o==2 and l is not U and r<=l[0]and l[1]<=at:cV,cM=aI(v,q,M,d,f,b,a,aB,e,aJ,aH,ao,aV,(l[0]-r,l[1]-r+1));n,u=l[2]+cV,l[3]+cM
									else:
										bt=(d,f,b,a);ah=ch(bt)
										if ah is U:ah=aI(v,q,M,d,f,b,a,aB,e,aJ,aH,ao,aV);bs[bt]=ah
										n,u=ah
								if o==1:l=(r,at,n,u)
								a2=d9*e;aj=0 if a<=16 else(((cR+(a0%3)*3+(r%3))<<10)|(a if a<1023 else 1023))
								if e<=16:j,Y=1,1
								else:j=(e+15)>>4;Y=j&1
								if o&1:
									m+=1
									if lk7:ds+=_g7(dr,d,f,b,a,aB,e)
									if a<=16:X[a]+=1
									else:z[aj]=cn(aj,0)+1
									a1+=e;Q+=(2. if aK==0 else 4.)+a2 if j==1 else(3.*j if Y==0 else 3.*j+(-1. if aK==0 else 1.))+a2;aK^=Y;T+=n;aP+=u
								if o&2:
									K+=1
									if lk7:dw+=_g7(do,d,f,b,a,aB,e)
									if a<=16:bX[a]+=1
									else:ar[aj]=cw(aj,0)+1
									cs+=e;a5+=(2. if aD==0 else 4.)+a2 if j==1 else(3.*j if Y==0 else 3.*j+(-1. if aD==0 else 1.))+a2;aD^=Y;bI+=n;aP+=u
		if aN<G:aQ+=(G-aN)
		bp=a1-T
		if lk7:
			dz=AO(dr.values());_wb=[c_ for c_ in dz if c_>=3]if(ds8 and u01==(0,0))else[];dx=[c_ for c_ in dz if c_<3]if(ds8 and u01==(0,0))else dz;du=sum(_wb);dp=c8(0,bp-du);dD=sum(5.32+1.05*_t8c(c_,0)for c_ in _wb);dE=sum(5.32+1.05*_t8c(c_,1)for c_ in _wb);dF=sum(5.32+1.05*_t8c(c_,2)for c_ in _wb);dy=dD+_w9c(dx,0,ds);dB=dE+_w9c(dx,1,ds);dC=dF+_w9c(dx,2,ds)
			if c2:bE+=a1;bC+=T;bq+=dB+(af+cT)*dp
			ba=dy+af*dp;bV+=ba;bK+=dy+af*c8(0,a1-du);bk+=dC+(af+2.)*dp;bw+=dy+af*c8(0,a1-du);c0+=G
		else:
			aO=(3.*m+(b4 if(m&1)==0 else g))if m>0 else g;bR=ac(X,m,z,ab[0],y)if ab else az(X,m,z,b5,aq,b1,bU,bQ)
			if c2:bE+=a1;bC+=T;cG=ac(X,m,z,ab[1],J)if ab else az(X,m,z,c9,aq+3.,cC,cl,cf);bq+=Q-(aO-cG)-af*T+cT*bp
			ba=Q-(aO-bR)-af*T;bV+=ba;bK+=Q-(aO-bR);bk+=ba+2.*a1+2.*bp;bw+=Q;c0+=G
		if aa:
			if aG<G:aQ+=(G-aG)
			if lk7:
				dA=AO(do.values());dv=_w9c(dA,0,dw);bJ+=dv+af*(cs-bI);bf+=dv+af*cs;bL+=dv+af*cs
			else:
				bd=(3.*K+(b4 if(K&1)==0 else g))if K>0 else g;aW=az(bX,K,ar,b5,aq,b1,bU,bQ);bJ+=a5-(bd-aW)-af*bI;bf+=a5-(bd-aW);bL+=a5
	h=c8(1,c0);bZ=(i+bV/h,i+bq/h,i+bk/h,i+bK/h,i+bw/h);be=(aQ,c4,c3,bD,bE,bC,aP);return(bZ,(i+bJ/h,g,g,i+bf/h,i+bL/h),be)if aa else(bZ,U,be)
def _b78(b,o,e,a,c):
	u=lambda z:z-b if z>b//2 else z;F=H(o[1],-1,b);d=(1,6,7,8,9,10,11)if a==7 else(1,0,6,7,8,9,10,11);q=D(d);v=[[b]+[0]*(q-1)]+[[u(-o[x]*F%b)]+[1 if w==z else 0 for w in A(1,q)]for z,x in B9(d[1:],1)];s=[[e[L][w]for w in d]for L in d]
	if a==8 and c>1:s[1][1]+=c*e[0][0]
	j=[]
	for r in dR(v,s,0)[0]:
		l=[0]*12
		for z,x in B9(d):l[x]=r[z]
		j.append(l)
	if a==8 and c==1:j[0],j[1]=j[1],j[0]
	for x in((0,2,3,4,5)if a==7 else(2,3,4,5)):l=[0]*12;l[1]=u(-o[x]*F%b);l[x]=1;j.append(l)
	return j
def _ev1(L,p,cw,b,s,e7,bz,WP,da,aO,b2,d4,e0,dM,e3,dX,a5,Q,u,t1,Z,cg,f,bV,T,bD,b6,aP,bO,bX,cA,cx,dd,dN,cz,qf):
	S=a(s);ci=.85*S;bF=.69*S;m=P.sumprod;z=lambda m_,v_:(m(m_[0],v_),m(m_[1],v_),m(m_[2],v_),m(m_[3],v_),m(m_[4],v_),m(m_[5],v_));h=[2.**(ew(bz[12-k]/bz[12])+.5*(ew(p[k])-k*e7))for k in A(1,12)];D=[[(cw[i][k]<<32)//p[k+1]if i>k else 0 for k in A(12)]for i in A(12)];aY=[[cw[i][k]/p[k+1]if i>k else V for k in A(12)]for i in A(12)];d=[p[k+1]/p[k]for k in A(12)];c4=[j((1<<64)-1,(p[k+1]<<64)//(p[k]*s))for k in A(12)];d1=[((p[k]*s<<38)+p[k+1]-1)//p[k+1]for k in A(12)]
	if d1[0]>=(1<<63)or d1[0]<=0:return E
	b1=[0]*12
	for k in A(11,-1,-1):b1[k]=P.isqrt((p[k]*s+p[k+1]-1)//p[k+1])+1+C((b1[q]+1)//2 for q in A(k+1,12))
	b4=[C(b1[q]for q in A(k+1,12))+1 for k in A(12)];K=_aq(L);o=[dZ(v,WP)for v in L];e6=[[K[11-q][c]for q in A(9)]for c in A(6)];dG=[o[11-q]for q in A(9)];dx,aA,dy,aB,aC,dz=K[0];dT,cD,cR,eo,cU,cI=K[1];cN,cX,dj,dr,dh,cL=K[2];e5,cP,cF=dS(dx,aB,dT,eo),dS(aA,aC,cD,cU),dS(dy,dz,cR,cI);bZ,bH,bI=D[2][1],D[2][0],D[1][0];cG,dJ,cH=aY[2][1],aY[2][0],aY[1][0];bS,bY,dV=d[2],d[1],d[0];cK,cJ,dK=O/bS,O/bY,O/dV;dO=[O/es(d[k])for k in A(12)];bu=[[D[i][k]for i in A(11,k,-1)]for k in A(12)];I=[[aY[i][k]for i in A(11,k,-1)]for k in A(12)];N,t,X=L[0][:6],L[1][:6],L[2][:6];dF,cS,dl=L[0][6:],L[1][6:],L[2][6:];b9,bf,e,bd,bg,bi=[],[],[],[],[],[]
	for m_ in d4:aD=z(m_,X);ag=z(m_,t);v0=z(m_,N);b9.append(1764*m(X,aD));bf.append(1764*m(t,ag));e.append(1764*m(N,v0));bd.append(3528*m(X,ag));bg.append(3528*m(X,v0));bi.append(3528*m(t,v0))
	by=g(g(L[11-q][c]for q in A(9))for c in A(12));dg=es(S)+.5*es(C(d[3:12]));n=[];ch=bJ=0;B=cg.gauss;dt=cg.random
	while ch<Z and bJ<Z*40:
		bJ+=1;bp=(B(0,1),B(0,1),B(0,1),B(0,1),B(0,1),B(0,1),B(0,1),B(0,1),B(0,1));cV=dg*(dt()**(O/9.))/es(m(bp,bp));r=[];l=S;cm=J
		for bs in A(9):
			k=11-bs;ce=-m(I[k],r)if bs else V;ct=F(ce+bp[bs]*cV*dO[k]);r.append(ct);l-=(ct-ce)**2*d[k]
			if l<=V:cm=y;break
		if not cm:continue
		ch+=1;bb=-m(I[2][:9],r);dq=-m(I[1][:9],r);dm=-m(I[0][:9],r);az=es(l*cK);cq=0;c9={}
		for M in A(eu(bb-az),ev(bb+az)+1):
			bl=l-(M-bb)**2*bS
			if bl<V:continue
			bh=dq-cG*M;r1=es(bl*cJ)
			for bw in A(eu(bh-r1),ev(bh+r1)+1):
				b_=bl-(bw-bh)**2*bY
				if b_<V:continue
				bQ=dm-dJ*M-cH*bw;r0=es(b_*dK);bt=eu(bQ-r0);bq=ev(bQ+r0)
				if bt<=bq:cq+=(bq-bt+1);c9[(M<<20)|(bw&0xFFFFF)]=(bt,bq)
		bk=[m(r,by[c])for c in A(6)];dp=[m(r,by[6+c])for c in A(6)];aE=z(aO,bk);c1=-m(bu[2][:9],r);d_=-m(bu[1][:9],r);cO=-m(bu[0][:9],r);b5=c1>>32;c7=d_-bZ*b5;c6=c7>>32;c8=cO-bH*b5-bI*c6;d3=c8>>32;bT=0
		for q in A(9):
			if r[q]&1:bT^=dG[q]
		n.append((cq,c9,bk,dp,1764*m(bk,aE),3528*m(X,aE),3528*m(t,aE),3528*m(N,aE),[E],{},c1,b5,c7,c6,c8,d3,*(m(e6[q],r)%3 for q in A(6)),bT,j((1<<38)-1,eu(l/S*a(1<<38))+(1<<21))))
	aX=C(h[3:11]);ba=(aX-h[3])+h[10];aM=f*h[2]+bV*h[3]+bX*(b6*aX+aP*ba);Y=cA*h[2]+cx*h[3]+b6*aX+aP*ba;cy=T*h[2]+bD*h[3]+bX*(bO*aX+aP*ba);bA=a5.__getitem__;d6,d5,d0,d8,cZ,cW,du,cC,dY,dc=(a(bA(k))for k in dH.split());import pt_pop as PP;H=(aq,e5,cP,cF,cN,cX,dj,dr,dh,cL,o[0],o[1],o[2],da[o[0]],bZ,bH,bI,b4[0],b4[1],b4[2],c4[1],c4[2],d1[0],1<<32,P.isqrt,b9[0],bf[0],e[0],bd[0],bg[0],bi[0],2*e[0],ci,bF,d6,d5,d0,d8,cZ,cW,du,cC,dY,dc,dd,dN,cz);G=(e[0],2*e[0],s,S,ci,bF,O/S,b2,g(e[1:]),b9,bd,bf,bg,bi,X,t,N,dl,cS,dF,e0,dM,e3,dX,PP.Kv,m,es,ev,PP.MD,z);a0=(qf==0 and b>0 and PP._w29_on(globals()['M']));ei=(0,0)if a0 else((L[0][0],L[1][0])if b else(0,0))
	if u==t1:R,W,H_=ak(u,n,J,E,H,G,Q,b,ei,a0);W=R
	elif u[0]==t1[0]:R,W,H_=ak(u,n,J,t1,H,G,Q,b,ei,a0)
	else:R,U,di=ak(u,n,J,E,H,G,Q,b,ei,a0);W,U,df=ak(t1,n,y,E,H,G,Q,b,ei,a0);H_=g(x+w for x,w in A0(di,df))
	return(R[0]+aM,R[1]+cy,R[2]+aM,R[3]+aM,R[0]+Y,W[0]+aM,W[0]+Y,W[3]+Y,W[4]+Y,h[2]),H_
def Ev(d9,ac=24,aa=10,nodes_per_orb=24,hb=20261223,spot_draws=None,force_v22=False):
	dI,t,z,Z=d9,ac,aa,nodes_per_orb;import pt_pop as PP;a5=FS(dI);l=_j(PP.W25_CLAT_STACK_ON and not force_v22);cs=_j(l and getattr(PP,_o,y));eb=_j(cs and getattr(PP,e9,y));K=_j(PP.W23_CLAT_VAR_RED_ON and not force_v22 and'w23_clat'in M.load_data()and t==24 and Z==24 and hb==20261223);z=11 if(l and not K and t==24 and z==10 and Z==24 and hb==20261223)else z;an=spot_draws if spot_draws is not E else(2 if K and aa==2 else z);bj=(a5['dmr_sha256'],t,z,Z,hb,l,K,cs,eb,an)
	if bj in ab:b=A7(ab[bj]);aJ,aK,aV=(PP.W25_CLAT_415,PP.W25_CLAT_410,PP.W25_CLAT_39)if l else((PP.W23_CLAT_415,PP.W23_CLAT_410,PP.W23_CLAT_39)if K else(PP.W22_CLAT_415,PP.W22_CLAT_410,PP.W22_CLAT_39));b[_b]=b['clat_415_u3']<=aJ;b[_c]=b['clat_41_u3']<=aK;b[_e]=b['clat_39_u3']<=aV;b['clat_445_6625_bound']=PP.W27_CLAT_HI;b[dU]=(b['clat_445_6625_u3']<=PP.W27_CLAT_HI)if l else J;b['ok']=_j(a5['ok']and b[_n]==0 and b['live_drain_fn']==0 and b.get('w23_spot_ok',J)and b[_b]and b[_c]and b[_e]and b[dU]);return b
	WP=ap();da=am()
	def _p2v(c):
		d=e=0
		for b in A(3):
			h=WP[b];f=g=0
			for a in A(6):
				if(h>>a)&1:f^=(c[a]&1);g^=(c[6+a]&1)
			d|=(f<<b);e|=(g<<b)
		return d|(e<<3)
	c2=M.load_data()[EL];X,b2,U,U,U,d2=M._a(c2);e3,dX=PP.KJ(c2);b3=A(6);e0=PP.I6(X);dM=g(PP.I6(m_)for m_ in b2);dn=PP.MD;a1=n(F(1764*a(I.HL)**2*d2));S=a(a1);ci=.85*S;bF=.69*S;e7=ew(a1);bz=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];dA=[(39.,41.),(41.,41.5)]+[(41.5+s*(26.25/t),41.5+(s+1)*(26.25/t))for s in A(t)];bA=a5.__getitem__;f,bV,b6,aP,T,bD,bO,dk,ds,dN=(bA(k)for k in'a_dl3 b_dl3 u_up ul_up a_dl3_nols64 b_dl3_nols64 u_up_nols64 dr_lo dr_hi dr_nols64_add'.split());cA,cx=27.2423,28.5;ao=(aj(PP.Ib,y),aj(PP.Ib,J))if l else E
	if l:f,bV,T,bD=PP.HT,PP.M5,PP.Gl,PP.KV;b6,aP,bO,dN=(PP.HX,PP.HR,PP.H4,PP.dG)if eb else(PP.NC,PP.Mq,PP.Me,dN)
	bX=1.0005 if l else 1.;d6,d5,d0,d8,cZ,cW,du,cC,dY,dc=(a(bA(k))for k in dH.split());de=PP.IM;aS=PP.IO;a3=PP.FD;d7=1<<21;c_=1<<32;cY=a(1<<38);ck=P.isqrt;m=P.sumprod;sq=es;ar=eu;aW=ev;bx=ew;cT=O/9.;e2=PP.Kv;cB=O/S;M3=aq;a4=lambda m_,v_:(m(m_[0],v_),m(m_[1],v_),m(m_[2],v_),m(m_[3],v_),m(m_[4],v_),m(m_[5],v_));d4=(X,)+g(b2);bo=b7=bU=bR=bN=bn=bM=0;ps=[];G=M.load_data()['w23_clat']if K else E;e=G['nd']if K else z;ef=G.get('mids')if K else E;ee=[];G2=[[0]*12 for _ in A(12)];eh=[[0]*12 for _ in A(12)];eg=[[0]*12 for _ in A(12)]
	for R in A(6):
		for W in A(6):G2[R][W]=1764*X[R][W];G2[6+R][6+W]=1000*X[R][W];eh[R][W]=3528*X[R][W];eh[6+R][6+W]=1000*X[R][W];eg[R][W]=1764*X[R][W];eg[6+R][6+W]=2000*X[R][W]
	G7=[[G2[R][W]for W in(1,6,7,8,9,10,11)]for R in(1,6,7,8,9,10,11)];em=((3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16));ej=((0,0,0),(0,0,1),(0,0,2),(7,1,0),(7,2,0),(8,1,4),(8,1,16),(8,1,64),(8,1,256),(8,1,1024),(8,2,4),(8,2,16),(8,2,64),(8,2,256),(8,2,1024),(0,0,-1));a9=((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0));ad=((0,1,1),(0,1,-1),(1,2,1),(1,2,-1),(0,2,1),(0,2,-1));ag={18:.48,19:.55,20:.72,21:.84,22:1.05,23:1.32,24:1.48,25:2.}
	def _qf(d):b=[2.**(bx(bz[12-c]/bz[12])+.5*(bx(d[c])-c*e7))for c in A(1,12)];a=C(b[3:11]);return f*b[2]+bV*b[3]+bX*(b6*a+aP*(a-b[3]+b[10]))
	_dlon=_j(eb and getattr(PP,'W56_DEEPLLL_CLAT_ON',J))
	def _dgs(B,G):
		n=D(B);v=[E]*n;g=[E]*n;u=[[V]*n for _ in A(n)];r=[V]*n
		for k in A(n):
			o=[a(x)for x in B[k]];q=u[k]
			for j in A(k):
				if r[j]>V:z=m(o,g[j])/r[j];q[j]=z;w=v[j];o=[o[i]-z*w[i]for i in A(n)]
			v[k]=o;t=[m(G[i],o)for i in A(n)];g[k]=t;r[k]=m(o,t)
		return u,r
	def _dl(B,G,l=0):
		n=D(B);b=[r[:]for r in B];u,r=_dgs(b,G);k=N(1,l);i=0
		while k<n and i<16:
			for j in A(k-1,-1,-1):
				q=F(u[k][j])
				if q:
					b[k]=[b[k][x]-q*b[j][x]for x in A(n)]
					for y in A(j):u[k][y]-=q*u[j][y]
					u[k][j]-=q
			c=r[k]+C((u[k][j]**2)*r[j]for j in A(l,k));p=-1
			for x in A(l,k):
				if c<(127./128.)*r[x]:p=x;break
				c-=(u[k][x]**2)*r[x]
			if p>=0:b.insert(p,b.pop(k));u,r=_dgs(b,G);k=N(l+1,p);i+=1
			else:k+=1
		for k in A(N(1,l),n):
			for j in A(k-1,-1,-1):
				q=F(u[k][j])
				if q:
					b[k]=[b[k][x]-q*b[j][x]for x in A(n)]
					for y in A(j):u[k][y]-=q*u[j][y]
					u[k][j]-=q
		return b
	def _dlr(B,G,l=0):
		if not _dlon:return dR(B,G,l)
		return dR(_dl(dR(B,G,l)[0],G,l),G,D(B))
	def _dq(w,t,u,a2_,bK_,fd_,lk_=0):
		c=lambda d:_qf(d)+4.*((2.**(-fd_[0]))*sq(d[3]/(d[2]*a1))+(2.**(-fd_[1]))*sq(d[2]/(d[1]*a1))+(2.**(-fd_[2]))*sq(d[1]/(d[0]*a1)));p=[k[:]for k in w];B,G=t,u;y=c(B);M,O,P,Q,R=(4,4,12,11,J)if a2_<=13 else((1,2,12,11,False)if a2_<=18 else(1,1,12,11,False))
		for _ in A(M):
			s,e=_dgs(p,G2);l=[]
			for g in A(lk_,Q):
				for h in A(g+1,j(12,g+P)):
					r=C((s[h][_c]**2)*e[_c]for _c in A(g+1,h))+e[h];q=N(1.,e[g]);l.append((((s[h][g]**2)*e[g]+r)/q,g,h,0))
					for i in(-1,1):l.append(((((1.+i*s[h][g])**2)*e[g]+r)/q,g,h,i))
			l.sort(key=lambda _x:_x[0]);m_=E
			for _,g,h,i in l[:O]:
				n_=[k[:]for k in p]
				if i:n_[h]=[p[g][_q]+i*p[h][_q]for _q in A(12)]
				n_.insert(g,n_.pop(h));n_,x,F_=_dlr(n_,G2,lk_);D_=c(x)
				if D_<y-1e-6:y=D_;m_=(n_,x,F_)
			if m_ is not E:p,B,G=m_
			else:break
		if R:
			s,e=_dgs(p,G2);K_=[]
			for g in A(lk_,9):
				for f_ in(-1,0,1):
					for b in(-1,0,1):
						if f_==0 and b==0:continue
						L_=[f_*p[g][_q]+b*p[g+1][_q]+p[g+2][_q]for _q in A(12)];H_=f_+b*s[g+1][g]+s[g+2][g];I_=b+s[g+2][g+1];S_=H_*H_*e[g]+I_*I_*e[g+1]+e[g+2]
						if S_<.99*e[g]:K_.append((S_/e[g],g,g+2,L_))
			K_.sort(key=lambda _x:_x[0])
			for _,g,h,L_ in K_[:3]:
				n_=[k[:]for k in p];n_[h]=L_;n_.insert(g,n_.pop(h));n_,x,F_=_dlr(n_,G2,lk_);D_=c(x)
				if D_<y-1e-6:y=D_;p,B,G=n_,x,F_;break
		return dR(p,G2,12)
	def _mk_cands(b,K,O,e,a2_,bK_,fd_):
		N=H(3,-1,b);B=[1]
		for _ in A(5):B.append(B[-1]*K%b)
		G=[C(M._w[Q][_a]*B[_a]for _a in A(6))*N%b for Q in A(6)];o=G+[-O*_x%b for _x in G];u=lambda _z:_z-b if _z>b//2 else _z;P=[[b if _a==0 else 0 for _a in A(12)]]+[[u(-o[I]%b)if _a==0 else(1 if _a==I else 0)for _a in A(12)]for I in A(1,12)];i={};n=[]
		if any(_c<192 and ej[_c//12][0]==0 for _c in e):
			g=DESC._d([_r[:]for _r in P],X,1764,1000,y,13,50,em,J)[:3]
			if _dlon:g=dR(_dl(g[0],G2,0),G2,12)
		else:g=E
		_eb_specs=((0, 0, 1, 0), (0, 1, 2, 0), (0, 1, 1, 0), (0, 2, 1, 0), (1, 1, 2, 0), (1, 1, 1, 0), (1, 2, 1, 0), (1, 4, 1, 0), (0, 0, 1, 1), (0, 1, 2, 1), (0, 0, 1, 2), (0, 1, 2, 2), (0, 1, 3, 0))
		for r in e:
			if r>=192:
				if o[1]%b==0:continue
				si_,ko_=_i(r-192,2);k=ko_+1;hk=('eb',si_)
				if hk not in i:
					sd_,nm_,dn_,ab_=_eb_specs[si_];sa_,sb_=((1,1),(2,1),(1,2))[ab_];d_=(1,0,6,7,8,9,10,11);F_=H(o[1],-1,b)
					v_=[[b]+[0]*7]+[[u(-o[x_]*F_%b)]+[1 if w_==z_ else 0 for w_ in A(1,8)]for z_,x_ in B9(d_[1:],1)]
					s_=[[G2[L_][w_]*(sa_ if L_<2 and w_<2 else sb_ if L_>=2 and w_>=2 else 1)for w_ in d_]for L_ in d_]
					if sd_==0:s_[1][1]+=(nm_*s_[1][1])//dn_
					else:s_[0][0]+=(nm_*s_[0][0])//dn_
					j_=[]
					for rr_ in _dlr(v_,s_,0)[0]:
						l_=[0]*12
						for z_,x_ in B9(d_):l_[x_]=rr_[z_]
						j_.append(l_)
					for x_ in(2,3,4,5):l_=[0]*12;l_[1]=u(-o[x_]*F_%b);l_[x_]=1;j_.append(l_)
					i[hk]=j_
				m_,p_,f_=_dlr(i[hk],G2,k)
				if any(m_[_r][_x]!=0 for _r in A(k)for _x in(2,3,4,5)):continue
				n.append((r,k,m_,p_,f_));continue
			v,j=_i(r,12);a,k,c=ej[v]
			if a==0:
				if c==0:m_,p_,f_=g
				elif c==1:
					if'w'not in i:i['w']=dR(_dlr(g[0],eh,0)[0],G2,12)
					m_,p_,f_=i['w']
				elif c==2:
					if'x'not in i:i['x']=dR(_dlr(g[0],eg,0)[0],G2,12)
					m_,p_,f_=i['x']
				elif a2_>=14:m_,p_,f_=_dq(*g,a2_,bK_,fd_)
				else:
					if'w'not in i:i['w']=dR(_dlr(g[0],eh,0)[0],G2,12)
					if'x'not in i:i['x']=dR(_dlr(g[0],eg,0)[0],G2,12)
					q=lambda d:_qf(d)+4.*((2.**(-fd_[0]))*sq(d[3]/(d[2]*a1))+(2.**(-fd_[1]))*sq(d[2]/(d[1]*a1))+(2.**(-fd_[2]))*sq(d[1]/(d[0]*a1)));m_,p_,f_=_dq(*min((g,i['w'],i['x']),key=lambda x_:q(x_[1])),a2_,bK_,fd_)
			else:
				if o[1]%b==0:continue
				h=(a,0 if c<0 else c)
				if h not in i:i[h]=_b78(b,o,G2,a,0 if c<0 else c)
				m_,p_,f_=_dlr(i[h],G2,k)
				if c<0:m_,p_,f_=_dq(m_,p_,f_,a2_,bK_,fd_,k)
				t=(0,2,3,4,5)if a==7 else(2,3,4,5)
				if any(m_[_r][_x]!=0 for _r in A(k)for _x in t):continue
			if j:
				if j<6:l=a9[j];m_=[m_[l[0]],m_[l[1]],m_[l[2]]]+m_[3:]
				else:s,z,D_=ad[j-6];m_=[r_[:]for r_ in m_];m_[s]=[m_[s][_q]+D_*m_[z][_q]for _q in A(12)]
				m_,p_,f_=dR(m_,G2,12)
				if a and any(m_[_r][_x]!=0 for _r in A(k)for _x in((0,2,3,4,5)if a==7 else(2,3,4,5))):continue
			n.append((r,k,m_,p_,f_))
		return n
	for a2,(b0,a_)in B9(dA):
		c5=n(2.**b0)|1;br=n(2.**a_)
		if(br&1)==0:br-=1
		cM=(br-c5)//2+1;e8=.5*(b0+a_);o=15
		for k,dQ in B9(de):
			if e8<=dQ:o=k;break
		dw=[];do=([0,F((a2+1)*(e-1)/(2+t))]if an==2 else[F(i*(e-1)/N(1,an-1))for i in A(an)])if K else A(z);ek=(eq(12*i_ for i_ in A(16))+eq(A(192,218)))if(eb and 4<=a2<=12)else((eq(12*i_ for i_ in A(16))+(192,193))if(eb and a2==13)else((0,180)if(eb and 14<=a2<=20)else(0,)))
		for a7 in do:
			U,cp,U,en,U,U,cg=dP(hb,a2 if a2<2 else a2+2,a7,c5,cM,X,lll=y);dv=dP._last_rt;bK=bx(cp);ep=cg.getstate();el=(ef[a2*e+a7],)if(eb and ef is not E)else ek;ec=E;ed=0
			for a6,a0,L,p,cw in _mk_cands(cp,dv,en,el,a2,bK,a3[o]):
				cg.setstate(ep);dd=dk if bK<=53. else ds;be=dW(cp,dv)if bK<=53. else E;cz=be if(be is not E and be>=V)else V;er=_ev1(L,p,cw,a0,a1,e7,bz,WP,da,X,b2,d4,e0,dM,e3,dX,a5,ao,a3[o],aS[o],Z,cg,f,bV,T,bD,b6,aP,bO,bX,cA,cx,dd,dN,cz,0)
				if er is E:continue
				qt,H_=er
				if ec is E or(H_[0]==0 and H_[6]==0 and qt[0]<ec[0][0]):ec=(qt,H_);ed=a6
			qt,H_=ec;ee.append(ed);bo+=H_[0];bU+=H_[1];bR+=H_[2];bN+=H_[3];bn+=H_[4];bM+=H_[5];b7+=H_[6];dw.append((a7,qt))
		ps.append((b0,a_,dw))
	Y=J;c0=0;aN=0
	if K:
		b8,dD,dC,dE=G['step'],G['s1'],G['s2'],G['zstep'];rw=G['rows'];Y=_j(G[e1]and G['hb']==hb and G['ns']==t and D(rw)==(2+t)*e)
		for a2,(b0,a_,dw)in B9(ps):
			for a7,Q in dw:
				r0,r1,az,dB=rw[a2*e+a7];c0+=1;aN=N(aN,a7);v0,ag,aD=Q[0]-f*Q[9],Q[1]-T*Q[9],Q[2]-f*Q[9]
				if not(v0-1e-6<=r0<=v0+b8+.025 and ag-1e-6<=r1<=ag+b8*abs(G.get('k1',1.))+dD+.04 and aD-1e-6<=az<=aD+b8*abs(G.get('k2',1.))+dC+.08 and Q[9]-1e-7<=dB<=Q[9]+dE+4e-4):Y=y
		Y=Y and aN>=e-1
		def _agg_vr(u,r,s,hi_=67.75):
			b=i=k=V
			for h,(p,o,t)in B9(ps):
				c=N(u,p);d=j(hi_,o)
				if d<=c:continue
				a=P.log(d/c);b+=a;q=rw[h*e:(h+1)*e];m=[x[s]+r*x[3]for x in q];l=C(m)/e;n=C((x-l)**2 for x in m)/(e-1)/e;i+=a*l;k+=a*a*n
			f=i/b;g=sq(k)/b;return F(f,5),F(g,5),F(f+3.*g,5)
		a8,aC,u=_agg_vr(41.5,f,0,67.75);au,aA,ae=_agg_vr(41.,f,0,67.75);av,aB,af=_agg_vr(39.,f,0,67.75);ay=_agg_vr(41.5,T,1,67.75)[2];aw=_agg_vr(41.,T,1,67.75)[2];ax=_agg_vr(39.,T,1,67.75)[2];at=_agg_vr(41.5,f,2,67.75)[2];aH,cv,ah=_agg_vr(44.5,f,0,67.75);aI=_agg_vr(44.5,T,1,67.75)[2];aG=_agg_vr(44.5,f,2,67.75)[2];ak,al,ai=_agg_vr(PP._Z9_HI,f,0,67.75);aE=_agg_vr(PP._Z9_HI,T,1,67.75)[2];aF=_agg_vr(PP._Z9_HI,f,2,67.75)[2];cj=u;bG=u;bW=u;bP=u;cl=a8;cr=u;cn=PP._ae;co=PP._a6
	else:
		def _agg(r,q):
			b=h=i=V
			for o,n,p in ps:
				c=N(r,o);e=j(67.75,n)
				if e<=c:continue
				a=P.log(e/c);b+=a;l=[d[1][q]for d in p];k=C(l)/z;m=C((x-k)**2 for x in l)/(z-1)/z;h+=a*k;i+=a*a*m
			f=h/b;g=sq(i)/b;return F(f,5),F(g,5),F(f+3.*g,5)
		a8,aC,u=_agg(41.5,0);au,aA,ae=_agg(41.,0);av,aB,af=_agg(39.,0);ay=_agg(41.5,1)[2];aw=_agg(41.,1)[2];ax=_agg(39.,1)[2];at=_agg(41.5,2)[2];aH,cv,ah=_agg(44.5,0);aI=_agg(44.5,1)[2];aG=_agg(44.5,2)[2];ak,al,ai=_agg(PP._Z9_HI,0);aE=_agg(PP._Z9_HI,1)[2];aF=_agg(PP._Z9_HI,2)[2];cj=_agg(41.5,3)[2];bG=_agg(41.5,4)[2];bW=_agg(41.5,5)[2];bP=_agg(41.5,6)[2];cl,U,cr=_agg(41.5,7);cn=_agg(41.,8)[2];co=_agg(39.,8)[2]
	aJ,aK,aV=(PP.W25_CLAT_415,PP.W25_CLAT_410,PP.W25_CLAT_39)if l else((PP.W23_CLAT_415,PP.W23_CLAT_410,PP.W23_CLAT_39)if K else(PP.W22_CLAT_415,PP.W22_CLAT_410,PP.W22_CLAT_39));cd=u<=aJ;ca=ae<=aK;cb=af<=aV;cu=(ah<=PP.W27_CLAT_HI)if l else J;bC=A7(ok=_j(a5['ok']and bo==0 and b7==0 and Y and cd and ca and cb and cu),asm=a5,n_lattices=(2+t)*e,w23_spot_lattices=c0,w23_spot_max_kd=aN,w23_spot_ok=Y,nodes_per_orb=Z,grand_miss=bo,live_drain_fn=b7,emitted_tot=bn,emitted_dummy_frac=F(bM/N(1,bn),5),empty_nodes=bN,z2_hi_frac=F(bR/N(1,bU),5),clat_415_mu=a8,clat_415_se=aC,clat_415_u3=u,clat_415_bound=aJ,clat_415_bound_ok=cd,clat_41_mu=au,clat_41_se=aA,clat_41_u3=ae,clat_41_bound=aK,clat_41_bound_ok=ca,clat_39_mu=av,clat_39_se=aB,clat_39_u3=af,clat_39_bound=aV,clat_39_bound_ok=cb,clat_415_nols64_u3=ay,clat_41_nols64_u3=aw,clat_39_nols64_u3=ax,clat_415_nolse_u3=at,clat_445_6625_mu=aH,clat_445_6625_se=cv,clat_445_6625_u3=ah,clat_445_6625_nols64_u3=aI,clat_445_6625_nolse_u3=aG,clat_445_6625_bound=PP.W27_CLAT_HI,clat_445_6625_bound_ok=cu,clat_475_6625_mu=ak,clat_475_6625_se=al,clat_475_6625_u3=ai,clat_475_6625_nols64_u3=aE,clat_475_6625_nolse_u3=aF,clat_475_6625_bound=PP._Z9_HL,clat_475_6625_bound_ok=(ai<=PP._Z9_HL),clat_415_no_da_u3=cj,clat_415_no_dl3_u3=bG,clat_415_no_topt_u3=bW,clat_415_da_only_u3=bP,clat_415_v21_mu=cl,clat_415_v21_u3=cr,clat_41_nopp3i_u3=cn,clat_39_nopp3i_u3=co,_mids=ee,_ps=ps if not K else E);ab[bj]=A7(bC);return bC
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
def dR(B,G,lk=0):
	k=D(B);B=[r[:]for r in B];d=[1]+[0]*k;l=[[0]*k for _ in A(k)];x=P.sumprod;c=0;y=A(k);bl=(k==12 and G[0][6]==0 and G[6][0]==0 and G[0][11]==0 and G[11][0]==0)
	if bl:G0=[r[:6]for r in G[:6]];G1=[r[6:]for r in G[6:]]
	def gs(i):
		bi=B[i]
		if bl:b0,b1=bi[:6],bi[6:];g=[x(r,b0)for r in G0]+[x(r,b1)for r in G1]
		else:g=[x(G[a],bi)for a in y]
		f=l[i]
		for b in A(i+1):
			e=x(g,B[b]);h=l[b]
			for c in A(b):e=(d[c+1]*e-f[c]*h[c])//d[c]
			if b<i:f[b]=e
			else:d[i+1]=e
	b=N(1,lk)
	while b<k:
		while c<=b:gs(c);c+=1
		p=l[b];E=B[b]
		for j in A(b-1,-1,-1):
			z=p[j];v=d[j+1]
			if(z if z>=0 else-z)<<1>v:
				e=((z<<1)+v)//(v<<1)
				if e:
					u=B[j];C=l[j]
					if e==1:
						for i in y:E[i]-=u[i]
						p[j]-=v
						for t in A(j):p[t]-=C[t]
					elif e==-1:
						for i in y:E[i]+=u[i]
						p[j]+=v
						for t in A(j):p[t]+=C[t]
					else:
						for i in y:E[i]-=e*u[i]
						p[j]-=e*v
						for t in A(j):p[t]-=e*C[t]
		if b>lk and 4*d[b+1]*d[b-1]<3*d[b]**2-4*p[b-1]**2:
			B[b],B[b-1]=B[b-1],B[b];h,s=p,l[b-1]
			for j in A(b-1):h[j],s[j]=s[j],h[j]
			f=h[b-1];g=d[b];q=d[b+1];w=(d[b-1]*q+f*f)//g
			for i in A(b+1,c):
				m=l[i];n,o=m[b-1],m[b];m[b-1]=(d[b-1]*o+f*n)//g;m[b]=(q*n-f*o)//g
			d[b]=w;b=N(b-1,lk+1)
		else:b+=1
	while c<k:gs(c);c+=1
	return B,d,l
dT={};_W9C={}
def _t8c(b,m=0):
	if b<=0:return V
	c,p,d,a=(1.,2.,18.,3.)if m==0 else((4.,2.,20.,5.)if m==1 else(4.,4.,36.,5.))
	if b<=7:return p*b+c
	q,r=_i(b,8);k=(q-1)//16;e=q-16*k
	return c+k*a+p*r+d*q+(1. if r and e<16 else V)
def _sbb(v,t,u,mu,e,l,G2,Vb,lR,dim=4,sd_=0,dn_=1,ab_=0,dl=y):
	def _g(B,G):
		n=D(B);w=[E]*n;g=[E]*n;u=[[V]*n for _ in A(n)];r=[V]*n;sp=P.sumprod
		for k in A(n):
			o=[float(x)for x in B[k]];q=u[k]
			for j in A(k):
				if r[j]>V:z=sp(o,g[j])/r[j];q[j]=z;o=[o[i]-z*w[j][i]for i in A(n)]
			w[k]=o;g[k]=[sp(G[i],o)for i in A(n)];r[k]=sp(o,g[k])
		return u,r
	def _d(B,G,lk=0):
		n=D(B);b=[r[:]for r in B];u,r=_g(b,G);k=N(1,lk);ni=0
		def _sr(k):
			for j in A(k-1,-1,-1):
				q=F(u[k][j])
				if q:b[k]=[b[k][x]-q*b[j][x]for x in A(n)];u[k][:j+1]=[u[k][x]-q*(1. if x==j else u[j][x])for x in A(j+1)]
		while k<n and ni<16:
			_sr(k);c=r[k]+C(u[k][j]**2*r[j]for j in A(lk,k));p=-1
			for x in A(lk,k):
				if c<(127./128.)*r[x]:p=x;break
				c-=u[k][x]**2*r[x]
			if p>=0:b.insert(p,b.pop(k));u,r=_g(b,G);k=N(lk+1,p);ni+=1
			else:k+=1
		for k in A(N(1,lk),n):_sr(k)
		return b
	s=H(3,-1,v);o=[C(M._w[i][k]*H(t,k,v)for k in A(6))*s%v for i in A(6)];c=o+[-u*x%v for x in o];g=[1,0,6,7,8,9,10,11];d=H(c[1],-1,v);f=lambda z:z-v if z>v//2 else z;sa_,sb_=((1,1),(2,1),(1,2))[ab_];h=[[G2[i][k]*(sa_ if i<2 and k<2 else sb_ if i>=2 and k>=2 else 1)for k in g]for i in g]
	if sd_==0:h[1][1]+=(mu*h[1][1])//dn_
	else:h[0][0]+=(mu*h[0][0])//dn_
	if e:
		if not l:
			j=[1,6,7,8,9,10,11];J=[[G2[i][k]for k in j]for i in j];I=dR([[v]+[0]*6]+[[f(-c[x]*d%v)]+[1 if k==q else 0 for k in A(1,7)]for q,x in B9(j[1:],1)],J)[0]
			l.append(_d(I,J,0)if dl else I)
		m=dR([[r[0],0]+r[1:]for r in l[0]]+[[f(-c[0]*d%v),1,0,0,0,0,0,0]],h,e)[0]
		if dl:m=_d(m,h,e)
	else:
		m=dR([[v]+[0]*7]+[[f(-c[x]*d%v)]+[1 if k==q else 0 for k in A(1,8)]for q,x in B9(g[1:],1)],h)[0]
		if dl:m=_d(m,h,0)
	b=[]
	for r in m:
		a=[0]*12
		for q,x in B9(g):a[x]=r[q]
		b.append(a)
	for x in(2,3,4,5):a=[0]*12;a[1]=f(-c[x]*d%v);a[x]=1;b.append(a)
	b,n,p=dR(_d(dR(b,G2,dim)[0],G2,dim),G2,12)if dl else dR(b,G2,dim);return b,n,p,[(Vb[12-k]/Vb[12])*2.**(.5*(ew(n[k])-k*lR))for k in A(1,12)]
def _ssk(ap_,D1,bN,c4,no,R2,WP,at,hm,dm):
	fl=ev;ce=eu;sq=es;B=P.sumprod;bs=hm[:dm];w=random.Random(c4);L=[a(D1[k+1])/a(D1[k])for k in A(12)];R=[[a(bN[i][k])/a(D1[k+1])if i>k else V for k in A(12)]for i in A(12)];X=[O/sq(L[k])for k in A(12)];r=a(R2);od=12-dm;h=sq(r)+.5*sq(C(L[dm:12]));iL=[O/L[k]for k in A(dm)];l=[2.**(-b)for b in bs];m=r*2.**(-hm[dm]);a9=_aq(ap_);a0=[dZ(v,WP)for v in ap_];af=[[R[11-q][k]for q in A(od)]for k in A(12)];cN=[[a9[11-q][c]for q in A(od)]for c in A(6)];Y=[a0[11-q]for q in A(od)];Z,c0,c1,c2,cF,c3=a9[0];co,cp,cq,ax,cr,cs=a9[1];ct,cu,cv,cw,cx,cy=a9[2];cz,bP,bQ,bR=dS(Z,c2,co,ax),dS(c0,cF,cp,cr),dS(c1,c3,cq,cs),at[a0[0]];M3=aq;d=f=aA=z=D=0;G=H=tl=W=tv=V;u_g=w.gauss;bY=w.random
	while z<no and D<no*50:
		D+=1;s=g(u_g(0,1)for _ in A(od));bZ=h*(bY()**(O/od))/sq(B(s,s));t=[];o=r;I=J
		for p in A(od):
			k=11-p;K=-B(af[k][:p],t)if p else V;M=F(K+s[p]*bZ*X[k]);t.append(M);Q=M-K;o-=Q*Q*L[k]
			if o<=V:I=y;break
		if not I:continue
		z+=1;ag=[-B(af[k],t)for k in A(dm)];cM=[B(cN[c],t)%3 for c in A(6)];S=0
		for q in A(od):
			if t[q]&1:S^=Y[q]
		aF={};aT=0;vv=[0]*dm
		def et(k,rm,cr):
			nonlocal aT
			rd=sq(rm*iL[k]);lk,hk=ce(cr-rd),fl(cr+rd)
			if k==0:
				if lk<=hk:aF[g(vv[1:])]=(lk,hk);aT+=hk-lk+1
				return
			Lk=L[k]
			for v in A(lk,hk+1):
				if(nr:=rm-(v-cr)**2*Lk)>=V:vv[k]=v;et(k-1,nr,ag[k-1]-C(R[j_][k-1]*vv[j_]for j_ in A(k,dm)))
		et(dm-1,o,ag[dm-1])
		if not aT:continue
		x=[0]*dm;lb=[V]*dm;hb=[V]*dm
		for k in A(dm-1,-1,-1):sh=ag[k]-C(R[j_][k]*x[j_]for j_ in A(k+1,dm));x[k]=fl(sh);T=bs[dm-1-k];U=j((1<<T)-1,n((sh-x[k])*(1<<T)));lb[k]=U*l[dm-1-k];hb[k]=(U+1)*l[dm-1-k]
		bo=ce(o/m)*m;be=0;cJ=aF.pop;ee=[0]*dm
		def eb(k,rm,al,ah,Uc,pc):
			nonlocal be,aA
			rd=sq(rm*iL[k]);lk,hk=ce(al-rd),fl(ah+rd)
			if k==0:
				if lk<=hk:
					v1=x[1]+ee[1];K0=x[0]+lk;ac0=x[0]+hk;dl=ac0-K0+1;bc=cJ(g(x[j_]+ee[j_]for j_ in A(1,dm)),E)
					if bc is not E:
						tl,th=bc
						if K0>tl:aA+=(th if th<K0-1 else K0-1)-tl+1
						if ac0<th:aA+=th-(tl if tl>ac0+1 else ac0+1)+1
					Q2=(x[2]+ee[2])%3;bT=(M3[Uc[0]+Q2*ct]*3+M3[Uc[3]+Q2*cw])*9;bU=(M3[Uc[1]+Q2*cu]*3+M3[Uc[4]+Q2*cx])*9;bV=(M3[Uc[2]+Q2*cv]*3+M3[Uc[5]+Q2*cy])*9;aM=(v1%3)*3+K0%3;_,bX_,aa_=bR[((cz[bT+aM]|bP[bU+aM]|bQ[bV+aM])<<6)|(pc^(a0[1]if v1&1 else 0)^(a0[0]if K0&1 else 0))];be+=aa_[dl]if dl<=16 else dl//6*bX_+aa_[dl%6]
				return
			Lk=L[k]
			for e in A(lk,hk+1):
				de=V if al<=e<=ah else(al-e if e<al else e-ah)
				if(nr:=rm-de*de*Lk)<V:continue
				ee[k]=e;vk=x[k]+e;nU=[(Uc[c]+(vk%3)*a9[k][c])%3 for c in A(6)]if k>=3 else Uc;np_=pc^(a0[k]if(k>=2 and vk&1)else 0);sh=C(R[j_][k-1]*ee[j_]for j_ in A(k,dm));eb(k-1,nr,lb[k-1]-sh,hb[k-1]-sh,nU,np_)
		eb(dm-1,bo,lb[dm-1],hb[dm-1],cM,S)
		if aF:aA+=C(th-tl+1 for tl,th in aF.values())
		d+=aT;f+=be;G+=O;H+=ce(be/7.);tl+=_t8c(be,0);W+=_t8c(be,1);tv+=_t8c(be,2)
	u=N(1,d);return aA,f/u,G/u,H/u,tl/u,W/u,tv/u
def _ss4(ap_,D1,bN,c4,no,R2,WP,at,wF,hm,w29=y):
	f=ev;g=eu;l=es;B=P.sumprod;b1,b0,bM,a_,cf=hm;bm=random.Random(c4);L=[a(D1[k+1])/a(D1[k])for k in A(12)];R=[[a(bN[i][k])/a(D1[k+1])if i>k else V for k in A(12)]for i in A(12)];cn=[O/l(L[k])for k in A(12)];aJ=a(R2);cl=l(aJ)+.5*l(C(L[4:12]));bb,ba,b9,b8=[O/L[k]for k in(3,2,1,0)];bE,bD,bC=L[3],L[2],L[1];p,al,ak,z,ai,ah=R[3][2],R[3][1],R[3][0],R[2][1],R[2][0],R[1][0];bA,bz,bx,bw=[2.**(-b)for b in(b1,b0,bM,a_)];b4=aJ*2.**(-cf);aQ,c7,c8,c9=[ap_[k][0]for k in A(4)];a9=_aq(ap_);a0=[dZ(v,WP)for v in ap_];af=[[R[11-q][k]for q in A(8)]for k in A(12)];cH=[ap_[11-q][0]for q in A(8)];cN=[[a9[11-q][c]for q in A(8)]for c in A(6)];cI=[a0[11-q]for q in A(8)];b_,c0,c1,c2,cF,c3=a9[0];co,cp,cq,ax,cr,cs=a9[1];ct,cu,cv,cw,cx,cy=a9[2];cz,bP,bQ,bR=dS(b_,c2,co,ax),dS(c0,cF,cp,cr),dS(c1,c3,cq,cs),at[a0[0]];cL=a9[3];cE,cD,cC,cB=a0[3],a0[2],a0[1],a0[0];bs=br=aA=b7=bB=0;b6=b5=bp=bq=aK=aL=V;u=bm.gauss;bY=bm.random;M3=aq
	while b7<no and bB<no*50:
		bB+=1;aO=(u(0,1),u(0,1),u(0,1),u(0,1),u(0,1),u(0,1),u(0,1),u(0,1));bZ=cl*(bY()**.125)/l(B(aO,aO));t=[];a6=aJ;bh=J
		for aw in A(8):
			k=11-aw;b2=-B(af[k][:aw],t)if aw else V;ao=F(b2+aO[aw]*bZ*cn[k]);t.append(ao);g_=ao-b2;a6-=g_*g_*L[k]
			if a6<=V:bh=y;break
		if not bh:continue
		b7+=1;c6=B(cH,t);ag=-B(af[3],t);aW=-B(af[2],t);aV=-B(af[1],t);aU=-B(af[0],t);cM=[B(cN[c],t)%3 for c in A(6)];bI=0
		for q in A(8):
			if t[q]&1:bI^=cI[q]
		aF={};aT=0;a5=l(a6*bb)
		for o in A(g(ag-a5),f(ag+a5)+1):
			g_=o-ag;H_=a6-g_*g_*bE
			if H_<V:continue
			Y=aW-p*o;S=l(H_*ba)
			for s in A(g(Y-S),f(Y+S)+1):
				g_=s-Y;G=H_-g_*g_*bD
				if G<V:continue
				X=aV-al*o-z*s;R_=l(G*b9)
				for w in A(g(X-R_),f(X+R_)+1):
					g_=w-X;a4=G-g_*g_*bC
					if a4<V:continue
					H=aU-ak*o-ai*s-ah*w;av=l(a4*b8);aS=g(H-av);aR=f(H+av)
					if aS<=aR:aF[(o,s,w)]=(aS,aR);aT+=aR-aS+1
		if not aT:continue
		x=f(ag);a1=f(aW-p*x);a0=f(aV-al*x-z*a1);aG=f(aU-ak*x-ai*a1-ah*a0);bl,bk,bj,bi=[j((1<<b)-1,n(r*(1<<b)))for r,b in((ag-x,b1),(aW-p*x-a1,b0),(aV-al*x-z*a1-a0,bM),(aU-ak*x-ai*a1-ah*a0-aG,a_))];ar,aH,ck,ci,c5,ch,cj,cg=bl*bA,(bl+1)*bA,bk*bz,(bk+1)*bz,bj*bx,(bj+1)*bx,bi*bw,(bi+1)*bw;bo=g(a6/b4)*b4;be=0;a2=10**9;a3=-10**9;bn=[];a5=l(bo*bb);cJ=aF.pop
		if not w29:bK=[[0]*17 for _ in A(6)];aY=[{}for _ in A(6)];aZ=[0]*6
		for e in A(g(ar-a5),f(aH+a5)+1):
			bH=V if ar<=e<=aH else(ar-e if e<ar else e-aH);H_=bo-bH*bH*bE
			if H_<V:continue
			o=x+e;az=ck-p*e;S=ci-p*e;Y=l(H_*ba);bO=o%3;U=[(cM[c]+bO*cL[c])%3 for c in A(6)];cA=bI^(cE if o&1 else 0);cb=c6+o*c9;ce=(e%3)*2
			for m in A(g(az-Y),f(S+Y)+1):
				bG=V if az<=m<=S else(az-m if m<az else m-S);G=H_-bG*bG*bD
				if G<V:continue
				s=a1+m;ay=c5-al*e-z*m;R_=ch-al*e-z*m;X=l(G*b9);Q=s%3;bT=(M3[U[0]+Q*ct]*3+M3[U[3]+Q*cw])*9;bU=(M3[U[1]+Q*cu]*3+M3[U[4]+Q*cx])*9;bV=(M3[U[2]+Q*cv]*3+M3[U[5]+Q*cy])*9;bW=cA^(cD if s&1 else 0);an=m%3;ca=cb+s*c8
				for h in A(g(ay-X),f(R_+X)+1):
					bF=V if ay<=h<=R_ else(ay-h if h<ay else h-R_);a4=G-bF*bF*bC
					if a4<V:continue
					bS=cj-ak*e-ai*m-ah*h;av=cg-ak*e-ai*m-ah*h;H=l(a4*b8);aB=g(bS-H);bv=f(av+H)
					if aB<=bv:
						w=a0+h;K=aG+aB;ac=aG+bv;d=ac-K+1
						if not w29:
							bu=ca+w*c7;a7=bu+K*aQ;aC=bu+ac*aQ
							if a7<a2:a2=a7
							if aC<a2:a2=aC
							if a7>a3:a3=a7
							if aC>a3:a3=aC
						bc=cJ((o,s,w),E)
						if bc is not E:
							tlo,thi=bc
							if K>tlo:aA+=(thi if thi<K-1 else K-1)-tlo+1
							if ac<thi:aA+=thi-(tlo if tlo>ac+1 else ac+1)+1
						aM=(w%3)*3;aN=K%3;cO,bX,aa=bR[((cz[bT+aM+aN]|bP[bU+aM+aN]|bQ[bV+aM+aN])<<6)|(bW^(cC if w&1 else 0)^(cB if K&1 else 0))];b3=aa[d]if d<=16 else d//6*bX+aa[d%6]
						if b3:
							be+=b3
							if not w29:
								I=ce+(h&1);aZ[I]+=1
								if d<=16:bK[I][d]+=1
								else:ao=((an*9+(h%3)*3+aB%3)<<10)|j(d,1023);aY[I][ao]=aY[I].get(ao,0)+1
								bn.append((a7,aQ,d,I,an,h%3,aB%3))
		if aF:aA+=C(thi-tlo+1 for tlo,thi in aF.values())
		bs+=aT;br+=be
		if w29:b6+=O;aK+=g(be/7.);continue
		cc,cd=[C(ae(bK[k],aZ[k],aY[k],u_,1.,v_,1.,v_)for k in A(6)if aZ[k])for u_,v_ in((3.,2.6),(6.,5.2))];cG=a3-a2;M=aE=E;cP=E
		for aD,bt,bf in wF:
			Z=N(V,O-cG/a(bt))if bf>1 else O
			if Z>V:b6+=aD*Z;aK+=aD*Z*cc;aL+=aD*Z*cd
			if Z<O:
				a8=aD*(O-Z)
				if M is E:
					by={};cP=set()
					def ad(h,k,a_,g_,l_,f_):
						cP.add(h);b=(h,k);c=by.get(b)
						if c is E:
							d=[0]*17;a={}
							if a_<=16:d[a_]=1
							else:a[((g_*9+l_*3+f_)<<10)|j(a_,1023)]=1
							by[b]=[d,a,1]
						else:
							if a_<=16:c[0][a_]+=1
							else:e=((g_*9+l_*3+f_)<<10)|j(a_,1023);a=c[1];a[e]=a.get(e,0)+1
							c[2]+=1
					for au,W,d,I,an,m1,bL in bn:
						if W==0 or au>>3==(au+(d-1)*W)>>3:ad(au>>3,I,d,an,m1,bL)
						else:
							T=0
							while T<d:aI=au+T*W;s_=aI>>3;bd=j(d,T+(((s_+1)*8-1-aI)//W if W>0 else(aI-s_*8)//(-W))+1);ad(s_,I,bd-T,an,m1,(bL+T)%3);T=bd
					M=aE=V
					for bJ,aX,aP in by.values():
						if not aX and aP<=3:M+=1.;aE+=4.
						else:M+=ae(bJ,aP,aX,3.,1.,2.6,1.,2.6);aE+=ae(bJ,aP,aX,6.,1.,5.2,1.,5.2)
				cK=bt//8;bg=j(bf,D({s_//cK for s_ in cP}));b5+=a8;bp+=a8*bg;bq+=a8*N(0,D(cP)-bg);aK+=a8*M;aL+=a8*aE
	I_=N(1,bs);return aA,br/I_,b6/I_,b5/I_,bp/I_,bq/I_,aK/I_,aL/I_
def Fj(R,ds=12,no=12,hb=20261225,spot_draws=4):
	import pt_pop as PP;s=PP.FJ(R);g=_j(getattr(PP,_o,y));cW=_j(g and getattr(PP,'W29_SLAB16_ON',y));e=M.load_data().get('w27_slab8d');B=_j(g and e is not E and e.get('hb')==hb and e.get('ds')==ds and e.get('no')==no);p=(str(R),ds,no,hb,g,cW,B,spot_draws);l,m,o=PP.W27_CLAT_LO,PP.Fy,PP.Gb
	if p in dT:r=A7(dT[p]);r['ok']=_j(s['ok']and r[_n]==0 and r.get('spot_ok',J)and r['u3_ls64']<=l and r['u3_nols64']<=m and r['u3_nolse']<=o);return r
	cj=I.Gk();wF=[(x['wt'],x['W_s'],x[e4])for x in cj[ea]];Em=M._a(M.load_data()[EL])[0];G2=[[0]*12 for _ in A(12)]
	for i in A(6):
		for k in A(6):G2[i][k]=1764*I.G[i][k];G2[6+i][6+k]=1000*I.G[i][k]
	R2=n(F(1764.*309.0**2*I.Hx));lR=ew(R2);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];WP=ap();at=am();st=((40.5,41.5,3.805,4.069,6.634),(41.5,42.5,3.762,4.027,6.555),(42.5,43.5,3.765,4.029,6.558),(43.5,44.5,3.808,4.081,6.627))if g else((40.5,41.5,3.844,4.203,6.673),(41.5,42.5,3.796,4.157,6.589),(42.5,43.5,3.796,4.157,6.589),(43.5,44.5,3.837,4.208,6.656));d0,cS,d1=(PP.HX,PP.HR,PP.H4)if g else(18.9945,17.325,22.1445);cV=((0,4),(0,16),(0,64),(0,256),(0,1024),(1,4),(1,16),(1,64),(1,256),(2,4),(2,16),(2,64),(2,256),(3,16),(3,64),(4,4))if cW else((0,4),(0,16),(0,64),(0,256),(0,1024),(1,16),(1,64),(2,16));cX=((7,1,0),(7,2,0),(8,1,64),(8,1,256),(8,2,64),(8,2,256))if(cW and getattr(PP,e9,y))else();cR=e.get('mids')if B else E;cQ=[];cY=M.load_data()[EL];cU,cT,_,_,_,da=M._a(cY);d7,d4=PP.KJ(cY);d2=PP.I6(cU);d5=eq(PP.I6(m_)for m_ in cT);d3=FS(R);cZ=(aj(PP.Ib,y),aj(PP.Ib,J));d6=(cU,)+eq(cT)
	def _s3_w9(p,i,e,t,W,j,o):
		n=H(3,-1,p);c=[C(M._w[f][k]*H(i,k,p)for k in A(6))*n%p for f in A(6)];m=c+[-e*x%p for x in c];h,d,l=dR(_b78(p,m,G2,t,j),G2,W);g=(0,2,3,4,5)if t==7 else(2,3,4,5)
		if any(h[r][x]!=0 for r in A(W)for x in g):return 1,99.,99.,99.
		b=_ev1(h,d,l,W,R2,lR,Vb,WP,at,cU,cT,d6,d2,d5,d7,d4,d3,cZ,PP.FD[0],PP.FD[0],16,random.Random(o),20.5971,19.6,23.7471,21.8,d0,cS,d1,1.0005,27.2423,28.5,a(d3['dr_lo']),PP.dG,V,1);return(1,99.,99.,99.)if b is E else(b[1][0]+b[1][6],b[0][0],b[0][1],b[0][2])
	d9=[F(i*(ds-1)/N(1,spot_draws-1))for i in A(spot_draws)]if B else list(A(ds))
	def rs(f):
		P_,N_,H_,I_,K_=st[f];k,B_=n(2.**P_)|1,n(2.**N_)|1;s,O,u=[],[],[];o=p=0;x=[];j=[];a=D(cV)
		for t in d9:
			b,S,b,U,b,b,b=dP(hb,f+140,t,k,(B_-k)//2+1,Em,lll=y);T=dP._last_rt;c,d,H=H_,I_,K_;r=y;Y=[];N=255
			if cW and cR is not E:
				g=cR[f*ds+t];B=(0,)if g==255 else(g,)
			else:B=A(a+D(cX))
			for F in B:
				if F<a:O_,V=cV[F];z,A_,D_,e=_sbb(S,T,U,V,O_,Y,G2,Vb,lR);Q,h,Z,L,V_,W,G,m=_ss4(z,A_,D_,92000+f*500+t,no,R2,WP,at,wF,PP.HM,y);o+=Q;v=C(e[4:11]);w=C(e[5:11]);X=29.4*e[3]+27.3*e[4]+1.0005*(d0*v+cS*w);q=33.6*e[3]+30.45*e[4]+1.0005*(d1*v+cS*w);i=24.*Z+22.1*L+26.6*V_+3.2*W;l=X+i+2.1*h+1.05*G;P=q+i+2.1*h+1.05*m;R=q+i+4.2*h+1.05*m
				else:K,I,M=cX[F-a];Q,l,P,R=_s3_w9(S,T,U,K,I,M,92000+f*500+t);o+=Q
				if Q==0 and l<c:c,d,H=l,P,R;r=J;N=F
			p+=r;s.append(c);O.append(d);u.append(H);x.append((t,c,d,H));j.append(N)
		return f,o,p,s,O,u,x,j
	S=[rs(si)for si in A(4)]
	for d8 in S:cQ.extend(d8[7])
	ci=cm=0;cg=f=G=t=K=u=L=V;h=J;Y=0
	if B:
		w=e['rows'];Q=e['step'];h=_j(e[e1]and D(w)==4*ds)
		for si,g_,_,_,_,_,cu,_ in S:
			ci+=g_
			for cn,bl,bn,bv in cu:
				Z,cp,a2=w[si*ds+cn];Y+=1
				if not(bl-1e-6<=Z<=bl+Q+1e-6 and bn-1e-6<=cp<=bn+Q+1e-6 and bv-1e-6<=a2<=bv+Q+1e-6):h=y
			d=P.log(st[si][1]/st[si][0]);cg+=d;cq=w[si*ds:(si+1)*ds]
			for ck in(0,1,2):
				ch=[x[ck]for x in cq];cf=C(ch)/ds;v_=C((x-cf)**2 for x in ch)/(ds-1)/ds
				if ck==0:f+=d*cf;G+=d*d*v_
				elif ck==1:t+=d*cf;K+=d*d*v_
				else:u+=d*cf;L+=d*d*v_
		T=e['pct_8d']
	else:
		for si,g_,co,cr,cs,ct,_,_ in S:
			ci+=g_;cm+=co;d=P.log(st[si][1]/st[si][0]);cg+=d
			for ch,cl in((cr,0),(cs,1),(ct,2)):
				cf=C(ch)/D(ch);v_=C((x-cf)**2 for x in ch)/(D(ch)-1)/D(ch)
				if cl==0:f+=d*cf;G+=d*d*v_
				elif cl==1:t+=d*cf;K+=d*d*v_
				else:u+=d*cf;L+=d*d*v_
		T=F(100.*cm/(4*ds),1)
	U,W,X=F(f/cg+3.*es(G)/cg,5),F(t/cg+3.*es(K)/cg,5),F(u/cg+3.*es(L)/cg,5);r=A7(ok=_j(s['ok']and ci==0 and h and U<=l and W<=m and X<=o),n_lattices=4*ds,spot_lattices=Y,spot_ok=h,o4_nodes=4*ds*no,grand_miss=ci,pct_8d=T,mu_ls64=F(f/cg,5),u3_ls64=U,cap_ls64=l,u3_nols64=W,cap_nols64=m,u3_nolse=X,cap_nolse=o,W_s=cj['W_s'],max_node_log2=cj[dL],asm_emu=s,_mids=cQ,_S=S if not B else E);dT[p]=A7(r);return r
def verify_w29_ell4d(dp,sp=2,hb=20261225):
	import pt_pop as PP;q=PP._Zb(dp);ck=(str(dp),sp,hb)
	if ck in _W9C:r=A7(_W9C[ck]);t=r['u3_ls64']<=PP._Z9_L and r['u3_nols64']<=PP._Z9_N and r['u3_nolse']<=PP._Z9_V;r.update(ok=_j(q['ok']and r[e1]and r['kband_abel_ok']and r['kband_pt_ok']and r['ell_ok']and r['grand_miss']==0 and r['row_match']and t),bounds_ok=t,cap_ls64=PP._Z9_L,cap_nols64=PP._Z9_N,cap_nolse=PP._Z9_V);return r
	b=I._Z9h();Q=M.load_data();d=Q.get('w29_slab')
	if not d:return A7(ok=y,reason='missing_w29_slab')
	rw=d['rows'];f=d['ds'];ns=d['ns'];no=d['no'];Z=d['lo0'];_a=d.get('mids');assert ns==10 and D(rw)==ns*f and _a is not None and D(_a)==ns*f;Em=M._a(Q[EL])[0];G2=[[0]*12 for _ in A(12)]
	for i in A(6):
		for k in A(6):G2[i][k]=1764*I.G[i][k];G2[6+i][6+k]=1000*I.G[i][k]
	R2=n(F(1764.*303.5**2*I.Hx));lR=ew(R2);Vb=[P.pi**(k/2.)/P.gamma(k/2.+O)for k in A(13)];WP=ap();at=am();_r=[(0,0,1,4,0),(0,0,1,3,2),(0,0,1,4,1),(0,1,1,2,0),(0,0,4,1,2),(0,0,0,1,1),(0,1,4,1,2),(1,1,8,1,2),(0,0,3,2,0),(0,1,1,6,1),(0,1,4,1,0),(0,1,1,4,2),(0,1,1,6,0),(0,0,3,4,2),(0,0,3,2,1),(0,0,8,1,0),(1,1,1,2,0),(1,1,1,3,2),(0,1,1,2,1),(1,1,4,1,2),(0,1,1,12,0),(0,0,2,1,2)];a8=set(_r)
	for aB in(0,1):
		for aD in(0,1):
			for az in(0,1,2):
				for aC,aA in((0,1),(1,8),(1,6),(1,4),(1,3),(1,2),(3,4),(1,1),(3,2),(2,1),(3,1),(4,1),(6,1),(8,1),(12,1)):
					a7=(aB,aD,aC,aA,az)
					if a7 not in a8 and D(_r)<64:a8.add(a7);_r.append(a7)
	R=_r;_q=PP._Z9_Q;gm=0;mm=J;a0=0
	for m in A(ns):
		g,_d=_q[m];lo,hi=Z+m,Z+m+1;Li,Hi=n(2.**lo)|1,n(2.**hi)|1
		ks=[0,F((m+1)*(f-1)/11.)]if sp==2 else[F(i*(f-1)/N(1,sp-1))for i in A(sp)]
		for kd in ks:
			_,pv,_,rx,_,_,_=dP(hb,m+140,kd,Li,(Hi-Li)//2+1,Em,lll=y);rt=dP._last_rt;a9=[];mi=_a[m*f+kd]
			if not(0<=mi<D(R)):mm=y;continue
			l7,aH,aG,aF,aE=R[mi];B8,D8,L8,o=_sbb(pv,rt,rx,aG,l7,a9,G2,Vb,lR,g,aH,aF,aE,dl=J);ms,m6,fi,dl,tl,tn,tv=_ssk(B8,D8,L8,92000+m*500+kd,no,R2,WP,at,_d,g)
			gm+=ms;za=C(o[g:11]);zb=C(o[g+1:11]);T=PP.K3L*o[g-1]+27.3*o[g]+1.0005*(PP.HX*za+PP.HR*zb);u=PP.K3N*o[g-1]+30.45*o[g]+1.0005*(PP.H4*za+PP.HR*zb);bl=T+5.32*fi+1.05*tl;bn=u+5.32*fi+1.05*tn;bv=u+5.32*fi+1.05*tv
			r0,r1,r2=rw[m*f+kd];mm&=_j(r0-d['step']-1e-4<=bl<=r0+1e-4 and r1-d['s1']-1e-4<=bn<=r1+1e-4 and r2-d['s2']-1e-4<=bv<=r2+1e-4);a0+=1
	nu=[V,V,V];vr=[V,V,V];h=V
	for U in A(ns):
		W=P.log((Z+U+1.)/(Z+U));ch=rw[U*f:(U+1)*f];h+=W
		for k in(0,1,2):vs=[x[k]for x in ch];S=C(vs)/f;nu[k]+=W*S;vr[k]+=W*W*C((v-S)**2 for v in vs)/(f-1)/f
	T,u,uv=[F(nu[k]/h+3.*es(vr[k])/h,5)for k in(0,1,2)];ml=F(nu[0]/h,5);a1,c,e,aa,a2,ab,ac,ad,ae=b['_kc'];sq,ce,fl=es,eu,ev;ah,ai,aj,ak=c[2],c[3],c[4],c[5];al,an,ao,aq,ar,au=e[4][5],e[3][4],e[3][5],e[2][3],e[2][4],e[2][5];av,aw=a1[0],a1[1];w=sq(ah);X=a(z(1764,1000)*z(I.Hx,1)*z(92,1));l=sq(X)/4096.;a3=a2+l+.5*w;af=_j(b['h3e0']>=b['h3o']+sq(b['Rf0'])/4096.+.5*b['sd2']-.05 and a3>=a2+l+.5*w-1e-6);ag=(sq(X)+a3)**2;Y=lambda p_:(4.*P.pi/3./sq(aa))*(ag**(1.5+p_))*1.5*P.gamma(1.5)*P.gamma(p_+1.)/P.gamma(2.5+p_);ub=((ce(ab*Y(1.5)+ac*Y(1.)+ad*Y(.5)+ae*Y(0.))+63)//64)*64;ex=bd=0;r5=sq(X/ak);ax=1./ah;il=1./l;ay=[1.-(k/a(b['K']))**2 for k in A(b['K'])]
	for B in A(ce(-r5),fl(r5)+1):
		E=X-ak*B*B
		if E<V:continue
		c4=-al*B;r4=sq(E/aj)
		for x4 in A(ce(c4-r4),fl(c4+r4)+1):
			G=E-aj*(x4-c4)**2
			if G<V:continue
			c3=-an*x4-ao*B;r3=sq(G/ai)
			for x3 in A(ce(c3-r3),fl(c3+r3)+1):
				H=G-ai*(x3-c3)**2
				if H<V:continue
				a4=(j(4096,ce(sq(H)*il))*l+.5*w)**2;K=sq(a4*ax);iK=a(b['K'])/(K if K>1e-9 else 1e-9);c2=-aq*x3-ar*x4-au*B;L=fl(c2+.5)
				for x2 in A(ce(L-K),fl(L+K)+1):
					a5=H-ah*(x2-c2)**2;qi=n(p(x2-L)*iK);rk=a4*ay[b['K']-1 if qi>b['K']-1 else qi]
					if a5>=V and rk<a5-1e-9:bd+=1
					ex+=(2*n(sq(rk*av))+3)*(2*n(sq(rk*aw))+3)
	ab=all(s['h3e']>=b['h3o']+es(s['Rf'])/b['Q']+.5*b['sd2']-1e-2 for s in b[ea])and b[dL]<64. and b['sum_d3']==477156520;kp=_j(af and bd==0 and ub>=ex);a6=b[ea][0]['ell_pts']==59375 and b['det_U']==-1 and b[e4]==[1]*8;t=T<=PP._Z9_L and u<=PP._Z9_N and uv<=PP._Z9_V;r=A7(ok=_j(q['ok']and d[e1]and b['ok']and ab and kp and a6 and gm==0 and mm and t),sha_ok=d[e1],fastpush_ok=q['fastpush_ok'],fastpush_emu_ok=q['fastpush_emu_ok'],w42_npk1_ok=q['w42_npk1_ok'],w43_t8_ok=q['w43_t8_ok'],kband_abel_ok=ab,kband_pt_ok=kp,kband_ub_ex=F(ub/ex,3),ell_ok=a6,bounds_ok=t,spot_lat=a0,grand_miss=gm,row_match=mm,mu_ls64=ml,u3_ls64=T,cap_ls64=PP._Z9_L,u3_nols64=u,cap_nols64=PP._Z9_N,u3_nolse=uv,cap_nolse=PP._Z9_V,max_node_log2=b[dL],sum_d3=b['sum_d3'],ns=b[e4],W_s=b['W_s'],band_range=[39.5,49.5]);_W9C[ck]=A7(r);return r
