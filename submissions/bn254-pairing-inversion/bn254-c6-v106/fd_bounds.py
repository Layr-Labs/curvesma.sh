_H='kernels_v32.s'
_G='ld64b'
_F='ret'
_E='//@end'
_D='.L'
_C='B'
_B=False
_A=True
A4=tuple
k=1.
j=list
W=all
V=dict
U=enumerate
J=pow
O=.0
T='r2_0_max_log2'
R=int
A2='eps'
M='WR'
K='D1'
N=len
L=min
D=None
G=round
F=float
E=sum
H=max
A=range
import math as B,random,sys,time
from fractions import Fraction as Fr
import stor_bound as A5
o=1<<32
q=1<<38
I=(1<<64)-1
C=Fr(753729000)*Fr(71,100)**11
A6=R(2.**46.33)+2
A7=Fr(24,25)-Fr(1,4)
t=C/A6
AG=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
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
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]]
P=Fr(71,100)
y=9000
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
def AC(B_st,G0,R2,pad,gb=1024,M=16):
	B=gb;D=[1]+[0]*B
	for m in A(G0,12):
		N=P**(m-B_st);cs=[]
		for u in A(M):
			cl,ch=Fr(u,2*M),Fr(u+1,2*M);I=[]
			for x in A(-20,21):
				ds=H(Fr(0),(cl-x if x<=0 else x-ch)-pad);L=ds*ds*N/R2
				if L<=1:I.append(R(L*B))
			F=[0]*(B+1)
			for G in I:
				if G==0:
					for C in A(B+1):F[C]+=D[C]
				else:
					for C in A(B+1-G):F[C+G]+=D[C]
			s=0;cf=[0]*(B+1)
			for C in A(B+1):s+=F[C];cf[C]=s
			cs.append(cf)
		mc=[H(c[C]for c in cs)for C in A(B+1)];D=[mc[0]]+[mc[C]-mc[C-1]for C in A(1,B+1)]
	return E(D)
