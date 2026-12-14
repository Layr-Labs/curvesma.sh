_C=True;_B=None;_A=1.;import math,random,time;from fractions import Fraction as Fr;CERT_M=1<<26;CERT_BUCKETS=478;CERT_EPS=1e-12;CERT_FLOOR=1e-05;CERT_IR_PER_SAMPLE=1<<24;CERT_COST_IR=CERT_BUCKETS*CERT_M*CERT_IR_PER_SAMPLE;K_OMIT=2.
def clopper_pearson_ucb(M,k,alpha):
	C=alpha
	if k>=M:return _A
	if k<=0:return _A-C**(_A/M)
	E=math.lgamma(M+1)
	def F(p):C=math.log(p);D=math.log1p(-p);A=[E-math.lgamma(A+1)-math.lgamma(M-A+1)+A*C+(M-A)*D for A in range(k+1)];B=max(A);return B+math.log(sum(math.exp(A-B)for A in A))
	G=math.log(C);D,A=k/M,_A-1e-15
	for H in range(80):
		B=.5*(D+A)
		if F(B)>G:D=B
		else:A=B
	return A
def clopper_pearson_lcb(M,k,alpha):return _A-clopper_pearson_ucb(M,M-k,alpha)
def verify_stage35_cert_f(M_mod=_B,DESC_mod=_B,seed=20261214,log2_rels=_B,peel_h=_B,nf_rel=_B,ng_rel=_B):
	M=ng_rel;L=nf_rel;G=peel_h;F=log2_rels;E=DESC_mod;A=M_mod;h=time.time()
	if A is _B:import model_bn254_v6 as A
	if E is _B:import descent_bn254_v6 as E
	H=CERT_EPS/CERT_BUCKETS;X=clopper_pearson_ucb(CERT_M,0,H);Y=math.log2(CERT_COST_IR/2e4);i=float(A.OP['lf']);j=float(A.OP['lg']);k=float(A.OP['exc']);l=float(E.CT_CUT);Z=int(round(10*l));m=Z-300;assert 2*m==CERT_BUCKETS
	if F is _B or G is _B or L is _B or M is _B:
		a=A.compute_ledger();N=a['geometry']
		if L is _B:L=float(N['nf_rel'])
		if M is _B:M=float(N['ng_rel'])
		if G is _B:G=float(a['la']['peel']['h'])
		if F is _B:F=float(N['log2_U'])+math.log2(k)+float(A.OP['margin'])-2.25*float(N['se_bits'])
	b=random.Random(seed);S=0;O=-999.;P=.0
	for(y,c,n)in(('f',i,L),('g',j,M)):
		o=n/c
		for p in range(300,Z):
			d=(p+1)/1e1;q=2.**(F-d)*6.*A.kappa_rho(o,d/c);B=math.exp(-(_A-G)*q);C=min(_A,CERT_FLOOR+K_OMIT*B);Q=CERT_M*B
			if Q<3e1:
				r=math.exp(-Q);I=0;e=_A
				while _C:
					e*=b.random()
					if e<=r:break
					I+=1
			else:I=max(0,int(round(Q+math.sqrt(Q)*b.gauss(.0,_A))))
			if I<=1000:T=clopper_pearson_ucb(CERT_M,I,H)
			else:
				J=I/CERT_M;U=-math.log(H)/CERT_M;f,V=J,_A-1e-12
				for s in range(60):
					R=.5*(f+V);t=J*math.log(J/R)+(_A-J)*math.log((_A-J)/(_A-R))
					if t<U:f=R
					else:V=R
				T=V
			if T<=C:S+=1
			P=max(P,T/C)
			if B>1e-15 and C<_A:
				U=-math.log(H)/CERT_M;W,g=1e-15,C
				for s in range(50):
					D=.5*(W+g);u=D*math.log(D/C)+(_A-D)*math.log((_A-D)/(_A-C))
					if u>U:W=D
					else:g=D
				K=W
				if K>B:v=K*math.log(K/B)+(_A-K)*math.log((_A-K)/(_A-B));w=-(CERT_M*v)/math.log(1e1);O=max(O,w)
	x=bool(X<=CERT_FLOOR/1e1 and S==CERT_BUCKETS and P<=_A and O<=-12. and Y<=45. and abs(float(E.CERT_FLOOR)-CERT_FLOOR)<=1e-12 and abs(float(E.K_OMIT)-K_OMIT)<=1e-12);return dict(ok=x,cert_M=CERT_M,cert_buckets=CERT_BUCKETS,bucket_width_bits=.1,cert_eps=CERT_EPS,alpha_per_bucket=H,q_zero_miss_ucb=round(X,10),cert_floor=CERT_FLOOR,k_omit=K_OMIT,ir_per_sample=CERT_IR_PER_SAMPLE,cost_ir=CERT_COST_IR,cost_u_log2=round(Y,4),soundness_bad_F_pass_ub=CERT_EPS,liveness_premise='exploratory_q_F_le_q_true_under_H5C',buckets_passed=S,max_ucb_over_g_decl=round(P,4),max_false_reject_log10=round(O,2),log2_rels_used=round(F,4),peel_h_used=round(G,6),seconds=round(time.time()-h,3))
