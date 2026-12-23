AK='all'
Bu='null_ev'
Bw='//@end'
BF='ev_c'
AA='K'
U='p'
Bx=enumerate
BG=divmod
By=bytearray
B_='.Lp_top2'
An=None
CJ='^\\s+[a-z][a-z0-9.]*\\b'
CR='first_bad'
CS='handoff3c'
CT='handoff3b'
CU='handoff3a'
CV='null_nl'
CX=B_
CY='FR_DA2'
CW='FR_DA1'
CZ='famof_tab'
Ca='OFFKEY'
C3='.Lmb_t'
C2='cases'
C1='G_SCR'
Cf='rows_skip'
D7='rows_emitting'
BS='dyn'
BT='hand'
BU='l3_exit'
Bv='node'
BV='last'
BW='FR_U3'
BX='cha_null'
BY='NULLSLOT'
BZ='KKEY'
DH='little'
Bf='CW3'
Bg='flushes'
Ch='leaves'
As='fault'
At='PBITS'
Au='OFF'
Av='REGBYTES'
Aw=Bw
Ax='//@seg'
Ay='\n'
Bh='tbnz'
B3='BMS'
B2='c4'
BD='GW'
B0='EK'
B4='C2'
A=Exception
Bi=list
AX='row_disp'
Aa='node_L2'
Ac='//'
Ad='lam'
Ae='CW'
AM='PRICE_ROW'
AN='PRICE_CAND'
AL='row'
Af='null_last'
AO='NF3'
A4='SPANK'
AP='LASTADD'
AQ=tuple
AD='t3'
A8='PRICE_HAND'
AE='EBITS'
A9='over'
AF='miss'
Bj='c3'
A3='GX'
A5='t1'
AB='pt_l3_next'
A0='NF'
z='NMAXPOS'
A6=False
x='rows'
w=abs
v='nodes'
q='maxover_ppm'
u='x'
s='cands'
y='T'
r='AE'
t='DB'
p='DA'
n='gate'
i='per_orbit'
h=Bx
f='E8'
e='bad'
d='ret'
c='MU'
b=BG
o=sorted
Y='#'
X=set
a='E'
T=str
S=min
j=bool
P=max
N=all
L='t2'
J=round
H=sum
K=int
G=An
E=dict
D='ok'
C=len
B=range
import random,re as W,struct as C5,time,stor_bound as B6
Ci,Cj,Ck=C5.Struct('<Q'),C5.Struct('<I'),C5.Struct('<H')
from fractions import Fraction as Fr
from math import isqrt,log2
import v20_lat_b2 as Q,stor_bound as Ag
M=(1<<64)-1
DQ=(1<<32)-1
Cl=1<<32
k=E(CW=26,PB=28,CW3=24,EB=26)
k_B=E(CW=28,PB=30,CW3=26,EB=28)
PT_SPLIT=1<<58
Cm=40*(1<<64)//10**6+1
KW=100,125,150
Ot=2
def K8(d,lam,T,gate=G,geo=G,isq=isqrt):
	Q=isq;L=gate;M=geo or k;Y,o,R,p=M[Ae],M['PB'],M[Bf],M['EB'];L=L if L is not G else KW[Ot]*(1<<64)//10000;Z=lambda n:Q(n-1)+1;I=lambda a,b:-(-a//b);a=(1<<64)-1;U=1<<32;C=12;V=[S(a,(d[A+1]<<64)//(d[A]*T))for A in B(C)];q=[((d[A]*T<<38)+d[A+1]-1)//d[A+1]for A in B(C)];W=[0]*C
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
def MP(O,f1,bp,mut=0):
	C=mut;G='g',f1,bp,C;H=O[Bj]
	if G in H:return H[G]
	M=k_B if O[U]>=PT_SPLIT else k;I,J=M[Ae],M['PB'];V=1<<38-J;W=((bp+1<<J)-1 if C!=2 else bp<<J)if bp<V-1 else 1<<38;D=f1<<I;N=D if C==1 else(f1+1<<I)-1;P=O[A3][0];X=O[A3][1];Y=O[B0][1];Z=O[BD][0];a=O[c][1][0];b=0 if C==1 else 1<<I;A=[]
	for E in(-1,1):
		K=[]
		for L in B(0 if E<0 else 1,-121 if E<0 else 121,E):
			F=L<<32;d=0 if D<=F<=N else D-F if F<D else F-N;Q=d-X;R=W-((Q>>13)**2*Y>>64 if Q>0 else 0)
			if R<0:break
			S=isqrt((R*Z>>64)+1<<52)+1;T=-a*L;K.append((L,T-P-S+Cl-1,T+P+S-1+b))
		A=K[::-1]+A if E<0 else A+K
	H[G]=A;return A
