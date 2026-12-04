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
	evc={};sp=D.sumprod;bmc=[]
	for m in A(max_om+1):
		ac={}
		for j in A(m+1):
			it=bm[j]
			if it:
				s0,s1,ar=it
				for ix,v in enumerate(ar):ac[s0+ix]=ac.get(s0+ix,0.)+v
		bmc.append((min(ac),I(ac),[ac.get(i,0.)for i in A(min(ac),I(ac)+1)][::-1])if ac else None)
	def _ev(mi,al):
		ev=evc.get(al)
		if ev is None or H(ev)<=I(0,mi)+1:ev=[eh_fn((i*stp+al)/db)for i in A(I(0,mi)+513)];evc[al]=ev
		return ev
	@_ft.lru_cache(None)
	def fn(mi_,al):mi=mi_*invs;ev=_ev(mi,al);return P(0. if it is None or mi<it[0]else sp(it[2],ev[mi-it[1]:mi-it[0]+1])if mi>=it[1]else sp(it[2][it[1]-mi:],ev[:mi-it[0]+1])for it in bmc)
	@_ft.lru_cache(None)
	def fn1(mi_,al,k):
		mi=mi_*invs;it=bmc[k]
		if it is None or mi<it[0]:return 0.
		ev=_ev(mi,al);return sp(it[2],ev[mi-it[1]:mi-it[0]+1])if mi>=it[1]else sp(it[2][it[1]-mi:],ev[:mi-it[0]+1])
	fn.one=fn1;return fn
def opt_det_ladder(r,kt=10000):
	s=H(r);ks=[int(kt)]*s
	if s>1:
		for i in A(s-1):ks[i]=I(2,min(500,D.isqrt(I(4,int((r[i+1][2]+2.*r[i+1][3])/I(1e-30,r[i][3]))))))
		for _ in A(4):
			for i in A(s-1):
				pm=1. if i==0 else min(1.,r[i-1][1]+1./ks[i-1]);cn=r[i+1][2]+ks[i+1]*r[i+1][3];rc=r[i][3];p0=r[i][1]
				if rc<=0.:ks[i]=2
				else:k0=I(2,int(D.sqrt(cn/I(1e-30,pm*rc))));ks[i]=min({2,k0,k0+1},key=lambda v:pm*v*rc+min(1.,p0+1./v)*cn)
	assert all(type(k)is int and k>=2 for k in ks);cs=[r[i][2]+ks[i]*r[i][3]for i in A(s)];ps=[min(1.,r[i][1]+1./ks[i])for i in A(s)];return cs[0]+E(ps[i]*cs[i+1]for i in A(s-1)),ps[-1],ks,cs
