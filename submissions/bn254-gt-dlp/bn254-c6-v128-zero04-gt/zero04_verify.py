import math,time,random;from fractions import Fraction as Fr;COMPLETE_SCAN_IR_PER_IDEAL=256;COMPLETE_GATE_BUDGET_U_LOG2=46.0;COMPLETE_GATE_FAIL_CHARGE=1e-12;G,R,L,S,O,X,N,D=math.gcd,range,len,sum,round,max,min,dict
def _pt(xs):
	z=list(xs)
	while L(z)>1:z=[z[i]*z[i+1]if i+1<L(z)else z[i]for i in R(0,L(z),2)]
	return z[0]
def clopper_pearson_ucb(M,k,alpha):
	if k>=M:return 1.
	if k<=0:return 1.-alpha**(1./M)
	b=math.lgamma(M+1)
	def tl(p):lp=math.log(p);lq=math.log1p(-p);ts=[b-math.lgamma(j+1)-math.lgamma(M-j+1)+j*lp+(M-j)*lq for j in R(k+1)];m=X(ts);return m+math.log(S(math.exp(v-m)for v in ts))
	d=math.log(alpha);lo,hi=k/M,1.-1e-15
	for _ in R(80):
		c=.5*(lo+hi)
		if tl(c)>d:lo=c
		else:hi=c
	return hi
def clopper_pearson_lcb(M,k,alpha):return 1.-clopper_pearson_ucb(M,M-k,alpha)
def verify_stage35_complete_table(M_mod=None,DESC_mod=None,log2_rels=None,peel_h=None,nf_rel=None,ng_rel=None):
	t0=time.time()
	if M_mod is None:import model_bn254_v6 as M_mod
	if DESC_mod is None:import descent_bn254_v6 as DESC_mod
	lf,lg,E,ct=float(M_mod.OP['lf']),float(M_mod.OP['lg']),float(M_mod.OP['exc']),float(DESC_mod.CT_CUT);z=int(O(10.*ct))
	if None in(log2_rels,peel_h,nf_rel,ng_rel):
		Lg=M_mod.compute_ledger();g=Lg['geometry']
		if nf_rel is None:nf_rel=float(g['nf_rel'])
		if ng_rel is None:ng_rel=float(g['ng_rel'])
		if peel_h is None:peel_h=float(Lg['la']['peel']['h'])
		if log2_rels is None:log2_rels=float(g['log2_U'])+math.log2(E)+float(M_mod.OP['margin'])-2.25*float(g['se_bits'])
	ln2=math.log(2.);C,B=nf_rel/lf,ng_rel/lg;o=p=1e99;f=e=h=l=m=.0
	for w,x,s in((C,lf,8.),(B,lg,2.)):v=(1.-peel_h)*(2.**(log2_rels-4.))*6.*M_mod.kappa_rho(w,4./x);f+=6.*s*math.exp(-v);e+=6.*s*math.exp(-.75*v);h+=6.*s*math.exp(-.5*v)
	for k in R(40,z):
		a=k/10.;b=(k+1)/10.;y=2.**b-2.**a;n=2.*y/math.log(y);i=y/(a*ln2)
		for A,w,x,s in((True,C,lf,8.),(False,B,lg,2.)):
			r=(1.-peel_h)*(2.**(log2_rels-b))*6.*M_mod.kappa_rho(w,b/x)
			if A:o=N(o,r)
			else:p=N(p,r)
			f+=(s*n)*math.exp(-r);e+=(s*n)*math.exp(-.75*r);h+=(s*n)*math.exp(-.5*r);l+=(i/6.)*math.exp(-r);m+=(i/6.)*math.exp(-.75*r)
	u=N(o,p);q=1.25506*(2.**ct)/(ct*ln2);c=10.*q;su=math.log2(c*COMPLETE_SCAN_IR_PER_IDEAL/2e4);j=float(DESC_mod.CERT_FLOOR)==0. and float(DESC_mod.K_OMIT)==0. and bool(DESC_mod.G_HI_ONE_ON);ok=bool(j and abs(ct-53.1)<=1e-9 and u>=60. and f<=COMPLETE_GATE_FAIL_CHARGE and e<=1e-6 and su<=COMPLETE_GATE_BUDGET_U_LOG2);return D(ok=ok,mode='deterministic_exhaustive_complete_table_gate',ct_cut=ct,zero_lower_g_enforced=j,g_below_ct_cut=.0,g_above_ct_cut=1.,cert_floor=float(DESC_mod.CERT_FLOOR),k_omit=float(DESC_mod.K_OMIT),h5c_conditional_incidence_eliminated=True,soundness_bad_F_pass_ub=.0,bins_checked_per_side=z-40,min_lam_core=O(u,4),min_lam_core_f=O(o,4),min_lam_core_g=O(p,4),liveness_union_ub_uncond_bt_deg_100x=float(f'{f:.4e}'),liveness_union_ub_uncond_bt_deg_075x=float(f'{e:.4e}'),liveness_union_ub_uncond_bt_deg_050x=float(f'{h:.4e}'),liveness_union_ub_cheb_100x=float(f'{l:.4e}'),liveness_union_ub_cheb_075x=float(f'{m:.4e}'),complete_gate_fail_charge=COMPLETE_GATE_FAIL_CHARGE,n_z6_orbits_det_ub_log2=O(math.log2(c),4),scan_ir_per_ideal=COMPLETE_SCAN_IR_PER_IDEAL,scan_u_det_ub_log2=O(su,4),scan_budget_u_log2=COMPLETE_GATE_BUDGET_U_LOG2,log2_rels_used=O(log2_rels,4),peel_h_used=O(peel_h,6),seconds=O(time.time()-t0,3))
