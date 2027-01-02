import hashlib;_z8=hashlib.sha256
_q1=__import__;_q2=getattr
fU=1e-9;fV='step'
fF=4096;fG=1.05;fH=8192;fI=1024;fJ=0x1122334455667788;fK=0x99aabbccddeeff00;fL=20480;fM='_p59_len';fN='w23_clat';fO='w23_pool'
at=0xdead0000;aM=16384;aN=65536;aP=2096896;bc=131072;bd=262144;bg=32768;bv=196608;bF=24576;cR=131056;d2=393216;dY=12288;dZ=1e-11;et=16777216;ey=589824;eG='v25_verify';eH='kernels_w11_cof_b15.s';eI='v5050_dl3_s4_nols64';eM='v5050_dl3_s4_ls64';eN='w5_dummy_stub';eO='W29_ELL4D_ON';eP='br x29';f2='<8Q'
_S='x2e';_V='kernels_w27.s';_W='W27_SLAB8D_ON';_X='4x4';_Y='2x2';cn='x2d_pb';ef='x2d_pa';eg='x2d_nl';eh='w27_slab8d';ei='ls64';ej='pool_quad';ek='c_tail_z6';el='bounds_ok';em='x2d';en='ret';eo='.Lw25p_w';ep='.Lw32c14_w';_U='w32_crt14_p51_priv52_u384_ls64_asm';Fs=True;H7=None;HE=False;_z=round;_A=bool;_B=bytearray;_C=tuple;_F=max;_G=sum;_H=range;_J=sorted;_K=enumerate;_L=all;_M=pow;_O=min;_P=next;_b='little';_d='ascii';_h='12x12';_i='machine_total_log2';_m=ep;_o=eo;_q='24x24';_r='score_node_log2';_s='nols64';_t='filtsim_raw';_v='f_node_log2';_w='64x64';_x='36x36';_y='work_allow';import bisect,math;from fractions import Fraction as F;L2=math.log(2.);_R=_H;_T=_C;_N=len;_Z=float;_I=int;_E=_K;_D=dict;b_=math.ceil;Ht=math.floor;cv=math.log2;cW=math.sqrt
fE=math.isqrt
def I6(A):return _T(A[i][i]for i in _R(6))+_T(2*A[i][j]for i in _R(6)for j in _R(i+1,6))
def MD(v):a,b,c,d,e,f=v;return(a*a,b*b,c*c,d*d,e*e,f*f,a*b,a*c,a*d,a*e,a*f,b*c,b*d,b*e,b*f,c*d,c*e,c*f,d*e,d*f,e*f)
def cV(n,p,a,b):c=[F(_z((a*(n-i)/n)*100),100)for i in _R(n)]+[F(0)];c+=[F(_z(b*(i/p)**1.35*100),100)for i in _R(1,p+1)];return _T(c)
cl={_w:(cV(36,27,-.74,1.58),2048,9018,.6865,7370.),_x:(cV(20,15,-.72,1.5),1024,3045,.693,2510.),_q:(cV(13,10,-.7,1.45),512,1431,.7005,1192.),_h:(_C(F(x,100)for x in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)),256,423,.718,359.),'8x8':(cV(4,3,-.6,1.1),128,216,.738,187.),_X:(_C(F(x,100)for x in(-35,-12,20)),64,48,.79,43.2),_Y:((F(-15,100),),32,12,.8765,11.8)};cY=((19.,21.25,_w,_q,0.),(21.25,23.25,_x,_h,0.),(23.25,25.25,_q,_h,0.),(25.25,27.75,_h,_X,0.));W32_B15_ANG_ON=Fs;W32_U_F8=.7162;W32_U_F8_NOLS64=1.0500;W32_U_8T=1.1765;W32_B15_ANG_TIERS=((27.75,31.,'8x8',216,.7783,147.8,40.1),(31.,33.5,_X,48,.8157,35.5,8.3),(33.5,35.75,_Y,12,.8725,4.4,7.7));IK=_C((a,b,(8.*cl[g][3]+cl[h][3])/9.,cl[g][4]+.875*cl[h][4],cl[g][2]*(cl[g][1]+1)+cl[h][2]*(cl[h][1]+1),cl[g][2]+cl[h][2],f)for(a,b,g,h,f)in cY);c_={_w:5941.,_x:2017.6,_q:955.2,_h:286.2,'8x8':148.8,_X:34.2,_Y:9.3};Hd=_C((a,b,(8.*cl[g][3]+cl[h][3])/9.,c_[g]+.875*c_[h],cl[g][2]*(cl[g][1]+1)+cl[h][2]*(cl[h][1]+1),cl[g][2]+cl[h][2],f)for(a,b,g,h,f)in cY);Hu=_C(a*3*(1<<50)+1 for a in(159,163,206,213,223,241,254,255,264,278,290,306,309,316));Iw=math.prod(Hu);IW=1085.;IT=25.1;IZ=181835112;Ie=(44.5,46.,46.75,49.25,49.25,50.25,53.25,54.25,55.75,57.5,59.,59.75,61.5,62.25,64.);KQ=_C(x*1.125 for x in(80530636800.,40265318400.,20132659200.,10066329600.,5033164800.,2516582400.,72e7,36e7,18e7,9e7,45e6,22e6,11e6,6e6,3e6,15e5));Iq=4.517;Ms=4.4585;_ae=4.56;_a6=4.501;NM={4:87.,5:138.,6:194.,7:274.,8:348.};NW={4:115.,5:173.,6:243.,7:325.,8:408.};K9={4:87.,5:137.,6:192.,7:267.,8:343.};In={4:115.,5:168.,6:231.,7:315.,8:400.}
def Mc(y,Q,b,l,L,K,R,x,n,u,q,s,p,I,v,w,r):
	e=lambda a,c:y*.5*(2.**(2.*c)/(2.*c*L-1.)-2.**(2.*a)/(2.*a*L-1.));d=Hd if W25_AX1A_B1MERGE_ON else IK;j=_G(s*t[2]*math.log(t[1]/t[0])for t in d);i=_G(y*(2.**Q(t[1])-2.**Q(t[0]))*b*(u+2.+t[6]+q*t[3])for t in d);o=_G(e(t[0],t[1])*K*t[4]for t in d);k=_G(e(t[0],t[1])*t[5]for t in d);m=_F(8.*K*t[4]*n*(2.**t[1])for t in d);f=_J(set(r)|{t[0]for t in d}|{t[1]for t in d});g=0
	for(a,c)in zip(f[:-1],f[1:]):
		if c<=I:t=_P(z for z in d if z[0]<=.5*(a+c)<=z[1]);h=8.*R*y*.5*(2.**Q(c)-2.**Q(a))*8.+8.*e(a,c)*K*t[4]*8.+56.*e(a,c)*64.*t[5]
		else:h=8.*R*y*.5*(2.**Q(c)-2.**Q(a))+8.*e(a,c)*K*2.+56.*e(a,c)*K
		g+=_F(1,math.ceil(h/p))
	return d[0][2],d[-1][2],j,i,o,k,m,g
def Hc(a):return _L((lambda r:r[1]==F(1)and len(r[0])==Ke)(a(cs))for(cs,_,Ke,_,_)in cl.values())
di=tuple(a*3*(1<<51)+1 for a in(25,45,55,62,68,73,103,127,132,139,145,153,158,187));dF=math.prod(di)
W32_COF612_ON=HE;W52_COF_NTT_ON=Fs;W55_COF_R64_MID158_ON=Fs;W55_FB_ROOTS_OPT_ON=Fs;W55_LAT_DEEP255_ON=Fs;W55_LAT_NEYMAN_ON=Fs;W57_LLL12_OPT_ON=Fs;W59_LLL12_LN_OPT_ON=Fs;W59_LA_OPT_ON=Fs;W59_COF_CRT9_D5_ON=Fs;W59_SPLIT_CUT_ON=Fs;_z3=(337,304,298,288,287,283,269,259,235,187,158,153,145,139);W32_Q14=_C(a*3*(1<<51)+1 for a in _z3);W52_U_DI=(2.579,2.907);W52_U_HI=(2.842,3.170);W52_U64_LO=(2.440,2.748);W52_U64_DI=(2.484,2.792);W55_U64_MID158=(2.451,2.759);W52_U64_HI=(2.768,3.076);W52_G3_DI=(2.155,2.418);W52_G3_HI=(2.680,2.943);W52_G9=(3.233,4.118);W52_GA=(3.823,4.611);W52_GB=(4.767,6.588);W52_G5=(3.840,4.825);W52_GC=(23.626,26.776);_u6=lambda av:(_G(W52_U64_LO[0]if a<=139 else(W55_U64_MID158[0]if W55_COF_R64_MID158_ON else W52_U64_DI[0])if a<=158 else W52_U64_DI[0]if a<=187 else W52_U64_HI[0]for a in av)/_N(av),_G(W52_U64_LO[1]if a<=139 else(W55_U64_MID158[1]if W55_COF_R64_MID158_ON else W52_U64_DI[1])if a<=158 else W52_U64_DI[1]if a<=187 else W52_U64_HI[1]for a in av)/_N(av));_u8=lambda d,h,av:(_G(d[0]if a<=187 else h[0]for a in av)/_N(av),_G(d[1]if a<=187 else h[1]for a in av)/_N(av));W52_W32_U={a:_u8(W52_U_DI,W52_U_HI,_z3[:a])for a in _R(9,15)};W52_W32_U64={a:_u6(_z3[:a])for a in _R(9,15)};W52_W32_G3={a:_u8(W52_G3_DI,W52_G3_HI,_z3[:a])for a in _R(9,15)};_IV=(158,153,145,139,132,127,103,73,68,62);W52_DI_U64={**{a:_u6(_IV[:a])for a in _R(4,11)},14:_u6((25,45,55,62,68,73,103,127,132,139,145,153,158,187)),0:W52_U64_DI};W58_L6_LO=(2.176,2.484);W58_L6_DI=(2.187,2.495);W58_L6_HI=(2.600,2.908);_l6=lambda av:(_G(W58_L6_LO[0]if a<=158 else W58_L6_DI[0]if a<=187 else W58_L6_HI[0]for a in av)/_N(av),_G(W58_L6_LO[1]if a<=158 else W58_L6_DI[1]if a<=187 else W58_L6_HI[1]for a in av)/_N(av));W58_DI_L6={**{a:_l6(_IV[:a])for a in _R(4,11)},14:_l6((25,45,55,62,68,73,103,127,132,139,145,153,158,187)),0:W58_L6_DI};W58_W32_L6={a:_l6(_z3[:a])for a in _R(9,15)}
def Ml(H,I,W,u,U,i,h,Y,r,K,L,m,n,l,k,J,crt_ir=H7):
	o=IW if crt_ir is H7 else crt_ir;p=dr if W23_NOLS64_MODE else dl;A=_I(H)*64;x,y,G,M,j,w,N=14,384,o,p,dF,di,14;f=(A+y-1)//y;a=_F(2,(f-1).bit_length());v=([(1<<a,a,0.)]if a<=51 else[])+([(3*(1<<(a-2)),a-2,l*x)]if a>=3 and a-2<=51 and 3*(1<<(a-2))>=f else[]);D=((1<<y)-1)**2;E=j-(j>>50)
	for c,b,t in v:
		if c*D>=E or any((q-1)%c for q in w):continue
		d=_Z(c);e=k(b,d,N);s=(K*(m-2.*e)if K>0. and b>=4 else 0.)+(L*(n-2.*e)if L>0. and b>=4 else 0.);g=(x*(I*e*b+s)+W*G+u*M*x+U*i*x+I/3.*t+(I*x*Y if d>r else 0.)+h*x)*d
		if g<J:J=g
	return J
d0={}
def de(mu,fb):
	if mu<=0.:return 1.
	a=fb*L2/mu;c=lambda d:(1.+d)*math.log1p(d)-d if d>1e-6 else.5*d*d-d*d*d/6.;e,b=0.,_F(2.*cW(a),a+2.)
	while c(b)<a:b*=2.
	for _ in _R(80):
		m=.5*(e+b)
		if c(m)<a:e=m
		else:b=m
	return 1.+b*(1.+fU)
def dC(M):
	k=_T(_A(_q2(M,n,HE))for n in('W22_CRT14_PRIV_ON','W19_COF_G14_ON','W18_COF_G10_ON','_al','W17_COF_B15_ON','W16_COF_B15_ON','W15_COF_B15_ON','W14_COF_WRAP_BARRETT_ON','W12_COF_B15_ON','W11_COF_B15_ON','W10_COF_4ARY_ON','W9_CSRT_COF_ON'))+(Hl(),)
	if k in d0:return d0[k]
	a=[1];t=1;d=1<<57
	while t<d:t=_O(d,_F(t+1,Ht(t*1.005)));a.append(t)
	n=_N(a)
	def bp(f):
		v=[H7]*n;r=[0.]*n
		def e(i):
			x=v[i]
			if x is H7:x=v[i]=M._1(a[i],f)
			return x
		c=r[0]=e(0)
		def g(l,h):
			nonlocal c;z=e(h);w=z/_Z(a[l])
			if w<=c:r[l+1:h+1]=[c]*(h-l);return
			if h-l==1 or e(l)==z:c=w;r[l+1:h+1]=[c]*(h-l);return
			m=(l+h)>>1;g(l,m);g(m,h)
		g(0,n-1);return r
	o,j=bp(Fs),bp(HE)
	def mk(e,f):
		def fn(x):c=_F(1,b_(x));b=bisect.bisect_right(a,c)-1;d=e[b];return _F(d,M._1(c,f)/_Z(a[b]))if c>a[b]else d
		return fn
	r=(mk(o,Fs),mk(j,HE));d0[k]=r;return r
