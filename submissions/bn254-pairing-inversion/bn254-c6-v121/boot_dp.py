import cmath,math as J,random,time
from math import log2,ceil
import model_bn254_v6 as M,descent_bn254_v6 as DESC

f=20261123
W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
C_LLL_WC=41000000000
S_G6=1<<20
G6_INT=[[6291460,2097152,2097152,2097152,2097152,2097152],[2097152,9708281,-3805562,-3805562,4320977,4320977],[2097152,-3805562,9708281,1581737,1581737,-3805562],[2097152,-3805562,1581737,12871755,1066323,-3290148],[2097152,4320977,1581737,1066323,12871755,3805562],[2097152,4320977,-3805562,-3290148,3805562,12871755]]
A_INT=12163336585073596176
R={}
_EMB_C=[None]
_LAT_C={}

def ctx(u=None,full=False):
	u=M.U_BN254 if u is None else u
	if u in R and not full:return R[u]
	p=36*u**4+36*u**3+24*u**2+6*u+1;r=36*u**4+36*u**3+18*u**2+6*u+1
	pm,pi=M._pmul_h,M._pinv_h;wc=M.W_COEFFS
	jv=pi([-((u+1)*c+(2 if i==0 else 0))%p for i,c in enumerate(wc)],p)
	def mul2(x,y):return[(a+b)%p for a,b in zip(pm(x[0],y[0],p),pm(pm(x[1],y[1],p),jv,p))],[(a+b)%p for a,b in zip(pm(x[0],y[1],p),pm(x[1],y[0],p))]
	def inv2(x):c_=pi([(a-b)%p for a,b in zip(pm(x[0],x[0],p),pm(pm(x[1],x[1],p),jv,p))],p);return pm(x[0],c_,p),pm([-b%p for b in x[1]],c_,p)
	def pw2(x,e):
		a=[1,0,0,0,0,0],[0]*6
		for b in bin(e)[2:]:
			a=mul2(a,a)
			if b=='1':a=mul2(a,x)
		return a
	one=[1,0,0,0,0,0],[0]*6
	mk=lambda:pw2(mul2(([3,1,0,0,0,0],[p-1,p-2,0,0,0,0]),inv2(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(p**6+1)//r)
	gg=(list(P[0]),list(P[1]))if u==M.U_BN254 and not full else mk()
	assert gg!=one and pw2(gg,r)==one
	if full and u==M.U_BN254:assert gg==(list(P[0]),list(P[1]))
	G6=M.build_exact_int_geom(M.load_data()['t4_geom'])[0]
	from fractions import Fraction as F
	q=F(0xa8ccdee3ccdbd36d*abs(u),M.U_BN254)
	S=dict(u=u,p=p,r=r,pw=pw2,gg=gg,G6=G6,i3=pow(3,-1,p),ref=6*log2(p)+6*log2(abs(u)),wa=q.numerator,wb=q.denominator)
	if not full:R[u]=S
	return S

def Y(v,p):return[sum(v[a]*M.ZK_NUM[a][c]for a in range(6))*pow(3,-1,p)%p for c in range(6)]

def lattice_e(c,e):
	p=c['p'];pm,pi=M._pmul_h,M._pinv_h;zk=M.ZK_NUM;H=c['pw'](c['gg'],e);Iv=pm(H[1],pi(H[0],p),p)
	E=[[p if a==6+b else 0 for a in range(12)]for b in range(6)]
	for j in range(6):
		N_=pm(Iv,[a*c['i3']%p for a in zk[j]],p);D=[1 if a==j else 0 for a in range(6)]
		for o in range(6):fv=sum(W[o][a]*N_[a]for a in range(6))%p;D.append(fv-p if fv>p//2 else fv)
		E.append(D)
	DESC.bareiss_lll_12d(E,c['G6'],c['wa'],c['wb'],False,11,40,(9,10))
	for D in E:assert M._pmul_h(Iv,Y(D[:6],p),p)==Y(D[6:],p)
	return E

def get_live_boot_lattices(n_lats=1,seed=20261207):
	c=ctx();rng=random.Random(seed);out=[]
	for j in range(n_lats):
		e=rng.randrange(1,c['r']);ky=(seed,j)
		if ky not in _LAT_C:_LAT_C[ky]=lattice_e(c,e)
		out.append(_LAT_C[ky])
	return out

def ng(c,v):
	zk,wc,mh=M.ZK_NUM,M.W_COEFFS,M._mh_int
	e=[sum(v[a]*zk[a][k]for a in range(6))for k in range(6)]
	fv=[sum(v[6+a]*zk[a][k]for a in range(6))for k in range(6)]
	g=mh(e,e);k_=mh(wc,g);lv=mh(fv,fv)
	H=abs(M._norm_Kh_exact([(c['u']+1)*k_[a]+2*g[a]+lv[a]for a in range(6)]))
	assert H%9**6==0;return H//9**6

def _emb():
	if _EMB_C[0]is not None:return _EMB_C[0]
	ev=lambda cs,z:sum(c_*z**i for i,c_ in enumerate(cs))
	rts=[cmath.exp(2j*J.pi*(k+.17)/6)*1.3 for k in range(6)]
	for _ in range(60):
		for i in range(6):
			den=1.+0j
			for j in range(6):
				if j!=i:den*=rts[i]-rts[j]
			rts[i]-=ev(M.H_COEFFS,rts[i])/den
	assert all(abs(ev(M.H_COEFFS,z))<1e-12 for z in rts)
	assert min(abs(rts[i]-rts[j])for i in range(6)for j in range(i+1,6))>.5
	rts3=[z for z in rts if z.imag>0];assert len(rts3)==3
	zk=[[ev(M.ZK_NUM[i],z)/3. for z in rts]for i in range(6)]
	zk3=[[ev(M.ZK_NUM[i],z)/3. for z in rts3]for i in range(6)]
	sA3=[cmath.sqrt((M.U_BN254+1)*ev(M.W_COEFFS,z)+2)for z in rts3]
	assert all(abs(sA3[j]*sA3[j]-((M.U_BN254+1)*ev(M.W_COEFFS,rts3[j])+2))<1e-12*abs((M.U_BN254+1)*ev(M.W_COEFFS,rts3[j])+2)for j in range(3))
	G6r=[[sum((zk[i][k]*zk[j][k].conjugate()).real for k in range(6))for j in range(6)]for i in range(6)]
	mg=min((G6_INT[i][i]/S_G6-G6r[i][i])-sum(abs(G6_INT[i][j]/S_G6-G6r[i][j])for j in range(6)if j!=i)for i in range(6))
	amx=max(abs((M.U_BN254+1)*ev(M.W_COEFFS,z)+2)for z in rts)
	_EMB_C[0]=(rts3,zk3,sA3,mg,amx);return _EMB_C[0]

def tr4_amgm_const(B):
	GB=[[0]*12 for _ in range(12)]
	for i in range(12):
		ai,bi=B[i][:6],B[i][6:]
		for k in range(i,12):
			ak,bk=B[k][:6],B[k][6:]
			va=sum(ai[r]*G6_INT[r][s]*ak[s]for r in range(6)for s in range(6))*A_INT
			vb=sum(bi[r]*G6_INT[r][s]*bk[s]for r in range(6)for s in range(6))
			GB[i][k]=GB[k][i]=va+vb
	G2=[[sum(GB[i][m]*GB[m][k]for m in range(12))for k in range(12)]for i in range(12)]
	tr4=sum(G2[i][k]*G2[i][k]for i in range(12)for k in range(12))
	return 1.5*log2(tr4)-6.*log2(6.*S_G6)

def min_2x2_smin_log2(B):
	_,zk3,sA3,_,_=_emb();worst=1e9
	for j in range(3):
		sa=1j*sA3[j];aj=[sum(B[k][r]*zk3[r][j]for r in range(6))for k in range(12)];bj=[sum(B[k][6+r]*zk3[r][j]for r in range(6))for k in range(12)]
		for s in(1.,-1.):
			L=[bj[k]+s*sa*aj[k]for k in range(12)];bf=0.
			for k1 in range(12):
				z1=L[k1];n1=z1.real*z1.real+z1.imag*z1.imag
				for k2 in range(k1+1,12):
					z2=L[k2];n2=z2.real*z2.real+z2.imag*z2.imag
					det=abs(z1.real*z2.imag-z1.imag*z2.real);fr=J.sqrt(n1+n2)
					if fr>0. and det/fr>bf:bf=det/fr
			worst=min(worst,log2(bf)if bf>0. else-999.)
	return worst

def prod_amgm_tr4_gate_audit(n_lats=1,pts_per_lat=16,R_b=None,m_gate=None,s_gate=None,seed=20261207):
	t0=time.time();R_b=DESC.BOOT_R if R_b is None else R_b;m_gate=DESC.BOOT_M_CONST if m_gate is None else m_gate;s_gate=DESC.BOOT_SMIN_2X2_LOG2 if s_gate is None else s_gate
	_,_,_,mg,amx=_emb();psd_ok=mg>0. and A_INT>amx;c=ctx();Bs=[DESC._SQ_BASIS_CACHE['boot0']]if n_lats==1 and seed==20261207 and'boot0'in DESC._SQ_BASIS_CACHE else get_live_boot_lattices(n_lats,seed);rng=random.Random(seed+999);ubs=[];sms=[];viols=0;chk=0
	for B in Bs:
		ub=tr4_amgm_const(B);sm=min_2x2_smin_log2(B);ubs.append(ub);sms.append(sm)
		for _ in range(pts_per_lat):
			g=[rng.gauss(0,1)for _ in range(12)];gn=J.sqrt(sum(x*x for x in g));rad=R_b*(rng.random()**(1./12.))
			cs=[int(round(x*rad/gn))for x in g]
			if sum(x*x for x in cs)>R_b*R_b or not any(cs):continue
			v=[sum(cs[i]*B[i][k]for i in range(12))for k in range(12)];nv=ng(c,v);chk+=1
			if nv>0 and log2(nv)>ub+12.*log2(R_b):viols+=1
	B0=Bs[0];evp=lambda cs,x,p:sum(cc*pow(x,i,p)for i,cc in enumerate(cs))%p;dc=do=0
	for p in M._primes_upto(700):
		if p<=256:continue
		hr=[x for x in range(p)if evp(M.H_COEFFS,x,p)==0]
		if not hr:continue
		xh=hr[0];Qp=(-((M.U_BN254+1)*evp(M.W_COEFFS,xh,p)+2))%p
		if pow(Qp,(p-1)//2,p)!=1:continue
		ry=next(y for y in range(1,p)if y*y%p==Qp);i3=pow(3,-1,p);xp=[pow(xh,i,p)for i in range(6)]
		zv=[sum(M.ZK_NUM[i][k]*xp[k]for k in range(6))*i3%p for i in range(6)]
		c12=[(ry*sum(zv[i]*rw[i]for i in range(6))-sum(zv[i]*rw[6+i]for i in range(6)))%p for rw in B0]
		for _ in range(800):
			cs=[rng.randint(-3,3)for _ in range(12)]
			if sum(c12[i]*cs[i]for i in range(12))%p==0:
				v=[sum(cs[i]*B0[i][k]for i in range(12))for k in range(12)];dc+=1;do+=int(ng(c,v)%p==0)
				if dc>=15:break
		if dc>=15:break
	pr=sum(1 for u,s in zip(ubs,sms)if u<=m_gate and s>=s_gate);ubs_s=sorted(ubs);sms_s=sorted(sms)
	ok=psd_ok and viols==0 and chk>=max(8,n_lats*pts_per_lat//2)and pr>=max(1,int(.8*n_lats))and dc>=15 and do==dc
	return dict(ok=ok,psd_gershgorin_margin=round(mg,9),a_int_ub_ok=A_INT>amx,n_lattices=n_lats,m_gate=m_gate,smin_2x2_gate=s_gate,R_boot=R_b,passed_both_gates=pr,pass_rate=round(pr/n_lats,4),tr4_amgm_min_med_max=[round(ubs_s[0],2),round(ubs_s[n_lats//2],2),round(ubs_s[-1],2)],smin_2x2_min_med_max=[round(sms_s[0],2),round(sms_s[n_lats//2],2),round(sms_s[-1],2)],ball_pts_checked=chk,amgm_violations=viols,alg_div_checked=dc,alg_div_ok=do,elapsed_s=round(time.time()-t0,3))

_P17=[None]
def mini_u5_sieved_boot_h5_audit(n_lats=40,seed=20261207):
	t0=time.time();c5=ctx(5);rng=random.Random(seed)
	if _P17[0]is None:
		ch=list(M._primes_upto(1<<17))
		while len(ch)>1:ch=[ch[i]*ch[i+1]if i+1<len(ch)else ch[i]for i in range(0,len(ch),2)]
		_P17[0]=ch[0]
	P17=_P17[0];pts=[]
	for i in range(12):v=[0]*12;v[i]=1;pts.append(v)
	for i in range(12):
		for j in range(i+1,12):
			for s in(-1,1):v=[0]*12;v[i]=1;v[j]=s;pts.append(v)
	for i in range(12):
		for j in range(i+1,12):
			for k in range(j+1,12):
				for s1 in(-1,1):
					for s2 in(-1,1):v=[0]*12;v[i]=1;v[j]=s1;v[k]=s2;pts.append(v)
	cnts=[]
	for _ in range(n_lats):
		B=lattice_e(c5,rng.randrange(1,c5['r']));cn=0
		for cs in pts:
			v=[sum(cs[i]*B[i][k]for i in range(12))for k in range(12)];nv=ng(c5,v)
			if nv>0:
				g=J.gcd(P17,nv)
				while g>1:
					while nv%g==0:nv//=g
					g=J.gcd(g,nv)
				if nv.bit_length()<=33 and M.is_ideal_primitive_oh(v[:6],v[6:]):cn+=1
		cnts.append(cn)
	mu=sum(cnts)/n_lats;var=sum((x-mu)**2 for x in cnts)/max(1,n_lats-1);fano=var/max(mu,1e-9)
	p_obs=sum(1 for x in cnts if x>0)/n_lats;p_h5=(.5*mu)/(1.+.5*mu)
	return dict(ok=bool(mu>0 and p_obs>=p_h5 and fano<=2.5),u=5,n_lattices=n_lats,ball_size=len(pts),mean_hits=round(mu,4),var_hits=round(var,4),fano=round(fano,4),p_pos_obs=round(p_obs,4),p_pos_h5_lb=round(p_h5,4),zeros=sum(1 for x in cnts if x==0),elapsed_s=round(time.time()-t0,3))

def replay(js,full=False):
	if full:ctx(full=True)
	c=ctx();out=[]
	for j in js:
		e=random.Random(f+j).randrange(1,c['r']);B=lattice_e(c,e);ub=tr4_amgm_const(B);sm=min_2x2_smin_log2(B)
		out.append(dict(j=j,tr4_amgm=round(ub,3),smin_2x2=round(sm,2),passes_both_gates=ub<=DESC.BOOT_M_CONST and sm>=DESC.BOOT_SMIN_2X2_LOG2))
	return dict(replayed=list(js),generator_recomputed=full,results=out,all_pass=all(r['passes_both_gates']for r in out),ok=all(r['passes_both_gates']for r in out))
