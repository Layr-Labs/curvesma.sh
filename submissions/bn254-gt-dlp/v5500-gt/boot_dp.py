_c=range;_e=tuple;_h=round;_i=enumerate;_k=sorted;_E='t4_geom';_D='rec_svp';_C=False;_A='s20_rows';j=min;AB=b'\x00\x00';d='seed0';c='s16';b='little';a='boot_s16.b85';A0=bytearray;U='n';V=_C;n=set;X=dict;N=zip;T=_i;H='rec';O=None;L=int;K=list;I=abs;G=.0;F=1.;E=max;D=_h;C=len;B=sum;A=_c;import base64 as e,json,lzma,math as J,random;from math import log2;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;f=20261123;W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];P=[[8721453964987534459725445854736280621652368702068997483727621374027105455520,3146687967887504916227940410493939849724638792872992548503990817328716920008,11919337245002877145927638064348948213228521073212044346739620548879236920416,14135313611516160951502665928190640642896014982282958661126349787712616469006,21242224621395676118641176956202852865324413962820018562098428590372278004421,7688803179769064780114440932474154806315491929402695481630555388143860239705],[4568175493313951206450124229862116174795214430787021556577400239646834032184,10374423028110896962810929154144374687772641266165822127757254404764500873752,5196104446503341658745910509937459409091216193995672222577190173226607255865,7445684122040454297332671102167291431877811963006476628363316046106459585534,10819097479707765501183000328786272207528183472973112924639177050323891865248,10951874234357708088383186810924068634748149188227630236232784622930370231401]];R={} # PUBLIC_HEX: BN254 public tower generator constants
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
	Y=M._a(M.load_data()[_E])[0];from fractions import Fraction as Z;Q=Z(0xa8ccdee3ccdbd36d*I(u),M._g);S=X(u=u,p=A,r=E,pw=G,gg=D,G6=Y,i3=pow(3,-1,A),ref=6*log2(A)+6*log2(I(u)),wa=Q.numerator,wb=Q.denominator)
	if not C:R[u]=S
	return S
def k(c,j):return Kf(c,random.Random(f+j).randrange(1,c['r']))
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
	E=N;D=J.gcd(Q[0],E);F=1
	while D>1:
		while E%D==0:E//=D;F*=D
		D=J.gcd(D,E)
	return log2(F)
