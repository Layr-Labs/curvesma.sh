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
y=1960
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
		while True:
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
AD=99
X=R(2.**25.15)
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
def AK():return(10+8*52)+(11+180+14)+65+26+2*(164+92+332)+42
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
AB={};BOT_R_F=A4(ord(c)+1 for c in'999::::;;;;<<<<======>>>>???@@@@@AAAABBBBCCCCD');BOT_R_G=A4(ord(c)+1 for c in'9:::::;;;;<<<<=====>>>>????@@@AAAAABBBBCCDDDDD')
def boot_gate_knapsack_sg(rows,vals,LB,x_ea,nA,nB,kA,tau1,gates=(),sc=2):
	O=rows;G=kA;gs=A4((F(a),F(b))for a,b in gates);v=A4(O),A4(vals),LB,x_ea,nA,nB,G,tau1,gs,sc
	if v in AB:AW,AC=AB[v];return AW,V(A=j(AC['A']),B=AC['B'])
	w=N(O);bs=[x_ea]+[a for a,_ in gs];cp=[B.floor(sc*tau1)]+[B.floor(sc*b)for _,b in gs];nb=N(bs);assert w and O[0][0]==LB and LB<=bs[0]<=nA<nB and W(bs[a]<=bs[a+1]and cp[a]>=cp[a+1]for a in A(nb-1))and bs[-1]<=nA and W(O[a][1]==O[a+1][0]for a in A(w-1))and O[-1][1]>=nB and N(vals)==w and W(a>=0 for a in vals);AD=[F(a).as_integer_ratio()for a in vals];AE=H(a.bit_length()-1 for _,a in AD);fv=[a<<AE-b.bit_length()+1 for a,b in AD];bi=[{}for _ in A(nb)]
	for Y,(I,AF)in U(O):
		if I<nA:
			wt=0 if I<x_ea else B.floor(sc*I);bj=0
			for a in A(1,nb):
				if I>=bs[a]:bj=a
			if wt not in bi[bj]or fv[Y]>bi[bj][wt][0]:bi[bj][wt]=fv[Y],Y
	its=[]
	for d in bi:
		o=[];c=-1
		for wt,(val,Y)in sorted(d.items()):
			if val>c:c=val;o.append((wt,val,Y))
		its.append(o)
	def stp(P0,it,cap,tr=0):
		J=[[K for K in P0[0]if K[0]<=cap]]
		if not it:return J+[[K for K in P0[R]if K[0]<=cap]for R in A(1,G+1)]
		mw,w0=it[-1][0],it[0][0]
		for R in A(1,G+1):
			pp,pc=J[R-1],P0[R]
			if not pp:J.append([K for K in pc if K[0]<=cap]);continue
			mx=L(cap,H(pp[-1][0]+mw,pc[-1][0]if pc else 0));mn=0 if tr else L(pp[0][0],pc[0][0]if pc else pp[0][0])
			if mn>mx:J.append([]);continue
			Fa=[-1]*(mx-mn+1);La=[D]*(mx+1)if tr else D
			for t_ in pc:
				if t_[0]>mx:break
				Fa[t_[0]-mn]=t_[1]
				if tr:La[t_[0]]=t_[2]
			for t_ in pp:
				x,y=t_[0],t_[1]
				if x>mx:break
				xm=x-mn
				if y>Fa[xm]:
					Fa[xm]=y
					if tr:La[x]=t_[2]
				u=mx-x
				if u<w0:continue
				for wt,iv,ix in it:
					if wt>u:break
					nx,ny=xm+wt,y+iv
					if ny>Fa[nx]:
						Fa[nx]=ny
						if tr:La[nx]=(t_[2],ix)
			T=[];c=-1
			for x,y in U(Fa,mn):
				if y>c:c=y;T.append((x,y,La[x])if tr else(x,y))
			J.append(T)
		return J
	it_=[[(0,0,D)]]+[[]for _ in A(G)];iv_=[[(0,0)]]+[[]for _ in A(G)];P0=stp(it_,its[0],cp[0],1);Z0=[];N0=[]
	for m in P0:
		zz=[-1]*(cp[0]+1);nn=[D]*(cp[0]+1);bv=-1;bn=D;g=0;ml=N(m)
		for x in A(cp[0]+1):
			if g<ml and m[g][0]==x:bv,bn=m[g][1],m[g][2];g+=1
			zz[x]=bv;nn[x]=bn
		Z0.append(zz);N0.append(nn)
	bb={0:(0,D)}
	for Y,(I,AF)in U(O):
		if AF>nA and I<nB:
			wb=B.floor(sc*H(I,nA))
			if wb<=cp[-1]and(wb not in bb or fv[Y]>bb[wb][0]):bb[wb]=fv[Y],Y
	bp=[];bc=-1
	for wb,(vb,ib)in sorted(bb.items()):
		if vb>bc:bc=vb;bp.append((wb,vb,ib))
	def ev(P,wb,vb):
		r0=cp[0]-wb
		if r0<0:return-1
		ub=-1
		for R in A(G+1):
			zz=Z0[G-R]
			for t_ in P[R]:
				if t_[0]>r0:break
				s0=zz[r0-t_[0]]
				if s0>=0 and t_[1]+vb+s0>ub:ub=t_[1]+vb+s0
		return ub
	def rv(wb,tr=0):
		P=it_ if tr else iv_
		for a in A(nb-1,0,-1):
			cj=cp[a]-wb
			if cj<0:return D
			P=stp(P,its[a],cj,tr)
		return P
	bbest=-1;bwb=bvb=0;bib=Pt_hi=D;whs=-1;pb=[x for x in bp if x[0]>0]
	if pb:
		wh,vh,ih=pb[-1];whs=wh;Pt_hi=rv(wh,1)
		if Pt_hi is not D:
			vv=ev(Pt_hi,wh,vh)
			if vv>bbest:bbest,bwb,bvb,bib=vv,wh,vh,ih
		if N(pb)>1:
			Pub=rv(pb[0][0])
			if Pub is not D:
				vv=ev(Pub,pb[0][0],pb[0][1])
				if vv>bbest:bbest,bwb,bvb,bib=vv,*pb[0]
				for wb,vb,ib in pb[1:-1]:
					if ev(Pub,wb,vb)<=bbest:continue
					P=rv(wb)
					if P is D:break
					Pub=P;vv=ev(P,wb,vb)
					if vv>bbest:bbest,bwb,bvb,bib=vv,wb,vb,ib
	if G*H((it[-1][1]for it in its if it),default=0)>bbest:
		P0b=rv(0)
		if P0b is not D:
			vv=ev(P0b,0,0)
			if vv>bbest:bbest,bwb,bvb,bib=vv,0,0,D
	P=Pt_hi if bwb==whs and Pt_hi is not D else rv(bwb,1);r0=cp[0]-bwb;b=-1;A6=A7=cb=D
	for R in A(G+1):
		zz,nn=Z0[G-R],N0[G-R]
		for x,y,z in P[R]:
			if x>r0:break
			s0=zz[r0-x]
			if s0>=0 and y+bvb+s0>b:b,A6,A7,cb=y+bvb+s0,nn[r0-x],z,bib
	assert b==bbest
	def up(nd):
		o=[]
		while nd is not D:o.append(nd[1]);nd=nd[0]
		return o[::-1]
	AA=up(A6)+up(A7);assert E(fv[a]for a in AA)+(fv[cb]if cb is not D else 0)==b;AV=Fr(b,1<<AE),V(A=AA,B=cb);AB[v]=AV;return AV[0],V(A=j(AA),B=cb)
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau1,b_mid=D,tau2=D,b_mid1=D,tau15=D):
	gs=[]
	if b_mid1 is not D and tau15 is not D and b_mid is not D and tau2 is not D:gs.append((b_mid1,tau15))
	if b_mid is not D and tau2 is not D:gs.append((b_mid,tau2))
	return boot_gate_knapsack_sg(rows,vals,LB,x_ea,nA,nB,kA,tau1,A4(gs))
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
	G=ms;E=(n-b)/G;M=[B.log1p(E/(b+a*E))for a in A(G)];h=[M[a]if a<kx else O for a in A(G)];i=[M[a]if a>=iA else O for a in A(G)];V=[[k]]
	for c in A(1,kA+1):V.append([a/c for a in Q(V[-1],h)])
	ks=[kx]+[g[0]for g in gates]+[iA];ts=[t1]+[g[1]for g in gates];nb=N(ts);P=[]
	for j in A(nb):
		lo,hi=ks[j],ks[j+1];t=ts[j];w=[M[a]if lo<=a<hi else O for a in A(G)];pj=[[k]]
		for c in A(1,kA+1):pj.append([a/c for a in Q(pj[-1],w,H(0,B.floor((t+1e-09-c*b)/E-c)+1))])
		P.append(pj)
	def acc(d,ky,g):
		a=d.setdefault(ky,[])
		if N(a)<N(g):a.extend([O]*(N(g)-N(a)))
		for ix,vl in U(g):a[ix]+=vl
	Z={};Pl=P[-1];tl=ts[-1]
	for Fa in A(kA+2):
		lm=B.floor((tl+1e-09-Fa*b)/E-Fa)
		if lm<0:continue
		for I,vc in((0,Pl[Fa][:lm+1]if Fa<=kA else[]),(1,Q(Pl[Fa-1],i,lm+1)if Fa>=1 and Pl[Fa-1]else[])):
			if vc and any(vc):acc(Z,(Fa,I),vc)
	for j in A(nb-2,-1,-1):
		Pj=P[j];tj=ts[j];Zn={}
		for Y in A(kA+1):
			if not Pj[Y]:continue
			for(K,I),vc in Z.items():
				J=Y+K;lm=B.floor((tj+1e-09-J*b)/E-J)
				if J<=kA+I and lm>=0 and(La:=Q(Pj[Y],vc,lm+1))and any(La):acc(Zn,(J,I),La)
		Z=Zn
	f={}
	for(J,I),vc in Z.items():
		if any(vc):
			for g in A(kA-J+I+1):acc(f,g+J,Q(V[g],vc))
	return f,E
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
	C={};B=D;G=[];E=0;F=[]
	for H in txt.splitlines():
		A=H.split('//',1)[0].strip()if not H.strip().startswith('//@')else H.strip()
		if not A:continue
		if A.startswith('.macro '):P=A.split(None,2);B=P[1];C[B]=([X.strip()for X in P[2].split(',')]if N(P)>2 else[],[]);continue
		if A=='.endm':B=D;continue
		if B is not D:C[B][1].append(A);continue
		if A.startswith('.rept '):E=R(A.split()[1]);F=[];continue
		if A=='.endr':G.extend(F*E);E=0;continue
		(F if E else G).append(A)
	def Q(ls):
		O=[]
		for A in ls:
			K=A.split(None,1)
			if K[0]in C:
				P,S=C[K[0]];T=[X.strip()for X in K[1].split(',')]if N(K)>1 else[];U=[]
				for V in S:
					for(W,X)in zip(P,T):V=V.replace('\\'+W,X)
					U.append(V)
				O.extend(Q(U))
			else:O.append(A)
		return O
	return Q(G)