def K7(O,f1,f0,bp,mut=0):
	B=f1,f0,bp,mut;C=O[Bj]
	if B in C:return C[B]
	E=k_B if O[U]>=PT_SPLIT else k;A=f0<<E[Ae];D=[(D,B+A>>32,C+A>>32)for(D,B,C)in MP(O,f1,bp,mut)if B+A>>32<=C+A>>32];C[B]=D;return D
def L6(O,cell,b3,mut=0):
	E=cell;F=E,b3,mut
	if F in O[B2]:return O[B2][F]
	H=k_B if O[U]>=PT_SPLIT else k;K,L,M=H[Bf],H['EB'],H['PB'];Y=1<<38-M;Q=E<<K;R=(E+1<<K)-1;T=(b3+1<<L)-1 if b3<1<<38-L else 1<<38;A=[]
	for D in(-1,1):
		I=[]
		for V in B(0 if D<0 else 1,-121 if D<0 else 121,D):
			J=V<<32;Z=0 if Q<=J<=R else S(w(Q-J),w(R-J));W=Co(O,2,Z)
			if W>T:break
			I.append((V,P(S(T-W>>M,Y-1)-(mut==3),0)))
		A=I[::-1]+A if D<0 else A+I
	assert N(A[B][0]+1==A[B+1][0]for B in B(C(A)-1));X=(A[0][0],[A for(B,A)in A])if A else G;O[B2][F]=X;return X
def KJ(O,x,rem3):C=O[c];A=lambda k:-H(C[A][k]*x[A]for A in B(k+1,12));return E(x=Bi(x),C2=A(2),c1b=A(1),c0b=A(0),rem3=rem3)
def JT(O,nd,mut=0):
	B=mut;C=k_B if O[U]>=PT_SPLIT else k;A,I,R=C[Ae],C[Bf],C['EB'];D=O[c];J=nd[B4];S=J>>32;E=L6(O,J>>I&(1<<32-I)-1,nd['rem3']>>R,B==3 and 3);F=[];T=B if B<3 else 0
	if E is G:return F
	for(V,K)in h(E[1]):H=S+E[0]+V;L=nd['c1b']-D[2][1]*H;W=nd['c0b']-D[2][0]*H;M=L>>32;N=W-D[1][0]*M;P=L>>A&(1<<32-A)-1;Q=N>>A&(1<<32-A)-1;F.append((H,(P,Q,K),N>>32,M,K7(O,P,Q,K,T)))
	return F
