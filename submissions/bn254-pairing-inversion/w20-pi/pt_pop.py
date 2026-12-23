import bisect,math
from fractions import Fraction as F
OS=()
L2=math.log(2.)
def _mc(n,p,lo,hi):c=[F(round((lo*(n-i)/n)*100),100)for i in range(n)]+[F(0)];c+=[F(round(hi*(i/p)**1.35*100),100)for i in range(1,p+1)];return tuple(c)
W19_GRIDS={'64x64':(_mc(36,27,-.74,1.58),2048,9018,.6865,7370.),'36x36':(_mc(20,15,-.72,1.5),1024,3045,.693,2510.),'24x24':(_mc(13,10,-.7,1.45),512,1431,.7005,1192.),'12x12':(tuple(F(x,100)for x in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)),256,423,.718,359.),'8x8':(_mc(4,3,-.6,1.1),128,216,.738,187.),'4x4':(tuple(F(x,100)for x in(-35,-12,20)),64,48,.79,43.2),'2x2':((F(-15,100),),32,12,.8765,11.8)}
W19_LADDER=((19.,21.25,'64x64','24x24',0.),(21.25,23.25,'36x36','12x12',0.),(23.25,25.25,'24x24','12x12',0.),(25.25,27.75,'12x12','4x4',0.),(27.75,29.5,'8x8','4x4',0.),(29.5,31.75,'4x4','2x2',0.),(31.75,32.25,'2x2','2x2',10.))
W19_B1_T=tuple((a,b,(8.*W19_GRIDS[g][3]+W19_GRIDS[h][3])/9.,W19_GRIDS[g][4]+.875*W19_GRIDS[h][4],W19_GRIDS[g][2]*(W19_GRIDS[g][1]+1)+W19_GRIDS[h][2]*(W19_GRIDS[h][1]+1),W19_GRIDS[g][2]+W19_GRIDS[h][2],f)for(a,b,g,h,f)in W19_LADDER)
W19_Q14=tuple(a*3*(1<<50)+1 for a in(159,163,206,213,223,241,254,255,264,278,290,306,309,316))
W19_P14=math.prod(W19_Q14);W19_G14_CRT=1085.;W19_G14_PK=25.1;W19_NOP=181835112
W17_PT16_CUTS=(44.5,46.,46.75,49.25,49.25,50.25,53.25,54.25,55.75,57.5,59.,59.75,61.5,62.25,64.)
W17_PT16_IR=tuple(x*1.125 for x in(80530636800.,40265318400.,20132659200.,10066329600.,5033164800.,2516582400.,72e7,36e7,18e7,9e7,45e6,22e6,11e6,6e6,3e6,15e5))
W20_CLAT=4.517;W20_CLAT_39=4.4585;W20_CLAT_NOPP3I=5.06543;W20_CLAT_NOPP3I_39=4.980
W20_CLAT_665=4.5700;W20_CLAT_660=4.5260;W20_CLAT_655=4.4835;W20_CLAT_W20_39=4.4965
W20_PT16_CUTS=(43.06,44.69,46.31,47.94,49.56,51.19,52.81,54.44,56.06,57.69,59.31,60.94,61.75,63.38,65.0)
W20_PT16_IR=(90.6e9,45.3e9,22.7e9,7.78e9,3.89e9,1.95e9,8.1e8,4.05e8,2.03e8,1.01e8,5.06e7,1.26e7,6.19e6,3.38e6,1.69e6,8.44e5)
W20_COF_D2=2490.;W20_COF_FB=3640.;W20_LEAF_198=2560.;W20_LEAF_383=5570.;W20_LEAF_472=9170.
W20_B15_SZ12=3.27;W20_B15_SZ3=3.21;W20_B15_SNAP=4.92;W20_B15_BLD=2.58;W20_SZ_LT=.197;W20_NC27=1.90e-8;W20_RING_INIT=75e4
W19_OP=dict(lf=65.,lg=65.5,exc=.00666,W=13.,p_min=19,p_cut=34.,p_mid=39.,p_lat=39.,lx2=65.5,slack=86.,slack_b=None,w_sb=64,c_tail_z6=292.,margin=.005,work_allow=1.)
W16_AL={4:87.,5:138.,6:194.,7:274.,8:348.};W16_AN={4:115.,5:173.,6:243.,7:325.,8:408.};W17_AL={4:87.,5:137.,6:192.,7:267.,8:343.};W17_AN={4:115.,5:168.,6:231.,7:315.,8:400.}
def w19_b1_eval(A0,Q,b,l,L,K,R,x,CU,CO,J1,AV,BO,I,S,k,Dp):
	D=lambda a,c:A0*.5*(2.**(2.*c)/(2.*c*L-1.)-2.**(2.*a)/(2.*a*L-1.))
	app=sum(AV*t[2]*math.log(t[1]/t[0])for t in W19_B1_T)
	sec=sum(A0*(2.**Q(t[1])-2.**Q(t[0]))*b*(CO+2.+t[6]+J1*t[3])for t in W19_B1_T)
	hs=sum(D(t[0],t[1])*K*t[4]for t in W19_B1_T);ks=sum(D(t[0],t[1])*t[5]for t in W19_B1_T)
	p1=max(8.*K*t[4]*CU*(2.**t[1])for t in W19_B1_T)
	pts=sorted(set(Dp)|{t[0]for t in W19_B1_T}|{t[1]for t in W19_B1_T});gw=0
	for(a,c)in zip(pts[:-1],pts[1:]):
		if c<=I:t=next(z for z in W19_B1_T if z[0]<=.5*(a+c)<=z[1]);v=8.*R*A0*.5*(2.**Q(c)-2.**Q(a))*8.+8.*D(a,c)*K*t[4]*8.+56.*D(a,c)*64.*t[5]
		else:v=8.*R*A0*.5*(2.**Q(c)-2.**Q(a))+8.*D(a,c)*K*2.+56.*D(a,c)*K
		gw+=max(1,math.ceil(v/BO))
	return W19_B1_T[0][2],W19_B1_T[-1][2],app,sec,hs,ks,p1,gw
