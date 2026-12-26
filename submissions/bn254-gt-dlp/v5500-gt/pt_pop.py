_S='x2e';_V='kernels_w27.s';_W='W27_SLAB8D_ON';_X='4x4';_Y='2x2';cn='x2d_pb';ef='x2d_pa';eg='x2d_nl';eh='w27_slab8d';ei='ls64';ej='pool_quad';ek='c_tail_z6';el='bounds_ok';em='x2d';en='ret';eo='.Lw25p_w';ep='.Lw32c14_w';_U='w32_crt14_p51_priv52_u384_ls64_asm';Fs=True;H7=None;HE=False;_z=round;_A=bool;_B=bytearray;_C=tuple;_F=max;_G=sum;_H=range;_J=sorted;_K=enumerate;_L=all;_M=pow;_O=min;_P=next;_b='little';_d='ascii';_h='12x12';_i='machine_total_log2';_m=ep;_o=eo;_q='24x24';_r='score_node_log2';_s='nols64';_t='filtsim_raw';_v='f_node_log2';_w='64x64';_x='36x36';_y='work_allow';import bisect,math;from fractions import Fraction as F;L2=math.log(2.);_R=_H;_T=_C;_N=len;_Z=float;_I=int;_E=_K;_D=dict;b_=math.ceil;Ht=math.floor;cv=math.log2;cW=math.sqrt
def I6(A):return _T(A[i][i]for i in _R(6))+_T(2*A[i][j]for i in _R(6)for j in _R(i+1,6))
def MD(v):a,b,c,d,e,f=v;return(a*a,b*b,c*c,d*d,e*e,f*f,a*b,a*c,a*d,a*e,a*f,b*c,b*d,b*e,b*f,c*d,c*e,c*f,d*e,d*f,e*f)
def cV(n,p,a,b):c=[F(_z((a*(n-i)/n)*100),100)for i in _R(n)]+[F(0)];c+=[F(_z(b*(i/p)**1.35*100),100)for i in _R(1,p+1)];return _T(c)
cl={_w:(cV(36,27,-.74,1.58),2048,9018,.6865,7370.),_x:(cV(20,15,-.72,1.5),1024,3045,.693,2510.),_q:(cV(13,10,-.7,1.45),512,1431,.7005,1192.),_h:(_C(F(x,100)for x in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)),256,423,.718,359.),'8x8':(cV(4,3,-.6,1.1),128,216,.738,187.),_X:(_C(F(x,100)for x in(-35,-12,20)),64,48,.79,43.2),_Y:((F(-15,100),),32,12,.8765,11.8)};cY=((19.,21.25,_w,_q,0.),(21.25,23.25,_x,_h,0.),(23.25,25.25,_q,_h,0.),(25.25,27.75,_h,_X,0.));W32_B15_ANG_ON=Fs;W32_U_F8=.8200;W32_U_F8_NOLS64=1.0500;W32_U_8T=1.2450;W32_B15_ANG_TIERS=((27.75,31.,'8x8',216,.7783,147.8,40.1),(31.,33.5,_X,48,.8157,35.5,8.3),(33.5,35.75,_Y,12,.8725,4.4,7.7));IK=_C((a,b,(8.*cl[g][3]+cl[h][3])/9.,cl[g][4]+.875*cl[h][4],cl[g][2]*(cl[g][1]+1)+cl[h][2]*(cl[h][1]+1),cl[g][2]+cl[h][2],f)for(a,b,g,h,f)in cY);c_={_w:5941.,_x:2017.6,_q:955.2,_h:286.2,'8x8':148.8,_X:34.2,_Y:9.3};Hd=_C((a,b,(8.*cl[g][3]+cl[h][3])/9.,c_[g]+.875*c_[h],cl[g][2]*(cl[g][1]+1)+cl[h][2]*(cl[h][1]+1),cl[g][2]+cl[h][2],f)for(a,b,g,h,f)in cY);Hu=_C(a*3*(1<<50)+1 for a in(159,163,206,213,223,241,254,255,264,278,290,306,309,316));Iw=math.prod(Hu);IW=1085.;IT=25.1;IZ=181835112;Ie=(44.5,46.,46.75,49.25,49.25,50.25,53.25,54.25,55.75,57.5,59.,59.75,61.5,62.25,64.);KQ=_C(x*1.125 for x in(80530636800.,40265318400.,20132659200.,10066329600.,5033164800.,2516582400.,72e7,36e7,18e7,9e7,45e6,22e6,11e6,6e6,3e6,15e5));Iq=4.517;Ms=4.4585;_ae=4.56;_a6=4.501;NM={4:87.,5:138.,6:194.,7:274.,8:348.};NW={4:115.,5:173.,6:243.,7:325.,8:408.};K9={4:87.,5:137.,6:192.,7:267.,8:343.};In={4:115.,5:168.,6:231.,7:315.,8:400.}
def Mc(y,Q,b,l,L,K,R,x,n,u,q,s,p,I,v,w,r):
	e=lambda a,c:y*.5*(2.**(2.*c)/(2.*c*L-1.)-2.**(2.*a)/(2.*a*L-1.));d=Hd if W25_AX1A_B1MERGE_ON else IK;j=_G(s*t[2]*math.log(t[1]/t[0])for t in d);i=_G(y*(2.**Q(t[1])-2.**Q(t[0]))*b*(u+2.+t[6]+q*t[3])for t in d);o=_G(e(t[0],t[1])*K*t[4]for t in d);k=_G(e(t[0],t[1])*t[5]for t in d);m=_F(8.*K*t[4]*n*(2.**t[1])for t in d);f=_J(set(r)|{t[0]for t in d}|{t[1]for t in d});g=0
	for(a,c)in zip(f[:-1],f[1:]):
		if c<=I:t=_P(z for z in d if z[0]<=.5*(a+c)<=z[1]);h=8.*R*y*.5*(2.**Q(c)-2.**Q(a))*8.+8.*e(a,c)*K*t[4]*8.+56.*e(a,c)*64.*t[5]
		else:h=8.*R*y*.5*(2.**Q(c)-2.**Q(a))+8.*e(a,c)*K*2.+56.*e(a,c)*K
		g+=_F(1,math.ceil(h/p))
	return d[0][2],d[-1][2],j,i,o,k,m,g
def Hc(a):return _L((lambda r:r[1]==F(1)and len(r[0])==Ke)(a(cs))for(cs,_,Ke,_,_)in cl.values())
di=tuple(a_*3*(1<<51)+1 for a_ in(25,45,55,62,68,73,103,127,132,139,145,153,158,187));dF=math.prod(di)
W32_COF612_ON=HE;W52_COF_NTT_ON=Fs;W32_A14=(337,304,298,288,287,283,269,259,235,187,158,153,145,139);W32_Q14=_C(a_*3*(1<<51)+1 for a_ in W32_A14);W32_P={g_:math.prod(W32_Q14[:g_])for g_ in _R(9,15)};W32_CRT={9:(240.45,278.25),10:(261.45,302.4),11:(342.3,389.55),12:(366.45,416.85),13:(426.3,530.25),14:(452.55,562.8)};W32_PK=((9,256,12.133,13.533),(10,288,13.755,16.905),(11,304,13.364,16.227),(12,336,14.7,17.85),(13,384,18.981,22.373),(14,400,18.75,21.9));_PL={256:(49,)*4,288:(46,46,46,45,45),304:(49,)*4+(48,),336:(46,)*6,384:(47,47)+(46,)*5,400:(49,)*4+(48,)*3};W32_COF612_PREPROC=144.*(69*(1<<53)+16*(1<<45))+24.*2.*_G(_G(1<<w for w in _PL[Bw])for _,Bw,_,_ in W32_PK);W52_U_DI=(2.580,2.910);W52_U_HI=(2.890,3.220);W52_U64_LO=(2.465,2.775);W52_U64_DI=(2.510,2.815);W52_U64_HI=(2.835,3.145);W52_G3_DI=(2.160,2.425);W52_G3_HI=(2.685,2.950);W52_G9=(3.235,4.120);W52_GA=(3.860,4.650);W52_GB=(5.025,6.850);W52_G5=(3.875,4.860);W52_GC=(27.85,31.00);_u6=lambda av:(_G(W52_U64_LO[0]if a_<=139 else W52_U64_DI[0]if a_<=187 else W52_U64_HI[0]for a_ in av)/_N(av),_G(W52_U64_LO[1]if a_<=139 else W52_U64_DI[1]if a_<=187 else W52_U64_HI[1]for a_ in av)/_N(av));_u8=lambda d,h,av:(_G(d[0]if a_<=187 else h[0]for a_ in av)/_N(av),_G(d[1]if a_<=187 else h[1]for a_ in av)/_N(av));W52_W32_U={g_:_u8(W52_U_DI,W52_U_HI,W32_A14[:g_])for g_ in _R(9,15)};W52_W32_U64={g_:_u6(W32_A14[:g_])for g_ in _R(9,15)};W52_W32_G3={g_:_u8(W52_G3_DI,W52_G3_HI,W32_A14[:g_])for g_ in _R(9,15)};_IV=(158,153,145,139,132,127,103,73,68,62);W52_DI_U64={**{g_:_u6(_IV[:g_])for g_ in _R(4,11)},14:_u6((25,45,55,62,68,73,103,127,132,139,145,153,158,187)),0:W52_U64_DI}
def Ml(H,I,W,u,U,i,h,Y,r,K,L,m,n,l,k,J,crt_ir=H7):
	o=IW if crt_ir is H7 else crt_ir;p=(dr if W23_NOLS64_MODE else dl)if W25_K3_PACK14_ON else IT;A=_I(H)*64;z=1 if W23_NOLS64_MODE else 0;cs=[(14,384,o,p,dF if W25_K2_CRT14_ON else Iw,di if W25_K2_CRT14_ON else Hu,14 if W25_K2_CRT14_ON else 0)]
	if W32_COF612_ON and W25_K2_CRT14_ON and W25_K3_PACK14_ON:cs+=[(x,y,W32_CRT[x][z],C if z else B,W32_P[x],W32_Q14[:x],100+x)for x,y,B,C in W32_PK]
	for x,y,F_,G_,j,w,wg in cs:
		f=(A+y-1)//y;a=_F(2,(f-1).bit_length());v=([(1<<a,a,0.)]if a<=51 else[])+([(3*(1<<(a-2)),a-2,l*x)]if a>=3 and a-2<=51 and 3*(1<<(a-2))>=f else[]);D=((1<<y)-1)**2;E=j-(j>>50)
		for c,b,t in v:
			if c*D>=E or(w is not H7 and any((q-1)%c for q in w)):continue
			d=_Z(c);e=k(b,d,wg);s=(K*(m-2.*e)if K>0. and b>=4 else 0.)+(L*(n-2.*e)if L>0. and b>=4 else 0.);g=(x*(I*e*b+s)+W*F_+u*G_*x+U*i*x+I/3.*t+(I*x*Y if d>r else 0.)+h*x)*d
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
	return 1.+b*(1.+1e-9)
def dC(M):
	k=_T(_A(getattr(M,n,HE))for n in('W22_CRT14_PRIV_ON','W19_COF_G14_ON','W18_COF_G10_ON','_al','W17_COF_B15_ON','W16_COF_B15_ON','W15_COF_B15_ON','W14_COF_WRAP_BARRETT_ON','W12_COF_B15_ON','W11_COF_B15_ON','W10_COF_4ARY_ON','W9_CSRT_COF_ON'))+(Hl(),)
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
def dh(M,R,k,o,j,J,i,l,n,m,wr=HE):
	D=b_(b_(M.K4(o,j,J)/64.)/_Z(i));d=1.25506*2.**(.5*j)/(.5*j*L2)+J*1.25506*2.**j/(j*L2);S=_F(1,b_(cv(_F(2.,d)))-_z(cv(i)));c=j/64.;a=16.*R*b_(cv(i))if i>1 else 0.
	for W in _R(S):f=d/(_Z(i)*(2**W));g=_O(_Z(D),_F(2.,b_(de(f,102+W)*f)*c));X=_O(1.,(k-1.)/(2**W));Y=X*(k/2.)*R;e=d/(_Z(i)*(2**(W+1)));b=_O(.5*D,_F(2.,b_(de(e,103+W)*e)*c));h=(2.65 if b>=(1<<20)else(3.1 if b>=1024 else 8.))if wr else(4.9 if b>=(1<<20)else(5.6 if b>=1024 else 12.));a+=_Z(i)*D*(l(g)+16.)+_Z(i)*_O(.5*D,Y*b)*h*l(b)+X*m+Y*32680.
	return D,a
