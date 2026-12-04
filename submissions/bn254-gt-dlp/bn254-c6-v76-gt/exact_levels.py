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
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
def conv_f(a,b):
	na,nb=H(a),H(b)
	if na==1:return[a[0]*x for x in b]
	if nb==1:return[b[0]*x for x in a]
	if na>nb:a,b,na,nb=b,a,nb,na
	ar=a[::-1];sp=D.sumprod;out=[0.]*(na+nb-1)
	for k in A(na-1):out[k]=sp(ar[na-1-k:],b[:k+1])
	for k in A(na-1,nb):out[k]=sp(ar,b[k-na+1:k+1])
	for k in A(nb,na+nb-1):out[k]=sp(ar[:na+nb-1-k],b[k-na+1:])
	return out
def mk_2core_base(db,stp,b_hi,ch_hi,pin_fn,u_main,max_om,kmax_in,eh_fn):
	import functools as _ft
	nb=int(round((b_hi-db)/stp));nom=I(0,int(round((ch_hi-db)/stp)));invs=int(round(1./stp))
	wi=[D.log((db+(j+1)*stp)/(db+j*stp))*pin_fn(db+(j+1)*stp,u_main)for j in A(nb)]
	wo=[D.log((db+(j+1)*stp)/(db+j*stp))*(1.-pin_fn(db+(j+1)*stp,u_main))if j<nom else 0. for j in A(nb)]
	pi=[[1.]]
	for k in A(1,kmax_in+1):pi.append([x/k for x in conv_f(pi[-1],wi)])
	po=[[1.]]
	for m in A(1,max_om+1):po.append([x/m for x in conv_f(po[-1],wo)])
	bm=[]
	for m in A(max_om+1):
		ds={}
		for k in A(kmax_in+1):
			km=k+m
			if km*db>2200.:break
			bs=km*int(round(db/stp))
			for idx,val in enumerate(conv_f(pi[k],po[m])):
				if val>1e-22:ds[bs+idx]=ds.get(bs+idx,0.)+val
		if ds:s0,s1=min(ds),I(ds);bm.append((s0,s1,[ds.get(i,0.)for i in A(s0,s1+1)]))
		else:bm.append(None)
	evc={};sp=D.sumprod
	@_ft.lru_cache(None)
	def fn(mi_,al):
		mi=mi_*invs;ev=evc.get(al)
		if ev is None or H(ev)<=I(0,mi)+1:ev=[eh_fn((i*stp+al)/db)for i in A(I(0,mi)+257)];evc[al]=ev
		out=[];ac=0.
		for it in bm:
			if it is None or mi<it[0]:out.append(ac);continue
			s0,s1,ar=it;cnt=min(s1,mi)-s0+1;hi=mi-s0;lo=hi-cnt
			ac+=sp(ar[:cnt],ev[hi:lo:-1]if lo>=0 else ev[hi::-1]);out.append(ac)
		return P(out)
	return fn
def eval_bot_lad(qlo,qhi,ch_hi,mtot,bsv,lad,W,adapt,Ar,A5,db,stp,pin_fn,eh_fn,QBINS,QBINS_LO,A4,BH,Aq,AJ,Ap,DA,ALPHA_F,ALPHA_G,LOG2U6,BB,A7,Bt,EPS,AU,SIEVE_HIT,SCAN,ZERO,BQ2,BC0,NORMS,TDIV,IDEAL,T20,PAIR_SETUP,Bu,Bo,B9,Af,DAG_X,Ct,Cu):
	pff=mk_2core_base(db,stp,bsv,ch_hi,pin_fn,Ar,mtot,10,eh_fn);pfg=mk_2core_base(db,stp,bsv,ch_hi,pin_fn,A5,mtot,10,eh_fn)
	ER=2.*2.**DA(bsv);rs=lad if adapt else[lad[-1]];out={};c=96;DF=48
	for b_ in('f','g'):
		evs=[]
		for h_ in rs:
			Cw=D.log2(W[h_]);BO=(qhi+Cw)/12.;Cx=(qlo+Cw)/12.;At=C9=Cy=0.
			for((CA,ES,ET),(EU,EV))in zip(QBINS,QBINS_LO):
				pf=pff(D.ceil(DF*BO+ES-(qlo if b_=='f'else 0.)),ALPHA_F);pg=pfg(D.ceil(12.*BO+LOG2U6+ET-(qlo if b_=='g'else 0.)),ALPHA_G)
				pfd=[pf[0]]+[pf[k]-pf[k-1]for k in A(1,mtot+1)];pgd=[pg[0]]+[pg[k]-pg[k-1]for k in A(1,mtot+1)]
				At+=CA*E(pfd[mf]*pgd[mg]for mf in A(mtot+1)for mg in A(mtot+1-mf))
				Cz=DF*Cx+EU-(qhi if b_=='f'else 0.);C_=12.*Cx+LOG2U6+EV-(qhi if b_=='g'else 0.)
				C9+=DAG_X*CA*A4(Cz,bsv,BB)*A4(C_,bsv,BB);Cy+=DAG_X*CA*A4(Cz,bsv,0)*A4(C_,bsv,0)
			AW=DF*BO+Ct-(qlo if b_=='f'else 0.);AX=12.*BO+LOG2U6+Cu-(qlo if b_=='g'else 0.)
			Ed=1.-(1.-A7)*((AW+AX)/20.);D0=AJ(bsv,AW,A7);D7=AJ(bsv,AX,A7)
			bf_o=BH('f',D.ceil(AW),bsv,0,0,0,ALPHA_F,BB,bsv);bg_o=BH('g',D.ceil(AX),bsv,0,0,0,ALPHA_G,BB,bsv)
			rf=Aq(AW,bsv,bsv,0,0,0,c,ALPHA_F)/I(pff(D.ceil(AW),ALPHA_F)[mtot],1e-300);rg=Aq(AX,bsv,bsv,0,0,0,c,ALPHA_G)/I(pfg(D.ceil(AX),ALPHA_G)[mtot],1e-300)
			AY=W[h_]*At*Bt*Ed*(1.-EPS)*I(0.,1.-bf_o*rf-bg_o*rg)*AU;BP=W[h_]*(C9+At)
			DE=NORMS+TDIV+Ap(bsv,AW,BP)+Ap(bsv,AX,BP)+IDEAL;DG=2.*T20*(D.ceil(I(AW,AX)/64.)*5.+10.)+D0+D7;DH=min(W[h_],W[h_]*(Cy+At))
			ws=W[h_]*(2.*D.log(bsv/8.)*SIEVE_HIT+SCAN+ZERO+(4.5+30./(.7*h_)if BQ2 else BC0))+BP*DE+DH*DG
			p0=I(Bo,(1.+B9*AY/Af)**-Af)if AY>0. else 1.;evs.append((AY,p0,ws))
		ew=ER*PAIR_SETUP+Bu+2**40+evs[0][2]+E(evs[k][1]*evs[k+1][2]for k in A(H(evs)-1))
		out[b_]=(evs[-1][0],evs[-1][1],ew,rs[-1])
	return out