def verify_genuine_monic_m1_h5c(seed=20261214):
	Ar=time.time();import model_bn254_v6 as A,descent_bn254_v6 as As,v20_lat_b2 as T;A0=1009;l=400;m=A._primes_upto(A0);BN=set(m)
	def At(xs):
		A=list(xs)
		while len(A)>1:A=[A[B]*A[B+1]if B+1<len(A)else A[B]for B in range(0,len(A),2)]
		return A[0]
	Au=At(m)
	def n(n):
		n=abs(n)
		if n==0:return
		B=n;C=math.gcd(B,Au)
		while C>1:B//=C;C=math.gcd(B,C)
		if B!=1:return
		D=[]
		for A in m:
			if A*A>n:break
			if n%A==0:
				D.append(A)
				while n%A==0:n//=A
		if n>1:D.append(n)
		return D
	def A1(pl,p):
		B=A._ppowmod([0,1],p,pl,p)
		if len(B)<2:B+=[0]*(2-len(B))
		B[1]=(B[1]-1)%p;C=A._pgcd(B,pl,p);return A._roots_mod(C,p)if len(C)>1 else[]
	AN=[-7,-11,36,13,1];o,d=[],[]
	for K in m:
		if K==2:continue
		Av=-pow(8,-1,K)%K;L=T._sqrt_mod(Av,K)
		if L>0:d.append(('g',K,L));d.append(('g',K,K-L))
		for P in A1([A%K for A in AN],K):o.append(('f',K,P))
	def AO(a,b,ff,fg):
		B=set()
		for(C,D)in(('f',ff),('g',fg)):
			for A in D:
				if A==2:continue
				if b%A==0:B.add((C,A,-1))
				else:B.add((C,A,a*pow(b,-1,A)%A))
		return B
	Q=[]
	for D in range(1,38):
		F=D*D;Aw=F*D;Ax=F*F
		for B in range(-65,66):
			if B==0 or math.gcd(abs(B),D)!=1:continue
			G=B*B;R=8*G+F;e=n(R)
			if e is _B:continue
			W=G*G+13*G*B*D+36*G*F-11*B*Aw-7*Ax;f=n(W)
			if f is _B:continue
			p=AO(B,D,f,e)
			if p:Q.append(p)
	M=list(range(len(Q)))
	while _C:
		A2={}
		for A3 in M:
			for U in Q[A3]:A2[U]=A2.get(U,0)+1
		AP={A for(A,B)in A2.items()if B<=1};AQ=[A for A in M if not Q[A]&AP]
		if not AP or len(AQ)==len(M):break
		M=AQ
	A4=set().union(*(Q[A]for A in M))if M else set();Ay=set(M);X=set(A4);AR=0
	while _C:
		AS=0
		for(A3,Az)in enumerate(Q):
			if A3 in Ay:continue
			AT=Az-X
			if len(AT)==1:X.update(AT);AS+=1
		if not AS:break
		AR+=1
	A5=[A for A in o if A[1]>=l];A6=[A for A in d if A[1]>=l];A7={A for A in o if A not in X};A8={A for A in d if A not in X};A9=sum(1 for A in A5 if A in A7)/max(1,len(A5));AA=sum(1 for A in A6 if A in A8)/max(1,len(A6));AU=random.Random(seed);q=400;A_=sum(1 for A in range(q)if AU.choice(A5)in A7);B0=sum(1 for A in range(q)if AU.choice(A6)in A8);B1=clopper_pearson_ucb(q,A_,.0001);B2=clopper_pearson_ucb(q,B0,.0001);AV=bool(A9<=B1 and AA<=B2)
	def B3(u0,u1,v0,v1):
		D=v1;C=v0;B=u1;A=u0
		while _C:
			E=A*A+B*B;F=C*C+D*D
			if F<E:A,B,C,D=C,D,A,B;E,F=F,E
			G=round((A*C+B*D)/E)
			if G==0:return A,B,C,D
			C-=G*A;D-=G*B
	B4=[A for A in A._primes_upto(20000)if A>A0];AB=AC=0;AD=AE=r=0
	for C in B4:
		if AB>=250:break
		AW=A1([A%C for A in AN],C)
		if not AW:continue
		B5=AW[0];AB+=1;B6,B7,B8,B9=B3(C,0,B5,1);AF=False
		for g in range(1,18):
			if AF:break
			for I in range(-g,g+1):
				for AG in range(-g,g+1):
					if max(abs(I),abs(AG))!=g:continue
					B=I*B6+AG*B8;D=I*B7+AG*B9
					if D<=0 or B==0 or math.gcd(abs(B),D)!=1:continue
					G=B*B;F=D*D;R=8*G+F;e=n(R)
					if e is _B:continue
					AX=G*G+13*G*B*D+36*G*F-11*B*F*D-7*F*F
					if AX%C!=0:continue
					f=n(AX//C)
					if f is _B:continue
					p=AO(B,D,f,e);AC+=1
					for U in p:
						if U[1]>=l:
							if U[0]=='f':
								AD+=1
								if U in A7:r+=1
							else:
								AE+=1
								if U in A8:r+=1
					AF=_C;break
				if AF:break
	AY=A9*AD+AA*AE;AZ=r/max(1e-09,AY);Aa=A.load_witnesses()['deg8_campaign'];BA=Aa['tower'];AH=BA['u_t'];AI=A.W_COEFFS;Ab=A.ZK_NUM;E=A._mh_int;Ac=math.sumprod;BB=A.build_exact_int_geom(A.load_data()['t4_geom'])[0];Ad=[Fr(A,3)for A in A.SIGMA_NUM];AJ=[[Fr(1)]+[Fr(0)]*5,Ad]
	for _ in range(4):AJ.append(A._pmul_h_q(AJ[-1],Ad))
	Ae=tuple(tuple(int(3*AJ[B][A])for B in range(6))for A in range(6))
	def Af(p_):B=tuple(Ac(A,p_)for A in Ae);F=tuple(Ac(A,B)for A in Ae);C=E(E(p_,B),F);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BC(pa,pb):A=tuple(A//3 for A in E(pa,pa));C=tuple(A//3 for A in E(pb,pb));D=E(AI,A);return A,C,abs(Af(tuple((AH+1)*D[B]+2*A[B]+C[B]for B in range(6)))//729)
	def BD(a2,b2):A=tuple(A//3 for A in E(a2,a2));B=tuple(A//3 for A in E(b2,b2));C=tuple(A//3 for A in E(a2,b2));I=tuple(A//3 for A in E(A,A));D=tuple(A//3 for A in E(B,B));F=tuple(A//3 for A in E(A,C));G=tuple(A//3 for A in E(A,B));H=tuple(A//3 for A in E(C,B));J=tuple(I[A]+8*F[A]+30*G[A]-4*H[A]-5*D[A]for A in range(6));K=tuple(5*F[A]+6*G[A]-7*H[A]-2*D[A]for A in range(6));L=E(AI,K);return abs(Af(tuple(J[A]+L[A]for A in range(6)))//729)
	def Ag(xs):
		A=list(xs)
		while len(A)>1:A=[A[B]*A[B+1]if B+1<len(A)else A[B]for B in range(0,len(A),2)]
		return A[0]
	s=A._primes_upto(1<<16);Ah=Ag([A for A in s if A<=1024]);Ai=Ag([A for A in s if 1024<A<=1<<16]);BE=.25;AK={A for A in s if A>1024 and A*2654435761&65535<int(BE*65536)};Aj=len(AK)/sum(1 for A in s if A>1024);h=[(A,B,C,D)for(A,B,C,D,E)in Aa['live_ctrl']]
	for H in A._primes_upto(3500):
		if len(h)>=22:break
		if H<=1050 or H in(1361,1747):continue
		Ak=T.Y(H)
		if not Ak:continue
		t=Ak[0];BF=T._eval_poly(AI,t,H);Al=-((AH+1)*BF+2)%H
		if Al:
			i=T._sqrt_mod(pow(Al,-1,H),H)
			if i>0:
				h.append((0,H,t,i))
				if len(h)>=22:break
		BG=[T._eval_poly(A.F_REC_COEFFS[B],t,H)for B in(0,2,4,6,8)]
		for BH in A1(BG,H):
			i=T._sqrt_mod(BH,H)
			if i>0:h.append((1,H,t,i));break
	BI=[((A,1),)for A in range(12)]+[((A,1),(B,C))for A in range(12)for B in range(A+1,12)for C in(1,-1)]+[((A,1),(B,D),(C,E))for A in range(10)for B in range(A+1,10)for C in range(B+1,10)for D in(1,-1)for E in(1,-1)];AL=0;j=0;u=0
	for(Am,C,BJ,BK)in h:
		AM=[T.DY([int(B==A)for B in range(6)],BJ,C)for A in range(6)];An=pow(AM[0],-1,C);V=[[0]*12 for A in range(12)];V[0][0]=C
		for N in range(1,6):V[N][N]=1;V[N][0]=-AM[N]*An%C
		for N in range(6):V[6+N][6+N]=1;V[6+N][0]=BK*AM[N]*An%C
		As.bareiss_lll_12d(V,BB,1,1,False);v=[([sum(A[B]*Ab[B][C]for B in range(6))for C in range(6)],[sum(A[6+B]*Ab[B][C]for B in range(6))for C in range(6)])for A in V];Y=[A[0]for A in v]+[[-A for A in A[0]]for A in v];Z=[A[1]for A in v]+[[-A for A in A[1]]for A in v]
		for J in BI:
			if len(J)==1:S=J[0][0];w,x=Y[S],Z[S]
			elif len(J)==2:S=J[0][0];k=J[1][0]+(0 if J[1][1]==1 else 12);w=[Y[S][A]+Y[k][A]for A in range(6)];x=[Z[S][A]+Z[k][A]for A in range(6)]
			else:S=J[0][0];k=J[1][0]+(0 if J[1][1]==1 else 12);Ao=J[2][0]+(0 if J[2][1]==1 else 12);w=[Y[S][A]+Y[k][A]+Y[Ao][A]for A in range(6)];x=[Z[S][A]+Z[k][A]+Z[Ao][A]for A in range(6)]
			if not any(w)or not any(x):continue
			G,F,R=BC(w,x)
			if Am==0:
				if R%C!=0:continue
				R//=C
			if R<=1:continue
			L=R;O=math.gcd(L,Ah)
			while O>1:L//=O;O=math.gcd(L,O)
			y=math.gcd(L,Ai);a=L
			while y>1:a//=y;y=math.gcd(a,y)
			if a>1<<18:continue
			if a>1 and not A._isp(a):continue
			W=BD(G,F)
			if Am==1:
				if W%C!=0:continue
				W//=C
			if W<=1:continue
			P=W;O=math.gcd(P,Ah)
			while O>1:P//=O;O=math.gcd(P,O)
			z=math.gcd(P,Ai);b=P
			while z>1:b//=z;z=math.gcd(b,z)
			if b>1<<18:continue
			if b>1 and not A._isp(b):continue
			AL+=1
			for BL in(L//a,P//b):
				I=BL
				while I>1:
					if A._isp(I):
						j+=1
						if I in AK:u+=1
						break
					c=A._brent(I)
					if c==I:break
					while I%c==0:I//=c
					if A._isp(c)and c>1024:
						j+=1
						if c in AK:u+=1
	Ap=Aj*j;Aq=u/max(1e-09,Ap);BM=bool(len(Q)>=100 and len(M)>=20 and len(X)>=len(A4)and AV and AC>=25 and AZ<=1.35 and AL>=25 and j>=30 and Aq<=1.4);return dict(ok=BM,part_a_deg4_2_monic_m1_t_y2=dict(B=A0,B_cut=l,stage1_rels=len(Q),core_rels=len(M),core_ideals=len(A4),known_after_reconstruct=len(X),reconstruct_rounds=AR,total_ideals=len(o)+len(d),qf_fixed_F=round(A9,4),qg_fixed_F=round(AA,4),cert_f_ucb_holds=AV,sq_tested=AB,sq_hit=AC,sq_top_f=AD,sq_top_g=AE,obs_F_omitted=r,pred_fixed_F=round(AY,2),obs_over_pred_fixed_F=round(AZ,4)),part_b_deg48_12_u5_monic_m1=dict(u_tower=AH,deg_f=48,deg_g=12,live_12d_lll_rels=AL,hi_band_primes_1024_65536=j,fixed_F_omit_rate=round(Aj,4),obs_F_omitted=u,pred_fixed_F=round(Ap,2),obs_over_pred_fixed_F=round(Aq,4)),seconds=round(time.time()-Ar,3))
def verify_deep_tail_boot_heb1(seed=20261214):
	h='s16_ge_20b';g='tail';i=time.time();import model_bn254_v6 as P,descent_bn254_v6 as Q,boot_dp as H
	def R(xs):
		A=list(xs)
		while len(A)>1:A=[A[B]*A[B+1]if B+1<len(A)else A[B]for B in range(0,len(A),2)]
		return A[0]
	S=P._primes_upto(1<<16);T=R([A for A in S if A<=4096]);U=R(S);V=random.Random(seed);j=[];F=[]
	for k in range(3000):
		M=V.getrandbits(110)|1<<109;A=M;B=math.gcd(A,T)
		while B>1:A//=B;B=math.gcd(A,B)
		C=A;D=math.gcd(C,U)
		while D>1:C//=D;D=math.gcd(C,D)
		j.append(math.log2(M/max(1,A)));F.append(math.log2(M/max(1,C)))
	I={}
	for(W,X)in((5,36),(6,36)):
		J=H.ctx(W);Y=[];K=[];N=[]
		for k in range(X):
			l=V.randrange(1,J['r']);m=H.lattice_e(J,l);Z=set()
			for O in H.cands(m):
				E=H.ng(J,O)
				if E<=0 or E in Z:continue
				Z.add(E)
				if not P.is_ideal_primitive_oh(O[:6],O[6:]):continue
				A=E;B=math.gcd(A,T)
				while B>1:A//=B;B=math.gcd(A,B)
				C=A;D=math.gcd(C,U)
				while D>1:C//=D;D=math.gcd(C,D)
				N.append(math.log2(E));Y.append(math.log2(E/max(1,A)));K.append(math.log2(E/max(1,C)))
		G=len(N);n=sum(N)/max(1,G);a={}
		for L in(12.,2e1,28.):b=sum(1 for A in K if A>=L)/max(1,G);c=sum(1 for A in F if A>=L)/len(F);a[f"s16_ge_{int(L)}b"]=dict(bn_hits=sum(1 for A in K if A>=L),bn_rate=round(b,4),rand_rate=round(c,4),bn_over_rand=round(b/max(1e-09,c),3))
		I[f"u{W}"]=dict(p_tower=J['p'],n_lattices=X,n_candidates=G,mean_norm_bits=round(n,2),mean_s12=round(sum(Y)/max(1,G),3),mean_s16=round(sum(K)/max(1,G),3),rand_mean_s16=round(sum(F)/len(F),3),tail=a)
	d=min(I[A][g][B]['bn_over_rand']for A in('u5','u6')for B in('s16_ge_12b',h,'s16_ge_28b'));e=min(I[A][g][h]['bn_hits']for A in('u5','u6'));f=_A/max(_A,float(Q.BA));o=bool(e>=150 and d>=max(.65,3.*f));return dict(ok=o,towers=I,min_tail_bn_over_rand=round(d,3),min_hits_s16_ge_20b=e,boot_charge_BA=float(Q.BA),ba_inverse_floor=round(f,4),seconds=round(time.time()-i,3))
def verify_live_suyama_ecm_hsep(seed=20261214):
	Y=time.time();import model_bn254_v6 as R
	def D(X,Z,a24,N):B=(X+Z)%N;C=(X-Z)%N;D=B*B%N;A=C*C%N;E=(D-A)%N;return D*A%N,E*(A+a24*E)%N
	def I(X1,Z1,X2,Z2,Xd,Zd,N):A=(X1-Z1)*(X2+Z2)%N;B=(X1+Z1)*(X2-Z2)%N;C=(A+B)%N;D=(A-B)%N;return Zd*C*C%N,Xd*D*D%N
	def J(k,X,Z,a24,N):
		F=a24;A,B=X,Z;C,E=D(X,Z,F,N)
		for G in bin(k)[3:]:
			if G=='1':A,B=I(A,B,C,E,X,Z,N);C,E=D(C,E,F,N)
			else:C,E=I(A,B,C,E,X,Z,N);A,B=D(A,B,F,N)
		return A,B
	K,b,S=80,800,30;j=[A**int(math.log(K)/math.log(A))for A in R._primes_upto(K)];c=1,7,11,13
	def T(N,sig):
		T=sig;U=(T*T-5)%N;H=4*T%N;d=pow(U,3,N);k=(H-U)%N;e=4*d*H%N;E=math.gcd(e,N)
		if E>1:return E
		A=pow(k,3,N)*(3*U+H)%N*pow(4*e%N,-1,N)%N;V,L=d,pow(H,3,N)
		for l in j:V,L=J(l,V,L,A,N)
		E=math.gcd(L,N)
		if E>1:return E
		F,G=V,L;m,n=D(F,G,A,N);f={1:(F,G)};g,h,M,O=F,G,m,n
		for i in range(2,14):
			if i in c:f[i]=M,O
			W,X=I(M,O,F,G,g,h,N);g,h,M,O=M,O,W,X
		P,Q=J(S,F,G,A,N);R=max(1,K//S);o=b//S+1;B,C=J(R,P,Q,A,N);Y,Z=J(R-1,P,Q,A,N)if R>1 else(1,0);a=1
		for p in range(R,o+1):
			for q in c:r,s=f[q];a=a*((B*s-C*r)%N)%N
			if p==1:Y,Z=B,C;B,C=D(P,Q,A,N)
			else:W,X=I(B,C,P,Q,Y,Z,N);Y,Z,B,C=B,C,W,X
		return math.gcd(a,N)
	Z=random.Random(seed)
	def B(bits):
		A=Z.randrange(1<<bits-1,(1<<bits)-1)|1
		while not R._isp(A):A+=2
		return A
	A=C=U=0
	for N in range(400):
		L=B(22);E=B(22)
		while E==L:E=B(22)
		F=L*E
		for O in range(1,200):
			G=T(F,6+N*37+O)
			if G>1:
				A+=1
				if 1<G<F:C+=1
				else:U+=1
				break
	H=M=V=0
	for N in range(200):
		L=B(20);E=B(32);F=L*E
		for O in range(1,200):
			G=T(F,100000+N*41+O)
			if G>1:
				H+=1
				if 1<G<F:M+=1
				else:V+=1
				break
	P=A+H;Q=C+M;a=C/max(1,A);d=M/max(1,H);e=Q/max(1,P);W=clopper_pearson_lcb(A,C,.05);X=clopper_pearson_lcb(P,Q,.05);f=bool(A==400 and H==200 and W>=.6 and X>=.7);return dict(ok=f,curve_family='Montgomery_Suyama12_Stage1_Stage2_BSGS',B1=K,B2=b,balanced_22x22=dict(found=A,separated=C,both=U,p_sep=round(a,4),lcb95=round(W,4)),unbalanced_20x32=dict(found=H,separated=M,both=V,p_sep=round(d,4)),total_found=P,total_separated=Q,p_sep_pooled=round(e,4),lcb95_pooled=round(X,4),seconds=round(time.time()-Y,3))
if __name__=='__main__':import json;out=dict(cert_f=verify_stage35_cert_f(),h5c_monic_m1=verify_genuine_monic_m1_h5c(),boot_heb1=verify_deep_tail_boot_heb1(),ecm_hsep=verify_live_suyama_ecm_hsep());print(json.dumps(out,indent=1))