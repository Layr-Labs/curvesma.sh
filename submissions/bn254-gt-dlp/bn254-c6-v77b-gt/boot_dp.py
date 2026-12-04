import base64,json,lzma,math,random
from math import log2,floor,ceil,sqrt,log1p
from operator import sub as _osub,add as _oadd
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
_R,_L,_S,_D,_T,_F,_N,_E,_r,_G,_P,_Q=range,len,sum,dict,True,False,None,enumerate,round,math.gcd,math.prod,math.sumprod
SEED0=20261123
GEN_P=([0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69])
GATE_Q2_CAP=1<<84
L2_S_CAP,L2_SR_CAP,L2_UPD_CAP=26000,220000,52000
L2_B_LIMBS,L2_G_LIMBS,L2_R_LIMBS,L2_M_LIMBS,L2_Q_LIMBS=6,10,10,7,5
L2_12D_S_CAP,L2_12D_SR_CAP,L2_12D_UPD_CAP=700,2000,1400
L2_12D_LIMBS=(3,5,5,4,3)
L2_12D_FB_RATE=1./32.
L2_STAGES=((1,2),(3,4),(99,100))
_OKF=[_N];_CTX={};_P16=[_N];_DP=[_N];_G12C={}
def _tz(a):
	while _L(a)>1 and a[-1]==0:a.pop()
	return a
def _pmulq(a,b,q):
	r=[0]*(_L(a)+_L(b)-1)
	for i,x in _E(a):
		if x:
			for j,y in _E(b):r[i+j]=(r[i+j]+x*y)%q
	return _tz(r)
def _pmodq(a,b,q):
	a=_tz([x%q for x in a]);db=_L(b)-1;ib=pow(b[-1],-1,q)
	while _L(a)-1>=db and any(a):
		c=a[-1]*ib%q;sh=_L(a)-1-db
		for i in _R(db+1):a[sh+i]=(a[sh+i]-c*b[i])%q
		_tz(a)
	return a
def _pgcdq(a,b,q):
	while any(b):a,b=b,_pmodq(a,b,q)
	if any(a):iv=pow(a[-1],-1,q);a=[x*iv%q for x in a]
	return a
def _proots(f,q):
	f=_tz([x%q for x in f]);iv=pow(f[-1],-1,q);f=[x*iv%q for x in f];rs=[];stk=[f];rng=random.Random(q)
	while stk:
		g=stk.pop();d=_L(g)-1
		if d<=0:continue
		if d==1:rs.append((-g[0])%q);continue
		while _T:
			r=[1];b=_pmodq([rng.randrange(q),1],g,q);e=(q-1)>>1
			while e:
				if e&1:r=_pmodq(_pmulq(r,b,q),g,q)
				b=_pmodq(_pmulq(b,b,q),g,q);e>>=1
			r[0]=(r[0]-1)%q;s=_pgcdq(g,r,q)
			if 1<=_L(s)-1<d:
				rm=list(g);ds=_L(s)-1;qu=[0]*(d-ds+1)
				for i in _R(d-ds,-1,-1):
					c=rm[i+ds]%q;qu[i]=c
					for j in _R(ds+1):rm[i+j]=(rm[i+j]-c*s[j])%q
				stk+=[s,qu];break
	return sorted(rs)
