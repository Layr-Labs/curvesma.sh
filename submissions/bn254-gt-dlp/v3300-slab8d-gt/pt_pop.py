_Z0=True;_Z1=None;_Z2=False
_z=round;_A=bool;_B=bytearray;_C=tuple;_F=max;_G=sum;_H=range;_J=sorted;_K=enumerate;_L=all;_M=pow;_O=min;_P=next
_b='little';_d='ascii';_h='12x12';_i='machine_total_log2';_m='.Lw25c_w';_o='.Lw25p_w';_q='24x24';_r='score_node_log2';_s='nols64';_t='filtsim_raw';_v='f_node_log2';_w='64x64';_x='36x36';_y='work_allow'
import bisect,math;from fractions import Fraction as F;L2=math.log(2.);_R=_H;_T=_C;_N=len;_Z=float;_I=int;_E=_K;_D=dict;_cl=math.ceil;_fl=math.floor;_dU=math.log2;_sq=math.sqrt
def _sy(A):return _T(A[i][i]for i in _R(6))+_T(2*A[i][j]for i in _R(6)for j in _R(i+1,6))
def _pq(v):a,b,c,d,e,f=v;return(a*a,b*b,c*c,d*d,e*e,f*f,a*b,a*c,a*d,a*e,a*f,b*c,b*d,b*e,b*f,c*d,c*e,c*f,d*e,d*f,e*f)
def _mc(n,p,lo,hi):c=[F(_z((lo*(n-i)/n)*100),100)for i in _R(n)]+[F(0)];c+=[F(_z(hi*(i/p)**1.35*100),100)for i in _R(1,p+1)];return _T(c)
_a4={_w:(_mc(36,27,-.74,1.58),2048,9018,.6865,7370.),_x:(_mc(20,15,-.72,1.5),1024,3045,.693,2510.),_q:(_mc(13,10,-.7,1.45),512,1431,.7005,1192.),_h:(_C(F(x,100)for x in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)),256,423,.718,359.),'8x8':(_mc(4,3,-.6,1.1),128,216,.738,187.),'4x4':(_C(F(x,100)for x in(-35,-12,20)),64,48,.79,43.2),'2x2':((F(-15,100),),32,12,.8765,11.8)};_bU=((19.,21.25,_w,_q,0.),(21.25,23.25,_x,_h,0.),(23.25,25.25,_q,_h,0.),(25.25,27.75,_h,'4x4',0.),(27.75,29.5,'8x8','4x4',0.),(29.5,31.75,'4x4','2x2',0.),(31.75,32.25,'2x2','2x2',10.))
_cK=_C((a,b,(8.*_a4[g][3]+_a4[h][3])/9.,_a4[g][4]+.875*_a4[h][4],_a4[g][2]*(_a4[g][1]+1)+_a4[h][2]*(_a4[h][1]+1),_a4[g][2]+_a4[h][2],f)for(a,b,g,h,f)in _bU);_cj={_w:5941.0,_x:2017.6,_q:955.2,_h:286.2,'8x8':148.8,'4x4':34.2,'2x2':9.3};_dm=_C((a,b,(8.*_a4[g][3]+_a4[h][3])/9.,_cj[g]+.875*_cj[h],_a4[g][2]*(_a4[g][1]+1)+_a4[h][2]*(_a4[h][1]+1),_a4[g][2]+_a4[h][2],f)for(a,b,g,h,f)in _bU);_bA=_C(a*3*(1<<50)+1 for a in(159,163,206,213,223,241,254,255,264,278,290,306,309,316));_cJ=math.prod(_bA);_cu=1085.;_bV=25.1;_dJ=181835112
_bM=(44.5,46.,46.75,49.25,49.25,50.25,53.25,54.25,55.75,57.5,59.,59.75,61.5,62.25,64.);_cw=_C(x*1.125 for x in(80530636800.,40265318400.,20132659200.,10066329600.,5033164800.,2516582400.,72e7,36e7,18e7,9e7,45e6,22e6,11e6,6e6,3e6,15e5));_dn=4.517;_cs=4.4585;_ae=4.56;_a6=4.501;_e0={4:87.,5:138.,6:194.,7:274.,8:348.};_dZ={4:115.,5:173.,6:243.,7:325.,8:408.};_dY={4:87.,5:137.,6:192.,7:267.,8:343.};_dX={4:115.,5:168.,6:231.,7:315.,8:400.}
def _d9(A0,Q,b,l,L,K,R,x,n,u,J1,s,o,I,S,k,r):
	D=lambda a,c:A0*.5*(2.**(2.*c)/(2.*c*L-1.)-2.**(2.*a)/(2.*a*L-1.));d=_dm if _X5 else _cK;g=_G(s*t[2]*math.log(t[1]/t[0])for t in d);f=_G(A0*(2.**Q(t[1])-2.**Q(t[0]))*b*(u+2.+t[6]+J1*t[3])for t in d);m=_G(D(t[0],t[1])*K*t[4]for t in d);i=_G(D(t[0],t[1])*t[5]for t in d);j=_F(8.*K*t[4]*n*(2.**t[1])for t in d);e=_J(set(r)|{t[0]for t in d}|{t[1]for t in d});h=0
	for(a,c)in zip(e[:-1],e[1:]):
		if c<=I:t=_P(z for z in d if z[0]<=.5*(a+c)<=z[1]);v=8.*R*A0*.5*(2.**Q(c)-2.**Q(a))*8.+8.*D(a,c)*K*t[4]*8.+56.*D(a,c)*64.*t[5]
		else:v=8.*R*A0*.5*(2.**Q(c)-2.**Q(a))+8.*D(a,c)*K*2.+56.*D(a,c)*K
		h+=_F(1,math.ceil(v/o))
	return d[0][2],d[-1][2],g,f,m,i,j,h
def w19_b1_dq(a):return _L((lambda r:r[1]==F(1)and len(r[0])==Ke)(a(cs))for(cs,_,Ke,_,_)in _a4.values())
_q14_p51=tuple(a_*3*(1<<51)+1 for a_ in(25,45,55,62,68,73,103,127,132,139,145,153,158,168));_p14_p51=math.prod(_q14_p51)
def _dr(H,I,W,k,U,Z,X,Y,r,K,L,m,n,l,a,J,crt_ir=_Z1):
	c=_cu if crt_ir is _Z1 else crt_ir;d=((_Xw if _Xd else _YH)if _Xy else(_Xu if _Xd else _YF))if _X7 else _bV;s=(int(H)*64+383)//384;P=_F(2,(s-1).bit_length());h=([(1<<P,P,0.)]if P<=51 else[])+([(3*(1<<(P-2)),P-2,l*14.)]if P>=3 and P-2<=51 and 3*(1<<(P-2))>=s else[])
	for(Q,b,f)in h:
		_qq=_q14_p51 if _X6 else _bA;g=_p14_p51 if _X6 else _cJ
		if Q*((1<<384)-1)**2>=g-(g>>50)or any((q-1)%Q!=0 for q in _qq):continue
		i=_Z(Q);j=a(b,i);e=(K*(m-2.*j)if K>0. and b>=4 else 0.)+(L*(n-2.*j)if L>0. and b>=4 else 0.);t=(14.*(I*j*b+e)+W*c+k*d*14.+U*Z*14.+I/3.*f+(I*14.*Y if i>r else 0.)+X*14.)*i
		if t<J:J=t
	return J
_dG={}
def _cm(mu,fb):
	if mu<=0.:return 1.
	a=fb*L2/mu;c=lambda d:(1.+d)*math.log1p(d)-d if d>1e-6 else .5*d*d-d*d*d/6.;e,b=0.,_F(2.*_sq(a),a+2.)
	while c(b)<a:b*=2.
	for _ in _R(80):
		m=.5*(e+b)
		if c(m)<a:e=m
		else:b=m
	return 1.+b*(1.+1e-9)
def _eV(M):
	k=_T(_A(getattr(M,n,_Z2))for n in('_Xq','_Xp','_Xo','_al','_Xn','_Xm','_Xl','_Xe','_Xk','_Xj','_Xh','_Xi'))+(_cF(),)
	if k in _dG:return _dG[k]
	a=[1];t=1;d=1<<57
	while t<d:t=_O(d,_F(t+1,_fl(t*1.005)));a.append(t)
	n=_N(a)
	def bp(f):
		v=[_Z1]*n;r=[0.]*n
		def e(i):
			x=v[i]
			if x is _Z1:x=v[i]=M._1(a[i],f)
			return x
		c=r[0]=e(0)
		def g(l,h):
			nonlocal c;z=e(h);w=z/_Z(a[l])
			if w<=c:r[l+1:h+1]=[c]*(h-l);return
			if h-l==1 or e(l)==z:c=w;r[l+1:h+1]=[c]*(h-l);return
			m=(l+h)>>1;g(l,m);g(m,h)
		g(0,n-1);return r
	o,j=bp(_Z0),bp(_Z2)
	def mk(pr,fl):
		def fn(x):p=_F(1,_cl(x));i=bisect.bisect_right(a,p)-1;b=pr[i];return _F(b,M._1(p,fl)/_Z(a[i]))if p>a[i]else b
		return fn
	r=(mk(o,_Z0),mk(j,_Z2));_dG[k]=r;return r
def _sb(M,R,k,lo,hi,J,i,l,n,m):
	D=_cl(_cl(M.K4(lo,hi,J)/64.)/_Z(i));d=1.25506*2.**(.5*hi)/(.5*hi*L2)+J*1.25506*2.**hi/(hi*L2);S=_F(1,_cl(_dU(_F(2.,d)))-_z(_dU(i)));c=hi/64.;a=0.
	for W in _R(S):f=d/(_Z(i)*(2**W));g=_O(_Z(D),_F(2.,_cl(_cm(f,102+W)*f)*c));X=_O(1.,(k-1.)/(2**W));Y=X*(k/2.)*R;e=d/(_Z(i)*(2**(W+1)));b=_O(.5*D,_F(2.,_cl(_cm(e,103+W)*e)*c));h=4.9 if b>=(1<<20)else(5.6 if b>=1024 else 12.);a+=_Z(i)*D*(l(g)+16.)+_Z(i)*_O(.5*D,Y*b)*h*l(b)+X*m+Y*32680.
	return D,a
