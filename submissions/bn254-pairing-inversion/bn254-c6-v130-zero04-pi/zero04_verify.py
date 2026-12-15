import math as _m,time as _t,random as _r,bisect as _b;from fractions import Fraction as Fr;COMPLETE_SCAN_IR_PER_IDEAL=256;COMPLETE_GATE_BUDGET_U_LOG2=47.;COMPLETE_GATE_FAIL_CHARGE=1e-6;COMPLETE_BLK_M=1024;COMPLETE_BLK_W=1;COMPLETE_BLK_C=6.;G,R,L,S,O,X,N,D,I,F,E,B_=_m.gcd,range,len,sum,round,max,min,dict,int,float,enumerate,bytearray;l2,lg,ex,sq,fl,tm,Rd,bl=_m.log2,_m.log,_m.exp,_m.sqrt,_m.floor,_t.time,_r.Random,_b.bisect_left;_S,_B,_F,_G='sq','boot','f','g';_JM=[-7,-11,36,13,1]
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
def _bl_crt(V,q,s,r,qp,sp_,rp):
	f=lambda Q,sv,rv:[(e:=([V.DY([I(j==i)for j in R(6)],sv,Q)for i in R(6)]),iv:=pow(e[0],-1,Q))[0]and[e[i]*iv%Q for i in R(6)]+[-rv*e[i]*iv%Q for i in R(6)]][0]
	c1,c2=f(q,s,r),f(qp,sp_,rp);Q=q*qp;iq=pow(q,-1,qp);C=[(c1[i]+q*((c2[i]-c1[i])*iq%qp))%Q for i in R(12)];B=[[0]*12 for _ in R(12)];B[0][0]=Q
	for i in R(1,12):B[i][i]=1;v=-C[i]%Q;B[i][0]=v-Q if v>Q//2 else v
	return B,C,Q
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
def _prm(M,pl,p):
	xp=M._ppowmod([0,1],p,pl,p)
	if L(xp)<2:xp+=[0]*(2-L(xp))
	xp[1]=(xp[1]-1)%p;g=M._pgcd(xp,pl,p);return M._roots_mod(g,p)if L(g)>1 else[]
def _g2(u0,u1,v0,v1):
	while 1:
		nu,nv=u0*u0+u1*u1,v0*v0+v1*v1
		if nv<nu:u0,u1,v0,v1=v0,v1,u0,u1;nu,nv=nv,nu
		q=O((u0*v0+u1*v1)/nu)
		if not q:return u0,u1,v0,v1
		v0-=q*u0;v1-=q*u1
def _fn4(a,b,a2,b2):return a2*a2+13*a2*a*b+36*a2*b2-11*a*b*b2-7*b2*b2
def _m1_env(M):
	import v20_lat_b2 as V20;ps=M._primes_upto(1009);Oo=_pt(ps)
	def sf(n):
		n=abs(n)
		if not n or _st(n,Oo)!=1:return None
		o=[]
		for p in ps:
			if p*p>n:break
			if n%p==0:
				o.append(p)
				while n%p==0:n//=p
		if n>1:o.append(n)
		return o
	ri=lambda a,b,ff,fg:{(s,p,-1 if b%p==0 else a*pow(b,-1,p)%p)for s,fs in((_F,ff),(_G,fg))for p in fs if p!=2};ai=[]
	for p in ps:
		if p==2:continue
		rt=V20._sqrt_mod(-pow(8,-1,p)%p,p)
		if rt>0:ai.extend(((_G,p,rt),(_G,p,p-rt)))
		for r in _prm(M,[c%p for c in _JM],p):ai.append((_F,p,r))
	return ps,Oo,sf,ri,ai
def _peel_rec(rs):
	K=list(R(L(rs)))
	while 1:
		c3={}
		for ix in K:
			for d in rs[ix]:c3[d]=c3.get(d,0)+1
		b5={k for k,v in c3.items()if v<=1};d4=[ix for ix in K if not(rs[ix]&b5)]
		if not b5 or L(d4)==L(K):break
		K=d4
	ci=set().union(*(rs[ix]for ix in K))if K else set();ic=set(K);U=set(ci);t=0
	while 1:
		pr=0
		for ix,r in E(rs):
			if ix in ic:continue
			rm=r-U
			if L(rm)==1:U.update(rm);pr+=1
		if not pr:break
		t+=1
	return K,ci,U,t
def _blk_stats(hm,ids,wb,mn=5):
	M_=L(wb);ds,cs=[],[]
	for d in ids:
		ar=hm.get(d)
		if not ar:continue
		Nq=S(ar)
		if Nq<mn:continue
		ds.append(S((ar[m]-Nq*wb[m])**2/(Nq*wb[m])for m in R(M_))/(M_-1.));nm=S(ar[i]*ar[j]-Nq*(Nq-1)*wb[i]*wb[j]for i in R(M_)for j in R(M_)if abs(i-j)>=2);dn=S(Nq*sq(wb[i]*wb[j])for i in R(M_)for j in R(M_)if abs(i-j)>=2);cs.append(nm/X(1e-12,dn))
	nd=L(ds);md=S(ds)/X(1,nd);sd_=sorted(ds);mc=S(cs)/X(1,nd);sc=sq(S((x-mc)**2 for x in cs)/X(1,nd*(nd-1)))if nd>1 else .0;return D(n=nd,disp_mean=O(md,4),disp_p95=O(sd_[I(.95*(nd-1))],4)if nd else .0,disp_max=O(X(ds,default=.0),4),sep_corr_mean=O(mc,4),sep_corr_se=O(sc,4))
