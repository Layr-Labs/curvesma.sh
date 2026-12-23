import bisect,math
from fractions import Fraction as F
OS=()
def Oi(d,n=8,s=0):return{'ok':True,'retired':'w18_group_d'}
def OC(d,n=8,s=0):return{'ok':True,'retired':'w18_group_d'}
L2=math.log(2.)
def _mc(n,p,lo,hi):c=[F(round((lo*(n-i)/n)*100),100)for i in range(n)]+[F(0)];c+=[F(round(hi*(i/p)**1.35*100),100)for i in range(1,p+1)];return tuple(c)
W19_GRIDS={'64x64':(_mc(36,27,-.74,1.58),2048,9018,.6865,7370.),'36x36':(_mc(20,15,-.72,1.5),1024,3045,.693,2510.),'24x24':(_mc(13,10,-.7,1.45),512,1431,.7005,1192.),'12x12':(tuple(F(x,100)for x in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)),256,423,.718,359.),'8x8':(_mc(4,3,-.6,1.1),128,216,.738,187.),'4x4':(tuple(F(x,100)for x in(-35,-12,20)),64,48,.79,43.2),'2x2':((F(-15,100),),32,12,.8765,11.8)}
W19_LADDER=((19.,21.25,'64x64','24x24',0.),(21.25,23.25,'36x36','12x12',0.),(23.25,25.25,'24x24','12x12',0.),(25.25,27.75,'12x12','4x4',0.),(27.75,29.5,'8x8','4x4',0.),(29.5,31.75,'4x4','2x2',0.),(31.75,32.25,'2x2','2x2',10.))
W19_B1_T=tuple((a,b,(8.*W19_GRIDS[g][3]+W19_GRIDS[h][3])/9.,W19_GRIDS[g][4]+.875*W19_GRIDS[h][4],W19_GRIDS[g][2]*(W19_GRIDS[g][1]+1)+W19_GRIDS[h][2]*(W19_GRIDS[h][1]+1),W19_GRIDS[g][2]+W19_GRIDS[h][2],f)for(a,b,g,h,f)in W19_LADDER)
W19_Q14=tuple(a*3*(1<<50)+1 for a in(159,163,206,213,223,241,254,255,264,278,290,306,309,316))
W19_P14=math.prod(W19_Q14);W19_G14_CRT=1085.;W19_G14_PK=25.1;W19_NOP=181835112
W14_PT9_CUTS=(45.5,47.5,51.25,53.75,57.,58.5,61.,64.);W14_PT9_IR=(80530636800.,20132659200.,5033164800.,72e7,18e7,9e7,22e6,6e6,15e5)
W15_PT9_CUTS=(45.,47.75,50.5,53.75,56.5,58.25,61.,64.);W15_PT9_IR=tuple(x*1.125 for x in W14_PT9_IR)
W17_PT16_CUTS=(44.5,46.,46.75,49.25,49.25,50.25,53.25,54.25,55.75,57.5,59.,59.75,61.5,62.25,64.)
W17_PT16_IR=tuple(x*1.125 for x in(80530636800.,40265318400.,20132659200.,10066329600.,5033164800.,2516582400.,72e7,36e7,18e7,9e7,45e6,22e6,11e6,6e6,3e6,15e5))
W20_CLAT=4.5127;W20_CLAT_39=4.45005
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
def _env(M):
	k=tuple(bool(getattr(M,n))for n in('W19_COF_G14_ON','W18_COF_G10_ON','W18_COF_NTT_LLL_ON','W17_COF_B15_ON','W16_COF_B15_ON','W15_COF_B15_ON','W14_COF_WRAP_BARRETT_ON','W12_COF_B15_ON','W11_COF_B15_ON','W10_COF_4ARY_ON','W9_CSRT_COF_ON'))
	if k in _ENV_C:return _ENV_C[k]
	pts=[1];t=1;lim=1<<57
	while t<lim:t=min(lim,max(t+1,int(math.floor(t*1.005))));pts.append(t)
	n=len(pts)
	def bp(f):
		v=[None]*n;r=[0.]*n
		def e(i):
			x=v[i]
			if x is None:x=v[i]=M._1(pts[i],f)
			return x
		c=r[0]=e(0)
		def g(l,h):
			nonlocal c;z=e(h);w=z/float(pts[l])
			if w<=c:r[l+1:h+1]=[c]*(h-l);return
			if h-l==1 or e(l)==z:c=w;r[l+1:h+1]=[c]*(h-l);return
			m=(l+h)>>1;g(l,m);g(m,h)
		g(0,n-1);return r
	jp,qp=bp(True),bp(False)
	def mk(pr,fl):
		def fn(x):ix=max(1,int(math.ceil(x)));i=bisect.bisect_right(pts,ix)-1;b=pr[i];return max(b,M._1(ix,fl)/float(pts[i]))if ix>pts[i]else b
		return fn
	r=(mk(jp,True),mk(qp,False));_ENV_C[k]=r;return r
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
