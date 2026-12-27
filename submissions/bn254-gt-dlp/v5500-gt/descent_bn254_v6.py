from math import ceil as cU,log2 as cV,floor as cW,factorial as cX,sqrt as cY,log1p as cZ;cT='W5170_LA_LS64_ON'
_h=bool;_i=range;_k=enumerate;_c='_aS';_C='IDEAL';_B=False;_A='FIX_LLL';y=zip;o=sorted;k=map;A5=1.;j=.0;Aa='phi_dag_one';Ab='w_dag_one';AD='c_det_one_wc';AQ='univ_boot_wc_ir_int';AR='univ_pair_setup_p59_ir_int';AU='n_zero';Ac='two_stage_measured_ir_log2';Ad='special_q';Ae='measured_limb_ir_log2';Af='s_max_det';Ag='t4_geom';Co='c_vals';Cp='phi_vals';Cq='w_vals';Cr='boot_dp';Ah='OMEGA_BITS';Ai=_A;Aj='PAIR_SETUP';Ak='SIEVE_HIT';A2='phi_dag_one_wc';A4='w_dag_one_wc';AB='c_tail_z6';AC='obs_within_uniform';AF='exact_div_errors';AG='inductive_sr_inv_ok';AK='monotone_d_ok';AL='two_stage_ok';C0='primes16';AM=divmod;n='little';u='fano_v_over_m';l='swaps';BH='boot';A6='inf';A7=complex;A1='descent';As='cells';m='B';h='mean';AV='rec';AH='plan59';AW=list;q=_h;d=_k;a=o;Z=abs;Y='f';X=y;U=pow;W=all;R='g';O=True;P=int;Q=dict;M=tuple;N=float;J=_B;K=min;H=None;I=round;G=sum;E=max;D=len;B=j;A=A5;C=_i;import functools as AX,math as S,stor_bound as Aw;V=AX.lru_cache(H);from math import exp,factorial,floor,ceil,log,log1p,log2,sqrt;from fractions import Fraction as F;import c6_adaptive as L;BE=L.LR;BF=L.MH;BI=L.Oh
def Ia(a,n):
	B=a;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
