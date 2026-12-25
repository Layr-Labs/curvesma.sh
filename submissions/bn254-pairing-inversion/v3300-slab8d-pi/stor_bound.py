_F0=False;_T0=True
_a=isinstance;_b=range;_d=len;_n=enumerate;_p=int;_q=bytearray
_A5='other';_A4='//@end';_A3='staddh';_A2='st64b';_A1='ccmp';_A0='tbnz';_o='adr';_m='cbnz';_k='cbz';_i='bl';_h='uxtw';_Z='cmn';_V='stp';_P='//';_L='\\';_K='blr';_J='ldadd';_I='ld64b';_H='ldpsw';_G='sxtw';_F='#';_E='w';_D=None;_C='ram_log2';_B=_D;_A=_B;r=tuple;o=next;AH=_A;U=all;T=zip;M=round;N=max;K=float;J=_p;I=_d;H=sum;C=_b;import sys;from fractions import Fraction as F;from itertools import product;from math import isqrt,log2;G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];S=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]];_eJ=196608;R_A_MAX=F(350,1);_7,s=1764,1000;DELTA=F(700,10000);_6=F(700,10000);Jc,KD=F(17,20),F(17,20);O=F(45,100),F(85,100);M1=49,52;V=1<<48;OO=423;AI=128;NT=1+OO*AI;AJ=38;A3=64;Y=1<<27;N_B=1<<16;P=1<<14;q=1<<16;A4=1<<16;A5=1<<57;Mn=64;A6=261,243,228,173,173,173;l=347,323,302,230,230,230;v=r(2*A+1 for A in A6);w=r(2*A+1 for A in l);W=1
for t in v:W*=t
Z=1
for t in w:Z*=t
m=Z;a=1<<52;AK=(1<<37)*8;AL=1<<31;A7=8388608;AM=8*A7;A8=1<<42;y=1<<25;B=8;Lb=1909;E=50;L9=8316803598542081;OI=51;KM=0xec60b5ca2db648;z=30*(1<<59);A0=56.5;AX,AY,AZ=63.8,62.5,59.5;A=96;X=F(355,113)
def D(q):q=F(q);return F(-((-q.numerator<<A)//q.denominator),1<<A)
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
	def vol(A,R2,pad=_T0):B=_9(R2)+(A.h if pad else 0);return D(b[A.n]*B**A.n*A.isd)
assert mm(L(S),mm(G,S))==G,'G not S-invariant';AO=mm(S,S);assert mm(S,AO)==[[J(A==B)for B in C(6)]for A in C(6)]
for Q in([1,2,3,4,5,6],[0,0,0,7,-2,5]):d=Q[3],-Q[4],Q[5];f=[H(S[B][A]*Q[A]for A in C(6))for B in C(6)];assert(f[3],-f[4],f[5])==(d[1],d[2],d[0])
assert DELTA>=_6;j=_7*_eJ*R_A_MAX**2;assert(1+_6)*_7*_eJ*R_A_MAX**2<=(1+DELTA)*j;R=j/_7;B2=j/s;E6=c(G)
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
def _0(w14_wrap=_F0,w18_g10=_F0,w19_g14=_F0):
	p=F(0);q=F(0);s=F(0);h=F(0)
	for d in C(26):
		g=4**(25-d);f=(382*4**d+63)//64;p+=F(g*f*8);q+=F(g*(f+2)*8)
		if d>=1:
			i=(382*4**(d-1)+63)//64;v=N(4*i+6,f+6);o,k=(14,384)if w19_g14 else(10,256)if w18_g10 else((7,192)if d<=22 else(5,128)if d==23 else(4,96)if d==24 else(8,198));n=(v*64+k-1)//k;c=(n-1).bit_length();e=1<<c
			if c>=3 and 3*(1<<c-2)>=n:e=3*(1<<c-2)
			s+=F(g*4*e*o*8);j=F(6*e*o*8)
			if j>h:h=j
	a=14 if w19_g14 else 10 if w18_g10 else 8;b=1<<50 if w19_g14 else 1<<51;t=F(24*(1<<50));l=F(4*b*a*8);r=F(2*((382*4**25+63)//64+2)*8);m=F(L9*8)+(p+q+2*s-2*l-r)/4+2*l+r+h+t/4;w=F((KM+5)//6*8)+m*F(396,382);u=F(2*((198*(1<<51)+63)//64)*8+b*a*8+3*b*a*8,4)if w14_wrap else F(0);return D(N(m,w)+u)
_Z3=3324170471168;_YW=327155712;_dR=2944;_YX=2094455301703991296;_YZ=296352743424;_dl=126100789566373888;_YY=270215977642393600;_da=262144
_Ya=F(317,1);_Y9a=F(310,1);_Yb=((0,0,0,1,0,0),(0,0,0,0,1,0),(0,0,0,0,0,1),(0,1,0,-1,0,0),(0,0,1,0,0,-1),(1,1,0,0,1,1));_Y5=9*(1<<25)*2056;_W27C=None;_W29C=None
def _Z9h(K_=32,Q_=4096):
	global _W29C
	if _W29C is not None:return dict(_W29C)
	from math import pi as _pi,gamma as _gm,sqrt as _sq,ceil as _ce
	u=[list(r)for r in _Yb];d=det(u);assert abs(d)==1;g=mm(u,mm(AN(G),L(u)));mx=AN(g);q=AN([[F(G[i][j])for j in(1,0)]for i in(1,0)]);p=AN(q);a8=c([[G[i][j]for j in(1,0)]for i in(1,0)]);mi=[[mx[i][j]for j in _b(2)]for i in _b(2)];ab=[K(AN(mi)[i][i])for i in _b(2)];ae,af=_sq(ab[0]),_sq(ab[1]);ad=AN([[g[i][j]for j in _b(3,6)]for i in _b(3,6)]);al=c(ad);h3=K(al.h);d3v=K(det(ad));V3=4.*_pi/3.;v=[[F(mx[i][j])for j in _b(6)]for i in _b(6)];T=[F(0)]*6
	for i in C(6):
		T[i]=v[i][i]
		for r_ in C(i+1,6):
			for c_ in C(i+1,6):v[r_][c_]-=v[r_][i]*v[i][c_]/T[i]
	S=_sq(K(T[2]));Q=1./S;an=H(1.-(b_/K_)**2 for b_ in C(K_))/K_;ao=H(_sq(1.-(b_/K_)**2)for b_ in C(K_))/K_;a7,Z,Y=4.*ae*af,6.*(ae+af),9.;ak=2.*Q*an*a7;aj=2.*Q*ao*Z+a7;ai=2.*Q*Y+Z;ah=Y;m=F(_eJ,1)*_Y9a**2;Bc=F(_7,s)*m;y=lambda a,b,n=200:H(((K(a)+(i+.5)*(K(b)-K(a))/n)*(1-(K(a)+(i+.5)*(K(b)-K(a))/n))**4)*(K(b)-K(a))/n for i in C(n));wt=y(0,KD,1000);o=[];f=0;aa=0;z=(1<<64)-(1<<56);A=(0,15,23,33,43,53,63,73,85);ag=Q_*K_*8;R=p[1][1];aq=p[0][1]/R;a9=p[0][0]-p[0][1]*p[0][1]/R
	for a,b in zip(A,A[1:]):
		l,h=F(a,100),F(b,100);w=y(l,h)/wt;sb=min(KD,F(1)-l)+DELTA;O=K(sb*Bc);ap=h3+_sq(O)/Q_+.5*S;assert ap>=h3+_sq(O)/Q_+.5*S-1e-9;Rp3=(_sq(O)+ap)**2;D=lambda p_:(V3/_sq(d3v))*(Rp3**(1.5+p_))*1.5*_gm(1.5)*_gm(p_+1.)/_gm(2.5+p_);W=((_ce(ak*D(1.5)+aj*D(1.)+ai*D(.5)+ah*D(0.))+63)//64)*64;I=1
		for i in C(3,6):I*=2*(J(_sq(O*K(g[i][i])))+1)+1
		aa+=I;E=KD+DELTA-l;X=(_9(E*m)+a8.h)**2;am=J(_9(X/a9))+1;V=0
		for P in C(-am,am+1):
			rs=X-a9*P*P
			if rs<0:continue
			t=-aq*P;ac=J(_9(rs/R))+1;V+=(_ce(K(t))+ac)-(t.numerator//t.denominator-ac)+1
		Ia=2*(J(_9(E*m*q[0][0]))+1)+1;pa=2*(J(_9(E*m*q[1][1]))+1)+1;e=((pa+7)//8)*8;k=V*(W+17*65536)+I*8+ag+(1<<28);assert W<(1<<52)and k<z and e%8==0;f=N(f,k);o.append(dict(q_lo=K(l),q_hi=K(h),wt=w,W_s=e,n_strips=1,af_ch=Ia,as_ch=pa,ell_pts=V,row_B=W,tbl_d3=I,node_B=k,node_log2=M(log2(k),4),h3e=M(ap,3),Rf=O))
	B=_Y5<=A8;r=dict(ok=bool(abs(d)==1 and f<z and B and _d(o)==8 and U(x['n_strips']==1 for x in o)),det_U=J(d),ra_slab=K(_Y9a),K=K_,Q=Q_,W_s=[x['W_s']for x in o],n_strips=[x['n_strips']for x in o],max_node_B=f,max_node_log2=M(log2(f),4),max_row_B=N(x['row_B']for x in o),sum_d3=aa,tmpl_B=ag,h2d=M(K(a8.h),2),h3o=M(h3,2),sd2=M(S,2),h3e0=o[0]['h3e'],Rf0=o[0]['Rf'],arena_B=_Y5,arena_ok=B,shells=o);_W29C=dict(r);return r
def _Zh():
	global _W27C
	if _W27C is not None:return dict(_W27C)
	u=[list(r)for r in _Yb];d=det(u);assert abs(d)==1;g=mm(u,mm(AN(G),L(u)));q=AN([[F(G[i][j])for j in(1,0)]for i in(1,0)]);m=F(_eJ,1)*_Ya**2;O=F(_7,s)*m;y=lambda a,b,n=200:H(((K(a)+(i+.5)*(K(b)-K(a))/n)*(1-(K(a)+(i+.5)*(K(b)-K(a))/n))**4)*(K(b)-K(a))/n for i in C(n));R=y(0,KD,1000);c=[];f=0;z=(1<<64)-(1<<56);A=(0,15,23,33,43,53,63,73,85)
	for a,b in zip(A,A[1:]):
		l,h=F(a,100),F(b,100);w=y(l,h)/R;Q=min(KD,F(1)-l)+DELTA;D=[J(_9(Q*O*g[i][i]))+1 for i in C(6)];o=((2*D[0]+64)//64)*64
		for v in D[1:]:o*=2*v+1
		E=KD+DELTA-l;I=2*(J(_9(E*m*q[0][0]))+1)+1;p=2*(J(_9(E*m*q[1][1]))+1)+1;t=I*(o+17*65536);e=(min(((p+7)//8)*8,z//t)//8)*8;P=(p+e-1)//e;k=e*t+(1<<28);assert k<(1<<64)and e%8==0 and 8<=e<=z//t;f=N(f,k);c.append(dict(q_lo=K(l),q_hi=K(h),wt=w,W_s=e,n_strips=P,af_ch=I,as_ch=p,row_B=o,node_B=k,node_log2=M(log2(k),4)))
	B=_Y5<=A8;r=dict(ok=bool(abs(d)==1 and f<(1<<64)and B and _d(c)==8),det_U=J(d),ra_slab=K(_Ya),W_s=[x['W_s']for x in c],n_strips=[x['n_strips']for x in c],max_node_B=f,max_node_log2=M(log2(f),4),max_row_B=N(x['row_B']for x in c),arena_B=_Y5,arena_ok=B,shells=c);_W27C=dict(r);return r
def main(w10_e8=1,w10_cof=1,w11_dmr=1,w13_polx=1,w14_hires=1,w14_wrap=1,w15_2z=1,w17_16t=1,w17_sz4d=1,w18_g10=1,w19_g14=1,w19_polx2b=1,w20_pp3i=1,w22_dead_a=1,w22_crt14=1,w24_mask64=1,w24_d5=1,w25_k2=1,w25_k3=1,w25_k4=1,w25_lut15=1,w27_slab8d=0,w29_ell4d=0):
	c=AB(O[0]);I=AB(O[1]);S,T=M1;assert c<=1<<S and I<=1<<T;AO=1<<S;AP=1<<T;L=A2(Jc);v=min(Jc,F(1)-O[0]+DELTA);w=A2(v);P=704*globals()[_E][1]*globals()[_E][2]*globals()[_E][3]*globals()[_E][4]*globals()[_E][5];assert P==0x5feabc5792ab40 and P%64==0;assert(not w14_hires)or((1<<28)*8+(1<<28)*1024<=A8);assert(not w15_2z)or((9<<25)*8+(9<<25)*1024<=A8);ws=_Z9h()if(w27_slab8d and w29_ell4d)else(_Zh()if w27_slab8d else None);a0=F(ws['max_row_B'])if w27_slab8d else(F(P)if w11_dmr else F(I));d=(1+J(D(F(Ha_EXACT)*F(9855,10000)))+1)if w22_dead_a else Ny;i=D(F(d)*a0);Q=J(MI(KD+DELTA))+1;k=(d-1)if w22_dead_a else Ha_EXACT;assert k<=J(A3*L);X=AN(G);x=[_9((Jc+DELTA)*R*X[A][A])for A in C(6)];A1=[_9((KD+DELTA)*B2*X[A][A])for A in C(6)];A7=[_9((F(1)+DELTA)*R*X[A][A])for A in C(6)];A9=[_9((F(1)+DELTA)*B2*X[A][A])for A in C(6)];n=U(A7[A]<F(A6[A]+1)for A in C(6))and U(A9[A]<F(l[A]+1)for A in C(6))and 8*W<1<<64 and Z<1<<59;o=I<=a and c<=1<<S and I<=1<<T and Q<a and V+I<1<<52;AA=q;AC=1;p=8*(1<<B);AD=Lb*8+(B+1)*p*8+H((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(Lb,p)*8+24*(1<<B);a2=F(_YX)if w25_k2 else(F(_Z3)if w22_crt14 else F(0));a3=(F(_dl)if w25_k3 else F(0))+(F(_YY)if w25_k4 else F(0))+F(_YZ);e=_0(w14_wrap=w14_wrap,w18_g10=w18_g10,w19_g14=w19_g14)+a2+a3;f=16*Q+y+(1<<30);r=F(_YW)if w24_mask64 else F(0);a1=r+(F(_dR)if w24_d5 else F(0))+(F(_da)if w25_lut15 else F(0));b=D(F(ws['max_node_B'])+r)if w27_slab8d else D(a0+17*q+(1<<20)+r);AG=-(-b.numerator//b.denominator>>AJ)+1;g=8*W+(0 if w11_dmr else 8*m)+17*d*A4+A5+8*d+32*Q+(1<<14)+AK+AL+A8+(1<<54 if w10_e8 else 1<<61)+((461879*((2*181835112 if w20_pp3i else 181835112)if w19_polx2b else 11737319 if w17_16t else 3597115)*8+(1<<29))if w13_polx else 0)+(14632800 if w17_sz4d else 0)+a1;AI=F(2)**57 if A0<=57 else AH;s=z+AI+1072*L;t=D(i+d*(17*q+(1<<20))+Y*s+N_B*f+g+(4*e if w10_cof else e)+F(2)**64+F(2)**64+F(2)**60+F(1<<26)*r+a1);A=lambda x:K(log2(F(x).numerator)-log2(F(x).denominator))+5e-07;AM=[(S,M(K(O[0]+DELTA),7),M(A(L),4)),(T,M(K(O[1]+DELTA),7),M(A(w),4))];h=dict(T12_MAX_log2=A(j),corner_h_a=K(E6.h/J5(R)),corner_h_b=K(E6.h/J5(B2)),CB0_log2=A(c),CB1_log2=A(I),Ea_plus_log2=A(k),Eb_plus_log2=A(Q),SA1_log2=A(L),SB1_log2=A(L),n_sc_nodes=d,max_rows_per_Cs=AC,epoch_buf_bytes=AA,skew_stride_bytes=A4,stageb_g_L=B,bcoord_node_log2=A(f),f_node_L=E,f_node_log2=A(e),levels=AM,score_rows_total_log2=A(i),score_node_log2=A(b),score_node_blocks_log2=A(AG),emitter_log2=A(g),list_node_log2=A(s),list_pool_cap_log2=A(z),machine_total_log2=A(t),box_ok=n,sink_ok=o,amax=[M(K(A),2)for A in x],bmax=[M(K(A),2)for A in A1]);u=dict(box_ok=n,sink_ok=o,stageb_g_fits_ok=AD<=y,bcoord_node_lt_2_64=f<1<<64,f_node_lt_2_64=e<1<<64,score_node_lt_2_64=b<F(2)**64,dummy_arena_ok=42*Q*8<A5,emitter_lt_2_64=g<2**64,machine_lt_2_100=t<F(2)**100)
	if w27_slab8d:h['w27_slab8d']=dict(det_U=ws['det_U'],ra_slab=ws['ra_slab'],W_s=ws['W_s'],n_strips=ws['n_strips'],max_node_log2=ws['max_node_log2'],arena_B=ws['arena_B'],arena_ok=ws['arena_ok']);u['w27_slab8d_ok']=ws['ok']
	if w27_slab8d and w29_ell4d:h['w29_ell4d']=dict(K=ws['K'],Q=ws['Q'],sum_d3=ws['sum_d3'],tmpl_B=ws['tmpl_B'],max_row_log2=M(log2(ws['max_row_B']),4),max_node_log2=ws['max_node_log2'],ns=ws['n_strips'],W_s=ws['W_s']);u['w29_ell4d_ok']=ws['ok']
	h['checks']=u;h['ok']=U(u.values());return h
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
def Kz(M,R,lf,lg,w13_minor=_F0,w19_split=_F0):
	if w19_split:import pt_pop as _pp;return _pp._cV(M,R,lf,lg)
	H=.0;import math as A;N=A.log(2.);O=H;I=H;F={};i=(lambda x:M._1(x,_T0))if w13_minor else M.Jb;l=(lambda x:M._1(x,_F0))if w13_minor else M.MQ;j=A.ceil;k=A.log2
	for(a,J,E,K,L)in(('f',M.Jd,lf,448,7),('g',M.JV,lg,512,8)):
		P=K//33;C=R*L;B=j(M.K4(H,33.,J)/64.);b=j(C/B);Q=j(k(max(2.,B)));c=Q*(i(B)+16.*B)+b*(3.*i(B)+Q*(i(B)+l(B)+16.*B))+R*(2.*(2.*K*(12.*L+16.))+4e4);D=j(j(M.K4(33.,E,J)/64.)/4.);d=1.25506*2.**(.5*E)/(.5*E*N)+J*1.25506*2.**E/(E*N);S=max(1,j(k(d))-2);e=4.*S*(i(D)+16.*D);f=j(k(max(2.,C)));g=3.*i(C)+f*(i(C)+l(C)+16.*C);T=U=V=H;m=32680. if w13_minor else(2.*(2.*K*(12.*L+16.))+25e3)
		for W in _b(S):X=min(1.,(P-1.)/2.**W);Y=X*(P/2.)*R;T+=min(1.,Y/2.**W)*12.6*i(D);U+=X*g;V+=Y*m
		Z=c+e+T+U+V+R*6e5+R*35.*2.**19;F[a]=Z;O+=Z;G=max(2,j(k(D)));h=3.*(1<<G-2)if G>=3 and 3*(1<<G-2)>=D else float(1<<G);I=max(I,28.*h+24.*D+32.*C+8.*R)
	F['total_ir']=O;F[_C]=k(I);return F
def verify_w6_fb_and_split(M,seed=20261220):
	import math as G,random as r,v20_lat_b2 as L;s=[(1,1),(0,-1),(-1,0),(1,0)];t=[(1,-1),(0,1),(-1,0),(1,0)];P=[[0,0]for A in _b(7)]
	for H in _b(4):
		for Q in _b(4):W,X=s[H];Y,Z=t[Q];P[H+Q][0]+=W*Y-2*X*Z;P[H+Q][1]+=W*Z+X*Y
	a=all(P[A]==[M._f[A],0]for A in _b(7));D=r.Random(seed);I=[];A=(1<<64)+(D.randrange(1<<60)|1)
	while _d(I)<128:
		if M.LE(A):I.append(A)
		A+=2
	def u(c0,c1,c2,p):
		def D(a,b):
			A=[0]*5
			for D in _b(3):
				for E in _b(3):A[D+E]=(A[D+E]+a[D]*b[E])%p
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
	def T(lo,hi):
		if hi-lo==1:
			A=1
			for E in n.get(lo,()):A*=E
			return A,_B,_B
		B=(lo+hi)//2;C=T(lo,B);D=T(B,hi);return C[0]*D[0],C,D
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
		def V(nd,fr,dp):
			if not fr:return
			if nd[1]is _B:
				for A in fr:C[A]=C.get(A,0)+1
				return
			p[dp]+=_d(fr);J=nd[1][0];E=[];F=[]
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
	A1=Kz(M,2.**47,M.OP['lf'],M.OP['lg']);return dict(ok=a and N==0 and b>0 and x<=2.**18 and o==0 and A1[_C]<64.,alg_ok=a,fb_primes=_d(I),split_live_by_depth=p[:8])
import re as _re;_M=(1<<64)-1;Ah=_re.compile(',(?![^\\[]*\\])').split;Ad={};Ac={'eq':0,'ne':1,'cs':2,'hs':2,'cc':3,'lo':3,'mi':4,'pl':5,'vs':6,'vc':7,'hi':8,'ls':9,'ge':10,'lt':11,'gt':12,'le':13,'al':14};Ag='ldr','ldar','ldur','ldrh','ldrb','ldrsw','ldrsh','ldrsb','str','strh','strb','ldp',_H,_V;Af=_I,_A2,_J,'stadd','staddb',_A3;Al='add','sub','adds','subs','adc','adcs','sbc','sbcs','cmp',_Z;Ak='and','orr','eor','bic','ands','tst','orn','eon'
def Ab(c,F):N,Z,C,V=F;return(Z,1-Z,C,1-C,N,1-N,V,1-V,C and not Z,not C or Z,N==V,N!=V,not Z and N==V,Z or N!=V,1)[c]
def _e(t):
	M={};f=b=i=_D;F=[];h=0;c=[];g=[]
	for r in t.splitlines():
		s=r.strip()
		if s.startswith(('//@seg ',_A4)):F.append(s if s[3]=='s'else _A4);continue
		a=r.split(_P,1)[0].strip()
		if not a or a.startswith('.arch'):continue
		if a.startswith('.macro '):z=a[7:].split(_D,1);f=z[0];M[f]=[x.strip()for x in z[1].split(',')]if _d(z)>1 else[],[];continue
		if a=='.endm':f=_D;continue
		if f:M[f][1].append(a);continue
		if a.startswith('.rept '):b='r';h=_p(a.split()[1]);c=[];continue
		if a.startswith('.irp '):b='i';z=a[5:].split(',');i=z[0].strip();g=[x.strip()for x in z[1:]];c=[];continue
		if a=='.endr':F.extend(c*h if b=='r'else[x.replace(_L+i,v)for v in g for x in c]);b=_D;continue
		(c if b else F).append(a)
	def er(d,ps,ar):
		for(k,v)in zip(ps,ar):d=d.replace(_L+k,v)
		return d
	def ex(ls):
		o=[]
		for e in ls:
			if e.startswith('//@'):o.append(e);continue
			z=e.split(_D,1)
			if z[0]in M:u,j=M[z[0]];a=[x.strip()for x in z[1].split(',')]if _d(z)>1 else[];o.extend(ex(j if not u else[er(d,u,a)for d in j]))
			else:o.append(e)
		return o
	return ex(F)
def _s(p,d=_D,pfx=_D):
	O={};D,J,S=[],{},[];c=_D
	for a in _e(ko(p).read()):
		if a.startswith('//@seg '):c=a.split()[1];O.setdefault(c,[]);continue
		if a==_A4:c=_D;continue
		if not c:continue
		if pfx is not _D:
			if c.startswith(pfx):
				if a.endswith(':'):J[a[:-1]]=_d(D)
				elif not a.startswith('.'):D.append(a);S.append(c)
		elif not a.startswith('.')or a.startswith('.L'):O[c].append(a)
	return(D,J,S)if pfx is not _D else O if d is _D else O.get(d,[])if _a(d,str)else[x for k in d for x in O.get(k,[])]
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
def _2(t,pt=0,a=0):
	t=t.strip()
	if t in('xzr','wzr'):return 33 if pt and a else 31 if pt else 32,t[0]==_E
	if t in('sp','wsp'):return 32 if pt else 31,t[0]==_E
	return _p(t[1:]),t[0]==_E
def _8(t):t=t.strip().lstrip(_F);return~_p(t[1:],0)&_M if t[0]=='~'else _p(t,0)
def Aj(s,e=_D,pt=0):
	p=[x.strip()for x in s.strip('[]!').split(',')];a=_2(p[0],pt)[0]
	if e:return a,0,_8(e),3
	if _d(p)==1:return a,0,0,0
	if p[1][0]==_F:return a,0,_8(p[1]),2 if s[-1]=='!'else 0
	d=_2(p[1],pt)[0];z=p[2].split()if _d(p)>2 else[];c=_p(z[-1].lstrip(_F))if z and _F in z[-1]else 0;b=4 if z and z[0]==_G else 5 if z and z[0]==_h else 1;return a,d,c,b
def _c(r,lb=_D,pt=0):
	k=tuple(r),_D if lb is _D else tuple(sorted(lb.items())),pt
	if k in Ad:return Ad[k]
	c=[];h={};L={}if lb is _D else dict(lb)
	for a in r:
		a=a.strip()
		if lb is _D and(not a or a.startswith(_P)):continue
		if a.endswith(':'):
			n=a[:-1];h.setdefault(n,[]).append(_d(c))if n.isdigit()else L.__setitem__(n,_d(c))
			if lb is not _D:c.append(a)
		else:c.append(a)
	def tg(t,i):
		if _d(t)>1 and t[-1]in'fb'and t[:-1].isdigit():p=h[t[:-1]];return next(x for x in p if x>i)if t[-1]=='f'else next(x for x in reversed(p)if x<=i)
		return L.get(t,_d(c))
	P=[]
	for(i,e)in _n(c):
		if e.endswith(':')or e.startswith(_P)or e=='nop':P.append((_D,));continue
		b,_,l=e.partition(' ');A=[x.strip()for x in Ah(l)]if l else[]
		try:
			if b in('b',_i)or b.startswith('b.'):P.append((b,tg(A[0],i)))
			elif b in(_k,_m,_o):P.append((b,_2(A[0],pt,b==_o),tg(A[1],i)))
			elif b in('tbz',_A0):P.append((b,_2(A[0],pt)[0],_8(A[1]),tg(A[2],i)))
			elif b in('ret','br',_K,'mrs','msr'):P.append((b,_2(A[b=='msr'],pt,b=='mrs')[0]if A else 30))
			elif b in Ag:m=b in('ldp',_H,_V);f=2 if m else 1;g=b[0]=='l';P.append((b,_2(A[0],pt,g),_2(A[1],pt,g)[0]if m else 0,Aj(A[f],A[f+1]if _d(A)>f+1 else _D,pt)))
			elif b in Af:P.append((b,_2(A[0],pt,b==_I),_2(A[1],pt,1)[0]if b==_J else 0,_2(A[2 if b==_J else 1].strip('[]'),pt)[0]))
			else:
				q=[];o=b not in('cmp',_Z,'tst',_A1,'ccmn')
				for(j,a)in _n(A):
					if a[0]==_F:q.append((1,_8(a)))
					elif a in Ac:q.append((2,Ac[a]))
					elif' 'in a:z=a.split();q.append((3,z[0],_p(z[-1].lstrip(_F))if _F in z[-1]else 0))
					elif a in(_h,_G):q.append((3,a,0))
					else:q.append((0,)+_2(a,pt,o and j==0))
				P.append((b,q))
		except Exception:P.append((_A5,e))
	d=(P,L)if lb is _D else P;Ad[k]=d;return d
_W=4294967295
def _1(v):v&=_W;return v-(1<<32)if v>>31 else v
def _3(v):v&=_M;return v-(1<<64)if v>>63 else v
def _5(D,a,n,d):return D.rd(a,n)if d else _p.from_bytes(D[a:a+n],'little')if _a(D,_q)else D.get(a,0)&(1<<8*n)-1
def _4(D,a,n,v,d):
	v&=(1<<8*n)-1
	if d:D.wr(a,n,v)
	elif _a(D,_q):D[a:a+n]=v.to_bytes(n,'little')
	else:D[a]=v
def Ai(f,R):
	d,e,c,b=f;a=R[d]&_M
	if b==0:return a+c&_M
	if b==1:return a+(R[e]<<c)&_M
	if b==2:a=a+c&_M;R[d]=a;return a
	if b==3:R[d]=a+c&_M;return a
	v=R[e]&_W;return a+((_1(v)if b==4 else v)<<c)&_M
def Ae(t,R,F,M,B,ba,mo,Ft=ValueError):
	n='mneg';m='madd';l='sdiv';i='udiv';h='smull';g='smulh';f='umulh';e='mul';Z='cset';Y='cneg';X='csneg';V='csinc';U='rbit';T='clz';S='extr';Q='ubfiz';P='bfxil';O='bfi';N='sbfx';L='movk';K='movz';J='neg';I='mvn';H='umull';G='cinc';E='asr';C='lsr';A='lsl';o=t[0];W=_W
	if o in Ag:
		(z,w),r2,ad=t[1],t[2],t[3];a=Ai(ad,R)
		if o in('ldp',_H,_V):
			y=4 if w or o==_H else 8
			if o==_V:_4(M,a,y,R[z],mo);_4(M,a+y&_M,y,R[r2],mo)
			else:
				v1,v2=_5(M,a,y,mo),_5(M,a+y&_M,y,mo)
				if o==_H:v1,v2=_1(v1)&_M,_1(v2)&_M
				R[z],R[r2]=v1,v2
			return
		y=4 if o=='ldrsw'else 2 if o[3:]in('h','sh')else 1 if o[3:]in('b','sb')else 4 if w else 8;sg=o[3:5]in('sw','sh','sb');D=M if B is _D or o not in('ldrb','strb')else B
		if o[0]=='l':
			v=_5(D,a,y,mo)
			if sg and v>>8*y-1:v-=1<<8*y
			R[z]=v&_M if sg else v&(W if w else _M)
		else:_4(D,a,y,R[z],mo)
		return
	if o in Af:
		(z,w),r2,rn=t[1],t[2],t[3];a=R[rn]&_M
		if o in(_I,_A2):
			if a&63 or z&1 or z>22 or z<=rn<z+8 or not mo and z<=18<z+8:raise Ft('ls64')
			for j in _b(8):
				if o==_I:R[z+j]=_5(M,a+8*j,8,mo)
				else:_4(M,a+8*j,8,R[z+j],mo)
		elif o in(_J,'stadd'):
			y=4 if w else 8;v=_5(M,a,y,mo);_4(M,a,y,v+R[z],mo)
			if o==_J:R[r2]=v
		else:
			if o==_A3 and a&1:raise Ft(_A3)
			y=1 if o=='staddb'else 2;D=M if B is _D else B;_4(D,a,y,_5(D,a,y,mo)+R[z],mo)
		return
	if o==_A5:raise Ft(str(t[1]))
	q=t[1];cm=o in('cmp',_Z,'tst',_A1,'ccmn');u,w=(33 if mo else 32,q[0][2])if cm else(q[0][1],q[0][2]);p=W if w else _M;sb=31 if w else 63;sn=_1 if w else _3
	if o in('mov',I,J,'negs',K,L):
		if o==L:k=q[2][2]if _d(q)>2 else 0;R[u]=R[u]&p&~(65535<<k)|q[1][1]<<k
		else:x=q[1];v=(x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p))<<(q[2][2]if o==K and _d(q)>2 else 0);R[u]=(~v if o==I else-v if o[:3]==J else v)&p
	elif o in Al:
		i0=0 if cm else 1;x=q[i0];a=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);x=q[i0+1];b=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p)
		if _d(q)>i0+2:sm,sh=q[i0+2][1],q[i0+2][2];b=(b<<sh if sm==A else b>>sh if sm==C else sn(b)>>sh if sm==E else _1(b)<<sh if sm==_G else(b&W)<<sh)&p
		s=o[0]in'sc'and o!=_Z;a0=_d(o)>2 and o[1:3]in('dc','bc');r=a-b-(1-F[2]if a0 else 0)if s else a+b+(F[2]if a0 else 0);d=r&p
		if o[-1]=='s'or cm:F[0]=d>>sb&1;F[1]=_p(d==0);F[2]=_p(r>=0)if s else _p(r>p);F[3]=_p((sn(a)-sn(b)if s else sn(a)+sn(b))!=sn(d))if not a0 else((a^b)&(a^d)if s else(a^d)&(b^d))>>sb&1
		R[u]=d
	elif o in(_A1,'ccmn'):
		if Ab(q[3][1],F):x=q[0];a=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);x=q[1];b=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);s=o==_A1;r=a-b if s else a+b;d=r&p;F[:]=[d>>sb&1,_p(d==0),_p(r>=0)if s else _p(r>p),_p((sn(a)-sn(b)if s else sn(a)+sn(b))!=sn(d))]
		else:fv=q[2][1];F[:]=[fv>>3&1,fv>>2&1,fv>>1&1,fv&1]
	elif o in Ak:
		i0=0 if cm else 1;x=q[i0];a=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);x=q[i0+1];b=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p)
		if _d(q)>i0+2:sm,sh=q[i0+2][1],q[i0+2][2];b=b<<sh&p if sm==A else b>>sh
		d=(a|b if o=='orr'else a^b if o=='eor'else a&~b if o=='bic'else a|~b if o=='orn'else a^~b if o=='eon'else a&b)&p
		if cm or o=='ands':F[:]=[d>>sb&1,_p(d==0),0,0]
		R[u]=d
	elif o in(A,C,E,'ror'):x=q[1];a=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);sh=q[2][1]if q[2][0]==1 else R[q[2][1]]&sb;R[u]=(a<<sh if o==A else a>>sh if o==C else sn(a)>>sh if o==E else a>>sh|a<<sb+1-sh)&p
	elif o in('ubfx',N,O,P,Q,S,T,U,_G,_h):
		x=q[1];a=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p)
		if o==T:R[u]=sb+1-a.bit_length()
		elif o==U:R[u]=_p(format(a,f"0{sb+1}b")[::-1],2)
		elif o in(_G,_h):R[u]=(_1(R[q[1][1]])if o==_G else R[q[1][1]]&W)&_M
		elif o==S:R[u]=(a<<64|R[q[2][1]])>>q[3][1]&p
		else:c,j=q[2][1],q[3][1];bm=(1<<j)-1;R[u]=(R[u]&p&~(bm<<c)|(a&bm)<<c if o==O else R[u]&p&~bm|a>>c&bm if o==P else(a&bm)<<c if o==Q else(a>>c&bm)-(1<<j)if o==N and(a>>c&bm)>>j-1 else a>>c&bm)&p
	elif o in('csel',V,X,G,Y,Z):
		c=Ab(q[-1][1],F)
		if o==Z:R[u]=_p(c)
		elif o in(G,Y):x=q[1];v=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);R[u]=(v+_p(c)if o==G else-v if c else v)&p
		else:x=q[1];v1=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);x=q[2];v2=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);R[u]=(v1 if c else v2+1 if o==V else-v2 if o==X else v2)&p
	elif o in(e,f,g,H,h,i,l,m,'msub',n):
		x=q[1];a=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p);x=q[2];b=x[1]&p if x[0]==1 else R[x[1]]&(W if x[2]else p)
		if o in(H,h):R[u]=((R[q[1][1]]&W)*(R[q[2][1]]&W)if o==H else _1(R[q[1][1]])*_1(R[q[2][1]]))&_M
		elif o==l:sa,a1=sn(a),sn(b);R[u]=abs(sa)//abs(a1)*(1 if(sa<0)==(a1<0)else-1)&p if a1 else 0
		else:R[u]=(a*b if o==e else-a*b if o==n else(R[q[1][1]]&_M)*(R[q[2][1]]&_M)>>64 if o==f else _3(R[q[1][1]])*_3(R[q[2][1]])>>64 if o==g else(a//b if b else 0)if o==i else R[q[3][1]]+a*b if o==m else R[q[3][1]]-a*b)&p
	else:raise Ft(o)
class Em:
	def __init__(S,P,m,bm=_D,ps=4,r0=0):S.P=P;S.x=[0]*33;S.m=m;S.m16=bm;S.ps=ps;S.r0=r0;S.N=S.Z=S.C=S.V=0
	def run(S,pc=0,stop=(),hook=_D,tally=_D,mx=20000000,pc_ge=_D):
		P,R,M,B,ps,r0=S.P,S.x,S.m,S.m16,S.ps,S.r0;ba=_a(M,_q);n=_d(P);F=[_p(S.N),_p(S.Z),_p(S.C),_p(S.V)];st=sg=0;W=4294967295
		while 1:
			if stop and pc in stop:S.N,S.Z,S.C,S.V=F;return pc
			if pc>=n:break
			if hook and pc in hook:S.N,S.Z,S.C,S.V=F;hook[pc](S);F=[_p(S.N),_p(S.Z),_p(S.C),_p(S.V)];B=S.m16
			t=P[pc];op=t[0]
			if op is _D:pc+=1;continue
			if tally is not _D:tally[pc]=tally.get(pc,0)+1
			st+=1
			if pc_ge is not _D and pc>=pc_ge:sg+=1
			if st>mx:raise RuntimeError('a64')
			pc+=1
			if op=='b':pc=t[1]
			elif op==_i:R[30]=pc*ps;pc=t[1]
			elif op[0]=='b'and _d(op)>2 and op[1]=='.':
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
			else:Ae(t,R,F,M,B,ba,0)
			R[32]=0
		S.N,S.Z,S.C,S.V=F;return sg if pc_ge is not _D else st
def _r(e,a,f,lb=_D,h=_D,ps=4,r0=_D,pc=0,mx=20000000,pc_ge=_D,d=()):
	P=_c(e,lb);P=P[0]if lb is _D else P;E=Em(P,f,h,ps,r0)
	for(k,v)in a.items()if _a(a,dict)else _n(a):E.x[k]=v&_M
	if r0 is not _D and(not _a(a,dict)or 30 not in a):E.x[30]=r0
	c=E.run(pc,d,mx=mx,pc_ge=pc_ge);return E.x[:32],f,c,E
def _6v(H,L,b,c=0):d=(int(H)*(1<<int(L))+63)//64;s=(d*64+383)//384;P=max(2,(s-1).bit_length());g=3*(1<<(P-2))if(P>=3 and 3*(1<<(P-2))>=s)else(1<<P);return(int(L)+8)*(d+64)*8+16*g*14*8+((int(b)+63)//64)*8+int(c)
