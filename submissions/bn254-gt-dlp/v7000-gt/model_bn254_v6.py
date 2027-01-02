gr=30.5;gs=25.76
from math import log2 as gn,ceil as go,sqrt as gp,floor as gq;ch=1e-300;de=1024.;di=1.004;dj=29.85;dZ='w29_slab';fA='w29_ell4d';gm='rb_ub'
_m='w27_slab8d';_n='w23_clat';_d='w27_slab8d_in_wit';_h='c6_witnesses.b85';_k='w23_clat_in_wit';Af='operator';Ae='functools';AQ=round;AF=tuple;o=bool;j=getattr;AA=None;a=False;y=1.;AI=reversed;BE=AF;k=range;AR='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ';CI='mem_1own';CJ='log2_Ns_cap';C5='emitter_log2';C6='score_node_log2';CK='n_total';CL='nonprim_bins';At='bins_b62';CM='pool_quad';CN='descent';A3=AI;BF='n_nonprim_in';n='large';m='sieve';AK='large_sf';t='sieve_sf';BG='bins';BH=complex;Aj='t4_geom';AO=sorted;A8='n_prim_in';A9='GA';Y='large_geo';X='sieve_geo';z='EMB_ZK';A2=enumerate;S='small';p=BE;d='x4';q=all;V=int;W=dict;U=abs;J=True;N=AQ;M=float;K=a;I=pow;H=sum;F=min;G=AA;E=max;D=.0;B=len;A=y;C=k;import base64 as Au,json,lzma as AT,math as T,random,sys;from math import log,log2,exp,sqrt,ceil,floor,pi,log1p,gamma;from fractions import Fraction as O;from decimal import Decimal as e,localcontext as Ag;from collections import Counter;from array import array;from pathlib import Path;import descent_bn254_v6 as DESC;L=T.log(2.);EE=.5772156649015329;h=2e4;_g=0x44e992b44a6909f1;_q=36*_g**4+36*_g**3+24*_g**2+6*_g+1;_U=36*_g**4+36*_g**3+18*_g**2+6*_g+1;_f=[3,-4,0,2,1,-2,1];_l=[0,-2,-1,0,1,-1]
gu=T.sumprod
def AL(u=_g):return[(u+1)*B+(2 if A==0 else 0)for(A,B)in A2(_l)]
Jg=AL(_g);Ij=[9,-4,-5,1,3,-2];_w=[[3,0,0,0,0,0],[0,3,0,0,0,0],[9,-4,-5,1,3,-2],[0,2,1,-2,0,1],[6,1,-1,-1,3,-1],[-6,6,6,0,-3,3]];_y={8:[1,0,0,0,0,0],6:[8,-10,-5,0,5,-5],4:[30,-12,-6,0,6,-6],2:[-4,14,7,0,-7,7],0:[-5,4,2,0,-2,2]};LT=D;EF=.683542;Mi=-.995;Mg=-1.026+.08;A4=G;Z=G;Ix=G;Ia=DESC.Ia;Ah={B:A for(A,B)in A2(AR)}
def MO(s):
	B=s.startswith('-');A=0
	for C in s[1:]if B else s:A=A*62+Ah[C]
	return-A if B else A
Ai=bytes((A-33)%256 for A in C(256))
def He(s):D=s[0]-33;A=s.translate(Ai);F=V.to_bytes;E=b''.join(F((((((((((A[B]*94+A[B+1])*94+A[B+2])*94+A[B+3])*94+A[B+4])*94+A[B+5])*94+A[B+6])*94+A[B+7])*94+A[B+8])*94+A[B+9])*94+A[B+10],9,'big')for B in C(1,B(A),11));return E[:-D]if D else E
from pt_pop import KY
W51_WIT_SHA256='8d7548e7f3b3b32fc5c45c40c82652f6108f6acae9f76e1298f28d0eb0480033';W49_WIT_SHA256=W51_WIT_SHA256;W46C_WIT_SHA256=W51_WIT_SHA256;W44_WIT_SHA256=W51_WIT_SHA256;W41_WIT_SHA256=W51_WIT_SHA256
def load_data():
	C='after_by_set';H='abs_lens';i='bins_hdr';global A4
	if A4 is G:
		_b=Path(__file__).resolve().parent/'c6_data.b85';s=He(_b.read_bytes());M=V.from_bytes(s[:2],'little');_c,I,a=AT.decompress(s[2:2+M],format=AT.FORMAT_RAW,filters=[{'id':AT.FILTER_LZMA2}]).partition(b'\n');A4=json.loads(_c.decode());A4['w23_pool']['_rb']=s[2+M:];import boot_dp as N;D=N.Hz();D['off_hi']=E(B for A in D['rec']for B in A[3])/1e2+A;D['primes16']=list(_j(1<<16));D['ng_hi']=N.MA();A4[CN]['boot_dp']=D;o=A4[CM]
		if i in o and BG not in o:
			B,_e=o[i];_f=a[:B-1];_g=a[B-1:2*B-1];_i=a[2*B-1:3*B-1];x=a[3*B-1:4*B-1];J=_e;K=[]
			for b in k(B):
				if b:J+=_f[b-1]*50
				L=_i[b]|x[b]<<5;K.append([J/1e2,(_g[b]*50+42325)/1e2,L,L])
			o[BG]=K;p=A4['adaptive_h5']
			if H in p and C not in p:
				n=p[H];S=sum(n);c=a[4*B-1:];_l=[[c[B*S+A]for B in k(7)]for A in k(S)];f=0;O=[]
				for Q in n:O.append(_l[f:f+Q]);f+=Q
				p[C]=O
		if A4.get(_k)or A4.get(_d):
			import hashlib as _hw;z=(Path(__file__).resolve().parent/_h).read_bytes()
			if _hw.sha256(z).hexdigest()!=W41_WIT_SHA256:raise ValueError('wit_sha')
			_o=He(z);R,_p,F=AT.decompress(_o[4572:],format=AT.FORMAT_RAW,filters=[{'id':AT.FILTER_LZMA2}]).partition(b'\n');e=json.loads(R)
			if 'v7000_9d' in e:A4['v7000_9d']=e['v7000_9d']
			if A4.get(_k):A4[_n]=e[_n]
			if A4.get(_d):A4[_m]=e[_m]
			if'w20_len'in e:t=e['w20_len'];A4['_w20d']=F[-t:];F=F[:-t]
			if dZ in e:
				d=e[dZ];v=d['len'];j=F[-v:];F=F[:-v];import hashlib as _hl;d['sha_ok']=(_hl.sha256(j).hexdigest()[:16]==d['sha16']);g=sum(d['dss'])if'dss'in d else d['ns']*d['ds'];m=g>>1;T,U,W,X,Y,Z,a1,_a=d['step'],d['xl0'],d['k1'],d['b1'],d['s1'],d['k2'],d['b2'],d['s2'];u=[]
				for l in k(g):r=U+(j[l]|(((j[g+(l>>1)]>>(4*(l&1)))&15)<<8))*T;y=j[g+m+l];u.append((r,W*r+X+(y>>4)*Y,Z*r+a1+(y&15)*_a))
				d['rows']=u
				if len(j)>=3*g+m:d['mids']=j[2*g+m:3*g+m]
				A4[dZ]=d
			if gm in e:
				h=e[gm];w=h['len'];q=F[-w:];F=F[:-w];import hashlib as _h2,struct as _s2;h['sha_ok']=(_h2.sha256(q).hexdigest()[:16]==h['sha16']);a6=_s2.unpack_from('<35I',q,0);a4=[[x/1e4 for x in a6]];P=140
				for _q in k(h['nr']-1):d_=_s2.unpack_from('<35h',q,P);P+=70;a4.append([round(a4[-1][a]+d_[a]/1e4,4)for a in k(35)])
				h['rows']=a4;A4[gm]=h
			a=a+F
		KY(A4,a)
		A4['filtsim_raw'].update(A4.pop('opt2_strict_live_ladder'))
	return A4
def AV(n):
	if not n:return'0'
	A=n<0;n=-n if A else n;B=[]
	while n:n,C=divmod(n,62);B.append(AR[C])
	return('-'if A else'')+''.join(AI(B))
def It():
	global Z
	if Z is G:
		B=He((Path(__file__).resolve().parent/_h).read_bytes());Z=json.loads(AT.decompress(B[4572:],format=AT.FORMAT_RAW,filters=[{'id':AT.FILTER_LZMA2}]).partition(b'\n')[0].decode());A=V.from_bytes(B[:4572],'little');D=[];E=(1<<254)-1
		for K in C(24):D.append([' '.join(AV(A>>254*B&E)for B in C(6)),'']);A>>=1524
		Z['boot']=D
	return Z
import pt_pop as _PP;from pt_pop import NM,NW,Ie,KQ,K9,In,Hu,Iw,IW,IT,IK,IZ,Iq,Ms,_ae,_a6;Il=1.2503;CO=32.7;Jf=21.15;fV=64.;EG=3.5;EH=7.05;EI=2.84;DA=6.55;EJ=7.25;EL=5.25;EN=5.25;EO=3.25;EP=167.;DB=8;Gr=5.78;Ma=14.76;J1=4.13;Km=423;Jx=256;KH=.738;JY=359.;Kl=12;Jw=32;Ls=.89;JX=12.;L1=.718;EQ=y;ER=y;BM=1;ES=21.9;ET=4.75;EU=2.75;EV=.6;w=();J6=y;BN=D;HW=1.26;Av=9.3;gd=J;EW=2.**40;DF=D;AS=46;BO=3e1*M(1<<59);EX=47;l=M(0xa291ebe1c66e);Ak=38;EY=M(1<<Ak);Aw=64;c_=.025;Ax=8;EZ=D;KI=2.**26.75;Ku=174e4;KC=6e3;fK=J;_bb=J;I2=J;ND=J;M9=J;MX=J;_aX=J;_aK=J;IY=J;_av=J;W9_CSRT_COF_ON=J;W10_EMIT8_CHERNOFF_ON=J;W10_COF_4ARY_ON=J;_aS=J;W11_DMR_B9FUSE_ON=J;W11_COF_B15_ON=J;W12_COF_B15_ON=J;_cy=J;fJ=J;fY=J;fX=605e3;W14_COF_WRAP_BARRETT_ON=J;W15_COF_B15_ON=J;W15_B15_APP_C3=1.8477;gb=5.;gc=20.;W16_COF_B15_ON=J;g8=2.695;g5=3.95;MN=J;W17_COF_B15_ON=J;g2=.202;MZ=J;W18_COF_G10_ON=J;_al=J;_aR=J;g0=4.6;g6=4.5;g1=2.58;g7=2.74;fZ=28.5;gf=471;g4=235;gg=60;gk=59;gh=(8.*.718+.8065)/9.;ge=(8.*.79+.8765)/9.;gi=396.8;gj=53.525;IN=AF(A*3*(1<<51)+1 for A in(158,153,145,139,132,127,103,73,68,62));f_={A:T.prod(IN[:A])for A in(9,10)};gl={9:455.,10:548.};g3=1.725;g9=3.09;ga=3.15;KZ=115000.;N5=J;W19_COF_G14_ON=J;MI=J;Mx=J;IJ=J;NN=J;NG=J;_as=J;_a2=J;_a8=J;_ah=J;W22_DEAD_A_JV_ON=J;_ao=J;_an=J;W22_CRT14_PRIV_ON=J;W27_SLAB8D_ON=J;W29_ELL4D_ON=J;W27_S4_CY_GBATCH_ON=J;_a5=J;_a7=J;_ab=J;_ad=J;_ap=J;W5170_LA_LS64_ON=J;W5170_FB_FAST_ON=J;W5170_SM_FAST_ON=J;IH=143.1;Kc=1.8e6;MB=12.40;Ip=27.75;Kg=lambda:(IH if W5170_LA_LS64_ON else 292.)if IJ else 364.;Ea=4.83371;_7=.250946;Ec=.2395;Ed=2e1/3.;Ee=19./3.;Eg=4.89432;Eh=4.8153;_8=.293283;Al={4:96.,5:146.,6:205.,7:28e1,8:362.};An={4:146.,5:203.,6:27e1,7:352.,8:442.};El=13.;_6=5.39233;_2=5.28538;Ep=.0023;IV=AF(A*3*(1<<51)+1 for A in(158,153,145,139,132,127,103,73));K5={A:T.prod(IV[:A])for A in(3,4,5,6,7,8)};Ao={3:69.,4:168.,5:227.,6:3e2,7:379.,8:475.};Ap={4:156.,5:212.,6:278.,7:309.,8:44e1};fF={};Hw={};IB=37.;KX=39.;K0=41.;M_=2.7172;My=2.;CP=55.;CQ=58.;CR=61.5;CS=63.5;IG=AF(A*3*(1<<51)+1 for A in(337,304,298,288,287,283,269,259));MT={A:T.prod(IG[:A])for A in(4,5,6,7,8)};Ar={4:2e2,5:282.,6:366.,7:462.,8:576.};As={4:185.,5:26e1,6:34e1,7:424.,8:535.};MG=2.**25.79;IC=36864.;Hf=58.;fI=2e8;_z=8e6;fW=J;IF=62.;BP=202;I_=2;BQ=50;CT=52;Jc=.85;KD=.85;fU=2;Jr=y;Hh=512./729.;x=125./27.;CU=8.;HZ=5.36;LI=42.;NS=J;Hy=13.30;Hp=22.45;L3=813e1;MM=1666e1;Kt=68e3;fN=2.**23.45;fO=2.**22.12;A0=1.001;fP=2.;AU,Ay,Az,r,s,AM,AE=8.5,12e2,504.,67108864,2.,3.,32768.;AY=69.75,119.,9e1,151.5,371.,139.25,271.5;u=512.;AZ,A_,B1,B3,B4=70368744177664.,56,33024.,67108864.,576;B5,B6=112.,84.;Oe=19.5;Kn=3.3e-07;MK=3.3e-07;Hk=_PP.W21_NC27;fQ=.999998;NP=A;HN=2.**-22;B7=6.;A6=J;MC=10.4;Kk=y;B8=D;DS=28.;E_=97.;fR=4e1;CV=27e1;CX=.0078125;B9=2.**80;BB=2.**80;BC=2.**80;BT=2.**78;KP=69456896.;OP=W(_PP.Hn);R=G
def AW(a=42,d=280):
	with Ag()as N:
		N.prec=220;I,O=e(0),e(1);F=[G,[O]+[I]*(d-1)]
		for J in C(2,a+1):
			K,A=F[J-1],[I]*d
			for D in C(d-1):A[D+1]=(K[D]+D*A[D])/(J*(D+1))
			A[0]=K[0]-H(A[1:]);F.append(A)
		L=[G]
		for A in F[1:]:
			P=E(U(A)for A in A)
			while B(A)>1 and U(A[-1])<P*e('1e-18'):A=A[:-1]
			L.append(p(M(A)for A in A3(A)))
		return p(L)
