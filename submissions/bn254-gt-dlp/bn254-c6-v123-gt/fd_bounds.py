_P='bareiss_addmul8_ls64';_O='bareiss_add8_ls64';_N='bareiss_submul8_ls64';_M='kernels_v32.s';_L=_M;_K='ok';_J=1.;_I='//@end';_H=_L;_G='.L';_F=None;_E='B';_D=False;_C=_J;_B=.0;_A=True;A4=tuple;k=_C;j=list;W=all;V=dict;U=enumerate;J=pow;O=_B;T='r2_0_max_log2';R=int;A2='eps';M='WR';K='D1';N=len;L=min;D=_F;G=round;F=float;E=sum;H=max;A=range;import math as B,random,sys,time;from fractions import Fraction as Fr;import stor_bound as A5;o=1<<32;q=1<<38;I=(1<<64)-1;C=Fr(753729000)*Fr(71,100)**11;A6=R(2.**46.33)+2;A7=Fr(24,25)-Fr(1,4);t=C/A6;AG=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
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
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];P=Fr(71,100);y=1960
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
AD=99;X=R(2.**25.15)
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
def AK():return 1940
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
	Y=time.time();R,Z,a=c();S,U=AJ();C=d(U);J=i();N=B.log2((1+C[K])*(Fr(4096)/t+Fr(1,1<<26))+1);C[M]['r2_k1_max_log2']=N;O=g(H(C[A2],A5.EPS_OR_MAX));b=H(B.log2(A)for A in O);D=V(lut7_buckets=a,lut7_outward_errs=R,lut7_lambda=F(Z),lut_direct_q12_errs=S,lut_direct_q12_lambda=F(U),lut_direct_q12_in_bounds_ok=C[M][T]<37. and N<37.,uncond_xmax_max_log2=G(b,3),uncond_xmax_lt_2p22=H(O)<1<<22,beta_lo_log2=B.log2(t),z_max_log2=B.log2(H(C['z'][:11])),delta1_levels_11_to_2=F(C[K]),F_beta_lo=F(C['F_lo']),eps_or_bound=F(C[A2]),word_widths=C[M],pad1_min_slack=F(J[0]));E=e();I=AI(C,J[4],E);P=f(C,J[4],E);W=AK();j,Q=h(H(C[A2],A5.EPS_OR_MAX));D.update(lemma_e_log2_margin_k0_k3=[G(A,3)for A in E[:4]],exact_levels_possible=[A for A in A(12)if E[A]<=0],exact_nodes_per_orbit_max=I,exact_nodes_log2=G(B.log2(I),3),exact_node_ops=W,exact_node_price_charged=y,exact_per_orbit_ir_log2=G(B.log2(I*y),3),fp_nodes_above_exact_max=P,exact_level_work_ir=I*y+P*AD,exact_level_allowance_ir=X,swar21_leaf_coord_ub=G(F(j),2),swar21_max_coord_ub=G(F(Q),2),swar21_zero_overflow_ok=Q<1<<20);D[_K]=R==0 and S==0 and C[M][T]<37. and N<37. and H(O)<1<<22 and C[A2]<=A5.EPS_OR_MAX and J[0]>0 and L(E[:3])>0 and W<=y and I*y+P*AD+450<=X and Q<1<<20;D['seconds']=G(time.time()-Y,3);A3=D;return D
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
AB={};BOT_R_F=A4(ord(A)for A in':::;;;;<<<<====>>>>>>???@@@AAAAAABBBCCCDDDDDDE');BOT_R_G=A4(ord(A)for A in':;;;;;<<<<===>>>>>????@@@@AAAABBBBCCCCCDDEEEEE')
def boot_gate_knapsack_sg(rows,vals,LB,x_ea,nA,nB,kA,tau1,gates=(),sc=2):
	q=vals;i=sc;a=nA;P=rows;C=kA;A1=A4((F(A),F(B))for(A,B)in gates);A2=A4(P),A4(q),LB,x_ea,a,nB,C,tau1,A1,i
	if A2 in AB:AX,AE=AB[A2];return AX,V(A=j(AE['A']),B=AE[_E])
	A3=N(P);b=[x_ea]+[A for(A,B)in A1];G=[B.floor(i*tau1)]+[B.floor(i*A)for(C,A)in A1];c=N(b);assert A3 and P[0][0]==LB and LB<=b[0]<=a<=nB and W(b[A]<=b[A+1]and G[A]>=G[A+1]for A in A(c-1))and b[-1]<=a and W(P[A][1]==P[A+1][0]for A in A(A3-1))and P[-1][1]>=nB and N(q)==A3 and W(A>=0 for A in q);AF=[F(A).as_integer_ratio()for A in q];AG=H(A.bit_length()-1 for(B,A)in AF);d=[A<<AG-B.bit_length()+1 for(A,B)in AF];r=[{}for A in A(c)]
	for(O,(S,AH))in U(P):
		if S<a:
			k=0 if S<x_ea else B.floor(i*S);s=0
			for Q in A(1,c):
				if S>=b[Q]:s=Q
			if k not in r[s]or d[O]>r[s][k][0]:r[s][k]=d[O],O
	e=[]
	for AY in r:
		AI=[];AJ=-1
		for(k,(A5,O))in sorted(AY.items()):
			if A5>AJ:AJ=A5;AI.append((k,A5,O))
		e.append(AI)
	def AZ(P0,it,cap):
		J=cap;G=[[A for A in P0[0]if A[0]<=J]]
		if not it:
			for K in A(1,C+1):G.append([A for A in P0[K]if A[0]<=J])
			return G
		T=it[-1][0];V=it[0][0];W=[(A,B)for(A,B,C)in it]
		for K in A(1,C+1):
			L=G[K-1];E=P0[K]
			if not L:G.append([A for A in E if A[0]<=J]);continue
			B=L[-1][0]+T
			if E and E[-1][0]>B:B=E[-1][0]
			if B>J:B=J
			H=L[0][0]
			if E and E[0][0]<H:H=E[0][0]
			if H>B:G.append([]);continue
			I=[-1]*(B-H+1)
			for(F,D)in E:
				if F>B:break
				I[F-H]=D
			for(F,D)in L:
				if F>B:break
				M=F-H
				if D>I[M]:I[M]=D
				N=B-F
				if N<V:continue
				for(O,X)in W:
					if O>N:break
					P=M+O;Q=D+X
					if Q>I[P]:I[P]=Q
			R=[];S=-1;Y=R.append
			for(F,D)in U(I,H):
				if D>S:S=D;Y((F,D))
			G.append(R)
		return G
	def A6(P0,it,cap):
		I=cap;G=[[A for A in P0[0]if A[0]<=I]]
		if not it:
			for K in A(1,C+1):G.append([A for A in P0[K]if A[0]<=I])
			return G
		V=it[-1][0];W=it[0][0]
		for K in A(1,C+1):
			N=G[K-1];J=P0[K]
			if not N:G.append([A for A in J if A[0]<=I]);continue
			E=N[-1][0]+V
			if J and J[-1][0]>E:E=J[-1][0]
			if E>I:E=I
			H=[-1]*(E+1);L=[D]*(E+1)
			for(B,F,M)in J:
				if B>E:break
				H[B]=F;L[B]=M
			for(B,F,M)in N:
				if B>E:break
				if F>H[B]:H[B]=F;L[B]=M
				P=E-B
				if P<W:continue
				for(Q,X,Y)in it:
					if Q>P:break
					O=B+Q;R=F+X
					if R>H[O]:H[O]=R;L[O]=M,Y
			S=[];T=-1;Z=S.append
			for(B,F)in U(H):
				if F>T:T=F;Z((B,F,L[B]))
			G.append(S)
		return G
	A7=[[(0,0,D)]]+[[]for A in A(C)];Aa=[[(0,0)]]+[[]for A in A(C)];Ab=A6(A7,e[0],G[0]);t=[];AK=[]
	for u in Ab:
		f=[-1]*(G[0]+1);v=[D]*(G[0]+1);AL=-1;AM=D;l=0;Ac=N(u)
		for L in A(G[0]+1):
			if l<Ac and u[l][0]==L:AL=u[l][1];AM=u[l][2];l+=1
			f[L]=AL;v[L]=AM
		t.append(f);AK.append(v)
	w={0:(0,D)}
	for(O,(S,AH))in U(P):
		if AH>a and S<nB:
			J=B.floor(i*H(S,a))
			if J<=G[-1]and(J not in w or d[O]>w[J][0]):w[J]=d[O],O
	AN=[];AO=-1
	for(J,(T,A8))in sorted(w.items()):
		if T>AO:AO=T;AN.append((J,(T,A8)))
	def x(P,wb,vb):
		B=G[0]-wb
		if B<0:return-1
		D=-1
		for F in A(C+1):
			J=t[C-F]
			for(H,I)in P[F]:
				if H>B:break
				E=J[B-H]
				if E>=0 and I+vb+E>D:D=I+vb+E
		return D
	def A9(wb):
		B=Aa
		for C in A(c-1,0,-1):
			E=G[C]-wb
			if E<0:return D
			B=AZ(B,e[C],E)
		return B
	K=-1;X=0;g=0;m=D;AA=D;AP=-1;M=[(A,B,C)for(A,(B,C))in AN if A>0]
	if M:
		y,AC,Ad=M[-1];AP=y;z=A7;AQ=_A
		for Q in A(c-1,0,-1):
			AR=G[Q]-y
			if AR<0:AQ=_D;break
			z=A6(z,e[Q],AR)
		if AQ:
			AA=z;Y=G[0]-y
			if Y>=0:
				I=-1
				for h in A(C+1):
					f=t[C-h]
					for(L,n,_)in z[h]:
						if L>Y:break
						Z=f[Y-L]
						if Z>=0 and n+AC+Z>I:I=n+AC+Z
				if I>K:K,X,g,m=I,y,AC,Ad
		if N(M)>1:
			A0=A9(M[0][0])
			if A0 is not D:
				I=x(A0,M[0][0],M[0][1])
				if I>K:K,X,g,m=I,M[0][0],M[0][1],M[0][2]
				for(J,T,A8)in M[1:-1]:
					if x(A0,J,T)<=K:continue
					R=A9(J)
					if R is D:break
					A0=R;I=x(R,J,T)
					if I>K:K,X,g,m=I,J,T,A8
	Ae=H((A[-1][1]for A in e if A),default=0)
	if C*Ae>K:
		AS=A9(0)
		if AS is not D:
			I=x(AS,0,0)
			if I>K:K,X,g,m=I,0,0,D
	if X==AP and AA is not D:R=AA
	else:
		R=A7
		for Q in A(c-1,0,-1):R=A6(R,e[Q],G[Q]-X)
	Y=G[0]-X;o=-1;AT=AU=p=D
	for h in A(C+1):
		f=t[C-h];v=AK[C-h]
		for(L,n,Af)in R[h]:
			if L>Y:break
			Z=f[Y-L]
			if Z>=0 and n+g+Z>o:o=n+g+Z;AT=v[Y-L];AU=Af;p=m
	assert o==K
	def AV(nd):
		A=[]
		while nd is not D:A.append(nd[1]);nd=nd[0]
		A.reverse();return A
	AD=AV(AT)+AV(AU);assert E(d[A]for A in AD)+(d[p]if p is not D else 0)==o;AW=Fr(o,1<<AG),V(A=AD,B=p);AB[A2]=AW;return AW[0],V(A=j(AD),B=p)
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau1,b_mid=D,tau2=D,b_mid1=D,tau15=D):
	E=tau15;F=b_mid1;A=tau2;B=b_mid;C=[]
	if F is not D and E is not D and B is not D and A is not D:C.append((F,E))
	if B is not D and A is not D:C.append((B,A))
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
def AP(txt):
	C={};B=D;F=[];E=0;G=[]
	for H in txt.splitlines():
		A=H.split('//',1)[0].strip()if not H.strip().startswith('//@')else H.strip()
		if not A:continue
		if A.startswith('.macro '):I=A.split(_F,2);B=I[1];C[B]=[A.strip()for A in I[2].split(',')]if N(I)>2 else[],[];continue
		if A=='.endm':B=D;continue
		if B is not D:C[B][1].append(A);continue
		if A.startswith('.rept '):E=R(A.split()[1]);G=[];continue
		if A=='.endr':F.extend(G*E);E=0;continue
		(G if E else F).append(A)
	def J(ls):
		B=[]
		for E in ls:
			A=E.split(_F,1)
			if A[0]in C:
				G,H=C[A[0]];I=[A.strip()for A in A[1].split(',')]if N(A)>1 else[];F=[]
				for D in H:
					for(K,L)in zip(G,I):D=D.replace('\\'+K,L)
					F.append(D)
				B.extend(J(F))
			else:B.append(E)
		return B
	return J(F)
