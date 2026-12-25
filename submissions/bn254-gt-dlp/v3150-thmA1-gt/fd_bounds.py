_c=range;_d=sorted;_e=round
_b='little'
_K='ok';_J='inc_k64_2pass_prefix_bucket';_I='descent';_G='kernels_v32.s';_F='.L';_E='B';_D=False;_C=1.;_B=.0;_A=True;A4=tuple;k=_C;j=list;W=all;V=dict;U=enumerate;J=pow;O=_B;T='r2_0_max_log2';R=int;A2='eps';M='WR';K='D1';N=len;L=min;D=None;G=_e;F=float;E=sum;H=max;A=_c;import math as B,random,sys,time;from operator import mul as DK;from fractions import Fraction as Fr;import stor_bound as A5;o=1<<32;q=1<<38;I=(1<<64)-1;C=Fr(753729000)*Fr(11,16)**11;A6=R(2.**46.33)+2;A7=Fr(15,16)-Fr(1,4);t=C/A6;AG=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
def _9(q,p=60):q=Fr(q);A=q.numerator<<2*p;C=-(-A//q.denominator);return Fr(B.isqrt(C)+1,1<<p)
def J5(q,p=60):q=Fr(q);return Fr(B.isqrt((q.numerator<<2*p)//q.denominator),1<<p)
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
def d(n,l=A7,k=t,m=400):
	Y=l;Z=m;J=k;K=_9(n);F=[D]*12
	for G in A(0,11):
		a={A:_9(Fr(1)/Y**(A-G))for A in A(G+1,12)};M={}
		for H in A(11,G,-1):M[H]=a[H]+Fr(3,2)+E((M[A]+1)/2 for A in A(H+1,12))
		U={}
		for H in A(11,G,-1):d=E(M[A]for A in A(H+1,12))+1;U[H]=E(U[A]for A in A(H+1,12))/2+d/o+K*(a[H]+Fr(1,64)+Fr(1,1<<20))
		e=E(M.values())+1;f=E(U.values());F[G]=(e+f)/o
	F[11]=Fr(1,o);W={}
	for G in A(2,12):X=1+(1<<19)*F[G];W[G]=((1<<20)*X*(1+Fr(1,1<<37))+2*X*X+2)/q
	b=E(W.values());C=K*_9(1+Fr(1,4096)+Fr(1,1<<38))+F[1]
	def O(b):A=_9(Fr(1)/b);B=Fr(1)/b;D=(2*C*A+1)**2+937*(2*C*A)+1+(1+Fr(1,1<<26))*C*C*B+2*C*A+4+(1<<20)*C;return D/q+F[1]*(6*C+2+F[1])
	def g(Fv,b0):A=(1+Fv)*(1+Fr(1,q))+b0/4096;return b+(K*_9(A)+F[0])**2-1
	I=[];i=J5(J5(J5(Fr(1)/J)));h=Fr(1)+Fr(1,Z//8 if Z>=16 else 2);P=J
	while P<1:I.append(P);P=P*h
	I.append(Fr(1));Q=D
	for R in A(N(I)-1):
		c=g(O(I[R]),L(Fr(1),I[R+1]/Y))
		if Q is D or c>Q[0]:Q=c,I[R],I[R+1]
	S={};S['R1K1_max_log2']=B.log2((1<<39)*(2*C+1)*o*F[1]+(1<<33));S[T]=B.log2((1+O(J))*(Fr(4096)/J+Fr(1,1<<26))+1);S['dr1_max_log2']=B.log2(q*(2*C+2)+q);return V(sL=K,z=F,e=W,D1=b,W=C,Fb=O,eps=Q[0],F_lo=O(J),npts=N(I),WR=S)
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];P=Fr(11,16);y=1960
def AH(M):
	M=[[Fr(A)for A in A]for A in M];D=Fr(1)
	for B in A(N(M)):
		D*=M[B][B]
		for C in A(B+1,N(M)):E=M[C][B]/M[B][B];M[C]=[A-E*B for(A,B)in zip(M[C],M[B])]
	return D
def DE():
	D=[[Fr(G6[A][B])for B in _c(6)]for A in _c(6)];F=[Fr(0)]*6;G=[[Fr(1 if A==B else 0)for B in _c(6)]for A in _c(6)]
	for A in _c(6):
		F[A]=D[A][A]
		for C in _c(A+1,6):G[A][C]=D[A][C]/F[A]
		for C in _c(A+1,6):
			for H in _c(C,6):D[C][H]-=F[A]*G[A][C]*G[A][H];D[H][C]=D[C][H]
	K=[Fr(753729)];I=[]
	def J(i,r,x):
		if i<0:
			if any(x):I.append(E(x[A]*G6[A][B]*x[B]for A in _c(6)for B in _c(6)))
			return
		A=E(G[i][A]*x[A]for A in _c(i+1,6));C=r/F[i];D=B.isqrt(C.numerator//C.denominator)+2
		for H in _c(B.floor(-A)-D,B.ceil(-A)+D+1):
			K=F[i]*(H+A)**2
			if K<=r:x[i]=H;J(i-1,r-K,x)
	J(5,K[0],[0]*6);return len(I)==2 and L(I)==753729
def DD(L_,a,z_,sb=1):C=a;A=L_;B=A+z_+sb;E=H(0,L(A,B-C));J=A-E;I=E*C+J*(2*B-E-A+1)//2;F=C-z_;D=H(0,A-1);G=H(0,L(D,A-F));K=D-G;M=G*F+K*(2*A-G-D+1)//2;N=7*E;O=7*(3*A+H(0,B-C));P=7*(3*A+H(0,A-F));Q=5*(B//2)+5+(B&1)+1+16*A+6*I+14*A+N+2+15*A+6*I+14*A+O+41+12*H(0,B-A)+6*H(0,B-C)+(8*A+10 if sb else 4*A+7 if z_>0 else 6)+2+7*A+12*D+6*M+14*D+P+6;return 13+2*Q+6*(A//2)+7+2*(A&1)
def Nl(L_,a):return H(DD(L_,a,A,1)for A in _c(a))
def e():
	I=Fr(1<<128)*Fr(1764)**6*Fr(1000)**6*AH(G6)**2;J=Fr(1764)*Fr(364,1)**2*196608-1;E=Fr(2764)*753729;F=[]
	for C in A(12):
		D=Fr(1)
		for K in A(C):D*=P**K*E
		for G in A(C,12):D*=H(P**G*E,P**(G-C)*J)
		F.append(B.log2(D/I))
	return F
def AC(a,e,R2,pad,d=1024):
	B=d;D=[1]+[0]*B
	for M in A(e,12):
		N=P**(M-a);I=[];J=0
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
def AI(e,a,d):B=1+e[K]+Fr(12,1<<38);C=e['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=a+Fr(1,1<<31);return E(AC(A,A+1,C,D,2048)for A in A(12)if d[A]<=0)
def f(e,a,d):B=1+e[K]+Fr(12,1<<38);C=e['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=a+Fr(1,1<<31);return E(AC(B,E+1,C,D,1024)for B in A(12)if d[B]<=0 for E in A(B+1,12))
AD=99;X=R(2.**25.79)
def AJ():
	D=(Fr(1)+Fr(1,1<<26))**2;E=0
	for F in(0,1,2,3,7,15,63,1024,(1<<20)-1,(1<<36)-1,(1<<37)-1):
		C=F+1;A=B.isqrt(C<<52)+1
		if A*A<=C<<52 or Fr(A*A,C<<52)>D:E+=1
	return E,D
def g(a):
	D=_9(1+a);F=[_9(Fr(1)/A7**A)for A in A(12)];B=[Fr(0)]*12
	for C in A(11,-1,-1):B[C]=D+Fr(1,2)+E(Fr(1,2)*B[A]*F[A-C]for A in A(C+1,12))
	G=Fr(1)/J5(t);return[B[A]*G for A in A(12)]
def h(a):
	G=a;D=6;B=[[Fr(G6[B][A])for A in A(D)]+[Fr(R(B==A))for A in A(D)]for B in A(D)]
	for C in A(D):
		L=next(A for A in A(C,D)if B[A][C]!=0);B[C],B[L]=B[L],B[C];T=B[C][C];B[C]=[A/T for A in B[C]]
		for F in A(D):
			if F!=C and B[F][C]:U=B[F][C];B[F]=[B[F][A]-U*B[C][A]for A in A(2*D)]
	M=H(B[A][D+A]for A in A(D));V=_9((1+G)*Fr(A6,1000)*M);W=_9(1+G);N=[_9(Fr(1)/A7**A)for A in A(12)];I=[Fr(0)]*12
	for J in A(11,-1,-1):I[J]=W+Fr(1,2)+E(Fr(1,2)*I[A]*N[A-J]for A in A(J+1,12))
	K=Fr(1)+G
	for O in A(1,12):
		P=Fr(0)
		for X in A(O):Q=E(Fr(1,2)*I[A]*N[A-X]for A in A(O,12));P+=Q*Q
		S=1+G+P
		if S>K:K=S
	Y=(_9(K)+_9(Fr(5,4)))*_9(Fr(A6,1000)*M);return V,Y
def AK():return 1940
def i():
	C=D;L=_9(Fr(1)/t)+Fr(3,2);F={}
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
	k=B.log2;global A3
	if A3:return A3
	S=time.time();U,a,b=c();W,Y=AJ();C=d(Y);J=i();P=k((1+C[K])*(Fr(4096)/t+Fr(1,1<<26))+1);C[M]['r2_k1_max_log2']=P;Q=g(H(C[A2],A5._6));j=H(k(A)for A in Q);D=V(z_max_log2=k(H(C['z'][:11])),delta1_levels_11_to_2=F(C[K]),eps_or_bound=F(C[A2]));E=e();I=AI(C,J[4],E);N=f(C,J[4],E);R=AK();Z,O=h(H(C[A2],A5._6));D.update(lemma_e_log2_margin_k0_k3=[G(A,3)for A in E[:4]],exact_levels_possible=[A for A in A(12)if E[A]<=0],exact_nodes_per_orbit_max=I,exact_nodes_log2=G(k(I),3),exact_node_ops=R,exact_node_price_charged=y,exact_per_orbit_ir_log2=G(k(I*y),3),fp_nodes_above_exact_max=N,exact_level_work_ir=I*y+N*AD,exact_level_allowance_ir=X,swar21_leaf_coord_ub=G(F(Z),2),swar21_max_coord_ub=G(F(O),2),swar21_zero_overflow_ok=O<1<<20);D[_K]=U==0 and W==0 and C[M][T]<37. and P<37. and H(Q)<1<<22 and C[A2]<=A5._6 and J[0]>0 and L(E[:3])>0 and DE()and R<=y and I*y+N*AD+450<=X and O<1<<20;D['seconds']=G(time.time()-S,3);A3=D;return D
from pathlib import Path;A8=116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1;A9=87*(1<<56)+1,58*(1<<56)+1,27*(1<<56)+1;AA=173221,733621,890041,1193404,1935612,2780144;AF=A4(A+1 for A in AA)
def Kp(Y):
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
AB={};NV=A4(ord(A)for A in':::;;;;<<<<===>>>>>>>???@@@AAAAAABBBCCCDDDDDDE');NU=A4(ord(A)for A in':;;;;;<<<<===>>>>>????@@@AAAABBBBBCCCCCDDEEEEE')
def _t(rows,a1,LB,x_ea,nA,nB,kA,tau1,a0=(),sc=2):
	q=a1;i=sc;a=nA;P=rows;C=kA;A1=A4((F(A),F(B))for(A,B)in a0);A2=A4(P),A4(q),LB,x_ea,a,nB,C,tau1,A1,i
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
		for(k,(A5,O))in _d(AY.items()):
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
	for(J,(T,A8))in _d(w.items()):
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
def boot_gate_knapsack(rows,h,LB,x_ea,nA,nB,kA,tau1,d=D,f=D,a=D,e=D):
	E=e;F=a;A=f;B=d;C=[]
	if F is not D and E is not D and B is not D and A is not D:C.append((F,E))
	if B is not D and A is not D:C.append((B,A))
	return _t(rows,h,LB,x_ea,nA,nB,kA,tau1,A4(C))
_eH={}
def Q(a,b,t=D):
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
	if t is not D:
		if t<=0:return[]
		if t-1<I:I=t-1
	if G+C>I:return[]
	H=L(H,I-C);E=L(E,I-G)
	if H-G<E-C:a,b=b,a;G,H,C,E=C,E,G,H
	i=H-G+1;e=E-C+1;M=[O]*(I+1);S=G+C
	if i>=48 and e>=48:
		from array import array as _a;h=a[G:H+1];l=max(h);n=(id(b),C,E);c=_eH.get(n)
		if c is None:
			g=b[C:E+1];j=max(g)
			if j>O and min(g)>=O:d=25-B.frexp(j)[1];f=B.ldexp(k,d);c=(d,int.from_bytes(_a('Q',map(_e,map(f.__mul__,g))),_b))
			else:c=False
			if N(_eH)>64:_eH.clear()
			_eH[n]=c
		if c and l>O and min(h)>=O:d,o=c;m=25-B.frexp(l)[1];q=B.ldexp(k,m);p=int.from_bytes(_a('Q',map(_e,map(q.__mul__,h))),_b)*o;r=L(I+1-S,i+e-1);s=B.ldexp(k,-m-d);M[S:S+r]=map(s.__mul__,memoryview(p.to_bytes((i+e)*8,_b)).cast('Q')[:r]);return M
	R=b[C:E+1][::-1];W=e;V=L(I+1,G+E);T=L(I+1,H+C+1);U=B.sumprod
	for F in A(S,V):J=H if H<F-C else F-C;M[F]=U(a[G:J+1],R[E-(F-G):E-(F-J)+1])
	if V<T:M[V:T]=[U(a[K:K+W],R)for K in A(V-E,T-E)]
	for F in A(S if S>T else T,I+1):K=G if G>F-E else F-E;J=H if H<F-C else F-C;M[F]=U(a[K:J+1],R[E-(F-K):E-(F-J)+1])
	return M
def Nb(b,n,l,kA,o,m,t1,h,i=D):
	e=h;V=kA;J=o;H=(n-b)/J;R=[B.log1p(H/(b+A*H))for A in A(J)];f=[R[A]if A<m else O for A in A(J)];g=[R[A]if A>=l else O for A in A(J)];S=[m]+[A[0]for A in e]+[l];W=[t1]+[A[1]for A in e];T=N(W)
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
def Oj(a,d,c,h,i,e,g,f):
	D=a;E={0:k};J=[B.log1p(d/(D+A*d))*1.0001 if h<=A<i else O for A in A(c)];C=[k];s=sum(J)
	for F in A(1,R(e//g)+2):
		H=R((e-F*D)/d)+1
		if H<=0:break
		C=[A/F for A in Q(C,J,H+1)]
		if not C or(max(C)<=1e-18 and s<=F):break
		for(K,I)in U(C):
			if I>1e-18:
				G=R(B.floor(F*D+K*d))&~7
				if G<=e:E[G]=E.get(G,O)+I
	return j(E.items())
def AL(p):import stor_bound as A;return A._s(p)
def A1(i,r,m):import stor_bound as A;return A._r(i,r,m,ps=4,r0=None,mx=500000)[:3]
def JH(a2,a0,a1):
	import desc_w2 as AA;AQ='phi_dag_one';AR='w_dag_one';r='c_det_one_wc';s=a0;t='phi_dag_one_wc';u='w_dag_one_wc';I=a2;from itertools import combinations_with_replacement as Af;c=I['boot_knap'];AS=c['params'];S=[A4(A)for A in c['rows']];AB,AT,d,_=AA._aU(s['boot']);AU,h=AA._bB(s['ea']);AV=s['plan59'];T=6e1;v=(AB-T)/96.;i=T+AU*v;Z=T+AT*v;U=F(AB);AW=AS==V(LB=T,x_ea=i,nA=Z,nB=U,kA=d,tau=h)and I['lb']==T;AX=S==_d((A[0],A[1])for A in AV if A[2]=='g'and A[0]>=T)and S[0][0]==T and W(S[A][1]==S[A+1][0]for A in A(N(S)-1))and S[-1][1]>=U;k=lambda vs,lm:H([B for((A,C),B)in zip(S,vs)if A<lm-1e-09]+[_B]);w=lambda vs:d*k(vs,Z)+k(vs,U);x,y,AC=c['w_vals'],c['phi_vals'],c['c_vals'];AY=abs(I[u]-w(x)-I.get('bbw',_B))<=1e-12*H(_C,I[u])and abs(I[t]-w(y)-I.get('bbp',_B))<=1e-12*H(_C,I[t])and abs(I[r]-w(AC)-I.get('bbc',_B))<=1e-12*H(_C,I[r])
	def g(rs,cf,vs,vl,xe_,na_,nb_,k_,t1_,fl,gs=(),sc=2):
		G=na_;I=cf;C=(lambda z:B.floor(sc*z))if fl else F;J=[rs[A]for A in I['A']];A=rs[I[_E]]if I[_E]is not D else D;K=N(J)<=k_ and W(A<G for(A,B)in J)and(A is D or A[1]>G and A[0]<nb_)and E(0 if A<xe_ else C(A)for(A,B)in J)+(C(H(A[0],G))if A else 0)<=C(t1_)
		for(L,M)in gs:K&=E(0 if A<L else C(A)for(A,B)in J)+(0 if not A or H(A[0],G)<L else C(H(A[0],G)))<=C(M)
		return K and E(Fr(vs[A])for A in I['A'])+(Fr(vs[I[_E]])if A else 0)==vl
	def a(rs,vs,xe_,na_,nb_,k_,t1_,fl,gs=()):
		M=na_;T=[Fr(A)for A in vs];I=1
		for U in T:I=I*U.denominator//B.gcd(I,U.denominator)
		V=[R(A*I)for A in T];O=(lambda z:B.floor(2*z))if fl else F;X=lambda a,lo:0 if a<lo else O(a);P=[xe_]+[A for(A,B)in gs];Q=[O(t1_)]+[O(A)for(B,A)in gs];C=N(P);L={}
		for((J,g),K)in zip(rs,V):
			if J<M:
				D=A4(X(J,A)for A in P)
				if D not in L or K>L[D]:L[D]=K
		S=_d(L.items());G={}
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
	z=a1(T,v);AD=AE=AF=_A;AG={}
	for(AZ,l,AH,A0,A1)in(('w',x,I[AR],I[u],I.get('bbw',_B)),('phi',y,I[AQ],I[t],I.get('bbp',_B)),('c_det',AC,I['c_det_one'],I[r],I.get('bbc',_B))):AI=c.get('sc',2);G,b=_t(S,l,T,i,Z,U,d,h,z,sc=AI);A2=F(G);Aa=B.nextafter(A2,B.inf)if Fr(A2)<G else A2;AD&=abs(AH-((L(Aa,A0-A1)if c['on']else A0-A1)+A1))<=1e-12*H(_C,abs(AH));AE&=g(S,b,l,G,i,Z,U,d,h,_A,z,AI);AF&=G<=Fr(d)*Fr(k(l,Z))+Fr(k(l,U));AG[AZ]=V(bound=F(G),ratio=F(G)/A0)
	A3=[A for A in A(N(S))if S[A][0]>=160];AJ=[S[A]for A in A3];X=[(5*A,5*A+5)for A in A(7)];e=[4.,2e1,7.,3e1,1e2,3.,4e1];Ab=[(AJ,[x[A]for A in A3],160.5,Z,U,4,660),(AJ,[y[A]for A in A3],160.5,Z,U,4,580),(X,[4.,_C,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(X,[4.,_C,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(X,e,5.,2e1,3e1,3,41),(X,e,5.,2e1,3e1,3,33),(X,[.25]*7,3.,18.,3e1,3,41)];A5=A6=AK=_A
	for(M,P,K,C,J,O,Q)in Ab:G,b=_t(M,P,M[0][0],K,C,J,O,Q);A5&=G==a(M,P,K,C,J,O,Q,_A)and G>=a(M,P,K,C,J,O,Q,_D);A6&=g(M,b,P,G,K,C,J,O,Q,_A);AK&=G<_t(M,P,M[0][0],K,C,J,O,O*C+J)[0]or P[0]==.25
	for m in(((1e1,33.),(15.,25.)),((12.,35.),(18.,22.)),((15.,2e1),),((7.,38.),(1e1,33.),(13.,28.),(16.,22.),(19.,18.))):G,b=_t(X,e,_B,5.,2e1,3e1,3,41,m);A5&=G==a(X,e,5.,2e1,3e1,3,41,_A,m)and G>=a(X,e,5.,2e1,3e1,3,41,_D,m);A6&=g(X,b,e,G,5.,2e1,3e1,3,41,_A,m)
	n=48;A7=[20261126]
	def Y(n):A7[0]=A7[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(A7[0]>>33)%n
	def A8(bd,a,z_,q):
		A=[A for A in bd if a<=A<=z_]
		if A and Y(2):return A[Y(N(A))]
		C=B.ceil(a*q);return(C+Y(B.floor(z_*q)-C+1))/q
	o=_A;AL=AM=AN=0
	for Ac in A(n):
		AO=[1+Y(4)for A in A(5+Y(4))];A9=[0]
		for Ad in AO:A9.append(A9[-1]+Ad)
		f=[A/2. for A in A9];M=[(f[A],f[A+1])for A in A(N(AO))];AP=f[-1];J=A8(f,AP/2.+.5,AP,2);C=A8(f,.5,J-.5,2);K=A8(f,_B,C,4);O=1+Y(3);Q=(1+Y(R(O*C+J)))/2.;P=[(Y(9)if Y(5)else 0)/4. for A in M];G,b=_t(M,P,_B,K,C,J,O,Q);o&=G==a(M,P,K,C,J,O,Q,_A)and G>=a(M,P,K,C,J,O,Q,_D)and g(M,b,P,G,K,C,J,O,Q,_A);AL+=G<_t(M,P,_B,K,C,J,O,O*C+J)[0];AM+=b[_E]is not D;AN+=any(A%1!=0 for A in(K,C,J,Q))
		if Ac<16 and C-K>=2.:p=A4((K+(A+1)*(C-K)/5.,Q*(_C-.12*(A+1)))for A in A(4));q,Ae=_t(M,P,_B,K,C,J,O,Q,p);o&=q==a(M,P,K,C,J,O,Q,_A,p)and q>=a(M,P,K,C,J,O,Q,_D,p)and g(M,Ae,P,q,K,C,J,O,Q,_A,p)and q<=G
	o&=AL>=n//3 and AM>=n//4 and AN>=n//4;return V(ok=bool(AW and AX and AY and AD and AE and AF and A5 and A6 and AK and o),bounds=AG,tau=h,kA=d,x_ea=i,nA=Z,nB=U,n_gates=1+N(z))
DB={};Od={};DC={}
def KU(mx=13689):
	A=mx
	if A<13689:F,G,H=KU(13689);return F[:A+1],G[:A+1],H[:A+1]
	if A in DB:return DB[A]
	import math as N;B=32;C=(1<<B*(A+1))-1;K=(1<<B)-1;D=1
	for O in _c(1,N.isqrt(A)+1):D+=2<<B*O*O
	from itertools import accumulate as _a;E=D*D&C;I=E*D&C;W=E*E&C;P=I*E&C;X=I*I&C;b=(A+1)*4;m=lambda y:memoryview(y.to_bytes(b,_b)).cast('I');F=list(m(X));G=list(_a(F));v=m(P);H=list(_a(v));q=N.isqrt(A)+1;DC[A]=[[y[M*M]for M in _c(q)]for Y in(1,D,E,I,W,P)for y in(list(_a(v if Y is P else m(Y))),)];DB[A]=F,G,H;return DB[A]
def DF(full=_D):
	Q,R,G=KU();I=13689;K=G[3364]==3455925421 and G[I]==115410536595 and G[0]==1 and G[1]==11 and G[2]==51
	if not full:return V(ok=bool(K),mode='anchors')
	D=[[0]*(I+1)for A in A(7)];D[0][0]=1
	for C in A(I+1):D[1][C]=(1 if C==0 else 2)if B.isqrt(C)**2==C else 0
	for J in A(2,7):
		M,S=D[J-1],D[J]
		for C in A(I+1):S[C]=M[C]+2*E(M[C-A*A]for A in A(1,B.isqrt(C)+1))
	L=[]
	for J in A(7):
		N=0;O=[]
		for C in A(I+1):N+=D[J][C];O.append(N)
		L.append(O)
	for C in A(I+1):K&=Q[C]==D[6][C]and R[C]==L[6][C]and G[C]==L[5][C]
	for F in A(118):
		for J in A(6):K&=DC[I][J][F]==L[J][F*F]
	T,U=H(D[5]),H(D[6]);K&=T<1<<32 and U<1<<32;from itertools import product as W;P=[0]*17
	for X in W(A(-4,5),repeat=5):
		C=E(A*A for A in X)
		if C<=16:P[C]+=1
	for F in A(5):K&=E(P[:F*F+1])==G[F*F]
	return V(ok=bool(K),mode='independent-convolution-and-brute-force')
def DG():
	Y,a,M=KU();U=DC[13689];O=_A;I=W=P=X=0;J=Q=1
	for C in A(2,118):
		D=C*C;F=_d({R(G(D*(A+1)/64))for A in A(64)})
		if F[-1]!=D:F.append(D)
		B=2*E(M[A]for A in F)+2*M[D];H=2*(N(F)+1)*E(U[A][C]for A in A(6));S=2*(N(F)+1);T=16*(D+1)+64;K=32*S+24*(H-S)+48*(H-B)+80*B+T+DH;L=448*B;O&=B>0 and H>=B and 12+7*D+4*C<=T and K<=L
		if K*J>I*L:I,J,W=K,L,C
		if H*Q>P*B:P,Q,X=H,B,C
	return V(ok=bool(O),lhs=I,rhs=J)
_0=448;DH=4096
def DJ():return V(ok=_A,mode='d1_enum_w4_superseded')
def Js(e,d,a,sh,sc,f,k,n,m,l,i,h,K=64):
	import math as C,model_bn254_v6 as X;G=48 if getattr(X,'_bb',False)else _0;H=e,d,sh,sc,f,k,m,l,i,K,G
	if H in Od:return Od[H]
	Y,O,I=KU();A=e*e;P=.21875+148./(.7087*e)if k else n;Z=2.*C.log(d/8.)*sh+sc+f+P;D=_d({int(_e(A*(B+1)/K))for B in _c(K)})
	if D[-1]!=A:D.append(A)
	Q=-1;R=S=0
	for E in D:R+=sum(Y[A]for A in _c(A-E,A-Q))*O[E];S+=2*I[E];Q=E
	J=.5*R/a;L=O[A];T=.5*L+_C;F=Z,8,_C,_B,0
	for B in _c(12,40):
		if B>=d:break
		U=2.*2.**h(B);V=2.52*2.**(2*B)/(2.*B*C.log(2.));M=8.*L*U+16.*V
		if M>2.**90:continue
		N=max(1,C.ceil(M/2.**58))
		if N>1<<27:continue
		W=(2.*C.log(B/8.)+.01)*(J*i*1.004)+2.*C.log(d/B)*sh+J*(sc+f)+P+(U*(2.*m*L+G*(S+I[A])+(l+16.)*T+G*I[A])+16.*(len(D)+1)*V+128.*N*T)/a
		if W<F[0]:F=W,B,J,C.log2(M),N
	Od[H]=F;return F
def Ll(M,D_,a0=_D):
	I=a0;import math as k;D=D_;U={int(A):B for(A,B)in M.load_data()[_I]['cells'].items()};l,m,A1=KU();n=DF(full=not I);o=DG();p=dict(ok=True,mode='deferred-full-only')if I else DJ();V=_A;L=_B;N=0;q={}
	for B in(2,10,35,58,67,80,103,117)if I else _c(2,118):
		A=B*B;V&=(sum(l[B]*m[A-B]for B in _c(A+1))-1)//2==U[B];r,s,t,W,u=Js(B,59.,U[B],D.SIEVE_HIT,D.SCAN,D.ZERO,D.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.Jf,M.Il,D.DA);L=max(L,W);N=max(N,u)
		if B in(35,58,67,80,103,117):q[str(B)]=dict(cost=_e(r,3),p1=s,ov=_e(t,4),stor_log2=_e(W,2))
	def v(r2):
		B=[]
		def C(i,rm,cu):
			if i==6:B.append((r2-rm,tuple(cu)));return
			D=k.isqrt(rm)
			for A in _c(-D,D+1):C(i+1,rm-A*A,cu+[A])
		C(0,r2,[]);return B
	X=lambda v:next((A>0 for A in v if A),_D);Y=_A;w=0;Z=(0,)*6
	for(a,x)in()if I else((2,(4,)),(3,(4,8))):
		A=a*a;O=v(A);b=[(A,B)for(A,B)in O if A>0 and X(B)];c=[A for(B,A)in O if B>0 and X(A)]
		for(E,d)in((257,(1,3,5,7,11,13,17,19,23,29,31,37)),(263,(0,0,0,0,0,0,2,5,7,11,13,17)),(509,(11,22,33,44,55,66,77,88,99,111,123,135))):
			e,P=d[:6],d[6:];Q={(Z,A)for A in c if sum(A*B for(A,B)in zip(P,A))%E==0};J=_d((B,A,sum(A*B for(A,B)in zip(P,A))%E)for(B,A)in O)
			for(K,F)in b:
				y=-sum(A*B for(A,B)in zip(e,F))%E
				for(G,H,R)in J:
					if G>A-K:break
					if R==y:Q.add((F,H))
			for f in x:
				S=_d({int(_e(A*(B+1)/f))for B in _c(f)})
				if S[-1]!=A:S.append(A)
				g={(Z,A)for A in c if sum(A*B for(A,B)in zip(P,A))%E==0};h=0;i=-1;j={};C=0;z=len(J)
				for T in S:
					while C<z and J[C][0]<=T:G,H,R=J[C];j.setdefault(R,[]).append((C,G,H));C+=1
					for(K,F)in b:
						if A-T<=K<=A-i-1:
							for(A0,G,H)in j.get(-sum(A*B for(A,B)in zip(e,F))%E,()):
								h+=A0>=C
								if K+G<=A:g.add((F,H))
					i=T
				Y&=Q==g and h==0;w+=len(Q)
	return dict(ok=bool(V and Y and n[_K]and o[_K]and p[_K]and L<=8e1 and N<1<<27),mode=_J)
def _ta1_p(n):
	s=bytearray(b'\x01')*(n+1);s[0]=s[1]=0
	for i in range(2,int(n**0.5)+1):
		if s[i]:s[i*i:n+1:i]=bytearray((n-i*i)//i+1)
	return[i for i in range(2,n+1)if s[i]]
def thm_a1_lb(lg,um=7.35,M=2000,P0=10540000,pr=None,B=80,nb=16):
	import math as _m
	from decimal import Decimal as D,localcontext as L,ROUND_FLOOR as F,ROUND_CEILING as C
	P=50;O=D(1);lgd=D(str(lg));h=O/D(M);N=int(round(um*M));na=_m.nextafter;ex=_m.exp;lo=_m.log;fl=_m.floor;cl=_m.ceil;sp=_m.sumprod
	def fd(x):
		if x<=0:return 0.
		f=float(x);return f if D(f)<=x else na(f,0.)
	def fu(x):
		f=float(x);return f if D(f)>=x else na(f,_m.inf)
	with L() as c:c.prec=P;c.rounding=F;l2l=D(2).ln()-D('1e-44');lyl=lgd*l2l;l19=D('1e19').ln()-D('1e-44')
	with L() as c:c.prec=P;c.rounding=C;l2h=D(2).ln()+D('1e-44');lyh=lgd*l2h
	with L() as c:c.prec=P;c.rounding=F;assert h<l2l/lyh
	yf=2.**float(lgd);Pc=min(P0,int(yf))
	if Pc%2==1 and Pc<int(yf):Pc+=1
	pr=_ta1_p(Pc)if pr is None else pr
	if pr and pr[-1]>Pc:pr=[p for p in pr if p<=Pc]
	lf=float(lyh);Mf=float(M);iM=1./Mf;iML=Mf/lf;mm=int(cl(lo(max(2,Pc))/float(lyl)*Mf))+4;SF=D('0.99999999999')
	for ic in range(0,len(pr),max(1,len(pr)//50)):
		pc=pr[ic]
		with L() as c:c.prec=P;c.rounding=F;we=(D(pc).ln()-D('1e-44'))/(D(pc)*lyh)
		assert D(repr(lo(pc)/(pc*lf)))*SF<=we
	bf=[0.]*mm
	for p in pr:
		lp=lo(p);pk=p;lk=lp
		while pk<=Pc:
			m=int(fl(lk*iML-1e-10))
			if m<1:m=1
			bf[m]+=lp/(pk*lf);pk*=p;lk+=lp
	sn=[(m,fd(D(repr(w))*SF))for m,w in enumerate(bf)if w>0.];m0s,m1s=sn[0][0],sn[-1][0];wr=[0.]*(m1s-m0s+1)
	for m,w in sn:wr[m1s-m]=w
	gam=1.-(len(wr)+16)*2.**-51;assert .999999<gam<1.
	pd_=1.-1e-11;pu_=1.+1e-11;PD=m1s+4;cv=[0.]*(PD+N+1);Pc_=[0.]*(N+1);l0=[0.]*(M+1);yl=fd(lyl);yh=fu(lyh)
	for j in range(M+1):
		tl=ex(j*iM*yl)*(1.-1e-12)
		if tl>=1.:fi=int(tl);v1=1.-1./tl;v2=fi/(fi+1.);l0[j]=(v1 if v1>=v2 else v2)*(1.-1e-12)
	for j in(0,1,M//4,M//2,M):
		with L() as c:c.prec=P;c.rounding=F;tl=(D(j)*h*lyl).exp()-D('1e-44')
		if tl>=O:
			fi=int(tl)
			with L() as c:c.prec=P;c.rounding=F;v1=O-O/tl;v2=D(fi)/D(fi+1);assert l0[j]<=fd(v1 if v1>=v2 else v2)
	Lv=[0.]*(N+1);Lv[0]=1.;Lv[1:M+1]=l0[:M]
	def gc(j):return 0. if j<=2 else(Lv[j]if j-3>=M else(l0[j-3]if j<=M else min(l0[j-3],Lv[j])))
	bm=[]
	if Pc<int(yf):
		with L() as c:c.prec=P;c.rounding=C;m0=int((((D(Pc).ln()+D('1e-44'))/lyl)*D(M)).to_integral_value(rounding=C))
		with L() as c:c.prec=P;c.rounding=F;m19=min(M,int(((l19/lyh)*D(M)).to_integral_value(rounding=F)))
		if m0<m19:
			sp_=m19-m0
			for bi in range(nb):
				ma=m0+(bi*sp_)//nb;mb=m0+((bi+1)*sp_)//nb
				if ma>=mb:continue
				with L() as c:c.prec=P;c.rounding=F;tl=(D(ma)*h*lyl).exp()-D('1e-44');sq=tl.sqrt()
				with L() as c:c.prec=P;c.rounding=C;lth=D(mb)*h*lyh
				assert tl>=D(1423)and lth<=l19
				with L() as c:c.prec=P;c.rounding=C;ed=D('1.95')/sq
				bm.append((ma,mb,max(0.,fd(O-ed)),fu(ed/lyl)))
		if m19<M:
			with L() as c:c.prec=P;c.rounding=F;lt=D(m19)*h*lyl;l4=lt*lt*lt*lt
			with L() as c:c.prec=P;c.rounding=C;ed=D('151.3')/l4
			bm.append((m19,M,max(0.,fd(O-ed)),fu(ed/lyl)))
	iMd=fd(O/D(M));ps_=0.
	for j in range(1,M+1):v=gc(j);cv[PD+j]=v;ps_+=v;Pc_[j]=ps_
	dM=int(round(.25*M))
	with L() as c:c.prec=P;c.rounding=C;ec=(-(D('0.25')*lyl)).exp()+D('1e-44')
	with L() as c:c.prec=P;c.rounding=F;tc=fd((O-ec)/lyh)
	for k in range(M+1,N+1):
		ss=sp(wr,cv[PD+k-m1s:PD+k-m0s+1])*gam;sl=0.
		for ma,mb,om,el in bm:
			if k-mb>=M+2 and k-ma+1<=k-1:
				jl=k-mb+1;jh=k-ma+1;Wl=cv[PD+jh];Wh=cv[PD+jl];rw=Pc_[jh]-Pc_[jl-1]-.5*(Wl+Wh)
				if rw<=0.:continue
				iW=(rw-Pc_[jh]*1e-11)*iMd
				if iW<=0.:continue
				ct=om*iW-el*(Wl+Wh+(Wh-Wl)*pu_)*pu_
			else:
				Wp=cv[PD+k-ma]if k-ma>=0 else 0.;Wl=Wp;iW=0.;tW=0.
				for m in range(ma,mb):
					km=k-m;Wn=(cv[PD+km]if km>=0 else 0.)if m+1==mb else min(cv[PD+km]if km>=0 else 0.,cv[PD+km-1]if km-1>=0 else 0.)
					iW+=.5*(Wp+Wn)*iMd;tW+=abs(Wn-Wp);Wp=Wn
				ct=om*iW*pd_-el*(Wl+Wp+tW*pu_)*pu_
			if ct>0.:sl+=ct
		Sk=(ss+sl)*pd_;uk=k-1
		if uk>=dM:js=uk-dM;t1=tc
		else:js=1;t1=max(0.,((1.-ex(-uk*iM*yl)*(1.+1e-12))/yh)*(1.-1e-12))
		Lp=min(Lv[js],Lv[k-1])if js<=M else Lv[k-1];uh=k*iM*pu_;cc=Sk/(uh-t1)
		vl=(cc if cc<=Lp else(Sk+t1*Lp*pd_)/uh)*pd_;Lv[k]=vl if vl<=Lv[k-1]else Lv[k-1]
		v=Lv[k]if k-3>=M else min(l0[k-3],Lv[k]);cv[PD+k]=v;ps_+=v;Pc_[k]=ps_
	return[x*(1.-1e-12)for x in Lv]
_TA1_C={};_TA1_L=0
def thm_a1_eval(u,yb,M=2000):
	if u<=1.:return 1.-2.**(-u*yb)
	global _TA1_L
	if not _TA1_C:pr=_ta1_p(10540000);_TA1_C[0]=thm_a1_lb('66.0',7.35,M,10540000,pr);_TA1_C[1]=thm_a1_lb('66.25',7.35,M,10540000,pr);_TA1_L=len(_TA1_C[0])
	j=int(u*M)+1;return(_TA1_C[0 if yb<66.1 else 1])[j]if j<_TA1_L else 1e-300
