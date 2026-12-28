aI='ldrb';aJ='strb'
from math import log2 as aH;aG=dict;ar='n_strips';aB='little';aC='max_node_log2';aD='staddb';aE='max_row_B';aF='W_s'
_t=ar;_u='ccmn';ak=False;Ka=True;_a=isinstance;_b=range;_d=len;_n=enumerate;_p=int;_q=bytearray;av='other';ap='//@end';ao='staddh';au='st64b';al='ccmp';an='tbnz';_o='adr';_m='cbnz';_k='cbz';_i='bl';_h='uxtw';_Z='cmn';_V='stp';_P='//';_L='\\';_K='blr';_J='ldadd';_I='ld64b';_H='ldpsw';_G='sxtw';_F='#';_E='w';_D=None;_C='ram_log2';_B=_D;_A=_B;r=tuple;o=next;AH=_A;U=all;T=zip;M=round;N=max;K=float;J=_p;I=_d;H=sum;C=_b;import sys;from fractions import Fraction as F;from itertools import product;from math import isqrt,log2;G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];S=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]];Hx=196608;HL=F(350,1);_7,s=1764,1000;aj=F(700,10000);_6=F(700,10000);Jc,KD=F(17,20),F(17,20);O=F(45,100),F(85,100);M1=49,52;V=1<<48;OO=423;AI=128;NT=1+OO*AI;AJ=38;A3=64;Y=1<<27;M7=1<<16;P=1<<14;q=1<<16;A4=1<<16;A5=1<<57;Mn=64;A6=261,243,228,173,173,173;l=347,323,302,230,230,230;v=r(2*A+1 for A in A6);w=r(2*A+1 for A in l);W=1
for t in v:W*=t
Z=1
for t in w:Z*=t
m=Z;a=1<<52;AK=(1<<37)*8;AL=1<<31;A7=8388608;AM=8*A7;A8=1<<44;y=1<<25;B=8;Lb=1909;E=50;L9=8316803598542081;aA=51;KM=0x29c93ca6a5014a1;z=30*(1<<59);A0=56.5;AX,AY,AZ=63.8,62.5,59.5;A=96;X=F(355,113)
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
HI=3324170471168;az=22888456380;aw=2944;W25_K2_B=8070523294452023296;W27_N_B=296352743424;_dl=126100789566373888;W25_K4_B=270215977642393600;ax=33554432;W26_CRT_G5_10_B=1344056332288;W32_CRT_G5_10_B=928057511466106880;W32_PACK_B=9712286612783104;W27_RA_SLAB=F(310,1);ay=((0,0,0,1,0,0),(0,0,0,0,1,0),(0,0,0,0,0,1),(0,1,0,-1,0,0),(0,0,1,0,0,-1),(1,1,0,0,1,1));FO=91*(1<<26)*2056;H_=None
def Gk():
	global H_
	if H_ is not None:return aG(H_)
	k=[list(r)for r in ay];h=am(k);assert abs(h)==1;P=mm(k,mm(AN(G),L(k)));v=AN([[F(G[i][j])for j in(1,0)]for i in(1,0)]);l=F(Hx,1)*W27_RA_SLAB**2;Q=F(_7,s)*l;t=lambda a,b,n=200:H(((K(a)+(i+.5)*(K(b)-K(a))/n)*(1-(K(a)+(i+.5)*(K(b)-K(a))/n))**4)*(K(b)-K(a))/n for i in C(n));O=t(0,KD,1000);d=[];e=0;z=(1<<64)-(1<<56);B=(0,15,23,33,43,53,63,73,85)
	for a,b in zip(B,B[1:]):
		f,u=F(a,100),F(b,100);E=t(f,u)/O;R=min(KD,F(1)-f)+aj;A=[J(_9(R*Q*P[i][i]))+1 for i in C(6)];o=((2*A[0]+64)//64)*64
		for D in A[1:]:o*=2*D+1
		q=KD+aj-f;w=2*(J(_9(q*l*v[0][0]))+1)+1;p=2*(J(_9(q*l*v[1][1]))+1)+1;m=w*(o+17*65536);c=(min(((p+7)//8)*8,z//m)//8)*8;I=(p+c-1)//c;g=c*m+(1<<28);assert g<(1<<64)and c%8==0 and 8<=c<=z//m;e=N(e,g);d.append(aG(q_lo=K(f),q_hi=K(u),wt=E,W_s=c,n_strips=I,af_ch=w,as_ch=p,row_B=o,node_B=g,node_log2=M(aH(g),4)))
	y=FO<=A8;r=aG(ok=bool(abs(h)==1 and e<(1<<64)and y and _d(d)==8),det_U=J(h),ra_slab=K(W27_RA_SLAB),W_s=[x[aF]for x in d],n_strips=[x[_t]for x in d],max_node_B=e,max_node_log2=M(aH(e),4),max_row_B=N(x['row_B']for x in d),arena_B=FO,arena_ok=y,shells=d);H_=aG(r);return r
W29_RA_SLAB=F(607,2);_W29C=None
def _Z9h(K_=128,Q_=4096):
	global _W29C
	if _W29C is not None:return aG(_W29C)
	from math import pi,gamma as gm,sqrt as sq,ceil as ce
	u=[list(r)for r in ay];d=am(k:=u);assert abs(d)==1;g=mm(u,mm(AN(G),L(u)));mx=AN(g);q=AN([[F(G[i][j])for j in(1,0)]for i in(1,0)]);p=AN(q);a8=c([[G[i][j]for j in(1,0)]for i in(1,0)]);mi=[[mx[i][j]for j in C(2)]for i in C(2)];O=[K(AN(mi)[i][i])for i in C(2)];ae,af=sq(O[0]),sq(O[1]);ad=AN([[g[i][j]for j in C(3,6)]for i in C(3,6)]);al=c(ad);l=K(al.h);dv=K(am(ad));V3=4.*pi/3.;v=[[F(mx[i][j])for j in C(6)]for i in C(6)];T=[F(0)]*6;uf=[[F(0)]*6 for _ in C(6)]
	for i in C(6):
		T[i]=v[i][i]
		for j_ in C(i+1,6):uf[i][j_]=v[i][j_]/T[i]
		for r_ in C(i+1,6):
			for c_ in C(i+1,6):v[r_][c_]-=v[r_][i]*v[i][c_]/T[i]
	dl=F(700,10000);S=sq(K(T[2]));Q=1./S;an=H(1.-(b_/K_)**2 for b_ in C(K_))/K_;ao=H(sq(1.-(b_/K_)**2)for b_ in C(K_))/K_;a7,Z,Y=4.*ae*af,6.*(ae+af),9.;ak=2.*Q*an*a7;aj=2.*Q*ao*Z+a7;ai=2.*Q*Y+Z;ah=Y;m=F(Hx,1)*W29_RA_SLAB**2;Bc=F(_7,s)*m;y=lambda a,b,n=200:H(((K(a)+(i+.5)*(K(b)-K(a))/n)*(1-(K(a)+(i+.5)*(K(b)-K(a))/n))**4)*(K(b)-K(a))/n for i in C(n));wt=y(0,KD,1000);o=[];f=0;aa=0;z=(1<<64)-(1<<56);A=(0,15,23,33,43,53,63,73,85);ag=Q_*K_*8;P=p[1][1];a0=p[0][1]/P;I=p[0][0]-p[0][1]*p[0][1]/P
	for a,b in zip(A,A[1:]):
		t,h_=F(a,100),F(b,100);w_=y(t,h_)/wt;sb=min(KD,F(1)-t)+dl;h=K(sb*Bc);R=l+sq(h)/Q_+.5*S;assert R>=l+sq(h)/Q_+.5*S-1e-9;a1=(sq(h)+R)**2;w=lambda p_:(V3/sq(dv))*(a1**(1.5+p_))*1.5*gm(1.5)*gm(p_+1.)/gm(2.5+p_);W=((ce(ak*w(1.5)+aj*w(1.)+ai*w(.5)+ah*w(0.))+63)//64)*64;D=1
		for i in C(3,6):D*=2*(J(sq(h*K(g[i][i])))+1)+1
		aa+=D;V=KD+dl-t;X=(_9(V*m)+a8.h)**2;xm=J(_9(X/I))+1;V_=0
		for P_ in C(-xm,xm+1):
			rs=X-I*P_*P_
			if rs<0:continue
			t_=-a0*P_;ac=J(_9(rs/P))+1;V_+=(ce(K(t_))+ac)-(t_.numerator//t_.denominator-ac)+1
		Ia=2*(J(_9(V*m*q[0][0]))+1)+1;pa=2*(J(_9(V*m*q[1][1]))+1)+1;e=((pa+7)//8)*8;E=(Ia*pa)*(W+17*65536)+D*8+ag+(1<<28);assert W<(1<<52)and E<z and e%8==0;f=N(f,E);o.append(aG(q_lo=K(t),q_hi=K(h_),wt=w_,W_s=e,n_strips=1,af_ch=Ia,as_ch=pa,ell_pts=V_,row_B=W,tbl_d3=D,node_B=E,node_log2=M(aH(E),4),h3e=M(R,3),Rf=h))
	B=FO<=A8;r=aG(ok=bool(abs(d)==1 and f<z and B and _d(o)==8 and U(x[ar]==1 for x in o)),det_U=J(d),ra_slab=K(W29_RA_SLAB),K=K_,Q=Q_,W_s=[x[aF]for x in o],n_strips=[x[ar]for x in o],max_node_B=f,max_node_log2=M(aH(f),4),max_row_B=N(x['row_B']for x in o),sum_d3=aa,tmpl_B=ag,h2d=M(K(a8.h),2),h3o=M(l,2),sd2=M(S,2),h3e0=o[0]['h3e'],Rf0=o[0]['Rf'],arena_B=FO,arena_ok=B,shells=o,_kc=(O,[K(x)for x in T],[[K(x)for x in r_]for r_ in uf],dv,l,ak,aj,ai,ah));_W29C=aG(r);return r
def main(w10_e8=1,w10_cof=1,w11_dmr=1,w13_polx=1,w14_hires=1,w14_wrap=1,w15_2z=1,w17_16t=1,w17_sz4d=1,w18_g10=1,w19_g14=1,w19_polx2b=1,w20_pp3i=1,w22_dead_a=1,w22_crt14=1,w24_mask64=1,w24_d5=1,w25_k2=1,w25_k3=1,w25_k4=1,w25_lut15=1,w27_slab8d=0,w29_ell4d=0):
	c=AB(O[0]);I=AB(O[1]);S,T=M1;assert c<=1<<S and I<=1<<T;AO=1<<S;AP=1<<T;L=A2(Jc);v=min(Jc,F(1)-O[0]+aj);w=A2(v);a2=704*globals()[_E][1]*globals()[_E][2]*globals()[_E][3]*globals()[_E][4]*globals()[_E][5];assert a2==0x5feabc5792ab40 and a2%64==0;assert(not w14_hires)or((1<<28)*8+(1<<28)*1024<=A8);assert(not w15_2z)or((9<<25)*8+(9<<25)*1024<=A8);ws=_Z9h()if(w27_slab8d and w29_ell4d)else(Gk()if w27_slab8d else None);a0=F(ws[aE])if w27_slab8d else(F(a2)if w11_dmr else F(I));r=(1+J(D(F(aq)*F(9855,10000)))+1)if w22_dead_a else Ny;i=D(F(r)*a0);Q=J(at(KD+aj))+1;k=(r-1)if w22_dead_a else aq;assert k<=J(A3*L);X=AN(G);x=[_9((Jc+aj)*R*X[A][A])for A in C(6)];A1=[_9((KD+aj)*B2*X[A][A])for A in C(6)];A7=[_9((F(1)+aj)*R*X[A][A])for A in C(6)];A9=[_9((F(1)+aj)*B2*X[A][A])for A in C(6)];n=U(A7[A]<F(A6[A]+1)for A in C(6))and U(A9[A]<F(l[A]+1)for A in C(6))and 8*W<1<<64 and Z<1<<59;o=I<=a and c<=1<<S and I<=1<<T and Q<a and V+I<1<<52;AA=q;AC=1;p=8*(1<<B);AD=Lb*8+(B+1)*p*8+H((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(Lb,p)*8+24*(1<<B);P=F(W25_K2_B)if w25_k2 else(F(HI)if w22_crt14 else F(0));a3=(F(_dl)if w25_k3 else F(0))+(F(W25_K4_B)if w25_k4 else F(0))+F(W27_N_B)+F(W26_CRT_G5_10_B)+F(W32_CRT_G5_10_B)+F(W32_PACK_B);e=_0(w14_wrap=w14_wrap,w18_g10=w18_g10,w19_g14=w19_g14)+a3;f=16*Q+y+(1<<30);d=F(az)if w24_mask64 else F(0);a1=d+(F(aw)if w24_d5 else F(0))+(F(ax)if w25_lut15 else F(0));b=D(F(ws['max_node_B'])+d)if w27_slab8d else D(a0+17*q+(1<<20)+d);AG=-(-b.numerator//b.denominator>>AJ)+1;g=8*W+(0 if w11_dmr else 8*m)+17*r*A4+A5+8*r+32*Q+(1<<14)+AK+AL+A8+(1<<54 if w10_e8 else 1<<61)+((461879*((2*181835112 if w20_pp3i else 181835112)if w19_polx2b else 11737319 if w17_16t else 3597115)*8+(1<<29))if w13_polx else 0)+(14632800 if w17_sz4d else 0)+a1;AI=F(2)**57 if A0<=57 else AH;s=z+AI+1072*L;t=D(i+r*(17*q+(1<<20))+Y*s+M7*f+g+(4*(e+P)if w10_cof else(e+P))+F(2)**64+F(2)**64+F(2)**60+F(1<<26)*d+a1+F(1<<44)*F(1<<40));A=lambda x:K(aH(F(x).numerator)-aH(F(x).denominator))+5e-07;AM=[(S,M(K(O[0]+aj),7),M(A(L),4)),(T,M(K(O[1]+aj),7),M(A(w),4))];h=aG(T12_MAX_log2=A(j),corner_h_a=K(E6.h/J5(R)),corner_h_b=K(E6.h/J5(B2)),CB0_log2=A(c),CB1_log2=A(I),Ea_plus_log2=A(k),Eb_plus_log2=A(Q),SA1_log2=A(L),SB1_log2=A(L),n_sc_nodes=r,max_rows_per_Cs=AC,epoch_buf_bytes=AA,skew_stride_bytes=A4,stageb_g_L=B,bcoord_node_log2=A(f),f_node_L=E,f_node_log2=A(e),crt14_node_log2=A(P)if P>0 else 0.,levels=AM,score_rows_total_log2=A(i),score_node_log2=A(b),score_node_blocks_log2=A(AG),emitter_log2=A(g),list_node_log2=A(s),list_pool_cap_log2=A(z),machine_total_log2=A(t),box_ok=n,sink_ok=o,amax=[M(K(A),2)for A in x],bmax=[M(K(A),2)for A in A1]);u=aG(box_ok=n,sink_ok=o,stageb_g_fits_ok=AD<=y,bcoord_node_lt_2_64=f<1<<64,f_node_lt_2_64=e<1<<64,crt14_node_lt_2_64=P<1<<64,score_node_lt_2_64=b<F(2)**64,dummy_arena_ok=42*Q*8<A5,emitter_lt_2_64=g<2**64,machine_lt_2_100=t<F(2)**100)
	if w27_slab8d:h['w27_slab8d']=aG(det_U=ws['det_U'],ra_slab=ws['ra_slab'],W_s=ws[aF],n_strips=ws[_t],max_node_log2=ws[aC],arena_B=ws['arena_B'],arena_ok=ws['arena_ok']);u['w27_slab8d_ok']=ws['ok']
	a4=Gd();h['desc_slab']=a4;u['desc_slab_ok']=a4['ok']
	if w27_slab8d and w29_ell4d:h['w29_ell4d']=aG(K=ws['K'],Q=ws['Q'],sum_d3=ws['sum_d3'],tmpl_B=ws['tmpl_B'],max_row_log2=M(aH(ws[aE]),4),max_node_log2=ws[aC],ns=ws[ar],W_s=ws[aF]);u['w29_ell4d_ok']=ws['ok']
	h['checks']=u;h['ok']=U(u.values());return h
def Gd(slab_B=131072,hit_B=8,flush_mu=2048,n_owners=1<<27,flushes_ub=1<<81,r_max=48):
	from math import log as _ln;d=slab_B//hit_B;a=flush_mu/r_max;b=d/r_max;f=(-a+b*(1.+_ln(a/b)))/_ln(2.)if b>a>0 else 0.;c=f+aH(flushes_ub);e=n_owners*slab_B;g=bool(hit_B==8 and slab_B==131072 and slab_B%hit_B==0 and r_max>=48 and 0<flush_mu<=2048 and b>a>0 and n_owners<=1<<27 and flushes_ub>=1<<81 and e<1<<64 and c<=-50.);return aG(ok=g,slab_B=slab_B,hit_B=hit_B,slots=d,flush_mu=flush_mu,r_max=r_max,n_owners=n_owners,flushes_ub=flushes_ub,node_B=e,node_log2=aH(e),log2_p_flush=f,log2_p_ovf=c,p_ovf=2.**c if c>-1070 else 2.**-1070)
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
	A1=Kz(M,2.**47,M.OP['lf'],M.OP['lg']);return aG(ok=a and N==0 and b>0 and x<=2.**18 and o==0 and A1[_C]<64.,alg_ok=a,fb_primes=_d(I),split_live_by_depth=p[:8])
import re as _re;_M=(1<<64)-1;Ah=lambda s:_re.split(',(?![^\\[]*\\])',s);Ad={};Ac={'eq':0,'ne':1,'cs':2,'hs':2,'cc':3,'lo':3,'mi':4,'pl':5,'vs':6,'vc':7,'hi':8,'ls':9,'ge':10,'lt':11,'gt':12,'le':13,'al':14};Ag='ldr','ldar','ldur','ldrh',aI,'ldrsw','ldrsh','ldrsb','str','strh',aJ,'ldp',_H,_V;Af=_I,au,_J,'stadd',aD,ao;Al='add','sub','adds','subs','adc','adcs','sbc','sbcs','cmp',_Z;Ak='and','orr','eor','bic','ands','tst','orn','eon'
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
	def er(d,ps,c):
		if _L not in d:return d
		for(a,b)in zip(ps,c):
			if a in d:d=d.replace(a,b)
		return d
	j={k_:any((w_:=x.split(_D,1)[0])in M or _L in w_ for x in e_ if not x.startswith('//@'))for k_,(_,e_)in M.items()}
	def ex(h):
		b=[];e=b.append;g=b.extend
		for a in h:
			if a[0]=='/'and a.startswith('//@'):e(a);continue
			c=a.split(_D,1)[0]
			if c in M:
				f_,e_=M[c];c_=a.split(_D,1);g_=[x.strip()for x in c_[1].split(',')]if _d(c_)>1 else[]
				f=e_ if not f_ else[er(d,f_,g_)for d in e_]
				g(ex(f)if j[c]else f)
			else:e(a)
		return b
	r=ex(F);_ec[t]=r;return r
def _s(p,d=_D,pfx=_D):
	O={};D,J,S=[],{},[];c=_D
	for a in _e(ko(p).read()):
		if a.startswith('//@seg '):c=a.split()[1];O.setdefault(c,[]);continue
		if a==ap:c=_D;continue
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
def _c1(c_):
	_,e,i,d=c_;h,L,k,c=d
	def tg(t):
		if _d(t)>1 and t[-1]in'fb'and t[:-1].isdigit():a=h[t[:-1]];return next(x for x in a if x>i)if t[-1]=='f'else next(x for x in reversed(a)if x<=i)
		return L.get(t,k)
	b,_,l=e.partition(' ');A=[x.strip()for x in(l.split(',')if'['not in l else Ah(l))]if l else[]
	try:
		if b in('b',_i)or b.startswith('b.'):return(b,tg(A[0]))
		elif b in(_k,_m,_o):return(b,_2(A[0],c,b==_o),tg(A[1]))
		elif b in('tbz',an):return(b,_2(A[0],c)[0],_8(A[1]),tg(A[2]))
		elif b in('ret','br',_K,'mrs','msr'):return(b,_2(A[b=='msr'],c,b=='mrs')[0]if A else 30)
		elif b in Ag:m=b in('ldp',_H,_V);f=2 if m else 1;g=b[0]=='l';return(b,_2(A[0],c,g),_2(A[1],c,g)[0]if m else 0,Aj(A[f],A[f+1]if _d(A)>f+1 else _D,c))
		elif b in Af:return(b,_2(A[0],c,b==_I),_2(A[1],c,1)[0]if b==_J else 0,_2(A[2 if b==_J else 1].strip('[]'),c)[0])
		else:
			q=[];o=b not in('cmp',_Z,'tst',al,_u)
			for(j,a)in _n(A):
				if a[0]==_F:q.append((1,_8(a)))
				elif a in Ac:q.append((2,Ac[a]))
				elif' 'in a:z=a.split();q.append((3,z[0],_p(z[-1].lstrip(_F))if _F in z[-1]else 0))
				elif a in(_h,_G):q.append((3,a,0))
				else:q.append((0,)+_2(a,c,o and j==0))
			return(b,q)
	except Exception:return(av,e)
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
	b=(h,L,_d(c),pt);P=[(_D,)if(e.endswith(':')or e.startswith(_P)or e=='nop')else(_D,e,i,b)for(i,e)in _n(c)]
	d=(P,L)if lb is _D else P;Ad[k]=d;return d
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
def Ae(t,R,F,r,B,ai,m,Ft=ValueError,ad='mneg',ac='madd',ab='sdiv',a9='udiv',a8='smull',a7='smulh',a6='umulh',a5='mul',a4='cset',a3='cneg',a2='csneg',a1='csinc',a0='rbit',Z='clz',Y='extr',X='ubfiz',W='bfxil',V='bfi',U='sbfx',T='movk',S='movz',Q='neg',P='mvn',M='umull',L='cinc',K='asr',J='lsr',G='lsl'):
	a=t[0];g=_W
	if a in Ag:
		(l,s),I,ah=t[1],t[2],t[3];c=Ai(ah,R)
		if a in('ldp',_H,_V):
			i=4 if s or a==_H else 8
			if a==_V:_4(r,c,i,R[l],m);_4(r,c+i&_M,i,R[I],m)
			else:
				E,z=_5(r,c,i,m),_5(r,c+i&_M,i,m)
				if a==_H:E,z=_1(E)&_M,_1(z)&_M
				R[l],R[I]=E,z
			return
		i=4 if a=='ldrsw'else 2 if a[3:]in('h','sh')else 1 if a[3:]in('b','sb')else 4 if s else 8;ag=a[3:5]in('sw','sh','sb');C=r if B is _D or a not in(aI,aJ)else B
		if a[0]=='l':
			k=_5(C,c,i,m)
			if ag and k>>8*i-1:k-=1<<8*i
			R[l]=k&_M if ag else k&(g if s else _M)
		else:_4(C,c,i,R[l],m)
		return
	if a in Af:
		(l,s),I,ae=t[1],t[2],t[3];c=R[ae]&_M
		if a in(_I,au):
			if c&63 or l&1 or l>22 or l<=ae<l+8 or not m and l<=18<l+8:raise Ft('ls64')
			for u in _b(8):
				if a==_I:R[l+u]=_5(r,c+8*u,8,m)
				else:_4(r,c+8*u,8,R[l+u],m)
		elif a in(_J,'stadd'):
			i=4 if s else 8;k=_5(r,c,i,m);_4(r,c,i,k+R[l],m)
			if a==_J:R[I]=k
		else:
			if a==ao and c&1:raise Ft(ao)
			i=1 if a==aD else 2;C=r if B is _D else B;_4(C,c,i,_5(C,c,i,m)+R[l],m)
		return
	if a==av:raise Ft(str(t[1]))
	d=t[1];D=a in('cmp',_Z,'tst',al,_u);h,s=(33 if m else 32,d[0][2])if D else(d[0][1],d[0][2]);e=g if s else _M;x=31 if s else 63;o=_1 if s else _3
	if a in('mov',P,Q,S,T):
		if a==T:aa=d[2][2]if _d(d)>2 else 0;R[h]=R[h]&e&~(65535<<aa)|d[1][1]<<aa
		else:b=d[1];k=(b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e))<<(d[2][2]if a==S and _d(d)>2 else 0);R[h]=(~k if a==P else-k if a[:3]==Q else k)&e
	elif a in('negs','ngc','ngcs'):
		b=d[1];f=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);N=a[1]=='g';y=-f-(1-F[2]if N else 0);j=y&e
		if a[-1]=='s':F[0]=j>>x&1;F[1]=_p(j==0);F[2]=_p(y>=0);F[3]=_p((-o(f))!=o(j))if not N else((f&j)>>x&1)
		R[h]=j
	elif a in Al:
		q=0 if D else 1;b=d[q];c=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);b=d[q+1];f=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e)
		if _d(d)>q+2:A,n=d[q+2][1],d[q+2][2];f=(f<<n if A==G else f>>n if A==J else o(f)>>n if A==K else _1(f)<<n if A==_G else(f&g)<<n)&e
		v=a[0]in'sc'and a!=_Z;N=_d(a)>2 and a[1:3]in('dc','bc');y=c-f-(1-F[2]if N else 0)if v else c+f+(F[2]if N else 0);j=y&e
		if a[-1]=='s'or D:F[0]=j>>x&1;F[1]=_p(j==0);F[2]=_p(y>=0)if v else _p(y>e);F[3]=_p((o(c)-o(f)if v else o(c)+o(f))!=o(j))if not N else((c^f)&(c^j)if v else(c^j)&(f^j))>>x&1
		R[h]=j
	elif a in(al,_u):
		if Ab(d[3][1],F):b=d[0];c=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);b=d[1];f=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);v=a==al;y=c-f if v else c+f;j=y&e;F[:]=[j>>x&1,_p(j==0),_p(y>=0)if v else _p(y>e),_p((o(c)-o(f)if v else o(c)+o(f))!=o(j))]
		else:H=d[2][1];F[:]=[H>>3&1,H>>2&1,H>>1&1,H&1]
	elif a in Ak:
		q=0 if D else 1;b=d[q];c=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);b=d[q+1];f=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e)
		if _d(d)>q+2:A,n=d[q+2][1],d[q+2][2];f=(f<<n if A==G else o(f)>>n if A==K else f>>n)&e
		j=(c|f if a=='orr'else c^f if a=='eor'else c&~f if a=='bic'else c|~f if a=='orn'else c^~f if a=='eon'else c&f)&e
		if D or a=='ands':F[:]=[j>>x&1,_p(j==0),0,0]
		R[h]=j
	elif a in(G,J,K,'ror'):b=d[1];c=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);n=d[2][1]if d[2][0]==1 else R[d[2][1]]&x;R[h]=(c<<n if a==G else c>>n if a==J else o(c)>>n if a==K else c>>n|c<<x+1-n)&e
	elif a in('ubfx',U,V,W,X,Y,Z,a0,_G,_h):
		b=d[1];c=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e)
		if a==Z:R[h]=x+1-c.bit_length()
		elif a==a0:R[h]=_p(format(c,f"0{x+1}b")[::-1],2)
		elif a in(_G,_h):R[h]=(_1(R[d[1][1]])if a==_G else R[d[1][1]]&g)&_M
		elif a==Y:R[h]=(c<<64|R[d[2][1]])>>d[3][1]&e
		else:p,u=d[2][1],d[3][1];w=(1<<u)-1;R[h]=(R[h]&e&~(w<<p)|(c&w)<<p if a==V else R[h]&e&~w|c>>p&w if a==W else(c&w)<<p if a==X else(c>>p&w)-(1<<u)if a==U and(c>>p&w)>>u-1 else c>>p&w)&e
	elif a in('csel',a1,a2,L,a3,a4):
		p=Ab(d[-1][1],F)
		if a==a4:R[h]=_p(p)
		elif a in(L,a3):b=d[1];k=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);R[h]=(k+_p(p)if a==L else-k if p else k)&e
		else:b=d[1];E=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);b=d[2];z=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);R[h]=(E if p else z+1 if a==a1 else-z if a==a2 else z)&e
	elif a in(a5,a6,a7,M,a8,a9,ab,ac,'msub',ad):
		b=d[1];c=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e);b=d[2];f=b[1]&e if b[0]==1 else R[b[1]]&(g if b[2]else e)
		if a in(M,a8):R[h]=((R[d[1][1]]&g)*(R[d[2][1]]&g)if a==M else _1(R[d[1][1]])*_1(R[d[2][1]]))&_M
		elif a==ab:af,O=o(c),o(f);R[h]=abs(af)//abs(O)*(1 if(af<0)==(O<0)else-1)&e if O else 0
		else:R[h]=(c*f if a==a5 else-c*f if a==ad else(R[d[1][1]]&_M)*(R[d[2][1]]&_M)>>64 if a==a6 else _3(R[d[1][1]])*_3(R[d[2][1]])>>64 if a==a7 else(c//f if f else 0)if a==a9 else R[d[3][1]]+c*f if a==ac else R[d[3][1]]-c*f)&e
	else:raise Ft(a)
class Em:
	def __init__(S,P,m,bm=_D,ps=4,r0=0):S.P=P;S.x=[0]*33;S.m=m;S.m16=bm;S.ps=ps;S.r0=r0;S.N=S.Z=S.C=S.V=0
	def run(a,pc=0,stop=(),hook=_D,tally=_D,mx=20000000,pc_ge=_D):
		l,e,k,j,f,m=a.P,a.x,a.m,a.m16,a.ps,a.r0;s=_a(k,_q);p=_d(l);d=[_p(a.N),_p(a.Z),_p(a.C),_p(a.V)];i=n=0;o=4294967295;_ae=Ae;_ab=Ab;_ac=Ac;_M_=_M;_N=_D;ht=tally is not _D;hs=bool(stop);hh=bool(hook);hp=pc_ge is not _D
		while 1:
			if hs and pc in stop:a.N,a.Z,a.C,a.V=d;return pc
			if pc>=p:break
			if hh and pc in hook:a.N,a.Z,a.C,a.V=d;hook[pc](a);d=[_p(a.N),_p(a.Z),_p(a.C),_p(a.V)];j=a.m16
			c=l[pc];b=c[0]
			if b is _N:
				if _d(c)>1:c=l[pc]=_c1(c);b=c[0]
				else:pc+=1;continue
			if ht:tally[pc]=tally.get(pc,0)+1
			i+=1
			if hp and pc>=pc_ge:n+=1
			if i>mx:raise RuntimeError('a64')
			pc+=1
			if b=='b':pc=c[1]
			elif b==_i:e[30]=pc*f;pc=c[1]
			elif b[0]=='b'and _d(b)>2 and b[1]=='.':
				if _ab(_ac[b[2:]],d):pc=c[1]
			elif b==_k or b==_m:
				q,r=c[1]
				if(e[q]&(o if r else _M_)!=0)==(b==_m):pc=c[2]
			elif b=='tbz'or b==an:
				if(e[c[1]]>>c[2]&1!=0)==(b==an):pc=c[3]
			elif b==_o:e[c[1][0]]=c[2]*f
			elif b=='ret'or b=='br'or b==_K:
				g=e[c[1]]
				if b=='ret'and(m is _N or g==m):break
				if b==_K:e[30]=pc*f
				if f==4 and g&3:raise ValueError('al')
				pc=g>>2 if f==4 else g
			elif b=='mrs':e[c[1]]=d[0]<<31|d[1]<<30|d[2]<<29|d[3]<<28
			elif b=='msr':h=e[c[1]];d[:]=[h>>31&1,h>>30&1,h>>29&1,h>>28&1]
			elif b=='adds'and _d(c[1])==3 and not c[1][0][2]:
				d_=c[1];q1,q2=d_[1],d_[2];v1=q1[1]&_M_ if q1[0]==1 else e[q1[1]]&(o if q1[2]else _M_);v2=q2[1]&_M_ if q2[0]==1 else e[q2[1]]&(o if q2[2]else _M_);y=v1+v2;j_=y&_M_;d[:]=[j_>>63&1,_p(j_==0),_p(y>_M_),((v1^j_)&(v2^j_))>>63&1];e[d_[0][1]]=j_
			elif b=='adcs'and _d(c[1])==3 and not c[1][0][2]:
				d_=c[1];q1,q2=d_[1],d_[2];v1=q1[1]&_M_ if q1[0]==1 else e[q1[1]]&(o if q1[2]else _M_);v2=q2[1]&_M_ if q2[0]==1 else e[q2[1]]&(o if q2[2]else _M_);y=v1+v2+d[2];j_=y&_M_;d[:]=[j_>>63&1,_p(j_==0),_p(y>_M_),((v1^j_)&(v2^j_))>>63&1];e[d_[0][1]]=j_
			elif b=='adc'and _d(c[1])==3 and not c[1][0][2]:
				d_=c[1];q1,q2=d_[1],d_[2];e[d_[0][1]]=((q1[1]&_M_ if q1[0]==1 else e[q1[1]]&(o if q1[2]else _M_))+(q2[1]&_M_ if q2[0]==1 else e[q2[1]]&(o if q2[2]else _M_))+d[2])&_M_
			elif b=='mul'and not c[1][0][2]:d_=c[1];e[d_[0][1]]=(e[d_[1][1]]*e[d_[2][1]])&_M_
			elif b=='umulh':d_=c[1];e[d_[0][1]]=((e[d_[1][1]]&_M_)*(e[d_[2][1]]&_M_))>>64
			elif b=='smulh':d_=c[1];e[d_[0][1]]=((_3(e[d_[1][1]]&_M_)*_3(e[d_[2][1]]&_M_))>>64)&_M_
			elif b in('madd','msub')and not(c[1][0][2]or c[1][1][2]or c[1][2][2]):d_=c[1];v_=(e[d_[1][1]]&_M_)*(e[d_[2][1]]&_M_);e[d_[0][1]]=(e[d_[3][1]]+(v_ if b=='madd'else-v_))&_M_
			elif b=='orr'and _d(c[1])==3 and not c[1][0][2]:d_=c[1];q1,q2=d_[1],d_[2];e[d_[0][1]]=((q1[1]if q1[0]==1 else e[q1[1]]&(o if q1[2]else _M_))|(q2[1]if q2[0]==1 else e[q2[1]]&(o if q2[2]else _M_)))&_M_
			elif b=='add'and _d(c[1])==3:
				d_=c[1];q0,q1,q2=d_[0],d_[1],d_[2];mk=o if q0[2]else _M_;e[q0[1]]=((q1[1]&mk if q1[0]==1 else e[q1[1]]&(o if q1[2]else mk))+(q2[1]&mk if q2[0]==1 else e[q2[1]]&(o if q2[2]else mk)))&mk
			elif b=='sub'and _d(c[1])==3:
				d_=c[1];q0,q1,q2=d_[0],d_[1],d_[2];mk=o if q0[2]else _M_;e[q0[1]]=((q1[1]&mk if q1[0]==1 else e[q1[1]]&(o if q1[2]else mk))-(q2[1]&mk if q2[0]==1 else e[q2[1]]&(o if q2[2]else mk)))&mk
			elif b=='mov'and _d(c[1])==2:d_=c[1];q0,q1=d_[0],d_[1];mk=o if q0[2]else _M_;e[q0[1]]=q1[1]&mk if q1[0]==1 else e[q1[1]]&(o if q1[2]else mk)
			elif b==aD:
				ad=e[c[3]]&_M_;C_=k if j is _N else j;C_[ad]=((C_[ad]if _a(C_,_q)else C_.get(ad,0))+e[c[1][0]])&255
			elif b==aI and c[3][3]==0:ad=(e[c[3][0]]+c[3][2])&_M_;C_=k if j is _N else j;e[c[1][0]]=C_[ad]if _a(C_,_q)else C_.get(ad,0)&255
			elif b==aJ and c[3][3]==0:ad=(e[c[3][0]]+c[3][2])&_M_;(k if j is _N else j)[ad]=e[c[1][0]]&255
			elif b=='ldr'and c[3][3]==0 and not c[1][1]:ad=(e[c[3][0]]+c[3][2])&_M_;e[c[1][0]]=_p.from_bytes(k[ad:ad+8],aB)if s else k.get(ad,0)&_M_
			elif b=='str'and c[3][3]==0 and not c[1][1]:
				ad=(e[c[3][0]]+c[3][2])&_M_;vl=e[c[1][0]]&_M_
				if s:k[ad:ad+8]=vl.to_bytes(8,aB)
				else:k[ad]=vl
			else:_ae(c,e,d,k,j,s,0)
			e[32]=0
		a.N,a.Z,a.C,a.V=d;return n if hp else i
def _r(e,a,f,lb=_D,h=_D,ps=4,r0=_D,pc=0,mx=20000000,pc_ge=_D,d=()):
	P=_c(e,lb);P=P[0]if lb is _D else P;E=Em(P,f,h,ps,r0)
	for(k,v)in a.items()if _a(a,aG)else _n(a):E.x[k]=v&_M
	if r0 is not _D and(not _a(a,aG)or 30 not in a):E.x[30]=r0
	c=E.run(pc,d,mx=mx,pc_ge=pc_ge);return E.x[:32],f,c,E
