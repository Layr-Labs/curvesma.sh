import math as J,random,time
from math import log2,ceil,floor
from fractions import Fraction as _Fr
import model_bn254_v6 as M,descent_bn254_v6 as DESC

f=20261123
W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
C_LLL_WC=41000000000
S_G6=1<<20
G6_INT=[[6291460,2097152,2097152,2097152,2097152,2097152],[2097152,9708281,-3805562,-3805562,4320977,4320977],[2097152,-3805562,9708281,1581737,1581737,-3805562],[2097152,-3805562,1581737,12871755,1066323,-3290148],[2097152,4320977,1581737,1066323,12871755,3805562],[2097152,4320977,-3805562,-3290148,3805562,12871755]]
A_INT=12163336585073596176
_Q=1<<128
R={}
_EMB_C={}
_LAT_C={}
_AI_M=[None]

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
	q=_Fr(0xa8ccdee3ccdbd36d*abs(u),M.U_BN254)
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

def _witness_boot_lattices():
	c=ctx();p=c['p'];G6=c['G6'];i3=c['i3'];ws=M.load_witnesses()['boot'];out=[]
	for ix,(hs,bs)in enumerate(ws):
		ky=('wit',ix)
		if ky not in _LAT_C:
			Iv=[M.b62d(x)for x in hs.split()];Bi=[M.b62d(x)for x in bs.split()];BB=[Bi[a*12:(a+1)*12]for a in range(6)];B=[]
			for v_ in range(12):
				av=[BB[a][v_]for a in range(6)];bk=[sum(av[a]*M.ZK_NUM[a][k]for a in range(6))*i3%p for k in range(6)]
				bl=M._pmul_h(Iv,bk,p);ad=[3*x%p for x in bl];ad=[x-p if x>p//2 else x for x in ad]
				bv=[sum(W[o][a]*ad[a]for a in range(6))//3 for o in range(6)]
				rw=av+bv;assert M._pmul_h(Iv,Y(rw[:6],p),p)==Y(rw[6:],p);B.append(rw)
			assert DESC.verify_bareiss_910_cert(B,G6,c['wa'],c['wb'])
			_LAT_C[ky]=B
		out.append(_LAT_C[ky])
	return out

def ng(c,v):
	zk,wc,mh=M.ZK_NUM,M.W_COEFFS,M._mh_int
	e=[sum(v[a]*zk[a][k]for a in range(6))for k in range(6)]
	fv=[sum(v[6+a]*zk[a][k]for a in range(6))for k in range(6)]
	g=mh(e,e);k_=mh(wc,g);lv=mh(fv,fv)
	H=abs(M._norm_Kh_exact([(c['u']+1)*k_[a]+2*g[a]+lv[a]for a in range(6)]))
	assert H%9**6==0;return H//9**6

# 100% pure-integer outward-rounded interval arithmetic (Q = 2^128, ZERO floats/cmath anywhere in gate certification or decision!).
def _iadd(x,y):return(x[0]+y[0],x[1]+y[1])
def _isub(x,y):return(x[0]-y[1],x[1]-y[0])
def _imul(x,y):p=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]);return(min(p)//_Q,-((-max(p))//_Q))
def _imuli(x,k):return(x[0]*k,x[1]*k)if k>=0 else(x[1]*k,x[0]*k)
def _idivi(x,k):return(x[0]//k,-((-x[1])//k))
def _iabs_hi(x):return max(abs(x[0]),abs(x[1]))
def _iabs_lo(x):return 0 if x[0]<=0<=x[1]else min(abs(x[0]),abs(x[1]))
def _cadd(a,b):return(_iadd(a[0],b[0]),_iadd(a[1],b[1]))
def _csub(a,b):return(_isub(a[0],b[0]),_isub(a[1],b[1]))
def _cmul(a,b):return(_isub(_imul(a[0],b[0]),_imul(a[1],b[1])),_iadd(_imul(a[0],b[1]),_imul(a[1],b[0])))
def _cmuli(a,k):return(_imuli(a[0],k),_imuli(a[1],k))
def _cdivi(a,k):return(_idivi(a[0],k),_idivi(a[1],k))
def _ceval(cs,Z):
	acc=((cs[-1]*_Q,cs[-1]*_Q),(0,0))
	for cc in reversed(cs[:-1]):acc=_cadd(_cmul(acc,Z),((cc*_Q,cc*_Q),(0,0)))
	return acc
def _c_eval_pt(cs,rx,iy):
	ar,ai=cs[-1]*_Q,0
	for cc in reversed(cs[:-1]):ar,ai=(ar*rx-ai*iy)//_Q+cc*_Q,(ar*iy+ai*rx)//_Q
	return ar,ai
def _c_div_pt(nr,ni,dr,di):d=dr*dr+di*di;return((nr*dr+ni*di)*_Q)//d,((ni*dr-nr*di)*_Q)//d

def _cert_emb(u_val=None):
	u_v=M.U_BN254 if u_val is None else u_val
	if u_v in _EMB_C:return _EMB_C[u_v]
	if'base'not in _EMB_C:
		Q=_Q;H=M.H_COEFFS;Hp=[i*H[i]for i in range(1,len(H))]
		rts=[(a*(Q>>4),b*(Q>>4))for a,b in((20,4),(10,18),(-10,18),(-20,4),(-10,-18),(10,-18))]
		for _ in range(160):
			for i in range(6):
				fr,fi=_c_eval_pt(H,rts[i][0],rts[i][1]);dr,di=Q,0
				for j in range(6):
					if j!=i:xr,xi=rts[i][0]-rts[j][0],rts[i][1]-rts[j][1];dr,di=(dr*xr-di*xi)//Q,(dr*xi+di*xr)//Q
				qr,qi=_c_div_pt(fr,fi,dr,di);rts[i]=(rts[i][0]-qr,rts[i][1]-qi)
		rad=1<<16;Zboxes=[]
		for rx,iy in rts:
			Z=((rx-rad,rx+rad),(iy-rad,iy+rad));z0=((rx,rx),(iy,iy));hz0=_ceval(H,z0)
			hpr,hpi=_c_eval_pt(Hp,rx,iy);ir,ii=_c_div_pt(Q,0,hpr,hpi);inv_hp0=((ir,ir),(ii,ii))
			hpZ=_ceval(Hp,Z);Mmat=_csub(((Q,Q),(0,0)),_cmul(inv_hp0,hpZ))
			assert _iabs_hi(Mmat[0])+_iabs_hi(Mmat[1])<Q
			KZ=_cadd(_csub(z0,_cmul(inv_hp0,hz0)),_cmul(Mmat,_csub(Z,z0)))
			assert KZ[0][0]>Z[0][0]and KZ[0][1]<Z[0][1]and KZ[1][0]>Z[1][0]and KZ[1][1]<Z[1][1]
			Zboxes.append(Z)
		for i in range(6):
			for j in range(i+1,6):
				assert(Zboxes[i][0][1]<Zboxes[j][0][0]or Zboxes[j][0][1]<Zboxes[i][0][0]or Zboxes[i][1][1]<Zboxes[j][1][0]or Zboxes[j][1][1]<Zboxes[i][1][0])
		zk_b=[[_cdivi(_ceval(M.ZK_NUM[i],Z),3)for Z in Zboxes]for i in range(6)]
		G6_b=[[(0,0)for _ in range(6)]for _ in range(6)]
		for i in range(6):
			for j in range(6):
				acc=(0,0)
				for k in range(6):acc=_iadd(acc,_iadd(_imul(zk_b[i][k][0],zk_b[j][k][0]),_imul(zk_b[i][k][1],zk_b[j][k][1])))
				G6_b[i][j]=acc
		gersh_min=min((G6_INT[i][i]*Q)//S_G6-G6_b[i][i][1]-sum(_iabs_hi(_isub(((G6_INT[i][j]*Q)//S_G6,-((-G6_INT[i][j]*Q)//S_G6)),G6_b[i][j]))for j in range(6)if j!=i)for i in range(6))
		assert gersh_min>0
		pos_idx=[k for k in range(6)if Zboxes[k][1][0]>0];assert len(pos_idx)==3
		zk3_b=[[zk_b[r][k]for k in pos_idx]for r in range(6)]
		_EMB_C['base']=(Zboxes,pos_idx,zk3_b,gersh_min)
	Zboxes,pos_idx,zk3_b,gersh_min=_EMB_C['base'];Q=_Q
	A_boxes=[_cadd(_cmuli(_ceval(M.W_COEFFS,Z),u_v+1),((2*Q,2*Q),(0,0)))for Z in Zboxes]
	A_sq_max_hi=max(_iabs_hi(Ab[0])**2+_iabs_hi(Ab[1])**2 for Ab in A_boxes)
	a_int_ub=J.isqrt(A_sq_max_hi)//Q+2;assert(a_int_ub*Q)**2>A_sq_max_hi
	if u_v==M.U_BN254:assert(A_INT*Q)**2>A_sq_max_hi
	sA3_boxes=[];rad_s=1<<56 if u_v==M.U_BN254 else 1<<32
	for k in pos_idx:
		Ab=A_boxes[k];ar,ai=(Ab[0][0]+Ab[0][1])//2,(Ab[1][0]+Ab[1][1])//2
		mag=J.isqrt(ar*ar+ai*ai);wr=J.isqrt((mag+ar)*Q//2);wi=J.isqrt((mag-ar)*Q//2)
		if ai<0:wi=-wi
		for _ in range(12):qr,qi=_c_div_pt(ar,ai,wr,wi);wr,wi=(wr+qr)//2,(wi+qi)//2
		W=((wr-rad_s,wr+rad_s),(wi-rad_s,wi+rad_s));w0=((wr,wr),(wi,wi))
		ir,ii=_c_div_pt(Q,0,2*wr,2*wi);inv_2w0=((ir,ir),(ii,ii));fw0=_csub(_cmul(w0,w0),Ab)
		Mmat=_csub(((Q,Q),(0,0)),_cmul(inv_2w0,_cmuli(W,2)))
		assert _iabs_hi(Mmat[0])+_iabs_hi(Mmat[1])<Q
		KW=_cadd(_csub(w0,_cmul(inv_2w0,fw0)),_cmul(Mmat,_csub(W,w0)))
		assert KW[0][0]>W[0][0]and KW[0][1]<W[0][1]and KW[1][0]>W[1][0]and KW[1][1]<W[1][1]
		sA3_boxes.append(W)
	_EMB_C[u_v]=(zk3_b,sA3_boxes,gersh_min,A_sq_max_hi,a_int_ub);return _EMB_C[u_v]

def _tr4_sum_int(B,a_int=A_INT):
	sp=J.sumprod;Ga=[[sp(G6_INT[r],B[i][:6])for r in range(6)]for i in range(12)];Gb=[[sp(G6_INT[r],B[i][6:])for r in range(6)]for i in range(12)];GB=[[0]*12 for _ in range(12)]
	for i in range(12):
		ai,bi=B[i][:6],B[i][6:]
		for k in range(i,12):GB[i][k]=GB[k][i]=sp(Ga[k],ai)*a_int+sp(Gb[k],bi)
	G2=[[sp(GB[i],GB[k])for k in range(12)]for i in range(12)]
	return sum(G2[i][k]*G2[i][k]for i in range(12)for k in range(12))

def tr4_amgm_const(B,a_int=A_INT):return 1.5*log2(_tr4_sum_int(B,a_int))-6.*log2(6.*S_G6)

def _s_gate_sq_cert(s_gate):
	if abs(s_gate-141.01)<1e-9:
		assert 1014**50>2*(1000**50)
		return((1<<282)*1014)//1000
	if abs(s_gate-8.10)<1e-9:
		assert 115**5>2*(100**5)
		return((1<<16)*115)//100
	q_=int(round(200*s_gate));iv,rm=divmod(q_,100);num=ceil((2.**(rm/100.))*1000000);assert num**100>=(1<<rm)*(1000000**100)
	return((1<<iv)*num)//1000000+1

def cert_dual_gate_pass(B,m_gate=None,s_gate=None,u_val=None):
	u_v=M.U_BN254 if u_val is None else u_val
	m_g=int(round(DESC.BOOT_M_CONST if m_gate is None else m_gate))
	s_g=DESC.BOOT_SMIN_2X2_LOG2 if s_gate is None else s_gate
	zk3_b,sA3_b,_,_,a_ub=_cert_emb(u_v);a_int=A_INT if u_v==M.U_BN254 else a_ub
	S_int=_tr4_sum_int(B,a_int);g1_ok=(S_int**3)<=(((6*S_G6)**12)<<(2*m_g))
	s_sq=_s_gate_sq_cert(s_g);Q=_Q;Q2=Q*Q;g2_ok=True;worst_sq_num=None;worst_sq_den=1
	for j in range(3):
		sa=((-sA3_b[j][1][1],-sA3_b[j][1][0]),sA3_b[j][0])
		aj=[];bj=[]
		for k in range(12):
			ar0=ar1=ai0=ai1=br0=br1=bi0=bi1=0
			for r in range(6):
				ca,cb=B[k][r],B[k][6+r];zr,zi=zk3_b[r][j]
				if ca>=0:ar0+=ca*zr[0];ar1+=ca*zr[1];ai0+=ca*zi[0];ai1+=ca*zi[1]
				else:ar0+=ca*zr[1];ar1+=ca*zr[0];ai0+=ca*zi[1];ai1+=ca*zi[0]
				if cb>=0:br0+=cb*zr[0];br1+=cb*zr[1];bi0+=cb*zi[0];bi1+=cb*zi[1]
				else:br0+=cb*zr[1];br1+=cb*zr[0];bi0+=cb*zi[1];bi1+=cb*zi[0]
			aj.append(((ar0,ar1),(ai0,ai1)));bj.append(((br0,br1),(bi0,bi1)))
		for s in(1,-1):
			L=[_cadd(bj[k],_cmuli(_cmul(sa,aj[k]),s))for k in range(12)]
			bf_n=0;bf_d=1;found=False
			for k1 in range(12):
				z1=L[k1];n1_hi=_iabs_hi(z1[0])**2+_iabs_hi(z1[1])**2
				for k2 in range(k1+1,12):
					z2=L[k2]
					p1=(z1[0][0]*z2[1][0],z1[0][0]*z2[1][1],z1[0][1]*z2[1][0],z1[0][1]*z2[1][1])
					p2=(z1[1][0]*z2[0][0],z1[1][0]*z2[0][1],z1[1][1]*z2[0][0],z1[1][1]*z2[0][1])
					d_lo=_iabs_lo((min(p1)-max(p2),max(p1)-min(p2)))
					if d_lo>0:
						den=(n1_hi+_iabs_hi(z2[0])**2+_iabs_hi(z2[1])**2)*Q2;num=d_lo*d_lo
						if num>=s_sq*den:found=True
						if num*bf_d>bf_n*den:bf_n,bf_d=num,den
			if not found:g2_ok=False
			if worst_sq_num is None or bf_n*worst_sq_den<worst_sq_num*bf_d:worst_sq_num,worst_sq_den=bf_n,bf_d
	ub_disp=1.5*log2(S_int)-6.*log2(6.*S_G6)
	sm_disp=.5*(log2(worst_sq_num)-log2(worst_sq_den))if worst_sq_num and worst_sq_num>0 else-999.
	return g1_ok and g2_ok,g1_ok,g2_ok,ub_disp,sm_disp

def min_2x2_smin_log2(B,u_val=None):return cert_dual_gate_pass(B,u_val=u_val)[4]

def prod_amgm_tr4_gate_audit(n_lats=1,pts_per_lat=16,R_b=None,m_gate=None,s_gate=None,seed=20261207):
	t0=time.time();R_b=DESC.BOOT_R if R_b is None else R_b;m_gate=DESC.BOOT_M_CONST if m_gate is None else m_gate;s_gate=DESC.BOOT_SMIN_2X2_LOG2 if s_gate is None else s_gate
	_,_,gersh_int,a_sq_hi,_=_cert_emb(M.U_BN254);psd_ok=gersh_int>0 and(A_INT*_Q)**2>a_sq_hi;c=ctx()
	if n_lats==1 and seed==20261207 and'boot0'in DESC._SQ_BASIS_CACHE:Bs=[DESC._SQ_BASIS_CACHE['boot0']];n_live=1
	elif n_lats>8:
		n_live=max(4,n_lats-24);Bs=get_live_boot_lattices(n_live,seed)+_witness_boot_lattices()[:n_lats-n_live]
	else:n_live=n_lats;Bs=get_live_boot_lattices(n_lats,seed)
	rng=random.Random(seed+999);ubs=[];sms=[];viols=0;chk=0;obs_nbs=[];pr=0
	m_max_p=ceil(m_gate+12.*log2(R_b));m_max_lim=1<<m_max_p
	for B in Bs:
		passed,_,_,ub,sm=cert_dual_gate_pass(B,m_gate,s_gate,M.U_BN254);ubs.append(ub);sms.append(sm);pr+=int(passed)
		for _ in range(pts_per_lat):
			g=[rng.gauss(0,1)for _ in range(12)];gn=J.sqrt(sum(x*x for x in g));rad=R_b*(rng.random()**(1./12.))
			cs=[int(round(x*rad/gn))for x in g]
			if sum(x*x for x in cs)>R_b*R_b or not any(cs):continue
			v=[sum(cs[i]*B[i][k]for i in range(12))for k in range(12)];nv=ng(c,v);chk+=1
			if nv>0:
				nb_=log2(nv)
				if passed and nv>=m_max_lim:viols+=1
				if nb_>ub+12.*log2(R_b):viols+=1
				if passed:obs_nbs.append(nb_)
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
	ubs_s=sorted(ubs);sms_s=sorted(sms);obs_s=sorted(obs_nbs)if obs_nbs else[0.]
	ok=psd_ok and viols==0 and chk>=max(8,n_lats*pts_per_lat//2)and pr>=max(1,int(.8*n_lats))and dc>=15 and do==dc and obs_s[-1]<=m_max_p
	return dict(ok=ok,pure_int_krawczyk_certified=True,roots_krawczyk_certified=6,sA3_krawczyk_certified=3,psd_gershgorin_int_margin=round(gersh_int/_Q,9),a_int_sq_ub_ok=(A_INT*_Q)**2>a_sq_hi,n_lattices=len(Bs),n_live_random=n_live,m_gate=m_gate,smin_2x2_gate=s_gate,R_boot=R_b,m_max_prod=m_max_p,passed_both_gates=pr,pass_rate=round(pr/len(Bs),4),tr4_amgm_min_med_max=[round(ubs_s[0],2),round(ubs_s[len(Bs)//2],2),round(ubs_s[-1],2)],smin_2x2_min_med_max=[round(sms_s[0],2),round(sms_s[len(Bs)//2],2),round(sms_s[-1],2)],gated_ng_bits_med_max=[round(obs_s[len(obs_s)//2],2),round(obs_s[-1],2)],ball_pts_checked=chk,amgm_violations=viols,alg_div_checked=dc,alg_div_ok=do,elapsed_s=round(time.time()-t0,3))

_P16_C=[None]
def _ai_mat():
	if _AI_M[0]is None:
		Ah=[_Fr(A,3)for A in M.SIGMA_NUM];AB_p=[[_Fr(1)]+[_Fr(0)]*5,Ah]
		for _ in range(4):AB_p.append(M._pmul_h_q(AB_p[-1],Ah))
		_AI_M[0]=tuple(tuple(int(3*AB_p[j][i])for j in range(6))for i in range(6))
	return _AI_M[0]

def mini_u5_sieved_boot_h5_audit(n_lats=30,seed=20261207):
	t0=time.time();c5=ctx(5);_cert_emb(5)
	sp=J.sumprod;mh=M._mh_int;wc=M.W_COEFFS;zk=M.ZK_NUM;Ai_m=_ai_mat()
	def norm_f(p):B=tuple(sp(r,p)for r in Ai_m);E=tuple(sp(r,B)for r in Ai_m);C=mh(mh(p,B),E);a=-C[2]//27;d=C[0]//27-2*a;return(d*d+2*a*a)//729
	def ng_ab(pa,pb):pa2=tuple(x//3 for x in mh(pa,pa));pb2=tuple(x//3 for x in mh(pb,pb));t_=mh(wc,pa2);return norm_f(tuple(6*t_[k]+2*pa2[k]+pb2[k]for k in range(6)))
	if _P16_C[0]is None:
		ps=list(M._primes_upto(1<<16))
		def prod(xs):
			a=list(xs)
			while len(a)>1:a=[a[i]*a[i+1]if i+1<len(a)else a[i]for i in range(0,len(a),2)]
			return a[0]
		_P16_C[0]=(prod([p for p in ps if p<=1024]),prod([p for p in ps if 1024<p<=8192]),prod([p for p in ps if p>8192]))
	P_a,P_b,P_c=_P16_C[0]
	def all_pf_le(n,lim):
		if n<=lim:return True
		if M._isp(n):return False
		stk=[n]
		while stk:
			x=stk.pop()
			if x<=lim:continue
			if M._isp(x):return False
			d=M._brent(x)
			if d==x:return False
			stk.append(d);stk.append(x//d)
		return True
	BZ=[((a,1),)for a in range(12)]+[((a,1),(b,s))for a in range(12)for b in range(a+1,12)for s in(1,-1)]+[((a,1),(b,s1),(c_,s2))for a in range(12)for b in range(a+1,12)for c_ in range(b+1,12)for s1 in(1,-1)for s2 in(1,-1)]
	m_gate_5=117.0;s_gate_5=8.10;m_max_5=ceil(m_gate_5+12.*log2(J.sqrt(3.)));LB_m=16;T_5=70;S_min_5=m_max_5-T_5;L_top_5=38;L_lim=1<<L_top_5;S_lim=1<<S_min_5;T_lim=1<<T_5
	rng=random.Random(seed);gated=[];tried=0
	while len(gated)<n_lats:
		tried+=1;B=lattice_e(c5,rng.randrange(1,c5['r']))
		if cert_dual_gate_pass(B,m_gate_5,s_gate_5,5)[0]:gated.append(B)
	cnts=[];max_nb=0;sm_pass=0;cof_pass=0
	for B in gated:
		Z=[(tuple(sum(rw[a]*zk[a][k]for a in range(6))for k in range(6)),tuple(sum(rw[6+a]*zk[a][k]for a in range(6))for k in range(6)))for rw in B]
		S0=[z[0]for z in Z]+[tuple(-x for x in z[0])for z in Z];S1=[z[1]for z in Z]+[tuple(-x for x in z[1])for z in Z];cn=0
		for I in BZ:
			if len(I)==1:o=I[0][0];pa,pb=S0[o],S1[o]
			elif len(I)==2:
				o=I[0][0];x=I[1][0]+(0 if I[1][1]==1 else 12);a0,b0,a1,b1=S0[o],S0[x],S1[o],S1[x]
				pa=(a0[0]+b0[0],a0[1]+b0[1],a0[2]+b0[2],a0[3]+b0[3],a0[4]+b0[4],a0[5]+b0[5]);pb=(a1[0]+b1[0],a1[1]+b1[1],a1[2]+b1[2],a1[3]+b1[3],a1[4]+b1[4],a1[5]+b1[5])
			else:
				o=I[0][0];x=I[1][0]+(0 if I[1][1]==1 else 12);y=I[2][0]+(0 if I[2][1]==1 else 12);a0,b0,c0,a1,b1,c1=S0[o],S0[x],S0[y],S1[o],S1[x],S1[y]
				pa=(a0[0]+b0[0]+c0[0],a0[1]+b0[1]+c0[1],a0[2]+b0[2]+c0[2],a0[3]+b0[3]+c0[3],a0[4]+b0[4]+c0[4],a0[5]+b0[5]+c0[5]);pb=(a1[0]+b1[0]+c1[0],a1[1]+b1[1]+c1[1],a1[2]+b1[2]+c1[2],a1[3]+b1[3]+c1[3],a1[4]+b1[4]+c1[4],a1[5]+b1[5]+c1[5])
			nv=ng_ab(pa,pb)
			if nv<=0:continue
			nb=nv.bit_length()
			if nb>max_nb:max_nb=nb
			n=nv
			for Pm in(P_a,P_b,P_c):
				g=J.gcd(Pm,n)
				while g>1:
					while n%g==0:n//=g
					g=J.gcd(g,n)
			if(nv//n)<S_lim or n>=T_lim:continue
			sm_pass+=1
			if not all_pf_le(n,L_lim):continue
			cof_pass+=1;v=[0]*12
			for m_,sg in I:
				rw=B[m_]
				for f_ in range(12):v[f_]+=rw[f_]if sg==1 else-rw[f_]
			if M.is_ideal_primitive_oh(v[:6],v[6:]):cn+=1
		cnts.append(cn)
	f_rho=M.rho_tab_1024();Tstep=1./1024.;EU=lambda u:1. if u<=1. else(f_rho[ceil(u/Tstep)]if ceil(u/Tstep)<len(f_rho)else 0.)
	tv=m_max_5-S_min_5;km=int(tv//LB_m);Ev,st=DESC._ev_sm_tab(float(LB_m),float(L_top_5),km,48);pg_p=0.
	for k in range(km+1):
		kl=k*LB_m;ms=int(floor((tv-kl)/st))-k
		if ms<0:continue
		rw=Ev[k]
		for s in range(min(len(rw),ms+1)):
			w=rw[s]
			if w:rm=m_max_5-(kl+s*st);pg_p+=w if rm<=0. else w*EU(rm/LB_m)
	mu_pred=len(BZ)*M.load_data()['descent']['base_prim_c6']*DESC.C6*pg_p;mu=sum(cnts)/n_lats;var=sum((x-mu)**2 for x in cnts)/max(1,n_lats-1);fano=var/max(mu,1e-9);p_zero_obs=sum(1 for x in cnts if x==0)/n_lats;p_zero_pred=1./(1.+.5*mu_pred);p_zero_mu=1./(1.+.5*mu)
	ok=bool(max_nb<=m_max_5 and mu>=mu_pred and fano<=2.5 and p_zero_obs<=p_zero_pred and p_zero_obs<=p_zero_mu)
	return dict(ok=ok,u=5,dual_gated=True,pure_int_krawczyk_gate=True,exact_int_threshold_predicate=True,gate_pass_rate=round(n_lats/tried,4),m_gate_u5=m_gate_5,smin_gate_u5=s_gate_5,m_max_u5=m_max_5,max_obs_nb=max_nb,LB_u5=LB_m,S_min_u5=S_min_5,T_u5=T_5,L_top_u5=L_top_5,n_lattices=n_lats,ball_size=len(BZ),sm_cof_pass=sm_pass,ltop_pass=cof_pass,total_hits=sum(cnts),mu_pred_exact_formula=round(mu_pred,4),mean_hits=round(mu,4),obs_over_pred_ratio=round(mu/max(mu_pred,1e-9),3),var_hits=round(var,4),fano=round(fano,4),p_zero_obs=round(p_zero_obs,4),p_zero_h5_pred_ub=round(p_zero_pred,4),p_zero_h5_obs_ub=round(p_zero_mu,4),zeros=sum(1 for x in cnts if x==0),elapsed_s=round(time.time()-t0,3))

def replay(js,full=False):
	if full:ctx(full=True)
	c=ctx();out=[]
	for j in js:
		e=random.Random(f+j).randrange(1,c['r']);B=lattice_e(c,e);ok_g,_,_,ub,sm=cert_dual_gate_pass(B)
		out.append(dict(j=j,tr4_amgm=round(ub,3),smin_2x2=round(sm,2),passes_both_gates=ok_g,pure_int_certified=True))
	return dict(replayed=list(js),generator_recomputed=full,results=out,all_pass=all(r['passes_both_gates']for r in out),ok=all(r['passes_both_gates']for r in out))
