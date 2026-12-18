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
	r6_fb_ok=getattr(DESC,'P_EXC_SQ',0.)>=.00014;r6_tb,r6_wbm,r6_mfm=_rank6_tail_tab();r6_dcv=_R6_DCV;oh_sq=[(M.b62d(qs),M.b62d(ss),M.b62d(rs))for _,qs,ss,rs in wt['special_q'][:8 if fst else 24]];oh_ok,oh_g6t2,oh_cbq,oh_ma=_verify_oh_bounds(M,G6,oh_sq,sqr);s0185_rec=next(x for x in nc_rec if x['gs_over_p12']<.22);s0185_ub=r6_wbm[(46,51,11)];s0185_ok=62354754<=s0185_ub;c_full=FD.desc_b1_6d6d_cost(46,59.,ce[46],SH,DESC.SCAN,DESC.ZERO,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA)[0];r6_p1=gp1(46);r6_tl46=E(r6_tb[46][r6_p1+1:60])/ce[46];tl_chg_ok=r6_tl46>0. and c_full>r6_tl46;inc_ok=g6p and nr_ok and cy3 and sk_ok and sk_b0_l2<9.2 and nc_ok and oh_ok and r6_fb_ok and s0185_ok and tl_chg_ok and r6_dcv==1197 and h12(1)==12 and h12(2)==144 and Mfu==9621 and Mgu==2810 and meb<=28 and ishu<=.00014 and ish32<=.0103 and gvm_mx<=1800.
	dq=[(rw[k],rw[k+1])for rw in wt['deg8_campaign']['live_d2']for k in(1,4)][:1 if fst else 2];dv,dcv=[],[]
	for i,(cd,cq)in enumerate(dq):sd='f'if i%2==0 else'g';fd=ir(cq,'g'if cd==0 else'f',5)[0];rd2,bd2=(45,49)if fst else(45,47);v,_,_,_,en,e_,_=r1(sqr(cq,fd[0],fd[1]),rd2,bd2,sd,5);dv.append(v);er+=e_;ex+=en;qc,sc,rc=nx(max(12,cq.bit_length()),'g'if cd==0 else'f',5);v2,_,_,_,e2,e3,_=r1(sqr(qc,sc,rc),rd2,bd2,sd,5);dcv.append(v2);er+=e3;ex+=e2
	dm,dcm=E(dv)/I(1,D(dv)),E(dcv)/I(1,D(dcv));gm_,hm_,mr_=mtr(bi,60,lm,0)
	ok=bool(ms==0 and pe_==0 and ae_==0 and ie==0 and er==0 and om<=.0024 and bx>0 and e59>0 and po and lo and so and inc_ok and mr<=SH and u3<=SH and av<.9 and gm_<=SH and hm_<=SH and sm_<=10. and D(bc)==nb_ and D(bc3)==nb_ and D(pbc)==(2 if fst else 5)and D(pbv)==(1 if fst else 6)and bm<=SH and bm3<=SH and pbm<=SH and(I(pbv)if fst else pbub3)<=SH and dm<=SH and dcm<=SH and .99<=mn and mx<=1.01)
	return mk(ok,er,ex,pk,mp,sp_,u3,mr,av,mn,mx,rg_,lll_stages=14,lll_delta='23/25',pair_setup_wc_ir=15344534,pair_setup_ok=po,leaf_ir=LF,leaf_emit9_drain_neg_ir=8.272,ideal_weighted_1_over_p_sampling=True,dual_cert_rank6_tail_charged_in_ledger=True,eta_split=0.185,dual_certs_verified=r6_dcv,g6_ge_125620_t2=oh_g6t2,c_w_bq_min=rn(oh_cbq,4),m_a_max=rn(oh_ma,4),r6_gate_caps=[0.08,8.60],r6_gate_fallback_charged=r6_fb_ok,p_exc_sq=getattr(DESC,'P_EXC_SQ',0.),sub0185_gs01766_ub_ir=rn(s0185_ub,0),sub0185_within_dual_cert_ub=s0185_ok,r6_tail_ir_per_eh_R46=rn(r6_tl46,2),ledger_charges_rank6_tail_reserve=tl_chg_ok,h12_s1=h12(1),h12_s2=h12(2),h_irred_mod5_res_1663488_ok=hm_ok,kh_no_root_mod41_67_ok=nr_ok,cauchy_y_lt_3_ok=cy3,g6_cholesky_173221_ok=g6p,univ_norm_bits=[Mfu,Mgu],inc_share_eta022_univ_max=rn(ishu,6),inc_share_eta022_obs28_max=rn(isho,6),inc_share_eta032_univ_max=rn(ish32,6),gv_lll_marg_univ_max=rn(gvm_mx,2),inc_cert_and_near_cutoff_ok=inc_ok,bn254_near_cutoff_ideals=nc_rec,max_sq_entry_bits=meb,sampled_min_gs_l1_lb_over_p12=rn(min(gsl),3),sampled_min_b0_ub_over_p12=rn(min(b0u),3),small_ball_ref_pts=rf_,small_ball_exact_nodes=bx,exact_nodes_59b=e59,missed_true_hits=ms,pullback_equiv_errs=pe_,antipodal_canon_errs=ae_,small_ball_max_over=rn(om,6),max_mertens_geom_ub3=gm_,max_mertens_hybrid_ub3=hm_,max_sparse_mean=rn(sm_,2),u5_post_sel_boot_bits=[x[0]for x in bc],u5_post_sel_boot_mean=rn(bm,2),u5_post_sel_ctrl_mean=rn(cm,2),u5_post_sel_boot_over_ctrl=rn(bm/cm,3)if cm>0 else 0.,um3_post_sel_boot_bits=[x[0]for x in bc3],um3_post_sel_boot_mean=rn(bm3,2),um3_post_sel_ctrl_mean=rn(cm3,2),u5_twosided_d2_primes=[x[1]for x in dq],u5_twosided_d2_mean=rn(dm,2),u5_twosided_d2_ctrl_mean=rn(dcm,2),bn254_1sided_f_and_skew_ideals=[(x[0],x[1],x[2],x[3])for x in bn_use],bn254_skew_planted_b0_l2=sk_b0_l2,bn254_1sided_and_skew_vals=[rn(x,2)for x in pbv],bn254_1sided_and_skew_ctrl_vals=[rn(x,2)for x in pcv],bn254_1sided_and_skew_mean=rn(pbm,2),bn254_1sided_and_skew_ub3=pbub3,bn254_1sided_and_skew_ctrl_mean=rn(pcm,2),mertens_band2_by_R=mr_,sparse_regimes=sr)