def w19_b1_dq(Bn):return all((lambda r:r[1]==F(1)and len(r[0])==Ke)(Bn(cs))for(cs,_,Ke,_,_)in W19_GRIDS.values())
def w19_ab_g14(H,I,W,k,U,Z,X,Y,r,K,L,_zp,_op,_r3p,a,J):
	s=(int(H)*64+383)//384;P=max(2,(s-1).bit_length());h=([(1<<P,P,0.)]if P<=50 else[])+([(3*(1<<(P-2)),P-2,_r3p*14.)]if P>=3 and P-2<=50 and 3*(1<<(P-2))>=s else[])
	for(Q,b,A5)in h:
		if Q*((1<<384)-1)**2>=W19_P14-(W19_P14>>50)or any((q-1)%Q!=0 for q in W19_Q14):continue
		i=float(Q);j=a(b,i);A6=(K*(_zp-2.*j)if K>0. and b>=4 else 0.)+(L*(_op-2.*j)if L>0. and b>=4 else 0.)
		t=(14.*(I*j*b+A6)+W*W19_G14_CRT+k*W19_G14_PK*14.+U*Z*14.+I/3.*A5+(I*14.*Y if i>r else 0.)+X*14.)*i
		if t<J:J=t
	return J
_ENV_C={}
def _cm(mu,fb):
	if mu<=0.:return 1.
	rhs=fb*L2/mu;phi=lambda d:(1.+d)*math.log1p(d)-d if d>1e-6 else .5*d*d-d*d*d/6.;lo,hi=0.,max(2.*math.sqrt(rhs),rhs+2.)
	while phi(hi)<rhs:hi*=2.
	for _ in range(80):
		m=.5*(lo+hi)
		if phi(m)<rhs:lo=m
		else:hi=m
	return 1.+hi*(1.+1e-9)