def Db(O,nd,mut=0):
	A=X()
	for(C,K,D,E,F)in JT(O,nd,mut):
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
def OL(O,x,k,rem):
	D=rem;A,R,G=O['d'],O[Ad],O[y];S,T,I=O[c],O[BD],O[A3];E=[]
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
R=[0]*40
NC=0x600000000000
Mq=0x5ffffffffff0
AC=31232<<32
class Fault(A):0
def l(v):v&=DQ;return v-(1<<32)if v>>31 else v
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
MEM=DU()
EM=[]
DV={'||':lambda a,b:K(j(a or b)),'&&':lambda a,b:K(j(a and b)),'|':lambda a,b:a|b,'^':lambda a,b:a^b,'&':lambda a,b:a&b,'==':lambda a,b:K(a==b),'!=':lambda a,b:K(a!=b),'<':lambda a,b:K(a<b),'>':lambda a,b:K(a>b),'<=':lambda a,b:K(a<=b),'>=':lambda a,b:K(a>=b),'<<':lambda a,b:a<<b,'>>':lambda a,b:a>>b,'+':lambda a,b:a+b,'-':lambda a,b:a-b,'*':lambda a,b:a*b,'/':lambda a,b:a//b,'%':lambda a,b:a%b}
Bk={'||':1,'&&':1,'==':2,'!=':2,'<':2,'>':2,'<=':2,'>=':2,'+':3,'-':3,'|':4,'&':4,'^':4,'*':5,'/':5,'%':5,'<<':5,'>>':5}
Cr={}
def O(e,sym):
	B=Cr.get(e)
	if B is G:
		D=W.findall('0x[0-9a-fA-F]+|\\d+|[A-Za-z_.$][\\w.$]*|<<|>>|<=|>=|==|!=|&&|\\|\\||[-+*/%&|^~!<>()]',e);A=[0]
		def F():
			B=D[A[0]];A[0]+=1
			if B=='(':C=E(0);A[0]+=1;return C
			if B in'-~!':C=F();return(lambda S:-C(S))if B=='-'else(lambda S:~C(S))if B=='~'else lambda S:K(not C(S))
			if B[0].isdigit():G=K(B,0);return lambda S:G
			return lambda S:S[B]
		def E(m):
			B=F()
			while A[0]<C(D)and D[A[0]]in Bk and Bk[D[A[0]]]>m:G=D[A[0]];A[0]+=1;H=E(Bk[G]);B=(lambda a,b,g:lambda S:g(a(S),b(S)))(B,H,DV[G])
			return B
		B=Cr[e]=E(0)
	return B(sym)
def split(r):
	if'['not in r:return[A.strip()for A in r.split(',')]if r.strip()else[]
	C=[];A='';D=0
	for B in r:
		D+=(B=='[')-(B==']')
		if B==','and D==0:C.append(A.strip());A=''
		else:A+=B
	if A.strip():C.append(A.strip())
	return C
V={}
DA='add sub adds subs cmp cmn ccmp ccmn rbit clz sdiv udiv neg mvn orn eon movz movk and orr eor ands tst bic mov lsl lsr asr ubfx sbfx bfi bfxil ubfiz sxtw uxtw mul madd msub mneg umulh smulh umull smull csel csinc csneg cneg cset cinc ldr ldrh ldrb ldrsw ldrsh ldrsb str strh strb ldp ldpsw stp ld64b st64b ldadd stadd staddb b bl br blr ret b.cond cbz cbnz tbz tbnz adr nop'.split()
SPB=1048576
Ai=SPB+512
PTB=10485760
EBB=11534336
AR=28672<<32
Oa=65536
DIRB,AG,AV,A7,g,AJ,A1,AW=1<<44,2<<44,3<<44,4<<44,5<<44,30720<<32,31744<<32,32256<<32
A2=1<<60
F=1<<62
AH=26624<<32,27136<<32
Bm=1
Aj={}
def Mo(A):B=A.sym;C=E(K=B[BZ],OFF=B[Ca],NMAXPOS=B[z],NULLSLOT=B[BY],LASTADD=B[AP],SLOTN=B['SLOTN'],SPANK=B[A4],REGBYTES=B[Av]);C.update(Aj);return C
def Ke(rows,kv):
	C=[];D=kv[z]-1
	for(E,A,B)in rows:
		if B-A<=D:C.append((E,A,B))
		else:
			while A<=B:F=B if B<A+D else A+D;C.append((E,A,F));A=F+1
	return C
def Cw(O,rows,kv):
	A=kv;G,H=A[AA],A[Au];J=Ke(rows,A);I=C(J);U=7*O[t][0]&M;Q=[]
	for D in B(0,I,2):
		K,E,V=J[D];L=E+H
		if not 0<=L<=G-3:L=H+E%3
		W=L+G*(V-E+(A[AP]if D==I-1 else 0))+A[A4]*(K%3);X=K*O[p][1]+E*O[p][0]&M;Y=K*O[t][1]+E*O[t][0]&M
		if D+1<I:
			N,F,Z=J[D+1];P=F+H
			if not 0<=P<=G-3:P=H+F%3
			R=P+G*(Z-F+(A[AP]if D+1==I-1 else 2*A[AP]))+A[A4]*(N%3);S=N*O[p][1]+F*O[p][0]&M;T=N*O[t][1]+F*O[t][0]&M
		else:R=S=T=0
		Q+=[W,8,X,R,U,Y,S,T]
	return Q
def B8(A,fl,b,ph,sl,la,mut=0):
	C=fl,b,ph,sl,la,mut;D=A.__dict__.setdefault('pc',{})
	if C in D:return D[C]
	F=A.sym[z];E=(b>>ph|b<<3-ph)&7;J=A.lw[A.lp[BX]+la][0]
	if mut==1:E=0
	G=A.by[A.bp[CZ]+E];I=H((~E&7)>>A%3&1 for A in B(sl+1))if sl<F else 0;D[C]=J if sl>=F or G==255 or not I else A.cte(fl,la,G,I);return D[C]
def Ou(O,A,fl=8,tmut=0):
	F=fl;D=Mo(A);J=A.sym;K=Q.If;N=O[r];H=[AV+64];E=O['c5'];E.clear();I,P,S,L=J[A0],J[At],J[AO],J[AE];R,V,T,W=D[Av],D[A4],D[AA],D[AP];MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(AV,AV+(1<<36));MEM.add(PTB,PTB+4096);MEM.add(EBB,EBB+(1<<24));MEM.add(AW,AW+64);MEM.wr(AW,8,T*(D[BY]+D[AP]));MEM.wr(AW+8,8,8);MEM.wr(AW+32,8,7*O[t][0]&M)
	def X(ws):
		A=H[0]+63&~63
		for(B,D)in h(ws):MEM.wr(A+8*B,8,D)
		H[0]=A+8*C(ws);return A
	def U(s,n):
		A=0
		for C in B(n):A=K(A,s)
		return A
	def Y(u,c):A=[O[B3][K(u,U(N[1],(c+A)%3))]for A in B(3)];return A[0]*64+A[1]*8+A[2]
	def Z(a):
		A=a-DIRB>>3;B='d',A
		if B not in E:F=A&(1<<I)-1;G=A>>I&(1<<P)-1;H=A>>I+P;C=K7(O,H,F,G);E[B]=X(Cw(O,C,D))if C else AW
		return E[B]
	def a(a):
		D=a-AG>>3;F='e',D
		if F not in E:
			J,K=D>>L+1,D&(1<<L+1)-1;B=L6(O,J,K)if J<1<<S and K<=1<<L else G;A=H[0]
			if B is G:MEM.wr(A,8,0);MEM.wr(A+8,4,1<<31);H[0]+=16
			else:
				MEM.wr(A,8,B[0]&M)
				for(N,P)in h(B[1]):MEM.wr(A+8+4*N,4,P<<I)
				MEM.wr(A+8+4*C(B[1]),4,1<<31);H[0]+=8+4*C(B[1])+4+7&~7
			E[F]=A
		return E[F]
	def c(a):
		B,A=b(a-g,80);A>>=3
		if A==0:return g+80*K(B,N[2])
		C,D=b(A-1,3);return AH[F-8]+Y(B,C)*R+8*D
	def d(a):
		C,D=b(a-AH[F-8],R);B,E=b(D>>3,V)
		if B>2:raise Fault('tb index')
		G,H=b(E,T);I,J=b(G,W);return NC+4*A.pcof(B8(A,F,C>>3*(2-B)&7,H%3,J,I,tmut))
	def e(a):A,B=b(a-AJ>>3,729);return g+80*K(B,U(N[2],A))
	def f(a):A=a-A7>>1;B=(A+2048)//4096;C=A-4096*B;return 8+8*(3*(C%3)+B%3)
	MEM.add(DIRB,DIRB+(8<<2*I+P),Z);MEM.add(AG,AG+(8<<S+L+1),a);MEM.add(AH[F-8],AH[F-8]+512*R,d);MEM.add(g,g+58320,c);MEM.add(AJ,AJ+17496,e);MEM.add(A1-(1<<20),A1+(1<<20),lambda a:(a-A1>>1)%3*729);MEM.add(A7-(1<<28),A7+(1<<28),f)
def Bn(O,S,p0=EBB):D='FR_L3PIN';I='FR_S3';E='FR_S2';F='FR_S1';G='FR_S0';B='FR_MU';H,C,A=O[c],O[p],O[t];return[(S[B],H[2][1]),(S[B]+8,DIRB),(S[B]+16,H[2][0]),(S[CW],C[1]),(S[CW]+8,A7),(S[CW]+16,A[1]),(S[CY],C[2]),(S[CY]+8,A[2]),(S['FR_E3'],AG),(S['FR_M3X'],A1),(S['FR_P2'],AJ),(S['FR_MB'],A7),(S[G],2*A[0]),(S[G]+8,3*C[0]),(S[F],3*A[0]),(S[F]+8,9*A[0]),(S[E],4*A[0]),(S[E]+8,6*A[0]),(S[I],5*A[0]),(S[D],AR),(S[D]+8,PTB)]
def DB(O,x):
	A=0
	for C in B(3,12):
		for D in B(x[C]%3):A=Q.If(A,O[r][C])
	return A
def Oc(O,base,x2,x1,x0):C=O['B'];A=[base[A]+x2*C[2][A]+x1*C[1][A]+x0*C[0][A]for A in B(12)];return G if Q.NS(A)else(A2+8*Q.KZ(A[:6])&M,F+8*Q.KY(A[6:])&M)
def DZ(O,nd,kv,fl,p0=EBB):
	d=nd[u];M=[H(d[A]*O['B'][A][C]for A in B(3,12))for C in B(12)];I={};N=J=D=Q=K=R=0;S=JT(O,nd);E=p0;T=[]
	for(U,i,V,W,e)in S:
		X=Ke(e,kv);Y=P(1,C(X));N+=Y;R+=1-(Y&1)
		for(Z,a,f)in X:
			A=0;F=0
			for b in B(3):
				if Oc(O,M,U,W+Z,V+a+b)is An:F|=1<<b
			g=9 if F==0 else 3 if bin(F).count('1')==2 else 6
			for h in B(a,f+1):
				L=Oc(O,M,U,W+Z,V+h)
				if L:
					I[L]=I.get(L,0)+1;A+=1;c=E;E+=8
					if fl==9 and c>>15&1:D+=1;T.append(c-32768+8);E=EBB+65536*D+64
			if A:
				G=(A-1)//g
				if F&1==0:J+=(5 if fl==9 else 4)*A-1+G;K+=G-1
				else:J+=(5 if fl==9 else 4)*A+2*G;K+=2*G
				Q+=1
	return I,C(S),N,J+31*D,D,E,T,Q,K,R
def Da(O,A,nd,fl=8,p0=EBB):
	k='ball';l='L3_D3';m='L3_AB';I=nd;y=Mo(A);U=I[u];z,b,d=O[c],O[p],O[t];L=A.sym
	for A0 in[A for A in MEM.pg if A<<12<AV]:del MEM.pg[A0]
	for A1 in B(C(R)):R[A1]=0
	EM.clear();A.clear();D=lambda a,v:MEM.wr(a,8,v&M);D(Ai+L[m],O['A0']+H(U[A]*b[A]for A in B(4,12)));D(Ai+L[m]+8,O['B0']+H(U[A]*d[A]for A in B(4,12)));D(Ai+L[l],b[3]);D(Ai+L[l]+8,d[3])
	for(A3,A4)in Bn(O,L,p0):D(SPB+A3,A4)
	D(SPB+400,PTB+256);D(PTB+256,EBB+65536);D(PTB+264,PTB+512);D(PTB+512,0);D(SPB+480,19088743);D(EBB,A2);D(EBB+24,0);MEM.wr(SPB+L[BW],2,DB(O,U));D(PTB,p0);R[17]=PTB;R[26]=b[0];R[27]=d[0];R[28]=DIRB;R[29]=z[1][0]&M;R[0]=U[3]&M;R[2]=I[B4]&M;R[6]=I['rem3'];R[7]=I['c1b']&M;R[4]=I['c0b']&M;R[30]=Ai;R[32]=SPB;Y,F,J,V,n,A5,A7,A9,o,W=DZ(O,I,y,fl,p0)
	try:Z=A.run('pt_handoff3',mx=3*(40+31*F+6*J+V)+2000);q=''
	except Fault as AA:Z=As;q=T(AA)
	K={}
	for r in EM:K[r]=K.get(r,0)+1
	a=A.hits;e=A.txt;f=H(B for(A,B)in zip(e,a)if A[0]!='@');AC=a[A.lab[CX]]-1;AD=H(B for(A,B)in zip(e,a)if A=='br x0');P=Dc(A);S=A.counts();s=S.get('chain',0)+S.get(CV,0)+S.get(Af,0)+S.get(Bu,0)+S.get('pt_flush_sync',0);v=S.get('e9_spill_push',0);g=Q.HT_NEW;h=AE=0
	if Z!=As and I.get(k)is not G:AF=[H(U[A]*O['B'][A][C]for A in B(3,12))for C in B(12)];w={AG for A in I[k]if(AG:=Oc(O,AF,A[0],A[1],A[2]))};h=C(w-X(K));AE=C(X(K)-w)
	AH=C(EM);AI=s-(5*(J-F)-W)-P[BV]*F;i=H(B for(A,B)in zip(e,a)if A=='sub x28, x0, #8, lsl #12');AJ=AI==(5 if fl==9 else 4)*AH+o+14*i and v==17*i
	try:x=MEM.rd(PTB,8)==A5 and N(MEM.rd(A,8)==4089 and MEM.rd(A+8,8)==19088743 for A in A7)
	except Fault:x=A6
	AK=Z==AB and K==Y and h==0 and x and AJ and i==n and AC==F and AD==J and f==P['pre']+(P[Bv]+P[AL])*F+(5*(J-F)-W)+P[BV]*F+V and s+v==V+(5*(J-F)-W)+P[BV]*F and f==g[A8]-Bm+g[AN]*F+g[AM]*J-W+V;return E(ok=j(AK),end=Z,fault=q,leaves=C(EM),want=H(Y.values()),cands=F,rows=J,ev_c=W,E=V,flushes=n,rows_emitting=A9,rows_skip=o,dyn=f,ball_missing=h,mismatch=0 if K==Y else C(X(K.items())^X(Y.items())))
def Dc(A):
	if hasattr(A,'sh'):return A.sh
	B=lambda g:H(1 for A in A.sg if A==g);D=A.lab[CX];C=D
	while not A.txt[C].startswith(Bh):C+=1
	A.sh=E(hand=B(CU)+B(CT)+B(CS),sent=C-D+1,exit=B(BU),node=B(Aa),row=B(AX),last=B(Af));A.sh['pre']=A.sh[BT]+A.sh['sent']+A.sh['exit'];return A.sh
def Z(O,A,nodes,fl=8,tmut=0,p0=EBB,keep=0,stop=0):
	Ou(O,A,fl,tmut);B=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,ev_c=0,E=0,dyn=0,faults=0,bad=0,flushes=0,ball_missing=0,rows_emitting=0,rows_skip=0,flavour=fl)
	for G in nodes:
		C=Da(O,A,G,fl,p0);B[v]+=1;B[D]+=C[D];B[e]+=not C[D];B['faults']+=C['end']==As
		for F in(Ch,s,x,BF,a,BS,Bg,'ball_missing',D7,Cf):B[F]+=C[F]
		if not C[D]and CR not in B:B[CR]=C
		if keep:B.setdefault('runs',[]).append(C)
		if stop and not C[D]:break
	A.use();B[D]=B[e]==0 and B[v]>0;return B
