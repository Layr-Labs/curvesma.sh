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
BOT_LADDERS={(a,b,s):v for((a,b),s),v in zip(((x,s)for x in BOT_BINS for s in('f','g')),(((41,500,64),(44,520,64),(52,520,256),(59,520,1024),(67,520,2048),(68,544,2048),(69,544,10000)),((41,500,64),(43,520,64),(50,520,256),(56,520,512),(62,520,1024),(67,520,2048),(68,544,2048),(69,544,10000)),((42,500,64),(44,520,64),(51,520,256),(58,520,512),(59,544,512),(66,544,1024),(74,544,2048),(75,544,10000)),((41,500,64),(44,520,64),(51,520,256),(58,520,512),(59,544,512),(67,544,1024),(75,544,2048),(76,544,10000)),((42,500,64),(44,520,64),(53,520,256),(55,544,256),(63,544,512),(70,544,1024),(79,544,2048),(82,544,10000)),((42,500,64),(44,520,64),(53,520,256),(56,544,256),(63,544,512),(71,544,1024),(80,544,2048),(83,544,10000)),((43,500,64),(44,520,64),(52,520,128),(54,544,128),(61,544,256),(68,544,512),(77,544,1024),(86,544,2048),(92,544,10000)),((43,500,64),(45,520,64),(52,520,128),(55,544,128),(61,544,256),(68,544,512),(77,544,1024),(86,544,2048),(94,544,10000)),((45,520,32),(52,520,128),(54,544,128),(60,544,256),(67,544,512),(76,544,1024),(85,544,2048),(94,544,4096),(104,544,10000)),((44,520,32),(51,520,128),(54,544,128),(61,544,256),(68,544,512),(77,544,1024),(87,544,2048),(96,544,4096),(106,544,10000)),((48,520,64),(53,544,64),(59,544,256),(67,544,512),(76,544,1024),(85,544,2048),(95,544,4096),(108,544,10000)),((48,520,64),(52,544,64),(59,544,256),(67,544,512),(76,544,1024),(85,544,2048),(95,544,4096),(108,544,10000))))}
_P2C_C={}
def build_p2core_lb(lr,ph,um,b10,rf,rt,bsk=0.,cc=54.4,ro=None):
	ck=(round(lr,9),round(ph,9),round(um,9),b10,round(bsk,9),round(cc,9),ro)
	if ck in _P2C_C:return _P2C_C[ck]
	B0,S,J,T=46.,.2,59.,C/1024.;NB=(b10-460)//2;lt=H(rt);bT=B0*T
	if NB<=0:fn=lambda m:C if D.ceil(m)<=B0 else(rt[D.ceil(D.ceil(m)/bT)]if D.ceil(D.ceil(m)/bT)<lt else 0.);_P2C_C[ck]=fn;return fn
	ru=rf(um);w=[]
	for i in A(NB):
		dl=(460+2*i)/10.;dh=(460+2*(i+1))/10.;rl=ro if ro is not None else(C-D.exp(-2.**(lr-dh)*6.*(rf(um-dh/J)/ru if ru>0 else 0.)*(C-ph)))
		if ro is None and bsk>0 and dh>cc:rl=I(0.,rl-bsk)
		w.append(rl*D.log(dh/dl))
	dp=[[C]]
	for k in A(1,11):
		pr=dp[-1];cu=[0.]*(H(pr)+NB-1)
		for u,pv in enumerate(pr):
			if pv:
				for i,wi in enumerate(w):cu[u+i]+=pv*wi
		dp.append([v/k for v in cu])
	ts=sorted((k*B0+u*S+k*S,k*B0+u*S,v)for k,r in enumerate(dp)for u,v in enumerate(r)if v>1e-30);mm={}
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
				if ci<lt:s+=v*rt[ci]
		s=min(C,s);mm[mi]=s;return s
	_P2C_C[ck]=ep;return ep