_PTS=[1]
while _PTS[-1]<(1<<57):_PTS.append(min(1<<57,max(_PTS[-1]+1,int(math.floor(_PTS[-1]*1.005)))))
_SQ_T={T:((1<<T)-1)**2 for T in range(64,257)};_SQ_384=((1<<384)-1)**2
def _fast_m1(M,is_p):
	I,W,k,U=(3.,1.05,.55,2.)if is_p else(3.,1.,1.,1.);u=2.78125;_w16c=bool(M.W16_COF_B15_ON and M.W15_COF_B15_ON and M.W12_COF_B15_ON and M.W11_COF_B15_ON);_w17c=bool(M.W17_COF_B15_ON and _w16c);_w18n=bool(M.W18_COF_NTT_LLL_ON and _w17c);_w18g=bool(M.W18_COF_G10_ON and _w17c);v=M.W18_NTT_V if _w18n else 1.875;Y=(M.W15_TR8_U1 if M.W15_COF_B15_ON and M.W12_COF_B15_ON else 5.53125)if M.W11_COF_B15_ON else 5.625;Z=M.W16_PW_Z if _w16c else 4.375;r=M.r;l_c=69.;w_c=44.4
	def a(st,Gi):A=min(st,6 if Gi>r else 3);return(A*v+max(0,st-A)*u)/max(1,st)
	def xf(Mp,Um):A=(Um+63)//64;return((8.45 if Um==128 else 12.35 if A<=2 else 12. if Um==192 else 16.75 if A==3 else(15.25 if Um==256 else 19.35)if A==4 else 4.5*A+5.)if _w18n else(8.5 if Um==128 else 14.1 if A<=2 else(12. if _w17c else 13.5)if Um==192 else(19. if _w17c else 20.)if A==3 else((15.3 if _w17c else 16.5)if Um==256 else(20.6 if _w17c else 21.6))if A==4 else 4.5*A+5.)if _w16c else(11.625 if Um==128 else 13.625 if A<=2 else 16.625 if Um==192 else 18.625 if A==3 else(20.625 if Um==256 else 22.625)if A==4 else 4.5*A+5.))*Mp
	_mp=M.W18_MPRIME_Q if _w18g else M.W10_MPRIME_Q;_al=W17_AL if _w17c else W16_AL if _w16c else M.Al;_an=W17_AN if _w17c else W16_AN if _w16c else M.An;_r3p=M.W15_R3_PEN if M.W15_COF_B15_ON and M.W12_COF_B15_ON and M.W11_COF_B15_ON else 30.;Gs=(4,5,6,7,8,9,10)if _w18g else(4,5,6,7,8);gi=[]
	for G in Gs:
		g=M.W18_MPRIME_P[G]if G>8 else M.W10_MPRIME_P[G];gl=g-(g>>50);lg=math.log2(g);td={}
		for T in((256,)if G>8 else range(64,255)):A3=xf(G,T);A4=M.W18_AL[G]if G>8 else(_al[G]if(T==128 and G in(4,5))or(T==192 and G in(6,7,8))else _an[G])if M.W11_COF_B15_ON else(M.Ap[G]if T==192 else M.Ao[G]);td[T]=(gl-1)//_SQ_T[T],W*A4,k*A3,U*Z*G
		p2=[None]*52;p3=[None]*54
		for P in range(2,52):
			if all((q-1)%(1<<P)==0 for q in _mp[:G]):q=1<<P;fi=float(q);jf=a(P,fi);p2[P]=q,fi,G*(I*jf*P),I*G*Y if fi>r else 0.
		for P in range(3,54):
			if P-2<=51 and all((q-1)%(3<<(P-2))==0 for q in _mp[:G]):q=3<<(P-2);b3=P-2;fi=float(q);jf=a(b3,fi);p3[P]=q,fi,G*(I*jf*b3),I/3.*(_r3p*G),I*G*Y if fi>r else 0.
		gi.append((G,lg,G>8,td,p2,p3))
	w19=bool(M.W19_COF_G14_ON and _w18g);g14q=(W19_P14-(W19_P14>>50)-1)//_SQ_384;g2=[None]*51;g3=[None]*53;wc=W*W19_G14_CRT;kp=k*W19_G14_PK*14.;uz=U*Z*14.
	for P in range(2,51):
		if(1<<P)<=g14q and all((q-1)%(1<<P)==0 for q in W19_Q14):fi=float(1<<P);jf=a(P,fi);g2[P]=(14.*(I*jf*P)+wc+kp+uz+(I*14.*Y if fi>r else 0.))*fi
	for P in range(3,53):
		if P-2<=50 and(3<<(P-2))<=g14q and all((q-1)%(3<<(P-2))==0 for q in W19_Q14):q=3<<(P-2);b3=P-2;fi=float(q);jf=a(b3,fi);g3[P]=(14.*(I*jf*b3)+wc+kp+uz+I/3.*(_r3p*14.)+(I*14.*Y if fi>r else 0.))*fi
	A0l=M.A7[0]*M.A7[1];a7i=[(o,((1<<o)-1)**2)for o in(54,52,50,48,46,44)]
	def ev(H):
		H=math.ceil(max(H,1.));B=max(2,math.ceil(math.log2(H)));c=float(1<<B);N=a(B,c)
		if B>55:N=44.2/9.
		elif B>54:N=39.7/9.
		elif B==54:N=N*28./25.76
		elif B<3:N=30.5/9.
		J=(3.*(I*N*B)+W*(150. if B>54 else l_c)+U*Z*3.+(I*3.*Y if c>r else 0.))*c
		if B>=3 and B-2<=54 and 3*(1<<(B-2))>=H:
			Q=float(3*(1<<(B-2)));O=B-2;R=a(O,Q)
			if O>52:R=39.7/9.
			elif O==52:R=R*28./25.76
			elif O<3:R=30.5/9.
			m=(3.*(I*R*O)+W*(250. if O>52 else l_c+90.)+U*Z*3.+(I*3.*Y if Q>r else 0.))*Q
			if m<J:J=m
		if I==3. and math.ceil(H/2.)<=512:
			n=(1.5 if U>=2. else 1.)*M.AG(max(1,math.ceil(H/2.)))
			if n<J:J=n
		for(o,sqo)in a7i:
			d=math.ceil(H*64./o)
			if d<=(1<<40)and d*sqo<A0l:
				S=max(2,math.ceil(math.log2(d)));e=float(1<<S);f=a(S,e)if S>=3 else 30.5/9.;p=(2.*(I*f*S)+W*w_c+U*Z*2.+(I*2.*Y if e>r else 0.))*e+k*16.*H
				if p<J:J=p
		if H>=64:
			H64=int(H)*64;lgH=math.log2(max(2,H))
			for(G,lg,big,td,p2,p3)in gi:
				for T in((256,)if big else range(max(64,int((lg-lgH)*.5)-18),min(255,int((lg-lgH)*.5)+4))):
					mq,wa4,ka3,uzg=td[T];s=(H64+T-1)//T;P=max(2,(s-1).bit_length())
					if P<=51:
						e2=p2[P]
						if e2 is not None and e2[0]<=mq:
							tv=(e2[2]+wa4+ka3+uzg+e2[3])*e2[1]
							if tv<J:J=tv
					if P>=3 and P-2<=51 and(3<<(P-2))>=s:
						e3=p3[P]
						if e3 is not None and e3[0]<=mq:
							tv=(e3[2]+wa4+ka3+uzg+e3[3]+e3[4])*e3[1]
							if tv<J:J=tv
			if w19:
				s=(H64+383)//384;P=max(2,(s-1).bit_length())
				if P<=50 and g2[P]is not None and g2[P]<J:J=g2[P]
				if P>=3 and P-2<=50 and(3<<(P-2))>=s and g3[P]is not None and g3[P]<J:J=g3[P]
		return J
	return ev
