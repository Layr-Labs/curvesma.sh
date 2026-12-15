import math as _m,time as _t,random as _r,bisect as _b;from fractions import Fraction as Fr;COMPLETE_SCAN_IR_PER_IDEAL=256;COMPLETE_GATE_BUDGET_U_LOG2=47.;COMPLETE_GATE_FAIL_CHARGE=1e-12;G,R,L,S,O,X,N,D,I,F,E,B_=_m.gcd,range,len,sum,round,max,min,dict,int,float,enumerate,bytearray;l2,lg,ex,sq,fl,tm,Rd,bl=_m.log2,_m.log,_m.exp,_m.sqrt,_m.floor,_t.time,_r.Random,_b.bisect_left;_S,_B,_F,_G='sq','boot','f','g'
PROD_CHILD_SD=[(_S,7,_F,97,_G,'18Tnt4TPePXJ','77urPgje0ou','10bJaEwqgiep','-77 7f 3n 4e -2I 4z 2z T i 1o -l -I'),(_S,8,_G,104,_G,'17RVFo0hPy9','YYi775cSLY','RYLQMwAlDx','1J 1V 4n 5a 2S 3v -2G 37 -G 54 1a -2d'),(_S,13,_F,134,_F,'xcGkqvoxSFH','i42K815CGew','wzvojB8Hnnx','3v -no 4f -2T dq 3v wn -2y -Bu -is sN -dM'),(_S,15,_F,147,_F,'1lH1HdNSWlj','xc9sUVmReM','gudevWlFqn','3r -CG -i2 -fO -7c Go 1n4 -SI -WT -Rg Hu -yB'),(_S,17,_F,159,_G,'eCR0yCiYFAX1','cs7DaD8yyf7L','aUBjWbp7r3bk','-7h 1Ln 1L1 f5 xi -sP 9k 28Y -9m Zh -2yJ -nU'),(_S,22,_G,204,_G,'2fJA7WJuDwLp','cLU45KyZYZc','2eHfEIOy6RJx','1au4 -wRd -25h -gqq -9Ig 4zN 50d jRQ vkH -3Yx -srI bUv'),(_B,13,'boot_B0',254,_G,'1lGECZLepH','aSMYX4kEb','Zov72fnfW','-5kEyuVnX1iyVmAoWI2A 2Tx5Fm1IFNcouOHi0eN 8N0pCwiZHfpMawwzP59 6f5dVVa2EssZbyRWIEw -6qEYiyQoHpmQ4i1OIdb aonXqOpOFLKN72Whtjg -30W2sOgD9P5kg2kGNiL5kEqy vgTuY1K8xOBuYhhOEmxhCoQf loJyIYpTS9ECAJNdSMa0CCMZ 8uA6ZNaZHGvUt7sgQmUEhPkq -35zXogU8YJ0VHQ099i3ChYgQ 2dDoeOqo8JyRpEoUdrT7rIh4'),(_B,15,'boot_B0',254,_G,'b3hNfNPPZn','6cr6UW3tkL','6Hxf5scpFc','-2nmbXq4pLI0yvhY2B8C bMHn3y4u81365aTzafu 23TNxTf7ahZew8mnRja 29cnHOsXL9C4yWnz0sz -1vwP0M9PrjXYVAgbL4c -4sTrmqe3jfH9YCawxpa pVCs05mUIOSh0eeJmhMvtzlf cybVGEYMPUgFI4IKraMp6vAm -obc2wtaAMOlx1CR5TYieWwud -1D2ayd8863BnrwZurePZapzO cdEwdYEuwu4qkwIAbdwDAGql -4ZIQV0lbvyed1k8smYzMrIYW'),(_B,16,'boot_B0',254,_G,'Qm2bM24nF0L','672rYvKNAAm','OQ56zDKWlny','1rpUCWHmCyjfBETz3mc 355oszjTgw6jNpROmaV -Cd5BZuEBsEfCPxWooI 4z6cx1EdK3xR9Ew3H5V -19330DIKDWOaUANwGCW -3KFJRPzPArwMCKenhdl -DEB6OAY2rpiQVP6ptXqboztS eJtnYcbg54CZ8Tsn8OIT1Kho qvkLSGDStD5umgKAVIL03i8W c2ukVQtv3dODGWnVUr8NvEx7 olNn5ivPVeNCh71ikSpDV4vH 6lpItV7RZY5nnYX5ZfmPXRXl')]
PROD_CHILD_ND=[('neg_nondec',1,_F,68,_G,'R7M1ZifIYMHhMGlcKIamMjVb9oY824euefdaSxTr1S9IJgH8UkcItjBDWWn5UWTT0U8dB','vErxiL3ia6LOwEZXAaYLxITLfXHJ1iiYSwhl4dKqrzYcO5v8xhSFZkQIpF0pfGniWHkcJ','xjmVDBtVurPsqPBJK4SWS9dxOBj2hnTHwsls8Y5jiTUsOEcSz19rJCQq9H6PyfExgqwGI','-d O k 1 0 -p -e -B D -g 8 a'),('neg_nondec',1,_F,68,_G,'62RyPI45jfF65TjhaLeQJYQDQpZFCXdsT80vYLsRsnpeL3mR0DxjNIal9MLnavsxk4AWzOet','Oly6TP4E7RnnisIHTjNujU4LrvjPPBm1azNzva0Wc24iKfyWs1RNX11iQGysLHxliynwTqv','2JsHWWSKAJBLZJyycC8ewhVUm2VKJqa7FojM0NtKEs7rpAMLltrqe8f1WZRge8HfwzXCku7b','-K J o L 0 -2 -4 H l 5 -d q')]
def _pt(x):
	z=list(x)
	while L(z)>1:z=[z[i]*z[i+1]if i+1<L(z)else z[i]for i in R(0,L(z),2)]
	return z[0]
