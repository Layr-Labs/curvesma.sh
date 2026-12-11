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
WORK_CAP=32.;WORK_TOL=0.;EID_N=192;EID_CAL_N=512;EID_CAL_CAP=2.;EID_CAL_DELTA=1e-6;EID_CAL_SEED=20261212;EST_CAP=64
import base64 as _B64,lzma as _Z
_JS=tuple(map(float,'54.4,59,66,67,70,71,72,73,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,119,125,127,128,129,130,131,132,133,137,141,144,148,150,156,157,164,170,175'.split(',')))
_d=_Z.decompress(_B64.b64decode('XQAAAAT//////////wARgFJSLg12+D7qbJcT6yZF/4t0sIceYlY9V7V3HhaepAqpgav84PqdWdd/TfN27Ej75o8EKeY7ZxX/LGPvVMHwr1U/es6tGWjCdrQRBwBqblONXcFokU1jmZJCmDlJBO5Iho9ya/p+M8pN7HSaHeZjH9LRWY4T2lROKi6g3iEGKCLA64kdXazjNG5K9th7oWkfGwMq5BoupWuBV4i2IK5rPWVFYiF3Dd86VFLEX6LMUK1lxbAiUfuhhTVVMM0pNsVMl7lBttaq46wpz1MTPgYT4eQoeis35z34cFkknT6borNMXYKH6h9V2sChdYv7I951ShBc99R6bgZy4M1/3RLO1lu9fjg92sjPZQxo6pg1wNrlvEBSg6EeHurQCWaFBw85xEGPCEm/X/Wf3aX4FmhHQYvWEfatmgFk2Kc0lFV33ofP101+1jWRSG79pzhXDnJhykqizaDAz5Fl1lKzFSyA4gUZIM1D4hsRjtj9hnORRUVtl2vwQ4VZzbGxgcqn3n2TbcclDXscxkCtSsG+LvQHjv7qkIqoGXNCOtTZItd8QZHt3JsE403wsfIjqre2rerundMuRbvAPyvIdzP+juapflh3Yq35EWR40TE9Oh23Vw006CzL2b0jqBflezNDJ249tTrI0UenDX7wluTPNy+W9cm4MhQL/tXhaJVwWxEM6lg8+CIMt6OmJoZh62GEHcmulr+ZHlGqwRcv4C0OL7t7QEP8qfQrRMlFRVcDyIVdLhz/XSVWPZGQsiXMMSl1P9p8Zn01teXxf+P8aAW5mJ3A0NGjOrb+pFtScPy02ukSdqB0CJfREfp1xn54Xpm3wTFJo6lfEPLnI552P5CdAkckaZ7xvbYcY7pjfRfEHdY7AqBVaCx+b67CLsYoK4b+OpHImaoy8SGrGRdDvcM1vpTY4Q19/Ktqmd+NMLu2ZlOdu3sHIB6jUYnUJR2HJUfmrA9Nhjp5Ih8o9cNydHJxJ3PbqaK2UVB0gmLoWeukhR1jBSQatsHNHOw7/zFEbBTSi47nbvmQiTSp2yhJg/okzAKmKLJxhWXEg8Jl7CvMyZQCXKtzFNEf8x63+CO+inbETMf2Het2N+D4i6R57WGIwFVaR00f/4KYAAA='))
WORK_CAP=32.;WORK_TOL=0.;EID_N=192;EID_CAL_N=512;EID_CAL_CAP=2.;EID_CAL_DELTA=1e-6;EID_CAL_SEED=20261212;EST_CAP=64;UCB_MULT=1.;DFS_FIX_CFG=4000000.;AQ_CFG=4000000.
WORK_SH={}
for _i in range(0,len(_d),3):
	_r,_j,_s=_d[_i],_JS[_d[_i+1]],_d[_i+2];WORK_SH[(float(_r),_j)]=_s/8.
