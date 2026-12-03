import base64,json,lzma,math,random
from math import log2,floor,ceil,sqrt,log1p
from operator import sub as _osub,add as _oadd
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
SEED0=20261123
GEN_P=([0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69])
GATE_Q2_CAP=1<<84
L2_S_CAP,L2_SR_CAP,L2_UPD_CAP=40000,320000,85000
L2_B_LIMBS,L2_G_LIMBS,L2_R_LIMBS,L2_M_LIMBS,L2_Q_LIMBS=8,12,12,8,6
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
		raw=M.load_data()['okf48']
		zflat=raw['Z18']
		Z18=[[zflat[(c*8+dx)*6:(c*8+dx+1)*6]for dx in range(8)]for c in range(48)]if isinstance(zflat[0],int)else zflat
		Z18_T=[[Z18[c][idx//6][idx%6]for c in range(48)]for idx in range(48)]
		gt=raw['G48']
		G48=[[gt[i][j-i]if j>=i else gt[j][i-j]for j in range(48)]for i in range(48)]if len(gt[1])!=48 else gt
		crt_q=raw['crt']if isinstance(raw['crt'][0],int)else[x[0]for x in raw['crt']]
		crt_m=1
		for q in crt_q:crt_m*=q
		crt_c=[(crt_m//q)*pow(crt_m//q,-1,q)for q in crt_q]
		crt_i18=[pow(18,-48,q)for q in crt_q]
		crt_m4=1
		for q in crt_q[:4]:crt_m4*=q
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
	if any(x.bit_length()>b_bits for row in B for x in row):
		cap_hit=True
		return([],dict(sw=0,sr=0,upd=0,cap_hit=True))if ret_stats else[]
	BG=[[sp(B[i],row)for row in G_mat]for i in range(d)]
	G=[[sp(BG[i],B[j])for j in range(d)]for i in range(d)]
	if any(x.bit_length()>g_bits for row in G for x in row):
		cap_hit=True
		return([],dict(sw=0,sr=0,upd=0,cap_hit=True))if ret_stats else[]
	S=1<<prec;half_S=1<<(prec-1)
	r=[[0]*d for _ in range(d)];mu=[[0]*d for _ in range(d)]
	def upd(k):
		nonlocal tot_upd,cap_hit
		if tot_upd>=upd_cap:cap_hit=True;return False
		tot_upd+=1;Gk=G[k];rk=r[k];muk=mu[k]
		for j in range(k):
			acc=(Gk[j]<<48)-(sp(mu[j][:j],rk[:j])>>prec if j else 0)
			if acc.bit_length()>r_bits:cap_hit=True;return False
			rk[j]=acc;rjj=r[j][j];m=(acc<<prec)//rjj if rjj>0 else 0
			if m.bit_length()>m_bits:cap_hit=True;return False
			muk[j]=m
		acc=(Gk[k]<<48)-(sp(muk[:k],rk[:k])>>prec if k else 0)
		if acc.bit_length()>r_bits:cap_hit=True;return False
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
						if tot_sr>=sr_cap or q.bit_length()>q_bits:cap_hit=True;break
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
						if any(x.bit_length()>b_bits for x in Bk)or any(x.bit_length()>g_bits for x in Gk)or any(x.bit_length()>m_bits for x in muk[:k]):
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
	gt=M.load_data()['okf48']['G48'];G48=[[gt[i][j-i]if j>=i else gt[j][i-j]for j in range(D)]for i in range(D)]
	p=M.P_BN254;rng=random.Random(20261203)
	B0=[[p if i==j else 0 for j in range(D)]for i in range(6)]+[[rng.randrange(-(p//2),p//2)if j<6 else(1 if j==i else 0)for j in range(D)]for i in range(6,D)]
	guards_ok=True
	for kw in(dict(s_cap=1),dict(sr_cap=2),dict(upd_cap=3),dict(b_bits=254),dict(g_bits=520),dict(r_bits=400),dict(m_bits=100),dict(q_bits=16)):
		Bo,st=l2_int_48d([row[:]for row in B0],G_mat=G48,ret_stats=True,**kw)
		guards_ok&=st['cap_hit']and not Bo and st['sw']<=kw.get('s_cap',L2_S_CAP)and st['sr']<=kw.get('sr_cap',L2_SR_CAP)and st['upd']<=kw.get('upd_cap',L2_UPD_CAP)
	return dict(ok=bool(guards_ok and wc_ir<=DESC.FIX_LLL),wc_ir_int=wc_ir,wc_ir_log2=ceil(log2(wc_ir)*1e2)/1e2,raw_ir_int=raw_ir,ctrl_factor=1.25,caps=[L2_S_CAP,L2_SR_CAP,L2_UPD_CAP],limbs=[LB,LG,LR,LM,LQ],adversarial_guards_8of8_ok=guards_ok)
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
		if N==0:continue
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
def gate_norm_bits():return 24.0*log2(1.002*(GATE_Q2_CAP/256.0)/48.0)
def _unpack(name,raw):
	hdr_b,_,blob=lzma.decompress(base64.b85decode(raw)).partition(b'\n')
	E=json.loads(hdr_b);n=E['n'];K=blob[:n];H=sum(K)
	if name=='boot_s16.b85':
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
		A=_read_b85('boot_dp.b85');D=_read_b85('boot_s16.b85')['s16']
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
def rough_med_audit(js,max_p=1<<20):
	sv=bytearray(b'\x01')*(max_p+1);sv[:2]=b'\x00\x00'
	for n in range(2,int(max_p**.5)+1):
		if sv[n]:sv[n*n::n]=b'\x00'*((max_p-n*n)//n+1)
	W_=[o for o in range((1<<16)+1,max_p+1)if sv[o]];J_=list(W_)
	while len(J_)>1:J_=[J_[i]*J_[i+1]if i+1<len(J_)else J_[i]for i in range(0,len(J_),2)]
	prod_w=J_[0];e_unif=sum(log2(q)/(q-1.)for q in W_);mom_unif=1.
	for q in W_:mom_unif*=(1.-1./q)/(1.-q**.08/q)
	c=ctx();R_=[];Z_=[];cnt=0;tot=0.
	for j in js:
		B=lattice(c,j);seen=set();vals=[]
		for v in cands(B):
			if max(abs(x)for x in v).bit_length()>=48 or quad_norm_int(v)>=GATE_Q2_CAP:continue
			N=ng(c,v)
			if N==0 or N in seen:continue
			seen.add(N)
			ok,_,_=is_deg1_ok_and_s16(v,N)
			if not ok:continue
			rem=N;g=math.gcd(prod_w,rem);h_=1
			while g>1:
				while rem%g==0:rem//=g;h_*=g
				g=math.gcd(g,rem)
			vals.append(log2(h_))
		cnt+=len(vals);tot+=sum(vals);R_.append(sum(vals)/len(vals));Z_.append(sum(2.**(.08*a)for a in vals)/len(vals))
	mu=tot/cnt;se=sqrt(sum((a-mu)**2 for a in R_)/(len(R_)-1)/len(R_))if len(R_)>1 else 0.
	return dict(lattices=list(js),kept_norms=cnt,band_bits=[16,int(round(log2(max_p)))],mean=round(mu,4),se=round(se,4),e_unif=round(e_unif,4),alpha_med=round(e_unif-mu,4),moment_008_ratio=round(sum(Z_)/len(Z_)/mom_unif,4),ok=True)
def joint_ea_mini_audit(u_val=-3,n_lat=20):
	import functools
	J,d,p,U,Y,q,W,BM,T2=(14.,20.,72,4,96,16,84.,17.5,54.)if u_val==-3 else(15.,21.,72,4,96,16,102.,18.8,66.)
	def conv(a,b):
		out=[0.]*(len(a)+len(b)-1)
		for i,ai in enumerate(a):
			if ai:
				for j,bj in enumerate(b):out[i+j]+=ai*bj
		return out
	P=(d-J)/Y;r_=[log1p(P/(J+aa*P))for aa in range(Y)]
	AK=[r_[i]if i<q else 0. for i in range(Y)];AL=[r_[i]if q<=i<p else 0. for i in range(Y)];AM=[r_[i]if i>=p else 0. for i in range(Y)]
	s=[[1.]];e=[[1.]]
	for k in range(1,U+1):s.append([x/k for x in conv(s[-1],AK)]);e.append([x/k for x in conv(e[-1],AL)])
	A4={}
	for N in range(U+2):
		t=floor((W+1e-9-N*J)/P-N)
		if t<0:continue
		A5=e[N][:t+1]if N<=U else[];a_=conv(e[N-1],AM)[:t+1]if N>=1 else[]
		for f in range(U-N+2):
			Q_=list(A5)if A5 and f<=U-N else[]
			if a_ and f<=U-N+1:
				if not Q_:Q_=list(a_)
				else:L_=max(len(Q_),len(a_));Q_=[(Q_[i]if i<len(Q_)else 0.)+(a_[i]if i<len(a_)else 0.)for i in range(L_)]
			if not Q_ or not any(Q_):continue
			u_=conv(s[f],Q_);g_=A4.setdefault(f+N,[])
			if len(g_)<len(u_):g_.extend([0.]*(len(u_)-len(g_)))
			for h,val in enumerate(u_):g_[h]+=val
	R_=J+q*P;A6=J+p*P;alpha_b=DESC.ALPHA_F_BOOT
	@functools.lru_cache(None)
	def AP(m):
		tot=0.
		for D_,H_ in A4.items():
			I_=min(len(H_)-1,floor((m-D_*P-D_*J)/P))+1
			if I_>0:tot+=sum(H_[k]*(M.rho((m-D_*J-k*P+alpha_b)/J)if m-D_*J-k*P+alpha_b>0 else 1.)for k in range(I_))
		return tot
	@functools.lru_cache(None)
	def PS(m,tau):
		if m<=tau:return 1.
		if tau<=R_:return M.rho(m/R_)if m>0 else 1.
		st=(tau-R_)/64;AQ=[log1p(st/(R_+ae*st))for ae in range(64)];v_=[1.];res=M.rho(m/R_)if m>0 else 1.
		for k in range(1,int(tau//R_)+1):
			v_=[ag/k for ag in conv(v_,AQ)]
			for aj,ak in enumerate(v_):
				if ak and k*R_+aj*st<=tau+1e-9:dm=max(m-k*R_-(aj+k)*st,0.)/R_;res+=ak*(1. if dm<=1. else M.rho(dm))
		return min(1.,res)
	AR=lambda m:PS(m,W);db=(BM-R_)/48;Pb=[log1p(db/(R_+ae*db))*1.0001 for ae in range(48)];u2={0.:1.};cu=[1.]
	for k in range(1,int(W//R_)+2):
		cu=[ag/k for ag in conv(cu,Pb)]
		for aj,ak in enumerate(cu):
			if ak>1e-12:
				uu=round((k*R_+aj*db)*2.)/2.
				if uu<=W:u2[uu]=u2.get(uu,0.)+ak
	ui=list(u2.items())
	@functools.lru_cache(None)
	def AT2(m):return min(AR(m),sum(w_*PS(m-min(W,uu+.5),min(W-uu,T2))for uu,w_ in ui))
	lim=1<<int(d);sv=bytearray(b'\x01')*(lim+1);sv[:2]=b'\x00\x00'
	for s_ in range(2,int(lim**.5)+1):
		if sv[s_]:sv[s_*s_::s_]=b'\x00'*((lim-s_*s_)//s_+1)
	prs=[af for af in range(2,lim+1)if sv[af]];AA=[]
	for h in range(0,len(prs),256):
		ch=prs[h:h+256];pr=1
		for x in ch:pr*=x
		AA.append((pr,ch))
	AD=ctx(u_val);AT,AU,AV,AW,AX,ABM,AT2V=2.**R_,2.**J,2.**A6,2.**d,2.**W,2.**BM,2.**T2
	def AE(nums):
		D_=1
		for x in nums:D_*=x
		E_=[]
		for pr,ch in AA:
			g=math.gcd(D_,pr)
			if g>1:E_+=[q_ for q_ in ch if g%q_==0]
		I_=J_=I2=0;K_=L_=K2=0.
		for B_ in nums:
			mb=log2(B_);K_+=AR(floor(mb));L_+=AP(ceil(mb));K2+=AT2(floor(mb))
			N1=N2=C_=B_;O1=P1=0
			for q_ in E_:
				if C_%q_==0:
					while C_%q_==0:
						C_//=q_
						if q_<=AT:N1//=q_
						if q_<=ABM:N2//=q_
						if q_>AU:
							if q_<=AV:O1+=1
							elif q_<=AW:P1+=1
			if N1<=AX:
				I_+=1
				if N2<=AT2V:I2+=1
				if C_==1 and O1<=U and P1<=1:J_+=1
		return I_,K_,J_,L_,I2,K2
	sx=sz=sx2=0.;AF=AG=AF2=AH=0
	for k in range(n_lat):
		B=lattice_e(AD,k+1);seen=set();nums=[]
		for v in cands(B):
			if max(abs(a)for a in v).bit_length()>=48:continue
			m=ng(AD,v)
			if m==0 or m in seen:continue
			seen.add(m)
			ok,_,_=is_deg1_ok_and_s16(v,m)
			if ok:nums.append(m)
		I_,K_,J_,L_,I2,K2=AE(nums);AF+=I_;sx+=K_;AG+=J_;sz+=L_;AF2+=I2;sx2+=K2;AH+=len(nums)
	r1=AF/sx if sx>0 else 0.;r2=AF2/sx2 if sx2>0 else 0.;ra=AG/sz if sz>0 else 0.
	return dict(u=u_val,p=AD['p'],lattices=n_lat,kept=AH,surv_obs=AF,surv_mod=round(sx,2),surv_ratio=round(r1,4),surv_ratio_d2=round(r1/2.,4),surv2_obs=AF2,surv2_mod=round(sx2,2),surv2_ratio=round(r2,4),surv2_ratio_d2=round(r2/2.,4),ea_obs=AG,ea_mod=round(sz,2),ea_ratio=round(ra,4),ok=bool(r1<=2. and r2<=2.))