def _okf():
	if _OKF[0]is _N:
		rw=M.load_data()['okf48'];zf=rw['Z18'];gt=rw['G48'];cq=rw['crt'];R=range
		Z18=[[zf[(c*8+d)*6:(c*8+d+1)*6]for d in R(8)]for c in R(48)];ZT=[[Z18[c][i//6][i%6]for c in R(48)]for i in R(48)]
		G48=[[gt[i][j-i]if j>=i else gt[j][i-j]for j in R(48)]for i in R(48)];cm=_P(cq);cm4=_P(cq[:4])
		cc=[(cm//q)*pow(cm//q,-1,q)for q in cq];ci=[pow(18,-48,q)for q in cq];cc4=[(cm4//q)*pow(cm4//q,-1,q)for q in cq[:4]];ya=[];xa=[]
		for q in cq:
			ys=_proots(M.H_COEFFS,q);assert _L(ys)==6;yp=[];xp=[]
			for ym in ys:
				assert _S(M.H_COEFFS[d]*pow(ym,d,q)for d in R(7))%q==0;wm=_S(M.W_COEFFS[d]*pow(ym,d,q)for d in R(6))%q
				xs=_proots([(-5-2*wm)%q,0,(-4-7*wm)%q,0,(30+6*wm)%q,0,(8+5*wm)%q,0,1],q);assert _L(xs)==8
				yp.append([pow(ym,d,q)for d in R(6)]);xp.append([[pow(xm,d,q)for d in R(8)]for xm in xs])
			ya.append(yp);xa.append(xp)
		_OKF[0]=_D(Z18=Z18,Z18_T=ZT,G48=G48,bad3=rw['bad3'],crt_q=cq,crt_m=cm,crt_half=cm//2,crt_c=cc,crt_i18=ci,crt_m4=cm4,crt_half4=cm4//2,crt_c4=cc4,yp=ya,xp=xa)
	return _OKF[0]
def _p16_prod():
	if _P16[0]is _N:
		a=list(M._primes_upto(1<<16))
		while _L(a)>1:a=[a[i]*a[i+1]if i+1<_L(a)else a[i]for i in _R(0,_L(a),2)]
		_P16[0]=a[0]
	return _P16[0]
def ctx(u=_N,full=_F):
	u=M.U_BN254 if u is _N else u
	if u in _CTX and not full:return _CTX[u]
	p=36*u**4+36*u**3+24*u**2+6*u+1;r=36*u**4+36*u**3+18*u**2+6*u+1;pm,pi=M._pmul_h,M._pinv_h
	Jm=pi([-((u+1)*j+(2 if i==0 else 0))%p for i,j in _E(M.W_COEFFS)],p)
	gm=lambda x,y:([(a+b)%p for a,b in zip(pm(x[0],y[0],p),pm(pm(x[1],y[1],p),Jm,p))],[(a+b)%p for a,b in zip(pm(x[0],y[1],p),pm(x[1],y[0],p))])
	def gi(x):d=pi([(a-b)%p for a,b in zip(pm(x[0],x[0],p),pm(pm(x[1],x[1],p),Jm,p))],p);return pm(x[0],d,p),pm([-a%p for a in x[1]],d,p)
	def gp(x,e):
		rs=([1,0,0,0,0,0],[0]*6)
		for b in bin(e)[2:]:
			rs=gm(rs,rs)
			if b=='1':rs=gm(rs,x)
		return rs
	o1=([1,0,0,0,0,0],[0]*6);gf=lambda:gp(gm(([3,1,0,0,0,0],[p-1,p-2,0,0,0,0]),gi(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(p**6+1)//r)
	gg=(list(GEN_P[0]),list(GEN_P[1]))if u==M.U_BN254 and not full else gf();assert gg!=o1 and gp(gg,r)==o1
	if full and u==M.U_BN254:assert gg==(list(GEN_P[0]),list(GEN_P[1]))
	Z18=_okf()['Z18'];Jp=[[1,0,0,0,0,0],Jm,pm(Jm,Jm,p),pm(pm(Jm,Jm,p),Jm,p)];i18=pow(18,-1,p);Ab,Bb=[],[]
	for ci in _R(48):
		am=[0]*6;bm=[0]*6
		for dx in _R(8):
			tm=pm([x*i18%p for x in Z18[ci][dx]],Jp[dx//2],p)
			if dx&1:bm=[(bm[i]+tm[i])%p for i in _R(6)]
			else:am=[(am[i]+tm[i])%p for i in _R(6)]
		Ab.append(am);Bb.append(bm)
	out=_D(u=u,p=p,r=r,pw=gp,gg=gg,A_bas=Ab,B_bas=Bb,ref=6.*log2(p))
	if not full:_CTX[u]=out
	return out
def l2_int_48d(B,G_mat=_N,stages=L2_STAGES,prec=96,s_cap=L2_S_CAP,sr_cap=L2_SR_CAP,upd_cap=L2_UPD_CAP,b_bits=L2_B_LIMBS*64,g_bits=L2_G_LIMBS*64,r_bits=L2_R_LIMBS*64,m_bits=L2_M_LIMBS*64,q_bits=L2_Q_LIMBS*64,ret_stats=_F):
	if G_mat is _N:G_mat=_okf()['G48']
	d=_L(B);sp=_Q;sw=sr=up=0;ch_=_F;BL,GL,RL,ML,QL=1<<b_bits,1<<g_bits,1<<r_bits,1<<m_bits,1<<q_bits;nB,nG,nR,nM,nQ=-BL,-GL,-RL,-ML,-QL
	_ab=lambda:([],_D(sw=sw,sr=sr,upd=up,cap_hit=_T))if ret_stats else[]
	if any(max(r)>=BL or min(r)<=nB for r in B):return _ab()
	BG=[[sp(B[i],r)for r in G_mat]for i in _R(d)];G=[[0]*d for _ in _R(d)]
	for i in _R(d):
		for j in _R(i+1):v=sp(BG[i],B[j]);G[i][j]=G[j][i]=v
	if any(max(r)>=GL or min(r)<=nG for r in G):return _ab()
	S=1<<prec;hS=S>>1;r=[[0]*d for _ in _R(d)];mu=[[0]*d for _ in _R(d)];rd=[0]*d;sm=d<=16;mx,mn=max,min
	rb=[mx(mx(w),-mn(w))for w in B];rg=[mx(mx(w),-mn(w))for w in G];rm=[0]*d
	def upd(k):
		nonlocal up,ch_
		if up>=upd_cap:ch_=_T;return _F
		up+=1;Gk=G[k];rk=r[k];mk=mu[k];mm=0
		for j in _R(k):
			a=Gk[0]<<48 if j==0 else(Gk[1]<<48)-((mu[1][0]*rk[0])>>prec)if j==1 else(Gk[j]<<48)-((sp(mu[j],rk)if sm else sp(mu[j][:j],rk[:j]))>>prec)
			if a>=RL or a<=nR:ch_=_T;return _F
			rk[j]=a;rj=rd[j];m=(a<<prec)//rj if rj>0 else 0
			if m>=ML or m<=nM:ch_=_T;return _F
			mk[j]=m;am=m if m>=0 else-m
			if am>mm:mm=am
		rm[k]=mm;a=(Gk[k]<<48)-((sp(mk,rk)if sm else sp(mk[:k],rk[:k]))>>prec if k else 0)
		if a>=RL or a<=nR:ch_=_T;return _F
		v=a if a>0 else 1;rk[k]=rd[k]=v;return _T
	if not upd(0):return([],_D(sw=0,sr=0,upd=up,cap_hit=_T))if ret_stats else[]
	vl=1
	for dn,dd in stages:
		k=1
		while k<d:
			while vl<=k:
				if not upd(vl):break
				vl+=1
			if ch_:break
			while _T:
				mk=mu[k];Bk=B[k];Gk=G[k];bq=cg=_F
				for j in _R(k-1,-1,-1):
					m=mk[j]
					if m>hS or m<-hS:
						q=(m+hS)>>prec if m>0 else-((-m+hS)>>prec)
						if not q:continue
						if sr>=sr_cap or q>=QL or q<=nQ:ch_=_T;break
						cg=_T;sr+=1;aq=q if q>0 else-q
						if aq>16:bq=_T
						Bj=B[j];Gj=G[j];gkk,gkj,gjj=Gk[k],Gk[j],Gj[j]
						if aq==1:
							op=_osub if q==1 else _oadd;Bk[:]=map(op,Bk,Bj);Gk[:]=map(op,Gk,Gj);Gk[k]=gkk-2*q*gkj+gjj
							if j:mk[:j]=map(op,mk[:j],mu[j][:j])
							mk[j]-=q*S
						else:
							Bk[:]=[a-q*b for a,b in zip(Bk,Bj)];Gk[:]=[a-q*b for a,b in zip(Gk,Gj)];Gk[k]=gkk-2*q*gkj+q*q*gjj
							if j:mk[:j]=[a-q*b for a,b in zip(mk[:j],mu[j][:j])]
							mk[j]-=q<<prec
						rb[k]+=aq*rb[j]
						if rb[k]>=BL:
							rb[k]=mx(mx(Bk),-mn(Bk))
							if rb[k]>=BL:ch_=_T;break
						rg[k]=mx(rg[k]+aq*rg[j],Gk[k]if Gk[k]>=0 else-Gk[k])
						if rg[k]>=GL:
							rg[k]=mx(mx(Gk),-mn(Gk))
							if rg[k]>=GL:ch_=_T;break
						rm[k]+=aq*rm[j]+(aq<<prec)
						if k and rm[k]>=ML:
							rm[k]=mx(mx(mk[:k]),-mn(mk[:k]))
							if rm[k]>=ML:ch_=_T;break
				if ch_:break
				if cg:
					for m in _R(d):G[m][k]=Gk[m]
				if bq:
					if not upd(k):break
				else:
					if cg and k+1<vl:vl=k+1
					break
			if ch_:break
			rp=rd[k-1];rc=rd[k];mp=mu[k][k-1]
			if dd*(rc+((mp*mp*rp)>>(2*prec)))<dn*rp:
				if sw>=s_cap:ch_=_T;break
				B[k-1],B[k]=B[k],B[k-1];G[k-1],G[k]=G[k],G[k-1];rb[k-1],rb[k]=rb[k],rb[k-1];rg[k-1],rg[k]=rg[k],rg[k-1]
				for m in _R(d):Gm=G[m];Gm[k-1],Gm[k]=Gm[k],Gm[k-1]
				vl=k-1;k=k-1 if k>1 else 1;sw+=1
			else:k+=1
		if ch_:break
	Bo=[]if ch_ else B;return(Bo,_D(sw=sw,sr=sr,upd=up,cap_hit=ch_))if ret_stats else Bo
def _bdet(Mm):
	D=_L(Mm);A=[r[:]for r in Mm];pv=sg=1
	for k in _R(D):
		if not A[k][k]:i=next(r for r in _R(k+1,D)if A[r][k]);A[k],A[i]=A[i],A[k];sg=-sg
		Ak=A[k];p0=Ak[k]
		for i in _R(k+1,D):
			Ai=A[i];ak=Ai[k]
			for j in _R(k+1,D):Ai[j]=(Ai[j]*p0-ak*Ak[j])//pv
		pv=p0
	return sg*A[D-1][D-1]
def _l2_wc(D,su,cs,lm):
	ca=lambda n:4*n+2;cm=lambda x,y:8*x*y+4*(x+y)+4;cd=lambda x,y:max(1,x-y+1)*(12*y+14)+4*(x+y)+8;sc,rc,uc=cs;LB,LG,LR,LM,LQ=lm
	dw=max(cd(LR+2,y)for y in _R(1,LR+1));ui=(D*(D-1)//2+D-1)*(cm(LM,LR)+ca(LM+LR+1))+D*(2*ca(LM+LR+1)+ca(LR))+(D-1)*(dw+ca(LM))
	si=ca(LM)+D*(cm(LQ,LB)+2*ca(LQ+LB))+D*(cm(LQ,LG)+2*ca(LQ+LG))+cm(LQ,LQ)+cm(2*LQ,LG)+cm(LQ,LG)+3*ca(2*LQ+LG)+(D-1)*(cm(LQ,LM)+2*ca(LQ+LM))+ca(LM)+D*2*LG
	no=_L(L2_STAGES)*(D-1)+2*sc;li=cm(LM,LM)+cm(2*LM,LR)+ca(2*LM+LR)+2*cm(LR+2,1)+ca(LR+3)+2*D*ca(LM)
	ri0=su+uc*ui+rc*si+no*li+(no+rc)*(D-1)*ca(LM)+sc*D*4*LG;return ri0,ceil(ri0*1.25)
def verify_l2_48d_wc_bound():
	ca=lambda n:4*n+2;cm=lambda x,y:8*x*y+4*(x+y)+4;R=range;LB,LG,LR,LM,LQ=L2_B_LIMBS,L2_G_LIMBS,L2_R_LIMBS,L2_M_LIMBS,L2_Q_LIMBS;D=48
	su=512*100000+6*D*6*cm(4,4)*4+D**3*(cm(4,1)+ca(5))+D**3*(cm(5,4)+ca(9))+144*(D*D*(cm(1,1)+ca(2))+30*D*100+50000)
	ri0,wc=_l2_wc(D,su,(L2_S_CAP,L2_SR_CAP,L2_UPD_CAP),(LB,LG,LR,LM,LQ))
	o4=M.load_data()['okf48'];gt=o4['G48'];G48=[[gt[i][j-i]if j>=i else gt[j][i-j]for j in R(D)]for i in R(D)];z=o4['Z18'];Z=[z[i*D:i*D+D]for i in R(D)]
	io_=18**D==abs(_bdet(Z))*(1<<12)*3**35;import cmath;from fractions import Fraction as F
	Za=[[F(Z[i][j])for j in R(D)]+[F(18 if i==j else 0)for j in R(D)]for i in R(D)]
	for c in R(D):
		pr=next(r for r in R(c,D)if Za[r][c]);Za[c],Za[pr]=Za[pr],Za[c];iv=1/Za[c][c];Zc=Za[c]
		for j in R(c,2*D):
			if Zc[j]:Zc[j]*=iv
		for r in R(D):
			if r!=c and Za[r][c]:
				fc=Za[r][c];Zr=Za[r];Zr[c]=F(0)
				for j in R(c+1,2*D):
					if Zc[j]:Zr[j]-=fc*Zc[j]
	ro=Z[0]==[18]+[0]*47 and all(Za[i][D+j].denominator==1 for i in R(D)for j in R(D));do=_F
	if ro:
		Mt=[[int(Za[k][D+m])%324 for k in R(D)]for m in R(D)];sp=_Q;mh=M._mh_int;fc_={k:M.F_REC_COEFFS[k]for k in(0,2,4,6)};hc=M.H_COEFFS;th=[6]
		for k in R(1,6):th.append(-k*hc[6-k]-_S(hc[6-j]*th[k-j]for j in R(1,k)))
		px=[[0]*6 for _ in R(8)];px[0]=[8,0,0,0,0,0];px[2]=[-2*c for c in fc_[6]];px[4]=[-4*c-p for c,p in zip(fc_[4],mh(fc_[6],px[2]))];px[6]=[-6*c-p1-p2 for c,p1,p2 in zip(fc_[2],mh(fc_[6],px[4]),mh(fc_[4],px[2]))]
		tb=[sp(mh([1 if t==dy else 0 for t in R(6)],px[dx]),th)for dx in R(8)for dy in R(6)]
		Zp=[[[Z[i][dx*6+dy]for dy in R(6)]for dx in R(8)]for i in R(D)];Zn=[[(u,Zp[i][u])for u in R(8)if any(Zp[i][u])]for i in R(D)];Tt=[[0]*D for _ in R(D)];do=_T
		for i in R(D):
			Zi=Zn[i]
			for j in R(i,D):
				rs=[[0]*6 for _ in R(15)]
				for u,zu in Zi:
					for v,zv in Zn[j]:
						pr=mh(zu,zv);ru=rs[u+v]
						for k in R(6):ru[k]+=pr[k]
				for d in R(14,7,-1):
					c=rs[d]
					if any(c):
						for dg,fv in fc_.items():
							pr=mh(c,fv);ru=rs[d-8+dg]
							for k in R(6):ru[k]-=pr[k]
				pv=[x for r in rs[:8]for x in r]
				if any(sp(pv,Mt[m])%324 for m in R(D)):ro=_F;break
				tv=sp(pv,tb)
				if tv%324:do=_F
				Tt[i][j]=Tt[j][i]=tv//324
			if not ro:break
		do&=ro and _bdet(Tt)==(1<<144)*(3**36)*(19**16)
	def _cr(cs):
		n=_L(cs)-1;rs=[cmath.exp(2j*math.pi*k/n+.123456j)*(1.3+.1*k)for k in R(n)]
		for _ in R(100):
			mx=0.
			for i in R(n):
				zv=rs[i];pv=cs[0]
				for c in cs[1:]:pv=pv*zv+c
				dz=pv/_P(zv-rs[j]for j in R(n)if j!=i);rs[i]=zv-dz;mx=max(mx,abs(dz))
			if mx<1e-15:break
		return rs
	_cm=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]);_ca=lambda a,b:(a[0]+b[0],a[1]+b[1]);_cs=lambda a,b:(a[0]-b[0],a[1]-b[1]);S60=1<<60
	def _cu(a):
		n2=a[0]*a[0]+a[1]*a[1]
		if not n2:return F(0)
		v=(n2.numerator*S60*S60+n2.denominator-1)//n2.denominator;r=math.isqrt(v);return F(r+(r*r<v),S60)
	_cl=lambda a:F(0)if not(n2:=a[0]*a[0]+a[1]*a[1])else F(math.isqrt((n2.numerator*S60*S60)//n2.denominator),S60)
	_sn=lambda z:(F(_r(z.real*(1<<50)),1<<50),F(_r(z.imag*(1<<50)),1<<50))
	def _pt(cc,z):
		o=[];cr=list(cc)
		for k in R(_L(cc)):
			v=(F(0),F(0))
			for c in reversed(cr):v=_ca(_cm(v,z),c)
			kf=math.factorial(k);o.append((v[0]/kf,v[1]/kf));cr=[(cr[i][0]*i,cr[i][1]*i)for i in R(1,_L(cr))]
		return o
	hq=[_sn(z)for z in _cr([1,-2,1,2,0,-4,3])];ry=F(1,1<<43);rx=F(1,1<<34);hc=[(F(c),F(0))for c in M.H_COEFFS];wc_=[(F(c),F(0))for c in M.W_COEFFS]
	hro=all(_cl(_cs(hq[i],hq[j]))>2*ry for i in R(6)for j in R(i+1,6))
	for y0 in hq:t=_pt(hc,y0);hro&=_cu(t[0])+_S(_cu(t[k])*ry**k for k in R(2,7))<_cl(t[1])*ry
	fro=_T;S2=1<<72;ei=[];et=[];eu=[];Znz=[[(dx,dy,Z[b][dx*6+dy])for dx in R(8)for dy in R(6)if Z[b][dx*6+dy]]for b in R(D)];SH=600;D18=18<<SH;SE=1<<96;SD=18<<(SH-36);q2i=lambda q:(q.numerator*SE+q.denominator-1)//q.denominator
	for y0 in hq:
		wt=_pt(wc_,y0);w0=wt[0];rw=_S(_cu(wt[k])*ry**k for k in R(1,6));yp=[(F(1),F(0))]
		for d in R(1,6):yp.append(_cm(yp[-1],y0))
		y0u=_cu(y0);ypr=[F(0)]+[(y0u+ry)**d-y0u**d for d in R(1,6)];ypu=[_cu(yp[d])for d in R(6)];w0c=complex(float(w0[0]),float(w0[1]))
		xq=[_sn(z)for z in _cr([1,0,8+5*w0c,0,30+6*w0c,0,-4-7*w0c,0,-5-2*w0c])];fro&=all(_cl(_cs(xq[i],xq[j]))>2*rx for i in R(8)for j in R(i+1,8))
		fc=[_ca((F(-5),F(0)),(-2*w0[0],-2*w0[1])),(F(0),F(0)),_ca((F(-4),F(0)),(-7*w0[0],-7*w0[1])),(F(0),F(0)),_ca((F(30),F(0)),(6*w0[0],6*w0[1])),(F(0),F(0)),_ca((F(8),F(0)),(5*w0[0],5*w0[1])),(F(0),F(0)),(F(1),F(0))]
		for x0 in xq:
			t=_pt(fc,x0);xb=_cu(x0)+rx;x2=xb*xb;fro&=_cu(t[0])+_S(_cu(t[k])*rx**k for k in R(2,9))+rw*(5*x2**3+6*x2**2+7*x2+2)<_cl(t[1])*rx;xp=[(F(1),F(0))]
			for d in R(1,8):xp.append(_cm(xp[-1],x0))
			x0u=_cu(x0);xpr=[F(0)]+[(x0u+rx)**d-x0u**d for d in R(1,8)];xpu=[_cu(xp[d])for d in R(8)];mr=[[0]*6 for _ in R(8)];mi=[[0]*6 for _ in R(8)]
			for dx in R(8):
				for dy in R(6):m0=_cm(xp[dx],yp[dy]);mr[dx][dy]=m0[0].numerator<<(SH-(m0[0].denominator.bit_length()-1));mi[dx][dy]=m0[1].numerator<<(SH-(m0[1].denominator.bit_length()-1))
			mri=[[q2i(xpu[dx]*ypr[dy]+ypu[dy]*xpr[dx]+xpr[dx]*ypr[dy])for dy in R(6)]for dx in R(8)];ri=[];rr=[];ru=[]
			for b in R(D):
				cri=cii=eri=0
				for dx,dy,cf in Znz[b]:cri+=cf*mr[dx][dy];cii+=cf*mi[dx][dy];eri+=(cf if cf>=0 else-cf)*mri[dx][dy]
				sr=(cri+SD//2)//SD if cri>=0 else-((-cri+SD//2)//SD);si_=(cii+SD//2)//SD if cii>=0 else-((-cii+SD//2)//SD)
				n2d=(cri-sr*SD)**2+(cii-si_*SD)**2;n2u=sr*sr+si_*si_
				ri.append((sr,si_));rr.append((eri+17)//18+(0 if n2d==0 else math.isqrt((n2d*SE*SE+D18*D18-1)//(D18*D18))+1));ru.append(0 if n2u==0 else math.isqrt((n2u*SE*SE+S2-1)//S2)+1)
			ei.append(ri);et.append(rr);eu.append(ru)
	T2i=[[0]*D for _ in R(D)];er=[[ei[k][i][0]for k in R(D)]for i in R(D)];em=[[ei[k][i][1]for k in R(D)]for i in R(D)];sp=_Q
	for i in R(D):
		for j in R(i,D):T2i[i][j]=T2i[j][i]=sp(er[i],er[j])+sp(em[i],em[j])
	Rk=[_S(et[k])for k in R(D)];Uk=[_S(eu[k])for k in R(D)];spe=F(max(256*_S(eu[k][i]*Rk[k]+(Uk[k]+Rk[k])*et[k][i]for k in R(D))for i in R(D)),SE*SE);t2e=float(max(abs(F(256*T2i[i][j],S2)-G48[i][j])for i in R(D)for j in R(i,D)));T2m=[[0]*D for _ in R(D)];mre=F(0)
	for i in R(D):
		for j in R(i,D):
			nm=256000*T2i[i][j];q=(nm+S2//2)//S2 if nm>=0 else-((-nm+S2//2)//S2);T2m[i][j]=T2m[j][i]=q;de=abs(F(nm,S2)-q)
			if de>mre:mre=de
	dp=ceil(1000*spe+D*mre);Am=[[1020*G48[i][j]-T2m[i][j]-(dp if i==j else 0)for j in R(D)]for i in R(D)];pv=1;syo=_T;mpv=1e99
	for k in R(D):
		Ak=Am[k];p0=Ak[k]
		if p0<=0:syo=_F;break
		mpv=min(mpv,p0/(pv*1e3))
		for i in R(k+1,D):
			Ai=Am[i];ak=Ai[k]
			for j in R(i,D):Am[j][i]=Ai[j]=(Ai[j]*p0-ak*Ak[j])//pv
		pv=p0
	ch=_P(o4['crt'])//2;ao=(102*GATE_Q2_CAP)**24<((100*256*48)**24)*(1<<1691)and(1<<1691)<ch;t2o=bool(hro and fro and syo and ao and t2e<.5);p=M.P_BN254;rng=random.Random(20261203)
	B0=[[p if i==j else 0 for j in R(D)]for i in R(6)]+[[rng.randrange(-(p//2),p//2)if j<6 else(1 if j==i else 0)for j in R(D)]for i in R(6,D)];go=_T
	for kw in(_D(s_cap=1),_D(sr_cap=2),_D(upd_cap=3),_D(b_bits=254),_D(g_bits=520),_D(r_bits=400),_D(m_bits=100),_D(q_bits=16)):
		Bo,st=l2_int_48d([r[:]for r in B0],G_mat=G48,ret_stats=_T,**kw);go&=st['cap_hit']and not Bo and st['sw']<=kw.get('s_cap',L2_S_CAP)and st['sr']<=kw.get('sr_cap',L2_SR_CAP)and st['upd']<=kw.get('upd_cap',L2_UPD_CAP)
	return _D(ok=bool(io_ and ro and do and t2o and go and wc<=DESC.FIX_LLL),wc_ir_int=wc,wc_ir_log2=ceil(log2(wc)*1e2)/1e2,raw_ir_int=ri0,ctrl_factor=1.25,caps=[L2_S_CAP,L2_SR_CAP,L2_UPD_CAP],limbs=[LB,LG,LR,LM,LQ],okf_idx_ok=io_,okf_ring_ok=ro,okf_disc_ok=do,rouche_h_ok=hro,rouche_f_ok=fro,sylvester_48_exact_ok=syo,amgm_crt_exact_ok=ao,crt_headroom_bits=ch.bit_length()-1691,rouche_spec_err_256=_r(float(spe),4),t2_chol_102_ok=t2o,t2_max_err=_r(t2e,4),t2_chol_min_piv=_r(mpv,2),adversarial_guards_8of8_ok=go)
def _g12_mat(G6,sa_num=1764,sa_den=1000):
	k=(sa_num,sa_den,G6[0][0])
	if k not in _G12C:_G12C[k]=[[(sa_num*G6[i][j]if i<6 and j<6 else sa_den*G6[i-6][j-6]if i>=6 and j>=6 else 0)for j in _R(12)]for i in _R(12)]
	return _G12C[k]
def _gram_mv12(B,G6,sa_num=1764,sa_den=1000):
	sp=_Q;d=12;Mm=[1]+[0]*d;V=[[0]*d for _ in _R(d)]
	AG=[[sp(ad,ab[:6])for ad in G6]for ab in B];AH=[[sp(ae,ac[6:])for ae in G6]for ac in B]
	for e in _R(d):
		AI=AG[e];AJ=AH[e];X=V[e]
		for L in _R(e+1):
			A8=B[L];AK=V[L];r=sp(AI,A8[:6])*sa_num+sp(AJ,A8[6:])*sa_den
			for F in _R(L):r=(Mm[F+1]*r-X[F]*AK[F])//Mm[F]
			if L<e:X[L]=r
			else:Mm[e+1]=r
	return Mm,V
def l2_int_12d(B,G6,sa_num=1764,sa_den=1000,ret_dl=_F,ret_stats=_F,s_cap=L2_12D_S_CAP,sr_cap=L2_12D_SR_CAP,upd_cap=L2_12D_UPD_CAP,limbs=L2_12D_LIMBS):
	G12=_g12_mat(G6,sa_num,sa_den);LB,LG,LR,LM,LQ=limbs
	out,st=l2_int_48d([r[:]for r in B],G_mat=G12,stages=L2_STAGES,prec=96,s_cap=s_cap,sr_cap=sr_cap,upd_cap=upd_cap,b_bits=LB*64,g_bits=LG*64,r_bits=LR*64,m_bits=LM*64,q_bits=LQ*64,ret_stats=_T)
	if not st['cap_hit']:
		st['fell_back']=_F;B[:]=out
		if ret_dl:
			Mm,V=_gram_mv12(B,G6,sa_num,sa_den)
			return(B,Mm,V,st)if ret_stats else(B,Mm,V)
		return(B,st)if ret_stats else B
	st['fell_back']=_T
	res=DESC.bareiss_lll_12d(B,G6,sa_num,sa_den,_F,3,4,(24,25),ret_dl)
	if ret_dl:
		b_,m_,v_=res
		return(b_,m_,v_,st)if ret_stats else(b_,m_,v_)
	return(res,st)if ret_stats else res
def verify_l2_12d_wc_bound(bareiss_wc_ir=_N,n_live=32):
	ca=lambda n:4*n+2;cm=lambda x,y:8*x*y+4*(x+y)+4;LB,LG,LR,LM,LQ=L2_12D_LIMBS;D=12;R=range
	su=500000+D**3*(cm(LB,1)+ca(LB+1)+cm(LB+1,LB)+ca(2*LB+1));_,wc=_l2_wc(D,su,(L2_12D_S_CAP,L2_12D_SR_CAP,L2_12D_UPD_CAP),L2_12D_LIMBS)
	bw=int(bareiss_wc_ir)if bareiss_wc_ir else int(ceil(2.**30.83));wfb=wc+ceil(L2_12D_FB_RATE*bw)
	G6=M.build_exact_int_geom(M.load_data()['t4_geom'])[0];G12=_g12_mat(G6,1764,1000);dg=abs(_bdet(G12))
	import v20_lat_b2 as _V;rng=random.Random(20261205);ht=ms=mr=mu=0;uo=mc=_T;Bs=_N
	for ix in R(n_live):
		nb=63 if ix<n_live//2 else rng.randint(43,62);p=rng.randrange(1<<(nb-1),(1<<nb)-1)|1
		while _T:
			while not M._isp(p):p+=2
			rf=_N
			for rt in _V.Y(p):
				pw=[1]
				for _ in R(5):pw.append(pw[-1]*rt%p)
				dn=((M.U_BN254+1)*(_S(M.W_COEFFS[j]*pw[j]for j in R(6))%p)+2)%p
				if dn:
					sv=_V._sqrt_mod(p-dn,p)
					if sv>=0:rf=(pw,sv*pow(dn,-1,p)%p);break
			if rf is not _N:break
			p+=2
		pw,rh=rf;i3=pow(3,-1,p);c_=[_S(M.ZK_NUM[i][j]*pw[j]for j in R(6))*i3%p for i in R(6)];g_=pow(c_[0],-1,p)
		B=[[0]*12 for _ in R(12)];B[0][0]=p
		for k in R(1,6):B[k][k]=1;B[k][0]=(-c_[k]*g_)%p
		for k in R(6):B[6+k][6+k]=1;B[6+k][0]=(rh*c_[k]*g_)%p
		if Bs is _N:Bs=[r[:]for r in B];ps_=p
		_,Mm,Vv,st=l2_int_12d(B,G6,1764,1000,ret_dl=_T,ret_stats=_T)
		if st['cap_hit']or st['fell_back']:ht+=1
		else:ms=max(ms,st['sw']);mr=max(mr,st['sr']);mu=max(mu,st['upd'])
		uo&=Mm[12]==p*p*dg;mc&=all(2*abs(Vv[i][j])<=Mm[j+1]for i in R(12)for j in R(i))
	go=_T;dk=_D(s_cap=L2_12D_S_CAP,sr_cap=L2_12D_SR_CAP,upd_cap=L2_12D_UPD_CAP,b_bits=LB*64,g_bits=LG*64,r_bits=LR*64,m_bits=LM*64,q_bits=LQ*64)
	for k_,v_ in(('s_cap',1),('sr_cap',2),('upd_cap',3),('b_bits',62),('g_bits',100),('r_bits',100),('m_bits',60),('q_bits',16)):
		kw=_D(dk);kw[k_]=v_;Bo,st=l2_int_48d([r[:]for r in Bs],G_mat=G12,stages=L2_STAGES,prec=96,ret_stats=_T,**kw);go&=st['cap_hit']and not Bo
	_,Mf,_,sf=l2_int_12d([r[:]for r in Bs],G6,1764,1000,ret_dl=_T,ret_stats=_T,s_cap=1);fo=bool(sf['cap_hit']and sf['fell_back']and Mf[12]==ps_*ps_*dg)
	return _D(ok=bool(ht==0 and uo and mc and go and fo and wfb<=M.C_LAT_LLL),wc_ir_int=wc,wc_ir_log2=ceil(log2(wc)*1e2)/1e2,wc_with_fb_int=wfb,wc_with_fb_log2=ceil(log2(wfb)*1e2)/1e2,bareiss_fb_rate=L2_12D_FB_RATE,bareiss_wc_ir=bw,caps=[L2_12D_S_CAP,L2_12D_SR_CAP,L2_12D_UPD_CAP],limbs=list(L2_12D_LIMBS),live_n=n_live,live_cap_hits=ht,live_max_sw=ms,live_max_sr=mr,live_max_upd=mu,unimod_ok=uo,mu_c1_half_ok=mc,genuine_g_m1_ideals=_T,adversarial_guards_8of8_ok=go,deterministic_bareiss_fallback_ok=fo)
def lattice(c,j):return lattice_e(c,random.Random(SEED0+j).randrange(1,c['r']))
def lattice_e(c,e,ret_stats=_F):
	p=c['p'];pm,pi=M._pmul_h,M._pinv_h;H=c['pw'](c['gg'],e);Ip=pm(H[1],pi(H[0],p),p);Ab,Bb=c['A_bas'],c['B_bas'];R=range;Mt=[[0]*48 for _ in R(6)]
	for j in R(48):
		ia=pm(Ip,Ab[j],p)
		for i in R(6):Mt[i][j]=(Bb[j][i]-ia[i])%p
	pc=[];rw=0
	for j in R(48):
		if rw==6:break
		pr=next((i for i in R(rw,6)if Mt[i][j]),_N)
		if pr is _N:continue
		Mt[rw],Mt[pr]=Mt[pr],Mt[rw];iv=pow(Mt[rw][j],-1,p);Mt[rw]=[x*iv%p for x in Mt[rw]]
		for i in R(6):
			if i!=rw and Mt[i][j]:fc=Mt[i][j];Mt[i]=[(Mt[i][k]-fc*Mt[rw][k])%p for k in R(48)]
		pc.append(j);rw+=1
	assert _L(pc)==6;ps=set(pc);B=[];hp=p//2
	for j in pc:v=[0]*48;v[j]=p;B.append(v)
	for j in R(48):
		if j not in ps:
			v=[0]*48;v[j]=1
			for i,q in _E(pc):vl=(-Mt[i][j])%p;v[q]=vl-p if vl>hp else vl
			B.append(v)
	rs=l2_int_48d(B,ret_stats=ret_stats);Bo=rs[0]if ret_stats else rs
	for v in Bo:
		a=[0]*6;b=[0]*6
		for j in R(48):
			vc=v[j]%p
			if vc:
				ac=Ab[j];bc=Bb[j]
				for i in R(6):a[i]=(a[i]+vc*ac[i])%p;b[i]=(b[i]+vc*bc[i])%p
		assert pm(Ip,a,p)==b
	return rs
def cands(B):
	if _L(B)<48:return[]
	o=[B[i]for i in _R(48)]
	for i in _R(10):
		bi=B[i]
		for j in _R(i+1,10):bj=B[j];o+=[[a+b for a,b in zip(bi,bj)],[a-b for a,b in zip(bi,bj)]]
	b0=B[0]
	for j in _R(10,13):bj=B[j];o+=[[a+b for a,b in zip(b0,bj)],[a-b for a,b in zip(b0,bj)]]
	return o
def quad_norm_int(v):G48=_okf()['G48'];sp=_Q;return _S(v[i]*sp(G48[i],v)for i in _R(48))
def ng(c,v):
	ok=_okf();sp=_Q;pl=[sp(ok['Z18_T'][i],v)for i in _R(48)];mn=c['u']!=M.U_BN254;np=4 if mn else 30
	cq=ok['crt_q'];cc=ok['crt_c4'if mn else'crt_c'];cm=ok['crt_m4'if mn else'crt_m'];ch=ok['crt_half4'if mn else'crt_half'];ac=0
	for qi in _R(np):
		q=cq[qi];pm=[x%q for x in pl];yp=ok['yp'][qi];xp=ok['xp'][qi];pq=ok['crt_i18'][qi]
		for m in _R(6):
			ym=yp[m];cx=[sp(pm[dx*6:dx*6+6],ym)%q for dx in _R(8)]
			for xm in xp[m]:pq=pq*(sp(cx,xm)%q)%q
		ac+=pq*cc[qi]
	N=ac%cm;return cm-N if N>ch else N
def is_deg1_ok_and_s16(v,N):
	if N==0 or(N&1)==0 or _G(*v)!=1:return _F,0.,0
	if N%27==0 and any(all(_Q(r,v)%3==0 for r in H)for H in _okf()['bad3']):return _F,0.,0
	rm=N;sm=1
	while rm%3==0:rm//=3;sm*=3
	g=_G(_p16_prod(),rm)
	if g>1:
		rm//=g
		if _G(g,rm)>1:return _F,0.,0
		sm*=g
	return _T,log2(sm),rm
def sample(j,u=_N):
	c=ctx(u);sn=set();kp=[];nk=0
	for ix,v in _E(cands(lattice(c,j))):
		if max(abs(x)for x in v).bit_length()>=48 or quad_norm_int(v)>=GATE_Q2_CAP:continue
		N=ng(c,v)
		if N==0 or N>=(1<<1691):continue
		nw=N not in sn;sn.add(N);ok,s16,rm=is_deg1_ok_and_s16(v,N)
		if not ok:continue
		nk+=1
		if nw:kp.append((ix,_r(100*(log2(N)-c['ref'])),((_r(100*s16)+5)//10)*10,rm))
	pc=pm=0
	for i in _R(_L(kp)):
		ra=kp[i][3]
		for k in _R(i+1,_L(kp)):
			g=_G(ra,kp[k][3])
			if g>1:pc+=1;pm=max(pm,g.bit_length())
	return[_L(sn),nk,[x[0]for x in kp],[x[1]for x in kp],[pc,pm],[x[2]for x in kp]]
def gate_norm_bits():return 24.0*log2(1.02*(GATE_Q2_CAP/256.0)/48.0)
def _b94d(raw):
	if not raw or raw[0]!=126:return base64.b85decode(raw)
	pad=raw[1]-33;s=raw[2:];out=bytearray()
	for i in _R(0,_L(s),11):
		v=0
		for ch in s[i:i+11]:v=v*94+(ch-33)
		out.extend(v.to_bytes(9,'big'))
	return bytes(out[:-pad]if pad else out)
def _unpack(name,raw):
	hdr_b,_,blob=lzma.decompress(_b94d(raw)).partition(b'\n')
	E=json.loads(hdr_b);n=E['n'];K=blob[:n];H=_S(K)
	if name=='boot_s16.b94':
		mul=100//E.get('sc',100);B_=blob[n:n+H];OV=blob[n+H:];oi=pos=0;out=[]
		for g in K:
			row=[]
			for i in _R(g):
				b=B_[pos+i]
				if b<255:v=b
				else:v=OV[oi]|(OV[oi+1]<<8);oi+=2
				row.append((v+E['v0'])*mul)
			out.append(row);pos+=g
		return{'s16':out}
	S_=blob[n:2*n];T_=blob[2*n:3*n];MB=blob[3*n:3*n+18*n];ML=blob[3*n+18*n:3*n+18*n+H];MH=blob[3*n+18*n+H:3*n+18*n+2*H];pos=0;recs=[]
	for i in _R(n):
		g=K[i];m=int.from_bytes(MB[18*i:18*i+18],'little');idxs=[b for b in _R(144)if(m>>b)&1]
		recs.append([S_[i]+E['a0'],T_[i]+E['a1'],idxs,[(ML[pos+j]|(MH[pos+j]<<8))+E['v0']for j in _R(g)],E['xy'][i]]);pos+=g
	return{'seed0':E['seed0'],'n':n,'rec':recs}
def _read_b85(name):return _unpack(name,(Path(__file__).resolve().parent/name).read_bytes())
def load():
	if _DP[0] is _N:
		A=_read_b85('boot_dp.b94');D=_read_b85('boot_s16.b94')['s16']
		assert _L(D)==_L(A['rec'])==A['n']
		for rec,s_arr in zip(A['rec'],D):assert _L(s_arr)==_L(rec[2])==_L(rec[3]);rec.append(s_arr)
		_DP[0]=A
	return _DP[0]
def replay(js,full=_F):
	if full:ctx(full=_T)
	B=load();mism=[i for i in js if sample(i)!=B['rec'][i]]
	return _D(replayed=list(js),mismatches=mism,generator_recomputed=full,ok=not mism)
def alpha16(S=_N):
	S=S or load();R=S['rec'];L_=[_S(i[5])/1e2 for i in R];F_=[_L(j[5])for j in R];A=_L(L_);K_=_S(F_);I_=_S(L_)/K_;R_=K_/A;T_=sqrt(_S((a-I_*b)**2 for a,b in zip(L_,F_))/(A-1)/A)/R_;O_=_S(log2(q)/(q-1)for q in M._primes_upto(1<<16));G_=[[2.**(.08*o/1e2)for o in k[5]]for k in R];P_=_S(map(sum,G_))/K_;U_=[(_S(l)**2-_S(a*a for a in l))/P_**2 for l in G_];Q_=[_L(m)*(_L(m)-1)for m in G_];sQ=_S(Q_);V_=_S(U_)/sQ;Y_=sqrt(_S((a-V_*b)**2 for a,b in zip(U_,Q_))/(A-1)/A)/(sQ/A);Z_=((K_*P_)**2-_S(_S(a)**2 for a in G_))/P_**2/(K_*K_-_S(_L(a)**2 for a in G_))
	return _D(kept_pairs=_S(_L(a[5])*(_L(a[5])-1)//2 for a in R),kept_pairs_sharing_a_prime_above_2_16=_S(a[4][0]for a in R),max_shared_rough_bits=max(a[4][1]for a in R),kept=K_,lattices=A,mean_kept=_r(R_,3),mean_s16=_r(I_,4),se_lattice=_r(T_,4),e_uniform=_r(O_,4),alpha_emp=_r(O_-I_,4),alpha_emp_plus_3se=_r(O_-I_+3*T_,4),pair_moment_k008_within_lattice=_r(V_,4),pair_moment_k008_within_se=_r(Y_,4),pair_moment_k008_between_lattices=_r(Z_,4))
_PTM=[_N]
def _ptree(lim=7800000):
	if _PTM[0]is _N or _PTM[0][0]<lim:
		phi=[a for a in M._primes_upto(lim)if a>65536];lvs=[(_P(phi[i:i+512]),phi[i:i+512])for i in _R(0,_L(phi),512)];lv=[[p for p,_ in lvs]];mv=[[c[0]for _,c in lvs]]
		while _L(lv[-1])>32:c=lv[-1];lv.append([c[i]*c[i+1]if i+1<_L(c)else c[i]for i in _R(0,_L(c),2)]);m=mv[-1];mv.append([m[i]for i in _R(0,_L(m),2)])
		_PTM[0]=(lim,lvs,lv,mv)
	return _PTM[0]
def _thits_hi(D,slim):
	_,lvs,lv,mv=_ptree(max(slim,7800000));g=_G;rm=[g(D,r%D if r>D else r)if mn<=slim else 1 for r,mn in zip(lv[-1],mv[-1])]
	for L,M_ in zip(reversed(lv[:-1]),reversed(mv[:-1])):rm=[1 if v==1 or M_[j]>slim else g(v,L[j]%v if L[j]>v else L[j])for i,v in _E(rm)for j in(2*i,2*i+1)if j<_L(L)]
	return[q for h,(_,c)in zip(rm,lvs)if h>1 for q in c if q<=slim and h%q==0]
def _brho(n,mi=12000):
	if n&1==0:return 2
	G=_G
	for c in(1,3):
		y=2;r=q=g=1;st=0
		while g==1 and st<mi:
			x=y
			for _ in _R(r):y=(y*y+c)%n
			k=0
			while k<r and g==1 and st<mi:
				ys=y;m=min(128,r-k)
				for _ in _R(m):y=(y*y+c)%n;q=q*abs(x-y)%n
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
	W_=[q for q in M._primes_upto(max_p)if q>65536];pw=_P(W_);eu=_S(log2(q)/(q-1.)for q in W_);mu_=_P((1.-1./q)/(1.-q**.08/q)for q in W_);c=ctx();R_=[];Z_=[];cnt=0;tot=0.
	for j in js:
		B=lattice(c,j);sn=set();ns=[]
		for v in cands(B):
			if max(abs(x)for x in v).bit_length()>=48 or quad_norm_int(v)>=GATE_Q2_CAP:continue
			N=ng(c,v)
			if N==0 or N in sn:continue
			sn.add(N);ok,_,rm=is_deg1_ok_and_s16(v,N)
			if ok:ns.append(rm)
		g0=_G(pw,_P(ns));vs=[]
		for N in ns:
			rm=N;g=_G(g0,rm);h_=1
			while g>1:
				while rm%g==0:rm//=g;h_*=g
				g=_G(g,rm)
			vs.append(log2(h_))
		cnt+=_L(vs);tot+=_S(vs);R_.append(_S(vs)/_L(vs));Z_.append(_S(2.**(.08*a)for a in vs)/_L(vs))
	mu=tot/cnt;se=sqrt(_S((a-mu)**2 for a in R_)/(_L(R_)-1)/_L(R_))if _L(R_)>1 else 0.
	return _D(lattices=list(js),kept_norms=cnt,band_bits=[16,int(_r(log2(max_p)))],mean=_r(mu,4),se=_r(se,4),e_unif=_r(eu,4),alpha_med=_r(eu-mu,4),moment_008_ratio=_r(_S(Z_)/_L(Z_)/mu_,4),ok=_T)
def joint_ea_mini_audit(u_val=-3,n_lat=5):
	import functools;R=range
	J,d,p,U,Y,q,W=(20.5,61.5,84,4,96,3,82.)if u_val==-3 else(22.,66.,84,4,96,2,92.);cv=DESC._conv;P=(d-J)/Y;r_=[log1p(P/(J+a*P))for a in R(Y)]
	AK=[r_[i]if i<q else 0. for i in R(Y)];AL=[r_[i]if q<=i<p else 0. for i in R(Y)];AM=[r_[i]if i>=p else 0. for i in R(Y)];s=[[1.]];e=[[1.]]
	for k in R(1,U+1):s.append([x/k for x in cv(s[-1],AK)]);e.append([x/k for x in cv(e[-1],AL)])
	A4={}
	for N in R(U+2):
		t=floor((W+1e-9-N*J)/P-N)
		if t<0:continue
		A5=e[N][:t+1]if N<=U else[];a_=cv(e[N-1],AM)[:t+1]if N>=1 else[]
		for f in R(U-N+2):
			Q_=list(A5)if A5 and f<=U-N else[]
			if a_ and f<=U-N+1:Q_=list(a_)if not Q_ else[(Q_[i]if i<_L(Q_)else 0.)+(a_[i]if i<_L(a_)else 0.)for i in R(max(_L(Q_),_L(a_)))]
			if not Q_ or not any(Q_):continue
			u_=cv(s[f],Q_);g_=A4.setdefault(f+N,[])
			if _L(g_)<_L(u_):g_.extend([0.]*(_L(u_)-_L(g_)))
			for h,vl in _E(u_):g_[h]+=vl
	R_=J+q*P;A6=J+p*P;ab=DESC.ALPHA_F_BOOT
	@functools.lru_cache(_N)
	def AP(m):return _S(_S(H_[k]*(M.rho((m-D_*J-k*P+ab)/J)if m-D_*J-k*P+ab>0 else 1.)for k in R(min(_L(H_)-1,floor((m-D_*P-D_*J)/P))+1))for D_,H_ in A4.items()if floor((m-D_*P-D_*J)/P)>=0)
	@functools.lru_cache(_N)
	def PS(m,tau):
		if m<=tau:return 1.
		if tau<=R_:return M.rho(m/R_)if m>0 else 1.
		st=(tau-R_)/64;AQ=[log1p(st/(R_+a*st))for a in R(64)];v_=[1.];rs=M.rho(m/R_)if m>0 else 1.
		for k in R(1,int(tau//R_)+1):
			v_=[a/k for a in cv(v_,AQ)]
			for aj,ak in _E(v_):
				if ak and k*R_+aj*st<=tau+1e-9:dm=max(m-k*R_-(aj+k)*st,0.)/R_;rs+=ak*(1. if dm<=1. else M.rho(dm))
		return min(1.,rs)
	AD=ctx(u_val);pt=AD['p'];b3=_okf()['bad3'];AU,AV,AW,AX=2.**J,2.**A6,2.**d,2.**W;p16=_p16_prod();p8=_P(M._primes_upto(256))//6;ri=[]
	def _s16(x):
		while x%3==0:x//=3
		sb=b8=_F;g=_G(p16,x)
		while g>1:
			x//=g;g2=_G(g,x)
			if g2>1:
				sb=_T
				if not b8:
					t=g2
					while(k_:=_G(t,p8))>1:t//=k_
					b8=t>1
			g=g2
		return x,sb,b8
	for k in R(n_lat):
		B=lattice_e(AD,k+1);sn=set()
		for v in cands(B):
			if max(abs(a)for a in v).bit_length()>=48:continue
			m=ng(AD,v)
			if m==0 or m in sn:continue
			sn.add(m)
			if(m&1)and _G(*v)==1 and m%pt and not(m%27==0 and any(all(_Q(r,v)%3==0 for r in H)for H in b3)):rm,sb,b8=_s16(m);ri.append((m,rm,not sb,b8))
	rng=random.Random(20261204+u_val);cn=[]
	for m,rm,ik,b8 in ri:
		if ik:
			bl=m.bit_length();x=rng.getrandbits(bl)|(1<<(bl-1))|1
			while x%3==0:x=rng.getrandbits(bl)|(1<<(bl-1))|1
			crm,csb,cb8=_s16(x);cn.append((0,crm,not csb,cb8))
	E_=_thits_hi(_P(rm for _,rm,_,_ in ri+cn),int(2.**R_));Ec=[(_P(E_[i:i+32]),E_[i:i+32])for i in R(0,_L(E_),32)]
	def _ev(its,dm):
		sx=sz=0.;K=S=G=EA=B16=RE=RB8=0
		for m,rm,ik,b8 in its:
			if ik:
				K+=1
				if dm:mb=log2(m);sx+=PS(floor(mb),W);sz+=AP(ceil(mb))
			N1=rm;O1=P1=0;b16=_F;b8i=b8
			for pr,ch in Ec:
				g=_G(N1,pr)
				if g>1:
					for q_ in ch:
						if g%q_==0:
							eq=0
							while N1%q_==0:N1//=q_;eq+=1
							if q_>AU:
								if q_<=AV:O1+=eq
								elif q_<=AW:P1+=eq
							if eq>=2:b16=b8i=_T
			if N1<=AX:
				if ik:S+=1
				fh={}if N1==1 else _fac(N1,int(AW))
				if fh is not _N:
					for q_,eq in fh.items():
						if q_<=AV:O1+=eq
						elif q_<=AW:P1+=eq
						if eq>=2:b16=b8i=_T
					if O1<=U and P1<=1:
						RE+=1;RB8+=b8i
						if ik:EA+=1;B16+=b16;G+=not b16
		return K,S,G,EA,B16,RE,RB8,sx,sz
	AH,AF,AG,EA,BH16,RE,RB8,sx,sz=_ev(ri,_T);cK,cS,cE,_,_,cRE,cRB8,_,_=_ev(cn,_F);r1=AF/sx if sx>0 else 0.;ra=AG/sz if sz>0 else 0.;mn=12 if u_val==-3 else 5
	return _D(u=u_val,p=pt,lattices=n_lat,kept=AH,params=[J,_r(R_,2),_r(A6,2),d,W,U],surv_obs=AF,surv_mod=_r(sx,2),surv_ratio=_r(r1,4),surv_ratio_d2=_r(r1/2.,4),ea_obs=AG,ea_all=EA,ea_mod=_r(sz,2),ea_ratio=_r(ra,4),bad_hi_16=BH16,raw_ea=RE,raw_bad_hi_8=RB8,ctrl_kept=cK,ctrl_surv=cS,ctrl_ea=cE,ctrl_raw_ea=cRE,ctrl_raw_bad_hi_8=cRB8,ok=bool(r1<=2. and ra>=.5 and AF>=15 and AG>=mn and BH16==0))
_MLS=(24,);_MP24=[_N];_MLD=[_N]
def _mpch():
	if _MP24[0]is _N:
		import itertools as _it;C=1<<max(_MLS);F=bytearray(b'\x01')*(C+1);F[:2]=b'\x00\x00'
		for a in _R(2,int(C**.5)+1):
			if F[a]:F[a*a::a]=b'\x00'*((C-a*a)//a+1)
		J=list(_it.compress(_R(C+1),F));_MP24[0]=[(_P(J[h:h+256]),J[h:h+256])for h in _R(0,_L(J),256)]
	return _MP24[0]
def _mtok(u):
	p=36*u**4+36*u**3+24*u**2+6*u+1;pm=M._pmul_h
	if p<5 or any(p%a==0 for a in _R(2,int(p**.5)+1)):return _F
	def pw(a,e):
		r=[1,0,0,0,0,0]
		for b in bin(e)[2:]:
			r=pm(r,r,p)
			if b=='1':r=pm(r,a,p)
		return r
	F=[0,1,0,0,0,0]
	for _ in _R(3):
		F=pw(F,p);A,D=[c%p for c in M.H_COEFFS],[(F[b]-(b==1))%p for b in _R(6)]
		while any(D):
			while D and D[-1]==0:D.pop()
			if not D:break
			while _L(A)>=_L(D)and any(A):
				fc=A[-1]*pow(D[-1],-1,p)%p;sh=_L(A)-_L(D);A=[(A[h]-fc*D[h-sh])%p if h>=sh else A[h]for h in _R(_L(A))]
				while A and A[-1]==0:A.pop()
			A,D=D,A
		if _L(A)>1:return _F
	return pw([-((u+1)*g+2*(f==0))%p for f,g in _E(M.W_COEFFS)],(p**6-1)//2)==[p-1,0,0,0,0,0]
def _mrec(j,u,sz=_N,rb=_F):
	c=ctx(u);B=lattice_e(c,j+1);sn=set();F=[]
	for v in cands(B):
		if max(abs(a)for a in v).bit_length()>=48:continue
		N=ng(c,v)
		if N==0 or N in sn:continue
		sn.add(N)
		if is_deg1_ok_and_s16(v,N)[0]:F.append(N)
	if sz is not _N:sz+=[log2(x)for x in F]
	T=_P(F);fs=[q for pr,ch in _mpch()if(g:=_G(T,pr))>1 for q in ch if g%q==0];lp=[];la=[];s16=0.
	for N in F:
		rm=N;mx=1;bh=_F
		for q in fs:
			if rm%q==0:
				mx=q;eq=0
				while rm%q==0:rm//=q;eq+=1;s16+=log2(q)if q<65536 else 0.
				if q>65536 and eq>=2:bh=_T
		lp.append(mx if rm==1 and not bh else _N)
		if rb:la.append((mx,bh)if rm==1 else _N)
	Z=[];Ba=[]
	for a in _MLS:
		bs=[M.rho((log2(k)+DESC.ALPHA_F_BOOT)/a)for k in F];O=_S(1 for x in lp if x is not _N and x<(1<<a));P_=_S(bs);C_=(P_*P_-_S(x*x for x in bs))/2.
		Z.append([O,O*(O-1)//2,_r(100*log2(P_))if P_>0 else-10**9,_r(100*log2(C_))if C_>0 else-10**9])
		if rb:Ba.append((_S(1 for x in la if x and x[0]<(1<<a)),_S(1 for x in la if x and x[0]<(1<<a)and x[1])))
	rs=Z+[[_L(F),_r(10*s16)]];return(rs,Ba)if rb else rs
def _mdec(T):
	n=T['n'];m=_L(_MLS);D=[[[0,0,0,0]for _ in _R(m)]+[[0,0]]for _ in _R(n)]
	for c in _R(m):
		for ix,vl in T['M%d'%c]:D[ix][c][0]=vl
		for ix,vl in T['C%d'%c]:D[ix][c][1]=vl
	for i in _R(n):
		e2=T['e2'][i];D[i][m-1][2]=e2
		for c in _R(m-1):D[i][c][2]=e2+T['d%d'%c][i]
		for c in _R(m):D[i][c][3]=T['g%d'%c][i]+2*D[i][c][2]
		D[i][m]=[T['K'][i],T['s'][i]]
	return _D(p=T['p'],r=T['r'],n=n,rec=D)
def _mup(raw):
	hb,_,bl=lzma.decompress(_b94d(raw)).partition(b'\n');E=json.loads(hb);ps=0
	for D in E.values():
		nf=D.pop('_n')
		for k,mn,nb in D.pop('_c'):D[k]=[int.from_bytes(bl[ps+b:ps+b+nb],'little')+mn for b in _R(0,nf*nb,nb)];ps+=nf*nb
		if'sr'in D:D['s']=[sr+133*K for sr,K in zip(D.pop('sr'),D['K'])]
	return E
def mini_load():
	if _MLD[0]is _N:
		A={}
		for fn in sorted(Path(__file__).resolve().parent.glob('boot_mini*.b94')):
			for k,v in _mup(fn.read_bytes()).items():
				if k in A:
					for kk,vv in v.items():
						if isinstance(vv,list):A[k][kk]+=vv
				else:A[k]=v
		_MLD[0]={k:_mdec(v)for k,v in A.items()}
	return _MLD[0]
def mini_replay(u,js):
	F=mini_load()[str(u)];B=[];ms=[];sa=sb=0
	for b in js:
		r,ba=_mrec(b,u,sz=B,rb=_T)
		if r!=F['rec'][b]:ms.append(b)
		sa+=ba[0][0];sb+=ba[0][1]
	return _D(u=u,replayed=list(js),mismatches=ms,unfiltered_smooth_all=sa,unfiltered_smooth_bad_hi=sb,kept_norm_bits_min_mean_max=[_r(min(B),2),_r(_S(B)/_L(B),2),_r(max(B),2)],ok=not ms)
def _mci(k,nm,dn,nl):
	B=_S(dn);D=_S(nm)/B
	if k>300:lo,hi=k-1.96*sqrt(k),k+1.96*sqrt(k)
	else:
		def cdf(n,m):
			t=s=math.exp(-m)
			for i in _R(1,n+1):t*=m/i;s+=t
			return s
		def bs(fn,a,b):
			for _ in _R(80):md=(a+b)/2.;a,b=(a,md)if fn(md)else(md,b)
			return(a+b)/2.
		lo=0. if k==0 else bs(lambda m:1.-cdf(k-1,m)>=.025,0.,3.*k+50.);hi=bs(lambda m:cdf(k,m)<=.025,0.,3.*k+50.)
	se=sqrt(_S((a-D*b)**2 for a,b in zip(nm,dn))/(nl-1)/nl)/(B/nl);return[_r(min(lo/B,D-1.96*se),4),_r(max(hi/B,D+1.96*se),4)]
def mini_stats():
	o={};eu=_S(log2(q)/(q-1)for q in M._primes_upto(1<<16))
	for us,it in sorted(mini_load().items(),key=lambda t:int(t[0])):
		B=it['rec'];H=_L(B);bl={}
		for ci,g in _E(_MLS):
			L_=[h[ci][0]for h in B];N_=[i[ci][1]for i in B];O_=[1 if j[ci][0]>0 else 0 for j in B];S_=[2.**(k[ci][2]/1e2)for k in B];T_=[2.**(l[ci][3]/1e2)if l[ci][3]>-10**8 else 0. for l in B];bf=[m-n for m,n in zip(S_,T_)];sS,sT,sB=_S(S_),_S(T_),_S(bf)
			bl[str(g)]=_D(kept_smooth=_S(L_),model_sum=_r(sS,2),first_moment_ratio=_r(_S(L_)/sS,4),first_moment_ci95=_mci(_S(L_),L_,S_,H),lattices_hit=_S(O_),bonferroni_indep=_r(sB,2),lattice_ratio=_r(_S(O_)/sB,4),lattice_ci95=_mci(_S(O_),O_,bf,H),pairs=_S(N_),pairs_model=_r(sT,2),kappa_hat=_r(_S(N_)/sT,4)if sT>0 else _N,kappa_ci95=_mci(_S(N_),N_,T_,H)if sT>0 else _N)
		kp=_S(a[1][0]for a in B);ms=_S(a[1][1]for a in B)/10./kp;o[us]=_D(lattices=H,classes_of_e=(it['r']-1)//2,exhaustive=H==(it['r']-1)//2,tower_ok=_mtok(int(us)),p=it['p'],kept=kp,mean_s16=_r(ms,4),alpha_emp=_r(eu-ms,4),by_L=bl)
	return o
