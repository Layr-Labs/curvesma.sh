_B='FIX_LLL';_A=1.;y=zip;o=sorted;k=map;A5=_A;j=.0;Aa='phi_dag_one';Ab='w_dag_one';AD='c_det_one_wc';AQ='univ_boot_wc_ir_int';AR='univ_pair_setup_p59_ir_int';AU='n_zero';Ac='two_stage_measured_ir_log2';Ad='special_q';Ae='measured_limb_ir_log2';Af='s_max_det';Ag='t4_geom';Co='c_vals';Cp='phi_vals';Cq='w_vals';Cr='boot_dp';Ah='OMEGA_BITS';Ai=_B;Aj='PAIR_SETUP';Ak='SIEVE_HIT';A2='phi_dag_one_wc';A4='w_dag_one_wc';AB='c_tail_z6';AC='obs_within_uniform';AF='exact_div_errors';AG='inductive_sr_inv_ok';AK='monotone_d_ok';AL='two_stage_ok';C0='primes16';AM=divmod;n='little';u='fano_v_over_m';l='swaps';BH='boot';A6='inf';A7=complex;A1='descent';As='cells';m='B';h='mean';AV='rec';AH='plan59';AW=list;q=bool;d=enumerate;a=o;Z=abs;Y='f';X=y;U=pow;W=all;R='g';O=True;P=int;Q=dict;M=tuple;N=float;J=False;K=min;H=None;I=round;G=sum;E=max;D=len;B=j;A=A5;C=range;import functools as AX,math as S,stor_bound as Aw;V=AX.lru_cache(H);from math import exp,factorial,floor,ceil,log,log1p,log2,sqrt;from fractions import Fraction as F;import c6_adaptive as L;BE=L.psurv_iv_tab;BF=L.psurv_iv;BI=L.psurv512
def rand_below(getrandbits,n):
	B=getrandbits;C=n.bit_length();A=B(C)
	while A>=n:A=B(C)
	return A
