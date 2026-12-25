import bisect,math
from fractions import Fraction as F
OS=();L2=math.log(2.);_R=range;_T=tuple;_N=len;_Z=float;_I=int;_E=enumerate;_D=dict;_cl=math.ceil;_fl=math.floor;_lg2=math.log2;_sq=math.sqrt
def _sy(A):return _T(A[i][i]for i in _R(6))+_T(2*A[i][j]for i in _R(6)for j in _R(i+1,6))
def _pq(v):a,b,c,d,e,f=v;return(a*a,b*b,c*c,d*d,e*e,f*f,a*b,a*c,a*d,a*e,a*f,b*c,b*d,b*e,b*f,c*d,c*e,c*f,d*e,d*f,e*f)
def _mc(n,p,lo,hi):c=[F(round((lo*(n-i)/n)*100),100)for i in _R(n)]+[F(0)];c+=[F(round(hi*(i/p)**1.35*100),100)for i in _R(1,p+1)];return _T(c)
W19_GRIDS={'64x64':(_mc(36,27,-.74,1.58),2048,9018,.6865,7370.),'36x36':(_mc(20,15,-.72,1.5),1024,3045,.693,2510.),'24x24':(_mc(13,10,-.7,1.45),512,1431,.7005,1192.),'12x12':(tuple(F(x,100)for x in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)),256,423,.718,359.),'8x8':(_mc(4,3,-.6,1.1),128,216,.738,187.),'4x4':(tuple(F(x,100)for x in(-35,-12,20)),64,48,.79,43.2),'2x2':((F(-15,100),),32,12,.8765,11.8)}
W19_LADDER=((19.,21.25,'64x64','24x24',0.),(21.25,23.25,'36x36','12x12',0.),(23.25,25.25,'24x24','12x12',0.),(25.25,27.75,'12x12','4x4',0.),(27.75,29.5,'8x8','4x4',0.),(29.5,31.75,'4x4','2x2',0.),(31.75,32.25,'2x2','2x2',10.))
W19_B1_T=tuple((a,b,(8.*W19_GRIDS[g][3]+W19_GRIDS[h][3])/9.,W19_GRIDS[g][4]+.875*W19_GRIDS[h][4],W19_GRIDS[g][2]*(W19_GRIDS[g][1]+1)+W19_GRIDS[h][2]*(W19_GRIDS[h][1]+1),W19_GRIDS[g][2]+W19_GRIDS[h][2],f)for(a,b,g,h,f)in W19_LADDER)
W19_Q14=tuple(a*3*(1<<50)+1 for a in(159,163,206,213,223,241,254,255,264,278,290,306,309,316))
W19_P14=math.prod(W19_Q14);W19_G14_CRT=1085.;W19_G14_PK=25.1;W19_NOP=181835112
W17_PT16_CUTS=(44.5,46.,46.75,49.25,49.25,50.25,53.25,54.25,55.75,57.5,59.,59.75,61.5,62.25,64.)
W17_PT16_IR=tuple(x*1.125 for x in(80530636800.,40265318400.,20132659200.,10066329600.,5033164800.,2516582400.,72e7,36e7,18e7,9e7,45e6,22e6,11e6,6e6,3e6,15e5))
W20_CLAT=4.517;W20_CLAT_39=4.4585;W20_CLAT_NOPP3I=4.56;W20_CLAT_NOPP3I_39=4.501
W16_AL={4:87.,5:138.,6:194.,7:274.,8:348.};W16_AN={4:115.,5:173.,6:243.,7:325.,8:408.};W17_AL={4:87.,5:137.,6:192.,7:267.,8:343.};W17_AN={4:115.,5:168.,6:231.,7:315.,8:400.}
def w19_b1_eval(A0,Q,b,l,L,K,R,x,CU,CO,J1,AV,BO,I,S,k,Dp):
	D=lambda a,c:A0*.5*(2.**(2.*c)/(2.*c*L-1.)-2.**(2.*a)/(2.*a*L-1.))
	e=sum(AV*t[2]*math.log(t[1]/t[0])for t in W19_B1_T)
	f=sum(A0*(2.**Q(t[1])-2.**Q(t[0]))*b*(CO+2.+t[6]+J1*t[3])for t in W19_B1_T)
	hs=sum(D(t[0],t[1])*K*t[4]for t in W19_B1_T);ks=sum(D(t[0],t[1])*t[5]for t in W19_B1_T)
	p1=max(8.*K*t[4]*CU*(2.**t[1])for t in W19_B1_T)
	d=sorted(set(Dp)|{t[0]for t in W19_B1_T}|{t[1]for t in W19_B1_T});gw=0
	for(a,c)in zip(d[:-1],d[1:]):
		if c<=I:t=next(z for z in W19_B1_T if z[0]<=.5*(a+c)<=z[1]);v=8.*R*A0*.5*(2.**Q(c)-2.**Q(a))*8.+8.*D(a,c)*K*t[4]*8.+56.*D(a,c)*64.*t[5]
		else:v=8.*R*A0*.5*(2.**Q(c)-2.**Q(a))+8.*D(a,c)*K*2.+56.*D(a,c)*K
		gw+=max(1,math.ceil(v/BO))
	return W19_B1_T[0][2],W19_B1_T[-1][2],e,f,hs,ks,p1,gw
def w19_b1_dq(Bn):return all((lambda r:r[1]==F(1)and len(r[0])==Ke)(Bn(cs))for(cs,_,Ke,_,_)in W19_GRIDS.values())
def w19_ab_g14(H,I,W,k,U,Z,X,Y,r,K,L,_zp,_op,_r3p,a,J,crt_ir=None):
	c=W19_G14_CRT if crt_ir is None else crt_ir
	s=(int(H)*64+383)//384;P=max(2,(s-1).bit_length());h=([(1<<P,P,0.)]if P<=50 else[])+([(3*(1<<(P-2)),P-2,_r3p*14.)]if P>=3 and P-2<=50 and 3*(1<<(P-2))>=s else[])
	for(Q,b,A5)in h:
		if Q*((1<<384)-1)**2>=W19_P14-(W19_P14>>50)or any((q-1)%Q!=0 for q in W19_Q14):continue
		i=_Z(Q);j=a(b,i);A6=(K*(_zp-2.*j)if K>0. and b>=4 else 0.)+(L*(_op-2.*j)if L>0. and b>=4 else 0.)
		t=(14.*(I*j*b+A6)+W*c+k*W19_G14_PK*14.+U*Z*14.+I/3.*A5+(I*14.*Y if i>r else 0.)+X*14.)*i
		if t<J:J=t
	return J
_ENV_C={}
def _cm(mu,fb):
	if mu<=0.:return 1.
	a=fb*L2/mu;b=lambda d:(1.+d)*math.log1p(d)-d if d>1e-6 else .5*d*d-d*d*d/6.;lo,hi=0.,max(2.*_sq(a),a+2.)
	while b(hi)<a:hi*=2.
	for _ in _R(80):
		m=.5*(lo+hi)
		if b(m)<a:lo=m
		else:hi=m
	return 1.+hi*(1.+1e-9)
def _env(M):
	k=_T(bool(getattr(M,n,False))for n in('W23_CRT14_JHI50_ON','W24_CRT_PRIV_ON','W22_CRT14_PRIV_ON','W19_COF_G14_ON','W18_COF_G10_ON','W18_COF_NTT_LLL_ON','W17_COF_B15_ON','W16_COF_B15_ON','W15_COF_B15_ON','W14_COF_WRAP_BARRETT_ON','W12_COF_B15_ON','W11_COF_B15_ON','W10_COF_4ARY_ON','W9_CSRT_COF_ON'))+(W22_G14_CRT,W23_G14_CRT,W24_G14_CRT,W24_CRT_AN6,W24_CRT_AL[7],W24_CRT_AL[9],W24_CRT_AL[10])
	if k in _ENV_C:return _ENV_C[k]
	pts=[1];t=1;a=1<<57
	while t<a:t=min(a,max(t+1,_fl(t*1.005)));pts.append(t)
	n=_N(pts)
	def bp(f):
		v=[None]*n;r=[0.]*n
		def e(i):
			x=v[i]
			if x is None:x=v[i]=M._1(pts[i],f)
			return x
		c=r[0]=e(0)
		def g(l,h):
			nonlocal c;z=e(h);w=z/_Z(pts[l])
			if w<=c:r[l+1:h+1]=[c]*(h-l);return
			if h-l==1 or e(l)==z:c=w;r[l+1:h+1]=[c]*(h-l);return
			m=(l+h)>>1;g(l,m);g(m,h)
		g(0,n-1);return r
	jp,qp=bp(True),bp(False)
	def mk(pr,fl):
		def fn(x):ix=max(1,_cl(x));i=bisect.bisect_right(pts,ix)-1;b=pr[i];return max(b,M._1(ix,fl)/_Z(pts[i]))if ix>pts[i]else b
		return fn
	r=(mk(jp,True),mk(qp,False));_ENV_C[k]=r;return r