def verify_p2core_strict_lb(lr,ph,nf,ng,rf,rt):
	J,T=59.,C/1024.;p1=build_p2core_lb(lr,ph,nf/J,544,rf,rt,ro=C);pf=build_p2core_lb(lr,ph,nf/J,544,rf,rt);pg=build_p2core_lb(lr,ph,ng/J,544,rf,rt);mr=0.;oo=mf=mg=True;f0=g0=2.
	for m in A(46,601):
		v1,vf,vg,r_=p1(m),pf(m),pg(m),rf(m/54.4);ci=D.ceil(m/(46.*T));r46=C if m<=46 else(rt[ci]if ci<H(rt)else 0.)
		if r_>0:mr=I(mr,v1/r_)
		if not(r46-1e-15<=vf<=v1+1e-15 and r46-1e-15<=vg<=v1+1e-15 and v1<=r_+1e-15):oo=False
		if m>=100:
			if vf>f0+1e-15:mf=False
			if vg>g0+1e-15:mg=False
			f0,g0=vf,vg
	return dict(ok=mr<=C+1e-12 and oo and mf and mg,max_r1_over_rho544=round(mr,6),order_rho46_le_p2c_le_r1_le_rho544=oo,mono_f_ge100=mf,mono_g_ge100=mg)
def eval_bot_ladders(W,C5,AU,QB,QL,Ct,Cu,DF,LU,AF,AG,Bt,A7,BB,Bu,NM,TD,ID,T2,SH,SC,ZR,PS,BQ2,B0,D8,D9,DS,Bo,B9,Af,A6,DA,A4,AJ,Ap,ff,rf,rt,Cq,lr,ph,Ar,A5,bsk=0.,cc=54.4,lo=True):
	J=59.;bW,bP,bM,bA={},{},{},{}
	def bh(sd,m,b10,al,p2):bs=b10/10.;di=int(D.floor((BB-C-m/128.)*D8));F_,H_,I_,_=C5[sd];ub=lambda x:Cq((I(m-x,C)+al)/bs)if m-x>C else C;nm=E(H_[I(0,di-D9[0]):])*ub(128.)+E(v*ub(64.*k)for k,v in enumerate(I_,2));dn=p2(m+al)*F_;return min(C,nm/dn)if dn>0 else C
	for(a0,a1)in BOT_BINS:
		Q,BN=a0/10.,a1/10.
		for b in('f','g'):
			rgs=BOT_LADDERS[(a0,a1,b)]if lo else((117,544,0),);wt=0.;pp=C;ri=[];pr=0
			for ix,(h,b10,alp)in enumerate(rgs):
				assert h>pr and h<=117 and h in W;pr=h;bs=b10/10.;cw=D.log2(W[h]);BO=(BN+cw)/12.;Cx=(Q+cw)/12.;AW=DF*BO+Ct-(Q if b=='f'else 0.);AX=12.*BO+LU+Cu-(Q if b=='g'else 0.)
				p2f=build_p2core_lb(lr,ph,Ar,b10,rf,rt,0.,cc);p2g=build_p2core_lb(lr,ph,A5,b10,rf,rt,bsk,cc);At=C9=C0=Ah=0.
				for((CA,ES,ET),(EU,EV))in zip(QB,QL):
					At+=CA*p2f(DF*BO+ES-(Q if b=='f'else 0.)+AF)*p2g(12.*BO+LU+ET-(Q if b=='g'else 0.)+AG)
					Ah+=CA*Cq((DF*Cx+EU-(BN if b=='f'else 0.)+AF)/bs)*Cq((12.*Cx+LU+EV-(BN if b=='g'else 0.)+AG)/bs)
					C9+=DS*CA*A4(DF*Cx+EU-(BN if b=='f'else 0.),bs,BB)*A4(12.*Cx+LU+EV-(BN if b=='g'else 0.),bs,BB)
					C0+=DS*CA*A4(DF*Cx+EU-(BN if b=='f'else 0.),bs,0.)*A4(12.*Cx+LU+EV-(BN if b=='g'else 0.),bs,0.)
				om=ff(D.ceil(4.*AW/J),Ar,0.,300,460)+ff(D.ceil(4.*AX/J),A5,bsk,300,460);bl=bh('f',D.ceil(AW),b10,AF,p2f)+bh('g',D.ceil(AX),b10,AG,p2g)
				mu=W[h]*At*Bt*(C-(C-A7)*((AW+AX)/20.))*I(0.,C-om)*I(0.,C-bl)*AU;DD=W[h]*(2.*D.log(bs/8.)*SH+SC+ZR+(4.5+30./(.7*D.sqrt(h))if BQ2 else B0))+2.*2.**DA(bs)*PS
				BW=W[h]*(C9+Ah);DM=min(W[h],W[h]*(C0+Ah));DE=NM+TD+Ap(bs,AW,BW)+Ap(bs,AX,BW)+ID;DG=2.*T2*(D.ceil(I(AW,AX)/64.)*5.+10.)+AJ(bs,AW,A7)+AJ(bs,AX,A7)
				Wp=BW*DE+DM*DG;Wd=Bu+DD+2**40;ph5=I(Bo,(C+B9*mu/Af)**-Af)if mu>0 else C;Cd=Wd+(float(alp)*Wp if alp>0 else Wp);pk=min(C,ph5+(C/float(alp)if alp>0 else 0.))
				wt+=Cd if ix==0 else pp*Cd;pp=pk;ri.append(dict(R=h,Bs=bs,alp=alp,mu=round(mu,2),p_k=round(pk,6),C_det_log2=round(D.log2(Cd/A6),3)))
			bW[(a0,a1,b)]=wt;bP[(a0,a1,b)]=pp;bM[(a0,a1,b)]=ri[-1]['mu'];bA[((Q,BN),b)]=dict(how='p2core_markov_ladder',R=rgs[-1][0],rungs=H(rgs),mu=ri[-1]['mu'],p0=pp,phi_dag=pp,c_det=C,W_log2=D.log2(wt/A6),ladder=ri)
	return bW,bP,bM,bA
