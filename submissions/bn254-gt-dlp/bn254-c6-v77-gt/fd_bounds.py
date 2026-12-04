_A=.0;T='r2_0_max_log2';R=int;O='eps';M='WR';K='D1';N=len;L=min;J=None;G=round;F=float;E=sum;D=max;A=range
import math as B,random,sys,time
from fractions import Fraction as Fr
import stor_bound as Q
Q32=1<<32;Q38=1<<38;V=(1<<64)-1;C=Fr(753729000)*Fr(71,100)**11;TMAX=R(2.**46.33)+2;KAPPA=Fr(24,25)-Fr(1,4);H=C/TMAX;LUT=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
def sqrt_up(q,p=60):q=Fr(q);A=q.numerator<<2*p;C=-(-A//q.denominator);return Fr(B.isqrt(C)+1,1<<p)
def sqrt_dn(q,p=60):q=Fr(q);return Fr(B.isqrt((q.numerator<<2*p)//q.denominator),1<<p)
def c():
	E=0;F=0;G=1;M=0
	for B in A(0,63,2):
		H,N=D(1,1<<D(0,62-B)),L(1<<40,1<<64-B)
		if B==62:H=1
		if H>=N:continue
		for C in A(512,2048):
			S=-(-(C<<53)>>B)if B<=53 else-(-(C<<53)//(1<<B));T=-(-(C+1<<53)//(1<<B))-1;I,J=D(S,H),L(T,N-1)
			if I>J:continue
			for O in(I,J):
				P=64-O.bit_length()&~1
				if P!=B or O<<P>>53!=C:E+=1
			M+=1;Q=LUT[C]>>(B>>1);K=Q*Q;R=I<<52
			if K<=J<<52:E+=1
			if K*G>F*R:F,G=K,R
	return E,Fr(F,G),M
def d(LAM,kappa=KAPPA,beta_lo=H,grid=400):
	X=kappa;Y=grid;I=beta_lo;M=sqrt_up(LAM);D=[J]*12
	for F in A(0,11):
		Z={A:sqrt_up(Fr(1)/X**(A-F))for A in A(F+1,12)};O={}
		for G in A(11,F,-1):O[G]=Z[G]+Fr(3,2)+E((O[A]+1)/2 for A in A(G+1,12))
		U={}
		for G in A(11,F,-1):d=E(O[A]for A in A(G+1,12))+1;U[G]=E(U[A]for A in A(G+1,12))/2+d/Q32+M*(Z[G]+Fr(1,64)+Fr(1,1<<20))
		e=E(O.values())+1;f=E(U.values());D[F]=(e+f)/Q32
	D[11]=Fr(1,Q32);V={}
	for F in A(2,12):W=1+(1<<19)*D[F];V[F]=((1<<20)*W*(1+Fr(1,1<<37))+2*W*W+2)/Q38
	a=E(V.values());C=M*sqrt_up(1+Fr(1,4096)+Fr(1,1<<38))+D[1]
	def P(b):A=sqrt_up(Fr(1)/b);B=Fr(1)/b;E=(2*C*A+1)**2+937*(2*C*A)+1+(1+Fr(1,1<<26))*C*C*B+2*C*A+4+(1<<20)*C;return E/Q38+D[1]*(6*C+2+D[1])
	def b(Fv,b0):A=(1+Fv)*(1+Fr(1,Q38))+b0/4096;return a+(M*sqrt_up(A)+D[0])**2-1
	H=[];h=sqrt_dn(sqrt_dn(sqrt_dn(Fr(1)/I)));g=Fr(1)+Fr(1,Y//8 if Y>=16 else 2);Q=I
	while Q<1:H.append(Q);Q=Q*g
	H.append(Fr(1));K=J
	for R in A(N(H)-1):
		c=b(P(H[R]),L(Fr(1),H[R+1]/X))
		if K is J or c>K[0]:K=c,H[R],H[R+1]
	S={};S['R1K1_max_log2']=B.log2((1<<39)*(2*C+1)*Q32*D[1]+(1<<33));S[T]=B.log2((1+P(I))*(Fr(4096)/I+Fr(1,1<<26))+1);S['dr1_max_log2']=B.log2(Q38*(2*C+2)+Q38);return dict(sL=M,z=D,e=V,D1=a,W=C,Fb=P,eps_at=b,eps=K[0],eps_where=K[1:],F_lo=P(I),npts=N(H),WR=S)
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];P=Fr(71,100);I=9000
def U(M):
	M=[[Fr(A)for A in A]for A in M];D=Fr(1)
	for B in A(N(M)):
		D*=M[B][B]
		for C in A(B+1,N(M)):E=M[C][B]/M[B][B];M[C]=[A-E*B for(A,B)in zip(M[C],M[B])]
	return D
def e():
	I=Fr(1<<131)*Fr(1764)**6*Fr(1000)**6*U(G6)**2;J=Fr(1764)*Fr(41650,100)**2*196608-1;F=Fr(753729000);G=[]
	for C in A(12):
		E=Fr(1)
		for K in A(C):E*=P**K*F
		for H in A(C,12):E*=D(P**H*F,P**(H-C)*J)
		G.append(B.log2(E/I))
	return G
def _dp_ell(B_st,G0,R2,pad,gb=1024):
	B=gb;F=[1]+[0]*B
	for M in A(G0,12):
		N=P**(M-B_st);I=[];J=0
		while True:
			K=D(Fr(0),Fr(J,2)-pad);L=K*K*N/R2
			if L>1:break
			I.append(R(L*B));J+=1
		G=[0]*(B+1)
		for H in I:
			if H==0:
				for C in A(B+1):G[C]+=F[C]
			else:
				for C in A(B+1-H):G[C+H]+=F[C]
		F=G
	return E(F)
def exact_nodes_bound(UB,eta_max,lem):B=1+UB[K]+Fr(12,1<<38);C=UB['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=eta_max+Fr(1,1<<31);return E(_dp_ell(A,A+1,C,D,2048)for A in A(12)if lem[A]<=0)
def f(UB,eta_max,lem):B=1+UB[K]+Fr(12,1<<38);C=UB['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=eta_max+Fr(1,1<<31);return E(_dp_ell(B,E+1,C,D,1024)for B in A(12)if lem[B]<=0 for E in A(B+1,12))
W=99;X=R(2.**27.3)
def direct_q12_lut_certificate():
	D=(Fr(1)+Fr(1,1<<26))**2;E=0
	for F in(0,1,2,3,7,15,63,1024,(1<<20)-1,(1<<36)-1,(1<<37)-1):
		C=F+1;A=B.isqrt(C<<52)+1
		if A*A<=C<<52 or Fr(A*A,C<<52)>D:E+=1
	return E,D
def g(eps_or):
	D=sqrt_up(1+eps_or);F=[sqrt_up(Fr(1)/KAPPA**A)for A in A(12)];B=[Fr(0)]*12
	for C in A(11,-1,-1):B[C]=D+Fr(1,2)+E(Fr(1,2)*B[A]*F[A-C]for A in A(C+1,12))
	G=Fr(1)/sqrt_dn(H);return[B[A]*G for A in A(12)]
def h(eps_or):
	H=eps_or;F=6;B=[[Fr(G6[B][A])for A in A(F)]+[Fr(R(B==A))for A in A(F)]for B in A(F)]
	for C in A(F):
		L=next(A for A in A(C,F)if B[A][C]!=0);B[C],B[L]=B[L],B[C];T=B[C][C];B[C]=[A/T for A in B[C]]
		for G in A(F):
			if G!=C and B[G][C]:U=B[G][C];B[G]=[B[G][A]-U*B[C][A]for A in A(2*F)]
	M=D(B[A][F+A]for A in A(F));V=sqrt_up((1+H)*Fr(TMAX,1000)*M);W=sqrt_up(1+H);N=[sqrt_up(Fr(1)/KAPPA**A)for A in A(12)];I=[Fr(0)]*12
	for J in A(11,-1,-1):I[J]=W+Fr(1,2)+E(Fr(1,2)*I[A]*N[A-J]for A in A(J+1,12))
	K=Fr(1)+H
	for O in A(1,12):
		P=Fr(0)
		for X in A(O):Q=E(Fr(1,2)*I[A]*N[A-X]for A in A(O,12));P+=Q*Q
		S=1+H+P
		if S>K:K=S
	Y=(sqrt_up(K)+sqrt_up(Fr(5,4)))*sqrt_up(Fr(TMAX,1000)*M);return V,Y
def exact_node_ops():A=lambda a,b:4*a*b+2*(a+b);B=lambda n:A(1,n)+9*n+10;C=8*(A(8,1)+27)+B(9);D=A(1,8)+27+A(9,9)+57+57+10;E=57+B(16)+100;return C+A(1,16)+4*D+3*E+20
def i():
	C=J;M=sqrt_up(Fr(1)/H)+Fr(3,2);D={}
	for G in A(11,1,-1):D[G]=M+E((D[A]+1)/2 for A in A(G+1,12))
	I=(E(D.values())+1)/Q32
	for B in A(1,65):
		for K in(Fr(4),Fr(1<<38)):
			for F in(Fr(0),I):
				L=K*F*(B-1)-2*B*F+1+Fr((3*B+1)*(B-1),4)
				if C is J or L<C[0]:C=L,K,F,B
	return C+(I,)
_MC=0
def main():
	global _MC
	if _MC:return _MC
	j=time.time();Y,k,l=c();Z,a=direct_q12_lut_certificate();C=d(a);P=i();R=B.log2((1+C[K])*(Fr(4096)/H+Fr(1,1<<26))+1);C[M]['r2_k1_max_log2']=R;S=g(D(C[O],Q.EPS_OR_MAX));m=D(B.log2(A)for A in S);E=dict(lut7_buckets=l,lut7_outward_errs=Y,lut7_lambda=F(k),lut_direct_q12_errs=Z,lut_direct_q12_lambda=F(a),lut_direct_q12_in_bounds_ok=C[M][T]<37. and R<37.,uncond_xmax_max_log2=G(m,3),uncond_xmax_lt_2p22=D(S)<1<<22,beta_lo_log2=B.log2(H),z_max_log2=B.log2(D(C['z'][:11])),delta1_levels_11_to_2=F(C[K]),F_beta_lo=F(C['F_lo']),eps_or_bound=F(C[O]),word_widths=C[M],pad1_min_slack=F(P[0]));J=e();N=exact_nodes_bound(C,P[4],J);U=f(C,P[4],J);b=exact_node_ops();n,V=h(D(C[O],Q.EPS_OR_MAX));E.update(lemma_e_log2_margin_k0_k3=[G(A,3)for A in J[:4]],exact_levels_possible=[A for A in A(12)if J[A]<=0],exact_nodes_per_orbit_max=N,exact_nodes_log2=G(B.log2(N),3),exact_node_ops=b,exact_node_price_charged=I,exact_per_orbit_ir_log2=G(B.log2(N*I),3),fp_nodes_above_exact_max=U,exact_level_work_ir=N*I+U*W,exact_level_allowance_ir=X,swar21_leaf_coord_ub=G(F(n),2),swar21_max_coord_ub=G(F(V),2),swar21_zero_overflow_ok=V<1<<20);E['ok']=Y==0 and Z==0 and C[M][T]<37. and R<37. and D(S)<1<<22 and C[O]<=Q.EPS_OR_MAX and P[0]>0 and L(J[:3])>0 and 2*b<=I and N*I+U*W<=X and V<1<<20;E['seconds']=G(time.time()-j,3);_MC=E;return E
from pathlib import Path
NTT3_55_PRIMES=116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1;NTT3_56_PRIMES=87*(1<<56)+1,58*(1<<56)+1,27*(1<<56)+1;E6_LO=173221,733621,890041,1193404,1935612,2780144;E6_HI=tuple(A+1 for A in E6_LO)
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
	return all(0<=B(E6_LO[A])<=A and B(E6_HI[A])>=A+1 for A in A(6)),list(E6_LO),list(E6_HI)
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau1,b_mid=J,tau2=J,b_mid1=J,tau15=J):
	k=tau15;j=b_mid1;i=b_mid;Y=vals;Q=nB;M=kA;I=rows;G=nA;import bisect as y;Z=N(I);H=i is not J and tau2 is not J;K=H and j is not J and k is not J;T=i if H else Q;a=j if K else Q;R=B.floor(tau1);b=B.floor(k)if K else R;l=B.floor(tau2)if H else R;assert Z and I[0][0]==LB and LB<=x_ea<=(a if K else T if H else G)<=(T if H else G)<=G<Q and all(I[A][1]==I[A+1][0]for A in A(Z-1))and I[-1][1]>=Q and N(Y)==Z and all(A>=0 for A in Y);m=[F(A).as_integer_ratio()for A in Y];n=D(A.bit_length()-1 for(B,A)in m);S=[A<<n-B.bit_length()+1 for(A,B)in m];O=[{},{},{}]
	for(P,(C,o))in enumerate(I):
		if C<G:
			L=0 if C<x_ea else B.floor(C);c=2 if H and C>=T else 1 if K and C>=a else 0
			if L not in O[c]or S[P]>O[c][L][0]:O[c][L]=S[P],P
	def d(it0,cp):
		J=[];E=-1
		for(G,(C,H))in sorted(it0.items()):
			if C>E:E=C;J.append((G,C,H))
		I=[{0:(0,())}]
		for Q in A(M):
			K=I[-1];B=dict(K)
			for(D,(L,P))in K.items():
				for(G,C,H)in J:
					F=D+G
					if F<=cp and L+C>(B[F][0]if F in B else-1):B[F]=L+C,P+(H,)
			N={};E=-1
			for D in sorted(B):
				if B[D][0]>E:E=B[D][0];N[D]=B[D]
			I.append(N)
		return[((O:=sorted(A)),[A[B][0]for B in O],[A[B][1]for B in O])for A in I]
	z=d(O[0],R);A0=d(O[1],b)if K else[([0],[0],[()])]*(M+1);A1=d(O[2],l)if H else[([0],[0],[()])]*(M+1);p=[(0,0,0,0,J)]
	for(P,(C,o))in enumerate(I):
		if o>G and C<Q:L=B.floor(D(C,G));p.append((L,L if K and D(C,G)>=a else 0,L if H and D(C,G)>=T else 0,S[P],P))
	U=-1;e=();V=J;A2=y.bisect_right
	for f in A(M+1):
		q,A3,A4=A1[f]
		for g in A(N(q)):
			r,A5,A6=q[g],A3[g],A4[g]
			for s in A(M-f+1):
				t,A7,A8=A0[s];A9,u,AA=z[M-s-f]
				for h in A(N(t)):
					W=t[h]+r
					if W>b or W>R:break
					v=A7[h]+A5;AB=A8[h]
					for(AC,AD,AE,w,AF)in p:
						if r+AE>l or K and W+AD>b:continue
						x=R-W-AC
						if x<0:continue
						X=A2(A9,x)-1
						if X>=0 and v+w+u[X]>U:U=v+w+u[X];e=AA[X]+AB+A6;V=AF
	assert E(S[A]for A in e)+(S[V]if V is not J else 0)==U;return Fr(U,1<<n),dict(A=list(e),B=V)
def _scv(a,b,lm=J):
	B=[(B,A)for(B,A)in enumerate(a)if A];C=[(B,A)for(B,A)in enumerate(b)if A]
	if not B or not C:return[]
	A=B[-1][0]+C[-1][0]
	if lm is not J:
		if lm<=0:return[]
		A=L(A,lm-1)
	if B[0][0]+C[0][0]>A:return[]
	E=[_A]*(A+1)
	for(D,G)in B:
		if D>A:break
		for(F,H)in C:
			if D+F>A:break
			E[D+F]+=G*H
	return E
def df_3g(b,n,iA,kA,ms,kx,t1,k1,t5,k2,t2,_):
	H=ms;E=kA;F=(n-b)/H;M=[B.log1p(F/(b+A*F))for A in A(H)];e=[M[A]if A<kx else _A for A in A(H)];f=[M[A]if A>=iA else _A for A in A(H)];S=[[1.]]
	for C in A(1,E+1):S.append([A/C for A in _scv(S[-1],e)])
	g=[M[A]if kx<=A<k1 else _A for A in A(H)];h=[M[A]if k1<=A<k2 else _A for A in A(H)];i=[M[A]if k2<=A<iA else _A for A in A(H)];P,Q,O=[[1.]],[[1.]],[[1.]]
	for C in A(1,E+1):P.append([A/C for A in _scv(P[-1],g,D(0,B.floor((t1+1e-09-C*b)/F-C)+1))]);Q.append([A/C for A in _scv(Q[-1],h,D(0,B.floor((t5+1e-09-C*b)/F-C)+1))]);O.append([A/C for A in _scv(O[-1],i,D(0,B.floor((t2+1e-09-C*b)/F-C)+1))])
	def T(d,k,g):
		A=d.setdefault(k,[])
		if N(A)<N(g):A.extend([_A]*(N(g)-N(A)))
		for(B,C)in enumerate(g):A[B]+=C
	W={}
	for R in A(E+1):
		if not Q[R]:continue
		for G in A(E+2-R):
			K=R+G;X=B.floor((t5+1e-09-K*b)/F-K);U=B.floor((t2+1e-09-G*b)/F-G)
			if X<0 or U<0:continue
			for(I,Y)in((0,O[G][:U+1]if G<=E else[]),(1,_scv(O[G-1],f,U+1)if G>=1 and O[G-1]else[])):
				if Y and K<=E+I and(L:=_scv(Q[R],Y,X+1)):T(W,(K,I),L)
	Z={}
	for V in A(E+1):
		if not P[V]:continue
		for((K,I),j)in W.items():
			J=V+K;a=B.floor((t1+1e-09-J*b)/F-J)
			if J<=E+I and a>=0 and(L:=_scv(P[V],j,a+1)):T(Z,(J,I),L)
	c={}
	for((J,I),L)in Z.items():
		if any(L):
			for d in A(E-J+I+1):T(c,d+J,_scv(S[d],L))
	return c,F
def df_2g(b,n,iA,kA,ms,kx,t1,km,t2,cv):A=t1;return df_3g(b,n,iA,kA,ms,kx,A,km,A,km,t2,cv)if km>kx and t2>_A else df_3g(b,n,iA,kA,ms,kx,A,iA,A,iA,A,cv)
def joint_u2(base,CO,c,kx,km,AF,g,conv):
	D=base;E={0:1.};J=[B.log1p(CO/(D+A*CO))*1.0001 if kx<=A<km else _A for A in A(c)];C=[1.]
	for F in A(1,R(AF//g)+2):
		C=[A/F for A in conv(C,J)];H=R((AF-F*D)/CO)+1
		if H<=0:break
		C=C[:L(N(C),H+1)]
		for(K,I)in enumerate(C):
			if I>1e-18:
				G=R(B.floor(F*D+K*CO))&~7
				if G<=AF:E[G]=E.get(G,_A)+I
	return list(E.items())
def _ps(pt):
	C,B,D,E={},J,0,[]
	for F in Path(pt).read_text('ascii').splitlines():
		A=F.strip()
		if A.startswith('//@seg '):B=A.split()[1];C.setdefault(B,[]);continue
		if A.startswith('//@end'):B=J;continue
		if B is J:continue
		A=A.split('//',1)[0].strip()
		if not A:continue
		if A.startswith('.rept '):D=R(A.split()[1]);E=[];continue
		if A=='.endr':C[B].extend(E*D);D=0;continue
		(E if D else C[B]).append(A)
	return C
def _em(ins,rg,mm):
	U='adcs';T='xzr';O=' ';M=ins;F=mm;W={A[:-1]:B for(B,A)in enumerate(M)if A.endswith(':')};P=[J if A.endswith(':')else[A for A in A.replace('[',O).replace(']',O).replace(',',O).split()if A]for A in M];I=[0]*32
	for(X,Y)in rg.items():I[X]=Y&V
	_ri=lambda t:31 if t=='sp'else R(t[1:]);B=lambda t:0 if t in(T,'wzr')else(R(t[1:],0)if t[0]=='#'else I[_ri(t)])
	def C(t,v):
		if t not in(T,'wzr'):I[_ri(t)]=v&V
	G=Zf=Nf=Vf=0;H=Q=0;Z=N(P)
	while H<Z:
		A=P[H];ln=M[H];H+=1
		if A is J:continue
		Q+=1;D=A[0]
		if Q>50000:raise RuntimeError('loop')
		if D=='ret':break
		elif D=='mov':C(A[1],B(A[2]))
		elif D=='ldr':
			E=B(A[2])
			if'],'in ln:C(A[1],F.get(E,0));C(A[2],E+B(A[3]))
			else:C(A[1],F.get(E+(B(A[3])if N(A)==4 else 0),0))
		elif D=='ldp':
			E=B(A[3])
			if N(A)==5 and'],'in ln:C(A[1],F.get(E,0));C(A[2],F.get(E+8,0));C(A[3],E+B(A[4]))
			else:E+=(B(A[4])if N(A)==5 else 0);C(A[1],F.get(E,0));C(A[2],F.get(E+8,0))
		elif D=='stp':
			E=B(A[3]);of=B(A[4])if N(A)==5 else 0
			if'!'in ln:E+=of;F[E]=B(A[1]);F[E+8]=B(A[2]);C(A[3],E)
			elif'],'in ln:F[E]=B(A[1]);F[E+8]=B(A[2]);C(A[3],E+of)
			else:F[E+of]=B(A[1]);F[E+of+8]=B(A[2])
		elif D=='str':
			E=B(A[2]);of=B(A[3])if N(A)==4 else 0
			if'],'in ln:F[E]=B(A[1]);C(A[2],E+of)
			else:F[E+of]=B(A[1])
		elif D=='strb':
			E=B(A[2]);F[E]=B(A[1])&255
			if N(A)==4:C(A[2],E+B(A[3]))
		elif D=='add':
			if N(A)==6 and A[4]=='lsr':C(A[1],B(A[2])+(B(A[3])>>B(A[5])))
			elif N(A)==6 and A[4]=='lsl':C(A[1],B(A[2])+((B(A[3])<<B(A[5]))&V))
			else:C(A[1],B(A[2])+B(A[3]))
		elif D=='ldadd':E=B(A[3]);old=F.get(E,0);C(A[2],old);F[E]=(old+B(A[1]))&V
		elif D=='tbnz':
			if(B(A[1])>>B(A[2]))&1:H=W[A[3]]
		elif D=='sub':C(A[1],B(A[2])-B(A[3]))
		elif D in('adds',U):a,b=B(A[2]),B(A[3]);S=a+b+(D==U and G);C(A[1],S);G=S>=1<<64;Zf=(S&V)==0;Nf=(S>>63)&1;Vf=((a^S)&(b^S))>>63&1
		elif D=='adc':C(A[1],B(A[2])+B(A[3])+G)
		elif D in('subs','sbcs'):a,b=B(A[2]),B(A[3]);S=a-b-(0 if D=='subs'else 1-G);C(A[1],S);G=S>=0;Zf=(S&V)==0;Nf=(S>>63)&1;Vf=((a^b)&(a^S))>>63&1
		elif D=='cmp':a,b=B(A[1]),B(A[2]);S=a-b;G=a>=b;Zf=(S&V)==0;Nf=(S>>63)&1;Vf=((a^b)&(a^S))>>63&1
		elif D=='csel':c=A[4];tk=G if c in('hs','cs')else(not G)if c in('lo','cc')else Zf if c=='eq'else not Zf;C(A[1],B(A[2])if tk else B(A[3]))
		elif D=='mul':C(A[1],B(A[2])*B(A[3]))
		elif D=='umulh':C(A[1],B(A[2])*B(A[3])>>64)
		elif D=='msub':C(A[1],B(A[4])-B(A[2])*B(A[3]))
		elif D=='madd':C(A[1],B(A[2])*B(A[3])+B(A[4]))
		elif D=='lsl':C(A[1],B(A[2])<<B(A[3]))
		elif D=='lsr':C(A[1],B(A[2])>>B(A[3]))
		elif D=='and':C(A[1],B(A[2])&B(A[3]))
		elif D=='orr':C(A[1],B(A[2])|B(A[3]))
		elif D=='b':H=W[A[1]]
		elif D=='cbz':
			if B(A[1])==0:H=W[A[2]]
		elif D=='cbnz':
			if B(A[1])!=0:H=W[A[2]]
		elif D in('b.lo','b.cc'):
			if not G:H=W[A[1]]
		elif D in('b.hs','b.cs'):
			if G:H=W[A[1]]
		elif D=='b.ge':
			if Nf==Vf:H=W[A[1]]
		elif D=='b.lt':
			if Nf!=Vf:H=W[A[1]]
		elif D=='b.ne':
			if not Zf:H=W[A[1]]
		elif D=='b.eq':
			if Zf:H=W[A[1]]
		else:raise ValueError(D)
	return I,F,Q
def _pr(p):
	E=p-1;D=[2];B=E;C=3
	while~B&1:B>>=1
	while C*C<=B:
		if B%C==0:
			D.append(C)
			while B%C==0:B//=C
		C+=2
	if B>1:D.append(B)
	return next(A for A in A(2,100)if all(pow(A,E//B,p)!=1 for B in D))
def verify_ntt55_harvey4p(kp,seed=20261203):
	n='ntt3_crt_garner_u56';m='ntt3_crt_garner_u';l='ntt_pwise_mont_u';k='r4_harvey1p_x8';j='r4_harvey4p_x8';import model_bn254_v6 as K;W=_ps(kp);N,O,P=NTT3_55_PRIMES;Q,C,F=NTT3_56_PRIMES;H=lambda w,p:(w<<64)//p;R=all(K._isp(A)and(A-1)%(1<<55)==0 and 4*A<1<<64 for A in NTT3_55_PRIMES)and N*O*P>1<<183;S=all(K._isp(A)and(A-1)%(1<<56)==0 and 2*A<1<<64 for A in NTT3_56_PRIMES)and 4*C<1<<64 and 4*F<1<<64 and Q*C*F>1<<184;Y,Z,I,T,U=[E(not A.endswith(':')for A in W[A])for A in(j,k,l,m,n)];J=9.*Y/64.;X=(2.*J+9.*Z/64.)/3.;a=3.*I/4.+T+6.;b=3.*I/4.+U+6.;M=random.Random(seed)
	def c(prs,is56):
		R=prs;N=is56;e=f=g=0;S,O,P=R
		for(T,B)in enumerate(R):
			h=_pr(B);a=pow(h,(B-1)//4,B);K=pow(h,(B-1)//16,B);U=K*K%B;X=U*K%B;b=N and T==0;F=B if b else 4*B
			for i in(0,1,2):
				o=[[F-1]*8 for A in A(4)]if i==0 else[[0,F-1,B-1,B//2,1,F-2,B-2,F//2]if N else[0,4*B-1,2*B,2*B-1,B,3*B-1,1,4*B-2]for A in A(4)]if i==1 else[[M.randrange(F)for A in A(8)]for B in A(4)];C={4096*(B+1)+8*C:o[B][C]for B in A(4)for C in A(8)};c,C,A7=_em(W[k if b else j],{0:4096,1:8192,2:12288,3:16384,24:4160,9:K,10:H(K,B),11:U,12:H(U,B),13:X,14:H(X,B),19:B,20:2*B,22:a,23:H(a,B)},C);assert A7==(Z if b else Y)
				for G in A(8):
					p,q,r,s=[o[A][G]for A in A(4)];t=[C[4096*(A+1)+8*G]for A in A(4)];u=(p+r*U)%B;v=(p-r*U)%B;w=(q*K+s*X)%B;x=(q*K-s*X)*a%B
					if any(A>=F for A in t)or[A%B for A in t]!=[(u+w)%B,(v+x)%B,(u-w)%B,(v-x)%B]:e+=1
			A8=-pow(B,-1,1<<64)&V;A9=pow(1<<64,-1,B);y=([F-1,0,B-1,1]if N else[4*B-1,0,2*B,3*B-1])+[M.randrange(F)for A in A(4)];z=([F-1,B-1,F-2,1]if N else[4*B-1,B,4*B-2,1])+[M.randrange(F)for A in A(4)];C={4096+8*A:y[A]for A in A(8)};C.update({8192+8*A:z[A]for A in A(8)});c,C,c=_em(W[l],{0:4096,1:8192,2:12288,19:B,20:2*B,21:A8,24:4160},C)
			for G in A(8):
				if C[12288+8*G]>=B or C[12288+8*G]!=y[G]*z[G]*A9%B:f+=1
		A0,A1,A2=pow(S,-1,O),pow(S,-1,P),pow(O,-1,P);A3=S*O
		for I in(16,32):
			Q=[pow(1<<64,1,A)*pow(I,-1,A)%A for A in R];AA=[pow(1<<64,-1,A)for A in R]
			for d in A(4):
				J=I//2;A4=[V]*J if d==0 else[0]*J if d==1 else[M.getrandbits(64)for A in A(J)];A5=[V]*J if d<2 else[M.getrandbits(64)for A in A(J)];C={}
				for(T,B)in enumerate(R):
					AB=[E(A4[A]*A5[C-A]for A in A(D(0,C-J+1),L(C+1,J)))%B for C in A(I)]
					for G in A(I):C[4096*(T+1)+8*G]=AB[G]*I*AA[T]%B+(0 if N and T==0 else M.randrange(3)*B)
				C.update({20480:Q[0],20488:H(Q[0],S),20496:Q[1],20504:H(Q[1],O),20512:Q[2],20520:H(Q[2],P),20528:A3&V,20536:A3>>64});A6,C,c=_em(W[n if N else m],{0:4096,1:8192,2:12288,3:16384,12:0,13:0,14:20480,17:4096+8*I,19:S,20:O,21:P,22:A0,23:H(A0,O),25:A1,26:H(A1,P),27:A2,28:H(A2,P)},C)
				if E(C[16384+8*A]<<64*A for A in A(I))+(A6[12]<<64*I)+(A6[13]<<64*(I+1))!=E(A4[A]<<64*A for A in A(J))*E(A5[A]<<64*A for A in A(J)):g+=1
		return e,f,g
	d,e,f=c(NTT3_55_PRIMES,0);g,h,i=c(NTT3_56_PRIMES,1);return dict(ok=R and S and d==e==f==g==h==i==0 and J<=39.7 and X<=44.2 and a<=15e1 and b<=15e1,primes_ok=R,primes56_ok=S,prod_log2=G(B.log2(N*O*P),4),prod56_log2=G(B.log2(Q*C*F),4),r4_harvey4p_x8_insns=Y,r4_harvey1p_x8_insns=Z,bf_rate=G(J,5),bf_cap=39.7,bf56_rate=G(X,5),bf56_cap=44.2,pwise_u_insns=I,crt3_u_insns=T,crt3_u56_insns=U,lin_rate=G(a,2),lin56_rate=G(b,2),lin_cap=15e1,bf_errs=d,pw_errs=e,conv_errs=f,bf56_errs=g,pw56_errs=h,conv56_errs=i)
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)
_FM_C=[None];_TMF_K={}
def _fm_convs():
	if _FM_C[0]is None:
		w=[B.log((545+k)/(544+k))for k in A(46)];c=[None,w[:]]
		for r in A(2,13):
			p=c[-1];x=[0.]*(N(p)+45)
			for i,a in enumerate(p):
				if a:
					for j,b in enumerate(w):x[i+j]+=a*b
			c.append([v/r for v in x])
		_FM_C[0]=c
	return _FM_C[0]
def tail_markov_fact(u4,k,rmax,rho_fn):
	ky=(u4,k,rmax)
	if ky in _TMF_K:return _TMF_K[ky]
	if k<0:return 1.
	u=u4/4.;ru=rho_fn(u)
	if ru<=0.:return 1.
	c=_fm_convs();bt=1.
	for r in A(1,L(rmax,k+1)+1):
		dn=B.comb(k+1,r);cv=c[r];ac=0.;bs=r*545
		for s,w in enumerate(cv):
			if w:t=(bs+s)/590.;ac+=w*(1. if u-t<=1. else rho_fn(u-t))
		v=(ac/ru)/dn
		if v<bt:bt=v
	_TMF_K[ky]=L(1.,bt);return _TMF_K[ky]
def verify_v70_bound_and_mont4(kp):
	R_BN=21888242871839275222246405745257275088548364400416034343698204186575808495617;rp=(-pow(R_BN,-1,1<<64))&V;rl=[(R_BN>>(64*i))&V for i in A(4)];st=open(kp).read()
	def gp(nm,s_=st):
		i0=s_.find(f'{nm}:');assert i0>=0,nm;out=[]
		for ln in s_[i0:].splitlines()[1:]:
			s=ln.split('//')[0].strip()
			if not s or(s.startswith('.')and not s.startswith('.L')):continue
			if s.endswith(':')and not s.startswith('.L'):break
			out.append(s)
		return out
	i1=gp('_desc_bound_q2_line8');rng=random.Random(20261204);ov=-1e9;e1=0
	for L_ in A(1,129):
		Av=rng.randint(1,10000);Bv=rng.randint(-500000,500000);Cv=rng.randint(0,1000000);tv=rng.randint(0,5000000);x0=rng.randint(-200,200);_,mm,sc=_em(i1,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:0x1000},{});ex=[1 if Av*(x0+j)**2+Bv*(x0+j)+Cv<=tv else 0 for j in A(L_)]
		for bi in A((L_+7)//8):
			bv=mm.get(0x1000+bi,0);n=L(8,L_-8*bi)
			for j in A(n):
				if((bv>>(n-1-j))&1)!=ex[8*bi+j]:e1+=1
		ov=D(ov,(sc+3)-4.5*L_)
	r64=True
	for Av,Bv,Cv,tv,x0,L_ in((1,0,5329,5329,-73,147),(1,0,0,5329,-73,147),(1,0,13689,13689,-117,235),(1,0,0,13689,-117,235),(1,0,22500,22500,-150,301),(1,0,0,22500,-150,301),(1<<42,-(1<<46),1<<61,(1<<62)-1,0,16),(1<<40,0,(1<<62)-100,(1<<62)-1,-5,12)):
		_,mm,_=_em(i1,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:0x1000},{});ex=[1 if Av*(x0+j)**2+Bv*(x0+j)+Cv<=tv else 0 for j in A(L_)]
		if any(not(0<=Av*(x0+j)**2+Bv*(x0+j)+Cv<(1<<63))for j in A(L_))or not(0<=tv<(1<<63)):r64=False
		for bi in A((L_+7)//8):
			bv=mm.get(0x1000+bi,0);n=L(8,L_-8*bi)
			for j in A(n):
				if((bv>>(n-1-j))&1)!=ex[8*bi+j]:e1+=1;r64=False
	Rm=150;M_=Rm*Rm;t1=[1]+[0]*M_
	for k in A(1,Rm+1):t1[k*k]=2
	nz=[i for i in A(M_+1)if t1[i]];t2=[0]*(M_+1)
	for a in nz:
		for b in nz:
			if a+b>M_:break
			t2[a+b]+=t1[a]*t1[b]
	def _km(a,b):p=lambda v:R.from_bytes(b''.join(x.to_bytes(6,'little')for x in v),'little');d=(p(a)*p(b)&((1<<48*(M_+1))-1)).to_bytes(6*(M_+1),'little');return[R.from_bytes(d[6*i:6*i+6],'little')for i in A(M_+1)]
	t4=_km(t2,t2);t6=_km(t4,t2);t5=_km(t4,t1);ps=[0]*(M_+1);ac=0
	for k in A(M_+1):ac+=t6[k];ps[k]=ac
	tr=L(((B.sumprod(t6[:r*r+1],ps[r*r::-1])-1)//2)/(((B.sumprod(t5[:r*r+1],ps[r*r::-1])+1)//2)*r)for r in A(2,Rm+1));i2=gp('_seg_mont4_cios');e2=m2=0;ir2=pow(1<<256,-1,R_BN)
	for _ in A(24):
		a=rng.randrange(R_BN);b=rng.randrange(R_BN);mm={}
		for k in A(4):mm[0x1000+8*k]=(a>>(64*k))&V;mm[0x2000+8*k]=(b>>(64*k))&V;mm[0x3000+8*k]=rl[k]
		_,mm,sc=_em(i2,{0:0x1000,1:0x2000,2:0x3000,3:rp,4:0x4000},mm)
		if E(mm.get(0x4000+8*k,0)<<(64*k)for k in A(4))!=(a*b*ir2)%R_BN:e2+=1
		m2=D(m2,sc)
	st2=open(Path(kp).parent/'kernels_v32.s').read();i3=gp('seg_desc_sieve_hit8',st2);e3=0;mm3={};bk_base=0x80000;in_base=0x10000;logp=0x12345678
	for bi in A(16):mm3[bk_base+8*bi]=0x100000+0x8000*bi
	exp_bk={bi:[]for bi in A(16)}
	for j in A(64):
		bi=rng.randrange(16);cell=rng.randrange(1<<26);w=(bi<<30)|cell;mm3[in_base+8*j]=w;exp_bk[bi].append((logp+((w<<38)&V))&V)
	_,mm3,sc3=_em(i3,{0:logp,1:8,2:in_base,3:in_base+64*8,17:bk_base},mm3)
	for bi in A(16):
		st_a=0x100000+0x8000*bi
		if mm3[bk_base+8*bi]!=st_a+8*N(exp_bk[bi]):e3+=1
		for k,ev_ in enumerate(exp_bk[bi]):
			if mm3.get(st_a+8*k,-1)!=ev_:e3+=1
	mm4={bk_base:0x104000,in_base:0,in_base+8:0};r4,mm4,sc4=_em(i3,{0:logp,1:8,2:in_base,3:in_base+64,17:bk_base},mm4)
	if sc4!=7 or mm4[bk_base]!=0x104008 or mm4.get(0x104000)!=logp:e3+=1
	sh8_rate=(sc3-1)/64.
	return{'ok':bool(e1==0 and r64 and ov<=30. and tr>=.7 and e2==0 and m2<=167 and e3==0 and sh8_rate<=5.75),'desc_bound_q2_errs':e1,'desc_bound_q2_range63_ok':r64,'desc_bound_prod_max_q':2*Rm*Rm+2*Rm+1,'theta_radius_range':[2,Rm],'desc_bound_max_ov':G(ov,3),'theta_min_ratio':G(tr,5),'mont4_errs':e2,'mont4_max_ir':m2,'desc_sieve_hit8_errs':e3,'desc_sieve_hit8_ir_per_hit':G(sh8_rate,4)}
def verify_v70_det_offspring(M,DESC,J_desc=None):
	import itertools as _it
	pl=M.load_data()['descent']['plan59'];ai=N(pl)==62 and all(N(r)==17 and isinstance(r[13],R)and isinstance(r[14],R)and r[13]>=0 and r[14]>=0 and isinstance(r[15],list)and N(r[15])>=1 and r[15][-1]==r[7]and all(isinstance(x,R)and 2<=x<=150 for x in r[15])and all(a<b for a,b in zip(r[15],r[15][1:]))and isinstance(r[16],R)and r[16]>=2 for r in pl);kb=getattr(DESC,'DET_MISS_K_BOOT',0);rmx=getattr(DESC,'FACT_R_MAX',0);don=bool(getattr(DESC,'DET_MISS_ON',0));g1=bool(getattr(DESC,'G_HI_ONE_ON',0));q2=bool(getattr(DESC,'BOUND_CELL_Q2_ON',0));mo=True
	for ti in A(92,101):
		t=ti/100.;pr=M.kappa_rho(2.,t)
		for ui in A(21,401,2):
			c=M.kappa_rho(ui/10.,t)
			if c<pr-1e-12:mo=False;break
			pr=c
		if not mo:break
	ps=[p for p in A(2,64)if all(p%d for d in A(2,B.isqrt(p)+1))];hp=[p for p in ps if p>=32];sm=[(1,0)]
	for p in ps:
		ih=1 if p>=32 else 0;nw=[]
		for v,c in sm:
			vp=v*p;cp=c+ih
			while vp<=1<<28:nw.append((vp,cp));vp*=p
		sm.extend(nw)
	iw=[c for v,c in sm if v>1<<27];nt=N(iw);ux=28./6.;rx=M.rho(ux);em={r:E(B.comb(c,r)for c in iw)/nt for r in A(1,6)};w1=[(B.log2(p)/6.,1./p)for p in hp];ub={}
	for r in A(1,6):
		ac=0.
		for cb in _it.combinations(w1,r):ts=E(x[0]for x in cb);ws=B.prod(x[1]for x in cb);ac+=ws*(1. if ux-ts<=1. else M.rho(ux-ts))
		ub[r]=ac/rx
	fr={r:G(em[r]/ub[r],4)for r in A(1,6)};fo=nt>150000 and max(iw)>=5 and all(0.<fr[r]<1. for r in A(1,6));J=J_desc if J_desc is not None else M.compute_ledger('bn254-gt-dlp')['descent'];bp=D(J['bot_p0'].values());be=abs(J['bbc']-kb)<1e-12;pe=abs(J['bbp']-kb*bp)<1e-12;n3=bool(J.get('boot_g2_full_g1_billed',0)and not J.get('boot_3gate_on',1));lg=bool(J.get('stage3_lo_markov_fail_ub',1.)<=5e-8 and J.get('eps_lo_det',0)==2e-4);z06=bool(J.get('zero_0p6_2core',0)and J.get('adapt_lad_on',0)and J.get('det_rung_cap_on',0)and J.get('det_rung_cap_k_min',0)>=2 and abs(J.get('b_coll_used',0.)-M.OP['lf'])<1e-9);ok=bool(don and g1 and q2 and ai and isinstance(kb,R)and kb>0 and rmx==5 and mo and fo and be and pe and n3 and lg and z06)
	return{'ok':ok,'det_miss_on':don,'g_hi_one_on':g1,'bound_cell_q2_on':q2,'zero_0p6_2core_ok':z06,'fact_r_max':rmx,'dag_rows_with_int_kf_kg':N(pl)if ai else 0,'dag_k_tot_range':[L(r[13]+r[14]for r in pl),D(r[13]+r[14]for r in pl)]if ai else[0,0],'det_miss_k_boot':kb,'kappa_rho_monotone_in_u_ok':mo,'exhaustive_smooth_B64_n':nt,'exhaustive_fm_r1_to_5_emp_over_ub':fr,'exhaustive_fm_all5_ok':fo,'boot_bbc_exact_int_ok':be,'boot_bbp_exact_det_ok':pe,'zero_h_eb0_3g_ok':n3,'stage3_lo_det_gate_ok':lg,'fractional_offspring_terms':0 if ok else-1}
def verify_100_prod_sq_qbins(M,DESC,seed=20261204):
	import bisect as _bi,verify_bn254_v6 as _V
	AG=M.load_data();AH=AG['t4_geom'];G6=M.build_exact_int_geom(AH)[0];AI=[[complex(a,b)for a,b in r]for r in AH['EMB_ZK']];BQ=[complex(a,b)for a,b in AH['EMB_W']];qf={k:[v[0]+v[1]*BQ[e]for e in A(3)]for k,v in((8,(1,0)),(6,(8,5)),(4,(30,6)),(2,(-4,-7)),(0,(-5,-2)))};An=tuple(tuple(z.real for z in r)for r in AI);Ao=tuple(tuple(z.imag for z in r)for r in AI);sp=B.sumprod
	def AL(a,b):
		u=D(D(abs(x)for x in a),D(abs(x)for x in b),1);lv=D(0,u.bit_length()-40);P=float(1<<lv);Q=[x/P for x in a];Rv=[x/P for x in b];nf=ng=0.
		for i in A(3):S=complex(sp(An[i],Q),sp(Ao[i],Q));T=complex(sp(An[i],Rv),sp(Ao[i],Rv));d2,e2=S*S,T*T;Fv=((M.U_BN254+1)*BQ[i]+2.)*d2+e2;ng+=B.log2(Fv.real*Fv.real+Fv.imag*Fv.imag)+4.*lv;g4,h4=d2*d2,e2*e2;Iv=qf[8][i]*g4*g4+qf[6][i]*g4*d2*e2+qf[4][i]*g4*h4+qf[2][i]*d2*h4*e2+qf[0][i]*h4*h4;nf+=B.log2(Iv.real*Iv.real+Iv.imag*Iv.imag)+16.*lv
		return nf,ng
	ld=B.log2(float(_V._det_int(G6)));fac=[B.factorial(k)for k in A(13)];AM=[]
	for r in A(2):
		for s in A(2):
			for t in A(5):
				ap=16-16*r-9*s-4*t
				if ap<0:continue
				for n1 in A(L(ap,12-r-s-t)+1):
					ao=n1+t+s+r
					if ao:AM.append((fac[12]//(fac[12-ao]*fac[n1]*fac[t]*fac[s]*fac[r])*(1<<ao),(n1,t,s,r)))
	Aq=[];A1=0
	for w,_ in AM:A1+=w;Aq.append(A1)
	BS=B.log2(AG['descent']['cells']['4']);rn=random.Random(seed);ru=random.Random(seed+1);cfa=[];cga=[];yr=[];om=0.;nt=0;de=0
	for bl in(62,70,80,90,100,110,120,130,145,165):
		cn=0
		while cn<10:
			q=rn.randrange(1<<(bl-1),(1<<bl)-1)|1
			while not M._isp(q):q+=2
			if M._ppow_h([0,1,0,0,0,0],q,q)!=[0,1,0,0,0,0]:continue
			hr=M._roots_mod(M.H_COEFFS,q)
			if not hr:continue
			r0=hr[0];wv=_V._eval_poly_mod(M.W_COEFFS,r0,q);lm=((M.U_BN254+1)*wv+2)%q
			if lm==0:continue
			cg=(-pow(lm,-1,q))%q
			if pow(cg,(q-1)//2,q)!=1:continue
			if q%4==3:xg=pow(cg,(q+1)//4,q)
			else:
				sq,eq=q-1,0
				while sq%2==0:sq//=2;eq+=1
				zq=2
				while pow(zq,(q-1)//2,q)!=q-1:zq+=1
				mq,cc,tq,rr=eq,pow(zq,sq,q),pow(cg,sq,q),pow(cg,(sq+1)//2,q)
				while tq!=1:
					ii,tt=1,tq*tq%q
					while tt!=1:tt=tt*tt%q;ii+=1
					bb=pow(cc,1<<(mq-ii-1),q);mq,cc,tq,rr=ii,bb*bb%q,tq*bb*bb%q,rr*bb%q
				xg=rr
			i3=pow(3,-1,q);rp=[1]
			for _ in A(5):rp.append(rp[-1]*r0%q)
			Ah=[E(M.ZK_NUM[d][b]*rp[b]for b in A(6))*i3%q for d in A(6)];A6=Ah+[(-xg*a)%q for a in Ah];i0=pow(A6[0],-1,q);Bm=[[q if a==0 else 0 for a in A(12)]]+[[-A6[a]*i0%q-(q if-A6[a]*i0%q>q//2 else 0)if b==0 else(1 if b==a else 0)for b in A(12)]for a in A(1,12)];B2=DESC.bareiss_lll_12d(DESC.bareiss_lll_12d(Bm,G6,1,1,0,11,40),G6,1,1,0,9,10);lns=[.5*B.log2(E(G6[i][j]*(v[i]*v[j]+v[6+i]*v[6+j])for i in A(6)for j in A(6)))for v in B2];om=D(om,2.**((E(lns)-B.log2(q)-ld)/12.));A7=(B.log2(q)+BS)/12.;NT=[[B2[j][i]for j in A(12)]for i in A(12)];ym=E(wt*M._rho_fast((48.*A7+bf)/59.)*M._rho_fast((12.*A7+DESC.LOG2U6+bg-bl)/59.)for wt,bf,bg in DESC.QBINS);ys=0.
			for v in B2:aq=E(v[k]*Ah[k]for k in A(6))%q;bq=E(v[6+k]*Ah[k]for k in A(6))%q;de+=(lm*aq*aq+bq*bq)%q!=0
			for _ in A(24):n1,t_,s_,r_=AM[_bi.bisect_left(Aq,ru.randrange(A1)+1)][1];u=[1]*n1+[2]*t_+[3]*s_+[4]*r_+[0]*(12-n1-t_-s_-r_);ru.shuffle(u);u=[x*(1 if ru.getrandbits(1)else-1)for x in u];U=[sp(NT[k],u)for k in A(12)];aq=E(U[k]*Ah[k]for k in A(6))%q;bq=E(U[6+k]*Ah[k]for k in A(6))%q;de+=(lm*aq*aq+bq*bq)%q!=0;vf,vg=AL(U[:6],U[6:]);cfa.append(vf-48.*A7);cga.append(vg-12.*A7-DESC.LOG2U6);ys+=M._rho_fast(vf/59.)*M._rho_fast((vg-bl)/59.)
			yr.append(ys/24./D(ym,1e-300));nt+=1;cn+=1
	cfa.sort();cga.sort();Np=N(cfa);cf5=[G(cfa[B.ceil((k+1)/6.*Np)-1],2)for k in A(5)];cf99=G(cfa[B.ceil(.99*Np)-1],2);cfmx=G(cfa[-1],2);cg6=[G(cga[L(Np-1,B.ceil((k+1)/6.*Np)-1)],2)for k in A(6)];cfl=[G(cfa[B.floor(k/6.*Np)],2)for k in A(6)];cgl=[G(cga[B.floor(k/6.*Np)],2)for k in A(6)];ymn=E(yr)/nt;ymd=sorted(yr)[nt//2];ok=bool(nt==100 and de==0 and om<1.6 and all(cf5[k]<=DESC.QBINS[k][1]for k in A(5))and cf99<=DESC.QBINS[5][1]and all(cg6[k]<=DESC.QBINS[k][2]for k in A(6))and all(cfl[k]>=DESC.QBINS_LO[k][0]and cgl[k]>=DESC.QBINS_LO[k][1]for k in A(6))and ymn>=1.5 and ymd>=1.5 and L(yr)>=1.);return{'ok':ok,'lattices':nt,'points':Np,'exact_q_div_checks':12*nt+Np,'exact_q_div_errs':de,'orth_defect_12th_max':G(om,4),'cf_sextiles_1_5':cf5,'cf_p99':cf99,'cf_max':cfmx,'cg_sextiles_1_6':cg6,'cf_lo_6':cfl,'cg_lo_6':cgl,'mean_lattice_yield_over_qbins':G(ymn,2),'med_lattice_yield_over_qbins':G(ymd,2),'min_lattice_yield_over_qbins':G(L(yr),2),'bit_range':[62,165]}