Cx,Cy,Cz,m,STKB=1879048192,1895825408,1912602624,1929379840,1946157056
def AI(A,lab,x0=0,x1=0,stops=(),hooks=G):
	for D in B(C(R)):R[D]=0
	R[28]=Oa;R[30]=Mq;R[32]=STKB+4096;R[0]=x0;R[1]=x1;return A.run(lab,stops=stops,hooks=hooks)
def I(txt,seg=G,mac=G):
	H=W.compile(CJ);E=[];C=G;D=0
	for F in txt.split(Ay):
		A=F.strip()
		if A[:6]==Ax:C=A.split()[1];continue
		if A[:6]==Aw:C=G;continue
		if A.startswith('.macro '):D=A.split()[1]
		elif A=='.endm':D=0
		B=F.split(Ac,1)[0].rstrip()
		if(seg and C==seg or mac and D==mac)and B.strip()and not B.endswith(':')and not B.strip().startswith('.')and H.match(B):E.append(B.strip())
	return E
def pt_light(d):
	from pathlib import Path
	import v20_lat_b2 as V
	return V.verify_w20_dmr_asm(Path(d)/'kernels_w11_dmr.s')
def NR(d,hb=20261223,phases='all'):
	from pathlib import Path
	import v20_lat_b2 as V
	if phases=='light':return pt_light(d)
	return V.verify_w20_b2_live(Path(d)/'kernels_w11_dmr.s',hb=hb)