W5170_SPLIT_FAST_ON=Fs
def dh(q,R,o,u,a,e,i,p,n,m,v=HE):
	D=b_(b_(q.K4(u,a,e)/64.)/_Z(i));d=1.25506*2.**(.5*a)/(.5*a*L2)+e*1.25506*2.**a/(a*L2);r=_F(1,b_(cv(_F(2.,d)))-_z(cv(i)));k=a/64.;j=16.*R*b_(cv(i))if i>1 else 0.
	for c in _R(r):f=d/(_Z(i)*(2**c));s=_O(_Z(D),_F(2.,b_(de(f,102+c)*f)*k));g=_O(1.,(o-1.)/(2**c));h=g*(o/2.)*R;l=d/(_Z(i)*(2**(c+1)));b=_O(.5*D,_F(2.,b_(de(l,103+c)*l)*k));t=(2.65 if b>=(1<<20)else(3.1 if b>=fI else 8.))if v else(4.9 if b>=(1<<20)else(5.6 if b>=fI else 12.));j+=_Z(i)*D*(p(s)+16.)+_Z(i)*_O(.5*D,h*b)*t*p(b)+g*m+h*32680.
	return D,j
def N1(M,R,r,q):
	g,e=dC(M);O=I=0.;d={}
	for(a,J,E,K,j,u1,u2)in(('f',M.Jd,r,448,7,30.,57.),('g',M.JV,q,512,8,27.,57.)):
		c1,c2=(u1,u2)if W59_SPLIT_CUT_ON else(31.,52.);C=R*j;n=b_(cv(_F(2.,C)));i=3.*M._1(C,Fs)+_G(C*(g(_F(8.,C/(2**k)))+e(_F(8.,C/(2**k)))+16.)for k in _R(n));B=b_(M.K4(0.,c1 if W59_SPLIT_CUT_ON else 33.,J)/64.);b=b_(C/B);Q=b_(cv(_F(2.,B)));t=b*(3.*M._1(B,Fs)+Q*(M._1(B,Fs)+M._1(B,HE)+16.*B));c=Q*(M._1(B,Fs)+16.*B)+t+R*(2.*(2.*K*(12.*j+16.))+4e4)
		if W5170_SPLIT_FAST_ON:l,p=dh(M,R,K//19,19.,c1,J,1,g,e,t,Fs);w,u=dh(M,R,K//_I(c1),c1,c2,J,1,g,e,i,Fs);x,v=dh(M,R,K//_I(c2),c2,E,J,128,g,e,i,Fs);Z=c+p+u+v+R*6e5+R*1.05e6;s=(l,w,x)
		else:l,p=dh(M,R,K//19,19.,33.,J,1,g,e,i);o,m=dh(M,R,K//33,33.,E,J,16,g,e,i);Z=c+p+m+R*6e5+R*1.05e6;s=(o,l)
		d[a]=Z;O+=Z
		for f in s:G=_F(2,b_(cv(_F(2,f))));h=3.*(1<<(G-2))if G>=3 and 3*(1<<(G-2))>=f else _Z(1<<G);I=_F(I,28.*h+24.*f+32.*C+8.*R)
	d['total_ir']=O;d['ram_log2']=cv(I);return d
def Mm(M,f,e,d=H7):
	a=0.
	for(b,j)in((f,M.Jd),(e,M.JV if d is H7 else d)):W=b_(M.K4(0.,b,j)/64.);c=b_(cv(_F(2.,W)));a+=_G(b_(W/_Z(1<<(k+1)))*(M._1(_Z(1<<(k+1)),Fs)+3.*_Z(1<<(k+1)))for k in _R(c))
	return a
def unpack_clat_rows(f,d):
	m=d.get('nb',26);h=_G(d['nds'])if'nds'in d else m*d['nd'];a=h>>1;fm=d.get('fmt',45);n,N,k,g,U,l,j,Q,O=d['xl0'],d[fV],d['k1'],d['b1'],d['s1'],d['k2'],d['b2'],d['s2'],d['zstep'];u=[];e=[]
	for i in _H(h):b=n+(f[i]|(((f[h+(i>>1)]>>(4*(i&1)))&15)<<8))*N;c=f[h+a+i];z=(f[2*h+a+i]|(((f[3*h+a+(i>>1)]>>(4*(i&1)))&15)<<8))if fm>=55 else f[2*h+a+i];u.append((b,k*b+g+(c>>4)*U,l*b+j+(c&15)*Q,z*O));e.append(f[4*h+i]if fm>=55 else f[3*h+a+i]if fm>=46 else(((f[3*h+a+(i>>1)]>>(4*(i&1)))&15)*12))
	return u,bytes(e)
def KY(h,d):
	import hashlib,struct as s
	if eh in h:
		a=h[eh];A=a['len'];f=d[-A:];d=d[:-A];a['sha_ok']=(_z8(f).hexdigest()[:16]==a['sha16']);l=4*a['ds'];T=a[fV];_j=[]
		for i in _H(l):H=f[i]|(f[l+i]<<8);b=H+(f[2*l+i]|(f[3*l+i]<<8));c=b+(f[4*l+i]|(f[5*l+i]<<8));_j.append((H*T,b*T,c*T))
		a['rows']=_j;a['mids']=f[6*l:7*l]if A>=7*l else H7
	if fN in h:a=h[fN];A=a['len'];f=d[-A:];d=d[:-A];a['sha_ok']=(_z8(f).hexdigest()[:16]==a['sha16']);a['rows'],a['mids']=unpack_clat_rows(f,a)
	if fO in h:
		u=h[fO];N=u['len'];_r=d[-N:];d=d[:-N];_p=u['f0'];_q=u['g0'];_u,_d=u['nf'],u['ng'];_s=u['ks'];_g=u.pop('_rb');V=[];X={};K=G=t=0;_l=math.exp;_m=math.log;z=X.get
		for Y in _H(_u):
			p=_p+Y*50
			for Z in _H(_d):
				_a=Y*_d+Z
				if(_r[_a>>3]>>(_a&7))&1:
					q=_q+Z*50;C=z((p,q-50));y=z((p-50,q));_e=z((p-50,q-50));M=z((p-50,q+50))
					if C is not H7 and y is not H7 and _e is not H7:
						v=C+y-_e;_i=z((p-100,q+50));_h=z((p-100,q))
						if M is not H7 and _i is not H7 and _h is not H7:v+=.45*(M-y-_i+_h)
					else:v=C if C is not H7 else y if y is not H7 else M if M is not H7 else 0.
					E=_F(1,_z(_l(22. if v>22. else-2. if v<-2. else v)));L=_s[22 if E.bit_length()>22 else E.bit_length()];_f=0
					while 1:
						if not t:G=_g[K];K+=1;t=8
						t-=1
						if(G>>t)&1:break
						_f+=1
					while t<L:G=(G<<8)|_g[K];K+=1;t+=8
					t-=L;_k=(_f<<L)|((G>>t)&((1<<L)-1));e=E+((_k>>1)^-(_k&1));_c=_m(e);X[(p,q)]=v+(E/(E+30.))*(_c-v)if C is not H7 or y is not H7 else _c;V.append((p/100.,q/100.,e,e))
		h[ej]['bins']=V
	D,Q,R,_n,B=h['descent'],h[_t],_H,_K,int.from_bytes;w=s.unpack_from
	if fM not in D:return
	N,O=D.pop(fM),Q['_len'];P,F=d[-N-O:-O],d[-O:];n=w('<H',P)[0];o=2;c=[]
	for _v in(0,1):
		H=0;W=[]
		for x in w(f'<{n}h',P,o):H+=x;W.append(H/4.)
		c.append(W);o+=2*n
	S=['f'if b<1 else'g'for b in P[o:o+n]];o+=n;D['plan59']=[[c[0][i],c[1][i],S[i]]+[P[o+k*n+i]for k in R(6)]for i in R(n)];m=w('<H',F)[0];o=2;g=[];J=g.append;_o=1,10**17,10**17,1000,10**6,10**6,10**6,10**6,10**6,10**6,10**6,1,1,1,1;I=0,12,13,14
	for i,k in _n(_o):
		if i in(1,2):J([B(bytes(F[o+b*m+r]for b in R(5)),_b)/k for r in R(m)]);o+=5*m
		elif i in(0,11,12,13):J([x if i in I else float(x)for x in F[o:o+m]]);o+=m
		elif i in(3,14):J([x if i in I else x/k for x in w(f'<{m}H',F,o)]);o+=2*m
		else:J([B(bytes(F[o+b*m+r]for b in R(4)),_b)/k for r in R(m)]);o+=4*m
	U={};j=0
	for k,e in zip(Q['_k'],Q['_n']):U[k]=[[g[i][j+r]for i in R(15)]for r in R(e)];j+=e
	h[_t]=U
N3={'lf':65.,'lg':65.5,'exc':.00666,'W':13.,'p_min':19,'p_cut':34.,'p_mid':39.,'p_lat':39.,'lx2':65.5,'slack':86.,'slack_b':H7,'w_sb':64,ek:292.,'margin':.005,_y:1.};Hn={'lf':68.00,'lg':68.25,'exc':.00291,'W':18.5,'p_min':19,'p_cut':34.,'p_mid':39.,'p_lat':39.,'lx2':68.25,'slack':85.27,'slack_b':H7,'w_sb':64,ek:145.7,'margin':.005,_y:1.};W21_NC27=1.08e-9;IO=((6,6,6,9),(6,6,5,9),(6,5,5,9),(5,5,5,9),(5,5,4,9),(5,4,4,9),(4,4,4,9),(4,4,4,9),(4,4,3,9),(4,3,3,9),(4,3,3,9),(3,3,3,9),(3,3,3,9),(3,3,2,9),(3,3,2,9),(3,2,2,9));IM=(49.15625,51.34375,53.53125,55.71875,56.8125,57.90625,59.,60.09375,61.1875,62.28125,63.375,64.46875,65.5625,66.65625,67.75);W22_DEAD_A_FRAC=.01674;W22_DEAD_VOL_FRAC=.00147;d8=1e-3;GJ=4.0e14;FD=((6,6,6,11),(6,5,5,11),(5,5,5,11),(5,5,4,10),(5,4,4,10),(4,4,4,10),(4,4,4,9),(4,4,4,8),(4,4,3,8),(4,3,3,8),(4,3,3,8),(3,3,3,8),(3,3,3,7),(3,3,2,7),(3,3,2,7),(3,2,2,7));HS=lambda cf,k:_C(_z((1<<(c[0]+c[1]+c[2]-1))*(11e3*(2.**(.215*(66.5-(41.5+(i+.5)*(25./16.)))))+k*(1<<(c[3]+1))),-2)for i,c in _K(cf));KT=HS(IO,.8);_pe=(41.5,)+IM+(68.25,);W44_PT16_C0=1.2644e3;W44_PT16_K=1.05;W44_PT16_IR_C0=24.50;W41_PT16_C0=W44_PT16_C0;W41_PT16_K=W44_PT16_K;W41_PT16_IR_C0=W44_PT16_IR_C0;W22_PT16_IR=_C(_z((1<<(c[0]+c[1]+c[2]-1))*(W44_PT16_C0*(2.**(.215*(66.5-.5*(_pe[i]+_pe[i+1]))))+W44_PT16_K*(1<<(c[3]+1))),-2)for i,c in _K(FD));FQ=_C(_z((1<<(c[0]+c[1]+c[2]-1))*(1.47e3*(2.**(.215*(66.5-.5*(_pe[i]+_pe[i+1]))))+1.69*(1<<(c[3]+1))),-2)for i,c in _K(FD));du=HS(IO,1.6);N9=4.4527;N6=4.4377;W21_B15_BLD=1.5173;HA=2.36;GH=2.314;N0=38.5;Ig=41.5;NK=2.58;HB=3.27;HH=3.21;W20_B15_SNAP=4.92;HQ=.197;HP=1932.;HO=2969.4;H1=1255.;H0=3955.;H2=5705.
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
def ML(e,k,j,i,nf=403.5,ng=468.2):
	import bisect as _bs;M=e.KG(k,j);E=[];a=math.exp;b=math.log;d=e.Kh
	for(O,B)in((nf,k),(ng,j)):
		P=O/B;Q=math.ceil((B-3e1)/.01);l=(B-3e1)/Q
		for R in _R(Q):I=3e1+R*l;F=I+l;J=d(P,F/B);E.append((2.**(M-F)*6.*J,J*b(F/I)))
	E.sort();m=[x[0]for x in E];p=[x[1]for x in E];r=[x[1]/x[0]for x in E];o=0.;q=[0.]
	for f in r:o+=f;q.append(o)
	t=_N(E);s=_bs.bisect_left;n=[1.]
	def S(b):
		def G(h):
			B=0.;F=1.-h;d=b*F
			if d<=0.:return 1.-a(-_G(p))
			e=s(m,1e2/d)
			for c in _R(e):B+=p[c]*a(-m[c]*d)
			return 1.-a(-B)
		B=n[0]
		for _ in _R(100):
			c=G(B)
			if abs(c-B)<1e-10:n[0]=c;return c
			d=G(c)
			if abs(d-c)<1e-10:n[0]=d;return d
			f=d-2.*c+B
			if abs(f)>1e-18:
				e=B-(c-B)*(c-B)/f
				if 0.<=e<=1.:B=e;continue
			B=d
		n[0]=B;return B
	def K(g):
		c=S(g);d=g*(1.-c);h=s(m,1e2/d)if d>0. else t;e=o-q[h]
		for f in _R(h):b=m[f]*d;e+=r[f]*(1.-(1.+b)*a(-b))
		return c,d-e
	T,X=K(i);L,G=.001,1.;c=e.HN
	for _ in _R(24):
		H=.5*(L+G)
		if K(H)[1]<=c:L=H
		else:G=H
	if k==68. and j==68.25:assert .0027<G<.0031
	elif k==67.5 and j==67.75:assert .0032<G<.0036
	return _D(h=T,exc_crit=G,stalls=X<=c)
def F5(d,e,a):
	K=d*cW(a)/e;M=N=0.;L=120
	for R in _R(L):
		B=(R+.5)/L;O=5.*B**4/L;G=cW(_F(0.,1.-B*B));N+=O*(32./35.)*G**7;P=0.
		for S in _R(4):
			H=-G-S/4.*K
			while H<G:
				I=_F(-G,H);J=_O(G,H+K)
				if J>I:Q=0. if I<=0.<=J else _O(abs(I),abs(J));P+=(J-I)*_F(0.,1.-B*B-Q*Q)**3
				H+=K
		M+=O*(P/4.)
	return M/N
W22_CLAT_415=4.3990;W22_CLAT_410=4.3830;W22_CLAT_39=4.3310;dw=4.4069;dv=4.4276;dx=4.4159;dy=4.4445
def N2(f,h,i,e,d):
	if not h:return H7,H7
	if i and e and d:
		if W25_CLAT_STACK_ON and W23_CLAT_VAR_RED_ON:a=W25_CLAT_415 if f>=41.25 else W25_CLAT_410 if f>=40.5 else W25_CLAT_39
		elif W23_CLAT_VAR_RED_ON:a=W23_CLAT_415 if f>=41.25 else W23_CLAT_410 if f>=40.5 else W23_CLAT_39
		else:a=W22_CLAT_415 if f>=41.25 else W22_CLAT_410 if f>=40.5 else W22_CLAT_39
		return a+dA['clat_delta'],W22_PT16_IR
	m={(HE,Fs,Fs):(dw,W22_PT16_IR),(Fs,HE,Fs):(dv,W22_PT16_IR),(Fs,Fs,HE):(dx,du),(Fs,HE,HE):(dy,KT),(HE,HE,HE):(H7,H7)};assert(i,e,d)in m;return m[i,e,d]
def MF(h,M,a,b,c,d,e,f,g):return h.main(w14_hires=a,w15_2z=b,w17_16t=c,w17_sz4d=d,w19_polx2b=e,w20_pp3i=f,w22_dead_a=g,w22_crt14=_A(M.W22_CRT14_PRIV_ON),w24_mask64=W24_K3B_MASK64_ON,w24_d5=_z0,w25_k2=_A(W25_K2_CRT14_ON and M.W22_CRT14_PRIV_ON),w25_k3=W25_K3_PACK14_ON,w25_k4=W25_K4_ROOTNTT_ON,w25_lut15=W25_CLAT_STACK_ON,w27_slab8d=0,w29_ell4d=0),Fs,Fs
W22_G14_CRT=708.;FI=891.;Fz=_G((1<<30)+(q+(1<<30)-1)//(1<<30)for q in Hu);H8=Fz*128;GQ=144.*Fz;HG=61.692
def KJ(d):c=[[complex(r,i)for r,i in e]for e in d['EMB_ZK']];b=[[abs(_G(d['UMATS'][k][i][0]*c[s][i]for i in _H(6)))**2 for s in _H(3)]for k in _H(6)];a=_C(_C(b[k][s]-1. for s in _H(3))for k in _H(6));return a,_C(_F(m)for m in a)
Hi=Ha=H7
def dB(r):
	global Hi,Ha
	if r is Hi:return Ha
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
	W=_T(_T(m[0]*w[0]+m[1]*w[1]+m[2]*w[2]for m in r)for w in((1.,0.,0.),(0.,1.,0.),(0.,0.,1.),(1./3.,1./3.,1./3.),(.5,.5,0.),(.5,0.,.5),(0.,.5,.5)));Hi=r;Ha=(_T(q),W)+r;return Ha
def Kv(J,H,Q,N,eps=d8,x=H7):
	b=H+eps;k,n,l,m,h,j=J;a=-eps
	if k>=a and n>=a and l>=a and m>=a and h>=a and j>=a:return Fs
	if k+N[0]*b<a or n+N[1]*b<a or l+N[2]*b<a or m+N[3]*b<a or h+N[4]*b<a or j+N[5]*b<a:return HE
	G,K,r,u,p,q,s,o=dB(Q)if x is H7 else x
	for g in K:
		if k+g[0]*b>=a and n+g[1]*b>=a and l+g[2]*b>=a and m+g[3]*b>=a and h+g[4]*b>=a and j+g[5]*b>=a:return Fs
	t=(0.,0.,0.,b,k+eps,n+eps,l+eps,m+eps,h+eps,j+eps);f=a-dZ;E=b+dZ
	for i,L,M,F,y,C,P,B,I,O,z,A in G:
		w,v,D=t[i],t[L],t[M];e=F*w+y*v+C*D
		if e<-dZ:continue
		d=P*w+B*v+I*D
		if d<-dZ:continue
		c=O*w+z*v+A*D
		if c<-dZ or e+d+c>E:continue
		if r[0]*e+r[1]*d+r[2]*c+k>=f and u[0]*e+u[1]*d+u[2]*c+n>=f and p[0]*e+p[1]*d+p[2]*c+l>=f and q[0]*e+q[1]*d+q[2]*c+m>=f and s[0]*e+s[1]*d+s[2]*c+h>=f and o[0]*e+o[1]*d+o[2]*c+j>=f:return Fs
	return HE
cX={}
def Fv(e,c=150000,d=200000,a1=10000,seed=20261224):
	b=(c,d,a1,seed)
	if b in cX:a=_D(cX[b]);a[el]=_A(W22_DEAD_A_FRAC<=a['f_dead_a_lo']and W22_DEAD_VOL_FRAC<=a['f_dead_vol_lo']);a['ok']=_A(a[el]and a['live_fn']==0 and a['primal_mc_fail']==0 and a['eig_err']<1e-6);return a
	a=_q1(eG).w56_fv(_q1(__name__),e,c,d,a1,seed);cX[b]=_D(a);return a
def Fx(N):return _D(ok=_A(_U in(_q1('pathlib').Path(N).with_name(_V)).read_text(encoding=_d)and W22_G14_CRT>=707.7 and FI>=890.4),superseded_by=_U,cap_ls64=W22_G14_CRT,cap_nols64=FI)
def dD(s):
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
def df(G,L,_I,_i,_H=H7,H=H7):
	import random,stor_bound as SB;d=(1<<32)-1;j=(1<<64)-1;U=lambda v:(v&j)-((1<<64)if(v&j)>=(1<<63)else 0);m=_B(2<<20);f=random.Random(20261224);aw=f.randrange;w,E,O,_r,_q,PK=fF,fH,aM,fL,aN,bd;b=lambda a,v:m.__setitem__(slice(a,a+8),(v&j).to_bytes(8,_b));_Q=lambda a,v:m.__setitem__(slice(a,a+4),(v&d).to_bytes(4,_b));_A,Z,u,_d,B,A=[aw(1<<32)for _ in _R(6)];_C,_D,_m,_p=(Z-_d)&d,(u-B)&d,(u-A)&d,(u-B-A)&d
	for n,v in((0,_A),(8,Z),(12,u),(16,_C),(20,_D),(24,_m),(28,_p)):_Q(w+n,v)
	_e=[(aw(1<<40),aw(1<<40))for _ in _R(8)]
	for r,(_K,_M)in _E(_e):b(w+64+16*r,_K);b(w+72+16*r,_M)
	_x,_y,_o,a1,_l,_n=1193046,7903932,4369,8738,13107,17476
	for n,v in((192,_q),(200,_x),(208,_y),(216,_d),(224,B),(232,A),(240,_o),(248,a1),(256,_l),(264,_n)):b(w+n,v)
	for Y in _R(8):b(O+16*Y,_r);b(O+16*Y+8,O);b(_r+8*Y,_i*4)
	for I in _R(aM):_a=PK+64*I;b(_a,_i*4);b(_a+8,I);b(_q+8*I,_a)
	_g=[];T=[];_f=[0]*8;_W=8 if H else 4
	if H:
		s=aw(1<<25,1<<26);p=[aw(-(1<<23),1<<23)for _ in _R(5)]
		for n,v in _E((s,*p)):b(fI+8*n,v)
		for g in _R(8):
			h=(g-3)*17+5;_F=aw(1<<24,1<<25)if h>=0 else-aw(1<<24,1<<25);k=-100 if g==6 else((1<<37)+aw(1<<35));J=[aw(1<<35)for _ in _R(3)];_k=[aw(1<<40)for _ in _R(2)]
			for n,v in _E((h,_F,k,*J,*_k)):b(bg+64*g+8*n,v)
			_G=h*s+_F;_g.append((k,h*_G,h*s+_G+s,2*s,(J[0]-h*p[0])&j,(J[1]-h*p[1])&j,(J[2]-h*p[2])&j,(_k[0]+h*p[3])&j,(_k[1]+h*p[4])&j))
		for g in _R(8,32):m[bg+64*g:bg+64*(g+1)]=m[bg+64*(g&7):bg+64*((g&7)+1)]
	else:
		for g in _R(4):
			_J=E+g*88;k=(1<<37)+aw(1<<36);M=aw(1<<35);t=aw(1<<29,1<<30);F=aw(1<<28,1<<29);i,S,y=[aw(1<<35)for _ in _R(3)];Q,R=aw(1<<40),aw(1<<40)
			for n,v in((8,k),(16,M),(24,t),(32,F),(40,i),(48,S),(56,y),(64,Q),(72,R),(80,O)):b(_J+n,v)
			_g.append((k,M,t,F,i,S,y,Q,R))
	for k,M,t,F,i,S,y,Q,R in _g:
		if k<0:continue
		x=k-M
		if x<0:continue
		P=U(i)>>32;_v=(S-_d*P)&j;X=U(_v)>>32;_u=(y-B*P-A*X)&j;_w=U(_u)>>32;a=(Q+P*_l+X*_o+_w*_x)&j;z=(R+P*_n+X*a1+_w*_y)&j;K,C,N=i&d,_v&d,_u&d;_t=lambda a,b,c,d:((a>>32)<<8)|((d>>30)<<6)|((c>>29)<<3)|(b>>29);T.append((_t(x,K,C,N),a,z))
		while Fs:
			x-=t
			if x<0:break
			t+=F;c=K+_A;W=c>>32;K=c&d;c=C+(_C if W else Z);V=c>>32;C=c&d;c=N+((_p if V else _D)if W else(_m if V else u));_P=c>>32;N=c&d;r=(W<<2)|(V<<1)|_P;_f[r]+=1;a=(a+_e[r][0])&j;z=(z+_e[r][1])&j;T.append((_t(x,K,C,N),a,z))
	_h=_L(_f);_z={};_s=0
	for _V,_c in _E(_I):
		if H:
			_j,_U=H[_V];cs={a:0xBEEF000000000000|a for a in _R(19,29)};e0=SB.Em(G,m,ps=4,r0=at)
			for _X,_Y in cs.items():e0.x[_X]=_Y
			e0.x[0],e0.x[1],e0.x[2],e0.x[3],e0.x[30],e0.x[31]=fI,bg,aM,32,at,aP;_S=e0.run(pc=L[_j]);l=SB.Em(G,m,ps=4,r0=at);l.x[0],l.x[1],l.x[2],l.x[3],l.x[30],l.x[31]=fI,bg,E,8,at,aP;l.run(pc=L[_j]);o=SB.Em(G,m,ps=4,r0=at);o.x[0],o.x[1],o.x[2],o.x[3],o.x[30],o.x[31]=fI,bg,E,0,at,aP;_T=o.run(pc=L[_j]);_h&=(_S/32.*fG<=_U and _T==2 and e0.x[31]==aP and _L(e0.x[a]==b for a,b in cs.items()))
		D=[];q=SB.Em(G,m,ps=4,r0=at);q.x[0],q.x[1],q.x[2],q.x[30],q.x[31]=w,E,_W,at,aP;_O=_z if _c==_H else H7;q.run(pc=0 if _c is H7 else L[_c],hook={_i:lambda e:(D.append(((e.x[9]-PK)//64,e.x[24],e.x[25])),H7)[1]},tally=_O);_h&=(D==T);_s=_N(D)
	return _h,_s,_f,_z
def Fi(o):import re,stor_bound as SB;N=SB._e(open(o,encoding=_d).read());b=_P(i for i,l in _E(N)if l=='w22_dl3_fast_8k:');h=_P(i for i in _R(b+1,_N(N))if N[i]==en)+1;g=lambda l:re.sub(r'#\(([^)]+)\)',lambda m:'#'+str(dD(m.group(1))),l.replace(r'\()',''));n,a=SB._c([g(l)for l in N[b:h]if l.endswith(':')or not l.startswith('.')]+['dummy_stub:',eP]);d,e,f,k=df(n,a,(H7,),a['dummy_stub'],H7);j=_G(c for b,c in k.items()if a['.L_w22_dl3_fast_8k_mp']<=b<a['.L_w22_dl3_fast_8k_t'])/_F(1,e-4);return _D(ok=d,dl3_nodes=e,dl3_eq=d,dl3_dyn_raw=_z(j,3),dl3_h8=f)
W25_K2_CRT14_ON=Fs;W25_K3_PACK14_ON=Fs;W25_K4_ROOTNTT_ON=Fs;W25_AX1A_B1MERGE_ON=Fs;W25_CLAT_STACK_ON=Fs;W28_B2_ON=Fs;W26_CRT_ON=Fs;W29_PKT7D_ON=Fs;W29_SLAB16_ON=Fs;W33_LATB2_ON=Fs;dn=447.90;ds=567.60;dl=14.52;dr=17.67;d6=63050963237906432;dc=144.*d6;db=24.*14.*(1<<47);dq=5.06e18;HT=20.2828;Gl=23.6218;HT_W9=21.0368;Gl_W9=24.1868;M5=17.6300;KV=19.7300;W33_EX_MID=1.70;K3L=20.2828;K3N=23.6218;NC=18.9945;Me=22.1445;Mq=17.3250;HX=17.9445;H4=20.0445;HR=16.2750;dG=.2500;dH=1.6038;W25_CLAT_415=4.44367;W25_CLAT_410=4.4276;W25_CLAT_39=4.36699;d4={5:103.0,6:129.3,7:144.65,8:187.0,9:228.8,10:275.2};dz={5:130.3,6:159.8,7:191.2,8:229.1,9:283.7,10:319.3};d5={5:130.3,6:160.8,7:191.2,8:222.7};Hw={5:157.6,6:191.3,7:224.8,8:266.9};d3={128:5.05,192:5.29,256:9.451};dE={128:6.31,192:7.10,256:11.46};W32_CRT_PREPROC=1.40e17
def K7(G,b):return(_O(b,dz[G])if W23_NOLS64_MODE else d4[G])if G in d4 else b
def NH(G,b):return(_O(b,Hw[G])if W23_NOLS64_MODE else d5[G])if G in d5 else b
def IE(a,b):return(_O(b,dE[a])if W23_NOLS64_MODE else d3[a])if a in d3 else b
Ib={f'w5_polx_{s}_{n}_{m}':v for m,a in((ei,(2,3,4,5,6,6,6,8,10)),(_s,(5,9,13,17,21,15,18,26,34)))for s in('p','n')for n,v in zip(('t7e','t10e','t14e','t17e','t21e','t10d','t13d','t20d','t27d'),a)}
def Hl():return(W22_G14_CRT,W23_NOLS64_MODE,W44_LA_Z6_ON,W44_PT16_ON,W44_LLL12_PASS4_ON,W44_SRT_LEAF_ON,W44_CLAT_EB32_ON,W44_MR_CRT_ON,W44_UNFOLD_ON,W44_COF_NTT_ON,W46C_C1_68_ON,W46C_PHYS_RA_ON,W49_C1_E291_ON,W49_SLAB_505_ON,W49_PT16_BIN25_ON,W49_CLAT_B14_ON,W51_LA_Z6_ON,W51_DL3_PRO_ON,W51_PT16_FD_ON,W51_CAP_SLACK_ON,W51_SLAB_KNAP_ON,W51_CLAT_OPT_ON,W53_CRT_LS64_ON,W53_PACK_LS64_ON,W53_COF_NTT_ON,W53_BOOT_G9_ON,W55_COF_R64_MID158_ON,W55_FB_ROOTS_OPT_ON,W55_LAT_DEEP255_ON,W55_LAT_NEYMAN_ON,W57_LLL12_OPT_ON,W59_LLL12_LN_OPT_ON,W59_LA_OPT_ON,W59_COF_CRT9_D5_ON,W59_SPLIT_CUT_ON)
def Mu(on):return(ds if W23_NOLS64_MODE else dn)if on else H7
def Mf(a):return(dc+db+dq+W32_CRT_PREPROC)if a else 0.
W23_COF_GAP_MR_ON=Fs;W23_CLAT_VAR_RED_ON=Fs;W23_POOL_MARGIN_ON=Fs;W23_NOLS64_MODE=HE;_z0=Fs;W24_K3A_SCANZERO_ON=Fs;W24_K3B_MASK64_ON=Fs;W24_K1A_SNAP_PACK8_ON=Fs;W24_K1B_UNFOLD_PACK8_ON=Fs;da=2437.5;d9=2289.5;W24_SZ_LT=.1826;_z1=.2660;W24_L1_64=.6697;do=2.1329;dt=3.3305;dp=1.7045;dm=1.6830;cU=_D(cof_d4_scale=1.,cof_d5_scale=1.,sz_lt=H7,b15_a3=H7);dA=_D(clat_delta=0.,clat_nols64_delta=0.,clat_nolse_delta=0.);_z2=.00016;dj=11700.;dk=29200.;dd=16.;W23_CLAT_415=4.3675;W23_CLAT_410=4.3530;W23_CLAT_39=4.2990
def NI(a):return _z2
def NA(a,d,e):return(dt if W23_NOLS64_MODE else do)if a else e
def Mv(v):return W24_L1_64
def _ed(a,fb):return(_z1 if W23_NOLS64_MODE else W24_SZ_LT)if a else fb
def MY(a,fb):return dp if a else fb
def _ee(a,fb):return dm if a else fb
def w24_d5(v,a,L,b):return(v-(d9 if W23_NOLS64_MODE else da))*cU['cof_d5_scale']if(_z0 and a==8 and L==8 and b==472)else v*cU['cof_d4_scale']if(a==7 and L==7)else v
cZ={}
def N7(t,v,z,y,w,B):
	C=math.log
	if w<=0.:return 0.
	if not W23_COF_GAP_MR_ON:return _O(1.,2.*B.Oh(t,v,y,512))*w
	i=(t,v,z,y)
	if i not in cZ:
		A,a,_,b,_,d,_,f,_=B.LR(45.,512);V=t/v;I=Ht(V*A);J=_N(b)
		def tm(k):return a*f[J-I+k]*d[k]if k<I else 0.
		e,g=Ht(2.*A),b_((2.*z/v)*A);h,c=Ht(3.*A),b_((y/v)*A);o=b[I]+_G(tm(k)for k in _R(A,c));j=_G(tm(k)for k in _R(e,g));l=_G(tm(k)for k in _R(h,c))
		def cfu(u):
			if u<=2.:return 0.
			if u<=3.:x=C(u-1.);return x/(1.+x)
			x=C(u-1.)+_F(0.,(u-3.)*C(_F(1.,u-2.))*.5);return x/(1.+x)
		s=_G(tm(k)*cfu((k+1)/A)for k in _R(e,g));r=_G(tm(k)*cfu((k+1)/A)for k in _R(h,c));cZ[i]=(_O(1.,2.*o),_O(1.,2.*j),_O(1.,2.*l),_O(1.,2.*(s+r)))
	q,p,m,n=cZ[i];return q*dd+p*dj+m*dk+n*w
def dg(v):global _z0;_z0=v
Hv={}
def Fl(_p,aa):
	import hashlib,random,re,stor_bound as SB;from pathlib import Path;bx=(Path(_p)/'kernels_w23.s').read_text(encoding=_d);by=(Path(_p)/_V).read_text(encoding=_d);_u=(Path(_p)/eH).read_text(encoding=_d);an=_z8((bx+by+_u).encode(_d)).hexdigest()[:16]
	if an in Hv:return _D(Hv[an])
	c0=at;f=(1<<64)-1;dI=(1<<32)-1;F=random.Random(20261225);fT=F.randrange;C=lambda v:v.to_bytes(8,_b);G8=lambda m,o:_I.from_bytes(m[o:o+8],_b)
	def _st(s):a='\n'.join(l.split('//',1)[0]for l in s.splitlines());c=re.findall(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',a);return(not re.search(r'\b[xw]18\b',a),not re.search(r'\badrp\b|\bgot\b',a,re.I),not re.search(r'\b[vqdszh]\d+\b',a),_A(not c or _L(not(_I(d)<=_I(b)<=_I(d)+7)and _I(d)%2==0 and _I(d)<=22 for d,b in c)))
	S,a0=_st(bx),_st(by);cy,cw,c1,cq=_L(x for x in(S[0],a0[0])),_L(x for x in(S[1],a0[1])),_L(x for x in(S[2],a0[2])),_L(x for x in(S[3],a0[3]))
	def _cmp(s):a=SB._e(s);return a,*SB._c([l.replace(r'\()','')for l in a if l.endswith(':')or not l.startswith('.')]+['w5_dummy_stub:',eP,'w5_ret_end:',en,'w5_dag_next:',en])
	ge,P,L=_cmp(bx);es,P7,L7=_cmp(by)
	def _rn(d,m,pc,e,f=524288,g=H7):
		a=SB.Em(d,m,ps=4,r0=c0)
		for b,c in _E(e):a.x[b]=c
		a.x[30],a.x[31]=c0,f;return a.run(pc=pc,tally=g),a
	fk=[(1,0),((1<<64)-1,0),(1<<66,0),((1<<66)+1,1),(1<<123,1),((1<<123)+1,2),(1<<132,2),((1<<132)+1,1),((1<<184)-1,1),(1<<184,3),(1<<202,3),((1<<202)+1,1)];bt=Fs;au=0
	for v,e in fk:eJ,G=_rn(P,{},L['_w23_cof_gap_filter_asm'],[(v>>(64*k))&f for k in _R(4)]);bt&=(G.x[0]==e);au=_F(au,eJ)
	def np_(x):
		x|=1
		while not aa.LE(x):x+=2
		return x
	ak=[np_((1<<62)+fT(1<<61))for _ in _R(4)];_n=[np_((1<<63)+fT(1<<62))for _ in _R(6)]
	def _mr(l,b,g):
		c=Fs;a=0
		for e,h in l:d={fF+8*k:(e>>(64*k))&f for k in _R(b)};i,j=_rn(P,d,L[g],(fF,4224));c&=(j.x[0]==h and _G(d.get(4288+8*k,0)<<(64*k)for k in _R(b))==((1<<(64*b))%e));a=_F(a,i)
		return c,a
	dx,c8=_mr([((1<<132)-1,0),(np_((1<<132)-1000),1),(np_((1<<125)+fT(1<<124)),1),(ak[0]*ak[1],0),(ak[2]*ak[3],0)],3,'_w23_mr3_base2_asm');dz,c7=_mr([((1<<202)-1,0),(np_((1<<202)-1000),1),(np_((1<<188)+fT(1<<187)),1),(_n[0]*_n[1]*_n[2],0),(_n[3]*_n[4]*_n[5],0)],4,'_w23_mr4_base2_asm')
	def _gs(p):
		if p<5 or(p&7)not in(1,3):return HE
		a=aa._Q([0,1,0,0,0,0],p,p);a[1]=(a[1]-1)%p;c=aa._f if not any(a)else aa.K6(a,aa._f,p)
		if _N(c)<=1:return HE
		for f in aa._0(c,p):
			b=0
			for e in reversed(aa._l):b=(b*f+e)%p
			d=-(((aa._g+1)%p)*b+2)%p
			if d and _M(d,(p-1)>>1,p)==1:return Fs
		return HE
	u=[]
	for ef in reversed(aa._j(1<<19)):
		if _gs(ef):
			u.append(ef)
			if _N(u)==69:break
	u.reverse();cj=_G(cv(a)for a in u);a9=aa.K4(0,19,aa.JV);ct=b_((a9-cj)/64.);mm=_B(bc);bw,_W,a5,bL=fF,fH,aM,bF
	for y in _R(23):
		cz,cA,cB=u[3*y:3*y+3];bl=cz*cA*cB;mm[_W+64*y:_W+64*y+8]=C(bl)
		for k in _R(1,8):mm[_W+64*y+8*k:_W+64*y+8*k+8]=C(_M(2,64*k,bl))
		for k,fp in _E(((1<<120)//bl,cz,0,cA,0,cB,0,0)):mm[a5+64*y+8*k:a5+64*y+8*k+8]=C(fp)
	ft=[0,1,(1<<472)-1,u[0],u[-1],u[0]*u[33]*u[-1]]+[fT(1<<472)for _ in _R(4)]+[(fT(1<<430)|1)*u[5]*u[41]];ab=Fs;ba=[]
	for xv in ft:
		xv&=(1<<472)-1
		for k in _R(8):mm[bw+8*k:bw+8*k+8]=C((xv>>(64*k))&f)
		z,G=_rn(P,mm,L['w23_d5_strip68_u472_asm'],(bw,_W,a5,23,bL),cR);a6=_J(G8(mm,bL+8*i)for i in _R(G.x[0]));_X=_J(a for a in u if xv%a==0);ab&=(a6==_X)
		if not _X:ba.append(z)
	bs=_G(ba)/_N(ba);e1=_z0;dg(HE);ck=aa.CY(a9,leaf=8,L=8,c_leaf=22e3,b_leaf=472);co=aa.CY(a9-cj,leaf=8,L=8,c_leaf=22e3,b_leaf=472);dg(e1);ab&=_A(ct<=1888 and da<=ck-co-bs*fG-2. and d9<=ck-co-(bs+141.)*fG-2.);ae=Fs;a2=0.;cS=0.;eK=bytes(i&127 for i in _R(256))
	for aZ,nl in(('w27_scanzero_12x8_ls64_asm',0),('w27_scanzero_64l_nols64_asm',1)):
		for bm,be in((0,0),(1,1),(7,2),(8,1),(8,3),(9,1),(17,2),(2048 if not nl else 512,0)):
			mm=_B(bd);N=bm*64;_X=[];mm[fF:fF+N]=F.randbytes(N).translate(eK);fl=(7,)if be==3 else _J({0,7,63,N-64,N-8,N-1})if be==1 else _J(F.sample(_R(N),_O(8,N)))if be==2 else()
			for B in fl:
				if 0<=B<N:mm[fF+B]=128|fT(128);_X.append(12345+B)
			z,G=_rn(P7,mm,L7[aZ],(fF,bm,bv,12345),262128);a6=[_I.from_bytes(mm[bv+4*i:bv+4*i+4],_b)for i in _R(G.x[0])];ae&=(a6==_X and not any(mm[fF:fF+N]))
			if bm==(2048 if not nl else 512):
				if nl:cS=z/N
				else:a2=z/N
	ae&=_A(W24_SZ_LT>=a2*fG and _z1>=cS*fG);_S=Fs;aY=0.;bA={};br=0.
	for nw in(0,1,7,8,13,64,73,192):
		mm=_B(bc);aW,_f,aS,aT=fF,dY,bF,40960;K=[fT(1<<64)for _ in _R(nw)];bK=[fT(1<<64)for _ in _R(nw)]
		for i in _R(nw):mm[aW+8*i:aW+8*i+8]=C(K[i]);mm[_f+8*i:_f+8*i+8]=C(bK[i])
		z,G=_rn(P7,mm,L7['w25_b15_snap_2par_ls64_asm'],(aS,aW,aT,_f,nw),cR);bA[nw]=z;_S&=_L(G8(mm,aS+8*i)==K[i]and G8(mm,aS+8*(2*nw-1-i))==K[i]and G8(mm,aT+8*i)==bK[i]and G8(mm,aT+8*(2*nw-1-i))==bK[i]for i in _R(nw))
	for nw in(0,1,2,3,31,32,33,512):
		a8=_B(bc);K=[fT(1<<60)for _ in _R(nw)]
		for i,bi in _E(K):a8[fF+8*i:4104+8*i]=C(bi)
		eT,_=_rn(P,a8,L['w28_b15_snap_pack8_nols64_asm'],(bF,fF,nw),cR);_S&=_L(G8(a8,bF+8*i)==K[i]and G8(a8,bF+8*(2*nw-1-i))==K[i]for i in _R(nw))
		if nw==512:br=2.*eT/nw
	aY=(bA[192]-bA[64])/128.;_S&=_A(do>=aY*fG and dt>=_z(br*fG,4));fD,cs,cL=_q1(eG).w52_b15_unfold_emu(SB,P7,L7,F,C,G8,c0);cJ=_A(fD and dp>=cs and dm>=cL);ao=Fs;bf=0
	for bN,S,a0 in((0,fF,fF),(1,fF,fF),(9,fF,fF),(fI,fF,fF),(135,-fF,fH)):
		mm=_B(bd);ag,fs=fF,98304
		for eL in _R(aN,bv,53):mm[eL]=fT(256)
		_o=_B(mm);cW=35
		for _2 in _R(bN):
			bn=fs+fT(fF);mm[ag+8*_2:ag+8*_2+8]=C(bn)
			for cE in(0,S,S+a0):_o[bn+cE]=(_o[bn+cE]+cW)&255
		fu,G=_rn(P7,mm,L7['_w26_b15_apply_c3_fused_ls64_asm'],(ag,ag+8*bN,cW,S&f,a0&f),262128);ao&=(G.x[31]==262128 and mm[aN:bv]==_o[aN:bv])
		if bN==fI:bf=fu
	ao&=_A(aa.W15_B15_APP_C3>=(bf/3072.)*fG);T=SB.main();dy=_A(W24_L1_64>=.6696 and T['ok']and T[_r]<64. and T['emitter_log2']<64. and T[_v]<64. and T[_i]<100.);H=_C(a*3*(1<<51)+1 for a in(25,45,55,62,68,73,103,127,132,139,145,153,158,187));assert _L(aa.LE(q)for q in H)and tuple(H)==tuple(globals()['di']);a7=1
	for _w in H:a7*=_w
	aV=[a7//q for q in H];fj=[_M(aV[i],-1,H[i])for i in _R(14)];fh=[((1<<120)+q-1)//q for q in H];aU=a7-(a7>>50)-1;ac=[0,1,(1<<384)-1,aU,aU-1,a7//2]+[fT(aU+1)for _ in _R(8)];mc={};Y,_Q,_l,_m,dh=aN,bc,bv,bd,327680
	def _w14(a,c):
		for b in _R(14):mc[a+8*b]=(c>>(64*b))&f
		mc[a+112]=mc[a+120]=0
	for i in _R(14):mc[_l+8*i]=fh[i];_w14(_l+128+128*i,i*a7)
	bu=[(i<<60)+et if i<14 else(14<<60)+((i-14)<<48)for i in _R(17)]
	for i in _R(17):mc[_m+8*i]=bu[i]
	for j,_9 in _E(ac):
		bB=[]
		for i in _R(14):bh=((_9%H[i])*fj[i])%H[i];mc[_Q+(14*j+i)*8]=bh;cu=bh&((1<<52)-1);ff=bh>>52;bB.append(ff);_w14(bu[i]+(cu<<7),cu*aV[i])
		for g,(a_,cX)in _E(((0,(6,7,7,7,7)),(5,(7,8,8,8,8)),(10,(8,8,8,9)))):
			c2=0;cZ=0
			for f7,eU in _E(cX):cZ|=(bB[a_+f7]<<c2);c2+=eU
			_w14(bu[14+g]+(cZ<<7),_G((bB[a_+a]<<52)*aV[a_+a]for a in _R(_N(cX))))
	cT={};_rn(P7,mc,L7[_U],(Y,_N(ac),_Q,_l,_m),dh,cT);ed=L7[ep];ee=L7['.Lw32c14_t1'];af=_G(c for a,c in cT.items()if ed<=a<ee)/_N(ac);dv=_z(af*fG,2);eW=_G(mc.get(Y+8*a,0)<<(64*a)for a in _R(6*_N(ac)+8))==_G(a<<(384*j)for j,a in _E(ac));_rn(P7,mc,L7[_U],(Y+aM,8,_Q,_l,_m),dh);eR=_G(mc.get(Y+aM+8*a,0)<<(64*a)for a in _R(6*8+8))==_G(a<<(384*j)for j,a in _E(ac[:8]));cH=_A(eW and eR and af>=410. and dv<=dn and _z((af+114.)*fG,2)<=ds and SB.W25_K2_B==128*d6 and SB.W25_K2_B>=128*d6 and dc>=144.*d6 and T['crt14_node_log2']<64.);aR=[0,1,(1<<384)-1,(1<<55)-1,1<<55]+[fT(1<<384)for _ in _R(3)];E={};aX=[0x100000000000000+k*(1<<54)for k in _R(14)]
	for i in _R(14):E[_m+16*i]=H[i];E[_m+16*i+8]=(1<<64)//H[i];E[_l+8*i]=aX[i]
	for j,_9 in _E(aR):
		for d7 in _R(6):E[_Q+(6*j+d7)*8]=(_9>>(64*d7))&f
		for k in _R(7):
			ai=(_9>>(55+47*k))&((1<<47)-1);di,du=aX[k]+(ai<<6),aX[7+k]+(ai<<6)
			for i in _R(7):E[di+8*i]=(ai*_M(2,55+47*k,H[i]))%H[i];E[du+8*i]=(ai*_M(2,55+47*k,H[7+i]))%H[7+i]
			E[di+56]=E[du+56]=0
	cU={};_rn(P7,E,L7['w25_pack14_p51_priv47_u384_ls64_asm'],(Y,_Q,_N(aR),_l,_m),524288,cU);bI=L7[eo];e3=_P(a for a in _R(bI,_N(P7))if P7[a]==('b.ne',bI));ar=_G(c for a,c in cU.items()if bI<=a<=e3)/_N(aR);dw=_z((ar/14.)*fG,4);ce=_A(_L(0<=E.get(Y+(14*j+i)*8,-1)<2*H[i]and E.get(Y+(14*j+i)*8,-1)%H[i]==a%H[i]for j,a in _E(aR)for i in _R(14))and ar>=185. and dw<=dl and _z((ar/14.+3.)*fG,4)<=dr and SB._dl==14*64*(1<<47)and db>=24.*14.*(1<<47));_u=(Path(_p)/eH).read_text(encoding=_d);J=H[0];I=2
	while _M(I,(J-1)//2,J)==1 or _M(I,(J-1)//3,J)==1:I+=1
	def _nt(i,l=HE):
		e=_N(i);a=list(i);c=0
		for b in _R(1,e):
			f=e>>1
			while c&f:c^=f;f>>=1
			c^=f
			if b<c:a[b],a[c]=a[c],a[b]
		d=2
		while d<=e:
			h=_M(I,(J-1)//d,J);h=_M(h,J-2,J)if l else h
			for b in _R(0,e,d):
				k=1;j=d>>1
				for g in _R(j):m,o=a[b+g],(a[b+g+j]*k)%J;a[b+g],a[b+g+j]=(m+o)%J,(m-o)%J;k=(k*h)%J
			d<<=1
		return[(n*_M(e,J-2,J))%J for n in a]if l else a
	cM=[fT(1<<24)for _ in _R(28)]+[0]*36;cQ=_nt(cM);cP=_M(I,(J-1)//64,J);e7=_M(cP,J-2,J);e4=(J+1)//2;dA=Fs
	for _ in _R(4):
		bC=[fT(1<<24)for _ in _R(32)];e9,e8=_nt(bC),_nt([(bC[a]*_M(cP,a,J))%J for a in _R(32)]);cC=[(cQ[2*a]*e9[a])%J for a in _R(32)],[(cQ[2*a+1]*e8[a])%J for a in _R(32)];e5,e6=_nt(cC[0],Fs),_nt(cC[1],Fs);_o=[0]*64
		for _2 in _R(28):
			for _3 in _R(32):_o[_2+_3]+=cM[_2]*bC[_3]
		dA&=([((e5[a]-_M(e7,a,J)*e6[a])*e4)%J for a in _R(32)]==_o[32:64])
	cm,ch=b_(382*(1<<50)/64.),b_(472*(1<<8)/64.);cG=_A(dA and'_w10_4ary_zpad_dif2_ls64_asm'in _u and'_w10_4ary_oprun_dit2_ls64_asm'in _u and b_(aa.K4(0,HG,aa.Jd)/64.)<=cm and b_((aa.K4(0,19.,aa.JV)-1310.44)/64.)<=ch and dq>=aa.Ab(2*cm+64,1.,0.,.5,0.,0.,1.,0.)+aa.Ab(2*ch+64,1.,0.,.5,0.,0.,1.,0.)and SB.W25_K4_B==10*(3<<50)*8+10*2048*8);av=_A(aa.J1>=4.13 and _N(cY)==4 and _N(Hd)==4);bb,w=aa.Jc,.455
	for fd,(_,am,_,_,cf)in cl.items():
		av&=(.75*cf<=c_[fd]<cf)
		for U,D in((w,w),(.4549999,.4550001),(w,.4550001),(.1,.85),(w,.85),(0.,.85),(0.,w)):ca,dB,cb,dC=am/w,w/am,am/(bb-w),(bb-w)/am;av&=((0. if U<=0. else Ht(U*ca)*dB if U<w else w+Ht((U-w)*cb)*dC)<=U+1e-12 and(w if D==w else _O(w,b_(D*ca)*dB)if D<w else _O(bb,w+b_((D-w)*cb)*dC))>=D-1e-12)
	bM=(ei,_s);bo=_L(f'w5_dl3_{t}_{s}'in L and f'.L_w5_dl3_{t}_{s}_p'in L and f'.L_w5_dl3_{t}_{s}_u'in L for t in'666_11 655_11 555_11 554_11 554_10 544_11 544_10 444_11 444_10 444_9 444_8 443_10 443_8 433_10 433_8 333_10 333_9 333_8 333_7 332_8 332_7 322_8 322_7 222_7 8k'.split()for s in bM)
	def _dc(s):a=f'.L_w5_dl3_8k_{s}_';c=L[a+'001']-(L[a+'m']+9);f=L[a+'01']-L[a+'001'];g=L[a+'011']-L[a+'01']-2;h=L[a+'1']-L[a+'011'];i=L[a+'101']-L[a+'1']-4;j=L[a+'11']-L[a+'101'];k=L[a+'111']-L[a+'11']-2;b=L[a+'t']-L[a+'111'];d=L[a+'m']-L[a+'p'];e=7+(L[a+'111']-L[a+'11']-b);return b_(((.955*((54+2*e+c+f+g+h+i+j+k+b)/8.)+.045*d)*fG)*1e4)/1e4
	cF,dN=_dc(ei),_dc(_s);bo&=_A(20.2827<=cF<=HT and 23.6217<=dN<=Gl and cF<=K3L and dN<=K3N and M5>=17.6200 and KV>=19.7200 and df(P,L,('w5_dl3_8k_ls64','w5_dl3_8k_nols64','v4300_k3_s4_ls64','v4300_k3_s4_nols64',eM,eI),L[eN])[0]);c4=lambda v:(v&f)-((1<<64)if(v&f)>=(1<<63)else 0);_1='w28_upper_lut22_batch_';a3,ci=L[f'.L_{_1}ls64_s']-L[f'.L_{_1}ls64_m'],L[f'.L_{_1}nols64_s']-L[f'.L_{_1}nols64_m'];cd=_z((a3-.91)*fG,4);a1=_A(a3==18 and ci==20 and cd<=HX and _z((a3-2.5)*fG,4)<=HR and _z((ci-.91)*fG,4)<=H4);a4,fc=1200000<<26,1<<50;_c=((10,1<<36,1<<34,-(1<<33),1<<32,a4,(5<<32)+0x70000000,(5<<32)+0x70000800,1<<31,256,512,17,34),(20,1<<36,(1<<36)+(1<<33),-(1<<34),1<<32,a4,(3<<32)+0x40000000,(3<<32)+0x40000800,1<<30,768,fI,51,68),(30,(1<<38)-100,1<<32,-(1<<34),1<<33,a4,(7<<32)+536870912,(7<<32)+536872960,1<<31,1280,1536,85,102),(40,1<<37,1<<35,-(1<<34),1<<33,fc,(9<<32)+0x50000000,(9<<32)+0x50000800,1<<31,1792,2048,119,136));cr=[];bJ=set()
	for bp in _c:
		fr,_4,fg,e0,de,cg,e2,fe,ah,eY,eZ,dD,cD=bp;V,xv,aj,al,_T,_Y,_Z=_4-fg,fr,e2,fe,eY,eZ,e0;cI=(((_4+(1<<23))&(-(1<<38)&f))!=0)or(((_4*cg)>>64)>=(1<<22))
		if V<0:
			while V<0 and _Z<0:xv+=1;aj-=ah;al-=ah;_T=(_T+dD)&f;_Y=(_Y+cD)&f;V-=_Z;_Z+=de
			if V<0:continue
			cI=Fs
		while V>=0:
			c3=_4 if(cI and V>_4)else V;y=(c3*cg)>>64
			if y>=(1<<22):cp=y>>6;bJ.add(cp);_t=(fE((cp+1)<<52)+1)<<3
			else:bJ.add(y);_t=fE((y+1)<<52)+1
			U,D=c4((aj-_t)&f)>>32,c4((al+_t)&f)>>32
			if U<=D:cr.append((U&f,D&f,xv&f,c3&f,al&f,_T&f,_Y&f,aj&f))
			xv+=1;aj-=ah;al-=ah;_T=(_T+dD)&f;_Y=(_Y+cD)&f;V-=_Z;_Z+=de
	for s in bM:
		bE={et+8*a:fE((a+1)<<52)+1 for a in bJ}
		for fv,bp in _E(_c):
			for fm,bi in zip((8,16,24,32,40,48,56,64,80,88,96,104,112),bp):bE[fF+120*fv+fm]=bi&f
		_,cO=_rn(P,bE,L[_1+s],(fF,4,et,0x80000000),0x90000000);a1&=([_C(bE.get(0x80000000+64*k+8*j,0)for j in _R(8))for k in _R(cO.x[0])]==cr and cO.x[0]>=30)
	a1&=(abs((L['.L28d8']-L['.L28d64']-2)/256.-12.)<fU and dG>=.25)
	for cx in(0,1,7,8,25,2048,2055):
		_h=_B(bc);_g=_B(fF)
		for i in _R(cx):B=(i*37+11)&4095;_h[fF+8*i:4104+8*i]=C(aN+B);_g[B]=(_g[B]+19)&255
		_rn(P,_h,L['w28_e8_owner_drain_nols64'],(fF,cx,19),cR);a1&=(_h[aN:69632]==_g)
	n=a1
	for bH,aZ in(('f','w28_b15_build_batch_fwd_nols64'),('r','w28_b15_build_batch_rev_nols64')):
		for _0,M in((64,16),(19,11),(1,5)):
			mm={};bk,cN,bq=fF,aM,bc
			for W in _R(_0):
				_j=cN+W*256;mm[bk+8*W]=_j if bH=='f'else _j+8*M
				for _q in _R(M):mm[_j+8*_q]=bq+(W*M+_q)*64
			G=SB.Em(P,mm,ps=4,r0=c0);G.x[0],G.x[1],G.x[2],G.x[3],G.x[30],G.x[31]=bk,_0,36864,M,c0,ey;cV=[0xCAFE000000000011+i*65537 for i in _R(11)]
			for i,eF in _E(cV):G.x[19+i]=eF
			z=G.run(pc=L[aZ]);n&=(G.x[31]==ey and _L(G.x[19+i]==a for i,a in _E(cV)))
			for W in _R(_0):
				_j=cN+W*256;n&=(mm[bk+8*W]==(_j+8*M if bH=='f'else _j))
				for _q in _R(M):bG=_q if bH=='f'else(M-1-_q);n&=(mm[_j+8*bG]==bq+(W*M+bG)*64+8 and mm[bq+(W*M+bG)*64]==36864+_q)
			if(_0,M)==(64,16):n&=(z/(_0*M)*fG<=GH)
	_h=_B(bc);_g=_B(fF)
	for i in _R(512):B=(i*29+7)&4095;_h[fF+8*i:4104+8*i]=C(aN+B);_g[B]=(_g[B]+13)&255
	z,_=_rn(P,_h,L['w28_s4_owner_drain_nols64'],(fF,512,13),cR);n&=(_h[aN:69632]==_g and z/512.*fG<=dH);Z=Fs;eh,el,ej,ek=1<<16,2<<16,3<<16,4<<16;aw=fT
	for G_,T_,un,f2,fR in((5,128,0,48,((0,1,2),(3,4))),(6,192,0,48,((0,1,2),(3,4,5))),(7,192,0,48,((0,1,2,3),(4,5,6))),(8,192,0,48,((0,1,2,3),(4,5,6,7))),(9,256,0,47,((0,1,2),(3,4,5),(6,7,8))),(10,256,0,47,((0,1,2),(3,4,5),(6,7,8,9))),(5,127,1,48,((0,1,2),(3,4))),(6,179,1,48,((0,1,2),(3,4,5))),(7,191,1,48,((0,1,2,3),(4,5,6))),(8,211,1,48,((0,1,2,3),(4,5,6,7)))):
		U_=f'_w32_crt{G_}_priv{f2}_{"unalign"if un else f"u{T_}"}_ls64_asm';Q_=aa.IN[:G_];Pp=math.prod(Q_);er=[Pp//q for q in Q_];iv_=[_M(er[i],-1,Q_[i])for i in _R(G_)];eu=[((1<<120)+q-1)//q for q in Q_];bD=Pp-(Pp>>50)-1;eq,nl=(64,8)if un or G_<=8 else(128,10);fS=[((Q_[i]-1)>>f2).bit_length()for i in _R(G_)]
		def _rc(c):
			m={};g=lambda ad,v:[m.__setitem__(ad+8*l,(v>>(64*l))&f)for l in _R(nl)]
			for a in _R(G_):m[ej+8*a]=eu[a];g(ej+128+eq*a,a*Pp);m[ek+8*a]=(1<<56)+a*(1<<50)
			for d in _R(_N(fR)):m[ek+8*(G_+d)]=(1<<58)+d*(1<<50)
			for j,r in _E(c):
				h=[]
				for a in _R(G_):b=(r%Q_[a]*iv_[a])%Q_[a];m[el+(G_*j+a)*8]=b;k=b&((1<<f2)-1);h.append(b>>f2);g(m[ek+8*a]+k*eq,k*er[a])
				for d,i in _E(fR):
					n=o=p=0
					for e in i:n|=h[e]<<o;o+=fS[e];p+=(h[e]<<f2)*er[e]
					g(m[ek+8*(G_+d)]+n*eq,p)
			q,s=_rn(P,m,L[U_],(eh,_N(c),el,ej,ek)+((T_,)if un else()));return _G(m.get(eh+8*l,0)<<(64*l)for l in _R((_N(c)*T_+512)//64+4 if un else(T_//64)*_N(c)+8))==_G(a<<(T_*j)for j,a in _E(c)),q
		c5=[0,1,bD,3680819461*er[0]%Pp,(1<<T_)-1]+[aw(bD+1)for _ in _R(3)];_f,_a=_rc(c5);bj,bz=_rc(c5+[aw(bD+1)for _ in _R(8)]);Z&=(_f and bj and(bz-_a)/8.*fG<=(d5[G_]if un else d4[G_]))
	for U_,T_,G_,fP in(('_w32_pack_priv45_u128_g5_ls64_asm',128,5,((58,45),(103,25))),('_w32_pack_priv45_u192_g8_ls64_asm',192,8,((57,45),(102,45),(147,45))),('_w32_pack_priv40_u256_g10_ls64_asm',256,10,((56,40),(96,40),(136,40),(176,40),(216,40)))):
		S2=T_//64;Q_=aa.IN[:G_]
		def _rp(b):
			a={}
			for e in _R(_N(fP)):
				a[ej+8*e]=(1<<56)+e*(1<<50)
				if G_>8:a[ej+40+8*e]=(1<<58)+e*(1<<50)
			for j,w in _E(b):
				for c in _R(S2):a[el+(S2*j+c)*8]=(w>>(64*c))&f
				for e,(h,m)in _E(fP):
					g=(w>>h)&((1<<m)-1);k=a[ej+8*e]+(g<<6)
					for i in _R(_O(8,G_)):a[k+8*i]=g*_M(2,h,Q_[i])%Q_[i]
					if G_>8:
						l=a[ej+40+8*e]+(g<<4)
						for i in _R(2):a[l+8*i]=g*_M(2,h,Q_[8+i])%Q_[8+i]
			d,_=_rn(P,a,L[U_],(eh,el,_N(b),ej));return _L(0<=a.get(eh+(G_*j+i)*8,-1)<2*S2*Q_[i]and a.get(eh+(G_*j+i)*8,-1)%Q_[i]==w%Q_[i]for j,w in _E(b)for i in _R(G_)),d
		cK=[0,1,(1<<T_)-1,(1<<fP[0][0])-1,1<<fP[0][0]]+[aw(1<<T_)for _ in _R(3)];_f,_a=_rp(cK);bj,bz=_rp(cK+[aw(1<<T_)for _ in _R(16)]);Z&=(_f and bj and(bz-_a)/(16.*G_)*fG<=d3[T_])
	for b4,bX,fJ in(('w32_b15_unfold_full8_ls64_asm',1,.8480),('w48_b15_unfold_hi_ls64_asm',1,W32_U_F8),('w32_b15_unfold_8tab_dir_asm',0,W32_U_8T)):
		for fq,_8,ax in((1009,512,0.),(101,73,.2),(257,131,.1)):
			_c=_B(d2);_a,b3,b2,sc=aM,fF,bv,bd;eg=251 if ax==0. else aw(1,fq//2+1);d8=aw(1,25);aI=0;em=[[[]for _ in _R(fq)]for _ in _R(8)]
			for t in _R(8):
				for j in _R(fq):
					if ax>0 and F.random()<ax:
						cn=F.choice((1,2,8));_3=[sc+aw(fF)for _ in _R(cn)];f9=aI
						for _w in _3:_c[b2+8*aI:b2+8*aI+8]=C(_w);aI+=1
						em[t][j]=_3;o=(_a+64*j+8*t)if bX else(_a+t*fH+8*j);_c[o:o+8]=C((f9<<16)|cn)
			if not bX:
				for t in _R(8):_c[b3+8*t:b3+8*t+8]=C(_a+t*fH)
			dK=aw(fq);aF=dK;bR=_B(fF)
			for _ in _R(_8):
				for t in _R(8):
					for _w in em[t][aF]:bR[_w-sc]=(bR[_w-sc]+d8)&255
				aF=(aF+eg)%fq
			b1,f4=_rn(P7,_c,L7[b4],(dK,eg,fq,_8,_a if bX else b3,b2,d8),393200);Z&=(f4.x[0]==aF and _c[sc:sc+fF]==bR)
			if ax==0.:Z&=(b1/(16.*_8)*fG<=fJ)
	eS=SB._e((Path(_p)/'kernels_w11_dmr.s').read_text(encoding=_d));i4=_P(i for i,l in _E(eS)if l=='_w20_strip2_asm:');b6,b5=SB._c([l.replace(r'\()','')for l in eS[i4:]if l.endswith(':')or not l.startswith('.')]);b0=0
	for i4 in _R(12):
		aH,ec=np_(aw(1<<200)),np_(aw(1<<200));O=aH*ec*(aw(1<<55)|1)
		while O.bit_length()>472 or O%2==0:O=aH*ec*(aw(1<<48)|1)
		_y=aw(1,O)
		if i4%2==0:_y=_y//aH*aH
		_8=(-pow(O&f,-1,1<<64))&f;gb=_y*_M(2,512,O)%O;fn={}
		for aG in _R(8):fn[fF+8*aG]=(O>>(64*aG))&f;fn[fH+8*aG]=(gb>>(64*aG))&f
		b1,_=_rn(b6,fn,b5['_w20_srt_leaf_472_asm'],(dY,fF,fH,_8));Z&=(_G(fn.get(dY+8*a,0)<<(64*a)for a in _R(8))==math.gcd(_M(_y,64,O),O));b0=_F(b0,b1)
	Z&=(b0*fG<=H2);Q=Fs;dR=L7.get('.Lqj',-1)*4;f6={};eQ=[]
	if dR<0:Q=HE
	else:
		for ap in es:
			ap=ap.replace(r'\()','')
			if ap.startswith('.long .Lq'):
				for fi in ap[6:].split(','):c6=fi.strip().split('-')[0];f6[dR+4*_N(eQ)]=((L7[c6]-L7['.Lqj'])*4)&dI;eQ.append(L7[c6]*4)
		Q&=(_N(eQ)==216 and _L(_rn(P7,f6,L7['w30_polx_7d_get_stub_ptr'],(a,))[1].x[0]==(eQ[a]if a<216 else 0)for a in list(_R(0,216,3))+[0,1,214,215,216,217,9999,1<<60]));dS=(('c6',(6,),11,13),('c5',(5,),10,12),('c41',(4,1),12,16),('c4',(4,),8,10),('c32',(3,2),12,16),('c31',(3,1),11,15),('c3',(3,),7,9),('c22',(2,2),10,14),('c211',(2,1,1),13,19),('c21',(2,1),9,13),('c2',(2,),5,7),('c13',(1,1,1),12,18),('c12',(1,1),8,12),('c11',(1,),4,6))
		for fK,bT,fM in((0,ei,3),(1,_s,6),(2,'v80',6)):
			for eX,b8 in(('p',1),('n',-1)):
				for f8,(dT,fq,fN,fO)in _E(dS):
					fV,fW,fX,fY=dS[(f8+5)%14];b7,cc=4325376,0x33AA000050000;mm={};bU=327680;fa={}
					for ay,(b4,f3)in _E(((f'w30_{eX}_{dT}d_{bT}',fq),(f'w30_{eX}_{fV}e_{bT}',fW))):
						_5=[L7[b4]*4]
						for bZ,d1 in _E(f3):
							ea=8*(1+ay*4+bZ);bk=(b7+b8*ea)&f;_t=4587520+256*(ay*4+bZ);mm[bk]=_t;_5.append(ea);_9b=[]
							for f5 in _R(d1):eb=8448+37*(ay*16+bZ*7+f5);_5.append(eb);_9b.append((cc+b8*eb)&f)
							fa[bk]=(_t+8*d1,_9b)
						while _N(_5)<8:_5.append(0)
						for aJ,gc in _E(_5):mm[bU+64*ay+8*aJ]=gc
					eB=SB.Em(P7,mm,ps=4,r0=c0)
					for aJ in _R(8):eB.x[aJ]=mm[bU+8*aJ]
					eB.x[9]=bU;ev={a:0xC0DE000000000000|(a<<16)|f8 for a in _R(10,31)};ev[21],ev[12],ev[13],ev[19],ev[26],ev[27],ev[24],ev[25],ev[29],ev[30]=8,16,24,32,40,48,b7,cc,c0,c0
					for ga,_y in ev.items():eB.x[ga]=_y
					eB.x[31]=aP;z=eB.run(pc=L7[f'w30_{eX}_{dT}d_{bT}']);fZ=(fO+fY)if fK==2 else(fN+fX);Q&=(z==fZ+fM+1 and eB.x[31]==aP and _L(eB.x[a]==b for a,b in ev.items())and _L(mm.get(bk)==_9p2 and[mm.get(_9p2-8*(_N(_9b)-k))for k in _R(_N(_9b))]==_9b for bk,(_9p2,_9b)in fa.items()))
		fb=_P(i for i,l in _E(eS)if l=='w22_dl3_fast_w9:');fy=_P(i for i in _R(fb+1,_N(eS))if eS[i]==en)+1;fz=lambda l:re.sub(r'#\(([^)]+)\)',lambda m:'#'+str(globals()['dD'](m.group(1))),l.replace(r'\()',''));ex,r=SB._c([fz(l)for l in eS[fb:fy]if l.endswith(':')or not l.startswith('.')]+[l.replace(r'\()','')for l in es if l.endswith(':')or not l.startswith('.')]+['w30_e:',eP]);ew=_B(2<<20);R=lambda a,v:ew.__setitem__(slice(a,a+8),(v&f).to_bytes(8,_b));gd=lambda a,v:ew.__setitem__(slice(a,a+4),(v&dI).to_bytes(4,_b));_6,dU,az,aA,eV,_7,eC=fF,fH,aM,aN,bd,1179648,1441792
		for k,v in((0,1<<28),(8,2<<28),(12,3<<28),(16,1<<28),(20,2<<28),(24,2<<28),(28,1<<28)):gd(_6+k,v)
		for h in _R(8):R(_6+64+16*h,64);R(_6+72+16*h,256);R(az+16*h,fL);R(az+16*h+8,az)
		R(_6+192,aA);ew[eV:eV+64*aM]=(C(r['w30_e']*4)+bytes(56))*aM;ew[aA:aA+8*aM]=b''.join(C(eV+64*i)for i in _R(aM));aK=eV+64*128;R(aA+8*(16<<8),aK)
		for i,v in _E((r['w30_p_c6d_ls64']*4,8,16,32,48,64,80,96)):R(aK+8*i,v)
		for i,v in _E((r['w30_p_c32e_ls64']*4,16,112,128,144,24,160,176)):R(aK+64+8*i,v)
		for i in(1,2,3):R(_7+8*i,eC+i*256)
		for k,v in((8,1<<36),(24,1<<37),(32,1<<28),(64,_7),(72,9437184),(80,az)):R(dU+k,v)
		_x=SB.Em(ex,ew,ps=4,r0=c0);_x.x[0],_x.x[1],_x.x[2],_x.x[30],_x.x[31]=_6,dU,1,c0,aP;_x.run(pc=r['w22_dl3_fast_w9']);dE=(.955*((r['.L33']-r['.L3m']+9+r['.L32']-r['.L33']+7+r['.L34']-r['.L32']+9+r['.L31']-r['.L34']+5+r['.L36']-r['.L31']+9+r['.L35']-r['.L36']+7+r['.L37']-r['.L35']+9+r['.L3t']-r['.L37'])/8.)+.045*(r['.L3m']-r['.L3p']))*fG;Q&=(21.0367<=dE<=HT_W9 and dE+3.15<=Gl_W9 and G8(ew,_7+8)==eC+304 and G8(ew,_7+16)==eC+536 and G8(ew,_7+24)==eC+784 and[G8(ew,eC+256+8*k)for k in _R(6)]==[9437200+16*k for k in _R(6)]and[G8(ew,eC+512+8*k)for k in _R(3)]==[9437296+16*k for k in _R(3)]and[G8(ew,eC+768+8*k)for k in _R(2)]==[9437344+16*k for k in _R(2)])
	_,aC,aD=_cmp((Path(_p)/'kernels_pt.s').read_text(encoding=_d));ez=_B(bd);bV=[fT(1<<37)for _ in _R(12)];bS=[fT(1<<37)for _ in _R(16)];bW=[(fF+k,fH+3*k)for k in _R(48)];f0=[[]for _ in _R(64)];_e=0
	for X in _R(12):
		ez[fF+8*X:4104+8*X]=X.to_bytes(4,_b)+(4).to_bytes(4,_b);ez[dY+8*X:12296+8*X]=C(bV[X])
		for _ in _R(4):
			_k=fT(16);ez[fH+2*_e:8194+2*_e]=_k.to_bytes(2,_b);ez[bF+16*_e:24592+16*_e]=C(bW[_e][0])+C(bW[_e][1])
			if bV[X]+bS[_k]<=(1<<38):f0[_O(63,(bV[X]+bS[_k])>>32)].append(bW[_e])
			_e+=1
	for _k in _R(16):ez[aM+8*_k:16392+8*_k]=C(bS[_k])
	fx,fA=_rn(aC,ez,aD['w30_pt16_cell_1pass_ls64_asm'],(fF,12,fH,dY,aM,fL,21504,6),258048);fB,fC=_rn(aC,ez,aD['w30_pt16_walk_pack_ls64_asm'],(fL,64,21504,bF,bg,40960),258048);f1=_G(_N(a)for a in f0);dV=[];dW=0;dX=[]
	for _H in f0:dW+=_N(_H);dV.append(dW);dX.extend(reversed(_H))
	Q&=(fA.x[0]==f1 and fC.x[0]==f1 and fx+fB<=1672 and[_I.from_bytes(ez[40960+4*k:40964+4*k],_b)for k in _R(64)]==dV and[(G8(ez,bg+16*k),G8(ez,32776+16*k))for k in _R(f1)]==dX)
	for _nc,bQ,fw,aq in((48,8,1<<34,0),(72,9,1<<34,0),(114,10,1<<34,0),(128,11,1<<34,0),(128,12,1<<34,0),(48,8,0,2),(72,9,0,2),(114,10,0,2),(128,11,0,2),(128,12,0,2),(1,11,3<<36,1),(1,12,3<<36,1),(1,12,1<<38,1)):
		_nb=1<<bQ;eO=_B(0x80000);eO[0x30000:0x30800]=b'\xff'*0x800;bP,dO,bO=(0,1<<46,0)if aq==2 else(1<<20,1<<40,fw);dZ=[[]for _ in _R(_nb)]
		for _K,aQ in _E((0x8000,0x10000,0x18000,0x20000,0x30000)):eO[0x40000+8*_K:0x40008+8*_K]=C(aQ)
		for A in _R(_nc):
			aE=(fE(fT(1<<38)<<18)<<13)*(1 if A&1 else-1)if aq==2 else(0 if aq else fT(-(1<<28),1<<28));aB=0xA000000000000000|(A*0x10001+1);eO[0x1000+8*A:0x1008+8*A]=C(aE&f);eO[0x4000+8*A:0x4008+8*A]=C(aB);dL=abs(aE);dM=bO if dL<=bP else bO+((((dL-bP)>>13)**2*dO)>>64)
			if dM<=(1<<38):dZ[_O(_nb-1,dM>>(38-bQ))].append(aB)
		aO,bY=_rn(aC,eO,aD['w49_pt16_fused_ls64_asm'],(0x1000,0x4000,_nc,bP,dO,bO,bQ,0x40000),0x7f000);fQ=_G(_N(a)for a in dZ);dQ=[];dJ=0;dP=[]
		for _H in dZ:dJ+=_N(_H);dQ.append(dJ);dP.extend(reversed(_H))
		Q&=(bY.x[0]==fQ and aO*fG<=W41_PT16_IR_C0*_nc+W41_PT16_K*_nb and(aq!=2 or _G(1 for a in dZ if a)*4>=3*_nc)and[_I.from_bytes(eO[0x10000+4*k:0x10004+4*k],_b)for k in _R(_nb)]==dQ and[G8(eO,0x8000+8*k)for k in _R(fQ)]==dP)
	eO=_B(0x80000);eO[0x30000:0x30400]=b'\xff'*0x400
	for _K,aQ in _E((0x8000,0x10000,0x18000,0x20000,0x30000)):eO[0x40000+8*_K:0x40008+8*_K]=C(aQ)
	for b9,eE,aL,eA,eD in(((0,0,0,0),(101,102,103,104),8,1<<41,(104,103,102,101)),((0,1<<40,1<<40,0),(201,202,203,204),8,1<<41,(204,201,203,202)),((0,0),(301,302),9,1<<41,(302,301)),((0,0,1<<36,1<<36),(401,402,403,404),12,1<<46,(402,401,404,403))):
		_nb=1<<aL;_nc=_N(b9)
		for A,(aE,aB)in _E(zip(b9,eE)):eO[0x1000+8*A:0x1008+8*A]=C(aE);eO[0x4000+8*A:0x4008+8*A]=C(aB)
		aO,bY=_rn(aC,eO,aD['w49_pt16_fused_ls64_asm'],(0x1000,0x4000,_nc,0,eA,0,aL,0x40000),0x7f000);Q&=(bY.x[0]==_nc and(aL<12 or aO*fG<=W41_PT16_IR_C0*_nc+W41_PT16_K*_nb)and _I.from_bytes(eO[0x10000+4*(_nb-1):0x10004+4*(_nb-1)],_b)==_nc and _C(G8(eO,0x8000+8*k)for k in _R(_nc))==eD)
	Q&=df(P,L,(eM,eI),L[eN],H7,(('w5220_h3_chord_setup_ls64_asm',M5),('w5220_h3_chord_setup_nols64_asm',KV)))[0];d0=_q1(eG).w56_srt_dl_emu(b6,b5,_u,_rn,H1,H0,aa.KZ,aa,SB);dF=_q1(eG).w52_cof_emu(_u,H,W32_Q14,W52_U_DI,W52_U_HI,W52_G3_DI,W52_G3_HI,W52_G9,W52_GA,W52_GB,W52_G5,W52_GC,W52_U64_LO,W52_U64_DI,W52_U64_HI,W58_L6_LO,W58_L6_DI,W58_L6_HI,W55_U64_MID158);fo=_A(cy and cw and c1 and cq and bt and au<=dd and dx and c8*fG<=dj and dz and c7*fG<=dk and _z2>=.00016 and ab and ae and _S and cJ and ao and dy and cH and ce and cG and av and bo and a1 and n and Z and Q and d0 and dF);c9=_D(ok=fo,sha16=an,no_x18=cy,no_adrp=cw,no_simd=c1,no_ls64_overlap=cq,gf_ok=bt,gf_max_ops=au,mr3_ok=dx,mr3_max_ops=c8,mr4_ok=dz,mr4_max_ops=c7,w24_d5_ok=ab,w24_d5_r=ct,w24_d5_raw=_z(bs,2),w24_sz_ok=ae,w24_sz_billed=_z(a2*fG,4),w24_snap_ok=_S,w24_snap_2x=_z(aY*fG,4),w24_snap_nols64=_z(br*fG,4),w24_u5_ok=cJ,w24_sz12_w=_z(cs,4),w24_sz3_w=_z(cL,4),w26_b1c3_ok=ao,w26_b1c3_billed=_z((bf/3072.)*fG,4),w24_m64_ok=dy,w24_score_node_log2=_z(T[_r],6),w24_f_node_log2=_z(T[_v],6),w24_machine_total_log2=_z(T[_i],6),w25_k2_ok=cH,w25_k2_raw=_z(af,2),w25_k2_billed=dv,w25_k3_ok=ce,w25_k3_raw=_z(ar,2),w25_k3_billed=dw,w25_k4_ok=cG,w25_ax1a_ok=av,w25_dl3_ok=bo,w25_a_dl3=cF,w25_up14_ok=a1,w25_u_up=cd,w25_pkt_ok=n,w26_crt_pack_ok=Z,w29_pkt7d_ok=Q,w32_cof612_ok=d0,w52_cof_ok=dF);Hv[an]=_D(c9);return c9
HC=39.5;H6=44.5;W27_CLAT_LO=3.11037;W27_CLAT_HI=4.61359;Fy=3.62901;H9=5.59957;Gb=5.32756;HD=7.75239;HM=(5,5,4,5,8);Gc=1.*(1<<sum(HM))*320.+64.*5e5;FL=1.*(1<<sum(HM))*400.+64.*5e5;Fu=225.;_Z9_Q=((4,(5,5,5,5,8)),)*2+((5,(5,4,4,4,4,8)),)+((5,(4,4,4,4,4,8)),)*2+((5,(4,4,4,4,4,7)),)*2+((5,(4,4,4,4,3,7)),)+((6,(4,4,3,3,3,3,6)),)+((6,(4,3,3,3,3,3,6)),)*2
W29_ELL4D_ON_P=Fs;W54_W43_T8_ON=Fs;W54_ELL4D_2S_ON=Fs;W54_HM27_SYNC_ON=Fs;W54_W30_HONEST_ON=Fs;W54_NC147_ON=Fs;W55_PT16_N6B_ON=Fs;W56_DEEPLLL_CLAT_ON=Fs;W56_PT16_N7_ON=Fs;W56_SLAB_R64_ON=Fs;W56_SRT_LEAF_ON=Fs;W56_LA_Z6_ON=Fs;W57_SLAB_T8_THREADED_ON=Fs;W57_SLAB_S8DL_ON=Fs;W57_CLAT_OPT_ON=Fs;W57_PT16_LA_ON=Fs;W57_NTT_T7_ON=Fs;W58_LLL12_OPT_ON=Fs;W58_NTT_LEAF64_ON=Fs;W58_SLAB_M8_6D26B_ON=Fs;W58_CLAT_B1315_S8_ON=Fs;W59_LLL12_PASS2_ON=Fs;W59_COF_NTT_ON=Fs;W59_SLAB_9SH_485_ON=Fs;W41_LA_Z6_ON=Fs;W41_PT16_ON=Fs;W41_LLL12_PASS3_ON=Fs;W41_SRT_LEAF_ON=Fs;W41_SLAB_29B_ON=Fs;W41_CLAT_EB25_ON=Fs;W41_MR_STRIP_ON=Fs;W44_LA_Z6_ON=Fs;W44_PT16_ON=Fs;W44_LLL12_PASS4_ON=Fs;W44_SRT_LEAF_ON=Fs;W44_CLAT_EB32_ON=Fs;W44_MR_CRT_ON=Fs;W44_UNFOLD_ON=Fs;W44_COF_NTT_ON=Fs;W46C_C1_68_ON=True;W46C_PHYS_RA_ON=True;W49_C1_E291_ON=True;W49_SLAB_505_ON=True;W49_PT16_BIN25_ON=True;W49_CLAT_B14_ON=True;W51_LA_Z6_ON=True;W51_DL3_PRO_ON=True;W51_PT16_FD_ON=True;W51_CAP_SLACK_ON=True;W51_SLAB_KNAP_ON=Fs;W51_CLAT_OPT_ON=Fs;W53_CRT_LS64_ON=Fs;W53_PACK_LS64_ON=Fs;W53_COF_NTT_ON=Fs;W53_BOOT_G9_ON=Fs;_Z9_LO=39.5;_Z9_HI=50.5;_Z9_L=2.25192;_Z9_N=2.53289;_Z9_V=4.31802;_Z9_HL=5.25296;_Z9_HN=5.96748;_Z9_HV=8.30403
def _w29_on(M):return _A(W29_ELL4D_ON_P and _q2(M,eO,HE)and _q2(M,_W,HE)and W25_CLAT_STACK_ON and M._ao and M._an)
_ZBC={}
def Hr(M,x,Y,e,d,c,b,l,k=H7):
	s=_Z9_HI;o=_Z9_L;q=_Z9_HL;a=c or 0.;h=(math.log(s/x)*(o+a)+math.log(Y/s)*(q+a))*e+d;j=2.*M.JV*(2.**M.Q(Y)-2.**M.Q(x));p=(Ig,)+IM+(Y,);r=k if k is not H7 else W22_PT16_IR;f=_G(2.*M.JV*(2.**M.Q(_O(Y,p[i+1]))-2.**M.Q(_F(s,p[i])))*r[i]for i in _R(_N(r))if _O(Y,p[i+1])>_F(s,p[i]));m=2.*M.JV*(_F(0.,2.**M.Q(_O(Y,53.53125))-2.**M.Q(s))*80.+_F(0.,2.**M.Q(_O(Y,54.625))-2.**M.Q(_O(Y,53.53125)))*42.+_F(0.,2.**M.Q(_O(Y,55.71875))-2.**M.Q(_O(Y,54.625)))*(4. if W49_CLAT_B14_ON else 2.)+_F(0.,2.**M.Q(_O(Y,60.09375))-2.**M.Q(_O(Y,55.71875)))*(4. if W51_CLAT_OPT_ON else 2.)+_F(0.,2.**M.Q(_O(Y,62.28125))-2.**M.Q(_O(Y,60.09375)))*1.)*M.KZ;return h,(j*(b+M.IC)+_G(2.*M.JV*_F(0.,2.**M.Q(_O(s,_Z9_LO+a+1.))-2.**M.Q(_F(x,_Z9_LO+a)))*((1<<_G(_Z9_Q[a][1]))*(400. if W23_NOLS64_MODE else 320.)+64.*5e5)for a in _R(_N(_Z9_Q)))+f+m)/l+M.Ep
def d7(f,L):import stor_bound as S;c=b_(f*(1<<L));return(L+2)*c*24+448*_F(4,1<<b_(math.log2(_F(4,(2*c+64)/6.))))+S.W25_K2_B+S._dl+S.W25_K4_B+S.W27_N_B+S.W26_CRT_G5_10_B+S.W32_CRT_G5_10_B+S.W32_PACK_B
def Hg(M,o):
	if not _q2(M,'W27_S4_CY_GBATCH_ON',HE):return o
	d={}
	def f(p,leaf=9,L=H7,c_leaf=H7,b_leaf=H7):
		a=(p,leaf,L,c_leaf,b_leaf,_A(M._ad))
		if a in d:return d[a]
		b=o(p,leaf=leaf,L=L,c_leaf=M.AE if c_leaf is H7 else c_leaf,b_leaf=b_leaf)
		if L is H7 or L<2 or d7(leaf,L)>=(1<<64):d[a]=b;return b
		H=64*leaf if b_leaf is H7 else b_leaf;k=(H+63)//64;q=(H1 if H<=202 else H0 if H<=384 else H2 if H<=472 else 14370.)if M._ad else(10374. if H<=384 else 14370.);c=_O(b,M.CY(p,leaf=0,L=L,b_leaf=H)+_F(0.,_F(q,Fu*k*k)-q));d[a]=c;return c
	return f
def F_(a):
	d=Hg(a,a.BS);b=0;e=Fs
	for c in(2,4,8,12,16,20,24):f=d7(9,c);b=_F(b,f);g=a.BS(58.,leaf=9,L=c);e&=(f<(1<<64)and 0.<d(58.,leaf=9,L=c)<=g)
	e&=(d(58.,leaf=9,L=1)==a.BS(58.,leaf=9,L=1))and d7(9,50)>=(1<<64)and d(58.,leaf=9,L=50)==a.BS(58.,leaf=9,L=50);return _D(ok=e,leaf_k=Fu,max_ram_l24_log2=_z(math.log2(b),4),ram_lt_2_63=b<(1<<64))
d1={}
def FJ(p):
	import random,struct as st,stor_bound as S;E=str(p)
	if E in d1:return _D(d1[E])
	a7=S._e(open(p,encoding=_d).read());ap=_P(i for i,l in _E(a7)if l=='_w27_o4_strip_dispatch_asm:');Pc,Lc=S._c([l.replace(r'\()','')for l in a7[ap:]if l.endswith(':')or not l.startswith('.')]);_t=Lc['_w27_o4_strip_dispatch_asm'];M6=(1<<64)-1;_b=all(((v*(((1<<64)+W-1)//W))>>64)==v//W for W in _R(8,257,8)for v in _R(0,1025,11));a8=random.Random(20261225);_l=((1<<64)+15)//16;w=92160;AB,_k,D,O,P,a=bc,d2,524288,ey,fH,786432;z=_D(rec_ok=_b);G=H=Fs;g=0;f=0.;_e=0;ar=st.pack_into;t=a8.randint
	def er(c,f,e):
		a=S.Em(Pc,c,ps=4,r0=at);a.x[30]=at
		for b,d in e:a.x[b]=d
		return a.run(pc=f)
	for _j,nm,_m,_o in((ei,'_w27_slab_direct_t7_ls64_asm',2.1,2.6),(_s,'_w27_slab_direct_t7_nols64_asm',2.1,5.2),('v80','_w27_slab_direct_t7_v80_asm',4.2,5.2)):
		mr=_B(1<<20);h={s:Lc[f'.L_{nm}_{s}']*4 for s in't7d t7e t6e t5e t4e t3e t2e t1e r6d r6e ret'.split()};pc=[0];Z=_k;a1=[]
		def ec(L):
			if not L:ar(f2,mr,AB+pc[0]*64,h[en],0,0,0,0,0,0,0);pc[0]+=1;return
			c=[o for r,_,o in L if r];a=[o for r,_,o in L if not r];b=[]
			while _N(c)>=7:b.append(('r6',c[:7]));c=c[7:]
			for o in c:a+=[o+m*5 for m in(0,2,3,5)]
			while _N(a)>=7:b.append(('t7',a[:7]));a=a[7:]
			if a:b.append((f't{_N(a)}e',a))
			for f,(d,i)in _E(b):e=f==_N(b)-1;g=(h['r6e']if e else h['r6d'])if d=='r6'else((h['t7e']if e else h['t7d'])if d=='t7'else h[d]);ar(f2,mr,AB+pc[0]*64,g,*[x&M6 for x in(i+[0]*7)[:7]]);pc[0]+=1
		for N,(c,d,_q)in _E(((-1,1,0),(-3,4,0),(-9,10,1),(-15,14,0),(-20,21,1),(-26,25,0))):
			L=[];q=[]
			for j in _R(c,d+1):
				if _q and(j>>3)==0:continue
				for _r in _R(t(1,3)):
					o=(j*15+t(-3,3))*64+t(0,38)
					if(_r+N)%3==0:L.append((1,j,o));q+=[(j,o+m*5)for m in(0,2,3,5)]
					else:L.append((0,j,o));q.append((j,o))
			J=pc[0];ec(L);u=[]
			for M in _R(8):
				A=pc[0];a9=(M+c)>>3;I=[]
				for aq in _R(((M+d)>>3)-a9+1):I.append(pc[0]-A);ec([a for a in L if((M+a[1])>>3)==a9+aq])
				n=Z
				for _i,v in _E(I):ar('<H',mr,n+2*_i,v)
				Z=(n+2*_N(I)+15)&~15;u.append((A,n))
			a1.append((c,d,J,u,q))
		for s in _R(6):ar('<Q',mr,D+8*s,O+s*P)
		K=_B(w)
		for N,b in[(0,-10),(2,-4),(3,0),(0,5),(1,16),(2,27),(4,85),(5,87),(0,95),(5,90)]+[(a8.randrange(6),t(-8,102))for _ in _R(40)]:
			c,d,J,u,q=a1[N];_f=t(3,11);_n=a+(b*15+_f)*64;A,n=u[b&7];V=er(mr,_t,((0,b&M6),(1,c&M6),(2,d&M6),(3,_l),(4,16),(5,_n&M6),(6,D),(7,5),(8,J),(12,n),(13,A)));C,B=b+c,b+d
			if C>=0 and B<96 and C//16==B//16:g=_F(g,V)
			elif B>=0 and C<96:X=_F(0,_O(95,B)//16-_F(0,C)//16+1);f=_F(f,V-15.*X)if X else f
			for j,o in q:
				if 0<=b+j<96:k=(b*15+_f)*64+o;K[k]=(K[k]+21)&255;_e+=1
		for s in _R(6):
			_a=O+s*P;Y=(st.unpack_from('<Q',mr,D+8*s)[0]-_a)//16
			if Y:er(mr,Lc[nm],((0,_a),(1,Y),(2,AB),(3,21),(4,5),(31,61440)))
		U=(mr[a:a+w]==K and mr[a-256:a]==bytes(256)and mr[a+w:a+w+256]==bytes(256));G&=U
		def ms(g,e,ns=1):
			a=_B(1<<18);c=0
			for f in _R(ns):
				for b in _R(g):ar(f2,a,aN+64*c,(h['r6e']if b==g-1 else h['r6d'])if e else(h['t7e']if b==g-1 else h['t7d']),0,32,64,96,128,160,192);c+=1
			for d in _R(32):ar('<QQ',a,98304+16*d,(ns-1)<<48,bc)
			return er(a,Lc[nm],((0,98304),(1,32),(2,aN),(3,7),(4,5),(31,61440)))/32.
		_c,_w,_u,_v,_x=ms(8,0),ms(16,0),ms(8,1),ms(16,1),ms(8,0,2);y=(_w-_c)/8.;R=((_v-_u)/8.-y)/21.;_p=y-7.*R;F=_c-8.*y;Q=_z(R*fG,4);T=_z(_p*6./7.,3);k=_z((g+F)*fG,2);_g=_z((15.+F)*fG,2);_h=_z((_x-16.*y-F)*fG,2);H&=(Q<=_m and T<=_o and k<=24. and _g<=26.6 and _h<=3.2);z[_j]=_D(exact=U,body_b=Q,c6_eq=T,int_b=k,cr_b=_g,sx_b=_h)
	z.update(hits=_e,disp_int=g,disp_cr_hdr=_z(f,2),caps_ok=H,all_exact=G,ok=_A(_b and G and H and g<=13 and f<=21.));d1[E]=_D(z);return z
