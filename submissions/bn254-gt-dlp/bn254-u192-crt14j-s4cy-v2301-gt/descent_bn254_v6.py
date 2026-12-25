_C='IDEAL';_B=False;_A='FIX_LLL';y=zip;o=sorted;k=map;A5=1.;j=.0;Aa='phi_dag_one';Ab='w_dag_one';AD='c_det_one_wc';AQ='univ_boot_wc_ir_int';AR='univ_pair_setup_p59_ir_int';AU='n_zero';Ac='two_stage_measured_ir_log2';Ad='special_q';Ae='measured_limb_ir_log2';Af='s_max_det';Ag='t4_geom';Co='c_vals';Cp='phi_vals';Cq='w_vals';Cr='boot_dp';Ah='OMEGA_BITS';Ai=_A;Aj='PAIR_SETUP';Ak='SIEVE_HIT';A2='phi_dag_one_wc';A4='w_dag_one_wc';AB='c_tail_z6';AC='obs_within_uniform';AF='exact_div_errors';AG='inductive_sr_inv_ok';AK='monotone_d_ok';AL='two_stage_ok';C0='primes16';AM=divmod;n='little';u='fano_v_over_m';l='swaps';BH='boot';A6='inf';A7=complex;A1='descent';As='cells';m='B';h='mean';AV='rec';AH='plan59';AW=list;q=bool;d=enumerate;a=o;Z=abs;Y='f';X=y;U=pow;W=all;R='g';O=True;P=int;Q=dict;M=tuple;N=float;J=_B;K=min;H=None;I=round;G=sum;E=max;D=len;B=j;A=A5;C=range;import functools as AX,math as S,stor_bound as Aw;V=AX.lru_cache(H);from math import exp,factorial,floor,ceil,log,log1p,log2,sqrt;from fractions import Fraction as F;import c6_adaptive as L;BE=L.LR;BF=L.MH;BI=L.Oh
def Ia(getrandbits,n):
	B=getrandbits;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
