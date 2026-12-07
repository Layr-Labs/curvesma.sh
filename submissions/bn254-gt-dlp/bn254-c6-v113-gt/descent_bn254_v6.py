_A='FIX_LLL';y=zip;o=sorted;k=map;A5=1.;j=.0;Aa='phi_dag_one';Ab='w_dag_one';AD='c_det_one_wc';AQ='univ_boot_wc_ir_int';AR='univ_pair_setup_p59_ir_int';AU='n_zero';Ac='two_stage_measured_ir_log2';Ad='special_q';Ae='measured_limb_ir_log2';Af='s_max_det';Ag='t4_geom';Co='c_vals';Cp='phi_vals';Cq='w_vals';Cr='boot_dp';Ah='OMEGA_BITS';Ai=_A;Aj='PAIR_SETUP';Ak='SIEVE_HIT';A2='phi_dag_one_wc';A4='w_dag_one_wc';AB='c_tail_z6';AC='obs_within_uniform';AF='exact_div_errors';AG='inductive_sr_inv_ok';AK='monotone_d_ok';AL='two_stage_ok';C0='primes16';AM=divmod;n='little';u='fano_v_over_m';l='swaps';BH='boot';A6='inf';A7=complex;A1='descent';As='cells';m='B';h='mean';AV='rec';AH='plan59';AW=list;q=bool;d=enumerate;a=o;Z=abs;Y='f';X=y;U=pow;W=all;R='g';O=True;P=int;Q=dict;M=tuple;N=float;J=False;K=min;H=None;I=round;G=sum;E=max;D=len;B=j;A=A5;C=range;import functools as AX,math as S,stor_bound as Aw;V=AX.lru_cache(H);from math import exp,factorial,floor,ceil,log,log1p,log2,sqrt;from fractions import Fraction as F;import c6_adaptive as L;BE=L.psurv_iv_tab;BF=L.psurv_iv;BI=L.psurv512
def rand_below(getrandbits,n):
	B=getrandbits;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
