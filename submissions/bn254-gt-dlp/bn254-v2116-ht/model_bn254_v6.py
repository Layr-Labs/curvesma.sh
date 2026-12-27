Af='operator';Ae='functools';AQ=round;AF=tuple;o=bool;j=getattr;AA=None;a=False;y=1.;AI=reversed;BE=AF;k=range;AR='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ';CI='mem_1own';CJ='log2_Ns_cap';C5='emitter_log2';C6='score_node_log2';CK='n_total';CL='nonprim_bins';At='bins_b62';CM='pool_quad';CN='descent';A3=AI;BF='n_nonprim_in';n='large';m='sieve';AK='large_sf';t='sieve_sf';BG='bins';BH=complex;Aj='t4_geom';AO=sorted;A8='n_prim_in';A9='GA';Y='large_geo';X='sieve_geo';z='EMB_ZK';A2=enumerate;S='small';p=BE;d='x4';q=all;V=int;W=dict;U=abs;J=True;N=AQ;M=float;K=a;I=pow;H=sum;F=min;G=AA;E=max;D=.0;B=len;A=y;C=k;import base64 as Au,json,lzma as AT,math as T,random,sys;from math import log,log2,exp,sqrt,ceil,floor,pi,log1p,gamma;from fractions import Fraction as O;from decimal import Decimal as e,localcontext as Ag;from collections import Counter;from array import array;from pathlib import Path;import descent_bn254_v6 as DESC;L=T.log(2.);EE=.5772156649015329;h=2e4;_g=0x44e992b44a6909f1;_q=36*_g**4+36*_g**3+24*_g**2+6*_g+1;_U=36*_g**4+36*_g**3+18*_g**2+6*_g+1;_f=[3,-4,0,2,1,-2,1];_l=[0,-2,-1,0,1,-1]
def AL(u=_g):return[(u+1)*B+(2 if A==0 else 0)for(A,B)in A2(_l)]
Jg=AL(_g);Ij=[9,-4,-5,1,3,-2];_w=[[3,0,0,0,0,0],[0,3,0,0,0,0],[9,-4,-5,1,3,-2],[0,2,1,-2,0,1],[6,1,-1,-1,3,-1],[-6,6,6,0,-3,3]];_y={8:[1,0,0,0,0,0],6:[8,-10,-5,0,5,-5],4:[30,-12,-6,0,6,-6],2:[-4,14,7,0,-7,7],0:[-5,4,2,0,-2,2]};LT=D;EF=.683542;Mi=-.995;Mg=-1.026+.08;A4=G;Z=G;Ix=G;Ia=DESC.Ia;Ah={B:A for(A,B)in A2(AR)}
def MO(s):
	B=s.startswith('-');A=0
	for C in s[1:]if B else s:A=A*62+Ah[C]
	return-A if B else A
Ai=bytes((A-33)%256 for A in C(256))
def b94d(s):D=s[0]-33;A=s.translate(Ai);F=V.to_bytes;E=b''.join(F((((((((((A[B]*94+A[B+1])*94+A[B+2])*94+A[B+3])*94+A[B+4])*94+A[B+5])*94+A[B+6])*94+A[B+7])*94+A[B+8])*94+A[B+9])*94+A[B+10],9,'big')for B in C(1,B(A),11));return E[:-D]if D else E
from pt_pop import _u11
def load_data():
	K='after_by_set';L='abs_lens';M='bins_hdr';global A4
	if A4 is G:
		V=Path(__file__).resolve().parent/'c6_data.b85';W,e,C=AT.decompress(b94d(V.read_bytes())).partition(b'\n');A4=json.loads(W.decode());import boot_dp as N;D=N.load();D['off_hi']=E(B for A in D['rec']for B in A[3])/1e2+A;D['primes16']=list(_j(1<<16));D['ng_hi']=N.MA();A4[CN]['boot_dp']=D;H=A4[CM]
		if M in H and BG not in H:
			B,X=H[M];Y=C[:B-1];Z=C[B-1:2*B-1];a=C[2*B-1:3*B-1];b=C[3*B-1:4*B-1];O=X;P=[]
			for F in k(B):
				if F:O+=Y[F-1]*50
				Q=a[F]|b[F]<<5;P.append([O/1e2,(Z[F]*50+42325)/1e2,Q,Q])
			H[BG]=P;I=A4['adaptive_h5']
			if L in I and K not in I:
				R=I[L];S=sum(R);c=C[4*B-1:];d=[[c[B*S+A]for B in k(7)]for A in k(S)];J=0;T=[]
				for U in R:T.append(d[J:J+U]);J+=U
				I[K]=T
		_u11(A4,C)
	return A4
def AV(n):
	if not n:return'0'
	A=n<0;n=-n if A else n;B=[]
	while n:n,C=divmod(n,62);B.append(AR[C])
	return('-'if A else'')+''.join(AI(B))
def It():
	global Z
	if Z is G:
		B=b94d((Path(__file__).resolve().parent/'c6_witnesses.b85').read_bytes());Z=json.loads(AT.decompress(B[4572:],format=AT.FORMAT_RAW,filters=[{'id':AT.FILTER_LZMA2}]).decode());A=V.from_bytes(B[:4572],'little');D=[];E=(1<<254)-1
		for K in C(24):D.append([' '.join(AV(A>>254*B&E)for B in C(6)),'']);A>>=1524
		Z['boot']=D
	return Z
import pt_pop as _PP;from pt_pop import W16_AL,W16_AN,W17_PT16_CUTS,W17_PT16_IR,W17_AL,W17_AN,W19_Q14,W19_P14,W19_G14_CRT,W19_G14_PK,W19_B1_T,W19_NOP,W20_CLAT,W20_CLAT_39,W20_CLAT_NOPP3I,W20_CLAT_NOPP3I_39;Il=1.251;CO=32.7;Jf=21.15;Lu=64.;EG=3.5;EH=7.05;EI=2.84;DA=6.55;EJ=7.25;EL=5.25;EN=5.25;EO=3.25;Lj=.208;EP=167.;F0_67_ON=J;LA_MONT4_ON=J;DB=8;Lt=773./4096.;C_LIST_B1=5.78;Ma=14.76;J1=4.13;P_B1_SPLIT=29.;Km=423;Jx=256;KH=.738;JY=359.;Kl=12;Jw=32;Ls=.89;JX=12.;L1=.718;EQ=y;ER=y;BM=1;ES=21.9;ET=4.75;EU=2.75;EV=.6;w=();J6=y;BN=D;C_LAT_EMIT=4.945;C_LAT_APPLY=1.26;C_LAT_LEAF=C_LAT_EMIT+C_LAT_APPLY;Av=9.3;PT_ON=J;PT_FB_EXC=.029;EW=2.**40;DF=D;AS=46;BO=3e1*M(1<<59);EX=47;l=M(0xa291ebe1c66e);Ak=38;EY=M(1<<Ak);Aw=64;Ie=.025;Ax=8;EZ=D;KI=2.**26.75;C_LAT_LLL_HEB3=174e4;C_LAT_EXC_HEB3=185e3;W4_B65_ON=J;W4_S2_HEB3_ON=J;W4_S2_TIER_AD_ON=J;W4_NTT_R8_ON=J;W4_PT_DIET_ON=J;W4_D1_ENUM_ON=J;W5_S2_V3_PT58_ON=J;W5_MONT_CIOS_ON=J;W5_S4_LLL_HEB3_ON=J;W5_BOOT_K2_5G_ON=J;W5_S4_DAG_REOPT_ON=J;W6_FB_REAL_ON=J;W6_SPLIT_BDAY_ON=J;W6_MISC_ITEMIZED_ON=J;W6_BOOT_SVP_LLL_ON=J;W7_LA_ITEMIZED_ON=J;W7_LA_4CAPS_ON=J;W7_CHI_ITEMIZED_ON=J;W7_BOOT_W6_K2_ON=J;W8_B655_E666_ON=J;W8_HT16K_ON=J;W8_BITEXACT_AA_ON=J;W8_BOOT_ITEMIZED_ON=J;W9_B15_SPLIT_ON=J;W9_CSRT_COF_ON=J;W9_PT_FLAT3L_ON=J;W10_EMIT8_CHERNOFF_ON=J;W10_W10B_BTAB_ON=J;W10_COF_4ARY_ON=J;W10_BOOT_LLL_ON=J;W11_B1_BLD_LS64_ON=J;W11_DMR_B9FUSE_ON=J;W11_COF_B15_ON=J;W12_DMR_V13_ON=J;W12_SCANZERO_JV_ON=J;W12_COF_B15_ON=J;W13_BOOT_ON=J;W13_S2_LLL_ON=J;W13_POLX_1B_ON=J;W13_SCANZERO_B1RUN_ON=J;W13_MINOR_HARVEST_ON=J;C_LAT_LLL_HEB3_W13=605e3;W13_SCANZERO_B1RUN_LT=.216;W14_HIRES_PT3L_ON=J;W14_COF_WRAP_BARRETT_ON=J;W15_2Z_PT3L_ON=J;W15_COF_B15_ON=J;W15_B15_SZ12=5.8;W15_B15_SZ3=6.;W15_B15_APP_C3=742./384.;W15_TR8_U1=5.;W15_R3_PEN=20.;W16_DL3_BLD_ON=J;W16_COF_B15_ON=J;W16_B15_BLD=2.695;W16_PW_Z=3.95;W16_B15_SZ12=5.7;W17_16T_T3S12_ON=J;W17_SZ_4D_ON=J;W17_COF_B15_ON=J;W17_SZ_4D_LT=.202;W18_DL3_UPPER_ON=J;W18_B15_FOLD_ON=J;W18_B1_2SIDED_ON=J;W18_COF_G10_ON=J;W18_COF_NTT_LLL_ON=J;W18_BOOT_LLL_ON=J;W18_B15_SZ12=4.6;W18_B15_SZ3=4.5;W18_B15_SNAP=2.58;W18_B15_BLD=2.74;W18_B1_P_SPLIT=28.5;W18_KM=471;W18_JX_B=235;W18_KL=60;W18_JW=59;W18_KH=(8.*.718+.8065)/9.;W18_LS=(8.*.79+.8765)/9.;W18_JY=396.8;W18_JX=53.525;W18_MPRIME_Q=AF(A*3*(1<<51)+1 for A in(158,153,145,139,132,127,103,73,68,62));W18_MPRIME_P={A:T.prod(W18_MPRIME_Q[:A])for A in(9,10)};W18_AL={9:455.,10:548.};W18_NTT_V=1.725;W18_NTT_ZP=3.09;W18_NTT_OP=3.15;C_LAT_LLL_HEB3_W18=49e4;W19_POLX2B_ON=J;W19_B1_MULTITIER_ON=J;W19_COF_G14_ON=J;W19_SM_FAST_ON=J;W19_SPLIT_FAST_ON=J;W19_LA_TAIL_ON=J;W19_GTREE_FB_ON=J;W19_FB_ARTIN_ON=J;W20_B2_PP3I_ON=J;W21_UBOWL_66_66P5_W137_ON=J;W21_DMR_SYM_2DPT_ON=J;W21_B15_TILE8_ON=J;W20_B15_UNFOLD_P2_ON=J;W20_COF_NORM_ON=J;W20_COF_LEAF_ON=J;W20_SCANZERO_ON=J;W19_LA_TAIL_Z6=292.;W19_SM_REL_IR=8e6;W19_FB_BITS=14.25;W19_P_CUT=32.25;_ct=lambda:W19_LA_TAIL_Z6 if W19_LA_TAIL_ON else 364.;Ea=4.83371;Eb=4.75907;_7=.250946;Ec=.2395;Ed=2e1/3.;Ee=19./3.;Ef=4.25;Eg=4.89432;Eh=4.8153;_8=.293283;Al={4:96.,5:146.,6:205.,7:28e1,8:362.};An={4:146.,5:203.,6:27e1,7:352.,8:442.};Ei=8e1/9.;Ej=422./54.;Ek=742./384.;El=13.;En=5.50228;Eo=5.38474;_6=5.39233;_2=5.28538;Ep=.0023;W10_MPRIME_Q=AF(A*3*(1<<51)+1 for A in(158,153,145,139,132,127,103,73));W10_MPRIME_P={A:T.prod(W10_MPRIME_Q[:A])for A in(3,4,5,6,7,8)};Ao={3:69.,4:168.,5:227.,6:3e2,7:379.,8:475.};Ap={4:156.,5:212.,6:278.,7:309.,8:44e1};W10_MUL_C={};W10_N4_C={};W9_B15_P_WH=37.;W9_B15_P_C3=39.;W9_B15_P_LAT=41.;W9_B15_BLD=2.7172;Eq=3.15;W9_B15_APP_C3=2.;Er=5.82328;Es=5.67476;CP=55.;CQ=58.;CR=61.5;CS=63.5;W9_MPRIME_Q=AF(A*3*(1<<51)+1 for A in(337,304,298,288,287,283,269,259));W9_MPRIME_P={A:T.prod(W9_MPRIME_Q[:A])for A in(4,5,6,7,8)};Ar={4:2e2,5:282.,6:366.,7:462.,8:576.};As={4:185.,5:26e1,6:34e1,7:424.,8:535.};C_LAT_EXC=2.**25.79;PT_CERT_IR=36864.;PT_SPLIT=58.;PT_BUILD_IR=2e8;_z=8e6;F2_STAGE_ON=J;F2_B1=62.;BP=198;F2_KS2=2;BQ=50;CT=51;Jc=.85;KD=.85;K2=2;N8=256;Jr=y;_WKF=512./729.;x=125./27.;CU=8.;C_UNIT_5=5.87;LI=42.;TG_CSR_ON=J;C_M4_TG=18.5;C_SCALE_TG=22.45;L3=813e1;MM=1666e1;Et=264e2;C_SB=68e3;Eu=2.**23.45;Ev=2.**22.12;A0=1.001;Ew=2.;AU,Ay,Az,r,s,AM,AE=8.5,12e2,504.,67108864,2.,3.,32768.;AY=69.75,119.,9e1,151.5,371.,139.25,271.5;u=512.;AZ,A_,B1,B3,B4=70368744177664.,56,33024.,67108864.,576;B5,B6=112.,84.;Oe=19.5;Kn=3.3e-07;MK=3.3e-07;NC27=_PP.W21_NC27;Ex=.999998;NP=A;TEXC_REL=2.**-22;B7=6.;LLA_ON=J;A6=J;Ey=J;SM_CRT_ON=J;CANON_EXACT_ON=J;MC=10.4;Kk=y;B8=D;Ez=112.;DS=28.;E_=97.;F0=4e1;CV=27e1;CX=.0078125;B9=2.**80;BB=2.**80;BC=2.**80;BT=2.**78;KP=69456896.;OP=W(_PP.W21_OP);R=G
def AW(kmax=42,nt=280):
	with Ag()as N:
		N.prec=220;I,O=e(0),e(1);F=[G,[O]+[I]*(nt-1)]
		for J in C(2,kmax+1):
			K,A=F[J-1],[I]*nt
			for D in C(nt-1):A[D+1]=(K[D]+D*A[D])/(J*(D+1))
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
	if B(A1)<65536:A1[u]=C
	return C
