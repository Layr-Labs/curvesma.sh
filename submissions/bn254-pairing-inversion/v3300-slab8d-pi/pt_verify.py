U='p';Bx=enumerate;BG=divmod;By=bytearray;An=None;CW='FR_DA1';C3='.Lmb_t';C2='cases';C1='G_SCR';DH='little';Bf='CW3';B3='BMS';B2='c4';BD='GW';B0='EK';B4='C2';A=Exception;Bi=list;Ad='lam';Ae='CW';AQ=tuple
Bj='c3';A3='GX';A0='NF';x='rows';w=abs;v='nodes';q='maxover_ppm';u='x';s='cands';y='T';r='AE';t='DB';p='DA';n='gate';i='per_orbit';h=Bx;f='E8';e='bad';d='ret';c='MU';b=BG;o=sorted;Y='#';X=set;a='E';T=str;S=min;j=bool;P=max;N=all;L='t2';J=round;H=sum;K=int;G=An;E=dict;D='ok';C=len;B=range;import random,re as W,struct as C5,time,stor_bound as B6;Ci,Cj,Ck=C5.Struct('<Q'),C5.Struct('<I'),C5.Struct('<H');from fractions import Fraction as Fr;from math import isqrt,log2;import v20_lat_b2 as Q,stor_bound as Ag;M=(1<<64)-1;DQ=(1<<32)-1;Cl=1<<32;k=E(CW=26,PB=28,CW3=24,EB=26);k_B=E(CW=28,PB=30,CW3=26,EB=28);_ay=1<<58;Cm=40*(1<<64)//10**6+1;KW=100,125,150;Ot=2
def K8(d,lam,T,gate=G,geo=G,v=isqrt):
	Q=v;L=gate;M=geo or k;Y,o,R,p=M[Ae],M['PB'],M[Bf],M['EB'];L=L if L is not G else KW[Ot]*(1<<64)//10000;Z=lambda n:Q(n-1)+1;I=lambda a,b:-(-a//b);a=(1<<64)-1;U=1<<32;C=12;V=[S(a,(d[A+1]<<64)//(d[A]*T))for A in B(C)];q=[((d[A]*T<<38)+d[A+1]-1)//d[A+1]for A in B(C)];W=[0]*C
	for A in B(C-1,-1,-1):W[A]=Q((d[A]*T+d[A+1]-1)//d[A+1])+1+H((A+1)//2 for A in W[A+1:])
	J=[H(W[A+1:])+1 for A in B(C)];b=lambda k,D:(P(D-J[k],0)>>13)**2*V[k]>>64;X=E(C1=N(2*w(lam[A][C])<=d[C+1]for A in B(C)for C in B(A)),C2=N(1<<39<=V[A]<a and 0<d[A+1]<d[A]*T for A in B(3)),C3=b(1,120*U+1)>1<<38 and b(2,120*U+1)>1<<38);K=[0]*C;c=0
	for A in B(C-1,0,-1):K[A]=I(J[A]+Q((q[A]>>26)+1<<52)+1+(1<<25),U)+c;c+=K[A]+1>>1
	e=H(K[3:]);f=e+K[2];r=f+K[1];g=(1<<Y)-1+f;h=(1<<Y)-1+J[0]+r;D=[A+1 for A in V[:3]];F=[Z(A)for A in D];i=I(D[1]*g*g+D[0]*h*h,1<<64);j=Z(i);O=8192+J[1];l=(1<<27)+2*O*F[1]+(2*O*F[1]>>30)+I(D[1]*O*O,1<<64)+4+(D[0]>>12)+(D[0]>>37)+2*F[0]+(2*F[0]>>12)+5;s=l+i+(j<<33)+I(j*l,1<<32)+1;t=((1<<p)+(1<<o)<<26)+(F[2]<<R+1)+(F[2]>>38-R)+(D[2]>>64-2*R)+(1<<26)+3;u=I(2*(8192+J[2]+e)*F[2]*1003,1000)+(1<<27)+2;m=Cm+u+t+s;X[n]=m<=L;return N(X.values()),(m,1<<64),X
def Lp(o,full=1):
	P,I,C,O,J=o;D=12;A=E(p=P,B=I,d=C,lam=O,T=J);A[c]=[[(O[E][A]<<32)//C[A+1]if E>A else 0 for A in B(D)]for E in B(D)];A[B0]=[S(M,(C[A+1]<<64)//(C[A]*J))for A in B(D)];A[BD]=[((C[A]*J<<38)+C[A+1]-1)//C[A+1]for A in B(D)];K=[0]*D
	for G in B(D-1,-1,-1):K[G]=isqrt((C[G]*J+C[G+1]-1)//C[G+1])+1+H((A+1)//2 for A in K[G+1:])
	A[A3]=[H(K[A+1:])+1 for A in B(D)];A[Bj]={};A[B2]={};A['c5']={}
	if not full:return A
	A[p]=[8*Q.Nm(I[A][:6])&M for A in B(D)];A[t]=[8*H(I[C][6+A]*Q.NB[A]for A in B(6))&M for C in B(D)];A['A0']=A2+8*Q.L5&M;A['B0']=F+8*Q.L4&M;A[r]=[Q.NJ(I[A])for A in B(D)];L=Q.If;N=A[r][0];R=L(N,N);A[B3]=[(1 if Q.Io(A)else 0)|(2 if Q.Io(L(A,N))else 0)|(4 if Q.Io(L(A,R))else 0)for A in B(729)];return A
def Co(O,k,D):return(P(D-O[A3][k],0)>>13)**2*O[B0][k]>>64
def Cp(M):return isqrt(M<<52)+1
def MP(O,f,e,h=0):
	C=h;G='g',f,e,C;H=O[Bj]
	if G in H:return H[G]
	M=k_B if O[U]>=_ay else k;I,J=M[Ae],M['PB'];V=1<<38-J;W=((e+1<<J)-1 if C!=2 else e<<J)if e<V-1 else 1<<38;D=f<<I;N=D if C==1 else(f+1<<I)-1;P=O[A3][0];X=O[A3][1];Y=O[B0][1];Z=O[BD][0];a=O[c][1][0];b=0 if C==1 else 1<<I;A=[]
	for E in(-1,1):
		K=[]
		for L in B(0 if E<0 else 1,-121 if E<0 else 121,E):
			F=L<<32;d=0 if D<=F<=N else D-F if F<D else F-N;Q=d-X;R=W-((Q>>13)**2*Y>>64 if Q>0 else 0)
			if R<0:break
			S=isqrt((R*Z>>64)+1<<52)+1;T=-a*L;K.append((L,T-P-S+Cl-1,T+P+S-1+b))
		A=K[::-1]+A if E<0 else A+K
	H[G]=A;return A
def K7(O,e,f0,d,a=0):
	B=e,f0,d,a;C=O[Bj]
	if B in C:return C[B]
	E=k_B if O[U]>=_ay else k;A=f0<<E[Ae];D=[(D,B+A>>32,C+A>>32)for(D,B,C)in MP(O,e,d,a)if B+A>>32<=C+A>>32];C[B]=D;return D
def L6(O,a,e,d=0):
	E=a;F=E,e,d
	if F in O[B2]:return O[B2][F]
	H=k_B if O[U]>=_ay else k;K,L,M=H[Bf],H['EB'],H['PB'];Y=1<<38-M;Q=E<<K;R=(E+1<<K)-1;T=(e+1<<L)-1 if e<1<<38-L else 1<<38;A=[]
	for D in(-1,1):
		I=[]
		for V in B(0 if D<0 else 1,-121 if D<0 else 121,D):
			J=V<<32;Z=0 if Q<=J<=R else S(w(Q-J),w(R-J));W=Co(O,2,Z)
			if W>T:break
			I.append((V,P(S(T-W>>M,Y-1)-(d==3),0)))
		A=I[::-1]+A if D<0 else A+I
	assert N(A[B][0]+1==A[B+1][0]for B in B(C(A)-1));X=(A[0][0],[A for(B,A)in A])if A else G;O[B2][F]=X;return X
def KJ(O,x,rem3):C=O[c];A=lambda k:-H(C[A][k]*x[A]for A in B(k+1,12));return E(x=Bi(x),C2=A(2),c1b=A(1),c0b=A(0),rem3=rem3)
def JT(O,nd,a=0):
	B=a;C=k_B if O[U]>=_ay else k;A,I,R=C[Ae],C[Bf],C['EB'];D=O[c];J=nd[B4];S=J>>32;E=L6(O,J>>I&(1<<32-I)-1,nd['rem3']>>R,B==3 and 3);F=[];T=B if B<3 else 0
	if E is G:return F
	for(V,K)in h(E[1]):H=S+E[0]+V;L=nd['c1b']-D[2][1]*H;W=nd['c0b']-D[2][0]*H;M=L>>32;N=W-D[1][0]*M;P=L>>A&(1<<32-A)-1;Q=N>>A&(1<<32-A)-1;F.append((H,(P,Q,K),N>>32,M,K7(O,P,Q,K,T)))
	return F
def Db(O,nd,a=0):
	A=X()
	for(C,K,D,E,F)in JT(O,nd,a):
		for(G,H,I)in F:
			for J in B(H,I+1):A.add((C,E+G,D+J))
	return A
def KE(O,x,e=0):
	D,A,V=O['d'],O[Ad],O[y];E,F,C=D[1],D[2],D[3];W=H(Fr((D[C+1]*x[C]+H(A[B][C]*x[B]for B in B(C+1,12)))**2,D[C]*D[C+1])for C in B(3,12));Y=E*F*C;G=(Fr(V)*(1+Fr(e,1<<64))-W)*Y//1;J=X()
	if G<0:return J
	G=K(G);L=H(A[B][2]*x[B]for B in B(3,12));Q=isqrt(G//E)
	for I in B(-((L+Q)//C),(Q-L)//C+1):
		M=G-(C*I+L)**2*E
		if M<0:continue
		N=A[2][1]*I+H(A[B][1]*x[B]for B in B(3,12));R=isqrt(M//C)
		for P in B(-((N+R)//F),(R-N)//F+1):
			S=M-(F*P+N)**2*C
			if S<0:continue
			T=A[1][0]*P+A[2][0]*I+H(A[B][0]*x[B]for B in B(3,12));U=isqrt(S//(F*C))
			for Z in B(-((T+U)//E),(U-T)//E+1):J.add((I,P,Z))
	return J
def OL(O,x,k,a):
	D=a;A,R,G=O['d'],O[Ad],O[y];S,T,I=O[c],O[BD],O[A3];E=[]
	if A[k+1]>=G*A[k]:
		J=H(R[A][k]*x[A]for A in B(k+1,12));K=-J//A[k+1];L=G*A[k]*A[k+1];M=D*L
		for C in B(K-1,K+3):
			N=(1<<38)*(A[k+1]*C+J)**2
			if N<=M:E.append((C,-((N-M)//L)))
	else:
		F=-H(S[A][k]*x[A]for A in B(k+1,12));P=Cp((D*T[k]>>64)+1)
		for C in B(F-I[k]-P+Cl-1>>32,(F+I[k]+P>>32)+1):
			Q=Co(O,k,w((C<<32)-F))
			if Q<=D:E.append((C,D-Q))
	return E
def D8(O,n,seed,tries=300):
	J=random.Random(seed);D=[];G=X()
	for L in B(tries):
		A=[0]*12;E=1<<38;H=1
		for I in B(11,2,-1):
			F=OL(O,A,I,E)
			if not F:H=0;break
			K,E=J.choices(F,[A+1 for(B,A)in F])[0];A[I]=K
		if H and AQ(A)not in G:
			G.add(AQ(A));D.append(KJ(O,A,E))
			if C(D)>=n:break
	return D
R=[0]*40;AC=31232<<32
class Fault(A):0
class DU:
	def __init__(A):A.reg=[];A.pg={}
	def add(A,lo,hi,fn=G):A.reg.append((lo,hi,fn))
	def chk(B,a,n,w):
		for(C,D,A)in B.reg:
			if C<=a and a+n<=D:
				if w and A:raise Fault('write to table %x'%a)
				return A
		raise Fault(('write %x'if w else'read %x')%a)
	def rd(C,a,n):
		A=a&4095;B=C.pg.get(a>>12)
		if B is not G and A+n<=4096:return Ci.unpack_from(B,A)[0]if n==8 else Cj.unpack_from(B,A)[0]if n==4 else Ck.unpack_from(B,A)[0]if n==2 else B[A]
		D=C.chk(a,n,0)
		if D:return D(a)
		if B is G and A+n<=4096:return 0
		return C.rd(a,4096-A)|C.rd(a+4096-A,n-4096+A)<<8*(4096-A)
	def wr(D,a,n,v):
		A=a&4095;B=D.pg.get(a>>12);v&=(1<<8*n)-1
		if B is not G and A+n<=4096:
			if n==8:Ci.pack_into(B,A,v)
			elif n==4:Cj.pack_into(B,A,v)
			elif n==2:Ck.pack_into(B,A,v)
			else:B[A]=v
			return
		D.chk(a,n,1)
		while n:A=a&4095;C=S(n,4096-A);B=D.pg.setdefault(a>>12,By(4096));B[A:A+C]=(v&(1<<8*C)-1).to_bytes(C,DH);v>>=8*C;a+=C;n-=C
a0=DU();EM=[];DV={'||':lambda a,b:K(j(a or b)),'&&':lambda a,b:K(j(a and b)),'|':lambda a,b:a|b,'^':lambda a,b:a^b,'&':lambda a,b:a&b,'==':lambda a,b:K(a==b),'!=':lambda a,b:K(a!=b),'<':lambda a,b:K(a<b),'>':lambda a,b:K(a>b),'<=':lambda a,b:K(a<=b),'>=':lambda a,b:K(a>=b),'<<':lambda a,b:a<<b,'>>':lambda a,b:a>>b,'+':lambda a,b:a+b,'-':lambda a,b:a-b,'*':lambda a,b:a*b,'/':lambda a,b:a//b,'%':lambda a,b:a%b};Bk={'||':1,'&&':1,'==':2,'!=':2,'<':2,'>':2,'<=':2,'>=':2,'+':3,'-':3,'|':4,'&':4,'^':4,'*':5,'/':5,'%':5,'<<':5,'>>':5};Cr={}
V={};DA='add sub adds subs cmp cmn ccmp ccmn rbit clz sdiv udiv neg mvn orn eon movz movk and orr eor ands tst bic mov lsl lsr asr ubfx sbfx bfi bfxil ubfiz sxtw uxtw mul madd msub mneg umulh smulh umull smull csel csinc csneg cneg cset cinc ldr ldrh ldrb ldrsw ldrsh ldrsb str strh strb ldp ldpsw stp ld64b st64b ldadd stadd staddb b bl br blr ret b.cond cbz cbnz tbz tbnz adr nop'.split();a3=1048576;Ai=a3+512;a1=10485760;a2=11534336;AR=28672<<32;Oa=65536;DIRB,AG,AV,A7,g,AJ,A1,AW=1<<44,2<<44,3<<44,4<<44,5<<44,30720<<32,31744<<32,32256<<32;A2=1<<60;F=1<<62;AH=26624<<32,27136<<32;Bm=1;Aj={}
def pt_light(d):from pathlib import Path;import v20_lat_b2 as V;return V.verify_w20_dmr_asm(Path(d)/'kernels_w11_dmr.s')
def NR(d,hb=20261223,phases='all'):
	from pathlib import Path;import v20_lat_b2 as V
	if phases=='light':return pt_light(d)
	return V.verify_w20_b2_live(Path(d)/'kernels_w11_dmr.s',hb=hb)