def AL(pt):
	C,B={},D
	for A in AP(Path(pt).read_text('ascii')):
		if A.startswith('//@seg '):B=A.split()[1];C.setdefault(B,[]);continue
		if A.startswith(_I):B=D;continue
		if B is D or A.startswith('.')and not A.startswith(_G):continue
		C[B].append(A)
	return C
def A1(ins,rg,mm):
	f='ld64b';V='lsl';g='subs';h='wzr';Y='],';i='adcs';j='xzr';c=' ';H=mm;Z=[];K={}
	for A in ins:
		if A.endswith(':'):K[A[:-1]]=N(Z)
		else:Z.append(A)
	k=[[A for A in A.replace('[',c).replace(']',c).replace(',',c).split()if A]for A in Z];W=[0]*32
	for(l,m)in rg.items():W[l]=m&I
	a=lambda t:31 if t=='sp'else R(t[1:]);B=lambda t:0 if t in(j,h)else R(t[1:],0)&I if t[0]=='#'else W[a(t)]&(4294967295 if t[0]=='w'else I)
	def D(t,v):
		if t not in(j,h):W[a(t)]=v&(4294967295 if t[0]=='w'else I)
	L=O=Q=S=0;J=d=0;n=N(k)
	while J<n:
		A=k[J];X=Z[J];J+=1;d+=1;C=A[0]
		if d>500000:raise RuntimeError('loop')
		if C=='ret':break
		elif C=='mov':D(A[1],B(A[2]))
		elif C=='mvn':D(A[1],~B(A[2]))
		elif C=='adr':D(A[1],4*K[A[2]])
		elif C=='br':E=B(A[1]);assert E%4==0;J=E//4
		elif C=='ldr':
			E=B(A[2])
			if Y in X:D(A[1],H.get(E,0));D(A[2],E+B(A[3]))
			elif N(A)==6 and A[4]==V:D(A[1],H.get(E+(B(A[3])<<B(A[5])),0))
			else:D(A[1],H.get(E+(B(A[3])if N(A)==4 else 0),0))
		elif C=='ldp':
			E=B(A[3])
			if N(A)==5 and Y in X:D(A[1],H.get(E,0));D(A[2],H.get(E+8,0));D(A[3],E+B(A[4]))
			else:E+=B(A[4])if N(A)==5 else 0;D(A[1],H.get(E,0));D(A[2],H.get(E+8,0))
		elif C=='stp':
			E=B(A[3]);U=B(A[4])if N(A)==5 else 0
			if'!'in X:E+=U;H[E]=B(A[1]);H[E+8]=B(A[2]);D(A[3],E)
			elif Y in X:H[E]=B(A[1]);H[E+8]=B(A[2]);D(A[3],E+U)
			else:H[E+U]=B(A[1]);H[E+U+8]=B(A[2])
		elif C=='str':
			E=B(A[2]);U=B(A[3])if N(A)==4 else 0
			if Y in X:H[E]=B(A[1]);D(A[2],E+U)
			elif N(A)==6 and A[4]==V:H[E+(B(A[3])<<B(A[5]))]=B(A[1])
			else:H[E+U]=B(A[1])
		elif C=='strb':
			E=B(A[2]);H[E]=B(A[1])&255
			if Y in X:D(A[2],E+B(A[3]))
		elif C in(f,'st64b'):
			E=B(A[2]);T=a(A[1]);o=a(A[2]);assert E&63==0 and T%2==0 and 0<=T<=22 and o not in range(T,T+8)and 18 not in range(T,T+8)
			for b in range(8):
				if C==f:W[T+b]=H.get(E+8*b,0)&I
				else:H[E+8*b]=W[T+b]&I
		elif C=='add':
			F=B(A[3])
			if N(A)==6:F=F<<B(A[5])&I if A[4]==V else F>>B(A[5])
			D(A[1],B(A[2])+F)
		elif C=='sub':
			F=B(A[3])
			if N(A)==6:F=F<<B(A[5])&I if A[4]==V else F>>B(A[5])
			D(A[1],B(A[2])-F)
		elif C in('adds',i):G,F=B(A[2]),B(A[3]);M=G+F+(C==i and L);D(A[1],M);L=M>=1<<64;O=M&I==0;Q=M>>63&1;S=((G^M)&(F^M))>>63&1
		elif C=='adc':D(A[1],B(A[2])+B(A[3])+L)
		elif C in(g,'sbcs'):G,F=B(A[2]),B(A[3]);M=G-F-(0 if C==g else 1-L);D(A[1],M);L=M>=0;O=M&I==0;Q=M>>63&1;S=((G^F)&(G^M))>>63&1
		elif C=='sbc':D(A[1],B(A[2])-B(A[3])-(1-L))
		elif C=='cmp':G,F=B(A[1]),B(A[2]);M=G-F;L=G>=F;O=M&I==0;Q=M>>63&1;S=((G^F)&(G^M))>>63&1
		elif C=='csel':P=A[4];e=L if P in('hs','cs')else not L if P in('lo','cc')else O if P=='eq'else not O if P=='ne'else L and not O if P=='hi'else Q==S if P=='ge'else Q!=S;D(A[1],B(A[2])if e else B(A[3]))
		elif C=='cinc':P=A[3];e=L if P in('hs','cs')else not L if P in('lo','cc')else O if P=='eq'else not O;D(A[1],B(A[2])+(1 if e else 0))
		elif C=='mul':D(A[1],B(A[2])*B(A[3]))
		elif C=='umulh':D(A[1],B(A[2])*B(A[3])>>64)
		elif C=='smulh':G=B(A[2]);F=B(A[3]);D(A[1],(G-(1<<64)if G>=1<<63 else G)*(F-(1<<64)if F>=1<<63 else F)>>64)
		elif C=='udiv':F=B(A[3]);D(A[1],0 if F==0 else B(A[2])//F)
		elif C=='msub':D(A[1],B(A[4])-B(A[2])*B(A[3]))
		elif C=='madd':D(A[1],B(A[2])*B(A[3])+B(A[4]))
		elif C==V:D(A[1],B(A[2])<<(B(A[3])&63))
		elif C=='lsr':D(A[1],B(A[2])>>(B(A[3])&63))
		elif C=='asr':G=B(A[2]);G=G-(1<<64)if G>=1<<63 else G;D(A[1],G>>(B(A[3])&63))
		elif C=='and':D(A[1],B(A[2])&B(A[3]))
		elif C=='orr':
			F=B(A[3])
			if N(A)==6:F=F<<B(A[5])&I if A[4]==V else F>>B(A[5])
			D(A[1],B(A[2])|F)
		elif C=='eor':D(A[1],B(A[2])^B(A[3]))
		elif C=='clz':G=B(A[2]);D(A[1],64 if G==0 else 64-G.bit_length())
		elif C=='b':J=K[A[1]]
		elif C=='cbz':
			if B(A[1])==0:J=K[A[2]]
		elif C=='cbnz':
			if B(A[1])!=0:J=K[A[2]]
		elif C=='tbz':
			if B(A[1])>>B(A[2])&1==0:J=K[A[3]]
		elif C=='tbnz':
			if B(A[1])>>B(A[2])&1:J=K[A[3]]
		elif C in('b.lo','b.cc'):
			if not L:J=K[A[1]]
		elif C in('b.hs','b.cs'):
			if L:J=K[A[1]]
		elif C=='b.hi':
			if L and not O:J=K[A[1]]
		elif C=='b.ls':
			if not L or O:J=K[A[1]]
		elif C=='b.ge':
			if Q==S:J=K[A[1]]
		elif C=='b.lt':
			if Q!=S:J=K[A[1]]
		elif C=='b.gt':
			if not O and Q==S:J=K[A[1]]
		elif C=='b.le':
			if O or Q!=S:J=K[A[1]]
		elif C=='b.ne':
			if not O:J=K[A[1]]
		elif C=='b.eq':
			if O:J=K[A[1]]
		else:raise ValueError(C)
	return W,H,d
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
	AY='ntt3_crt_garner_u56';AZ='ntt3_crt_garner_u';Aa='ntt_pwise_mont_u';Ab='r4_harvey1p_x8';Ac='r4_harvey4p_x8';import model_bn254_v6 as i;A5=AL(kp);Ad,Ae,Af=A8;Ag,AF,AG=A9;O=lambda w,p:(w<<64)//p;Ah=W(i._isp(A)and(A-1)%(1<<55)==0 and 4*A<1<<64 for A in A8)and Ad*Ae*Af>1<<183;Ai=W(i._isp(A)and(A-1)%(1<<56)==0 and 2*A<1<<64 for A in A9)and 4*AF<1<<64 and 4*AG<1<<64 and Ag*AF*AG>1<<184;AH,AI,AJ,Aj,Ak=[E(not A.endswith(':')for A in A5[A])for A in(Ac,Ab,Aa,AZ,AY)];AK=9.*AH/64.;Al=(2.*AK+9.*AI/64.)/3.;Am=3.*AJ/4.+Aj+6.;An=3.*AJ/4.+Ak+6.;P=random.Random(seed)
	def t(prs,is56):
		T=prs;N=is56;d=e=f=0;V,Q,R=T
		for(W,B)in U(T):
			g=AM(B);Z=J(g,(B-1)//4,B);M=J(g,(B-1)//16,B);X=M*M%B;Y=X*M%B;a=N and W==0;D=B if a else 4*B
			for h in(0,1,2):
				i=[[D-1]*8 for A in A(4)]if h==0 else[[0,D-1,B-1,B//2,1,D-2,B-2,D//2]if N else[0,4*B-1,2*B,2*B-1,B,3*B-1,1,4*B-2]for A in A(4)]if h==1 else[[P.randrange(D)for A in A(8)]for B in A(4)];C={4096*(B+1)+8*C:i[B][C]for B in A(4)for C in A(8)};b,C,A2=A1(A5[Ab if a else Ac],{0:4096,1:8192,2:12288,3:16384,24:4160,9:M,10:O(M,B),11:X,12:O(X,B),13:Y,14:O(Y,B),19:B,20:2*B,22:Z,23:O(Z,B)},C);assert A2==(AI if a else AH)
				for F in A(8):
					j,k,l,m=[i[A][F]for A in A(4)];n=[C[4096*(A+1)+8*F]for A in A(4)];o=(j+l*X)%B;p=(j-l*X)%B;q=(k*M+m*Y)%B;r=(k*M-m*Y)*Z%B
					if any(A>=D for A in n)or[A%B for A in n]!=[(o+q)%B,(p+r)%B,(o-q)%B,(p-r)%B]:d+=1
			A3=-J(B,-1,1<<64)&I;A4=J(1<<64,-1,B);s=([D-1,0,B-1,1]if N else[4*B-1,0,2*B,3*B-1])+[P.randrange(D)for A in A(4)];t=([D-1,B-1,D-2,1]if N else[4*B-1,B,4*B-2,1])+[P.randrange(D)for A in A(4)];C={4096+8*A:s[A]for A in A(8)};C.update({8192+8*A:t[A]for A in A(8)});b,C,b=A1(A5[Aa],{0:4096,1:8192,2:12288,19:B,20:2*B,21:A3,24:4160},C)
			for F in A(8):
				if C[12288+8*F]>=B or C[12288+8*F]!=s[F]*t[F]*A4%B:e+=1
		u,v,w=J(V,-1,Q),J(V,-1,R),J(Q,-1,R);x=V*Q
		for G in(16,32):
			S=[J(1<<64,1,A)*J(G,-1,A)%A for A in T];A6=[J(1<<64,-1,A)for A in T]
			for c in A(4):
				K=G//2;y=[I]*K if c==0 else[0]*K if c==1 else[P.getrandbits(64)for A in A(K)];z=[I]*K if c<2 else[P.getrandbits(64)for A in A(K)];C={}
				for(W,B)in U(T):
					A7=[E(y[A]*z[C-A]for A in A(H(0,C-K+1),L(C+1,K)))%B for C in A(G)]
					for F in A(G):C[4096*(W+1)+8*F]=A7[F]*G*A6[W]%B+(0 if N and W==0 else P.randrange(3)*B)
				C.update({20480:S[0],20488:O(S[0],V),20496:S[1],20504:O(S[1],Q),20512:S[2],20520:O(S[2],R),20528:x&I,20536:x>>64});A0,C,b=A1(A5[AY if N else AZ],{0:4096,1:8192,2:12288,3:16384,12:0,13:0,14:20480,17:4096+8*G,19:V,20:Q,21:R,22:u,23:O(u,Q),25:v,26:O(v,R),27:w,28:O(w,R)},C)
				if E(C[16384+8*A]<<64*A for A in A(G))+(A0[12]<<64*G)+(A0[13]<<64*(G+1))!=E(y[A]<<64*A for A in A(K))*E(z[A]<<64*A for A in A(K)):f+=1
		return d,e,f
	Ao,Ap,Aq=t(A8,0);Ar,As,At=t(A9,1);import pathlib as Au,stor_bound as B9;j=459*(1<<51)+1,474*(1<<51)+1,561*(1<<51)+1;k=560*(1<<51)+1,575*(1<<51)+1,590*(1<<51)+1;s=114*(1<<54)+1,138*(1<<54)+1,177*(1<<54)+1;A6=W(i._isp(A)and(A-1)%(3<<51)==0 and 62*A<10*(1<<63)for A in j)and j[0]*j[1]*j[2]>(3<<50)*I*I and W(i._isp(A)and(A-1)%(5<<51)==0 and 62*A<10*(1<<63)for A in k)and k[0]*k[1]*k[2]>(5<<50)*I*I and W(i._isp(A)and(A-1)%(3<<54)==0 and 4*A<1<<64 for A in s)and s[0]*s[1]*s[2]>(3<<53)*I*I;Av,Aw=[],[];A7=''
	for BA in B9.ko(str(Au.Path(kp).with_name(_H))).read().splitlines():
		l=BA.strip()
		if l in('//@seg r3_shoup_bfly','//@seg r5_shoup_bfly'):A7=l.split()[1];continue
		if l==_I:A7='';continue
		if A7 and l and(not l.startswith('.')or l.startswith(_G)):(Av if A7=='r3_shoup_bfly'else Aw).append(l)
	AN=AA=AO=AB=0
	for C in s+j:
		e=AM(C);T=J(e,(C-1)//3,C);h=T*T%C;Ax=(T+h)*J(2,-1,C)%C;Ay=(T-h)*J(2,-1,C)%C;u=[J(e,(C-1)//24*A,C)for A in A(8)]
		for AP in(0,1):
			m=[[4*C-1]*8 if AP==0 else[P.randrange(4*C)for A in A(8)]for B in A(3)];F={}
			for M in A(8):
				for b in A(3):F[4096*(b+1)+8*M]=m[b][M]
				a=u[M];Az=a*a%C;F[16384+32*M]=a;F[16384+32*M+8]=O(a,C);F[16384+32*M+16]=Az;F[16384+32*M+24]=O(Az,C)
			S,F,AQ=A1(Av,{0:4096,1:8192,2:12288,3:16384,19:C,20:2*C,21:Ax,22:O(Ax,C),23:Ay,24:4160,25:O(Ay,C)},F);AA=H(AA,AQ)
			for M in A(8):
				v=[F[4096*(A+1)+8*M]for A in A(3)];a=u[M];AR,AS,AT=m[0][M]%C,m[1][M]*a%C,m[2][M]*a*a%C
				if any(not 0<=A<4*C for A in v)or[A%C for A in v]!=[(AR+AS+AT)%C,(AR+AS*T+AT*h)%C,(AR+AS*h+AT*T)%C]:AN+=1
	for C in k:
		e=AM(C);T=J(e,(C-1)//5,C);h=T*T%C;Y=h*T%C;A_=Y*T%C;f=(C+1)//2;N=f*f%C;w=(T-A_)*f%C;n=(h-Y)*f%C;AU=[-N%C,(T+A_-h-Y)*N%C,n,(w-n)%C,(-w-n)%C];u=[J(e,(C-1)//40*A,C)for A in A(8)]
		for AP in(0,1):
			m=[[4*C-1]*8 if AP==0 else[P.randrange(4*C)for A in A(8)]for B in A(5)];F={}
			for M in A(8):
				for b in A(5):F[4096*(b+1)+8*M]=m[b][M]
				a=u[M];AC=1
				for b in A(4):AC=AC*a%C;F[24576+64*M+16*b]=AC;F[24576+64*M+16*b+8]=O(AC,C)
			for(b,AD)in U(AU):F[32768+16*b]=AD;F[32768+16*b+8]=O(AD,C)
			S,F,AQ=A1(Aw,{0:4096,1:8192,2:12288,3:16384,4:20480,5:24576,19:C,20:2*C,21:32768,24:4160},F);AB=H(AB,AQ)
			for M in A(8):
				v=[F[4096*(A+1)+8*M]for A in A(5)];a=u[M];BB=[m[A][M]*J(a,A,C)%C for A in A(5)]
				if any(not 0<=A<4*C for A in v)or[A%C for A in v]!=[E(BB[A]*J(T,B*A,C)for A in A(5))%C for B in A(5)]:AO+=1
	o=AL(str(Au.Path(kp).with_name(_H)))
	def c(v_):v_&=I;return v_-(1<<64)if v_>=1<<63 else v_
	def g(vl,pr):B=pr;A=vl;A%=B;A=A-B if A>B//2 else A;return A&I,(A*(1<<64)+B//2)//B&I
	Q=0
	for C in i.NTT3_PRIMES+i.NTT2_52_PRIMES+j+k:
		e=AM(C);p=J(e,(C-1)//4,C);B0,B1=g(p,C);q=((1<<64)+C//2)//C;B2=-q&I;d=int(5.8*C);x=[P.randrange(C)for A in A(3)];BC,BD=g(x[0],C);BE,BF=g(-x[1],C);BG,BH=g(-x[2],C);AV=[[d if A>>B&1 else-d for A in A(16)]for B in A(4)];F={4096*B+8*C:AV[B][C]&I for B in A(4)for C in A(16)}|{20480+8*A:B&I for(A,B)in U((BE,BF,q,BC,BD,BG,BH,B0,B1))};S,S,Z=A1(o['r4_4clamp_hoist_tw_x16'],{20:0,21:4096,22:8192,23:12288,24:128,19:C,30:q,25:24576,26:24640,17:24704,27:20480},F);Q+=Z!=398
		for D in A(16):X=[c(F[4096*A+8*D])for A in A(4)];K=[AV[0][D]%C]+[AV[A+1][D]*x[A]%C for A in A(3)];Q+=H(abs(A)for A in X)>=36*C//10 or[A%C for A in X]!=[(K[0]+K[2]+K[1]+K[3])%C,(K[0]-K[2]+p*(K[1]-K[3]))%C,(K[0]+K[2]-K[1]-K[3])%C,(K[0]-K[2]-p*(K[1]-K[3]))%C]
		B3=[[c(F[4096*B+8*A])for A in A(16)]for B in A(4)];S,S,Z=A1(o['r4_noclamp_hoist_tw_x16'],{20:0,21:4096,22:8192,23:12288,24:128,19:C,25:24576,26:24640,17:24704,27:20480},F);Q+=Z!=366
		for D in A(16):X=[c(F[4096*A+8*D])for A in A(4)];K=[B3[0][D]%C]+[B3[A+1][D]*x[A]%C for A in A(3)];Q+=H(abs(A)for A in X)>=59*C//10 or[A%C for A in X]!=[(K[0]+K[2]+K[1]+K[3])%C,(K[0]-K[2]+p*(K[1]-K[3]))%C,(K[0]+K[2]-K[1]-K[3])%C,(K[0]-K[2]-p*(K[1]-K[3]))%C]
		B4=[P.randrange(-d,d)for A in A(16)];F={8*A:B4[A]&I for A in A(16)};S,S,Z=A1(o['r4_s0_signed_x4'],{0:0,1:128,19:C,20:q,21:B2,22:B0,23:B1},F);Q+=Z!=84
		for D in A(4):X=[c(F[8*(4*D+A)])for A in A(4)];R=B4[4*D:4*D+4];Q+=H(abs(A)for A in X)>=36*C//10 or[A%C for A in X]!=[(R[0]+R[2]+R[1]+R[3])%C,(R[0]-R[2]+p*(R[1]-R[3]))%C,(R[0]+R[2]-R[1]-R[3])%C,(R[0]-R[2]-p*(R[1]-R[3]))%C]
		y=[P.randrange(C)for A in A(8)];F={8*A:y[A]&I for A in A(8)};S,S,Z=A1(o['r2_s0_fwd_ls64'],{0:0,1:64},F);Q+=Z!=13
		for D in A(4):z,A0=c(F[16*D]),c(F[16*D+8]);Q+=(z-(y[2*D]+y[2*D+1]))%C!=0 or(A0-(y[2*D]-y[2*D+1]))%C!=0 or H(abs(z),abs(A0))>=2*C
		A2=[P.randrange(-d,d)for A in A(8)];F={8*A:A2[A]&I for A in A(8)};S,S,Z=A1(o['r2_s0_inv_ls64'],{0:0,1:64,19:C,28:q,29:B2},F);Q+=Z!=29
		for D in A(4):z,A0=c(F[16*D]),c(F[16*D+8]);Q+=(z-(A2[2*D]+A2[2*D+1]))%C!=0 or(A0-(A2[2*D]-A2[2*D+1]))%C!=0 or H(abs(z),abs(A0))>=3*C
		if(C-1)%3==0:
			Y=J(e,(C-1)//3,C);BI,BJ=(C-(C+1)//2)%C,(Y-Y*Y%C)*((C+1)//2)%C;BK,BL=g(BI,C);BM,BN=g(BJ,C);AE=[[P.randrange(-d,d)for A in A(4)]for B in A(3)];AW=[[P.randrange(C)for A in A(2)]for B in A(4)];F={}
			for D in A(4):
				for N in A(3):F[4096*N+8*D]=AE[N][D]&I
				for N in A(2):A3,A4=g(AW[D][N],C);F[16384+32*D+16*N]=A3;F[16384+32*D+16*N+8]=A4
			S,S,Z=A1(o['r3_shoup_signed'],{0:0,1:4096,2:8192,3:16384,24:32,19:C,20:q,21:BK,22:BL,23:BM,25:BN},F);Q+=Z!=120
			for D in A(4):X=[c(F[4096*A+8*D])for A in A(3)];K=[AE[0][D]%C,AE[1][D]*AW[D][0]%C,AE[2][D]*AW[D][1]%C];Q+=H(abs(A)for A in X)>=4*C or[A%C for A in X]!=[(K[0]+K[1]+K[2])%C,(K[0]+Y*K[1]+Y*Y*K[2])%C,(K[0]+Y*Y*K[1]+Y*K[2])%C]
		if(C-1)%5==0:
			r=J(e,(C-1)//5,C);B5,B6,B7=r*r%C,J(r,3,C),J(r,4,C);f=(C+1)//2;N=f*f%C;w=(r-B7)*f%C;n=(B5-B6)*f%C;AU=[-N%C,(r+B7-B5-B6)*N%C,n,(w-n)%C,(-w-n)%C];AX=[[P.randrange(-d,d)for A in A(4)]for B in A(5)];B8=[[P.randrange(C)for A in A(4)]for B in A(4)];F={}
			for D in A(4):
				for N in A(5):F[4096*N+8*D]=AX[N][D]&I
				for N in A(4):A3,A4=g(B8[D][N],C);F[24576+64*D+16*N]=A3;F[24576+64*D+16*N+8]=A4
			for(N,AD)in U(AU):A3,A4=g(AD,C);F[32768+16*N]=A3;F[32768+16*N+8]=A4
			S,S,Z=A1(o['r5_shoup_signed'],{0:0,1:4096,2:8192,3:12288,4:16384,5:24576,24:32,19:C,20:q,21:32768},F);Q+=Z!=268
			for D in A(4):X=[c(F[4096*A+8*D])for A in A(5)];K=[AX[0][D]%C]+[AX[A+1][D]*B8[D][A]%C for A in A(4)];Q+=H(abs(A)for A in X)>=58*C//10 or[A%C for A in X]!=[E(K[A]*J(r,B*A,C)for A in A(5))%C for B in A(5)]
	A6=A6 and AN==0 and AA==288 and AO==0 and AB==744 and Q==0 and t(s,0)==t(j,0)==t(k,0)==(0,0,0);return V(ok=Ah and Ai and A6 and Ao==Ap==Aq==Ar==As==At==0 and AK<=39.7 and Al<=44.2 and Am<=15e1 and An<=15e1,primes_ok=Ah,primes56_ok=Ai,ntt3_r35_ok=A6,signed_ntt_emu_errs=Q,ntt3_r3_bfly_errs=AN,ntt3_r3_bfly_ir=AA,ntt3_r5_bfly_errs=AO,ntt3_r5_bfly_ir=AB,prod_log2=G(B.log2(Ad*Ae*Af),4),prod56_log2=G(B.log2(Ag*AF*AG),4),r4_harvey4p_x8_insns=AH,r4_harvey1p_x8_insns=AI,bf_rate=G(AK,5),bf_cap=39.7,bf56_rate=G(Al,5),bf56_cap=44.2,pwise_u_insns=AJ,crt3_u_insns=Aj,crt3_u56_insns=Ak,lin_rate=G(Am,2),lin56_rate=G(An,2),lin_cap=15e1,bf_errs=Ao,pw_errs=Ap,conv_errs=Aq,bf56_errs=Ar,pw56_errs=As,conv56_errs=At)
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S[_K]else 1)
def verify_v70_bound_and_mont4(kp):
	Az='stp x6,x7,[sp,#336]';A_='.macro K_R4B';B0='.macro K_TOP';Af='.Lent_3';Ag='.Lpt_ok';v=0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001;C8=-J(v,-1,1<<64)&I;C9=[v>>64*A&I for A in A(4)];B1=AP(open(kp).read())
	def W(nm):
		C=f"{nm}:";D=B1.index(C);B=[]
		for A in B1[D+1:]:
			if A.startswith('.')and not A.startswith(_G):continue
			if A.endswith(':')and not A.startswith(_G):break
			B.append(A)
		return B
	CA=W('_desc_bound_q2_line8');C=random.Random(20261204);w=-1e9;A9=0
	def B2(Av,Bv,Cv,tv,x0,L_):
		nonlocal A9;I,E,F=A1(CA,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:4096},{});G=[Av*(x0+A)**2+Bv*(x0+A)+Cv<=tv for A in A(L_)]
		for B in A((L_+7)//8):
			H=E.get(4096+B,0);C=L(8,L_-8*B)
			for D in A(C):A9+=H>>C-1-D&1!=G[8*B+D]
		return F
	for x in(*A(1,33),*A(36,241,8)):w=H(w,B2(C.randint(1,10000),C.randint(-500000,500000),C.randint(0,1000000),C.randint(0,5000000),C.randint(-200,200),x)+3-.21875*x)
	Ah=_A
	for(B3,B4,B5,B6,Ai,x)in((1,0,117,117,-11,23),(1,0,0,117,-11,23),(1,0,0,0,0,200),(1,-200,10000,0,0,200),(1,-201,10100,0,0,200),(1,-201,10101,0,0,200),(1<<42,-(1<<46),1<<61,(1<<62)-1,0,16),(1<<40,0,(1<<62)-100,(1<<62)-1,-5,12),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+7,0,235),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+6,0,235)):
		w=H(w,B2(B3,B4,B5,B6,Ai,x)+3-.21875*x)
		if any(not 0<=B3*(Ai+A)**2+B4*(Ai+A)+B5<1<<63 for A in A(x))or not 0<=B6<1<<63:Ah=_D
	def y(p,q,lm):B='little';C=10;D=int.from_bytes(b''.join(A.to_bytes(C,B)for A in p),B);E=int.from_bytes(b''.join(A.to_bytes(C,B)for A in q),B);F=(D*E).to_bytes(C*(2*lm+1),B);return[int.from_bytes(F[C*A:C*A+C],B)for A in A(lm+1)]
	l=13689;A6=[1]+[0]*l
	for B7 in A(1,118):A6[B7*B7]=2
	Aj=y(A6,A6,l);B8=y(Aj,Aj,l);CB=y(B8,B8,l);B9=y(CB,y(Aj,A6,l),l);CC=y(B9,A6,l);BA=[0]*(l+1);BB=[0]*(l+1);z=BC=0
	for n in A(l+1):z+=B9[n];BC+=CC[n];BA[n]=z;BB[n]=BC
	BD=L((BB[A*A]-1)/(BA[A*A]+1)/A for A in A(2,118));U=lambda v,n,b=4096:{b+8*A:v>>64*A&I for A in A(n)};X=lambda W,n,b=4096:E(W.get(b+8*A,0)<<64*A for A in A(n));CD=W('_seg_mont4_cios');Ak=AA=0;CE=J(1<<256,-1,v)
	for CF in A(24):BE=C.randrange(v);BF=C.randrange(v);F={4096+8*A:BE>>64*A&I for A in A(4)}|{8192+8*A:BF>>64*A&I for A in A(4)}|{12288+8*A:C9[A]for A in A(4)};CF,F,Q=A1(CD,{0:4096,1:8192,2:12288,3:C8,4:16384},F);Ak+=E(F.get(16384+8*A,0)<<64*A for A in A(4))!=BE*BF*CE%v;AA=H(AA,Q)
	BG={A:W('_bareiss_vec_sub2x2'+(''if A==12 else f"_{A}"))for A in(1,2,4,5,6,8,9,10,12)};BH=0;AB={A:0 for A in BG}
	for d in A(24):
		Al=C.randrange(-(1<<78),1<<78);Am=[C.randrange(-(1<<78),1<<78)for A in A(12)];P=[C.randrange(-(1<<120),1<<120)for A in A(12)];F={}
		for f in A(12):F[4096+16*f]=P[f]&I;F[4096+16*f+8]=P[f]>>64&I;F[8192+16*f]=Am[f]&I;F[8192+16*f+8]=Am[f]>>64&I
		CG=[P[A]-Al*Am[A]&(1<<128)-1 for A in A(12)]
		for(n,CH)in BG.items():
			d,BI,CI=A1(CH,{0:4096,1:8192,2:Al&I,3:Al>>64&I},dict(F));AB[n]=H(AB[n],CI)
			for f in A(n):BH+=BI[4096+16*f]|BI[4096+16*f+8]<<64!=CG[f]
	CJ=W('_bareiss_div_knuth');AC=0;AD=_A
	def BJ(Nv,Lv,Uu,Dd):
		B=Uu;A=Dd;nonlocal AC,AD;C=B-A+1;E=17*C*A+68*C+8*B+8*A+60 if A>=2 else 19*C+8*B+68;D=U(Nv,B,4096)|U(Lv,A,8192);M,D,F=A1(CJ,{0:4096,1:8192,2:16384,3:B,4:A,5:24576},D);G=64-(Lv>>64*(A-1)&I).bit_length();H=X(D,C,16384);J=X(D,A,4096)>>G;K,L=divmod(Nv,Lv);AC+=(H!=K)+(J!=L)
		if F>E:AD=_D
	R=1<<64;An=R**4//2+R+1;BK=(An-R)*R**3
	for(g,h,p,m)in((BK,An,7,4),(BK>>17,An>>17,7,4),((R**2//2+1-1)*R+R-1,R**2//2+1,3,2),((R**3//2+R+1-R)*R**2,R**3//2+R+1,5,3),(R**3-1,1,3,1),(R**3-1,1<<63,3,1),(R**3-1,R-1,3,1)):BJ(g,h,p,m)
	for(p,m)in((2,1),(3,1),(2,2),(3,2),(4,2),(8,6),(9,7),(45,40),(62,58)):
		for O in A(6):h=1<<64*m-1|1<<64*(m-1)-1|1 if O==0 and m>=2 else C.randint(1<<64*(m-1),(1<<64*m)-1);g=L((1<<64*p)-1,(h<<64*(p-m))-1+(1<<64*p-2))if O==0 and m>=2 else C.getrandbits(64*p);BJ(g,h,p,m)
	CK=W('_bareiss_div_u3d2_inv');CL=W('_bareiss_div_u2d1_inv');Ao=AE=AF=0
	for O in A(200):
		if O==0:g,h=R**2//2*R+R-1,R**2//2+1
		elif O==1:g,h=R**3-1,R**2//2+1
		elif O==2:g,h=R**3-1,R+1
		elif O==3:g,h=R**3-1,R**2-1
		else:h=C.randint(1<<64,(1<<128)-1);g=C.getrandbits(192)
		T=64-(h>>64).bit_length();Ap=h<<T;CM,CN=Ap>>64,Ap&I;CO=((1<<192)-1)//Ap-(1<<64);j,d,Q=A1(CK,{0:g&I,1:g>>64&I,2:g>>128&I,19:CM,21:CN,20:CO,6:T,7:64-T},{});AE=H(AE,Q);Ao+=j[0]|j[1]<<64!=g//h
		if O<80:AG=1 if O==0 else R-1 if O==1 else(1<<63)+1 if O==2 else C.randint(1,R-1);Aq=C.getrandbits(128)if O>2 else R**2-1;z=64-AG.bit_length();A7=AG<<z;CP=((1<<128)-1)//A7-(1<<64);j,d,Q=A1(CL,{0:Aq&I,3:Aq>>64&I,2:AG,19:A7,20:CP,6:z,7:64-z},{});AF=H(AF,Q);Ao+=j[0]|j[1]<<64!=Aq//AG
	CQ=W('_bareiss_swap_u2d1');CR=W('_bareiss_swap_u3d1');CS=W('_bareiss_swap_u3d1g2');CT=W('_bareiss_swap_u3d2');CU=W('_bareiss_swap_u4d2');AH=AI=AJ=AK=BL=AL=BM=AM=0
	for O in A(40):
		T=0 if O<8 else 63 if O<16 else C.randint(0,63);V=(C.getrandbits(H(1,64-T))|1)&I;D=V<<T
		if D>=1<<64:V=V>>1|1;D=V<<T
		N=C.randint(-(D//2),D//2);M=C.randint(1,(1<<62)-1)|1
		while B.gcd(M,D)!=1:M+=2
		A8=N*N*J(D,-1,M)%M or M;Y=(D*A8-N*N)//M
		if 1<=Y<1<<64:
			S=C.randrange(-(1<<191),1<<191);Z=C.randrange(-(1<<190),1<<190);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=U(S,3,4096)|U(P,3,8192);d,F,Q=A1(CR,{0:4096,1:8192,2:N&I,3:M,4:Y,5:V,6:J(V,-1,1<<64),7:T},F);AJ=H(AJ,Q);AH+=(X(F,3,4096)!=a&(1<<192)-1)+(X(F,3,8192)!=b&(1<<192)-1)
			S=C.randrange(-(1<<127),1<<127);Z=C.randrange(-(1<<126),1<<126);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<127)<=P<1<<127 and-(1<<127)<=a<1<<127 and-(1<<127)<=b<1<<127:F=U(S,2,4096)|U(P,2,8192);d,F,Q=A1(CQ,{0:4096,1:8192,2:N&I,3:M,4:Y,5:V,6:J(V,-1,1<<64),7:T},F);AI=H(AI,Q);AH+=(X(F,2,4096)!=a&(1<<128)-1)+(X(F,2,8192)!=b&(1<<128)-1)
		BN=(1<<64)//D+1;BO=(1<<127)//D
		if BN<BO:
			AN=Y+D*C.randint(BN,BO);S=C.randrange(-(1<<120),1<<120);Z=C.randrange(-(1<<120),1<<120);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*AN-P*N)//D
			if 1<<64<=AN<1<<128 and-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=U(S,3,4096)|U(P,3,8192);d,F,Q=A1(CS,{0:4096,1:8192,2:N&I,3:M,4:AN&I,5:V,6:J(V,-1,1<<64),7:T,28:AN>>64&I},F);AK=H(AK,Q);AH+=(X(F,3,4096)!=a&(1<<192)-1)+(X(F,3,8192)!=b&(1<<192)-1)
	for O in A(60):
		T=0 if O<8 else 64 if O<16 else 63 if O<24 else 127 if O<32 else C.randint(0,126);V=C.getrandbits(H(1,128-T))|1;D=V<<T
		if D>=1<<128 or D<2:continue
		N=C.randint(-(D//2),D//2);M=C.randint(1,(1<<127)-1)|1
		while B.gcd(M,D)!=1:M+=2
		A8=N*N*J(D,-1,M)%M or M;Y=(D*A8-N*N)//M
		if 1<=Y<1<<128:
			BP,CV=V&I,V>>64&I;BQ={12288:N&I,12296:N>>64&I,12304:M&I,12312:M>>64&I,12320:Y&I,12328:Y>>64&I,12336:BP,12344:CV,12352:J(BP,-1,1<<64),12360:T};S=C.randrange(-(1<<191),1<<191);Z=C.randrange(-(1<<190),1<<190);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=U(S,3,4096)|U(P,3,8192)|BQ;d,F,Q=A1(CT,{0:4096,1:8192,2:12288},F);AL=H(AL,Q);BL+=(X(F,3,4096)!=a&(1<<192)-1)+(X(F,3,8192)!=b&(1<<192)-1)
			S=C.randrange(-(1<<255),1<<255);Z=C.randrange(-(1<<254),1<<254);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<255)<=P<1<<255 and-(1<<255)<=a<1<<255 and-(1<<255)<=b<1<<255:F=U(S,4,4096)|U(P,4,8192)|BQ;d,F,Q=A1(CU,{0:4096,1:8192,2:12288},F);AM=H(AM,Q);BM+=(X(F,4,4096)!=a&(1<<256)-1)+(X(F,4,8192)!=b&(1<<256)-1)
	CW=W('_exact_mac8x1');CX=W('_exact_mul16x1');CY=W('_exact_sq8');CZ=W('_exact_div1w');Ca=W('_bareiss_swap_u3d2f1');Cb=W('_bareiss_chk_sr_d1');Cc=W('_bareiss_chk_sr_d2');q=AO=AQ=AR=AS=AT=BR=BS=AU=BT=BU=AV=AW=0
	for O in A(32):
		BV=C.randrange(-(1<<514),1<<514);BW=C.randrange(-(1<<511),1<<511);BX=C.randrange(-(1<<22),1<<22);F=U(BV,9,4096)|U(BW,8,8192);d,F,Q=A1(CW,{0:4096,1:8192,2:BX&I},F);AO=H(AO,Q);q+=X(F,9,4096)!=BV+BW*BX&(1<<576)-1;BY=(1<<1024)-1 if O==0 else C.getrandbits(1024);BZ=1<<38 if O==0 else C.randint(0,1<<38);F=U(BY,16,4096);d,F,Q=A1(CX,{0:4096,1:BZ,2:8192},F);AQ=H(AQ,Q);q+=X(F,17,8192)!=BY*BZ;Ar=(1<<512)-1 if O==0 else 0 if O==1 else C.getrandbits(512);F=U(Ar,8,4096);d,F,Q=A1(CY,{0:4096,1:8192},F);AR=H(AR,Q);q+=X(F,16,8192)!=Ar*Ar
		for e in(8,16):
			o=1<<64*e-1|(1<<64*(e-1))-1 if O==0 else(1<<64*(e-1))+1 if O==1 else C.randint(1<<64*(e-1),(1<<64*e)-1);Ba=((1<<38)-1)*o+o-1 if O==0 else C.randint(0,1<<38)*o+C.randrange(o);Bb=64-(o>>64*(e-1)&I).bit_length();A7=o<<Bb>>64*(e-1)&I;Cd=((1<<128)-1)//A7-(1<<64);F=U(Ba,e+1,4096)|U(o,e,8192);j,F,Q=A1(CZ,{0:4096,1:8192,2:e,3:Bb,19:A7,20:Cd},F);Ce,Cf=divmod(Ba,o);q+=(j[0]!=Ce)+(X(F,e,4096)!=Cf);BR+=Q>12*e+40
			if e==8:AS=H(AS,Q)
			else:AT=H(AT,Q)
		A0=C.randint(1,I);As=[A0//2,A0//2+1,-(A0//2),-(A0//2)-1][O%4]if O<12 else C.randrange(-(1<<126),1<<126);j,d,Q=A1(Cb,{0:As&I,1:As>>64&I,2:A0},{});AV=H(AV,Q);q+=j[0]!=(1 if abs(2*As)<=A0 else 0);r=C.randint(1,(1<<128)-1);AX=[r//2,r//2+1,-(r//2),-(r//2)-1][O%4]if O<12 else C.randrange(-(1<<190),1<<190);j,d,Q=A1(Cc,{0:AX&I,1:AX>>64&I,2:AX>>128&I,3:r&I,4:r>>64&I},{});AW=H(AW,Q);q+=j[0]!=(1 if abs(2*AX)<=r else 0);T=0 if O<4 else 63 if O<8 else 64 if O<14 else 70 if O<20 else C.randint(0,75);V=C.getrandbits(H(1,L(80-T,63 if T>=64 else 80-T)))|1;D=V<<T;N=C.randint(-(D//2),D//2);M=C.randint(1,(1<<60)-1)|1
		while B.gcd(M,D)!=1:M+=2
		A8=N*N*J(D,-1,M)%M+(N*N//(D*M)+1)*M;Y=(D*A8-N*N)//M
		if 1<=Y<1<<120:
			AY=L(190,253-H(D.bit_length(),Y.bit_length()));S=C.randrange(-(1<<AY),1<<AY);Z=C.randrange(-(1<<AY-1),1<<AY-1);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=U(S,3,4096)|U(P,3,8192)|{12288:N&I,12296:N>>64&I,12304:M&I,12312:0,12320:Y&I,12328:Y>>64&I,12336:V&I,12344:V>>64&I,12352:J(V&I,-1,1<<64),12360:T};d,F,Q=A1(Ca,{0:4096,1:8192,2:12288},F);AU=H(AU,Q);BT+=T<64;BU+=T>=64;BS+=(X(F,3,4096)!=a&(1<<192)-1)+(X(F,3,8192)!=b&(1<<192)-1)
	import pt_verify as K;i=(Path(__file__).resolve().parent/_H).read_text();A2=K.AU(i[i.index(B0):i.index(A_)]+'\n'+i[i.index('K_TOP 4,832,64'):i.index(Az)]+'\nb .Lpt_ok\n',ext=('.Lexact_4','.Lexact_3','.Ltop_5',Ag),sink=0,lazy=(),dl=());k,AZ,Aa=1<<20,2<<20,3<<20;K.MEM.reg=[];K.MEM.pg={};K.MEM.add(k,k+131072);K.MEM.add(AZ,AZ+65536);K.MEM.add(Aa,Aa+8192);A3=lambda v:v-(1<<64)if v>=1<<63 else v;Ab=Ac=Ad=0
	for Cm in A(20):
		At=[C.randint(-40,40)for A in A(12)];A4=At[4];Bc=(A4<<32)+C.randint(-1000,1000);Bd,Be,Bf=100,C.randint(1,1<<30),1<<37;Bg,Bh=C.randint(-200<<32,200<<32),C.randint(-4<<32,4<<32);Bi,Bj,Bk=1<<28,1<<35,-(1<<35);Bl,Bm,Bn,Bo=C.getrandbits(60),C.getrandbits(60),C.getrandbits(48),C.getrandbits(48);Bp,Bq,Br=[[C.randint(-(1<<35),1<<35)for A in A(8)]for B in A(3)];K.MEM.wr(k,8,0);K.MEM.wr(k+8,8,Aa+4096)
		for Bs in A(-2048,2048):K.MEM.wr(Aa+4096+Bs,1,Bs%3)
		for Bt in A(5,12):K.MEM.wr(k+64+8*(Bt-4),8,At[Bt]&I)
		Ae=C.randrange(729);K.MEM.wr(k+3848,2,Ae)
		for Bu in A(3):K.MEM.wr(k+(6<<12)+(Bu<<11)+2*Ae,2,(Ae+17*Bu+5)%729)
		s,c=k+832,k+512
		for(t,u)in enumerate((Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk)):K.MEM.wr(s+8*t,8,u&I)
		K.MEM.wr(s+80,8,Bl&I);K.MEM.wr(s+88,8,Bm&I);K.MEM.wr(s+128,8,Bn&I);K.MEM.wr(s+136,8,Bo&I)
		for(t,u)in enumerate(Bp):K.MEM.wr(s+192+8*t,8,u&I)
		Bv,Bw,Bx,By,Bz=100,C.randint(1,1<<30),C.randint(-(1<<35),1<<35),C.randint(-(1<<35),1<<35),C.randint(-(1<<35),1<<35);K.MEM.wr(c,8,Bv);K.MEM.wr(c+8,8,Bw);K.MEM.wr(c+32,8,Bx&I);K.MEM.wr(c+56,8,By&I);K.MEM.wr(c+64,8,Bz&I)
		for(t,u)in enumerate(Bq):K.MEM.wr(c+192+8*t,8,u&I)
		for(t,u)in enumerate(Br):K.MEM.wr(c+256+8*t,8,u&I)
		B_=H(0,abs(Bc-(A4<<32))-Bd)>>13;Au=Bf-(B_*B_*Be>>64);Av=1<<34;K.MEM.wr(AZ+8*(Au*Bi>>64),8,Av)
		for Cg in A(len(K.R)):K.R[Cg]=0
		Aw=(16,AZ),(17,0x1717171717171717),(26,0x2626262626262626),(27,0x2727272727272727),(28,0x2828282828282828),(29,0x2929292929292929)
		for(Ch,Ci)in Aw:K.R[Ch]=Ci
		K.R[0]=A4&I;K.R[2]=Bc&I;K.R[30]=s;K.R[32]=k;A2.clear();Cj=A2.run('.Lent_4',stops=(Af,'.Ltop_4'));Ac=H(Ac,E(A2.hits));Ax=Bg-Bh*A4&I;Ay=A3(Ax);A5,C0=Ay+Bk-Av>>32,Ay+Bj+Av>>32;C1,C2,C3=[-E(B[A]*At[4+A]for A in A(8))&I for B in(Bp,Bq,Br)];Ab+=(Cj!=Af)+(A3(K.R[0])!=A5)+(A3(K.R[1])!=C0)+(K.R[2]!=Ax)+(K.R[30]!=c)+(K.MEM.rd(c+16,8)!=Au&I)+(K.MEM.rd(c+24,8)!=C1)+(K.MEM.rd(c+40,8)!=C2)+(K.MEM.rd(c+48,8)!=C3)+(K.MEM.rd(c+80,8)!=Bl+A4*Bn&I)+(K.MEM.rd(c+88,8)!=Bm+A4*Bo&I)+(K.MEM.rd(c+96,8)!=C0&I)+(K.MEM.rd(c+104,8)!=Ax)+(K.MEM.rd(k+3846,2)!=(Ae+17*(A5%3)+5)%729)+E(K.R[A]!=B for(A,B)in Aw);A2.clear();Ck=A2.run(Af,stops=(Ag,'.Ltop_3'));Ad=H(Ad,E(A2.hits)-1);C4=H(0,abs(Ay-(A5<<32))-Bv)>>13;Cl=Au-(C4*C4*Bw>>64);Ab+=(Ck!=Ag)+(K.R[6]!=Cl&I)+(K.R[2]!=A3(C1)-Bx*A5&I)+(K.R[7]!=A3(C2)-By*A5&I)+(K.R[4]!=A3(C3)-Bz*A5&I)+E(K.R[A]!=B for(A,B)in Aw)
	C5=i[i.index(B0):i.index(A_)]+'\n'+i[i.index('K_TOP 11,'):i.index(Az)];C6=not __import__('re').search('\\b[xw](17|18|26|27|28|29)\\b',C5)and not __import__('re').search('^\\s*(?:ldr|ldp|ld64b|mov|add|sub|mul|madd|msub|mneg)\\s+[xw]16\\b',C5,__import__('re').M);C7=BH==0 and all(AB[A]<=B for(A,B)in((1,10),(2,19),(4,28),(5,37),(6,46),(8,57),(9,66),(10,75),(12,86)))and AC==0 and AD and Ao==0 and AE<=49 and AF<=20 and AH==0 and 0<AI<=80 and 0<AJ<=116 and 0<AK<=126 and BL==0 and 0<AL<=180 and BM==0 and 0<AM<=236 and Ab==0 and Ac<=75 and Ad<=17 and C6 and q==0 and 0<AO<=52 and 0<AQ<=65 and 0<AR<=164 and 0<AS<=180 and 0<AT<=332 and BR>0 and BS==0 and 0<AU<=159 and BT>0 and BU>0 and 0<AV<=9 and 0<AW<=12;return{_K:bool(A9==0 and Ah and w<=148. and BD>=.7087 and Ak==0 and AA<=167 and C7),'desc_bound_q2_errs':A9,'desc_bound_q2_range63_ok':Ah,'desc_bound_prod_max_q':238,'desc_bound_max_ov':G(w,3),'theta_min_ratio':G(BD,5),'mont4_errs':Ak,'mont4_max_ir':AA,'bareiss_kernels_ok':C7,'bareiss_vec_sub2x2_ir':AB,'bareiss_div_knuth_ok':bool(AC==0 and AD),'bareiss_div_u3d2_inv_ir':AE,'bareiss_div_u2d1_inv_ir':AF,'bareiss_swap_u2d1_ir':AI,'bareiss_swap_u3d1_ir':AJ,'bareiss_swap_u3d1g2_ir':AK,'bareiss_swap_u3d2_ir':AL,'bareiss_swap_u4d2_ir':AM,'fp_body4_ir':Ac,'fp_body3_pt_ir':Ad,'fp_body43_errs':Ab,'fp_pinned_regs_preserved_ok':C6,'exact_node_kernels_ir':(AO,AQ,AR,AS,AT),'bareiss_swap_u3d2f1_ir':AU,'bareiss_chk_sr_ir':(AV,AW)}
def verify_boot_gate_knapsack_sg(desc,desc_data,gates_fn):
	AH='phi_dag_one';AI='w_dag_one';w='c_det_one_wc';x=desc_data;k='phi_dag_one_wc';l='w_dag_one_wc';C=desc;from itertools import combinations_with_replacement as Ad;c=C['boot_knap'];AV=c['params'];S=[A4(A)for A in c['rows']];AJ,AW,d,_=x['boot'];AX,m=x['ea'];AK=x['plan59'];Z=F(L(A[0]for A in AK));y=(AJ-Z)/96.;n=Z+AX*y;a=Z+AW*y;U=F(AJ);AL=AV==V(LB=Z,x_ea=n,nA=a,nB=U,kA=d,tau=m)and C['lb']==Z;AM=S==sorted((A[0],A[1])for A in AK if A[2]=='g')and S[0][0]==Z and W(S[A][1]==S[A+1][0]for A in A(N(S)-1))and S[-1][1]>=U;o=lambda vs,lm:H([B for((A,C),B)in zip(S,vs)if A<lm-1e-09]+[_B]);z=lambda vs:d*o(vs,a)+o(vs,U);A0,A1,AN=c['w_vals'],c['phi_vals'],c['c_vals'];AO=abs(C[l]-z(A0)-C.get('bbw',_B))<=1e-12*H(_C,C[l])and abs(C[k]-z(A1)-C.get('bbp',_B))<=1e-12*H(_C,C[k])and abs(C[w]-z(AN)-C.get('bbc',_B))<=1e-12*H(_C,C[w])
	def g(rs,cf,vs,vl,xe_,na_,nb_,k_,t1_,fl,gs=()):
		G=na_;I=cf;C=(lambda z:B.floor(2*z))if fl else F;J=[rs[A]for A in I['A']];A=rs[I[_E]]if I[_E]is not D else D;K=N(J)<=k_ and W(A<G for(A,B)in J)and(A is D or A[1]>G and A[0]<nb_)and E(0 if A<xe_ else C(A)for(A,B)in J)+(C(H(A[0],G))if A else 0)<=C(t1_)
		for(L,M)in gs:K&=E(0 if A<L else C(A)for(A,B)in J)+(0 if not A or H(A[0],G)<L else C(H(A[0],G)))<=C(M)
		return K and E(Fr(vs[A])for A in I['A'])+(Fr(vs[I[_E]])if A else 0)==vl
	def b(rs,vs,xe_,na_,nb_,k_,t1_,fl,gs=()):
		M=na_;T=[Fr(A)for A in vs];I=1
		for U in T:I=I*U.denominator//B.gcd(I,U.denominator)
		V=[R(A*I)for A in T];O=(lambda z:B.floor(2*z))if fl else F;X=lambda a,lo:0 if a<lo else O(a);P=[xe_]+[A for(A,B)in gs];Q=[O(t1_)]+[O(A)for(B,A)in gs];C=N(P);L={}
		for((J,g),K)in zip(rs,V):
			if J<M:
				D=A4(X(J,A)for A in P)
				if D not in L or K>L[D]:L[D]=K
		S=sorted(L.items());G={}
		for((J,e),K)in zip(rs,V):
			if e>M and J<nb_:
				D=A4(X(H(J,M),A)for A in P)
				if D not in G or K>G[D]:G[D]=K
		G[A4([0]*C)]=H(G.get(A4([0]*C),0),0);Y=j(G.items());E=0;Z=N(S)
		if C==1:
			a=Q[0];f=[(A[0],B)for(A,B)in S];b=[(A[0],B)for(A,B)in Y];b.sort()
			def c(idx,rem,w0,yv):
				nonlocal E
				for(F,B)in b:
					if w0+F>a:break
					if yv+B>E:E=yv+B
				if rem==0:return
				for C in A(idx,Z):
					D,G=f[C]
					if w0+D>a:break
					c(C,rem-1,w0+D,yv+G)
			c(0,k_,0,0)
		else:
			def d(idx,rem,sm,yv):
				nonlocal E
				for(G,B)in Y:
					if yv+B>E and W(sm[A]+G[A]<=Q[A]for A in A(C)):E=yv+B
				if rem==0:return
				for D in A(idx,Z):
					H,I=S[D];F=[sm[A]+H[A]for A in A(C)]
					if W(F[A]<=Q[A]for A in A(C)):d(D,rem-1,F,yv+I)
			d(0,k_,[0]*C,0)
		return Fr(E,I)
	A2=gates_fn(Z,y);A3=A5=A6=_A;AP={}
	for(AY,p,AQ,q,A7)in(('w',A0,C[AI],C[l],C.get('bbw',_B)),('phi',A1,C[AH],C[k],C.get('bbp',_B)),('c_det',AN,C['c_det_one'],C[w],C.get('bbc',_B))):I,T=boot_gate_knapsack_sg(S,p,Z,n,a,U,d,m,A2);A8=F(I);AZ=B.nextafter(A8,B.inf)if Fr(A8)<I else A8;A3&=abs(AQ-((L(AZ,q-A7)if c['on']else q-A7)+A7))<=1e-12*H(_C,abs(AQ));A5&=g(S,T,p,I,n,a,U,d,m,_A,A2);A6&=I<=Fr(d)*Fr(o(p,a))+Fr(o(p,U));AP[AY]=V(bound=F(I),worst_row=q,ratio=F(I)/q,A_rows=[S[A]for A in sorted(T['A'])],B_row=S[T[_E]]if T[_E]is not D else D)
	_ac=L(160,R(a)-10);A9=[A for A in A(N(S))if S[A][0]>=_ac];AR=[S[A]for A in A9];X=[(5*A,5*A+5)for A in A(7)];e=[4.,2e1,7.,3e1,1e2,3.,4e1];AS=[(AR,[A0[A]for A in A9],_ac+.5,a,U,4,4*_ac+20),(AR,[A1[A]for A in A9],_ac+.5,a,U,4,4*_ac-60),(X,[4.,_C,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(X,[4.,_C,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(X,e,5.,2e1,3e1,3,41),(X,e,5.,2e1,3e1,3,33),(X,[.25]*7,3.,18.,3e1,3,41)];r=s=AA=_A
	for(M,P,K,G,J,O,Q)in AS:I,T=boot_gate_knapsack_sg(M,P,M[0][0],K,G,J,O,Q);r&=I==b(M,P,K,G,J,O,Q,_A)and I>=b(M,P,K,G,J,O,Q,_D);s&=g(M,T,P,I,K,G,J,O,Q,_A);AA&=I<boot_gate_knapsack_sg(M,P,M[0][0],K,G,J,O,O*G+J)[0]or P[0]==.25
	for t in(((1e1,33.),(15.,25.)),((12.,35.),(18.,22.)),((15.,2e1),),((7.,38.),(1e1,33.),(13.,28.),(16.,22.),(19.,18.))):I,T=boot_gate_knapsack_sg(X,e,_B,5.,2e1,3e1,3,41,t);r&=I==b(X,e,5.,2e1,3e1,3,41,_A,t)and I>=b(X,e,5.,2e1,3e1,3,41,_D,t);s&=g(X,T,e,I,5.,2e1,3e1,3,41,_A,t)
	h=48;AB=[20261126]
	def Y(n):AB[0]=AB[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(AB[0]>>33)%n
	def AC(bd,a,z_,q):
		A=[A for A in bd if a<=A<=z_]
		if A and Y(2):return A[Y(N(A))]
		C=B.ceil(a*q);return(C+Y(B.floor(z_*q)-C+1))/q
	i=_A;AD=AE=AF=0
	for Aa in A(h):
		AT=[1+Y(4)for A in A(5+Y(4))];AG=[0]
		for Ab in AT:AG.append(AG[-1]+Ab)
		f=[A/2. for A in AG];M=[(f[A],f[A+1])for A in A(N(AT))];AU=f[-1];J=AC(f,AU/2.+.5,AU,2);G=AC(f,.5,J-.5,2);K=AC(f,_B,G,4);O=1+Y(3);Q=(1+Y(R(O*G+J)))/2.;P=[(Y(9)if Y(5)else 0)/4. for A in M];I,T=boot_gate_knapsack_sg(M,P,_B,K,G,J,O,Q);i&=I==b(M,P,K,G,J,O,Q,_A)and I>=b(M,P,K,G,J,O,Q,_D)and g(M,T,P,I,K,G,J,O,Q,_A);AD+=I<boot_gate_knapsack_sg(M,P,_B,K,G,J,O,O*G+J)[0];AE+=T[_E]is not D;AF+=any(A%1!=0 for A in(K,G,J,Q))
		if Aa<16 and G-K>=2.:u=A4((K+(A+1)*(G-K)/5.,Q*(_C-.12*(A+1)))for A in A(4));v,Ac=boot_gate_knapsack_sg(M,P,_B,K,G,J,O,Q,u);i&=v==b(M,P,K,G,J,O,Q,_A,u)and v>=b(M,P,K,G,J,O,Q,_D,u)and g(M,Ac,P,v,K,G,J,O,Q,_A,u)and v<=I
	i&=AD>=h//3 and AE>=h//4 and AF>=h//4;return V(ok=bool(AL and AM and AO and A3 and A5 and A6 and r and s and AA and i),params_from_stored_data_ok=AL,rows_tile_ok=AM,worst_row_rederived_ok=AO,dp_reproduces_exported_ok=A3,argmax_certificate_ok=A5,bound_le_worst_row_exact_ok=A6,equals_exhaustive_enumeration_ok=r,reduced_argmax_certificates_ok=s,reduced_budgets_bind_ok=AA,random_instances_ok=i,random_instances=h,random_budget_binding=AD,random_with_B_child=AE,random_fractional_edges=AF,reduced_instances=N(AS),knap_on=c['on'],gate_binds=C[AI]<C[l]and C[AH]<C[k],bounds=AP,tau=m,kA=d,x_ea=n,nA=a,nB=U,n_gates=1+N(A2))
_D6C={};_DB1C={}
def _d6_tabs(rm=117):
	C=rm
	if C in _D6C:return _D6C[C]
	D=C*C;B=[0]*(D+1);B[0]=1
	for J in A(1,C+1):B[J*J]=2
	def E(a,b):
		A=[0]*(D+1);E=[(B,A)for(B,A)in enumerate(a)if A];F=[(B,A)for(B,A)in enumerate(b)if A]
		for(B,G)in E:
			H=D-B
			for(C,I)in F:
				if C>H:break
				A[B+C]+=G*I
		return A
	N=E(B,B);O=E(N,B);P=E(O,B);K=E(P,B);G=E(K,B);H=[0]*(D+1);I=[0]*(D+1);L=M=0
	for F in A(D+1):L+=G[F];H[F]=L;M+=K[F];I[F]=M
	_D6C[C]=G,H,I;return G,H,I
def _sm8(n):return 49*(n//8)+11*(n%8)+7 if n>0 else 0
def _ad8(n):return 23*(n//8)+8*(n%8)+8 if n>0 else 0
def _dv8(u,d):A=H(1,u-d+1);return A*(_sm8(d)+_ad8(d)+68)+8*u+8*d+60
def _exdv8(u,d):return L(_dv8(u,d),_hens2x8(H(1,u-d+1),d)+8*(u+d)+60)
def _sw8(U,D):return L(44*U*D,4*D*(_sm8(U)+6)+2*E(_sm8(L(D,U-A))+8 for A in A(U))+8*(U+D)+60)
def _lv8(D):return L(15*D*D,D*(_sm8(D)+6)+2*(E(_sm8(D-1-A)+16 for A in A(H(0,D-1)))+8*D+20)+6*D+20)
def verify_bareiss_ls64(kvp=_F):
	Q=AL(kvp or str(Path(__file__).resolve().parent/_H));R=random.Random(20261206);F=0;Y={}
	for B in(1,2,7,8,9,11,16,24,58):
		S=T=U=0;G=(1<<64*B)-1;Z=lambda v,b:{b+8*A:v>>64*A&I for A in A(B)};W=lambda m,b:E((m[b+8*A]&I)<<64*A for A in A(B))
		for L in A(6):M,N,O=(I,G,0)if L==0 else(I,G,G)if L==1 else(0,G,G)if L==2 else(R.getrandbits(64),R.getrandbits(64*B),R.getrandbits(64*B));D,P=4096+8*(L%8),16384;X=Z(O,D)|Z(N,P);J,K,C=A1(Q[_N],{25:D,26:P,27:B,12:M},V(X));S=H(S,C);F+=(W(K,D)-(J[0]<<64*B)!=O-M*N)+(C!=_sm8(B));J,K,C=A1(Q[_O],{25:D,26:P,27:B},V(X));T=H(T,C);F+=(W(K,D)+(J[0]<<64*B)!=O+N)+(C!=_ad8(B));J,K,C=A1(Q[_P],{25:D,26:P,27:B,12:M},V(X));U=H(U,C);F+=(W(K,D)+(J[0]<<64*B)!=O+M*N)+(C!=_sm8(B))
		Y[str(B)]=[S,T,U]
	return V(ok=bool(F==0),errs=F,exact_ir_by_n=Y)
def desc_b1_6d6d_cost(R_,J_,U_R,sh,sc,zr,q2,cy,cl,cb,ch,daf,K=64):
	L=R_,J_,sh,sc,zr,q2,cl,cb,ch,K
	if L in _DB1C:return _DB1C[L]
	c,T,M=_d6_tabs();C=R_*R_;U=.21875+148./(.7087*R_)if q2 else cy;d=2.*B.log(J_/8.)*sh+sc+zr+U;F=sorted({R(G(C*(A+1)/K))for A in A(K)})
	if F[-1]!=C:F.append(C)
	V=-1;W=X=0
	for I in F:W+=E(c[A]for A in A(C-I,C-V))*T[I];X+=2*M[I];V=I
	O=.5*W/U_R;P=T[C];Y=.5*P+_C;J=d,8,_C,_B,0
	for D in A(12,40):
		if D>=J_:break
		Z=2.*2.**daf(D);a=2.52*2.**(2*D)/(2.*D*B.log(2.));Q=8.*P*Z+16.*a
		if Q>2.**90:continue
		S=H(1,B.ceil(Q/2.**58))
		if S>1<<27:continue
		b=(2.*B.log(D/8.)+.01)*(O*ch*1.004)+2.*B.log(J_/D)*sh+O*(sc+zr)+U+(Z*(2.*cl*P+28.*(X+M[C])+(cb+16.)*Y+28.*M[C])+16.*(N(F)+1)*a+128.*S*Y)/U_R
		if b<J[0]:J=b,D,O,B.log2(Q),S
	_DB1C[L]=J;return J
def verify_desc_b1_6d6d(M,D_):
	I=D_;d={R(A):B for(A,B)in M.load_data()['descent']['cells'].items()};w,x,A7=_d6_tabs();U=_A;P=_B;Q=0;e={}
	for D in A(2,118):
		C=D*D;U&=(E(w[A]*x[C-A]for A in A(C+1))-1)//2==d[D];y,z,A0,f,g=desc_b1_6d6d_cost(D,59.,d[D],I.SIEVE_HIT,I.SCAN,I.ZERO,I.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,I.DA);P=H(P,f);Q=H(Q,g)
		if D in(35,58,67,80,103,117):e[str(D)]=V(cost=G(y,3),p1=z,ov=G(A0,4),stor_log2=G(f,2),lnodes=g)
	def A1(r2):
		D=[]
		def E(i,rm,cu):
			if i==6:D.append((r2-rm,A4(cu)));return
			F=B.isqrt(rm)
			for C in A(-F,F+1):E(i+1,rm-C*C,cu+[C])
		E(0,r2,[]);return D
	h=lambda v:next((A>0 for A in v if A),_D);W=_A;i=0;j=(0,)*6
	for(k,A2)in((2,(4,)),(3,(4,8))):
		C=k*k;X=A1(C);l=[(A,B)for(A,B)in X if A>0 and h(B)];m=[A for(B,A)in X if B>0 and h(A)]
		for(J,n)in((257,(1,3,5,7,11,13,17,19,23,29,31,37)),(263,(0,0,0,0,0,0,2,5,7,11,13,17)),(509,(11,22,33,44,55,66,77,88,99,111,123,135))):
			o,Y=n[:6],n[6:];Z={(j,A)for A in m if E(A*B for(A,B)in zip(Y,A))%J==0};S=sorted((B,A,E(A*B for(A,B)in zip(Y,A))%J)for(B,A)in X)
			for(T,K)in l:
				A3=-E(A*B for(A,B)in zip(o,K))%J
				for(L,O,a)in S:
					if L>C-T:break
					if a==A3:Z.add((K,O))
			for p in A2:
				b=sorted({R(G(C*(A+1)/p))for A in A(p)})
				if b[-1]!=C:b.append(C)
				q={(j,A)for A in m if E(A*B for(A,B)in zip(Y,A))%J==0};r=0;s=-1;t={};F=0;A5=N(S)
				for c in b:
					while F<A5 and S[F][0]<=c:L,O,a=S[F];t.setdefault(a,[]).append((F,L,O));F+=1
					for(T,K)in l:
						if C-c<=T<=C-s-1:
							for(A6,L,O)in t.get(-E(A*B for(A,B)in zip(o,K))%J,()):
								r+=A6>=F
								if T+L<=C:q.add((K,O))
					s=c
				W&=Z==q and r==0;i+=N(Z)
		u=verify_bareiss_ls64();v=verify_ntt_r8_tiers();return V(ok=bool(U and W and u[_K]and v[_K]and P<=8e1 and Q<1<<27),mode='inc_k64_2pass_prefix_bucket',exact_116_radii_id_ok=U,live_12d_halfball_sieve_ok=W,live_hits_checked=i,max_stor_log2=G(P,2),max_lnodes=Q,bareiss_ls64=u,ntt_r8_tiers=v,samples=e)
def verify_ntt_r8_tiers(kvp=None):
	j='h55';c='s48';import model_bn254_v6 as N;F=1<<64;k,l='r8_clamp_hoist_tw_x16','r8_noclamp_hoist_tw_x16';d=AL(kvp or str(Path(__file__).resolve().parent/_L));T=E(not A.endswith(':')for A in d[k]);X=E(not A.endswith(':')for A in d[l]);O=69*(1<<55)+1,57*(1<<55)+1,54*(1<<55)+1;M=1695*(1<<48)+1,1605*(1<<48)+1,1485*(1<<48)+1;m=W(N._isp(A)and(A-1)%(3<<55)==0 for A in O)and O[0]*O[1]*O[2]>(3<<53)*I*I;n=W(N._isp(A)and(A-1)%(15<<48)==0 for A in M)and M[0]*M[1]*M[2]>(1<<47)*I*I
	def A0(p):
		K=abs((F+p//2)//p-F/p);L=_J
		for S in A(30):B=L*p/F;G,I,M,C=_J+K*B,-K*B,_J+.5*B,-.5*B;Q,R,D,J,P=G-C,I-M,G+M,I+C,M-C;E=_J+.5*H(abs(2*M),abs(2*C))*p/F;L=H(abs(Q+P),abs(R-P),abs(D+E),abs(J+1-E),abs(D-1+E),abs(J-E))
		B=L*p/F;G,I,N,O=_J+K*B,-K*B,_J+.5*B,-.5*B;E=_J+.5*H(abs(2*N),abs(2*O))*p/F;D=_J+.5*(N-O)*p/F;J,C=G+E,I+1-E;return L,H(abs(G+2*N),abs(I+2*O),abs(J+D),abs(C+1-D),abs(J-1+D),abs(C-D))
	def o(p,sq):
		f=abs((F+p//2)//p-F/p);C=-.5,.5;J=.0;E=lambda a,b:(a[0]+b[0],a[1]+b[1]);D=lambda a,b:(a[0]-b[1],a[1]-b[0]);B=lambda a,f=.5:(-f*H(abs(a[0]),abs(a[1]))*p/F,_J+f*H(abs(a[0]),abs(a[1]))*p/F)
		for g in A(25):
			for h in sq:
				Z,a=B(C,f)if h else C,B(C);K,M=D(Z,a),E(Z,a);N,b=D(B(C),B(C)),E(B(C),B(C));c=B(b);O,P,Q,R=E(K,N),D(K,N),E(M,c),D(M,c);S,G=D(B(C),B(C)),E(B(C),B(C));T,I=D(B(C),B(C)),E(B(C),B(C));U,V=E(S,T),B(D(S,T));d,e=B(D(G,I)),B(E(G,I));W,X=D(e,d),E(e,d);Y=[E(O,U),E(Q,W),E(P,V),E(R,X),D(O,U),D(Q,W),D(P,V),D(R,X)];C=L(A[0]for A in Y),H(A[1]for A in Y)
				if g==24:J=H(J,H(H(abs(A[0]),abs(A[1]))for A in Y+[K,M,N,b,O,Q,P,R,U,W,V,X,D(S,T),D(G,I),E(G,I)]))
		return J
	p=W(H(A0(A))*A<1<<63 for A in O)and W(o(A,(1,))*A<1<<63 for A in N.NTT3_PRIMES+N.NTT2_52_PRIMES)and W(o(A,(1,0,0))*A<1<<63 for A in M);e,q,r,f,s,g,A2,A3,A4=23.625,21.825,28.125,27.5625,28.125,3582./128.,3294./128.,9.*T/384.,9.*X/384.
	def h(lo,hi,md):
		C=.0
		for B in A(lo,hi+1):
			if md==j:D=2*e+2*f+(B-4)*g if B%2==0 else q+2*r+2*s+(B-5)*g
			else:F=(B-4)%3;G=(B-4-F)//3;D,I=(2*e+2*f,1)if F==0 else(q+2*r+2*s,0)if F==1 else(2*e+2*f+2*(A2 if md==c else g),2 if md==c else 0);D+=E(3*(A3 if md=='m53'or(A+I)%3==0 else A4)for A in A(G))
			C=H(C,D/B)
		return C
	t,u,v=h(14,48,c),h(14,53,'m53'),h(52,55,j);A5=lambda v:(v&I)-F if v&I>=1<<63 else v&I;w=random.Random(20261207);Y=0
	for(A6,A7)in((N.NTT3_PRIMES[:1],(1,)),(M[:1],(1,0,0))):
		for B in A6:
			P=J(AM(B),(B-1)//8,B);x=P*P%B;y=(P+J(P,B-2,B))*((B+1)//2)%B;A8=x*y%B;A9=(F+B//2)//B;D,K,Z,a=128,65536,4096,16384;Q=[[w.randrange(-R(4.*B),R(4.*B))for A in A(16)]for C in A(8)]
			for i in A7:
				C=[w.randrange(B)for A in A(7)];AA=[[E(([Q[0][D]%B]+[Q[A][D]*C[A-1]%B for A in A(1,8)])[E]*J(P,F*E,B)for E in A(8))%B for D in A(16)]for F in A(8)];b={K+B*D+8*C:Q[B][C]&I for B in A(8)for C in A(16)}
				for(z,S)in U((-C[3],C[1],-C[5],x,C[0],-C[4],C[2],-C[6],-y,A8)):S%=B;S-=B*(S>B//2);b[Z+16*z],b[Z+16*z+8]=S&I,(S*F+B//2)//B&I
				b[Z+160]=K+D;_,AB,AC=A1(d[k if i else l],{19:B,20:K,21:K+2*D,22:K+D,23:K+3*D,24:4*D,25:a+64,26:a+128,27:Z,30:A9 if i else a+192,31:a},b);Y+=AC!=(T if i else X);Q=[[A5(AB[K+B*D+8*A])for A in A(16)]for B in A(8)];Y+=E(Q[C][D]%B!=AA[C][D]for C in A(8)for D in A(16))
	return V(ok=bool(m and n and p and Y==0 and T==1123 and X==1087 and t<=26.2 and u<=26.52 and v<=27.9),p55_ok=m,p48_ok=n,analytic_ok=p,emu_errs=Y,r8_cl_insns=T,r8_nc_insns=X,rate48=G(t,4),rate53=G(u,4),rate55=G(v,4))
def _sm8(n):return 47*(n//8)+11*(n%8)+7 if n>0 else 0
def _sm2x8(n):return 85*(n//8)+17*(n%8)+9 if n>0 else 0
def _ad8(n):return 17*(n//8)+8*(n%8)+8 if n>0 else 0
def _mul2x8(U,D):return D//2*(_sm2x8(U)+10)+D%2*(_sm8(U)+6)
def _hens2x8(U,D):return E(_sm2x8(L(D,U-A))+28 for A in A(0,U-1,2))+(_sm8(L(D,1))+12 if U%2 else 0)+40
def _sq2x8(D):return E(_sm2x8(2*A)+28 for A in A(1,D//2))+(_sm8(D-1)+16 if D%2 else 0)+12*D+30
def _dv8(u,d):A=H(1,u-d+1);return A*(_sm8(d)+_ad8(d)+68)+8*u+8*d+60 if d>=2 else 19*A+8*u+68
def _exdv8(u,d):return L(_dv8(u,d),_hens2x8(H(1,u-d+1),d)+8*(u+d)+60)
def _sw8(U,D):return L(44*U*D,4*_mul2x8(U,D)+2*_hens2x8(U,D)+8*(U+D)+60)
def _lv8(D):return L(15*D*D,_mul2x8(D,D)+2*_sq2x8(D)+6*D+20)
def verify_bareiss_ls64(kvp=None):
	Q=AL(kvp or str(Path(__file__).resolve().parent/_M));R=random.Random(20261207);N=0;a={}
	for B in(1,2,7,8,9,16,24,58):
		U=W=X=Y=0;P=(1<<64*B)-1;F=lambda v,b:{b+8*A:v>>64*A&I for A in A(B)};S=lambda m,b:E((m[b+8*A]&I)<<64*A for A in A(B))
		for T in A(4):O,b,G,J=(I,I,P,0)if T==0 else(I,I,P,P)if T==1 else(0,0,P,P)if T==2 else(R.getrandbits(64),R.getrandbits(64),R.getrandbits(64*B),R.getrandbits(64*B));D,Z,K=4096+8*(T%8),4096,16384;L,M,C=A1(Q[_N],{25:D,26:K,27:B,12:O},F(J,D)|F(G,K));U=H(U,C);N+=(S(M,D)-(L[0]<<64*B)!=J-O*G)+(C!=_sm8(B));L,M,C=A1(Q[_O],{25:Z,26:K,27:B},F(J,Z)|F(G,K));W=H(W,C);N+=(S(M,Z)+(L[0]<<64*B)!=J+G)+(C!=_ad8(B));L,M,C=A1(Q[_P],{25:D,26:K,27:B,12:O},F(J,D)|F(G,K));X=H(X,C);N+=(S(M,D)+(L[0]<<64*B)!=J+O*G)+(C!=_sm8(B));L,M,C=A1(Q['bareiss_addmul2x8_ls64'],{25:D,26:K,27:B,12:O,13:b},F(J,D)|F(G,K));Y=H(Y,C);N+=(S(M,D)+(L[0]+(L[1]<<64)<<64*B)!=J+(O+(b<<64))*G)+(C!=_sm2x8(B))
		a[str(B)]=[U,W,X,Y]
	return V(ok=bool(N==0),errs=N,exact_ir_by_n=a)