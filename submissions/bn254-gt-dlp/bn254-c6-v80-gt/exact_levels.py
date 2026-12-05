V='ctrl_max_over'
U='ctrl_runs_over_0024'
T='zero_or_dup'
S='missing'
R='exact_levels'
L='max_over'
Q='exact_nodes'
P=tuple
G=set
I=max
H=len
C=1.
E=sum
A=range
import math as D,random,json,sys,time
from fractions import Fraction as F
Q32,Q38,M=1<<32,1<<38,(1<<64)-1
def h(r2):
	B=r2-1
	if B==0:return D.isqrt(1<<52)+1
	A=64-B.bit_length();C=B<<A>>53;E=(C+1<<53-A)-1 if A<=53 else C>>A-53;return D.isqrt(E+1<<52)+1
def K(G):
	D=H(G);E=[1]+[0]*D;F=[[0]*D for A in A(D)]
	for B in A(D):
		for C in A(B+1):
			I=G[B][C]
			for J in A(C):I=(E[J+1]*I-F[B][J]*F[C][J])//E[J]
			if C<B:F[B][C]=I
			else:E[B+1]=I
	return E,F
def tree(G,T,exact):
	C=12;B,V=K(G);i=[[(V[D][A]<<32)//B[A+1]if D>A else 0 for A in A(C)]for D in A(C)];W=[min(M,(B[A+1]<<64)//(B[A]*T))for A in A(C)];j=[((B[A]*T<<38)+B[A+1]-1)//B[A+1]for A in A(C)];J=[0]*C
	for H in A(C-1,-1,-1):J[H]=D.isqrt((B[H]*T+B[H+1]-1)//B[H+1])+1+E((J[A]+1)//2 for A in A(H+1,C))
	l=[E(J[A]for A in A(B+1,C))+1 for B in A(C)];R=(B[2]<<38)//(B[1]*T);m=[exact and B[A+1]>=T*B[A]for A in A(C)];F=[0]*C;X=[];Y=dict(exact_nodes=0)
	def O(k,rem,az):
		H=az;J=rem;K=-E(i[A][k]*F[A]for A in A(k+1,C))
		if m[k]:
			Y[Q]+=1;Z=E(V[A][k]*F[A]for A in A(k+1,C));a=J*T*B[k]*B[k+1];n=T*B[k]*B[k+1];S=-Z//B[k+1]
			for D in A(I(S-1,0)if H else S-1,S+3):
				b=B[k+1]*D+Z;c=Q38*b*b
				if c<=a:F[k]=D;O(k-1,-((c-a)//n),H and D==0)
			F[k]=0;return
		o=(J*j[k]>>64)+1;d=h(o);L=l[k];G=(1 if k==0 else 0)if H else K-L-d+Q32-1>>32;M=K+L+d>>32
		if k==0:
			for D in A(G,M+1):F[0]=D;X.append(P(F))
		elif k==1:
			p=M-G+1;N=abs((G<<32)-K)>>13;U=J+(2*p*L*R>>32)+2+937*(M-G)+1-(N*N*W[1]>>64);e=((2*G+1)*Q32-2*K)*R>>32
			for D in A(G,M+1):
				if U>=0:F[1]=D;O(0,U,H and D==0)
				U-=e;e+=2*R
		else:
			for D in A(G,M+1):
				f=abs((D<<32)-K);N=(f-L if f>L else 0)>>13;g=N*N*W[k]>>64
				if g<=J:F[k]=D;O(k-1,J-g,H and D==0)
		F[k]=0
	O(C-1,Q38,True);return X,Y,B
def b(G,T):
	B=12;C,H=K(G);R=[F(C[A+1],C[A])for A in A(B)];S=[[F(H[D][A],C[A+1])for A in A(B)]for D in A(B)];I=[];E=[0]*B;M=[C[A+1]for A in A(B)];N=[[H[A][C]for A in A(B)]for C in A(B)];J=D.lcm(*(C[A]*C[A+1]for A in A(B)));O=[J//(C[A]*C[A+1])for A in A(B)];Q=D.isqrt
	def L(k,rem):
		C=M[k];F=O[k];D=0;K=N[k]
		for G in A(k+1,B):D+=K[G]*E[G]
		H=Q(rem//F)
		for J in A((-D-H+C-1)//C,(-D+H)//C+1):
			E[k]=J
			if k:L(k-1,rem-F*(J*C+D)**2)
			else:I.append(P(E))
		E[k]=0
	L(B-1,T*J);return I
def canon(x):
	for A in x:
		if A:return x if A>0 else P(-A for A in x)
	return x
O=[[1/30,1/25,1/28,1.3,C,.8,2.5,1.9,1.5,1.15,.9,3.],[1/20,1/22,1/18,C,.78,2.2,1.7,1.3,C,4.,3.,2.3],[1/40,1/35,1/30,.9,1.6,1.25,.95,.75,1.8,1.4,1.05,2.6],[1/12,1/15,1/10,2.9,2.2,1.7,1.3,C,.76,.6,.5,.45],[1/60,1/50,1/45,1.01,.76,.6,.5,1.2,.9,3.5,2.6,2.]]
def main(runs=16,seed=7):
	c=time.time();P=random.Random(seed);B=dict(runs=0,ref_points=0,exact_levels=0,exact_nodes=0,missing=0,extra=0,zero_or_dup=0,max_over=-C,ctrl_runs_over_0024=0,ctrl_max_over=-C)
	for d in A(runs):e=O[d%H(O)];F=P.randrange(1<<23,1<<25);M=[I(1,D.isqrt(int(A*F)))for A in e];W=[[M[B]if A==B else P.randint(-(M[A]//2),M[A]//2)if A<B else 0 for A in A(12)]for B in A(12)];K=[[E(W[B][A]*W[C][A]for A in A(12))for C in A(12)]for B in A(12)];N=G(canon(A)for A in b(K,F)if any(A));J,f,X=tree(K,F,True);Y=G(J);g=D.sumprod;Z=lambda x:E(x[A]*g(K[A],x)for A in A(12));B['runs']+=1;B['ref_points']+=H(N);B[Q]+=f[Q];B[R]+=E(X[A+1]>=F*X[A]for A in A(3,12));B[S]+=H(N-G(canon(A)for A in Y));B['extra']+=H(G(canon(A)for A in Y)-N);B[T]+=E(not any(A)for A in J)+H(J)-H(G(canon(A)for A in J));B[L]=I(B[L],I((Z(A)/F-1 for A in J),default=-C));h,i,i=tree(K,F,False);a=I((Z(A)/F-1 for A in h),default=-C);B[U]+=a>.0024;B[V]=I(B[V],a)
	B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[U]>0;B['seconds']=round(time.time()-c,3);return B
BOT_BINS=((460,480),(480,500),(500,520),(520,544),(544,570),(570,590))
BOT_ALP2=1e6
BOT_LADDERS={(460,480,'f'):((40,500,256),(42,520,256),(50,520,512),(53,544,512),(59,544,1024),(66,544,2048),(72,544,5000),(83,520,50000)),(460,480,'g'):((40,500,128),(42,520,256),(50,520,512),(53,544,512),(59,544,1024),(66,544,2048),(72,544,5000),(83,520,50000)),(480,500,'f'):((41,500,256),(44,520,256),(51,520,512),(54,544,512),(62,544,1024),(70,544,2048),(78,544,5000),(79,544,50000)),(480,500,'g'):((41,500,256),(44,520,256),(51,520,512),(54,544,512),(62,544,1024),(70,544,2048),(79,544,5000),(80,544,50000)),(500,520,'f'):((41,500,256),(44,520,256),(51,520,512),(53,544,512),(59,544,1024),(66,544,2048),(74,544,2048),(83,544,5000),(87,544,50000)),(500,520,'g'):((41,500,256),(44,520,256),(51,520,512),(53,544,512),(59,544,1024),(67,544,2048),(76,544,2048),(85,544,5000),(88,544,50000)),(520,544,'f'):((41,500,512),(45,520,256),(52,520,512),(55,544,512),(62,544,1024),(70,544,2048),(78,544,5000),(90,544,5000),(97,544,50000)),(520,544,'g'):((41,500,256),(45,520,256),(52,520,512),(56,544,512),(65,544,1024),(74,544,2048),(83,544,5000),(92,544,10000),(99,544,50000)),(544,570,'f'):((45,520,256),(52,520,512),(55,544,512),(62,544,1024),(70,544,2048),(79,544,5000),(90,544,5000),(101,544,10000),(110,544,50000)),(544,570,'g'):((44,520,256),(51,520,512),(54,544,512),(64,544,1024),(72,544,2048),(81,544,2048),(91,544,5000),(102,544,10000),(113,544,50000)),(570,590,'f'):((47,520,512),(52,544,512),(59,544,1024),(67,544,1024),(76,544,2048),(85,544,5000),(95,544,10000),(105,544,20000),(117,544,50000)),(570,590,'g'):((47,520,512),(52,544,256),(59,544,512),(67,544,1024),(76,544,2048),(85,544,5000),(95,544,10000),(105,544,10000),(117,544,50000))}
_P2C_C={}
def build_p2core_lb(log2_rels,peel_h,u_main,Bs_10,rho_fn,rho_tab,bskip=0.,ct_cut=54.4,r_override=None):
	ck=(round(log2_rels,9),round(peel_h,9),round(u_main,9),Bs_10,round(bskip,9),round(ct_cut,9),r_override)
	if ck in _P2C_C:return _P2C_C[ck]
	B0,STP,J,T=46.,.2,59.,C/1024.;NB=(Bs_10-460)//2;lt=H(rho_tab);bT=B0*T
	if NB<=0:fn=lambda m:C if D.ceil(m)<=B0 else(rho_tab[D.ceil(D.ceil(m)/bT)]if D.ceil(D.ceil(m)/bT)<lt else 0.);_P2C_C[ck]=fn;return fn
	ru=rho_fn(u_main);w=[]
	for i in A(NB):
		dl=(460+2*i)/10.;dh=(460+2*(i+1))/10.
		rl=r_override if r_override is not None else(C-D.exp(-2.**(log2_rels-dh)*6.*(rho_fn(u_main-dh/J)/ru if ru>0 else 0.)*(C-peel_h)))
		if r_override is None and bskip>0 and dh>ct_cut:rl=I(0.,rl-bskip)
		w.append(rl*D.log(dh/dl))
	dp=[[C]]
	for k in A(1,11):
		pr=dp[-1];cu=[0.]*(H(pr)+NB-1)
		for u,pv in enumerate(pr):
			if pv:
				for i,wi in enumerate(w):cu[u+i]+=pv*wi
		dp.append([v/k for v in cu])
	ts=sorted((k*B0+u*STP+k*STP,k*B0+u*STP,v)for k,r in enumerate(dp)for u,v in enumerate(r)if v>1e-30);mm={}
	def ep(m):
		mi=D.ceil(m)
		if mi in mm:return mm[mi]
		s=0.
		for sh,sl,v in ts:
			if sh>mi:break
			rm=mi-sl
			if rm<=B0:s+=v
			else:
				ci=D.ceil(rm/bT)
				if ci<lt:s+=v*rho_tab[ci]
		s=min(C,s);mm[mi]=s;return s
	_P2C_C[ck]=ep;return ep
def verify_p2core_strict_lb(log2_rels,peel_h,nf_main,ng_main,rho_fn,rho_tab):
	J,T=59.,C/1024.;p1=build_p2core_lb(log2_rels,peel_h,nf_main/J,544,rho_fn,rho_tab,r_override=C);pf=build_p2core_lb(log2_rels,peel_h,nf_main/J,544,rho_fn,rho_tab);pg=build_p2core_lb(log2_rels,peel_h,ng_main/J,544,rho_fn,rho_tab);mr=0.;oo=mf=mg=True;f0=g0=2.
	for m in A(46,601):
		v1,vf,vg,rf=p1(m),pf(m),pg(m),rho_fn(m/54.4);ci=D.ceil(m/(46.*T));r46=C if m<=46 else(rho_tab[ci]if ci<H(rho_tab)else 0.)
		if rf>0:mr=I(mr,v1/rf)
		if not(r46-1e-15<=vf<=v1+1e-15 and r46-1e-15<=vg<=v1+1e-15 and v1<=rf+1e-15):oo=False
		if m>=100:
			if vf>f0+1e-15:mf=False
			if vg>g0+1e-15:mg=False
			f0,g0=vf,vg
	return dict(ok=mr<=C+1e-12 and oo and mf and mg,max_r1_over_rho544=round(mr,6),order_rho46_le_p2c_le_r1_le_rho544=oo,mono_f_ge100=mf,mono_g_ge100=mg,sample_m300=dict(rho46=round(rho_fn(300/46.),10),p2c_f=round(pf(300),10),p2c_g=round(pg(300),10),p2c_r1=round(p1(300),10),rho544=round(rho_fn(300/54.4),10)))
def eval_bot_ladders(W,C5,AU,QBINS,QBINS_LO,Ct,Cu,DF,LOG2U6,ALPHA_F,ALPHA_G,Bt,A7,BB,Bu,NORMS,TDIV,IDEAL,_T20,SIEVE_HIT,SCAN,ZERO,PAIR_SETUP,BOUND_CELL_Q2_ON,_BC0,D8,D9,DAG_SURV_X,Bo,B9,Af,A6,DA,A4,AJ,Ap,f_fn,rho_fn,rho_tab,Cq,log2_rels,peel_h,Ar,A5,bskip=0.,ct_cut=54.4,ladder_on=True):
	J=59.;bW,bP,bM,bA={},{},{},{}
	def bh(sd,m,bs10,al,p2):
		bs=bs10/10.;di=int(D.floor((BB-C-m/128.)*D8));F_,H_,I_,_=C5[sd];ub=lambda x:Cq((I(m-x,C)+al)/bs)if m-x>C else C;nm=E(H_[I(0,di-D9[0]):])*ub(128.)+E(v*ub(64.*k)for k,v in enumerate(I_,2));dn=p2(m+al)*F_;return min(C,nm/dn)if dn>0 else C
	for(a0,a1)in BOT_BINS:
		Q,BN=a0/10.,a1/10.
		for b in('f','g'):
			rgs=BOT_LADDERS[(a0,a1,b)]if ladder_on else((117,544,50000),);wt=0.;pp=C;ri=[]
			for ix,(h,bs10,a1k)in enumerate(rgs):
				assert h<=117 and h in W;bs=bs10/10.;cw=D.log2(W[h]);BO=(BN+cw)/12.;Cx=(Q+cw)/12.;AW=DF*BO+Ct-(Q if b=='f'else 0.);AX=12.*BO+LOG2U6+Cu-(Q if b=='g'else 0.)
				p2f=build_p2core_lb(log2_rels,peel_h,Ar,bs10,rho_fn,rho_tab,0.,ct_cut);p2g=build_p2core_lb(log2_rels,peel_h,A5,bs10,rho_fn,rho_tab,bskip,ct_cut);At=C9=0.
				for((CA,ES,ET),(EU,EV))in zip(QBINS,QBINS_LO):At+=CA*p2f(DF*BO+ES-(Q if b=='f'else 0.)+ALPHA_F)*p2g(12.*BO+LOG2U6+ET-(Q if b=='g'else 0.)+ALPHA_G);C9+=DAG_SURV_X*CA*A4(DF*Cx+EU-(BN if b=='f'else 0.),bs,BB)*A4(12.*Cx+LOG2U6+EV-(BN if b=='g'else 0.),bs,BB)
				om=f_fn(D.ceil(4.*AW/J),Ar,0.,300,460)+f_fn(D.ceil(4.*AX/J),A5,bskip,300,460);bl=bh('f',D.ceil(AW),bs10,ALPHA_F,p2f)+bh('g',D.ceil(AX),bs10,ALPHA_G,p2g)
				mu=W[h]*At*Bt*(C-(C-A7)*((AW+AX)/20.))*I(0.,C-om)*I(0.,C-bl)*AU;DD=W[h]*(2.*D.log(bs/8.)*SIEVE_HIT+SCAN+ZERO+(4.5+30./(.7*D.sqrt(h))if BOUND_CELL_Q2_ON else _BC0))+2.*2.**DA(bs)*PAIR_SETUP
				M1=min(W[h],float(a1k)*W[h]*(C9+At));M2=min(W[h],BOT_ALP2*min(W[h],W[h]*At));pm=(C/float(a1k)if M1<W[h]else 0.)+(C/BOT_ALP2 if M2<W[h]else 0.)
				DE=NORMS+TDIV+Ap(bs,AW,M1)+Ap(bs,AX,M1)+IDEAL;DG=2.*_T20*(D.ceil(I(AW,AX)/64.)*5.+10.)+AJ(bs,AW,A7)+AJ(bs,AX,A7);Cd=(Bu+DD+M1*DE+M2*DG)+2**40
				pk=min(C,(I(Bo,(C+B9*mu/Af)**-Af)if mu>0 else C)+pm);wt+=Cd if ix==0 else pp*Cd;pp=pk;ri.append(dict(R=h,Bs=bs,alp1=a1k,mu=round(mu,2),p_k=round(pk,6),C_det_log2=round(D.log2(Cd/A6),3)))
			bW[(a0,a1,b)]=wt;bP[(a0,a1,b)]=pp;bM[(a0,a1,b)]=ri[-1]['mu'];bA[((Q,BN),b)]=dict(how='p2core_markov_ladder',R=rgs[-1][0],rungs=H(rgs),mu=ri[-1]['mu'],p0=pp,phi_dag=pp,c_det=C,W_log2=D.log2(wt/A6),ladder=ri)
	return bW,bP,bM,bA
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)