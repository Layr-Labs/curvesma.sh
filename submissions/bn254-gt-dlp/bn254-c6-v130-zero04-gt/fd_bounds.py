_M='12+7A+4sqrt(A)';_L='little';_K='ok';_J='inc_k64_2pass_prefix_bucket';_I='descent';_H='//@end';_G='kernels_v32.s';_F='.L';_E='B';_D=False;_C=1.;_B=.0;_A=True;A4=tuple;k=_C;j=list;W=all;V=dict;U=enumerate;J=pow;O=_B;T='r2_0_max_log2';R=int;A2='eps';M='WR';K='D1';N=len;L=min;D=None;G=round;F=float;E=sum;H=max;A=range;import math as B,random,sys,time;from operator import mul as _omul;from fractions import Fraction as Fr;import stor_bound as A5;o=1<<32;q=1<<38;I=(1<<64)-1;C=Fr(753729000)*Fr(11,16)**11;A6=R(2.**46.33)+2;A7=Fr(15,16)-Fr(1,4);t=C/A6;AG=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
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
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];P=Fr(11,16);y=1960
def AH(M):
	M=[[Fr(A)for A in A]for A in M];D=Fr(1)
	for B in A(N(M)):
		D*=M[B][B]
		for C in A(B+1,N(M)):E=M[C][B]/M[B][B];M[C]=[A-E*B for(A,B)in zip(M[C],M[B])]
	return D
