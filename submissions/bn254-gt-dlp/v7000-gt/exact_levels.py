_c=enumerate;_e=dict;_B=False;_A=True;U='ctrl_max_over';V='ctrl_runs_over_0024';T='zero_or_dup';S='missing';R='exact_levels';L='max_over';Q='exact_nodes';P=tuple;G=set;I=max;D=len;C=1.;E=sum;A=range;import math as H,random,json,sys,time;from fractions import Fraction as F;W,j,M=1<<32,1<<38,(1<<64)-1
bQ=H.isqrt;bR=random.Random
def h(e):
	b=e-1
	if b==0:return bQ(1<<52)+1
	a=64-b.bit_length();c=b<<a>>53;d=(c+1<<53-a)-1 if a<=53 else c>>a-53;return bQ(d+1<<52)+1
def K(G):
	E=D(G);F=[1]+[0]*E;H=[[0]*E for A in A(E)]
	for B in A(E):
		for C in A(B+1):
			I=G[B][C]
			for J in A(C):I=(F[J+1]*I-H[B][J]*H[C][J])//F[J]
			if C<B:H[B][C]=I
			else:F[B+1]=I
	return F,H
def k(G,T,r):
	C=12;B,V=K(G);l=[[(V[D][A]<<32)//B[A+1]if D>A else 0 for A in A(C)]for D in A(C)];X=[min(M,(B[A+1]<<64)//(B[A]*T))for A in A(C)];m=[((B[A]*T<<38)+B[A+1]-1)//B[A+1]for A in A(C)];I=[0]*C
	for D in A(C-1,-1,-1):I[D]=bQ((B[D]*T+B[D+1]-1)//B[D+1])+1+E((I[A]+1)//2 for A in A(D+1,C))
	n=[E(I[A]for A in A(B+1,C))+1 for B in A(C)];S=(B[2]<<38)//(B[1]*T);o=[r and B[A+1]>=T*B[A]for A in A(C)];F=[0]*C;Y=[];Z=_e(exact_nodes=0)
	def J(k,I,H):
		b=H;d=I;e=-E(l[A][k]*F[A]for A in A(k+1,C))
		if o[k]:
			Z[Q]+=1;D=E(V[A][k]*F[A]for A in A(k+1,C));s=T*B[k]*B[k+1];t=d*s;f,g=divmod(-D,B[k+1])
			if g==0 and d==j and B[k+1]==T*B[k]and(not b or f-1>=0):F[k]=f-1;J(k-1,0,b and f-1==0)
			for(a,u)in((f,g),(f+1,B[k+1]-g)):
				if b and a<0:continue
				v=j*u*u
				if v<=t:F[k]=a;J(k-1,(t-v)//s,b and a==0)
			F[k]=0;return
		G=(d*m[k]>>64)+1;w=h(G);i=n[k];c=(1 if k==0 else 0)if b else e-i-w+W-1>>32;p=e+i+w>>32
		if k==0:
			for a in A(c,p+1):F[0]=a;Y.append(P(F))
		elif k==1:
			g=p-c+1;q=abs((c<<32)-e)>>13;r=d+(2*g*i*S>>32)+2+937*(p-c)+1-(q*q*X[1]>>64);x=((2*c+1)*W-2*e)*S>>32
			for a in A(c,p+1):
				if r>=0:F[1]=a;J(0,r,b and a==0)
				r-=x;x+=2*S
		else:
			for a in A(c,p+1):
				y=abs((a<<32)-e);q=(y-i if y>i else 0)>>13;z=q*q*X[k]>>64
				if z<=d:F[k]=a;J(k-1,d-z,b and a==0)
		F[k]=0
	J(C-1,j,_A);return Y,Z,B
def b(G,T):
	B=12;C,E=K(G);R=[F(C[A+1],C[A])for A in A(B)];S=[[F(E[D][A],C[A+1])for A in A(B)]for D in A(B)];I=[];D=[0]*B;M=[C[A+1]for A in A(B)];N=[[E[A][C]for A in A(B)]for C in A(B)];J=H.lcm(*(C[A]*C[A+1]for A in A(B)));O=[J//(C[A]*C[A+1])for A in A(B)];Q=bQ
	def L(a,h):
		b=M[a];d=O[a];c=0;i=N[a]
		for e in A(a+1,B):c+=i[e]*D[e]
		f=Q(h//d)
		for g in A((-c-f+b-1)//b,(-c+f)//b+1):
			D[a]=g
			if a:L(a-1,h-d*(g*b+c)**2)
			else:I.append(P(D))
		D[a]=0
	L(B-1,T*J);return I
def O(x):
	for A in x:
		if A:return x if A>0 else P(-A for A in x)
	return x
o=[[1/30,1/25,1/28,1.3,C,.8,2.5,1.9,1.5,1.15,.9,3.],[1/20,1/22,1/18,C,.78,2.2,1.7,1.3,C,4.,3.,2.3],[1/40,1/35,1/30,.9,1.6,1.25,.95,.75,1.8,1.4,1.05,2.6],[1/12,1/15,1/10,2.9,2.2,1.7,1.3,C,.76,.6,.5,.45],[1/60,1/50,1/45,1.01,.76,.6,.5,1.2,.9,3.5,2.6,2.]]
def Jh(a,rmax=117):import descent_bn254_v6 as A;return A.Jh(a,rmax)
def Kr(M,a0,seed=20261210,which='core'):
	BQ='kernels_w11_s4.s';u=None;v=which;X='f';S='g';L=a0;F=.0;BR=time.time();import v20_lat_b2 as Y,fd_bounds as BS,desc_w2 as J;from pathlib import Path as AQ;B,U,e,A6,f,k,Am,An=round,H.sumprod,H.sqrt,H.log,H.ceil,Y._N,Y.Ic,Y.Y;Ao=bR(seed);Ap=M.load_data();Aq=M.It();w={int(A):B for(A,B)in Ap['descent']['cells'].items()};BT=M._a(Ap['t4_geom'])[0];BU=[[int(B==A)for A in A(6)]for B in A(6)];x=1;A7=J.IS(str(AQ(__file__).resolve().parent/BQ));A8,BV,BW=A7['fp_enter'],A7['fp_rej'],A7['k0_brk'];BX,N=Y.AE,J.J2(L);BY=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25);A9,AA,BZ=105e5,J.MV,(1<<64)-1;Ba=[H.pi**(A/2.)/H.gamma(A/2.+1.)for A in A(13)];AR=lambda B:L._d(B,BU,1,1,_B,9,32,BY[1:])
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
	def Be(a,p):
		A=M.JU([0,1],p,a,p)
		if D(A)<2:A+=[0]*(2-D(A))
		A[1]=(A[1]-1)%p;B=M.K6(A,a,p);return M._0(B,p)if D(B)>1 else[]
	def Aw(p,d,e=M._g):
		a=[]
		for B in An(p):
			if d==S:
				b=-((e+1)*k(AT,B,p)+2)%p
				if b:
					A=Am(pow(b,-1,p),p)
					if A>0:a+=(B,A),(B,p-A)
			else:
				for c in Be([k(Av[A],B,p)for A in(0,2,4,6,8)],p):
					A=Am(c,p)
					if A>0:a+=(B,A),(B,p-A)
		return a
	def AD(nb,a,b=M._g):
		nonlocal g
		while 1:
			A=Ao.randrange(1<<nb-1,1<<nb)|1
			if not M.LE(A):continue
			D=Aw(A,a,b)
			if D:
				B,C=Ao.choice(D)
				if k(M._f,B,A):g+=1
				if a==S:
					if(((b+1)*k(AT,B,A)+2)*C*C+1)%A:g+=1
				elif E(k(Av[D],B,A)*pow(C,D,A)for D in(0,2,4,6,8))%A:g+=1
				return A,B,C
	def AU(l,p,i,h):
		g=Ar(p,i,h);d=[U(l[A],g)%p for A in A(12)];a=next((A for A in A(12)if d[A]),-1)
		if a<0:return u,u
		j=pow(d[a],-1,p);k=p>>1;b=[]
		for e in A(12):
			c=[0]*12
			if e==a:c[a]=p
			else:c[e]=1;f=-d[e]*j%p;c[a]=f-p if f>k else f
			b.append(c)
		if a:b[0],b[a]=b[a],b[0]
		return b,g
	def AV(b,R,p):a=[.5*Ba[A]*R**A*e(b[12-A])/p for A in A(13)];return AA+(A8[11]+E(A8[A]*(a[11-A]+2.*a[10-A])for A in A(10))+A8[10]*(a[1]+2.))/(w[R]/p)
	def Ax(Br,R,co=_B):
		G=[[U(Br[B],Br[A])for A in A(12)]for B in A(12)];V=R*R;C,AC=K(G);X=[[(AC[A][B]<<32)//C[B+1]for A in A(B+1,12)]for B in A(12)];o,AD,Ad,AE,Ae=X[0][0],X[0][1],X[0][2:],X[1][0],X[1][1:];w=[min(BZ,(C[A+1]<<64)//(C[A]*V))for A in A(12)];y=[((C[A]*V<<38)+C[A+1]-1)//C[A+1]for A in A(12)];F=[0]*12
		for B in A(11,-1,-1):F[B]=H.isqrt((C[B]*V+C[B+1]-1)//C[B+1])+1+E((F[A]+1)//2 for A in A(B+1,12))
		z=[E(F[A]for A in A(B+1,12))+1 for B in A(12)];e=(C[2]<<38)//(C[1]*V);AF=2*e;A0=[C[A+1]>=V*C[A]for A in A(12)];AG,Af,A1,A2,AH,Ag,AI,Ah=y[0],y[1],z[0],z[1],w[1],w[2],A0[0],A0[1];AJ,Ai=W-1-A1,W-1-A2;D,f,g=[0]*12,[0]*12,[0]*12;p=L=M=q=A3=0;r=[];A4=1<<40;AK=A4-1;s=int.bit_length;I=BX;A5=[I[64-A<<11:65-A<<11]for A in A(65)]
		def t(lv,rm,az):
			K=az;N=rm;B=lv;nonlocal p,L,M,q,A3;f[B]+=1;c=-U(X[B],D[B+1:])if B<11 else 0
			if A0[B]:
				p+=1;Aj=E(AC[A][B]*D[A]for A in A(B+1,12));AL=V*C[B]*C[B+1];AM=N*AL;u,A6=divmod(-Aj,C[B+1]);AN=int(B==0)
				def AO(a,b):
					nonlocal L;D[B]=a
					if B:t(B-1,b,K and a==0)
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
	def y(k,R,nb,l,m=M._g):a,d,e=AD(nb,l,m);f=AR(AU(k,a,d,e)[0]);b,g,h,i,j,j,M=Ax(f,R);c=w[R]/a;return I(F,b-A9)/c,b,g,c,h,i,b/c/AV(M,R,a)
	def Ay(v,c=0):
		m,G,d,g,o,n,h,p,j=[],[],9.,F,0,0,F,{},F
		for(i,k,b)in v:
			K,q,r,s=[],[],F,F
			for w in A(b):t,L,x,z,C,H,u=y(Z[c%D(Z)],i,k,X if w%2==0 else S);c+=1;K.append(t);G.append(t);r+=x;s+=z;o+=H;n+=C;q.append(u);h=I(h,u)
			J=E(K)/b;j=I(j,J);a=e(E((A-J)**2 for A in K)/(b-1)/b)if b>1 else F;l=r/s;d=min(d,l);g=I(g,l);p[i,k]=J,a*a;m.append(_e(R=i,b=k,n=b,h_over_eh=B(l,4),mean=B(J,2),se=B(a,2),ub2_95=f((J+2.*a)*1e2)/1e2,ub3=f((J+3.*a)*1e2)/1e2,max=B(I(K),2),act_over_vol_max=B(I(q),3)))
		T=E(G)/D(G);a=e(E((A-T)**2 for A in G)/(D(G)-1)/D(G));return m,G,T,a,f((T+3.*a)*1e2)/1e2,j,d,g,o,n,h,p,c
	AE=15450000+A9<=L.PAIR_SETUP and A7['ok'];AW=(5.371 if J.MS else 8.272)<=AA;AX=D(Z)==20 and I(Au)<=175;Az=lambda ok,er,ex,pk,mu,s2,u3,mr,av,mn,mx,rg_,**A:_e(ok=ok,which=v,seed=seed,pair_setup_budget=int(L.PAIR_SETUP),peak_pooled_mean=B(mu,2),peak_pooled_se=B(s2,2),max_regime_mean=B(mr,2),max_act_over_vol=B(av,3),hit_density_min_max=[B(mn,4),B(mx,4)],regimes=rg_,seconds=B(time.time()-BR,3),**A)
	def A_(z,J,_b=u,k=0):
		j={}
		for a in A(20,J):
			j[a]=[]
			for W in A(2):Y=Z[z%D(Z)];z+=1;C,_a,P=AD(a,X if W%2==0 else S);t=AR(AU(Y,C,_a,P)[0]);Q,l=K([[U(t[B],t[A])for A in A(12)]for B in A(12)]);j[a].append((C,Q))
		n=[];i=p=F
		for b in(35,45,58,68,80,95,104):
			l,d,l,l,l=BS.Js(b,59.,w[b],N,L.SCAN,L.ZERO,L.BOUND_CELL_Q2_ON,24.,M.Gr,M.Jf,M.Il,L.DA);q=I(A for A in A(d+1,J)if b/2.**((A-.5)/12.)>=3.65)if k else 59;R=A6(q/d);m=G=r=H=F
			for a in A(d+1,q+1):
				c=A6(a/(a-1.))/R;h=[I(F,AV(B,b,A)-A9/(w[b]/A))for(A,B)in j[a]];g=E(h)/2.;o=E((A-g)**2 for A in h)/2.;m+=c*g;G+=c*c*o
				if not k:u,T=_b.get((b,a),(g,o));r+=c*u;H+=c*c*T
			s=f((m+3.*e(G))*1e2)/1e2;i=I(i,s)
			if k:n.append(_e(R=b,p1=d,b_hi=q,dense_geom_mean=B(m,2),dense_geom_ub3=s))
			if not k:
				for v in(56,57,58):
					if v>d:
						V=A6(v/d);O=x=F
						for a in A(d+1,v+1):c=A6(a/(a-1.))/V;h=[I(F,AV(B,b,A)-A9/(w[b]/A))for(A,B)in j[a]];g=E(h)/2.;o=E((A-g)**2 for A in h)/2.;O+=c*g;x+=c*c*o
						i=I(i,f((O+3.*e(x))*1e2)/1e2)
				y=f((r+3.*e(H))*1e2)/1e2;p=I(p,y);n.append(_e(R=b,p1=d,geom_mean=B(m,2),geom_ub3=s,hybrid_mean=B(r,2),hybrid_ub3=y))
		return i,p,n
	if v in('peak','hi','dense'):
		Bf=((35,41,2),(35,42,4),(45,46,4),(58,50,2),(58,51,4))if v=='peak'else((68,53,4),(68,54,4),(80,56,4),(104,59,2))if v=='hi'else((45,44,3),(68,51,3));AF,AY,B0,z,A0,l,m,n,Q,a,o,C,A1=Ay(Bf);B1=f((B0+2.*z)*1e2)/1e2;B2={}
		if v=='dense':
			for A2 in AF:A2['rho']=B(A2['R']/2.**((A2['b']-.5)/12.),2)
			B3,C,Bg=A_(A1,56,u,1);B2=_e(peak_pooled_ub2_95=B1,max_dense_geom_ub3=B3,dense_mertens_by_R=Bg);AG=bool(AE and AW and AX and g==0 and Q==0 and l<=N and B1<=N and B3<=N and o<.9 and.99<=m and n<=1.01)
		else:AG=bool(AE and AW and AX and g==0 and Q==0 and l<=N and A0<=N and o<.9 and .99<=m and n<=1.01)
		return Az(AG,Q,a,AY,B0,z,A0,l,o,m,n,AF,**B2)
	AZ=Aa=B4=B5=Ab=AH=0;AI=-1.;B6=lambda v:next((A>0 for A in v if A),_A)
	def Bh(a):
		if not any(a):return 0
		A=B6(a);B=a if A else P(-A for A in a);return 1+E((B+104)*210**A for(A,B)in _c(B))<<1|(0 if A else 1)
	def B7(u):
		A,D=P(u[:6]),P(u[6:]);B=Bh(D)
		if not any(A):return A,B>>1 if B>=2 else 0
		if B6(A):return A,0 if B<2 else B
		C=B^1;return P(-A for A in A),0 if C<2 else C
	for(p,(R,q))in _c(((4,26),(5,18),(6,22),(7,24),(8,27))):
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
		BD.append(_e(R=R,b=q,n=r,exact_nodes=Ae,mean=B(AL,2)))
	import boot_dp as AM;Af=AM.Hj(5);s,AN,V,Bt,Bu,Bv,Ag=16.,47.5,91,13,96,2,74.;AO=(AN-s)/Bu;Bw=s+Bv*AO;BF=s+V*AO;Bx=[(s+L.JC*AO,B(L.Jo/132e1*Ag,2)),(s+L.KF*AO,B(L.Jy/132e1*Ag,2))];By=M._j(1<<14);Bz=bR(20261211+seed%997);t=[]
	for C in A(800):
		i=AM.Kf(Af,Bz.randrange(1,Af['r']))[0]
		if I(abs(A)for A in i[:6]).bit_length()>=128 or I(abs(A)for A in i[6:]).bit_length()>=160:continue
		BG=AM.ng(Af,i)
		if not BG or not M._b(i[:6],i[6:]):continue
		A4,d=BG,[]
		for A5 in By:
			if A5*A5>A4:break
			while A4%A5==0:d.append(A5);A4//=A5
		B_,A2=AM.KR(A4,int(2.**AN))if A4>1 else(_A,[])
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
	for(p,(C0,AJ))in _c(t):AC=X if p%2==0 else S;h,C,C,C,c,V,C=y(AJ,58,52,AC,5);Ai.append(h);Q+=V;a+=c;C1,C2,C3=AD(C0,S,5);C4,C,C,C,C5,C6,C=y(AB(C1,C2,C3),58,52,AC,5);Aj.append(C4);Q+=C6;a+=C5
	BJ=[(A[B],A[B+1])for A in Aq['deg8_campaign']['live_d2']for B in(1,4)]
	for(p,(C7,BK))in _c(BJ):BL=Aw(BK,S if C7==0 else X,5)[0];h,C,C,C,c,V,C=y(AB(BK,BL[0],BL[1]),58,52,X if p%2==0 else S,5);Ak.append(h);Q+=V;a+=c
	Al=E(Ai)/I(1,D(Ai));BM=E(Aj)/I(1,D(Aj));BN=E(Ak)/I(1,D(Ak));BO,BP,C8=A_(A1,60,BC,0);AG=bool(AZ==0 and Aa==0 and Ab==0 and g==0 and Q==0 and AI<=.0024 and AH>0 and Ac>0 and AE and AW and AX and l<=N and A0<=N and o<.9 and BO<=N and BP<=N and AK<=1e1 and D(t)==4 and Al<=N and BN<=N and.99<=m and n<=1.01);return Az(AG,Q,a,AY,Bp,Bq,A0,l,o,m,n,AF,lll_stages=13,lll_delta='23/25',pair_setup_wc_ir=15450000,pair_setup_ok=AE,leaf_ir=AA,leaf_emit9_drain_neg_ir=8.272,small_ball_ref_pts=B4,small_ball_exact_nodes=AH,exact_nodes_59b=Ac,missed_true_hits=AZ,pullback_equiv_errs=Aa,antipodal_canon_errs=Ab,small_ball_max_over=B(AI,6),max_mertens_geom_ub3=BO,max_mertens_hybrid_ub3=BP,max_sparse_mean=B(AK,2),u5_post_sel_boot_bits=[A[0]for A in t],u5_post_sel_boot_mean=B(Al,2),u5_post_sel_ctrl_mean=B(BM,2),u5_post_sel_boot_over_ctrl=B(Al/I(1e-09,BM),3),u5_post_sel_d2_primes=[A[1]for A in BJ],u5_post_sel_d2_mean=B(BN,2),mertens_band2_by_R=C8,sparse_regimes=BD)
aj='files';a6=_e;aa=list;a7=sorted;ae=int;ag=True;a5=False;a8=all;a9=None;a4=_c;a3=pow;a2=sum;a1=len;a0=range;import json as _hjson,math as _hAJ,random as _hrandom,sys as _hsys;from pathlib import Path as _hPath;af=_hPath(__file__).resolve().parent;al=af/aj if(af/aj).is_dir()else af
bP=_hrandom.Random
for _hF in(str(al),str(af)):
	if _hF not in _hsys.path:_hsys.path.insert(0,_hF)
import verify_bn254_v6 as _ht;ad=1000033;ai=next(A for B in a0(2,50)for A in[a3(B,(ad-1)//6,ad)]if(A*A-A+1)%ad==0)
def ah(v,chi=ai,q=ad):return(v[0]+v[1]*chi)%q
def ac(rows,ncols,q):
	F=ncols;B=[A[:]for A in rows];J=a1(B);K=[];D=0
	for E in a0(F):
		L=next((A for A in a0(D,J)if B[A][E]),a9)
		if L is a9:continue
		B[D],B[L]=B[L],B[D];T=a3(B[D][E],q-2,q);M=[A*T%q for A in B[D]];B[D]=M
		for G in a0(J):
			if G!=D and B[G][E]:
				U=B[G][E];P=B[G]
				for H in a0(E,F):
					if M[H]:P[H]=(P[H]-U*M[H])%q
		K.append(E);D+=1
		if D==J:break
	V=set(K);W=[A for A in a0(F)if A not in V];R=[]
	for N in W:
		O=[0]*F;O[N]=1
		for(S,X)in a4(K):
			if B[S][N]:O[X]=-B[S][N]%q
		R.append(O)
	return D,R
def ab(rows,q):
	A=rows
	if not A:return 0
	return ac(A,a1(A[0]),q)[0]
def am(seed=1,m_blk=10,n_blk=8):
	s=m_blk;p=n_blk;u,B,k=1187,593,534;AC=B*B;m=[3,1,-7,0,1];S=[-1,-6,-2,1];E=5
	def n(c,x,d):
		a=0
		for b in reversed(c):a=(a*x+b)%d
		return a
	assert n(m,k,u)==0 and n(S,k,u)==0
	def Ag(j,b,l,q):
		f=l;d=a1(f)-1;a=[0]*(a1(j)+a1(b)-1)
		for(g,h)in a4(j):
			if h:
				for(c,k)in a4(b):a[g+c]=(a[g+c]+h*k)%q
		for e in a0(a1(a)-1,d-1,-1):
			i=a[e]
			if i:
				for c in a0(d):a[e-d+c]=(a[e-d+c]-i*f[c])%q
		return a[:d]
	def BJ(g,e,f,q):
		b=f;d=a1(b)-1;c=[1]+[0]*(d-1);A=[A%q for A in g]+[0]*(d-a1(g));a=e
		while a:
			if a&1:c=Ag(c,A,b,q)
			a>>=1
			if a:A=Ag(A,A,b,q)
		return c
	def Ah(c,q):
		for B in a0(q):
			if n(c,B,q)==0:
				if a2(A*c[A]*a3(B,A-1,q)for A in a0(1,a1(c)))%q==0:return a5
		return ag
	AP,b8=B*B-1,B-1
	def AE(a,b,d,c):A=BJ([a%AC,-b%AC],c,d,AC);A[0]=(A[0]-1)%AC;assert a8(A%B==0 for A in A);return[A//B%B for A in A]
	aE=229;b9=[B for B in a0(2,aE+1)if a8(B%A for A in a0(2,ae(B**.5)+1))];x,W={},{}
	for y in b9:
		if Ah(m,y):
			for f in a0(y):
				if n(m,f,y)==0:x[y,f]=a1(x)
		if Ah(S,y):
			for f in a0(y):
				if n(S,f,y)==0:W[y,f]=a1(W)
	ba=a7({A for(A,B)in x});bb=a7({A for(A,B)in W})
	def Aj(e,f):
		a=abs(e)
		if a==0:return
		c={}
		for b in f:
			if a%b==0:
				d=0
				while a%b==0:a//=b;d+=1
				c[b]=d
				if a==1:return c
		return c if a==1 else a9
	def BO(g,h):
		F=h;b=[]
		for(B,c)in g:
			d=ae(round(_hAJ.log2(B)*4));b.append((B,c,d));a,E=B*B,c
			while a<=128:e=n(F,E,a);f=a2(A*F[A]*a3(E,A-1,B)for A in a0(1,a1(F)))%B;E=(E-e*a3(f,-1,B))%a;b.append((a,E,d));a*=B
		return b
	bc=BO(W,S);O=[]
	for F in a0(1,500):
		an,bd=-ae(3.2*F)-10,ae(4.2*F)+10;ao=bd-an+1;X=bytearray(ao)
		for(y,f,be)in bc:
			bf=(F*f-an)%y
			for Q in a0(bf,ao,y):aF=X[Q]+be;X[Q]=aF if aF<255 else 255
		bg=0 if F<=20 else max(0,ae(12.*_hAJ.log2(F))-20)
		for Q in a0(ao):
			if X[Q]<bg:continue
			H=an+Q
			if H==0 or _hAJ.gcd(abs(H),F)!=1 or(H-F*k)%u==0:continue
			aG=Aj(H*H*H-2*H*H*F-6*H*F*F-F*F*F,bb)
			if aG is a9:continue
			aH=Aj(H**4-7*H*H*F*F+H*F**3+3*F**4,ba)
			if aH is a9:continue
			j={x[A,H*a3(F,-1,A)%A]:B for(A,B)in aH.items()};aj={W[A,H*a3(F,-1,A)%A]:B for(A,B)in aG.items()};O.append((H,F,j,aj))
	Y=a1(x);z=aa(a0(a1(O)))
	while ag:
		M={}
		for v in z:
			for o in O[v][2]:M[o]=M.get(o,0)+1
			for o in O[v][3]:M[Y+o]=M.get(Y+o,0)+1
		aI=[A for A in z if a8(M[A]>=2 for A in O[A][2])and a8(M[Y+A]>=2 for A in O[A][3])]
		if a1(aI)==a1(z):break
		z=aI
	aJ=a7({B for A in z for B in O[A][2]}|{Y+B for A in z for B in O[A][3]});AI={B:A for(A,B)in a4(aJ)};D=a1(aJ);U=a1(z);q=bP(2026+seed);bS=q.randrange;AS=[[bS(B)for A in a0(4)]for C in a0(3)];bh=[[bS(B)for A in a0(3)]for C in a0(2)];g=[[0]*D for A in a0(U)];N=[[0]*U for A in a0(E)];aC=bS
	for(r,v)in a4(z):
		H,F,j,aj=O[v]
		for(o,J)in j.items():g[r][AI[o]]=J%B
		for(o,J)in aj.items():g[r][AI[Y+o]]=-J%B
		ap=AE(H,F,m,AP);X=AE(H,F,S,b8)
		for G in a0(3):N[G][r]=a2(AS[G][A]*ap[A]for A in a0(4))%B
		for G in a0(2):N[3+G][r]=a2(bh[G][A]*X[A]for A in a0(3))%B
	bi,ai=ac(g,D,B);aK=[g[B]+[N[A][B]for A in a0(E)]for B in a0(U)];bj,bk=ac(aK,D+E,B);bl=[g[B]+[N[A][B]for A in a0(E-1)]for B in a0(U)];ai,bm=ac(bl,D+E-1,B);Aq=[aC(1,B)for A in a0(U)];AK=_hAJ.sumprod;Ba=[[g[A][B]for A in a0(U)]for B in a0(D)]
	def Ar(a):return[AK(A,a)%B for A in g]
	def As(a):return[AK(A,a)%B for A in Ba]
	def AU(a):C=Ar(a);return As([Aq[A]*C[A]%B for A in a0(U)])
	aq=[[0]*D for A in a0(D)]
	for aL in a0(D):
		bo=AU([1 if A==aL else 0 for A in a0(D)])
		for b in a0(D):aq[b][aL]=bo[b]
	bp=[[aq[A][B]for A in a0(D)]for B in a0(D)];bq=ab(aq,B);br=[As([Aq[A]*N[C][A]%B for A in a0(U)])for C in a0(E)];K=-(-D//p)+1+-(-D//(128*p));J=-(-D//s)+1+-(-D//(128*s));aM=[[aC(B)for A in a0(D)]for C in a0(p-E)];bs=br+[AU(A)for A in aM];P=[bs]
	for ai in a0(K+J-1):P.append([AU(A)for A in P[-1]])
	bt=aa(P[0][E:])+[B for A in a0(1,K+1)for B in P[A]];bu=ab(bt,B);aN=aa(a0(D));q.shuffle(aN);aO=[[]for A in a0(s)]
	for(b,bv)in a4(aN):aO[b%s].append(bv)
	aP=[[aC(1,B)if A in set(C)else 0 for A in a0(D)]for C in aO];aQ=[];ar=[A[:]for A in aP]
	for ai in a0(J):aQ.extend(ar);ar=[[AK(A,C)%B for C in bp]for A in ar]
	bw=ab(aQ,B);aR=[[[AK(aP[D],P[C][A])%B for A in a0(p)]for D in a0(s)]for C in a0(K+J)];at=[]
	for r in a0(J):
		for bx in a0(s):
			c=[]
			for I in a0(K+1):c.extend(aR[r+I][bx])
			at.append(c)
	bO,ai=ac(at,(K+1)*p,B);Z=K+J;d=p+s;h=[[[1 if A==B else 0]for A in a0(d)]for B in a0(d)];L=[[[0]*Z for A in a0(s)]for B in a0(d)]
	for o in a0(Z):
		for r in a0(s):
			for I in a0(p):L[I][r][o]=aR[o][r][I]%B
	for r in a0(s):L[p+r][r][0]=-1%B
	l=[0]*p+[1]*s
	for o in a0(Z):
		for r in a0(s):
			au=[A for A in a0(d)if L[A][r][o]]
			if not au:continue
			a=min(au,key=lambda c:(l[c],c));by=a3(L[a][r][o],-1,B)
			for w in au:
				if w==a:continue
				aD=L[w][r][o]*by%B
				for v in a0(s):
					aS,aT=L[w][v],L[a][v]
					for ak in a0(o,Z):
						if aT[ak]:aS[ak]=(aS[ak]-aD*aT[ak])%B
				for c in a0(d):
					ad,av=h[w][c],h[a][c]
					if a1(ad)<a1(av):ad.extend([0]*(a1(av)-a1(ad)))
					for(aU,aV)in a4(av):
						if aV:ad[aU]=(ad[aU]-aD*aV)%B
			for v in a0(s):L[a][v]=[0]+L[a][v][:-1]
			for c in a0(d):h[a][c]=[0]+h[a][c]
			l[a]+=1
	bz=a8(L[B][C][D]==0 for B in a0(d)for C in a0(s)for D in a0(Z));bA=[A for A in a0(d)if l[A]<=K];T=[];af=[];aW=ag
	for w in bA:
		e=l[w];aX=[h[w][A][e]if e<a1(h[w][A])else 0 for A in a0(E)]
		if ab(T+[aX],B)>a1(T):
			T.append(aX);af.append(w)
			if a1(af)==E:break
	aw=[];t=a9;ax=0
	if a1(af)==E:
		for(al,w)in a4(af):
			e=l[w];R=[0]*((K+1)*p)
			for I in a0(e+1):
				aY=e-I
				for aZ in a0(p):a_=h[w][aZ];R[I*p+aZ]=a_[aY]if aY<a1(a_)else 0
			if not a8(a2(D[A]*R[A]for A in a0(a1(R)))%B==0 for D in at):aW=a5
			ah=[0]*D
			for G in a0(p-E):
				V=R[E+G]
				if V:
					bB=aM[G]
					for i in a0(D):ah[i]=(ah[i]+V*bB[i])%B
			for I in a0(1,K+1):
				bC=R[I*p:(I+1)*p];bD=P[I-1]
				for G in a0(p):
					V=bC[G]
					if V:
						bE=bD[G]
						for i in a0(D):ah[i]=(ah[i]+V*bE[i])%B
			aw.append(ah)
		b0=[[0]*E for A in a0(U)]
		for al in a0(E):
			bF=Ar(aw[al])
			for b in a0(U):b0[b][al]=(bF[b]+a2(N[A][b]*T[al][A]for A in a0(E)))%B
		ax,b1=ac(b0,E,B)
		if ax==E-1 and a1(b1)==1:
			b2=b1[0];b3=[a2(aw[A][C]*b2[A]for A in a0(E))%B for C in a0(D)];b4=[a2(T[A][C]*b2[A]for A in a0(E))%B for C in a0(E)]
			if a8(a2(aK[C][A]*(b3[A]if A<D else b4[A-D])for A in a0(D+E))%B==0 for C in a0(U)):t=b3+b4
	b5=a5;bG=[];bH={};bI=0
	if t is not a9:
		BF=t[:D];bJ=next(A for A in a0(2,u)if a3(A,B,u)==1);bK={a3(bJ,A,u):A for A in a0(B)};bL=a3(2,-1,B);am=set()
		for v in z:
			H,F,j,aj=O[v];bM=a3((H-F*k)%u,2,u);b6=bK[bM]*bL%B
			if b6==0:continue
			bI+=1;ap=AE(H,F,m,AP);bn=(a2(B*BF[AI[A]]for(A,B)in j.items())+a2(t[D+B]*a2(AS[B][A]*ap[A]for A in a0(4))for B in a0(3)))%B;am.add(bn*a3(b6,-1,B)%B)
		bG=a7(am)
		def BH(c):a,b,F,d=O[c];H=AE(a,b,m,AP);return(a2(B*BF[AI[A]]for(A,B)in F.items())+a2(t[D+B]*a2(AS[B][A]*H[A]for A in a0(4))for B in a0(3)))%B
		ay,az=z[0],z[1];aA=a3((O[ay][0]-O[ay][1]*k)%u,2,u);aB=a3((O[az][0]-O[az][1]*k)%u,2,u);b7=BH(az)*a3(BH(ay),-1,B)%B;b5=a1(am)==1 and 0 not in am and a3(aA,b7,u)==aB;bH=a6(g=aA,z=aB,g_pow_x_eq_z=a3(aA,b7,u)==aB)
	bN=bi==D and bj==D+E-1 and bq==D and a1(bk)==1 and a1(bm)==0 and bu==D and bw==D and bz and aW and a1(af)==E and ax==E-1 and t is not a9 and b5;return a6(ok=bN,mode='cauchy_binet_gram_bw',p=u,r=B,s_sm=E,B=aE,N=D,d=K,e=J)
def ak(log2U=15,seed=901):
	B,K=ad,ai
	assert(K*K-K+1)%B==0 and(a3(K,3,B)+1)%B==0
	m=_ht._S(log2U=log2U,seed=seed,W_target=20,check_kernel=a5,export_hx=ag,texc_abs=40,exc_override=.36)
	N=m['hx_export'];a=N['rec_order'];J={B:A for(A,B)in a4(a)};original_cols=N['live_col_set'];target_D=a1(original_cols)
	all_cols=set(original_cols)
	for V in N.get('candidate_rows_full',[]):all_cols.update(E for(E,W)in V if E not in J)
	b=sorted(all_cols);c={B:A for(A,B)in a4(b)}
	R,D=a1(a),a1(b);T=[]
	for(f,(n,p,V))in a4(N['recorded_pivots']):
		assert J[n]==f;q=-a3(ah(p),-1,B)%B;L,M=[],[]
		for(E,W)in V:
			H=ah(W)
			if not H:continue
			if E in J:assert J[E]<f;L.append((J[E],H))
			else:M.append((c[E],H))
		T.append((q,L,M))
	def convert(V):
		L,M=[],[]
		for(E,W)in V:
			if E not in J and E not in c:return None
			H=ah(W)
			if not H:continue
			if E in J:L.append((J[E],H))
			else:M.append((c[E],H))
		return L,M
	X=[convert(V)for V in N['live_rows_full']]
	def g(a):
		A=[0]*R
		for(C,(D,b,c))in a4(T):A[C]=D*((a2(C*A[B]for(B,C)in b)+a2(B*a[A]for(A,B)in c))%B)%B
		return[(a2(C*A[B]for(B,C)in C)+a2(B*a[A]for(A,B)in D))%B for(C,D)in X]
	def schur(row):
		i,j=row;c=[0]*R;d=[0]*D
		for(a,b)in i:c[a]=b
		for(a,b)in j:d[a]=b
		for f in a0(R-1,-1,-1):
			k,l,m=T[f];g=c[f]*k%B
			for(a,b)in l:c[a]=(c[a]+g*b)%B
			for(a,b)in m:d[a]=(d[a]+g*b)%B
		return d
	def h(n):
		return[a2(row[C]*n[C]for C in a0(a1(n)))%B for row in P]
	basis={};pivots=[];selected=[]
	def add_independent(row):
		v=[A%B for A in schur(row)]
		for p in sorted(basis):
			if v[p]:
				q=v[p];base=basis[p]
				for j in a0(D):v[j]=(v[j]-q*base[j])%B
		p=next((j for j in a0(D)if v[j]),None)
		if p is None:return None
		q=a3(v[p],-1,B);v=[A*q%B for A in v];basis[p]=v;pivots.append(p);selected.append(row)
		return p
	original_X=X
	for row in original_X:add_independent(row)
	pre_repair_rank=a1(basis);restored=0
	for V in N.get('candidate_rows_full',[]):
		row=convert(V)
		if row is not None and add_independent(row) is not None:
			restored+=1
			if a1(basis)==target_D:break
	chosen=sorted(pivots);remap={old:new for(new,old)in a4(chosen)}
	X=[]
	for i,j in selected:X.append((i,[(remap[A],B)for(A,B)in j if A in remap]))
	for row in original_X:
		if row not in selected:
			X.append((row[0],[(remap[A],B)for(A,B)in row[1]if A in remap]));break
	T=[(q,L,[(remap[A],B)for(A,B)in M if A in remap])for(q,L,M)in T]
	D=target_D
	F=a1(X);P=[g([1 if A==B else 0 for A in a0(D)])for B in a0(D)]
	Y=bP(seed*7919+31);o=Y.randrange;i=[o(B)for A in a0(D)];j=[o(B)for A in a0(F)]
	r=g(i)==[a2(P[A][C]*i[A]for A in a0(D))%B for C in a0(F)]
	s=h(j)==[a2(P[C][A]*j[A]for A in a0(F))%B for C in a0(D)]
	u=[o(1,B)for A in a0(F)];Z=[]
	for C in a0(D):
		n=[0]*F
		for A in a0(F):n[A]=u[A]*P[C][A]%B
		Z.append(h(n))
	v=a8(Z[B][C]==Z[C][B]for B in a0(D)for C in a0(D));w=[[P[A][B]for A in a0(D)]for B in a0(F)]
	x=ab(w,B);k=ab(Z,B);y=r and s and v and F>D>0 and x==D and k==D
	return a6(ok=y,Q=B,chi=K,cauchy_binet_full_rank_ok=k==D,recorded_map_rank=x,gram_rank=k,live_rows=F,live_cols=D,pre_repair_rank=pre_repair_rank,basis_rank=a1(basis),row_transform_mismatches=sum(schur(X[A])!=[P[B][A]for B in a0(D)]for A in a0(F)),restored_independent_rows=restored,selected_live_columns=[b[A]for A in chosen],rank_witness_sparse=X,recorded_operator=T,rank_witness_rows=w)
def JK(log2U=15,seed=901,m=10,n=8,s_sm=5):B=am(seed=seed,m_blk=m,n_blk=n);C=ak(log2U=log2U,seed=seed);A=bool(B['ok']and C['ok']);return a6(checks_ok=A,ok=A,source='unplanted_2sided_5sm_cauchy_binet_gram_bw_F1187_dlp_plus_z6_schur_adj',rank_repair={K:C[K]for K in('recorded_map_rank','gram_rank','live_rows','live_cols','pre_repair_rank','restored_independent_rows','row_transform_mismatches')})