Ax=log(2.);AI=2e4;T=A/1024.;Cs=16;Og=286.;AS=12;NL=30,210,2310,30030,510510;Ay=.05;AT=.6;Az=110;A_=2.**29;A8=32;b=2;D1=.9;D2=2.;C4=1e1;AY=A;BJ=.5;C5=.001;Ct=112.;Cu=44;Cv=6.*log2(0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47);L7=6.*log2(0x44e992b44a6909f1);Mr=[(1/6,-.1,-2.1),(1/6,9.5,1.2),(1/6,15.85,3.75),(1/6,22.2,6.35),(1/6,29.,9.),(1/6,50.5,18.5)];MJ=[(-95.,-55.),(-1e1,-55.),(B,-55.),(8.,-55.),(14.,-55.),(2e1,-55.)];BA=4.;BOOT_2GATE_ON=O;BOOT_3GATE_ON=O;JC=24;Jo=11e2;KF=60;Jy=64e1;BOOT_SG_ON=J;JD=(12,1278.),(19,1215.),(23,1138.),(40,968.),(46,862.),(62,621.),(73,486.),(76,349.);Id=.0;BOOT_1CAND_CAP_ON=O;M3=156e7;Ed=1;BOT_SUBBINS_ON=O;_1=A;Cw=3e1;EN=2.**27;EO=2.**26;EP=2.**70;Cx=8.;EQ=64.;DF=48;AZ=-.995;L8=-.946;A3=96.;C6=.6869;c=96;t=.999;Cy=24.;BOUND_CELL_Q2_ON=O;DESC_B1_6D6D_ON=O;G_HI_ONE_ON=O;BG=2.*log(59./8.);SIEVE_HIT=64.;SCAN=2.;ZERO=.25;PAIR_SETUP=2.**26.2;BK=2.**33;Of=2.**20;TDIV=2.**20;IDEAL=2.**26;OA=2.**23;p=r=s=AN=v=w=O;BL=82025.;FIX_LLL=2.**40;OMEGA_BITS=E(1,A8//2);Al={};e,f,g,z,i,A0,AO=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;Iy=Q(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=AO);_X=Q(SIEVE_HIT=4e1,SCAN=43/256,ZERO=34/1024,PAIR_SETUP=2595e4,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20)
if p:SIEVE_HIT=_X[Ak]
if r:SCAN=_X['SCAN'];ZERO=_X['ZERO']
if AN:PAIR_SETUP=_X[Aj]
if s:IDEAL=_X[_C]
if v:FIX_LLL=_X[Ai]
if w:OMEGA_BITS=_X[Ah]
ER=4;ES=328,380;Cz=O;BOOT_KNAP_S4_ON=O;ME=54.4;NE=72
def DA(l):B=l*Ax;return l-log2(B)+log2(A+A/B+2./(B*B))
Ec=.0,.0,48.,107.,173.,262.,434.,563.,714.,1032.,126e1,152e1,1765.;W5_MONT_CIOS_ON=O;W10_S4_ECM_ON=O;W11_S4_ECM_ON=O;W14_S4_ECM_ON=O;W15_S4_ECM_ON=O;W16_ECM_S2_ON=O;W17_ECM_JOINT_ON=O;W18_S4_ECM_ON=O;W18_MUL_TAB={18:405e1,19:468e1,20:505e1,21:565e1,22:588e1,23:655e1};W14_SQR_TAB={13:2413.,14:269e1,15:3065.,16:3345.,17:3776.,18:3839.,19:434e1,20:4687.,21:5174.,22:5524.,23:6025.,24:6163.,25:6689.,26:7209.,27:7813.,28:8189.,29:8875.,30:9044.,31:9777.,32:10327.};W15_MUL_TAB={13:245e1,14:275e1,15:323e1,16:334e1,17:389e1,18:447e1,19:486e1,20:516e1,21:583e1,22:615e1,23:659e1,24:678e1,25:756e1,26:806e1,27:875e1,28:903e1,29:993e1,30:1035e1,31:1093e1,32:1138e1};W15_SQR_TAB={13:219e1,14:246e1,15:284e1,16:292e1,17:334e1,18:349e1,19:396e1,20:434e1,21:482e1,22:498e1,23:55e2,24:569e1,25:631e1,26:677e1,27:738e1,28:758e1,29:821e1,30:848e1,31:92e2,32:972e1}
def sqr_L(L):
	_e=W14_S4_ECM_ON and W11_S4_ECM_ON and W10_S4_ECM_ON and W5_MONT_CIOS_ON
	return K(mul_L(L),W15_SQR_TAB[L])if W15_S4_ECM_ON and _e and L in W15_SQR_TAB else K(mul_L(L),W14_SQR_TAB[L])if _e and L in W14_SQR_TAB else mul_L(L)
_3={13:2462.,14:276e1,15:3075.,16:3406.,17:381e1,18:424e1,19:4694.,20:52e2,21:5741.,22:608e1,23:645e1,24:6823.};_2={25:742e1,26:798e1,27:86e2,28:938e1,29:998e1,30:1062e1,31:1139e1,32:1212e1}
def mul_L(L):
	if W18_S4_ECM_ON and W15_S4_ECM_ON and W14_S4_ECM_ON and W11_S4_ECM_ON and W10_S4_ECM_ON and W5_MONT_CIOS_ON and L in W18_MUL_TAB:return W18_MUL_TAB[L]
	if W15_S4_ECM_ON and W14_S4_ECM_ON and W11_S4_ECM_ON and W10_S4_ECM_ON and W5_MONT_CIOS_ON and L in W15_MUL_TAB:return W15_MUL_TAB[L]
	if W10_S4_ECM_ON and 13<=L<=(32 if W11_S4_ECM_ON else 24):return _3.get(L,_2.get(L,K(14.5*L*L+6e1*L+12e1,11.8*L*L+5e1*L+12e1)))
	return Ec[L]if L<=12 else 14.5*L*L+6e1*L+12e1
def Bv(nbits):A=E(b,ceil(nbits/64.));return mul_L(A),A
def _0(nbits):A=nbits;B=E(b,ceil(A/64.));C=2.*A*(23.*B+23.)+4.*B+1e1;return K(C,ceil(2.*A/48.)*(64.*B+56e1)+16e2)if W10_S4_ECM_ON else C
DB=_0
def B1(x):return 1.26*x/log(x)if x>=17 else 7.
def B3(x):return B1(x)+2.*sqrt(x)
@V
def LJ(b1,b2,wheel):
	A=wheel;E=ceil(1.5*b1)*11;B=A
	for C in(2,3,5,7,11,13,17):
		if A%C==0:B=B//C*(C-1)
	F=B//2;D=ceil(b2/A)+1;G=6*(A//2+D)+3*F*D if b2>b1 else 0;return 1.1*(E+G),E,G,F,D
def Nz(a,b):
	I,J=D(a),D(b);K=[B]*(I+J-1);E=0
	while E<I and a[E]==B:E+=1
	if E==I:return K
	L=I-1
	while L>E and a[L]==B:L-=1
	F=0
	while F<J and b[F]==B:F+=1
	if F==J:return K
	M=J-1
	while M>F and b[M]==B:M-=1
	N=a[E:L+1];O=b[F:M+1];A,H=D(N),D(O)
	if A>H:N,O=O,N;A,H=H,A
	R=N[::-1];T=S.sumprod;U=E+F
	if H-A+1>=2*A:
		for G in C(A-1):K[U+G]=T(R[A-1-G:A],O[:G+1])
		K[U+A-1:U+H]=k(T,y(*(O[w:H-A+1+w]for w in C(A))),At.repeat(R))
		for G in C(H,A+H-1):P=G-H+1;K[U+G]=T(R[:A-P],O[G-A+1:G-P+1])
	else:
		for G in C(A+H-1):P=0 if G<H else G-H+1;Q=G if G<A-1 else A-1;K[U+G]=T(R[A-1-Q:A-P],O[G-Q:G-P+1])
	return K
B4=M(a({P(I(2.**(A/2.)))for A in C(12,74)}));AE={};Ks={};KN={};Mj={}
@V
def B5(b1,b2,steps=256):
	B=steps;A,G=log2(b1),log2(b2)
	if G<=A:return A,(),()
	D=(G-A)/B;H=M((A+D*B,A+D*(B+1),log((A+D*(B+1))/(A+D*B)))for B in C(B));E=[j]*(B+1)
	for F in C(B-1,-1,-1):E[F]=E[F+1]+H[F][2]
	return A,H,M(E)
An={}
def B6(b1,b2,steps):
	C=steps;D=b1,b2,C;A=An.get(D)
	if A is H:
		E,B,F=B5(b1,b2,C)
		if B:A=E,M(A for(A,B,B)in B),M(B for(A,B,A)in B),M(B for(A,A,B)in B),F
		else:A=E,(),(),(),F
		An[D]=A
	return A
def x(fbits,b1,b2,rt,hi=J,steps=256):
	Q0=At.repeat
	N=rt;e=fbits;f=hi;g=I(e,6),b1,b2,f;P=AE.get(g)
	if P is not H:return P
	G=e-log2(AS);J,L,M,a,b=B6(b1,b2,steps);Q=D(N);R=G/J;h=S.sumprod
	if f:
		U=floor
		if R<=A:E=A
		else:V=U(R/T);E=N[V]if V+1<Q else A/factorial(U(R))
		if M:
			W=A/(J*T);X=D(M);O=G-J
			if M[0]>=O:E+=b[0]
			else:
				F=X if M[-1]<O else Ao(O,M);c=J*T*(Q-1)
				if G-M[0]<c:E+=h(k(N.__getitem__,k(U,k(AJ.mul,k(AJ.sub,Q0(G),M[:F]),Q0(W)))),a[:F])
				else:
					for Y in C(F):Z=G-M[Y];i=U(Z*W);E+=(N[i]if i<Q else A/factorial(U(Z/J)))*a[Y]
				if F<X:E+=b[F]
	else:
		d=ceil
		if R<=A:E=A
		else:V=d(R/T);E=N[V]if V+1<Q else B
		if L:
			W=A/(J*T);c=J*T*(Q-1);X=D(L);O=G-J
			if L[0]>=O:E+=b[0]
			else:
				F=X if L[-1]<O else Ao(O,L)
				if G-L[0]<=c:E+=h(k(N.__getitem__,k(d,k(AJ.mul,k(AJ.sub,Q0(G),L[:F]),Q0(W)))),a[:F])
				else:
					for Y in C(F):
						Z=G-L[Y]
						if Z<=c:E+=N[d(Z*W)]*a[Y]
				if F<X:E+=b[F]
	P=K(E,A-1e-15);AE[g]=P;return P
import bisect as B7,operator as AJ,itertools as At
def Ao(PF,arr):return B7.bisect_left(arr,PF)
def B8(fbits,b1,rt):I=fbits-log2(AS);C=I/log2(b1);G=D(rt);F=E(C-2.,A);J=A if F<=A else rt[floor(F/T)]if floor(F/T)+1<G else A/factorial(floor(F));K=A if C<=A else rt[ceil(C/T)]if ceil(C/T)<G else B;H=sqrt(b1);return E(B,A-J/E(K,1e-300)*2./(H*log(H)))
def MV(nbits):A=nbits;B=E(1,ceil(A/64.));return 2.*A*(48.*B+41.)+1e1*B+1e1
Ap={}
@V
def B9(nbits,b_min=A8,l_min=b):
	a=l_min;T=P(ceil(nbits))-1;I=E(1,P(b_min)-1);b=I,a;J=Ap.get(b)
	if J is H or D(J)<=T:
		G=E(T,1400)
		def f(b):A=E(a,b+63>>6);return mul_L(A),_0(b),MV(b),2*b+20+63>>6,A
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
@V
def BB(F,A):
	C,D,G,K=A9;B=E(C(F)/N(F),C(A)/N(A));H=D(G,F);I=D(G,A+1)
	if H<I:
		J=E(K[H:I])
		if J>B:B=J
	return B
def _ef():a=bool(W14_S4_ECM_ON and W11_S4_ECM_ON and W10_S4_ECM_ON and W5_MONT_CIOS_ON);b=bool(W15_S4_ECM_ON and a);c=bool(W16_ECM_S2_ON and b);return a,b,c,bool(W17_ECM_JOINT_ON and c)
def _sn(m):a=1<<E(3,(m-1).bit_length());b=3<<E(2,((m+2)//3-1).bit_length());return K(a,b)if b>=m else a
@V
def Aq(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;B=mul_tree
	if not A9:import model_bn254_v6 as D,bisect as H;F=o((A,D.Jb(A)/N(A))for B in C(2,54)for A in((1<<B)+1,(3<<B-1)+1));A9.extend((D.Jb,H.bisect_left,[A for(A,B)in F],[A for(B,A)in F]))
	O,P,Q,R=A9;I=N((d+1)*(d+1))*(B+8.*A+12.);G=2*(d+1)*ceil((2*nb+20)/64.);J=2*(d+1)*ceil((2*A8+20)/64.);assert 1<<E(2,ceil(log2(G)))<1<<54 and d+2<=1<<20;L=BB(J,G);M=2*(d+1)*s_sum_max*(L+2e1)+(2*d+1)*(2.*B+2e1*A);S=K(I,M)
	e6,e7=_ef()[2:4]
	if e6:
		T=_sn(2*d+2)
		if T<=1<<20:U=ceil(nb/64.);V=ceil((2*nb+ceil(log2(d+2))+3)/59.5);ntt=(3.*(2.85*log2(T)+6.5)+3.95)if e7 else(3.*(3.1*log2(T)+5.)+4.5);S=K(S,2.*(d+1)*V*(27.*U+1e1)+V*T*ntt+(2.*d+1.)*((9.5*U+1e2)*V+B))
	return S
@V
def AP(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;C=s_sum_max;D=mul_tree
	if d<=1:return B
	E=d//2;return AP(E,nb,D,C,A)+AP(d-E,nb,D,C,A)+Aq(d-E,nb,D,C,A)
Ar={}
def BC(A,d):
	I=A,d;C=Ar.get(I)
	if C is not H:return C
	J=[]
	for D in NL:
		if D>A:break
		L,L,L,F,B=LJ(A,d,D);O=ceil(log2(E(2,F)));G=K(F,B);P=ceil(E(F,B)/N(G));Q=1+ceil(B/N(G));R=ceil(log2(E(2,B)));J.append((D,D//2+B,F,B,O,G,P,Q,R))
	C=M(J);Ar[I]=C;return C
Ap14={}
def B9_w14(nbits,b_min=A8,l_min=b):
	a=l_min;T=P(ceil(nbits))-1;I=E(1,P(b_min)-1);ky=I,a,_ef()[0],bool(W15_S4_ECM_ON),bool(W18_S4_ECM_ON);J=Ap14.get(ky)
	if J is H or D(J)<=T:
		G=E(T,1400)
		def f(b):A=E(a,b+63>>6);return mul_L(A),sqr_L(A),_0(b),MV(b),2*b+20+63>>6,A
		U=[f(A)for A in C(G+2)];M=[B]*(G+1);S_=[B]*(G+1);N=[B]*(G+1);O=[B]*(G+1);Q=[0]*(G+1);R=[0]*(G+1)
		for A in C(G+1):
			if A<I:M[A],S_[A],N[A],O[A],Q[A],R[A]=U[E(1,A+1)];continue
			c=A+1;V,Vs,W,X,Y,Z=U[c];d=A-I
			if d>=I:
				e=[I]
				for g in C(1,(c>>5)+2):
					Sv=g<<5
					for K in(Sv-11,Sv-10,Sv-1,Sv):
						if I<K<=d:e.append(K)
				for K in e:
					h,hs,i,j,kk,l=U[K+1];L=A-K
					if h+M[L]>V:V=h+M[L]
					if hs+S_[L]>Vs:Vs=hs+S_[L]
					if i+N[L]>W:W=i+N[L]
					if j+O[L]>X:X=j+O[L]
					if kk+Q[L]>Y:Y=kk+Q[L]
					if l+R[L]>Z:Z=l+R[L]
			M[A],S_[A],N[A],O[A],Q[A],R[A]=V,Vs,W,X,Y,Z
		J=[(M[A],S_[A],N[A],O[A],Q[A],R[A])for A in C(G+1)];Ap14[ky]=J
	return J[E(0,T)]
Ap17={}
def B9_w17(nbits,b_min=A8,l_min=b):
	a=l_min;T=P(ceil(nbits))-1;I=E(1,P(b_min)-1);k=I,a,_ef()[0],bool(W15_S4_ECM_ON),bool(W18_S4_ECM_ON);J=Ap17.get(k)
	if J is H or D(J)<=T:
		G=E(T,2048);U=[(4*m+4*s+53/7*e,40/11*m+4*s+81/11*e,46/13*m+4*s+95/13*e,1.15*(6*m+6*e),1.15*(m+e))for c in C(G+1)for l in(E(a,(c+64)>>6),)for m,s,e in((mul_L(l),sqr_L(l),9.5*l+35.),)];q=[list(x)for x in U]
		_s=[I]+[c for c in C(I+1,G+1)if U[c]!=U[c-1]]
		for p in C(2*I,G+1):
			r=q[p]
			for c in _s:
				if c>p-I:break
				u,w=U[c],q[p-c]
				for j in C(5):
					if u[j]+w[j]>r[j]:r[j]=u[j]+w[j]
		J=[M(r)for r in q];Ap17[k]=J
	return J[E(0,T)]
Ap18={}
def B9_w18(nbits,b_min=A8,l_min=b):
	a=l_min;T=P(ceil(nbits))-1;I=E(1,P(b_min)-1);k=I,a,_ef()[0],bool(W15_S4_ECM_ON),bool(W18_S4_ECM_ON);J=Ap18.get(k)
	if J is H or D(J)<=T:
		G=E(T,2048);U=[(4*m+4*s+25/7*ea+24/7*es,40/11*m+4*s+37/11*ea+36/11*es,46/13*m+4*s+43/13*ea+42/13*es,1.15*(6*m+4*ea+3*es),1.15*(m+es))for c in C(G+1)for l in(E(a,(c+64)>>6),)for m,s,ea,es in((mul_L(l),sqr_L(l),8.*l+38.,6.6*l+26.),)];q=[list(x)for x in U]
		_s=[I]+[c for c in C(I+1,G+1)if U[c]!=U[c-1]]
		for p in C(2*I,G+1):
			r=q[p]
			for c in _s:
				if c>p-I:break
				u,w=U[c],q[p-c]
				for j in C(5):
					if u[j]+w[j]>r[j]:r[j]=u[j]+w[j]
		J=[M(r)for r in q];Ap18[k]=J
	return J[E(0,T)]
Au={}
@V
def BD(A,d,G,D,V,n,h,W,F,X,Tj=H,Uj=H):
	e4,_,e6,e7=_ef();E=N(A6);K_=0;T=Tj if Tj is not H else 1.15*(6.*D+6.*X);U=Uj if Uj is not H else 1.15*((1. if e4 else 3.)*D+X);Y=4.6*D;L=e6,e7,A,d,G,D,h,W;B=Au.get(L);I=2.*F*V;Z=V+F*V
	if B is H:a=D+4.*W;B=M((E,F,H,I,J,B,K,L,1.15*(C+2.*M+B*(2.25*C+1.25*M+A*a))if e6 else 1.15*(C+B*(3.*C+4.*M+A*a)))for(E,F,H,I,J,A,B,K,L)in BC(A,d)for C in(AP(A,G,D,h,W),)for M in(Aq(A,G,D,h,W),));Au[L]=B
	for(b,c,J,C,O,i,e,f,g)in B:
		P=c*T+O*I
		if P>=E:continue
		Q=(P+3.*(J+C)*D+V+J*C*U+((C+15)//16)*V+K(16,C)*(J*U+V))if e6 else(P+3.*(J+C)*D+V+J*C*U+C*V)if e4 else(P+J*C*U+C*V);R=P+O*I+(J+C)*Y+e*n+g+(C+3.*F*J)*D+Z+f*I;S=R if R<Q else Q
		if S<E:E=S;K_=b
	return E,K_
Av={};AA={};Ee={A:(ceil(1.5*A)*1.1,B3(A))for A in B4}
def C_(fbits,nbits,success,rt):
	e4,e5,e6,e7=_ef();F=I(N(fbits),6),P(ceil(nbits)),N(success),OMEGA_BITS;Z=Ks.get(F)
	if Z is not H:return Z
	G=I(F[0]+Ay,4);K_=F[1];k=32*ceil((2*K_+20)/64.)-10
	if e4:a,asq,c,l,m,d=B9_w14(K_,A8,b)
	else:a,c,l,m,d=B9(K_,A8,b);asq=a
	n=E(b,ceil(K_/64.));o=mul_L(n);L=K_//OMEGA_BITS;Al[F]=L;p=(2.*Az*(K_+L)+8./3.*L*K_)*o;M=2*L*A_+p;e=12.*d+12.*L;f=log1p(-F[2]);S=H;C=N(A6);V=id(rt);q=(4.*a+4.*asq+8.*e)if e4 else(11.*a+1e1*e)
	if e7:q7,q11,q13,Tj,Uj=B9_w18(K_,A8,b)if W18_S4_ECM_ON else B9_w17(K_,A8,b)
	else:q7=4.*a+4.*asq+(53./7.)*e;q11=(40./11.)*a+4.*asq+(81./11.)*e;q13=(46./13.)*a+4.*asq+(95./13.)*e;Tj=Uj=H
	for A in B4:
		if e7:r=ceil(1.442812*A+1.44429*A**.5+4.3281*A**(1./3.))+1;O=K(r*q7+16.*c+48e1*a+2.*c,r*q11+16.*c+72e2*a+2.*c,r*q13+16.*c+288e2*a+2.*c)
		elif e6:r=ceil(1.5*A);O=K(r*q7+16.*c+48e1*a+2.*c,r*q11+16.*c+72e2*a+2.*c,r*q13+16.*c+288e2*a+2.*c)
		elif e5:r=ceil(1.5*A);O=(r*q11+16.*c+72e2*a+2.*c)if A>=65536 else(r*q+16.*c+48e1*a+2.*c)
		else:r,s=Ee[A];O=(r*q+s*c+45e1*a+2.*c)if e4 else(r*q+s*c)
		if O+M>=C:break
		g=G,A,V;Q=Av.get(g)
		if Q is H:Q=Av[g]=B8(G,A,rt)
		if Q<=B:continue
		h=G,A,A*3000,V;W=AA.get(h)
		if W is H:W=AA[h]=x(G,A,A*3000,rt,J)
		i=W*Q*AT
		if i<=1e-12 or ceil(f/log1p(-i))*O+M>=C:continue
		for T in(1,3000,1000,500,300,200,100,50,30,10):
			R=A*T;j=G,A,R,V;X=AA.get(j)
			if X is H:X=AA[j]=x(G,A,R,rt,J)
			U=X*Q*AT
			if U<=1e-12:
				if T==1:continue
				break
			Y=ceil(f/log1p(-U))
			if Y*O+M>=C:
				if T==1:continue
				break
			if T==1:
				D=Y*O+M
				if D<C:C=D;S=D,A,R,0,U
			elif A>=NL[0]:
				t,u=BD(A,R,k,a,c,l,m,d,L,e,Tj,Uj);D=Y*(O+t)+M
				if D<C:C=D;S=D,A,R,u,U
	Ks[F]=S;return S
def D0(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=H,tau2=H,b_mid1=H,tau15=H):import fd_bounds as A;return A.boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid,tau2,b_mid1,tau15)
def BM(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
def LY(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B):
	Q0=AX.lru_cache;Q1=S.sumprod;Q2=At.repeat
	Bq='rec_svp';import desc_w2 as f,sys as Br;Dz='ecm';AD=_b3;B4=pbits_fn;Ae=rho_fn;g=desc_data;J=6e1;Cl=f.CT_CUT_W8 if f.W8_S4_DAG_ON else f.M4;AE=P(I(10*Cl));Bs=P(I(10*J));Cm=6;Cn={P(A):B for(A,B)in g[As].items()};Af=g['omitted_law'];Cy=g['base_prim_c6'];D_=g[AH];D0=M(g[BH]);D3=M(g['ea']);L=getattr(Ae,'__globals__',{}).get('rho_tab_1024',lambda:[Ae(A*T)for A in C(32770)])()
	def Bt(u):
		if u<=A:return A
		C=ceil(u/T);return L[C]if C<D(L)else B
	def Bu(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(L):return A/factorial(floor(u))
		return L[B]
	def E0(rem,base):C=ceil(rem/(base*T));return A if C<=0 else L[C]if C<D(L)else B
	def Bw(u,t):A=Ae(u);return Ae(u-t)/A if A>B else B
	def B5(fbits,nbits,success=.999):return C_(fbits,nbits,success,L)[0]
	def B6(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return B5(A,nbits,success)if A>lo_bits+1e-09 else B
	@V
	def D4(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=B4(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,I=H,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is H or L<B:B,I=L,J
		return B+DB(D)+12.*Bv(D)[0],I
	def Bx(fbits,nbits,Ns):B=E(Ns,A);C,D=D4(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def D5(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V
	def Ag(n,base,iA,mesh,kmax=Cs):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in Nz(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else Nz(E[H],N[1])
		return I,D
	_byc={}
	@V
	def By(m,base,n,iA,mesh,alpha,kmax=Cs):
		V=kmax;J=base;f,W=Ag(n,J,iA,mesh,V);a=[[B,B]for A in C(V+1)];N=D(L);g,h,i,j,b=Q1,L.__getitem__,AJ.sub,AJ.mul,Q2
		for((O,Q),R)in f.items():
			Y=O+Q;c=K(D(R)-1,P(floor((m-Y*W-Y*J)/W)))if W>0 else D(R)-1
			if c<0:continue
			F=(m-Y*J+alpha)/(J*T);I=W/(J*T);X=B;U=c+1
			if I>B:
				E=K(U,0 if F<=B else ceil(F/I))
				while E>0 and F-(E-1)*I<=B:E-=1
				while E<U and F-E*I>B:E+=1
				if E<U:X+=G(R[E:U])
				if E>0:
					H=0 if F<=N-1 else K(E,floor((F-(N-1))/I))
					while H>0 and ceil(F-(H-1)*I)<N:H-=1
					while H<E and ceil(F-H*I)>=N:H+=1
					if H<E:
						ck=(F,I);u_=_byc.get(ck)
						if u_ is None or H<u_[0]or E>u_[1]:
							if D(_byc)>128:_byc.clear()
							u_=(H,E,list(k(h,k(ceil,k(i,b(F),k(j,C(H,E),b(I)))))));_byc[ck]=u_
						X+=g(u_[2][H-u_[0]:E-u_[0]],R[H:E])
			else:Z=ceil(F);X=(A if Z<=0 else L[Z]if Z<N else B)*G(R[:U])
			a[O][Q]=X
		d=[[B,B]for A in C(V+1)]
		for Q in C(2):
			e=B
			for O in C(V+1):e+=a[O][Q];d[O][Q]=e
		return M(M(A)for A in d)
	def D6(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return Bt((m+C)/A)
		D=By(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	_b7c={}
	@V
	def B7(m,base,n,iA,kA,kB,mesh,alpha):
		W=alpha;M=base;m=floor(m)
		if n<=M:return Bu((m+W)/M)
		c,R=Ag(n,M,iA,mesh,kA);N=B;O=D(L);X=A/(M*T);I=R*X;d,e,f,g,Y=Q1,L.__getitem__,AJ.sub,AJ.mul,Q2
		for((Z,a),J)in c.items():
			if Z>kA or a and not kB:continue
			b=Z+a;U=m-b*M
			if U<0:continue
			h=K(D(J)-1,P(U/R))if R>0 else D(J)-1;E=(U-b*R+W)*X;Q=h+1
			if I>B:
				F=K(Q,0 if E<=1024. else ceil((E-1024.)/I))
				while F>0 and E-(F-1)*I<=1024.:F-=1
				while F<Q and E-F*I>1024.:F+=1
				if F<Q:N+=G(J[F:Q])
				if F>0:
					H=0 if E<O-1 else K(F,floor((E-(O-1))/I))
					while H>0 and P(E-(H-1)*I)+1<O:H-=1
					while H<F and P(E-H*I)+1>=O:H+=1
					if H>0:
						for V in C(H):
							if J[V]:N+=J[V]*(A/factorial(P((E-V*I)*T)))
					if H<F:
						ck=(E,I);u_=_b7c.get(ck)
						if u_ is None or H<u_[0]or F>u_[1]:
							if D(_b7c)>128:_b7c.clear()
							u_=(H,F,list(k(e,k(P,k(f,Y(E),k(g,C(H,F),Y(I)))))));_b7c[ck]=u_
						N+=d(u_[2][H-u_[0]:F-u_[0]],J[H:F])
			else:N+=G(J[:Q])*(A if E<=1024. else L[P(E)]if P(E)+1<O else A/factorial(P(E*T)))
		return K(N,A)
	def D7(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(floor(m),base,T,512))
	D8=E(B,Af[Y][3]+Af[R][3]-A);B8=D8*Cy
	def Bz(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(floor((slack-A-m/128.)*ER));F,H,I,K=Af[side];C=lambda xg:B7(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-ES[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(D6(m,jb,n,iA,kA,kB,c,B)*F)
	def E1(nf,ng,n,iA,kA,kB,slack):C=slack;D=Bz(Y,ceil(nf),n,iA,kA,kB,AZ,C);F=Bz(R,ceil(ng),n,iA,kA,kB,L8,C);return E(B,A-D-F)*B8
	@V
	def AF(u4,u_main,bskip=B,a0=300,a1=Bs):
		G=bskip;L=u4/4.;H=B
		for D in C(a0,a1):
			I=D/1e1;E=I+.1;M=2.**(log2_rels-E)*Cm*Bw(u_main,E/J);F=A if G_HI_ONE_ON and D>=AE else exp(-M*(A-(peel_h if D>=AE else .4)))
			if G>B and D>=AE:F=K(A,F+G)
			H+=Bw(L,E/J)*log(E/I)*F
		return H
	B_,AG=nf_main/J,ng_main/J
	def D9(nf,ng):return(AF(ceil(4.*nf/J),B_,B)if nf else B)+(AF(ceil(4.*ng/J),AG,AD)if ng else B)
	C1,Ah,DA,E2,E3,B9,BB,BC,DC,E4,E5,E6,E7,E8,E9,EA,EB,EC,ED,DD,DE,DF=f.M8(Br.modules[__name__],g,L,Bt,Bu,B5,B6,Bx,Ag,B7,D7,AF,Cn,Af,B8,B_,AG,AD);Ag.cache_clear();By.cache_clear();B7.cache_clear();_byc.clear();_b7c.clear();o,BD,n,EE=f.boot_cfg_eff(D0);AK,h=f.boot_ea_eff(D3);p=bool(f.W5_BOOT_K2_5G_ON);r=(o-J)/c;A0=J+BD*r;O=J+AK*r;import fd_bounds as BE;BF=KF if BOOT_2GATE_ON else 0;DG=Jy if BOOT_2GATE_ON else B;DH=J+BF*r if BF else A0;Ai=BOOT_2GATE_ON and JC>AK and JC<BF and Jo>DG;DI=JC if Ai else 0;EF=Jo if Ai else B;EG=J+DI*r if Ai else DH;DJ=bool(BOOT_2GATE_ON and BOOT_SG_ON and JD);Aj=f.boot_gates(Br.modules[__name__],g);s=f.boot_c_mult();C2=c*s;DK=r/s;DL=M((A*s,B)for(A,B)in Aj);C3,DM=BE.Nb(J,N(o),BD*s,n,C2,AK*s,h,DL);BG={};_m=E(D(v)for v in C3.values());_e=[i*DM for i in C(_m+2)]
	@V
	def t(m):
		Z,E=C3,DM;V=B;P,H,N,a,b=D(L),J*T,ceil,Q1,L.__getitem__;c,d,e,W=AJ.sub,AJ.mul,AJ.truediv,Q2
		for(X,Y)in Z.items():
			Q=K(D(Y)-1,floor((m-X*E-X*J)/E))+1
			if Q<=0:continue
			A=m-X*J+Id;F=K(Q,0 if A<=j else N(A/E))
			while F>0 and(A-(F-1)*E)/H<=j:F-=1
			while F<Q and(A-F*E)/H>j:F+=1
			if F<Q:V+=G(Y[F:Q])
			if F>0:
				R=(P-1)*H;M=0 if A<=R else K(F,floor((A-R)/E))
				while M>0 and N((A-(M-1)*E)/H)<P:M-=1
				while M<F and N((A-M*E)/H)>=P:M+=1
				if M<F:
					U=BG.get(A)
					if U is None:
						I=0 if A<=R else floor((A-R)/E)
						while I>0 and N((A-(I-1)*E)/H)<P:I-=1
						while N((A-I*E)/H)>=P:I+=1
						O=0 if A<=j else N(A/E)
						while O>0 and(A-(O-1)*E)/H<=j:O-=1
						while(A-O*E)/H>j:O+=1
						O=K(O,_m);U=I,list(k(b,k(N,k(e,k(c,W(A),_e[I:O]),W(H)))));BG[A]=U
					I,f=U;V+=a(f[M-I:F-I],Y[M:F])
		return V
	u=g[Cr];m=Cv+L7;A1=ceil(u['ng_hi'])
	@V
	def BJ(m):return D1*(A-.001*(m/2e1+2.*(n+1)))*C6*B8*.5*E(B,A-AF(ceil(4.*m/J),AG,AD,300,AE))
	@V
	def Ak(m):return K(A,D2*BI(m-C4,O,h,512))
	C7=Q0(H)(lambda m_,t_:BI(m_,O,t_,512));C8=[AK]+[A[0]for A in Aj]+[BD];Al=[h]+[A[1]for A in Aj];BK=[J+A*r for A in C8];U=D(Al);DN=[H]+[BE.Oj(J,DK,C2,AK*s,C8[A]*s,h,O,Nz)for A in C(1,U)];DO=[H]+[[(K(h,B+8)+C4,K(h-B,Al[A]),C)for(B,C)in DN[A]]for A in C(1,U)]
	@V
	def A2(ix,m):
		if ix==0:return Ak(m)
		C=A2(ix-1,m);A=B
		for(D,E,F)in DO[ix]:A+=F*C7(m-D,E)
		return K(C,D2*A)
	import model_bn254_v6 as AL;Am=Bv(1975)[0];DP=(1<<31)*Am;C9=lambda da,db:AL.Jb(63*(da+db+1))+(da+db+1)*4.*Am;DQ=G((1<<31-A)*6.*C9(1<<A,1<<A)for A in C(32));DR=G((1<<32-A)*G(2.*C9(2<<A,2<<A)for A in C(A))for A in C(1,32));BL=DP+DQ+DR+(1<<32)*(1224500+2.*Am)+61.*(1<<32)*Am+1975.*IDEAL;An=N(1<<59);assert BL<An and log2(BL)<=58.324;A3=64;CA=10611996;v=CA;CB=0
	for CC in C(2,A3+1):
		while v%CC==0:v//=CC
	for b in C(1,A3):
		BN=1
		for BO in C(1,A3+1):BN=BN*(b*A3+BO)%CA
		if S.gcd(v,BN%v)>1:
			CB+=1
			for CD in C(b*A3+1,(b+1)*A3+1):
				while v%CD==0:v//=CD
	assert v==1 and CB==2;i=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def DS(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=i(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=i(B,G,n)[:A]
		return B[:d]
	def Ao(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=DS(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=i(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=i(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	A4=13199;BP=[1]
	for BO in C(1,9):BP=i(BP,[BO,1],A4)
	w=[[[-A*8%A4,1]for A in C(8)]]
	while D(w[-1])>1:w.append([i(w[-1][2*A],w[-1][2*A+1],A4)for A in C(0,D(w[-1])//2)])
	BQ=[Ao(BP,w[-1][0],A4)]
	for CE in reversed(w[:-1]):BQ=[Ao(BQ[A//2],CE[A],A4)for A in C(D(CE))]
	assert[A[0]for A in BQ]==[S.prod(A*8+B for B in C(1,9))%A4 for A in C(8)];AM=q(getattr(AL,'W6_BOOT_SVP_LLL_ON',_B)and p and Bq in u);BR=q(getattr(AL,'W7_BOOT_W6_K2_ON',_B)and AM);Ap=q(getattr(AL,'W8_BOOT_ITEMIZED_ON',_B)and BR);_w13b=q(getattr(AL,'W13_BOOT_ON',_B)and getattr(AL,'W10_BOOT_LLL_ON',_B)and Ap);_w18b=q(getattr(AL,'W18_BOOT_LLL_ON',_B)and _w13b);_Cu=48 if(getattr(f,'W20_S4_OPT_ON',_B)and _w18b)else 47 if _w13b else Cu;CF=Bx(O,A1,2.**_Cu);A5=[B5(O,A1,.999)+B6(O,BK[1],Al[0],.999)+(n+1)*OA+(B if BOOT_2GATE_ON else An)]+[B6(BK[A],BK[A+1],Al[A],.999)for A in C(1,U)];EH=A5[0];EI=A5[1]if U>1 else B;EJ=A5[-1]if U>2 else B;DT=13e5 if _w18b else 2e6 if _w13b else 12e6 if Ap else EN;DU=4e6 if Ap else EO;CG=55e5 if(_w13b and IDEAL==_X[_C])else 105e5 if Ap and IDEAL==_X[_C]else IDEAL;DV=85e5 if _w18b else 255e5 if getattr(AL,'W10_BOOT_LLL_ON',_B)and Ap else 225e6 if BR else 955e6 if AM else 142e7 if p else M3;DW=2 if p else Ed;Aq=.505 if AM else .005;A6=u[Bq]if AM else u[AV];BS=(DV if FIX_LLL<=_X[_A]else FIX_LLL)+DT+DW*(Of+DU)+EQ+(B if BR else 7e6 if AM else B);Z=[];AN=[];AO=[];BT=[];AP=[];BU=[[]for A in C(U)];CH=K(BJ(A)for A in C(1,A1+1))
	for x in A6:
		_b3=x[3]if p else x[3][:1]if x[2]and x[2][0]==0 else[];Ar=[t(ceil(m+A/1e2+.005))for A in _b3];BV=G(Ar);DX=[floor(m+A/1e2-Aq)for A in _b3];BW=[G(A2(A,B)for B in DX)for A in C(U)];Z.append(BV);BT.append((BV*BV-G(A*A for A in Ar))/2.);AP.append(BW[0])
		for CI in C(U):BU[CI].append(BW[CI])
		AN.append(BS+D(Ar)*(CF+CG+Cx)+G(BW[A]*A5[A]for A in C(U)));AO.append(D(Ar))
	F=D(Z);AQ=G(Z)/F;AR=G(AN)/F;BX=G(BT)/F;CJ=G(AO)/F;BY=sqrt(G((A-AQ)**2 for A in Z)/(F-1));BZ=sqrt(G((A-AR)**2 for A in AN)/(F-1));DY=BY/sqrt(F);DZ=BZ/sqrt(F);EK=G(((A-AQ)/BY)**3 for A in Z)/F;EL=G(((A-AQ)/BY)**4 for A in Z)/F;EM=G(((A-AR)/BZ)**3 for A in AN)/F;ET=G(((A-AR)/BZ)**4 for A in AN)/F;Au=AQ-3.*DY;Da=AR+3.*DZ;Db=CJ-3.*sqrt(G((A-CJ)**2 for A in AO)/(F-1)/F);CK=sqrt(G((A-BX)**2 for A in BT)/(F-1)/F);CL=2.**Cw*(BX+3.*CK)/(Au/BA);e=[ceil(m+B/1e2+.005)for A in A6 for B in(A[3]if p else A[3][:1]if A[2]and A[2][0]==0 else[])];CM=[(log2(t(A))-log2(t(A+8)))/8. for A in C(K(e)-80,E(e)+1,8)];Dc=K(CM);Dd=E(CM);Av=Ba=H
	for AS in(Dc,Dd):
		AT=A
		for AU in u[C0]:AT*=(A-A/AU)/(A-AU**(AS-A))
		CN=[G(t(ceil(m+A/1e2+.005))*2.**(AS*(B/1e2+Id))for(A,B)in(X(A[3],A[5])if p else X(A[3][:1],A[5][:1])if A[2]and A[2][0]==0 else()))/AT for A in A6];Bb=G(CN)/G(Z);CO=sqrt(G((A-Bb*B)**2 for(A,B)in X(CN,Z))/(F-1)/F)/AQ
		if Av is H or Bb-3.*CO<Av-3.*Ba:Av,Ba=Bb,CO
	De=W(Ak(A)>=Ak(A+1)for A in C(K(e)-2,E(e)+1))and W(t(A)>=t(A+1)for A in C(K(e),E(e)+1));A7=Q0(H)(lambda m:BI(m,O,h,512));CP=[floor(m+B/1e2-Aq)for A in A6 for B in A[3]];Bc=[(log2(A7(A))-log2(A7(A+8)))/8. for A in C(K(CP)-90,E(CP)+1,8)];Df=K(Bc);Bd=B
	for AS in(K(Bc),E(Bc)):
		AT=A
		for AU in u[C0]:AT*=(A-A/AU)/(A-AU**(AS-A))
		CQ=[G(Ak(floor(m+A/1e2-Aq))*2.**(AS*B/1e2)for(A,B)in X(A[3],A[5]))/AT for A in A6];CR=G(CQ)/G(AP);Dg=sqrt(G((A-CR*B)**2 for(A,B)in X(CQ,AP))/(F-1)/F)/(G(AP)/F);Bd=E(Bd,CR+3.*Dg)
	Dh=2.**(A+1e1*Df)/Bd;A8=[B]*161;A8[0]=A;Be={}
	for Aa in u[C0]:
		if Aa<=256:
			Ab=[B]*161;Bf=A;CS=A/Aa;Di=A-CS;b=0;Dj=log2(Aa)
			while Bf>1e-13:
				y=P(I(b*Dj))
				if y>160:break
				Ao=Di*Bf
				for Ac in C(161-y):Ab[Ac+y]+=A8[Ac]*Ao
				Bf*=CS;b+=1
			A8=Ab
		else:Aw=P(I(log2(Aa)));Be[Aw]=Be.get(Aw,B)+A/Aa
	for(Aw,CT)in a(Be.items()):
		Ab=[B]*161;Bg=exp(-CT);b=0
		while Bg>1e-14:
			y=b*Aw
			if y>160:break
			for Ac in C(161-y):Ab[Ac+y]+=A8[Ac]*Bg
			b+=1;Bg*=CT/b
		A8=Ab
	Bh={}
	for(Dk,CU)in d(A8):
		if CU>1e-08:CV=Dk+1&~1;Bh[CV]=Bh.get(CV,B)+CU
	CW=AW(Bh.items());Bi=Q0(H)(lambda m:t(m-Id));Dl=Q0(H)(lambda m:G(B*Bi(m-A)for(A,B)in CW));Dm=Q0(H)(lambda m:G(B*A7(m-A)for(A,B)in CW));Bj=[];Bk=[];Ax=[]
	for x in A6:
		CX=CY=i=B
		for(CZ,Dn)in X(x[3],x[5]):Bl=ceil(m+CZ/1e2+.005);Ay=floor(m+CZ/1e2-Aq);Ca=P(I(Dn/1e2))+1&~1;CX+=Bi(Bl-Ca)*(Bi(Bl)/Dl(Bl));CY+=A7(Ay-Ca)*(A7(Ay)/Dm(Ay));i+=A7(Ay)
		Bj.append(CX);Bk.append(CY);Ax.append(i)
	Cb=G(Bj)/G(Z);Do=sqrt(G((A-Cb*B)**2 for(A,B)in X(Bj,Z))/(F-1)/F)/(G(Z)/F);Cc=G(Bk)/G(Ax);Dp=sqrt(G((A-Cc*B)**2 for(A,B)in X(Bk,Ax))/(F-1)/F)/(G(Ax)/F);BG.clear();C3.clear();C7.cache_clear();Cd=[BS+AO[A]*(CF+CG+Cx)+4.*G(BU[B][A]*A5[B]for B in C(U))for A in C(F)];Ce=G(Cd)/F;Cf=Ce+3.*sqrt(G((A-Ce)**2 for A in Cd)/(F-1)/F);Az=CH*(Au/BA)*(A-CL);EU=Au;EV=D9(B,A1);EW=G(AP)/G(AO);Ad=Da;A_=(2.**_Cu+144.)/Db*Ad;B0=2.*D5(O)+EP;A9=a(A[0]for A in DA if A[1]==R);AA=lambda mp,lim:E((mp[A]for A in A9 if A[0]<lim-1e-09),default=B);B1=n*AA(B9,A0)+AA(B9,N(o));AB=n*AA(BB,A0)+AA(BB,N(o));B2=n*AA(BC,A0)+AA(BC,N(o));Bm=Q(on=q(Cz),rows=A9,w_vals=[B9[A]for A in A9],phi_vals=[BB[A]for A in A9],c_vals=[BC[A]for A in A9],params=Q(LB=J,x_ea=O,nA=A0,nB=N(o),kA=n,tau=h));z,AC,Bn=B1,AB,B2
	if Cz:Dq=M((J+A*r,B)for(A,B)in Aj);Cg=4 if p else 2;Ch,Ci,Cj=[BE._t(A9,Bm[A],J,O,A0,N(o),n,h,Dq,sc=Cg)for A in(Cq,Cp,Co)];z=K(BM(Ch[0]),B1);AC=K(BM(Ci[0]),AB);Bn=K(BM(Cj[0]),B2);Bm.update(w_cfg=Ch[1],phi_cfg=Ci[1],c_cfg=Cj[1],sc=Cg)
	Bo,Bp,B3=DC(ceil(4.*A1/J),AG,AD,R);Dr=abs(B3-AF(ceil(4.*A1/J),AG,AD,AE,Bs));z+=Bo;B1+=Bo;AC+=Bp;AB+=Bp;Bn+=B3;B2+=B3;l=A/(A-AC)if AC<A else H;EX=A/(A-AB)if AB<A else H;EY=l/Az;Ds=Ad/Az+A_+z+(An if BOOT_2GATE_ON else B);Dt=B0+l*Ds;Ck=2.*Dt/AI;Du=CH*(Au/(2.*BA)-2.**Cw*(BX+3.*CK));Dv=log2(2.*(B0+l*(Ad/Du+A_+z))/AI);Dw=log2(2.*(B0+l*(Cf/Az+A_*Cf/Ad+z))/AI);Dx=log2(Ck);EZ=Ck/2.**Ct;Dy=log2(2.*l*z/AI);Ea=log2(2.*(B0+l*(Ad/Az+A_))/AI);return Q(ok=AC<=.6 and l is not H and l<5. and BL<An,mode='boot_fb_h5fb_k1_boole_wald_iid_dp_boot',desc_w2=DF,nodes=D(Ah),lb=J,nb_r=AY,p0_floor=C5,two_log=Dx,desc_cap_log2=Ct,two_dag=Dy,boot_dp_lattices=F,boot_dp_pair_loss=CL,boot_dp_cst_used_min_max=[K(BJ(A)for A in set(e)),E(BJ(A)for A in set(e))],boot_dp_first_moment_factor=Av,boot_dp_first_moment_factor_se=Ba,boot_dp_surv_monotone=De,boot_dp_fix_ir=BS,boot_charge=BA,boot_two_log_if_charge8=Dv,boot_two_log_if_survivors_x4=Dw,boot_dp_ecm_share_of_W=G(G(BU[A][B]*A5[A]for A in C(U))for B in C(F))/F/AR,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(Ai),boot_sg_on=q(DJ),boot_sg_n_gates=U,boot_2gate_mono=W(A2(A,B)>=A2(A,B+1)and(A==0 or A2(A,B)<=A2(A-1,B))for A in C(U)for B in C(K(e)-2,E(e)+1)),bot_subbins_on=q(BOT_SUBBINS_ON),bot_subbins_n=D(C1[Y])+D(C1[R]),bot_subbins_part_err=Dr,bot_subbins_mu_min=DD,bot_subbins_p0_max=DE,boot_dp_surv_margin=Dh,boot_dp_first_moment_exact_nl=I(Cb,4),boot_dp_first_moment_exact_nl_se=I(Do,4),boot_dp_surv_exact_nl=I(Cc,4),boot_dp_surv_exact_nl_se=I(Dp,4),boot_x_ea=I(O,4),boot_root_retained_bytes_log2=I(log2(B4(0,O,A)/8.),4),boot_root_bytes_log2=I(log2(8.*B4(0,O,A)/8.),4),phi_dag_one=AC,e_runs_per_log=l,c_det_one=Bn,w_dag_one=z,w_dag_one_wc=B1,phi_dag_one_wc=AB,c_det_one_wc=B2,boot_knap=Bm,bbw=Bo,bbp=Bp,bbc=B3,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,mu_min=K(A['mu']for A in Ah.values()),p0_max=E(A['p0']for A in Ah.values()),p0_min=K(A['p0']for A in Ah.values()))
def _dec_boot_pre_lll(B,G6,sn,sd):
	import decimal as dc
	D=dc.Decimal;sp=S.sumprod;R=range(12)
	for pr,dl in((210,'.30'),(85,'.91')):
		with dc.localcontext()as cx:
			cx.prec=pr;H=D('.5005');N=-H;DL=D(dl);AJ=[[sp(g,w[:6])for g in G6]for w in B];AK=[[sp(g,w[6:])for g in G6]for w in B]
			G=[[D(sp(AJ[i],B[j][:6])*sn+sp(AK[i],B[j][6:])*sd)for j in R]for i in R];u=[[D(0)]*12 for _ in R];r=[D(0)]*12
			for i in R:
				mi=u[i];gi=G[i]
				for j in range(i):
					s=gi[j];mj=u[j]
					for l in range(j):s-=mi[l]*mj[l]*r[l]
					mi[j]=s/r[j]
				s=gi[i]
				for l in range(i):s-=mi[l]*mi[l]*r[l]
				if s<=0:return
				r[i]=s
			k=1;sw=0
			while k<12 and sw<3000:
				mk=u[k]
				for j in range(k-1,-1,-1):
					v=mk[j]
					if v>H or v<N:
						q=int(v.to_integral_value(rounding=dc.ROUND_HALF_EVEN))
						if q:
							bk=B[k];bj=B[j];qd=D(q);mj=u[j];mk[j]-=qd
							for l in R:bk[l]-=q*bj[l]
							for l in range(j):mk[l]-=qd*mj[l]
				m1=mk[k-1];dn=r[k]+m1*m1*r[k-1]
				if dn>=DL*r[k-1]:k+=1
				else:
					B[k],B[k-1]=B[k-1],B[k];tm=m1*r[k-1]/dn;r[k]=r[k]*r[k-1]/dn;r[k-1]=dn;o=u[k-1]
					for l in range(k-1):mk[l],o[l]=o[l],mk[l]
					mk[k-1]=tm;sw+=1
					for i in range(k+1,12):mi=u[i];a,b=mi[k-1],mi[k];d=a-m1*b;mi[k-1]=b+tm*d;mi[k]=d
					k=k-1 if k>1 else 1
def _d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=H,ret_dl=J,pre_lll=J):
	if not track_stats and pre_lll:_dec_boot_pre_lll(B,G6,sa_num,sa_den)
	q=stage2;r=S.sumprod;b=12;K=[1]+[0]*b;R=[[0]*b for A in C(b)];AJ=[[r(B,A[:6])for B in G6]for A in B];AK=[[r(B,A[6:])for B in G6]for A in B]
	for c in C(b):
		AL=AJ[c];AN=AK[c];U=R[c]
		for V in C(c+1):
			A9=B[V];AO=R[V];s=r(AL,A9[:6])*sa_num+r(AN,A9[6:])*sa_den
			for A in C(V):s=(K[A+1]*s-U[A]*AO[A])//K[A]
			if V<c:U[V]=s
			else:K[c+1]=s
	AA=(((dnum,dden),)+q if isinstance(q[0],tuple)else((dnum,dden),q))if q is not H else((dnum,dden),)
	if not track_stats:
		dt_=0xFFE
		for(A1,A2)in AA:
			A=1
			while A<b:
				F=R[A];M=B[A]
				if(dt_>>A)&1:
					for D in C(A-1,-1,-1):
						N=F[D]
						if not N:continue
						L=K[D+1];N2=N<<1
						if-L<=N2<=L:continue
						P=(N2+L)//(L<<1)if N>0 else-(((-N2)+L)//(L<<1))
						e=B[D];i=R[D]
						if P==1:
							for q_ in C(12):M[q_]-=e[q_]
							for q_ in C(D):F[q_]-=i[q_]
						elif P==-1:
							for q_ in C(12):M[q_]+=e[q_]
							for q_ in C(D):F[q_]+=i[q_]
						else:
							for q_ in C(12):M[q_]-=P*e[q_]
							for q_ in C(D):F[q_]-=P*i[q_]
						F[D]=N-P*L
					dt_&=~(1<<A)
				X=K[A];f=K[A-1];g=K[A+1];a=F[A-1];t=f*g+a*a
				if A2*t<A1*X*X:
					B[A-1],B[A]=M,B[A-1];j=R[A-1]
					if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
					A3=A-1
					for c in C(A+1,b):U=R[c];l=U[A3];m=U[A];U[A3]=(l*a+m*f)//X;U[A]=(l*g-m*a)//X
					K[A]=t//X;dt_|=(-1<<A3)&0xFFE;A=A3 if A>1 else 1
				else:A+=1
		return(B,K,R)if ret_dl else B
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
	z=E(A.bit_length()for A in AB[1:]);T=(z+63)//64;o=(ceil(1.5*z+9)+63)//64;A0=(z+9+63)//64;A8=(ceil(.5*z+9)+63)//64;p=ceil(AP/log2(1e1/9.));AV=11*(12*o*T+60*A0*A8)+275*A0*T;AX=12*o*T+60*A0*A8+22*T;AY=15*T*T;AZ=12*T*T+440*o*T;AI=(p+11)*AV+p*AX+(2*p+11)*AY+p*AZ+6188*T*T;return B,Q(swaps=AD,swap_back_sr_updates=AE,s_max_det=p,monotone_d_ok=AF,inductive_sr_inv_ok=A5,exact_div_errors=A4,max_d_bits=AC,uniform_limbs=[T,o,A0,A8],obs_within_uniform=(d+63)//64<=o and(AC+63)//64<=T,measured_limb_ir_log2=I(log2(E(1,n)),2),wc_det_ir_int=AI,wc_det_ir_log2=ceil(log2(AI)*1e2)/1e2)
def Jj(B,G6,sa_num=1,sa_den=1):
	I=S.sumprod;D=12;A=[1]+[0]*D;F=[[0]*D for A in C(D)];O=[[I(B,A[:6])for B in G6]for A in B];P=[[I(B,A[6:])for B in G6]for A in B]
	for E in C(D):
		Q=O[E];R=P[E];L=F[E]
		for G in C(E+1):
			M=B[G];T=F[G];K=I(Q,M[:6])*sa_num+I(R,M[6:])*sa_den
			for H in C(G):
				N=A[H+1]*K-L[H]*T[H]
				if N%A[H]!=0:return J
				K=N//A[H]
			if G<E:L[G]=K
			else:A[E+1]=K
	U=W(2*Z(F[B][D])<=A[D+1]for B in C(1,D)for D in C(B));V=W(10*(A[B-1]*A[B+1]+F[B][B-1]*F[B][B-1])>=9*A[B]*A[B]for B in C(1,D));return U and V
def _q_lll_wc(J,ex,xm,b2,lm,st):
	import fd_bounds as f;M=st;I=E(A.bit_length()for A in J);g=G(A.bit_length()for A in J[:11]);X=log2(J[11]);h,i,j,k=(I+63)//64,(ceil(1.5*I+9)+63)//64,(I+9+63)//64,(ceil(.5*I+9)+63)//64;L=[N(g)];O=[];Y=0
	for(P,(Z,a))in enumerate(M):
		S=log2(N(a)/N(Z))
		if P==0:A=[0]+[A.bit_length()for A in J];F=E(B,.5*(log2(b2)+I-log2(lm)))+8.
		else:l,m=M[P-1];Q=log2(1./(N(l)/N(m)-.25));A=[0]+[K(J[A-1].bit_length(),ceil(A*(12-A)/2.*Q+A/12.*X))for A in C(1,13)];F=E(B,.5*(log2(b2)-log2(lm)+11.*Q))+8.
		b=ceil(E(1.,.5*(log2(4.*b2)-log2(lm))+8.));n=(b+63)//64;R=(ceil(F)+63)//64;D=[0]+[(A[B]+63)//64 for B in C(1,13)];H=[0]+[(ceil(A[B]+F)+63)//64 for B in C(1,13)];o=lambda u,dd:49 if dd==2 and u<=3 else 20 if dd==1 and u<=2 else K(12*u*dd,17*E(1,u-dd+1)*dd+68*E(1,u-dd+1)+8*u+8*dd+60 if dd>=2 else 19*E(1,u-dd+1)+8*u+68);p=86 if ceil(F)<=127 and b<=127 else 60*R*n
		def q(j):C=E(A[j-1],A[j],A[j+1]);B=E(ceil(A[j]+F),ceil(A[j+1]+F));return 80 if C<=64 and B<=127 else 116 if C<=64 and B<=191 else 126 if E(A[j-1],A[j])<=64 and A[j+1]<=128 and B<=191 else 159 if A[j-1]<=64 and E(A[j],A[j+1])<=128 and B<=191 and B+E(A[j],A[j+1])<=254 else 180 if C<=128 and B<=191 else 236 if C<=128 and B<=255 else K(44*E(H[j],H[j+1])*D[j],f.Nl(E(H[j],H[j+1]),(C+64)//64))
		r=0,10,19,28,28,37,46,57,57,66,75,86;s=lambda k_:K(G(5*R*D[A]for A in C(1,k_)),r[k_-1])if R<=2 and W(D[A]<=2 for A in C(1,k_))else G(5*R*D[A]for A in C(1,k_));c=[0]+[G(o(H[A],D[A])+p+s(A)for A in C(1,A+1))for A in C(1,12)];t=[0]+[G(9 if D[A]==1 and H[A]<=2 else 12 if D[A]<=2 and H[A]<=3 else 8*D[A]+8 for A in C(1,A+1))for A in C(1,12)];u=[0]+[12*D[B]*D[B]+(11-B)*q(B)+22*D[B]+(44 if D[B]==2 else 26 if D[B]==1 else 0)+(35 if E(A[B-1],A[B],A[B+1])<=128 and E(ceil(A[B]+F),ceil(A[B+1]+F))<=255 else 12*D[B]+35)for B in C(1,12)];T=[0]+[15*D[A]*D[A]for A in C(1,12)];U=E(u[A]+c[A]+T[A]+(t[A-1]+T[A-1]if A>1 else 0)for A in C(1,12));Y+=G(c[1:])+G(T[1:])+(6188*D[12]*D[12]if P==0 else 0);O.append((U,S,U/S))
		if P<len(M)-1:Q=log2(1./(N(Z)/N(a)-.25));L.append(E(xm,G(K(J[A-1].bit_length(),A/12.*X+A*(12-A)/2.*Q)for A in C(1,12))))
		else:L.append(xm)
	d=[];V=B
	for(U,S,v)in O:V=E(V,v);d.append(V)
	e=ceil(Y+G(d[A]*E(B,L[A]-L[A+1])+O[A][0]for A in C(len(M))))+ex;w=G(ceil(E(B,L[A]-L[A+1])/O[A][1])for A in C(len(M)));return e,ceil(log2(e)*1e2)/1e2,I,w,[h,i,j,k]
def _7(seed=20261120):
	Q0=S.sumprod
	v='swap_back_sr_updates';import bisect,json,random;from pathlib import Path;import model_bn254_v6 as A;AE=A.load_data();w=AE[Ag];b=A._a(w)[0];D=A._q;k=U(3,-1,D);AH=A.It();Ay=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];c=0xa8ccdee3ccdbd36d;AI=[A.MO(B)for B in AH[BH][0][0].split()];AJ=[[D if B==6+A else 0 for B in C(12)]for A in C(6)]
	for L in C(6):AM=[1 if A==L else 0 for A in C(6)];x=[G(AM[B]*A._w[B][E]for B in C(6))*k%D for E in C(6)];Az=[3*A%D for A in A._R(AI,x,D)];A_=[G(Ay[B][A]*Az[A]for A in C(6))*k%D for B in C(6)];AJ.append(AM+[A-D if A>D//2 else A for A in A_])
	def y(B_in,sn,sd,lim):G,A=_d(B_in,b,sn,sd,O,11,40);H,B=_d(G,b,sn,sd,O,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[Af],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=I(log2(2.**A[Ae]+2.**B[Ae]),2));B[AL]=A[AK]and A[AG]and A[AF]==0 and A[AC]and D<=A[Af]and B['two_stage_joint_wc_ir_log2']<lim;return H,B
	a,H=y(AJ,c,1,4e1);z=Jj(a,b,c,1)
	for AN in a:
		x=[G(AN[B]*A._w[B][E]for B in C(6))*k%D for E in C(6)];B0=[G(AN[6+B]*A._w[B][E]for B in C(6))*k%D for E in C(6)]
		if A._R(AI,x,D)!=B0:z=J
	AO=[[A7(A,B)for(A,B)in A]for A in w['EMB_ZK']];B1=[A7(A,B)for(A,B)in w['EMB_W']];AP=M(M(A.real for A in A)for A in AO);AQ=M(M(A.imag for A in A)for A in AO);BS=log2(AE[A1][As]['4']);AR=random.Random(seed);d=[factorial(A)for A in C(13)];AS=[]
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
		for L in C(3):Aj=A7(Q0(AP[L],Ab),Q0(AQ[L],Ab));Ak=A7(Q0(AP[L],Ah),Q0(AQ[L],Ah));n=A._g*B1[L]*Aj*Aj-Ak*Ak;Ai+=log2(n.real*n.real+n.imag*n.imag)+4.*AZ
		h.append(Ai-Cv-L7)
	h.sort();H['live_boot0_144_offsets_min_med_max']=[I(h[0],2),I(h[72],2),I(h[-1],2)];H['boot0_exact_match']=z;p={}
	for(B5,B6)in((18,'sq162_g'),(23,'sq213_f')):
		m,B7,B8,B9=AH[Ad][B5];R,BA,BB=A.MO(B7),A.MO(B8),A.MO(B9);BC=U(3,-1,R);A4=[1]
		for m in C(5):A4.append(A4[-1]*BA%R)
		Al=[G(A._w[D][B]*A4[B]for B in C(6))*BC%R for D in C(6)];A5=Al+[-BB*A%R for A in Al];Am=U(A5[0],-1,R);BD=[[R if A==0 else 0 for A in C(12)]]+[[-A5[A]*Am%R-(R if-A5[A]*Am%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];m,p[B6]=y(BD,1,1,34.)
	X=(1<<220)-1;BE=[AR.randrange(-X//2,X//2)for A in C(11)];BF=[[X if A==0 else 0 for A in C(12)]]+[[BE[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];m,p['sq220_wc']=y(BF,1,1,34.)
	def BG(mat,k):
		B=[[F(mat[A][B])for B in C(k)]for A in C(k)];D=F(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			G=B[A][A];D*=G
			for H in C(A+1,k):
				J=B[H][A]/G
				for I in C(A,k):B[H][I]-=J*B[A][I]
		return D
	import fd_bounds as BI;BJ,T,Y=BI.Kp(b);V=[P(BG(b,A))for A in C(1,7)];BK=V+[V[5]*V[A-7]for A in C(7,13)];BL=0,1,4/3,2,4,8,64/3,64,256
	def A6(d12,ln,lx,q,em=0):return G(E(j,G(log2(ln[A])for A in C(A)),log2(d12)-2*(12-A)*log2(q)-G(log2(lx[A])for A in C(12-A)),A*log2(em)-log2(BL[A])if em and A<=8 else j)for A in C(1,12))
	q=_q_lll_wc;A8=E(b[A][A]for A in C(6));An=[D**(2*A)*V[A-1]for A in C(1,7)]+[D**12*V[5]*c**(A-6)*V[A-7]for A in C(7,13)];Ao=[X*X*BK[A-1]for A in C(1,13)];BM=[((1<<59)-1)**2]*12;BN=[1764**A*V[A-1]for A in C(1,7)]+[1764**6*V[5]*1000**(A-6)*V[A-7]for A in C(7,13)];i=P(2.**65.5)if A.W8_B655_E666_ON else 1<<65;Ap=[i*i*BN[A-1]for A in C(1,13)];Aq=(11,40),(9,10);Ar=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25);BO=(13,50),(3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16);A9,At,BP,BT,BU=q(An,0,A6(An[11],o(T+[c*A for A in T]),o(Y+[c*A for A in Y],reverse=O),D),ceil(6*D*D*E(Y)+c*A8),N(K(T)),Aq);Au,Av,BV,BW,BX=q(Ao,0,A6(Ao[11],o(T+T),o(Y+Y,reverse=O),X),ceil(X*X*E(Y)+A8),N(K(T)),Aq);r,AA,BY,BZ,Ba=q(BM,51190,B,((1<<59)-1)**2+1,1.,Ar);s,AB,Bb,Bc,Bd=q(Ap,0,A6(Ap[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in Y]+[1764*A for A in Y],reverse=O),i,2083306956),3528*i*i*A8,1e3*K(T),BO);AD=(1<<59)-1;BQ=[[AD if A==0 else 0 for A in C(12)]]+[[AR.randrange(-AD//2,AD//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,t=_d(BQ,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,9,32,Ar[1:]);Aw=t[AK]and t[AG]and t[AF]==0 and t[v]==0;u=26.75 if A.W8_B655_E666_ON else 26.74;Ax=BJ and BP==H['max_d_bits']and A9<=2.**At and At<=35.25 and A9<=FIX_LLL and Au<=2.**Av and Av<=30.23 and Au<2**36 and r<=2.**AA and AA<=23.89 and r+10500000<=PAIR_SETUP and s<=2.**AB and AB<=u and s<2**u and Aw;BR=Ax and H[AK]and H[AG]and H[AF]==0 and H[v]==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and z and W(A[AK]and A[AG]and A[AF]==0 and A[v]==0 and A[AC]and A[AL]and A[Ac]<28. for A in p.values());return Q(ok=BR,input_uniform_wc_proved=Ax,univ_boot_wc_ir_int=A9,univ_pair_setup_p59_ir_int=r,pair_setup_p59_proved=r+10500000<=PAIR_SETUP and AA<=23.89 and Aw,univ_lat_b2_p61_ir_int=s,lat_b2_p61_proved=s<2**u and AB<=u,inductive_sr_inv_ok=O,boot_p6=H,special_q_live=p)
def Iz(seed=20261120):
	import random;X=random.Random(seed);H=(1<<64)-1;b=S.gcd
	Q0=X.randrange
	def BY(a_int,b_int,N_int,n0p):
		F=N_int;N=[a_int>>64*A&H for A in C(5)];O=[b_int>>64*A&H for A in C(5)];L=[F>>64*A&H for A in C(5)];A=[0]*7
		for P in C(5):
			Q=N[P];I=0
			for B in C(5):D=Q*O[B]+A[B]+I;A[B]=D&H;I=D>>64
			E=A[5]+I;A[5]=E&H;A[6]=E>>64;M=A[0]*n0p&H;J=A[0]+M*L[0]>>64
			for B in C(1,5):D=M*L[B]+A[B]+J;A[B-1]=D&H;J=D>>64
			E=A[5]+J;A[4]=E&H;A[5]=A[6]+(E>>64);A[6]=0
		K=G(A[B]<<64*B for B in C(6))
		if K>=F:K-=F
		return K
	def BZ(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&H,F>>64&H];I=[E&H,E>>64&H];J=[B&H,B>>64&H];A=[0,0,0]
		for K in C(2):L=G[K]*I[0]+A[0];M=L&H;R=L>>64;N=G[K]*I[1]+A[1]+R;S=N&H;T=A[2]+(N>>64);O=M*n0p&H;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&H;Q=T+(P>>64);A[1]=Q&H;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AU=AV=AW=O
	for e in C(32):
		F=X.getrandbits(318)|1<<318|1;Ba=-U(F,-1,1<<64)&H;z=Q0(F);A0=Q0(F)
		if BY(z,A0,F,Ba)!=z*A0*U(1<<320,-1,F)%F:AU=J
		h=(1<<128)-1 if e==0 else(1<<127)+1 if e==1 else X.getrandbits(126)|1<<126|1;Bb=-U(h,-1,1<<64)&H;Ao=Q0(h);i=Q0(h)
		if BZ(Ao,i,h,Bb)!=Ao*i*U(1<<128,-1,h)%h:AV=J
		f,V=z|1,A0;AX=0
		while V>0:
			AX+=1
			if V&1==0:V>>=1
			else:
				if f<V:f,V=V,f
				if f==V:break
				f,V=V,f-V>>1
		if f!=b(z|1,A0)or AX>640 or AX*138.+3e1>8835e1:AW=J
	CL=279;Ap=47<=mul_L(2)and 262<=mul_L(5)and W(Ec[A]<=mul_L(A)for A in C(3,13))and W(((W18_MUL_TAB.get(A,W15_MUL_TAB.get(A,14.5*A*A+60*A+120))if W18_S4_ECM_ON else W15_MUL_TAB.get(A,14.5*A*A+60*A+120))if W15_S4_ECM_ON and W14_S4_ECM_ON and W11_S4_ECM_ON and W10_S4_ECM_ON and A<=32 else _3.get(A,_2.get(A,11.8*A*A+50*A+120))if W10_S4_ECM_ON and A<=(32 if W11_S4_ECM_ON else 24)else 14.5*A*A+60*A+120)<=mul_L(A)for A in C(13,101))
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
	def A4(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def A7(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def A8(k,X,Z,a24,N):
		E=a24;A,B=X,Z;C,D=A4(X,Z,E,N)
		for F in bin(k)[3:]:
			if F=='1':A,B=A7(A,B,C,D,X,Z,N);C,D=A4(C,D,E,N)
			else:C,D=A7(A,B,C,D,X,Z,N);A,B=A4(A,B,E,N)
		return A,B
	Bc=[A for A in C(2,180)if A2(A)];Bd=[A**P(log(180)/log(A))for A in Bc];A9=30;Be=[A for A in C(1,A9//2)if b(A,A9)==1]
	def Aq(arr,modN):
		C=arr;B=modN;A=b(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;E,F=0,D(C)-1
		while E+1<F:
			G=(E+F)//2;H=b(C[G],I)
			if 1<H<I:return H
			if H==1:E=G
			else:F=G
		return A if 1<A<B else 1
	Bf=AA=AB=Ar=At=Au=Bg=AC=AD=0
	for e in C(8):
		L=Q0(1<<16,(1<<17)-1)|1
		while not A2(L):L+=2
		Z=Q0(1<<16,(1<<17)-1)|1
		while not A2(Z)or Z==L:Z+=2
		AY=Q0(1<<221,(1<<222)-1)|1
		while not A2(AY):AY+=2
		F=L*Z*AY
		for AZ in C(6,14):
			Bf+=1;j=(AZ*AZ-5)%F;AE=4*AZ%F;Bh=(AE-j)%F;Av=16*j*j*j*AE%F;Aa=b(Av,F)
			if Aa>1:
				if Aa in(L,Z):
					AA+=1;AB+=1;Au+=1
					if Aa==L:AC+=1;AD+=1
				continue
			s=U(Bh,3,F)*(3*j+AE)*U(Av,-1,F)%F;k,d=U(j,3,F),U(AE,3,F);l=[d]
			for Bi in Bd:k,d=A8(Bi,k,d,s,F);l.append(l[-1]*d%F)
			Bj=l[-1]%L==0;Bk=l[-1]%Z==0;Bl,Bm=A4(k,d,s,F);AF={1:(k,d),2:(Bl,Bm)}
			for u in C(3,A9//2):Bn,Bo=AF[u-1];Bp,Bq=AF[u-2];AF[u]=A7(Bn,Bo,k,d,Bp,Bq,F)
			Ab,Ac=A8(A9,k,d,s,F);AG,AI=A8(6,Ab,Ac,s,F);Aw,Ax=A8(5,Ab,Ac,s,F);m=1;Ad=[1]
			for e in C(6,55):
				for u in Be:Br,Bs=AF[u];m=m*(AG*Bs-AI*Br)%F
				Ad.append(m);Bt,Bu=A7(AG,AI,Ab,Ac,Aw,Ax,F);Aw,Ax,AG,AI=AG,AI,Bt,Bu
			g=Bj or m%L==0;AJ=Bk or m%Z==0
			if not(g or AJ):continue
			AA+=1
			if g:AC+=1
			if g and AJ:Ar+=1
			AK=Aq(l,F)
			if AK in(L,Z):
				AB+=1;Au+=1
				if g and(AK==L or b(l[-1],F//AK)==L or b(m,F//AK)==L):AD+=1
				if g and AJ:At+=1
			else:
				Ae=Aq(Ad,F)
				if Ae in(L,Z):
					AB+=1;Bg+=1
					if g and(Ae==L or b(Ad[-1],F//Ae)==L):AD+=1
					if g and AJ:At+=1
	Bv=AB/N(E(1,AA));Bw=AD/N(E(1,AC));import model_bn254_v6 as Ay;n=Ay.rho_tab_1024();o=Ay.load_data()[A1];M=set();Az=E(A[1]for A in Mr);A_=E(A[2]for A in Mr);B0={P(A):B for(A,B)in o[As].items()}
	for(B1,Bx,B2,By,Bz,B_,C0,C1,e)in o[AH]:
		Af=N(By);AL=59.+Bz*(Af-59.)/c if Af>59. else 59.;C2=log2(B0[C1]);B3=(Bx+C2)/12.;C3=ceil(DF*B3+Az-(B1 if B2==Y else B));C4=ceil(12.*B3+L7+A_-(B1 if B2==R else B));B4=ceil(B_*AL+C0*Af);C5=ceil(B4+A3);M.add((59.,C3));M.add((59.,C4))
		if AL>59.+1e-09:M.add((I(AL,4),B4));M.add((I(AL,4),C5))
	import sys as C6,desc_w2 as Ag;C7,B5,CM,e=Ag.boot_cfg_eff(o[BH]);B6,B7=Ag.boot_ea_eff(o['ea']);AM=6e1;Ah=(C7-AM)/c;C8=I(AM+B6*Ah,4);C9=I(AM+B5*Ah,4);M.add((C8,ceil(o[Cr]['ng_hi'])));M.add((C9,B7));B8=Ag.boot_gates(C6.modules[__name__],o);CA=[B6]+[A[0]for A in B8]+[B5];B9=[B7]+[A[1]for A in B8]
	for BA in C(D(B9)):M.add((I(AM+CA[BA+1]*Ah,4),B9[BA]))
	import fd_bounds as BB
	for(BC,CB)in((Y,BB.NV),(R,BB.NU)):
		for(CC,CD)in enumerate(CB):BD=P(I(10*ME))+CC;BE=BD/1e1;CE=(BD+1)/1e1;CF=log2(B0[CD]);BF=(CE+CF)/12.;M.add((ME,ceil(DF*BF+Az-(BE if BC==Y else B))));M.add((ME,ceil(12.*BF+L7+A_-(BE if BC==R else B))))
	v=N(A6);Ai=0;BG=O;BI=log2(AS);w=.05;BJ=D(n);BK=A5/T;Aj=P;AN={}
	for(p,CG)in a(M):
		e,q,i,BL,BM=C_(p,CG,t,n)
		if BL and BL>q:BG=J
		AO=E(1,P(ceil((p-16.)/w)));AP=p,q,i,BM
		if AP in AN:
			if AN[AP]<v:v=AN[AP]
			Ai+=AO;continue
		BN=sqrt(q);CH=2./(BN*log(BN));BO=A/log2(q);BP=AT/BM;y=N(A6)
		for BQ in C(0,AO,20):
			BR=K(AO,BQ+20);CI=x(K(p,16.+BR*w),q,i,n,J)*BP
			for CJ in C(BQ,BR):
				Ak=16.+CJ*w;BS=p if Ak+w>p else Ak+w;BT=(Ak-BI)*BO;BU=(BS-BI)*BO;Al=BT-2. if BT>3. else A
				if Al<=A:BV=A
				else:BW=Aj(Al*BK);BV=n[BW]if BW+1<BJ else A/factorial(Aj(Al))
				if BU<=A:Am=A
				else:An=BU*BK;r=Aj(An);Am=n[r+1 if An>r else r]if(r+1 if An>r else r)<BJ else B
				AQ=A-BV/(Am if Am>1e-300 else 1e-300)*CH
				if AQ<B:AQ=B
				AR=CI*AQ
				if AR<1.05:AR=x(BS,q,i,n,J)*AQ*BP
				if AR<y:y=AR
		AN[AP]=y
		if y<v:v=y
		Ai+=AO
	BX=BG and v>=A and D(M)>=40 and Ai>=50000;CK=AU and AV and AW and Ap and AA>=45 and Ar>=15 and AC>=40 and Bv>=.85 and Bw>=.85 and BX;return Q(ok=CK,mont5_32_exact_ok=AU,mont2_32_exact_ok=AV,lehmer32_exact_ok=AW,all_L_5_100_below_budget=Ap,ecm_1rung_t2_ok=BX)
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
	x=T([0]*15)[2];y=x/48e1;A8=W(T([0]*(15+A))[2]-T([0]*A)[2]==x for A in C(15));A9=E(T([0]*A)[2]-N.C_UNIT_5*32.*A for A in C(15));z=6.*A9/32.;l=(253.05 if N.W19_LA_TAIL_ON else 323.)+z;A0=0;A1=A.getrandbits
	for _ in C(64):
		A2=[[]for A in C(6)]
		for _ in C(100):A2[Ia(A1,6)].append(Ia(A1,X))
		for AA in A2:a,k,AC=T(AA);j+=k;A0+=AC
	AD=A0/2048.;AE=I(y,4);m=A6 and u and v==0 and j==0 and A8 and y<=N.C_UNIT_5 and l<=N.OP[AB]and AD<=1e2*N.C_UNIT_5+z;AI=m;n=O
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
	import boot_dp as AF;AG,AH=AF.Ln(b,B,A,N,l);return Q(ok=p and s and m and n and AG and l<=N.OP[AB],**AH,unit4_8vec_ok=m,unit4_8vec_u64_idx_43b_ok=u,unit4_8vec_realistic_ir=AE,unit4_v4_expand_ok=n)
def Is(seed=20261120):
	import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as AJ;A3=L.load_data();B2=A3[Ag];B3=L._a(B2)[0];AK=L._w;t=L._l;A4,B4=AJ._u,AJ._2;AL=L.It();o=AL['deg8_campaign'];b=o['tower'];V,N,AM,B5,AN,B6,B7,B8=b['u_t'],b['p_t'],b['r_t'],b['lb'],b['nA'],b['nB'],b['kA'],b['kB'];i,AO,v,AP=1<<B5,1<<AN,1<<B6,1<<2*AN;p=L.LE;B9=L._Q([0,1,0,0,0,0],N,N);AQ=L._Q(B9,N,N);AR=L._Q(AQ,N,N);BA=L._Q(AR,N**3,N);q=[-((V+1)*B+(2 if A==0 else 0))%N for(A,B)in d(t)];A5=q;A6=[1,0,0,0,0,0]
	for w in C(6):A6=L._R(A6,A5,N);A5=L._Q(A5,N,N)
	x=L._R(q,q,N);BB=L._R(x,q,N);BC=L._R(x,x,N);BD,BE,BF,BG,BH=[L._y[A]for A in(8,6,4,2,0)];A7=[A%N for A in BD]
	for(BI,BJ)in((BE,q),(BF,x),(BG,BB),(BH,BC)):BK=L._R([A%N for A in BI],BJ,N);A7=[(A+B)%N for(A,B)in X(A7,BK)]
	AS=p(N)and p(AM)and N==36*V**4+36*V**3+24*V**2+6*V+1 and AM==36*V**4+36*V**3+18*V**2+6*V+1 and BA==[0,1,0,0,0,0]and AQ!=[0,1,0,0,0,0]and AR!=[0,1,0,0,0,0]and U(A6[0],(N-1)//2,N)==N-1 and A7==[0]*6;AT=[F(A,3)for A in L.Ij];A8=[[F(1)]+[F(0)]*5,AT]
	for w in C(4):A8.append(L.Kj(A8[-1],AT))
	AV=M(M(P(3*A8[B][A])for B in C(6))for A in C(6));T=L.LH;AW=S.sumprod
	def AX(p):B=M(AW(A,p)for A in AV);E=M(AW(A,B)for A in AV);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BL(pa,pb):A=M(A//3 for A in T(pa,pa));D=M(A//3 for A in T(pb,pb));E=T(t,A);return A,D,AX(M((V+1)*E[B]+2*A[B]+D[B]for B in C(6)))//729
	def BM(pa2,pb2):D=pb2;E=pa2;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));N=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(t,N);return AX(M(L[A]+O[A]for A in C(6)))//729
	def A9(xs):
		A=xs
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
	def y(side,q,s,rho,first=J):
		b=first;c=[A4([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=U(c[0],-1,q);N=[[0]*12 for A in C(12)];N[0][0]=q
		for K in C(1,6):N[K][K]=1;N[K][0]=-c[K]*g%q
		for K in C(6):N[6+K][6+K]=1;N[6+K][0]=rho*c[K]*g%q
		_d(N,B3,1,1,J);Y=[([G(A[B]*AK[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AK[B][D]for B in C(6))for D in C(6)])for A in N];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];d=0;h=set();e=H
		for I in BQ:
			if D(I)==1:O=I[0][0];Z=M(S[O]);a=M(T[O])
			elif D(I)==2:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);A,B,E,F=S[O],S[X],T[O],T[X];Z=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];a=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5]
			else:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);i=I[2][0]+(0 if I[2][1]==1 else 12);A,B,V,E,F,W=S[O],S[X],S[i],T[O],T[X],T[i];Z=A[0]+B[0]+V[0],A[1]+B[1]+V[1],A[2]+B[2]+V[2],A[3]+B[3]+V[3],A[4]+B[4]+V[4],A[5]+B[5]+V[5];a=E[0]+F[0]+W[0],E[1]+F[1]+W[1],E[2]+F[2]+W[2],E[3]+F[3]+W[3],E[4]+F[4]+W[4],E[5]+F[5]+W[5]
			if not any(Z)or not any(a):continue
			k,l,P=BL(Z,a)
			if side==0:
				if P%q!=0:continue
				P//=q
			if P<=0 or not Ab(P):continue
			Q=BM(k,l)
			if side==1:
				if Q%q!=0:continue
				Q//=q
			if Q<=0 or(Q,P)in h or not Ab(Q):continue
			R=[0]*12
			for(m,n)in I:
				j=N[m]
				for f in C(12):R[f]+=j[f]if n==1 else-j[f]
			if not L._b(R[:6],R[6:]):continue
			if b==1:return R[:6],R[6:],Q,P
			if e is H:e=R[:6],R[6:],Q,P
			h.add((Q,P));d+=1
		return H if b==1 else(d,e)if b==2 else d
	def Ac(cside,cq,av,bv):
		I=cside;A=cq;C=L.JU([0,1],A,L._f,A)
		if D(C)<2:C+=[0]*(2-D(C))
		C[1]=(C[1]-1)%A
		for E in L._0(L.K6(C,L._f,A),A):
			K,J=A4(av,E,A),A4(bv,E,A)
			if J==0:continue
			B=K*U(J,-1,A)%A
			if B==0:continue
			F=B4(t,E,A)
			if I==0 and(((V+1)*F+2)*B*B+1)%A==0:return 0,A,E,B
			if I==1:
				G=B*B%A;H=G*G%A;M=H*G%A;N=H*H%A
				if(N+(8+5*F)*M+(30+6*F)*H+(-4-7*F)*G+(-5-2*F))%A==0:return 1,A,E,B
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
	def j(rs):A=[A[3]for A in rs];F=D(A);C=G(A)/F;H=G((A-C)**2 for A in A)/(F-1);J=E(B,(H-C)/E(C*C,1e-12));return Q(n=F,min=K(A),max=E(A),mean=I(C,2),fano_v_over_m=I(H/C,3),n_zero=G(1 for A in A if A==0))
	BY,BZ,Am=j([A for A in Z if A[0]==1 and A[2]==0]),j([A for A in Z if A[0]==1 and A[2]==1]),j([A for A in Z if A[0]==1]);Ba,Bb,An=j([A for A in Z if A[0]==0 and A[2]==0]),j([A for A in Z if A[0]==0 and A[2]==1]),j([A for A in Z if A[0]==0]);AD=L.rho_tab_1024();Ao=D(AD);Bc=A3[A1][AH];Ap={P(A):B for(A,B)in A3[A1][As].items()};Bd=log2(Ap[4]);AE={}
	def k(m,nA,nB,kA,kB,al):
		if nB<=59.:
			J=(m+al)/59.
			if J<=A:return A
			L=ceil(J*1024.);return AD[L]if L<Ao else B
		G=nA,nB,kA,kB
		if G not in AE:
			D=(nB-59.)/24.;M=P(I(24.*(nA-59.)/(nB-59.)));R=[log1p(D/(59.+A*D))if A<M else B for A in C(24)];S=[log1p(D/(59.+A*D))if A>=M else B for A in C(24)];F=[[A]]
			for E in C(1,kA+1):F.append([A/E for A in Nz(F[-1],R)])
			AE[G]=D,[(A+B,[(B,A)for(B,A)in d(F[A]if B==0 else Nz(F[A],S))if A])for A in C(kA+1)for B in C(kB+1)]
		D,T=AE[G];N=B;O=1024./59.;U=D*O
		for(E,V)in T:
			W=(m-E*59.-E*D)/D if D>0 else 1e9;X=(m-E*59.+al)*O
			for(Q,Y)in V:
				if Q<=W:H=ceil(X-Q*U);N+=Y*(A if H<=0 else AD[H]if H<Ao else B)
		return K(A,N)
	c=[];f=[]
	for(Aq,Be,w,w)in AL[Ad]:
		Ar=L.MO(Be);AF=log2(Ar);z=KN.get((Aq,Ar));At=next((A for A in Bc if A[2]==Aq and A[0]<=AF<=A[1]),H)
		if At is H or not z:continue
		Au,Bf,A0,g,Bg,l,m,Bh,w=At;n=59.+Bg*(g-59.)/96.;Av=log2(Ap[Bh]);Aw=(Av-Bd)/12.;Ax=(Bf+Av)/12.;Ay=G(A*k(48*Ax+B-(Au if A0==Y else 0),n,g,l,m,AZ)*k(12*Ax+L7+C-(Au if A0==R else 0),n,g,l,m,L8)for(A,B,C)in Mr);Az=A_=B
		for(Bi,Bj)in z:B0=Bi+48.*Aw-(AF if A0==Y else B);B1=Bj+12.*Aw-(AF if A0==R else B);Az+=k(B0,n,g,l,m,AZ)*k(B1,n,g,l,m,L8);A_+=k(B0,n,g,l,m,L.Mi)*k(B1,n,g,l,m,L.Mg)
		c.append(Az/(D(z)*Ay));f.append(A_/(D(z)*Ay))
	AG=G(c)/D(c);Bk=G((A-AG)**2 for A in c)/E(1,D(c)-1);Bn=Bk/(AG*AG);AI=G(f)/D(f);Bl=G((A-AI)**2 for A in f)/E(1,D(f)-1);Bo=Bl/(AI*AI);Bp=a(c);Bq=a(f);Br=G(A/(A+.5*(Am[h]if B[0]==1 else An[h]))for B in Z);Bm=AS and e and Al and D(Z)==100 and Am[AU]==0 and An[AU]==0 and E(BY[u],BZ[u],Ba[u],Bb[u])<=1.5 and D(c)==24 and K(c)>=1.5 and K(f)>=1.5;A2=o.get('surv_100',[]);Bs=[A2[A]for(A,B)in d(Z)if B[2]==0]if A2 else[];Bt=[A2[A]for(A,B)in d(Z)if B[2]==1]if A2 else[];return Q(ok=Bm,tower_u5_p27631_r27481_deg8_frec_verified=AS,all_100_above_fb_1024=Al,live_6_deg8_ideals_and_2hop_d2_exact=e,nb_r=AY,b_fb=i)
def LA(M,segs):return L.Ly(__import__(__name__),M,segs)
def Mb(s):global SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;B=Q(SIEVE_HIT=SIEVE_HIT,SCAN=SCAN,ZERO=ZERO,PAIR_SETUP=PAIR_SETUP,IDEAL=IDEAL,FIX_LLL=FIX_LLL,OMEGA_BITS=OMEGA_BITS);A=s if isinstance(s,Q)else{A:(Iy if A in s else _X)[A]for A in Iy};SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS=A[Ak],A['SCAN'],A['ZERO'],A[Aj],A[_C],A[Ai],A[Ah];return B
def Kx(M,path,bare):
	U='desc_apply_neg';V='emit9_step1';X=bare;import re;j=re.compile('^\\s+[a-z][a-z0-9.]*\\b');A={};I=H;J=1
	for Y in Aw.ko(path):
		T=Y.strip()
		if T.startswith('//@seg'):I=T.split()[1];A.setdefault(I,0);J=1;continue
		if T.startswith('//@end'):I=H;J=1;continue
		B=Y.split('//',1)[0].rstrip()
		if I is H or not B.strip()or B.endswith(':'):continue
		if B.strip().startswith('.rept'):J=P(B.strip().split()[1]);continue
		if B.strip().startswith('.endr'):J=1;continue
		if B.strip().startswith('.'):continue
		if j.match(B):A[I]+=J
	Z,a,b=A.get('desc_zero16',-1),A.get('desc_scan8_u8',-1),A.get('desc_sieve_hit8',-1)/8.;k=A.get(V,-1)+1.272+max(0,A.get(U,-1)-1);c=Z>0 and a>0 and Z/1024.<=ZERO and a/256.<=SCAN;l=b>0 and A.get(V,-1)==6 and A.get(U,-1)==2 and b+M.C_LAT_APPLY<=SIEVE_HIT and k<=9.<=SIEVE_HIT;d=E(N(A[1])for A in M.load_data()[A1][AH]);m=6.*d*45.*mul_L(E(4,ceil(d/64.)));n=m<IDEAL;o=X[AR]+10500000<=PAIR_SETUP;t=X[AQ]<=FIX_LLL;R=1<<K(OMEGA_BITS,24);L=bytearray([1])*(R+1);L[0]=L[1]=0
	for F in C(2,S.isqrt(R)+1):
		if L[F]:L[F*F::F]=bytes(D(C(F*F,R+1,F)))
	O=R+1
	while any(O%A==0 for A in C(2,S.isqrt(O)+1)):O+=1
	def u(nb):
		A=0;B=O
		while B<1<<nb:B*=O;A+=1
		return A
	h=Q(Al);x=OMEGA_BITS<=24 and G(L)<=BL and D(h)>=40 and W(B>=u(A[1])for(A,B)in h.items());y=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and AN==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=AO);return Q(ok=q(c and l and n and o and t and x and y),scan_zero=Q(ok=q(c),scan=SCAN,zero=ZERO))
def Jh(desc_data,rmax=117):
	M=desc_data;B=rmax;from math import sumprod as X,pi as Y;A=B*B;I=[0]*(A+1);E=0
	while E*E<=A:I[E*E]+=1 if E==0 else 2;E+=1
	N=[A for(A,B)in d(I)if B];J=[0]*(A+1)
	for F in N:
		for K in N:
			if F+K>A:break
			J[F+K]+=I[F]*I[K]
	def O(a,b):B=lambda a:P.from_bytes(b''.join(A.to_bytes(5,n)for A in a),n);D=(B(a)*B(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),n);return[P.from_bytes(D[5*A:5*A+5],n)for A in C(A+1)]
	R=O(O(J,J),J);L=[0]*(A+1);S=0
	for F in C(A+1):S+=R[F];L[F]=S
	T={A:(X(R[:A*A+1],L[A*A::-1])-1)//2 for A in C(2,B+1)};G={P(A):B for(A,B)in M[As].items()};H=a(A for A in G if 2<=A<=B);Z=W(G[A]==T[A]for A in H);U=a({A[7]for A in M[AH]});b=W(type(A)is P and A in G and 2<=A<=B for A in U);V=Q(G);V[H[D(H)//2]]+=1;c=not W(V[A]==T[A]for A in H);e=W(L[A*A]<=Y**3/6.*(A+sqrt(6.)/2.)**6 for A in C(2,B+1));return Q(ok=Z and b and c and e and D(H)>=D(U),rmax=B,unchecked_keys_above_rmax=[A for A in a(G)if A>B])
def Kb(desc,desc_data):
	A=desc_data;import fd_bounds as B,desc_w2 as C,sys as D
	def E(LB,Aj):return M((LB+A*Aj,B)for(A,B)in C.boot_gates(D.modules[__name__],A))
	return B.JH(desc,A,E)