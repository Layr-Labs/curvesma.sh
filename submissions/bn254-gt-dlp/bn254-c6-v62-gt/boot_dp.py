_R,_L,_Q,_E,_Z,_W,_D,_T,_X,_N=range,len,sum,enumerate,zip,float,round,list,max,min
import base64 as _b85,cmath as _cm,functools as _ft,json,lzma,math as _M,random
from fractions import Fraction as _F
from math import ceil,floor,log1p,log2,sqrt
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
SEED0=20261123
ALPHA_BOOT=8.8
O48_DEN=18
O48_SCALE=1<<20
O48_CB_CAP=38
O48_DISC_EXACT=(2**144)*(3**36)*(19**16)
P_GEN=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69],]
_S=[None]
_O48=[None]
_CTX={}
_SP_CACHE={}
_P16=[None]
_P16_ALL=[None]
_QINFO={}
_RC=[None]
def _unpack(name,raw):
	import model_bn254_v6 as _m94
	hb,_,b2=lzma.decompress(_m94.b94d(raw)).partition(b"\n");E=json.loads(hb);n=E["n"];ka=b2[:n];f4=_Q(ka)
	if name=="boot_s16.b85":
		lo=b2[n:n+f4];hi=b2[n+f4:n+2*f4];v0=E["v0"];d1=0;s6=[]
		for k in ka:s6.append([lo[d1+i]+(hi[d1+i]<<8)+v0 for i in _R(k)]);d1+=k
		d8=n+2*f4;gz=[]
		for _ in _R(48):
			e6=[int.from_bytes(b2[d8+2*j:d8+2*j+2],"little",signed=True)for j in _R(48)]
			d8+=96;gz.append(e6)
		g5=[[0]*48 for _ in _R(48)]
		for i in _R(48):
			for j in _R(i,48):f5=int.from_bytes(b2[d8:d8+4],"little",signed=True);d8+=4;g5[i][j]=g5[j][i]=f5
		f3=[]
		for ln in E["f3"]:
			b9=[]
			for _ in _R(ln):b9.append(_T(b2[d8:d8+48]));d8+=48
			f3.append(b9)
		return{"s16":s6,"B_pow":gz,"G_Q":g5,"F3":f3}
	aA=b2[n:2*n];bA=b2[2*n:3*n];d8=3*n;c6=[]
	for k in ka:
		b6=0;e6=[]
		for _ in _R(k):
			d=b2[d8];d8+=1
			if d==255:d=int.from_bytes(b2[d8:d8+2],"little");d8+=2
			b6+=d;e6.append(b6)
		c6.append(e6)
	g6=b2[d8:d8+f4];vh=b2[d8+f4:d8+2*f4];v0=E["v0"];d1=0;e1=[]
	for i in _R(n):
		k=ka[i];vals=[g6[d1+j]+(vh[d1+j]<<8)+v0 for j in _R(k)];d1+=k
		e1.append([aA[i]+E["a0"],bA[i]+E["a1"],c6[i],vals,E["xy"][i]])
	return{"seed0":E["seed0"],"n":n,"rec":e1}
def _read_b85(name):return _unpack(name,(Path(__file__).resolve().parent/name).read_bytes())
def load():
	if _S[0]is None:
		dp=_read_b85("boot_dp.b85");e7=_read_b85("boot_s16.b85")
		assert _L(e7["s16"])==_L(dp["rec"])==dp["n"]
		for r,sv in _Z(dp["rec"],e7["s16"]):
			assert _L(sv)==_L(r[2])==_L(r[3])
			r.append(sv)
		_O48[0]=(e7["B_pow"],e7["G_Q"],e7["F3"]);_S[0]=dp
	return _S[0]
def o48_data():
	if _O48[0]is None:load()
	return _O48[0]
def rouche_cert():
	if _RC[0]is not None:return _RC[0]
	bp,_,_=o48_data();S0=1<<40;F0=_F(0);Z0=(F0,F0)
	def fr(cs):
		dg=_L(cs)-1;rt=[_cm.exp(2j*_M.pi*(k+.13)/dg)*1.5 for k in _R(dg)]
		for _ in _R(150):
			for i in _R(dg):
				nm=0j
				for c in reversed(cs):nm=nm*rt[i]+c
				dn=1+0j
				for j in _R(dg):
					if j!=i:dn*=rt[i]-rt[j]
				rt[i]-=nm/dn
		return rt
	qc=lambda z:(_F(_D(z.real*S0),S0),_F(_D(z.imag*S0),S0));cm=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]);fu=lambda a:a[0]*a[0]+a[1]*a[1]
	def ca(a,u=1,sh=28):
		s=fu(a)
		if s==0:return F0
		n=(s.numerator<<(2*sh))//s.denominator;r=_M.isqrt(n)
		if u and r*r*s.denominator<(s.numerator<<(2*sh)):r+=1
		return _F(r,1<<sh)
	def tc(cs,z0):
		rs=[];cr=_T(cs)
		for k in _R(_L(cs)):
			v=Z0
			for c in reversed(cr):p=cm(v,z0);v=(p[0]+c[0],p[1]+c[1])
			rs.append(v);cr=[(cr[j][0]*_F(j,k+1),cr[j][1]*_F(j,k+1))for j in _R(1,_L(cr))]
		return rs
	def qt(cv):qx,qy=_F(_D(cv[0]*S0),S0),_F(_D(cv[1]*S0),S0);return(qx,qy),ca((cv[0]-qx,cv[1]-qy))
	ey,ex=_F(1,1<<28),_F(1,1<<18);yq=[qc(z)for z in fr(M.H_COEFFS)]
	ok=all(fu((yq[i][0]-yq[j][0],yq[i][1]-yq[j][1]))>(2*ey)**2 for i in _R(6)for j in _R(i+1,6))
	Hc=[(_F(c),F0)for c in M.H_COEFFS];Wc=[(_F(c),F0)for c in M.W_COEFFS]
	ok&=all(ca(t[0])+_Q(ca(t[k])*(ey**k)for k in _R(2,7))<ca(t[1],0)*ey for zr in yq for t in[tc(Hc,zr)])
	Pt=_F(1)
	for zr in yq:
		tw=tc(Wc,zr);wr=tw[0];ew=_Q(ca(tw[k])*(ey**k)for k in _R(1,6));lc=lambda a,b:(_F(a)+_F(b)*wr[0],_F(b)*wr[1])
		Fc=[lc(-5,-2),Z0,lc(-4,-7),Z0,lc(30,6),Z0,lc(8,5),Z0,(_F(1),F0)];xq=[qc(z)for z in fr([complex(_W(a),_W(b))for a,b in Fc])]
		ok&=all(fu((xq[i][0]-xq[j][0],xq[i][1]-xq[j][1]))>(2*ex)**2 for i in _R(8)for j in _R(i+1,8))
		yp=[((_F(1),F0),F0)];ya=ca(zr)
		for _ in _R(1,6):cp,rp=yp[-1];cn,ce=qt(cm(cp,zr));yp.append((cn,ca(cp)*ey+rp*(ya+ey)+ce))
		for xs in xq:
			rl=ca(xs)+ex;dw=ew*(5*rl**6+6*rl**4+7*rl**2+2);tf=tc(Fc,xs);ok&=ca(tf[0])+dw+_Q(ca(tf[k])*(ex**k)for k in _R(2,9))<ca(tf[1],0)*ex
			xp=[((_F(1),F0),F0)];xa=ca(xs)
			for _ in _R(1,8):cp,rp=xp[-1];cn,ce=qt(cm(cp,xs));xp.append((cn,ca(cp)*ex+rp*(xa+ex)+ce))
			mc=[];mr=[]
			for b in _R(8):
				xc,xr=xp[b];hy=ca(xc)
				for a in _R(6):yc,yr=yp[a];pc,pe=qt(cm(yc,xc));mc.append(pc);mr.append(ca(yc)*xr+yr*(hy+xr)+pe)
			sm=F0
			for i in _R(48):rw=bp[i];cx=_Q(rw[k]*mc[k][0]for k in _R(48)if rw[k])/18;cy=_Q(rw[k]*mc[k][1]for k in _R(48)if rw[k])/18;ra=_Q(abs(rw[k])*mr[k]for k in _R(48)if rw[k])/18;sm+=ca((cx,cy),1,20)+ra
			Pt*=sm
	cc=Pt.numerator.bit_length()-Pt.denominator.bit_length()
	while(1<<_X(cc,0))*Pt.denominator<Pt.numerator*(1<<_X(-cc,0)):cc+=1
	_RC[0]=(ok,Pt,cc);return _RC[0]
