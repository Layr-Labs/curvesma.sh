_B=False;_A=True;U='ctrl_max_over';V='ctrl_runs_over_0024';T='zero_or_dup';S='missing';R='exact_levels';L='max_over';Q='exact_nodes';P=tuple;G=set;I=max;D=len;C=1.;E=sum;A=range;import math as H,random,json,sys,time;from fractions import Fraction as F;W,j,M=1<<32,1<<38,(1<<64)-1
def h(r2):
	B=r2-1
	if B==0:return H.isqrt(1<<52)+1
	A=64-B.bit_length();C=B<<A>>53;D=(C+1<<53-A)-1 if A<=53 else C>>A-53;return H.isqrt(D+1<<52)+1
def K(G):
	E=D(G);F=[1]+[0]*E;H=[[0]*E for A in A(E)]
	for B in A(E):
		for C in A(B+1):
			I=G[B][C]
			for J in A(C):I=(F[J+1]*I-H[B][J]*H[C][J])//F[J]
			if C<B:H[B][C]=I
			else:F[B+1]=I
	return F,H
def k(G,T,exact):
	C=12;B,V=K(G);l=[[(V[D][A]<<32)//B[A+1]if D>A else 0 for A in A(C)]for D in A(C)];X=[min(M,(B[A+1]<<64)//(B[A]*T))for A in A(C)];m=[((B[A]*T<<38)+B[A+1]-1)//B[A+1]for A in A(C)];I=[0]*C
	for D in A(C-1,-1,-1):I[D]=H.isqrt((B[D]*T+B[D+1]-1)//B[D+1])+1+E((I[A]+1)//2 for A in A(D+1,C))
	n=[E(I[A]for A in A(B+1,C))+1 for B in A(C)];S=(B[2]<<38)//(B[1]*T);o=[exact and B[A+1]>=T*B[A]for A in A(C)];F=[0]*C;Y=[];Z=dict(exact_nodes=0)
	def J(k,rem,az):
		G=az;I=rem;K=-E(l[A][k]*F[A]for A in A(k+1,C))
		if o[k]:
			Z[Q]+=1;p=E(V[A][k]*F[A]for A in A(k+1,C));a=T*B[k]*B[k+1];b=I*a;L,M=divmod(-p,B[k+1])
			if M==0 and I==j and B[k+1]==T*B[k]and(not G or L-1>=0):F[k]=L-1;J(k-1,0,G and L-1==0)
			for(D,c)in((L,M),(L+1,B[k+1]-M)):
				if G and D<0:continue
				d=j*c*c
				if d<=b:F[k]=D;J(k-1,(b-d)//a,G and D==0)
			F[k]=0;return
		q=(I*m[k]>>64)+1;e=h(q);N=n[k];H=(1 if k==0 else 0)if G else K-N-e+W-1>>32;O=K+N+e>>32
		if k==0:
			for D in A(H,O+1):F[0]=D;Y.append(P(F))
		elif k==1:
			M=O-H+1;R=abs((H<<32)-K)>>13;U=I+(2*M*N*S>>32)+2+937*(O-H)+1-(R*R*X[1]>>64);f=((2*H+1)*W-2*K)*S>>32
			for D in A(H,O+1):
				if U>=0:F[1]=D;J(0,U,G and D==0)
				U-=f;f+=2*S
		else:
			for D in A(H,O+1):
				g=abs((D<<32)-K);R=(g-N if g>N else 0)>>13;i=R*R*X[k]>>64
				if i<=I:F[k]=D;J(k-1,I-i,G and D==0)
		F[k]=0
	J(C-1,j,_A);return Y,Z,B
def b(G,T):
	B=12;C,E=K(G);R=[F(C[A+1],C[A])for A in A(B)];S=[[F(E[D][A],C[A+1])for A in A(B)]for D in A(B)];I=[];D=[0]*B;M=[C[A+1]for A in A(B)];N=[[E[A][C]for A in A(B)]for C in A(B)];J=H.lcm(*(C[A]*C[A+1]for A in A(B)));O=[J//(C[A]*C[A+1])for A in A(B)];Q=H.isqrt
	def L(k,rem):
		C=M[k];F=O[k];E=0;K=N[k]
		for G in A(k+1,B):E+=K[G]*D[G]
		H=Q(rem//F)
		for J in A((-E-H+C-1)//C,(-E+H)//C+1):
			D[k]=J
			if k:L(k-1,rem-F*(J*C+E)**2)
			else:I.append(P(D))
		D[k]=0
	L(B-1,T*J);return I
def O(x):
	for A in x:
		if A:return x if A>0 else P(-A for A in x)
	return x
o=[[1/30,1/25,1/28,1.3,C,.8,2.5,1.9,1.5,1.15,.9,3.],[1/20,1/22,1/18,C,.78,2.2,1.7,1.3,C,4.,3.,2.3],[1/40,1/35,1/30,.9,1.6,1.25,.95,.75,1.8,1.4,1.05,2.6],[1/12,1/15,1/10,2.9,2.2,1.7,1.3,C,.76,.6,.5,.45],[1/60,1/50,1/45,1.01,.76,.6,.5,1.2,.9,3.5,2.6,2.]]
def main(runs=16,seed=7):
	c=time.time();P=random.Random(seed);B=dict(runs=0,ref_points=0,exact_levels=0,exact_nodes=0,missing=0,extra=0,zero_or_dup=0,max_over=-C,ctrl_runs_over_0024=0,ctrl_max_over=-C)
	for d in A(runs):e=o[d%D(o)];F=P.randrange(1<<23,1<<25);M=[I(1,H.isqrt(int(A*F)))for A in e];W=[[M[B]if A==B else P.randint(-(M[A]//2),M[A]//2)if A<B else 0 for A in A(12)]for B in A(12)];K=[[E(W[B][A]*W[C][A]for A in A(12))for C in A(12)]for B in A(12)];N=G(O(A)for A in b(K,F)if any(A));J,f,X=k(K,F,_A);Y=G(J);g=H.sumprod;Z=lambda x:E(x[A]*g(K[A],x)for A in A(12));B['runs']+=1;B['ref_points']+=D(N);B[Q]+=f[Q];B[R]+=E(X[A+1]>=F*X[A]for A in A(3,12));B[S]+=D(N-G(O(A)for A in Y));B['extra']+=D(G(O(A)for A in Y)-N);B[T]+=E(not any(A)for A in J)+D(J)-D(G(O(A)for A in J));B[L]=I(B[L],I((Z(A)/F-1 for A in J),default=-C));h,i,i=k(K,F,_B);a=I((Z(A)/F-1 for A in h),default=-C);B[V]+=a>.0024;B[U]=I(B[U],a)
	B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[V]>0;B['seconds']=round(time.time()-c,3);return B
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
def Jh(desc_data,rmax=117):import descent_bn254_v6 as A;return A.Jh(desc_data,rmax)
def Kr(M,DESC,seed=20261210,which='core'):
	BQ='kernels_w11_s4.s';u=None;v=which;X='f';S='g';L=DESC;F=.0;BR=time.time();import v20_lat_b2 as Y,fd_bounds as BS,desc_w2 as J;from pathlib import Path as AQ;B,U,e,A6,f,k,Am,An=round,H.sumprod,H.sqrt,H.log,H.ceil,Y._N,Y.Ic,Y.Y;Ao=random.Random(seed);Ap=M.load_data();Aq=M.It();w={int(A):B for(A,B)in Ap['descent']['cells'].items()};BT=M._a(Ap['t4_geom'])[0];BU=[[int(B==A)for A in A(6)]for B in A(6)];x=bool(J.DESC_WF_FP_ON);A7=(((((((J._8_w18(str(AQ(__file__).resolve().parent/BQ))if J.W18_S4_DAG_ON else J._8_w17(str(AQ(__file__).resolve().parent/BQ)))if J.W17_S4_POLX3_ON else J._8_w16(str(AQ(__file__).resolve().parent/BQ)))if J.W16_S4_2Z16_ON else J._8_w15(str(AQ(__file__).resolve().parent/BQ)))if J.W15_S4_POLX_ON else J._8_w13(str(AQ(__file__).resolve().parent/BQ)))if J.W13_S4_ON else J._8_w12(str(AQ(__file__).resolve().parent/BQ)))if J.W12_S4_ON else J._8_w11(str(AQ(__file__).resolve().parent/BQ)))if J.W11_S4_DAG_ON else J._8(str(AQ(__file__).resolve().parent/'kernels_desc.s')))if x else u;A8,BV,BW=(A7['fp_enter'],A7['fp_rej'],A7['k0_brk'])if x else(Y.Mt,Y.Mt,0);BX,N=Y.AE,J.J2(L);BY=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25);A9,AA,BZ=105e5,(((J.MN_W16 if J.W16_S4_2Z16_ON and J.W15_S4_POLX_ON else J.MN_W12)if J.W12_S4_ON else J.MN_W11)if J.W11_S4_DAG_ON else J.MN if J.W4_DESC_W4_ON else J.NH)if x else 9.,(1<<64)-1;Ba=[H.pi**(A/2.)/H.gamma(A/2.+1.)for A in A(13)];AR=lambda B:L._d(B,BU,1,1,_B,9,32,BY[1:])
	def Ar(q,s,r):
		D=pow(3,-1,q);B=[1]
		for F in A(5):B.append(B[-1]*s%q)
		C=[E(M._w[C][A]*B[A]for A in A(6))*D%q for C in A(6)];return C+[-r*A%q for A in C]
	def AB(q,s,r):B=Ar(q,s,r);D=pow(B[0],-1,q);E=q>>1;C=[[q if A==0 else 0 for A in A(12)]]+[[-B[C]*D%q-(q if-B[C]*D%q>E else 0)if A==0 else int(A==C)for A in A(12)]for C in A(1,12)];return L._d(C,BT,1,1,_B,11,40,((9,10),))
	As,At,Au=[],[],[]
	for(AC,Bb,Bc,Bd)in Aq['special_q']:
		AS=M.MO(Bb)
		if AS.bit_length()>175:continue
		Au.append(AS.bit_length());(As if AC==X else At).append(AB(AS,M.MO(Bc),M.MO(Bd)))
	Z=[B for A in zip(As,At)for B in A];g=0;AT,Av=M._l,M._y
	def Be(pl,p):
		A=M.JU([0,1],p,pl,p)
		if D(A)<2:A+=[0]*(2-D(A))
		A[1]=(A[1]-1)%p;B=M.K6(A,pl,p);return M._0(B,p)if D(B)>1 else[]
	def Aw(p,sd,uv=M._g):
		C=[]
		for B in An(p):
			if sd==S:
				D=-((uv+1)*k(AT,B,p)+2)%p
				if D:
					A=Am(pow(D,-1,p),p)
					if A>0:C+=(B,A),(B,p-A)
			else:
				for E in Be([k(Av[A],B,p)for A in(0,2,4,6,8)],p):
					A=Am(E,p)
					if A>0:C+=(B,A),(B,p-A)
		return C
	def AD(nb,sd,uv=M._g):
		nonlocal g
		while 1:
			A=Ao.randrange(1<<nb-1,1<<nb)|1
			if not M.LE(A):continue
			D=Aw(A,sd,uv)
			if D:
				B,C=Ao.choice(D)
				if k(M._f,B,A):g+=1
				if sd==S:
					if(((uv+1)*k(AT,B,A)+2)*C*C+1)%A:g+=1
				elif E(k(Av[D],B,A)*pow(C,D,A)for D in(0,2,4,6,8))%A:g+=1
				return A,B,C
	def AU(Bq,p,s_,rp):
		H=Ar(p,s_,rp);E=[U(Bq[A],H)%p for A in A(12)];B=next((A for A in A(12)if E[A]),-1)
		if B<0:return u,u
		I=pow(E[B],-1,p);J=p>>1;C=[]
		for F in A(12):
			D=[0]*12
			if F==B:D[B]=p
			else:D[F]=1;G=-E[F]*I%p;D[B]=G-p if G>J else G
			C.append(D)
		if B:C[0],C[B]=C[B],C[0]
		return C,H
	def AV(Bd,R,p):B=[.5*Ba[A]*R**A*e(Bd[12-A])/p for A in A(13)];return AA+(A8[11]+E(A8[A]*(B[11-A]+2.*B[10-A])for A in A(10))+A8[10]*(B[1]+2.))/(w[R]/p)
	def Ax(Br,R,co=_B):
		G=[[U(Br[B],Br[A])for A in A(12)]for B in A(12)];V=R*R;C,AC=K(G);X=[[(AC[A][B]<<32)//C[B+1]for A in A(B+1,12)]for B in A(12)];o,AD,Ad,AE,Ae=X[0][0],X[0][1],X[0][2:],X[1][0],X[1][1:];w=[min(BZ,(C[A+1]<<64)//(C[A]*V))for A in A(12)];y=[((C[A]*V<<38)+C[A+1]-1)//C[A+1]for A in A(12)];F=[0]*12
		for B in A(11,-1,-1):F[B]=H.isqrt((C[B]*V+C[B+1]-1)//C[B+1])+1+E((F[A]+1)//2 for A in A(B+1,12))
		z=[E(F[A]for A in A(B+1,12))+1 for B in A(12)];e=(C[2]<<38)//(C[1]*V);AF=2*e;A0=[C[A+1]>=V*C[A]for A in A(12)];AG,Af,A1,A2,AH,Ag,AI,Ah=y[0],y[1],z[0],z[1],w[1],w[2],A0[0],A0[1];AJ,Ai=W-1-A1,W-1-A2;D,f,g=[0]*12,[0]*12,[0]*12;p=L=M=q=A3=0;r=[];A4=1<<40;AK=A4-1;s=int.bit_length;I=BX;A5=[I[64-A<<11:65-A<<11]for A in A(65)]
		def t(lv,rm,az):
			K=az;N=rm;B=lv;nonlocal p,L,M,q,A3;f[B]+=1;c=-U(X[B],D[B+1:])if B<11 else 0
			if A0[B]:
				p+=1;Aj=E(AC[A][B]*D[A]for A in A(B+1,12));AL=V*C[B]*C[B+1];AM=N*AL;u,A6=divmod(-Aj,C[B+1]);AN=int(B==0)
				def AO(dv,nr):
					nonlocal L;D[B]=dv
					if B:t(B-1,nr,K and dv==0)
					else:
						L+=1
						if co:r.append(P(D))
				if A6==0 and N==j and C[B+1]==V*C[B]and(not K or u-1>=AN):AO(u-1,0)
				for(AP,v)in((u,A6),(u+1,C[B+1]-A6)):
					if(not K or AP>=AN)and j*v*v<=AM:AO(AP,(AM-j*v*v)//AL)
				D[B]=0;return
			A7=(N*y[B]>>64)+1
			if A7<1 or A7>=A4:M+=1;return
			A8=A7-1;h=s(A8);AQ=A5[h][A8>>h-11 if h>=11 else A8<<11-h if h else 0];Y=z[B];F=int(B==0)if K else c-Y-AQ+W-1>>32;O=c+Y+AQ>>32
			if F>O:return
			if B==0:
				L+=O-F+1
				if co:
					for G in A(F,O+1):D[0]=G;r.append(P(D))
			elif B==1:
				Z=O-F+1
				if Z>937:M+=1
				Q=abs((F<<32)-c)>>13;R=N+(2*Z*Y*e>>32)+2+937*(O-F)+1-(Q*Q*AH>>64);d=((2*F+1)*W-2*c)*e>>32;a=-U(X[0][1:],D[2:])-o*F
				for G in A(F,O+1):
					if R>=0:
						if AI:D[1]=G;t(0,R,K and G==0)
						else:
							f[0]+=1;J=R*AG>>64
							if J>=AK:M+=1
							else:
								H=s(J);i=A5[H][J>>H-11 if H>=11 else J<<11-H if H else 0];I=1 if K and G==0 else a+AJ-i>>32;b=a+A1+i>>32
								if I<=b:
									S=b-I+1;L+=S
									if S>128:q+=S-1>>7
									if co:
										D[1]=G
										for Ak in A(I,b+1):D[0]=Ak;r.append(P(D))
					else:g[0]+=1
					R-=d;d+=AF;a-=o
			elif B==2 and not Ah and not AI and not co:
				AR=D[3:];k=-U(Ae,AR)-AE*F;AS=-U(Ad,AR)-AD*F;AT=AU=AV=A9=AW=0;AX=A;AY=A5
				for G in AX(F,O+1):
					T=(G<<32)-c
					if T<0:T=-T
					l=(T-Y if T>Y else 0)>>13;m=l*l*Ag>>64
					if m<=N:
						AZ=N-m;AT+=1;AA=(AZ*Af>>64)+1
						if AA<1 or AA>=A4:M+=1
						else:
							AB=AA-1;n=s(AB);Aa=AY[n][AB>>n-11 if n>=11 else AB<<11-n if n else 0];Ab=K and G==0;I=0 if Ab else k+Ai-Aa>>32;b=k+A2+Aa>>32
							if I<=b:
								Z=b-I+1
								if Z>937:M+=1
								Q=(I<<32)-k
								if Q<0:Q=-Q
								R=AZ+(2*Z*A2*e>>32)+2+937*(b-I)+1-((Q>>13)*(Q>>13)*AH>>64);d=((2*I+1)*W-2*k)*e>>32;a=AS-o*I
								for Ac in AX(Z):
									if R>=0:
										AV+=1;J=R*AG>>64
										if J>=AK:M+=1
										else:
											H=s(J);i=AY[H][J>>H-11 if H>=11 else J<<11-H if H else 0];S=(a+A1+i>>32)-(1 if Ab and I+Ac==0 else a+AJ-i>>32)+1
											if S>0:
												AW+=S
												if S>128:q+=S-1>>7
									else:
										if d>=0:
											if x:A3+=1
											else:A9+=Z-Ac
											break
										A9+=1
									R-=d;d+=AF;a-=o
					else:AU+=1
					k-=AE;AS-=AD
				f[1]+=AT;g[1]+=AU;f[0]+=AV;g[0]+=A9;L+=AW
			else:
				Al=w[B]
				for G in A(F,O+1):
					T=abs((G<<32)-c);l=(T-Y if T>Y else 0)>>13;m=l*l*Al>>64
					if m<=N:D[B]=G;t(B-1,N-m,K and G==0)
					else:g[B-1]+=1
			D[B]=0
		t(11,j,_A);return E(A8[A]*f[A]+BV[A]*g[A]for A in A(12))+BW*A3+1960*p+18*q+AA*L,L,p,M,r,G,C
	def y(Bq,R,nb,sd,uv=M._g):A,D,E=AD(nb,sd,uv);G=AR(AU(Bq,A,D,E)[0]);B,H,J,K,L,L,M=Ax(G,R);C=w[R]/A;return I(F,B-A9)/C,B,H,C,J,K,B/C/AV(M,R,A)
	def Ay(st,bi=0):
		U,G,L,M,V,W,N,Y,O=[],[],9.,F,0,0,F,{},F
		for(P,Q,H)in st:
			K,a,b,c=[],[],F,F
			for h in A(H):d,m,i,j,k,l,g=y(Z[bi%D(Z)],P,Q,X if h%2==0 else S);bi+=1;K.append(d);G.append(d);b+=i;c+=j;V+=l;W+=k;a.append(g);N=I(N,g)
			J=E(K)/H;O=I(O,J);C=e(E((A-J)**2 for A in K)/(H-1)/H)if H>1 else F;R=b/c;L=min(L,R);M=I(M,R);Y[P,Q]=J,C*C;U.append(dict(R=P,b=Q,n=H,h_over_eh=B(R,4),mean=B(J,2),se=B(C,2),ub2_95=f((J+2.*C)*1e2)/1e2,ub3=f((J+3.*C)*1e2)/1e2,max=B(I(K),2),act_over_vol_max=B(I(a),3)))
		T=E(G)/D(G);C=e(E((A-T)**2 for A in G)/(D(G)-1)/D(G));return U,G,T,C,f((T+3.*C)*1e2)/1e2,O,L,M,V,W,N,Y,bi
	AE=15450000+A9<=L.PAIR_SETUP and(not x or A7['ok']);AW=(5.371 if J.W4_DESC_W4_ON else 8.272)<=AA;AX=D(Z)==20 and I(Au)<=175;Az=lambda ok,er,ex,pk,mu,s2,u3,mr,av,mn,mx,rg_,**A:dict(ok=ok,which=v,seed=seed,pair_setup_budget=int(L.PAIR_SETUP),peak_pooled_mean=B(mu,2),peak_pooled_se=B(s2,2),max_regime_mean=B(mr,2),max_act_over_vol=B(av,3),hit_density_min_max=[B(mn,4),B(mx,4)],regimes=rg_,seconds=B(time.time()-BR,3),**A)
	def A_(bi,hi_,lm=u,dn=0):
		R={}
		for C in A(25,hi_):
			R[C]=[]
			for o in A(2):p=Z[bi%D(Z)];bi+=1;h,q,r=AD(C,X if o%2==0 else S);i=AR(AU(p,h,q,r)[0]);s,T=K([[U(i[B],i[A])for A in A(12)]for B in A(12)]);R[C].append((h,s))
		Y=[];P=a=F
		for G in(35,45,58,68,80,95,104):
			T,J,T,T,T=BS.Js(G,59.,w[G],N,L.SCAN,L.ZERO,L.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.Jf,M.Il,L.DA);b=I(A for A in A(J+1,hi_)if G/2.**((A-.5)/12.)>=3.65)if dn else 59;t=A6(b/J);V=j=c=k=F
			for C in A(J+1,b+1):
				H=A6(C/(C-1.))/t;Q=[I(F,AV(B,G,A)-A9/(w[G]/A))for(A,B)in R[C]];O=E(Q)/2.;W=E((A-O)**2 for A in Q)/2.;V+=H*O;j+=H*H*W
				if not dn:u,v=lm.get((G,C),(O,W));c+=H*u;k+=H*H*v
			d=f((V+3.*e(j))*1e2)/1e2;P=I(P,d)
			if dn:Y.append(dict(R=G,p1=J,b_hi=b,dense_geom_mean=B(V,2),dense_geom_ub3=d))
			if not dn:
				for g in(56,57,58):
					if g>J:
						x=A6(g/J);l=m=F
						for C in A(J+1,g+1):H=A6(C/(C-1.))/x;Q=[I(F,AV(B,G,A)-A9/(w[G]/A))for(A,B)in R[C]];O=E(Q)/2.;W=E((A-O)**2 for A in Q)/2.;l+=H*O;m+=H*H*W
						P=I(P,f((l+3.*e(m))*1e2)/1e2)
				n=f((c+3.*e(k))*1e2)/1e2;a=I(a,n);Y.append(dict(R=G,p1=J,geom_mean=B(V,2),geom_ub3=d,hybrid_mean=B(c,2),hybrid_ub3=n))
		return P,a,Y
	if v in('peak','hi','dense'):
		Bf=((35,41,2),(35,42,4),(45,46,4),(58,50,2),(58,51,4))if v=='peak'else((68,53,4),(68,54,4),(80,56,4),(104,59,2))if v=='hi'else((45,44,3),(68,51,3));AF,AY,B0,z,A0,l,m,n,Q,a,o,C,A1=Ay(Bf);B1=f((B0+2.*z)*1e2)/1e2;B2={}
		if v=='dense':
			for A2 in AF:A2['rho']=B(A2['R']/2.**((A2['b']-.5)/12.),2)
			B3,C,Bg=A_(A1,56,u,1);B2=dict(peak_pooled_ub2_95=B1,max_dense_geom_ub3=B3,dense_mertens_by_R=Bg);AG=bool(AE and AW and AX and g==0 and Q==0 and l<=N and B1<=N and B3<=N and o<.9 and .99<=m and n<=1.01)
		else:AG=bool(AE and AW and AX and g==0 and Q==0 and l<=N and A0<=N and o<.9 and .99<=m and n<=1.01)
		return Az(AG,Q,a,AY,B0,z,A0,l,o,m,n,AF,**B2)
	AZ=Aa=B4=B5=Ab=AH=0;AI=-1.;B6=lambda v:next((A>0 for A in v if A),_A)
	def Bh(b6):
		if not any(b6):return 0
		A=B6(b6);B=b6 if A else P(-A for A in b6);return 1+E((B+104)*210**A for(A,B)in enumerate(B))<<1|(0 if A else 1)
	def B7(u):
		A,D=P(u[:6]),P(u[6:]);B=Bh(D)
		if not any(A):return A,B>>1 if B>=2 else 0
		if B6(A):return A,0 if B<2 else B
		C=B^1;return P(-A for A in A),0 if C<2 else C
	for(p,(R,q))in enumerate(((4,26),(5,18),(6,22),(7,24),(8,27))):
		AJ=Z[p];B8,Bi,Bj=AD(q,X if p%2==0 else S);Bk,Bl=AU(AJ,B8,Bi,Bj);B9=AR(Bk);C,C9,c,V,BA,Bm,C=Ax(B9,R,_A);B5+=V;AH+=c;BB=G(O(A)for A in b(Bm,R*R)if any(A));Bn=G(O(A)for A in BA);AZ+=D(BB-Bn);B4+=D(BB)
		for h in BA:
			A3=[E(h[A]*B9[A][B]for A in A(12))for B in A(12)];Bo=[E(A3[A]*AJ[A][B]for A in A(12))for B in A(12)]
			if U(Bo,Bl)%B8:Aa+=1
			if B7(A3)!=B7([-A for A in A3]):Ab+=1
			AI=I(AI,U(A3,A3)/(R*R)-1.)
	AF,AY,Bp,Bq,A0,l,m,n,Q,a,o,BC,A1=Ay(((35,43,4),(58,52,4),(80,57,4)));Q+=B5;a+=AH;BD=[];AK=F;Ac=0
	for(R,q,r)in((25,59,4),(35,59,6),(35,46,2),(58,54,2),(80,59,2)):
		Ad,Ae,BE=[],0,F
		for Br in A(r):h,Bs,C,C,c,V,C=y(Z[A1%D(Z)],R,q,X if Br%2==0 else S);A1+=1;Ad.append(h);Q+=V;Ae+=c;a+=c;BE=I(BE,Bs)
		AL=E(Ad)/r;z=e(E((A-AL)**2 for A in Ad)/(r-1)/r)if r>1 else F;AK=I(AK,AL)
		if q==59 and R<=35:Ac+=Ae
		if R>=35:BC[R,q]=AL,z*z
		BD.append(dict(R=R,b=q,n=r,exact_nodes=Ae,mean=B(AL,2)))
	import boot_dp as AM;Af=AM.ctx(5);s,AN,V,Bt,Bu,Bv,Ag=16.,47.5,91,13,96,2,74.;AO=(AN-s)/Bu;Bw=s+Bv*AO;BF=s+V*AO;Bx=[(s+L.JC*AO,B(L.Jo/132e1*Ag,2)),(s+L.KF*AO,B(L.Jy/132e1*Ag,2))];By=M._j(1<<14);Bz=random.Random(20261211+seed%997);t=[]
	for C in A(800):
		i=AM.Kf(Af,Bz.randrange(1,Af['r']))[0]
		if I(abs(A)for A in i[:6]).bit_length()>=128 or I(abs(A)for A in i[6:]).bit_length()>=160:continue
		BG=AM.ng(Af,i)
		if not BG or not M._b(i[:6],i[6:]):continue
		A4,d=BG,[]
		for A5 in By:
			if A5*A5>A4:break
			while A4%A5==0:d.append(A5);A4//=A5
		B_,A2=AM._fs(A4,int(2.**AN))if A4>1 else(_A,[])
		if not B_:continue
		d+=A2
		if any(A>2.**AN for A in d)or H.prod(A for A in d if A>2.**Bw)>2.**Ag or any(H.prod(A for A in d if A>2.**B)>2.**A for(B,A)in Bx)or E(1 for A in d if 2.**s<A<=2.**BF)>Bt or E(1 for A in d if 2.**BF<A<=2.**AN)>1:continue
		for T in sorted(G(d),reverse=_A):
			if T.bit_length()<22:continue
			for AP in An(T):
				BH,BI=Y.DY(i[:6],AP,T),Y.DY(i[6:],AP,T)
				if BH and BI:
					Ah=BH*pow(BI,-1,T)%T
					if((6*k(AT,AP,T)+2)*Ah*Ah+1)%T==0:t.append((T.bit_length(),AB(T,AP,Ah)));break
			if D(t)>=4:break
		if D(t)>=4:break
	Ai,Aj,Ak=[],[],[]
	for(p,(C0,AJ))in enumerate(t):AC=X if p%2==0 else S;h,C,C,C,c,V,C=y(AJ,58,52,AC,5);Ai.append(h);Q+=V;a+=c;C1,C2,C3=AD(C0,S,5);C4,C,C,C,C5,C6,C=y(AB(C1,C2,C3),58,52,AC,5);Aj.append(C4);Q+=C6;a+=C5
	BJ=[(A[B],A[B+1])for A in Aq['deg8_campaign']['live_d2']for B in(1,4)]
	for(p,(C7,BK))in enumerate(BJ):BL=Aw(BK,S if C7==0 else X,5)[0];h,C,C,C,c,V,C=y(AB(BK,BL[0],BL[1]),58,52,X if p%2==0 else S,5);Ak.append(h);Q+=V;a+=c
	Al=E(Ai)/I(1,D(Ai));BM=E(Aj)/I(1,D(Aj));BN=E(Ak)/I(1,D(Ak));BO,BP,C8=A_(A1,60,BC,0);AG=bool(AZ==0 and Aa==0 and Ab==0 and g==0 and Q==0 and AI<=.0024 and AH>0 and Ac>0 and AE and AW and AX and l<=N and A0<=N and o<.9 and BO<=N and BP<=N and AK<=1e1 and D(t)==4 and Al<=N and BN<=N and .99<=m and n<=1.01);return Az(AG,Q,a,AY,Bp,Bq,A0,l,o,m,n,AF,lll_stages=13,lll_delta='23/25',pair_setup_wc_ir=15450000,pair_setup_ok=AE,leaf_ir=AA,leaf_emit9_drain_neg_ir=8.272,small_ball_ref_pts=B4,small_ball_exact_nodes=AH,exact_nodes_59b=Ac,missed_true_hits=AZ,pullback_equiv_errs=Aa,antipodal_canon_errs=Ab,small_ball_max_over=B(AI,6),max_mertens_geom_ub3=BO,max_mertens_hybrid_ub3=BP,max_sparse_mean=B(AK,2),u5_post_sel_boot_bits=[A[0]for A in t],u5_post_sel_boot_mean=B(Al,2),u5_post_sel_ctrl_mean=B(BM,2),u5_post_sel_boot_over_ctrl=B(Al/I(1e-09,BM),3),u5_post_sel_d2_primes=[A[1]for A in BJ],u5_post_sel_d2_mean=B(BN,2),mertens_band2_by_R=C8,sparse_regimes=BD)
_hD='files';_hAD=dict;_hAO=list;_hAF=sorted;_hw=int;_hl=True;_hAG=False;_he=all;_hj=None;_hQ=enumerate;_hI=pow;_hG=sum;_hC=len;_hA=range;import json as _hjson,math as _hAJ,random as _hrandom,sys as _hsys;from pathlib import Path as _hPath;_hB=_hPath(__file__).resolve().parent;_hH=_hB/_hD if(_hB/_hD).is_dir()else _hB
for _hF in(str(_hH),str(_hB)):
	if _hF not in _hsys.path:_hsys.path.insert(0,_hF)
import verify_bn254_v6 as _ht;_hO=1000033;_hS=next(A for B in _hA(2,50)for A in[_hI(B,(_hO-1)//6,_hO)]if(A*A-A+1)%_hO==0)
def _hU(v,chi=_hS,q=_hO):return(v[0]+v[1]*chi)%q
def _hv(rows,ncols,q):
	F=ncols;B=[A[:]for A in rows];J=_hC(B);K=[];D=0
	for E in _hA(F):
		L=next((A for A in _hA(D,J)if B[A][E]),_hj)
		if L is _hj:continue
		B[D],B[L]=B[L],B[D];T=_hI(B[D][E],q-2,q);M=[A*T%q for A in B[D]];B[D]=M
		for G in _hA(J):
			if G!=D and B[G][E]:
				U=B[G][E];P=B[G]
				for H in _hA(E,F):
					if M[H]:P[H]=(P[H]-U*M[H])%q
		K.append(E);D+=1
		if D==J:break
	V=set(K);W=[A for A in _hA(F)if A not in V];R=[]
	for N in W:
		O=[0]*F;O[N]=1
		for(S,X)in _hQ(K):
			if B[S][N]:O[X]=-B[S][N]%q
		R.append(O)
	return D,R
def _ho(rows,q):
	A=rows
	if not A:return 0
	return _hv(A,_hC(A[0]),q)[0]
def _hJ(seed=1,m_blk=10,n_blk=8):
	M=m_blk;K=n_blk;N,B,k=1187,593,534;AC=B*B;m=[3,1,-7,0,1];u=[-1,-6,-2,1];E=5
	def n(c,x,mod):
		A=0
		for B in reversed(c):A=(A*x+B)%mod
		return A
	assert n(m,k,N)==0 and n(u,k,N)==0
	def Ag(a,b,mod_p,q):
		G=mod_p;E=_hC(G)-1;B=[0]*(_hC(a)+_hC(b)-1)
		for(H,I)in _hQ(a):
			if I:
				for(D,K)in _hQ(b):B[H+D]=(B[H+D]+I*K)%q
		for F in _hA(_hC(B)-1,E-1,-1):
			J=B[F]
			if J:
				for D in _hA(E):B[F-E+D]=(B[F-E+D]-J*G[D])%q
		return B[:E]
	def BJ(base,exp,mod_p,q):
		D=mod_p;F=_hC(D)-1;E=[1]+[0]*(F-1);A=[A%q for A in base]+[0]*(F-_hC(base));B=exp
		while B:
			if B&1:E=Ag(E,A,D,q)
			B>>=1
			if B:A=Ag(A,A,D,q)
		return E
	def Ah(c,q):
		for B in _hA(q):
			if n(c,B,q)==0:
				if _hG(A*c[A]*_hI(B,A-1,q)for A in _hA(1,_hC(c)))%q==0:return _hAG
		return _hl
	AP,BK=B*B-1,B-1
	def AE(a,b,poly_lo,eps):A=BJ([a%AC,-b%AC],eps,poly_lo,AC);A[0]=(A[0]-1)%AC;assert _he(A%B==0 for A in A);return[A//B%B for A in A]
	Ai=229;BL=[B for B in _hA(2,Ai+1)if _he(B%A for A in _hA(2,_hw(B**.5)+1))];x,y={},{}
	for S in BL:
		if Ah(m,S):
			for f in _hA(S):
				if n(m,f,S)==0:x[S,f]=_hC(x)
		if Ah(u,S):
			for f in _hA(S):
				if n(u,f,S)==0:y[S,f]=_hC(y)
	BM=_hAF({A for(A,B)in x});BN=_hAF({A for(A,B)in y})
	def Aj(val,plist):
		A=abs(val)
		if A==0:return
		C={}
		for B in plist:
			if A%B==0:
				D=0
				while A%B==0:A//=B;D+=1
				C[B]=D
				if A==1:return C
		return C if A==1 else _hj
	def BO(fb_d,poly_lo):
		F=poly_lo;H=[]
		for(B,J)in fb_d:
			K=_hw(round(_hAJ.log2(B)*4));H.append((B,J,K));D,E=B*B,J
			while D<=128:L=n(F,E,D);M=_hG(A*F[A]*_hI(E,A-1,B)for A in _hA(1,_hC(F)))%B;E=(E-L*_hI(M,-1,B))%D;H.append((D,E,K));D*=B
		return H
	BP=BO(y,u);O=[]
	for F in _hA(1,500):
		AQ,BQ=-_hw(3.2*F)-10,_hw(4.2*F)+10;AR=BQ-AQ+1;z=bytearray(AR)
		for(S,f,BR)in BP:
			BS=(F*f-AQ)%S
			for A0 in _hA(BS,AR,S):Ak=z[A0]+BR;z[A0]=Ak if Ak<255 else 255
		BT=0 if F<=20 else max(0,_hw(12.*_hAJ.log2(F))-20)
		for A0 in _hA(AR):
			if z[A0]<BT:continue
			H=AQ+A0
			if H==0 or _hAJ.gcd(abs(H),F)!=1 or(H-F*k)%N==0:continue
			Al=Aj(H*H*H-2*H*H*F-6*H*F*F-F*F*F,BN)
			if Al is _hj:continue
			Am=Aj(H**4-7*H*H*F*F+H*F**3+3*F**4,BM)
			if Am is _hj:continue
			A1={x[A,H*_hI(F,-1,A)%A]:B for(A,B)in Am.items()};AH={y[A,H*_hI(F,-1,A)%A]:B for(A,B)in Al.items()};O.append((H,F,A1,AH))
	A2=_hC(x);T=_hAO(_hA(_hC(O)))
	while _hl:
		p={}
		for P in T:
			for J in O[P][2]:p[J]=p.get(J,0)+1
			for J in O[P][3]:p[A2+J]=p.get(A2+J,0)+1
		An=[A for A in T if _he(p[A]>=2 for A in O[A][2])and _he(p[A2+A]>=2 for A in O[A][3])]
		if _hC(An)==_hC(T):break
		T=An
	Ao=_hAF({B for A in T for B in O[A][2]}|{A2+B for A in T for B in O[A][3]});AI={B:A for(A,B)in _hQ(Ao)};D=_hC(Ao);U=_hC(T);q=_hrandom.Random(2026+seed);AS=[[q.randrange(B)for A in _hA(4)]for C in _hA(3)];BU=[[q.randrange(B)for A in _hA(3)]for C in _hA(2)];g=[[0]*D for A in _hA(U)];r=[[0]*U for A in _hA(E)]
	Q0=q.randrange
	for(L,P)in _hQ(T):
		H,F,A1,AH=O[P]
		for(J,X)in A1.items():g[L][AI[J]]=X%B
		for(J,X)in AH.items():g[L][AI[A2+J]]=-X%B
		AT=AE(H,F,m,AP);z=AE(H,F,u,BK)
		for V in _hA(3):r[V][L]=_hG(AS[V][A]*AT[A]for A in _hA(4))%B
		for V in _hA(2):r[3+V][L]=_hG(BU[V][A]*z[A]for A in _hA(3))%B
	BV,_=_hv(g,D,B);Ap=[g[B]+[r[A][B]for A in _hA(E)]for B in _hA(U)];BW,BX=_hv(Ap,D+E,B);BY=[g[B]+[r[A][B]for A in _hA(E-1)]for B in _hA(U)];_,BZ=_hv(BY,D+E-1,B);Aq=[Q0(1,B)for A in _hA(U)];AK=_hAJ.sumprod;Ba=[[g[A][B]for A in _hA(U)]for B in _hA(D)]
	def Ar(xv):return[AK(A,xv)%B for A in g]
	def As(wv):return[AK(A,wv)%B for A in Ba]
	def AU(xv):C=Ar(xv);return As([Aq[A]*C[A]%B for A in _hA(U)])
	AV=[[0]*D for A in _hA(D)]
	for At in _hA(D):
		Bb=AU([1 if A==At else 0 for A in _hA(D)])
		for b in _hA(D):AV[b][At]=Bb[b]
	Bc=[[AV[A][B]for A in _hA(D)]for B in _hA(D)];Bd=_ho(AV,B);Be=[As([Aq[A]*r[C][A]%B for A in _hA(U)])for C in _hA(E)];Y=-(-D//K)+1+-(-D//(128*K));X=-(-D//M)+1+-(-D//(128*M));Au=[[Q0(B)for A in _hA(D)]for C in _hA(K-E)];Bf=Be+[AU(A)for A in Au];s=[Bf]
	for _ in _hA(Y+X-1):s.append([AU(A)for A in s[-1]])
	Bg=_hAO(s[0][E:])+[B for A in _hA(1,Y+1)for B in s[A]];Bh=_ho(Bg,B);Av=_hAO(_hA(D));q.shuffle(Av);Aw=[[]for A in _hA(M)]
	for(b,Bi)in _hQ(Av):Aw[b%M].append(Bi)
	Ax=[[Q0(1,B)if A in set(C)else 0 for A in _hA(D)]for C in Aw];Ay=[];AW=[A[:]for A in Ax]
	for _ in _hA(X):Ay.extend(AW);AW=[[AK(A,C)%B for C in Bc]for A in AW]
	Bj=_ho(Ay,B);Az=[[[AK(Ax[D],s[C][A])%B for A in _hA(K)]for D in _hA(M)]for C in _hA(Y+X)];AX=[]
	for L in _hA(X):
		for Bk in _hA(M):
			c=[]
			for W in _hA(Y+1):c.extend(Az[L+W][Bk])
			AX.append(c)
	C1,_=_hv(AX,(Y+1)*K,B);A3=Y+X;d=K+M;h=[[[1 if A==B else 0]for A in _hA(d)]for B in _hA(d)];Z=[[[0]*A3 for A in _hA(M)]for B in _hA(d)]
	for J in _hA(A3):
		for L in _hA(M):
			for W in _hA(K):Z[W][L][J]=Az[J][L][W]%B
	for L in _hA(M):Z[K+L][L][0]=-1%B
	A4=[0]*K+[1]*M
	for J in _hA(A3):
		for L in _hA(M):
			AY=[A for A in _hA(d)if Z[A][L][J]]
			if not AY:continue
			a=min(AY,key=lambda c:(A4[c],c));Bl=_hI(Z[a][L][J],-1,B)
			for R in AY:
				if R==a:continue
				A_=Z[R][L][J]*Bl%B
				for P in _hA(M):
					B0,B1=Z[R][P],Z[a][P]
					for AL in _hA(J,A3):
						if B1[AL]:B0[AL]=(B0[AL]-A_*B1[AL])%B
				for c in _hA(d):
					A5,AZ=h[R][c],h[a][c]
					if _hC(A5)<_hC(AZ):A5.extend([0]*(_hC(AZ)-_hC(A5)))
					for(B2,B3)in _hQ(AZ):
						if B3:A5[B2]=(A5[B2]-A_*B3)%B
			for P in _hA(M):Z[a][P]=[0]+Z[a][P][:-1]
			for c in _hA(d):h[a][c]=[0]+h[a][c]
			A4[a]+=1
	Bm=_he(Z[B][C][D]==0 for B in _hA(d)for C in _hA(M)for D in _hA(A3));Bn=[A for A in _hA(d)if A4[A]<=Y];A6=[];A7=[];B4=_hl
	for R in Bn:
		A8=A4[R];B5=[h[R][A][A8]if A8<_hC(h[R][A])else 0 for A in _hA(E)]
		if _ho(A6+[B5],B)>_hC(A6):
			A6.append(B5);A7.append(R)
			if _hC(A7)==E:break
	Aa=[];t=_hj;Ab=0
	if _hC(A7)==E:
		for(AM,R)in _hQ(A7):
			A8=A4[R];A9=[0]*((Y+1)*K)
			for W in _hA(A8+1):
				B6=A8-W
				for B7 in _hA(K):B8=h[R][B7];A9[W*K+B7]=B8[B6]if B6<_hC(B8)else 0
			if not _he(_hG(D[A]*A9[A]for A in _hA(_hC(A9)))%B==0 for D in AX):B4=_hAG
			AA=[0]*D
			for V in _hA(K-E):
				AB=A9[E+V]
				if AB:
					Bo=Au[V]
					for i in _hA(D):AA[i]=(AA[i]+AB*Bo[i])%B
			for W in _hA(1,Y+1):
				Bp=A9[W*K:(W+1)*K];Bq=s[W-1]
				for V in _hA(K):
					AB=Bp[V]
					if AB:
						Br=Bq[V]
						for i in _hA(D):AA[i]=(AA[i]+AB*Br[i])%B
			Aa.append(AA)
		B9=[[0]*E for A in _hA(U)]
		for AM in _hA(E):
			Bs=Ar(Aa[AM])
			for b in _hA(U):B9[b][AM]=(Bs[b]+_hG(r[A][b]*A6[AM][A]for A in _hA(E)))%B
		Ab,BA=_hv(B9,E,B)
		if Ab==E-1 and _hC(BA)==1:
			BB=BA[0];BC=[_hG(Aa[A][C]*BB[A]for A in _hA(E))%B for C in _hA(D)];BD=[_hG(A6[A][C]*BB[A]for A in _hA(E))%B for C in _hA(E)]
			if _he(_hG(Ap[C][A]*(BC[A]if A<D else BD[A-D])for A in _hA(D+E))%B==0 for C in _hA(U)):t=BC+BD
	BE=_hAG;Bt=[];Bu={};Bv=0
	if t is not _hj:
		BF=t[:D];Bw=next(A for A in _hA(2,N)if _hI(A,B,N)==1);Bx={_hI(Bw,A,N):A for A in _hA(B)};By=_hI(2,-1,B);AN=set()
		for P in T:
			H,F,A1,AH=O[P];Bz=_hI((H-F*k)%N,2,N);BG=Bx[Bz]*By%B
			if BG==0:continue
			Bv+=1;AT=AE(H,F,m,AP);B_=(_hG(B*BF[AI[A]]for(A,B)in A1.items())+_hG(t[D+B]*_hG(AS[B][A]*AT[A]for A in _hA(4))for B in _hA(3)))%B;AN.add(B_*_hI(BG,-1,B)%B)
		Bt=_hAF(AN)
		def BH(ri):C,E,F,I=O[ri];H=AE(C,E,m,AP);return(_hG(B*BF[AI[A]]for(A,B)in F.items())+_hG(t[D+B]*_hG(AS[B][A]*H[A]for A in _hA(4))for B in _hA(3)))%B
		Ac,Ad=T[0],T[1];Ae=_hI((O[Ac][0]-O[Ac][1]*k)%N,2,N);Af=_hI((O[Ad][0]-O[Ad][1]*k)%N,2,N);BI=BH(Ad)*_hI(BH(Ac),-1,B)%B;BE=_hC(AN)==1 and 0 not in AN and _hI(Ae,BI,N)==Af;Bu=_hAD(g=Ae,z=Af,g_pow_x_eq_z=_hI(Ae,BI,N)==Af)
	C0=BV==D and BW==D+E-1 and Bd==D and _hC(BX)==1 and _hC(BZ)==0 and Bh==D and Bj==D and Bm and B4 and _hC(A7)==E and Ab==E-1 and t is not _hj and BE;return _hAD(ok=C0,mode='cauchy_binet_gram_bw',p=N,r=B,s_sm=E,B=Ai,N=D,d=Y,e=X)
def _hV(log2U=15,seed=901):
	B,K=_hO,_hS;assert(K*K-K+1)%B==0 and(_hI(K,3,B)+1)%B==0;m=_ht._S(log2U=log2U,seed=seed,W_target=20,check_kernel=_hAG,export_hx=_hl,texc_abs=40,exc_override=.36);N=m['hx_export'];a=N['rec_order'];J={B:A for(A,B)in _hQ(a)};b=N['live_col_set'];c={B:A for(A,B)in _hQ(b)};R,D=_hC(a),_hC(b);d=N['live_rows_full'];F=_hC(d);T=[]
	for(f,(n,p,V))in _hQ(N['recorded_pivots']):
		assert J[n]==f;q=-_hI(_hU(p),-1,B)%B;L,M=[],[]
		for(E,W)in V:
			H=_hU(W)
			if not H:continue
			if E in J:assert J[E]<f;L.append((J[E],H))
			else:M.append((c[E],H))
		T.append((q,L,M))
	X=[]
	for V in d:
		L,M=[],[]
		for(E,W)in V:
			H=_hU(W)
			if not H:continue
			if E in J:L.append((J[E],H))
			else:M.append((c[E],H))
		X.append((L,M))
	def g(xl):
		A=[0]*R
		for(C,(D,E,F))in _hQ(T):A[C]=D*((_hG(C*A[B]for(B,C)in E)+_hG(B*xl[A]for(A,B)in F))%B)%B
		return[(_hG(C*A[B]for(B,C)in C)+_hG(B*xl[A]for(A,B)in D))%B for(C,D)in X]
	def h(wl):
		F=[0]*R;G=[0]*D
		for(K,(L,M))in _hQ(X):
			H=wl[K]
			for(C,E)in L:F[C]=(F[C]+H*E)%B
			for(C,E)in M:G[C]=(G[C]+H*E)%B
		for I in _hA(R-1,-1,-1):
			N,O,P=T[I];J=F[I]*N%B
			for(C,E)in O:F[C]=(F[C]+J*E)%B
			for(C,E)in P:G[C]=(G[C]+J*E)%B
		return G
	P=[g([1 if A==B else 0 for A in _hA(D)])for B in _hA(D)];Y=_hrandom.Random(seed*7919+31);i=[Y.randrange(B)for A in _hA(D)];j=[Y.randrange(B)for A in _hA(F)];r=g(i)==[_hG(P[A][C]*i[A]for A in _hA(D))%B for C in _hA(F)];s=h(j)==[_hG(P[C][A]*j[A]for A in _hA(F))%B for C in _hA(D)];u=[Y.randrange(1,B)for A in _hA(F)];Z=[h([u[A]*P[C][A]%B for A in _hA(F)])for C in _hA(D)];v=_he(Z[B][C]==Z[C][B]for B in _hA(D)for C in _hA(D));w=[[P[A][B]for A in _hA(D)]for B in _hA(F)];x=_ho(w,B);k=_ho(Z,B);y=r and s and v and F>D>0 and x==D and k==D;return _hAD(ok=y,Q=B,chi=K,cauchy_binet_full_rank_ok=k==D)
def JK(log2U=15,seed=901,m=10,n=8,s_sm=5):B=_hJ(seed=seed,m_blk=m,n_blk=n);C=_hV(log2U=log2U,seed=seed);A=bool(B['ok']and C['ok']);return _hAD(checks_ok=A,ok=A,source='unplanted_2sided_5sm_cauchy_binet_gram_bw_F1187_dlp_plus_z6_schur_adj')
