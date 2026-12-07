_E='bot_p59_g';_D='bot_p59_f';_C='bot_boot_g';_B='FIX_LLL';_A='bot_boot_f';y=zip;o=sorted;k=map;A5=1.;j=.0;Aa='phi_dag_one';Ab='w_dag_one';AD='c_det_one_wc';AQ='univ_boot_wc_ir_int';AR='univ_pair_setup_p59_ir_int';AU='n_zero';Ac='two_stage_measured_ir_log2';Ad='special_q';Ae='measured_limb_ir_log2';Af='s_max_det';Ag='t4_geom';Co='c_vals';Cp='phi_vals';Cq='w_vals';Cr='boot_dp';Ah='OMEGA_BITS';Ai=_B;Aj='PAIR_SETUP';Ak='SIEVE_HIT';A2='phi_dag_one_wc';A4='w_dag_one_wc';AB='c_tail_z6';AC='obs_within_uniform';AF='exact_div_errors';AG='inductive_sr_inv_ok';AK='monotone_d_ok';AL='two_stage_ok';C0='primes16';AM=divmod;n='little';u='fano_v_over_m';l='swaps';BH='boot';A6='inf';A7=complex;A1='descent';As='cells';m='B';h='mean';AV='rec';AH='plan59';AW=list;q=bool;d=enumerate;a=o;Z=abs;Y='f';X=y;U=pow;W=all;R='g';O=True;P=int;Q=dict;M=tuple;N=float;J=False;K=min;H=None;I=round;G=sum;E=max;D=len;B=j;A=A5;C=range;import functools as AX,math as S,stor_bound as Aw;V=AX.lru_cache(H);from math import exp,factorial,floor,ceil,log,log1p,log2,sqrt;from fractions import Fraction as F;import c6_adaptive as L;BE=L.psurv_iv_tab;BF=L.psurv_iv;BI=L.psurv512
def rand_below(getrandbits,n):
	B=getrandbits;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
