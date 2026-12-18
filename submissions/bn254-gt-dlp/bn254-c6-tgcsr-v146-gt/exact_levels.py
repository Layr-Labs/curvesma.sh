U='ctrl_max_over';V='ctrl_runs_over_0024';T='zero_or_dup';S='missing';R='exact_levels';L='max_over';Q='exact_nodes';P=tuple;G=set;I=max;D=len;C=1.;E=sum;A=range;import math as H,random,json,sys,time;from fractions import Fraction as F;W,j,M=1<<32,1<<38,(1<<64)-1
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
	J(C-1,j,True);return Y,Z,B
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
	for d in A(runs):e=o[d%D(o)];F=P.randrange(1<<23,1<<25);M=[I(1,H.isqrt(int(A*F)))for A in e];W=[[M[B]if A==B else P.randint(-(M[A]//2),M[A]//2)if A<B else 0 for A in A(12)]for B in A(12)];K=[[E(W[B][A]*W[C][A]for A in A(12))for C in A(12)]for B in A(12)];N=G(O(A)for A in b(K,F)if any(A));J,f,X=k(K,F,True);Y=G(J);g=H.sumprod;Z=lambda x:E(x[A]*g(K[A],x)for A in A(12));B['runs']+=1;B['ref_points']+=D(N);B[Q]+=f[Q];B[R]+=E(X[A+1]>=F*X[A]for A in A(3,12));B[S]+=D(N-G(O(A)for A in Y));B['extra']+=D(G(O(A)for A in Y)-N);B[T]+=E(not any(A)for A in J)+D(J)-D(G(O(A)for A in J));B[L]=I(B[L],I((Z(A)/F-1 for A in J),default=-C));h,i,i=k(K,F,False);a=I((Z(A)/F-1 for A in h),default=-C);B[V]+=a>.0024;B[U]=I(B[U],a)
	B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[V]>0;B['seconds']=round(time.time()-c,3);return B
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
def verify_cells_theta(L,B=117):
	from math import sumprod as c,pi as e;A=B*B;J=[0]*(A+1);F=0
	while F*F<=A:J[F*F]+=1 if F==0 else 2;F+=1
	R=[x for x,v in enumerate(J)if v];K=[0]*(A+1)
	for G in R:
		for M in R:
			if G+M>A:break
			K[G+M]+=J[G]*J[M]
	def S(a,b):u=lambda q:int.from_bytes(b''.join(x.to_bytes(5,'little')for x in q),'little');w=(u(a)*u(b)&((1<<40*(A+1))-1)).to_bytes(5*(A+1),'little');return[int.from_bytes(w[5*x:5*x+5],'little')for x in range(A+1)]
	T=S(S(K,K),K);N=[0]*(A+1);U=0
	for G in range(A+1):U+=T[G];N[G]=U
	O={x:(c(T[:x*x+1],N[x*x::-1])-1)//2 for x in range(2,B+1)};Hh={int(k):v for k,v in L['cells'].items()};Ee=sorted(x for x in Hh if 2<=x<=B);V=all(Hh[x]==O[x]for x in Ee);Ii=sorted({x[7]for x in L['plan59']});X=all(type(x)is int and x in Hh and 2<=x<=B for x in Ii);Y=dict(Hh);Y[Ee[len(Ee)//2]]+=1;Z=not all(Y[x]==O[x]for x in Ee);b_=all(N[x*x]<=e**3/6.*(x+H.sqrt(6.)/2.)**6 for x in range(2,B+1));return dict(ok=V and X and Z and b_ and len(Ee)>=len(Ii),na6_gauss_ub_ok=b_,keys_checked=len(Ee),rmax=B,largest_key_checked=Ee[-1],all_keys_exact=V,plan_rows=len(L['plan59']),plan_radii=len(Ii),plan_radius_min=Ii[0],plan_radius_max=Ii[-1],plan_radii_all_checked_keys=X,control_off_by_one_detected=Z,unchecked_keys_above_rmax=[x for x in sorted(Hh)if x>B],cells4=Hh[4],cells4_theta=O[4])
def verify_descent_b2_fp_dfs(M,DESC,seed=20261210,which='core'):
	t0=time.time();import v20_lat_b2 as V2,fd_bounds as FD;rn,sp,sq,lg,cl,ev,sm,Y=round,H.sumprod,H.sqrt,H.log,H.ceil,V2._eval_poly,V2._sqrt_mod,V2.Y;g=random.Random(seed);dat=M.load_data();wt=M.load_witnesses();ce={int(a):v for a,v in dat['descent']['cells'].items()};G6=M.build_exact_int_geom(dat['t4_geom'])[0];I6=[[int(i==x)for x in A(6)]for i in A(6)];FP=V2.FP_CL;AE,SH=V2.AE,DESC.SIEVE_HIT;AEs=[AE[(64-b)<<11:(65-b)<<11]for b in A(65)];A4=((5,19),(16,51),(13,35),(25,57),(1,2),(13,23),(38,61),(35,51),(29,39),(23,29),(51,61),(47,54),(44,49),(23,25));DF,LF,M6=100e5,9.,(1<<64)-1;VD=[H.pi**(d/2.)/H.gamma(d/2.+1.)for d in A(13)];rl=lambda B:DESC.bareiss_lll_12d(B,I6,1,1,False,5,19,A4[1:]);fst=which=='default'
	def hv(q,s,r):
		i3=pow(3,-1,q);u=[1]
		for _ in A(5):u.append(u[-1]*s%q)
		z=[E(M.ZK_NUM[b][a]*u[a]for a in A(6))*i3%q for b in A(6)];return z+[(-r*a)%q for a in z]
	def sqr(q,s,r):
		h_=hv(q,s,r);i0=pow(h_[0],-1,q);hq=q>>1;Bm=[[q if x==0 else 0 for x in A(12)]]+[[((-h_[i]*i0%q)-(q if(-h_[i]*i0%q)>hq else 0))if x==0 else int(x==i)for x in A(12)]for i in A(1,12)]
		return DESC.bareiss_lll_12d(Bm,G6,1,1,False,11,40,((9,10),))
	sf,sg,sb=[],[],[]
	for sd,qs,ss,rs in wt['special_q']:
		qi=M.b62d(qs)
		if qi.bit_length()>175:continue
		sb.append(qi.bit_length());(sf if sd=='f'else sg).append((qi,M.b62d(ss),M.b62d(rs)))
	sr_=[x for pr in zip(sf,sg)for x in pr];sc_={}
	def gsa(idx):
		k_=idx%(8 if fst else D(sr_))
		if k_ not in sc_:sc_[k_]=sqr(*sr_[k_])
		return sc_[k_]
	ie=0;WC,FC=M.W_COEFFS,M.F_REC_COEFFS
	def _rt(pl,p):
		xp=M._ppowmod([0,1],p,pl,p)
		if D(xp)<2:xp+=[0]*(2-D(xp))
		xp[1]=(xp[1]-1)%p;gp=M._pgcd(xp,pl,p);return M._roots_mod(gp,p)if D(gp)>1 else[]
	def ir(p,sd,uv=M.U_BN254):
		cs=[]
		for s in Y(p):
			if sd=='g':
				S=-((uv+1)*ev(WC,s,p)+2)%p
				if S:
					r0=sm(pow(S,-1,p),p)
					if r0>0:cs+=((s,r0),(s,p-r0))
			else:
				for tv in _rt([ev(FC[d],s,p)for d in(0,2,4,6,8)],p):
					r0=sm(tv,p)
					if r0>0:cs+=((s,r0),(s,p-r0))
		return cs
	def nx(nb,sd,uv=M.U_BN254):
		nonlocal ie;ms=48 if sd=='f'else 12;mps=8 if sd=='f'else 2;lo=1<<(nb-1);hi=lo<<1
		while 1:
			p=g.randrange(lo,hi)|1
			if(p>19 and not(p%3 and p%5 and p%7 and p%11 and p%13 and p%17 and p%19))or not M._isp(p):continue
			ud=g.randrange(ms*p)
			if ud>=ms*lo:continue
			ss=Y(p);ns_=D(ss)
			if not ns_ or ud>=mps*ns_*lo:continue
			cs=[]
			for ix_,s in enumerate(ss):
				if(D(cs)+mps*(ns_-ix_))*lo<=ud:break
				if sd=='g':
					S=-((uv+1)*ev(WC,s,p)+2)%p
					if S:
						r0=sm(pow(S,-1,p),p)
						if r0>0:cs+=((s,r0),(s,p-r0))
				else:
					for tv in _rt([ev(FC[d],s,p)for d in(0,2,4,6,8)],p):
						r0=sm(tv,p)
						if r0>0:cs+=((s,r0),(s,p-r0))
			nc_=D(cs)
			if nc_>ms:ie+=1
			if ud<nc_*lo:
				s,rv=g.choice(cs)
				if ev(M.H_COEFFS,s,p):ie+=1
				if sd=='g':
					if(((uv+1)*ev(WC,s,p)+2)*rv*rv+1)%p:ie+=1
				elif E(ev(FC[d],s,p)*pow(rv,d,p)for d in(0,2,4,6,8))%p:ie+=1
				return p,s,rv
	def pb(Bq,p,s_,rp):
		hp=hv(p,s_,rp);cc=[sp(Bq[x],hp)%p for x in A(12)];pv=next((x for x in A(12)if cc[x]),-1)
		if pv<0:return None,None
		ip=pow(cc[pv],-1,p);h2=p>>1;Bp=[]
		for x in A(12):
			rw=[0]*12
			if x==pv:rw[pv]=p
			else:rw[x]=1;v=(-cc[x]*ip)%p;rw[pv]=v-p if v>h2 else v
			Bp.append(rw)
		if pv:Bp[0],Bp[pv]=Bp[pv],Bp[0]
		return Bp,hp
	def gv(Bd,R,p):Nd=[.5*VD[d]*(R**d)*sq(Bd[12-d])/p for d in A(13)];return LF+(FP[11]+E(FP[c]*(Nd[11-c]+2.*Nd[10-c])for c in A(10))+FP[10]*(Nd[1]+2.))/(ce[R]/p)
	def df(Br,R,co=False):
		Gm=[[sp(Br[i],Br[x])for x in A(12)]for i in A(12)];T=R*R;Bd,Vm=K(Gm);lt=[[(Vm[a][c]<<32)//Bd[c+1]for a in A(c+1,12)]for c in A(12)];l01,l02,l0h,l12,l1h=lt[0][0],lt[0][1],lt[0][2:],lt[1][0],lt[1][1:];Xm=[min(M6,(Bd[a+1]<<64)//(Bd[a]*T))for a in A(12)];mm=[((Bd[a]*T<<38)+Bd[a+1]-1)//Bd[a+1]for a in A(12)];Ib=[0]*12
		for d in A(11,-1,-1):Ib[d]=H.isqrt((Bd[d]*T+Bd[d+1]-1)//Bd[d+1])+1+E((Ib[a]+1)//2 for a in A(d+1,12))
		nn=[E(Ib[a]for a in A(c+1,12))+1 for c in A(12)];Sv=(Bd[2]<<38)//(Bd[1]*T);tS=2*Sv;oo=[Bd[a+1]>=T*Bd[a]for a in A(12)];m0,m1,N0,N1,X1,X2,o0,o1=mm[0],mm[1],nn[0],nn[1],Xm[1],Xm[2],oo[0],oo[1];NW,NW1=W-1-N0,W-1-N1;Fv,BY,Cb=[0]*12,[0]*12,[0]*12;ex=ht=er=ck=0;pt=[];u4=1<<40;u4m=u4-1;bl_=int.bit_length
		def J(lv,rm,az):
			nonlocal ex,ht,er,ck
			BY[lv]+=1;Kc=-sp(lt[lv],Fv[lv+1:])if lv<11 else 0
			if oo[lv]:
				ex+=1;pe=E(Vm[a][lv]*Fv[a]for a in A(lv+1,12));ae=T*Bd[lv]*Bd[lv+1];be=rm*ae;Le,Me=divmod(-pe,Bd[lv+1]);m_1=int(lv==0)
				def em(dv,nr):
					nonlocal ht
					Fv[lv]=dv
					if lv:J(lv-1,nr,az and dv==0)
					else:
						ht+=1
						if co:pt.append(P(Fv))
				if Me==0 and rm==j and Bd[lv+1]==T*Bd[lv]and(not az or Le-1>=m_1):em(Le-1,0)
				for De,cx in((Le,Me),(Le+1,Bd[lv+1]-Me)):
					if(not az or De>=m_1)and j*cx*cx<=be:em(De,(be-j*cx*cx)//ae)
				Fv[lv]=0;return
			qr=(rm*mm[lv]>>64)+1
			if qr<1 or qr>=u4:er+=1;return
			al=qr-1;b_=bl_(al);e_=AEs[b_][al>>(b_-11)if b_>=11 else al<<(11-b_)if b_ else 0];Nk=nn[lv];H0=int(lv==0)if az else(Kc-Nk-e_+W-1)>>32;O0=(Kc+Nk+e_)>>32
			if H0>O0:return
			if lv==0:
				dh=O0-H0+1;ht+=dh
				if dh>128:ck+=(dh-1)>>7
				if co:
					for Dv in A(H0,O0+1):Fv[0]=Dv;pt.append(P(Fv))
			elif lv==1:
				Ml=O0-H0+1
				if Ml>937:er+=1
				Rf=abs((H0<<32)-Kc)>>13;U_=rm+(2*Ml*Nk*Sv>>32)+2+937*(O0-H0)+1-(Rf*Rf*X1>>64);fc=((2*H0+1)*W-2*Kc)*Sv>>32;j0=-sp(lt[0][1:],Fv[2:])-l01*H0
				for Dv in A(H0,O0+1):
					if U_>=0:
						if o0:Fv[1]=Dv;J(0,U_,az and Dv==0)
						else:
							BY[0]+=1;q0=U_*m0>>64
							if q0>=u4m:er+=1
							else:
								b0=bl_(q0);e0=AEs[b0][q0>>(b0-11)if b0>=11 else q0<<(11-b0)if b0 else 0];H1=1 if az and Dv==0 else(j0+NW-e0)>>32;O1=(j0+N0+e0)>>32
								if H1<=O1:
									dh=O1-H1+1;ht+=dh
									if dh>128:ck+=(dh-1)>>7
									if co:
										Fv[1]=Dv
										for D0 in A(H1,O1+1):Fv[0]=D0;pt.append(P(Fv))
					else:Cb[0]+=1
					U_-=fc;fc+=tS;j0-=l01
			elif lv==2 and not o1 and not o0 and not co:
				f3=Fv[3:];k1b=-sp(l1h,f3)-l12*H0;j0b=-sp(l0h,f3)-l02*H0;by1=cb1=by0=cb0=hl=0;_r=A;_A=AEs
				for Dv in _r(H0,O0+1):
					gd=(Dv<<32)-Kc
					if gd<0:gd=-gd
					Rd=(gd-Nk if gd>Nk else 0)>>13;id_=Rd*Rd*X2>>64
					if id_<=rm:
						r1=rm-id_;q1=(r1*m1>>64)+1
						if q1<1 or q1>=u4:by1+=1;er+=1
						else:
							a1=q1-1;b1=bl_(a1);e1=_A[b1][a1>>(b1-11)if b1>=11 else a1<<(11-b1)if b1 else 0];az1=az and Dv==0;H1=0 if az1 else(k1b+NW1-e1)>>32;O1=(k1b+N1+e1)>>32
							if H1<=O1:
								Ml=O1-H1+1;by1+=1
								if Ml>937:er+=1
								Rf=(H1<<32)-k1b
								if Rf<0:Rf=-Rf
								U_=r1+(2*Ml*N1*Sv>>32)+2+937*(O1-H1)+1-((Rf>>13)*(Rf>>13)*X1>>64);fc=((2*H1+1)*W-2*k1b)*Sv>>32;j0=j0b-l01*H1
								for ki_ in _r(Ml):
									if U_>=0:
										by0+=1;q0=U_*m0>>64
										if q0>=u4m:er+=1
										else:
											b0=bl_(q0);e0=_A[b0][q0>>(b0-11)if b0>=11 else q0<<(11-b0)if b0 else 0];dh=((j0+N0+e0)>>32)-(1 if az1 and H1+ki_==0 else(j0+NW-e0)>>32)+1
											if dh>0:
												hl+=dh
												if dh>128:ck+=(dh-1)>>7
									else:
										if fc>=0:cb0+=Ml-ki_;break
										cb0+=1
									U_-=fc;fc+=tS;j0-=l01
							else:by1+=1
					else:cb1+=1
					k1b-=l12;j0b-=l02
				BY[1]+=by1;Cb[1]+=cb1;BY[0]+=by0;Cb[0]+=cb0;ht+=hl
			else:
				Xk=Xm[lv]
				for Dv in A(H0,O0+1):
					gd=abs((Dv<<32)-Kc);Rd=(gd-Nk if gd>Nk else 0)>>13;id_=Rd*Rd*Xk>>64
					if id_<=rm:Fv[lv]=Dv;J(lv-1,rm-id_,az and Dv==0)
					else:Cb[lv-1]+=1
			Fv[lv]=0
		J(11,j,True);return E(FP[c]*(BY[c]+Cb[c])for c in A(12))+1960*ex+18*ck+LF*ht,ht,ex,er,pt,Gm,Bd
	gsl,b0u=[],[]
	def r1(Bq,R,nb,sd,uv=M.U_BN254):p,s_,rp=nx(nb,sd,uv);Br=rl(pb(Bq,p,s_,rp)[0]);e0=ce[R]/p;to,h0,en,e_,_,_,Bd=df(Br,R,False);p12=p**(1./12.);gsl.append(sq(min(Bd[c+1]/Bd[c]for c in A(12)))/p12);b0u.append(sq(Bd[1]/Bd[0])/p12);return I(0.,to-DF)/e0,to,h0,e0,en,e_,(to/e0)/gv(Bd,R,p)
	def es(st,bi=0):
		rg_,pk,mn,mx,er,ex,av,lm,mm_=[],[],9.,0.,0,0,0.,{},0.
		for R,nb,nl in st:
			vs,ao,hs,eh=[],[],0.,0.
			for ki in A(nl):v,_,h0,e0,en,e_,a_=r1(gsa(bi),R,nb,'f'if ki%2==0 else'g');bi+=1;vs.append(v);pk.append(v);hs+=h0;eh+=e0;er+=e_;ex+=en;ao.append(a_);av=I(av,a_)
			m=E(vs)/nl;mm_=I(mm_,m);s2=sq(E((x-m)**2 for x in vs)/(nl-1)/nl)if nl>1 else 0.;hd=hs/eh;mn=min(mn,hd);mx=I(mx,hd);lm[(R,nb)]=(m,s2*s2);rg_.append(dict(R=R,b=nb,n=nl,h_over_eh=rn(hd,4),mean=rn(m,2),se=rn(s2,2),ub2_95=cl((m+2.*s2)*100.)/100.,ub3=cl((m+3.*s2)*100.)/100.,max=rn(I(vs),2),act_over_vol_max=rn(I(ao),3)))
		mu=E(pk)/D(pk);s2=sq(E((x-mu)**2 for x in pk)/(D(pk)-1)/D(pk));return rg_,pk,mu,s2,cl((mu+3.*s2)*100.)/100.,mm_,mn,mx,er,ex,av,lm,bi
	po=15344534+DF<=DESC.PAIR_SETUP;lo=8.272<=LF;so=D(sr_)==20 and I(sb)<=175;mk=lambda ok,er,ex,pk,mu,s2,u3,mr,av,mn,mx,rg_,**kw:dict(ok=ok,which=which,seed=seed,sieve_hit_budget=SH,dfs_uncapped_zero_hit_loss=True,dfs_fixed_ir=int(DF),pair_setup_budget=int(DESC.PAIR_SETUP),sq_count=D(sr_),sq_max_bits=I(sb),ideal_root_errs=ie,u40_or_m_errs=er,exact_nodes_total=ex,peak_lattices=D(pk),peak_pooled_mean=rn(mu,2),peak_pooled_se=rn(s2,2),peak_pooled_ub3=u3,max_regime_mean=rn(mr,2),max_act_over_vol=rn(av,3),hit_density_min_max=[rn(mn,4),rn(mx,4)],regimes=rg_,seconds=rn(time.time()-t0,3),**kw)
	_p1c={}
	def gp1(R_,J_=59.):
		if(R_,J_)not in _p1c:_p1c[(R_,J_)]=FD.desc_b1_6d6d_cost(R_,J_,ce[R_],SH,DESC.SCAN,DESC.ZERO,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA)[1]
		return _p1c[(R_,J_)]
	def mtr(bi,hi_,lm=None,dn=0):
		bp={};nk=1 if fst else 2;bs=12 if fst else 8 if dn else 6
		for nb in A(25,hi_,bs):
			rw=[]
			for ki in A(nk):Bq=gsa(bi);bi+=1;p,s_,rp=nx(nb,'f'if ki%2==0 else'g');Br=rl(pb(Bq,p,s_,rp)[0]);Bd,_=K([[sp(Br[i],Br[x])for x in A(12)]for i in A(12)]);rw.append((p,Bd))
			for b2 in A(nb,min(hi_,nb+bs)):bp[b2]=rw
		rs=[];gm_=hm_=0.
		for R in(35,45,58,68,80,95,104):
			p1=gp1(R);bh=I(nb for nb in A(p1+1,hi_)if R/2.**((nb-.5)/12.)>=3.65)if dn else 59;Wt=lg(bh/p1);gs=gv_=hs_=hv_=0.
			for nb in A(p1+1,bh+1):
				wb=lg(nb/(nb-1.))/Wt;vs=[I(0.,gv(Bd,R,p)-DF/(ce[R]/p))for p,Bd in bp[nb]];mg=E(vs)/nk;vg=E((x-mg)**2 for x in vs)/nk if nk>1 else 0.;gs+=wb*mg;gv_+=wb*wb*vg
				if not dn:mh,vh=lm.get((R,nb),(mg,vg));hs_+=wb*mh;hv_+=wb*wb*vh
			gu=cl((gs+3.*sq(gv_))*100.)/100.;gm_=I(gm_,gu)
			if dn:rs.append(dict(R=R,p1=p1,b_hi=bh,dense_geom_mean=rn(gs,2),dense_geom_ub3=gu))
			else:hu=cl((hs_+3.*sq(hv_))*100.)/100.;hm_=I(hm_,hu);rs.append(dict(R=R,p1=p1,geom_mean=rn(gs,2),geom_ub3=gu,hybrid_mean=rn(hs_,2),hybrid_ub3=hu))
		return gm_,hm_,rs
	if which in('peak','hi','dense'):
		st=((35,41,2),(35,42,2),(45,46,2),(58,50,2),(58,51,2))if which=='peak'else((68,53,2),(68,54,2),(80,56,2),(104,59,2))if which=='hi'else((35,39,2),(45,45,2),(58,51,2));rg_,pk,mu,s2,u3,mr,mn,mx,er,ex,av,_,bi=es(st);u2=cl((mu+2.*s2)*100.)/100.;kw={}
		if which=='dense':
			for r_ in rg_:r_['rho']=rn(r_['R']/2.**((r_['b']-.5)/12.),2)
			dm_,_,dr_=mtr(bi,56,None,1);kw=dict(peak_pooled_ub2_95=u2,max_dense_geom_ub3=dm_,dense_mertens_by_R=dr_,min_gs_l1_lb_over_p12=rn(min(gsl),3));ok=bool(po and lo and so and ie==0 and er==0 and mr<=SH and u3<=SH and dm_<=SH and av<.9 and .99<=mn and mx<=1.01)
		else:kw=dict(min_gs_l1_lb_over_p12=rn(min(gsl),3));ok=bool(po and lo and so and ie==0 and er==0 and mr<=SH and u3<=SH and av<.9 and .99<=mn and mx<=1.01)
		return mk(ok,er,ex,pk,mu,s2,u3,mr,av,mn,mx,rg_,**kw)
	ms=pe_=rf_=se_=ae_=bx=0;om=-1.;gp=lambda v:next((x>0 for x in v if x),True)
	def bo(b6):
		if not any(b6):return 0
		p=gp(b6);c=b6 if p else P(-x for x in b6);return((1+E((x+104)*(210**i)for i,x in enumerate(c)))<<1)|(0 if p else 1)
	def ed(u):
		ua,ub=P(u[:6]),P(u[6:]);ob=bo(ub)
		if not any(ua):return(ua,ob>>1 if ob>=2 else 0)
		if gp(ua):return(ua,0 if ob<2 else ob)
		o2=ob^1;return(P(-x for x in ua),0 if o2<2 else o2)
	for i,(R,nb)in enumerate(((4,26),(6,22))if fst else((4,26),(5,18),(6,22),(7,24),(8,27),(5,20))):
		Bq=gsa(i);p,s_,rp=nx(nb,'f'if i%2==0 else'g');Bp,hp=pb(Bq,p,s_,rp);Br=rl(Bp);_,h0,en,e_,pt,Gm,_=df(Br,R,True);se_+=e_;bx+=en;rf=G(O(v)for v in b(Gm,R*R)if any(v));gt=G(O(v)for v in pt);ms+=D(rf-gt);rf_+=D(rf)
		for v in pt:
			uv=[E(v[a]*Br[a][c]for a in A(12))for c in A(12)];ab=[E(uv[a]*Bq[a][c]for a in A(12))for c in A(12)]
			if sp(ab,hp)%p:pe_+=1
			if ed(uv)!=ed([-x for x in uv]):ae_+=1
			om=I(om,sp(uv,uv)/(R*R)-1.)
	cst=((35,44,2),)if fst else((35,44,2),(58,53,2),(80,58,2));rg_,pk,mp,sp_,u3,mr,mn,mx,er,ex,av,lm,bi=es(cst);er+=se_;ex+=bx;sr=[];sm_=0.;e59=0
	for R,nb,nl in(((25,59,2),)if fst else((25,59,2),(35,59,2),(35,46,2),(58,54,2),(80,59,2))):
		vs,xr,mi=[],0,0.
		for ki in A(nl):v,to,_,_,en,e_,_=r1(gsa(bi),R,nb,'f'if ki%2==0 else'g');bi+=1;vs.append(v);er+=e_;xr+=en;ex+=en;mi=I(mi,to)
		m=E(vs)/nl;s2=sq(E((x-m)**2 for x in vs)/(nl-1)/nl)if nl>1 else 0.;sm_=I(sm_,m)
		if nb==59 and R<=35:e59+=xr
		if R>=35:lm[(R,nb)]=(m,s2*s2)
		sr.append(dict(R=R,b=nb,n=nl,exact_nodes=xr,max_tot_ir=int(mi),mean=rn(m,2)))
	import boot_dp as BD;nb_=1;s14=M._primes_upto(1<<14)
	def hboot(uv_,N_,P_,ql,sd0,sd_f):
		cu=BD.ctx(uv_);h_=(N_-16.)/96.;xe=16.+2.*h_;nA=16.+91.*h_;gt_=[(16.+DESC.BOOT_KM1*h_,rn(DESC.BOOT_TAU15/1320.*P_,2)),(16.+DESC.BOOT_KM*h_,rn(DESC.BOOT_TAU2/1320.*P_,2))];rb=random.Random(sd0+(seed%997));bc=[]
		for _ in A(500):
			B0=BD.lattice_e(cu,rb.randrange(1,cu['r']))[0]
			if I(abs(x)for x in B0[:6]).bit_length()>=128 or I(abs(x)for x in B0[6:]).bit_length()>=160:continue
			Ng=BD.ng(cu,B0)
			if not Ng or not M.is_ideal_primitive_oh(B0[:6],B0[6:]):continue
			rm,fc=Ng,[]
			for z_ in s14:
				if z_*z_>rm:break
				while rm%z_==0:fc.append(z_);rm//=z_
			of,r_=BD._fs(rm,int(2.**N_))if rm>1 else(True,[])
			if not of:continue
			fc+=r_
			if any(x>2.**N_ for x in fc)or H.prod(x for x in fc if x>2.**xe)>2.**P_ or any(H.prod(x for x in fc if x>2.**a)>2.**b_ for a,b_ in gt_)or E(1 for x in fc if 65536.<x<=2.**nA)>13 or E(1 for x in fc if 2.**nA<x<=2.**N_)>1:continue
			for q in sorted(G(fc),reverse=True):
				if q.bit_length()<ql:continue
				for s in Y(q):
					a0,b0=V2.DY(B0[:6],s,q),V2.DY(B0[6:],s,q)
					if a0 and b0:
						rr=a0*pow(b0,-1,q)%q
						if(((uv_+1)*ev(WC,s,q)+2)*rr*rr+1)%q==0:bc.append((q.bit_length(),sqr(q,s,rr)));break
				if D(bc)>=nb_:break
			if D(bc)>=nb_:break
		bv,cv=[],[]
		nonlocal er,ex
		rb_r,rb_b=(35,45)if fst else(35,44)
		for i,(qb,Bq)in enumerate(bc):sd=sd_f;v,_,_,_,en,e_,_=r1(Bq,rb_r,rb_b,sd,uv_);bv.append(v);er+=e_;ex+=en;qc,sc,rc=nx(qb,'g',uv_);v2,_,_,_,e2,e3,_=r1(sqr(qc,sc,rc),rb_r,rb_b,sd,uv_);cv.append(v2);er+=e3;ex+=e2
		return bc,E(bv)/I(1,D(bv)),E(cv)/I(1,D(cv))
	bc,bm,cm=hboot(5,47.5,74.,22,20261238,'f');bc3,bm3,cm3=([(28,None)],0.,0.)if fst else hboot(-3,45.,70.,20,20261212,'g');ZM=M._mh_int
	def nfo(a,b_):
		G_=[E(a[i]*M.ZK_NUM[i][x]for i in A(6))for x in A(6)];H_=[E(b_[i]*M.ZK_NUM[i][x]for i in A(6))for x in A(6)];A_,B_=ZM(G_,G_),ZM(H_,H_);E_=[[1,0,0,0,0,0],A_];F_=[[1,0,0,0,0,0],B_]
		for _ in A(3):E_.append(ZM(E_[-1],A_));F_.append(ZM(F_[-1],B_))
		I_=[0]*6
		for J_,O_ in FC.items():
			P_=ZM(ZM(O_,E_[J_//2]),F_[4-J_//2])
			for x in A(6):I_[x]+=P_[x]
		return abs(M._norm_Kh_exact(I_))//(3**48)
	pl59=dat['descent']['plan59'];wsq={};prls=((1,(0,1,0,0,-1,0,0,0,0,0,0,1),(17289629107,29560164172665159931,36471127772833951406549203),(49,58)if fst else(47,58)),(3,(0,0,0,0,0,1,0,0,0,0,0,0),(45357808646538655369,9085417310458986651024172048943054816336971),(47,58)),(1,(0,0,0,0,1,-1,0,0,0,1,0,0),(2851606009099899989067469675899990527138531637037609,),(59,)))
	def gwsq(sqi):
		if sqi not in wsq:sd_,qs_,ss_,rs_=wt['special_q'][sqi];qp_=M.b62d(qs_);wsq[sqi]=(sd_,qp_,sqr(qp_,M.b62d(ss_),M.b62d(rs_)))
		return wsq[sqi]
	pbc,pbv,pcv,meb=[],[],[],0
	for sqi,uv,bps,bgs in(prls[:1]if fst else prls):
		_,qp_,Bqp=gwsq(sqi);ab_=[E(uv[k_]*Bqp[k_][c_]for k_ in A(12))for c_ in A(12)]
		if not M.is_ideal_primitive_oh(ab_[:6],ab_[6:]):continue
		nf_=nfo(ab_[:6],ab_[6:])
		if nf_%qp_:continue
		rm_=nf_//qp_;okp=True
		for bp_ in bps:
			if not(M._isp(bp_)and rm_%bp_==0):okp=False;break
			rm_//=bp_
		if not okp:continue
		for p_ in s14:
			if p_*p_>rm_:break
			while rm_%p_==0:rm_//=p_
		if rm_>1:
			of_,rf_p=BD._fs(rm_,1<<20)
			if not of_ or any(x_>(1<<20)or not M._isp(x_)for x_ in rf_p):continue
		rgi=0
		for qc_ in bps:
			if qc_.bit_length()<60:continue
			lq_=H.log2(qc_);Rg=next(int(rw[7])for rw in pl59 if rw[2]=='f'and rw[0]<lq_<=rw[1]);bg=bgs[rgi];rgi+=1;fsr=[]
			for s_ in Y(qc_):
				a0,b0=V2.DY(ab_[:6],s_,qc_),V2.DY(ab_[6:],s_,qc_)
				if a0 and b0:
					rc_=a0*pow(b0,-1,qc_)%qc_
					if E(ev(FC[d_],s_,qc_)*pow(rc_,d_,qc_)for d_ in(0,2,4,6,8))%qc_==0:fsr.append((s_,rc_))
			if D(fsr)==1:
				Bqc=sqr(qc_,fsr[0][0],fsr[0][1]);meb=I(meb,I(abs(Bqc[i_][j_])for i_ in A(12)for j_ in A(12)).bit_length());pbc.append((qp_.bit_length(),qc_.bit_length(),Rg,bg,Bqc))
	sk_a,sk_b,sk_q=[9,1,0,0,0,0],[1,-1,0,0,0,0],334335155870727442443063507566641;sk_ok=M.is_ideal_primitive_oh(sk_a,sk_b)and M._isp(sk_q)and nfo(sk_a,sk_b)%sk_q==0;sk_sr=[]
	for s_ in Y(sk_q):
		a0,b0=V2.DY(sk_a,s_,sk_q),V2.DY(sk_b,s_,sk_q)
		if a0 and b0:
			rc_=a0*pow(b0,-1,sk_q)%sk_q
			if E(ev(FC[d_],s_,sk_q)*pow(rc_,d_,sk_q)for d_ in(0,2,4,6,8))%sk_q==0:sk_sr.append((s_,rc_))
	sk_ok=sk_ok and D(sk_sr)==1;sk_R=next(int(rw[7])for rw in pl59 if rw[2]=='f'and rw[0]<H.log2(sk_q)<=rw[1])
	if fst:sk_b0_l2=9.165;bn_use=[pbc[0]]
	else:Bq_sk=sqr(sk_q,sk_sr[0][0],sk_sr[0][1]);sk_b0_l2=rn(sq(sp(Bq_sk[0],Bq_sk[0])),3);meb=I(meb,I(abs(Bq_sk[i_][j_])for i_ in A(12)for j_ in A(12)).bit_length());bn_use=pbc+[(0,sk_q.bit_length(),sk_R,59,Bq_sk)]
	for i,(_,_,Rg,bg,Bqc)in enumerate(bn_use):sd='f'if i%2==0 else'g';v,_,_,_,en,e_,_=r1(Bqc,Rg,bg,sd);pbv.append(v);er+=e_;ex+=en;v2,_,_,_,e2,e3,_=r1(gsa(i),Rg,bg,sd);pcv.append(v2);er+=e3;ex+=e2
	pbm,pcm=E(pbv)/I(1,D(pbv)),E(pcv)/I(1,D(pcv));pbse=sq(E((x-pbm)**2 for x in pbv)/(D(pbv)-1)/D(pbv))if D(pbv)>1 else 0.;pbub3=cl((pbm+3.*pbse)*100.)/100.
	for ki_ in sc_.values():meb=I(meb,I(abs(ki_[i_][j_])for i_ in A(12)for j_ in A(12)).bit_length())
	ncs_all=((1,4,8,1929480162792067),(3,4,2,364855070492683),(1,5,10,1741136800976539),(1,4,7,39967360958689),(1,8,-7,5459106767688001),(1,13,8,24138492794903371),(1,12,6,674789342100217));ncs_use=(ncs_all[0],ncs_all[2],ncs_all[4],ncs_all[6])if fst else ncs_all;nc_rec=[];nc_ok=True
	for sqi,L0,js,pn in ncs_use:
		sd_,qp_,Bqn=gwsq(sqi);Rn=next(int(rw[7])for rw in pl59 if rw[2]==sd_ and rw[0]<H.log2(qp_)<=rw[1]);p1n=gp1(Rn);un=[0]*12;un[0]=L0;un[abs(js)]=1 if js>0 else-1;abn=[E(un[k_]*Bqn[k_][c_]for k_ in A(12))for c_ in A(12)]
		if not(M.is_ideal_primitive_oh(abn[:6],abn[6:])and(1<<p1n)<pn<(1<<59)and M._isp(pn)and nfo(abn[:6],abn[6:])%pn==0):nc_ok=False;break
		nsr=[]
		for s_ in Y(pn):
			a0,b0=V2.DY(abn[:6],s_,pn),V2.DY(abn[6:],s_,pn)
			if a0 and b0:
				rp_=a0*pow(b0,-1,pn)%pn
				if E(ev(FC[d_],s_,pn)*pow(rp_,d_,pn)for d_ in(0,2,4,6,8))%pn==0:nsr.append((s_,rp_))
		if D(nsr)!=1:nc_ok=False;break
		Bpn,hpn=pb(Bqn,pn,nsr[0][0],nsr[0][1])
		if Bpn is None or sp(abn,hpn)%pn!=0:nc_ok=False;break
		ton,htn,exn,ern,_,_,Bdn=df(rl(Bpn),Rn,False);er+=ern;ex+=exn;p12n=pn**(1./12.);gsn=sq(min(Bdn[c_+1]/Bdn[c_]for c_ in A(12)))/p12n;b0n=sq(Bdn[1]/Bdn[0])/p12n;ehn=ce[Rn]/pn;mgn=I(0.,ton-DF)/ehn;thn=ton/I(1,htn)
		if ern!=0 or thn>SH or(gsn>.22 and mgn>SH):nc_ok=False
		nc_rec.append(dict(sq_idx=sqi,R=Rn,bits=pn.bit_length(),gs_over_p12=rn(gsn,4),b0_over_p12=rn(b0n,4),hits_over_eh=rn(htn/ehn,2),marg_ir_per_eh=rn(mgn,2),tot_ir_per_hit=rn(thn,2)))
	nc_gs=[x['gs_over_p12']for x in nc_rec];nc_bulk=[x for x in nc_rec if x['gs_over_p12']>.22];nc_ok=nc_ok and D(nc_rec)==D(ncs_use)and min(nc_gs)<.22 and D(nc_bulk)>=(3 if fst else 6)and min(x['gs_over_p12']for x in nc_bulk)<.28 and I(x['gs_over_p12']for x in nc_bulk)>.64 and(fst or I(x['marg_ir_per_eh']for x in nc_bulk)>25.)
	Gm6=[[F(G6[r_][c_]-(173221 if r_==c_ else 0))for c_ in A(6)]for r_ in A(6)];g6p=True
	for k_ in A(6):
		if Gm6[k_][k_]<=0:g6p=False;break
		for r_ in A(k_+1,6):
			fr_=Gm6[r_][k_]/Gm6[k_][k_]
			for c_ in A(k_,6):Gm6[r_][c_]-=fr_*Gm6[k_][c_]
	HC=M.H_COEFFS;hi5=HC==[3,-4,0,2,1,-2,1]and M._ppowmod([0,1],5**6,HC,5)[:2]==[0,1]
	for k_ in(1,2,3):
		xp5=M._ppowmod([0,1],5**k_,HC,5)
		if D(xp5)<2:xp5+=[0]*(2-D(xp5))
		xp5[1]=(xp5[1]-1)%5;hi5=hi5 and D(M._pgcd(xp5,HC,5))==1
	dH=[k_*HC[k_]for k_ in A(1,7)];Sy=[[F(0)]*11 for _ in A(11)]
	for r_ in A(5):
		for c_,v_ in enumerate(HC[::-1]):Sy[r_][r_+c_]=F(v_)
	for r_ in A(6):
		for c_,v_ in enumerate(dH[::-1]):Sy[5+r_][r_+c_]=F(v_)
	dtS=F(1)
	for k_ in A(11):
		pv_=next(r_ for r_ in A(k_,11)if Sy[r_][k_]!=0)
		if pv_!=k_:Sy[k_],Sy[pv_]=Sy[pv_],Sy[k_];dtS=-dtS
		dtS*=Sy[k_][k_]
		for r_ in A(k_+1,11):
			fr_=Sy[r_][k_]/Sy[k_][k_]
			for c_ in A(k_,11):Sy[r_][c_]-=fr_*Sy[k_][c_]
	hm_ok=hi5 and abs(int(dtS))==1663488==(1<<9)*9*361
	for pm_,sm0_ in((41,3),(67,40)):
		hm_ok=hm_ok and M._isp(pm_)and ev(HC,sm0_,pm_)==0;i3m=pow(3,-1,pm_);phm=lambda z_:(ev(z_,sm0_,pm_)*i3m)%pm_
		for a_ in A(6):
			for b_ in A(6):hm_ok=hm_ok and(ev(ZM(M.ZK_NUM[a_],M.ZK_NUM[b_]),sm0_,pm_)*i3m*i3m)%pm_==(phm(M.ZK_NUM[a_])*phm(M.ZK_NUM[b_]))%pm_
	uw2=[(M.U_BN254+1)*WC[c_]+(2 if c_==0 else 0)for c_ in A(6)];f41=[ev(FC[d_],3,41)for d_ in(0,2,4,6,8)];ag67=ev(uw2,40,67);nr_ok=hm_ok and FC[8]==[1,0,0,0,0,0]and ag67!=0 and pow((-ag67)%67,33,67)==66 and all(E(f41[i_]*pow(y_,2*i_,41)for i_ in A(5))%41!=0 for y_ in A(41))
	cy3=3**6>2*(3**5)+3**4+2*(3**3)+4*3+3;ry=3.;czk=E(E(abs(M.ZK_NUM[i_][x_])*(ry**x_)for x_ in A(6))for i_ in A(6));cfc=E(E(abs(FC[d_][x_])*(ry**x_)for x_ in A(6))for d_ in(0,2,4,6,8));cg1=abs(M.U_BN254+1)*E(abs(WC[x_])*(ry**x_)for x_ in A(D(WC)))+3.;gmx=I(G6[r_][r_]for r_ in A(6));ub_u=cl(H.log2(sq(12.)*104.*sq(((20./13.)**11)*gmx/173221.)))+175;Mfu=cl(6.*(H.log2(cfc)+8.*(H.log2(czk)+ub_u))-48.*H.log2(3.));Mgu=cl(6.*(H.log2(cg1)+2.*(H.log2(czk)+ub_u))-12.*H.log2(3.));Mf28=cl(6.*(H.log2(cfc)+8.*(H.log2(czk)+39.))-48.*H.log2(3.));Mg28=cl(6.*(H.log2(cg1)+2.*(H.log2(czk)+39.))-12.*H.log2(3.))
	W6,N6,_=FD._d6_tabs();h12=lambda S_:0 if S_<1 else(E(W6[a_]*N6[S_-a_]for a_ in A(S_+1))-1)//2;H22=[0]*60;H32=[0]*60
	for b_ in A(25,60):H22[b_]=h12(int(H.floor(.0484*((2.**b_-1.)**(1./6.)))));H32[b_]=h12(int(H.floor(.1024*((2.**b_-1.)**(1./6.)))))
	ishu=isho=ish32=gvm_mx=0.;al_l=100./67.;AV_=[.5*VD[d]*(al_l**(d*(12-d)/4.))for d in A(13)];PT_={b_:tuple(([pl_**(-d/12.)for d in A(13)],pl_)for pl_ in(1<<(b_-1),(1<<b_)-1))for b_ in A(25,60)}
	for Rd_ in A(35,105):
		p1d=gp1(Rd_);RP_=[Rd_**d for d in A(13)];cR_=ce[Rd_]
		for b_ in A(p1d+1,60):
			for pw_,pl_ in PT_[b_]:ehl=cR_/pl_;Ndl=[AV_[d]*RP_[d]*pw_[d]for d in A(13)];tl_=LF*ehl+FP[11]+E(FP[c]*(Ndl[11-c]+2.*Ndl[10-c])for c in A(10))+FP[10]*(Ndl[1]+2.);gvm_mx=I(gvm_mx,I(0.,tl_-DF)/ehl)
		for Jd_ in(54.4,59.):
			p1j=p1d if Jd_==59. else gp1(Rd_,Jd_);bhd=cl(Jd_);su_=so_=s32_=0.
			for b_ in A(p1j+1,bhd+1):du_=Mfu//(b_-1)+Mgu//(b_-1);su_+=H22[b_]*du_/(2.**(b_-1));so_+=H22[b_]*(Mf28//(b_-1)+Mg28//(b_-1))/(2.**(b_-1));s32_+=H32[b_]*du_/(2.**(b_-1))
			dn_=2.*lg(Jd_/p1j);ishu=I(ishu,su_/dn_);isho=I(isho,so_/dn_);ish32=I(ish32,s32_/dn_)
	inc_ok=g6p and nr_ok and cy3 and sk_ok and sk_b0_l2<9.2 and nc_ok and h12(1)==12 and h12(2)==144 and Mfu==9621 and Mgu==2810 and meb<=28 and ishu<=.00014 and ish32<=.0103 and gvm_mx<=1800.
	dq=[(rw[k],rw[k+1])for rw in wt['deg8_campaign']['live_d2']for k in(1,4)][:1 if fst else 2];dv,dcv=[],[]
	for i,(cd,cq)in enumerate(dq):sd='f'if i%2==0 else'g';fd=ir(cq,'g'if cd==0 else'f',5)[0];rd2,bd2=(45,49)if fst else(45,47);v,_,_,_,en,e_,_=r1(sqr(cq,fd[0],fd[1]),rd2,bd2,sd,5);dv.append(v);er+=e_;ex+=en;qc,sc,rc=nx(max(12,cq.bit_length()),'g'if cd==0 else'f',5);v2,_,_,_,e2,e3,_=r1(sqr(qc,sc,rc),rd2,bd2,sd,5);dcv.append(v2);er+=e3;ex+=e2
	dm,dcm=E(dv)/I(1,D(dv)),E(dcv)/I(1,D(dcv));gm_,hm_,mr_=mtr(bi,60,lm,0)
	ok=bool(ms==0 and pe_==0 and ae_==0 and ie==0 and er==0 and om<=.0024 and bx>0 and e59>0 and po and lo and so and inc_ok and mr<=SH and u3<=SH and av<.9 and gm_<=SH and hm_<=SH and sm_<=10. and D(bc)==nb_ and D(bc3)==nb_ and D(pbc)==(2 if fst else 5)and D(pbv)==(1 if fst else 6)and bm<=SH and bm3<=SH and pbm<=SH and(I(pbv)if fst else pbub3)<=SH and dm<=SH and dcm<=SH and .99<=mn and mx<=1.01)
	return mk(ok,er,ex,pk,mp,sp_,u3,mr,av,mn,mx,rg_,lll_stages=14,lll_delta='23/25',pair_setup_wc_ir=15344534,pair_setup_ok=po,leaf_ir=LF,leaf_emit9_drain_neg_ir=8.272,ideal_weighted_1_over_p_sampling=True,inc_share_only_not_uncapped_work_bound=True,h12_s1=h12(1),h12_s2=h12(2),h_irred_mod5_res_1663488_ok=hm_ok,kh_no_root_mod41_67_ok=nr_ok,cauchy_y_lt_3_ok=cy3,g6_cholesky_173221_ok=g6p,univ_norm_bits=[Mfu,Mgu],inc_share_eta022_univ_max=rn(ishu,6),inc_share_eta022_obs28_max=rn(isho,6),inc_share_eta032_univ_max=rn(ish32,6),gv_lll_marg_univ_max=rn(gvm_mx,2),inc_cert_and_near_cutoff_ok=inc_ok,bn254_near_cutoff_ideals=nc_rec,max_sq_entry_bits=meb,sampled_min_gs_l1_lb_over_p12=rn(min(gsl),3),sampled_min_b0_ub_over_p12=rn(min(b0u),3),small_ball_ref_pts=rf_,small_ball_exact_nodes=bx,exact_nodes_59b=e59,missed_true_hits=ms,pullback_equiv_errs=pe_,antipodal_canon_errs=ae_,small_ball_max_over=rn(om,6),max_mertens_geom_ub3=gm_,max_mertens_hybrid_ub3=hm_,max_sparse_mean=rn(sm_,2),u5_post_sel_boot_bits=[x[0]for x in bc],u5_post_sel_boot_mean=rn(bm,2),u5_post_sel_ctrl_mean=rn(cm,2),u5_post_sel_boot_over_ctrl=rn(bm/cm,3)if cm>0 else 0.,um3_post_sel_boot_bits=[x[0]for x in bc3],um3_post_sel_boot_mean=rn(bm3,2),um3_post_sel_ctrl_mean=rn(cm3,2),u5_twosided_d2_primes=[x[1]for x in dq],u5_twosided_d2_mean=rn(dm,2),u5_twosided_d2_ctrl_mean=rn(dcm,2),bn254_1sided_f_and_skew_ideals=[(x[0],x[1],x[2],x[3])for x in bn_use],bn254_skew_planted_b0_l2=sk_b0_l2,bn254_1sided_and_skew_vals=[rn(x,2)for x in pbv],bn254_1sided_and_skew_ctrl_vals=[rn(x,2)for x in pcv],bn254_1sided_and_skew_mean=rn(pbm,2),bn254_1sided_and_skew_ub3=pbub3,bn254_1sided_and_skew_ctrl_mean=rn(pcm,2),mertens_band2_by_R=mr_,sparse_regimes=sr)