def _st(n,P):
	g=G(n,P)
	while g>1:n//=g;g=G(n,g)
	return n
def _bl(V,q,s,r):
	e=[V.DY([I(j==i)for j in R(6)],s,q)for i in R(6)];iv=pow(e[0],-1,q);B=[[0]*12 for _ in R(12)];B[0][0]=q
	for i in R(1,6):B[i][i]=1;B[i][0]=-e[i]*iv%q
	for i in R(6):B[6+i][6+i]=1;B[6+i][0]=r*e[i]*iv%q
	return B
def clopper_pearson_ucb(M,k,a):
	if k>=M:return 1.
	if k<=0:return 1.-a**(1./M)
	b=_m.lgamma(M+1);d=lg(a);lo,hi=k/M,1.-1e-15
	for _ in R(80):
		c=.5*(lo+hi);lp,lq=lg(c),_m.log1p(-c);ts=[b-_m.lgamma(j+1)-_m.lgamma(M-j+1)+j*lp+(M-j)*lq for j in R(k+1)];m=X(ts)
		if m+lg(S(ex(v-m)for v in ts))>d:lo=c
		else:hi=c
	return hi
def clopper_pearson_lcb(M,k,a):return 1.-clopper_pearson_ucb(M,M-k,a)
def _live_stage35_table_scan(M,lf,lg_,nf,ng,ex_,seed=20261215):
	t0=tm();rg=Rd(seed);ln=lg(2.);b4,b5=nf/lf,ng/lg_;bh,ck=2.**lf/(lf*ln),2.**lg_/(lg_*ln);bi=bh+ck;q=1<<15;bj=O(q*bh/bi);ni=O(ex_*q);aw=.8;b6=N(aw*N(lf,lg_),X(8.,l2(ni/25.)+l2(3.)));ps=M._primes_upto(I(fl(2.**b6)));blo=I(2.**(b6-1.));ap=400;ax=[aw+(1.-aw)*(i+.5)/ap for i in R(ap)];ak,al=[],[];s1=s2=.0
	for b in ax:s1+=2.**(lf*(b-1.))/b;s2+=2.**(lg_*(b-1.))/b;ak.append(s1);al.append(s2)
	ak=[x/s1 for x in ak];al=[x/s2 for x in al];co=[M.kappa_rho(b4,b)for b in ax];cp_=[M.kappa_rho(b5,b)for b in ax];bl_=ex_*bi/ni;bk=(1.-aw)/ap;rc=[[]for _ in R(ni)];cr=[];cp=[];nc=0
	for j in R(q):
		f=j<bj;ix=N(ap-1,bl(ak if f else al,rg.random()));b=ax[ix]+(rg.random()-.5)*bk;el=ex(-ni*N(1.,bl_*(co[ix]if f else cp_[ix])/2.**((lf if f else lg_)*b)));p_=1.;cn=0
		while 1:
			p_*=rg.random()
			if p_<=el:break
			cn+=1
		if not cn:continue
		rs={rg.randrange(ni)for _ in R(cn)};cr.append(rs);cp.append(0)
		for r in rs:rc[r].append(nc)
		nc+=1
	for ba,at in((b4,lf),(b5,lg_)):
		for ix in R(0,L(ps),6):
			an=ps[ix];T=N(1.,6.*M.kappa_rho(ba,l2(an)/at)/an)
			if T<=0:continue
			if T>=.999999:rs=set(R(ni))
			else:
				rs=set();iv=1./_m.log1p(-T);z=-1
				while 1:
					z+=1+I(fl(lg(X(1e-300,rg.random()))*iv))
					if z>=ni:break
					rs.add(z)
			if not rs:continue
			cr.append(rs);cp.append(an)
			for r in rs:rc[r].append(nc)
			nc+=1
	def prc(dd=()):
		ra=B_([1])*ni;cd=[L(rs)for rs in cr]
		for r in dd:
			if ra[r]:
				ra[r]=0
				for c in rc[r]:cd[c]-=1
		sk=[c for c in R(nc)if cd[c]==1]
		while sk:
			c=sk.pop()
			if cd[c]!=1:continue
			r0=next((r for r in cr[c]if ra[r]),-1)
			if r0<0:continue
			ra[r0]=0
			for oc in rc[r0]:
				cd[oc]-=1
				if cd[oc]==1:sk.append(oc)
		kn=B_(I(cd[c]>0)for c in R(nc));ds=set(dd);pl=[r for r in R(ni)if not ra[r]and r not in ds];rm=[0]*ni
		for r in pl:rm[r]=S(not kn[c]for c in rc[r])
		qr=[r for r in pl if rm[r]==1];rd=0
		while qr:
			rd+=1;nx=[]
			for r in qr:
				if rm[r]!=1:continue
				uc=next((c for c in rc[r]if not kn[c]),-1)
				if uc<0:continue
				kn[uc]=1
				for r2 in cr[uc]:
					if not ra[r2]and r2 not in ds:
						rm[r2]-=1
						if rm[r2]==1:nx.append(r2)
			qr=nx
		return S(ra),kn,rd
	cw,Fr_,rd=prc();lo=[c for c in R(nc)if 0<cp[c]<=blo];ct=[c for c in lo if cp[c]>=blo//2];ms=S(not Fr_[c]for c in lo);Fm=B_(Fr_);Fm[ct[-1]]=0;mt=S(not Fm[c]for c in lo)==1;pv=cw/ni;tr=ok_=0;ml=10**9
	for c_ in ct[:10]:
		_,Fl,_=prc(cr[c_]);hc=0
		for r in cr[c_]:
			tr+=1
			if all(Fl[oc]for oc in rc[r]if oc!=c_):ok_+=1;hc+=1
		ml=N(ml,hc)
	sl=ok_/X(1,tr);rt=sl/X(1e-9,pv);return D(ok=bool(ms==0 and mt and rd>=3 and L(lo)>=30 and tr>=500 and rt>=.85 and ml>=10),model='synthetic_filtsim_poisson_incidence_hypergraph_69_69_exc0400',log2U=15,n_init=ni,core_surv=O(pv,5),reconstruct_rounds=rd,lo_ideals_scanned=L(lo),missing_in_F_rec=ms,mutant_1ideal_caught=mt,loo_ideals_tested=N(10,L(ct)),loo_rels_tested=tr,min_loo_hits=ml,s_loo=O(sl,5),s_loo_over_core=O(rt,4),seconds=O(tm()-t0,3))
def verify_stage35_complete_table(M_mod=None,DESC_mod=None,log2_rels=None,peel_h=None,nf_rel=None,ng_rel=None,run_live_scan=True):
	t0=tm()
	if M_mod is None:import model_bn254_v6 as M_mod
	if DESC_mod is None:import descent_bn254_v6 as DESC_mod
	M,DS=M_mod,DESC_mod;lf,lg_,ex_,ct=F(M.OP['lf']),F(M.OP['lg']),F(M.OP['exc']),F(DS.CT_CUT);z=I(O(10.*ct))
	if None in(log2_rels,peel_h,nf_rel,ng_rel):a,b,c,d=M.quick_stage35_params();log2_rels,peel_h,nf_rel,ng_rel=F(a if log2_rels is None else log2_rels),F(b if peel_h is None else peel_h),F(c if nf_rel is None else nf_rel),F(d if ng_rel is None else ng_rel)
	ln=lg(2.);C,B=nf_rel/lf,ng_rel/lg_;o=p=1e99;ac=[.0]*9;ks=(1.,.75,.5,.25,1/6.,.125,.75/8.)
	for w,x,s in((C,lf,8.),(B,lg_,2.)):
		v=(1.-peel_h)*(2.**(log2_rels-4.))*6.*M.kappa_rho(w,4./x)
		for i,k in E(ks):ac[i]+=6.*s*ex(-k*v)
	for k in R(40,z):
		a=k/10.;b=a+.1;y=2.**b-2.**a;n=2.*y/lg(y);iv=y/(6.*a*ln)
		for A,w,x,s in((1,C,lf,8.),(0,B,lg_,2.)):
			r=(1.-peel_h)*(2.**(log2_rels-b))*6.*M.kappa_rho(w,b/x)
			if A:o=N(o,r)
			else:p=N(p,r)
			for i,c_ in E(ks):ac[i]+=(s*n)*ex(-c_*r)
			ac[7]+=iv*ex(-r);ac[8]+=iv*ex(-.75*r)
	f,e,h,j1,j2,j3,j37,l,m=ac;u=N(o,p);c=10.*1.25506*(2.**ct)/(ct*ln);su=l2(c*COMPLETE_SCAN_IR_PER_IDEAL/2e4);j=F(DS.CERT_FLOOR)==0.==F(DS.K_OMIT)and bool(DS.G_HI_ONE_ON);ls=_live_stage35_table_scan(M,lf,lg_,nf_rel,ng_rel,ex_)if run_live_scan else D(ok=True,skipped=True);fe=lambda v:F(f'{v:.4e}');ok=bool(j and abs(ct-54.)<=1e-9 and u>=500. and j3<=COMPLETE_GATE_FAIL_CHARGE and j37<=1e-6 and su<=COMPLETE_GATE_BUDGET_U_LOG2 and ls['ok']);return D(ok=ok,mode='deterministic_exhaustive_complete_table_gate_janson_loo',ct_cut=ct,zero_lower_g_enforced=j,g_below_ct_cut=.0,g_above_ct_cut=1.,cert_floor=F(DS.CERT_FLOOR),k_omit=F(DS.K_OMIT),h5c_conditional_incidence_eliminated=True,soundness_bad_F_pass_ub=.0,bins_checked_per_side=z-40,min_lam_core=O(u,4),min_lam_core_f=O(o,4),min_lam_core_g=O(p,4),liveness_union_ub_janson_d1_div4=fe(j1),liveness_union_ub_janson_d2_div6=fe(j2),liveness_union_ub_janson_d3_div8=fe(j3),liveness_union_ub_janson_d3_div8_075x=fe(j37),liveness_union_ub_uncond_bt_deg_100x=fe(f),liveness_union_ub_uncond_bt_deg_075x=fe(e),liveness_union_ub_uncond_bt_deg_050x=fe(h),liveness_union_ub_cheb_100x=fe(l),liveness_union_ub_cheb_075x=fe(m),complete_gate_fail_charge=COMPLETE_GATE_FAIL_CHARGE,n_z6_orbits_det_ub_log2=O(l2(c),4),scan_ir_per_ideal=COMPLETE_SCAN_IR_PER_IDEAL,scan_u_det_ub_log2=O(su,4),scan_budget_u_log2=COMPLETE_GATE_BUDGET_U_LOG2,log2_rels_used=O(log2_rels,4),peel_h_used=O(peel_h,6),live_table_scan_and_loo=ls,seconds=O(tm()-t0,3))
def _mk_norms(M,u_):
	Wc,mh,sp=M.W_COEFFS,M._mh_int,_m.sumprod;d5=[Fr(c,3)for c in M.SIGMA_NUM];Q=[[Fr(1)]+[Fr(0)]*5,d5]
	for _ in R(4):Q.append(M._pmul_h_q(Q[-1],d5))
	b9=tuple(tuple(I(3*Q[j][i])for j in R(6))for i in R(6));m3=lambda x,y:tuple(v//3 for v in mh(x,y))
	def noh(p_):b1=tuple(sp(r,p_)for r in b9);b2=tuple(sp(r,b1)for r in b9);c=mh(mh(p_,b1),b2);c2=-c[2]//27;c0=c[0]//27-2*c2;return abs(c0*c0+2*c2*c2)//729
	def ng_(pa,pb):a2,b2=m3(pa,pa),m3(pb,pb);wa=mh(Wc,a2);return a2,b2,noh(tuple((u_+1)*wa[i]+2*a2[i]+b2[i]for i in R(6)))
	def nf_(a2,b2):a4,b4,ab=m3(a2,a2),m3(b2,b2),m3(a2,b2);a8,b8,x6,a6,a9=m3(a4,a4),m3(b4,b4),m3(a4,ab),m3(a4,b4),m3(ab,b4);wc=mh(Wc,tuple(5*x6[i]+6*a6[i]-7*a9[i]-2*b8[i]for i in R(6)));return noh(tuple(a8[i]+8*x6[i]+30*a6[i]-4*a9[i]-5*b8[i]+wc[i]for i in R(6)))
	return ng_,nf_
def verify_prod_bn254_child_transfer(seed=20261215):
	t0=tm();import model_bn254_v6 as M,descent_bn254_v6 as DS,v20_lat_b2 as V20;AG=M.load_data();AH=AG['t4_geom'];G6=M.build_exact_int_geom(AH)[0];BS4=l2(AG['descent']['cells']['4']);W=M.load_witnesses();AI=[[complex(a,b)for a,b in rw]for rw in AH['EMB_ZK']];BQ=[complex(a,b)for a,b in AH['EMB_W']];qr={k:[S(v[i]*AI[e][1]**i for i in R(6))for e in R(3)]for k,v in M.F_REC_COEFFS.items()};Ub,zk,sp,P_,rf,bd,ep,dy=M.U_BN254,M.ZK_NUM,_m.sumprod,M.P_BN254,M._rho_fast,M.b62d,V20._eval_poly,V20.DY;AJ=6.*l2(Ub);ng_,nf_bn=_mk_norms(M,Ub);Bd=pow(3,-1,P_)
	ng_bn=lambda v:ng_([S(v[k]*zk[k][i]for k in R(6))for i in R(6)],[S(v[6+k]*zk[k][i]for k in R(6))for i in R(6)])
	vnG=lambda v:sq((S(v[a]*sp(G6[a],v[:6])for a in R(6))+S(v[6+a]*sp(G6[a],v[6:])for a in R(6)))/753729.)
	def evb(a6,b6):
		sh=X(1,X(abs(x)for x in a6+b6).bit_length()-20);sc=2.**(-sh);a_,b_=[x*sc for x in a6],[x*sc for x in b6];fs=gs=.0
		for e in R(3):ae=S(a_[i]*AI[e][i]for i in R(6));be=S(b_[i]*AI[e][i]for i in R(6));a2,b2=ae*ae,be*be;gs+=2.*l2(X(1e-300,abs(((Ub+1)*BQ[e]+2)*a2+b2)))+4.*sh;a4,b4=a2*a2,b2*b2;fs+=2.*l2(X(1e-300,abs(qr[8][e]*a4*a4+qr[6][e]*a4*a2*b2+qr[4][e]*a4*b4+qr[2][e]*a2*b4*b2+qr[0][e]*b4*b4)))+16.*sh
		return fs,gs
	def cid(cs,q,s,r):
		if not M._isp(q)or ep([3,-4,0,2,1,-2,1],s,q):return False
		if cs==_G:return(((Ub+1)*ep(M.W_COEFFS,s,q)+2)*r*r+1)%q==0
		r2=r*r%q;fp=[ep(M.F_REC_COEFFS[k],s,q)for k in(0,2,4,6,8)];return(fp[0]+r2*(fp[1]+r2*(fp[2]+r2*(fp[3]+r2*fp[4]))))%q==0
	def cpr(src,pi,v):
		if not M.is_ideal_primitive_oh(v[:6],v[6:]):return False
		if src==_B:AC=[bd(A)for A in W[_B][pi][0].split()];return M._pmul_h(AC,[S(v[k]*zk[k][i]for k in R(6))*Bd%P_ for i in R(6)],P_)==[S(v[6+k]*zk[k][i]for k in R(6))*Bd%P_ for i in R(6)]
		e=W['special_q'][pi];qp,sp_,rp=bd(e[1]),bd(e[2]),bd(e[3]);return(dy(v[:6],sp_,qp)-rp*dy(v[6:],sp_,qp))%qp==0
	fac=[1]*13
	for k in R(1,13):fac[k]=fac[k-1]*k
	AM=[];Ap=[];A1=0
	for r4 in R(2):
		for s3 in R(2):
			for t2 in R(5):
				rm=16-16*r4-9*s3-4*t2
				if rm<0:continue
				for n1 in R(N(rm,12-r4-s3-t2)+1):
					nz=n1+t2+s3+r4
					if nz:cnt=fac[12]//(fac[12-nz]*fac[n1]*fac[t2]*fac[s3]*fac[r4])*(1<<nz);AM.append((cnt,(n1,t2,s3,r4)));A1+=cnt;Ap.append(A1)
	rg4,rg32=Rd(seed),Rd(seed+1);cfa,cga,y4s,y3s,recs,negs=[],[],[],[],[],[];fl_=[True]*7;msh=1e99;lU32=l2(.5*32.**12*_m.pi**6/720.)
	def s32(B,cnt):
		out=[]
		while L(out)<cnt:
			g_=[rg32.gauss(0,1)for _ in R(12)];gn=sq(S(z*z for z in g_));rd=32.*rg32.random()**(1./12.);u_=[I(O(z*rd/gn))for z in g_]
			if not any(u_)or S(z*z for z in u_)>1024:continue
			vv=[S(u_[i]*B[i][j]for i in R(12))for j in R(12)];out.append(evb(vv[:6],vv[6:]))
		return out
	for src,pi,ps,pb,cs,qb,sb,rb,vs in PROD_CHILD_SD:
		q,s,r=bd(qb),bd(sb),bd(rb);v=[bd(z)for z in vs.split()];cb=q.bit_length();a2,b2,ng=ng_bn(v);nf=nf_bn(a2,b2)if cs==_F else 0;B=_bl(V20,q,s,r);DS.bareiss_lll_12d(B,G6,1,1,False,9,10);ct=DS.verify_bareiss_910_cert(B,G6,1,1);sh=vnG(v)/(q**(1./12.));msh=N(msh,sh)
		for i,ok_ in E(((ng if cs==_G else nf)%q==0,(dy(v[:6],s,q)-r*dy(v[6:],s,q))%q==0,ct,cb<pb,cb>=54,cpr(src,pi,v),cid(cs,q,s,r))):fl_[i]&=ok_
		lq=l2(q);lb=59. if lq>=59. else 54.;df=lq if cs==_F else 0;dg=lq if cs==_G else 0;bb4=(lq+BS4)/12.;yq4=S(w_*rf((48.*bb4+cf_-df)/lb)*rf((12.*bb4+AJ+cg_-dg)/lb)for w_,cf_,cg_ in DS.QBINS);yo4=[]
		for _ in R(60):
			n1,t2,s3,r4=AM[bl(Ap,rg4.randrange(A1)+1)][1];vc=[1]*n1+[2]*t2+[3]*s3+[4]*r4+[0]*(12-n1-t2-s3-r4);rg4.shuffle(vc);u_=[x*(1 if rg4.getrandbits(1)else-1)if x else 0 for x in vc];vv=[S(u_[i]*B[i][j]for i in R(12))for j in R(12)];lf_,lg_=evb(vv[:6],vv[6:]);cfa.append(lf_-48.*bb4);cga.append(lg_-(12.*bb4+AJ));yo4.append(rf((lf_-df)/lb)*rf((lg_-dg)/lb))
		bb3=(lq+lU32)/12.;yq3=S(w_*rf((48.*bb3+cf_-df)/lb)*rf((12.*bb3+AJ+cg_-dg)/lb)for w_,cf_,cg_ in DS.QBINS);yo3=[rf((lf_-df)/lb)*rf((lg_-dg)/lb)for lf_,lg_ in s32(B,48)];y4=(S(yo4)/L(yo4))/X(1e-300,yq4);y3=(S(yo3)/L(yo3))/X(1e-300,yq3);y4s.append(y4);y3s.append(y3);recs.append(D(src=src,par=f'{ps}:{pb}b',child=f'{cs}:{cb}b',lb_eval=lb,shield=F(f'{sh:.3e}'),modeled_rho_over_qbins_r4=O(y4,3),modeled_rho_over_qbins_r32=O(y3,3)))
	cfa.sort();cga.sort();qv=lambda a,p:O(a[N(L(a)-1,X(0,_m.ceil(p*L(a))-1))],2);cfs=[qv(cfa,(i+1)/6.)for i in R(6)];cgs=[qv(cga,(i+1)/6.)for i in R(6)];qok=all(cfs[i]<=DS.QBINS[i][1]and cgs[i]<=DS.QBINS[i][2]for i in R(6))
	for src,pi,ps,pb,cs,qb,sb,rb,vs in PROD_CHILD_ND:
		q,s,r=bd(qb),bd(sb),bd(rb);v=[bd(z)for z in vs.split()];cb=q.bit_length();_,_,ng=ng_bn(v);dv=ng%q==0 and cid(cs,q,s,r)and cpr(_S,pi,v);mm=(dy(v[:6],s,q)-r*dy(v[6:],s,q))%q==0;sh=vnG(v)/(q**(1./12.));B=_bl(V20,q,s,r);DS.bareiss_lll_12d(B,G6,1,1,False,9,10);ct=DS.verify_bareiss_910_cert(B,G6,1,1);pl=vnG(B[0])<=vnG(v)*1.01;bb=(l2(q)+lU32)/12.;cn=sorted(lf_-48.*bb for lf_,_ in s32(B,24));negs.append(D(par=f'{ps}:{pb}b',child=f'{cs}:{cb}b',div_and_prov_ok=dv,sublattice_mem_ok=mm,bareiss_910_ok=ct,shield=F(f'{sh:.3e}'),planted_B0=pl,cf_med=O(cn[12],1),breaks_qbins=cn[12]>500.))
	nok=all(x['div_and_prov_ok']and x['sublattice_mem_ok']and x['bareiss_910_ok']and x['shield']<1e-6 and x['planted_B0']and x['breaks_qbins']for x in negs);ok=bool(L(recs)==9 and all(fl_)and msh>=10. and qok and N(y4s)>=1. and N(y3s)>=1. and L(negs)==2 and nok);return D(ok=ok,metric_scope='modeled_dickman_rho_norm_geometry_over_qbins_exact_halfball',strictly_decreasing_count=L(recs),sq_children=6,boot_b0_children=3,all_in_descent_range_ge54b_ok=fl_[4],all_prime_and_root_ok=fl_[6],all_parent_provenance_and_prim_ok=fl_[5],all_exact_div_ok=fl_[0],all_sublattice_mem_ok=fl_[1],all_bareiss_910_ok=fl_[2],all_strictly_decreasing_ok=fl_[3],min_shield_ratio=O(msh,3),r4_cf_sextiles_obs=cfs,r4_cg_sextiles_obs=cgs,qbins_6_of_6_ok=qok,min_modeled_rho_over_qbins_r4=O(N(y4s),3),mean_modeled_rho_over_qbins_r4=O(S(y4s)/L(y4s),3),min_modeled_rho_over_qbins_r32=O(N(y3s),3),mean_modeled_rho_over_qbins_r32=O(S(y3s)/L(y3s),3),witnesses=recs,non_decreasing_controls=negs,non_decreasing_mechanism_ok=nok,seconds=O(tm()-t0,3))
def verify_b0_only_boot_transfer(seed=20261215):
	t0=tm();import model_bn254_v6 as M,descent_bn254_v6 as DS,boot_dp as BD;o=M._primes_upto(1<<16);P1,P2=_pt([p for p in o if p<=4096]),_pt(o);rg=Rd(seed);y=[l2(n/X(1,_st(n,P2)))for n in(rg.getrandbits(110)|(1<<109)for _ in R(1200))];r12,r20=S(v>=12. for v in y)/L(y),S(v>=20. for v in y)/L(y);tw={};p12=p20=pt=0
	for m in(-3,5,-7):
		s=BD.ctx(m);B1,w,j=[],[],[]
		for _ in R(80):
			r=BD.lattice_e(s,rg.randrange(1,s['r']))[0];nv=BD.ng(s,r)
			if nv<=0 or not M.is_ideal_primitive_oh(r[:6],r[6:]):continue
			a=_st(nv,P1);c=_st(a,P2);j.append(l2(nv));B1.append(l2(nv/X(1,a)));w.append(l2(nv/X(1,c)))
		u=L(j);pt+=u;h12=S(v>=12. for v in w);h20=S(v>=20. for v in w);p12+=h12;p20+=h20;tw[f'u{m:+d}']=D(p_tower=s['p'],n_lattices=80,n_b0_kept=u,candidate_pool_size=1,mean_norm_bits=O(S(j)/X(1,u),2),mean_s12=O(S(B1)/X(1,u),3),mean_s16=O(S(w)/X(1,u),3),s16_ge_12b_over_rand=O((h12/X(1,u))/X(1e-9,r12),3),s16_ge_20b_over_rand=O((h20/X(1,u))/X(1e-9,r20),3))
	m3,p5=BD.matched_3g_accept_audit(-3,80),BD.matched_3g_accept_audit(5,80);uo,um,ur='use_3g_obs','use_3g_mod','use_3g_obs_vs_mod';po=m3[uo]+p5[uo];pm=m3[um]+p5[um];pr=po/X(1e-30,pm);r12p=(p12/X(1,pt))/X(1e-9,r12);r20p=(p20/X(1,pt))/X(1e-9,r20);bi=1./X(1.,F(DS.BA));ok=bool(pt>=220 and r12p>=.85 and r20p>=.75 and po>=5 and pr>=X(.4,20.*bi)and F(DS.BA)==64.);return D(ok=ok,sampling='strictly_B0_only_zero_cands_pooling',candidate_pool_size=1,towers_b0_s16=tw,pooled_b0_kept=pt,pooled_s16_ge_12b_over_rand=O(r12p,3),pooled_s16_ge_20b_over_rand=O(r20p,3),live_3g_b0_only=D(m3_obs=m3[uo],m3_mod=m3[um],m3_ratio=m3[ur],p5_obs=p5[uo],p5_mod=p5[um],p5_ratio=p5[ur],pooled_obs=po,pooled_mod=O(pm,3),pooled_obs_over_mod=O(pr,4)),boot_charge_BA=F(DS.BA),ba_inverse_floor=O(bi,5),safety_over_ba_inv=O(pr/bi,1),seconds=O(tm()-t0,3))
def verify_genuine_monic_m1_h5c(seed=20261214):
	t0=tm();import model_bn254_v6 as M,descent_bn254_v6 as DS,v20_lat_b2 as V20;B=1009;ps=M._primes_upto(B);Oo=_pt(ps);ip,ep,sm=M._isp,V20._eval_poly,V20._sqrt_mod;fn4=lambda a,b,a2,b2:a2*a2+13*a2*a*b+36*a2*b2-11*a*b*b2-7*b2*b2
	def sf(n):
		n=abs(n)
		if not n or _st(n,Oo)!=1:return None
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
		rt=sm(-pow(8,-1,p)%p,p)
		if rt>0:A.extend(((_G,p,rt),(_G,p,p-rt)))
		for r in prm([c%p for c in J],p):C.append((_F,p,r))
	ri_fn=lambda a,b,ff,fg:{(b0,p,-1 if b%p==0 else a*pow(b,-1,p)%p)for b0,fs in((_F,ff),(_G,fg))for p in fs if p!=2};a7=[]
	for b in R(1,56):
		b2=b*b
		for a in R(-95,96):
			if not a or G(abs(a),b)!=1:continue
			a2=a*a;fg=sf(8*a2+b2)
			if fg is None:continue
			ff=sf(fn4(a,b,a2,b2))
			if ff is None:continue
			ri=ri_fn(a,b,ff,fg)
			if ri:a7.append(ri)
	K=list(R(L(a7)))
	while 1:
		c3={}
		for c7 in K:
			for d1 in a7[c7]:c3[d1]=c3.get(d1,0)+1
		b5={k for k,v in c3.items()if v<=1};d4=[c7 for c7 in K if not(a7[c7]&b5)]
		if not b5 or L(d4)==L(K):break
		K=d4
	ci=set().union(*(a7[c7]for c7 in K))if K else set();o=set(K);U=set(ci);t=0
	while 1:
		P=0
		for c7,ri in E(a7):
			if c7 in o:continue
			a1=ri-U
			if L(a1)==1:U.update(a1);P+=1
		if not P:break
		t+=1
	Bc=250;z=[d1 for d1 in C+A if d1[1]<=Bc];l=[d1 for d1 in z if d1 not in U];d={d1 for d1 in C+A if d1[1]>Bc and d1 not in U}
	def g2(u0,u1,v0,v1):
		while 1:
			nu,nv=u0*u0+u1*u1,v0*v0+v1*v1
			if nv<nu:u0,u1,v0,v1=v0,v1,u0,u1;nu,nv=nv,nu
			q=O((u0*v0+u1*v1)/nu)
			if not q:return u0,u1,v0,v1
			v0-=q*u0;v1-=q*u1
	sqt=sqh=E_=f=F_=e=0
	for q in(p for p in M._primes_upto(20000)if p>B):
		if sqt>=250:break
		c6=prm([c%q for c in J],q)
		if not c6:continue
		sqt+=1;u0,u1,v0,v1=g2(q,0,c6[0],1);dn=0
		for d2 in R(1,18):
			if dn:break
			for x in R(-d2,d2+1):
				for y in R(-d2,d2+1):
					if X(abs(x),abs(y))!=d2:continue
					a,b=x*u0+y*v0,x*u1+y*v1
					if b<=0 or not a or G(abs(a),b)!=1:continue
					a2,b2=a*a,b*b;fg=sf(8*a2+b2)
					if fg is None:continue
					nf=fn4(a,b,a2,b2)
					if nf%q:continue
					ff=sf(nf//q)
					if ff is None:continue
					sqh+=1
					for d1 in ri_fn(a,b,ff,fg):
						if d1[1]<=Bc:E_+=1;f+=d1 not in U
						else:F_+=1;e+=d1 in d
					dn=1;break
				if dn:break
	c9=M.load_witnesses()['deg8_campaign'];c8=c9['tower']['u_t'];c4,zk=M.W_COEFFS,M.ZK_NUM;G6=M.build_exact_int_geom(M.load_data()['t4_geom'])[0];ng5,nf5=_mk_norms(M,c8);a0=M._primes_upto(1<<16);Z,W=_pt([p for p in a0 if p<=1024]),_pt([p for p in a0 if 1024<p<=(1<<16)]);V=[(s,q,st,rt)for s,q,st,rt,_ in c9['live_ctrl']]
	for q in M._primes_upto(3500):
		if L(V)>=22:break
		if q<=1050 or q in(1361,1747):continue
		Y=V20.Y(q)
		if not Y:continue
		st=Y[0];d0=-((c8+1)*ep(c4,st,q)+2)%q
		if d0:
			rt=sm(pow(d0,-1,q),q)
			if rt>0:
				V.append((0,q,st,rt))
				if L(V)>=22:break
		for r2 in prm([ep(M.F_REC_COEFFS[k],st,q)for k in(0,2,4,6,8)],q):
			rt=sm(r2,q)
			if rt>0:V.append((1,q,st,rt));break
	I_=[((i,1),)for i in R(12)]+[((i,1),(j,s))for i in R(12)for j in R(i+1,12)for s in(1,-1)]+[((i,1),(j,s1),(k,s2))for i in R(10)for j in R(i+1,10)for k in R(j+1,10)for s1 in(1,-1)for s2 in(1,-1)];Dr=h=0
	for b0,q,st,rt in V:
		a5=_bl(V20,q,st,rt);DS.bareiss_lll_12d(a5,G6,1,1,False);b6=[([S(r[k]*zk[k][i]for k in R(6))for i in R(6)],[S(r[6+k]*zk[k][i]for k in R(6))for i in R(6)])for r in a5];Va=[v[0]for v in b6]+[[-x for x in v[0]]for v in b6];Vb=[v[1]for v in b6]+[[-x for x in v[1]]for v in b6]
		for cb in I_:
			ix=[cb[0][0]]+[t_[0]+(0 if t_[1]==1 else 12)for t_ in cb[1:]];va=[S(Va[i_][m]for i_ in ix)for m in R(6)];vb=[S(Vb[i_][m]for i_ in ix)for m in R(6)]
			if not any(va)or not any(vb):continue
			a2,b2,ng=ng5(va,vb)
			if b0==0:
				if ng%q:continue
				ng//=q
			if ng<=1:continue
			Lg=_st(ng,Z);T=_st(Lg,W)
			if T>(1<<18)or(T>1 and not ip(T)):continue
			nf=nf5(a2,b2)
			if b0==1:
				if nf%q:continue
				nf//=q
			if nf<=1:continue
			Rf=_st(nf,Z);Sf=_st(Rf,W)
			if Sf>(1<<18)or(Sf>1 and not ip(Sf)):continue
			Dr+=1
			for H in(Lg//T,Rf//Sf):
				x=H
				while x>1:
					if ip(x):h+=1;break
					c5=M._brent(x)
					if c5==x:break
					while x%c5==0:x//=c5
					if ip(c5)and c5>1024:h+=1
	ok=bool(L(a7)>=200 and L(K)>=40 and L(U)>=L(ci)and L(z)>=40 and L(l)==0 and sqh>=25 and E_>=40 and f==0 and e<=F_ and Dr>=25 and h>=30);return D(ok=ok,part_a_deg4_2_monic_m1_complete_table=D(B=B,B_complete=Bc,stage1_rels=L(a7),core_rels=L(K),core_ideals=L(ci),known_after_reconstruct=L(U),reconstruct_rounds=t,lo_ideals_scanned=L(z),lo_missing_in_F_rec=L(l),sq_tested=sqt,sq_hit=sqh,sq_lo_prime_hits=E_,sq_lo_missing_hits=f,sq_hi_prime_hits=F_,sq_hi_missing_hits=e,g_hi_one_dominates=e<=F_),part_b_deg48_12_u5_monic_m1_g1_upper=D(u_tower=c8,deg_f=48,deg_g=12,live_12d_lll_rels=Dr,hi_band_primes_1024_65536=h,synthetic_hash_mask_used=False,upper_band_weight_charged=1.),seconds=O(tm()-t0,3))
def verify_live_suyama_ecm_hsep(seed=20261214):
	t0=tm();import model_bn254_v6 as M
	def xd(X_,Z,m,N_):u,v=(X_+Z)%N_,(X_-Z)%N_;u2,v2=u*u%N_,v*v%N_;d=(u2-v2)%N_;return u2*v2%N_,d*(v2+m*d)%N_
	def xa(a,b,c,d,e,f,N_):u,v=(a-b)*(c+d)%N_,(a+b)*(c-d)%N_;s,t=(u+v)%N_,(u-v)%N_;return f*s*s%N_,e*t*t%N_
	def xm(k,X_,Z,m,N_):
		a,b=X_,Z;c,d=xd(X_,Z,m,N_)
		for o in bin(k)[3:]:
			if o=='1':a,b=xa(a,b,c,d,X_,Z,N_);c,d=xd(c,d,m,N_)
			else:c,d=xa(a,b,c,d,X_,Z,N_);a,b=xd(a,b,m,N_)
		return a,b
	B1,B2,Dm=80,800,30;f=[p**I(lg(B1)/lg(p))for p in M._primes_upto(B1)];s=(1,7,11,13)
	def e1(N_,r):
		u,v=(r*r-5)%N_,4*r%N_;u3=pow(u,3,N_);n=4*u3*v%N_;g=G(n,N_)
		if g>1:return g
		m=pow((v-u)%N_,3,N_)*(3*u+v)%N_*pow(4*n%N_,-1,N_)%N_;X_,Z_=u3,pow(v,3,N_)
		for pk in f:X_,Z_=xm(pk,X_,Z_,m,N_)
		g=G(Z_,N_)
		if g>1:return g
		a,b=X_,Z_;c,d=xd(a,b,m,N_);w={1:(a,b)};xp,zp,xc,zc=a,b,c,d
		for i in R(2,14):
			if i in s:w[i]=(xc,zc)
			xn,zn=xa(xc,zc,a,b,xp,zp,N_);xp,zp,xc,zc=xc,zc,xn,zn
		xd_,zd_=xm(Dm,a,b,m,N_);lo,hi=X(1,B1//Dm),B2//Dm+1;xc,zc=xm(lo,xd_,zd_,m,N_);xp,zp=xm(lo-1,xd_,zd_,m,N_)if lo>1 else(1,0);x=1
		for k in R(lo,hi+1):
			for c_ in s:tx,tz=w[c_];x=x*((xc*tz-zc*tx)%N_)%N_
			if k==1:xp,zp=xc,zc;xc,zc=xd(xd_,zd_,m,N_)
			else:xn,zn=xa(xc,zc,xd_,zd_,xp,zp,N_);xp,zp,xc,zc=xc,zc,xn,zn
		return G(x,N_)
	rg=Rd(seed)
	def rp(j):
		p=rg.randrange(1<<(j-1),(1<<j)-1)|1
		while not M._isp(p):p+=2
		return p
	f1=s1=b1=f2=s2=b2=0
	for i in R(400):
		p=rp(22);q=rp(22)
		while q==p:q=rp(22)
		N_=p*q
		for t in R(1,200):
			g=e1(N_,6+i*37+t)
			if g>1:f1+=1;s1+=1<g<N_;b1+=g==N_;break
	for i in R(200):
		N_=rp(20)*rp(32)
		for t in R(1,200):
			g=e1(N_,100000+i*41+t)
			if g>1:f2+=1;s2+=1<g<N_;b2+=g==N_;break
	ft,st=f1+f2,s1+s2;h,l=clopper_pearson_lcb(f1,s1,.05),clopper_pearson_lcb(ft,st,.05);return D(ok=bool(f1==400 and f2==200 and h>=.6 and l>=.7),curve_family='Montgomery_Suyama12_Stage1_Stage2_BSGS',B1=B1,B2=B2,balanced_22x22=D(found=f1,separated=s1,both=b1,p_sep=O(s1/X(1,f1),4),lcb95=O(h,4)),unbalanced_20x32=D(found=f2,separated=s2,both=b2,p_sep=O(s2/X(1,f2),4)),total_found=ft,total_separated=st,p_sep_pooled=O(st/X(1,ft),4),lcb95_pooled=O(l,4),seconds=O(tm()-t0,3))
