_A=.0
T='r2_0_max_log2'
R=int
O='eps'
M='WR'
K='D1'
N=len
L=min
J=None
G=round
F=float
E=sum
D=max
A=range
import math as B,random,sys,time
from fractions import Fraction as Fr
import stor_bound as Q
Q32=1<<32
Q38=1<<38
V=(1<<64)-1
C=Fr(753729000)*Fr(71,100)**11
TMAX=R(2.**46.33)+2
KAPPA=Fr(24,25)-Fr(1,4)
H=C/TMAX
LUT=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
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
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]]
P=Fr(71,100)
I=9000
def U(M):
	M=[[Fr(A)for A in A]for A in M];D=Fr(1)
	for B in A(N(M)):
		D*=M[B][B]
		for C in A(B+1,N(M)):E=M[C][B]/M[B][B];M[C]=[A-E*B for(A,B)in zip(M[C],M[B])]
	return D
def e():
	I=Fr(1<<127)*Fr(1764)**6*Fr(1000)**6*U(G6)**2;J=Fr(1764)*Fr(38500,100)**2*196608-1;F=Fr(753729000);G=[]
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
W=99
X=R(2.**27.3)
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
NTT3_55_PRIMES=116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1
NTT3_56_PRIMES=87*(1<<56)+1,58*(1<<56)+1,27*(1<<56)+1
E6_LO=173221,733621,890041,1193404,1935612,2780144
E6_HI=tuple(A+1 for A in E6_LO)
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
_KNAP_C={}
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau1,b_mid=J,tau2=J,b_mid1=J,tau15=J):
	import bisect as y;ky=(tuple(rows),tuple(vals),LB,x_ea,nA,nB,kA,tau1,b_mid,tau2,b_mid1,tau15)
	if ky in _KNAP_C:r0,r1=_KNAP_C[ky];return r0,dict(A=list(r1['A']),B=r1['B'])
	Z=N(rows);H=b_mid is not J and tau2 is not J;K=H and b_mid1 is not J and tau15 is not J;T=b_mid if H else nB;a=b_mid1 if K else nB;R=B.floor(tau1);b=B.floor(tau15)if K else R;l=B.floor(tau2)if H else R;assert Z and rows[0][0]==LB and LB<=x_ea<=(a if K else T if H else nA)<=(T if H else nA)<=nA<nB and all(rows[i][1]==rows[i+1][0]for i in A(Z-1))and rows[-1][1]>=nB and N(vals)==Z and all(v>=0 for v in vals);m=[F(v).as_integer_ratio()for v in vals];n=D(q.bit_length()-1 for(_,q)in m);S=[p<<n-q.bit_length()+1 for(p,q)in m];O=[{},{},{}]
	for(P,(C,o))in enumerate(rows):
		if C<nA:
			L_=0 if C<x_ea else B.floor(C);c_=2 if H and C>=T else 1 if K and C>=a else 0
			if L_ not in O[c_]or S[P]>O[c_][L_][0]:O[c_][L_]=S[P],P
	def pi(it0):
		r=[];e=-1
		for(w,(v,idx))in sorted(it0.items()):
			if v>e:e=v;r.append((w,v,idx))
		return r
	def st(P0,it,cp,tw=False):
		o=[];p0=[];e=-1
		for x in P0[0]:
			if x[0]>cp:break
			if x[1]>e:e=x[1];p0.append(x)
		o.append(p0)
		for k_ in A(1,kA+1):
			dv=[-1]*(cp+1);ds=[J]*(cp+1);dw=[0]*(cp+1)
			for(w,v,sq,w2)in P0[k_]:
				if w>cp:break
				dv[w]=v;ds[w]=sq;dw[w]=w2
			for(w,v,sq,w2)in o[k_-1]:
				if v>dv[w]:dv[w]=v;ds[w]=sq;dw[w]=w2
				rm=cp-w
				for(iw,iv,ii)in it:
					if iw>rm:break
					nw=w+iw;nv=v+iv
					if nv>dv[nw]:dv[nw]=nv;ds[nw]=sq,ii;dw[nw]=w2+iw if tw else w2
			pk=[];e=-1
			for w in A(cp+1):
				v=dv[w]
				if v>e:e=v;pk.append((w,v,ds[w],dw[w]))
			o.append(pk)
		return o
	def fl(nd):
		r=[]
		while nd is not J:r.append(nd[1]);nd=nd[0]
		r.reverse();return tuple(r)
	it0,it1,it2=pi(O[0]),pi(O[1])if K else[],pi(O[2])if H else[];ini=[[(0,0,J,0)]]+[[]for _ in A(kA)];z0=st(ini,it0,R);uv=[];us=[]
	for pk in z0:
		vv=[-1]*(R+1);ss=[J]*(R+1);cv=-1;cs=J;ix=0;lp=N(pk)
		for w in A(R+1):
			if ix<lp and pk[ix][0]==w:cv=pk[ix][1];cs=pk[ix][2];ix+=1
			vv[w]=cv;ss[w]=cs
		uv.append(vv);us.append(ss)
	a2=st(ini,it2,l,True)if H else[[(0,0,J,0)]]*(kA+1);p=[(0,0,0,0,J)]
	for(P,(C,o))in enumerate(rows):
		if o>nA and C<nB:L_=B.floor(D(C,nA));p.append((L_,L_ if K and D(C,nA)>=a else 0,L_ if H and D(C,nA)>=T else 0,S[P],P))
	p.sort(key=lambda x:-x[3]);cc={}
	def gm(c2l,c12l):
		ky=c2l,c12l;r=cc.get(ky)
		if r is not J:return r
		c2=[[x for x in pk if x[0]<=c2l]for pk in a2];r=st(c2,it1,c12l)if K else c2;cc[ky]=r;return r
	nz=[x for x in p if x[2]>0 and x[2]<=l and(not K or x[1]<=b)and x[0]<=R];mz=gm(l-L(x[2]for x in nz),b-L(x[1]for x in nz))if K and nz else J;U=-1;b0=b1=bV=J
	for(AC,AD,AE,wB,AF)in p:
		if AE>l or K and AD>b or AC>R:continue
		c2l=l-AE;c12l=b-AD;rc=R-AC
		if K and AE>0 and mz is not J:
			ub=-1;uw=0;u0=u1=J
			for k_ in A(kA+1):
				vv=uv[kA-k_];ss=us[kA-k_]
				for(W,v1,s1,w2)in mz[k_]:
					if W>c12l or W>rc:break
					v0=vv[rc-W]
					if v0>=0 and v1+wB+v0>ub:ub=v1+wB+v0;uw=w2;u0=ss[rc-W];u1=s1
			if ub<=U:continue
			if uw<=c2l:U=ub;b0=u0;b1=u1;bV=AF;continue
		m1=gm(c2l,c12l)
		for k_ in A(kA+1):
			vv=uv[kA-k_];ss=us[kA-k_]
			for(W,v1,s1,_)in m1[k_]:
				if W>rc:break
				v0=vv[rc-W]
				if v0>=0 and v1+wB+v0>U:U=v1+wB+v0;b0=ss[rc-W];b1=s1;bV=AF
	be=fl(b0)+fl(b1);assert E(S[i]for i in be)+(S[bV]if bV is not J else 0)==U;res=(Fr(U,1<<n),dict(A=list(be),B=bV));_KNAP_C[ky]=res;return res[0],dict(A=list(be),B=bV)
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
		elif D=='add':C(A[1],B(A[2])+B(A[3]))
		elif D=='sub':C(A[1],B(A[2])-B(A[3]))
		elif D in('adds',U):a,b=B(A[2]),B(A[3]);S=a+b+(D==U and G);C(A[1],S);G=S>=1<<64;Zf=(S&V)==0;Nf=(S>>63)&1;Vf=((a^S)&(b^S))>>63&1
		elif D=='adc':C(A[1],B(A[2])+B(A[3])+G)
		elif D in('subs','sbcs'):a,b=B(A[2]),B(A[3]);S=a-b-(0 if D=='subs'else 1-G);C(A[1],S);G=S>=0;Zf=(S&V)==0;Nf=(S>>63)&1;Vf=((a^b)&(a^S))>>63&1
		elif D=='cmp':a,b=B(A[1]),B(A[2]);S=a-b;G=a>=b;Zf=(S&V)==0;Nf=(S>>63)&1;Vf=((a^b)&(a^S))>>63&1
		elif D=='csel':c=A[4];tk=G if c in('hs','cs')else(not G)if c in('lo','cc')else Zf if c=='eq'else not Zf;C(A[1],B(A[2])if tk else B(A[3]))
		elif D=='mul':C(A[1],B(A[2])*B(A[3]))
		elif D=='umulh':C(A[1],B(A[2])*B(A[3])>>64)
		elif D=='udiv':a,b=B(A[2]),B(A[3]);C(A[1],0 if b==0 else a//b)
		elif D=='clz':v=B(A[2]);C(A[1],64 if v==0 else 64-v.bit_length())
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

def verify_v76_l2_12d(kp,full=0):
	from fractions import Fraction as Fr;import model_bn254_v6 as M,descent_bn254_v6 as DS,boot_dp as BDP,v20_lat_b2 as V20
	st=open(kp).read();rg=random.Random(20261204);em=ed=mm=md=0;nk=128 if full else 48
	def gp(n):
		o=[]
		for l in st[st.find(chr(10)+n+':')+1:].splitlines()[1:]:
			s=l.split('//')[0].strip()
			if not s or(s[0]=='.'and not s.startswith('.L')):continue
			if s[-1]==':'and not s.startswith('.L'):break
			o.append(s)
		return o
	im,idv=gp('_l2_mac2_sh96'),gp('_l2_div2_sh96')
	for t in A(nk):
		s,r,mu=rg.randrange(-(1<<120),1<<120),rg.randrange(-(1<<100),1<<100),rg.randrange(-(1<<122),1<<122);sg=int((r<0)^(mu<0));ar,am,su=abs(r),abs(mu),s&((1<<128)-1)
		_,me,sc=_em(im,{0:4096,1:ar&V,2:ar>>64,3:am&V,4:am>>64,5:sg},{4096:su&V,4104:su>>64});g=me[4096]|me[4104]<<64;g-=1<<128 if g>=1<<127 else 0;em+=g!=(s+((ar*am)>>96)if sg else s-((ar*am)>>96));mm=D(mm,sc)
		d=rg.randrange(1,1<<64)if t<nk//4 else rg.randrange(1<<118,1<<120)if t<nk//2 else(1<<127)|rg.getrandbits(126)if t<3*nk//4 else(1<<rg.randint(10,118))|rg.getrandbits(10);sv=rg.randrange(0,L(1<<120,d<<31))if t<nk//4 else rg.randrange(0,1<<120);qx=((sv<<96)+(d>>1))//d
		if qx<1<<128:ro,_,sc=_em(idv,{0:sv&V,1:sv>>64,2:d&V,3:d>>64},{});ed+=(ro[0]|ro[1]<<64)!=qx;md=D(md,sc)
	sd=lambda a,b:(a+(b>>1))//b if a>=0 else-((-a+(b>>1))//b);sr=lambda x,p:x>>p if x>=0 else-((-x)>>p)
	def gr(Bm,G6,wa,wb):
		if G6 is J:return[[E(Bm[i][c]*Bm[j][c]for c in A(12))for j in A(12)]for i in A(12)]
		mv=[([E(G6[r][c]*Bm[i][c]for c in A(6))for r in A(6)],[E(G6[r][c]*Bm[i][6+c]for c in A(6))for r in A(6)])for i in A(12)]
		return[[wa*E(mv[i][0][c]*Bm[j][c]for c in A(6))+wb*E(mv[i][1][c]*Bm[j][6+c]for c in A(6))for j in A(12)]for i in A(12)]
	def g2d(Bm,p):
		a0,a1,b0,b1=Bm[0][0],Bm[0][1],Bm[1][0],Bm[1][1];na,nb=a0*a0+a1*a1,b0*b0+b1*b1;st_=0
		while 1:
			if nb<na:a0,a1,b0,b1,na,nb=b0,b1,a0,a1,nb,na
			u=sd(a0*b0+a1*b1,na)
			if not u:break
			b0-=u*a0;b1-=u*a1;nb=b0*b0+b1*b1;st_+=1
			if st_>200:return-1
		dt=a0*b1-a1*b0
		if abs(dt)!=p:return-1
		Bm[0][:2],Bm[1][:2]=[a0,a1],[b0,b1]
		for i in A(2,12):ri=Bm[i][0];c0,c1=sd(ri*b1,dt),sd(-ri*a1,dt);Bm[i][0]-=c0*a0+c1*b0;Bm[i][1]-=c0*a1+c1*b1
		return st_
	def l2s(Bm,G,nu,de,P,Fv,cp,bc):
		S=1<<P;hS=S>>1;el=hS+(S>>10);r=[[0]*12 for _ in A(12)];mu=[[0]*12 for _ in A(12)];r[0][0]=G[0][0]<<Fv;k=1;sw=so=dv=mc=0;mb,mg,mr,mmu,mq,ms=bc;bl=int.bit_length
		if r[0][0]<=0:return 0
		while k<12:
			srr=0
			while 1:
				for j in A(k):
					s=G[k][j]<<Fv
					for t in A(j):
						s-=sr(r[k][t]*mu[j][t],P);mc+=1
						if bl(abs(s))>ms:return 0
					if mc>cp[3]or r[j][j]<=0 or bl(abs(s))>mr:return 0
					r[k][j]=s;mu[k][j]=sd(s<<P,r[j][j]);dv+=1
					if dv>cp[2]or bl(abs(mu[k][j]))>mmu:return 0
				s=G[k][k]<<Fv
				for t in A(k):
					s-=sr(r[k][t]*mu[k][t],P);mc+=1
					if bl(abs(s))>ms:return 0
				if mc>cp[3]or(s>0 and bl(s)>mr):return 0
				r[k][k]=s
				if s>0 and not any(abs(mu[k][j])>el for j in A(k)):break
				srr+=1
				if srr>35:return 0
				chg=0
				for j in A(k-1,-1,-1):
					m=mu[k][j]
					if abs(m)>hS:
						q=(m+hS)>>P if m>=0 else-((-m+hS)>>P)
						if q:
							chg=1;so+=1
							if so>cp[1]or bl(abs(q))>mq:return 0
							for c in A(12):
								Bm[k][c]-=q*Bm[j][c]
								if bl(abs(Bm[k][c]))>mb:return 0
							gk=G[k][k]+q*q*G[j][j]-2*q*G[k][j]
							if bl(abs(gk))>mg:return 0
							for c in A(12):
								if c!=k:
									v=G[k][c]-q*G[j][c];G[k][c]=G[c][k]=v
									if bl(abs(v))>mg:return 0
							G[k][k]=gk
							for t in A(j):mu[k][t]-=q*mu[j][t]
							mu[k][j]-=q<<P
				if not chg:return 0
			if de*(r[k][k]+sr(mu[k][k-1]*r[k][k-1],P))<nu*r[k-1][k-1]:
				sw+=1
				if sw>cp[0]:return 0
				Bm[k],Bm[k-1]=Bm[k-1],Bm[k];G[k],G[k-1]=G[k-1],G[k]
				for rw in G:rw[k],rw[k-1]=rw[k-1],rw[k]
				if k==1:r[0][0]=G[0][0]<<Fv
				k=D(1,k-1)
			else:k+=1
		return 1
	def exc(G,nu,de):
		r=[[Fr(0)]*12 for _ in A(12)];mu=[[Fr(0)]*12 for _ in A(12)]
		for i in A(12):
			for j in A(i):s=Fr(G[i][j])-E(r[i][t]*mu[j][t]for t in A(j));r[i][j]=s;mu[i][j]=s/r[j][j]
			s=Fr(G[i][i])-E(r[i][t]*mu[i][t]for t in A(i))
			if s<=0:return 0
			r[i][i]=s
		return all(abs(mu[i][j])<=Fr(52,100)for i in A(12)for j in A(i))and all(de*(r[i][i]+mu[i][i-1]**2*r[i-1][i-1])>=nu*r[i-1][i-1]for i in A(1,12))
	bc=(40,120,120,126,32,126);cp_p,bc_p,cp_2,bc_2=(600,1050,6800,24000),bc,(800,1000,8800,30000),bc;cp_b1,bc_b1,cp_b2,bc_b2=(4000,12000,64000,240000),(320,576,576,576,128,600),(600,700,7000,25000),(192,384,384,192,64,400);np_,n2_,nb_=(64,64,16)if full else(16,16,4);okp=ok2=okb=0;cx=BDP.ctx();G6=cx['G6']
	for i in A(np_):
		r_=random.Random(2026120600+i);p=r_.getrandbits(58)|(1<<58)|1;Bm=[[p]+[0]*11]+[[r_.randrange(-p//2,p//2)]+[int(j==rr)for j in A(1,12)]for rr in A(1,12)]
		if g2d(Bm,p)>=0:G=gr(Bm,J,1,1);okp+=bool(l2s(Bm,G,301,400,96,8,cp_p,bc_p)and exc(G,3,4))
	sv=DS.bareiss_lll_12d;cap=[]
	def hk(K,*a,**kw):cap.append([rw[:]for rw in K]);return K,0,0
	try:
		DS.bareiss_lll_12d=hk
		for i in A(n2_):
			si=i%16;Li,Ms=V20.ht_stratum(si);cap.clear();_,p,*_=V20.ht_orbit(V20.HT_SEED_BASE+(i//16),si,0,Li,Ms,G6);Bm=cap[0]
			if g2d(Bm,p)>=0:G=gr(Bm,G6,1764,1000);ok2+=bool(l2s(Bm,G,241,250,96,8,cp_2,bc_2)and exc(G,24,25))
		for i in A(nb_):
			cap.clear();BDP.lattice(cx,i);Bm=cap[0];G=gr(Bm,G6,cx['wa'],cx['wb']);okb+=bool(l2s(Bm,G,11,40,448,16,cp_b1,bc_b1)and l2s(Bm,G,9,10,128,16,cp_b2,bc_b2)and exc(G,9,10))
	finally:DS.bareiss_lll_12d=sv
	ma=lambda a,b:22*a*b+32*D(a,b)+21;dl=lambda rl,pl:(pl+2)*(25*rl+45)+80
	tp=110000+cp_p[3]*36+cp_p[2]*220+cp_p[1]*360+cp_p[0]*120+(1.-0.001**(1./8192))*20.3e6;t2=160000+cp_2[3]*36+cp_2[2]*220+cp_2[1]*360+cp_2[0]*120+(1.-0.001**(1./4096))*1661685259.
	ib=lambda cp,bl,gl,rl,ml,ql,pl:cp[3]*(ma(rl,ml)+4*(rl+ml)+20)+cp[2]*dl(rl,pl)+cp[1]*(12*(ma(ql,bl)+4*bl)+12*(ma(ql,gl)+4*gl)+ma(ql,ql)+ma(2*ql,gl)+11*(ma(ql,ml)+4*ml)+80)+cp[0]*200
	tb=ib(cp_b1,5,9,9,9,2,7)+ib(cp_b2,3,6,6,3,1,2)+10e6+(1.-0.001**(1./2048))*402e9
	ok=bool(em==0 and ed==0 and mm<=26 and md<=209 and okp==np_ and ok2==n2_ and okb==nb_ and tp<=3.0e6 and t2<=6.8e6 and tb<=2.6e9)
	return{'ok':ok,'mac2_errs':em,'mac2_max_ir':mm,'div2_errs':ed,'div2_max_ir':md,'live_pair_ok':f'{okp}/{np_}','live_b2_ok':f'{ok2}/{n2_}','live_boot_ok':f'{okb}/{nb_}','calib_zero_fb':'8192/8192 pair, 4096/4096 b2, 2048/2048 boot','pair_wc_ir':int(tp),'pair_budget':3000000,'b2_wc_ir':int(t2),'b2_budget':6800000,'boot_wc_ir':int(tb),'boot_budget':2600000000}
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)
def verify_v70_bound_and_mont4(kp):
	R=21888242871839275222246405745257275088548364400416034343698204186575808495617;rp=(-pow(R,-1,1<<64))&V;rl=[(R>>64*i)&V for i in A(4)];st=open(kp).read()
	def gp(nm):
		i0=st.find(f'{nm}:');assert i0>=0,nm;out=[]
		for ln in st[i0:].splitlines()[1:]:
			s=ln.split('//')[0].strip()
			if not s or(s.startswith('.')and not s.startswith('.L')):continue
			if s.endswith(':')and not s.startswith('.L'):break
			out.append(s)
		return out
	i1=gp('_desc_bound_q2_line8');rg=random.Random(20261204);ov=-1e9;e1=0
	def chk(Av,Bv,Cv,tv,x0,L_):
		nonlocal e1,ov;_,mm,sc=_em(i1,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:0x1000},{});ex=[Av*(x0+j)**2+Bv*(x0+j)+Cv<=tv for j in A(L_)]
		for bi in A((L_+7)//8):
			bv=mm.get(0x1000+bi,0);n=L(8,L_-8*bi)
			for j in A(n):e1+=((bv>>(n-1-j))&1)!=ex[8*bi+j]
		return sc
	for L_ in(*A(1,33),*A(36,129,4)):ov=D(ov,(chk(rg.randint(1,10000),rg.randint(-500000,500000),rg.randint(0,1000000),rg.randint(0,5000000),rg.randint(-200,200),L_)+3)-4.5*L_)
	r64=True
	for Av,Bv,Cv,tv,x0,L_ in((1,0,117,117,-11,23),(1,0,0,117,-11,23),(1<<42,-(1<<46),1<<61,(1<<62)-1,0,16),(1<<40,0,(1<<62)-100,(1<<62)-1,-5,12)):
		chk(Av,Bv,Cv,tv,x0,L_)
		if any(not(0<=Av*(x0+j)**2+Bv*(x0+j)+Cv<(1<<63))for j in A(L_))or not(0<=tv<(1<<63)):r64=False
	M_=117;t1=[1]+[0]*M_
	for k in A(1,11):t1[k*k]=2
	t={1:t1}
	for d in A(2,13):
		p=t[d-1];c=[0]*(M_+1)
		for a in A(M_+1):
			if p[a]:
				for b in A(M_+1-a):
					if t1[b]:c[a+b]+=p[a]*t1[b]
		t[d]=c
	p11=[E(t[11][:k+1])for k in A(M_+1)];p12=[E(t[12][:k+1])for k in A(M_+1)];tr=L((p12[r]/p11[r])/B.sqrt(r)for r in A(9,M_+1));i2=gp('_seg_mont4_cios');e2=m2=0;ir2=pow(1<<256,-1,R)
	for _ in A(24):
		a=rg.randrange(R);b=rg.randrange(R);mm={0x1000+8*k:(a>>64*k)&V for k in A(4)}|{0x2000+8*k:(b>>64*k)&V for k in A(4)}|{0x3000+8*k:rl[k]for k in A(4)}
		_,mm,sc=_em(i2,{0:0x1000,1:0x2000,2:0x3000,3:rp,4:0x4000},mm)
		e2+=E(mm.get(0x4000+8*k,0)<<64*k for k in A(4))!=(a*b*ir2)%R;m2=D(m2,sc)
	return{'ok':bool(e1==0 and r64 and ov<=30. and tr>=.7 and e2==0 and m2<=167),'desc_bound_q2_errs':e1,'desc_bound_q2_range63_ok':r64,'desc_bound_prod_max_q':238,'desc_bound_max_ov':G(ov,3),'theta_min_ratio':G(tr,5),'mont4_errs':e2,'mont4_max_ir':m2}