def gate_norm_bits():ok,_,cc=rouche_cert();assert ok;return _W(48*O48_CB_CAP+cc)
def _get_split_primes(n_primes=40):
	if n_primes in _SP_CACHE:return _SP_CACHE[n_primes]
	H=M.H_COEFFS;d3=[];q=(1<<54)+1
	while _L(d3)<n_primes:
		if M._isp(q):
			xp=M._ppowmod([0,1],q,H,q)
			if _L(xp)==2 and xp[0]==0 and xp[1]==1:
				e5=M._roots_mod(H,q)
				if _L(e5)==6:
					g7=pow(pow(O48_DEN,48,q),-1,q);fv=[]
					for y0 in e5:
						yp=[pow(y0,a,q)for a in _R(6)];w0=_Q(M.W_COEFFS[a]*yp[a]for a in _R(6))%q;fx=[(-5-2*w0)%q,0,(-4-7*w0)%q,0,(30+6*w0)%q,0,(8+5*w0)%q,0,1]
						fv.append((yp,fx))
					d3.append((q,g7,fv))
		q+=2
	Pl=1
	for q,_,_ in d3:Pl*=q
	g8=[(Pl//q)*pow(Pl//q,-1,q)for q,_,_ in d3];_SP_CACHE[n_primes]=(d3,Pl,g8)
	return _SP_CACHE[n_primes]
def _poly_res_mod(f,g,q):
	f=_T(f);g=_T(g)
	while _L(g)>1 and g[-1]==0:g.pop()
	if _L(g)==1:return pow(g[0],_L(f)-1,q)if g[0]else 0
	e4=1
	while _L(g)>1:
		df=_L(f)-1;dg=_L(g)-1;il=pow(g[-1],-1,q);e3=_T(f)
		while _L(e3)-1>=dg and not(_L(e3)==1 and e3[0]==0):
			c=e3[-1]*il%q;sh=_L(e3)-1-dg
			for i in _R(dg+1):e3[sh+i]=(e3[sh+i]-c*g[i])%q
			while _L(e3)>1 and e3[-1]==0:e3.pop()
		if _L(e3)==1 and e3[0]==0:return 0
		dr=_L(e3)-1
		if(df*dg)&1:e4=(q-e4)%q
		e4=e4*pow(g[-1],df-dr,q)%q;f,g=g,e3
	return e4*pow(g[0],_L(f)-1,q)%q
def exact_norm_kf(A_pow,n_primes=40):
	hz,Pl,g8=_get_split_primes(n_primes);fk=0
	for idx,(q,g7,fv)in _E(hz):
		pq=g7
		for yp,fx in fv:
			gx=[_Q(A_pow[6*b+a]*yp[a]for a in _R(6))%q for b in _R(8)];pq=pq*_poly_res_mod(fx,gx,q)%q
			if pq==0:break
		fk=(fk+pq*g8[idx])%Pl
	if fk>Pl//2:fk-=Pl
	return abs(fk)
def _trim(a):
	while _L(a)>1 and a[-1]==0:a.pop()
	return a
def _pmod(a,b,q):
	a=_trim(_T(a));b=_trim(_T(b));db=_L(b)-1
	if db==0:return[0]
	c7=pow(b[-1],-1,q)
	while _L(a)-1>=db and not(_L(a)==1 and a[0]==0):
		c=a[-1]*c7%q;sh=_L(a)-1-db
		for i in _R(db+1):a[sh+i]=(a[sh+i]-c*b[i])%q
		_trim(a)
	return a
def _pgcd(a,b,q):
	a,b=_trim(_T(a)),_trim(_T(b))
	while not(_L(b)==1 and b[0]==0):a,b=b,_pmod(a,b,q)
	return a
def _pdiv(a,b,q):
	e3=_trim(_T(a));db=_L(b)-1;c7=pow(b[-1],-1,q);qp=[0]*(_L(e3)-db)
	for i in _R(_L(qp)-1,-1,-1):
		c=e3[i+db]*c7%q;qp[i]=c
		for j in _R(db+1):e3[i+j]=(e3[i+j]-c*b[j])%q
	return _trim(qp)
def _pmul_q(a,b,q):
	r=[0]*(_L(a)+_L(b)-1)
	for i,ai in _E(a):
		if ai:
			for j,bj in _E(b):r[i+j]=(r[i+j]+ai*bj)%q
	return _trim(r)
def _get_qinfo(q):
	if q in _QINFO:return _QINFO[q]
	hq=[c%q for c in M.H_COEFFS];xp=M._ppowmod([0,1],q,hq,q)
	if _L(xp)<2:xp+=[0]*(2-_L(xp))
	xp[1]=(xp[1]-1)%q;h1=_pgcd(hq,xp,q);h2=_pdiv(hq,h1,q)if _L(h1)>1 else hq;yr=M._roots_mod(h1,q)if _L(h1)>1 else[];yi=[]
	for y0 in yr:
		yp=[pow(y0,a,q)for a in _R(6)];w0=_Q(M.W_COEFFS[a]*yp[a]for a in _R(6))%q;fx=[(-5-2*w0)%q,0,(-4-7*w0)%q,0,(30+6*w0)%q,0,(8+5*w0)%q,0,1]
		fg=M._ppowmod([0,1],q,fx,q)
		if _L(fg)<2:fg+=[0]*(2-_L(fg))
		fg[1]=(fg[1]-1)%q;f1=_pgcd(fx,fg,q);f2=_pdiv(fx,f1,q)if _L(f1)>1 else fx;yi.append((yp,f2))
	_QINFO[q]=(h2,yi)
	return _QINFO[q]
def has_deg_ge2_at_q(A_pow,q):
	h2,yi=_get_qinfo(q)
	for yp,f2 in yi:
		if _L(f2)>1:
			gx=[_Q(A_pow[6*b+a]*yp[a]for a in _R(6))%q for b in _R(8)]
			if _L(_pgcd(f2,gx,q))>1:return True
	if _L(h2)>1:
		def rmul(a,b):return _pmod(_pmul_q(a,b,q),h2,q)
		def radd(a,b):
			n=_X(_L(a),_L(b))
			return _trim([((a[i]if i<_L(a)else 0)+(b[i]if i<_L(b)else 0))%q for i in _R(n)])
		def rsub(a,b):
			n=_X(_L(a),_L(b))
			return _trim([((a[i]if i<_L(a)else 0)-(b[i]if i<_L(b)else 0))%q for i in _R(n)])
		fc={d:_pmod([c%q for c in M.F_REC_COEFFS[d]],h2,q)for d in(0,2,4,6)}
		Eu=[_pmod([A_pow[6*(2*k)+a]%q for a in _R(6)],h2,q)for k in _R(4)]
		Ou=[_pmod([A_pow[6*(2*k+1)+a]%q for a in _R(6)],h2,q)for k in _R(4)]
		def mul_u(p1,p2):
			cc=[[0]for _ in _R(7)]
			for i in _R(4):
				for j in _R(4):cc[i+j]=radd(cc[i+j],rmul(p1[i],p2[j]))
			for b7 in _R(6,3,-1):
				f0=cc[b7]
				if not(_L(f0)==1 and f0[0]==0):
					for d1,d in((4,0),(3,2),(2,4),(1,6)):cc[b7-d1]=rsub(cc[b7-d1],rmul(f0,fc[d]))
			return cc[:4]
		Pu=[rsub(a,b)for a,b in _Z(mul_u(Eu,Eu),mul_u([[0],[1],[0],[0]],mul_u(Ou,Ou)))]
		m4=[[None]*4 for _ in _R(4)];b6=Pu
		for j in _R(4):
			for i in _R(4):m4[i][j]=b6[i]
			b6=mul_u(b6,[[0],[1],[0],[0]])
		def d2(a,b,c,d):return rsub(rmul(a,d),rmul(b,c))
		s0,s1,s2=d2(m4[0][0],m4[0][1],m4[1][0],m4[1][1]),d2(m4[0][0],m4[0][2],m4[1][0],m4[1][2]),d2(m4[0][0],m4[0][3],m4[1][0],m4[1][3])
		s3,s4,s5=d2(m4[0][1],m4[0][2],m4[1][1],m4[1][2]),d2(m4[0][1],m4[0][3],m4[1][1],m4[1][3]),d2(m4[0][2],m4[0][3],m4[1][2],m4[1][3])
		c5,c4,c3=d2(m4[2][2],m4[2][3],m4[3][2],m4[3][3]),d2(m4[2][1],m4[2][3],m4[3][1],m4[3][3]),d2(m4[2][1],m4[2][2],m4[3][1],m4[3][2])
		c2,c1,c0=d2(m4[2][0],m4[2][3],m4[3][0],m4[3][3]),d2(m4[2][0],m4[2][2],m4[3][0],m4[3][2]),d2(m4[2][0],m4[2][1],m4[3][0],m4[3][1])
		dv=radd(rsub(radd(rmul(s0,c5),rmul(s2,c3)),rmul(s1,c4)),radd(rsub(rmul(s3,c2),rmul(s4,c1)),rmul(s5,c0)))
		if _L(_pgcd(dv,h2,q))>1:return True
	return False
def _p16_trees():
	if _P16[0]is None:
		pa=_T(M._primes_upto(1<<16));ps=[q for q in pa if q not in(2,3,19)]
		def ptree(arr):
			a=_T(arr)
			while _L(a)>1:a=[a[i]*a[i+1]if i+1<_L(a)else a[i]for i in _R(0,_L(a),2)]
			return a[0]
		_P16[0]=(ps,ptree(ps));_P16_ALL[0]=ptree(pa)
	return _P16[0],_P16_ALL[0]
def ctx(u=None,full=False):
	u=M.U_BN254 if u is None else u
	if u in _CTX and not full:return _CTX[u]
	p=36*u**4+36*u**3+24*u**2+6*u+1;r=36*u**4+36*u**3+18*u**2+6*u+1;f6,f9=M._pmul_h,M._pinv_h
	J=f9([-((u+1)*j+(2 if i==0 else 0))%p for i,j in _E(M.W_COEFFS)],p)
	def fp12_mul(x,y):return([(k+l)%p for k,l in _Z(f6(x[0],y[0],p),f6(f6(x[1],y[1],p),J,p))],[(m+o)%p for m,o in _Z(f6(x[0],y[1],p),f6(x[1],y[0],p))])
	def fp12_inv(x):
		h0=f9([(a-b)%p for a,b in _Z(f6(x[0],x[0],p),f6(f6(x[1],x[1],p),J,p))],p)
		return f6(x[0],h0,p),f6([-v%p for v in x[1]],h0,p)
	def fp12_pow(x,e):
		e4=([1,0,0,0,0,0],[0]*6)
		for i0 in bin(e)[2:]:
			e4=fp12_mul(e4,e4)
			if i0=="1":e4=fp12_mul(e4,x)
		return e4
	h3=([1,0,0,0,0,0],[0]*6)
	g9=lambda :fp12_pow(fp12_mul(([3,1,0,0,0,0],[p-1,p-2,0,0,0,0]),fp12_inv(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(p**6+1)//r)
	gg=(_T(P_GEN[0]),_T(P_GEN[1]))if u==M.U_BN254 and not full else g9()
	assert gg!=h3 and fp12_pow(gg,r)==h3
	if full and u==M.U_BN254:assert gg==(_T(P_GEN[0]),_T(P_GEN[1]))
	a3,G_Q,F3=o48_data();Jk=[[1,0,0,0,0,0]]
	for _ in _R(1,5):Jk.append(f6(Jk[-1],J,p))
	fa=pow(O48_DEN,-1,p);d4,d5=[],[]
	for i in _R(48):
		e6=a3[i];A,B=[0]*6,[0]*6
		for b7 in _R(8):
			d7=[e6[6*b7+a]%p for a in _R(6)]
			if any(d7):
				t=f6(d7,Jk[b7//2],p)
				if b7%2==0:A=[(A[k]+t[k])%p for k in _R(6)]
				else:B=[(B[k]+t[k])%p for k in _R(6)]
		d4.append([(v*fa)%p for v in A]);d5.append([(v*fa)%p for v in B])
	S={"u":u,"p":p,"r":r,"J":J,"pw":fp12_pow,"gg":gg,"ref":6.0*log2(p),"phi_A":d4,"phi_B":d5,"B_pow":a3,"G_Q":G_Q,"F3":F3}
	if not full:_CTX[u]=S
	return S
def l2_48d(B,G_Q):
	n=48;P=192;sp=_M.sumprod;S=1<<P;HS=1<<(P-1);ES=(51*S)//100;PC,BB,BG,BR,BM,BQ=200000,384,704,896,576,384
	if any(abs(x).bit_length()>BB for r in B for x in r):return None
	Gw=[[sp(G_Q[rr],B[i])for rr in _R(n)]for i in _R(n)]
	G=[[sp(B[i],Gw[jj])if jj>=i else 0 for jj in _R(n)]for i in _R(n)]
	for i in _R(n):
		for jj in _R(i):G[i][jj]=G[jj][i]
	if any(abs(x).bit_length()>BG for r in G for x in r):return None
	mu=[[0]*n for _ in _R(n)];e0=[[0]*n for _ in _R(n)];e0[0][0]=G[0][0]<<P;k=1;pa=0
	if e0[0][0]<=0 or e0[0][0].bit_length()>BR:return None
	while k<n:
		while True:
			pa+=1
			if pa>PC:return None
			Gk=G[k];rk=e0[k];fd=mu[k]
			for jj in _R(k):
				s=(Gk[jj]<<P)-(sp(mu[jj][:jj],rk[:jj])>>P if jj else 0);d=e0[jj][jj]
				if d<=0 or abs(s).bit_length()>BR:return None
				rk[jj]=s;mv=((s<<P)+(d>>1))//d if s>=0 else -((((-s)<<P)+(d>>1))//d)
				if abs(mv).bit_length()>BM:return None
				fd[jj]=mv
			rk[k]=(Gk[k]<<P)-(sp(fd[:k],rk[:k])>>P)
			if abs(rk[k]).bit_length()>BR:return None
			e2=False
			for jj in _R(k-1,-1,-1):
				m=fd[jj]
				if abs(m)>ES:
					qv=(m+HS)>>P if m>=0 else -((-m+HS)>>P)
					if qv:
						if abs(qv).bit_length()>BQ:return None
						e2=True;bk=B[k];bj=B[jj]
						for idx in _R(n):
							bk[idx]-=qv*bj[idx]
							if abs(bk[idx]).bit_length()>BB:return None
						i1=Gk[jj];Gj=G[jj];Gk[k]=Gk[k]-2*qv*i1+qv*qv*Gj[jj]
						if abs(Gk[k]).bit_length()>BG:return None
						for i in _R(n):
							if i!=k:
								f5=Gk[i]-qv*Gj[i]
								if abs(f5).bit_length()>BG:return None
								Gk[i]=f5;G[i][k]=f5
						i2=mu[jj]
						for i in _R(jj):
							fd[i]-=qv*i2[i]
							if abs(fd[i]).bit_length()>BM:return None
						fd[jj]-=qv<<P
						if abs(fd[jj]).bit_length()>BM:return None
			if not e2:break
		mp=mu[k][k-1];m2=(mp*mp)>>P
		if 10*((e0[k][k]<<P)+m2*e0[k-1][k-1])>=(9*e0[k-1][k-1])<<P:
			if e0[k][k]<=0:return None
			k+=1
		else:
			B[k],B[k-1]=B[k-1],B[k];G[k],G[k-1]=G[k-1],G[k]
			for i in _R(n):G[i][k],G[i][k-1]=G[i][k-1],G[i][k]
			k=_X(k-1,1)
			if k==1:
				e0[0][0]=G[0][0]<<P
				if e0[0][0]<=0 or e0[0][0].bit_length()>BR:return None
	return B
def lattice_e(c,e):
	p=c["p"];f6,f9=M._pmul_h,M._pinv_h;z0,z1=c["pw"](c["gg"],e);h4=f6(z1,f9(z0,p),p);pA,pB=c["phi_A"],c["phi_B"]
	ga=[[(pB[i][k]-f6(h4,pA[i],p)[k])%p for k in _R(6)]for i in _R(48)]
	Mm=[[ga[i][rr]for i in _R(48)]for rr in _R(6)];fn=[];rx=0
	for b5 in _R(48):
		if rx==6:break
		d6=next((e6 for e6 in _R(rx,6)if Mm[e6][b5]!=0),None)
		if d6 is None:continue
		Mm[rx],Mm[d6]=Mm[d6],Mm[rx];iv=pow(Mm[rx][b5],-1,p);Mm[rx]=[(v*iv)%p for v in Mm[rx]]
		for e6 in _R(6):
			if e6!=rx and Mm[e6][b5]!=0:b8=Mm[e6][b5];Mm[e6]=[(Mm[e6][k]-b8*Mm[rx][k])%p for k in _R(48)]
		fn.append(b5);rx+=1
	assert _L(fn)==6
	i3=[i for i in _R(48)if i not in set(fn)];B=[];hp=p//2
	for pc in fn:v=[0]*48;v[pc]=p;B.append(v)
	for fc in i3:
		v=[0]*48;v[fc]=1
		for k,pc in _E(fn):
			f5=Mm[k][fc]
			if f5>hp:f5-=p
			v[pc]=-f5
		B.append(v)
	if l2_48d(B,c["G_Q"])is None:return None
	for v in B:
		b0=[0]*6;b1=[0]*6
		for i in _R(48):
			vi=v[i]%p
			if vi:
				for k in _R(6):b0[k]=(b0[k]+vi*pA[i][k])%p;b1[k]=(b1[k]+vi*pB[i][k])%p
		assert f6(h4,b0,p)==b1
	return B
def lattice(c,j):return lattice_e(c,random.Random(SEED0+j).randrange(1,c["r"]))
def admissible_cands(c,B):
	if B is None:return 0,0,[]
	a3,F3=c["B_pow"],c["F3"];(i4,i5),_=_p16_trees();gb,_,fw=rouche_cert();assert gb
	gc=[[_Q(B[i][idx]*a3[idx][k]for idx in _R(48))for k in _R(48)]for i in _R(48)]
	gd=[[[_Q(e6[k]*B[i][k]for k in _R(48))%3 for e6 in b9]for b9 in F3]for i in _R(48)]
	e8=set();c8=[];c9=0;ci=0
	def proc(idx,vv,f3,Av):
		nonlocal c9
		cb=_X(abs(x)for x in vv).bit_length()
		if cb>=O48_CB_CAP:return
		if not all(any(x for x in b9)for b9 in f3):return
		i6=_X(6,ceil((48*cb+fw+2)/54.0));N=exact_norm_kf(Av,i6)
		if N==0 or N%2==0 or N%3==0 or N%19==0:return
		nw=N not in e8;e8.add(N);g=_M.gcd(N,i5);e9=N;h5=1
		if g>1:
			for q in i4:
				if g%q==0:
					b3=0
					while e9%q==0:e9//=q;h5*=q;b3+=1
					if b3>=2 and has_deg_ge2_at_q(Av,q):return
					g//=q
					if g==1:break
		c9+=1
		if nw:c8.append((idx,_D(100.0*(log2(N)-c["ref"])),_D(100.0*log2(h5)),N))
	for i in _R(48):proc(ci,B[i],gd[i],gc[i]);ci+=1
	for i in _R(40):
		fi,bi,vi=gd[i],gc[i],B[i]
		for jj in _R(i+1,40):
			fj,bj,vj=gd[jj],gc[jj],B[jj];fp=[[(a+b)%3 for a,b in _Z(g1,g2)]for g1,g2 in _Z(fi,fj)]
			if all(any(x for x in g)for g in fp):proc(ci,[a+b for a,b in _Z(vi,vj)],fp,[a+b for a,b in _Z(bi,bj)])
			ci+=1;fm=[[(a-b)%3 for a,b in _Z(g1,g2)]for g1,g2 in _Z(fi,fj)]
			if all(any(x for x in g)for g in fm):proc(ci,[a-b for a,b in _Z(vi,vj)],fm,[a-b for a,b in _Z(bi,bj)])
			ci+=1
	return _L(e8),c9,c8
def _strip16(g):
	_,PA=_p16_trees();a=_M.gcd(PA,g)
	while a>1:
		while g%a==0:g//=a
		a=_M.gcd(a,g)
	return g
def sample(j,u=None):
	c=ctx(u);ns,c9,c8=admissible_cands(c,lattice(c,j));fo=0;fe=0
	for a in _R(_L(c8)):
		Na=c8[a][3]
		for b in _R(a+1,_L(c8)):
			gg=_M.gcd(Na,c8[b][3])
			if gg>1:
				gg=_strip16(gg)
				if gg>1:fo+=1;fe=_X(fe,gg.bit_length())
	return[ns,c9,[x[0]for x in c8],[x[1]for x in c8],[fo,fe],[x[2]for x in c8]]
def replay(js,full=False):
	if full:ctx(full=True)
	B=load();h6=[i for i in js if sample(i)!=B["rec"][i]]
	return{"replayed":_T(js),"mismatches":h6,"generator_recomputed":full,"ok":not h6}
def verify_o48_order_and_l2():
	a3,G_Q,F3=o48_data();H=M.H_COEFFS
	F6,F4,F2,F0=M.F_REC_COEFFS[6],M.F_REC_COEFFS[4],M.F_REC_COEFFS[2],M.F_REC_COEFFS[0]
	def mul_kh(a,b):
		r=[0]*11
		for i in _R(6):
			ai=a[i]
			if ai:
				for j in _R(6):r[i+j]+=ai*b[j]
		for k in _R(10,5,-1):
			c=r[k]
			if c:
				for i in _R(6):r[k-6+i]-=c*H[i]
		return r[:6]
	def mul_kf(a,b):
		A=[a[6*d:6*d+6]for d in _R(8)];B=[b[6*d:6*d+6]for d in _R(8)];C=[[0]*6 for _ in _R(15)]
		for i in _R(8):
			if any(A[i]):
				for j in _R(8):
					if any(B[j]):
						t=mul_kh(A[i],B[j])
						for k in _R(6):C[i+j][k]+=t[k]
		for b7 in _R(14,7,-1):
			f0=C[b7]
			if any(f0):
				for d1,fc in((8,F0),(6,F2),(4,F4),(2,F6)):
					t=mul_kh(f0,fc)
					for k in _R(6):C[b7-d1][k]-=t[k]
		return[C[d][k]for d in _R(8)for k in _R(6)]
	f7=[[_F(a3[i][j])for j in _R(48)]+[_F(1 if i==j else 0)for j in _R(48)]for i in _R(48)]
	for b5 in _R(48):
		d6=next(r for r in _R(b5,48)if f7[r][b5]!=0);f7[b5],f7[d6]=f7[d6],f7[b5];c7=1/f7[b5][b5];f7[b5]=[x*c7 for x in f7[b5]]
		for r in _R(48):
			if r!=b5 and f7[r][b5]!=0:b8=f7[r][b5];f7[r]=[f7[r][k]-b8*f7[b5][k]for k in _R(96)]
	a2=[e6[48:]for e6 in f7];h7=(a3[0][0]==-O48_DEN and all(x==0 for x in a3[0][1:]));fy=1
	for e6 in a2:
		for x in e6:fy=_M.lcm(fy,x.denominator)
	Bi=[[int(x*fy)for x in e6]for e6 in a2];h8=O48_DEN*fy;MT=[[[0]*48 for _ in _R(48)]for _ in _R(48)];ge=0
	for i in _R(48):
		for j in _R(i,48):
			raw=mul_kf(a3[i],a3[j])
			for m in _R(48):
				d0=_Q(raw[k]*Bi[k][m]for k in _R(48))
				if d0%h8!=0:ge+=1
				else:v=d0//h8;MT[i][j][m]=MT[j][i][m]=v
	tw=[_Q(MT[k][m][m]for m in _R(48))for k in _R(48)]
	Tm=[[_Q(MT[i][j][k]*tw[k]for k in _R(48))for j in _R(48)]for i in _R(48)]
	Mb=[_T(r)for r in Tm];d9=1
	for k in _R(47):
		if Mb[k][k]==0:sw=next(r for r in _R(k+1,48)if Mb[r][k]!=0);Mb[k],Mb[sw]=Mb[sw],Mb[k]
		d6=Mb[k][k]
		for i in _R(k+1,48):
			for j in _R(k+1,48):Mb[i][j]=(Mb[i][j]*d6-Mb[i][k]*Mb[k][j])//d9
		d9=d6
	h9=abs(Mb[47][47]);ha=(h9==O48_DISC_EXACT);c=ctx();p,ro,J=c["p"],c["r"],c["J"];f6=lambda a,b:M._pmul_h(a,b,p)
	def fp12_mul(x,y):return([(a+b)%p for a,b in _Z(f6(x[0],y[0]),f6(f6(x[1],y[1]),J))],[(a+b)%p for a,b in _Z(f6(x[0],y[1]),f6(x[1],y[0]))])
	gf=True
	for i,j in((0,1),(1,1),(2,3),(5,7),(11,13),(17,19),(23,29),(31,37),(41,43),(46,47)):
		i7=fp12_mul((c["phi_A"][i],c["phi_B"][i]),(c["phi_A"][j],c["phi_B"][j]))
		b4=MT[i][j]
		rA=[_Q(b4[m]*c["phi_A"][m][k]for m in _R(48))%p for k in _R(6)]
		rB=[_Q(b4[m]*c["phi_B"][m][k]for m in _R(48))%p for k in _R(6)]
		if i7!=(rA,rB):gf=False
	hc=(_M.gcd(2*3*19,p*ro)==1);Gm=[[G_Q[i][j]-(O48_SCALE if i==j else 0)for j in _R(48)]for i in _R(48)];hd=1;gh=True
	for k in _R(48):
		pv=Gm[k][k]
		if pv<=0:gh=False;break
		for i in _R(k+1,48):
			for j in _R(k+1,48):Gm[i][j]=(Gm[i][j]*pv-Gm[i][k]*Gm[k][j])//hd
		hd=pv
	fb,he,fw=rouche_cert();hf=48*O48_CB_CAP+fw;_,fq,_=_get_split_primes(40);fs=(fq//2).bit_length()-1;f8=bool(fb and 2*(1<<(48*O48_CB_CAP))*he.numerator<fq*he.denominator and fs>hf)
	hg,hh,hj,gi,fz,g0=200000,6,11,14,9,6
	hk=(1081*(6*fz*gi)+47*5600+47*(6*fz*gi))+(47*48*(6*g0*hh)+47*48*(6*g0*hj)+1081*(6*g0*fz))+150000;gj=hg*hk+70000000
	return{"ok":bool(h7 and ge==0 and ha and gf and hc and gh and f8 and gj<=DESC.FIX_LLL),"one_in_o48_ok":h7,"ring_closure_errs":ge,"disc_exact_ok":ha,"disc_log2":_D(log2(h9),6),"phi_f_hom_ok":gf,"coprime_2_3_19_pr_ok":hc,"bareiss_gq_pd_20_ok":gh,"rouche_48_disk_ok":fb,"rouche_norm_const_ceil_bits":fw,"ng_hi_rouche_bits":hf,"crt40_half_mod_floor_bits":fs,"crt40_exact_covers_rouche_ok":f8,"p_bits_pure_int":192,"enforced_pass_cap":hg,"enforced_limbs_B_G_R_MU_Q":[hh,hj,gi,fz,g0],"ir_per_pass_pure_int":hk,"univ_boot_o48_wc_ir_int":gj,"univ_boot_o48_wc_ir_log2":_D(log2(gj),4),"fix_lll_budget_log2":_D(log2(DESC.FIX_LLL),4),}
def alpha16(S=None):
	S=S or load();L=[_Q(i[5])/1e2 for i in S["rec"]];F=[_L(j[5])for j in S["rec"]];A=_L(L);I=_Q(L)/_Q(F);R=_Q(F)/A
	T=sqrt(_Q((a-I*b)**2 for a,b in _Z(L,F))/(A-1)/A)/R;O=_Q(log2(a)/(a-1)for a in M._primes_upto(1<<16));W=0.08
	G=[[2.0**(W*o/1e2)for o in k[5]]for k in S["rec"]];K=_Q(F);P=_Q(map(_Q,G))/K;U=[(_Q(l)**2-_Q(a*a for a in l))/P**2 for l in G]
	Q=[_L(m)*(_L(m)-1)for m in G];V=_Q(U)/_Q(Q);Y=sqrt(_Q((a-V*b)**2 for a,b in _Z(U,Q))/(A-1)/A)/(_Q(Q)/A)
	Z=((K*P)**2-_Q(_Q(a)**2 for a in G))/P**2/(K*K-_Q(_L(a)**2 for a in G))
	gk=_Q(a[4][0]for a in S["rec"]);gl=_Q(_L(a[5])*(_L(a[5])-1)//2 for a in S["rec"])
	return{"kept_pairs":gl,"kept_pairs_sharing_a_prime_above_2_16":gk,"max_shared_rough_bits":_X(a[4][1]for a in S["rec"]),"kept":_Q(F),"lattices":A,"mean_kept":_D(R,3),"mean_s16":_D(I,4),"se_lattice":_D(T,4),"e_uniform":_D(O,4),"alpha_emp":_D(O-I,4),"alpha_emp_plus_3se":_D(O-I+3*T,4),"pair_moment_k008_within_lattice":_D(V,4),"pair_moment_k008_within_se":_D(Y,4),"pair_moment_k008_between_lattices":_D(Z,4),}
def rough_med_audit(js,max_p=1<<20):
	T=bytearray(b"\x01")*(max_p+1);T[:2]=b"\x00\x00"
	for N in _R(2,int(max_p**0.5)+1):
		if T[N]:T[N*N::N]=b"\x00"*((max_p-N*N)//N+1)
	W=[o for o in _R((1<<16)+1,max_p+1)if T[o]];J=_T(W)
	while _L(J)>1:J=[J[p]*J[p+1]if p+1<_L(J)else J[p]for p in _R(0,_L(J),2)]
	i8=J[0];hl=_Q(log2(a)/(a-1.0)for a in W);hm=1.0
	for q in W:hm*=(1.0-1.0/q)/(1.0-q**0.08/q)
	e=ctx();R,Z=[],[];tk=0;tb=0.0
	for j in js:
		_,_,c8=admissible_cands(e,lattice(e,j));O=[]
		for _,_,_,Nv in c8:
			V=Nv;P=_M.gcd(i8,V);h=1
			while P>1:
				while V%P==0:V//=P;h*=P
				P=_M.gcd(P,V)
			O.append(log2(h))
		tk+=_L(O);tb+=_Q(O);R.append(_Q(O)/_L(O));Z.append(_Q(2.0**(0.08*a)for a in O)/_L(O))
	gm=tb/tk
	se=sqrt(_Q((a-gm)**2 for a in R)/(_L(R)-1)/_L(R))if _L(R)>1 else 0.0
	return{"lattices":_T(js),"kept_norms":tk,"band_bits":[16,int(_D(log2(max_p)))],"mean":_D(gm,4),"se":_D(se,4),"e_unif":_D(hl,4),"alpha_med":_D(hl-gm,4),"moment_008_ratio":_D(_Q(Z)/_L(Z)/hm,4),"ok":True,}
def joint_ea_mini_audit(u_val=-3,n_lat=40):
	J,d,gn,U,Y,go,W,BM,T2=(14.0,20.0,72,6,96,16,110.0,17.5,80.0)if u_val==-3 else(16.0,21.0,72,7,96,16,130.0,19.0,96.0)
	def conv(a,b):
		d3=[0.0]*(_L(a)+_L(b)-1)
		for i,ai in _E(a):
			if ai:
				for j,bj in _E(b):d3[i+j]+=ai*bj
		return d3
	P=(d-J)/Y;r=[log1p(P/(J+aa*P))for aa in _R(Y)];AK=[r[i]if i<go else 0.0 for i in _R(Y)];AL=[r[i]if go<=i<gn else 0.0 for i in _R(Y)]
	AM=[r[i]if i>=gn else 0.0 for i in _R(Y)];s=[[1.0]];e=[[1.0]]
	for V in _R(1,U+1):s.append([x/V for x in conv(s[-1],AK)]);e.append([x/V for x in conv(e[-1],AL)])
	A4={}
	for N in _R(U+2):
		t=floor((W+1e-9-N*J)/P-N)
		if t<0:continue
		A5=e[N][:t+1]if N<=U else[];a=conv(e[N-1],AM)[:t+1]if N>=1 else[]
		for f in _R(U-N+2):
			Q=_T(A5)if A5 and f<=U-N else[]
			if a and f<=U-N+1:
				if not Q:Q=_T(a)
				else:
					an=_X(_L(Q),_L(a))
					Q=[(Q[i]if i<_L(Q)else 0.0)+(a[i]if i<_L(a)else 0.0)for i in _R(an)]
			if not Q or not any(Q):continue
			u=conv(s[f],Q);g=A4.setdefault(f+N,[])
			if _L(g)<_L(u):g.extend([0.0]*(_L(u)-_L(g)))
			for h,f5 in _E(u):g[h]+=f5
	R=J+go*P;A6=J+gn*P
	@_ft.lru_cache(None)
	def AP(m):
		E=0.0
		for D_,H_ in A4.items():
			I_=_N(_L(H_)-1,floor((m-D_*P-D_*J)/P))+1
			if I_<=0:continue
			E+=_Q(H_[i]*(M.rho((m-D_*J-i*P+ALPHA_BOOT)/J)if m-D_*J-i*P+ALPHA_BOOT>0 else 1.0)for i in _R(I_))
		return E
	@_ft.lru_cache(None)
	def PS(m,tau):
		if m<=tau:return 1.0
		if tau<=R:return M.rho(m/R)if m>0 else 1.0
		A7=64;st=(tau-R)/A7;AQ=[log1p(st/(R+i*st))for i in _R(A7)];v=[1.0];e4=M.rho(m/R)if m>0 else 1.0
		for V in _R(1,int(tau//R)+1):
			v=[x/V for x in conv(v,AQ)]
			for j,w in _E(v):
				if w and V*R+j*st<=tau+1e-9:dm=_X(m-V*R-(j+V)*st,0.0)/R;e4+=w*(1.0 if dm<=1.0 else M.rho(dm))
		return _N(1.0,e4)
	AR=lambda m:PS(m,W);nb=48;db=(BM-R)/nb;Pb=[log1p(db/(R+i*db))*1.0001 for i in _R(nb)];u2={0.0:1.0};cu=[1.0]
	for V in _R(1,int(W//R)+2):
		cu=[x/V for x in conv(cu,Pb)]
		for j,w in _E(cu):
			if w>1e-12:
				u_=_D((V*R+j*db)*2.0)/2.0
				if u_<=W:u2[u_]=u2.get(u_,0.0)+w
	ui=_T(u2.items())
	@_ft.lru_cache(None)
	def AT2(m):return _N(AR(m),_Q(w_*PS(m-_N(W,u_+0.5),_N(W-u_,T2))for u_,w_ in ui))
	g3=1<<int(d);k=bytearray(b"\x01")*(g3+1);k[:2]=b"\x00\x00"
	for S in _R(2,int(g3**0.5)+1):
		if k[S]:k[S*S::S]=b"\x00"*((g3-S*S)//S+1)
	A9=[i for i in _R(2,g3+1)if k[i]];AA=[]
	for h in _R(0,_L(A9),256):
		AB=A9[h:h+256];AC=1
		for S in AB:AC*=S
		AA.append((AC,AB))
	AD=ctx(u_val);AS=random.Random(SEED0+u_val)
	AT,AU,AV,AW,AX,i9,gp=2.0**R,2.0**J,2.0**A6,2.0**d,2.0**W,2.0**BM,2.0**T2
	def AE(nums):
		hn=1
		for B in nums:hn*=B
		E=[]
		for Q,ia in AA:
			F=_M.gcd(hn,Q)
			if F>1:E+=[an for an in ia if F%an==0]
		I=ho=I2=0;ht=hu=ft=0.0
		for B in nums:
			mv=log2(B);ht+=AR(floor(mv));hu+=AP(ceil(mv));ft+=AT2(floor(mv));N1=N2=C_=B;o1=o2=0
			for A in E:
				if C_%A==0:
					while C_%A==0:
						C_//=A
						if A<=AT:N1//=A
						if A<=i9:N2//=A
						if A>AU:
							if A<=AV:o1+=1
							elif A<=AW:o2+=1
			if N1<=AX:
				I+=1
				if N2<=gp:
					I2+=1
					if C_==1 and o1<=U and o2<=1:ho+=1
		return I,ht,ho,hu,I2,ft
	w,x,y,z,w2,x2=[],[],[],[],[],[];AF=AG=hv=AH=0
	for V in _R(n_lat):
		_,_,c8=admissible_cands(AD,lattice_e(AD,V+1));l=[gq[3]for gq in c8];AH+=_L(l);Aa,Ab,Ac,Ad,ib,ic=AE(l)
		w.append(Aa);x.append(Ab);y.append(Ac);z.append(Ad);w2.append(ib);x2.append(ic)
		Ae,_,Af,_,id,_=AE([AS.randrange(_X(2,int(al*0.99)),int(al*1.01)+2)for al in l])
		AF+=Ae;AG+=Af;hv+=id
	AJ=_Q(w)/_Q(x);Ag=_Q(y)/_X(1e-12,_Q(z));gr=_Q(w2)/_Q(x2)
	return{"u":u_val,"lattices":n_lat,"kept":AH,"x_ea":_D(R,2),"tau":W,"b_mid":BM,"tau2":T2,"LB":J,"L_mid":_D(A6,2),"L_top":d,"surv_obs":_Q(w),"surv_ctrl":AF,"surv_mod":_D(_Q(x),1),"surv_vs_mod":_D(AJ,4),"g2_obs":_Q(w2),"g2_ctrl":hv,"g2_mod":_D(_Q(x2),1),"g2_vs_mod":_D(gr,4),"g2_vs_d2_mod":_D(gr/2.0,4),"use_obs":_Q(y),"use_ctrl":AG,"use_mod":_D(_Q(z),2),"use_vs_mod":_D(Ag,4),"ok":AJ<=1.0 and gr<=1.0,}
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=0.0,tau2=0.0):
	fl=_M.floor;w=_L(rows)
	assert w and rows[0][0]==LB and LB<=x_ea<=nA<nB and all(rows[i][1]==rows[i+1][0]for i in _R(w-1))and rows[-1][1]>=nB and _L(vals)==w and all(v>=0 for v in vals)
	c=[_W(a).as_integer_ratio()for a in vals];e=_X(v.bit_length()-1 for _,v in c);r=[a<<(e-b.bit_length()+1)for a,b in c]
	if tau2>0.0 and b_mid>x_ea:
		l1,l2=fl(tau),fl(tau2);it={}
		for i,(h,_)in _E(rows):
			if h<nA:
				k2=(0 if h<x_ea else fl(h),0 if h<b_mid else fl(h))
				if k2 not in it or r[i]>it[k2][0]:it[k2]=(r[i],i)
		y=[(a1,a2,v,j)for(a1,a2),(v,j)in sorted(it.items())if v>0]
		la=[{(0,0):(0,None)}]
		for _ in _R(kA):
			pr=la[-1];nx={st:(v,None)for st,(v,_)in pr.items()}
			for(t1,t2),(v,_)in pr.items():
				for a1,a2,hv,j in y:
					n1,n2=t1+a1,t2+a2
					if n1<=l1 and n2<=l2:
						nv=v+hv
						if nv>nx.get((n1,n2),(-1,None))[0]:nx[(n1,n2)]=(nv,(t1,t2,j))
			# Exact 2D Pareto pruning: drop (t1,t2) strictly dominated by some (u1<=t1, u2<=t2) with v>=
			pn={};fr=[]
			for(t1,t2),(v,bk)in sorted(nx.items()):
				if any(u2<=t2 and uv>=v for u2,uv in fr):continue
				pn[(t1,t2)]=(v,bk);fr=[(u2,uv)for u2,uv in fr if not(u2>=t2 and uv<=v)];fr.append((t2,v))
			la.append(pn)
		s=-1;m=None;bs=(0,0)
		for(t1,t2),(v,_)in la[kA].items():
			if v>s:s=v;m=None;bs=(t1,t2)
			for j,(h,j0)in _E(rows):
				if j0>nA and h<nB:
					hm=_X(h,nA);b1=fl(hm);b2=0 if hm<b_mid else fl(hm)
					if t1+b1<=l1 and t2+b2<=l2 and v+r[j]>s:s=v+r[j];m=j;bs=(t1,t2)
		b=[];st=bs
		for i in _R(kA,0,-1):
			_,bk=la[i][st]
			if bk is not None:st=(bk[0],bk[1]);b.append(bk[2])
		assert _Q(r[i]for i in b)+(r[m]if m is not None else 0)==s
		return _F(s,1<<e),{"A":b,"B":m}
	y=[];f=-1
	for a,h,j in sorted((0 if h<x_ea else fl(h),-r[i],i)for i,(h,_)in _E(rows)if h<nA):
		if -h>f:y.append((a,-h,j));f=-h
	l=fl(tau);k=[[0]*(l+1)]
	for _ in _R(kA):
		g=k[-1];z=g[:]
		for a,h,j in y:z[a:]=[u if u>v+h else v+h for u,v in _Z(z[a:],g)]
		k.append(z)
	s=k[kA][l];m=None
	for j,(h,j0)in _E(rows):
		if j0>nA and h<nB:
			a=fl(_X(h,nA))
			if a<=l and k[kA][l-a]+r[j]>s:s=k[kA][l-a]+r[j];m=j
	t=l-(fl(_X(rows[m][0],nA))if m is not None else 0);b=[]
	for i in _R(kA,0,-1):
		for a,h,j in y:
			if a<=t and k[i-1][t-a]+h==k[i][t]:b.append(j);t-=a;break
	assert _Q(r[i]for i in b)+(r[m]if m is not None else 0)==s
	return _F(s,1<<e),{"A":b,"B":m}
def verify_boot_gate_knapsack(desc,desc_data,c_mesh=96):
	from itertools import combinations_with_replacement as cw
	fl,ce=_M.floor,_M.ceil;bg=boot_gate_knapsack
	def ag(x):
		v=_W(x)
		return _M.nextafter(v,_M.inf)if _F(v)<x else v
	h=desc;j=h["boot_knap"];v=[tuple(a)for a in j["rows"]];aj,ab,n,_=desc_data["boot"];ac,r=desc_data["ea"];ak=desc_data["plan59"];l=_W(_N(a[0]for a in ak))
	al=(aj-l)/c_mesh;s=l+ac*al;i=l+ab*al;e=_W(aj);bm=h.get("boot_2gate_b_mid",0.0)if h.get("boot_2gate_on")else 0.0;t2=h.get("boot_2gate_tau2",0.0)if h.get("boot_2gate_on")else 0.0
	am=j["params"]=={"LB":l,"x_ea":s,"nA":i,"nB":e,"kA":n,"tau":r,"b_mid":bm,"tau2":t2}and h["lb"]==l
	an=v==sorted((a[0],a[1])for a in ak if a[2]=="f")and v[0][0]==l and all(v[k][1]==v[k+1][0]for k in _R(_L(v)-1))and v[-1][1]>=e
	t=lambda vs,lm:_X([ax for(aw,_),ax in _Z(v,vs)if aw<lm-1e-9]+[0.0])
	z=lambda vs:n*t(vs,i)+t(vs,e);a0,a1,ao=j["w_vals"],j["phi_vals"],j["c_vals"]
	ap=all(abs(h[kw]-z(vs)-h.get(kb,0.0))<=1e-12*_X(1.0,h[kw])for kw,vs,kb in(("w_dag_one_wc",a0,"bbw"),("phi_dag_one_wc",a1,"bbp"),("c_det_one_wc",ao,"bbc")))
	def ck(rs,cf,vs,vl,xe,na,nb,k,ta,f_,bm_=0.0,t2_=0.0):
		ff=fl if f_ else _W;hr=[rs[y]for y in cf["A"]];br=rs[cf["B"]]if cf["B"]is not None else None
		ok2=True if not(t2_>0.0 and bm_>xe)else(_Q(0 if y[0]<bm_ else ff(y[0])for y in hr)+(0 if(not br or _X(br[0],na)<bm_)else ff(_X(br[0],na)))<=ff(t2_))
		return _L(hr)<=k and all(y[0]<na for y in hr)and(br is None or br[1]>na and br[0]<nb)and _Q(0 if y[0]<xe else ff(y[0])for y in hr)+(ff(_X(br[0],na))if br else 0)<=ff(ta)and ok2 and _Q(_F(vs[y])for y in cf["A"])+(_F(vs[cf["B"]])if br else 0)==vl
	def bf(rs,vs,xe,na,nb,k,ta,f_,bm_=0.0,t2_=0.0):
		hs=[_F(y)for y in vs];d=1
		for y in hs:d=d*y.denominator//_M.gcd(d,y.denominator)
		js=[int(y*d)for y in hs];ff=fl if f_ else _W;g2=t2_>0.0 and bm_>xe
		qs=[(0 if y<xe else ff(y),0 if(not g2 or y<bm_)else ff(y),u)for(y,_),u in _Z(rs,js)if y<na]
		bs=[(ff(_X(y,na)),0 if(not g2 or _X(y,na)<bm_)else ff(_X(y,na)),u)for(y,w),u in _Z(rs,js)if w>na and y<nb]+[(0,0,0)]
		ta=ff(ta);ta2=ff(t2_)if g2 else 10**9;bd=0
		for kk in _R(k+1):
			for cb in cw(qs,kk):
				l1=_Q(y[0]for y in cb);l2=_Q(y[1]for y in cb)
				if l1<=ta and l2<=ta2:
					mv=_Q(y[2]for y in cb)
					for u1,u2,ov in bs:
						if l1+u1<=ta and l2+u2<=ta2 and mv+ov>bd:bd=mv+ov
		return _F(bd,d)
	a4=a5=a6=True;aq={}
	for ad,u_,ae,v_,gs in(("w",a0,h["w_dag_one"],h["w_dag_one_wc"],h.get("bbw",0.0)),("phi",a1,h["phi_dag_one"],h["phi_dag_one_wc"],h.get("bbp",0.0)),("c_det",ao,h["c_det_one"],h["c_det_one_wc"],h.get("bbc",0.0))):
		w_,f_=bg(v,u_,l,s,i,e,n,r,bm,t2);w1_,_=bg(v,u_,l,s,i,e,n,r)
		a4&=abs(ae-((_N(ag(w_),v_-gs)if j["on"]else v_-gs)+gs))<=1e-12*_X(1.0,abs(ae))
		a5&=ck(v,f_,u_,w_,s,i,e,n,r,False,bm,t2);a6&=w_<=w1_<=_F(n)*_F(t(u_,i))+_F(t(u_,e))
		aq[ad]={"bound":_W(w_),"bound_1gate":_W(w1_),"worst_row":v_,"ratio":_W(w_)/v_,"A_rows":[v[y]for y in sorted(f_["A"])],"B_row":v[f_["B"]]if f_["B"]is not None else None}
	a7=[y for y in _R(_L(v))if v[y][0]>=120];at=[v[y]for y in a7];p_=[(5*y,5*y+5)for y in _R(7)];au=[4.0,20.0,7.0,30.0,100.0,3.0,40.0]
	av=[(at,[a0[y]for y in a7],122.0,i,e,4,500,0.0,0.0),(at,[a1[y]for y in a7],122.0,i,e,4,430,132.0,290.0),(p_,[4.0,1.0,7.0,2.0,9.0,3.0,6.0],3.0,18.0,30.0,3,41,0.0,0.0),(p_,[4.0,1.0,7.0,50.0,9.0,3.0,6.0],3.0,18.0,30.0,3,41,11.0,28.0),(p_,au,5.0,20.0,30.0,3,41,12.0,26.0),(p_,au,5.0,20.0,30.0,3,33,0.0,0.0),(p_,[0.25]*7,3.0,18.0,30.0,3,41,10.0,25.0)]
	a8=a9=ba=True
	for y_,b_,d_,l_,t_,z_,g_,bm_,t2_ in av:
		w_,f_=bg(y_,b_,y_[0][0],d_,l_,t_,z_,g_,bm_,t2_);a8&=w_==bf(y_,b_,d_,l_,t_,z_,g_,False,bm_,t2_);a9&=ck(y_,f_,b_,w_,d_,l_,t_,z_,g_,False,bm_,t2_)
		ba&=w_<bg(y_,b_,y_[0][0],d_,l_,t_,z_,z_*l_+t_)[0]or b_[0]==0.25
	nq=48;gt=[20261126]
	def hr(m_):
		gt[0]=(gt[0]*0x5851f42d4c957f2d+0x14057b7ef767814f)&((1<<64)-1)
		return(gt[0]>>33)%m_
	def ae_(bd,x0,z0,q0):
		u_=[y for y in bd if x0<=y<=z0]
		if u_ and hr(2):return u_[hr(_L(u_))]
		b_=ce(x0*q0)
		return(b_+hr(fl(z0*q0)-b_+1))/q0
	g4=True;gu=gv=gw=0
	for r_i in _R(nq):
		hw=[1+hr(4)for _ in _R(5+hr(4))];gy=[0]
		for y in hw:gy.append(gy[-1]+y)
		o_=[y/2.0 for y in gy];y_=[(o_[y],o_[y+1])for y in _R(_L(hw))];hx=o_[-1];t_=ae_(o_,hx/2.0+0.5,hx,2);l_=ae_(o_,0.5,t_-0.5,2);d_=ae_(o_,0.0,l_,4);z_=1+hr(3)
		g_=(1+hr(int(z_*l_+t_)))/2.0;bm_=ae_(o_,d_,l_,4)if(r_i&1 and d_<l_)else 0.0;t2_=(1+hr(int(g_)))/2.0 if bm_>d_ else 0.0
		b_=[(hr(9)if hr(5)else 0)/4.0 for _ in y_];w_,f_=bg(y_,b_,0.0,d_,l_,t_,z_,g_,bm_,t2_)
		g4&=w_==bf(y_,b_,d_,l_,t_,z_,g_,True,bm_,t2_)and w_>=bf(y_,b_,d_,l_,t_,z_,g_,False,bm_,t2_)and ck(y_,f_,b_,w_,d_,l_,t_,z_,g_,True,bm_,t2_)
		gu+=w_<bg(y_,b_,0.0,d_,l_,t_,z_,z_*l_+t_)[0];gv+=f_["B"]is not None;gw+=any(y%1!=0 for y in(d_,l_,t_,g_,bm_,t2_))
	g4&=gu>=nq//3 and gv>=nq//4 and gw>=nq//4
	return{"ok":bool(am and an and ap and a4 and a5 and a6 and a8 and a9 and ba and g4),"params_from_stored_data_ok":am,"rows_tile_ok":an,"worst_row_rederived_ok":ap,"dp_reproduces_exported_ok":a4,"argmax_certificate_ok":a5,"bound_le_worst_row_exact_ok":a6,"equals_exhaustive_enumeration_ok":a8,"reduced_argmax_certificates_ok":a9,"reduced_budgets_bind_ok":ba,"random_instances_ok":g4,"random_instances":nq,"random_budget_binding":gu,"random_with_B_child":gv,"random_fractional_edges":gw,"reduced_instances":_L(av),"knap_on":j["on"],"gate_binds":h["w_dag_one"]<h["w_dag_one_wc"]and h["phi_dag_one"]<h["phi_dag_one_wc"],"bounds":aq,"tau":r,"tau2":t2,"b_mid":bm,"kA":n,"x_ea":s,"nA":i,"nB":e,}