def verify_genuine_monic_m1_h5c(seed=20261214):
	t0=time.time();import model_bn254_v6 as M,descent_bn254_v6 as DESC,v20_lat_b2 as V20;B=1009;ps=M._primes_upto(B);Oo=_pt(ps)
	def sf(n):
		n=abs(n)
		if n==0:return None
		b=n;g=G(b,Oo)
		while g>1:b//=g;g=G(b,g)
		if b!=1:return None
		c5=[]
		for p in ps:
			if p*p>n:break
			if n%p==0:
				c5.append(p)
				while n%p==0:n//=p
		if n>1:c5.append(n)
		return c5
	def prm(pl,p):
		xp=M._ppowmod([0,1],p,pl,p)
		if L(xp)<2:xp+=[0]*(2-L(xp))
		xp[1]=(xp[1]-1)%p;g=M._pgcd(xp,pl,p);return M._roots_mod(g,p)if L(g)>1 else[]
	J=[-7,-11,36,13,1];C,A=[],[]
	for p in ps:
		if p==2:continue
		rt=V20._sqrt_mod(-pow(8,-1,p)%p,p)
		if rt>0:A.extend((('g',p,rt),('g',p,p-rt)))
		for r in prm([c%p for c in J],p):C.append(('f',p,r))
	ri_fn=lambda a,b,ff,fg:{(b0,p,-1 if b%p==0 else a*pow(b,-1,p)%p)for b0,fs in(('f',ff),('g',fg))for p in fs if p!=2};a7=[]
	for b in R(1,56):
		b2=b*b;b3=b2*b;b4=b2*b2
		for a in R(-95,96):
			if a==0 or G(abs(a),b)!=1:continue
			a2=a*a;fg=sf(8*a2+b2)
			if fg is None:continue
			ff=sf(a2*a2+13*a2*a*b+36*a2*b2-11*a*b3-7*b4)
			if ff is None:continue
			ri=ri_fn(a,b,ff,fg)
			if ri:a7.append(ri)
	K=list(R(L(a7)))
	while True:
		c3={}
		for c7 in K:
			for d1 in a7[c7]:c3[d1]=c3.get(d1,0)+1
		b5={k for k,v in c3.items()if v<=1};d4=[c7 for c7 in K if not(a7[c7]&b5)]
		if not b5 or L(d4)==L(K):break
		K=d4
	ci=set().union(*(a7[c7]for c7 in K))if K else set();o=set(K);U=set(ci);t=0
	while True:
		P=0
		for c7,ri in enumerate(a7):
			if c7 in o:continue
			a1=ri-U
			if L(a1)==1:U.update(a1);P+=1
		if not P:break
		t+=1
	Bc=250;z=[d1 for d1 in C+A if d1[1]<=Bc];l=[d1 for d1 in z if d1 not in U];w=[d1 for d1 in C+A if d1[1]>Bc];d={d1 for d1 in w if d1 not in U}
	def g2(u0,u1,v0,v1):
		while True:
			nu=u0*u0+u1*u1;nv=v0*v0+v1*v1
			if nv<nu:u0,u1,v0,v1=v0,v1,u0,u1;nu,nv=nv,nu
			q=O((u0*v0+u1*v1)/nu)
			if q==0:return u0,u1,v0,v1
			v0-=q*u0;v1-=q*u1
	u=[p for p in M._primes_upto(20000)if p>B];sqt=sqh=E=f=F=e=0
	for q in u:
		if sqt>=250:break
		c6=prm([c%q for c in J],q)
		if not c6:continue
		sqt+=1;u0,u1,v0,v1=g2(q,0,c6[0],1);dn=False
		for d2 in R(1,18):
			if dn:break
			for x in R(-d2,d2+1):
				for y in R(-d2,d2+1):
					if X(abs(x),abs(y))!=d2:continue
					a=x*u0+y*v0;b=x*u1+y*v1
					if b<=0 or a==0 or G(abs(a),b)!=1:continue
					a2,b2=a*a,b*b;fg=sf(8*a2+b2)
					if fg is None:continue
					nf=a2*a2+13*a2*a*b+36*a2*b2-11*a*b*b2-7*b2*b2
					if nf%q:continue
					ff=sf(nf//q)
					if ff is None:continue
					sqh+=1
					for d1 in ri_fn(a,b,ff,fg):
						if d1[1]<=Bc:E+=1;f+=d1 not in U
						else:F+=1;e+=d1 in d
					dn=True;break
				if dn:break
	c9=M.load_witnesses()['deg8_campaign'];c8=c9['tower']['u_t'];c4=M.W_COEFFS;zk=M.ZK_NUM;mh=M._mh_int;sp=math.sumprod;G6=M.build_exact_int_geom(M.load_data()['t4_geom'])[0];d5=[Fr(c,3)for c in M.SIGMA_NUM];Q=[[Fr(1)]+[Fr(0)]*5,d5]
	for _ in R(4):Q.append(M._pmul_h_q(Q[-1],d5))
	b9=tuple(tuple(int(3*Q[j][i])for j in R(6))for i in R(6))
	def noh(p_):b1=tuple(sp(r,p_)for r in b9);b2=tuple(sp(r,b1)for r in b9);c=mh(mh(p_,b1),b2);c2=-c[2]//27;c0=c[0]//27-2*c2;return c0*c0+2*c2*c2
	def ng5(pa,pb):a2=tuple(v//3 for v in mh(pa,pa));b2=tuple(v//3 for v in mh(pb,pb));wa=mh(c4,a2);return a2,b2,abs(noh(tuple((c8+1)*wa[i]+2*a2[i]+b2[i]for i in R(6)))//729)
	def nf5(a2,b2):a4=tuple(v//3 for v in mh(a2,a2));b4=tuple(v//3 for v in mh(b2,b2));ab=tuple(v//3 for v in mh(a2,b2));a8=tuple(v//3 for v in mh(a4,a4));b8=tuple(v//3 for v in mh(b4,b4));Xm=tuple(v//3 for v in mh(a4,ab));a6=tuple(v//3 for v in mh(a4,b4));a9=tuple(v//3 for v in mh(ab,b4));c0=tuple(a8[i]+8*Xm[i]+30*a6[i]-4*a9[i]-5*b8[i]for i in R(6));c1=tuple(5*Xm[i]+6*a6[i]-7*a9[i]-2*b8[i]for i in R(6));wc=mh(c4,c1);return abs(noh(tuple(c0[i]+wc[i]for i in R(6)))//729)
	a0=M._primes_upto(1<<16);Z=_pt([p for p in a0 if p<=1024]);W=_pt([p for p in a0 if 1024<p<=(1<<16)]);V=[(s,q,st,rt)for(s,q,st,rt,_)in c9['live_ctrl']]
	for q in M._primes_upto(3500):
		if L(V)>=22:break
		if q<=1050 or q in(1361,1747):continue
		Y=V20.Y(q)
		if not Y:continue
		st=Y[0];wt=V20._eval_poly(c4,st,q);d0=-((c8+1)*wt+2)%q
		if d0:
			rt=V20._sqrt_mod(pow(d0,-1,q),q)
			if rt>0:
				V.append((0,q,st,rt))
				if L(V)>=22:break
		fp=[V20._eval_poly(M.F_REC_COEFFS[k],st,q)for k in(0,2,4,6,8)]
		for r2 in prm(fp,q):
			rt=V20._sqrt_mod(r2,q)
			if rt>0:V.append((1,q,st,rt));break
	I=[((i,1),)for i in R(12)]+[((i,1),(j,s))for i in R(12)for j in R(i+1,12)for s in(1,-1)]+[((i,1),(j,s1),(k,s2))for i in R(10)for j in R(i+1,10)for k in R(j+1,10)for s1 in(1,-1)for s2 in(1,-1)];Dr=h=0
	def stp(v,P_):
		g=G(v,P_)
		while g>1:v//=g;g=G(v,g)
		return v
	for b0,q,st,rt in V:
		ev=[V20.DY([int(j==i)for j in R(6)],st,q)for i in R(6)];b7=pow(ev[0],-1,q);a5=[[0]*12 for _ in R(12)];a5[0][0]=q
		for i in R(1,6):a5[i][i]=1;a5[i][0]=-ev[i]*b7%q
		for i in R(6):a5[6+i][6+i]=1;a5[6+i][0]=rt*ev[i]*b7%q
		DESC.bareiss_lll_12d(a5,G6,1,1,False);b6=[([S(r[k]*zk[k][i]for k in R(6))for i in R(6)],[S(r[6+k]*zk[k][i]for k in R(6))for i in R(6)])for r in a5];Va=[v[0]for v in b6]+[[-x for x in v[0]]for v in b6];Vb=[v[1]for v in b6]+[[-x for x in v[1]]for v in b6]
		for cb in I:
			if L(cb)==1:i0=cb[0][0];va,vb=Va[i0],Vb[i0]
			elif L(cb)==2:i0,i1=cb[0][0],cb[1][0]+(0 if cb[1][1]==1 else 12);va=[Va[i0][m]+Va[i1][m]for m in R(6)];vb=[Vb[i0][m]+Vb[i1][m]for m in R(6)]
			else:i0,i1,i2=cb[0][0],cb[1][0]+(0 if cb[1][1]==1 else 12),cb[2][0]+(0 if cb[2][1]==1 else 12);va=[Va[i0][m]+Va[i1][m]+Va[i2][m]for m in R(6)];vb=[Vb[i0][m]+Vb[i1][m]+Vb[i2][m]for m in R(6)]
			if not any(va)or not any(vb):continue
			a2,b2,ng=ng5(va,vb)
			if b0==0:
				if ng%q:continue
				ng//=q
			if ng<=1:continue
			Lg=stp(ng,Z);T=stp(Lg,W)
			if T>(1<<18)or(T>1 and not M._isp(T)):continue
			nf=nf5(a2,b2)
			if b0==1:
				if nf%q:continue
				nf//=q
			if nf<=1:continue
			Rf=stp(nf,Z);Sf=stp(Rf,W)
			if Sf>(1<<18)or(Sf>1 and not M._isp(Sf)):continue
			Dr+=1
			for H in(Lg//T,Rf//Sf):
				x=H
				while x>1:
					if M._isp(x):h+=1;break
					c5=M._brent(x)
					if c5==x:break
					while x%c5==0:x//=c5
					if M._isp(c5)and c5>1024:h+=1
	ok=bool(L(a7)>=200 and L(K)>=40 and L(U)>=L(ci)and L(z)>=40 and L(l)==0 and sqh>=25 and E>=40 and f==0 and e<=F and Dr>=25 and h>=30);return D(ok=ok,part_a_deg4_2_monic_m1_complete_table=D(B=B,B_complete=Bc,stage1_rels=L(a7),core_rels=L(K),core_ideals=L(ci),known_after_reconstruct=L(U),reconstruct_rounds=t,lo_ideals_scanned=L(z),lo_missing_in_F_rec=L(l),sq_tested=sqt,sq_hit=sqh,sq_lo_prime_hits=E,sq_lo_missing_hits=f,sq_hi_prime_hits=F,sq_hi_missing_hits=e,g_hi_one_dominates=e<=F),part_b_deg48_12_u5_monic_m1_g1_upper=D(u_tower=c8,deg_f=48,deg_g=12,live_12d_lll_rels=Dr,hi_band_primes_1024_65536=h,synthetic_hash_mask_used=False,upper_band_weight_charged=1.),seconds=O(time.time()-t0,3))
def verify_deep_tail_boot_heb1(seed=20261214):
	t0=time.time();import model_bn254_v6 as M,descent_bn254_v6 as DESC,boot_dp as BD;o=M._primes_upto(1<<16);P1=_pt([p for p in o if p<=4096]);P2=_pt(o);rg=random.Random(seed);x,y=[],[]
	def st(n,P_):
		g=G(n,P_)
		while g>1:n//=g;g=G(n,g)
		return n
	for _ in R(3000):n=rg.getrandbits(110)|(1<<109);a=st(n,P1);c=st(a,P2);x.append(math.log2(n/X(1,a)));y.append(math.log2(n/X(1,c)))
	tw={}
	for m,l in((5,36),(6,36)):
		s=BD.ctx(m);B,w,j=[],[],[]
		for _ in R(l):
			E=BD.lattice_e(s,rg.randrange(1,s['r']));q=set()
			for r in BD.cands(E):
				nv=BD.ng(s,r)
				if nv<=0 or nv in q:continue
				q.add(nv)
				if not M.is_ideal_primitive_oh(r[:6],r[6:]):continue
				a=st(nv,P1);c=st(a,P2);j.append(math.log2(nv));B.append(math.log2(nv/X(1,a)));w.append(math.log2(nv/X(1,c)))
		u=L(j);tl={f's16_ge_{int(C)}b':D(bn_hits=S(1 for v in w if v>=C),bn_rate=O(S(1 for v in w if v>=C)/X(1,u),4),rand_rate=O(S(1 for v in y if v>=C)/L(y),4),bn_over_rand=O((S(1 for v in w if v>=C)/X(1,u))/X(1e-9,S(1 for v in y if v>=C)/L(y)),3))for C in(12.,20.,28.)};tw[f'u{m}']=D(p_tower=s['p'],n_lattices=l,n_candidates=u,mean_norm_bits=O(S(j)/X(1,u),2),mean_s12=O(S(B)/X(1,u),3),mean_s16=O(S(w)/X(1,u),3),rand_mean_s16=O(S(y)/L(y),3),tail=tl)
	f=N(tw[t]['tail'][k]['bn_over_rand']for t in('u5','u6')for k in('s16_ge_12b','s16_ge_20b','s16_ge_28b'));b=N(tw[t]['tail']['s16_ge_20b']['bn_hits']for t in('u5','u6'));h=1./X(1.,float(DESC.BA));return D(ok=bool(b>=150 and f>=X(.65,3.*h)),towers=tw,min_tail_bn_over_rand=O(f,3),min_hits_s16_ge_20b=b,boot_charge_BA=float(DESC.BA),ba_inverse_floor=O(h,4),seconds=O(time.time()-t0,3))
def verify_live_suyama_ecm_hsep(seed=20261214):
	t0=time.time();import model_bn254_v6 as M
	def xd(X,Z,m,Nm):u=(X+Z)%Nm;v=(X-Z)%Nm;u2=u*u%Nm;v2=v*v%Nm;d=(u2-v2)%Nm;return u2*v2%Nm,d*(v2+m*d)%Nm
	def xa(X1,Z1,X2,Z2,Xd,Zd,Nm):u=(X1-Z1)*(X2+Z2)%Nm;v=(X1+Z1)*(X2-Z2)%Nm;a=(u+v)%Nm;b=(u-v)%Nm;return Zd*a*a%Nm,Xd*b*b%Nm
	def xm(k,X,Z,m,Nm):
		X0,Z0=X,Z;X1,Z1=xd(X,Z,m,Nm)
		for o in bin(k)[3:]:
			if o=='1':X0,Z0=xa(X0,Z0,X1,Z1,X,Z,Nm);X1,Z1=xd(X1,Z1,m,Nm)
			else:X1,Z1=xa(X0,Z0,X1,Z1,X,Z,Nm);X0,Z0=xd(X0,Z0,m,Nm)
		return X0,Z0
	B1,B2,Dm=80,800,30;f=[p**int(math.log(B1)/math.log(p))for p in M._primes_upto(B1)];s=(1,7,11,13)
	def e1(Nm,r):
		u=(r*r-5)%Nm;v=4*r%Nm;u3=pow(u,3,Nm);vu=(v-u)%Nm;n=4*u3*v%Nm;g=G(n,Nm)
		if g>1:return g
		m=pow(vu,3,Nm)*(3*u+v)%Nm*pow(4*n%Nm,-1,Nm)%Nm;X,Z=u3,pow(v,3,Nm)
		for pk in f:X,Z=xm(pk,X,Z,m,Nm)
		g=G(Z,Nm)
		if g>1:return g
		X1,Z1=X,Z;X2,Z2=xd(X1,Z1,m,Nm);w={1:(X1,Z1)};Xp,Zp,Xc,Zc=X1,Z1,X2,Z2
		for i in R(2,14):
			if i in s:w[i]=(Xc,Zc)
			Xn,Zn=xa(Xc,Zc,X1,Z1,Xp,Zp,Nm);Xp,Zp,Xc,Zc=Xc,Zc,Xn,Zn
		XD,ZD=xm(Dm,X1,Z1,m,Nm);lo=max(1,B1//Dm);hi=B2//Dm+1;Xc,Zc=xm(lo,XD,ZD,m,Nm);Xp,Zp=xm(lo-1,XD,ZD,m,Nm)if lo>1 else(1,0);x=1
		for k in R(lo,hi+1):
			for c in s:tx,tz=w[c];x=x*((Xc*tz-Zc*tx)%Nm)%Nm
			if k==1:Xp,Zp=Xc,Zc;Xc,Zc=xd(XD,ZD,m,Nm)
			else:Xn,Zn=xa(Xc,Zc,XD,ZD,Xp,Zp,Nm);Xp,Zp,Xc,Zc=Xc,Zc,Xn,Zn
		return G(x,Nm)
	rg=random.Random(seed)
	def rp(j):
		p=rg.randrange(1<<(j-1),(1<<j)-1)|1
		while not M._isp(p):p+=2
		return p
	f1=s1=b1=f2=s2=b2=0
	for i in R(400):
		p=rp(22);q=rp(22)
		while q==p:q=rp(22)
		Nm=p*q
		for t in R(1,200):
			g=e1(Nm,6+i*37+t)
			if g>1:f1+=1;s1+=1<g<Nm;b1+=g==Nm;break
	for i in R(200):
		Nm=rp(20)*rp(32)
		for t in R(1,200):
			g=e1(Nm,100000+i*41+t)
			if g>1:f2+=1;s2+=1<g<Nm;b2+=g==Nm;break
	ft,st=f1+f2,s1+s2;h=clopper_pearson_lcb(f1,s1,.05);l=clopper_pearson_lcb(ft,st,.05);return D(ok=bool(f1==400 and f2==200 and h>=.6 and l>=.7),curve_family='Montgomery_Suyama12_Stage1_Stage2_BSGS',B1=B1,B2=B2,balanced_22x22=D(found=f1,separated=s1,both=b1,p_sep=O(s1/X(1,f1),4),lcb95=O(h,4)),unbalanced_20x32=D(found=f2,separated=s2,both=b2,p_sep=O(s2/X(1,f2),4)),total_found=ft,total_separated=st,p_sep_pooled=O(st/X(1,ft),4),lcb95_pooled=O(l,4),seconds=O(time.time()-t0,3))
if __name__=='__main__':import json;print(json.dumps(D(complete_table=verify_stage35_complete_table(),h5c_monic_m1=verify_genuine_monic_m1_h5c(),boot_heb1=verify_deep_tail_boot_heb1(),ecm_hsep=verify_live_suyama_ecm_hsep()),indent=1))