_R6_DUAL_B85='c-qaJ?XKmhj)p5C1oF-Ls_vGK&X20v`vz*?|Fz9)V`E6xNHg7Mq>+yL)COV`u#F!et6SsJt=-n`-O;7)NB6ty#`w*jiq`mTITa1@+t|7DgG1-f56<1v6ghfu==)Zd@A}@gvK(6ZR@T(b{n8fwt9$jk3x`kshyU$KJpR+;f3^6bBl)ftPfZ5rYgw_I`q?d|s3%zip6iFI)gN8zClm$M7$Cl<-m1Rv&1LDPE$bf!Z*oExA!i;IEBbf$SO0X!Fnj+a{0?1Dq8*;>d};IQ_C8=_!tN^d82ElO^*nZN74@NL_bO%VLLc1(O-r7Y3H=%I%z!cJ$L?qUyYJTN+h5(YKhQ}(`qclVKB4fB?%r=MqUAh#F6^Urbj0lZl)-aQ+fmQPT!crt_b3RvKip61KMMCQK=0)DF>KvWnMJ&mM~}#Meu~}nGH1is|CEV!EZ&iE=Ay}l+K;3Ana968=$G7XoW7CtfVY_VEu?>S;gTiJu!{g49wHrTyI=0N>*o2}y*v69V>o&j!Y>TN7dkV;;3HZO1LPz}ZNJd@*(^zf&;WaqJ)&p5N9&`L*8QZT8Q9i;ap&f5saqf!ukDX<4*r*nJP)%++r6~pVTKwSW{+Obm_llgp0H(b52P(dA8$5M>ka<KZ5{QXCnL$et8F7XH@am={x$A+X=&SwRJ31nTg-#YW0~Uy7h)9Z$r(Z~ZL3l|@heY|$Q**F5cNyuBF}fg7);}+ZQEizq5Z9k=dk3~3*tzGo)P*6)b_FapcnB=>jQE47=905uA7!`D<V(C69XnH#QlS2d+pp}(+V*|>OU~8cw(q3iVij#5;dVuj;u3=qx;B)15w4*NfauwC@4?e3gvjMI8&UX&VG$Fn%TknqJeE{$?=sH<FUQ}$X3N~5&OZjAQ(m`f>3eb^*n|t?!z%8eeZRFG1C-m{y83DjtK4_Y;<f&*|Q_&_k+fD;?^i+LEEr95#wkcdJ1>C5ODh*)=>O1_n&7Cvw-4pSbQ2M6o+;AP&*@)BxqHoun3o9nXXSN#F0LCAO7(F8ed_LAq$x+TXQ5z#FU<}uqBHbXEUI@PI9qZzL{}GnBkye+6qsiKE&qg3KnP`wTcOYyyS`%qdDREfcWB3>#$mMpUdy1o7Zzhnx@a`_w<GJYdx88oYH6f9lwq)uCNP_cXUwKkr7X?PqMvdH>{NzJM>~o?vsorQpeRStrP4lYpKXxfW>}_yR0Rukp+fnKip?_m|?A~oHZT2XhQ$QGsrxrgDjmi<)_rrODFd3ll^IhGmkyJ6UT!I5%05jRE~@^4*fLj{b%;5D9?D&1Xt)qQ!kqG+MJE`6Vvep^H?Q(I_t#NeTvJ`66|tJo7|R1ugfDrQxQiBK{MiO)--ngLgKt=BGVN;ktW{f!P(sI4kwc_kWJ78F2mjbH9o_E&ij>zmYvB$`vhD4WS_(nnAMS%I4o*$9kyO(33@yYXx6l%(|Jgths-$l%aT48*Dsa#s5NA3#jHlRp=W=LDNLvc3%@En&Q@(ou$KJ9Fz4=OJ&SgDTx<o_%=EMP!-4GRui@YR=lHMif&quDVf|+7dl>1BpeJi-tA?yCYig@Rr|PP!V8Iyag{wOL526U>s^g_=?s?iepR-5&;W*{W$sPWLPu2c4#&x>Sf2Q&G`1J>=Qim8v3Y-o?y2EET*D8sRuvM>a-a22L6RO0`wTkQ>&NshMMQ$Ey=aX)rin<Ys%Vw9DpX7cp)H{un=5bXI_aQHs*~7Gd!(Ji)uR-DvVcvJFbQ%H7D;-wl2`1ig1PJ<6=>#Q-+=(DAODoH?&M7Zb(6y1V(pu!|-fa>Zut>sESA^9ux;boN?{jEaW&O&d*UxZ^z0=@8Pj$RJ!)50KPCHO==x6rKyu48-P(k^$|C+hy6i>7U1A&)9_xfY~_Uz{DWb;aoFsk&wJ&*ZNYQ)ufBoMmD{)YOUR*p32I4ZoZI<tf0b{cC2q7uAr43xjltKXc)nzC4vjgniD(e?+HYzQme!xP%If%1n^PSK&KuJzCL+o7*X&E<VMeux&l0dpGH9s}AReaaCR;h~2+BrL}N9{&o@cwk`t;yG}&IRJ1m2QIivKn}o}E;uDF!`eyU!V?2tlwulN(Bjsf16NpceAaF(Jvx%-bzCasDacDPZEcd$GTu23c=-3>p2J`0_#Yv~2~~k&&T>v=b0i>hYyd=~0{Ky0Q96_L)KyrUp=X{KjyJciTcX9`+bjro;r0cpbkuLt4>A`N&6fweWw|_<`k2k{7JrcMER<kOXIXfYvn=rVa*~yK9PW7wKj5NNv?0*PRy+aE)Qabb*@|Z#UmEd$_II}qWAe9=`4>euv_g7ZYn(Bheu%Y3N2|>+)f#0EYK_9=OQo?e`OW`8)TW{bQp-R=!a6}z?m*?8bs}b0-8$<;hgqfse6mgy;IvK@LtUg36JGlX|5+)MxDCwQC^R<jZdeqlZxi~q<Kcna!wT;p)e%eUcnr6Z5gUbjA0=XpbzwkQ3>3g_;U~Yzgn8(Zq0U6;Rv0-Si<CIr;!l3TsUz$~I7RLrOCkJ~;&2$JwYyEcwXl%8tZoNM-p9!bD_pzHLh3cAFS?UZbGj5RGi>jUsakU`cyqsy`qE-;X>WgH@}_t>!|GRvzyQFQ24dMS7IMSnPP}d)kfMSHdzv$Y(cEERs@6QRaOV+m5M#?ojN%Qg9lFQy>*jy)Jdlu)_HL;C?yNP@x(k7qH4OVN9%0J=9XhySh}JM#>mVr|p4fV89Wi)5L|#cSBfL$q(90vg9B!G|tu-aA0aLosGo`iUw;@avId2nhQ*gfzu++={iR{i=cf0}(J7ybCSnCF8ZnLm^OYTc2?B0_5qI(T3xl1wmCCqz8zhwoy^&dbVz$dymW3a}|94ICVK-#rbvybKM#vG0c3ZNL7abOC71vtjxz~K?1Xj4Qo2ULk6Sz-l4`pAX^K^f>-(9st`NOffsC-P?Gjp^}=-(toSJ<KCvW@ChvF<0X)0O-mKdw*l{r5&MJ_jn=_l_DrE%<XtBiQZmV9~uHwM@)^7JF3_OmkwQp@C`H8#S!*1G8jWt!2$N@N>m&vBa4!vz_fTP0~G^7((r&)+{22o&7u~f1P>S55Thx#fYp7l)h%V^W`S#8L~$<WvGPrvI>7RHGh?AiN?3pYREjU6Fz73M{SLd{NSO7Cc0FbUfjtW}QKyvtHVe(4SzhRWSk5f3+XBm(<rm#{IJ3M|EbEo!Z{6qo8$Q0CSU#eHkR8*rHY|@^9#v%48#0~BtT~rQ6(Plqs&oUA(`cA>hR%(;5g?G#+ZkgpB7VYwKG}g*L3T;m5kdM-aiO)cdn8;3bv-*#Sj+ZhhIUtU1*LgT7C9eqjGhy9gODAO6xKgsq{!afC;QkctRa~>8T+UBS$?Wy<~s?@p2poM`8O|Js*6WM5?OJQK{}6a46?bEV7?Isi^$G6JyBJaOmFm*xZ=`P$@E73%gzW*RnklebJ0Yzm2=XPpm}*KbfUvbw!w=E)1#7ob;Zz5aN!3mJV4us<#S}@J?FqH3C#Z5=D-}qO&2l%ic(>kBtwUz@fOCiR*CMP;SP%$Mb|<jxFY#@!q0CoYB#|PKiLau+$V(N154BljULt;d1HnK7t<dRsaMr$x-QA?ZPtB+3*#?dDF4d%x|gtC8DFZ#^~(55wP$f+e5v|dls~S8@daPud4z`#dgCkO52$4KZy7&wg}8ss_@HR668ATkL|Qf9xr*F>TnpnX$`8^FCsm3^Y>0$MAx{^L#)^525IM~KKHmBq8S-|rGH2ilSzKvZ%KdXQr8J!yJb^qd#mvyO+l*%@E@Th)r4wv~xfA_rdvEg~sL}CQ(+FZ{XV}>RU!Cxz+s2!tkU<Vv_P}S@HH+hb;rL{O_65Pibh>eK8ZanyQY0BL@hgBG>ox}r@^4={L7*gEppMtY+`DWR3(@L~9P3ZGaDwkdtUp-PIg*skY+mW%4pfmNNxfr-bU15b7tV}7WWFWF$1^mrZqY4p>IM;D>B30)jfa^`g}&k4+22Mu@Ewb2Mc+5iAqLWBETd0EpGVl>2HgzD=MV#984-V0VQ|bZp2;DmBU_;yh2l>SW1%VuXI51@q}_M}xwn}a{2hTW;-zm0eBp?&TnT)Uh5JI_i$sGr1g?7C5ctw5gLmDXy8n&-Zw@;D_emh}e*)+T$zs&^feU70>{d=cuV*<#*lR5Zj}c*GDZ2;eN(e^JTfum>RxsvoJqc#EUYibbLYzQROs9~u&@xkN;z6o4aZs%_@u;qiCSmHeoU8{;UhYLTodF}3nCb}k7<@3*60c3Q0D`F&BwQ=ig{0*)+(+Ytd(VX0ha9&@^hVCE<>;<2MLu$lkM;BD?v8O4MP7F4oD|LI0w27Ey}t(*K2xiR004HDBCKALC*B7Yu34iN%~pi>%X~W-F=N43W;RTs*A`~3iFs9Ku8CO+=cy*<yJOgmQ#sf6cRoBufYC7tWL25QJW2F=?s4yb$zbNyr)q_fqhLT03G%4hJ?$uz=%+0sALP&(oRfCwU%;RbU}HRf53IsZx{D&6mX^Hb;}>eJEu$XbZLrv1^2W*yyS1B2CV;lqvPuu`Qzp>4CgIf;7OqK{W=B}K#sQiiVd0j9S7qUrgjZ$ZmV~9)&+QrZy<;*O<_a0yJ>xD`RXe{%T5#_fEF%?X21e$bhI>A;_1%m}3R@|A=cr)An8iyu1;1y|W!ag3A%wg`gs@6ZhdEXa(i8N1sQ0k%d_Yb1Rr2b4rX~m|88!S#1)y`ZfilFv2|cVL3pnj0ix5AT?I%hN=~dWVX6XY9f^}pee$w+N3f)jCA~ciL(a0i7?z@l>6)~4}gawI^d2W}N`;^IWY55k}L4oClZ^_hza9h45V-vz{(^)b%A>1?Hu1dIPzFn1Y&wRTo;hy<cD(2<PxA%_0GA<3>hI>X>jQdg<Dk9oF1MEV|m25eKz4M9l*G}(Iu3AhZCO)Gf9YjgIu9b^3SON`a_!MVY%IP%HQ<!XqR>~#q1_ps{(a<ltlQZ!xvb!GF&Lk>d$q|;l=M!1Hca?p@mNKle@+$X)U1wDFY{0%8Jr@nsr}{kl-V1Pg+fEUdzw==_f@_^vW<gL}CzTWqWiZ@qDdkp4pEX0uNetTOBjED^u*mmI$@>CKrsIKNH(5#=8KGr>2?Xw@H&LQVbj-^+6}wNLc^l=-sH-oOdS+DeB%#zZqmnNPrJfm;yh$kaoDPyd2{~RFbyZ5eGU}?7dSz5S^<J-xx+<k!8Fl>!l&Y?xXLtzubgXvdL2n5a4wD_Y=F`B%;=txy$UeA299Y?u>5nVOfxWtyDCY`N&c@U0aU(AmbfP!2jkB}Z$#YN7Q0VIHZq@9#SbV$Z6^e)e)VB}!KKu4;cR}Wn+e_@=+jm(tZJnEHS3zn|SusB`Q%<}zBnn$+mzO=GeBSK2IJ-O?(n~BD=ExP<<?C}<cwcsT&-<aOoc2RSwV%%fdLOdyA;W^%RP;`7@#b{(o?}62Pup7{yZex1!O~vVm}wqzG|&p|04tuC>qUwCls)xAoa-pec_mJA<GihPB2IX!GUu5%Y0pcT^GclL#@UH4P)Bae%=wNuSMj+w#JOhXyb|XsOX-C;SMlvP#Ho7T5a;@qIlJybhlf;-e>g`c#`woHW;1w1VWPi9rW34#4Ezz8z3^vjgt}>Kg%V3{t<cPpTXoT!_n;xAR~;~(S_ekG)&XPR8XZiLTcblLa;rMdC$kUFXRdDKz3tvqa^hzyIdd_UoK$a>N}<QCQd#Ixu2)Y%&tV?}pP8ay8R%>kz2Ku!DVR$Ey2W>yANks{3+iH0Fa<q!djy8MDM*4>6^M&Hq7b9<BCX^?jGCCy8woKQFK$MR#*3Q~W6g`35@XGao8H5=Z0?b-F^4F$I6NF3FVg91<b!EsaLGM9pE;sv(H->%AD~iE;OLHa(uxL$9OZ!BFy?R@xd)<cqTM$xt@H$G?;e4Bg;vE;O;%p)(N0=T(LC@Gh5L*T5vi3BjSnl9w8%$;E`(U~;bw$b^WkQMSo7g#gxK=ori9q?;iiPx@}U$@Q+-nU;3Ls4Oy!i+KQaco&P{qg9*2kCJm#+)I3I<Z>XD<gl=URHC7E7R+DFDe+C*`Z&f3G#^?Dlm$X8~ksoouZ<g30DDZv|#l)GToKeA<Lo?0H&;|$tEegy6czjM-4PknT%Z~WGpBOjwfggstG<VO_#tLbm+4IwM~BTEtftLbm+3jfuio~%Xqucg1u_^+kE&G@gSzs>lsrN7Pi?@WJsdwMz3-=_R`roT=3?@WJs`+IKb@4<(dK=_LN#z#gxPj;;2hYazN0dJzA%Vx;=;UixtUh;_cdNcWvZw%9&4BmVy^z+~YOH%190eob%V-qjw-=mYOz>r*$KZ-aanff6JNUNfg)^2XE|7J0yu*&Wp8RzIL4$JKxU7;$=>=3C`@>Einyl?*qEE#V&!@|n><bw|(sW`#{5)5yIbXfVPSb3GYJ@O6MiN<c^eGZmylAE;c5rytrw%d&ETDBu65V~vGj@&@#u4TKeD|FW;J>&{PcW1WSjPA~Cw;A1?*={qsJG0$pba!UE&FJpRcAL`OmF+gAyDQsmN_SVb+m!CEY`6Ubx*KM@!#}U^6=I@=X1gUj7-V)%BdC!J#W|Jgz)xH(&YA6*Pt3TOoRcnc`=XMINhLa14$(N==R>q<=1oOAV}zZu&+?_0e7@+pkbQQp@96F%BzvuX+`{*VsWo{myuCU+6otdwo+mzBUWw-O{aTVuBQn6umEhpa*_G$^r0${4tlR&YNFFYK{L@@*XCWP5I6Hso@rdeK4Y_Sj*sUeEP1&s_H~Pj!*sUcu+RL$SR^+yI!ft1BBTvkJcp<k<+3iYho3h)P+%{vkGr4WXZdY>Kl-;i6wkf;4BezXF>J7PVncc4Bw#hPhA-7FD_YJwJo;T#S{cqT<>z-8HqY3`u_#4$*kADtBz7LFlM*cwc8H8v46R<aU`Y`qB_>V|TX7Y!)*Yb(T_F8@>vb~nCM7FDZhy;;6J)hbQlovWvh8Z(u@PoZl#w@m1%7n%CN?BpCT@Dh*oJKq|oJ11ZkI>EsZT#n4{v5`98uZMcg$`q$bon#pKhZydvP@tIFUnxqRjA9tU`k-SF_;qAZVYAwwi|;Pf$hd%HG%EQU^RhBVGMd=_mpotM^2kC48NqFzNGY+Suclj8osQ>z$=oM7EG``3oIJgm$g3V=b6?*?Ee|^*PT(FYd3aN+M-bu-cqljaTJO&+S-k`jJ9^;Eu*d7c&nzZ-FT~}t=)L5rmfw0tEH`7d8?(Z@`Y_nTT(nkJB@qh?>+e|Y0f&IdS4V~Gvu7}nLo{>t2Kkm-;X|>-YSi@llbI=wvLaMIiY;Y(N@%CvOG3~9IFmEc>c;V+8QE{#mMVNpnU1c*F34`<=aPjFh*M(o<WGo$cnCg3R@Xj?M8J*Ry6g(Ru(a7@`bHxvf7QUYO>mmt!lE`jjd|3+KsJRvf7QUTC&=Wty;3$jjdX;+KsKwWVI_>oylrfwmOs5u55KCE2)T6O;%4nK%;1(T;-n`pa$|9r#ad)<5NKDsF$Co>DkHWmP98xAxI=K?>lqLS`nM@WJ%alFJt=2Qm|()-wnc^M5alMc4qd>AKpb;N6Ts1laIy7OiO<C6y%sJw|Y9!J4DN@OkR~$J%eCR%}u*6<WzGL*|3n4B~E0+Dx%^hvSJ~pI%y(17IJF2X*Y6exoJ0YYPo4Qa%#D0H*#vZX*Y5@bJK3*bmper$mz^YyOGnGn|33oGdJx<PFHT)m7K2Jv@1DXxoKB&x^h$b9`wph`#&HjvT{9eK^V>#664fR6D*S*ujJ&Oi?ZYCXV7!x!t8kVl_MAOw|$e{edIz?gsG`m>Dj9{HeWT80P1IT*YVk@H<pi&XZU0G#;HDAddgw)RNo&IMR96>C*c|R#~NBb+Iu0SnvZrPq?(U}zBsy9d;}3nNHrhrT_L2FkI1>Q2c7t6S3+v}XjejN`DiynYWZk4LTdSFS3)}T(XNDa<)d8*>B>jD64IHEb|a)SAMHj+S3cU6kgj~RD<Qq(qg_1b4Ik~9kgj~R%VKunqg_1o4IinVH+;1JrwOU+Ui?)Z9(++7I*`2gFXEhh-}L72hxhu4CH@FQ>RzKD$$y-$kbC===MyJN!;2yx4pT(rbC{w`K8Gn%@;OYAk<THD_%_FDV79>@ZiHUO3;Z$He_$G3qc9ImBV~ueJTybpFJYccJclt)CZ5BXM~UY!=27A~jCqWB4r3l8p2L`@CZ0o?rzRdL#NxsE`HPR3=ucWA@%o(YhcTZ8ynH^98gl@!+St~zSHDIfne3H^E3A`AhlWX8uqD$#3F|27ROeJmI)|~2lFnhQW2AE!>lo=A#yUnihp|pgI)|}NO*)6MPE9(8u}(`mhq6vfI^|b?TGEl?P_o`vpMO0k<b3d@zc)h{Hz}mP^z<i$9L3;#J|7zu!g=wb5f#8SC?R_BWj`ty^F#KCED*0z_(oTN!}vz&hGtawM(L)2QH&beX;$?>snE?~d}DNT7~dG(9L6_BH;3^}O*e<}O-(n4@l8!Phw)8KH;3^}OE-t{O-nb2@l8uNhw)8IH;3`fnQji{n={=U$~R}aDL=|{rW>gU(K6>39}!WUk$mc<KPxjt&8A-Z`I(EFOTF}>o{LH~FTKeYqMZ@F@{f}EsOi$Hm+z+fsL9ex4{IP^Ql(l}Nt9lr@Q2Y1m_vC+v!TOyMl&J$#HsL%=0S(?k>x;SngSy=%^b!vHO(BxGe$Fq@k~uKhw)5JGl%g^OEZV@OiMF|@k~oIhw)5HGl%g^OEZV@%$a5m<C!zf9L6(enmLST&NOov&zx!IFrK;6%%MDUrI|x{=1Mb%^30WH4&|9E%^ZK9XK0bDeq!Rw_ff0i8GJN?ydP^Og=oszS$K$b&WL7X+lbZrXutRJ;-BQG8%cMDXkUfB_?s|mR66OR-N$?JZ9Hw%blgsL>W-I>8BjEarsOs9ugbM|8HJvVoerZXV<)szdNOumOw06S>~wU6o@#a?k7asl+38Svs@dr<daBv!FnX%l=`eb#+37HPYT4;fdOEYyq4d<U)1ma#veRMo)UwlI^whG`q4acSr$g!K%1(#U)0LeLrKdAH9Y#-Qb~=onuIzLuJzd%9P<ndDPKWsE8+JM}Jzd%9kfrj%PKU&U@xS?5nst50PRIWPdg{9G^vD3A-{}!L)qM2d>5+UH^zQHnBEEc3cN_5MINDF#(4X$R7g+kgL@@`0{hsgGjj+Y<`DZ=@|Cni^qj97z2px^GQz>*rY?O?SG8-kMqs&Ih=xD4i<_aAt8zrM7W20nrWNeg-j%qeaN=G#tNnuaGg89gF!prUV%q1f&<9PL)wU6Z5$rUc5MUlorxQP6fMnkA4Q&BQ5%2bq$i!v1@<07S^WL%_Fl#Gj%ijr}WQBg83GAc^OMMg!*xTvP0WL#8JQ8F&7sVEs2wN#Xpi&`owzsK5AQ7-N~%HR9^dyrqf8*_yH&WAr*$pG?2zqQbDRe28U7gx~_2_c|<@3pG@VB{CfHUITJ|9~W*ir14g6o$$KMUyNHCD_#$hRVwXO|&qS5>zsVQi4jxP)bnA7)l8$8ABOCC1WTfsOsjQ5mYjUGJ;CRP&Gj%W2l;-k}*_GP{|moCa7c#)e=-PhH42a8AG)Mm5iZUf=b3vXM#$~P-lWl%1~#5O3F}Yf|3f(_c%)vQYi(!9K}e1{Qe<jj3q_nf`JOEpFyNA_@Z)C@`apos+4MS%83#smW7<&P?#o3WOqV3#!bn{Nx3N*IVm@#nw;L8EEzW?Bd401l95x*P07f~xG5PqHMjGOoN8`LMouj^B_pSno05@J%T3A1spY0*<kWIgGIBa|Q!;Wob5k;MI&)JpayoNUGIBa|Q!;Y8a#K=rx^h!ea=LO;QgXU-Q&Muea#Q*TCqWl->Y`Cn5>B%0Fpa`VMoHYL_faV+87CPfaU*b&QW6|WImsv~<<%f6B_W0@Cs`-C(R;u%CgMimq`E{nsivf)oMe=gjFXI#l5vtzQZi0@bDR~Ynv#-oQcFomIjN?kWSmq}QZi1eDJdBzy}kN3%`GJ*<)kwuCFP`+l9F;#OG(K%simZ3ob>kNt$8_9Qc_O3Qc_Y*x>8b7PC8RkGEO>EQZi0@^YbCfNmoir%1Q4iDT!CUp`?^K=}JjSmct7rCGq|@l%#szP!d)B7ua0KQ2'
_R6T=None
_R6_DCV=0
def _rank6_tail_tab(eta=.185,c_bq=.08,m_a=8.6,c_up=14.66,df_fix=1e7):
	global _R6T,_R6_DCV
	if _R6T is not None:return _R6T
	import itertools,struct,zlib,base64,model_bn254_v6 as M_,v20_lat_b2 as V2,fd_bounds as FD_
	dat=M_.load_data()['descent'];ce={int(a):v for a,v in dat['cells'].items()};W6,N6,_=FD_._d6_tabs()
	h12=lambda S_:0 if S_<1 else(sum(W6[a]*N6[S_-a]for a in range(S_+1))-1)//2
	H12D=[0]+[h12(S_)-h12(S_-1)for S_ in range(1,46)]
	mu={1:1,2:-1,3:-1,4:0,5:-1,6:1};H12P=[sum(mu[d]*H12D[S_//(d*d)]for d in range(1,7)if S_>0 and S_%(d*d)==0)for S_ in range(46)]
	FP=V2.FP_CL;VD=[H.pi**(d/2.)/H.gamma(d/2.+1.)for d in range(13)]
	GMH=[1.,1.,H.sqrt(4./3.),H.sqrt(2.),2.,H.sqrt(8.),H.sqrt(64./3.),8.,16.]+[((2./H.pi)*(H.gamma(2.+m/2.)**(2./m)))**(m/2.)for m in range(9,13)]
	CL=H.sqrt(.67);iCL=1./CL;lCL=H.log(CL);CSR=H.sqrt(2.5);LLL_D0=.67**-5.5
	Z0_W=sum(1960.+FP[c]for c in range(12))+4.*sum(FP[c]for c in range(11))
	Z0_N=FP[0]+sum(1960.+FP[c]for c in range(1,12))+4.*sum(FP[c]for c in range(11))
	wk_w=[9.15,1960.+FP[0]]+[1960.+FP[k_-1]+4.*FP[k_-2]for k_ in range(2,12)]
	wk_n=[9.15,FP[0]]+[1960.+FP[k_-1]+4.*FP[k_-2]for k_ in range(2,12)]
	def mkcc(wk):
		wp=[sum(wk[:j+1])for j in range(12)];cc={}
		for m in range(1,13):
			mp={}
			for rs in range(m):
				for sub in itertools.combinations(range(m-1),rs):
					Ss=sub+(m-1,)
					if m<=6:tg=tuple(range(len(Ss)-1))+(m-1,)
					else:
						sl=[j for j in Ss if j<6];sh=[j for j in Ss if j>=6]
						tg=tuple(range(len(sl)))+tuple(range(6,6+len(sh)-1))+(m-1,)
					df=sum(Ss[a]-tg[a]for a in range(len(Ss)))
					mp[tg]=mp.get(tg,0.)+.5*VD[len(Ss)]*wp[Ss[0]]*(iCL**df)
			cc[m]=sorted(mp.items())
		return cc
	CC_W,CC_N=mkcc(wk_w),mkcc(wk_n)
	def bAm(m,ts):
		A_=[]
		for j in range(11):r=[0]*12;r[j]=1;r[j+1]=-1;A_.append(r)
		for t in range(7):
			if t!=ts:r=[0]*12;r[t]=1;r[ts]=-1;A_.append(r)
		for rk in range(1,12):A_.append([-1 if j<rk else 0 for j in range(12)])
		for t0 in range(1,12):dm=12-t0;r=[1 if t>=t0 else 0 for t in range(12)];r[ts]-=dm;A_.append(r)
		for t0 in range(1,12):A_.append([1 if t>=t0 else 0 for t in range(12)])
		A_.append([1]*12);A_.append([-1]*12);A_.append([1 if j==m-1 else 0 for j in range(12)])
		return A_
	raw=zlib.decompress(base64.b85decode(_R6_DUAL_B85));pos=0;nraw=len(raw)
	def ruv():
		nonlocal pos
		x=sh=0
		while 1:
			b_=raw[pos];pos+=1;x|=(b_&127)<<sh
			if b_<128:return x
			sh+=7
	dp={};dcv=0
	for ts in range(7):
		for m in range(1,13):
			Am=bAm(m,ts)
			for tg,_ in CC_W[m]:
				cv=[1 if j in tg else 0 for j in range(12)];nc=ruv();assert nc>=1;its=[]
				for _ in range(nc):
					Dl=ruv();np=ruv();assert Dl>0 and np>0;pr=[]
					for _ in range(np):i_=ruv();v_=ruv();assert 0<=i_<53 and v_>0;pr.append((i_,v_))
					for j in range(12):assert sum((-Am[i_][j])*v_ for i_,v_ in pr)==Dl*cv[j]
					its.append((Dl,tuple(pr)));dcv+=1
				dp[(ts,m,tg)]=its
	assert pos==nraw;_R6_DCV=dcv
	def mkpre(CC):
		pre={}
		for b in range(26,60):
			Sm=int(H.floor((eta*eta)*(((1<<b)-1)**(1./6.))))
			if Sm<1:continue
			plo,phi=float(1<<(b-1)),float((1<<b)-1);lS=[]
			for S_ in range(1,Sm+1):
				s=H.sqrt(S_);l7=max(s,(c_bq/s)*(plo**(1./6.)));bv=[-lCL]*11+[0.]*6
				for rk in range(1,12):bv.append(-(min(rk,6)*H.log(s)+max(0,rk-6)*H.log(l7)-H.log(GMH[rk])))
				for t0 in range(1,12):dm=12-t0;bv.append(H.log(GMH[dm])+dm*H.log(CSR*m_a))
				for t0 in range(1,12):dm=12-t0;bv.append(H.log(GMH[dm])+dm*H.log(c_up*(phi**(1./6.))/s))
				bv.append(H.log(phi));bv.append(-H.log(plo));tse=[]
				for ts in range(7):
					om={};tl=[]
					for m in range(1,13):
						for tg,cf in CC[m]:
							its=dp[(ts,m,tg)]
							if len(its)==1:
								Dl,pr=its[0];iD=1./Dl;ep=len(tg)+sum(v for i,v in pr if i==52)*iD;om[ep]=om.get(ep,0.)+cf*H.exp(sum(bv[i]*v for i,v in pr if i<52)*iD)
							else:tl.append([(len(tg)+sum(v for i,v in pr if i==52)/Dl,cf*H.exp(sum(bv[i]*v for i,v in pr if i<52)/Dl))for Dl,pr in its])
					tse.append((list(om.items()),tl))
				lS.append((S_,H12P[S_],tse))
			pre[b]=lS
		return pre
	pw,pn=mkcc_p=mkpre(CC_W),mkpre(CC_N)
	ae=sorted({ep for l in pw.values()for _,_,t in l for om,tl in t for ep,_ in om}|{ep for l in pw.values()for _,_,t in l for om,tl in t for op in tl for ep,_ in op});ei={e:k for k,e in enumerate(ae)}
	ix=lambda p:{b:[(S_,hd,[([(ei[e],cv)for e,cv in om],[[(ei[e],cv)for e,cv in op]for op in tl])for om,tl in t])for S_,hd,t in l]for b,l in p.items()}
	PW,PN=ix(pw),ix(pn);qm={r:59. for r in range(2,118)}
	for rw in dat['plan59']:
		if rw[1]>qm.get(rw[7],59.):qm[rw[7]]=float(rw[1])
	lzk=H.log2(sum(sum(abs(M_.ZK_NUM[i][x])*(3.**x)for x in range(6))for i in range(6)));lfc=H.log2(sum(sum(abs(M_.F_REC_COEFFS[d][x])*(3.**x)for x in range(6))for d in(0,2,4,6,8)));lcg=H.log2(abs(M_.U_BN254+1)*sum(abs(M_.W_COEFFS[x])*(3.**x)for x in range(len(M_.W_COEFFS)))+3.);cnm=H.sqrt((6.*125620./c_bq)/173221.)
	tb={};wbm={};mfm={}
	for Rv in range(35,118):
		qv=qm.get(Rv,215.);bb=[0.]*61;R1=Rv*1.002;rp=[R1**e for e in ae];ubm=H.log2(cnm*(2.**(qv/12.))*H.sqrt(35.))
		mfm[Rv]=(H.ceil(6.*(lfc+8.*(lzk+ubm))-48.*H.log2(3.)),H.ceil(6.*(lcg+2.*(lzk+ubm))-12.*H.log2(3.)))
		for b in PW:
			sb=0.
			for(S_,hd,tw),(_,_,tn)in zip(PW[b],PN[b]):
				un=Rv>LLL_D0*H.sqrt(S_);ts=tn if un else tw;z0=Z0_N if un else Z0_W
				ubS=H.log2(cnm*(2.**(qv/12.))*H.sqrt(S_));du=H.ceil(6.*(lfc+8.*(lzk+ubS))-48.*H.log2(3.))//(b-1)+H.ceil(6.*(lcg+2.*(lzk+ubS))-12.*H.log2(3.))//(b-1)
				mx=0.
				for om,tl in ts:
					tt=z0
					for k_,cv in om:tt+=cv*rp[k_]
					for op in tl:v0=op[0][1]*rp[op[0][0]];v1=op[1][1]*rp[op[1][0]];tt+=v0 if v0<v1 else v1
					if tt>mx:mx=tt
				if Rv in(35,46,58,60,68,80,94,104):wbm[(Rv,b,S_)]=mx
				if mx>df_fix:sb+=hd*du*(mx-df_fix)
			bb[b]=sb
		tb[Rv]=bb
	_R6T=(tb,wbm,mfm);return _R6T
def _verify_oh_bounds(M_,G6,sq_list,sqr):
	hc=M_.H_COEFFS;rts=[.4+(.9j**(k+1))*(1.1+.2*k)for k in range(6)]
	for _ in range(120):
		for i in range(6):
			z=rts[i];pz=sum(hc[k]*(z**k)for k in range(7));pr=1.
			for j in range(6):
				if j!=i:pr*=(z-rts[j])
			rts[i]-=pz/pr
	ew=lambda a,z:sum(M_.ZK_NUM[a][k]*(z**k)for k in range(6))/3.
	T2=[[sum((ew(a,z)*ew(b,z).conjugate()).real for z in rts)for b in range(6)]for a in range(6)]
	Mt=[[G6[r][c]-125620.*T2[r][c]for c in range(6)]for r in range(6)];g6t2=True
	for k in range(6):
		if Mt[k][k]<=0:g6t2=False;break
		for r in range(k+1,6):
			f_=Mt[r][k]/Mt[k][k]
			for c in range(k,6):Mt[r][c]-=f_*Mt[k][c]
	ZK=[[F(x,3)for x in r]for r in M_.ZK_NUM];ag=[ZK[r][:]+[F(int(r==c))for c in range(6)]for r in range(6)]
	for k in range(6):
		pv=next(r for r in range(k,6)if ag[r][k]);ag[k],ag[pv]=ag[pv],ag[k];f_=ag[k][k]
		for j in range(12):ag[k][j]/=f_
		for r in range(6):
			if r!=k and ag[r][k]:
				f2=ag[r][k]
				for j in range(12):ag[r][j]-=f2*ag[k][j]
	ZKi=[r[6:]for r in ag]
	def mm(v6):
		px=[sum(v6[i]*M_.ZK_NUM[i][k]for i in range(6))for k in range(6)]
		return[[int(sum(F(x,9)*ZKi[k][c]for k,x in enumerate(M_._mh_int(M_.ZK_NUM[a],px))))for c in range(6)]for a in range(6)]
	pool=[((1,0,0,0,0,0),mm((1,0,0,0,0,0))),((0,1,0,0,0,0),mm((0,1,0,0,0,0))),((0,0,1,0,0,0),mm((0,0,1,0,0,0))),((0,0,0,0,1,0),mm((0,0,0,0,1,0))),((1,-1,0,-1,0,0),mm((1,-1,0,-1,0,0))),((1,-1,-1,-1,1,-1),mm((1,-1,-1,-1,1,-1))),((0,0,1,0,0,1),mm((0,0,1,0,0,1))),((1,-1,0,0,0,0),mm((1,-1,0,0,0,0))),((1,0,-1,0,0,0),mm((1,0,-1,0,0,0))),((0,1,0,1,0,0),mm((0,1,0,1,0,0))),((1,-1,-1,0,0,0),mm((1,-1,-1,0,0,0))),((0,1,1,0,0,0),mm((0,1,1,0,0,0))),((1,0,-1,0,0,-1),mm((1,0,-1,0,0,-1)))]
	def opub(A_):
		S_=[[float(sum(A_[k][i]*A_[k][j]for k in range(12)))for j in range(12)]for i in range(12)]
		for _ in range(4):S_=[[sum(S_[i][k]*S_[k][j]for k in range(12))for j in range(12)]for i in range(12)]
		return sum(S_[i][i]for i in range(12))**(1./32.)
	mcb=999.;mma=0.;ok=g6t2
	for q,s_,r_ in sq_list:
		Bq=sqr(q,s_,r_);ag=[[F(Bq[r][c])for c in range(12)]+[F(int(r==c))for c in range(12)]for r in range(12)]
		for k in range(12):
			pv=next(r for r in range(k,12)if ag[r][k]);ag[k],ag[pv]=ag[pv],ag[k];f_=ag[k][k]
			for j in range(24):ag[k][j]/=f_
			for r in range(12):
				if r!=k and ag[r][k]:
					f2=ag[r][k]
					for j in range(24):ag[r][j]-=f2*ag[k][j]
		Bqi=[r[12:]for r in ag]
		BG=[[sum(Bq[r][k]*G6[k][c]for k in range(6))for c in range(6)]+[sum(Bq[r][6+k]*G6[k][c]for k in range(6))for c in range(6)]for r in range(12)]
		Gr=[[float(sum(BG[r][k]*Bq[c][k]for k in range(12)))for c in range(12)]for r in range(12)]
		for _ in range(3):Gr=[[sum(Gr[i][k]*Gr[k][j]for k in range(12))for j in range(12)]for i in range(12)]
		cb=(6.*125620./(sum(Gr[i][i]for i in range(12))**.125))*(q**(1./6.));mcb=min(mcb,cb)
		ops=[]
		for v6,Mx in pool:
			BM=[[sum(Bq[r][k]*Mx[k][c]for k in range(6))for c in range(6)]+[sum(Bq[r][6+k]*Mx[k][c]for k in range(6))for c in range(6)]for r in range(12)]
			Ai=[[sum(BM[r][k]*Bqi[k][c]for k in range(12))for c in range(12)]for r in range(12)]
			if not all(Ai[r][c].denominator==1 for r in range(12)for c in range(12)):ok=False;break
			ops.append((opub([[int(Ai[r][c])for c in range(12)]for r in range(12)]),v6))
		ops.sort();rm=[];m6=0.
		for op,v6 in ops:
			tt=[list(map(F,rw))for rw in rm]+[list(map(F,v6))];rk=0
			for col in range(6):
				pv=next((r for r in range(rk,len(tt))if tt[r][col]),None)
				if pv is None:continue
				tt[rk],tt[pv]=tt[pv],tt[rk]
				for r in range(rk+1,len(tt)):
					f_=tt[r][col]/tt[rk][col]
					for j in range(col,6):tt[r][j]-=f_*tt[rk][j]
				rk+=1
			if rk>len(rm):rm.append(v6);m6=max(m6,op)
			if len(rm)==6:break
		mma=max(mma,m6)
	return bool(ok and mcb>=.08 and mma<=8.6),g6t2,mcb,mma
