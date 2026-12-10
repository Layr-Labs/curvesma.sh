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
def verify_cells_theta(desc_data,rmax=117):
	W='plan59';J=desc_data;B=rmax;from math import sumprod as X,pi as Y,sqrt;A=B*B;H=[0]*(A+1);D=0
	while D*D<=A:H[D*D]+=1 if D==0 else 2;D+=1
	N=[A for(A,B)in enumerate(H)if B];I=[0]*(A+1)
	for E in N:
		for K in N:
			if E+K>A:break
			I[E+K]+=H[E]*H[K]
	def O(a,b):B='little';C=lambda a:int.from_bytes(b''.join(A.to_bytes(5,B)for A in a),B);D=(C(a)*C(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),B);return[int.from_bytes(D[5*A:5*A+5],B)for A in range(A+1)]
	P=O(O(I,I),I);L=[0]*(A+1);Q=0
	for E in range(A+1):Q+=P[E];L[E]=Q
	M={A:(X(P[:A*A+1],L[A*A::-1])-1)//2 for A in range(2,B+1)};F={int(A):B for(A,B)in J['cells'].items()};C=sorted(A for A in F if 2<=A<=B);R=all(F[A]==M[A]for A in C);G=sorted({A[7]for A in J[W]});S=all(type(A)is int and A in F and 2<=A<=B for A in G);T=dict(F);T[C[len(C)//2]]+=1;U=not all(T[A]==M[A]for A in C);V=all(L[A*A]<=Y**3/6.*(A+sqrt(6.)/2.)**6 for A in range(2,B+1));return dict(ok=R and S and U and V and len(C)>=len(G),na6_gauss_ub_ok=V,keys_checked=len(C),rmax=B,largest_key_checked=C[-1],all_keys_exact=R,plan_rows=len(J[W]),plan_radii=len(G),plan_radius_min=G[0],plan_radius_max=G[-1],plan_radii_all_checked_keys=S,control_off_by_one_detected=U,unchecked_keys_above_rmax=[A for A in sorted(F)if A>B],cells4=F[4],cells4_theta=M[4])
def verify_descent_b2_fp_dfs(M,DESC,seed=20261210):
	t0=time.time();import v20_lat_b2 as V20;rng=random.Random(seed);dat=M.load_data();wits=M.load_witnesses();cells={int(a):v for a,v in dat['descent']['cells'].items()};G6=M.build_exact_int_geom(dat['t4_geom'])[0];I6=[[1 if i==j else 0 for j in range(6)]for i in range(6)];FP=V20.FP_CL;AE=V20.AE;Av14=((9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16));DFS_FIX=9000000.;LEAF_IR=9.
	def sq_red(q,s,rho):
		i3=pow(3,-1,q);sp=[1]
		for _ in range(5):sp.append(sp[-1]*s%q)
		zv=[sum(M.ZK_NUM[b][a]*sp[a]for a in range(6))*i3%q for b in range(6)];hv=zv+[(-rho*a)%q for a in zv];i0=pow(hv[0],-1,q);hq=q>>1
		Bm=[[q if j==0 else 0 for j in range(12)]]+[[((-hv[i]*i0%q)-(q if (-hv[i]*i0%q)>hq else 0))if j==0 else(1 if j==i else 0)for j in range(12)]for i in range(1,12)]
		return DESC.bareiss_lll_12d(Bm,G6,1,1,False,11,40,((9,10),))
	sq_f=[sq_red(M.b62d(q),M.b62d(s),M.b62d(r))for sd,q,s,r in wits['special_q']if sd=='f'];sq_g=[sq_red(M.b62d(q),M.b62d(s),M.b62d(r))for sd,q,s,r in wits['special_q']if sd=='g'];sq_all=[x for pr in zip(sq_f,sq_g)for x in pr]
	sig=[F(a,3)for a in M.SIGMA_NUM];pws=[[F(1)]+[F(0)]*5,sig]
	for _ in range(4):pws.append(M._pmul_h_q(pws[-1],sig))
	SM=tuple(tuple(int(3*pws[j][i])for j in range(6))for i in range(6));sp_fn=H.sumprod
	def ng_ab(av,bv):
		pa=tuple(sum(av[j]*M.ZK_NUM[j][i]for j in range(6))for i in range(6));pb=tuple(sum(bv[j]*M.ZK_NUM[j][i]for j in range(6))for i in range(6));p2=tuple(x//3 for x in M._mh_int(pa,pa));q2=tuple(x//3 for x in M._mh_int(pb,pb));wp=M._mh_int(M.W_COEFFS,p2);u=M.U_BN254;gv=tuple((u+1)*wp[i]+2*p2[i]+q2[i]for i in range(6));b1=tuple(sp_fn(rw,gv)for rw in SM);b2=tuple(sp_fn(rw,b1)for rw in SM);cc=M._mh_int(M._mh_int(gv,b1),b2);a=-cc[2]//27;d=cc[0]//27-2*a;return(d*d+2*a*a)//729
	rch=[];sps=M._primes_upto(2000)
	for Bq in sq_all:
		if len(rch)>=2:break
		for r0 in range(4):
			for r1 in range(r0+1,6):
				vv=[Bq[r0][i]+Bq[r1][i]for i in range(12)];av,bv=vv[:6],vv[6:]
				if not any(av)or not any(bv):continue
				rm=abs(ng_ab(av,bv))
				for sp_ in sps:
					while rm%sp_==0:rm//=sp_
				if rm.bit_length()>=60 and M._isp(rm):
					for sr in V20.Y(rm):
						a0,b0=V20.DY(av,sr,rm),V20.DY(bv,sr,rm)
						if b0==0 or a0==0:continue
						rr=a0*pow(b0,-1,rm)%rm;wv=V20._eval_poly(M.W_COEFFS,sr,rm)
						if(((M.U_BN254+1)*wv+2)*rr*rr+1)%rm==0:rch.append((rm.bit_length(),sq_red(rm,sr,rr)));break
					if len(rch)>=2:break
			if len(rch)>=2:break
	def pb(Bq,p,sp_,rp):
		i3=pow(3,-1,p);sp=[1]
		for _ in range(5):sp.append(sp[-1]*sp_%p)
		zv=[sum(M.ZK_NUM[b][a]*sp[a]for a in range(6))*i3%p for b in range(6)];hp=zv+[(-rp*a)%p for a in zv];cc=[sp_fn(Bq[j],hp)%p for j in range(12)];pv=next((j for j in range(12)if cc[j]),-1)
		if pv<0:return None,None
		ip=pow(cc[pv],-1,p);hp2=p>>1;Bp=[]
		for j in range(12):
			rw=[0]*12
			if j==pv:rw[pv]=p
			else:rw[j]=1;v=(-cc[j]*ip)%p;rw[pv]=v-p if v>hp2 else v
			Bp.append(rw)
		if pv:Bp[0],Bp[pv]=Bp[pv],Bp[0]
		return Bp,hp
	def nx_p(nb):
		while True:
			p=rng.randrange(1<<(nb-1),1<<nb)|1
			if not M._isp(p):continue
			r=V20._find_root_h(p)
			if r is not None:return p,r
	def run_dfs(Br,R,collect=False):
		Gm=[[sp_fn(Br[i],Br[j])for j in range(12)]for i in range(12)];T=R*R;Bd,Vm=K(Gm);lt=[[(Vm[a][c]<<32)//Bd[c+1]for a in range(c+1,12)]for c in range(12)];l10=lt[0][0];l0h=lt[0][1:];Xm=[min(M64,(Bd[a+1]<<64)//(Bd[a]*T))for a in range(12)];mm=[((Bd[a]*T<<38)+Bd[a+1]-1)//Bd[a+1]for a in range(12)];Ib=[0]*12
		for d in range(11,-1,-1):Ib[d]=H.isqrt((Bd[d]*T+Bd[d+1]-1)//Bd[d+1])+1+sum((Ib[a]+1)//2 for a in range(d+1,12))
		nn=[sum(Ib[a]for a in range(c+1,12))+1 for c in range(12)];Sv=(Bd[2]<<38)//(Bd[1]*T);tS=2*Sv;oo=[Bd[a+1]>=T*Bd[a]for a in range(12)];m0,N0,X1,o0=mm[0],nn[0],Xm[1],oo[0];N0W=W-1-N0;Fv=[0]*12;BY=[0]*12;Cb=[0]*12;exn=0;hts=0;ers=0;chk=0;pts=[];u40=1<<40
		def J(lv,rem,az):
			nonlocal exn,hts,ers,chk;BY[lv]+=1;Kc=-sp_fn(lt[lv],Fv[lv+1:])if lv<11 else 0
			if oo[lv]:
				exn+=1;pe=sum(Vm[a][lv]*Fv[a]for a in range(lv+1,12));ae_=T*Bd[lv]*Bd[lv+1];be_=rem*ae_;Le,Me=divmod(-pe,Bd[lv+1])
				if Me==0 and rem==j and Bd[lv+1]==T*Bd[lv]and(not az or Le-1>=0):Fv[lv]=Le-1;J(lv-1,0,az and Le-1==0)
				for De,ce in((Le,Me),(Le+1,Bd[lv+1]-Me)):
					if az and De<0:continue
					de=j*ce*ce
					if de<=be_:Fv[lv]=De;J(lv-1,(be_-de)//ae_,az and De==0)
				Fv[lv]=0;return
			qr=(rem*mm[lv]>>64)+1
			if qr<1 or qr>=u40:ers+=1;return
			al=qr-1;bl=64-al.bit_length();ev=AE[bl<<11|(al<<(bl&63)&M64)>>53];Nk=nn[lv];H0=(1 if lv==0 else 0)if az else(Kc-Nk-ev+W-1)>>32;O0=(Kc+Nk+ev)>>32
			if H0>O0:return
			if lv==0:
				hts+=O0-H0+1
				if collect:
					for Dv in range(H0,O0+1):Fv[0]=Dv;pts.append(tuple(Fv))
			elif lv==1 and not o0:
				Ml=O0-H0+1
				if Ml>937:ers+=1
				Rf=abs((H0<<32)-Kc)>>13;U_=rem+(2*Ml*Nk*Sv>>32)+2+937*(O0-H0)+1-(Rf*Rf*X1>>64);fc=((2*H0+1)*W-2*Kc)*Sv>>32;j0=-sp_fn(l0h,Fv[2:])-l10*H0;b0c=c0c=hl=0
				for Dv in range(H0,O0+1):
					if U_>=0:
						b0c+=1;q0=U_*m0>>64
						if q0>=u40-1:ers+=1
						else:
							bl0=64-q0.bit_length();e0=AE[bl0<<11|(q0<<(bl0&63)&M64)>>53];H1=1 if(az and Dv==0)else(j0+N0W-e0)>>32;O1=(j0+N0+e0)>>32
							if H1<=O1:
								dhl=O1-H1+1;hl+=dhl
								if dhl>128:chk+=(dhl-1)>>7
								if collect:
									Fv[1]=Dv
									for D0 in range(H1,O1+1):Fv[0]=D0;pts.append(tuple(Fv))
					else:c0c+=1
					U_-=fc;fc+=tS;j0-=l10
				BY[0]+=b0c;Cb[0]+=c0c;hts+=hl
			elif lv==1:
				Ml=O0-H0+1
				if Ml>937:ers+=1
				Rf=abs((H0<<32)-Kc)>>13;U_=rem+(2*Ml*Nk*Sv>>32)+2+937*(O0-H0)+1-(Rf*Rf*X1>>64);fc=((2*H0+1)*W-2*Kc)*Sv>>32
				for Dv in range(H0,O0+1):
					if U_>=0:Fv[1]=Dv;J(0,U_,az and Dv==0)
					else:Cb[0]+=1
					U_-=fc;fc+=tS
			else:
				Xk=Xm[lv]
				for Dv in range(H0,O0+1):
					gd=abs((Dv<<32)-Kc);Rd=(gd-Nk if gd>Nk else 0)>>13;id_=Rd*Rd*Xk>>64
					if id_<=rem:Fv[lv]=Dv;J(lv-1,rem-id_,az and Dv==0)
					else:Cb[lv-1]+=1
			Fv[lv]=0
		J(11,j,True);tr=sum(FP[c]*(BY[c]+Cb[c])for c in range(12))+1960*exn+4*chk;return tr+LEAF_IR*hts,hts,exn,ers,pts,Gm
	M64=(1<<64)-1;miss=pberr=refn=smerr=acerr=0;ovm=-1.
	def _gpos(v):
		for x in v:
			if x:return x>0
		return True
	def _boff(b6):
		if not any(b6):return 0
		p=_gpos(b6);c=b6 if p else tuple(-x for x in b6);rk=1+sum((x+105)*(211**i)for i,x in enumerate(c));return(rk<<1)|(0 if p else 1)
	def _emit_decode(u):
		ua,ub=tuple(u[:6]),tuple(u[6:])
		ob=_boff(ub)
		if not any(ua):return(ua,ob>>1 if ob>=2 else 0)
		if _gpos(ua):return(ua,0 if ob<2 else ob)
		ob2=ob^1;return(tuple(-x for x in ua),0 if ob2<2 else ob2)
	for idx,(Rs,nb)in enumerate(((5,18),(6,22),(7,24),(8,27))):
		Bq=sq_all[idx];p,sp_=nx_p(nb);rp=rng.randrange(1,p);Bp,hp=pb(Bq,p,sp_,rp);Br=DESC.bareiss_lll_12d(Bp,I6,1,1,False,9,32,Av14[1:]);_,h0,_,er,pts,Gm=run_dfs(Br,Rs,True);smerr+=er;rf=set(O(v)for v in b(Gm,Rs*Rs)if any(v));gt=set(O(v)for v in pts);miss+=len(rf-gt);refn+=len(rf)
		for v in pts:
			uv=[sum(v[a]*Br[a][c]for a in range(12))for c in range(12)];ab=[sum(uv[a]*Bq[a][c]for a in range(12))for c in range(12)]
			if sp_fn(ab,hp)%p:pberr+=1
			if _emit_decode(uv)!=_emit_decode([-x for x in uv]):acerr+=1
			ovm=max(ovm,sp_fn(uv,uv)/(Rs*Rs)-1.)
	suite=((35,42,1),(45,46,1),(58,50,1),(58,51,1),(68,53,1),(68,54,1),(80,56,1),(80,57,1),(95,59,1),(104,59,1));regs=[];pk=[];hd_mn=9.;hd_mx=0.;tot_er=smerr;ex_tot=0;bi=0
	for(Rs,nb,nl)in suite:
		vs=[];hs=ehs=0.
		for _ in range(nl):
			Bq=sq_all[bi%len(sq_all)];bi+=1;p,sp_=nx_p(nb);rp=rng.randrange(1,p);Bp,_=pb(Bq,p,sp_,rp);Br=DESC.bareiss_lll_12d(Bp,I6,1,1,False,9,32,Av14[1:]);tot,h0,exn,er,_,_=run_dfs(Br,Rs);eh=cells[Rs]/p;v=max(0.,tot-DFS_FIX)/eh;vs.append(v);pk.append(v);hs+=h0;ehs+=eh;tot_er+=er;ex_tot+=exn
		hd=hs/ehs;hd_mn=min(hd_mn,hd);hd_mx=max(hd_mx,hd);regs.append(dict(R=Rs,b=nb,n=nl,h_over_eh=round(hd,4),mean=round(sum(vs)/nl,2),max=round(max(vs),2)))
	sp_vs=[]
	for _ in range(2):
		Bq=sq_all[bi%len(sq_all)];bi+=1;p,sp_=nx_p(54);rp=rng.randrange(1,p);Bp,_=pb(Bq,p,sp_,rp);Br=DESC.bareiss_lll_12d(Bp,I6,1,1,False,9,32,Av14[1:]);tot,h0,exn,er,_,_=run_dfs(Br,58);sp_vs.append(max(0.,tot-DFS_FIX)/(cells[58]/p));tot_er+=er;ex_tot+=exn
	rc_vs=[]
	for bts,Bq in rch:
		p,sp_=nx_p(51);rp=rng.randrange(1,p);Bp,_=pb(Bq,p,sp_,rp);Br=DESC.bareiss_lll_12d(Bp,I6,1,1,False,9,32,Av14[1:]);tot,h0,exn,er,_,_=run_dfs(Br,58);rc_vs.append(max(0.,tot-DFS_FIX)/(cells[58]/p));tot_er+=er;ex_tot+=exn
	mu_p=sum(pk)/len(pk);se_p=H.sqrt(sum((x-mu_p)**2 for x in pk)/(len(pk)-1)/len(pk));ub_p=mu_p+3.*se_p;ub_p_hi=H.ceil(ub_p*100.)/100.;mx_rm=max(r['mean']for r in regs);rc_mu=sum(rc_vs)/max(1,len(rc_vs));sp_mu=sum(sp_vs)/len(sp_vs);ps_ok=19250000+DFS_FIX<=DESC.PAIR_SETUP;lf_ok=6.+1.272+1.<=LEAF_IR;ok=bool(miss==0 and pberr==0 and acerr==0 and tot_er==0 and ovm<=.0024 and ps_ok and lf_ok and len(rch)==2 and ub_p_hi<=DESC.SIEVE_HIT and rc_mu<=DESC.SIEVE_HIT and sp_mu<=1. and .99<=hd_mn and hd_mx<=1.01)
	return dict(ok=ok,seed=seed,lll_stages=14,lll_delta='15/16',pair_setup_wc_ir=19250000,dfs_fixed_ir=int(DFS_FIX),pair_setup_budget=int(DESC.PAIR_SETUP),pair_setup_ok=ps_ok,leaf_ir=LEAF_IR,leaf_emit9_drain_neg_ir=8.272,sieve_hit_budget=DESC.SIEVE_HIT,small_ball_ref_pts=refn,missed_true_hits=miss,pullback_equiv_errs=pberr,antipodal_canon_errs=acerr,u40_or_m_errs=tot_er,exact_nodes_total=ex_tot,small_ball_max_over=round(ovm,6),peak_lattices=len(pk),peak_pooled_mean=round(mu_p,2),peak_pooled_se=round(se_p,2),peak_pooled_ub3=ub_p_hi,max_regime_mean=round(mx_rm,2),hit_density_min_max=[round(hd_mn,4),round(hd_mx,4)],sparse_58_54_mean=round(sp_mu,2),reached_child_bits=[x[0]for x in rch],reached_child_mean=round(rc_mu,2),regimes=regs,seconds=round(time.time()-t0,3))