def AI(UB,eta_max,lem):B=1+UB[K]+Fr(12,1<<38);C=UB['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=eta_max+Fr(1,1<<31);return E(AC(A,A+1,C,D,512,16)for A in A(12)if lem[A]<=0)
def f(UB,eta_max,lem):B=1+UB[K]+Fr(12,1<<38);C=UB['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=eta_max+Fr(1,1<<31);return E(AC(B,E+1,C,D,256,4)for B in A(12)if lem[B]<=0 for E in A(B+1,12))
AD=99
X=R(2.**26.15)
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
def AK():A=lambda a,b:4*a*b+2*(a+b);B=lambda n:A(1,n)+9*n+10;C=8*(A(8,1)+27)+B(9);D=A(1,8)+27+A(9,9)+57+57+10;E=57+B(16)+100;return C+A(1,16)+4*D+3*E+20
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
	Y=time.time();R,Z,a=c();S,U=AJ();C=d(U);J=i();N=B.log2((1+C[K])*(Fr(4096)/t+Fr(1,1<<26))+1);C[M]['r2_k1_max_log2']=N;O=g(H(C[A2],A5.EPS_OR_MAX));b=H(B.log2(A)for A in O);D=V(lut7_buckets=a,lut7_outward_errs=R,lut7_lambda=F(Z),lut_direct_q12_errs=S,lut_direct_q12_lambda=F(U),lut_direct_q12_in_bounds_ok=C[M][T]<37. and N<37.,uncond_xmax_max_log2=G(b,3),uncond_xmax_lt_2p22=H(O)<1<<22,beta_lo_log2=B.log2(t),z_max_log2=B.log2(H(C['z'][:11])),delta1_levels_11_to_2=F(C[K]),F_beta_lo=F(C['F_lo']),eps_or_bound=F(C[A2]),word_widths=C[M],pad1_min_slack=F(J[0]));E=e();I=AI(C,J[4],E);P=f(C,J[4],E);W=AK();j,Q=h(H(C[A2],A5.EPS_OR_MAX));D.update(lemma_e_log2_margin_k0_k3=[G(A,3)for A in E[:4]],exact_levels_possible=[A for A in A(12)if E[A]<=0],exact_nodes_per_orbit_max=I,exact_nodes_log2=G(B.log2(I),3),exact_node_ops=W,exact_node_price_charged=y,exact_per_orbit_ir_log2=G(B.log2(I*y),3),fp_nodes_above_exact_max=P,exact_level_work_ir=I*y+P*AD,exact_level_allowance_ir=X,swar21_leaf_coord_ub=G(F(j),2),swar21_max_coord_ub=G(F(Q),2),swar21_zero_overflow_ok=Q<1<<20);D['ok']=R==0 and S==0 and C[M][T]<37. and N<37. and H(O)<1<<22 and C[A2]<=A5.EPS_OR_MAX and J[0]>0 and L(E[:3])>0 and 2*W<=y and I*y+P*AD<=X and Q<1<<20;D['seconds']=G(time.time()-Y,3);A3=D;return D
from pathlib import Path
A8=116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1
A9=87*(1<<56)+1,58*(1<<56)+1,27*(1<<56)+1
AA=173221,733621,890041,1193404,1935612,2780144
AF=A4(A+1 for A in AA)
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
AB={}
def boot_gate_knapsack(rs,vs,LB,xe,nA,nB,kA,t1,bm=D,t2=D,b1=D,t5=D):
	A=[xe];B=[t1]
	if bm is not D and t2 is not D:
		if b1 is not D and t5 is not D:A.append(b1);B.append(t5)
		A.append(bm);B.append(t2)
	return boot_gate_knapsack_sg(rs,vs,LB,nA,nB,kA,A,B)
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
def df_3g(b,n,iA,kA,ms,kx,t1,k1,t5,k2,t2,_):
	G=ms;D=kA;E=(n-b)/G;M=[B.log1p(E/(b+A*E))for A in A(G)];h=[M[A]if A<kx else O for A in A(G)];i=[M[A]if A>=iA else O for A in A(G)];V=[[k]]
	for C in A(1,D+1):V.append([A/C for A in Q(V[-1],h)])
	j=[M[A]if kx<=A<k1 else O for A in A(G)];l=[M[A]if k1<=A<k2 else O for A in A(G)];m=[M[A]if k2<=A<iA else O for A in A(G)];R,S,P=[[k]],[[k]],[[k]]
	for C in A(1,D+1):R.append([A/C for A in Q(R[-1],j,H(0,B.floor((t1+1e-09-C*b)/E-C)+1))]);S.append([A/C for A in Q(S[-1],l,H(0,B.floor((t5+1e-09-C*b)/E-C)+1))]);P.append([A/C for A in Q(P[-1],m,H(0,B.floor((t2+1e-09-C*b)/E-C)+1))])
	def W(d,k,g):
		A=d.setdefault(k,[])
		if N(A)<N(g):A.extend([O]*(N(g)-N(A)))
		for(B,C)in U(g):A[B]+=C
	Z={}
	for T in A(D+1):
		if not S[T]:continue
		for F in A(D+2-T):
			K=T+F;a=B.floor((t5+1e-09-K*b)/E-K);X=B.floor((t2+1e-09-F*b)/E-F)
			if a<0 or X<0:continue
			for(I,c)in((0,P[F][:X+1]if F<=D else[]),(1,Q(P[F-1],i,X+1)if F>=1 and P[F-1]else[])):
				if c and K<=D+I and(L:=Q(S[T],c,a+1)):W(Z,(K,I),L)
	d={}
	for Y in A(D+1):
		if not R[Y]:continue
		for((K,I),o)in Z.items():
			J=Y+K;e=B.floor((t1+1e-09-J*b)/E-J)
			if J<=D+I and e>=0 and(L:=Q(R[Y],o,e+1)):W(d,(J,I),L)
	f={}
	for((J,I),L)in d.items():
		if any(L):
			for g in A(D-J+I+1):W(f,g+J,Q(V[g],L))
	return f,E
def df_2g(b,n,iA,kA,ms,kx,t1,km,t2,cv):A=t1;return df_3g(b,n,iA,kA,ms,kx,A,km,A,km,t2,cv)if km>kx and t2>O else df_3g(b,n,iA,kA,ms,kx,A,iA,A,iA,A,cv)
def boot_gate_knapsack_sg(rs,vs,LB,nA,nB,kA,bg,tg,sc=1):
	R=tg;Q=kA;P=nA;J=rs;I=bg;G=N(I);assert G>=1 and G==N(R)and sc>=1 and isinstance(sc,int);f=A4(J),A4(vs),LB,P,nB,Q,A4(I),A4(R),sc
	if f in AB:K,p=AB[f];return K,V(A=j(p['A']),B=p[_C])
	g=N(J);M=[B.floor(sc*A)for A in R];assert g and J[0][0]==LB and LB<=I[0]<=P<nB and W(I[A]<=I[A+1]for A in A(G-1))and I[-1]<=P and W(R[A]>=R[A+1]>=0 for A in A(G-1))and W(J[A][1]==J[A+1][0]for A in A(g-1))and J[-1][1]>=nB and N(vs)==g and W(A>=0 for A in vs);q=[F(A).as_integer_ratio()for A in vs];r=H(A.bit_length()-1 for(B,A)in q);S=[A<<r-B.bit_length()+1 for(A,B)in q];Z=[{}for A in A(G)]
	for(L,(O,_))in U(J):
		if O<P:
			C=0 if O<I[0]else B.floor(sc*O);a=0
			for s in A(1,G):
				if O>=I[s]:a=s
			if C not in Z[a]or S[L]>Z[a][C][0]:Z[a][C]=S[L],L
	h=[]
	for A8 in Z:
		t=[];T=-1
		for(C,(K,L))in sorted(A8.items()):
			if K>T:T=K;t.append((C,K,L))
		h.append(t)
	def u(nd):
		A=[]
		while nd is not D:A.append(nd[1]);nd=nd[0]
		A.reverse();return A
	def v(dp,il,c):
		G=[];L=[];F=-1
		for H in dp[0]:
			if H[0]>c:break
			if H[1]>F:F=H[1];L.append(H)
		G.append(L);im=il[0][0]if il else c+1;ix=il[-1][0]if il else 0
		for M in A(1,Q+1):
			dm,gm=dp[M],G[M-1]
			if not dm and not gm:G.append([]);continue
			hi=0
			for H in dm:
				if H[0]>c:break
				hi=H[0]
			if gm:
				gh=gm[-1][0]+ix
				if gh>hi:hi=gh
				if gm[-1][0]>hi:hi=gm[-1][0]
			if hi>c:hi=c
			E=[-1]*(hi+1);I=[D]*(hi+1)
			for(B,C,J)in dm:
				if B>hi:break
				E[B]=C;I[B]=J
			for(B,C,J)in gm:
				if B>hi:break
				if C>E[B]:E[B]=C;I[B]=J
				R=hi-B
				if im<=R:
					for(N,S,T)in il:
						if N>R:break
						K=B+N;O=C+S
						if O>E[K]:E[K]=O;I[K]=J,T
			P=[];F=-1
			for B in A(hi+1):
				C=E[B]
				if C>F:F=C;P.append((B,C,I[B]))
			G.append(P)
		return G
	w=[[(0,0,D)]]+[[]for A in A(Q)];A9=v(w,h[0],M[0]);x=[];y=[]
	for b in A9:
		c=[-1]*(M[0]+1);d=[D]*(M[0]+1);T=-1;z=D;X=0;AA=N(b)
		for C in A(M[0]+1):
			if X<AA and b[X][0]==C:T,z=b[X][1],b[X][2];X+=1
			c[C]=T;d[C]=z
		x.append(c);y.append(d)
	B0=[([0]*G,0,D)]
	for(L,(O,AC))in U(J):
		if AC>P and O<nB:A1=H(O,P);C=B.floor(sc*A1);B0.append(([C if A1>=I[A]else 0 for A in A(G)],S[L],L))
	A0=[]
	for(k1,v1,i1)in sorted(B0,key=lambda t:(-t[1],t[0])):
		if any(k1[A]>M[A]for A in A(G)):continue
		if not any(v0>=v1 and W(k0[A]<=k1[A]for A in A(G))for(k0,v0,_)in A0):A0.append((k1,v1,i1))
	i={}
	def A2(r,rc):
		A=r,rc
		if A in i:return i[A]
		B=w if r==G else v(A2(r+1,rc[1:]),h[r],rc[0]);i[A]=B;return B
	def _ev(AE,l,A6):
		be=-1;b3=b5=D
		for m in A(Q+1):
			c=x[Q-m];d=y[Q-m]
			for(C,K,AF)in AE[m]:
				if C>l:break
				n=c[l-C]
				if n>=0 and K+A6+n>be:be=K+A6+n;b3=d[l-C];b5=AF
		return be,b3,b5
	nz=[t[0]for t in A0 if any(t[0])];Am=A2(1,A4(M[j]-min(t[j]for t in nz)for j in A(1,G)))if N(nz)>=2 else D;e=-1;A3=A5=Y=D
	for(k,A6,AD)in sorted(A0,key=lambda t:(0 if t[2]is D else 1,-t[1])):
		if any(k[A]>M[A]for A in A(G)):continue
		l=M[0]-k[0]
		if AD is not D and Am is not D:
			ub,u3,u5=_ev(Am,l,A6)
			if ub<=e:continue
			us=u(u5)
			if W(E(0 if J[z][0]<I[j]else B.floor(sc*J[z][0])for z in us)<=M[j]-k[j]for j in A(1,G)):e,A3,A5,Y=ub,u3,u5,AD;continue
		AE=A2(1,A4(M[A]-k[A]for A in A(1,G)));be,b3,b5=_ev(AE,l,A6)
		if be>e:e,A3,A5,Y=be,b3,b5,AD
	o=u(A3)+u(A5);assert E(S[A]for A in o)+(S[Y]if Y is not D else 0)==e;A7=Fr(e,1<<r),V(A=j(o),B=Y);AB[f]=A7;return A7[0],V(A=j(o),B=Y)
def df_sg(b,n,iA,kA,ms,gs):
	M=ms;G=gs;F=kA;K=(n-b)/M;W=[B.log1p(K/(b+A*K))for A in A(M)];h=G[0][0];i=[W[A]if A<h else O for A in A(M)];j=[W[A]if A>=iA else O for A in A(M)];X=[[k]]
	for P in A(1,F+1):X.append([A/P for A in Q(X[-1],i)])
	D=N(G);I=[]
	for E in A(D):
		l=G[E][0];m=G[E+1][0]if E+1<D else iA;Y=G[E][1];o=[W[A]if l<=A<m else O for A in A(M)];Z=[[k]]
		for P in A(1,F+1):Z.append([A/P for A in Q(Z[-1],o,H(0,B.floor((Y+1e-09-P*b)/K-P)+1))])
		I.append(Z)
	def S(dc,ky,vc):
		A=dc.setdefault(ky,[])
		if N(A)<N(vc):A.extend([O]*(N(vc)-N(A)))
		for(B,C)in U(vc):A[B]+=C
	p=G[D-1][1];R={}
	for C in A(F+2):
		L=B.floor((p+1e-09-C*b)/K-C)
		if L<0:continue
		if C<=F and I[D-1][C]:
			c=I[D-1][C][:L+1]
			if any(c):S(R,(C,0),c)
		if C>=1 and I[D-1][C-1]:
			d=Q(I[D-1][C-1],j,L+1)
			if any(d):S(R,(C,1),d)
	for E in A(D-2,-1,-1):
		Y=G[E][1];e={}
		for a in A(F+1):
			if not I[E][a]:continue
			for((C,T),V)in R.items():
				J=a+C;L=B.floor((Y+1e-09-J*b)/K-J)
				if J<=F+T and L>=0 and any((q:=Q(I[E][a],V,L+1))):S(e,(J,T),q)
		R=e
	f={}
	for((J,T),V)in R.items():
		if any(V):
			for g in A(F-J+T+1):S(f,g+J,Q(X[g],V))
	return f,K
def sg_setup(J,Aj,c,B1,h,Z,AC,AD,z,PR,AL,A5,BI,D2,C4,cv,gs):
	B=gs;import functools as F;I=[J+A*Aj for(A,B)in B];C=[A for(B,A)in B];M=F.lru_cache(D)(lambda m,t:BI(m,Z,t,512));G=[F.lru_cache(D)(lambda m:L(k,D2*BI(m-C4,Z,h,512)))]
	for K in A(1,N(B)):O=joint_u2(J,Aj,c,B1,B[K][0],h,Z,cv);P=G[-1];Q=C[K];G.append(F.lru_cache(D)(lambda m,p=P,q=O,t=Q:L(p(m),D2*E(B*M(m-L(h,A+8)-C4,L(h-A,t))for(A,B)in q))))
	H=I+[AC];return I,C,G,[AL(Z,AD,.999)+A5(Z,H[1],C[0],.999)+(z+1)*PR]+[A5(H[A],H[A+1],C[A],.999)for A in A(1,N(B))]
def sg_y_cert(rs,cf,vs,vl,na,nb,k_,bg,tg,fl,sc=1):G=cf;I=(lambda x:B.floor(sc*x))if fl else F;J=[rs[A]for A in G['A']];C=rs[G[_C]]if G[_C]is not D else D;return N(J)<=k_ and W(A<na for(A,B)in J)and(C is D or C[1]>na and C[0]<nb)and W(E(0 if B<bg[A]else I(B)for(B,C)in J)+(0 if not C or H(C[0],na)<bg[A]else I(H(C[0],na)))<=I(tg[A])for A in A(N(bg)))and E(Fr(vs[A])for A in G['A'])+(Fr(vs[G[_C]])if C else 0)==vl
def sg_t_brute(rs,vs,na,nb,k_,bg,tg,fl,sc=1):
	from itertools import combinations_with_replacement as T;J=[Fr(A)for A in vs];D=1
	for K in J:D=D*K.denominator//B.gcd(D,K.denominator)
	L=[R(A*D)for A in J];G=(lambda x:B.floor(sc*x))if fl else F;C=N(bg);U=[([0 if B<bg[A]else G(B)for A in A(C)],D)for((B,E),D)in zip(rs,L)if B<na];V=[([0 if H(B,na)<bg[A]else G(H(B,na))for A in A(C)],E)for((B,D),E)in zip(rs,L)if D>na and B<nb]+[([0]*C,0)];M=[G(A)for A in tg];I=0
	for X in A(k_+1):
		for O in T(U,X):
			P=[E(B[0][A]for B in O)for A in A(C)]
			if W(P[A]<=M[A]for A in A(C)):
				Q=E(A[1]for A in O)
				for(Y,S)in V:
					if W(P[A]+Y[A]<=M[A]for A in A(C))and Q+S>I:I=Q+S
	return Fr(I,D)
def sg_knap_checks(g,h,Aq,v,c,AW,A1,k1,t5,km,t2,cv,i_,w_):
	I=_A
	for(B,C)in(([5.,8.,11.,14.,17.,19.],[41.,37.,32.,26.,2e1,15.]),([5.,7.,1e1,13.,16.,18.],[39.,35.,3e1,25.,19.,14.])):
		for sc in(1,2,4):D,J=boot_gate_knapsack_sg(i_,w_,O,2e1,3e1,3,B,C,sc=sc);I&=D==sg_t_brute(i_,w_,2e1,3e1,3,B,C,_A,sc=sc)and D>=sg_t_brute(i_,w_,2e1,3e1,3,B,C,_B)and sg_y_cert(i_,J,w_,D,2e1,3e1,3,B,C,_A,sc=sc)
	E,K=df_3g(g,h,Aq,v,c,AW,A1,k1,t5,km,t2,cv);G,K=df_sg(g,h,Aq,v,c,[(AW,F(A1)),(k1,t5),(km,t2)]);return I,W(abs(E.get(B,[O])[C]-G.get(B,[O])[C])<1e-15 for B in set(E)|set(G)for C in A(H(N(E.get(B,[])),N(G.get(B,[])))))
def verify_boot_gate_knapsack_full(dc,dd,md):
	Am='phi_dag_one';Al='w_dag_one';AP='c_det_one_wc';A5='phi_dag_one_wc';A3='w_dag_one_wc';G=md;E=dc;d=E['boot_knap'];S=[A4(A)for A in d['rows']];AQ,AR,b,_=dd['boot'];A6,g=dd['ea'];AS=dd['plan59'];X=F(L(A[0]for A in AS));l=(AQ-X)/G.c;m=X+A6*l;Z=X+AR*l;Y=F(AQ);AT=d['params']==V(LB=X,x_ea=m,nA=Z,nB=Y,kA=b,tau=g)and E['lb']==X;AU=S==sorted((A[0],A[1])for A in AS if A[2]=='g')and S[0][0]==X and W(S[A][1]==S[A+1][0]for A in A(N(S)-1))and S[-1][1]>=Y;w=lambda vs,lm:H([B for((A,C),B)in zip(S,vs)if A<lm-1e-09]+[O]);A7=lambda vs:b*w(vs,Z)+w(vs,Y);A8,A9,AV=d['w_vals'],d['phi_vals'],d['c_vals'];AW=abs(E[A3]-A7(A8)-E.get('bbw',O))<=1e-12*H(k,E[A3])and abs(E[A5]-A7(A9)-E.get('bbp',O))<=1e-12*H(k,E[A5])and abs(E[AP]-A7(AV)-E.get('bbc',O))<=1e-12*H(k,E[AP])
	def AA(xe,ta,bm=D,t2=D,b1=D,t5=D):
		A,B=[xe],[ta]
		if bm is not D and t2 is not D:
			if b1 is not D and t5 is not D:A.append(b1);B.append(t5)
			A.append(bm);B.append(t2)
		return A,B
	An=lambda x:B.nextafter(F(x),B.inf)if Fr(F(x))<x else F(x);AB=x=AC=_A;AX={};e=boot_gate_knapsack;AY=G.BOOT_SG_ON and G.BOOT_2GATE_ON and G.BOOT_3GATE_ON and bool(G.BOOT_SG_GATES);AD=[m]+[X+A*l for(A,B)in G.BOOT_SG_GATES];AZ=[F(g)]+[F(A)for(B,A)in G.BOOT_SG_GATES];Ks=G.KNAP_SC if getattr(G,'KNAP_SC_ON',_B)else 1
	for(Ao,h,Aa,y,AE)in(('w',A8,E[Al],E[A3],E.get('bbw',O)),('phi',A9,E[Am],E[A5],E.get('bbp',O)),('c_det',AV,E['c_det_one'],E[AP],E.get('bbc',O))):
		if AY:J,U=boot_gate_knapsack_sg(S,h,X,Z,Y,b,AD,AZ,sc=Ks);x&=sg_y_cert(S,U,h,J,Z,Y,b,AD,AZ,_A,sc=Ks)and(Ks==1 or J<=boot_gate_knapsack_sg(S,h,X,Z,Y,b,AD,AZ,sc=1)[0])
		else:Ab,Ac=(X+G.BOOT_KM*l,G.BOOT_TAU2)if G.BOOT_2GATE_ON else(D,D);Ap=G.BOOT_2GATE_ON and G.BOOT_3GATE_ON and A6<G.BOOT_KM1<G.BOOT_KM and G.BOOT_TAU15>G.BOOT_TAU2;Ad,Ae=(X+G.BOOT_KM1*l,G.BOOT_TAU15)if Ap else(D,D);n,o=AA(m,g,Ab,Ac,Ad,Ae);J,U=e(S,h,X,m,Z,Y,b,g,Ab,Ac,Ad,Ae);x&=sg_y_cert(S,U,h,J,Z,Y,b,n,o,_A)
		AB&=abs(Aa-((L(An(J),y-AE)if d['on']else y-AE)+AE))<=1e-12*H(k,abs(Aa));AC&=J<=Fr(b)*Fr(w(h,Z))+Fr(w(h,Y));AX[Ao]=V(bound=F(J),worst_row=y,ratio=F(J)/y,A_rows=[S[A]for A in sorted(U['A'])],B_row=S[U[_C]]if U[_C]is not D else D)
	AF=[A for A in A(N(S))if S[A][0]>=160];Af=[S[A]for A in AF];a=[(5*A,5*A+5)for A in A(7)];f=[4.,2e1,7.,3e1,1e2,3.,4e1];Ag=[(Af,[A8[A]for A in AF],162.,Z,Y,4,660),(Af,[A9[A]for A in AF],162.,Z,Y,4,580),(a,[4.,k,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(a,[4.,k,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(a,f,5.,2e1,3e1,3,41),(a,f,5.,2e1,3e1,3,33),(a,[.25]*7,3.,18.,3e1,3,41)];p=q=AG=_A
	for(K,Q,P,C,I,M,T)in Ag:J,U=e(K,Q,K[0][0],P,C,I,M,T);p&=J==sg_t_brute(K,Q,C,I,M,[P],[T],_A)and J>=sg_t_brute(K,Q,C,I,M,[P],[T],_B);q&=sg_y_cert(K,U,Q,J,C,I,M,[P],[T],_A);AG&=J<e(K,Q,K[0][0],P,C,I,M,M*C+I)[0]or Q[0]==.25
	for(r,s,t,u)in((15.,25.,1e1,33.),(18.,22.,12.,35.),(15.,2e1,D,D)):n,o=AA(5.,41.,r,s,t,u);J,U=e(a,f,O,5.,2e1,3e1,3,41,r,s,t,u);p&=J==sg_t_brute(a,f,2e1,3e1,3,n,o,_A)and J>=sg_t_brute(a,f,2e1,3e1,3,n,o,_B);q&=sg_y_cert(a,U,f,J,2e1,3e1,3,n,o,_A)
	Ah,Ai=sg_knap_checks(X,Y,AR,b,G.c,A6,g,G.BOOT_KM1,G.BOOT_TAU15,G.BOOT_KM,G.BOOT_TAU2,G._conv,a,f);p&=Ah;q&=Ah;v=48;AH=[20261126]
	def c(n):AH[0]=AH[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(AH[0]>>33)%n
	def AI(bd,a_,z_,q_):
		A=[A for A in bd if a_<=A<=z_]
		if A and c(2):return A[c(N(A))]
		C=B.ceil(a_*q_);return(C+c(B.floor(z_*q_)-C+1))/q_
	i=_A;AJ=AK=AL=0
	for _ in A(v):
		Aj=[1+c(4)for A in A(5+c(4))];AM=[0]
		for Aq in Aj:AM.append(AM[-1]+Aq)
		j=[A/2. for A in AM];K=[(j[A],j[A+1])for A in A(N(Aj))];Ak=j[-1];I=AI(j,Ak/2.+.5,Ak,2);C=AI(j,.5,I-.5,2);P=AI(j,O,C,4);M=1+c(3);T=(1+c(R(M*C+I)))/2.;Q=[(c(9)if c(5)else 0)/4. for A in K];J,U=e(K,Q,O,P,C,I,M,T);i&=J==sg_t_brute(K,Q,C,I,M,[P],[T],_A)and J>=sg_t_brute(K,Q,C,I,M,[P],[T],_B)and sg_y_cert(K,U,Q,J,C,I,M,[P],[T],_A);AJ+=J<e(K,Q,O,P,C,I,M,M*C+I)[0];AK+=U[_C]is not D;AL+=any(A%1!=0 for A in(P,C,I,T))
		if _<16 and C-P>=2.:t=P+(C-P)/3.;r=P+2.*(C-P)/3.;u=T*.85;s=T*.65;AN,AO=AA(P,T,r,s,t,u);z,Ar=e(K,Q,O,P,C,I,M,T,r,s,t,u);i&=z==sg_t_brute(K,Q,C,I,M,AN,AO,_A)and z>=sg_t_brute(K,Q,C,I,M,AN,AO,_B)and sg_y_cert(K,Ar,Q,z,C,I,M,AN,AO,_A)and z<=J;A0=[P+A*(C-P)/6. for A in A(6)];A1=[T*(1.-.08*A)for A in A(6)];A2,As=boot_gate_knapsack_sg(K,Q,O,C,I,M,A0,A1,sc=Ks);i&=A2==sg_t_brute(K,Q,C,I,M,A0,A1,_A,sc=Ks)and A2>=sg_t_brute(K,Q,C,I,M,A0,A1,_B)and sg_y_cert(K,As,Q,A2,C,I,M,A0,A1,_A,sc=Ks)and A2<=J
	i&=AJ>=v//3 and AK>=v//4 and AL>=v//4 and Ai;return V(ok=bool(AT and AU and AW and AB and x and AC and p and q and AG and i),params_from_stored_data_ok=AT,rows_tile_ok=AU,worst_row_rederived_ok=AW,dp_reproduces_exported_ok=AB,argmax_certificate_ok=x,bound_le_worst_row_exact_ok=AC,equals_exhaustive_enumeration_ok=p,reduced_argmax_certificates_ok=q,reduced_budgets_bind_ok=AG,random_instances_ok=i,df_sg_matches_df_3g_ok=Ai,random_instances=v,random_budget_binding=AJ,random_with_B_child=AK,random_fractional_edges=AL,reduced_instances=N(Ag)+2,knap_on=d['on'],knap_sc=Ks,knap_gates=N(AD)if AY else 3,gate_binds=E[Al]<E[A3]and E[Am]<E[A5],bounds=AX,tau=g,kA=b,x_ea=m,nA=Z,nB=Y)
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
				G,H=C[A[0]];I=[A.strip()for A in A[1].split(',')]if N(A)>1 else[];F=[];sb=sorted(zip(G,I),key=lambda t:-N(t[0]))
				for D in H:
					for(K,L)in sb:D=D.replace('\\'+K,L)
					F.append(D)
				B.extend(J(F))
			else:B.append(E)
		return B
	return J(F)
def AL(pt):
	C,B={},D
	for A in AP(Path(pt).read_text('ascii')):
		if A.startswith('//@seg '):B=A.split()[1];C.setdefault(B,[]);continue
		if A.startswith(_E):B=D;continue
		if B is D or A.startswith('.')and not A.startswith(_D):continue
		C[B].append(A)
	return C
def A1(ins,rg,mm,mx=500000,pc0=0,pc_ge=D,lr0=D,lb=D,bm=D):
	b='add';P='!';V='lsl';c='subs';d='wzr';W='],';e='adcs';f='xzr';Z=' ';J=mm;u_={}
	if lb is not D:X,K=ins,lb
	else:
		X=[];K={}
		for A in ins:
			if A.endswith(':'):
				r_=A[:-1]
				if r_.isdigit():u_.setdefault(r_,[]).append(N(X))
				else:K[r_]=N(X)
			else:X.append(A)
	for(i_,A)in U(X):
		for G_ in'123456789':
			if A.endswith(' '+G_+'f')or A.endswith(','+G_+'f'):x_=next(z for z in u_[G_]if z>i_);y_=f"__n{G_}_{x_}";K[y_]=x_;X[i_]=A[:-2]+y_
	g=[[A for A in A.replace('[',Z).replace(']',Z).replace(',',Z).replace(P,Z).split()if A]for A in X];Y=[0]*32;Y[30]=lr0 or 0
	for(i,j)in rg.items():Y[i]=j&I
	h=lambda t:31 if t=='sp'else R(t[1:]);B=lambda t:0 if t in(f,d)else(~R(t[2:],0)&I if t.startswith('#~')else R(t[1:],0)&I)if t[0]=='#'else Y[h(t)]&(4294967295 if t[0]=='w'else I);S6=lambda v:v-(1<<64)if v>=1<<63 else v
	def D_(t,v):
		if t not in(f,d):Y[h(t)]=v&(4294967295 if t[0]=='w'else I)
	L=O=Q=S=0;G=pc0;a=x_=0;k=N(g)
	def cc(P):return L if P in('hs','cs')else not L if P in('lo','cc')else O if P=='eq'else not O if P=='ne'else L and not O if P=='hi'else not L or O if P=='ls'else Q==1 if P=='mi'else Q==0 if P=='pl'else Q==S if P=='ge'else Q!=S if P=='lt'else not O and Q==S if P=='gt'else O or Q!=S
	while G<k:
		A=g[G];U_=X[G];G+=1;a+=1
		if pc_ge is not D and G-1>=pc_ge:x_+=1
		if a>mx:raise RuntimeError('loop')
		C=A[0]
		if C==_F:
			t_=Y[30]if N(A)==1 else B(A[1])
			if lr0 is D or t_==lr0:break
			G=t_;continue
		elif C=='mov':D_(A[1],B(A[2]))
		elif C=='mvn':D_(A[1],~B(A[2]))
		elif C in(_G,'st64b'):
			r0=h(A[1]);rb=h(A[2]);E=B(A[2]);assert r0%2==0 and r0<=22 and not r0<=18<=r0+7 and not r0<=rb<r0+8 and E%64==0
			for q0 in range(8):
				if C==_G:Y[r0+q0]=J.get(E+8*q0,0)&I
				else:J[E+8*q0]=Y[r0+q0]&I
		elif C=='ldadd':E=B(A[3]);v0=J.get(E,0);J[E]=v0+B(A[1])&I;D_(A[2],v0)
		elif C=='blr':Y[30]=G;G=B(A[1])
		elif C=='ldrb':
			E=B(A[2])
			if N(A)==5 and A[4]=='sxtw':v0=B(A[3]);v0=v0-(1<<32)if v0>=1<<31 else v0;E=E+v0&I
			elif N(A)==4:E=E+B(A[3])&I
			D_(A[1],J.get(E,0)&255)
		elif C=='ldrh':E=B(A[2])+(B(A[3])<<B(A[5])if N(A)==6 and A[4]==V else B(A[3])if N(A)==4 else 0)&I;D_(A[1],J.get(E,0)&65535)
		elif C=='strh':J[B(A[2])+(B(A[3])if N(A)==4 else 0)&I]=B(A[1])&65535
		elif C=='tst':M=B(A[1])&B(A[2]);O=M==0;Q=M>>63&1
		elif C=='cset':D_(A[1],1 if cc(A[2])else 0)
		elif C=='cneg':D_(A[1],-B(A[2])if cc(A[3])else B(A[2]))
		elif C=='mneg':D_(A[1],-(B(A[2])*B(A[3])))
		elif C=='adr':D_(A[1],4*K[A[2]])
		elif C=='br':E=B(A[1]);assert E%4==0;G=E//4
		elif C=='ldr':
			E=B(A[2])
			if W in U_:D_(A[1],J.get(E,0));D_(A[2],E+B(A[3]))
			elif N(A)==6 and A[4]==V:D_(A[1],J.get(E+(B(A[3])<<B(A[5]))&I,0))
			else:D_(A[1],J.get(E+(B(A[3])if N(A)==4 else 0)&I,0))
		elif C=='ldp':
			E=B(A[3])
			if N(A)==5 and W in U_:D_(A[1],J.get(E,0));D_(A[2],J.get(E+8&I,0));D_(A[3],E+B(A[4]))
			else:E=E+(B(A[4])if N(A)==5 else 0)&I;D_(A[1],J.get(E,0));D_(A[2],J.get(E+8&I,0))
		elif C=='stp':
			E=B(A[3]);T=B(A[4])if N(A)==5 else 0
			if P in U_:E=E+T&I;J[E]=B(A[1]);J[E+8&I]=B(A[2]);D_(A[3],E)
			elif W in U_:J[E]=B(A[1]);J[E+8&I]=B(A[2]);D_(A[3],E+T)
			else:E=E+T&I;J[E]=B(A[1]);J[E+8&I]=B(A[2])
		elif C=='str':
			E=B(A[2]);T=B(A[3])if N(A)==4 else 0
			if P in U_:E=E+T&I;J[E]=B(A[1]);D_(A[2],E)
			elif W in U_:J[E]=B(A[1]);D_(A[2],E+T)
			elif N(A)==6 and A[4]==V:J[E+(B(A[3])<<B(A[5]))&I]=B(A[1])
			else:J[E+T&I]=B(A[1])
		elif C=='staddb':E=B(A[2]);bm[E]=bm.get(E,0)+B(A[1])&255
		elif C=='bic':D_(A[1],B(A[2])&~B(A[3]))
		elif C=='strb':
			E=B(A[2]);J[E]=B(A[1])&255
			if W in U_:D_(A[2],E+B(A[3]))
		elif C in(b,'sub'):
			F=B(A[3])
			if N(A)==6:F=F<<B(A[5])&I if A[4]==V else F>>B(A[5])
			D_(A[1],B(A[2])+F if C==b else B(A[2])-F)
		elif C in('adds',e):H,F=B(A[2]),B(A[3]);M=H+F+(C==e and L);D_(A[1],M);L=M>=1<<64;O=M&I==0;Q=M>>63&1;S=((H^M)&(F^M))>>63&1
		elif C=='adc':D_(A[1],B(A[2])+B(A[3])+L)
		elif C in(c,'sbcs'):
			F=B(A[3])
			if N(A)==6:F=F<<B(A[5])&I if A[4]==V else F>>B(A[5])
			H=B(A[2]);M=H-F-(0 if C==c else 1-L);D_(A[1],M);L=M>=0;O=M&I==0;Q=M>>63&1;S=((H^F)&(H^M))>>63&1
		elif C=='sbc':D_(A[1],B(A[2])-B(A[3])-(1-L))
		elif C=='cmp':H,F=B(A[1]),B(A[2]);M=H-F;L=H>=F;O=M&I==0;Q=M>>63&1;S=((H^F)&(H^M))>>63&1
		elif C=='cmn':H,F=B(A[1]),B(A[2]);M=H+F;L=M>=1<<64;O=M&I==0;Q=M>>63&1;S=((H^M)&(F^M))>>63&1
		elif C=='csel':D_(A[1],B(A[2])if cc(A[4])else B(A[3]))
		elif C=='cinc':D_(A[1],B(A[2])+(1 if cc(A[3])else 0))
		elif C=='mul':D_(A[1],B(A[2])*B(A[3]))
		elif C=='umulh':D_(A[1],B(A[2])*B(A[3])>>64)
		elif C=='smulh':D_(A[1],S6(B(A[2]))*S6(B(A[3]))>>64)
		elif C=='extr':D_(A[1],(B(A[2])<<64|B(A[3]))>>B(A[4]))
		elif C=='udiv':F=B(A[3]);D_(A[1],0 if F==0 else B(A[2])//F)
		elif C=='msub':D_(A[1],B(A[4])-B(A[2])*B(A[3]))
		elif C=='madd':D_(A[1],B(A[2])*B(A[3])+B(A[4]))
		elif C==V:D_(A[1],B(A[2])<<(B(A[3])&63))
		elif C=='lsr':D_(A[1],B(A[2])>>(B(A[3])&63))
		elif C=='asr':D_(A[1],S6(B(A[2]))>>(B(A[3])&63))
		elif C=='and':D_(A[1],B(A[2])&B(A[3]))
		elif C=='orr':
			F=B(A[3])
			if N(A)==6:F=F<<B(A[5])&I if A[4]==V else F>>B(A[5])
			D_(A[1],B(A[2])|F)
		elif C=='eor':D_(A[1],B(A[2])^B(A[3]))
		elif C=='clz':H=B(A[2]);D_(A[1],64 if H==0 else 64-H.bit_length())
		elif C=='b':G=K[A[1]]
		elif C=='cbz':
			if B(A[1])==0:G=K[A[2]]
		elif C=='cbnz':
			if B(A[1])!=0:G=K[A[2]]
		elif C=='tbz':
			if B(A[1])>>B(A[2])&1==0:G=K[A[3]]
		elif C=='tbnz':
			if B(A[1])>>B(A[2])&1:G=K[A[3]]
		elif C.startswith('b.'):
			if cc(C[2:]):G=K[A[1]]
		else:raise ValueError(C)
	return Y,J,x_ if pc_ge is not D else a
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
	A0='ntt3_crt_garner_u56';A2='ntt3_crt_garner_u';A3='ntt_pwise_mont_u';A4='r4_harvey1p_x8';A5='r4_harvey4p_x8';import model_bn254_v6 as Z;e=AL(kp);A6,A7,AA=A8;AB,l,m=A9;K=lambda w,p:(w<<64)//p;AC=W(Z._isp(A)and(A-1)%(1<<55)==0 and 4*A<1<<64 for A in A8)and A6*A7*AA>1<<183;AD=W(Z._isp(A)and(A-1)%(1<<56)==0 and 2*A<1<<64 for A in A9)and 4*l<1<<64 and 4*m<1<<64 and AB*l*m>1<<184;n,o,p,AE,AF=[E(not A.endswith(':')for A in e[A])for A in(A5,A4,A3,A2,A0)];q=9.*n/64.;AG=(2.*q+9.*o/64.)/3.;AH=3.*p/4.+AE+6.;AI=3.*p/4.+AF+6.;P=random.Random(seed)
	def a(prs,is56):
		T=prs;O=is56;d=f=g=0;V,Q,R=T
		for(W,B)in U(T):
			h=AM(B);Z=J(h,(B-1)//4,B);N=J(h,(B-1)//16,B);X=N*N%B;Y=X*N%B;a=O and W==0;D=B if a else 4*B
			for i in(0,1,2):
				j=[[D-1]*8 for A in A(4)]if i==0 else[[0,D-1,B-1,B//2,1,D-2,B-2,D//2]if O else[0,4*B-1,2*B,2*B-1,B,3*B-1,1,4*B-2]for A in A(4)]if i==1 else[[P.randrange(D)for A in A(8)]for B in A(4)];C={4096*(B+1)+8*C:j[B][C]for B in A(4)for C in A(8)};b,C,AA=A1(e[A4 if a else A5],{0:4096,1:8192,2:12288,3:16384,24:4160,9:N,10:K(N,B),11:X,12:K(X,B),13:Y,14:K(Y,B),19:B,20:2*B,22:Z,23:K(Z,B)},C);assert AA==(o if a else n)
				for F in A(8):
					k,l,m,p=[j[A][F]for A in A(4)];q=[C[4096*(A+1)+8*F]for A in A(4)];r=(k+m*X)%B;s=(k-m*X)%B;t=(l*N+p*Y)%B;u=(l*N-p*Y)*Z%B
					if any(A>=D for A in q)or[A%B for A in q]!=[(r+t)%B,(s+u)%B,(r-t)%B,(s-u)%B]:d+=1
			AB=-J(B,-1,1<<64)&I;AC=J(1<<64,-1,B);v=([D-1,0,B-1,1]if O else[4*B-1,0,2*B,3*B-1])+[P.randrange(D)for A in A(4)];w=([D-1,B-1,D-2,1]if O else[4*B-1,B,4*B-2,1])+[P.randrange(D)for A in A(4)];C={4096+8*A:v[A]for A in A(8)};C.update({8192+8*A:w[A]for A in A(8)});b,C,b=A1(e[A3],{0:4096,1:8192,2:12288,19:B,20:2*B,21:AB,24:4160},C)
			for F in A(8):
				if C[12288+8*F]>=B or C[12288+8*F]!=v[F]*w[F]*AC%B:f+=1
		x,y,z=J(V,-1,Q),J(V,-1,R),J(Q,-1,R);A6=V*Q
		for G in(16,32):
			S=[J(1<<64,1,A)*J(G,-1,A)%A for A in T];AD=[J(1<<64,-1,A)for A in T]
			for c in A(4):
				M=G//2;A7=[I]*M if c==0 else[0]*M if c==1 else[P.getrandbits(64)for A in A(M)];A8=[I]*M if c<2 else[P.getrandbits(64)for A in A(M)];C={}
				for(W,B)in U(T):
					AE=[E(A7[A]*A8[C-A]for A in A(H(0,C-M+1),L(C+1,M)))%B for C in A(G)]
					for F in A(G):C[4096*(W+1)+8*F]=AE[F]*G*AD[W]%B+(0 if O and W==0 else P.randrange(3)*B)
				C.update({20480:S[0],20488:K(S[0],V),20496:S[1],20504:K(S[1],Q),20512:S[2],20520:K(S[2],R),20528:A6&I,20536:A6>>64});A9,C,b=A1(e[A0 if O else A2],{0:4096,1:8192,2:12288,3:16384,12:0,13:0,14:20480,17:4096+8*G,19:V,20:Q,21:R,22:x,23:K(x,Q),25:y,26:K(y,R),27:z,28:K(z,R)},C)
				if E(C[16384+8*A]<<64*A for A in A(G))+(A9[12]<<64*G)+(A9[13]<<64*(G+1))!=E(A7[A]<<64*A for A in A(M))*E(A8[A]<<64*A for A in A(M)):g+=1
		return d,f,g
	AJ,AK,AN=a(A8,0);AO,AP,AQ=a(A9,1);import pathlib as Aa,stor_bound as Ab;T=459*(1<<51)+1,474*(1<<51)+1,561*(1<<51)+1;X=560*(1<<51)+1,575*(1<<51)+1,590*(1<<51)+1;Y=114*(1<<54)+1,138*(1<<54)+1,177*(1<<54)+1;f=W(Z._isp(A)and(A-1)%(3<<51)==0 and 62*A<10*(1<<63)for A in T)and T[0]*T[1]*T[2]>(3<<50)*I*I and W(Z._isp(A)and(A-1)%(5<<51)==0 and 62*A<10*(1<<63)for A in X)and X[0]*X[1]*X[2]>(5<<50)*I*I and W(Z._isp(A)and(A-1)%(3<<54)==0 and 4*A<1<<64 for A in Y)and Y[0]*Y[1]*Y[2]>(3<<53)*I*I;AR,AS=[],[];g=''
	for Ac in Ab.ko(str(Aa.Path(kp).with_name(_H))).read().splitlines():
		R=Ac.strip()
		if R in('//@seg r3_shoup_bfly','//@seg r5_shoup_bfly'):g=R.split()[1];continue
		if R==_E:g='';continue
		if g and R and(not R.startswith('.')or R.startswith(_D)):(AR if g=='r3_shoup_bfly'else AS).append(R)
	r=h=s=i=0
	for C in Y+T:
		b=AM(C);M=J(b,(C-1)//3,C);Q=M*M%C;AT=(M+Q)*J(2,-1,C)%C;AU=(M-Q)*J(2,-1,C)%C;c=[J(b,(C-1)//24*A,C)for A in A(8)]
		for t in(0,1):
			S=[[4*C-1]*8 if t==0 else[P.randrange(4*C)for A in A(8)]for B in A(3)];F={}
			for D in A(8):
				for O in A(3):F[4096*(O+1)+8*D]=S[O][D]
				N=c[D];AV=N*N%C;F[16384+32*D]=N;F[16384+32*D+8]=K(N,C);F[16384+32*D+16]=AV;F[16384+32*D+24]=K(AV,C)
			_,F,u=A1(AR,{0:4096,1:8192,2:12288,3:16384,19:C,20:2*C,21:AT,22:K(AT,C),23:AU,24:4160,25:K(AU,C)},F);h=H(h,u)
			for D in A(8):
				d=[F[4096*(A+1)+8*D]for A in A(3)];N=c[D];v,w,x=S[0][D]%C,S[1][D]*N%C,S[2][D]*N*N%C
				if any(not 0<=A<4*C for A in d)or[A%C for A in d]!=[(v+w+x)%C,(v+w*M+x*Q)%C,(v+w*Q+x*M)%C]:r+=1
	for C in X:
		b=AM(C);M=J(b,(C-1)//5,C);Q=M*M%C;y=Q*M%C;AW=y*M%C;j=(C+1)//2;AX=j*j%C;AY=(M-AW)*j%C;z=(Q-y)*j%C;Ad=[-AX%C,(M+AW-Q-y)*AX%C,z,(AY-z)%C,(-AY-z)%C];c=[J(b,(C-1)//40*A,C)for A in A(8)]
		for t in(0,1):
			S=[[4*C-1]*8 if t==0 else[P.randrange(4*C)for A in A(8)]for B in A(5)];F={}
			for D in A(8):
				for O in A(5):F[4096*(O+1)+8*D]=S[O][D]
				N=c[D];k=1
				for O in A(4):k=k*N%C;F[24576+64*D+16*O]=k;F[24576+64*D+16*O+8]=K(k,C)
			for(O,AZ)in U(Ad):F[32768+16*O]=AZ;F[32768+16*O+8]=K(AZ,C)
			_,F,u=A1(AS,{0:4096,1:8192,2:12288,3:16384,4:20480,5:24576,19:C,20:2*C,21:32768,24:4160},F);i=H(i,u)
			for D in A(8):
				d=[F[4096*(A+1)+8*D]for A in A(5)];N=c[D];Ae=[S[A][D]*J(N,A,C)%C for A in A(5)]
				if any(not 0<=A<4*C for A in d)or[A%C for A in d]!=[E(Ae[A]*J(M,B*A,C)for A in A(5))%C for B in A(5)]:s+=1
	f=f and r==0 and h==288 and s==0 and i==744 and a(Y,0)==a(T,0)==a(X,0)==(0,0,0);return V(ok=AC and AD and f and AJ==AK==AN==AO==AP==AQ==0 and q<=39.7 and AG<=44.2 and AH<=15e1 and AI<=15e1,primes_ok=AC,primes56_ok=AD,ntt3_r35_ok=f,ntt3_r3_bfly_errs=r,ntt3_r3_bfly_ir=h,ntt3_r5_bfly_errs=s,ntt3_r5_bfly_ir=i,prod_log2=G(B.log2(A6*A7*AA),4),prod56_log2=G(B.log2(AB*l*m),4),r4_harvey4p_x8_insns=n,r4_harvey1p_x8_insns=o,bf_rate=G(q,5),bf_cap=39.7,bf56_rate=G(AG,5),bf56_cap=44.2,pwise_u_insns=p,crt3_u_insns=AE,crt3_u56_insns=AF,lin_rate=G(AH,2),lin56_rate=G(AI,2),lin_cap=15e1,bf_errs=AJ,pw_errs=AK,conv_errs=AN,bf56_errs=AO,pw56_errs=AP,conv56_errs=AQ)
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)
def verify_v70_bound_and_mont4(kp):
	K='scan1_u8';a=0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001;AK=-J(a,-1,1<<64)&I;AL=[a>>64*A&I for A in A(4)];A2=AP(open(kp).read())
	def b(nm):
		C=f"{nm}:";D=A2.index(C);B=[]
		for A in A2[D+1:]:
			if A.startswith('.')and not A.startswith(_D):continue
			if A.endswith(':')and not A.startswith(_D):
				if B:break
				continue
			B.append(A)
		return B
	AM=b('_desc_bound_q2_line8');D=random.Random(20261204);h=-1e9;i=0
	def A3(Av,Bv,Cv,tv,x0,L_):
		nonlocal i;I,E,F=A1(AM,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:4096},{});G=[Av*(x0+A)**2+Bv*(x0+A)+Cv<=tv for A in A(L_)]
		for B in A((L_+7)//8):
			H=E.get(4096+B,0);C=L(8,L_-8*B)
			for D in A(C):i+=H>>C-1-D&1!=G[8*B+D]
		return F
	for d in(*A(1,33),*A(36,129,4)):h=H(h,A3(D.randint(1,10000),D.randint(-500000,500000),D.randint(0,1000000),D.randint(0,5000000),D.randint(-200,200),d)+3-4.375*d)
	s=_A
	for(A4,A5,A6,A7,t,d)in((1,0,117,117,-11,23),(1,0,0,117,-11,23),(1<<42,-(1<<46),1<<61,(1<<62)-1,0,16),(1<<40,0,(1<<62)-100,(1<<62)-1,-5,12)):
		A3(A4,A5,A6,A7,t,d)
		if any(not 0<=A4*(t+A)**2+A5*(t+A)+A6<1<<63 for A in A(d))or not 0<=A7<1<<63:s=_B
	W=117;j=[1]+[0]*W
	for A8 in A(1,11):j[A8*A8]=2
	k={1:j}
	for A9 in A(2,13):
		AA=k[A9-1];AB=[0]*(W+1)
		for X in A(W+1):
			if AA[X]:
				for c in A(W+1-X):
					if j[c]:AB[X+c]+=AA[X]*j[c]
		k[A9]=AB
	AN=[E(k[11][:A+1])for A in A(W+1)];AO=[E(k[12][:A+1])for A in A(W+1)];AC=L(AO[A]/AN[A]/B.sqrt(A)for A in A(8,W+1));AQ=b('_seg_mont4_cios');u=l=0;AR=J(1<<256,-1,a)
	for AS in A(24):X=D.randrange(a);c=D.randrange(a);F={4096+8*A:X>>64*A&I for A in A(4)}|{8192+8*A:c>>64*A&I for A in A(4)}|{12288+8*A:AL[A]for A in A(4)};AS,F,Y=A1(AQ,{0:4096,1:8192,2:12288,3:AK,4:16384},F);u+=E(F.get(16384+8*A,0)<<64*A for A in A(4))!=X*c*AR%a;l=H(l,Y)
	AT=b('_bareiss_vec_sub2x2');AD=m=0;rr=D.randrange;ri=D.randint;rb=D.getrandbits;M1=(1<<128)-1;M2=(1<<192)-1;M3=(1<<256)-1;pk=lambda v,ba,n:{ba+8*z:v>>64*z&I for z in A(n)};up=lambda F,ba,n:E(F.get(ba+8*z,0)<<64*z for z in A(n))
	def sv2(fn,k0,it):
		e_=m_=0
		for _ in A(it):
			w=rr(-(1<<78),1<<78);x=[rr(-(1<<78),1<<78)for _ in A(k0)];O=[rr(-(1<<120),1<<120)for _ in A(k0)];F={}
			for P in A(k0):F[4096+16*P]=O[P]&I;F[4096+16*P+8]=O[P]>>64&I;F[8192+16*P]=x[P]&I;F[8192+16*P+8]=x[P]>>64&I
			_,F,Y=A1(fn,{0:4096,1:8192,2:w&I,3:w>>64&I},F);m_=H(m_,Y);e_+=E(F[4096+16*P]|F[4096+16*P+8]<<64!=O[P]-w*x[P]&M1 for P in A(k0))
		return e_,m_
	AD,m=sv2(AT,12,32);vc=[10,19,28,28,37,46,55,57,66,75,84,86];vo=_A
	for k0 in A(1,13):e_,mk=sv2(b(f"_bareiss_vec_sub2x2_{k0}"),k0,8);vo&=e_==0 and mk<=vc[k0-1]
	f31,f32=b('_bareiss_vec_sub3x1'),b('_bareiss_vec_sub3x2_n');m31=m32=0
	for _ in A(16):w=rr(-(1<<127),1<<127);x1=rr(-(1<<63),1<<63);r0=rr(-(1<<191),1<<191);_,F,Y=A1(f31,{0:4096,1:x1&I,2:w&I,3:w>>64&I},pk(r0,4096,3));m31=H(m31,Y);vo&=up(F,4096,3)==r0-w*x1&M2;xs=[rr(-(1<<127),1<<127)for _ in A(4)];rs=[rr(-(1<<191),1<<191)for _ in A(4)];F={4096+24*P+8*k0:rs[P]>>64*k0&I for P in A(4)for k0 in A(3)}|{8192+16*P+8*k0:xs[P]>>64*k0&I for P in A(4)for k0 in A(2)};_,F,Y=A1(f32,{0:4096,1:8192,2:w&I,3:w>>64&I,4:4},F);m32=H(m32,Y);vo&=all(up(F,4096+24*P,3)==rs[P]-w*xs[P]&M2 for P in A(4))
	vo&=m31<=22 and m32<=110;fi1,fi2,fd21,fd31,fd321,fd32,fd42=[b('_bareiss_'+z)for z in('inv_d1','inv_d2','div_u2d1_inv','div_u3d1_2q','div_u3d2_1q','div_u3d2_inv','div_u4d2_2q')];mi1=mi2=md21=md31=md321=md32=md42=de=0
	for it in A(64):dv=[1,2,(1<<63)-1,1<<63,I][it]if it<5 else ri(1,I);sh=64-dv.bit_length();dn=dv<<sh;vv=M1//dn-(1<<64);Yr,_,Y=A1(fi1,{0:dv},{});mi1=H(mi1,Y);de+=(Yr[0],Yr[1],Yr[2])!=(vv,dn,sh);u1=I if it<5 else rb(64);u0=I if it<5 else rb(64);Yr,_,Y=A1(fd21,{0:u0,1:u1,2:dv,3:dn,4:vv,5:sh,6:64-sh},{});md21=H(md21,Y);de+=Yr[0]|Yr[1]<<64!=(u1<<64|u0)//dv;u2=dv-1 if it<5 else rr(dv);Yr,_,Y=A1(fd31,{0:u0,1:u1,2:u2,3:dn,4:vv,5:sh,6:64-sh},{});md31=H(md31,Y);de+=Yr[0]|Yr[1]<<64!=(u2<<128|u1<<64|u0)//dv;d2=[1<<64,(1<<64)+1,(1<<127)-1,1<<127,M1][it]if it<5 else ri(1<<64,M1);s2=128-d2.bit_length();dn2=d2<<s2;v2=M2//dn2-(1<<64);Yr,_,Y=A1(fi2,{0:d2&I,1:d2>>64},{});mi2=H(mi2,Y);de+=(Yr[0],Yr[1],Yr[2],Yr[3])!=(v2,dn2&I,dn2>>64,s2);uh=d2-1 if it<5 else rr(d2);u0=I if it<5 else rb(64);rg2={3:dn2&I,4:dn2>>64,5:v2,6:s2,7:64-s2};Yr,_,Y=A1(fd321,{0:u0,1:uh&I,2:uh>>64}|rg2,{});md321=H(md321,Y);de+=Yr[0]!=(uh<<64|u0)//d2;uv=M2 if it<5 else rb(192);Yr,_,Y=A1(fd32,{0:uv&I,1:uv>>64&I,2:uv>>128}|rg2,{});md32=H(md32,Y);de+=Yr[0]|Yr[1]<<64!=uv//d2;ul=M1 if it<5 else rb(128);u4=uh<<128|ul;Yr,_,Y=A1(fd42,{0:4096,1:dn2&I,2:dn2>>64,3:v2,4:s2,9:64-s2},pk(u4,4096,4));md42=H(md42,Y);de+=Yr[0]|Yr[1]<<64!=u4//d2
	do=de==0 and mi1<=44 and mi2<=70 and md21<=22 and md31<=35 and md321<=35 and md32<=51 and md42<=60;AU=b('_bareiss_div_knuth');n=0;o=_A
	def AE(Nv,Lv,Uu,Dd):C,B_=Uu,Dd;nonlocal n,o;D_=C-B_+1;G_=17*D_*B_+68*D_+8*C+8*B_+60 if B_>=2 else 19*D_+8*C+68;_,F,H_=A1(AU,{0:4096,1:8192,2:16384,3:C,4:B_,5:24576},pk(Nv,4096,C)|pk(Lv,8192,B_));J_=64-(Lv>>64*(B_-1)&I).bit_length();M_,N_=divmod(Nv,Lv);n+=(up(F,16384,D_)!=M_)+(up(F,4096,B_)>>J_!=N_);o&=H_<=G_
	M=1<<64;y=M**4//2+M+1;AF=(y-M)*M**3
	for(z,p,Z,Q)in((AF,y,7,4),(AF>>17,y>>17,7,4),(M**2//2*M+M-1,M**2//2+1,3,2),((M**3//2+1)*M**2,M**3//2+M+1,5,3),(M**3-1,1,3,1),(M**3-1,1<<63,3,1),(M**3-1,M-1,3,1)):AE(z,p,Z,Q)
	for(Z,Q)in((2,1),(3,1),(2,2),(3,2),(4,2),(8,6),(9,7),(45,40),(62,58)):
		for R in A(6):p=1<<64*Q-1|1<<64*(Q-1)-1|1 if R==0 and Q>=2 else ri(1<<64*(Q-1),(1<<64*Q)-1);z=L((1<<64*Z)-1,(p<<64*(Z-Q))-1+(1<<64*Z-2))if R==0 and Q>=2 else rb(64*Z);AE(z,p,Z,Q)
	AV,AW,S21,S31G,S42=[b('_bareiss_swap_'+z)for z in('u3d1','u3d2','u2d1','u3d1g2','u4d2')];AG=q=AH=r=e21=m21=e31g=m31g=e42=m42=r31g=r42=0
	def rsw(fn,rg,pm,n_,C,N_,K_,V,bT=0):
		mk=(1<<64*n_)-1;L_=1<<64*n_-1;T=rr(-(bT or L_),bT or L_);e_=rr(-(L_>>1),L_>>1);O=e_-(T*N_+e_*K_)%C*J(K_,-1,C)%C;f=(T*N_+O*K_)//C;g=(T*V-O*N_)//C
		if-L_<=O<L_ and-L_<=f<L_ and-L_<=g<L_:_,F,Y=A1(fn,{0:4096,1:8192}|rg,pk(T,4096,n_)|pk(O,8192,n_)|pm);return 1,(up(F,4096,n_)!=f&mk)+(up(F,8192,n_)!=g&mk),Y
		return 0,0,0
	for R in A(40):
		U=0 if R<8 else 63 if R<16 else ri(0,63);S=(rb(H(1,64-U))|1)&I;C=S<<U
		if C>=1<<64:S=S>>1|1;C=S<<U
		N_=ri(-(C//2),C//2);K_=ri(1,(1<<62)-1)|1
		while B.gcd(K_,C)!=1:K_+=2
		A0=N_*N_*J(C,-1,K_)%K_ or K_;V=(C*A0-N_*N_)//K_
		if 1<=V<1<<64:rg={2:N_&I,3:K_,4:V,5:S,6:J(S,-1,1<<64),7:U};_,er,Y=rsw(AV,rg,{},3,C,N_,K_,V);AG+=er;q=H(q,Y);_,er,Y=rsw(S21,rg,{},2,C,N_,K_,V);e21+=er;m21=H(m21,Y)
		mt=((1<<127)-V)//C
		if mt>1:A0+=K_*ri(1,mt);V=(C*A0-N_*N_)//K_
		if 1<=V<1<<128:ct,er,Y=rsw(S31G,{2:N_&I,3:K_,4:V&I,5:V>>64,6:S,7:J(S,-1,1<<64),8:U},{},3,C,N_,K_,V,L(1<<190,(1<<190)*C//H(1,V)));r31g+=ct;e31g+=er;m31g=H(m31g,Y)
	for R in A(60):
		U=0 if R<8 else 64 if R<16 else 63 if R<24 else 127 if R<32 else ri(0,126);S=rb(H(1,128-U))|1;C=S<<U
		if C>=1<<128 or C<2:continue
		N_=ri(-(C//2),C//2);K_=ri(1,(1<<127)-1)|1
		while B.gcd(K_,C)!=1:K_+=2
		A0=N_*N_*J(C,-1,K_)%K_ or K_;V=(C*A0-N_*N_)//K_
		if 1<=V<1<<128:AI,AX=S&I,S>>64&I;pm={12288:N_&I,12296:N_>>64&I,12304:K_&I,12312:K_>>64&I,12320:V&I,12328:V>>64&I,12336:AI,12344:AX,12352:J(AI,-1,1<<64),12360:U};_,er,Y=rsw(AW,{2:12288},pm,3,C,N_,K_,V);AH+=er;r=H(r,Y);ct,er,Y=rsw(S42,{2:12288},pm,4,C,N_,K_,V);r42+=ct;e42+=er;m42=H(m42,Y)
	ks=globals()['AL'](str(Path(kp).with_name(_H)));m1={4096+8*z:0x1111111111111111 for z in A(64)};_,m1,ic=A1(ks['init1_u8'],{20:4096,28:4608},m1);ie=(ic!=19)+any(m1.get(4096+8*z,1)!=0 for z in A(64));Yr,_,s1=A1(ks[K],{20:4096,28:4608,19:0x8080808080808080},m1);ie+=(s1!=84)+(Yr[20]!=4608);m1[4392]=1<<47;Yr,_,s2=A1(ks[K],{20:4096,28:4608,19:0x8080808080808080},m1);ie+=(s2>84)+(Yr[0]&0x8080808080808080==0);po=_A;ps={16,17,26,27,28,29}
	for lv in A(3,12):
		for sn in(f"top_{lv}",f"body_{lv}"):
			for z in ks.get(sn,[]):
				if z.endswith(':'):continue
				ts=[t for t in z.replace('[',' ').replace(']',' ').replace(',',' ').split()if t];op=ts[0]
				if op in('str','stp','strh','strb','st64b','cmp','cbz','cbnz','tbz','tbnz','b','b.lo','b.hs','b.hi','b.ls','b.gt','b.lt','b.ge','b.le','b.eq','b.ne',_F):continue
				for ds in[ts[1],ts[2]]if op=='ldp'else[ts[1]]:
					if ds[0]in('x','w')and ds[1:].isdigit():rn=int(ds[1:]);po&=not(any(rn+q0 in ps for q0 in A(8))if op==_G else rn in ps)
	b4=ks['body_4'][:-1]+ks['body_3'][:-1]+[_F];be=0;SP=131072;LU=262144;sn_={16:LU,17:14593303,26:14593318,27:14593319,28:14593320,29:14593321}
	for _ in A(20):xs=[ri(-50,50)for _ in A(8)];m2,m1_,m0=[[ri(-1000,1000)for _ in A(8)]for _ in A(3)];x4=xs[0];c3p=ri(-50,50)<<32;u43=ri(-10,10)<<32;da4,db4,da3,db3=[ri(1,500)for _ in A(4)];A4,B4=ri(0,10000),ri(0,10000);u32,u31,u30=[ri(-500,500)for _ in A(3)];mm={SP+128:0,SP+136:65536,SP+3848:0,SP+3846:0,SP+3844:0,SP+408:21845,SP:4369,SP+8:8738,SP+832:0,SP+840:0,SP+848:1<<48,SP+856:c3p&I,SP+864:u43&I,SP+872:0,SP+880:0,SP+888:0,SP+912:A4,SP+920:B4,SP+960:da4,SP+968:db4,SP+512:0,SP+520:0,SP+544:u32&I,SP+552:0,SP+560:u31&I,SP+568:u30&I,SP+624:0,SP+632:0,SP+640:da3,SP+648:db3,LU:1<<33}|{SP+160+8*z:xs[z]&I for z in A(1,8)}|{SP+1024+8*z:m2[z]&I for z in A(8)}|{SP+704+8*z:m1_[z]&I for z in A(8)}|{SP+768+8*z:m0[z]&I for z in A(8)};Yr,mm2,_=A1(b4,{0:x4&I,2:x4<<32&I,30:SP+832,31:SP}|sn_,mm);c3=c3p-u43*x4;x3=c3-(1<<33)>>32;c2p,c1p,c0p=[-E(v_[z]*xs[z]for z in A(8))for v_ in(m2,m1_,m0)];be+=any(Yr[k0]!=v0 for(k0,v0)in sn_.items())or mm2.get(SP+536)!=c2p&I or Yr[2]!=c2p-u32*x3&I or mm2.get(SP+344)!=c1p-u31*x3&I or mm2.get(SP+376)!=c0p-u30*x3&I or mm2.get(SP+384)!=A4+x4*da4+x3*da3&I or mm2.get(SP+392)!=B4+x4*db4+x3*db3&I
	AJ=AD==0 and m<=86 and vo and do and n==0 and o and AG==0 and q<=116 and e21==0 and m21<=80 and e31g==0 and r31g>=10 and m31g<=126 and AH==0 and r<=184 and e42==0 and r42>=10 and m42<=266 and ie==0 and po and be==0;return{'ok':bool(i==0 and s and h<=13.7 and AC>=.709 and u==0 and l<=167 and AJ),'desc_bound_q2_errs':i,'desc_bound_q2_range63_ok':s,'desc_bound_prod_max_q':238,'desc_bound_max_ov':G(h,3),'theta_min_ratio':G(AC,5),'mont4_errs':u,'mont4_max_ir':l,'bareiss_kernels_ok':AJ,'bareiss_vec_sub2x2_ir':m,'bareiss_vec_sub_all_ok':vo,'bareiss_div_inv_ok':do,'bareiss_div_ir':[md21,md31,md321,md32,md42],'bareiss_inv_ir':[mi1,mi2],'bareiss_div_knuth_ok':bool(n==0 and o),'bareiss_swap_u2d1_ir':m21,'bareiss_swap_u3d1_ir':q,'bareiss_swap_u3d1g2_ir':m31g,'bareiss_swap_u3d2_ir':r,'bareiss_swap_u4d2_ir':m42,'init1_scan1_errs':ie,'fp_pinned_regs_preserved_ok':po,'fp_body43_errs':be}