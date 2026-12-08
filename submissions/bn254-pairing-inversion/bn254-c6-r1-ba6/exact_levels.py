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
import math as H,random,json,sys,time,lzma
from pathlib import Path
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
def verify_cells_theta(dd,rmax=117):
	import fd_bounds as FB;c6,T6,_=FB._d6_tabs(rmax*rmax);Q_=H.sumprod;G_={r:(Q_(c6[:r*r+1],T6[r*r::-1])-1)//2 for r in A(2,rmax+1)};E_={int(k_):v for(k_,v)in dd['cells'].items()};C_=sorted(k_ for k_ in E_ if 2<=k_<=rmax);J_=all(E_[k_]==G_[k_]for k_ in C_);F_=sorted({row[7]for row in dd['plan59']});K_=all(type(r)is int and r in E_ and 2<=r<=rmax for r in F_);L_=dict(E_);L_[C_[D(C_)//2]]+=1;M_=not all(L_[k_]==G_[k_]for k_ in C_);N_=all(T6[r*r]<=H.pi**3/6.*(r+H.sqrt(6.)/2.)**6 for r in A(2,rmax+1));return dict(ok=J_ and K_ and M_ and N_ and D(C_)>=D(F_),na6_gauss_ub_ok=N_,keys_checked=D(C_),rmax=rmax,largest_key_checked=C_[-1],all_keys_exact=J_,plan_rows=D(dd['plan59']),plan_radii=D(F_),plan_radius_min=F_[0],plan_radius_max=F_[-1],plan_radii_all_checked_keys=K_,control_off_by_one_detected=M_,unchecked_keys_above_rmax=[k_ for k_ in sorted(E_)if k_>rmax],cells4=E_[4],cells4_theta=G_[4])
def _load_s16_hdr(Mm):
	raw=lzma.decompress(Mm.b94d((Path(__file__).resolve().parent/'boot_s16.b85').read_bytes()));return json.loads(raw.partition(b'\n')[0])
def _build_lq(Mm,DC,q,rt,eta,G6):
	bg=pow(3,-1,q);cg=[1]
	for _ in A(5):cg.append(cg[-1]*rt%q)
	e0=[E(Mm.ZK_NUM[b_][a_]*cg[a_]for a_ in A(6))*bg%q for b_ in A(6)];e1=e0+[(-eta*x)%q for x in e0];g0=pow(e1[0],-1,q);B_=[[q if i_==0 else 0 for i_ in A(12)]]
	for i_ in A(1,12):aj=(-e1[i_]*g0)%q;aj=aj-q if aj>q//2 else aj;B_.append([aj if j_==0 else(1 if j_==i_ else 0)for j_ in A(12)])
	return DC.bareiss_lll_12d(B_,G6,1,1,False,9,10,ret_dl=True)
def verify_h5_qaux_and_adaptive(Mm,DC,BDP):
	import fd_bounds as FB,v20_lat_b2 as V2;t0=time.time();G6,_,_,_,_,Gsc=Mm.build_exact_int_geom(Mm.load_data()['t4_geom']);ctx=BDP.ctx(Mm.U_BN254);hdr=_load_s16_hdr(Mm)['h5_adapt']
	# 1. Verify LOW_BAND_QAUX_PS are real BN254 g-side split primes < 2^8 and L_{q*p_j} re-randomizes 12D basis
	aux_ps=FB.LOW_BAND_QAUX_PS[1:];aux_roots={}
	for pj in aux_ps:
		assert Mm._isp(pj)and pj<256
		rt=next(r for r in A(pj)if V2._eval_poly(Mm.H_COEFFS,r,pj)%pj==0 and(de:=-((Mm.U_BN254+1)%pj*V2._eval_poly(Mm.W_COEFFS,r,pj)+2)%pj)and V2._sqrt_mod(pow(de,-1,pj),pj)>0)
		de=-((Mm.U_BN254+1)%pj*V2._eval_poly(Mm.W_COEFFS,rt,pj)+2)%pj;aux_roots[pj]=(rt,V2._sqrt_mod(pow(de,-1,pj),pj))
	q_test=hdr['un'][:24]
	div_err=0;ov_hit=0;ov_tot=0;x0s=[];x1s=[]
	qnorm=lambda v:E(v[i]*G6[i][j_]*v[j_]for i in A(6)for j_ in A(6))+E(v[6+i]*G6[i][j_]*v[6+j_]for i in A(6)for j_ in A(6))
	for q,rt,eta in q_test:
		B0,_=_build_lq(Mm,DC,q,rt,eta,G6)[:2];s0={O(P(v))for v in B0[:4]};n0=.5*H.log2(qnorm(B0[0])/Gsc)-H.log2(q)/12.
		for pj in aux_ps[:3]:
			rp,ep=aux_roots[pj];N_=q*pj;iq=pow(q,-1,pj);ip=pow(pj,-1,q);rt_=(rt*pj*ip+rp*q*iq)%N_;et_=(eta*pj*ip+ep*q*iq)%N_
			Bj,_=_build_lq(Mm,DC,N_,rt_,et_,G6)[:2];sj={O(P(v))for v in Bj[:4]};ov_hit+=D(s0&sj);ov_tot+=4
			for v in Bj[:2]:div_err+=int(BDP.ng(ctx,v)%N_!=0)
			x0s.append(n0);x1s.append(.5*H.log2(qnorm(Bj[0])/Gsc)-H.log2(N_)/12.)
	mx0,mx1=E(x0s)/D(x0s),E(x1s)/D(x1s);num=E((a_-mx0)*(b_-mx1)for a_,b_ in zip(x0s,x1s));den=H.sqrt(E((a_-mx0)**2 for a_ in x0s)*E((b_-mx1)**2 for b_ in x1s))
	corr=num/den if den>0 else 0.
	ad_err=0;b0a=[];b0u=[]
	for idx_ in A(12):
		qc,rc,ec=hdr['ch'][idx_];qu,ru,eu=hdr['un'][idx_]
		Bc,_=_build_lq(Mm,DC,qc,rc,ec,G6)[:2];Bu,_=_build_lq(Mm,DC,qu,ru,eu,G6)[:2]
		b0a.append(.5*H.log2(qnorm(Bc[0])/Gsc)-H.log2(qc)/12.);b0u.append(.5*H.log2(qnorm(Bu[0])/Gsc)-H.log2(qu)/12.)
		for v in Bc[:2]:ad_err+=int(BDP.ng(ctx,v)%qc!=0)
		for v in Bu[:2]:ad_err+=int(BDP.ng(ctx,v)%qu!=0)
	ok=D(aux_roots)==D(aux_ps)and div_err==0 and ov_hit/max(1,ov_tot)<=.15 and corr<=.35 and ad_err==0 and hdr['n']==39 and hdr['s18_ratio']>=.95 and abs(hdr['b0_diff'])<=.05 and abs(hdr['gs_diff'])<=.08
	return dict(ok=ok,qaux_ps=list(aux_ps),qaux_pairs_checked=D(x0s),qaux_div_errs=div_err,qaux_basis_overlap=round(ov_hit/max(1,ov_tot),4),qaux_b0_corr=round(corr,4),adaptive_n_pairs=hdr['n'],adaptive_live_replayed=12,adaptive_live_div_errs=ad_err,adaptive_live_b0_diff=round(E(b0a)/12.-E(b0u)/12.,4),adaptive_full39_s18_ratio=hdr['s18_ratio'],adaptive_full39_b0_diff=hdr['b0_diff'],adaptive_full39_gs_diff=hdr['gs_diff'],adaptive_full39_ng_diff=hdr['ng_diff'],elapsed_s=round(time.time()-t0,3))
def verify_boot_deep_evidence(Mm,DC,BDP):
	t0=time.time();hdr=_load_s16_hdr(Mm);ctx=BDP.ctx(Mm.U_BN254)
	d28=hdr['prod_s28'];kp,kc=d28['kp'],d28['kc']
	s28p=E(d28['sp'])/kp/100.;s28c=E(d28['sc'])/kc/100.;r28=s28p/s28c
	d59=hdr['prod_s59'];p59=d59['p'];r59=d59['r'];n59=d59['n']
	c59p=E(1 for _,ps in p59 for p in ps if 20<H.log2(p)<=59);c59r=E(1 for ps in r59 for p in ps if 20<H.log2(p)<=59)
	b59p=E(H.log2(p)for _,ps in p59 for p in ps if 20<H.log2(p)<=59)/n59;b59r=E(H.log2(p)for ps in r59 for p in ps if 20<H.log2(p)<=59)/n59
	c61p=E(1 for _,ps in p59 for p in ps if 20<H.log2(p)<=61.42);c61r=E(1 for ps in r59 for p in ps if 20<H.log2(p)<=61.42)
	c85p=E(1 for _,ps in p59 for p in ps if 59<H.log2(p)<=85);c85r=E(1 for ps in r59 for p in ps if 59<H.log2(p)<=85)
	p59_prime_errs=E(1 for _,ps in p59 for p in ps if not Mm._isp(p))+E(1 for ps in r59 for p in ps if not Mm._isp(p))
	p59_div_errs=0;p59_live=0
	for idx,ps in p59[:4]:
		rng=random.Random(BDP.f+idx);b0=BDP.lattice_e(ctx,rng.randrange(1,ctx['r']))[0];nv=BDP.ng(ctx,b0)
		for p in ps:p59_div_errs+=int(nv%p!=0)
		p59_live+=1
	m6=hdr['mini_6reg'];tot_obs=E(r['obs']for r in m6);tot_kept=E(r['k']for r in m6);min_ci_lo=min(r['ci'][0]for r in m6)
	mini_live=0;mini_errs=0;ctxs={}
	for row in m6:
		uv=row['u'];an=ctxs.setdefault(uv,BDP.ctx(uv));N_,e_,U_=row['LB'],row['Lt'],row['U'];lim=int(2.**N_);sv=bytearray(b'\x01')*(lim+1);sv[:2]=b'\x00\x00'
		for ii in A(2,int(lim**.5)+1):
			if sv[ii]:sv[ii*ii::ii]=b'\x00'*((lim-ii*ii)//ii+1)
		ps=[ii for ii in A(2,lim+1)if sv[ii]];pr=1
		for p in ps:pr*=p
		for idx in row['po'][:3]:
			rg=random.Random(row['seed']+uv*1000003+idx);b0=BDP.lattice_e(an,rg.randrange(1,an['r']))[0];nv=BDP.ng(an,b0)
			if not(nv and Mm.is_ideal_primitive_oh(b0[:6],b0[6:])):mini_errs+=1;continue
			rm=nv;P_=nv;g0=H.gcd(rm,pr)
			if g0>1:
				for p in ps:
					if g0%p==0:
						while rm%p==0:rm//=p;P_//=p
			if P_>2.**U_:mini_errs+=1
			mini_live+=1
	ba_inv=1./DC.BA
	ok=kp>=990 and r28>=1.0 and p59_prime_errs==0 and p59_div_errs==0 and p59_live==4 and c59p/max(1,c59r)>=.95 and tot_obs>=400 and min_ci_lo>ba_inv and mini_errs==0 and mini_live==18
	return dict(ok=ok,zero_active_count_caps=True,boot_charge=DC.BA,one_over_ba=round(ba_inv,4),prod_s28=dict(kept=kp,s28_prod=round(s28p,3),s28_ctrl=round(s28c,3),ratio=round(r28,4),bands_prod=[round(x/kp/100.,3)for x in d28['sp']],bands_ctrl=[round(x/kc/100.,3)for x in d28['sc']]),prod_s59=dict(n=n59,cnt_20_59_prod=c59p,cnt_20_59_rand=c59r,cnt_ratio=round(c59p/c59r,4),bits_20_59_prod=round(b59p,2),bits_20_59_rand=round(b59r,2),bits_ratio=round(b59p/b59r,4),cnt_20_61p4_prod=c61p,cnt_20_61p4_rand=c61r,cnt_59_85_prod=c85p,cnt_59_85_rand=c85r,all_primes_checked_errs=p59_prime_errs,live_norm_replayed=p59_live,live_div_errs=p59_div_errs),mini_6regime=dict(regimes=D(m6),total_kept=tot_kept,total_3g_obs=tot_obs,min_ci95_lo=min_ci_lo,strictly_above_one_over_ba=min_ci_lo>ba_inv,live_replayed=mini_live,live_errs=mini_errs,table=[dict(u=r['u'],n=r['k'],m=r['m'],m_over_LB=r['mLB'],m_over_Ltop=r['mLt'],obs=r['obs'],ctrl=r['ctrl'],mod=r['mod'],obs_vs_mod=r['om'],ci95=r['ci'])for r in m6]),elapsed_s=round(time.time()-t0,3))
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
