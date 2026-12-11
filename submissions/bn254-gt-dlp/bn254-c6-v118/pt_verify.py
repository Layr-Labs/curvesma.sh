BY=range
CO=enumerate
BZ=divmod
CP=bytearray
CQ='in_place_atab_flush'
CR='t2_long'
CS='//@ntt55_start'
CT='.Lp_top2'
Aw='bl'
Ax=None
CU='chain_table_E9'
D2='chain_table_E8'
D1='global'
CV='orbits_with_runs'
CX='flush_E9'
CY='ok_runs'
CZ='exact_ball_selfcheck_bad'
Ca='orbits'
Cb='seconds'
Cc='mnemonics_executed'
Cd='nmaxpos'
Ce='geometry_matches_file'
Cf='pkg_counter_agrees'
Cg='l3_counted'
Ch='/kernels_v32.s'
Ci=' b .Lp_top2\n .endif\n .endm\n .macro LBLT'
Cj='tails_are_the_segments'
Ck='^\\s+[a-z][a-z0-9.]*\\b'
Cl='region'
Cm='pt_tb_regions'
Cn='pt_orbit_check'
Co='CHK_K1'
Ay='e3_build_bin'
Cp='slow_pairs'
Cq='dev_ex'
Cr='pt_empty_init'
Cs='first_bad'
Cu='handoff3c'
Cv='handoff3b'
Cw='handoff3a'
Cx='null_nl'
Cy=CT
E1='FR_3DA0'
Cz='FR_DA2'
CW='FR_DA1'
C_='famof_tab'
D0='OFFKEY'
Ct='CHAFAM'
D3='.ifndef'
D4='staddb'
D5=ValueError
Ba='pop'
Bb='t2_chunked'
Bc='prices'
Bd='cert'
BW='caught'
Be='t3w'
Bf='t2f'
Bg='removed_old_handoff_lines'
C3='.Lmb_t'
C2='cases'
C1='G_SCR'
Bh='O_K1'
Bi='rows_skip'
D6='rows_emitting'
Bj='dyn'
Bk='hand'
Bl='l3_exit'
Bv='node'
Bm='last'
Bn='FR_U3'
Bo='cha_null'
Bp='NULLSLOT'
Bq='KKEY'
Br='.ifdef'
Bs='.rept'
Bt='.macro'
Bu='neg'
Bw='csneg'
Bx='ands'
By='cmp'
Bz='blr'
B_='tbz'
C0='cbz'
C4='wzr'
C5='xzr'
DZ='little'
C7='empty_nodes'
C8='unweighted_size_biased_sample'
C9='CW3'
Az='fallback'
CA='/kernels_pt.s'
A_='t6'
B1='flushes'
CB='leaves'
B3='fault'
B4='PBITS'
B5='OFF'
B6='REGBYTES'
B7='//@end'
B8='//@seg'
B9='\n'
BA='ldp'
BB='csinc'
BC='tbnz'
BD='uxtw'
BE='cands_P'
BF='rows_P'
BG='rows_exec'
BH='BMS'
B2='c4'
BI='GW'
B0='EK'
BJ='C2'
BK=next
A=Exception
BM=list
Ae='t3p'
Am='count_dev'
Af='row_disp'
Ag='node_L2'
Ah='.if'
Ai='//'
Aj='sxtw'
Ak='asr'
Al='lsr'
An='lam'
Ao='CW'
AP='PRICE_ROW'
AQ='PRICE_CAND'
AL='row'
AR='null_last'
A5='NF3'
AS='SPANK'
AT='LASTADD'
AU='lsl'
AV=tuple
AB='t3'
AW='.Ltop_3'
AC='PRICE_HAND'
AE='EBITS'
AD='over'
AF='miss'
CC='c3'
A6='GX'
A7='t1'
AG='pt_l3_next'
A0='NF'
z='NMAXPOS'
A8=False
x='rows'
w=abs
v='nodes'
o='maxover_ppm'
u='x'
s='cands'
q='T'
r='AE'
t='DB'
p='DA'
n='gate'
i='per_orbit'
h=CO
f='E8'
e='bad'
d='ret'
c='MU'
b=BZ
a=sorted
Y='#'
X=set
j='E'
T=str
S=min
I=bool
P=max
N=all
L='t2'
V=round
H=sum
K=int
G=Ax
E=dict
D='ok'
C=len
B=BY
import random as Ap,re as A2,struct as CD,time as J,stor_bound as Aq
D7,D8,D9=CD.Struct('<Q'),CD.Struct('<I'),CD.Struct('<H')
Da,Db,Dc,Dd,De,Df,Dg=A2.compile('(\\S+)\\s*-\\s*(\\S+)'),A2.compile('\\.[A-Za-z_]\\w*:'),A2.compile('([A-Za-z_.$][\\w.$]*|\\d+):\\s*(.*)$'),A2.compile('\\s*,\\s*'),A2.compile('\\s+'),A2.compile('-?(0x[0-9a-fA-F]+|\\d+)'),A2.compile('#([^,\\]!\\s][^,\\]!]*)')
Dh=A2.compile('#([^,\\]!]*)')
from fractions import Fraction as A9
Fr=A9
from math import isqrt as AH,log2 as A3
import v20_lat_b2 as Q,stor_bound as CE
M=(1<<64)-1
y=(1<<32)-1
DC=1<<32
k=E(CW=26,PB=28,CW3=24,EB=26)
DD=39*(1<<64)//10**6+1
PT_GATES=125,140,150
PT_G=2
def pt_cert(d,lam,T,gate=G,geo=G,isq=AH):
	Q=isq;L=gate;M=geo or k;Y,o,R,p=M[Ao],M['PB'],M[C9],M['EB'];L=L if L is not G else PT_GATES[PT_G]*(1<<64)//10000;Z=lambda n:Q(n-1)+1;I=lambda a,b:-(-a//b);a=(1<<64)-1;U=1<<32;C=12;V=[S(a,(d[A+1]<<64)//(d[A]*T))for A in B(C)];q=[((d[A]*T<<38)+d[A+1]-1)//d[A+1]for A in B(C)];W=[0]*C
	for A in B(C-1,-1,-1):W[A]=Q((d[A]*T+d[A+1]-1)//d[A+1])+1+H((A+1)//2 for A in W[A+1:])
	J=[H(W[A+1:])+1 for A in B(C)];b=lambda k,D:(P(D-J[k],0)>>13)**2*V[k]>>64;X=E(C1=N(2*w(lam[A][C])<=d[C+1]for A in B(C)for C in B(A)),C2=N(1<<39<=V[A]<a and 0<d[A+1]<d[A]*T for A in B(3)),C3=b(1,120*U+1)>1<<38 and b(2,120*U+1)>1<<38);K=[0]*C;c=0
	for A in B(C-1,0,-1):K[A]=I(J[A]+Q((q[A]>>26)+1<<52)+1+(1<<25),U)+c;c+=K[A]+1>>1
	e=H(K[3:]);f=e+K[2];r=f+K[1];g=(1<<Y)-1+f;h=(1<<Y)-1+J[0]+r;D=[A+1 for A in V[:3]];F=[Z(A)for A in D];i=I(D[1]*g*g+D[0]*h*h,1<<64);j=Z(i);O=8192+J[1];l=(1<<27)+2*O*F[1]+(2*O*F[1]>>30)+I(D[1]*O*O,1<<64)+4+(D[0]>>12)+(D[0]>>37)+2*F[0]+(2*F[0]>>12)+5;s=l+i+(j<<33)+I(j*l,1<<32)+1;t=((1<<p)+(1<<o)<<26)+(F[2]<<R+1)+(F[2]>>38-R)+(D[2]>>64-2*R)+(1<<26)+3;u=I(2*(8192+J[2]+e)*F[2]*1003,1000)+(1<<27)+2;m=DD+u+t+s;X[n]=m<=L;return N(X.values()),(m,1<<64),X
CERT=[]
def DE(orbs,gates=PT_GATES):
	A=gates;L=Q.M.OP['p_lat'];B=[];M={};D=E(C1=0,C2=0,C3=0);G={A:0 for A in A};del CERT[:]
	for(U,d,W,X,Y)in orbs:
		Z,(I,e),F=pt_cert(W,X,Y,gate=1<<64);B.append(I);CERT.append((Z,I))
		for N in D:D[N]+=not F[N]
		b=K((A3(U)-L)//1.5);O=M.setdefault(b,[0]*(1+C(A)));O[0]+=1
		for(c,R)in h(A):T=not(F['C1']and F[BJ]and F['C3'])or I>R*(1<<64)//10000;G[R]+=T;O[1+c]+=T
	J=lambda e:V(e*100/(1<<64),5);return E(n=C(B),eps_min_pct=J(S(B)),eps_mean_pct=J(H(B)//C(B)),eps_max_pct=J(P(B)),fallbacks_at_gate_pct={A/100:G[A]for A in A},gate_pct=A[PT_G]/100,failed_checks=D,bands_1p5bit=[(L+1.5*B,A[0],A[1:])for(B,A)in a(M.items())],ok=D['C1']+D[BJ]+D['C3']==0 and G[A[PT_G]]==0)
def pt_orb(o,full=1):
	O,G,C,N,I=o;D=12;A=E(p=O,B=G,d=C,lam=N,T=I);A[c]=[[(N[E][A]<<32)//C[A+1]if E>A else 0 for A in B(D)]for E in B(D)];A[B0]=[S(M,(C[A+1]<<64)//(C[A]*I))for A in B(D)];A[BI]=[((C[A]*I<<38)+C[A+1]-1)//C[A+1]for A in B(D)];J=[0]*D
	for F in B(D-1,-1,-1):J[F]=AH((C[F]*I+C[F+1]-1)//C[F+1])+1+H((A+1)//2 for A in J[F+1:])
	A[A6]=[H(J[A+1:])+1 for A in B(D)];A[CC]={};A[B2]={};A['c5']={}
	if not full:return A
	A[p]=[8*Q._mr_da(G[A][:6])&M for A in B(D)];A[t]=[8*H(G[C][6+A]*Q.WB_MR[A]for A in B(6))&M for C in B(D)];A['A0']=A4+8*Q.A_OFF_MR&M;A['B0']=U+8*Q.B_OFF_MR&M;A[r]=[Q._st_f3(G[A])for A in B(D)];K=Q._add_st_f3;L=A[r][0];P=K(L,L);A[BH]=[(1 if Q._bad_st_f3(A)else 0)|(2 if Q._bad_st_f3(K(A,L))else 0)|(4 if Q._bad_st_f3(K(A,P))else 0)for A in B(729)];return A
def DG(O,k,D):return(P(D-O[A6][k],0)>>13)**2*O[B0][k]>>64
def DH(M):return AH(M<<52)+1
def pt_geo(O,f1,bp,mut=0):
	C=mut;G='g',f1,bp,C;H=O[CC]
	if G in H:return H[G]
	I,J=k[Ao],k['PB'];T=1<<38-J;U=((bp+1<<J)-1 if C!=2 else bp<<J)if bp<T-1 else 1<<38;D=f1<<I;M=D if C==1 else(f1+1<<I)-1;N=O[A6][0];V=O[A6][1];W=O[B0][1];X=O[BI][0];Y=O[c][1][0];Z=0 if C==1 else 1<<I;A=[]
	for E in(-1,1):
		K=[]
		for L in B(0 if E<0 else 1,-121 if E<0 else 121,E):
			F=L<<32;a=0 if D<=F<=M else D-F if F<D else F-M;P=a-V;Q=U-((P>>13)**2*W>>64 if P>0 else 0)
			if Q<0:break
			R=AH((Q*X>>64)+1<<52)+1;S=-Y*L;K.append((L,S-N-R+DC-1,S+N+R-1+Z))
		A=K[::-1]+A if E<0 else A+K
	H[G]=A;return A
def pt_rows(O,f1,f0,bp,mut=0):
	B=f1,f0,bp,mut;C=O[CC]
	if B in C:return C[B]
	A=f0<<k[Ao];D=[(D,B+A>>32,C+A>>32)for(D,B,C)in pt_geo(O,f1,bp,mut)if B+A>>32<=C+A>>32];C[B]=D;return D
def pt_e3(O,cell,b3,mut=0):
	E=cell;F=E,b3,mut
	if F in O[B2]:return O[B2][F]
	J,K,L=k[C9],k['EB'],k['PB'];W=1<<38-L;M=E<<J;Q=(E+1<<J)-1;R=(b3+1<<K)-1 if b3<1<<38-K else 1<<38;A=[]
	for D in(-1,1):
		H=[]
		for T in B(0 if D<0 else 1,-121 if D<0 else 121,D):
			I=T<<32;X=0 if M<=I<=Q else S(w(M-I),w(Q-I));U=DG(O,2,X)
			if U>R:break
			H.append((T,P(S(R-U>>L,W-1)-(mut==3),0)))
		A=H[::-1]+A if D<0 else A+H
	assert N(A[B][0]+1==A[B+1][0]for B in B(C(A)-1));V=(A[0][0],[A for(B,A)in A])if A else G;O[B2][F]=V;return V
def pt_node_data(O,x,rem3):C=O[c];A=lambda k:-H(C[A][k]*x[A]for A in B(k+1,12));return E(x=BM(x),C2=A(2),c1b=A(1),c0b=A(0),rem3=rem3)
def pt_cands(O,nd,mut=0):
	B=mut;A,H,Q=k[Ao],k[C9],k['EB'];C=O[c];I=nd[BJ];R=I>>32;D=pt_e3(O,I>>H&(1<<32-H)-1,nd['rem3']>>Q,B==3 and 3);E=[];S=B if B<3 else 0
	if D is G:return E
	for(T,J)in h(D[1]):F=R+D[0]+T;K=nd['c1b']-C[2][1]*F;U=nd['c0b']-C[2][0]*F;L=K>>32;M=U-C[1][0]*L;N=K>>A&(1<<32-A)-1;P=M>>A&(1<<32-A)-1;E.append((F,(N,P,J),M>>32,L,pt_rows(O,N,P,J,S)))
	return E
def Di(O,nd,mut=0):
	A=X()
	for(C,K,D,E,F)in pt_cands(O,nd,mut):
		for(G,H,I)in F:
			for J in B(H,I+1):A.add((C,E+G,D+J))
	return A
def pt_ball(O,x,e=0):
	D,A,V=O['d'],O[An],O[q];E,F,C=D[1],D[2],D[3];W=H(A9((D[C+1]*x[C]+H(A[B][C]*x[B]for B in B(C+1,12)))**2,D[C]*D[C+1])for C in B(3,12));Y=E*F*C;G=(A9(V)*(1+A9(e,1<<64))-W)*Y//1;J=X()
	if G<0:return J
	G=K(G);L=H(A[B][2]*x[B]for B in B(3,12));Q=AH(G//E)
	for I in B(-((L+Q)//C),(Q-L)//C+1):
		M=G-(C*I+L)**2*E
		if M<0:continue
		N=A[2][1]*I+H(A[B][1]*x[B]for B in B(3,12));R=AH(M//C)
		for P in B(-((N+R)//F),(R-N)//F+1):
			S=M-(F*P+N)**2*C
			if S<0:continue
			T=A[1][0]*P+A[2][0]*I+H(A[B][0]*x[B]for B in B(3,12));U=AH(S//(F*C))
			for Z in B(-((T+U)//E),(U-T)//E+1):J.add((I,P,Z))
	return J
def DI(O,x,t):
	C,F=O['d'],O[An];D=[t[2],t[1],t[0]]+BM(x[3:]);E=0
	for A in B(12):E+=A9((C[A+1]*D[A]+H(F[B][A]*D[B]for B in B(A+1,12)))**2,C[A]*C[A+1])
	return E/O[q]
def pt_ch(O,x,k,rem):
	D=rem;A,R,G=O['d'],O[An],O[q];S,T,I=O[c],O[BI],O[A6];E=[]
	if A[k+1]>=G*A[k]:
		J=H(R[A][k]*x[A]for A in B(k+1,12));K=-J//A[k+1];L=G*A[k]*A[k+1];M=D*L
		for C in B(K-1,K+3):
			N=(1<<38)*(A[k+1]*C+J)**2
			if N<=M:E.append((C,-((N-M)//L)))
	else:
		F=-H(S[A][k]*x[A]for A in B(k+1,12));P=DH((D*T[k]>>64)+1)
		for C in B(F-I[k]-P+DC-1>>32,(F+I[k]+P>>32)+1):
			Q=DG(O,k,w((C<<32)-F))
			if Q<=D:E.append((C,D-Q))
	return E
def DJ(O,n,seed,tries=300):
	J=Ap.Random(seed);D=[];G=X()
	for L in B(tries):
		A=[0]*12;E=1<<38;H=1
		for I in B(11,2,-1):
			F=pt_ch(O,A,I,E)
			if not F:H=0;break
			K,E=J.choices(F,[A+1 for(B,A)in F])[0];A[I]=K
		if H and AV(A)not in G:
			G.add(AV(A));D.append(pt_node_data(O,A,E))
			if C(D)>=n:break
	return D
def C6(r):A=r[BG]/P(r[BF],1);B=r[s]/P(r[BE],1);C=(r['N']-r[j])/P(r[j],1);r[C8]=E(rows=V(A,5),cands=V(B,5),extra=V(C,5),note='sample est; prod factors in pt_pop');return r
def BN(O,nodes,e,mut=0,kv=G):
	J=nodes;A=E(nodes=C(J),E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0)
	for B in J:
		F=pt_ball(O,B[u]);G=Di(O,B,mut);L=pt_ball(O,B[u],e);I=pt_cands(O,B,mut);A[s]+=C(I);A[x]+=H(C(A[4])for A in I);A[BG]+=H(P(1,C(pt_pieces(A[4],kv)))for A in I);A[BE]+=C({A[0]for A in F});A[BF]+=C({A[:2]for A in F});A[j]+=C(F);A['N']+=C(G);A[AF]+=C(F-G);A[AD]+=C(G-L);A[C7]+=not G
		for M in G-F:A[o]=P(A[o],K((DI(O,B[u],M)-1)*10**6))
	A[D]=A[AF]==0 and A[AD]==0 and A[j]>0;return C6(A)
def Dj(O,nd):
	A=pt_ball(O,nd[u]);J=nd[u];C=0
	if not A:return 0
	D=[A[0]for A in A];E=[A[1]for A in A];F=[A[2]for A in A]
	for G in B(S(D)-1,P(D)+2):
		for H in B(S(E)-1,P(E)+2):
			for I in B(S(F)-1,P(F)+2):C+=((G,H,I)in A)!=(DI(O,J,(G,H,I))<=1)
	return C
R=[0]*40
F=[0,0,0,0]
CODEB=0x600000000000
STOPA=0x5ffffffffff0
AI=31232<<32
class Fault(A):0
class Ar(A):0
def BO(v):v&=M;return v-(1<<64)if v>>63 else v
def l(v):v&=y;return v-(1<<32)if v>>31 else v
class Dk:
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
		if B is not G and A+n<=4096:return D7.unpack_from(B,A)[0]if n==8 else D8.unpack_from(B,A)[0]if n==4 else D9.unpack_from(B,A)[0]if n==2 else B[A]
		D=C.chk(a,n,0)
		if D:return D(a)
		if B is G and A+n<=4096:return 0
		return C.rd(a,4096-A)|C.rd(a+4096-A,n-4096+A)<<8*(4096-A)
	def wr(D,a,n,v):
		A=a&4095;B=D.pg.get(a>>12);v&=(1<<8*n)-1
		if B is not G and A+n<=4096:
			if n==8:D7.pack_into(B,A,v)
			elif n==4:D8.pack_into(B,A,v)
			elif n==2:D9.pack_into(B,A,v)
			else:B[A]=v
			return
		D.chk(a,n,1)
		while n:A=a&4095;C=S(n,4096-A);B=D.pg.setdefault(a>>12,CP(4096));B[A:A+C]=(v&(1<<8*C)-1).to_bytes(C,DZ);v>>=8*C;a+=C;n-=C
MEM=Dk()
EM=[]
E2={}
Dl={'||':lambda a,b:K(I(a or b)),'&&':lambda a,b:K(I(a and b)),'|':lambda a,b:a|b,'^':lambda a,b:a^b,'&':lambda a,b:a&b,'==':lambda a,b:K(a==b),'!=':lambda a,b:K(a!=b),'<':lambda a,b:K(a<b),'>':lambda a,b:K(a>b),'<=':lambda a,b:K(a<=b),'>=':lambda a,b:K(a>=b),'<<':lambda a,b:a<<b,'>>':lambda a,b:a>>b,'+':lambda a,b:a+b,'-':lambda a,b:a-b,'*':lambda a,b:a*b,'/':lambda a,b:a//b,'%':lambda a,b:a%b}
CF={'||':1,'&&':1,'==':2,'!=':2,'<':2,'>':2,'<=':2,'>=':2,'+':3,'-':3,'|':4,'&':4,'^':4,'*':5,'/':5,'%':5,'<<':5,'>>':5}
DK={}
def AA(e,sym):
	B=DK.get(e)
	if B is G:
		D=A2.findall('0x[0-9a-fA-F]+|\\d+|[A-Za-z_.$][\\w.$]*|<<|>>|<=|>=|==|!=|&&|\\|\\||[-+*/%&|^~!<>()]',e);A=[0]
		def F():
			B=D[A[0]];A[0]+=1
			if B=='(':C=E(0);A[0]+=1;return C
			if B in'-~!':C=F();return(lambda S:-C(S))if B=='-'else(lambda S:~C(S))if B=='~'else lambda S:K(not C(S))
			if B[0].isdigit():G=K(B,0);return lambda S:G
			return lambda S:S[B]
		def E(m):
			B=F()
			while A[0]<C(D)and D[A[0]]in CF and CF[D[A[0]]]>m:G=D[A[0]];A[0]+=1;H=E(CF[G]);B=(lambda a,b,g:lambda S:g(a(S),b(S)))(B,H,Dl[G])
			return B
		B=DK[e]=E(0)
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
def O(t,d=0):
	if t in(C5,C4):return 33 if d else 31
	return 32 if t in('sp','wsp')else K(t[1:])
AX={'eq':lambda:F[1],'ne':lambda:not F[1],'cs':lambda:F[2],'hs':lambda:F[2],'cc':lambda:not F[2],'lo':lambda:not F[2],'mi':lambda:F[0],'pl':lambda:not F[0],'vs':lambda:F[3],'vc':lambda:not F[3],'hi':lambda:F[2]and not F[1],'ls':lambda:not F[2]or F[1],'ge':lambda:F[0]==F[3],'lt':lambda:F[0]!=F[3],'gt':lambda:not F[1]and F[0]==F[3],'le':lambda:F[1]or F[0]!=F[3],'al':lambda:1}
CG={'eq':'ne','ne':'eq','cs':'cc','cc':'cs','hs':'lo','lo':'hs','mi':'pl','pl':'mi','hi':'ls','ls':'hi','ge':'lt','lt':'ge','gt':'le','le':'gt'}
DL='ldr x3, [x5]','ldr x3, [x5, x27]','ldr x3, [x5, x11]','ldr x3, [x5, x13]','ldr x3, [x5, x15]','ldr x3, [x5, x17]','ldr x3, [x5, x16]','ldr x3, [x5, x4]','ldr x3, [x5, x27, lsl #3]'
W={}
BP=[0]
def BQ(o,i,m):
	E=o[i]
	if E[0]==Y:
		F=K(E[1:],0)
		if i+1<C(o):F<<=K(o[i+1].split(Y)[1])
		F&=m;return lambda:F
	B=O(E)
	if i+1<C(o):
		D,A=(o[i+1].split()+['#0'])[:2];A=K(A[1:])
		if D==AU:return lambda:R[B]<<A&m
		if D==Al:return lambda:(R[B]&m)>>A
		if D==Ak:G=l if m==y else BO;return lambda:G(R[B])>>A&m
		if D==Aj:return lambda:l(R[B])<<A&m
		if D==BD:return lambda:(R[B]&y)<<A&m
	return lambda:R[B]&m
def As(o,k):
	D=o[k];A=O(D[1:].split(',')[0].split(']')[0].strip());B=[A.strip()for A in D[1:D.index(']')].split(',')]
	if C(o)>k+1:
		E=K(o[k+1][1:],0)
		def F():B=R[A];R[A]=B+E&M;return B
		return F
	if C(B)==1:return lambda:R[A]
	if B[1][0]==Y:
		E=K(B[1][1:],0)
		if D.endswith('!'):
			def F():B=R[A]+E&M;R[A]=B;return B
			return F
		return lambda:R[A]+E&M
	G=O(B[1]);H=K(B[2].split(Y)[1])if C(B)>2 and Y in B[2]else 0;I=B[2].split()[0]if C(B)>2 else AU
	if I==Aj:return lambda:R[A]+(l(R[G])<<H)&M
	if I==BD:return lambda:R[A]+((R[G]&y)<<H)&M
	return lambda:R[A]+(R[G]<<H)&M
def Dm(t,pc,A):
	n='ls64 align %x';h='ld64b';o='emit address a';p='orr';q='and';r='cmn';s='subs';v='adds';x='sub';V=pc;D,AC,A5=t.partition(' ');B=split(A5)
	if A.sink and t=='ldadd x1, x0, [x2]':
		def J():
			B=R[2]&M;C=B-A4
			if C<0 or C&7 or C>>3>=Q.PROD_MA_MR:raise Fault(o)
			DO[0]=B
			if BP[0]:A=W.get(B,MEM.rd(PTB,8));W[B]=A+R[1]&M;R[0]=A
			else:A=MEM.rd(PTB,8);MEM.wr(PTB,8,A+R[1]&M);R[0]=A
		return J
	if A.sink and t=='str x0, [x2]':
		def J():
			B=R[2]&M;A=B-A4
			if A<0 or A&7 or A>>3>=Q.PROD_MA_MR:raise Fault(o)
			if BP[0]:W[B]=R[0]&M
			else:MEM.wr(PTB,8,R[0]&M)
		return J
	if t in DL and A.sink:
		z=DL.index(t);A6=(Ax,27,11,13,15,17,16,4,27)[z];A7=3 if z==8 else 0
		def J(_rm=A6,_sh=A7):
			A=R[5]+(R[_rm]<<_sh if _rm is not Ax else 0)&M;B=A-U
			if B<0 or B&7 or B>>3>=Q.PROD_MB_MR:raise Fault('emit address b')
			EM.append((DO[0],A));R[3]=A
		return J
	if D in('b',Aw):
		def J():
			if D==Aw:R[30]=CODEB+4*(V+1)
			return A.pcof(B[0],V)
		return J
	if D[:2]=='b.':
		X=AX[D[2:]]
		def J():
			if X():return A.pcof(B[0],V)
		return J
	if D in(C0,'cbnz'):
		I=O(B[0]);E=y if B[0][0]=='w'else M;i=D==C0
		def J():
			if(R[I]&E==0)==i:return A.pcof(B[1],V)
		return J
	if D in(B_,BC):
		I=O(B[0]);S=K(B[1][1:],0);i=D==B_
		def J():
			if(not R[I]>>S&1)==i:return A.pcof(B[2],V)
		return J
	if D in('br',Bz,d):
		I=O(B[0])if B else 30
		def J():
			B=R[I]
			if D==Bz:R[30]=CODEB+4*(V+1)
			return A.ja(B)
		return J
	if D=='adr':
		H=O(B[0],1)
		def J():C=A.dadr(B[1]);R[H]=CODEB+4*A.pcof(B[1],V)if C is G else C
		return J
	if D=='nop':return lambda:G
	a=B[0][0]=='w'if B else 0;E=y if a else M;N=l if a else BO;S=32 if a else 64
	if D in('add',x,v,s,By,r):
		if D in(By,r):B=[C4 if a else C5]+B;D=s if D==By else v
		H=O(B[0],1);I=O(B[1]);P=BQ(B,2,E);A0=D[:3]==x
		if D[-1]!='s':
			if A0:
				def J():R[H]=R[I]-P()&E
			else:
				def J():R[H]=R[I]+P()&E
			return J
		def J():
			A=R[I]&E;B=P()
			if A0:C=A-B&E;F[2]=K(A>=B);F[3]=K(N(A)-N(B)!=N(C))
			else:C=A+B&E;F[2]=K(A+B>E);F[3]=K(N(A)+N(B)!=N(C))
			F[0]=C>>S-1;F[1]=K(C==0);R[H]=C
		return J
	if D in(q,p,'eor',Bx,'tst','bic'):
		if D=='tst':B=[C4 if a else C5]+B;D=Bx
		H=O(B[0],1);I=O(B[1]);P=BQ(B,2,E);A8=D==Bx
		def J():
			A=R[I]&E;B=P();C=(A&B if D[:3]==q else A|B if D==p else A^B if D=='eor'else A&~B)&E
			if A8:F[0]=C>>S-1;F[1]=K(C==0);F[2]=F[3]=0
			R[H]=C
		return J
	if D=='mov':
		H=O(B[0],1)
		if B[1][0]==Y:e=K(B[1][1:],0)&E;return lambda:R.__setitem__(H,e)
		I=O(B[1]);return lambda:R.__setitem__(H,R[I]&E)
	if D in(AU,Al,Ak,'ror')and B[2][0]==Y:
		H=O(B[0],1);I=O(B[1]);Z=K(B[2][1:],0)
		def J():A=R[I]&E;R[H]=A<<Z&E if D==AU else A>>Z if D==Al else N(A)>>Z&E if D==Ak else(A>>Z|A<<S-Z)&E
		return J
	if D in('ubfx','sbfx','bfi','bfxil','ubfiz',Aj,BD):
		H=O(B[0],1);I=O(B[1])
		if D in(Aj,BD):return lambda:R.__setitem__(H,(l(R[I])if D==Aj else R[I]&y)&M)
		c=K(B[2][1:]);j=K(B[3][1:]);b=(1<<j)-1
		def J():
			A=R[I]&E
			if D=='ubfx':R[H]=A>>c&b
			elif D=='sbfx':B=A>>c&b;R[H]=(B-(1<<j)if B>>j-1 else B)&E
			elif D=='bfi':R[H]=(R[H]&E&~(b<<c)|(A&b)<<c)&E
			elif D=='bfxil':R[H]=(R[H]&E&~b|A>>c&b)&E
			else:R[H]=(A&b)<<c&E
		return J
	if D in('mul','madd','msub','mneg','umulh','smulh','umull','smull'):
		H=O(B[0],1);I=O(B[1]);L=O(B[2]);Z=O(B[3])if C(B)>3 else 31
		def J():
			if D=='umulh':R[H]=(R[I]&M)*(R[L]&M)>>64
			elif D=='smulh':R[H]=BO(R[I])*BO(R[L])>>64&M
			elif D=='umull':R[H]=(R[I]&y)*(R[L]&y)&M
			elif D=='smull':R[H]=l(R[I])*l(R[L])&M
			elif D=='madd':R[H]=R[Z]+(R[I]&E)*(R[L]&E)&E
			elif D=='msub':R[H]=R[Z]-(R[I]&E)*(R[L]&E)&E
			elif D=='mul':R[H]=(R[I]&E)*(R[L]&E)&E
			else:R[H]=-(R[I]&E)*(R[L]&E)&E
		return J
	if D in('csel',BB,Bw,'cneg','cset','cinc'):
		H=O(B[0],1)
		if D=='cset':I=L=31;X=AX[CG[B[1]]];D=BB
		elif D=='cinc':I=L=O(B[1]);X=AX[CG[B[2]]];D=BB
		elif D=='cneg':I=L=O(B[1]);X=AX[CG[B[2]]];D=Bw
		else:I=O(B[1]);L=O(B[2]);X=AX[B[3]]
		def J():
			if X():R[H]=R[I]&E
			else:R[H]=(R[L]+1 if D==BB else-R[L]if D==Bw else R[L])&E
		return J
	if D in('sdiv','udiv'):
		H=O(B[0],1);I=O(B[1]);L=O(B[2])
		def J():
			C=R[I]&E;A=R[L]&E
			if D=='udiv':R[H]=C//A if A else 0
			else:F=N(C);B=N(A);R[H]=w(F)//w(B)*(1 if(F<0)==(B<0)else-1)&E if B else 0
		return J
	if D in(Bu,'mvn','orn','eon','negs'):
		H=O(B[0],1)
		if D in(Bu,'mvn'):P=BQ(B,1,E);return(lambda:R.__setitem__(H,-P()&E))if D==Bu else lambda:R.__setitem__(H,~P()&E)
		I=O(B[1]);P=BQ(B,2,E);return lambda:R.__setitem__(H,(R[I]&E|~P()&E if D=='orn'else R[I]&E^~P()&E)&E)
	if D in(AU,Al,Ak,'ror'):
		H=O(B[0],1);I=O(B[1]);L=O(B[2])
		def J():A=R[I]&E;B=R[L]&S-1;R[H]=A<<B&E if D==AU else A>>B if D==Al else N(A)>>B&E if D==Ak else(A>>B|A<<S-B)&E
		return J
	if D in('movz','movk'):
		H=O(B[0],1);e=K(B[1][1:],0);k=K(B[2].split(Y)[1])if C(B)>2 else 0
		if D=='movz':return lambda:R.__setitem__(H,e<<k&E)
		return lambda:R.__setitem__(H,R[H]&E&~(65535<<k)|e<<k)
	if D in('ccmp','ccmn'):
		I=O(B[0]);X=AX[B[3]];f=K(B[2][1:],0);A9=O(B[1])if B[1][0]!=Y else 0;AA=K(B[1][1:],0)&E if B[1][0]==Y else 0;AB=B[1][0]==Y
		def J():
			if X():
				A=R[I]&E;B=AA if AB else R[A9]&E
				if D=='ccmp':C=A-B&E;F[2]=K(A>=B);F[3]=K(N(A)-N(B)!=N(C))
				else:C=A+B&E;F[2]=K(A+B>E);F[3]=K(N(A)+N(B)!=N(C))
				F[0]=C>>S-1;F[1]=K(C==0)
			else:F[0]=f>>3&1;F[1]=f>>2&1;F[2]=f>>1&1;F[3]=f&1
		return J
	if D in('rbit','clz'):
		H=O(B[0],1);I=O(B[1])
		if D=='clz':return lambda:R.__setitem__(H,S-(R[I]&E).bit_length())
		return lambda:R.__setitem__(H,K(format(R[I]&E,'0%db'%S)[::-1],2))
	if D in('ldr','ldrh','ldrb','ldrsw','ldrsh','ldrsb','ldar','str','strh','strb'):
		I=4 if D=='ldrsw'else 2 if D[3:]in('h','sh')else 1 if D[3:]in('b','sb')else 4 if a else 8;H=O(B[0],D[0]=='l');T=As(B,1)
		if D[0]=='l':
			A1=D[3:5]=='sw'or D[3:5]=='sh'or D[3:5]=='sb'
			def J():
				A=MEM.rd(T(),I)
				if A1 and A>>8*I-1:A-=1<<8*I
				R[H]=A&E if not A1 else A&M
			return J
		def J():MEM.wr(T(),I,R[H])
		return J
	if D=='ldpsw':
		H=O(B[0],1);g=O(B[1],1);T=As(B,2)
		def J():A=T();B=l(MEM.rd(A,4))&M;C=l(MEM.rd(A+4,4))&M;R[H]=B;R[g]=C
		return J
	if D in(BA,'stp'):
		I=4 if a else 8;H=O(B[0],D==BA);g=O(B[1],D==BA);T=As(B,2)
		if D==BA:
			def J():A=T();B=MEM.rd(A,I);C=MEM.rd(A+I,I);R[H]=B;R[g]=C
			return J
		def J():A=T();MEM.wr(A,I,R[H]);MEM.wr(A+I,I,R[g])
		return J
	if D in(h,'st64b'):
		H=O(B[0],D==h);I=O(B[1][1:B[1].index(']')].strip())
		if H&1 or H>22 or H<=I<H+8:raise Fault('ls64 reg: '+t)
		if D==h:
			def J():
				A=R[I]&M
				if A&63:raise Fault(n%A)
				for B in BY(8):R[H+B]=MEM.rd(A+8*B,8)
			return J
		def J():
			A=R[I]&M
			if A&63:raise Fault(n%A)
			for B in BY(8):MEM.wr(A+8*B,8,R[H+B])
		return J
	if D in('ldadd',D4,'stadd'):
		if D=='ldadd':A2=O(B[0]);A3=O(B[1],1);T=As(B,2);m=8 if B[0][0]==u else 4
		else:A2=O(B[0]);A3=33;T=As(B,1);m=1 if D==D4 else 8 if B[0][0]==u else 4
		def J():A=T();B=MEM.rd(A,m);MEM.wr(A,m,B+R[A2]);R[A3]=B
		return J
	raise Fault('unsupported instruction: '+t)
Dn='b',Aw,'br',Bz,d,'adr',C0,'cbnz',B_,BC
DA='add sub adds subs cmp cmn ccmp ccmn rbit clz sdiv udiv neg mvn orn eon movz movk and orr eor ands tst bic mov lsl lsr asr ubfx sbfx bfi bfxil ubfiz sxtw uxtw mul madd msub mneg umulh smulh umull smull csel csinc csneg cneg cset cinc ldr ldrh ldrb ldrsw ldrsh ldrsb str strh strb ldp ldpsw stp ld64b st64b ldadd stadd staddb b bl br blr ret b.cond cbz cbnz tbz tbnz adr nop'.split()
DM={}
class AY:
	def __init__(A,text,ext=(),sink=0,over=G,lazy=('RTOWER',),dl=('CHAFL',)):
		A.mac={};A.sym={};A.code=[];A.txt=[];A.sg=[];A.hits=[];A.lab={};A.alt=0;A.cs=G;A.ext=X(ext);A.nl={};A.dc={};A.cls={};A.sink=sink;A.over=over or{};A.lazy=lazy;A.dl=dl;A.lz={};A.lw=[];A.by=[];A.lp={};A.bp={};A.sc=0;A.nm={};A.nn={};A.labs=[];A.ct={};A.dq=[];A.used=X();A.mm={};A.fx=0;A.da={};A.pd=G;B=[]
		for D in text.split(CS)[0].split(B9):
			C=D.strip()
			if C[:6]==B8:B.append('@seg '+C.split()[1]);continue
			if C[:6]==B7:B.append('@end');continue
			E=D.split(Ai,1)[0].strip()
			if E:B.append(E)
		F=A.parse(B);A.sig=hash((repr(a(A.mac.items())),AV(A for A in B if A[0]=='.')));A.ex(F,{})
	def parse(K,L):
		Q='.irp';M='=';F=[];B=0
		while B<C(L):
			N=L[B];B+=1;E=N.split(G,1)[0];H=N[C(E):].strip()
			if E in(Bt,Bs,Q):
				I=B;A=0
				while 1:
					D=L[I].split(G,1)[0]
					if D in(Bt,Bs,Q,'.irpc'):A+=1
					elif D in('.endm','.endr'):
						if A==0:break
						A-=1
					I+=1
				O=K.parse(L[B:I]);B=I+1
				if E==Bt:R=split(H.replace(' ',',',1));K.mac[R[0]]=[(A.split(M)[0].split(':')[0],A.split(M)[1]if M in A else G,A.endswith(':vararg'))for A in R[1:]],O
				elif E==Bs:F.append(('r',H,O))
				else:S=split(H);F.append(('i',S[0],S[1:],O))
			elif E in(Ah,Br,D3):
				J=[(E,H,[])];A=0
				while 1:
					P=L[B];B+=1;D=P.split(G,1)[0]
					if D in(Ah,Br,D3):A+=1
					elif D=='.endif':
						if A==0:break
						A-=1
					elif A==0 and D=='.elseif':J.append((Ah,P[7:].strip(),[]));continue
					elif A==0 and D=='.else':J.append((Ah,'1',[]));continue
					J[-1][2].append(P)
				F.append(('c',[(A,B,K.parse(C))for(A,B,C)in J]))
			else:F.append(('l',N))
		return F
	def sub(A,l,env):
		if'\\'not in l:return l
		return A2.sub('\\\\(\\w+)(\\\\\\(\\))?',lambda m:T(env.get(m.group(1),m.group(0))),l)
	def pure(A,d):
		D=A.nm.get(d)
		if D is G:A.nm[d]=0;B=A.mac[d][1];D=A.nm[d]=2 if C(B)==1 and B[0][0]=='l'and A2.fullmatch('[\\w.$\\\\()]+:',B[0][1])else K(any(A.need(B)for B in B))
		return D
	def need(A,n):
		B=A.nn.get(id(n))
		if B is G:
			C=n[0]
			if C=='l':D=n[1].split(G,1)[0];B=D in A.mac and A.pure(D)>0
			elif C=='c':B=any(A.need(D)for(B,B,C)in n[1]for D in C)
			else:B=any(A.need(B)for B in n[2 if C=='r'else 3])
			A.nn[id(n)]=B
		return B
	def ex(A,N,e):
		for C in N:
			F=C[0]
			if F=='l':A.line(C[1],e)
			elif A.sc and not A.need(C):continue
			elif F=='c':
				for(G,D,I)in C[1]:
					D=A.sub(D,e)
					if AA(D,A.sym)if G==Ah else(D in A.sym or D in A.lab)==(G==Br):A.ex(I,e);break
			elif F=='r':
				for K in B(AA(A.sub(C[1],e),A.sym)):A.ex(C[2],e)
			else:
				for J in C[2]:H=E(e);H[C[1]]=J;A.ex(C[3],H)
	def line(A,l,e):
		H='.byte';I='.long'
		if'\\'in l:l=A.sub(l,e)
		J=A.cls.get(l)
		if J:
			if not A.sc:A.addn(J)
			return
		if l[0]=='@':
			if not A.sc:A.cs=l.split()[1]if l[1]=='s'else G
			return
		B=l.split(G,1)[0];D=l[C(B):].strip()
		if B=='.error':raise D5('assembler .error: '+D)
		if B in('.set','.equ'):E,L=split(D);A.sym[E]=A.over[E]if E in A.over else AA(L,A.sym);A.fx+=1;return
		if B=='.altmacro':A.alt=1;return
		if B=='.noaltmacro':A.alt=0;return
		if B in(I,H)and A.pd and not A.sc:A.da[A.pd]=C(A.lw),C(A.by),C(A.dq);A.pd=G
		if B==I:
			if not A.sc:K=Da.fullmatch(D);A.lw.append(K.groups()if K else AA(D,A.sym));A.fx+=1
			return
		if B==H:
			if not A.sc:A.by+=[AA(B,A.sym)for B in split(D)];A.fx+=1
			return
		if B[0]=='.'and B[-1]!=':'and not Db.match(l):return
		F=Dc.match(l)
		if F:
			if not A.sc:A.defl(F.group(1))
			l=F.group(2)
			if not l:return
			B=l.split(G,1)[0];D=l[C(B):].strip()
		if B in A.mac:A.call(B,D)
		elif not A.sc:A.add(l)
	def call(A,d,a):
		P,H=A.mac[d];J=split(a);B={}
		for(D,(K,Q,R))in h(P):
			if R:B[K]=','.join(J[D:]);break
			F=J[D]if D<C(J)else Q
			if F and F[0]=='%'and A.alt:F=T(AA(F[1:],A.sym))
			B[K]=F
		if A.sc:
			L=A.pure(d)
			if L==2:A.labs.append(A.sub(H[0][1],B)[:-1])
			elif L:A.ex(H,B)
			return
		if d in A.dl:
			if A.pd:A.da[A.pd]=C(A.lw),C(A.by),C(A.dq);A.pd=G
			A.dq.append((d,AV(B.values()),A.alt));return
		if d in A.lazy:
			M=E(A.sym);D=A.sig,d,AV(B.items());I=DM.get(D)
			if I is G:
				A.sc=1;A.labs=[]
				try:A.ex(H,B)
				finally:A.sc=0;A.sym=E(M)
				I=DM[D]=A.labs
			S=[d,B,M,I,A.alt]
			for F in I:A.lz[F]=S
			return
		D=d,AV(B.values())
		if A.sc:A.ex(H,B);return
		N=A.mm.get(D)
		if N is not G:
			for O in N:A.addn((O,O.split(G,1)[0],A8))
			return
		U=A.fx;V=C(A.code);A.ex(H,B)
		if A.fx==U:A.mm[D]=A.txt[V:]
	def defl(A,n):
		A.fx+=1;A.pd=n
		if n.isdigit():A.nl.setdefault(K(n),[]).append(C(A.code))
		else:A.lab[n]=C(A.code);A.lp[n]=C(A.lw);A.bp[n]=C(A.by)
	def add(B,l):A=Dd.sub(', ',De.sub(' ',l));C=B.cls[l]=A,A.split()[0],'#'in A and any(not Df.fullmatch(A.strip())for A in Dh.findall(A));B.addn(C)
	def addn(A,c):
		B,D,E=c
		if E and'#'in B:B=Dg.sub(lambda m:Y+T(AA(m.group(1).strip(),A.sym)),B)
		if B not in A.dc or D in Dn or D[:2]=='b.':A.dc[B]=Dm(B,C(A.code),A)
		A.code.append(A.dc[B]);A.txt.append(B);A.sg.append(A.cs);A.hits.append(0);A.pd=G
	def unit(A,n):
		B,D,F,H,I=A.lz[n]
		for J in H:A.lz.pop(J,G)
		K,L,M=A.cs,A.sym,A.alt;A.cs='chain';A.alt=I;A.sym=E(F);A.sym['_gid']=C(A.code)
		try:A.ex(A.mac[B][1],D)
		finally:A.cs,A.sym,A.alt=K,L,M
	def pcof(A,n,at=G):
		if n in A.lab:return A.lab[n]
		B=A2.fullmatch('(\\d+)([bf])',n)
		if B:D=A.nl[K(B.group(1))];return P(A for A in D if A<=at)if B.group(2)=='b'else S(A for A in D if A>at)
		if n in A.lz:A.unit(n);return A.lab[n]
		if n in A.ext:A.lab[n]=C(A.code);A.code.append(lambda:(A for A in()).throw(Ar(n)));A.txt.append('@halt '+n);A.sg.append(G);A.hits.append(0);return A.lab[n]
		raise Fault('undefined label '+n)
	def ja(B,a):
		if a==STOPA:raise Ar(d)
		A=a-CODEB
		if A<0 or A&3 or A>>2>=C(B.code):raise Fault('branch to non-code %x'%a)
		return A>>2
	def dadr(B,l):A=B.da.get(l);return G if A is G else AI+4*(A[0]+7*B.sym[z]*A[2])+A[1]
	def cte(A,f,ell,fam,n):
		B=f,ell,fam,n
		if B not in A.ct:
			F=BK(A for A in A.mac[Ct][1]if A[0]=='r');H=A.lw;A.lw=[];I=E(A.sym);J=A.alt;A.alt=A.dq[0][2];A.sym['_n']=n
			try:A.ex(F[2],E(f=T(f),ell=T(ell),fam=T(fam)))
			finally:D=A.lw;A.lw=H;A.sym=I;A.alt=J
			assert C(D)==1;A.ct[B]=D[0][0]if D[0]else G
		return A.ct[B]
	def run(D,start,stops=(),mx=4*10**6,hooks=G):
		I=stops;E=D.pcof(start);C=D.code;J=D.hits;H=[]
		for F in I:A=D.pcof(F);H.append((A,C[A]));C[A]=lambda n=F:(A for A in()).throw(Ar(n))
		for(F,N)in(hooks or{}).items():A=D.pcof(F);K=C[A];H.append((A,K));C[A]=lambda fn=N,o=K:(fn(),o())[1]
		try:
			try:
				for P in B(mx):J[E]+=1;L=C[E]();E=E+1 if L is G else L
			except Ar as M:
				if T(M)in I:J[E]-=1
				return T(M)
			raise Fault('step limit')
		finally:
			for(A,O)in H:C[A]=O
	def counts(C):
		A={}
		for(B,D)in zip(C.sg,C.hits):
			if D and B:A[B]=A.get(B,0)+D
		return A
	def clear(A):A.use();A.hits=[0]*C(A.hits)
	def use(A):A.used|={A.split()[0]for(A,B)in zip(A.txt,A.hits)if B and A[0]!='@'}
SPB=1048576
At=SPB+512
PTB=10485760
EBB=11534336
AZ=28672<<32
ORBA=65536
GCA=69632
CH=536870912
DS=131072
DN=73728
BL=73984
Aa=74240
DIRB,AJ,Ab,AK,g,AM,A1,BR=1<<44,2<<44,3<<44,4<<44,5<<44,30720<<32,31744<<32,32256<<32
A4=1<<60
U=1<<62
DO=[0]
AN=26624<<32,27136<<32
BS=1
Au={}
def pt_kv(A):B=A.sym;C=E(K=B[Bq],OFF=B[D0],NMAXPOS=B[z],NULLSLOT=B[Bp],LASTADD=B[AT],SLOTN=B['SLOTN'],SPANK=B[AS],REGBYTES=B[B6]);C.update(Au);return C
def pt_pieces(rows,kv):
	C=[];D=kv[z]-1
	for(E,A,B)in rows:
		if B-A<=D:C.append((E,A,B))
		else:
			while A<=B:F=B if B<A+D else A+D;C.append((E,A,F));A=F+1
	return C
def DP(O,rows,kv):
	A=kv;F,G=A['K'],A[B5];H=pt_pieces(rows,A);I=[]
	for(J,(D,B,K))in h(H):
		E=B+G
		if not 0<=E<=F-3:E=G+B%3
		I+=[D*O[p][1]+B*O[p][0]&M,D*O[t][1]+B*O[t][0]&M,E+F*(K-B+(A[AT]if J==C(H)-1 else 0))+A[AS]*(D%3)]
	return I
def BT(A,fl,b,ph,sl,la,mut=0):
	C=fl,b,ph,sl,la,mut;D=A.__dict__.setdefault('pc',{})
	if C in D:return D[C]
	F=A.sym[z];E=(b>>ph|b<<3-ph)&7;J=A.lw[A.lp[Bo]+la][0]
	if mut==1:E=0
	G=A.by[A.bp[C_]+E];I=H((~E&7)>>A%3&1 for A in B(sl+1))if sl<F else 0;D[C]=J if sl>=F or G==255 or not I else A.cte(fl,la,G,I);return D[C]
def pt_mem(O,A,fl=8,tmut=0):
	F=fl;D=pt_kv(A);J=A.sym;K=Q._add_st_f3;N=O[r];H=[Ab+8];E=O['c5'];E.clear();I,P,L,S=J[A0],J[B4],J[A5],J[AE];R,V,T,W=D[B6],D[AS],D['K'],D[AT];MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(Ab,Ab+(1<<36));MEM.add(PTB,PTB+4096);MEM.add(EBB,EBB+(1<<24));MEM.add(BR,BR+64);MEM.wr(BR+16,8,T*(D[Bp]+D[AT]))
	def X(ws):
		A=H[0]
		for(B,D)in h(ws):MEM.wr(A+8*B,8,D)
		H[0]+=8*C(ws);return A
	def U(s,n):
		A=0
		for C in B(n):A=K(A,s)
		return A
	def Y(u,c):A=[O[BH][K(u,U(N[1],(c+A)%3))]for A in B(3)];return A[0]*64+A[1]*8+A[2]
	def Z(a):
		A=a-DIRB>>3;B='d',A
		if B not in E:F=A&(1<<I)-1;G=A>>I&(1<<P)-1;H=A>>I+P;C=pt_rows(O,H,F,G);E[B]=X(DP(O,C,D))if C else BR
		return E[B]
	def a(a):
		D=a-AJ>>3;F='e',D
		if F not in E:
			J,K=D>>L,D&(1<<L)-1;B=pt_e3(O,K,J)if K<1<<L and J<=1<<S else G;A=H[0]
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
		C,D=b(A-1,3);return AN[F-8]+Y(B,C)*R+8*D
	def d(a):
		C,D=b(a-AN[F-8],R);B,E=b(D>>3,V)
		if B>2:raise Fault('tb index')
		G,H=b(E,T);I,J=b(G,W);return CODEB+4*A.pcof(BT(A,F,C>>3*(2-B)&7,H%3,J,I,tmut))
	def e(a):A,B=b(a-AM>>3,729);return g+80*K(B,U(N[2],A))
	def f(a):A=a-AK>>1;B=(A+2048)//4096;C=A-4096*B;return 8+8*(3*(C%3)+B%3)
	MEM.add(DIRB,DIRB+(8<<2*I+P),Z);MEM.add(AJ,AJ+(8<<L+S+1),a);MEM.add(AN[F-8],AN[F-8]+512*R,d);MEM.add(g,g+58320,c);MEM.add(AM,AM+17496,e);MEM.add(A1-(1<<20),A1+(1<<20),lambda a:(a-A1>>1)%3*729);MEM.add(AK-(1<<28),AK+(1<<28),f)
def CI(O,S,p0=EBB):C='FR_L3PIN';D='FR_S3';E='FR_S2';F='FR_S1';G='FR_MU';H,B,A=O[c],O[p],O[t];return[(S[G],H[2][1]),(S[G]+8,H[2][0]),(S['FR_S0_0'],7*A[0]),(S[CW],B[1]),(S[CW]+8,A[1]),(S['FR_MB'],AK),(S[Cz],B[2]),(S[Cz]+8,A[2]),(S['FR_M3X'],A1),(S['FR_S0_1'],2*A[0]),(S[F],3*B[0]),(S[F]+8,3*A[0]),(S[E],9*A[0]),(S[E]+8,4*A[0]),(S[D],6*A[0]),(S[D]+8,5*A[0]),(S['FR_E3'],AJ),(S['FR_P2'],AM),(S[C],AZ),(S[C]+8,PTB)]
def DB(O,x):
	A=0
	for C in B(3,12):
		for D in B(x[C]%3):A=Q._add_st_f3(A,O[r][C])
	return A
def pt_pk(O,base,x2,x1,x0):C=O['B'];A=[base[A]+x2*C[2][A]+x1*C[1][A]+x0*C[0][A]for A in B(12)];return G if Q._bad_f3(A)else(A4+8*Q._mr_pack_a(A[:6])&M,U+8*Q._mr_pack_b(A[6:])&M)
def Do(O,nd,kv,fl,p0=EBB):
	b=nd[u];N=[H(b[A]*O['B'][A][C]for A in B(3,12))for C in B(12)];G={};Q=I=J=R=K=0;S=pt_cands(O,nd);D=p0;T=[]
	for(U,g,V,W,c)in S:
		X=pt_pieces(c,kv);Q+=P(1,C(X))
		for(Y,Z,d)in X:
			A=0;E=0
			for a in B(3):
				if pt_pk(O,N,U,W+Y,V+Z+a)is Ax:E|=1<<a
			e=9 if E==0 else 3 if bin(E).count('1')==2 else 6
			for f in B(Z,d+1):
				L=pt_pk(O,N,U,W+Y,V+f)
				if L:
					G[L]=G.get(L,0)+1;A+=1;M=D;D+=8
					if fl==9 and M>>15&1:J+=1;T.append(M-32768+8);D=M-32768+64
			if A:
				F=(A-1)//e
				if E&1==0:I+=(5 if fl==9 else 4)*A-1+F;K+=F-1
				else:I+=(5 if fl==9 else 4)*A+2*F;K+=2*F
				R+=1
	return G,C(S),Q,I+15*J,J,D,T,R,K
def Dp(O,A,nd,fl=8,p0=EBB):
	j='ball';k='L3_D3';l='L3_AB';K=nd;A0=pt_kv(A);U=K[u];A1,b,d=O[c],O[p],O[t];S=A.sym
	for A2 in[A for A in MEM.pg if A<<12<Ab]:del MEM.pg[A2]
	for A3 in B(C(R)):R[A3]=0
	EM.clear();A.clear();F=lambda a,v:MEM.wr(a,8,v&M);F(At+S[l],O['A0']+H(U[A]*b[A]for A in B(4,12)));F(At+S[l]+8,O['B0']+H(U[A]*d[A]for A in B(4,12)));F(At+S[k],b[3]);F(At+S[k]+8,d[3])
	for(A5,A6)in CI(O,S,p0):F(SPB+A5,A6)
	F(SPB+480,19088743);F(EBB,A4);F(SPB+2048,0);F(EBB+24,SPB+2048);F(SPB+2880,SPB+4096);F(SPB+2888,SPB+6144);F(SPB+2896,SPB+4096+1600)
	for _ri in B(200):F(SPB+4096+8*_ri,EBB+65536*(1+_ri))
	MEM.wr(SPB+S[Bn],2,DB(O,U));F(PTB,p0);R[17]=PTB;R[26]=b[0];R[27]=d[0];R[28]=DIRB;R[29]=A1[1][0]&M;R[0]=U[3]&M;R[2]=K[BJ]&M;R[6]=K['rem3'];R[7]=K['c1b']&M;R[4]=K['c0b']&M;R[30]=At;R[32]=SPB;W,D,L,V,m,A7,A9,AA,n=Do(O,K,A0,fl,p0)
	try:Y=A.run('pt_handoff3',mx=3*(40+31*D+6*L+V+24*m)+2000);o=''
	except Fault as AB:Y=B3;o=T(AB)
	P={}
	for q in EM:P[q]=P.get(q,0)+1
	Z=A.hits;e=A.txt;f=H(B for(A,B,g_)in zip(e,Z,A.sg)if A[0]!='@'and g_!='lat_sync_apply');r=Z[A.lab[Cy]]-1;s=H(B for(A,B)in zip(e,Z)if A=='br x8');J=Dq(A);a=A.counts();v=a.get('chain',0)+a.get(Cx,0)+a.get(AR,0)+a.get('pt_flush_sync',0);g=Q.HT_NEW;h=w=0
	if Y!=B3 and K.get(j)is not G:AD=[H(U[A]*O['B'][A][C]for A in B(3,12))for C in B(12)];x={AE for A in K[j]if(AE:=pt_pk(O,AD,A[0],A[1],A[2]))};h=C(x-X(P));w=C(X(P)-x)
	AF=C(EM);AH=v-J[AL]*(L-D)-J[Bm]*D;y=H(B for(A,B)in zip(e,Z)if A=='sub x3, x0, #8, lsl #12');z=AH==(5 if fl==9 else 4)*AF+n+15*y
	try:
		_hd=MEM.rd(SPB+2048,8);_lc=0;_okl=True
		while _hd:
			if MEM.rd(_hd,8)!=4089 or MEM.rd(_hd+8,8)!=19088743:_okl=False
			_hd=MEM.rd(_hd+24,8);_lc+=1
			if _lc>200:_okl=False;break
		i=MEM.rd(PTB,8)==EBB+65536*y+(A7-EBB)and _okl and _lc==y and a.get('lat_sync_apply',0)==20*y and MEM.rd(SPB+2880,8)==SPB+4096+8*y and MEM.rd(SPB+2888,8)==SPB+6144+8*y
	except Fault:i=A8
	AI=Y==AG and P==W and h==0 and i and z and y==m and r==D and s==L and f==J['pre']+(J[Bv]+J[AL])*D+J[AL]*(L-D)+J[Bm]*D+V and v==V+J[AL]*(L-D)+J[Bm]*D and f==g[AC]-BS+g[AQ]*D+g[AP]*L+V;return E(ok=I(AI),end=Y,fault=o,leaves=C(EM),want=H(W.values()),cands=D,rows=L,E=V,flushes=m,rows_emitting=AA,rows_skip=n,ident=I(z),dyn=f,c_run=r,R_run=s,ball_missing=h,state_ok=I(i),extras=w,mismatch=0 if P==W else C(X(P.items())^X(W.items())))
def Dq(A):
	if hasattr(A,'sh'):return A.sh
	B=lambda g:H(1 for A in A.sg if A==g);D=A.lab[Cy];C=D
	while not A.txt[C].startswith(BC):C+=1
	A.sh=E(hand=B(Cw)+B(Cv)+B(Cu),sent=C-D+1,exit=B(Bl),node=B(Ag),row=B(Af),last=B(AR));A.sh['pre']=A.sh[Bk]+A.sh['sent']+A.sh['exit'];return A.sh
def Z(O,A,nodes,fl=8,tmut=0,p0=EBB,keep=0,stop=0):
	pt_mem(O,A,fl,tmut);B=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,E=0,dyn=0,faults=0,bad=0,flushes=0,ball_missing=0,rows_emitting=0,rows_skip=0,flavour=fl)
	for G in nodes:
		C=Dp(O,A,G,fl,p0);B[v]+=1;B[D]+=C[D];B[e]+=not C[D];B['faults']+=C['end']==B3
		for F in(CB,s,x,j,Bj,B1,'ball_missing',D6,Bi):B[F]+=C[F]
		if not C[D]and Cs not in B:B[Cs]=C
		if keep:B.setdefault('runs',[]).append(C)
		if stop and not C[D]:break
	A.use();B[D]=B[e]==0 and B[v]>0;return B
DQ,DR,DT,m,STKB=1879048192,1895825408,1912602624,1929379840,1946157056
def DF(O,u,c):
	D=Q._add_st_f3;E=O[r];A=[]
	for F in B(3):
		C=0
		for G in B((c+F)%3):C=D(C,E[1])
		A.append(O[BH][D(u,C)])
	return A[0]*64+A[1]*8+A[2]
def pt_bmem(O,A,fl=8,cell=(0,1),bins=(0,1),add=0):
	B=A.sym;F,G,H,I=B[A0],B[B4],B[A5],B[AE]
	if not add:MEM.reg=[];MEM.pg={}
	for(E,C)in((ORBA,16384),(STKB,8192),(CH,B['S_SIZE']+8192),(Ab,1<<36),(DIRB,8<<2*F+G),(AJ,8<<H+I+1),(g,58320),(AM,17496),(A1-(1<<20),2<<20),(DQ,65536),(DR,1<<19),(DT,4096),(m,4194304)):MEM.add(E,E+C)
	MEM.add(AZ,AZ+(8<<40),lambda a:DH((a-AZ>>3)+1));J=lambda n,v:MEM.wr(ORBA+B[n],8,v&M)
	for(C,D)in((Bh,O[A6][1]),('O_EK1',O[B0][1]),('O_GW0',O[BI][0]),('O_MU10',O[c][1][0]),('O_K0',O[A6][0]),('O_DA1',O[p][1]),('O_DB1',O[t][1]),('O_LUT',AZ),('O_DA0',O[p][0]),('O_DB0',O[t][0]),('O_MU21',O[c][2][1]),('O_MU20',O[c][2][0]),('O_DA2',O[p][2]),('O_DB2',O[t][2]),('O_K2',O[A6][2]),('O_EK2',O[B0][2]),('O_AE0',O[r][0]),('O_AE1',O[r][1]),('O_AE2',O[r][2]),('O_FLAV',fl-8),('O_A0',O['A0']),('O_B0',O['B0']),('O_PTRS',PTB),('O_PTR0',EBB),('O_DIR',DIRB),('O_E3',AJ),('O_ARENA',Ab),('O_REC',g),('O_P2',AM),('O_EMPTY',Aa),('O_EMPTY3',BL),('O_SCR',CH),('O_GLB',GCA),('O_SENT',DN),('O_CELL0',cell[0]),('O_CELL1',cell[1]),('O_BIN0',bins[0]),('O_BIN1',bins[1])):J(C,D)
	for(C,D)in(('G_M3X',A1),('G_MB',AK),('G_TB8',AN[0]),('G_TB9',AN[1]),('G_LANE',DQ),('G_SOFL',DR),('G_BAD',DT),(C1,m)):MEM.wr(GCA+B[C],8,D)
def AO(A,lab,x0=0,x1=0,stops=(),hooks=G):
	for D in B(C(R)):R[D]=0
	R[28]=ORBA;R[30]=STOPA;R[32]=STKB+4096;R[0]=x0;R[1]=x1;return A.run(lab,stops=stops,hooks=hooks)
def Dr(kv,p):
	A=[]
	for C in B(1200):
		A+=[MEM.rd(p,8),MEM.rd(p+8,8),MEM.rd(p+16,8)];p+=24
		if A[-1]%kv[AS]//kv['K']>=kv[AT]:return A
def pt_pair_cost(O,A,f1,bp):
	J=pt_kv(A);c=A.sym;F=1<<c[A0];d=c[Ao];G=pt_geo(O,f1,bp);U=H(1 for(A,B,B)in G if A<=0);e=C(G)-U;K=C(G);I=E(pair_init=38,gen_neg=29*U+U//3+7,gn_to_gp=22,gen_pos=29*e+e//3+7)
	if not G:I.update(pair_post=14,pair_empty=9+10*(F//32)+2);return I
	u=not(S(B for(A,B,A)in G)>>32>=-J[B5]and P(B for(A,A,B)in G)>>32<=J['K']-4-J[B5]);V={0};f=g=0;W={};X={};M={}
	for(A2,v,w)in G:
		i=v>>d&F-1
		if i:
			D=F-i;V.add(D);f+=1;W[D]=W.get(D,0)+1
			if D not in M:M[D]=1
		j=w>>d&F-1
		if j:
			D=F-j;V.add(D);g+=1;X[D]=X.get(D,0)+1
			if D not in M:M[D]=0
	B=a(V);x=C({A>>4 for A in B if A});y=C({A>>4 for A in B if A and A>>3&1==1});I.update(pair_post=19,bp_scan=5*(F//16)+5*x+y+7*(C(B)-1),pair_arr_init=10)
	if u:
		k=l=m=n=0
		for(L,o)in h(B):
			N=(B[L+1]if L+1<C(B)else F)-o;Y=pt_rows(O,f1,o,bp);p=pt_pieces(Y,J);z=C(Y);k+=8+(N&1)+2+(3*(N>>1)if N>>1 else 0)+2;l+=2;Z={}
			for(q,A3,A4)in p:Z[q]=Z.get(q,0)+1
			m+=H(11+17*A for A in Z.values())+11*(K-z)+6*H(1 for(B,A,C)in p if not 0<=A+J[B5]<=J['K']-3);n+=7 if Y else 4
		I.update(pair_arr=k+3,rows_fast=l,rows_slow=m,rows_post=n);return I
	b=C(pt_rows(O,f1,0,bp));A1=20+21*K+6*f+7*g+3*b+(K-b)+(20 if b else 15);r=lambda K:3+(10*(K>>4)if K>>4 else 0)+4+(K>>1&7)+1+(1 if K&1 else 0)+2;Q=r(B[1]if C(B)>1 else F);s=24*K+63>>6;t=s-1>>4
	for L in BY(1,C(B)):
		R=B[L];N=(B[L+1]if L+1<C(B)else F)-R;Q+=4+19*W.get(R,0)+15*X.get(R,0)+M[R];T=C(pt_rows(O,f1,R,bp))
		if T==K:Q+=4*s+(2*t+8 if t else 3)
		else:Q+=8+9*T+5*(K-T)+5+(6 if T else 2)
		Q+=r(N)
	I.update(pair_inc_init=A1,pair_inc_bp=Q+3);return I
def BU(O,A,keys,fl=8,stop=0):
	P=A.sym;I=pt_kv(A);L=P[A0];U=P[B4];pt_bmem(O,A,fl);C=E(cases=0,bad=0,arrays=0,instr=0,count_dev=0,slow_pairs=0,empty_pairs=0)
	if AO(A,Cr)!=d:C[e]+=1
	if[MEM.rd(Aa,8),MEM.rd(Aa+8,8),MEM.rd(Aa+16,8)]!=[0,0,I['K']*(I[Bp]+I[AT])]or MEM.rd(BL,8)!=0 or MEM.rd(BL+8,4)!=1<<31 or MEM.rd(DN,4)!=1<<31:C[e]+=1;C['empty_init_bad']=1
	for(F,G)in keys:
		A.clear();V=AO(A,'pt_pair',F,G);J=A.counts();C[C2]+=1;K=V==d;C['instr']+=H(J.values())
		try:
			for Q in B(1<<L):
				R=pt_rows(O,G,Q,F);M=MEM.rd(DIRB+8*(G<<L+U|F<<L|Q),8);W=DP(O,R,I);C['arrays']+=1;K&=M==Aa if not R else M!=Aa and Dr(I,M)==W
				if stop and not K:break
			N=pt_pair_cost(O,A,G,F);S={A:(J.get(A,0),N.get(A,0))for A in X(J)|X(N)if J.get(A,0)!=N.get(A,0)}
			if S:C[Am]+=1;C.setdefault(Cq,(F,G,S))
			C['empty_pairs']+=not pt_geo(O,G,F);C[Cp]+=J.get('rows_slow',0)>0
		except Fault as Y:K=A8;C[B3]=T(Y)
		C[e]+=not K
		if stop and(not K or C[Am]):break
	A.use();C[D]=C[e]==0 and C[Am]==0 and C[C2]>0;return C
def CJ(O,A,cells,bins,fl=8):
	j='e3_build_last';V='e3_build_empty';W='e3_build_grow';k='cells';N=bins;U=A.sym;o=U[A0];Y=U[AE];J=E(cells=0,bad=0,lists=0,empty=0,instr=0,count_dev=0);p=(1<<Y)+1;N=a(X(N)|{0,p-1});u=pt_kv(A)
	for P in cells:
		pt_bmem(O,A,fl,cell=(P,P+1));AO(A,Cr);q=iter(N[1:]);v=[0]
		def r():
			A=BK(q,G)
			if A is not G:R[7]+=(8<<U[A5])*(A-1-R[9]);R[9]=A-1
		A.clear();s=AO(A,'pt_e3_build',hooks={'.Le3_nx':r});Z=A.counts();J[k]+=1;b=s==d;J['instr']+=H(Z.values());Q=0;L=pt_e3(O,P,1<<Y);l=C(L[1])if L else 0;c=max(0,min(0,L[0]+l-1)-L[0]+1)if L and L[0]<=0 else 0;m=l-c;F=E(e3_build_cell=23,e3_cell=20,e3_cell_neg=28*c+(9 if c<121 else 2),e3_cell_mid=5,e3_cell_pos=28*m+(9 if m<120 else 2),e3_cell_end=4,e3_build_bin=0,e3_build_cand=0,e3_build_grow=0,e3_build_last=0,e3_build_empty=0,e3_build_next=4*C(N)+10)
		for(t,f)in CO(N):
			S=pt_e3(O,P,f);K=C(S[1])if S else 0;g=MEM.rd(AJ+8*(f<<U[A5]|P),8);J['lists']+=1
			if not S:b&=g==BL;J['empty']+=1
			else:b&=MEM.rd(g,8)==S[0]&M and[MEM.rd(g+8+4*A,4)for A in B(K+1)]==[A<<o for A in S[1]]+[1<<31]
			if f==1<<Y:
				F[Ay]+=2;F[W]+=2;T=K-Q
				if K:F[j]+=25+5*T+9*K
				else:F[j]+=10+5*T;F[V]+=2
			else:
				F[Ay]+=2
				if t==0 or K>Q:
					T=K-Q
					if K:F[W]+=29+5*T
					else:F[W]+=19+5*T;F[V]+=2;Q=K;continue
				if not K:F[Ay]+=1;F[V]+=2
				else:n,h=BZ(K,8);F[Ay]+=10+(1 if n else 0);F['e3_build_cand']+=10*n+1+(4 if h&4 else 0)+1+(3 if h&2 else 0)+1+(5 if h&1 else 1)
			Q=K
		i={A:(Z.get(A,0),B)for(A,B)in F.items()if Z.get(A,0)!=B};J[Am]+=I(i)
		if i:J.setdefault(Cq,i)
		J[e]+=not b
	A.use();J[D]=J[e]==0 and J[Am]==0 and J[k]>0;return J
def CK(O,A,fl=8,only=3):
	M=A.sym;G=Q._add_st_f3;P=O[r];pt_bmem(O,A,fl);A.clear();S=E(bad=0)
	for X in B(C(R)):R[X]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;D=A.run('pt_wheel_static')==d
	for Y in('pt_bms_build','pt_rec_build','pt_p2_build'):D&=AO(A,Y)==d
	D&=N(MEM.rd(CH+M['S_BMS']+A,1)==O[BH][A]for A in B(729));J=[]
	for F in B(729 if only&1 else 0):
		T=[MEM.rd(g+80*F+8*A,8)for A in B(10)];J.append(T[0]==g+80*G(F,P[2]))
		for U in B(3):J+=[T[1+3*U+A]==AN[fl-8]+DF(O,F,U)*M[B6]+8*A for A in B(3)]
	D&=N(J)
	for V in B(3 if only&2 else 0):
		for F in B(729):
			L=0
			for Z in B(V):L=G(L,P[2])
			D&=MEM.rd(AM+8*(V*729+F),8)==g+80*G(F,L)
	W=A.counts();A.use();S.update(ok=I(D),instr=H(W.values()),counts=E((A,W.get(A,0))for A in('wheel_static','ladd','bms_build','rec_build','p2_build')),bad=K(not D));return S
def CL(O,A):
	F=A.sym;pt_bmem(O,A);D=F[Co];B=[]
	for(G,H,I)in((Bh,D,0),(Bh,D+1,1),('O_EK1',(1<<39)-1,3),('O_EK2',(1<<39)-1,5),('O_GW0',1<<63,4)):pt_bmem(O,A);MEM.wr(ORBA+F[G],8,H);AO(A,Cn);B.append(R[0]==I)
	pt_bmem(O,A);AO(A,Cn);B.append(R[0]==0);return E(ok=N(B),cases=C(B),CHK_K1=D)
def CM(A,rows=6,only=3):
	J=rows;F=only;K=A.sym;G=K['M3XR'];O=K['MBT0'];MEM.reg=[];MEM.pg={};P=AK-2*(4096*O+2048);D=1;A.clear()
	for(Q,L)in((GCA-4096,16384),(STKB,8192),(A1-2*G-256,4*G+512),(m,4194304),(P,J*8192+4096)):MEM.add(Q,Q+L)
	for(L,S)in(('G_M3X',A1),('G_MB',AK),(C1,m)):MEM.wr(GCA+K[L],8,S)
	for M in B(C(R)):R[M]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA
	if F&1:D&=A.run('pt_m3x_build')==d and N(MEM.rd(A1+2*A,2)==A%3*729 for A in B(-G,G))
	if F&2:
		for M in B(C(R)):R[M]=0
		R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;D&=A.run('pt_mb_build',stops=(C3,))==C3;D&=N(MEM.rd(m+2*(4096*A+C),2)==8+8*(3*((C-2048)%3)+A)for A in B(3)for C in B(4096));R[10]=J;D&=A.run(C3)==d;D&=N(MEM.rd(P+2*(4096*A+C),2)==8+8*(3*((C-2048)%3)+(A-O)%3)for A in B(J)for C in B(4096))
	T=A.counts();A.use();return E(ok=I(D),instr=H(T.values()),m3x_entries=2*G if F&1 else 0,mb_blocks_entries=12288 if F&2 else 0,mb_copy_rows=J if F&2 else 0)
def Ds(O,A,npairs=10,ncells=2,nbins=24,seed=1):
	X=npairs;J=A.sym;Y,Q,Z,R=J[A0],J[B4],J[A5],J[AE];K=Ap.Random(seed);G=[]
	for f in B(X):g=K.randrange(1<<Y);h=K.randrange(1<<Q);G.append(H(pt_pair_cost(O,A,g,h).values())+8)
	L=H(G)/C(G);i=H((A-L)**2 for A in G)/(C(G)-1)/C(G);F=[]
	for f in B(ncells):
		a=K.randrange(1<<Z);j=[K.randrange(1<<R)for A in B(nbins)];M=[]
		for k in j:
			D=pt_e3(O,a,k);b=C(D[1])if D else 0
			if not b:M.append(9)
			else:c,S=BZ(b,8);M.append(19+(1 if c else 0)+10*c+(4 if S&4 else 0)+(3 if S&2 else 0)+(5 if S&1 else 1))
		D=pt_e3(O,a,1<<R);I=C(D[1])if D else 0;T=max(0,min(0,D[0]+I-1)-D[0]+1)if D and D[0]<=0 else 0;d=I-T;l=63+28*T+(9 if T<121 else 2)+28*d+(9 if d<120 else 2)+29*(I+1)+5*I+13+(19+9*I if I else 6);F.append(l+(1<<R)*H(M)/C(M))
	U=H(F)/C(F);m=H((A-U)**2 for A in F)/(C(F)-1)/C(F)if C(F)>1 else .0;N=1<<Y+Q;P=1<<Z;W=120811+8*(1<<Q)+7+N*L+P*U;e=(N*N*i+P*P*m)**.5;return E(pairs_sampled=X,mean_pair=V(L),est=V(W),se=V(e),pair_part=V(N*L),e3_part=V(P*U),log2_est=V(A3(W),3),log2_bound=V(A3(W+3*e),3))
def Dt(O,A):
	D=A.sym;pt_bmem(O,A);MEM.add(SPB-4096,SPB+8192)
	for G in B(C(R)):R[G]=0
	R[28]=ORBA;R[30]=STOPA;R[32]=SPB;MEM.wr(SPB+D[Bn],2,4660);F=A.run('pt_frame_init')==d;F&=N(MEM.rd(SPB+A,8)==B&M for(A,B)in CI(O,D))and MEM.rd(SPB+D[Bn],2)==0;F&=[R[16],R[17],R[26],R[27],R[29],R[28]]==[AZ,PTB,O[p][0],O[t][0],O[c][1][0]&M,DIRB];A.use();return E(ok=I(F),slots=C(CI(O,D))+1)
Av=29184<<32,29440<<32
def BV(A,fl=8,regs=(5,300),full=1):
	V=regs;O=full;G=fl;F=A.sym;P=F[z];K=F[Bq];D=F['SLOTN'];Q=F[B6];Y={};MEM.reg=[];MEM.pg={};l=28*P+2;S=AI+4*l;J=1;L=lambda l:Y.setdefault(l,C(Y)+1)
	def n(a):
		B=a-AI>>2
		if B>=28*P:return 4*L(A.lw[A.lp[Bo]+B-28*P][0])
		C,E=b(B,P);C,F=b(C,7);G,H=b(C,2);D=A.cte(8+G,H,F,E+1);return 4*L(D)if D else 0
	MEM.add(AI,S,n);MEM.add(S,S+16,lambda a:A.by[a-S])
	for(Z,W)in((GCA-4096,16384),(STKB,8192),(m,4194304),(Av[0],512*Q),(Av[1],512*Q)):MEM.add(Z,Z+W)
	for(W,o)in((C1,m),('G_TB8',Av[0]),('G_TB9',Av[1])):MEM.wr(GCA+F[W],8,o)
	for M in B(C(R)):R[M]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;R[1]=G-8;A.clear();a=Cm if O else'pt_tb_fb';J&=A.run('pt_tb_build',stops=(a,))==a;X=Ap.Random(G)
	for N in B(8):
		for c in B(2):
			for d in B(D):J&=MEM.rd(m+8*((N*2+c)*D+d),8)==AI+4*L(BT(A,G,N,0,d,c))
	e=0
	if O:
		for N in B(8):
			for M in B(2*D):
				for T in(0,X.randrange(K),X.randrange(K),K-1):J&=MEM.rd(m+65536+8*((N*2*D+M)*K+T),8)==AI+4*L(BT(A,G,N,T%3,M%D,M//D));e+=1
		f,p=R[0],R[1]
		for U in V:
			g=[0]
			def q():
				g[0]+=1
				if g[0]==1:R[5]=U;R[0]=f+U*Q
				else:raise Ar(Cl)
			R[0]=f;R[1]=p;J&=A.run(Cm,hooks={'.Lrg_r':q})==Cl
			for h in B(3):
				r=U>>3*(2-h)&7
				for s in B(800):i=X.randrange(F[AS]);j,T=b(i,K);J&=MEM.rd(Av[0]+U*Q+8*(h*F[AS]+i),8)==AI+4*L(BT(A,G,r,T%3,j%D,j//D))
	k=A.counts();A.use();return E(ok=I(J),instr=H(k.values()),counts=E((A,k.get(A,0))for A in('tb_driver','tb_chb3','tb_fb','tb_regions')),chb3_entries=16*D,fb_entries_checked=e,regions=BM(V)if O else[],region_entries_checked=2400*C(V)if O else 0,flavour=G)
CN=K(V(1764*462.**2*CE.G_SC))
def Ac(txt,seg=G,mac=G):
	H=A2.compile(Ck);E=[];C=G;D=0
	for F in txt.split(B9):
		A=F.strip()
		if A[:6]==B8:C=A.split()[1];continue
		if A[:6]==B7:C=G;continue
		if A.startswith('.macro '):D=A.split()[1]
		elif A=='.endm':D=0
		B=F.split(Ai,1)[0].rstrip()
		if(seg and C==seg or mac and D==mac)and B.strip()and not B.endswith(':')and not B.strip().startswith('.')and H.match(B):E.append(B.strip())
	return E
def DU(txt):
	F=A2.compile(Ck);C={};A=G
	for E in txt.split(B9):
		D=E.strip()
		if D[:6]==B8:A=D.split()[1];C.setdefault(A,0);continue
		if D[:6]==B7:A=G;continue
		B=E.split(Ai,1)[0].rstrip()
		if A is G or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if F.match(B):C[A]+=1
	return C
def BX(d,fn='kernels_pt.s',txt=G,H=G):
	L=txt;H=H or Q.HT_NEW;C=(L if L is not G else Aq.ko(d+'/'+fn).read()).split(CS)[0];B=DU(C);M=Q.count_kernel_segments(d+'/'+fn)if L is G else G;S=Ac(C,Ag);O=1+BK(A for(A,B)in h(S)if B.startswith(BC));P=B[Cw]+B[Cv]+B[Cu];A=E(row=B[Af],node_L2=B[Ag],last_tail=B[AR],node=B[Ag]+B[AR],hand_segments=P,sentinel=O,exit=B[Bl],jump_in=BS,hand=BS+P+O+B[Bl],empty_patch=B[Ag]+B[Af]+B[AR]);A[Cj]=Ac(C,mac='ROWDISP')==Ac(C,Af)and Ac(C,AR)==['b .Lp_top2']and Ac(C,Cx)==Ac(C,Af)and Ci in C;F=J=0
	for R in Aq.ko(d+Ch):
		K=R.strip()
		if K.startswith(B8):J=K.split()[1]=='body_3';continue
		if K.startswith(B7):J=0
		if J and K.startswith('stp x6, x7, [sp, #336]'):F=1
		if J and F and A2.match('\\s+[a-z][a-z0-9.]*\\b',R.split(Ai,1)[0].rstrip()):F+=1
	A[Bg]=F-1 if F else 0;A[Cg]=Q.fp_prices_from_kernels(d+Ch)[0][2]-A[Bg]-Q.PT_OLD_TOP2+A[Bk];A[Cf]=M is G or N(M.get(A,0)==B for(A,B)in B.items());A['charged']=E(row=H[AP],cand=H[AQ],hand=H[AC],source='v20_lat_b2.HT_NEW');A[D]=I(A[AL]==H[AP]and A[Bv]==H[AQ]and A[Bk]==H[AC]and A['empty_patch']==A[Bv]+A[AL]and A[Bg]==Q.PT_OLD_HAND and A[Cg]==Q.FP_CL[2]-Q.PT_OLD_HAND-Q.PT_OLD_TOP2+H[AC]and A[Cf]and A[Cj]);A['segment_ops']={A:B for(A,B)in a(B.items())if A[:2]in('ha','no','ro','l3','nu')};return A
def Du(t,old,new,n=1):A=old;assert t.count(A)==n,A;return t.replace(A,new)
Dv=('node_L2: wrong ubfx f1',L,' ubfx x2, x21, #CW, #NF\n',' ubfx x2, x21, #(CW+1), #NF\n'),('handoff: msub->madd',L,' msub x21, x10, x3, x7\n',' madd x21, x10, x3, x7\n'),('node_L2: C1 sign',L,' sub x21, x21, x2\n sub x22, x22, x3\n',' add x21, x21, x2\n sub x22, x22, x3\n'),('node_L2: c0 wrong reg',L,' sub x22, x22, x3\n',' sub x22, x22, x2\n'),('node_L2: wrong node base',L,' madd x24, x3, x5, x20\n',' madd x24, x3, x5, x23\n'),('node_L2: dir f1 shift',L,' bfi x19, x2, #DIRF1SH, #NF\n',' bfi x19, x2, #(DIRF1SH+1), #NF\n'),('node_L2: t0 asr 31',L,' asr x2, x0, #32\n',' asr x2, x0, #31\n'),('handoff: U3 ignored',L,' ldrh w3, [sp, #FR_U3]\n',' mov x3, xzr\n'),('chain tails swapped',L,' .if \\ell == 0\n ROWDISP\n',' .if \\ell == 1\n ROWDISP\n'),('last chain -> row_disp',L,Ci,' b .Lp_row\n .endif\n .endm\n .macro LBLT'),('ADV9 wrong stride',CR,' add x5, x5, x14\n',' add x5, x5, x13\n'),('famof_tab 4<->5',L,' .byte 0, 4, 2, 6, 1, 5, 3, 255\n',' .byte 0, 4, 2, 6, 5, 1, 3, 255\n'),('CHAFAM fam1->fam2',L,' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 1, %_n\n',' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 2, %_n\n'),('E9 flush reset short',Bf,' add x0, x3, #56\n str x0, [x2]\n',' add x0, x3, #8\n str x0, [x2]\n'),('builder: LUT idx +1',Ae,' umulh x4, x3, x22\n ldr x4, [x24, x4, lsl #3]\n',' umulh x4, x3, x22\n add x4, x4, #1\n ldr x4, [x24, x4, lsl #3]\n',2),('builder: BL no -1',Ae,' sub x5, x27, x2\n sub x5, x5, #1\n mov x3, #CELLW',' sub x5, x27, x2\n mov x3, #CELLW'),('builder: row key no +1',Ae,' sub x4, x4, #(KKEY-1)\n str x4, [x8, #16]\n',' sub x4, x4, #KKEY\n str x4, [x8, #16]\n'),('builder: null row no last',Ae,' mov x3, #(KKEY*(NULLSLOT+LASTADD))\n str x3, [x2, #16]\n',' mov x3, #(KKEY*NULLSLOT)\n str x3, [x2, #16]\n'),('builder: E3 shift PB+1','t3e',' lsr x2, x2, #PB\n cmp x2, x25\n',' lsr x2, x2, #(PB+1)\n cmp x2, x25\n'),('builder: wheel block c=1',Be,' lsl x2, x23, #6\n add x2, x2, x24, lsl #3\n add x2, x2, x22\n',' lsl x2, x23, #6\n add x2, x2, x22, lsl #3\n add x2, x2, x24\n'),('builder: P2 c2 swap',Be,' csel x7, x8, x9, eq\n',' csel x7, x9, x8, eq\n'),('builder: rec_build ign flav','t3w9',' ldr x15, [x3, x2, lsl #3]\n',' ldr x15, [x3]\n'),('gate: EK2 inverted',n,' mov x0, #5\n b.lo .Lck_ret\n',' mov x0, #5\n b.hs .Lck_ret\n'),('row_disp: key adv 16',L,'.Lp_row:\n ldp x2, x5, [x19], #16\n ldr x9, [x19], #8\n','.Lp_row:\n ldp x2, x5, [x19], #16\n ldr x9, [x19], #16\n'),('global: M3X step 728','t3g1',' add x5, x5, #729\n cmp x5, #2187\n',' add x5, x5, #728\n cmp x5, #2187\n'),('global: MB inc 8','t3g2',' add x6, x6, #24\n sub x8, x6, #72\n',' add x6, x6, #8\n sub x8, x6, #72\n'),('global: chain reg r=2','t3t2',' csel x10, x8, x10, eq\n',' csel x10, x7, x10, eq\n'),('gate: K1 limit +64',n,' mov x2, #CHK_K1\n',' mov x2, #(CHK_K1+64)\n'),('handoff3a +1 op',A_,' ldr x8, [sp, #FR_E3]\n',' nop\n ldr x8, [sp, #FR_E3]\n'),('node_L2 +1 op',A_,' ldr w19, [x10], #4\n tbnz w19, #31, .Lp_exit',' nop\n ldr w19, [x10], #4\n tbnz w19, #31, .Lp_exit')
def _ls_add(src,d):return src.replace('//@ntt55_start','\n.text\n'+A2.search(r'//@seg lat_sync_apply\n.*?//@end',Aq.ko(d+'/kernels_v32.s').read(),A2.S).group(0)+'\n//@ntt55_start',1)
def Dw(d,O,nodes,keys,cells,bins,e,n1,fl_nodes=G):
	X=fl_nodes;R=nodes;Y0=Aq.ko(d+CA).read();Y=_ls_add(Y0,d);M=[];m=G
	for(S,B,c,f,*g)in Dv:
		h=J.time();P=Du(Y0,c,f,*g);K=E(name=S,test=B)
		try:
			if B==A_:A=BX(d,txt=P)[D]
			else:
				F=AY(_ls_add(P,d),ext=(AW,AG,'lat_epoch_barrier'),sink=B in(L,Bf))
				if B==L:A=Z(O,F,R,8,stop=1)[D]
				elif B==CR:A=Z(X[0],F,X[1],8,stop=1)[D]
				elif B==Bf:A=Z(O,F,R[:2],9,p0=EBB+32768-24,stop=1)[D]
				elif B==Ae:A=BU(O,F,keys,stop=1)[D]
				elif B=='t3e':A=CJ(O,F,cells,bins)[D]
				elif B==Be:A=CK(O,F,only=1 if'block c=1'in S else 2)[D]
				elif B=='t3t':A=BV(F,8,())[D]
				elif B=='t3t2':A=BV(F,8,(300,))[D]
				elif B=='t3w9':A=CK(O,F,9,only=1)[D]
				elif B=='t3g1':A=CM(F,2,1)[D]
				elif B=='t3g2':A=CM(F,2,2)[D]
				else:A=CL(O,F)[D]
		except(Fault,KeyError,D5,IndexError,TypeError,StopIteration,AssertionError)as i:A=A8;K['exception']=type(i).__name__
		K[BW]=not A;K['sec']=V(J.time()-h,3);M.append(K)
	T=AY(Y,ext=(AW,AG,'lat_epoch_barrier'),sink=1);A=Z(O,T,R,8,tmut=1,stop=1)[D];M.append(E(name='chain table ignores wheel (bad_f3)',test=L,caught=not A));a=E(Q.HT_NEW)
	for(U,P)in((AP,5),(AQ,22),(AC,30)):b=E(a);b[U]=P;M.append(E(name='charged %s %d -> %d'%(U,a[U],P),test=A_,caught=not BX(d,H=b)[D]))
	for(S,j,k)in(('spec: rho-bin top->bottom',2,0),('spec: E3 bin -1',3,0),('spec: cell extents dropped (INFO)',1,1)):K=BN(O,n1,e,j,kv=pt_kv(T));M.append(E(name=S,test=A7,caught=not K[D],missed=K[AF],informational=I(k)))
	K=BN(O,n1,e//5,kv=pt_kv(T));M.append(E(name='certificate weakened to eps/5',test=A7,caught=not K[D],over_eps=K[AD]));l=E(O,DA=[Q._mr_da(A[:6])for A in O['B']],DB=[Q._mr_db5(A[6:])for A in O['B']],A0=Q.A_OFF_MR,B0=Q.B_OFF_MR<<5);M.append(E(name='descriptor in the units of v20_lat_b2.py',test=L,caught=not Z(l,T,R,8,stop=1)[D]));W=[A for A in M if not A.get('informational')];return E(mutants=M,n=C(W),n_caught=H(A[BW]for A in W),all_caught=N(A[BW]for A in W))
def DV(pb):
	import fd_bounds as O;C=Q.M;A=(1<<pb)+1
	while 1:
		if C._isp(A):
			D=Q._find_root_h(A)
			if D is not G:
				P=Q._eval_poly(C.W_COEFFS,D,A);J=-((C.U_BN254+1)%A*P+2)%A
				if J!=0:
					K=Q._sqrt_mod(pow(J,-1,A),A)
					if K>0:break
		A+=2
	R=pow(3,-1,A);E=[1]
	for S in B(5):E.append(E[-1]*D%A)
	L=[H(C.ZK_NUM[D][A]*E[A]for A in B(6))*R%A for D in B(6)];M=L+[-K*B%A for B in L];T=pow(M[0],-1,A);F=[[A]+[0]*11]
	for N in B(1,12):
		I=-M[N]*T%A
		if I>A//2:I-=A
		F.append([I if A==0 else 1 if A==N else 0 for A in B(12)])
	S,U,V=Q.DESC.bareiss_lll_12d(F,O.G6,1764,1000,A8,3,4,(24,25),True);return A,F,U,V,CN
def Dx(orbs,k):A=orbs;D=a(B(C(A)),key=lambda i:A[i][0]);E=C(D);return[A[D[S(E-1,(2*B+1)*E//(2*k))]]for B in B(k)]if k>1 else[A[D[E//2]]]
def Dy(A):D=A.sym[z];E=A.mac['CHAFL'][1];F=BK(A for A in A.mac[Ct][1]if A[0]=='r');return I([A[1]for A in A.dq]==[('8','0'),('8','1'),('9','0'),('9','1')]and[A[1]for A in E]==['CHAFAM \\f, \\ell, %d'%A for A in B(7)]and AA(F[1],A.sym)==D and A.da.get('ct_base')==(0,0,0)and A.da.get(Bo)==(0,0,4)and A.da.get(C_)==(2,0,4)and C(A.by)==8 and A.by[7]==255)
def DW(A):return N(A.sym.get(B)==C for(B,C)in k.items())and Dy(A)
def Ad(t,q,ks):
	for A in ks:t[A]=t.get(A,0)+q[A]
def DX(orbs):A=E(pt_gate_pct=PT_GATES[PT_G]/100,stor_bound_eps_or_max_pct=float(CE.EPS_OR_MAX)*100,ok=A9(PT_GATES[PT_G],10000)==CE.EPS_OR_MAX);return A,E(orbit_T_is_production=N(A[4]==CN for A in orbs),ok=N(A[4]==CN for A in orbs))
def DY(A,d=G):
	assert EBB%65536==0;G=EBB;L=EBB+65536;D=EBB+131072;H=A4+800;S=A4+808;J=A4+1600;T=A4+2400;H1,H2=SPB+2048,SPB+2056;MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(G,G+(1<<20));MEM.add(PTB,PTB+4096);MEM.wr(G,8,H);MEM.wr(G+24,8,H1);MEM.wr(L,8,S);MEM.wr(L+24,8,H2);MEM.wr(D,8,0);MEM.wr(D+24,8,0);MEM.wr(H1,8,0);MEM.wr(H2,8,0);MEM.wr(SPB+480,8,19);MEM.wr(SPB+2880,8,SPB+4096);MEM.wr(SPB+2888,8,SPB+6144);MEM.wr(SPB+2896,8,SPB+4096+64)
	for _c3 in B(4):MEM.wr(SPB+512+8*_c3,8,0x51200001+_c3)
	for _ri in B(8):MEM.wr(SPB+4096+8*_ri,8,EBB+65536*(3+_ri))
	W.clear();W[H]=G+64;W[S]=L+64;W[J]=D+64;W[T]=D+64;BP[0]=1;M={1:{},2:{}};N={1:{},2:{}};rok=[True]
	try:
		def F(a,b):
			for D in B(C(R)):R[D]=0
			R[1]=8;R[2]=a;R[5]=b;R[32]=SPB
			for _sr in B(11,18):R[_sr]=0x1100+_sr
			A.run('.Lpt91_0_1',stops=(CT,),mx=128)
			if any(R[_sr]!=0x1100+_sr for _sr in B(11,18)):rok[0]=False
		W[J]=D+64+32696;F(H,U+8);F(H,U+16);F(S,U+24)
		for X in B(3):F(T,U+8*(10+X))
		F(J,U+32704);Z=W[J]==D+32768 and MEM.rd(D+32760,8)==U+32704 and MEM.rd(H1,8)==0 and MEM.rd(H2,8)==0;F(J,U+32712);a=W[J]==D+64 and MEM.rd(D+32768,8)==U+32712 and MEM.rd(H1,8)==0 and MEM.rd(D+24,8)==0 and W[T]==D+88 and W[H]==G+80;F(J,U+32720);b=W[J]==D+72 and MEM.rd(D+64,8)==U+32720 and MEM.rd(G+64,8)==U+8 and MEM.rd(L+64,8)==U+24
		for(P,O,hp,j)in((1,H,H1,(1,10001)),(2,S,H2,(20001,))):
			for K in j:
				pg=W[O]&~65535;W[O]=pg+64;F(O,U+8*K);N[P][U+8*K]=19;import struct as k
				for X in B(1,4087):c=U+8*(K+X);e=pg+64+8*X;l=MEM.pg.setdefault(e>>12,CP(4096));k.pack_into('<Q',l,e&4095,c);N[P][c]=19
				W[O]=pg+64+32696;F(O,U+8*(K+4087));F(O,U+8*(K+4088));N[P][U+8*(K+4087)]=19;N[P][U+8*(K+4088)]=19;assert(W[O]&65535)==64 and(W[O]-64)!=pg and MEM.rd((W[O]-64)+24,8)==hp
		F(H,U+240008);F(H,U+240016);F(T,U+7992);pgH=W[H]&~65535;f=MEM.rd(pgH,8);g=f==H and(W[f]-(pgH+64))//8==2 and MEM.rd(D,8)==0
		import struct as _st;Vc=[]
		for(P,hp)in((1,H1),(2,H2)):
			cur=MEM.rd(hp,8)
			while cur:
				pa=cur-8;assert MEM.rd(cur,8)==4089 and MEM.rd(cur+8,8)==19;Vc.append(P)
				for D_ in B(64,32776,8):E_=_st.unpack_from('<Q',MEM.pg[pa+D_>>12],pa+D_&4095)[0];M[P][E_]=M[P].get(E_,0)+19&255
				cur=MEM.rd(cur+24,8)
		h=Vc==[1,1,2]and M[1]==N[1]and C(M[1])==8178 and M[2]==N[2]and C(M[2])==4089 and rok[0]and MEM.rd(SPB+2880,8)==SPB+4096+24 and MEM.rd(SPB+2888,8)==SPB+6144+24 and all(MEM.rd(SPB+512+8*_c3,8)==0x51200001+_c3 for _c3 in B(4));Y=__import__('v25_verify').verify_fb_swap(d)if d else True;return E(ok=I(Z and a and b and g and h and Y),align_64k=True,hit_4088_ok=I(Z),hit_4089_dummy_no_wake_ok=I(a),hit_4090_reset_ok=I(b),oob_isolation_and_tail_ok=I(g),multi_node_reuse_ok=I(h),x11_17_preserved_ok=I(rok[0]),fallback_e2e_ok=I(Y),nzcv_final_row_flush_ok=I(Y))
	finally:BP[0]=0;W.clear()
def pt_light(d,orbs=G):
	try:return Dz(d,orbs)
	except A as B:return E(ok=A8,error=type(B).__name__+': '+T(B)[:300],prices=E(ok=A8))
def Dz(d,orbs=G,n1=6,n2=2):
	O=orbs;import fd_bounds as m;c=m.main()['delta1_levels_11_to_2'];assert A9(DD,1<<64)>=A9(c)*(1+A9(1,1<<50)),'PT_D1 below fd_bounds delta1';F=J.time();d=T(d);p=O is G and C(Q.PT_ORB)in(128,256);O=O or BM(Q.PT_ORB)or[DV(A)for A in(47,54,60)];A=E(geometry=E(k),orbits=C(O));M={};A['fd_delta1']=c;A[n],A[q]=DX(O);A[Bd]=r=DE(O);M[Bd]=J.time()-F;F=J.time();A[Bc]=t=BX(d);M[Bc]=J.time()-F;F=J.time();H=AY(_ls_add(Aq.ko(d+CA).read(),d),ext=(AW,AG,'lat_epoch_barrier'),sink=1);u=pt_kv(H);M['asm']=J.time()-F;F=J.time();K=E(nodes=0,E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0,per_orbit=[])
	for(e,w)in h(Dx(O,3)):
		R=pt_orb(w);AH,(Y,f),y=pt_cert(R['d'],R[An],R[q],gate=1<<64);g=DJ(R,n1,1+e);W=BN(R,g,Y,kv=u);Ad(K,W,(v,j,'N',AF,AD,x,s,C7,BE,BF,BG));K[o]=P(K[o],W[o]);K[i].append(E(log2p=V(A3(R['p']),2),eps_cert_pct=V(Y*100/f,4),E=W[j],size_biased=[W[C8][A]for A in(x,s,'extra')],ok=W[D]))
		if e==1:S,A0,b,A1=R,Y,g,y
	K[D]=K[AF]==0 and K[AD]==0 and K[j]>0 and N(A[D]for A in K[i]);A[A7]=C6(K);A['orbit']=E(log2p=V(A3(S['p']),3),eps_cert_pct=V(A0*100/f,5),checks=A1);M[A7]=J.time()-F;F=J.time();A[L]=A2=Z(S,H,b[:n2],8);A[L][Ce]=A4=DW(H);A['t2_e9']=A6=Z(S,H,b[:1],9,p0=EBB+32768-24);M[L]=J.time()-F;F=J.time();Au[z]=7
	try:A[Bb]=l=Z(S,H,b[:1],8);l[Cd]=7
	finally:Au.clear()
	M[Bb]=J.time()-F;F=J.time();X=Ap.Random(5);A8=[(X.choice([0,1,X.randrange(1024),1023]),X.randrange(1<<D_(H)))for A in B(2)];H.sink=0;U=H;A[AB]=E(gate=CL(S,U),pairs=BU(S,U,A8),e3=CJ(S,U,[X.randrange(1<<U.sym[A5])],[X.randrange((1<<U.sym[AE])+1)for A in B(8)]));A[AB][D]=N(A[D]for A in A[AB].values());H.sink=1;M[AB]=J.time()-F
	if p:import pt_pop as AA;F=J.time();A[Az]=AA.pp_light(d,H.sym[Co]);M[Az]=J.time()-F
	A[Cc]=a(H.used|U.used);A[Cb]=E((A,V(B,3))for(A,B)in M.items());A[CQ]=AC=DY(H,d);A[D]=I(r[D]and t[D]and K[D]and A2[D]and A6[D]and l[D]and A4 and AC[D]and A[n][D]and A[q][D]and A[AB][D]and(A[Az][D]if A.get(Az)else 1));return A
def D_(A):return A.sym[A0]
def pt_full(d,orbs=G,hb=5):
	try:return E0(d,orbs,hb=hb)
	except A as B:import traceback as C;return E(ok=A8,error=type(B).__name__+': '+T(B)[:300],where=C.format_exc()[-400:])
def E0(d,orbs=G,seed=7,hb=5):
	t=hb;u=orbs;R=J.time();d=T(d);X={};AO=u is G;A6=G;w=u;t=S(P(t,1),16)
	if AO:u=[DV(A)for A in(46,47,49,51,53,55,57,59,61)];X['gen_orbits']=J.time()-R;R=J.time();A6,w=Q.ht_stream(t);X['stream']=J.time()-R;R=J.time()
	F=E(geometry=E(k),orbits=C(w),orbits_generated=AO,ht_run=t,orbits_in_T1_T3_T5=C(u),orbits_T1_T3_T5='pt_gen 2^46..2^61; pt_pop 2^43..2^66.5');F[n],F[q]=DX(w);F[Bd]=Af=DE(w);F[Bc]=Ag=BX(d);X['cert_prices']=J.time()-R;R=J.time();y0=Aq.ko(d+CA).read();y=_ls_add(y0,d);Y=AY(y,ext=(AW,AG,'lat_epoch_barrier'),sink=1);A8=pt_kv(Y);F[Ce]=Ah=DW(Y);F['key_layout']=E(A8);AR=v,j,'N',AF,AD,x,s,C7,BE,BF,BG;U=E(maxover_ppm=0,per_orbit=[],**{A:0 for A in AR});K=E(E8=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,E=0,dyn=0,bad=0,faults=0,ball_missing=0,flushes=0,rows_emitting=0,rows_skip=0),E9=G,orbits=0);c=E(K[f]);g=E(K[f]);W=[];A9=E(t1=0,t2=0)
	for(AJ,Aj)in h(u):
		AK=J.time();b=pt_orb(Aj);Ax,(AL,Ak),Ay=pt_cert(b['d'],b[An],b[q],gate=1<<64);A1=DJ(b,14,seed+AJ);A=BN(b,A1,AL,kv=A8);W.append((b,A1,AL));Ad(U,A,AR);U[o]=P(U[o],A[o]);U[i].append(E(log2p=V(A3(b['p']),2),eps_cert_pct=V(AL*100/Ak,4),E=A[j],size_biased=[A[C8][B]for B in(x,s,'extra')],maxover_ppm=A[o],ok=A[D]));A9[A7]+=J.time()-AK;AK=J.time();A=Z(b,Y,A1[:4],8);Ad(K[f],A,[A for A in K[f]if A!=D]);K[f][D]+=A[D]and 1 or 0;K[Ca]+=A[v]>0
		if AJ%2==0:A=Z(b,Y,A1[:2],9);Ad(c,A,[A for A in c if A!=D]);c[D]+=A[D]and 1 or 0
		if AJ in(2,6):A=Z(b,Y,A1[:2],9,p0=EBB+32768-24);Ad(g,A,[A for A in g if A!=D]);g[D]+=A[D]and 1 or 0
		A9[L]+=J.time()-AK
	C6(U);U[CZ]=H(Dj(W[0][0],A)for A in W[0][1][:2]);U[D]=U[AF]==0 and U[AD]==0 and U[j]>0 and U[CZ]==0 and N(A[D]for A in U[i]);F[A7]=U;X[A7]=A9[A7];X['t2_runs']=A9[L];R=J.time();Au[z]=7
	try:l=E(K[f]);l=E((A,0)for A in l);A=Z(W[1][0],Y,W[1][1][:4],8);Ad(l,A,[A for A in l if A!=D]);l[D]=A[D];l[Cd]=7
	finally:Au.clear()
	K[f]['ok_orbits']=K[f].pop(D);c[CY]=c.pop(D);g[CY]=g.pop(D);K['E9']=c;K[CX]=g;K['chunked']=l;K[CV]=K.pop(Ca);AM=K[f];K[D]=AM[e]==0 and AM[v]>=30 and K[CV]>=8 and c[e]==0 and c[v]>0 and g[e]==0 and g[B1]>0 and l[D]and Ah;r=Q.HT_NEW;A4=E(identity='ops=(PRICE_HAND-1)+PRICE_CAND*c+PRICE_ROW*R+E',charged=E(PRICE_ROW=r[AP],PRICE_CAND=r[AQ],PRICE_HAND=r[AC]),sets={})
	for(AS,A)in((f,AM),('E9',c),(CX,g)):Al=AS!=f;A4['sets'][AS]=E(hand_offs=A[v],cands_c=A[s],rows_R=A[x],records_L=A[CB],rows_emitting_Rg=A[D6],rows_skip_Rs=A[Bi],flushes_F=A[B1],E=A[j],ops=A[Bj],ok=I(A[Bj]==A[v]*(r[AC]-BS)+r[AQ]*A[s]+r[AP]*A[x]+A[j]and A[j]==(5 if Al else 4)*A[CB]+A[Bi]+15*A[B1]))
	A4[D]=N(A[D]for A in A4['sets'].values());F['accounting']=A4;K[D]=K[D]and A4[D];F[L]=K;X[Bb]=J.time()-R;R=J.time();AA,AT=W[0][0],W[-1][0];Am=W[C(W)//2][0];m=Ap.Random(seed);O=AY(y,ext=(AW,AG,'lat_epoch_barrier'));M=E(per_orbit=[],gate=G);AU=O.sym[A0]
	for p in(AA,AT):AV=[(m.choice([0,1,2,m.randrange(1024),m.randrange(1024),1023]),m.randrange(1<<AU))for A in B(14)];Ao=a({0,(1<<O.sym[A5])-1,m.randrange(1<<O.sym[A5])});AX=[m.randrange((1<<O.sym[AE])+1)for A in B(24)]+[1,2,(1<<O.sym[AE])-1];M[i].append(E(log2p=V(A3(p['p']),2),pairs=BU(p,O,AV),e3=CJ(p,O,Ao,AX),wheel=CK(p,O,8+C(M[i]))))
	M[n]=CL(AA,O);M[D1]=CM(O);M[D2]=BV(O,8,(300,));M[CU]=BV(O,9,(),0);M['frame']=Dt(AA,O);AN=AY(y,ext=(AW,AG,'lat_epoch_barrier'),over=E(KKEY=12,OFFKEY=6));M['slow_path_variant']=AH=BU(Am,AN,[(m.randrange(1024),m.randrange(1<<AU))for A in B(3)]);AH[Bq]=12;AH[D0]=6;M[D]=M[n][D]and M[D1][D]and M[D2][D]and M[CU][D]and M['frame'][D]and AH[D]and AH[Cp]>0 and N(A['pairs'][D]and A['e3'][D]and A['wheel'][D]for A in M[i])and N(A['pairs'][C2]>=14 for A in M[i]);F[AB]=M;X[AB]=J.time()-R;R=J.time();F['build_estimate']=AZ=E(declared_PT_BUILD_IR=Q.M.PT_BUILD_IR,declared_log2=V(A3(Q.M.PT_BUILD_IR),3),per_orbit=[]);Ar=W[C(W)//2][0]
	for p in(AA,Ar,AT):Aa=Ds(p,O);Aa['log2p']=V(A3(p['p']),2);AZ[i].append(Aa)
	AZ['note']='INFO: single-orbit est; PT_BUILD_IR bounds pt_pop mean';X['build_est']=J.time()-R;R=J.time();AI,Ab,As=W[3];At=a(Ab,key=lambda n:(0 if H(C(pt_pieces(B,A8))for(A,A,A,A,B)in pt_cands(AI,n))>=20 else 1,C(pt_cands(AI,n))if C(pt_cands(AI,n))>=3 else 99))[:4];F['t5']=Dw(d,AI,At,AV[:1],[0],AX[:5],As,Ab[:8],fl_nodes=(W[0][0],W[0][1][:4]));X['t5']=J.time()-R;R=J.time()
	if A6:import pt_pop as Av;F[Ba]=Av.pp_part(d,A6,w,t,O,A8,M[i][0]['wheel']['counts'],DU(y0),Y);X[Ba]=J.time()-R
	Y.use();O.use();AN.use();Ac=Y.used|O.used|AN.used;Ae={B.group(1)for A in y0.split(B9)for B in[A2.match('^\\s+([a-z][a-z0-9.]*)\\b',A.split(Ai,1)[0].rstrip())]if B and not A.strip().startswith('.')};F['mnemonics_supported']=DA;F[Cc]=a(Ac);F['mnemonics_in_file']=C(Ae);F['mnemonics_not_executed']=a(Ae-Ac);F[Cb]=E((A,V(B,3))for(A,B)in X.items());F[CQ]=Aw=DY(Y);F[D]=I(Af[D]and Ag[D]and U[D]and K[D]and M[D]and Aw[D]and F['t5']['all_caught']and F[n][D]and F[q][D]and(F[Ba][D]if A6 else 1));return F