def _v_g6_min():
	D=[[Fr(G6[A][B])for B in range(6)]for A in range(6)];F=[Fr(0)]*6;G=[[Fr(1 if A==B else 0)for B in range(6)]for A in range(6)]
	for A in range(6):
		F[A]=D[A][A]
		for C in range(A+1,6):G[A][C]=D[A][C]/F[A]
		for C in range(A+1,6):
			for H in range(C,6):D[C][H]-=F[A]*G[A][C]*G[A][H];D[H][C]=D[C][H]
	K=[Fr(753729)];I=[]
	def J(i,r,x):
		if i<0:
			if any(x):I.append(E(x[A]*G6[A][B]*x[B]for A in range(6)for B in range(6)))
			return
		A=E(G[i][A]*x[A]for A in range(i+1,6));C=r/F[i];D=B.isqrt(C.numerator//C.denominator)+2
		for H in range(B.floor(-A)-D,B.ceil(-A)+D+1):
			K=F[i]*(H+A)**2
			if K<=r:x[i]=H;J(i-1,r-K,x)
	J(5,K[0],[0]*6);return len(I)==2 and L(I)==753729
def bsg_wc(L_,D_,z_,sb=1):C=D_;A=L_;B=A+z_+sb;E=H(0,L(A,B-C));J=A-E;I=E*C+J*(2*B-E-A+1)//2;F=C-z_;D=H(0,A-1);G=H(0,L(D,A-F));K=D-G;M=G*F+K*(2*A-G-D+1)//2;N=7*E;O=7*(3*A+H(0,B-C));P=7*(3*A+H(0,A-F));Q=5*(B//2)+5+(B&1)+1+16*A+6*I+14*A+N+2+15*A+6*I+14*A+O+41+12*H(0,B-A)+6*H(0,B-C)+(8*A+10 if sb else 4*A+7 if z_>0 else 6)+2+7*A+12*D+6*M+14*D+P+6;return 13+2*Q+6*(A//2)+7+2*(A&1)
def bsg_wc_allz(L_,D_):return H(bsg_wc(L_,D_,A,1)for A in range(D_))
def e():
	I=Fr(1<<138)*Fr(1764)**6*Fr(1000)**6*AH(G6)**2;J=Fr(1764)*A5.R_A_MAX**2*196608-1;E=Fr(2764)*753729;F=[]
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
AD=99;X=R(2.**28.17)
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
	Y=time.time();R,Z,a=c();S,U=AJ();C=d(U);J=i();N=B.log2((1+C[K])*(Fr(4096)/t+Fr(1,1<<26))+1);C[M]['r2_k1_max_log2']=N;O=g(H(C[A2],A5.EPS_OR_MAX));b=H(B.log2(A)for A in O);D=V(lut7_buckets=a,lut7_outward_errs=R,lut7_lambda=F(Z),lut_direct_q12_errs=S,lut_direct_q12_lambda=F(U),lut_direct_q12_in_bounds_ok=C[M][T]<37. and N<37.,uncond_xmax_max_log2=G(b,3),uncond_xmax_lt_2p22=H(O)<1<<22,beta_lo_log2=B.log2(t),z_max_log2=B.log2(H(C['z'][:11])),delta1_levels_11_to_2=F(C[K]),F_beta_lo=F(C['F_lo']),eps_or_bound=F(C[A2]),word_widths=C[M],pad1_min_slack=F(J[0]));E=e();I=AI(C,J[4],E);P=f(C,J[4],E);W=AK();j,Q=h(H(C[A2],A5.EPS_OR_MAX));D.update(lemma_e_log2_margin_k0_k3=[G(A,3)for A in E[:4]],exact_levels_possible=[A for A in A(12)if E[A]<=0],exact_nodes_per_orbit_max=I,exact_nodes_log2=G(B.log2(I),3),exact_node_ops=W,exact_node_price_charged=y,exact_per_orbit_ir_log2=G(B.log2(I*y),3),fp_nodes_above_exact_max=P,exact_level_work_ir=I*y+P*AD,exact_level_allowance_ir=X,swar21_leaf_coord_ub=G(F(j),2),swar21_max_coord_ub=G(F(Q),2),swar21_zero_overflow_ok=Q<1<<20);D[_K]=R==0 and S==0 and C[M][T]<37. and N<37. and H(O)<1<<22 and C[A2]<=A5.EPS_OR_MAX and J[0]>0 and L(E[:2])>0 and _v_g6_min()and W<=y and I*y+P*AD+450<=X and Q<1<<20;D['seconds']=G(time.time()-Y,3);A3=D;return D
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
AB={};BOT_R_F=(83,84,84,83,85,86,85,85,85,85,78,78,78,77,77,77,81,76,79,80,80,79,81,80,80,79,79,81,78,81,64,64,64,64,63,63,63,63,62,62,62,61,73,73,74,73,73,72,73,72,72,72,71,71,71,70,70,70,69,69,69,69,68,68,68,67,67,67,66,66,66,66,77,76,77,76,76,77,76,76);BOT_R_G=(84,84,84,85,85,84,85,84,85,85,78,78,77,77,77,76,80,80,80,81,80,80,82,80,81,83,80,82,82,82,64,64,64,63,63,63,62,62,61,61,61,72,72,72,72,72,71,71,71,70,70,69,69,69,68,68,67,67,67,66,66,65,65,65,76,76,76,76,76,76,76,75,75,74,74,73,73,73,72,72)
def boot_gate_knapsack_sg(rows,vals,LB,x_ea,nA,nB,kA,tau1,gates=(),sc=2):
	q=vals;i=sc;a=nA;P=rows;C=kA;A1=A4((F(A),F(B))for(A,B)in gates);A2=A4(P),A4(q),LB,x_ea,a,nB,C,tau1,A1,i
	if A2 in AB:AX,AE=AB[A2];return AX,V(A=j(AE['A']),B=AE[_E])
	A3=N(P);b=[x_ea]+[A for(A,B)in A1];G=[B.floor(i*tau1)]+[B.floor(i*A)for(C,A)in A1];c=N(b);assert A3 and P[0][0]==LB and LB<=b[0]<=a<nB and W(b[A]<=b[A+1]and G[A]>=G[A+1]for A in A(c-1))and b[-1]<=a and W(P[A][1]==P[A+1][0]for A in A(A3-1))and P[-1][1]>=nB and N(q)==A3 and W(A>=0 for A in q);AF=[F(A).as_integer_ratio()for A in q];AG=H(A.bit_length()-1 for(B,A)in AF);d=[A<<AG-B.bit_length()+1 for(A,B)in AF];r=[{}for A in A(c)]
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
	P,Q=N(a),N(b);G=0
	while G<P and not a[G]:G+=1
	if G==P:return[]
	H=P-1
	while not a[H]:H-=1
	C=0
	while C<Q and not b[C]:C+=1
	if C==Q:return[]
	E=Q-1
	while not b[E]:E-=1
	I=H+E
	if lm is not D:
		if lm<=0:return[]
		if lm-1<I:I=lm-1
	if G+C>I:return[]
	if H-G<E-C:a,b=b,a;G,H,C,E=C,E,G,H
	R=b[C:E+1][::-1];W=E-C+1;M=[O]*(I+1);S=G+C;V=L(I+1,G+E);T=L(I+1,H+C+1);U=B.sumprod
	for F in A(S,V):J=H if H<F-C else F-C;M[F]=U(a[G:J+1],R[E-(F-G):E-(F-J)+1])
	for F in A(V,T):K=F-E;M[F]=U(a[K:K+W],R)
	for F in A(S if S>T else T,I+1):K=G if G>F-E else F-E;J=H if H<F-C else F-C;M[F]=U(a[K:J+1],R[E-(F-K):E-(F-J)+1])
	return M
def df_sg(b,n,iA,kA,ms,kx,t1,gates,conv=D):
	e=gates;V=kA;J=ms;H=(n-b)/J;R=[B.log1p(H/(b+A*H))for A in A(J)];f=[R[A]if A<kx else O for A in A(J)];g=[R[A]if A>=iA else O for A in A(J)];S=[kx]+[A[0]for A in e]+[iA];W=[t1]+[A[1]for A in e];T=N(W)
	def K(d,ky,g):
		A=d.setdefault(ky,[])
		if N(A)<N(g):A.extend([O]*(N(g)-N(A)))
		for(B,C)in U(g):A[B]+=C
	X,Y,L=S[T-1],S[T],W[T-1];Z=[R[A]if X<=A<Y else O for A in A(J)];M={}
	for D in(0,1):
		E=B.floor((L+1e-09-D*b)/H-D)
		if E<0:continue
		C=[k]if D==0 else g[:E+1]
		if C and any(C):K(M,(D,D),C)
		for G in A(1,V+1):
			I=D+G;E=B.floor((L+1e-09-I*b)/H-I)
			if E<0:break
			C=[A/G for A in Q(C,Z,E+1)]
			if not C or not any(C):break
			K(M,(I,D),C)
	for a in A(T-2,-1,-1):
		X,Y,L=S[a],S[a+1],W[a];Z=[R[A]if X<=A<Y else O for A in A(J)];c={}
		for((F,D),P)in M.items():
			E=B.floor((L+1e-09-F*b)/H-F)
			if E<0:continue
			C=P[:E+1]
			if C and any(C):K(c,(F,D),C)
			for G in A(1,V+D-F+1):
				I=F+G;E=B.floor((L+1e-09-I*b)/H-I)
				if E<0:break
				C=[A/G for A in Q(C,Z,E+1)]
				if not C or not any(C):break
				K(c,(I,D),C)
		M=c
	d={}
	for((F,D),P)in M.items():
		if any(P):
			K(d,F,P);C=P
			for G in A(1,V+D-F+1):
				C=[A/G for A in Q(C,f)]
				if not C or not any(C):break
				K(d,F+G,C)
	return d,H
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
		if A.startswith('.macro '):I=A.split(None,2);B=I[1];C[B]=[A.strip()for A in I[2].split(',')]if N(I)>2 else[],[];continue
		if A=='.endm':B=D;continue
		if B is not D:C[B][1].append(A);continue
		if A.startswith('.rept '):E=R(A.split()[1]);G=[];continue
		if A=='.endr':F.extend(G*E);E=0;continue
		(G if E else F).append(A)
	def J(ls):
		B=[]
		for E in ls:
			A=E.split(None,1)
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
		if A.startswith(_H):B=D;continue
		if B is D or A.startswith('.')and not A.startswith(_F):continue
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
	for BA in B9.ko(str(Au.Path(kp).with_name(_G))).read().splitlines():
		l=BA.strip()
		if l in('//@seg r3_shoup_bfly','//@seg r5_shoup_bfly'):A7=l.split()[1];continue
		if l==_H:A7='';continue
		if A7 and l and(not l.startswith('.')or l.startswith(_F)):(Av if A7=='r3_shoup_bfly'else Aw).append(l)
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
	o=AL(str(Au.Path(kp).with_name(_G)))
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
	BD='stp x6,x7,[sp,#336]';BE='.macro K_R4B';BF='.macro K_TOP';Aq='.Lent_3';Ar='.Lpt_ok';z=0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001;CW=-J(z,-1,1<<64)&I;CX=[z>>64*A&I for A in A(4)];BG=AP(open(kp).read())
	def X(nm):
		C=f"{nm}:";D=BG.index(C);B=[]
		for A in BG[D+1:]:
			if A.startswith('.')and not A.startswith(_F):continue
			if A.endswith(':')and not A.startswith(_F):break
			B.append(A)
		return B
	CY=X('_desc_bound_q2_line8');C=random.Random(20261204);A0=-1e9;AH=0
	def BH(Av,Bv,Cv,tv,x0,L_):
		nonlocal AH;I,E,F=A1(CY,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:4096},{});G=[Av*(x0+A)**2+Bv*(x0+A)+Cv<=tv for A in A(L_)]
		for B in A((L_+7)//8):
			H=E.get(4096+B,0);C=L(8,L_-8*B)
			for D in A(C):AH+=H>>C-1-D&1!=G[8*B+D]
		return F
	for A2 in(*A(1,33),*A(36,241,8)):A0=H(A0,BH(C.randint(1,10000),C.randint(-500000,500000),C.randint(0,1000000),C.randint(0,5000000),C.randint(-200,200),A2)+3-.21875*A2)
	As=_A
	for(BI,BJ,BK,BL,At,A2)in((1,0,117,117,-11,23),(1,0,0,117,-11,23),(1,0,0,0,0,200),(1,-200,10000,0,0,200),(1,-201,10100,0,0,200),(1,-201,10101,0,0,200),(1<<42,-(1<<46),1<<61,(1<<62)-1,0,16),(1<<40,0,(1<<62)-100,(1<<62)-1,-5,12),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+7,0,235),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+6,0,235)):
		A0=H(A0,BH(BI,BJ,BK,BL,At,A2)+3-.21875*A2)
		if any(not 0<=BI*(At+A)**2+BJ*(At+A)+BK<1<<63 for A in A(A2))or not 0<=BL<1<<63:As=_D
	def A3(p,q,lm):B=_L;C=10;D=int.from_bytes(b''.join(A.to_bytes(C,B)for A in p),B);E=int.from_bytes(b''.join(A.to_bytes(C,B)for A in q),B);F=(D*E).to_bytes(C*(2*lm+1),B);return[int.from_bytes(F[C*A:C*A+C],B)for A in A(lm+1)]
	n=13689;AB=[1]+[0]*n
	for BM in A(1,118):AB[BM*BM]=2
	Au=A3(AB,AB,n);BN=A3(Au,Au,n);CZ=A3(BN,BN,n);BO=A3(CZ,A3(Au,AB,n),n);Ca=A3(BO,AB,n);BP=[0]*(n+1);BQ=[0]*(n+1);A4=BR=0
	for p in A(n+1):A4+=BO[p];BR+=Ca[p];BP[p]=A4;BQ[p]=BR
	BS=L((BQ[A*A]-1)/(BP[A*A]+1)/A for A in A(2,118));T=lambda v,n,b=4096:{b+8*A:v>>64*A&I for A in A(n)};V=lambda W,n,b=4096:E(W.get(b+8*A,0)<<64*A for A in A(n));Cb=X('_seg_mont4_cios');Av=AI=0;Cc=J(1<<256,-1,z)
	for Cd in A(24):BT=C.randrange(z);BU=C.randrange(z);F={4096+8*A:BT>>64*A&I for A in A(4)}|{8192+8*A:BU>>64*A&I for A in A(4)}|{12288+8*A:CX[A]for A in A(4)};Cd,F,Q=A1(Cb,{0:4096,1:8192,2:12288,3:CW,4:16384},F);Av+=E(F.get(16384+8*A,0)<<64*A for A in A(4))!=BT*BU*Cc%z;AI=H(AI,Q)
	BV={A:X('_bareiss_vec_sub2x2'+(''if A==12 else f"_{A}"))for A in(1,2,4,5,6,8,9,10,12)};BW=0;AJ={A:0 for A in BV}
	for d in A(24):
		Aw=C.randrange(-(1<<78),1<<78);Ax=[C.randrange(-(1<<78),1<<78)for A in A(12)];P=[C.randrange(-(1<<120),1<<120)for A in A(12)];F={}
		for h in A(12):F[4096+16*h]=P[h]&I;F[4096+16*h+8]=P[h]>>64&I;F[8192+16*h]=Ax[h]&I;F[8192+16*h+8]=Ax[h]>>64&I
		Ce=[P[A]-Aw*Ax[A]&(1<<128)-1 for A in A(12)]
		for(p,Cf)in BV.items():
			d,BX,Cg=A1(Cf,{0:4096,1:8192,2:Aw&I,3:Aw>>64&I},dict(F));AJ[p]=H(AJ[p],Cg)
			for h in A(p):BW+=BX[4096+16*h]|BX[4096+16*h+8]<<64!=Ce[h]
	Ch=X('_bareiss_div_knuth');AK=0;AL=_A
	def BY(Nv,Lv,Uu,Dd):
		B=Uu;A=Dd;nonlocal AK,AL;C=B-A+1;E=17*C*A+68*C+8*B+8*A+60 if A>=2 else 19*C+8*B+68;D=T(Nv,B,4096)|T(Lv,A,8192);M,D,F=A1(Ch,{0:4096,1:8192,2:16384,3:B,4:A,5:24576},D);G=64-(Lv>>64*(A-1)&I).bit_length();H=V(D,C,16384);J=V(D,A,4096)>>G;K,L=divmod(Nv,Lv);AK+=(H!=K)+(J!=L)
		if F>E:AL=_D
	R=1<<64;Ay=R**4//2+R+1;BZ=(Ay-R)*R**3
	for(i,j,s,o)in((BZ,Ay,7,4),(BZ>>17,Ay>>17,7,4),((R**2//2+1-1)*R+R-1,R**2//2+1,3,2),((R**3//2+R+1-R)*R**2,R**3//2+R+1,5,3),(R**3-1,1,3,1),(R**3-1,1<<63,3,1),(R**3-1,R-1,3,1)):BY(i,j,s,o)
	for(s,o)in((2,1),(3,1),(2,2),(3,2),(4,2),(8,6),(9,7),(45,40),(62,58)):
		for O in A(6):j=1<<64*o-1|1<<64*(o-1)-1|1 if O==0 and o>=2 else C.randint(1<<64*(o-1),(1<<64*o)-1);i=L((1<<64*s)-1,(j<<64*(s-o))-1+(1<<64*s-2))if O==0 and o>=2 else C.getrandbits(64*s);BY(i,j,s,o)
	Ci=X('_bareiss_div_u3d2_inv');Cj=X('_bareiss_div_u2d1_inv');Az=AM=AN=0
	for O in A(200):
		if O==0:i,j=R**2//2*R+R-1,R**2//2+1
		elif O==1:i,j=R**3-1,R**2//2+1
		elif O==2:i,j=R**3-1,R+1
		elif O==3:i,j=R**3-1,R**2-1
		else:j=C.randint(1<<64,(1<<128)-1);i=C.getrandbits(192)
		U=64-(j>>64).bit_length();A_=j<<U;Ck,Cl=A_>>64,A_&I;Cm=((1<<192)-1)//A_-(1<<64);k,d,Q=A1(Ci,{0:i&I,1:i>>64&I,2:i>>128&I,19:Ck,21:Cl,20:Cm,6:U,7:64-U},{});AM=H(AM,Q);Az+=k[0]|k[1]<<64!=i//j
		if O<80:AO=1 if O==0 else R-1 if O==1 else(1<<63)+1 if O==2 else C.randint(1,R-1);B0=C.getrandbits(128)if O>2 else R**2-1;A4=64-AO.bit_length();AC=AO<<A4;Cn=((1<<128)-1)//AC-(1<<64);k,d,Q=A1(Cj,{0:B0&I,3:B0>>64&I,2:AO,19:AC,20:Cn,6:A4,7:64-A4},{});AN=H(AN,Q);Az+=k[0]|k[1]<<64!=B0//AO
	Co=X('_bareiss_swap_u2d1');Cp=X('_bareiss_swap_u3d1');Cq=X('_bareiss_swap_u3d1g2');Cr=X('_bareiss_swap_u3d2');Cs=X('_bareiss_swap_u4d2');AQ=AR=AS=AT=Ba=AU=Bb=AV=0
	for O in A(40):
		U=0 if O<8 else 63 if O<16 else C.randint(0,63);W=(C.getrandbits(H(1,64-U))|1)&I;D=W<<U
		if D>=1<<64:W=W>>1|1;D=W<<U
		N=C.randint(-(D//2),D//2);M=C.randint(1,(1<<62)-1)|1
		while B.gcd(M,D)!=1:M+=2
		AD=N*N*J(D,-1,M)%M or M;Y=(D*AD-N*N)//M
		if 1<=Y<1<<64:
			S=C.randrange(-(1<<191),1<<191);Z=C.randrange(-(1<<190),1<<190);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=T(S,3,4096)|T(P,3,8192);d,F,Q=A1(Cp,{0:4096,1:8192,2:N&I,3:M,4:Y,5:W,6:J(W,-1,1<<64),7:U},F);AS=H(AS,Q);AQ+=(V(F,3,4096)!=a&(1<<192)-1)+(V(F,3,8192)!=b&(1<<192)-1)
			S=C.randrange(-(1<<127),1<<127);Z=C.randrange(-(1<<126),1<<126);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<127)<=P<1<<127 and-(1<<127)<=a<1<<127 and-(1<<127)<=b<1<<127:F=T(S,2,4096)|T(P,2,8192);d,F,Q=A1(Co,{0:4096,1:8192,2:N&I,3:M,4:Y,5:W,6:J(W,-1,1<<64),7:U},F);AR=H(AR,Q);AQ+=(V(F,2,4096)!=a&(1<<128)-1)+(V(F,2,8192)!=b&(1<<128)-1)
		Bc=(1<<64)//D+1;Bd=(1<<127)//D
		if Bc<Bd:
			AW=Y+D*C.randint(Bc,Bd);S=C.randrange(-(1<<120),1<<120);Z=C.randrange(-(1<<120),1<<120);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*AW-P*N)//D
			if 1<<64<=AW<1<<128 and-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=T(S,3,4096)|T(P,3,8192);d,F,Q=A1(Cq,{0:4096,1:8192,2:N&I,3:M,4:AW&I,5:W,6:J(W,-1,1<<64),7:U,28:AW>>64&I},F);AT=H(AT,Q);AQ+=(V(F,3,4096)!=a&(1<<192)-1)+(V(F,3,8192)!=b&(1<<192)-1)
	for O in A(60):
		U=0 if O<8 else 64 if O<16 else 63 if O<24 else 127 if O<32 else C.randint(0,126);W=C.getrandbits(H(1,128-U))|1;D=W<<U
		if D>=1<<128 or D<2:continue
		N=C.randint(-(D//2),D//2);M=C.randint(1,(1<<127)-1)|1
		while B.gcd(M,D)!=1:M+=2
		AD=N*N*J(D,-1,M)%M or M;Y=(D*AD-N*N)//M
		if 1<=Y<1<<128:
			Be,Ct=W&I,W>>64&I;Bf={12288:N&I,12296:N>>64&I,12304:M&I,12312:M>>64&I,12320:Y&I,12328:Y>>64&I,12336:Be,12344:Ct,12352:J(Be,-1,1<<64),12360:U};S=C.randrange(-(1<<191),1<<191);Z=C.randrange(-(1<<190),1<<190);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=T(S,3,4096)|T(P,3,8192)|Bf;d,F,Q=A1(Cr,{0:4096,1:8192,2:12288},F);AU=H(AU,Q);Ba+=(V(F,3,4096)!=a&(1<<192)-1)+(V(F,3,8192)!=b&(1<<192)-1)
			S=C.randrange(-(1<<255),1<<255);Z=C.randrange(-(1<<254),1<<254);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<255)<=P<1<<255 and-(1<<255)<=a<1<<255 and-(1<<255)<=b<1<<255:F=T(S,4,4096)|T(P,4,8192)|Bf;d,F,Q=A1(Cs,{0:4096,1:8192,2:12288},F);AV=H(AV,Q);Bb+=(V(F,4,4096)!=a&(1<<256)-1)+(V(F,4,8192)!=b&(1<<256)-1)
	Cu=X('_exact_mac8x1');Cv=X('_exact_mul16x1');Cw=X('_exact_sq8');Cx=X('_exact_div1w');Cy=X('_bareiss_swap_u3d2f1');Cz=X('_bareiss_chk_sr_d1');C_=X('_bareiss_chk_sr_d2');t=AX=AY=AZ=Aa=Ab=Bg=Bh=Ac=Bi=Bj=Ad=Ae=0
	for O in A(32):
		Bk=C.randrange(-(1<<514),1<<514);Bl=C.randrange(-(1<<511),1<<511);Bm=C.randrange(-(1<<22),1<<22);F=T(Bk,9,4096)|T(Bl,8,8192);d,F,Q=A1(Cu,{0:4096,1:8192,2:Bm&I},F);AX=H(AX,Q);t+=V(F,9,4096)!=Bk+Bl*Bm&(1<<576)-1;Bn=(1<<1024)-1 if O==0 else C.getrandbits(1024);Bo=1<<38 if O==0 else C.randint(0,1<<38);F=T(Bn,16,4096);d,F,Q=A1(Cv,{0:4096,1:Bo,2:8192},F);AY=H(AY,Q);t+=V(F,17,8192)!=Bn*Bo;B1=(1<<512)-1 if O==0 else 0 if O==1 else C.getrandbits(512);F=T(B1,8,4096);d,F,Q=A1(Cw,{0:4096,1:8192},F);AZ=H(AZ,Q);t+=V(F,16,8192)!=B1*B1
		for e in(8,16):
			q=1<<64*e-1|(1<<64*(e-1))-1 if O==0 else(1<<64*(e-1))+1 if O==1 else C.randint(1<<64*(e-1),(1<<64*e)-1);Bp=((1<<38)-1)*q+q-1 if O==0 else C.randint(0,1<<38)*q+C.randrange(q);Bq=64-(q>>64*(e-1)&I).bit_length();AC=q<<Bq>>64*(e-1)&I;D0=((1<<128)-1)//AC-(1<<64);F=T(Bp,e+1,4096)|T(q,e,8192);k,F,Q=A1(Cx,{0:4096,1:8192,2:e,3:Bq,19:AC,20:D0},F);D1,D2=divmod(Bp,q);t+=(k[0]!=D1)+(V(F,e,4096)!=D2);Bg+=Q>12*e+40
			if e==8:Aa=H(Aa,Q)
			else:Ab=H(Ab,Q)
		A5=C.randint(1,I);B2=[A5//2,A5//2+1,-(A5//2),-(A5//2)-1][O%4]if O<12 else C.randrange(-(1<<126),1<<126);k,d,Q=A1(Cz,{0:B2&I,1:B2>>64&I,2:A5},{});Ad=H(Ad,Q);t+=k[0]!=(1 if abs(2*B2)<=A5 else 0);u=C.randint(1,(1<<128)-1);Af=[u//2,u//2+1,-(u//2),-(u//2)-1][O%4]if O<12 else C.randrange(-(1<<190),1<<190);k,d,Q=A1(C_,{0:Af&I,1:Af>>64&I,2:Af>>128&I,3:u&I,4:u>>64&I},{});Ae=H(Ae,Q);t+=k[0]!=(1 if abs(2*Af)<=u else 0);U=0 if O<4 else 63 if O<8 else 64 if O<14 else 70 if O<20 else C.randint(0,75);W=C.getrandbits(H(1,L(80-U,63 if U>=64 else 80-U)))|1;D=W<<U;N=C.randint(-(D//2),D//2);M=C.randint(1,(1<<60)-1)|1
		while B.gcd(M,D)!=1:M+=2
		AD=N*N*J(D,-1,M)%M+(N*N//(D*M)+1)*M;Y=(D*AD-N*N)//M
		if 1<=Y<1<<120:
			Ag=L(190,253-H(D.bit_length(),Y.bit_length()));S=C.randrange(-(1<<Ag),1<<Ag);Z=C.randrange(-(1<<Ag-1),1<<Ag-1);P=Z-(S*N+Z*M)%D*J(M,-1,D)%D;a=(S*N+P*M)//D;b=(S*Y-P*N)//D
			if-(1<<191)<=P<1<<191 and-(1<<191)<=a<1<<191 and-(1<<191)<=b<1<<191:F=T(S,3,4096)|T(P,3,8192)|{12288:N&I,12296:N>>64&I,12304:M&I,12312:0,12320:Y&I,12328:Y>>64&I,12336:W&I,12344:W>>64&I,12352:J(W&I,-1,1<<64),12360:U};d,F,Q=A1(Cy,{0:4096,1:8192,2:12288},F);Ac=H(Ac,Q);Bi+=U<64;Bj+=U>=64;Bh+=(V(F,3,4096)!=a&(1<<192)-1)+(V(F,3,8192)!=b&(1<<192)-1)
	import pt_verify as K;f=(Path(__file__).resolve().parent/_G).read_text();A6=K.AU(f[f.index(BF):f.index(BE)]+'\n'+f[f.index('K_TOP 4,832,64'):f.index(BD)]+'\nb .Lpt_ok\n',ext=('.Lexact_4','.Lexact_3','.Ltop_5',Ar),sink=0,lazy=(),dl=());l,Ah,Ai=1<<20,2<<20,3<<20;K.MEM.reg=[];K.MEM.pg={};K.MEM.add(l,l+131072);K.MEM.add(Ah,Ah+65536);K.MEM.add(Ai,Ai+8192);A7=lambda v:v-(1<<64)if v>=1<<63 else v;Aj=Ak=Al=0
	for D9 in A(20):
		B3=[C.randint(-40,40)for A in A(12)];A8=B3[4];Br=(A8<<32)+C.randint(-1000,1000);Bs,Bt,Bu=100,C.randint(1,1<<30),1<<37;Bv,Bw=C.randint(-200<<32,200<<32),C.randint(-4<<32,4<<32);Bx,By,Bz=1<<28,1<<35,-(1<<35);B_,C0,C1,C2=C.getrandbits(60),C.getrandbits(60),C.getrandbits(48),C.getrandbits(48);C3,C4,C5=[[C.randint(-(1<<35),1<<35)for A in A(8)]for B in A(3)];K.MEM.wr(l,8,0);K.MEM.wr(l+8,8,Ai+4096)
		for C6 in A(-2048,2048):K.MEM.wr(Ai+4096+C6,1,C6%3)
		for C7 in A(5,12):K.MEM.wr(l+64+8*(C7-4),8,B3[C7]&I)
		Am=C.randrange(729);K.MEM.wr(l+3848,2,Am)
		for C8 in A(3):K.MEM.wr(l+(6<<12)+(C8<<11)+2*Am,2,(Am+17*C8+5)%729)
		v,c=l+832,l+512
		for(w,x)in enumerate((Bs,Bt,Bu,Bv,Bw,Bx,By,Bz)):K.MEM.wr(v+8*w,8,x&I)
		K.MEM.wr(v+80,8,B_&I);K.MEM.wr(v+88,8,C0&I);K.MEM.wr(v+128,8,C1&I);K.MEM.wr(v+136,8,C2&I)
		for(w,x)in enumerate(C3):K.MEM.wr(v+192+8*w,8,x&I)
		C9,CA,CB,CC,CD=100,C.randint(1,1<<30),C.randint(-(1<<35),1<<35),C.randint(-(1<<35),1<<35),C.randint(-(1<<35),1<<35);K.MEM.wr(c,8,C9);K.MEM.wr(c+8,8,CA);K.MEM.wr(c+32,8,CB&I);K.MEM.wr(c+56,8,CC&I);K.MEM.wr(c+64,8,CD&I)
		for(w,x)in enumerate(C4):K.MEM.wr(c+192+8*w,8,x&I)
		for(w,x)in enumerate(C5):K.MEM.wr(c+256+8*w,8,x&I)
		CE=H(0,abs(Br-(A8<<32))-Bs)>>13;B4=Bu-(CE*CE*Bt>>64);B5=1<<34;K.MEM.wr(Ah+8*(B4*Bx>>64),8,B5)
		for AE in A(len(K.R)):K.R[AE]=0
		B6=(16,Ah),(17,0x1717171717171717),(26,0x2626262626262626),(27,0x2727272727272727),(28,0x2828282828282828),(29,0x2929292929292929)
		for(D3,D4)in B6:K.R[D3]=D4
		K.R[0]=A8&I;K.R[2]=Br&I;K.R[30]=v;K.R[32]=l;A6.clear();D5=A6.run('.Lent_4',stops=(Aq,'.Ltop_4'));Ak=H(Ak,E(A6.hits));B7=Bv-Bw*A8&I;B8=A7(B7);A9,CF=B8+Bz-B5>>32,B8+By+B5>>32;CG,CH,CI=[-E(B[A]*B3[4+A]for A in A(8))&I for B in(C3,C4,C5)];Aj+=(D5!=Aq)+(A7(K.R[0])!=A9)+(A7(K.R[1])!=CF)+(K.R[2]!=B7)+(K.R[30]!=c)+(K.MEM.rd(c+16,8)!=B4&I)+(K.MEM.rd(c+24,8)!=CG)+(K.MEM.rd(c+40,8)!=CH)+(K.MEM.rd(c+48,8)!=CI)+(K.MEM.rd(c+80,8)!=B_+A8*C1&I)+(K.MEM.rd(c+88,8)!=C0+A8*C2&I)+(K.MEM.rd(c+96,8)!=CF&I)+(K.MEM.rd(c+104,8)!=B7)+(K.MEM.rd(l+3846,2)!=(Am+17*(A9%3)+5)%729)+E(K.R[A]!=B for(A,B)in B6);A6.clear();D6=A6.run(Aq,stops=(Ar,'.Ltop_3'));Al=H(Al,E(A6.hits)-1);CJ=H(0,abs(B8-(A9<<32))-C9)>>13;D7=B4-(CJ*CJ*CA>>64);Aj+=(D6!=Ar)+(K.R[6]!=D7&I)+(K.R[2]!=A7(CG)-CB*A9&I)+(K.R[7]!=A7(CH)-CC*A9&I)+(K.R[4]!=A7(CI)-CD*A9&I)+E(K.R[A]!=B for(A,B)in B6)
	CK=f[f.index(BF):f.index(BE)]+'\n'+f[f.index('K_TOP 11,'):f.index(BD)];CL=not __import__('re').search('\\b[xw](17|18|26|27|28|29)\\b',CK)and not __import__('re').search('^\\s*(?:ldr|ldp|ld64b|mov|add|sub|mul|madd|msub|mneg)\\s+[xw]16\\b',CK,__import__('re').M);CM=AP(f);AE=CM[CM.index('_bareiss_swap_gen:')+1:];AE=[A for A in AE if not A.startswith('.')or A.startswith(_F)];B9=BA=AF=0
	for(g,r,An,BB)in((4,3,0,0),(4,3,2,61),(9,8,0,0),(9,8,4,17),(24,22,0,0),(24,22,11,1),(58,53,0,0),(58,53,26,1)):
		D8=64*r-2;CN=64*An+BB;BC=C.getrandbits(H(1,D8-CN))|1;m=BC<<CN;AA=-C.randint(1,m//2);y=C.randint(1,(1<<64*r-2)-1)|1
		while B.gcd(y,m)!=1:y+=2
		CO=-AA*AA*J(y,-1,m)%m or m;CP=1<<64*g-3;Ao=-C.randrange(1,CP);CQ=-C.randrange(1,CP);AG=CQ-(Ao*AA+CQ*y)%m*J(y,-1,m)%m
		if abs(AG)>=1<<64*g-1:AG+=m
		CR=(Ao*AA+AG*y)//m;CS=(Ao*CO-AG*AA)//m
		if-(1<<64*g-1)<=CR<1<<64*g-1 and-(1<<64*g-1)<=CS<1<<64*g-1:Ap=T(Ao,g,4096)|T(AG,g,8192)|T(AA,r,12288)|T(y,r,16384)|T(CO,r,20480)|T(BC,r-An,24576)|{28672:12288,28680:16384,28688:20480,28696:24576,28704:J(BC&I,-1,1<<64),28712:g,28720:r,28728:An,28736:BB,28744:32768,28752:40960};_,Ap,CT=A1(AE,{0:4096,1:8192,2:28672},Ap);CU=(1<<64*g)-1;B9+=(V(Ap,g,4096)!=CR&CU)+(V(Ap,g,8192)!=CS&CU);BA+=CT>bsg_wc(g,r,An,1 if BB else 0);AF=H(AF,CT)
	CV=BW==0 and all(AJ[A]<=B for(A,B)in((1,10),(2,19),(4,28),(5,37),(6,46),(8,57),(9,66),(10,75),(12,86)))and AK==0 and AL and Az==0 and AM<=49 and AN<=20 and AQ==0 and 0<AR<=80 and 0<AS<=116 and 0<AT<=126 and Ba==0 and 0<AU<=180 and Bb==0 and 0<AV<=236 and Aj==0 and Ak<=75 and Al<=17 and CL and t==0 and 0<AX<=52 and 0<AY<=65 and 0<AZ<=164 and 0<Aa<=180 and 0<Ab<=332 and Bg>0 and Bh==0 and 0<Ac<=159 and Bi>0 and Bj>0 and 0<Ad<=9 and 0<Ae<=12 and B9==0 and BA==0 and AF>0;return{_K:bool(AH==0 and As and A0<=148. and BS>=.7087 and Av==0 and AI<=167 and CV),'desc_bound_q2_errs':AH,'desc_bound_q2_range63_ok':As,'desc_bound_prod_max_q':238,'desc_bound_max_ov':G(A0,3),'theta_min_ratio':G(BS,5),'mont4_errs':Av,'mont4_max_ir':AI,'bareiss_kernels_ok':CV,'bareiss_swap_gen_ok':bool(B9==0 and BA==0 and AF>0),'bareiss_swap_gen_max_ir':AF,'bareiss_vec_sub2x2_ir':AJ,'bareiss_div_knuth_ok':bool(AK==0 and AL),'bareiss_div_u3d2_inv_ir':AM,'bareiss_div_u2d1_inv_ir':AN,'bareiss_swap_u2d1_ir':AR,'bareiss_swap_u3d1_ir':AS,'bareiss_swap_u3d1g2_ir':AT,'bareiss_swap_u3d2_ir':AU,'bareiss_swap_u4d2_ir':AV,'fp_body4_ir':Ak,'fp_body3_pt_ir':Al,'fp_body43_errs':Aj,'fp_pinned_regs_preserved_ok':CL,'exact_node_kernels_ir':(AX,AY,AZ,Aa,Ab),'bareiss_swap_u3d2f1_ir':Ac,'bareiss_chk_sr_ir':(Ad,Ae)}
def verify_boot_gate_knapsack_sg(desc,desc_data,gates_fn):
	AH='phi_dag_one';AI='w_dag_one';w='c_det_one_wc';x=desc_data;k='phi_dag_one_wc';l='w_dag_one_wc';C=desc;from itertools import combinations_with_replacement as Ae;Z=C['boot_knap'];AW=Z['params'];S=[A4(A)for A in Z['rows']];AJ,AX,d,_=x['boot'];AY,m=x['ea'];AK=x['plan59'];a=F(L(A[0]for A in AK));y=(AJ-a)/96.;n=a+AY*y;b=a+AX*y;U=F(AJ);AL=AW==V(LB=a,x_ea=n,nA=b,nB=U,kA=d,tau=m)and C['lb']==a;AM=S==sorted((A[0],A[1])for A in AK if A[2]=='g')and S[0][0]==a and W(S[A][1]==S[A+1][0]for A in A(N(S)-1))and S[-1][1]>=U;o=lambda vs,lm:H([B for((A,C),B)in zip(S,vs)if A<lm-1e-09]+[_B]);z=lambda vs:d*o(vs,b)+o(vs,U);A0,A1,AN=Z['w_vals'],Z['phi_vals'],Z['c_vals'];AO=abs(C[l]-z(A0)-C.get('bbw',_B))<=1e-12*H(_C,C[l])and abs(C[k]-z(A1)-C.get('bbp',_B))<=1e-12*H(_C,C[k])and abs(C[w]-z(AN)-C.get('bbc',_B))<=1e-12*H(_C,C[w])
	def g(rs,cf,vs,vl,xe_,na_,nb_,k_,t1_,fl,gs=(),sc=2):
		G=na_;I=cf;C=(lambda z:B.floor(sc*z))if fl else F;J=[rs[A]for A in I['A']];A=rs[I[_E]]if I[_E]is not D else D;K=N(J)<=k_ and W(A<G for(A,B)in J)and(A is D or A[1]>G and A[0]<nb_)and E(0 if A<xe_ else C(A)for(A,B)in J)+(C(H(A[0],G))if A else 0)<=C(t1_)
		for(L,M)in gs:K&=E(0 if A<L else C(A)for(A,B)in J)+(0 if not A or H(A[0],G)<L else C(H(A[0],G)))<=C(M)
		return K and E(Fr(vs[A])for A in I['A'])+(Fr(vs[I[_E]])if A else 0)==vl
	def c(rs,vs,xe_,na_,nb_,k_,t1_,fl,gs=()):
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
	A2=gates_fn(a,y);A3=A5=A6=_A;AP={}
	for(AZ,p,AQ,q,A7)in(('w',A0,C[AI],C[l],C.get('bbw',_B)),('phi',A1,C[AH],C[k],C.get('bbp',_B)),('c_det',AN,C['c_det_one'],C[w],C.get('bbc',_B))):AR=Z.get('sc',2);I,T=boot_gate_knapsack_sg(S,p,a,n,b,U,d,m,A2,sc=AR);A8=F(I);Aa=B.nextafter(A8,B.inf)if Fr(A8)<I else A8;A3&=abs(AQ-((L(Aa,q-A7)if Z['on']else q-A7)+A7))<=1e-12*H(_C,abs(AQ));A5&=g(S,T,p,I,n,b,U,d,m,_A,A2,AR);A6&=I<=Fr(d)*Fr(o(p,b))+Fr(o(p,U));AP[AZ]=V(bound=F(I),worst_row=q,ratio=F(I)/q,A_rows=[S[A]for A in sorted(T['A'])],B_row=S[T[_E]]if T[_E]is not D else D)
	A9=[A for A in A(N(S))if S[A][0]>=160];AS=[S[A]for A in A9];X=[(5*A,5*A+5)for A in A(7)];e=[4.,2e1,7.,3e1,1e2,3.,4e1];AT=[(AS,[A0[A]for A in A9],160.5,b,U,4,660),(AS,[A1[A]for A in A9],160.5,b,U,4,580),(X,[4.,_C,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(X,[4.,_C,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(X,e,5.,2e1,3e1,3,41),(X,e,5.,2e1,3e1,3,33),(X,[.25]*7,3.,18.,3e1,3,41)];r=s=AA=_A
	for(M,P,K,G,J,O,Q)in AT:I,T=boot_gate_knapsack_sg(M,P,M[0][0],K,G,J,O,Q);r&=I==c(M,P,K,G,J,O,Q,_A)and I>=c(M,P,K,G,J,O,Q,_D);s&=g(M,T,P,I,K,G,J,O,Q,_A);AA&=I<boot_gate_knapsack_sg(M,P,M[0][0],K,G,J,O,O*G+J)[0]or P[0]==.25
	for t in(((1e1,33.),(15.,25.)),((12.,35.),(18.,22.)),((15.,2e1),),((7.,38.),(1e1,33.),(13.,28.),(16.,22.),(19.,18.))):I,T=boot_gate_knapsack_sg(X,e,_B,5.,2e1,3e1,3,41,t);r&=I==c(X,e,5.,2e1,3e1,3,41,_A,t)and I>=c(X,e,5.,2e1,3e1,3,41,_D,t);s&=g(X,T,e,I,5.,2e1,3e1,3,41,_A,t)
	h=48;AB=[20261126]
	def Y(n):AB[0]=AB[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(AB[0]>>33)%n
	def AC(bd,a,z_,q):
		A=[A for A in bd if a<=A<=z_]
		if A and Y(2):return A[Y(N(A))]
		C=B.ceil(a*q);return(C+Y(B.floor(z_*q)-C+1))/q
	i=_A;AD=AE=AF=0
	for Ab in A(h):
		AU=[1+Y(4)for A in A(5+Y(4))];AG=[0]
		for Ac in AU:AG.append(AG[-1]+Ac)
		f=[A/2. for A in AG];M=[(f[A],f[A+1])for A in A(N(AU))];AV=f[-1];J=AC(f,AV/2.+.5,AV,2);G=AC(f,.5,J-.5,2);K=AC(f,_B,G,4);O=1+Y(3);Q=(1+Y(R(O*G+J)))/2.;P=[(Y(9)if Y(5)else 0)/4. for A in M];I,T=boot_gate_knapsack_sg(M,P,_B,K,G,J,O,Q);i&=I==c(M,P,K,G,J,O,Q,_A)and I>=c(M,P,K,G,J,O,Q,_D)and g(M,T,P,I,K,G,J,O,Q,_A);AD+=I<boot_gate_knapsack_sg(M,P,_B,K,G,J,O,O*G+J)[0];AE+=T[_E]is not D;AF+=any(A%1!=0 for A in(K,G,J,Q))
		if Ab<16 and G-K>=2.:u=A4((K+(A+1)*(G-K)/5.,Q*(_C-.12*(A+1)))for A in A(4));v,Ad=boot_gate_knapsack_sg(M,P,_B,K,G,J,O,Q,u);i&=v==c(M,P,K,G,J,O,Q,_A,u)and v>=c(M,P,K,G,J,O,Q,_D,u)and g(M,Ad,P,v,K,G,J,O,Q,_A,u)and v<=I
	i&=AD>=h//3 and AE>=h//4 and AF>=h//4;return V(ok=bool(AL and AM and AO and A3 and A5 and A6 and r and s and AA and i),params_from_stored_data_ok=AL,rows_tile_ok=AM,worst_row_rederived_ok=AO,dp_reproduces_exported_ok=A3,argmax_certificate_ok=A5,bound_le_worst_row_exact_ok=A6,equals_exhaustive_enumeration_ok=r,reduced_argmax_certificates_ok=s,reduced_budgets_bind_ok=AA,random_instances_ok=i,random_instances=h,random_budget_binding=AD,random_with_B_child=AE,random_fractional_edges=AF,reduced_instances=N(AT),knap_on=Z['on'],gate_binds=C[AI]<C[l]and C[AH]<C[k],bounds=AP,tau=m,kA=d,x_ea=n,nA=b,nB=U,n_gates=1+N(A2))
_D6C={};_DB1C={};_D6N={}
def _d6_tabs(mx=13689):
	A=mx
	if A<13689:F,G,H=_d6_tabs(13689);return F[:A+1],G[:A+1],H[:A+1]
	if A in _D6C:return _D6C[A]
	import math as M,struct as Y;N=32;B=(1<<N*(A+1))-1;C=1;D=A+1;Z=f"<{D}I"
	for O in range(1,M.isqrt(A)+1):C+=2<<N*O*O
	E=C*C&B;I=E*C&B;a=E*E&B;P=I*E&B;b=I*I&B;K=lambda x:Y.unpack(Z,x.to_bytes(4*D,_L));F=list(K(b));G=[0]*D;H=[0]*D;Q=R=0;S=M.isqrt(A)+1;T=[]
	for c in(1,C,E,I,a,P):
		d=K(c);U=[0]*S;V=0;W=0
		for L in range(S):
			X=L*L
			for e in range(W,X+1):V+=d[e]
			U[L]=V;W=X+1
		T.append(U)
	_D6N[A]=T;f=K(P)
	for J in range(D):Q+=F[J];G[J]=Q;R+=f[J];H[J]=R
	_D6C[A]=F,G,H;return _D6C[A]
def verify_d6_tabs(full=_D):
	T,M,D=_d6_tabs();F=13689;K=D[3364]==3455925421 and D[F]==115410536595 and D[0]==1 and D[1]==11 and D[2]==51
	if not full:return V(ok=bool(K),mode='anchors',n5_58sq=D[3364],n5_117sq=D[F],n6_58sq=M[3364])
	G=[[0]*(F+1)for A in A(7)];G[0][0]=1
	for C in A(F+1):G[1][C]=(1 if C==0 else 2)if B.isqrt(C)**2==C else 0
	for J in A(2,7):
		P,U=G[J-1],G[J]
		for C in A(F+1):U[C]=P[C]+2*E(P[C-A*A]for A in A(1,B.isqrt(C)+1))
	L=[]
	for J in A(7):
		Q=0;R=[]
		for C in A(F+1):Q+=G[J][C];R.append(Q)
		L.append(R)
	for C in A(F+1):K&=T[C]==G[6][C]and M[C]==L[6][C]and D[C]==L[5][C]
	for I in A(118):
		for J in A(6):K&=_D6N[F][J][I]==L[J][I*I]
	N,O=H(G[5]),H(G[6]);K&=N<1<<32 and O<1<<32;from itertools import product as W;S=[0]*17
	for X in W(A(-4,5),repeat=5):
		C=E(A*A for A in X)
		if C<=16:S[C]+=1
	for I in A(5):K&=E(S[:I*I+1])==D[I*I]
	return V(ok=bool(K),mode='independent-convolution-and-brute-force',n5_58sq=D[3364],n5_117sq=D[F],n6_58sq=M[3364],max_r5_shell=N,max_r6_shell=O,no_32bit_carries=bool(N<1<<32 and O<1<<32),brute_z5_radius=4)
def verify_d1_block_certificate():
	Y,__,P=_d6_tabs();X=_D6N[13689];Q=_A;I=S=K=T=0;J=L=1
	for C in A(2,118):
		D=C*C;F=sorted({R(G(D*(A+1)/64))for A in A(64)})
		if F[-1]!=D:F.append(D)
		B=2*E(P[A]for A in F)+2*P[D];H=2*(N(F)+1)*E(X[A][C]for A in A(6));U=2*(N(F)+1);W=8*(D+1)+64;M=14*U+14*(H-U)+25*(H-B)+32*B+W+_D1_SCHEDULE_IR;O=_D1_ROW_IR*B;Q&=B>0 and H>=B and 12+7*D+4*C<=W and M<=O
		if M*J>I*O:I,J,S=M,O,C
		if H*L>K*B:K,L,T=H,B,C
	return V(ok=bool(Q),radii=116,worst_R=S,lhs=I,rhs=J,max_lhs_over_rhs=I/J,max_V_over_Q=K/L,V_Q_R=T,charged_pass_ir=14,charged_step_ir=14,charged_parent_ir=25,charged_leaf_ir=32,builder_allowance='8(A+1)+64',builder_formula=_M,schedule_candidates=64,schedule_candidate_ir=64,charged_schedule_ir=_D1_SCHEDULE_IR,row_ir=_D1_ROW_IR)
_D1_ROW_IR=152;_D1_SCHEDULE_IR=4096;_D1_ASM='//@seg d1_enum\nd1_enum:\n stp x29, x30, [sp, #-16]!\n stp x19, x20, [sp, #-16]!\n stp x21, x22, [sp, #-16]!\n stp x23, x24, [sp, #-16]!\n mov x19, x0\n mov x20, x1\n mov x21, x2\n mov x22, x3\n ldr x4, [x22, #8]\n add x4, x4, #1\n str x4, [x22, #8]\n cmp x20, #5\n b.eq d1_leaf\n ldr x23, [x21, x19, lsl #3]\n sub x24, xzr, x23\nd1_loop:\n ldr x4, [x22, #16]\n add x4, x4, #1\n str x4, [x22, #16]\n mul x4, x24, x24\n sub x0, x19, x4\n add x1, x20, #1\n mov x2, x21\n mov x3, x22\n bl d1_enum\n add x24, x24, #1\n cmp x23, x24\n b.pl d1_loop\n ldr x4, [x22, #24]\n add x4, x4, #1\n str x4, [x22, #24]\n b d1_return\nd1_leaf:\n tbz x19, #63, d1_nonneg\n b d1_empty\nd1_nonneg:\n ldr x5, [x21, x19, lsl #3]\n sub x6, xzr, x5\n add x7, x5, #1\n add x8, x5, x5\n add x8, x8, #1\n b d1_range_done\nd1_empty:\n mov x5, #0\n mov x6, #0\n mov x7, #0\n mov x8, #0\nd1_range_done:\n ldr x4, [x22, #40]\n add x4, x4, x8\n str x4, [x22, #40]\n ldr x4, [x22, #32]\n add x4, x4, #1\n str x4, [x22, #32]\nd1_return:\n ldp x23, x24, [sp], #16\n ldp x21, x22, [sp], #16\n ldp x19, x20, [sp], #16\n ldp x29, x30, [sp], #16\n ret\n//@end\n//@seg d1_isqrt\nd1_isqrt:\n mov x3, #0\n mov x4, #0\n mov x5, #1\nd1_isqrt_loop:\n cmp x3, x0\n b.hi d1_isqrt_done\n cmp x3, x5\n b.lo d1_isqrt_store\n add x4, x4, #1\n add x6, x4, x4\n add x6, x6, #1\n add x5, x5, x6\nd1_isqrt_store:\n str x4, [x1, x3, lsl #3]\n add x3, x3, #1\n b d1_isqrt_loop\nd1_isqrt_done:\n ret\n//@end\n'
def verify_d1_concrete_blocks():
	o='d1_return';n='d1_leaf';m='d1_enum';l='d1_';a='d1_isqrt';Q='d1_isqrt_done';import os,tempfile as p;M='arm64-emulation'
	try:
		import v25_verify as O;q,b=p.mkstemp(prefix=l,suffix='.s')
		try:
			with os.fdopen(q,'w',encoding='ascii')as r:r.write(_D1_ASM)
			s,F,z=O.y(b,l)
		finally:
			try:os.unlink(b)
			except OSError:0
		P=O.q(s,F);c=[A for A in P if A[0]=='other'];d={m,n,o,a,Q}
		if c or not d<=set(F):return V(ok=_D,mode=M,bad_ops=c,missing_labels=sorted(d-set(F)))
		G,J,R=1<<20,2<<20,3<<20;S=[]
		for D in A(118):
			L={G+8*A:0 for A in A(D+1)};C=O.W(P,L,{});C.x[0],C.x[1],C.x[30],C.x[31]=D,G,4*F[Q],R;K={};C.run(F[a],{F[Q]},{},K);I=E(K.values());e=12+7*D+4*B.isqrt(D)
			if[L[G+8*A]for A in A(D+1)]!=[B.isqrt(A)for A in A(D+1)]or I!=e or I>8*(D+1)+64:return V(ok=_D,mode=M,builder_failure_A=D,builder_ir=I,builder_formula=e)
			S.append(I)
		def t(a):
			C=[[0]*(a+1)for A in A(8)];C[0][0]=1
			for D in A(1,7):
				for F in A(-B.isqrt(a),B.isqrt(a)+1):
					G=F*F
					for H in A(G,a+1):C[D][H]+=C[D-1][H-G]
			return[E(A)for A in C]
		f=[]
		for D in(1,3,16):
			L={G+8*A:0 for A in A(D+1)};L.update({J+8*A:0 for A in A(8)});C=O.W(P,L,{});C.x[0],C.x[1],C.x[30],C.x[31]=D,G,4*F[Q],R;K={};C.run(F[a],{F[Q]},{},K);C.x[0],C.x[1],C.x[2],C.x[3],C.x[30],C.x[31]=D,0,G,J,0,R;K={};C.run(F[m],set(),{},K);g=[L[J+8*A]for A in A(6)];T=t(D);U=E(T[:6]);W=U-1;X=E(T[:5]);Y,Z=T[5],T[6];I=E(K.values())
			if g[1:]!=[U,W,X,Y,Z]or I!=12*W+24*X+31*Y:return V(ok=_D,mode=M,trace_failure_A=D,got=g,expected=[U,W,X,Y,Z],executed_ir=I)
			f.append(V(A=D,opens=U,steps=W,exits=X,leaves=Y,sixth=Z,executed_ir=I,builder_ir=S[D]))
		def h(rv):C={G:0};C.update({J+8*A:0 for A in A(8)});B=O.W(P,C,{});B.x[19],B.x[21],B.x[22],B.x[30],B.x[31]=rv,G,J,0,R;D={};B.run(F[n],{F[o]},{},D);return C[J+40],C[J+32],E(D.values())
		u,v,i=h(-1);w,x,j=h(0);y=(u,v)==(0,1)and(w,x)==(1,1)and H(i,j)<=32;return V(ok=bool(y),mode=M,program_ops=N(P),builder_cases=N(S),builder_max_ir=H(S),builder_formula=_M,runs=f,empty_leaf_ir=i,zero_leaf_ir=j,measured_step_ir=12,measured_parent_ir=24,measured_leaf_ir=31,charged_step_ir=14,charged_parent_ir=25,charged_leaf_ir=32)
	except Exception as k:return V(ok=_D,mode=M,error=type(k).__name__+': '+str(k))
def desc_b1_6d6d_cost(R_,J_,U_R,sh,sc,zr,q2,cy,cl,cb,ch,daf,K=64):
	import math as C;G=R_,J_,sh,sc,zr,q2,cl,cb,ch,K
	if G in _DB1C:return _DB1C[G]
	W,N,H=_d6_tabs();A=R_*R_;O=.21875+148./(.7087*R_)if q2 else cy;X=2.*C.log(J_/8.)*sh+sc+zr+O;D=sorted({int(round(A*(B+1)/K))for B in range(K)})
	if D[-1]!=A:D.append(A)
	P=-1;Q=R=0
	for E in D:Q+=sum(W[A]for A in range(A-E,A-P))*N[E];R+=2*H[E];P=E
	I=.5*Q/U_R;J=N[A];S=.5*J+_C;F=X,8,_C,_B,0
	for B in range(12,40):
		if B>=J_:break
		T=2.*2.**daf(B);U=2.52*2.**(2*B)/(2.*B*C.log(2.));L=8.*J*T+16.*U
		if L>2.**90:continue
		M=max(1,C.ceil(L/2.**58))
		if M>1<<27:continue
		V=(2.*C.log(B/8.)+.01)*(I*ch*1.004)+2.*C.log(J_/B)*sh+I*(sc+zr)+O+(T*(2.*cl*J+_D1_ROW_IR*(R+H[A])+(cb+16.)*S+_D1_ROW_IR*H[A])+16.*(len(D)+1)*U+128.*M*S)/U_R
		if V<F[0]:F=V,B,I,C.log2(L),M
	_DB1C[G]=F;return F
def verify_desc_b1_6d6d(M,D_,fast=_D):
	q='kernels';I=fast;import math as r;D=D_;W={int(A):B for(A,B)in M.load_data()[_I]['cells'].items()};s,t,A2=_d6_tabs();X=verify_d6_tabs(full=not I);Y=verify_d1_block_certificate();Z=dict(ok=True,mode='deferred-full-only',command=q)if I else verify_d1_concrete_blocks();O=_A;J=_B;K=0;a={}
	for B in(2,10,35,58,67,80,103,117)if I else range(2,118):
		A=B*B;O&=(sum(s[B]*t[A-B]for B in range(A+1))-1)//2==W[B];u,v,w,b,c=desc_b1_6d6d_cost(B,59.,W[B],D.SIEVE_HIT,D.SCAN,D.ZERO,D.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,D.DA);J=max(J,b);K=max(K,c)
		if B in(35,58,67,80,103,117):a[str(B)]=dict(cost=round(u,3),p1=v,ov=round(w,4),stor_log2=round(b,2),lnodes=c)
	def x(r2):
		B=[]
		def C(i,rm,cu):
			if i==6:B.append((r2-rm,tuple(cu)));return
			D=r.isqrt(rm)
			for A in range(-D,D+1):C(i+1,rm-A*A,cu+[A])
		C(0,r2,[]);return B
	d=lambda v:next((A>0 for A in v if A),_D);P=_A;e=0;f=(0,)*6
	for(g,y)in()if I else((2,(4,)),(3,(4,8))):
		A=g*g;Q=x(A);h=[(A,B)for(A,B)in Q if A>0 and d(B)];i=[A for(B,A)in Q if B>0 and d(A)]
		for(E,j)in((257,(1,3,5,7,11,13,17,19,23,29,31,37)),(263,(0,0,0,0,0,0,2,5,7,11,13,17)),(509,(11,22,33,44,55,66,77,88,99,111,123,135))):
			k,R=j[:6],j[6:];S={(f,A)for A in i if sum(A*B for(A,B)in zip(R,A))%E==0};L=sorted((B,A,sum(A*B for(A,B)in zip(R,A))%E)for(B,A)in Q)
			for(N,F)in h:
				z=-sum(A*B for(A,B)in zip(k,F))%E
				for(G,H,T)in L:
					if G>A-N:break
					if T==z:S.add((F,H))
			for l in y:
				U=sorted({int(round(A*(B+1)/l))for B in range(l)})
				if U[-1]!=A:U.append(A)
				m={(f,A)for A in i if sum(A*B for(A,B)in zip(R,A))%E==0};n=0;o=-1;p={};C=0;A0=len(L)
				for V in U:
					while C<A0 and L[C][0]<=V:G,H,T=L[C];p.setdefault(T,[]).append((C,G,H));C+=1
					for(N,F)in h:
						if A-V<=N<=A-o-1:
							for(A1,G,H)in p.get(-sum(A*B for(A,B)in zip(k,F))%E,()):
								n+=A1>=C
								if N+G<=A:m.add((F,H))
					o=V
				P&=S==m and n==0;e+=len(S)
	return dict(ok=bool(O and P and X[_K]and Y[_K]and Z[_K]and J<=8e1 and K<1<<27),mode=_J,exact_116_radii_id_ok=O,live_12d_halfball_sieve_ok=P,live_hits_checked=e,full_command=q,d6_tables=X,d1_block_certificate=Y,d1_concrete=Z,max_stor_log2=round(J,2),max_lnodes=K,samples=a)
def verify_cells_theta(desc_data,rmax=117):
	L=desc_data;C_=rmax;from math import sumprod as c,pi as e,sqrt as sq;A_=C_*C_;J=[0]*(A_+1);F_=0
	while F_*F_<=A_:J[F_*F_]+=1 if F_==0 else 2;F_+=1
	R_=[x for(x,y)in enumerate(J)if y];K=[0]*(A_+1)
	for g in R_:
		for m in R_:
			if g+m>A_:break
			K[g+m]+=J[g]*J[m]
	def S_(a,b):f=lambda z:int.from_bytes(b''.join(x.to_bytes(5,'little')for x in z),'little');d=(f(a)*f(b)&(1<<40*(A_+1))-1).to_bytes(5*(A_+1),'little');return[int.from_bytes(d[5*x:5*x+5],'little')for x in range(A_+1)]
	T=S_(S_(K,K),K);N_=[0]*(A_+1);U_=0
	for g in range(A_+1):U_+=T[g];N_[g]=U_
	O={x:(c(T[:x*x+1],N_[x*x::-1])-1)//2 for x in range(2,C_+1)};H_={int(x):y for(x,y)in L['cells'].items()};E_=sorted(x for x in H_ if 2<=x<=C_);V_=all(H_[x]==O[x]for x in E_);I_=sorted({x[7]for x in L['plan59']});X_=all(type(x)is int and x in H_ and 2<=x<=C_ for x in I_);Y_=dict(H_);Y_[E_[len(E_)//2]]+=1;Z_=not all(Y_[x]==O[x]for x in E_);b_=all(N_[x*x]<=e**3/6.*(x+sq(6.)/2.)**6 for x in range(2,C_+1));return dict(ok=V_ and X_ and Z_ and b_ and len(E_)>=len(I_),na6_gauss_ub_ok=b_,keys_checked=len(E_),rmax=C_,largest_key_checked=E_[-1],all_keys_exact=V_,plan_rows=len(L['plan59']),plan_radii=len(I_),plan_radius_min=I_[0],plan_radius_max=I_[-1],plan_radii_all_checked_keys=X_,control_off_by_one_detected=Z_,unchecked_keys_above_rmax=[x for x in sorted(H_)if x>C_],cells4=H_[4],cells4_theta=O[4])