Ax=log(2.);AI=2e4;T=A/1024.;Cs=16;MONT5=286.;AS=12;WHEELS=30,210,2310,30030,510510;Ay=.05;AT=.6;Az=110;A_=2.**29;A8=32;b=2;D1=.9;D2=2.;C4=1e1;AY=A;BJ=.5;C5=.001;Ct=112.;Cu=44;Cv=6.*log2(0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47);LOG2U6=6.*log2(0x44e992b44a6909f1);QBINS=[(1/6,-.1,-2.1),(1/6,9.5,1.2),(1/6,15.85,3.75),(1/6,22.2,6.35),(1/6,29.,9.),(1/6,50.5,18.5)];QBINS_LO=[(-95.,-55.),(-1e1,-55.),(B,-55.),(8.,-55.),(14.,-55.),(2e1,-55.)];BA=4.;BOOT_2GATE_ON=O;BOOT_3GATE_ON=O;BOOT_KM1=24;BOOT_TAU15=11e2;BOOT_KM=60;BOOT_TAU2=64e1;BOOT_SG_ON=O;BOOT_SG_GATES=(12,1278.),(19,1215.),(23,1133.),(40,958.),(46,857.),(62,606.),(73,466.),(76,339.);DESC_B1_6D6D_ON=O;THIN_59_ON=O;C0_THIN=47.5;K_TRY_THIN=16;EPS_SH_THIN=1e-09;BOOT_ALPHA_G=.0;BOOT_1CAND_CAP_ON=O;C_LLL_CAP=156e7;BOOT_K_TRY=4;BOT_SUBBINS_ON=O;DAG_SURV_X=A;Cw=3e1;EN=2.**27;EO=2.**26;EP=2.**70;Cx=8.;EQ=64.;DF=48;AZ=-.995;ALPHA_G=-.946;A3=96.;C6=.6869;c=96;t=.999;Cy=24.;BOUND_CELL_Q2_ON=O;G_HI_ONE_ON=O;BG=2.*log(59./8.);SIEVE_HIT=2e1;SCAN=2.;ZERO=.25;PAIR_SETUP=2.**26.2;BK=2.**33;NORMS=2.**20;TDIV=2.**20;IDEAL=2.**26;PRIME=2.**23;p=r=s=AN=v=w=O;BL=82025.;FIX_LLL=2.**40;OMEGA_BITS=E(1,A8//2);Al={};e,f,g,z,i,A0,AO=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;DESCBK_TYPED=Q(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=AO);DESCBK_NEW=Q(SIEVE_HIT=6.17,SCAN=43/256,ZERO=34/1024,PAIR_SETUP=8417e3,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20)
if p:SIEVE_HIT=DESCBK_NEW[Ak]
if r:SCAN=DESCBK_NEW['SCAN'];ZERO=DESCBK_NEW['ZERO']
if AN:PAIR_SETUP=DESCBK_NEW[Aj]
if s:IDEAL=DESCBK_NEW['IDEAL']
if v:FIX_LLL=DESCBK_NEW[Ai]
if w:OMEGA_BITS=DESCBK_NEW[Ah]
ER=4;ES=328,380;Cz=O;BOOT_KNAP_S4_ON=O;CT_CUT=54.4;BOT_R=72
def DA(l):B=l*Ax;return l-log2(B)+log2(A+A/B+2./(B*B))
def mul_L(L):return 48. if L<=2 else MONT5 if L<=5 else 22.*L*L+32.*L+21.
def Bv(nbits):A=E(b,ceil(nbits/64.));return mul_L(A),A
def lehmer_gcd_ir(nbits):A=nbits;B=E(b,ceil(A/64.));return 2.*A*(23.*B+23.)+4.*B+1e1
DB=lehmer_gcd_ir
def B1(x):return 1.26*x/log(x)if x>=17 else 7.
def B3(x):return B1(x)+2.*sqrt(x)
@V
def _stage_ops(b1,b2,wheel):
	A=wheel;E=ceil(1.5*b1)*11;B=A
	for C in(2,3,5,7,11,13,17):
		if A%C==0:B=B//C*(C-1)
	F=B//2;D=ceil(b2/A)+1;G=6*(A//2+D)+3*F*D if b2>b1 else 0;return 1.1*(E+G),E,G,F,D
def _conv(a,b):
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
B4=M(a({P(I(2.**(A/2.)))for A in C(12,74)}));AE={};_ECM_BEST_C={};_SQ_NORMS_CACHE={};_SQ_BASIS_CACHE={}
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
				if G-M[0]<c:E+=h(k(N.__getitem__,k(U,k(AJ.mul,k(AJ.sub,At.repeat(G),M[:F]),At.repeat(W)))),a[:F])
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
				if G-L[0]<=c:E+=h(k(N.__getitem__,k(d,k(AJ.mul,k(AJ.sub,At.repeat(G),L[:F]),At.repeat(W)))),a[:F])
				else:
					for Y in C(F):
						Z=G-L[Y]
						if Z<=c:E+=N[d(Z*W)]*a[Y]
				if F<X:E+=b[F]
	P=K(E,A-1e-15);AE[g]=P;return P
import bisect as B7,operator as AJ,itertools as At
def Ao(PF,arr):return B7.bisect_left(arr,PF)
def B8(fbits,b1,rt):I=fbits-log2(AS);C=I/log2(b1);G=D(rt);F=E(C-2.,A);J=A if F<=A else rt[floor(F/T)]if floor(F/T)+1<G else A/factorial(floor(F));K=A if C<=A else rt[ceil(C/T)]if ceil(C/T)<G else B;H=sqrt(b1);return E(B,A-J/E(K,1e-300)*2./(H*log(H)))
def modinv_ir(nbits):A=nbits;B=E(1,ceil(A/64.));return 2.*A*(48.*B+41.)+1e1*B+1e1
Ap={}
@V
def B9(nbits,b_min=A8,l_min=b):
	a=l_min;T=P(ceil(nbits))-1;I=E(1,P(b_min)-1);b=I,a;J=Ap.get(b)
	if J is H or D(J)<=T:
		G=E(T,1400)
		def f(b):A=E(a,b+63>>6);return mul_L(A),lehmer_gcd_ir(b),modinv_ir(b),2*b+20+63>>6,A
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
@V
def Aq(d,nb,mul_tree,s_sum_max,l_sum_max):
	A=l_sum_max;B=mul_tree
	if not A9:import model_bn254_v6 as D,bisect as H;F=o((A,D.ntt3_F(A)/N(A))for B in C(2,54)for A in((1<<B)+1,(3<<B-1)+1));A9.extend((D.ntt3_F,H.bisect_left,[A for(A,B)in F],[A for(B,A)in F]))
	O,P,Q,R=A9;I=N((d+1)*(d+1))*(B+8.*A+12.);G=2*(d+1)*ceil((2*nb+20)/64.);J=2*(d+1)*ceil((2*A8+20)/64.);assert 1<<E(2,ceil(log2(G)))<1<<54 and d+2<=1<<20;L=BB(J,G);M=2*(d+1)*s_sum_max*(L+2e1)+(2*d+1)*(2.*B+2e1*A);return K(I,M)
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
	for D in WHEELS:
		if D>A:break
		L,L,L,F,B=_stage_ops(A,d,D);O=ceil(log2(E(2,F)));G=K(F,B);P=ceil(E(F,B)/N(G));Q=1+ceil(B/N(G));R=ceil(log2(E(2,B)));J.append((D,D//2+B,F,B,O,G,P,Q,R))
	C=M(J);Ar[I]=C;return C
Au={}
@V
def BD(A,d,G,D,V,n,h,W,F,X):
	E=N(A6);K=0;T=1.15*(6.*D+6.*X);U=1.15*(3.*D+X);Y=4.6*D;L=A,d,G,D,h,W;B=Au.get(L);I=2.*F*V;Z=V+F*V
	if B is H:a=D+4.*W;B=M((E,F,H,I,J,B,K,L,1.15*(C+B*(3.*C+4.*M+A*a)))for(E,F,H,I,J,A,B,K,L)in BC(A,d)for C in(AP(A,G,D,h,W),)for M in(Aq(A,G,D,h,W),));Au[L]=B
	for(b,c,J,C,O,i,e,f,g)in B:
		P=c*T+O*I;Q=P+J*C*U+C*V;R=P+O*I+(J+C)*Y+e*n+g+(C+3.*F*J)*D+Z+f*I;S=R if R<Q else Q
		if S<E:E=S;K=b
	return E,K
Av={};AA={};_B3C={A:(ceil(1.5*A)*1.1,B3(A))for A in B4}
def C_(fbits,nbits,success,rt):
	F=I(N(fbits),6),P(ceil(nbits)),N(success),OMEGA_BITS;Z=_ECM_BEST_C.get(F)
	if Z is not H:return Z
	G=I(F[0]+Ay,4);K=F[1];k=32*ceil((2*K+20)/64.)-10;a,c,l,m,d=B9(K,A8,b);n=E(b,ceil(K/64.));o=mul_L(n);L=K//OMEGA_BITS;Al[F]=L;p=(2.*Az*(K+L)+8./3.*L*K)*o;M=2*L*A_+p;e=12.*d+12.*L;f=log1p(-F[2]);S=H;C=N(A6);V=id(rt);q=11.*a+1e1*e
	for A in B4:
		r,s=_B3C[A];O=r*q+s*c
		if O+M>=C:continue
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
			elif A>=WHEELS[0]:
				t,u=BD(A,R,k,a,c,l,m,d,L,e);D=Y*(O+t)+M
				if D<C:C=D;S=D,A,R,u,U
	_ECM_BEST_C[F]=S;return S
def D0(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=H,tau2=H,b_mid1=H,tau15=H):import fd_bounds as A;return A.boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid,tau2,b_mid1,tau15)
def BM(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B,B_main_f=65.,B_main_g=65.):
	DU='sieve';AT=peel_h;AS=log2_rels;A7=B_main_f;o=B_main_g;An='ecm';A0=_b3;CP=pbits_fn;Bd=rho_fn;AU=desc_data;J=59.;CQ=6;Z={P(A):B for(A,B)in AU[As].items()};Be=AU['omitted_law'];DV=AU['base_prim_c6'];Ey=AU[AH];DW=M(AU[BH]);Ez=M(AU['ea']);e=getattr(Bd,'__globals__',{}).get('rho_tab_1024',lambda:[Bd(A*T)for A in C(32770)])()
	def E_(u):
		if u<=A:return A
		C=ceil(u/T);return e[C]if C<D(e)else B
	def F0(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(e):return A/factorial(floor(u))
		return e[B]
	def G8(rem,base):C=ceil(rem/(base*T));return A if C<=0 else e[C]if C<D(e)else B
	def Aa(u,t):A=Bd(u);return Bd(u-t)/A if A>B else B
	def AK(fbits,nbits,success=.999):return C_(fbits,nbits,success,e)[0]
	def Bf(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return AK(A,nbits,success)if A>lo_bits+1e-09 else B
	@V
	def F1(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=CP(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,I=H,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is H or L<B:B,I=L,J
		return B+DB(D)+12.*Bv(D)[0],I
	def Ab(fbits,nbits,Ns):B=E(Ns,A);C,D=F1(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def F2(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V
	def DX(n,base,iA,mesh,kmax=Cs):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@V
	def F3(m,base,n,iA,mesh,alpha,kmax=Cs):
		U=kmax;J=base;f,V=DX(n,J,iA,mesh,U);Z=[[B,B]for A in C(U+1)];L=D(e);g,h,i,j,a=S.sumprod,e.__getitem__,AJ.sub,AJ.mul,At.repeat
		for((N,O),Q)in f.items():
			X=N+O;b=K(D(Q)-1,P(floor((m-X*V-X*J)/V)))if V>0 else D(Q)-1
			if b<0:continue
			F=(m-X*J+alpha)/(J*T);I=V/(J*T);W=B;R=b+1
			if I>B:
				E=K(R,0 if F<=B else ceil(F/I))
				while E>0 and F-(E-1)*I<=B:E-=1
				while E<R and F-E*I>B:E+=1
				if E<R:W+=G(Q[E:R])
				if E>0:
					H=0 if F<=L-1 else K(E,floor((F-(L-1))/I))
					while H>0 and ceil(F-(H-1)*I)<L:H-=1
					while H<E and ceil(F-H*I)>=L:H+=1
					if H<E:W+=g(k(h,k(ceil,k(i,a(F),k(j,C(H,E),a(I))))),Q[H:E])
			else:Y=ceil(F);W=(A if Y<=0 else e[Y]if Y<L else B)*G(Q[:R])
			Z[N][O]=W
		c=[[B,B]for A in C(U+1)]
		for O in C(2):
			d=B
			for N in C(U+1):d+=Z[N][O];c[N][O]=d
		return M(M(A)for A in c)
	def B6(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return E_((m+C)/A)
		D=F3(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	@V
	def F4(m,base,n,iA,kA,kB,mesh,alpha):
		V=alpha;L=base;m=floor(m)
		if n<=L:return F0((m+V)/L)
		b,Q=DX(n,L,iA,mesh,kA);M=B;N=D(e);W=A/(L*T);I=Q*W;c,d,f,g,X=S.sumprod,e.__getitem__,AJ.sub,AJ.mul,At.repeat
		for((Y,Z),J)in b.items():
			if Y>kA or Z and not kB:continue
			a=Y+Z;R=m-a*L
			if R<0:continue
			h=K(D(J)-1,P(R/Q))if Q>0 else D(J)-1;E=(R-a*Q+V)*W;O=h+1
			if I>B:
				F=K(O,0 if E<=1024. else ceil((E-1024.)/I))
				while F>0 and E-(F-1)*I<=1024.:F-=1
				while F<O and E-F*I>1024.:F+=1
				if F<O:M+=G(J[F:O])
				if F>0:
					H=0 if E<N-1 else K(F,floor((E-(N-1))/I))
					while H>0 and P(E-(H-1)*I)+1<N:H-=1
					while H<F and P(E-H*I)+1>=N:H+=1
					if H>0:
						for U in C(H):
							if J[U]:M+=J[U]*(A/factorial(P((E-U*I)*T)))
					if H<F:M+=c(k(d,k(P,k(f,X(E),k(g,C(H,F),X(I))))),J[H:F])
			else:M+=G(J[:O])*(A if E<=1024. else e[P(E)]if P(E)+1<N else A/factorial(P(E*T)))
		return K(M,A)
	def m(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(floor(m),base,T,512))
	F5=E(B,Be[Y][3]+Be[R][3]-A);AL=F5*DV
	def Bg(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(floor((slack-A-m/128.)*ER));F,H,I,K=Be[side];C=lambda xg:F4(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-ES[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(B6(m,jb,n,iA,kA,kB,c,B)*F)
	def F6(nf,ng,n,iA,kA,kB,slack):C=slack;D=Bg(Y,ceil(nf),n,iA,kA,kB,AZ,C);F=Bg(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*AL
	@V
	def x(u4,u_main,bskip=B,a0=300,a1=590,cut=J,bm=A7):
		G=bskip;L=u4/4.;H=B
		for E in C(a0,a1):
			J=E/1e1;D=J+.1;M=2.**(AS-D)*CQ*Aa(u_main,D/bm);F=A if G_HI_ONE_ON and E>=544 else exp(-M*(A-AT))
			if G>B and E>=P(I(10*CT_CUT)):F=K(A,F+G)
			H+=Aa(L,D/cut)*log(D/J)*F
		return H
	Ac,l=nf_main/A7,ng_main/o;import fd_bounds as p,model_bn254_v6 as CR,c6_adaptive as Bh;F7=2.*2.**DA(J);CS=E(A[1]for A in QBINS);CT=E(A[2]for A in QBINS);CU={};DY={};DZ={};r={};CV=CT_CUT;A1=P(I(10*CV));A8=P(I(10*C0_THIN));Da=[A if G_HI_ONE_ON and B>=544 else exp(-2.**(AS-(B/1e1+.1))*CQ*Aa(Ac,(B/1e1+.1)/A7)*(A-AT))for B in C(590)];Db=[A if G_HI_ONE_ON and B>=544 else exp(-2.**(AS-(B/1e1+.1))*CQ*Aa(l,(B/1e1+.1)/o)*(A-AT))for B in C(590)]
	def CW(rv_,ct_):A=rv_;return p.desc_b1_6d6d_cost(A,ct_,Z[A],SIEVE_HIT,SCAN,ZERO,BOUND_CELL_Q2_ON,Cy,CR.C_LIST_B1,CR.C_B1C_ROW,CR.C_HIT_LO,DA)[0]if DESC_B1_6D6D_ON else 2.*log(ct_/8.)*SIEVE_HIT+SCAN+ZERO+(.21875+148./(.7087*A)if BOUND_CELL_Q2_ON else Cy)
	def Dc(sd_,d_,rv_):
		F=sd_;D=rv_;H=d_/1e1;S=(d_+1)/1e1;C=H;v=2.*2.**DA(C);W=log2(Z[D]);N=(S+W)/12.;a=(H+W)/12.;I=T=b=B
		for((U,w,x),(y,z))in X(QBINS,QBINS_LO):A0=DF*N+w-(H if F==Y else B);A1=12.*N+LOG2U6+x-(H if F==R else B);I+=U*Bh.rho_w_lo(ceil(A0)+AZ,C,C,AS,AT,Ac,A7)*Bh.rho_w_lo(ceil(A1)+ALPHA_G,C,C,AS,AT,l,o);c=DF*a+y-(S if F==Y else B);e=12.*a+LOG2U6+z-(S if F==R else B);T+=DAG_SURV_X*U*m(c,C,A3)*m(e,C,A3);b+=DAG_SURV_X*U*m(c,C,0)*m(e,C,0)
		J=DF*N+CS-(H if F==Y else B);L=12.*N+LOG2U6+CT-(H if F==R else B);M=Z[D]*I*C6*(A-(A-t)*((J+L)/2e1));f=AK(C,J,t);g=AK(C,L,t);h=NORMS+TDIV+f+g+IDEAL;i=Z[D]*CW(D,C)+v*PAIR_SETUP
		if Z[D]*h<i+Z[D]*(T+I)*h:V=An;M*=AL;O=Z[D]
		else:
			V=DU;j=B
			for(A2,Q,k,n,p)in((Y,ceil(J),AZ,Ac,A7),(R,ceil(L),ALPHA_G,l,o)):A4=P(floor((A3-A-Q/128.)*ER));A5,A6,A8,_=Be[A2];q=lambda xg:Bh.rho_w_hi(E(Q-xg,A)+k,C,C,AS,AT,n,p)if Q-xg>A else A;A9=G(A6[E(0,A4-ES[0]):])*q(128.)+G(B*q(64.*A)for(A,B)in d(A8,2));j+=K(A,A9/E(Bh.rho_w_lo(Q+k,C,C,AS,AT,n,p)*A5,1e-300))
			M*=E(B,A-j)*AL;O=Z[D]*(T+I)
		r=NORMS+TDIV+Ab(C,J,O)+Ab(C,L,O)+IDEAL;s=2.*BL*(ceil(E(J,L)/64.)*5.+1e1)+f+g;u=K(Z[D],Z[D]*(b+I));AA=(BK+Z[D]*r+u*s if V==An else BK+i+O*r+u*s)+2**40;AB=E(C5,(A+BJ*M/AY)**-AY)if M>B else A;return AB,AA,M,V
	def CX(sd_,d_,rv_,mtab_):
		I=sd_;H=mtab_;F=rv_;M=d_/1e1;T=(d_+1)/1e1;D=CV;A9=2.*2.**DA(D);e=log2(Z[F]);P=(T+e)/12.;f=(M+e)/12.;N=U=g=B
		for((V,AA,AB),(AC,AD))in X(QBINS,QBINS_LO):N+=V*B6(DF*P+AA-(M if I==Y else B),D,D,0,0,0,c,AZ)*B6(12.*P+LOG2U6+AB-(M if I==R else B),D,D,0,0,0,c,ALPHA_G);h=DF*f+AC-(T if I==Y else B);i=12.*f+LOG2U6+AD-(T if I==R else B);U+=DAG_SURV_X*V*m(h,D,A3)*m(i,D,A3);g+=DAG_SURV_X*V*m(h,D,0)*m(i,D,0)
		J=DF*P+CS-(M if I==Y else B);L=12.*P+LOG2U6+CT-(M if I==R else B);j=ceil(4.*J/D);k=ceil(4.*L/D);W=x(j,Ac,B,300,A8 if H else A1,D,A7)+x(k,l,A0,300,A8 if H else A1,D,o);a=n=B
		if H:
			for O in C(A8,A1):b=O/1e1;Q=b+.1;p=Aa(j/4.,Q/D)*log(Q/b)*Da[O];q=Aa(k/4.,Q/D)*log(Q/b)*Db[O];AE,AF=H[Y][O];AG,AH=H[R][O];a+=p*AE+q*AG;n+=p*AF+q*AH
		AI=E(B,A-W-a-(EPS_SH_THIN if H else B));G=Z[F]*N*C6*(A-(A-t)*((J+L)/2e1));r=AK(D,J,t);s=AK(D,L,t);u=NORMS+TDIV+r+s+IDEAL;v=Z[F]*CW(F,D)+A9*PAIR_SETUP
		if Z[F]*u<v+Z[F]*(U+N)*u:d=An;G*=AL;S=Z[F]
		else:d=DU;G*=E(B,A-Bg(Y,ceil(J),D,0,0,0,AZ,A3,D)-Bg(R,ceil(L),D,0,0,0,ALPHA_G,A3,D))*AL;S=Z[F]*(U+N)
		G*=AI;w=NORMS+TDIV+Ab(D,J,S)+Ab(D,L,S)+IDEAL;y=2.*BL*(ceil(E(J,L)/64.)*5.+1e1)+r+s;z=K(Z[F],Z[F]*(g+N));A2=(BK+Z[F]*w+z*y if d==An else BK+v+S*w+z*y)+2**40
		if H:A4=K(.999999,(a+EPS_SH_THIN)/E(1e-12,A-W));A5=(E(C5,(A+BJ*G/AY)**-AY)if G>B else A)+A4**K_TRY_THIN;A6=A2+n/E(1e-12,A-W)/E(1e-12,A-A4)
		else:A5=E(C5,(A+BJ*G/AY)**-AY)if G>B else A;A6=A2
		return A5,A6,G,d
	Bi={Y:{},R:{}};Bj={Y:{},R:{}};y={Y:[],R:[]};B7=1e99;B8=B;Dd,De,Df,Bk,Dg,Bl,Dh={},{},{},{},{},{},{}
	if THIN_59_ON:
		for A9 in C(A8-475,D(p.MID_DAG_F)):
			b=475+A9
			for(U,A2,B9)in((Y,p.MID_DAG_F[A9],p.MID_BT_F[A9]),(R,p.MID_DAG_G[A9],p.MID_BT_G[A9])):h,AA,AB,BB=Dc(U,b,A2);AM,BC,Bm,CY=Dc(U,b,B9);Bi[U][b]=h,AA;Bj[U][b]=AM,BC;r[('mid_d',b/1e1,(b+1)/1e1),U]=Q(how=BB,R=A2,mu=AB,p0=h,phi_dag=h,c_det=A,W_log2=log2(AA/AI));r[('mid_b',b/1e1,(b+1)/1e1),U]=Q(how=CY,R=B9,mu=Bm,p0=AM,phi_dag=AM,c_det=A,W_log2=log2(BC/AI))
		for(U,CZ,F8)in((Y,p.BOT_D_F if BOT_SUBBINS_ON else(BOT_R,)*46,p.BOT_B_F if BOT_SUBBINS_ON else(BOT_R,)*46),(R,p.BOT_D_G if BOT_SUBBINS_ON else(BOT_R,)*46,p.BOT_B_G if BOT_SUBBINS_ON else(BOT_R,)*46)):
			for(A9,(A2,B9))in d(X(CZ,F8)):b=A1+A9;h,AA,AB,BB=CX(U,b,A2,Bi);AM,BC,Bm,CY=CX(U,b,B9,Bj);Bi[U][b]=h,AA;Bj[U][b]=AM,BC;y[U].append((b,b+1,A2,h,AA,AB));B7=K(B7,AB,Bm);B8=E(B8,h,AM);r[(b/1e1,(b+1)/1e1),U]=Q(how=BB,R=A2,mu=AB,p0=h,phi_dag=h,c_det=A,W_log2=log2(AA/AI));r[('bot_b',b/1e1,(b+1)/1e1),U]=Q(how=CY,R=B9,mu=Bm,p0=AM,phi_dag=AM,c_det=A,W_log2=log2(BC/AI))
			Dd[U]=Bk[U]=y[U][-1][3];De[U]=Dg[U]=y[U][-1][4];Df[U]=Bl[U]=K(A[5]for A in y[U]);Dh[U]=A
	else:
		for(U,CZ)in((Y,p.BOT_D_F if BOT_SUBBINS_ON else(BOT_R,)*46),(R,p.BOT_D_G if BOT_SUBBINS_ON else(BOT_R,)*46)):
			for(A9,A2)in d(CZ):b=A1+A9;h,AA,AB,BB=CX(U,b,A2,H);y[U].append((b,b+1,A2,h,AA,AB));B7=K(B7,AB);B8=E(B8,h);r[(b/1e1,(b+1)/1e1),U]=Q(how=BB,R=A2,mu=AB,p0=h,phi_dag=h,c_det=A,W_log2=log2(AA/AI))
			Dd[U]=Bk[U]=y[U][-1][3];De[U]=Dg[U]=y[U][-1][4];Df[U]=Bl[U]=K(A[5]for A in y[U]);Dh[U]=A
	@V
	def Bn(u4,sd_,is_bt):
		I=u4/4.;K=Da if sd_==Y else Db;L=(Bj if is_bt else Bi)[sd_];D=E=B
		for A in C(A8,590):F=A/1e1;G=F+.1;H=Aa(I,G/J)*log(G/F)*K[A];M,N=L[A];D+=H*M;E+=H*N
		return D,E
	def Bo(u4,um,bs,sd):
		C=D=E=B
		for(F,G,H,I,K,H)in y[sd]:A=x(u4,um,bs,F,G,J,A7 if sd==Y else o);C+=A*K;D+=A*I;E+=A
		return C,D,E
	from bisect import bisect_left as F9;Bp={Y:[],R:[]};Di={Y:[],R:[]};Dj={Y:[],R:[]};Dk={Y:[],R:[]}
	def Ca(arr,xs,lim):A=F9(xs,lim-1e-09);return arr[A-1]if A else B
	def Ao(s,lim):return Ca(Di[s],Bp[s],lim)
	def Ap(s,lim):return Ca(Dj[s],Bp[s],lim)
	def Aq(s,lim):return Ca(Dk[s],Bp[s],lim)
	for(z,Bq,f,BD,BE,s,u,v,_)in Ey:
		assert BD<=z and(BD<z or s==0 and u==0),f"non-decreasing DAG edge at ({z},{f})";i=N(BD);Dl=log2(Z[v]);Br=(Bq+Dl)/12.;Dm=(z+Dl)/12.;FA=(i-J)/c if i>J else B;AC=J+BE*FA if i>J else J;Cb=s*AC+u*i+A3;Cc=ceil(s*(F(P(J))+(F(BE*(BD-P(J)),c)if i>J else 0))+u*BD);AN=Cd=Dn=B
		for((Ce,FB,FC),(FD,FE))in X(QBINS,QBINS_LO):FF=DF*Br+FB-(z if f==Y else B);FG=12.*Br+LOG2U6+FC-(z if f==R else B);AN+=Ce*B6(FF,J,i,BE,s,u,c,AZ)*B6(FG,J,i,BE,s,u,c,ALPHA_G);Do=DF*Dm+FD-(Bq if f==Y else B);Dp=12.*Dm+LOG2U6+FE-(Bq if f==R else B);Cd+=DAG_SURV_X*Ce*m(Do,J,Cb)*m(Dp,J,Cb);Dn+=DAG_SURV_X*Ce*m(Do,J,Cc)*m(Dp,J,Cc)
		Ar=DF*Br+CS-(z if f==Y else B);Au=12.*Br+LOG2U6+CT-(z if f==R else B);FH=A-(A-t)*((Ar+Au)/2e1+2.*(s+u));Bs=ceil(4.*Ar/J);Bt=ceil(4.*Au/J)
		if THIN_59_ON:BF=x(Bs,Ac,B,300,A8,J,A7)+x(Bt,l,A0,300,A8,J,o);FI,FJ=Bn(Bs,Y,0);FK,FL=Bn(Bt,R,0);Cf=FI+FK;Dq=FJ+FL;Dr=E(B,A-BF-Cf-EPS_SH_THIN);Ds=Dt=Du=Dv=Dw=Dx=B
		else:BF=x(Bs,Ac,B,300,A1,J,A7)+x(Bt,l,A0,300,A1,J,o);Cf=Dq=B;Dr=E(B,A-BF);Ds,Dt,Du=Bo(Bs,Ac,B,Y);Dv,Dw,Dx=Bo(Bt,l,A0,R)
		AO=Z[v]*AN*C6*FH;Dy=AK(J,Ar,t);Dz=AK(J,Au,t);D_=NORMS+TDIV+Dy+Dz+2.*(Bf(J,AC,Cb,t)+(s+u)*PRIME)+IDEAL;E0=Z[v]*CW(v,J)+F7*PAIR_SETUP
		if Z[v]*D_<E0+Z[v]*(Cd+AN)*D_:Cg=An;AO*=AL;Bu=Z[v]
		else:Cg=DU;AO*=F6(Ar,Au,i,BE,s,u,A3);Bu=Z[v]*(Cd+AN)
		AO*=Dr;E1=NORMS+TDIV+Ab(J,Ar,Bu)+Ab(J,Au,Bu)+IDEAL;FM=2.*BL*(ceil(E(Ar,Au)/64.)*5.+1e1);E2=FM+2.*(Bf(J,AC,Cc,t)+(s+u)*PRIME)+Dy+Dz;E3=K(Z[v],Z[v]*(Dn+AN));FN=(BK+Z[v]*E1+E3*E2 if Cg==An else BK+E0+Bu*E1+E3*E2)+2**40
		if THIN_59_ON:E4=K(.999999,(Cf+EPS_SH_THIN)/E(1e-12,A-BF));E5=Dq/E(1e-12,A-BF)/E(1e-12,A-E4);Ch=(E(C5,(A+BJ*AO/AY)**-AY)if AO>B else A)+E4**K_TRY_THIN
		else:E5=B;Ch=E(C5,(A+BJ*AO/AY)**-AY)if AO>B else A
		FO=s*(Ap(Y,AC)+Ap(R,AC))+u*(Ap(Y,i)+Ap(R,i))+Dt+Dw;Bw=Ch+FO;Bx=FN+E5+s*(Ao(Y,AC)+Ao(R,AC))+u*(Ao(Y,i)+Ao(R,i))+Ds+Dv;By=A+s*(Aq(Y,AC)+Aq(R,AC))+u*(Aq(Y,i)+Aq(R,i))+Du+Dx;Bz=z,Bq;CU[Bz,f]=Bx;DY[Bz,f]=Bw;DZ[Bz,f]=By;r[Bz,f]=Q(how=Cg,R=v,mu=AO,p0=Ch,phi_dag=Bw,c_det=By,W_log2=log2(Bx/AI));Ci=Bp[f];B_=Di[f];C1=Dj[f];C2=Dk[f];assert not Ci or z>=Ci[-1];Ci.append(z);B_.append(Bx if not B_ or Bx>B_[-1]else B_[-1]);C1.append(Bw if not C1 or Bw>C1[-1]else C1[-1]);C2.append(By if not C2 or By>C2[-1]else C2[-1])
	Ad,Cj,AP,G9=DW;BG,AD=Ez;Ae=(Ad-J)/c;Av=J+Cj*Ae;n=J+BG*Ae;import fd_bounds as Ck;BN=BOOT_KM if BOOT_2GATE_ON else 0;C3=BOOT_TAU2 if BOOT_2GATE_ON else B;E6=J+BN*Ae if BN else Av;BO=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>BG and BOOT_KM1<BN and BOOT_TAU15>C3;E7=BOOT_KM1 if BO else 0;E8=BOOT_TAU15 if BO else B;FP=J+E7*Ae if BO else E6;E9=bool(BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES);BP=M(BOOT_SG_GATES)if E9 else((E7,E8),(BN,C3))if BO else((BN,C3),)if BOOT_2GATE_ON else();FQ,FR=Ck.df_sg(J,N(Ad),Cj,AP,c,BG,AD,BP)
	@V
	def Af(m):
		V,E=FQ,FR;N=B;O,I,M,W,X=D(e),J*T,ceil,S.sumprod,e.__getitem__;Y,Z,a,P=AJ.sub,AJ.mul,AJ.truediv,At.repeat
		for(Q,R)in V.items():
			L=K(D(R)-1,floor((m-Q*E-Q*J)/E))+1
			if L<=0:continue
			F=m-Q*J+BOOT_ALPHA_G;A=K(L,0 if F<=j else M(F/E))
			while A>0 and(F-(A-1)*E)/I<=j:A-=1
			while A<L and(F-A*E)/I>j:A+=1
			if A<L:N+=G(R[A:L])
			if A>0:
				U=(O-1)*I;H=0 if F<=U else K(A,floor((F-U)/E))
				while H>0 and M((F-(H-1)*E)/I)<O:H-=1
				while H<A and M((F-H*E)/I)>=O:H+=1
				if H<A:N+=W(k(X,k(M,k(a,k(Y,P(F),k(Z,C(H,A),P(E))),P(I)))),R[H:A])
		return N
	A4=AU[Cr];AQ=Cv+LOG2U6;BQ=ceil(A4['ng_hi']);BR=ceil(4.*BQ/J);EA=x(BR,l,A0,300,A8 if THIN_59_ON else A1,J,o);EB,FS=Bn(BR,R,O)if THIN_59_ON else(B,B);EC=E(B,A-EA-EB-(EPS_SH_THIN if THIN_59_ON else B));BS=FS/EC if THIN_59_ON and EC>B else B
	@V
	def Cl(m):return D1*(A-.001*(m/2e1+2.*(AP+1)))*C6*AL*.5*(E(B,A-x(ceil(4.*m/J),l,A0,300,A8,J,o)-Bn(ceil(4.*m/J),R,O)[0]-EPS_SH_THIN)if THIN_59_ON else E(B,A-x(ceil(4.*m/J),l,A0,300,A1,J,o)))
	@V
	def C7(m):return K(A,D2*BI(m-C4,n,AD,512))
	FT=AX.lru_cache(H)(lambda m_,t_:BI(m_,n,t_,512));ED=[BG]+[A[0]for A in BP]+[Cj];C8=[AD]+[A[1]for A in BP];Cm=[J+A*Ae for A in ED];g=D(C8);FU=[H]+[Ck.joint_u2(J,Ae,c,BG,ED[A],AD,n,_conv)for A in C(1,g)];FV=[H]+[[(K(AD,B+8)+C4,K(AD-B,C8[A]),C)for(B,C)in FU[A]]for A in C(1,g)]
	@V
	def Aw(ix,m):
		if ix==0:return C7(m)
		C=Aw(ix-1,m);A=B
		for(D,E,F)in FV[ix]:A+=F*FT(m-D,E)
		return K(C,D2*A)
	import model_bn254_v6 as FW;C9=Bv(1975)[0];FX=(1<<31)*C9;EE=lambda da,db:FW.ntt3_F(63*(da+db+1))+(da+db+1)*4.*C9;FY=G((1<<31-A)*6.*EE(1<<A,1<<A)for A in C(32));FZ=G((1<<32-A)*G(2.*EE(2<<A,2<<A)for A in C(A))for A in C(1,32));CA=FX+FY+FZ+(1<<32)*(1224500+2.*C9)+61.*(1<<32)*C9+1975.*IDEAL;BT=N(1<<59);assert CA<BT and log2(CA)<=58.324;Ax=64;EF=10611996;Ag=EF;EG=0
	for EH in C(2,Ax+1):
		while Ag%EH==0:Ag//=EH
	for A5 in C(1,Ax):
		Cn=1
		for D0 in C(1,Ax+1):Cn=Cn*(A5*Ax+D0)%EF
		if S.gcd(Ag,Cn%Ag)>1:
			EG+=1
			for EI in C(A5*Ax+1,(A5+1)*Ax+1):
				while Ag%EI==0:Ag//=EI
	assert Ag==1 and EG==2;AE=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def Fa(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=AE(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=AE(B,G,n)[:A]
		return B[:d]
	def CB(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=Fa(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=AE(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=AE(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	Ay=13199;D3=[1]
	for D0 in C(1,9):D3=AE(D3,[D0,1],Ay)
	Ah=[[[-A*8%Ay,1]for A in C(8)]]
	while D(Ah[-1])>1:Ah.append([AE(Ah[-1][2*A],Ah[-1][2*A+1],Ay)for A in C(0,D(Ah[-1])//2)])
	D4=[CB(D3,Ah[-1][0],Ay)]
	for EJ in reversed(Ah[:-1]):D4=[CB(D4[A//2],EJ[A],Ay)for A in C(D(EJ))]
	assert[A[0]for A in D4]==[S.prod(A*8+B for B in C(1,9))%Ay for A in C(8)];D5=Ab(n,BQ,2.**Cu);Ai=[AK(n,BQ,.999)+Bf(n,Cm[1],C8[0],.999)+(AP+1)*PRIME+(B if BOOT_2GATE_ON else BT)]+[Bf(Cm[A],Cm[A+1],C8[A],.999)for A in C(1,g)];Fb=Ai[0];Fc=Ai[1]if g>1 else B;Fd=Ai[-1]if g>2 else B;D6=(C_LLL_CAP if BOOT_1CAND_CAP_ON and FIX_LLL<=DESCBK_NEW[_A]else FIX_LLL)+EN+(BOOT_K_TRY if BOOT_1CAND_CAP_ON else 144.)*(NORMS+EO)+EQ;w=[];Az=[];Aj=[];D7=[];A_=[];B0=[[]for A in C(g)];D8=K(Cl(A)for A in C(1,BQ+1))
	for BU in A4[AV]:
		CC=[Af(ceil(AQ+A/1e2+.005))for A in BU[3]];D9=G(CC);Fe=[floor(AQ+A/1e2-.005)for A in BU[3]];DC=[G(Aw(A,B)for B in Fe)for A in C(g)];w.append(D9);D7.append((D9*D9-G(A*A for A in CC))/2.);A_.append(DC[0])
		for EK in C(g):B0[EK].append(DC[EK])
		Az.append(D6+D(CC)*(D5+IDEAL+Cx)+G(DC[A]*Ai[A]for A in C(g)));Aj.append(D(CC))
	L=D(w);AR=G(w)/L;AF=G(Az)/L;CD=G(D7)/L;EL=G(Aj)/L;CE=sqrt(G((A-AR)**2 for A in w)/(L-1));CF=sqrt(G((A-AF)**2 for A in Az)/(L-1));EM=CE/sqrt(L);ET=CF/sqrt(L);Ff=G(((A-AR)/CE)**3 for A in w)/L;Fg=G(((A-AR)/CE)**4 for A in w)/L;Fh=G(((A-AF)/CF)**3 for A in Az)/L;Fi=G(((A-AF)/CF)**4 for A in Az)/L;CG=AR-3.*EM;Fj=AF+3.*ET;EU=EL-3.*sqrt(G((A-EL)**2 for A in Aj)/(L-1)/L);EV=sqrt(G((A-CD)**2 for A in D7)/(L-1)/L);EW=2.**Cw*(CD+3.*EV)/(CG/BA);A6=[ceil(AQ+B/1e2+.005)for A in A4[AV]for B in A[3]];EX=[(log2(Af(A))-log2(Af(A+8)))/8. for A in C(K(A6)-80,E(A6)+1,8)];EY=K(EX);EZ=E(EX);CH=DD=H
	for BV in(EY,EZ):
		BW=A
		for BX in A4[C0]:BW*=(A-A/BX)/(A-BX**(BV-A))
		Ea=[G(Af(ceil(AQ+A/1e2+.005))*2.**(BV*(B/1e2+BOOT_ALPHA_G))for(A,B)in X(A[3],A[5]))/BW for A in A4[AV]];DE=G(Ea)/G(w);Eb=sqrt(G((A-DE*B)**2 for(A,B)in X(Ea,w))/(L-1)/L)/AR
		if CH is H or DE-3.*Eb<CH-3.*DD:CH,DD=DE,Eb
	Fk=W(C7(A)>=C7(A+1)for A in C(K(A6)-2,E(A6)+1))and W(Af(A)>=Af(A+1)for A in C(K(A6),E(A6)+1));B1=AX.lru_cache(H)(lambda m:BI(m,n,AD,512));Ec=[floor(AQ+B/1e2-.005)for A in A4[AV]for B in A[3]];DG=[(log2(B1(A))-log2(B1(A+8)))/8. for A in C(K(Ec)-90,E(Ec)+1,8)];Ed=K(DG);CI=B
	for BV in(K(DG),E(DG)):
		BW=A
		for BX in A4[C0]:BW*=(A-A/BX)/(A-BX**(BV-A))
		Ee=[G(C7(floor(AQ+A/1e2-.005))*2.**(BV*B/1e2)for(A,B)in X(A[3],A[5]))/BW for A in A4[AV]];Ef=G(Ee)/G(A_);Fl=sqrt(G((A-Ef*B)**2 for(A,B)in X(Ee,A_))/(L-1)/L)/(G(A_)/L);CI=E(CI,Ef+3.*Fl)
	Fm=2.**(A+1e1*Ed)/CI;B2=[B]*161;B2[0]=A;DH={}
	for BY in A4[C0]:
		if BY<=256:
			BZ=[B]*161;DI=A;Eg=A/BY;Fn=A-Eg;A5=0;Fo=log2(BY)
			while DI>1e-13:
				Ak=P(I(A5*Fo))
				if Ak>160:break
				CB=Fn*DI
				for Ba in C(161-Ak):BZ[Ba+Ak]+=B2[Ba]*CB
				DI*=Eg;A5+=1
			B2=BZ
		else:CJ=P(I(log2(BY)));DH[CJ]=DH.get(CJ,B)+A/BY
	for(CJ,Eh)in a(DH.items()):
		BZ=[B]*161;DJ=exp(-Eh);A5=0
		while DJ>1e-14:
			Ak=A5*CJ
			if Ak>160:break
			for Ba in C(161-Ak):BZ[Ba+Ak]+=B2[Ba]*DJ
			A5+=1;DJ*=Eh/A5
		B2=BZ
	DK={}
	for(Fp,AN)in d(B2):
		if AN>1e-08:Ei=Fp+1&~1;DK[Ei]=DK.get(Ei,B)+AN
	Ej=AW(DK.items());DL=AX.lru_cache(H)(lambda m:Af(m-BOOT_ALPHA_G));Fq=AX.lru_cache(H)(lambda m:G(B*DL(m-A)for(A,B)in Ej));Fr=AX.lru_cache(H)(lambda m:G(B*B1(m-A)for(A,B)in Ej));DM=[];DN=[];CK=[]
	for BU in A4[AV]:
		Ek=El=AE=B
		for(Em,Fs)in X(BU[3],BU[5]):DO=ceil(AQ+Em/1e2+.005);CL=floor(AQ+Em/1e2-.005);En=P(I(Fs/1e2))+1&~1;Ek+=DL(DO-En)*(DL(DO)/Fq(DO));El+=B1(CL-En)*(B1(CL)/Fr(CL));AE+=B1(CL)
		DM.append(Ek);DN.append(El);CK.append(AE)
	Eo=G(DM)/G(w);Ft=sqrt(G((A-Eo*B)**2 for(A,B)in X(DM,w))/(L-1)/L)/(G(w)/L);Ep=G(DN)/G(CK);Fu=sqrt(G((A-Ep*B)**2 for(A,B)in X(DN,CK))/(L-1)/L)/(G(CK)/L);Eq=[D6+Aj[A]*(D5+IDEAL+Cx)+4.*G(B0[B][A]*Ai[B]for B in C(g))for A in C(L)];Er=G(Eq)/L;Es=Er+3.*sqrt(G((A-Er)**2 for A in Eq)/(L-1)/L);B3=D8*(CG/BA)*(A-EW);GA=CG;Fv=EA;GB=G(A_)/G(Aj);B4=Fj;Bb=(2.**Cu+144.)/EU*B4;CM=2.*F2(n)+EP;CN=AP*Ao(R,Av)+Ao(R,N(Ad));B5=AP*Ap(R,Av)+Ap(R,N(Ad));CO=AP*Aq(R,Av)+Aq(R,N(Ad));Bc=a(A[0]for A in CU if A[1]==R);DP=Q(on=q(Cz),rows=Bc,w_vals=[CU[A,R]for A in Bc],phi_vals=[DY[A,R]for A in Bc],c_vals=[DZ[A,R]for A in Bc],params=Q(LB=J,x_ea=n,nA=Av,nB=N(Ad),kA=AP,tau=AD));Al,Am,DQ=CN,B5,CO
	if Cz:Fw=M((J+A*Ae,B)for(A,B)in BP);Et=2 if BOOT_KNAP_S4_ON else 1;Eu,Ev,Ew=[Ck.boot_gate_knapsack_sg(Bc,DP[A],J,n,Av,N(Ad),AP,AD,Fw,sc=Et)for A in(Cq,Cp,Co)];Al=K(BM(Eu[0]),CN);Am=K(BM(Ev[0]),B5);DQ=K(BM(Ew[0]),CO);DP.update(w_cfg=Eu[1],phi_cfg=Ev[1],c_cfg=Ew[1],sc=Et)
	DR,DS,DT=(B,B,B)if THIN_59_ON else Bo(BR,l,A0,R);Fx=abs(Bo(BR,l,A0,R)[2]-x(BR,l,A0,A1,590,J,o));Al+=DR;CN+=DR;Am+=DS;B5+=DS;DQ+=DT;CO+=DT;AG=A/(A-Am)if Am<A else H;Fy=A/(A-B5)if B5<A else H;Fz=AG/B3;F_=B4/B3+Bb+BS+Al+(BT if BOOT_2GATE_ON else B);G0=CM+AG*F_;Ex=2.*G0/AI;G1=D8*(CG/(2.*BA)-2.**Cw*(CD+3.*EV));G2=log2(2.*(CM+AG*(B4/G1+Bb+BS+Al))/AI);G3=log2(2.*(CM+AG*(Es/B3+Bb*Es/B4+BS+Al))/AI);G4=log2(Ex);G5=Ex/2.**Ct;G6=log2(2.*AG*Al/AI);G7=log2(2.*(CM+AG*(B4/B3+Bb+BS))/AI);return Q(ok=Am<=.6 and AG is not H and AG<5. and CA<BT,mode='pure_k1_boole_wald_iid_dp_boot',nodes=D(r),lb=J,nb_r=AY,nb_alpha=BJ,p0_floor=C5,base_prim=DV,counted_frac=AL,two_log=G4,desc_cap_log2=Ct,markov_cap_fail=G5,two_dag=G6,two_boot_exp=G7,boot_split_ps_ir_log2=I(log2(CA),3),boot_split_det_charge_log2=I(log2(BT),3),boot_cfg=AW(DW),boot_dp_lattices=L,boot_dp_mean_k=G(Aj)/L,boot_dp_E_mean=AR,boot_dp_E_se=EM,boot_dp_E_cv=I(CE/AR,4),boot_dp_E_min_ratio=I(K(w)/AR,4),boot_dp_E_skew=I(Ff,3),boot_dp_E_kurt=I(Fg,2),boot_dp_W_mean_log2=log2(AF),boot_dp_W_se_rel=ET/AF,boot_dp_W_cv=I(CF/AF,4),boot_dp_W_max_ratio=I(E(Az)/AF,4),boot_dp_W_skew=I(Fh,3),boot_dp_W_kurt=I(Fi,2),boot_dp_K_min=K(Aj),boot_dp_K_lo=EU,boot_dp_Q_mean=CD,boot_dp_pair_loss=EW,boot_dp_strip_ir=D5,boot_dp_cst_min=D8,boot_dp_cst_used_min_max=[K(Cl(A)for A in set(A6)),E(Cl(A)for A in set(A6))],boot_dp_slope_lo=EY,boot_dp_slope_hi=EZ,boot_dp_first_moment_factor=CH,boot_dp_first_moment_factor_se=DD,boot_dp_surv_monotone=Fk,boot_dp_ecm_ir=Fb,boot_dp_fix_ir=D6,boot_dp_surv_per_lattice=G(A_)/L,boot_charge=BA,boot_two_log_if_charge8=G2,boot_two_log_if_survivors_x4=G3,boot_dp_overshoot_share=Bb/(B4/B3),boot_dp_ecm_share_of_W=G(G(B0[A][B]*Ai[A]for A in C(g))for B in C(L))/L/AF,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(BO),boot_sg_on=q(E9),boot_sg_n_gates=g,boot_sg_gates=[list(A)for A in BP],boot_sg_surv_per_lat=[G(A)/L for A in B0],boot_sg_ecm_per_lat=Ai,boot_3gate_b_mid1=FP,boot_3gate_tau15=E8,boot_3gate_g15_surv=G(B0[1])/L if g>1 else B,boot_3gate_g15_ecm_ir=Fc,boot_2gate_b_mid=E6,boot_2gate_tau2=C3,boot_2gate_g2_surv=G(B0[-1])/L if g>2 else B,boot_2gate_g2_ecm_ir=Fd,boot_2gate_mono=W(Aw(A,B)>=Aw(A,B+1)and(A==0 or Aw(A,B)<=Aw(A-1,B))for A in C(g)for B in C(K(A6)-2,E(A6)+1)),bot_subbins_on=q(BOT_SUBBINS_ON),bot_subbins_n=D(y[Y])+D(y[R]),bot_subbins_part_err=Fx,bot_subbins_mu_min=B7 if BOT_SUBBINS_ON else K(Bl.values()),bot_subbins_p0_max=B8 if BOT_SUBBINS_ON else E(Bk.values()),boot_dp_surv_slope_lo=Ed,boot_dp_surv_smallprime_factor=CI,boot_dp_surv_margin=Fm,boot_dp_first_moment_exact_nl=I(Eo,4),boot_dp_first_moment_exact_nl_se=I(Ft,4),boot_dp_surv_exact_nl=I(Ep,4),boot_dp_surv_exact_nl_se=I(Fu,4),boot_dp_ng_hi=BQ,boot_x_ea=I(n,4),boot_root_retained_bytes_log2=I(log2(CP(0,n,A)/8.),4),boot_root_bytes_log2=I(log2(8.*CP(0,n,A)/8.),4),boot_prob=B3,boot_miss=Fv,phi_dag_one=Am,p_boot_tree=Am,e_runs_per_log=AG,e_trials_per_log=Fz,c_det_one=DQ,w_dag_one=Al,w_dag_one_wc=CN,phi_dag_one_wc=B5,e_runs_per_log_wc=Fy,c_det_one_wc=CO,boot_knap=DP,bot_jcut=CV,bot_r=(BOT_R,),bot_mu=Bl,bot_p0=Bk,bbw=DR,bbp=DS,bbc=DT,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,repeat_prob=B,mu_min=K(B['mu']for(A,B)in r.items()if not isinstance(A[0][0],str)and A[0][0]>=J),p0_max=E(B['p0']for(A,B)in r.items()if not isinstance(A[0][0],str)and A[0][0]>=J),p0_min=K(B['p0']for(A,B)in r.items()if not isinstance(A[0][0],str)and A[0][0]>=J),leaf_mu_min=K(B['mu']for(A,B)in r.items()if isinstance(A[0][0],str)or A[0][0]<J),leaf_p0_max=E(B['p0']for(A,B)in r.items()if isinstance(A[0][0],str)or A[0][0]<J),thin_59_on=q(THIN_59_ON),c0_thin=C0_THIN,k_try_thin=K_TRY_THIN,boot_thin_q=EB,boot_thin_w_log2=log2(E(1.,BS)/AI))
def bareiss_lll_12d(B,G6,sa_num=1,sa_den=1,track_stats=J,dnum=9,dden=10,stage2=H,ret_dl=J):
	q=stage2;r=S.sumprod;c=12;K=[1]+[0]*c;R=[[0]*c for A in C(c)];AJ=[[r(B,A[:6])for B in G6]for A in B];AK=[[r(B,A[6:])for B in G6]for A in B]
	for d in C(c):
		AL=AJ[d];AN=AK[d];U=R[d]
		for V in C(d+1):
			AA=B[V];AO=R[V];s=r(AL,AA[:6])*sa_num+r(AN,AA[6:])*sa_den
			for A in C(V):s=(K[A+1]*s-U[A]*AO[A])//K[A]
			if V<d:U[V]=s
			else:K[d+1]=s
	AB=(((dnum,dden),)+q if isinstance(q[0],tuple)else((dnum,dden),q))if q is not H else((dnum,dden),)
	if not track_stats:
		for(A1,A2)in AB:
			A=1
			while A<c:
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
				X=K[A];f=K[A-1];g=K[A+1];b=F[A-1];t=f*g+b*b
				if A2*t<A1*X*X:
					B[A-1],B[A]=M,B[A-1];j=R[A-1]
					if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
					A3=A-1
					for d in C(A+1,c):U=R[d];l=U[A3];m=U[A];U[A3]=(l*b+m*f)//X;U[A]=(l*g-m*b)//X
					K[A]=t//X;A=A3 if A>1 else 1
				else:A+=1
		return(B,K,R)if ret_dl else B
	AC=AW(K);A4=E(A.bit_length()for A in K[1:]);Y=E(Z(R[A][B]).bit_length()for A in C(c)for B in C(A));a=1<<Y;AP=G(A.bit_length()for A in K[1:12]);n=AD=A5=AE=0;AF=A6=O
	for(A1,A2)in AB:
		A=1;A7=J
		while A<c:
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
				if A7:AE+=1
				e=B[D];i=R[D]
				if P==1:M[:]=k(int.__sub__,M,e)
				elif P==-1:M[:]=k(int.__add__,M,e)
				else:M[:]=[M[A]-P*e[A]for A in C(12)]
				u=N-P*L;F[D]=u
				if u>=a or u<=-a:Y=Z(u).bit_length();a=1<<Y
				for V in C(D):
					v=F[V]-P*i[V];F[V]=v
					if v>=a or v<=-a:Y=Z(v).bit_length();a=1<<Y
				AG=(Z(P).bit_length()+63)//64;A8=(L.bit_length()+63)//64;n+=12*A8*A8+(D+1)*5*AG*A8+240*AG
			for V in C(A):
				if 2*Z(F[V])>K[V+1]:A6=J
			X,f,g,b=K[A],K[A-1],K[A+1],F[A-1];h=(X.bit_length()+63)//64;n+=15*h*h
			if A2*(f*g+b*b)<A1*X*X:
				B[A-1],B[A]=M,B[A-1];j=R[A-1]
				if A>1:j[:A-1],F[:A-1]=F[:A-1],j[:A-1]
				for d in C(A+1,c):
					U=R[d];l,m=U[A-1],U[A];AQ=l*b+m*f;AR=l*g-m*b;w,AS=AM(AQ,X);x,AT=AM(AR,X)
					if AS or AT:A5+=1
					U[A-1]=w;U[A]=x;n+=44*h*h
					if w>=a or w<=-a:Y=Z(w).bit_length();a=1<<Y
					if x>=a or x<=-a:Y=Z(x).bit_length();a=1<<Y
				t=f*g+b*b;AH,AU=AM(t,X)
				if AU:A5+=1
				K[A]=AH;n+=12*h*h
				if AH>AC[A]:AF=J
				AD+=1;A7=A>1;A=A-1 if A>1 else 1
			else:A7=J;A+=1
	if not W(2*Z(R[A][B])<=K[B+1]for A in C(1,c)for B in C(A)):A6=J
	z=E(A.bit_length()for A in AC[1:]);T=(z+63)//64;o=(ceil(1.5*z+9)+63)//64;A0=(z+9+63)//64;A9=(ceil(.5*z+9)+63)//64;p=ceil(AP/log2(1e1/9.));AV=11*(12*o*T+60*A0*A9)+275*A0*T;AX=12*o*T+60*A0*A9+22*T;AY=15*T*T;AZ=12*T*T+440*o*T;AI=(p+11)*AV+p*AX+(2*p+11)*AY+p*AZ+6188*T*T;return B,Q(swaps=AD,swap_back_sr_updates=AE,s_max_det=p,monotone_d_ok=AF,inductive_sr_inv_ok=A6,exact_div_errors=A5,max_d_bits=A4,max_d_limbs=(A4+63)//64,max_lam_bits=Y,max_lam_limbs=(Y+63)//64,uniform_limbs=[T,o,A0,A9],obs_within_uniform=(Y+63)//64<=o and(A4+63)//64<=T,measured_limb_ir_log2=I(log2(E(1,n)),2),wc_det_ir_int=AI,wc_det_ir_log2=ceil(log2(AI)*1e2)/1e2)
def verify_bareiss_910_cert(B,G6,sa_num=1,sa_den=1):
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
def verify_live_bareiss_12d_lll(seed=20261120):
	AH='swap_back_sr_updates';import bisect,json,random;from pathlib import Path;import model_bn254_v6 as D;AI=D.load_data();w=AI[Ag];b=D.build_exact_int_geom(w)[0];A=D.P_BN254;k=U(3,-1,A);AJ=D.load_witnesses();Ay=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];c=0xa8ccdee3ccdbd36d;AM=[D.b62d(A)for A in AJ[BH][0][0].split()];AN=[[A if C==6+B else 0 for C in C(12)]for B in C(6)]
	for L in C(6):AO=[1 if A==L else 0 for A in C(6)];x=[G(AO[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];Az=[3*B%A for B in D._pmul_h(AM,x,A)];A_=[G(Ay[B][A]*Az[A]for A in C(6))*k%A for B in C(6)];AN.append(AO+[B-A if B>A//2 else B for B in A_])
	def y(B_in,sn,sd,lim):G,A=bareiss_lll_12d(B_in,b,sn,sd,O,11,40);H,B=bareiss_lll_12d(G,b,sn,sd,O,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[Af],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=I(log2(2.**A[Ae]+2.**B[Ae]),2));B[AL]=A[AK]and A[AG]and A[AF]==0 and A[AC]and D<=A[Af]and B['two_stage_joint_wc_ir_log2']<lim;return H,B
	a,H=y(AN,c,1,4e1);z=verify_bareiss_910_cert(a,b,c,1)
	for AP in a:
		x=[G(AP[A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)];B0=[G(AP[6+A]*D.ZK_NUM[A][B]for A in C(6))*k%A for B in C(6)]
		if D._pmul_h(AM,x,A)!=B0:z=J
	AQ=[[A7(A,B)for(A,B)in A]for A in w['EMB_ZK']];B1=[A7(A,B)for(A,B)in w['EMB_W']];AR=M(M(A.real for A in A)for A in AQ);AS=M(M(A.imag for A in A)for A in AQ);BW=log2(AI[A1][As]['4']);AT=random.Random(seed);d=[factorial(A)for A in C(13)];AU=[]
	for e in C(2):
		for f in C(2):
			for g in C(5):
				if(B2:=16-16*e-9*f-4*g)<0:continue
				for A0 in C(K(B2,12-e-f-g)+1):
					if(AV:=A0+g+f+e)==0:continue
					AU.append((d[12]//(d[12-AV]*d[A0]*d[g]*d[f]*d[e])*(1<<AV),(A0,g,f,e)))
	B3=[];AX=0
	for(B4,m)in AU:AX+=B4;B3.append(AX)
	h=[];A2=AW(a)
	for A3 in C(12):
		for L in C(A3+1,12):A2.append([a[A3][A]+a[L][A]for A in C(12)]);A2.append([a[A3][A]-a[L][A]for A in C(12)])
	for AY in A2:
		AZ,Aa=AY[:6],AY[6:];Ab=E(0,E(E(Z(A)for A in AZ),E(Z(A)for A in Aa),1).bit_length()-40);Ah=N(1<<Ab);Ai=[A/Ah for A in AZ];Aj=[A/Ah for A in Aa];Ak=B
		for L in C(3):Al=A7(S.sumprod(AR[L],Ai),S.sumprod(AS[L],Ai));Am=A7(S.sumprod(AR[L],Aj),S.sumprod(AS[L],Aj));n=D.U_BN254*B1[L]*Al*Al-Am*Am;Ak+=log2(n.real*n.real+n.imag*n.imag)+4.*Ab
		h.append(Ak-Cv-LOG2U6)
	h.sort();H['live_boot0_144_offsets_min_med_max']=[I(h[0],2),I(h[72],2),I(h[-1],2)];H['boot0_exact_match']=z;p={}
	for(B5,B6)in((18,'sq162_g'),(23,'sq213_f')):
		m,B7,B8,B9=AJ[Ad][B5];R,BA,BB=D.b62d(B7),D.b62d(B8),D.b62d(B9);BC=U(3,-1,R);A4=[1]
		for m in C(5):A4.append(A4[-1]*BA%R)
		An=[G(D.ZK_NUM[B][A]*A4[A]for A in C(6))*BC%R for B in C(6)];A5=An+[-BB*A%R for A in An];Ao=U(A5[0],-1,R);BD=[[R if A==0 else 0 for A in C(12)]]+[[-A5[A]*Ao%R-(R if-A5[A]*Ao%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];m,p[B6]=y(BD,1,1,34.)
	X=(1<<220)-1;BE=[AT.randrange(-X//2,X//2)for A in C(11)];BF=[[X if A==0 else 0 for A in C(12)]]+[[BE[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];m,p['sq220_wc']=y(BF,1,1,34.)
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
	import fd_bounds as BI;Ap,T,Y=BI.verify_g6_sylvester_eigs(b);V=[P(BG(b,A))for A in C(1,7)];BJ=V+[V[5]*V[A-7]for A in C(7,13)]
	def A6(d12,ln,lx,q):return G(E(j,G(log2(ln[A])for A in C(A)),log2(d12)-2*(12-A)*log2(q)-G(log2(lx[A])for A in C(12-A)))for A in C(1,12))
	def q(J,ex,xm,b2,lm,st):
		M=st;H=E(A.bit_length()for A in J);h=G(A.bit_length()for A in J[:11]);V=log2(J[11]);i,j,k,l=(H+63)//64,(ceil(1.5*H+9)+63)//64,(H+9+63)//64,(ceil(.5*H+9)+63)//64;I=[N(h)];O=[];X=0
		for(R,(Y,Z))in enumerate(M):
			S=log2(N(Z)/N(Y))
			if R==0:A=[0]+[A.bit_length()for A in J];F=E(B,.5*(log2(b2)+H-log2(lm)))+8.
			else:m,n=M[R-1];P=log2(1./(N(m)/N(n)-.25));A=[0]+[K(J[A-1].bit_length(),ceil(A*(12-A)/2.*P+A/12.*V))for A in C(1,13)];F=E(B,.5*(log2(b2)-log2(lm)+11.*P))+8.
			a=ceil(E(1.,.5*(log2(4.*b2)-log2(lm))+8.));o=(a+63)//64;Q=(ceil(F)+63)//64;D=[0]+[(A[B]+63)//64 for B in C(1,13)];L=[0]+[(ceil(A[B]+F)+63)//64 for B in C(1,13)];b=lambda u,dd:49 if dd==2 and u<=3 else 20 if dd==1 and u<=2 else K(12*u*dd,17*E(1,u-dd+1)*dd+68*E(1,u-dd+1)+8*u+8*dd+60 if dd>=2 else 19*E(1,u-dd+1)+8*u+68);c=86 if ceil(F)<=127 and a<=127 else 60*Q*o
			def p(j):C=E(A[j-1],A[j],A[j+1]);B=E(ceil(A[j]+F),ceil(A[j+1]+F));return 80 if C<=64 and B<=127 else 116 if C<=64 and B<=191 else 126 if E(A[j-1],A[j])<=64 and A[j+1]<=128 and B<=191 else 159 if A[j-1]<=64 and E(A[j],A[j+1])<=128 and B<=191 and B+E(A[j],A[j+1])<=254 else 180 if C<=128 and B<=191 else 236 if C<=128 and B<=255 else 44*E(L[j],L[j+1])*D[j]
			q=0,10,19,28,28,37,46,57,57,66,75,86;r=lambda k_:K(G(5*Q*D[A]for A in C(1,k_)),q[k_-1])if Q<=2 and W(D[A]<=2 for A in C(1,k_))else G(5*Q*D[A]for A in C(1,k_));d=E(G(b(L[A],D[A])+c+r(A)for A in C(1,A+1))for A in C(1,12));s=b(L[1],D[1])+c;t=G(9 if D[A]==1 and L[A]<=2 else 12 if D[A]<=2 and L[A]<=3 else 8*D[A]+8 for A in C(1,11));u=E(12*D[B]*D[B]+(11-B)*p(B)+22*D[B]+(44 if D[B]==2 else 26 if D[B]==1 else 0)+(35 if E(A[B-1],A[B],A[B+1])<=128 and E(ceil(A[B]+F),ceil(A[B+1]+F))<=255 else 0)for B in C(1,12));e=15*E(D[A]*D[A]for A in C(1,12));T=d+t+u+2*e;X+=10*d+s+11*e+6188*D[12]*D[12];O.append((T,S,T/S))
			if R<len(M)-1:P=log2(1./(N(Y)/N(Z)-.25));I.append(E(xm,G(K(J[A-1].bit_length(),A/12.*V+A*(12-A)/2.*P)for A in C(1,12))))
			else:I.append(xm)
		f=[];U=B
		for(T,S,v)in O:U=E(U,v);f.append(U)
		g=ceil(X+G(f[A]*E(B,I[A]-I[A+1])+O[A][0]for A in C(len(M))))+ex;w=G(ceil(E(B,I[A]-I[A+1])/O[A][1])for A in C(len(M)));return g,ceil(log2(g)*1e2)/1e2,H,w,[i,j,k,l]
	A8=E(b[A][A]for A in C(6));Aq=[A**(2*B)*V[B-1]for B in C(1,7)]+[A**12*V[5]*c**(B-6)*V[B-7]for B in C(7,13)];Ar=[X*X*BJ[A-1]for A in C(1,13)];BK=[((1<<59)-1)**2]*12;BL=[1764**A*V[A-1]for A in C(1,7)]+[1764**6*V[5]*1000**(A-6)*V[A-7]for A in C(7,13)];i=S.isqrt(1<<127);At=[i*i*BL[A-1]for A in C(1,13)];Au=(11,40),(9,10);Av=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);BM=(5,16),(3,8),(1,2),(5,8),(3,4),(7,8),(24,25);A9,AA,BN,BO,BP=q(Aq,0,A6(Aq[11],o(T+[c*A for A in T]),o(Y+[c*A for A in Y],reverse=O),A),ceil(6*A*A*E(Y)+c*A8),N(K(T)),Au);AB,AD,BX,BQ,BR=q(Ar,0,A6(Ar[11],o(T+T),o(Y+Y,reverse=O),X),ceil(X*X*E(Y)+A8),N(K(T)),Au);r,s,BY,BZ,Ba=q(BK,13828,B,((1<<59)-1)**2+1,1.,Av);t,u,Bb,BS,BT=q(At,0,A6(At[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in Y]+[1764*A for A in Y],reverse=O),i),3528*i*i*A8,1e3*K(T),BM);AE=(1<<59)-1;BU=[[AE if A==0 else 0 for A in C(12)]]+[[AT.randrange(-AE//2,AE//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,v=bareiss_lll_12d(BU,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,9,32,Av[1:]);Aw=v[AK]and v[AG]and v[AF]==0 and v[AH]==0;Ax=Ap and BN==H['max_d_bits']and A9<=2.**AA and AA<=35.25 and A9<=FIX_LLL and AB<=2.**AD and AD<=30.23 and AB<2**36 and r<=2.**s and s<=23.01 and r<=PAIR_SETUP and t<=2.**u and u<=27.88 and t<2**27.88 and Aw;BV=Ax and H[AK]and H[AG]and H[AF]==0 and H[AH]==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and z and W(A[AK]and A[AG]and A[AF]==0 and A[AH]==0 and A[AC]and A[AL]and A[Ac]<28. for A in p.values());return Q(ok=BV,zero_float_lll=O,unified_delta='9/10',input_uniform_wc=O,input_uniform_wc_proved=Ax,g6_lambda_min_gt_50k=Ap,univ_boot_wc_ir_int=A9,univ_boot_wc_ir_log2=AA,univ_boot_s_max=BO,univ_boot_limbs=BP,univ_sq220_wc_ir_int=AB,univ_sq220_wc_ir_log2=AD,univ_sq220_s_max=BQ,univ_sq220_limbs=BR,univ_pair_setup_p59_ir_int=r,univ_pair_setup_p59_ir_log2=s,pair_setup_budget_log2=I(log2(PAIR_SETUP),3),pair_setup_p59_proved=r<=PAIR_SETUP and s<=23.01 and Aw,univ_lat_b2_p61_ir_int=t,univ_lat_b2_p61_ir_log2=u,univ_lat_b2_p61_s_max=BS,univ_lat_b2_p61_limbs=BT,lat_b2_p61_proved=t<2**27.88 and u<=27.88,inductive_sr_inv_ok=O,all_step_lam_tracked=O,swap_back_sr_zero_ok=O,boot_p6=H,special_q_live=p)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;X=random.Random(seed);H=(1<<64)-1;b=S.gcd
	def Bg(a_int,b_int,N_int,n0p):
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
	def Bh(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&H,F>>64&H];I=[E&H,E>>64&H];J=[B&H,B>>64&H];A=[0,0,0]
		for K in C(2):L=G[K]*I[0]+A[0];M=L&H;R=L>>64;N=G[K]*I[1]+A[1]+R;S=N&H;T=A[2]+(N>>64);O=M*n0p&H;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&H;Q=T+(P>>64);A[1]=Q&H;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AZ=Aa=Ab=O
	for f in C(32):
		F=X.getrandbits(318)|1<<318|1;Bi=-U(F,-1,1<<64)&H;AC=X.randrange(F);AD=X.randrange(F)
		if Bg(AC,AD,F,Bi)!=AC*AD*U(1<<320,-1,F)%F:AZ=J
		j=(1<<128)-1 if f==0 else(1<<127)+1 if f==1 else X.getrandbits(126)|1<<126|1;Bj=-U(j,-1,1<<64)&H;B3=X.randrange(j);k=X.randrange(j)
		if Bh(B3,k,j,Bj)!=B3*k*U(1<<128,-1,j)%j:Aa=J
		g,V=AC|1,AD;Ac=0
		while V>0:
			Ac+=1
			if V&1==0:V>>=1
			else:
				if g<V:g,V=V,g
				if g==V:break
				g,V=V,g-V>>1
		if g!=b(AC|1,AD)or Ac>640 or Ac*138.+3e1>lehmer_gcd_ir(320):Ab=J
	B4=279;B5=47<=mul_L(2)and B4<=mul_L(5)and W(22*A*A+32*A+21<=mul_L(A)for A in C(6,101))
	def AE(n):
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
	def AF(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def AG(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def AI(k,X,Z,a24,N):
		E=a24;A,B=X,Z;C,D=AF(X,Z,E,N)
		for F in bin(k)[3:]:
			if F=='1':A,B=AG(A,B,C,D,X,Z,N);C,D=AF(C,D,E,N)
			else:C,D=AG(A,B,C,D,X,Z,N);A,B=AF(A,B,E,N)
		return A,B
	Bk=[A for A in C(2,180)if AE(A)];Bl=[A**P(log(180)/log(A))for A in Bk];AJ=30;Bm=[A for A in C(1,AJ//2)if b(A,AJ)==1]
	def B6(arr,modN):
		C=arr;B=modN;A=b(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;E,F=0,D(C)-1
		while E+1<F:
			G=(E+F)//2;H=b(C[G],I)
			if 1<H<I:return H
			if H==1:E=G
			else:F=G
		return A if 1<A<B else 1
	B7=v=w=Ad=Ae=Af=B8=y=z=0
	for f in C(8):
		L=X.randrange(1<<16,(1<<17)-1)|1
		while not AE(L):L+=2
		Z=X.randrange(1<<16,(1<<17)-1)|1
		while not AE(Z)or Z==L:Z+=2
		Ag=X.randrange(1<<221,(1<<222)-1)|1
		while not AE(Ag):Ag+=2
		F=L*Z*Ag
		for Ah in C(6,14):
			B7+=1;l=(Ah*Ah-5)%F;AK=4*Ah%F;Bn=(AK-l)%F;B9=16*l*l*l*AK%F;Ai=b(B9,F)
			if Ai>1:
				if Ai in(L,Z):
					v+=1;w+=1;Af+=1
					if Ai==L:y+=1;z+=1
				continue
			A0=U(Bn,3,F)*(3*l+AK)*U(B9,-1,F)%F;m,d=U(l,3,F),U(AK,3,F);n=[d]
			for Bo in Bl:m,d=AI(Bo,m,d,A0,F);n.append(n[-1]*d%F)
			Bp=n[-1]%L==0;Bq=n[-1]%Z==0;Br,Bs=AF(m,d,A0,F);AL={1:(m,d),2:(Br,Bs)}
			for A2 in C(3,AJ//2):Bt,Bu=AL[A2-1];Bv,Bw=AL[A2-2];AL[A2]=AG(Bt,Bu,m,d,Bv,Bw,F)
			Aj,Ak=AI(AJ,m,d,A0,F);AM,AN=AI(6,Aj,Ak,A0,F);BA,BB=AI(5,Aj,Ak,A0,F);o=1;Al=[1]
			for f in C(6,55):
				for A2 in Bm:Bx,By=AL[A2];o=o*(AM*By-AN*Bx)%F
				Al.append(o);Bz,B_=AG(AM,AN,Aj,Ak,BA,BB,F);BA,BB,AM,AN=AM,AN,Bz,B_
			h=Bp or o%L==0;AO=Bq or o%Z==0
			if not(h or AO):continue
			v+=1
			if h:y+=1
			if h and AO:Ad+=1
			AP=B6(n,F)
			if AP in(L,Z):
				w+=1;Af+=1
				if h and(AP==L or b(n[-1],F//AP)==L or b(o,F//AP)==L):z+=1
				if h and AO:Ae+=1
			else:
				Am=B6(Al,F)
				if Am in(L,Z):
					w+=1;B8+=1
					if h and(Am==L or b(Al[-1],F//Am)==L):z+=1
					if h and AO:Ae+=1
	BC=w/N(E(1,v));BD=z/N(E(1,y));import model_bn254_v6 as BE;p=BE.rho_tab_1024();A4=BE.load_data()[A1];M=set();An=E(A[1]for A in QBINS);Ao=E(A[2]for A in QBINS);Ap={P(A):B for(A,B)in A4[As].items()}
	for(BF,C0,BG,C1,C2,C3,C4,C5,f)in A4[AH]:
		Aq=N(C1);AQ=59.+C2*(Aq-59.)/c if Aq>59. else 59.;C6=log2(Ap[C5]);BI=(C0+C6)/12.;C7=ceil(DF*BI+An-(BF if BG==Y else B));C8=ceil(12.*BI+LOG2U6+Ao-(BF if BG==R else B));BJ=ceil(C3*AQ+C4*Aq);C9=ceil(BJ+A3);M.add((59.,C7));M.add((59.,C8))
		if AQ>59.+1e-09:M.add((I(AQ,4),BJ));M.add((I(AQ,4),C9))
	CA,BK,CJ,f=A4[BH];BL,BM=A4['ea'];Ar=(CA-59.)/c;CB=I(59.+BL*Ar,4);CC=I(59.+BK*Ar,4);M.add((CB,ceil(A4[Cr]['ng_hi'])));M.add((CC,BM));BN=BOOT_SG_GATES if BOOT_2GATE_ON and BOOT_SG_ON else((BOOT_KM1,BOOT_TAU15),(BOOT_KM,BOOT_TAU2))if BOOT_2GATE_ON and BOOT_3GATE_ON else((BOOT_KM,BOOT_TAU2),)if BOOT_2GATE_ON else();CD=[BL]+[A[0]for A in BN]+[BK];BO=[BM]+[A[1]for A in BN]
	for BP in C(D(BO)):M.add((I(59.+CD[BP+1]*Ar,4),BO[BP]))
	import fd_bounds as e
	for(A7,At)in((Y,e.BOT_D_F),(R,e.BOT_D_G),(Y,e.BOT_B_F),(R,e.BOT_B_G)):
		for(Au,Av)in enumerate(At):A8=P(I(10*CT_CUT))+Au;i=A8/1e1;Aw=(A8+1)/1e1;Ax=log2(Ap[Av]);A9=(Aw+Ax)/12.;M.add((CT_CUT,ceil(DF*A9+An-(i if A7==Y else B))));M.add((CT_CUT,ceil(12.*A9+LOG2U6+Ao-(i if A7==R else B))))
	for(A7,At)in((Y,e.MID_DAG_F),(R,e.MID_DAG_G),(Y,e.MID_BT_F),(R,e.MID_BT_G)):
		for(Au,Av)in enumerate(At):A8=P(I(10*C0_THIN))+Au;i=A8/1e1;Aw=(A8+1)/1e1;Ax=log2(Ap[Av]);A9=(Aw+Ax)/12.;M.add((i,ceil(DF*A9+An-(i if A7==Y else B))));M.add((i,ceil(12.*A9+LOG2U6+Ao-(i if A7==R else B))))
	q=N(A6);AR=0;Ay=O;BQ=log2(AS);AA=.05;BR=D(p);BS=A5/T;Az=P;AU={}
	for(r,CE)in a(M):
		f,s,k,BT,BU=C_(r,CE,t,p)
		if BT and BT>s:Ay=J
		AV=E(1,P(ceil((r-16.)/AA)));AW=r,s,k,BU
		if AW in AU:
			if AU[AW]<q:q=AU[AW]
			AR+=AV;continue
		BV=sqrt(s);CF=2./(BV*log(BV));BW=A/log2(s);BX=AT/BU;AB=N(A6)
		for BY in C(0,AV,20):
			BZ=K(AV,BY+20);CG=x(K(r,16.+BZ*AA),s,k,p,J)*BX
			for CH in C(BY,BZ):
				A_=16.+CH*AA;Ba=r if A_+AA>r else A_+AA;Bb=(A_-BQ)*BW;Bc=(Ba-BQ)*BW;B0=Bb-2. if Bb>3. else A
				if B0<=A:Bd=A
				else:Be=Az(B0*BS);Bd=p[Be]if Be+1<BR else A/factorial(Az(B0))
				if Bc<=A:B1=A
				else:B2=Bc*BS;u=Az(B2);B1=p[u+1 if B2>u else u]if(u+1 if B2>u else u)<BR else B
				AX=A-Bd/(B1 if B1>1e-300 else 1e-300)*CF
				if AX<B:AX=B
				AY=CG*AX
				if AY<1.05:AY=x(Ba,s,k,p,J)*AX*BX
				if AY<AB:AB=AY
		AU[AW]=AB
		if AB<q:q=AB
		AR+=AV
	Bf=Ay and q>=A and D(M)>=40 and AR>=50000;CI=AZ and Aa and Ab and B5 and v>=45 and Ad>=15 and y>=40 and BC>=.85 and BD>=.85 and Bf;return Q(ok=CI,mont5_32_exact_ok=AZ,mont2_32_exact_ok=Aa,lehmer32_exact_ok=Ab,cios5_exact_ir=B4,mont5_budget_ir=MONT5,all_L_5_100_below_budget=B5,suyama12_curves=B7,suyama12_smooth_hits=v,suyama12_isolated_single_prime=w,suyama12_multi_factor_hits=Ad,suyama12_multi_factor_split=Ae,suyama12_p1_hits=y,suyama12_p1_isolated=z,suyama12_p1_cond_iso_rate=I(BD,4),suyama12_s1_iso=Af,suyama12_s2_iso=B8,suyama12_per_curve_cond_iso_rate=I(BC,4),ecm_1rung_t2_ok=Bf,ecm_1rung_targets=D(M),ecm_1rung_intervals_checked=AR,ecm_1rung_min_iv_ratio=I(q,6),ecm_1rung_w_le_b1=Ay)
def verify_live_z6_la_kernels(seed=20261120):import verify_bn254_v6 as A;return A._run_live_z6_la_kernels(seed)
def verify_deg8_dispersion_and_prod_yield(seed=20261120):
	import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as AS;A6=L.load_data();BA=A6[Ag];BB=L.build_exact_int_geom(BA)[0];AT=L.ZK_NUM;t=L.W_COEFFS;A7,BC=AS._eval_zk_mod,AS._eval_poly_mod;AV=L.load_witnesses();o=AV['deg8_campaign'];c=o['tower'];V,N,AW,BD,AX,BE,BF,BG=c['u_t'],c['p_t'],c['r_t'],c['lb'],c['nA'],c['nB'],c['kA'],c['kB'];i,Aa,v,Ab=1<<BD,1<<AX,1<<BE,1<<2*AX;p=L._isp;BH=L._ppow_h([0,1,0,0,0,0],N,N);Ac=L._ppow_h(BH,N,N);Ae=L._ppow_h(Ac,N,N);BI=L._ppow_h(Ae,N**3,N);q=[-((V+1)*B+(2 if A==0 else 0))%N for(A,B)in d(t)];A8=q;A9=[1,0,0,0,0,0]
	for w in C(6):A9=L._pmul_h(A9,A8,N);A8=L._ppow_h(A8,N,N)
	x=L._pmul_h(q,q,N);BK=L._pmul_h(x,q,N);BL=L._pmul_h(x,x,N);BM,BN,BO,BP,BQ=[L.F_REC_COEFFS[A]for A in(8,6,4,2,0)];AA=[A%N for A in BM]
	for(BR,BS)in((BN,q),(BO,x),(BP,BK),(BQ,BL)):BT=L._pmul_h([A%N for A in BR],BS,N);AA=[(A+B)%N for(A,B)in X(AA,BT)]
	Af=p(N)and p(AW)and N==36*V**4+36*V**3+24*V**2+6*V+1 and AW==36*V**4+36*V**3+18*V**2+6*V+1 and BI==[0,1,0,0,0,0]and Ac!=[0,1,0,0,0,0]and Ae!=[0,1,0,0,0,0]and U(A9[0],(N-1)//2,N)==N-1 and AA==[0]*6;Ah=[F(A,3)for A in L.SIGMA_NUM];AB=[[F(1)]+[F(0)]*5,Ah]
	for w in C(4):AB.append(L._pmul_h_q(AB[-1],Ah))
	Ai=M(M(P(3*AB[B][A])for B in C(6))for A in C(6));T=L._mh_int;Aj=S.sumprod
	def Ak(p):B=M(Aj(A,p)for A in Ai);E=M(Aj(A,B)for A in Ai);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BU(pa,pb):A=M(A//3 for A in T(pa,pa));D=M(A//3 for A in T(pb,pb));E=T(t,A);return A,D,Ak(M((V+1)*E[B]+2*A[B]+D[B]for B in C(6)))//729
	def BV(pa2,pb2):D=pb2;E=pa2;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));N=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(t,N);return Ak(M(L[A]+O[A]for A in C(6)))//729
	def AC(xs):
		A=xs
		while D(A)>1:A=[A[B]*A[B+1]if B+1<D(A)else A[B]for B in C(0,D(A),2)]
		return A[0]if A else 1
	AD=L._primes_upto(Aa);BW=AC([A for A in AD if A<=i]);BX,BY=AC([A for A in AD if i<A<=8192]),AC([A for A in AD if 8192<A<=Aa])
	def Al(n):return L._brent(n)
	def Am(n):
		A=S.gcd(n,BW)
		while A>1:n//=A;A=S.gcd(n,A)
		if n==1:return O
		F=0
		for H in(BX,BY):
			A=H
			while n>1:
				A=S.gcd(n,A)
				if A==1:break
				n//=A;B=[A]
				while B:
					E=B.pop()
					if E<1<<20 or p(E):
						F+=1
						if F>BF:return J
					else:D=Al(E);B.append(D);B.append(E//D)
		if n==1:return O
		if n<Ab:return n<=v
		if n>v*v or p(n):return J
		B=[n];G=0
		while B:
			C=B.pop()
			if C==1:continue
			if C<Ab or p(C):
				if C>v:return J
				G+=1
				if G>BG:return J
				continue
			D=Al(C)
			if D==C:return J
			B.append(D);B.append(C//D)
		return O
	BZ=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def y(side,q,s,rho,first=J):
		b=first;c=[A7([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=U(c[0],-1,q);N=[[0]*12 for A in C(12)];N[0][0]=q
		for K in C(1,6):N[K][K]=1;N[K][0]=-c[K]*g%q
		for K in C(6):N[6+K][6+K]=1;N[6+K][0]=rho*c[K]*g%q
		bareiss_lll_12d(N,BB,1,1,J);Y=[([G(A[B]*AT[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AT[B][D]for B in C(6))for D in C(6)])for A in N];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];d=0;h=set();e=H
		for I in BZ:
			if D(I)==1:O=I[0][0];Z=M(S[O]);a=M(T[O])
			elif D(I)==2:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);A,B,E,F=S[O],S[X],T[O],T[X];Z=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];a=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5]
			else:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);i=I[2][0]+(0 if I[2][1]==1 else 12);A,B,V,E,F,W=S[O],S[X],S[i],T[O],T[X],T[i];Z=A[0]+B[0]+V[0],A[1]+B[1]+V[1],A[2]+B[2]+V[2],A[3]+B[3]+V[3],A[4]+B[4]+V[4],A[5]+B[5]+V[5];a=E[0]+F[0]+W[0],E[1]+F[1]+W[1],E[2]+F[2]+W[2],E[3]+F[3]+W[3],E[4]+F[4]+W[4],E[5]+F[5]+W[5]
			if not any(Z)or not any(a):continue
			k,l,P=BU(Z,a)
			if side==0:
				if P%q!=0:continue
				P//=q
			if P<=0 or not Am(P):continue
			Q=BV(k,l)
			if side==1:
				if Q%q!=0:continue
				Q//=q
			if Q<=0 or(Q,P)in h or not Am(Q):continue
			R=[0]*12
			for(m,n)in I:
				j=N[m]
				for f in C(12):R[f]+=j[f]if n==1 else-j[f]
			if not L.is_ideal_primitive_oh(R[:6],R[6:]):continue
			if b==1:return R[:6],R[6:],Q,P
			if e is H:e=R[:6],R[6:],Q,P
			h.add((Q,P));d+=1
		return H if b==1 else(d,e)if b==2 else d
	def An(cside,cq,av,bv):
		I=cside;A=cq;C=L._ppowmod([0,1],A,L.H_COEFFS,A)
		if D(C)<2:C+=[0]*(2-D(C))
		C[1]=(C[1]-1)%A
		for E in L._roots_mod(L._pgcd(C,L.H_COEFFS,A),A):
			K,J=A7(av,E,A),A7(bv,E,A)
			if J==0:continue
			B=K*U(J,-1,A)%A
			if B==0:continue
			F=BC(t,E,A)
			if I==0 and(((V+1)*F+2)*B*B+1)%A==0:return 0,A,E,B
			if I==1:
				G=B*B%A;H=G*G%A;M=H*G%A;N=H*H%A
				if(N+(8+5*F)*M+(30+6*F)*H+(-4-7*F)*G+(-5-2*F))%A==0:return 1,A,E,B
	e=O
	for(Ba,Ao,Bb,Bc,Bd)in o['live_ctrl']:
		if Ao<=i or y(Ba,Ao,Bb,Bc,J)!=Bd:e=J
	for(Ap,Aq,AE,Be,Ar,AF,Bf)in o['live_d2']:
		r=y(*Ap,first=1)
		if r is H or not i<AF<AE<Ap[1]or(r[2]if Aq==1 else r[3])%AE!=0:e=J;continue
		At=An(Aq,AE,r[0],r[1])
		if At is H:e=J;continue
		Bg,s=y(*At,first=2)
		if Bg!=Be or s is H or(s[2]if Ar==1 else s[3])%AF!=0:e=J;continue
		Au=An(Ar,AF,s[0],s[1])
		if Au is H or y(*Au,first=0)!=Bf:e=J
	Z=[[P(A)for A in A.split()]for A in o['compact_100'].split(';')];Av=W(A[1]>i for A in Z)
	def j(rs):A=[A[3]for A in rs];F=D(A);C=G(A)/F;H=G((A-C)**2 for A in A)/(F-1);J=E(B,(H-C)/E(C*C,1e-12));return Q(n=F,min=K(A),max=E(A),mean=I(C,2),fano_v_over_m=I(H/C,3),k_hat=I(J,4),n_zero=G(1 for A in A if A==0))
	AG,AI,AJ=j([A for A in Z if A[0]==1 and A[2]==0]),j([A for A in Z if A[0]==1 and A[2]==1]),j([A for A in Z if A[0]==1]);AK,AL,AM=j([A for A in Z if A[0]==0 and A[2]==0]),j([A for A in Z if A[0]==0 and A[2]==1]),j([A for A in Z if A[0]==0]);AN=L.rho_tab_1024();Aw=D(AN);Bh=A6[A1][AH];Ax={P(A):B for(A,B)in A6[A1][As].items()};Bi=log2(Ax[4]);AO={}
	def k(m,nA,nB,kA,kB,al):
		if nB<=59.:
			J=(m+al)/59.
			if J<=A:return A
			L=ceil(J*1024.);return AN[L]if L<Aw else B
		G=nA,nB,kA,kB
		if G not in AO:
			D=(nB-59.)/24.;M=P(I(24.*(nA-59.)/(nB-59.)));R=[log1p(D/(59.+A*D))if A<M else B for A in C(24)];S=[log1p(D/(59.+A*D))if A>=M else B for A in C(24)];F=[[A]]
			for E in C(1,kA+1):F.append([A/E for A in _conv(F[-1],R)])
			AO[G]=D,[(A+B,[(B,A)for(B,A)in d(F[A]if B==0 else _conv(F[A],S))if A])for A in C(kA+1)for B in C(kB+1)]
		D,T=AO[G];N=B;O=1024./59.;U=D*O
		for(E,V)in T:
			W=(m-E*59.-E*D)/D if D>0 else 1e9;X=(m-E*59.+al)*O
			for(Q,Y)in V:
				if Q<=W:H=ceil(X-Q*U);N+=Y*(A if H<=0 else AN[H]if H<Aw else B)
		return K(A,N)
	b=[];f=[]
	for(Ay,Bj,w,w)in AV[Ad]:
		Az=L.b62d(Bj);AP=log2(Az);z=_SQ_NORMS_CACHE.get((Ay,Az));A_=next((A for A in Bh if A[2]==Ay and A[0]<=AP<=A[1]),H)
		if A_ is H or not z:continue
		B0,Bk,A0,g,Bl,l,m,Bm,w=A_;n=59.+Bl*(g-59.)/96.;B1=log2(Ax[Bm]);B2=(B1-Bi)/12.;B3=(Bk+B1)/12.;B4=G(A*k(48*B3+B-(B0 if A0==Y else 0),n,g,l,m,AZ)*k(12*B3+LOG2U6+C-(B0 if A0==R else 0),n,g,l,m,ALPHA_G)for(A,B,C)in QBINS);B5=B6=B
		for(Bn,Bo)in z:B7=Bn+48.*B2-(AP if A0==Y else B);B8=Bo+12.*B2-(AP if A0==R else B);B5+=k(B7,n,g,l,m,AZ)*k(B8,n,g,l,m,ALPHA_G);B6+=k(B7,n,g,l,m,L.ALPHA_F_RAW)*k(B8,n,g,l,m,L.ALPHA_G_RAW)
		b.append(B5/(D(z)*B4));f.append(B6/(D(z)*B4))
	AQ=G(b)/D(b);Bp=G((A-AQ)**2 for A in b)/E(1,D(b)-1);Bt=Bp/(AQ*AQ);AR=G(f)/D(f);Bq=G((A-AR)**2 for A in f)/E(1,D(f)-1);Bu=Bq/(AR*AR);A2=a(b);B9=a(f);Br=G(A/(A+.5*(AJ[h]if B[0]==1 else AM[h]))for B in Z);Bs=Af and e and Av and D(Z)==100 and AJ[AU]==0 and AM[AU]==0 and E(AG[u],AI[u],AK[u],AL[u])<=1.5 and D(b)==24 and K(b)>=1.5 and K(f)>=1.5;A3=o.get('surv_100',[]);A4=[A3[A]for(A,B)in d(Z)if B[2]==0]if A3 else[];A5=[A3[A]for(A,B)in d(Z)if B[2]==1]if A3 else[];return Q(ok=Bs,tower_u5_p27631_r27481_deg8_frec_verified=Af,monic_m1_deg8_h5w_surv_ctrl_mean=I(G(A4)/E(1,D(A4)),2),monic_m1_deg8_h5w_surv_d1_mean=I(G(A5)/E(1,D(A5)),2),monic_m1_deg8_h5w_surv_d1_over_ctrl=I(G(A5)/E(1,D(A5))/E(1e-09,G(A4)/E(1,D(A4))),4),all_100_above_fb_1024=Av,live_6_deg8_ideals_and_2hop_d2_exact=e,nb_r=AY,nb_alpha=BJ,b_fb=i,deg8_f_ctrl=AG,deg8_f_d1_k1=AI,deg8_f_all=AJ,deg2_g_ctrl=AK,deg2_g_d1_k1=AL,deg2_g_all=AM,deg8_exp_p0_sum=I(Br,2),deg8_direct_oe_p0=B,f_d1_over_ctrl=I(AI[h]/AG[h],4),g_d1_over_ctrl=I(AL[h]/AK[h],4),prod_24_lattices_n=D(b),prod_mu_cons_over_mod_min=I(A2[0],2),prod_mu_cons_over_mod_p10=I(A2[2],2),prod_mu_cons_over_mod_p25=I(A2[6],2),prod_mu_cons_over_mod_med=I(A2[12],2),prod_mu_true_over_mod_min=I(B9[0],1),prod_mu_true_over_mod_med=I(B9[12],1))
def verify_v40_descent(M,segs):return L.verify_v43_descent(__import__(__name__),M,segs)
def descbk_swap(s):global SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;B=Q(SIEVE_HIT=SIEVE_HIT,SCAN=SCAN,ZERO=ZERO,PAIR_SETUP=PAIR_SETUP,IDEAL=IDEAL,FIX_LLL=FIX_LLL,OMEGA_BITS=OMEGA_BITS);A=s if isinstance(s,Q)else{A:(DESCBK_TYPED if A in s else DESCBK_NEW)[A]for A in DESCBK_TYPED};SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS=A[Ak],A['SCAN'],A['ZERO'],A[Aj],A['IDEAL'],A[Ai],A[Ah];return B
def verify_descbk_constants(M,path,bare):import verify_bn254_v6 as A;return A._run_descbk_and_cells(0,M,path,bare)
def verify_cells_theta(desc_data,rmax=117):import verify_bn254_v6 as A;return A._run_descbk_and_cells(1,desc_data,rmax)
def verify_boot_gate_knapsack(desc,desc_data):
	A=desc_data;import fd_bounds as B
	def C(LB,Aj):
		if BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES:return M((LB+A*Aj,B)for(A,B)in BOOT_SG_GATES)
		B=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>A['ea'][0]and BOOT_KM1<BOOT_KM and BOOT_TAU15>BOOT_TAU2;return((LB+BOOT_KM1*Aj,BOOT_TAU15),(LB+BOOT_KM*Aj,BOOT_TAU2))if B else((LB+BOOT_KM*Aj,BOOT_TAU2),)if BOOT_2GATE_ON else()
	return B.verify_boot_gate_knapsack_sg(desc,A,C)