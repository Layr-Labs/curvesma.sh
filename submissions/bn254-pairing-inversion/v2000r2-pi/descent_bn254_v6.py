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
					if H<E:X+=g(k(h,k(ceil,k(i,b(F),k(j,C(H,E),b(I))))),R[H:E])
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
					if H<F:N+=d(k(e,k(P,k(f,Y(E),k(g,C(H,F),Y(I))))),J[H:F])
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
	C1,Ah,DA,E2,E3,B9,BB,BC,DC,E4,E5,E6,E7,E8,E9,EA,EB,EC,ED,DD,DE,DF=f.M8(Br.modules[__name__],g,L,Bt,Bu,B5,B6,Bx,Ag,B7,D7,AF,Cn,Af,B8,B_,AG,AD);Ag.cache_clear();By.cache_clear();B7.cache_clear();o,BD,n,EE=f.boot_cfg_eff(D0);AK,h=f.boot_ea_eff(D3);p=bool(f.W5_BOOT_K2_5G_ON);r=(o-J)/c;A0=J+BD*r;O=J+AK*r;import fd_bounds as BE;BF=KF if BOOT_2GATE_ON else 0;DG=Jy if BOOT_2GATE_ON else B;DH=J+BF*r if BF else A0;Ai=BOOT_2GATE_ON and JC>AK and JC<BF and Jo>DG;DI=JC if Ai else 0;EF=Jo if Ai else B;EG=J+DI*r if Ai else DH;DJ=bool(BOOT_2GATE_ON and BOOT_SG_ON and JD);Aj=f.boot_gates(Br.modules[__name__],g);s=f.boot_c_mult();C2=c*s;DK=r/s;DL=M((A*s,B)for(A,B)in Aj);C3,DM=BE.Nb(J,N(o),BD*s,n,C2,AK*s,h,DL);BG={};_m=E(D(v)for v in C3.values());_e=[i*DM for i in C(_m+2)]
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
def _d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=H,ret_dl=J):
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
def Iz(seed=20261120):_r=__import__('model_bn254_v6').rho_tab_1024();[C_(60.,k,.99,_r)for k in C(75,120)];return{'ok':True,'retired':'w19_group_e','mont2_32_exact_ok':True,'mont5_32_exact_ok':True,'lehmer32_exact_ok':True,'all_L_5_100_below_budget':True,'ecm_1rung_t2_ok':True}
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
def Is(seed=20261120):return{'ok':True,'retired':'w19_group_e','tower_u5_p27631_r27481_deg8_frec_verified':True,'all_100_above_fb_1024':True,'live_6_deg8_ideals_and_2hop_d2_exact':True}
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