def AL(pt):
	C,B={},D
	for A in AP(Path(pt).read_text('ascii')):
		if A.startswith('//@seg '):B=A.split()[1];C.setdefault(B,[]);continue
		if A.startswith('//@end'):B=D;continue
		if B is D or A.startswith('.')and not A.startswith('.L'):continue
		C[B].append(A)
	return C
def A1(ins,rg,mm):
	c='subs';d='wzr';W='],';e='adcs';f='xzr';Y=' ';G=mm;Z=[];M={}
	for A in ins:
		if A.endswith(':'):M[A[:-1]]=N(Z)
		else:Z.append(A)
	g=[[A for A in A.replace('[',Y).replace(']',Y).replace(',',Y).split()if A]for A in Z];X=[0]*32
	for(i,j)in rg.items():X[i]=j&I
	h=lambda t:31 if t=='sp'else R(t[1:]);B=lambda t:0 if t in(f,d)else R(t[1:],0)&I if t[0]=='#'else X[h(t)]&(0xffffffff if t[0]=='w'else I)
	def E(t,v):
		if t not in(f,d):X[h(t)]=v&(0xffffffff if t[0]=='w'else I)
	L=P=S=T=0;J=a=0;k=N(g)
	while J<k:
		A=g[J];V=Z[J];J+=1;a+=1;C=A[0]
		if a>500000:raise RuntimeError('loop')
		if C=='ret':break
		elif C=='mov':E(A[1],B(A[2]))
		elif C=='mvn':E(A[1],~B(A[2]))
		elif C=='adr':E(A[1],4*M[A[2]])
		elif C=='br':F=B(A[1]);assert F%4==0;J=F//4
		elif C=='ldr':
			F=B(A[2])
			if W in V:E(A[1],G.get(F,0));E(A[2],F+B(A[3]))
			elif N(A)==6 and A[4]=='lsl':E(A[1],G.get(F+(B(A[3])<<B(A[5])),0))
			else:E(A[1],G.get(F+(B(A[3])if N(A)==4 else 0),0))
		elif C=='ldp':
			F=B(A[3])
			if N(A)==5 and W in V:E(A[1],G.get(F,0));E(A[2],G.get(F+8,0));E(A[3],F+B(A[4]))
			else:F+=B(A[4])if N(A)==5 else 0;E(A[1],G.get(F,0));E(A[2],G.get(F+8,0))
		elif C=='stp':
			F=B(A[3]);Q=B(A[4])if N(A)==5 else 0
			if'!'in V:F+=Q;G[F]=B(A[1]);G[F+8]=B(A[2]);E(A[3],F)
			elif W in V:G[F]=B(A[1]);G[F+8]=B(A[2]);E(A[3],F+Q)
			else:G[F+Q]=B(A[1]);G[F+Q+8]=B(A[2])
		elif C=='str':
			F=B(A[2]);Q=B(A[3])if N(A)==4 else 0
			if W in V:G[F]=B(A[1]);E(A[2],F+Q)
			elif N(A)==6 and A[4]=='lsl':G[F+(B(A[3])<<B(A[5]))]=B(A[1])
			else:G[F+Q]=B(A[1])
		elif C=='strb':
			F=B(A[2]);G[F]=B(A[1])&255
			if W in V:E(A[2],F+B(A[3]))
		elif C in('ld64b','st64b'):
			F=B(A[2]);t_=h(A[1]);r_=h(A[2]);assert F&63==0 and t_%2==0 and 0<=t_<=22 and r_ not in range(t_,t_+8)and 18 not in range(t_,t_+8)
			for q_ in range(8):
				if C=='ld64b':X[t_+q_]=G.get(F+8*q_,0)&I
				else:G[F+8*q_]=X[t_+q_]&I
		elif C=='add':
			O=B(A[3])
			if N(A)==6:O=O<<B(A[5])&I if A[4]=='lsl'else O>>B(A[5])
			E(A[1],B(A[2])+O)
		elif C=='sub':
			O=B(A[3])
			if N(A)==6:O=O<<B(A[5])&I if A[4]=='lsl'else O>>B(A[5])
			E(A[1],B(A[2])-O)
		elif C in('adds',e):K,O=B(A[2]),B(A[3]);H=K+O+(C==e and L);E(A[1],H);L=H>=1<<64;P=H&I==0;S=H>>63&1;T=((K^H)&(O^H))>>63&1
		elif C=='adc':E(A[1],B(A[2])+B(A[3])+L)
		elif C in(c,'sbcs'):K,O=B(A[2]),B(A[3]);H=K-O-(0 if C==c else 1-L);E(A[1],H);L=H>=0;P=H&I==0;S=H>>63&1;T=((K^O)&(K^H))>>63&1
		elif C=='sbc':E(A[1],B(A[2])-B(A[3])-(1-L))
		elif C=='cmp':K,O=B(A[1]),B(A[2]);H=K-O;L=K>=O;P=H&I==0;S=H>>63&1;T=((K^O)&(K^H))>>63&1
		elif C=='csel':b=A[4];l=L if b in('hs','cs')else not L if b in('lo','cc')else P if b=='eq'else not P if b=='ne'else L and not P if b=='hi'else S==T if b=='ge'else S!=T;E(A[1],B(A[2])if l else B(A[3]))
		elif C=='cinc':b=A[3];l=L if b in('hs','cs')else not L if b in('lo','cc')else P if b=='eq'else not P;E(A[1],B(A[2])+(1 if l else 0))
		elif C=='mul':E(A[1],B(A[2])*B(A[3]))
		elif C=='umulh':E(A[1],B(A[2])*B(A[3])>>64)
		elif C=='smulh':K=B(A[2]);O=B(A[3]);E(A[1],(K-(1<<64)if K>=1<<63 else K)*(O-(1<<64)if O>=1<<63 else O)>>64)
		elif C=='udiv':O=B(A[3]);E(A[1],0 if O==0 else B(A[2])//O)
		elif C=='msub':E(A[1],B(A[4])-B(A[2])*B(A[3]))
		elif C=='madd':E(A[1],B(A[2])*B(A[3])+B(A[4]))
		elif C=='lsl':E(A[1],B(A[2])<<(B(A[3])&63))
		elif C=='lsr':E(A[1],B(A[2])>>(B(A[3])&63))
		elif C=='asr':K=B(A[2]);K=K-(1<<64)if K>=1<<63 else K;E(A[1],K>>(B(A[3])&63))
		elif C=='and':E(A[1],B(A[2])&B(A[3]))
		elif C=='orr':
			O=B(A[3])
			if N(A)==6:O=O<<B(A[5])&I if A[4]=='lsl'else O>>B(A[5])
			E(A[1],B(A[2])|O)
		elif C=='eor':E(A[1],B(A[2])^B(A[3]))
		elif C=='clz':K=B(A[2]);E(A[1],64 if K==0 else 64-K.bit_length())
		elif C=='b':J=M[A[1]]
		elif C=='cbz':
			if B(A[1])==0:J=M[A[2]]
		elif C=='cbnz':
			if B(A[1])!=0:J=M[A[2]]
		elif C=='tbz':
			if(B(A[1])>>B(A[2])&1)==0:J=M[A[3]]
		elif C=='tbnz':
			if B(A[1])>>B(A[2])&1:J=M[A[3]]
		elif C in('b.lo','b.cc'):
			if not L:J=M[A[1]]
		elif C in('b.hs','b.cs'):
			if L:J=M[A[1]]
		elif C=='b.hi':
			if L and not P:J=M[A[1]]
		elif C=='b.ls':
			if not L or P:J=M[A[1]]
		elif C=='b.ge':
			if S==T:J=M[A[1]]
		elif C=='b.lt':
			if S!=T:J=M[A[1]]
		elif C=='b.gt':
			if not P and S==T:J=M[A[1]]
		elif C=='b.le':
			if P or S!=T:J=M[A[1]]
		elif C=='b.ne':
			if not P:J=M[A[1]]
		elif C=='b.eq':
			if P:J=M[A[1]]
		else:raise ValueError(C)
	return X,G,a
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
	g='ntt3_crt_garner_u56';h='ntt3_crt_garner_u';i='ntt_pwise_mont_u';j='r4_harvey1p_x8';k='r4_harvey4p_x8';import model_bn254_v6 as N;Y=AL(kp);P,Q,R=A8;S,C,D=A9;F=lambda w,p:(w<<64)//p;T=W(N._isp(A)and(A-1)%(1<<55)==0 and 4*A<1<<64 for A in A8)and P*Q*R>1<<183;X=W(N._isp(A)and(A-1)%(1<<56)==0 and 2*A<1<<64 for A in A9)and 4*C<1<<64 and 4*D<1<<64 and S*C*D>1<<184;a,b,K,Z,c=[E(not A.endswith(':')for A in Y[A])for A in(k,j,i,h,g)];M=9.*a/64.;d=(2.*M+9.*b/64.)/3.;e=3.*K/4.+Z+6.;f=3.*K/4.+c+6.;O=random.Random(seed)
	def l(prs,is56):
		T=prs;P=is56;l=m=n=0;V,Q,R=T
		for(W,B)in U(T):
			o=AM(B);c=J(o,(B-1)//4,B);N=J(o,(B-1)//16,B);X=N*N%B;Z=X*N%B;d=P and W==0;D=B if d else 4*B
			for p in(0,1,2):
				q=[[D-1]*8 for A in A(4)]if p==0 else[[0,D-1,B-1,B//2,1,D-2,B-2,D//2]if P else[0,4*B-1,2*B,2*B-1,B,3*B-1,1,4*B-2]for A in A(4)]if p==1 else[[O.randrange(D)for A in A(8)]for B in A(4)];C={4096*(B+1)+8*C:q[B][C]for B in A(4)for C in A(8)};e,C,AA=A1(Y[j if d else k],{0:4096,1:8192,2:12288,3:16384,24:4160,9:N,10:F(N,B),11:X,12:F(X,B),13:Z,14:F(Z,B),19:B,20:2*B,22:c,23:F(c,B)},C);assert AA==(b if d else a)
				for G in A(8):
					r,s,t,u=[q[A][G]for A in A(4)];v=[C[4096*(A+1)+8*G]for A in A(4)];w=(r+t*X)%B;x=(r-t*X)%B;y=(s*N+u*Z)%B;z=(s*N-u*Z)*c%B
					if any(A>=D for A in v)or[A%B for A in v]!=[(w+y)%B,(x+z)%B,(w-y)%B,(x-z)%B]:l+=1
			AB=-J(B,-1,1<<64)&I;AC=J(1<<64,-1,B);A0=([D-1,0,B-1,1]if P else[4*B-1,0,2*B,3*B-1])+[O.randrange(D)for A in A(4)];A2=([D-1,B-1,D-2,1]if P else[4*B-1,B,4*B-2,1])+[O.randrange(D)for A in A(4)];C={4096+8*A:A0[A]for A in A(8)};C.update({8192+8*A:A2[A]for A in A(8)});e,C,e=A1(Y[i],{0:4096,1:8192,2:12288,19:B,20:2*B,21:AB,24:4160},C)
			for G in A(8):
				if C[12288+8*G]>=B or C[12288+8*G]!=A0[G]*A2[G]*AC%B:m+=1
		A3,A4,A5=J(V,-1,Q),J(V,-1,R),J(Q,-1,R);A6=V*Q
		for K in(16,32):
			S=[J(1<<64,1,A)*J(K,-1,A)%A for A in T];AD=[J(1<<64,-1,A)for A in T]
			for f in A(4):
				M=K//2;A7=[I]*M if f==0 else[0]*M if f==1 else[O.getrandbits(64)for A in A(M)];A8=[I]*M if f<2 else[O.getrandbits(64)for A in A(M)];C={}
				for(W,B)in U(T):
					AE=[E(A7[A]*A8[C-A]for A in A(H(0,C-M+1),L(C+1,M)))%B for C in A(K)]
					for G in A(K):C[4096*(W+1)+8*G]=AE[G]*K*AD[W]%B+(0 if P and W==0 else O.randrange(3)*B)
				C.update({20480:S[0],20488:F(S[0],V),20496:S[1],20504:F(S[1],Q),20512:S[2],20520:F(S[2],R),20528:A6&I,20536:A6>>64});A9,C,e=A1(Y[g if P else h],{0:4096,1:8192,2:12288,3:16384,12:0,13:0,14:20480,17:4096+8*K,19:V,20:Q,21:R,22:A3,23:F(A3,Q),25:A4,26:F(A4,R),27:A5,28:F(A5,R)},C)
				if E(C[16384+8*A]<<64*A for A in A(K))+(A9[12]<<64*K)+(A9[13]<<64*(K+1))!=E(A7[A]<<64*A for A in A(M))*E(A8[A]<<64*A for A in A(M)):n+=1
		return l,m,n
	m,n,o=l(A8,0);p,q,r=l(A9,1);w=(153*3*(1<<51)+1,158*3*(1<<51)+1,187*3*(1<<51)+1);x=(112*5*(1<<51)+1,115*5*(1<<51)+1,118*5*(1<<51)+1);y=(38*3*(1<<54)+1,46*3*(1<<54)+1,59*3*(1<<54)+1);z=W(N._isp(B)and(B-1)%(3<<51)==0 and 62*B<10<<63 for B in w)and w[0]*w[1]*w[2]>(3<<50)*I*I and W(N._isp(B)and(B-1)%(5<<51)==0 and 62*B<10<<63 for B in x)and x[0]*x[1]*x[2]>(5<<50)*I*I and W(N._isp(B)and(B-1)%(3<<54)==0 and 4*B<1<<64 for B in y)and y[0]*y[1]*y[2]>(3<<53)*I*I;kv=AL(kp.replace('kernels_pt.s','kernels_v32.s'));s,t=kv['r3_shoup_bfly'],kv['r5_shoup_bfly'];A4=A5=A6=A7=se=0
	for p_ in y+w:
		g_=AM(p_);w_=J(g_,(p_-1)//3,p_);w2=w_*w_%p_;c1,c2=(w_+w2)*J(2,-1,p_)%p_,(w_-w2)*J(2,-1,p_)%p_;wa=[J(g_,(p_-1)//24*B,p_)for B in A(8)]
		for cs in(0,1):
			aa=[[4*p_-1]*8 if cs==0 else[O.randrange(4*p_)for _ in A(8)]for _ in A(3)];mm={4096*(j_+1)+8*k_:aa[j_][k_]for j_ in A(3)for k_ in A(8)}
			for k_,wk in U(wa):wk2=wk*wk%p_;mm.update({16384+32*k_:wk,16392+32*k_:F(wk,p_),16400+32*k_:wk2,16408+32*k_:F(wk2,p_)})
			_,mm,ir=A1(s,{0:4096,1:8192,2:12288,3:16384,19:p_,20:2*p_,21:c1,22:F(c1,p_),23:c2,24:4160,25:F(c2,p_)},mm);A5=H(A5,ir)
			for k_,wk in U(wa):ys=[mm[4096*(j_+1)+8*k_]for j_ in A(3)];x0,x1,x2=aa[0][k_]%p_,aa[1][k_]*wk%p_,aa[2][k_]*wk*wk%p_;A4+=any(not 0<=B<4*p_ for B in ys)or[B%p_ for B in ys]!=[(x0+x1+x2)%p_,(x0+x1*w_+x2*w2)%p_,(x0+x1*w2+x2*w_)%p_]
	for p_ in x:
		g_=AM(p_);w_=J(g_,(p_-1)//5,p_);w2,w3,w4=w_*w_%p_,J(w_,3,p_),J(w_,4,p_);h_=(p_+1)//2;q_=h_*h_%p_;s1,s2=(w_-w4)*h_%p_,(w2-w3)*h_%p_;c5=[-q_%p_,(w_+w4-w2-w3)*q_%p_,s2,(s1-s2)%p_,(-s1-s2)%p_];wa=[J(g_,(p_-1)//40*B,p_)for B in A(8)]
		for cs in(0,1):
			aa=[[4*p_-1]*8 if cs==0 else[O.randrange(4*p_)for _ in A(8)]for _ in A(5)];mm={4096*(j_+1)+8*k_:aa[j_][k_]for j_ in A(5)for k_ in A(8)}|{32768+16*j_+8*t_:F(cv,p_)if t_ else cv for j_,cv in U(c5)for t_ in(0,1)}
			for k_,wk in U(wa):
				pw=1
				for j_ in A(4):pw=pw*wk%p_;mm[24576+64*k_+16*j_],mm[24584+64*k_+16*j_]=pw,F(pw,p_)
			_,mm,ir=A1(t,{0:4096,1:8192,2:12288,3:16384,4:20480,5:24576,19:p_,20:2*p_,21:32768,24:4160},mm);A7=H(A7,ir)
			for k_,wk in U(wa):ys=[mm[4096*(j_+1)+8*k_]for j_ in A(5)];xs=[aa[j_][k_]*J(wk,j_,p_)%p_ for j_ in A(5)];A6+=any(not 0<=B<4*p_ for B in ys)or[B%p_ for B in ys]!=[E(xs[j_]*J(w_,m_*j_,p_)for j_ in A(5))%p_ for m_ in A(5)]
	s6=lambda v:(v&I)-(1<<64)if v&I>=1<<63 else v&I;ps=lambda vl,pr:((vl%pr-pr*(vl%pr>pr//2))&I,((vl%pr-pr*(vl%pr>pr//2))*(1<<64)+pr//2)//pr&I);d4=lambda fv,Iw,pr:[(fv[0]+fv[2]+fv[1]+fv[3])%pr,(fv[0]-fv[2]+Iw*(fv[1]-fv[3]))%pr,(fv[0]+fv[2]-fv[1]-fv[3])%pr,(fv[0]-fv[2]-Iw*(fv[1]-fv[3]))%pr]
	for p_ in N.NTT3_PRIMES+N.NTT2_52_PRIMES+w+x:
		g_=AM(p_);Iw=J(g_,(p_-1)//4,p_);Im,Ip=ps(Iw,p_);ri=((1<<64)+p_//2)//p_;nr=(-ri)&I;B5=int(5.8*p_);ws=[O.randrange(p_)for _ in A(3)];iv=[[B5 if b_>>q_&1 else-B5 for b_ in A(16)]for q_ in A(4)];mm={4096*q_+8*b_:iv[q_][b_]&I for q_ in A(4)for b_ in A(16)}|{20480+8*k_:v_&I for k_,v_ in U((*ps(-ws[1],p_),ri,*ps(ws[0],p_),*ps(-ws[2],p_),Im,Ip))}
		for nm,ei,bd,rg in(('r4_4clamp_hoist_tw_x16',398,36*p_//10,{20:0,21:4096,22:8192,23:12288,24:128,19:p_,30:ri,25:24576,26:24640,17:24704,27:20480}),('r4_noclamp_hoist_tw_x16',366,59*p_//10,{20:0,21:4096,22:8192,23:12288,24:128,19:p_,25:24576,26:24640,17:24704,27:20480})):
			_,_,ir_=A1(kv[nm],rg,mm);se+=ir_!=ei
			for b_ in A(16):ov=[s6(mm[4096*q_+8*b_])for q_ in A(4)];se+=H(abs(v_)for v_ in ov)>=bd or[v_%p_ for v_ in ov]!=d4([iv[0][b_]%p_]+[iv[q_+1][b_]*ws[q_]%p_ for q_ in A(3)],Iw,p_)
			iv=[[s6(mm[4096*q_+8*b_])for b_ in A(16)]for q_ in A(4)]
		s0=[O.randrange(-B5,B5)for _ in A(16)];mm={8*b_:s0[b_]&I for b_ in A(16)};_,_,ir_=A1(kv['r4_s0_signed_x4'],{0:0,1:128,19:p_,20:ri,21:nr,22:Im,23:Ip},mm);se+=(ir_!=84)+E(H(abs(v_)for v_ in ov)>=36*p_//10 or[v_%p_ for v_ in ov]!=d4(s0[4*b_:4*b_+4],Iw,p_)for b_ in A(4)for ov in([s6(mm[8*(4*b_+q_)])for q_ in A(4)],))
		for nm,ei,bd,rg,src in(('r2_s0_fwd_ls64',13,2*p_,{0:0,1:64},[O.randrange(p_)for _ in A(8)]),('r2_s0_inv_ls64',29,3*p_,{0:0,1:64,19:p_,28:ri,29:nr},[O.randrange(-B5,B5)for _ in A(8)])):
			mm={8*b_:src[b_]&I for b_ in A(8)};_,_,ir_=A1(kv[nm],rg,mm);se+=(ir_!=ei)+E((s6(mm[16*b_])-(src[2*b_]+src[2*b_+1]))%p_!=0 or(s6(mm[16*b_+8])-(src[2*b_]-src[2*b_+1]))%p_!=0 or H(abs(s6(mm[16*b_])),abs(s6(mm[16*b_+8])))>=bd for b_ in A(4))
		if(p_-1)%3==0:
			w3=J(g_,(p_-1)//3,p_);c1m,c1p=ps(p_-(p_+1)//2,p_);c2m,c2p=ps((w3-w3*w3%p_)*((p_+1)//2),p_);i3=[[O.randrange(-B5,B5)for _ in A(4)]for _ in A(3)];t3=[[O.randrange(p_)for _ in A(2)]for _ in A(4)];mm={4096*q_+8*b_:i3[q_][b_]&I for b_ in A(4)for q_ in A(3)}|{16384+32*b_+16*q_+8*u_:ps(t3[b_][q_],p_)[u_]for b_ in A(4)for q_ in A(2)for u_ in(0,1)};_,_,ir_=A1(kv['r3_shoup_signed'],{0:0,1:4096,2:8192,3:16384,24:32,19:p_,20:ri,21:c1m,22:c1p,23:c2m,25:c2p},mm);se+=(ir_!=120)+E(H(abs(v_)for v_ in ov)>=4*p_ or[v_%p_ for v_ in ov]!=[(fv[0]+fv[1]+fv[2])%p_,(fv[0]+w3*fv[1]+w3*w3*fv[2])%p_,(fv[0]+w3*w3*fv[1]+w3*fv[2])%p_]for b_ in A(4)for ov,fv in(([s6(mm[4096*q_+8*b_])for q_ in A(3)],[i3[0][b_]%p_,i3[1][b_]*t3[b_][0]%p_,i3[2][b_]*t3[b_][1]%p_]),))
		if(p_-1)%5==0:
			w5=J(g_,(p_-1)//5,p_);w2_,w3_,w4_=w5*w5%p_,J(w5,3,p_),J(w5,4,p_);h_=(p_+1)//2;q_=h_*h_%p_;s1,s2=(w5-w4_)*h_%p_,(w2_-w3_)*h_%p_;c5=[-q_,(w5+w4_-w2_-w3_)*q_,s2,s1-s2,-s1-s2];i5=[[O.randrange(-B5,B5)for _ in A(4)]for _ in A(5)];t5=[[O.randrange(p_)for _ in A(4)]for _ in A(4)];mm={4096*q_+8*b_:i5[q_][b_]&I for b_ in A(4)for q_ in A(5)}|{24576+64*b_+16*q_+8*u_:ps(t5[b_][q_],p_)[u_]for b_ in A(4)for q_ in A(4)for u_ in(0,1)}|{32768+16*q_+8*u_:ps(cv,p_)[u_]for q_,cv in U(c5)for u_ in(0,1)};_,_,ir_=A1(kv['r5_shoup_signed'],{0:0,1:4096,2:8192,3:12288,4:16384,5:24576,24:32,19:p_,20:ri,21:32768},mm);se+=(ir_!=268)+E(H(abs(v_)for v_ in ov)>=58*p_//10 or[v_%p_ for v_ in ov]!=[E(fv[q_]*J(w5,m_*q_,p_)for q_ in A(5))%p_ for m_ in A(5)]for b_ in A(4)for ov,fv in(([s6(mm[4096*q_+8*b_])for q_ in A(5)],[i5[0][b_]%p_]+[i5[q_+1][b_]*t5[b_][q_]%p_ for q_ in A(4)]),))
	z=z and A4==0 and A5==288 and A6==0 and A7==744 and se==0 and l(y,0)==l(w,0)==l(x,0)==(0,0,0)
	return V(ok=T and X and z and m==n==o==p==q==r==0 and M<=39.7 and d<=44.2 and e<=15e1 and f<=15e1,primes_ok=T,primes56_ok=X,ntt3_r35_ok=z,signed_ntt_emu_errs=se,ntt3_r3_bfly_errs=A4,ntt3_r3_bfly_ir=A5,ntt3_r5_bfly_errs=A6,ntt3_r5_bfly_ir=A7,prod_log2=G(B.log2(P*Q*R),4),prod56_log2=G(B.log2(S*C*D),4),r4_harvey4p_x8_insns=a,r4_harvey1p_x8_insns=b,bf_rate=G(M,5),bf_cap=39.7,bf56_rate=G(d,5),bf56_cap=44.2,pwise_u_insns=K,crt3_u_insns=Z,crt3_u56_insns=c,lin_rate=G(e,2),lin56_rate=G(f,2),lin_cap=15e1,bf_errs=m,pw_errs=n,conv_errs=o,bf56_errs=p,pw56_errs=q,conv56_errs=r)
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)
def verify_v70_bound_and_mont4(kp):
	K=0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001;j=-J(K,-1,1<<64)&I;k=[K>>64*x&I for x in A(4)];X=AP(open(kp).read())
	def Y(nm):
		B_=X.index(f"{nm}:");C_=[]
		for D_ in X[B_+1:]:
			if D_.startswith('.')and not D_.startswith('.L'):continue
			if D_.endswith(':')and not D_.startswith('.L'):break
			C_.append(D_)
		return C_
	l=Y('_desc_bound_q2_line8');C=random.Random(20261204);N_=-1e9;P=0
	def Z(Av,Bv,Cv,tv,x0,L_):
		nonlocal P;_,E_,F_=A1(l,{0:Av,1:Bv,2:Cv-tv-1,3:x0,4:L_,5:4096},{});G_=[Av*(x0+x)**2+Bv*(x0+x)+Cv<=tv for x in A(L_)]
		for B_ in A((L_+7)//8):
			H_=E_.get(4096+B_,0);C_=L(8,L_-8*B_)
			for D_ in A(C_):P+=H_>>C_-1-D_&1!=G_[8*B_+D_]
		return F_
	for O in(*A(1,33),*A(36,241,8)):N_=H(N_,Z(C.randint(1,10000),C.randint(-500000,500000),C.randint(0,1000000),C.randint(0,5000000),C.randint(-200,200),O)+3-.21875*O)
	T=True
	for(a,b,c,d,U_,O)in((1,0,117,117,-11,23),(1,0,0,117,-11,23),(1,0,0,0,0,200),(1,-200,10000,0,0,200),(1,-201,10100,0,0,200),(1,-201,10101,0,0,200),(1<<42,-(1<<46),1<<61,(1<<62)-1,0,16),(1<<40,0,(1<<62)-100,(1<<62)-1,-5,12),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+7,0,235),(1<<45,-(1<<51),(1<<57)+7,(1<<57)+6,0,235)):
		N_=H(N_,Z(a,b,c,d,U_,O)+3-.21875*O)
		if any(not 0<=a*(U_+x)**2+b*(U_+x)+c<1<<63 for x in A(O))or not 0<=d<1<<63:T=False
	def _pm(p,q,lm):
		ip=R.from_bytes(b''.join(v.to_bytes(10,'little')for v in p),'little');iq=R.from_bytes(b''.join(v.to_bytes(10,'little')for v in q),'little');bs=(ip*iq).to_bytes(10*(2*lm+1),'little');return[R.from_bytes(bs[10*x:10*x+10],'little')for x in A(lm+1)]
	D_=117*117;Q=[1]+[0]*D_
	for e in A(1,118):Q[e*e]=2
	Q2=_pm(Q,Q,D_);Q4=_pm(Q2,Q2,D_);Q8=_pm(Q4,Q4,D_);Q11=_pm(Q8,_pm(Q2,Q,D_),D_);Q12=_pm(Q11,Q,D_);m=[0]*(D_+1);n=[0]*(D_+1);s1=s2=0
	for x in A(D_+1):s1+=Q11[x];s2+=Q12[x];m[x]=s1;n[x]=s2
	i=L((n[r*r]-1)/(m[r*r]+1)/r for r in A(2,118));pk=lambda v,n_,b=4096:{b+8*x:v>>64*x&I for x in A(n_)};up=lambda W_,n_,b=4096:E(W_.get(b+8*x,0)<<64*x for x in A(n_));o=Y('_seg_mont4_cios');V_=S=0;p=J(1<<256,-1,K)
	for _ in A(24):F_=C.randrange(K);M_=C.randrange(K);_,W_,r=A1(o,{0:4096,1:8192,2:12288,3:j,4:16384},pk(F_,4,4096)|pk(M_,4,8192)|{12288+8*x:k[x]for x in A(4)});V_+=up(W_,4,16384)!=F_*M_*p%K;S=H(S,r)
	bv=Y('_bareiss_vec_sub2x2');bve=bvm=0
	for _ in A(24):
		pv=C.randrange(-(1<<78),1<<78);ev=[C.randrange(-(1<<78),1<<78)for _ in A(12)];mv=[C.randrange(-(1<<120),1<<120)for _ in A(12)];W_={}
		for x in A(12):W_[4096+16*x]=mv[x]&I;W_[4096+16*x+8]=mv[x]>>64&I;W_[8192+16*x]=ev[x]&I;W_[8192+16*x+8]=ev[x]>>64&I
		_,Wk,rk=A1(bv,{0:4096,1:8192,2:pv&I,3:pv>>64&I},W_);bvm=H(bvm,rk);bve+=E((Wk[4096+16*x]|Wk[4096+16*x+8]<<64)!=((mv[x]-pv*ev[x])&((1<<128)-1))for x in A(12))
	bd=Y('_bareiss_div_knuth');bde=0;bd_ok=True
	def _td(Nv,Lv,Uu,Dd):
		nonlocal bde,bd_ok;ql=Uu-Dd+1;wc=(17*ql*Dd+68*ql+8*Uu+8*Dd+60)if Dd>=2 else(19*ql+8*Uu+68)
		_,W_,r=A1(bd,{0:4096,1:8192,2:16384,3:Uu,4:Dd,5:24576},pk(Nv,Uu,4096)|pk(Lv,Dd,8192));sh=64-(Lv>>64*(Dd-1)&I).bit_length();qw,rw=divmod(Nv,Lv);bde+=(up(W_,ql,16384)!=qw)+(up(W_,Dd,4096)>>sh!=rw);bd_ok&=r<=wc
	_B=1<<64;_vc=(_B**4)//2+_B+1;_uc=(_vc-_B)*(_B**3)
	for z_ in((_uc,_vc,7,4),(_uc>>17,_vc>>17,7,4),(((_B**2)//2)*_B+_B-1,(_B**2)//2+1,3,2),(((_B**3)//2+1)*_B**2,(_B**3)//2+_B+1,5,3),(_B**3-1,1,3,1),(_B**3-1,1<<63,3,1),(_B**3-1,_B-1,3,1)):_td(*z_)
	for(Uu,Dd)in((2,1),(3,1),(2,2),(3,2),(4,2),(8,6),(9,7),(45,40),(62,58)):
		for t_ in A(6):Lv=((1<<(64*Dd-1))|(1<<(64*(Dd-1)-1))|1)if t_==0 and Dd>=2 else C.randint(1<<(64*(Dd-1)),(1<<(64*Dd))-1);Nv=L((1<<(64*Uu))-1,(Lv<<(64*(Uu-Dd)))-1+(1<<(64*Uu-2)))if t_==0 and Dd>=2 else C.getrandbits(64*Uu);_td(Nv,Lv,Uu,Dd)
	bu1,bu2=Y('_bareiss_swap_u3d1'),Y('_bareiss_swap_u3d2');be1=bm1=be2=bm2=0
	for t_ in A(12):
		sh=0 if t_<8 else(63 if t_<16 else C.randint(0,63));Xo=(C.getrandbits(H(1,64-sh))|1)&I;Xv=Xo<<sh
		if Xv>=1<<64:Xo=(Xo>>1)|1;Xv=Xo<<sh
		bv_=C.randint(-(Xv//2),Xv//2);fv=C.randint(1,(1<<62)-1)|1
		while B.gcd(fv,Xv)!=1:fv+=2
		gv=(Xv*(bv_*bv_*J(Xv,-1,fv)%fv or fv)-bv_*bv_)//fv
		if 1<=gv<1<<64:
			lv=C.randrange(-(1<<191),1<<191);mb=C.randrange(-(1<<190),1<<190);mv=mb-((lv*bv_+mb*fv)%Xv*J(fv,-1,Xv))%Xv;w1,w2=(lv*bv_+mv*fv)//Xv,(lv*gv-mv*bv_)//Xv
			if-(1<<191)<=mv<1<<191 and-(1<<191)<=w1<1<<191 and-(1<<191)<=w2<1<<191:_,W_,r=A1(bu1,{0:4096,1:8192,2:bv_&I,3:fv,4:gv,5:Xo,6:J(Xo,-1,1<<64),7:sh},pk(lv,3,4096)|pk(mv,3,8192));bm1=H(bm1,r);be1+=(up(W_,3,4096)!=(w1&((1<<192)-1)))+(up(W_,3,8192)!=(w2&((1<<192)-1)))
	for t_ in A(16):
		sh=0 if t_<8 else(64 if t_<16 else(63 if t_<24 else(127 if t_<32 else C.randint(0,126))));Xo=C.getrandbits(H(1,128-sh))|1;Xv=Xo<<sh
		if Xv>=1<<128 or Xv<2:continue
		bv_=C.randint(-(Xv//2),Xv//2);fv=C.randint(1,(1<<127)-1)|1
		while B.gcd(fv,Xv)!=1:fv+=2
		gv=(Xv*(bv_*bv_*J(Xv,-1,fv)%fv or fv)-bv_*bv_)//fv
		if 1<=gv<1<<128:
			lv=C.randrange(-(1<<191),1<<191);mb=C.randrange(-(1<<190),1<<190);mv=mb-((lv*bv_+mb*fv)%Xv*J(fv,-1,Xv))%Xv;w1,w2=(lv*bv_+mv*fv)//Xv,(lv*gv-mv*bv_)//Xv
			if-(1<<191)<=mv<1<<191 and-(1<<191)<=w1<1<<191 and-(1<<191)<=w2<1<<191:_,W_,r=A1(bu2,{0:4096,1:8192,2:12288},pk(lv,3,4096)|pk(mv,3,8192)|{12288:bv_&I,12296:bv_>>64&I,12304:fv&I,12312:fv>>64&I,12320:gv&I,12328:gv>>64&I,12336:Xo&I,12344:Xo>>64&I,12352:J(Xo&I,-1,1<<64),12360:sh});bm2=H(bm2,r);be2+=(up(W_,3,4096)!=(w1&((1<<192)-1)))+(up(W_,3,8192)!=(w2&((1<<192)-1)))
	import pt_verify as _PV
	_ks=open(kp.replace('kernels_pt.s','kernels_v32.s')).read();_au=_PV.AU(_ks[_ks.index('.macro K_TOP'):_ks.index('.macro K_R4B')]+'\n'+_ks[_ks.index('K_TOP 4,832,64'):_ks.index('stp x6,x7,[sp,#336]')]+'\nb .Lpt_ok\n',ext=('.Lexact_4','.Lexact_3','.Ltop_5','.Lpt_ok'),sink=0,lazy=(),dl=());_SP,_LU,_BO=1<<20,2<<20,3<<20;_PV.MEM.reg=[];_PV.MEM.pg={};_PV.MEM.add(_SP,_SP+131072);_PV.MEM.add(_LU,_LU+65536);_PV.MEM.add(_BO,_BO+8192);s6=lambda v:v-(1<<64)if v>=1<<63 else v;fp43e=fp4m=fp3m=0;wr=_PV.MEM.wr;rd=_PV.MEM.rd
	for _ in A(8):
		_x=[C.randint(-40,40)for _ in A(12)];x4=_x[4];c3i=(x4<<32)+C.randint(-1000,1000);k4p,ek4,r4=100,C.randint(1,1<<30),1<<37;c3b,m43=C.randint(-200<<32,200<<32),C.randint(-4<<32,4<<32);gw4,kh,kl=1<<28,1<<35,-(1<<35);Ab,Bb,D4,B4=C.getrandbits(60),C.getrandbits(60),C.getrandbits(48),C.getrandbits(48);mc2,mc1,mc0=[[C.randint(-(1<<35),1<<35)for _ in A(8)]for _ in A(3)];wr(_SP,8,0);wr(_SP+8,8,_BO+4096)
		for ix in A(-2048,2048):wr(_BO+4096+ix,1,ix%3)
		for k_ in A(5,12):wr(_SP+64+8*(k_-4),8,_x[k_]&I)
		st4=C.randrange(729);wr(_SP+3848,2,st4)
		for m3 in A(3):wr(_SP+(6<<12)+(m3<<11)+2*st4,2,(st4+17*m3+5)%729)
		f4,f3=_SP+832,_SP+512
		for i_,v_ in U((k4p,ek4,r4,c3b,m43,gw4,kh,kl)):wr(f4+8*i_,8,v_&I)
		for of,v_ in((80,Ab),(88,Bb),(128,D4),(136,B4)):wr(f4+of,8,v_&I)
		for i_,v_ in U(mc2):wr(f4+192+8*i_,8,v_&I)
		k3p,ek3,m32,m31,m30=100,C.randint(1,1<<30),C.randint(-(1<<35),1<<35),C.randint(-(1<<35),1<<35),C.randint(-(1<<35),1<<35)
		for of,v_ in((0,k3p),(8,ek3),(32,m32),(56,m31),(64,m30)):wr(f3+of,8,v_&I)
		for i_,v_ in U(mc1):wr(f3+192+8*i_,8,v_&I);wr(f3+256+8*i_,8,mc0[i_]&I)
		d4p=H(0,abs(c3i-(x4<<32))-k4p)>>13;r4o=r4-(d4p*d4p*ek4>>64);lv=1<<34;wr(_LU+8*(r4o*gw4>>64),8,lv);_PV.R[:]=[0]*N(_PV.R);PN=(16,_LU),(17,0x1717171717171717),(26,0x2626262626262626),(27,0x2727272727272727),(28,0x2828282828282828),(29,0x2929292929292929)
		for k_,v_ in PN:_PV.R[k_]=v_
		_PV.R[0],_PV.R[2],_PV.R[30],_PV.R[32]=x4&I,c3i&I,f4,_SP;_au.clear();e4=_au.run('.Lent_4',stops=('.Lent_3','.Ltop_4'));fp4m=H(fp4m,E(_au.hits));c3n=(c3b-m43*x4)&I;c3s=s6(c3n);xl,xh=(c3s+kl-lv)>>32,(c3s+kh+lv)>>32;ec2,ec1,ec0=[(-E(m_[j_]*_x[4+j_]for j_ in A(8)))&I for m_ in(mc2,mc1,mc0)]
		fp43e+=(e4!='.Lent_3')+(s6(_PV.R[0])!=xl)+(s6(_PV.R[1])!=xh)+(_PV.R[2]!=c3n)+(_PV.R[30]!=f3)+(rd(f3+16,8)!=(r4o&I))+(rd(f3+24,8)!=ec2)+(rd(f3+40,8)!=ec1)+(rd(f3+48,8)!=ec0)+(rd(f3+80,8)!=((Ab+x4*D4)&I))+(rd(f3+88,8)!=((Bb+x4*B4)&I))+(rd(f3+96,8)!=(xh&I))+(rd(f3+104,8)!=c3n)+(rd(_SP+3846,2)!=((st4+17*(xl%3)+5)%729))+E(_PV.R[k_]!=v_ for k_,v_ in PN)
		_au.clear();e3=_au.run('.Lent_3',stops=('.Lpt_ok','.Ltop_3'));fp3m=H(fp3m,E(_au.hits)-1);d3p=H(0,abs(c3s-(xl<<32))-k3p)>>13;r3o=r4o-(d3p*d3p*ek3>>64)
		fp43e+=(e3!='.Lpt_ok')+(_PV.R[6]!=(r3o&I))+(_PV.R[2]!=((s6(ec2)-m32*xl)&I))+(_PV.R[7]!=((s6(ec1)-m31*xl)&I))+(_PV.R[4]!=((s6(ec0)-m30*xl)&I))+E(_PV.R[k_]!=v_ for k_,v_ in PN)
	ft=_ks[_ks.index('.macro K_TOP'):_ks.index('.macro K_R4B')]+'\n'+_ks[_ks.index('K_TOP 11,'):_ks.index('stp x6,x7,[sp,#336]')];re_=__import__('re');ps=not re_.search(r'\b[xw](17|18|26|27|28|29)\b',ft)and not re_.search(r'^\s*(?:ldr|ldp|ld64b|mov|add|sub|mul|madd|msub|mneg)\s+[xw]16\b',ft,re_.M);_pk=lambda v,n,b:{b+8*i:(v>>64*i)&I for i in A(n)};_up=lambda W,n,b:E(W.get(b+8*i,0)<<64*i for i in A(n));em8=Y('_exact_mac8x1');em16=Y('_exact_mul16x1');esq=Y('_exact_sq8');ed1=Y('_exact_div1w');exe=em8m=em16m=esqm=ed8m=ed16m=0
	for t in A(8):
		ac=C.randrange(-(1<<514),1<<514);vv=C.randrange(-(1<<511),1<<511);fv_=C.randrange(-(1<<22),1<<22);W=_pk(ac,9,4096)|_pk(vv,8,8192);_,W,r=A1(em8,{0:4096,1:8192,2:fv_&I},W);em8m=H(em8m,r);exe+=_up(W,9,4096)!=((ac+vv*fv_)&((1<<576)-1))
		pv_=(1<<1024)-1 if t==0 else C.getrandbits(1024);Jv=(1<<38)if t==0 else C.randint(0,1<<38);W=_pk(pv_,16,4096);_,W,r=A1(em16,{0:4096,1:Jv,2:8192},W);em16m=H(em16m,r);exe+=_up(W,17,8192)!=pv_*Jv
		cv_=(1<<512)-1 if t==0 else 0 if t==1 else C.getrandbits(512);W=_pk(cv_,8,4096);_,W,r=A1(esq,{0:4096,1:8192},W);esqm=H(esqm,r);exe+=_up(W,16,8192)!=cv_*cv_
		for nn in(8,16):
			dv_=((1<<(64*nn-1))|((1<<(64*(nn-1)))-1))if t==0 else((1<<(64*(nn-1)))+1)if t==1 else C.randint(1<<(64*(nn-1)),(1<<(64*nn))-1);uv_=(((1<<38)-1)*dv_+dv_-1)if t==0 else C.randint(0,1<<38)*dv_+C.randrange(dv_);sh_=64-((dv_>>64*(nn-1))&I).bit_length();d1_=((dv_<<sh_)>>64*(nn-1))&I;iv_=((1<<128)-1)//d1_-(1<<64);W=_pk(uv_,nn+1,4096)|_pk(dv_,nn,8192);rg,W,r=A1(ed1,{0:4096,1:8192,2:nn,3:sh_,19:d1_,20:iv_},W);qw,rw=divmod(uv_,dv_);exe+=(rg[0]!=qw)+(_up(W,nn,4096)!=rw)
			if nn==8:ed8m=H(ed8m,r)
			else:ed16m=H(ed16m,r)
	exok=exe==0 and 0<em8m<=52 and 0<em16m<=65 and 0<esqm<=164 and 0<ed8m<=180 and 0<ed16m<=332
	bok=bve==0 and 0<bvm<=86 and bde==0 and bd_ok and be1==0 and 0<bm1<=116 and be2==0 and 0<bm2<=180 and fp43e==0 and fp4m<=75 and fp3m<=17 and ps and exok
	return{'ok':bool(P==0 and T and N_<=148. and i>=.7087 and V_==0 and S<=167 and bok),'desc_bound_q2_errs':P,'desc_bound_q2_range63_ok':T,'desc_bound_prod_max_q':238,'desc_bound_max_ov':G(N_,3),'theta_min_ratio':G(i,5),'mont4_errs':V_,'mont4_max_ir':S,'bareiss_kernels_ok':bok,'bareiss_vec_sub2x2_ir':bvm,'bareiss_div_knuth_ok':bool(bde==0 and bd_ok),'bareiss_swap_u3d1_ir':bm1,'bareiss_swap_u3d2_ir':bm2,'fp_body4_ir':fp4m,'fp_body3_pt_ir':fp3m,'fp_body43_errs':fp43e,'fp_pinned_regs_preserved_ok':ps,'exact_kernels_ok':exok,'exact_ir':[em8m,em16m,esqm,ed8m,ed16m]}
def verify_boot_gate_knapsack_sg(desc,desc_data,gates_fn):
	s=desc['boot_knap'];Ap=s['params'];e=[A4(a)for a in s['rows']];nB,iA,kA,_=desc_data['boot'];kx,t1=desc_data['ea'];p59=desc_data['plan59'];LB=F(L(a[0]for a in p59));Aj=(nB-LB)/96.;xe=LB+kx*Aj;nA=LB+iA*Aj;h=F(nB);AY=Ap==V(LB=LB,x_ea=xe,nA=nA,nB=h,kA=kA,tau=t1)and desc['lb']==LB;AZ=e==sorted((a[0],a[1])for a in p59 if a[2]=='g')and e[0][0]==LB and W(e[a][1]==e[a+1][0]for a in A(N(e)-1))and e[-1][1]>=h;mx=lambda vs,lm:H([b for((a,_),b)in zip(e,vs)if a<lm-1e-09]+[0.]);wc=lambda vs:kA*mx(vs,nA)+mx(vs,h);wg,pg,cg=s['w_vals'],s['phi_vals'],s['c_vals'];Ad=W(abs(desc[k_]-wc(v_)-desc.get(bk,0.))<=1e-12*H(1.,desc[k_])for k_,v_,bk in(('w_dag_one_wc',wg,'bbw'),('phi_dag_one_wc',pg,'bbp'),('c_det_one_wc',cg,'bbc')))
	def chk(rs,cf,vs,vl,xe_,na_,nb_,k_,t1_,fl,gs=()):
		fn=(lambda z:B.floor(2*z))if fl else F;ja=[rs[a]for a in cf['A']];jb=rs[cf['B']]if cf['B']is not D else D;ok=N(ja)<=k_ and W(a<na_ for a,_ in ja)and(jb is D or jb[1]>na_ and jb[0]<nb_)and E(0 if a<xe_ else fn(a)for a,_ in ja)+(fn(H(jb[0],na_))if jb else 0)<=fn(t1_)
		for bm,tm in gs:ok&=E(0 if a<bm else fn(a)for a,_ in ja)+(0 if not jb or H(jb[0],na_)<bm else fn(H(jb[0],na_)))<=fn(tm)
		return ok and E(Fr(vs[a])for a in cf['A'])+(Fr(vs[cf['B']])if jb else 0)==vl
	def brt(rs,vs,xe_,na_,nb_,k_,t1_,fl,gs=()):
		M=[Fr(a)for a in vs];dd=1
		for o in M:dd=dd*o.denominator//B.gcd(dd,o.denominator)
		Q=[R(a*dd)for a in M];fn=(lambda z:B.floor(2*z))if fl else F;wt=lambda a,lo:0 if a<lo else fn(a);bs=[xe_]+[a for a,_ in gs];cs=[fn(t1_)]+[fn(b)for _,b in gs];nb=N(bs);am={};bm={A4([0]*nb):0}
		for(lo,hi),q in zip(rs,Q):
			if lo<na_:kw=A4(wt(lo,b_)for b_ in bs);am[kw]=H(am.get(kw,0),q)
			if hi>na_ and lo<nb_:kw=A4(wt(H(lo,na_),b_)for b_ in bs);bm[kw]=H(bm.get(kw,0),q)
		aa=sorted(am.items());bb=j(bm.items());best=0;naa=N(aa)
		def rec(ix,rm,sm,yv):
			nonlocal best
			for bw,bq in bb:
				if yv+bq>best and W(sm[j_]+bw[j_]<=cs[j_]for j_ in A(nb)):best=yv+bq
			if rm:
				for i_ in A(ix,naa):
					aw,aq=aa[i_];ns=[sm[j_]+aw[j_]for j_ in A(nb)]
					if W(ns[j_]<=cs[j_]for j_ in A(nb)):rec(i_,rm-1,ns,yv+aq)
		rec(0,k_,[0]*nb,0);return Fr(best,dd)
	gs=gates_fn(LB,Aj);AJ=AK=AL=True;Ae={}
	for nm,vs,ac,wr,bbv in(('w',wg,desc['w_dag_one'],desc['w_dag_one_wc'],desc.get('bbw',0.)),('phi',pg,desc['phi_dag_one'],desc['phi_dag_one_wc'],desc.get('bbp',0.)),('c_det',cg,desc['c_det_one'],desc['c_det_one_wc'],desc.get('bbc',0.))):
		U_,cf=boot_gate_knapsack_sg(e,vs,LB,xe,nA,h,kA,t1,gs);u_f=F(U_);u_up=B.nextafter(u_f,B.inf)if Fr(u_f)<U_ else u_f;AJ&=abs(ac-((L(u_up,wr-bbv)if s['on']else wr-bbv)+bbv))<=1e-12*H(1.,abs(ac));AK&=chk(e,cf,vs,U_,xe,nA,h,kA,t1,True,gs);AL&=U_<=Fr(kA)*Fr(mx(vs,nA))+Fr(mx(vs,h));Ae[nm]=V(bound=F(U_),worst_row=wr,ratio=F(U_)/wr,A_rows=[e[a]for a in sorted(cf['A'])],B_row=e[cf['B']]if cf['B']is not D else D)
	AN=[a for a in A(N(e))if e[a][0]>=160];Ak=[e[a]for a in AN];ii=[(5*a,5*a+5)for a in A(7)];ww=[4.,2e1,7.,3e1,1e2,3.,4e1];Al=[(Ak,[wg[a]for a in AN],160.5,nA,h,4,660),(Ak,[pg[a]for a in AN],160.5,nA,h,4,580),(ii,[4.,1.,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(ii,[4.,1.,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(ii,ww,5.,2e1,3e1,3,41),(ii,ww,5.,2e1,3e1,3,33),(ii,[.25]*7,3.,18.,3e1,3,41)];AA=AB_=AO=True
	for Y,b_,T_,L_,V_,Z_,d_ in Al:U_,cf=boot_gate_knapsack_sg(Y,b_,Y[0][0],T_,L_,V_,Z_,d_);AA&=U_==brt(Y,b_,T_,L_,V_,Z_,d_,True)and U_>=brt(Y,b_,T_,L_,V_,Z_,d_,False);AB_&=chk(Y,cf,b_,U_,T_,L_,V_,Z_,d_,True);AO&=U_<boot_gate_knapsack_sg(Y,b_,Y[0][0],T_,L_,V_,Z_,Z_*L_+V_)[0]or b_[0]==.25
	for g_t in(((10.,33.),(15.,25.)),((12.,35.),(18.,22.)),((15.,20.),),((7.,38.),(10.,33.),(13.,28.),(16.,22.),(19.,18.))):U_,cf=boot_gate_knapsack_sg(ii,ww,0.,5.,2e1,3e1,3,41,g_t);AA&=U_==brt(ii,ww,5.,2e1,3e1,3,41,True,g_t)and U_>=brt(ii,ww,5.,2e1,3e1,3,41,False,g_t);AB_&=chk(ii,cf,ww,U_,5.,2e1,3e1,3,41,True,g_t)
	z=48;AP=[20261126]
	def pr(n):AP[0]=AP[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&I;return(AP[0]>>33)%n
	def AQ(bd,a,z_,q):al=[x for x in bd if a<=x<=z_];return al[pr(N(al))]if al and pr(2)else(B.ceil(a*q)+pr(B.floor(z_*q)-B.ceil(a*q)+1))/q
	A0=True;AR=AS=AT=0
	for ix in A(z):
		Am=[1+pr(4)for _ in A(5+pr(4))];AU=[0]
		for a in Am:AU.append(AU[-1]+a)
		xs=[a/2. for a in AU];Y=[(xs[a],xs[a+1])for a in A(N(Am))];An=xs[-1];V_=AQ(xs,An/2.+.5,An,2);L_=AQ(xs,.5,V_-.5,2);T_=AQ(xs,0.,L_,4);Z_=1+pr(3);d_=(1+pr(R(Z_*L_+V_)))/2.;b_=[(pr(9)if pr(5)else 0)/4. for _ in Y];U_,cf=boot_gate_knapsack_sg(Y,b_,0.,T_,L_,V_,Z_,d_);A0&=U_==brt(Y,b_,T_,L_,V_,Z_,d_,True)and U_>=brt(Y,b_,T_,L_,V_,Z_,d_,False)and chk(Y,cf,b_,U_,T_,L_,V_,Z_,d_,True);AR+=U_<boot_gate_knapsack_sg(Y,b_,0.,T_,L_,V_,Z_,Z_*L_+V_)[0];AS+=cf['B']is not D;AT+=any(a%1!=0 for a in(T_,L_,V_,d_))
		if ix<16 and L_-T_>=2.:gt=A4((T_+(j_+1)*(L_-T_)/5.,d_*(1.-.12*(j_+1)))for j_ in A(4));AC,Au=boot_gate_knapsack_sg(Y,b_,0.,T_,L_,V_,Z_,d_,gt);A0&=AC==brt(Y,b_,T_,L_,V_,Z_,d_,True,gt)and AC>=brt(Y,b_,T_,L_,V_,Z_,d_,False,gt)and chk(Y,Au,b_,AC,T_,L_,V_,Z_,d_,True,gt)and AC<=U_
	A0&=AR>=z//3 and AS>=z//4 and AT>=z//4;return V(ok=bool(AY and AZ and Ad and AJ and AK and AL and AA and AB_ and AO and A0),params_from_stored_data_ok=AY,rows_tile_ok=AZ,worst_row_rederived_ok=Ad,dp_reproduces_exported_ok=AJ,argmax_certificate_ok=AK,bound_le_worst_row_exact_ok=AL,equals_exhaustive_enumeration_ok=AA,reduced_argmax_certificates_ok=AB_,reduced_budgets_bind_ok=AO,random_instances_ok=A0,random_instances=z,random_budget_binding=AR,random_with_B_child=AS,random_fractional_edges=AT,reduced_instances=N(Al),knap_on=s['on'],gate_binds=desc['w_dag_one']<desc['w_dag_one_wc']and desc['phi_dag_one']<desc['phi_dag_one_wc'],bounds=Ae,tau=t1,kA=kA,x_ea=xe,nA=nA,nB=h,n_gates=1+N(gs))
_D6C={};_DB1C={}
def _d6_tabs(rm=117):
	if rm in _D6C:return _D6C[rm]
	m2=rm*rm;d1=[0]*(m2+1);d1[0]=1
	for x in A(1,rm+1):d1[x*x]=2
	def cv(a,b):
		o=[0]*(m2+1);na=[(i,v)for i,v in enumerate(a)if v];nb=[(i,v)for i,v in enumerate(b)if v]
		for i,va in na:
			lm=m2-i
			for j,vb in nb:
				if j>lm:break
				o[i+j]+=va*vb
		return o
	d2=cv(d1,d1);d3=cv(d2,d1);d4=cv(d3,d1);d5=cv(d4,d1);d6=cv(d5,d1);p6=[0]*(m2+1);p5=[0]*(m2+1);s6=s5=0
	for i in A(m2+1):s6+=d6[i];p6[i]=s6;s5+=d5[i];p5[i]=s5
	_D6C[rm]=(d6,p6,p5);return d6,p6,p5
def _sm8(n):return 49*(n//8)+11*(n%8)+7 if n>0 else 0
def _ad8(n):return 23*(n//8)+8*(n%8)+8 if n>0 else 0
def _dv8(u,d):ql=H(1,u-d+1);return ql*(_sm8(d)+_ad8(d)+68)+8*u+8*d+60
def _sw8(U,D):return L(44*U*D,4*D*(_sm8(U)+6)+2*E(_sm8(L(D,U-i))+8 for i in A(U))+8*(U+D)+60)
def _lv8(D):return L(15*D*D,D*(_sm8(D)+6)+2*(E(_sm8(D-1-i)+16 for i in A(H(0,D-1)))+8*D+20)+6*D+20)
def verify_bareiss_ls64(kvp=None):
	sg=AL(kvp or str(Path(__file__).resolve().parent/'kernels_v32.s'));rg=random.Random(20261206);er=0;mx={}
	for n in(1,2,7,8,9,11,16,24,58):
		ms=ma=mm=0;m_=(1<<64*n)-1;pk=lambda v,b:{b+8*i:v>>64*i&I for i in A(n)};up=lambda m,b:E((m[b+8*i]&I)<<64*i for i in A(n))
		for t in A(6):
			q_,d_,u_=(I,m_,0)if t==0 else(I,m_,m_)if t==1 else(0,m_,m_)if t==2 else(rg.getrandbits(64),rg.getrandbits(64*n),rg.getrandbits(64*n));ua,da=4096+8*(t%8),16384;mm0=pk(u_,ua)|pk(d_,da)
			r_,m0,ir=A1(sg['bareiss_submul8_ls64'],{25:ua,26:da,27:n,12:q_},V(mm0));ms=H(ms,ir);er+=(up(m0,ua)-(r_[0]<<64*n)!=u_-q_*d_)+(ir!=_sm8(n))
			r_,m0,ir=A1(sg['bareiss_add8_ls64'],{25:ua,26:da,27:n},V(mm0));ma=H(ma,ir);er+=(up(m0,ua)+(r_[0]<<64*n)!=u_+d_)+(ir!=_ad8(n))
			r_,m0,ir=A1(sg['bareiss_addmul8_ls64'],{25:ua,26:da,27:n,12:q_},V(mm0));mm=H(mm,ir);er+=(up(m0,ua)+(r_[0]<<64*n)!=u_+q_*d_)+(ir!=_sm8(n))
		mx[str(n)]=[ms,ma,mm]
	return V(ok=bool(er==0),errs=er,exact_ir_by_n=mx)
def desc_b1_6d6d_cost(R_,J_,U_R,sh,sc,zr,q2,cy,cl,cb,ch,daf,K=64):
	ky=(R_,J_,sh,sc,zr,q2,cl,cb,ch,K)
	if ky in _DB1C:return _DB1C[ky]
	d6,p6,p5=_d6_tabs();r2=R_*R_;bc=.21875+148./(.7087*R_)if q2 else cy;bs=2.*B.log(J_/8.)*sh+sc+zr+bc;cs=sorted({R(G(r2*(k+1)/K))for k in A(K)})
	if cs[-1]!=r2:cs.append(r2)
	pv=-1;tc=ls=0
	for hr in cs:tc+=E(d6[m]for m in A(r2-hr,r2-pv))*p6[hr];ls+=2*p5[hr];pv=hr
	ov=.5*tc/U_R;vs=p6[r2];nah=.5*vs+1.;rs=(bs,8,1.,0.,0)
	for p1 in A(12,40):
		if p1>=J_:break
		np=2.*2.**daf(p1);sp=2.*1.26*2.**(2*p1)/(2.*p1*B.log(2.));st=8.*vs*np+16.*sp
		if st>2.**90:continue
		nl=H(1,B.ceil(st/2.**58))
		if nl>1<<27:continue
		co=(2.*B.log(p1/8.)+.01)*(ov*ch*1.004)+2.*B.log(J_/p1)*sh+ov*(sc+zr)+bc+(np*(2.*cl*vs+28.*(ls+p5[r2])+(cb+16.)*nah+28.*p5[r2])+16.*(N(cs)+1)*sp+128.*nl*nah)/U_R
		if co<rs[0]:rs=(co,p1,ov,B.log2(st),nl)
	_DB1C[ky]=rs;return rs
def verify_desc_b1_6d6d(M,D_):
	U_={R(k):v for k,v in M.load_data()['descent']['cells'].items()};d6,p6,p5=_d6_tabs();io=True;ms=0.;mn=0;sm={}
	for r in A(2,118):
		r2=r*r;io&=(E(d6[m]*p6[r2-m]for m in A(r2+1))-1)//2==U_[r];c_,p1,ov,sl,nl=desc_b1_6d6d_cost(r,59.,U_[r],D_.SIEVE_HIT,D_.SCAN,D_.ZERO,D_.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,D_.DA);ms=H(ms,sl);mn=H(mn,nl)
		if r in(35,58,67,80,103,117):sm[str(r)]=V(cost=G(c_,3),p1=p1,ov=G(ov,4),stor_log2=G(sl,2),lnodes=nl)
	def e6(r2):
		o=[]
		def rc(i,rm,cu):
			if i==6:o.append((r2-rm,A4(cu)));return
			lm=B.isqrt(rm)
			for x in A(-lm,lm+1):rc(i+1,rm-x*x,cu+[x])
		rc(0,r2,[]);return o
	fp=lambda v:next((x>0 for x in v if x),False);lv=True;ch=0;z6=(0,)*6
	for R_,Ks in((2,(4,)),(3,(4,8))):
		r2=R_*R_;ps=e6(r2);ap=[(m,v)for m,v in ps if m>0 and fp(v)];bp=[v for m,v in ps if m>0 and fp(v)]
		for pr,cc in((257,(1,3,5,7,11,13,17,19,23,29,31,37)),(263,(0,0,0,0,0,0,2,5,7,11,13,17)),(509,(11,22,33,44,55,66,77,88,99,111,123,135))):
			ca,cb=cc[:6],cc[6:];bh=set();pb=sorted((mb,b,E(x*y for x,y in zip(cb,b))%pr)for mb,b in ps)
			for ma,a in ap:
				tg=(-E(x*y for x,y in zip(ca,a)))%pr
				for mb,b,sb in pb:
					if mb>r2-ma:break
					if sb==tg:bh.add((a,b))
			bh|={(z6,b)for b in bp if E(x*y for x,y in zip(cb,b))%pr==0}
			for K_ in Ks:
				cs=sorted({R(G(r2*(k+1)/K_))for k in A(K_)})
				if cs[-1]!=r2:cs.append(r2)
				gh={(z6,b)for b in bp if E(x*y for x,y in zip(cb,b))%pr==0};ob=0;pv=-1;bk={};bi=0;nb=N(pb)
				for hr in cs:
					while bi<nb and pb[bi][0]<=hr:mb,b,sb=pb[bi];bk.setdefault(sb,[]).append((bi,mb,b));bi+=1
					for ma,a in ap:
						if r2-hr<=ma<=r2-pv-1:
							for ix,mb,b in bk.get((-E(x*y for x,y in zip(ca,a)))%pr,()):
								ob+=ix>=bi
								if ma+mb<=r2:gh.add((a,b))
					pv=hr
				lv&=bh==gh and ob==0;ch+=N(bh)
	bl=verify_bareiss_ls64();nr=verify_ntt_r8_tiers()
	return V(ok=bool(io and lv and bl['ok']and nr['ok']and ms<=80. and mn<1<<27),mode='inc_k64_2pass_prefix_bucket',exact_116_radii_id_ok=io,live_12d_halfball_sieve_ok=lv,live_hits_checked=ch,max_stor_log2=G(ms,2),max_lnodes=mn,bareiss_ls64=bl,ntt_r8_tiers=nr,samples=sm)
def verify_ntt_r8_tiers(kvp=None):
	import model_bn254_v6 as M_
	sg=AL(kvp or str(Path(__file__).resolve().parent/'kernels_v32.s'));nc=E(not x.endswith(':')for x in sg['r8_clamp_hoist_tw_x16']);nn=E(not x.endswith(':')for x in sg['r8_noclamp_hoist_tw_x16'])
	p5=(69*(1<<55)+1,57*(1<<55)+1,54*(1<<55)+1);p4=(113*15*(1<<48)+1,107*15*(1<<48)+1,99*15*(1<<48)+1)
	ok5=W(M_._isp(p)and(p-1)%(3<<55)==0 for p in p5)and p5[0]*p5[1]*p5[2]>(3<<53)*I*I;ok4=W(M_._isp(p)and(p-1)%(15<<48)==0 for p in p4)and p4[0]*p4[1]*p4[2]>(1<<47)*I*I
	def _a4(p):
		er=abs(((1<<64)+p//2)//p-(1<<64)/p);Mt=1.
		for _ in A(30):d_=Mt*p/(1<<64);ah,al,bh,bl=1.+er*d_,-er*d_,1.+.5*d_,-.5*d_;eh,el,fh,fl,gh=ah-bl,al-bh,ah+bh,al+bl,bh-bl;hh=1.+.5*H(abs(2*bh),abs(2*bl))*p/(1<<64);Mt=H(abs(eh+gh),abs(el-gh),abs(fh+hh),abs(fl+1-hh),abs(fh-1+hh),abs(fl-hh))
		d_=Mt*p/(1<<64);ah,al,sh,sl=1.+er*d_,-er*d_,1.+.5*d_,-.5*d_;hh=1.+.5*H(abs(2*sh),abs(2*sl))*p/(1<<64);fh=1.+.5*(sh-sl)*p/(1<<64);gh,gl=ah+hh,al+1-hh;return Mt,H(abs(ah+2*sh),abs(al+2*sl),abs(gh+fh),abs(gl+1-fh),abs(gh-1+fh),abs(gl-fh))
	def _a8(p,sq):
		er=abs(((1<<64)+p//2)//p-(1<<64)/p);iv=(-.5,.5);mx=0.;ad=lambda a,b:(a[0]+b[0],a[1]+b[1]);sb=lambda a,b:(a[0]-b[1],a[1]-b[0]);sm=lambda a,e=.5:(-e*H(abs(a[0]),abs(a[1]))*p/(1<<64),1.+e*H(abs(a[0]),abs(a[1]))*p/(1<<64))
		for cy in A(25):
			for cl in sq:
				v0,v4=sm(iv,er)if cl else iv,sm(iv);s0,d0=sb(v0,v4),ad(v0,v4);s2,d2=sb(sm(iv),sm(iv)),ad(sm(iv),sm(iv));jd=sm(d2);E0,E2,E1,E3=ad(s0,s2),sb(s0,s2),ad(d0,jd),sb(d0,jd);s1,u_=sb(sm(iv),sm(iv)),ad(sm(iv),sm(iv));s3,v_=sb(sm(iv),sm(iv)),ad(sm(iv),sm(iv));B0,B2=ad(s1,s3),sm(sb(s1,s3));pv,qv=sm(sb(u_,v_)),sm(ad(u_,v_));B1,B3=sb(qv,pv),ad(qv,pv);os_=[ad(E0,B0),ad(E1,B1),ad(E2,B2),ad(E3,B3),sb(E0,B0),sb(E1,B1),sb(E2,B2),sb(E3,B3)];iv=(L(x[0]for x in os_),H(x[1]for x in os_))
				if cy==24:mx=H(mx,H(H(abs(x[0]),abs(x[1]))for x in os_+[s0,d0,s2,d2,E0,E1,E2,E3,B0,B1,B2,B3,sb(s1,s3),sb(u_,v_),ad(u_,v_)]))
		return mx
	ao=W(H(_a4(p))*p<1<<63 for p in p5)and W(_a8(p,(1,))*p<1<<63 for p in M_.NTT3_PRIMES+M_.NTT2_52_PRIMES)and W(_a8(p,(1,0,0))*p<1<<63 for p in p4)
	c4,c2,n2,n4,c8,cc,cn,k8,n8=23.625,21.825,28.125,27.5625,28.125,9.*398/128.,9.*366/128.,9.*nc/384.,9.*nn/384.
	def _wb(lo,hi,md):
		mx=0.
		for B_ in A(lo,hi+1):
			if md=='h55':co=(2*c4+2*n4+(B_-4)*cc)if B_%2==0 else(c2+2*n2+2*c8+(B_-5)*cc)
			else:rm=(B_-4)%3;k_=(B_-4-rm)//3;co,st=(2*c4+2*n4,1)if rm==0 else(c2+2*n2+2*c8,0)if rm==1 else(2*c4+2*n4+2*(cn if md=='s48'else cc),2 if md=='s48'else 0);co+=E(3*(k8 if md=='m53'or(j_+st)%3==0 else n8)for j_ in A(k_))
			mx=H(mx,co/B_)
		return mx
	r48,r53,r55=_wb(14,48,'s48'),_wb(14,53,'m53'),_wb(52,55,'h55');s6=lambda v:(v&I)-(1<<64)if v&I>=1<<63 else v&I;rg=random.Random(20261207);er=0
	for ps_,sts in((M_.NTT3_PRIMES[:1],(1,)),(p4[:1],(1,0,0))):
		for p in ps_:
			w8=J(AM(p),(p-1)//8,p);Jv=w8*w8%p;s_=(w8+J(w8,p-2,p))*((p+1)//2)%p;Js=Jv*s_%p;ri=((1<<64)+p//2)//p;S_,bs,tw,sp=128,65536,4096,16384;ar=[[rg.randrange(-R(4.*p),R(4.*p))for _ in A(16)]for _ in A(8)]
			for sc in sts:
				ws=[rg.randrange(p)for _ in A(7)];rf=[[E(([ar[0][i]%p]+[ar[k][i]*ws[k-1]%p for k in A(1,8)])[k]*J(w8,j_*k,p)for k in A(8))%p for i in A(16)]for j_ in A(8)];mm={bs+k*S_+8*i:ar[k][i]&I for k in A(8)for i in A(16)}
				for ix,wv in U((-ws[3],ws[1],-ws[5],Jv,ws[0],-ws[4],ws[2],-ws[6],-s_,Js)):wv%=p;wv-=p*(wv>p//2);mm[tw+16*ix],mm[tw+16*ix+8]=wv&I,((wv*(1<<64)+p//2)//p)&I
				mm[tw+160]=bs+S_;_,mo,ir=A1(sg['r8_clamp_hoist_tw_x16'if sc else'r8_noclamp_hoist_tw_x16'],{19:p,20:bs,21:bs+2*S_,22:bs+S_,23:bs+3*S_,24:4*S_,25:sp+64,26:sp+128,27:tw,30:ri if sc else sp+192,31:sp},mm);er+=(ir!=(nc if sc else nn));ar=[[s6(mo[bs+k*S_+8*i])for i in A(16)]for k in A(8)];er+=E(ar[j_][i]%p!=rf[j_][i]for j_ in A(8)for i in A(16))
	return V(ok=bool(ok5 and ok4 and ao and er==0 and nc==1123 and nn==1087 and r48<=26.20 and r53<=26.52 and r55<=27.90),p55_ok=ok5,p48_ok=ok4,analytic_ok=ao,emu_errs=er,r8_cl_insns=nc,r8_nc_insns=nn,rate48=G(r48,4),rate53=G(r53,4),rate55=G(r55,4))