def eval_p59_rows(EF,pl,W,AU,QB,QL,Ct,Cu,DF,LU,AF,AG,Bt,A7,BB,Bu,NM,TD,ID,PR,T2,SH,SC,ZR,PS,BQ2,B0,DS,Bo,B9,Af,A6,cm,DA,A3,A4,AJ,Ap,Aq,EL,EN,BH,fjr,Ar,A5,bsk,bW,bP,BI,C6,C7,AV,lo=True):
	J=59.;Y,R='f','g'
	AZ=lambda s,m:I([v for((a,_),v)in BI.items()if _==s and a[0]<m-1e-9]+[0.]);Aa=lambda s,m:I([v for((a,_),v)in C6.items()if _==s and a[0]<m-1e-9]+[0.]);Ab=lambda s,m:I([v for((a,_),v)in C7.items()if _==s and a[0]<m-1e-9]+[0.])
	for ix,(v,BQ,n,Au,Av,i,j,l,j10)in enumerate(EF):
		assert Au<=v and(Au<v or i==0 and j==0);j10=int(j10)if j10 in(544,570,590)else 590;assert j10==590 or(i==0 and j==0);jr=j10/10.;e=float(Au);EW=(e-J)/cm if e>J else 0.;w=J+Av*EW if e>J else J
		CD=i*w+j*e+BB;CE=D.ceil(i*(F(int(J))+(F(Av*(Au-int(J)),cm)if e>J else 0))+j*Au);EPr=2.*2.**DA(jr);ej=e if e>jr else jr;seq=pl[ix]if(lo and pl and ix<H(pl))else None
		def _r(l_):
			DJ=D.log2(W[l_]);BR=(BQ+DJ)/12.;DK=(v+DJ)/12.;AA=AAh=Ac=DL=0.
			for((CF,EX,EY),(EZ,Ea))in zip(QB,QL):
				Eb=DF*BR+EX-(v if n==Y else 0.);Ec=12.*BR+LU+EY-(v if n==R else 0.);DM=DF*DK+EZ-(BQ if n==Y else 0.);DN=12.*DK+LU+Ea-(BQ if n==R else 0.)
				AA+=CF*Aq(Eb,jr,ej,Av,i,j,cm,AF)*Aq(Ec,jr,ej,Av,i,j,cm,AG);AAh+=CF*EL(DM,jr,ej,Av,i,j,cm,AF)*EL(DN,jr,ej,Av,i,j,cm,AG);Ac+=DS*CF*A4(DM,jr,CD)*A4(DN,jr,CD);DL+=DS*CF*A4(DM,jr,CE)*A4(DN,jr,CE)
			AB=DF*BR+Ct-(v if n==Y else 0.);AC=12.*BR+LU+Cu-(v if n==R else 0.);Ed=C-(C-A7)*((AB+AC)/20.+2.*(i+j));Ee=fjr(D.ceil(AB),j10,Ar,0.,300,460)+fjr(D.ceil(AC),j10,A5,bsk,300,460)
			Aw=W[l_]*AA*Bt*Ed*I(0.,C-Ee);DO=AJ(jr,AB,A7);DP=AJ(jr,AC,A7);DR=W[l_]*(2.*D.log(jr/8.)*SH+SC+ZR+(4.5+30./(.7*D.sqrt(l_))if BQ2 else B0))+EPr*PS
			As=Aw*EN(AB,AC,ej,Av,i,j,BB)if j10==590 else Aw*I(0.,C-BH(Y,D.ceil(AB),jr,0,0,0,AF,BB,jr)-BH(R,D.ceil(AC),jr,0,0,0,AG,BB,jr))*AU
			return AB,AC,AA,AAh,Ac,DL,Aw,As,DO,DP,DR
		if seq:
			wt=0.;pp=C;pr=0;Aw=0.
			for rx,(l_,al_)in enumerate(seq):
				assert l_>pr and l_<=117 and l_ in W;pr=l_;AB,AC,AA,AAh,Ac,DL,_,As,DO,DP,DR=_r(l_)
				BS=W[l_]*(Ac+AAh);DU=min(W[l_],W[l_]*(DL+AAh));DS_=NM+TD+Ap(jr,AB,BS)+Ap(jr,AC,BS)+ID;DT=2.*T2*(D.ceil(I(AB,AC)/64.)*5.+10.)+2.*(A3(jr,w,CE,A7)+(i+j)*PR)+DO+DP
				Cd=Bu+DR+2**40+float(al_)*(BS*DS_+DU*DT);pk=min(C,(I(Bo,(C+B9*As/Af)**-Af)if As>0. else C)+C/float(al_));wt+=Cd if rx==0 else pp*Cd;pp=pk;Aw=As
			assert pr==l;Eg,DV,CK=wt,pp,'markov_ladder'
		else:
			AB,AC,AA,AAh,Ac,DL,Aw,As,DO,DP,DR=_r(l);DQ=NM+TD+DO+DP+2.*(A3(jr,w,CD,A7)+(i+j)*PR)+ID
			if W[l]*DQ<DR+W[l]*(Ac+AA)*DQ:CK='brute';Aw*=AU;BS=W[l]
			else:CK='sieve';Aw=As;BS=W[l]*(Ac+AAh)
			DS_=NM+TD+Ap(jr,AB,BS)+Ap(jr,AC,BS)+ID;DT=2.*T2*(D.ceil(I(AB,AC)/64.)*5.+10.)+2.*(A3(jr,w,CE,A7)+(i+j)*PR)+DO+DP;DU=min(W[l],W[l]*(DL+AAh));Eg=(Bu+W[l]*DS_+DU*DT if CK=='brute'else Bu+DR+BS*DS_+DU*DT)+2**40;DV=I(Bo,(C+B9*Aw/Af)**-Af)if Aw>0. else C
		DJ=D.log2(W[l]);BR=(BQ+DJ)/12.;AB=DF*BR+Ct-(v if n==Y else 0.);AC=12.*BR+LU+Cu-(v if n==R else 0.)
		bf=[(a0,a1,fjr(D.ceil(AB),j10,Ar,0.,a0,a1),fjr(D.ceil(AC),j10,A5,bsk,a0,a1))for(a0,a1)in BOT_BINS if a1<=j10]
		Eh=i*(Aa(Y,w)+Aa(R,w))+j*(Aa(Y,e)+Aa(R,e))+E(cf*bP[(a0,a1,Y)]+cg*bP[(a0,a1,R)]for(a0,a1,cf,cg)in bf);DW=DV+Eh
		DX=Eg+i*(AZ(Y,w)+AZ(R,w))+j*(AZ(Y,e)+AZ(R,e))+E(cf*bW[(a0,a1,Y)]+cg*bW[(a0,a1,R)]for(a0,a1,cf,cg)in bf)
		DY=C+i*(Ab(Y,w)+Ab(R,w))+j*(Ab(Y,e)+Ab(R,e))+E(cf+cg for(_,_,cf,cg)in bf);BT=v,BQ;BI[BT,n]=DX;C6[BT,n]=DW;C7[BT,n]=DY;AV[BT,n]=dict(how=CK,R=l,jr=jr,mu=Aw,p0=DV,phi_dag=DW,c_det=DY,W_log2=D.log2(DX/A6))
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