def _env(M):
	k=tuple(bool(getattr(M,n))for n in('W19_COF_G14_ON','W18_COF_G10_ON','W18_COF_NTT_LLL_ON','W17_COF_B15_ON','W16_COF_B15_ON','W15_COF_B15_ON','W14_COF_WRAP_BARRETT_ON','W12_COF_B15_ON','W11_COF_B15_ON','W10_COF_4ARY_ON','W9_CSRT_COF_ON'))
	if k in _ENV_C:return _ENV_C[k]
	pts=_PTS;n=len(pts)
	def bp(f):
		ef=_fast_m1(M,f);v=[None]*n;r=[0.]*n
		def e(i):
			x=v[i]
			if x is None:x=v[i]=ef(pts[i])
			return x
		c=r[0]=e(0)
		def g(l,h):
			nonlocal c;z=e(h);w=z/float(pts[l])
			if w<=c:r[l+1:h+1]=[c]*(h-l);return
			if h-l==1 or e(l)==z:c=w;r[l+1:h+1]=[c]*(h-l);return
			m=(l+h)>>1;g(l,m);g(m,h)
		g(0,n-1);return r,ef
	(jp,efp),(qp,efq)=bp(True),bp(False)
	def mk(pr,ef):
		def fn(x):ix=max(1,int(math.ceil(x)));i=bisect.bisect_right(pts,ix)-1;b=pr[i];return max(b,ef(ix)/float(pts[i]))if ix>pts[i]else b
		return fn
	r=(mk(jp,efp),mk(qp,efq));_ENV_C[k]=r;return r