_0=225000000;Ai=30010000000;Ao=2;Ap=16384,91097473.62,1103294.77,95563360,86654560;Aj=[O];Ak={}
def sample(j,u=O):
	H=Hj(u);Y=random.Random(f+j).randrange(1,H['r']);L=Kf(H,Y)
	if u is O:Ak[j]=L[0]
	Z=K(L)+[[L[B][A]+D*L[C][A]for A in A(12)]for B in A(6)for C in A(B+1,6)for D in(1,-1)];Q=n();N=[];R=[];S=[];F=[];U=0
	for(a,G)in T(Z):
		if E(I(A)for A in G[:6]).bit_length()<128 and E(I(A)for A in G[6:]).bit_length()<160:
			U+=1;B=ng(H,G)
			if B and B not in Q and M._b(G[:6],G[6:]):
				Q.add(B);N.append(a);R.append(D(100*(log2(B)-H['ref'])));S.append(D(100*s16(B)));F.append(g(B))
				if C(N)>=Ao:break
	V=0;P=0
	for W in A(C(F)):
		b=F[W]
		for c in A(W+1,C(F)):
			X=J.gcd(b,F[c])
			if X>1:V+=1;P=E(P,D(100*log2(X)))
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
				m.add(S);Q.append((D(100*(log2(S)-r['ref']))+22000+49)//50*50-22000);o.append(D(100*s16(S))//100*100)
				if C(Q)>=2:break
	return[0,C(Q),[0,1][:C(Q)],Q,[0,0],o]
def Al(a,u=O):
	D=Hj(u);L=random.Random(f+a).randrange(1,D['r']);C=D['p'];H,N=M._R,M.LG;O=M._w;I=D['pw'](D['gg'],L);J=H(I[1],N(I[0],C),C);F=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for K in A(6):
		P=H(J,[A*D['i3']%C for A in O[K]],C);E=[1 if A==K else 0 for A in A(6)]
		for Q in A(6):G=B(W[Q][A]*P[A]for A in A(6))%C;E.append(G-C if G>C//2 else G)
		F.append(E)
	DESC._d(F,D['G6'],D['wa'],D['wb'],False,11,40,(19,20))
	for E in F:assert M._R(J,Y(E[:6],C),C)==Y(E[6:],C)
	return Aq(F,D),0
def JL(js):
	D=Hz();B,E,F,N,R=Ap;G=F*F;C=2e-10;I=J.log(2./C);O=E+J.sqrt(2.*G*I/B)+7.*Ai*I/(3.*(B-1));K=J.log(3./C);P=E+J.sqrt(2.*G*K/B)+3.*Ai*K/(B-1);L=[];M=[]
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
		b=e;a=J.gcd(d,b);c=1
		while a>1:
			while b%a==0:b//=a;c*=a
			a=J.gcd(a,b)
		return log2(c)
	return E(a,Ag[0][0]),E(a,Ag[0][1])
def Mz(js):
	d=Hz();U=d[_A];L=Hj();V=[]
	for G in js:
		F=Ak.get(G)
		if F is O:e=random.Random(f+G).randrange(1,L['r']);F=Kf(L,e)[0]
		g=1 if E(I(A)for A in F[:6]).bit_length()<128 and E(I(A)for A in F[6:]).bit_length()<160 and M._b(F[:6],F[6:])else 0
		if g:W=ng(L,F);h,i=Am(W);Y=[1,W.bit_length(),D(100*h),D(100*i)]
		else:Y=[0,0,0,0]
		if Y!=U[G]:V.append(G)
	j=random.Random(20261206);P=[];Q=[];R=[];S=[];T=[]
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
			h=J.gcd(j,B[0])
			for i in e:
				b=i;a=J.gcd(h,b);f=1
				while a>1:
					while b%a==0:b//=a;f*=a
					a=J.gcd(a,b)
				c.append(log2(f))
		return c
	R=a(T,n);S=a(T,o)
	def H(b):A=b;a=C(A);F=B(A)/a;return D(F,4),D(J.sqrt(B((A-F)**2 for A in A)/(a-1)/a),4)
	b=[A+B for(A,B)in N(P,Q)];c=[A+B for(A,B)in N(R,S)];p={str(A):X(prod=B(1 for B in b if B>=A),rand=B(1 for B in c if B>=A),ratio=D(B(1 for B in b if B>=A)/E(1,B(1 for B in c if B>=A)),3))for A in(15,25,35,45,55)};q,s=H(Q);r,t=H(S);u,v=H(P);w,x=H(R);return X(ok=not V and q>=.75*r and all(A['ratio']>=.95 for A in p.values()))
def g(g):
	s16(1);A=J.gcd(Q[0],g)
	while A>1:
		while g%A==0:g//=A
		A=J.gcd(A,g)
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
	G=lambda q:[L(B(W[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];C=[[G(H(F[B],F[A]))for A in A(6)]for B in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));N=J.sqrt(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));O=G([D(A)for A in M._l]);P=E(B(I(B(O[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(log2(N)+log2(((M._g+1)*P+2.)*2.**256+2.**320)+log2(K))
def h(h,f):
	import struct as G;r=M.He(f);s=G.unpack_from('<H',r,0)[0];D=lzma.decompress(r[2:2+s],format=lzma.FORMAT_RAW,filters=[{'id':lzma.FILTER_LZMA2}])
	if D[:4]!=b'BD5\x00':raise ValueError(D[:4])
	Q,C,E,g,R=G.unpack_from('<IIIBH',D,4);p=19;Z=G.unpack_from(f'<{g}H',D,p);p+=2*g;F=D[p:p+C];p+=C;T=D[p:p+E];p+=E;V=D[p:p+E];p+=E;W=D[p:p+E];p+=E;X=D[p:p+E];p+=E;a=2+s;t=[]
	for u in(C,C,C,2*C,C,C,2*C):
		v=D[p];w=D[p+1:p+1+v];p+=1+v;m=G.unpack_from('<H',D,p)[0];p+=2;i=max(w);j=x=0;y=[0]*(1<<i)
		for l_,s_ in sorted((l_,s_)for s_,l_ in enumerate(w)if l_):j<<=l_-x;x=l_;n=i-l_;y[j<<n:(j+1)<<n]=[(s_<<5)|l_]*(1<<n);j+=1
		iv=L.from_bytes(r[a:a+m],'big')<<i;z=m*8;mk=(1<<i)-1;B=bytearray(u)
		for i_ in A(u):I=y[(iv>>z)&mk];B[i_]=I>>5;z-=I&31
		t.append(B);a+=m
	J,h0,h1,tg,Z0,Z1,K=t;o=r[a:a+3*C//2];N=r[a+3*C//2:a+3*C//2+R];c=bytearray(2*C);e=0
	for i_ in A(0,3*C//2,3):k=o[i_]|(o[i_+1]<<8)|(o[i_+2]<<16);c[e]=k&63;c[e+1]=(k>>6)&63;c[e+2]=(k>>12)&63;c[e+3]=(k>>18)&63;e+=4
	l=[0]*(2*C);O=0
	for i_,q in enumerate(tg):
		if q<g:l[i_]=Z[q]
		else:l[i_]=((q-g)<<8)|N[O];O+=1
	P=[[l[2*i_],l[2*i_+1]]for i_ in A(C)];S=[[F[i_]+J[i_]+2,2,[F[i_],F[i_]+J[i_]+1],[(h0[i_]<<6|c[i_])-19980,(h1[i_]<<6|c[C+i_])-19541],[0,0],P[i_]]for i_ in A(C)];Y=[[1,V[i_]+1650,P[i_][0],W[i_]<<8|X[i_]]if T[i_]else[0,0,0,0]for i_ in A(E)];b=[[0,2,[0,1],[Z0[i_]*50-22000,Z1[i_]*50-22000],[0,0],[K[i_]*100,K[C+i_]*100]]for i_ in A(C)];return{d:Q,U:C,H:S,_A:Y,_D:b}
def Z(a):return h(a,(Path(__file__).resolve().parent/a).read_bytes())
S=[O]
def Hz():
	if S[0]is O:S[0]=Z('boot_dp.b85')
	return S[0]
def replay(js,full=V):
	if full:Hj(full=True)
	A=Hz();B=[B for B in js if sample(B)!=A[H][B]];C=[B for B in js if _D in A and Al(B)[0]!=A[_D][B]];return X(ok=not B and not C)
def OD(S=O):S=S or Hz();L=[B(A[5])/1e2 for A in S[H]];E=[C(A[5])for A in S[H]];A=C(L);P=B(L)/B(E);T=B(E)/A;Y=J.sqrt(B((A-P*B)**2 for(A,B)in N(L,E))/(A-1)/A)/T;U=B(log2(A)/(A-1)for A in M._j(1<<16));V=.08;F=[[2.**(V*A/1e2)for A in A[5]]for A in S[H]];I=B(E);O=B(map(B,F))/I;Q=[(B(A)**2-B(A*A for A in A))/O**2 for A in F];R=[C(A)*(C(A)-1)for A in F];K=B(R);W=B(Q)/K if K else G;Z=J.sqrt(B((A-W*B)**2 for(A,B)in N(Q,R))/(A-1)/A)/(K/A)if K else G;a=((I*O)**2-B(B(A)**2 for A in F))/O**2/(I*I-B(C(A)**2 for A in F));b=B(A[4][0]for A in S[H]);c=B(C(A[5])*(C(A[5])-1)//2 for A in S[H]);return X(kept=B(E),lattices=A,alpha_emp=D(U-P,4))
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
				C=J.gcd(G,n);K+=L;H+=L
			D<<=1
		if C==n:
			while 1:
				E=(E*E+F)%n;C=J.gcd(I(M-E),n)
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
	return True,D
Ah=O
def Jk(a1=-3,a0=300):
	R=a0;S=a1;global Ah;import functools as AE,fd_bounds as l;from math import floor as AF,ceil as m,sqrt;H,T,c,d,e,f,N=(13.,38.6,91,13,96,2,57.5)if S==-3 else(16.,47.5,91,13,96,2,74.);g=(T-H)/e;n=(DESC.JC,D(DESC.Jo/132e1*N,2)),(DESC.KF,D(DESC.Jy/132e1*N,2));P=_e((H+A*g,B)for(A,B)in n);AG,AH=l.Nb(H,T,c,d,e,f,N,n);AI,AJ=l.Nb(H,T,c,d,e,f,N,())
	@AE.lru_cache(O)
	def o(m,fg=1):
		O,B=(AG,AH)if fg else(AI,AJ);I=G
		for(D,J)in O.items():
			P=j(C(J)-1,AF((m-D*B-D*H)/B))+1
			for K in A(E(0,P)):
				L=J[K]
				if L:N=m-D*H-K*B+DESC.Id;I+=L*(M.rho(N/H)if N>0 else F)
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
	h=Hj(S);AK=H+f*g;AL=H+c*g;t,AM,AN,u,v=2.**AK,2.**H,2.**AL,2.**T,2.**N;W=[(2.**A,2.**B)for(A,B)in P];w=random.Random(20261206+S);Y=[];i=[];x=[];y=[];k=[];z=[];A1=0;Z=[0,0,0];a=[0,0,0];A2=0;A3=0;A4=0;A5=0
	for _ in A(R):
		AO=Kf(h,w.randrange(1,h['r']));b=[];Q=AO[0]
		if E(I(A)for A in Q[:6]).bit_length()<128 and E(I(A)for A in Q[6:]).bit_length()<160:
			A6=ng(h,Q)
			if A6 and M._b(Q[:6],Q[6:]):b.append(A6)
		A1+=C(b)
		def A7(z,is_c=0):
			g=is_c;nonlocal A2,A3,A4,A5;k=1
			for c in z:k*=c
			l=[]
			for(B,e)in Ah:
				Q=J.gcd(k,B)
				if Q>1:l+=[A for A in e if Q%A==0]
			n=p=0;q=r=G
			for c in z:
				s=log2(c);q+=o(m(s),1);r+=o(m(s),0);f=h=c;j=[]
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
	A8,AV,AZ,Aa,Ab,Ac=B(Y),B(i),B(x),B(y),B(k),B(z);AW=A8/E(1e-30,AV);AX=random.Random(42);A9=[[AX.randrange(R)for A in A(R)]for B in A(2000)];AA=_k(B(Y[A]for A in A)/E(1e-30,B(i[A]for A in A))for A in A9);AC=_k(B(Y[A]for A in A)/E(1,B(k[A]for A in A))for A in A9);AY,Ad=AA[50],AA[1949];Ae,Af=AC[50],AC[1949];AD=F/DESC.BA;return X(u=S,lattices=R,kept=A1,LB=H,n_gates=1+C(P),gate_surv_obs_vs_ctrl=[D(Z[A]/E(1,a[A]),3)for A in A(3)],scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(A8>=10 and AW>=AD and AY>=AD))
def Ky(n_mc=4000):
	J=n_mc;import fd_bounds as k;from math import floor as l,log,factorial as m,sqrt;H,K,L,U,V=59.,175.,13,91,132e1;a=(DESC.JC,DESC.Jo),(DESC.KF,DESC.Jy);N={}
	for W in(96,192):Y=W//96;n,Q=k.Nb(H,K,U*Y,L,W,2*Y,V,_e((A*Y,B)for(A,B)in a));N[W]={A:B(I*(M.rho((A-B*H-G*Q+DESC.Id)/H)if A-B*H-G*Q+DESC.Id>0 else F)for(B,D)in n.items()for(G,I)in T(D[:E(0,j(C(D)-1,l((A-B*Q-B*H)/Q))+1)])if I)for A in(1800,1850,1900)}
	O=X(params=X(LB=H,L_top=K,cap_A=L,r_mid=U,tau1=V,n_gates=3),df96_over_df192={str(A):D(N[96][A]/N[192][A],5)for A in(1800,1850,1900)});b=all(N[96][A]<N[192][A]for A in(1800,1850,1900))
	if J>0:
		o=log(K/H);p=H+U*(K-H)/96.;q=H+2*(K-H)/96.;r=[(H+A*(K-H)/96.,B)for(A,B)in a];s=[o**A/m(A)for A in A(L+2)];t=K/H;u=random.Random(20261206);c={A:G for A in(1800,1850,1900)};d={A:G for A in(1800,1850,1900)};e={A:G for A in(1800,1850,1900)}
		for _ in A(J):
			v=[H*t**u.random()for A in A(L+1)]
			for Z in A(L+2):
				R=v[:Z];f=B(1 for A in R if A>p)
				if f>1 or Z-f>L:continue
				if B(A for A in R if A>q)>V:continue
				w=all(B(A for A in R if A>C)<=A for(C,A)in r);x=B(R);y=s[Z]
				for I in(1800,1850,1900):
					g=I-x+DESC.Id;S=y*(M.rho(g/H)if g>0 else F);e[I]+=S
					if w:c[I]+=S;d[I]+=S*S
		h={}
		for I in(1800,1850,1900):P=c[I]/J;z=sqrt(E(G,d[I]/J-P*P)/J);i=P/N[96][I];h[str(I)]=X(cont_over_df96=D(i,3),se_rel=D(z/P,4),cont_3g_over_1g=D(P/(e[I]/J),4));b&=i>=1.75
		O['cont_mc']=h;O['n_mc']=J
	O['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';O['ok']=bool(b);return O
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
		V=[E[A]+sum(C*m[B][A]for(B,C)in M)for A in _c(32)]
		for A in _c(16):I+=(sum(B.get(C+64*A+8*D,0)<<64*D for D in _c(4))|B[G+16*A]<<256!=V[2*A])+(sum(B.get(C+64*A+32+8*D,0)<<64*D for D in _c(4))|B[G+16*A+8]<<256!=V[2*A+1])
	_hy=18.5 if getattr(l,'W5170_LA_LS64_ON',False)else l.Hy;_ct=292. if getattr(l,'W5170_LA_LS64_ON',False)else l.OP['c_tail_z6']
	W,X,Y,Z,a=K/32.,L/32.,P/256.,Q/256.,n+6.*(6.+J)/32.;k=bool(b and I==0 and J==2 and K>0 and L>0 and 4*(r-1)<1<<256 and Y<=W<=_hy and Z<=X<=l.Hp and a<=_ct);return k,dict(tgcsr_m4_n1_wc_ir=_h(W,5),tgcsr_m4_n8_ir=_h(Y,5),tgcsr_scale_n1_wc_ir=_h(X,5),tgcsr_scale_n8_ir=_h(Z,5),row_tail_with_tgcsr_6bkt_wc_ir=_h(a,3))
ac=zip;an='rec';am=False;ak=_k;ah=_i;ae='r';aj=any;al=list;a8=dict;a7=.0;aa=int;ad=max;a4=None;a6=len;a3=_h;a2=_c;a0=sum;import base64 as _mT,itertools as _mX,json as _mjson,lzma as _mlzma,math as _mJ;from math import log2 as _mlog2;from pathlib import Path as _mPath;import model_bn254_v6 as _mM,descent_bn254_v6 as _mDESC,boot_dp as _mL;ab=18,20,22;af=[a4]
def au():
	if af[0]is a4:
		C=1<<ad(ab);F=bytearray(b'\x01')*(C+1);F[:2]=b'\x00\x00'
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
def ao(j,u,sizes=a4):
	R=sizes;S=_mL.Hj(u);f=_mL.Kf(S,j+1);T=set();F=[]
	for K in _mL.cands(f):
		if ad(abs(A)for A in K[:6]).bit_length()>=128 or ad(abs(A)for A in K[6:]).bit_length()>=160:continue
		B=_mL.ng(S,K)
		if B==0:continue
		g=B not in T;T.add(B)
		if g and _mM._b(K[:6],K[6:]):F.append(B)
	if R is not a4:R+=[_mlog2(A)for A in F]
	U=1
	for B in F:U*=B
	V=[]
	for(h,i)in au():
		W=_mJ.gcd(U,h)
		if W>1:V+=[A for A in i if W%A==0]
	X=[];Y=a7
	for B in F:
		N=B;Z=1
		for G in V:
			if N%G==0:
				Z=G
				while N%G==0:
					N//=G
					if G<1<<16:Y+=_mlog2(G)
		X.append(Z if N==1 else a4)
	a=[]
	for b in ab:c=[_mM.rho((_mlog2(A)+_mDESC.L8)/b)for A in F];P=a0(1 for A in X if A is not a4 and A<1<<b);Q=a0(c);e=(Q*Q-a0(A*A for A in c))/2.;a.append([P,P*(P-1)//2,a3(100*_mlog2(Q)),a3(100*_mlog2(e))if e>0 else-10**9])
	return a+[[a6(F),a3(10*Y)]]
ag=[a4]
def at(k):
	if k>300:return k-1.96*_mJ.sqrt(k),k+1.96*_mJ.sqrt(k)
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
def a9(k,a,d,e):B=a0(d);D=a0(a)/B;F,G=at(k);E=_mJ.sqrt(a0((A-D*B)**2 for(A,B)in ac(a,d))/(e-1)/e)/(B/e);return[a3(min(F/B,D-1.96*E),4),a3(ad(G/B,D+1.96*E),4)]
def Ni(u,j0=0,n=60):
	import random as f;Y=_mL.Hj(u);T=(Y[ae]-1)//2;j0=max(0,aa(j0));n=min(max(2,aa(n)),60,T);Z=_k(f.Random(20261123+j0).sample(a2(T),n));F=[ao(A,u)for A in Z];I=a6(F);g=a0(_mlog2(A)/(A-1)for A in _mM._j(1<<16));a={}
	for(J,h)in ah(ab):N=[A[J][0]for A in F];P=[A[J][1]for A in F];Q=[1 if A[J][0]>0 else 0 for A in F];W=[2.**(A[J][2]/1e2)for A in F];X=[2.**(A[J][3]/1e2)if A[J][3]>-10**8 else a7 for A in F];b=[A-B for(A,B)in ac(W,X)];c,S,d=a0(W),a0(X),a0(b);a[str(h)]=a8(kept_smooth=a0(N),model_sum=a3(c,2),first_moment_ratio=a3(a0(N)/c,4),first_moment_ci95=a9(a0(N),N,W,I),lattices_hit=a0(Q),bonferroni_indep=a3(d,2),lattice_ratio=a3(a0(Q)/d,4),lattice_ci95=a9(a0(Q),Q,b,I),pairs=a0(P),pairs_model=a3(S,2),kappa_hat=a3(a0(P)/S,4)if S>0 else a4,kappa_ci95=a9(a0(P),P,X,I)if S>0 else a4)
	e=a0(A[3][0]for A in F);i=a0(A[3][1]for A in F)/1e1/e;return a8(u=u,j0=j0,js=Z,n=I,lattices=I,exhaustive=I==T,tower_ok=a1(u),p=Y['p'],kept=e,alpha_emp=a3(g-i,4),by_L=a)
_W5170_C={}
def verify_w5170_kernels(d,full=False):
	import math,random as _r,stor_bound as S,desc_w2 as DW,pt_pop as PP
	from pathlib import Path as _P
	k=(str(d),bool(full))
	if k in _W5170_C:return dict(_W5170_C[k])
	P_,L_=S._c([l.replace(r'\()','')for l in S._e((_P(d)/'kernels_desc.s').read_text(encoding='ascii'))if l.endswith(':')or not l.startswith('.')])
	M64=(1<<64)-1;r0=0xdead0000;rg=_r.Random(20261226);R=range
	p6=lambda b,o,v:b.__setitem__(slice(o,o+8),(v&M64).to_bytes(8,'little'))
	u6=lambda b,o:int.from_bytes(b[o:o+8],'little')
	s6=lambda b,o:(v-(1<<64)if(v:=u6(b,o))>=(1<<63)else v)
	def rn(P,L,nm,bf,xs,sp=0x1e000,mx=200000):
		e=S.Em(P,bf,ps=4,r0=r0)
		for i,v in enumerate(xs):e.x[i]=v
		e.x[30],e.x[31]=r0,sp;return e.run(pc=L[nm],mx=mx),e
	rb=_mM._U;ok1=5*(rb-1)<(1<<256);bf=bytearray(0x20000);vu=[(rb-1,rb-1)if i<10 else(rg.randrange(rb),rg.randrange(rb))for i in R(25)]
	for i,(a,b)in enumerate(vu):
		for j in R(4):p6(bf,0x2000+i*64+j*8,a>>64*j);p6(bf,0x2020+i*64+j*8,b>>64*j)
		p6(bf,0x1000+i*8,0x2000+i*64)
	for n in(0,5,10,25):
		bf[0x800:0x850]=bytes(80);rn(P_,L_,'w5170_la_unit4_ls64_asm',bf,(0x1000,n,0x800))
		ok1&=sum(u6(bf,0x800+8*j)<<64*j for j in R(4))+(u6(bf,0x840)<<256)==sum(vu[i][0]for i in R(n))and sum(u6(bf,0x820+8*j)<<64*j for j in R(4))+(u6(bf,0x848)<<256)==sum(vu[i][1]for i in R(n))
	b2=bytearray(0x20000)
	for i in R(100):p6(b2,0x1000+i*8,0x4000)
	ir1=rn(P_,L_,'w5170_la_unit4_ls64_asm',b2,(0x1000,100,0x800))[0]/200.;ok1&=ir1*1.05<=_mM.HZ
	ok2=True;bf=bytearray(0x30000);vs=[[[rg.getrandbits(60)for _ in R(8)]for _ in R(16)]for _ in R(4)]
	for vi in R(4):
		for bl in R(16):
			for j in R(8):p6(bf,0x4000+vi*1024+bl*64+j*8,vs[vi][bl][j])
	ir2=0.
	for ent in([(2,4)],[(1,17)],[(0,4),(3,19),(2,4)]):
		bf[0x1000:0x1500]=bytes(0x500)
		for ei,(vi,sc)in enumerate(ent):p6(bf,0x800+8*ei,(vi<<8)|sc)
		ir_=rn(P_,L_,'w5170_la_tgcsr_ext32_ls64_asm',bf,(0x800,len(ent),0x1000,0x4000),0x2e000)[0]
		for bl in R(16):ok2&=sum(u6(bf,0x1000+bl*64+8*j)<<64*j for j in R(4))+(u6(bf,0x1400+bl*16)<<256)==sum(sc*sum(vs[vi][bl][j]<<64*j for j in R(4))for vi,sc in ent)and sum(u6(bf,0x1020+bl*64+8*j)<<64*j for j in R(4))+(u6(bf,0x1408+bl*16)<<256)==sum(sc*sum(vs[vi][bl][4+j]<<64*j for j in R(4))for vi,sc in ent)
		if len(ent)==1 and ent[0][1]==4:ir2=ir_/32.;ok2&=ir2*1.05<=_mM.Hy
	c1=2*_mM._g+1;c2=6*_mM._g*_mM._g+2*_mM._g;Fm=(2*rb-c2)//c1;bf=bytearray(0x40000);cp,ip,op=0x2000,0x4000,0x10000
	for j in R(4):p6(bf,cp+8*j,rb>>64*j)
	p6(bf,cp+32,(1<<317)//rb);p6(bf,cp+40,c1);p6(bf,cp+48,c2);p6(bf,cp+56,c2>>64);p6(bf,cp+64,-pow(rb&M64,-1,1<<64))
	for j in R(5):p6(bf,cp+128+8*j,((1<<61)*rb)>>64*j)
	for j in R(6):p6(bf,cp+192+8*j,((7<<125)*rb)>>64*j)
	al=(c1*pow(1<<128,-1,rb))%rb;Nr=16 if full else 8;ex=[]
	for i in R(Nr):
		vv=[0,(1<<313)-1,(1<<313)-1,0,0,(1<<313)-1]if i==0 else[(1<<313)-1,0,0,(1<<313)-1,(1<<313)-1,0]if i==1 else[rg.randrange(1<<313)for _ in R(6)]
		for q,x in enumerate(vv):
			for j in R(4):p6(bf,ip+256*i+32*q+8*j,x>>64*j)
			p6(bf,ip+256*i+192+8*q,x>>256)
		ex.append((al*(vv[0]-vv[1]-vv[4]+vv[5]+Fm*(vv[2]-vv[3]+vv[4]-vv[5])))%rb)
	ir3=rn(P_,L_,'w5170_la_row_tail_z6_ls64_asm',bf,(op,ip,Nr,cp),0x3e000)[0]/Nr
	ok3=2*rb-c1*Fm==c2 and all(sum(u6(bf,op+32*i+8*j)<<64*j for j in R(4))==ex[i]for i in R(Nr))and ir3*1.05<=_mM.IH
	N8=rb*rb;n0i=(-pow(N8&M64,-1,1<<64))&M64;R8i=pow(1<<512,-1,N8);bf=bytearray(0x20000)
	for j in R(8):p6(bf,0x3000+8*j,N8>>64*j)
	ok4=True;ir4=0
	for _ in R(4 if full else 2):
		a,b=rg.randrange(N8),rg.randrange(N8)
		for j in R(8):p6(bf,0x1000+8*j,a>>64*j);p6(bf,0x2000+8*j,b>>64*j)
		ir4=max(ir4,rn(P_,L_,'w5170_sm_mont8_ls64_asm',bf,(0x4000,0x1000,0x2000,0x3000,n0i),mx=50000)[0])
		ok4&=sum(u6(bf,0x4000+8*j)<<64*j for j in R(8))==(a*b*R8i)%N8
	ok4&=5*332*ir4*1.05<=_mM.Kc;ok5=True;fbi=fbn=0;fbt=32 if full else 12
	while fbn<fbt:
		p=(1<<67)+(rg.randrange(1<<66)|1)
		if not _mM.LE(p):continue
		bf=bytearray(0x4000);ir_,em=rn(P_,L_,'w5170_fb_roots_p68_ls64_asm',bf,(p&M64,p>>64,0x1000),0x3800);fbi+=ir_;gt=em.x[0]
		xp=_mM._Q([0,1,0,0,0,0],p,p);xp[1]=(xp[1]-1)%p;nr=len(_mM._f if not any(xp)else _mM.K6(xp,_mM._f,p))-1
		ok5&=(gt!=0)==(nr>0)and(nr!=6 or gt==3)and(nr!=3 or gt in(1,2))
		if gt>0:cv=u6(bf,0x1000)|(u6(bf,0x1008)<<64);bv,yv=u6(bf,0x1010),u6(bf,0x1018);ok5&=(cv*cv+2)%p==0 and bv*bv+2*yv*yv==p
		fbn+=1
	fbm=fbi/fbn;ok5&=math.log2(1.05*(fbm+6200./3.+750.))<=_mM.MB
	bf=bytearray(0x20000);ads=[0x4000+rg.randrange(0x10000)for _ in R(8)];ev={}
	for j,ad in enumerate(ads):p6(bf,0x1000+8*j,ad);bf[ad]=ev[ad]=(j*7)&255
	for ad in ads:ev[ad]=(ev[ad]+19)&255
	ir6,em=rn(P_,L_,'w5170_desc_direct_hit8_ls64_asm',bf,(0,19,0,0,0,0x1000),0x1f000,1000)
	ok6=em.x[5]==0x1040 and all(bf[ad]==v for ad,v in ev.items())and((ir6-1)/8.)*1.05<=DW._aj
	prs=[p for p in _mM._j(1700)if p>=3][:256];bf=bytearray(0x10000)
	for q,p in enumerate(prs):rr=[pow(1<<64,j,p)for j in R(8)];p6(bf,0x2000+16*q,p|rr[1]<<16|rr[2]<<32|rr[3]<<48);p6(bf,0x2008+16*q,rr[4]|rr[5]<<16|rr[6]<<32|rr[7]<<48)
	ok7=True;tdi=0;tdn=8 if full else 2
	for t_ in R(tdn):
		N_=rg.randrange(1<<480,1<<510)
		if t_%2==0:f_=prs[t_%20]**2*prs[(t_*7)%256];N_=(N_//f_)*f_
		for j in R(8):p6(bf,0x1000+8*j,N_>>64*j)
		tdi+=rn(P_,L_,'w5170_desc_norm_td_ls64_asm',bf,(0x1000,0x2000,256),0xf000,500000)[0]
		rf=N_
		for p in prs:
			while rf%p==0:rf//=p
		ok7&=sum(u6(bf,0x1000+8*j)<<64*j for j in R(8))==rf
	tdm=tdi/tdn;ok7&=tdm*1.05+450.<=_mDESC.Of;ok8=True;li={}
	if full:
		cs=S._e((_P(d)/'kernels_w11_cof_b15.s').read_text(encoding='ascii'));st_=next(i for i,l_ in enumerate(cs)if l_=='.Lw48_div128_rnd:')
		Pc,Lc=S._c([l_.replace(r'\()','')for l_ in cs[st_:]if l_.endswith(':')or not l_.startswith('.')]);gb=bytearray(0x1000)
		for i in R(12):p6(gb,(i*12+i)*8,1024);p6(gb,1152+(i*12+i)*8,1<<20)
		for nb_,cp_ in((44,220000),(52,245000)):
			irs_=[]
			for _ in R(4):
				p=rg.randrange(1<<(nb_-1),1<<nb_)|1
				while not _mM.LE(p):p+=2
				V_=[1]+[rg.randrange(1,p)for _ in R(11)];c0=[p]+[(-V_[i]%p)-(p if(-V_[i]%p)>p//2 else 0)for i in R(1,12)];bf=bytearray(0x20000);bf[0x2000:0x3000]=gb
				for i in R(12):v_=c0[i]&((1<<128)-1);p6(bf,0x3800+16*i,v_);p6(bf,0x3808+16*i,v_>>64)
				irs_.append(rn(Pc,Lc,'w48_hnf_lll12_ls64_asm',bf,(0x1000,0x2000,0x4000,0,0x3800),0x1e000,5000000)[0])
				ok8&=all(sum(s6(bf,0x1000+r_*128+c_*8)*V_[c_]for c_ in R(12))%p==0 for r_ in R(12))
			ok8&=sum(irs_)/len(irs_)*1.05+12000<=cp_;li[nb_]=round(sum(irs_)/len(irs_),1)
	sp_r=PP.N1(_mM,2.**52.5,_mM.OP['lf'],_mM.OP['lg'])['ram_log2'];ok_sp=sp_r<64. and DW.W5170_RB_SHA16=='b43491507eb8f445'
	res=dict(ok=bool(ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and ok7 and ok8 and ok_sp),unit4_ir=round(ir1,4),tgcsr_ir=round(ir2,4),z6_ir=round(ir3,2),sm_ir=ir4,fb_ir=round(fbm,1),hit8_ir=round((ir6-1)/8.,4),norm_td_ir=round(tdm,1),lll12_id_ir=li,split_ram_log2=round(sp_r,4),rb_sha16=DW.W5170_RB_SHA16)
	_W5170_C[k]=dict(res);return res