EID_CAL={('cr',i):1.76 for i in range(1,19)if i!=13};EID_CAL.update({('pcr',i):1.76 for i in range(4)});EID_CAL['pcr',2]=1.71
# Non-gating EID_CAL replay floors (45 nodes, N=512, cap 2, seed 20261212).
EID_AY={('f',58.2,58.3):8.589245988322837e-19,('f',61.0,61.25):9.063817553456057e-16,('f',61.5,61.75):8.461499851648126e-16,('f',66.75,67.0):1.078217736189373e-16,('f',70.5,70.75):2.4238814421045476e-17,('f',77.0,77.25):1.7789872825793044e-18,('f',90.5,90.75):1.5038205998489023e-20,('g',59.0,59.25):2.2086014623947373e-15,('g',59.25,59.5):1.5692989458308657e-15,('g',64.5,64.75):2.0950979002624263e-16,('g',65.75,66.0):1.4059524525478874e-16,('g',67.25,67.5):7.824675152389465e-17,('g',67.75,68.0):5.509052547359248e-17,('g',68.0,68.25):5.185560060197791e-17,('g',71.25,71.5):1.2824491268148466e-17,('g',74.75,75.0):2.833376057257533e-18,('g',75.5,75.75):2.200367136301952e-18,('g',78.0,78.25):7.107623673870766e-19}
D1=frozenset(map(float,'25,26,27.5,28.7,30,32,33.2,34.5,35.8,37.2,39,41,43,45,47.5,50,52.2,54.4,56.7,59'.split(',')))
del _B64,_Z,_JS,_d,_i,_r,_j,_s
def make_dfs_est(FP,AE,LEAF_IR=9.):
	def run(Br,R,cap=104,rng=None,exact=False):
		if rng is None:rng=random.Random(1)
		Gm=[[E(a*b for a,b in zip(Br[i],Br[k]))for k in A(12)]for i in A(12)];T=R*R;Bd,Vm=K(Gm);lt=[[(Vm[a][c]<<32)//Bd[c+1]for a in A(c+1,12)]for c in A(12)];l10=lt[0][0];l0h=lt[0][1:];Xm=[min(M,(Bd[a+1]<<64)//(Bd[a]*T))for a in A(12)];mm=[((Bd[a]*T<<38)+Bd[a+1]-1)//Bd[a+1]for a in A(12)];Ib=[0]*12
		for d in A(11,-1,-1):Ib[d]=H.isqrt((Bd[d]*T+Bd[d+1]-1)//Bd[d+1])+1+sum((Ib[a]+1)//2 for a in A(d+1,12))
		nn=[sum(Ib[a]for a in A(c+1,12))+1 for c in A(12)];Sv=(Bd[2]<<38)//(Bd[1]*T);tS=2*Sv;oo=[Bd[a+1]>=T*Bd[a]for a in A(12)];m0,N0,X1,o0=mm[0],nn[0],Xm[1],oo[0];N0W=W-1-N0;states=[([0]*12,j,True,1.)];tr=hts=exn=ers=chk=0.
		for lv in A(11,-1,-1):
			children=[]
			for Fv,rem,az,w in states:
				tr+=FP[lv]*w;Kc=-sum(lt[lv][a]*Fv[lv+1+a]for a in A(11-lv))if lv<11 else 0
				if oo[lv]:
					exn+=w;tr+=1960*w;pe=sum(Vm[a][lv]*Fv[a]for a in A(lv+1,12));ae_=T*Bd[lv]*Bd[lv+1];be_=rem*ae_;Le,Me=divmod(-pe,Bd[lv+1])
					if lv==0:
						for De,ce in ((Le,Me),(Le+1,Bd[lv+1]-Me)):
							if az and De<0:continue
							if j*ce*ce<=be_:hts+=w
						continue
					if Me==0 and rem==j and Bd[lv+1]==T*Bd[lv] and (not az or Le-1>=0):Fv[lv]=Le-1;children.append((Fv[:],0,az and Le-1==0,w))
					for De,ce in ((Le,Me),(Le+1,Bd[lv+1]-Me)):
						if az and De<0:continue
						de=j*ce*ce
						if de<=be_:Fv[lv]=De;children.append((Fv[:],(be_-de)//ae_,az and De==0,w))
					Fv[lv]=0;continue
				qr=(rem*mm[lv]>>64)+1
				if qr<1 or qr>=1<<40:ers+=w;continue
				al=qr-1;bl=64-al.bit_length();ev=AE[bl<<11|(al<<(bl&63)&M)>>53];Nk=nn[lv];H0=(1 if lv==0 else 0)if az else (Kc-Nk-ev+W-1)>>32;O0=(Kc+Nk+ev)>>32
				if H0>O0:continue
				if lv==0:hts+=w*(O0-H0+1);continue
				if lv==1 and not o0:
					Ml=O0-H0+1
					if Ml>937:ers+=w
					Rf=abs((H0<<32)-Kc)>>13;U_=rem+(2*Ml*Nk*Sv>>32)+2+937*(O0-H0)+1-(Rf*Rf*X1>>64);fc=((2*H0+1)*W-2*Kc)*Sv>>32;j0=-sum(l0h[a]*Fv[2+a]for a in A(10))-l10*H0;b0c=c0c=hl=0
					for Dv in A(H0,O0+1):
						if U_>=0:
							b0c+=1;q0=U_*m0>>64
							if q0>=(1<<40)-1:ers+=w
							else:
								bl0=64-q0.bit_length();e0=AE[bl0<<11|(q0<<(bl0&63)&M)>>53];H1=1 if(az and Dv==0)else(j0+N0W-e0)>>32;O1=(j0+N0+e0)>>32
								if H1<=O1:
									dhl=O1-H1+1;hl+=dhl
									if dhl>128:chk+=(dhl-1)>>7
						else:c0c+=1
						U_-=fc;fc+=tS;j0-=l10
					tr+=FP[0]*w*(b0c+c0c)+4*w*chk;hts+=w*hl;continue
				if lv==1:
					Ml=O0-H0+1
					if Ml>937:ers+=w
					Rf=abs((H0<<32)-Kc)>>13;U_=rem+(2*Ml*Nk*Sv>>32)+2+937*(O0-H0)+1-(Rf*Rf*X1>>64);fc=((2*H0+1)*W-2*Kc)*Sv>>32
					for Dv in A(H0,O0+1):
						if U_>=0:Fv[1]=Dv;children.append((Fv[:],U_,az and Dv==0,w))
						else:tr+=FP[0]*w
						U_-=fc;fc+=tS
					Fv[1]=0;continue
				Xk=Xm[lv]
				for Dv in A(H0,O0+1):
					gd=abs((Dv<<32)-Kc);Rd=(gd-Nk if gd>Nk else 0)>>13;id_=Rd*Rd*Xk>>64
					if id_<=rem:Fv[lv]=Dv;children.append((Fv[:],rem-id_,az and Dv==0,w))
					else:tr+=FP[lv-1]*w
				Fv[lv]=0
			if lv==0:break
			N=len(children)
			if not exact and N>cap:
				ix=rng.sample(A(N),cap);fac=N/cap;states=[(children[i][0],children[i][1],children[i][2],children[i][3]*fac)for i in ix]
			else:states=children
			if not states:break
		return tr+LEAF_IR*hts,hts,exn,ers
	return run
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
def verify_descent_b2_fp_dfs(M,DESC,seed=20261210,calibrate=False,target_js=None):
	t0=time.time();import v20_lat_b2 as V20,h5_evidence as HE;rng=random.Random(seed);dat=M.load_data();wits=M.load_witnesses();cells={int(a):v for a,v in dat['descent']['cells'].items()};G6=M.build_exact_int_geom(dat['t4_geom'])[0];I6=[[1 if i==j else 0 for j in range(6)]for i in range(6)];FP=V20.FP_CL;AE=V20.AE;Av13=((9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25));DFS_FIX=DFS_FIX_CFG;LEAF_IR=9.;ST=Av13[1:]
	sp_fn=H.sumprod
	def h0_of(q,s,rho):
		i3=pow(3,-1,q);sp=[1]
		for _ in range(5):sp.append(sp[-1]*s%q)
		zv=[sum(M.ZK_NUM[b][a]*sp[a]for a in range(6))*i3%q for b in range(6)];hv=zv+[(-rho*a)%q for a in zv];i0=pow(hv[0],-1,q);hq=q>>1
		return [[q if j==0 else 0 for j in range(12)]]+[[((-hv[i]*i0%q)-(q if (-hv[i]*i0%q)>hq else 0))if j==0 else(1 if j==i else 0)for j in range(12)]for i in range(1,12)]
	def sq_red(q,s,rho):return DESC.bareiss_lll_12d(h0_of(q,s,rho),G6,1,1,False,11,40,((9,10),))
	sq_f_raw=[('f',M.b62d(q),M.b62d(s),M.b62d(r))for sd,q,s,r in wits['special_q']if sd=='f'];sq_g_raw=[('g',M.b62d(q),M.b62d(s),M.b62d(r))for sd,q,s,r in wits['special_q']if sd=='g'];sq_meta=[x for pr in zip(sq_f_raw,sq_g_raw)for x in pr];sq_raw=[x[1:]for x in sq_meta];_sqc={}
	def get_sq(i):
		if i not in _sqc:_sqc[i]=sq_red(*sq_raw[i])
		return _sqc[i]
	def get_side(i):return sq_meta[i][0]
	def iap_side(p,side):
		# Production special-q ideal sampler (boot_dp._iap_bn), restricted to one side.
		cand=[];ep=V20._eval_poly
		for sp_ in V20.Y(p):
			if side=='g':
				wv=ep(M.W_COEFFS,sp_,p);den=((M.U_BN254+1)*wv+2)%p;S=(-den)%p
				if not S:continue
				rp=V20._sqrt_mod(pow(S,-1,p),p)
				if rp>0:cand.append((sp_,rp))
			else:
				K=[0]*9
				for d,V0 in M.F_REC_COEFFS.items():K[d]=ep(V0,sp_,p)
				if not K[8]:continue
				iv=pow(K[8],-1,p);M0=[K[0]*iv%p,K[2]*iv%p,K[4]*iv%p,K[6]*iv%p,1];F=M._ppowmod([0,1],p,M0,p);F += [0]*max(0,2-len(F));F[1]=(F[1]-1)%p;L0=M._pgcd(F,M0,p)
				if len(L0)>1:
					for N0 in M._roots_mod(L0,p):
						if N0>0:
							rp=V20._sqrt_mod(N0,p)
							if rp>0:cand.append((sp_,rp))
		return cand
	def nx_p(nb,side):
		while True:
			p=rng.randrange(1<<(nb-1),1<<nb)|1
			if not M._isp(p):continue
			cand=iap_side(p,side)
			if not cand:continue
			sp_,rp=cand[rng.randrange(len(cand))]
			if rng.randrange(2):rp=p-rp
			if side=='g':assert ((M.U_BN254+1)*V20._eval_poly(M.W_COEFFS,sp_,p)+2)*rp*rp%p==p-1
			else:assert sum(V20._eval_poly(E,sp_,p)*pow(rp*rp%p,d//2,p)for d,E in M.F_REC_COEFFS.items())%p==0
			return p,sp_,rp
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
	def run_dfs(Br,R,collect=False):
		Gm=[[sp_fn(Br[i],Br[j])for j in range(12)]for i in range(12)];T=R*R;Bd,Vm=K(Gm);lt=[[(Vm[a][c]<<32)//Bd[c+1]for a in range(c+1,12)]for c in range(12)];l10=lt[0][0];l0h=lt[0][1:];Xm=[min(M64,(Bd[a+1]<<64)//(Bd[a]*T))for a in range(12)];mm=[((Bd[a]*T<<38)+Bd[a+1]-1)//Bd[a+1]for a in range(12)];Ib=[0]*12
		for d in range(11,-1,-1):Ib[d]=H.isqrt((Bd[d]*T+Bd[d+1]-1)//Bd[d+1])+1+sum((Ib[a]+1)//2 for a in range(d+1,12))
		nn=[sum(Ib[a]for a in range(c+1,12))+1 for c in range(12)];Sv=(Bd[2]<<38)//(Bd[1]*T);tS=2*Sv;oo=[Bd[a+1]>=T*Bd[a]for a in range(12)];m0,N0,X1,o0=mm[0],nn[0],Xm[1],oo[0];N0W=W-1-N0;Fv=[0]*12;BY=[0]*12;Cb=[0]*12;exn=0;hts=0;ers=0;chk=0;pts=[];u40=1<<40
		def J(lv,rem,az):
			nonlocal exn,hts,ers,chk;BY[lv]+=1;Kc=-sp_fn(lt[lv],Fv[lv+1:])if lv<11 else 0
			if oo[lv]:
				exn+=1;pe=sum(Vm[a][lv]*Fv[a]for a in range(lv+1,12));ae_=T*Bd[lv]*Bd[lv+1];be_=rem*ae_;Le,Me=divmod(-pe,Bd[lv+1])
				if lv==0:
					for De,ce in((Le,Me),(Le+1,Bd[lv+1]-Me)):
						if az and De<0:continue
						de=j*ce*ce
						if de<=be_:
							hts+=1
							if collect:Fv[0]=De;pts.append(tuple(Fv))
					Fv[0]=0;return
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
	M64=(1<<64)-1;miss=pberr=refn=smerr=acerr=0;ovm=-1.;sm_fixed=0.
	def _gpos(v):
		for x in v:
			if x:return x>0
		return True
	def _boff(b6):
		if not any(b6):return 0
		p=_gpos(b6);c=b6 if p else tuple(-x for x in b6);rk=1+sum((x+105)*(211**i)for i,x in enumerate(c));return(rk<<1)|(0 if p else 1)
	def _emit_decode(u):
		ua,ub=tuple(u[:6]),tuple(u[6:]);ob=_boff(ub)
		if not any(ua):return(ua,ob>>1 if ob>=2 else 0)
		if _gpos(ua):return(ua,0 if ob<2 else ob)
		ob2=ob^1;return(tuple(-x for x in ua),0 if ob2<2 else ob2)
	for idx,(Rs,nb)in enumerate(((5,18),(6,22),(7,24),(8,27))):
		Bq=get_sq(idx);p,sp_,rp=nx_p(nb,get_side(idx));Bp,hp=pb(Bq,p,sp_,rp);Br=DESC.bareiss_lll_12d(Bp,I6,1,1,False,9,32,ST);ft,h0,_,er,pts,Gm=run_dfs(Br,Rs,True);sm_fixed=max(sm_fixed,ft-LEAF_IR*h0);smerr+=er;rf=set(O(v)for v in b(Gm,Rs*Rs)if any(v));gt=set(O(v)for v in pts);miss+=len(rf-gt);refn+=len(rf)
		for v in pts:
			uv=[sum(v[a]*Br[a][c]for a in range(12))for c in range(12)];ab=[sum(uv[a]*Bq[a][c]for a in range(12))for c in range(12)]
			if sp_fn(ab,hp)%p:pberr+=1
			if _emit_decode(uv)!=_emit_decode([-x for x in uv]):acerr+=1
			ovm=max(ovm,sp_fn(uv,uv)/(Rs*Rs)-1.)
	import fd_bounds as FB
	def gp(r,b):
		k=(r,b)
		if k not in gp_c:
			gp_c[k]=FB.desc_b1_6d6d_B(r,b,cells[r],FB.B_SELECT,DESC.SCAN,DESC.ZERO,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA)
		return gp_c[k]
	gp_c={};base=(seed-20261210)%23;est=make_dfs_est(FP,AE,LEAF_IR);AQ=AQ_CFG;sqs=[get_sq(i)for i in range(len(sq_raw))];cand_cache={};idxs=set()
	def roots_for(p,side):
		k=(p,side)
		if k not in cand_cache:cand_cache[k]=iap_side(p,side)
		return cand_cache[k]
	def sample_pair(R,J,rng,parent_fixed=None,child_side='g',L=12):
		B=gp(R,J);A8=sorted(D1|{float(B),float(J)});B6=[int(H.floor(2.**a))for a in A8];CS=CT=Ak=0.;use=[];pks=[];di=[];exn=ers=0;parents=set()
		for k in range(len(A8)-1):
			lo,hi=A8[k],A8[k+1]
			if lo<B-1e-9 or hi>J+1e-9 or lo>=hi:continue
			AX=B6[k]+1|1;B9=B6[k+1]-(1-(B6[k+1]&1));A0=(B9-AX)//2+1
			if A0<=0:continue
			vals=[];A1=0
			while len(vals)<L:
				A1+=1
				if A1>100000:raise RuntimeError('prime sampler did not converge')
				p=AX+2*rng.randrange(A0)
				if not M._isp(p):continue
				cand=roots_for(p,child_side)
				if not cand:continue
				sp_,rp=cand[rng.randrange(len(cand))]
				if rng.randrange(2):rp=p-rp
				pi=rng.randrange(len(sqs));Bq=sqs[pi] if parent_fixed is None else parent_fixed
				if parent_fixed is None:parents.add(pi)
				Bp,_=pb(Bq,p,sp_,rp);Br=DESC.bareiss_lll_12d(Bp,I6,1,1,False,9,32,ST);vals.append((p,Br))
			n=A0/A1 if L==1 else A0*(L-1.)/(A1-1.)
			ww=[]
			for p,Br in vals:
				tr,ht,ex,er=est(Br,R,cap=EST_CAP,rng=random.Random(rng.randrange(1<<30)));eh=cells[R]/p;v=max(0.,tr-DFS_FIX)/eh;hd=ht/eh;ww.append((p,tr));pks.append((v,eh));di.append((p,child_side,ht,eh,ex,er));exn+=ex;ers+=er
			cs=sum(w-AQ for p,w in ww);ct=sum(max(0.,w-AQ)for p,w in ww);ak=cells[R]*sum(1/p for p,w in ww)
			CS+=n*cs/L;CT+=n*ct/L;Ak+=n*ak/L;use.append((n,L,ww))
		if not use or Ak<=0:raise RuntimeError('empty charged interval')
		AM=CT/Ak;UC=UK=0.
		for n,L0,ww in use:
			vv=[max(0.,w-AQ)/(cells[R]/p)for p,w in ww];ak=n*cells[R]*sum(1/p for p,w in ww)/L0;mu=sum(vv)/L0;sd=(sum((x-mu)**2 for x in vv)/(L0-1))**.5 if L0>1 else 0.;UC+=ak*(mu+UCB_MULT*sd/L0**.5);UK+=ak
		UC=UC/UK if UK else 0.
		if L>2:
			CU=0.
			for n,L0,ww in use:
				vv=[max(0.,w-AQ)/(cells[R]/p)for p,w in ww];CV=n*n/(L0-2);bs=sum((cells[R]/p)*(v-AM)for(p,w),v in zip(ww,vv))/L0;du=sum((x-bs)**2 for x in[(cells[R]/p)*(v-AM)for(p,w),v in zip(ww,vv)])/(L0-1);CU+=(n*n+CV)*(du/L0)+CV*bs*bs
			se=CU**.5/Ak
		else:
			zv=[n*(cells[R]/p)*(max(0.,w-AQ)/(cells[R]/p)-AM)for n,L0,ww in use for p,w in ww];se=(sum(z*z for z in zv))**.5/Ak
		CY=AM+3.*se
		return dict(R=R,J=J,B=B,AM=AM,CY=CY,UC=UC,CS=CS/Ak,maxv=max(v for v,eh in pks),hd_mn=min(d[2]/d[3]for d in di),hd_mx=max(d[2]/d[3]for d in di),pk=pks,diag=dict(fields=('p','side','hits','eh','exact_nodes','errors'),rows=di),exn=exn,ers=ers,parents=parents,nstrata=len(use),use=use)
	pairs={(rr[7],float(rr[3]))for rr in dat['descent']['plan59']if rr[7]>=35};pairs|={(Q,54.4)for Q in set(FB.BOT_R_F+FB.BOT_R_G)}
	work_cover=all((float(R),float(J))in WORK_SH for R,J in pairs)
	byJ={}
	for R,J in pairs:byJ.setdefault(J,[]).append(R)
	for J in byJ:byJ[J]=sorted(set(byJ[J]))
	groups=sorted((J for J in byJ if J!=54.4),key=lambda J:(-max(WORK_SH[(float(R),J)]for R in byJ[J]),J));groups=[J for J in (59.,96.)if J in byJ]+[J for J in groups if J not in(59.,96.)]
	block=(len(groups)+22)//23;selJ=groups[base*block:(base+1)*block]
	sel=[]
	for jj,J in enumerate(selJ):
		Rs=byJ[J];r0=max(Rs,key=lambda R:(WORK_SH[(float(R),J)],R));sel.append((r0,J))
	Rs=byJ[54.4];sel.append((Rs[base%len(Rs)],54.4))
	regs=[];pk=[];hd_mn=9.;hd_mx=0.;tot_er=smerr;ex_tot=0
	for R,J in sel:
		r=sample_pair(R,J,random.Random(seed*1000003+int(round(J*10))*1009+R));idxs|=r['parents'];pk.extend(r['pk']);tot_er+=r['ers'];ex_tot+=r['exn'];hd_mn=min(hd_mn,r['hd_mn']);hd_mx=max(hd_mx,r['hd_mx']);regs.append(dict(R=R,b=J,n=r['nstrata'],special_q=sorted(r['parents']),side='g',interval=[r['B'],J],h_over_eh=round(2.*r['hd_mn']/(r['hd_mn']+r['hd_mx']),4)if r['hd_mn']+r['hd_mx'] else 0.,mean=round(r['AM'],4),cy=round(r['CY'],4),ucb=round(r['UC'],4),max=round(r['maxv'],4),work_bound=WORK_SH[(float(R),J)],ok=r['AM']<=WORK_SH[(float(R),J)]+WORK_TOL and r['UC']<=WORK_SH[(float(R),J)]+WORK_TOL,diag=r['diag']))
	reached_specs=[]
	for r0 in wits['prod_reached_24'].split(';'):
		x=r0.split();pi=int(x[0]);cs=x[4];cq=M.b62d(x[5]);bits=H.log2(cq);row=next((row for row in dat['descent']['plan59']if row[2]==cs and row[0]<bits<=row[1]),None)
		if row is not None and(row[7],float(row[3]))in pairs:reached_specs.append((row[7],float(row[3]),pi,cs))
	reached_specs=sorted(set(reached_specs))
	if calibrate=='targets':
		out=[]
		for R,J in sel:
			sd=seed*1000003+int(round(J*10))*1009+R
			try:
				r=sample_pair(R,J,random.Random(sd),child_side='g',L=12);out.append(dict(R=R,J=J,side='g',pi=None,B=r['B'],AM=r['AM'],UCB=r['UC'],SE=(r['CY']-r['AM'])/3,nstrata=r['nstrata'],use=r['use'],schedule='regs',ok=r['AM']<=WORK_SH[(float(R),J)] and r['UC']<=WORK_SH[(float(R),J)]))
			except Exception as ex:out.append(dict(R=R,J=J,side='g',pi=None,schedule='regs',ok=False,err=type(ex).__name__+': '+str(ex)))
		for J in (target_js or ()):
			for R in byJ.get(float(J),()):
				sd=seed*1000003+int(round(J*10))*1009+R
				try:
					r=sample_pair(R,J,random.Random(sd),child_side='g',L=12);out.append(dict(R=R,J=J,side='g',pi=None,B=r['B'],AM=r['AM'],UCB=r['UC'],SE=(r['CY']-r['AM'])/3,nstrata=r['nstrata'],use=r['use'],schedule='regs',ok=r['AM']<=WORK_SH[(float(R),J)] and r['UC']<=WORK_SH[(float(R),J)]))
				except Exception as ex:out.append(dict(R=R,J=J,side='g',pi=None,schedule='regs',ok=False,err=type(ex).__name__+': '+str(ex)))
		rsel=[reached_specs[base%len(reached_specs)]] if reached_specs else []
		for R,J,pi,cs in rsel:
			sd=seed*1000033+int(round(J*10))*1009+R*7+pi
			try:
				r=sample_pair(R,J,random.Random(sd),parent_fixed=get_sq(pi),child_side=cs,L=12);out.append(dict(R=R,J=J,side=cs,pi=pi,B=r['B'],AM=r['AM'],UCB=r['UC'],SE=(r['CY']-r['AM'])/3,nstrata=r['nstrata'],use=r['use'],schedule='rregs',ok=r['AM']<=WORK_SH[(float(R),J)] and r['UC']<=WORK_SH[(float(R),J)]))
			except Exception as ex:out.append(dict(R=R,J=J,side=cs,pi=pi,schedule='rregs',ok=False,err=type(ex).__name__+': '+str(ex)))
		return dict(calibration=out,seed=seed,L=12,schedule='targets')
	if calibrate:
		out=[]
		for R,J in sorted(pairs):
			for side in ('g','f'):
				sd=seed*1000003+int(round(J*10))*1009+R*7+(side=='f')*17
				try:
					r=sample_pair(R,J,random.Random(sd),child_side=side,L=12);out.append(dict(R=R,J=J,side=side,pi=None,B=r['B'],AM=r['AM'],UCB=r['UC'],SE=(r['CY']-r['AM'])/3,nstrata=r['nstrata'],use=r['use'],ok=r['AM']<=WORK_SH[(float(R),J)] and r['UC']<=WORK_SH[(float(R),J)]))
				except Exception as ex:out.append(dict(R=R,J=J,side=side,pi=None,ok=False,err=type(ex).__name__+': '+str(ex)))
		for R,J,pi,cs in reached_specs:
			sd=seed*1000003+int(round(J*10))*1009+R*7+pi*13+101
			try:
				r=sample_pair(R,J,random.Random(sd),parent_fixed=get_sq(pi),child_side=cs,L=12);out.append(dict(R=R,J=J,side=cs,pi=pi,B=r['B'],AM=r['AM'],UCB=r['UC'],SE=(r['CY']-r['AM'])/3,nstrata=r['nstrata'],use=r['use'],ok=r['AM']<=WORK_SH[(float(R),J)] and r['UC']<=WORK_SH[(float(R),J)]))
			except Exception as ex:out.append(dict(R=R,J=J,side=cs,pi=pi,ok=False,err=type(ex).__name__+': '+str(ex)))
		return dict(calibration=out,seed=seed,L=12)
	rsel=[reached_specs[base%len(reached_specs)]] if reached_specs else []
	rregs=[]
	for R,J,pi,cs in rsel:
		r=sample_pair(R,J,random.Random(seed*1000033+int(round(J*10))*1009+R*7+pi),parent_fixed=get_sq(pi),child_side=cs);pk.extend(r['pk']);tot_er+=r['ers'];ex_tot+=r['exn'];hd_mn=min(hd_mn,r['hd_mn']);hd_mx=max(hd_mx,r['hd_mx']);rregs.append(dict(R=R,b=J,parent=pi,side=cs,AM=round(r['AM'],4),cy=round(r['CY'],4),ucb=round(r['UC'],4),work_bound=WORK_SH[(float(R),J)],ok=r['AM']<=WORK_SH[(float(R),J)]+WORK_TOL and r['UC']<=WORK_SH[(float(R),J)]+WORK_TOL and WORK_SH[(float(R),J)]<=WORK_CAP))
	mu_p=sum(x for x,_ in pk)/len(pk);se_p=H.sqrt(sum((x-mu_p)**2 for x,_ in pk)/(len(pk)-1)/len(pk))if len(pk)>1 else 0.;ub_p_hi=H.ceil((mu_p+3.*se_p)*100.)/100.;sw=sum(w for _,w in pk);mu_w=sum(x*w for x,w in pk)/sw;se_w=H.sqrt(sum(w*w*(x-mu_w)**2 for x,w in pk))/sw;neff=sw*sw/sum(w*w for _,w in pk);ub_w_hi=H.ceil((mu_w+3.*se_w)*100.)/100.;mx_rm=max(r['mean']for r in regs);max_fixed=sm_fixed;max_pw=max(r['mean']for r in regs);sampled_cy_max=max(r['cy']for r in regs);sampled_ucb_max=max(r['ucb']for r in regs)
	BL=[]
	for Q,J in sorted(pairs):
		B=gp(Q,J);BL.append((Q,J,cells[Q]*2.*FB.recip_prime_tail_upper(B,J)))
	sw=sum(ww for _,_,ww in BL);vb_by={(J,Q):WORK_SH[(float(Q),J)]for Q,J,ww in BL};tw_pw=sum(ww*vb_by[(J,Q)]for Q,J,ww in BL)/sw;max_pw_interval=max(vb_by.values())
	for r in regs:r['traffic_wt']=round(sum(ww for Q,J,ww in BL if J==r['b']and Q==r['R'])/sw,6)
	env=HE._band2_envelope(M,DESC,dat,cells);env_rows={(r['R'],r['J']):r['B']for r in env.get('rows',[])}
	mono=True;mono_bad=[]
	for J in byJ:
		prev=0
		for R in byJ[J]:
			B=gp(R,J);gb=env_rows.get((R,J))
			if gb is None or B!=gb:mono=False;mono_bad.append(('fixed',R,J,B,gb))
			if B<prev:mono=False;mono_bad.append(('order',R,J,prev,B))
			prev=B
	band_interval_ok=mono and max_fixed<=DFS_FIX and work_cover and all(r['ok']for r in regs)and all(r['ok']for r in rregs)and max(WORK_SH.values())<=WORK_CAP
	band_grid=tuple((J,tuple((r['R'],r['interval'][0])for r in regs if r['b']==J))for J in selJ)
	def rch_verify():
		import bisect as BC,verify_bn254_v6 as VB,h5_evidence as HE,c6_adaptive as C6A
		nl,BT,BS,AJ=VB.verify_12d_descent_lattices(1);rw=[r.split()for r in wits['prod_reached_24'].split(';')];ep=V20._eval_poly;exs=[];gsd=[];gss=[];de=0;plan=dat['descent']['plan59'];plrows=plstage=plout=plerr=0
		def msq(qv,sv,rv):
			nonlocal de
			H0=h0_of(qv,sv,rv);_,Pl,_=DESC.bareiss_lll_12d(H0,G6,1,1,False,11,40,((9,10),),ret_dl=True);mk=H.log2(Pl[12])/24.
			if abs(12.*mk-H.log2(qv)-119.128184628858)>1e-6:de+=1
			bl=[.5*H.log2(sum(H0[i][a]*G6[a%6][b]*H0[i][a//6*6+b]for a in range(12)for b in range(6)))for i in range(12)];gl=[.5*H.log2(Pl[i+1]/Pl[i])for i in range(12)];ex=max(bl)-mk-.37;gd=max(abs(x-mk)for x in gl);gs=max(gl)-min(gl);exs.append(ex);gsd.append(gd);gss.append(gs)
			return H0,[[H0[b][a]for b in range(12)]for a in range(12)]
		def n0_of(qv,sv,rv):
			H0=sq_red(qv,sv,rv);return[[H0[b][a]for b in range(12)]for a in range(12)]
		def eid(sd,qv,sv,rv,rg,N0=None,ay0=None,cal=False):
			if N0 is None:N0=msq(qv,sv,rv)[1]
			lq=H.log2(qv);A7=(lq+BS)/12.;A8=lq if sd=='f' else 0.;A9=lq if sd=='g' else 0.;md=sum(A0*M.rho((48.*A7+B1-A8)/59.)*M.rho((12.*A7+AJ+C1-A9)/59.)for(A0,B1,C1)in DESC.QBINS)
			if ay0 is not None and md<ay0:eid.bad.append((sd,qv,md,ay0))
			n=EID_CAL_N if cal else EID_N;vs=[]
			for _ in range(n):
				u0=BT(rg);Tv=[sp_fn(N0[a],u0)for a in range(12)];U0,v0=nl(Tv[:6],Tv[6:],True);vs.append(M._rho_fast((U0-A8)/59.)*M._rho_fast((v0-A9)/59.))
			rat=sum(vs)/n/max(md,1e-300)
			if not cal:return rat
			ba=md if cal==2 else (ay0 if ay0 else md);zm=sum(min(v/ba,EID_CAL_CAP)for v in vs)/n;lcb=zm-EID_CAL_CAP*H.sqrt(H.log(1/EID_CAL_DELTA)/(2*n))
			return rat,lcb
		eid.bad=[];pc={i:(M.b62d(x[1]),M.b62d(x[2]),M.b62d(x[3]),*msq(M.b62d(x[1]),M.b62d(x[2]),M.b62d(x[3])))for i,x in enumerate(wits['special_q'])};rg=random.Random(20261210);sn={M.b62d(r[5])for r in rw}|{pc[i][0]for i in pc};cr=[];cl=[];tr=[];le=0
		def erg(t,i):return random.Random(EID_CAL_SEED*1000003+t*100000+i*10007+17)
		def xb_calc():
			from itertools import accumulate
			rows=[]
			for ii,x in enumerate(rw):
				pi=int(x[0]);cs=x[4];cq=M.b62d(x[5]);pq=M.b62d(wits['special_q'][pi][1]);psd=wits['special_q'][pi][0];A=next((A for A in plan if A[2]==psd and A[0]<H.log2(pq)<=A[1]),None);lb=H.log2(cq)
				if A is None or A[1]>175 or not 54.4<lb<=A[3]:continue
				key=HE._prod_node_key(lb,cs,plan)
				if key in HE._PROD_ADAPTIVE_NODES:rows.append((ii,cs,cq,M.b62d(x[6]),M.b62d(x[7]),key))
			rm=max(HE._PROD_ADAPTIVE_NODES[k][0]for _,_,_,_,_,k in rows);NN=rm*rm;B=5;by='little';NB=B*(NN+1)
			def O(a,b):
				C=lambda x:int.from_bytes(b''.join(v.to_bytes(B,by)for v in x),by);d=(C(a)*C(b)&(1<<8*NB)-1).to_bytes(NB,by);return[int.from_bytes(d[B*i:B*i+B],by)for i in range(NN+1)]
			h=[0]*(NN+1);h[0]=1
			for d in range(1,rm+1):h[d*d]=2
			r={0:[1]+[0]*NN,1:h};r[2]=O(h,h);r[3]=O(r[2],h);r[4]=O(r[2],r[2]);r[5]=O(r[4],h);r[6]=O(r[5],h);L6=list(accumulate(r[6]));Rs={HE._PROD_ADAPTIVE_NODES[k][0]for _,_,_,_,_,k in rows};W={R:list(accumulate(r[6][i]*L6[R*R-i]for i in range(R*R+1)))for R in Rs};SC={}
			def se(k,n,rg):
				v=[]
				for dim in range(k,0,-1):
					key=(dim,n);z=SC.get(key)
					if z is None:
						prev=r[dim-1];rt=H.isqrt(n);ws=list(accumulate([prev[n-x*x]for x in range(-rt,rt+1)]));SC[key]=(ws,rt)
					else:ws,rt=z
					ix=BC.bisect_right(ws,rg.randrange(ws[-1]));x=ix-rt;v.append(x);n-=x*x
				return v
			def sb(R,rg):
				n=R*R;cw=W[R];i=BC.bisect_right(cw,rg.randrange(cw[-1]));u=se(6,i,rg);rem=n-i;z=rg.randrange(L6[rem]);return u+se(6,BC.bisect_right(L6,z,0,rem+1),rg)
			AN=M.rho_tab_1024();Aw=len(AN)
			def rc(u):
				if u<=1:return 1.
				z=H.ceil(u*1024);return AN[z] if z<Aw else 0.
			def ay(m,base,al):return rc((H.ceil(m)+al)/base)
			out={}
			for ii,cs,cq,sv,rv,key in rows:
				R,mu,_=HE._PROD_ADAPTIVE_NODES[key];Hr=sq_red(cq,sv,rv);N0=[[Hr[b][a]for b in range(12)]for a in range(12)];base=54.4 if key[2]<59 else 59.;ss=key[1];B4=EID_AY[key];CB=cells[R]*B4;reps=[]
				for tag in (1,2):
					rg=erg(tag,ii);zs=[]
					for _ in range(256):
						c=sb(R,rg);Tv=[sp_fn(N0[a],c)for a in range(12)];U0,v0=nl(Tv[:6],Tv[6:],True);y=sum(CL*ay(U0+Ex-(ss if cs=='f' else 0.),base,DESC.AZ)*ay(v0+Ey-(ss if cs=='g' else 0.),base,DESC.ALPHA_G)for CL,Ex,Ey in DESC.QBINS);zs.append(min(y/B4,EID_CAL_CAP))
					zm=sum(zs)/256;sd=(sum((z-zm)**2 for z in zs)/65280)**.5;Mh=CB*zm;sh=CB*sd
					reps.append(dict(seed=tag,n=256,mean=zm,se=sd,M=Mh,ratio=Mh/mu,se_ratio=sh/mu,ok=Mh>=mu,se_ok=Mh-3*sh>=mu))
				out[('prod_reached_24',ii)]=dict(reps=reps,n=256,mean=min(r['mean']for r in reps),se=max(r['se']for r in reps),M=min(r['M']for r in reps),ratio=min(r['ratio']for r in reps),se_ratio=max(r['se_ratio']for r in reps),ok=all(r['ok']for r in reps),se_ok=all(r['se_ok']for r in reps))
			return out
		if getattr(HE,'_XB',None) is None:HE._XB=xb_calc()
		for ii,r0 in enumerate(rw):
			pi,i1,i2,sg=map(int,r0[:4]);cs,cq,csv,crv=r0[4],M.b62d(r0[5]),M.b62d(r0[6]),M.b62d(r0[7]);pq,psv,prv,Hp,_=pc[pi];vc=[Hp[i1][b]+sg*Hp[i2][b]for b in range(12)];psd=wits['special_q'][pi][0];A=next((A for A in plan if A[2]==psd and A[0]<H.log2(pq)<=A[1]),None)
			if A is None:plerr+=1
			else:
				plrows+=1
				if A[1]<=175:plstage+=1
				else:plout+=1
				if not 54.4<H.log2(cq)<=A[3]:plerr+=1
			if not(M._isp(cq)and 59<=cq.bit_length()<pq.bit_length()and H.gcd(*vc)==1 and M.is_ideal_primitive_oh(vc[:6],vc[6:])and ep(M.H_COEFFS,csv,cq)==0):le+=1
			if(VB._eval_zk_mod(vc[:6],psv,pq)-prv*VB._eval_zk_mod(vc[6:],psv,pq))%pq or(VB._eval_zk_mod(vc[:6],csv,cq)-crv*VB._eval_zk_mod(vc[6:],csv,cq))%cq:le+=1
			if(cs=='g' and(((M.U_BN254+1)*ep(M.W_COEFFS,csv,cq)+2)*crv*crv+1)%cq)or(cs=='f' and sum(ep(E,csv,cq)*pow(crv*crv%cq,d//2,cq)for d,E in M.F_REC_COEFFS.items())%cq):le+=1
			key=HE._prod_node_key(H.log2(cq),cs,plan);ay0=EID_AY.get(key) if key is not None else None;rat,lcb=eid(cs,cq,csv,crv,erg(1,ii),ay0=ay0,cal=True);cr.append(rat);cl.append(lcb)
		for r0 in rw:
			cs=r0[4];cb=M.b62d(r0[5]).bit_length()
			while True:
				qc=rg.randrange(1<<(cb-1)|1,1<<cb,2)
				if qc not in sn and M._isp(qc)and(cid:=iap_side(qc,cs)):
					sn.add(qc);sv,rv=cid[0];tr.append(eid(cs,qc,sv,rv,rg,n0_of(qc,sv,rv)));break
		pcr=[];pl=[]
		for pj,row in enumerate(wits.get('parent_rel4',[])):
			cc=row['c'];cs=cc[0];cq,csv,crv=map(M.b62d,cc[1:4]);key=HE._prod_node_key(H.log2(cq),cs,plan);ay0=EID_AY.get(key) if key is not None else None;rat,lcb=eid(cs,cq,csv,crv,erg(2,pj),n0_of(cq,csv,crv),ay0,True);pcr.append(rat);pl.append(lcb)
		sqe=[];sl=[]
		for i in range(len(pc)):
			key=HE._prod_node_key(H.log2(pc[i][0]),wits['special_q'][i][0],plan);ay0=EID_AY.get(key) if key is not None else None;rat,lcb=eid(wits['special_q'][i][0],pc[i][0],pc[i][1],pc[i][2],erg(3,i),pc[i][4],ay0,2);sqe.append(rat);sl.append(lcb)
		ps72=sum(x<=1 and y<=1 for x,y in zip(exs,gsd));gm=H.exp(sum(H.log(a/b)for a,b in zip(cr,tr))/len(cr));s1,s2=sorted(cr),sorted(tr);n0=len(s1);mc=sum(cr)/n0;mt=sum(tr)/n0;kc=sum((x-mc)**2 for x in cr)/((n0-1)*mc*mc);rc=sum((x-mt)**2 for x in tr)/((n0-1)*mt*mt);dk=max(abs(BC.bisect_right(s1,x)/n0-BC.bisect_right(s2,x)/n0)for x in set(s1+s2));pr=HE._verify_parent_relations(M,DESC,dat,wits,V20,G6,h0_of);ad=C6A.verify_c6_adaptive_h5_live();fail=[ex>1 or gd>1 for ex,gd in zip(exs[24:48],gsd[24:48])];ff=next((i for i,x in enumerate(fail)if x),None);sqe_cal_min=min(sl)
		diag=dict(fail=fail,first_failure=ff,ks=dk,kc=kc,rc=rc,cr=cr,tr=tr,sqe=sqe,pcr=pcr,cl=cl,pl=pl,sl=sl,sqe_cal_min=sqe_cal_min,ay_ok=not eid.bad,ay_bad=eid.bad,xbm=HE._XB);pm=HE.verify_production_reached_slots(M,DESC,dat,wits,diag)
		shape_ok=len(rw)==24 and len(exs)==48 and len(cr)==24 and len(tr)==24 and len(pcr)==4 and len(sqe)==24 and ps72==48 and le+de==0 and max(exs)<=.45 and max(gsd)<=.5 and max(gss)<=.9 and ff is None
		selection_ok=pm['ok']and pr['ok']and ad['ok']and ad['strict_k1_zero_retry_protocol']and ad['live_k1_zero_retry_ok']and ad['conc_bins_checked']==10;ok=shape_ok and selection_ok
		return dict(ok=ok,shape_ok=shape_ok,selection_premises_ok=selection_ok,production_adaptive_ok=pm['ok'],production_adaptive=pm,reached_role='direct declared H5=P(M=0|slot)<=max(0.001,(1+0.5*mu)^-1); exact-ball/Fano/yield/ratio diagnostics non-gating; linear Boole/Wald propagation',parent_rel_ok=pr['ok'],usable_parent_rel_errs=pr['usable_parent_rel_errs'],parent_relations=pr['relations'],adaptive_ok=ad['ok'],boole_union_attempt_oe=ad['boole_union_attempt_oe'],max_C_emp=ad['max_C_emp'],max_C_bday=ad['max_C_bday'],live_witnesses_replayed=ad['live_witnesses_replayed'],k1_17b_roots=ad['k1_17b_roots'],k1_17b_reached_children=ad['k1_17b_reached_children'],k1_17b_slot_zeros=ad['k1_17b_slot_zeros'],reached_plan_rows=plrows,reached_stage4_rows=plstage,reached_out_of_stage_rows=plout,reached_child_plan_errs=plerr,n_children=len(rw),n_parent_bases=len(pc),n_bases_skew_audited=len(exs),skew_gate_1b_pass_72=ps72,reached_child_errs=le,parent_det_errs=de,first_failure=ff,n_fail=sum(fail),p0_cond_sum=pm['p0_cond_sum'],conditional_mechanism=pm['conditional_mechanism'],reached_random_geo_mean=round(gm,4),ks=round(dk,4),reached_cv2=round(kc,4),random_cv2=round(rc,4),max_basis_excess=round(max(exs),4),max_gs_dev=round(max(gsd),4),max_gs_spread=round(max(gss),4),sqe_min=round(min(sqe),4),reached_min=round(min(cr),4),random_min=round(min(tr),4),pcr_min=round(min(pcr),4),sqe_cal_min=sqe_cal_min)
	rv=rch_verify()
	ps_ok=15370406+DFS_FIX<=DESC.PAIR_SETUP and DFS_FIX==DESC.DFS_FIX;lf_ok=6.+1.272+1.<=LEAF_IR;ok=bool(miss==0 and pberr==0 and acerr==0 and tot_er==0 and ovm<=.0024 and ps_ok and lf_ok and max_fixed<=DFS_FIX and max_pw<=WORK_CAP and max_pw_interval<=WORK_CAP and tw_pw<=WORK_CAP and band_interval_ok and rv['ok'] and env.get('ok'))
	env['mono_bad']=mono_bad
	idxs=sorted(idxs)
	return dict(ok=ok,seed=seed,lll_stages=len(ST),lll_total_stages=len(ST)+1,lll_flow='sq_red 9/10 + ST 5/16..23/25',lll_delta='23/25',pair_setup_wc_ir=15370406,dfs_fixed_ir=int(DFS_FIX),pair_setup_budget=int(DESC.PAIR_SETUP),pair_setup_ok=ps_ok,leaf_ir=LEAF_IR,leaf_emit9_drain_neg_ir=8.272,sieve_hit_budget=DESC.SIEVE_HIT,work_cap=WORK_CAP,work_cover=work_cover,work_sh_pairs=len(WORK_SH),sampled_pairs=len(regs),reached_work=rregs,small_ball_ref_pts=refn,missed_true_hits=miss,pullback_equiv_errs=pberr,antipodal_canon_errs=acerr,u40_or_m_errs=tot_er,exact_nodes_total=ex_tot,small_ball_max_over=round(ovm,6),peak_lattices=len(pk),peak_pooled_mean=round(mu_p,2),peak_pooled_se=round(se_p,2),peak_pooled_ub3=ub_p_hi,peak_hit_weighted_mean=round(mu_w,2),peak_hit_weighted_se=round(se_w,2),peak_hit_weighted_ub3=ub_w_hi,hit_weight_neff=round(neff,3),max_regime_fixed_ir=round(max_fixed,2),max_regime_pw_clamp=round(max_pw,2),max_sampled_cy=round(sampled_cy_max,2),max_regime_pw_interval_bound=round(max_pw_interval,2),traffic_weighted_pw_clamp=round(tw_pw,2),max_regime_mean=round(mx_rm,2),hit_density_min_max=[round(hd_mn,4),round(hd_mx,4)],hit_density_note='diagnostic only; low-count R=35 has eh~7',reached_ok=rv['ok'],reached_shape_ok=rv['shape_ok'],selection_premises_ok=rv['selection_premises_ok'],band2_envelope_ok=env.get('ok'),band2_regimes=env.get('regimes'),band2_max_identity_err=env.get('max_identity_err'),band2_max_hit_bound_err=env.get('max_hit_bound_err'),band2_max_prime_sum_ratio=env.get('max_prime_sum_ratio'),band2_max_prime_sum_asym_ratio=env.get('max_prime_sum_asym_ratio'),band2_max_small_exact_err=env.get('max_small_exact_err'),band2_small_exact_intervals=env.get('small_exact_intervals'),band2_d1_ok=env.get('d1_ok'),band2_v25_ok=env.get('v25_ok'),band2_v25_static_ok=env.get('v25_static_ok'),band2_c_hit_lo_exact=env.get('c_hit_lo_exact'),band2_c_hit_lo_budget=env.get('c_hit_lo_budget'),band2_envelope=env,band_regimes=len(BL),band_grid=band_grid,charged_prime_band='2^b <= p < 2^J',special_q_indices=idxs,seed_base=base,monotone_ok=mono,interval_bound_ok=band_interval_ok,reached=rv,production_adaptive_ok=rv['production_adaptive_ok'],production_adaptive=rv['production_adaptive'],regimes=regs,seconds=round(time.time()-t0,3))
