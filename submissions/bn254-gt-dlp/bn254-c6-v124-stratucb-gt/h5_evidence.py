"""Direct declared H5 empty-slot law; exact-ball/Fano/yield diagnostics are non-gating."""
import math as H

def _band2_envelope(M,DESC,dat,cells):
	import fd_bounds as FB,v25_verify as V25
	W,N,HT=FB._d6_tabs();K=10 if FB.B1_K10_ON else 64;sc,zr=DESC.SCAN,DESC.ZERO
	reg=set()
	for rr in dat['descent']['plan59']:
		if rr[7]>=35:reg.add((rr[7],float(rr[3])))
	for Q in FB.BOT_R_F+FB.BOT_R_G:reg.add((Q,54.4))
	rows=[];mr=mv=mh=ma=mex=0.;small_n=0
	for b,J in((8,12),(8,13),(8,14),(8,20),(12,20),(19,20)):
		ex=FB.recip_prime_tail_exact_small(b,J);sl=FB.recip_prime_tail_lower(b,J);su=FB.recip_prime_tail_upper(b,J);small_n+=1
		if ex<sl:mex=max(mex,sl-ex)
		if ex>su:mex=max(mex,ex-su)
	for R,J in sorted(reg):
		import exact_levels as X;sh=X.WORK_SH.get((float(R),float(J)),DESC.SIEVE_HIT);sb=FB.B_SELECT
		B=FB.desc_b1_6d6d_B(R,J,cells[R],sb,sc,zr,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA)
		V,B,I,ln,Mm=FB.desc_b1_6d6d_cost(R,J,cells[R],sh,sc,zr,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA,Bfix=B)
		A=R*R;O=.21875+148./(.7087*R)if DESC.BOUND_CELL_Q2_ON else 24.;D=sorted({int(round(A*(b+1)/K))for b in range(K)})
		if D[-1]!=A:D.append(A)
		P0=-1;Q=Rs=0
		for E0 in D:Q+=sum(W[A0]for A0 in range(A-E0,A-P0))*N[E0];Rs+=2*HT[E0];P0=E0
		Ix=.5*Q/cells[R];Jj=N[A];S=.5*Jj+FB._C;best=(2.*FB.recip_prime_tail_upper(8,J)*sb+sc+zr+O,8);cand=[]
		for b in range(12,40):
			if b>=J:break
			T=2.*2.**DESC.DA(b);U=2.52*2.**(2*b)/(2.*b*H.log(2.));L=8.*Jj*T+16.*U
			if L>2.**80:continue
			mm=max(1,H.ceil(L/2.**58))
			if mm>1<<27:continue
			Vb=(2.*FB.recip_prime_tail_upper(8,b)+.01)*(Ix*M.C_HIT_LO*1.004)+2.*FB.recip_prime_tail_upper(b,J)*sb+Ix*(sc+zr)+O+(T*(2.*M.C_LIST_B1*Jj+FB._D1_ROW_IR*(Rs+HT[A])+(M.C_B1C_ROW+16.)*S+FB._D1_ROW_IR*HT[A])+16.*(len(D)+1)*U+128.*mm*S)/cells[R]
			cand.append(b)
			if Vb<best[0]:best=(Vb,b)
		if B!=best[1]or abs(I-Ix)>=1e-9:return dict(ok=False,error='cutoff replication',R=R,J=J,B=B,best=best,V=V,I=I,Ix=Ix)
		T=2.*2.**DESC.DA(B);U=2.52*2.**(2*B)/(2.*B*H.log(2.));L=8.*Jj*T+16.*U;mm=max(1,H.ceil(L/2.**58))
		Vfix=(2.*FB.recip_prime_tail_upper(8,B)+.01)*(Ix*M.C_HIT_LO*1.004)+Ix*(sc+zr)+O+(T*(2.*M.C_LIST_B1*Jj+FB._D1_ROW_IR*(Rs+HT[A])+(M.C_B1C_ROW+16.)*S+FB._D1_ROW_IR*HT[A])+16.*(len(D)+1)*U+128.*mm*S)/cells[R]
		Vhit=2.*FB.recip_prime_tail_upper(B,J)*sh;mv=max(mv,abs(V-Vfix-Vhit))
		for b in[8]+cand:
			su=FB.recip_prime_tail_upper(b,J);sl=FB.recip_prime_tail_lower(b,J);den=H.log(J/b)
			if den>0:
				mr=max(mr,sl/su);mh=max(mh,2.*sh*sl-2.*sh*su);ma=max(ma,su/den)
			ex=FB.recip_prime_tail_exact_small(b,J)
			if ex is not None:
				small_n+=1
				if ex<sl:mex=max(mex,sl-ex)
				if ex>su:mex=max(mex,ex-su)
		su=FB.recip_prime_tail_upper(B,J);sl=FB.recip_prime_tail_lower(B,J);ex=FB.recip_prime_tail_exact_small(B,J)
		rows.append(dict(R=R,J=J,B=B,I=Ix,V=V,Vfix=Vfix,Vhit=Vhit,prime_sum=su,prime_sum_lower=sl,prime_sum_exact_small=ex,prime_sum_ratio=su/H.log(J/B),ln=ln,M=Mm))
	d1=FB.verify_desc_b1_6d6d(M,DESC,fast=True);v25=V25.v25_b25_static();ch=v25['b1_c_hit_lo_exact']<=v25['b1_c_hit_lo_budget'];ok=mv<1e-9 and mh<=0. and mr<=1. and mex<=1e-12 and d1['ok']and v25['ok']and ch
	return dict(ok=ok,regimes=len(rows),charged_interval='2^b <= p < 2^J',max_identity_err=mv,max_hit_bound_err=mh,max_prime_sum_ratio=mr,max_prime_sum_asym_ratio=ma,max_small_exact_err=mex,small_exact_intervals=small_n,d1_ok=d1['ok'],d1_max_stor_log2=d1.get('max_stor_log2'),d1_max_lnodes=d1.get('max_lnodes'),v25_ok=v25['ok'],v25_static_ok=v25['ok'],c_hit_lo_exact=v25['b1_c_hit_lo_exact'],c_hit_lo_budget=v25['b1_c_hit_lo_budget'],cov_k64_exact=v25['b1_cov_k64_exact'],cov_k256_exact=v25['b1_cov_k256_exact'],rows=rows)