def _sb(M,R,Pp,lo,hi,J,nq,sj,sq,gr):
	D=_cl(_cl(M.K4(lo,hi,J)/64.)/_Z(nq));d=1.25506*2.**(.5*hi)/(.5*hi*L2)+J*1.25506*2.**hi/(hi*L2);S=max(1,_cl(_lg2(max(2.,d)))-round(_lg2(nq)));mw=hi/64.;a=0.
	for W in _R(S):
		mu=d/(_Z(nq)*(2**W));sm=min(_Z(D),max(2.,_cl(_cm(mu,102+W)*mu)*mw));X=min(1.,(Pp-1.)/(2**W));Y=X*(Pp/2.)*R
		ml=d/(_Z(nq)*(2**(W+1)));sl=min(.5*D,max(2.,_cl(_cm(ml,103+W)*ml)*mw));cb=4.9 if sl>=(1<<20)else(5.6 if sl>=1024 else 12.)
		a+=_Z(nq)*D*(sj(sm)+16.)+_Z(nq)*min(.5*D,Y*sl)*cb*sj(sl)+X*gr+Y*32680.
	return D,a
def w19_split_kz(M,R,lf,lg):
	sj,sq=_env(M);O=I=0.;d={}
	for(a,J,E,K,Lw)in(('f',M.Jd,lf,448,7),('g',M.JV,lg,512,8)):
		C=R*Lw;fl=_cl(_lg2(max(2.,C)));gr=3.*M._1(C,True)+sum(C*(sj(max(8.,C/(2**k)))+sq(max(8.,C/(2**k)))+16.)for k in _R(fl))
		B=_cl(M.K4(0.,33.,J)/64.);b=_cl(C/B);Q=_cl(_lg2(max(2.,B)))
		c=Q*(M._1(B,True)+16.*B)+b*(3.*M._1(B,True)+Q*(M._1(B,True)+M._1(B,False)+16.*B))+R*(2.*(2.*K*(12.*Lw+16.))+4e4)
		Dm,cm=_sb(M,R,K//19,19.,33.,J,1,sj,sq,gr);Dh,ch=_sb(M,R,K//33,33.,E,J,4,sj,sq,gr);Z=c+cm+ch+R*6e5+R*1.05e6;d[a]=Z;O+=Z
		for Ds in(Dh,Dm):G=max(2,_cl(_lg2(max(2,Ds))));h=3.*(1<<(G-2))if G>=3 and 3*(1<<(G-2))>=Ds else _Z(1<<G);I=max(I,28.*h+24.*Ds+32.*C+8.*R)
	d['total_ir']=O;d['ram_log2']=_lg2(I);return d
def w19_gtree_ir(M,lf,lg,gcap=None):
	a=0.
	for(b,j)in((lf,M.Jd),(lg,M.JV if gcap is None else gcap)):
		W=_cl(M.K4(0.,b,j)/64.);lv=_cl(_lg2(max(2.,W)))
		a+=sum(_cl(W/_Z(1<<(k+1)))*(M._1(_Z(1<<(k+1)),True)+3.*_Z(1<<(k+1)))for k in _R(lv))
	return a
def _u11(D,C):
	import struct as s;d,f,R,E,B=D['descent'],D['filtsim_raw'],range,enumerate,int.from_bytes
	Q0=s.unpack_from
	if'_p59_len'not in d:return
	lp,lf=d.pop('_p59_len'),f['_len'];P,F=C[-lp-lf:-lf],C[-lf:];n=Q0('<H',P)[0];o=2;c=[]
	for _ in(0,1):
		a=0;t=[]
		for x in Q0(f'<{n}h',P,o):a+=x;t.append(a/4.)
		c.append(t);o+=2*n
	S=['f'if b<1 else'g'for b in P[o:o+n]];o+=n;d['plan59']=[[c[0][i],c[1][i],S[i]]+[P[o+k*n+i]for k in R(6)]for i in R(n)]
	m=Q0('<H',F)[0];o=2;g=[];K=1,10**17,10**17,1000,10**6,10**6,10**6,10**6,10**6,10**6,10**6,1,1,1,1;I=0,12,13,14
	for i,k in E(K):
		if i in(1,2):g.append([B(bytes(F[o+b*m+r]for b in R(5)),'little')/k for r in R(m)]);o+=5*m
		elif i in(0,11,12,13):g.append([x if i in I else float(x)for x in F[o:o+m]]);o+=m
		elif i in(3,14):g.append([x if i in I else x/k for x in Q0(f'<{m}H',F,o)]);o+=2*m
		else:g.append([B(bytes(F[o+b*m+r]for b in R(4)),'little')/k for r in R(m)]);o+=4*m
	Q={};j=0
	for k,e in zip(f['_k'],f['_n']):Q[k]=[[g[i][j+r]for i in R(15)]for r in R(e)];j+=e
	D['filtsim_raw']=Q
W19_OP={'lf':65.0,'lg':65.5,'exc':0.00666,'W':13.0,'p_min':19,'p_cut':34.0,'p_mid':39.0,'p_lat':39.0,'lx2':65.5,'slack':86.0,'slack_b':None,'w_sb':64,'c_tail_z6':292.0,'margin':0.005,'work_allow':1.0}
W21_OP={'lf':66.0,'lg':66.5,'exc':0.00562,'W':13.7,'p_min':19,'p_cut':34.0,'p_mid':39.0,'p_lat':39.0,'lx2':66.5,'slack':86.0,'slack_b':None,'w_sb':64,'c_tail_z6':292.0,'margin':0.005,'work_allow':1.0}
W21_NC27=1.20e-8
W21_G_CFGS=((6,6,6,9),(6,6,6,9),(6,6,5,9),(6,5,5,9),(5,5,5,9),(5,5,4,9),(5,4,4,9),(4,4,4,9),(4,4,4,9),(4,4,3,9),(4,3,3,9),(4,3,3,9),(3,3,3,9),(3,3,3,9),(3,3,2,9),(3,2,2,9))
W21_PT16_CUTS=tuple(41.5+i*(25./16.)for i in range(1,16))
W22_DEAD_A_FRAC=0.0145;W22_DEAD_VOL_FRAC=0.0010;W22_DEAD_A_EPS=1e-3;W22_DEAD_A_COLD_IR=4.0e14
W22_G_CFGS_OPT=((6,6,6,11),(6,6,6,11),(6,6,6,11),(6,5,5,11),(5,5,5,11),(5,5,5,11),(5,5,4,11),(5,4,4,11),(4,4,4,11),(4,4,4,10),(4,4,3,10),(4,3,3,10),(3,3,3,10),(3,3,3,9),(3,3,2,8),(3,2,2,8))
_mkpt=lambda cf,k:tuple(round((1<<(c[0]+c[1]+c[2]-1))*(11e3*(2.**(.215*(66.5-(41.5+(i+.5)*(25./16.)))))+k*(1<<(c[3]+1))),-2)for i,c in enumerate(cf))
W21_PT16_IR=_mkpt(W21_G_CFGS,.8);W21_PT16_IR_NOLS64=_mkpt(W21_G_CFGS,1.25)
W22_PT16_IR=_mkpt(W22_G_CFGS_OPT,1.6);W22_PT16_IR_NOLS64=_mkpt(W22_G_CFGS_OPT,2.5);W22_PT16_IR_DL3ONLY=_mkpt(W21_G_CFGS,1.6)
W21_CLAT_415=4.4527;W21_CLAT_410=4.4377;W21_CLAT_39=4.385;W21_B15_BLD=1.53;W21_B15_BLD_NOLS64=2.36;W21_B15_A3=39.;W21_B15_PLAT=41.5;W20_B15_BLD=2.58;W20_B15_SZ12=3.27;W20_B15_SZ3=3.21;W20_B15_SNAP=4.92;W20_SZ_LT=.197;W20_COF_D2=2490.;W20_COF_FB=3640.;W20_LEAF_198=2560.;W20_LEAF_383=5570.;W20_LEAF_472=9170.
def Lr(M):
	G=_N(M);F=[A[:]for A in M];H=1.
	for D in _R(G):
		I=max(_R(D,G),key=lambda r:abs(F[r][D]))
		if I!=D:F[D],F[I]=F[I],F[D];H=-H
		J=F[D][D];H*=J
		for K in _R(D+1,G):
			N=F[K][D]/J
			for L in _R(D,G):F[K][L]-=N*F[D][L]
	return H
def F4_impl(M_mod,lf,lg,exc,nf=403.5,ng=468.2):
	M=M_mod.KG(lf,lg);E=[];exp=math.exp;a=math.log;Kh=M_mod.Kh
	for(O,B)in((nf,lf),(ng,lg)):
		P=O/B;Q=round((B-3e1)*10)
		for R in _R(Q):I=3e1+R*.1;F=I+.1;J=Kh(P,F/B);E.append((2.**(M-F)*6.*J,J*a(F/I)))
	def S(ev):
		def G(h):
			B=0.;F=1.-h
			for(G,H)in E:
				C=G*ev
				if C<1e2:B+=H*exp(-C*F)
			return 1.-exp(-B)
		B=1.
		for _ in _R(100):
			F=G(B)
			if abs(F-B)<1e-10:return F
			B=F
		return B
	def K(ev):
		F=S(ev);G=ev*(1.-F);H=0.
		for(I,J)in E:B=I*G;H+=J/I*(1.-(1.+B)*exp(-B)if B<1e2 else 1.)
		return F,G-H
	T,X=K(exc);L,G=.001,1.;tr=1e1*M_mod.TEXC_REL
	for _ in _R(24):
		H=.5*(L+G)
		if K(H)[1]<=tr:L=H
		else:G=H
	return _D(h=T,exc_crit=G,stalls=X<=tr)
def F5(W_k,Rb,g00):
	K=W_k*_sq(g00)/Rb;M=N=0.;L=120
	for R in _R(L):
		B=(R+.5)/L;O=5.*B**4/L;G=_sq(max(0.,1.-B*B));N+=O*(32./35.)*G**7;P=0.
		for S in _R(4):
			H=-G-S/4.*K
			while H<G:
				I=max(-G,H);J=min(G,H+K)
				if J>I:Q=0. if I<=0.<=J else min(abs(I),abs(J));P+=(J-I)*max(0.,1.-B*B-Q*Q)**3
				H+=K
		M+=O*(P/4.)
	return M/N
W22_CLAT_415=4.3990;W22_CLAT_410=4.3830;W22_CLAT_39=4.3310;W22_CLAT_415_NO_DA=4.4069;W22_CLAT_415_NO_DL3=4.4276;W22_CLAT_415_NO_TOPT=4.4159;W22_CLAT_415_DA_ONLY=4.4445;W22_CLAT_415_NOLS64=4.9210;W22_CLAT_415_NOLSE=7.3230
def w22_b2_sel(Bx,w21d,da,dl3,topt,w24u=False):
	if not w21d:return None,None
	c=(W24_CLAT_415,W24_CLAT_410,W24_CLAT_39,W24_CLAT_415_NO_DA,W24_CLAT_415_NO_DL3,W24_CLAT_415_NO_TOPT,W24_CLAT_415_DA_ONLY)if w24u else(W22_CLAT_415,W22_CLAT_410,W22_CLAT_39,W22_CLAT_415_NO_DA,W22_CLAT_415_NO_DL3,W22_CLAT_415_NO_TOPT,W22_CLAT_415_DA_ONLY)
	if da and dl3 and topt:return(c[0]if Bx>=41.25 else c[1]if Bx>=40.5 else c[2]),W22_PT16_IR
	m={(False,True,True):(c[3],W22_PT16_IR),(True,False,True):(c[4],W22_PT16_IR),(True,True,False):(c[5],W22_PT16_IR_DL3ONLY),(True,False,False):(c[6],W21_PT16_IR),(False,False,False):(None,None)}
	assert(da,dl3,topt)in m;return m[da,dl3,topt]
def w22_sb(AM,M,a,b,c,d,e,f,g):
	u=bool(M.W10_COF_4ARY_ON and M.W9_CSRT_COF_ON);v=bool(M.W11_DMR_B9FUSE_ON and M.W10_EMIT8_CHERNOFF_ON and M.W9_PT_FLAT3L_ON);w=bool(M.W13_POLX_1B_ON and M.W12_DMR_V13_ON and v);x=bool(M.W18_COF_G10_ON and M.W17_COF_B15_ON and M.W16_COF_B15_ON and M.W15_COF_B15_ON and M.W12_COF_B15_ON and M.W11_COF_B15_ON and u);y=bool(M.W19_COF_G14_ON and x)
	return AM.main(w10_e8=M.W10_EMIT8_CHERNOFF_ON,w10_cof=u,w11_dmr=v,w13_polx=w,w14_hires=a,w14_wrap=bool(M.W14_COF_WRAP_BARRETT_ON and u),w15_2z=b,w17_16t=c,w17_sz4d=d,w18_g10=x,w19_g14=y,w19_polx2b=e,w20_pp3i=f,w22_dead_a=g,w22_crt14=bool(M.W22_CRT14_PRIV_ON and y),w23_crt14=bool(getattr(M,'W23_CRT14_JHI50_ON',False)and M.W22_CRT14_PRIV_ON and y),w24_crt=bool(getattr(M,'W24_CRT_PRIV_ON',False)and y)),w,y
W22_G14_CRT=708.0;W22_G14_CRT_NOLS64=891.0;W22_CRT14_ROWS=sum((1<<30)+(q+(1<<30)-1)//(1<<30)for q in W19_Q14);W22_CRT14_TBL_BYTES=W22_CRT14_ROWS*128;W22_CRT14_COLD_IR=144.*W22_CRT14_ROWS;W22_F2_B1=61.5
W23_G14_CRT=464.0;W23_G14_CRT_NOLS64=577.0;W23_CRT14_ROWS=16*(1<<50)+(1<<40);W23_CRT14_TBL_BYTES=W23_CRT14_ROWS*128;W23_CRT14_COLD_IR=144.*W23_CRT14_ROWS;W23_LA_TAIL_U192=274.0;W23_LA_MONT4=159.0
def w22_unit_eigs(t4):
	eb=[[complex(r,i)for r,i in a]for a in t4['EMB_ZK']];um=[[abs(sum(t4['UMATS'][k][i][0]*eb[s][i]for i in range(6)))**2 for s in range(3)]for k in range(6)];mg=tuple(tuple(um[k][s]-1. for s in range(3))for k in range(6));return mg,tuple(max(m)for m in mg)
_LP_K=_LP_V=None
def _lpc(mg):
	global _LP_K,_LP_V
	if mg is _LP_K:return _LP_V
	pl=((1.,0.,0.),(0.,1.,0.),(0.,0.,1.),(-1.,-1.,-1.))+mg;tr=[]
	for i in _R(10):
		a1,b1,c1=pl[i]
		for j in _R(i+1,10):
			a2,b2,c2=pl[j]
			for l in _R(j+1,10):
				if l<=3:continue
				a3,b3,c3=pl[l];dt=a1*(b2*c3-b3*c2)-b1*(a2*c3-a3*c2)+c1*(a2*b3-a3*b2)
				if abs(dt)<1e-12:continue
				iv=1./dt;tr.append((i,j,l,-(b2*c3-b3*c2)*iv,(b1*c3-b3*c1)*iv,-(b1*c2-b2*c1)*iv,(a2*c3-a3*c2)*iv,(-a1*c3+c1*a3)*iv,(a1*c2-c1*a2)*iv,-(a2*b3-a3*b2)*iv,(a1*b3-a3*b1)*iv,-(a1*b2-a2*b1)*iv))
	W=_T(_T(m[0]*w[0]+m[1]*w[1]+m[2]*w[2]for m in mg)for w in((1.,0.,0.),(0.,1.,0.),(0.,0.,1.),(1./3.,1./3.,1./3.),(.5,.5,0.),(.5,0.,.5),(0.,.5,.5)))
	_LP_K=mg;_LP_V=(_T(tr),W)+mg;return _LP_V
def w22_lp_feasible(av,Bmax,mg,lm,eps=W22_DEAD_A_EPS):
	Bm=Bmax+eps;a0,a1,a2,a3,a4,a5=av;ne=-eps
	if a0+lm[0]*Bm<ne or a1+lm[1]*Bm<ne or a2+lm[2]*Bm<ne or a3+lm[3]*Bm<ne or a4+lm[4]*Bm<ne or a5+lm[5]*Bm<ne:return False
	if a0>=ne and a1>=ne and a2>=ne and a3>=ne and a4>=ne and a5>=ne:return True
	tr,W,m0,m1,m2,m3,m4,m5=_lpc(mg)
	for w in W:
		if a0+w[0]*Bm>=ne and a1+w[1]*Bm>=ne and a2+w[2]*Bm>=ne and a3+w[3]*Bm>=ne and a4+w[4]*Bm>=ne and a5+w[5]*Bm>=ne:return True
	ds=(0.,0.,0.,Bm,a0+eps,a1+eps,a2+eps,a3+eps,a4+eps,a5+eps);e1=ne-1e-11;B1=Bm+1e-11
	for i,j,l,a,b,c,d,e,f,g,h,k in tr:
		d1,d2,d3=ds[i],ds[j],ds[l];y0=a*d1+b*d2+c*d3
		if y0<-1e-11:continue
		y1=d*d1+e*d2+f*d3
		if y1<-1e-11:continue
		y2=g*d1+h*d2+k*d3
		if y2<-1e-11 or y0+y1+y2>B1:continue
		if m0[0]*y0+m0[1]*y1+m0[2]*y2+a0>=e1 and m1[0]*y0+m1[1]*y1+m1[2]*y2+a1>=e1 and m2[0]*y0+m2[1]*y1+m2[2]*y2+a2>=e1 and m3[0]*y0+m3[1]*y1+m3[2]*y2+a3>=e1 and m4[0]*y0+m4[1]*y1+m4[2]*y2+a4>=e1 and m5[0]*y0+m5[1]*y1+m5[2]*y2+a5>=e1:return True
	return False
_W22_DA_CACHE={}
def w22_verify_dead_a_jv(M_mod,n_a=64000,n_v=128000,n_live=10000,seed=20261224):
	ck=(n_a,n_v,n_live,seed)
	if ck in _W22_DA_CACHE:
		r=_D(_W22_DA_CACHE[ck]);r['bounds_ok']=bool(W22_DEAD_A_FRAC<=r['f_dead_a_lo']and W22_DEAD_VOL_FRAC<=r['f_dead_vol_lo']);r['ok']=bool(r['bounds_ok']and r['live_fn']==0 and r['primal_mc_fail']==0 and r['eig_err']<1e-6);return r
	import random;D=M_mod.load_data();t4=D['t4_geom'];J=D['pool_quad'];Gs,Dm,_,_,_,Gd=M_mod._a(t4);mg,lm=w22_unit_eigs(t4);rg=random.Random(seed);R6=_R(6);sp=math.sumprod;rn=rg.random;gs=rg.gauss;lg=math.log;sq=_sq;lp=w22_lp_feasible;m0,m1,m2,m3,m4,m5=mg;d=_sy(Gs);e=_T(_sy(m)for m in Dm);pq=_pq;mv=lambda x,y,z:(m0[0]*x+m0[1]*y+m0[2]*z,m1[0]*x+m1[1]*y+m1[2]*z,m2[0]*x+m2[1]*y+m2[2]*z,m3[0]*x+m3[1]*y+m3[2]*z,m4[0]*x+m4[1]*y+m4[2]*z,m5[0]*x+m5[1]*y+m5[2]*z);ee=0.
	for _ in _R(300):
		pv=pq((gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1)));gv=sp(pv,d)
		for k in R6:
			r_=sp(pv,e[k])/gv
			if r_>lm[k]+1e-6:ee=max(ee,r_-lm[k])
	na=fc=ff=0;assert all(lp(_T(mg[k][s]*.69 for k in R6),.31,mg,lm,0.)for s in(0,1,2))
	for _ in _R(n_a):
		e0=-lg(1.-rn());e1=-lg(1.-rn());e2=-lg(1.-rn());e3=-lg(1.-rn());iS=.85/(e0+e1+e2+e3);X=(e0+e1+e2)*iS
		if X>.69:
			av=mv(e0*iS,e1*iS,e2*iS);Bm=1.-X
			if not lp(av,Bm,mg,lm):
				na+=1
				if fc<200:
					fc+=1;B2=Bm+W22_DEAD_A_EPS
					for _ in _R(25):
						y0=-lg(1.-rn());y1=-lg(1.-rn());y2=-lg(1.-rn());y3=-lg(1.-rn());s_=B2/(y0+y1+y2+y3);y0*=s_;y1*=s_;y2*=s_
						if all(av[k]+mg[k][0]*y0+mg[k][1]*y1+mg[k][2]*y2>=-W22_DEAD_A_EPS for k in R6):ff+=1
	nt=nd=0
	for _ in _R(n_v):
		e0=-lg(1.-rn());e1=-lg(1.-rn());e2=-lg(1.-rn());e3=-lg(1.-rn());e4=-lg(1.-rn());e5=-lg(1.-rn());e6=-lg(1.-rn());iS=1./(e0+e1+e2+e3+e4+e5+e6);X=(e0+e1+e2)*iS
		if X<=.85 and(e3+e4+e5)*iS<=.85:
			nt+=1
			if X>.69 and not lp(mv(e0*iS,e1*iS,e2*iS),1.-X,mg,lm):nd+=1
	AO=t4['GA'];s=[[0.]*6 for _ in R6]
	for i in R6:
		for j in _R(i+1):c_=AO[i][j]-sum(s[i][u]*s[j][u]for u in _R(j));s[i][j]=sq(c_)if i==j else c_/s[j][j]
	AR=[[0.]*6 for _ in R6]
	for i in R6:
		AR[i][i]=1./s[i][i]
		for j in _R(i):AR[i][j]=-sum(s[i][u]*AR[u][j]for u in _R(j,i))/s[i][i]
	AT=_T(_T(AR[j][i]for j in _R(i,6))for i in R6);wa,wb,f,l=J['wa'],J['wb'],J['ra0'],J['rb0_ga'];R2=wa*round(f*f)*Gd;gl=fn=0;c=1./R2;g=17*R2
	while gl<n_live:
		nv=(gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1),gs(0,1));rd=(rn()**(1./12.))/sq(sp(nv,nv));sa_=rd*f;sb_=rd*l;a=_T(round(sp(AT[i],nv[i:6])*sa_)for i in R6);b=_T(round(sp(AT[i],nv[6+i:12])*sb_)for i in R6)
		if not any(a)or not any(b):continue
		pa=pq(a);qa=wa*sp(pa,d)
		if 20*qa>g:continue
		pb=pq(b);qb=wb*sp(pb,d)
		if qa+qb>R2 or 20*qb>g:continue
		da=[]
		for k in R6:
			dk=wa*sp(pa,e[k])
			if dk+wb*sp(pb,e[k])<0:break
			da.append(dk)
		else:
			gl+=1;X=qa*c
			if X>.69 and not lp((da[0]*c,da[1]*c,da[2]*c,da[3]*c,da[4]*c,da[5]*c),1.-X,mg,lm):fn+=1
	fa=na/n_a;sa=sq(fa*(1.-fa)/n_a);fl=round(fa-4.*sa,5);fv=nd/nt;sv=sq(fv*(1.-fv)/nt);vl=round(fv-4.*sv,5);h=bool(W22_DEAD_A_FRAC<=fl and W22_DEAD_VOL_FRAC<=vl)
	r=_D(ok=bool(h and fn==0 and ff==0 and ee<1e-6),bounds_ok=h,f_dead_a=round(fa,5),f_dead_a_se=round(sa,5),f_dead_a_lo=fl,f_dead_a_cap=W22_DEAD_A_FRAC,f_dead_vol=round(fv,5),f_dead_vol_se=round(sv,5),f_dead_vol_lo=vl,f_dead_vol_cap=W22_DEAD_VOL_FRAC,live_pairs_checked=gl,live_fn=fn,primal_mc_checked=fc,primal_mc_fail=ff,eig_err=round(ee,9));_W22_DA_CACHE[ck]=_D(r);return r