A1={}
def rho(u):
	global R
	if u<=A:return A
	C=A1.get(u)
	if C is not G:return C
	if R is G:R=AW()
	E=V(u)
	if u>E:E+=1
	if E>=B(R):return D
	H=E-u;F=D
	for I in R[E]:F=F*H+I
	C=F if F>D else D
	if B(A1)<4096:A1[u]=C
	return C
b=G
def _ax():
	global R,b
	if b is not G:return b
	if R is G:R=AW()
	F=R;B=[A]*1025
	for H in C(2,42):
		I=F[H]
		for J in C(1,1025):
			K=(1024-J)/de;E=D
			for L in I:E=E*K+L
			B.append(E if E>D else D)
	B.append(rho(41.+A/de));b=B;return B
def Ki(u):
	if u<=A:return A
	D=_ax();E=u*de;C=V(E)
	if C+1>=B(D):return rho(u)
	return D[C]+(E-C)*(D[C+1]-D[C])
def Kh(u,t):A=rho(u);return rho(u-t)/A if A>D else D
def _j(n):
	B=bytearray(b'\x01')*(n+1);B[:2]=b'\x00\x00'
	for A in C(2,V(gp(n))+1):
		if B[A]:B[A*A::A]=b'\x00'*((n-A*A)//A+1)
	return[A for A in C(2,n+1)if B[A]]
def v(d,a,e):
	H=d;J=gu;A=e;K=[A*H[A]for A in C(A,-1,-1)];G=[exp(-a)]+[D]*A;B=1
	while B<=A and H[B]==D:B+=1
	F=A
	while F>=B and H[F]==D:F-=1
	if B>A:return G
	for E in C(B,A+1):I=0 if E<=F else E-F;G[E]=J(K[A-(E-I):A-B+1],G[I:E-B+1])/E
	return G
class Retention:
	def __init__(A,p,q,prime_min=2**14,step=.25,max_bits=600,tilt=.05,explicit_bits=14,power_terms=8,odd=1):
		c='_sf';d='_geo';U=tilt;W=prime_min;I=q;O=p;G=step;A.B,A.X,A.minimum,A.step=O,I,W,G;A.tilt,A.length=U,go(max_bits/G);A.names=S,X,Y,t,AK;P={B:[D]*(A.length+1)for B in A.names};B=Counter();Q=F(M(explicit_bits),O)
		for f in _j(V(2**Q)-1)[odd:]:
			R=gn(f);g=N(R/G);T=exp(U*g*G-L*R);l=[(S,K)]if f<W else[((m if R<I else n)+d,K),((m if R<I else n)+c,J)]
			for(h,i)in l:
				B[h]+=log1p(T)if i else-log1p(-T);a=T
				for e in C(1,A.length+1):
					j=e*g
					if j>A.length:break
					P[h][j]+=(-1 if i and e%2==0 else 1)*a/e;a*=T
					if a<1e-25:break
		def b(r,t,s):
			h=t;b=s;e=r
			if e>=h:return
			f=G/4.;j=go((h-e)/f);f=(h-e)/j
			for o in C(j):
				i=e+(o+.5)*f;k=N(i/G)
				for a in C(1,power_terms+1):
					l=a*k
					if l>A.length:break
					g=exp(a*U*k*G-(a-1)*L*i)*f/(a*i)
					if g<1e-25:break
					p=-1 if a%2==0 else 1;q=((b,g),)if b==S else((b+d,g),(b+c,p*g))
					for(m,n)in q:B[m]+=n;P[m][l]+=n
		k=gn(W);b(Q,F(k,O),S);b(E(Q,k),F(I,O),m);b(E(Q,I),O,n);A.weights,A.normalizers=P,{A:B[A]for A in A.names};o=[H(P[B][A]for B in(S,X,Y))for A in C(A.length+1)];A.denominator=v(o,H(B[A]for A in(S,X,Y)),A.length);A.selection_normalizer=exp(B[t]+B[AK]-B[X]-B[Y]);A._c={};A._ac={}
	def co(A,k):
		if k not in A._c:A._c[k]=v(A.weights[k],A.normalizers[k],A.length)
		return A._c[k]
	def two(A,n,d,b=9**9,k=G,sf=K):
		E=k;d=F(d,n)
		if d<0 or b<0:return D
		f=b,E,sf;I=A._c.get(f)
		if I is G:
			O=A.step;h=A.co(S);a=F(A.length,2048);I=[D]*(a+1);c=a
			while c>0 and h[c]<1e-22:c-=1
			for(N,i)in A2(A.co(AK if sf else Y)[:F(b,a)+1]):
				if i>1e-22 and(E is G or N*O<=E[2]or any(A.X*B-E[2]<=N*O<=E[1]*B+E[2]for B in C(1,E[0]+1))):
					for g in C(F(a-N,c)+1):I[N+g]+=i*h[g]
			A._c[f]=I
		j=A.co(t if sf else X);e=F(d,B(I)-1)+1;return gu(I[:e],j[n:n-e:-1]if n>=e else j[n::-1])
	def cap(A,nb):return gq(go(nb)/gn(A.minimum))
	def at(B,nb,e,c=G):
		b=nb,e,c;a=B._ac.get(b)
		if a is not G:return a
		d=N(nb/B.step);g=(B.cap(nb)+1)/16.;f=B.selection_normalizer*B.two(d,gq((e-g)/B.step),9**9 if c is G else gq((c-g-.125)/B.step),G,J)/B.denominator[d];a=E(D,F(A,f));B._ac[b]=a;return a
	def survivor_upper(A,nb,d,e=D,c=G,lb=G,f=4):a=N(nb/A.step);b=gq((d+e)/A.step);return(A.two(a,b)if c is G else A.two(a,b,gq((c+.25)/A.step),(f,lb,(A.cap(nb)+2)/16.+.25)))/A.denominator[a]
def P(a):
	while B(a)>1 and a[-1]==0:a.pop()
	return a
def f(a,b,d):
	D=B(a);E=B(b);A=[0]*(D+E-1)
	for F in C(D):
		G=a[F]
		if G:
			for H in C(E):
				I=b[H]
				if I:A[F+H]+=G*I
	A=[A%d for A in A]
	while B(A)>1 and A[-1]==0:A.pop()
	return A
def Mp(a,b,d):
	A=d;a=[B%A for B in a];D=B(a)
	while D>1 and a[-1]==0:a.pop();D-=1
	E=B(b)
	while E>1 and b[E-1]%A==0:E-=1
	if D<E:return a
	G=b[E-1]%A;H=1 if G==1 else I(G,-1,A);J=E-1;L=[b[B]%A for B in C(J)]
	while D>=E and not(D==1 and a[0]==0):
		M=D-E;F=a.pop()%A;D-=1
		if H!=1:F=F*H%A
		if F:
			for K in C(J):a[M+K]-=F*L[K]
		while D>1 and a[-1]%A==0:a.pop();D-=1
	if not a:return[0]
	a=[B%A for B in a]
	while B(a)>1 and a[-1]==0:a.pop()
	return a
def g(a,b,d):
	A=d;a=P([B%A for B in a]);b=P([B%A for B in b]);G=[0]*E(1,B(a)-B(b)+1);J=I(b[-1],-1,A)
	while B(a)>=B(b)and not(B(a)==1 and a[0]==0):
		D=B(a)-B(b);H=a[-1]*J%A;G[D]=H
		for F in C(B(b)):a[D+F]=(a[D+F]-H*b[F])%A
		P(a)
	return P(G),a
def K6(a,b,d):
	A=d;a=P([B%A for B in a]);b=P([B%A for B in b])
	while not(B(b)==1 and b[0]==0):a,b=b,Mp(a,b,A)
	C=I(a[-1],-1,A);return[B*C%A for B in a]
def JU(a,e,m,d):
	E=a;A=d
	if B(m)==7 and B(E)<=6 and m[6]%A==1 and m[5]%A==A-2 and m[4]%A==1 and m[3]%A==2 and m[2]%A==0 and m[1]%A==A-4 and m[0]%A==3:return P(_Q(E,e,A))
	if B(m)==3 and m[2]%A==1:
		K,L=-m[0]%A,-m[1]%A;F,G=1,0;C,D=E[0]%A if E else 0,E[1]%A if B(E)>1 else 0
		while e>0:
			if e&1:Q=G*D;F,G=(F*C+Q*K)%A,(F*D+G*C+Q*L)%A
			Q=D*D;C,D=(C*C+Q*K)%A,(2*C*D+Q*L)%A;e>>=1
		return[F,G]if G else[F]
	if B(m)==4 and m[3]%A==1:
		K,L,S=-m[0]%A,-m[1]%A,-m[2]%A;F,G,R=1,0,0;C,D,I=E[0]%A if E else 0,E[1]%A if B(E)>1 else 0,E[2]%A if B(E)>2 else 0
		while e>0:
			if e&1:M=R*I;N=G*I+R*D+M*S;F,G,R=(F*C+N*K)%A,(F*D+G*C+M*K+N*L)%A,(F*I+G*D+R*C+M*L+N*S)%A
			M=I*I;N=2*D*I+M*S;C,D,I=(C*C+N*K)%A,(2*C*D+M*K+N*L)%A,(2*C*I+D*D+M*L+N*S)%A;e>>=1
		return P([F,G,R])
	if B(m)>=5 and m[-1]%A==1:
		J=B(m)-1;V=[-m[B]%A for B in k(J)];H=Mp(E,m,A);H+=[0]*(J-B(H));O=[1]+[0]*(J-1);T=k(J);W=k(2*J-2,J-1,-1)
		def U(u,v):
			C=[0]*(2*J-1)
			for D in T:
				if u[D]:
					for B in T:C[D+B]+=u[D]*v[B]
			for E in W:
				F=C[E]%A
				if F:
					for B in T:C[E-J+B]+=F*V[B]
			return[C[B]%A for B in T]
		while e:
			if e&1:O=U(O,H)
			e>>=1
			if e:H=U(H,H)
		return P(O)
	O=[1];H=Mp(E,m,A)
	while e>0:
		if e&1:O=Mp(f(O,H,A),m,A)
		e>>=1
		if e:H=Mp(f(H,H,A),m,A)
	return O
def i(f,a):
	A=a;f=P([B%A for B in f]);M=I(f[-1],-1,A);f=[B*M%A for B in f];N=[B*f[B]%A for B in C(1,B(f))]
	if B(K6(f,N,A))!=1:return
	H=[];F=[0,1];D=f[:];G=1
	while B(D)-1>=2*G:
		F=JU(F,A,D,A);J=F[:]+[0]*E(0,2-B(F));J[1]=(J[1]-1)%A;K=K6(J,D,A);L=B(K)-1
		if L>0:H.extend([G]*(L//G));D,O=g(D,K,A);F=Mp(F,D,A)
		G+=1
	if B(D)-1>0:H.append(B(D)-1)
	return AO(H)
def _0(f,a):
	A=a;L=random.Random(12345);f=P([B%A for B in f]);M=I(f[-1],-1,A);f=[B*M%A for B in f];N=B(f)<=7 and Mp(_f,f,A)==[0];H,D=[],[f]
	while D:
		C=D.pop();E=B(C)-1
		if E==0:continue
		if E==1:H.append(-C[0]%A);continue
		while J:
			K=Ia(L.getrandbits,A)
			if N and 4<=E<=5:F=Mp(_Q([K,1],(A-1)//2,A),C,A)
			else:F=JU([K,1],(A-1)//2,C,A)
			F[0]=(F[0]-1)%A;G=K6(F,C,A)
			if 0<B(G)-1<E:O,Q=g(C,G,A);D.append(G);D.append(O);break
	return AO(H)
def MR(n):
	if n&1==0:return 2
	L=T.gcd
	for H in(1,2,3,5,7,11,13):
		A,I,B,F,K=2,32,1,1,1
		while B==1:
			D=A
			for M in C(F):A=(A*A+H)%n
			G=0
			while G<F and B==1:
				E=A;N=I if I<F-G else F-G
				for M in C(N):A=(A*A+H)%n;K=K*(D-A if D>A else A-D)%n
				B=L(K,n);G+=I
			F<<=1
		if B==n:
			while J:
				E=(E*E+H)%n;B=L(D-E if D>E else E-D,n)
				if B>1:break
		if 1<B<n:return B
	return n
def LE(n):
	if n<2:return K
	if n<=53:return n in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)
	if T.gcd(n,0x1c443f2f861d29c3a)!=1:return K
	B,D=n-1,0
	while B%2==0:B>>=1;D+=1
	for E in(2,7,61)if n<4759123141 else(2,325,9375,28178,450775,9780504,1795265022):
		if E%n==0:continue
		A=I(E,B,n)
		if A in(1,n-1):continue
		for F in C(D-1):
			A=A*A%n
			if A==n-1:break
		else:return K
	return J
def LH(a,b):
	E,F,G,H,I,J=a;K,L,M,N,O,P=b;W=E*K;U=E*L+F*K;V=E*M+F*L+G*K;T=E*N+F*M+G*L+H*K;R=E*O+F*N+G*M+H*L+I*K;S=E*P+F*O+G*N+H*M+I*L+J*K;A=F*P+G*O+H*N+I*M+J*L;B=G*P+H*O+I*N+J*M;C=H*P+I*O+J*N;D=I*P+J*O;Q=J*P
	if Q:D+=2*Q;C-=Q;B-=2*Q;S+=4*Q;R-=3*Q
	if D:C+=2*D;B-=D;A-=2*D;R+=4*D;T-=3*D
	if C:B+=2*C;A-=C;S-=2*C;T+=4*C;V-=3*C
	if B:A+=2*B;S-=B;R-=2*B;V+=4*B;U-=3*B
	if A:S+=2*A;R-=A;T-=2*A;U+=4*A;W-=3*A
	return W,U,V,T,R,S
def _R(a,b,d):return[A%d for A in LH(a,b)]
def _Q(a,e,d):
	A=d
	if e>0 and B(a)>=2 and a[0]==0 and a[1]==1 and not any(a[2:]):
		D,E,F,G,H,I=0,1,0,0,0,0
		for X in bin(e)[3:]:
			W=D*D;T=2*D*E;U=2*D*F+E*E;R=2*(D*G+E*F);O=2*(D*H+E*G)+F*F;P=2*(D*I+E*H+F*G);J=2*(E*I+F*H)+G*G;K=2*(F*I+G*H);L=2*G*I+H*H;M=2*H*I;N=I*I
			if N:M+=2*N;L-=N;K-=2*N;P+=4*N;O-=3*N
			if M:L+=2*M;K-=M;J-=2*M;O+=4*M;R-=3*M
			if L:K+=2*L;J-=L;P-=2*L;R+=4*L;U-=3*L
			if K:J+=2*K;P-=K;O-=2*K;U+=4*K;T-=3*K
			if J:P+=2*J;O-=J;R-=2*J;T+=4*J;W-=3*J
			D,E,F,G,H,I=W%A,T%A,U%A,R%A,O%A,P%A
			if X=='1':Q=I;D,E,F,G,H,I=-3*Q%A,(D+4*Q)%A,E,(F-2*Q)%A,(G-Q)%A,(H+2*Q)%A
		return[D,E,F,G,H,I]
	V=[1,0,0,0,0,0];S=[a[C]%A if C<B(a)else 0 for C in C(6)]
	while e>0:
		if e&1:V=_R(V,S,A)
		S=_R(S,S,A);e>>=1
	return V
def LG(a,d):
	A=d;G,D=[B%A for B in _f],P([B%A for B in a]);F,H=[0],[1]
	while not(B(D)==1 and D[0]==0):K,L=g(G,D,A);J=f(K,H,A);M=E(B(F),B(J));N=P([((F[C]if C<B(F)else 0)-(J[C]if C<B(J)else 0))%A for C in C(M)]);G,D,F,H=D,L,H,N
	O=I(G[0],-1,A);return([B*O%A for B in F]+[0]*6)[:6]
def Iu(a):
	B=[[O(0)]*6 for A in C(6)];F=[O(A)for A in a]
	for A in C(6):
		for D in C(6):B[D][A]=F[D]
		K=F[5];I=[O(0)]+F[:5]
		for E in C(6):I[E]-=K*_f[E]
		F=I
	G=O(1)
	for A in C(6):
		H=next(C for C in C(A,6)if B[C][A]!=0)
		if H!=A:B[A],B[H]=B[H],B[A];G=-G
		J=B[A][A];G*=J
		for D in C(A+1,6):
			if B[D][A]!=0:
				L=B[D][A]/J
				for E in C(A,6):B[D][E]-=L*B[A][E]
	return V(G)
def Kj(a,b):
	A=[O(0)]*11
	for E in C(6):
		for B in C(6):A[E+B]+=a[E]*b[B]
	for D in C(10,5,-1):
		F=A[D]
		if F:
			A[D]=O(0)
			for B in C(6):A[D-6+B]-=F*_f[B]
	return A[:6]
def Ex():return __import__('verify_bn254_v6').Ex()
def _a(a=G):
	D=a
	if D is G:D=load_data()[Aj]
	P,L,B=D[A9],D['UMATS'],D['SMAT']
	def A(A,B):return[[H(A[D][C]*B[C][E]for C in C(6))for E in C(6)]for D in C(6)]
	def I(A):return[[A[C][B]for C in C(6)]for B in C(6)]
	M=1<<16;E=[[N(P[A][B]*M)for B in C(6)]for A in C(6)]
	for J in C(6):
		for O in C(J+1,6):E[O][J]=E[J][O]
	K=A(B,B);Q=A(I(B),A(E,B));R=A(I(K),A(E,K));F=[[E[A][B]+Q[A][B]+R[A][B]for B in C(6)]for A in C(6)];assert A(I(B),A(F,B))==F;S=[[[A(I(B),A(F,B))[D][C]-F[D][C]for C in C(6)]for D in C(6)]for B in L];return F,S,L,B,K,3*M
def JA(R2=5e1):
	A5=load_data()[Aj];A6,Be,Ad,Bf,Bg,AF=_a(A5)
	def Ae(M):return p(p(M[A])for A in C(6))
	from math import sumprod as A0;Af,A_=Ae(Bf),Ae(Bg);B0=p(Ae(A)for A in Ad)
	def A7(m,v):return A0(m[0],v),A0(m[1],v),A0(m[2],v),A0(m[3],v),A0(m[4],v),A0(m[5],v)
	def B1(f,e):
		c=0
		for a in C(6):
			b=e[a]
			if b:
				c+=f[a][a]*b*b
				for d in C(a+1,6):
					if e[d]:c+=2*f[a][d]*b*e[d]
		return c
	B2=V(N(R2*AF));from fractions import Fraction as AG;from math import isqrt,lcm as B3;A8=[AG(0)]*6;o=[[AG(1 if A==B else 0)for B in C(6)]for A in C(6)]
	for P in C(6):
		f=AG(A6[P][P])-H(o[P][A]*o[P][A]*A8[A]for A in C(P));assert f>0;A8[P]=f
		for r in C(P+1,6):o[r][P]=(AG(A6[r][P])-H(o[r][A]*o[P][A]*A8[A]for A in C(P)))/f
	AH=[B3(*(o[B][A].denominator for B in C(A+1,6)))if A<5 else 1 for A in C(6)];Bh=[[V(o[B][A]*AH[A])for B in C(6)]for A in C(6)];B4=B3(*(A8[A].denominator*AH[A]**2 for A in C(6)));Bi=[V(A8[A]*(B4//AH[A]**2))for A in C(6)];AI,AK=[],[0]*6
	def B5(i,r):
		A=AH[i];D=Bi[i];B=H(Bh[i][A]*AK[A]for A in C(i+1,6));E=isqrt(r//D)
		for F in C((-B-E+A-1)//A,(-B+E)//A+1):
			AK[i]=F
			if i:B5(i-1,r-D*(F*A+B)**2)
			elif any(AK):AI.append(p(AK))
	B5(5,B2*B4)
	def Bj(p):
		if(-p[0],-p[1],-p[2],-p[3],-p[4],-p[5])<p:return K
		for E in C(6):
			F=B1(Be[E],p)
			if F<0:return K
			if F==0:
				D=A7(B0[E],p)
				for A in(D,A7(Af,D),A7(A_,D)):
					G=-A[0],-A[1],-A[2],-A[3],-A[4],-A[5]
					if(G if G<A else A)<p:return K
		for I in(Af,A_):
			B=A7(I,p);H=-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]
			if(H if H<B else B)<p:return K
		return J
	Bk=set(AI);Ag=set();AL=[]
	for AM in AI:
		if AM in Ag:continue
		Ah=[AM];Ai={AM};Ag.add(AM)
		while Ah:
			Bl=Ah.pop()
			for Bm in B0+(Af,):
				X=A7(Bm,Bl)
				for AA in(X,(-X[0],-X[1],-X[2],-X[3],-X[4],-X[5])):
					if AA in Bk and AA not in Ai:Ai.add(AA);Ag.add(AA);Ah.append(AA)
		AL.append(Ai)
	B6=B7=B8=0
	for Bn in AL:
		P=H(1 for A in Bn if Bj(A))
		if P==1:B6+=1
		elif P==0:B7+=1
		else:B8+=P-1
	B9=E(U(A6[A][B]/M(AF)-A5[A9][A][B])for A in C(6)for B in C(6))
	def BA(a,b):
		B=[0]*11
		for D in C(6):
			for A in C(6):B[D+A]+=a[D]*b[A]
		for E in C(10,5,-1):
			F=B[E]
			for A in C(6):B[E-6+A]-=F*_f[A]
		return B[:6]
	def Bo(p):
		B,A=[],list(p)
		for G in C(6):
			B.append(A)
			if G<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*_f[F]
				A=D
		return H(B[A][A]for A in C(6))
	if Ik is G:_b([1,0,0,0,0,0],[0,1,0,0,0,0])
	Bp=Ik;Bq=q(BA(_w[A],_w[B])==[3*H(Bp[A][B][C]*_w[C][D]for C in C(6))for D in C(6)]for A in C(6)for B in C(6));Br=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];Bs=[[H(Br[A][B]*_w[A][D]for A in C(6))for D in C(6)]for B in C(6)]==[[3 if A==B else 0 for B in C(6)]for A in C(6)];Bt=AJ([[Bo(BA(_w[A],_w[B]))//9 for B in C(6)]for A in C(6)])
	def s(a,p):
		A=[A%p for A in a]
		while B(A)>1 and A[-1]==0:A.pop()
		return A
	def AN(a,b):
		A=[0]*(B(a)+B(b)-1)
		for(C,D)in A2(a):
			for(E,F)in A2(b):A[C+E]+=D*F
		return A
	def Ak(a,b,p):
		a,b=s(a,p),s(b,p)
		while b!=[0]:
			A=a[:];D=I(b[-1],-1,p)
			while B(A)>=B(b)and A!=[0]:
				G=A[-1]*D%p;F=B(A)-B(b)
				for E in C(B(b)):A[F+E]=(A[F+E]-G*b[E])%p
				A=s(A,p)
			a,b=b,A
		D=I(a[-1],-1,p);return[A*D%p for A in a]
	Al=[1,0,1,1];BB=AN(Al,Al);Bu=s(BB,2)==s(_f,2)and Ak(Al,[(_f[A]-BB[A])//2 for A in C(7)],2)==[1];AO=[14,6,18,1];AP=[6,1];BC=AN(AN(AP,AP),AN(AP,AO));Bv=s(BC,19)==s(_f,19)and Ak(AO,[A*AO[A]for A in C(1,4)],19)==[1]and H(AO[A]*I(13,A,19)for A in C(4))%19!=0 and Ak(AP,[(_f[A]-BC[A])//19 for A in C(7)],19)==[1];Am=Bq and Bs and Bt==-2**9*19**2 and Bu and Bv;from decimal import Decimal as D,Context as BD,ROUND_FLOOR as Bw,ROUND_CEILING as BE;i,g=BD(prec=55,rounding=Bw),BD(prec=55,rounding=BE);j,c,Y,Bx,Q,T,AQ,BF=i.add,g.add,i.subtract,g.subtract,i.multiply,g.multiply,i.divide,g.divide;A=lambda x:(D(x),D(x));R=lambda a,b:(j(a[0],b[0]),c(a[1],b[1]));Z=lambda a,b:(Y(a[0],b[1]),Bx(a[1],b[0]));O=lambda a,b:(F(Q(A,B)for A in a for B in b),E(T(A,B)for A in a for B in b));b=lambda a:(D(0),E(T(a[0],a[0]),T(a[1],a[1])))if a[0]<=0<=a[1]else(Q(a[0],a[0]),T(a[1],a[1]))if a[0]>0 else(Q(a[1].copy_negate(),a[1].copy_negate()),T(a[0].copy_negate(),a[0].copy_negate()))
	def h(a,b):assert b[0]>0 or b[1]<0;return F(AQ(A,B)for A in a for B in b),E(BF(A,B)for A in a for B in b)
	def AR(a):
		A,B=i.sqrt(a[0]),g.sqrt(a[1])
		while T(A,A)>a[0]:A=i.next_minus(A)
		while Q(B,B)<a[1]:B=g.next_plus(B)
		return A,B
	AB=D('1e-40');By,Bz=Y(D(1),AB),c(D(1),AB);BG=lambda a:(Y(i.ln(a[0]),AB),c(g.ln(a[1]),AB));BH=lambda a:(Q(i.exp(a[0]),By),T(g.exp(a[1]),Bz));BI=lambda a,b:(R(a[0],b[0]),R(a[1],b[1]));An=lambda a,b:(Z(O(a[0],b[0]),O(a[1],b[1])),R(O(a[0],b[1]),O(a[1],b[0])));BJ=[D(A)for A in _f];BK=[D(A*_f[A])for A in C(1,7)];k=D('1e-40');t=[];BL=J
	for S in C(3):
		d,e=D(str(A5[z][S][1][0])),D(str(A5[z][S][1][1]))
		for _ in C(7):
			AC,l=BJ[6],D(0);u,v=BK[5],D(0)
			for L in C(5,-1,-1):AC,l=j(Y(Q(AC,d),Q(l,e)),BJ[L]),j(Q(AC,e),Q(l,d))
			for L in C(4,-1,-1):u,v=j(Y(Q(u,d),Q(v,e)),BK[L]),j(Q(u,e),Q(v,d))
			BM=j(Q(u,u),Q(v,v));d=Y(d,AQ(j(Q(AC,u),Q(l,v)),BM));e=Y(e,AQ(Y(Q(l,u),Q(AC,v)),BM))
		AS=(d,d),(e,e);a=[(A(0),A(0))]*7;a[0]=A(_f[6]),A(0)
		for A1 in C(5,-1,-1):
			for L in C(6,0,-1):a[L]=BI(An(a[L],AS),a[L-1])
			a[0]=BI(An(a[0],AS),(A(_f[A1]),A(0)))
		Ao=AR(R(b(a[0][0]),b(a[0][1])))[1];Ap=T(k,k)
		for L in C(2,7):Ao=c(Ao,T(AR(R(b(a[L][0]),b(a[L][1])))[1],Ap));Ap=T(Ap,k)
		if not Ao<Q(AR(R(b(a[1][0]),b(a[1][1])))[0],k):BL=K
		t.append(((Y(d,k),c(d,k)),(Y(e,k),c(e,k))))
	B_=q(A[1][0]>D('0.05')for A in t)and q(E(Y(t[A][0][0],t[B][0][0]).copy_abs(),Y(t[A][1][0],t[B][1][0]).copy_abs())>D('0.05')for A in C(3)for B in C(A+1,3));w=[]
	for AS in t:
		AT=[(A(1),A(0))]
		for _ in C(5):AT.append(An(AT[-1],AS))
		m=[]
		for L in C(6):
			x,y=A(0),A(0)
			for A1 in C(6):
				if _w[L][A1]:AD=A(_w[L][A1]);x=R(x,O(AD,AT[A1][0]));y=R(y,O(AD,AT[A1][1]))
			m.append((h(x,A(3)),h(y,A(3))))
		w.append(m)
	BN=h(A(str(A5[A9][0][0])),A(3));AU=[]
	for n in C(6):
		m=[]
		for S in C(6):
			Aq=A(0)
			for L in C(3):Aq=R(Aq,R(O(w[L][n][0],w[L][S][0]),O(w[L][n][1],w[L][S][1])))
			m.append(O(BN,Aq))
		AU.append(m)
	BO=A('0.88');AV=[[A(1 if B==C else 0)for C in C(6)]for B in C(6)];Ar=[A(0)]*6;BP=J
	for P in C(6):
		f=Z(AU[P][P],BO)
		for L in C(P):f=Z(f,O(b(AV[P][L]),Ar[L]))
		if f[0]<=0:BP=K;break
		Ar[P]=f
		for r in C(P+1,6):
			As=AU[r][P]
			for L in C(P):As=Z(As,O(O(AV[r][L],AV[P][L]),Ar[L]))
			AV[r][P]=h(As,f)
	At=A(0)
	for n in C(6):
		for S in C(6):At=R(At,b(Z(h(A(A6[n][S]),A(AF)),AU[n][S])))
	AW=h(AR(At),BO)[1];AE=A('1e-4');A3=[]
	for l in C(6):
		m=[]
		for S in C(3):
			x,y=A(0),A(0)
			for L in C(6):
				if Ad[l][L][0]:AD=A(Ad[l][L][0]);x=R(x,O(AD,w[S][L][0]));y=R(y,O(AD,w[S][L][1]))
			m.append(R(b(x),b(y)))
		A3.append(m)
	def BQ(m):return R(Z(O(m[0][0],Z(O(m[1][1],m[2][2]),O(m[1][2],m[2][1]))),O(m[0][1],Z(O(m[1][0],m[2][2]),O(m[1][2],m[2][0])))),O(m[0][2],Z(O(m[1][0],m[2][1]),O(m[1][1],m[2][0]))))
	AX=[]
	for n in C(6):
		for S in C(n+1,6):
			BR=[[Z(A3[n][B],A(1))for B in C(3)],[Z(A3[S][B],A(1))for B in C(3)],[A(1)]*3];Au=BQ(BR)
			if Au[0]<=D('1e-20')and Au[1]>=D('-1e-20'):continue
			X=[]
			for Av in C(3):AY=[A[:]for A in BR];AY[0][Av]=AY[1][Av]=AE[1].copy_negate(),AE[0].copy_negate();AY[2][Av]=A(1);X.append(h(BQ(AY),Au))
			if q(A[0]>0 for A in X):
				BS=J
				for C0 in C(6):
					Aw=A(0)
					for L in C(3):Aw=R(Aw,O(X[L],Z(A3[C0][L],A(1))))
					if Aw[1]<Y(AE[0].copy_negate(),D('1e-20')):BS=K;break
				if BS:AX.append(X)
	BT=F(F(A[0]for A in A)for A in AX);BU=BF(c(D(1),AE[1]),BT);C1=c(g.ln(BU),AB);AZ=[BG(A)for A in A3[0]];A4=[BG(A)for A in A3[2]];BV=Z(O(AZ[0],A4[1]),O(AZ[1],A4[0]));C2=E(A.copy_abs()for A in h(A4[1],BV));C3=E(A.copy_abs()for A in h(A4[0],BV));Aa=V(go(M(T(T(c(C2,C3),D(2)),C1))))+2;C4={(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)};BW=0;Ax=D('1e9')
	for BX in C(-Aa,Aa+1):
		for BY in C(-Aa,Aa+1):
			if(BX,BY)in C4:continue
			BZ=[BH(R(O(A(BX),AZ[B]),O(A(BY),A4[B])))for B in C(3)]
			if E(A[0]for A in BZ)>=BU:continue
			BW+=1
			for X in AX:
				Ab=A(0)
				for S in C(3):Ab=R(Ab,O(X[S],Z(BZ[S],A(1))))
				if Ab[0]<Ax:Ax=Ab[0]
	Ay=D(0)
	for Ba in(D('-0.5'),D('0.5')):
		for Bb in(D('-0.5'),D('0.5')):
			Ac=A(0)
			for S in C(3):Ac=R(Ac,BH(R(O((Ba,Ba),AZ[S]),O((Bb,Bb),A4[S]))))
			if Ac[1]>Ay:Ay=Ac[1]
	C5=T(T(BN[1],Ay),D('1.01'));Az=BL and B_ and BP and B(AX)==6 and AW<D('3.0e-5')and Q(AQ(Y(D(1),AW),c(D(1),AW)),j(D(1),AE[0]))>D('1.00004')and BT>D('0.09')and BW==3 and Ax>D('0.40');Bc=V(T(C5,D(AF)).to_integral_value(rounding=BE))
	def C6(g):
		e=[H(g[A]*_w[A][B]for A in C(6))for B in C(6)];B,A=[],e[:]
		for f in C(6):
			B.append(A)
			if f<5:
				a=[0]+A[:5];b=A[5]
				if b:
					for c in C(6):a[c]-=b*_f[c]
				A=a
		d=U(AJ([[B[C][A]for C in C(6)]for A in C(6)]));assert d%729==0;return d//729
	C7=[A for A in AI if B1(A6,A)<=Bc];C8=[A for A in C7 if C6(A)==1];Bd=Am and Bc<B2 and set(C8)=={(1,0,0,0,0,0),(-1,0,0,0,0,0)};return W(ok=B6==B(AL)and B7==0 and B8==0 and B(AL)==382 and B9<1e-05 and Am and Az and Bd,zero_float_geom=J,sigma_inv_exact=J,max_order_dedekind_ok=Am,exact_frac_enum_ok=J,certified_interval_ok=Az,G_sym_rel_err=M(f"{B9:.2e}"),unit_index1_proved=Bd,global_hexagon_proof_ok=Az,eps_G_hi=N(M(AW),8),R2=R2)
def Q(a):C=a;B=C*L;return C-gn(B)+gn(A+A/B+2./(B*B))
def KG(b,a):A=2.**Q(b)/6.;B=2.**Q(a)/6.;C=(2.**(.5*b)/(.5*b*L)+2.**(.5*a)/(.5*a*L))/6.;return gn(A+B+C)
_v=161*(1<<53)+1,143*(1<<53)+1,140*(1<<53)+1;Mw=108*(1<<54)+1,114*(1<<54)+1,127*(1<<54)+1;A7=1352820*(1<<40)+1,1352670*(1<<40)+1
def AB(m,t=A,d=A):
	K=gs;G=83.2
	if m<=1:return G*d
	if m>1<<56:return d*Jb(m)if d>1 else 3.*Jb(go(m/2.))+2e1*m
	A=E(2,go(gn(m)));H=M(1<<A);N=44.2 if A>55 else 39.7 if A>54 else 28. if A==54 else K if A>=5 else dj if A>=3 else gr;C=t*N*H*A+d*((15e1 if A>54 else G)*H+(u*H if H>r else D))
	if A>=3 and A-2<=54 and 3*(1<<A-2)>=m:I=3.*M(1<<A-2);B=A-2;O=39.7 if B>52 else 28. if B==52 else K if B>=5 else dj if B>=3 else gr;C=F(C,t*O*I*B+d*((25e1 if B>52 else G+9e1)*I+(u*I if I>r else D)))
	if A>=4 and A-3<=51 and 5*(1<<A-3)>=m:J=5.*M(1<<A-3);L=A-3;P=K if L>=5 else dj if L>=3 else gr;C=F(C,t*P*J*L+d*((G+121.)*J+(u*J if J>r else D)))
	return C
def Jb(a):return AB(go(E(a,A)))
def BR(a):return Jb(a)
def AG(n):return 6.*n*n+16.*n+2e1 if n<=16 else F(6.*n*n+16.*n+2e1,3.*AG((n+1)//2)+28.*n)
AC={}
def AX(d,e=K):
	N=e;G=go(E(d,A));T=G,o(N),o(fK);U=AC.get(T)
	if U is not AA:return U
	O=gs;P=44.4;V=E(1,go(G/2.));I=5./3. if N else A;D=2. if N else A;C=AB(G,I,D)
	if V<=512:C=F(C,D*AG(V))
	X=A7[0]*A7[1]
	for W in(54,52,50,48,46,44):
		H=go(G*64./W)
		if H<=1<<40 and H*((1<<W)-1)**2<X:
			B=E(2,go(gn(H)));Q=16.*D*G;J=M(1<<B);Y=O if B>=5 else dj if B>=3 else gr;C=F(C,2./3.*I*Y*J*B+D*(P*J+(u*J if J>r else.0))+Q)
			if B>=3 and 3*(1<<B-2)>=H:K=3.*M(1<<B-2);R=B-2;Z=O if R>=5 else dj if R>=3 else gr;C=F(C,2./3.*I*Z*K*R+D*((P+6e1)*K+(u*K if K>r else.0))+Q)
			if B>=4 and 5*(1<<B-3)>=H:L=5.*M(1<<B-3);S=B-3;a=O if S>=5 else dj if S>=3 else gr;C=F(C,2./3.*I*a*L*S+D*((P+81.)*L+(u*L if L>r else.0))+Q)
	AC[T]=C;return C
def AD(a):return AX(a,K)
def MQ(a):return AX(a,J)
KL=.3;Jd=.08;JV=.16;M2=.2
def Aa(a,b):return 1.000028*(2.**b-(2.**a if a else 0))/L if a==0 else 1.000028*2.**b/L
def K4(b,a,cap=G):A=b;C=KL if cap is G else cap;B=.5*a;F=Aa(A,B)if not A or A<B else D;return F+C*Aa(E(A,B)if A else B,a)
AH={};b_={};fG={}
def Ab(_C,_h,_j,_i,_k,_n=D,_m=D,aa=D):
	h=go(E(_C,A));_N=_PP.Hl();X=(h,_h,_j,_i,_k,_n,_m,aa,W22_CRT14_PRIV_ON,_N)
	if X in fG:return fG[X]
	if len(fG)>32768:fG.clear()
	O,t,s,l,j,i,e=_i,_n,_j,_k,aa,_m,_h;zm=1 if _PP.W23_NOLS64_MODE else 0;aG=_PP.W52_COF_NTT_ON;u,v,B,z,w,y,_u=(_PP.W52_U_DI[zm],_PP.W52_G3_DI[zm],_PP.W52_G9[zm],_PP.W52_GA[zm],_PP.W52_GB[zm],_PP.W52_G5[zm],_PP.W52_GC[zm])if aG else(2.78125,g3,g9,ga,gb,g5,gc);_b,_x=69.,44.4
	def a(a,k,c=0):
		if aG and c>=109:g,e,j,h=_PP.W52_W32_U[c-100][zm],_PP.W52_W32_U64[c-100][zm],_PP.W52_W32_G3[c-100][zm],_PP.W58_W32_L6[c-100][zm]
		elif aG and c==-1:g=e=h=3.480 if zm else 3.150;j=3.830 if zm else 3.500
		elif aG:g=u;e=_PP.W52_DI_U64.get(c,_PP.W52_U64_DI)[zm];j=v;h=_PP.W58_DI_L6.get(c,_PP.W58_L6_DI)[zm]
		else:g=e=h=u;j=v
		if aG and _PP.W58_NTT_LEAF64_ON and c!=-1 and a>=6:
			if k>r:l=a>>1;n=a-l;m=E(0,l-6);o=E(0,n-6);d=((m//6)+(o//6))*6;i=(m+o)-d;return(12*h+d*e+i*g)/E(1,a)
			else:f=a-6;d=(f//6)*6;i=f-d;return(6*h+d*e+i*g)/E(1,a)
		b=F(a,6 if k>r else 3);f=E(0,a-b);d=(f//6)*6;i=f-d;return(b*j+d*e+i*g)/E(1,a)
	def x(c,b):a=(b+63)//64;return((_PP.IE(128,8.45)if b==128 else 12.35 if a<=2 else _PP.IE(192,12.)if b==192 else 16.75 if a==3 else(_PP.IE(256,15.25)if b==256 else 19.35)if a==4 else 4.5*a+5.)*c)
	c=E(2,go(gn(h)));I=M(1<<c);P=44.2/9. if c>55 else 39.7/9. if c>54 else a(c,I,-1)*28./gs if c==54 else gr/9. if c<3 else a(c,I,-1);_y=(i*(B-2.*P)if i>D and c>=4 else D)+(j*(z-2.*P)if j>D and c>=4 else D);d=(3.*(e*P*c+_y)+s*(15e1 if c>54 else _b)+l*y*3.+(e*3.*w if I>r else D)+t*3.)*I
	if c>=3 and c-2<=54 and 3*(1<<c-2)>=h:
		H=M(3*(1<<c-2));k=c-2;Q=39.7/9. if k>52 else a(k,H,-1)*28./gs if k==52 else gr/9. if k<3 else a(k,H,-1);_z=(i*(B-2.*Q)if i>D and k>=4 else D)+(j*(z-2.*Q)if j>D and k>=4 else D);_c=(3.*(e*Q*k+_z)+s*(25e1 if k>52 else _b+9e1)+l*y*3.+(e*3.*w if H>r else D)+t*3.)*H
		if _c<d:d=_c
	if e==3 and go(h/2.)<=512:
		_d=(1.5 if l>=2 else A)*AG(E(1,go(h/2.)))
		if _d<d:d=_d
	_A=A7[0]*A7[1]
	for _e in(54,52,50,48,46,44):
		R=go(h*64./_e)
		if R<=1<<40 and R*((1<<_e)-1)**2<_A:
			n=E(2,go(gn(R)));S=M(1<<n);U=a(n,S,0)if n>=3 else gr/9.;_B=(i*(B-2.*U)if i>D and n>=4 else D)+(j*(z-2.*U)if j>D and n>=4 else D);a1=(2.*(e*U*n+_B)+s*_x+l*y*2.+(e*2.*w if S>r else D)+t*2.)*S+O*16.*h
			if a1<d:d=a1
	if h>=64:
		_g=_u
		if not b_:b_.update({G:(gn(g:=f_[G]if G>8 else K5[G]),{T:(g-(g>>50)-1)//(((1<<T)-1)**2)for T in((256,)if G>8 else C(64,255))})for G in C(4,11)})
		J=(_PP.W26_CRT_ON,_PP.W23_NOLS64_MODE,aG,_PP.W53_CRT_LS64_ON,_PP.W53_PACK_LS64_ON,_PP.W55_COF_R64_MID158_ON,_PP.W57_LLL12_OPT_ON,_PP.W59_LLL12_LN_OPT_ON,_PP.W59_LA_OPT_ON,_PP.W59_COF_CRT9_D5_ON,_PP.W59_SPLIT_CUT_ON)
		if J not in b_:b_[J]=({G:[a(b,M(1<<b),G)for b in C(55)]for G in C(4,11)},{G:[a(b,M(3<<b),G)for b in C(55)]for G in C(4,11)},{G:{T:(x(G,T),_PP.K7(G,gl[G])if G>8 else(_PP.K7(G,K9[G])if T==128 and G in(4,5)or T==192 and G in(6,7,8)else _PP.NH(G,In[G])))for T in((256,)if G>8 else C(64,255))}for G in C(4,11)})
		_D,_E,_M=b_[J];_l=0,h,J;q=b_.get(_l)
		if q is G:
			_H=gn(E(2,h));_F=V(h)*64;q=[]
			for o in(4,5,6,7,8,9,10):
				_I,_K=b_[o];_f=V((_I-_H)*.5)+2;_L=_M[o];_J,_G=E(64,_f-20),F(254,_f+1)
				for _s,_r in(((256,256),)if o>8 else((193,254),(192,192),(129,191),(128,128),(64,127))):
					_q=_r if o>8 else F(_G,_r);_p=_s if o>8 else E(_J,_s)
					if _q<_p:continue
					for T in C(_q,_p-1,-1):
						W=(_F+T-1)//T;f=E(2,(W-1).bit_length());_o=_K[T];Y=f<=51 and(1<<f)<=_o;Z=f>=3 and f-2<=51 and(3<<f-2)>=W and(3<<f-2)<=_o
						if not(Y or Z):continue
						K,L=_L[T]
						if Y:p=M(1<<f);q.append((o,f,p,_D[o][f],K,L,0,p>r))
						if Z:N=f-2;p=M(3<<N);q.append((o,N,p,_E[o][N],K,L,1,p>r))
						if Y and(Z or(3<<f-2)<W):break
			b_[_l]=q
		for o,_a,p,m,K,L,_w,_v in q:
			_t=(o*(e*m*_a+(i*(B-2.*m)if i>D and _a>=4 else D)+(j*(z-2.*m)if j>D and _a>=4 else D))+s*L+O*K+l*y*o+(e/3.*_g*o if _w else D)+(e*o*w if _v else D)+t*o)*p
			if _t<d:d=_t
		d=_PP.Ml(h,e,s,O,l,y,t,w,r,i,j,B,z,_g,a,d,crt_ir=_PP.Mu(W22_CRT14_PRIV_ON))
	fG[X]=d;return d
def _1(m,a=K):
	B=a;C=go(E(m,A)),o(B),W22_CRT14_PRIV_ON,_PP.Hl()
	if C not in fF:fF[C]=Ab(m,3.,1.05 if B else A,.55 if B else A,2. if B else A)
	return fF[C]
def Ac(a):
	B=go(E(a,A)),W22_CRT14_PRIV_ON,_PP.Hl()
	if B not in Hw:Hw[B]=Ab(B[0],1e1,2.05,2.,11.,.5,4.,4.)
	return Hw[B]
fH={}
def fL(N):
	k=(N,W22_CRT14_PRIV_ON,_PP.Hl())
	if k in fH:return fH[k]
	t=D;w=N
	while w>64:t+=Ab(w+64,5.,2.,2.,2.,D,2.,2.)+50.*w;w=(w+1)>>1
	fH[k]=t;return t
def a_(m):return Ab(m,2.,1.,1.,1.)
def bi(m):return Ab(m,1.,D,1.,D)
fM={}
def CY(x,leaf=9,L=G,c_leaf=22e3,b_leaf=G):
	r=b_leaf;f=leaf;b=382 if f==6 else r if r is not G else f*64;k=_PP.H0 if b<=384 else _PP.H2 if b<=472 else 1437e1;d=go(x/64.)
	if L is G:q=E(2,V(AQ(gn(E(A,(d+1)/(b/64.))))));return F(CY(x,f,A,k,b)for A in C(E(2,q-3),q+3))
	v=_PP.Hl();s='w14',d,f,L,k,b,W22_CRT14_PRIV_ON,v;i=AH.get(s)
	if i is not G:return _PP.w24_d5(i,f,L,b)
	w=(b,L,W22_CRT14_PRIV_ON,v);h=fM.get(w)
	if h is G:
		h=D;c=1
		while c<=L:
			if c+1<=L and(c>=3 or b>=300):e=go(b*(1<<c-1)/64.);j=go(b*(1<<c+1)/64.);g=E(4*e+6,j+6);y=Ac(g)+2.*g+16.*(e+4);l=go(b*(1<<c)/64.);m=E(2*e+2,l+2);n=E(2*l+2,j+2);z=2.*(_1(m,K)+2.*m+_1(m,J)+4.*(e+2))+(_1(n,K)+2.*n+_1(n,J)+4.*(l+2));h+=(1<<L-(c+1))*F(y,z);c+=2
			else:e=go(b*(1<<c-1)/64.);j=go(b*(1<<c)/64.);g=E(2*e+2,j+2);h+=(1<<L-c)*(_1(g,K)+2.*g+_1(g,J)+4.*(e+2));c+=1
		fM[w]=h
	a=go(b*(1<<L)/64.);B=fL(a+64)
	if d<=a:p=D
	elif d<=2*a:H=d-a+2;p=_1(2*H+4,K)+_1(a+64,K)+50.*(d+a)
	else:I=go((d-a)/float(a));p=bi(2*a+64)+bi(a+64)+I*(a_(2*a+64)+a_(a+64)+50.*a)
	u=B+p+(Ab(2*a+64,2.,1.,.5,1.,D,1.,1.)if d<=a else _1(2*a+64,K));i=(h+u)/(1<<L)+k+(2e3 if L>=48 else D);AH[s]=i;return _PP.w24_d5(i,f,L,b)
def GX(B,leaf=4,L=51,ks2=2,c_leaf=176e2,b_leaf=G):
	q=b_leaf;j=leaf;c=q if q is not G else(202 if j==4 else j*64);r=_PP.H1;f=6;e=go(go(B/64.)/f);s='w14o',e,j,L,f,r,c,W22_CRT14_PRIV_ON,_PP.Hl();h=AH.get(s)
	if h is not G:return h
	k=D;b=1
	while b<=L:
		if b+1<=L and b>=3:d=go(c*(1<<b-1)/64.);i=go(c*(1<<b+1)/64.);g=E(4*d+6,i+6);w=Ac(g)+2.*g+16.*(d+4);l=go(c*(1<<b)/64.);m=E(2*d+2,l+2);n=E(2*l+2,i+2);x=2.*(_1(m,K)+2.*m+_1(m,J)+4.*(d+2))+(_1(n,K)+2.*n+_1(n,J)+4.*(l+2));k+=(1<<L-(b+1))*F(w,x);b+=2
		else:d=go(c*(1<<b-1)/64.);i=go(c*(1<<b)/64.);g=E(2*d+2,i+2);k+=(1<<L-b)*(_1(g,K)+2.*g+_1(g,J)+4.*(d+2));b+=1
	a=go(c*(1<<L)/64.);y=fL(a+64)
	if e<=a:p=bi(a+64)
	elif e<=2*a:u=e-a+2;p=bi(a+64)+bi(2*u+4)+f*(a_(2*u+4)+a_(a+64)+50.*(e+a))
	else:A=go((e-a)/float(a));p=bi(a+64)+f*A*(a_(2*a+64)+a_(a+64)+50.*a)
	z=bi(2*a+64)+(f-1)*(_1(2*a+64,K)+a_(2*a+64)+a_(a+64)+50.*a);v=y+p+z+a_(2*a+64);h=(k+v)/(1<<L)+r+2e3;AH[s]=h;return h
def BS(g,leaf=9,L=G,c_leaf=AE,b_leaf=G):
	c=c_leaf;I=leaf;A=b_leaf;d=go(g/64.)
	if L is G:e=go(gn((d+1)/(A/64. if A is not G else I)));return F(BS(g,I,B,c,A)for B in C(E(1,e-3),e+2))
	f=d,I,L,c,o(fK),A;a=AH.get(f)
	if a is not G:return a
	b=L+4;B=(lambda j:go(A*(1<<j)/64.))if A is not G else lambda j:I*2**j;h=H(2**(L-A)*(AD(2*B(A-1))+s*2*B(A-1))for A in C(1,L+1));i=H(2**(L-C)*(MQ(2*B(C-1)+b+1 if A is not G else B(C)+b)+2.*s*(B(C-1)+b))for C in C(1,L+1));a=(h+i+AM*AD(2*(E(d,B(L))+b)))/2**L+c;AH[f]=a;return a
BU={};AN={};Ad={}
def fS(u,l,m,cap):
	U=cap;G=l;H=m
	if G>=H:return A
	V=G,H,U;F=Ad.get(V)
	if F is AA:
		J=G,H
		if J not in AN:
			K=G/H;L=24;M=(A-K)/L;g=[M/(K+A*M)for A in C(L)];O={0:A};P={}
			for W in C(1,7):
				Q={}
				for(R,S)in O.items():
					for X in C(L):Y=R+X+1;Q[Y]=Q.get(Y,D)+S*g[X]/W
				O=Q
				for(R,S)in O.items():Z=N(W*K+R*M,6);P[Z]=P.get(Z,D)+S
			AN[J]=AF(P.items())
		h=AF((A,B)for(A,B)in AN[J]if A*m>U);I=_ax();i=len(I)-1;F=[]
		for j in C(901):
			a=j*.01;b=rho(a)
			if b<=ch:F.append(A);continue
			T=D
			for(k,c)in h:
				d=a-k
				if d<=A:T+=c
				else:
					e=d*de;B=int(e)
					if B<i:T+=c*(I[B]+(e-B)*(I[B+1]-I[B]))
			F.append(E(D,A-T/b))
		Ad[V]=F
	if u<=D:return A
	f=u*1e2;B=int(f)
	if B>=900:return F[900]
	return F[B]+(f-B)*(F[B+1]-F[B])
Lr=_PP.Lr
def fT(c,b,a,nf=403.5,ng=468.2):return _PP.ML(__import__('sys').modules[__name__],c,b,a,nf,ng)
Am={};Im={};F5=_PP.F5
def _compute_ledger_w59(track='bn254-gt-dlp',use_db=J,c_tail_z6=G,cap_scale=A,strict_per_owner=J,swar_probe=G,srt_g_cap=G,use_thm_a1=J):
	import fd_bounds as _FB;a0=sys.modules;ax=srt_g_cap;bT=strict_per_owner;BI=use_db;af=c_tail_z6;aH=swar_probe;a8=cap_scale;Hv=_FB.Hb()if(BI and use_thm_a1)else G;aI=load_data();J=aI[CM];t=aI[Aj];EK=aI['filtsim_raw'];r=OP if _a2 else _PP.N3;P,e,aJ=r['lf'],r['lg'],r['exc'];k,I,S,Y=r['p_min'],r['p_cut'],r['p_lat'],r['lx2'];assert S==r['p_mid']and Y==e;bI=J
	if not w:I=Ip
	AB,fy,bL=OP['slack'],OP['slack_b'],OP['w_sb']
	if af is G or af==OP['c_tail_z6']:af=Kg()
	if aH is G:aH=D
	import v32_verify as AQ;aK=AQ.Ih(a0[__name__],pmin=k,B=e,odd=2,bstep=.25);BK,dj,bJ,fH=aK['get_rg_bin'],aK['get_rg_row'],aK['get_sf_bin'],aK['get_sf_row'];a9=AQ.JB();fz=a9['classes'];AR=Mi+a9['ex_f_bits'];EM=Mg+a9['ex_g_bits'];Em=F(A,EF/(J[A8]/M(J['n_in'])));ak=KG(P,e);al=ak+gn(aJ)+_PP.NI(OP['margin']);am=J['frac_reg'];dv=J['frac_reg_trunc'];bD=A/am;ag=A/dv;Cc=J['log2_V0']+gn(am);f=J['n_in'];BL=J[BG];assert H(A[2]for A in BL)==J[A8]and H(A[1]for A in J[CL])==J[BF]and J[A8]+J[BF]==f;v=_ax();Cd=B(v)-1;Ar=A/P;Ce=A/e;F7=EE/L;BT=[(B,C,A)for(B,C,A,D)in BL if A];bU={}
	for(dw,dx,dy)in BT:bU.setdefault(dx,[]).append((dw,dy))
	FB=BE(bU.items());Cg=AO({A[0]for A in BT});Ch=AO({A[1]for A in BT});BU,Ci,bV=a9['u_vf'],a9['u_vg'],a9['sparse_fg'];As=B(BU);from operator import itemgetter as FC;AW=T.sumprod;Ck=[[]for A in C(As)]
	for(dz,dA,dB)in bV:Ck[dA].append((dz,dB))
	FG=[(C,BE(A[0]for A in A),FC(*(A[1]for A in A))if B(A)>1 else A[0][1])for(C,A)in A2(Ck)if A]
	def Cl(u,i):
		if u<=A:return A
		d=u*de;a=V(d);h=v[a]+(d-a)*(v[a+1]-v[a])if a<Cd else rho(u);c=u-A
		if c<=A:e=A
		else:f=c*de;b=V(f);e=v[b]+(f-b)*(v[b+1]-v[b])if b<Cd else rho(c)
		g=h-F7*e/i;return g if g>ch else ch
	bE=P;bG=e;a6=_PP.HG if _a5 else IF;_f=(fS(1.,a6,bE,BP),a0[__name__].Ad[(a6,bE,BP)])[1]if fW and bE>a6 else G;bf=BI and use_thm_a1
	if bf:_FB.HU(Hv);_FB.HK(3.,bE)
	def AD(d,z=0):
		i=bf
		if i:_FB.HU(Hv);_FB.HK(3.,bE);U=_FB.Fo[0];R=_FB.Fo[1];U0=len(U);Z=len(R);V=_FB.Ho;vA=V*Ar;_e=V*Ce
		e=G=F=H=J=D;k=48.*d;v=12.*d;O=.9986*Em;q={};x=int;hf=_f is not None
		if i and hf:
			f9=_f[900];A100=Ar*1e2
			for g in Cg:a2=g+k+AR;q[g]=[((U[y]if(y:=x(S*vA)+1)<U0 else ch)if(b:=S*Ar)>1. else 1.-2.**(-b*bE))*(f9 if(r:=x(a3:=S*A100))>=900 else _f[r]+(a3-r)*(_f[r+1]-_f[r]))if(S:=a2-a)>D else(1.-2.**(-S*Ar*bE))for a in BU]
		else:
			for g in Cg:a2=g+k+AR;q[g]=[(((U[y]if(y:=x(b*V)+1)<U0 else ch)if(i and b>1.)else((1.-2.**(-b*bE))if i else(Cl(b,S)if BI else rho(b))))*(_f[900]if(r:=x(a3:=b*1e2))>=900 else _f[r]+(a3-r)*(_f[r+1]-_f[r])if(hf and b>D)else 1.))for a in BU for S in(a2-a,)for b in(S*Ar,)]
		I={};K={}
		for a in Ch:
			B=a+v;t=[];u=[];Y=dj(B,AB,Ci);T=t.append;W=u.append
			for X,C in zip(Ci,Y):
				if AB-X<1e1:T(D);W(D);continue
				s=B-X+EM;j=s*Ce;L=((R[y]if(y:=x(s*_e)+1)<Z else ch)if(i and j>1.)else((1.-2.**(-j*bG))if i else(Cl(j,s)if BI else rho(j))))*C;T(L)
				if z:W(L*C)
			w=[D]*As;A=[D]*As if z else k
			for(l,n,h)in FG:
				if isinstance(h,int):
					w[l]=n[0]*t[h]
					if z:A[l]=n[0]*u[h]
				else:
					w[l]=AW(n,h(t))
					if z:A[l]=AW(n,h(u))
			I[a]=w
			if z:K[a]=A
		for(a,P)in FB:
			Q=I[a]
			if not z:
				for(o,p)in P:e+=p*AW(q[o],Q)*O
			else:
				_a=K[a];_b=a+v
				for(o,p)in P:M=q[o];c=AW(M,Q);_c=AW(M,_a);_d=_c/c if c>D else D;c*=O;m=p*c;e+=m;G+=p*c*c;F+=m*(o+k);H+=m*_b;J+=m*_d
		N=e/f;return Cc+v+gn(E(N,ch)),N,G/f if z else D,F/e-LT if z else D,H/e if z else D,J/e if z else D
	ay=-1.0230661111516486 if(BI and use_thm_a1 and W27_SLAB8D_ON and P==68. and e==68.25 and aJ==.00291)else(-1.0218829269169316 if(BI and use_thm_a1 and W27_SLAB8D_ON and P==68. and e==68.25 and aJ==.00293)else G);b0=AD(ay,1)if ay is not G else G
	if b0 is G or abs(b0[0]-al)>=1e-8:
		aa,u=(-1.01191222,-1.01151222)if(BI and use_thm_a1)else(-.85,-.02)if BI else(-.7,-.65);an,ab=AD(aa)[0]-al,AD(u)[0]-al
		if an*ab>D:aa,u=-1.05,-.02;an,ab=AD(aa)[0]-al,AD(u)[0]-al
		assert an*ab<=D;b0=G;bg=0
		for fs in C(24):
			ay=u-ab*(u-aa)/(ab-an)if ab!=an else.5*(aa+u);b0=AD(ay,1 if fs==0 and abs(ab-an)<1e-3 else 0);az=b0[0]-al
			if abs(az)<1e-11:break
			if az<D:
				aa,an=ay,az
				if bg<0:ab*=.5
				bg=-1
			else:
				u,ab=ay,az
				if bg>0:an*=.5
				bg=1
			if U(az)<1e-10:break
		if b0 is G or b0[2]==D:b0=AD(ay,1)
	assert U(b0[0]-al)<1e-8;n=ay;b6,b7,dC,bW,bX,dD=b0;bY=gp(E(dC-b7*b7,D)/f)/E(b7,ch)/L;bZ=gp((A-am)/(J[CK]*am))/L;b8=gp(bY*bY+bZ*bZ);c0=Cc+12.*n;l=2.**c0;A1=t[A9];bM=t['GB'];dE=Lr(A1);dF=Lr(bM);dG=bM[0][0]/A1[0][0];c1=2.**n;ac=J['ra0']*c1;ad=J['rb0_ga']*c1;c2=ad*gp(dG);aL=ac*gp(Jc);dH=c2*gp(KD);aM=A/6.*(pi**3/6.)*aL**6/gp(dE);b4=.5*(pi**3/6.)*dH**6/gp(dF);R=b4;b=aM;dI=gn(aM);dJ=gn(b4);Ba=A1[0][0];Cu=[[A1[A][B]-A1[A][0]*A1[0][B]/Ba for B in C(1,6)]for A in C(1,6)];dK=Lr(Cu);c3=2.*aL/gp(Ba);AY=A/6.*(8.*pi**2/15.)*aL**5/gp(dK);p=b/AY;K=fU;dL=[D,.455,.855];m=R/K;assert m+A<1<<51;dM=1<<go(gn(m+A));c4=(c3+2.)*(2.*dM)+m*4.;dN=gn(c4);c5=E((2.**A/B for(D,A,B,C)in w if C=='ll'),default=D);c6=E((2.**A/B for(D,A,B,C)in w if C==d),default=D);dO=gn(E(8.*(m+A)+32.*m+8.*c5,48.*m+8.*(c6+A))+8.25*R+c4);c7=gn(E(8.*(m+A)+32.*m+8.*c5,48.*m+8.*(c6+A))+8.25*R);aN=A1[0][0]/3.;dg=E(U(BH(A,B))for(A,B)in t['EMB_W']);b9=1.00003;FU=b9*ac*ac/aN;FV=b9*ad*ad/aN;c9=6.*gn(E(H(D*(B*FU)**C*((A-B)*FV)**(4-C)for(C,D)in A2((3.,14.072,19.9,7.349,A)))for B in(A/5e2 for A in C(501))))-24.*gn(3.);ca=6.*gn(b9*E(((_g+1)*dg+2.)*(ac*ac*Jc/aN),ad*ad*KD/aN)/3.);bN=p/bL+A;dP=0;ba=W(cr2=bN*bL/p,sb_row=bN,max_sb=dP,frac_reg_analytic=.6586);dQ=383 if c9<383. else G;dR=BP;dS=472 if ca<472. else G;b3=CY;dU=GX;cb=_PP.HP if _ab else 641e1;dV=_PP.HO if _ab else 922e1;aC=22e3;cc=b3(K4(0,a6,Jd),leaf=7,L=BQ,c_leaf=aC);cd=b3(K4(0,a6,Jd),leaf=6,L=BQ,c_leaf=aC,b_leaf=dQ);bO=dU(K4(a6,P,Jd),leaf=4,L=CT,ks2=I_,c_leaf=aC,b_leaf=dR);ce=b3(K4(0,k,JV if ax is G else ax),leaf=8,L=8 if ax is G else G,c_leaf=aC,b_leaf=dS if ax is G else G);cf=cc+64.,fN+fO;dW=cd+64.;dX=J[CL];bb=bc=cg=D;bd=0;dY={B_:[A if(u_:=(B_+48.*n-a+AR)*Ar)<=A else(F(A,fP*(v[k_]+(d_-k_)*(v[k_+1]-v[k_])))if(k_:=V(d_:=u_*de))<Cd else F(A,fP*rho(u_)))for a in BU]for B_ in Cg};fL={a:(dW if a+48.*n+y<=384. else cf[0])+_PP.N7(E(210,V(gq(a+48.*n))),a6,P,BP,bO,DESC.L)for a in Cg}
	for(aO,O_)in FB:
		dh=aO+12.*n;ci,be=fH(dh,AB,Ci);aG=[D]*As;ao=ap=D
		for(m_,n_,h_)in FG:
			if isinstance(h_,int):vc=n_[0]*ci[h_];vb=n_[0]*be[h_]
			else:vc=AW(n_,h_(ci));vb=AW(n_,h_(be))
			ao+=vc;ap+=vb;aG[m_]=vb
		s0=ao*(cb+ce)
		for(bh,aq)in O_:bd+=aq;e0=s0+ap*(dV+fL[bh])+AW(dY[bh],aG)*cf[1];bb+=aq*e0;bc+=aq*ao;cg+=aq*ap
	del dY,fL,FB,bU,BT,Cg,Ch,Ck,FG,BU,Ci,bV,fz,a9;bj=0;bP=cj=D
	for(dk,bk)in dX:bj+=bk;bQ=aK['get_sf_nonprim'](dk+12.*n,AB);bP+=bk*(bQ*cb);cj+=bk*bQ
	assert bd==J[A8]and bj==J[BF]and bd+bj==f;bb+=bP;bc+=cj;b5=bc/f;ck=bb/f+64.*b5;e1=cg/f;aD=Il if bT else 1.8;cl=A0*(2.**Q(fZ)-2.**Q(k));cm=A0*(2.**Q(I)-2.**Q(fZ));b1=A0*(2.**Q(S)-2.**Q(I));d2=cl+cm+b1;Bs=[Jc,F(Jc,A-dL[1]+c_)];cn=H(AY*(Bs[A]/Jc)**2.5 for A in C(K));a1=_PP.Mc(A0,Q,b,l,L,K,R,x,CU,CO,J1,ag,BO,I,S,k,AO({k,fZ,I,S}|{(A-.5)/.325 for A in C(6,22)if k<(A-.5)/.325<S}));dl=ag*a1[0];aj=ag;dd=ag*_PP.Mv(L1);e4=AQ.KB(a0[__name__],dl,k)if bT else D;e5=63./64.;bH=_PP.W22_DEAD_A_FRAC;fm=_PP.W22_DEAD_VOL_FRAC;da=bH*(cl+cm)*b*(CO+2.);aP=(Hh*e5*a1[2]+aj*log(S/I))*(aD*di+.06)+(a1[3]+b1*b*Jf+d2*cn*28.-da)/l-e4;bl=bm=e6=bn=bo=co=aQ=D;ej=D;s=_PP.HC;ct=log(Y/s);_,bG=_PP.N2(s,J,J,J,J);aV=KZ+KC;bF,bp=_PP.Hr(a0[__name__],s,Y,bD,DF,aH,aV,l,bG);em=_PP._ed(J,g2);cu=1.05*dd*(em+(304. if _PP.W23_NOLS64_MODE else 224.)*b5);a3=_PP.N0;aE,aF,bR=IB,a3,s;en=aj*log(S/I)*(aD*di+.06)+b1*b*Jf/l;dq=A0*(2.**Q(aF)-2.**Q(aE));dr=A0*(2.**Q(bR)-2.**Q(aF));eo=_PP.MY(J,g0);ep=_PP._ee(J,g6);fp=W15_B15_APP_C3;fk=63./64.;uf=_PP.W32_U_F8_NOLS64 if _PP.W23_NOLS64_MODE else _PP.W32_U_F8;u8=_PP.W32_U_8T;fM=g3=fF=fG=bi=0.
	for ta,tb,_,g5,gc,gb,gl in _PP.W32_B15_ANG_TIERS:ga=A0*(2.**Q(tb)-2.**Q(ta));fM+=fk*Hh*aj*gc*log(tb/ta)*(aD*di+.06);g3+=ga*(gb*uf+gl*u8)*b/l;fK=A0*.5*(2.**(2.*tb)/(2.*tb*L-A)-2.**(2.*ta)/(2.*ta*L-A))*(g5-1);fF+=fK;fG+=fK;bi=E(bi,8.*K*g5*CU*(2.**tb))
	th=_PP.W32_B15_ANG_TIERS[-1][1];ds=fM+fk*(A-fm)*(Hh*aj*log(aF/th)*(aD*di+.06)+Hh*aj*log(bR/aF)*(fp*di+.06))+g3+(A-bH)*((A0*(2.**Q(aE)-2.**Q(th))+dq)*eo+dr*ep)*b/l;aP=aP-en+ds;d3=d9=dt=et=_PP.W21_B15_BLD;eq=A0*.5*(2.**(2.*a3)/(2.*a3*L-A)-2.**(2.*I)/(2.*I*L-A))+A0*.5*(2.**(2.*s)/(2.*s*L-A)-2.**(2.*a3)/(2.*a3*L-A))/3.+fG;es=_PP.NA(J,J,g1)*K*eq;cw=aP+bF+bp+cu+ck;eu=gn(l*cw*OP['work_allow']/h);cx=A0*.5*(2.**Q(I)-2.**Q(k));du=A0*.5*(2.**Q(S)-2.**Q(I));bq=A0*.5*(2.**(2.*S)/(2.*S*L-A)-2.**(2.*I)/(2.*I*L-A))+fF;db=a1[4];ev=(cx+A)*(dt*R*x)+(.5*A0*(2.**Q(IB)-2.**Q(I))*et+(.5*A0*(2.**Q(a3)-2.**Q(IB))+.1684*A0*(2.**Q(s)-2.**Q(a3))+A)*d9)*R+es+ET*(db*CU+bq*K);aW=8.*R*cx*x+8.*db*CU;aX=8.*R*du+16.*bq*K;ew=M(79151674016786875);ex=M(0x182dba2118d3140c);cy=aM*(A+c_)**3;br=b4*(A+c_)**3;import stor_bound as AM;g,fo,fe=_PP.MF(AM,a0[__name__],J,J,J,J,J,J,J);sn=AM.slab9d();g['score_node_log2']=sn['max_node_log2'];g['score_node_blocks_log2']=sn['max_node_log2']-AM.AJ;assert g['ok'];a4=M(AM.Y);cz=M(AM.M7);bs=M(AM.Ny);ey=cy*(1e3+12.*gn(cy))+br*(1e3+12.*gn(br))+2.*ew+3.*ex+16.*M(1<<37)+16.*M(1<<27)+5e1*(6.*br+8.*b)+2e1*R+1.035*(a4+cz)*R+128.*b+a4*(4.4*b+8.4*cn)+128.*a4*bs+1.735e14;ez=gn((ev+ey)/h);eA=2.**g['score_rows_total_log2'];eB=2.**g[C6];cA=V(go(eB/EY));assert cA<1<<26;eC=g[C6];eD=g[C5];cB=18.*R+256.*2.**S+a1[6];cC=2.**g['SB1_log2'];assert 7.*cC<=.5*b;cD=gn(BO+E(2.**c7,M(1<<57))+1072.*cC);assert cB<M(1<<57);cE=64.*R+65536.*2.**I+8.*2.**S+E(a1[6],bi);cF=3584.*a1[5]+56.*bq*K;eE=a1[7];assert eE<=AM.Y;assert(aW*8/x+aX+cF)/a4+cE<BO;assert cD<=g['list_node_log2'];cG=eF=g['machine_total_log2'];eG=g;eI=gp(E(H((.5 if A>>B&1 else-.5)*Cu[B][D]*(.5 if A>>D&1 else-.5)for B in C(5)for D in C(5))for A in C(32)));eJ=2.*AY*(1.0015+eI/c2)**5
	def Gf(x):
		a,b=(HZ,Hy)if W5170_LA_LS64_ON else(5.87,18.5)
		if B(x)>=12:C,D,E,F,G,H=x[6],x[7],x[8],x[9],x[10],x[11];assert U(C+(D+E+F+G)/H-A)<.0005;I,J=b,Hp;return C*a+(D*2.*a+E*3.*a+F*I+G*J)/H
		if B(x)==8:return x[7]
		return x[6]*a+(A-x[6])*Hp
	def Gg(m):
		G=EK[m];A=B(G)
		def C(d):a=[A[d]for A in G];b=H(a)/A;c=H((A-b)**2 for A in a)/(A-1)if A>1 else D;return b,gp(c/A),E(a)
		f,n,g=C(1);h,o,i=C(2);p,I,q=C(3);j,I,k=C(4);r,I,I=C(5);s,I,I=C(6);e=[Gf(A)for A in G];l=H(e)/A;t=F(A[14]for A in G)if B(G[0])>=15 else 0;return W(n=A,N_sw_U=f,N_sw_max=g,N_l_U=h,N_l_max=i,k5_exp=l,k5_exp_max=E(e),tab_r=j,tab_r_max=k)
	fr="AR128_W185"if abs(r["W"]-18.5)<.05 else("AR128_W180"if abs(r["W"]-18.)<.05 else("W137"if abs(r["W"]-13.7)<.05 else f"W{int(round(r['W']))}"));Gh=f"m184_z6_{P:.2f}_{e:.2f}_e{aJ:.5f}_{fr}_";Ae=[Gg(f"{Gh}{A}")for A in C(25,36)if f"{Gh}{A}"in EK]
	if not Ae:Gh="m184_z6_68.00_68.25_e0.00291_AR128_W185_";Ae=[Gg(f"{Gh}{A}")for A in C(25,36)if f"{Gh}{A}"in EK]
	assert B(Ae)>=10 and q(A['n']>=4 for A in Ae);eK,aK,aY=Ae[0],Ae[6],Ae[-1];at=True;au=2.78e-07 if at else Kn;cH=2.78e-07 if at else MK;eL=(8.90 if _PP.W59_LA_OPT_ON else 9.8)if at else MC;eM=0.85 if at else Kk;bt=21.5 if at else Oe;bu=(_PP.W21_NC27 if _a2 else 2e-08)*a8;eN=bu;cI=eL*NP;cJ=eM;eO=cH/au;cK=ak+gn(bu);av=ak+gn(eN);cL=5;bv=(au*a8/bu*(2.*bt*cI*cJ+af+EP)+2.*af)/eO
	def Dw(a,m,n):return(A+CX)*(2.**a+0)*(A/m+A/n)+6.
	def Gn(c,m,n):a=Dw(c,m,n);b=m+n;return gn(4.*b**3*go(gn(a))*(BR(18.*a)+64e1*a)/h)
	cM=2.**(b6+2.25*b8);cN=au*a8*2.**ak;eP=2.**av;eQ=cM*65536.*64.+64.*eP*bv+de*cN+16.*cN*bt*512.+cM*2048e1+2.**55;X=G
	for i in(256,384,512,640,768,1024):
		for Z in(24,32,40,48):
			aw=2.**av;cO=Dw(av,i,Z);bw=aw*(A/i+A/Z);eR=cO/bw;eS=E(bw,(A+CX)*(aw+0)/Z+4.)/bw;eT=(bv+DS)*(Z/i+A)*eR+(A/i+A/Z)*(bv+(cL*E_+(Z-cL)*fR)+CV)*eS;eU=(i+Z)*CV;cv=gn((aw*aw*eT+aw*eU+eQ+2.**20)/h);cP=Gn(av,i,Z);cQ=gn(2.**cv+2.**cP)
			if X is G or cQ<X['both']:cR=2.**cK;bx=go(Z/8.);cS=au*a8*2.**ak;cT=cR*(256.*bx+256.*bx)+(2.*cS*bt*8.+cS*(8.+Z*32.))+2.**55.04*bx+65.*2.**53;cU=(3.*(i+Z)*i+i*Z)*cO*32.;eV=gn(cT+cU);X=W(la=cv,gen=cP,both=cQ,m=i,n=Z,mem_1own=eV,spmv_mem_log2=gn(cT),pm_basis_mem_log2=gn(cU),log2_N_cap=av,log2_Ns_cap=cK)
	by=P,e,aJ,N(bW,3),N(bX,3)
	if by not in Am:Am[by]=fT(P,e,aJ,nf=bW,ng=bX)
	bz=Am[by];cV=b6-2.25*b8;import desc_w2 as c;bA=(N(cV,3),N(bz['h'],4),P,DESC.ME,DESC.BOUND_CELL_Q2_ON,DESC.IR,DESC.NE,DESC.SIEVE_HIT,DESC.Ii,DESC.JD,DESC.KW,DESC.N4,o(_bb),o(_aX),o(_aK),o(_av),o(_aS),o(_cy),o(_aR),o(W27_S4_CY_GBATCH_ON),o(W27_SLAB8D_ON),o(W29_ELL4D_ON),_PP.Hl(),o(c._aq),o(c._ai),o(c.W29_BOOT_TAU_ON),o(_FB.W29_TA1_13K_ON),o(_FB.W52_CDQ_TELE_ON),o(_FB.W52_U12_SEED_ON),o(AQ.W29_JB96_ON),o(AQ.W52_JB4096_ON),N(AB,2),o(c.W5170_HIT8_ON),o(c.W5170_LLL12_ON),o(c.W58_LLL12_OPT_ON),o(c.W59_LLL12_PASS2_ON),o(c.W41_LLL12_PASS3_ON),o(c.W57_LLL12_OPT_ON),o(c.W59_LLL12_LN_OPT_ON),o(_PP.W59_LA_OPT_ON),o(_PP.W59_COF_CRT9_D5_ON),o(_PP.W59_SPLIT_CUT_ON),o(c.W5170_RB_UB_ON),o(DESC.W5170_DESC_NORM_ON),c.W5170_LSE_PEN,DESC.Of)
	if bA not in Im:bJ=fH=BK=dj=AD=aK=G;AQ.AB.clear();AQ.AC.clear();_FB.Fo.clear();_FB.DB.clear();_FB.DC.clear();_FB.AB.clear();_FB.aF.clear();a0[__name__].A1.clear();a0[__name__].b_.clear();a0[__name__].fF.clear();_PP.cZ.clear();import gc as _gc;_gc.collect();Im[bA]=DESC.LY(aI[CN],rho,BR,_PP.Hg(a0[__name__],BS),K4,log2_rels=cV,peel_h=bz['h'],nf_main=bW,ng_main=bX)
	bB=Im[bA];ae=b6+2.25*b8;a5=gn(h);bK=E(P,e);eW=gn(2.**ae*6e3+2.**dI*2e2+2.**dJ*2e2)-a5;eY=ae+gn(Kc)-a5;eH=gn(2.**53+2.**54+27e9+EW+524288.*MG+(64*461879*IZ+(1<<30))+_PP.GJ+_PP.Mf(J)+((4.*bs*g[fA]['sum_d3'])if fA in g else D)+64.*bs+2.**(ae+22.)+2.**(ae+14.)+2.**57+8.*bs*5e1+ct*bD*l/8184.*28.+cz*(257552.+8192.*ce)+(1<<BQ)*(cc+cd)+(1<<CT)*bO)-a5;eZ=gn(1.25506*2.**bK/(bK*L));e_=eZ+MB-a5;f0=AM.Kz(a0[__name__],2.**ae,P,e,w13_minor=J,w19_split=J);f1=gn(f0['total_ir'])-a5+A;f2=gn(_PP.Mm(a0[__name__],P,e,ax))-a5;f3=ae+gn(4e2/h);f4=5e1-a5;CF=W(collection=eu,chi_setup=f4,la=X['la'],gen=X['gen'],lists=ez,two_logs=bB['two_log'],canon=eW,sm=eY,misc=eH,fb=e_,split=f1,gtree=f2,log_reconstruct=f3,cert=50.000001,verify=11.000001,wrapper=53.712288)
	if track=='bn254-pairing-inversion':CF['output']=gn(KP/h)
	f5=2.**-539;bS=gn(H(2.**A for A in CF.values()));cR=go(2.**X[CJ]);cW=W(descent_repeat_ideal=bB.get('p_repeat_loss',D),storage_cap_abort=f5);cX=A-H(cW.values());cY=f"{F(gq(cX*1e6)/1e6,fQ):.6f}";bC=O(cY);aZ=V(-(-(O(39,100)*2**64)//bC));f6=O(aZ,2**64)*bC>=O(39,100);f7=O(aZ-1,2**64)*bC<O(39,100);cZ=go(bS*1e9)/1e9;d0=gn(A+M(O(aZ,2**64))*2.**cZ);d1=go(d0*1e9);fB=f"{d1/1e9:.9f}";f8=q(Ae[a][A]>Ae[a+1][A]for A in('N_sw_U','N_l_U')for a in C(B(Ae)-1));f9=aY['N_sw_max']<au*a8 and aY['N_l_max']<cH*a8 and aY['k5_exp_max']<cI and E(A['tab_r_max']for A in Ae)<cJ;return W(track=track,c_tail_z6=af,op=OP,pt=W(on=gd,build_ir_log2=gn(fI),build_ir_b_log2=gn(_z),lat_lll_c_per_orbit=aV+(IC+fI),lat_lll_c_per_orbit_b=aV+(IC+_z)),pool=W(n_total=J[CK],n_in=f,n_prim_in=J[A8],frac_reg=am,frac_reg_analytic=ba['frac_reg_analytic']),geometry=W(log2_V=c0,log2_Na_shell=gn(aM/K),log2_N5=gn(AY),Ra=N(ac,2),Rb_GA=N(ad,2),sb_row=ba['sb_row'],max_sb=ba['max_sb'],p_occ_b2=bm/E(bl,A),p_ent_b2=ej/E(bl,A),r_g=dD,sf=b5,s0=e1,score_arena_log2=dN,n_sc_nodes_exp=EX,stor_bound=eG,live_score_total_log2=N(gn(eA),4),cs_blocks_max=cA,n5_disc_ub_log2=N(gn(eJ),4),list_1node_ram_log2=cD,b1_lists_log2=N(gn((aW+aX)/a4),4),lists_8x_log2=N(gn((aW*8/x+aX+aQ)/a4),4),lists_node_max_log2=N(gn((aW*8/x+aX+aQ+cF)/a4+cE),4),b1_build_scratch_log2=N(gn(cB),4),emit_1own_ram_log2=eD,score_1node_ram_log2=eC,b2_1p_ram_log2=dO,b2_build_1p_ram_log2=c7,ram_log2=cG,peak_global_ram_cap_log2=eF,sup_nf_bits=N(c9,2),sup_ng_bits=N(ca,2)),per_cell=W(total=cw,rep_lo=aP,occ_sb=bn,hi_ap=bo,lat_b2=bF,lat_lll=bp,scan_zero=cu,cof=ck),la=W(bw=[X['m'],X['n']],log2_N_cap=X['log2_N_cap'],log2_Ns_cap=X[CJ],spmv_mem_log2=N(X['spmv_mem_log2'],4),pm_basis_mem_log2=N(X['pm_basis_mem_log2'],4),mem_1own_log2=X[CI],fits_1own=X[CI]<64.,ladder_all4_monotonic=f8,all_runs_28_below_4caps=f9,filtsim_cur20=eK,filtsim_cur28=aY,peel=bz),descent=bB,rows=CF,exp_run=bS,exp_run_decl=f"{cZ:.9f}",fail_terms=cW,succ_exact=cX,succ_decl=cY,K_gate=aZ,gate_passes=f6,gate_prev_fails=f7,claim_exact=d0,score_numerator=str(d1))
OM=(1,-1,-1,-1,1,0),(-1,1,1,1,0,0),(1,1,0,1,-1,0),(0,0,1,0,0,1),(-1,0,0,0,0,1),(1,0,0,-1,0,-1),(0,-1,0,-1,1,0),(1,0,0,0,1,-1),(0,1,1,1,0,1),(-3,0,2,1,0,1),(0,1,0,0,0,0),(1,0,-1,0,0,0),(-1,2,2,1,0,1),(-1,0,0,1,0,2),(-1,-1,-1,0,-1,1);Ik=G;c=G
def AJ(m):
	B=[A[:]for A in m];H=1;D=1
	for A in C(6):
		if B[A][A]==0:
			for E in C(A+1,6):
				if B[E][A]:B[A],B[E]=B[E],B[A];D=-D;break
			else:return 0
		I=B[A][A];J=B[A]
		for K in C(A+1,6):
			F=B[K];L=F[A]
			for G in C(A+1,6):F[G]=(F[G]*I-L*J[G])//H
		H=I
	return D*B[5][5]
def _b(a,b):
	if T.gcd(*a,*b)>1:return K
	global Ik,c
	if c is G:
		if Ik is G:
			H=[[[1 if B==A else 0 for B in C(6)]for A in C(6)]for A in C(6)];Q=0
			for E in C(1,6):
				H[E][0]=H[0][E]
				for R in C(E,6):H[E][R]=H[R][E]=OM[Q];Q+=1
			Ik=H
		H=Ik;c=[[[H[C][A][B]for C in C(6)]for B in C(6)]for A in C(6)]
	S=c;V=gu;O=[[V(a,S[A][B])for B in C(6)]for A in C(6)];P=[[V(b,S[A][B])for B in C(6)]for A in C(6)];N=T.gcd(AJ(O),AJ(P))
	if N==1:return J
	A=[[A%N for A in A]for A in O+P]+[[N if B==A else 0 for B in C(6)]for A in C(6)]if N else O+P;Y=B(A);L=0
	for I in C(6):
		while J:
			M=[B for B in C(L,Y)if A[B][I]]
			if not M:return K
			if B(M)==1:
				D=M[0]
				if D!=L:A[L],A[D]=A[D],A[L]
				if U(A[L][I])!=1:return K
				L+=1;break
			D=F(M,key=lambda i:U(A[i][I]))
			if A[D][I]<0:A[D]=[-A for A in A[D]]
			Z=A[D][I];d=A[D]
			for E in M:
				if E==D:continue
				W=A[E];e=W[I]//Z
				for X in C(I,6):W[X]-=e*d[X]
	return J
AP={A:(1<<A,1<<A-1,(1<<A)-1,A,2*A,3*A,4*A,5*A)for A in(32,44,88)}
def Mk(a,b,S=44):
	B,F,G,C,Q,R,T,U=AP[S];A=(a[0]+(a[1]<<C)+(a[2]<<Q)+(a[3]<<R)+(a[4]<<T)+(a[5]<<U))*(b[0]+(b[1]<<C)+(b[2]<<Q)+(b[3]<<R)+(b[4]<<T)+(b[5]<<U));v=[]
	for _ in range(10):
		p=A&G
		if p>=F:p-=B;A+=B
		v.append(p);A>>=C
	v.append(A)
	for i in range(10,5,-1):
		if(m:=v[i]):v[i-1]+=2*m;v[i-2]-=m;v[i-3]-=2*m;v[i-4]+=4*m;v[i-5]-=3*m
	return tuple(v[:6])

def _v7000_box_delta(r, n_samples=512):
    import random
    LN=globals()['L'];XV=globals()['x'];TRUE=globals()['J']
    dat=load_data();J=dat[CM];t4=dat[Aj];c0=r['geometry']['log2_V'];l_vol=2.**c0
    n=(c0-(J['log2_V0']+log2(J['frac_reg'])))/12.;A1=t4[A9];bM=t4['GB'];dE=Lr(A1);dF=Lr(bM);dG=bM[0][0]/A1[0][0]
    ac=J['ra0']*2.**n;ad=J['rb0_ga']*2.**n;c2=ad*sqrt(dG);aL=ac*sqrt(.85);dH=c2*sqrt(.85)
    aM=(1./6.)*(pi**3/6.)*aL**6/sqrt(dE);b4=.5*(pi**3/6.)*dH**6/sqrt(dF);bD=1./r['pool']['frac_reg'];ag=1./J['frac_reg_trunc'];ratio=b4/aM
    rng=random.Random(20261228);import stor_bound as SB;G=SB.G;R2=1764.*295.24**2*float(SB.Hx);Rb2=.85*R2/1000.
    L=[[0.]*6 for _ in range(6)];D=[0.]*6
    for i in range(6):
        D[i]=float(G[i][i])-sum(L[i][q]*L[i][q]*D[q] for q in range(i));L[i][i]=1.
        for j in range(i+1,6):L[j][i]=(float(G[j][i])-sum(L[j][q]*L[i][q]*D[q] for q in range(i)))/D[i]
    pts=[]
    for _ in range(n_samples):
        g=[rng.gauss(0,1) for _ in range(6)];rad=(rng.random()**(1./6.))/sqrt(sum(x*x for x in g));y=[g[i]*rad*sqrt(Rb2/D[i]) for i in range(6)];x=[0.]*6
        for i in range(5,-1,-1):x[i]=y[i]-sum(L[j][i]*x[j] for j in range(i+1,6))
        pts.append(x)
    G3=[[float(G[i][j]) for j in range(3,6)] for i in range(3,6)]
    def inv(a):
        n=len(a);z=[list(map(float,a[i]))+[float(i==j) for j in range(n)] for i in range(n)]
        for i in range(n):
            p=max(range(i,n),key=lambda j:abs(z[j][i]));z[i],z[p]=z[p],z[i];v=z[i][i];z[i]=[x/v for x in z[i]]
            for j in range(n):
                if j!=i:
                    v=z[j][i];z[j]=[z[j][q]-v*z[i][q] for q in range(2*n)]
        return [row[n:] for row in z]
    inv_free={m:([i for i in range(3) if m>>i&1],inv([[G3[i][j] for j in range(3) if m>>j&1] for i in range(3) if m>>i&1])) for m in range(8)}
    def qb(v):return 1000.*sum(G[i][i]*v[i]*v[i]+sum(2.*G[i][j]*v[i]*v[j] for j in range(i+1,6)) for i in range(6))/R2
    def dq(b,ks,g):
        fl=floor;l0=l1=l2=h0=h1=h2=0.
        if ks[0]!=1:_ba=fl(b[3]/ks[0])*ks[0];l0=_ba-b[3];h0=l0+ks[0]-1.
        if ks[1]!=1:_ba=fl(b[4]/ks[1])*ks[1];l1=_ba-b[4];h1=l1+ks[1]-1.
        if ks[2]!=1:_ba=fl(b[5]/ks[2])*ks[2];l2=_ba-b[5];h2=l2+ks[2]-1.
        lo=(l0,l1,l2);hi=(h0,h1,h2);g0,g1,g2=g;best=float('inf');G=G3
        for mask in range(8):
            ids,iv=inv_free[mask];fixed=[i for i in range(3) if not(mask>>i&1)];nf=len(fixed);ni=len(ids)
            for bits in range(1<<nf):
                x=[0.]*3
                for q,i in enumerate(fixed):x[i]=hi[i] if bits>>q&1 else lo[i]
                if nf==0:rhs=[-g[i] for i in ids]
                elif nf==1:_f0=fixed[0];rhs=[-g[i]-G[i][_f0]*x[_f0] for i in ids]
                elif nf==2:_f0,_f1=fixed;rhs=[-g[i]-(G[i][_f0]*x[_f0]+G[i][_f1]*x[_f1]) for i in ids]
                else:rhs=[-g[i]-(G[i][0]*x[0]+G[i][1]*x[1]+G[i][2]*x[2]) for i in ids]
                if ni==1:_i0=ids[0];x[_i0]=iv[0][0]*rhs[0]
                elif ni==2:_i0,_i1=ids;_r0,_r1=rhs;_v0,_v1=iv;x[_i0]=_v0[0]*_r0+_v0[1]*_r1;x[_i1]=_v1[0]*_r0+_v1[1]*_r1
                elif ni==3:_i0,_i1,_i2=ids;_r0,_r1,_r2=rhs;_v0,_v1,_v2=iv;x[_i0]=_v0[0]*_r0+_v0[1]*_r1+_v0[2]*_r2;x[_i1]=_v1[0]*_r0+_v1[1]*_r1+_v1[2]*_r2;x[_i2]=_v2[0]*_r0+_v2[1]*_r1+_v2[2]*_r2
                if any(x[i]<lo[i]-1e-7 or x[i]>hi[i]+1e-7 for i in ids):continue
                x0,x1,x2=x;val=1000.*(2.*(g0*x0+g1*x1+g2*x2)+((x0*G[0][0])*x0+(x0*G[0][1])*x1+(x0*G[0][2])*x2+(x1*G[1][0])*x0+(x1*G[1][1])*x1+(x1*G[1][2])*x2+(x2*G[2][0])*x0+(x2*G[2][1])*x1+(x2*G[2][2])*x2))/R2
                if val<best:best=val
        return best
    qbs=[qb(b) for b in pts];gs=[[sum(G[i+3][j]*b[j] for j in range(6)) for i in range(3)] for b in pts];den=sum(min(.85,max(0.,1.-q))**3 for q in qbs)
    def dead(ks):return sum(min(.85,max(0.,1.-max(0.,q+dq(b,ks,g))))**3 for b,q,g in zip(pts,qbs,gs))/den
    ir_mbit=1000./(h*2.**r['exp_run']*log(2.));mbit_ir=l_vol*ir_mbit
    e5=63./64.;aD=Il;fm=_PP.W22_DEAD_VOL_FRAC;bH=_PP.W22_DEAD_A_FRAC;dt=_PP.W21_B15_BLD
    def old_rl(lo,hi):
        tot=0.
        for a,b,gn,hn,_ in _PP.cY:
            c0,c1=max(lo,a),min(hi,b)
            if c1>c0:
                gc=(8.*_PP.cl[gn][3]+_PP.cl[hn][3])/9.;cs=_PP.c_[gn]+.875*_PP.c_[hn];tot+=e5*Hh*ag*gc*log(c1/c0)*(aD*di+.06)+A0*(2.**Q(c1)-2.**Q(c0))*aM*(CO+2.+J1*cs-bH*(CO+2.))/l_vol
        for a,b,_,_,gc,gb,gl in _PP.W32_B15_ANG_TIERS:
            c0,c1=max(lo,a),min(hi,b)
            if c1>c0:tot+=e5*Hh*ag*gc*log(c1/c0)*(aD*di+.06)+A0*(2.**Q(c1)-2.**Q(c0))*(gb*_PP.W32_U_F8+gl*_PP.W32_U_8T)*aM/l_vol
        for a,b,rate,sc in ((35.75,38.5,aD*di+.06,_PP.MY(J,g0)),(38.5,39.5,W15_B15_APP_C3*di+.06,_PP._ee(J,g6))):
            c0,c1=max(lo,a),min(hi,b)
            if c1>c0:tot+=e5*(1.-fm)*Hh*ag*log(c1/c0)*rate+(1.-bH)*A0*(2.**Q(c1)-2.**Q(c0))*sc*aM/l_vol
        return tot*mbit_ir
    def old_ev(lo,hi):
        if hi<=27.75:return .5*A0*(2.**Q(hi)-2.**Q(lo))*(dt*b4*XV)*ir_mbit
        ev=.5*A0*(2.**Q(hi)-2.**Q(lo))*(dt*b4)*(.1684 if lo>=38.5 else 1.)*ir_mbit;eq=.5*A0*(2.**(2.*hi)/(2.*hi*LN-1.)-2.**(2.*lo)/(2.*lo*LN-1.))
        if lo>=38.5:eq/=3.
        return ev+(_PP.NA(TRUE,TRUE,g1)*2.*eq+ET*eq*2.)*ir_mbit
    methods=((.6881,CO+2.+J1*(5941.+.875*955.2),aD*di+.06,TRUE),(.6958,CO+2.+J1*(2017.6+.875*286.2),aD*di+.06,TRUE),(.7024,CO+2.+J1*(955.2+.875*286.2),aD*di+.06,TRUE),(.7260,CO+2.+J1*(286.2+.875*34.2),aD*di+.06,TRUE),(.7783,147.8*_PP.W32_U_F8+40.1*_PP.W32_U_8T,aD*di+.06,TRUE),(.8157,35.5*_PP.W32_U_F8+8.3*_PP.W32_U_8T,aD*di+.06,TRUE),(.8725,4.4*_PP.W32_U_F8+7.7*_PP.W32_U_8T,aD*di+.06,TRUE),(1.-fm,(1.-bH)*1.7045,aD*di+.06,False))
    cfg=((19.,21.25,(1,2,2),1),(21.25,23.25,(2,2,2),2),(23.25,25.25,(2,4,2),2),(25.25,27.75,(2,4,2),3),(27.75,31.,(2,4,2),4),(31.,33.5,(2,4,2),5),(33.5,35.75,(1,1,4),7),(35.75,37.,(1,1,4),7),(37.,38.5,(1,1,4),7),(38.5,39.5,(1,1,8),7))
    drl=dev=0.;bands=[]
    for lo,hi,ks,mi in cfg:
        dr=dead(ks);prod=ks[0]*ks[1]*ks[2];gc,sc,rate,rad=methods[mi];gc=min(1.-fm,gc*(dr if rad else 1.));rl=(e5*Hh*ag*gc*log(hi/lo)*(17/(2.*prod))+A0*(2.**Q(hi)-2.**Q(lo))*sc*(b4/prod)/l_vol)*mbit_ir
        if hi<=27.75:lin=.5*A0*(2.**Q(hi)-2.**Q(lo))*(dt*b4*XV)*ir_mbit;snp=0.
        else:
            lin=.5*A0*(2.**Q(hi)-2.**Q(lo))*(dt*b4)*(.1684 if lo>=38.5 else 1.)*ir_mbit;eq=.5*A0*(2.**(2.*hi)/(2.*hi*LN-1.)-2.**(2.*lo)/(2.*lo*LN-1.))*(1./3. if lo>=38.5 else 1.);snp=(_PP.NA(TRUE,TRUE,g1)*2.*eq+ET*eq*2.)*ir_mbit
        ev=lin*(2.*prod/ratio)+snp*2.;a=drl;b=dev;drl+=rl-old_rl(lo,hi);dev+=ev-old_ev(lo,hi);bands.append({'lo':lo,'hi':hi,'ks':ks,'dead_ratio':round(dr,12),'d_rl':round(drl-a,12),'d_ev':round(dev-b,12)})
    return drl,dev,ir_mbit,mbit_ir,bands


def _v7000_witness_delta(r,mbit_ir):
    dat=load_data();l_vol=2.**r['geometry']['log2_V'];bD=1./r['pool']['frac_reg'];slab_means=dat['v7000_9d']['baseline_slab_means']
    cl=dat['w23_clat'];bounds=[(39.,41.),(41.,41.5)]+[(41.5+s*(26.25/24),41.5+(s+1)*(26.25/24)) for s in range(24)]+[(67.75,68.25)];off=0;clat_means=[]
    for nh in cl['nds']:clat_means.append(sum(x[0]+_PP.HT*x[3] for x in cl['rows'][off:off+nh])/nh);off+=nh
    costs=tuple(dat['v7000_9d']['slab_costs']);bits=tuple(sum(x[1]) for x in _PP._Z9_Q[:11])+(24,23,22);dhl=dlut=0.;cone=0.
    for i,(cost,nbit) in enumerate(zip(costs,bits)):
        lo=39.5+i;hi=lo+1.;old_mean=slab_means[i] if i<11 else clat_means[next(j for j,(a,b) in enumerate(bounds) if a<=lo+.5<=b)];cost_live=cost+(35/(2.*16)-1.0005);dhl+=log(hi/lo)*(cost_live-old_mean)*bD*mbit_ir;cnt=2.*JV*(2.**Q(hi)-2.**Q(lo));lut=cnt*((1<<nbit)*320.+64.*5e5)/l_vol
        if i<11:old=cnt*((1<<sum(_PP._Z9_Q[i][1]))*320.+64.*5e5)/l_vol
        else:
            o=next(j for j,aH in enumerate(_PP.IM) if lo+.5<=aH);old=cnt*_PP.W22_PT16_IR[o]/l_vol
        dlut+=(lut-old)*mbit_ir;cone+=cnt*204./l_vol
    eb_cost=tuple(dat['v7000_9d']['eb_costs']);eb=0.
    for j,cost in zip(range(13,20),eb_cost):
        lo,hi=bounds[j];old=clat_means[j];new=min(old,cost);eb+=log(min(68.25,hi)/max(50.5,lo))*(new-old)*bD*mbit_ir
    return dhl,dlut,eb,cone


def compute_ledger(track='bn254-gt-dlp',use_db=J,c_tail_z6=G,cap_scale=A,strict_per_owner=J,swar_probe=G,srt_g_cap=G,use_thm_a1=J):
    r=_compute_ledger_w59(track=track,use_db=use_db,c_tail_z6=c_tail_z6,cap_scale=cap_scale,strict_per_owner=strict_per_owner,swar_probe=swar_probe,srt_g_cap=srt_g_cap,use_thm_a1=use_thm_a1);import stor_bound as SB;packing=SB.slab9d();drl,dev,ir_mbit,mbit_ir,bands=_v7000_box_delta(r);dhl,dlut,eb,cone=_v7000_witness_delta(r,mbit_ir)
    pc=dict(r['per_cell']);bD=1./r['pool']['frac_reg'];strip8=.03*log(53.5/39.5)*bD;strip16=strip8*packing['avg_cross16']/packing['avg_cross8'];pc['rep_lo']=round(pc['rep_lo']+drl/mbit_ir+strip16,12);pc['lat_b2']+=(dhl+eb)/mbit_ir;pc['lat_lll']+=dlut/mbit_ir+cone;keys=('rep_lo','occ_sb','hi_ap','lat_b2','lat_lll','scan_zero','cof');pc['total']=sum(pc[k] for k in keys);r['per_cell']=pc
    rows=dict(r['rows']);rows['collection']=gn(2.**r['geometry']['log2_V']*pc['total']/2e4);rows['lists']=gn(2.**rows['lists']+dev/(ir_mbit*h));r['rows']=rows;r['exp_run']=gn(H(2.**a for a in rows.values()));cZ=go(r['exp_run']*1e9)/1e9;r['exp_run_decl']=f'{cZ:.9f}';aZ=r['K_gate'];d0=gn(A+M(O(aZ,2**64))*2.**cZ);d1=go(d0*1e9);r['claim_exact']=d0;r['score_numerator']=str(d1);r['geometry']['slab9d']=dict(packing,box_bands=bands,box_d_rl_mbit=round(drl,12),box_d_ev_mbit=round(dev,12),slab_d_hl_mbit=dhl,slab_d_lut_mbit=dlut,eb9_mbit=eb,box3d_worst_ir=17,slab9d_worst_ir=35,cone_worst_ir=204,cone_ir_per_cell=cone,strip16_ir=strip16,wg25=False);return r