def _sb(M,R,Pp,lo,hi,J,nq,sj,sq,gr):
	D=math.ceil(math.ceil(M.K4(lo,hi,J)/64.)/float(nq));d=1.25506*2.**(.5*hi)/(.5*hi*L2)+J*1.25506*2.**hi/(hi*L2);S=max(1,math.ceil(math.log2(max(2.,d)))-int(round(math.log2(nq))));mw=hi/64.;tot=0.
	for W in range(S):
		mu=d/(float(nq)*(2**W));sm=min(float(D),max(2.,math.ceil(_cm(mu,102+W)*mu)*mw));X=min(1.,(Pp-1.)/(2**W));Y=X*(Pp/2.)*R
		ml=d/(float(nq)*(2**(W+1)));sl=min(.5*D,max(2.,math.ceil(_cm(ml,103+W)*ml)*mw));cb=4.9 if sl>=(1<<20)else(5.6 if sl>=1024 else 12.)
		tot+=float(nq)*D*(sj(sm)+16.)+float(nq)*min(.5*D,Y*sl)*cb*sj(sl)+X*gr+Y*32680.
	return D,tot
def w19_split_kz(M,R,lf,lg):
	sj,sq=_env(M);O=I=0.;out={}
	for(a,J,E,K,Lw)in(('f',M.Jd,lf,448,7),('g',M.JV,lg,512,8)):
		C=R*Lw;fl=math.ceil(math.log2(max(2.,C)));gr=3.*M._1(C,True)+sum(C*(sj(max(8.,C/(2**k)))+sq(max(8.,C/(2**k)))+16.)for k in range(fl))
		B=math.ceil(M.K4(0.,33.,J)/64.);b=math.ceil(C/B);Q=math.ceil(math.log2(max(2.,B)))
		c=Q*(M._1(B,True)+16.*B)+b*(3.*M._1(B,True)+Q*(M._1(B,True)+M._1(B,False)+16.*B))+R*(2.*(2.*K*(12.*Lw+16.))+4e4)
		Dm,cm=_sb(M,R,K//19,19.,33.,J,1,sj,sq,gr);Dh,ch=_sb(M,R,K//33,33.,E,J,4,sj,sq,gr);Z=c+cm+ch+R*6e5+R*1.05e6;out[a]=Z;O+=Z
		for Ds in(Dh,Dm):G=max(2,math.ceil(math.log2(max(2,Ds))));h=3.*(1<<(G-2))if G>=3 and 3*(1<<(G-2))>=Ds else float(1<<G);I=max(I,28.*h+24.*Ds+32.*C+8.*R)
	out['total_ir']=O;out['ram_log2']=math.log2(I);return out
def w19_gtree_ir(M,lf,lg,gcap=None):
	tot=0.
	for(b,j)in((lf,M.Jd),(lg,M.JV if gcap is None else gcap)):
		W=math.ceil(M.K4(0.,b,j)/64.);lv=math.ceil(math.log2(max(2.,W)))
		tot+=sum(math.ceil(W/float(1<<(k+1)))*(M._1(float(1<<(k+1)),True)+3.*float(1<<(k+1)))for k in range(lv))
	return tot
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
	for k,cnt in zip(f['_k'],f['_n']):Q[k]=[[g[i][j+r]for i in R(15)]for r in R(cnt)];j+=cnt
	D['filtsim_raw']=Q
def Lr(M):
	G=len(M);F=[A[:]for A in M];H=1.
	for D in range(G):
		I=max(range(D,G),key=lambda r:abs(F[r][D]))
		if I!=D:F[D],F[I]=F[I],F[D];H=-H
		J=F[D][D];H*=J
		for K in range(D+1,G):
			N=F[K][D]/J
			for L in range(D,G):F[K][L]-=N*F[D][L]
	return H
def F4_impl(M_mod,lf,lg,exc,nf=403.5,ng=468.2):
	M=M_mod.KG(lf,lg);E=[];exp=math.exp;log=math.log;Kh=M_mod.Kh
	for(O,B)in((nf,lf),(ng,lg)):
		P=O/B;Q=int(round((B-3e1)*10))
		for R in range(Q):I=3e1+R*.1;F=I+.1;J=Kh(P,F/B);E.append((2.**(M-F)*6.*J,J*log(F/I)))
	def S(e_val):
		def G(h):
			B=0.;F=1.-h
			for(G,H)in E:
				C=G*e_val
				if C<1e2:B+=H*exp(-C*F)
			return 1.-exp(-B)
		B=1.
		for H in range(100):
			F=G(B)
			if abs(F-B)<1e-10:return F
			B=F
		return B
	def K(e_val):
		C=e_val;F=S(C);G=C*(1.-F);H=0.
		for(I,J)in E:B=I*G;H+=J/I*(1.-(1.+B)*exp(-B)if B<1e2 else 1.)
		return F,G-H
	T,X=K(exc);L,G=.001,1.;tr=1e1*M_mod.TEXC_REL
	for Y in range(24):
		H=.5*(L+G)
		if K(H)[1]<=tr:L=H
		else:G=H
	return dict(h=T,exc_crit=G,stalls=X<=tr)
def F5(W_k,Rb,g00):
	K=W_k*math.sqrt(g00)/Rb;M=N=0.;L=120;sqrt=math.sqrt
	for R in range(L):
		B=(R+.5)/L;O=5.*B**4/L;G=sqrt(max(0.,1.-B*B));N+=O*(32./35.)*G**7;P=0.
		for S in range(4):
			H=-G-S/4.*K
			while H<G:
				I=max(-G,H);J=min(G,H+K)
				if J>I:Q=0. if I<=0.<=J else min(abs(I),abs(J));P+=(J-I)*max(0.,1.-B*B-Q*Q)**3
				H+=K
		M+=O*(P/4.)
	return M/N