def _cV(M,R,lf,lg):
	g,e=_eV(M);O=I=0.;d={}
	for(a,J,E,K,j)in(('f',M.Jd,lf,448,7),('g',M.JV,lg,512,8)):
		C=R*j;n=_cl(_dU(_F(2.,C)));i=3.*M._1(C,_Z0)+_G(C*(g(_F(8.,C/(2**k)))+e(_F(8.,C/(2**k)))+16.)for k in _R(n));B=_cl(M.K4(0.,33.,J)/64.);b=_cl(C/B);Q=_cl(_dU(_F(2.,B)));c=Q*(M._1(B,_Z0)+16.*B)+b*(3.*M._1(B,_Z0)+Q*(M._1(B,_Z0)+M._1(B,_Z2)+16.*B))+R*(2.*(2.*K*(12.*j+16.))+4e4);l,p=_sb(M,R,K//19,19.,33.,J,1,g,e,i);o,m=_sb(M,R,K//33,33.,E,J,4,g,e,i);Z=c+p+m+R*6e5+R*1.05e6;d[a]=Z;O+=Z
		for f in(o,l):G=_F(2,_cl(_dU(_F(2,f))));h=3.*(1<<(G-2))if G>=3 and 3*(1<<(G-2))>=f else _Z(1<<G);I=_F(I,28.*h+24.*f+32.*C+8.*R)
	d['total_ir']=O;d['ram_log2']=_dU(I);return d
def _cW(M,lf,lg,d=_Z1):
	a=0.
	for(b,j)in((lf,M.Jd),(lg,M.JV if d is _Z1 else d)):W=_cl(M.K4(0.,b,j)/64.);c=_cl(_dU(_F(2.,W)));a+=_G(_cl(W/_Z(1<<(k+1)))*(M._1(_Z(1<<(k+1)),_Z0)+3.*_Z(1<<(k+1)))for k in _R(c))
	return a
def _eN(D,C):
	import hashlib,struct as s
	if'w27v2_slab'in D:
		l=D['w27v2_slab'];O=l['len'];q=C[-O:];C=C[:-O];l['sha_ok']=(hashlib.sha256(q).hexdigest()[:16]==l['sha16']);u=l['ns']*l['ds'];h_=u>>1;G,L,J,k1,U,k2,b2=l['step'],l['s1'],l['s2'],l['k1'],l['b1'],l['k2'],l['b2'];x0=l['xl0'];p=[]
		for i in _H(u):A=x0+(q[i]|(((q[u+(i>>1)]>>(4*(i&1)))&15)<<8))*G;H=q[u+h_+i];p.append((A,k1*A+U+(H>>4)*L,k2*A+b2+(H&15)*J))
		l['rows']=p
	if'w23_clat'in D:
		l=D['w23_clat'];O=l['len'];q=C[-O:];C=C[:-O];l['sha_ok']=(hashlib.sha256(q).hexdigest()[:16]==l['sha16']);u=26*l['nd'];h_=u>>1;G,L,J,k1,U,k2,b2=l['step'],l['s1'],l['s2'],l['k1'],l['b1'],l['k2'],l['b2'];p=[]
		for i in _H(u):A=3.+(q[i]|(((q[u+(i>>1)]>>(4*(i&1)))&15)<<8))*G;H=q[u+h_+i];p.append((A,k1*A+U+(H>>4)*L,k2*A+b2+(H&15)*J))
		l['rows']=p
	if'w23_pool'in D:
		y=D['w23_pool'];z=y['len'];v=C[-z:];C=C[:-z];h=y['nb'];W=y['f0'];g0=y['g0'];X=v[:h-1];V=v[h-1:2*h-1];c0=v[2*h-1:3*h-1];Y=v[3*h-1:4*h-1];Z=v[4*h-1:5*h-1];N=W;T=[]
		for i in _H(h):
			if i:N+=X[i-1]*50
			e=c0[i]|(Y[i]<<8)|(Z[i]<<16);T.append([N/100.,(g0+V[i]*50)/100.,e,e])
		D['pool_quad']['bins']=T
	d,f,R,E,B=D['descent'],D[_t],_H,_K,int.from_bytes;w=s.unpack_from
	if'_p59_len'not in d:return
	z,M=d.pop('_p59_len'),f['_len'];P,F=C[-z-M:-M],C[-M:];n=w('<H',P)[0];o=2;c=[]
	for _ in(0,1):
		a=0;t=[]
		for x in w(f'<{n}h',P,o):a+=x;t.append(a/4.)
		c.append(t);o+=2*n
	S=['f'if b<1 else'g'for b in P[o:o+n]];o+=n;d['plan59']=[[c[0][i],c[1][i],S[i]]+[P[o+k*n+i]for k in R(6)]for i in R(n)];m=w('<H',F)[0];o=2;g=[];K=1,10**17,10**17,1000,10**6,10**6,10**6,10**6,10**6,10**6,10**6,1,1,1,1;I=0,12,13,14
	for i,k in E(K):
		if i in(1,2):g.append([B(bytes(F[o+b*m+r]for b in R(5)),_b)/k for r in R(m)]);o+=5*m
		elif i in(0,11,12,13):g.append([x if i in I else float(x)for x in F[o:o+m]]);o+=m
		elif i in(3,14):g.append([x if i in I else x/k for x in w(f'<{m}H',F,o)]);o+=2*m
		else:g.append([B(bytes(F[o+b*m+r]for b in R(4)),_b)/k for r in R(m)]);o+=4*m
	Q={};j=0
	for k,e in zip(f['_k'],f['_n']):Q[k]=[[g[i][j+r]for i in R(15)]for r in R(e)];j+=e
	D[_t]=Q
_eo={'lf':65.0,'lg':65.5,'exc':0.00666,'W':13.0,'p_min':19,'p_cut':34.0,'p_mid':39.0,'p_lat':39.0,'lx2':65.5,'slack':86.0,'slack_b':_Z1,'w_sb':64,'c_tail_z6':292.0,'margin':0.005,_y:1.0};_YB={'lf':66.0,'lg':66.25,'exc':0.00573,'W':18.0,'p_min':19,'p_cut':34.0,'p_mid':39.0,'p_lat':39.0,'lx2':66.25,'slack':86.0,'slack_b':_Z1,'w_sb':64,'c_tail_z6':292.0,'margin':0.005,_y:1.0};_YA=1.103e-09;_bo=((6,6,6,9),(6,6,6,9),(6,6,5,9),(6,5,5,9),(5,5,5,9),(5,5,4,9),(5,4,4,9),(4,4,4,9),(4,4,4,9),(4,4,3,9),(4,3,3,9),(4,3,3,9),(3,3,3,9),(3,3,3,9),(3,3,2,9),(3,2,2,9));_bK=_C(41.5+i*(25./16.)for i in _H(1,16));_XV=0.0145;_XW=0.0010;_XX=1e-3;_XS=4.0e14
_XY=((6,6,6,11),(6,6,6,11),(6,6,6,11),(6,5,5,11),(5,5,5,11),(5,5,5,11),(5,5,4,11),(5,4,4,11),(4,4,4,11),(4,4,4,10),(4,4,3,10),(4,3,3,10),(3,3,3,10),(3,3,3,9),(3,3,2,8),(3,2,2,8));_mkpt=lambda cf,k:_C(_z((1<<(c[0]+c[1]+c[2]-1))*(11e3*(2.**(.215*(66.5-(41.5+(i+.5)*(25./16.)))))+k*(1<<(c[3]+1))),-2)for i,c in _K(cf));_cr=_mkpt(_bo,.8);_YC=_mkpt(_XY,1.6);_XR=_mkpt(_XY,2.5);_bF=_mkpt(_bo,1.6)
_cY=4.4527;_cZ=4.4377;_Yz=1.53;_XO=2.36;_ds=39.;_d0=41.5;_dd=2.58;_Yh=3.27;_Yi=3.21;_Yj=4.92;_Yk=.197;_Yf=1932.;_Yg=2969.4;_Yc=2560.;_Yd=5570.;_Ye=9170.
def Lr(M):
	G=_N(M);F=[A[:]for A in M];H=1.
	for D in _R(G):
		I=_F(_R(D,G),key=lambda r:abs(F[r][D]))
		if I!=D:F[D],F[I]=F[I],F[D];H=-H
		J=F[D][D];H*=J
		for K in _R(D+1,G):
			N=F[K][D]/J
			for L in _R(D,G):F[K][L]-=N*F[D][L]
	return H
def _e8(e,lf,lg,exc,nf=403.5,ng=468.2):
	M=e.KG(lf,lg);E=[];a=math.exp;b=math.log;d=e.Kh
	for(O,B)in((nf,lf),(ng,lg)):
		P=O/B;Q=_z((B-3e1)*10)
		for R in _R(Q):I=3e1+R*.1;F=I+.1;J=d(P,F/B);E.append((2.**(M-F)*6.*J,J*b(F/I)))
	def S(ev):
		def G(h):
			B=0.;F=1.-h
			for(G,H)in E:
				C=G*ev
				if C<1e2:B+=H*a(-C*F)
			return 1.-a(-B)
		B=1.
		for _ in _R(100):
			F=G(B)
			if abs(F-B)<1e-10:return F
			B=F
		return B
	def K(ev):
		F=S(ev);G=ev*(1.-F);H=0.
		for(I,J)in E:B=I*G;H+=J/I*(1.-(1.+B)*a(-B)if B<1e2 else 1.)
		return F,G-H
	T,X=K(exc);L,G=.001,1.;c=1e1*e.TEXC_REL
	for _ in _R(24):
		H=.5*(L+G)
		if K(H)[1]<=c:L=H
		else:G=H
	return _D(h=T,exc_crit=G,stalls=X<=c)
def F5(d,e,a):
	K=d*_sq(a)/e;M=N=0.;L=120
	for R in _R(L):
		B=(R+.5)/L;O=5.*B**4/L;G=_sq(_F(0.,1.-B*B));N+=O*(32./35.)*G**7;P=0.
		for S in _R(4):
			H=-G-S/4.*K
			while H<G:
				I=_F(-G,H);J=_O(G,H+K)
				if J>I:Q=0. if I<=0.<=J else _O(abs(I),abs(J));P+=(J-I)*_F(0.,1.-B*B-Q*Q)**3
				H+=K
		M+=O*(P/4.)
	return M/N
_Yl=4.3990;_Ym=4.3830;_Yn=4.3310;_bQ=4.4069;_bG=4.4276;_bq=4.4159;_br=4.4445
def _dq(f,h,i,e,d):
	if not h:return _Z1,_Z1
	if i and e and d:
		if _X9 and _Xb and _XB:a=_Yu if f>=41.25 else _Yv if f>=40.5 else _Yw
		elif _X9 and _Xb:a=_Yr if f>=41.25 else _Ys if f>=40.5 else _Yt
		elif _Xb:a=_Yo if f>=41.25 else _Yp if f>=40.5 else _Yq
		else:a=_Yl if f>=41.25 else _Ym if f>=40.5 else _Yn
		return a+_cX['clat_delta'],_YC
	m={(_Z2,_Z0,_Z0):(_bQ,_YC),(_Z0,_Z2,_Z0):(_bG,_YC),(_Z0,_Z0,_Z2):(_bq,_bF),(_Z0,_Z2,_Z2):(_br,_cr),(_Z2,_Z2,_Z2):(_Z1,_Z1)};assert(i,e,d)in m;return m[i,e,d]
def _eh(h,M,a,b,c,d,e,f,g):
	return h.main(w14_hires=a,w15_2z=b,w17_16t=c,w17_sz4d=d,w19_polx2b=e,w20_pp3i=f,w22_dead_a=g,w22_crt14=_A(M._Xq),w24_mask64=_X4,w24_d5=_X2,w25_k2=_A(_X6 and M._Xq),w25_k3=_X7,w25_k4=_X8,w25_lut15=_X9,w27_slab8d=_A(getattr(M,'_XD',0)and _X9 and M._ao and M._an and g)),_Z0,_Z0
_YD=708.0;_Xs=891.0;_Yy=_G((1<<30)+(q+(1<<30)-1)//(1<<30)for q in _bA);_XU=_Yy*128;_XT=144.*_Yy;_Z4=61.5
def _bI(d):c=[[complex(r,i)for r,i in row]for row in d['EMB_ZK']];b=[[abs(_G(d['UMATS'][k][i][0]*c[s][i]for i in _H(6)))**2 for s in _H(3)]for k in _H(6)];a=_C(_C(b[k][s]-1. for s in _H(3))for k in _H(6));return a,_C(_F(m)for m in a)
_LP_K=_LP_V=_Z1
def _eU(r):
	global _LP_K,_LP_V
	if r is _LP_K:return _LP_V
	o=((1.,0.,0.),(0.,1.,0.),(0.,0.,1.),(-1.,-1.,-1.))+r;q=[]
	for i in _R(10):
		k,n,h=o[i]
		for j in _R(i+1,10):
			c,g,f=o[j]
			for l in _R(j+1,10):
				if l<=3:continue
				e,b,d=o[l];p=k*(g*d-b*f)-n*(c*d-e*f)+h*(c*b-e*g)
				if abs(p)<1e-12:continue
				a=1./p;q.append((i,j,l,-(g*d-b*f)*a,(n*d-b*h)*a,-(n*f-g*h)*a,(c*d-e*f)*a,(-k*d+h*e)*a,(k*f-h*c)*a,-(c*b-e*g)*a,(k*b-e*n)*a,-(k*g-c*n)*a))
	W=_T(_T(m[0]*w[0]+m[1]*w[1]+m[2]*w[2]for m in r)for w in((1.,0.,0.),(0.,1.,0.),(0.,0.,1.),(1./3.,1./3.,1./3.),(.5,.5,0.),(.5,0.,.5),(0.,.5,.5)));_LP_K=r;_LP_V=(_T(q),W)+r;return _LP_V
def _bi(P,O,Q,N,eps=_XX):
	b=O+eps;k,n,m,o,g,h=P;a=-eps
	if k+N[0]*b<a or n+N[1]*b<a or m+N[2]*b<a or o+N[3]*b<a or g+N[4]*b<a or h+N[5]*b<a:return _Z2
	if k>=a and n>=a and m>=a and o>=a and g>=a and h>=a:return _Z0
	K,W,s,v,p,q,t,A=_eU(Q)
	for w in W:
		if k+w[0]*b>=a and n+w[1]*b>=a and m+w[2]*b>=a and o+w[3]*b>=a and g+w[4]*b>=a and h+w[5]*b>=a:return _Z0
	u=(0.,0.,0.,b,k+eps,n+eps,m+eps,o+eps,g+eps,h+eps);f=a-1e-11;J=b+1e-11
	for i,j,l,F,B,H,x,G,I,r,C,E in K:
		z,y,D=u[i],u[j],u[l];e=F*z+B*y+H*D
		if e<-1e-11:continue
		d=x*z+G*y+I*D
		if d<-1e-11:continue
		c=r*z+C*y+E*D
		if c<-1e-11 or e+d+c>J:continue
		if s[0]*e+s[1]*d+s[2]*c+k>=f and v[0]*e+v[1]*d+v[2]*c+n>=f and p[0]*e+p[1]*d+p[2]*c+m>=f and q[0]*e+q[1]*d+q[2]*c+o>=f and t[0]*e+t[1]*d+t[2]*c+g>=f and A[0]*e+A[1]*d+A[2]*c+h>=f:return _Z0
	return _Z2
_b9={}
def _Ze(a2,a3=64000,a4=128000,a1=10000,seed=20261224):
	ck=(a3,a4,a1,seed)
	if ck in _b9:r=_D(_b9[ck]);r['bounds_ok']=_A(_XV<=r['f_dead_a_lo']and _XW<=r['f_dead_vol_lo']);r['ok']=_A(r['bounds_ok']and r['live_fn']==0 and r['primal_mc_fail']==0 and r['eig_err']<1e-6);return r
	import random;D=a2.load_data();Q=D['t4_geom'];J=D['pool_quad'];Gs,Dm,_,_,_,Gd=a2._a(Q);l,B=_bI(Q);rg=random.Random(seed);g=_R(6);n=math.sumprod;d=rg.random;c=rg.gauss;f=math.log;F=_sq;K=_bi;m0,m1,Y,O,m4,R=l;w=_sy(Gs);v=_T(_sy(m)for m in Dm);pq=_pq;mv=lambda x,y,z:(m0[0]*x+m0[1]*y+m0[2]*z,m1[0]*x+m1[1]*y+m1[2]*z,Y[0]*x+Y[1]*y+Y[2]*z,O[0]*x+O[1]*y+O[2]*z,m4[0]*x+m4[1]*y+m4[2]*z,R[0]*x+R[1]*y+R[2]*z);H=0.
	for _ in _R(300):
		pv=pq((c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1)));gv=n(pv,w)
		for k in g:
			r_=n(pv,v[k])/gv
			if r_>B[k]+1e-6:H=_F(H,r_-B[k])
	na=fc=ff=0;assert _L(K(_T(l[k][s]*.69 for k in g),.31,l,B,0.)for s in(0,1,2))
	for _ in _R(a3):
		p=-f(1.-d());A=-f(1.-d());t=-f(1.-d());M=-f(1.-d());h=.85/(p+A+t+M);X=(p+A+t)*h
		if X>.69:
			av=mv(p*h,A*h,t*h);Bm=1.-X
			if not K(av,Bm,l,B):
				na+=1
				if fc<200:
					fc+=1;B2=Bm+_XX
					for _ in _R(25):
						y0=-f(1.-d());y1=-f(1.-d());Z=-f(1.-d());y3=-f(1.-d());W=B2/(y0+y1+Z+y3);y0*=W;y1*=W;Z*=W
						if _L(av[k]+l[k][0]*y0+l[k][1]*y1+l[k][2]*Z>=-_XX for k in g):ff+=1
	nt=nd=0
	for _ in _R(a4):
		p=-f(1.-d());A=-f(1.-d());t=-f(1.-d());M=-f(1.-d());e4=-f(1.-d());e5=-f(1.-d());e6=-f(1.-d());h=1./(p+A+t+M+e4+e5+e6);X=(p+A+t)*h
		if X<=.85 and(M+e4+e5)*h<=.85:
			nt+=1
			if X>.69 and not K(mv(p*h,A*h,t*h),1.-X,l,B):nd+=1
	AO=Q['GA'];s=[[0.]*6 for _ in g]
	for i in g:
		for j in _R(i+1):c_=AO[i][j]-_G(s[i][u]*s[j][u]for u in _R(j));s[i][j]=F(c_)if i==j else c_/s[j][j]
	N=[[0.]*6 for _ in g]
	for i in g:
		N[i][i]=1./s[i][i]
		for j in _R(i):N[i][j]=-_G(s[i][u]*N[u][j]for u in _R(j,i))/s[i][i]
	AT=_T(_T(N[j][i]for j in _R(i,6))for i in g);P,wb,q,T=J['wa'],J['wb'],J['ra0'],J['rb0_ga'];R2=P*_z(q*q)*Gd;gl=S=0;e=1./R2;E=17*R2
	while gl<a1:
		I=(c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1),c(0,1));rd=(d()**(1./12.))/F(n(I,I));V=rd*q;a0=rd*T;a=_T(_z(n(AT[i],I[i:6])*V)for i in g);b=_T(_z(n(AT[i],I[6+i:12])*a0)for i in g)
		if not any(a)or not any(b):continue
		pa=pq(a);U=P*n(pa,w)
		if 20*U>E:continue
		pb=pq(b);qb=wb*n(pb,w)
		if U+qb>R2 or 20*qb>E:continue
		o=[]
		for k in g:
			dk=P*n(pa,v[k])
			if dk+wb*n(pb,v[k])<0:break
			o.append(dk)
		else:
			gl+=1;X=U*e
			if X>.69 and not K((o[0]*e,o[1]*e,o[2]*e,o[3]*e,o[4]*e,o[5]*e),1.-X,l,B):S+=1
	L=na/a3;sa=F(L*(1.-L)/a3);fl=_z(L-4.*sa,5);G=nd/nt;sv=F(G*(1.-G)/nt);vl=_z(G-4.*sv,5);C=_A(_XV<=fl and _XW<=vl);r=_D(ok=_A(C and S==0 and ff==0 and H<1e-6),bounds_ok=C,f_dead_a=_z(L,5),f_dead_a_se=_z(sa,5),f_dead_a_lo=fl,f_dead_a_cap=_XV,f_dead_vol=_z(G,5),f_dead_vol_se=_z(sv,5),f_dead_vol_lo=vl,f_dead_vol_cap=_XW,live_pairs_checked=gl,live_fn=S,primal_mc_checked=fc,primal_mc_fail=ff,eig_err=_z(H,9));_b9[ck]=_D(r);return r