_EX_C={}
def _ex(SB,p):
	s=open(p,encoding='ascii').read();k=(str(p),_N(s),hash(s))
	if k not in _EX_C:_EX_C[k]=SB._e(s)
	return _EX_C[k]
def _w24_crt_run(ex,SB,G,sym,ts,qs,st,rg,vt=False):
	M6=(1<<64)-1;i0=next(i for i,l in _E(ex)if l==sym+':');i1=next(i for i in _R(i0+1,_N(ex))if ex[i]=='ret')+1;Pc,Lc=SB._c([l for l in ex[i0:i1]if l.endswith(':')or not l.startswith('.')]);P=math.prod(qs);Ms=[P//q for q in qs];iv=[pow(Ms[i],-1,qs[i])for i in _R(G)];iq=[((1<<120)+q-1)//q for q in qs];LM=P-(P>>50)-1;nl=st//8;sh=6 if st==64 else 7;b=st if G*8<=st else st*2;mx=0.;ae=True
	for Tb in ts:
		tX=[0,1,2,(1<<Tb)-1,LM,LM-1,P//2,P//3]+[rg.randrange(LM+1)for _ in _R(24)];mc={};OA,RA,CA,TA,SA=0x10000,0x20000,0x30000,0x40000,0x50000
		for i in _R(G):mc[CA+8*i]=iq[i]
		for k in _R(G+1):
			v=k*P
			for l in _R(nl):mc[CA+b+st*k+8*l]=(v>>(64*l))&M6
		LB=[0x10000000000+(2*i)*(1<<38)for i in _R(G)];HB=[0x10000000000+(2*i+1)*(1<<38)for i in _R(G)]
		for i in _R(G):mc[TA+16*i]=LB[i];mc[TA+16*i+8]=HB[i]
		for j,Xv in _E(tX):
			for i in _R(G):
				ui=((Xv%qs[i])*iv[i])%qs[i];mc[RA+(G*j+i)*8]=ui;lo=ui&((1<<30)-1);hi=ui>>30
				for l in _R(nl):mc[LB[i]+(lo<<sh)+8*l]=((lo*Ms[i])>>(64*l))&M6;mc[HB[i]+(hi<<sh)+8*l]=(((hi<<30)*Ms[i])>>(64*l))&M6
		em=SB.Em(Pc,mc,ps=4,r0=0xdead0000);em.x[0],em.x[1],em.x[2],em.x[3],em.x[4],em.x[30],em.x[31]=OA,32,RA,CA,TA,0xdead0000,SA
		if vt:em.x[5]=Tb
		tc={}if sym=='_w22_crt14_priv2x30_u384_ls64_asm'else None;ci=em.run(pc=0,tally=tc);c=sum(mc.get(OA+8*l,0)<<(64*l)for l in _R((32*Tb+384)//64+nl));a=sum(Xv<<(Tb*j)for j,Xv in _E(tX));ae&=(c==a);wo=sum(v for pc,v in tc.items()if Lc['.Lw22c_w']<=pc<Lc['.Lw22c_ret']-12)/32. if tc else ci/32.;mx=max(mx,wo)
	return ae,mx
def w22_verify_crt14_emu(pt_path):
	import random,stor_bound as SB;ae,wo=_w24_crt_run(_ex(SB,pt_path),SB,14,'_w22_crt14_priv2x30_u384_ls64_asm',(384,),W19_Q14,128,random.Random(20261224));bl=round(wo*1.05,2);bn=round((wo+174.)*1.05,2)
	return _D(ok=bool(ae and bl<=W22_G14_CRT and bn<=W22_G14_CRT_NOLS64),words=32,exact_eq=ae,ir_per_word=round(wo,2),billed_ls64=bl,cap_ls64=W22_G14_CRT,billed_nols64=bn,cap_nols64=W22_G14_CRT_NOLS64,tbl_gib=round(W22_CRT14_TBL_BYTES/(1<<30),2))
def _ie(s):
	r=0
	for t in s.replace(' ','').replace('-','+-').split('+'):
		if not t:continue
		p=1
		for f in t.split('*'):
			q=f.split('<<');v=_I(q[0])
			for sh in q[1:]:v<<=_I(sh)
			p*=v
		r+=p
	return r
def w22_verify_dl3_dl4_emu(dmr_path):
	import random,re,stor_bound as SB;ex=SB._e(open(dmr_path,encoding='ascii').read());M3=(1<<32)-1;M6=(1<<64)-1;s6=lambda v:(v&M6)-((1<<64)if(v&M6)>=(1<<63)else 0);i0=next(i for i,l in _E(ex)if l=='w22_dl3_fast_8k:');i1=next(i for i in _R(i0+1,_N(ex))if ex[i]=='ret')+1;ev=lambda l:re.sub(r'#\(([^)]+)\)',lambda m:'#'+str(_ie(m.group(1))),l.replace(r'\()',''));P3,L3=SB._c([ev(l)for l in ex[i0:i1]if l.endswith(':')or not l.startswith('.')]+['dummy_stub:','br x29']);st=L3['dummy_stub'];m=bytearray(2<<20);rg=random.Random(20261224);CX,OB,RG,ST,PT,PK=0x1000,0x2000,0x4000,0x5000,0x10000,0x40000
	def w6(a,v):m[a:a+8]=(v&M6).to_bytes(8,'little')
	def w3(a,v):m[a:a+4]=(v&M3).to_bytes(4,'little')
	w0,w1,w2,h,d,f=[rg.randrange(1<<32)for _ in _R(6)];w4,w5,j,k=(w1-h)&M3,(w2-d)&M3,(w2-f)&M3,(w2-d-f)&M3
	for o,v in((0,w0),(8,w1),(12,w2),(16,w4),(20,w5),(24,j),(28,k)):w3(CX+o,v)
	dd=[(rg.randrange(1<<40),rg.randrange(1<<40))for _ in _R(8)]
	for ci,(da,db)in _E(dd):w6(CX+64+16*ci,da);w6(CX+72+16*ci,db)
	sa,sb,n,p,q,r=0x123456,0x789abc,0x1111,0x2222,0x3333,0x4444
	for o,v in((192,PT),(200,sa),(208,sb),(216,h),(224,d),(232,f),(240,n),(248,p),(256,q),(264,r)):w6(CX+o,v)
	for cm in _R(8):w6(RG+16*cm,ST);w6(RG+16*cm+8,RG);w6(ST+8*cm,st*4)
	for ix in _R(16384):pa=PK+64*ix;w6(pa,3);w6(pa+8,ix);w6(PT+8*ix,pa)
	o3=[]
	for oi in _R(4):
		bo=OB+oi*88;r0=(1<<37)+rg.randrange(1<<36);ic=rg.randrange(1<<35);dr=rg.randrange(1<<29,1<<30);g=rg.randrange(1<<28,1<<29);c2,c1,c0=[rg.randrange(1<<35)for _ in _R(3)];a0,b0=rg.randrange(1<<40),rg.randrange(1<<40)
		for o,v in((8,r0),(16,ic),(24,dr),(32,g),(40,c2),(48,c1),(56,c0),(64,a0),(72,b0),(80,RG)):w6(bo+o,v)
		o3.append((r0,ic,dr,g,c2,c1,c0,a0,b0))
	ob=[];t3={};e3=SB.Em(P3,m,ps=4,r0=0xdead0000);e3.x[0],e3.x[1],e3.x[2],e3.x[30],e3.x[31]=CX,OB,4,0xdead0000,0x1fff00;e3.run(pc=0,hook={st:lambda e:(ob.append(((e.x[9]-PK)//64,e.x[24],e.x[25])),None)[1]},tally=t3);rf=[];h8=[0]*8
	for r0,ic,dr,g,c2,c1,c0,a0,b0 in o3:
		rm=r0-ic
		if rm<0:continue
		s2=s6(c2)>>32;q1=(c1-h*s2)&M6;s1=s6(q1)>>32;q0=(c0-d*s2-f*s1)&M6;s0=s6(q0)>>32;a=(a0+s2*q+s1*n+s0*sa)&M6;b=(b0+s2*r+s1*p+s0*sb)&M6;f2,f1,f0=c2&M3,q1&M3,q0&M3;pk=lambda rv,v2,v1,v0:((rv>>32)<<8)|((v0>>30)<<6)|((v1>>29)<<3)|(v2>>29);rf.append((pk(rm,f2,f1,f0),a,b))
		while True:
			rm-=dr
			if rm<0:break
			dr+=g;t_=f2+w0;u2=t_>>32;f2=t_&M3;t_=f1+(w4 if u2 else w1);u1=t_>>32;f1=t_&M3;t_=f0+((k if u1 else w5)if u2 else(j if u1 else w2));u0=t_>>32;f0=t_&M3;ci=(u2<<2)|(u1<<1)|u0;h8[ci]+=1;a=(a+dd[ci][0])&M6;b=(b+dd[ci][1])&M6;rf.append((pk(rm,f2,f1,f0),a,b))
	mp=sum(c for pc,c in t3.items()if L3['.L_w22_dl3_fast_8k_mp']<=pc<L3['.L_w22_dl3_fast_8k_t'])/max(1,_N(ob)-4);return _D(ok=bool(ob==rf and all(h8)),dl3_nodes=_N(ob),dl3_eq=(ob==rf),dl3_dyn_raw=round(mp,3),dl3_h8=h8)
W24_OP={'lf':66.0,'lg':66.25,'exc':0.00573,'W':13.7,'p_min':19,'p_cut':34.0,'p_mid':39.0,'p_lat':39.0,'lx2':66.25,'slack':86.0,'slack_b':None,'w_sb':64,'c_tail_z6':292.0,'margin':0.005,'work_allow':1.0}
W24_NC27=1.25e-8;W24_C4=13.8
W24_CLAT_415=4.3770;W24_CLAT_410=4.3610;W24_CLAT_39=4.3110;W24_CLAT_415_NO_DA=4.3850;W24_CLAT_415_NO_DL3=4.4050;W24_CLAT_415_NO_TOPT=4.3940;W24_CLAT_415_DA_ONLY=4.4220
W24_GF_CAP=13.0;W24_MR2_CAP=40000.0;W24_MR3_CAP=56300.0
W24_CRT_AN6=203.0;W24_CRT_AN6_NOLS64=231.0
W24_CRT_AL={7:206.0,9:320.0,10:375.0};W24_CRT_AL_NOLS64={7:253.0,9:379.0,10:441.0}
W24_G14_CRT=669.0;W24_G14_CRT_NOLS64=852.0
_W24_Q10=_T(a*3*(1<<51)+1 for a in(158,153,145,139,132,127,103,73,68,62))
_w24_r=lambda n:sum((1<<30)+(q+(1<<30)-1)//(1<<30)for q in _W24_Q10[:n])
W24_CRT_R6,W24_CRT_R7,W24_CRT_R9,W24_CRT_R10=_w24_r(6),_w24_r(7),_w24_r(9),_w24_r(10)
W24_CRT_EXTRA_ROWS=W24_CRT_R6+W24_CRT_R7+W24_CRT_R9+W24_CRT_R10
W24_CRT_EXTRA_B=(W24_CRT_R6+W24_CRT_R7)*64+(W24_CRT_R9+W24_CRT_R10)*128
W24_CRT_EXTRA_COLD_IR=144.*W24_CRT_EXTRA_ROWS
def w24_clear_caches(M):
	M._AB_C.clear();M._QL.clear();M.W10_MUL_C.clear();M.W10_N4_C.clear();M.AH.clear();_ENV_C.clear();_S4_CY_C.clear();M.Im.clear()
def w24_crt_key(M):return(bool(M.W24_CRT_PRIV_ON),bool(getattr(M,'W23_CRT14_JHI50_ON',False)),W24_CRT_AN6,W24_CRT_AL[7],W24_CRT_AL[9],W24_CRT_AL[10],W24_G14_CRT,W23_G14_CRT)
_W24_BP_C={}
def w24_be_part(M,nf,b1=61.5,lf=66.,bp=198.):
	ck=(nf,b1,lf,bp)
	if ck in _W24_BP_C:return _W24_BP_C[ck]
	rh=M.Ki
	def m1(lo,hi,st=80):
		if hi<=lo:return 0.
		h=(hi-lo)/st;return sum(rh((nf-(lo+(i+.5)*h))/b1)/(lo+(i+.5)*h)for i in _R(st))*h
	def m2(lo,hi,st=32):
		if hi<=2.*b1 or hi<=lo:return 0.
		le,up=max(lo,2.*b1),hi-b1
		if up<=b1:return 0.
		h1=(up-b1)/st;t=0.
		for i in _R(st):
			t1=b1+(i+.5)*h1;a,b=max(b1,le-t1),min(up,hi-t1)
			if b>a:h2=(b-a)/16.;t+=sum(rh((nf-t1-(a+(j+.5)*h2))/b1)/(a+(j+.5)*h2)for j in _R(16))*h2/t1*h1
		return .5*t
	def m3(lo,hi,st=10):
		if hi<=3.*b1 or hi<=lo:return 0.
		le,up=max(lo,3.*b1),hi-2.*b1
		if up<=b1:return 0.
		h1=(up-b1)/st;t=0.
		for i in _R(st):
			t1=b1+(i+.5)*h1
			for j in _R(st):
				t2=b1+(j+.5)*h1;a,b=max(b1,le-t1-t2),min(up,hi-t1-t2)
				if b>a:h3=(b-a)/8.;t+=sum(rh((nf-t1-t2-(a+(k+.5)*h3))/b1)/(a+(k+.5)*h3)for k in _R(8))*h3/(t1*t2)*h1*h1
		return t/6.
	r1=m1(b1,lf);g1=m1(lf,2.*b1);f=m1(2.*b1,2.*lf);c=m2(2.*b1,2.*lf);g3=_Z(int(3.*b1));m=m1(2.*lf,g3);n=m2(2.*lf,g3);u3=min(bp,3.*lf);g=m1(g3,u3);d=m2(g3,u3)+m3(3.*b1,u3);e=r1+g1+f+c+m+n+g+d;l=((c+d)/e,(f+c)/e,(g+d)/e);_W24_BP_C[ck]=l;return l
def w24_be_eff(M,Be,nf,b1,lf,bp):
	if not getattr(M,'W24_COF_GAP_MR_ON',False)or Be<=0. or b1!=61.5 or lf!=66. or bp!=198:return Be
	fk,f2,f3=w24_be_part(M,nf,b1,lf,_Z(bp));assert 0.<fk<1. and 0.<f2+f3<1.;ev=fk*Be+W24_GF_CAP+f2*W24_MR2_CAP+f3*W24_MR3_CAP;assert 0.<ev<Be;return ev
_W24_MR_C={}
def w24_verify_cof_gap_mr_emu(pt_path,M_mod,n_rand=1):
	import random,stor_bound as SB;ck=(str(pt_path),n_rand)
	if ck in _W24_MR_C:
		r=_D(_W24_MR_C[ck]);r['caps_ok']=bool(r['gf_billed']<=W24_GF_CAP and r['mr2_billed']<=W24_MR2_CAP and r['mr3_billed']<=W24_MR3_CAP);r['ok']=bool(r['gf_exact']and r['mr_fn']==0 and r['mr_fp']==0 and r['caps_ok']);return r
	ex=_ex(SB,pt_path);i0=next(i for i,l in _E(ex)if l=='_w24_cof_gap_filter_v2200_asm:');Pc,Lc=SB._c([l for l in ex[i0:]if l.endswith(':')or not l.startswith('.')]);pg,pm=Lc['_w24_cof_gap_filter_v2200_asm'],Lc['_w24_mont_mr_base2_asm'];M6=(1<<64)-1;rg=random.Random(20261225);ts=[0,1,(1<<65)+1,(1<<66)-1,1<<66,(1<<123)-1,1<<123,(1<<132)-1,1<<132,(1<<184)-1,1<<184,(1<<198)-1,1<<198]+[(1<<(b-1))|rg.getrandbits(b-1)for b in _R(1,220,3)];ge=True;gm=0
	for v in ts:
		b=v.bit_length();xp=0 if b<=66 else 1 if b<=123 else 2 if b<=132 else 1 if b<=184 else 3 if b<=198 else 1;em=SB.Em(Pc,bytearray(256),ps=4,r0=0xdead0000)
		for k in _R(4):em.x[k]=(v>>(64*k))&M6
		em.x[30]=0xdead0000;ic=em.run(pc=pg);ge&=(em.x[0]==xp);gm=max(gm,ic)
	def gp(b):
		while True:
			c=(1<<(b-1))|(rg.getrandbits(b-1)|1)
			if M_mod.LE(c):return c
	def rmr(N):
		m=bytearray(4096)
		for k in _R(4):m[0x100+8*k:0x108+8*k]=((N>>(64*k))&M6).to_bytes(8,'little')
		em=SB.Em(Pc,m,ps=4,r0=0xdead0000);em.x[0],em.x[30],em.x[31]=0x100,0xdead0000,0xF00;ic=em.run(pc=pm);return em.x[0],ic
	fn=fp=m2=m3=0
	for cn,er,w3 in((341,0,0),(561,0,0),((1<<127)-1,1,0),((1<<132)-1,0,2),((1<<198)-25,0,3),((1<<198)-17,1,3),((1<<198)-1,0,3)):
		rv,ic=rmr(cn)
		if rv!=er:fp+=er;fn+=1-er
		if w3==2:m2=max(m2,ic)
		elif w3==3:m3=max(m3,ic)
	for _ in _R(n_rand):
		for b,w3 in((132,False),(198,True)):
			rv,ic=rmr(gp(b));fp+=(rv!=1);m3=max(m3,ic)if w3 else m3;m2=max(m2,ic)if not w3 else m2
			cv=(gp(66)*gp(66))if not w3 else(gp(66)*gp(66)*gp(66));rv,ic=rmr(cv);fn+=(rv!=0);m3=max(m3,ic)if w3 else m3;m2=max(m2,ic)if not w3 else m2
	gb,b2,b3=round(gm*1.05,2),round(m2*1.05,1),round(m3*1.05,1);a=bool(gb<=W24_GF_CAP and b2<=W24_MR2_CAP and b3<=W24_MR3_CAP)
	r=_D(ok=bool(ge and fn==0 and fp==0 and a),gf_exact=ge,gf_vectors=_N(ts),gf_max_raw=gm,gf_billed=gb,gf_cap=W24_GF_CAP,mr_fn=fn,mr_fp=fp,mr2_max_raw=m2,mr2_billed=b2,mr2_cap=W24_MR2_CAP,mr3_max_raw=m3,mr3_billed=b3,mr3_cap=W24_MR3_CAP,caps_ok=a);_W24_MR_C[ck]=_D(r);return r
_W24_CRT_C={}
def _ccok(r):return bool(r['g6_billed']<=W24_CRT_AN6 and all(r[f'g{g}_billed']<=W24_CRT_AL[g]and r[f'g{g}_nols64']<=W24_CRT_AL_NOLS64[g]for g in(7,9,10))and r['g14_billed']<=W24_G14_CRT and r['g14_nols64']<=W24_G14_CRT_NOLS64)
def w24_verify_crt_priv_emu(pt_path,M_mod):
	import random,stor_bound as SB;ck=str(pt_path)
	if ck in _W24_CRT_C:
		r=_D(_W24_CRT_C[ck]);a=_ccok(r);r['caps_ok']=a;r['ok']=bool(r['all_exact']and a);return r
	ex=_ex(SB,pt_path);rg=random.Random(20261225);ae=True;res={}
	for G,sy,ts,qs,st,nl,vt in((6,'_w24_crt6_vart_priv2x30_ls64_asm',(128,131,151,165,173,176),M_mod.W18_MPRIME_Q[:6],64,0,True),(7,'_w24_crt7_priv2x30_ls64_asm',(192,),M_mod.W18_MPRIME_Q[:7],64,15,False),(9,'_w24_crt9_priv2x30_ls64_asm',(256,),M_mod.W18_MPRIME_Q[:9],128,19,False),(10,'_w24_crt10_priv2x30_ls64_asm',(256,),M_mod.W18_MPRIME_Q[:10],128,21,False),(14,'_w24_crt14_priv2x30_opt_ls64_asm',(384,),W19_Q14,128,58,False)):
		ok_,mx=_w24_crt_run(ex,SB,G,sy,ts,qs,st,rg,vt);ae&=ok_;res[f'g{G}_raw']=round(mx,2);res[f'g{G}_billed']=round(mx*1.05,2)
		if vt:res['g6_cap']=W24_CRT_AN6
		else:res[f'g{G}_nols64']=round((mx+3.*nl)*1.05,2)
	a=_ccok(res);res['all_exact']=ae;res['caps_ok']=a;res['ok']=bool(ae and a);_W24_CRT_C[ck]=_D(res);return res
_AP={A:(1<<A,1<<A-1,(1<<A)-1,A,2*A,3*A,4*A,5*A)for A in(32,44,88)}
def _mh_k(a,b,S=44):
	B,F,G,C,Q,R,T,U=_AP[S];A=(a[0]+(a[1]<<C)+(a[2]<<Q)+(a[3]<<R)+(a[4]<<T)+(a[5]<<U))*(b[0]+(b[1]<<C)+(b[2]<<Q)+(b[3]<<R)+(b[4]<<T)+(b[5]<<U));v=[]
	for _ in _R(10):
		x=A&G
		if x>=F:x-=B;A+=B
		v.append(x);A>>=C
	P,N,O,L,J,K,D,E,H,I=v;M=A
	if M:I+=2*M;H-=M;E-=2*M;K+=4*M;J-=3*M
	if I:H+=2*I;E-=I;D-=2*I;J+=4*I;L-=3*I
	if H:E+=2*H;D-=H;K-=2*H;L+=4*H;O-=3*H
	if E:D+=2*E;K-=E;J-=2*E;O+=4*E;N-=3*E
	if D:K+=2*D;J-=D;L-=2*D;N+=4*D;P-=3*D
	return P,N,O,L,J,K
_S4_CY_STATS={'calls':0,'max_bytes':0};_S4_CY_C={};_SB_MOD=None
def s4_cy_gbatch(M,pb,leaf=9,L=None,c_leaf=22e3,b_leaf=None):
	global _SB_MOD
	if L is not None and L>=2 and M.W10_COF_4ARY_ON and M.W9_CSRT_COF_ON:
		pbi=_cl(pb);cb=((W23_CRT14_TBL_BYTES if M.W23_CRT14_JHI50_ON else W22_CRT14_TBL_BYTES)if M.W22_CRT14_PRIV_ON else 0)+(W24_CRT_EXTRA_B if getattr(M,'W24_CRT_PRIV_ON',False)else 0);ck=(pbi,leaf,L,_Z(c_leaf),b_leaf,cb,M._c14(),w24_crt_key(M),M.W20_COF_LEAF_ON,M.W14_COF_WRAP_BARRETT_ON);r=_S4_CY_C.get(ck)
		if r is None:
			if _SB_MOD is None:import stor_bound as _SB_MOD
			H_b=382 if leaf==6 else(b_leaf if b_leaf is not None else leaf*64);nb=_SB_MOD.s4_cy_node_bytes(H_b,L,pbi,cb)
			if nb>=(1<<63):r=(1e99,nb)
			else:kl=(H_b+63)//64;qb=5570. if H_b<=384 else 9170. if H_b<=472 else 14370.;r=(M.CY(pbi,leaf=leaf,L=L,b_leaf=b_leaf)+max(0.,max(_Z(c_leaf),225.*kl*kl)-qb),nb)
			_S4_CY_C[ck]=r
		v,nb=r
		if nb<(1<<63):
			_S4_CY_STATS['calls']+=1
			if nb>_S4_CY_STATS['max_bytes']:_S4_CY_STATS['max_bytes']=nb
		return v
	return M.BS(pb,leaf=leaf,L=L,c_leaf=c_leaf,b_leaf=b_leaf)
def w23_verify_crt14_jhi50_emu(pt_path):
	import random as R,stor_bound as S;ex=S._e(open(pt_path,encoding='ascii').read());i0=next(i for i,l in _E(ex)if l=='_w23_crt14_jhi50_u384_ls64_asm:');i1=next(i for i in _R(i0+1,_N(ex))if ex[i]=='.Lw23c_ret:')+2;Pc,Lc=S._c([l for l in ex[i0:i1]if l.endswith(':')or not l.startswith('.')]);M6,M5=(1<<64)-1,(1<<50)-1;Q,P=W19_Q14,W19_P14;Ms=[P//q for q in Q];iv=[pow(Ms[i],-1,Q[i])for i in _R(14)];iq=[((1<<120)+q-1)//q for q in Q];LM=P-(P>>50)-1;rg=R.Random(20261225);tX=[0,1,2,(1<<384)-1,1<<384,LM,LM-1,0,LM,P//2,P//3]+[rg.randrange(LM+1)for _ in _R(21)];mc={};OA,RA,CA,TA=65536,131072,196608,262144;hk=all(((q-1)>>50)<1024 for q in Q)
	def w(a,v):
		for l in _R(14):mc[a+8*l]=(v>>(64*l))&M6
		mc[a+112]=mc[a+120]=0
	for i in _R(14):mc[CA+8*i]=iq[i]
	for k in _R(15):w(CA+128+128*k,k*P)
	LB=[0x10000000000+i*(1<<58)for i in _R(14)];JB=[0x200000000000000+g*(1<<58)for g in _R(3)]
	for i,p in _E(LB[:6]+[JB[0]]+LB[6:10]+[JB[1]]+LB[10:]+[JB[2]]):mc[TA+8*i]=p
	for j,X in _E(tX):
		h=[]
		for i in _R(14):u=((X%Q[i])*iv[i])%Q[i];mc[RA+(14*j+i)*8]=u;lo=u&M5;h.append(u>>50);w(LB[i]+(lo<<7),lo*Ms[i])
		for g,ri in _E(((0,5),(5,10),(10,14))):
			ig=vg=0
			for sh,i in _E(_R(*ri)):ig|=h[i]<<(10*sh);vg+=(h[i]<<50)*Ms[i]
			w(JB[g]+(ig<<7),vg)
	e=S.Em(Pc,mc,ps=4,r0=0xdead0000);e.x[0],e.x[1],e.x[2],e.x[3],e.x[4],e.x[30],e.x[31]=OA,_N(tX),RA,CA,TA,0xdead0000,327680;tc={};e.run(pc=0,tally=tc);gt=sum(mc.get(OA+8*l,0)<<(64*l)for l in _R(6*_N(tX)+8));ep=sum(X<<(384*j)for j,X in _E(tX));wo=sum(c for p,c in tc.items()if Lc['.Lw23c_w']<=p<Lc['.Lw23c_ret']-12)/_N(tX);bl=round(wo*1.05,2);bn=round((wo+108.)*1.05,2)
	return _D(ok=bool(hk and gt==ep and bl<=W23_G14_CRT and bn<=W23_G14_CRT_NOLS64),words=_N(tX),hi10_ok=hk,exact_eq=(gt==ep),ir_per_word=round(wo,2),billed_ls64=bl,cap_ls64=W23_G14_CRT,billed_nols64=bn,cap_nols64=W23_G14_CRT_NOLS64,tbl_eib=round(W23_CRT14_TBL_BYTES/(1<<60),4))
def w23_verify_la_u192_emu(v32_path,M_mod):
	import random as R,stor_bound as S;ex=S._e(open(v32_path,encoding='ascii').read());M6=(1<<64)-1;r=M_mod._U;z6=pow(M_mod._q,10,r);rg=R.Random(20261225);i0=next(i for i,l in _E(ex)if l=='_w23_la_row_tail_u192_batch_asm:');i1=next(i for i in _R(i0+1,_N(ex))if ex[i]=='.Lw23t_ret:')+2;Pt,Lt=S._c([l for l in ex[i0:i1]if l.endswith(':')or not l.startswith('.')]);c2,c3,mu,Bi=(1<<320)%r,(1<<384)%r,(1<<381)//r,(1<<61)*r;mt={};OA,RA,CX=65536,131072,524288
	for l in _R(4):mt[CX+8*l]=(r>>(64*l))&M6;mt[CX+112+8*l]=(c2>>(64*l))&M6;mt[CX+144+8*l]=(c3>>(64*l))&M6
	for l in _R(3):mt[CX+32+8*l]=(z6>>(64*l))&M6
	mt[CX+56]=mu>>64;mt[CX+64]=mu&M6
	for l in _R(5):mt[CX+72+8*l]=(Bi>>(64*l))&M6
	M2,M3=(1<<302)-1,(1<<313)-1;er=[]
	for j in _R(32):
		b=[0]*6 if j==0 else[M2,0,M2,0,M2,0]if j==1 else[0,M2,0,M2,0,M2]if j==2 else[0,M3,M3,0,0,M3]if j==3 else[M3,0,0,M3,M3,0]if j==4 else[r-1,0,r-1,0,0,0]if j==5 else[rg.randrange(1<<313)for _ in _R(6)]
		for i,v in _E(b):
			for l in _R(5):mt[RA+240*j+40*i+8*l]=(v>>(64*l))&M6
		er.append(((b[0]-b[1])-(b[4]-b[5])+z6*((b[2]-b[3])+(b[4]-b[5])))%r)
	e=S.Em(Pt,mt,ps=4,r0=0xdead0000);e.x[0],e.x[1],e.x[2],e.x[3],e.x[30],e.x[31]=OA,RA,32,CX,0xdead0000,589824;tc={};e.run(pc=0,tally=tc);gr=[sum(mt.get(OA+32*j+8*l,0)<<(64*l)for l in _R(4))for j in _R(32)];wt=sum(c for p,c in tc.items()if Lt['.Lw23t_lp']<=p<Lt['.Lw23t_ret']-6)/32.;bt=round(wt*1.05+38.9,2)
	j0=next(i for i,l in _E(ex)if l=='_w23_mont4_r254_batch_asm:');j1=next(i for i in _R(j0+1,_N(ex))if ex[i]=='.Lw23m_ret:')+2;Pm,Lm=S._c([l for l in ex[j0:j1]if l.endswith(':')or not l.startswith('.')]);mm={};mm[262176]=(-pow(r,-1,1<<64))&M6;Ri=pow(1<<256,-1,r)
	for l in _R(4):mm[262144+8*l]=(r>>(64*l))&M6
	prs=[(0,0),(1,1),(r-1,r-1),(r-1,1),(1,r-1)]+[(rg.randrange(r),rg.randrange(r))for _ in _R(27)];em_=[]
	for j,(a,bv)in _E(prs):
		for l in _R(4):mm[131072+32*j+8*l]=(a>>(64*l))&M6;mm[196608+32*j+8*l]=(bv>>(64*l))&M6
		em_.append((a*bv*Ri)%r)
	e2=S.Em(Pm,mm,ps=4,r0=0xdead0000);e2.x[0],e2.x[1],e2.x[2],e2.x[3],e2.x[4],e2.x[30],e2.x[31]=65536,131072,196608,32,262144,0xdead0000,327680;tm={};e2.run(pc=0,tally=tm);gm=[sum(mm.get(65536+32*j+8*l,0)<<(64*l)for l in _R(4))for j in _R(32)];wm=sum(c for p,c in tm.items()if Lm['.Lw23m_lp']<=p<Lm['.Lw23m_ret']-5)/32.;bm=round(wm*1.05,2)
	return _D(ok=bool(z6.bit_length()==192 and r.bit_length()==254 and gr==er and gm==em_ and bt<=W23_LA_TAIL_U192 and bm<=W23_LA_MONT4),z6_bits=z6.bit_length(),tail_rows=32,tail_exact=(gr==er),tail_raw_ir=round(wt,2),tail_billed=bt,tail_cap=W23_LA_TAIL_U192,mont4_pairs=32,mont4_exact=(gm==em_),mont4_raw_ir=round(wm,2),mont4_billed=bm,mont4_cap=W23_LA_MONT4)
_OM=(1,-1,-1,-1,1,0),(-1,1,1,1,0,0),(1,1,0,1,-1,0),(0,0,1,0,0,1),(-1,0,0,0,0,1),(1,0,0,-1,0,-1),(0,-1,0,-1,1,0),(1,0,0,0,1,-1),(0,1,1,1,0,1),(-3,0,2,1,0,1),(0,1,0,0,0,0),(1,0,-1,0,0,0),(-1,2,2,1,0,1),(-1,0,0,1,0,2),(-1,-1,-1,0,-1,1);_IK=_IC=None
def AJ(m):
	B=[A[:]for A in m];H=1;D=1
	for A in _R(6):
		if B[A][A]==0:
			for E in _R(A+1,6):
				if B[E][A]:B[A],B[E]=B[E],B[A];D=-D;break
			else:return 0
		I=B[A][A];J=B[A]
		for K in _R(A+1,6):
			F_=B[K];L=F_[A]
			for G in _R(A+1,6):F_[G]=(F_[G]*I-L*J[G])//H
		H=I
	return D*B[5][5]
def _b(a,b):
	if math.gcd(*a,*b)>1:return False
	global _IK,_IC
	if _IC is None:
		if _IK is None:
			H=[[[1 if B==A else 0 for B in _R(6)]for A in _R(6)]for _ in _R(6)];Q=0
			for E in _R(1,6):
				H[E][0]=H[0][E]
				for R in _R(E,6):H[E][R]=H[R][E]=_OM[Q];Q+=1
			_IK=H
		H=_IK;_IC=[[[H[C][A][B]for C in _R(6)]for B in _R(6)]for A in _R(6)]
	S=_IC;V=math.sumprod;O=[[V(a,S[A][B])for B in _R(6)]for A in _R(6)];P=[[V(b,S[A][B])for B in _R(6)]for A in _R(6)];N=math.gcd(AJ(O),AJ(P))
	if N==1:return True
	A=[[x%N for x in r]for r in O+P]+[[N if B==A else 0 for B in _R(6)]for A in _R(6)]if N else O+P;Y=_N(A);L=0
	for I in _R(6):
		while True:
			M=[B for B in _R(L,Y)if A[B][I]]
			if not M:return False
			if _N(M)==1:
				D=M[0]
				if D!=L:A[L],A[D]=A[D],A[L]
				if abs(A[L][I])!=1:return False
				L+=1;break
			D=min(M,key=lambda i:abs(A[i][I]))
			if A[D][I]<0:A[D]=[-x for x in A[D]]
			Z=A[D][I];d=A[D]
			for E in M:
				if E==D:continue
				W=A[E];e=W[I]//Z
				for X in _R(I,6):W[X]-=e*d[X]
	return True
