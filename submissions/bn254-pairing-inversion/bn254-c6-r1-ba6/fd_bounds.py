_G='//@end';_F='kernels_v32.s';_E='.L';_D=False;_C='B';_B=.0;_A=True;A4=tuple;k=1.;j=list;W=all;V=dict;U=enumerate;J=pow;O=_B;T='r2_0_max_log2';R=int;A2='eps';M='WR';K='D1';N=len;L=min;D=None;G=round;F=float;E=sum;H=max;A=range;import math as B,random,sys,time;from fractions import Fraction as Fr;import stor_bound as A5;o=1<<32;q=1<<38;I=(1<<64)-1;C=Fr(753729000)*Fr(71,100)**11;A6=R(2.**46.33)+2;A7=Fr(24,25)-Fr(1,4);t=C/A6;AG=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
def sqrt_up(q,p=60):q=Fr(q);A=q.numerator<<2*p;C=-(-A//q.denominator);return Fr(B.isqrt(C)+1,1<<p)
def sqrt_dn(q,p=60):q=Fr(q);return Fr(B.isqrt((q.numerator<<2*p)//q.denominator),1<<p)
def c():
	D=0;E=0;F=1;M=0
	for B in A(0,63,2):
		G,N=H(1,1<<H(0,62-B)),L(1<<40,1<<64-B)
		if B==62:G=1
		if G>=N:continue
		for C in A(512,2048):
			S=-(-(C<<53)>>B)if B<=53 else-(-(C<<53)//(1<<B));T=-(-(C+1<<53)//(1<<B))-1;I,J=H(S,G),L(T,N-1)
			if I>J:continue
			for O in(I,J):
				P=64-O.bit_length()&~1
				if P!=B or O<<P>>53!=C:D+=1
			M+=1;Q=AG[C]>>(B>>1);K=Q*Q;R=I<<52
			if K<=J<<52:D+=1
			if K*F>E*R:E,F=K,R
	return D,Fr(E,F),M
def d(LAM,kappa=A7,beta_lo=t,grid=400):
	Y=kappa;Z=grid;J=beta_lo;M=sqrt_up(LAM);F=[D]*12
	for G in A(0,11):
		a={A:sqrt_up(Fr(1)/Y**(A-G))for A in A(G+1,12)};O={}
		for H in A(11,G,-1):O[H]=a[H]+Fr(3,2)+E((O[A]+1)/2 for A in A(H+1,12))
		U={}
		for H in A(11,G,-1):e=E(O[A]for A in A(H+1,12))+1;U[H]=E(U[A]for A in A(H+1,12))/2+e/o+M*(a[H]+Fr(1,64)+Fr(1,1<<20))
		f=E(O.values())+1;g=E(U.values());F[G]=(f+g)/o
	F[11]=Fr(1,o);W={}
	for G in A(2,12):X=1+(1<<19)*F[G];W[G]=((1<<20)*X*(1+Fr(1,1<<37))+2*X*X+2)/q
	b=E(W.values());C=M*sqrt_up(1+Fr(1,4096)+Fr(1,1<<38))+F[1]
	def P(b):A=sqrt_up(Fr(1)/b);B=Fr(1)/b;D=(2*C*A+1)**2+937*(2*C*A)+1+(1+Fr(1,1<<26))*C*C*B+2*C*A+4+(1<<20)*C;return D/q+F[1]*(6*C+2+F[1])
	def c(Fv,b0):A=(1+Fv)*(1+Fr(1,q))+b0/4096;return b+(M*sqrt_up(A)+F[0])**2-1
	I=[];i=sqrt_dn(sqrt_dn(sqrt_dn(Fr(1)/J)));h=Fr(1)+Fr(1,Z//8 if Z>=16 else 2);Q=J
	while Q<1:I.append(Q);Q=Q*h
	I.append(Fr(1));K=D
	for R in A(N(I)-1):
		d=c(P(I[R]),L(Fr(1),I[R+1]/Y))
		if K is D or d>K[0]:K=d,I[R],I[R+1]
	S={};S['R1K1_max_log2']=B.log2((1<<39)*(2*C+1)*o*F[1]+(1<<33));S[T]=B.log2((1+P(J))*(Fr(4096)/J+Fr(1,1<<26))+1);S['dr1_max_log2']=B.log2(q*(2*C+2)+q);return V(sL=M,z=F,e=W,D1=b,W=C,Fb=P,eps_at=c,eps=K[0],eps_where=K[1:],F_lo=P(J),npts=N(I),WR=S)
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];P=Fr(71,100);y=1693
def AH(M):
	M=[[Fr(A)for A in A]for A in M];D=Fr(1)
	for B in A(N(M)):
		D*=M[B][B]
		for C in A(B+1,N(M)):E=M[C][B]/M[B][B];M[C]=[A-E*B for(A,B)in zip(M[C],M[B])]
	return D
def e():
	I=Fr(1<<127)*Fr(1764)**6*Fr(1000)**6*AH(G6)**2;J=Fr(1764)*Fr(38500,100)**2*196608-1;E=Fr(753729000);F=[]
	for C in A(12):
		D=Fr(1)
		for K in A(C):D*=P**K*E
		for G in A(C,12):D*=H(P**G*E,P**(G-C)*J)
		F.append(B.log2(D/I))
	return F
def AC(B_st,G0,R2,pad,gb=1024):
	B=gb;D=[1]+[0]*B
	for M in A(G0,12):
		N=P**(M-B_st);I=[];J=0
		while _A:
			K=H(Fr(0),Fr(J,2)-pad);L=K*K*N/R2
			if L>1:break
			I.append(R(L*B));J+=1
		F=[0]*(B+1)
		for G in I:
			if G==0:
				for C in A(B+1):F[C]+=D[C]
			else:
				for C in A(B+1-G):F[C+G]+=D[C]
		D=F
	return E(D)
def AI(UB,eta_max,lem):B=1+UB[K]+Fr(12,1<<38);C=UB['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=eta_max+Fr(1,1<<31);return E(AC(A,A+1,C,D,2048)for A in A(12)if lem[A]<=0)
def f(UB,eta_max,lem):B=1+UB[K]+Fr(12,1<<38);C=UB['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=eta_max+Fr(1,1<<31);return E(AC(B,E+1,C,D,1024)for B in A(12)if lem[B]<=0 for E in A(B+1,12))
AD=99;X=R(2.**24.95)
def AJ():
	D=(Fr(1)+Fr(1,1<<26))**2;E=0
	for F in(0,1,2,3,7,15,63,1024,(1<<20)-1,(1<<36)-1,(1<<37)-1):
		C=F+1;A=B.isqrt(C<<52)+1
		if A*A<=C<<52 or Fr(A*A,C<<52)>D:E+=1
	return E,D
def g(eps_or):
	D=sqrt_up(1+eps_or);F=[sqrt_up(Fr(1)/A7**A)for A in A(12)];B=[Fr(0)]*12
	for C in A(11,-1,-1):B[C]=D+Fr(1,2)+E(Fr(1,2)*B[A]*F[A-C]for A in A(C+1,12))
	G=Fr(1)/sqrt_dn(t);return[B[A]*G for A in A(12)]
def h(eps_or):
	G=eps_or;D=6;B=[[Fr(G6[B][A])for A in A(D)]+[Fr(R(B==A))for A in A(D)]for B in A(D)]
	for C in A(D):
		L=next(A for A in A(C,D)if B[A][C]!=0);B[C],B[L]=B[L],B[C];T=B[C][C];B[C]=[A/T for A in B[C]]
		for F in A(D):
			if F!=C and B[F][C]:U=B[F][C];B[F]=[B[F][A]-U*B[C][A]for A in A(2*D)]
	M=H(B[A][D+A]for A in A(D));V=sqrt_up((1+G)*Fr(A6,1000)*M);W=sqrt_up(1+G);N=[sqrt_up(Fr(1)/A7**A)for A in A(12)];I=[Fr(0)]*12
	for J in A(11,-1,-1):I[J]=W+Fr(1,2)+E(Fr(1,2)*I[A]*N[A-J]for A in A(J+1,12))
	K=Fr(1)+G
	for O in A(1,12):
		P=Fr(0)
		for X in A(O):Q=E(Fr(1,2)*I[A]*N[A-X]for A in A(O,12));P+=Q*Q
		S=1+G+P
		if S>K:K=S
	Y=(sqrt_up(K)+sqrt_up(Fr(5,4)))*sqrt_up(Fr(A6,1000)*M);return V,Y
def AK():return 1693
def i():
	C=D;L=sqrt_up(Fr(1)/t)+Fr(3,2);F={}
	for H in A(11,1,-1):F[H]=L+E((F[A]+1)/2 for A in A(H+1,12))
	I=(E(F.values())+1)/o
	for B in A(1,65):
		for J in(Fr(4),Fr(1<<38)):
			for G in(Fr(0),I):
				K=J*G*(B-1)-2*B*G+1+Fr((3*B+1)*(B-1),4)
				if C is D or K<C[0]:C=K,J,G,B
	return C+(I,)
A3=0
def main():
	global A3
	if A3:return A3
	Y=time.time();R,Z,a=c();S,U=AJ();C=d(U);J=i();N=B.log2((1+C[K])*(Fr(4096)/t+Fr(1,1<<26))+1);C[M]['r2_k1_max_log2']=N;O=g(H(C[A2],A5.EPS_OR_MAX));b=H(B.log2(A)for A in O);D=V(lut7_buckets=a,lut7_outward_errs=R,lut7_lambda=F(Z),lut_direct_q12_errs=S,lut_direct_q12_lambda=F(U),lut_direct_q12_in_bounds_ok=C[M][T]<37. and N<37.,uncond_xmax_max_log2=G(b,3),uncond_xmax_lt_2p22=H(O)<1<<22,beta_lo_log2=B.log2(t),z_max_log2=B.log2(H(C['z'][:11])),delta1_levels_11_to_2=F(C[K]),F_beta_lo=F(C['F_lo']),eps_or_bound=F(C[A2]),word_widths=C[M],pad1_min_slack=F(J[0]));E=e();I=AI(C,J[4],E);P=f(C,J[4],E);W=AK();j,Q=h(H(C[A2],A5.EPS_OR_MAX));D.update(lemma_e_log2_margin_k0_k3=[G(A,3)for A in E[:4]],exact_levels_possible=[A for A in A(12)if E[A]<=0],exact_nodes_per_orbit_max=I,exact_nodes_log2=G(B.log2(I),3),exact_node_ops=W,exact_node_price_charged=y,exact_per_orbit_ir_log2=G(B.log2(I*y),3),fp_nodes_above_exact_max=P,exact_level_work_ir=I*y+P*AD,exact_level_allowance_ir=X,swar21_leaf_coord_ub=G(F(j),2),swar21_max_coord_ub=G(F(Q),2),swar21_zero_overflow_ok=Q<1<<20);D['ok']=R==0 and S==0 and C[M][T]<37. and N<37. and H(O)<1<<22 and C[A2]<=A5.EPS_OR_MAX and J[0]>0 and L(E[:3])>0 and W<=y and I*y+P*AD+450<=X and Q<1<<20;D['seconds']=G(time.time()-Y,3);A3=D;return D
from pathlib import Path;A8=116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1;A9=87*(1<<56)+1,58*(1<<56)+1,27*(1<<56)+1;AA=173221,733621,890041,1193404,1935612,2780144;AF=A4(A+1 for A in AA)
def verify_g6_sylvester_eigs(Y):
	def B(z):
		C=[[Fr(Y[B][A])-(Fr(z)if B==A else 0)for A in A(6)]for B in A(6)];E=0
		for B in A(6):
			D=C[B][B]
			if D==0:return-1
			if D<0:E+=1
			for F in A(B+1,6):
				H=C[F][B]/D
				for G in A(B,6):C[F][G]-=H*C[B][G]
		return E
	return W(0<=B(AA[A])<=A and B(AF[A])>=A+1 for A in A(6)),j(AA),j(AF)
AB={};BOT_R_F=A4(ord(A)for A in':::<<<<<<<<<>>>>>>>>>@@@@@@@@@BBBBBBBBBDDDDDDD');BOT_R_G=A4(ord(A)for A in'::<<<<<<<<<>>>>>>>>>@@@@@@@BBBBBBBBBBDDDDDDDFF')
def boot_gate_knapsack_sg(rows,vals,LB,x_ea,nA,nB,kA,tau1,gates=(),sc=2):
	r=vals;i=sc;b=nA;S=rows;C=kA;A0=A4((F(A),F(B))for(A,B)in gates);A1=A4(S),A4(r),LB,x_ea,b,nB,C,tau1,A0,i
	if A1 in AB:AX,AF=AB[A1];return AX,V(A=j(AF['A']),B=AF[_C])
	A2=N(S);c=[x_ea]+[A for(A,B)in A0];G=[B.floor(i*tau1)]+[B.floor(i*A)for(C,A)in A0];d=N(c);assert A2 and S[0][0]==LB and LB<=c[0]<=b<=nB and W(c[A]<=c[A+1]and G[A]>=G[A+1]for A in A(d-1))and c[-1]<=b and W(S[A][1]==S[A+1][0]for A in A(A2-1))and S[-1][1]>=nB and N(r)==A2 and W(A>=0 for A in r);AG=[F(A).as_integer_ratio()for A in r];AH=H(A.bit_length()-1 for(B,A)in AG);e=[A<<AH-B.bit_length()+1 for(A,B)in AG];s=[{}for A in A(d)]
	for(P,(X,AI))in U(S):
		if X<b:
			k=0 if X<x_ea else B.floor(i*X);t=0
			for Q in A(1,d):
				if X>=c[Q]:t=Q
			if k not in s[t]or e[P]>s[t][k][0]:s[t][k]=e[P],P
	f=[]
	for AY in s:
		AJ=[];AK=-1
		for(k,(A3,P))in sorted(AY.items()):
			if A3>AK:AK=A3;AJ.append((k,A3,P))
		f.append(AJ)
	def AZ(P0,it,cap):
		M=cap;E=[[A for A in P0[0]if A[0]<=M]]
		if not it:return E+[[A for A in P0[A]if A[0]<=M]for A in A(1,C+1)]
		V=it[-1][0];W=it[0][0];X=[(A,B)for(A,B,C)in it]
		for P in A(1,C+1):
			I,F=E[P-1],P0[P]
			if not I:E.append([A for A in F if A[0]<=M]);continue
			J=L(M,H(I[-1][0]+V,F[-1][0]if F else 0));K=L(I[0][0],F[0][0])if F else I[0][0]
			if K>J:E.append([]);continue
			G=[-1]*(J-K+1)
			for(D,B)in F:
				if D>J:break
				G[D-K]=B
			for(D,B)in I:
				if D>J:break
				N=D-K
				if B>G[N]:G[N]=B
				Q=J-D
				if Q<W:continue
				for(O,R)in X:
					if O>Q:break
					if B+R>G[N+O]:G[N+O]=B+R
			S=[];T=-1;Y=S.append
			for(D,B)in U(G,K):
				if B>T:T=B;Y((D,B))
			E.append(S)
		return E
	def A5(P0,it,cap):
		N=cap;G=[[A for A in P0[0]if A[0]<=N]]
		if not it:return G+[[A for A in P0[A]if A[0]<=N]for A in A(1,C+1)]
		Z=it[-1][0];a=it[0][0]
		for S in A(1,C+1):
			M,I=G[S-1],P0[S]
			if not M:G.append([A for A in I if A[0]<=N]);continue
			J=L(N,H(M[-1][0]+Z,I[-1][0]if I else 0));F=L(M[0][0],I[0][0])if I else M[0][0]
			if F>J:G.append([]);continue
			K=[-1]*(J-F+1);O=[D]*(J-F+1)
			for(B,E,P)in I:
				if B>J:break
				K[B-F]=E;O[B-F]=P
			for(B,E,P)in M:
				if B>J:break
				Q=B-F
				if E>K[Q]:K[Q]=E;O[Q]=P
				T=J-B
				if T<a:continue
				for(V,b,c)in it:
					if V>T:break
					R=Q+V;W=E+b
					if W>K[R]:K[R]=W;O[R]=P,c
			X=[];Y=-1;d=X.append
			for(B,E)in U(K):
				if E>Y:Y=E;d((B+F,E,O[B]))
			G.append(X)
		return G
	A6=[[(0,0,D)]]+[[]for A in A(C)];Aa=[[(0,0)]]+[[]for A in A(C)];Ab=A5(A6,f[0],G[0]);u=[];AL=[]
	for v in Ab:
		T=[-1]*(G[0]+1);w=[D]*(G[0]+1);AM=-1;AN=D;l=0;Ac=N(v)
		for J in A(G[0]+1):
			if l<Ac and v[l][0]==J:AM=v[l][1];AN=v[l][2];l+=1
			T[J]=AM;w[J]=AN
		u.append(T);AL.append(w)
	x={0:(0,D)}
	for(P,(X,AI))in U(S):
		if AI>b and X<nB:
			K=B.floor(i*H(X,b))
			if K<=G[-1]and(K not in x or e[P]>x[K][0]):x[K]=e[P],P
	AO=[];AP=-1
	for(K,(Y,A7))in sorted(x.items()):
		if Y>AP:AP=Y;AO.append((K,(Y,A7)))
	def y(P,wb,vb):
		B=G[0]-wb
		if B<0:return-1
		D=-1
		for F in A(C+1):
			J=u[C-F]
			for(H,I)in P[F]:
				if H>B:break
				E=J[B-H]
				if E>=0 and I+vb+E>D:D=I+vb+E
		return D
	def A8(wb):
		B=Aa
		for C in A(d-1,0,-1):
			E=G[C]-wb
			if E<0:return D
			B=AZ(B,f[C],E)
		return B
	M=-1;Z=0;g=0;m=D;A9=D;AQ=-1;O=[(A,B,C)for(A,(B,C))in AO if A>0]
	if O:
		n,AA,Ad=O[-1];AQ=n;z=A6;AR=_A
		for Q in A(d-1,0,-1):
			if G[Q]<n:AR=_D;break
			z=A5(z,f[Q],G[Q]-n)
		if AR:
			A9=z;R=G[0]-n
			if R>=0:
				I=-1
				for h in A(C+1):
					T=u[C-h]
					for(J,o,_)in z[h]:
						if J>R:break
						if T[R-J]>=0 and o+AA+T[R-J]>I:I=o+AA+T[R-J]
				if I>M:M,Z,g,m=I,n,AA,Ad
		if N(O)>1 and(AC:=A8(O[0][0]))is not D:
			I=y(AC,O[0][0],O[0][1])
			if I>M:M,Z,g,m=I,O[0][0],O[0][1],O[0][2]
			for(K,Y,A7)in O[1:-1]:
				if y(AC,K,Y)<=M:continue
				if(a:=A8(K))is D:break
				AC=a;I=y(a,K,Y)
				if I>M:M,Z,g,m=I,K,Y,A7
	Ae=H((A[-1][1]for A in f if A),default=0)
	if C*Ae>M:
		AS=A8(0)
		if AS is not D:
			I=y(AS,0,0)
			if I>M:M,Z,g,m=I,0,0,D
	if Z==AQ and A9 is not D:a=A9
	else:
		a=A6
		for Q in A(d-1,0,-1):a=A5(a,f[Q],G[Q]-Z)
	R=G[0]-Z;p=-1;AT=AU=q=D
	for h in A(C+1):
		T=u[C-h];w=AL[C-h]
		for(J,o,Af)in a[h]:
			if J>R:break
			AD=T[R-J]
			if AD>=0 and o+g+AD>p:p=o+g+AD;AT=w[R-J];AU=Af;q=m
	assert p==M
	def AV(nd):
		A=[]
		while nd is not D:A.append(nd[1]);nd=nd[0]
		A.reverse();return A
	AE=AV(AT)+AV(AU);assert E(e[A]for A in AE)+(e[q]if q is not D else 0)==p;AW=Fr(p,1<<AH),V(A=AE,B=q);AB[A1]=AW;return AW[0],V(A=j(AE),B=q)
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau1,b_mid=D,tau2=D,b_mid1=D,tau15=D):
	F=tau15;E=b_mid1;B=tau2;A=b_mid;C=[]
	if E is not D and F is not D and A is not D and B is not D:C.append((E,F))
	if A is not D and B is not D:C.append((A,B))
	return boot_gate_knapsack_sg(rows,vals,LB,x_ea,nA,nB,kA,tau1,A4(C))
def Q(a,b,lm=D):
	J,K=N(a),N(b);F=0
	while F<J and not a[F]:F+=1
	if F==J:return[]
	H=J-1
	while not a[H]:H-=1
	C=0
	while C<K and not b[C]:C+=1
	if C==K:return[]
	E=K-1
	while not b[E]:E-=1
	I=H+E
	if lm is not D:
		if lm<=0:return[]
		if lm-1<I:I=lm-1
	if F+C>I:return[]
	Q=B.sumprod;R=b[C:E+1][::-1];U=E-C+1;P=[O]*(I+1)
	for G in A(F+C,I+1):
		L=F if F>G-E else G-E;M=H if H<G-C else G-C
		if L<=M:S=E-(G-L);T=E-(G-M);P[G]=Q(a[L:M+1],R[S:T+1])
	return P
def df_sg(b,n,iA,kA,ms,kx,t1,gates,conv=D):
	a=gates;E=kA;L=ms;G=(n-b)/L;S=[B.log1p(G/(b+A*G))for A in A(L)];j=[S[A]if A<kx else O for A in A(L)];l=[S[A]if A>=iA else O for A in A(L)];T=[[k]]
	for M in A(1,E+1):T.append([A/M for A in Q(T[-1],j)])
	c=[kx]+[A[0]for A in a]+[iA];P=[t1]+[A[1]for A in a];d=N(P);V=[]
	for I in A(d):
		m,o=c[I],c[I+1];p=P[I];q=[S[A]if m<=A<o else O for A in A(L)];W=[[k]]
		for M in A(1,E+1):W.append([A/M for A in Q(W[-1],q,H(0,B.floor((p+1e-09-M*b)/G-M)+1))])
		V.append(W)
	def X(d,ky,g):
		A=d.setdefault(ky,[])
		if N(A)<N(g):A.extend([O]*(N(g)-N(A)))
		for(B,C)in U(g):A[B]+=C
	R={};Y=V[-1];r=P[-1]
	for C in A(E+2):
		J=B.floor((r+1e-09-C*b)/G-C)
		if J<0:continue
		for(K,D)in((0,Y[C][:J+1]if C<=E else[]),(1,Q(Y[C-1],l,J+1)if C>=1 and Y[C-1]else[])):
			if D and any(D):X(R,(C,K),D)
	for I in A(d-2,-1,-1):
		e=V[I];s=P[I];f={}
		for Z in A(E+1):
			if not e[Z]:continue
			for((t,K),D)in R.items():
				F=Z+t;J=B.floor((s+1e-09-F*b)/G-F)
				if F<=E+K and J>=0 and(g:=Q(e[Z],D,J+1))and any(g):X(f,(F,K),g)
		R=f
	h={}
	for((F,K),D)in R.items():
		if any(D):
			for i in A(E-F+K+1):X(h,i+F,Q(T[i],D))
	return h,G
def df_3g(b,n,iA,kA,ms,kx,t1,k1,t5,k2,t2,_):return df_sg(b,n,iA,kA,ms,kx,t1,((k1,t5),(k2,t2)))
def df_2g(b,n,iA,kA,ms,kx,t1,km,t2,cv):return df_sg(b,n,iA,kA,ms,kx,t1,((km,t2),))if km>kx and t2>O else df_sg(b,n,iA,kA,ms,kx,t1,())
def joint_u2(base,CO,c,kx,km,AF,g,conv):
	D=base;E={0:k};J=[B.log1p(CO/(D+A*CO))*1.0001 if kx<=A<km else O for A in A(c)];C=[k]
	for F in A(1,R(AF//g)+2):
		C=[A/F for A in conv(C,J)];H=R((AF-F*D)/CO)+1
		if H<=0:break
		C=C[:L(N(C),H+1)]
		for(K,I)in U(C):
			if I>1e-18:
				G=R(B.floor(F*D+K*CO))&~7
				if G<=AF:E[G]=E.get(G,O)+I
	return j(E.items())
_AP_C={};_AL_C={};_A1_C={}
def AP(txt):
	F=txt
	if(G:=_AP_C.get(F))is not D:return G
	B={};C=D;H=[];E=0;I=[]
	for J in F.splitlines():
		A=J.split('//',1)[0].strip()if not J.strip().startswith('//@')else J.strip()
		if not A:continue
		if A.startswith('.macro '):K=A.split(None,2);C=K[1];B[C]=[A.strip()for A in K[2].split(',')]if N(K)>2 else[],[];continue
		if A=='.endm':C=D;continue
		if C is not D:B[C][1].append(A);continue
		if A.startswith('.rept '):E=R(A.split()[1]);I=[];continue
		if A=='.endr':H.extend(I*E);E=0;continue
		(I if E else H).append(A)
	def L(ls):
		if not B:return ls
		D=[];H=D.append;I=D.extend
		for A in ls:
			C=A.find(' ');F=A[:C]if C>=0 else A
			if F in B:
				J,K=B[F];M=[A.strip()for A in A[C+1:].split(',')]if C>=0 else[];G=[]
				for E in K:
					for(N,O)in zip(J,M):E=E.replace('\\'+N,O)
					G.append(E)
				I(L(G))
			else:H(A)
		return D
	G=_AP_C[F]=L(H);return G
def AL(pt):
	E=Path(pt);F=E.stat();G=str(E),F.st_mtime_ns,F.st_size
	if(H:=_AL_C.get(G))is not D:return H
	C,B={},D
	for A in AP(E.read_text('ascii')):
		if A.startswith('//@seg '):B=A.split()[1];C.setdefault(B,[]);continue
		if A.startswith(_G):B=D;continue
		if B is D or A.startswith('.')and not A.startswith(_E):continue
		C[B].append(A)
	_AL_C[G]=C;return C
def A1(ins,rg,mm):
	o='ld64b';Z='lsl';j='subs';k='wzr';a='],';l='adcs';m='xzr';e=' ';J=mm;n=A4(ins);f=_A1_C.get(n)
	if f is D:
		W=[];L={}
		for A in ins:
			if A.endswith(':'):L[A[:-1]]=N(W)
			else:W.append(A)
		b=[[A for A in A.replace('[',e).replace(']',e).replace(',',e).split()if A]for A in W];f=_A1_C[n]=W,L,b
	else:W,L,b=f
	X=[0]*32
	for(p,q)in rg.items():X[p]=q&I
	c=lambda t:31 if t=='sp'else R(t[1:]);B=lambda t:0 if t in(m,k)else R(t[1:],0)&I if t[0]=='#'else X[c(t)]&(4294967295 if t[0]=='w'else I)
	def E(t,v):
		if t not in(m,k):X[c(t)]=v&(4294967295 if t[0]=='w'else I)
	M=P=S=T=0;K=g=0;r=N(b)
	while K<r:
		A=b[K];Y=W[K];K+=1;g+=1;C=A[0]
		if g>500000:raise RuntimeError('loop')
		if C=='ret':break
		elif C=='mov':E(A[1],B(A[2]))
		elif C=='mvn':E(A[1],~B(A[2]))
		elif C=='adr':E(A[1],4*L[A[2]])
		elif C=='br':F=B(A[1]);assert F%4==0;K=F//4
		elif C=='ldr':
			F=B(A[2])
			if a in Y:E(A[1],J.get(F,0));E(A[2],F+B(A[3]))
			elif N(A)==6 and A[4]==Z:E(A[1],J.get(F+(B(A[3])<<B(A[5])),0))
			else:E(A[1],J.get(F+(B(A[3])if N(A)==4 else 0),0))
		elif C=='ldp':
			F=B(A[3])
			if N(A)==5 and a in Y:E(A[1],J.get(F,0));E(A[2],J.get(F+8,0));E(A[3],F+B(A[4]))
			else:F+=B(A[4])if N(A)==5 else 0;E(A[1],J.get(F,0));E(A[2],J.get(F+8,0))
		elif C=='stp':
			F=B(A[3]);V=B(A[4])if N(A)==5 else 0
			if'!'in Y:F+=V;J[F]=B(A[1]);J[F+8]=B(A[2]);E(A[3],F)
			elif a in Y:J[F]=B(A[1]);J[F+8]=B(A[2]);E(A[3],F+V)
			else:J[F+V]=B(A[1]);J[F+V+8]=B(A[2])
		elif C=='str':
			F=B(A[2]);V=B(A[3])if N(A)==4 else 0
			if a in Y:J[F]=B(A[1]);E(A[2],F+V)
			elif N(A)==6 and A[4]==Z:J[F+(B(A[3])<<B(A[5]))]=B(A[1])
			else:J[F+V]=B(A[1])
		elif C=='strb':
			F=B(A[2]);J[F]=B(A[1])&255
			if a in Y:E(A[2],F+B(A[3]))
		elif C in(o,'st64b'):
			F=B(A[2]);U=c(A[1]);s=c(A[2]);assert F&63==0 and U%2==0 and 0<=U<=22 and s not in range(U,U+8)and 18 not in range(U,U+8)
			for d in range(8):
				if C==o:X[U+d]=J.get(F+8*d,0)&I
				else:J[F+8*d]=X[U+d]&I
		elif C=='add':
			G=B(A[3])
			if N(A)==6:G=G<<B(A[5])&I if A[4]==Z else G>>B(A[5])
			E(A[1],B(A[2])+G)
		elif C=='sub':
			G=B(A[3])
			if N(A)==6:G=G<<B(A[5])&I if A[4]==Z else G>>B(A[5])
			E(A[1],B(A[2])-G)
		elif C in('adds',l):H,G=B(A[2]),B(A[3]);O=H+G+(C==l and M);E(A[1],O);M=O>=1<<64;P=O&I==0;S=O>>63&1;T=((H^O)&(G^O))>>63&1
		elif C=='adc':E(A[1],B(A[2])+B(A[3])+M)
		elif C in(j,'sbcs'):H,G=B(A[2]),B(A[3]);O=H-G-(0 if C==j else 1-M);E(A[1],O);M=O>=0;P=O&I==0;S=O>>63&1;T=((H^G)&(H^O))>>63&1
		elif C=='sbc':E(A[1],B(A[2])-B(A[3])-(1-M))
		elif C=='cmp':H,G=B(A[1]),B(A[2]);O=H-G;M=H>=G;P=O&I==0;S=O>>63&1;T=((H^G)&(H^O))>>63&1
		elif C=='csel':Q=A[4];h=M if Q in('hs','cs')else not M if Q in('lo','cc')else P if Q=='eq'else not P if Q=='ne'else M and not P if Q=='hi'else S==T if Q=='ge'else S!=T;E(A[1],B(A[2])if h else B(A[3]))
		elif C=='cinc':Q=A[3];h=M if Q in('hs','cs')else not M if Q in('lo','cc')else P if Q=='eq'else not P;E(A[1],B(A[2])+(1 if h else 0))
		elif C=='mul':E(A[1],B(A[2])*B(A[3]))
		elif C=='umulh':E(A[1],B(A[2])*B(A[3])>>64)
		elif C=='smulh':H=B(A[2]);G=B(A[3]);E(A[1],(H-(1<<64)if H>=1<<63 else H)*(G-(1<<64)if G>=1<<63 else G)>>64)
		elif C=='udiv':G=B(A[3]);E(A[1],0 if G==0 else B(A[2])//G)
		elif C=='msub':E(A[1],B(A[4])-B(A[2])*B(A[3]))
		elif C=='madd':E(A[1],B(A[2])*B(A[3])+B(A[4]))
		elif C==Z:E(A[1],B(A[2])<<(B(A[3])&63))
		elif C=='lsr':E(A[1],B(A[2])>>(B(A[3])&63))
		elif C=='extr':i=B(A[4])&63;E(A[1],B(A[3])>>i|(B(A[2])<<64-i if i else 0))
		elif C=='asr':H=B(A[2]);H=H-(1<<64)if H>=1<<63 else H;E(A[1],H>>(B(A[3])&63))
		elif C=='and':E(A[1],B(A[2])&B(A[3]))
		elif C=='orr':
			G=B(A[3])
			if N(A)==6:G=G<<B(A[5])&I if A[4]==Z else G>>B(A[5])
			E(A[1],B(A[2])|G)
		elif C=='eor':E(A[1],B(A[2])^B(A[3]))
		elif C=='clz':H=B(A[2]);E(A[1],64 if H==0 else 64-H.bit_length())
		elif C=='b':K=L[A[1]]
		elif C=='cbz':
			if B(A[1])==0:K=L[A[2]]
		elif C=='cbnz':
			if B(A[1])!=0:K=L[A[2]]
		elif C=='tbz':
			if B(A[1])>>B(A[2])&1==0:K=L[A[3]]
		elif C=='tbnz':
			if B(A[1])>>B(A[2])&1:K=L[A[3]]
		elif C in('b.lo','b.cc'):
			if not M:K=L[A[1]]
		elif C in('b.hs','b.cs'):
			if M:K=L[A[1]]
		elif C=='b.hi':
			if M and not P:K=L[A[1]]
		elif C=='b.ls':
			if not M or P:K=L[A[1]]
		elif C=='b.ge':
			if S==T:K=L[A[1]]
		elif C=='b.lt':
			if S!=T:K=L[A[1]]
		elif C=='b.gt':
			if not P and S==T:K=L[A[1]]
		elif C=='b.le':
			if P or S!=T:K=L[A[1]]
		elif C=='b.ne':
			if not P:K=L[A[1]]
		elif C=='b.eq':
			if P:K=L[A[1]]
		else:raise ValueError(C)
	return X,J,g
def AM(p):
	E=p-1;D=[2];B=E;C=3
	while~B&1:B>>=1
	while C*C<=B:
		if B%C==0:
			D.append(C)
			while B%C==0:B//=C
		C+=2
	if B>1:D.append(B)
	return next(A for A in A(2,100)if W(J(A,E//B,p)!=1 for B in D))
def verify_ntt55_harvey4p(kp,seed=20261203):
	At='ntt3_crt_garner_u56';Au='ntt3_crt_garner_u';Av='ntt_pwise_mont_u';Aw='r4_harvey1p_x8';Ax='r4_harvey4p_x8';import model_bn254_v6 as k;AC=AL(kp);Ay,Az,A_=A8;B0,AR,AS=A9;S=lambda w,p:(w<<64)//p;B1=W(k._isp(A)and(A-1)%(1<<55)==0 and 4*A<1<<64 for A in A8)and Ay*Az*A_>1<<183;B2=W(k._isp(A)and(A-1)%(1<<56)==0 and 2*A<1<<64 for A in A9)and 4*AR<1<<64 and 4*AS<1<<64 and B0*AR*AS>1<<184;AT,AU,AV,B3,B4=[E(not A.endswith(':')for A in AC[A])for A in(Ax,Aw,Av,Au,At)];AW=9.*AT/64.;B5=(2.*AW+9.*AU/64.)/3.;B6=3.*AV/4.+B3+6.;B7=3.*AV/4.+B4+6.;P=random.Random(seed)
	def x(prs,is56):
		T=prs;N=is56;d=e=f=0;V,O,Q=T
		for(W,B)in U(T):
			g=AM(B);Z=J(g,(B-1)//4,B);M=J(g,(B-1)//16,B);X=M*M%B;Y=X*M%B;a=N and W==0;D=B if a else 4*B
			for h in(0,1,2):
				i=[[D-1]*8 for A in A(4)]if h==0 else[[0,D-1,B-1,B//2,1,D-2,B-2,D//2]if N else[0,4*B-1,2*B,2*B-1,B,3*B-1,1,4*B-2]for A in A(4)]if h==1 else[[P.randrange(D)for A in A(8)]for B in A(4)];C={4096*(B+1)+8*C:i[B][C]for B in A(4)for C in A(8)};b,C,A2=A1(AC[Aw if a else Ax],{0:4096,1:8192,2:12288,3:16384,24:4160,9:M,10:S(M,B),11:X,12:S(X,B),13:Y,14:S(Y,B),19:B,20:2*B,22:Z,23:S(Z,B)},C);assert A2==(AU if a else AT)
				for F in A(8):
					j,k,l,m=[i[A][F]for A in A(4)];n=[C[4096*(A+1)+8*F]for A in A(4)];o=(j+l*X)%B;p=(j-l*X)%B;q=(k*M+m*Y)%B;r=(k*M-m*Y)*Z%B
					if any(A>=D for A in n)or[A%B for A in n]!=[(o+q)%B,(p+r)%B,(o-q)%B,(p-r)%B]:d+=1
			A3=-J(B,-1,1<<64)&I;A4=J(1<<64,-1,B);s=([D-1,0,B-1,1]if N else[4*B-1,0,2*B,3*B-1])+[P.randrange(D)for A in A(4)];t=([D-1,B-1,D-2,1]if N else[4*B-1,B,4*B-2,1])+[P.randrange(D)for A in A(4)];C={4096+8*A:s[A]for A in A(8)};C.update({8192+8*A:t[A]for A in A(8)});b,C,b=A1(AC[Av],{0:4096,1:8192,2:12288,19:B,20:2*B,21:A3,24:4160},C)
			for F in A(8):
				if C[12288+8*F]>=B or C[12288+8*F]!=s[F]*t[F]*A4%B:e+=1
		u,v,w=J(V,-1,O),J(V,-1,Q),J(O,-1,Q);x=V*O
		for G in(16,32):
			R=[J(1<<64,1,A)*J(G,-1,A)%A for A in T];A5=[J(1<<64,-1,A)for A in T]
			for c in A(4):
				K=G//2;y=[I]*K if c==0 else[0]*K if c==1 else[P.getrandbits(64)for A in A(K)];z=[I]*K if c<2 else[P.getrandbits(64)for A in A(K)];C={}
				for(W,B)in U(T):
					A6=[E(y[A]*z[C-A]for A in A(H(0,C-K+1),L(C+1,K)))%B for C in A(G)]
					for F in A(G):C[4096*(W+1)+8*F]=A6[F]*G*A5[W]%B+(0 if N and W==0 else P.randrange(3)*B)
				C.update({20480:R[0],20488:S(R[0],V),20496:R[1],20504:S(R[1],O),20512:R[2],20520:S(R[2],Q),20528:x&I,20536:x>>64});A0,C,b=A1(AC[At if N else Au],{0:4096,1:8192,2:12288,3:16384,12:0,13:0,14:20480,17:4096+8*G,19:V,20:O,21:Q,22:u,23:S(u,O),25:v,26:S(v,Q),27:w,28:S(w,Q)},C)
				if E(C[16384+8*A]<<64*A for A in A(G))+(A0[12]<<64*G)+(A0[13]<<64*(G+1))!=E(y[A]<<64*A for A in A(K))*E(z[A]<<64*A for A in A(K)):f+=1
		return d,e,f
	B8,B9,BA=x(A8,0);BB,BC,BD=x(A9,1);import pathlib as AX,stor_bound as BE;p=459*(1<<51)+1,474*(1<<51)+1,561*(1<<51)+1;q=560*(1<<51)+1,575*(1<<51)+1,590*(1<<51)+1;w=114*(1<<54)+1,138*(1<<54)+1,177*(1<<54)+1;AD=W(k._isp(A)and(A-1)%(3<<51)==0 and 62*A<10*(1<<63)for A in p)and p[0]*p[1]*p[2]>(3<<50)*I*I and W(k._isp(A)and(A-1)%(5<<51)==0 and 62*A<10*(1<<63)for A in q)and q[0]*q[1]*q[2]>(5<<50)*I*I and W(k._isp(A)and(A-1)%(3<<54)==0 and 4*A<1<<64 for A in w)and w[0]*w[1]*w[2]>(3<<53)*I*I;BF,BG=[],[];AE=''
	for Bd in BE.ko(str(AX.Path(kp).with_name(_F))).read().splitlines():
		r=Bd.strip()
		if r in('//@seg r3_shoup_bfly','//@seg r5_shoup_bfly'):AE=r.split()[1];continue
		if r==_G:AE='';continue
		if AE and r and(not r.startswith('.')or r.startswith(_E)):(BF if AE=='r3_shoup_bfly'else BG).append(r)
	AY=AF=AZ=AG=0
	for C in w+p:
		e=AM(C);Z=J(e,(C-1)//3,C);n=Z*Z%C;BH=(Z+n)*J(2,-1,C)%C;BI=(Z-n)*J(2,-1,C)%C;y=[J(e,(C-1)//24*A,C)for A in A(8)]
		for Aa in(0,1):
			s=[[4*C-1]*8 if Aa==0 else[P.randrange(4*C)for A in A(8)]for B in A(3)];D={}
			for M in A(8):
				for f in A(3):D[4096*(f+1)+8*M]=s[f][M]
				d=y[M];BJ=d*d%C;D[16384+32*M]=d;D[16384+32*M+8]=S(d,C);D[16384+32*M+16]=BJ;D[16384+32*M+24]=S(BJ,C)
			O,D,Ab=A1(BF,{0:4096,1:8192,2:12288,3:16384,19:C,20:2*C,21:BH,22:S(BH,C),23:BI,24:4160,25:S(BI,C)},D);AF=H(AF,Ab)
			for M in A(8):
				z=[D[4096*(A+1)+8*M]for A in A(3)];d=y[M];Ac,Ad,Ae=s[0][M]%C,s[1][M]*d%C,s[2][M]*d*d%C
				if any(not 0<=A<4*C for A in z)or[A%C for A in z]!=[(Ac+Ad+Ae)%C,(Ac+Ad*Z+Ae*n)%C,(Ac+Ad*n+Ae*Z)%C]:AY+=1
	for C in q:
		e=AM(C);Z=J(e,(C-1)//5,C);n=Z*Z%C;a=n*Z%C;BK=a*Z%C;l=(C+1)//2;N=l*l%C;A0=(Z-BK)*l%C;t=(n-a)*l%C;Af=[-N%C,(Z+BK-n-a)*N%C,t,(A0-t)%C,(-A0-t)%C];y=[J(e,(C-1)//40*A,C)for A in A(8)]
		for Aa in(0,1):
			s=[[4*C-1]*8 if Aa==0 else[P.randrange(4*C)for A in A(8)]for B in A(5)];D={}
			for M in A(8):
				for f in A(5):D[4096*(f+1)+8*M]=s[f][M]
				d=y[M];AH=1
				for f in A(4):AH=AH*d%C;D[24576+64*M+16*f]=AH;D[24576+64*M+16*f+8]=S(AH,C)
			for(f,AI)in U(Af):D[32768+16*f]=AI;D[32768+16*f+8]=S(AI,C)
			O,D,Ab=A1(BG,{0:4096,1:8192,2:12288,3:16384,4:20480,5:24576,19:C,20:2*C,21:32768,24:4160},D);AG=H(AG,Ab)
			for M in A(8):
				z=[D[4096*(A+1)+8*M]for A in A(5)];d=y[M];Be=[s[A][M]*J(d,A,C)%C for A in A(5)]
				if any(not 0<=A<4*C for A in z)or[A%C for A in z]!=[E(Be[A]*J(Z,B*A,C)for A in A(5))%C for B in A(5)]:AZ+=1
	o=AL(str(AX.Path(kp).with_name(_F)))
	def b(v_):v_&=I;return v_-(1<<64)if v_>=1<<63 else v_
	def c(vl,pr):B=pr;A=vl;A%=B;A=A-B if A>B//2 else A;return A&I,(A*(1<<64)+B//2)//B&I
	Q=0
	for C in k.NTT3_PRIMES+k.NTT2_52_PRIMES+p+q:
		e=AM(C);g=J(e,(C-1)//4,C);AJ,AK=c(g,C);h=((1<<64)+C//2)//C;BL=-h&I;i=int(5.8*C);j=[P.randrange(C)for A in A(3)];Ag,Ah=c(j[0],C);Ai,Aj=c(-j[1],C);Ak,Al=c(-j[2],C);u=[[i if A>>B&1 else-i for A in A(16)]for B in A(4)];D={4096*B+8*C:u[B][C]&I for B in A(4)for C in A(16)}|{20480+8*A:B&I for(A,B)in U((Ai,Aj,h,Ag,Ah,Ak,Al,AJ,AK))};O,O,Y=A1(o['r4_4clamp_hoist_tw_x16'],{20:0,21:4096,22:8192,23:12288,24:128,19:C,30:h,25:24576,26:24640,17:24704,27:20480},D);Q+=Y!=398
		for K in A(16):R=[b(D[4096*A+8*K])for A in A(4)];F=[u[0][K]%C]+[u[A+1][K]*j[A]%C for A in A(3)];Q+=H(abs(A)for A in R)>=36*C//10 or[A%C for A in R]!=[(F[0]+F[2]+F[1]+F[3])%C,(F[0]-F[2]+g*(F[1]-F[3]))%C,(F[0]+F[2]-F[1]-F[3])%C,(F[0]-F[2]-g*(F[1]-F[3]))%C]
		BM=[[b(D[4096*B+8*A])for A in A(16)]for B in A(4)];O,O,Y=A1(o['r4_noclamp_hoist_tw_x16'],{20:0,21:4096,22:8192,23:12288,24:128,19:C,25:24576,26:24640,17:24704,27:20480},D);Q+=Y!=366
		for K in A(16):R=[b(D[4096*A+8*K])for A in A(4)];F=[BM[0][K]%C]+[BM[A+1][K]*j[A]%C for A in A(3)];Q+=H(abs(A)for A in R)>=59*C//10 or[A%C for A in R]!=[(F[0]+F[2]+F[1]+F[3])%C,(F[0]-F[2]+g*(F[1]-F[3]))%C,(F[0]+F[2]-F[1]-F[3])%C,(F[0]-F[2]-g*(F[1]-F[3]))%C]
		BN=[P.randrange(-i,i)for A in A(16)];D={8*A:BN[A]&I for A in A(16)};O,O,Y=A1(o['r4_s0_signed_x4'],{0:0,1:128,19:C,20:h,21:BL,22:AJ,23:AK},D);Q+=Y!=84
		for K in A(4):R=[b(D[8*(4*K+A)])for A in A(4)];T=BN[4*K:4*K+4];Q+=H(abs(A)for A in R)>=36*C//10 or[A%C for A in R]!=[(T[0]+T[2]+T[1]+T[3])%C,(T[0]-T[2]+g*(T[1]-T[3]))%C,(T[0]+T[2]-T[1]-T[3])%C,(T[0]-T[2]-g*(T[1]-T[3]))%C]
		A2=[P.randrange(C)for A in A(8)];D={8*A:A2[A]&I for A in A(8)};O,O,Y=A1(o['r2_s0_fwd_ls64'],{0:0,1:64},D);Q+=Y!=13
		for K in A(4):A3,A4=b(D[16*K]),b(D[16*K+8]);Q+=(A3-(A2[2*K]+A2[2*K+1]))%C!=0 or(A4-(A2[2*K]-A2[2*K+1]))%C!=0 or H(abs(A3),abs(A4))>=2*C
		A5=[P.randrange(-i,i)for A in A(8)];D={8*A:A5[A]&I for A in A(8)};O,O,Y=A1(o['r2_s0_inv_ls64'],{0:0,1:64,19:C,28:h,29:BL},D);Q+=Y!=29
		for K in A(4):A3,A4=b(D[16*K]),b(D[16*K+8]);Q+=(A3-(A5[2*K]+A5[2*K+1]))%C!=0 or(A4-(A5[2*K]-A5[2*K+1]))%C!=0 or H(abs(A3),abs(A4))>=3*C
		if(C-1)%3==0:
			a=J(e,(C-1)//3,C);Bf,Bg=(C-(C+1)//2)%C,(a-a*a%C)*((C+1)//2)%C;Bh,Bi=c(Bf,C);Bj,Bk=c(Bg,C);AN=[[P.randrange(-i,i)for A in A(4)]for B in A(3)];Am=[[P.randrange(C)for A in A(2)]for B in A(4)];D={}
			for K in A(4):
				for N in A(3):D[4096*N+8*K]=AN[N][K]&I
				for N in A(2):A6,A7=c(Am[K][N],C);D[16384+32*K+16*N]=A6;D[16384+32*K+16*N+8]=A7
			O,O,Y=A1(o['r3_shoup_signed'],{0:0,1:4096,2:8192,3:16384,24:32,19:C,20:h,21:Bh,22:Bi,23:Bj,25:Bk},D);Q+=Y!=120
			for K in A(4):R=[b(D[4096*A+8*K])for A in A(3)];F=[AN[0][K]%C,AN[1][K]*Am[K][0]%C,AN[2][K]*Am[K][1]%C];Q+=H(abs(A)for A in R)>=4*C or[A%C for A in R]!=[(F[0]+F[1]+F[2])%C,(F[0]+a*F[1]+a*a*F[2])%C,(F[0]+a*a*F[1]+a*F[2])%C]
		if(C-1)%5==0:
			v=J(e,(C-1)//5,C);BO,BP,BQ=v*v%C,J(v,3,C),J(v,4,C);l=(C+1)//2;N=l*l%C;A0=(v-BQ)*l%C;t=(BO-BP)*l%C;Af=[-N%C,(v+BQ-BO-BP)*N%C,t,(A0-t)%C,(-A0-t)%C];An=[[P.randrange(-i,i)for A in A(4)]for B in A(5)];BR=[[P.randrange(C)for A in A(4)]for B in A(4)];D={}
			for K in A(4):
				for N in A(5):D[4096*N+8*K]=An[N][K]&I
				for N in A(4):A6,A7=c(BR[K][N],C);D[24576+64*K+16*N]=A6;D[24576+64*K+16*N+8]=A7
			for(N,AI)in U(Af):A6,A7=c(AI,C);D[32768+16*N]=A6;D[32768+16*N+8]=A7
			O,O,Y=A1(o['r5_shoup_signed'],{0:0,1:4096,2:8192,3:12288,4:16384,5:24576,24:32,19:C,20:h,21:32768},D);Q+=Y!=268
			for K in A(4):R=[b(D[4096*A+8*K])for A in A(5)];F=[An[0][K]%C]+[An[A+1][K]*BR[K][A]%C for A in A(4)];Q+=H(abs(A)for A in R)>=58*C//10 or[A%C for A in R]!=[E(F[A]*J(v,B*A,C)for A in A(5))%C for B in A(5)]
	Ao=54*(1<<55)+1,57*(1<<55)+1,69*(1<<55)+1;BS=0x1180000000000001,0xc40000000000001,0x280000000000001;BT=W(k._isp(A)and(A-1)%(1<<55)==0 and(A-1)%(3<<54)==0 and 37*A<10*(1<<63)for A in Ao)and W(k._isp(A)and(A-1)%(1<<54)==0 and 62*A<10*(1<<63)for A in BS)
	for C in Ao:
		e=AM(C);g=J(e,(C-1)//4,C);AJ,AK=c(g,C);h=((1<<64)+C//2)//C;Ap=int(2.8*C);j=[P.randrange(C)for A in A(3)];Ag,Ah=c(j[0],C);Ai,Aj=c(j[1],C);Ak,Al=c(j[2],C);u=[[Ap if A>>B&1 else-Ap for A in A(16)]for B in A(4)];D={4096*B+8*C:u[B][C]&I for B in A(4)for C in A(16)}|{20480+8*A:B&I for(A,B)in U((Ai,Aj,h,Ag,Ah,Ak,Al,AJ,AK))};O,O,Y=A1(o['r4_c28_hoist_tw_x16'],{20:0,21:4096,22:8192,23:12288,24:128,19:C,30:h,25:24576,26:24640,17:24704,27:20480},D);Q+=Y!=430
		for K in A(16):R=[b(D[4096*A+8*K])for A in A(4)];F=[u[0][K]%C]+[u[A+1][K]*j[A]%C for A in A(3)];Q+=H(abs(A)for A in R)>Ap or[A%C for A in R]!=[(F[0]+F[2]+F[1]+F[3])%C,(F[0]-F[2]+g*(F[1]-F[3]))%C,(F[0]+F[2]-F[1]-F[3])%C,(F[0]-F[2]-g*(F[1]-F[3]))%C]
	AO=[A.strip()for A in BE.ko(str(AX.Path(kp).with_name(_F))).read().splitlines()];BU=lambda nm:[A for A in AO[AO.index(f"{nm}:")+1:AO.index('ret',AO.index(f"{nm}:"))]if A and not A.startswith('//')and(not A.startswith('.')or A.startswith(_E))];BV,Bl=BU('_ntt3_pack_u63'),BU('_ntt3_unpack_u63');AA=0
	for X in(Ao,BS):
		Aq=[((1<<64)+A//2)//A for A in X];Bm,Bn,Bo=J(X[0],-1,X[1]),J(X[0],-1,X[2]),J(X[1],-1,X[2]);Bp=X[0]*X[1]
		for AB in(56,60,63):
			m=(256+AB-1)//AB;AP=2*m
			for BW in(0,1):
				BX=(1<<256)-1 if BW==0 else P.getrandbits(256);BY=(1<<256)-1 if BW==0 else P.getrandbits(256);D={4096+8*A:BX>>64*A&I for A in A(6)}|{8192+8*A:BY>>64*A&I for A in A(6)}|{40960+8*A:B&I for(A,B)in U((X[0],Aq[0],X[1],Aq[1],X[2],Aq[2]))};O,D,Bq=A1(BV,{0:4096,1:12288,2:16384,3:20480,4:m,5:AB,6:40960,31:65536},D);O,D,Br=A1(BV,{0:8192,1:24576,2:28672,3:32768,4:m,5:AB,6:40960,31:65536},D);AA+=(Bq>25*m+12)+(Br>25*m+12);AQ=[]
				for(BZ,C)in U(X):Ba=[b(D[12288+4096*BZ+8*A])for A in A(m)];Bb=[b(D[24576+4096*BZ+8*A])for A in A(m)];AA+=any(abs(A)>2*C for A in Ba+Bb);AQ.append([E(Ba[A]*Bb[B-A]for A in A(H(0,B-m+1),L(B+1,m)))%C for B in A(AP)])
				for M in A(AP):Ar,Bs,Bt=AQ[0][M],AQ[1][M],AQ[2][M];Bc=(Bs-Ar)*Bm%X[1];Bu=((Bt-Ar)*Bn-Bc)*Bo%X[2];As=Ar+Bc*X[0]+Bu*Bp;D[49152+24*M]=As&I;D[49152+24*M+8]=As>>64&I;D[49152+24*M+16]=As>>128&I
				O,D,Bv=A1(Bl,{0:49152,1:81920,2:AP,3:AB},D);AA+=(Bv>26*AP+24)+(E(D.get(81920+8*A,0)<<64*A for A in A(12))!=BX*BY)
	AD=AD and BT and AA==0 and AY==0 and AF==288 and AZ==0 and AG==744 and Q==0 and x(w,0)==x(p,0)==x(q,0)==(0,0,0);return V(ok=B1 and B2 and AD and B8==B9==BA==BB==BC==BD==0 and AW<=39.7 and B5<=44.2 and B6<=15e1 and B7<=15e1,primes_ok=B1,primes56_ok=B2,ntt3_r35_ok=AD,c28_t55_ok=BT,u63_pack_errs=AA,signed_ntt_emu_errs=Q,ntt3_r3_bfly_errs=AY,ntt3_r3_bfly_ir=AF,ntt3_r5_bfly_errs=AZ,ntt3_r5_bfly_ir=AG,prod_log2=G(B.log2(Ay*Az*A_),4),prod56_log2=G(B.log2(B0*AR*AS),4),r4_harvey4p_x8_insns=AT,r4_harvey1p_x8_insns=AU,bf_rate=G(AW,5),bf_cap=39.7,bf56_rate=G(B5,5),bf56_cap=44.2,pwise_u_insns=AV,crt3_u_insns=B3,crt3_u56_insns=B4,lin_rate=G(B6,2),lin56_rate=G(B7,2),lin_cap=15e1,bf_errs=B8,pw_errs=B9,conv_errs=BA,bf56_errs=BB,pw56_errs=BC,conv56_errs=BD)
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)
def verify_v70_bound_and_mont4(kp):
	CZ='stp x6,x7,[sp,#336]';CY='.macro K_R4B';CX='.macro K_TOP';BG='.Lent_3';BF='.Lpt_ok';A2=0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001;Ca=-J(A2,-1,1<<64)&I;Cb=[A2>>64*A&I for A in A(4)];Cc=AP(open(kp).read())
	def V(nm,S=Cc):
		C=f"{nm}:";D=S.index(C);B=[]
		for A in S[D+1:]:
			if A.startswith('.')and not A.startswith(_E):continue
			if A.endswith(':')and not A.startswith(_E):break
			B.append(A)
		return B
	Cd=V('_desc_bound_q2_line8');O=random.Random(20261204);U,W=O.randrange,O.randint;A3=-1e9;AF=0
	def BH(Av,Bv,Cv,tv,x0,L_):
		nonlocal AF;I,E,F=A1(Cd,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:4096},{});G=[Av*(x0+A)**2+Bv*(x0+A)+Cv<=tv for A in A(L_)]
		for B in A((L_+7)//8):
			H=E.get(4096+B,0);C=L(8,L_-8*B)
			for D in A(C):AF+=H>>C-1-D&1!=G[8*B+D]
		return F
	for A4 in(*A(1,33),*A(36,241,8)):A3=H(A3,BH(O.randint(1,10000),O.randint(-500000,500000),O.randint(0,1000000),O.randint(0,5000000),O.randint(-200,200),A4)+3-.171875*A4)
	An=_A
	for(BI,BJ,BK,BL,Ao,A4)in((1,0,117,117,-11,23),(1,0,0,117,-11,23),(1,0,0,0,0,200),(1,-200,10000,0,0,200),(1,-201,10100,0,0,200),(1,-201,10101,0,0,200),(1<<42,-(1<<46),1<<61,(1<<62)-1,0,16),(1<<40,0,(1<<62)-100,(1<<62)-1,-5,12),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+7,0,235),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+6,0,235)):
		A3=H(A3,BH(BI,BJ,BK,BL,Ao,A4)+3-.171875*A4)
		if any(not 0<=BI*(Ao+A)**2+BJ*(Ao+A)+BK<1<<63 for A in A(A4))or not 0<=BL<1<<63:An=_D
	import struct as Ap,operator as Ce
	def Aq(p,q,lm,fm,B_):A='little';B=int.from_bytes(Ap.pack(f"<{len(p)}{fm}",*p),A);C=int.from_bytes(Ap.pack(f"<{len(q)}{fm}",*q),A);D=(B*C).to_bytes(B_*(len(p)+len(q)),A);return list(Ap.unpack(f"<{lm+1}{fm}",D[:B_*(lm+1)]))
	u=13689;BM=[A*A for A in A(1,118)];BN=[1]+[0]*u
	for Cf in BM:BN[Cf]=2
	def Ar(P_):
		C=[A<<1 for A in P_];A=P_[:]
		for B in BM:A[B:]=map(Ce.add,A[B:],C[:-B])
		return A
	As=Ar(BN);BO=Aq(As,As,u,'I',4);Cg=Aq(BO,BO,u,'Q',8);Ch=Aq(Cg,As,u,'Q',8);BP=Ar(Ch);Ci=Ar(BP);BQ=[0]*(u+1);BR=[0]*(u+1);A5=BS=0
	for s in A(u+1):A5+=BP[s];BS+=Ci[s];BQ[s]=A5;BR[s]=BS
	BT=L((BR[A*A]-1)/(BQ[A*A]+1)/A for A in A(2,118));S=lambda v,n,b=4096:{b+8*A:v>>64*A&I for A in A(n)};X=lambda W,n,b=4096:E(W.get(b+8*A,0)<<64*A for A in A(n));Cj=V('_seg_mont4_cios');At=AG=0;Ck=J(1<<256,-1,A2)
	for Cl in A(24):BU=O.randrange(A2);BV=O.randrange(A2);D={4096+8*A:BU>>64*A&I for A in A(4)}|{8192+8*A:BV>>64*A&I for A in A(4)}|{12288+8*A:Cb[A]for A in A(4)};Cl,D,M=A1(Cj,{0:4096,1:8192,2:12288,3:Ca,4:16384},D);At+=E(D.get(16384+8*A,0)<<64*A for A in A(4))!=BU*BV*Ck%A2;AG=H(AG,M)
	BW={A:V('_bareiss_vec_sub2x2'+(''if A==12 else f"_{A}"))for A in(1,2,4,5,6,8,9,10,12)};BX=0;AH={A:0 for A in BW}
	for b in A(24):
		Au=O.randrange(-(1<<78),1<<78);Av=[O.randrange(-(1<<78),1<<78)for A in A(12)];P=[O.randrange(-(1<<120),1<<120)for A in A(12)];D={}
		for l in A(12):D[4096+16*l]=P[l]&I;D[4096+16*l+8]=P[l]>>64&I;D[8192+16*l]=Av[l]&I;D[8192+16*l+8]=Av[l]>>64&I
		Cm=[P[A]-Au*Av[A]&(1<<128)-1 for A in A(12)]
		for(s,Cn)in BW.items():
			b,BY,Co=A1(Cn,{0:4096,1:8192,2:Au&I,3:Au>>64&I},dict(D));AH[s]=H(AH[s],Co)
			for l in A(s):BX+=BY[4096+16*l]|BY[4096+16*l+8]<<64!=Cm[l]
	Cp=V('_bareiss_div_knuth');AI=0;AJ=_A
	def BZ(Nv,Lv,Uu,Dd):
		B=Uu;A=Dd;nonlocal AI,AJ;C=B-A+1;E=17*C*A+68*C+8*B+8*A+60 if A>=2 else 19*C+8*B+68;D=S(Nv,B,4096)|S(Lv,A,8192);M,D,F=A1(Cp,{0:4096,1:8192,2:16384,3:B,4:A,5:24576},D);G=64-(Lv>>64*(A-1)&I).bit_length();H=X(D,C,16384);J=X(D,A,4096)>>G;K,L=divmod(Nv,Lv);AI+=(H!=K)+(J!=L)
		if F>E:AJ=_D
	Q=1<<64;Aw=Q**4//2+Q+1;Ba=(Aw-Q)*Q**3
	for(m,n,v,q)in((Ba,Aw,7,4),(Ba>>17,Aw>>17,7,4),((Q**2//2+1-1)*Q+Q-1,Q**2//2+1,3,2),((Q**3//2+Q+1-Q)*Q**2,Q**3//2+Q+1,5,3),(Q**3-1,1,3,1),(Q**3-1,1<<63,3,1),(Q**3-1,Q-1,3,1)):BZ(m,n,v,q)
	for(v,q)in((2,1),(3,1),(2,2),(3,2),(4,2),(8,6),(9,7),(45,40),(62,58)):
		for K in A(6):n=1<<64*q-1|1<<64*(q-1)-1|1 if K==0 and q>=2 else O.randint(1<<64*(q-1),(1<<64*q)-1);m=L((1<<64*v)-1,(n<<64*(v-q))-1+(1<<64*v-2))if K==0 and q>=2 else O.getrandbits(64*v);BZ(m,n,v,q)
	Cq=V('_bareiss_div_u3d2_inv');Cr=V('_bareiss_div_u2d1_inv');Ax=AK=AL=0
	for K in A(200):
		if K==0:m,n=Q**2//2*Q+Q-1,Q**2//2+1
		elif K==1:m,n=Q**3-1,Q**2//2+1
		elif K==2:m,n=Q**3-1,Q+1
		elif K==3:m,n=Q**3-1,Q**2-1
		else:n=O.randint(1<<64,(1<<128)-1);m=O.getrandbits(192)
		Y=64-(n>>64).bit_length();Ay=n<<Y;Cs,Ct=Ay>>64,Ay&I;Cu=((1<<192)-1)//Ay-(1<<64);j,b,M=A1(Cq,{0:m&I,1:m>>64&I,2:m>>128&I,19:Cs,21:Ct,20:Cu,6:Y,7:64-Y},{});AK=H(AK,M);Ax+=j[0]|j[1]<<64!=m//n
		if K<80:AM=1 if K==0 else Q-1 if K==1 else(1<<63)+1 if K==2 else O.randint(1,Q-1);Az=O.getrandbits(128)if K>2 else Q**2-1;A5=64-AM.bit_length();t=AM<<A5;Cv=((1<<128)-1)//t-(1<<64);j,b,M=A1(Cr,{0:Az&I,3:Az>>64&I,2:AM,19:t,20:Cv,6:A5,7:64-A5},{});AL=H(AL,M);Ax+=j[0]|j[1]<<64!=Az//AM
	Cw=V('_bareiss_swap_u2d1');Cx=V('_bareiss_swap_u3d1');Cy=V('_bareiss_swap_u3d1g2');Cz=V('_bareiss_swap_u3d2');C_=V('_bareiss_swap_u4d2');AN=AO=AQ=AR=Bb=AS=Bc=AT=0
	for K in A(40):
		Y=0 if K<8 else 63 if K<16 else O.randint(0,63);a=(O.getrandbits(H(1,64-Y))|1)&I;C=a<<Y
		if C>=1<<64:a=a>>1|1;C=a<<Y
		N=O.randint(-(C//2),C//2);F=O.randint(1,(1<<62)-1)|1
		while B.gcd(F,C)!=1:F+=2
		AC=N*N*J(C,-1,F)%F or F;c=(C*AC-N*N)//F
		if 1<=c<1<<64:
			R=O.randrange(-(1<<191),1<<191);d=O.randrange(-(1<<190),1<<190);P=d-(R*N+d*F)%C*J(F,-1,C)%C;e=(R*N+P*F)//C;f=(R*c-P*N)//C
			if-(1<<191)<=P<1<<191 and-(1<<191)<=e<1<<191 and-(1<<191)<=f<1<<191:D=S(R,3,4096)|S(P,3,8192);b,D,M=A1(Cx,{0:4096,1:8192,2:N&I,3:F,4:c,5:a,6:J(a,-1,1<<64),7:Y},D);AQ=H(AQ,M);AN+=(X(D,3,4096)!=e&(1<<192)-1)+(X(D,3,8192)!=f&(1<<192)-1)
			R=O.randrange(-(1<<127),1<<127);d=O.randrange(-(1<<126),1<<126);P=d-(R*N+d*F)%C*J(F,-1,C)%C;e=(R*N+P*F)//C;f=(R*c-P*N)//C
			if-(1<<127)<=P<1<<127 and-(1<<127)<=e<1<<127 and-(1<<127)<=f<1<<127:D=S(R,2,4096)|S(P,2,8192);b,D,M=A1(Cw,{0:4096,1:8192,2:N&I,3:F,4:c,5:a,6:J(a,-1,1<<64),7:Y},D);AO=H(AO,M);AN+=(X(D,2,4096)!=e&(1<<128)-1)+(X(D,2,8192)!=f&(1<<128)-1)
		Bd=(1<<64)//C+1;Be=(1<<127)//C
		if Bd<Be:
			AU=c+C*W(Bd,Be);R=U(-(1<<120),1<<120);d=U(-(1<<120),1<<120);P=d-(R*N+d*F)%C*J(F,-1,C)%C;e=(R*N+P*F)//C;f=(R*AU-P*N)//C
			if 1<<64<=AU<1<<128 and-(1<<191)<=P<1<<191 and-(1<<191)<=e<1<<191 and-(1<<191)<=f<1<<191:b,D,M=A1(Cy,{0:4096,1:8192,2:N&I,3:F,4:AU&I,5:a,6:J(a,-1,1<<64),7:Y,28:AU>>64&I},S(R,3,4096)|S(P,3,8192));AR=H(AR,M);AN+=(X(D,3,4096)!=e&(1<<192)-1)+(X(D,3,8192)!=f&(1<<192)-1)
	for K in A(60):
		Y=0 if K<8 else 64 if K<16 else 63 if K<24 else 127 if K<32 else W(0,126);a=O.getrandbits(H(1,128-Y))|1;C=a<<Y
		if C>=1<<128 or C<2:continue
		N=W(-(C//2),C//2);F=W(1,(1<<127)-1)|1
		while B.gcd(F,C)!=1:F+=2
		AC=N*N*J(C,-1,F)%F or F;c=(C*AC-N*N)//F
		if 1<=c<1<<128:
			Bf,D0=a&I,a>>64&I;Bg={12288:N&I,12296:N>>64&I,12304:F&I,12312:F>>64&I,12320:c&I,12328:c>>64&I,12336:Bf,12344:D0,12352:J(Bf,-1,1<<64),12360:Y};R=U(-(1<<191),1<<191);d=U(-(1<<190),1<<190);P=d-(R*N+d*F)%C*J(F,-1,C)%C;e=(R*N+P*F)//C;f=(R*c-P*N)//C
			if-(1<<191)<=P<1<<191 and-(1<<191)<=e<1<<191 and-(1<<191)<=f<1<<191:b,D,M=A1(Cz,{0:4096,1:8192,2:12288},S(R,3,4096)|S(P,3,8192)|Bg);AS=H(AS,M);Bb+=(X(D,3,4096)!=e&(1<<192)-1)+(X(D,3,8192)!=f&(1<<192)-1)
			R=U(-(1<<255),1<<255);d=U(-(1<<254),1<<254);P=d-(R*N+d*F)%C*J(F,-1,C)%C;e=(R*N+P*F)//C;f=(R*c-P*N)//C
			if-(1<<255)<=P<1<<255 and-(1<<255)<=e<1<<255 and-(1<<255)<=f<1<<255:b,D,M=A1(C_,{0:4096,1:8192,2:12288},S(R,4,4096)|S(P,4,8192)|Bg);AT=H(AT,M);Bc+=(X(D,4,4096)!=e&(1<<256)-1)+(X(D,4,8192)!=f&(1<<256)-1)
	D1=V('_exact_mac8x1');D2=V('_exact_mul16x1');D3=V('_exact_sq8');Bh=V('_exact_div1w');D4=V('_bareiss_swap_u3d2f1');D5=V('_bareiss_chk_sr_d1');D6=V('_bareiss_chk_sr_d2');o=AV=AW=AX=AY=AZ=Bi=Bj=Aa=Bk=Bl=Ab=Ac=0
	for K in A(32):
		Bm=U(-(1<<514),1<<514);Bn=U(-(1<<511),1<<511);Bo=U(-(1<<22),1<<22);b,D,M=A1(D1,{0:4096,1:8192,2:Bo&I},S(Bm,9,4096)|S(Bn,8,8192));AV=H(AV,M);o+=X(D,9,4096)!=Bm+Bn*Bo&(1<<576)-1;Bp=(1<<1024)-1 if K==0 else O.getrandbits(1024);Bq=1<<38 if K==0 else W(0,1<<38);b,D,M=A1(D2,{0:4096,1:Bq,2:8192},S(Bp,16,4096));AW=H(AW,M);o+=X(D,17,8192)!=Bp*Bq;A_=(1<<512)-1 if K==0 else 0 if K==1 else O.getrandbits(512);b,D,M=A1(D3,{0:4096,1:8192},S(A_,8,4096));AX=H(AX,M);o+=X(D,16,8192)!=A_*A_
		for T in(8,16):
			g=1<<64*T-1|(1<<64*(T-1))-1 if K==0 else(1<<64*(T-1))+1 if K==1 else W(1<<64*(T-1),(1<<64*T)-1);AD=((1<<38)-1)*g+g-1 if K==0 else W(0,1<<38)*g+U(g);AE=64-(g>>64*(T-1)&I).bit_length();t=g<<AE>>64*(T-1)&I;B0=((1<<128)-1)//t-(1<<64);j,D,M=A1(Bh,{0:4096,1:8192,2:T,3:AE,19:t,20:B0},S(AD,T+1,4096)|S(g,T,8192));B1,B2=divmod(AD,g);o+=(j[0]!=B1)+(X(D,T,4096)!=B2);Bi+=M>9*T+40
			if T==8:AY=H(AY,M)
			else:AZ=H(AZ,M)
		A6=W(1,I);B3=[A6//2,A6//2+1,-(A6//2),-(A6//2)-1][K%4]if K<12 else U(-(1<<126),1<<126);j,b,M=A1(D5,{0:B3&I,1:B3>>64&I,2:A6},{});Ab=H(Ab,M);o+=j[0]!=(1 if abs(2*B3)<=A6 else 0);w=W(1,(1<<128)-1);Ad=[w//2,w//2+1,-(w//2),-(w//2)-1][K%4]if K<12 else U(-(1<<190),1<<190);j,b,M=A1(D6,{0:Ad&I,1:Ad>>64&I,2:Ad>>128&I,3:w&I,4:w>>64&I},{});Ac=H(Ac,M);o+=j[0]!=(1 if abs(2*Ad)<=w else 0);Y=0 if K<4 else 63 if K<8 else 64 if K<14 else 70 if K<20 else W(0,75);a=O.getrandbits(H(1,L(80-Y,63 if Y>=64 else 80-Y)))|1;C=a<<Y;N=W(-(C//2),C//2);F=W(1,(1<<60)-1)|1
		while B.gcd(F,C)!=1:F+=2
		AC=N*N*J(C,-1,F)%F+(N*N//(C*F)+1)*F;c=(C*AC-N*N)//F
		if 1<=c<1<<120:
			Ae=L(190,253-H(C.bit_length(),c.bit_length()));R=U(-(1<<Ae),1<<Ae);d=U(-(1<<Ae-1),1<<Ae-1);P=d-(R*N+d*F)%C*J(F,-1,C)%C;e=(R*N+P*F)//C;f=(R*c-P*N)//C
			if-(1<<191)<=P<1<<191 and-(1<<191)<=e<1<<191 and-(1<<191)<=f<1<<191:b,D,M=A1(D4,{0:4096,1:8192,2:12288},S(R,3,4096)|S(P,3,8192)|{12288:N&I,12296:N>>64&I,12304:F&I,12312:0,12320:c&I,12328:c>>64&I,12336:a&I,12344:a>>64&I,12352:J(a&I,-1,1<<64),12360:Y});Aa=H(Aa,M);Bk+=Y<64;Bl+=Y>=64;Bj+=(X(D,3,4096)!=e&(1<<192)-1)+(X(D,3,8192)!=f&(1<<192)-1)
	import pt_verify as B4;k=(Path(__file__).resolve().parent/_F).read_text();A7=B4.AU(k[k.index(CX):k.index(CY)]+'\n'+k[k.index('K_TOP 4,832,64'):k.index(CZ)]+'\nb .Lpt_ok\n',ext=('.Lexact_4','.Lexact_3','.Ltop_5',BF),sink=0,lazy=(),dl=());p,Af,Ag=1<<20,2<<20,3<<20;x=B4.MEM;x.reg=[];x.pg={};x.add(p,p+131072);x.add(Af,Af+65536);x.add(Ag,Ag+8192);Z,r=x.wr,x.rd;h=B4.R;A8=lambda v:v-(1<<64)if v>=1<<63 else v;Ah=Ai=Aj=0
	for DH in A(20):
		B5=[W(-40,40)for A in A(12)];A9=B5[4];Br=(A9<<32)+W(-1000,1000);Bs,Bt,Bu=100,W(1,1<<30),1<<37;Bv,Bw=W(-200<<32,200<<32),W(-4<<32,4<<32);Bx,By,Bz=1<<28,1<<35,-(1<<35);B_,C0,C1,C2=O.getrandbits(60),O.getrandbits(60),O.getrandbits(48),O.getrandbits(48);C3,C4,C5=[[W(-(1<<35),1<<35)for A in A(8)]for B in A(3)];Z(p,8,0);Z(p+8,8,Ag+4096)
		for C6 in A(-2048,2048):Z(Ag+4096+C6,1,C6%3)
		for C7 in A(5,12):Z(p+64+8*(C7-4),8,B5[C7]&I)
		Ak=U(729);Z(p+3848,2,Ak)
		for C8 in A(3):Z(p+(6<<12)+(C8<<11)+2*Ak,2,(Ak+17*C8+5)%729)
		y,i=p+832,p+512;Al=enumerate
		for(z,A0)in Al((Bs,Bt,Bu,Bv,Bw,Bx,By,Bz)):Z(y+8*z,8,A0&I)
		Z(y+80,8,B_&I);Z(y+88,8,C0&I);Z(y+128,8,C1&I);Z(y+136,8,C2&I)
		for(z,A0)in Al(C3):Z(y+192+8*z,8,A0&I)
		C9,CA,CB,CC,CD=100,W(1,1<<30),W(-(1<<35),1<<35),W(-(1<<35),1<<35),W(-(1<<35),1<<35);Z(i,8,C9);Z(i+8,8,CA);Z(i+32,8,CB&I);Z(i+56,8,CC&I);Z(i+64,8,CD&I)
		for(z,A0)in Al(C4):Z(i+192+8*z,8,A0&I)
		for(z,A0)in Al(C5):Z(i+256+8*z,8,A0&I)
		CE=H(0,abs(Br-(A9<<32))-Bs)>>13;B6=Bu-(CE*CE*Bt>>64);B7=1<<34;Z(Af+8*(B6*Bx>>64),8,B7)
		for D7 in A(len(h)):h[D7]=0
		B8=(16,Af),(17,0x1717171717171717),(26,0x2626262626262626),(27,0x2727272727272727),(28,0x2828282828282828),(29,0x2929292929292929)
		for(D8,D9)in B8:h[D8]=D9
		h[0]=A9&I;h[2]=Br&I;h[30]=y;h[32]=p;A7.clear();DA=A7.run('.Lent_4',stops=(BG,'.Ltop_4'));Ai=H(Ai,E(A7.hits));B9=Bv-Bw*A9&I;BA=A8(B9);AA,CF=BA+Bz-B7>>32,BA+By+B7>>32;CG,CH,CI=[-E(B[A]*B5[4+A]for A in A(8))&I for B in(C3,C4,C5)];Ah+=(DA!=BG)+(A8(h[0])!=AA)+(A8(h[1])!=CF)+(h[2]!=B9)+(h[30]!=i)+(r(i+16,8)!=B6&I)+(r(i+24,8)!=CG)+(r(i+40,8)!=CH)+(r(i+48,8)!=CI)+(r(i+80,8)!=B_+A9*C1&I)+(r(i+88,8)!=C0+A9*C2&I)+(r(i+96,8)!=CF&I)+(r(i+104,8)!=B9)+(r(p+3846,2)!=(Ak+17*(AA%3)+5)%729)+E(h[A]!=B for(A,B)in B8);A7.clear();DB=A7.run(BG,stops=(BF,'.Ltop_3'));Aj=H(Aj,E(A7.hits)-1);CJ=H(0,abs(BA-(AA<<32))-C9)>>13;DC=B6-(CJ*CJ*CA>>64);Ah+=(DB!=BF)+(h[6]!=DC&I)+(h[2]!=A8(CG)-CB*AA&I)+(h[7]!=A8(CH)-CC*AA&I)+(h[4]!=A8(CI)-CD*AA&I)+E(h[A]!=B for(A,B)in B8)
	CK=k[k.index(CX):k.index(CY)]+'\n'+k[k.index('K_TOP 11,'):k.index(CZ)];CL=not __import__('re').search('\\b[xw](17|18|26|27|28|29)\\b',CK)and not __import__('re').search('^\\s*(?:ldr|ldp|ld64b|mov|add|sub|mul|madd|msub|mneg)\\s+[xw]16\\b',CK,__import__('re').M);CM=_A
	for T in A(2,10):
		for K in A(6):g=1<<64*T-1|1<<64*(T-1)|(1<<64*(T-1))-1 if K==0 else(1<<64*(T-1))+1 if K==1 else O.randint(1<<64*(T-1),(1<<64*T)-1);AD=((1<<64)-2+K)*g+g-1 if K<2 else O.randrange(1<<64)*g+O.randrange(g);AE=64-(g>>64*(T-1)&I).bit_length();t=g<<AE>>64*(T-1)&I;B0=((1<<128)-1)//t-(1<<64);j,D,M=A1(Bh,{0:4096,1:8192,2:T,3:AE,19:t,20:B0},S(AD,T+1,4096)|S(g,T,8192));B1,B2=divmod(AD,g);o+=(j[0]!=B1)+(X(D,T,4096)!=B2);CM&=M<=16*T+56
	Am=AP(k);DD,DE,DF,DG=V('_bareiss_lsub_d1_4',Am),V('_bareiss_lsub_d4',Am),V('_bareiss_lsub_d8',Am),V('_bareiss_mul8',Am);BB=BC=BD=BE=0
	for K in A(12):CN=[U(-(1<<62),1<<62)for A in A(4)];CO=[U(-(1<<40),1<<40)for A in A(4)];CP=U(-(1<<20),1<<20);b,D,M=A1(DD,{0:4096,1:8192,2:CP&I},{4096+8*A:CN[A]&I for A in A(4)}|{8192+8*A:CO[A]&I for A in A(4)});BB=H(BB,M);o+=E(D[4096+8*A]!=CN[A]-CP*CO[A]&I for A in A(4));CQ,CR,AB=U(-(1<<254),1<<254),U(-(1<<254),1<<254),U(-(1<<127),1<<127);b,D,M=A1(DE,{0:4096,1:8192,2:AB&I,3:AB>>64&I},S(CQ,4,4096)|S(CR,4,8192));BC=H(BC,M);o+=X(D,4,4096)!=CQ-CR*AB&(1<<256)-1;CS,CT=U(-(1<<510),1<<510),U(-(1<<510),1<<510);b,D,M=A1(DF,{0:4096,1:8192,2:AB&I,3:AB>>64&I},S(CS,8,4096)|S(CT,8,8192));BD=H(BD,M);o+=X(D,8,4096)!=CS-CT*AB&(1<<512)-1;CU,CV=O.getrandbits(512),O.getrandbits(512);b,D,M=A1(DG,{0:4096,1:8192,2:12288},S(CU,8,4096)|S(CV,8,8192));BE=H(BE,M);o+=X(D,16,12288)!=CU*CV
	CW=BX==0 and all(AH[A]<=B for(A,B)in((1,10),(2,19),(4,28),(5,37),(6,46),(8,57),(9,66),(10,75),(12,86)))and AI==0 and AJ and Ax==0 and AK<=48 and AL<=20 and AN==0 and 0<AO<=80 and 0<AQ<=116 and 0<AR<=126 and Bb==0 and 0<AS<=177 and Bc==0 and 0<AT<=228 and Ah==0 and Ai<=75 and Aj<=17 and CL and o==0 and CM and 0<AV<=52 and 0<AW<=65 and 0<AX<=164 and 0<AY<=135 and 0<AZ<=231 and Bi>0 and Bj==0 and 0<Aa<=154 and Bk>0 and Bl>0 and 0<Ab<=9 and 0<Ac<=12 and 0<BB<=11 and 0<BC<=34 and 0<BD<=67 and 0<BE<=273;return{'ok':bool(AF==0 and An and A3<=14e1 and BT>=.7087 and At==0 and AG<=167 and CW),'desc_bound_q2_errs':AF,'desc_bound_q2_range63_ok':An,'desc_bound_prod_max_q':238,'desc_bound_max_ov':G(A3,3),'theta_min_ratio':G(BT,5),'mont4_errs':At,'mont4_max_ir':AG,'bareiss_kernels_ok':CW,'bareiss_vec_sub2x2_ir':AH,'bareiss_div_knuth_ok':bool(AI==0 and AJ),'bareiss_div_u3d2_inv_ir':AK,'bareiss_div_u2d1_inv_ir':AL,'bareiss_swap_u2d1_ir':AO,'bareiss_swap_u3d1_ir':AQ,'bareiss_swap_u3d1g2_ir':AR,'bareiss_swap_u3d2_ir':AS,'bareiss_swap_u4d2_ir':AT,'fp_body4_ir':Ai,'fp_body3_pt_ir':Aj,'fp_body43_errs':Ah,'fp_pinned_regs_preserved_ok':CL,'exact_node_kernels_ir':(AV,AW,AX,AY,AZ),'bareiss_swap_u3d2f1_ir':Aa,'bareiss_chk_sr_ir':(Ab,Ac)}
def verify_boot_gate_knapsack_sg(desc,desc_data,gates_fn):
	AW='phi_dag_one';AV='w_dag_one';AU='c_det_one_wc';AT='boot_lb';AG='phi_dag_one_wc';AF='w_dag_one_wc';x=desc_data;G=desc;c=G['boot_knap'];AX=c['params'];S=[A4(A)for A in c['rows']];AH,AY,e,_=x['boot'];AZ,n=x['ea'];AI=x['plan59'];X=F(G.get(AT,L(A[0]for A in AI)));y=(AH-X)/96.;o=X+AZ*y;Y=X+AY*y;T=F(AH);AJ=AX==V(LB=X,x_ea=o,nA=Y,nB=T,kA=e,tau=n)and G.get(AT,G['lb'])==X;AK=S==sorted((A[0],A[1])for A in AI if A[2]=='g'and A[0]>=X-1e-09)and S[0][0]==X and W(S[A][1]==S[A+1][0]for A in A(N(S)-1))and S[-1][1]>=T;p=lambda vs,lm:H([B for((A,C),B)in zip(S,vs)if A<lm-1e-09]+[_B]);Aa=lambda vs:e*p(vs,Y)+(p(vs,T)if Y<T else _B);z,A0,AL=c['w_vals'],c['phi_vals'],c['c_vals'];AM=W(abs(G[A]-Aa(B)-G.get(C,_B))<=1e-12*H(1.,G[A])for(A,B,C)in((AF,z,'bbw'),(AG,A0,'bbp'),(AU,AL,'bbc')))
	def h(rs,cf,vs,vl,xe_,na_,nb_,k_,t1_,fl,gs=()):
		I=na_;G=cf;C=(lambda z:B.floor(2*z))if fl else F;J=[rs[A]for A in G['A']];A=rs[G[_C]]if G[_C]is not D else D;K=N(J)<=k_ and W(A<I for(A,B)in J)and(A is D or A[1]>I and A[0]<nb_)and E(0 if A<xe_ else C(A)for(A,B)in J)+(C(H(A[0],I))if A else 0)<=C(t1_)
		for(L,M)in gs:K&=E(0 if A<L else C(A)for(A,B)in J)+(0 if not A or H(A[0],I)<L else C(H(A[0],I)))<=C(M)
		return K and E(Fr(vs[A])for A in G['A'])+(Fr(vs[G[_C]])if A else 0)==vl
	def a(rs,vs,xe_,na_,nb_,k_,t1_,fl,gs=()):
		K=na_;S=[Fr(A)for A in vs];E=1
		for T in S:E=E*T.denominator//B.gcd(E,T.denominator)
		d=[R(A*E)for A in S];L=(lambda z:B.floor(2*z))if fl else F;U=lambda a,lo:0 if a<lo else L(a);M=[xe_]+[A for(A,B)in gs];O=[L(t1_)]+[L(A)for(B,A)in gs];D=N(M);P={};G={}
		for((J,e),V)in zip(rs,d):
			if J<K:I=A4(U(J,A)for A in M);P[I]=H(P.get(I,-1),V)
			if e>K and J<nb_:I=A4(U(H(J,K),A)for A in M);G[I]=H(G.get(I,-1),V)
		Q=sorted(P.items());X=A4([0]*D);G[X]=H(G.get(X,0),0);Y=j(G.items());C=0;Z=N(Q)
		if D==1:
			a=O[0];f=[(A[0],B)for(A,B)in Q];g=sorted((A[0],B)for(A,B)in Y)
			def b(idx,rem,w0,yv):
				nonlocal C
				for(F,B)in g:
					if w0+F>a:break
					if yv+B>C:C=yv+B
				if rem:
					for D in A(idx,Z):
						E,G=f[D]
						if w0+E>a:break
						b(D,rem-1,w0+E,yv+G)
			b(0,k_,0,0)
		else:
			def c(idx,rem,sm,yv):
				nonlocal C
				for(G,B)in Y:
					if yv+B>C and W(sm[A]+G[A]<=O[A]for A in A(D)):C=yv+B
				if rem:
					for E in A(idx,Z):
						H,I=Q[E];F=[sm[A]+H[A]for A in A(D)]
						if W(F[A]<=O[A]for A in A(D)):c(E,rem-1,F,yv+I)
			c(0,k_,[0]*D,0)
		return Fr(C,E)
	d=boot_gate_knapsack_sg;A1=gates_fn(X,y);A2=A3=A5=_A;AN={}
	for(Ab,q,AO,r,A6)in(('w',z,G[AV],G[AF],G.get('bbw',_B)),('phi',A0,G[AW],G[AG],G.get('bbp',_B)),('c_det',AL,G['c_det_one'],G[AU],G.get('bbc',_B))):J,U=d(S,q,X,o,Y,T,e,n,A1);i=F(J);Ac=B.nextafter(i,B.inf)if Fr(i)<J else i;A2&=abs(AO-((L(Ac,r-A6)if c['on']else r-A6)+A6))<=1e-12*H(1.,abs(AO));A3&=h(S,U,q,J,o,Y,T,e,n,_A,A1);A5&=J<=Fr(e)*Fr(p(q,Y))+(Fr(p(q,T))if Y<T else 0);AN[Ab]=V(bound=i,worst_row=r,ratio=i/r,A_rows=[S[A]for A in sorted(U['A'])],B_row=S[U[_C]]if U[_C]is not D else D)
	k=H(X,T-15.);A7=[A for A in A(N(S))if S[A][0]>=k];AP=[S[A]for A in A7];Z=[(5*A,5*A+5)for A in A(7)];f=[4.,2e1,7.,3e1,1e2,3.,4e1];AQ=[(AP,[z[A]for A in A7],k+.5,Y,T,4,4*k+20),(AP,[A0[A]for A in A7],k+.5,Y,T,4,4*k+15),(Z,[4.,1.,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(Z,[4.,1.,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(Z,f,5.,2e1,3e1,3,41),(Z,f,5.,2e1,3e1,3,33),(Z,[.25]*7,3.,18.,3e1,3,41)];s=t=A8=_A
	for(M,P,K,C,I,O,Q)in AQ:J,U=d(M,P,M[0][0],K,C,I,O,Q);s&=J==a(M,P,K,C,I,O,Q,_A)and J>=a(M,P,K,C,I,O,Q,_D);t&=h(M,U,P,J,K,C,I,O,Q,_A);A8&=J<d(M,P,M[0][0],K,C,I,O,O*C+I)[0]or P[0]==.25
	for u in(((1e1,33.),(15.,25.)),((12.,35.),(18.,22.)),((15.,2e1),),((7.,38.),(1e1,33.),(13.,28.),(16.,22.),(19.,18.))):J,U=d(Z,f,_B,5.,2e1,3e1,3,41,u);s&=J==a(Z,f,5.,2e1,3e1,3,41,_A,u)and J>=a(Z,f,5.,2e1,3e1,3,41,_D,u);t&=h(Z,U,f,J,5.,2e1,3e1,3,41,_A,u)
	l=48;A9=[20261126]
	def b(n):A9[0]=A9[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(A9[0]>>33)%n
	def AA(bd,a,z_,q):A=[A for A in bd if a<=A<=z_];return A[b(N(A))]if A and b(2)else(B.ceil(a*q)+b(B.floor(z_*q)-B.ceil(a*q)+1))/q
	m=_A;AB=AC=AD=0
	for Ad in A(l):
		AR=[1+b(4)for A in A(5+b(4))];AE=[0]
		for Ae in AR:AE.append(AE[-1]+Ae)
		g=[A/2. for A in AE];M=[(g[A],g[A+1])for A in A(N(AR))];AS=g[-1];I=AA(g,AS/2.+.5,AS,2);C=AA(g,.5,I-.5,2);K=AA(g,_B,C,4);O=1+b(3);Q=(1+b(R(O*C+I)))/2.;P=[(b(9)if b(5)else 0)/4. for A in M];J,U=d(M,P,_B,K,C,I,O,Q);m&=J==a(M,P,K,C,I,O,Q,_A)and J>=a(M,P,K,C,I,O,Q,_D)and h(M,U,P,J,K,C,I,O,Q,_A);AB+=J<d(M,P,_B,K,C,I,O,O*C+I)[0];AC+=U[_C]is not D;AD+=any(A%1!=0 for A in(K,C,I,Q))
		if Ad<16 and C-K>=2.:v=A4((K+(A+1)*(C-K)/5.,Q*(1.-.12*(A+1)))for A in A(4));w,Af=d(M,P,_B,K,C,I,O,Q,v);m&=w==a(M,P,K,C,I,O,Q,_A,v)and w>=a(M,P,K,C,I,O,Q,_D,v)and h(M,Af,P,w,K,C,I,O,Q,_A,v)and w<=J
	Z0=o==X and Y==T and(e+1)*X>n;m&=AB>=l//3 and AC>=l//4 and AD>=l//4;return V(ok=bool(AJ and AK and AM and A2 and A3 and A5 and s and t and A8 and m and Z0),zero_count_cap_exact_ok=Z0,params_from_stored_data_ok=AJ,rows_tile_ok=AK,worst_row_rederived_ok=AM,dp_reproduces_exported_ok=A2,argmax_certificate_ok=A3,bound_le_worst_row_exact_ok=A5,equals_exhaustive_enumeration_ok=s,reduced_argmax_certificates_ok=t,reduced_budgets_bind_ok=A8,random_instances_ok=m,random_instances=l,random_budget_binding=AB,random_with_B_child=AC,random_fractional_edges=AD,reduced_instances=N(AQ),knap_on=c['on'],gate_binds=G[AV]<G[AF]and G[AW]<G[AG],bounds=AN,tau=n,kA=e,x_ea=o,nA=Y,nB=T,n_gates=1+N(A1))
LOW_BAND_BINS=((470,480),(480,490),(490,500),(500,510),(510,520),(520,530),(530,540),(540,544))
LOW_BAND_QAUX_PS=(1,19,41,59,97,131)
LOW_BAND_QAUX_RS=((46,54,62,70,78,86),(48,56,64,72,80,88),(50,58,66,74,82,90),(52,60,68,76,84,92),(54,62,70,78,86,94),(56,64,72,80,88,96),(60,68,76,84,92,100),(60,68,76,84,92,100))
LOW_BAND_CORR_PEN=10.
LOW_BAND_WORK_PEN=2.
def eval_low_band_r1(U,O,log2_rels,peel_h,Eo,BX,AC,Z,QBINS,QBINS_LO,DI,DJ,DF,LOG2U6,AZ,ALPHA_G,C6,t,A3,C5,BJ,AY,AB,BK,NORMS,TDIV,IDEAL,BL,AI,Er,CA,A4,Ab,Ac,B0,Ad,DA,DR,E_,u_fn,conv_fn,A9,a_lo=470):
	a_hi=int(round(10*U));om=1.-peel_h;b0=a_lo/10.;st=.1;kmax=10
	def _mk_F(um):
		ws=[]
		for d_ in range(a_lo,a_hi):
			bl=d_/10.;bh=bl+.1;mv=2.**(log2_rels-bh)*Eo*CA(um,bh/O)
			ws.append((1.-B.exp(-mv*om))*B.log(bh/bl))
		Ft=[[1.]]
		for k_ in range(1,kmax+1):Ft.append([x_/k_ for x_ in conv_fn(Ft[-1],ws)])
		return Ft
	Ff=_mk_F(BX);Fg=_mk_F(AC);pc={}
	def _pc(m_,is_g):
		mi=B.ceil(m_);ky=(mi,is_g)
		v=pc.get(ky)
		if v is not D:return v
		Ft=Fg if is_g else Ff;al=ALPHA_G if is_g else AZ;tot=0.
		for k_,ar in enumerate(Ft):
			for ix_,w_ in enumerate(ar):
				if not w_:continue
				us=k_*b0+(ix_+k_)*st;rm=mi-us+al
				if rm<=0.:
					if mi-us>=0.:tot+=w_
				else:tot+=w_*Er(rm/b0)
		pc[ky]=tot;return tot
	out={'f':[],'g':[]};F0=2.*2.**DA(b0)+sum((2.**DA((d_+1)/10.)-2.**DA(d_/10.))*((1.-B.exp(-2.**(log2_rels-d_/10.)*Eo*CA(BX,(d_/10.)/O)*om))+(1.-B.exp(-2.**(log2_rels-d_/10.)*Eo*CA(AC,(d_/10.)/O)*om)))for d_ in range(a_lo,a_hi));pf_max=0.;w_max=0.;mu0_min=1e99
	for bi_,(a10,b10) in enumerate(LOW_BAND_BINS):
		a_=a10/10.;b_=b10/10.;rs_=LOW_BAND_QAUX_RS[bi_]
		for sd in('f','g'):
			p_pr=1.;W_ex=0.;mu0=None
			for j_,(pj,Rv) in enumerate(zip(LOW_BAND_QAUX_PS,rs_)):
				dj=0. if pj==1 else B.log2(pj);DU=B.log2(Z[Rv]);Ba=(b_+dj+DU)/12.;DV=(a_+dj+DU)/12.
				df_s=a_ if sd=='f' else 0.;dg_s=(a_+dj) if sd=='g' else dj;df_e=b_ if sd=='f' else 0.;dg_e=(b_+dj) if sd=='g' else dj
				B2=CH=DW=0.
				for(ci,f1,f2),(f3,f4) in zip(QBINS,QBINS_LO):
					B2+=ci*_pc(DF*Ba+f1-df_s,False)*_pc(12.*Ba+LOG2U6+f2-dg_s,True)
					DX=DF*DV+f3-df_e;DY=12.*DV+LOG2U6+f4-dg_e
					CH+=ci*A4(DX,U,A3)*A4(DY,U,A3);DW+=ci*A4(DX,U,0)*A4(DY,U,0)
				Ah=DF*Ba+DI-df_s;Ai=12.*Ba+LOG2U6+DJ-dg_s
				u47=u_fn(B.ceil(4.*Ah/b0),BX,0.,190,a_lo,b0)+u_fn(B.ceil(4.*Ai/b0),AC,A9,190,a_lo,b0)
				mu=Z[Rv]*B2*C6*(1.-(1.-t)*((Ah+Ai)/20.))*max(0.,1.-u47)
				DZ=Ab(U,Ah,t);Da=Ab(U,Ai,t);Db=NORMS+TDIV+DZ+Da+2.*Ac(U,U,A3,t)+IDEAL;CJ,AF=DR(Rv,U);Dc=Z[Rv]*CJ+F0*E_
				if Z[Rv]*Db<Dc+Z[Rv]*(AF*CH+B2)*Db:mu*=AB;Bb=Z[Rv];B3=0.;is_ecm=True
				else:mu*=max(0.,1.-Ad('f',B.ceil(Ah),U,0,0,0,AZ,A3,U)-Ad('g',B.ceil(Ai),U,0,0,0,ALPHA_G,A3,U))*AB;Bb=Z[Rv]*(AF*CH+B2);B3=16. if AF>1. else 0.;is_ecm=False
				Dd=NORMS+B3+TDIV+B0(U,Ah,Bb)+B0(U,Ai,Bb)+IDEAL;De=2.*BL*(B.ceil(max(Ah,Ai)/64.)*5.+10.)+2.*Ac(U,U,0,t)+DZ+Da;Df=min(Z[Rv],Z[Rv]*(DW+B2))
				Wj=(BK+Z[Rv]*Dd+Df*De if is_ecm else BK+Dc+Bb*Dd+Df*De)+2**40
				p_j=max(C5,(1.+BJ*mu/AY)**(-AY))if mu>0. else 1.
				wt=1. if j_==0 else min(1.,LOW_BAND_WORK_PEN*p_pr)
				W_ex+=wt*Wj;p_pr*=p_j
				if mu0 is None:mu0=mu
			pf=min(p_j,LOW_BAND_CORR_PEN*p_pr)
			out[sd].append((a10,b10,rs_[0],pf,W_ex,mu0))
			pf_max=max(pf_max,pf);w_max=max(w_max,W_ex);mu0_min=min(mu0_min,mu0)
	return out,dict(low_band_n=len(out['f'])+len(out['g']),low_band_a_lo=b0,low_band_qaux_ps=list(LOW_BAND_QAUX_PS),low_band_qaux_rs=[list(x)for x in LOW_BAND_QAUX_RS],low_band_corr_pen=LOW_BAND_CORR_PEN,low_band_work_pen=LOW_BAND_WORK_PEN,low_band_pfail_max=pf_max,low_band_w_max_log2=round(B.log2(w_max/AI),4),low_band_mu0_min=round(mu0_min,2),low_band_f0_r1_log2=round(B.log2(F0),4),no_hardcoded_04=True)
_D6C={};_DB1C={}
def _d6_tabs(mx=13689):
	if mx in _D6C:return _D6C[mx]
	import math as _m
	B=32;mk=(1<<B*(mx+1))-1;cm=(1<<B)-1;P=1
	for k in range(1,_m.isqrt(mx)+1):P+=2<<B*k*k
	P2=P*P&mk;P3=P2*P&mk;P6=P3*P3&mk;c=[P6>>B*i&cm for i in range(mx+1)];T=[0]*(mx+1);M=[0]*(mx+1);s=m=0
	for i in range(mx+1):
		s+=c[i];T[i]=s
		if c[i]:m=max(m,c[i])
		M[i]=m
	_D6C[mx]=c,T,M;return _D6C[mx]
def desc_b1_6d6d_cost(R_,J_,U_R,sh,sc,zr,q2,cy,cl,cb,ch,daf,K=64):
	import math as C;G=R_,J_,sh,sc,zr,q2,cl,cb,ch,K
	if G in _DB1C:return _DB1C[G]
	W,N,H=_d6_tabs();A=R_*R_;O=.21875+148./(.7087*R_)if q2 else cy;X=2.*C.log(J_/8.)*sh+sc+zr+O;D=sorted({int(round(A*(B+1)/K))for B in range(K)})
	if D[-1]!=A:D.append(A)
	P=-1;Q=R=0
	for E in D:Q+=sum(W[A]for A in range(A-E,A-P))*N[E];R+=2*H[E];P=E
	I=.5*Q/U_R;J=N[A];S=.5*J+1.;F=X,8,1.,_B,0
	for B in range(12,40):
		if B>=J_:break
		T=2.*2.**daf(B);U=2.52*2.**(2*B)/(2.*B*C.log(2.));L=8.*J*T+16.*U
		if L>2.**90:continue
		M=max(1,C.ceil(L/2.**58))
		if M>1<<27:continue
		V=(2.*C.log(B/8.)+.01)*(I*ch*1.004)+2.*C.log(J_/B)*sh+I*(sc+zr)+O+(T*(2.*cl*J+28.*(R+H[A])+(cb+16.)*S+28.*H[A])+16.*(len(D)+1)*U+128.*M*S)/U_R
		if V<F[0]:F=V,B,I,C.log2(L),M
	_DB1C[G]=F;return F
def verify_desc_b1_6d6d(M,D_,fast=_D):
	import math as m;D=D_;V={int(A):B for(A,B)in M.load_data()['descent']['cells'].items()};n,o,x=_d6_tabs();N=_A;I=_B;J=0;W={}
	for B in(2,10,35,58,67,80,103,117)if fast else range(2,118):
		A=B*B;N&=(sum(n[B]*o[A-B]for B in range(A+1))-1)//2==V[B];p,q,r,X,Y=desc_b1_6d6d_cost(B,59.,V[B],D.SIEVE_HIT,D.SCAN,D.ZERO,D.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,D.DA);I=max(I,X);J=max(J,Y)
		if B in(35,58,67,80,103,117):W[str(B)]=dict(cost=round(p,3),p1=q,ov=round(r,4),stor_log2=round(X,2),lnodes=Y)
	def s(r2):
		B=[]
		def C(i,rm,cu):
			if i==6:B.append((r2-rm,tuple(cu)));return
			D=m.isqrt(rm)
			for A in range(-D,D+1):C(i+1,rm-A*A,cu+[A])
		C(0,r2,[]);return B
	Z=lambda v:next((A>0 for A in v if A),_D);O=_A;a=0;b=(0,)*6
	for(c,t)in()if fast else((2,(4,)),(3,(4,8))):
		A=c*c;P=s(A);d=[(A,B)for(A,B)in P if A>0 and Z(B)];e=[A for(B,A)in P if B>0 and Z(A)]
		for(E,f)in((257,(1,3,5,7,11,13,17,19,23,29,31,37)),(263,(0,0,0,0,0,0,2,5,7,11,13,17)),(509,(11,22,33,44,55,66,77,88,99,111,123,135))):
			g,Q=f[:6],f[6:];R={(b,A)for A in e if sum(A*B for(A,B)in zip(Q,A))%E==0};K=sorted((B,A,sum(A*B for(A,B)in zip(Q,A))%E)for(B,A)in P)
			for(L,F)in d:
				u=-sum(A*B for(A,B)in zip(g,F))%E
				for(G,H,S)in K:
					if G>A-L:break
					if S==u:R.add((F,H))
			for h in t:
				T=sorted({int(round(A*(B+1)/h))for B in range(h)})
				if T[-1]!=A:T.append(A)
				i={(b,A)for A in e if sum(A*B for(A,B)in zip(Q,A))%E==0};j=0;k=-1;l={};C=0;v=len(K)
				for U in T:
					while C<v and K[C][0]<=U:G,H,S=K[C];l.setdefault(S,[]).append((C,G,H));C+=1
					for(L,F)in d:
						if A-U<=L<=A-k-1:
							for(w,G,H)in l.get(-sum(A*B for(A,B)in zip(g,F))%E,()):
								j+=w>=C
								if L+G<=A:i.add((F,H))
					k=U
				O&=R==i and j==0;a+=len(R)
	return dict(ok=bool(N and O and I<=8e1 and J<1<<27),mode='inc_k64_2pass_prefix_bucket',exact_116_radii_id_ok=N,live_12d_halfball_sieve_ok=O,live_hits_checked=a,max_stor_log2=round(I,2),max_lnodes=J,samples=W)
