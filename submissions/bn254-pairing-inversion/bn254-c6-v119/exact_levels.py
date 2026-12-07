U='ctrl_max_over'
V='ctrl_runs_over_0024'
T='zero_or_dup'
S='missing'
R='exact_levels'
L='max_over'
Q='exact_nodes'
P=tuple
G=set
I=max
D=len
C=1.
E=sum
A=range
import math as H,random,json,sys,time
from fractions import Fraction as F
W,j,M=1<<32,1<<38,(1<<64)-1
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
	C=12;B,V=K(G);l=[[(V[D][A]<<32)//B[A+1]if D>A else 0 for A in A(C)]for D in A(C)];X=[min(M,(B[A+1]<<64)//(B[A]*T))for A in A(C)];m=[((B[A]*T<<38)+B[A+1]-1)//B[A+1]for A in A(C)];J=[0]*C
	for D in A(C-1,-1,-1):J[D]=H.isqrt((B[D]*T+B[D+1]-1)//B[D+1])+1+E((J[A]+1)//2 for A in A(D+1,C))
	n=[E(J[A]for A in A(B+1,C))+1 for B in A(C)];R=(B[2]<<38)//(B[1]*T);o=[exact and B[A+1]>=T*B[A]for A in A(C)];F=[0]*C;Y=[];Z=dict(exact_nodes=0)
	def O(k,rem,az):
		H=az;J=rem;K=-E(l[A][k]*F[A]for A in A(k+1,C))
		if o[k]:
			Z[Q]+=1;a=E(V[A][k]*F[A]for A in A(k+1,C));p=T*B[k]*B[k+1];b=J*p;S,r=divmod(-a,B[k+1])
			if r==0 and J==j and B[k+1]==T*B[k]and(not H or S-1>=0):F[k]=S-1;O(k-1,0,H and S-1==0)
			for D,c in((S,r),(S+1,B[k+1]-r)):
				if H and D<0:continue
				d=j*c*c
				if d<=b:F[k]=D;O(k-1,(b-d)//p,H and D==0)
			F[k]=0;return
		q=(J*m[k]>>64)+1;e=h(q);L=n[k];G=(1 if k==0 else 0)if H else K-L-e+W-1>>32;M=K+L+e>>32
		if k==0:
			for D in A(G,M+1):F[0]=D;Y.append(P(F))
		elif k==1:
			r=M-G+1;N=abs((G<<32)-K)>>13;U=J+(2*r*L*R>>32)+2+937*(M-G)+1-(N*N*X[1]>>64);f=((2*G+1)*W-2*K)*R>>32
			for D in A(G,M+1):
				if U>=0:F[1]=D;O(0,U,H and D==0)
				U-=f;f+=2*R
		else:
			for D in A(G,M+1):
				g=abs((D<<32)-K);N=(g-L if g>L else 0)>>13;i=N*N*X[k]>>64
				if i<=J:F[k]=D;O(k-1,J-i,H and D==0)
		F[k]=0
	O(C-1,j,True);return Y,Z,B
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
_T56_C={};_BC_C={}
def theta_5_6(rmax=117):
	if rmax in _T56_C:return _T56_C[rmax]
	m=rmax*rmax;t1=[0]*(m+1);k=0
	while k*k<=m:t1[k*k]+=1 if k==0 else 2;k+=1
	import struct as _st
	def cv(a,b):n=D(a);ip=int.from_bytes(_st.pack(f'<{n}Q',*a),'little');iq=int.from_bytes(_st.pack(f'<{n}Q',*b),'little');cb=((ip*iq)&((1<<(64*n))-1)).to_bytes(8*n,'little');return list(_st.unpack(f'<{n}Q',cb))
	t2=cv(t1,t1);t4=cv(t2,t2);t5=cv(t4,t1);t6=cv(t4,t2);p5=[0]*(m+1);p6=[0]*(m+1);s5=s6=0
	for i in A(m+1):s5+=t5[i];s6+=t6[i];p5[i]=s5;p6[i]=s6
	_T56_C[rmax]=(t5,t6,p5,p6);return _T56_C[rmax]
def banded_cell_ir(R,J,ns,sh,sc,zr,UR,cl,cb,ca):
	ky=(R,J,ns,sh,sc,zr,UR,cl,cb,ca)
	if ky in _BC_C:return _BC_C[ky]
	_,_,p5,p6=theta_5_6(I(117,R));R2=R*R;Eb=p6[R2];bs=None;lg=H.log
	for K in(16,24,32,48,64):
		S=[(m*R2)//K for m in A(K+1)];Az=[(p6[S[1]]-1)//2+1]+[(p6[S[j+1]]-p6[S[j]])//2 for j in A(1,K)];ak=E(Az[j]*p6[S[K-j]]for j in A(K))/UR;rc=E(Az);br=p5[S[1]]+E(p5[S[m+1]]+p5[S[m]]for m in A(1,K));ar=(br+1)//2+K
		for P1 in A(22,38):
			x1=2.**P1;m1=8.*Eb+8.*(K+1)*x1
			if m1>(2.**62)/16.:continue
			pi=1.26*x1/lg(x1);c1=ns*pi*(cl*Eb+54.*br+4.*K*x1)/UR;c2=ns*pi*(27.*ar+cb*rc)/UR;h1=ak*ns*(lg(P1/8.)+.02)*ca;h2=ns*(lg(J/P1)+.002)*sh;ci=ak*(sc+zr);tt=c1+c2+h1+h2+ci
			if bs is None or tt<bs[0]:bs=(tt,K,P1,ak,c1,c2,h1,h2,ci,H.log2(m1),H.log2(Eb))
	_BC_C[ky]=bs;return bs
def verify_cells_theta(dd,rmax=117):
	_,T,_,N=theta_5_6(rmax);sp=H.sumprod;O={r:(sp(T[:r*r+1],N[r*r::-1])-1)//2 for r in A(2,rmax+1)};H_={int(k):v for k,v in dd['cells'].items()};E_=sorted(r for r in H_ if 2<=r<=rmax);V_=all(H_[r]==O[r]for r in E_);I_=sorted({r[7]for r in dd['plan59']});X_=all(type(r)is int and r in H_ and 2<=r<=rmax for r in I_);Y_=dict(H_);Y_[E_[D(E_)//2]]+=1;Z_=not all(Y_[r]==O[r]for r in E_);b_=all(N[r*r]<=H.pi**3/6.*(r+H.sqrt(6.)/2.)**6 for r in A(2,rmax+1));return dict(ok=V_ and X_ and Z_ and b_ and D(E_)>=D(I_),na6_gauss_ub_ok=b_,keys_checked=D(E_),rmax=rmax,largest_key_checked=E_[-1],all_keys_exact=V_,plan_rows=D(dd['plan59']),plan_radii=D(I_),plan_radius_min=I_[0],plan_radius_max=I_[-1],plan_radii_all_checked_keys=X_,control_off_by_one_detected=Z_,unchecked_keys_above_rmax=[r for r in sorted(H_)if r>rmax],cells4=H_[4],cells4_theta=O[4])
def verify_band_d1(Mm,DC):
	t0=time.time();dd=Mm.load_data();U={int(k):v for k,v in dd['descent']['cells'].items()};_,t6,_,p6=theta_5_6(117);io=all(E((t6[s]//2)*p6[R*R-s]for s in A(1,R*R+1))+(p6[R*R]-1)//2==U[R]for R in(20,35,58,67,80,90,103));co=all(R*R-(0 if j==0 else(j*R*R)//K+1)<=((K-j)*R*R)//K for R in(20,35,58,72,90,103)for K in(16,24,32,48,64)for j in A(K));po=all(E([(p6[(R*R)//K]-1)//2+1]+[(p6[((j+1)*R*R)//K]-p6[(j*R*R)//K])//2 for j in A(1,K)])==(p6[R*R]+1)//2 for R in(20,58,72,103)for K in(16,24,32,48,64));b72=banded_cell_ir(72,54.4,2,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[72],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);b103=banded_cell_ir(103,59.,2,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[103],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);ro=b72[9]<62. and b72[10]<64. and b103[9]<62. and b103[10]<64.;r_=A(-3,4);bv6=[(a,b,c,d,e,f)for a in r_ for b in r_ for c in r_ if(s2:=a*a+b*b+c*c)<=9 for d in r_ for e in r_ for f in r_ if s2+d*d+e*e+f*f<=9];av6=[v for v in bv6 if v>=(0,0,0,0,0,0)and any(v)];ev=lambda cs,x,p:E(c*pow(x,i,p)for i,c in enumerate(cs))%p;ids=[]
	for p in Mm._primes_upto(700):
		if p<=256:continue
		hr=[x for x in A(p)if ev(Mm.H_COEFFS,x,p)==0]
		if not hr:continue
		xh=hr[0];Qp=(-((Mm.U_BN254+1)*ev(Mm.W_COEFFS,xh,p)+2))%p
		if pow(Qp,(p-1)//2,p)==1:
			ry=next(y for y in A(1,p)if y*y%p==Qp);i3=pow(3,-1,p);xp=[pow(xh,i,p)for i in A(6)];zv=[E(Mm.ZK_NUM[i][j]*xp[j]for j in A(6))*i3%p for i in A(6)]
			ids.append((p,ry,zv))
			if D(ids)>=10:break
	Ar=Mm.build_exact_int_geom(dd['t4_geom'])[0];ws=Mm.load_witnesses()['special_q'];sqs=[s for s in ws if s[0]=='g'][:1]+[s for s in ws if s[0]=='f'][:1];rts=[];sp=H.sumprod
	sq_bs=[DC._SQ_BASIS_CACHE['sq162_g'],DC._SQ_BASIS_CACHE['sq213_f']]if'sq162_g'in DC._SQ_BASIS_CACHE and'sq213_f'in DC._SQ_BASIS_CACHE else None
	if sq_bs is None:
		sq_bs=[]
		for sq in sqs:
			_,Fv,AV,Av=sq[0],Mm.b62d(sq[1]),Mm.b62d(sq[2]),Mm.b62d(sq[3]);BV=pow(3,-1,Fv);AX=[pow(AV,i,Fv)for i in A(6)];Aw=[E(Mm.ZK_NUM[i][j]*AX[j]for j in A(6))*BV%Fv for i in A(6)];Uv=Aw+[-Av*x%Fv for x in Aw];Ax=pow(Uv[0],-1,Fv);AY=[[Fv if j==0 else 0 for j in A(12)]]+[[-Uv[i]*Ax%Fv-(Fv if-Uv[i]*Ax%Fv>Fv//2 else 0)if j==0 else 1 if j==i else 0 for j in A(12)]for i in A(1,12)];DC.bareiss_lll_12d(AY,Ar,1,1,False,11,40,(9,10));sq_bs.append(AY)
	for AY in sq_bs:
		for p,ry,zv in ids:
			c12=[(sp(zv,rw[:6])-ry*sp(zv,rw[6:]))%p for rw in AY];ca,cb=c12[:6],c12[6:];ha=[0]*p;hb=[0]*p
			for v in av6:ha[sp(ca,v)%p]+=1
			for v in bv6:hb[sp(cb,v)%p]+=1
			rts.append(E(ha[r]*hb[(-r)%p]for r in A(p))/(D(av6)*D(bv6)/p))
	mr=E(rts)/D(rts);mo=D(rts)==20 and abs(mr-1.)<.01 and min(rts)>.97 and max(rts)<1.03;import boot_dp as _BD;brts=[]
	_b_list=[DC._SQ_BASIS_CACHE['boot0']]if'boot0'in DC._SQ_BASIS_CACHE else _BD.get_live_boot_lattices(1)
	for _Bb in _b_list:
		for p,ry,zv in ids:
			c12=[(ry*sp(zv,rw[:6])-sp(zv,rw[6:]))%p for rw in _Bb];ca,cb=c12[:6],c12[6:];ha=[0]*p;hb=[0]*p
			for v in av6:ha[sp(ca,v)%p]+=1
			for v in bv6:hb[sp(cb,v)%p]+=1
			brts.append(E(ha[r]*hb[(-r)%p]for r in A(p))/(D(av6)*D(bv6)/p))
	bmr=E(brts)/D(brts);bmo=D(brts)==10 and abs(bmr-1.)<.01 and min(brts)>.97 and max(brts)<1.03;b85=banded_cell_ir(DC.BOOT_R,59.,1,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[DC.BOOT_R],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);ms=E(1./p for p in Mm._primes_upto(65536)if p>256);mto=ms<=H.log(16./8.)+.02;return dict(ok=io and co and po and ro and mo and bmo and mto and b103[0]<11.3 and b85[9]<62.,theta_6d6d_exact=io,radial_cov_exact=co,prefix_slice_exact=po,band_d1_ram_ok=ro and b85[9]<62.,mertens_16_8=round(ms,5),mertens_ok=mto,sq_incidence_pairs=D(rts),incidence_mean_ratio=round(mr,5),incidence_min_ratio=round(min(rts),5),incidence_max_ratio=round(max(rts),5),incidence_ok=mo,boot_incidence_pairs=D(brts),boot_incidence_mean_ratio=round(bmr,5),boot_incidence_ok=bmo,bot_R72_ir=round(b72[0],4),dag_R103_ir=round(b103[0],4),boot_R85_ir=round(b85[0],4),ram_boot_R85_1p_log2=round(b85[9],4),dag_R103_cfg=[b103[1],b103[2],round(b103[3],6)],ram_R103_1p_log2=round(b103[9],4),elapsed_s=round(time.time()-t0,3))
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)