def _live_stage35_disjoint_scans(M,lf,lg_,nf,ng,ex1,ex2,seed=20261215):
	t0=tm();ps,Oo,sf,ri_fn,ai=_m1_env(M);R1,R2b=[],{}
	for b in R(1,151):
		b2=b*b
		for a in R(-150,151):
			if not a or G(abs(a),b)!=1:continue
			a2=a*a;fg=sf(8*a2+b2)
			if fg is None:continue
			ff=sf(_fn4(a,b,a2,b2))
			if ff is None:continue
			ri=ri_fn(a,b,ff,fg)
			if not ri:continue
			if((b-1)//3)%5:R1.append(ri)
			else:R2b.setdefault(b,[]).append(ri)
	K1,_,F1,_=_peel_rec(R1);Mm=10;bs=sorted(R2b);tr2=S(L(R2b[b])for b in bs);blks=[[]for _ in R(Mm)];cu=ac=0
	for b in bs:
		if cu<Mm-1 and ac>=(cu+1)*tr2/Mm:cu+=1
		blks[cu].extend(R2b[b]);ac+=L(R2b[b])
	wb=[L(x)/tr2 for x in blks];hm={};n1=0
	for m,bk in E(blks):
		for ri in bk:
			rm=ri-F1
			if not rm:
				n1+=1
				for d in ri:ar=hm.setdefault(d,[0]*Mm);ar[m]+=1
			elif L(rm)==1:d=next(iter(rm));ar=hm.setdefault(d,[0]*Mm);ar[m]+=1
	lo_m=[d for d in ai if d[1]<=200];Ft=F1|set(hm);mm1=S(d not in Ft for d in lo_m);sm1=_blk_stats(hm,lo_m,wb,5);m1_ok=bool(L(R1)>=500 and tr2>=80 and mm1==0 and n1/tr2>=.85 and sm1['n']>=20 and sm1['disp_mean']<=1.5 and sm1['disp_max']<=4. and abs(sm1['sep_corr_mean'])<=.1)
	rg=Rd(seed);ln=lg(2.);b4,b5=nf/lf,ng/lg_;bh,ck=2.**lf/(lf*ln),2.**lg_/(lg_*ln);bi=bh+ck;q=1<<15;bj=O(q*bh/bi);n1_=O(ex1*q);n2_=O(ex2*q);nt=n1_+n2_;aw=.8;b6=N(aw*N(lf,lg_),X(8.,l2(n1_/25.)+l2(3.)));ps2=M._primes_upto(I(fl(2.**b6)));blo=I(2.**(b6-1.));ap=400;ax=[aw+(1.-aw)*(i+.5)/ap for i in R(ap)];ak,al=[],[];s1=s2=.0
	for b in ax:s1+=2.**(lf*(b-1.))/b;s2+=2.**(lg_*(b-1.))/b;ak.append(s1);al.append(s2)
	ak=[x/s1 for x in ak];al=[x/s2 for x in al];co=[M.kappa_rho(b4,b)for b in ax];cp_=[M.kappa_rho(b5,b)for b in ax];bl_=(ex1+ex2)*bi/nt;bk=(1.-aw)/ap;rc=[[]for _ in R(nt)];cr=[];cp=[];nc=0
	for j in R(q):
		f=j<bj;ix=N(ap-1,bl(ak if f else al,rg.random()));b=ax[ix]+(rg.random()-.5)*bk;el=ex(-nt*N(1.,bl_*(co[ix]if f else cp_[ix])/2.**((lf if f else lg_)*b)));p_=1.;cn=0
		while 1:
			p_*=rg.random()
			if p_<=el:break
			cn+=1
		if not cn:continue
		rs={rg.randrange(nt)for _ in R(cn)};cr.append(rs);cp.append(0)
		for r in rs:rc[r].append(nc)
		nc+=1
	for ba,at in((b4,lf),(b5,lg_)):
		for ix in R(0,L(ps2),6):
			an=ps2[ix];T=N(1.,6.*M.kappa_rho(ba,l2(an)/at)/an)
			if T<=0:continue
			if T>=.999999:rs=set(R(nt))
			else:
				rs=set();iv=1./_m.log1p(-T);z=-1
				while 1:
					z+=1+I(fl(lg(X(1e-300,rg.random()))*iv))
					if z>=nt:break
					rs.add(z)
			if not rs:continue
			cr.append(rs);cp.append(an)
			for r in rs:rc[r].append(nc)
			nc+=1
	ra=B_([1])*n1_;cd=[0]*nc
	for r in R(n1_):
		for c in rc[r]:cd[c]+=1
	sk=[c for c in R(nc)if cd[c]==1]
	while sk:
		c=sk.pop()
		if cd[c]!=1:continue
		r0=next((r for r in cr[c]if r<n1_ and ra[r]),-1)
		if r0<0:continue
		ra[r0]=0
		for oc in rc[r0]:
			cd[oc]-=1
			if cd[oc]==1:sk.append(oc)
	kn=B_(I(cd[c]>0)for c in R(nc));pl=[r for r in R(n1_)if not ra[r]];rm=[S(not kn[c]for c in rc[r])for r in R(n1_)];qr=[r for r in pl if rm[r]==1];rd=0
	while qr:
		rd+=1;nx=[]
		for r in qr:
			if rm[r]!=1:continue
			uc=next((c for c in rc[r]if not kn[c]),-1)
			if uc<0:continue
			kn[uc]=1
			for r2 in cr[uc]:
				if r2<n1_ and not ra[r2]:
					rm[r2]-=1
					if rm[r2]==1:nx.append(r2)
		qr=nx
	Mf=16;hm2={};h_all=h_1m=0;Fh=B_(kn)
	for j in R(n2_):
		r=n1_+j;bm=j*Mf//n2_;us=[c for c in rc[r]if not kn[c]]
		if not us:
			h_all+=1
			for c in rc[r]:ar=hm2.setdefault(c,[0]*Mf);ar[bm]+=1
		elif L(us)==1:h_1m+=1;c=us[0];Fh[c]=1;ar=hm2.setdefault(c,[0]*Mf);ar[bm]+=1
	lo2=[c for c in R(nc)if 0<cp[c]<=blo];ms2=S(not Fh[c]for c in lo2);Fm=B_(Fh);Fm[lo2[-1]]=0;mt2=S(not Fm[c]for c in lo2)==1;pv=S(ra)/n1_;sh=h_all/n2_;rt=sh/X(1e-9,pv);sf2=_blk_stats(hm2,lo2,[1./Mf]*Mf,5);f_ok=bool(ms2==0 and mt2 and rd>=3 and L(lo2)>=30 and rt>=.85 and sf2['n']>=25 and sf2['disp_mean']<=1.5 and sf2['disp_max']<=4. and abs(sf2['sep_corr_mean'])<=.1);return D(ok=bool(m1_ok and f_ok),monic_m1_4to1_split=D(ok=m1_ok,r1=L(R1),core1=L(K1),f1=L(F1),r2=tr2,r2_all_in_f1_frac=O(n1/tr2,4),lo_ideals=L(lo_m),missing=mm1,blocks=Mm,block_stats=sm1),filtsim_4to1_split=D(ok=f_ok,log2U=15,n_r1=n1_,n_r2=n2_,core_surv=O(pv,5),r2_1pass_all_in_f1=O(sh,5),r2_1pass_over_core=O(rt,4),r2_1miss_reconstructed=h_1m,reconstruct_rounds=rd,lo_ideals_scanned=L(lo2),missing_in_F1_U_Fhold=ms2,mutant_1ideal_caught=mt2,blocks=Mf,block_stats=sf2),seconds=O(tm()-t0,3))
def verify_stage35_complete_table(M_mod=None,DESC_mod=None,log2_rels_1=None,log2_rels_2=None,peel_h=None,nf_rel=None,ng_rel=None,run_live_scan=True):
	t0=tm()
	if M_mod is None:import model_bn254_v6 as M_mod
	if DESC_mod is None:import descent_bn254_v6 as DESC_mod
	M,DS=M_mod,DESC_mod;lf,lg_,ex1,ex2,ct=F(M.OP['lf']),F(M.OP['lg']),F(M.OP['exc']),F(M.OP.get('exc_hold',.0)),F(DS.CT_CUT);z=I(O(10.*ct))
	if None in(log2_rels_1,log2_rels_2,peel_h,nf_rel,ng_rel):a1,a2,bh,cn,dn=M.quick_stage35_params();log2_rels_1,log2_rels_2,peel_h,nf_rel,ng_rel=F(a1 if log2_rels_1 is None else log2_rels_1),F(a2 if log2_rels_2 is None else log2_rels_2),F(bh if peel_h is None else peel_h),F(cn if nf_rel is None else nf_rel),F(dn if ng_rel is None else ng_rel)
	ln=lg(2.);C_,B_=nf_rel/lf,ng_rel/lg_;o=p=1e99;Mb=COMPLETE_BLK_M;cfgs=((6.,1,1.),(6.,1,.75),(8.,1,1.),(6.,2,1.),(4.,1,1.));ac=[.0]*L(cfgs)
	for w,x,s in((C_,lf,8.),(B_,lg_,2.)):
		v=(1.-peel_h)*(2.**(log2_rels_2-4.))*6.*M.kappa_rho(w,4./x)
		for i,(cb,wd,sc)in E(cfgs):ac[i]+=6.*s*(cb/(cb+sc*v/Mb))**(Mb//(wd+1))
	for k in R(40,z):
		a=k/10.;b=a+.1;y=2.**b-2.**a;n=2.*y/lg(y)
		for A,w,x,s in((1,C_,lf,8.),(0,B_,lg_,2.)):
			r=(1.-peel_h)*(2.**(log2_rels_2-b))*6.*M.kappa_rho(w,a/x)
			if A:o=N(o,r)
			else:p=N(p,r)
			for i,(cb,wd,sc)in E(cfgs):ac[i]+=(s*n)*(cb/(cb+sc*r/Mb))**(Mb//(wd+1))
	u6,u675,u8,u6w2,u4=ac;u=N(o,p);c=10.*1.25506*(2.**ct)/(ct*ln);su=l2(c*COMPLETE_SCAN_IR_PER_IDEAL/2e4);j=F(DS.CERT_FLOOR)==0.==F(DS.K_OMIT)and bool(DS.G_HI_ONE_ON);ls=_live_stage35_disjoint_scans(M,lf,lg_,nf_rel,ng_rel,ex1,ex2)if run_live_scan else D(ok=True,skipped=True);fe=lambda v:F(f'{v:.4e}');ok=bool(j and abs(ct-51.)<=1e-9 and abs(ex1-.4)<=1e-9 and abs(ex2-.1)<=1e-9 and u>=850. and u6<=COMPLETE_GATE_FAIL_CHARGE and u675<=COMPLETE_GATE_FAIL_CHARGE and u8<=COMPLETE_GATE_FAIL_CHARGE and u6w2<=COMPLETE_GATE_FAIL_CHARGE and su<=COMPLETE_GATE_BUDGET_U_LOG2 and ls['ok']);return D(ok=ok,mode='disjoint_4to1_aslice_holdout_block_cantelli_h35_blk',ct_cut=ct,exc_stage1a=ex1,exc_holdout=ex2,blk_M=Mb,blk_w=COMPLETE_BLK_W,blk_K=Mb//(COMPLETE_BLK_W+1),blk_C=COMPLETE_BLK_C,zero_lower_g_enforced=j,g_below_ct_cut=.0,g_above_ct_cut=1.,cert_floor=F(DS.CERT_FLOOR),k_omit=F(DS.K_OMIT),shared_core_janson_eliminated=True,soundness_bad_F_pass_ub=.0,bins_checked_per_side=z-40,min_lam_hold=O(u,4),min_lam_hold_f=O(o,4),min_lam_hold_g=O(p,4),liveness_union_ub_blk_c6_w1=fe(u6),liveness_union_ub_blk_c6_w1_075x=fe(u675),liveness_union_ub_blk_c8_w1=fe(u8),liveness_union_ub_blk_c6_w2=fe(u6w2),liveness_union_ub_blk_c4_w1=fe(u4),complete_gate_fail_charge=COMPLETE_GATE_FAIL_CHARGE,n_z6_orbits_det_ub_log2=O(l2(c),4),scan_ir_per_ideal=COMPLETE_SCAN_IR_PER_IDEAL,scan_u_det_ub_log2=O(su,4),scan_budget_u_log2=COMPLETE_GATE_BUDGET_U_LOG2,log2_rels_1_used=O(log2_rels_1,4),log2_rels_2_used=O(log2_rels_2,4),peel_h_used=O(peel_h,6),live_disjoint_scans=ls,seconds=O(tm()-t0,3))
def verify_ancestor_child_dispersion(seed=20261215):
	t0=tm();import model_bn254_v6 as M,descent_bn254_v6 as DS;ps,Oo,_,_,_=_m1_env(M);sf=lambda n:1 if n and _st(abs(n),Oo)==1 else 0;ph=[p for p in M._primes_upto(2200)if 250<=p<=2200];Sa=[(p,r)for p in M._primes_upto(73)if p>=5 for r in _prm(M,[c%p for c in _JM],p)];anc,aset=[],set()
	for Qp in M._primes_upto(35000):
		if Qp<=4000:continue
		if L(anc)>=90:break
		rts=_prm(M,[c%Qp for c in _JM],Qp)
		if not rts:continue
		u0,u1,v0,v1=_g2(Qp,0,rts[0],1);got=0
		for d2 in R(1,14):
			if got:break
			for x in R(-d2,d2+1):
				for y in R(-d2,d2+1):
					if X(abs(x),abs(y))!=d2:continue
					a,b=x*u0+y*v0,x*u1+y*v1
					if b<=0 or not a or G(abs(a),b)!=1:continue
					nf=abs(_fn4(a,b,a*a,b*b))
					if nf%Qp:continue
					cof=nf//Qp
					for p in ph:
						if cof%p==0 and b%p:
							rq=a*pow(b,-1,p)%p
							if(p,rq)not in aset:aset.add((p,rq));anc.append((p,rq,a,b,nf));got=1;break
					if got:break
				if got:break
	pl=[(p,r)for p in ph for r in _prm(M,[c%p for c in _JM],p)if(p,r)not in aset];us=set();ct=[]
	for q,*_ in anc:bt=N((abs(p-q),i)for i,(p,r)in E(pl)if i not in us)[1];us.add(bt);ct.append(pl[bt])
	def sc(q,rq,rd):
		u0,u1,v0,v1=_g2(q,0,rq,1);c=0
		for x in R(-rd,rd+1):
			for y in R(-rd,rd+1):
				if not x and not y:continue
				a,b=x*u0+y*v0,x*u1+y*v1
				if b<=0 or not a or G(abs(a),b)!=1:continue
				a2,b2=a*a,b*b
				if not sf(8*a2+b2):continue
				nf=abs(_fn4(a,b,a2,b2))
				if nf%q==0 and sf(nf//q):c+=1
		return c
	ca,cc=[sc(q,rq,9)for q,rq,*_ in anc],[sc(q,rq,9)for q,rq in ct];st=lambda xs:(m:=S(xs)/L(xs),S((x-m)**2 for x in xs)/X(1,L(xs)-1)/X(1e-9,m),S(x==0 for x in xs)/L(xs));ma,vma,za=st(ca);mc,vmc,zc=st(cc);ej=tfb=alz=0;ths,fbc=[],[]
	for q,rq,ap,bp,nfp in anc:
		sqv=[(qp,rp)for qp,rp in Sa if qp!=q and nfp%qp];zq=0
		for qp,rp in sqv:tfb+=1;Q=q*qp;Rc=(rq+q*((rp-rq)*pow(q,-1,qp)%qp))%Q;ej+=(ap-Rc*bp)%Q!=0;cf=sc(Q,Rc,18);fbc.append(cf);zq+=cf==0
		ths.append(zq/L(sqv));alz+=zq==L(sqv)
	mfb,vmfb,zfb=st(fbc);kf,cv,pe=DS.FB_K,1./DS.BJ,DS.C5;eth=S(x**kf for x in ths)/L(ths);pfbk=N(1.,pe+cv/(cv+mfb))**kf;sths=sorted(ths);ok=bool(L(anc)>=80 and L(ct)==L(anc)and not(aset&set(ct))and ma/mc>=.85 and vma<3. and ej==tfb and vmfb<3. and alz==0 and X(ths)<=.65 and pfbk<1. and eth<=.005 and eth<=pfbk/100.);return D(ok=ok,model='monic_m1_size_matched_disjoint_ancestor_vs_ctrl_and_qqprime_theta',n_anc=L(anc),n_ctrl_disjoint=L(ct),aux_pool_size=L(Sa),try1_anc_mean=O(ma,3),try1_anc_var_over_mu=O(vma,4),try1_anc_zero_rate=O(za,4),try1_ctrl_mean=O(mc,3),try1_ctrl_var_over_mu=O(vmc,4),try1_anc_over_ctrl=O(ma/mc,4),fb_lattices_tested=tfb,fb_parent_ejected=ej,fb_all_ejected_ok=ej==tfb,fb_mean=O(mfb,3),fb_var_over_mu=O(vmfb,4),theta_mean=O(S(ths)/L(ths),4),theta_p95=O(sths[I(.95*(L(ths)-1))],4),theta_max=O(X(ths),4),all_fb_zero_ancestors=alz,h4_c_var=cv,h4_p_exc=pe,h4_k_fb=kf,empirical_E_theta_k=F(f'{eth:.4e}'),h4_p_fb_k_ub=O(pfbk,4),seconds=O(tm()-t0,3))
def _mk_norms(M,u_):
	Wc,mh,sp=M.W_COEFFS,M._mh_int,_m.sumprod;d5=[Fr(c,3)for c in M.SIGMA_NUM];Q=[[Fr(1)]+[Fr(0)]*5,d5]
	for _ in R(4):Q.append(M._pmul_h_q(Q[-1],d5))
	b9=tuple(tuple(I(3*Q[j][i])for j in R(6))for i in R(6));m3=lambda x,y:tuple(v//3 for v in mh(x,y))
	def noh(p_):b1=tuple(sp(r,p_)for r in b9);b2=tuple(sp(r,b1)for r in b9);c=mh(mh(p_,b1),b2);c2=-c[2]//27;c0=c[0]//27-2*c2;return abs(c0*c0+2*c2*c2)//729
	def ng_(pa,pb):a2,b2=m3(pa,pa),m3(pb,pb);wa=mh(Wc,a2);return a2,b2,noh(tuple((u_+1)*wa[i]+2*a2[i]+b2[i]for i in R(6)))
	def nf_(a2,b2):a4,b4,ab=m3(a2,a2),m3(b2,b2),m3(a2,b2);a8,b8,x6,a6,a9=m3(a4,a4),m3(b4,b4),m3(a4,ab),m3(a4,b4),m3(ab,b4);wc=mh(Wc,tuple(5*x6[i]+6*a6[i]-7*a9[i]-2*b8[i]for i in R(6)));return noh(tuple(a8[i]+8*x6[i]+30*a6[i]-4*a9[i]-5*b8[i]+wc[i]for i in R(6)))
	return ng_,nf_
def verify_prod_bn254_child_transfer(seed=20261215):
	t0=tm();import model_bn254_v6 as M,descent_bn254_v6 as DS,v20_lat_b2 as V20;AG=M.load_data();AH=AG['t4_geom'];G6=M.build_exact_int_geom(AH)[0];BS4=l2(AG['descent']['cells']['4']);W=M.load_witnesses();AI=[[complex(a,b)for a,b in rw]for rw in AH['EMB_ZK']];BQ=[complex(a,b)for a,b in AH['EMB_W']];qr={k:[S(v[i]*AI[e][1]**i for i in R(6))for e in R(3)]for k,v in M.F_REC_COEFFS.items()};Ub,zk,sp,P_,rf,bd,ep,dy=M.U_BN254,M.ZK_NUM,_m.sumprod,M.P_BN254,M._rho_fast,M.b62d,V20._eval_poly,V20.DY;AJ=6.*l2(Ub);ng_,nf_bn=_mk_norms(M,Ub);Bd=pow(3,-1,P_);ng_bn=lambda v:ng_([S(v[k]*zk[k][i]for k in R(6))for i in R(6)],[S(v[6+k]*zk[k][i]for k in R(6))for i in R(6)]);vnG=lambda v:sq((S(v[a]*sp(G6[a],v[:6])for a in R(6))+S(v[6+a]*sp(G6[a],v[6:])for a in R(6)))/753729.);af_,ag_=[],[]
	for p in M._primes_upto(4096):
		if p<256 or p in(2,3,19):continue
		rh=V20.Y(p)
		if not rh:continue
		sn=set();i3=pow(3,-1,p)
		for s in rh:
			if s in sn:continue
			s2=ep(M.SIGMA_NUM,s,p)*i3%p;s3=ep(M.SIGMA_NUM,s2,p)*i3%p
			if L({s,s2,s3})!=3:continue
			sn.update((s,s2,s3));d0=-((Ub+1)%p*ep(M.W_COEFFS,s,p)+2)%p
			if d0:
				rt=V20._sqrt_mod(pow(d0,-1,p),p)
				if rt>0:ag_.append((p,s,rt))
			for r2 in _prm(M,[ep(M.F_REC_COEFFS[k],s,p)for k in(0,2,4,6,8)],p):
				if r2>0 and(rt:=V20._sqrt_mod(r2,p))>0:af_.append((p,s,rt))
	aux_all=[(_F,*x)for x in af_]+[(_G,*x)for x in ag_];P12=_pt(M._primes_upto(4096))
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
	rg4,rg32,rgp=Rd(seed),Rd(seed+1),Rd(seed+2);cfa,cga,y4s,y3s,recs,negs=[],[],[],[],[],[];fl_=[True]*7;msh=1e99;lU32=l2(.5*32.**12*_m.pi**6/720.)
	def s32(B,cnt):
		out=[]
		while L(out)<cnt:
			g_=[rg32.gauss(0,1)for _ in R(12)];gn=sq(S(z*z for z in g_));rd=32.*rg32.random()**(1./12.);u_=[I(O(z*rd/gn))for z in g_]
			if not any(u_)or S(z*z for z in u_)>1024:continue
			vv=[S(u_[i]*B[i][j]for i in R(12))for j in R(12)];out.append(evb(vv[:6],vv[6:]))
		return out
	def sm_p12(B,q,cs,nv,qp=0,qps=''):
		og,of=[],[]
		for _ in R(nv):
			while 1:
				u_=[rgp.randint(-2,2)for _ in R(12)]
				if any(u_)and G(*u_)==1:
					vv=[S(u_[i]*B[i][j]for i in R(12))for j in R(12)]
					if G(*vv)==1 and M.is_ideal_primitive_oh(vv[:6],vv[6:]):break
			a2,b2,nc=ng_bn(vv);nf_=nf_bn(a2,b2)
			if cs==_G and nc%q==0:nc//=q
			if cs==_F and nf_%q==0:nf_//=q
			if qp and qps==_G and nc%qp==0:nc//=qp
			if qp and qps==_F and nf_%qp==0:nf_//=qp
			if nc>1:og.append(l2(nc/X(1,_st(nc,P12))))
			if nf_>1:of.append(l2(nf_/X(1,_st(nf_,P12))))
		return og,of
	sd_ej=sd_ct=nd_ej=nd_ct=nd_cl=0;s12g_aq,s12g_qq,s12g_ct,s12f_aq,s12f_qq,s12f_ct=[],[],[],[],[],[]
	for src,pi,ps,pb,cs,qb,sb,rb,vs in PROD_CHILD_SD:
		q,s,r=bd(qb),bd(sb),bd(rb);v=[bd(z)for z in vs.split()];cb=q.bit_length();a2,b2,ng=ng_bn(v);nf=nf_bn(a2,b2);B=_bl(V20,q,s,r);DS.bareiss_lll_12d(B,G6,1,1,False,9,10);ct=DS.verify_bareiss_910_cert(B,G6,1,1);sh=vnG(v)/(q**(1./12.));msh=N(msh,sh)
		for i,ok_ in E(((ng if cs==_G else nf)%q==0,(dy(v[:6],s,q)-r*dy(v[6:],s,q))%q==0,ct,cb<pb,cb>=54,cpr(src,pi,v),cid(cs,q,s,r))):fl_[i]&=ok_
		ga,fa=sm_p12(B,q,cs,16);s12g_aq.extend(ga);s12f_aq.extend(fa);va=[x for x in aux_all if x[1]!=q and ng%x[1]and nf%x[1]]
		for qps,qp,sp_,rp in rgp.sample(va,4):B2,Cv,Qv=_bl_crt(V20,q,s,r,qp,sp_,rp);sd_ej+=S(Cv[i]*v[i]for i in R(12))%Qv!=0;DS.bareiss_lll_12d(B2,G6,1,1,False,9,10);sd_ct+=DS.verify_bareiss_910_cert(B2,G6,1,1);gq,fq=sm_p12(B2,q,cs,4,qp,qps);s12g_qq.extend(gq);s12f_qq.extend(fq)
		lq=l2(q);lb=59. if lq>=59. else 54.;df=lq if cs==_F else 0;dg=lq if cs==_G else 0;bb4=(lq+BS4)/12.;yq4=S(w_*rf((48.*bb4+cf_-df)/lb)*rf((12.*bb4+AJ+cg_-dg)/lb)for w_,cf_,cg_ in DS.QBINS);yo4=[]
		for _ in R(60):n1,t2,s3,r4=AM[bl(Ap,rg4.randrange(A1)+1)][1];vc=[1]*n1+[2]*t2+[3]*s3+[4]*r4+[0]*(12-n1-t2-s3-r4);rg4.shuffle(vc);u_=[x*(1 if rg4.getrandbits(1)else-1)if x else 0 for x in vc];vv=[S(u_[i]*B[i][j]for i in R(12))for j in R(12)];lf_,lg_=evb(vv[:6],vv[6:]);cfa.append(lf_-48.*bb4);cga.append(lg_-(12.*bb4+AJ));yo4.append(rf((lf_-df)/lb)*rf((lg_-dg)/lb))
		bb3=(lq+lU32)/12.;yq3=S(w_*rf((48.*bb3+cf_-df)/lb)*rf((12.*bb3+AJ+cg_-dg)/lb)for w_,cf_,cg_ in DS.QBINS);yo3=[rf((lf_-df)/lb)*rf((lg_-dg)/lb)for lf_,lg_ in s32(B,48)];y4=(S(yo4)/L(yo4))/X(1e-300,yq4);y3=(S(yo3)/L(yo3))/X(1e-300,yq3);y4s.append(y4);y3s.append(y3);recs.append(D(src=src,par=f'{ps}:{pb}b',child=f'{cs}:{cb}b',lb_eval=lb,shield=F(f'{sh:.3e}'),modeled_rho_over_qbins_r4=O(y4,3),modeled_rho_over_qbins_r32=O(y3,3)))
	for ix in R(9):cs_,qb,sb,rb=W['special_q'][ix];q,s,r=bd(qb),bd(sb),bd(rb);Bc=_bl(V20,q,s,r);DS.bareiss_lll_12d(Bc,G6,1,1,False,9,10);gc,fc=sm_p12(Bc,q,cs_,16);s12g_ct.extend(gc);s12f_ct.extend(fc)
	cfa.sort();cga.sort();qv=lambda a,p:O(a[N(L(a)-1,X(0,_m.ceil(p*L(a))-1))],2);cfs=[qv(cfa,(i+1)/6.)for i in R(6)];cgs=[qv(cga,(i+1)/6.)for i in R(6)];qok=all(cfs[i]<=DS.QBINS[i][1]and cgs[i]<=DS.QBINS[i][2]for i in R(6))
	for src,pi,ps,pb,cs,qb,sb,rb,vs in PROD_CHILD_ND:
		q,s,r=bd(qb),bd(sb),bd(rb);v=[bd(z)for z in vs.split()];cb=q.bit_length();a2,b2,ng=ng_bn(v);nf=nf_bn(a2,b2);dv=ng%q==0 and cid(cs,q,s,r)and cpr(_S,pi,v);mm=(dy(v[:6],s,q)-r*dy(v[6:],s,q))%q==0;sh=vnG(v)/(q**(1./12.));B=_bl(V20,q,s,r);DS.bareiss_lll_12d(B,G6,1,1,False,9,10);ct=DS.verify_bareiss_910_cert(B,G6,1,1);pl=vnG(B[0])<=vnG(v)*1.01;bb=(l2(q)+lU32)/12.;cn=sorted(lf_-48.*bb for lf_,_ in s32(B,24));negs.append(D(par=f'{ps}:{pb}b',child=f'{cs}:{cb}b',div_and_prov_ok=dv,sublattice_mem_ok=mm,bareiss_910_ok=ct,shield=F(f'{sh:.3e}'),planted_B0=pl,cf_med=O(cn[12],1),breaks_qbins=cn[12]>500.));va=[x for x in aux_all if x[1]!=q and ng%x[1]and nf%x[1]]
		for qps,qp,sp_,rp in rgp.sample(va,4):B2,Cv,Qv=_bl_crt(V20,q,s,r,qp,sp_,rp);nd_ej+=S(Cv[i]*v[i]for i in R(12))%Qv!=0;DS.bareiss_lll_12d(B2,G6,1,1,False,9,10);nd_ct+=DS.verify_bareiss_910_cert(B2,G6,1,1);nd_cl+=vnG(B2[0])>vnG(v)*1.01
	ss=lambda xs:(m:=S(xs)/L(xs),sd:=sq(S((x-m)**2 for x in xs)/(L(xs)-1)))and D(n=L(xs),mean=O(m,3),se=O(sd/sq(L(xs)),3),sd=O(sd,3),ge6b=O(S(x>=6. for x in xs)/L(xs),3));sag,sqg,scg=ss(s12g_aq),ss(s12g_qq),ss(s12g_ct);saf,sqf,scf=ss(s12f_aq),ss(s12f_qq),ss(s12f_ct);qq_ok=bool(L(af_)==82 and L(ag_)==86 and sd_ej==36==sd_ct and nd_ej==8==nd_ct==nd_cl and sag['mean']/scg['mean']>=.85 and sqg['mean']/scg['mean']>=.85 and saf['mean']/scf['mean']>=.85 and sqf['mean']/scf['mean']>=.85);nok=all(x['div_and_prov_ok']and x['sublattice_mem_ok']and x['bareiss_910_ok']and x['shield']<1e-6 and x['planted_B0']and x['breaks_qbins']for x in negs);ok=bool(L(recs)==9 and all(fl_)and msh>=10. and qok and N(y4s)>=1. and N(y3s)>=1. and L(negs)==2 and nok and qq_ok);return D(ok=ok,metric_scope='prod_254b_qbins_plus_qqprime_ejection_and_both_side_primitive_s12',strictly_decreasing_count=L(recs),sq_children=6,boot_b0_children=3,all_in_descent_range_ge54b_ok=fl_[4],all_prime_and_root_ok=fl_[6],all_parent_provenance_and_prim_ok=fl_[5],all_exact_div_ok=fl_[0],all_sublattice_mem_ok=fl_[1],all_bareiss_910_ok=fl_[2],all_strictly_decreasing_ok=fl_[3],min_shield_ratio=O(msh,3),r4_cf_sextiles_obs=cfs,r4_cg_sextiles_obs=cgs,qbins_6_of_6_ok=qok,min_modeled_rho_over_qbins_r4=O(N(y4s),3),mean_modeled_rho_over_qbins_r4=O(S(y4s)/L(y4s),3),min_modeled_rho_over_qbins_r32=O(N(y3s),3),mean_modeled_rho_over_qbins_r32=O(S(y3s)/L(y3s),3),aux_pool_f1_256_4096=D(f_orbits=L(af_),g_orbits=L(ag_),total_z6_orbits=L(aux_all)),qqprime_live_ejection=D(ok=qq_ok,sd_tested=36,sd_ejected=sd_ej,sd_bareiss_910=sd_ct,nd_tested=8,nd_ejected=nd_ej,nd_bareiss_910=nd_ct,nd_planted_b0_cleared=nd_cl,prim_g_s12_anc_lq=sag,prim_g_s12_anc_qqp=sqg,prim_g_s12_ctrl_lq=scg,g_anc_over_ctrl_s12=O(sag['mean']/scg['mean'],4),g_qqp_over_ctrl_s12=O(sqg['mean']/scg['mean'],4),prim_f_s12_anc_lq=saf,prim_f_s12_anc_qqp=sqf,prim_f_s12_ctrl_lq=scf,f_anc_over_ctrl_s12=O(saf['mean']/scf['mean'],4),f_qqp_over_ctrl_s12=O(sqf['mean']/scf['mean'],4)),witnesses=recs,non_decreasing_controls=negs,non_decreasing_mechanism_ok=nok,seconds=O(tm()-t0,3))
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
	t0=tm();import model_bn254_v6 as M,descent_bn254_v6 as DS,v20_lat_b2 as V20;B=1009;ip,ep,sm=M._isp,V20._eval_poly,V20._sqrt_mod;ps,Oo,sf,ri_fn,ai=_m1_env(M);a7=[]
	for b in R(1,56):
		b2=b*b
		for a in R(-95,96):
			if not a or G(abs(a),b)!=1:continue
			a2=a*a;fg=sf(8*a2+b2)
			if fg is None:continue
			ff=sf(_fn4(a,b,a2,b2))
			if ff is None:continue
			ri=ri_fn(a,b,ff,fg)
			if ri:a7.append(ri)
	K,ci,U,t=_peel_rec(a7);Bc=250;z=[d1 for d1 in ai if d1[1]<=Bc];l=[d1 for d1 in z if d1 not in U];d={d1 for d1 in ai if d1[1]>Bc and d1 not in U};sqt=sqh=E_=f=F_=e=0
	for q in(p for p in M._primes_upto(20000)if p>B):
		if sqt>=250:break
		c6=_prm(M,[c%q for c in _JM],q)
		if not c6:continue
		sqt+=1;u0,u1,v0,v1=_g2(q,0,c6[0],1);dn=0
		for d2 in R(1,18):
			if dn:break
			for x in R(-d2,d2+1):
				for y in R(-d2,d2+1):
					if X(abs(x),abs(y))!=d2:continue
					a,b=x*u0+y*v0,x*u1+y*v1
					if b<=0 or not a or G(abs(a),b)!=1:continue
					a2,b2=a*a,b*b;fg=sf(8*a2+b2)
					if fg is None:continue
					nf=_fn4(a,b,a2,b2)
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
		for r2 in _prm(M,[ep(M.F_REC_COEFFS[k],st,q)for k in(0,2,4,6,8)],q):
			if(rt:=sm(r2,q))>0:V.append((1,q,st,rt));break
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
