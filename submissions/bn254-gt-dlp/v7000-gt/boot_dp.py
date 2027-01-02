_q0=bytearray
aE=True;aF=1.05;aG=1800;aH=1850;aI=1900;aJ=22000
from math import log2 as aD;aA=enumerate;aB=sum;aC=round;a5=0x1000;ai=0x2000;ap=0x4000;aq=0x20000;ar=0x800;av=20261206;aw=0x10000;ax='w5170_la_unit4_ls64_asm';ay='W5170_LA_LS64_ON';az='little'
_c=range;_e=tuple;_h=aC;_i=aA;_k=sorted;_E='t4_geom';_D='rec_svp';_C=False;_A='s20_rows';j=min;AB=b'\x00\x00';d='seed0';c='s16';b=az;a='boot_s16.b85';A0=_q0;U='n';V=_C;n=set;X=dict;N=zip;T=_i;H='rec';O=None;L=int;K=list;I=abs;G=.0;F=1.;E=max;D=_h;C=len;B=aB;A=_c;import base64 as e,json,lzma,math as J,random;from math import log2;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;f=20261123;W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];P=[[8721453964987534459725445854736280621652368702068997483727621374027105455520,3146687967887504916227940410493939849724638792872992548503990817328716920008,11919337245002877145927638064348948213228521073212044346739620548879236920416,14135313611516160951502665928190640642896014982282958661126349787712616469006,21242224621395676118641176956202852865324413962820018562098428590372278004421,7688803179769064780114440932474154806315491929402695481630555388143860239705],[4568175493313951206450124229862116174795214430787021556577400239646834032184,10374423028110896962810929154144374687772641266165822127757254404764500873752,5196104446503341658745910509937459409091216193995672222577190173226607255865,7445684122040454297332671102167291431877811963006476628363316046106459585534,10819097479707765501183000328786272207528183472973112924639177050323891865248,10951874234357708088383186810924068634748149188227630236232784622930370231401]];R={} # PUBLIC_HEX: BN254 public tower generator constants
aK=random.Random;aL=J.gcd;aM=J.sqrt
def Hj(u=O,full=V):
	C=full;u=M._g if u is O else u
	if u in R and not C:return R[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;E=36*u**4+36*u**3+18*u**2+6*u+1;B,H=M._R,M.LG;U=M._l;J=H([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in T(U)],A)
	def F(x,y):return[(B+C)%A for(B,C)in N(B(x[0],y[0],A),B(B(x[1],y[1],A),J,A))],[(B+C)%A for(B,C)in N(B(x[0],y[1],A),B(x[1],y[0],A))]
	def V(x):C=H([(B-C)%A for(B,C)in N(B(x[0],x[0],A),B(B(x[1],x[1],A),J,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def G(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=F(A,A)
			if B=='1':A=F(A,x)
		return A
	L=[1,0,0,0,0,0],[0]*6;W=lambda:G(F(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),V(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//E);D=(K(P[0]),K(P[1]))if u==M._g and not C else W();assert D!=L and G(D,E)==L
	if C and u==M._g:assert D==(K(P[0]),K(P[1]))
	Y=M._a(M.load_data()[_E])[0];from fractions import Fraction as Z;Q=Z(0xa8ccdee3ccdbd36d*I(u),M._g);S=X(u=u,p=A,r=E,pw=G,gg=D,G6=Y,i3=pow(3,-1,A),ref=6*aD(A)+6*aD(I(u)),wa=Q.numerator,wb=Q.denominator)
	if not C:R[u]=S
	return S
def k(c,j):return Kf(c,aK(f+j).randrange(1,c['r']))
def Kf(c,e):
	C=c['p'];G,K=M._R,M.LG;L=M._w;H=c['pw'](c['gg'],e);I=G(H[1],K(H[0],C),C);E=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for J in A(6):
		N=G(I,[A*c['i3']%C for A in L[J]],C);D=[1 if A==J else 0 for A in A(6)]
		for O in A(6):F=B(W[O][A]*N[A]for A in A(6))%C;D.append(F-C if F>C//2 else F)
		E.append(D)
	DESC._d(E,c['G6'],c['wa'],c['wb'],V,11,40,(9,10))
	for D in E:assert M._R(I,Y(D[:6],C),C)==Y(D[6:],C)
	return E
def Y(v,p):return[B(v[A]*M._w[A][C]for A in A(6))*pow(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in N(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):D,J,C=M._w,M._l,M.LH;E=[B(v[A]*D[A][C]for A in A(6))for C in A(6)];F=[B(v[6+A]*D[A][C]for A in A(6))for C in A(6)];G=C(E,E);K=C(J,G);L=C(F,F);H=I(M.Iu([(c['u']+1)*K[A]+2*G[A]+L[A]for A in A(6)]));assert H%9**6==0;return H//9**6
Q=[O]
def s16(N):
	if Q[0]is O:
		B=K(M._j(1<<16))
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		Q[0]=B[0]
	E=N;D=aL(Q[0],E);F=1
	while D>1:
		while E%D==0:E//=D;F*=D
		D=aL(D,E)
	return aD(F)
_0=225000000;Ai=30010000000;Ao=2;Ap=16384,91097473.62,1103294.77,95563360,86654560;Aj=[O];Ak={}
def sample(j,u=O):
	H=Hj(u);Y=aK(f+j).randrange(1,H['r']);L=Kf(H,Y)
	if u is O:Ak[j]=L[0]
	Z=K(L)+[[L[B][A]+D*L[C][A]for A in A(12)]for B in A(6)for C in A(B+1,6)for D in(1,-1)];Q=n();N=[];R=[];S=[];F=[];U=0
	for(a,G)in T(Z):
		if E(I(A)for A in G[:6]).bit_length()<128 and E(I(A)for A in G[6:]).bit_length()<160:
			U+=1;B=ng(H,G)
			if B and B not in Q and M._b(G[:6],G[6:]):
				Q.add(B);N.append(a);R.append(D(100*(aD(B)-H['ref'])));S.append(D(100*s16(B)));F.append(g(B))
				if C(N)>=Ao:break
	V=0;P=0
	for W in A(C(F)):
		b=F[W]
		for c in A(W+1,C(F)):
			X=aL(b,F[c])
			if X>1:V+=1;P=E(P,D(100*aD(X)))
	return[min(255,U),C(N),N,R,[V,P],S]
def Aq(s,r):
	a='EMB_W';b='EMB_ZK';G=s
	if Aj[0]is O:T=M.load_data()[_E];c=1<<40;d=M._g+1;Aj[0]=_e(_e(L(D(A*c))for(A,B)in A)for A in T[b]),_e(_e(L(D(A*c))for(B,A)in A)for A in T[b]),_e(L(D(d*A+2.))for(A,B)in T[a]),_e(L(D(d*A))for(B,A)in T[a])
	e,f,g,h=Aj[0];U=[[B(e[D][A]*(G[C][A]>>64)for A in A(6))>>40 for D in A(3)]for C in A(12)];V=[[B(f[D][A]*(G[C][A]>>64)for A in A(6))>>40 for D in A(3)]for C in A(12)];W=[[B(e[D][A]*(G[C][6+A]>>96)for A in A(6))>>40 for D in A(3)]for C in A(12)];X=[[B(f[D][A]*(G[C][6+A]>>96)for A in A(6))>>40 for D in A(3)]for C in A(12)]
	def Z(q,p,s,r):
		f=1
		for a in A(3):b,c,d,e=q[a],p[a],s[a],r[a];i=b*b-c*c;j=2*b*c;n=g[a]*i-h[a]*j+(d*d-e*e<<64);o=g[a]*j+h[a]*i+(2*d*e<<64);k=n>>128;l=o>>128;m=k*k+l*l;f*=m if m else 1
		return f
	Y=[(Z(U[A],V[A],W[A],X[A]),(A,))for A in A(12)]
	for H in A(12):
		for J in A(H+1,12):
			for K in(1,-1):
				i=[U[H][A]+K*U[J][A]for A in A(3)];j=[V[H][A]+K*V[J][A]for A in A(3)];k=[W[H][A]+K*W[J][A]for A in A(3)];l=[X[H][A]+K*X[J][A]for A in A(3)];Y.append((Z(i,j,k,l),(H,K,J)))
				for N in A(J+1,12):
					for P in(1,-1):Y.append((Z([i[A]+P*U[N][A]for A in A(3)],[j[A]+P*V[N][A]for A in A(3)],[k[A]+P*W[N][A]for A in A(3)],[l[A]+P*X[N][A]for A in A(3)]),(H,K,J,P,N)))
	Y.sort();m=n();Q=[];o=[]
	for(p,F)in Y[:128]:
		R=G[F[0]][:]if C(F)==1 else[G[F[0]][A]+F[1]*G[F[2]][A]for A in A(12)]if C(F)==3 else[G[F[0]][A]+F[1]*G[F[2]][A]+F[3]*G[F[4]][A]for A in A(12)]
		if E(I(A)for A in R[:6]).bit_length()<128 and E(I(A)for A in R[6:]).bit_length()<160:
			S=ng(r,R)
			if S and S not in m and M._b(R[:6],R[6:]):
				m.add(S);Q.append((D(100*(aD(S)-r['ref']))+aJ+49)//50*50-aJ);o.append(D(100*s16(S))//100*100)
				if C(Q)>=2:break
	return[0,C(Q),[0,1][:C(Q)],Q,[0,0],o]
def Al(a,u=O):
	D=Hj(u);L=aK(f+a).randrange(1,D['r']);C=D['p'];H,N=M._R,M.LG;O=M._w;I=D['pw'](D['gg'],L);J=H(I[1],N(I[0],C),C);F=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for K in A(6):
		P=H(J,[A*D['i3']%C for A in O[K]],C);E=[1 if A==K else 0 for A in A(6)]
		for Q in A(6):G=B(W[Q][A]*P[A]for A in A(6))%C;E.append(G-C if G>C//2 else G)
		F.append(E)
	DESC._d(F,D['G6'],D['wa'],D['wb'],False,11,40,(19,20))
	for E in F:assert M._R(J,Y(E[:6],C),C)==Y(E[6:],C)
	return Aq(F,D),0
def JL(js):
	D=Hz();B,E,F,N,R=Ap;G=F*F;C=2e-10;I=J.log(2./C);O=E+aM(2.*G*I/B)+7.*Ai*I/(3.*(B-1));K=J.log(3./C);P=E+aM(2.*G*K/B)+3.*Ai*K/(B-1);L=[];M=[]
	for A in(0,1,2,3):
		Q,S=Al(A)
		if Q!=D[_D][A]:M.append(A)
	for A in js:
		if sample(A)!=D[H][A]:L.append(A)
	return X(mode='zero_abort_boot_w6_sf64_K2_pure_int_svp1024',delta=C,ok=not L and not M and Ai>=29998985006 and O<=_0 and P<=_0 and N<=Ai)
Ag=[O]
def Am(a):
	if Ag[0]is O:
		B=K(M._j(1<<20))
		def D(a):
			B=K(a)
			while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
			return B[0]
		Ag[0]=D([A for A in B if A<=1<<16]),D([A for A in B if A>1<<16])
	def E(e,d):
		b=e;a=aL(d,b);c=1
		while a>1:
			while b%a==0:b//=a;c*=a
			a=aL(a,b)
		return aD(c)
	return E(a,Ag[0][0]),E(a,Ag[0][1])
def Mz(js):
	d=Hz();U=d[_A];L=Hj();V=[]
	for G in js:
		F=Ak.get(G)
		if F is O:e=aK(f+G).randrange(1,L['r']);F=Kf(L,e)[0]
		g=1 if E(I(A)for A in F[:6]).bit_length()<128 and E(I(A)for A in F[6:]).bit_length()<160 and M._b(F[:6],F[6:])else 0
		if g:W=ng(L,F);h,i=Am(W);Y=[1,W.bit_length(),D(100*h),D(100*i)]
		else:Y=[0,0,0,0]
		if Y!=U[G]:V.append(G)
	j=aK(av);P=[];Q=[];R=[];S=[];T=[]
	for(k,Z,l,m)in U:
		if not k:continue
		P.append(l/1e2);Q.append(m/1e2);T.append(j.randrange(1<<Z-1,1<<Z))
	if Ag[0]is O:Am(1)
	n,o=Ag[0]
	def a(g,j):
		c=[]
		for d in A(0,C(g),1024):
			e=g[d:d+1024];B=K(e)
			while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
			h=aL(j,B[0])
			for i in e:
				b=i;a=aL(h,b);f=1
				while a>1:
					while b%a==0:b//=a;f*=a
					a=aL(a,b)
				c.append(aD(f))
		return c
	R=a(T,n);S=a(T,o)
	def H(b):A=b;a=C(A);F=B(A)/a;return D(F,4),D(aM(B((A-F)**2 for A in A)/(a-1)/a),4)
	b=[A+B for(A,B)in N(P,Q)];c=[A+B for(A,B)in N(R,S)];p={str(A):X(prod=B(1 for B in b if B>=A),rand=B(1 for B in c if B>=A),ratio=D(B(1 for B in b if B>=A)/E(1,B(1 for B in c if B>=A)),3))for A in(15,25,35,45,55)};q,s=H(Q);r,t=H(S);u,v=H(P);w,x=H(R);return X(ok=not V and q>=.75*r and all(A['ratio']>=.95 for A in p.values()))
def g(g):
	s16(1);A=aL(Q[0],g)
	while A>1:
		while g%A==0:g//=A
		A=aL(A,g)
	return g
def MA():
	from fractions import Fraction as D;F=[[D(A,3)for A in A]for A in M._w]
	def H(a,b):
		B=[D(0)]*11
		for F in A(6):
			for C in A(6):B[F+C]+=a[F]*b[C]
		for E in A(10,5,-1):
			G=B[E]
			if G:
				for C in A(6):B[E-6+C]-=G*M._f[C]
				B[E]=D(0)
		return B[:6]
	G=lambda q:[L(B(W[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];C=[[G(H(F[B],F[A]))for A in A(6)]for B in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));N=aM(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));O=G([D(A)for A in M._l]);P=E(B(I(B(O[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(aD(N)+aD(((M._g+1)*P+2.)*2.**256+2.**320)+aD(K))
def h(h,f):
	import struct as G;k=M.He(f);x=G.unpack_from('<H',k,0)[0];D=lzma.decompress(k[2:2+x],format=lzma.FORMAT_RAW,filters=[{'id':lzma.FILTER_LZMA2}])
	if D[:4]!=b'BD5\x00':raise ValueError(D[:4])
	S,C,E,m,Y=G.unpack_from('<IIIBH',D,4);e=19;_b=G.unpack_from(f'<{m}H',D,e);e+=2*m;F=D[e:e+C];e+=C;T=D[e:e+E];e+=E;V=D[e:e+E];e+=E;W=D[e:e+E];e+=E;X=D[e:e+E];e+=E;a=2+x;y=[]
	for z in(C,C,C,2*C,C,C,2*C):
		B=D[e];w=D[e+1:e+1+B];e+=1+B;r=G.unpack_from('<H',D,e)[0];e+=2;i=max(w);o=N=0;O=[0]*(1<<i)
		for q,_e in sorted((a,b)for b,a in aA(w)if a):o<<=q-N;N=q;n=i-q;O[o<<n:(o+1)<<n]=[(_e<<5)|q]*(1<<n);o+=1
		_c=L.from_bytes(k[a:a+r],'big')<<i;Q=r*8;_d=(1<<i)-1;u=_q0(z)
		for g in A(z):I=O[(_c>>Q)&_d];u[g]=I>>5;Q-=I&31
		y.append(u);a+=r
	J,h0,h1,_f,Z0,Z1,K=y;s=k[a:a+3*C//2];R=k[a+3*C//2:a+3*C//2+Y];c=_q0(2*C);j=0
	for g in A(0,3*C//2,3):p=s[g]|(s[g+1]<<8)|(s[g+2]<<16);c[j]=p&63;c[j+1]=(p>>6)&63;c[j+2]=(p>>12)&63;c[j+3]=(p>>18)&63;j+=4
	l=[0]*(2*C);v=0
	for g,t in aA(_f):
		if t<m:l[g]=_b[t]
		else:l[g]=((t-m)<<8)|R[v];v+=1
	P=[[l[2*a],l[2*a+1]]for a in A(C)];Z=[[F[a]+J[a]+2,2,[F[a],F[a]+J[a]+1],[(h0[a]<<6|c[a])-19980,(h1[a]<<6|c[C+a])-19541],[0,0],P[a]]for a in A(C)];_a=[[1,V[a]+1650,P[a][0],W[a]<<8|X[a]]if T[a]else[0,0,0,0]for a in A(E)];b=[[0,2,[0,1],[Z0[a]*50-aJ,Z1[a]*50-aJ],[0,0],[K[a]*100,K[C+a]*100]]for a in A(C)];return{d:S,U:C,H:Z,_A:_a,_D:b}
def Z(a):return h(a,(Path(__file__).resolve().parent/a).read_bytes())
S=[O]
def Hz():
	if S[0]is O:S[0]=Z('boot_dp.b85')
	return S[0]
def replay(js,full=V):
	if full:Hj(full=aE)
	A=Hz();B=[B for B in js if sample(B)!=A[H][B]];C=[B for B in js if _D in A and Al(B)[0]!=A[_D][B]];return X(ok=not B and not C)
def OD(S=O):S=S or Hz();L=[B(A[5])/1e2 for A in S[H]];E=[C(A[5])for A in S[H]];A=C(L);P=B(L)/B(E);T=B(E)/A;Y=aM(B((A-P*B)**2 for(A,B)in N(L,E))/(A-1)/A)/T;U=B(aD(A)/(A-1)for A in M._j(1<<16));V=.08;F=[[2.**(V*A/1e2)for A in A[5]]for A in S[H]];I=B(E);O=B(map(B,F))/I;Q=[(B(A)**2-B(A*A for A in A))/O**2 for A in F];R=[C(A)*(C(A)-1)for A in F];K=B(R);W=B(Q)/K if K else G;Z=aM(B((A-W*B)**2 for(A,B)in N(Q,R))/(A-1)/A)/(K/A)if K else G;a=((I*O)**2-B(B(A)**2 for A in F))/O**2/(I*I-B(C(A)**2 for A in F));b=B(A[4][0]for A in S[H]);c=B(C(A[5])*(C(A[5])-1)//2 for A in S[H]);return X(kept=B(E),lattices=A,alpha_emp=D(U-P,4))
def MR(n,a=15000):
	if n%2==0:return 2
	for F in(1,3,5,7):
		B=2;C=D=G=1;H=0
		while C==1 and H<a:
			M=B
			for N in A(D):B=(B*B+F)%n
			K=0
			while K<D and C==1 and H<a:
				E=B;L=j(128,D-K)
				for N in A(L):B=(B*B+F)%n;G=G*I(M-B)%n
				C=aL(G,n);K+=L;H+=L
			D<<=1
		if C==n:
			while 1:
				E=(E*E+F)%n;C=aL(I(M-E),n)
				if C>1:break
		if 1<C<n:return C
	return 0
def KR(n,a):
	D=[];B=[n]
	while B:
		A=B.pop()
		if A<=1:continue
		if M.LE(A):
			if A>a:return _C,()
			D.append(A);continue
		C=MR(A,30000 if A<=a else 15000)
		if C<=1 or C==A:return _C,()
		B.append(C);B.append(A//C)
	return aE,D
Ah=O
def Jk(a1=-3,a0=300):
	R=a0;S=a1;global Ah;import functools as AE,fd_bounds as l;from math import floor as AF,ceil as m,sqrt;H,T,c,d,e,f,N=(13.,38.6,91,13,96,2,57.5)if S==-3 else(16.,47.5,91,13,96,2,74.);g=(T-H)/e;n=(DESC.JC,D(DESC.Jo/132e1*N,2)),(DESC.KF,D(DESC.Jy/132e1*N,2));P=_e((H+A*g,B)for(A,B)in n);AG,AH=l.Nb(H,T,c,d,e,f,N,n);AI,AJ=l.Nb(H,T,c,d,e,f,N,())
	@AE.lru_cache(O)
	def o(m,h=1):
		f,a=(AG,AH)if h else(AI,AJ);I=G
		for(D,b)in f.items():
			g=j(C(b)-1,AF((m-D*a-D*H)/a))+1
			for c in A(E(0,g)):
				d=b[c]
				if d:e=m-D*H-c*a+DESC.Id;I+=d*(M.rho(e/H)if e>0 else F)
		return I
	if Ah is O:
		U=1<<17;V=A0(b'\x01')*(U+1);V[:2]=AB
		for K in A(2,L(U**.5)+1):
			if V[K]:V[K*K::K]=b'\x00'*((U-K*K)//K+1)
		p=[A for A in A(2,U+1)if V[A]];Ah=[]
		for q in A(0,C(p),256):
			r=p[q:q+256];s=1
			for K in r:s*=K
			Ah.append((s,r))
	h=Hj(S);AK=H+f*g;AL=H+c*g;t,AM,AN,u,v=2.**AK,2.**H,2.**AL,2.**T,2.**N;W=[(2.**A,2.**B)for(A,B)in P];w=aK(av+S);Y=[];i=[];x=[];y=[];k=[];z=[];A1=0;Z=[0,0,0];a=[0,0,0];A2=0;A3=0;A4=0;A5=0
	for _ in A(R):
		AO=Kf(h,w.randrange(1,h['r']));b=[];Q=AO[0]
		if E(I(A)for A in Q[:6]).bit_length()<128 and E(I(A)for A in Q[6:]).bit_length()<160:
			A6=ng(h,Q)
			if A6 and M._b(Q[:6],Q[6:]):b.append(A6)
		A1+=C(b)
		def A7(z,F=0):
			g=F;nonlocal A2,A3,A4,A5;k=1
			for c in z:k*=c
			l=[]
			for(B,e)in Ah:
				Q=J.gcd(k,B)
				if Q>1:l+=[A for A in e if Q%A==0]
			n=p=0;q=r=G
			for c in z:
				s=aD(c);q+=o(m(s),1);r+=o(m(s),0);f=h=c;j=[]
				for b in l:
					while h%b==0:
						h//=b;j.append(b)
						if b<=t:f//=b
				if f>v:continue
				(a if g else Z)[0]+=1
				if h>1:
					D,E=KR(h,L(u))
					if not D:continue
					j.extend(E)
				f=c;I=[c]*C(P);i=w=0;x=0
				for b in j:
					if b<=t:f//=b
					for y in A(C(P)):
						if b<=W[y][0]:I[y]//=b
					if b>u:x=1
					elif b>AN:w+=1
					elif b>AM:i+=1
				if I[0]<=W[0][1]:
					(a if g else Z)[1]+=1
					if I[1]<=W[1][1]:(a if g else Z)[2]+=1
				if not x and f<=v and i<=d and w<=1:
					p+=1
					if all(I[A]<=W[A][1]for A in A(C(P))):
						n+=1
						if g:A5+=1;A3+=i<=2
						else:A4+=1;A2+=i<=2
			return n,q,p,r
		AP,AQ,AR,AS=A7(b,0);AT,_,AU,_=A7([w.randrange(E(2,L(A*.99)),L(A*1.01)+2)for A in b],1);Y.append(AP);i.append(AQ);x.append(AR);y.append(AS);k.append(AT);z.append(AU)
	A8,AV,AZ,Aa,Ab,Ac=B(Y),B(i),B(x),B(y),B(k),B(z);AW=A8/E(1e-30,AV);AX=aK(42);A9=[[AX.randrange(R)for A in A(R)]for B in A(2000)];AA=_k(B(Y[A]for A in A)/E(1e-30,B(i[A]for A in A))for A in A9);AC=_k(B(Y[A]for A in A)/E(1,B(k[A]for A in A))for A in A9);AY,Ad=AA[50],AA[1949];Ae,Af=AC[50],AC[1949];AD=F/DESC.BA;return X(u=S,lattices=R,kept=A1,LB=H,n_gates=1+C(P),gate_surv_obs_vs_ctrl=[D(Z[A]/E(1,a[A]),3)for A in A(3)],scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(A8>=10 and AW>=AD and AY>=AD))
def Ky(P=4000):
	c=P;import fd_bounds as k;from math import floor as l,log,factorial as m,sqrt;H,K,L,h,s=59.,175.,13,91,132e1;a=(DESC.JC,DESC.Jo),(DESC.KF,DESC.Jy);N={}
	for v in(96,192):Y=v//96;n,Q=k.Nb(H,K,h*Y,L,v,2*Y,s,_e((A*Y,B)for(A,B)in a));N[v]={A:B(I*(M.rho((A-B*H-G*Q+DESC.Id)/H)if A-B*H-G*Q+DESC.Id>0 else F)for(B,D)in n.items()for(G,I)in T(D[:E(0,j(C(D)-1,l((A-B*Q-B*H)/Q))+1)])if I)for A in(aG,aH,aI)}
	d=X(params=X(LB=H,L_top=K,cap_A=L,r_mid=h,tau1=s,n_gates=3),df96_over_df192={str(A):D(N[96][A]/N[192][A],5)for A in(aG,aH,aI)});b=all(N[96][A]<N[192][A]for A in(aG,aH,aI))
	if c>0:
		o=log(K/H);p=H+h*(K-H)/96.;q=H+2*(K-H)/96.;r=[(H+A*(K-H)/96.,B)for(A,B)in a];S=[o**A/m(A)for A in A(L+2)];t=K/H;u=aK(av);x={A:G for A in(aG,aH,aI)};y={A:G for A in(aG,aH,aI)};z={A:G for A in(aG,aH,aI)}
		for _b in A(c):
			U=[H*t**u.random()for A in A(L+1)]
			for w in A(L+2):
				R=U[:w];f=B(1 for A in R if A>p)
				if f>1 or w-f>L:continue
				if B(A for A in R if A>q)>s:continue
				V=all(B(A for A in R if A>C)<=A for(C,A)in r);W=B(R);Z=S[w]
				for I in(aG,aH,aI):
					J=I-W+DESC.Id;g=Z*(M.rho(J/H)if J>0 else F);z[I]+=g
					if V:x[I]+=g;y[I]+=g*g
		O={}
		for I in(aG,aH,aI):e=x[I]/c;_a=sqrt(E(G,y[I]/c-e*e)/c);i=e/N[96][I];O[str(I)]=X(cont_over_df96=D(i,3),se_rel=D(_a/e,4),cont_3g_over_1g=D(e/(z[I]/c),4));b&=i>=1.75
		d['cont_mc']=O;d['n_mc']=c
	d['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';d['ok']=bool(b);return d
from pathlib import Path
def Ln(m,r,o,l,n=357.34):
	import fd_bounds as N,re;O=N.AL(Path(__file__).resolve().parent/'kernels_v32.s')['tgcsr_ext32_loop'];b=not re.search('\\b[xw]18\\b','\n'.join(O));I=J=K=P=L=Q=0;R,C,S,c,T=1<<20,1<<16,1<<14,1<<18,(1<<64)-1;G=C+1024;d={R+(A<<10)+64*B+D+8*C:E>>64*C&T for A in _c(4)for B in _c(16)for(D,E)in((0,m[A][2*B]),(32,m[A][2*B+1]))for C in _c(4)};H={A:0x5a00000000000000|A for A in _c(19,31)};H[31]=c
	for(D,M)in(('z0',[]),('m1',[(0,4)]),('m8',[(A%4,4)for A in _c(8)]),('s1',[(1,255)]),('s8',[((A+1)%4,(5,17,63,255)[A%4])for A in _c(8)]),('mx',[(0,4),(1,5),(2,4),(3,255),(1,17),(0,4),(3,4),(2,99)])):
		B=dict(d);E=[o.randrange(1<<300)for A in _c(32)]
		for A in _c(16):
			for(e,f)in((0,E[2*A]),(32,E[2*A+1])):
				for U in _c(4):B[C+64*A+e+8*U]=f>>64*U&T
			B[G+16*A]=E[2*A]>>256;B[G+16*A+8]=E[2*A+1]>>256
		for(g,(h,i))in _i(M):B[S+8*g]=h<<8|i
		j,B,F=N.A1(O,{0:S,1:len(M),2:C,3:R,**H},B);I+=any(j[A]!=H[A]for A in H)
		if D=='z0':J=F
		elif D=='m1':K=F
		elif D=='m8':P=F
		elif D=='s1':L=F
		elif D=='s8':Q=F
		V=[E[A]+aB(C*m[B][A]for(B,C)in M)for A in _c(32)]
		for A in _c(16):I+=(aB(B.get(C+64*A+8*D,0)<<64*D for D in _c(4))|B[G+16*A]<<256!=V[2*A])+(aB(B.get(C+64*A+32+8*D,0)<<64*D for D in _c(4))|B[G+16*A+8]<<256!=V[2*A+1])
	q=18.5 if getattr(l,ay,False)else l.Hy;p=292. if getattr(l,ay,False)else l.OP['c_tail_z6'];W,X,Y,Z,a=K/32.,L/32.,P/256.,Q/256.,n+6.*(6.+J)/32.;k=bool(b and I==0 and J==2 and K>0 and L>0 and 4*(r-1)<1<<256 and Y<=W<=q and Z<=X<=l.Hp and a<=p);return k,dict(tgcsr_m4_n1_wc_ir=_h(W,5),tgcsr_m4_n8_ir=_h(Y,5),tgcsr_scale_n1_wc_ir=_h(X,5),tgcsr_scale_n8_ir=_h(Z,5),row_tail_with_tgcsr_6bkt_wc_ir=_h(a,3))
ac=zip;an='rec';am=False;ak=_k;ah=_i;ae='r';aj=any;al=list;a8=dict;a7=.0;aa=int;ad=max;a4=None;a6=len;a3=_h;a2=_c;a0=aB;import base64 as _mT,itertools as _mX,json as _mjson,lzma as _mlzma,math as _mJ;from math import log2 as _mlog2;from pathlib import Path as _mPath;import model_bn254_v6 as _mM,descent_bn254_v6 as _mDESC,boot_dp as _mL;ab=18,20,22;af=[a4]
aN=_mJ.sqrt
def au():
	if af[0]is a4:
		C=1<<ad(ab);F=_q0(b'\x01')*(C+1);F[:2]=b'\x00\x00'
		for A in a2(2,aa(C**.5)+1):
			if F[A]:F[A*A::A]=b'\x00'*((C-A*A)//A+1)
		J=al(_mX.compress(a2(C+1),F));K=[]
		for H in a2(0,a6(J),256):
			L=1
			for A in J[H:H+256]:L*=A
			K.append((L,J[H:H+256]))
		af[0]=K
	return af[0]
def a1(u):
	C=36*u**4+36*u**3+24*u**2+6*u+1;H=_mM._R
	if C<5 or aj(C%A==0 for A in a2(2,aa(C**.5)+1)):return am
	def I(a,e):
		A=[1,0,0,0,0,0]
		for B in bin(e)[2:]:
			A=H(A,A,C)
			if B=='1':A=H(A,a,C)
		return A
	F=[0,1,0,0,0,0]
	for O in a2(3):
		F=I(F,C);K=[(F[A]-(1 if A==1 else 0))%C for A in a2(6)];L=[A%C for A in _mM._f];A,D=L,K
		while aj(D):
			while D and D[-1]==0:D=D[:-1]
			if not D:break
			while a6(A)>=a6(D)and aj(A):
				N=A[-1]*pow(D[-1],-1,C)%C;J=a6(A)-a6(D);A=[(A[B]-N*D[B-J])%C if B>=J else A[B]for B in a2(a6(A))]
				while A and A[-1]==0:A=A[:-1]
			A,D=D,A
		if a6(A)>1:return am
	return I([-((u+1)*B+(2 if A==0 else 0))%C for(A,B)in ah(_mM._l)],(C**6-1)//2)==[C-1,0,0,0,0,0]
def ao(v,u,w=a4):
	j=w;k=_mL.Hj(u);f=_mL.Kf(k,v+1);l=set();F=[]
	for K in _mL.cands(f):
		if ad(abs(A)for A in K[:6]).bit_length()>=128 or ad(abs(A)for A in K[6:]).bit_length()>=160:continue
		a=_mL.ng(k,K)
		if a==0:continue
		s=a not in l;l.add(a)
		if s and _mM._b(K[:6],K[6:]):F.append(a)
	if j is not a4:j+=[_mlog2(A)for A in F]
	m=1
	for a in F:m*=a
	n=[]
	for(t,i)in au():
		W=_mJ.gcd(m,t)
		if W>1:n+=[A for A in i if W%A==0]
	X=[];o=a7
	for a in F:
		e=a;p=1
		for d in n:
			if e%d==0:
				p=d
				while e%d==0:
					e//=d
					if d<1<<16:o+=_mlog2(d)
		X.append(p if e==1 else a4)
	q=[]
	for b in ab:c=[_mM.rho((_mlog2(A)+_mDESC.L8)/b)for A in F];g=a0(1 for A in X if A is not a4 and A<1<<b);h=a0(c);r=(h*h-a0(A*A for A in c))/2.;q.append([g,g*(g-1)//2,a3(100*_mlog2(h)),a3(100*_mlog2(r))if r>0 else-10**9])
	return q+[[a6(F),a3(10*o)]]
ag=[a4]
def at(k):
	if k>300:return k-1.96*aN(k),k+1.96*aN(k)
	def A(n,m):
		A=C=_mJ.exp(-m)
		for D in a2(1,n+1):A*=m/D;C+=A
		return C
	def C(f,a,b):
		for C in a2(80):
			A=(a+b)/2
			if f(A):b=A
			else:a=A
		return(a+b)/2
	D=a7 if k==0 else C(lambda m:1-A(k-1,m)>=.025,a7,3.*k+50);return D,C(lambda m:A(k,m)<=.025,a7,3.*k+50)
def a9(k,a,d,e):B=a0(d);D=a0(a)/B;F,G=at(k);E=aN(a0((A-D*B)**2 for(A,B)in ac(a,d))/(e-1)/e)/(B/e);return[a3(min(F/B,D-1.96*E),4),a3(ad(G/B,D+1.96*E),4)]
def Ni(u,j0=0,n=60):
	import random as f;Y=_mL.Hj(u);T=(Y[ae]-1)//2;j0=max(0,aa(j0));n=min(max(2,aa(n)),60,T);Z=_k(f.Random(20261123+j0).sample(a2(T),n));F=[ao(A,u)for A in Z];I=a6(F);g=a0(_mlog2(A)/(A-1)for A in _mM._j(1<<16));a={}
	for(J,h)in ah(ab):N=[A[J][0]for A in F];P=[A[J][1]for A in F];Q=[1 if A[J][0]>0 else 0 for A in F];W=[2.**(A[J][2]/1e2)for A in F];X=[2.**(A[J][3]/1e2)if A[J][3]>-10**8 else a7 for A in F];b=[A-B for(A,B)in ac(W,X)];c,S,d=a0(W),a0(X),a0(b);a[str(h)]=a8(kept_smooth=a0(N),model_sum=a3(c,2),first_moment_ratio=a3(a0(N)/c,4),first_moment_ci95=a9(a0(N),N,W,I),lattices_hit=a0(Q),bonferroni_indep=a3(d,2),lattice_ratio=a3(a0(Q)/d,4),lattice_ci95=a9(a0(Q),Q,b,I),pairs=a0(P),pairs_model=a3(S,2),kappa_hat=a3(a0(P)/S,4)if S>0 else a4,kappa_ci95=a9(a0(P),P,X,I)if S>0 else a4)
	e=a0(A[3][0]for A in F);i=a0(A[3][1]for A in F)/1e1/e;return a8(u=u,j0=j0,js=Z,n=I,lattices=I,exhaustive=I==T,tower_ok=a1(u),p=Y['p'],kept=e,alpha_emp=a3(g-i,4),by_L=a)
_z0={}
def verify_w5170_kernels(d,full=False):
	import math,random as _r,stor_bound as S,desc_w2 as DW,pt_pop as PP
	from pathlib import Path as _P
	Q=(str(d),bool(full))
	if Q in _z0:return dict(_z0[Q])
	m,k=S._c([l.replace(r'\()','')for l in S._e((_P(d)/'kernels_desc.s').read_text(encoding='ascii'))if l.endswith(':')or not l.startswith('.')]);a8=(1<<64)-1;r0=0xdead0000;rg=_r.Random(20261226);aa=rg.randrange;R=range;c=lambda b,o,v:b.__setitem__(slice(o,o+8),(v&a8).to_bytes(8,az));u6=lambda b,o:int.from_bytes(b[o:o+8],az);s6=lambda b,o:(v-(1<<64)if(v:=u6(b,o))>=(1<<63)else v)
	def rn(f,L,c,g,m,d=0x1e000,mx=200000):
		e=S.Em(f,g,ps=4,r0=r0);cn=[(a,(0xCAFE<<48)|a)for a in R(19,30)]
		for j,l in cn:e.x[j]=l
		for i,k in aA(m):e.x[i]=k
		e.x[30],e.x[31]=r0,d;h=e.run(pc=L[c],mx=mx)
		if e.x[31]!=d or any(e.x[a]!=b for a,b in cn):raise AssertionError(c)
		return h,e
	rb=_mM._U;G=5*(rb-1)<(1<<256);bf=_q0(aq);vu=[(rb-1,rb-1)if i<10 else(aa(rb),aa(rb))for i in R(25)]
	for i,(a,b)in aA(vu):
		for j in R(4):c(bf,ai+i*64+j*8,a>>64*j);c(bf,0x2020+i*64+j*8,b>>64*j)
		c(bf,a5+i*8,ai+i*64)
	for n in(0,5,10,25):bf[ar:0x850]=bytes(80);rn(m,k,ax,bf,(a5,n,ar));G&=aB(u6(bf,ar+8*j)<<64*j for j in R(4))+(u6(bf,0x840)<<256)==aB(vu[i][0]for i in R(n))and aB(u6(bf,0x820+8*j)<<64*j for j in R(4))+(u6(bf,0x848)<<256)==aB(vu[i][1]for i in R(n))
	_j=_q0(aq)
	for i in R(100):c(_j,a5+i*8,ap)
	_c=rn(m,k,ax,_j,(a5,100,ar))[0]/200.;G&=_c*aF<=_mM.HZ;D=aE;bf=_q0(0x30000);vs=[[[rg.getrandbits(60)for _ in R(8)]for _ in R(16)]for _ in R(4)]
	for vi in R(4):
		for bl in R(16):
			for j in R(8):c(bf,ap+vi*1024+bl*64+j*8,vs[vi][bl][j])
	X=0.
	for a7 in([(2,4)],[(1,17)],[(0,4),(3,19),(2,4)]):
		bf[a5:0x1500]=bytes(0x500)
		for _w,(vi,sc)in aA(a7):c(bf,ar+8*_w,(vi<<8)|sc)
		C=rn(m,k,'w5170_la_tgcsr_ext32_ls64_asm',bf,(ar,len(a7),a5,ap),0x2e000)[0]
		for bl in R(16):D&=aB(u6(bf,a5+bl*64+8*j)<<64*j for j in R(4))+(u6(bf,0x1400+bl*16)<<256)==aB(sc*aB(vs[vi][bl][j]<<64*j for j in R(4))for vi,sc in a7)and aB(u6(bf,0x1020+bl*64+8*j)<<64*j for j in R(4))+(u6(bf,0x1408+bl*16)<<256)==aB(sc*aB(vs[vi][bl][4+j]<<64*j for j in R(4))for vi,sc in a7)
		if len(a7)==1 and a7[0][1]==4:X=C/32.;D&=X*aF<=_mM.Hy
	x=2*_mM._g+1;y=6*_mM._g*_mM._g+2*_mM._g;Y=(2*rb-y)//x;bf=_q0(0x40000);g,P,op=ai,ap,aw
	for j in R(4):c(bf,g+8*j,rb>>64*j)
	c(bf,g+32,(1<<317)//rb);c(bf,g+40,x);c(bf,g+48,y);c(bf,g+56,y>>64);c(bf,g+64,-pow(rb&a8,-1,1<<64))
	for j in R(5):c(bf,g+128+8*j,((1<<61)*rb)>>64*j)
	for j in R(6):c(bf,g+192+8*j,((7<<125)*rb)>>64*j)
	_u=(x*pow(1<<128,-1,rb))%rb;Nr=16;ex=[];state8=None
	for i in R(Nr):
		h=[0,(1<<313)-1,(1<<313)-1,0,0,(1<<313)-1]if i==0 else[(1<<313)-1,0,0,(1<<313)-1,(1<<313)-1,0]if i==1 else[aa(1<<313)for _ in R(6)]
		if i==7:state8=rg.getstate()
		for s,_p in aA(h):
			for j in R(4):c(bf,P+256*i+32*s+8*j,_p>>64*j)
			c(bf,P+256*i+192+8*s,_p>>256)
		ex.append((_u*(h[0]-h[1]-h[4]+h[5]+Y*(h[2]-h[3]+h[4]-h[5])))%rb)
	rg.setstate(state8)
	_d=rn(m,k,'w5170_la_row_tail_z6_ls64_asm',bf,(op,P,Nr,g),0x3e000)[0]/Nr;_D=2*rb-x*Y==y and all(aB(u6(bf,op+32*i+8*j)<<64*j for j in R(4))==ex[i]for i in R(Nr))and _d*aF<=_mM.IH;q=rb*rb;_C=(-pow(q&a8,-1,1<<64))&a8;_A=pow(1<<512,-1,q);bf=_q0(aq)
	for j in R(8):c(bf,0x3000+8*j,q>>64*j)
	H=aE;A=0
	for _ in R(4 if full else 2):
		a,b=aa(q),aa(q)
		for j in R(8):c(bf,a5+8*j,a>>64*j);c(bf,ai+8*j,b>>64*j)
		A=max(A,rn(m,k,'w5170_sm_mont8_ls64_asm',bf,(ap,a5,ai,0x3000,_C),mx=50000)[0]);H&=aB(u6(bf,ap+8*j)<<64*j for j in R(8))==(a*b*_A)%q
	H&=5*332*A*aF<=_mM.Kc;B=aE;_a=W=0;_B=32 if full else 12
	while W<_B:
		p=(1<<67)+(aa(1<<66)|1)
		if not _mM.LE(p):continue
		bf=_q0(ap);C,N=rn(m,k,'w5170_fb_roots_p68_ls64_asm',bf,(p&a8,p>>64,a5),0x3800);_a+=C;z=N.x[0];u=_mM._Q([0,1,0,0,0,0],p,p);u[1]=(u[1]-1)%p;T=len(_mM._f if not any(u)else _mM.K6(u,_mM._f,p))-1;B&=(z!=0)==(T>0)and(T!=6 or z==3)and(T!=3 or z in(1,2))
		if z>0:_l=u6(bf,a5)|(u6(bf,0x1008)<<64);_k,_q=u6(bf,0x1010),u6(bf,0x1018);B&=(_l*_l+2)%p==0 and _k*_k+2*_q*_q==p
		W+=1
	for _dp in((1<<67)+465,170893086349209700537):
		bf=_q0(ap);_,N=rn(m,k,'w5170_fb_roots_p68_ls64_asm',bf,(_dp&a8,_dp>>64,a5),0x3800);z=N.x[0];u=_mM._Q([0,1,0,0,0,0],_dp,_dp);u[1]=(u[1]-1)%_dp;T=len(_mM._f if not any(u)else _mM.K6(u,_mM._f,_dp))-1;B&=(z!=0)==(T>0)and(T!=6 or z==3)and(T!=3 or z in(1,2))
		if z>0:_l=u6(bf,a5)|(u6(bf,0x1008)<<64);_k,_q=u6(bf,0x1010),u6(bf,0x1018);B&=(_l*_l+2)%_dp==0 and _k*_k+2*_q*_q==_dp
	_b=_a/W;B&=math.log2(aF*(_b+6200./3.+750.))<=_mM.MB;bf=_q0(aq);Z=[ap+aa(aw)for _ in R(8)];ev={}
	for j,r in aA(Z):c(bf,a5+8*j,r);bf[r]=ev[r]=(j*7)&255
	for r in Z:ev[r]=(ev[r]+19)&255
	_e,N=rn(m,k,'w5170_desc_direct_hit8_ls64_asm',bf,(0,19,0,0,0,a5),0x1f000,1000);_t=N.x[5]==0x1040 and all(bf[a]==v for a,v in ev.items())and((_e-1)/8.)*aF<=DW._aj;t=[p for p in _mM._j(1700)if p>=3][:256];bf=_q0(aw)
	for s,p in aA(t):I=[pow(1<<64,j,p)for j in R(8)];c(bf,ai+16*s,p|I[1]<<16|I[2]<<32|I[3]<<48);c(bf,0x2008+16*s,I[4]|I[5]<<16|I[6]<<32|I[7]<<48)
	F=aE;_g=0;_i=8 if full else 2
	for V in R(_i):
		w=aa(1<<480,1<<510)
		if V%2==0:_m=t[V%20]**2*t[(V*7)%256];w=(w//_m)*_m
		for j in R(8):c(bf,a5+8*j,w>>64*j)
		_g+=rn(m,k,'w5170_desc_norm_td_ls64_asm',bf,(a5,ai,256),0xf000,500000)[0];U=w
		for p in t:
			while U%p==0:U//=p
		F&=aB(u6(bf,a5+8*j)<<64*j for j in R(8))==U
	_h=_g/_i;F&=_h*aF+450.<=_mDESC.Of;J=aE;_n={};cs=S._e((_P(d)/'kernels_w11_cof_b15.s').read_text(encoding='ascii'));a9=next(i for i,a in aA(cs)if a=='.Lw48_div128_rnd:');_z,_y=S._c([a.replace(r'\()','')for a in cs[a9:]if a.endswith(':')or not a.startswith('.')]);O=_q0(a5)
	for i in R(12):c(O,(i*12+i)*8,1024);c(O,1152+(i*12+i)*8,1<<20)
	K,M,d2=(DW.W44_DF_CAPS if DW.W44_LLL12_PASS4_ON else DW.W41_DF_CAPS)if DW.W41_LLL12_PASS3_ON else DW.W59_DF_CAPS
	for E,a1 in(((44,K),(48,K),(52,M),(54,M),(58,d2))if full else((44,K),(52,M),(58,d2))):
		f=[]
		for _ in R(4 if full else 2):
			p=aa(1<<(E-1),1<<E)|1
			while not _mM.LE(p):p+=2
			V_=[1]+[aa(1,p)for _ in R(11)];_v=[p]+[(-V_[i]%p)-(p if(-V_[i]%p)>p//2 else 0)for i in R(1,12)];bf=_q0(aq);bf[ai:0x3000]=O
			for i in R(12):_s=_v[i]&((1<<128)-1);c(bf,0x3800+16*i,_s);c(bf,0x3808+16*i,_s>>64)
			f.append(rn(_z,_y,'w48_hnf_lll12_ls64_asm',bf,(a5,ai,ap,0,0x3800),0x1e000,5000000)[0]);J&=all(aB(s6(bf,a5+r_*128+a*8)*V_[a]for a in R(12))%p==0 for r_ in R(12))
		J&=aB(f)/len(f)*aF+12000<=a1;_n[E]=aC(aB(f)/len(f),1)
	_o=PP.N1(_mM,2.**52.5,_mM.OP['lf'],_mM.OP['lg'])['ram_log2'];_x=_o<64. and DW.W5170_RB_SHA16=='b43491507eb8f445';_f=dict(ok=bool(G and D and _D and H and B and _t and F and J and _x),unit4_ir=aC(_c,4),tgcsr_ir=aC(X,4),z6_ir=aC(_d,2),sm_ir=A,fb_ir=aC(_b,1),hit8_ir=aC((_e-1)/8.,4),norm_td_ir=aC(_h,1),lll12_id_ir=_n,split_ram_log2=aC(_o,4),rb_sha16=DW.W5170_RB_SHA16);_z0[Q]=dict(_f);return _f