def N1(M,R,r,q):
	g,e=dC(M);O=I=0.;d={}
	for(a,J,E,K,j)in(('f',M.Jd,r,448,7),('g',M.JV,q,512,8)):
		C=R*j;n=b_(cv(_F(2.,C)));i=3.*M._1(C,Fs)+_G(C*(g(_F(8.,C/(2**k)))+e(_F(8.,C/(2**k)))+16.)for k in _R(n));B=b_(M.K4(0.,33.,J)/64.);b=b_(C/B);Q=b_(cv(_F(2.,B)));ic=b*(3.*M._1(B,Fs)+Q*(M._1(B,Fs)+M._1(B,HE)+16.*B));c=Q*(M._1(B,Fs)+16.*B)+ic+R*(2.*(2.*K*(12.*j+16.))+4e4)
		if W5170_SPLIT_FAST_ON:l,p=dh(M,R,K//19,19.,31.,J,1,g,e,ic,Fs);o1,m1=dh(M,R,K//31,31.,52.,J,1,g,e,i,Fs);o2,m2=dh(M,R,K//52,52.,E,J,128,g,e,i,Fs);Z=c+p+m1+m2+R*6e5+R*1.05e6;bs=(l,o1,o2)
		else:l,p=dh(M,R,K//19,19.,33.,J,1,g,e,i);o,m=dh(M,R,K//33,33.,E,J,16,g,e,i);Z=c+p+m+R*6e5+R*1.05e6;bs=(o,l)
		d[a]=Z;O+=Z
		for f in bs:G=_F(2,b_(cv(_F(2,f))));h=3.*(1<<(G-2))if G>=3 and 3*(1<<(G-2))>=f else _Z(1<<G);I=_F(I,28.*h+24.*f+32.*C+8.*R)
	d['total_ir']=O;d['ram_log2']=cv(I);return d
def Mm(M,f,e,d=H7):
	a=0.
	for(b,j)in((f,M.Jd),(e,M.JV if d is H7 else d)):W=b_(M.K4(0.,b,j)/64.);c=b_(cv(_F(2.,W)));a+=_G(b_(W/_Z(1<<(k+1)))*(M._1(_Z(1<<(k+1)),Fs)+3.*_Z(1<<(k+1)))for k in _R(c))
	return a
def KY(l,C):
	import hashlib,struct as s
	if eh in l:
		d=l[eh];t=d['len'];f=C[-t:];C=C[:-t];d['sha_ok']=(hashlib.sha256(f).hexdigest()[:16]==d['sha16']);h=4*d['ds'];G=d['step'];u=[]
		for i in _H(h):a=f[i]|(f[h+i]<<8);b=a+(f[2*h+i]|(f[3*h+i]<<8));c=b+(f[4*h+i]|(f[5*h+i]<<8));u.append((a*G,b*G,c*G))
		d['rows']=u;d['mids']=f[6*h:7*h]if t>=7*h else H7
	if'w23_clat'in l:
		d=l['w23_clat'];t=d['len'];f=C[-t:];C=C[:-t];d['sha_ok']=(hashlib.sha256(f).hexdigest()[:16]==d['sha16']);h=26*d['nd']
		hh=h>>1;xl,N,k1,b1,U,k2,b2,Q,O=d['xl0'],d['step'],d['k1'],d['b1'],d['s1'],d['k2'],d['b2'],d['s2'],d['zstep'];u=[];md=[]
		for i in _H(h):r0=xl+(f[i]|(((f[h+(i>>1)]>>(4*(i&1)))&15)<<8))*N;c_=f[h+hh+i];u.append((r0,k1*r0+b1+(c_>>4)*U,k2*r0+b2+(c_&15)*Q,f[2*h+hh+i]*O));md.append(f[3*h+hh+i]if d.get('fmt',45)>=46 else(((f[3*h+hh+(i>>1)]>>(4*(i&1)))&15)*12))
		d['rows']=u;d['mids']=bytes(md)
	if'w23_pool'in l:
		v=l['w23_pool'];y=v['len'];bm=C[-y:];C=C[:-y];X=v['f0'];a2=v['g0'];nf,ng=v['nf'],v['ng'];ks=v['ks'];rb=v.pop('_rb');K=[];Z={};bi=W=p=0;E_=math.exp;L_=math.log;V=Z.get
		for fi in _H(nf):
			H=X+fi*50
			for gi in _H(ng):
				ix=fi*ng+gi
				if(bm[ix>>3]>>(ix&7))&1:
					Y=a2+gi*50;l_=V((H,Y-50));u_=V((H-50,Y));o_=V((H-50,Y-50));r_=V((H-50,Y+50))
					if l_ is not H7 and u_ is not H7 and o_ is not H7:
						z=l_+u_-o_;t_=V((H-100,Y+50));s_=V((H-100,Y))
						if r_ is not H7 and t_ is not H7 and s_ is not H7:z+=.45*(r_-u_-t_+s_)
					else:z=l_ if l_ is not H7 else u_ if u_ is not H7 else r_ if r_ is not H7 else 0.
					pr=_F(1,_z(E_(22. if z>22. else-2. if z<-2. else z)));kk=ks[22 if pr.bit_length()>22 else pr.bit_length()];q=0
					while 1:
						if not p:W=rb[bi];bi+=1;p=8
						p-=1
						if(W>>p)&1:break
						q+=1
					while p<kk:W=(W<<8)|rb[bi];bi+=1;p+=8
					p-=kk;z_=(q<<kk)|((W>>p)&((1<<kk)-1));e=pr+((z_>>1)^-(z_&1));le=L_(e);Z[(H,Y)]=z+(pr/(pr+30.))*(le-z)if l_ is not H7 or u_ is not H7 else le;K.append((H/100.,Y/100.,e,e))
		l[ej]['bins']=K
	D,E,R,M,B=l['descent'],l[_t],_H,_K,int.from_bytes;w=s.unpack_from
	if'_p59_len'not in D:return
	y,A=D.pop('_p59_len'),E['_len'];P,F=C[-y-A:-A],C[-A:];n=w('<H',P)[0];o=2;c=[]
	for a3 in(0,1):
		a=0;L=[]
		for x in w(f'<{n}h',P,o):a+=x;L.append(a/4.)
		c.append(L);o+=2*n
	S=['f'if b<1 else'g'for b in P[o:o+n]];o+=n;D['plan59']=[[c[0][i],c[1][i],S[i]]+[P[o+k*n+i]for k in R(6)]for i in R(n)];m=w('<H',F)[0];o=2;g=[];T=1,10**17,10**17,1000,10**6,10**6,10**6,10**6,10**6,10**6,10**6,1,1,1,1;I=0,12,13,14
	for i,k in M(T):
		if i in(1,2):g.append([B(bytes(F[o+b*m+r]for b in R(5)),_b)/k for r in R(m)]);o+=5*m
		elif i in(0,11,12,13):g.append([x if i in I else float(x)for x in F[o:o+m]]);o+=m
		elif i in(3,14):g.append([x if i in I else x/k for x in w(f'<{m}H',F,o)]);o+=2*m
		else:g.append([B(bytes(F[o+b*m+r]for b in R(4)),_b)/k for r in R(m)]);o+=4*m
	J={};j=0
	for k,e in zip(E['_k'],E['_n']):J[k]=[[g[i][j+r]for i in R(15)]for r in R(e)];j+=e
	l[_t]=J
N3={'lf':65.,'lg':65.5,'exc':.00666,'W':13.,'p_min':19,'p_cut':34.,'p_mid':39.,'p_lat':39.,'lx2':65.5,'slack':86.,'slack_b':H7,'w_sb':64,ek:292.,'margin':.005,_y:1.};Hn={'lf':67.50,'lg':67.75,'exc':.00336,'W':18.5,'p_min':19,'p_cut':34.,'p_mid':39.,'p_lat':39.,'lx2':67.75,'slack':85.25,'slack_b':H7,'w_sb':64,ek:210.,'margin':.005,_y:1.};W21_NC27=1.47e-9;IO=((6,6,6,9),(6,6,6,9),(6,6,5,9),(6,5,5,9),(5,5,5,9),(5,5,4,9),(5,4,4,9),(4,4,4,9),(4,4,4,9),(4,4,3,9),(4,3,3,9),(4,3,3,9),(3,3,3,9),(3,3,3,9),(3,3,2,9),(3,2,2,9));IM=(47.5,49.15625,51.34375,53.53125,55.71875,56.8125,57.90625,59.,60.09375,61.1875,62.28125,63.375,64.46875,65.5625,66.65625);W22_DEAD_A_FRAC=.01674;W22_DEAD_VOL_FRAC=.00147;d8=1e-3;GJ=4.0e14;FD=((6,6,6,11),(6,6,6,11),(6,5,5,11),(5,5,5,11),(5,4,4,11),(4,4,4,11),(4,4,4,10),(4,4,4,10),(4,4,3,10),(4,4,3,8),(4,3,3,8),(3,3,3,8),(3,3,3,8),(3,3,2,7),(3,3,2,7),(3,2,2,7));HS=lambda cf,k:_C(_z((1<<(c[0]+c[1]+c[2]-1))*(11e3*(2.**(.215*(66.5-(41.5+(i+.5)*(25./16.)))))+k*(1<<(c[3]+1))),-2)for i,c in _K(cf));KT=HS(IO,.8);_pe=(41.5,)+IM+(67.75,);W22_PT16_IR=_C(_z((1<<(c[0]+c[1]+c[2]-1))*(1.55e3*(2.**(.215*(66.5-.5*(_pe[i]+_pe[i+1]))))+1.52*(1<<(c[3]+1))),-2)for i,c in _K(FD));FQ=_C(_z((1<<(c[0]+c[1]+c[2]-1))*(1.60e3*(2.**(.215*(66.5-.5*(_pe[i]+_pe[i+1]))))+1.95*(1<<(c[3]+1))),-2)for i,c in _K(FD));du=HS(IO,1.6);N9=4.4527;N6=4.4377;W21_B15_BLD=1.5173;HA=2.36;GH=2.314;N0=38.5;Ig=41.5;NK=2.58;HB=3.27;HH=3.21;W20_B15_SNAP=4.92;HQ=.197;HP=1932.;HO=2969.4;H1=2560.;H0=5570.;H2=6350.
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
	E.sort();Eg=[x[0]for x in E];Eh=[x[1]for x in E];Er=[x[1]/x[0]for x in E];Es=0.;Ep=[0.]
	for v_ in Er:Es+=v_;Ep.append(Es)
	nE=_N(E);bl=_bs.bisect_left;ws=[1.]
	def S(b):
		def G(h):
			B=0.;F=1.-h;bf=b*F
			if bf<=0.:return 1.-a(-_G(Eh))
			ix=bl(Eg,1e2/bf)
			for idx in _R(ix):B+=Eh[idx]*a(-Eg[idx]*bf)
			return 1.-a(-B)
		B=ws[0]
		for _ in _R(100):
			F1=G(B)
			if abs(F1-B)<1e-10:ws[0]=F1;return F1
			F2=G(F1)
			if abs(F2-F1)<1e-10:ws[0]=F2;return F2
			dn=F2-2.*F1+B
			if abs(dn)>1e-18:
				B2=B-(F1-B)*(F1-B)/dn
				if 0.<=B2<=1.:B=B2;continue
			B=F2
		ws[0]=B;return B
	def K(g):
		c=S(g);d=g*(1.-c);ix=bl(Eg,1e2/d)if d>0. else nE;e=Es-Ep[ix]
		for idx in _R(ix):b=Eg[idx]*d;e+=Er[idx]*(1.-(1.+b)*a(-b))
		return c,d-e
	T,X=K(i);L,G=.001,1.;c=e.HN
	for _ in _R(24):
		H=.5*(L+G)
		if K(H)[1]<=c:L=H
		else:G=H
	if k==67.5 and j==67.75:assert .0032<G<.0036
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
def MF(h,M,a,b,c,d,e,f,g):
	return h.main(w14_hires=a,w15_2z=b,w17_16t=c,w17_sz4d=d,w19_polx2b=e,w20_pp3i=f,w22_dead_a=g,w22_crt14=_A(M.W22_CRT14_PRIV_ON),w24_mask64=W24_K3B_MASK64_ON,w24_d5=W24_K2_D5_STRIP69_ON,w25_k2=_A(W25_K2_CRT14_ON and M.W22_CRT14_PRIV_ON),w25_k3=W25_K3_PACK14_ON,w25_k4=W25_K4_ROOTNTT_ON,w25_lut15=W25_CLAT_STACK_ON,w27_slab8d=_A(getattr(M,_W,0)and W25_CLAT_STACK_ON and M._ao and M._an and g),w29_ell4d=_A(getattr(M,'W29_ELL4D_ON',0)and W29_ELL4D_ON_P and getattr(M,_W,0)and W25_CLAT_STACK_ON and M._ao and M._an and g)),Fs,Fs
W22_G14_CRT=708.;FI=891.;Fz=_G((1<<30)+(q+(1<<30)-1)//(1<<30)for q in Hu);H8=Fz*128;GQ=144.*Fz;HG=61.69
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
def Kv(P,O,Q,N,eps=d8,_db=H7):
	b=O+eps;k,n,m,o,g,h=P;a=-eps
	if k>=a and n>=a and m>=a and o>=a and g>=a and h>=a:return Fs
	if k+N[0]*b<a or n+N[1]*b<a or m+N[2]*b<a or o+N[3]*b<a or g+N[4]*b<a or h+N[5]*b<a:return HE
	K,W,s,v,p,q,t,A=dB(Q)if _db is H7 else _db
	for w in W:
		if k+w[0]*b>=a and n+w[1]*b>=a and m+w[2]*b>=a and o+w[3]*b>=a and g+w[4]*b>=a and h+w[5]*b>=a:return Fs
	u=(0.,0.,0.,b,k+eps,n+eps,m+eps,o+eps,g+eps,h+eps);f=a-1e-11;J=b+1e-11
	for i,j,l,F,B,H,x,G,I,r,C,E in K:
		z,y,D=u[i],u[j],u[l];e=F*z+B*y+H*D
		if e<-1e-11:continue
		d=x*z+G*y+I*D
		if d<-1e-11:continue
		c=r*z+C*y+E*D
		if c<-1e-11 or e+d+c>J:continue
		if s[0]*e+s[1]*d+s[2]*c+k>=f and v[0]*e+v[1]*d+v[2]*c+n>=f and p[0]*e+p[1]*d+p[2]*c+m>=f and q[0]*e+q[1]*d+q[2]*c+o>=f and t[0]*e+t[1]*d+t[2]*c+g>=f and A[0]*e+A[1]*d+A[2]*c+h>=f:return Fs
	return HE
cX={}
def Fv(ac,a3=150000,a4=200000,a1=10000,seed=20261224):
	S=(a3,a4,a1,seed)
	if S in cX:d=_D(cX[S]);d[el]=_A(W22_DEAD_A_FRAC<=d['f_dead_a_lo']and W22_DEAD_VOL_FRAC<=d['f_dead_vol_lo']);d['ok']=_A(d[el]and d['live_fn']==0 and d['primal_mc_fail']==0 and d['eig_err']<1e-6);return d
	import random;a7=ac.load_data();I=a7['t4_geom'];v=a7[ej];aC,az,_,_,_,aB=ac._a(I);h,t=KJ(I);ar=random.Random(seed);e=_R(6);l=math.sumprod;b=ar.random;a=ar.gauss;c=math.log;E=cW;C=Kv;m0,m1,Y,O,m4,R=h;P=I6(aC);N=_T(I6(m)for m in az);Z=MD;ai,aL,aM=m0;aN,aO,aP=m1;aQ,aR,aS=Y;aT,aU,aV=O;aW,aX,aY=m4;aZ,a_,b0=R;G=0.
	for _ in _R(300):
		an=Z((a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1)));aE=l(an,P)
		for k in e:
			ap=l(an,N[k])/aE
			if ap>t[k]+1e-6:G=_F(G,ap-t[k])
	T=U=0;db_=dB(h);assert _L(C(_T(h[k][s]*.69 for k in e),.31,h,t,0.,db_)for s in(0,1,2));u0=(69./85.)**3;q=1.-u0;Zi=1.-2.*(.15**4)*(10.*.85*.85+4.*.85+1.);af=20.*(.85**3)*q/Zi;n=32;S_=8;f=16;W=n*n*S_;w=va=F=vv=0.
	for ig in _R(S_):
		for ix in _R(n):
			for iy in _R(n):
				sa=r=sv=A=0.
				for _ in _R(f):
					g=.85*((u0+q*((ig+b())/S_))**(1./3.));x=(ix+b())/n;y=(iy+b())/n
					if x+y>1.:x=1.-x;y=1.-y
					z,gy,gz=g*x,g*y,g*(1.-x-y);aw=(ai*z+aL*gy+aM*gz,aN*z+aO*gy+aP*gz,aQ*z+aR*gy+aS*gz,aT*z+aU*gy+aV*gz,aW*z+aX*gy+aY*gz,aZ*z+a_*gy+b0*gz);ab=1.-g
					if not C(aw,ab,h,t,d8,db_):
						sa+=q;r+=q*q;wv=af*((1.-g)**3);sv+=wv;A+=wv*wv
						if T<200:
							T+=1;aI=ab+d8
							for _ in _R(25):
								a0=-c(1.-b());a2=-c(1.-b());X=-c(1.-b());aF=-c(1.-b());L=aI/(a0+a2+X+aF);a0*=L;a2*=L;X*=L
								if _L(aw[k]+h[k][0]*a0+h[k][1]*a2+h[k][2]*X>=-d8 for k in e):U+=1
				ma=sa/f;mv=sv/f;w+=ma;va+=(r/f-ma*ma)/(f-1);F+=mv;vv+=(A/f-mv*mv)/(f-1)
	w/=W;at=E(va)/W;ah=_z(w-4.*at,5);F/=W;au=E(vv)/W;av=_z(F-4.*au,5);aH=I['GA'];s=[[0.]*6 for _ in e]
	for i in e:
		for j in _R(i+1):ad=aH[i][j]-_G(s[i][u]*s[j][u]for u in _R(j));s[i][j]=E(ad)if i==j else ad/s[j][j]
	D=[[0.]*6 for _ in e]
	for i in e:
		D[i][i]=1./s[i][i]
		for j in _R(i):D[i][j]=-_G(s[i][u]*D[u][j]for u in _R(j,i))/s[i][i]
	a5=_T(_T(D[j][i]for j in _R(i,6))for i in e);H,ax,M,aG=v['wa'],v['wb'],v['ra0'],v['rb0_ga'];Q=H*_z(M*M)*aB;V=J=0;o=1./Q;a8=17*Q
	while V<a1:
		B=(a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1),a(0,1));aq=(b()**(1./12.))/E(l(B,B));ay=aq*M;aA=aq*aG;a9=_T(_z(l(a5[i],B[i:6])*ay)for i in e);aa=_T(_z(l(a5[i],B[6+i:12])*aA)for i in e)
		if not any(a9)or not any(aa):continue
		al=Z(a9);K=H*l(al,P)
		if 20*K>a8:continue
		am=Z(aa);ao=ax*l(am,P)
		if K+ao>Q or 20*ao>a8:continue
		p=[]
		for k in e:
			ae=H*l(al,N[k])
			if ae+ax*l(am,N[k])<0:break
			p.append(ae)
		else:
			V+=1;g=K*o
			if g>.69 and not C((p[0]*o,p[1]*o,p[2]*o,p[3]*o,p[4]*o,p[5]*o),1.-g,h,t,d8,db_):J+=1
	a6=_A(W22_DEAD_A_FRAC<=ah and W22_DEAD_VOL_FRAC<=av);d=_D(ok=_A(a6 and J==0 and U==0 and G<1e-6),bounds_ok=a6,f_dead_a=_z(w,5),f_dead_a_se=_z(at,5),f_dead_a_lo=ah,f_dead_a_cap=W22_DEAD_A_FRAC,f_dead_vol=_z(F,5),f_dead_vol_se=_z(au,5),f_dead_vol_lo=av,f_dead_vol_cap=W22_DEAD_VOL_FRAC,live_pairs_checked=V,live_fn=J,primal_mc_checked=T,primal_mc_fail=U,eig_err=_z(G,9));cX[S]=_D(d);return d
def Fx(N):
	return _D(ok=_A(_U in(__import__('pathlib').Path(N).with_name(_V)).read_text(encoding=_d)and W22_G14_CRT>=707.7 and FI>=890.4),superseded_by=_U,cap_ls64=W22_G14_CRT,cap_nols64=FI)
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
def df(aj,L,ak,ae,a0=H7,h3=H7):
	import random,stor_bound as SB;d=(1<<32)-1;j=(1<<64)-1;J=lambda v:(v&j)-((1<<64)if(v&j)>=(1<<63)else 0);m=_B(2<<20);f=random.Random(20261224);o,a2,u,a4,a3,PK=4096,8192,16384,20480,65536,262144;b=lambda a,v:m.__setitem__(slice(a,a+8),(v&j).to_bytes(8,_b));ar=lambda a,v:m.__setitem__(slice(a,a+4),(v&d).to_bytes(4,_b));ag,P,l,S,E,C=[f.randrange(1<<32)for _ in _R(6)];ah,ai,W,Z=(P-S)&d,(l-E)&d,(l-C)&d,(l-E-C)&d
	for n,v in((0,ag),(8,P),(12,l),(16,ah),(20,ai),(24,W),(28,Z)):ar(o+n,v)
	T=[(f.randrange(1<<40),f.randrange(1<<40))for _ in _R(8)]
	for h,(am,an)in _E(T):b(o+64+16*h,am);b(o+72+16*h,an)
	ac,ad,Y,a1,V,X=1193046,7903932,4369,8738,13107,17476
	for n,v in((192,a3),(200,ac),(208,ad),(216,S),(224,E),(232,C),(240,Y),(248,a1),(256,V),(264,X)):b(o+n,v)
	for O in _R(8):b(u+16*O,a4);b(u+16*O+8,u);b(a4+8*O,ae*4)
	for I in _R(16384):Q=PK+64*I;b(Q,ae*4);b(Q+8,I);b(a3+8*I,Q)
	a6=[];H=[];U=[0]*8;nc=8 if h3 else 4
	if h3:
		ca=f.randrange(1<<25,1<<26);cc=[f.randrange(-(1<<23),1<<23)for _ in _R(5)]
		for n,v in _E((ca,*cc)):b(1024+8*n,v)
		for ao in _R(8):
			x0=(ao-3)*17+5;bb=f.randrange(1<<24,1<<25)if x0>=0 else-f.randrange(1<<24,1<<25);s=-100 if ao==6 else((1<<37)+f.randrange(1<<35));iv=[f.randrange(1<<35)for _ in _R(3)];nv=[f.randrange(1<<40)for _ in _R(2)]
			for n,v in _E((x0,bb,s,*iv,*nv)):b(32768+64*ao+8*n,v)
			tt=x0*ca+bb;a6.append((s,x0*tt,x0*ca+tt+ca,2*ca,(iv[0]-x0*cc[0])&j,(iv[1]-x0*cc[1])&j,(iv[2]-x0*cc[2])&j,(nv[0]+x0*cc[3])&j,(nv[1]+x0*cc[4])&j))
		for ao in _R(8,32):m[32768+64*ao:32768+64*(ao+1)]=m[32768+64*(ao&7):32768+64*((ao&7)+1)]
	else:
		for ao in _R(4):
			al=a2+ao*88;s=(1<<37)+f.randrange(1<<36);r=f.randrange(1<<35);k=f.randrange(1<<29,1<<30);F=f.randrange(1<<28,1<<29);i,z,A=[f.randrange(1<<35)for _ in _R(3)];x,y=f.randrange(1<<40),f.randrange(1<<40)
			for n,v in((8,s),(16,r),(24,k),(32,F),(40,i),(48,z),(56,A),(64,x),(72,y),(80,u)):b(al+n,v)
			a6.append((s,r,k,F,i,z,A,x,y))
	for s,r,k,F,i,z,A,x,y in a6:
		if s<0:continue
		p=s-r
		if p<0:continue
		w=J(i)>>32;aa=(z-S*w)&j;N=J(aa)>>32;a9=(A-E*w-C*N)&j;ab=J(a9)>>32;a=(x+w*V+N*Y+ab*ac)&j;B=(y+w*X+N*a1+ab*ad)&j;q,G,t=i&d,aa&d,a9&d;a8=lambda rv,v2,v1,v0:((rv>>32)<<8)|((v0>>30)<<6)|((v1>>29)<<3)|(v2>>29);H.append((a8(p,q,G,t),a,B))
		while Fs:
			p-=k
			if p<0:break
			k+=F;c=q+ag;M=c>>32;q=c&d;c=G+(ah if M else P);K=c>>32;G=c&d;c=t+((Z if K else ai)if M else(W if K else l));aq=c>>32;t=c&d;h=(M<<2)|(K<<1)|aq;U[h]+=1;a=(a+T[h][0])&j;B=(B+T[h][1])&j;H.append((a8(p,q,G,t),a,B))
	a7=_L(U);af={};a5=0
	for ix,R in _E(ak):
		if h3:
			hs,hc=h3[ix];cs={r_:0xBEEF000000000000|r_ for r_ in _R(19,29)};e0=SB.Em(aj,m,ps=4,r0=0xdead0000)
			for r_,rv in cs.items():e0.x[r_]=rv
			e0.x[0],e0.x[1],e0.x[2],e0.x[3],e0.x[30],e0.x[31]=1024,32768,16384,32,0xdead0000,2096896;ir32=e0.run(pc=L[hs])
			e1=SB.Em(aj,m,ps=4,r0=0xdead0000);e1.x[0],e1.x[1],e1.x[2],e1.x[3],e1.x[30],e1.x[31]=1024,32768,a2,8,0xdead0000,2096896;e1.run(pc=L[hs])
			e2=SB.Em(aj,m,ps=4,r0=0xdead0000);e2.x[0],e2.x[1],e2.x[2],e2.x[3],e2.x[30],e2.x[31]=1024,32768,a2,0,0xdead0000,2096896;ir0=e2.run(pc=L[hs])
			a7&=(ir32/32.*1.05<=hc and ir0==2 and e0.x[31]==2096896 and _L(e0.x[r_]==rv for r_,rv in cs.items()))
		D=[];g=SB.Em(aj,m,ps=4,r0=0xdead0000);g.x[0],g.x[1],g.x[2],g.x[30],g.x[31]=o,a2,nc,0xdead0000,2096896;ap=af if R==a0 else H7;g.run(pc=0 if R is H7 else L[R],hook={ae:lambda e:(D.append(((e.x[9]-PK)//64,e.x[24],e.x[25])),H7)[1]},tally=ap);a7&=(D==H);a5=_N(D)
	return a7,a5,U,af
def Fi(o):import re,stor_bound as SB;N=SB._e(open(o,encoding=_d).read());b=_P(i for i,l in _E(N)if l=='w22_dl3_fast_8k:');h=_P(i for i in _R(b+1,_N(N))if N[i]==en)+1;g=lambda l:re.sub(r'#\(([^)]+)\)',lambda m:'#'+str(dD(m.group(1))),l.replace(r'\()',''));n,a=SB._c([g(l)for l in N[b:h]if l.endswith(':')or not l.startswith('.')]+['dummy_stub:','br x29']);d,e,f,k=df(n,a,(H7,),a['dummy_stub'],H7);j=_G(c for pc,c in k.items()if a['.L_w22_dl3_fast_8k_mp']<=pc<a['.L_w22_dl3_fast_8k_t'])/_F(1,e-4);return _D(ok=d,dl3_nodes=e,dl3_eq=d,dl3_dyn_raw=_z(j,3),dl3_h8=f)
W25_K2_CRT14_ON=Fs;W25_K3_PACK14_ON=Fs;W25_K4_ROOTNTT_ON=Fs;W25_AX1A_B1MERGE_ON=Fs;W25_CLAT_STACK_ON=Fs;W28_B2_ON=Fs;W26_CRT_ON=Fs;W29_PKT7D_ON=Fs;W29_SLAB16_ON=Fs;W33_LATB2_ON=Fs;dn=450.20;ds=569.90;dl=15.08;dr=18.23;d6=63050963237906432;dc=144.*d6;db=24.*14.*(1<<47);dq=5.06e18;HT=20.5971;Gl=23.7471;HT_W9=21.0368;Gl_W9=24.1868;M5=19.6000;KV=21.8000;W33_EX_MID=1.70;K3L=20.5971;K3N=23.7471;NC=18.9945;Me=22.1445;Mq=17.3250;HX=17.9445;H4=20.0445;HR=16.2750;dG=.2500;dH=1.6038;W25_CLAT_415=4.0447;W25_CLAT_410=4.0380;W25_CLAT_39=4.0128;d4={5:105.1,6:131.4,7:159.7,8:194.4,9:242.7,10:275.2};dz={5:130.3,6:159.8,7:191.2,8:229.1,9:283.7,10:319.3};d5={5:132.4,6:162.9,7:193.3,8:232.2};Hw={5:157.6,6:191.3,7:224.8,8:266.9};d3={128:5.05,192:5.52,256:9.88};dE={128:6.31,192:7.10,256:11.46};W32_CRT_PREPROC=1.40e17
def K7(G,b):return(_O(b,dz[G])if W23_NOLS64_MODE else d4[G])if(W26_CRT_ON and G in d4)else b
def NH(G,b):return(_O(b,Hw[G])if W23_NOLS64_MODE else d5[G])if(W26_CRT_ON and G in d5)else b
def IE(a,b):return(_O(b,dE[a])if W23_NOLS64_MODE else d3[a])if(W26_CRT_ON and a in d3)else b
Ib={f'w5_polx_{s}_{n}_{m}':v for m,vs in((ei,(2,3,4,5,6,6,6,8,10)),(_s,(5,9,13,17,21,15,18,26,34)))for s in('p','n')for n,v in zip(('t7e','t10e','t14e','t17e','t21e','t10d','t13d','t20d','t27d'),vs)}
def Hl():return(W22_G14_CRT,W25_K2_CRT14_ON,W25_K3_PACK14_ON,W25_K4_ROOTNTT_ON,W23_NOLS64_MODE,W26_CRT_ON,W28_B2_ON,W29_PKT7D_ON,W29_SLAB16_ON,W29_ELL4D_ON_P,W32_B15_ANG_ON,W33_LATB2_ON,W32_COF612_ON,W52_COF_NTT_ON,W54_W43_T8_ON,W54_ELL4D_2S_ON,W54_HM27_SYNC_ON,W54_W30_HONEST_ON,W54_NC147_ON)
def Mu(on):return((ds if W23_NOLS64_MODE else dn)if W25_K2_CRT14_ON else W22_G14_CRT)if on else H7
def Mf(a):return((dc if W25_K2_CRT14_ON else GQ)+(db if W25_K3_PACK14_ON else 0.)+(dq if W25_K4_ROOTNTT_ON else 0.)+(W32_CRT_PREPROC if W26_CRT_ON else 0.)+(W32_COF612_PREPROC if W32_COF612_ON and W25_K2_CRT14_ON and W25_K3_PACK14_ON else 0.))if a else 0.
W23_COF_GAP_MR_ON=Fs;W23_CLAT_VAR_RED_ON=Fs;W23_POOL_MARGIN_ON=Fs;W23_NOLS64_MODE=HE;W24_K2_D5_STRIP69_ON=Fs;W24_K3A_SCANZERO_ON=Fs;W24_K3B_MASK64_ON=Fs;W24_K1A_SNAP_PACK8_ON=Fs;W24_K1B_UNFOLD_PACK8_ON=Fs;da=2415.;d9=2267.;W24_SZ_LT=.1838;W24_SZ_LT_NOLS64=.2660;W24_L1_64=.6697;do=2.1329;dt=3.3305;dp=1.7800;dm=1.7600;cU=_D(cof_d4_scale=1.,cof_d5_scale=1.,sz_lt=H7,b15_a3=H7);dA=_D(clat_delta=0.,clat_nols64_delta=0.,clat_nolse_delta=0.);W23_POOL_MARGIN=.00016;dj=27000.;dk=61000.;dd=16.;W23_CLAT_415=4.3675;W23_CLAT_410=4.3530;W23_CLAT_39=4.2990
def NI(a):return W23_POOL_MARGIN if W23_POOL_MARGIN_ON else a
def NA(a,d,e):return((dt if W23_NOLS64_MODE else do)if(W24_K1A_SNAP_PACK8_ON and a)else W20_B15_SNAP if a else e)
def Mv(v):return W24_L1_64 if W24_K3B_MASK64_ON else v
def _ed(a,fb):return(cU['sz_lt']if cU['sz_lt']is not H7 else((W24_SZ_LT_NOLS64 if W23_NOLS64_MODE else W24_SZ_LT)if W24_K3A_SCANZERO_ON else HQ))if a else fb
def MY(a,fb):return(dp if W24_K1B_UNFOLD_PACK8_ON else HB)if a else fb
def _ee(a,fb):return(dm if W24_K1B_UNFOLD_PACK8_ON else HH)if a else fb
def w24_d5(v,a,L,b):return(v-(d9 if W23_NOLS64_MODE else da))*cU['cof_d5_scale']if(W24_K2_D5_STRIP69_ON and a==8 and L==8 and b==472)else v*cU['cof_d4_scale']if(a==7 and L==7)else v
cZ={}
def N7(t,v,z,y,w,B):
	if w<=0.:return 0.
	if not W23_COF_GAP_MR_ON:return _O(1.,2.*B.Oh(t,v,y,512))*w
	i=(t,v,z,y)
	if i not in cZ:
		A,a,_,b,_,d,_,f,_=B.LR(45.,512);V=t/v;I=Ht(V*A);J=_N(b)
		def tm(k):return a*f[J-I+k]*d[k]if k<I else 0.
		e,g=Ht(2.*A),b_((2.*z/v)*A);h,c=Ht(3.*A),b_((y/v)*A);o=b[I]+_G(tm(k)for k in _R(A,c));j=_G(tm(k)for k in _R(e,g));l=_G(tm(k)for k in _R(h,c))
		def cfu(u):
			if u<=2.:return 0.
			if u<=3.:x=math.log(u-1.);return x/(1.+x)
			x=math.log(u-1.)+_F(0.,(u-3.)*math.log(_F(1.,u-2.))*.5);return x/(1.+x)
		s=_G(tm(k)*cfu((k+1)/A)for k in _R(e,g));r=_G(tm(k)*cfu((k+1)/A)for k in _R(h,c));cZ[i]=(_O(1.,2.*o),_O(1.,2.*j),_O(1.,2.*l),_O(1.,2.*(s+r)))
	q,p,m,n=cZ[i];return q*dd+p*dj+m*dk+n*w
def dg(v):global W24_K2_D5_STRIP69_ON;W24_K2_D5_STRIP69_ON=v
Hv={}
def Fl(aY,aa):
	import hashlib,random,re,stor_bound as SB;from pathlib import Path;br=(Path(aY)/'kernels_w23.s').read_text(encoding=_d);bs=(Path(aY)/_V).read_text(encoding=_d);cq=(Path(aY)/'kernels_w11_cof_b15.s').read_text(encoding=_d);aK=hashlib.sha256((br+bs+cq).encode(_d)).hexdigest()[:16]
	if aK in Hv:return _D(Hv[aK])
	c0=0xdead0000;f=(1<<64)-1;dI=(1<<32)-1;F=random.Random(20261225);C=lambda v:v.to_bytes(8,_b);G8=lambda m,o:_I.from_bytes(m[o:o+8],_b)
	def _st(s):
		a='\n'.join(l.split('//',1)[0]for l in s.splitlines());c=re.findall(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',a);return(not re.search(r'\b[xw]18\b',a),not re.search(r'\badrp\b|\bgot\b',a,re.I),not re.search(r'\b[vqdszh]\d+\b',a),_A(not c or _L(not(_I(d)<=_I(b)<=_I(d)+7)and _I(d)%2==0 and _I(d)<=22 for d,b in c)))
	S,a0=_st(br),_st(bs);c5,c3,cS,bX=_L(x for x in(S[0],a0[0])),_L(x for x in(S[1],a0[1])),_L(x for x in(S[2],a0[2])),_L(x for x in(S[3],a0[3]))
	def _cmp(s):
		a=SB._e(s);return a,*SB._c([l.replace(r'\()','')for l in a if l.endswith(':')or not l.startswith('.')]+['w5_dummy_stub:','br x29','w5_ret_end:',en,'w5_dag_next:',en])
	ex,P,L=_cmp(br);es,P7,L7=_cmp(bs)
	def _rn(d,m,pc,e,sp=524288,tl=H7):
		a=SB.Em(d,m,ps=4,r0=c0)
		for b,c in _E(e):a.x[b]=c
		a.x[30],a.x[31]=c0,sp;return a.run(pc=pc,tally=tl),a
	dX=[(1,0),((1<<64)-1,0),(1<<66,0),((1<<66)+1,1),(1<<123,1),((1<<123)+1,2),(1<<132,2),((1<<132)+1,1),((1<<184)-1,1),(1<<184,3),(1<<202,3),((1<<202)+1,1)];bn=Fs;ay=0
	for v,e in dX:cZ,G=_rn(P,{},L['_w23_cof_gap_filter_asm'],[(v>>(64*k))&f for k in _R(4)]);bn&=(G.x[0]==e);ay=_F(ay,cZ)
	def np_(x):
		x|=1
		while not aa.LE(x):x+=2
		return x
	aH=[np_((1<<62)+F.randrange(1<<61))for _ in _R(4)];a4=[np_((1<<63)+F.randrange(1<<62))for _ in _R(6)]
	def _mr(l,b,g):
		c=Fs;a=0
		for e,h in l:d={4096+8*k:(e>>(64*k))&f for k in _R(b)};i,j=_rn(P,d,L[g],(4096,4224));c&=(j.x[0]==h and _G(d.get(4288+8*k,0)<<(64*k)for k in _R(b))==((1<<(64*b))%e));a=_F(a,i)
		return c,a
	cr,cf=_mr([((1<<132)-1,0),(np_((1<<132)-1000),1),(np_((1<<125)+F.randrange(1<<124)),1),(aH[0]*aH[1],0),(aH[2]*aH[3],0)],3,'_w23_mr3_base2_asm');cu,ce=_mr([((1<<202)-1,0),(np_((1<<202)-1000),1),(np_((1<<188)+F.randrange(1<<187)),1),(a4[0]*a4[1]*a4[2],0),(a4[3]*a4[4]*a4[5],0)],4,'_w23_mr4_base2_asm')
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
	for pv in reversed(aa._j(1<<19)):
		if _gs(pv):
			u.append(pv)
			if _N(u)==69:break
	u.reverse();bS=_G(cv(pv)for pv in u);b6=aa.K4(0,19,aa.JV);c1=b_((b6-bS)/64.);mm=_B(131072);bq,aj,b4,bL=4096,8192,16384,24576
	for ix in _R(23):
		c6,c7,c8=u[3*ix:3*ix+3];be=c6*c7*c8;mm[aj+64*ix:aj+64*ix+8]=C(be)
		for k in _R(1,8):mm[aj+64*ix+8*k:aj+64*ix+8*k+8]=C(_M(2,64*k,be))
		for k,dw in _E(((1<<120)//be,c6,0,c7,0,c8,0,0)):mm[b4+64*ix+8*k:b4+64*ix+8*k+8]=C(dw)
	e2=[0,1,(1<<472)-1,u[0],u[-1],u[0]*u[33]*u[-1]]+[F.randrange(1<<472)for _ in _R(4)]+[(F.randrange(1<<430)|1)*u[5]*u[41]];aA=Fs;b7=[]
	for xv in e2:
		xv&=(1<<472)-1
		for k in _R(8):mm[bq+8*k:bq+8*k+8]=C((xv>>(64*k))&f)
		M,G=_rn(P,mm,L['w23_d5_strip68_u472_asm'],(bq,aj,b4,23,bL),131056);b5=_J(G8(mm,bL+8*i)for i in _R(G.x[0]));ak=_J(pv for pv in u if xv%pv==0);aA&=(b5==ak)
		if not ak:b7.append(M)
	bm=_G(b7)/_N(b7);dM=W24_K2_D5_STRIP69_ON;dg(HE);bT=aa.CY(b6,leaf=8,L=8,c_leaf=22e3,b_leaf=472);bV=aa.CY(b6-bS,leaf=8,L=8,c_leaf=22e3,b_leaf=472);dg(dM);aA&=_A(c1<=1888 and da<=bT-bV-bm*1.05-2. and d9<=bT-bV-(bm+141.)*1.05-2.);aB=Fs;b0=0.;cL=0.
	for av,nl in(('w27_scanzero_12x8_ls64_asm',0),('w27_scanzero_64l_nols64_asm',1)):
		for bf,b9 in((0,0),(1,1),(7,2),(8,1),(8,3),(9,1),(17,2),(2048 if not nl else 512,0)):
			mm=_B(262144);z=bf*64;ak=[];mm[4096:4096+z]=bytes(x_&127 for x_ in F.randbytes(z));d_=(7,)if b9==3 else _J({0,7,63,z-64,z-8,z-1})if b9==1 else _J(F.sample(_R(z),_O(8,z)))if b9==2 else()
			for r in d_:
				if 0<=r<z:mm[4096+r]=128|F.randrange(128);ak.append(12345+r)
			M,G=_rn(P7,mm,L7[av],(4096,bf,196608,12345),262128);b5=[_I.from_bytes(mm[196608+4*i:196608+4*i+4],_b)for i in _R(G.x[0])];aB&=(b5==ak and not any(mm[4096:4096+z]))
			if bf==(2048 if not nl else 512):
				if nl:cL=M/z
				else:b0=M/z
	aB&=_A(W24_SZ_LT>=b0*1.05 and W24_SZ_LT_NOLS64>=cL*1.05);ah=Fs;aZ=0.;bw={};bl=0.
	for nw in(0,1,7,8,13,64,73,192):
		mm=_B(131072);aW,T,aS,aT=4096,12288,24576,40960;K=[F.randrange(1<<64)for _ in _R(nw)];bK=[F.randrange(1<<64)for _ in _R(nw)]
		for i in _R(nw):mm[aW+8*i:aW+8*i+8]=C(K[i]);mm[T+8*i:T+8*i+8]=C(bK[i])
		M,G=_rn(P7,mm,L7['w25_b15_snap_2par_ls64_asm'],(aS,aW,aT,T,nw),131056);bw[nw]=M;ah&=_L(G8(mm,aS+8*i)==K[i]and G8(mm,aS+8*(2*nw-1-i))==K[i]and G8(mm,aT+8*i)==bK[i]and G8(mm,aT+8*(2*nw-1-i))==bK[i]for i in _R(nw))
	for nw in(0,1,2,3,31,32,33,512):
		a8=_B(131072);K=[F.randrange(1<<60)for _ in _R(nw)]
		for i,bH in _E(K):a8[4096+8*i:4104+8*i]=C(bH)
		dD,_=_rn(P,a8,L['w28_b15_snap_pack8_nols64_asm'],(24576,4096,nw),131056);ah&=_L(G8(a8,24576+8*i)==K[i]and G8(a8,24576+8*(2*nw-1-i))==K[i]for i in _R(nw))
		if nw==512:bl=2.*dD/nw
	aZ=(bw[192]-bw[64])/128.;ah&=_A(do>=aZ*1.05 and dt>=_z(bl*1.05,4));_uok,bZ,cI=__import__('v25_verify').w52_b15_unfold_emu(SB,P7,L7,F,C,G8,c0);cG=_A(_uok and dp>=bZ and dm>=cI);aO=Fs;bA=0
	for bz,S,a0 in((0,4096,4096),(1,4096,4096),(9,4096,4096),(1024,4096,4096),(135,-4096,8192)):
		mm=_B(262144);aD,dy=4096,98304
		for dB in _R(65536,196608,53):mm[dB]=F.randrange(256)
		a9=_B(mm);cM=35
		for aq in _R(bz):
			bh=dy+F.randrange(4096);mm[aD+8*aq:aD+8*aq+8]=C(bh)
			for cB in(0,S,S+a0):a9[bh+cB]=(a9[bh+cB]+cM)&255
		ea,G=_rn(P7,mm,L7['_w26_b15_apply_c3_fused_ls64_asm'],(aD,aD+8*bz,cM,S&f,a0&f),262128);aO&=(G.x[31]==262128 and mm[65536:196608]==a9[65536:196608])
		if bz==1024:bA=ea
	aO&=_A(aa.W15_B15_APP_C3>=(bA/3072.)*1.05);B=SB.main();ct=_A(W24_L1_64>=.6696 and B['ok']and B[_r]<64. and B['emitter_log2']<64. and B[_v]<64. and B[_i]<100.);H=_C(a_*3*(1<<51)+1 for a_ in(25,45,55,62,68,73,103,127,132,139,145,153,158,187));assert _L(aa.LE(q)for q in H)and tuple(H)==tuple(globals()['di']);a7=1
	for dv in H:a7*=dv
	aV=[a7//q for q in H];dW=[_M(aV[i],-1,H[i])for i in _R(14)];dU=[((1<<120)+q-1)//q for q in H];aU=a7-(a7>>50)-1;ac=[0,1,(1<<384)-1,aU,aU-1,a7//2]+[F.randrange(aU+1)for _ in _R(8)];mc={};Y,af,a2,a3,ci=65536,131072,196608,262144,327680
	def _w14(a,c):
		for b in _R(14):mc[a+8*b]=(c>>(64*b))&f
		mc[a+112]=mc[a+120]=0
	for i in _R(14):mc[a2+8*i]=dU[i];_w14(a2+128+128*i,i*a7)
	bp=[(i<<60)+16777216 if i<14 else(14<<60)+((i-14)<<48)for i in _R(17)]
	for i in _R(17):mc[a3+8*i]=bp[i]
	for j,Xv in _E(ac):
		bB=[]
		for i in _R(14):bG=((Xv%H[i])*dW[i])%H[i];mc[af+(14*j+i)*8]=bG;c2=bG&((1<<52)-1);dS=bG>>52;bB.append(dS);_w14(bp[i]+(c2<<7),c2*aV[i])
		for g,(a_,cX)in _E(((0,(6,7,7,7,7)),(5,(7,8,8,8,8)),(10,(8,8,8,9)))):
			cW=0;cN=0
			for kk,dE in _E(cX):cN|=(bB[a_+kk]<<cW);cW+=dE
			_w14(bp[14+g]+(cN<<7),_G((bB[a_+kk]<<52)*aV[a_+kk]for kk in _R(_N(cX))))
	cT={};_rn(P7,mc,L7[_U],(Y,_N(ac),af,a2,a3),ci,cT);ed=L7[ep];ee=L7['.Lw32c14_t1'];aC=_G(c for pc,c in cT.items()if ed<=pc<ee)/_N(ac);co=_z(aC*1.05,2);dF=_G(mc.get(Y+8*l_,0)<<(64*l_)for l_ in _R(6*_N(ac)+8))==_G(Xv<<(384*j)for j,Xv in _E(ac));_rn(P7,mc,L7[_U],(Y+16384,8,af,a2,a3),ci);dC=_G(mc.get(Y+16384+8*l_,0)<<(64*l_)for l_ in _R(6*8+8))==_G(Xv<<(384*j)for j,Xv in _E(ac[:8]));cD=_A(dF and dC and aC>=410. and co<=dn and _z((aC+114.)*1.05,2)<=ds and SB.W25_K2_B==128*d6 and SB.W25_K2_B>=128*d6 and dc>=144.*d6 and B['crt14_node_log2']<64.);aR=[0,1,(1<<384)-1,(1<<55)-1,1<<55]+[F.randrange(1<<384)for _ in _R(3)];E={};aX=[0x100000000000000+k*(1<<54)for k in _R(14)]
	for i in _R(14):E[a3+16*i]=H[i];E[a3+16*i+8]=(1<<64)//H[i];E[a2+8*i]=aX[i]
	for j,Xv in _E(aR):
		for l_ in _R(6):E[af+(6*j+l_)*8]=(Xv>>(64*l_))&f
		for k in _R(7):
			aF=(Xv>>(55+47*k))&((1<<47)-1);cj,ck=aX[k]+(aF<<6),aX[7+k]+(aF<<6)
			for i in _R(7):E[cj+8*i]=(aF*_M(2,55+47*k,H[i]))%H[i];E[ck+8*i]=(aF*_M(2,55+47*k,H[7+i]))%H[7+i]
			E[cj+56]=E[ck+56]=0
	cU={};_rn(P7,E,L7['w25_pack14_p51_priv47_u384_ls64_asm'],(Y,af,_N(aR),a2,a3),524288,cU);bI=L7[eo];e3=_P(pc for pc in _R(bI,_N(P7))if P7[pc]==('b.ne',bI));ax=_G(c for pc,c in cU.items()if bI<=pc<=e3)/_N(aR);cp=_z((ax/14.)*1.05,4);bN=_A(_L(0<=E.get(Y+(14*j+i)*8,-1)<2*H[i]and E.get(Y+(14*j+i)*8,-1)%H[i]==Xv%H[i]for j,Xv in _E(aR)for i in _R(14))and ax>=200. and cp<=dl and _z((ax/14.+3.)*1.05,4)<=dr and SB._dl==14*64*(1<<47)and db>=24.*14.*(1<<47));cq=(Path(aY)/'kernels_w11_cof_b15.s').read_text(encoding=_d);J=H[0];I=2
	while _M(I,(J-1)//2,J)==1 or _M(I,(J-1)//3,J)==1:I+=1
	def _nt(i,iv_=HE):
		e=_N(i);a=list(i);c=0
		for b in _R(1,e):
			f=e>>1
			while c&f:c^=f;f>>=1
			c^=f
			if b<c:a[b],a[c]=a[c],a[b]
		d=2
		while d<=e:
			h=_M(I,(J-1)//d,J);h=_M(h,J-2,J)if iv_ else h
			for b in _R(0,e,d):
				k=1;j=d>>1
				for g in _R(j):l,m=a[b+g],(a[b+g+j]*k)%J;a[b+g],a[b+g+j]=(l+m)%J,(l-m)%J;k=(k*h)%J
			d<<=1
		return[(n*_M(e,J-2,J))%J for n in a]if iv_ else a
	cJ=[F.randrange(1<<24)for _ in _R(28)]+[0]*36;cQ=_nt(cJ);cP=_M(I,(J-1)//64,J);e7=_M(cP,J-2,J);e4=(J+1)//2;cw=Fs
	for _ in _R(4):
		bC=[F.randrange(1<<24)for _ in _R(32)];e9,e8=_nt(bC),_nt([(bC[k_]*_M(cP,k_,J))%J for k_ in _R(32)]);c9=[(cQ[2*k_]*e9[k_])%J for k_ in _R(32)],[(cQ[2*k_+1]*e8[k_])%J for k_ in _R(32)];e5,e6=_nt(c9[0],Fs),_nt(c9[1],Fs);a9=[0]*64
		for aq in _R(28):
			for ar in _R(32):a9[aq+ar]+=cJ[aq]*bC[ar]
		cw&=([((e5[k_]-_M(e7,k_,J)*e6[k_])*e4)%J for k_ in _R(32)]==a9[32:64])
	bU,bQ=b_(382*(1<<50)/64.),b_(472*(1<<8)/64.);cC=_A(cw and'_w10_4ary_zpad_dif2_ls64_asm'in cq and'_w10_4ary_oprun_dit2_ls64_asm'in cq and b_(aa.K4(0,HG,aa.Jd)/64.)<=bU and b_((aa.K4(0,19.,aa.JV)-1310.44)/64.)<=bQ and dq>=aa.Ab(2*bU+64,1.,0.,.5,0.,0.,1.,0.)+aa.Ab(2*bQ+64,1.,0.,.5,0.,0.,1.,0.)and SB.W25_K4_B==10*(3<<50)*8+10*2048*8);az=_A(aa.J1>=4.13 and _N(cY)==4 and _N(Hd)==4);b8,w=aa.Jc,.455
	for dQ,(_,aJ,_,_,bO)in cl.items():
		az&=(.75*bO<=c_[dQ]<bO)
		for A,D in((w,w),(.4549999,.4550001),(w,.4550001),(.1,.85),(w,.85),(0.,.85),(0.,w)):a5,cx,a6,cy=aJ/w,w/aJ,aJ/(b8-w),(b8-w)/aJ;az&=((0. if A<=0. else Ht(A*a5)*cx if A<w else w+Ht((A-w)*a6)*cy)<=A+1e-12 and(w if D==w else _O(w,b_(D*a5)*cx)if D<w else _O(b8,w+b_((D-w)*a6)*cy))>=D-1e-12)
	bM=(ei,_s);bo=_L(f'w5_dl3_{t}_{s}'in L and f'.L_w5_dl3_{t}_{s}_p'in L and f'.L_w5_dl3_{t}_{s}_u'in L for t in'666_11 655_11 555_11 554_11 544_11 444_11 444_10 443_10 443_8 433_10 433_8 333_10 333_9 333_8 332_8 332_7 322_8 322_7 222_7 8k'.split()for s in bM)
	def _dc(s):a=f'.L_w5_dl3_8k_{s}_';b0=L[a+'001']-(L[a+'m']+9);b1=L[a+'01']-L[a+'001'];b2=L[a+'011']-L[a+'01']-2;b3=L[a+'1']-L[a+'011'];b4=L[a+'101']-L[a+'1']-4;b5=L[a+'11']-L[a+'101'];b6=L[a+'111']-L[a+'11']-2;b7=L[a+'t']-L[a+'111'];d=L[a+'m']-L[a+'p'];e=7+(L[a+'111']-L[a+'11']-b7);return b_(((.955*((54+2*e+b0+b1+b2+b3+b4+b5+b6+b7)/8.)+.045*d)*1.05)*1e4)/1e4
	cF,dN=_dc(ei),_dc(_s);bo&=_A(20.5970<=cF<=HT and 23.7470<=dN<=Gl and cF<=K3L and dN<=K3N and M5>=19.5890 and KV>=21.6890 and df(P,L,('w5_dl3_8k_ls64','w5_dl3_8k_nols64','v4300_k3_s4_ls64','v4300_k3_s4_nols64','v5050_dl3_s4_ls64','v5050_dl3_s4_nols64'),L['w5_dummy_stub'])[0]);cb=lambda v:(v&f)-((1<<64)if(v&f)>=(1<<63)else 0);ao='w28_upper_lut22_batch_';b2,bR=L[f'.L_{ao}ls64_s']-L[f'.L_{ao}ls64_m'],L[f'.L_{ao}nols64_s']-L[f'.L_{ao}nols64_m'];b1=_z((b2-.91)*1.05,4);a1=_A(b2==18 and bR==20 and b1<=HX and _z((b2-2.5)*1.05,4)<=HR and _z((bR-.91)*1.05,4)<=H4);b3,dP=1200000<<26,1<<50;cm=((10,1<<36,1<<34,-(1<<33),1<<32,b3,(5<<32)+0x70000000,(5<<32)+0x70000800,1<<31,256,512,17,34),(20,1<<36,(1<<36)+(1<<33),-(1<<34),1<<32,b3,(3<<32)+0x40000000,(3<<32)+0x40000800,1<<30,768,1024,51,68),(30,(1<<38)-100,1<<32,-(1<<34),1<<33,b3,(7<<32)+536870912,(7<<32)+536872960,1<<31,1280,1536,85,102),(40,1<<37,1<<35,-(1<<34),1<<33,dP,(9<<32)+0x50000000,(9<<32)+0x50000800,1<<31,1792,2048,119,136));bY=[];bJ=set()
	for bi in cm:
		dx,au,dT,dL,ch,bP,dO,dR,aE,dJ,dK,cz,cA=bi;N,xv,aG,aI,ai,al,am=au-dT,dx,dO,dR,dJ,dK,dL;cE=(((au+(1<<23))&(-(1<<38)&f))!=0)or(((au*bP)>>64)>=(1<<22))
		if N<0:
			while N<0 and am<0:xv+=1;aG-=aE;aI-=aE;ai=(ai+cz)&f;al=(al+cA)&f;N-=am;am+=ch
			if N<0:continue
			cE=Fs
		while N>=0:
			ca=au if(cE and N>au)else N;ix=(ca*bP)>>64
			if ix>=(1<<22):bW=ix>>6;bJ.add(bW);ba=(math.isqrt((bW+1)<<52)+1)<<3
			else:bJ.add(ix);ba=math.isqrt((ix+1)<<52)+1
			A,D=cb((aG-ba)&f)>>32,cb((aI+ba)&f)>>32
			if A<=D:bY.append((A&f,D&f,xv&f,ca&f,aI&f,ai&f,al&f,aG&f))
			xv+=1;aG-=aE;aI-=aE;ai=(ai+cz)&f;al=(al+cA)&f;N-=am;am+=ch
	for s in bM:
		bE={16777216+8*ix:math.isqrt((ix+1)<<52)+1 for ix in bJ}
		for eb,bi in _E(cm):
			for dh,bH in zip((8,16,24,32,40,48,56,64,80,88,96,104,112),bi):bE[4096+120*eb+dh]=bH&f
		_,cO=_rn(P,bE,L[ao+s],(4096,4,16777216,0x80000000),0x90000000);a1&=([_C(bE.get(0x80000000+64*k+8*j,0)for j in _R(8))for k in _R(cO.x[0])]==bY and cO.x[0]>=30)
	a1&=(abs((L['.L28d8']-L['.L28d64']-2)/256.-12.)<1e-9 and dG>=.25)
	for c4 in(0,1,7,8,25,2048,2055):
		V=_B(131072);U=_B(4096)
		for i in _R(c4):r=(i*37+11)&4095;V[4096+8*i:4104+8*i]=C(65536+r);U[r]=(U[r]+19)&255
		_rn(P,V,L['w28_e8_owner_drain_nols64'],(4096,c4,19),131056);a1&=(V[65536:69632]==U)
	n=a1
	for by,av in(('f','w28_b15_build_batch_fwd_nols64'),('r','w28_b15_build_batch_rev_nols64')):
		for an,y in((64,16),(19,11),(1,5)):
			mm={};bk,cK,bj=4096,16384,131072
			for R in _R(an):
				W=cK+R*256;mm[bk+8*R]=W if by=='f'else W+8*y
				for ab in _R(y):mm[W+8*ab]=bj+(R*y+ab)*64
			G=SB.Em(P,mm,ps=4,r0=c0);G.x[0],G.x[1],G.x[2],G.x[3],G.x[30],G.x[31]=bk,an,36864,y,c0,589824;cV=[0xCAFE000000000011+i*65537 for i in _R(11)]
			for i,_vv in _E(cV):G.x[19+i]=_vv
			M=G.run(pc=L[av]);n&=(G.x[31]==589824 and _L(G.x[19+i]==_vv for i,_vv in _E(cV)))
			for R in _R(an):
				W=cK+R*256;n&=(mm[bk+8*R]==(W+8*y if by=='f'else W))
				for ab in _R(y):bx=ab if by=='f'else(y-1-ab);n&=(mm[W+8*bx]==bj+(R*y+bx)*64+8 and mm[bj+(R*y+bx)*64]==36864+ab)
			if(an,y)==(64,16):n&=(M/(an*y)*1.05<=GH)
	V=_B(131072);U=_B(4096)
	for i in _R(512):r=(i*29+7)&4095;V[4096+8*i:4104+8*i]=C(65536+r);U[r]=(U[r]+13)&255
	M,_=_rn(P,V,L['w28_s4_owner_drain_nols64'],(4096,512,13),131056);n&=(V[65536:69632]==U and M/512.*1.05<=dH);aL=Fs;eh,el,ej,ek=1<<16,2<<16,3<<16,4<<16;aw=F.randrange
	for G_,T_,un,bp_,gr_ in((5,128,0,48,((0,1,2),(3,4))),(6,192,0,48,((0,1,2),(3,4,5))),(7,192,0,48,((0,1,2,3),(4,5,6))),(8,192,0,48,((0,1,2,3),(4,5,6,7))),(9,256,0,47,((0,1,2),(3,4,5),(6,7,8))),(10,256,0,47,((0,1,2),(3,4,5),(6,7,8,9))),(5,127,1,48,((0,1,2),(3,4))),(6,179,1,48,((0,1,2),(3,4,5))),(7,191,1,48,((0,1,2,3),(4,5,6))),(8,211,1,48,((0,1,2,3),(4,5,6,7)))):
		U_=f'_w32_crt{G_}_priv{bp_}_{"unalign"if un else f"u{T_}"}_ls64_asm';Q_=aa.IN[:G_];Pp=math.prod(Q_);er=[Pp//q for q in Q_];iv_=[_M(er[i],-1,Q_[i])for i in _R(G_)];eu=[((1<<120)+q-1)//q for q in Q_];bD=Pp-(Pp>>50)-1;eq,nl=(64,8)if un or G_<=8 else(128,10);es_=[((Q_[i]-1)>>bp_).bit_length()for i in _R(G_)]
		def _rc(c):
			m={};d=lambda ad,v:[m.__setitem__(ad+8*l,(v>>(64*l))&f)for l in _R(nl)]
			for a in _R(G_):m[ej+8*a]=eu[a];d(ej+128+eq*a,a*Pp);m[ek+8*a]=(1<<56)+a*(1<<50)
			for gi in _R(_N(gr_)):m[ek+8*(G_+gi)]=(1<<58)+gi*(1<<50)
			for j,xv in _E(c):
				tp=[]
				for a in _R(G_):b=(xv%Q_[a]*iv_[a])%Q_[a];m[el+(G_*j+a)*8]=b;lo=b&((1<<bp_)-1);tp.append(b>>bp_);d(m[ek+8*a]+lo*eq,lo*er[a])
				for gi,grp in _E(gr_):
					ix=sh=va=0
					for ii in grp:ix|=tp[ii]<<sh;sh+=es_[ii];va+=(tp[ii]<<bp_)*er[ii]
					d(m[ek+8*(G_+gi)]+ix*eq,va)
			e,_=_rn(P,m,L[U_],(eh,_N(c),el,ej,ek)+((T_,)if un else()));return _G(m.get(eh+8*l,0)<<(64*l)for l in _R((_N(c)*T_+512)//64+4 if un else(T_//64)*_N(c)+8))==_G(xv<<(T_*j)for j,xv in _E(c)),e
		cc=[0,1,bD,(1<<T_)-1]+[aw(bD+1)for _ in _R(4)];T,bt=_rc(cc);bb,bu=_rc(cc+[aw(bD+1)for _ in _R(8)]);aL&=(T and bb and(bu-bt)/8.*1.05<=(d5[G_]if un else d4[G_]))
	for U_,T_,G_,sp_ in(('_w32_pack_priv45_u128_g5_ls64_asm',128,5,((58,45),(103,25))),('_w32_pack_priv45_u192_g8_ls64_asm',192,8,((57,45),(102,45),(147,45))),('_w32_pack_priv40_u256_g10_ls64_asm',256,10,((56,40),(96,40),(136,40),(176,40),(216,40)))):
		S2=T_//64;Q_=aa.IN[:G_]
		def _rp(b):
			a={}
			for ti in _R(_N(sp_)):
				a[ej+8*ti]=(1<<56)+ti*(1<<50)
				if G_>8:a[ej+40+8*ti]=(1<<58)+ti*(1<<50)
			for j,w in _E(b):
				for c in _R(S2):a[el+(S2*j+c)*8]=(w>>(64*c))&f
				for ti,(sh,bw)in _E(sp_):
					ck=(w>>sh)&((1<<bw)-1);b0=a[ej+8*ti]+(ck<<6)
					for i in _R(_O(8,G_)):a[b0+8*i]=ck*_M(2,sh,Q_[i])%Q_[i]
					if G_>8:
						b1=a[ej+40+8*ti]+(ck<<4)
						for i in _R(2):a[b1+8*i]=ck*_M(2,sh,Q_[8+i])%Q_[8+i]
			d,_=_rn(P,a,L[U_],(eh,el,_N(b),ej));return _L(0<=a.get(eh+(G_*j+i)*8,-1)<2*S2*Q_[i]and a.get(eh+(G_*j+i)*8,-1)%Q_[i]==w%Q_[i]for j,w in _E(b)for i in _R(G_)),d
		cH=[0,1,(1<<T_)-1,(1<<sp_[0][0])-1,1<<sp_[0][0]]+[aw(1<<T_)for _ in _R(3)];T,bt=_rp(cH);bb,bu=_rp(cH+[aw(1<<T_)for _ in _R(16)]);aL&=(T and bb and(bu-bt)/(16.*G_)*1.05<=d3[T_])
	for s_,f_,cp_ in(('w32_b15_unfold_full8_ls64_asm',1,.8480),('w48_b15_unfold_hi_ls64_asm',1,W32_U_F8),('w32_b15_unfold_8tab_dir_asm',0,W32_U_8T)):
		for fq,ni,dn_ in((1009,512,0.),(101,73,.2),(257,131,.1)):
			cm=_B(393216);bt,pt,pl,sc=16384,4096,196608,262144;st=251 if dn_==0. else aw(1,fq//2+1);lp=aw(1,25);rc=0;tb=[[[]for _ in _R(fq)]for _ in _R(8)]
			for t in _R(8):
				for j in _R(fq):
					if dn_>0 and F.random()<dn_:
						cn=F.choice((1,2,8));ar=[sc+aw(4096)for _ in _R(cn)];ps=rc
						for dv in ar:cm[pl+8*rc:pl+8*rc+8]=C(dv);rc+=1
						tb[t][j]=ar;o=(bt+64*j+8*t)if f_ else(bt+t*8192+8*j);cm[o:o+8]=C((ps<<16)|cn)
			if not f_:
				for t in _R(8):cm[pt+8*t:pt+8*t+8]=C(bt+t*8192)
			e0=aw(fq);gg=e0;ex_=_B(4096)
			for _ in _R(ni):
				for t in _R(8):
					for dv in tb[t][gg]:ex_[dv-sc]=(ex_[dv-sc]+lp)&255
				gg=(gg+st)%fq
			op,ge=_rn(P7,cm,L7[s_],(e0,st,fq,ni,bt if f_ else pt,pl,lp),393200);aL&=(ge.x[0]==gg and cm[sc:sc+4096]==ex_)
			if dn_==0.:aL&=(op/(16.*ni)*1.05<=cp_)
	eS=SB._e((Path(aY)/'kernels_w11_dmr.s').read_text(encoding=_d));i4=_P(i for i,l in _E(eS)if l=='_w20_strip2_asm:');P4,L4=SB._c([l.replace(r'\()','')for l in eS[i4:]if l.endswith(':')or not l.startswith('.')]);m4=0
	for i4 in _R(12):
		p1,p2=np_(aw(1<<200)),np_(aw(1<<200));n4=p1*p2*(aw(1<<55)|1)
		while n4.bit_length()>472 or n4%2==0:n4=p1*p2*(aw(1<<48)|1)
		rv=aw(1,n4)
		if i4%2==0:rv=rv//p1*p1
		ni=(-pow(n4&f,-1,1<<64))&f;rm=rv*_M(2,512,n4)%n4;d4_={}
		for k4 in _R(8):d4_[4096+8*k4]=(n4>>(64*k4))&f;d4_[8192+8*k4]=(rm>>(64*k4))&f
		op,_=_rn(P4,d4_,L4['_w20_srt_leaf_472_asm'],(12288,4096,8192,ni));aL&=(_G(d4_.get(12288+8*k4,0)<<(64*k4)for k4 in _R(8))==math.gcd(_M(rv,64,n4),n4));m4=_F(m4,op)
	aL&=(m4*1.05<=H2)
	w9=Fs;f5=L7.get('.Lqj',-1)*4;f6={};eQ=[]
	if f5<0:w9=HE
	else:
		for aQ in es:
			aQ=aQ.replace(r'\()','')
			if aQ.startswith('.long .Lq'):
				for dV in aQ[6:].split(','):cd=dV.strip().split('-')[0];f6[f5+4*_N(eQ)]=((L7[cd]-L7['.Lqj'])*4)&dI;eQ.append(L7[cd]*4)
		w9&=(_N(eQ)==216 and _L(_rn(P7,f6,L7['w30_polx_7d_get_stub_ptr'],(g1,))[1].x[0]==(eQ[g1]if g1<216 else 0)for g1 in list(_R(0,216,3))+[0,1,214,215,216,217,9999,1<<60]));f7=(('c6',(6,),11,13),('c5',(5,),10,12),('c41',(4,1),12,16),('c4',(4,),8,10),('c32',(3,2),12,16),('c31',(3,1),11,15),('c3',(3,),7,9),('c22',(2,2),10,14),('c211',(2,1,1),13,19),('c21',(2,1),9,13),('c2',(2,),5,7),('c13',(1,1,1),12,18),('c12',(1,1),8,12),('c11',(1,),4,6))
		for fo,eW,fp in((0,ei,3),(1,_s,6),(2,'v80',6)):
			for eX,Z in(('p',1),('n',-1)):
				for f8,(f9,fq,fr,fs)in _E(f7):
					ft,fu,fv,fw=f7[(f8+5)%14];Q,ae=4325376,0x33AA000050000;mm={};eY=327680;fa={}
					for eR,(s_,g_)in _E(((f'w30_{eX}_{f9}d_{eW}',fq),(f'w30_{eX}_{ft}e_{eW}',fu))):
						eJ=[L7[s_]*4]
						for gi,gl in _E(g_):
							oa=8*(1+eR*4+gi);bk=(Q+Z*oa)&f;ba=4587520+256*(eR*4+gi);mm[bk]=ba;eJ.append(oa);_9b=[]
							for hi in _R(gl):ov=8448+37*(eR*16+gi*7+hi);eJ.append(ov);_9b.append((ae+Z*ov)&f)
							fa[bk]=(ba+8*gl,_9b)
						while _N(eJ)<8:eJ.append(0)
						for wi,wv in _E(eJ):mm[eY+64*eR+8*wi]=wv
					eB=SB.Em(P7,mm,ps=4,r0=c0)
					for wi in _R(8):eB.x[wi]=mm[eY+8*wi]
					eB.x[9]=eY;ev={r_:0xC0DE000000000000|(r_<<16)|f8 for r_ in _R(10,31)};ev[21],ev[12],ev[13],ev[19],ev[26],ev[27],ev[24],ev[25],ev[29],ev[30]=8,16,24,32,40,48,Q,ae,c0,c0
					for r_,rv in ev.items():eB.x[r_]=rv
					eB.x[31]=2096896;M=eB.run(pc=L7[f'w30_{eX}_{f9}d_{eW}']);fx=(fs+fw)if fo==2 else(fr+fv);w9&=(M==fx+fp+1 and eB.x[31]==2096896 and _L(eB.x[r_]==rv for r_,rv in ev.items())and _L(mm.get(bk)==_9p2 and[mm.get(_9p2-8*(_N(_9b)-k))for k in _R(_N(_9b))]==_9b for bk,(_9p2,_9b)in fa.items()))
		fb=_P(i for i,l in _E(eS)if l=='w22_dl3_fast_w9:');fy=_P(i for i in _R(fb+1,_N(eS))if eS[i]==en)+1;fz=lambda l:re.sub(r'#\(([^)]+)\)',lambda m:'#'+str(globals()['dD'](m.group(1))),l.replace(r'\()',''));Pd,Ld=SB._c([fz(l)for l in eS[fb:fy]if l.endswith(':')or not l.startswith('.')]+[l.replace(r'\()','')for l in es if l.endswith(':')or not l.startswith('.')]+['w30_e:','br x29']);ew=_B(2<<20);wb=lambda a,v:ew.__setitem__(slice(a,a+8),(v&f).to_bytes(8,_b));ww=lambda a,v:ew.__setitem__(slice(a,a+4),(v&dI).to_bytes(4,_b));eK,fc,eT,eU,eV,eL,eC=4096,8192,16384,65536,262144,1179648,1441792
		for k,v in((0,1<<28),(8,2<<28),(12,3<<28),(16,1<<28),(20,2<<28),(24,2<<28),(28,1<<28)):ww(eK+k,v)
		for h in _R(8):wb(eK+64+16*h,64);wb(eK+72+16*h,256);wb(eT+16*h,20480);wb(eT+16*h+8,eT)
		wb(eK+192,eU);ew[eV:eV+64*16384]=(C(Ld['w30_e']*4)+bytes(56))*16384;ew[eU:eU+8*16384]=b''.join(C(eV+64*i)for i in _R(16384));Q0=eV+64*128;wb(eU+8*(16<<8),Q0)
		for i,v in _E((Ld['w30_p_c6d_ls64']*4,8,16,32,48,64,80,96)):wb(Q0+8*i,v)
		for i,v in _E((Ld['w30_p_c32e_ls64']*4,16,112,128,144,24,160,176)):wb(Q0+64+8*i,v)
		for i in(1,2,3):wb(eL+8*i,eC+i*256)
		for k,v in((8,1<<36),(24,1<<37),(32,1<<28),(64,eL),(72,9437184),(80,eT)):wb(fc+k,v)
		eE=SB.Em(Pd,ew,ps=4,r0=c0);eE.x[0],eE.x[1],eE.x[2],eE.x[30],eE.x[31]=eK,fc,1,c0,2096896;eE.run(pc=Ld['w22_dl3_fast_w9']);_cw9=(.955*((Ld['.L33']-Ld['.L3m']+9+Ld['.L32']-Ld['.L33']+7+Ld['.L34']-Ld['.L32']+9+Ld['.L31']-Ld['.L34']+5+Ld['.L36']-Ld['.L31']+9+Ld['.L35']-Ld['.L36']+7+Ld['.L37']-Ld['.L35']+9+Ld['.L3t']-Ld['.L37'])/8.)+.045*(Ld['.L3m']-Ld['.L3p']))*1.05;w9&=(21.0367<=_cw9<=HT_W9 and _cw9+3.15<=Gl_W9 and G8(ew,eL+8)==eC+304 and G8(ew,eL+16)==eC+536 and G8(ew,eL+24)==eC+784 and[G8(ew,eC+256+8*k)for k in _R(6)]==[9437200+16*k for k in _R(6)]and[G8(ew,eC+512+8*k)for k in _R(3)]==[9437296+16*k for k in _R(3)]and[G8(ew,eC+768+8*k)for k in _R(2)]==[9437344+16*k for k in _R(2)])
	_,fd,fe=_cmp((Path(aY)/'kernels_pt.s').read_text(encoding=_d));ez=_B(262144);eZ=[F.randrange(1<<37)for _ in _R(12)];eF=[F.randrange(1<<37)for _ in _R(16)];e_=[(4096+k,8192+3*k)for k in _R(48)];f0=[[]for _ in _R(64)];eA=0
	for _ql in _R(12):
		ez[4096+8*_ql:4104+8*_ql]=_ql.to_bytes(4,_b)+(4).to_bytes(4,_b);ez[12288+8*_ql:12296+8*_ql]=C(eZ[_ql])
		for _ in _R(4):
			eD=F.randrange(16);ez[8192+2*eA:8194+2*eA]=eD.to_bytes(2,_b);ez[24576+16*eA:24592+16*eA]=C(e_[eA][0])+C(e_[eA][1])
			if eZ[_ql]+eF[eD]<=(1<<38):f0[_O(63,(eZ[_ql]+eF[eD])>>32)].append(e_[eA])
			eA+=1
	for eD in _R(16):ez[16384+8*eD:16392+8*eD]=C(eF[eD])
	fA,fB=_rn(fd,ez,fe['w30_pt16_cell_1pass_ls64_asm'],(4096,12,8192,12288,16384,20480,21504,6),258048);fC,fD=_rn(fd,ez,fe['w30_pt16_walk_pack_ls64_asm'],(20480,64,21504,24576,32768,40960),258048);f1=_G(_N(_bk)for _bk in f0);ff=[];fg=0;fh=[]
	for _bk in f0:fg+=_N(_bk);ff.append(fg);fh.extend(reversed(_bk))
	w9&=(fB.x[0]==f1 and fD.x[0]==f1 and fA+fC<=1672 and[_I.from_bytes(ez[40960+4*k:40964+4*k],_b)for k in _R(64)]==ff and[(G8(ez,32768+16*k),G8(ez,32776+16*k))for k in _R(f1)]==fh)
	for _nc,_sb,_bc_,_hi in((48,8,1<<34,0),(72,9,1<<34,0),(114,10,1<<34,0),(128,11,1<<34,0),(128,12,1<<34,0),(48,8,0,2),(72,9,0,2),(114,10,0,2),(128,11,0,2),(128,12,0,2),(1,11,3<<36,1),(1,12,3<<36,1),(1,12,1<<38,1)):
		_nb=1<<_sb;_bf=_B(0x80000);_ct,_is,_bc=(0,1<<46,0)if _hi==2 else(1<<20,1<<40,_bc_);_bks=[[]for _ in _R(_nb)]
		for _k,_p in _E((0x8000,0x10000,0x18000,0x20000,0x30000)):_bf[0x40000+8*_k:0x40008+8*_k]=C(_p)
		for _ti in _R(_nc):
			_xv=(math.isqrt(F.randrange(1<<38)<<18)<<13)*(1 if _ti&1 else-1)if _hi==2 else(0 if _hi else F.randrange(-(1<<28),1<<28));_dv=0xA000000000000000|(_ti*0x10001+1);_bf[0x1000+8*_ti:0x1008+8*_ti]=C(_xv&f);_bf[0x4000+8*_ti:0x4008+8*_ti]=C(_dv);_ax=abs(_xv);_cs=_bc if _ax<=_ct else _bc+((((_ax-_ct)>>13)**2*_is)>>64)
			if _cs<=(1<<38):_bks[_O(_nb-1,_cs>>(38-_sb))].append(_dv)
		_ir,_em=_rn(fd,_bf,fe['w49_pt16_fused_ls64_asm'],(0x1000,0x4000,_nc,_ct,_is,_bc,_sb,0x40000),0x7f000);_tk=_G(_N(_bk)for _bk in _bks);_pf=[];_ac=0;_oe=[]
		for _bk in _bks:_ac+=_N(_bk);_pf.append(_ac);_oe.extend(reversed(_bk))
		w9&=(_em.x[0]==_tk and _ir*1.05<=30.0*_nc+1.52*_nb and(_hi!=2 or _G(1 for _bk in _bks if _bk)*4>=3*_nc)and[_I.from_bytes(_bf[0x10000+4*k:0x10004+4*k],_b)for k in _R(_nb)]==_pf and[G8(_bf,0x8000+8*k)for k in _R(_tk)]==_oe)
	w9&=df(P,L,('v5050_dl3_s4_ls64','v5050_dl3_s4_nols64'),L['w5_dummy_stub'],H7,(('w5220_h3_chord_setup_ls64_asm',M5),('w5220_h3_chord_setup_nols64_asm',KV)))[0]
	w32=Fs
	_w52=__import__('v25_verify').w52_cof_emu(cq,H,W32_Q14,W52_U_DI,W52_U_HI,W52_G3_DI,W52_G3_HI,W52_G9,W52_GA,W52_GB,W52_G5,W52_GC,W52_U64_LO,W52_U64_DI,W52_U64_HI)
	du=_A(c5 and c3 and cS and bX and bn and ay<=dd and cr and cf*1.05<=dj and cu and ce*1.05<=dk and W23_POOL_MARGIN>=.00016 and aA and aB and ah and cG and aO and ct and cD and bN and cC and az and bo and a1 and n and aL and w9 and w32 and _w52);cg=_D(ok=du,sha16=aK,no_x18=c5,no_adrp=c3,no_simd=cS,no_ls64_overlap=bX,gf_ok=bn,gf_max_ops=ay,mr3_ok=cr,mr3_max_ops=cf,mr4_ok=cu,mr4_max_ops=ce,w24_d5_ok=aA,w24_d5_r=c1,w24_d5_raw=_z(bm,2),w24_sz_ok=aB,w24_sz_billed=_z(b0*1.05,4),w24_snap_ok=ah,w24_snap_2x=_z(aZ*1.05,4),w24_snap_nols64=_z(bl*1.05,4),w24_u5_ok=cG,w24_sz12_w=_z(bZ,4),w24_sz3_w=_z(cI,4),w26_b1c3_ok=aO,w26_b1c3_billed=_z((bA/3072.)*1.05,4),w24_m64_ok=ct,w24_score_node_log2=_z(B[_r],6),w24_f_node_log2=_z(B[_v],6),w24_machine_total_log2=_z(B[_i],6),w25_k2_ok=cD,w25_k2_raw=_z(aC,2),w25_k2_billed=co,w25_k3_ok=bN,w25_k3_raw=_z(ax,2),w25_k3_billed=cp,w25_k4_ok=cC,w25_ax1a_ok=az,w25_dl3_ok=bo,w25_a_dl3=cF,w25_up14_ok=a1,w25_u_up=b1,w25_pkt_ok=n,w26_crt_pack_ok=aL,w29_pkt7d_ok=w9,w32_cof612_ok=w32,w52_cof_ok=_w52);Hv[aK]=_D(cg);return cg
HC=39.5;H6=44.5;W27_CLAT_LO=3.0550;W27_CLAT_HI=4.1509;Fy=3.5035;H9=4.7466;Gb=5.1685;HD=6.9069;HM=(5,5,4,5,8);Gc=1.*(1<<sum(HM))*320.+22.*5e5;FL=1.*(1<<sum(HM))*400.+22.*5e5;Fu=225.;_Z9_Q=((4,(5,5,4,5,8)),(4,(5,5,4,5,8)),(5,(4,4,4,4,4,7)),(5,(4,4,4,4,4,7)),(5,(4,4,4,4,4,7)),(5,(4,4,4,4,4,7)),(5,(4,4,4,4,4,7)),(5,(4,4,4,4,4,7)),(5,(4,4,4,4,3,7)),(6,(3,3,4,4,3,3,6)))
def Hs(M,b,a,c):return _A(getattr(M,_W,HE)and b and a and c and M._ao and M._an and W25_CLAT_STACK_ON)
W29_ELL4D_ON_P=True;W54_W43_T8_ON=True;W54_ELL4D_2S_ON=True;W54_HM27_SYNC_ON=True;W54_W30_HONEST_ON=True;W54_NC147_ON=True;W55_PT16_N6B_ON=True;_Z9_LO=39.5;_Z9_HI=49.5;_Z9_L=2.1726;_Z9_N=2.5463;_Z9_V=4.2743;_Z9_HL=4.5954;_Z9_HN=5.2110;_Z9_HV=7.5752
def _w29_on(M):return _A(W29_ELL4D_ON_P and getattr(M,'W29_ELL4D_ON',HE)and getattr(M,_W,HE)and W25_CLAT_STACK_ON and M._ao and M._an)
_ZBC={}
def _Zb(p):
	from pathlib import Path;import re,hashlib,struct as st,stor_bound as S
	v=Path(p).read_text(encoding=_d);c=hashlib.sha256(v.encode(_d)).hexdigest()
	if c in _ZBC:return _D(_ZBC[c])
	m=re.search(r'Zt\s+_w29_o4_fastpush_asm\n(.*?)SYM_END\s+_w29_o4_fastpush_asm',v,re.S);a=[l.strip()for l in(m.group(1).splitlines()if m else[])if l.strip()and not l.strip().startswith(('.','//'))];f=a==['ldr x1,[x6]','stp x8,x5,[x1],#16','str x1,[x6]','ret'];g=HE
	if f:H=_B(1024);st.pack_into('<Q',H,64,256);u,w=S._c(['_w29_o4_fastpush_asm:']+a);e=S.Em(u,H,ps=4,r0=0xdead0000);e.x[30],e.x[6],e.x[8],e.x[5]=0xdead0000,64,0x1122334455667788,0x99aabbccddeeff00;e.run(pc=w['_w29_o4_fastpush_asm']);g=st.unpack_from('<Q',H,64)[0]==272 and st.unpack_from('<2Q',H,256)==(0x1122334455667788,0x99aabbccddeeff00)
	j=S._e(v);x=_P(i for i,l in _E(j)if l=='_w42_slab_npk1_off_ls64_asm:');x2=_P((i for i,l in _E(j)if l=='_w43_slab_t8_ls64_asm:'),_N(j));n,h=S._c([l.replace(r'\()','')for l in j[x:x2]if l.endswith(':')or not l.startswith('.')]);b=Fs
	for o,y in(('_w42_slab_npk1_off_ls64_asm',17.),('_w42_slab_npk1_off_nols64_asm',20.),('_w42_slab_npk1_off_v80_asm',34.)):
		q={s:h[f'.L_{o}_{s}']*4 for s in't7d t7e t6e t5e t4e t3e t2e t1e'.split()};z=320
		def ms(nc,tl=7,n_=320):
			c=_B(589824)
			for e in _R(nc):st.pack_into('<8Q',c,65536+64*e,q[f't{tl}e']if e==nc-1 else q['t7d'],0,1,2,3,4,5,6)
			d=262144
			for _ in _R(4):b=S.Em(n,c,ps=4,r0=0xdead0000);b.x[1],b.x[8],b.x[5],b.x[30]=d,0,393216,0xdead0000;b.run(pc=h['_w42_o4_inline_push_asm']);d=b.x[1]
			for _ in _R(n_-4):st.pack_into('<QQ',c,d,0,393216);d+=16
			a=S.Em(n,c,ps=4,r0=0xdead0000);a.x[0],a.x[1],a.x[2],a.x[3],a.x[30],a.x[31]=262144,n_,65536,21,0xdead0000,61440;f=a.run(pc=h[o]);return f/n_,_L(c[393216+k]==(((nc-1+(1 if k<tl else 0))*n_*21)&255)for k in _R(7))
		A,B=ms(1,7,320);C,D=ms(2,7,16);E,F=ms(8,7,16);d=(E-C)/6.;G=A-d;b&=(B and D and F and _L(ms(1,t,8)[1]for t in _R(1,7))and abs(d-y)<1e-9 and(G+1.+2./z)*1.05<=6.37)
	w=__import__('v25_verify').w43_t8_emu(j,S);r=_D(ok=_A(f and g and b and w),fastpush_ok=f,fastpush_emu_ok=g,w42_npk1_ok=b,w43_t8_ok=w,ops=a,dmr_sha256=c);_ZBC[c]=_D(r);return r
def Hr(M,x,Y,e,d,c,b,l,k=H7):
	n=_w29_on(M);s=_Z9_HI if n else H6;o=_Z9_L if n else W27_CLAT_LO;q=_Z9_HL if n else W27_CLAT_HI;a=c or 0.;h=(math.log(s/x)*(o+a)+math.log(Y/s)*(q+a))*e+d;j=2.*M.JV*(2.**M.Q(Y)-2.**M.Q(x));g=2.*M.JV*_F(0.,2.**M.Q(s)-2.**M.Q(x));p=(Ig,)+IM+(Y,);r=k if k is not H7 else W22_PT16_IR;f=_G(2.*M.JV*(2.**M.Q(_O(Y,p[i+1]))-2.**M.Q(_F(s,p[i])))*r[i]for i in _R(_N(r))if _O(Y,p[i+1])>_F(s,p[i]));m=(2.*M.JV*(_F(0.,2.**M.Q(_O(Y,53.53125))-2.**M.Q(s))*80.+_F(0.,2.**M.Q(_O(Y,54.625))-2.**M.Q(_O(Y,53.53125)))*42.+_F(0.,2.**M.Q(_O(Y,60.09375))-2.**M.Q(_O(Y,54.625)))*2.+_F(0.,2.**M.Q(_O(Y,62.28125))-2.**M.Q(_O(Y,60.09375)))*1.)*M.KZ)if(W54_W30_HONEST_ON and W29_PKT7D_ON)else((2.*M.JV*(_F(0.,2.**M.Q(_O(Y,59.0))-2.**M.Q(s))*11.+_F(0.,2.**M.Q(_O(Y,61.5))-2.**M.Q(_F(s,59.0)))*W33_EX_MID+_F(0.,2.**M.Q(Y)-2.**M.Q(_F(s,61.5)))*.4578)*M.KZ)if(W33_LATB2_ON and W29_PKT7D_ON)else((2.*M.JV*_F(0.,2.**M.Q(_O(Y,58.2))-2.**M.Q(s))*11.*M.KZ+2.*M.JV*_F(0.,2.**M.Q(Y)-2.**M.Q(_O(Y,58.2)))*.4578*M.KZ)if W29_PKT7D_ON else 0.));return h,(j*(b+M.IC)+(_G(2.*M.JV*_F(0.,2.**M.Q(_O(s,_Z9_LO+m_+1.))-2.**M.Q(_F(x,_Z9_LO+m_)))*((1<<_G(_Z9_Q[m_][1]))*(400. if W23_NOLS64_MODE else 320.)+22.*5e5)for m_ in _R(_N(_Z9_Q)))if n else g*(FL if W23_NOLS64_MODE else Gc))+f+m)/l+M.Ep
def d7(f,L):import stor_bound as S;c=b_(f*(1<<L));return(L+2)*c*24+448*_F(4,1<<b_(math.log2(_F(4,(2*c+64)/6.))))+S.W25_K2_B+S._dl+S.W25_K4_B+S.W27_N_B+S.W26_CRT_G5_10_B+S.W32_CRT_G5_10_B+S.W32_PACK_B
def Hg(M,o):
	if not getattr(M,'W27_S4_CY_GBATCH_ON',HE):return o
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
	import random,struct as st,stor_bound as S;C=str(p)
	if C in d1:return _D(d1[C])
	a7=S._e(open(p,encoding=_d).read());ap=_P(i for i,l in _E(a7)if l=='_w27_o4_strip_dispatch_asm:');Pc,Lc=S._c([l.replace(r'\()','')for l in a7[ap:]if l.endswith(':')or not l.startswith('.')]);ak=Lc['_w27_o4_strip_dispatch_asm'];M6=(1<<64)-1;a0=all(((v*(((1<<64)+W-1)//W))>>64)==v//W for W in _R(8,257,8)for v in _R(0,1025,11));a8=random.Random(20261225);ad=((1<<64)+15)//16;B=92160;AB,ac,D,N,O,a=131072,393216,524288,589824,8192,786432;u=_D(rec_ok=a0);E=G=Fs;g=0;f=0.;a3=0;ar=st.pack_into;t=a8.randint
	def er(c,f,e):
		a=S.Em(Pc,c,ps=4,r0=0xdead0000);a.x[30]=0xdead0000
		for b,d in e:a.x[b]=d
		return a.run(pc=f)
	for ab,nm,ae,ag in((ei,'_w27_slab_direct_t7_ls64_asm',2.1,2.6),(_s,'_w27_slab_direct_t7_nols64_asm',2.1,5.2),('v80','_w27_slab_direct_t7_v80_asm',4.2,5.2)):
		mr=_B(1<<20);h={s:Lc[f'.L_{nm}_{s}']*4 for s in't7d t7e t6e t5e t4e t3e t2e t1e r6d r6e ret'.split()};pc=[0];Y=ac;a1=[]
		def ec(L):
			if not L:ar('<8Q',mr,AB+pc[0]*64,h[en],0,0,0,0,0,0,0);pc[0]+=1;return
			c=[o for r,_,o in L if r];a=[o for r,_,o in L if not r];b=[]
			while _N(c)>=7:b.append(('r6',c[:7]));c=c[7:]
			for o in c:a+=[o+m*5 for m in(0,2,3,5)]
			while _N(a)>=7:b.append(('t7',a[:7]));a=a[7:]
			if a:b.append((f't{_N(a)}e',a))
			for f,(d,i)in _E(b):e=f==_N(b)-1;g=(h['r6e']if e else h['r6d'])if d=='r6'else((h['t7e']if e else h['t7d'])if d=='t7'else h[d]);ar('<8Q',mr,AB+pc[0]*64,g,*[x&M6 for x in(i+[0]*7)[:7]]);pc[0]+=1
		for K,(c,d,ai)in _E(((-1,1,0),(-3,4,0),(-9,10,1),(-15,14,0),(-20,21,1),(-26,25,0))):
			L=[];q=[]
			for j in _R(c,d+1):
				if ai and(j>>3)==0:continue
				for aj in _R(t(1,3)):
					o=(j*15+t(-3,3))*64+t(0,38)
					if(aj+K)%3==0:L.append((1,j,o));q+=[(j,o+m*5)for m in(0,2,3,5)]
					else:L.append((0,j,o));q.append((j,o))
			H=pc[0];ec(L);A=[]
			for M in _R(8):
				w=pc[0];a9=(M+c)>>3;I=[]
				for aq in _R(((M+d)>>3)-a9+1):I.append(pc[0]-w);ec([it for it in L if((M+it[1])>>3)==a9+aq])
				n=Y
				for aa,v in _E(I):ar('<H',mr,n+2*aa,v)
				Y=(n+2*_N(I)+15)&~15;A.append((w,n))
			a1.append((c,d,H,A,q))
		for s in _R(6):ar('<Q',mr,D+8*s,N+s*O)
		J=_B(B)
		for K,b in[(0,-10),(2,-4),(3,0),(0,5),(1,16),(2,27),(4,85),(5,87),(0,95),(5,90)]+[(a8.randrange(6),t(-8,102))for _ in _R(40)]:
			c,d,H,A,q=a1[K];a4=t(3,11);af=a+(b*15+a4)*64;w,n=A[b&7];U=er(mr,ak,((0,b&M6),(1,c&M6),(2,d&M6),(3,ad),(4,16),(5,af&M6),(6,D),(7,5),(8,H),(12,n),(13,w)));z,y=b+c,b+d
			if z>=0 and y<96 and z//16==y//16:g=_F(g,U)
			elif y>=0 and z<96:V=_F(0,_O(95,y)//16-_F(0,z)//16+1);f=_F(f,U-15.*V)if V else f
			for j,o in q:
				if 0<=b+j<96:k=(b*15+a4)*64+o;J[k]=(J[k]+21)&255;a3+=1
		for s in _R(6):
			Z=N+s*O;X=(st.unpack_from('<Q',mr,D+8*s)[0]-Z)//16
			if X:er(mr,Lc[nm],((0,Z),(1,X),(2,AB),(3,21),(4,5),(31,61440)))
		T=(mr[a:a+B]==J and mr[a-256:a]==bytes(256)and mr[a+B:a+B+256]==bytes(256));E&=T
		def ms(g,e,ns=1):
			a=_B(1<<18);c=0
			for f in _R(ns):
				for b in _R(g):ar('<8Q',a,65536+64*c,(h['r6e']if b==g-1 else h['r6d'])if e else(h['t7e']if b==g-1 else h['t7d']),0,32,64,96,128,160,192);c+=1
			for d in _R(32):ar('<QQ',a,98304+16*d,(ns-1)<<48,131072)
			return er(a,Lc[nm],((0,98304),(1,32),(2,65536),(3,7),(4,5),(31,61440)))/32.
		a2,an,al,am,ao=ms(8,0),ms(16,0),ms(8,1),ms(16,1),ms(8,0,2);it=(an-a2)/8.;Q=((am-al)/8.-it)/21.;ah=it-7.*Q;F=a2-8.*it;P=_z(Q*1.05,4);R=_z(ah*6./7.,3);k=_z((g+F)*1.05,2);a5=_z((15.+F)*1.05,2);a6=_z((ao-16.*it-F)*1.05,2);G&=(P<=ae and R<=ag and k<=24. and a5<=26.6 and a6<=3.2);u[ab]=_D(exact=T,body_b=P,c6_eq=R,int_b=k,cr_b=a5,sx_b=a6)
	u.update(hits=a3,disp_int=g,disp_cr_hdr=_z(f,2),caps_ok=G,all_exact=E,ok=_A(a0 and E and G and g<=13 and f<=21.));d1[C]=_D(u);return u
