_A5='other';_A4='//@end';_A3='staddh';_A2='st64b';_A1='ccmp';_A0='tbnz';_o='adr';_m='cbnz';_k='cbz';_i='bl';_h='uxtw';_Z='cmn';_V='stp';_P='//';_L='\\';_K='blr';_J='ldadd';_I='ld64b';_H='ldpsw';_G='sxtw';_F='#';_E='w';_D=None;_C='ram_log2';_B=_D;_A=_B;r=tuple;o=next;AH=_A;U=all;T=zip;M=round;N=max;K=float;J=int;I=len;H=sum;C=range;import sys;from fractions import Fraction as F;from itertools import product;from math import isqrt,log2;G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];S=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]];G_SC=196608;R_A_MAX=F(350,1);_7,s=1764,1000;DELTA=F(700,10000);_6=F(700,10000);Jc,KD=F(17,20),F(17,20);O=F(45,100),F(85,100);M1=49,52;V=1<<48;OO=423;AI=128;NT=1+OO*AI;AJ=38;A3=64;Y=1<<27;N_B=1<<16;P=1<<14;q=1<<16;A4=1<<16;A5=1<<57;Mn=64;A6=261,243,228,173,173,173;l=347,323,302,230,230,230;v=r(2*A+1 for A in A6);w=r(2*A+1 for A in l);W=1
for t in v:W*=t
Z=1
for t in w:Z*=t
m=Z;a=1<<52;AK=(1<<37)*8;AL=1<<31;A7=8388608;AM=8*A7;A8=1<<42;y=1<<25;B=8;Lb=1909;E=50;L9=8316803598542081;OI=51;KM=0xec60b5ca2db648;z=30*(1<<59);A0=56.5;AX,AY,AZ=63.8,62.5,59.5;A=96;X=F(355,113)
def D(q):q=F(q);return F(-((-q.numerator<<A)//q.denominator),1<<A)
def dn(q):q=F(q);return F((q.numerator<<A)//q.denominator,1<<A)
def _9(q):q=F(q);assert q>=0;C=(q.numerator<<2*A)//q.denominator+1;B=isqrt(C);B+=B*B<C;return F(B,1<<A)
def J5(q):q=F(q);return F(isqrt((q.numerator<<2*A)//q.denominator),1<<A)
def det(M):
	M=[[F(A)for A in A]for A in M];B=I(M);D=F(1)
	for A in C(B):
		E=o(B for B in C(A,B)if M[B][A]!=0)
		if E!=A:M[A],M[E]=M[E],M[A];D=-D
		D*=M[A][A]
		for G in C(A+1,B):H=M[G][A]/M[A][A];M[G]=[M[G][B]-H*M[A][B]for B in C(B)]
	return D
def AN(M):
	D=I(M);A=[[F(M[A][B])for B in C(D)]+[F(J(A==B))for B in C(D)]for A in C(D)]
	for B in C(D):
		G=o(C for C in C(B,D)if A[C][B]!=0);A[B],A[G]=A[G],A[B];H=A[B][B];A[B]=[A/H for A in A[B]]
		for E in C(D):
			if E!=B and A[E][B]:K=A[E][B];A[E]=[A[E][C]-K*A[B][C]for C in C(2*D)]
	return[A[D:]for A in A]
mm=lambda A,B:[[H(A[D][C]*B[C][E]for C in C(I(B)))for E in C(I(B[0]))]for D in C(I(A))];L=lambda A:[list(A)for A in T(*A)]
def x(M):A=I(M);return N(F(H(B[D]*M[D][E]*B[E]for D in C(A)for E in C(A)),4)for B in product((1,-1),repeat=A))
b={6:D(X**3/6),5:D(8*X**2/15),4:D(X**2/2),3:D(4*X/3),2:D(X)}
class c:
	def __init__(A,M):A.n=I(M);A.h=_9(x(M));A.isd=D(1/J5(det(M)))
	def vol(A,R2,pad=True):B=_9(R2)+(A.h if pad else 0);return D(b[A.n]*B**A.n*A.isd)
assert mm(L(S),mm(G,S))==G,'G not S-invariant';AO=mm(S,S);assert mm(S,AO)==[[J(A==B)for B in C(6)]for A in C(6)]
for Q in([1,2,3,4,5,6],[0,0,0,7,-2,5]):d=Q[3],-Q[4],Q[5];f=[H(S[B][A]*Q[A]for A in C(6))for B in C(6)];assert(f[3],-f[4],f[5])==(d[1],d[2],d[0])
assert DELTA>=_6;j=_7*G_SC*R_A_MAX**2;assert(1+_6)*_7*G_SC*R_A_MAX**2<=(1+DELTA)*j;R=j/_7;B2=j/s;E6=c(G)
def e(i):return[J(i==A)for A in C(6)]
def add(*A):return[H(A)for A in T(*A)]
def neg(v):return[-A for A in v]
A9={'s_x=0':([0,0,0,1,-1,1],[e(0),e(1),e(2),add(e(3),e(4)),add(e(4),e(5))]),'x0=x1':([0,0,0,1,1,0],[e(0),e(1),e(2),add(e(3),neg(e(4))),e(5)]),'x1=x2':([0,0,0,0,1,1],[e(0),e(1),e(2),e(3),add(e(4),neg(e(5)))]),'x2=x0':([0,0,0,1,0,-1],[e(0),e(1),e(2),add(e(3),e(5)),e(4)])};n=[]
for(AP,(A1,g))in A9.items():assert U(H(A*B for(A,B)in T(A1,A))==0 for A in g);AQ=o(e(A)for A in C(6)if abs(H(A*B for(A,B)in T(A1,e(A))))==1);assert abs(det(L(g+[AQ])))==1;p=L(g);n.append(c(mm(L(p),mm(G,p))))
AR=c([A[:3]for A in G[:3]]);AS=c([A[1:]for A in G[1:]])
def AA(s):A=s*R;return D((E6.vol(A)+H(B.vol(A)for B in n)+AR.vol(A))/6)
def MI(s):A=s*B2;return D((E6.vol(A)+AS.vol(A)+2)/2)
def AB(u):return J(MI(min(u,KD)+DELTA))+1+NT
k=[[F(G[A][B])-F(G[A][0]*G[0][B],G[0][0])for B in C(1,6)]for A in C(1,6)];Aa=D(1/J5(det(k)));AT=c(k);AC=[]
for(AP,(A1,g))in A9.items():AD=[A[1:]for A in g if A[0]==0];assert I(AD)==4;AF=L(AD);AC.append(c(mm(L(AF),mm(k,AF))))
AU=c([A[:2]for A in k[:2]])
def A2(s):A=s*R;B=D((AT.vol(A)+H(B.vol(A)for B in AC)+AU.vol(A))/6);return D(AA(s)/A3+B)
Ha_EXACT=J(AA(Jc+DELTA))+1;Ny=1+Ha_EXACT
def MF(ra=350,eps=700):global R_A_MAX,DELTA,_6,j,R,B2,Ha_EXACT,Ny;R_A_MAX=F(ra,1);DELTA=_6=F(eps,10000);j=_7*G_SC*R_A_MAX**2;R=j/_7;B2=j/s;Ha_EXACT=J(AA(Jc+DELTA))+1;Ny=1+Ha_EXACT
def _0(w14_wrap=False,w18_g10=False,w19_g14=False):
	it=F(0);rt=F(0);nc=F(0);ms=F(0)
	for d in C(26):
		nn=4**(25-d);dp=(382*4**d+63)//64;it+=F(nn*dp*8);rt+=F(nn*(dp+2)*8)
		if d>=1:
			u=(382*4**(d-1)+63)//64;rq=N(4*u+6,dp+6);mp,um=(14,384)if w19_g14 else(10,256)if w18_g10 else((7,192)if d<=22 else(5,128)if d==23 else(4,96)if d==24 else(8,198));gr=(rq*64+um-1)//um;ab=(gr-1).bit_length();gi=1<<ab
			if ab>=3 and 3*(1<<ab-2)>=gr:gi=3*(1<<ab-2)
			nc+=F(nn*4*gi*mp*8);sc=F(6*gi*mp*8)
			if sc>ms:ms=sc
	h=14 if w19_g14 else 10 if w18_g10 else 8;i=1<<50 if w19_g14 else 1<<51;lm=F(24*(1<<50));dn=F(4*i*h*8);di=F(2*((382*4**25+63)//64+2)*8);f0=F(L9*8)+(it+rt+2*nc-2*dn-di)/4+2*dn+di+ms+lm/4;bx=F((KM+5)//6*8)+f0*F(396,382);wb=F(2*((198*(1<<51)+63)//64)*8+i*h*8+3*i*h*8,4)if w14_wrap else F(0);return D(N(f0,bx)+wb)
W22_CRT14_B=3324170471168;W23_CRT14_B=2305983746702049280;W24_CRT_EXTRA_B=6052280011968
def s4_cy_node_bytes(H_bits,L,pb,crt_b=W23_CRT14_B):
	dp=(H_bits*(1<<L)+63)//64;rq=2*dp+64;gr=(rq*64+383)//384;ab=N(2,(gr-1).bit_length());gi=1<<ab
	if ab>=3 and 3*(1<<ab-2)>=gr:gi=3*(1<<ab-2)
	return(L+8)*(dp+64)*8+16*gi*14*8+((J(pb)+63)//64)*8+crt_b
def main(w10_e8=False,w10_cof=False,w11_dmr=False,w13_polx=False,w14_hires=False,w14_wrap=False,w15_2z=False,w17_16t=False,w17_sz4d=False,w18_g10=False,w19_g14=False,w19_polx2b=False,w20_pp3i=False,w22_dead_a=False,w22_crt14=False,w23_crt14=False,w24_crt=False):c=AB(O[0]);I=AB(O[1]);S,T=M1;assert c<=1<<S and I<=1<<T;AO=1<<S;AP=1<<T;L=A2(Jc);v=min(Jc,F(1)-O[0]+DELTA);w=A2(v);a2=704*globals()[_E][1]*globals()[_E][2]*globals()[_E][3]*globals()[_E][4]*globals()[_E][5];assert a2==0x5feabc5792ab40 and a2%64==0;assert(not w14_hires)or((1<<28)*8+(1<<28)*1024<=A8);assert(not w15_2z)or((9<<25)*8+(9<<25)*1024<=A8);a3=F(a2)if w11_dmr else F(I);a0=(1+J(D(F(Ha_EXACT)*F(9855,10000)))+1)if w22_dead_a else Ny;i=D(F(a0)*a3);Q=J(MI(KD+DELTA))+1;k=(a0-1)if w22_dead_a else Ha_EXACT;assert k<=J(A3*L);X=AN(G);x=[_9((Jc+DELTA)*R*X[A][A])for A in C(6)];A1=[_9((KD+DELTA)*B2*X[A][A])for A in C(6)];A7=[_9((F(1)+DELTA)*R*X[A][A])for A in C(6)];A9=[_9((F(1)+DELTA)*B2*X[A][A])for A in C(6)];n=U(A7[A]<F(A6[A]+1)for A in C(6))and U(A9[A]<F(l[A]+1)for A in C(6))and 8*W<1<<64 and Z<1<<59;o=I<=a and c<=1<<S and I<=1<<T and Q<a and V+I<1<<52;AA=q;AC=1;p=8*(1<<B);AD=Lb*8+(B+1)*p*8+H((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(Lb,p)*8+24*(1<<B);r=7*(1<<E);AE=L9*8+(E+1)*r*8+H((1<<E-A)*(7*(1<<A)+E+4)for A in C(E+1))*8+8*N(L9,r)*8+24*(1<<E)+N_B*P;d=4*(1<<OI);AF=(KM+d)*8+(OI+1)*d*8+H((1<<OI-A)*(4*(1<<A)+OI+4)for A in C(OI+1))*8+8*N(KM,d)*8+24*(1<<OI)+N_B*P;a1=(F(W23_CRT14_B)if w23_crt14 else(F(W22_CRT14_B)if w22_crt14 else F(0)))+(F(W24_CRT_EXTRA_B)if w24_crt else F(0));e=(_0(w14_wrap=w14_wrap,w18_g10=w18_g10,w19_g14=w19_g14)if w10_cof else N(AE,AF))+a1;f=16*Q+y+(1<<30);b=D(a3+17*q+(1<<20));AG=-(-b.numerator//b.denominator>>AJ)+1;g=8*W+(0 if w11_dmr else 8*m)+17*a0*A4+A5+8*a0+32*Q+(1<<14)+AK+AL+A8+(1<<54 if w10_e8 else 1<<61)+((461879*((2*181835112 if w20_pp3i else 181835112)if w19_polx2b else 11737319 if w17_16t else 3597115)*8+(1<<29))if w13_polx else 0)+(14632800 if w17_sz4d else 0);AI=F(2)**57 if A0<=57 else AH;s=z+AI+1072*L;t=D(i+a0*(17*q+(1<<20))+Y*s+N_B*f+g+(4*e if w10_cof else e)+F(2)**64+F(2)**64+F(2)**60);A=lambda x:K(log2(F(x).numerator)-log2(F(x).denominator))+5e-07;AM=[(S,M(K(O[0]+DELTA),7),M(A(L),4)),(T,M(K(O[1]+DELTA),7),M(A(w),4))];h=dict(T12_MAX_log2=A(j),corner_h_a=K(E6.h/J5(R)),corner_h_b=K(E6.h/J5(B2)),CB0_log2=A(c),CB1_log2=A(I),Ea_plus_log2=A(k),Eb_plus_log2=A(Q),SA1_log2=A(L),SB1_log2=A(L),n_sc_nodes=a0,max_rows_per_Cs=AC,epoch_buf_bytes=AA,skew_stride_bytes=A4,stageb_g_L=B,bcoord_node_log2=A(f),f_node_L=E,f_node_log2=A(e),levels=AM,score_rows_total_log2=A(i),score_node_log2=A(b),score_node_blocks_log2=A(AG),emitter_log2=A(g),list_node_log2=A(s),list_pool_cap_log2=A(z),machine_total_log2=A(t),box_ok=n,sink_ok=o,amax=[M(K(A),2)for A in x],bmax=[M(K(A),2)for A in A1]);u=dict(box_ok=n,sink_ok=o,stageb_g_fits_ok=AD<=y,bcoord_node_lt_2_64=f<1<<64,f_node_lt_2_64=e<1<<64,score_node_lt_2_64=b<F(2)**64,dummy_arena_ok=42*Q*8<A5,emitter_lt_2_64=g<2**64,machine_lt_2_100=t<F(2)**100);h['checks']=u;h['ok']=U(u.values());return h
def ko(p):
	I=',';import io;C={};D=_A;E=[]
	for A in open(p,encoding='ascii').read().split('\n'):
		if A.startswith('.macro '):
			J=A.split(_A,2);F=J[1]
			if len(F)==1 and F!='b'and F.isalpha()or F.startswith(('K_','J','Y')):D=F;C[D]=[A.strip()for A in J[2].split(I)]if len(J)>2 else[],[];continue
		if D is not _A:
			if A=='.endm':D=_A
			else:C[D][1].append(A)
			continue
		G=A.split(_A,1)
		if G and G[0]in C:
			K,L=C[G[0]];M=[A.strip()for A in G[1].split(I)]if len(G)>1 else[]
			for B in L:
				for(N,O)in zip(K,M):B=B.replace(_L+N,O)
				E.append(B)
		else:E.append(A)
	for R in range(8):
		P=[];Q=0
		for A in E:
			H=A.split(_A,1)
			if H and H[0]in C:
				K,L=C[H[0]];M=[A.strip()for A in H[1].split(I)]if len(H)>1 else[];Q=1
				for B in L:
					for(N,O)in zip(K,M):B=B.replace(_L+N,O)
					P.append(B)
			else:P.append(A)
		E=P
		if not Q:break
	return io.StringIO('\n'.join(A if A==''or A[:2]==_P or A[-1]==':'or A[0]==' 'else' '+A.replace(I,', ')for A in E))
def Kz(M,R,lf,lg,w13_minor=False,w19_split=False):
	if w19_split:import pt_pop as _pp;return _pp.w19_split_kz(M,R,lf,lg)
	H=.0;import math as A;N=A.log(2.);O=H;I=H;F={};i=(lambda x:M._1(x,True))if w13_minor else M.Jb;u=(lambda x:M._1(x,False))if w13_minor else M.MQ
	Q0=A.ceil;Q1=A.log2
	for(a,J,E,K,L)in(('f',M.Jd,lf,448,7),('g',M.JV,lg,512,8)):
		P=K//33;C=R*L;B=Q0(M.K4(H,33.,J)/64.);b=Q0(C/B);Q=Q0(Q1(max(2.,B)));c=Q*(i(B)+16.*B)+b*(3.*i(B)+Q*(i(B)+u(B)+16.*B))+R*(2.*(2.*K*(12.*L+16.))+4e4);D=Q0(Q0(M.K4(33.,E,J)/64.)/4.);d=1.25506*2.**(.5*E)/(.5*E*N)+J*1.25506*2.**E/(E*N);S=max(1,Q0(Q1(d))-2);e=4.*S*(i(D)+16.*D);f=Q0(Q1(max(2.,C)));g=3.*i(C)+f*(i(C)+u(C)+16.*C);T=U=V=H;a0=32680. if w13_minor else(2.*(2.*K*(12.*L+16.))+25e3)
		for W in range(S):X=min(1.,(P-1.)/2.**W);Y=X*(P/2.)*R;T+=min(1.,Y/2.**W)*12.6*i(D);U+=X*g;V+=Y*a0
		Z=c+e+T+U+V+R*6e5+R*35.*2.**19;F[a]=Z;O+=Z;G=max(2,Q0(Q1(D)));h=3.*(1<<G-2)if G>=3 and 3*(1<<G-2)>=D else float(1<<G);I=max(I,28.*h+24.*D+32.*C+8.*R)
	F['total_ir']=O;F[_C]=Q1(I);return F
def verify_w6_fb_and_split(M,seed=20261220):
	import math as G,random as r,v20_lat_b2 as L;s=[(1,1),(0,-1),(-1,0),(1,0)];t=[(1,-1),(0,1),(-1,0),(1,0)];P=[[0,0]for A in range(7)]
	for H in range(4):
		for Q in range(4):W,X=s[H];Y,Z=t[Q];P[H+Q][0]+=W*Y-2*X*Z;P[H+Q][1]+=W*Z+X*Y
	a=all(P[A]==[M._f[A],0]for A in range(7));D=r.Random(seed);I=[];A=(1<<64)+(D.randrange(1<<60)|1)
	while len(I)<128:
		if M.LE(A):I.append(A)
		A+=2
	def u(c0,c1,c2,p):
		def D(a,b):
			A=[0]*5
			for D in range(3):
				for E in range(3):A[D+E]=(A[D+E]+a[D]*b[E])%p
			for B in(4,3):
				C=A[B]
				if C:A[B-1]=(A[B-1]-C*c2)%p;A[B-2]=(A[B-2]-C*c1)%p;A[B-3]=(A[B-3]-C*c0)%p
			return A[:3]
		A=[1,0,0];B=[0,1,0];C=p
		while C:
			if C&1:A=D(A,B)
			B=D(B,B);C>>=1
		A[1]=(A[1]-1)%p;return A==[0,0,0]
	N=b=v=E=0
	for A in I:
		E+=4
		if A&7 not in(1,3):continue
		c=L.Ic(-2%A,A);E+=200
		if c<0:N+=1;continue
		for w in(1,-1):
			d=w*c%A;e=(1+d)%A;f=-d%A;g=-1%A;E+=780
			if not u(e,f,g,A):continue
			b+=1;h=M._0([e,f,g,1],A);E+=1200
			if len(h)!=3:N+=1;continue
			for i in h:
				if L._N(M._f,i,A)!=0:N+=1
				j=-((M._g+1)%A*L._N(M._l,i,A)+2)%A
				if j and L.Ic(pow(j,-1,A),A)>0:v+=2
				E+=220
	x=E*48./len(I);k=M._j(4096);R=[A for A in k if A<=64];S=[A for A in k if A>64];l=1
	for B in R:l*=B
	F=len(S)
	while not M.LE(F):F+=1
	y=D.randrange(1,F);z=D.randrange(0,F);m=G.ceil(G.log2(F));n={}
	for(H,B)in enumerate(S):n.setdefault((y*H+z)%F,[]).append(B)
	def T(lo,hi):
		if hi-lo==1:
			A=1
			for E in n.get(lo,()):A*=E
			return A,_B,_B
		B=(lo+hi)//2;C=T(lo,B);D=T(B,hi);return C[0]*D[0],C,D
	A0=T(0,1<<m);o=0;p=[0]*m
	for q in range(128):
		J={};U=1
		for q in range(D.randint(1,4)):B=D.choice(R);J[B]=J.get(B,0)+1;U*=B
		for q in range(D.randint(1,5)):B=D.choice(S);J[B]=J.get(B,0)+1;U*=B
		C={};O=U
		if G.gcd(O,l)>1:
			for B in R:
				while O%B==0:O//=B;C[B]=C.get(B,0)+1
		def K(v):
			if v<=1:return[]
			if v<=4096:C[v]=C.get(v,0)+1;return[]
			for B in range(2,13):
				D=round(v**(1./B))
				for A in(D-1,D,D+1):
					if 1<A<=4096 and A**B==v:C[A]=C.get(A,0)+B;return[]
			return[v]
		def V(nd,fr,dp):
			if not fr:return
			if nd[1]is _B:
				for A in fr:C[A]=C.get(A,0)+1
				return
			p[dp]+=len(fr);J=nd[1][0];E=[];F=[]
			for A in fr:
				B=G.gcd(A,J%A)
				if B==1:F.extend(K(A))
				elif B==A:E.extend(K(A))
				else:
					I=B;D=A//B
					while 1:
						H=G.gcd(D,B)
						if H==1:break
						I*=H;D//=H
					E.extend(K(I))
					if D>1:F.extend(K(D))
			V(nd[1],E,dp+1);V(nd[2],F,dp+1)
		V(A0,K(O),0)
		if C!=J:o+=1
	A1=Kz(M,2.**47,M.OP['lf'],M.OP['lg']);return dict(ok=a and N==0 and b>0 and x<=2.**18 and o==0 and A1[_C]<64.,alg_ok=a,fb_primes=len(I),split_live_by_depth=p[:8])
import re as _re;_M=(1<<64)-1;Ah=_re.compile(',(?![^\\[]*\\])').split;Ad={};Ac={'eq':0,'ne':1,'cs':2,'hs':2,'cc':3,'lo':3,'mi':4,'pl':5,'vs':6,'vc':7,'hi':8,'ls':9,'ge':10,'lt':11,'gt':12,'le':13,'al':14};Ag='ldr','ldar','ldur','ldrh','ldrb','ldrsw','ldrsh','ldrsb','str','strh','strb','ldp',_H,_V;Af=_I,_A2,_J,'stadd','staddb',_A3;Al='add','sub','adds','subs','adc','adcs','sbc','sbcs','cmp',_Z;Ak='and','orr','eor','bic','ands','tst','orn','eon'
def Ab(c,F):N,Z,C,V=F;return(Z,1-Z,C,1-C,N,1-N,V,1-V,C and not Z,not C or Z,N==V,N!=V,not Z and N==V,Z or N!=V,1)[c]
def _e(t):
	M={};mc=rc=iv=_D;F=[];rn=0;rb=[];ia=[]
	for r in t.splitlines():
		s=r.strip()
		if s.startswith(('//@seg ',_A4)):F.append(s if s[3]=='s'else _A4);continue
		a=r.split(_P,1)[0].strip()
		if not a or a.startswith('.arch'):continue
		if a.startswith('.macro '):z=a[7:].split(_D,1);mc=z[0];M[mc]=[x.strip()for x in z[1].split(',')]if len(z)>1 else[],[];continue
		if a=='.endm':mc=_D;continue
		if mc:M[mc][1].append(a);continue
		if a.startswith('.rept '):rc='r';rn=int(a.split()[1]);rb=[];continue
		if a.startswith('.irp '):rc='i';z=a[5:].split(',');iv=z[0].strip();ia=[x.strip()for x in z[1:]];rb=[];continue
		if a=='.endr':F.extend(rb*rn if rc=='r'else[x.replace(_L+iv,v)for v in ia for x in rb]);rc=_D;continue
		(rb if rc else F).append(a)
	def er(d,ps,ar):
		for(k,v)in zip(ps,ar):d=d.replace(_L+k,v)
		return d
	def ex(ls):
		o=[]
		for e in ls:
			if e.startswith('//@'):o.append(e);continue
			z=e.split(_D,1)
			if z[0]in M:ps,bd=M[z[0]];ar=[x.strip()for x in z[1].split(',')]if len(z)>1 else[];o.extend(ex(bd if not ps else[er(d,ps,ar)for d in bd]))
			else:o.append(e)
		return o
	return ex(F)
def _s(p,sg=_D,pfx=_D):
	O={};D,J,S=[],{},[];c=_D
	for a in _e(ko(p).read()):
		if a.startswith('//@seg '):c=a.split()[1];O.setdefault(c,[]);continue
		if a==_A4:c=_D;continue
		if not c:continue
		if pfx is not _D:
			if c.startswith(pfx):
				if a.endswith(':'):J[a[:-1]]=len(D)
				elif not a.startswith('.'):D.append(a);S.append(c)
		elif not a.startswith('.')or a.startswith('.L'):O[c].append(a)
	return(D,J,S)if pfx is not _D else O if sg is _D else O.get(sg,[])if isinstance(sg,str)else[x for k in sg for x in O.get(k,[])]
def _l(p,sg):
	O=_s(p);K=O.get(sg,[])if isinstance(sg,str)else[x for(k,v)in O.items()if k in sg for x in v];R={};F=[];V={}
	for a in K:
		if a.endswith(':'):
			s=a[:-1]
			if s.isdigit():V.setdefault(s,[]).append(len(F))
			else:R[s]=len(F)
		else:F.append(a)
	for(w,a)in enumerate(F):
		if len(a)>2 and a[-1]=='f'and a[-2].isdigit()and a[-3]in' ,':h=a[-2];x=next(x for x in V[h]if x>w);y=f"__n{h}_{x}";R[y]=x;F[w]=a[:-2]+y
	return F,R
def _2(t,pt=0,dst=0):
	t=t.strip()
	if t in('xzr','wzr'):return 33 if pt and dst else 31 if pt else 32,t[0]==_E
	if t in('sp','wsp'):return 32 if pt else 31,t[0]==_E
	return int(t[1:]),t[0]==_E
def _8(t):t=t.strip().lstrip(_F);return~int(t[1:],0)&_M if t[0]=='~'else int(t,0)
def Aj(s,ex=_D,pt=0):
	p=[x.strip()for x in s.strip('[]!').split(',')];rb=_2(p[0],pt)[0]
	if ex:return rb,0,_8(ex),3
	if len(p)==1:return rb,0,0,0
	if p[1][0]==_F:return rb,0,_8(p[1]),2 if s[-1]=='!'else 0
	rm=_2(p[1],pt)[0];z=p[2].split()if len(p)>2 else[];sh=int(z[-1].lstrip(_F))if z and _F in z[-1]else 0;md=4 if z and z[0]==_G else 5 if z and z[0]==_h else 1;return rb,rm,sh,md
def _c(ins,lb=_D,pt=0):
	k=tuple(ins),_D if lb is _D else tuple(sorted(lb.items())),pt
	if k in Ad:return Ad[k]
	cd=[];nl={};L={}if lb is _D else dict(lb)
	for a in ins:
		a=a.strip()
		if lb is _D and(not a or a.startswith(_P)):continue
		if a.endswith(':'):
			n=a[:-1];nl.setdefault(n,[]).append(len(cd))if n.isdigit()else L.__setitem__(n,len(cd))
			if lb is not _D:cd.append(a)
		else:cd.append(a)
	def tg(t,i):
		if len(t)>1 and t[-1]in'fb'and t[:-1].isdigit():xs=nl[t[:-1]];return next(x for x in xs if x>i)if t[-1]=='f'else next(x for x in reversed(xs)if x<=i)
		return L.get(t,len(cd))
	P=[]
	for(i,ln)in enumerate(cd):
		if ln.endswith(':')or ln.startswith(_P)or ln=='nop':P.append((_D,));continue
		op,_,rs=ln.partition(' ');A=[x.strip()for x in Ah(rs)]if rs else[]
		try:
			if op in('b',_i)or op.startswith('b.'):P.append((op,tg(A[0],i)))
			elif op in(_k,_m,_o):P.append((op,_2(A[0],pt,op==_o),tg(A[1],i)))
			elif op in('tbz',_A0):P.append((op,_2(A[0],pt)[0],_8(A[1]),tg(A[2],i)))
			elif op in('ret','br',_K,'mrs','msr'):P.append((op,_2(A[op=='msr'],pt,op=='mrs')[0]if A else 30))
			elif op in Ag:pr=op in('ldp',_H,_V);ai=2 if pr else 1;ld=op[0]=='l';P.append((op,_2(A[0],pt,ld),_2(A[1],pt,ld)[0]if pr else 0,Aj(A[ai],A[ai+1]if len(A)>ai+1 else _D,pt)))
			elif op in Af:P.append((op,_2(A[0],pt,op==_I),_2(A[1],pt,1)[0]if op==_J else 0,_2(A[2 if op==_J else 1].strip('[]'),pt)[0]))
			else:
				q=[];nd=op not in('cmp',_Z,'tst',_A1,'ccmn')
				for(j,a)in enumerate(A):
					if a[0]==_F:q.append((1,_8(a)))
					elif a in Ac:q.append((2,Ac[a]))
					elif' 'in a:z=a.split();q.append((3,z[0],int(z[-1].lstrip(_F))if _F in z[-1]else 0))
					elif a in(_h,_G):q.append((3,a,0))
					else:q.append((0,)+_2(a,pt,nd and j==0))
				P.append((op,q))
		except Exception:P.append((_A5,ln))
	h=(P,L)if lb is _D else P;Ad[k]=h;return h
_W=4294967295
def _1(v):v&=_W;return v-(1<<32)if v>>31 else v
def _3(v):v&=_M;return v-(1<<64)if v>>63 else v
def _5(D,a,n,mo):return D.rd(a,n)if mo else int.from_bytes(D[a:a+n],'little')if isinstance(D,bytearray)else D.get(a,0)&(1<<8*n)-1
def _4(D,a,n,v,mo):
	v&=(1<<8*n)-1
	if mo:D.wr(a,n,v)
	elif isinstance(D,bytearray):D[a:a+n]=v.to_bytes(n,'little')
	else:D[a]=v
def Ai(ad,R):
	rb,rm,sh,md=ad;a=R[rb]&_M
	if md==0:return a+sh&_M
	if md==1:return a+(R[rm]<<sh)&_M
	if md==2:a=a+sh&_M;R[rb]=a;return a
	if md==3:R[rb]=a+sh&_M;return a
	v=R[rm]&_W;return a+((_1(v)if md==4 else v)<<sh)&_M
def Ae(t,R,F,M,B,ba,mo,Ft=ValueError):
	n='mneg';m='madd';l='sdiv';i='udiv';h='smull';g='smulh';f='umulh';e='mul';Z='cset';Y='cneg';X='csneg';V='csinc';U='rbit';T='clz';S='extr';Q='ubfiz';P='bfxil';O='bfi';N='sbfx';L='movk';K='movz';J='neg';I='mvn';H='umull';G='cinc';E='asr';C='lsr';A='lsl';op=t[0];W=_W
	if op in Ag:
		(rt,w),r2,ad=t[1],t[2],t[3];a=Ai(ad,R)
		if op in('ldp',_H,_V):
			sz=4 if w or op==_H else 8
			if op==_V:_4(M,a,sz,R[rt],mo);_4(M,a+sz&_M,sz,R[r2],mo)
			else:
				v1,v2=_5(M,a,sz,mo),_5(M,a+sz&_M,sz,mo)
				if op==_H:v1,v2=_1(v1)&_M,_1(v2)&_M
				R[rt],R[r2]=v1,v2
			return
		sz=4 if op=='ldrsw'else 2 if op[3:]in('h','sh')else 1 if op[3:]in('b','sb')else 4 if w else 8;sg=op[3:5]in('sw','sh','sb');D=M if B is _D or op not in('ldrb','strb')else B
		if op[0]=='l':
			v=_5(D,a,sz,mo)
			if sg and v>>8*sz-1:v-=1<<8*sz
			R[rt]=v&_M if sg else v&(W if w else _M)
		else:_4(D,a,sz,R[rt],mo)
		return
	if op in Af:
		(rt,w),r2,rn=t[1],t[2],t[3];a=R[rn]&_M
		if op in(_I,_A2):
			if a&63 or rt&1 or rt>22 or rt<=rn<rt+8 or not mo and rt<=18<rt+8:raise Ft('ls64')
			for j in range(8):
				if op==_I:R[rt+j]=_5(M,a+8*j,8,mo)
				else:_4(M,a+8*j,8,R[rt+j],mo)
		elif op in(_J,'stadd'):
			sz=4 if w else 8;v=_5(M,a,sz,mo);_4(M,a,sz,v+R[rt],mo)
			if op==_J:R[r2]=v
		else:
			if op==_A3 and a&1:raise Ft(_A3)
			sz=1 if op=='staddb'else 2;D=M if B is _D else B;_4(D,a,sz,_5(D,a,sz,mo)+R[rt],mo)
		return
	if op==_A5:raise Ft(str(t[1]))
	q=t[1];cm=op in('cmp',_Z,'tst',_A1,'ccmn');d0,w=(33 if mo else 32,q[0][2])if cm else(q[0][1],q[0][2]);mk=W if w else _M;sb=31 if w else 63;sn=_1 if w else _3
	if op in('mov',I,J,'negs',K,L):
		if op==L:k=q[2][2]if len(q)>2 else 0;R[d0]=R[d0]&mk&~(65535<<k)|q[1][1]<<k
		else:x=q[1];v=(x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk))<<(q[2][2]if op==K and len(q)>2 else 0);R[d0]=(~v if op==I else-v if op[:3]==J else v)&mk
	elif op in Al:
		i0=0 if cm else 1;x=q[i0];a=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);x=q[i0+1];b=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk)
		if len(q)>i0+2:sm,sh=q[i0+2][1],q[i0+2][2];b=(b<<sh if sm==A else b>>sh if sm==C else sn(b)>>sh if sm==E else _1(b)<<sh if sm==_G else(b&W)<<sh)&mk
		u=op[0]in'sc'and op!=_Z;a0=len(op)>2 and op[1:3]in('dc','bc');r=a-b-(1-F[2]if a0 else 0)if u else a+b+(F[2]if a0 else 0);d=r&mk
		if op[-1]=='s'or cm:F[0]=d>>sb&1;F[1]=int(d==0);F[2]=int(r>=0)if u else int(r>mk);F[3]=int((sn(a)-sn(b)if u else sn(a)+sn(b))!=sn(d))if not a0 else((a^b)&(a^d)if u else(a^d)&(b^d))>>sb&1
		R[d0]=d
	elif op in(_A1,'ccmn'):
		if Ab(q[3][1],F):x=q[0];a=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);x=q[1];b=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);u=op==_A1;r=a-b if u else a+b;d=r&mk;F[:]=[d>>sb&1,int(d==0),int(r>=0)if u else int(r>mk),int((sn(a)-sn(b)if u else sn(a)+sn(b))!=sn(d))]
		else:fv=q[2][1];F[:]=[fv>>3&1,fv>>2&1,fv>>1&1,fv&1]
	elif op in Ak:
		i0=0 if cm else 1;x=q[i0];a=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);x=q[i0+1];b=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk)
		if len(q)>i0+2:sm,sh=q[i0+2][1],q[i0+2][2];b=b<<sh&mk if sm==A else b>>sh
		d=(a|b if op=='orr'else a^b if op=='eor'else a&~b if op=='bic'else a|~b if op=='orn'else a^~b if op=='eon'else a&b)&mk
		if cm or op=='ands':F[:]=[d>>sb&1,int(d==0),0,0]
		R[d0]=d
	elif op in(A,C,E,'ror'):x=q[1];a=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);sh=q[2][1]if q[2][0]==1 else R[q[2][1]]&sb;R[d0]=(a<<sh if op==A else a>>sh if op==C else sn(a)>>sh if op==E else a>>sh|a<<sb+1-sh)&mk
	elif op in('ubfx',N,O,P,Q,S,T,U,_G,_h):
		x=q[1];a=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk)
		if op==T:R[d0]=sb+1-a.bit_length()
		elif op==U:R[d0]=int(format(a,f"0{sb+1}b")[::-1],2)
		elif op in(_G,_h):R[d0]=(_1(R[q[1][1]])if op==_G else R[q[1][1]]&W)&_M
		elif op==S:R[d0]=(a<<64|R[q[2][1]])>>q[3][1]&mk
		else:c,j=q[2][1],q[3][1];bm=(1<<j)-1;R[d0]=(R[d0]&mk&~(bm<<c)|(a&bm)<<c if op==O else R[d0]&mk&~bm|a>>c&bm if op==P else(a&bm)<<c if op==Q else(a>>c&bm)-(1<<j)if op==N and(a>>c&bm)>>j-1 else a>>c&bm)&mk
	elif op in('csel',V,X,G,Y,Z):
		c=Ab(q[-1][1],F)
		if op==Z:R[d0]=int(c)
		elif op in(G,Y):x=q[1];v=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);R[d0]=(v+int(c)if op==G else-v if c else v)&mk
		else:x=q[1];v1=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);x=q[2];v2=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);R[d0]=(v1 if c else v2+1 if op==V else-v2 if op==X else v2)&mk
	elif op in(e,f,g,H,h,i,l,m,'msub',n):
		x=q[1];a=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk);x=q[2];b=x[1]&mk if x[0]==1 else R[x[1]]&(W if x[2]else mk)
		if op in(H,h):R[d0]=((R[q[1][1]]&W)*(R[q[2][1]]&W)if op==H else _1(R[q[1][1]])*_1(R[q[2][1]]))&_M
		elif op==l:sa,a1=sn(a),sn(b);R[d0]=abs(sa)//abs(a1)*(1 if(sa<0)==(a1<0)else-1)&mk if a1 else 0
		else:R[d0]=(a*b if op==e else-a*b if op==n else(R[q[1][1]]&_M)*(R[q[2][1]]&_M)>>64 if op==f else _3(R[q[1][1]])*_3(R[q[2][1]])>>64 if op==g else(a//b if b else 0)if op==i else R[q[3][1]]+a*b if op==m else R[q[3][1]]-a*b)&mk
	else:raise Ft(op)
class Em:
	def __init__(S,P,m,bm=_D,ps=4,r0=0):S.P=P;S.x=[0]*33;S.m=m;S.m16=bm;S.ps=ps;S.r0=r0;S.N=S.Z=S.C=S.V=0
	def run(S,pc=0,stop=(),hook=_D,tally=_D,mx=20000000,pc_ge=_D):
		P,R,M,B,ps,r0=S.P,S.x,S.m,S.m16,S.ps,S.r0;ba=isinstance(M,bytearray);n=len(P);F=[int(S.N),int(S.Z),int(S.C),int(S.V)];st=sg=0;W=4294967295
		while 1:
			if stop and pc in stop:S.N,S.Z,S.C,S.V=F;return pc
			if pc>=n:break
			if hook and pc in hook:S.N,S.Z,S.C,S.V=F;hook[pc](S);F=[int(S.N),int(S.Z),int(S.C),int(S.V)];B=S.m16
			t=P[pc];op=t[0]
			if op is _D:pc+=1;continue
			if tally is not _D:tally[pc]=tally.get(pc,0)+1
			st+=1
			if pc_ge is not _D and pc>=pc_ge:sg+=1
			if st>mx:raise RuntimeError('a64')
			pc+=1
			if op=='b':pc=t[1]
			elif op==_i:R[30]=pc*ps;pc=t[1]
			elif op[0]=='b'and len(op)>2 and op[1]=='.':
				if Ab(Ac[op[2:]],F):pc=t[1]
			elif op in(_k,_m):
				r,w=t[1]
				if(R[r]&(W if w else _M)!=0)==(op==_m):pc=t[2]
			elif op in('tbz',_A0):
				if(R[t[1]]>>t[2]&1!=0)==(op==_A0):pc=t[3]
			elif op==_o:R[t[1][0]]=t[2]*ps
			elif op in('ret','br',_K):
				a=R[t[1]]
				if op=='ret'and(r0 is _D or a==r0):break
				if op==_K:R[30]=pc*ps
				if ps==4 and a&3:raise ValueError('al')
				pc=a>>2 if ps==4 else a
			elif op=='mrs':R[t[1]]=F[0]<<31|F[1]<<30|F[2]<<29|F[3]<<28
			elif op=='msr':v=R[t[1]];F[:]=[v>>31&1,v>>30&1,v>>29&1,v>>28&1]
			elif op in('mul','umulh','adds','adcs','subs','sbcs')and not t[1][0][2]and len(t[1])==3 and t[1][1][0]==0 and t[1][2][0]==0 and not t[1][1][2]and not t[1][2][2]:
				q=t[1];a=R[q[1][1]]&_M;b=R[q[2][1]]&_M;d0=q[0][1]
				if op=='mul':R[d0]=(a*b)&_M
				elif op=='umulh':R[d0]=(a*b)>>64
				elif op[0]=='a':
					r=a+b+(F[2]if op=='adcs'else 0);d=r&_M;F[0]=d>>63;F[1]=int(d==0);F[2]=int(r>_M);F[3]=((a^d)&(b^d))>>63;R[d0]=d
				else:
					r=a-b-(1-F[2]if op=='sbcs'else 0);d=r&_M;F[0]=d>>63;F[1]=int(d==0);F[2]=int(r>=0);F[3]=((a^b)&(a^d))>>63;R[d0]=d
			else:Ae(t,R,F,M,B,ba,0)
			R[32]=0
		S.N,S.Z,S.C,S.V=F;return sg if pc_ge is not _D else st
def _r(ins,rg,mm,lb=_D,bm=_D,ps=4,r0=_D,pc=0,mx=20000000,pc_ge=_D,stop=()):
	P=_c(ins,lb);P=P[0]if lb is _D else P;E=Em(P,mm,bm,ps,r0)
	for(k,v)in rg.items()if isinstance(rg,dict)else enumerate(rg):E.x[k]=v&_M
	if r0 is not _D and(not isinstance(rg,dict)or 30 not in rg):E.x[30]=r0
	c=E.run(pc,stop,mx=mx,pc_ge=pc_ge);return E.x[:32],mm,c,E