Ax=log(2.);AI=2e4;T=A/1024.;Cs=16;MONT5=286.;AS=12;WHEELS=30,210,2310,30030,510510;Ay=.05;AT=.6;Az=110;A_=2.**29;A8=32;b=2;D1=.9;D2=2.;C4=1e1;AY=A;BJ=.5;C5=.001;Ct=112.;Cu=44;Cv=6.*log2(0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47);LOG2U6=6.*log2(0x44e992b44a6909f1);QBINS=[(1/6,-.1,-2.1),(1/6,9.5,1.2),(1/6,15.85,3.75),(1/6,22.2,6.35),(1/6,29.,9.),(1/6,50.5,18.5)];QBINS_LO=[(-95.,-55.),(-1e1,-55.),(B,-55.),(8.,-55.),(14.,-55.),(2e1,-55.)];BA=4.;BOOT_2GATE_ON=O;BOOT_3GATE_ON=O;BOOT_KM1=24;BOOT_TAU15=11e2;BOOT_KM=60;BOOT_TAU2=64e1;BOOT_SG_ON=O;BOOT_SG_GATES=(12,1278.),(19,1215.),(23,1138.),(40,968.),(46,862.),(62,621.),(73,486.),(76,349.);BOOT_ALPHA_G=.0;BOOT_1CAND_CAP_ON=O;C_LLL_CAP=156e7;BOOT_K_TRY=1;BOT_SUBBINS_ON=O;DESC_B1_6D6D_ON=O;P_REP=2.**-52;K_BOT=2;DAG_SURV_X=A;Cw=3e1;EN=2.**27;EO=2.**26;EP=2.**70;Cx=8.;EQ=64.;DF=48;AZ=-.995;ALPHA_G=-.946;A3=96.;C6=.6869;c=96;t=.999;Cy=24.;BOUND_CELL_Q2_ON=O;G_HI_ONE_ON=O;BG=2.*log(59./8.);SIEVE_HIT=2e1;SCAN=2.;ZERO=.25;PAIR_SETUP=2.**26.2;BK=2.**33;NORMS=2.**20;TDIV=2.**20;IDEAL=2.**26;PRIME=2.**23;p=r=s=AN=v=w=O;BL=82025.;FIX_LLL=2.**40;OMEGA_BITS=E(1,A8//2);Al={};e,f,g,z,i,A0,AO=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;DESCBK_TYPED=Q(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=AO);DESCBK_NEW=Q(SIEVE_HIT=6.46,SCAN=43/256,ZERO=34/1024,PAIR_SETUP=8417e3,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20)
if p:SIEVE_HIT=DESCBK_NEW[Ak]
if r:SCAN=DESCBK_NEW['SCAN'];ZERO=DESCBK_NEW['ZERO']
if AN:PAIR_SETUP=DESCBK_NEW[Aj]
if s:IDEAL=DESCBK_NEW['IDEAL']
if v:FIX_LLL=DESCBK_NEW[Ai]
if w:OMEGA_BITS=DESCBK_NEW[Ah]
ER=4;ES=328,380;Cz=O;BOOT_KNAP_S4_ON=O;CT_CUT=47.;BOT_R=72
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
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B,b_main=67.25):
	Bx=b_main;Fi='ecm';y=_b3;By=pbits_fn;BO=rho_fn;s=desc_data;J=59.;EF=6;O={P(A):B for(A,B)in s[As].items()};Bz=s['omitted_law'];Ck=s['base_prim_c6'];EG=s[AH];Cl=M(s[BH]);EH=M(s['ea']);e=getattr(BO,'__globals__',{}).get('rho_tab_1024',lambda:[BO(A*T)for A in C(32770)])()
	def EI(u):
		if u<=A:return A
		C=ceil(u/T);return e[C]if C<D(e)else B
	def EJ(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(e):return A/factorial(floor(u))
		return e[B]
	def Fj(rem,base):C=ceil(rem/(base*T));return A if C<=0 else e[C]if C<D(e)else B
	def Cm(u,t):A=BO(u);return BO(u-t)/A if A>B else B
	def Ab(fbits,nbits,success=.999):return C_(fbits,nbits,success,e)[0]
	def Ax(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return Ab(A,nbits,success)if A>lo_bits+1e-09 else B
	@V
	def EK(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=By(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,I=H,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is H or L<B:B,I=L,J
		return B+DB(D)+12.*Bv(D)[0],I
	def l(fbits,nbits,Ns):B=E(Ns,A);C,D=EK(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def EL(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V
	def Cn(n,base,iA,mesh,kmax=Cs):
		F=mesh;G=base;D=(n-G)/F;K=[log1p(D/(G+A*D))if A<iA else B for A in C(F)];L=[log1p(D/(G+A*D))if A>=iA else B for A in C(F)];E=[[A]]
		for M in C(1,kmax+1):E.append([A/M for A in _conv(E[-1],K)])
		N=[[A],L];I={}
		for H in C(kmax+1):
			for J in C(2):I[H,J]=E[H]if J==0 else _conv(E[H],N[1])
		return I,D
	@V
	def EM(m,base,n,iA,mesh,alpha,kmax=Cs):
		U=kmax;J=base;f,V=Cn(n,J,iA,mesh,U);Z=[[B,B]for A in C(U+1)];L=D(e);g,h,i,j,a=S.sumprod,e.__getitem__,AJ.sub,AJ.mul,At.repeat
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
	def Ay(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return EI((m+C)/A)
		D=EM(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	@V
	def Az(m,base,n,iA,kA,kB,mesh,alpha):
		V=alpha;L=base;m=floor(m)
		if n<=L:return EJ((m+V)/L)
		b,Q=Cn(n,L,iA,mesh,kA);M=B;N=D(e);W=A/(L*T);I=Q*W;c,d,f,g,X=S.sumprod,e.__getitem__,AJ.sub,AJ.mul,At.repeat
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
	def o(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(floor(m),base,T,512))
	ET=E(B,Bz[Y][3]+Bz[R][3]-A);AB=ET*Ck
	def AC(side,m,n,iA,kA,kB,alpha,slack,jb=J):B=alpha;D=P(floor((slack-A-m/128.)*ER));F,H,I,K=Bz[side];C=lambda xg:Az(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;J=G(H[E(0,D-ES[0]):])*C(128.)+G(B*C(64.*A)for(A,B)in d(I,2));return J/(Ay(m,jb,n,iA,kA,kB,c,B)*F)
	def EU(nf,ng,n,iA,kA,kB,slack):C=slack;D=AC(Y,ceil(nf),n,iA,kA,kB,AZ,C);F=AC(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*AB
	@V
	def f(u4,u_main,bskip=B,a0=300,a1=590,bs_b=J):
		G=bskip;M=u4/4.;H=B
		for E in C(a0,K(a1,P(I(10*bs_b)))):
			J=E/1e1;D=J+.1;N=2.**(log2_rels-D)*EF*Cm(u_main,D/Bx);L=N*(A-peel_h);F=A if G_HI_ONE_ON and E>=544 else exp(-L)if L<1e2 else B
			if G>B and E>=P(I(10*CT_CUT)):F=K(A,F+G)
			H+=Cm(M,D/bs_b)*log(D/J)*F
		return H
	Ac,z=nf_main/Bx,ng_main/Bx
	def EV(nf,ng):return(f(ceil(4.*nf/J),Ac,B)if nf else B)+(f(ceil(4.*ng/J),z,y)if ng else B)
	EW=2.*2.**DA(J);D0=2.**DA(J);D3=E(A[1]for A in QBINS);D4=E(A[2]for A in QBINS);B_={};D5={};D6={};Ad={};D7=CT_CUT;p=P(I(10*D7));EX,EY,EZ,C1,Ea,C2,Eb={},{},{},{},{},{},{};import fd_bounds as Ec,model_bn254_v6 as C3
	@V
	def D8(R_,tg_):
		if DESC_B1_6D6D_ON:return Ec.desc_b1_6d6d_cost(R_,tg_,O[R_],SIEVE_HIT,SCAN,ZERO,BOUND_CELL_Q2_ON,Cy,C3.C_LIST_B1,C3.C_B1C_ROW,C3.C_HIT_LO,DA)[0]
		return 2.*log(tg_/8.)*SIEVE_HIT+SCAN+ZERO+(.21875+148./(.7087*R_)if BOUND_CELL_Q2_ON else Cy)
	def D9(key_f,key_g):
		d=key_f;e={Y:[],R:[]};k=1e99;m=B;n=d in s and key_g in s and D(s[d])==590-p
		for AF in C(590-p)if n else(0,):
			for(J,Ae)in((Y,d),(R,key_g)):
				if n:L=p+AF;q=L+1;G,W,r=s[Ae][AF];u,T=divmod(r,10)if r>=10 else(r,K_BOT)
				else:L=p;q=590;G=BOT_R;W=p;u=0;T=1
				Z=L/1e1;g=q/1e1;F=W/1e1;Af=2.*2.**DA(F);AG=2.**DA(F);AH=log2(O[G]);h=(g+AH)/12.;AJ=(Z+AH)/12.;M=AK=AL=AM=AN=AO=AP=B
				for((U,Ag,Ah),(Ai,Aj))in X(QBINS,QBINS_LO):Ak=DF*h+Ag-(Z if J==Y else B);Al=12.*h+LOG2U6+Ah-(Z if J==R else B);M+=U*Ay(Ak,F,F,0,0,0,c,AZ)*Ay(Al,F,F,0,0,0,c,ALPHA_G);i=DF*AJ+Ai-(g if J==Y else B);j=12.*AJ+LOG2U6+Aj-(g if J==R else B);AK+=DAG_SURV_X*U*o(i,F,A3)*o(j,F,A3);AL+=DAG_SURV_X*U*o(i,F,64.);AM+=DAG_SURV_X*U*o(j,F,64.);AN+=U*Az(i,F,F,0,0,0,c,AZ);AO+=U*Az(j,F,F,0,0,0,c,ALPHA_G);AP+=DAG_SURV_X*U*o(i,F,0)*o(j,F,0)
				H=DF*h+D3-(Z if J==Y else B);I=12.*h+LOG2U6+D4-(Z if J==R else B);v,w=ceil(4.*H/F),ceil(4.*I/F);AQ=f(v,Ac,B,300,p,F)+f(w,z,y,300,p,F)
				if W>L:AQ+=f(v,Ac,B,L,W,F)+f(w,z,y,L,W,F)
				P=O[G]*M*C6*(A-(A-t)*((H+I)/2e1))*E(B,A-AQ);Am=Ab(F,H,t);An=Ab(F,I,t);x=S=A0=B
				if n:
					for AR in C(K(L,W)-p):A1,A2,_,A4,A5,_,A6=e[Y][AR];V=f(v,Ac,B,A1,A2,F);x+=V*A5;S+=V*A4;A0+=V*A6;A1,A2,_,A4,A5,_,A6=e[R][AR];V=f(w,z,y,A1,A2,F);x+=V*A5;S+=V*A4;A0+=V*A6
				AS=.21875+148./(.7087*G)if BOUND_CELL_Q2_ON else Cy;AT=D8(G,F);AU=.5*(AT-SCAN-ZERO-AS)+SCAN+ZERO+AS;A7=2.*BL*(ceil(E(H,I)/64.)*5.+1e1)+Am+An;A8=K(O[G],O[G]*(AP+M))
				if u==1:P*=E(B,A-AC(Y,ceil(H),F,0,0,0,AZ,64.,F))*AB;a=O[G]*(AL+M);b=O[G]*(AN+M);A9=BK+O[G]*AU+AG*PAIR_SETUP+a*(.5*NORMS+.5*TDIV+l(F,H,a))+b*(.5*NORMS+.5*TDIV+l(F,I,E(b,A))+IDEAL)+A8*A7+2**40;AA='1f'
				elif u==2:P*=E(B,A-AC(R,ceil(I),F,0,0,0,ALPHA_G,64.,F))*AB;a=O[G]*(AM+M);b=O[G]*(AO+M);A9=BK+O[G]*AU+AG*PAIR_SETUP+a*(.5*NORMS+.5*TDIV+l(F,I,a))+b*(.5*NORMS+.5*TDIV+l(F,H,E(b,A))+IDEAL)+A8*A7+2**40;AA='1g'
				else:P*=E(B,A-AC(Y,ceil(H),F,0,0,0,AZ,A3,F)-AC(R,ceil(I),F,0,0,0,ALPHA_G,A3,F))*AB;AD=O[G]*(AK+M);Ao=NORMS+TDIV+l(F,H,AD)+l(F,I,AD)+IDEAL;A9=BK+O[G]*AT+Af*PAIR_SETUP+AD*Ao+A8*A7+2**40;AA='2s'
				AV=E(C5,(A+BJ*P/AY)**-AY)if P>B else A;AE=K(A,T*AV+S**T+T*(T-1)//2*P_REP);AW=(A-S**T)/(A-S)if S>1e-12 and S<A else N(T)if S>=A else A;AX=A9+AW*x;Aa=A+AW*A0;e[J].append((L,q,G,AE,AX,P,Aa));k=K(k,P);m=E(m,AE)
				if d==_A:Ad[(Z,g),J]=Q(how=AA,R=G,mu=P,p0=AV,phi_dag=AE,c_det=Aa,W_log2=log2(AX/AI))
		return e,k,m
	A0,Ed,Ee=D9(_A,_C);DC,_,_=D9(_D,_E)
	for m in(Y,R):DD=[A for A in A0[m]if A[1]<=570]or A0[m][:1];DE=[A for A in A0[m]if A[1]>570]or A0[m][-1:];EX[m]=E(A[3]for A in DD);C1[m]=E(A[3]for A in DE);EY[m]=E(A[4]for A in DD);Ea[m]=E(A[4]for A in DE);EZ[m]=C2[m]=K(A[5]for A in A0[m]);Eb[m]=E(A[6]for A in A0[m])
	def C7(u4,um,bs,sd,tbl=H):
		K=A0 if tbl is H else tbl
		if BOT_SUBBINS_ON:
			F=G=I=B
			for(N,O,P,Q,R,P,S)in K[sd]:A=f(u4,um,bs,N,O);F+=A*R;G+=A*Q;I+=A*S
			return F,G,I
		F=G=I=B;L=K[sd]
		for M in C(0,D(L),10):J=L[M:M+10];A=f(u4,um,bs,J[0][0],J[-1][1]);F+=A*E(A[4]for A in J);G+=A*E(A[3]for A in J);I+=A*E(A[6]for A in J)
		return F,G,I
	from bisect import bisect_left as Ef;BP={Y:[],R:[]};DG={Y:[],R:[]};DH={Y:[],R:[]};DI={Y:[],R:[]}
	def C8(arr,xs,lim):A=Ef(xs,lim-1e-09);return arr[A-1]if A else B
	def Ae(s,lim):return C8(DG[s],BP[s],lim)
	def Af(s,lim):return C8(DH[s],BP[s],lim)
	def Ag(s,lim):return C8(DI[s],BP[s],lim)
	for(u,BQ,g,A_,A7,Z,b,h,C9)in EG:
		assert A_<=u and(A_<u or Z==0 and b==0),f"non-decreasing DAG edge at ({u},{g})";DJ,AK=divmod(C9,10)if C9>=10 else(0,E(1,C9));U=N(A_);DK=log2(O[h]);BR=(BQ+DK)/12.;DL=(u+DK)/12.;Eg=(U-J)/c if U>J else B;v=J+A7*Eg if U>J else J;DM=Z*v+b*U+A3;BS=Z*v+b*U+64.;CA=ceil(Z*(F(P(J))+(F(A7*(A_-P(J)),c)if U>J else 0))+b*A_);w=DN=DO=DP=DQ=DR=DS=B
		for((AL,Eh,Ei),(Ej,Ek))in X(QBINS,QBINS_LO):El=DF*BR+Eh-(u if g==Y else B);Em=12.*BR+LOG2U6+Ei-(u if g==R else B);w+=AL*Ay(El,J,U,A7,Z,b,c,AZ)*Ay(Em,J,U,A7,Z,b,c,ALPHA_G);BT=DF*DL+Ej-(BQ if g==Y else B);BU=12.*DL+LOG2U6+Ek-(BQ if g==R else B);DN+=DAG_SURV_X*AL*o(BT,J,DM)*o(BU,J,DM);DO+=DAG_SURV_X*AL*o(BT,J,BS);DP+=DAG_SURV_X*AL*o(BU,J,BS);DQ+=AL*Az(BT,J,U,A7,Z,b,c,AZ);DR+=AL*Az(BU,J,U,A7,Z,b,c,ALPHA_G);DS+=DAG_SURV_X*AL*o(BT,J,CA)*o(BU,J,CA)
		A1=DF*BR+D3-(u if g==Y else B);A2=12.*BR+LOG2U6+D4-(u if g==R else B);En=A-(A-t)*((A1+A2)/2e1+2.*(Z+b));Eo=f(ceil(4.*A1/J),Ac,B,300,p)+f(ceil(4.*A2/J),z,y,300,p);Ep,Eq,Er=C7(ceil(4.*A1/J),Ac,B,Y,DC);Es,Et,Eu=C7(ceil(4.*A2/J),z,y,R,DC);Ah=O[h]*w*C6*En*E(B,A-Eo);Ev=Ab(J,A1,t);Ew=Ab(J,A2,t);DT=.21875+148./(.7087*h)if BOUND_CELL_Q2_ON else Cy;DU=D8(h,J);DV=.5*(DU-SCAN-ZERO-DT)+SCAN+ZERO+DT;Ex=2.*BL*(ceil(E(A1,A2)/64.)*5.+1e1);CB=Ex+2.*(Ax(J,v,CA,t)+(Z+b)*PRIME)+Ev+Ew;CC=K(O[h],O[h]*(DS+w))
		if DJ==1:Ah*=E(B,A-AC(Y,ceil(A1),U,A7,Z,b,AZ,64.))*AB;B0=O[h]*(DO+w);B1=O[h]*(DQ+w);CD=BK+O[h]*DV+D0*PAIR_SETUP+B0*(.5*NORMS+.5*TDIV+l(J,A1,B0)+(Ax(J,v,BS,t)+(Z+b)*PRIME))+B1*(.5*NORMS+.5*TDIV+l(J,A2,E(B1,A))+IDEAL)+CC*CB+2**40;CE='1f'
		elif DJ==2:Ah*=E(B,A-AC(R,ceil(A2),U,A7,Z,b,ALPHA_G,64.))*AB;B0=O[h]*(DP+w);B1=O[h]*(DR+w);CD=BK+O[h]*DV+D0*PAIR_SETUP+B0*(.5*NORMS+.5*TDIV+l(J,A2,B0)+(Ax(J,v,BS,t)+(Z+b)*PRIME))+B1*(.5*NORMS+.5*TDIV+l(J,A1,E(B1,A))+IDEAL)+CC*CB+2**40;CE='1g'
		else:Ah*=EU(A1,A2,U,A7,Z,b,A3);CF=O[h]*(DN+w);Ey=NORMS+TDIV+l(J,A1,CF)+l(J,A2,CF)+IDEAL;CD=BK+O[h]*DU+EW*PAIR_SETUP+CF*Ey+CC*CB+2**40;CE='2s'
		Ez=E(C5,(A+BJ*Ah/AY)**-AY)if Ah>B else A;Ai=K(A,Z*(Af(Y,v)+Af(R,v))+b*(Af(Y,U)+Af(R,U))+Eq+Et);DW=K(A,AK*Ez);E_=AK*(AK-1)//2*P_REP;BV=K(A,DW+Ai**AK+E_);BW=(A-Ai**AK)/(A-Ai)if Ai>1e-12 and Ai<A else N(AK)if Ai>=A else A;BX=CD+BW*(Z*(Ae(Y,v)+Ae(R,v))+b*(Ae(Y,U)+Ae(R,U))+Ep+Es);BY=A+BW*(Z*(Ag(Y,v)+Ag(R,v))+b*(Ag(Y,U)+Ag(R,U))+Er+Eu);BZ=u,BQ;B_[BZ,g]=BX;D5[BZ,g]=BV;D6[BZ,g]=BY;Ad[BZ,g]=Q(how=CE,R=h,k=AK,mu=Ah,p0=DW,phi_dag=BV,c_det=BY,W_log2=log2(BX/AI));CG=BP[g];Ba=DG[g];Bb=DH[g];Bc=DI[g];assert not CG or u>=CG[-1];CG.append(u);Ba.append(BX if not Ba or BX>Ba[-1]else Ba[-1]);Bb.append(BV if not Bb or BV>Bb[-1]else Bb[-1]);Bc.append(BY if not Bc or BY>Bc[-1]else Bc[-1])
	AM,CH,AD,Fk=Cl;B2,A8=EH;AN=(AM-J)/c;Aj=J+CH*AN;n=J+B2*AN;import fd_bounds as CI;B3=BOOT_KM if BOOT_2GATE_ON else 0;Bd=BOOT_TAU2 if BOOT_2GATE_ON else B;DX=J+B3*AN if B3 else Aj;B4=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>B2 and BOOT_KM1<B3 and BOOT_TAU15>Bd;DY=BOOT_KM1 if B4 else 0;DZ=BOOT_TAU15 if B4 else B;F0=J+DY*AN if B4 else DX;Da=bool(BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES);B5=M(BOOT_SG_GATES)if Da else((DY,DZ),(B3,Bd))if B4 else((B3,Bd),)if BOOT_2GATE_ON else();F1,F2=CI.df_sg(J,N(AM),CH,AD,c,B2,A8,B5)
	@V
	def AO(m):
		V,E=F1,F2;N=B;O,I,M,W,X=D(e),J*T,ceil,S.sumprod,e.__getitem__;Y,Z,a,P=AJ.sub,AJ.mul,AJ.truediv,At.repeat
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
	A4=s[Cr];AE=Cv+LOG2U6;AF=ceil(A4['ng_hi'])
	@V
	def CJ(m):return D1*(A-.001*(m/2e1+2.*(AD+1)))*C6*AB*.5*E(B,A-f(ceil(4.*m/J),z,y,300,p))
	@V
	def Be(m):return K(A,D2*BI(m-C4,n,A8,512))
	F3=AX.lru_cache(H)(lambda m_,t_:BI(m_,n,t_,512));Db=[B2]+[A[0]for A in B5]+[CH];Bf=[A8]+[A[1]for A in B5];CK=[J+A*AN for A in Db];i=D(Bf);F4=[H]+[CI.joint_u2(J,AN,c,B2,Db[A],A8,n,_conv)for A in C(1,i)];F5=[H]+[[(K(A8,B+8)+C4,K(A8-B,Bf[A]),C)for(B,C)in F4[A]]for A in C(1,i)]
	@V
	def Ak(ix,m):
		if ix==0:return Be(m)
		C=Ak(ix-1,m);A=B
		for(D,E,F)in F5[ix]:A+=F*F3(m-D,E)
		return K(C,D2*A)
	import model_bn254_v6 as F6;Bg=Bv(1975)[0];F7=(1<<31)*Bg;Dc=lambda da,db:F6.ntt3_F(63*(da+db+1))+(da+db+1)*4.*Bg;F8=G((1<<31-A)*6.*Dc(1<<A,1<<A)for A in C(32));F9=G((1<<32-A)*G(2.*Dc(2<<A,2<<A)for A in C(A))for A in C(1,32));Bh=F7+F8+F9+(1<<32)*(1224500+2.*Bg)+61.*(1<<32)*Bg+1975.*IDEAL;B6=N(1<<59);assert Bh<B6 and log2(Bh)<=58.324;Al=64;Dd=10611996;AP=Dd;De=0
	for Df in C(2,Al+1):
		while AP%Df==0:AP//=Df
	for A5 in C(1,Al):
		CL=1
		for CM in C(1,Al+1):CL=CL*(A5*Al+CM)%Dd
		if S.gcd(AP,CL%AP)>1:
			De+=1
			for Dg in C(A5*Al+1,(A5+1)*Al+1):
				while AP%Dg==0:AP//=Dg
	assert AP==1 and De==2;A9=lambda a,b,n:[G(a[B]*b[A-B]for B in C(E(0,A-D(b)+1),K(D(a),A+1)))%n for A in C(D(a)+D(b)-1)]
	def FA(m,d,n):
		B=[1];A=1;H=m[::-1]
		while A<d:A<<=1;E=H[:A];assert D(E)+D(B)-1<=2*A+1;F=A9(E,B,n)[:A];G=[((2 if A==0 else 0)-F[A])%n for A in C(D(F))];assert D(B)+D(G)-1<=2*A+1;B=A9(B,G,n)[:A]
		return B[:d]
	def Bi(a,b,n):
		E,A=D(a)-1,D(b)-1
		if E<A:return a[:]
		B=E-A+1;F=FA(b,B,n);G=a[::-1][:B];assert D(G)+D(F)-1<=2*A+1;H=A9(G,F,n)[:B][::-1];assert D(H)+D(b)-1<=2*A+1;I=A9(H,b,n);return[(a[A]-(I[A]if A<D(I)else 0))%n for A in C(A)]
	Am=13199;CN=[1]
	for CM in C(1,9):CN=A9(CN,[CM,1],Am)
	AQ=[[[-A*8%Am,1]for A in C(8)]]
	while D(AQ[-1])>1:AQ.append([A9(AQ[-1][2*A],AQ[-1][2*A+1],Am)for A in C(0,D(AQ[-1])//2)])
	CO=[Bi(CN,AQ[-1][0],Am)]
	for Dh in reversed(AQ[:-1]):CO=[Bi(CO[A//2],Dh[A],Am)for A in C(D(Dh))]
	assert[A[0]for A in CO]==[S.prod(A*8+B for B in C(1,9))%Am for A in C(8)];CP=l(n,AF,2.**Cu);AR=[Ab(n,AF,.999)+Ax(n,CK[1],Bf[0],.999)+(AD+1)*PRIME+(B if BOOT_2GATE_ON else B6)]+[Ax(CK[A],CK[A+1],Bf[A],.999)for A in C(1,i)];FB=AR[0];FC=AR[1]if i>1 else B;FD=AR[-1]if i>2 else B;CQ=(C_LLL_CAP if BOOT_1CAND_CAP_ON and FIX_LLL<=DESCBK_NEW[_B]else FIX_LLL)+EN+(BOOT_K_TRY if BOOT_1CAND_CAP_ON else 144.)*(NORMS+EO)+EQ;r=[];An=[];AS=[];CR=[];Ao=[];Ap=[[]for A in C(i)];CS=K(CJ(A)for A in C(1,AF+1))
	for B7 in A4[AV]:
		Bj=[AO(ceil(AE+A/1e2+.005))for A in B7[3]];CT=G(Bj);BW=[floor(AE+A/1e2-.005)for A in B7[3]];CU=[G(Ak(A,B)for B in BW)for A in C(i)];r.append(CT);CR.append((CT*CT-G(A*A for A in Bj))/2.);Ao.append(CU[0])
		for Di in C(i):Ap[Di].append(CU[Di])
		An.append(CQ+D(Bj)*(CP+IDEAL+Cx)+G(CU[A]*AR[A]for A in C(i)));AS.append(D(Bj))
	L=D(r);AG=G(r)/L;AA=G(An)/L;Bk=G(CR)/L;Dj=G(AS)/L;Bl=sqrt(G((A-AG)**2 for A in r)/(L-1));Bm=sqrt(G((A-AA)**2 for A in An)/(L-1));Dk=Bl/sqrt(L);Dl=Bm/sqrt(L);FE=G(((A-AG)/Bl)**3 for A in r)/L;FF=G(((A-AG)/Bl)**4 for A in r)/L;FG=G(((A-AA)/Bm)**3 for A in An)/L;FH=G(((A-AA)/Bm)**4 for A in An)/L;Bn=AG-3.*Dk;FI=AA+3.*Dl;Dm=Dj-3.*sqrt(G((A-Dj)**2 for A in AS)/(L-1)/L);Dn=sqrt(G((A-Bk)**2 for A in CR)/(L-1)/L);Do=2.**Cw*(Bk+3.*Dn)/(Bn/BA);A6=[ceil(AE+B/1e2+.005)for A in A4[AV]for B in A[3]];Dp=[(log2(AO(A))-log2(AO(A+8)))/8. for A in C(K(A6)-80,E(A6)+1,8)];Dq=K(Dp);Dr=E(Dp);Bo=CV=H
	for B8 in(Dq,Dr):
		B9=A
		for BB in A4[C0]:B9*=(A-A/BB)/(A-BB**(B8-A))
		Ds=[G(AO(ceil(AE+A/1e2+.005))*2.**(B8*(B/1e2+BOOT_ALPHA_G))for(A,B)in X(A[3],A[5]))/B9 for A in A4[AV]];CW=G(Ds)/G(r);Dt=sqrt(G((A-CW*B)**2 for(A,B)in X(Ds,r))/(L-1)/L)/AG
		if Bo is H or CW-3.*Dt<Bo-3.*CV:Bo,CV=CW,Dt
	FJ=W(Be(A)>=Be(A+1)for A in C(K(A6)-2,E(A6)+1))and W(AO(A)>=AO(A+1)for A in C(K(A6),E(A6)+1));Aq=AX.lru_cache(H)(lambda m:BI(m,n,A8,512));Du=[floor(AE+B/1e2-.005)for A in A4[AV]for B in A[3]];CX=[(log2(Aq(A))-log2(Aq(A+8)))/8. for A in C(K(Du)-90,E(Du)+1,8)];Dv=K(CX);Bp=B
	for B8 in(K(CX),E(CX)):
		B9=A
		for BB in A4[C0]:B9*=(A-A/BB)/(A-BB**(B8-A))
		Dw=[G(Be(floor(AE+A/1e2-.005))*2.**(B8*B/1e2)for(A,B)in X(A[3],A[5]))/B9 for A in A4[AV]];Dx=G(Dw)/G(Ao);FK=sqrt(G((A-Dx*B)**2 for(A,B)in X(Dw,Ao))/(L-1)/L)/(G(Ao)/L);Bp=E(Bp,Dx+3.*FK)
	FL=2.**(A+1e1*Dv)/Bp;Ar=[B]*161;Ar[0]=A;CY={}
	for BC in A4[C0]:
		if BC<=256:
			BD=[B]*161;CZ=A;Dy=A/BC;FM=A-Dy;A5=0;FN=log2(BC)
			while CZ>1e-13:
				AT=P(I(A5*FN))
				if AT>160:break
				Bi=FM*CZ
				for BE in C(161-AT):BD[BE+AT]+=Ar[BE]*Bi
				CZ*=Dy;A5+=1
			Ar=BD
		else:Bq=P(I(log2(BC)));CY[Bq]=CY.get(Bq,B)+A/BC
	for(Bq,Dz)in a(CY.items()):
		BD=[B]*161;Ca=exp(-Dz);A5=0
		while Ca>1e-14:
			AT=A5*Bq
			if AT>160:break
			for BE in C(161-AT):BD[BE+AT]+=Ar[BE]*Ca
			A5+=1;Ca*=Dz/A5
		Ar=BD
	Cb={}
	for(FO,w)in d(Ar):
		if w>1e-08:D_=FO+1&~1;Cb[D_]=Cb.get(D_,B)+w
	E0=AW(Cb.items());Cc=AX.lru_cache(H)(lambda m:AO(m-BOOT_ALPHA_G));FP=AX.lru_cache(H)(lambda m:G(B*Cc(m-A)for(A,B)in E0));FQ=AX.lru_cache(H)(lambda m:G(B*Aq(m-A)for(A,B)in E0));Cd=[];Ce=[];Br=[]
	for B7 in A4[AV]:
		E1=E2=A9=B
		for(E3,FR)in X(B7[3],B7[5]):Cf=ceil(AE+E3/1e2+.005);Bs=floor(AE+E3/1e2-.005);E4=P(I(FR/1e2))+1&~1;E1+=Cc(Cf-E4)*(Cc(Cf)/FP(Cf));E2+=Aq(Bs-E4)*(Aq(Bs)/FQ(Bs));A9+=Aq(Bs)
		Cd.append(E1);Ce.append(E2);Br.append(A9)
	E5=G(Cd)/G(r);FS=sqrt(G((A-E5*B)**2 for(A,B)in X(Cd,r))/(L-1)/L)/(G(r)/L);E6=G(Ce)/G(Br);FT=sqrt(G((A-E6*B)**2 for(A,B)in X(Ce,Br))/(L-1)/L)/(G(Br)/L);E7=[CQ+AS[A]*(CP+IDEAL+Cx)+4.*G(Ap[B][A]*AR[B]for B in C(i))for A in C(L)];E8=G(E7)/L;E9=E8+3.*sqrt(G((A-E8)**2 for A in E7)/(L-1)/L);Au=CS*(Bn/BA)*(A-Do);Fl=Bn;FU=EV(B,AF);Fm=G(Ao)/G(AS);Av=FI;BF=(2.**Cu+144.)/Dm*Av;Bt=2.*EL(n)+EP;Bu=AD*Ae(R,Aj)+Ae(R,N(AM));Aw=AD*Af(R,Aj)+Af(R,N(AM));Bw=AD*Ag(R,Aj)+Ag(R,N(AM));BG=a(A[0]for A in B_ if A[1]==R);Cg=Q(on=q(Cz),rows=BG,w_vals=[B_[A,R]for A in BG],phi_vals=[D5[A,R]for A in BG],c_vals=[D6[A,R]for A in BG],params=Q(LB=J,x_ea=n,nA=Aj,nB=N(AM),kA=AD,tau=A8));AU,Aa,BN=Bu,Aw,Bw
	if Cz:FV=M((J+A*AN,B)for(A,B)in B5);EA=2 if BOOT_KNAP_S4_ON else 1;EB,EC,ED=[CI.boot_gate_knapsack_sg(BG,Cg[A],J,n,Aj,N(AM),AD,A8,FV,sc=EA)for A in(Cq,Cp,Co)];AU=K(BM(EB[0]),Bu);Aa=K(BM(EC[0]),Aw);BN=K(BM(ED[0]),Bw);Cg.update(w_cfg=EB[1],phi_cfg=EC[1],c_cfg=ED[1],sc=EA)
	Ch,Ci,Cj=C7(ceil(4.*AF/J),z,y,R);FW=abs(G(f(ceil(4.*AF/J),z,y,A,B)for(A,B,*C)in A0[R])-f(ceil(4.*AF/J),z,y,p,P(I(1e1*J))));AU+=Ch;Bu+=Ch;Aa+=Ci;Aw+=Ci;BN+=Cj;Bw+=Cj;x=A/(A-Aa)if Aa<A else H;FX=A/(A-Aw)if Aw<A else H;FY=x/Au;FZ=Av/Au+BF+AU+(B6 if BOOT_2GATE_ON else B);Fa=Bt+x*FZ;EE=2.*Fa/AI;Fb=CS*(Bn/(2.*BA)-2.**Cw*(Bk+3.*Dn));Fc=log2(2.*(Bt+x*(Av/Fb+BF+AU))/AI);Fd=log2(2.*(Bt+x*(E9/Au+BF*E9/Av+AU))/AI);Fe=log2(EE);Ff=EE/2.**Ct;Fg=log2(2.*x*AU/AI);Fh=log2(2.*(Bt+x*(Av/Au+BF))/AI);return Q(ok=Aa<=.6 and x is not H and x<5. and Bh<B6,mode='pure_k1_boole_wald_iid_dp_boot',nodes=D(Ad),lb=J,nb_r=AY,nb_alpha=BJ,p0_floor=C5,base_prim=Ck,counted_frac=AB,two_log=Fe,desc_cap_log2=Ct,markov_cap_fail=Ff,two_dag=Fg,two_boot_exp=Fh,boot_split_ps_ir_log2=I(log2(Bh),3),boot_split_det_charge_log2=I(log2(B6),3),boot_cfg=AW(Cl),boot_dp_lattices=L,boot_dp_mean_k=G(AS)/L,boot_dp_E_mean=AG,boot_dp_E_se=Dk,boot_dp_E_cv=I(Bl/AG,4),boot_dp_E_min_ratio=I(K(r)/AG,4),boot_dp_E_skew=I(FE,3),boot_dp_E_kurt=I(FF,2),boot_dp_W_mean_log2=log2(AA),boot_dp_W_se_rel=Dl/AA,boot_dp_W_cv=I(Bm/AA,4),boot_dp_W_max_ratio=I(E(An)/AA,4),boot_dp_W_skew=I(FG,3),boot_dp_W_kurt=I(FH,2),boot_dp_K_min=K(AS),boot_dp_K_lo=Dm,boot_dp_Q_mean=Bk,boot_dp_pair_loss=Do,boot_dp_strip_ir=CP,boot_dp_cst_min=CS,boot_dp_cst_used_min_max=[K(CJ(A)for A in set(A6)),E(CJ(A)for A in set(A6))],boot_dp_slope_lo=Dq,boot_dp_slope_hi=Dr,boot_dp_first_moment_factor=Bo,boot_dp_first_moment_factor_se=CV,boot_dp_surv_monotone=FJ,boot_dp_ecm_ir=FB,boot_dp_fix_ir=CQ,boot_dp_surv_per_lattice=G(Ao)/L,boot_charge=BA,boot_two_log_if_charge8=Fc,boot_two_log_if_survivors_x4=Fd,boot_dp_overshoot_share=BF/(Av/Au),boot_dp_ecm_share_of_W=G(G(Ap[A][B]*AR[A]for A in C(i))for B in C(L))/L/AA,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(B4),boot_sg_on=q(Da),boot_sg_n_gates=i,boot_sg_gates=[list(A)for A in B5],boot_sg_surv_per_lat=[G(A)/L for A in Ap],boot_sg_ecm_per_lat=AR,boot_3gate_b_mid1=F0,boot_3gate_tau15=DZ,boot_3gate_g15_surv=G(Ap[1])/L if i>1 else B,boot_3gate_g15_ecm_ir=FC,boot_2gate_b_mid=DX,boot_2gate_tau2=Bd,boot_2gate_g2_surv=G(Ap[-1])/L if i>2 else B,boot_2gate_g2_ecm_ir=FD,boot_2gate_mono=W(Ak(A,B)>=Ak(A,B+1)and(A==0 or Ak(A,B)<=Ak(A-1,B))for A in C(i)for B in C(K(A6)-2,E(A6)+1)),bot_subbins_on=q(BOT_SUBBINS_ON),bot_subbins_n=D(A0[Y])+D(A0[R]),bot_subbins_part_err=FW,bot_subbins_mu_min=Ed if BOT_SUBBINS_ON else K(C2.values()),bot_subbins_p0_max=Ee if BOT_SUBBINS_ON else E(C1.values()),boot_dp_surv_slope_lo=Dv,boot_dp_surv_smallprime_factor=Bp,boot_dp_surv_margin=FL,boot_dp_first_moment_exact_nl=I(E5,4),boot_dp_first_moment_exact_nl_se=I(FS,4),boot_dp_surv_exact_nl=I(E6,4),boot_dp_surv_exact_nl_se=I(FT,4),boot_dp_ng_hi=AF,boot_x_ea=I(n,4),boot_root_retained_bytes_log2=I(log2(By(0,n,A)/8.),4),boot_root_bytes_log2=I(log2(8.*By(0,n,A)/8.),4),boot_prob=Au,boot_miss=FU,phi_dag_one=Aa,p_boot_tree=Aa,e_runs_per_log=x,e_trials_per_log=FY,c_det_one=BN,w_dag_one=AU,w_dag_one_wc=Bu,phi_dag_one_wc=Aw,e_runs_per_log_wc=FX,c_det_one_wc=Bw,boot_knap=Cg,bot_jcut=D7,bot_r=(BOT_R,),bot_mu=C2,bot_p0=C1,bbw=Ch,bbp=Ci,bbc=Cj,p_node_abort=B,p_repeat_loss=2.*x*BN*6.*P_REP,p_descent_fail=2.*x*BN*6.*P_REP,repeat_prob=6.*P_REP,mu_min=K(A['mu']for A in Ad.values()),p0_max=E(A['p0']for A in Ad.values()),p0_min=K(A['p0']for A in Ad.values()))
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
				if P==1:M[:]=k(int.__sub__,M,e);F[:D]=k(int.__sub__,F[:D],i[:D])if D else[]
				elif P==-1:M[:]=k(int.__add__,M,e);F[:D]=k(int.__add__,F[:D],i[:D])if D else[]
				else:M[:]=[A-P*B for(A,B)in y(M,e)];F[:D]=[A-P*B for(A,B)in y(F[:D],i[:D])]if D else[]
				u=N-P*L;F[D]=u
				if u>=a or u<=-a:Y=Z(u).bit_length();a=1<<Y
				if D:
					_mx=E(F[:D]);_mn=min(F[:D])
					if _mx>=a or _mn<=-a:Y=E(Z(_mx).bit_length(),Z(_mn).bit_length());a=1<<Y
				AG=(Z(P).bit_length()+63)//64;A8=(L.bit_length()+63)//64;n+=12*A8*A8+(D+1)*5*AG*A8+240*AG
			if A6:
				for V in C(A):
					if 2*Z(F[V])>K[V+1]:A6=J;break
			X,f,g,b=K[A],K[A-1],K[A+1],F[A-1];h=(X.bit_length()+63)//64;n+=15*h*h;t=f*g+b*b
			if A2*t<A1*X*X:
				B[A-1],B[A]=M,B[A-1];j=R[A-1];A3=A-1
				if A>1:j[:A3],F[:A3]=F[:A3],j[:A3]
				for d in C(A+1,c):
					U=R[d];l,m=U[A3],U[A];w,AS=AM(l*b+m*f,X);x,AT=AM(l*g-m*b,X)
					if AS or AT:A5+=1
					U[A3]=w;U[A]=x
					if w>=a or w<=-a:Y=Z(w).bit_length();a=1<<Y
					if x>=a or x<=-a:Y=Z(x).bit_length();a=1<<Y
				n+=(c-1-A)*44*h*h;AH,AU=AM(t,X)
				if AU:A5+=1
				K[A]=AH;n+=12*h*h
				if AH>AC[A]:AF=J
				AD+=1;A7=A>1;A=A3 if A>1 else 1
			else:A7=J;A+=1
	if not W(2*Z(R[A][B])<=K[B+1]for A in C(1,c)for B in C(A)):A6=J
	z=E(A.bit_length()for A in AC[1:]);T=(z+63)//64;o=(ceil(1.5*z+9)+63)//64;A0=(z+9+63)//64;A9=(ceil(.5*z+9)+63)//64;p=ceil(AP/log2(1e1/9.));AV=11*(12*o*T+60*A0*A9)+275*A0*T;AX=12*o*T+60*A0*A9+22*T;AY=15*T*T;AZ=12*T*T+440*o*T;AI=(p+11)*AV+p*AX+(2*p+11)*AY+p*AZ+6188*T*T;return B,Q(swaps=AD,swap_back_sr_updates=AE,s_max_det=p,monotone_d_ok=AF,inductive_sr_inv_ok=A6,exact_div_errors=A5,max_d_bits=A4,max_d_limbs=(A4+63)//64,max_lam_bits=Y,max_lam_limbs=(Y+63)//64,uniform_limbs=[T,o,A0,A9],obs_within_uniform=(Y+63)//64<=o and(A4+63)//64<=T,measured_limb_ir_log2=I(log2(E(1,n)),2),wc_det_ir_int=AI,wc_det_ir_log2=ceil(log2(AI)*1e2)/1e2,d_vec=K)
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
	A8=E(b[A][A]for A in C(6));Aq=[A**(2*B)*V[B-1]for B in C(1,7)]+[A**12*V[5]*c**(B-6)*V[B-7]for B in C(7,13)];Ar=[X*X*BJ[A-1]for A in C(1,13)];BK=[((1<<59)-1)**2]*12;BL=[1764**A*V[A-1]for A in C(1,7)]+[1764**6*V[5]*1000**(A-6)*V[A-7]for A in C(7,13)];i=S.isqrt(1<<133);At=[i*i*BL[A-1]for A in C(1,13)];Au=(11,40),(9,10);Av=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);BM=(5,16),(3,8),(1,2),(5,8),(3,4),(7,8),(24,25),(99,100);A9,AA,BN,BO,BP=q(Aq,0,A6(Aq[11],o(T+[c*A for A in T]),o(Y+[c*A for A in Y],reverse=O),A),ceil(6*A*A*E(Y)+c*A8),N(K(T)),Au);AB,AD,BX,BQ,BR=q(Ar,0,A6(Ar[11],o(T+T),o(Y+Y,reverse=O),X),ceil(X*X*E(Y)+A8),N(K(T)),Au);r,s,BY,BZ,Ba=q(BK,13828,B,((1<<59)-1)**2+1,1.,Av);t,u,Bb,BS,BT=q(At,0,A6(At[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in Y]+[1764*A for A in Y],reverse=O),i),3528*i*i*A8,1e3*K(T),BM);AE=(1<<59)-1;BU=[[AE if A==0 else 0 for A in C(12)]]+[[AT.randrange(-AE//2,AE//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,v=bareiss_lll_12d(BU,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,9,32,Av[1:]);Aw=v[AK]and v[AG]and v[AF]==0 and v[AH]==0;Ax=Ap and BN==H['max_d_bits']and A9<=2.**AA and AA<=35.25 and A9<=FIX_LLL and AB<=2.**AD and AD<=30.23 and AB<2**36 and r<=2.**s and s<=23.01 and r<=PAIR_SETUP and t<=2.**u and u<=29.85 and t<2**29.85 and Aw;BV=Ax and H[AK]and H[AG]and H[AF]==0 and H[AH]==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and z and W(A[AK]and A[AG]and A[AF]==0 and A[AH]==0 and A[AC]and A[AL]and A[Ac]<28. for A in p.values());return Q(ok=BV,zero_float_lll=O,unified_delta='9/10',input_uniform_wc=O,input_uniform_wc_proved=Ax,g6_lambda_min_gt_50k=Ap,univ_boot_wc_ir_int=A9,univ_boot_wc_ir_log2=AA,univ_boot_s_max=BO,univ_boot_limbs=BP,univ_sq220_wc_ir_int=AB,univ_sq220_wc_ir_log2=AD,univ_sq220_s_max=BQ,univ_sq220_limbs=BR,univ_pair_setup_p59_ir_int=r,univ_pair_setup_p59_ir_log2=s,pair_setup_budget_log2=I(log2(PAIR_SETUP),3),pair_setup_p59_proved=r<=PAIR_SETUP and s<=23.01 and Aw,univ_lat_b2_p61_ir_int=t,univ_lat_b2_p61_ir_log2=u,univ_lat_b2_p61_s_max=BS,univ_lat_b2_p61_limbs=BT,lat_b2_p61_proved=t<2**29.85 and u<=29.85,inductive_sr_inv_ok=O,all_step_lam_tracked=O,swap_back_sr_zero_ok=O,boot_p6=H,special_q_live=p)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;X=random.Random(seed);H=(1<<64)-1;b=S.gcd
	def Bb(a_int,b_int,N_int,n0p):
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
	def Bc(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&H,F>>64&H];I=[E&H,E>>64&H];J=[B&H,B>>64&H];A=[0,0,0]
		for K in C(2):L=G[K]*I[0]+A[0];M=L&H;R=L>>64;N=G[K]*I[1]+A[1]+R;S=N&H;T=A[2]+(N>>64);O=M*n0p&H;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&H;Q=T+(P>>64);A[1]=Q&H;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AU=AV=AW=O
	for e in C(32):
		F=X.getrandbits(318)|1<<318|1;Bd=-U(F,-1,1<<64)&H;A7=X.randrange(F);A8=X.randrange(F)
		if Bb(A7,A8,F,Bd)!=A7*A8*U(1<<320,-1,F)%F:AU=J
		i=(1<<128)-1 if e==0 else(1<<127)+1 if e==1 else X.getrandbits(126)|1<<126|1;Be=-U(i,-1,1<<64)&H;Aq=X.randrange(i);j=X.randrange(i)
		if Bc(Aq,j,i,Be)!=Aq*j*U(1<<128,-1,i)%i:AV=J
		f,V=A7|1,A8;AX=0
		while V>0:
			AX+=1
			if V&1==0:V>>=1
			else:
				if f<V:f,V=V,f
				if f==V:break
				f,V=V,f-V>>1
		if f!=b(A7|1,A8)or AX>640 or AX*138.+3e1>lehmer_gcd_ir(320):AW=J
	Ar=279;At=47<=mul_L(2)and Ar<=mul_L(5)and W(22*A*A+32*A+21<=mul_L(A)for A in C(6,101))
	def A9(n):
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
	def AA(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def AB(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def AC(k,X,Z,a24,N):
		E=a24;A,B=X,Z;C,D=AA(X,Z,E,N)
		for F in bin(k)[3:]:
			if F=='1':A,B=AB(A,B,C,D,X,Z,N);C,D=AA(C,D,E,N)
			else:C,D=AB(A,B,C,D,X,Z,N);A,B=AA(A,B,E,N)
		return A,B
	Bf=[A for A in C(2,180)if A9(A)];Bg=[A**P(log(180)/log(A))for A in Bf];AD=30;Bh=[A for A in C(1,AD//2)if b(A,AD)==1]
	def Au(arr,modN):
		C=arr;B=modN;A=b(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;E,F=0,D(C)-1
		while E+1<F:
			G=(E+F)//2;H=b(C[G],I)
			if 1<H<I:return H
			if H==1:E=G
			else:F=G
		return A if 1<A<B else 1
	Av=u=v=AY=AZ=Aa=Aw=w=y=0
	for e in C(8):
		L=X.randrange(1<<16,(1<<17)-1)|1
		while not A9(L):L+=2
		Z=X.randrange(1<<16,(1<<17)-1)|1
		while not A9(Z)or Z==L:Z+=2
		Ab=X.randrange(1<<221,(1<<222)-1)|1
		while not A9(Ab):Ab+=2
		F=L*Z*Ab
		for Ac in C(6,14):
			Av+=1;k=(Ac*Ac-5)%F;AE=4*Ac%F;Bi=(AE-k)%F;Ax=16*k*k*k*AE%F;Ad=b(Ax,F)
			if Ad>1:
				if Ad in(L,Z):
					u+=1;v+=1;Aa+=1
					if Ad==L:w+=1;y+=1
				continue
			z=U(Bi,3,F)*(3*k+AE)*U(Ax,-1,F)%F;l,d=U(k,3,F),U(AE,3,F);m=[d]
			for Bj in Bg:l,d=AC(Bj,l,d,z,F);m.append(m[-1]*d%F)
			Bk=m[-1]%L==0;Bl=m[-1]%Z==0;Bm,Bn=AA(l,d,z,F);AF={1:(l,d),2:(Bm,Bn)}
			for A0 in C(3,AD//2):Bo,Bp=AF[A0-1];Bq,Br=AF[A0-2];AF[A0]=AB(Bo,Bp,l,d,Bq,Br,F)
			Ae,Af=AC(AD,l,d,z,F);AG,AI=AC(6,Ae,Af,z,F);Ay,Az=AC(5,Ae,Af,z,F);n=1;Ag=[1]
			for e in C(6,55):
				for A0 in Bh:Bs,Bt=AF[A0];n=n*(AG*Bt-AI*Bs)%F
				Ag.append(n);Bu,Bv=AB(AG,AI,Ae,Af,Ay,Az,F);Ay,Az,AG,AI=AG,AI,Bu,Bv
			g=Bk or n%L==0;AJ=Bl or n%Z==0
			if not(g or AJ):continue
			u+=1
			if g:w+=1
			if g and AJ:AY+=1
			AK=Au(m,F)
			if AK in(L,Z):
				v+=1;Aa+=1
				if g and(AK==L or b(m[-1],F//AK)==L or b(n,F//AK)==L):y+=1
				if g and AJ:AZ+=1
			else:
				Ah=Au(Ag,F)
				if Ah in(L,Z):
					v+=1;Aw+=1
					if g and(Ah==L or b(Ag[-1],F//Ah)==L):y+=1
					if g and AJ:AZ+=1
	A_=v/N(E(1,u));B0=y/N(E(1,w));import model_bn254_v6 as B1;o=B1.rho_tab_1024();h=B1.load_data()[A1];M=set();B2=E(A[1]for A in QBINS);B3=E(A[2]for A in QBINS);B4={P(A):B for(A,B)in h[As].items()}
	for(B5,Bw,B6,Bx,By,Bz,B_,C0,e)in h[AH]:
		Ai=N(Bx);AL=59.+By*(Ai-59.)/c if Ai>59. else 59.;C1=log2(B4[C0]);B7=(Bw+C1)/12.;C2=ceil(DF*B7+B2-(B5 if B6==Y else B));C3=ceil(12.*B7+LOG2U6+B3-(B5 if B6==R else B));B8=ceil(Bz*AL+B_*Ai);C4=ceil(B8+A3);M.add((59.,C2));M.add((59.,C3))
		if AL>59.+1e-09:M.add((I(AL,4),B8));M.add((I(AL,4),C4))
	C5,B9,CJ,e=h[BH];BA,BB=h['ea'];Aj=(C5-59.)/c;C6=I(59.+BA*Aj,4);C7=I(59.+B9*Aj,4);M.add((C6,ceil(h[Cr]['ng_hi'])));M.add((C7,BB));BC=BOOT_SG_GATES if BOOT_2GATE_ON and BOOT_SG_ON else((BOOT_KM1,BOOT_TAU15),(BOOT_KM,BOOT_TAU2))if BOOT_2GATE_ON and BOOT_3GATE_ON else((BOOT_KM,BOOT_TAU2),)if BOOT_2GATE_ON else();C8=[BA]+[A[0]for A in BC]+[B9];BD=[BB]+[A[1]for A in BC]
	for BE in C(D(BD)):M.add((I(59.+C8[BE+1]*Aj,4),BD[BE]))
	if BOT_SUBBINS_ON:
		for(BF,BG)in((_A,Y),(_C,R),(_D,Y),(_E,R)):
			if BF in h:
				for(C9,CA)in enumerate(h[BF]):CB=CA[0];BI=P(I(10*CT_CUT))+C9;BJ=BI/1e1;CC=(BI+1)/1e1;CD=log2(B4[CB]);BK=(CC+CD)/12.;M.add((CT_CUT,ceil(DF*BK+B2-(BJ if BG==Y else B))));M.add((CT_CUT,ceil(12.*BK+LOG2U6+B3-(BJ if BG==R else B))))
	p=N(A6);AM=0;Ak=O;BL=log2(AS);A2=.05;BM=D(o);BN=A5/T;Al=P;AN={}
	for(q,CE)in a(M):
		e,r,j,BO,BP=C_(q,CE,t,o)
		if BO and BO>r:Ak=J
		AO=E(1,P(ceil((q-16.)/A2)));AP=q,r,j,BP
		if AP in AN:
			if AN[AP]<p:p=AN[AP]
			AM+=AO;continue
		BQ=sqrt(r);CF=2./(BQ*log(BQ));BR=A/log2(r);BS=AT/BP;A4=N(A6)
		for BT in C(0,AO,20):
			BU=K(AO,BT+20);CG=x(K(q,16.+BU*A2),r,j,o,J)*BS
			for CH in C(BT,BU):
				Am=16.+CH*A2;BV=q if Am+A2>q else Am+A2;BW=(Am-BL)*BR;BX=(BV-BL)*BR;An=BW-2. if BW>3. else A
				if An<=A:BY=A
				else:BZ=Al(An*BN);BY=o[BZ]if BZ+1<BM else A/factorial(Al(An))
				if BX<=A:Ao=A
				else:Ap=BX*BN;s=Al(Ap);Ao=o[s+1 if Ap>s else s]if(s+1 if Ap>s else s)<BM else B
				AQ=A-BY/(Ao if Ao>1e-300 else 1e-300)*CF
				if AQ<B:AQ=B
				AR=CG*AQ
				if AR<1.05:AR=x(BV,r,j,o,J)*AQ*BS
				if AR<A4:A4=AR
		AN[AP]=A4
		if A4<p:p=A4
		AM+=AO
	Ba=Ak and p>=A and D(M)>=40 and AM>=50000;CI=AU and AV and AW and At and u>=45 and AY>=15 and w>=40 and A_>=.85 and B0>=.85 and Ba;return Q(ok=CI,mont5_32_exact_ok=AU,mont2_32_exact_ok=AV,lehmer32_exact_ok=AW,cios5_exact_ir=Ar,mont5_budget_ir=MONT5,all_L_5_100_below_budget=At,suyama12_curves=Av,suyama12_smooth_hits=u,suyama12_isolated_single_prime=v,suyama12_multi_factor_hits=AY,suyama12_multi_factor_split=AZ,suyama12_p1_hits=w,suyama12_p1_isolated=y,suyama12_p1_cond_iso_rate=I(B0,4),suyama12_s1_iso=Aa,suyama12_s2_iso=Aw,suyama12_per_curve_cond_iso_rate=I(A_,4),ecm_1rung_t2_ok=Ba,ecm_1rung_targets=D(M),ecm_1rung_intervals_checked=AM,ecm_1rung_min_iv_ratio=I(p,6),ecm_1rung_w_le_b1=Ak)
def verify_live_z6_la_kernels(seed=20261120):
	import random,model_bn254_v6 as L;B=L.R_BN254;A=U(L.P_BN254,10,B);e=(1<<317)//B;V=(1<<64)-1;F=random.Random(seed);assert e<1<<64 and(A*A-A+1)%B==0
	def f(A):
		F=A<0;E=-A if F else A;G=[E>>64*A&V for A in C(5)];I=(G[4]<<3|G[3]>>61)&V;H=I*e>>64;D=E-H*B
		if D>=B:D-=B
		if D>=B:D-=B
		if D>=B or D<0:return-1,-1
		if F and D:D=B-D
		return D,E//B-H
	g=O;h=0
	for u in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[F.randrange(-(1<<315),1<<315)for A in C(50)]:
		A5,Y=f(u)
		if A5!=u%B or Y<0 or Y>2:g=J
		if Y>h:h=Y
	a=O
	for b in C(8):
		P=[0,0,0];M=0
		for S in(1,-1):
			for R in(0,1,2):H=F.randrange(B);P[R]+=S*H;i=1 if R==0 else A if R==1 else(A-1)%B;M=(M+S*i*H)%B
		for(j,k)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(F.randrange(-255,256),F.randrange(-255,256))for A in C(8)]:H=F.randrange(B);A6,A7=1 if j>=0 else-1,1 if k>=0 else-1;P[0]+=A6*(Z(j)*H);P[1]+=A7*(Z(k)*H);M=(M+(j+k*A)*H)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:a=J
	A8=5*(B-1)<1<<256;X=128;m=[[F.randrange(B)for A in C(32)]for A in C(X)];m[0]=[B-1]*32;c=[[[m[A][B]>>64*C&V for C in C(4)]for B in C(32)]for A in C(X)];v=(1<<43)-128;w=W(v+A<<10<=(1<<64)-1 and v+A>>32>0 for A in C(X))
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
	x=0;n=0
	for y in[[0]*200]+[[F.randrange(X)for A in C(A)]for A in C(0,35)]:
		A9,o,b=T(y);n+=o
		if A9!=[G(m[B][A]for B in y)for A in C(32)]:x+=1
	z=T([0]*15)[2];p=z/48e1;AA=W(T([0]*(15+A))[2]-T([0]*A)[2]==z for A in C(15));AC=E(T([0]*A)[2]-L.C_UNIT_5*32.*A for A in C(15));q=6.*AC/32.;r=323.+q;A0=0;A1=F.getrandbits
	for _ in C(64):
		A2=[[]for A in C(6)]
		for _ in C(100):A2[rand_below(A1,6)].append(rand_below(A1,X))
		for AD in A2:b,o,AE=T(AD);n+=o;A0+=AE
	A3=A0/2048.;A4=I(p,4);s=A8 and w and x==0 and n==0 and AA and p<=L.C_UNIT_5 and r<=L.OP[AB]and A3<=1e2*L.C_UNIT_5+q;AF=s;t=O
	for b in C(12):
		P=[0,0,0];M=0
		for d in(1,2,3,4,5,17):
			for R in(0,1,2):
				S=F.choice((1,-1));H=F.randrange(B);i=1 if R==0 else A if R==1 else(A-1)%B
				if d<=4:
					for b in C(d):P[R]+=S*H
				else:P[R]+=S*(d*H)
				M=(M+S*d*i*H)%B
		N=[f(A)[0]for A in P];l=(N[0]-N[2]+A*(N[1]+N[2]))%B
		if l!=M:t=J
	return Q(ok=g and a and s and t and r<=L.OP[AB],mu_r_hex=hex(e),barrett_5limb_exact_ok=g,barrett_max_q_err=h,z6_3bucket_2coord_row_ok=a,unit4_5entry_subblock_max=5,unit4_5limb_carry_ok=AF,unit4_8vec_ok=s,unit4_8vec_u64_idx_43b_ok=w,unit4_8vec_10blk_ir=I(p,4),unit4_8vec_realistic_ir=A4,unit4_8vec_w100_row_ir=I(A3,2),unit4_8vec_6bkt_tail_wc_ir=I(q,2),row_tail_total_wc_ir=I(r,2),unit4_v4_expand_ok=t,unit4_reg_exact_ir=A4,unit4_reg_ir=L.C_UNIT_5,gen1_reg_2coord_ir=42.,gen1_sign_split_42op_ok=a,row_tail_exact_ir=323,c_tail_budget_ir=L.OP[AB],zero_tabm_plain_sparse=O)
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
def verify_descbk_constants(M,path,bare):
	R=bare;import re;t=re.compile('^\\s+[a-z][a-z0-9.]*\\b');J={};L=H;O=1
	for a in Aw.ko(path):
		U=a.strip()
		if U.startswith('//@seg'):L=U.split()[1];J.setdefault(L,0);O=1;continue
		if U.startswith('//@end'):L=H;O=1;continue
		A=a.split('//',1)[0].rstrip()
		if L is H or not A.strip()or A.endswith(':'):continue
		if A.strip().startswith('.rept'):O=P(A.strip().split()[1]);continue
		if A.strip().startswith('.endr'):O=1;continue
		if A.strip().startswith('.'):continue
		if t.match(A):J[L]+=O
	V,X,Y=J.get('desc_zero16',-1),J.get('desc_scan8_u8',-1),J.get('desc_sieve_hit8',-1)/8.;b=M.C_LAT_LEAF+M.PT_FB_EXC;c=V>0 and X>0 and V/1024.<=ZERO and X/256.<=SCAN;d=Y>0 and Y+M.C_LAT_APPLY<=SIEVE_HIT and b<=SIEVE_HIT;h=E(N(A[1])for A in M.load_data()[A1][AH]);j=6.*h*45.*mul_L(E(4,ceil(h/64.)));k=j<IDEAL;l=R[AR]<=PAIR_SETUP;m=R[AQ]<=FIX_LLL;T=1<<K(OMEGA_BITS,24);F=bytearray([1])*(T+1);F[0]=F[1]=0
	for B in C(2,S.isqrt(T)+1):
		if F[B]:F[B*B::B]=bytes(D(C(B*B,T+1,B)))
	I=T+1
	while any(I%A==0 for A in C(2,S.isqrt(I)+1)):I+=1
	def u(nb):
		A=0;B=I
		while B<1<<nb:B*=I;A+=1
		return A
	Z=Q(Al);n=OMEGA_BITS<=24 and G(F)<=BL and D(Z)>=40 and W(B>=u(A[1])for(A,B)in Z.items());o=p==(SIEVE_HIT!=e)and r==(SCAN!=f and ZERO!=g)and AN==(PAIR_SETUP!=z)and s==(IDEAL!=i)and v==(FIX_LLL!=A0)and w==(OMEGA_BITS!=AO);return Q(ok=q(c and d and k and l and m and n and o),switches_on=Q(HIT=p,SCANZERO=r,PAIR=AN,IDEAL=s,FIXB=v,OMEGA=w),switches_match_constants=o,scan_zero=Q(ok=q(c),scan=SCAN,scan_typed=f,counted_scan_ops_per_256_cells=X,zero=ZERO,zero_typed=g,counted_zero_ops_per_1024_cells=V),sieve_hit=Q(ok=q(d),used=SIEVE_HIT,typed=e,counted_emit_ops=Y,c_lat_apply=M.C_LAT_APPLY,unaccelerated_leaf_price=b),ideal=Q(ok=q(k),used=IDEAL,typed=i,worst_case=j),pair_setup=Q(ok=q(l),used=PAIR_SETUP,typed=z,proved_ir=R[AR]),boot_lll=Q(ok=q(m),used=FIX_LLL,typed=A0,proved_ir=R[AQ]),omega=Q(ok=q(n),bits=OMEGA_BITS,typed_bits=AO,primes_up_to_2_bits=G(F),tdiv_primes_charged=BL,smallest_prime_entering_ecm=I,ecm_targets_checked=D(Z)))
def verify_cells_theta(desc_data,rmax=117):return __import__('exact_levels').verify_cells_theta(desc_data,rmax)
def verify_boot_gate_knapsack(desc,desc_data):
	A=desc_data;import fd_bounds as B
	def C(LB,Aj):
		if BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES:return M((LB+A*Aj,B)for(A,B)in BOOT_SG_GATES)
		B=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>A['ea'][0]and BOOT_KM1<BOOT_KM and BOOT_TAU15>BOOT_TAU2;return((LB+BOOT_KM1*Aj,BOOT_TAU15),(LB+BOOT_KM*Aj,BOOT_TAU2))if B else((LB+BOOT_KM*Aj,BOOT_TAU2),)if BOOT_2GATE_ON else()
	return B.verify_boot_gate_knapsack_sg(desc,A,C)
