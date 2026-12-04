import base64,json,lzma,math,random
from math import log2,floor,ceil,sqrt,log1p
from operator import sub as _osub,add as _oadd
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
SEED0=20261123
GEN_P=([0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69])
GATE_Q2_CAP=1<<84
L2_S_CAP,L2_SR_CAP,L2_UPD_CAP=26000,220000,52000
L2_B_LIMBS,L2_G_LIMBS,L2_R_LIMBS,L2_M_LIMBS,L2_Q_LIMBS=6,10,10,7,5
L2_STAGES=((1,2),(3,4),(99,100))
_OKF=[None];_CTX={};_P16=[None];_DP=[None]
def _pmulq(a,b,q):
	r=[0]*(len(a)+len(b)-1)
	for i,x in enumerate(a):
		if x:
			for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%q
	while len(r)>1 and r[-1]==0:r.pop()
	return r
def _pmodq(a,b,q):
	a=[x%q for x in a]
	while len(a)>1 and a[-1]==0:a.pop()
	db=len(b)-1;ib=pow(b[-1],-1,q)
	while len(a)-1>=db and any(a):
		c=a[-1]*ib%q;sh=len(a)-1-db
		for i in range(db+1):a[sh+i]=(a[sh+i]-c*b[i])%q
		while len(a)>1 and a[-1]==0:a.pop()
	return a
def _pgcdq(a,b,q):
	while any(b):a,b=b,_pmodq(a,b,q)
	if any(a):inv=pow(a[-1],-1,q);a=[x*inv%q for x in a]
	return a
def _proots(f,q):
	f=[x%q for x in f]
	while len(f)>1 and f[-1]==0:f.pop()
	inv=pow(f[-1],-1,q);f=[x*inv%q for x in f]
	roots=[];stk=[f];rng=random.Random(q)
	while stk:
		g=stk.pop();d=len(g)-1
		if d<=0:continue
		if d==1:roots.append((-g[0])%q);continue
		while True:
			r=[1];b=_pmodq([rng.randrange(q),1],g,q);e=(q-1)>>1
			while e:
				if e&1:r=_pmodq(_pmulq(r,b,q),g,q)
				b=_pmodq(_pmulq(b,b,q),g,q);e>>=1
			r[0]=(r[0]-1)%q;s=_pgcdq(g,r,q)
			if 1<=len(s)-1<d:
				rem=list(g);ds=len(s)-1;qu=[0]*(d-ds+1)
				for i in range(d-ds,-1,-1):
					c=rem[i+ds]%q;qu[i]=c
					for j in range(ds+1):rem[i+j]=(rem[i+j]-c*s[j])%q
				stk.append(s);stk.append(qu);break
	return sorted(roots)