b=G
def rho_tab_1024():
	global R,b
	if b is not G:return b
	if R is G:R=AW()
	F=R;B=[A]*1025
	for H in C(2,42):
		I=F[H]
		for J in C(1,1025):
			K=(1024-J)/1024.;E=D
			for L in I:E=E*K+L
			B.append(E if E>D else D)
	B.append(rho(41.+A/1024.));b=B;return B
def Ki(u):
	if u<=A:return A
	D=rho_tab_1024();E=u*1024.;C=V(E)
	if C+1>=B(D):return rho(u)
	return D[C]+(E-C)*(D[C+1]-D[C])
def Kh(u,t):A=rho(u);return rho(u-t)/A if A>D else D
def _j(n):
	B=bytearray(b'\x01')*(n+1);B[:2]=b'\x00\x00'
	for A in C(2,V(sqrt(n))+1):
		if B[A]:B[A*A::A]=b'\x00'*((n-A*A)//A+1)
	return[A for A in C(2,n+1)if B[A]]
def v(weights,normalizer,length):
	H=weights;J=T.sumprod;A=length;K=[A*H[A]for A in C(A,-1,-1)];G=[exp(-normalizer)]+[D]*A;B=1
	while B<=A and H[B]==D:B+=1
	F=A
	while F>=B and H[F]==D:F-=1
	if B>A:return G
	for E in C(B,A+1):I=0 if E<=F else E-F;G[E]=J(K[A-(E-I):A-B+1],G[I:E-B+1])/E
	return G
class Retention:
	def __init__(A,B_bits,X_bits,prime_min=2**14,step=.25,max_bits=600,tilt=.05,explicit_bits=14,power_terms=8,odd=1):
		c='_sf';d='_geo';U=tilt;W=prime_min;I=X_bits;O=B_bits;G=step;A.B,A.X,A.minimum,A.step=O,I,W,G;A.tilt,A.length=U,ceil(max_bits/G);A.names=S,X,Y,t,AK;P={B:[D]*(A.length+1)for B in A.names};B=Counter();Q=F(M(explicit_bits),O)
		for e in _j(V(2**Q)-1)[odd:]:
			R=log2(e);f=N(R/G);T=exp(U*f*G-L*R);k=[(S,K)]if e<W else[((m if R<I else n)+d,K),((m if R<I else n)+c,J)]
			for(g,h)in k:
				B[g]+=log1p(T)if h else-log1p(-T);Z=T
				for a in C(1,A.length+1):
					i=a*f
					if i>A.length:break
					P[g][i]+=(-1 if h and a%2==0 else 1)*Z/a;Z*=T
					if Z<1e-25:break
		def b(left,right,pref):
			J=right;E=pref;F=left
			if F>=J:return
			H=G/4.;M=ceil((J-F)/H);H=(J-F)/M
			for V in C(M):
				K=F+(V+.5)*H;O=N(K/G)
				for D in C(1,power_terms+1):
					Q=D*O
					if Q>A.length:break
					I=exp(D*U*O*G-(D-1)*L*K)*H/(D*K)
					if I<1e-25:break
					W=-1 if D%2==0 else 1;X=((E,I),)if E==S else((E+d,I),(E+c,W*I))
					for(R,T)in X:B[R]+=T;P[R][Q]+=T
		j=log2(W);b(Q,F(j,O),S);b(E(Q,j),F(I,O),m);b(E(Q,I),O,n);A.weights,A.normalizers=P,{A:B[A]for A in A.names};l=[H(P[B][A]for B in(S,X,Y))for A in C(A.length+1)];A.denominator=v(l,H(B[A]for A in(S,X,Y)),A.length);A.selection_normalizer=exp(B[t]+B[AK]-B[X]-B[Y]);A._c={};A._ac={}
	def co(A,k):
		if k not in A._c:A._c[k]=v(A.weights[k],A.normalizers[k],A.length)
		return A._c[k]
	def two(A,n,a,b=9**9,win=G,sf=K):
		E=win;a=F(a,n)
		if a<0 or b<0:return D
		H=n,b,E,sf
		if H not in A._c:
			if H[1:]not in A._c:
				O=A.step;P=A.co(S);L=F(A.length,2048);I=[D]*(L+1);M=L
				while M>0 and P[M]<1e-22:M-=1
				for(N,Q)in A2(A.co(AK if sf else Y)[:F(b,L)+1]):
					if Q>1e-22 and(E is G or N*O<=E[2]or any(A.X*B-E[2]<=N*O<=E[1]*B+E[2]for B in C(1,E[0]+1))):
						for J in C(F(L-N,M)+1):I[N+J]+=Q*P[J]
				A._c[H[1:]]=I
			I=A._c[H[1:]];T=A.co(t if sf else X);K=array('d');J=D
			for R in C(F(n,B(I)-1)+1):J+=I[R]*T[n-R];K.append(J)
			A._c[H]=K
		K=A._c[H];return K[F(a,B(K)-1)]
	def cap(A,nb):return floor(ceil(nb)/log2(A.minimum))
	def at(B,nb,sl,sb=G):
		H=nb,sl,sb;C=B._ac.get(H)
		if C is not G:return C
		I=N(nb/B.step);K=(B.cap(nb)+1)/16.;L=B.selection_normalizer*B.two(I,floor((sl-K)/B.step),9**9 if sb is G else floor((sb-K-.125)/B.step),G,J)/B.denominator[I];C=E(D,F(A,L));B._ac[H]=C;return C
	def survivor_upper(A,nb,sl,ex=D,sb=G,lb=G,kmax=4):B=N(nb/A.step);C=floor((sl+ex)/A.step);return(A.two(B,C)if sb is G else A.two(B,C,floor((sb+.25)/A.step),(kmax,lb,(A.cap(nb)+2)/16.+.25)))/A.denominator[B]
def P(a):
	while B(a)>1 and a[-1]==0:a.pop()
	return a
def f(a,b,mod):
	D=B(a);E=B(b);A=[0]*(D+E-1)
	for F in C(D):
		G=a[F]
		if G:
			for H in C(E):
				I=b[H]
				if I:A[F+H]+=G*I
	A=[A%mod for A in A]
	while B(A)>1 and A[-1]==0:A.pop()
	return A
def Mp(a,b,mod):
	A=mod;a=[B%A for B in a];D=B(a)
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
def g(a,b,mod):
	A=mod;a=P([B%A for B in a]);b=P([B%A for B in b]);G=[0]*E(1,B(a)-B(b)+1);J=I(b[-1],-1,A)
	while B(a)>=B(b)and not(B(a)==1 and a[0]==0):
		D=B(a)-B(b);H=a[-1]*J%A;G[D]=H
		for F in C(B(b)):a[D+F]=(a[D+F]-H*b[F])%A
		P(a)
	return P(G),a
def K6(a,b,mod):
	A=mod;a=P([B%A for B in a]);b=P([B%A for B in b])
	while not(B(b)==1 and b[0]==0):a,b=b,Mp(a,b,A)
	C=I(a[-1],-1,A);return[B*C%A for B in a]
def JU(base,e,m,mod):
	E=base;A=mod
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
def i(f,mod):
	A=mod;f=P([B%A for B in f]);M=I(f[-1],-1,A);f=[B*M%A for B in f];N=[B*f[B]%A for B in C(1,B(f))]
	if B(K6(f,N,A))!=1:return
	H=[];F=[0,1];D=f[:];G=1
	while B(D)-1>=2*G:
		F=JU(F,A,D,A);J=F[:]+[0]*E(0,2-B(F));J[1]=(J[1]-1)%A;K=K6(J,D,A);L=B(K)-1
		if L>0:H.extend([G]*(L//G));D,O=g(D,K,A);F=Mp(F,D,A)
		G+=1
	if B(D)-1>0:H.append(B(D)-1)
	return AO(H)
def _0(f,mod):
	A=mod;L=random.Random(12345);f=P([B%A for B in f]);M=I(f[-1],-1,A);f=[B*M%A for B in f];N=B(f)<=7 and Mp(_f,f,A)==[0];H,D=[],[f]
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
def _R(a,b,mod):return[A%mod for A in LH(a,b)]
def _Q(a,e,mod):
	A=mod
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
def LG(a,mod):
	A=mod;G,D=[B%A for B in _f],P([B%A for B in a]);F,H=[0],[1]
	while not(B(D)==1 and D[0]==0):K,L=g(G,D,A);J=f(K,H,A);M=E(B(F),B(J));N=P([((F[C]if C<B(F)else 0)-(J[C]if C<B(J)else 0))%A for C in C(M)]);G,D,F,H=D,L,H,N
	O=I(G[0],-1,A);return([B*O%A for B in F]+[0]*6)[:6]
def Iu(coeffs_int):
	B=[[O(0)]*6 for A in C(6)];F=[O(A)for A in coeffs_int]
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
def verify_tower_algebra_and_crt():return __import__('verify_bn254_v6').verify_tower_algebra_and_crt()
def _a(T4=G):
	D=T4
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
	def B1(Mat,v):
		D=0
		for A in C(6):
			B=v[A]
			if B:
				D+=Mat[A][A]*B*B
				for E in C(A+1,6):
					if v[E]:D+=2*Mat[A][E]*B*v[E]
		return D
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
	BT=F(F(A[0]for A in A)for A in AX);BU=BF(c(D(1),AE[1]),BT);C1=c(g.ln(BU),AB);AZ=[BG(A)for A in A3[0]];A4=[BG(A)for A in A3[2]];BV=Z(O(AZ[0],A4[1]),O(AZ[1],A4[0]));C2=E(A.copy_abs()for A in h(A4[1],BV));C3=E(A.copy_abs()for A in h(A4[0],BV));Aa=V(ceil(M(T(T(c(C2,C3),D(2)),C1))))+2;C4={(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)};BW=0;Ax=D('1e9')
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
	def C6(vec):
		I=[H(vec[A]*_w[A][B]for A in C(6))for B in C(6)];B,A=[],I[:]
		for J in C(6):
			B.append(A)
			if J<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*_f[F]
				A=D
		G=U(AJ([[B[C][A]for C in C(6)]for A in C(6)]));assert G%729==0;return G//729
	C7=[A for A in AI if B1(A6,A)<=Bc];C8=[A for A in C7 if C6(A)==1];Bd=Am and Bc<B2 and set(C8)=={(1,0,0,0,0,0),(-1,0,0,0,0,0)};return W(ok=B6==B(AL)and B7==0 and B8==0 and B(AL)==382 and B9<1e-05 and Am and Az and Bd,zero_float_geom=J,sigma_inv_exact=J,max_order_dedekind_ok=Am,exact_frac_enum_ok=J,certified_interval_ok=Az,G_sym_rel_err=M(f"{B9:.2e}"),unit_index1_proved=Bd,global_hexagon_proof_ok=Az,eps_G_hi=N(M(AW),8),R2=R2)
def Q(log2x):C=log2x;B=C*L;return C-log2(B)+log2(A+A/B+2./(B*B))
def KG(lf,lg):A=2.**Q(lf)/6.;B=2.**Q(lg)/6.;C=(2.**(.5*lf)/(.5*lf*L)+2.**(.5*lg)/(.5*lg*L))/6.;return log2(A+B+C)
_v=161*(1<<53)+1,143*(1<<53)+1,140*(1<<53)+1;NTT3_54_PRIMES=108*(1<<54)+1,114*(1<<54)+1,127*(1<<54)+1;A7=1352820*(1<<40)+1,1352670*(1<<40)+1
def AB(m,t=A,d=A):
	K=25.76;G=83.2
	if m<=1:return G*d
	if m>1<<56:return d*Jb(m)if d>1 else 3.*Jb(ceil(m/2.))+2e1*m
	A=E(2,ceil(log2(m)));H=M(1<<A);N=44.2 if A>55 else 39.7 if A>54 else 28. if A==54 else K if A>=5 else 29.85 if A>=3 else 30.5;C=t*N*H*A+d*((15e1 if A>54 else G)*H+(u*H if H>r else D))
	if A>=3 and A-2<=54 and 3*(1<<A-2)>=m:I=3.*M(1<<A-2);B=A-2;O=39.7 if B>52 else 28. if B==52 else K if B>=5 else 29.85 if B>=3 else 30.5;C=F(C,t*O*I*B+d*((25e1 if B>52 else G+9e1)*I+(u*I if I>r else D)))
	if A>=4 and A-3<=51 and 5*(1<<A-3)>=m:J=5.*M(1<<A-3);L=A-3;P=K if L>=5 else 29.85 if L>=3 else 30.5;C=F(C,t*P*J*L+d*((G+121.)*J+(u*J if J>r else D)))
	return C
def Jb(M_prod):return AB(ceil(E(M_prod,A)))
def BR(M_prod):return Jb(M_prod)
def AG(n):return 6.*n*n+16.*n+2e1 if n<=16 else F(6.*n*n+16.*n+2e1,3.*AG((n+1)//2)+28.*n)
AC={}
def AX(M_prod,two=K):
	N=two;G=ceil(E(M_prod,A));T=G,o(N),o(W4_NTT_R8_ON);U=AC.get(T)
	if U is not AA:return U
	O=25.76;P=44.4;V=E(1,ceil(G/2.));I=5./3. if N else A;D=2. if N else A;C=AB(G,I,D)
	if V<=512:C=F(C,D*AG(V))
	X=A7[0]*A7[1]
	for W in(54,52,50,48,46,44):
		H=ceil(G*64./W)
		if H<=1<<40 and H*((1<<W)-1)**2<X:
			B=E(2,ceil(log2(H)));Q=16.*D*G;J=M(1<<B);Y=O if B>=5 else 29.85 if B>=3 else 30.5;C=F(C,2./3.*I*Y*J*B+D*(P*J+(u*J if J>r else .0))+Q)
			if B>=3 and 3*(1<<B-2)>=H:K=3.*M(1<<B-2);R=B-2;Z=O if R>=5 else 29.85 if R>=3 else 30.5;C=F(C,2./3.*I*Z*K*R+D*((P+6e1)*K+(u*K if K>r else .0))+Q)
			if B>=4 and 5*(1<<B-3)>=H:L=5.*M(1<<B-3);S=B-3;a=O if S>=5 else 29.85 if S>=3 else 30.5;C=F(C,2./3.*I*a*L*S+D*((P+81.)*L+(u*L if L>r else .0))+Q)
	AC[T]=C;return C
def AD(M_prod):return AX(M_prod,K)
def MQ(M_prod):return AX(M_prod,J)
KL=.3;Jd=.08;JV=.16;M2=.2
def Aa(lo,hi):return 1.000028*(2.**hi-(2.**lo if lo else 0))/L if lo==0 else 1.000028*2.**hi/L
def K4(lo,hi,cap=G):A=lo;C=KL if cap is G else cap;B=.5*hi;F=Aa(A,B)if not A or A<B else D;return F+C*Aa(E(A,B)if A else B,hi)
AH={};W9_MUL_C={};_QL={}
def A5(m,is_p=False):
	N=is_p;J=ceil(E(m,A));d=J,o(N);e=W9_MUL_C.get(d)
	if e is not G:return e
	f=E(1,ceil(J/2.));O=1.05 if N else A;Q=25.76;Y=83.2;q=44.4;U=7e1;B=E(2,ceil(log2(J)));R=M(1<<B);s=44.2 if B>55 else 39.7 if B>54 else Q*28./25.76 if B==54 else Q if B>=5 else 29.85 if B>=3 else 30.5;I=s*R*B+O*((15e1 if B>54 else Y)*R+(U*R if R>r else D))+(16.5*R if N else D)
	if B>=3 and B-2<=54 and 3*(1<<B-2)>=J:
		H=M(3*(1<<B-2));K=B-2;Z=39.7 if K>52 else Q*28./25.76 if K==52 else Q if K>=5 else 29.85 if K>=3 else 30.5;g=Z*H*K+O*((25e1 if K>52 else Y+9e1)*H+(U*H if H>r else D))+(16.5*H if N else D)
		if g<I:I=g
	if B>=4 and B-3<=51 and 5*(1<<B-3)>=J:
		H=M(5*(1<<B-3));K=B-3;Z=Q if K>=5 else 29.85 if K>=3 else 30.5;h=Z*H*K+O*((Y+121.)*H+(U*H if H>r else D))+(16.5*H if N else D)
		if h<I:I=h
	if f<=512:
		i=(1.5 if N else A)*AG(f)
		if i<I:I=i
	t=A7[0]*A7[1]
	for j in(54,52,50,48,46,44):
		a=ceil(J*64./j)
		if a<=1<<40 and a*((1<<j)-1)**2<t:
			W=E(2,ceil(log2(a)));S=M(1<<W);u=Q if W>=5 else 29.85 if W>=3 else 30.5;k=2./3.*u*S*W+O*(q*S+(U*S if S>r else D))+16.*O*J+(11.*S if N else D)
			if k<I:I=k
	if J>=64:
		v=25.76/3.;w=7e1/3.;x=5.5
		for L in(4,5,6,7,8):
			b=W9_MPRIME_P[L];y=log2(b);l=V((y-log2(E(2,J)))/2.)+2
			for T in C(E(64,l-20),F(255,l+2)):
				n=(V(J)*64+T-1)//T;P=E(2,(n-1).bit_length());c=[]
				if P<=51:c.append((1<<P,P,D))
				if P>=3 and P-2<=51 and 3*(1<<P-2)>=n:c.append((3*(1<<P-2),P-2,3e1*L))
				z=((14. if T%64==0 else 27.)+26.5*L if T<=192 else 32.+32.2*L)*(.55 if N else A);A0=As[L]if T==192 else Ar[L];A1=(2. if N else A)*x*L
				for(H,A2,A3)in c:
					if H*((1<<T)-1)**2>=b-(b>>50):continue
					if any((A-1)%H!=0 for A in W9_MPRIME_Q[:L]):continue
					X=M(H);p=L*v*X*A2+(O*A0+z+A1+O*A3)*X+(O*L*w*X if X>r else D)
					if p<I:I=p
	W9_MUL_C[d]=I;return I
_AB_C={}
def Ab(Fw,n_ntts,n_crt,n_pack,n_pw,n_zfill=D,zpad_ntts=D,oprun_ntts=D):
	_ck=(ceil(E(Fw,A)),n_ntts,n_crt,n_pack,n_pw,n_zfill,zpad_ntts,oprun_ntts,W11_COF_B15_ON,W12_COF_B15_ON,W15_COF_B15_ON,W16_COF_B15_ON,W17_COF_B15_ON,W18_COF_G10_ON,W18_COF_NTT_LLL_ON,W19_COF_G14_ON)
	if _ck in _AB_C:return _AB_C[_ck]
	k=n_pack;X=n_zfill;W=n_crt;U=n_pw;L=oprun_ntts;K=zpad_ntts;I=n_ntts;H=Fw;H=ceil(E(H,A));u=2.78125;_w16c=bool(W16_COF_B15_ON and W15_COF_B15_ON and W12_COF_B15_ON and W11_COF_B15_ON);_w17c=bool(W17_COF_B15_ON and _w16c);_w18n=bool(W18_COF_NTT_LLL_ON and _w17c);_w18g=bool(W18_COF_G10_ON and _w17c);v=W18_NTT_V if _w18n else 1.875;_zp=W18_NTT_ZP if _w18n else 3.46875;_op=W18_NTT_OP if _w18n else 4.21875;Y=(W15_TR8_U1 if W15_COF_B15_ON and W12_COF_B15_ON else 5.53125)if W11_COF_B15_ON else 5.625;Z=W16_PW_Z if _w16c else 4.375;l=69.;w=44.4
	def a(st,Gi):A=F(st,6 if Gi>r else 3);return(A*v+E(0,st-A)*u)/E(1,st)
	def x(Mp,Um):A=(Um+63)//64;return((8.45 if Um==128 else 12.35 if A<=2 else 12. if Um==192 else 16.75 if A==3 else(15.25 if Um==256 else 19.35)if A==4 else 4.5*A+5.)if _w18n else(8.5 if Um==128 else 14.1 if A<=2 else(12. if _w17c else 13.5)if Um==192 else(19. if _w17c else 20.)if A==3 else((15.3 if _w17c else 16.5)if Um==256 else(20.6 if _w17c else 21.6))if A==4 else 4.5*A+5.)if _w16c else(11.625 if Um==128 else 13.625 if A<=2 else 16.625 if Um==192 else 18.625 if A==3 else(20.625 if Um==256 else 22.625)if A==4 else 4.5*A+5.))*Mp
	B=E(2,ceil(log2(H)));c=M(1<<B);N=a(B,c)
	if B>55:N=44.2/9.
	elif B>54:N=39.7/9.
	elif B==54:N=N*28./25.76
	elif B<3:N=30.5/9.
	y=(K*(_zp-2.*N)if K>D and B>=4 else D)+(L*(_op-2.*N)if L>D and B>=4 else D);J=(3.*(I*N*B+y)+W*(15e1 if B>54 else l)+U*Z*3.+(I*3.*Y if c>r else D)+X*3.)*c
	if B>=3 and B-2<=54 and 3*(1<<B-2)>=H:
		Q=M(3*(1<<B-2));O=B-2;R=a(O,Q)
		if O>52:R=39.7/9.
		elif O==52:R=R*28./25.76
		elif O<3:R=30.5/9.
		z=(K*(_zp-2.*R)if K>D and O>=4 else D)+(L*(_op-2.*R)if L>D and O>=4 else D);m=(3.*(I*R*O+z)+W*(25e1 if O>52 else l+9e1)+U*Z*3.+(I*3.*Y if Q>r else D)+X*3.)*Q
		if m<J:J=m
	if I==3 and ceil(H/2.)<=512:
		n=(1.5 if U>=2 else A)*AG(E(1,ceil(H/2.)))
		if n<J:J=n
	A0=A7[0]*A7[1]
	for o in(54,52,50,48,46,44):
		d=ceil(H*64./o)
		if d<=1<<40 and d*((1<<o)-1)**2<A0:
			S=E(2,ceil(log2(d)));e=M(1<<S);f=a(S,e)if S>=3 else 30.5/9.;A1=(K*(_zp-2.*f)if K>D and S>=4 else D)+(L*(_op-2.*f)if L>D and S>=4 else D);p=(2.*(I*f*S+A1)+W*w+U*Z*2.+(I*2.*Y if e>r else D)+X*2.)*e+k*16.*H
			if p<J:J=p
	if H>=64:
		_mp=W18_MPRIME_Q if _w18g else W10_MPRIME_Q;_al=W17_AL if _w17c else W16_AL if _w16c else Al;_an=W17_AN if _w17c else W16_AN if _w16c else An;_r3p=W15_R3_PEN if W15_COF_B15_ON and W12_COF_B15_ON and W11_COF_B15_ON else 3e1;_dk=all((A-1)%(3<<51)==0 for A in _mp)
		if not _QL:_QL.update({G:(log2(g:=W18_MPRIME_P[G]if G>8 else W10_MPRIME_P[G]),{T:(g-(g>>50)-1)//(((1<<T)-1)**2)for T in((256,)if G>8 else C(64,255))})for G in C(4,11)})
		a2=[a(b,M(1<<b))for b in C(55)];a3=[a(b,M(3<<b))for b in C(55)];lH=log2(E(2,H));h6=V(H)*64
		for G in((4,5,6,7,8,9,10)if _w18g else(4,5,6,7,8)):
			lg,qt=_QL[G];q=V((lg-lH)*.5)+2
			for T in((256,)if G>8 else C(E(64,q-20),F(255,q+2))):
				s=(h6+T-1)//T;P=E(2,(s-1).bit_length());qm=qt[T];h=[]
				if P<=51 and(1<<P)<=qm:h.append((1<<P,P,D,a2[P]))
				if P>=3 and P-2<=51 and(3<<P-2)>=s and(3<<P-2)<=qm:h.append((3<<P-2,P-2,_r3p*G,a3[P-2]))
				if not h:continue
				A3=x(G,T);A4=W18_AL[G]if G>8 else(_al[G]if T==128 and G in(4,5)or T==192 and G in(6,7,8)else _an[G])if W11_COF_B15_ON else Ap[G]if T==192 else Ao[G]
				for(Q,b,A5,j)in h:
					if not _dk and any((A-1)%Q!=0 for A in _mp[:G]):continue
					i=M(Q);A6=(K*(_zp-2.*j)if K>D and b>=4 else D)+(L*(_op-2.*j)if L>D and b>=4 else D);t=(G*(I*j*b+A6)+W*A4+k*A3+U*Z*G+I/3.*A5+(I*G*Y if i>r else D)+X*G)*i
					if t<J:J=t
		if W19_COF_G14_ON and _w18g:J=_PP.w19_ab_g14(H,I,W,k,U,Z,X,Y,r,K,L,_zp,_op,_r3p,a,J)
	_AB_C[_ck]=J;return J
def _1(m,is_p=K):
	B=is_p;C=ceil(E(m,A)),o(B)
	if C not in W10_MUL_C:W10_MUL_C[C]=Ab(m,3.,1.05 if B else A,.55 if B else A,2. if B else A)
	return W10_MUL_C[C]
def Ac(rq):
	B=ceil(E(rq,A))
	if B not in W10_N4_C:W10_N4_C[B]=Ab(B,1e1,2.05,2.,11.,.5,4.,4.)
	return W10_N4_C[B]
def _w14_wn(N):
	t=D;w=N
	while w>64:t+=Ab(w+64,5.,2.,2.,2.)+50.*w;w=(w+1)>>1
	return t
def _w14_mc1(m):return Ab(m,2.,1.,1.,1.)
def _w14_nf1(m):return Ab(m,1.,D,1.,D)
def CY(pb,leaf=9,L=G,c_leaf=22e3,b_leaf=G):
	X=b_leaf;O=leaf;H=382 if O==6 else X if X is not G else O*64;Q=(_PP.W20_LEAF_383 if H<=384 else _PP.W20_LEAF_472 if H<=472 else 1437e1)if W20_COF_LEAF_ON else(10374. if H<=384 else 1437e1);R=ceil(pb/64.)
	if L is G:Y=E(2,V(AQ(log2(E(A,(R+1)/(H/64.))))));return F(CY(pb,O,A,Q,H)for A in C(E(2,Y-3),Y+3))
	_wb=o(W14_COF_WRAP_BARRETT_ON and W10_COF_4ARY_ON);Z=('w14'if _wb else'w10'),R,O,L,Q,H;N=AH.get(Z)
	if N is not G:return N
	S=D;B=1
	while B<=L:
		if B+1<=L and(B>=3 or H>=300):I=ceil(H*(1<<B-1)/64.);P=ceil(H*(1<<B+1)/64.);M=E(4*I+6,P+6);a=Ac(M)+2.*M+16.*(I+4);T=ceil(H*(1<<B)/64.);U=E(2*I+2,T+2);W=E(2*T+2,P+2);b=2.*(_1(U,K)+2.*U+_1(U,J)+4.*(I+2))+(_1(W,K)+2.*W+_1(W,J)+4.*(T+2));S+=(1<<L-(B+1))*F(a,b);B+=2
		else:I=ceil(H*(1<<B-1)/64.);P=ceil(H*(1<<B)/64.);M=E(2*I+2,P+2);S+=(1<<L-B)*(_1(M,K)+2.*M+_1(M,J)+4.*(I+2));B+=1
	c=ceil(H*(1<<L)/64.)
	if _wb:
		_ci=_w14_wn(c+64)
		if R<=c:_cm=D
		elif R<=2*c:_ql=R-c+2;_cm=_1(2*_ql+4,K)+_1(c+64,K)+50.*(R+c)
		else:_nc=ceil((R-c)/float(c));_cm=_w14_nf1(2*c+64)+_w14_nf1(c+64)+_nc*(_w14_mc1(2*c+64)+_w14_mc1(c+64)+50.*c)
		_rc=_ci+_cm+_1(2*c+64,K)
	else:_rc=3.*_1(2*(E(R,c)+2),K)
	N=(S+_rc)/(1<<L)+Q+(2e3 if L>=48 else D);AH[Z]=N;return N
def GX(pb,leaf=4,L=51,ks2=2,c_leaf=176e2,b_leaf=G):
	T=b_leaf;O=leaf;B=198 if O==4 else T if T is not G else O*64;U=_PP.W20_LEAF_198 if W20_COF_LEAF_ON else 676e1;M_=6 if W10_COF_4ARY_ON else ks2;V=ceil(ceil(pb/64.)/M_);_wb=o(W14_COF_WRAP_BARRETT_ON and W10_COF_4ARY_ON);W=('w14o'if _wb else'w10o'),V,O,L,M_,U,B;I=AH.get(W)
	if I is not G:return I
	P=D;A=1
	while A<=L:
		if A+1<=L and A>=3:C=ceil(B*(1<<A-1)/64.);N=ceil(B*(1<<A+1)/64.);H=E(4*C+6,N+6);Y=Ac(H)+2.*H+16.*(C+4);Q=ceil(B*(1<<A)/64.);R=E(2*C+2,Q+2);S=E(2*Q+2,N+2);Z=2.*(_1(R,K)+2.*R+_1(R,J)+4.*(C+2))+(_1(S,K)+2.*S+_1(S,J)+4.*(Q+2));P+=(1<<L-(A+1))*F(Y,Z);A+=2
		else:C=ceil(B*(1<<A-1)/64.);N=ceil(B*(1<<A)/64.);H=E(2*C+2,N+2);P+=(1<<L-A)*(_1(H,K)+2.*H+_1(H,J)+4.*(C+2));A+=1
	X=ceil(B*(1<<L)/64.)
	if _wb:
		_ci=_w14_wn(X+64)
		if V<=X:_cr=_w14_nf1(X+64)
		elif V<=2*X:_ql=V-X+2;_cr=_w14_nf1(X+64)+_w14_nf1(2*_ql+4)+M_*(_w14_mc1(2*_ql+4)+_w14_mc1(X+64)+50.*(V+X))
		else:_nc=ceil((V-X)/float(X));_cr=_w14_nf1(X+64)+M_*_nc*(_w14_mc1(2*X+64)+_w14_mc1(X+64)+50.*X)
		_cp=_w14_nf1(2*X+64)+(M_-1)*(_1(2*X+64,K)+_w14_mc1(2*X+64)+_w14_mc1(X+64)+50.*X);_rc=_ci+_cr+_cp+_w14_mc1(2*X+64)
	else:_rc=M_*3.*_1(2*(E(V,X)+2),K)+(M_-1)*4.*_1(2*(X+2),K)
	I=(P+_rc)/(1<<L)+U+2e3;AH[W]=I;return I
def CZ(pb,leaf=9,L=G,c_leaf=22e3,b_leaf=G):
	Q=b_leaf;H=leaf;B=382 if H==6 else Q if Q is not G else H*64;N=176e2 if H<=6 else 22e3;O=ceil(pb/64.)
	if L is G:R=E(2,V(AQ(log2(E(A,(O+1)/(B/64.))))));return F(CZ(pb,H,A,N,B)for A in C(E(2,R-3),R+3))
	S='w9',O,H,L,N,B;I=AH.get(S)
	if I is not G:return I
	T=U=D
	for M in C(1,L+1):W=ceil(B*(1<<M-1)/64.);X=ceil(B*(1<<M)/64.);P=E(2*W+2,X+2);T+=(1<<L-M)*(A5(P,K)+2.*P);U+=(1<<L-M)*(A5(P,J)+4.*(W+2))
	Y=ceil(B*(1<<L)/64.);I=(T+U+3.*A5(2*(E(O,Y)+2),K))/(1<<L)+N+(2e3 if L>=48 else D);AH[S]=I;return I
def F1(pb,leaf=4,L=51,ks2=2,c_leaf=176e2,b_leaf=G):
	N=b_leaf;F=ks2;B=leaf;H=198 if B==4 else N if N is not G else B*64;O=176e2 if B<=6 else 22e3;P=ceil(ceil(pb/64.)/F);Q='w9s',P,B,L,F,O,H;A=AH.get(Q)
	if A is not G:return A
	R=S=D
	for I in C(1,L+1):T=ceil(H*(1<<I-1)/64.);V=ceil(H*(1<<I)/64.);M=E(2*T+2,V+2);R+=(1<<L-I)*(A5(M,K)+2.*M);S+=(1<<L-I)*(A5(M,J)+4.*(T+2))
	U=ceil(H*(1<<L)/64.);A=(R+S+F*3.*A5(2*(E(P,U)+2),K)+(F-1)*4.*A5(2*(U+2),K))/(1<<L)+O+2e3;AH[Q]=A;return A
def BS(pb,leaf=9,L=G,c_leaf=AE,b_leaf=G):
	K=c_leaf;I=leaf;A=b_leaf;M=ceil(pb/64.)
	if L is G:N=ceil(log2((M+1)/(A/64. if A is not G else I)));return F(BS(pb,I,B,K,A)for B in C(E(1,N-3),N+2))
	O=M,I,L,K,o(W4_NTT_R8_ON),A;D=AH.get(O)
	if D is not G:return D
	J=L+4;B=(lambda j:ceil(A*(1<<j)/64.))if A is not G else lambda j:I*2**j;P=H(2**(L-A)*(AD(2*B(A-1))+s*2*B(A-1))for A in C(1,L+1));Q=H(2**(L-C)*(MQ(2*B(C-1)+J+1 if A is not G else B(C)+J)+2.*s*(B(C-1)+J))for C in C(1,L+1));D=(P+Q+AM*AD(2*(E(M,B(L))+J)))/2**L+K;AH[O]=D;return D
def F2(pb,leaf=4,L=51,ks2=16,c_leaf=AE,b_leaf=G):F=ks2;J=c_leaf;K=leaf;G=b_leaf;M=ceil(ceil(pb/64.)/F);D=L+4;B=(lambda j:ceil(G*(1<<j)/64.))if G is not AA else lambda j:K*2**j;N=H(2**(L-A)*(AD(2*B(A-1))+s*2*B(A-1))for A in C(1,L+1));O=H(2**(L-A)*(MQ(2*B(A-1)+D+1 if G is not AA else B(A)+D)+2.*s*(B(A-1)+D))for A in C(1,L+1));I=B(L);P=F*AM*AD(2*(E(M,I)+D))+(F-1)*(A+AM)*AD(2*(I+D));return(N+O+P)/2**L+J
BU={};AN={};Ad={}
def F3(u,B1,lf,cap):
	U=cap;G=B1;H=lf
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
		h=AF((A,B)for(A,B)in AN[J]if A*lf>U);I=rho_tab_1024();i=len(I)-1;F=[]
		for j in C(901):
			a=j*.01;b=rho(a)
			if b<=1e-300:F.append(A);continue
			T=D
			for(k,c)in h:
				d=a-k
				if d<=A:T+=c
				else:
					e=d*1024.;B=int(e)
					if B<i:T+=c*(I[B]+(e-B)*(I[B+1]-I[B]))
			F.append(E(D,A-T/b))
		Ad[V]=F
	if u<=D:return A
	f=u*1e2;B=int(f)
	if B>=900:return F[900]
	return F[B]+(f-B)*(F[B+1]-F[B])
Lr=_PP.Lr
def F4(lf,lg,exc,nf=403.5,ng=468.2):return _PP.F4_impl(__import__('sys').modules[__name__],lf,lg,exc,nf,ng)
Am={};Im={}
F5=_PP.F5
def compute_ledger(track='bn254-gt-dlp',use_db=J,c_tail_z6=G,cap_scale=A,strict_per_owner=J,swar_probe=G,srt_g_cap=G):
	Q0=sys.modules
	Ak=srt_g_cap;CW=strict_per_owner;BI=use_db;AP=c_tail_z6;Al=swar_probe;A7=cap_scale;An=load_data();J=An[CM];t=An[Aj];EK=An['filtsim_raw'];_op=OP if W21_UBOWL_66_66P5_W137_ON else _PP.W19_OP;P,e,Ao=_op['lf'],_op['lg'],_op['exc'];k,I,S,Y=_op['p_min'],_op['p_cut'],_op['p_lat'],_op['lx2'];assert S==_op['p_mid']and Y==e;AA=o(W12_COF_B15_ON and W11_COF_B15_ON and W9_B15_SPLIT_ON)
	if AA and not w:I=W19_P_CUT if(W19_B1_MULTITIER_ON and W18_B1_2SIDED_ON and W8_B655_E666_ON)else 32.5
	AB,HE,BJ=OP['slack'],OP['slack_b'],OP['w_sb']
	if AP is G or AP==OP['c_tail_z6']:AP=_ct()
	if Al is G:Al=D
	import v32_verify as AQ;Ap=AQ.Ih(Q0[__name__],pmin=k,B=e,odd=2,bstep=.25)if A6 else G;Ca=G if A6 else AQ.KK(Q0[__name__],pmin=k,B=e,odd=2);BK,Aq=(Ap['get_rg_bin'],Ap['get_sf_bin'])if A6 else(Ca['get_rg'],Ca['get_sf_s0']);AC=AQ.JB();HF=AC['classes'];AR=Mi+AC['ex_f_bits'];EM=Mg+AC['ex_g_bits'];Em=F(A,EF/(J[A8]/M(J['n_in'])));AS=KG(P,e);AT=AS+log2(Ao)+OP['margin'];AU=J['frac_reg'];F6=J['frac_reg_trunc'];Cb=A/AU;AV=A/F6;Cc=J['log2_V0']+log2(AU);f=J['n_in'];BL=J[BG];assert H(A[2]for A in BL)==J[A8]and H(A[1]for A in J[CL])==J[BF]and J[A8]+J[BF]==f;v=rho_tab_1024();Cd=B(v)-1;Ar=A/P;Ce=A/e;F7=-0.609948863612;BT=[(B,C,A)for(B,C,A,D)in BL if A];Cf={}
	for(F8,F9,FA)in BT:Cf.setdefault(F9,[]).append((F8,FA))
	FB=BE(Cf.items());Cg=AO({A[0]for A in BT});Ch=AO({A[1]for A in BT});BU,Ci,Cj=AC['u_vf'],AC['u_vg'],AC['sparse_fg'];As=B(BU);from operator import itemgetter as FC;AW=T.sumprod;Ck=[[]for A in C(As)]
	for(FD,FE,FF)in Cj:Ck[FE].append((FD,FF))
	FG=[(C,BE(A[0]for A in A),FC(*(A[1]for A in A))if B(A)>1 else A[0][1])for(C,A)in A2(Ck)if A]
	def Cl(u,ln):
		if u<=A:return A
		E=u*1024.;B=V(E);I=v[B]+(E-B)*(v[B+1]-v[B])if B<Cd else rho(u);D=u-A
		if D<=A:F=A
		else:G=D*1024.;C=V(G);F=v[C]+(G-C)*(v[C+1]-v[C])if C<Cd else rho(D)
		H=I-(F7*F/ln if u>2. else .0);H=H*1.0095 if u>=3. else H;return H if H>1e-300 else 1e-300
	Cm=P;_f=(F3(1.,F2_B1,Cm,BP),Q0[__name__].Ad[(F2_B1,Cm,BP)])[1]if F2_STAGE_ON and Cm>F2_B1 else G
	def AD(d):
		C=U=V=W=X=D;G=48.*d;O=12.*d;i=.9986*Em;j={};_i=int
		for a_ in Cg:
			b_=a_+G+AR;rw=[]
			for B_ in BU:
				l_=b_-B_;u_=l_*Ar;c_=rho(u_)if not BI else 1. if u_<=1. else E(((v[k_]+(e_-k_)*(v[k_+1]-v[k_])if(k_:=_i(e_:=u_*1024.))<Cd else rho(u_))-(0. if u_<=2. else F7*(v[k2]+(e2-k2)*(v[k2+1]-v[k2])if(k2:=_i(e2:=(u_-1.)*1024.))<Cd else rho(u_-1.))/l_))*(1.0095 if u_>=3. else 1.),1e-300)
				if _f is not G and u_>D:c_*=_f[900]if(bi:=_i(f_:=u_*1e2))>=900 else _f[bi]+(f_-bi)*(_f[bi+1]-_f[bi])
				rw.append(c_)
			j[a_]=rw
		Y={};Z={}
		for A in Ch:
			P=A+O;I=[];J=[]
			for K in Ci:
				a=AB-K
				if a<1e1:I.append(D);J.append(D);continue
				if A6:Q=BK(P,AB,K)
				else:k=F(484,E(10,ceil(P-K)));Q=BK(k,a)
				R=P-K+EM;b=(Cl(R*Ce,R)if BI else rho(R*Ce))*Q;I.append(b);J.append(b*Q)
			S=[D]*As;T=[D]*As
			for(L,M,H)in FG:
				if isinstance(H,int):S[L]=M[0]*I[H];T[L]=M[0]*J[H]
				else:S[L]=AW(M,H(I));T[L]=AW(M,H(J))
			Y[A]=S;Z[A]=T
		for(A,l)in FB:
			m,n=Y[A],Z[A];o=A+O
			for(c,e)in l:g=j[c];B=AW(g,m);p=AW(g,n);q=p/B if B>D else D;B*=i;N=e*B;C+=N;U+=e*(B*B);V+=N*(c+G);W+=N*o;X+=N*q
		h=C/f;return Cc+O+log2(E(h,1e-300)),h,U/f,V/C-LT,W/C,X/C
	AE,u=(-.85,-.02)if BI else(-.7,-.65);AX,AF=AD(AE)[0]-AT,AD(u)[0]-AT
	if AX*AF>D:AE,u=-.85,-.02;AX,AF=AD(AE)[0]-AT,AD(u)[0]-AT
	BV=G
	for _ in C(9):
		At=u-AF*(u-AE)/(AF-AX)if AF!=AX else .5*(AE+u);BV=AD(At);Au=BV[0]-AT
		if abs(Au)<1e-11:break
		if Au<D:AE,AX=At,Au
		else:u,AF=At,Au
		if U(Au)<1e-10:break
	n=At;BW,BX,FH,Cn,Co,FI=BV;Cp=sqrt(E(FH-BX*BX,D)/f)/E(BX,1e-300)/L;Cq=sqrt((A-AU)/(J[CK]*AU))/L;BY=sqrt(Cp*Cp+Cq*Cq);Cr=Cc+12.*n;l=2.**Cr;A1=t[A9];BZ=t['GB'];HG=BZ[0][0];FJ=Lr(A1);FK=Lr(BZ);FL=BZ[0][0]/A1[0][0];Cs=2.**n;AG=J['ra0']*Cs;AH=J['rb0_ga']*Cs;Ct=AH*sqrt(FL);Av=AG*sqrt(Jc);FM=Ct*sqrt(KD);Aw=A/6.*(pi**3/6.)*Av**6/sqrt(FJ);Ax=.5*(pi**3/6.)*FM**6/sqrt(FK);R=Ax;b=Aw;FN=log2(Aw);FO=log2(Ax);Ba=A1[0][0];Cu=[[A1[A][B]-A1[A][0]*A1[0][B]/Ba for B in C(1,6)]for A in C(1,6)];FP=Lr(Cu);Cv=2.*Av/sqrt(Ba);AY=A/6.*(8.*pi**2/15.)*Av**5/sqrt(FP);p=b/AY;K=K2;FQ=[D,.455,.855];m=R/K;assert m+A<1<<51;FR=1<<ceil(log2(m+A));Cw=(Cv+2.)*(2.*FR)+m*4.;FS=log2(Cw);HH=log2(Ax*2.);Cx=E((2.**A/B for(D,A,B,C)in w if C=='ll'),default=D);Cy=E((2.**A/B for(D,A,B,C)in w if C==d),default=D);FT=log2(E(8.*(m+A)+32.*m+8.*Cx,48.*m+8.*(Cy+A))+8.25*R+Cw);Cz=log2(E(8.*(m+A)+32.*m+8.*Cx,48.*m+8.*(Cy+A))+8.25*R);Ay=A1[0][0]/3.;C_=E(U(BH(A,B))for(A,B)in t['EMB_W']);Bb=1.00003;FU=Bb*AG*AG/Ay;FV=Bb*AH*AH/Ay;D0=6.*log2(E(H(D*(B*FU)**C*((A-B)*FV)**(4-C)for(C,D)in A2((3.,14.072,19.9,7.349,A)))for B in(A/5e2 for A in C(501))))-24.*log2(3.);D1=6.*log2(Bb*E(((_g+1)*C_+2.)*(AG*AG*Jc/Ay),AH*AH*KD/Ay)/3.);Bc=p/BJ+A;FW=0;HI=ceil(Bc*BJ/p*1.005*1e3)/1e3;Bd=W(cr2=Bc*BJ/p,sb_row=Bc,max_sb=FW,frac_reg_analytic=.6586);FX=383 if W8_BITEXACT_AA_ON and D0<383. else G;FY=BP if W8_BITEXACT_AA_ON else G;FZ=472 if W8_BITEXACT_AA_ON and D1<472. else G;AZ=CY if W10_COF_4ARY_ON and W9_CSRT_COF_ON else CZ if W9_CSRT_COF_ON else BS;Fa=GX if W10_COF_4ARY_ON and W9_CSRT_COF_ON else F1 if W9_CSRT_COF_ON else F2;D2=(_PP.W20_COF_D2 if W20_COF_NORM_ON else 641e1)if W9_CSRT_COF_ON else L3;Fb=(_PP.W20_COF_FB if W20_COF_NORM_ON else 922e1)if W9_CSRT_COF_ON else MM;AI=22e3 if W9_CSRT_COF_ON else Et;D3=AZ(K4(0,F2_B1,Jd),leaf=7,L=BQ,c_leaf=AI)if F2_STAGE_ON and P>F2_B1 else AZ(K4(0,P,Jd),leaf=7,L=51,c_leaf=AI);D4=AZ(K4(0,F2_B1,Jd),leaf=6,L=BQ,c_leaf=AI,b_leaf=FX)if F2_STAGE_ON and P>F2_B1 else AZ(K4(0,P,Jd),leaf=6,L=51,c_leaf=AI);Be=Fa(K4(F2_B1,P,Jd),leaf=4,L=CT,ks2=F2_KS2,c_leaf=AI,b_leaf=FY)if F2_STAGE_ON and P>F2_B1 else D;D5=AZ(K4(0,k,JV if Ak is G else Ak),leaf=8,L=8 if Ak is G else G,c_leaf=AI,b_leaf=FZ if Ak is G else G);D6=D3+64.,Eu+Ev;Fc=D4+64.;Fd=J[CL];Bf=Bg=D7=D;Bh=0;Fe={B:[F(A,Ew*rho((B+48.*n-C+AR)*Ar))for C in BU]for B in Cg};D8={}
	for Az in Ch:
		D9=Az+12.*n;DC=[];Bi=[]
		for Bj in Ci:
			if A6:DD,DE=Aq(D9,AB,Bj)
			else:Ff=F(484,E(10,floor(D9-Bj)));DD,DE=Aq(Ff,AB-Bj)
			DC.append(DD);Bi.append(DE)
		Aa=Ab=D;A_=[D]*As
		for(Bk,Fg,Bl)in Cj:Aa+=Bk*DC[Bl];Ab+=Bk*Bi[Bl];A_[Fg]+=Bk*Bi[Bl]
		D8[Az]=Aa,Ab,A_
	for(Bm,Az,Ac,HJ)in BL:
		Bh+=Ac
		if not Ac:continue
		Aa,Ab,A_=D8[Az];Fh=(Fc if Bm+48.*n+y<=384. else D6[0])+(F(A,2.*DESC.BI(E(210,V(floor(Bm+48.*n))),F2_B1,BP,512))*Be if Be>D else D);Fi=Aa*(D2+D5)+Ab*(Fb+Fh)+AW(Fe[Bm],A_)*D6[1];Bf+=Ac*Fi;Bg+=Ac*Aa;D7+=Ac*Ab
	Bn=0;Bo=DG=D
	for(DH,Bp)in Fd:
		Bn+=Bp
		if A6:Bq=Ap['get_sf_nonprim'](DH+12.*n,AB)
		else:Fj=F(484,E(20,V(floor(DH+12.*n))));Bq,_=Aq(Fj,AB+A)
		Bo+=Bp*(Bq*D2);DG+=Bp*Bq
	assert Bh==J[A8]and Bn==J[BF]and Bh+Bn==f;Bf+=Bo;Bg+=DG;B0=Bg/f;DI=Bf/f+64.*B0;HK=Bo/f;Fk=D7/f;_w18b=o(W18_B1_2SIDED_ON and W8_B655_E666_ON);_w19b=o(W19_B1_MULTITIER_ON and _w18b);_ps,_km,_jx,_kl,_jw,_kh,_ls,_jy,_jxr=(W18_B1_P_SPLIT,W18_KM,W18_JX_B,W18_KL,W18_JW,W18_KH,W18_LS,W18_JY,W18_JX)if _w18b else(P_B1_SPLIT,Km,Jx,Kl,Jw,KH,Ls,JY,JX);AJ=Il if CW else 1.8;DJ=A0*(2.**Q(_ps)-2.**Q(k));DK=A0*(2.**Q(I)-2.**Q(_ps));Br=A0*(2.**Q(S)-2.**Q(I));Fl=DJ+DK+Br;Bs=[Jc,F(Jc,A-FQ[1]+Ie)];HL=H(b*(Bs[A]/Jc)**3 for A in C(K));DL=H(AY*(Bs[A]/Jc)**2.5 for A in C(K));_w19_r=_PP.w19_b1_eval(A0,Q,b,l,L,K,R,x,CU,CO,J1,AV,BO,I,S,k,AO({k,_ps,I,S}|{(A-.5)/.325 for A in C(6,22)if k<(A-.5)/.325<S}))if _w19b else G;DM=AV*(_w19_r[0]if _w19b else _kh);Fm=AV*(_w19_r[1]if _w19b else _ls);r=AV;B1=AV*L1;Fn=AV*EQ;Fo=CO+2.+J1*_jy;Fp=CO+2.+J1*_jxr;Fq=Lu+J1*E(D,ER-A);Fr=AQ.KB(Q0[__name__],DM,k)if CW else D;Fs=63./64. if AA and Jr==1. else Jr;B2=(_WKF*Fs*(_w19_r[2]if _w19b else DM*log(_ps/k)+Fm*log(I/_ps))+r*log(S/I))*(AJ*1.004+.06)+((_w19_r[3]if _w19b else DJ*b*Fo+DK*b*Fp)+Br*b*Jf+Fl*DL*28.)/l-Fr;HM=D;assert not w or w[0][0]==I and w[-1][1]==S;Bt=Bu=Ft=Bv=Bw=DN=B3=D
	for(B4,B5,s,B6)in w:
		Ad=A0*(2.**Q(B5)-2.**Q(B4));Fu=F5(s,Av,Ba)*Fn
		for Fv in C(K):DO=sqrt(Bs[Fv]/Jc);Fw=p*DO;Fx=AY*DO**5;DP=Fw/M(s)+A;Bv+=Ad*Fx*(DP*Fq if B6==d else DP*EG+EH)/l
		Fy=F(p,2.*s);Fz=E(D,p-2.*s);F_=1.005*s;G0=EI if B6==d else DA+BN;DQ=F(A,2.*s/Cv);B7=A-(A-DQ*DQ)**2.5;G1=(A-B7)*EN+B7*EJ+BN;G2=(A-B7)*EO+B7*EL+BN;G3=(Fz*G0+Fy*G1+F_*G2)/p;Bw+=Fu*log(B5/B4)*G3;Bt+=Ad;Bu+=Ad;DR=A0*.5*(2.**(2.*B5)/(2.*B5*L-A)-2.**(2.*B4)/(2.*B4*L-A));G4=Ma if B6==d else ES;G5=EU if B6==d else EV;DN+=.5*Ad*R*G4+K*BM*G5*(DR/s);B3+=J6*2.*(8.*(R+K*BM)*(.5*Ad)+K*BM*8.*(DR/s))
	G6=Bu;_w21t=o(W21_B15_TILE8_ON and W9_B15_SPLIT_ON and W11_COF_B15_ON);Bx=(_PP.W21_B15_PLAT if _w21t else W9_B15_P_LAT)if W9_B15_SPLIT_ON else S;DT=log(Y/Bx);_w12p=o(W12_DMR_V13_ON and W11_DMR_B9FUSE_ON);_w13p=o(W13_POLX_1B_ON and _w12p);_w14p=o(W14_HIRES_PT3L_ON and _w13p and W10_EMIT8_CHERNOFF_ON and W9_PT_FLAT3L_ON);_w15p=o(W15_2Z_PT3L_ON and _w14p);_w17t=o(W17_16T_T3S12_ON and W16_DL3_BLD_ON and _w15p);_w18d=o(W18_DL3_UPPER_ON and _w17t);_w19p=o(W19_POLX2B_ON and _w18d);_w20b=o(W20_B2_PP3I_ON and _w19p);_w21d=o(W21_DMR_SYM_2DPT_ON and _w20b);_w21cl=_PP.W21_CLAT_415 if Bx>=41.25 else _PP.W21_CLAT_410;G7=((_w21cl if _w21d else W20_CLAT)if _w20b else W20_CLAT_NOPP3I)if W9_B15_SPLIT_ON else((_PP.W21_CLAT_39 if _w21d else W20_CLAT_39)if _w20b else W20_CLAT_NOPP3I_39)
	G8=(G7 if W9_PT_FLAT3L_ON else 6.395 if W9_B15_SPLIT_ON else C_LAT_LEAF+PT_FB_EXC)+(Al if Al else D);DU=DT*G8*Cb+DF;DV=2.*JV*(2.**Q(F(Y,PT_SPLIT))-2.**Q(Bx));DW=2.*JV*E(D,2.**Q(Y)-2.**Q(PT_SPLIT));DX=DV+DW;B8=(C_LAT_LLL_HEB3_W18 if W18_COF_NTT_LLL_ON and W13_S2_LLL_ON else C_LAT_LLL_HEB3_W13 if W13_S2_LLL_ON else C_LAT_LLL_HEB3)+C_LAT_EXC_HEB3
	if W9_PT_FLAT3L_ON:
		if _w14p:_p9=(Bx,)+(_PP.W21_PT16_CUTS if _w21d else W17_PT16_CUTS)+(Y,);_ir9=_PP.W21_PT16_IR if _w21d else W17_PT16_IR;By=(DX*(B8+PT_CERT_IR)+H(2.*JV*E(D,2.**Q(F(Y,_p9[_i+1]))-2.**Q(F(Y,_p9[_i])))*_ir9[_i]for _i in C(B(_ir9))))/l+(Ep if W10_EMIT8_CHERNOFF_ON else D)
		else:G9=2.*JV*E(D,2.**Q(F(Y,CP))-2.**Q(Bx));GA=2.*JV*E(D,2.**Q(F(Y,CQ))-2.**Q(F(Y,CP)));GB=2.*JV*E(D,2.**Q(F(Y,CR))-2.**Q(F(Y,CQ)));GC=2.*JV*E(D,2.**Q(F(Y,CS))-2.**Q(F(Y,CR)));GD=2.*JV*E(D,2.**Q(Y)-2.**Q(F(Y,CS)));By=(DX*(B8+PT_CERT_IR)+G9*72e7+GA*18e7+GB*22e6+GC*6e6+GD*15e5)/l+(Ep if W10_EMIT8_CHERNOFF_ON else D)
	else:By=(DX*(B8+PT_CERT_IR)+(DV*PT_BUILD_IR+DW*_z))/l
	_w17s=o(W17_SZ_4D_ON and W13_SCANZERO_B1RUN_ON and W12_SCANZERO_JV_ON and W12_DMR_V13_ON);_w20s=o(W20_SCANZERO_ON and _w17s);GE=(((_PP.W20_SZ_LT if _w20s else W17_SZ_4D_LT if W17_SZ_4D_ON else W13_SCANZERO_B1RUN_LT)if W13_SCANZERO_B1RUN_ON else Ec)if W12_SCANZERO_JV_ON else _7)if W12_DMR_V13_ON else _8;DY=1.05*B1*GE+1024.*B0*1.05*B1 if W11_DMR_B9FUSE_ON and W10_EMIT8_CHERNOFF_ON and W9_PT_FLAT3L_ON else 1.05*B1*(Lt+(DB-1)*(Lj-Lt)/p)+1024.*B0*1.05*B1;A3=_PP.W21_B15_A3 if _w21t else(38.25 if AA and not w else W9_B15_P_C3);_w20u=o(W20_B15_UNFOLD_P2_ON and W18_B15_FOLD_ON and W15_COF_B15_ON and AA and W9_B15_SPLIT_ON)
	if W9_B15_SPLIT_ON:
		AK,AL,Bz=W9_B15_P_WH,A3,Bx;GF=r*log(S/I)*(AJ*1.004+.06)+Br*b*Jf/l;DZ=A0*(2.**Q(AK)-2.**Q(I));Da=A0*(2.**Q(AL)-2.**Q(AK));Db=A0*(2.**Q(Bz)-2.**Q(AL))
		if W11_COF_B15_ON:_w15c=o(W15_COF_B15_ON and AA);_w18f=o(W18_B15_FOLD_ON and _w15c);GG=(_PP.W20_B15_SZ12 if _w20u else W18_B15_SZ12 if _w18f else(W16_B15_SZ12 if W16_COF_B15_ON else W15_B15_SZ12)if _w15c else Ed)if AA else Ei;GH=(_PP.W20_B15_SZ3 if _w20u else W18_B15_SZ3 if _w18f else W15_B15_SZ3 if _w15c else Ee)if AA else Ej;_a3=W15_B15_APP_C3 if _w15c else Ek;_p2f=(63./64.)if _w20u else A;Dc=_p2f*(_WKF*r*log(AK/I)*(AJ*1.004+.06)+_WKF*r*log(AL/AK)*(AJ*1.004+.06)+_WKF*r*log(Bz/AL)*(_a3*1.004+.06))+((DZ+Da)*GG+Db*GH)*b/l
		else:Dc=_WKF*r*log(AK/I)*(AJ*1.004+.06)+r*log(AL/AK)*(AJ*1.004+.06)+r*log(Bz/AL)*(W9_B15_APP_C3*1.004+.06)+(DZ*27.8+Da*6.+Db*4.38)*b/l
		B2=B2-GF+Dc
	_b16_b1=_PP.W21_B15_BLD if _w21t else _PP.W20_B15_BLD if _w20u else W16_B15_BLD if W16_DL3_BLD_ON and W11_B1_BLD_LS64_ON else W9_B15_BLD;_w18fl=o(W18_B15_FOLD_ON and W15_COF_B15_ON and AA and W9_B15_SPLIT_ON);_b16=_PP.W21_B15_BLD if _w21t else _PP.W20_B15_BLD if _w20u else W18_B15_BLD if _w18fl else _b16_b1;Dd=_b16_b1 if W11_B1_BLD_LS64_ON and W9_B15_SPLIT_ON else C_LIST_B1;GI=A0*.5*(2.**(2.*A3)/(2.*A3*L-A)-2.**(2.*I)/(2.*I*L-A))+A0*.5*(2.**(2.*Bx)/(2.*Bx*L-A)-2.**(2.*A3)/(2.*A3*L-A))/3.;GJ=(_PP.W20_B15_SNAP if _w20u else W18_B15_SNAP if _w18fl else Ef)if AA else El;GK=GJ*K*GI if W11_COF_B15_ON and W9_B15_SPLIT_ON else D;GL=_b16 if W11_COF_B15_ON else Eq;De=B2+Ft+Bv+Bw+DU+By+DY+DI;GM=log2(l*De*OP['work_allow']/h);Df=A0*.5*(2.**Q(I)-2.**Q(k));Dg=A0*.5*(2.**Q(S)-2.**Q(I));B_=A0*.5*2.**(2.*_ps)/(2.*_ps*L-A);C0=A0*.5*(2.**(2.*I)/(2.*I*L-A)-2.**(2.*_ps)/(2.*_ps*L-A));C1=A0*.5*(2.**(2.*S)/(2.*S*L-A)-2.**(2.*I)/(2.*I*L-A));_hs=_w19_r[4]if _w19b else(B_*K*_km*_jx+C0*K*_kl*_jw);GN=(Df+A)*(Dd*R*x)+((.5*A0*(2.**Q(W9_B15_P_WH)-2.**Q(I))*GL+(.5*A0*(2.**Q(A3)-2.**Q(W9_B15_P_WH))+.1684*A0*(2.**Q(Bx)-2.**Q(A3))+A)*_b16)*R+GK if W9_B15_SPLIT_ON else(Dg+A)*(C_LIST_B1*R))+ET*(_hs*CU+C1*K);B9=8.*R*Df*x+8.*_hs*CU;BA=8.*R*Dg+16.*C1*K;HN=Dd;GO=M(79151674016786875);GP=M(0x182dba2118d3140c);Dh=Aw*(A+Ie)**3;C2=Ax*(A+Ie)**3;import stor_bound as AM;_wc10=o(W10_COF_4ARY_ON and W9_CSRT_COF_ON);g=AM.main(w10_e8=W10_EMIT8_CHERNOFF_ON,w10_cof=_wc10,w11_dmr=(_wd:=o(W11_DMR_B9FUSE_ON and W10_EMIT8_CHERNOFF_ON and W9_PT_FLAT3L_ON)),w13_polx=(_wp:=o(W13_POLX_1B_ON and W12_DMR_V13_ON and _wd)),w14_hires=_w14p,w14_wrap=o(W14_COF_WRAP_BARRETT_ON and _wc10),w15_2z=_w15p,w17_16t=_w17t,w17_sz4d=_w17s,w18_g10=(_w18gs:=o(W18_COF_G10_ON and W17_COF_B15_ON and W16_COF_B15_ON and W15_COF_B15_ON and W12_COF_B15_ON and W11_COF_B15_ON and _wc10)),w19_g14=o(W19_COF_G14_ON and _w18gs),w19_polx2b=_w19p,w20_pp3i=_w20b);assert g['ok'];A4=M(AM.Y);Di=M(AM.N_B);C3=M(AM.Ny);GQ=Dh*(1e3+12.*log2(Dh))+C2*(1e3+12.*log2(C2))+2.*GO+3.*GP+16.*M(1<<37)+16.*M(1<<27)+5e1*(6.*C2+8.*b)+2e1*R+1.035*(A4+Di)*R+128.*b+A4*(4.4*b+8.4*DL)+128.*A4*C3+(1.735e14 if _w17t else D);GR=log2((GN+DN+GQ)/h);GS=2.**g['score_rows_total_log2'];GT=2.**g[C6];Dj=V(ceil(GT/EY));assert Dj<1<<26;GU=g[C6];HO=2.**g[C5];GV=g[C5];Dk=18.*R+256.*2.**S+(_w19_r[6]if _w19b else D);Dl=2.**g['SB1_log2'];assert 7.*Dl<=.5*b;Dm=log2(BO+E(2.**Cz,M(1<<57))+1072.*Dl);assert Dk<M(1<<57);Dn=64.*R+65536.*2.**I+8.*2.**S+(_w19_r[6]if _w19b else D);Do=(448.*(8.*_w19_r[5])if _w19b else 448.*(B_*8.*_km+C0*8.*_kl))+56.*C1*K if Ey else D;Dp=AO({k,_ps,I,S}|{(A-.5)/.325 for A in C(6,22)if k<(A-.5)/.325<S});GW=_w19_r[7]if _w19b else H(E(1,ceil((8.*R*A0*.5*(2.**Q(B)-2.**Q(C))*(8. if B<=I else A)+8.*(A0*.5*(2.**(2.*B)/(2.*B*L-A)-2.**(2.*C)/(2.*C*L-A)))*K*(_km*_jx*8. if B<=_ps else _kl*_jw*8. if B<=I else 2.)+56.*(A0*.5*(2.**(2.*B)/(2.*B*L-A)-2.**(2.*C)/(2.*C*L-A)))*(64.*_km if B<=_ps else 64.*_kl if B<=I else K))/BO))for(C,B)in zip(Dp[:-1],Dp[1:]));assert GW<=AM.Y;assert(B9*8/x+BA+B3+Do)/A4+Dn<BO;assert Dm<=g['list_node_log2'];HP=6;Dq=g['machine_total_log2'];GY=Dq;GZ=g;Ga=H(51e1*E(U(BH(t[z][B][A][0],t[z][B][A][1]))for B in C(3))for A in C(6));Gb=H((1022. if A==1 else 51e1)*E(U(BH(t[z][B][A][0],t[z][B][A][1]))for B in C(3))for A in C(6));Gc=6.*log2(_g*C_*Ga**2+Gb**2);HQ=V(floor(Gc/S));Gd=sqrt(E(H((.5 if A>>B&1 else-.5)*Cu[B][D]*(.5 if A>>D&1 else-.5)for B in C(5)for D in C(5))for A in C(32)));Ge=2.*AY*(1.0015+Gd/Ct)**5
	def Gf(x):
		if B(x)>=12:C,D,E,F,G,H=x[6],x[7],x[8],x[9],x[10],x[11];assert U(C+(D+E+F+G)/H-A)<.0005;I,J=C_M4_TG,C_SCALE_TG;return C*C_UNIT_5+(D*2.*C_UNIT_5+E*3.*C_UNIT_5+F*I+G*J)/H
		if B(x)==8:return x[7]
		return x[6]*C_UNIT_5+(A-x[6])*C_SCALE_TG
	def Gg(key):
		G=EK[key];A=B(G)
		def C(idx):B=[A[idx]for A in G];C=H(B)/A;F=H((A-C)**2 for A in B)/(A-1)if A>1 else D;return C,sqrt(F/A),E(B)
		K,R,L=C(1);M,S,N=C(2);T,I,U=C(3);O,I,P=C(4);V,I,I=C(5);X,I,I=C(6);J=[Gf(A)for A in G];Q=H(J)/A;Y=F(A[14]for A in G)if B(G[0])>=15 else 0;return W(n=A,N_sw_U=K,N_sw_max=L,N_l_U=M,N_l_max=N,k5_exp=Q,k5_exp_max=E(J),tab_r=O,tab_r_max=P)
	_wk="W137"if abs(_op["W"]-13.7)<.05 else f"W{int(round(_op['W']))}";Gh=f"m184_z6_{P:.2f}_{e:.2f}_e{Ao:.5f}_{_wk}_";Ae=[Gg(f"{Gh}{A}")for A in C(25,34)];assert q(A['n']>=4 for A in Ae);Gi,HR,HS,HT,HU,HV,Ap,HW,BB=Ae;Af=True;Ag=2.75e-07 if Af else Kn;Dr=2.75e-07 if Af else MK;Gj=9.2 if Af else MC;Gk=.8 if Af else Kk;C4=15. if Af else Oe;C7=(NC27 if W21_UBOWL_66_66P5_W137_ON else 2e-08)*A7;Gl=C7;Ds=Gj*NP;Dt=Gk;Gm=Dr/Ag;Du=AS+log2(C7);Ah=AS+log2(Gl);Dv=5;C8=(Ag*A7/C7*(2.*C4*Ds*Dt+AP+EP)+2.*AP)/Gm
	def Dw(lN,m,n):return(A+CX)*(2.**lN+0)*(A/m+A/n)+6.
	def Gn(lN_cap,m,n):A=Dw(lN_cap,m,n);B=m+n;return log2(4.*B**3*ceil(log2(A))*(BR(18.*A)+64e1*A)/h)
	Dx=2.**(BW+2.25*BY);Dy=Ag*A7*2.**AS;Go=2.**Ah;Gp=Dx*65536.*64.+64.*Go*C8+1024.*Dy+16.*Dy*C4*512.+Dx*2048e1+2.**55;X=G
	for i in(256,384,512,640,768,1024):
		for Z in(24,32,40,48):
			Ai=2.**Ah;Dz=Dw(Ah,i,Z);C9=Ai*(A/i+A/Z);Gq=Dz/C9;Gr=E(C9,(A+CX)*(Ai+0)/Z+4.)/C9;Gs=(C8+DS)*(Z/i+A)*Gq+(A/i+A/Z)*(C8+(Dv*E_+(Z-Dv)*F0)+CV)*Gr;Gt=(i+Z)*CV;D_=log2((Ai*Ai*Gs+Ai*Gt+Gp+2.**20)/h);E0=Gn(Ah,i,Z);E1=log2(2.**D_+2.**E0)
			if X is G or E1<X['both']:E2=2.**Du;CA=ceil(Z/8.);E3=Ag*A7*2.**AS;E4=E2*(256.*CA+256.*CA)+(2.*E3*C4*8.+E3*(8.+Z*32.))+2.**55.04*CA+65.*2.**53;E5=(3.*(i+Z)*i+i*Z)*Dz*32.;Gu=log2(E4+E5);X=W(la=D_,gen=E0,both=E1,m=i,n=Z,mem_1own=Gu,spmv_mem_log2=log2(E4),pm_basis_mem_log2=log2(E5),log2_N_cap=Ah,log2_Ns_cap=Du)
	CB=P,e,Ao
	if CB not in Am:Am[CB]=F4(P,e,Ao,nf=Cn,ng=Co)
	CC=Am[CB];E6=BW-2.25*BY;import desc_w2 as c;CD=(N(E6,3),N(CC['h'],4),P,DESC.ME,DESC.BOUND_CELL_Q2_ON,DESC.G_HI_ONE_ON,DESC.NE,DESC.SIEVE_HIT,DESC.BOOT_SG_ON,DESC.JD,DESC.BOT_SUBBINS_ON,DESC.DESC_B1_6D6D_ON,o(W4_D1_ENUM_ON),o(W6_BOOT_SVP_LLL_ON),o(W7_BOOT_W6_K2_ON),o(W8_BOOT_ITEMIZED_ON),o(W10_BOOT_LLL_ON),o(W13_BOOT_ON),o(W18_BOOT_LLL_ON))+tuple(j(c,x+'_ON',a)for x in'W4_LB60 W4_1SIDE W4_NB180 W4_DESC_W4 W5_S4_DAG_REOPT W5_S4_LLL_HEB3 W5_BOOT_K2_5G W6_PT_GEO_G1 W8_S4_DAG W10_S4_LLL W10_S4_DAG W11_S4_DAG W12_S4 W13_S4 W14_S4_PT W15_S4_Q2B1 W15_S4_POLX W16_S4_2Z16 W17_S4_POLX3 W18_S4_DAG W20_S4_OPT W20_S4_PP3_P2'.split())+tuple(j(DESC,x+'_ON',a)for x in'W10_S4_ECM W11_S4_ECM W14_S4_ECM W15_S4_ECM W16_ECM_S2 W17_ECM_JOINT W18_S4_ECM'.split())
	if CD not in Im:Aq=BK=AD=G;AQ.AB.clear();import gc as Gv;Gv.collect();Im[CD]=DESC.LY(An[CN],rho,BR,BS,K4,log2_rels=E6,peel_h=CC['h'],nf_main=Cn,ng_main=Co)
	CE=Im[CD];AN=BW+2.25*BY;A5=log2(h);BC=E(P,e);Gw=log2(2.**AN*6e3+2.**FN*2e2+2.**FO*2e2)-A5;Gx=_U.bit_length();HX=1695744+2**17+147456+184320+49152;HY=92160+2**15+36864+46080+12288;E7=DESC.Bv((_U*_U).bit_length())[0];Gy=W19_SM_REL_IR if(W19_SM_FAST_ON and SM_CRT_ON)else(24*(2*(_U*_U).bit_length())*(6.*E7+4e2)+12*(2*Gx)*E7+1e6);Gz=AN+log2(Gy)-A5;_mh=W13_MINOR_HARVEST_ON;_wm=o(_mh and W10_COF_4ARY_ON and W9_CSRT_COF_ON);G_=log2(2.**53+2.**54+27e9+EW+(((2 if _w20b else 1)*32*461879*W19_NOP+(1<<30))if _w19p else(53165963315104+(1<<30))if _wp else D)+64.*C3+2.**(AN+22.)+2.**(AN+14.)+2.**57+8.*C3*5e1+DT*Cb*l/(8184. if _mh else 2041.)*28.+Di*(257552.+8192.*D5)+(1<<BQ)*(D3+D4)+(1<<CT)*Be)-A5;H0=log2(1.25506*2.**BC/(BC*L));H1=H0+(W19_FB_BITS if(W19_FB_ARTIN_ON and _mh)else 16.1 if _mh else 18.)-A5;H2=AM.Kz(Q0[__name__],2.**AN,P,e,w13_minor=_wm,w19_split=o(W19_SPLIT_FAST_ON and _wm));H3=log2(H2['total_ir'])-A5+A;H4=ceil(BC-6.+.53);H5=H(2.**(BC-6.+.53-A-1)*((_1(2.**(A+1),J)if _wm else BR(2.**(A+1)))+3.*2.**(A+1))for A in C(H4));H6=(log2(_PP.w19_gtree_ir(Q0[__name__],P,e,Ak))-A5)if(W19_GTREE_FB_ON and _wm)else(log2(2.*H5)-A5);H7=AN+log2(4e2/h);H8=5e1-A5;CF=W(collection=GM,chi_setup=H8,la=X['la'],gen=X['gen'],lists=GR,two_logs=CE['two_log'],canon=Gw,sm=Gz,misc=G_,fb=H1,split=H3,gtree=H6,log_reconstruct=H7,cert=50.000001,verify=11.000001,wrapper=53.712288)
	if track=='bn254-pairing-inversion':CF['output']=log2(KP/h)
	H9=2.**-539 if W10_EMIT8_CHERNOFF_ON and W9_PT_FLAT3L_ON else EZ;CG=log2(H(2.**A for A in CF.values()));E2=ceil(2.**X[CJ]);HZ=2.**CG/2.**Ez;E8=W(descent_repeat_ideal=CE.get('p_repeat_loss',D),storage_cap_abort=H9);E9=A-H(E8.values());EA=f"{F(floor(E9*1e6)/1e6,Ex):.6f}";CH=O(EA);BD=V(-(-(O(39,100)*2**64)//CH));HA=O(BD,2**64)*CH>=O(39,100);HB=O(BD-1,2**64)*CH<O(39,100);EB=ceil(CG*1e9)/1e9;EC=log2(A+M(O(BD,2**64))*2.**EB);ED=ceil(EC*1e9);Ha=f"{ED/1e9:.9f}";HC=q(Ae[B][A]>Ae[B+1][A]for A in('N_sw_U','N_l_U')for B in C(8));HD=BB['N_sw_max']<Ag*A7 and BB['N_l_max']<Dr*A7 and BB['k5_exp_max']<Ds and E(A['tab_r_max']for A in Ae)<Dt;return W(track=track,c_tail_z6=AP,op=OP,pt=W(on=PT_ON,build_ir_log2=log2(PT_BUILD_IR),build_ir_b_log2=log2(_z),lat_lll_c_per_orbit=B8+(PT_CERT_IR+PT_BUILD_IR),lat_lll_c_per_orbit_b=B8+(PT_CERT_IR+_z)),pool=W(n_total=J[CK],n_in=f,n_prim_in=J[A8],frac_reg=AU,frac_reg_analytic=Bd['frac_reg_analytic']),geometry=W(log2_V=Cr,log2_Na_shell=log2(Aw/K),log2_N5=log2(AY),Ra=N(AG,2),Rb_GA=N(AH,2),sb_row=Bd['sb_row'],max_sb=Bd['max_sb'],p_occ_b2=Bu/E(Bt,A),p_ent_b2=G6/E(Bt,A),r_g=FI,sf=B0,s0=Fk,score_arena_log2=FS,n_sc_nodes_exp=EX,stor_bound=GZ,live_score_total_log2=N(log2(GS),4),cs_blocks_max=Dj,n5_disc_ub_log2=N(log2(Ge),4),list_1node_ram_log2=Dm,b1_lists_log2=N(log2((B9+BA)/A4),4),lists_8x_log2=N(log2((B9*8/x+BA+B3)/A4),4),lists_node_max_log2=N(log2((B9*8/x+BA+B3+Do)/A4+Dn),4),b1_build_scratch_log2=N(log2(Dk),4),emit_1own_ram_log2=GV,score_1node_ram_log2=GU,b2_1p_ram_log2=FT,b2_build_1p_ram_log2=Cz,ram_log2=Dq,peak_global_ram_cap_log2=GY,sup_nf_bits=N(D0,2),sup_ng_bits=N(D1,2)),per_cell=W(total=De,rep_lo=B2,occ_sb=Bv,hi_ap=Bw,lat_b2=DU,lat_lll=By,scan_zero=DY,cof=DI),la=W(bw=[X['m'],X['n']],log2_N_cap=X['log2_N_cap'],log2_Ns_cap=X[CJ],spmv_mem_log2=N(X['spmv_mem_log2'],4),pm_basis_mem_log2=N(X['pm_basis_mem_log2'],4),mem_1own_log2=X[CI],fits_1own=X[CI]<64.,ladder_all4_monotonic=HC,all_runs_28_below_4caps=HD,filtsim_cur20=Gi,filtsim_cur28=BB,peel=CC),descent=CE,rows=CF,exp_run=CG,exp_run_decl=f"{EB:.9f}",fail_terms=E8,succ_exact=E9,succ_decl=EA,K_gate=BD,gate_passes=HA,gate_prev_fails=HB,claim_exact=EC,score_numerator=str(ED))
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
	S=c;V=T.sumprod;O=[[V(a,S[A][B])for B in C(6)]for A in C(6)];P=[[V(b,S[A][B])for B in C(6)]for A in C(6)];N=T.gcd(AJ(O),AJ(P))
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
def _mh_k(a,b,S=44):
	B,F,G,C,Q,R,T,U=AP[S];A=(a[0]+(a[1]<<C)+(a[2]<<Q)+(a[3]<<R)+(a[4]<<T)+(a[5]<<U))*(b[0]+(b[1]<<C)+(b[2]<<Q)+(b[3]<<R)+(b[4]<<T)+(b[5]<<U));P=A&G
	if P>=F:P-=B;A+=B
	A>>=C;N=A&G
	if N>=F:N-=B;A+=B
	A>>=C;O=A&G
	if O>=F:O-=B;A+=B
	A>>=C;L=A&G
	if L>=F:L-=B;A+=B
	A>>=C;J=A&G
	if J>=F:J-=B;A+=B
	A>>=C;K=A&G
	if K>=F:K-=B;A+=B
	A>>=C;D=A&G
	if D>=F:D-=B;A+=B
	A>>=C;E=A&G
	if E>=F:E-=B;A+=B
	A>>=C;H=A&G
	if H>=F:H-=B;A+=B
	A>>=C;I=A&G
	if I>=F:I-=B;A+=B
	M=A>>C
	if M:I+=2*M;H-=M;E-=2*M;K+=4*M;J-=3*M
	if I:H+=2*I;E-=I;D-=2*I;J+=4*I;L-=3*I
	if H:E+=2*H;D-=H;K-=2*H;L+=4*H;O-=3*H
	if E:D+=2*E;K-=E;J-=2*E;O+=4*E;N-=3*E
	if D:K+=2*D;J-=D;L-=2*D;N+=4*D;P-=3*D
	return P,N,O,L,J,K