Ax=log(2.);AI=2e4;T=A/1024.;Cs=16;Og=286.;AS=12;NL=30,210,2310,30030,510510;Ay=.05;AT=.6;Az=110;A_=2.**29;A8=32;b=2;D1=.9;D2=2.;C4=1e1;AY=A;BJ=.5;C5=.001;Ct=112.;Cu=44;Cv=6.*cV(21888242871839275222246405745257275088696311157297823662689037894645226208583);L7=6.*cV(0x44e992b44a6909f1);Mr=[(1/6,-.1,-2.1),(1/6,9.5,1.2),(1/6,15.85,3.75),(1/6,22.2,6.35),(1/6,29.,9.),(1/6,50.5,18.5)];MJ=[(-95.,-55.),(-1e1,-55.),(B,-55.),(8.,-55.),(14.,-55.),(2e1,-55.)];BA=4.;cC=O;JC=24;Jo=11e2;KF=60;Jy=64e1;Ii=J;JD=(12,1278.),(19,1215.),(23,1138.),(40,968.),(46,862.),(62,621.),(73,486.),(76,349.);Id=.0;M3=156e7;Ed=1;KW=O;_1=A;Cw=3e1;EN=2.**27;EO=2.**26;EP=2.**70;Cx=8.;EQ=64.;DF=48;AZ=-.995;L8=-.946;A3=96.;C6=.6869;c=96;t=.999;Cy=24.;BOUND_CELL_Q2_ON=O;N4=O;IR=O;BG=2.*log(59./8.);SIEVE_HIT=64.;SCAN=2.;ZERO=.25;PAIR_SETUP=2.**26.2;BK=2.**33;W5170_DESC_NORM_ON=O;Of=16384.;IL=16384.;IDEAL=2.**26;OA=2.**23;p=r=s=AN=v=w=O;BL=82025.;FIX_LLL=2.**40;OMEGA_BITS=E(1,A8//2);Al={};e,f,g,z,i,A0,AO=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;Iy=Q(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=AO);_X=Q(SIEVE_HIT=4e1,SCAN=43/256,ZERO=34/1024,PAIR_SETUP=2595e4,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20)
if p:SIEVE_HIT=_X[Ak]
if r:SCAN=_X['SCAN'];ZERO=_X['ZERO']
if AN:PAIR_SETUP=_X[Aj]
if s:IDEAL=_X[_C]
if v:FIX_LLL=_X[Ai]
if w:OMEGA_BITS=_X[Ah]
ER=4;ES=328,380;Cz=O;ME=54.4;NE=72
def DA(l):B=l*Ax;return l-cV(B)+cV(A+A/B+2./(B*B))
Ec=.0,.0,48.,107.,173.,262.,434.,563.,714.,1032.,126e1,152e1,1765.;I2=O;cB=O;cD=O;cF=O;ck=O;cO=O;cN=O;Hq=O;I0={18:405e1,19:468e1,20:505e1,21:565e1,22:588e1,23:655e1};cI={13:2413.,14:269e1,15:3065.,16:3345.,17:3776.,18:3839.,19:434e1,20:4687.,21:5174.,22:5524.,23:6025.,24:6163.,25:6689.,26:7209.,27:7813.,28:8189.,29:8875.,30:9044.,31:9777.,32:10327.};I1={13:245e1,14:275e1,15:323e1,16:334e1,17:389e1,18:447e1,19:486e1,20:516e1,21:583e1,22:615e1,23:659e1,24:678e1,25:756e1,26:806e1,27:875e1,28:903e1,29:993e1,30:1035e1,31:1093e1,32:1138e1};ID={13:219e1,14:246e1,15:284e1,16:292e1,17:334e1,18:349e1,19:396e1,20:434e1,21:482e1,22:498e1,23:55e2,24:569e1,25:631e1,26:677e1,27:738e1,28:758e1,29:821e1,30:848e1,31:92e2,32:972e1}
def cG(L):a=cF and cD and cB and I2;return K(HY(L),ID[L])if ck and a and L in ID else K(HY(L),cI[L])if a and L in cI else HY(L)
_3={13:2462.,14:276e1,15:3075.,16:3406.,17:381e1,18:424e1,19:4694.,20:52e2,21:5741.,22:608e1,23:645e1,24:6823.};_2={25:742e1,26:798e1,27:86e2,28:938e1,29:998e1,30:1062e1,31:1139e1,32:1212e1}
def HY(L):
	if Hq and ck and cF and cD and cB and I2 and L in I0:return I0[L]
	if ck and cF and cD and cB and I2 and L in I1:return I1[L]
	if cB and 13<=L<=(32 if cD else 24):return _3.get(L,_2.get(L,K(14.5*L*L+6e1*L+12e1,11.8*L*L+5e1*L+12e1)))
	return Ec[L]if L<=12 else 14.5*L*L+6e1*L+12e1
def Bv(a):A=E(b,cU(a/64.));return HY(A),A
def _0(a):A=a;B=E(b,cU(A/64.));C=2.*A*(23.*B+23.)+4.*B+1e1;return K(C,cU(2.*A/48.)*(64.*B+56e1)+16e2)if cB else C
DB=_0
def B1(x):return 1.26*x/log(x)if x>=17 else 7.
def B3(x):return B1(x)+2.*cY(x)
@AX.lru_cache(16)
def LJ(e,d,a):
	A=a;E=cU(1.5*e)*11;B=A
	for C in(2,3,5,7,11,13,17):
		if A%C==0:B=B//C*(C-1)
	F=B//2;D=cU(d/A)+1;G=6*(A//2+D)+3*F*D if d>e else 0;return 1.1*(E+G),E,G,F,D
def Nz(a,b):
	I,J=D(a),D(b);E=0
	while E<I and a[E]==B:E+=1
	if E==I:return[B]
	L=I-1
	while L>E and a[L]==B:L-=1
	F=0
	while F<J and b[F]==B:F+=1
	if F==J:return[B]
	M=J-1
	while M>F and b[M]==B:M-=1
	K=[B]*(L+M+1);N=a[E:L+1];O=b[F:M+1];A,H=D(N),D(O)
	if A>H:N,O=O,N;A,H=H,A
	R=N[::-1];T=S.sumprod;U=E+F
	for G in C(A+H-1):P=0 if G<H else G-H+1;Q=G if G<A-1 else A-1;K[U+G]=T(R[A-1-Q:A-P],O[G-Q:G-P+1])
	return K
B4=M(a({P(I(2.**(A/2.)))for A in C(12,74)}));AE={};Ks={};KN={};Mj={}
def B5(d,a,steps=256):
	B=steps;A,G=cV(d),cV(a)
	if G<=A:return A,(),()
	D=(G-A)/B;H=M((A+D*B,A+D*(B+1),log((A+D*(B+1))/(A+D*B)))for B in C(B));E=[j]*(B+1)
	for F in C(B-1,-1,-1):E[F]=E[F+1]+H[F][2]
	return A,H,M(E)
An={}
def B6(d,a,steps):
	e=d,a,steps;A=An.get(e)
	if A is H:
		if len(An)>1024:An.clear()
		e_,c=cV(d),cV(a)
		if c<=e_:A=e_,(),(),(),(j,),(),()
		else:
			w_=(c-e_)/steps;iv=1./(e_*T);t0=M(e_+w_*i_ for i_ in C(steps));t1=M(e_+w_*(i_+1)for i_ in C(steps));f=M(log((e_+w_*(i_+1))/(e_+w_*i_))for i_ in C(steps));b=[j]*(steps+1)
			for i_ in C(steps-1,-1,-1):b[i_]=b[i_+1]+f[i_]
			A=e_,t0,t1,f,M(b),M(z_*iv for z_ in t0),M(z_*iv for z_ in t1)
		An[e]=A
	return A
def x(l,m,n,o,hi=J,steps=256):
	j=At.repeat;N=o;e=l;f=hi;g=I(e,6),m,n,f;P=AE.get(g)
	if P is not H:return P
	G=e-cV(AS);J,L,M,a,b,p,q=B6(m,n,steps);Q=D(N);R=G/J;h=S.sumprod
	if f:
		U=cW
		if R<=A:E=A
		else:V=U(R/T);E=N[V]if V+1<Q else A/cX(U(R))
		if M:
			W=A/(J*T);X=D(M);O=G-J
			if M[0]>=O:E+=b[0]
			else:
				F=X if M[-1]<O else Ao(O,M);c=J*T*(Q-1)
				if G-M[0]<c:E+=h(k(N.__getitem__,k(U,k(AJ.sub,j(G*W),q[:F]))),a[:F])
				else:
					for Y in C(F):Z=G-M[Y];i=U(Z*W);E+=(N[i]if i<Q else A/cX(U(Z/J)))*a[Y]
				if F<X:E+=b[F]
	else:
		d=cU
		if R<=A:E=A
		else:V=d(R/T);E=N[V]if V+1<Q else B
		if L:
			W=A/(J*T);c=J*T*(Q-1);X=D(L);O=G-J
			if L[0]>=O:E+=b[0]
			else:
				F=X if L[-1]<O else Ao(O,L)
				if G-L[0]<=c:E+=h(k(N.__getitem__,k(d,k(AJ.sub,j(G*W),p[:F]))),a[:F])
				else:
					for Y in C(F):
						Z=G-L[Y]
						if Z<=c:E+=N[d(Z*W)]*a[Y]
				if F<X:E+=b[F]
	P=K(E,A-1e-15)
	if len(AE)>65536:AE.clear()
	AE[g]=P;return P
import bisect as B7,operator as AJ,itertools as At
def Ao(d,a):return B7.bisect_left(a,d)
def B8(a,e,d):I=a-cV(AS);C=I/cV(e);G=D(d);F=E(C-2.,A);J=A if F<=A else d[cW(F/T)]if cW(F/T)+1<G else A/cX(cW(F));K=A if C<=A else d[cU(C/T)]if cU(C/T)<G else B;H=cY(e);return E(B,A-J/E(K,1e-300)*2./(H*log(H)))
def cH(a):A=a;B=E(1,cU(A/64.));return 2.*A*(48.*B+41.)+1e1*B+1e1
Ap={}
@V
def B9(n,o=A8,m=b):
	a=m;T=P(cU(n))-1;I=E(1,P(o)-1);b=I,a;J=Ap.get(b)
	if J is H or D(J)<=T:
		G=E(T,1400)
		def f(b):A=E(a,b+63>>6);return HY(A),_0(b),cH(b),2*b+20+63>>6,A
		U=[f(A)for A in C(G+2)];M=[B]*(G+1);N=[B]*(G+1);O=[B]*(G+1);Q=[0]*(G+1);R=[0]*(G+1)
		for A in C(G+1):
			if A<I:M[A],N[A],O[A],Q[A],R[A]=U[E(1,A+1)];continue
			c=A+1;V,W,X,Y,Z=U[c];d=A-I
			if d>=I:
				e=[I]
				for g in C(1,(c>>5)+2):
					S=g<<5
					for K in(S-11,S-10,S-1,S):
						if I<K<=d:e.append(K)
				for K in e:
					h,i,j,k,l=U[K+1];L=A-K;F=h+M[L]
					if F>V:V=F
					F=i+N[L]
					if F>W:W=F
					F=j+O[L]
					if F>X:X=F
					F=k+Q[L]
					if F>Y:Y=F
					F=l+R[L]
					if F>Z:Z=F
			M[A],N[A],O[A],Q[A],R[A]=V,W,X,Y,Z
		J=[(M[A],N[A],O[A],Q[A],R[A])for A in C(G+1)];Ap[b]=J
	return J[E(0,T)]
A9=[]
@AX.lru_cache(512)
def BB(F,A):
	C,D,G,K=A9;B=E(C(F)/N(F),C(A)/N(A));H=D(G,F);I=D(G,A+1)
	if H<I:
		J=E(K[H:I])
		if J>B:B=J
	return B
def cE():a=_h(cF and cD and cB and I2);b=_h(ck and a);c=_h(cO and b);return a,b,c,_h(cN and c)
def cS(m):a=1<<E(3,(m-1).bit_length());b=3<<E(2,((m+2)//3-1).bit_length());return K(a,b)if b>=m else a
@AX.lru_cache(32768)
def Aq(d,nb,h,f,e):
	A=e;B=h
	if not A9:import model_bn254_v6 as D,bisect as H;F=o((A,D.Jb(A)/N(A))for B in C(2,54)for A in((1<<B)+1,(3<<B-1)+1));A9.extend((D.Jb,H.bisect_left,[A for(A,B)in F],[A for(B,A)in F]))
	O,P,Q,R=A9;I=N((d+1)*(d+1))*(B+8.*A+12.);G=2*(d+1)*cU((2*nb+20)/64.);J=2*(d+1)*cU((2*A8+20)/64.);assert 1<<E(2,cU(cV(G)))<1<<54 and d+2<=1<<20;L=BB(J,G);M=2*(d+1)*f*(L+2e1)+(2*d+1)*(2.*B+2e1*A);S=K(I,M);b,c=cE()[2:4]
	if b:
		T=cS(2*d+2)
		if T<=1<<20:U=cU(nb/64.);V=cU((2*nb+cU(cV(d+2))+3)/59.5);a=(3.*(2.85*cV(T)+6.5)+3.95)if c else(3.*(3.1*cV(T)+5.)+4.5);S=K(S,2.*(d+1)*V*(27.*U+1e1)+V*T*a+(2.*d+1.)*((9.5*U+1e2)*V+B))
	return S
@AX.lru_cache(32768)
def AP(d,nb,f,e,a):
	A=a;C=e;D=f
	if d<=1:return B
	E=d//2;return AP(E,nb,D,C,A)+AP(d-E,nb,D,C,A)+Aq(d-E,nb,D,C,A)
Ar={}
def BC(A,d):
	I=A,d;C=Ar.get(I)
	if C is not H:return C
	J=[]
	for D in NL:
		if D>A:break
		L,L,L,F,B=LJ(A,d,D);O=cU(cV(E(2,F)));G=K(F,B);P=cU(E(F,B)/N(G));Q=1+cU(B/N(G));R=cU(cV(E(2,B)));J.append((D,D//2+B,F,B,O,G,P,Q,R))
	C=M(J);Ar[I]=C;return C
cL={}
def cR(s,t=A8,r=b):
	a=r;T=P(cU(s))-1;I=E(1,P(t)-1);p=I,a,cE()[0],_h(ck),_h(Hq);J=cL.get(p)
	if J is H or D(J)<=T:
		G=E(T,1400)
		def f(b):A=E(a,b+63>>6);return HY(A),cG(A),_0(b),cH(b),2*b+20+63>>6,A
		U=[f(A)for A in C(G+2)];M=[B]*(G+1);k=[B]*(G+1);N=[B]*(G+1);O=[B]*(G+1);Q=[0]*(G+1);R=[0]*(G+1)
		for A in C(G+1):
			if A<I:M[A],k[A],N[A],O[A],Q[A],R[A]=U[E(1,A+1)];continue
			c=A+1;V,n,W,X,Y,Z=U[c];d=A-I
			if d>=I:
				e=[I]
				for g in C(1,(c>>5)+2):
					m=g<<5
					for K in(m-11,m-10,m-1,m):
						if I<K<=d:e.append(K)
				for K in e:
					h,q,i,j,o,l=U[K+1];L=A-K
					if h+M[L]>V:V=h+M[L]
					if q+k[L]>n:n=q+k[L]
					if i+N[L]>W:W=i+N[L]
					if j+O[L]>X:X=j+O[L]
					if o+Q[L]>Y:Y=o+Q[L]
					if l+R[L]>Z:Z=l+R[L]
			M[A],k[A],N[A],O[A],Q[A],R[A]=V,n,W,X,Y,Z
		J=[(M[A],k[A],N[A],O[A],Q[A],R[A])for A in C(G+1)];cL[p]=J
	return J[E(0,T)]
cK={}
def cQ(f,h=A8,d=b):
	a=d;T=P(cU(f))-1;I=E(1,P(h)-1);k=I,a,cE()[0],_h(ck),_h(Hq);J=cK.get(k)
	if J is H or D(J)<=T:
		G=E(T,2048);U=[(4*m+4*s+53/7*e,40/11*m+4*s+81/11*e,46/13*m+4*s+95/13*e,1.15*(6*m+6*e),1.15*(m+e))for c in C(G+1)for l in(E(a,(c+64)>>6),)for m,s,e in((HY(l),cG(l),9.5*l+35.),)];q=[list(x)for x in U];b=[I]+[c for c in C(I+1,G+1)if U[c]!=U[c-1]]
		for p in C(2*I,G+1):
			r=q[p]
			for c in b:
				if c>p-I:break
				u,w=U[c],q[p-c]
				for j in C(5):
					if u[j]+w[j]>r[j]:r[j]=u[j]+w[j]
		J=[M(r)for r in q];cK[k]=J
	return J[E(0,T)]
cJ={}
def cP(e,f=A8,d=b):
	a=d;T=P(cU(e))-1;I=E(1,P(f)-1);k=I,a,cE()[0],_h(ck),_h(Hq);J=cJ.get(k)
	if J is H or D(J)<=T:
		G=E(T,2048);U=[(4*m+4*s+25/7*h+24/7*g,40/11*m+4*s+37/11*h+36/11*g,46/13*m+4*s+43/13*h+42/13*g,1.15*(6*m+4*h+3*g),1.15*(m+g))for c in C(G+1)for l in(E(a,(c+64)>>6),)for m,s,h,g in((HY(l),cG(l),8.*l+38.,6.6*l+26.),)];q=[list(x)for x in U];b=[I]+[c for c in C(I+1,G+1)if U[c]!=U[c-1]]
		for p in C(2*I,G+1):
			r=q[p]
			for c in b:
				if c>p-I:break
				u,w=U[c],q[p-c]
				for j in C(5):
					if u[j]+w[j]>r[j]:r[j]=u[j]+w[j]
		J=[M(r)for r in q];cJ[k]=J
	return J[E(0,T)]
Au={}
@AX.lru_cache(32768)
def BD(A,d,G,D,V,n,h,W,F,X,o=H,r=H):
	k,_,j,m=cE();E=N(A6);l=0;T=o if o is not H else 1.15*(6.*D+6.*X);U=r if r is not H else 1.15*((1. if k else 3.)*D+X);Y=4.6*D;L=j,m,A,d,G,D,h,W;B=Au.get(L);I=2.*F*V;Z=V+F*V
	if B is H:
		a=D+4.*W;B=M((E,F,H,I,J,B,K,L,1.15*(C+2.*M+B*(2.25*C+1.25*M+A*a))if j else 1.15*(C+B*(3.*C+4.*M+A*a)))for(E,F,H,I,J,A,B,K,L)in BC(A,d)for C in(AP(A,G,D,h,W),)for M in(Aq(A,G,D,h,W),))
		if len(Au)>65536:Au.clear()
		Au[L]=B
	for(b,c,J,C,O,i,e,f,g)in B:
		P=c*T+O*I
		if P>=E:continue
		Q=(P+3.*(J+C)*D+V+J*C*U+((C+15)//16)*V+K(16,C)*(J*U+V))if j else(P+3.*(J+C)*D+V+J*C*U+C*V)if k else(P+J*C*U+C*V);R=P+O*I+(J+C)*Y+e*n+g+(C+3.*F*J)*D+Z+f*I;S=R if R<Q else Q
		if S<E:E=S;l=b
	return E,l
Av={};AA={};_Cg={};_BD={};_CH=[18];Ee={A:(cU(1.5*A)*1.1,B3(A))for A in B4}
def C_(a7,a6,success,v):
	G,a8,a9,Z=cE();j=I(N(a7),6),P(cU(a6)),N(success),OMEGA_BITS;M=Ks.get(j)
	if M is not H:return M
	k=I(j[0]+Ay,4);f=j[1];a0=32*cU((2*f+20)/64.)-10
	if G:d,q,a,U,V,C=cR(f,A8,b)
	else:d,a,U,V,C=B9(f,A8,b);q=d
	a1=E(b,cU(f/64.));a2=HY(a1);l=f//OMEGA_BITS;Al[j]=l;a3=(2.*Az*(f+l)+8./3.*l*f)*a2;n=2*l*A_+a3;m=12.*C+12.*l;O=cZ(-j[2]);r=H;h=N(A6);w=id(v);D=(4.*d+4.*q+8.*m)if G else(11.*d+1e1*m)
	if Z:L,u,F,X,Y=cP(f,A8,b)if Hq else cQ(f,A8,b)
	else:L=4.*d+4.*q+(53./7.)*m;u=(40./11.)*d+4.*q+(81./11.)*m;F=(46./13.)*d+4.*q+(95./13.)*m;X=Y=H
	ac=(f,G,a8,a9,Z,Hq,OMEGA_BITS);aa=_Cg.get(ac)
	if aa is H:
		aa=[]
		for c in B4:
			if Z:e=cU(1.442812*c+1.44429*c**.5+4.3281*c**(1./3.))+1;g=K(e*L+16.*a+48e1*d+2.*a,e*u+16.*a+72e2*d+2.*a,e*F+16.*a+288e2*d+2.*a)
			elif a9:e=cU(1.5*c);g=K(e*L+16.*a+48e1*d+2.*a,e*u+16.*a+72e2*d+2.*a,e*F+16.*a+288e2*d+2.*a)
			elif a8:e=cU(1.5*c);g=(e*u+16.*a+72e2*d+2.*a)if c>=65536 else(e*D+16.*a+48e1*d+2.*a)
			else:e,W=Ee[c];g=(e*D+W*a+45e1*d+2.*a)if G else(e*D+W*a)
			aa.append((c,g))
		if len(_Cg)>256:_Cg.clear()
		_Cg[ac]=aa
	bi_=_CH[0];lv=len(v);l12=cV(AS)
	def _ev(ix_,c,g):
		nonlocal h,r,bi_
		Q=k,c,w;o=Av.get(Q)
		if o is H:o=Av[Q]=B8(k,c,v)
		if o<=B:return
		R=k,c,c*3000,w;y=AA.get(R)
		if y is H:
			if len(AA)>65536:AA.clear()
			y=AA[R]=x(k,c,c*3000,v,J)
		S=y*o*AT
		if S<=1e-12 or cU(O/cZ(-S))*g+n>=h:return
		for s in(1,3000,1000,500,300,200,100,50,30,10):
			p=c*s
			if s>1 and c<NL[0]:break
			if s==3000:z=y
			elif s==1:
				r_=(k-l12)/cV(c);z=1.-1e-15 if r_<=1. else(v[v_]if(v_:=cU(r_/T))<lv else B)
				if z>1.-1e-15:z=1.-1e-15
			else:
				T_=k,c,p,w;z=AA.get(T_)
				if z is H:
					if len(AA)>65536:AA.clear()
					z=AA[T_]=x(k,c,p,v,J)
			t=z*o*AT
			if t<=1e-12:
				if s==1:continue
				break
			A=cU(O/cZ(-t))
			if A*g+n>=h:
				if s==1:continue
				break
			if s==1:
				i=A*g+n
				if i<h:h=i;r=i,c,p,0,t;bi_=ix_
			elif c>=NL[0]:
				bk_=(c,p,a0,d,a,U,V,C,l,m,X,Y,G,a8,a9,Z);bd_=_BD.get(bk_)
				if bd_ is H:
					bd_=BD(c,p,a0,d,a,U,V,C,l,m,X,Y)
					if len(_BD)>131072:_BD.clear()
					_BD[bk_]=bd_
				a4,a5=bd_;i=A*(g+a4)+n
				if i<h:h=i;r=i,c,p,a5,t;bi_=ix_
	ad=len(aa);ab=_CH[0]
	if 0<=ab<ad and aa[ab][1]+n<h:_ev(ab,aa[ab][0],aa[ab][1])
	for ix_,(c,g)in enumerate(aa):
		if g+n>=h:break
		if ix_==ab:continue
		_ev(ix_,c,g)
	_CH[0]=bi_;Ks[j]=r;return r
def BM(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
_NBC=[H]
def pre_nb(g):
	import desc_w2 as f,sys as Br,fd_bounds as BE
	J=6e1;d=M(g[BH]);e=M(g['ea']);o,a,n,cj=f.I5(d);AK,h=f.IU(e);r=(o-J)/c;O=J+AK*r
	Aj=f.IP(Br.modules[__name__],g);s=f.Iv();C2=c*s;DK=r/s;b=M((A*s,B)for(A,B)in Aj);C8=[AK]+[A[0]for A in Aj]+[a];U=D(C8)-1
	i=(J,N(o),a*s,n,C2,AK*s,h,b,DK,O,M(C8))
	_NBC[0]=(i,(BE.Nb(J,N(o),a*s,n,C2,AK*s,h,b),[BE.Oj(J,DK,C2,AK*s,C8[A]*s,h,O,Nz)for A in C(1,U)]))
def LY(c1,c3,a8,a6,c2,log2_rels,peel_h,nf_main=405.,ng_main=469.,aa=B):
	ai=AX.lru_cache;Q1=S.sumprod;Q2=At.repeat;aQ='rec_svp';import desc_w2 as f,sys as Br;c6='ecm';AD=aa;B4=c2;Ae=c3;g=c1;J=6e1;bh=f.Ko if f.IA else f.M4;AE=P(I(10*bh));Bs=P(I(10*J));Cm=6;bi={P(A):B for(A,B)in g[As].items()};Af=g['omitted_law'];bj=g['base_prim_c6'];c5=g[AH];bk=M(g[BH]);bl=M(g['ea']);L=getattr(Ae,'__globals__',{}).get('_ax',lambda:[Ae(A*T)for A in C(32770)])()
	def Bt(u):
		if u<=A:return A
		C=cU(u/T);return L[C]if C<D(L)else B
	def Bu(u):
		if u<=A:return A
		B=cW(u/T)
		if B+1>=D(L):return A/cX(cW(u))
		return L[B]
	def E0(b,c):a=cU(b/(c*T));return A if a<=0 else L[a]if a<D(L)else B
	def Bw(u,t):A=Ae(u);return Ae(u-t)/A if A>B else B
	def B5(a,b,success=.999):return C_(a,b,success,L)[0]
	def B6(d,c,b,success=.999,step=6.):a=c;return B5(a,b,success)if a>d+1e-09 else B
	@V
	def D4(j,k,i):
		b=k;c=E(1,cU(b/64.));d=B4(0,j,A);h=E(0,K(cU(cV((cU(d/64.)+1)/c)),P(i)));a,e=H,0
		for f in C(0,h+1):
			g=a6(d,leaf=c,L=f)
			if a is H or g<a:a,e=g,f
		return a+DB(b)+12.*Bv(b)[0],e
	def Bx(e,f,a):b=E(a,A);c,d=D4(e,f,cV(b));return c*(A+2.**d/E(a,1e-300))
	def D5(x):return G(2.**(x-6.+.53-A-1)*(a8(2.**(A+1))+3.*2.**(A+1))for A in C(cU(x-6.+.53)))
	@AX.lru_cache(256)
	def Ag(n,f,j,g,kmax=Cs):
		c=g;d=f;a=(n-d)/c;k=[cZ(a/(d+A*a))if A<j else B for A in C(c)];m=[cZ(a/(d+A*a))if A>=j else B for A in C(c)];b=[[A]]
		for l in C(1,kmax+1):b.append([A/l for A in Nz(b[-1],k)])
		o=[[A],m];h={};from array import array as _ad
		for e in C(kmax+1):
			for i in C(2):
				arr=b[e]if i==0 else Nz(b[e],o[1])
				if any(arr):h[e,i]=_ad('d',arr)
		return h,a
	@AX.lru_cache(64)
	def By(m,H,n,F,I,J,kmax=Cs):
		V=kmax;f=H;w,o=Ag(n,f,F,I,V);s=[[B,B]for A in C(V+1)];g=D(L);x,y,z,E,t=Q1,L.__getitem__,AJ.sub,AJ.mul,Q2
		for((h,i),j)in w.items():
			q=h+i;u=K(D(j)-1,P(cW((m-q*o-q*f)/o)))if o>0 else D(j)-1
			if u<0:continue
			b=(m-q*f+J)/(f*T);e=o/(f*T);p=B;l=u+1
			if e>B:
				a=K(l,0 if b<=B else cU(b/e))
				while a>0 and b-(a-1)*e<=B:a-=1
				while a<l and b-a*e>B:a+=1
				if a<l:p+=G(j[a:l])
				if a>0:
					c=0 if b<=g-1 else K(a,cW((b-(g-1))/e))
					while c>0 and cU(b-(c-1)*e)<g:c-=1
					while c<a and cU(b-c*e)>=g:c+=1
					if c<a:p+=x(k(y,k(cU,k(z,t(b),k(E,C(c,a),t(e))))),j[c:a])
			else:r=cU(b);p=(A if r<=0 else L[r]if r<g else B)*G(j[:l])
			s[h][i]=p
		d=[[B,B]for A in C(V+1)]
		for i in C(2):
			v=B
			for h in C(V+1):v+=s[h][i];d[h][i]=v
		return M(M(A)for A in d)
	def D6(m,e,n,d,kA,h,f,g):
		b=g;a=e;m=cU(m)
		if n<=a:return Bt((m+b)/a)
		c=By(m,a,n,d,f,b,kA);return c[kA][0]+(c[kA][1]if h else B)
	a4={}
	@ai(1024)
	def B7(m,J,n,I,kA,O,M,N):
		q=N;g=J;m=cW(m)
		if n<=g:return Bu((m+q)/g)
		x,l=Ag(n,g,I,M,kA);h=B;i=D(L);r=A/(g*T);d=l*r;y,z,E,F,s=Q1,L.__getitem__,AJ.sub,AJ.mul,Q2
		for((t,u),f)in x.items():
			if t>kA or u and not O:continue
			v=t+u;o=m-v*g
			if o<0:continue
			H=K(D(f)-1,P(o/l))if l>0 else D(f)-1;b=(o-v*l+q)*r;j=H+1
			if d>B:
				a=K(j,0 if b<=1024. else cU((b-1024.)/d))
				while a>0 and b-(a-1)*d<=1024.:a-=1
				while a<j and b-a*d>1024.:a+=1
				if a<j:h+=G(f[a:j])
				if a>0:
					c=0 if b<i-1 else K(a,cW((b-(i-1))/d))
					while c>0 and P(b-(c-1)*d)+1<i:c-=1
					while c<a and P(b-c*d)+1>=i:c+=1
					if c>0:
						for p in C(c):
							if f[p]:h+=f[p]*(A/cX(P((b-p*d)*T)))
					if c<a:
						w=(b,d);e=a4.get(w)
						if e is None or c<e[0]or a>e[1]:e=(c,a,list(k(z,k(P,k(E,s(b),k(F,C(c,a),s(d)))))));a4.clear()if D(a4)>32 else None;a4[w]=e
						h+=y(e[2][c-e[0]:a-e[0]],f[c:a])
			else:h+=G(f[:j])*(A if b<=1024. else L[P(b)]if P(b)+1<i else A/cX(P(b*T)))
		return K(h,A)
	def D7(m,a,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(cW(m),a,T,512))
	bm=E(B,Af[Y][3]+Af[R][3]-A);B8=bm*bj
	def Bz(f,m,n,i,kA,j,g,slack,jb=J):B=g;a=P(cW((slack-A-m/128.)*ER));b,e,I,h=Af[f];C=lambda xg:B7(E(m-xg,A),jb,n,i,kA,j,c,B)if m-xg>A else A;J=G(e[E(0,a-ES[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(D6(m,jb,n,i,kA,j,c,B)*b)
	def E1(nf,ng,n,b,kA,e,slack):a=slack;c=Bz(Y,cU(nf),n,b,kA,e,AZ,a);d=Bz(R,cU(ng),n,b,kA,e,L8,a);return E(B,A-c-d)*B8
	@V
	def AF(i,j,bskip=B,a0=300,a1=Bs):
		d=bskip;g=i/4.;e=B
		for a in C(a0,a1):
			f=a/1e1;b=f+.1;h=2.**(log2_rels-b)*Cm*Bw(j,b/J);c=A if IR and a>=AE else exp(-h*(A-(peel_h if a>=AE else.4)))
			if d>B and a>=AE:c=K(A,c+d)
			e+=Bw(g,b/J)*log(b/f)*c
		return e
	B_,AG=nf_main/J,ng_main/J
	def D9(nf,ng):return(AF(cU(4.*nf/J),B_,B)if nf else B)+(AF(cU(4.*ng/J),AG,AD)if ng else B)
	o,BD,n,cj=f.I5(bk);AK,h=f.IU(bl);p=_h(f.M9);r=(o-J)/c;A0=J+BD*r;O=J+AK*r;import fd_bounds as BE;ax=KF if cC else 0;br=Jy if cC else B;bs=J+ax*r if ax else A0;ak=cC and JC>AK and JC<ax and Jo>br;bt=JC if ak else 0;cl=Jo if ak else B;cm=J+bt*r if ak else bs;bu=_h(cC and Ii and JD);Aj=f.IP(Br.modules[__name__],g);s=f.Iv();C2=c*s;DK=r/s;DL=M((A*s,B)for(A,B)in Aj);C8=[AK]+[A[0]for A in Aj]+[BD];Al=[h]+[A[1]for A in Aj];BK=[J+A*r for A in C8];U=D(Al);cK=(J,N(o),BD*s,n,C2,AK*s,h,DL,DK,O,M(C8));nb_=_NBC[0];_NBC[0]=H;bg=(lambda nb_=nb_[1]:nb_)if(nb_ is not H and nb_[0]==cK)else(lambda:(BE.Nb(J,N(o),BD*s,n,C2,AK*s,h,DL),[BE.Oj(J,DK,C2,AK*s,C8[A]*s,h,O,Nz)for A in C(1,U)]));bf=BE.IQ(bg);aR,Ah,DA,c7,c8,B9,BB,BC,bn,c9,ca,cb,cc,cd,ce,cf,cg,ch,ci,bo,bp,bq=f.M8(Br.modules[__name__],g,L,Bt,Bu,B5,B6,Bx,Ag,B7,D7,AF,bi,Af,B8,B_,AG,AD);cJ=Br.modules[__name__];Ag.cache_clear();By.cache_clear();B7.cache_clear();a4.clear();cJ.AE.clear();cJ.AA.clear();cJ.Au.clear();cJ.An.clear();cJ._BD.clear();cJ._Cg.clear();cJ.Av.clear();cJ.cL.clear();cJ.cK.clear();cJ.cJ.clear();cJ.Ap.clear();cJ.BD.cache_clear();cJ.Aq.cache_clear();cJ.AP.cache_clear();import gc as _g2;_g2.collect();(C3,DM),c4=BE.II(bf)if bf else bg();DN=[H]+c4;BG={};_m=E(D(v)for v in C3.values());_e=[i*DM for i in C(_m+2)];ck=J*T;cB={};cF=L[::-1];cG=D(L)-1;cD=E(cW(D(Y)*DM/ck)+X*1024 for X,Y in C3.items());cE=cD+2;cH=E(cU(E(X*J+(D(Y)-1+X)*DM for X,Y in C3.items()))+1,(cD*15+255)//256);cI=((D(L)-2)*15)//256
	@V
	def t(m):
		Z,E=C3,DM;V=B;P,H,N,a,b=D(L),ck,cU,Q1,L.__getitem__
		if Id==B and H==.05859375 and m==int(m)and cH<=m<=cI:
			l,h=divmod(int(m)*256,15);g=cB.get(h)
			if g is None:
				n=h/256;o=[cW((kk*E-n)/H)for kk in C(_m)];g=[B]*cE
				for(X,Y)in Z.items():
					p=X*1024+1
					for kk,q in d(Y):g[o[kk]+p]+=q
				cB[h]=g
			i=cG-l-1;return a(cF[i:i+cE],g)
		c,e,W=AJ.sub,AJ.truediv,Q2
		for(X,Y)in Z.items():
			Q=K(D(Y)-1,cW((m-X*E-X*J)/E))+1
			if Q<=0:continue
			A=m-X*J+Id;F=K(Q,0 if A<=j else N(A/E))
			while F>0 and(A-(F-1)*E)/H<=j:F-=1
			while F<Q and(A-F*E)/H>j:F+=1
			if F<Q:V+=G(Y[F:Q])
			if F>0:
				R=(P-1)*H;M=0 if A<=R else K(F,cW((A-R)/E))
				while M>0 and N((A-(M-1)*E)/H)<P:M-=1
				while M<F and N((A-M*E)/H)>=P:M+=1
				if M<F:
					U=BG.get(A)
					if U is None:
						I=0 if A<=R else cW((A-R)/E)
						while I>0 and N((A-(I-1)*E)/H)<P:I-=1
						while N((A-I*E)/H)>=P:I+=1
						O=0 if A<=j else N(A/E)
						while O>0 and(A-(O-1)*E)/H<=j:O-=1
						while(A-O*E)/H>j:O+=1
						O=K(O,_m);U=I,list(k(b,k(N,k(e,k(c,W(A),_e[I:O]),W(H)))));(BG.clear()if D(BG)>=64 else None);BG[A]=U
					I,f=U;V+=a(f[M-I:F-I],Y[M:F])
		return V
	u=g[Cr];m=Cv+L7;A1=cU(u['ng_hi'])
	@V
	def BJ(m):return D1*(A-.001*(m/2e1+2.*(n+1)))*C6*B8*.5*E(B,A-AF(cU(4.*m/J),AG,AD,300,AE))
	@V
	def Ak(m):return K(A,D2*BI(m-C4,O,h,512))
	C7=ai(H)(lambda m_,t_:BI(m_,O,t_,512));DO=[H]+[[(K(h,B+8)+C4,K(h-B,Al[A]),C)for(B,C)in DN[A]]for A in C(1,U)]
	@V
	def A2(a,m):
		if a==0:return Ak(m)
		c=A2(a-1,m);b=B
		for(d,e,f)in DO[a]:b+=f*C7(m-d,e)
		return K(c,D2*b)
	import model_bn254_v6 as AL;Am=Bv(1975)[0];bv=(1<<31)*Am;C9=lambda da,db:AL.Jb(63*(da+db+1))+(da+db+1)*4.*Am;bw=G((1<<31-A)*6.*C9(1<<A,1<<A)for A in C(32));bx=G((1<<32-A)*G(2.*C9(2<<A,2<<A)for A in C(A))for A in C(1,32));ay=bv+bw+bx+(1<<32)*(1224500+2.*Am)+61.*(1<<32)*Am+1975.*IDEAL;al=N(1<<59);assert ay<al and cV(ay)<=58.324;a2=64;aS=10611996;v=aS;aT=0
	for aU in C(2,a2+1):
		while v%aU==0:v//=aU
	for b in C(1,a2):
		az=1
		for aA in C(1,a2+1):az=az*(b*a2+aA)%aS
		if S.gcd(v,az%v)>1:
			aT+=1
			for aV in C(b*a2+1,(b+1)*a2+1):
				while v%aV==0:v//=aV
	assert v==1 and aT==2;i=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def DS(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=i(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=i(B,G,n)[:A]
		return B[:d]
	def Ao(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=DS(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=i(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=i(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	A4=13199;aB=[1]
	for aA in C(1,9):aB=i(aB,[aA,1],A4)
	w=[[[-A*8%A4,1]for A in C(8)]]
	while D(w[-1])>1:w.append([i(w[-1][2*A],w[-1][2*A+1],A4)for A in C(0,D(w[-1])//2)])
	BQ=[Ao(aB,w[-1][0],A4)]
	for CE in reversed(w[:-1]):BQ=[Ao(BQ[A//2],CE[A],A4)for A in C(D(CE))]
	assert[A[0]for A in BQ]==[S.prod(A*8+B for B in C(1,9))%A4 for A in C(8)];ab=q(getattr(AL,'_aX',_B)and p and aQ in u);aC=q(getattr(AL,'_aK',_B)and ab);ah=q(getattr(AL,'_av',_B)and aC);aw=q(getattr(AL,'_cy',_B)and getattr(AL,_c,_B)and ah);aP=q(getattr(AL,'_aR',_B)and aw);be=48 if(getattr(f,'_aq',_B)and aP)else 47 if aw else Cu;CF=Bx(O,A1,2.**be);A5=[B5(O,A1,.999)+B6(O,BK[1],Al[0],.999)+(n+1)*OA+(B if cC else al)]+[B6(BK[A],BK[A+1],Al[A],.999)for A in C(1,U)];cn=A5[0];co=A5[1]if U>1 else B;cp=A5[-1]if U>2 else B;by=13e5 if aP else 2e6 if aw else 12e6 if ah else EN;bz=4e6 if ah else EO;CG=55e5 if(aw and IDEAL==_X[_C])else 105e5 if ah and IDEAL==_X[_C]else IDEAL;bA=85e5 if aP else 255e5 if getattr(AL,_c,_B)and ah else 225e6 if aC else 955e6 if ab else 142e7 if p else M3;bB=2 if p else Ed;Aq=.505 if ab else.005;A6=u[aQ]if ab else u[AV];BS=(bA if FIX_LLL<=_X[_A]else FIX_LLL)+by+bB*(Of+bz)+EQ+(B if aC else 7e6 if ab else B);Z=[];AN=[];AO=[];BT=[];AP=[];BU=[[]for A in C(U)];aW=K(BJ(A)for A in C(1,A1+1))
	for x in A6:
		aa=x[3]if p else x[3][:1]if x[2]and x[2][0]==0 else[];Ar=[t(cU(m+A/1e2+.005))for A in aa];aD=G(Ar);DX=[cW(m+A/1e2-Aq)for A in aa];BW=[G(A2(A,B)for B in DX)for A in C(U)];Z.append(aD);BT.append((aD*aD-G(A*A for A in Ar))/2.);AP.append(BW[0])
		for aX in C(U):BU[aX].append(BW[aX])
		AN.append(BS+D(Ar)*(CF+CG+Cx)+G(BW[A]*A5[A]for A in C(U)));AO.append(D(Ar))
	F=D(Z);AQ=G(Z)/F;AR=G(AN)/F;BX=G(BT)/F;CJ=G(AO)/F;BY=cY(G((A-AQ)**2 for A in Z)/(F-1));BZ=cY(G((A-AR)**2 for A in AN)/(F-1));bC=BY/cY(F);bD=BZ/cY(F);cq=G(((A-AQ)/BY)**3 for A in Z)/F;cr=G(((A-AQ)/BY)**4 for A in Z)/F;cs=G(((A-AR)/BZ)**3 for A in AN)/F;ct=G(((A-AR)/BZ)**4 for A in AN)/F;am=AQ-3.*bC;bE=AR+3.*bD;bF=CJ-3.*cY(G((A-CJ)**2 for A in AO)/(F-1)/F);aY=cY(G((A-BX)**2 for A in BT)/(F-1)/F);aZ=2.**Cw*(BX+3.*aY)/(am/BA);e=[cU(m+B/1e2+.005)for A in A6 for B in(A[3]if p else A[3][:1]if A[2]and A[2][0]==0 else[])];a_=[(cV(t(A))-cV(t(A+8)))/8. for A in C(K(e)-80,E(e)+1,8)];bG=K(a_);bH=E(a_);an=aE=H
	for AS in(bG,bH):
		AT=A
		for ac in u[C0]:AT*=(A-A/ac)/(A-ac**(AS-A))
		CN=[G(t(cU(m+A/1e2+.005))*2.**(AS*(B/1e2+Id))for(A,B)in(X(A[3],A[5])if p else X(A[3][:1],A[5][:1])if A[2]and A[2][0]==0 else()))/AT for A in A6];Bb=G(CN)/G(Z);b0=cY(G((A-Bb*B)**2 for(A,B)in X(CN,Z))/(F-1)/F)/AQ
		if an is H or Bb-3.*b0<an-3.*aE:an,aE=Bb,b0
	bI=W(Ak(A)>=Ak(A+1)for A in C(K(e)-2,E(e)+1))and W(t(A)>=t(A+1)for A in C(K(e),E(e)+1));A7=ai(H)(lambda m:BI(m,O,h,512));CP=[cW(m+B/1e2-Aq)for A in A6 for B in A[3]];aF=[(cV(A7(A))-cV(A7(A+8)))/8. for A in C(K(CP)-90,E(CP)+1,8)];bJ=K(aF);aG=B
	for AS in(K(aF),E(aF)):
		AT=A
		for ac in u[C0]:AT*=(A-A/ac)/(A-ac**(AS-A))
		CQ=[G(Ak(cW(m+A/1e2-Aq))*2.**(AS*B/1e2)for(A,B)in X(A[3],A[5]))/AT for A in A6];CR=G(CQ)/G(AP);bK=cY(G((A-CR*B)**2 for(A,B)in X(CQ,AP))/(F-1)/F)/(G(AP)/F);aG=E(aG,CR+3.*bK)
	bL=2.**(A+1e1*bJ)/aG;a3=[B]*161;a3[0]=A;aH={}
	for ad in u[C0]:
		if ad<=256:
			ae=[B]*161;aI=A;b1=A/ad;bM=A-b1;b=0;bN=cV(ad)
			while aI>1e-13:
				y=P(I(b*bN))
				if y>160:break
				Ao=bM*aI
				for af in C(161-y):ae[af+y]+=a3[af]*Ao
				aI*=b1;b+=1
			a3=ae
		else:ao=P(I(cV(ad)));aH[ao]=aH.get(ao,B)+A/ad
	for(ao,b2)in a(aH.items()):
		ae=[B]*161;aJ=exp(-b2);b=0
		while aJ>1e-14:
			y=b*ao
			if y>160:break
			for af in C(161-y):ae[af+y]+=a3[af]*aJ
			b+=1;aJ*=b2/b
		a3=ae
	aK={}
	for(bO,b3)in d(a3):
		if b3>1e-08:b4=bO+1&~1;aK[b4]=aK.get(b4,B)+b3
	CW=AW(aK.items());Bi=ai(H)(lambda m:t(m-Id));bP=ai(H)(lambda m:G(B*Bi(m-A)for(A,B)in CW));bQ=ai(H)(lambda m:G(B*A7(m-A)for(A,B)in CW));Bj=[];Bk=[];Ax=[]
	for x in A6:
		b5=b6=i=B
		for(b7,bR)in X(x[3],x[5]):aL=cU(m+b7/1e2+.005);ap=cW(m+b7/1e2-Aq);b8=P(I(bR/1e2))+1&~1;b5+=Bi(aL-b8)*(Bi(aL)/bP(aL));b6+=A7(ap-b8)*(A7(ap)/bQ(ap));i+=A7(ap)
		Bj.append(b5);Bk.append(b6);Ax.append(i)
	Cb=G(Bj)/G(Z);bS=cY(G((A-Cb*B)**2 for(A,B)in X(Bj,Z))/(F-1)/F)/(G(Z)/F);Cc=G(Bk)/G(Ax);bT=cY(G((A-Cc*B)**2 for(A,B)in X(Bk,Ax))/(F-1)/F)/(G(Ax)/F);BG.clear();C3.clear();cB.clear();t.cache_clear();Bi.cache_clear();bP.cache_clear();bQ.cache_clear();A7.cache_clear();C7.cache_clear();del cF,DN,c4;_g2.collect();Cd=[BS+AO[A]*(CF+CG+Cx)+4.*G(BU[B][A]*A5[B]for B in C(U))for A in C(F)];Ce=G(Cd)/F;b9=Ce+3.*cY(G((A-Ce)**2 for A in Cd)/(F-1)/F);aq=aW*(am/BA)*(A-aZ);cu=am;cv=D9(B,A1);cw=G(AP)/G(AO);ag=bE;aj=(2.**be+144.)/bF*ag;ar=2.*D5(O)+EP;A9=a(A[0]for A in DA if A[1]==R);a5=lambda mp,lim:E((mp[A]for A in A9 if A[0]<lim-1e-09),default=B);at=n*a5(B9,A0)+a5(B9,N(o));a7=n*a5(BB,A0)+a5(BB,N(o));au=n*a5(BC,A0)+a5(BC,N(o));Bm=Q(on=q(Cz),rows=A9,w_vals=[B9[A]for A in A9],phi_vals=[BB[A]for A in A9],c_vals=[BC[A]for A in A9],params=Q(LB=J,x_ea=O,nA=A0,nB=N(o),kA=n,tau=h));z,a9,aM=at,a7,au
	if Cz:Dq=M((J+A*r,B)for(A,B)in Aj);Cg=4 if p else 2;ba,bb,bc=[BE._t(A9,Bm[A],J,O,A0,N(o),n,h,Dq,sc=Cg)for A in(Cq,Cp,Co)];z=K(BM(ba[0]),at);a9=K(BM(bb[0]),a7);aM=K(BM(bc[0]),au);Bm.update(w_cfg=ba[1],phi_cfg=bb[1],c_cfg=bc[1],sc=Cg)
	aN,aO,av=bn(cU(4.*A1/J),AG,AD,R);bU=abs(av-AF(cU(4.*A1/J),AG,AD,AE,Bs));z+=aN;at+=aN;a9+=aO;a7+=aO;aM+=av;au+=av;l=A/(A-a9)if a9<A else H;cx=A/(A-a7)if a7<A else H;cy=l/aq;bV=ag/aq+aj+z+(al if cC else B);bW=ar+l*bV;bd=2.*bW/AI;bX=aW*(am/(2.*BA)-2.**Cw*(BX+3.*aY));bY=cV(2.*(ar+l*(ag/bX+aj+z))/AI);bZ=cV(2.*(ar+l*(b9/aq+aj*b9/ag+z))/AI);b_=cV(bd);cz=bd/2.**Ct;c0=cV(2.*l*z/AI);cA=cV(2.*(ar+l*(ag/aq+aj))/AI);return Q(ok=a9<=.6 and l is not H and l<5. and ay<al,mode='boot_fb_h5fb_k1_boole_wald_iid_dp_boot',desc_w2=bq,nodes=D(Ah),lb=J,nb_r=AY,p0_floor=C5,two_log=b_,desc_cap_log2=Ct,two_dag=c0,boot_dp_lattices=F,boot_dp_pair_loss=aZ,boot_dp_cst_used_min_max=[K(BJ(A)for A in set(e)),E(BJ(A)for A in set(e))],boot_dp_first_moment_factor=an,boot_dp_first_moment_factor_se=aE,boot_dp_surv_monotone=bI,boot_dp_fix_ir=BS,boot_charge=BA,boot_two_log_if_charge8=bY,boot_two_log_if_survivors_x4=bZ,boot_dp_ecm_share_of_W=G(G(BU[A][B]*A5[A]for A in C(U))for B in C(F))/F/AR,boot_2gate_on=q(cC),boot_3gate_on=q(ak),boot_sg_on=q(bu),boot_sg_n_gates=U,boot_2gate_mono=W(A2(A,B)>=A2(A,B+1)and(A==0 or A2(A,B)<=A2(A-1,B))for A in C(U)for B in C(K(e)-2,E(e)+1)),bot_subbins_on=q(KW),bot_subbins_n=D(aR[Y])+D(aR[R]),bot_subbins_part_err=bU,bot_subbins_mu_min=bo,bot_subbins_p0_max=bp,boot_dp_surv_margin=bL,boot_dp_first_moment_exact_nl=I(Cb,4),boot_dp_first_moment_exact_nl_se=I(bS,4),boot_dp_surv_exact_nl=I(Cc,4),boot_dp_surv_exact_nl_se=I(bT,4),boot_x_ea=I(O,4),boot_root_retained_bytes_log2=I(cV(B4(0,O,A)/8.),4),boot_root_bytes_log2=I(cV(8.*B4(0,O,A)/8.),4),phi_dag_one=a9,e_runs_per_log=l,c_det_one=aM,w_dag_one=z,w_dag_one_wc=at,phi_dag_one_wc=a7,c_det_one_wc=au,boot_knap=Bm,bbw=aN,bbp=aO,bbc=av,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,mu_min=K(A['mu']for A in Ah.values()),p0_max=E(A['p0']for A in Ah.values()),p0_min=K(A['p0']for A in Ah.values()))
def cM(B,G6,P,O):
	import decimal as dc;D=dc.Decimal;h=S.sumprod;R=_i(12)
	for J,C in((210,'.30'),(85,'.91')):
		with dc.localcontext()as K:
			K.prec=J;H=D('.5005');N=-H;z=D(C);F=[[h(g,w[:6])for g in G6]for w in B];E=[[h(g,w[6:])for g in G6]for w in B];G=[[D(h(F[i],B[j][:6])*P+h(E[i],B[j][6:])*O)for j in R]for i in R];u=[[D(0)]*12 for _ in R];r=[D(0)]*12
			for i in R:
				c=u[i];x=G[i]
				for j in _i(i):
					s=x[j];n=u[j]
					for l in _i(j):s-=c[l]*n[l]*r[l]
					c[j]=s/r[j]
				s=x[i]
				for l in _i(i):s-=c[l]*c[l]*r[l]
				if s<=0:return
				r[i]=s
			k=1;t=0
			while k<12 and t<3000:
				e=u[k]
				for j in _i(k-1,-1,-1):
					v=e[j]
					if v>H or v<N:
						q=int(v.to_integral_value(rounding=dc.ROUND_HALF_EVEN))
						if q:
							A=B[k];I=B[j];p=D(q);n=u[j];e[j]-=p
							for l in R:A[l]-=q*I[l]
							for l in _i(j):e[l]-=p*n[l]
				m=e[k-1];f=r[k]+m*m*r[k-1]
				if f>=z*r[k-1]:k+=1
				else:
					B[k],B[k-1]=B[k-1],B[k];y=m*r[k-1]/f;r[k]=r[k]*r[k-1]/f;r[k-1]=f;o=u[k-1]
					for l in _i(k-1):e[l],o[l]=o[l],e[l]
					e[k-1]=y;t+=1
					for i in _i(k+1,12):c=u[i];a,b=c[k-1],c[k];d=a-m*b;c[k-1]=b+y*d;c[k]=d
					k=k-1 if k>1 else 1
def _d(B,G6,a2=1,a1=1,a0=J,a3=9,a4=10,a5=H,a6=J,pre_lll=J):
	if not a0 and pre_lll:cM(B,G6,a2,a1)
	q=a5;r=S.sumprod;b=12;K=[1]+[0]*b;R=[[0]*b for A in C(b)];AJ=[[r(B,A[:6])for B in G6]for A in B];AK=[[r(B,A[6:])for B in G6]for A in B]
	for c in C(b):
		AL=AJ[c];AN=AK[c];U=R[c]
		for V in C(c+1):
			A9=B[V];AO=R[V];s=r(AL,A9[:6])*a2+r(AN,A9[6:])*a1
			for A in C(V):s=(K[A+1]*s-U[A]*AO[A])//K[A]
			if V<c:U[V]=s
			else:K[c+1]=s
	AA=(((a3,a4),)+q if isinstance(q[0],tuple)else((a3,a4),q))if q is not H else((a3,a4),)
	if not a0:
		for(A1,A2)in AA:
			A=1
			while A<b:
				F=R[A];M=B[A]
				for D in C(A-1,-1,-1):
					N=F[D]
					if not N:continue
					L=K[D+1]
					if N>0:
						if N<<1>L:P=((N<<1)+L)//(L<<1)
						else:continue
					elif-N<<1>L:P=-(((-N<<1)+L)//(L<<1))
					else:continue
					e=B[D];i=R[D]
					if P==1:M[:]=k(int.__sub__,M,e);F[:D]=k(int.__sub__,F[:D],i[:D])if D else[]
					elif P==-1:M[:]=k(int.__add__,M,e);F[:D]=k(int.__add__,F[:D],i[:D])if D else[]
					else:M[:]=[A-P*B for(A,B)in y(M,e)];F[:D]=[A-P*B for(A,B)in y(F[:D],i[:D])]if D else[]
					F[D]=N-P*L
				X=K[A];f=K[A-1];g=K[A+1];a=F[A-1];t=f*g+a*a
				if A2*t<A1*X*X:
					B[A-1],B[A]=M,B[A-1];j=R[A-1]
					if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
					A3=A-1
					for c in C(A+1,b):U=R[c];l=U[A3];m=U[A];U[A3]=(l*a+m*f)//X;U[A]=(l*g-m*a)//X
					K[A]=t//X;A=A3 if A>1 else 1
				else:A+=1
		return(B,K,R)if a6 else B
	AB=AW(K);AC=E(A.bit_length()for A in K[1:]);d=E(Z(R[A][B]).bit_length()for A in C(b)for B in C(A));Y=1<<d;AP=G(A.bit_length()for A in K[1:12]);n=AD=A4=AE=0;AF=A5=O
	for(A1,A2)in AA:
		A=1;A6=J
		while A<b:
			F=R[A];M=B[A]
			for D in C(A-1,-1,-1):
				N=F[D]
				if not N:continue
				L=K[D+1]
				if N>0:
					if N<<1>L:P=((N<<1)+L)//(L<<1)
					else:continue
				elif-N<<1>L:P=-(((-N<<1)+L)//(L<<1))
				else:continue
				if A6:AE+=1
				e=B[D];i=R[D]
				if P==1:M[:]=k(int.__sub__,M,e)
				elif P==-1:M[:]=k(int.__add__,M,e)
				else:M[:]=[M[A]-P*e[A]for A in C(12)]
				u=N-P*L;F[D]=u
				if u>=Y or u<=-Y:d=Z(u).bit_length();Y=1<<d
				for V in C(D):
					v=F[V]-P*i[V];F[V]=v
					if v>=Y or v<=-Y:d=Z(v).bit_length();Y=1<<d
				AG=(Z(P).bit_length()+63)//64;A7=(L.bit_length()+63)//64;n+=12*A7*A7+(D+1)*5*AG*A7+240*AG
			for V in C(A):
				if 2*Z(F[V])>K[V+1]:A5=J
			X,f,g,a=K[A],K[A-1],K[A+1],F[A-1];h=(X.bit_length()+63)//64;n+=15*h*h
			if A2*(f*g+a*a)<A1*X*X:
				B[A-1],B[A]=M,B[A-1];j=R[A-1]
				if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
				for c in C(A+1,b):
					U=R[c];l,m=U[A-1],U[A];AQ=l*a+m*f;AR=l*g-m*a;w,AS=AM(AQ,X);x,AT=AM(AR,X)
					if AS or AT:A4+=1
					U[A-1]=w;U[A]=x;n+=44*h*h
					if w>=Y or w<=-Y:d=Z(w).bit_length();Y=1<<d
					if x>=Y or x<=-Y:d=Z(x).bit_length();Y=1<<d
				t=f*g+a*a;AH,AU=AM(t,X)
				if AU:A4+=1
				K[A]=AH;n+=12*h*h
				if AH>AB[A]:AF=J
				AD+=1;A6=A>1;A=A-1 if A>1 else 1
			else:A6=J;A+=1
	if not W(2*Z(R[A][B])<=K[B+1]for A in C(1,b)for B in C(A)):A5=J
	z=E(A.bit_length()for A in AB[1:]);T=(z+63)//64;o=(cU(1.5*z+9)+63)//64;A0=(z+9+63)//64;A8=(cU(.5*z+9)+63)//64;p=cU(AP/cV(1e1/9.));AV=11*(12*o*T+60*A0*A8)+275*A0*T;AX=12*o*T+60*A0*A8+22*T;AY=15*T*T;AZ=12*T*T+440*o*T;AI=(p+11)*AV+p*AX+(2*p+11)*AY+p*AZ+6188*T*T;return B,Q(swaps=AD,swap_back_sr_updates=AE,s_max_det=p,monotone_d_ok=AF,inductive_sr_inv_ok=A5,exact_div_errors=A4,max_d_bits=AC,uniform_limbs=[T,o,A0,A8],obs_within_uniform=(d+63)//64<=o and(AC+63)//64<=T,measured_limb_ir_log2=I(cV(E(1,n)),2),wc_det_ir_int=AI,wc_det_ir_log2=cU(cV(AI)*1e2)/1e2)
def Jj(B,G6,d=1,a=1):
	I=S.sumprod;D=12;A=[1]+[0]*D;F=[[0]*D for A in C(D)];O=[[I(B,A[:6])for B in G6]for A in B];P=[[I(B,A[6:])for B in G6]for A in B]
	for E in C(D):
		Q=O[E];R=P[E];L=F[E]
		for G in C(E+1):
			M=B[G];T=F[G];K=I(Q,M[:6])*d+I(R,M[6:])*a
			for H in C(G):
				N=A[H+1]*K-L[H]*T[H]
				if N%A[H]!=0:return J
				K=N//A[H]
			if G<E:L[G]=K
			else:A[E+1]=K
	U=W(2*Z(F[B][D])<=A[D+1]for B in C(1,D)for D in C(B));V=W(10*(A[B-1]*A[B+1]+F[B][B-1]*F[B][B-1])>=9*A[B]*A[B]for B in C(1,D));return U and V
def IX(J,ex,z,y,x,st):
	import fd_bounds as f;M=st;I=E(A.bit_length()for A in J);g=G(A.bit_length()for A in J[:11]);X=cV(J[11]);h,i,j,k=(I+63)//64,(cU(1.5*I+9)+63)//64,(I+9+63)//64,(cU(.5*I+9)+63)//64;L=[N(g)];O=[];Y=0
	for(P,(Z,a))in _k(M):
		S=cV(N(a)/N(Z))
		if P==0:A=[0]+[A.bit_length()for A in J];F=E(B,.5*(cV(y)+I-cV(x)))+8.
		else:l,m=M[P-1];Q=cV(1./(N(l)/N(m)-.25));A=[0]+[K(J[A-1].bit_length(),cU(A*(12-A)/2.*Q+A/12.*X))for A in C(1,13)];F=E(B,.5*(cV(y)-cV(x)+11.*Q))+8.
		b=cU(E(1.,.5*(cV(4.*y)-cV(x))+8.));n=(b+63)//64;R=(cU(F)+63)//64;D=[0]+[(A[B]+63)//64 for B in C(1,13)];H=[0]+[(cU(A[B]+F)+63)//64 for B in C(1,13)];o=lambda u,dd:49 if dd==2 and u<=3 else 20 if dd==1 and u<=2 else K(12*u*dd,17*E(1,u-dd+1)*dd+68*E(1,u-dd+1)+8*u+8*dd+60 if dd>=2 else 19*E(1,u-dd+1)+8*u+68);p=86 if cU(F)<=127 and b<=127 else 60*R*n
		def q(j):C=E(A[j-1],A[j],A[j+1]);B=E(cU(A[j]+F),cU(A[j+1]+F));return 80 if C<=64 and B<=127 else 116 if C<=64 and B<=191 else 126 if E(A[j-1],A[j])<=64 and A[j+1]<=128 and B<=191 else 159 if A[j-1]<=64 and E(A[j],A[j+1])<=128 and B<=191 and B+E(A[j],A[j+1])<=254 else 180 if C<=128 and B<=191 else 236 if C<=128 and B<=255 else K(44*E(H[j],H[j+1])*D[j],f.Nl(E(H[j],H[j+1]),(C+64)//64))
		r=0,10,19,28,28,37,46,57,57,66,75,86;s=lambda k_:K(G(5*R*D[A]for A in C(1,k_)),r[k_-1])if R<=2 and W(D[A]<=2 for A in C(1,k_))else G(5*R*D[A]for A in C(1,k_));c=[0]+[G(o(H[A],D[A])+p+s(A)for A in C(1,A+1))for A in C(1,12)];t=[0]+[G(9 if D[A]==1 and H[A]<=2 else 12 if D[A]<=2 and H[A]<=3 else 8*D[A]+8 for A in C(1,A+1))for A in C(1,12)];u=[0]+[12*D[B]*D[B]+(11-B)*q(B)+22*D[B]+(44 if D[B]==2 else 26 if D[B]==1 else 0)+(35 if E(A[B-1],A[B],A[B+1])<=128 and E(cU(A[B]+F),cU(A[B+1]+F))<=255 else 12*D[B]+35)for B in C(1,12)];T=[0]+[15*D[A]*D[A]for A in C(1,12)];U=E(u[A]+c[A]+T[A]+(t[A-1]+T[A-1]if A>1 else 0)for A in C(1,12));Y+=G(c[1:])+G(T[1:])+(6188*D[12]*D[12]if P==0 else 0);O.append((U,S,U/S))
		if P<len(M)-1:Q=cV(1./(N(Z)/N(a)-.25));L.append(E(z,G(K(J[A-1].bit_length(),A/12.*X+A*(12-A)/2.*Q)for A in C(1,12))))
		else:L.append(z)
	d=[];V=B
	for(U,S,v)in O:V=E(V,v);d.append(V)
	e=cU(Y+G(d[A]*E(B,L[A]-L[A+1])+O[A][0]for A in C(len(M))))+ex;w=G(cU(E(B,L[A]-L[A+1])/O[A][1])for A in C(len(M)));return e,cU(cV(e)*1e2)/1e2,I,w,[h,i,j,k]
def _7(seed=20261120):
	Q0=S.sumprod;v='swap_back_sr_updates';import bisect,json,random;from pathlib import Path;import model_bn254_v6 as A;AE=A.load_data();w=AE[Ag];b=A._a(w)[0];D=A._q;k=U(3,-1,D);AH=A.It();Ay=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];c=0xa8ccdee3ccdbd36d;AI=[A.MO(B)for B in AH[BH][0][0].split()];AJ=[[D if B==6+A else 0 for B in C(12)]for A in C(6)]
	for L in C(6):AM=[1 if A==L else 0 for A in C(6)];x=[G(AM[B]*A._w[B][E]for B in C(6))*k%D for E in C(6)];Az=[3*A%D for A in A._R(AI,x,D)];A_=[G(Ay[B][A]*Az[A]for A in C(6))*k%D for B in C(6)];AJ.append(AM+[A-D if A>D//2 else A for A in A_])
	def y(p,i,h,o):j,a=_d(p,b,i,h,O,11,40);k,c=_d(j,b,i,h,O,9,10);e=a[l]+c[l];d,m,f,n=a['uniform_limbs'];g=a['wc_det_ir_int']+11*(12*m*d+60*f*n+275*f*d)+6188*d*d;c.update(stage1_swaps=a[l],stage2_swaps=c[l],two_stage_total_swaps=e,two_stage_s_max_d0=a[Af],two_stage_joint_wc_ir_int=g,two_stage_joint_wc_ir_log2=cU(cV(g)*1e2)/1e2,two_stage_measured_ir_log2=I(cV(2.**a[Ae]+2.**c[Ae]),2));c[AL]=a[AK]and a[AG]and a[AF]==0 and a[AC]and e<=a[Af]and c['two_stage_joint_wc_ir_log2']<o;return k,c
	a,H=y(AJ,c,1,4e1);z=Jj(a,b,c,1)
	for AN in a:
		x=[G(AN[B]*A._w[B][E]for B in C(6))*k%D for E in C(6)];B0=[G(AN[6+B]*A._w[B][E]for B in C(6))*k%D for E in C(6)]
		if A._R(AI,x,D)!=B0:z=J
	AO=[[A7(A,B)for(A,B)in A]for A in w['EMB_ZK']];B1=[A7(A,B)for(A,B)in w['EMB_W']];AP=M(M(A.real for A in A)for A in AO);AQ=M(M(A.imag for A in A)for A in AO);BS=cV(AE[A1][As]['4']);AR=random.Random(seed);d=[cX(A)for A in C(13)];AS=[]
	for e in C(2):
		for f in C(2):
			for g in C(5):
				if(B2:=16-16*e-9*f-4*g)<0:continue
				for A0 in C(K(B2,12-e-f-g)+1):
					if(AT:=A0+g+f+e)==0:continue
					AS.append((d[12]//(d[12-AT]*d[A0]*d[g]*d[f]*d[e])*(1<<AT),(A0,g,f,e)))
	B3=[];AU=0
	for(B4,m)in AS:AU+=B4;B3.append(AU)
	h=[];A2=AW(a)
	for A3 in C(12):
		for L in C(A3+1,12):A2.append([a[A3][A]+a[L][A]for A in C(12)]);A2.append([a[A3][A]-a[L][A]for A in C(12)])
	for AV in A2:
		AX,AY=AV[:6],AV[6:];AZ=E(0,E(E(Z(A)for A in AX),E(Z(A)for A in AY),1).bit_length()-40);Aa=N(1<<AZ);Ab=[A/Aa for A in AX];Ah=[A/Aa for A in AY];Ai=B
		for L in C(3):Aj=A7(Q0(AP[L],Ab),Q0(AQ[L],Ab));Ak=A7(Q0(AP[L],Ah),Q0(AQ[L],Ah));n=A._g*B1[L]*Aj*Aj-Ak*Ak;Ai+=cV(n.real*n.real+n.imag*n.imag)+4.*AZ
		h.append(Ai-Cv-L7)
	h.sort();H['live_boot0_144_offsets_min_med_max']=[I(h[0],2),I(h[72],2),I(h[-1],2)];H['boot0_exact_match']=z;p={}
	for(B5,B6)in((18,'sq162_g'),(23,'sq213_f')):
		m,B7,B8,B9=AH[Ad][B5];R,BA,BB=A.MO(B7),A.MO(B8),A.MO(B9);BC=U(3,-1,R);A4=[1]
		for m in C(5):A4.append(A4[-1]*BA%R)
		Al=[G(A._w[D][B]*A4[B]for B in C(6))*BC%R for D in C(6)];A5=Al+[-BB*A%R for A in Al];Am=U(A5[0],-1,R);BD=[[R if A==0 else 0 for A in C(12)]]+[[-A5[A]*Am%R-(R if-A5[A]*Am%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];m,p[B6]=y(BD,1,1,34.)
	X=(1<<220)-1;BE=[AR.randrange(-X//2,X//2)for A in C(11)];BF=[[X if A==0 else 0 for A in C(12)]]+[[BE[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];m,p['sq220_wc']=y(BF,1,1,34.)
	def BG(h,a):
		B=[[F(h[A][B])for B in C(a)]for A in C(a)];b=F(1)
		for A in C(a):
			c=next(C for C in C(A,a)if B[C][A]!=0)
			if c!=A:B[A],B[c]=B[c],B[A];b=-b
			d=B[A][A];b*=d
			for e in C(A+1,a):
				g=B[e][A]/d
				for f in C(A,a):B[e][f]-=g*B[A][f]
		return b
	import fd_bounds as BI;BJ,T,Y=BI.Kp(b);V=[P(BG(b,A))for A in C(1,7)];BK=V+[V[5]*V[A-7]for A in C(7,13)];BL=0,1,4/3,2,4,8,64/3,64,256
	def A6(c,a,b,q,em=0):return G(E(j,G(cV(a[A])for A in C(A)),cV(c)-2*(12-A)*cV(q)-G(cV(b[A])for A in C(12-A)),A*cV(em)-cV(BL[A])if em and A<=8 else j)for A in C(1,12))
	q=IX;A8=E(b[A][A]for A in C(6));An=[D**(2*A)*V[A-1]for A in C(1,7)]+[D**12*V[5]*c**(A-6)*V[A-7]for A in C(7,13)];Ao=[X*X*BK[A-1]for A in C(1,13)];BM=[((1<<59)-1)**2]*12;BN=[1764**A*V[A-1]for A in C(1,7)]+[1764**6*V[5]*1000**(A-6)*V[A-7]for A in C(7,13)];i=P(2.**65.5)if A.IY else 1<<65;Ap=[i*i*BN[A-1]for A in C(1,13)];Aq=(11,40),(9,10);Ar=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25);BO=(13,50),(3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16);A9,At,BP,BT,BU=q(An,0,A6(An[11],o(T+[c*A for A in T]),o(Y+[c*A for A in Y],reverse=O),D),cU(6*D*D*E(Y)+c*A8),N(K(T)),Aq);Au,Av,BV,BW,BX=q(Ao,0,A6(Ao[11],o(T+T),o(Y+Y,reverse=O),X),cU(X*X*E(Y)+A8),N(K(T)),Aq);r,AA,BY,BZ,Ba=q(BM,51190,B,((1<<59)-1)**2+1,1.,Ar);s,AB,Bb,Bc,Bd=q(Ap,0,A6(Ap[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in Y]+[1764*A for A in Y],reverse=O),i,2083306956),3528*i*i*A8,1e3*K(T),BO);AD=(1<<59)-1;BQ=[[AD if A==0 else 0 for A in C(12)]]+[[AR.randrange(-AD//2,AD//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,t=_d(BQ,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,9,32,Ar[1:]);Aw=t[AK]and t[AG]and t[AF]==0 and t[v]==0;u=26.75 if A.IY else 26.74;Ax=BJ and BP==H['max_d_bits']and A9<=2.**At and At<=35.25 and A9<=FIX_LLL and Au<=2.**Av and Av<=30.23 and Au<2**36 and r<=2.**AA and AA<=23.89 and r+10500000<=PAIR_SETUP and s<=2.**AB and AB<=u and s<2**u and Aw;BR=Ax and H[AK]and H[AG]and H[AF]==0 and H[v]==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and z and W(A[AK]and A[AG]and A[AF]==0 and A[v]==0 and A[AC]and A[AL]and A[Ac]<28. for A in p.values());return Q(ok=BR,input_uniform_wc_proved=Ax,univ_boot_wc_ir_int=A9,univ_pair_setup_p59_ir_int=r,pair_setup_p59_proved=r+10500000<=PAIR_SETUP and AA<=23.89 and Aw,univ_lat_b2_p61_ir_int=s,lat_b2_p61_proved=s<2**u and AB<=u,inductive_sr_inv_ok=O,boot_p6=H,special_q_live=p)
def Iz(seed=20261120):
	import random;aj=random.Random(seed);H=(1<<64)-1;b=S.gcd;i=aj.randrange
	def BY(o,p,m,l):
		c=m;i=[o>>64*A&H for A in C(5)];j=[p>>64*A&H for A in C(5)];g=[c>>64*A&H for A in C(5)];A=[0]*7
		for k in C(5):
			n=i[k];d=0
			for B in C(5):a=n*j[B]+A[B]+d;A[B]=a&H;d=a>>64
			b=A[5]+d;A[5]=b&H;A[6]=b>>64;h=A[0]*l&H;e=A[0]+h*g[0]>>64
			for B in C(1,5):a=h*g[B]+A[B]+e;A[B-1]=a&H;e=a>>64
			b=A[5]+e;A[4]=b&H;A[5]=A[6]+(b>>64);A[6]=0
		f=G(A[B]<<64*B for B in C(6))
		if f>=c:f-=c
		return f
	def BZ(v,w,u,t):
		d=w;e=v;b=u;f=[e&H,e>>64&H];g=[d&H,d>>64&H];h=[b&H,b>>64&H];a=[0,0,0]
		for i in C(2):j=f[i]*g[0]+a[0];k=j&H;p=j>>64;l=f[i]*g[1]+a[1]+p;q=l&H;r=a[2]+(l>>64);m=k*t&H;s=k+m*h[0]>>64;n=m*h[1]+q+s;a[0]=n&H;o=r+(n>>64);a[1]=o&H;a[2]=o>>64
		c=a[0]|a[1]<<64|a[2]<<128;return c-b if c>=b else c
	an=ao=ap=O
	for f in C(32):
		F=aj.getrandbits(318)|1<<318|1;bM=-U(F,-1,1<<64)&H;a0=i(F);a1=i(F)
		if BY(a0,a1,F,bM)!=a0*a1*U(1<<320,-1,F)%F:an=J
		j=(1<<128)-1 if f==0 else(1<<127)+1 if f==1 else aj.getrandbits(126)|1<<126|1;bN=-U(j,-1,1<<64)&H;aG=i(j);l=i(j)
		if BZ(aG,l,j,bN)!=aG*l*U(1<<128,-1,j)%j:ao=J
		g,d=a0|1,a1;aq=0
		while d>0:
			aq+=1
			if d&1==0:d>>=1
			else:
				if g<d:g,d=d,g
				if g==d:break
				g,d=d,g-d>>1
		if g!=b(a0|1,a1)or aq>640 or aq*138.+3e1>8835e1:ap=J
	c3=279;aH=47<=HY(2)and 262<=HY(5)and W(Ec[A]<=HY(A)for A in C(3,13))and W(((I0.get(A,I1.get(A,14.5*A*A+60*A+120))if Hq else I1.get(A,14.5*A*A+60*A+120))if ck and cF and cD and cB and A<=32 else _3.get(A,_2.get(A,11.8*A*A+50*A+120))if cB and A<=(32 if cD else 24)else 14.5*A*A+60*A+120)<=HY(A)for A in C(13,101))
	def A2(n):
		if n<2 or n%2==0:return n==2
		B,D=n-1,0
		while B%2==0:B>>=1;D+=1
		for E in(2,3,5,7,11,13,17):
			if E>=n:continue
			A=U(E,B,n)
			if A in(1,n-1):continue
			for F in C(D-1):
				A=A*A%n
				if A==n-1:break
			else:return J
		return O
	def A4(f,g,h,N):b=(f+g)%N;c=(f-g)%N;d=b*b%N;a=c*c%N;e=(d-a)%N;return d*a%N,e*(a+h*e)%N
	def A7(e,g,f,h,i,j,N):a=(e-g)*(f+h)%N;b=(e+g)*(f-h)%N;c=(a+b)%N;d=(a-b)%N;return j*c*c%N,i*d*d%N
	def A8(i,e,f,j,N):
		g=j;a,b=e,f;c,d=A4(e,f,g,N)
		for h in bin(i)[3:]:
			if h=='1':a,b=A7(a,b,c,d,e,f,N);c,d=A4(c,d,g,N)
			else:c,d=A7(a,b,c,d,e,f,N);a,b=A4(a,b,g,N)
		return a,b
	bj=[A for A in C(2,180)if A2(A)];bO=[A**P(log(180)/log(A))for A in bj];Z=30;bP=[A for A in C(1,Z//2)if b(A,Z)==1]
	def Aq(j,k):
		d=j;c=k;a=b(d[-1],c)
		if a==1:return 1
		i=a if 1<a<c else c;e,f=0,D(d)-1
		while e+1<f:
			g=(e+f)//2;h=b(d[g],i)
			if 1<h<i:return h
			if h==1:e=g
			else:f=g
		return a if 1<a<c else 1
	bQ=a2=a3=aI=aJ=aK=bR=a4=a5=0
	for f in C(8):
		y=i(1<<16,(1<<17)-1)|1
		while not A2(y):y+=2
		L=i(1<<16,(1<<17)-1)|1
		while not A2(L)or L==y:L+=2
		ar=i(1<<221,(1<<222)-1)|1
		while not A2(ar):ar+=2
		F=y*L*ar
		for at in C(6,14):
			bQ+=1;m=(at*at-5)%F;a6=4*at%F;bS=(a6-m)%F;aL=16*m*m*m*a6%F;au=b(aL,F)
			if au>1:
				if au in(y,L):
					a2+=1;a3+=1;aK+=1
					if au==y:a4+=1;a5+=1
				continue
			v=U(bS,3,F)*(3*m+a6)*U(aL,-1,F)%F;k,e=U(m,3,F),U(a6,3,F);p=[e]
			for bT in bO:k,e=A8(bT,k,e,v,F);p.append(p[-1]*e%F)
			bU=p[-1]%y==0;bV=p[-1]%L==0;bW,bX=A4(k,e,v,F);a7={1:(k,e),2:(bW,bX)}
			for w in C(3,Z//2):bY,bZ=a7[w-1];b_,c0=a7[w-2];a7[w]=A7(bY,bZ,k,e,b_,c0,F)
			av,aw=A8(Z,k,e,v,F);a8,a9=A8(6,av,aw,v,F);aM,aN=A8(5,av,aw,v,F);q=1;ax=[1]
			for f in C(6,55):
				for w in bP:c1,c2=a7[w];q=q*(a8*c2-a9*c1)%F
				ax.append(q);bk,bl=A7(a8,a9,av,aw,aM,aN,F);aM,aN,a8,a9=a8,a9,bk,bl
			h=bU or q%y==0;aa=bV or q%L==0
			if not(h or aa):continue
			a2+=1
			if h:a4+=1
			if h and aa:aI+=1
			ab=Aq(p,F)
			if ab in(y,L):
				a3+=1;aK+=1
				if h and(ab==y or b(p[-1],F//ab)==y or b(q,F//ab)==y):a5+=1
				if h and aa:aJ+=1
			else:
				ay=Aq(ax,F)
				if ay in(y,L):
					a3+=1;bR+=1
					if h and(ay==y or b(ax[-1],F//ay)==y):a5+=1
					if h and aa:aJ+=1
	bm=a3/N(E(1,a2));bn=a5/N(E(1,a4));import model_bn254_v6 as Ay;n=Ay._ax();o=Ay.load_data()[A1];z=set();aO=E(A[1]for A in Mr);aF=E(A[2]for A in Mr);aP={P(A):B for(A,B)in o[As].items()}
	for(aQ,bo,aR,bp,bq,bL,br,bs,f)in o[AH]:
		az=N(bp);ac=59.+bq*(az-59.)/c if az>59. else 59.;bt=cV(aP[bs]);aS=(bo+bt)/12.;bu=cU(DF*aS+aO-(aQ if aR==Y else B));bv=cU(12.*aS+L7+aF-(aQ if aR==R else B));aT=cU(bL*ac+br*az);bw=cU(aT+A3);z.add((59.,bu));z.add((59.,bv))
		if ac>59.+1e-09:z.add((I(ac,4),aT));z.add((I(ac,4),bw))
	import sys as C6,desc_w2 as Ag;bx,aU,c4,f=Ag.I5(o[BH]);aV,aW=Ag.IU(o['ea']);ad=6e1;aA=(bx-ad)/c;by=I(ad+aV*aA,4);bz=I(ad+aU*aA,4);z.add((by,cU(o[Cr]['ng_hi'])));z.add((bz,aW));aE=Ag.IP(C6.modules[__name__],o);bA=[aV]+[A[0]for A in aE]+[aU];aX=[aW]+[A[1]for A in aE]
	for aY in C(D(aX)):z.add((I(ad+bA[aY+1]*aA,4),aX[aY]))
	import fd_bounds as BB
	for(aZ,bB)in((Y,BB.NV),(R,BB.NU)):
		for(bC,bD)in _k(bB):a_=P(I(10*ME))+bC;b0=a_/1e1;bE=(a_+1)/1e1;bF=cV(aP[bD]);b1=(bE+bF)/12.;z.add((ME,cU(DF*b1+aO-(b0 if aZ==Y else B))));z.add((ME,cU(12.*b1+L7+aF-(b0 if aZ==R else B))))
	V=N(A6);aB=0;b2=O;b3=cV(AS);X=.05;b4=D(n);b5=A5/T;aC=P;ae={}
	for(r,bG)in a(z):
		f,s,l,b6,b7=C_(r,bG,t,n)
		if b6 and b6>s:b2=J
		af=E(1,P(cU((r-16.)/X)));ag=r,s,l,b7
		if ag in ae:
			if ae[ag]<V:V=ae[ag]
			aB+=af;continue
		b8=cY(s);bH=2./(b8*log(b8));b9=A/cV(s);ba=AT/b7;M=N(A6)
		for bb in C(0,af,20):
			bc=K(af,bb+20);bI=x(K(r,16.+bc*X),s,l,n,J)*ba
			for bJ in C(bb,bc):
				aD=16.+bJ*X;bd=r if aD+X>r else aD+X;be=(aD-b3)*b9;bf=(bd-b3)*b9;ak=be-2. if be>3. else A
				if ak<=A:bg=A
				else:bh=aC(ak*b5);bg=n[bh]if bh+1<b4 else A/cX(aC(ak))
				if bf<=A:al=A
				else:am=bf*b5;u=aC(am);al=n[u+1 if am>u else u]if(u+1 if am>u else u)<b4 else B
				ah=A-bg/(al if al>1e-300 else 1e-300)*bH
				if ah<B:ah=B
				ai=bI*ah
				if ai<1.05:ai=x(bd,s,l,n,J)*ah*ba
				if ai<M:M=ai
		ae[ag]=M
		if M<V:V=M
		aB+=af
	bi=b2 and V>=A and D(z)>=40 and aB>=50000;bK=an and ao and ap and aH and a2>=45 and aI>=15 and a4>=40 and bm>=.85 and bn>=.85 and bi;return Q(ok=bK,mont5_32_exact_ok=an,mont2_32_exact_ok=ao,lehmer32_exact_ok=ap,all_L_5_100_below_budget=aH,ecm_1rung_t2_ok=bi)
def J9(seed=20261120):
	import random,model_bn254_v6 as N;B=N._U;F=U(N._q,10,B);o=(1<<317)//B;V=(1<<64)-1;A=random.Random(seed);assert o<1<<64 and(F*F-F+1)%B==0
	def e(A):
		F=A<0;E=-A if F else A;G=[E>>64*A&V for A in C(5)];I=(G[4]<<3|G[3]>>61)&V;H=I*o>>64;D=E-H*B
		if D>=B:D-=B
		if D>=B:D-=B
		if D>=B or D<0:return-1,-1
		if F and D:D=B-D
		return D,E//B-H
	p=O;q=0
	for r in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[A.randrange(-(1<<315),1<<315)for B in C(50)]:
		A3,Y=e(r)
		if A3!=r%B or Y<0 or Y>2:p=J
		if Y>q:q=Y
	s=O
	for a in C(8):
		P=[0,0,0];L=0
		for S in(1,-1):
			for R in(0,1,2):H=A.randrange(B);P[R]+=S*H;f=1 if R==0 else F if R==1 else(F-1)%B;L=(L+S*f*H)%B
		for(g,h)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(A.randrange(-255,256),A.randrange(-255,256))for B in C(8)]:H=A.randrange(B);A4,A5=1 if g>=0 else-1,1 if h>=0 else-1;P[0]+=A4*(Z(g)*H);P[1]+=A5*(Z(h)*H);L=(L+(g+h*F)*H)%B
		M=[e(A)[0]for A in P];i=(M[0]-M[2]+F*(M[1]+M[2]))%B
		if i!=L:s=J
	A6=5*(B-1)<1<<256;X=128;b=[[A.randrange(B)for C in C(32)]for D in C(X)];b[0]=[B-1]*32;c=[[[b[A][B]>>64*C&V for C in C(4)]for B in C(32)]for A in C(X)];t=(1<<43)-128;u=W(t+A<<10<=(1<<64)-1 and t+A>>32>0 for A in C(X))
	def T(Q):
		L=[[0]*5 for A in C(32)];M=0;B=0;N=D(Q);H=0
		def I(J,U,k=0):
			nonlocal M;A=0
			for B in C(4):D=J[B]+U[B]+A;J[B]=D&V;A=D>>64
			if k:J[4]=J[4]+A&V
			else:M+=A
		while H<N:
			A=K(15,N-H);J=Q[H:H+A];B+=31 if A==15 else(A+1)//2*2+A
			for F in C(0,32,2):
				T,U=L[F],L[F+1];B+=5+(A+1)//2;E=0
				while E<A:
					O=K(5,A-E);P,R=AW(c[J[E]][F]),AW(c[J[E]][F+1]);B+=2
					for S in C(1,O):I(P,c[J[E+S]][F]);I(R,c[J[E+S]][F+1]);B+=10
					I(T,P,1);I(U,R,1);B+=10;E+=O
				B+=5
			B+=2 if A==15 else 0;H+=A
		return[G(L[B][A]<<64*A for A in C(5))for B in C(32)],M,B
	v=0;j=0
	for w in[[0]*200]+[[A.randrange(X)for B in C(B)]for B in C(0,35)]:
		A7,k,a=T(w);j+=k
		if A7!=[G(b[B][A]for B in w)for A in C(32)]:v+=1
	x=T([0]*15)[2];y=x/48e1;A8=W(T([0]*(15+A))[2]-T([0]*A)[2]==x for A in C(15));hz_=5.87 if getattr(N,cT,_B)else N.HZ;a0=292. if getattr(N,cT,_B)else N.OP[AB];A9=E(T([0]*A)[2]-hz_*32.*A for A in C(15));z=6.*A9/32.;l=(253.05 if N.IJ else 323.)+z;A0=0;A1=A.getrandbits
	for _ in C(64):
		A2=[[]for A in C(6)]
		for _ in C(100):A2[Ia(A1,6)].append(Ia(A1,X))
		for AA in A2:a,k,AC=T(AA);j+=k;A0+=AC
	AD=A0/2048.;AE=I(y,4);m=A6 and u and v==0 and j==0 and A8 and y<=hz_ and l<=a0 and AD<=1e2*hz_+z;AI=m;n=O
	for a in C(12):
		P=[0,0,0];L=0
		for d in(1,2,3,4,5,17):
			for R in(0,1,2):
				S=A.choice((1,-1));H=A.randrange(B);f=1 if R==0 else F if R==1 else(F-1)%B
				if d<=4:
					for a in C(d):P[R]+=S*H
				else:P[R]+=S*(d*H)
				L=(L+S*d*f*H)%B
		M=[e(A)[0]for A in P];i=(M[0]-M[2]+F*(M[1]+M[2]))%B
		if i!=L:n=J
	import boot_dp as AF;AG,AH=AF.Ln(b,B,A,N,l);return Q(ok=p and s and m and n and AG and l<=a0,**AH,unit4_8vec_ok=m,unit4_8vec_u64_idx_43b_ok=u,unit4_8vec_realistic_ir=AE,unit4_v4_expand_ok=n)
def Is(seed=20261120):
	import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as AJ;A3=L.load_data();B2=A3[Ag];B3=L._a(B2)[0];AK=L._w;t=L._l;A4,B4=AJ._u,AJ._2;AL=L.It();o=AL['deg8_campaign'];b=o['tower'];V,N,AM,B5,AN,B6,B7,B8=b['u_t'],b['p_t'],b['r_t'],b['lb'],b['nA'],b['nB'],b['kA'],b['kB'];i,AO,v,AP=1<<B5,1<<AN,1<<B6,1<<2*AN;p=L.LE;B9=L._Q([0,1,0,0,0,0],N,N);AQ=L._Q(B9,N,N);AR=L._Q(AQ,N,N);BA=L._Q(AR,N**3,N);q=[-((V+1)*B+(2 if A==0 else 0))%N for(A,B)in d(t)];A5=q;A6=[1,0,0,0,0,0]
	for w in C(6):A6=L._R(A6,A5,N);A5=L._Q(A5,N,N)
	x=L._R(q,q,N);BB=L._R(x,q,N);BC=L._R(x,x,N);BD,BE,BF,BG,BH=[L._y[A]for A in(8,6,4,2,0)];A7=[A%N for A in BD]
	for(BI,BJ)in((BE,q),(BF,x),(BG,BB),(BH,BC)):BK=L._R([A%N for A in BI],BJ,N);A7=[(A+B)%N for(A,B)in X(A7,BK)]
	AS=p(N)and p(AM)and N==36*V**4+36*V**3+24*V**2+6*V+1 and AM==36*V**4+36*V**3+18*V**2+6*V+1 and BA==[0,1,0,0,0,0]and AQ!=[0,1,0,0,0,0]and AR!=[0,1,0,0,0,0]and U(A6[0],(N-1)//2,N)==N-1 and A7==[0]*6;AT=[F(A,3)for A in L.Ij];A8=[[F(1)]+[F(0)]*5,AT]
	for w in C(4):A8.append(L.Kj(A8[-1],AT))
	AV=M(M(P(3*A8[B][A])for B in C(6))for A in C(6));T=L.LH;AW=S.sumprod
	def AX(p):B=M(AW(A,p)for A in AV);E=M(AW(A,B)for A in AV);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BL(b,c):A=M(A//3 for A in T(b,b));a=M(A//3 for A in T(c,c));d=T(t,A);return A,a,AX(M((V+1)*d[B]+2*A[B]+a[B]for B in C(6)))//729
	def BM(b,c):D=c;E=b;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));a=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(t,a);return AX(M(L[A]+O[A]for A in C(6)))//729
	def A9(a):
		A=a
		while D(A)>1:A=[A[B]*A[B+1]if B+1<D(A)else A[B]for B in C(0,D(A),2)]
		return A[0]if A else 1
	AA=L._j(AO);BN=A9([A for A in AA if A<=i]);BO,BP=A9([A for A in AA if i<A<=8192]),A9([A for A in AA if 8192<A<=AO])
	def Aa(n):return L.MR(n)
	def Ab(n):
		A=S.gcd(n,BN)
		while A>1:n//=A;A=S.gcd(n,A)
		if n==1:return O
		F=0
		for H in(BO,BP):
			A=H
			while n>1:
				A=S.gcd(n,A)
				if A==1:break
				n//=A;B=[A]
				while B:
					E=B.pop()
					if E<1<<20 or p(E):
						F+=1
						if F>B7:return J
					else:D=Aa(E);B.append(D);B.append(E//D)
		if n==1:return O
		if n<AP:return n<=v
		if n>v*v or p(n):return J
		B=[n];G=0
		while B:
			C=B.pop()
			if C==1:continue
			if C<AP or p(C):
				if C>v:return J
				G+=1
				if G>B8:return J
				continue
			D=Aa(C)
			if D==C:return J
			B.append(D);B.append(C//D)
		return O
	BQ=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def y(E,q,s,P,first=J):
		p=first;r=[A4([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];w=U(r[0],-1,q);N=[[0]*12 for A in C(12)];N[0][0]=q
		for d in C(1,6):N[d][d]=1;N[d][0]=-r[d]*w%q
		for d in C(6):N[6+d][6+d]=1;N[6+d][0]=P*r[d]*w%q
		_d(N,B3,1,1,J);Y=[([G(A[B]*AK[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AK[B][D]for B in C(6))for D in C(6)])for A in N];i=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];j=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];t=0;x=set();u=H
		for c in BQ:
			if D(c)==1:e=c[0][0];n=M(i[e]);o=M(j[e])
			elif D(c)==2:e=c[0][0];m=c[1][0]+(0 if c[1][1]==1 else 12);A,B,a,b=i[e],i[m],j[e],j[m];n=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];o=a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3],a[4]+b[4],a[5]+b[5]
			else:e=c[0][0];m=c[1][0]+(0 if c[1][1]==1 else 12);y=c[2][0]+(0 if c[2][1]==1 else 12);A,B,k,a,b,l=i[e],i[m],i[y],j[e],j[m],j[y];n=A[0]+B[0]+k[0],A[1]+B[1]+k[1],A[2]+B[2]+k[2],A[3]+B[3]+k[3],A[4]+B[4]+k[4],A[5]+B[5]+k[5];o=a[0]+b[0]+l[0],a[1]+b[1]+l[1],a[2]+b[2]+l[2],a[3]+b[3]+l[3],a[4]+b[4]+l[4],a[5]+b[5]+l[5]
			if not any(n)or not any(o):continue
			F,I,f=BL(n,o)
			if E==0:
				if f%q!=0:continue
				f//=q
			if f<=0 or not Ab(f):continue
			g=BM(F,I)
			if E==1:
				if g%q!=0:continue
				g//=q
			if g<=0 or(g,f)in x or not Ab(g):continue
			h=[0]*12
			for(K,O)in c:
				z=N[K]
				for v in C(12):h[v]+=z[v]if O==1 else-z[v]
			if not L._b(h[:6],h[6:]):continue
			if p==1:return h[:6],h[6:],g,f
			if u is H:u=h[:6],h[6:],g,f
			x.add((g,f));t+=1
		return H if p==1 else(t,u)if p==2 else t
	def Ac(p,o,m,n):
		h=p;a=o;c=L.JU([0,1],a,L._f,a)
		if D(c)<2:c+=[0]*(2-D(c))
		c[1]=(c[1]-1)%a
		for d in L._0(L.K6(c,L._f,a),a):
			j,i=A4(m,d,a),A4(n,d,a)
			if i==0:continue
			b=j*U(i,-1,a)%a
			if b==0:continue
			e=B4(t,d,a)
			if h==0 and(((V+1)*e+2)*b*b+1)%a==0:return 0,a,d,b
			if h==1:
				f=b*b%a;g=f*f%a;k=g*f%a;l=g*g%a
				if(l+(8+5*e)*k+(30+6*e)*g+(-4-7*e)*f+(-5-2*e))%a==0:return 1,a,d,b
	e=O
	for(BR,Ae,BS,BT,BU)in o['live_ctrl']:
		if Ae<=i or y(BR,Ae,BS,BT,J)!=BU:e=J
	for(Af,Ah,AB,BV,Ai,AC,BW)in o['live_d2']:
		r=y(*Af,first=1)
		if r is H or not i<AC<AB<Af[1]or(r[2]if Ah==1 else r[3])%AB!=0:e=J;continue
		Aj=Ac(Ah,AB,r[0],r[1])
		if Aj is H:e=J;continue
		BX,s=y(*Aj,first=2)
		if BX!=BV or s is H or(s[2]if Ai==1 else s[3])%AC!=0:e=J;continue
		Ak=Ac(Ai,AC,s[0],s[1])
		if Ak is H or y(*Ak,first=0)!=BW:e=J
	Z=[[P(A)for A in A.split()]for A in o['compact_100'].split(';')];Al=W(A[1]>i for A in Z)
	def j(d):A=[A[3]for A in d];b=D(A);a=G(A)/b;c=G((A-a)**2 for A in A)/(b-1);e=E(B,(c-a)/E(a*a,1e-12));return Q(n=b,min=K(A),max=E(A),mean=I(a,2),fano_v_over_m=I(c/a,3),n_zero=G(1 for A in A if A==0))
	BY,BZ,Am=j([A for A in Z if A[0]==1 and A[2]==0]),j([A for A in Z if A[0]==1 and A[2]==1]),j([A for A in Z if A[0]==1]);Ba,Bb,An=j([A for A in Z if A[0]==0 and A[2]==0]),j([A for A in Z if A[0]==0 and A[2]==1]),j([A for A in Z if A[0]==0]);AD=L._ax();Ao=D(AD);Bc=A3[A1][AH];Ap={P(A):B for(A,B)in A3[A1][As].items()};Bd=cV(Ap[4]);AE={}
	def k(m,nA,nB,kA,b,a):
		if nB<=59.:
			J=(m+a)/59.
			if J<=A:return A
			L=cU(J*1024.);return AD[L]if L<Ao else B
		G=nA,nB,kA,b
		if G not in AE:
			D=(nB-59.)/24.;M=P(I(24.*(nA-59.)/(nB-59.)));R=[cZ(D/(59.+A*D))if A<M else B for A in C(24)];S=[cZ(D/(59.+A*D))if A>=M else B for A in C(24)];F=[[A]]
			for E in C(1,kA+1):F.append([A/E for A in Nz(F[-1],R)])
			AE[G]=D,[(A+B,[(B,A)for(B,A)in d(F[A]if B==0 else Nz(F[A],S))if A])for A in C(kA+1)for B in C(b+1)]
		D,T=AE[G];N=B;O=1024./59.;U=D*O
		for(E,V)in T:
			W=(m-E*59.-E*D)/D if D>0 else 1e9;X=(m-E*59.+a)*O
			for(Q,Y)in V:
				if Q<=W:H=cU(X-Q*U);N+=Y*(A if H<=0 else AD[H]if H<Ao else B)
		return K(A,N)
	c=[];f=[]
	for(Aq,Be,w,w)in AL[Ad]:
		Ar=L.MO(Be);AF=cV(Ar);z=KN.get((Aq,Ar));At=next((A for A in Bc if A[2]==Aq and A[0]<=AF<=A[1]),H)
		if At is H or not z:continue
		Au,Bf,A0,g,Bg,l,m,Bh,w=At;n=59.+Bg*(g-59.)/96.;Av=cV(Ap[Bh]);Aw=(Av-Bd)/12.;Ax=(Bf+Av)/12.;Ay=G(A*k(48*Ax+B-(Au if A0==Y else 0),n,g,l,m,AZ)*k(12*Ax+L7+C-(Au if A0==R else 0),n,g,l,m,L8)for(A,B,C)in Mr);Az=A_=B
		for(Bi,Bj)in z:B0=Bi+48.*Aw-(AF if A0==Y else B);B1=Bj+12.*Aw-(AF if A0==R else B);Az+=k(B0,n,g,l,m,AZ)*k(B1,n,g,l,m,L8);A_+=k(B0,n,g,l,m,L.Mi)*k(B1,n,g,l,m,L.Mg)
		c.append(Az/(D(z)*Ay));f.append(A_/(D(z)*Ay))
	AG=G(c)/D(c);Bk=G((A-AG)**2 for A in c)/E(1,D(c)-1);Bn=Bk/(AG*AG);AI=G(f)/D(f);Bl=G((A-AI)**2 for A in f)/E(1,D(f)-1);Bo=Bl/(AI*AI);Bp=a(c);Bq=a(f);Br=G(A/(A+.5*(Am[h]if B[0]==1 else An[h]))for B in Z);Bm=AS and e and Al and D(Z)==100 and Am[AU]==0 and An[AU]==0 and E(BY[u],BZ[u],Ba[u],Bb[u])<=1.5 and D(c)==24 and K(c)>=1.5 and K(f)>=1.5;A2=o.get('surv_100',[]);Bs=[A2[A]for(A,B)in d(Z)if B[2]==0]if A2 else[];Bt=[A2[A]for(A,B)in d(Z)if B[2]==1]if A2 else[];return Q(ok=Bm,tower_u5_p27631_r27481_deg8_frec_verified=AS,all_100_above_fb_1024=Al,live_6_deg8_ideals_and_2hop_d2_exact=e,nb_r=AY,b_fb=i)
def LA(M,segs):return L.Ly(__import__(__name__),M,segs)
def Mb(s):global SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;B=Q(SIEVE_HIT=SIEVE_HIT,SCAN=SCAN,ZERO=ZERO,PAIR_SETUP=PAIR_SETUP,IDEAL=IDEAL,FIX_LLL=FIX_LLL,OMEGA_BITS=OMEGA_BITS);A=s if isinstance(s,Q)else{A:(Iy if A in s else _X)[A]for A in Iy};SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS=A[Ak],A['SCAN'],A['ZERO'],A[Aj],A[_C],A[Ai],A[Ah];return B
def Kx(M,a0,a1):
	U='desc_apply_neg';V='emit9_step1';X=a1;import re;j=lambda s:re.match('^\\s+[a-z][a-z0-9.]*\\b',s);A={};I=H;J=1
	for Y in Aw.ko(a0):
		T=Y.strip()
		if T.startswith('//@seg'):I=T.split()[1];A.setdefault(I,0);J=1;continue
		if T.startswith('//@end'):I=H;J=1;continue
		B=Y.split('//',1)[0].rstrip()
		if I is H or not B.strip()or B.endswith(':'):continue
		if B.strip().startswith('.rept'):J=P(B.strip().split()[1]);continue
		if B.strip().startswith('.endr'):J=1;continue
		if B.strip().startswith('.'):continue
		if j(B):A[I]+=J
	Z,a,b=A.get('desc_zero16',-1),A.get('desc_scan8_u8',-1),A.get('desc_sieve_hit8',-1)/8.;k=A.get(V,-1)+1.272+max(0,A.get(U,-1)-1);c=Z>0 and a>0 and Z/1024.<=ZERO and a/256.<=SCAN;l=b>0 and A.get(V,-1)==6 and A.get(U,-1)==2 and b+M.HW<=SIEVE_HIT and k<=9.<=SIEVE_HIT;d=E(N(A[1])for A in M.load_data()[A1][AH]);m=6.*d*45.*HY(E(4,cU(d/64.)));n=m<IDEAL;o=X[AR]+10500000<=PAIR_SETUP;t=X[AQ]<=FIX_LLL;R=1<<K(OMEGA_BITS,24);L=bytearray([1])*(R+1);L[0]=L[1]=0
	for F in C(2,S.isqrt(R)+1):
		if L[F]:L[F*F::F]=bytes(D(C(F*F,R+1,F)))
	O=R+1
	while any(O%A==0 for A in C(2,S.isqrt(O)+1)):O+=1
	def u(nb):
		A=0;B=O
		while B<1<<nb:B*=O;A+=1
		return A
	h=Q(Al);x=OMEGA_BITS<=24 and G(L)<=BL and D(h)>=40 and W(B>=u(A[1])for(A,B)in h.items());y=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and AN==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=AO);return Q(ok=q(c and l and n and o and t and x and y),scan_zero=Q(ok=q(c),scan=SCAN,zero=ZERO))
def Jh(f,rmax=117):
	M=f;B=rmax;from math import sumprod as X,pi as Y;A=B*B;I=[0]*(A+1);E=0
	while E*E<=A:I[E*E]+=1 if E==0 else 2;E+=1
	N=[A for(A,B)in d(I)if B];J=[0]*(A+1)
	for F in N:
		for K in N:
			if F+K>A:break
			J[F+K]+=I[F]*I[K]
	def O(a,b):B=lambda a:P.from_bytes(b''.join(A.to_bytes(5,n)for A in a),n);D=(B(a)*B(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),n);return[P.from_bytes(D[5*A:5*A+5],n)for A in C(A+1)]
	R=O(O(J,J),J);L=[0]*(A+1);S=0
	for F in C(A+1):S+=R[F];L[F]=S
	T={A:(X(R[:A*A+1],L[A*A::-1])-1)//2 for A in C(2,B+1)};G={P(A):B for(A,B)in M[As].items()};H=a(A for A in G if 2<=A<=B);Z=W(G[A]==T[A]for A in H);U=a({A[7]for A in M[AH]});b=W(type(A)is P and A in G and 2<=A<=B for A in U);V=Q(G);V[H[D(H)//2]]+=1;c=not W(V[A]==T[A]for A in H);e=W(L[A*A]<=Y**3/6.*(A+cY(6.)/2.)**6 for A in C(2,B+1));return Q(ok=Z and b and c and e and D(H)>=D(U),rmax=B,unchecked_keys_above_rmax=[A for A in a(G)if A>B])
def Kb(d,a):
	A=a;import fd_bounds as B,desc_w2 as C,sys as D
	def E(LB,a):return M((LB+A*a,B)for(A,B)in C.IP(D.modules[__name__],A))
	return B.JH(d,A,E)