def _Zf(N):
	import random,stor_bound as SB;g=SB._e(open(N,encoding=_d).read());t=_P(i for i,l in _E(g)if l=='_w22_crt14_priv2x30_u384_ls64_asm:');J=_P(i for i in _R(t+1,_N(g))if g[i]=='ret')+1;K,D=SB._c([l for l in g[t:J]if l.endswith(':')or not l.startswith('.')]);H=(1<<64)-1;Q=_bA;P=_cJ;o=[P//q for q in Q];I=[_M(o[i],-1,Q[i])for i in _R(14)];G=[((1<<120)+q-1)//q for q in Q];h=P-(P>>50)-1;F=random.Random(20261224);e=[0,1,2,(1<<384)-1,1<<384,h,h-1,0,h,P//2,P//3]+[F.randrange(h+1)for _ in _R(21)];a={};A,C,r,n,E=0x10000,0x20000,0x30000,0x40000,0x50000
	def w14(ad,v):
		for l in _R(14):a[ad+8*l]=(v>>(64*l))&H
		a[ad+112]=a[ad+120]=0
	for i in _R(14):a[r+8*i]=G[i]
	for k in _R(14):w14(r+128+128*k,k*P)
	z=[0x10000000000+(2*i)*(1<<38)for i in _R(14)];x=[0x10000000000+(2*i+1)*(1<<38)for i in _R(14)]
	for i in _R(14):a[n+16*i]=z[i];a[n+16*i+8]=x[i]
	for j,L in _E(e):
		for i in _R(14):p=((L%Q[i])*I[i])%Q[i];a[C+(14*j+i)*8]=p;w=p&((1<<30)-1);s=p>>30;w14(z[i]+(w<<7),w*o[i]);w14(x[i]+(s<<7),(s<<30)*o[i])
	d=SB.Em(K,a,ps=4,r0=0xdead0000);d.x[0],d.x[1],d.x[2],d.x[3],d.x[4],d.x[30],d.x[31]=A,_N(e),C,r,n,0xdead0000,E;u={};d.run(pc=0,tally=u);f=_G(a.get(A+8*l,0)<<(64*l)for l in _R(6*_N(e)+8));b=_G(L<<(384*j)for j,L in _E(e));m=_G(c for pc,c in u.items()if D['.Lw22c_w']<=pc<D['.Lw22c_ret']-12)/_N(e);y=_z(m*1.05,2);B=_z((m+174.)*1.05,2);return _D(ok=_A(f==b and y<=_YD and B<=_Xs),words=_N(e),exact_eq=(f==b),ir_per_word=_z(m,2),billed_ls64=y,cap_ls64=_YD,billed_nols64=B,cap_nols64=_Xs,tbl_gib=_z(_XU/(1<<30),2))
def _ie(s):
	r=0
	for t in s.replace(' ','').replace('-','+-').split('+'):
		if not t:continue
		p=1
		for f in t.split('*'):
			q=f.split('<<');v=_I(q[0])
			for a in q[1:]:v<<=_I(a)
			p*=v
		r+=p
	return r
def _di(P,L,a1,st,a0=_Z1):
	import random,stor_bound as SB;d=(1<<32)-1;j=(1<<64)-1;T=lambda v:(v&j)-((1<<64)if(v&j)>=(1<<63)else 0);m=_B(2<<20);f=random.Random(20261224);w,OB,J,ST,PT,PK=0x1000,0x2000,0x4000,0x5000,0x10000,0x40000;c=lambda a,v:m.__setitem__(slice(a,a+8),(v&j).to_bytes(8,_b));w3=lambda a,v:m.__setitem__(slice(a,a+4),(v&d).to_bytes(4,_b));w0,Y,E,p,h,g=[f.randrange(1<<32)for _ in _R(6)];w4,w5,s,x=(Y-p)&d,(E-h)&d,(E-g)&d,(E-h-g)&d
	for o,v in((0,w0),(8,Y),(12,E),(16,w4),(20,w5),(24,s),(28,x)):w3(w+o,v)
	dd=[(f.randrange(1<<40),f.randrange(1<<40))for _ in _R(8)]
	for r,(da,db)in _E(dd):c(w+64+16*r,da);c(w+72+16*r,db)
	sa,sb,u,y,B,t=0x123456,0x789abc,0x1111,0x2222,0x3333,0x4444
	for o,v in((192,PT),(200,sa),(208,sb),(216,p),(224,h),(232,g),(240,u),(248,y),(256,B),(264,t)):c(w+o,v)
	for X in _R(8):c(J+16*X,ST);c(J+16*X+8,J);c(ST+8*X,st*4)
	for S in _R(16384):Z=PK+64*S;c(Z,3);c(Z+8,S);c(PT+8*S,Z)
	o3=[];Q=[];h8=[0]*8
	for oi in _R(4):
		bo=OB+oi*88;H=(1<<37)+f.randrange(1<<36);G=f.randrange(1<<35);C=f.randrange(1<<29,1<<30);k=f.randrange(1<<28,1<<29);A,O,R=[f.randrange(1<<35)for _ in _R(3)];M,N=f.randrange(1<<40),f.randrange(1<<40)
		for o,v in((8,H),(16,G),(24,C),(32,k),(40,A),(48,O),(56,R),(64,M),(72,N),(80,J)):c(bo+o,v)
		o3.append((H,G,C,k,A,O,R,M,N))
	for H,G,C,k,A,O,R,M,N in o3:
		z=H-G
		if z<0:continue
		K=T(A)>>32;q1=(O-p*K)&j;W=T(q1)>>32;q0=(R-h*K-g*W)&j;s0=T(q0)>>32;a=(M+K*B+W*u+s0*sa)&j;b=(N+K*t+W*y+s0*sb)&j;F,l,I=A&d,q1&d,q0&d;pk=lambda rv,v2,v1,v0:((rv>>32)<<8)|((v0>>30)<<6)|((v1>>29)<<3)|(v2>>29);Q.append((pk(z,F,l,I),a,b))
		while _Z0:
			z-=C
			if z<0:break
			C+=k;n=F+w0;V=n>>32;F=n&d;n=l+(w4 if V else Y);U=n>>32;l=n&d;n=I+((x if U else w5)if V else(s if U else E));u0=n>>32;I=n&d;r=(V<<2)|(U<<1)|u0;h8[r]+=1;a=(a+dd[r][0])&j;b=(b+dd[r][1])&j;Q.append((pk(z,F,l,I),a,b))
	ok=_L(h8);t3={};nD=0
	for i in a1:D=[];q=SB.Em(P,m,ps=4,r0=0xdead0000);q.x[0],q.x[1],q.x[2],q.x[30],q.x[31]=w,OB,4,0xdead0000,0x1fff00;tc=t3 if i==a0 else _Z1;q.run(pc=0 if i is _Z1 else L[i],hook={st:lambda e:(D.append(((e.x[9]-PK)//64,e.x[24],e.x[25])),_Z1)[1]},tally=tc);ok&=(D==Q);nD=_N(D)
	return ok,nD,h8,t3
def _Zg(o):import re,stor_bound as SB;N=SB._e(open(o,encoding=_d).read());b=_P(i for i,l in _E(N)if l=='w22_dl3_fast_8k:');h=_P(i for i in _R(b+1,_N(N))if N[i]=='ret')+1;g=lambda l:re.sub(r'#\(([^)]+)\)',lambda m:'#'+str(_ie(m.group(1))),l.replace(r'\()',''));n,a=SB._c([g(l)for l in N[b:h]if l.endswith(':')or not l.startswith('.')]+['dummy_stub:','br x29']);d,e,f,k=_di(n,a,(_Z1,),a['dummy_stub'],_Z1);j=_G(c for pc,c in k.items()if a['.L_w22_dl3_fast_8k_mp']<=pc<a['.L_w22_dl3_fast_8k_t'])/_F(1,e-4);return _D(ok=d,dl3_nodes=e,dl3_eq=d,dl3_dyn_raw=_z(j,3),dl3_h8=f)
_X6=_Z0;_X7=_Z0;_X8=_Z0;_X5=_Z0;_X9=_Z0;_YE=476.70;_Xt=590.10;_YF=16.95;_Xu=20.10;_Y1=16362932044562432;_bu=144.*_Y1;_bt=24.*14.*(1<<47);_XZ=5.06e18;_YN=23.4819;_Y2=26.6319;_cR=27.3000;_bd=30.4500;_dk=18.9945;_bj=22.1445;_cQ=17.3250;_Yr=4.3395;_Ys=4.3240;_Yt=4.2780
_bT={f'w5_polx_{s}_{n}_{m}':v for m,vs in(('ls64',(2,3,4,5,6,6,6,8,10)),(_s,(5,9,13,17,21,15,18,26,34)))for s in('p','n')for n,v in zip(('t7e','t10e','t14e','t17e','t21e','t10d','t13d','t20d','t27d'),vs)}
_Xx=_Xy=_Xz=_XA=_XB=_XC=_Z0
_YG=457.0;_Xv=570.2;_YH=15.25;_Xw=18.40;_YI=274.0;_YJ=159.0
_Yu=4.3293;_Yv=4.3156;_Yw=4.2647;_XN=4.4320;_XL=4.9800;_XM=7.3950
def _cF():return(_YD,_X6,_X7,_X8,_Xd,_Xx,_Xy)
def _e6(on):return(((_Xv if _Xd else _YG)if _Xx else(_Xt if _Xd else _YE))if _X6 else _YD)if on else _Z1
def _dP(a):return((_bu if _X6 else _XT)+(_bt if _X7 else 0.)+(_XZ if _X8 else 0.))if a else 0.
_Xa=_Z0;_Xb=_Z0;_Xc=_Z0;_Xd=_Z2;_X2=_Z0;_X3=_Z0;_X4=_Z0;_X1=_Z0;_X0=_Z0;_bk=1674.60;_aE=1526.55;_YU=0.1849;_XQ=0.2675;_YV=0.6865;_YR=2.1329;_XP=3.7079;_YS=2.4450;_YT=2.2630;_aV=_D(cof_d4_scale=1.,cof_d5_scale=1.,sz_lt=_Z1,b15_a3=_Z1);_cX=_D(clat_delta=0.,clat_nols64_delta=0.,clat_nolse_delta=0.);_YO=0.0014;_YP=27000.;_YQ=60000.;_cS=16.;_Yo=4.3675;_Yp=4.3530;_Yq=4.2990
def _do(a):return _YO if _Xc else a
def _dQ(a,d,e):return((_XP if _Xd else _YR)if(_X1 and a)else _Yj if a else e)
def _eg(v):return _YV if _X4 else v
def _ed(a,fb):return(_aV['sz_lt']if _aV['sz_lt']is not _Z1 else((_XQ if _Xd else _YU)if _X3 else _Yk))if a else fb
def _e7(a,fb):return(_YS if _X0 else _Yh)if a else fb
def _ee(a,fb):return(_YT if _X0 else _Yi)if a else fb
def w24_d5(v,lf,L,bl):return(v-(_aE if _Xd else _bk))*_aV['cof_d5_scale']if(_X2 and lf==8 and L==8 and bl==472)else v*_aV['cof_d4_scale']if(lf==7 and L==7)else v
_ci={}
def _dp(t,v,z,y,w,B):
	if w<=0.:return 0.
	if not _Xa:return _O(1.,2.*B.Oh(t,v,y,512))*w
	i=(t,v,z,y)
	if i not in _ci:
		A,a,_,b,_,d,_,f,_=B.LR(45.,512);V=t/v;I=_fl(V*A);J=_N(b)
		def tm(k):return a*f[J-I+k]*d[k]if k<I else 0.
		e,g=_fl(2.*A),_cl((2.*z/v)*A);h,c=_fl(3.*A),_cl((y/v)*A);o=b[I]+_G(tm(k)for k in _R(A,c));j=_G(tm(k)for k in _R(e,g));l=_G(tm(k)for k in _R(h,c))
		def cfu(u):
			if u<=2.:return 0.
			if u<=3.:x=math.log(u-1.);return x/(1.+x)
			x=math.log(u-1.)+_F(0.,(u-3.)*math.log(_F(1.,u-2.))*.5);return x/(1.+x)
		s=_G(tm(k)*cfu((k+1)/A)for k in _R(e,g));r=_G(tm(k)*cfu((k+1)/A)for k in _R(h,c));_ci[i]=(_O(1.,2.*o),_O(1.,2.*j),_O(1.,2.*l),_O(1.,2.*(s+r)))
	q,p,m,n=_ci[i];return q*_cS+p*_YP+m*_YQ+n*w
def _eO(v):global _X2;_X2=v
_bg={}
def w23_verify_all_kernels(ab,aa):
	import hashlib,random,re,stor_bound as SB;from pathlib import Path;am=(Path(ab)/'kernels_w23.s').read_text(encoding=_d);ap=(Path(ab)/'kernels_w27.s').read_text(encoding=_d);sh=hashlib.sha256((am+ap).encode(_d)).hexdigest()[:16]
	if sh in _bg:return _D(_bg[sh])
	c0=0xdead0000;f=(1<<64)-1;M3=(1<<32)-1;F=random.Random(20261225);C=lambda v:v.to_bytes(8,_b);G8=lambda m,o:_I.from_bytes(m[o:o+8],_b)
	def _st(s):
		cl='\n'.join(l.split('//',1)[0]for l in s.splitlines());lp=re.findall(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',cl);return(not re.search(r'\b[xw]18\b',cl),not re.search(r'\badrp\b|\bgot\b',cl,re.I),not re.search(r'\b[vqdszh]\d+\b',cl),_A(not lp or _L(not(_I(d)<=_I(b)<=_I(d)+7)and _I(d)%2==0 and _I(d)<=22 for d,b in lp)))
	s1,s2=_st(am),_st(ap);nx,na,ns,k0=_L(x for x in(s1[0],s2[0])),_L(x for x in(s1[1],s2[1])),_L(x for x in(s1[2],s2[2])),_L(x for x in(s1[3],s2[3]))
	def _cmp(s):
		ex=SB._e(s);return ex,*SB._c([l.replace(r'\()','')for l in ex if l.endswith(':')or not l.startswith('.')]+['w5_dummy_stub:','br x29','w5_ret_end:','ret','w5_dag_next:','ret'])
	ex,P,L=_cmp(am);e7,P7,L7=_cmp(ap)
	def _rn(Pp,m,pc,xs,sp=0x80000,tl=_Z1):
		e=SB.Em(Pp,m,ps=4,r0=c0)
		for i,v in _E(xs):e.x[i]=v
		e.x[30],e.x[31]=c0,sp;return e.run(pc=pc,tally=tl),e
	l0=[(1,0),((1<<64)-1,0),(1<<66,0),((1<<66)+1,1),(1<<123,1),((1<<123)+1,2),(1<<132,2),((1<<132)+1,1),((1<<184)-1,1),(1<<184,3),(1<<198,3),((1<<198)+1,1)];T=_Z0;G=0
	for v,e in l0:a8,em=_rn(P,{},L['_w23_cof_gap_filter_asm'],[(v>>(64*k))&f for k in _R(4)]);T&=(em.x[0]==e);G=_F(G,a8)
	def np_(x):
		x|=1
		while not aa.LE(x):x+=2
		return x
	d9=[np_((1<<62)+F.randrange(1<<61))for _ in _R(4)];a4=[np_((1<<63)+F.randrange(1<<62))for _ in _R(6)]
	def _mr(cs,nw,sym):
		ac=_Z0;mx=0
		for nv,e in cs:mm={0x1000+8*k:(nv>>(64*k))&f for k in _R(nw)};a8,em=_rn(P,mm,L[sym],(0x1000,0x1080));ac&=(em.x[0]==e and _G(mm.get(0x10c0+8*k,0)<<(64*k)for k in _R(nw))==((1<<(64*nw))%nv));mx=_F(mx,a8)
		return ac,mx
	b7,Z=_mr([((1<<132)-1,0),(np_((1<<132)-1000),1),(np_((1<<125)+F.randrange(1<<124)),1),(d9[0]*d9[1],0),(d9[2]*d9[3],0)],3,'_w23_mr3_base2_asm');c4,X=_mr([((1<<198)-1,0),(np_((1<<198)-1000),1),(np_((1<<188)+F.randrange(1<<187)),1),(a4[0]*a4[1]*a4[2],0),(a4[3]*a4[4]*a4[5],0)],4,'_w23_mr4_base2_asm')
	def _gs(p):
		if p<5 or(p&7)not in(1,3):return _Z2
		g=aa._Q([0,1,0,0,0,0],p,p);g[1]=(g[1]-1)%p;pl=aa._f if not any(g)else aa.K6(g,aa._f,p)
		if _N(pl)<=1:return _Z2
		for rv in aa._0(pl,p):
			lv=0
			for cv in reversed(aa._l):lv=(lv*rv+cv)%p
			sv=-(((aa._g+1)%p)*lv+2)%p
			if sv and _M(sv,(p-1)>>1,p)==1:return _Z0
		return _Z2
	u=[]
	for pv in reversed(aa._j(1<<19)):
		if _gs(pv):
			u.append(pv)
			if _N(u)==69:break
	u.reverse();j1=_G(_dU(pv)for pv in u);h3=aa.K4(0,19,aa.JV);k8=_cl((h3-j1)/64.);mm=_B(0x20000);NP,b6,g4,HP=0x1000,0x2000,0x4000,0x6000
	for ix in _R(23):
		p0,p1,p2=u[3*ix:3*ix+3];mv=p0*p1*p2;mm[b6+64*ix:b6+64*ix+8]=C(mv)
		for k in _R(1,8):mm[b6+64*ix+8*k:b6+64*ix+8*k+8]=C(_M(2,64*k,mv))
		for k,vv in _E(((1<<120)//mv,p0,0,p1,0,p2,0,0)):mm[g4+64*ix+8*k:g4+64*ix+8*k+8]=C(vv)
	n6=[0,1,(1<<472)-1,u[0],u[-1],u[0]*u[33]*u[-1]]+[F.randrange(1<<472)for _ in _R(4)]+[(F.randrange(1<<430)|1)*u[5]*u[41]];U=_Z0;h6=[]
	for xv in n6:
		xv&=(1<<472)-1
		for k in _R(8):mm[NP+8*k:NP+8*k+8]=C((xv>>(64*k))&f)
		st,em=_rn(P,mm,L['w23_d5_strip68_u472_asm'],(NP,b6,g4,23,HP),0x1fff0);gt=_J(G8(mm,HP+8*i)for i in _R(em.x[0]));b8=_J(pv for pv in u if xv%pv==0);U&=(gt==b8)
		if not b8:h6.append(st)
	R=_G(h6)/_N(h6);f7=_X2;_eO(_Z2);j2=aa.CY(h3,leaf=8,L=8,c_leaf=22e3,b_leaf=472);j9=aa.CY(h3-j1,leaf=8,L=8,c_leaf=22e3,b_leaf=472);_eO(f7);U&=_A(k8<=1888 and _bk<=j2-j9-R*1.05-2. and _aE<=j2-j9-(R+141.)*1.05-2.)
	W=_Z0;e2=0.;aO=0.
	for sym,nl in(('w26_scanzero_12x_ls64_asm',0),('w26_scanzero_postidx_nols64_asm',1)):
		for nc,hm in((0,0),(1,1),(7,2),(8,1),(8,3),(9,1),(17,2),(512,0)):
			mm=_B(0x20000);nb=nc*64;b8=[]
			for i in _R(nb):mm[0x1000+i]=F.randrange(0x80)
			m8=(7,)if hm==3 else _J({0,7,63,nb-64,nb-8,nb-1})if hm==1 else _J(F.sample(_R(nb),_O(8,nb)))if hm==2 else()
			for ps in m8:
				if 0<=ps<nb:mm[0x1000+ps]=0x80|F.randrange(0x80);b8.append(12345+ps)
			st,em=_rn(P7,mm,L7[sym],(0x1000,nc,0x18000,12345),0x1fff0);gt=[_I.from_bytes(mm[0x18000+4*i:0x18000+4*i+4],_b)for i in _R(em.x[0])];W&=(gt==b8 and not any(mm[0x1000:0x1000+nb]))
			if nc==512:
				if nl:aO=st/nb
				else:e2=st/nb
	W&=_A(_YU>=e2*1.05 and _XQ>=aO*1.05)
	a3=_Z0;d4=0.;aq={}
	for nw in(0,1,7,8,13,64,73,192):
		mm=_B(0x20000);S0,S1,D0,D1=0x1000,0x3000,0x6000,0xA000;az=[F.randrange(1<<64)for _ in _R(nw)];aB=[F.randrange(1<<64)for _ in _R(nw)]
		for i in _R(nw):mm[S0+8*i:S0+8*i+8]=C(az[i]);mm[S1+8*i:S1+8*i+8]=C(aB[i])
		st,em=_rn(P7,mm,L7['w25_b15_snap_2par_ls64_asm'],(D0,S0,D1,S1,nw),0x1fff0);aq[nw]=st;a3&=_L(G8(mm,D0+8*i)==az[i]and G8(mm,D0+8*(2*nw-1-i))==az[i]and G8(mm,D1+8*i)==aB[i]and G8(mm,D1+8*(2*nw-1-i))==aB[i]for i in _R(nw))
	d4=(aq[192]-aq[64])/128.;a3&=_A(_YR>=d4*1.05 and _XP>=(d4+1.5)*1.05)
	def _uz(sym,nt,z3,md=0):
		ac=_Z0;er=0.;aT=((0,0),(0,4096),(0,8192))if md==0 else((0,0),(1,0),(2,4096),(3,8192))if md==1 else((0,0),(1,4096),(2,8192),(3,8192))
		for pv,ns,dn in((1009,512,0.),(101,73,.2),(257,131,.1)):
			mm=_B(0x60000);RP,aj,TP,T0,PL,SC=0x600,0x700,0x800,0x1000,0x28000,0x40000;SL=12288 if z3 else 4096;al=251 if dn==0. else F.randrange(1,pv//2+1);lv=F.randrange(1,25);px=0;ta=[T0+k*0x4000 for k in _R(nt)];tm=[[[]for _ in _R(pv)]for _ in _R(nt)]
			for ti in _R(nt):
				for rv in _R(pv):
					if dn>0 and F.random()<dn:
						cn=F.choice((1,2,8,11));ad=[SC+F.randrange(4096)for _ in _R(cn)];si=px
						for a_ in ad:mm[PL+8*px:PL+8*px+8]=C(a_);px+=1
						mm[ta[ti]+8*rv:ta[ti]+8*rv+8]=C((si<<16)|cn);tm[ti][rv]=ad
			rf=_B(SL);em=SB.Em(P7,mm,ps=4,r0=0xdead0000)
			if nt==1:em.x[4]=ta[0]
			else:
				for ti,a_ in _E(ta):mm[TP+8*ti:TP+8*ti+8]=C(a_)
				em.x[4]=TP
			if not z3:
				r0=F.randrange(pv);rc=r0
				for _ in _R(ns):
					for ti in _R(nt):
						for a_ in tm[ti][rc]:rf[a_-SC]=(rf[a_-SC]+lv)&255
					rc=(rc+al)%pv
				em.x[0],em.x[1],em.x[2],em.x[3],em.x[5],em.x[6],em.x[30],em.x[31]=r0,al,pv,ns,PL,lv,0xdead0000,0x5fff0;st=em.run(pc=L7[sym]);ac&=(em.x[0]==rc and mm[SC:SC+SL]==rf)
			else:
				mm[aj:aj+8]=C(4096);mm[aj+8:aj+16]=C(8192);rs=[F.randrange(pv)for _ in _R(3)];rc=list(rs)
				for k,rv in _E(rs):mm[RP+8*k:RP+8*k+8]=C(rv)
				ri=(0,1,2)if md==0 else(0,0,1,2)if md==1 else(0,1,2,2)
				for _ in _R(ns):
					for(ti,ah),rk in zip(aT,ri):
						for a_ in tm[ti][rc[rk]]:rf[a_-SC+ah]=(rf[a_-SC+ah]+lv)&255
					rc=[(v+al)%pv for v in rc]
				em.x[0],em.x[1],em.x[2],em.x[3],em.x[5],em.x[6],em.x[7],em.x[30],em.x[31]=RP,al,pv,ns,PL,aj,lv,0xdead0000,0x5fff0;st=em.run(pc=L7[sym]);ac&=(list(G8(mm,RP+8*k)for k in _R(3))==rc and mm[SC:SC+SL]==rf)
			if dn==0.:er=st/((6. if z3 else 2.)*ns)*1.05
		return ac,er
	_u='w26_b15_unfold_';m1,n7=_uz(_u+'z12_1span_dir_asm',1,0);n5,n8=_uz(_u+'z12_2span_dir_asm',2,0);n9,o0=_uz(_u+'z3_all1_dir_asm',1,1,0);o4,n4=_uz(_u+'z3_r0_2s_dir_asm',4,1,1);l9,m2=_uz(_u+'z3_r2_2s_dir_asm',4,1,2);k3=.8*n7+.2*n8;w3=.4*o0+.3*n4+.3*m2;f4=_A(m1 and n5 and n9 and o4 and l9 and _YS>=k3 and _YT>=w3)
	ak=_Z0;ax=0
	for aG,s1,s2 in((0,4096,4096),(1,4096,4096),(9,4096,4096),(128,4096,4096),(135,-4096,8192)):
		mm=_B(0x40000);PB,aV=0x1000,0x18000
		for aU in _R(0x10000,0x30000,53):mm[aU]=F.randrange(256)
		rf=_B(mm);aP=0x23
		for i_ in _R(aG):
			pp=aV+F.randrange(4096);mm[PB+8*i_:PB+8*i_+8]=C(pp)
			for dl in(0,s1,s1+s2):rf[pp+dl]=(rf[pp+dl]+aP)&255
		op,em=_rn(P7,mm,L7['_w26_b15_apply_c3_fused_ls64_asm'],(PB,PB+8*aG,aP,s1&f,s2&f),0x3fff0);ak&=(em.x[31]==0x3fff0 and mm[0x10000:0x30000]==rf[0x10000:0x30000])
		if aG==128:ax=op
	ak&=_A(aa._Yx>=(ax/384.)*1.05)
	N=SB.main();b9=_A(_YV>=0.6696 and N['ok']and N[_r]<64. and N['emitter_log2']<64. and N[_v]<64. and N[_i]<100.)
	Q=_C(a_*3*(1<<51)+1 for a_ in(25,45,55,62,68,73,103,127,132,139,145,153,158,168));c3=1
	for q_ in Q:c3*=q_
	Ms=[c3//q for q in Q];iv=[_M(Ms[i],-1,Q[i])for i in _R(14)];iq=[((1<<120)+q-1)//q for q in Q];LM=c3-(c3>>50)-1;tX=[0,1,(1<<384)-1,LM,LM-1,c3//2]+[F.randrange(LM+1)for _ in _R(2)];mc={};OA,RA,CA,TA,SA=0x10000,0x20000,0x30000,0x40000,0x50000
	def _w14(ad,v):
		for l_ in _R(14):mc[ad+8*l_]=(v>>(64*l_))&f
		mc[ad+112]=mc[ad+120]=0
	for i in _R(14):mc[CA+8*i]=iq[i];_w14(CA+128+128*i,i*c3)
	LB=[0x100000000000000+i*(1<<58)for i in _R(17)]
	for i in _R(17):mc[TA+8*i]=LB[i]
	for j,Xv in _E(tX):
		hs=[]
		for i in _R(14):ui=((Xv%Q[i])*iv[i])%Q[i];mc[RA+(14*j+i)*8]=ui;lo=ui&((1<<50)-1);hi=ui>>50;hs.append(hi);_w14(LB[i]+(lo<<7),lo*Ms[i])
		for g,(a_,aR)in _E(((0,(9,9,9,9,9)),(5,(9,10,10,10,10)),(10,(10,10,10,11)))):
			ah=0;aQ=0
			for kk,aW in _E(aR):aQ|=(hs[a_+kk]<<ah);ah+=aW
			_w14(LB[14+g]+(aQ<<7),_G((hs[a_+kk]<<50)*Ms[a_+kk]for kk in _R(_N(aR))))
	tc={};_rn(P7,mc,L7['w25_crt14_p51_priv50_u384_ls64_asm'],(OA,_N(tX),RA,CA,TA),SA,tc);h1=_P(pc for pc in _R(L7[_m],_N(P7))if P7[pc]==('b.ne',L7[_m]));y=_G(c for pc,c in tc.items()if L7[_m]<=pc<=h1)/_N(tX);b1=_z(y*1.05,2);e6=_A(_G(mc.get(OA+8*l_,0)<<(64*l_)for l_ in _R(6*_N(tX)+8))==_G(Xv<<(384*j)for j,Xv in _E(tX))and y<=436. and b1<=_YG and _z((y+108.)*1.05,2)<=_Xv and SB._YX==128*_Y1 and _bu>=144.*_Y1);tP=[0,1,(1<<384)-1,(1<<55)-1,1<<55]+[F.randrange(1<<384)for _ in _R(3)];E={};TB=[0x100000000000000+k*(1<<54)for k in _R(14)]
	for i in _R(14):E[TA+16*i]=Q[i];E[TA+16*i+8]=(1<<64)//Q[i];E[CA+8*i]=TB[i]
	for j,Xv in _E(tP):
		for l_ in _R(6):E[RA+(6*j+l_)*8]=(Xv>>(64*l_))&f
		for k in _R(7):
			ch=(Xv>>(55+47*k))&((1<<47)-1);a1,a2=TB[k]+(ch<<6),TB[7+k]+(ch<<6)
			for i in _R(7):E[a1+8*i]=(ch*_M(2,55+47*k,Q[i]))%Q[i];E[a2+8*i]=(ch*_M(2,55+47*k,Q[7+i]))%Q[7+i]
			E[a1+56]=E[a2+56]=0
	tp={};_rn(P7,E,L7['w25_pack14_p51_priv47_u384_ls64_asm'],(OA,RA,_N(tP),CA,TA),0x80000,tp);f8=_P(pc for pc in _R(L7[_o],_N(P7))if P7[pc]==('b.ne',L7[_o]));A=_G(c for pc,c in tp.items()if L7[_o]<=pc<=f8)/_N(tP);b2=_z((A/14.)*1.05,4);f5=_A(_L(0<=E.get(OA+(14*j+i)*8,-1)<2*Q[i]and E.get(OA+(14*j+i)*8,-1)%Q[i]==Xv%Q[i]for j,Xv in _E(tP)for i in _R(14))and A==203. and b2<=_YH and _z((A/14.+3.)*1.05,4)<=_Xw and SB._dl==14*64*(1<<47)and _bt>=24.*14.*(1<<47));b5=(Path(ab)/'kernels_w11_cof_b15.s').read_text(encoding=_d);J=Q[0];I=2
	while _M(I,(J-1)//2,J)==1 or _M(I,(J-1)//3,J)==1:I+=1
	def _nt(a_,iv_=_Z2):
		n_=_N(a_);r_=list(a_);j_=0
		for i_ in _R(1,n_):
			b_=n_>>1
			while j_&b_:j_^=b_;b_>>=1
			j_^=b_
			if i_<j_:r_[i_],r_[j_]=r_[j_],r_[i_]
		ln=2
		while ln<=n_:
			wl=_M(I,(J-1)//ln,J);wl=_M(wl,J-2,J)if iv_ else wl
			for i_ in _R(0,n_,ln):
				w_=1;hf=ln>>1
				for k_ in _R(hf):u_,v_=r_[i_+k_],(r_[i_+k_+hf]*w_)%J;r_[i_+k_],r_[i_+k_+hf]=(u_+v_)%J,(u_-v_)%J;w_=(w_*wl)%J
			ln<<=1
		return[(x_*_M(n_,J-2,J))%J for x_ in r_]if iv_ else r_
	xl=[F.randrange(1<<24)for _ in _R(28)]+[0]*36;m5=_nt(xl);j5=_M(I,(J-1)//64,J);l4=_M(j5,J-2,J);i2=(J+1)//2;c5=_Z0
	for _ in _R(4):
		il=[F.randrange(1<<24)for _ in _R(32)];n2,m9=_nt(il),_nt([(il[k_]*_M(j5,k_,J))%J for k_ in _R(32)]);pw=[(m5[2*k_]*n2[k_])%J for k_ in _R(32)],[(m5[2*k_+1]*m9[k_])%J for k_ in _R(32)];ie,io=_nt(pw[0],_Z0),_nt(pw[1],_Z0);rf=[0]*64
		for i_ in _R(28):
			for j_ in _R(32):rf[i_+j_]+=xl[i_]*il[j_]
		c5&=([((ie[k_]-_M(l4,k_,J)*io[k_])*i2)%J for k_ in _R(32)]==rf[32:64])
	j6,i6=_cl(382*(1<<50)/64.),_cl(472*(1<<8)/64.);e5=_A(c5 and'_w10_4ary_zpad_dif2_ls64_asm'in b5 and'_w10_4ary_oprun_dit2_ls64_asm'in b5 and _cl(aa.K4(0,61.5,aa.Jd)/64.)<=j6 and _cl((aa.K4(0,19.,aa.JV)-1310.44)/64.)<=i6 and _XZ>=aa.Ab(2*j6+64,1.,0.,.5,0.,0.,1.,0.)+aa.Ab(2*i6+64,1.,0.,.5,0.,0.,1.,0.)and SB._YY==10*(3<<50)*8+10*2048*8);H=_A(aa.J1>=4.13 and _N(_bU)==7 and _N(_dm)==7);h7,w=aa.Jc,.455
	for gn,(_,e4,_,_,f6)in _a4.items():
		H&=(.75*f6<=_cj[gn]<f6)
		for M,O in((w,w),(.4549999,.4550001),(w,.4550001),(.1,.85),(w,.85),(0.,.85),(0.,w)):i0,d0,i1,d1=e4/w,w/e4,e4/(h7-w),(h7-w)/e4;H&=((0. if M<=0. else _fl(M*i0)*d0 if M<w else w+_fl((M-w)*i1)*d1)<=M+1e-12 and(w if O==w else _O(w,_cl(O*i0)*d0)if O<w else _O(h7,w+_cl((O-w)*i1)*d1))>=O-1e-12)
	_S=('ls64',_s);z=_L(f'w5_dl3_{t}_{s}'in L and f'.L_w5_dl3_{t}_{s}_p'in L and f'.L_w5_dl3_{t}_{s}_u'in L for t in'666_11 655_11 555_11 554_11 544_11 444_11 444_10 443_10 433_10 333_10 333_9 332_8 322_8 8k'.split()for s in _S)
	def _dc(s):p_=f'.L_w5_dl3_8k_{s}_';d_=L[p_+'01']-L[p_+'001'];return _F((18+2*(7+L[p_+'011']-L[p_+'01']-d_)+2*(5+L[p_+'101']-L[p_+'1']-d_)+2*(7+L[p_+'111']-L[p_+'11']-d_))/8.+d_,9.25+d_)
	f3,f9=_z((.955*_dc('ls64')+.045*46.)*1.05,4),_z((.955*_dc(_s)+.045*49.)*1.05,4);z&=_A(23.48<=f3<=_YN and 26.63<=f9<=_Y2 and _cR>=27.3 and _bd>=30.45 and _di(P,L,('w5_dl3_8k_ls64','w5_dl3_8k_nols64'),L['w5_dummy_stub'])[0]);s6=lambda v:(v&f)-((1<<64)if(v&f)>=(1<<63)else 0);ae='w5_upper_lut14_batch_';e9,i8=L[f'.L_{ae}ls64_s']-L[f'.L_{ae}ls64_m'],L[f'.L_{ae}nols64_s']-L[f'.L_{ae}nols64_m'];e7=_z((e9-.91)*1.05,4);S=_A(e7<=_dk and _z((e9-2.5)*1.05,4)<=_cQ and _z((i8-.91)*1.05,4)<=_bj);mu=_B(0x80000);TK,LT,OU=0x1000,0x20000,0x64000;j7=lambda a_,v_:mu.__setitem__(slice(a_,a_+8),C(v_&f))
	for b_ in _R(32768):j7(LT+8*b_,math.isqrt(((b_+1)<<7)<<52)+1)
	g3=1200000<<26;a7=((10,1<<36,1<<34,-(1<<33),1<<32,g3,(5<<32)+0x70000000,(5<<32)+0x70000800,1<<31,0x100,0x200,0x11,0x22),(20,1<<36,(1<<36)+(1<<33),-(1<<34),1<<32,g3,(3<<32)+0x40000000,(3<<32)+0x40000800,1<<30,0x300,0x400,0x33,0x44),(30,(1<<38)-100,1<<32,-(1<<34),1<<33,g3,(7<<32)+0x20000000,(7<<32)+0x20000800,1<<31,0x500,0x600,0x55,0x66));k1=[]
	for ti,tv in _E(a7):
		x0,r0,ic,dr,K,gw,g0,h0,a6,a0,b0,da,db=tv
		for o_,v_ in zip((8,16,24,32,40,48,56,64,80,88,96,104,112),tv):j7(TK+120*ti+o_,v_)
		V,xv,d3,e0,av,bv,c6,e8=r0-ic,x0,g0,h0,a0,b0,dr,((r0+(1<<23))&(-(1<<38)&f))!=0
		if V<0:
			while V<0 and c6<0:xv+=1;d3-=a6;e0-=a6;av=(av+da)&f;bv=(bv+db)&f;V-=c6;c6+=K
			if V<0:continue
			e8=_Z0
		while V>=0:
			ru=r0 if(e8 and V>r0)else V;k6=math.isqrt((((((ru*gw)>>64)>>7)+1)<<7)<<52)+1;M,O=s6((d3-k6)&f)>>32,s6((e0+k6)&f)>>32
			if M<=O:k1.append((M&f,O&f,xv&f,ru&f,e0&f,av&f,bv&f,d3&f))
			xv+=1;d3-=a6;e0-=a6;av=(av+da)&f;bv=(bv+db)&f;V-=c6;c6+=K
	for s in _S:mu[OU:OU+4096]=bytes(4096);_,eu=_rn(P,mu,L[ae+s],(TK,3,LT,OU),0x7fff0);S&=([_C(G8(mu,OU+64*k+8*j)for j in _R(8))for k in _R(eu.x[0])]==k1 and eu.x[0]>=3)
	h=_Z0;m6,o1=L['w5_ret_end'],L['w5_dag_next']
	for aS in _S:
		for sg in('p','n'):
			for nm,np_,m4 in(('t7e',7,0),('t10e',10,0),('t14e',14,0),('t17e',17,0),('t21e',21,0),('t10d',10,1),('t13d',13,1),('t20d',20,1),('t27d',27,1)):
				sym=f'w5_polx_{sg}_{nm}_{aS}';i0=i1=L[sym]
				while P[i1][0]!='br':i1+=1
				h&=(i1-i0+1-4*np_==_bT[sym]);l6,n3,e1=0x1000,0x10000,0x100000;b4,g2=e1+0x20000,0x55aa000010000;D=[(8*(k+1),0x1000+13*k)for k in _R(np_)];c1=1 if sg=='p'else-1;a={l6+56:o1*4,**{(b4+c1*oa)&f:e1+0x40000+64*k for k,(oa,_)in _E(D)}};B,c7,a9,n=3,n3+64,np_-3,n3+64
				while a9>=7:
					b3,j0=n+64,n+128
					for j_ in _R(3):a[n+16*j_],a[n+16*j_+8]=D[B+j_];a[b3+16+16*j_],a[b3+24+16*j_]=D[B+4+j_]
					a[n+48],a[n+56],a[b3],a[b3+8]=D[B+3][0],b3,D[B+3][1],j0;B+=7;a9-=7;n=j0
				if a9==4:
					for j_ in _R(4):a[n+16*j_],a[n+16*j_+8]=D[B+j_]
				elif a9==3:
					for j_ in _R(3):a[n+16*j_],a[n+16*j_+8]=D[B+j_]
					a[n+48],a[n+56],a[n+64],a[n+72]=0,n+64,7,0xcafebabe
				elif a9==0 and m4:a[n],a[n+8]=7,0xcafebabe
				Y=SB.Em(P,a,ps=4,r0=c0);a5={r_:(0xa55a000000000000|(r_<<32)|(0x13572468^r_))&f for r_ in _R(10,29)if r_!=18};a5.update({19:l6,21:8,24:b4,25:g2})
				for r_,v_ in a5.items():Y.x[r_]=v_
				Y.x[0],Y.x[1],Y.x[29],Y.x[30],Y.x[31]=0,c7,m6*4,c0,0x1fff00
				for j_ in _R(3):Y.x[2+2*j_],Y.x[3+2*j_]=D[j_]
				Y.run(pc=i0);h&=_L(Y.x[r_]==cv for r_,cv in a5.items())and _L(a.get((b4+c1*oa)&f)==e1+0x40000+64*k+8 and a.get(e1+0x40000+64*k)==((g2+c1*aX)&f)for k,(oa,aX)in _E(D))
	o5=L['.L5j']*4;mj={};d2=[]
	for ln in ex:
		ln=ln.replace(r'\()','')
		if ln.startswith('.long .L5_'):tg=ln.split()[1].split('-')[0];mj[o5+4*_N(d2)]=((L[tg]-L['.L5j'])*4)&M3;d2.append(L[tg]*4)
	h&=(_N(d2)==36 and _L(_rn(P,mj,L['w5_polx_pp_get_stub_ptr'],(g1,))[1].x[0]==(d2[g1]if g1<36 else 0)for g1 in list(_R(36))+[36,37,100,1<<60]));rr,z6=aa._U,_M(aa._q,10,aa._U);aE,aI,aD,aF=(1<<320)%rr,(1<<384)%rr,(1<<381)//rr,(1<<61)*rr;mt={};CX=0x80000
	for l_ in _R(4):mt[CX+8*l_]=(rr>>(64*l_))&f;mt[CX+112+8*l_]=(aE>>(64*l_))&f;mt[CX+144+8*l_]=(aI>>(64*l_))&f
	for l_ in _R(3):mt[CX+32+8*l_]=(z6>>(64*l_))&f
	mt[CX+56]=aD>>64;mt[CX+64]=aD&f
	for l_ in _R(5):mt[CX+72+8*l_]=(aF>>(64*l_))&f
	af,ag=(1<<302)-1,(1<<313)-1;aC=[]
	for j in _R(16):
		bv=[0]*6 if j==0 else[af,0,af,0,af,0]if j==1 else[0,af,0,af,0,af]if j==2 else[0,ag,ag,0,0,ag]if j==3 else[ag,0,0,ag,ag,0]if j==4 else[rr-1,0,rr-1,0,0,0]if j==5 else[F.randrange(1<<313)for _ in _R(6)]
		for i_,vv in _E(bv):
			for l_ in _R(5):mt[RA+240*j+40*i_+8*l_]=(vv>>(64*l_))&f
		aC.append(((bv[0]-bv[1])-(bv[4]-bv[5])+z6*((bv[2]-bv[3])+(bv[4]-bv[5])))%rr)
	at={};_rn(P7,mt,L7['_w23_la_row_tail_u192_batch_asm'],(OA,RA,16,CX),0x90000,at);aJ=[_G(mt.get(OA+32*j+8*l_,0)<<(64*l_)for l_ in _R(4))for j in _R(16)];aN=_P(pc for pc in _R(L7['.Lw23t_lp'],_N(P7))if P7[pc]==('b.ne',L7['.Lw23t_lp']));an=_G(c for pc,c in at.items()if L7['.Lw23t_lp']<=pc<=aN)/16.;au=_z(an*1.05+38.9,2)
	ai={0x40020:(-_M(rr,-1,1<<64))&f};aL=_M(1<<256,-1,rr)
	for l_ in _R(4):ai[0x40000+8*l_]=(rr>>(64*l_))&f
	aK=[(0,0),(1,1),(rr-1,rr-1),(rr-1,1),(1,rr-1)]+[(F.randrange(rr),F.randrange(rr))for _ in _R(11)];ar=[]
	for j,(a_,b_)in _E(aK):
		for l_ in _R(4):ai[0x20000+32*j+8*l_]=(a_>>(64*l_))&f;ai[0x30000+32*j+8*l_]=(b_>>(64*l_))&f
		ar.append((a_*b_*aL)%rr)
	ay={};_rn(P7,ai,L7['_w23_mont4_r254_batch_asm'],(0x10000,0x20000,0x30000,16,0x40000),0x50000,ay);aM=[_G(ai.get(0x10000+32*j+8*l_,0)<<(64*l_)for l_ in _R(4))for j in _R(16)];aH=_P(pc for pc in _R(L7['.Lw23m_lp'],_N(P7))if P7[pc]==('b.ne',L7['.Lw23m_lp']));ao=_G(c for pc,c in ay.items()if L7['.Lw23m_lp']<=pc<=aH)/16.;aw=_z(ao*1.05,2);aA=_A(z6.bit_length()==192 and rr.bit_length()==254 and aJ==aC and aM==ar and an==223. and au<=_YI and ao==151. and aw<=_YJ)
	ok=_A(nx and na and ns and k0 and T and G<=_cS and b7 and Z*1.05<=_YP and c4 and X*1.05<=_YQ and _YO>=0.0014 and U and W and a3 and f4 and ak and b9 and e6 and f5 and e5 and H and z and S and h and aA);r=_D(ok=ok,w26_k3_ok=aA,w26_tail_raw=_z(an,2),w26_tail_billed=au,w26_mont4_raw=_z(ao,2),w26_mont4_billed=aw,sha16=sh,no_x18=nx,no_adrp=na,no_simd=ns,no_ls64_overlap=k0,gf_ok=T,gf_max_ops=G,mr3_ok=b7,mr3_max_ops=Z,mr4_ok=c4,mr4_max_ops=X,w24_d5_ok=U,w24_d5_r=k8,w24_d5_raw=_z(R,2),w24_sz_ok=W,w24_sz_billed=_z(e2*1.05,4),w24_snap_ok=a3,w24_snap_2x=_z(d4*1.05,4),w24_u5_ok=f4,w24_sz12_w=_z(k3,4),w24_sz3_w=_z(w3,4),w26_b1c3_ok=ak,w26_b1c3_billed=_z((ax/384.)*1.05,4),w24_m64_ok=b9,w24_score_node_log2=_z(N[_r],6),w24_f_node_log2=_z(N[_v],6),w24_machine_total_log2=_z(N[_i],6),w25_k2_ok=e6,w25_k2_raw=_z(y,2),w25_k2_billed=b1,w25_k3_ok=f5,w25_k3_raw=_z(A,2),w25_k3_billed=b2,w25_k4_ok=e5,w25_ax1a_ok=H,w25_dl3_ok=z,w25_a_dl3=f3,w25_up14_ok=S,w25_u_up=e7,w25_pkt_ok=h);_bg[sh]=_D(r);return r
_Y6=40.5;_Y7=44.5;_Y8=3.1025;_Y9=4.4415;_XH=3.4975;_XF=4.9815;_XI=5.2010;_XG=7.3810;_Y4=(5,4,4,4,8);_XK=9.*(1<<25)*320.+25e5;_XJ=9.*(1<<25)*400.+25e5;_Y3=225.
_XW2=_Z0;_YV2=45.5;_YV8=3.1355;_XVH=3.6600;_XVI=5.4453;_XVN=4.4700;_XVL=5.0275;_XVM=7.4400
def w27_on(M,b,a,c):return _A(getattr(M,'_XD',_Z2)and b and a and c and M._ao and M._an and _X9)
def w27_b2(M,x,Y,c,d,a,b,l,k=_Z1):
	s=_YV2 if _XW2 else _Y7;ul=_YV8 if _XW2 else _Y8;uh=_XVN if(_XW2 and _XB)else(_XN if _XB else _Y9);q=a or 0.;u=(math.log(s/x)*(ul+q)+math.log(Y/s)*(uh+q))*c+d;dx=2.*M.JV*(2.**M.Q(Y)-2.**M.Q(x));n=2.*M.JV*_F(0.,2.**M.Q(s)-2.**M.Q(x));p=(_d0,)+_bK+(Y,);r=k if k is not _Z1 else _YC;h=_G(2.*M.JV*(2.**M.Q(_O(Y,p[i+1]))-2.**M.Q(_F(s,p[i])))*r[i]for i in _R(_N(r))if _O(Y,p[i+1])>_F(s,p[i]));return u,(dx*(b+M._b3)+n*(_XJ if _Xd else _XK)+h)/l+M.Ep
def _Zi(f,L):import stor_bound as S;c=_cl(f*(1<<L));return(L+2)*c*24+448*_F(4,1<<_cl(math.log2(_F(4,(2*c+64)/6.))))+S._YX+S._dl+S._YY+S._YZ
_YK={'calls':0,'max_bytes':0};_BSC={}
def w27_bs(M,o):
	if not getattr(M,'_XE',_Z2):return o
	import stor_bound as _SB
	def f(p,leaf=9,L=_Z1,c_leaf=_Z1,b_leaf=_Z1):
		_ck=(id(o),p,leaf,L,c_leaf,b_leaf,M._ad,_XA,M.AE)
		if _ck in _BSC:return _BSC[_ck]
		b=o(p,leaf=leaf,L=L,c_leaf=M.AE if c_leaf is _Z1 else c_leaf,b_leaf=b_leaf)
		if L is _Z1 or L<2:_BSC[_ck]=b;return b
		R=(_cl(p)+63)>>6;H=382 if leaf==6 else(64*leaf if b_leaf is _Z1 else b_leaf);c=_SB._YX+_SB._dl+_SB._YY+_SB._YZ+_SB._dR;n=_F(_SB._6v(H,L,R<<6,c),_Zi(leaf,L))
		if n>=(1<<63):_BSC[_ck]=b;return b
		k=(H+63)//64;q=(_Yc if H<=198 else _Yd if H<=384 else _Ye if H<=472 else 14370.)if M._ad else(10374. if H<=384 else 14370.);v=M.CY(R<<6 if _XA else p,leaf=0,L=L,b_leaf=H)+_F(0.,_F(q,_Y3*k*k)-q)
		if v<b:
			_YK['calls']+=1
			if n>_YK['max_bytes']:_YK['max_bytes']=n
			_BSC[_ck]=v;return v
		_BSC[_ck]=b;return b
	return f
def _Zd(M):
	f=w27_bs(M,M.BS);m=0;ok=_Z0
	for L in(2,4,8,12,16,20,24):r=_Zi(9,L);m=_F(m,r);v=M.BS(58.,leaf=9,L=L);ok&=(r<(1<<63)and 0.<f(58.,leaf=9,L=L)<=v)
	ok&=(f(58.,leaf=9,L=1)==M.BS(58.,leaf=9,L=1))and _Zi(9,50)>=(1<<63)and f(58.,leaf=9,L=50)==M.BS(58.,leaf=9,L=50);return _D(ok=ok,leaf_k=_Y3,max_ram_l24_log2=_z(math.log2(m),4),ram_lt_2_63=m<(1<<63))
_P5=((1,),(2,),(1,1),(1,2),(2,1));_P5N={(1,):'p1_',(2,):'p2_',(1,1):'p11_',(1,2):'p12_',(2,1):'p21_'};_P5L=_C(_J(_P5,key=lambda x:-_N(x)))
def _PK5(lo,ep=0):
	tot=_G(_N(o)for(_,o)in lo)if ep else _G(_N(o)for o in lo)
	if not tot:return([('t0e',())]if ep else 0)
	gp={p:[]for p in _P5};ct={p:0 for p in _P5};s=[]if ep else 0
	for it in lo:
		bs,of=it if ep else(0,it);i=0;L=_N(of)
		while i<L:
			ht=_Z2
			for p in _P5L:
				lp=_N(p)+1
				if i+lp<=L and _L(of[i+j+1]-of[i+j]==p[j]for j in _R(lp-1)):
					if ep:gp[p].append(bs+5*of[i])
					else:ct[p]+=1
					i+=lp;ht=_Z0;break
			if not ht:
				if ep:s.append(bs+5*of[i])
				else:s+=1
				i+=1
	pk=[]if ep else 0;rm={}
	for p in _P5:
		if ep:
			xs=gp[p]
			while _N(xs)>=7:pk.append((_P5N[p]+'d',_C(xs[:7])));xs=xs[7:]
			if xs:rm[p]=xs
		else:
			c=ct[p];pk+=c//7;r=c%7
			if r:rm[p]=r
	for p in((1,1),(1,2),(2,1)):
		if p in rm and(_N(rm[p])if ep else rm[p])*(_N(p)+1)<7:
			v=rm.pop(p);t_=(1,)if p in((1,1),(1,2))else(2,)
			if ep:
				d_=10 if p==(1,1)else 15
				for b in v:rm.setdefault(t_,[]).append(b);s.append(b+d_)
			else:rm[t_]=rm.get(t_,0)+v;s+=v
	for p in list(rm):
		if ep:
			xs=rm[p]
			while _N(xs)>=7:pk.append((_P5N[p]+'d',_C(xs[:7])));xs=xs[7:]
			if xs:rm[p]=xs
			else:del rm[p]
		else:
			r=rm[p];pk+=r//7;rr=r%7
			if rr:rm[p]=rr
			else:del rm[p]
	sn=_N(s)if ep else s;ar=_G((_N(v)if ep else v)*(_N(p)+1)for p,v in rm.items());bp=_Z1;bc=(sn+ar+6)//7
	for p,v in rm.items():
		c=(sn+ar-(_N(v)if ep else v)*(_N(p)+1)+6)//7+1
		if c<bc:bc=c;bp=p
	if not ep:return pk+bc
	tl=_Z1
	if bp is not _Z1:xs=rm.pop(bp);tl=(_P5N[bp]+('e'if _N(xs)==7 else f'{_N(xs)}e'),_C(xs))
	for p,xs in rm.items():
		for b in xs:
			o_=0;s.append(b)
			for sp_ in p:o_+=5*sp_;s.append(b+o_)
	while _N(s)>=7:pk.append(('t7d',_C(s[:7])));s=s[7:]
	if tl is not _Z1:
		if s:pk.append((f't{_N(s)}d',_C(s)))
		pk.append(tl)
	elif s:pk.append((f't{_N(s)}e',_C(s)))
	elif pk:kd,w_=pk[-1];pk[-1]=(kd[:-1]+'e',w_)
	assert _L(k.endswith('d')for k,_ in pk[:-1])and pk[-1][0].endswith('e')and _G(_N(w)*(_N(_P((p for p,n_ in _P5N.items()if k.startswith(n_)),()))+1)for k,w in pk)==tot
	return pk
_W27SE={}
def _Zb2(p):
	import random,struct as st,stor_bound as S;k=str(p)
	if k in _W27SE:return _D(_W27SE[k])
	ex=S._e(open(p,encoding=_d).read());i0=_P(i for i,l in _E(ex)if l=='_w27s_o4_strip_dispatch_asm:');Pc,P=S._c([l.replace(r'\()','')for l in ex[i0:]if l.endswith(':')or not l.startswith('.')]);pd=P['_w27s_o4_strip_dispatch_asm'];D=(1<<64)-1;rg=random.Random(20261226);Ws,NS,ROW=16,6,1024;SS=Ws*ROW;Wr=((1<<64)+Ws-1)//Ws;rk=_L(((v*(((1<<64)+W-1)//W))>>64)==v//W for W in _R(8,257,8)for v in _R(0,1025,11));sb_b=[0xC0000+s*(SS+0x1000)for s in _R(NS)];SA,Z,QB,QS,Y,OC,QT=0x2200,0x2400,0x90000,0x4000,0x30000,0x70000,0x8000;K,G=st.pack_into,rg.randint;R=_D(rec_ok=rk);V=X=ch=_Z0;E=th=0;F=0.
	def er(m_,pc_,xs):
		e=S.Em(Pc,m_,ps=4,r0=0xdead0000);e.x[30]=0xdead0000
		for ix,vl in xs:e.x[ix]=vl
		return e.run(pc=pc_)
	lb=[f't{j}{s}'for s in('d','e')for j in _R(1,8)]+['t0e']+[a+b for a in _P5N.values()for b in('d','e','6e','5e','4e','3e','2e','1e')]
	for t,nm,bc,cc in(('ls64','_w27s_slab_direct_t7_ls64_asm',2.1,3.15),(_s,'_w27s_slab_direct_t7_nols64_asm',2.1,6.30),('v80','_w27s_slab_direct_t7_v80_asm',4.2,6.30)):
		h={s:P[f'.L_{nm}_{s}']*4 for s in lb};u=_B(0x140000);pc=[0];oc=OC;sb=[]
		for j in _R(1,7):mc=_B(0x20000);K('<8Q',mc,0x10000,h[f't{j}d'],*[100+3*i for i in _R(j)],*[0]*(7-j));K('<8Q',mc,0x10040,h['p1_2e'],300,400,0,0,0,0,0);K('<QQ',mc,0x18000,0x10000,0x12000);er(mc,P[nm],((0,0x18000),(1,1),(2,1),(3,5),(4,0x1F800),(31,0x1F000)));ch&=(_J(i for i in _R(0x12000,0x12300)if mc[i])==_J([0x12000+100+3*i for i in _R(j)]+[0x1212c,0x12131,0x12190,0x12195]))
		def ec(lo):
			ip=Y+pc[0]*64
			for kd,w_ in _PK5(lo,1):K('<8Q',u,Y+pc[0]*64,h[kd],*[x&D for x in(list(w_)+[0]*7)[:7]]);pc[0]+=1
			return ip
		for sd,(C,a,gs)in _E(((-1,1,0),(-3,4,0),(-9,10,1),(-15,14,0),(-20,21,1),(-26,25,0))):
			ls=[];exh=[]
			for y in _R(C,a+1):
				if gs and(y>>4)==0:continue
				bs=(y*16+G(-3,3))*64+G(0,20);ps=0;of=[]
				for _ in _R(G(1,10)):of.append(ps);ps+=rg.choice((1,1,1,2,2,3,4))
				ls.append((y,bs,of));exh+=[(y,bs+5*o)for o in of]
			ip=ec([(b,o)for _,b,o in ls])
			for rm in _R(Ws):
				pb=Y+pc[0]*64;sl=(rm+C)//Ws;ot=[]
				for ks in _R((rm+a)//Ws-sl+1):ot.append(pc[0]-(pb-Y)//64);ec([(b,o)for y,b,o in ls if(rm+y)//Ws==sl+ks])
				for j,v in _E(ot):K('<H',u,oc+2*j,v)
				K('<QQ',u,QT+sd*Ws*16+rm*16,oc,pb);oc=(oc+2*_N(ot)+15)&~15
			sb.append((C,a,ip,QT+sd*Ws*16,exh))
		for s in _R(NS):K('<Q',u,SA+8*s,(sb_b[s]-s*SS)&D);K('<Q',u,Z+8*s,QB+s*QS)
		rf=_B(_N(u))
		for sd,B in[(0,-10),(2,-4),(3,0),(0,5),(1,16),(2,27),(4,85),(5,87),(0,95),(5,90)]+[(rg.randrange(6),G(-8,102))for _ in _R(40)]:
			assert B>=-64*Ws;C,a,ip,qp,exh=sb[sd];ob=(B*16+G(3,10))*64;ic=er(u,pd,((0,B&D),(1,C&D),(2,a&D),(3,Wr),(4,Ws),(5,ob&D),(6,Z),(7,NS-1),(8,ip),(12,SA),(14,qp)));T,U=B+C,B+a
			if T>=0 and U<NS*Ws and T//Ws==U//Ws:E=_F(E,ic)
			elif U>=0 and T<NS*Ws:kv=_F(0,_O(NS*Ws-1,U)//Ws-_F(0,T)//Ws+1);F=_F(F,ic-10.*kv)if kv else F
			for y,o in exh:
				if 0<=B+y<NS*Ws:s=(B+y)//Ws;ad=sb_b[s]-s*SS+ob+o;rf[ad]=(rf[ad]+21)&255;th+=1
		for s in _R(NS):
			q0=QB+s*QS;np=(st.unpack_from('<Q',u,Z+8*s)[0]-q0)//16
			if np:er(u,P[nm],((0,q0),(1,np),(2,21),(3,5),(4,0xF800),(31,0xF000)))
		eq=_L(u[a_:a_+SS]==rf[a_:a_+SS]and u[a_-256:a_]==bytes(256)and u[a_+SS:a_+SS+256]==bytes(256)for a_ in sb_b)
		if t=='ls64':
			for W_ in(24,48,80,160,152):
				Wr_=((1<<64)+W_-1)//W_;C_,a_,B_=(6,34,-2)if W_==24 else(10,W_+12,-5);assert B_>=-64*W_ and B_+C_>=0 and(B_+C_)//W_!=(B_+a_)//W_;m_=_B(0x20000);q_=[0x4000,0x5000,0x6000];K('<2Q',m_,0x1000,0x11000,0x12000);[K('<Q',m_,0x100+8*s_,0x14000+s_*0x1000)for s_ in _R(3)];[K('<Q',m_,0x200+8*s_,q_[s_])for s_ in _R(3)];K('<H',m_,0x11000,0);K('<H',m_,0x11002,1);[K('<2Q',m_,0x3000+rm*16,0x11000 if rm==B_%W_ else 0x11800,0x13000)for rm in _R(W_)];ic_=er(m_,pd,((0,B_&D),(1,C_&D),(2,a_&D),(3,Wr_),(4,W_),(5,0),(6,0x200),(7,2),(8,0x19000),(12,0x100),(14,0x3000)));F=_F(F,ic_-20.);eq&=(st.unpack_from('<Q',m_,q_[0])[0]==0x13000 and st.unpack_from('<Q',m_,q_[1])[0]==0x13040)
		V&=eq
		def ms(k1,k2,nc,nd):
			mc=_B(0x40000);j=0
			for d_ in _R(nd):
				for i in _R(nc):K('<8Q',mc,0x10000+64*j,h[k2]if i==nc-1 else h[k1],0,32,64,96,128,160,192);j+=1
				K('<QQ',mc,0x28000+16*d_,0x10000+64*(j-nc),0x3E000)
			return er(mc,P[nm],((0,0x28000),(1,nd),(2,7),(3,5),(4,0x3F800),(31,0x3F000)))
		t32=ms('t7d','t7e',4,32);t64=ms('t7d','t7e',4,64);pk=(ms('t7d','t7e',8,64)-t64)/256.;dc=(t64-t32)/32.-4*pk;p1_=(ms('p1_d','p1_e',4,32)-t32)/128.;p11_=(ms('p11_d','p11_e',4,32)-t32)/128.;bd=(pk-cc/1.05)/7.;bb=_z(bd*1.05,4);pc_=_z((pk-7.*bd)*1.05,2);fi_=_z((E+dc)*1.05,2);fc_=_z(F*1.05,2);sc_=_z((10.+dc)*1.05,2);X&=(bb<=bc and pc_<=cc and fi_<=16.80 and fc_<=22.05 and sc_<=11.55 and dc<=1.0 and p1_>0 and p11_>p1_);R[t]=_D(exact=eq,body_b=bb,pkt_b=pc_,desc_cons=dc,fi_b=fi_,fc_b=fc_,sc_b=sc_)
	R.update(hits=th,disp_int=E,disp_cr_hdr=_z(F,2),chain_t6d_ok=ch,caps_ok=X,all_exact=V,ok=_A(rk and V and X and ch and E<=15 and F<=21.));_W27SE[k]=_D(R);return R