def bareiss_4stage_lat_b2(An,xm):
	b0=[x.bit_length()for x in An];l12=D.log2(An[11]);bks=[b0];us=[float(E(b0[:11]))]
	for dn,dd in((1,2),(3,4),(9,10)):Uk=[min(b0[k-1],k/12.*l12+k*(12-k)/2.*D.log2(1./(dn/dd-.25)))for k in A(1,12)]+[b0[11]];bks.append([min(b0[k],D.floor(Uk[k])+1)for k in A(12)]);us.append(E(Uk[:11]))
	us.append(xm);gs=(D.log2(2.),D.log2(4./3.),D.log2(10./9.),D.log2(25./24.));cs=[];ins=[];ls=[]
	for s in A(4):
		bk=bks[s];Cs=I(bk);Al=[(bk[j]+63)//64 for j in A(12)];Hb=(D.ceil(1.5*Cs+9)+63)//64;Ib=(Cs+9+63)//64;Lb=(D.ceil(.5*Cs+9)+63)//64;sr=[E(12*Hb*Al[j]+60*Ib*Lb+E(5*Ib*Al[m]for m in A(j+1))for j in A(k))for k in A(1,12)];ck=[E(22*Al[j]for j in A(k))for k in A(1,12)];Ak=[I(Al[k-1],Al[k])for k in A(1,12)];at=[15*x*x for x in Ak];sw=[12*Ak[k-1]**2+(11-k)*44*Hb*Ak[k-1]for k in A(1,12)];cs.append(I([sr[0]+at[0]+sw[0]]+[sr[k-1]+ck[k-2]+at[k-1]+at[k-2]+sw[k-1]for k in A(2,12)]));ins.append(E(sr)+E(at)+6188*Al[11]**2);ls.append(Al)
	rs=[cs[s]/gs[s]for s in A(4)];assert rs[0]<rs[1]<rs[2]<rs[3];tot=D.ceil(E(ins[s]+I(0.,us[s]-us[s+1])*rs[s]for s in A(4)));return tot,D.ceil(D.log2(tot)*100.)/100.,I(b0),E(D.ceil(I(0.,us[s]-us[s+1])/gs[s])for s in A(4)),[ls[0][11],(D.ceil(1.5*I(b0)+9)+63)//64,(I(b0)+9+63)//64,(D.ceil(.5*I(b0)+9)+63)//64]
def eval_bot_lad(qlo,qhi,ch_hi,mtot,bsv,lad,W,adapt,Ar,A5,db,stp,pin_fn,eh_fn,QBINS,QBINS_LO,A4,BH,Aq,AJ,Ap,DA,ALPHA_F,ALPHA_G,LOG2U6,BB,A7,Bt,EPS,AU,SIEVE_HIT,SCAN,ZERO,BQ2,BC0,NORMS,TDIV,IDEAL,T20,PAIR_SETUP,Bu,Bo,B9,Af,DAG_X,Ct,Cu,kt_bot=20000,det_cap=True):
	pff=mk_2core_base(db,stp,bsv,ch_hi,pin_fn,Ar,mtot,10,eh_fn);pfg=mk_2core_base(db,stp,bsv,ch_hi,pin_fn,A5,mtot,10,eh_fn);ER=2.*2.**DA(bsv);rs=lad if adapt else[lad[-1]];out={};c=96;DF=48
	for b_ in('f','g'):
		evs=[]
		for h_ in rs:
			Cw=D.log2(W[h_]);BO=(qhi+Cw)/12.;Cx=(qlo+Cw)/12.;At=C9=Cy=0.
			for((CA,ES,ET),(EU,EV))in zip(QBINS,QBINS_LO):pf=pff(D.ceil(DF*BO+ES-(qlo if b_=='f'else 0.)),ALPHA_F);pg=pfg(D.ceil(12.*BO+LOG2U6+ET-(qlo if b_=='g'else 0.)),ALPHA_G);pfd=[pf[0]]+[pf[k]-pf[k-1]for k in A(1,mtot+1)];pgd=[pg[0]]+[pg[k]-pg[k-1]for k in A(1,mtot+1)];At+=CA*E(pfd[mf]*pgd[mg]for mf in A(mtot+1)for mg in A(mtot+1-mf));Cz=DF*Cx+EU-(qhi if b_=='f'else 0.);C_=12.*Cx+LOG2U6+EV-(qhi if b_=='g'else 0.);C9+=DAG_X*CA*A4(Cz,bsv,BB)*A4(C_,bsv,BB);Cy+=DAG_X*CA*A4(Cz,bsv,0)*A4(C_,bsv,0)
			AW=DF*BO+Ct-(qlo if b_=='f'else 0.);AX=12.*BO+LOG2U6+Cu-(qlo if b_=='g'else 0.);Ed=1.-(1.-A7)*((AW+AX)/20.);D0=AJ(bsv,AW,A7);D7=AJ(bsv,AX,A7);bf_o=BH('f',D.ceil(AW),bsv,0,0,0,ALPHA_F,BB,bsv);bg_o=BH('g',D.ceil(AX),bsv,0,0,0,ALPHA_G,BB,bsv);rf=Aq(AW,bsv,bsv,0,0,0,c,ALPHA_F)/I(pff(D.ceil(AW),ALPHA_F)[mtot],1e-300);rg=Aq(AX,bsv,bsv,0,0,0,c,ALPHA_G)/I(pfg(D.ceil(AX),ALPHA_G)[mtot],1e-300);AY=W[h_]*At*Bt*Ed*(1.-EPS)*I(0.,1.-bf_o*rf-bg_o*rg)*AU;BP=W[h_]*(C9+At);DE=NORMS+TDIV+Ap(bsv,AW,BP)+Ap(bsv,AX,BP)+IDEAL;DG=2.*T20*(D.ceil(I(AW,AX)/64.)*5.+10.)+D0+D7;DH=min(W[h_],W[h_]*(Cy+At));dt=W[h_]*(2.*D.log(bsv/8.)*SIEVE_HIT+SCAN+ZERO+(4.5+30./(.7*h_)if BQ2 else BC0));rc=BP*DE+DH*DG;p0=I(Bo,(1.+B9*AY/Af)**-Af)if AY>0. else 1.;evs.append((AY,p0,dt,rc))
		if det_cap:ewc,pe,ks,_=opt_det_ladder(evs,kt_bot);km=min(ks)
		else:ewc=evs[0][2]+evs[0][3]+E(evs[k][1]*(evs[k+1][2]+evs[k+1][3])for k in A(H(evs)-1));pe=evs[-1][1];km=0
		out[b_]=(evs[-1][0],pe,ER*PAIR_SETUP+Bu+2**40+ewc,rs[-1],evs[-1][1],km)
	return out
def verify_h2core_empirical(seed=20261204):
	import bisect as _bi;rng=random.Random(seed);N=8192;ws=[1./(j+64.)for j in A(N)];sw=E(ws);pc=[6.*w/sw for w in ws];cdf=[];ac=0.
	for p in pc:ac+=p/6.;cdf.append(ac)
	f=14000;adj=[G()for _ in A(N)];rows=[];L=D.exp(-6.)
	for r in A(f):
		k=0;pr=1.
		while True:
			pr*=rng.random()
			if pr<=L:break
			k+=1
		rw=G()
		for _ in A(k):j=_bi.bisect_left(cdf,rng.random());rw.add(N-1 if j>=N else j)
		rows.append(rw)
		for j in rw:adj[j].add(r)
	al=[True]*f;q=[j for j in A(N)if H(adj[j])==1]
	while q:
		j=q.pop()
		if H(adj[j])!=1:continue
		r=next(iter(adj[j]))
		if not al[r]:continue
		al[r]=False
		for c in rows[r]:
			adj[c].discard(r)
			if H(adj[c])==1:q.append(c)
	in2=[H(adj[j])>=2 for j in A(N)];qde=.5
	for _ in A(80):qde=D.exp(-6.*(1.-E((pc[j]/6.)*(1.-D.exp(-f*pc[j]*qde))for j in A(N))))
	bs=[];me=0.;mpr=1.
	for lo,hi in((0,512),(512,1536),(1536,3072),(3072,5120),(5120,8192)):
		emp=E(in2[lo:hi])/(hi-lo);prd=E(1.-(1.+f*pc[j]*qde)*D.exp(-f*pc[j]*qde)for j in A(lo,hi))/(hi-lo);bo=0
		for _ in A(2000):a=rng.randrange(lo,hi);b=rng.randrange(lo,hi-1);b+=b>=a;bo+=in2[a]and in2[b]
		rt=(bo/2000.)/I(1e-9,emp*emp);me=I(me,abs(emp-prd));mpr=min(mpr,rt);bs.append(dict(band=[lo,hi],emp=round(emp,4),h2core_pred=round(prd,4),diff=round(emp-prd,4),pair_ratio=round(rt,4)))
	return dict(ok=abs(E(al)/f-qde)<.01 and me<.025 and all(b['emp']>=b['h2core_pred']-.005 for b in bs)and mpr>=.97,premise='H-2CORE_poisson_density_evolution',N_cols=N,f_rels=f,alive_frac=round(E(al)/f,4),q_de=round(qde,4),max_abs_err=round(me,4),min_pair_ratio=round(mpr,4),bands=bs)
def verify_cells_theta(desc_data,rmax=150):
	L=desc_data;B=rmax;from math import sumprod as c,pi as e,sqrt as sq;n='little';A0=B*B;J=[0]*(A0+1);F_=0
	while F_*F_<=A0:J[F_*F_]+=1 if F_==0 else 2;F_+=1
	R=[x for x,v in enumerate(J)if v];K=[0]*(A0+1)
	for g in R:
		for m in R:
			if g+m>A0:break
			K[g+m]+=J[g]*J[m]
	def S_(a,b):f=lambda a:int.from_bytes(b''.join(x.to_bytes(6,n)for x in a),n);d=(f(a)*f(b)&(1<<48*(A0+1))-1).to_bytes(6*(A0+1),n);return[int.from_bytes(d[6*x:6*x+6],n)for x in A(A0+1)]
	T_=S_(S_(K,K),K);N_=[0]*(A0+1);V_=0
	for g in A(A0+1):V_+=T_[g];N_[g]=V_
	Q_={x:(c(T_[:x*x+1],N_[x*x::-1])-1)//2 for x in A(2,B+1)};Hh={int(x):v for x,v in L['cells'].items()};E_=sorted(x for x in Hh if 2<=x<=B);W_=all(Hh[x]==Q_[x]for x in E_);bl=L.get('bot_lads',{});I_=sorted({x for r in L['plan59']for x in(r[15]if H(r)>=16 else[r[7]])}|G(bl.get('lo',[]))|G(bl.get('hi',[])));X_=all(type(x)is int and x in Hh and 2<=x<=B for x in I_);Y_=dict(Hh);Y_[E_[H(E_)//2]]+=1;Z_=not all(Y_[x]==Q_[x]for x in E_);b_=all(N_[x*x]<=e**3/6.*(x+sq(6.)/2.)**6 for x in A(2,B+1));return dict(ok=W_ and X_ and Z_ and b_ and H(E_)>=H(I_),na6_gauss_ub_ok=b_,keys_checked=H(E_),rmax=B,largest_key_checked=E_[-1],all_keys_exact=W_,plan_rows=H(L['plan59']),plan_radii=H(I_),plan_radius_min=I_[0],plan_radius_max=I_[-1],plan_radii_all_checked_keys=X_,control_off_by_one_detected=Z_,unchecked_keys_above_rmax=[x for x in sorted(Hh)if x>B],cells4=Hh[4],cells4_theta=Q_[4])