Ax=log(2.);AI=2e4;T=A/1024.;Cs=16;MONT5=286.;AS=12;WHEELS=30,210,2310,30030,510510;Ay=.05;AT=.6;Az=110;A_=2.**29;A8=32;b=2;D1=.9;D2=2.;C4=1e1;AY=A;BJ=.5;C5=.001;Ct=112.;Cu=44;Cv=6.*log2(0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47);LOG2U6=6.*log2(0x44e992b44a6909f1);QBINS=[(1/6,-.1,-2.1),(1/6,9.5,1.2),(1/6,15.85,3.75),(1/6,22.2,6.35),(1/6,29.,9.),(1/6,50.5,18.5)];QBINS_LO=[(-95.,-55.),(-1e1,-55.),(B,-55.),(8.,-55.),(14.,-55.),(2e1,-55.)];BA=6.;BOOT_SIEVED_ON=J;MULTI_LB_ON=O;BOOT_2GATE_ON=O;BOOT_3GATE_ON=O;BOOT_KM1=24;BOOT_TAU15=11e2;BOOT_KM=60;BOOT_TAU2=64e1;BOOT_SG_ON=J;BOOT_SG_GATES=();BOOT_ALPHA_G=.0;BOOT_1CAND_CAP_ON=O;C_LLL_CAP=156e7;BOOT_K_TRY=1;DESC_B1_6D6D_ON=O;BOT_SUBBINS_ON=O;DAG_SURV_X=A;Cw=3e1;EN=2.**27;EO=2.**26;EP=2.**70;Cx=8.;EQ=64.;DF=48;AZ=-.995;ALPHA_G=-.946;A3=96.;C6=.6869;c=96;t=.999;Cy=24.;BOUND_CELL_Q2_ON=O;G_HI_ONE_ON=O;BG=2.*log(59./8.);SIEVE_HIT=2e1;SCAN=2.;ZERO=.25;PAIR_SETUP=2.**26.2;BK=2.**33;NORMS=2.**20;TDIV=2.**20;IDEAL=2.**26;PRIME=2.**23;p=r=s=AN=v=w=O;BL=82025.;FIX_LLL=2.**40;OMEGA_BITS=E(1,A8//2);Al={};e,f,g,z,i,A0,AO=SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;DESCBK_TYPED=Q(SIEVE_HIT=e,SCAN=f,ZERO=g,PAIR_SETUP=z,IDEAL=i,FIX_LLL=A0,OMEGA_BITS=AO);DESCBK_NEW=Q(SIEVE_HIT=6.01,SCAN=43/256,ZERO=34/1024,PAIR_SETUP=8343e3,IDEAL=2**24,FIX_LLL=41e9,OMEGA_BITS=20);PAIR_SETUP_BY_LB={55:7766e3,56:7893e3,58:8197e3,59:8343e3,60:8749e3,61:9574e3,62:10151e3,63:10602e3}
def _ps_lb(lb):
	if not MULTI_LB_ON or PAIR_SETUP>DESCBK_NEW[Aj]:return PAIR_SETUP
	B=ceil(lb)
	for A in(55,56,58,59,60,61,62,63):
		if B<=A:return PAIR_SETUP_BY_LB[A]
	return PAIR_SETUP_BY_LB[63]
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
		G=E(T,2048)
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
Av={};AA={};_B3C={A:(ceil(1.5*A)*1.1,B3(A))for A in B4};_LB4=[log(A)for A in B4];_B4O={};_BDC={}
def C_(fbits,nbits,success,rt):
	K=I(N(fbits),6),P(ceil(nbits)),N(success),OMEGA_BITS;h=_ECM_BEST_C.get(K)
	if h is not H:return h
	C=I(K[0]+Ay,4);L=K[1];i=32*ceil((2*L+20)/64.)-10;V,W,j,k,X=B9(L,A8,b);t=E(b,ceil(L/64.));u=mul_L(t);F=L//OMEGA_BITS;Al[K]=F;v=(2.*Az*(L+F)+8./3.*F*L)*u;M=2*F*A_+v;Y=12.*X+12.*F;Z=log1p(-K[2]);S=H;D=N(A6);a=id(rt);w=11.*V+1e1*Y;l=P(C);c=_B4O.get(l)
	if c is H:m=C*.6931471805599453;y=sqrt(.5*m*log(E(2.,m)))-.5;c=_B4O[l]=tuple(sorted(B4,key=lambda x_:abs(log(x_)-y)))
	for A in c:
		z,A0=_B3C[A];O=z*w+A0*W
		if O+M>=D:continue
		n=C,A,a;Q=Av.get(n)
		if Q is H:Q=Av[n]=B8(C,A,rt)
		if Q<=B:continue
		o=Q*AT
		if o<=1e-12 or ceil(Z/log1p(-min(o,_A-1e-15)))*O+M>=D:continue
		p=C,A,A*3000,a;d=AA.get(p)
		if d is H:d=AA[p]=x(C,A,A*3000,rt,J)
		q=d*Q*AT
		if q<=1e-12 or ceil(Z/log1p(-q))*O+M>=D:continue
		for T in(1,3000,1000,500,300,200,100,50,30,10):
			R=A*T;r=C,A,R,a;e=AA.get(r)
			if e is H:e=AA[r]=x(C,A,R,rt,J)
			U=e*Q*AT
			if U<=1e-12:
				if T==1:continue
				break
			f=ceil(Z/log1p(-U))
			if f*O+M>=D:
				if T==1:continue
				break
			if T==1:
				G=f*O+M
				if G<D:D=G;S=G,A,R,0,U
			elif A>=WHEELS[0]:
				s=A,R,i,V,W,j,k,X,F,Y;g=_BDC.get(s)
				if g is H:g=_BDC[s]=BD(A,R,i,V,W,j,k,X,F,Y)
				A1,A2=g;G=f*(O+A1)+M
				if G<D:D=G;S=G,A,R,A2,U
	_ECM_BEST_C[K]=S;return S
def D0(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=H,tau2=H,b_mid1=H,tau15=H):import fd_bounds as A;return A.boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid,tau2,b_mid1,tau15)
def BM(x):A=N(x);return S.nextafter(A,S.inf)if F(A)<x else A
def evaluate_descent(desc_data,rho_fn,fft_F_fn,gbatch_cost_fn,pbits_fn,log2_rels,peel_h,nf_main=405.,ng_main=469.,_b3=B):
	BV='ecm';A9=_b3;C8=pbits_fn;BW=rho_fn;AA=desc_data;O=59.;Eo=6;Z={P(A):B for(A,B)in AA[As].items()};C9=AA['omitted_law'];DE=AA['base_prim_c6'];Ep=AA[AH];DG=M(AA[BH]);Eq=M(AA['ea']);g=getattr(BW,'__globals__',{}).get('rho_tab_1024',lambda:[BW(A*T)for A in C(32770)])()
	def Er(u):
		if u<=A:return A
		C=ceil(u/T);return g[C]if C<D(g)else B
	def Es(u):
		if u<=A:return A
		B=floor(u/T)
		if B+1>=D(g):return A/factorial(floor(u))
		return g[B]
	def G5(rem,base):C=ceil(rem/(base*T));return A if C<=0 else g[C]if C<D(g)else B
	def CA(u,t):A=BW(u);return BW(u-t)/A if A>B else B
	def Ab(fbits,nbits,success=.999):return C_(fbits,nbits,success,g)[0]
	def Ac(lo_bits,hi_bits,nbits,success=.999,step=6.):A=hi_bits;return Ab(A,nbits,success)if A>lo_bits+1e-09 else B
	@V
	def Et(fbits,nbits,logS):
		D=nbits;F=E(1,ceil(D/64.));G=C8(0,fbits,A);M=E(0,K(ceil(log2((ceil(G/64.)+1)/F)),P(logS)));B,I=H,0
		for J in C(0,M+1):
			L=gbatch_cost_fn(G,leaf=F,L=J)
			if B is H or L<B:B,I=L,J
		return B+DB(D)+12.*Bv(D)[0],I
	def B0(fbits,nbits,Ns):B=E(Ns,A);C,D=Et(fbits,nbits,log2(B));return C*(A+2.**D/E(Ns,1e-300))
	def Eu(x):return G(2.**(x-6.+.53-A-1)*(fft_F_fn(2.**(A+1))+3.*2.**(A+1))for A in C(ceil(x-6.+.53)))
	@V
	def DH(n,base,iA,mesh,kmax=Cs):
		E=mesh;H=base;D=(n-H)/E;J=[log1p(D/(H+A*D))if A<iA else B for A in C(E)];K=[log1p(D/(H+A*D))if A>=iA else B for A in C(E)];F=[[A]]
		for L in C(1,kmax+1):F.append([A/L for A in _conv(F[-1],J)])
		I={};M=iA<E
		for G in C(kmax+1):
			I[G,0]=F[G]
			if M:I[G,1]=_conv(F[G],K)
		return I,D
	@V
	def Ev(m,base,n,iA,mesh,alpha,kmax=Cs):
		U=kmax;J=base;e,V=DH(n,J,iA,mesh,U);Z=[[B,B]for A in C(U+1)];L=D(g);f,h,i,j,a=S.sumprod,g.__getitem__,AJ.sub,AJ.mul,At.repeat
		for((N,O),Q)in e.items():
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
					if H<E:W+=f(k(h,k(ceil,k(i,a(F),k(j,C(H,E),a(I))))),Q[H:E])
			else:Y=ceil(F);W=(A if Y<=0 else g[Y]if Y<L else B)*G(Q[:R])
			Z[N][O]=W
		c=[[B,B]for A in C(U+1)]
		for O in C(2):
			d=B
			for N in C(U+1):d+=Z[N][O];c[N][O]=d
		return M(M(A)for A in c)
	def B1(m,base,n,iA,kA,kB,mesh,alpha):
		C=alpha;A=base;m=ceil(m)
		if n<=A:return Er((m+C)/A)
		D=Ev(m,A,n,iA,mesh,C,kA);return D[kA][0]+(D[kA][1]if kB else B)
	@V
	def Ew(m,base,n,iA,kA,kB,mesh,alpha):
		V=alpha;L=base;m=floor(m)
		if n<=L:return Es((m+V)/L)
		b,Q=DH(n,L,iA,mesh,kA);M=B;N=D(g);W=A/(L*T);I=Q*W;c,d,e,f,X=S.sumprod,g.__getitem__,AJ.sub,AJ.mul,At.repeat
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
					if H<F:M+=c(k(d,k(P,k(e,X(E),k(f,C(H,F),X(I))))),J[H:F])
			else:M+=G(J[:O])*(A if E<=1024. else g[P(E)]if P(E)+1<N else A/factorial(P(E*T)))
		return K(M,A)
	def A4(m,base,T):
		if T<=0:return B
		if T>=m:return A
		return K(A,2.*BI(floor(m),base,T,512))
	Ex=E(B,C9[Y][3]+C9[R][3]-A);AB=Ex*DE
	@V
	def Ad(side,m,n,iA,kA,kB,alpha,slack,jb=O):B=alpha;F=P(floor((slack-A-m/128.)*ER));H,I,J,L=C9[side];C=lambda xg:Ew(E(m-xg,A),jb,n,iA,kA,kB,c,B)if m-xg>A else A;D=G(I[E(0,F-ES[0]):]);K=(D*C(128.)if D else .0)+G(A*C(64.*B)for(B,A)in d(J,2)if A);return K/(B1(m,jb,n,iA,kA,kB,c,B)*H)
	def G6(nf,ng,n,iA,kA,kB,slack):C=slack;D=Ad(Y,ceil(nf),n,iA,kA,kB,AZ,C);F=Ad(R,ceil(ng),n,iA,kA,kB,ALPHA_G,C);return E(B,A-D-F)*AB
	@V
	def u(u4,u_main,bskip=B,a0=190,a1=590,lbr=O):
		G=bskip;L=u4/4.;H=B
		for D in C(a0,a1):
			J=D/1e1;E=J+.1;M=2.**(log2_rels-E)*Eo*CA(u_main,E/O);F=A if G_HI_ONE_ON and D>=544 else exp(-M*(A-peel_h))
			if G>B and D>=P(I(10*CT_CUT)):F=K(A,F+G)
			H+=CA(L,E/lbr)*log(E/J)*F
		return H
	BX,AC=nf_main/O,ng_main/O
	def Ey(nf,ng):return(u(ceil(4.*nf/O),BX,B)if nf else B)+(u(ceil(4.*ng/O),AC,A9)if ng else B)
	G7=2.*2.**DA(O);DI=E(A[1]for A in QBINS);DJ=E(A[2]for A in QBINS);CB={};DK={};DL={};Ae={};U=CT_CUT;i=P(I(10*U));i_lo=470;DM,DN,Ez,BY,DO,CC,DP={},{},{},{},{},{},{};import fd_bounds as DQ,model_bn254_v6 as Af;DR=lambda rv,jb:(DQ.desc_b1_6d6d_cost(rv,float(jb),Z[rv],SIEVE_HIT,SCAN,ZERO,BOUND_CELL_Q2_ON,Cy,Af.C_LIST_B1,Af.C_B1C_ROW,Af.C_HIT_LO,DA)[0]if DESC_B1_6D6D_ON else 2.*log(float(jb)/8.)*SIEVE_HIT+SCAN+ZERO+(.21875+148./(.7087*rv)if BOUND_CELL_Q2_ON else Cy),A);AD={Y:[],R:[]};CE=1e99;CF=B;E_=_ps_lb(U)
	_lb_lo,_lb_meta=DQ.eval_low_band_r1(U,O,log2_rels,peel_h,Eo,BX,AC,Z,QBINS,QBINS_LO,DI,DJ,DF,LOG2U6,AZ,ALPHA_G,C6,t,A3,C5,BJ,AY,AB,BK,NORMS,TDIV,IDEAL,BL,AI,Er,CA,A4,Ab,Ac,B0,Ad,DA,DR,E_,u,_conv,A9,i_lo)
	def _cl_lo(m_,l_,u_,b_,s_):
		H_=ceil(4.*m_/l_);e=f=g=B
		for(q,v,_,w,x,_)in _lb_lo[s_]:j=u(H_,u_,b_,q,K(v,i),l_);e+=j*x;f+=j*w;g+=j
		return e,f,g
	for(b,CG)in((Y,[(i+A,i+A+1,B)for(A,B)in enumerate(DQ.BOT_R_F)]),(R,[(i+A,i+A+1,B)for(A,B)in enumerate(DQ.BOT_R_G)]))if BOT_SUBBINS_ON else((Y,[(i,590,BOT_R)]),(R,[(i,590,BOT_R)])):
		for(DS,DT,n)in CG:
			Ag=DS/1e1;BZ=DT/1e1;F0=2.*2.**DA(U);DU=log2(Z[n]);Ba=(BZ+DU)/12.;DV=(Ag+DU)/12.;B2=CH=DW=B
			for((CI,F1,F2),(F3,F4))in X(QBINS,QBINS_LO):B2+=CI*B1(DF*Ba+F1-(Ag if b==Y else B),U,U,0,0,0,c,AZ)*B1(12.*Ba+LOG2U6+F2-(Ag if b==R else B),U,U,0,0,0,c,ALPHA_G);DX=DF*DV+F3-(BZ if b==Y else B);DY=12.*DV+LOG2U6+F4-(BZ if b==R else B);CH+=DAG_SURV_X*CI*A4(DX,U,A3)*A4(DY,U,A3);DW+=DAG_SURV_X*CI*A4(DX,U,0)*A4(DY,U,0)
			Ah=DF*Ba+DI-(Ag if b==Y else B);Ai=12.*Ba+LOG2U6+DJ-(Ag if b==R else B);AE=Z[n]*B2*C6*(A-(A-t)*((Ah+Ai)/2e1))*E(B,A-u(ceil(4.*Ah/U),BX,B,190,i_lo,U)-u(ceil(4.*Ai/U),AC,A9,190,i_lo,U));DZ=Ab(U,Ah,t);Da=Ab(U,Ai,t);Db=NORMS+TDIV+DZ+Da+2.*Ac(U,U,A3,t)+IDEAL;CJ,AF=DR(n,U);Dc=Z[n]*CJ+F0*E_
			if Z[n]*Db<Dc+Z[n]*(AF*CH+B2)*Db:CK=BV;AE*=AB;Bb=Z[n];B3=B
			else:CK='sieve';AE*=E(B,A-Ad(Y,ceil(Ah),U,0,0,0,AZ,A3,U)-Ad(R,ceil(Ai),U,0,0,0,ALPHA_G,A3,U))*AB;Bb=Z[n]*(AF*CH+B2);B3=16. if AF>A else B
			Dd=NORMS+B3+TDIV+B0(U,Ah,Bb)+B0(U,Ai,Bb)+IDEAL;De=2.*BL*(ceil(E(Ah,Ai)/64.)*5.+1e1)+2.*Ac(U,U,0,t)+DZ+Da;Df=K(Z[n],Z[n]*(DW+B2));Dg=(BK+Z[n]*Dd+Df*De if CK==BV else BK+Dc+Bb*Dd+Df*De)+2**40;Bc=E(C5,(A+BJ*AE/AY)**-AY)if AE>B else A;_lw1,_lp1,_lc1=_cl_lo(Ah,U,BX,B,Y);_lw2,_lp2,_lc2=_cl_lo(Ai,U,AC,A9,R);_dg_t=Dg+_lw1+_lw2;_bc_t=Bc+_lp1+_lp2;_cd_t=A+_lc1+_lc2;AD[b].append((DS,DT,n,_bc_t,_dg_t,AE,_cd_t));CE=K(CE,AE);CF=E(CF,Bc);Ae[(Ag,BZ),b]=Q(how=CK,R=n,mu=AE,p0=Bc,phi_dag=_bc_t,c_det=_cd_t,W_log2=log2(_dg_t/AI))
		DM[b]=BY[b]=AD[b][-1][3];DN[b]=DO[b]=AD[b][-1][4];Ez[b]=CC[b]=K(A[5]for A in AD[b]);DP[b]=AD[b][-1][6]
	from bisect import bisect_left as CG;Bd={Y:[],R:[]};Dh={Y:[],R:[]};Di={Y:[],R:[]};Dj={Y:[],R:[]};Dk={Y:[],R:[]}
	def CL(m_bits,lbn,um,bs,sd):
		C=sd;A=lbn;H=ceil(4.*m_bits/A);T=H/4.;E=F=G=B;D=K(P(I(10*A)),590)
		for(Q_,U_,_,W_,X_,_)in _lb_lo[C]:
			if Q_>=D:break
			J_=u(H,um,bs,Q_,K(U_,D),A);E+=J_*X_;F+=J_*W_;G+=J_
		for(Q,U,V,W,X,V,Cc)in AD[C]:
			if Q>=D:break
			J=u(H,um,bs,Q,K(U,D),A);E+=J*X;F+=J*W;G+=J*Cc
		if A>O+1e-09:
			for(R,Y,Z,a,b)in Dk[C]:
				if R>=A-1e-09:break
				S=K(Y,A);N=CA(T,S/A)*log(S/R);E+=N*Z;F+=N*a;G+=N*b
		return E,F,G
	def CM(arr,xs,lim):A=CG(xs,lim-1e-09);return arr[A-1]if A else B
	def Aj(s,lim):return CM(Dh[s],Bd[s],lim)
	def Ak(s,lim):return CM(Di[s],Bd[s],lim)
	def Al(s,lim):return CM(Dj[s],Bd[s],lim)
	CN={U}
	for B4 in Ep:
		l,B5,e,CO,Am,o,p,m=B4[:8];L=N(B4[9])if MULTI_LB_ON and D(B4)>9 else O;CN.add(L)
		if not MULTI_LB_ON and D(B4)>9 and N(B4[9])>O:m=K(103,m+6)
		assert CO<=l and(CO<l or o==0 and p==0)and L<=l and(L<l or L<=O),f"non-decreasing DAG edge at ({l},{e})";f=N(CO);Dl=log2(Z[m]);Be=(B5+Dl)/12.;Dm=(l+Dl)/12.;F5=(f-L)/c if f>L else B;y=L+Am*F5 if f>L else L;CP=o*y+p*f+A3;Dn=F(P(I(10*L)),10);Do=F(P(I(10*f)),10);CQ=ceil(o*(Dn+(F(Am*(Do-Dn),c)if f>L else 0))+p*Do);A5=CR=Dp=B
		for((CS,F6,F7),(F8,F9))in X(QBINS,QBINS_LO):FA=DF*Be+F6-(l if e==Y else B);FB=12.*Be+LOG2U6+F7-(l if e==R else B);A5+=CS*B1(FA,L,f,Am,o,p,c,AZ)*B1(FB,L,f,Am,o,p,c,ALPHA_G);Dq=DF*Dm+F8-(B5 if e==Y else B);Dr=12.*Dm+LOG2U6+F9-(B5 if e==R else B);CR+=DAG_SURV_X*CS*A4(Dq,L,CP)*A4(Dr,L,CP);Dp+=DAG_SURV_X*CS*A4(Dq,L,CQ)*A4(Dr,L,CQ)
		AG=DF*Be+DI-(l if e==Y else B);AK=12.*Be+LOG2U6+DJ-(l if e==R else B);FC=A-(A-t)*((AG+AK)/2e1+2.*(o+p));FD=u(ceil(4.*AG/L),BX,B,190,i_lo,L)+u(ceil(4.*AK/L),AC,A9,190,i_lo,L);FE,FF,FG=CL(AG,L,BX,B,Y);FH,FI,FJ=CL(AK,L,AC,A9,R);B6=Z[m]*A5*C6*FC*E(B,A-FD);Ds=Ab(L,AG,t);Dt=Ab(L,AK,t);Du=NORMS+TDIV+Ds+Dt+2.*(Ac(L,y,CP,t)+(o+p)*PRIME)+IDEAL;CJ,AF=DR(m,L);Dv=Z[m]*CJ+2.*2.**DA(L)*_ps_lb(L)
		if Z[m]*Du<Dv+Z[m]*(AF*CR+A5)*Du:CT=BV;B6*=AB;Bf=Z[m];B3=B
		else:CT='sieve';B6*=E(B,A-Ad(Y,ceil(AG),f,Am,o,p,AZ,A3,L)-Ad(R,ceil(AK),f,Am,o,p,ALPHA_G,A3,L))*AB;Bf=Z[m]*(AF*CR+A5);B3=16. if AF>A else B
		Dw=NORMS+B3+TDIV+B0(L,AG,Bf)+B0(L,AK,Bf)+IDEAL;FK=2.*BL*(ceil(E(AG,AK)/64.)*5.+1e1);Dx=FK+2.*(Ac(L,y,CQ,t)+(o+p)*PRIME)+Ds+Dt;Dy=K(Z[m],Z[m]*(Dp+A5));FL=(BK+Z[m]*Dw+Dy*Dx if CT==BV else BK+Dv+Bf*Dw+Dy*Dx)+2**40;Dz=E(C5,(A+BJ*B6/AY)**-AY)if B6>B else A;FM=o*(Ak(Y,y)+Ak(R,y))+p*(Ak(Y,f)+Ak(R,f))+FF+FI;B7=Dz+FM;B8=FL+o*(Aj(Y,y)+Aj(R,y))+p*(Aj(Y,f)+Aj(R,f))+FE+FH;B9=A+o*(Al(Y,y)+Al(R,y))+p*(Al(Y,f)+Al(R,f))+FG+FJ;Bg=l,B5;CB[Bg,e]=B8;DK[Bg,e]=B7;DL[Bg,e]=B9;Ae[Bg,e]=Q(how=CT,R=m,lb=L,mu=B6,p0=Dz,phi_dag=B7,c_det=B9,W_log2=log2(B8/AI));CU=Bd[e];Bh=Dh[e];Bi=Di[e];Bj=Dj[e];assert not CU or l>=CU[-1];CU.append(l);Bh.append(B8 if not Bh or B8>Bh[-1]else Bh[-1]);Bi.append(B7 if not Bi or B7>Bi[-1]else Bi[-1]);Bj.append(B9 if not Bj or B9>Bj[-1]else Bj[-1]);Dk[e].append((l,B5,B8,B7,B9))
	AM,Dg,z,Fc=DG;B1,h=Eq;_f5=(AM-O)/c;_eo=O+Dg*_f5;Z_ea=O+B1*_f5;import fd_bounds as Bc
	B2=BOOT_KM if BOOT_2GATE_ON else 0;B3=BOOT_TAU2 if BOOT_2GATE_ON else B;B4=O+B2*_f5 if B2 else _eo;r=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>B1 and BOOT_KM1<B2 and BOOT_TAU15>B3;_am=BOOT_KM1 if r else 0;_a8=BOOT_TAU15 if r else B;_ay=O+_am*_f5 if r else B4;_sgo=bool(BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES);_sg=M(BOOT_SG_GATES)if _sgo else(((_am,_a8),(B2,B3))if r else(((B2,B3),)if BOOT_2GATE_ON else()));_Wdf,_Edf=Bc.df_sg(O,N(AM),Dg,z,c,B1,h,_sg)
	@V
	def _ax(m):
		W_,E_=_Wdf,_Edf;O_=B;P_,I_,M_,X_,Y_=D(g),O*T,ceil,S.sumprod,g.__getitem__;Z_,a_,b_,Q_=AJ.sub,AJ.mul,AJ.truediv,At.repeat
		for(R_,U_)in W_.items():
			L_=K(D(U_)-1,floor((m-R_*E_-R_*O)/E_))+1
			if L_<=0:continue
			F_=m-R_*O+BOOT_ALPHA_G;A_=K(L_,0 if F_<=j else M_(F_/E_))
			while A_>0 and(F_-(A_-1)*E_)/I_<=j:A_-=1
			while A_<L_ and(F_-A_*E_)/I_>j:A_+=1
			if A_<L_:O_+=G(U_[A_:L_])
			if A_>0:
				V_=(P_-1)*I_;H_=0 if F_<=V_ else K(A_,floor((F_-V_)/E_))
				while H_>0 and M_((F_-(H_-1)*E_)/I_)<P_:H_-=1
				while H_<A_ and M_((F_-H_*E_)/I_)>=P_:H_+=1
				if H_<A_:O_+=X_(k(Y_,k(M_,k(b_,k(Z_,Q_(F_),k(a_,C(H_,A_),Q_(E_))),Q_(I_)))),U_[H_:A_])
		return O_
	_fm=AA[Cr];_fh=Cv+LOG2U6;_df=ceil(_fm['ng_hi'])
	@V
	def _b5(m):return D1*(A-.001*(m/2e1+2.*(z+1)))*C6*AB*.5*E(B,A-u(ceil(4.*m/O),AC,A9,190,i_lo,O))
	@V
	def _c4(m):return K(A,D2*BI(m-C4,Z_ea,h,512))
	_e1=AX.lru_cache(H)(lambda m_,t_:BI(m_,Z_ea,t_,512));_ks=[B1]+[a_[0]for a_ in _sg]+[Dg];_ts=[h]+[a_[1]for a_ in _sg];_bs=[O+a_*_f5 for a_ in _ks];_ns=D(_ts);_ju=[H]+[Bc.joint_u2(O,_f5,c,B1,_ks[a_],h,Z_ea,_conv)for a_ in C(1,_ns)];_jup=[H]+[[(K(h,a_+8)+C4,K(h-a_,_ts[ix]),b_)for(a_,b_)in _ju[ix]]for ix in C(1,_ns)]
	@V
	def _sv(ix,m):
		if ix==0:return _c4(m)
		_p=_sv(ix-1,m);_s=B
		for _d,_t,_b in _jup[ix]:_s+=_b*_e1(m-_d,_t)
		return K(_p,D2*_s)
	import model_bn254_v6 as Ez;_c3=Bv(1975)[0];_fk=(1<<31)*_c3;_ac=lambda da,db:Ez.ntt3_F(63*(da+db+1))+(da+db+1)*4.*_c3;_dm=G((1<<31-A_)*6.*_ac(1<<A_,1<<A_)for A_ in C(32));_aa=G((1<<32-A_)*G(2.*_ac(2<<A_,2<<A_)for A_ in C(A_))for A_ in C(1,32));_aj=_fk+_dm+_aa+(1<<32)*(1224500+2.*_c3)+61.*(1<<32)*_c3+1975.*IDEAL;_b4=N(1<<59);assert _aj<_b4 and log2(_aj)<=58.324;_aq=64;_a6=10611996;_c0=_a6;_ee=0
	for _bh in C(2,_aq+1):
		while _c0%_bh==0:_c0//=_bh
	for _fj in C(1,_aq):
		_c9=1
		for _d6 in C(1,_aq+1):_c9=_c9*(_fj*_aq+_d6)%_a6
		if S.gcd(_c0,_c9%_c0)>1:
			_ee+=1
			for _ag in C(_fj*_aq+1,(_fj+1)*_aq+1):
				while _c0%_ag==0:_c0//=_ag
	assert _c0==1 and _ee==2;_ap=lambda a_,b_,n_:[G(a_[B_]*b_[A_-B_]for B_ in C(E(0,A_-D(b_)+1),K(D(a_),A_+1)))%n_ for A_ in C(D(a_)+D(b_)-1)]
	def _d9(m_,d_,n_):
		B_=[1];A_=1;H_=m_[::-1]
		while A_<d_:A_<<=1;E_=H_[:A_];assert D(E_)+D(B_)-1<=2*A_+1;F_=_ap(E_,B_,n_)[:A_];G_=[((2 if A_==0 else 0)-F_[A_])%n_ for A_ in C(D(F_))];assert D(B_)+D(G_)-1<=2*A_+1;B_=_ap(B_,G_,n_)[:A_]
		return B_[:d_]
	def _cb(a_,b_,n_):
		E_,A_=D(a_)-1,D(b_)-1
		if E_<A_:return a_[:]
		B_=E_-A_+1;F_=_d9(b_,B_,n_);G_=a_[::-1][:B_];assert D(G_)+D(F_)-1<=2*A_+1;H_=_ap(G_,F_,n_)[:B_][::-1];assert D(H_)+D(b_)-1<=2*A_+1;I_=_ap(H_,b_,n_);return[(a_[A_]-(I_[A_]if A_<D(I_)else 0))%n_ for A_ in C(A_)]
	_cl=13199;_ez=[1]
	for _d6 in C(1,9):_ez=_ap(_ez,[_d6,1],_cl)
	_av=[[[-A_*8%_cl,1]for A_ in C(8)]]
	while D(_av[-1])>1:_av.append([_ap(_av[-1][2*A_],_av[-1][2*A_+1],_cl)for A_ in C(0,D(_av[-1])//2)])
	_cr=[_cb(_ez,_av[-1][0],_cl)]
	for _ey in reversed(_av[:-1]):_cr=[_cb(_cr[A_//2],_ey[A_],_cl)for A_ in C(D(_ey))]
	assert[A_[0]for A_ in _cr]==[S.prod(A_*8+B_ for B_ in C(1,9))%_cl for A_ in C(8)];_aw=B0(Z_ea,_df,2.**Cu);_ec=[Ab(Z_ea,_df,.999)+Ac(Z_ea,_bs[1],_ts[0],.999)+(z+1)*PRIME+(B if BOOT_2GATE_ON else _b4)]+[Ac(_bs[a_],_bs[a_+1],_ts[a_],.999)for a_ in C(1,_ns)];_du=_ec[0];_cm=_ec[1]if _ns>1 else B;_db=_ec[-1]if _ns>2 else B;_bv=(C_LLL_CAP if(BOOT_1CAND_CAP_ON and FIX_LLL<=DESCBK_NEW['FIX_LLL'])else FIX_LLL)+EN+(BOOT_K_TRY if BOOT_1CAND_CAP_ON else 144.)*(NORMS+EO)+EQ;_ff=[];_eb=[];_e6=[];_dg=[];_bf=[];_Sall=[[]for _ in C(_ns)];_f8=K(_b5(A_)for A_ in C(1,_df+1))
	for _eu in _fm[AV]:
		_dq=[_ax(ceil(_fh+A_/1e2+.005))for A_ in _eu[3]];_dr=G(_dq);_ml=[floor(_fh+A_/1e2-.005)for A_ in _eu[3]];_svs=[G(_sv(ix,m_)for m_ in _ml)for ix in C(_ns)];_ff.append(_dr);_dg.append((_dr*_dr-G(A_*A_ for A_ in _dq))/2.);_bf.append(_svs[0])
		for ix in C(_ns):_Sall[ix].append(_svs[ix])
		_eb.append(_bv+D(_dq)*(_aw+IDEAL+Cx)+G(_svs[ix]*_ec[ix]for ix in C(_ns)));_e6.append(D(_dq))
	_fo=D(_ff);_f1=G(_ff)/_fo;_cc=G(_eb)/_fo;_cg=G(_dg)/_fo;_ew=G(_e6)/_fo;_cn=sqrt(G((A_-_f1)**2 for A_ in _ff)/(_fo-1));_a4=sqrt(G((A_-_cc)**2 for A_ in _eb)/(_fo-1));_ds=_cn/sqrt(_fo);_dv=_a4/sqrt(_fo);_ah=G(((A_-_f1)/_cn)**3 for A_ in _ff)/_fo;_e3=G(((A_-_f1)/_cn)**4 for A_ in _ff)/_fo;_e4=G(((A_-_cc)/_a4)**3 for A_ in _eb)/_fo;_e5=G(((A_-_cc)/_a4)**4 for A_ in _eb)/_fo;_f0=_f1-3.*_ds;_eh=_cc+3.*_dv;_bj=_ew-3.*sqrt(G((A_-_ew)**2 for A_ in _e6)/(_fo-1)/_fo);_en=sqrt(G((A_-_cg)**2 for A_ in _dg)/(_fo-1)/_fo);_bt=2.**Cw*(_cg+3.*_en)/(_f0/BA);_fg=[ceil(_fh+B_/1e2+.005)for A_ in _fm[AV]for B_ in A_[3]];_c2=[(log2(_ax(A_))-log2(_ax(A_+8)))/8. for A_ in C(K(_fg)-80,E(_fg)+1,8)];_a2=K(_c2);_f9=E(_c2);_ar=_dk=H
	for _dy in(_a2,_f9):
		_bw=A
		for _ak in _fm[C0]:_bw*=(A-A/_ak)/(A-_ak**(_dy-A))
		_dj=[G(_ax(ceil(_fh+A_/1e2+.005))*2.**(_dy*(B_/1e2+BOOT_ALPHA_G))for(A_,B_)in X(A_[3],A_[5]))/_bw for A_ in _fm[AV]];_ao=G(_dj)/G(_ff);D__b=sqrt(G((A_-_ao*B_)**2 for(A_,B_)in X(_dj,_ff))/(_fo-1)/_fo)/_f1
		if _ar is H or _ao-3.*D__b<_ar-3.*_dk:_ar,_dk=_ao,D__b
	_cp=W(_c4(A_)>=_c4(A_+1)for A_ in C(K(_fg)-2,E(_fg)+1))and W(_ax(A_)>=_ax(A_+1)for A_ in C(K(_fg),E(_fg)+1));_el=AX.lru_cache(H)(lambda m_:BI(m_,Z_ea,h,512));_cd=[floor(_fh+B_/1e2-.005)for A_ in _fm[AV]for B_ in A_[3]];_f2=[(log2(_el(A_))-log2(_el(A_+8)))/8. for A_ in C(K(_cd)-90,E(_cd)+1,8)];_cy=K(_f2);_dh=B
	for _dy in(K(_f2),E(_f2)):
		_bw=A
		for _ak in _fm[C0]:_bw*=(A-A/_ak)/(A-_ak**(_dy-A))
		_ef=[G(_c4(floor(_fh+A_/1e2-.005))*2.**(_dy*B_/1e2)for(A_,B_)in X(A_[3],A_[5]))/_bw for A_ in _fm[AV]];_f4=G(_ef)/G(_bf);_cq=sqrt(G((A_-_f4*B_)**2 for(A_,B_)in X(_ef,_bf))/(_fo-1)/_fo)/(G(_bf)/_fo);_dh=E(_dh,_f4+3.*_cq)
	_a7=2.**(A+1e1*_cy)/_dh;_ae=[B]*161;_ae[0]=A;_d5={}
	for _b9 in _fm[C0]:
		if _b9<=256:
			_ci=[B]*161;_fc=A;_et=A/_b9;_a1=A-_et;_fj=0;_d7=log2(_b9)
			while _fc>1e-13:
				_dn=P(I(_fj*_d7))
				if _dn>160:break
				Bh_c=_a1*_fc
				for _bd in C(161-_dn):_ci[_bd+_dn]+=_ae[_bd]*Bh_c
				_fc*=_et;_fj+=1
			_ae=_ci
		else:_e8=P(I(log2(_b9)));_d5[_e8]=_d5.get(_e8,B)+A/_b9
	for(_e8,_bq)in a(_d5.items()):
		_ci=[B]*161;_a5=exp(-_bq);_fj=0
		while _a5>1e-14:
			_dn=_fj*_e8
			if _dn>160:break
			for _bd in C(161-_dn):_ci[_bd+_dn]+=_ae[_bd]*_a5
			_fj+=1;_a5*=_bq/_fj
		_ae=_ci
	_dw={}
	for(_c1,_dd)in d(_ae):
		if _dd>1e-08:_bx=_c1+1&~1;_dw[_bx]=_dw.get(_bx,B)+_dd
	_dc=AW(_dw.items());_ck=AX.lru_cache(H)(lambda m_:_ax(m_-BOOT_ALPHA_G));_bz=AX.lru_cache(H)(lambda m_:G(B_*_ck(m_-A_)for(A_,B_)in _dc));_em=AX.lru_cache(H)(lambda m_:G(B_*_el(m_-A_)for(A_,B_)in _dc));_b7=[];_cx=[];_au=[]
	for _eu in _fm[AV]:
		_bc=_cw=A0_c=B
		for(_eg,_ai)in X(_eu[3],_eu[5]):_cj=ceil(_fh+_eg/1e2+.005);_b8=floor(_fh+_eg/1e2-.005);_d4=P(I(_ai/1e2))+1&~1;_bc+=_ck(_cj-_d4)*(_ck(_cj)/_bz(_cj));_cw+=_el(_b8-_d4)*(_el(_b8)/_em(_b8));A0_c+=_el(_b8)
		_b7.append(_bc);_cx.append(_cw);_au.append(A0_c)
	_e7=G(_b7)/G(_ff);_at=sqrt(G((A_-_e7*B_)**2 for(A_,B_)in X(_b7,_ff))/(_fo-1)/_fo)/(G(_ff)/_fo);_fd=G(_cx)/G(_au);_ej=sqrt(G((A_-_fd*B_)**2 for(A_,B_)in X(_cx,_au))/(_fo-1)/_fo)/(G(_au)/_fo);_a3=[_bv+_e6[ix]*(_aw+IDEAL+Cx)+4.*G(_Sall[jx][ix]*_ec[jx]for jx in C(_ns))for ix in C(_fo)];_c5=G(_a3)/_fo;_bm=_c5+3.*sqrt(G((A_-_c5)**2 for A_ in _a3)/(_fo-1)/_fo);_b6=_f8*(_f0/BA)*(A-_bt);_ep=Ey(B,_df);_af=_eh;_do=(2.**Cu+144.)/_bj*_af;_ek=G(2.*Eu(A_)for A_ in a(CN|{Z_ea}))+EP;_f7=z*Aj(R,_eo)+(Aj(R,N(AM))if _eo<N(AM)else B);_dz=z*Ak(R,_eo)+(Ak(R,N(AM))if _eo<N(AM)else B);B__b=z*Al(R,_eo)+(Al(R,N(AM))if _eo<N(AM)else B);_bg=a(A_[0]for A_ in CB if A_[1]==R);_e2=Q(on=q(Cz),rows=_bg,w_vals=[CB[A_,R]for A_ in _bg],phi_vals=[DK[A_,R]for A_ in _bg],c_vals=[DL[A_,R]for A_ in _bg],params=Q(LB=O,x_ea=Z_ea,nA=_eo,nB=N(AM),kA=z,tau=h));_c8,_c7,_f3=_f7,_dz,B__b
	if Cz:_gkn=M((O+a_*_f5,b_)for a_,b_ in _sg);_ksc=2 if BOOT_KNAP_S4_ON else 1;_e9,_e0,_az=[Bc.boot_gate_knapsack_sg(_bg,_e2[A_],O,Z_ea,_eo,N(AM),z,h,_gkn,sc=_ksc)for A_ in(Cq,Cp,Co)];_c8=K(BM(_e9[0]),_f7);_c7=K(BM(_e0[0]),_dz);_f3=K(BM(_az[0]),B__b);_e2.update(w_cfg=_e9[1],phi_cfg=_e0[1],c_cfg=_az[1],sc=_ksc)
	_a0,_ed,_a9=CL(_df,O,AC,A9,R);_bperr=abs(G(u(ceil(4.*_df/O),AC,A9,q_,u_,O)for(q_,u_,*_)in _lb_lo[R])+G(u(ceil(4.*_df/O),AC,A9,q_,u_,O)for(q_,u_,*_)in AD[R])-u(ceil(4.*_df/O),AC,A9,i_lo,590,O))if BOT_SUBBINS_ON else B;_c8+=_a0;_f7+=_a0;_c7+=_ed;_dz+=_ed;_f3+=_a9;B__b+=_a9;_dx=A/(A-_c7)if _c7<A else H;_x0=_dx if _dx is not H else 1e6;_cz=A/(A-_dz)if _dz<A else H;_dt=_x0/_b6;_bl=_af/_b6+_do+_c8+(_b4 if BOOT_2GATE_ON else B);_d3=_ek+_x0*_bl;_bk=2.*_d3/AI;_b0=_f8*(_f0/(2.*BA)-2.**Cw*(_cg+3.*_en));_es=log2(2.*(_ek+_x0*(_af/_b0+_do+_c8))/AI);_as=log2(2.*(_ek+_x0*(_bm/_b6+_do*_bm/_af+_c8))/AI);_d8=log2(_bk);_f6=_bk/2.**Ct;_fe=log2(2.*_x0*_c8/AI);_eq=log2(2.*(_ek+_x0*(_af/_b6+_do))/AI);return Q(ok=_c7<=.6 and _dx is not H and _dx<5. and _aj<_b4,mode='pure_k1_boole_wald_iid_dp_boot',multi_lb_on=q(MULTI_LB_ON),used_lbs=a(CN|{Z_ea}),nodes=D(Ae),lb=O,nb_r=AY,nb_alpha=BJ,p0_floor=C5,base_prim=DE,counted_frac=AB,two_log=_d8,desc_cap_log2=Ct,markov_cap_fail=_f6,two_dag=_fe,two_boot_exp=_eq,boot_split_ps_ir_log2=I(log2(_aj),3),boot_split_det_charge_log2=I(log2(_b4),3),boot_cfg=AW(DG),boot_dp_lattices=_fo,boot_dp_mean_k=G(_e6)/_fo,boot_dp_E_mean=_f1,boot_dp_E_se=_ds,boot_dp_E_cv=I(_cn/_f1,4),boot_dp_E_min_ratio=I(K(_ff)/_f1,4),boot_dp_E_skew=I(_ah,3),boot_dp_E_kurt=I(_e3,2),boot_dp_W_mean_log2=log2(_cc),boot_dp_W_se_rel=_dv/_cc,boot_dp_W_cv=I(_a4/_cc,4),boot_dp_W_max_ratio=I(E(_eb)/_cc,4),boot_dp_W_skew=I(_e4,3),boot_dp_W_kurt=I(_e5,2),boot_dp_K_min=K(_e6),boot_dp_K_lo=_bj,boot_dp_Q_mean=_cg,boot_dp_pair_loss=_bt,boot_dp_strip_ir=_aw,boot_dp_cst_min=_f8,boot_dp_cst_used_min_max=[K(_b5(A_)for A_ in set(_fg)),E(_b5(A_)for A_ in set(_fg))],boot_dp_slope_lo=_a2,boot_dp_slope_hi=_f9,boot_dp_first_moment_factor=_ar,boot_dp_first_moment_factor_se=_dk,boot_dp_surv_monotone=_cp,boot_dp_ecm_ir=_du,boot_dp_fix_ir=_bv,boot_dp_surv_per_lattice=G(_bf)/_fo,boot_charge=BA,boot_two_log_if_charge8=_es,boot_two_log_if_survivors_x4=_as,boot_dp_overshoot_share=_do/(_af/_b6),boot_dp_ecm_share_of_W=G(G(_Sall[ix][jx]*_ec[ix]for ix in C(_ns))for jx in C(_fo))/_fo/_cc,boot_2gate_on=q(BOOT_2GATE_ON),boot_3gate_on=q(r),boot_sg_on=q(_sgo),boot_sg_n_gates=_ns,boot_sg_gates=[list(a_)for a_ in _sg],boot_sg_surv_per_lat=[G(a_)/_fo for a_ in _Sall],boot_sg_ecm_per_lat=_ec,boot_3gate_b_mid1=_ay,boot_3gate_tau15=_a8,boot_3gate_g15_surv=G(_Sall[1])/_fo if _ns>1 else B,boot_3gate_g15_ecm_ir=_cm,boot_2gate_b_mid=B4,boot_2gate_tau2=B3,boot_2gate_g2_surv=G(_Sall[-1])/_fo if _ns>2 else B,boot_2gate_g2_ecm_ir=_db,boot_2gate_mono=W(_sv(ix,A_)>=_sv(ix,A_+1)and(ix==0 or _sv(ix,A_)<=_sv(ix-1,A_))for ix in C(_ns)for A_ in C(K(_fg)-2,E(_fg)+1)),bot_subbins_on=q(BOT_SUBBINS_ON),bot_subbins_n=D(AD[Y])+D(AD[R]),bot_subbins_part_err=_bperr,bot_subbins_mu_min=CE if BOT_SUBBINS_ON else K(CC.values()),bot_subbins_p0_max=CF if BOT_SUBBINS_ON else E(BY.values()),boot_dp_surv_slope_lo=_cy,boot_dp_surv_smallprime_factor=_dh,boot_dp_surv_margin=_a7,boot_dp_first_moment_exact_nl=I(_e7,4),boot_dp_first_moment_exact_nl_se=I(_at,4),boot_dp_surv_exact_nl=I(_fd,4),boot_dp_surv_exact_nl_se=I(_ej,4),boot_dp_ng_hi=_df,boot_x_ea=I(Z_ea,4),boot_root_retained_bytes_log2=I(log2(C8(0,Z_ea,A)/8.),4),boot_root_bytes_log2=I(log2(8.*C8(0,Z_ea,A)/8.),4),boot_prob=_b6,boot_miss=_ep,phi_dag_one=_c7,p_boot_tree=_c7,e_runs_per_log=_dx,e_trials_per_log=_dt,c_det_one=_f3,w_dag_one=_c8,w_dag_one_wc=_f7,phi_dag_one_wc=_dz,e_runs_per_log_wc=_cz,c_det_one_wc=B__b,boot_knap=_e2,bot_jcut=U,bot_r=(BOT_R,),bot_mu=CC,bot_p0=BY,bbw=_a0,bbp=_ed,bbc=_a9,p_node_abort=B,p_repeat_loss=B,p_descent_fail=B,repeat_prob=B,mu_min=K(A_['mu']for A_ in Ae.values()),p0_max=E(A_['p0']for A_ in Ae.values()),p0_min=K(A_['p0']for A_ in Ae.values()),**_lb_meta)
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
	m='swap_back_sr_updates';import bisect,json,random;from pathlib import Path;import model_bn254_v6 as D;AQ=D.load_data();y=AQ[Ag];b=D.build_exact_int_geom(y)[0];A=D.P_BN254;n=U(3,-1,A);AR=D.load_witnesses();B1=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];c=0xa8ccdee3ccdbd36d;AS=[D.b62d(A)for A in AR[BH][0][0].split()];AT=[[A if C==6+B else 0 for C in C(12)]for B in C(6)]
	for L in C(6):AU=[1 if A==L else 0 for A in C(6)];z=[G(AU[A]*D.ZK_NUM[A][B]for A in C(6))*n%A for B in C(6)];B2=[3*B%A for B in D._pmul_h(AS,z,A)];B3=[G(B1[B][A]*B2[A]for A in C(6))*n%A for B in C(6)];AT.append(AU+[B-A if B>A//2 else B for B in B3])
	def A0(B_in,sn,sd,lim):G,A=bareiss_lll_12d(B_in,b,sn,sd,O,11,40);H,B=bareiss_lll_12d(G,b,sn,sd,O,9,10);D=A[l]+B[l];C,J,E,K=A['uniform_limbs'];F=A['wc_det_ir_int']+11*(12*J*C+60*E*K+275*E*C)+6188*C*C;B.update(stage1_swaps=A[l],stage2_swaps=B[l],two_stage_total_swaps=D,two_stage_s_max_d0=A[Af],two_stage_joint_wc_ir_int=F,two_stage_joint_wc_ir_log2=ceil(log2(F)*1e2)/1e2,two_stage_measured_ir_log2=I(log2(2.**A[Ae]+2.**B[Ae]),2));B[AL]=A[AK]and A[AG]and A[AF]==0 and A[AC]and D<=A[Af]and B['two_stage_joint_wc_ir_log2']<lim;return H,B
	X,H=A0(AT,c,1,4e1);A2=verify_bareiss_910_cert(X,b,c,1);_SQ_BASIS_CACHE['boot0']=X
	for AV in X:
		z=[G(AV[A]*D.ZK_NUM[A][B]for A in C(6))*n%A for B in C(6)];B4=[G(AV[6+A]*D.ZK_NUM[A][B]for A in C(6))*n%A for B in C(6)]
		if D._pmul_h(AS,z,A)!=B4:A2=J
	AX=[[A7(A,B)for(A,B)in A]for A in y['EMB_ZK']];B5=[A7(A,B)for(A,B)in y['EMB_W']];AY=M(M(A.real for A in A)for A in AX);AZ=M(M(A.imag for A in A)for A in AX);Bb=log2(AQ[A1][As]['4']);A3=random.Random(seed);d=[factorial(A)for A in C(13)];Aa=[]
	for e in C(2):
		for f in C(2):
			for g in C(5):
				if(B6:=16-16*e-9*f-4*g)<0:continue
				for A4 in C(K(B6,12-e-f-g)+1):
					if(Ab:=A4+g+f+e)==0:continue
					Aa.append((d[12]//(d[12-Ab]*d[A4]*d[g]*d[f]*d[e])*(1<<Ab),(A4,g,f,e)))
	B7=[];Ah=0
	for(B8,A5)in Aa:Ah+=B8;B7.append(Ah)
	h=[];A6=AW(X)
	for A8 in C(12):
		for L in C(A8+1,12):A6.append([X[A8][A]+X[L][A]for A in C(12)]);A6.append([X[A8][A]-X[L][A]for A in C(12)])
	for Ai in A6:
		Aj,Ak=Ai[:6],Ai[6:];Al=E(0,E(E(Z(A)for A in Aj),E(Z(A)for A in Ak),1).bit_length()-40);Am=N(1<<Al);An=[A/Am for A in Aj];Ao=[A/Am for A in Ak];Ap=B
		for L in C(3):Aq=A7(S.sumprod(AY[L],An),S.sumprod(AZ[L],An));Ar=A7(S.sumprod(AY[L],Ao),S.sumprod(AZ[L],Ao));p=D.U_BN254*B5[L]*Aq*Aq-Ar*Ar;Ap+=log2(p.real*p.real+p.imag*p.imag)+4.*Al
		h.append(Ap-Cv-LOG2U6)
	h.sort();H['live_boot0_144_offsets_min_med_max']=[I(h[0],2),I(h[72],2),I(h[-1],2)];H['boot0_exact_match']=A2;q={}
	for(B9,At)in((18,'sq162_g'),(23,'sq213_f')):
		A5,BA,BB,BC=AR[Ad][B9];R,BD,BE=D.b62d(BA),D.b62d(BB),D.b62d(BC);BF=U(3,-1,R);A9=[1]
		for A5 in C(5):A9.append(A9[-1]*BD%R)
		Au=[G(D.ZK_NUM[B][A]*A9[A]for A in C(6))*BF%R for B in C(6)];AA=Au+[-BE*A%R for A in Au];Av=U(AA[0],-1,R);BG=[[R if A==0 else 0 for A in C(12)]]+[[-AA[A]*Av%R-(R if-AA[A]*Av%R>R//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];BI,q[At]=A0(BG,1,1,34.);_SQ_BASIS_CACHE[At]=BI
	Y=(1<<220)-1;BJ=[A3.randrange(-Y//2,Y//2)for A in C(11)];BK=[[Y if A==0 else 0 for A in C(12)]]+[[BJ[A]if B==0 else 1 if B==A+1 else 0 for B in C(12)]for A in C(11)];A5,q['sq220_wc']=A0(BK,1,1,34.)
	def BL(mat,k):
		B=[[F(mat[A][B])for B in C(k)]for A in C(k)];D=F(1)
		for A in C(k):
			E=next(C for C in C(A,k)if B[C][A]!=0)
			if E!=A:B[A],B[E]=B[E],B[A];D=-D
			G=B[A][A];D*=G
			for H in C(A+1,k):
				J=B[H][A]/G
				for I in C(A,k):B[H][I]-=J*B[A][I]
		return D
	import fd_bounds as BM;Aw,T,a=BM.verify_g6_sylvester_eigs(b);V=[P(BL(b,A))for A in C(1,7)];BN=V+[V[5]*V[A-7]for A in C(7,13)]
	def AB(d12,ln,lx,q):return G(E(j,G(log2(ln[A])for A in C(A)),log2(d12)-2*(12-A)*log2(q)-G(log2(lx[A])for A in C(12-A)))for A in C(1,12))
	def i(J,ex,xm,b2,lm,st):
		O=st;I=E(A.bit_length()for A in J);i=G(A.bit_length()for A in J[:11]);X=log2(J[11]);j,k,l,m=(I+63)//64,(ceil(1.5*I+9)+63)//64,(I+9+63)//64,(ceil(.5*I+9)+63)//64;L=[N(i)];Q=[];Y=0
		for(S,(Z,a))in enumerate(O):
			T=log2(N(a)/N(Z))
			if S==0:D=[0]+[A.bit_length()for A in J];F=E(B,.5*(log2(b2)+I-log2(lm)))+8.
			else:n,o=O[S-1];R=log2(_A/(N(n)/N(o)-.25));D=[0]+[K(J[A-1].bit_length(),ceil(A*(12-A)/2.*R+A/12.*X))for A in C(1,13)];F=E(B,.5*(log2(b2)-log2(lm)+11.*R))+8.
			b=ceil(E(_A,.5*(log2(4.*b2)-log2(lm))+8.));p=(b+63)//64;H=(ceil(F)+63)//64;A=[0]+[(D[A]+63)//64 for A in C(1,13)];M=[0]+[(ceil(D[A]+F)+63)//64 for A in C(1,13)];c=lambda u,dd:48 if dd==2 and u<=3 else 20 if dd==1 and u<=2 else K(12*u*dd,E(1,u-dd+1)*(16*dd+60)if dd>=2 else 19*E(1,u-dd+1)+8*u+68);d=86 if ceil(F)<=127 and b<=127 else 60*H*p
			def q(j):C=E(D[j-1],D[j],D[j+1]);B=E(ceil(D[j]+F),ceil(D[j+1]+F));return 80 if C<=64 and B<=127 else 116 if C<=64 and B<=191 else 126 if E(D[j-1],D[j])<=64 and D[j+1]<=128 and B<=191 else 154 if D[j-1]<=64 and E(D[j],D[j+1])<=128 and B<=191 and B+E(D[j],D[j+1])<=254 else 177 if C<=128 and B<=191 else 228 if C<=128 and B<=255 else 44*E(M[j],M[j+1])*A[j]
			r=0,10,19,28,28,37,46,57,57,66,75,86
			def s(k_):
				B=k_
				if H<=2 and W(A[B]<=2 for B in C(1,B)):return K(G(5*H*A[B]for B in C(1,B)),r[B-1])
				if H<=2:D=G(1 for B in C(1,B)if A[B]==1);E=11*((D+3)//4)if H==1 else 10*D;return E+G(K(5*H*A[B],34 if A[B]<=4 else 67 if A[B]<=8 else 5*H*A[B])for B in C(1,B)if A[B]>1)
				return G(5*H*A[B]for B in C(1,B))
			e=E(G(c(M[B],A[B])+d+s(B)for B in C(1,B+1))for B in C(1,12));t=c(M[1],A[1])+d;u=G(9 if A[B]==1 and M[B]<=2 else 12 if A[B]<=2 and M[B]<=3 else 8*A[B]+8 for B in C(1,11));v=E(12*A[B]*A[B]+(11-B)*q(B)+22*A[B]+(44 if A[B]==2 else 26 if A[B]==1 else 0)+(35 if E(D[B-1],D[B],D[B+1])<=128 and E(ceil(D[B]+F),ceil(D[B+1]+F))<=255 else 0)for B in C(1,12));P=E(A[B]for B in C(1,12));f=K(15*P*P,850 if P<=8 else 15*P*P);U=e+u+v+2*f;Y+=10*e+t+11*f+6188*A[12]*A[12];Q.append((U,T,U/T))
			if S<len(O)-1:R=log2(_A/(N(Z)/N(a)-.25));L.append(E(xm,G(K(J[A-1].bit_length(),A/12.*X+A*(12-A)/2.*R)for A in C(1,12))))
			else:L.append(xm)
		g=[];V=B
		for(U,T,w)in Q:V=E(V,w);g.append(V)
		h=ceil(Y+G(g[A]*E(B,L[A]-L[A+1])+Q[A][0]for A in C(len(O))))+ex;x=G(ceil(E(B,L[A]-L[A+1])/Q[A][1])for A in C(len(O)));return h,ceil(log2(h)*1e2)/1e2,I,x,[j,k,l,m]
	AD=E(b[A][A]for A in C(6));Ax=[A**(2*B)*V[B-1]for B in C(1,7)]+[A**12*V[5]*c**(B-6)*V[B-7]for B in C(7,13)];Ay=[Y*Y*BN[A-1]for A in C(1,13)];BO=[((1<<59)-1)**2]*12;BP=[1764**A*V[A-1]for A in C(1,7)]+[1764**6*V[5]*1000**(A-6)*V[A-7]for A in C(7,13)];k=(1<<64)-1;Az=[k*k*BP[A-1]for A in C(1,13)];A_=(11,40),(9,10);r=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4);BQ=(5,16),(3,8),(1,2),(5,8),(3,4),(7,8),(24,25);AE,AH,BR,BS,BT=i(Ax,0,AB(Ax[11],o(T+[c*A for A in T]),o(a+[c*A for A in a],reverse=O),A),ceil(6*A*A*E(a)+c*AD),N(K(T)),A_);AI,AJ,Bc,BU,BV=i(Ay,0,AB(Ay[11],o(T+T),o(a+a,reverse=O),Y),ceil(Y*Y*E(a)+AD),N(K(T)),A_);s,t,Bd,Be,Bf=i(BO,13828,B,((1<<59)-1)**2+1,_A,r);AM={A:i([((1<<A)-1)**2]*12,13828,B,((1<<A)-1)**2+1,_A,r)[0]for A in(55,56,58,59,60,61,62,63)};u,v,Bg,BW,BX=i(Az,0,AB(Az[11],o([1000*A for A in T]+[1764*A for A in T]),o([1000*A for A in a]+[1764*A for A in a],reverse=O),k),3528*k*k*AD,1e3*K(T),BQ);AN=(1<<59)-1;BY=[[AN if A==0 else 0 for A in C(12)]]+[[A3.randrange(-AN//2,AN//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,w=bareiss_lll_12d(BY,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,9,32,r[1:]);AO=(1<<63)-1;BZ=[[AO if A==0 else 0 for A in C(12)]]+[[A3.randrange(-AO//2,AO//2)if A==0 else 1 if A==B+1 else 0 for A in C(12)]for B in C(11)];_,x=bareiss_lll_12d(BZ,[[1 if A==B else 0 for B in C(6)]for A in C(6)],1,1,O,9,32,r[1:]);AP=w[AK]and w[AG]and w[AF]==0 and w[m]==0 and x[AK]and x[AG]and x[AF]==0 and x[m]==0 and W(AM[A]+20000<=PAIR_SETUP_BY_LB[A]for A in PAIR_SETUP_BY_LB);B0=Aw and BR==H['max_d_bits']and AE<=2.**AH and AH<=35.25 and AE<=FIX_LLL and AI<=2.**AJ and AJ<=30.23 and AI<2**36 and s<=2.**t and t<=22.99 and s<=PAIR_SETUP and u<=2.**v and v<=27.78 and u<2**27.78 and AP;Ba=B0 and H[AK]and H[AG]and H[AF]==0 and H[m]==0 and H[AC]and H[AL]and H['wc_det_ir_log2']<4e1 and H[Ac]<32. and A2 and W(A[AK]and A[AG]and A[AF]==0 and A[m]==0 and A[AC]and A[AL]and A[Ac]<28. for A in q.values());return Q(ok=Ba,zero_float_lll=O,unified_delta='9/10',input_uniform_wc=O,input_uniform_wc_proved=B0,g6_lambda_min_gt_50k=Aw,univ_boot_wc_ir_int=AE,univ_boot_wc_ir_log2=AH,univ_boot_s_max=BS,univ_boot_limbs=BT,univ_sq220_wc_ir_int=AI,univ_sq220_wc_ir_log2=AJ,univ_sq220_s_max=BU,univ_sq220_limbs=BV,univ_pair_setup_p59_ir_int=s,univ_pair_setup_p59_ir_log2=t,univ_pair_setup_by_nb=AM,pair_setup_budget_log2=I(log2(PAIR_SETUP),3),pair_setup_p59_proved=s<=PAIR_SETUP and t<=22.99 and AP,pair_setup_p63_proved=AM[63]+20000<=PAIR_SETUP_BY_LB[63]and AP,univ_lat_b2_p61_ir_int=u,univ_lat_b2_p61_ir_log2=v,univ_lat_b2_p61_s_max=BW,univ_lat_b2_p61_limbs=BX,lat_b2_p61_proved=u<2**27.78 and v<=27.78,inductive_sr_inv_ok=O,all_step_lam_tracked=O,swap_back_sr_zero_ok=O,boot_p6=H,special_q_live=q)
def verify_live_mont5_and_suyama12_ecm(seed=20261120):
	import random;X=random.Random(seed);H=(1<<64)-1;b=S.gcd
	def Bd(a_int,b_int,N_int,n0p):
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
	def Be(a_int,b_int,N_int,n0p):
		E=b_int;F=a_int;B=N_int;G=[F&H,F>>64&H];I=[E&H,E>>64&H];J=[B&H,B>>64&H];A=[0,0,0]
		for K in C(2):L=G[K]*I[0]+A[0];M=L&H;R=L>>64;N=G[K]*I[1]+A[1]+R;S=N&H;T=A[2]+(N>>64);O=M*n0p&H;U=M+O*J[0]>>64;P=O*J[1]+S+U;A[0]=P&H;Q=T+(P>>64);A[1]=Q&H;A[2]=Q>>64
		D=A[0]|A[1]<<64|A[2]<<128;return D-B if D>=B else D
	AR=AU=AV=O
	for h in C(32):
		F=X.getrandbits(318)|1<<318|1;Bf=-U(F,-1,1<<64)&H;A8=X.randrange(F);A9=X.randrange(F)
		if Bd(A8,A9,F,Bf)!=A8*A9*U(1<<320,-1,F)%F:AR=J
		i=(1<<128)-1 if h==0 else(1<<127)+1 if h==1 else X.getrandbits(126)|1<<126|1;Bg=-U(i,-1,1<<64)&H;Ar=X.randrange(i);j=X.randrange(i)
		if Be(Ar,j,i,Bg)!=Ar*j*U(1<<128,-1,i)%i:AU=J
		e,V=A8|1,A9;AW=0
		while V>0:
			AW+=1
			if V&1==0:V>>=1
			else:
				if e<V:e,V=V,e
				if e==V:break
				e,V=V,e-V>>1
		if e!=b(A8|1,A9)or AW>640 or AW*138.+3e1>lehmer_gcd_ir(320):AV=J
	At=279;Au=47<=mul_L(2)and At<=mul_L(5)and W(22*A*A+32*A+21<=mul_L(A)for A in C(6,101))
	def AA(n):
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
	def Bh(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def Av(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def AB(k,X,Z,a24,N):
		O=a24;B,C=X,Z;D=(X+Z)%N;E=(X-Z)%N;F=D*D%N;A=E*E%N;G=(F-A)%N;H,I=F*A%N,G*(A+O*G)%N
		for P in bin(k)[3:]:
			if P=='1':J=(B-C)*(H+I)%N;K=(B+C)*(H-I)%N;L=(J+K)%N;M=(J-K)%N;B,C=Z*L*L%N,X*M*M%N;D=(H+I)%N;E=(H-I)%N;F=D*D%N;A=E*E%N;G=(F-A)%N;H,I=F*A%N,G*(A+O*G)%N
			else:J=(B-C)*(H+I)%N;K=(B+C)*(H-I)%N;L=(J+K)%N;M=(J-K)%N;H,I=Z*L*L%N,X*M*M%N;D=(B+C)%N;E=(B-C)%N;F=D*D%N;A=E*E%N;G=(F-A)%N;B,C=F*A%N,G*(A+O*G)%N
		return B,C
	Bi=[A for A in C(2,180)if AA(A)];Bj=[A**P(log(180)/log(A))for A in Bi];AC=30;Bk=[A for A in C(1,AC//2)if b(A,AC)==1]
	def Aw(arr,modN):
		C=arr;B=modN;A=b(C[-1],B)
		if A==1:return 1
		I=A if 1<A<B else B;E,F=0,D(C)-1
		while E+1<F:
			G=(E+F)//2;H=b(C[G],I)
			if 1<H<I:return H
			if H==1:E=G
			else:F=G
		return A if 1<A<B else 1
	Ax=u=v=AX=AY=AZ=Ay=w=y=0
	for h in C(8):
		L=X.randrange(1<<16,(1<<17)-1)|1
		while not AA(L):L+=2
		Z=X.randrange(1<<16,(1<<17)-1)|1
		while not AA(Z)or Z==L:Z+=2
		Aa=X.randrange(1<<221,(1<<222)-1)|1
		while not AA(Aa):Aa+=2
		F=L*Z*Aa
		for Ab in C(6,14):
			Ax+=1;k=(Ab*Ab-5)%F;AD=4*Ab%F;Bl=(AD-k)%F;Az=16*k*k*k*AD%F;Ac=b(Az,F)
			if Ac>1:
				if Ac in(L,Z):
					u+=1;v+=1;AZ+=1
					if Ac==L:w+=1;y+=1
				continue
			z=U(Bl,3,F)*(3*k+AD)*U(Az,-1,F)%F;l,d=U(k,3,F),U(AD,3,F);m=[d]
			for Bm in Bj:l,d=AB(Bm,l,d,z,F);m.append(m[-1]*d%F)
			Bn=m[-1]%L==0;Bo=m[-1]%Z==0;Bp,Bq=Bh(l,d,z,F);AE={1:(l,d),2:(Bp,Bq)}
			for A0 in C(3,AC//2):Br,Bs=AE[A0-1];Bt,Bu=AE[A0-2];AE[A0]=Av(Br,Bs,l,d,Bt,Bu,F)
			Ad,Ae=AB(AC,l,d,z,F);AF,AG=AB(6,Ad,Ae,z,F);A_,B0=AB(5,Ad,Ae,z,F);n=1;Af=[1]
			for h in C(6,55):
				for A0 in Bk:Bv,Bw=AE[A0];n=n*(AF*Bw-AG*Bv)%F
				Af.append(n);Bx,By=Av(AF,AG,Ad,Ae,A_,B0,F);A_,B0,AF,AG=AF,AG,Bx,By
			f=Bn or n%L==0;AI=Bo or n%Z==0
			if not(f or AI):continue
			u+=1
			if f:w+=1
			if f and AI:AX+=1
			AJ=Aw(m,F)
			if AJ in(L,Z):
				v+=1;AZ+=1
				if f and(AJ==L or b(m[-1],F//AJ)==L or b(n,F//AJ)==L):y+=1
				if f and AI:AY+=1
			else:
				Ag=Aw(Af,F)
				if Ag in(L,Z):
					v+=1;Ay+=1
					if f and(Ag==L or b(Af[-1],F//Ag)==L):y+=1
					if f and AI:AY+=1
	B1=v/N(E(1,u));B2=y/N(E(1,w));import model_bn254_v6 as B3;o=B3.rho_tab_1024();A2=B3.load_data()[A1];M=set();B4=E(A[1]for A in QBINS);B5=E(A[2]for A in QBINS);B6={P(A):B for(A,B)in A2[As].items()}
	for Ah in A2[AH]:
		B7,Bz,B8,B_,C0,C1,C2,C3=Ah[:8];g=N(Ah[9])if MULTI_LB_ON and D(Ah)>9 else 59.;Ai=N(B_);AK=g+C0*(Ai-g)/c if Ai>g else g;C4=log2(B6[C3]);B9=(Bz+C4)/12.;C5=ceil(DF*B9+B4-(B7 if B8==Y else B));C6=ceil(12.*B9+LOG2U6+B5-(B7 if B8==R else B));BA=ceil(C1*AK+C2*Ai);C7=ceil(BA+A3);M.add((g,C5));M.add((g,C6))
		if AK>g+1e-09:M.add((I(AK,4),BA));M.add((I(AK,4),C7))
	bAM,bDg,_,_=A2[BH];bB1,bh=A2['ea'];bAj=(bAM-59.)/c;M.add((I(59.+bB1*bAj,4),ceil(A2[Cr]['ng_hi'])));M.add((I(59.+BOOT_KM1*bAj,4),P(bh)));M.add((I(59.+BOOT_KM*bAj,4),P(BOOT_TAU15)));M.add((I(59.+bDg*bAj,4),P(BOOT_TAU2)))
	if BOT_SUBBINS_ON:
		import fd_bounds as BI
		for(BJ,CC)in((Y,BI.BOT_R_F),(R,BI.BOT_R_G)):
			for(CD,CE)in enumerate(CC):BK=P(I(10*CT_CUT))+CD;BL=BK/1e1;CF=(BK+1)/1e1;CG=log2(B6[CE]);BM=(CF+CG)/12.;M.add((CT_CUT,ceil(DF*BM+B4-(BL if BJ==Y else B))));M.add((CT_CUT,ceil(12.*BM+LOG2U6+B5-(BL if BJ==R else B))))
	p=N(A6);AL=0;Al=O;BN=log2(AS);A4=.05;BO=D(o);BP=A5/T;Am=P;AM={}
	for(q,CH)in a(M):
		h,r,j,BQ,BR=C_(q,CH,t,o)
		if BQ and BQ>r:Al=J
		AN=E(1,P(ceil((q-16.)/A4)));AO=q,r,j,BR
		if AO in AM:
			if AM[AO]<p:p=AM[AO]
			AL+=AN;continue
		BS=sqrt(r);CI=2./(BS*log(BS));BT=A/log2(r);BU=AT/BR;A7=N(A6)
		for BV in C(0,AN,20):
			BW=K(AN,BV+20);CJ=x(K(q,16.+BW*A4),r,j,o,J)*BU
			for CK in C(BV,BW):
				An=16.+CK*A4;BX=q if An+A4>q else An+A4;BY=(An-BN)*BT;BZ=(BX-BN)*BT;Ao=BY-2. if BY>3. else A
				if Ao<=A:Ba=A
				else:Bb=Am(Ao*BP);Ba=o[Bb]if Bb+1<BO else A/factorial(Am(Ao))
				if BZ<=A:Ap=A
				else:Aq=BZ*BP;s=Am(Aq);Ap=o[s+1 if Aq>s else s]if(s+1 if Aq>s else s)<BO else B
				AP=A-Ba/(Ap if Ap>1e-300 else 1e-300)*CI
				if AP<B:AP=B
				AQ=CJ*AP
				if AQ<1.05:AQ=x(BX,r,j,o,J)*AP*BU
				if AQ<A7:A7=AQ
		AM[AO]=A7
		if A7<p:p=A7
		AL+=AN
	Bc=Al and p>=A and D(M)>=40 and AL>=50000;CL=AR and AU and AV and Au and u>=45 and AX>=15 and w>=40 and B1>=.85 and B2>=.85 and Bc;return Q(ok=CL,mont5_32_exact_ok=AR,mont2_32_exact_ok=AU,lehmer32_exact_ok=AV,cios5_exact_ir=At,mont5_budget_ir=MONT5,all_L_5_100_below_budget=Au,suyama12_curves=Ax,suyama12_smooth_hits=u,suyama12_isolated_single_prime=v,suyama12_multi_factor_hits=AX,suyama12_multi_factor_split=AY,suyama12_p1_hits=w,suyama12_p1_isolated=y,suyama12_p1_cond_iso_rate=I(B2,4),suyama12_s1_iso=AZ,suyama12_s2_iso=Ay,suyama12_per_curve_cond_iso_rate=I(B1,4),ecm_1rung_t2_ok=Bc,ecm_1rung_targets=D(M),ecm_1rung_intervals_checked=AL,ecm_1rung_min_iv_ratio=I(p,6),ecm_1rung_w_le_b1=Al)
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
	import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as AV;A7=L.load_data();BB=A7[Ag];BC=L.build_exact_int_geom(BB)[0];AW=L.ZK_NUM;v=L.W_COEFFS;A8,BD=AV._eval_zk_mod,AV._eval_poly_mod;AX=L.load_witnesses();p=AX['deg8_campaign'];e=p['tower'];V,N,Aa,BE,Ab,BF,BG,BH=e['u_t'],e['p_t'],e['r_t'],e['lb'],e['nA'],e['nB'],e['kA'],e['kB'];j,Ac,w,Ae=1<<BE,1<<Ab,1<<BF,1<<2*Ab;q=L._isp;BI=L._ppow_h([0,1,0,0,0,0],N,N);Af=L._ppow_h(BI,N,N);Ah=L._ppow_h(Af,N,N);BK=L._ppow_h(Ah,N**3,N);r=[-((V+1)*B+(2 if A==0 else 0))%N for(A,B)in d(v)];A9=r;AA=[1,0,0,0,0,0]
	for AB in C(6):AA=L._pmul_h(AA,A9,N);A9=L._ppow_h(A9,N,N)
	x=L._pmul_h(r,r,N);BL=L._pmul_h(x,r,N);BM=L._pmul_h(x,x,N);BN,BO,BP,BQ,BR=[L.F_REC_COEFFS[A]for A in(8,6,4,2,0)];AC=[A%N for A in BN]
	for(BS,BT)in((BO,r),(BP,x),(BQ,BL),(BR,BM)):BU=L._pmul_h([A%N for A in BS],BT,N);AC=[(A+B)%N for(A,B)in X(AC,BU)]
	Ai=q(N)and q(Aa)and N==36*V**4+36*V**3+24*V**2+6*V+1 and Aa==36*V**4+36*V**3+18*V**2+6*V+1 and BK==[0,1,0,0,0,0]and Af!=[0,1,0,0,0,0]and Ah!=[0,1,0,0,0,0]and U(AA[0],(N-1)//2,N)==N-1 and AC==[0]*6;Aj=[F(A,3)for A in L.SIGMA_NUM];AD=[[F(1)]+[F(0)]*5,Aj]
	for AB in C(4):AD.append(L._pmul_h_q(AD[-1],Aj))
	Ak=M(M(P(3*AD[B][A])for B in C(6))for A in C(6));T=L._mh_int;Al=S.sumprod
	def Am(p):B=M(Al(A,p)for A in Ak);E=M(Al(A,B)for A in Ak);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BV(pa,pb):A=M(A//3 for A in T(pa,pa));D=M(A//3 for A in T(pb,pb));E=T(v,A);return A,D,Am(M((V+1)*E[B]+2*A[B]+D[B]for B in C(6)))//729
	def BW(pa2,pb2):D=pb2;E=pa2;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));N=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(v,N);return Am(M(L[A]+O[A]for A in C(6)))//729
	def AE(xs):
		A=xs
		while D(A)>1:A=[A[B]*A[B+1]if B+1<D(A)else A[B]for B in C(0,D(A),2)]
		return A[0]if A else 1
	AF=L._primes_upto(Ac);BX=AE([A for A in AF if A<=j]);BY,BZ=AE([A for A in AF if j<A<=8192]),AE([A for A in AF if 8192<A<=Ac])
	def An(n):return L._brent(n)
	def Ao(n):
		A=S.gcd(n,BX)
		while A>1:n//=A;A=S.gcd(n,A)
		if n==1:return O
		F=0
		for H in(BY,BZ):
			A=H
			while n>1:
				A=S.gcd(n,A)
				if A==1:break
				n//=A;B=[A]
				while B:
					E=B.pop()
					if E<1<<20 or q(E):
						F+=1
						if F>BG:return J
					else:D=An(E);B.append(D);B.append(E//D)
		if n==1:return O
		if n<Ae:return n<=w
		if n>w*w or q(n):return J
		B=[n];G=0
		while B:
			C=B.pop()
			if C==1:continue
			if C<Ae or q(C):
				if C>w:return J
				G+=1
				if G>BH:return J
				continue
			D=An(C)
			if D==C:return J
			B.append(D);B.append(C//D)
		return O
	Ba=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def y(side,q,s,rho,first=J):
		b=first;c=[A8([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=U(c[0],-1,q);N=[[0]*12 for A in C(12)];N[0][0]=q
		for K in C(1,6):N[K][K]=1;N[K][0]=-c[K]*g%q
		for K in C(6):N[6+K][6+K]=1;N[6+K][0]=rho*c[K]*g%q
		bareiss_lll_12d(N,BC,1,1,J);Y=[([G(A[B]*AW[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AW[B][D]for B in C(6))for D in C(6)])for A in N];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];d=0;h=set();e=H
		for I in Ba:
			if D(I)==1:O=I[0][0];Z=M(S[O]);a=M(T[O])
			elif D(I)==2:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);A,B,E,F=S[O],S[X],T[O],T[X];Z=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];a=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5]
			else:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);i=I[2][0]+(0 if I[2][1]==1 else 12);A,B,V,E,F,W=S[O],S[X],S[i],T[O],T[X],T[i];Z=A[0]+B[0]+V[0],A[1]+B[1]+V[1],A[2]+B[2]+V[2],A[3]+B[3]+V[3],A[4]+B[4]+V[4],A[5]+B[5]+V[5];a=E[0]+F[0]+W[0],E[1]+F[1]+W[1],E[2]+F[2]+W[2],E[3]+F[3]+W[3],E[4]+F[4]+W[4],E[5]+F[5]+W[5]
			if not any(Z)or not any(a):continue
			k,l,P=BV(Z,a)
			if side==0:
				if P%q!=0:continue
				P//=q
			if P<=0 or not Ao(P):continue
			Q=BW(k,l)
			if side==1:
				if Q%q!=0:continue
				Q//=q
			if Q<=0 or(Q,P)in h or not Ao(Q):continue
			R=[0]*12
			for(m,n)in I:
				j=N[m]
				for f in C(12):R[f]+=j[f]if n==1 else-j[f]
			if not L.is_ideal_primitive_oh(R[:6],R[6:]):continue
			if b==1:return R[:6],R[6:],Q,P
			if e is H:e=R[:6],R[6:],Q,P
			h.add((Q,P));d+=1
		return H if b==1 else(d,e)if b==2 else d
	def Ap(cside,cq,av,bv):
		I=cside;A=cq;C=L._ppowmod([0,1],A,L.H_COEFFS,A)
		if D(C)<2:C+=[0]*(2-D(C))
		C[1]=(C[1]-1)%A
		for E in L._roots_mod(L._pgcd(C,L.H_COEFFS,A),A):
			K,J=A8(av,E,A),A8(bv,E,A)
			if J==0:continue
			B=K*U(J,-1,A)%A
			if B==0:continue
			F=BD(v,E,A)
			if I==0 and(((V+1)*F+2)*B*B+1)%A==0:return 0,A,E,B
			if I==1:
				G=B*B%A;H=G*G%A;M=H*G%A;N=H*H%A
				if(N+(8+5*F)*M+(30+6*F)*H+(-4-7*F)*G+(-5-2*F))%A==0:return 1,A,E,B
	g=O
	for(Bb,Aq,Bc,Bd,Be)in p['live_ctrl']:
		if Aq<=j or y(Bb,Aq,Bc,Bd,J)!=Be:g=J
	for(Ar,At,AG,Bf,Au,AI,Bg)in p['live_d2']:
		s=y(*Ar,first=1)
		if s is H or not j<AI<AG<Ar[1]or(s[2]if At==1 else s[3])%AG!=0:g=J;continue
		Av=Ap(At,AG,s[0],s[1])
		if Av is H:g=J;continue
		Bh,t=y(*Av,first=2)
		if Bh!=Bf or t is H or(t[2]if Au==1 else t[3])%AI!=0:g=J;continue
		Aw=Ap(Au,AI,t[0],t[1])
		if Aw is H or y(*Aw,first=0)!=Bg:g=J
	Z=[[P(A)for A in A.split()]for A in p['compact_100'].split(';')];Ax=W(A[1]>j for A in Z)
	def k(rs):A=[A[3]for A in rs];F=D(A);C=G(A)/F;H=G((A-C)**2 for A in A)/(F-1);J=E(B,(H-C)/E(C*C,1e-12));return Q(n=F,min=K(A),max=E(A),mean=I(C,2),fano_v_over_m=I(H/C,3),k_hat=I(J,4),n_zero=G(1 for A in A if A==0))
	AJ,AK,AL=k([A for A in Z if A[0]==1 and A[2]==0]),k([A for A in Z if A[0]==1 and A[2]==1]),k([A for A in Z if A[0]==1]);AM,AN,AO=k([A for A in Z if A[0]==0 and A[2]==0]),k([A for A in Z if A[0]==0 and A[2]==1]),k([A for A in Z if A[0]==0]);AP=L.rho_tab_1024();Ay=D(AP);Bi=A7[A1][AH];Az={P(A):B for(A,B)in A7[A1][As].items()};Bj=log2(Az[4]);AQ={}
	def l(m,nA,nB,kA,kB,al,lb=59.):
		D=lb
		if nB<=D:
			L=(m+al)/D
			if L<=A:return A
			M=ceil(L*1024.);return AP[M]if M<Ay else B
		H=nA,nB,kA,kB,D
		if H not in AQ:
			E=(nB-D)/24.;N=P(I(24.*(nA-D)/(nB-D)));S=[log1p(E/(D+A*E))if A<N else B for A in C(24)];T=[log1p(E/(D+A*E))if A>=N else B for A in C(24)];G=[[A]]
			for F in C(1,kA+1):G.append([A/F for A in _conv(G[-1],S)])
			AQ[H]=E,[(A+B,[(B,A)for(B,A)in d(G[A]if B==0 else _conv(G[A],T))if A])for A in C(kA+1)for B in C(kB+1)]
		E,U=AQ[H];O=B;Q=1024./D;V=E*Q
		for(F,W)in U:
			X=(m-F*D-F*E)/E if E>0 else 1e9;Y=(m-F*D+al)*Q
			for(R,Z)in W:
				if R<=X:J=ceil(Y-R*V);O+=Z*(A if J<=0 else AP[J]if J<Ay else B)
		return K(A,O)
	c=[];i=[]
	for(A_,Bk,AB,AB)in AX[Ad]:
		B0=L.b62d(Bk);AR=log2(B0);z=_SQ_NORMS_CACHE.get((A_,B0));A0=next((A for A in Bi if A[2]==A_ and A[0]<=AR<=A[1]),H)
		if A0 is H or not z:continue
		B1,Bl,A2,f,Bm,m,n,Bn=A0[:8];b=float(A0[9])if MULTI_LB_ON and D(A0)>9 else 59.;o=b+Bm*(f-b)/96. if f>b else b;B2=log2(Az[Bn]);B3=(B2-Bj)/12.;B4=(Bl+B2)/12.;B5=G(A*l(48*B4+B-(B1 if A2==Y else 0),o,f,m,n,AZ,b)*l(12*B4+LOG2U6+C-(B1 if A2==R else 0),o,f,m,n,ALPHA_G,b)for(A,B,C)in QBINS);B6=B7=B
		for(Bo,Bp)in z:B8=Bo+48.*B3-(AR if A2==Y else B);B9=Bp+12.*B3-(AR if A2==R else B);B6+=l(B8,o,f,m,n,AZ,b)*l(B9,o,f,m,n,ALPHA_G,b);B7+=l(B8,o,f,m,n,L.ALPHA_F_RAW,b)*l(B9,o,f,m,n,L.ALPHA_G_RAW,b)
		c.append(B6/(D(z)*B5));i.append(B7/(D(z)*B5))
	AS=G(c)/D(c);Bq=G((A-AS)**2 for A in c)/E(1,D(c)-1);Bu=Bq/(AS*AS);AT=G(i)/D(i);Br=G((A-AT)**2 for A in i)/E(1,D(i)-1);Bv=Br/(AT*AT);A3=a(c);BA=a(i);Bs=G(A/(A+.5*(AL[h]if B[0]==1 else AO[h]))for B in Z);Bt=Ai and g and Ax and D(Z)==100 and AL[AU]==0 and AO[AU]==0 and E(AJ[u],AK[u],AM[u],AN[u])<=1.5 and D(c)==24 and K(c)>=1.5 and K(i)>=1.5;A4=p.get('surv_100',[]);A5=[A4[A]for(A,B)in d(Z)if B[2]==0]if A4 else[];A6=[A4[A]for(A,B)in d(Z)if B[2]==1]if A4 else[];return Q(ok=Bt,tower_u5_p27631_r27481_deg8_frec_verified=Ai,monic_m1_deg8_h5w_surv_ctrl_mean=I(G(A5)/E(1,D(A5)),2),monic_m1_deg8_h5w_surv_d1_mean=I(G(A6)/E(1,D(A6)),2),monic_m1_deg8_h5w_surv_d1_over_ctrl=I(G(A6)/E(1,D(A6))/E(1e-09,G(A5)/E(1,D(A5))),4),all_100_above_fb_1024=Ax,live_6_deg8_ideals_and_2hop_d2_exact=g,nb_r=AY,nb_alpha=BJ,b_fb=j,deg8_f_ctrl=AJ,deg8_f_d1_k1=AK,deg8_f_all=AL,deg2_g_ctrl=AM,deg2_g_d1_k1=AN,deg2_g_all=AO,deg8_exp_p0_sum=I(Bs,2),deg8_direct_oe_p0=B,f_d1_over_ctrl=I(AK[h]/AJ[h],4),g_d1_over_ctrl=I(AN[h]/AM[h],4),prod_24_lattices_n=D(c),prod_mu_cons_over_mod_min=I(A3[0],2),prod_mu_cons_over_mod_p10=I(A3[2],2),prod_mu_cons_over_mod_p25=I(A3[6],2),prod_mu_cons_over_mod_med=I(A3[12],2),prod_mu_true_over_mod_min=I(BA[0],1),prod_mu_true_over_mod_med=I(BA[12],1))
def verify_v40_descent(M,segs):return L.verify_v43_descent(__import__(__name__),M,segs)
def descbk_swap(s):global SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS;B=Q(SIEVE_HIT=SIEVE_HIT,SCAN=SCAN,ZERO=ZERO,PAIR_SETUP=PAIR_SETUP,IDEAL=IDEAL,FIX_LLL=FIX_LLL,OMEGA_BITS=OMEGA_BITS);A=s if isinstance(s,Q)else{A:(DESCBK_TYPED if A in s else DESCBK_NEW)[A]for A in DESCBK_TYPED};SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,IDEAL,FIX_LLL,OMEGA_BITS=A[Ak],A['SCAN'],A['ZERO'],A[Aj],A['IDEAL'],A[Ai],A[Ah];return B
def verify_descbk_constants(M,path,bare):return Aw.verify_descbk_constants(__import__(__name__),M,path,bare)
def verify_cells_theta(desc_data,rmax=117):import exact_levels as A;return A.verify_cells_theta(desc_data,rmax)
def verify_boot_gate_knapsack(desc,desc_data):
	import fd_bounds as _FB
	def _gf(LB,Aj):
		if BOOT_2GATE_ON and BOOT_SG_ON and BOOT_SG_GATES:return M((LB+a_*Aj,b_)for a_,b_ in BOOT_SG_GATES)
		r=BOOT_2GATE_ON and BOOT_3GATE_ON and BOOT_KM1>desc_data['ea'][0]and BOOT_KM1<BOOT_KM and BOOT_TAU15>BOOT_TAU2
		return(((LB+BOOT_KM1*Aj,BOOT_TAU15),(LB+BOOT_KM*Aj,BOOT_TAU2))if r else(((LB+BOOT_KM*Aj,BOOT_TAU2),)if BOOT_2GATE_ON else()))
	return _FB.verify_boot_gate_knapsack_sg(desc,desc_data,_gf)