def _okf():
	if _OKF[0] is None:
		raw=M.load_data()['okf48'];zf=raw['Z18'];gt=raw['G48'];crt_q=raw['crt']
		Z18=[[zf[(c*8+dx)*6:(c*8+dx+1)*6]for dx in range(8)]for c in range(48)]
		Z18_T=[[Z18[c][idx//6][idx%6]for c in range(48)]for idx in range(48)]
		G48=[[gt[i][j-i]if j>=i else gt[j][i-j]for j in range(48)]for i in range(48)]
		crt_m=math.prod(crt_q);crt_m4=math.prod(crt_q[:4])
		crt_c=[(crt_m//q)*pow(crt_m//q,-1,q)for q in crt_q];crt_i18=[pow(18,-48,q)for q in crt_q]
		crt_c4=[(crt_m4//q)*pow(crt_m4//q,-1,q)for q in crt_q[:4]]
		yp_all=[];xp_all=[]
		for q in crt_q:
			ys=_proots(M.H_COEFFS,q);assert len(ys)==6
			yp=[];xp=[]
			for ym in ys:
				assert sum(M.H_COEFFS[d]*pow(ym,d,q)for d in range(7))%q==0
				wm=sum(M.W_COEFFS[d]*pow(ym,d,q)for d in range(6))%q
				xs=_proots([(-5-2*wm)%q,0,(-4-7*wm)%q,0,(30+6*wm)%q,0,(8+5*wm)%q,0,1],q)
				assert len(xs)==8
				yp.append([pow(ym,d,q)for d in range(6)])
				xp.append([[pow(xm,d,q)for d in range(8)]for xm in xs])
			yp_all.append(yp);xp_all.append(xp)
		_OKF[0]=dict(Z18=Z18,Z18_T=Z18_T,G48=G48,bad3=raw['bad3'],crt_q=crt_q,crt_m=crt_m,crt_half=crt_m//2,crt_c=crt_c,crt_i18=crt_i18,crt_m4=crt_m4,crt_half4=crt_m4//2,crt_c4=crt_c4,yp=yp_all,xp=xp_all)
	return _OKF[0]
def _p16_prod():
	if _P16[0] is None:
		arr=list(M._primes_upto(1<<16))
		while len(arr)>1:arr=[arr[i]*arr[i+1]if i+1<len(arr)else arr[i]for i in range(0,len(arr),2)]
		_P16[0]=arr[0]
	return _P16[0]
def ctx(u=None,full=False):
	u=M.U_BN254 if u is None else u
	if u in _CTX and not full:return _CTX[u]
	p=36*u**4+36*u**3+24*u**2+6*u+1;r=36*u**4+36*u**3+18*u**2+6*u+1
	pmul,pinv=M._pmul_h,M._pinv_h
	J_mod=pinv([-((u+1)*j+(2 if i==0 else 0))%p for i,j in enumerate(M.W_COEFFS)],p)
	def gt_mul(x,y):return([(a+b)%p for a,b in zip(pmul(x[0],y[0],p),pmul(pmul(x[1],y[1],p),J_mod,p))],[(a+b)%p for a,b in zip(pmul(x[0],y[1],p),pmul(x[1],y[0],p))])
	def gt_inv(x):
		den=pinv([(a-b)%p for a,b in zip(pmul(x[0],x[0],p),pmul(pmul(x[1],x[1],p),J_mod,p))],p)
		return pmul(x[0],den,p),pmul([-a%p for a in x[1]],den,p)
	def gt_pow(x,e):
		res=([1,0,0,0,0,0],[0]*6)
		for bit in bin(e)[2:]:
			res=gt_mul(res,res)
			if bit=='1':res=gt_mul(res,x)
		return res
	one=([1,0,0,0,0,0],[0]*6)
	gen_fn=lambda:gt_pow(gt_mul(([3,1,0,0,0,0],[p-1,p-2,0,0,0,0]),gt_inv(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(p**6+1)//r)
	gg=(list(GEN_P[0]),list(GEN_P[1]))if u==M.U_BN254 and not full else gen_fn()
	assert gg!=one and gt_pow(gg,r)==one
	if full and u==M.U_BN254:assert gg==(list(GEN_P[0]),list(GEN_P[1]))
	okf=_okf();Z18=okf['Z18']
	J_pows=[[1,0,0,0,0,0],J_mod,pmul(J_mod,J_mod,p),pmul(pmul(J_mod,J_mod,p),J_mod,p)]
	inv18=pow(18,-1,p);A_bas,B_bas=[],[]
	for c_i in range(48):
		am=[0]*6;bm=[0]*6
		for dx in range(8):
			term=pmul([x*inv18%p for x in Z18[c_i][dx]],J_pows[dx//2],p)
			if dx%2==0:am=[(am[i]+term[i])%p for i in range(6)]
			else:bm=[(bm[i]+term[i])%p for i in range(6)]
		A_bas.append(am);B_bas.append(bm)
	out=dict(u=u,p=p,r=r,pw=gt_pow,gg=gg,A_bas=A_bas,B_bas=B_bas,ref=6.0*log2(p))
	if not full:_CTX[u]=out
	return out
def l2_int_48d(B,G_mat=None,stages=L2_STAGES,prec=96,s_cap=L2_S_CAP,sr_cap=L2_SR_CAP,upd_cap=L2_UPD_CAP,b_bits=L2_B_LIMBS*64,g_bits=L2_G_LIMBS*64,r_bits=L2_R_LIMBS*64,m_bits=L2_M_LIMBS*64,q_bits=L2_Q_LIMBS*64,ret_stats=False):
	if G_mat is None:G_mat=_okf()['G48']
	d=len(B);sp=math.sumprod;tot_sw=tot_sr=tot_upd=0;cap_hit=False
	BL,GL,RL,ML,QL=1<<b_bits,1<<g_bits,1<<r_bits,1<<m_bits,1<<q_bits
	nBL,nGL,nRL,nML,nQL=-BL,-GL,-RL,-ML,-QL
	_ab=lambda:([],dict(sw=tot_sw,sr=tot_sr,upd=tot_upd,cap_hit=True))if ret_stats else[]
	if any(max(row)>=BL or min(row)<=nBL for row in B):return _ab()
	BG=[[sp(B[i],row)for row in G_mat]for i in range(d)]
	G=[[sp(BG[i],B[j])for j in range(d)]for i in range(d)]
	if any(max(row)>=GL or min(row)<=nGL for row in G):return _ab()
	S=1<<prec;half_S=1<<(prec-1)
	r=[[0]*d for _ in range(d)];mu=[[0]*d for _ in range(d)]
	def upd(k):
		nonlocal tot_upd,cap_hit
		if tot_upd>=upd_cap:cap_hit=True;return False
		tot_upd+=1;Gk=G[k];rk=r[k];muk=mu[k]
		for j in range(k):
			acc=(Gk[j]<<48)-(sp(mu[j][:j],rk[:j])>>prec if j else 0)
			if acc>=RL or acc<=nRL:cap_hit=True;return False
			rk[j]=acc;rjj=r[j][j];m=(acc<<prec)//rjj if rjj>0 else 0
			if m>=ML or m<=nML:cap_hit=True;return False
			muk[j]=m
		acc=(Gk[k]<<48)-(sp(muk[:k],rk[:k])>>prec if k else 0)
		if acc>=RL or acc<=nRL:cap_hit=True;return False
		rk[k]=acc if acc>0 else 1
		return True
	if not upd(0):return([],dict(sw=0,sr=0,upd=tot_upd,cap_hit=True))if ret_stats else[]
	valid=1
	for dnum,dden in stages:
		k=1
		while k<d:
			while valid<=k:
				if not upd(valid):break
				valid+=1
			if cap_hit:break
			while True:
				muk=mu[k];Bk=B[k];Gk=G[k];big_q=False;changed=False
				for j in range(k-1,-1,-1):
					m_kj=muk[j]
					if m_kj>half_S or m_kj<-half_S:
						q=(m_kj+half_S)>>prec if m_kj>0 else-((-m_kj+half_S)>>prec)
						if not q:continue
						if tot_sr>=sr_cap or q>=QL or q<=nQL:cap_hit=True;break
						changed=True;tot_sr+=1
						if q>16 or q<-16:big_q=True
						Bj=B[j];Gj=G[j];g_kk=Gk[k];g_kj=Gk[j];g_jj=Gj[j]
						if q==1:
							Bk[:]=map(_osub,Bk,Bj);Gk[:]=map(_osub,Gk,Gj);Gk[k]=g_kk-2*g_kj+g_jj
							if j:muk[:j]=map(_osub,muk[:j],mu[j][:j])
							muk[j]-=S
						elif q==-1:
							Bk[:]=map(_oadd,Bk,Bj);Gk[:]=map(_oadd,Gk,Gj);Gk[k]=g_kk+2*g_kj+g_jj
							if j:muk[:j]=map(_oadd,muk[:j],mu[j][:j])
							muk[j]+=S
						else:
							Bk[:]=[a-q*b for a,b in zip(Bk,Bj)];Gk[:]=[a-q*b for a,b in zip(Gk,Gj)]
							Gk[k]=g_kk-2*q*g_kj+q*q*g_jj
							if j:muk[:j]=[a-q*b for a,b in zip(muk[:j],mu[j][:j])]
							muk[j]-=q<<prec
						if max(Bk)>=BL or min(Bk)<=nBL or max(Gk)>=GL or min(Gk)<=nGL or(k and(max(muk[:k])>=ML or min(muk[:k])<=nML)):
							cap_hit=True;break
				if cap_hit:break
				if changed:
					for m in range(d):G[m][k]=Gk[m]
				if big_q:
					if not upd(k):break
				else:
					if changed and k+1<valid:valid=k+1
					break
			if cap_hit:break
			r_prev=r[k-1][k-1];r_cur=r[k][k];m_prev=mu[k][k-1]
			if dden*(r_cur+((m_prev*m_prev*r_prev)>>(2*prec)))<dnum*r_prev:
				if tot_sw>=s_cap:cap_hit=True;break
				B[k-1],B[k]=B[k],B[k-1];G[k-1],G[k]=G[k],G[k-1]
				for m in range(d):Gm=G[m];Gm[k-1],Gm[k]=Gm[k],Gm[k-1]
				valid=k-1;k=k-1 if k>1 else 1;tot_sw+=1
			else:k+=1
		if cap_hit:break
	B_out=[]if cap_hit else B
	return(B_out,dict(sw=tot_sw,sr=tot_sr,upd=tot_upd,cap_hit=cap_hit))if ret_stats else B_out
def verify_l2_48d_wc_bound():
	c_add=lambda n:4*n+2;c_mul=lambda x,y:8*x*y+4*(x+y)+4;c_div=lambda x,y:max(1,x-y+1)*(12*y+14)+4*(x+y)+8
	LB,LG,LR,LM,LQ=L2_B_LIMBS,L2_G_LIMBS,L2_R_LIMBS,L2_M_LIMBS,L2_Q_LIMBS;D=48
	setup_ir=512*100000+6*D*6*c_mul(4,4)*4+D**3*(c_mul(4,1)+c_add(5))+D**3*(c_mul(5,4)+c_add(9))+144*(D*D*(c_mul(1,1)+c_add(2))+30*D*100+50000)
	div_wc=max(c_div(LR+2,y)for y in range(1,LR+1))
	upd_ir=(D*(D-1)//2+D-1)*(c_mul(LM,LR)+c_add(LM+LR+1))+D*(2*c_add(LM+LR+1)+c_add(LR))+(D-1)*(div_wc+c_add(LM))
	sr_ir=c_add(LM)+D*(c_mul(LQ,LB)+2*c_add(LQ+LB))+D*(c_mul(LQ,LG)+2*c_add(LQ+LG))+c_mul(LQ,LQ)+c_mul(2*LQ,LG)+c_mul(LQ,LG)+3*c_add(2*LQ+LG)+(D-1)*(c_mul(LQ,LM)+2*c_add(LQ+LM))+c_add(LM)+D*2*LG
	n_out=len(L2_STAGES)*(D-1)+2*L2_S_CAP
	lov_ir=c_mul(LM,LM)+c_mul(2*LM,LR)+c_add(2*LM+LR)+2*c_mul(LR+2,1)+c_add(LR+3)+2*D*c_add(LM)
	raw_ir=setup_ir+L2_UPD_CAP*upd_ir+L2_SR_CAP*sr_ir+n_out*lov_ir+(n_out+L2_SR_CAP)*(D-1)*c_add(LM)+L2_S_CAP*D*4*LG;wc_ir=ceil(raw_ir*1.25)
	ok48=M.load_data()['okf48'];gt=ok48['G48'];G48=[[gt[i][j-i]if j>=i else gt[j][i-j]for j in range(D)]for i in range(D)]
	z=ok48['Z18'];Z=[z[i*D:i*D+D]for i in range(D)]
	def _bdet(Mm):
		A=[r[:]for r in Mm];pv=1;sg=1
		for k in range(D):
			if not A[k][k]:i=next(r for r in range(k+1,D)if A[r][k]);A[k],A[i]=A[i],A[k];sg=-sg
			p0=A[k][k]
			for i in range(k+1,D):
				for j in range(k+1,D):A[i][j]=(A[i][j]*p0-A[i][k]*A[k][j])//pv
			pv=p0
		return sg*A[D-1][D-1]
	idx_ok=18**D==abs(_bdet(Z))*(1<<12)*3**35
	import cmath;from fractions import Fraction as _F
	Za=[[_F(Z[i][j])for j in range(D)]+[_F(18 if i==j else 0)for j in range(D)]for i in range(D)]
	for col in range(D):
		pr=next(r for r in range(col,D)if Za[r][col]);Za[col],Za[pr]=Za[pr],Za[col];iv=1/Za[col][col];Zcol=Za[col]
		for c in range(col,2*D):
			if Zcol[c]:Zcol[c]*=iv
		for r in range(D):
			if r!=col and Za[r][col]:
				fc=Za[r][col];Zr=Za[r];Zr[col]=_F(0)
				for c in range(col+1,2*D):
					if Zcol[c]:Zr[c]-=fc*Zcol[c]
	ring_ok=Z[0]==[18]+[0]*47 and all(Za[i][D+j].denominator==1 for i in range(D)for j in range(D));disc_ok=False
	if ring_ok:
		Mt=[[int(Za[k][D+m])%324 for k in range(D)]for m in range(D)];sp=math.sumprod;mh=M._mh_int;fc_={k:M.F_REC_COEFFS[k]for k in(0,2,4,6)}
		hc=M.H_COEFFS;th=[6]
		for k in range(1,6):th.append(-k*hc[6-k]-sum(hc[6-j]*th[k-j]for j in range(1,k)))
		px=[[0]*6 for _ in range(8)];px[0]=[8,0,0,0,0,0];px[2]=[-2*c for c in fc_[6]];px[4]=[-4*c-p for c,p in zip(fc_[4],mh(fc_[6],px[2]))];px[6]=[-6*c-p1-p2 for c,p1,p2 in zip(fc_[2],mh(fc_[6],px[4]),mh(fc_[4],px[2]))]
		tr_bas=[sp(mh([1 if t==dy else 0 for t in range(6)],px[dx]),th)for dx in range(8)for dy in range(6)]
		Zp=[[[Z[i][dx*6+dy]for dy in range(6)]for dx in range(8)]for i in range(D)];Zp_nz=[[(u,Zp[i][u])for u in range(8)if any(Zp[i][u])]for i in range(D)];Ttr=[[0]*D for _ in range(D)];disc_ok=True
		for i in range(D):
			Zi_nz=Zp_nz[i]
			for j in range(i,D):
				rs=[[0]*6 for _ in range(15)]
				for u,zu in Zi_nz:
					for v,zv in Zp_nz[j]:
						pr=mh(zu,zv);ru=rs[u+v]
						for k in range(6):ru[k]+=pr[k]
				for d in range(14,7,-1):
					c=rs[d]
					if any(c):
						for dg,fcv in fc_.items():
							pr=mh(c,fcv);ru=rs[d-8+dg]
							for k in range(6):ru[k]-=pr[k]
				pv=[x for r in rs[:8]for x in r]
				if any(sp(pv,Mt[m])%324 for m in range(D)):ring_ok=False;break
				tv=sp(pv,tr_bas)
				if tv%324:disc_ok=False
				Ttr[i][j]=Ttr[j][i]=tv//324
			if not ring_ok:break
		disc_ok&=ring_ok and _bdet(Ttr)==(1<<144)*(3**36)*(19**16)
	def _cr(cs):
		n=len(cs)-1;rs=[cmath.exp(2j*math.pi*k/n+.123456j)*(1.3+.1*k)for k in range(n)]
		for _ in range(100):
			mx=0.
			for i in range(n):
				zv=rs[i];pv=cs[0]
				for c in cs[1:]:pv=pv*zv+c
				dn=math.prod(zv-rs[j]for j in range(n)if j!=i);dz=pv/dn;rs[i]=zv-dz;mx=max(mx,abs(dz))
			if mx<1e-15:break
		return rs
	def _cm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
	def _ca(a,b):return(a[0]+b[0],a[1]+b[1])
	def _cs(a,b):return(a[0]-b[0],a[1]-b[1])
	def _cu(a):
		n2=a[0]*a[0]+a[1]*a[1]
		if not n2:return _F(0)
		S=1<<60;v=(n2.numerator*S*S+n2.denominator-1)//n2.denominator;r=math.isqrt(v)
		if r*r<v:r+=1
		return _F(r,S)
	def _cl(a):
		n2=a[0]*a[0]+a[1]*a[1]
		if not n2:return _F(0)
		S=1<<60;return _F(math.isqrt((n2.numerator*S*S)//n2.denominator),S)
	def _sn(z,b=50):S=1<<b;return(_F(round(z.real*S),S),_F(round(z.imag*S),S))
	def _pt(cc,z):
		out=[];cur=list(cc)
		for k in range(len(cc)):
			v=(_F(0),_F(0))
			for c in reversed(cur):v=_ca(_cm(v,z),c)
			kf=math.factorial(k);out.append((v[0]/kf,v[1]/kf));cur=[(cur[i][0]*i,cur[i][1]*i)for i in range(1,len(cur))]
		return out
	hr_q=[_sn(z)for z in _cr([1,-2,1,2,0,-4,3])];ry=_F(1,1<<43);rx=_F(1,1<<34);hc=[(_F(c),_F(0))for c in M.H_COEFFS];wc=[(_F(c),_F(0))for c in M.W_COEFFS]
	h_r_ok=all(_cl(_cs(hr_q[i],hr_q[j]))>2*ry for i in range(6)for j in range(i+1,6))
	for y0 in hr_q:
		t=_pt(hc,y0);h_r_ok&=_cu(t[0])+sum(_cu(t[k])*ry**k for k in range(2,7))<_cl(t[1])*ry
	f_r_ok=True;S_e=1<<36;S2=S_e*S_e;ec_int=[];er_tot=[];ec_ub=[];inv18=_F(1,18);Z_nz=[[(dx,dy,Z[b][dx*6+dy])for dx in range(8)for dy in range(6)if Z[b][dx*6+dy]]for b in range(D)];_SH=600;_DEN18=18<<_SH;_SE=1<<96;_q2i=lambda q:(q.numerator*_SE+q.denominator-1)//q.denominator
	for y0 in hr_q:
		wt=_pt(wc,y0);w0=wt[0];rw=sum(_cu(wt[k])*ry**k for k in range(1,6))
		yp=[(_F(1),_F(0))]
		for d in range(1,6):yp.append(_cm(yp[-1],y0))
		y0u=_cu(y0);ypr=[_F(0)]+[(y0u+ry)**d-y0u**d for d in range(1,6)];ypu=[_cu(yp[dy])for dy in range(6)]
		w0c=complex(float(w0[0]),float(w0[1]));xr_q=[_sn(z)for z in _cr([1,0,8+5*w0c,0,30+6*w0c,0,-4-7*w0c,0,-5-2*w0c])]
		f_r_ok&=all(_cl(_cs(xr_q[i],xr_q[j]))>2*rx for i in range(8)for j in range(i+1,8))
		fc=[_ca((_F(-5),_F(0)),(-2*w0[0],-2*w0[1])),(_F(0),_F(0)),_ca((_F(-4),_F(0)),(-7*w0[0],-7*w0[1])),(_F(0),_F(0)),_ca((_F(30),_F(0)),(6*w0[0],6*w0[1])),(_F(0),_F(0)),_ca((_F(8),_F(0)),(5*w0[0],5*w0[1])),(_F(0),_F(0)),(_F(1),_F(0))]
		for x0 in xr_q:
			t=_pt(fc,x0);xb=_cu(x0)+rx;x2=xb*xb;dfw=rw*(5*x2**3+6*x2**2+7*x2+2)
			f_r_ok&=_cu(t[0])+sum(_cu(t[k])*rx**k for k in range(2,9))+dfw<_cl(t[1])*rx
			xp=[(_F(1),_F(0))]
			for d in range(1,8):xp.append(_cm(xp[-1],x0))
			x0u=_cu(x0);xpr=[_F(0)]+[(x0u+rx)**d-x0u**d for d in range(1,8)];xpu=[_cu(xp[dx])for dx in range(8)]
			mcr=[[0]*6 for _ in range(8)];mci=[[0]*6 for _ in range(8)]
			for dx in range(8):
				for dy in range(6):
					m0=_cm(xp[dx],yp[dy]);dr=m0[0].denominator;di=m0[1].denominator
					mcr[dx][dy]=m0[0].numerator<<(_SH-(dr.bit_length()-1));mci[dx][dy]=m0[1].numerator<<(_SH-(di.bit_length()-1))
			mri=[[_q2i(xpu[dx]*ypr[dy]+ypu[dy]*xpr[dx]+xpr[dx]*ypr[dy])for dy in range(6)]for dx in range(8)]
			ri=[];rr=[];ru=[];_S18=_SE*18;_SRSH=_SH-36;_SDIV=18<<_SRSH
			for b in range(D):
				cr_i=ci_i=er_i=0
				for dx,dy,cf in Z_nz[b]:cr_i+=cf*mcr[dx][dy];ci_i+=cf*mci[dx][dy];er_i+=(cf if cf>=0 else-cf)*mri[dx][dy]
				sr=(cr_i+_SDIV//2)//_SDIV if cr_i>=0 else-((-cr_i+_SDIV//2)//_SDIV);si=(ci_i+_SDIV//2)//_SDIV if ci_i>=0 else-((-ci_i+_SDIV//2)//_SDIV)
				dr_i=cr_i-sr*_SDIV;di_i=ci_i-si*_SDIV;n2_d=dr_i*dr_i+di_i*di_i;d2_d=_DEN18*_DEN18
				rem_i=0 if n2_d==0 else (math.isqrt((n2_d*_SE*_SE+d2_d-1)//d2_d)+1)
				n2_u=sr*sr+si*si;u_i=0 if n2_u==0 else (math.isqrt((n2_u*_SE*_SE+S2-1)//S2)+1)
				ri.append((sr,si));rr.append((er_i+17)//18+rem_i);ru.append(u_i)
			ec_int.append(ri);er_tot.append(rr);ec_ub.append(ru)
	T2i=[[0]*D for _ in range(D)]
	ec_r=[[ec_int[k][i][0]for k in range(D)]for i in range(D)];ec_im=[[ec_int[k][i][1]for k in range(D)]for i in range(D)];_sp=math.sumprod
	for i in range(D):
		ri_r,ri_i=ec_r[i],ec_im[i]
		for j in range(i,D):T2i[i][j]=T2i[j][i]=_sp(ri_r,ec_r[j])+_sp(ri_i,ec_im[j])
	Rk=[sum(er_tot[k])for k in range(D)];Uk=[sum(ec_ub[k])for k in range(D)]
	sp_e=_F(max(256*sum(ec_ub[k][i]*Rk[k]+(Uk[k]+Rk[k])*er_tot[k][i]for k in range(D))for i in range(D)),_SE*_SE)
	t2_max_e=float(max(abs(_F(256*T2i[i][j],S2)-G48[i][j])for i in range(D)for j in range(i,D)))
	T2m=[[0]*D for _ in range(D)];mre=_F(0)
	for i in range(D):
		for j in range(i,D):
			nm=256000*T2i[i][j];q=(nm+S2//2)//S2 if nm>=0 else-((-nm+S2//2)//S2);T2m[i][j]=T2m[j][i]=q;de=abs(_F(nm,S2)-q)
			if de>mre:mre=de
	dpad=ceil(1000*sp_e+D*mre);Am=[[1020*G48[i][j]-T2m[i][j]-(dpad if i==j else 0)for j in range(D)]for i in range(D)]
	pv=1;syl_ok=True;min_piv=1e99
	for k in range(D):
		Ak=Am[k];p0=Ak[k]
		if p0<=0:syl_ok=False;break
		min_piv=min(min_piv,p0/(pv*1e3))
		for i in range(k+1,D):
			Ai=Am[i];aik=Ai[k]
			for j in range(i,D):Am[j][i]=Ai[j]=(Ai[j]*p0-aik*Ak[j])//pv
		pv=p0
	crt_h=math.prod(ok48['crt'])//2;amgm_ok=(102*GATE_Q2_CAP)**24<((100*256*48)**24)*(1<<1691)and(1<<1691)<crt_h
	t2_ok=bool(h_r_ok and f_r_ok and syl_ok and amgm_ok and t2_max_e<.5)
	p=M.P_BN254;rng=random.Random(20261203)
	B0=[[p if i==j else 0 for j in range(D)]for i in range(6)]+[[rng.randrange(-(p//2),p//2)if j<6 else(1 if j==i else 0)for j in range(D)]for i in range(6,D)]
	guards_ok=True
	for kw in(dict(s_cap=1),dict(sr_cap=2),dict(upd_cap=3),dict(b_bits=254),dict(g_bits=520),dict(r_bits=400),dict(m_bits=100),dict(q_bits=16)):
		Bo,st=l2_int_48d([r[:]for r in B0],G_mat=G48,ret_stats=True,**kw)
		guards_ok&=st['cap_hit']and not Bo and st['sw']<=kw.get('s_cap',L2_S_CAP)and st['sr']<=kw.get('sr_cap',L2_SR_CAP)and st['upd']<=kw.get('upd_cap',L2_UPD_CAP)
	return dict(ok=bool(idx_ok and ring_ok and disc_ok and t2_ok and guards_ok and wc_ir<=DESC.FIX_LLL),wc_ir_int=wc_ir,wc_ir_log2=ceil(log2(wc_ir)*1e2)/1e2,raw_ir_int=raw_ir,ctrl_factor=1.25,caps=[L2_S_CAP,L2_SR_CAP,L2_UPD_CAP],limbs=[LB,LG,LR,LM,LQ],okf_idx_ok=idx_ok,okf_ring_ok=ring_ok,okf_disc_ok=disc_ok,rouche_h_ok=h_r_ok,rouche_f_ok=f_r_ok,sylvester_48_exact_ok=syl_ok,amgm_crt_exact_ok=amgm_ok,crt_headroom_bits=crt_h.bit_length()-1691,rouche_spec_err_256=round(float(sp_e),4),t2_chol_102_ok=t2_ok,t2_max_err=round(t2_max_e,4),t2_chol_min_piv=round(min_piv,2),adversarial_guards_8of8_ok=guards_ok)
def lattice(c,j):return lattice_e(c,random.Random(SEED0+j).randrange(1,c['r']))
def lattice_e(c,e,ret_stats=False):
	p=c['p'];pmul,pinv=M._pmul_h,M._pinv_h
	H=c['pw'](c['gg'],e);I_poly=pmul(H[1],pinv(H[0],p),p);A_bas,B_bas=c['A_bas'],c['B_bas']
	Mat=[[0]*48 for _ in range(6)]
	for col in range(48):
		ia=pmul(I_poly,A_bas[col],p)
		for row in range(6):Mat[row][col]=(B_bas[col][row]-ia[row])%p
	piv_cols=[];row=0
	for col in range(48):
		if row==6:break
		pr=next((ri for ri in range(row,6)if Mat[ri][col]!=0),None)
		if pr is None:continue
		Mat[row],Mat[pr]=Mat[pr],Mat[row];inv=pow(Mat[row][col],-1,p)
		Mat[row]=[x*inv%p for x in Mat[row]]
		for ri in range(6):
			if ri!=row and Mat[ri][col]!=0:
				fac=Mat[ri][col];Mat[ri]=[(Mat[ri][j]-fac*Mat[row][j])%p for j in range(48)]
		piv_cols.append(col);row+=1
	assert len(piv_cols)==6
	piv_set=set(piv_cols);free_cols=[col for col in range(48)if col not in piv_set]
	B=[];half_p=p//2
	for pc in piv_cols:v=[0]*48;v[pc]=p;B.append(v)
	for fc in free_cols:
		v=[0]*48;v[fc]=1
		for ri,pc in enumerate(piv_cols):val=(-Mat[ri][fc])%p;v[pc]=val-p if val>half_p else val
		B.append(v)
	res=l2_int_48d(B,ret_stats=ret_stats);B_out=res[0]if ret_stats else res
	for v in B_out:
		a=[0]*6;b=[0]*6
		for col in range(48):
			vc=v[col]%p
			if vc:
				ac=A_bas[col];bc=B_bas[col]
				for ri in range(6):a[ri]=(a[ri]+vc*ac[ri])%p;b[ri]=(b[ri]+vc*bc[ri])%p
		assert pmul(I_poly,a,p)==b
	return res
def cands(B):
	if len(B)<48:return[]
	out=[B[i]for i in range(48)]
	for i in range(10):
		bi=B[i]
		for j in range(i+1,10):bj=B[j];out.append([a+b for a,b in zip(bi,bj)]);out.append([a-b for a,b in zip(bi,bj)])
	b0=B[0]
	for j in range(10,13):bj=B[j];out.append([a+b for a,b in zip(b0,bj)]);out.append([a-b for a,b in zip(b0,bj)])
	return out
def quad_norm_int(v):G48=_okf()['G48'];sp=math.sumprod;return sum(v[i]*sp(G48[i],v)for i in range(48))
def ng(c,v):
	okf=_okf();sp=math.sumprod
	poly=[sp(okf['Z18_T'][idx],v)for idx in range(48)]
	mini=c['u']!=M.U_BN254;n_p=4 if mini else 30
	crt_q=okf['crt_q'];crt_c=okf['crt_c4']if mini else okf['crt_c']
	crt_m=okf['crt_m4']if mini else okf['crt_m'];crt_h=okf['crt_half4']if mini else okf['crt_half']
	acc=0
	for qi in range(n_p):
		q=crt_q[qi];pm=[x%q for x in poly];yp=okf['yp'][qi];xp=okf['xp'][qi];prod_q=okf['crt_i18'][qi]
		for m in range(6):
			ymp=yp[m];cdx=[sp(pm[dx*6:dx*6+6],ymp)%q for dx in range(8)]
			for xmp in xp[m]:prod_q=(prod_q*(sp(cdx,xmp)%q))%q
		acc+=prod_q*crt_c[qi]
	N=acc%crt_m
	return crt_m-N if N>crt_h else N
def is_deg1_ok_and_s16(v,N):
	if N==0 or(N&1)==0 or math.gcd(*v)!=1:return False,0.0,0
	if N%27==0:
		for H in _okf()['bad3']:
			if all(math.sumprod(row,v)%3==0 for row in H):return False,0.0,0
	rem=N;sm=1
	while rem%3==0:rem//=3;sm*=3
	g=math.gcd(_p16_prod(),rem)
	if g>1:
		rem//=g
		if math.gcd(g,rem)>1:return False,0.0,0
		sm*=g
	return True,log2(sm),rem
def sample(j,u=None):
	c=ctx(u);seen=set();kept=[];n_ok=0
	for idx,v in enumerate(cands(lattice(c,j))):
		if max(abs(x)for x in v).bit_length()>=48 or quad_norm_int(v)>=GATE_Q2_CAP:continue
		N=ng(c,v)
		if N==0 or N>=(1<<1691):continue
		is_new=N not in seen;seen.add(N)
		ok,s16b,rough=is_deg1_ok_and_s16(v,N)
		if not ok:continue
		n_ok+=1
		if is_new:kept.append((idx,round(100*(log2(N)-c['ref'])),((round(100*s16b)+5)//10)*10,rough))
	pg_cnt=pg_max=0
	for i in range(len(kept)):
		ra=kept[i][3]
		for k in range(i+1,len(kept)):
			g=math.gcd(ra,kept[k][3])
			if g>1:pg_cnt+=1;pg_max=max(pg_max,g.bit_length())
	return[len(seen),n_ok,[x[0]for x in kept],[x[1]for x in kept],[pg_cnt,pg_max],[x[2]for x in kept]]
def gate_norm_bits():return 24.0*log2(1.02*(GATE_Q2_CAP/256.0)/48.0)
def _b94d(raw):
	if not raw or raw[0]!=126:return base64.b85decode(raw)
	pad=raw[1]-33;s=raw[2:];out=bytearray()
	for i in range(0,len(s),11):
		v=0
		for ch in s[i:i+11]:v=v*94+(ch-33)
		out.extend(v.to_bytes(9,'big'))
	return bytes(out[:-pad]if pad else out)
def _unpack(name,raw):
	hdr_b,_,blob=lzma.decompress(_b94d(raw)).partition(b'\n')
	E=json.loads(hdr_b);n=E['n'];K=blob[:n];H=sum(K)
	if name=='boot_s16.b94':
		mul=100//E.get('sc',100);MH=blob[n:n+H];ML=blob[n+H:n+2*H];pos=0;out=[]
		for g in K:out.append([(((MH[pos+i]<<8)|ML[pos+i])+E['v0'])*mul for i in range(g)]);pos+=g
		return{'s16':out}
	S_=blob[n:2*n];T_=blob[2*n:3*n];MB=blob[3*n:3*n+18*n];ML=blob[3*n+18*n:3*n+18*n+H];MH=blob[3*n+18*n+H:3*n+18*n+2*H];pos=0;recs=[]
	for i in range(n):
		g=K[i];m=int.from_bytes(MB[18*i:18*i+18],'little');idxs=[b for b in range(144)if(m>>b)&1]
		recs.append([S_[i]+E['a0'],T_[i]+E['a1'],idxs,[(ML[pos+j]|(MH[pos+j]<<8))+E['v0']for j in range(g)],E['xy'][i]]);pos+=g
	return{'seed0':E['seed0'],'n':n,'rec':recs}
def _read_b85(name):return _unpack(name,(Path(__file__).resolve().parent/name).read_bytes())
def load():
	if _DP[0] is None:
		A=_read_b85('boot_dp.b94');D=_read_b85('boot_s16.b94')['s16']
		assert len(D)==len(A['rec'])==A['n']
		for rec,s_arr in zip(A['rec'],D):assert len(s_arr)==len(rec[2])==len(rec[3]);rec.append(s_arr)
		_DP[0]=A
	return _DP[0]
def replay(js,full=False):
	if full:ctx(full=True)
	B=load();mism=[i for i in js if sample(i)!=B['rec'][i]]
	return dict(replayed=list(js),mismatches=mism,generator_recomputed=full,ok=not mism)
def alpha16(S=None):
	S=S or load()
	L_=[sum(i[5])/1e2 for i in S['rec']];F_=[len(j[5])for j in S['rec']]
	A=len(L_);I_=sum(L_)/sum(F_);R_=sum(F_)/A
	T_=sqrt(sum((a-I_*b)**2 for a,b in zip(L_,F_))/(A-1)/A)/R_
	O_=sum(log2(q)/(q-1)for q in M._primes_upto(1<<16))
	G_=[[2.**(.08*o/1e2)for o in k[5]]for k in S['rec']]
	K_=sum(F_);P_=sum(map(sum,G_))/K_
	U_=[(sum(l)**2-sum(a*a for a in l))/P_**2 for l in G_];Q_=[len(m)*(len(m)-1)for m in G_]
	V_=sum(U_)/sum(Q_);Y_=sqrt(sum((a-V_*b)**2 for a,b in zip(U_,Q_))/(A-1)/A)/(sum(Q_)/A)
	Z_=((K_*P_)**2-sum(sum(a)**2 for a in G_))/P_**2/(K_*K_-sum(len(a)**2 for a in G_))
	pa=sum(a[4][0]for a in S['rec']);pb=sum(len(a[5])*(len(a[5])-1)//2 for a in S['rec'])
	return dict(kept_pairs=pb,kept_pairs_sharing_a_prime_above_2_16=pa,max_shared_rough_bits=max(a[4][1]for a in S['rec']),kept=sum(F_),lattices=A,mean_kept=round(R_,3),mean_s16=round(I_,4),se_lattice=round(T_,4),e_uniform=round(O_,4),alpha_emp=round(O_-I_,4),alpha_emp_plus_3se=round(O_-I_+3*T_,4),pair_moment_k008_within_lattice=round(V_,4),pair_moment_k008_within_se=round(Y_,4),pair_moment_k008_between_lattices=round(Z_,4))
_PTM=[None]
def _ptree(lim=7800000):
	if _PTM[0]is None or _PTM[0][0]<lim:
		phi=[a for a in M._primes_upto(lim)if a>65536]
		lvs=[(math.prod(phi[i:i+512]),phi[i:i+512])for i in range(0,len(phi),512)]
		lv=[[p for p,_ in lvs]];mv=[[c[0]for _,c in lvs]]
		while len(lv[-1])>32:
			c=lv[-1];lv.append([c[i]*c[i+1]if i+1<len(c)else c[i]for i in range(0,len(c),2)])
			m=mv[-1];mv.append([m[i]for i in range(0,len(m),2)])
		_PTM[0]=(lim,lvs,lv,mv)
	return _PTM[0]
def _thits_hi(D,slim):
	_,lvs,lv,mv=_ptree(max(slim,7800000));g=math.gcd
	rm=[g(D,r%D if r>D else r)if mn<=slim else 1 for r,mn in zip(lv[-1],mv[-1])]
	for L,M_ in zip(reversed(lv[:-1]),reversed(mv[:-1])):
		rm=[1 if v==1 or M_[j]>slim else g(v,L[j]%v if L[j]>v else L[j])for i,v in enumerate(rm)for j in(2*i,2*i+1)if j<len(L)]
	return[q for h,(_,c)in zip(rm,lvs)if h>1 for q in c if q<=slim and h%q==0]
def _brho(n,mi=12000):
	if n%2==0:return 2
	G=math.gcd
	for c in(1,3):
		y=2;r=1;q=1;g=1;st=0
		while g==1 and st<mi:
			x=y
			for _ in range(r):y=(y*y+c)%n
			k=0
			while k<r and g==1 and st<mi:
				ys=y;m=min(128,r-k)
				for _ in range(m):y=(y*y+c)%n;q=q*abs(x-y)%n
				g=G(q,n);k+=m;st+=m
			r<<=1
		while g==n or g==1 and st<mi:ys=(ys*ys+c)%n;g=G(abs(x-ys),n)
		if 1<g<n:return g
def _fac(n,lim):
	f={};stk=[n]
	while stk:
		x=stk.pop()
		if x==1:continue
		if M._isp(x):
			if x>lim:return
			f[x]=f.get(x,0)+1;continue
		d=_brho(x)
		if not d:return
		stk+=[d,x//d]
	return f
def rough_med_audit(js,max_p=1<<20):
	W_=[q for q in M._primes_upto(max_p)if q>65536];pw=math.prod(W_);eu=sum(log2(q)/(q-1.)for q in W_);mu_=math.prod((1.-1./q)/(1.-q**.08/q)for q in W_);c=ctx();R_=[];Z_=[];cnt=0;tot=0.
	for j in js:
		B=lattice(c,j);seen=set();nums=[]
		for v in cands(B):
			if max(abs(x)for x in v).bit_length()>=48 or quad_norm_int(v)>=GATE_Q2_CAP:continue
			N=ng(c,v)
			if N==0 or N in seen:continue
			seen.add(N);ok,_,rm=is_deg1_ok_and_s16(v,N)
			if ok:nums.append(rm)
		g0=math.gcd(pw,math.prod(nums));vals=[]
		for N in nums:
			rem=N;g=math.gcd(g0,rem);h_=1
			while g>1:
				while rem%g==0:rem//=g;h_*=g
				g=math.gcd(g,rem)
			vals.append(log2(h_))
		cnt+=len(vals);tot+=sum(vals);R_.append(sum(vals)/len(vals));Z_.append(sum(2.**(.08*a)for a in vals)/len(vals))
	mu=tot/cnt;se=sqrt(sum((a-mu)**2 for a in R_)/(len(R_)-1)/len(R_))if len(R_)>1 else 0.
	return dict(lattices=list(js),kept_norms=cnt,band_bits=[16,int(round(log2(max_p)))],mean=round(mu,4),se=round(se,4),e_unif=round(eu,4),alpha_med=round(eu-mu,4),moment_008_ratio=round(sum(Z_)/len(Z_)/mu_,4),ok=True)
def joint_ea_mini_audit(u_val=-3,n_lat=5):
	import functools
	J,d,p,U,Y,q,W=(20.5,61.5,84,4,96,3,82.)if u_val==-3 else(22.,66.,84,4,96,2,92.);cv=DESC._conv;P=(d-J)/Y;r_=[log1p(P/(J+a*P))for a in range(Y)]
	AK=[r_[i]if i<q else 0. for i in range(Y)];AL=[r_[i]if q<=i<p else 0. for i in range(Y)];AM=[r_[i]if i>=p else 0. for i in range(Y)];s=[[1.]];e=[[1.]]
	for k in range(1,U+1):s.append([x/k for x in cv(s[-1],AK)]);e.append([x/k for x in cv(e[-1],AL)])
	A4={}
	for N in range(U+2):
		t=floor((W+1e-9-N*J)/P-N)
		if t<0:continue
		A5=e[N][:t+1]if N<=U else[];a_=cv(e[N-1],AM)[:t+1]if N>=1 else[]
		for f in range(U-N+2):
			Q_=list(A5)if A5 and f<=U-N else[]
			if a_ and f<=U-N+1:Q_=list(a_)if not Q_ else[(Q_[i]if i<len(Q_)else 0.)+(a_[i]if i<len(a_)else 0.)for i in range(max(len(Q_),len(a_)))]
			if not Q_ or not any(Q_):continue
			u_=cv(s[f],Q_);g_=A4.setdefault(f+N,[])
			if len(g_)<len(u_):g_.extend([0.]*(len(u_)-len(g_)))
			for h,val in enumerate(u_):g_[h]+=val
	R_=J+q*P;A6=J+p*P;ab=DESC.ALPHA_F_BOOT
	@functools.lru_cache(None)
	def AP(m):return sum(sum(H_[k]*(M.rho((m-D_*J-k*P+ab)/J)if m-D_*J-k*P+ab>0 else 1.)for k in range(min(len(H_)-1,floor((m-D_*P-D_*J)/P))+1))for D_,H_ in A4.items()if floor((m-D_*P-D_*J)/P)>=0)
	@functools.lru_cache(None)
	def PS(m,tau):
		if m<=tau:return 1.
		if tau<=R_:return M.rho(m/R_)if m>0 else 1.
		st=(tau-R_)/64;AQ=[log1p(st/(R_+a*st))for a in range(64)];v_=[1.];res=M.rho(m/R_)if m>0 else 1.
		for k in range(1,int(tau//R_)+1):
			v_=[a/k for a in cv(v_,AQ)]
			for aj,ak in enumerate(v_):
				if ak and k*R_+aj*st<=tau+1e-9:dm=max(m-k*R_-(aj+k)*st,0.)/R_;res+=ak*(1. if dm<=1. else M.rho(dm))
		return min(1.,res)
	AD=ctx(u_val);pt=AD['p'];b3=_okf()['bad3'];AU,AV,AW,AX=2.**J,2.**A6,2.**d,2.**W;p16p=_p16_prod();p8p=math.prod(M._primes_upto(256))//6;ri=[]
	def _s16(x):
		while x%3==0:x//=3
		sb=b8=False;g=math.gcd(p16p,x)
		while g>1:
			x//=g;g2=math.gcd(g,x)
			if g2>1:
				sb=True
				if not b8:
					t=g2
					while(k_:=math.gcd(t,p8p))>1:t//=k_
					b8=t>1
			g=g2
		return x,sb,b8
	for k in range(n_lat):
		B=lattice_e(AD,k+1);seen=set()
		for v in cands(B):
			if max(abs(a)for a in v).bit_length()>=48:continue
			m=ng(AD,v)
			if m==0 or m in seen:continue
			seen.add(m)
			if(m&1)and math.gcd(*v)==1 and m%pt and not((m%27==0)and any(all(math.sumprod(r,v)%3==0 for r in H)for H in b3)):rm,sb,b8=_s16(m);ri.append((m,rm,not sb,b8))
	rng=random.Random(20261204+u_val);cn=[]
	for m,rm,ik,b8 in ri:
		if ik:
			bl=m.bit_length();x=rng.getrandbits(bl)|(1<<(bl-1))|1
			while x%3==0:x=rng.getrandbits(bl)|(1<<(bl-1))|1
			crm,csb,cb8=_s16(x);cn.append((0,crm,not csb,cb8))
	E_=_thits_hi(math.prod(rm for _,rm,_,_ in ri+cn),int(2.**R_));Ec=[(math.prod(E_[i:i+32]),E_[i:i+32])for i in range(0,len(E_),32)]
	def _ev(items,dm):
		sx=sz=0.;K=S=G=EA=B16=RE=RB8=0;mbs=[]
		for m,rm,ik,b8 in items:
			if ik:
				K+=1
				if dm:mb=log2(m);mbs.append(ceil(mb));sx+=PS(floor(mb),W);sz+=AP(ceil(mb))
			N1=rm;O1=P1=0;b16=False;b8i=b8
			for pr,ch in Ec:
				g=math.gcd(N1,pr)
				if g>1:
					for q_ in ch:
						if g%q_==0:
							eq=0
							while N1%q_==0:N1//=q_;eq+=1
							if q_>AU:
								if q_<=AV:O1+=eq
								elif q_<=AW:P1+=eq
							if eq>=2:b16=b8i=True
			if N1<=AX:
				if ik:S+=1
				fh={}if N1==1 else _fac(N1,int(AW))
				if fh is not None:
					for q_,eq in fh.items():
						if q_<=AV:O1+=eq
						elif q_<=AW:P1+=eq
						if eq>=2:b16=b8i=True
					if O1<=U and P1<=1:
						RE+=1;RB8+=b8i
						if ik:EA+=1;B16+=b16;G+=not b16
		return K,S,G,EA,B16,RE,RB8,sx,sz,mbs
	AH,AF,AG,EA,BH16,RE,RB8,sx,sz,mbs=_ev(ri,True);cK,cS,cE,_,_,cRE,cRB8,_,_,_=_ev(cn,False)
	r1=AF/sx if sx>0 else 0.;ra=AG/sz if sz>0 else 0.;mn=12 if u_val==-3 else 5
	return dict(u=u_val,p=pt,lattices=n_lat,kept=AH,params=[J,round(R_,2),round(A6,2),d,W,U],surv_obs=AF,surv_mod=round(sx,2),surv_ratio=round(r1,4),surv_ratio_d2=round(r1/2.,4),ea_obs=AG,ea_all=EA,ea_mod=round(sz,2),ea_ratio=round(ra,4),bad_hi_16=BH16,raw_ea=RE,raw_bad_hi_8=RB8,ctrl_kept=cK,ctrl_surv=cS,ctrl_ea=cE,ctrl_raw_ea=cRE,ctrl_raw_bad_hi_8=cRB8,ok=bool(r1<=2. and ra>=.5 and AF>=15 and AG>=mn and BH16==0))