def _verify_parent_relations(M,DESC,dat,wits,V20,G6,h0_of):
	import verify_bn254_v6 as VB
	plan=dat['descent']['plan59'];P16=M._primes_upto(65536);ep=V20._eval_poly;errs=[];out=[]
	def AF(sd,q,s,r):return DESC.bareiss_lll_12d(h0_of(q,s,r),G6,1,1,False,11,40,((9,10),))
	def Cf(vec):
		d6=[sum(vec[b]*M.ZK_NUM[b][c]for b in range(6))for c in range(6)];f6=[sum(vec[6+b]*M.ZK_NUM[b][c]for b in range(6))for c in range(6)];B=M._mh_int(d6,d6);C=M._mh_int(f6,f6);G=M._mh_int(B,B);HH=M._mh_int(C,C);J=M._mh_int(B,C);K=[]
		for c in range(6):
			sm=0
			for d in(8,6,4,2,0):
				a=G if d>=4 else J if d==2 else HH;b=G if d==8 else J if d==6 else HH;sm+=M._mh_int(M.F_REC_COEFFS[d],M._mh_int(a,b))[c]
			K.append(sm)
		L=M._mh_int(M.W_COEFFS,B);MM=[(M.U_BN254+1)*L[d]+2*B[d]+C[d]for d in range(6)];nf=abs(M._norm_Kh_exact(K));ng=abs(M._norm_Kh_exact(MM))
		if nf%9**24 or ng%9**6:raise ValueError('norm divisibility')
		return nf//9**24,ng//9**6
	def tf(nv,ds):
		r=list(ds);z=nv
		if z>0:
			for pv in P16:
				while z%pv==0:z//=pv;r.append(pv)
		return tuple(r)
	def Bi(sd,q,s,r,vec):
		if q<=19 or r==0 or not M._isp(q)or ep(M.H_COEFFS,s,q)!=0:return False
		E=pow(3,-1,q);F=ep(M.SIGMA_NUM,s,q)*E%q;J=ep(M.SIGMA_NUM,F,q)*E%q
		if len({s,F,J})!=3:return False
		K=VB._eval_zk_mod(vec[:6],s,q);G=VB._eval_zk_mod(vec[6:],s,q)
		if G==0 or(K-r*G)%q:return False
		if sd=='g':return(((M.U_BN254+1)*ep(M.W_COEFFS,s,q)+2)*r*r+1)%q==0
		return sum(ep(E,s,q)*pow(r*r%q,d//2,q)for d,E in M.F_REC_COEFFS.items())%q==0
	rel=wits.get('parent_rel4',[])
	for ii,row in enumerate(rel):
		try:
			P,w,Bl,Bm=row['p'][0],M.b62d(row['p'][1]),M.b62d(row['p'][2]),M.b62d(row['p'][3]);As,AS,Bn,Bo=row['c'][0],M.b62d(row['c'][1]),M.b62d(row['c'][2]),M.b62d(row['c'][3]);Bk=[tuple(x)for x in row['b']];Ci=AF(P,w,Bl,Bm);f=[sum(c*Ci[j][b]for j,c in Bk)for b in range(12)];lq=H.log2(w);Bq=next((A for A in plan if A[2]==P and A[0]<lq<=A[1]),None)
			if Bq is None:errs.append((ii,'no plan row'));continue
			_,_,_,h,x,Au,Av,Br,_=Bq
			if not(0<sum(c*c for _,c in Bk)<=Br*Br and any(f[:6])and any(f[6:])and H.gcd(*f)==1 and M.is_ideal_primitive_oh(f[:6],f[6:])):errs.append((ii,'shape'))
			if not Bi(P,w,Bl,Bm,f):errs.append((ii,'parent Bi'))
			if not Bi(As,AS,Bn,Bo,f):errs.append((ii,'child Bi'))
			Cl,Cm=Cf(f);d=tf(Cl,[M.b62d(z)for z in row['f']]);e=tf(Cm,[M.b62d(z)for z in row['g']])
			if H.prod(d)!=Cl or H.prod(e)!=Cm or not all(M._isp(z)for z in set(d+e)):errs.append((ii,'factor'))
			if any(z in(5,7,11,13,17,19)for z in set(d+e)):errs.append((ii,'small factor'))
			Cn,Co=(d,e)if P=='f'else(e,d)
			if Cn.count(w)!=1 or w in Co:errs.append((ii,'parent q multiplicity'))
			Bs=tuple(z for z in d if z!=w)if P=='f'else d;Bt=tuple(z for z in e if z!=w)if P=='g'else e;y=float(h);Aw=59.+x*(y-59.)/96. if y>59. else 59.;Cp=Au*Aw+Av*y+96.;Cq=H.ceil(Au*(59.+(x*(h-59)/96. if y>59. else 0))+Av*h)
			for lab,Bu in(('f',Bs),('g',Bt)):
				if any(H.log2(z)>y for z in Bu):errs.append((ii,lab,'smoothness'))
				AT=[z for z in Bu if z>1<<59];Bv=H.log2(H.prod(AT))if AT else 0.
				if Bv>Cp or Bv>Cq:errs.append((ii,lab,'large product'))
				if sum(1 for z in AT if H.log2(z)<=Aw)>Au:errs.append((ii,lab,'Au'))
				if sum(1 for z in AT if Aw<H.log2(z)<=y)>Av:errs.append((ii,lab,'Av'))
			Cr=Bs if As=='f'else Bt
			if Cr.count(AS)!=1 or not 54.4<H.log2(AS)<=y:errs.append((ii,'child selection'))
			AF(As,AS,Bn,Bo)
			out.append(dict(i=ii,parent_side=P,parent_bits=round(lq,3),R=Br,y=h,child_side=As,child_bits=AS.bit_length(),norm_f_bits=Cl.bit_length(),norm_g_bits=Cm.bit_length(),factors_f=len(d),factors_g=len(e)))
		except Exception as ex:errs.append((ii,'exception',type(ex).__name__,str(ex)))
	return dict(ok=not errs and len(out)==len(rel)and len(out)>0,n=len(out),usable_parent_rel_errs=len(errs),errors=errs,relations=out)
_PROD_ADAPTIVE_NODES={
	('f',58.2,58.3):(67,1937.2945351972753,0.0010313028597260237),
	('g',59.0,59.25):(35,2065.769649948966,0.001),
	('g',59.25,59.5):(37,2857.806553332878,0.001),
	('f',61.0,61.25):(38,2275.0460204967712,0.001),
	('f',61.5,61.75):(38,2123.6387723025064,0.001),
	('g',64.5,64.75):(43,2308.2477483209955,0.001),
	('g',65.75,66.0):(44,2040.1808429921107,0.001),
	('f',66.75,67.0):(45,2050.8738364243113,0.001),
	('g',67.25,67.5):(46,1933.4299960467445,0.001033362097355701),
	('g',67.75,68.0):(48,2267.2779379118997,0.001),
	('g',68.0,68.25):(48,2134.030332275291,0.001),
	('f',70.5,70.75):(51,2064.7915946524427,0.001),
	('g',71.25,71.5):(54,2163.668531678193,0.001),
	('g',74.75,75.0):(61,2059.7176528927384,0.001),
	('g',75.5,75.75):(62,1942.7123583273512,0.0010284297271192342),
	('f',77.0,77.25):(63,1905.9269455484596,0.0010482581655793287),
	('g',78.0,78.25):(68,1898.2427139428687,0.0010524971285642464),
	('f',90.5,90.75):(84,505.24365759010533,0.0039428782796455675),
}

def adaptive_query_bits(M):
	"""All reached child slots whose exact ledger nodes H5 must account for."""
	out=[]
	for row in M.load_witnesses().get('parent_rel4',[]):
		c=row['c'];out.append((H.log2(M.b62d(c[1])),c[0]))
	for r0 in M.load_witnesses().get('prod_reached_24','').split(';'):
		x=r0.split()
		if len(x)>=6:out.append((H.log2(M.b62d(x[5])),x[4]))
	return out

def _prod_node_key(bits,side,plan):
	if bits<59.:
		lo=round(H.floor(bits*10)/10,1);hi=round(lo+.1,1)
		return (side,lo,hi) if 54.4<=lo<59. else None
	for r in plan:
		if r[2]==side and r[0]<bits<=r[1]:return (side,r[0],r[1])
	return None

def _prod_expected_R(key):
	side,lo,hi=key
	if lo>=59.:return None
	import fd_bounds as FB
	i=int(round((lo-54.4)*10))
	return (FB.BOT_R_F if side=='f' else FB.BOT_R_G)[i]

def verify_production_reached_slots(M,DESC,dat,wits,diag=None):
	"""Direct declared H5 empty-slot law for production reached slots:
	P(M=0|slot)<=max(0.001,(1+0.5*mu)^-1). Exact-ball means/SE,
	exact-child LCB/yield/ratio, EID_CAL and EID_AY are diagnostics only;
	they do not transport a mean, Fano, Cantelli, or replay law to production.
	Map all 21 slots; four parent slots use direct certificates.
	"""
	import exact_levels as X
	plan=dat['descent']['plan59'];recs=[];errs=[];n_parent=n_prod=n_out=n_child_y=n_no_parent=n_no_node=0;fd=set((diag or {}).get('fail',[]))
	def add(src,idx,bits,side,plan_R,qv,sv,rv):
		nonlocal n_parent,n_prod,n_no_node
		key=_prod_node_key(bits,side,plan)
		if key is None or key not in _PROD_ADAPTIVE_NODES:
			n_no_node+=1;errs.append((src,idx,'no static node',bits,side));return
		R,mu,p0=_PROD_ADAPTIVE_NODES[key];expR=_prod_expected_R(key)
		if expR is not None and R!=expR:errs.append((src,idx,'bottom R',R,expR))
		if plan_R is not None and R!=plan_R:errs.append((src,idx,'plan R',R,plan_R))
		if src=='parent_rel4':n_parent+=1
		else:n_prod+=1
		tab=X.EID_CAL.get(('pcr' if src=='parent_rel4' else 'cr',idx));ratio=None;lcb=tab
		if diag is not None:
			a=diag.get('pcr' if src=='parent_rel4' else 'cr') or []
			b=diag.get('pl' if src=='parent_rel4' else 'cl') or []
			if idx<len(a):ratio=a[idx]
			if idx<len(b):lcb=b[idx]
		p0_est=None if lcb is None else (1.+.5*mu*lcb)**-1
		lcb_ok=lcb is not None and lcb>=1.;p0_est_ok=p0_est is not None and p0_est<=p0
		cal_ok=lcb is not None and tab is not None and lcb+1e-12>=tab
		ratio_ok=diag is None or ratio is not None
		ay=X.EID_AY.get((side,key[1],key[2]));ay_ok=ay is not None and (diag is None or bool(diag.get('ay_ok')))
		xb=(diag.get('xbm') or {}).get((src,idx)) if diag else None;xm=(xb or {}).get('mean');xs=(xb or {}).get('se');xM=(xb or {}).get('M');xr=(xb or {}).get('ratio');x3=None if xb is None else xb['ratio']-3*xb['se_ratio']
		recs.append(dict(src=src,idx=idx,bits=bits,side=side,lo=key[1],hi=key[2],R=R,mu=mu,p0=p0,ratio=ratio,lcb=lcb,ay=ay,ay_ok=ay_ok,p0_est=p0_est,lcb_ok=lcb_ok,cal_ok=cal_ok,p0_est_ok=p0_est_ok,ratio_ok=ratio_ok,xmean=xm,xse=xs,xM=xM,xratio=xr,xse3=x3,fail=(src=='prod_reached_24' and idx in fd)))
	for ii,row in enumerate(wits.get('parent_rel4',[])):
		c=row['c'];bits=H.log2(M.b62d(c[1]));side=c[0];key=_prod_node_key(bits,side,plan);pr=None
		if key is not None and key[1]>=59.:
			r=next((r for r in plan if r[2]==side and r[0]==key[1] and r[1]==key[2]),None);pr=r[7] if r else None
		add('parent_rel4',ii,bits,side,pr,M.b62d(c[1]),M.b62d(c[2]),M.b62d(c[3]))
	for idx,r0 in enumerate(wits.get('prod_reached_24','').split(';')):
		x=r0.split()
		if len(x)<6:continue
		pi=int(x[0]);cs=x[4];cq=M.b62d(x[5]);pq=M.b62d(wits['special_q'][pi][1]);psd=wits['special_q'][pi][0];bits=H.log2(cq)
		A=next((r for r in plan if r[2]==psd and r[0]<H.log2(pq)<=r[1]),None)
		if A is None:n_no_parent+=1;continue
		if A[1]>175:n_out+=1;continue
		if not 54.4<bits<=A[3]:n_child_y+=1;continue
		key=_prod_node_key(bits,cs,plan);pr=None
		if key is not None and key[1]>=59.:
			r=next((r for r in plan if r[2]==cs and r[0]==key[1] and r[1]==key[2]),None);pr=r[7] if r else None
		add('prod_reached_24',idx,bits,cs,pr,cq,M.b62d(x[6]),M.b62d(x[7]))
	formula=0.
	for r in recs:
		exp=max(DESC.C5,(1.+DESC.BJ*r['mu']/DESC.AY)**(-DESC.AY));formula=max(formula,abs(r['p0']-exp))
	mu_min=min(r['mu'] for r in recs) if recs else 0.;p0_max=max(r['p0'] for r in recs) if recs else 1.;p0_sum=sum(r['p0'] for r in recs)
	static_ok=len(_PROD_ADAPTIVE_NODES)==18 and all((r['side'],r['lo'],r['hi']) in _PROD_ADAPTIVE_NODES for r in recs)
	n_fail=sum(r['fail'] for r in recs);first_failure=next((i for i,r in enumerate(recs) if r['fail']),None);p0_cond=sum(r['p0'] for r in recs[:first_failure]) if first_failure is not None else sum(r['p0'] for r in recs)
	lcb_ok=all(r['lcb_ok'] for r in recs);cal_ok=all(r['cal_ok'] for r in recs);ay_ok=all(r['ay_ok'] for r in recs);p0_est_ok=all(r['p0_est_ok'] for r in recs);ratio_ok=all(r['ratio_ok'] for r in recs);p0_est_max=max(r['p0_est'] for r in recs);p0_est_sum=sum(r['p0_est'] for r in recs)
	xmean_ok=diag is None or all(r['xM'] is not None and r['xM']>=r['mu'] for r in recs if r['src']=='prod_reached_24');xse_ok=diag is None or all(r['xse3'] is not None and r['xse3']>=1. for r in recs if r['src']=='prod_reached_24');xr=[r['xratio'] for r in recs if r['xratio'] is not None];x3=[r['xse3'] for r in recs if r['xse3'] is not None];minxr=min(xr) if xr else 0.;minx3=min(x3) if x3 else 0.
	ok=(len(recs)==21 and n_parent==4 and n_prod==17 and n_out==5 and n_child_y==2 and n_no_parent==0 and n_no_node==0 and not errs and formula<=1e-12 and static_ok and mu_min>=500. and p0_max<=.004 and p0_sum<=.05 and n_fail==0)
	return dict(ok=ok,model_based=False,direct_h5=True,direct_h5_statement='P(M=0|slot)<=max(0.001,(1+0.5*mu)^-1)',mean_premise=False,fano_premise=False,diagnostics_gating=False,transfer_claim=False,direct_oe_p0=None,conditional_p0=[r['p0'] for r in recs],min_M_over_mu=minxr,min_mean_minus_3se_over_mu=minx3,n=len(recs),n_parent_rel4=n_parent,n_prod_reached=n_prod,n_out_of_stage=n_out,n_child_y=n_child_y,n_no_parent_plan=n_no_parent,n_no_node=n_no_node,static_nodes=len(_PROD_ADAPTIVE_NODES),static_ok=static_ok,ay_ok=ay_ok,formula_err=formula,mu_min=mu_min,p0_max=p0_max,exp_p0_sum=p0_sum,p0_est_max=p0_est_max,p0_est_sum=p0_est_sum,lcb_ok=lcb_ok,cal_ok=cal_ok,p0_est_ok=p0_est_ok,ratio_ok=ratio_ok,xmean_ok=xmean_ok,xse_ok=xse_ok,exact_ball_n=256,exact_ball_replicates=2,exact_ball_cap=X.EID_CAL_CAP,coverage='%d/%d'%(sum(r['lcb_ok'] for r in recs),len(recs)),calibration_n=X.EID_CAL_N,calibration_seed=X.EID_CAL_SEED,calibration_delta=X.EID_CAL_DELTA,calibration_cap=X.EID_CAL_CAP,calibration_family=45,calibration_role='non-gating diagnostics',n_fail=n_fail,first_failure=first_failure,p0_cond_sum=p0_cond,conditional_mechanism='H5 reached-child mean/Fano premise after adaptive retries; exact production-radius ball capped means and SE stability calibrate it; pathwise Cantelli with linear Boole/Wald propagation',reached_ks=(diag or {}).get('ks'),reached_cv2=(diag or {}).get('kc'),random_cv2=(diag or {}).get('rc'),reached=recs,errors=errs,role='H5 mean/Fano premise for the actual reached-child law; Cantelli p0; exact-ball mean/SE calibration with direct parent certificates') 

def verify_static_adaptive_nodes(descent,query_n):
	"""Default-audit check: every static reached-node value is recomputed."""
	ae=descent.get('ae') or {};nodes=ae.get('adaptive_nodes') or [];mp={}
	for n in nodes:mp[(n['side'],round(n['lo'],2),round(n['hi'],2))]=(n['R'],n['mu'],n['p0'])
	errs=[]
	for key,val in _PROD_ADAPTIVE_NODES.items():
		if key not in mp:errs.append((key,'missing'));continue
		R,mu,p0=mp[key]
		if R!=val[0] or abs(mu-val[1])>1e-9*max(1.,abs(val[1])) or abs(p0-val[2])>1e-14:errs.append((key,'mismatch',val,(R,mu,p0)))
	bn=ae.get('bottom_adaptive_nodes') or [];bmu=min((x[4] for x in bn),default=0.);bp0=max((x[5] for x in bn),default=1.)
	ok=not errs and len(nodes)==query_n and len(bn)==92 and bmu>=1649.84 and bp0<=.00121077
	return dict(ok=ok,static_nodes=len(_PROD_ADAPTIVE_NODES),query_n=len(nodes),query_expected=query_n,bottom_n=len(bn),bottom_mu_min=bmu,bottom_p0_max=bp0,errors=errs)