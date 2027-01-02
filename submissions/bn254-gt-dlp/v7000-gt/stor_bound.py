aI='ldrb';aJ='strb'
from math import log2 as aH;aG=dict;ar='n_strips';aB='little';aC='max_node_log2';aD='staddb';aE='max_row_B';aF='W_s'
_t=ar;_u='ccmn';ak=False;Ka=True;_a=isinstance;_b=range;_d=len;_n=enumerate;_p=int;_q=bytearray;av='other';ap='//@end';ao='staddh';au='st64b';al='ccmp';an='tbnz';_o='adr';_m='cbnz';_k='cbz';_i='bl';_h='uxtw';_Z='cmn';_V='stp';_P='//';_L='\\';_K='blr';_J='ldadd';_I='ld64b';_H='ldpsw';_G='sxtw';_F='#';_E='w';_D=None;_C='ram_log2';_B=_D;_A=_B;r=tuple;o=next;AH=_A;U=all;T=zip;M=round;N=max;K=float;J=_p;I=_d;H=sum;C=_b;import sys;from fractions import Fraction as F;from itertools import product;from math import isqrt,log2;G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];S=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]];Hx=196608;HL=F(350,1);_7,s=1764,1000;aj=F(700,10000);_6=F(700,10000);Jc,KD=F(17,20),F(17,20);O=F(45,100),F(85,100);M1=49,52;V=1<<48;OO=423;AI=128;NT=1+OO*AI;AJ=38;A3=64;Y=1<<27;M7=1<<16;P=1<<14;q=1<<16;A4=1<<16;A5=1<<57;Mn=64;A6=261,243,228,173,173,173;l=347,323,302,230,230,230;v=r(2*A+1 for A in A6);w=r(2*A+1 for A in l);W=1
for t in v:W*=t
Z=1
for t in w:Z*=t
m=Z;a=1<<52;AK=(1<<37)*8;AL=1<<31;A7=8388608;AM=8*A7;A8=1<<42;y=1<<25;B=8;Lb=1909;E=50;L9=8316803598542081;aA=51;KM=266137713604221216;z=30*(1<<59);A0=56.5;AX,AY,AZ=63.8,62.5,59.5;A=96;X=F(355,113)
def D(q):q=F(q);return F(-((-q.numerator<<A)//q.denominator),1<<A)
def _9(q):q=F(q);assert q>=0;C=(q.numerator<<2*A)//q.denominator+1;B=isqrt(C);B+=B*B<C;return F(B,1<<A)
def J5(q):q=F(q);return F(isqrt((q.numerator<<2*A)//q.denominator),1<<A)
def am(M):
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
	def __init__(A,M):A.n=I(M);A.h=_9(x(M));A.isd=D(1/J5(am(M)))
	def vol(A,R2,pad=Ka):B=_9(R2)+(A.h if pad else 0);return D(b[A.n]*B**A.n*A.isd)
assert mm(L(S),mm(G,S))==G,'G not S-invariant';AO=mm(S,S);assert mm(S,AO)==[[J(A==B)for B in C(6)]for A in C(6)]
for Q in([1,2,3,4,5,6],[0,0,0,7,-2,5]):d=Q[3],-Q[4],Q[5];f=[H(S[B][A]*Q[A]for A in C(6))for B in C(6)];assert(f[3],-f[4],f[5])==(d[1],d[2],d[0])
assert aj>=_6;j=_7*Hx*HL**2;assert(1+_6)*_7*Hx*HL**2<=(1+aj)*j;R=j/_7;B2=j/s;E6=c(G)
def e(i):return[J(i==A)for A in C(6)]
def add(*A):return[H(A)for A in T(*A)]
def neg(v):return[-A for A in v]
A9={'s_x=0':([0,0,0,1,-1,1],[e(0),e(1),e(2),add(e(3),e(4)),add(e(4),e(5))]),'x0=x1':([0,0,0,1,1,0],[e(0),e(1),e(2),add(e(3),neg(e(4))),e(5)]),'x1=x2':([0,0,0,0,1,1],[e(0),e(1),e(2),e(3),add(e(4),neg(e(5)))]),'x2=x0':([0,0,0,1,0,-1],[e(0),e(1),e(2),add(e(3),e(5)),e(4)])};n=[]
for(AP,(A1,g))in A9.items():assert U(H(A*B for(A,B)in T(A1,A))==0 for A in g);AQ=o(e(A)for A in C(6)if abs(H(A*B for(A,B)in T(A1,e(A))))==1);assert abs(am(L(g+[AQ])))==1;p=L(g);n.append(c(mm(L(p),mm(G,p))))
AR=c([A[:3]for A in G[:3]]);AS=c([A[1:]for A in G[1:]])
def AA(s):A=s*R;return D((E6.vol(A)+H(B.vol(A)for B in n)+AR.vol(A))/6)
def at(s):A=s*B2;return D((E6.vol(A)+AS.vol(A)+2)/2)
def AB(u):return J(at(min(u,KD)+aj))+1+NT
k=[[F(G[A][B])-F(G[A][0]*G[0][B],G[0][0])for B in C(1,6)]for A in C(1,6)];Aa=D(1/J5(am(k)));AT=c(k);AC=[]
for(AP,(A1,g))in A9.items():AD=[A[1:]for A in g if A[0]==0];assert I(AD)==4;AF=L(AD);AC.append(c(mm(L(AF),mm(k,AF))))
AU=c([A[:2]for A in k[:2]])
def A2(s):A=s*R;B=D((AT.vol(A)+H(B.vol(A)for B in AC)+AU.vol(A))/6);return D(AA(s)/A3+B)
aq=J(AA(Jc+aj))+1;Ny=1+aq
def _0(w14_wrap=ak,w18_g10=ak,w19_g14=ak):
	p=F(0);q=F(0);s=F(0);h=F(0)
	for d in C(26):
		g=4**(25-d);f=(382*4**d+63)//64;p+=F(g*f*8);q+=F(g*(f+2)*8)
		if d>=1:
			i=(382*4**(d-1)+63)//64;v=N(4*i+6,f+6);o,k=(14,384)if w19_g14 else(10,256)if w18_g10 else((7,192)if d<=22 else(5,128)if d==23 else(4,96)if d==24 else(8,198));n=(v*64+k-1)//k;c=(n-1).bit_length();e=1<<c
			if c>=3 and 3*(1<<c-2)>=n:e=3*(1<<c-2)
			s+=F(g*4*e*o*8);j=F(6*e*o*8)
			if j>h:h=j
	a=14 if w19_g14 else 10 if w18_g10 else 8;b=1<<50 if w19_g14 else 1<<51;t=F(24*(1<<50));l=F(4*b*a*8);r=F(2*((382*4**25+63)//64+2)*8);m=F(L9*8)+(p+q+2*s-2*l-r)/4+2*l+r+h+t/4;w=F((KM+5)//6*8)+m*F(396,382);u=F(2*((202*(1<<51)+63)//64)*8+b*a*8+3*b*a*8,4)if w14_wrap else F(0);return D(N(m,w)+u)
HI=3324170471168;az=22888456380;aw=2944;W25_K2_B=8070523294452023296;W27_N_B=296352743424;_dl=126100789566373888;W25_K4_B=270215977642393600;ax=33554432;W26_CRT_G5_10_B=1344056332288;W32_CRT_G5_10_B=928057511466106880;W32_PACK_B=9712286612783104;W27_RA_SLAB=F(310,1);ay=((0,0,0,1,0,0),(0,0,0,0,1,0),(0,0,0,0,0,1),(0,1,0,-1,0,0),(0,0,1,0,0,-1),(1,1,0,0,1,1));FO=62*(1<<25)*2056;H_=None
W29_RA_SLAB=F(607,2);_W29C=None
def main(_n=1,_m=1,_c=1,_o=1,w14_hires=1,w14_wrap=1,w15_2z=1,w17_16t=1,w17_sz4d=1,w18_g10=1,w19_g14=1,w19_polx2b=1,w20_pp3i=1,w22_dead_a=1,w22_crt14=1,w24_mask64=1,w24_d5=1,w25_k2=1,w25_k3=1,w25_k4=1,w25_lut15=1,w27_slab8d=0,w29_ell4d=0):
	v=AB(O[0]);I=AB(O[1]);p,r=M1;assert v<=1<<p and I<=1<<r;_p=1<<p;_q=1<<r;g=A2(Jc);_k=min(Jc,F(1)-O[0]+aj);_l=A2(_k);u=704*globals()[_E][1]*globals()[_E][2]*globals()[_E][3]*globals()[_E][4]*globals()[_E][5];assert u==0x5feabc5792ab40 and u%64==0;assert(not w14_hires)or((1<<28)*8+(1<<28)*1024<=A8);assert(not w15_2z)or((9<<25)*8+(9<<25)*1024<=A8);c=_Z9h()if(w27_slab8d and w29_ell4d)else(Gk()if w27_slab8d else None);L=F(c[aE])if w27_slab8d else(F(u)if _c else F(I));e=(1+J(D(F(aq)*F(9855,10000)))+1)if w22_dead_a else Ny;i=D(F(e)*L);k=J(at(KD+aj))+1;Q=(e-1)if w22_dead_a else aq;assert Q<=J(A3*g);X=AN(G);x=[_9((Jc+aj)*R*X[A][A])for A in C(6)];A1=[_9((KD+aj)*B2*X[A][A])for A in C(6)];A7=[_9((F(1)+aj)*R*X[A][A])for A in C(6)];A9=[_9((F(1)+aj)*B2*X[A][A])for A in C(6)];n=U(A7[A]<F(A6[A]+1)for A in C(6))and U(A9[A]<F(l[A]+1)for A in C(6))and 8*W<1<<64 and Z<1<<59;S=I<=a and v<=1<<p and I<=1<<r and k<a and V+I<1<<52;_d=q;_e=1;T=8*(1<<B);_f=Lb*8+(B+1)*T*8+H((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(Lb,T)*8+24*(1<<B);h=F(W25_K2_B)if w25_k2 else(F(HI)if w22_crt14 else F(0));_j=(F(_dl)if w25_k3 else F(0))+(F(W25_K4_B)if w25_k4 else F(0))+F(W27_N_B)+F(W26_CRT_G5_10_B)+F(W32_CRT_G5_10_B)+F(W32_PACK_B);t=_0(w14_wrap=w14_wrap,w18_g10=w18_g10,w19_g14=w19_g14)+_j;f=16*k+y+(1<<30);s=F(az)if w24_mask64 else F(0);a1=s+(F(aw)if w24_d5 else F(0))+(F(ax)if w25_lut15 else F(0));b=D(F(c['max_node_B'])+s)if w27_slab8d else D(L+17*q+(1<<20)+s);_g=-(-b.numerator//b.denominator>>AJ)+1;w=8*W+(0 if _c else 8*m)+17*e*A4+A5+8*e+32*k+(1<<14)+AK+AL+A8+(1<<54 if _n else 1<<61)+((461879*((2*181835112 if w20_pp3i else 181835112)if w19_polx2b else 11737319 if w17_16t else 3597115)*8+(1<<29))if _o else 0)+(14632800 if w17_sz4d else 0)+a1;_h=F(2)**57 if A0<=57 else AH;_a=z+_h+1072*g;_b=D(i+e*(17*q+(1<<20))+Y*_a+M7*f+w+(4*(t+h)if _m else(t+h))+F(2)**64+F(2)**64+F(2)**60+F(1<<26)*s+a1+F(1<<44)*F(1<<40));A=lambda x:K(aH(F(x).numerator)-aH(F(x).denominator))+5e-07;_i=[(p,M(K(O[0]+aj),7),M(A(g),4)),(r,M(K(O[1]+aj),7),M(A(_l),4))];d=aG(T12_MAX_log2=A(j),corner_h_a=K(E6.h/J5(R)),corner_h_b=K(E6.h/J5(B2)),CB0_log2=A(v),CB1_log2=A(I),Ea_plus_log2=A(Q),Eb_plus_log2=A(k),SA1_log2=A(g),SB1_log2=A(g),n_sc_nodes=e,max_rows_per_Cs=_e,epoch_buf_bytes=_d,skew_stride_bytes=A4,stageb_g_L=B,bcoord_node_log2=A(f),f_node_L=E,f_node_log2=A(t),crt14_node_log2=A(h)if h>0 else 0.,levels=_i,score_rows_total_log2=A(i),score_node_log2=A(b),score_node_blocks_log2=A(_g),emitter_log2=A(w),list_node_log2=A(_a),list_pool_cap_log2=A(z),machine_total_log2=A(_b),box_ok=n,sink_ok=S,amax=[M(K(A),2)for A in x],bmax=[M(K(A),2)for A in A1]);o=aG(box_ok=n,sink_ok=S,stageb_g_fits_ok=_f<=y,bcoord_node_lt_2_64=f<1<<64,f_node_lt_2_64=t<1<<64,crt14_node_lt_2_64=h<1<<64,score_node_lt_2_64=b<F(2)**64,dummy_arena_ok=42*k*8<A5,emitter_lt_2_64=w<2**64,machine_lt_2_100=_b<F(2)**100)
	if w27_slab8d:d['w27_slab8d']=aG(det_U=c['det_U'],ra_slab=c['ra_slab'],W_s=c[aF],n_strips=c[_t],max_node_log2=c[aC],arena_B=c['arena_B'],arena_ok=c['arena_ok']);o['w27_slab8d_ok']=c['ok']
	P=Gd();d['desc_slab']=P;o['desc_slab_ok']=P['ok']
	if w27_slab8d and w29_ell4d:d['w29_ell4d']=aG(K=c['K'],Q=c['Q'],sum_d3=c['sum_d3'],tmpl_B=c['tmpl_B'],max_row_log2=M(aH(c[aE]),4),max_node_log2=c[aC],ns=c[ar],W_s=c[aF]);o['w29_ell4d_ok']=c['ok']
	d['checks']=o;d['ok']=U(o.values());return d
def Gd(slab_B=131072,hit_B=8,flush_mu=2048,n_owners=1<<27,flushes_ub=1<<81,r_max=48):from math import log as _ln;d=slab_B//hit_B;a=flush_mu/r_max;b=d/r_max;f=(-a+b*(1.+_ln(a/b)))/_ln(2.)if b>a>0 else 0.;c=f+aH(flushes_ub);e=n_owners*slab_B;g=bool(hit_B==8 and slab_B==131072 and slab_B%hit_B==0 and r_max>=48 and 0<flush_mu<=2048 and b>a>0 and n_owners<=1<<27 and flushes_ub>=1<<81 and e<1<<64 and c<=-50.);return aG(ok=g,slab_B=slab_B,hit_B=hit_B,slots=d,flush_mu=flush_mu,r_max=r_max,n_owners=n_owners,flushes_ub=flushes_ub,node_B=e,node_log2=aH(e),log2_p_flush=f,log2_p_ovf=c,p_ovf=2.**c if c>-1070 else 2.**-1070)
def ko(p):
	I=',';import io;C={};D=_A;E=[]
	for A in open(p,encoding='ascii').read().split('\n'):
		if A.startswith('.macro '):
			J=A.split(_A,2);F=J[1]
			if _d(F)==1 and F!='b'and F.isalpha()or F.startswith(('K_','J','Y')):D=F;C[D]=[A.strip()for A in J[2].split(I)]if _d(J)>2 else[],[];continue
		if D is not _A:
			if A=='.endm':D=_A
			else:C[D][1].append(A)
			continue
		G=A.split(_A,1)
		if G and G[0]in C:
			K,L=C[G[0]];M=[A.strip()for A in G[1].split(I)]if _d(G)>1 else[]
			for B in L:
				for(N,O)in zip(K,M):B=B.replace(_L+N,O)
				E.append(B)
		else:E.append(A)
	for R in _b(8):
		P=[];Q=0
		for A in E:
			H=A.split(_A,1)
			if H and H[0]in C:
				K,L=C[H[0]];M=[A.strip()for A in H[1].split(I)]if _d(H)>1 else[];Q=1
				for B in L:
					for(N,O)in zip(K,M):B=B.replace(_L+N,O)
					P.append(B)
			else:P.append(A)
		E=P
		if not Q:break
	return io.StringIO('\n'.join(A if A==''or A[:2]==_P or A[-1]==':'or A[0]==' 'else' '+A.replace(I,', ')for A in E))
def Kz(M,R,o,n,w13_minor=ak,w19_split=ak):
	if w19_split:import pt_pop as _pp;return _pp.N1(M,R,o,n)
	H=.0;import math as A;N=A.log(2.);O=H;I=H;F={};i=(lambda x:M._1(x,Ka))if w13_minor else M.Jb;l=(lambda x:M._1(x,ak))if w13_minor else M.MQ;j=A.ceil;k=A.log2
	for(a,J,E,K,L)in(('f',M.Jd,o,448,7),('g',M.JV,n,512,8)):
		P=K//33;C=R*L;B=j(M.K4(H,33.,J)/64.);b=j(C/B);Q=j(k(max(2.,B)));c=Q*(i(B)+16.*B)+b*(3.*i(B)+Q*(i(B)+l(B)+16.*B))+R*(2.*(2.*K*(12.*L+16.))+4e4);D=j(j(M.K4(33.,E,J)/64.)/4.);d=1.25506*2.**(.5*E)/(.5*E*N)+J*1.25506*2.**E/(E*N);S=max(1,j(k(d))-2);e=4.*S*(i(D)+16.*D);f=j(k(max(2.,C)));g=3.*i(C)+f*(i(C)+l(C)+16.*C);T=U=V=H;m=32680. if w13_minor else(2.*(2.*K*(12.*L+16.))+25e3)
		for W in _b(S):X=min(1.,(P-1.)/2.**W);Y=X*(P/2.)*R;T+=min(1.,Y/2.**W)*12.6*i(D);U+=X*g;V+=Y*m
		Z=c+e+T+U+V+R*6e5+R*35.*2.**19;F[a]=Z;O+=Z;G=max(2,j(k(D)));h=3.*(1<<G-2)if G>=3 and 3*(1<<G-2)>=D else float(1<<G);I=max(I,28.*h+24.*D+32.*C+8.*R)
	F['total_ir']=O;F[_C]=k(I);return F
def Gu(M,seed=20261220):
	import math as G,random as r,v20_lat_b2 as L;s=[(1,1),(0,-1),(-1,0),(1,0)];t=[(1,-1),(0,1),(-1,0),(1,0)];P=[[0,0]for A in _b(7)]
	for H in _b(4):
		for Q in _b(4):W,X=s[H];Y,Z=t[Q];P[H+Q][0]+=W*Y-2*X*Z;P[H+Q][1]+=W*Z+X*Y
	a=all(P[A]==[M._f[A],0]for A in _b(7));D=r.Random(seed);I=[];A=(1<<64)+(D.randrange(1<<60)|1)
	while _d(I)<128:
		if M.LE(A):I.append(A)
		A+=2
	def u(d,c,e,p):
		def D(a,b):
			A=[0]*5
			for D in _b(3):
				for E in _b(3):A[D+E]=(A[D+E]+a[D]*b[E])%p
			for B in(4,3):
				C=A[B]
				if C:A[B-1]=(A[B-1]-C*e)%p;A[B-2]=(A[B-2]-C*c)%p;A[B-3]=(A[B-3]-C*d)%p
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
			if _d(h)!=3:N+=1;continue
			for i in h:
				if L._N(M._f,i,A)!=0:N+=1
				j=-((M._g+1)%A*L._N(M._l,i,A)+2)%A
				if j and L.Ic(pow(j,-1,A),A)>0:v+=2
				E+=220
	x=E*48./_d(I);k=M._j(4096);R=[A for A in k if A<=64];S=[A for A in k if A>64];l=1
	for B in R:l*=B
	F=_d(S)
	while not M.LE(F):F+=1
	y=D.randrange(1,F);z=D.randrange(0,F);m=G.ceil(G.log2(F));n={}
	for(H,B)in _n(S):n.setdefault((y*H+z)%F,[]).append(B)
	def T(a,b):
		if b-a==1:
			A=1
			for E in n.get(a,()):A*=E
			return A,_B,_B
		B=(a+b)//2;C=T(a,B);D=T(B,b);return C[0]*D[0],C,D
	A0=T(0,1<<m);o=0;p=[0]*m
	for q in _b(128):
		J={};U=1
		for q in _b(D.randint(1,4)):B=D.choice(R);J[B]=J.get(B,0)+1;U*=B
		for q in _b(D.randint(1,5)):B=D.choice(S);J[B]=J.get(B,0)+1;U*=B
		C={};O=U
		if G.gcd(O,l)>1:
			for B in R:
				while O%B==0:O//=B;C[B]=C.get(B,0)+1
		def K(v):
			if v<=1:return[]
			if v<=4096:C[v]=C.get(v,0)+1;return[]
			for B in _b(2,13):
				D=round(v**(1./B))
				for A in(D-1,D,D+1):
					if 1<A<=4096 and A**B==v:C[A]=C.get(A,0)+B;return[]
			return[v]
		def V(k,d,h):
			if not d:return
			if k[1]is _B:
				for a in d:C[a]=C.get(a,0)+1
				return
			p[h]+=_d(d);j=k[1][0];e=[];f=[]
			for a in d:
				b=G.gcd(a,j%a)
				if b==1:f.extend(K(a))
				elif b==a:e.extend(K(a))
				else:
					i=b;c=a//b
					while 1:
						g=G.gcd(c,b)
						if g==1:break
						i*=g;c//=g
					e.extend(K(i))
					if c>1:f.extend(K(c))
			V(k[1],e,h+1);V(k[2],f,h+1)
		V(A0,K(O),0)
		if C!=J:o+=1
	A1=Kz(M,2.**47,M.OP['lf'],M.OP['lg'],w13_minor=Ka,w19_split=Ka);return aG(ok=a and N==0 and b>0 and x<=2.**18 and o==0 and A1[_C]<64.,alg_ok=a,fb_primes=_d(I),split_live_by_depth=p[:8])
import re as _re;_M=(1<<64)-1;Ah=lambda s:_re.split(',(?![^\\[]*\\])',s);Ad={};Ac={'eq':0,'ne':1,'cs':2,'hs':2,'cc':3,'lo':3,'mi':4,'pl':5,'vs':6,'vc':7,'hi':8,'ls':9,'ge':10,'lt':11,'gt':12,'le':13,'al':14};Ag='ldr','ldar','ldur','ldrh',aI,'ldrsw','ldrsh','ldrsb','str','strh',aJ,'ldp',_H,_V;Af=_I,au,_J,'stadd',aD,ao;Al='add','sub','adds','subs','adc','adcs','sbc','sbcs','cmp',_Z;Ak='and','orr','eor','bic','ands','tst','orn','eon'
_AgF=frozenset(Ag);_AfF=frozenset(Af);_AlF=frozenset(Al);_AkF=frozenset(Ak);_AmovF=frozenset(('mov','mvn','neg','movz','movk'));_AnegF=frozenset(('negs','ngc','ngcs'));_AshF=frozenset(('lsl','lsr','asr','ror'));_AbfF=frozenset(('ubfx','sbfx','bfi','bfxil','ubfiz','extr','clz','rbit','sxtw','uxtw'));_AcsF=frozenset(('csel','csinc','csneg','cinc','cneg','cset'));_AmulF=frozenset(('mul','umulh','smulh','umull','smull','udiv','sdiv','madd','msub','mneg'));_AcmpF=frozenset(('cmp','cmn','tst','ccmp','ccmn'))
_BRF=frozenset(('b','bl','cbz','cbnz','tbz','tbnz','adr','ret','br','blr','mrs','msr'))
_ADISP={**{x:1 for x in Ag},**{x:2 for x in Af},**{x:3 for x in _AmovF},**{x:4 for x in _AnegF},**{x:5 for x in Al},**{x:6 for x in Ak},**{x:7 for x in _AshF},**{x:8 for x in _AbfF},**{x:9 for x in _AcsF},**{x:10 for x in _AmulF}}
def Ab(c,F):N,Z,C,V=F;return(Z,1-Z,C,1-C,N,1-N,V,1-V,C and not Z,not C or Z,N==V,N!=V,not Z and N==V,Z or N!=V,1)[c]
_ec={}
def _e(t):
	if t in _ec:return _ec[t]
	M={};f=b=i=_D;F=[];h=0;c=[];g=[]
	for r in t.splitlines():
		s=r.strip()
		if s.startswith(('//@seg ',ap)):F.append(s if s[3]=='s'else ap);continue
		a=r.split(_P,1)[0].strip()
		if not a or a.startswith('.arch'):continue
		if a.startswith('.macro '):z=a[7:].split(_D,1);f=z[0];M[f]=[_L+x.strip()for x in z[1].split(',')]if _d(z)>1 else[],[];continue
		if a=='.endm':f=_D;continue
		if f:M[f][1].append(a);continue
		if a.startswith('.rept '):b='r';h=_p(a.split()[1]);c=[];continue
		if a.startswith('.irp '):b='i';z=a[5:].split(',');i=z[0].strip();g=[x.strip()for x in z[1:]];c=[];continue
		if a=='.endr':F.extend(c*h if b=='r'else[x.replace(_L+i,v)for v in g for x in c]);b=_D;continue
		(c if b else F).append(a)
	def er(d,k,c):
		if _L not in d:return d
		for(a,b)in zip(k,c):
			if a in d:d=d.replace(a,b)
		return d
	j={k_:any((w_:=x.split(_D,1)[0])in M or _L in w_ for x in e_ if not x.startswith('//@'))for k_,(_,e_)in M.items()};X={}
	def ex(h):
		b=[];e=b.append;g=b.extend
		for a in h:
			if a[0]=='/'and a.startswith('//@'):e(a);continue
			v=X.get(a)
			if v is not _D:g(v);continue
			c=a.split(_D,1)[0]
			if c in M:f_,e_=M[c];c_=a.split(_D,1);g_=[x.strip()for x in c_[1].split(',')]if _d(c_)>1 else[];f=e_ if not f_ else[er(d,f_,g_)for d in e_];r=ex(f)if j[c]else f;(X.__setitem__(a,r)if _d(X)<8192 else 0);g(r)
			else:e(a)
		return b
	r=ex(F);_ec[t]=r;return r
def _s(p,d=_D,c=_D):
	O={};D,e,f=[],{},[];b=_D
	for a in _e(ko(p).read()):
		if a.startswith('//@seg '):b=a.split()[1];O.setdefault(b,[]);continue
		if a==ap:b=_D;continue
		if not b:continue
		if c is not _D:
			if b.startswith(c):
				if a.endswith(':'):e[a[:-1]]=_d(D)
				elif not a.startswith('.'):D.append(a);f.append(b)
		elif not a.startswith('.')or a.startswith('.L'):O[b].append(a)
	return(D,e,f)if c is not _D else O if d is _D else O.get(d,[])if _a(d,str)else[x for k in d for x in O.get(k,[])]
def _l(p,d):
	O=_s(p);K=O.get(d,[])if _a(d,str)else[x for(k,v)in O.items()if k in d for x in v];R={};F=[];V={}
	for a in K:
		if a.endswith(':'):
			s=a[:-1]
			if s.isdigit():V.setdefault(s,[]).append(_d(F))
			else:R[s]=_d(F)
		else:F.append(a)
	for(w,a)in _n(F):
		if _d(a)>2 and a[-1]=='f'and a[-2].isdigit()and a[-3]in' ,':h=a[-2];x=next(x for x in V[h]if x>w);y=f"__n{h}_{x}";R[y]=x;F[w]=a[:-2]+y
	return F,R
_R2={}
def _2(t,pt=0,a=0):
	k=(t,pt,a);v=_R2.get(k)
	if v is not _D:return v
	s=t.strip()
	if s in('xzr','wzr'):v=(33 if pt and a else 31 if pt else 32,s[0]==_E)
	elif s in('sp','wsp'):v=(32 if pt else 31,s[0]==_E)
	else:v=(_p(s[1:]),s[0]==_E)
	_R2[k]=v;return v
def _8(t):t=t.strip().lstrip(_F);return~_p(t[1:],0)&_M if t[0]=='~'else _p(t,0)
def Aj(s,e=_D,pt=0):
	p=[x.strip()for x in s.strip('[]!').split(',')];a=_2(p[0],pt)[0]
	if e:return a,0,_8(e),3
	if _d(p)==1:return a,0,0,0
	if p[1][0]==_F:return a,0,_8(p[1]),2 if s[-1]=='!'else 0
	d=_2(p[1],pt)[0];z=p[2].split()if _d(p)>2 else[];c=_p(z[-1].lstrip(_F))if z and _F in z[-1]else 0;b=4 if z and z[0]==_G else 5 if z and z[0]==_h else 1;return a,d,c,b
_c1c={}
def _c1(p):
	o,j,i,q=p;h,L,k,d=q
	_bm=j.partition(' ')[0]
	if _bm not in('b','bl','cbz','cbnz','adr','tbz','tbnz','ret','br','blr','mrs','msr')and not _bm.startswith('b.'):
		_ck=(j,d);_cv=_c1c.get(_ck)
		if _cv is not _D:return _cv
		_cv=_c1b(p);_fv=_c2(_cv)
		if _fv is not _D:_cv=_fv
		if _d(_c1c)>8192:_c1c.clear()
		_c1c[_ck]=_cv;return _cv
	_cv=_c1b(p);_fv=_c2(_cv);return _fv if _fv is not _D else _cv
def _c1b(p):
	o,j,i,q=p;h,L,k,d=q
	def tg(t):
		if _d(t)>1 and t[-1]in'fb'and t[:-1].isdigit():a=h[t[:-1]];return next(x for x in a if x>i)if t[-1]=='f'else next(x for x in reversed(a)if x<=i)
		return L.get(t,k)
	b,o,l=j.partition(' ');c=[x.strip()for x in(l.split(',')if'['not in l else Ah(l))]if l else[]
	try:
		if b in('b',_i)or b.startswith('b.'):return(b,tg(c[0]))
		elif b in(_k,_m,_o):return(b,_2(c[0],d,b==_o),tg(c[1]))
		elif b in('tbz',an):return(b,_2(c[0],d)[0],_8(c[1]),tg(c[2]))
		elif b in('ret','br',_K,'mrs','msr'):return(b,_2(c[b=='msr'],d,b=='mrs')[0]if c else 30)
		elif b in _AgF:n=b in('ldp',_H,_V);f=2 if n else 1;m=b[0]=='l';return(b,_2(c[0],d,m),_2(c[1],d,m)[0]if n else 0,Aj(c[f],c[f+1]if _d(c)>f+1 else _D,d))
		elif b in _AfF:return(b,_2(c[0],d,b==_I),_2(c[1],d,1)[0]if b==_J else 0,_2(c[2 if b==_J else 1].strip('[]'),d)[0])
		else:
			e=[];s=b not in('cmp',_Z,'tst',al,_u)
			for(r,a)in _n(c):
				if a[0]==_F:e.append((1,_8(a)))
				elif a in Ac:e.append((2,Ac[a]))
				elif' 'in a:g=a.split();e.append((3,g[0],_p(g[-1].lstrip(_F))if _F in g[-1]else 0))
				elif a in(_h,_G):e.append((3,a,0))
				else:e.append((0,)+_2(a,d,s and r==0))
			return(b,e)
	except Exception:return(av,j)
def _c2(w):
	try:
		b=w[0]
		if b in _BRF or b.startswith('b.'):return _D
		if b in _AgF:
			(p,v),I2,aj=w[1],w[2],w[3]
			if b in('ldp',_H,_V):return(_f31,1 if b==_V else 2 if b==_H else 0,p,1 if v else 0,I2,aj[0],aj[1],aj[2],aj[3],w)
			i=4 if b=='ldrsw'else 2 if b[3:]in('h','sh')else 1 if b[3:]in('b','sb')else 4 if v else 8
			return(_f30,1 if b[0]=='s'else 0,p,1 if v else 0,i,1 if b[3:5]in('sw','sh','sb')else 0,1 if b in(aI,aJ)else 0,aj[0],aj[1],aj[2],aj[3],w)
		if b in _AfF:return _D
		e=w[1]
		if type(e)is not list:return _D
		def sv(x,ee):
			if x[0]==0:return(0,x[1],_W if x[2] else ee)
			if x[0]==1:return(1,x[1],0)
			return _D
		def sh(x,lg=0):
			if x[0]!=3:return _D
			if lg:return(0 if x[1]=='lsl'else 2 if x[1]=='asr'else 1,x[2])
			return(0 if x[1]=='lsl'else 1 if x[1]=='lsr'else 2 if x[1]=='asr'else 3 if x[1]==_G else 4,x[2])
		if b in _ADDF:
			so=_ADDF[b]
			if so>=10:return _D
			ic=so>=8;si=0 if ic else 1
			if _d(e)not in(si+2,si+3)or e[0][0]!=0:return _D
			ee=_W if e[0][2] else _M;s1=sv(e[si],ee);s2=sv(e[si+1],ee)
			if s1 is _D or s2 is _D:return _D
			shk,shn=-1,0
			if _d(e)==si+3:
				t3=sh(e[si+2])
				if t3 is _D:return _D
				shk,shn=t3
			return(_f20,so,32 if ic else e[0][1],ee,s1[0],s1[1],s1[2],s2[0],s2[1],s2[2],shk,shn,w)
		if b in _LOGF:
			so=_LOGF[b];ic=b=='tst';si=0 if ic else 1
			if _d(e)not in(si+2,si+3)or e[0][0]!=0:return _D
			ee=_W if e[0][2] else _M;s1=sv(e[si],ee);s2=sv(e[si+1],ee)
			if s1 is _D or s2 is _D:return _D
			shk,shn=-1,0
			if _d(e)==si+3:
				t3=sh(e[si+2],1)
				if t3 is _D:return _D
				shk,shn=t3
			return(_f21,so,32 if ic else e[0][1],ee,s1[0],s1[1],s1[2],s2[0],s2[1],s2[2],shk,shn,w)
		if b in _SHFF:
			if _d(e)!=3 or e[0][0]!=0:return _D
			ee=_W if e[0][2] else _M;s1=sv(e[1],ee)
			if s1 is _D or e[2][0]not in(0,1):return _D
			return(_f22,_SHFF[b],e[0][1],ee,s1[0],s1[1],s1[2],e[2][0],e[2][1],w)
		if b in _MULF:
			so=_MULF[b]
			if _d(e)!=3 and not(so in(7,8)and _d(e)==4 and e[3][0]==0):return _D
			if e[0][0]!=0:return _D
			ee=_W if e[0][2] else _M;s1=sv(e[1],ee);s2=sv(e[2],ee)
			if s1 is _D or s2 is _D:return _D
			if so in(1,2,3,4)and(s1[0]!=0 or s2[0]!=0):return _D
			return(_f23,so,e[0][1],ee,s1[0],s1[1],s1[2],s2[0],s2[1],s2[2],e[3][1]if _d(e)==4 else-1,w)
		if b in _AmovF:
			so=_MOVF[b]
			if e[0][0]!=0:return _D
			ee=_W if e[0][2] else _M
			if so==4:
				if _d(e)not in(2,3)or e[1][0]!=1:return _D
				return(_f24,so,e[0][1],ee,1,e[1][1],0,e[2][2]if _d(e)==3 else 0,w)
			if _d(e)not in(2,3):return _D
			s1=sv(e[1],ee)
			if s1 is _D:return _D
			return(_f24,so,e[0][1],ee,s1[0],s1[1],s1[2],e[2][2]if so==3 and _d(e)==3 else 0,w)
		if b in _AnegF:return _D
		if b in _AcsF:
			so=_CSLF[b]
			if e[0][0]!=0 or e[-1][0]!=2:return _D
			ee=_W if e[0][2] else _M
			if so<=2:
				if _d(e)!=4:return _D
				s1=sv(e[1],ee);s2=sv(e[2],ee)
				if s1 is _D or s2 is _D:return _D
			elif so<=4:
				if _d(e)!=3:return _D
				s1=sv(e[1],ee);s2=(1,0,0)
				if s1 is _D:return _D
			else:
				if _d(e)!=2:return _D
				s1=s2=(1,0,0)
			return(_f26,so,e[0][1],ee,s1[0],s1[1],s1[2],s2[0],s2[1],s2[2],e[-1][1],w)
		if b in _AbfF:return _D
	except Exception:return _D
	return _D
_ADDF={'add':0,'adds':1,'adc':2,'adcs':3,'sub':4,'subs':5,'sbc':6,'sbcs':7,'cmp':8,'cmn':9,al:10,_u:11}
_LOGF={'and':0,'orr':1,'eor':2,'bic':3,'ands':4,'tst':5,'orn':6,'eon':7}
_SHFF={'lsl':0,'lsr':1,'asr':2,'ror':3}
_MULF={'mul':0,'umulh':1,'smulh':2,'umull':3,'smull':4,'udiv':5,'sdiv':6,'madd':7,'msub':8,'mneg':9}
_MOVF={'mov':0,'mvn':1,'neg':2,'movz':3,'movk':4}
_CSLF={'csel':0,'csinc':1,'csneg':2,'cinc':3,'cneg':4,'cset':5}
def _f20(a,c,l,q,s,f,D,pcn):
	_,so,dst,ee,k1,v1,m1,k2,v2,m2,shk,shn,_og=a;W=_W;M=_M;tt=31 if ee==W else 63;sf=_1 if ee==W else _3
	cv=(c[v1]&m1)if k1==0 else v1&ee;fv=(c[v2]&m2)if k2==0 else v2&ee
	if shk<0:
		if so==0:c[dst]=(cv+fv)&ee;c[32]=0;return pcn
		if so==4:c[dst]=(cv-fv)&ee;c[32]=0;return pcn
	if shk>=0:
		n=shn
		if shk==0:fv=(fv<<n)&ee
		elif shk==1:fv=(fv>>n)&ee
		elif shk==2:fv=((sf(fv))>>n)&ee
		elif shk==3:fv=(_1(fv)<<n)&ee
		else:fv=((fv&W)<<n)&ee
	y=so>=4 and so!=9;E=so in(2,3,6,7)
	if so in(6,7):u=cv-fv-(1-l[2])
	elif so in(2,3):u=cv+fv+l[2]
	elif y:u=cv-fv
	else:u=cv+fv
	h=u&ee
	if so in(1,3,5,7,8,9):
		if E:vf=((cv^fv)&(cv^h))>>tt&1 if y else((cv^h)&(fv^h))>>tt&1
		else:vf=1 if((sf(cv)-sf(fv))if y else(sf(cv)+sf(fv)))!=sf(h)else 0
		l[:]=[h>>tt&1,1 if h==0 else 0,1 if(u>=0 if y else u>ee)else 0,vf]
	if so<8:c[dst]=h
	c[32]=0;return pcn
def _f21(a,c,l,q,s,f,D,pcn):
	_,so,dst,ee,k1,v1,m1,k2,v2,m2,shk,shn,_og=a;W=_W;M=_M;tt=31 if ee==W else 63;sf=_1 if ee==W else _3
	cv=(c[v1]&m1)if k1==0 else v1&ee;fv=(c[v2]&m2)if k2==0 else v2&ee
	if shk>=0:
		n=shn
		if shk==0:fv=(fv<<n)&ee
		elif shk==2:fv=((sf(fv))>>n)&ee
		else:fv=(fv>>n)&ee
	h=(cv&fv if so in(0,4,5)else cv|fv if so==1 else cv^fv if so==2 else cv&~fv if so==3 else cv|~fv if so==6 else cv^~fv)&ee
	if so==4 or so==5:l[:]=[h>>tt&1,1 if h==0 else 0,0,0]
	if so!=5:c[dst]=h
	c[32]=0;return pcn
def _f22(a,c,l,q,s,f,D,pcn):
	_,so,dst,ee,k1,v1,m1,k2,v2,_og=a;W=_W;M=_M;tt=31 if ee==W else 63;sf=_1 if ee==W else _3
	cv=(c[v1]&m1)if k1==0 else v1&ee;n=v2 if k2==1 else c[v2]&tt
	c[dst]=((cv<<n)if so==0 else(cv>>n)if so==1 else((sf(cv))>>n)if so==2 else(cv>>n|cv<<tt+1-n))&ee;c[32]=0;return pcn
def _f23(a,c,l,q,s,f,D,pcn):
	_,so,dst,ee,k1,v1,m1,k2,v2,m2,acc,_og=a;W=_W;M=_M;sf=_1 if ee==W else _3
	if so in(1,2,3,4):
		cv=c[v1];fv=c[v2]
		c[dst]=(((cv&M)*(fv&M)>>64)if so==1 else(_3(cv)*_3(fv)>>64)if so==2 else((cv&W)*(fv&W))if so==3 else(_1(cv)*_1(fv)))&ee if so!=3 and so!=4 else(((cv&W)*(fv&W))&M if so==3 else(_1(cv)*_1(fv))&M)
	else:
		cv=(c[v1]&m1)if k1==0 else v1&ee;fv=(c[v2]&m2)if k2==0 else v2&ee
		if so==0:c[dst]=(cv*fv)&ee
		elif so==9:c[dst]=(-cv*fv)&ee
		elif so==5:c[dst]=((cv//fv)if fv else 0)&ee
		elif so==6:
			sc=sf(cv);sf2=sf(fv);c[dst]=(abs(sc)//abs(sf2)*(1 if(sc<0)==(sf2<0)else-1)&ee)if sf2 else 0
		elif so==7:c[dst]=(c[acc]+cv*fv)&ee
		else:c[dst]=(c[acc]-cv*fv)&ee
	c[32]=0;return pcn
def _f24(a,c,l,q,s,f,D,pcn):
	_,so,dst,ee,k1,v1,m1,shn,_og=a
	if so==4:c[dst]=c[dst]&ee&~(65535<<shn)|v1<<shn
	else:
		o=(c[v1]&m1)if k1==0 else v1&ee
		if so==3 and shn:o<<=shn
		c[dst]=((~o)if so==1 else(-o)if so==2 else o)&ee
	c[32]=0;return pcn
def _f26(a,c,l,q,s,f,D,pcn):
	_,so,dst,ee,k1,v1,m1,k2,v2,m2,cond,_og=a;qq=Ab(cond,l)
	if so==5:c[dst]=1 if qq else 0
	elif so==3:o=(c[v1]&m1)if k1==0 else v1&ee;c[dst]=(o+(1 if qq else 0))&ee
	elif so==4:o=(c[v1]&m1)if k1==0 else v1&ee;c[dst]=((-o)if qq else o)&ee
	else:
		J=(c[v1]&m1)if k1==0 else v1&ee;C=(c[v2]&m2)if k2==0 else v2&ee;c[dst]=(J if qq else C+1 if so==1 else-C if so==2 else C)&ee
	c[32]=0;return pcn
def _f30(a,c,l,q,s,f,D,pcn):
	_,so,rg,dt,sz,sg,al2,bs,ix,of,md,_og=a;W=_W;M=_M
	bv=c[bs]&M
	if md==0:k=(bv+of)&M
	elif md==1:k=(bv+(c[ix]<<of))&M
	elif md==2:k=(bv+of)&M;c[bs]=k
	elif md==3:c[bs]=(bv+of)&M;k=bv
	elif md==4:
		vv=c[ix]&W;vv=vv-(1<<32)if vv>>31 else vv;k=(bv+(vv<<of))&M
	else:k=(bv+((c[ix]&W)<<of))&M
	mm=s if(al2 and s is not _D)else q;mk=(1<<(8*sz))-1
	if so==1:
		vv=c[rg]&mk
		if type(mm)is _q:mm[k:k+sz]=vv.to_bytes(sz,aB)
		else:mm[k]=vv
	else:
		if type(mm)is _q:o=_p.from_bytes(mm[k:k+sz],aB)
		else:o=mm.get(k,0)&mk
		if sg:
			if o>>(8*sz-1):o-=1<<(8*sz)
			c[rg]=o&M
		else:c[rg]=o&(W if dt else M)
	c[32]=0;return pcn
def _f31(a,c,l,q,s,f,D,pcn):
	_,so,rg,dt,rg2,bs,ix,of,md,_og=a;W=_W;M=_M;sz=4 if dt or so==2 else 8
	bv=c[bs]&M
	if md==0:k=(bv+of)&M
	elif md==1:k=(bv+(c[ix]<<of))&M
	elif md==2:k=(bv+of)&M;c[bs]=k
	elif md==3:c[bs]=(bv+of)&M;k=bv
	elif md==4:
		vv=c[ix]&W;vv=vv-(1<<32)if vv>>31 else vv;k=(bv+(vv<<of))&M
	else:k=(bv+((c[ix]&W)<<of))&M
	mk=(1<<(8*sz))-1
	if so==1:
		vv=c[rg]&mk;v2=c[rg2]&mk
		if type(q)is _q:q[k:k+sz]=vv.to_bytes(sz,aB);k2=(k+sz)&M;q[k2:k2+sz]=v2.to_bytes(sz,aB)
		else:q[k]=vv;q[(k+sz)&M]=v2
	else:
		if type(q)is _q:o1=_p.from_bytes(q[k:k+sz],aB);k2=(k+sz)&M;o2=_p.from_bytes(q[k2:k2+sz],aB)
		else:o1=q.get(k,0)&mk;o2=q.get((k+sz)&M,0)&mk
		if so==2:o1=_1(o1)&M;o2=_1(o2)&M
		c[rg]=o1;c[rg2]=o2
	c[32]=0;return pcn
def _c(r,lb=_D,pt=0):
	k=tuple(r),_D if lb is _D else tuple(sorted(lb.items())),pt
	if k in Ad:return Ad[k]
	c=[];h={};L={}if lb is _D else aG(lb)
	for a in r:
		a=a.strip()
		if lb is _D and(not a or a.startswith(_P)):continue
		if a.endswith(':'):
			n=a[:-1];h.setdefault(n,[]).append(_d(c))if n.isdigit()else L.__setitem__(n,_d(c))
			if lb is _D:continue
		c.append(a)
	b=(h,L,_d(c),pt);P=[(_D,)if(e.endswith(':')or e.startswith(_P)or e=='nop')else(_D,e,i,b)for(i,e)in _n(c)];d=(P,L)if lb is _D else P;Ad[k]=d;return d
_W=4294967295
def _1(v):v&=_W;return v-(1<<32)if v>>31 else v
def _3(v):v&=_M;return v-(1<<64)if v>>63 else v
def _5(D,a,n,d):return D.rd(a,n)if d else _p.from_bytes(D[a:a+n],aB)if type(D)is _q else D.get(a,0)&(1<<8*n)-1
def _4(D,a,n,v,d):
	v&=(1<<8*n)-1
	if d:D.wr(a,n,v)
	elif type(D)is _q:D[a:a+n]=v.to_bytes(n,aB)
	else:D[a]=v
def Ai(f,R):
	d,e,c,b=f;a=R[d]&_M
	if b==0:return a+c&_M
	if b==1:return a+(R[e]<<c)&_M
	if b==2:a=a+c&_M;R[d]=a;return a
	if b==3:R[d]=a+c&_M;return a
	v=R[e]&_W;return a+((_1(v)if b==4 else v)<<c)&_M
def Ae(w,R,F,r,B,_y,m,M=ValueError,_s='mneg',_r='madd',_q='sdiv',_n='udiv',_m='smull',_l='smulh',_k='umulh',_j='mul',_i='cset',_g='cneg',_f='csneg',a1='csinc',_e='rbit',_c='clz',_a='extr',Z='ubfiz',W='bfxil',Y='bfi',X='sbfx',T='movk',V='movz',Q='neg',U='mvn',P='umull',L='cinc',K='asr',O='lsr',G='lsl'):
	a=w[0];g=_W;_gd=_ADISP.get(a,0)
	if _gd==1:
		(p,v),I,_x=w[1],w[2],w[3];c=Ai(_x,R)
		if a in('ldp',_H,_V):
			i=4 if v or a==_H else 8
			if a==_V:_4(r,c,i,R[p],m);_4(r,c+i&_M,i,R[I],m)
			else:
				J,C=_5(r,c,i,m),_5(r,c+i&_M,i,m)
				if a==_H:J,C=_1(J)&_M,_1(C)&_M
				R[p],R[I]=J,C
			return
		i=4 if a=='ldrsw'else 2 if a[3:]in('h','sh')else 1 if a[3:]in('b','sb')else 4 if v else 8;_w=a[3:5]in('sw','sh','sb');H=r if B is _D or a not in(aI,aJ)else B
		if a[0]=='l':
			o=_5(H,c,i,m)
			if _w and o>>8*i-1:o-=1<<8*i
			R[p]=o&_M if _w else o&(g if v else _M)
		else:_4(H,c,i,R[p],m)
		return
	elif _gd==2:
		(p,v),I,_t=w[1],w[2],w[3];c=R[_t]&_M
		if a in(_I,au):
			if c&63 or p&1 or p>22 or p<=_t<p+8 or not m and p<=18<p+8:raise M('ls64')
			for x in _b(8):
				if a==_I:R[p+x]=_5(r,c+8*x,8,m)
				else:_4(r,c+8*x,8,R[p+x],m)
		elif a in(_J,'stadd'):
			i=4 if v else 8;o=_5(r,c,i,m);_4(r,c,i,o+R[p],m)
			if a==_J:R[I]=o
		else:
			if a==ao and c&1:raise M(ao)
			i=1 if a==aD else 2;H=r if B is _D else B;_4(H,c,i,_5(H,c,i,m)+R[p],m)
		return
	elif a==av:raise M(str(w[1]))
	d=w[1];D=a in _AcmpF;j,v=(33 if m else 32,d[0][2])if D else(d[0][1],d[0][2]);e=g if v else _M;t=31 if v else 63;k=_1 if v else _3;l=lambda b:b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e)
	if _gd==3:
		if a==T:_o=d[2][2]if _d(d)>2 else 0;R[j]=R[j]&e&~(65535<<_o)|d[1][1]<<_o
		else:o=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e))<<(d[2][2]if a==V and _d(d)>2 else 0);R[j]=(~o if a==U else-o if a[:3]==Q else o)&e
	elif _gd==4:
		f=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e));E=a[1]=='g';u=-f-(1-F[2]if E else 0);h=u&e
		if a[-1]=='s':F[0]=h>>t&1;F[1]=_p(h==0);F[2]=_p(u>=0);F[3]=_p((-k(f))!=k(h))if not E else((f&h)>>t&1)
		R[j]=h
	elif _gd==5:
		s=0 if D else 1;c=(d[s][1]&e if d[s][0]==1 else R[d[s][1]]&(g if d[s][2]else e));f=(d[s+1][1]&e if d[s+1][0]==1 else R[d[s+1][1]]&(g if d[s+1][2]else e))
		if _d(d)>s+2:A,n=d[s+2][1],d[s+2][2];f=(f<<n if A==G else f>>n if A==O else k(f)>>n if A==K else _1(f)<<n if A==_G else(f&g)<<n)&e
		y=a[0]in'sc'and a!=_Z;E=_d(a)>2 and a[1:3]in('dc','bc');u=c-f-(1-F[2]if E else 0)if y else c+f+(F[2]if E else 0);h=u&e
		if a[-1]=='s'or D:F[0]=h>>t&1;F[1]=_p(h==0);F[2]=_p(u>=0)if y else _p(u>e);F[3]=_p((k(c)-k(f)if y else k(c)+k(f))!=k(h))if not E else((c^f)&(c^h)if y else(c^h)&(f^h))>>t&1
		R[j]=h
	elif a in(al,_u):
		if Ab(d[3][1],F):c=(d[0][1]&e if d[0][0]==1 else R[d[0][1]]&(g if d[0][2]else e));f=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e));y=a==al;u=c-f if y else c+f;h=u&e;F[:]=[h>>t&1,_p(h==0),_p(u>=0)if y else _p(u>e),_p((k(c)-k(f)if y else k(c)+k(f))!=k(h))]
		else:N=d[2][1];F[:]=[N>>3&1,N>>2&1,N>>1&1,N&1]
	elif _gd==6:
		s=0 if D else 1;c=(d[s][1]&e if d[s][0]==1 else R[d[s][1]]&(g if d[s][2]else e));f=(d[s+1][1]&e if d[s+1][0]==1 else R[d[s+1][1]]&(g if d[s+1][2]else e))
		if _d(d)>s+2:A,n=d[s+2][1],d[s+2][2];f=(f<<n if A==G else k(f)>>n if A==K else f>>n)&e
		h=(c|f if a=='orr'else c^f if a=='eor'else c&~f if a=='bic'else c|~f if a=='orn'else c^~f if a=='eon'else c&f)&e
		if D or a=='ands':F[:]=[h>>t&1,_p(h==0),0,0]
		R[j]=h
	elif _gd==7:c=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e));n=d[2][1]if d[2][0]==1 else R[d[2][1]]&t;R[j]=(c<<n if a==G else c>>n if a==O else k(c)>>n if a==K else c>>n|c<<t+1-n)&e
	elif _gd==8:
		c=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e))
		if a==_c:R[j]=t+1-c.bit_length()
		elif a==_e:R[j]=_p(format(c,f"0{t+1}b")[::-1],2)
		elif a in(_G,_h):R[j]=(_1(R[d[1][1]])if a==_G else R[d[1][1]]&g)&_M
		elif a==_a:R[j]=(c<<64|R[d[2][1]])>>d[3][1]&e
		else:q,x=d[2][1],d[3][1];z=(1<<x)-1;R[j]=(R[j]&e&~(z<<q)|(c&z)<<q if a==Y else R[j]&e&~z|c>>q&z if a==W else(c&z)<<q if a==Z else(c>>q&z)-(1<<x)if a==X and(c>>q&z)>>x-1 else c>>q&z)&e
	elif _gd==9:
		q=Ab(d[-1][1],F)
		if a==_i:R[j]=_p(q)
		elif a in(L,_g):o=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e));R[j]=(o+_p(q)if a==L else-o if q else o)&e
		else:J=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e));C=(d[2][1]&e if d[2][0]==1 else R[d[2][1]]&(g if d[2][2]else e));R[j]=(J if q else C+1 if a==a1 else-C if a==_f else C)&e
	elif _gd==10:
		c=(d[1][1]&e if d[1][0]==1 else R[d[1][1]]&(g if d[1][2]else e));f=(d[2][1]&e if d[2][0]==1 else R[d[2][1]]&(g if d[2][2]else e))
		if a in(P,_m):R[j]=((R[d[1][1]]&g)*(R[d[2][1]]&g)if a==P else _1(R[d[1][1]])*_1(R[d[2][1]]))&_M
		elif a==_q:_v,S=k(c),k(f);R[j]=abs(_v)//abs(S)*(1 if(_v<0)==(S<0)else-1)&e if S else 0
		else:R[j]=(c*f if a==_j else-c*f if a==_s else(R[d[1][1]]&_M)*(R[d[2][1]]&_M)>>64 if a==_k else _3(R[d[1][1]])*_3(R[d[2][1]])>>64 if a==_l else(c//f if f else 0)if a==_n else R[d[3][1]]+c*f if a==_r else R[d[3][1]]-c*f)&e
	else:raise M(a)
class Em:
	def __init__(a,b,m,c=_D,ps=4,r0=0):a.P=b;a.x=[0]*33;a.m=m;a.m16=c;a.ps=ps;a.r0=r0;a.N=a.Z=a.C=a.V=0
	def run(h,pc=0,E=(),hook=_D,tally=_D,mx=20000000,pc_ge=_D):
		A,c,q,s,f,D=h.P,h.x,h.m,h.m16,h.ps,h.r0;B=_a(q,_q);M=_d(A);l=[_p(h.N),_p(h.Z),_p(h.C),_p(h.V)];i=n=0;m=4294967295;I=Ae;G=Ab;H=Ac;d=_M;u=_D;L=tally is not _D;K=bool(E);J=bool(hook);C=pc_ge is not _D
		if not(K or J or L or C):
			while 1:
				if pc>=M:break
				a=A[pc];b=a[0]
				if b is u:
					if _d(a)>1:a=A[pc]=_c1(a);b=a[0]
					else:pc+=1;continue
				i+=1
				if i>mx:raise RuntimeError('a64')
				pc+=1
				if type(b)is not str:
					if b is _f20 and a[10]<0 and(a[1]==0 or a[1]==4):
						_w1v=(c[a[5]]&a[6])if a[4]==0 else a[5]&a[3];_w2v=(c[a[8]]&a[9])if a[7]==0 else a[8]&a[3];c[a[2]]=((_w1v+_w2v)if a[1]==0 else(_w1v-_w2v))&a[3];c[32]=0;continue
					if b is _f23 and a[1]==0:
						_w1v=(c[a[5]]&a[6])if a[4]==0 else a[5]&a[3];_w2v=(c[a[8]]&a[9])if a[7]==0 else a[8]&a[3];c[a[2]]=(_w1v*_w2v)&a[3];c[32]=0;continue
					pc=b(a,c,l,q,s,f,D,pc);continue
				_a1=a[1];_t1=type(_a1);n1=_d(_a1)if _t1 is list or _t1 is tuple else-1
				if b in _BRF or(b[0]=='b'and _d(b)>2 and b[1]=='.'):
					if b=='b':pc=a[1]
					elif b==_i:c[30]=pc*f;pc=a[1]
					elif b[0]=='b'and _d(b)>2 and b[1]=='.':
						if G(H[b[2:]],l):pc=a[1]
					elif b==_k or b==_m:
						N,O=a[1]
						if(c[N]&(m if O else d)!=0)==(b==_m):pc=a[2]
					elif b=='tbz'or b==an:
						if(c[a[1]]>>a[2]&1!=0)==(b==an):pc=a[3]
					elif b==_o:c[a[1][0]]=a[2]*f
					elif b=='ret'or b=='br'or b==_K:
						y=c[a[1]]
						if b=='ret'and(D is u or y==D):break
						if b==_K:c[30]=pc*f
						if f==4 and y&3:raise ValueError('al')
						pc=y>>2 if f==4 else y
					elif b=='mrs':c[a[1]]=l[0]<<31|l[1]<<30|l[2]<<29|l[3]<<28
					elif b=='msr':z=c[a[1]];l[:]=[z>>31&1,z>>30&1,z>>29&1,z>>28&1]
				else:I(a,c,l,q,s,B,0)
				c[32]=0
			h.N,h.Z,h.C,h.V=l;return i
		while 1:
			if K and pc in E:h.N,h.Z,h.C,h.V=l;return pc
			if pc>=M:break
			if J and pc in hook:h.N,h.Z,h.C,h.V=l;hook[pc](h);l=[_p(h.N),_p(h.Z),_p(h.C),_p(h.V)];s=h.m16
			a=A[pc];b=a[0]
			if b is u:
				if _d(a)>1:a=A[pc]=_c1(a);b=a[0]
				else:pc+=1;continue
			if L:tally[pc]=tally.get(pc,0)+1
			i+=1
			if C and pc>=pc_ge:n+=1
			if i>mx:raise RuntimeError('a64')
			pc+=1
			if type(b)is not str:
				pc=b(a,c,l,q,s,f,D,pc);continue
			if b=='b':pc=a[1]
			elif b==_i:c[30]=pc*f;pc=a[1]
			elif b[0]=='b'and _d(b)>2 and b[1]=='.':
				if G(H[b[2:]],l):pc=a[1]
			elif b==_k or b==_m:
				N,O=a[1]
				if(c[N]&(m if O else d)!=0)==(b==_m):pc=a[2]
			elif b=='tbz'or b==an:
				if(c[a[1]]>>a[2]&1!=0)==(b==an):pc=a[3]
			elif b==_o:c[a[1][0]]=a[2]*f
			elif b=='ret'or b=='br'or b==_K:
				y=c[a[1]]
				if b=='ret'and(D is u or y==D):break
				if b==_K:c[30]=pc*f
				if f==4 and y&3:raise ValueError('al')
				pc=y>>2 if f==4 else y
			elif b=='mrs':c[a[1]]=l[0]<<31|l[1]<<30|l[2]<<29|l[3]<<28
			elif b=='msr':z=c[a[1]];l[:]=[z>>31&1,z>>30&1,z>>29&1,z>>28&1]
			else:I(a,c,l,q,s,B,0)
			c[32]=0
		h.N,h.Z,h.C,h.V=l;return n if C else i
def _r(e,a,f,lb=_D,h=_D,ps=4,r0=_D,pc=0,mx=20000000,pc_ge=_D,d=()):
	P=_c(e,lb);P=P[0]if lb is _D else P;E=Em(P,f,h,ps,r0)
	for(k,v)in a.items()if _a(a,aG)else _n(a):E.x[k]=v&_M
	if r0 is not _D and(not _a(a,aG)or 30 not in a):E.x[30]=r0
	c=E.run(pc,d,mx=mx,pc_ge=pc_ge);return E.x[:32],f,c,E


def slab9d(Ra_ram=296.0, aj=0.01, row_pad_bits=1.65):
    from math import ceil, log2, pi, sqrt
    G345 = [[G[i][j] for j in range(3, 6)] for i in range(3, 6)]
    det_G = float(am(G))
    det_G345 = float(am(G345))
    R2 = 1764.0 * Ra_ram**2 * float(Hx)
    V6 = (1.0 / 6.0) * (pi**3 / 6.0) * ((R2 / 1764.0)**3) / sqrt(det_G)
    edges = (0.00, 0.12, 0.22, 0.32, 0.42, 0.52, 0.62, 0.72, 0.85)
    def qwt(a, b, n=200):
        return sum(((a + (i + 0.5) * (b - a) / n)**0.5 * (1.0 - (a + (i + 0.5) * (b - a) / n))**3.5) * (b - a) / n for i in range(n))
    total_wt = qwt(0.0, 0.85, 1000)
    cap = (1 << 64) - (1 << 56)
    result = {}
    for subshells in (8, 16):
        rows = []
        avg_cross = 0.0
        max_unstripped = 0.0
        max_stripped = 0.0
        for qa, qb in zip(edges, edges[1:]):
            wt = qwt(qa, qb) / total_wt
            rem = 0.85 + aj - qa
            Rb2 = rem * R2 / 1000.0
            V3 = (4.0 * pi / 3.0) * Rb2**1.5 / sqrt(det_G345)
            row_const = V6 * (min(0.85, 1.0 - qa) + aj)**3 * 2.0**row_pad_bits
            node_const = V3 * row_const
            node = 0.0
            for s in range(subshells):
                t0 = rem * s / subshells
                t1 = rem * (s + 1) / subshells
                dV3 = (4.0 * pi / 3.0) * (R2 / 1000.0)**1.5 / sqrt(det_G345) * (t1**1.5 - t0**1.5)
                a_lim = min(0.85, max(0.0, 1.0 - qa - t0)) + aj
                node += dV3 * V6 * a_lim**3 * 2.0**row_pad_bits
            ns = max(1, ceil(node / cap))
            avg_cross += wt * (1.0 - 1.0 / ns)
            max_unstripped = max(max_unstripped, log2(node_const))
            max_stripped = max(max_stripped, log2(node / ns))
            rows.append({'q_lo': qa, 'q_hi': qb, 'weight': wt, 'node_B': node, 'n_strips': ns})
        result[subshells] = {'shells': rows, 'avg_cross': avg_cross, 'max_unstripped_log2': max_unstripped, 'max_node_log2': max_stripped}
    return {'ok': result[16]['max_node_log2'] < 64.0, 'subshells': 16, 'Ra_ram': Ra_ram, 'aj': aj, 'row_pad_bits': row_pad_bits, 'avg_cross8': result[8]['avg_cross'], 'avg_cross16': result[16]['avg_cross'], 'max_unstripped_log2': result[16]['max_unstripped_log2'], 'max_node_log2': result[16]['max_node_log2'], 'packing8': result[8]['shells'], 'packing16': result[16]['shells']}
