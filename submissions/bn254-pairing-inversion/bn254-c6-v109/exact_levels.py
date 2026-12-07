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
_T56_C={};_BC_C={};_GT2_C=[None];_PS_C={}
def theta_5_6(rmax=117):
	if rmax in _T56_C:return _T56_C[rmax]
	m=rmax*rmax;t1=[0]*(m+1);k=0
	while k*k<=m:t1[k*k]+=1 if k==0 else 2;k+=1
	def cv(a,b):
		n,B=D(a),6;f=lambda x:int.from_bytes(b''.join(y.to_bytes(B,'little')for y in x),'little');cb=((f(a)*f(b))&((1<<(8*B*n))-1)).to_bytes(B*n,'little');return[int.from_bytes(cb[B*i:B*(i+1)],'little')for i in A(n)]
	t2=cv(t1,t1);t4=cv(t2,t2);t5=cv(t4,t1);t6=cv(t4,t2);p5=[0]*(m+1);p6=[0]*(m+1);s5=s6=0
	for i in A(m+1):s5+=t5[i];s6+=t6[i];p5[i]=s5;p6[i]=s6
	_T56_C[rmax]=(t5,t6,p5,p6);return _T56_C[rmax]
def banded_cell_ir(R,J,ns,sh,sc,zr,UR,cl,cb,ca):
	ky=(R,J,ns,sh,sc,zr,UR,cl,cb,ca)
	if ky in _BC_C:return _BC_C[ky]
	_,_,p5,p6=theta_5_6(I(117,R));R2=R*R;Eb=p6[R2];bs=None;lg=H.log
	for K in(16,24,32):
		S=[(m*R2)//K for m in A(K+1)];Az=[(p6[S[1]]-1)//2+1]+[(p6[S[j+1]]-p6[S[j]])//2 for j in A(1,K)];ak=E(Az[j]*p6[S[K-j]]for j in A(K))/UR;rc=E(Az[j]*(K-j)for j in A(K));br=p5[S[1]]+E(p5[S[m+1]]+p5[S[m]]for m in A(1,K));ar=(br+1)//2+K
		for P1 in A(22,35):
			x1=2.**P1;m1=8.*Eb+16.*K*x1
			if m1>(2.**62)/16.:continue
			pi=1.26*x1/lg(x1);c1=ns*pi*(cl*Eb+54.*br+4.*K*x1)/UR;c2=ns*pi*(27.*ar+cb*rc)/UR;h1=ak*ns*lg(P1/8.)*ca;h2=ns*lg(J/P1)*sh;ci=ak*(sc+zr);tt=c1+c2+h1+h2+ci
			if bs is None or tt<bs[0]:bs=(tt,K,P1,ak,c1,c2,h1,h2,ci,H.log2(m1),H.log2(Eb))
	_BC_C[ky]=bs;return bs
def cert_gt2_16(Mm):
	if _GT2_C[0]is not None:return _GT2_C[0]
	Hc=Mm.H_COEFFS;Hp=[i*Hc[i]for i in A(1,D(Hc))];ev=lambda c,z:E(a*(z**i)for i,a in enumerate(c));ez=[[complex(a,b)for a,b in r]for r in Mm.load_data()['t4_geom']['EMB_ZK']];rts=[ez[k][1]for k in A(3)]
	for k in A(3):
		z=rts[k]
		for _ in A(12):z-=ev(Hc,z)/ev(Hp,z)
		rts[k]=z
	a6=rts+[z.conjugate()for z in rts];po=[1+0j]
	for r in a6:
		po=[0j]+po
		for i in A(D(po)-1):po[i]-=r*po[i+1]
	ve=I(abs(po[i]-Hc[i])for i in A(7));er=6.*I(abs(ev(Hc,z))for z in a6)/min(abs(ev(Hp,z))for z in a6);zk=[[E(Mm.ZK_NUM[j][d]*(rts[k]**d)for d in A(6))/3. for j in A(6)]for k in A(3)];gt2=[[2.*E((zk[k][i].conjugate()*zk[k][j]).real for k in A(3))for j in A(6)]for i in A(6)];SC=65536;gt16=[[round(SC*gt2[i][j])for j in A(6)]for i in A(6)]
	def spd(m):
		n=D(m);X=[[F(m[i][j])for j in A(n)]for i in A(n)]
		for k in A(n):
			if X[k][k]<=0:return False
			for i in A(k+1,n):
				f=X[i][k]/X[k][k]
				for j in A(k,n):X[i][j]-=f*X[k][j]
		return True
	ll=90000;os=spd([[gt16[i][j]-(ll if i==j else 0)for j in A(6)]for i in A(6)]);em=4./ll;lc=6.*H.log2((1.+em)/(6.*SC));w=[F(x)for x in Mm.W_COEFFS];w2=Mm._pmul_h_q(w,w);ow=all(w2[i]==-4*w[i]+(-6 if i==0 else 0)for i in A(6));u=Mm.U_BN254;na=6*(u+1)**2-8*(u+1)+4;bb=0xa8ccdee3ccdbd36d;on=ow and na<=bb*bb
	_GT2_C[0]=dict(ok=os and on and ve<1e-13 and er<1e-13,gt16=gt16,lg_cg=lc,bb=bb,lam_lo=ll,eps_m=em,ve=ve,er=er,na=na,rts=rts,zk=zk,ok_w2=ow,ok_na=on,ok_spd=os);return _GT2_C[0]
def spd_int(m):
	n=D(m);X=[r[:]for r in m];pv=1
	for k in A(n):
		p=X[k][k]
		if p<=0:return False
		for i in A(k+1,n):
			a=X[i][k]
			for j in A(k+1,n):X[i][j]=(p*X[i][j]-a*X[k][j])//pv
		pv=p
	return True
def sylvester_M0(B,g,lc,bb):
	sp=H.sumprod;Ga=[[sp(g[p],B[i][:6])for p in A(6)]for i in A(12)];Gb=[[sp(g[p],B[i][6:])for p in A(6)]for i in A(12)];GB=[[bb*sp(B[i][:6],Ga[l])+sp(B[i][6:],Gb[l])for l in A(12)]for i in A(12)]
	hi=I(E(abs(x)for x in r)for r in GB);lo=I(GB[i][i]for i in A(12))
	for _ in A(16):
		md=(lo+hi)//2
		if spd_int([[(md if i==j else 0)-GB[i][j]for j in A(12)]for i in A(12)]):hi=md
		else:lo=md
	ll=min(GB[i][i]for i in A(12))//16;ok_lo=spd_int([[GB[i][j]-(ll if i==j else 0)for j in A(12)]for i in A(12)])
	while ll>1 and not ok_lo:ll//=4;ok_lo=spd_int([[GB[i][j]-(ll if i==j else 0)for j in A(12)]for i in A(12)])
	return lc+6.*H.log2(hi),ok_lo and ll>0,H.log2(I(1,ll))
def det_wc_knap(rg,vs,Lt,tau,sc=4):
	T=H.ceil(tau*sc);dp=[0.]*(T+1);ch=[None]*(T+1)
	for(lo,hi),v in zip(rg,vs):
		if hi<=59. or lo>=Lt:continue
		wm=H.floor(lo*sc)
		if wm<=T:
			for s in A(wm,T+1):
				nv=dp[s-wm]+v
				if nv>dp[s]:dp[s]=nv;ch[s]=(lo,hi,wm)
	cf=[];s=T
	while s>0 and ch[s]is not None:cf.append((ch[s][0],ch[s][1]));s-=ch[s][2]
	return dp[T],cf
def sup_psurv(St,md,p5,lo=None):
	l0=I(St+1,lo or St+1);ky=(St,md,l0)
	if ky not in _PS_C:_PS_C[ky]=I(p5(m,59.,m-St,512)for m in A(l0,md+1))
	return _PS_C[ky]
def eval_sieved_boot_block(Mm,DC,U,C2,D3,Aa,BQ,C3,C7,Ab,bb,bm,bp,D9,Ax,bw,Au,AL,gf,A7,A4,A8,BP,rt,p5,AI,Ct):
	import fd_bounds as FB;M0,Lt,Rb,tau,sl,mlo,fjv,ftl=DC.BOOT_SIEVE_CFG;md=H.ceil(M0+12.*H.log2(Rb));S2=md-tau;S0=S2-sl;kA=int(tau//59);W,Ed=FB.df_sg(59.,Lt,96,kA,96,0,tau,());rl=lambda u:1. if u<=1. else(rt[H.ceil(u*1024)]if H.ceil(u*1024)<D(rt)else 0.)
	ps=E(wt if md-(r*59.+(i+1)*Ed)<=0 else wt*rl((md-(r*59.+(i+1)*Ed))/59.)for r,ar in W.items()for i,wt in enumerate(ar)if wt)
	bv=BP('g',md,Lt,96,kA,0,0.,sl,59.);pb=gf(H.ceil(4.*md/59.),A7,A4,300,A8);mu=U[Rb]*ps*DC.C6*fjv*ftl*I(0.,1.-bv)*Aa*(1.-(1.-DC.t)*(md/20.+kA))*I(0.,1.-pb)
	p0=I(DC.C5,(1.+DC.BJ*mu/DC.AY)**-DC.AY)if mu>0 else 1.;el=1./(1.-p0)if p0<1. else 1e99
	if DC.DESCBK_BANDED_ON:bc=banded_cell_ir(Rb,59.,1,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[Rb],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);cc=bc[0]
	else:cc=H.log(59./8.)*DC.SIEVE_HIT+DC.SCAN+DC.ZERO+(.171875+140./(.7087*Rb)if DC.BOUND_CELL_Q2_ON else DC.Cy);br=H.log2(theta_5_6(I(117,Rb))[3][Rb*Rb]);bc=(cc,0,0,1.,0.,0.,0.,0.,0.,br,br)
	ws=U[Rb]*cc+(2.**DC.DA(59.))*DC.PAIR_SETUP+2.*DC.FIX_LLL;n1=U[Rb]*(DC.DAG_SURV_X*2.*sup_psurv(S0,md,p5)+ps);n2=min(n1,U[Rb]*(DC.DAG_SURV_X*2.*sup_psurv(S2,md,p5,mlo)+ps))
	c1=DC.NORMS+DC.TDIV+Au(59.,md,n1)+DC.IDEAL;c2=DC.BL*(H.ceil(md/64.)*5.+10.)+AL(59.,md,DC.t)+AL(Lt,tau,DC.t)+kA*DC.PRIME;wc=n1*c1+n2*c2;wl=ws+wc
	rg=sorted(a[0]for a in BQ if a[1]=='g');wg=[BQ[a,'g']for a in rg];pg=[C3[a,'g']for a in rg];cg=[C7[a,'g']for a in rg]
	wd,wcf=det_wc_knap(rg,wg,Lt,tau,4);pd,pcf=det_wc_knap(rg,pg,Lt,tau,4);cd,ccf=det_wc_knap(rg,cg,Lt,tau,4)
	w0,p_,c0=bw(H.ceil(4.*md/59.),A7,A4,'g');wd+=w0;pd+=p_;cd+=c0;pe=abs(c0-gf(H.ceil(4.*md/59.),A7,A4,A8,590))
	er=1./(1.-pd)if pd<1. else None;B7=float(1<<59);wo=er*(el*wl+wd+B7)if er else 1e99;ek=2.*wo/AI;tl=H.log2(ek);p2x=I(DC.C5,(1.+.25*mu)**-1.)if mu>0 else 1.
	return dict(ok=pd<=.6 and er is not None and er<2.5 and bv<.001 and (kA+1)*59>tau,mode='pure_k1_boole_wald_sieved_boot',nodes=D(Ab),lb=59.,nb_r=DC.AY,nb_alpha=DC.BJ,p0_floor=DC.C5,base_prim=D3,counted_frac=Aa,two_log=tl,desc_cap_log2=Ct,markov_cap_fail=ek/2.**Ct,two_dag=H.log2(2.*er*wd/AI),two_boot_exp=H.log2(2.*er*el*wl/AI),boot_cfg=[M0,Lt,Rb,tau,sl,mlo,fjv,ftl],boot_m_det=md,boot_S2=S2,boot_S0=S0,boot_kA_nonbinding=kA,boot_p_sm=ps,boot_bp_g=bv,boot_mu=mu,boot_p0=p0,boot_e_lat=el,boot_pz_c2_max=round(1.+1./mu if mu>0 else 0.,3),boot_cell_ir=round(cc,4),boot_band_d1_cfg=list(bc[1:4]),boot_s1_ir_per_cell=round(n1*c1/U[Rb],4),boot_s2_ir_per_cell=round(n2*c2/U[Rb],4),boot_w_lat_log2=round(H.log2(wl),4),boot_two_log_if_charge8=H.log2(2.*er*(wl/(1.-p2x)+wd+B7)/AI),boot_two_log_if_survivors_x4=H.log2(2.*er*(el*(ws+4.*wc)+wd+B7)/AI),boot_prob=1.-p0,boot_miss=pb,phi_dag_one=pd,p_boot_tree=pd,e_runs_per_log=er,e_trials_per_log=er*el,c_det_one=cd,w_dag_one=wd,w_dag_one_wc=wd,phi_dag_one_wc=pd,e_runs_per_log_wc=er,c_det_one_wc=cd,boot_knap=dict(on=True,mode='det_wc_knap_sc4',rows=rg,w_vals=wg,phi_vals=pg,c_vals=cg,w_cfg=wcf,phi_cfg=pcf,c_cfg=ccf,sc=4,params=dict(LB=59.,L_top=Lt,tau=tau,kA=kA)),bot_subbins_on=bool(DC.BOT_SUBBINS_ON),bot_subbins_n=D(bb['f'])+D(bb['g']),bot_subbins_part_err=pe,bot_subbins_mu_min=bm if DC.BOT_SUBBINS_ON else min(D9.values()),bot_subbins_p0_max=bp if DC.BOT_SUBBINS_ON else I(Ax.values()),bot_jcut=DC.CT_CUT,bot_r=(DC.BOT_R,),bot_mu=D9,bot_p0=Ax,bbw=w0,bbp=p_,bbc=c0,p_node_abort=0.,p_repeat_loss=0.,p_descent_fail=0.,repeat_prob=0.,mu_min=min(a['mu']for a in Ab.values()),p0_max=I(a['p0']for a in Ab.values()),p0_min=min(a['p0']for a in Ab.values()),boot_x_ea=59.,boot_root_retained_bytes_log2=0.,boot_root_bytes_log2=62.,boot_c_a_bytes_log2=round(bc[10],4),boot_1p_bytes_log2=round(bc[9],4),boot_split_ps_ir_log2=58.324,boot_split_det_charge_log2=59.,boot_2gate_on=False,boot_3gate_on=False,boot_sg_on=False,boot_2gate_mono=True,boot_dp_pair_loss=0.,boot_dp_fix_ir=2.*DC.FIX_LLL)
def verify_cells_theta(dd,rmax=117):
	_,T,_,N=theta_5_6(rmax);sp=H.sumprod;O={r:(sp(T[:r*r+1],N[r*r::-1])-1)//2 for r in A(2,rmax+1)};H_={int(k):v for k,v in dd['cells'].items()};E_=sorted(r for r in H_ if 2<=r<=rmax);V_=all(H_[r]==O[r]for r in E_);I_=sorted({r[7]for r in dd['plan59']});X_=all(type(r)is int and r in H_ and 2<=r<=rmax for r in I_);Y_=dict(H_);Y_[E_[D(E_)//2]]+=1;Z_=not all(Y_[r]==O[r]for r in E_);b_=all(N[r*r]<=H.pi**3/6.*(r+H.sqrt(6.)/2.)**6 for r in A(2,rmax+1));return dict(ok=V_ and X_ and Z_ and b_ and D(E_)>=D(I_),na6_gauss_ub_ok=b_,keys_checked=D(E_),rmax=rmax,largest_key_checked=E_[-1],all_keys_exact=V_,plan_rows=D(dd['plan59']),plan_radii=D(I_),plan_radius_min=I_[0],plan_radius_max=I_[-1],plan_radii_all_checked_keys=X_,control_off_by_one_detected=Z_,unchecked_keys_above_rmax=[r for r in sorted(H_)if r>rmax],cells4=H_[4],cells4_theta=O[4])
def verify_det_wc_knapsack(dc,dd):
	bk=dc['boot_knap'];rg,wg,pg,cg=bk['rows'],bk['w_vals'],bk['phi_vals'],bk['c_vals'];pr=bk['params'];Lt,tau=pr['L_top'],pr['tau'];w2,_=det_wc_knap(rg,wg,Lt,tau,4);p2,_=det_wc_knap(rg,pg,Lt,tau,4);c2,_=det_wc_knap(rg,cg,Lt,tau,4);return dict(ok=abs(w2+dc['bbw']-dc['w_dag_one'])<=1e-9*I(1.,dc['w_dag_one'])and abs(p2+dc['bbp']-dc['phi_dag_one'])<=1e-12 and abs(c2+dc['bbc']-dc['c_det_one'])<=1e-12 and (pr['kA']+1)*59>tau,mode='det_wc_knap_sc4',L_top=Lt,tau=tau,kA_nonbinding=pr['kA'],phi_dag_wc=round(dc['phi_dag_one'],6),w_dag_wc_log2=round(H.log2(dc['w_dag_one']),4))
def verify_v108_sieved_boot_and_band_d1(Mm,DC,n_prod_lat=1):
	import boot_dp as BD,fd_bounds as FB;t0=time.time();ct=cert_gt2_16(Mm);M0,Lt,Rb,tau,sl,mlo,fjv,ftl=DC.BOOT_SIEVE_CFG;md=H.ceil(M0+12.*H.log2(Rb));S2=md-tau;kA=int(tau//59);c=BD.ctx();ms=[];lo_ok=True;vl=0;mn_b=1e99;jv_n=jv_t=0;rg=random.Random(20261207);rts,zk=ct['rts'],ct['zk'];As=[(Mm.U_BN254+1)*E(Mm.W_COEFFS[d]*(rts[k]**d)for d in A(6))+2 for k in A(3)];_,DU,_,_,_,_=Mm.build_exact_int_geom(Mm.load_data()['t4_geom']);sp=H.sumprod;qf=lambda m,x:E(x[i]*sp(m[i],x)for i in A(6));lm=[]
	for j in A(n_prod_lat):
		B=BD.k(c,j);m0,ol,_=sylvester_M0(B,ct['gt16'],ct['lg_cg'],ct['bb']);ms.append(m0);lo_ok&=ol;sm=0.;nb=100 if n_prod_lat>1 else 40
		for _ in A(nb):
			g=[rg.gauss(0,1)for _ in A(12)];gn=H.sqrt(E(x*x for x in g));rd=rg.random()**(1./12.);cv=[x*(rd/gn)for x in g];va=[E(cv[i]*B[i][p]for i in A(12))for p in A(6)];vb=[E(cv[i]*B[i][6+p]for i in A(12))for p in A(6)];sc=I(I(abs(x)for x in va),I(abs(x)for x in vb),1e-30);vs=[x/sc for x in va];ws=[x/sc for x in vb];lg=0.
			for ki in A(3):ak=E(vs[p]*zk[ki][p]for p in A(6));bk=E(ws[p]*zk[ki][p]for p in A(6));vk=As[ki]*ak*ak+bk*bk;lg+=H.log2(vk.real**2+vk.imag**2)+4.*H.log2(sc)
			if lg>m0+1e-6:vl+=1
			if lg+12.*H.log2(Rb)<mn_b:mn_b=lg+12.*H.log2(Rb)
			jv_t+=1;jv_n+=all(ct['bb']*qf(DU[k],va)+qf(DU[k],vb)>=0 for k in A(6));sm+=2.**(-.145*(lg-1712.))
		lm.append(sm/nb)
	np=E(1 for x in ms if x<=M0);c2l=1.+(E((x-E(lm)/D(lm))**2 for x in lm)/(D(lm)-1))/((E(lm)/D(lm))**2)if D(lm)>1 else 1.;U={int(k):v for k,v in Mm.load_data()['descent']['cells'].items()};_,t6,_,p6=theta_5_6(105);io=all(E((t6[s]//2)*p6[R*R-s]for s in A(1,R*R+1))+(p6[R*R]-1)//2==U[R]for R in(20,35,58,67,80,85,90,103));co=all(R*R-(0 if j==0 else(j*R*R)//K+1)<=((K-j)*R*R)//K for R in(35,58,85,103)for K in(16,24,32)for j in A(K));b8=banded_cell_ir(Rb,59.,1,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[Rb],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);b1=banded_cell_ir(103,59.,2,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[103],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);ro=b8[9]<62. and b8[10]<64. and b1[9]<62. and b1[10]<64.;rt=Mm.rho_tab_1024();rl=lambda u:1. if u<=1. else(rt[H.ceil(u*1024)]if H.ceil(u*1024)<D(rt)else 0.);W0,E0=FB.df_sg(59.,Lt,96,kA,96,0,tau,());bk={}
	for r,ar in W0.items():
		for i,wt in enumerate(ar):
			if wt:b=H.ceil(r*59.+(i+1)*E0);bk[b]=bk.get(b,0.)+wt
	p0=E(wt if md-b<=0 else wt*rl((md-b)/59.)for b,wt in bk.items());bi=sorted(bk.items());mm=1e99
	for m in A(mlo,md+1):
		te=min(tau,m-S2);pm=0.
		for b,wt in bi:
			if b>te:break
			pm+=wt if m-b<=0 else wt*rl((m-b)/59.)
		if pm/p0<mm:mm=pm/p0
	ok=ct['ok']and np==n_prod_lat and lo_ok and vl==0 and mn_b>mlo+500. and jv_n/jv_t>=fjv-.08 and io and co and ro and mm>=1.-1e-12 and (kA+1)*59>tau;return dict(ok=ok,cert_gt2_ok=ct['ok'],w2_exact=ct['ok_w2'],na_le_bb2=ct['ok_na'],sylvester_lam_lo=ct['lam_lo'],lg_cg_cert=round(ct['lg_cg'],6),n_prod_lat=n_prod_lat,n_pass_M0=np,M0_cap=M0,M0_max_obs=round(I(ms),3),lam_min_certified=lo_ok,ball_viols=vl,ball_min_norm_bits=round(mn_b,2),m_min_thr=mlo,jv_frac_obs=round(jv_n/jv_t,4),c2_lat_obs=round(c2l,4),theta_6d6d_exact=io,radial_cov_exact=co,band_d1_ram_ok=ro,boot_R85_ir=round(b8[0],4),dag_R103_ir=round(b1[0],4),mono_n_checked=md-mlo+1,mono_step=1,mono_p_use_min_ratio=round(mm,6),kA_nonbinding=kA,elapsed_s=round(time.time()-t0,3))
def verify_full_ball_c2_audit(Mm,n_lat=150):
	import boot_dp as BD;t0=time.time();cm=BD.ctx(-3);sn,sd=cm['wa'],cm['wb'];cb=[[1 if j==i else 0 for j in A(12)]for i in A(12)]
	for i in A(12):
		for j in A(i+1,12):
			for s in(1,-1):v=[0]*12;v[i]=1;v[j]=s;cb.append(v)
	for i in A(12):
		for j in A(i+1,12):
			for k in A(j+1,12):
				for s1 in(1,-1):
					for s2 in(1,-1):v=[0]*12;v[i]=1;v[j]=s1;v[k]=s2;cb.append(v)
	ps=Mm._primes_upto(1<<18);mk=lambda a:[(H.prod(a[i:i+256]),a[i:i+256])for i in A(0,D(a),256)];cl=mk([p for p in ps if p<=4096]);ch=mk([p for p in ps if p>4096])
	def st(n,cks):
		a=1
		for pr,pl in cks:
			g=H.gcd(n,pr)
			if g>1:
				for q in pl:
					while n%q==0:n//=q;a*=q
		return a,n
	_,DU,_,_,_,_=Mm.build_exact_int_geom(Mm.load_data()['t4_geom']);sp=H.sumprod;qf=lambda m,x:E(x[i]*sp(m[i],x)for i in A(6));S2,tu=1<<40,1<<60;Xa=[];Xj=[]
	for e in A(1,n_lat+1):
		B=BD.lattice_e(cm,e);ca=cj=0
		for cv in cb:
			vv=[E(cv[i]*B[i][k]for i in A(12))for k in A(12)];ng=BD.ng(cm,vv)
			if ng<S2:continue
			av,mv=st(ng,cl)
			if av<S2 or mv>tu:continue
			if st(mv,ch)[1]!=1 or not Mm.is_ideal_primitive_oh(vv[:6],vv[6:]):continue
			ca+=1;cj+=all(sn*qf(DU[k],vv[:6])+sd*qf(DU[k],vv[6:])>=0 for k in A(6))
		Xa.append(ca);Xj.append(cj)
	mu=E(Xj)/n_lat;c2=E(x*(x-1)for x in Xj)/n_lat/(mu*mu)if mu>0 else 0.;ph=E(1 for x in Xj if x>=1)/n_lat;nb=1.-1./(1.+.5*mu);mua=E(Xa)/n_lat;c2a=E(x*(x-1)for x in Xa)/n_lat/(mua*mua)if mua>0 else 0.
	return dict(ok=mu>0 and c2<3. and ph>nb and c2<c2a,u=-3,n_lat=n_lat,cands_per_lat=D(cb),tot_cands=n_lat*D(cb),raw_c2=round(c2a,4),jv_tot=E(Xj),jv_mu=round(mu,4),jv_c2=round(c2,4),jv_p_hit=round(ph,4),jv_nb_lb=round(nb,4),elapsed_s=round(time.time()-t0,3))
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)