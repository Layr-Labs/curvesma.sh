DO=bytearray
CF='in_place_atab_flush'
CG='t2_long'
CH='//@ntt55_start'
CI='.Lp_top2'
Ar='bl'
As=None
CJ='chain_table_E9'
D2='chain_table_E8'
D1='global'
CK='orbits_with_runs'
CL='flush_E9'
CM='ok_runs'
CN='exact_ball_selfcheck_bad'
CO='orbits'
CP='seconds'
CQ='mnemonics_executed'
CR='nmaxpos'
CS='geometry_matches_file'
CT='pkg_counter_agrees'
CU='l3_counted'
CV='/kernels_v32.s'
CX=' b .Lp_top2\n .endif\n .endm\n .macro LBLT'
CY='tails_are_the_segments'
CZ='^\\s+[a-z][a-z0-9.]*\\b'
Ca='region'
Cb='pt_tb_regions'
Cc='pt_orbit_check'
Cd='CHK_K1'
Ce='e3_build_bin'
Cf='slow_pairs'
Cg='dev_ex'
Ch='pt_empty_init'
Ci='first_bad'
Cj='handoff3c'
Ck='handoff3b'
Cl='handoff3a'
Cm='null_nl'
Cn=CI
Dt='FR_3DA0'
Co='FR_DA2'
CW='FR_DA1'
Cp='famof_tab'
Cq='OFFKEY'
Cr='CHAFAM'
Cs='.ifndef'
Ct='staddb'
Cu=ValueError
BR='pop'
BS='t2_chunked'
BT='prices'
BU='cert'
BV='caught'
BW='t3w'
BX='t2f'
BY='removed_old_handoff_lines'
C3='.Lmb_t'
C2='cases'
C1='G_SCR'
BZ='O_K1'
Ba='rows_skip'
Cv='rows_emitting'
Bb='dyn'
Bc='hand'
Bd='l3_exit'
Bv='node'
Be='last'
Bf='FR_U3'
Bg='cha_null'
Bh='NULLSLOT'
Bi='KKEY'
Bj='.ifdef'
Bk='.rept'
Bl='.macro'
Bm='neg'
Bn='csneg'
Bo='ands'
Bp='cmp'
Bq='blr'
Br='tbz'
Bs='cbz'
Bt='wzr'
Bu='xzr'
DP='little'
Bw='empty_nodes'
Bx='unweighted_size_biased_sample'
By='CW3'
At='fallback'
Bz='/kernels_pt.s'
Au='t6'
Av='flushes'
B_='leaves'
Aw='fault'
Ax='PBITS'
Ay='OFF'
Az='REGBYTES'
A_='//@end'
B1='//@seg'
B3='\n'
BA='ldp'
B4='csinc'
B5='tbnz'
B6='uxtw'
B7='cands_P'
B8='rows_P'
B9='rows_exec'
BB='BMS'
B2='c4'
BC='GW'
B0='EK'
BD='C2'
BE=next
A=Exception
BF=list
AZ='t3p'
Am='count_dev'
Aa='row_disp'
Ab='node_L2'
Ac='.if'
Ad='//'
Ae='sxtw'
Af='asr'
Ag='lsr'
Ah='lam'
Ai='CW'
AJ='PRICE_ROW'
AK='PRICE_CAND'
AL='row'
AM='null_last'
AN='NF3'
AO='SPANK'
AP='LASTADD'
AQ='lsl'
AR=tuple
A7='t3'
AS='.Ltop_3'
A8='PRICE_HAND'
AE='EBITS'
A9='over'
AA='miss'
C0='c3'
A3='GX'
A4='t1'
AB='pt_l3_next'
A0='NF'
z='NMAXPOS'
A5=False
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
h=enumerate
f='E8'
e='bad'
d='ret'
c='MU'
b=divmod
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
J=round
H=sum
K=int
G=As
E=dict
D='ok'
C=len
B=range
import random,re as W,struct as C4,time,stor_bound as Aj
Cw,Cx,Cy=C4.Struct('<Q'),C4.Struct('<I'),C4.Struct('<H')
DQ,DR,DT,DU,DV,DW,DX=W.compile('(\\S+)\\s*-\\s*(\\S+)'),W.compile('\\.[A-Za-z_]\\w*:'),W.compile('([A-Za-z_.$][\\w.$]*|\\d+):\\s*(.*)$'),W.compile('\\s*,\\s*'),W.compile('\\s+'),W.compile('-?(0x[0-9a-fA-F]+|\\d+)'),W.compile('#([^,\\]!\\s][^,\\]!]*)')
DY=W.compile('#([^,\\]!]*)')
from fractions import Fraction as Fr
from math import isqrt,log2
import v20_lat_b2 as Q,stor_bound as SB
M=(1<<64)-1
y=(1<<32)-1
Cz=1<<32
k=E(CW=24,PB=28,CW3=22,EB=26)
C_=39*(1<<64)//10**6+1
PT_GATES=25,35,50
PT_G=2
def pt_cert(d,lam,T,gate=G,geo=G,isq=isqrt):
	Q=isq;L=gate;M=geo or k;Y,o,R,p=M[Ai],M['PB'],M[By],M['EB'];L=L if L is not G else PT_GATES[PT_G]*(1<<64)//10000;Z=lambda n:Q(n-1)+1;I=lambda a,b:-(-a//b);a=(1<<64)-1;U=1<<32;C=12;V=[S(a,(d[A+1]<<64)//(d[A]*T))for A in B(C)];q=[((d[A]*T<<38)+d[A+1]-1)//d[A+1]for A in B(C)];W=[0]*C
	for A in B(C-1,-1,-1):W[A]=Q((d[A]*T+d[A+1]-1)//d[A+1])+1+H((A+1)//2 for A in W[A+1:])
	J=[H(W[A+1:])+1 for A in B(C)];b=lambda k,D:(P(D-J[k],0)>>13)**2*V[k]>>64;X=E(C1=N(2*w(lam[A][C])<=d[C+1]for A in B(C)for C in B(A)),C2=N(1<<39<=V[A]<a and 0<d[A+1]<d[A]*T for A in B(3)),C3=b(1,120*U+1)>1<<38 and b(2,120*U+1)>1<<38);K=[0]*C;c=0
	for A in B(C-1,0,-1):K[A]=I(J[A]+Q((q[A]>>26)+1<<52)+1+(1<<25),U)+c;c+=K[A]+1>>1
	e=H(K[3:]);f=e+K[2];r=f+K[1];g=(1<<Y)-1+f;h=(1<<Y)-1+J[0]+r;D=[A+1 for A in V[:3]];F=[Z(A)for A in D];i=I(D[1]*g*g+D[0]*h*h,1<<64);j=Z(i);O=8192+J[1];l=(1<<27)+2*O*F[1]+(2*O*F[1]>>30)+I(D[1]*O*O,1<<64)+4+(D[0]>>12)+(D[0]>>37)+2*F[0]+(2*F[0]>>12)+5;s=l+i+(j<<33)+I(j*l,1<<32)+1;t=((1<<p)+(1<<o)<<26)+(F[2]<<R+1)+(F[2]>>38-R)+(D[2]>>64-2*R)+(1<<26)+3;u=I(2*(8192+J[2]+e)*F[2]*1003,1000)+(1<<27)+2;m=C_+u+t+s;X[n]=m<=L;return N(X.values()),(m,1<<64),X
CERT=[]
def D0(orbs,gates=PT_GATES):
	A=gates;M=Q.M.OP['p_lat'];B=[];N={};D=E(C1=0,C2=0,C3=0);G={A:0 for A in A};del CERT[:]
	for(V,d,W,X,Y)in orbs:
		Z,(I,e),F=pt_cert(W,X,Y,gate=1<<64);B.append(I);CERT.append((Z,I))
		for O in D:D[O]+=not F[O]
		b=K((log2(V)-M)//1.5);R=N.setdefault(b,[0]*(1+C(A)));R[0]+=1
		for(c,T)in h(A):U=not(F['C1']and F[BD]and F['C3'])or I>T*(1<<64)//10000;G[T]+=U;R[1+c]+=U
	L=lambda e:J(e*100/(1<<64),5);return E(n=C(B),eps_min_pct=L(S(B)),eps_mean_pct=L(H(B)//C(B)),eps_max_pct=L(P(B)),fallbacks_at_gate_pct={A/100:G[A]for A in A},gate_pct=A[PT_G]/100,failed_checks=D,bands_1p5bit=[(M+1.5*B,A[0],A[1:])for(B,A)in a(N.items())],ok=D['C1']+D[BD]+D['C3']==0 and G[A[PT_G]]==0)
def pt_orb(o,full=1):
	O,G,C,N,I=o;D=12;A=E(p=O,B=G,d=C,lam=N,T=I);A[c]=[[(N[E][A]<<32)//C[A+1]if E>A else 0 for A in B(D)]for E in B(D)];A[B0]=[S(M,(C[A+1]<<64)//(C[A]*I))for A in B(D)];A[BC]=[((C[A]*I<<38)+C[A+1]-1)//C[A+1]for A in B(D)];J=[0]*D
	for F in B(D-1,-1,-1):J[F]=isqrt((C[F]*I+C[F+1]-1)//C[F+1])+1+H((A+1)//2 for A in J[F+1:])
	A[A3]=[H(J[A+1:])+1 for A in B(D)];A[C0]={};A[B2]={};A['c5']={}
	if not full:return A
	A[p]=[8*Q._mr_da(G[A][:6])&M for A in B(D)];A[t]=[8*H(G[C][6+A]*Q.WB_MR[A]for A in B(6))&M for C in B(D)];A['A0']=A2+8*Q.A_OFF_MR&M;A['B0']=U+8*Q.B_OFF_MR&M;A[r]=[Q._st_f3(G[A])for A in B(D)];K=Q._add_st_f3;L=A[r][0];P=K(L,L);A[BB]=[(1 if Q._bad_st_f3(A)else 0)|(2 if Q._bad_st_f3(K(A,L))else 0)|(4 if Q._bad_st_f3(K(A,P))else 0)for A in B(729)];return A
def D3(O,k,D):return(P(D-O[A3][k],0)>>13)**2*O[B0][k]>>64
def D4(M):return isqrt(M<<52)+1
def pt_geo(O,f1,bp,mut=0):
	C=mut;G='g',f1,bp,C;H=O[C0]
	if G in H:return H[G]
	I,J=k[Ai],k['PB'];T=1<<38-J;U=((bp+1<<J)-1 if C!=2 else bp<<J)if bp<T-1 else 1<<38;D=f1<<I;M=D if C==1 else(f1+1<<I)-1;N=O[A3][0];V=O[A3][1];W=O[B0][1];X=O[BC][0];Y=O[c][1][0];Z=0 if C==1 else 1<<I;A=[]
	for E in(-1,1):
		K=[]
		for L in B(0 if E<0 else 1,-121 if E<0 else 121,E):
			F=L<<32;a=0 if D<=F<=M else D-F if F<D else F-M;P=a-V;Q=U-((P>>13)**2*W>>64 if P>0 else 0)
			if Q<0:break
			R=isqrt((Q*X>>64)+1<<52)+1;S=-Y*L;K.append((L,S-N-R+Cz-1,S+N+R-1+Z))
		A=K[::-1]+A if E<0 else A+K
	H[G]=A;return A
def pt_rows(O,f1,f0,bp,mut=0):
	B=f1,f0,bp,mut;C=O[C0]
	if B in C:return C[B]
	A=f0<<k[Ai];D=[(D,B+A>>32,C+A>>32)for(D,B,C)in pt_geo(O,f1,bp,mut)if B+A>>32<=C+A>>32];C[B]=D;return D
def pt_e3(O,cell,b3,mut=0):
	E=cell;F=E,b3,mut
	if F in O[B2]:return O[B2][F]
	J,K,L=k[By],k['EB'],k['PB'];W=1<<38-L;M=E<<J;Q=(E+1<<J)-1;R=(b3+1<<K)-1 if b3<1<<38-K else 1<<38;A=[]
	for D in(-1,1):
		H=[]
		for T in B(0 if D<0 else 1,-121 if D<0 else 121,D):
			I=T<<32;X=0 if M<=I<=Q else S(w(M-I),w(Q-I));U=D3(O,2,X)
			if U>R:break
			H.append((T,P(S(R-U>>L,W-1)-(mut==3),0)))
		A=H[::-1]+A if D<0 else A+H
	assert N(A[B][0]+1==A[B+1][0]for B in B(C(A)-1));V=(A[0][0],[A for(B,A)in A])if A else G;O[B2][F]=V;return V
def pt_node_data(O,x,rem3):C=O[c];A=lambda k:-H(C[A][k]*x[A]for A in B(k+1,12));return E(x=BF(x),C2=A(2),c1b=A(1),c0b=A(0),rem3=rem3)
def pt_cands(O,nd,mut=0):
	B=mut;A,H,Q=k[Ai],k[By],k['EB'];C=O[c];I=nd[BD];R=I>>32;D=pt_e3(O,I>>H&(1<<32-H)-1,nd['rem3']>>Q,B==3 and 3);E=[];S=B if B<3 else 0
	if D is G:return E
	for(T,J)in h(D[1]):F=R+D[0]+T;K=nd['c1b']-C[2][1]*F;U=nd['c0b']-C[2][0]*F;L=K>>32;M=U-C[1][0]*L;N=K>>A&(1<<32-A)-1;P=M>>A&(1<<32-A)-1;E.append((F,(N,P,J),M>>32,L,pt_rows(O,N,P,J,S)))
	return E
def DZ(O,nd,mut=0):
	A=X()
	for(C,K,D,E,F)in pt_cands(O,nd,mut):
		for(G,H,I)in F:
			for J in B(H,I+1):A.add((C,E+G,D+J))
	return A
def pt_ball(O,x,e=0):
	D,A,V=O['d'],O[Ah],O[q];E,F,C=D[1],D[2],D[3];W=H(Fr((D[C+1]*x[C]+H(A[B][C]*x[B]for B in B(C+1,12)))**2,D[C]*D[C+1])for C in B(3,12));Y=E*F*C;G=(Fr(V)*(1+Fr(e,1<<64))-W)*Y//1;J=X()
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
def D5(O,x,t):
	C,F=O['d'],O[Ah];D=[t[2],t[1],t[0]]+BF(x[3:]);E=0
	for A in B(12):E+=Fr((C[A+1]*D[A]+H(F[B][A]*D[B]for B in B(A+1,12)))**2,C[A]*C[A+1])
	return E/O[q]
def pt_ch(O,x,k,rem):
	D=rem;A,R,G=O['d'],O[Ah],O[q];S,T,I=O[c],O[BC],O[A3];E=[]
	if A[k+1]>=G*A[k]:
		J=H(R[A][k]*x[A]for A in B(k+1,12));K=-J//A[k+1];L=G*A[k]*A[k+1];M=D*L
		for C in B(K-1,K+3):
			N=(1<<38)*(A[k+1]*C+J)**2
			if N<=M:E.append((C,-((N-M)//L)))
	else:
		F=-H(S[A][k]*x[A]for A in B(k+1,12));P=D4((D*T[k]>>64)+1)
		for C in B(F-I[k]-P+Cz-1>>32,(F+I[k]+P>>32)+1):
			Q=D3(O,k,w((C<<32)-F))
			if Q<=D:E.append((C,D-Q))
	return E
def D6(O,n,seed,tries=300):
	J=random.Random(seed);D=[];G=X()
	for L in B(tries):
		A=[0]*12;E=1<<38;H=1
		for I in B(11,2,-1):
			F=pt_ch(O,A,I,E)
			if not F:H=0;break
			K,E=J.choices(F,[A+1 for(B,A)in F])[0];A[I]=K
		if H and AR(A)not in G:
			G.add(AR(A));D.append(pt_node_data(O,A,E))
			if C(D)>=n:break
	return D
def C5(r):A=r[B9]/P(r[B8],1);B=r[s]/P(r[B7],1);C=(r['N']-r[j])/P(r[j],1);r[Bx]=E(rows=J(A,5),cands=J(B,5),extra=J(C,5),note='NOT production means (nodes drawn with child weight budget+1, not by their share of the level-3 nodes): the production-weighted factors are derived by pt_pop in part pt');return r
def BG(O,nodes,e,mut=0,kv=G):
	J=nodes;A=E(nodes=C(J),E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0)
	for B in J:
		F=pt_ball(O,B[u]);G=DZ(O,B,mut);L=pt_ball(O,B[u],e);I=pt_cands(O,B,mut);A[s]+=C(I);A[x]+=H(C(A[4])for A in I);A[B9]+=H(P(1,C(pt_pieces(A[4],kv)))for A in I);A[B7]+=C({A[0]for A in F});A[B8]+=C({A[:2]for A in F});A[j]+=C(F);A['N']+=C(G);A[AA]+=C(F-G);A[A9]+=C(G-L);A[Bw]+=not G
		for M in G-F:A[o]=P(A[o],K((D5(O,B[u],M)-1)*10**6))
	A[D]=A[AA]==0 and A[A9]==0 and A[j]>0;return C5(A)
def Da(O,nd):
	A=pt_ball(O,nd[u]);J=nd[u];C=0
	if not A:return 0
	D=[A[0]for A in A];E=[A[1]for A in A];F=[A[2]for A in A]
	for G in B(S(D)-1,P(D)+2):
		for H in B(S(E)-1,P(E)+2):
			for I in B(S(F)-1,P(F)+2):C+=((G,H,I)in A)!=(D5(O,J,(G,H,I))<=1)
	return C
R=[0]*40
F=[0,0,0,0]
CODEB=0x600000000000
STOPA=0x5ffffffffff0
AC=31232<<32
class Fault(A):0
class Ak(A):0
def BH(v):v&=M;return v-(1<<64)if v>>63 else v
def l(v):v&=y;return v-(1<<32)if v>>31 else v
class Db:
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
		if B is not G and A+n<=4096:return Cw.unpack_from(B,A)[0]if n==8 else Cx.unpack_from(B,A)[0]if n==4 else Cy.unpack_from(B,A)[0]if n==2 else B[A]
		D=C.chk(a,n,0)
		if D:return D(a)
		if B is G and A+n<=4096:return 0
		return C.rd(a,4096-A)|C.rd(a+4096-A,n-4096+A)<<8*(4096-A)
	def wr(D,a,n,v):
		A=a&4095;B=D.pg.get(a>>12);v&=(1<<8*n)-1
		if B is not G and A+n<=4096:
			if n==8:Cw.pack_into(B,A,v)
			elif n==4:Cx.pack_into(B,A,v)
			elif n==2:Cy.pack_into(B,A,v)
			else:B[A]=v
			return
		D.chk(a,n,1)
		while n:A=a&4095;C=S(n,4096-A);B=D.pg.setdefault(a>>12,DO(4096));B[A:A+C]=(v&(1<<8*C)-1).to_bytes(C,DP);v>>=8*C;a+=C;n-=C
MEM=Db()
EM=[]
Du={}
Dc={'||':lambda a,b:K(I(a or b)),'&&':lambda a,b:K(I(a and b)),'|':lambda a,b:a|b,'^':lambda a,b:a^b,'&':lambda a,b:a&b,'==':lambda a,b:K(a==b),'!=':lambda a,b:K(a!=b),'<':lambda a,b:K(a<b),'>':lambda a,b:K(a>b),'<=':lambda a,b:K(a<=b),'>=':lambda a,b:K(a>=b),'<<':lambda a,b:a<<b,'>>':lambda a,b:a>>b,'+':lambda a,b:a+b,'-':lambda a,b:a-b,'*':lambda a,b:a*b,'/':lambda a,b:a//b,'%':lambda a,b:a%b}
C6={'||':1,'&&':1,'==':2,'!=':2,'<':2,'>':2,'<=':2,'>=':2,'+':3,'-':3,'|':4,'&':4,'^':4,'*':5,'/':5,'%':5,'<<':5,'>>':5}
D7={}
def A6(e,sym):
	B=D7.get(e)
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
			while A[0]<C(D)and D[A[0]]in C6 and C6[D[A[0]]]>m:G=D[A[0]];A[0]+=1;H=E(C6[G]);B=(lambda a,b,g:lambda S:g(a(S),b(S)))(B,H,Dc[G])
			return B
		B=D7[e]=E(0)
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
	if t in(Bu,Bt):return 33 if d else 31
	return 32 if t in('sp','wsp')else K(t[1:])
AT={'eq':lambda:F[1],'ne':lambda:not F[1],'cs':lambda:F[2],'hs':lambda:F[2],'cc':lambda:not F[2],'lo':lambda:not F[2],'mi':lambda:F[0],'pl':lambda:not F[0],'vs':lambda:F[3],'vc':lambda:not F[3],'hi':lambda:F[2]and not F[1],'ls':lambda:not F[2]or F[1],'ge':lambda:F[0]==F[3],'lt':lambda:F[0]!=F[3],'gt':lambda:not F[1]and F[0]==F[3],'le':lambda:F[1]or F[0]!=F[3],'al':lambda:1}
C7={'eq':'ne','ne':'eq','cs':'cc','cc':'cs','hs':'lo','lo':'hs','mi':'pl','pl':'mi','hi':'ls','ls':'hi','ge':'lt','lt':'ge','gt':'le','le':'gt'}
D8='ldr x3, [x5]','ldr x3, [x5, x27]','ldr x3, [x5, x11]','ldr x3, [x5, x13]','ldr x3, [x5, x15]','ldr x3, [x5, x17]','ldr x3, [x5, x16]','ldr x3, [x5, x4]','ldr x3, [x5, x27, lsl #3]'
V={}
BI=[0]
def BJ(o,i,m):
	E=o[i]
	if E[0]==Y:
		F=K(E[1:],0)
		if i+1<C(o):F<<=K(o[i+1].split(Y)[1])
		F&=m;return lambda:F
	B=O(E)
	if i+1<C(o):
		D,A=(o[i+1].split()+['#0'])[:2];A=K(A[1:])
		if D==AQ:return lambda:R[B]<<A&m
		if D==Ag:return lambda:(R[B]&m)>>A
		if D==Af:G=l if m==y else BH;return lambda:G(R[B])>>A&m
		if D==Ae:return lambda:l(R[B])<<A&m
		if D==B6:return lambda:(R[B]&y)<<A&m
	return lambda:R[B]&m
def Al(o,k):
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
	G=O(B[1]);H=K(B[2].split(Y)[1])if C(B)>2 and Y in B[2]else 0;I=B[2].split()[0]if C(B)>2 else AQ
	if I==Ae:return lambda:R[A]+(l(R[G])<<H)&M
	if I==B6:return lambda:R[A]+((R[G]&y)<<H)&M
	return lambda:R[A]+(R[G]<<H)&M
def Dd(t,pc,A):
	m='emit address a';n='orr';o='and';p='cmn';q='subs';r='adds';s='sub';W=pc;D,AA,A3=t.partition(' ');B=split(A3)
	if A.sink and t=='ldadd x1, x0, [x2]':
		def J():
			B=R[2]&M;C=B-A2
			if C<0 or C&7 or C>>3>=Q.PROD_MA_MR:raise Fault(m)
			DD[0]=B
			if BI[0]:A=V.get(B,MEM.rd(PTB,8));V[B]=A+R[1]&M;R[0]=A
			else:A=MEM.rd(PTB,8);MEM.wr(PTB,8,A+R[1]&M);R[0]=A
		return J
	if A.sink and t=='str x0, [x2]':
		def J():
			B=R[2]&M;A=B-A2
			if A<0 or A&7 or A>>3>=Q.PROD_MA_MR:raise Fault(m)
			if BI[0]:V[B]=R[0]&M
			else:MEM.wr(PTB,8,R[0]&M)
		return J
	if t in D8 and A.sink:
		v=D8.index(t);A4=(As,27,11,13,15,17,16,4,27)[v];A5=3 if v==8 else 0
		def J(_rm=A4,_sh=A5):
			A=R[5]+(R[_rm]<<_sh if _rm is not As else 0)&M;B=A-U
			if B<0 or B&7 or B>>3>=Q.PROD_MB_MR:raise Fault('emit address b')
			EM.append((DD[0],A));R[3]=A
		return J
	if D in('b',Ar):
		if D==Ar and B[0]=='lat_sync_apply':
			def J():R[30]=CODEB+4*(W+1)
			return J
		def J():
			if D==Ar:R[30]=CODEB+4*(W+1)
			return A.pcof(B[0],W)
		return J
	if D[:2]=='b.':
		X=AT[D[2:]]
		def J():
			if X():return A.pcof(B[0],W)
		return J
	if D in(Bs,'cbnz'):
		H=O(B[0]);E=y if B[0][0]=='w'else M;h=D==Bs
		def J():
			if(R[H]&E==0)==h:return A.pcof(B[1],W)
		return J
	if D in(Br,B5):
		H=O(B[0]);S=K(B[1][1:],0);h=D==Br
		def J():
			if(not R[H]>>S&1)==h:return A.pcof(B[2],W)
		return J
	if D in('br',Bq,d):
		H=O(B[0])if B else 30
		def J():
			B=R[H]
			if D==Bq:R[30]=CODEB+4*(W+1)
			return A.ja(B)
		return J
	if D=='adr':
		I=O(B[0],1)
		def J():C=A.dadr(B[1]);R[I]=CODEB+4*A.pcof(B[1],W)if C is G else C
		return J
	if D=='nop':return lambda:G
	a=B[0][0]=='w'if B else 0;E=y if a else M;N=l if a else BH;S=32 if a else 64
	if D in('add',s,r,q,Bp,p):
		if D in(Bp,p):B=[Bt if a else Bu]+B;D=q if D==Bp else r
		I=O(B[0],1);H=O(B[1]);P=BJ(B,2,E);x=D[:3]==s
		if D[-1]!='s':
			if x:
				def J():R[I]=R[H]-P()&E
			else:
				def J():R[I]=R[H]+P()&E
			return J
		def J():
			A=R[H]&E;B=P()
			if x:C=A-B&E;F[2]=K(A>=B);F[3]=K(N(A)-N(B)!=N(C))
			else:C=A+B&E;F[2]=K(A+B>E);F[3]=K(N(A)+N(B)!=N(C))
			F[0]=C>>S-1;F[1]=K(C==0);R[I]=C
		return J
	if D in(o,n,'eor',Bo,'tst','bic'):
		if D=='tst':B=[Bt if a else Bu]+B;D=Bo
		I=O(B[0],1);H=O(B[1]);P=BJ(B,2,E);A6=D==Bo
		def J():
			A=R[H]&E;B=P();C=(A&B if D[:3]==o else A|B if D==n else A^B if D=='eor'else A&~B)&E
			if A6:F[0]=C>>S-1;F[1]=K(C==0);F[2]=F[3]=0
			R[I]=C
		return J
	if D=='mov':
		I=O(B[0],1)
		if B[1][0]==Y:e=K(B[1][1:],0)&E;return lambda:R.__setitem__(I,e)
		H=O(B[1]);return lambda:R.__setitem__(I,R[H]&E)
	if D in(AQ,Ag,Af,'ror')and B[2][0]==Y:
		I=O(B[0],1);H=O(B[1]);Z=K(B[2][1:],0)
		def J():A=R[H]&E;R[I]=A<<Z&E if D==AQ else A>>Z if D==Ag else N(A)>>Z&E if D==Af else(A>>Z|A<<S-Z)&E
		return J
	if D in('ubfx','sbfx','bfi','bfxil','ubfiz',Ae,B6):
		I=O(B[0],1);H=O(B[1])
		if D in(Ae,B6):return lambda:R.__setitem__(I,(l(R[H])if D==Ae else R[H]&y)&M)
		c=K(B[2][1:]);i=K(B[3][1:]);b=(1<<i)-1
		def J():
			A=R[H]&E
			if D=='ubfx':R[I]=A>>c&b
			elif D=='sbfx':B=A>>c&b;R[I]=(B-(1<<i)if B>>i-1 else B)&E
			elif D=='bfi':R[I]=(R[I]&E&~(b<<c)|(A&b)<<c)&E
			elif D=='bfxil':R[I]=(R[I]&E&~b|A>>c&b)&E
			else:R[I]=(A&b)<<c&E
		return J
	if D in('mul','madd','msub','mneg','umulh','smulh','umull','smull'):
		I=O(B[0],1);H=O(B[1]);L=O(B[2]);Z=O(B[3])if C(B)>3 else 31
		def J():
			if D=='umulh':R[I]=(R[H]&M)*(R[L]&M)>>64
			elif D=='smulh':R[I]=BH(R[H])*BH(R[L])>>64&M
			elif D=='umull':R[I]=(R[H]&y)*(R[L]&y)&M
			elif D=='smull':R[I]=l(R[H])*l(R[L])&M
			elif D=='madd':R[I]=R[Z]+(R[H]&E)*(R[L]&E)&E
			elif D=='msub':R[I]=R[Z]-(R[H]&E)*(R[L]&E)&E
			elif D=='mul':R[I]=(R[H]&E)*(R[L]&E)&E
			else:R[I]=-(R[H]&E)*(R[L]&E)&E
		return J
	if D in('csel',B4,Bn,'cneg','cset','cinc'):
		I=O(B[0],1)
		if D=='cset':H=L=31;X=AT[C7[B[1]]];D=B4
		elif D=='cinc':H=L=O(B[1]);X=AT[C7[B[2]]];D=B4
		elif D=='cneg':H=L=O(B[1]);X=AT[C7[B[2]]];D=Bn
		else:H=O(B[1]);L=O(B[2]);X=AT[B[3]]
		def J():
			if X():R[I]=R[H]&E
			else:R[I]=(R[L]+1 if D==B4 else-R[L]if D==Bn else R[L])&E
		return J
	if D in('sdiv','udiv'):
		I=O(B[0],1);H=O(B[1]);L=O(B[2])
		def J():
			C=R[H]&E;A=R[L]&E
			if D=='udiv':R[I]=C//A if A else 0
			else:F=N(C);B=N(A);R[I]=w(F)//w(B)*(1 if(F<0)==(B<0)else-1)&E if B else 0
		return J
	if D in(Bm,'mvn','orn','eon','negs'):
		I=O(B[0],1)
		if D in(Bm,'mvn'):P=BJ(B,1,E);return(lambda:R.__setitem__(I,-P()&E))if D==Bm else lambda:R.__setitem__(I,~P()&E)
		H=O(B[1]);P=BJ(B,2,E);return lambda:R.__setitem__(I,(R[H]&E|~P()&E if D=='orn'else R[H]&E^~P()&E)&E)
	if D in(AQ,Ag,Af,'ror'):
		I=O(B[0],1);H=O(B[1]);L=O(B[2])
		def J():A=R[H]&E;B=R[L]&S-1;R[I]=A<<B&E if D==AQ else A>>B if D==Ag else N(A)>>B&E if D==Af else(A>>B|A<<S-B)&E
		return J
	if D in('movz','movk'):
		I=O(B[0],1);e=K(B[1][1:],0);j=K(B[2].split(Y)[1])if C(B)>2 else 0
		if D=='movz':return lambda:R.__setitem__(I,e<<j&E)
		return lambda:R.__setitem__(I,R[I]&E&~(65535<<j)|e<<j)
	if D in('ccmp','ccmn'):
		H=O(B[0]);X=AT[B[3]];f=K(B[2][1:],0);A7=O(B[1])if B[1][0]!=Y else 0;A8=K(B[1][1:],0)&E if B[1][0]==Y else 0;A9=B[1][0]==Y
		def J():
			if X():
				A=R[H]&E;B=A8 if A9 else R[A7]&E
				if D=='ccmp':C=A-B&E;F[2]=K(A>=B);F[3]=K(N(A)-N(B)!=N(C))
				else:C=A+B&E;F[2]=K(A+B>E);F[3]=K(N(A)+N(B)!=N(C))
				F[0]=C>>S-1;F[1]=K(C==0)
			else:F[0]=f>>3&1;F[1]=f>>2&1;F[2]=f>>1&1;F[3]=f&1
		return J
	if D in('rbit','clz'):
		I=O(B[0],1);H=O(B[1])
		if D=='clz':return lambda:R.__setitem__(I,S-(R[H]&E).bit_length())
		return lambda:R.__setitem__(I,K(format(R[H]&E,'0%db'%S)[::-1],2))
	if D in('ldr','ldrh','ldrb','ldrsw','ldrsh','ldrsb','ldar','str','strh','strb'):
		H=4 if D=='ldrsw'else 2 if D[3:]in('h','sh')else 1 if D[3:]in('b','sb')else 4 if a else 8;I=O(B[0],D[0]=='l');T=Al(B,1)
		if D[0]=='l':
			z=D[3:5]=='sw'or D[3:5]=='sh'or D[3:5]=='sb'
			def J():
				A=MEM.rd(T(),H)
				if z and A>>8*H-1:A-=1<<8*H
				R[I]=A&E if not z else A&M
			return J
		def J():MEM.wr(T(),H,R[I])
		return J
	if D=='ldpsw':
		I=O(B[0],1);g=O(B[1],1);T=Al(B,2)
		def J():A=T();B=l(MEM.rd(A,4))&M;C=l(MEM.rd(A+4,4))&M;R[I]=B;R[g]=C
		return J
	if D in(BA,'stp'):
		H=4 if a else 8;I=O(B[0],D==BA);g=O(B[1],D==BA);T=Al(B,2)
		if D==BA:
			def J():A=T();B=MEM.rd(A,H);C=MEM.rd(A+H,H);R[I]=B;R[g]=C
			return J
		def J():A=T();MEM.wr(A,H,R[I]);MEM.wr(A+H,H,R[g])
		return J
	if D in('ldadd',Ct,'stadd'):
		if D=='ldadd':A0=O(B[0]);A1=O(B[1],1);T=Al(B,2);k=8 if B[0][0]==u else 4
		else:A0=O(B[0]);A1=33;T=Al(B,1);k=1 if D==Ct else 8 if B[0][0]==u else 4
		def J():A=T();B=MEM.rd(A,k);MEM.wr(A,k,B+R[A0]);R[A1]=B
		return J
	raise Fault('unsupported instruction: '+t)
De='b',Ar,'br',Bq,d,'adr',Bs,'cbnz',Br,B5
DA='add sub adds subs cmp cmn ccmp ccmn rbit clz sdiv udiv neg mvn orn eon movz movk and orr eor ands tst bic mov lsl lsr asr ubfx sbfx bfi bfxil ubfiz sxtw uxtw mul madd msub mneg umulh smulh umull smull csel csinc csneg cneg cset cinc ldr ldrh ldrb ldrsw ldrsh ldrsb str strh strb ldp ldpsw stp ld64b st64b ldadd stadd staddb b bl br blr ret b.cond cbz cbnz tbz tbnz adr nop'.split()
D9={}
class AU:
	def __init__(A,text,ext=(),sink=0,over=G,lazy=('RTOWER',),dl=('CHAFL',)):
		A.mac={};A.sym={};A.code=[];A.txt=[];A.sg=[];A.hits=[];A.lab={};A.alt=0;A.cs=G;A.ext=X(ext);A.nl={};A.dc={};A.cls={};A.sink=sink;A.over=over or{};A.lazy=lazy;A.dl=dl;A.lz={};A.lw=[];A.by=[];A.lp={};A.bp={};A.sc=0;A.nm={};A.nn={};A.labs=[];A.ct={};A.dq=[];A.used=X();A.mm={};A.fx=0;A.da={};A.pd=G;B=[]
		for D in text.split(CH)[0].split(B3):
			C=D.strip()
			if C[:6]==B1:B.append('@seg '+C.split()[1]);continue
			if C[:6]==A_:B.append('@end');continue
			E=D.split(Ad,1)[0].strip()
			if E:B.append(E)
		F=A.parse(B);A.sig=hash((repr(a(A.mac.items())),AR(A for A in B if A[0]=='.')));A.ex(F,{})
	def parse(K,L):
		Q='.irp';M='=';F=[];B=0
		while B<C(L):
			N=L[B];B+=1;E=N.split(G,1)[0];H=N[C(E):].strip()
			if E in(Bl,Bk,Q):
				I=B;A=0
				while 1:
					D=L[I].split(G,1)[0]
					if D in(Bl,Bk,Q,'.irpc'):A+=1
					elif D in('.endm','.endr'):
						if A==0:break
						A-=1
					I+=1
				O=K.parse(L[B:I]);B=I+1
				if E==Bl:R=split(H.replace(' ',',',1));K.mac[R[0]]=[(A.split(M)[0].split(':')[0],A.split(M)[1]if M in A else G,A.endswith(':vararg'))for A in R[1:]],O
				elif E==Bk:F.append(('r',H,O))
				else:S=split(H);F.append(('i',S[0],S[1:],O))
			elif E in(Ac,Bj,Cs):
				J=[(E,H,[])];A=0
				while 1:
					P=L[B];B+=1;D=P.split(G,1)[0]
					if D in(Ac,Bj,Cs):A+=1
					elif D=='.endif':
						if A==0:break
						A-=1
					elif A==0 and D=='.elseif':J.append((Ac,P[7:].strip(),[]));continue
					elif A==0 and D=='.else':J.append((Ac,'1',[]));continue
					J[-1][2].append(P)
				F.append(('c',[(A,B,K.parse(C))for(A,B,C)in J]))
			else:F.append(('l',N))
		return F
	def sub(A,l,env):
		if'\\'not in l:return l
		return W.sub('\\\\(\\w+)(\\\\\\(\\))?',lambda m:T(env.get(m.group(1),m.group(0))),l)
	def pure(A,d):
		D=A.nm.get(d)
		if D is G:A.nm[d]=0;B=A.mac[d][1];D=A.nm[d]=2 if C(B)==1 and B[0][0]=='l'and W.fullmatch('[\\w.$\\\\()]+:',B[0][1])else K(any(A.need(B)for B in B))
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
					if A6(D,A.sym)if G==Ac else(D in A.sym or D in A.lab)==(G==Bj):A.ex(I,e);break
			elif F=='r':
				for K in B(A6(A.sub(C[1],e),A.sym)):A.ex(C[2],e)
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
		if B=='.error':raise Cu('assembler .error: '+D)
		if B in('.set','.equ'):E,L=split(D);A.sym[E]=A.over[E]if E in A.over else A6(L,A.sym);A.fx+=1;return
		if B=='.altmacro':A.alt=1;return
		if B=='.noaltmacro':A.alt=0;return
		if B in(I,H)and A.pd and not A.sc:A.da[A.pd]=C(A.lw),C(A.by),C(A.dq);A.pd=G
		if B==I:
			if not A.sc:K=DQ.fullmatch(D);A.lw.append(K.groups()if K else A6(D,A.sym));A.fx+=1
			return
		if B==H:
			if not A.sc:A.by+=[A6(B,A.sym)for B in split(D)];A.fx+=1
			return
		if B[0]=='.'and B[-1]!=':'and not DR.match(l):return
		F=DT.match(l)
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
			if F and F[0]=='%'and A.alt:F=T(A6(F[1:],A.sym))
			B[K]=F
		if A.sc:
			L=A.pure(d)
			if L==2:A.labs.append(A.sub(H[0][1],B)[:-1])
			elif L:A.ex(H,B)
			return
		if d in A.dl:
			if A.pd:A.da[A.pd]=C(A.lw),C(A.by),C(A.dq);A.pd=G
			A.dq.append((d,AR(B.values()),A.alt));return
		if d in A.lazy:
			M=E(A.sym);D=A.sig,d,AR(B.items());I=D9.get(D)
			if I is G:
				A.sc=1;A.labs=[]
				try:A.ex(H,B)
				finally:A.sc=0;A.sym=E(M)
				I=D9[D]=A.labs
			S=[d,B,M,I,A.alt]
			for F in I:A.lz[F]=S
			return
		D=d,AR(B.values())
		if A.sc:A.ex(H,B);return
		N=A.mm.get(D)
		if N is not G:
			for O in N:A.addn((O,O.split(G,1)[0],A5))
			return
		U=A.fx;V=C(A.code);A.ex(H,B)
		if A.fx==U:A.mm[D]=A.txt[V:]
	def defl(A,n):
		A.fx+=1;A.pd=n
		if n.isdigit():A.nl.setdefault(K(n),[]).append(C(A.code))
		else:A.lab[n]=C(A.code);A.lp[n]=C(A.lw);A.bp[n]=C(A.by)
	def add(B,l):A=DU.sub(', ',DV.sub(' ',l));C=B.cls[l]=A,A.split()[0],'#'in A and any(not DW.fullmatch(A.strip())for A in DY.findall(A));B.addn(C)
	def addn(A,c):
		B,D,E=c
		if E and'#'in B:B=DX.sub(lambda m:Y+T(A6(m.group(1).strip(),A.sym)),B)
		if B not in A.dc or D in De or D[:2]=='b.':A.dc[B]=Dd(B,C(A.code),A)
		A.code.append(A.dc[B]);A.txt.append(B);A.sg.append(A.cs);A.hits.append(0);A.pd=G
	def unit(A,n):
		B,D,F,H,I=A.lz[n]
		for J in H:A.lz.pop(J,G)
		K,L,M=A.cs,A.sym,A.alt;A.cs='chain';A.alt=I;A.sym=E(F);A.sym['_gid']=C(A.code)
		try:A.ex(A.mac[B][1],D)
		finally:A.cs,A.sym,A.alt=K,L,M
	def pcof(A,n,at=G):
		if n in A.lab:return A.lab[n]
		B=W.fullmatch('(\\d+)([bf])',n)
		if B:D=A.nl[K(B.group(1))];return P(A for A in D if A<=at)if B.group(2)=='b'else S(A for A in D if A>at)
		if n in A.lz:A.unit(n);return A.lab[n]
		if n in A.ext:A.lab[n]=C(A.code);A.code.append(lambda:(A for A in()).throw(Ak(n)));A.txt.append('@halt '+n);A.sg.append(G);A.hits.append(0);return A.lab[n]
		raise Fault('undefined label '+n)
	def ja(B,a):
		if a==STOPA:raise Ak(d)
		A=a-CODEB
		if A<0 or A&3 or A>>2>=C(B.code):raise Fault('branch to non-code %x'%a)
		return A>>2
	def dadr(B,l):A=B.da.get(l);return G if A is G else AC+4*(A[0]+7*B.sym[z]*A[2])+A[1]
	def cte(A,f,ell,fam,n):
		B=f,ell,fam,n
		if B not in A.ct:
			F=BE(A for A in A.mac[Cr][1]if A[0]=='r');H=A.lw;A.lw=[];I=E(A.sym);J=A.alt;A.alt=A.dq[0][2];A.sym['_n']=n
			try:A.ex(F[2],E(f=T(f),ell=T(ell),fam=T(fam)))
			finally:D=A.lw;A.lw=H;A.sym=I;A.alt=J
			assert C(D)==1;A.ct[B]=D[0][0]if D[0]else G
		return A.ct[B]
	def run(D,start,stops=(),mx=4*10**6,hooks=G):
		I=stops;E=D.pcof(start);C=D.code;J=D.hits;H=[]
		for F in I:A=D.pcof(F);H.append((A,C[A]));C[A]=lambda n=F:(A for A in()).throw(Ak(n))
		for(F,N)in(hooks or{}).items():A=D.pcof(F);K=C[A];H.append((A,K));C[A]=lambda fn=N,o=K:(fn(),o())[1]
		try:
			try:
				for P in B(mx):J[E]+=1;L=C[E]();E=E+1 if L is G else L
			except Ak as M:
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
An=SPB+512
PTB=10485760
EBB=11534336
Ao=28672<<32
ORBA=65536
GCA=69632
C8=536870912
DS=131072
DC=73728
BK=73984
AV=74240
DIRB,AD,AW,AF,g,AG,A1,BL=1<<44,2<<44,3<<44,4<<44,5<<44,30720<<32,31744<<32,32256<<32
A2=1<<60
U=1<<62
DD=[0]
AH=26624<<32,27136<<32
BM=1
Ap={}
def pt_kv(A):B=A.sym;C=E(K=B[Bi],OFF=B[Cq],NMAXPOS=B[z],NULLSLOT=B[Bh],LASTADD=B[AP],SLOTN=B['SLOTN'],SPANK=B[AO],REGBYTES=B[Az]);C.update(Ap);return C
def pt_pieces(rows,kv):
	C=[];D=kv[z]-1
	for(E,A,B)in rows:
		if B-A<=D:C.append((E,A,B))
		else:
			while A<=B:F=B if B<A+D else A+D;C.append((E,A,F));A=F+1
	return C
def DE(O,rows,kv):
	A=kv;F,G=A['K'],A[Ay];H=pt_pieces(rows,A);I=[]
	for(J,(D,B,K))in h(H):
		E=B+G
		if not 0<=E<=F-3:E=G+B%3
		I+=[D*O[p][1]+B*O[p][0]&M,D*O[t][1]+B*O[t][0]&M,E+F*(K-B+(A[AP]if J==C(H)-1 else 0))+A[AO]*(D%3)]
	return I
def BN(A,fl,b,ph,sl,la,mut=0):
	C=fl,b,ph,sl,la,mut;D=A.__dict__.setdefault('pc',{})
	if C in D:return D[C]
	F=A.sym[z];E=(b>>ph|b<<3-ph)&7;J=A.lw[A.lp[Bg]+la][0]
	if mut==1:E=0
	G=A.by[A.bp[Cp]+E];I=H((~E&7)>>A%3&1 for A in B(sl+1))if sl<F else 0;D[C]=J if sl>=F or G==255 or not I else A.cte(fl,la,G,I);return D[C]
def pt_mem(O,A,fl=8,tmut=0):
	F=fl;D=pt_kv(A);J=A.sym;K=Q._add_st_f3;N=O[r];H=[AW+8];E=O['c5'];E.clear();I,P,S,L=J[A0],J[Ax],J[AN],J[AE];R,V,T,W=D[Az],D[AO],D['K'],D[AP];MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(AW,AW+(1<<36));MEM.add(PTB,PTB+4096);MEM.add(EBB,EBB+(1<<24));MEM.add(BL,BL+64);MEM.wr(BL+16,8,T*(D[Bh]+D[AP]))
	def X(ws):
		A=H[0]
		for(B,D)in h(ws):MEM.wr(A+8*B,8,D)
		H[0]+=8*C(ws);return A
	def U(s,n):
		A=0
		for C in B(n):A=K(A,s)
		return A
	def Y(u,c):A=[O[BB][K(u,U(N[1],(c+A)%3))]for A in B(3)];return A[0]*64+A[1]*8+A[2]
	def Z(a):
		A=a-DIRB>>3;B='d',A
		if B not in E:F=A&(1<<I)-1;G=A>>I&(1<<P)-1;H=A>>I+P;C=pt_rows(O,H,F,G);E[B]=X(DE(O,C,D))if C else BL
		return E[B]
	def a(a):
		D=a-AD>>3;F='e',D
		if F not in E:
			J,K=D>>L+1,D&(1<<L+1)-1;B=pt_e3(O,J,K)if J<1<<S and K<=1<<L else G;A=H[0]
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
		G,H=b(E,T);I,J=b(G,W);return CODEB+4*A.pcof(BN(A,F,C>>3*(2-B)&7,H%3,J,I,tmut))
	def e(a):A,B=b(a-AG>>3,729);return g+80*K(B,U(N[2],A))
	def f(a):A=a-AF>>1;B=(A+2048)//4096;C=A-4096*B;return 8+8*(3*(C%3)+B%3)
	MEM.add(DIRB,DIRB+(8<<2*I+P),Z);MEM.add(AD,AD+(8<<S+L+1),a);MEM.add(AH[F-8],AH[F-8]+512*R,d);MEM.add(g,g+58320,c);MEM.add(AG,AG+17496,e);MEM.add(A1-(1<<20),A1+(1<<20),lambda a:(a-A1>>1)%3*729);MEM.add(AF-(1<<28),AF+(1<<28),f)
def C9(O,S,p0=EBB):C='FR_S3';D='FR_S2';E='FR_S1';F='FR_S0';G='FR_MU';H,B,A=O[c],O[p],O[t];return[(S[G],H[2][1]),(S[G]+8,H[2][0]),(S[CW],B[1]),(S[CW]+8,A[1]),(S[Co],B[2]),(S[Co]+8,A[2]),(S['FR_E3'],AD),(S['FR_M3X'],A1),(S['FR_P2'],AG),(S['FR_MB'],AF),(S[F],7*A[0]),(S[F]+8,2*A[0]),(S[E],3*B[0]),(S[E]+8,3*A[0]),(S[D],9*A[0]),(S[D]+8,4*A[0]),(S[C],6*A[0]),(S[C]+8,5*A[0])]
def DB(O,x):
	A=0
	for C in B(3,12):
		for D in B(x[C]%3):A=Q._add_st_f3(A,O[r][C])
	return A
def pt_pk(O,base,x2,x1,x0):C=O['B'];A=[base[A]+x2*C[2][A]+x1*C[1][A]+x0*C[0][A]for A in B(12)];return G if Q._bad_f3(A)else(A2+8*Q._mr_pack_a(A[:6])&M,U+8*Q._mr_pack_b(A[6:])&M)
def Df(O,nd,kv,fl,p0=EBB):
	b=nd[u];N=[H(b[A]*O['B'][A][C]for A in B(3,12))for C in B(12)];G={};Q=I=J=R=K=0;S=pt_cands(O,nd);D=p0;T=[]
	for(U,g,V,W,c)in S:
		X=pt_pieces(c,kv);Q+=P(1,C(X))
		for(Y,Z,d)in X:
			A=0;E=0
			for a in B(3):
				if pt_pk(O,N,U,W+Y,V+Z+a)is As:E|=1<<a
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
def Dg(O,A,nd,fl=8,p0=EBB):
	z='ball';j='L3_D3';k='L3_AB';K=nd;A0=pt_kv(A);U=K[u];A1,b,d=O[c],O[p],O[t];S=A.sym
	for A3 in[A for A in MEM.pg if A<<12<AW]:del MEM.pg[A3]
	for A4 in B(C(R)):R[A4]=0
	EM.clear();A.clear();F=lambda a,v:MEM.wr(a,8,v&M);F(An+S[k],O['A0']+H(U[A]*b[A]for A in B(4,12)));F(An+S[k]+8,O['B0']+H(U[A]*d[A]for A in B(4,12)));F(An+S[j],b[3]);F(An+S[j]+8,d[3])
	for(A6,A7)in C9(O,S,p0):F(SPB+A6,A7)
	F(SPB+480,19088743);F(EBB,A2);F(EBB+24,0);MEM.wr(SPB+S[Bf],2,DB(O,U));F(PTB,p0);R[17]=PTB;R[26]=b[0];R[27]=d[0];R[28]=DIRB;R[29]=A1[1][0]&M;R[0]=U[3]&M;R[2]=K[BD]&M;R[6]=K['rem3'];R[7]=K['c1b']&M;R[4]=K['c0b']&M;R[30]=An;R[32]=SPB;W,D,L,V,l,A9,AA,AC,m=Df(O,K,A0,fl,p0)
	try:Y=A.run('pt_handoff3',mx=3*(40+31*D+6*L+V)+2000);n=''
	except Fault as AD:Y=Aw;n=T(AD)
	P={}
	for o in EM:P[o]=P.get(o,0)+1
	Z=A.hits;e=A.txt;f=H(B for(A,B)in zip(e,Z)if A[0]!='@');q=Z[A.lab[Cn]]-1;r=H(B for(A,B)in zip(e,Z)if A=='br x8');J=Dh(A);a=A.counts();s=a.get('chain',0)+a.get(Cm,0)+a.get(AM,0)+a.get('pt_flush_sync',0);g=Q.HT_NEW;h=v=0
	if Y!=Aw and K.get(z)is not G:AE=[H(U[A]*O['B'][A][C]for A in B(3,12))for C in B(12)];w={AF for A in K[z]if(AF:=pt_pk(O,AE,A[0],A[1],A[2]))};h=C(w-X(P));v=C(X(P)-w)
	AG=C(EM);AH=s-J[AL]*(L-D)-J[Be]*D;x=H(B for(A,B)in zip(e,Z)if A=='sub x3, x0, #8, lsl #12');y=AH==(5 if fl==9 else 4)*AG+m+15*x
	try:i=MEM.rd(PTB,8)==A9 and N(MEM.rd(A,8)==4089 and MEM.rd(A+8,8)==19088743 for A in AA)
	except Fault:i=A5
	AI=Y==AB and P==W and h==0 and i and y and x==l and q==D and r==L and f==J['pre']+(J[Bv]+J[AL])*D+J[AL]*(L-D)+J[Be]*D+V and s==V+J[AL]*(L-D)+J[Be]*D and f==g[A8]-BM+g[AK]*D+g[AJ]*L+V;return E(ok=I(AI),end=Y,fault=n,leaves=C(EM),want=H(W.values()),cands=D,rows=L,E=V,flushes=l,rows_emitting=AC,rows_skip=m,ident=I(y),dyn=f,c_run=q,R_run=r,ball_missing=h,state_ok=I(i),extras=v,mismatch=0 if P==W else C(X(P.items())^X(W.items())))
def Dh(A):
	if hasattr(A,'sh'):return A.sh
	B=lambda g:H(1 for A in A.sg if A==g);D=A.lab[Cn];C=D
	while not A.txt[C].startswith(B5):C+=1
	A.sh=E(hand=B(Cl)+B(Ck)+B(Cj),sent=C-D+1,exit=B(Bd),node=B(Ab),row=B(Aa),last=B(AM));A.sh['pre']=A.sh[Bc]+A.sh['sent']+A.sh['exit'];return A.sh
def Z(O,A,nodes,fl=8,tmut=0,p0=EBB,keep=0,stop=0):
	pt_mem(O,A,fl,tmut);B=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,E=0,dyn=0,faults=0,bad=0,flushes=0,ball_missing=0,rows_emitting=0,rows_skip=0,flavour=fl)
	for G in nodes:
		C=Dg(O,A,G,fl,p0);B[v]+=1;B[D]+=C[D];B[e]+=not C[D];B['faults']+=C['end']==Aw
		for F in(B_,s,x,j,Bb,Av,'ball_missing',Cv,Ba):B[F]+=C[F]
		if not C[D]and Ci not in B:B[Ci]=C
		if keep:B.setdefault('runs',[]).append(C)
		if stop and not C[D]:break
	A.use();B[D]=B[e]==0 and B[v]>0;return B
DG,DH,DI,m,STKB=1879048192,1895825408,1912602624,1929379840,1946157056
def DF(O,u,c):
	D=Q._add_st_f3;E=O[r];A=[]
	for F in B(3):
		C=0
		for G in B((c+F)%3):C=D(C,E[1])
		A.append(O[BB][D(u,C)])
	return A[0]*64+A[1]*8+A[2]
def pt_bmem(O,A,fl=8,cell=(0,1),bins=(0,1),add=0):
	B=A.sym;F,G,H,I=B[A0],B[Ax],B[AN],B[AE]
	if not add:MEM.reg=[];MEM.pg={}
	for(E,C)in((ORBA,16384),(STKB,8192),(C8,B['S_SIZE']+8192),(AW,1<<36),(DIRB,8<<2*F+G),(AD,8<<H+I+1),(g,58320),(AG,17496),(A1-(1<<20),2<<20),(DG,65536),(DH,1<<19),(DI,4096),(m,4194304)):MEM.add(E,E+C)
	MEM.add(Ao,Ao+(8<<40),lambda a:D4((a-Ao>>3)+1));J=lambda n,v:MEM.wr(ORBA+B[n],8,v&M)
	for(C,D)in((BZ,O[A3][1]),('O_EK1',O[B0][1]),('O_GW0',O[BC][0]),('O_MU10',O[c][1][0]),('O_K0',O[A3][0]),('O_DA1',O[p][1]),('O_DB1',O[t][1]),('O_LUT',Ao),('O_DA0',O[p][0]),('O_DB0',O[t][0]),('O_MU21',O[c][2][1]),('O_MU20',O[c][2][0]),('O_DA2',O[p][2]),('O_DB2',O[t][2]),('O_K2',O[A3][2]),('O_EK2',O[B0][2]),('O_AE0',O[r][0]),('O_AE1',O[r][1]),('O_AE2',O[r][2]),('O_FLAV',fl-8),('O_A0',O['A0']),('O_B0',O['B0']),('O_PTRS',PTB),('O_PTR0',EBB),('O_DIR',DIRB),('O_E3',AD),('O_ARENA',AW),('O_REC',g),('O_P2',AG),('O_EMPTY',AV),('O_EMPTY3',BK),('O_SCR',C8),('O_GLB',GCA),('O_SENT',DC),('O_CELL0',cell[0]),('O_CELL1',cell[1]),('O_BIN0',bins[0]),('O_BIN1',bins[1])):J(C,D)
	for(C,D)in(('G_M3X',A1),('G_MB',AF),('G_TB8',AH[0]),('G_TB9',AH[1]),('G_LANE',DG),('G_SOFL',DH),('G_BAD',DI),(C1,m)):MEM.wr(GCA+B[C],8,D)
def AI(A,lab,x0=0,x1=0,stops=(),hooks=G):
	for D in B(C(R)):R[D]=0
	R[28]=ORBA;R[30]=STOPA;R[32]=STKB+4096;R[0]=x0;R[1]=x1;return A.run(lab,stops=stops,hooks=hooks)
def Di(kv,p):
	A=[]
	for C in B(1200):
		A+=[MEM.rd(p,8),MEM.rd(p+8,8),MEM.rd(p+16,8)];p+=24
		if A[-1]%kv[AO]//kv['K']>=kv[AP]:return A
def pt_pair_cost(O,A,f1,bp):
	F=pt_kv(A);Q=A.sym;G=1<<Q[A0];e=Q[Ai];B=pt_geo(O,f1,bp);R=H(1 for(A,B,B)in B if A<=0);f=C(B)-R;T=C(B);I=E(pair_init=38,gen_neg=34*R+7,gn_to_gp=22,gen_pos=34*f+7)
	if not B:I.update(pair_post=14,pair_empty=1+3*(G//2)+2);return I
	g=not(S(B for(A,B,A)in B)>>32>=-F[Ay]and P(B for(A,A,B)in B)>>32<=F['K']-4-F[Ay]);U={0}
	for(l,D,i)in B:
		for j in(D,i):
			V=G-(j>>e&G-1)
			if V<=G-1:U.add(V)
	D=a(U);k=C({A>>3 for A in D if A});W=J=X=Y=0
	for(Z,b)in h(D):
		K=(D[Z+1]if Z+1<C(D)else G)-b;L=pt_rows(O,f1,b,bp);c=pt_pieces(L,F);M=C(L);W+=8+(K&1)+2+(3*(K>>1)if K>>1 else 0)+2;J+=2
		if not g:J+=1+17*M+11*(T-M)
		else:
			N={}
			for(d,m,n)in c:N[d]=N.get(d,0)+1
			X+=H(11+17*A for A in N.values())+11*(T-M)+6*H(1 for(B,A,C)in c if not 0<=A+F[Ay]<=F['K']-3)
		Y+=7 if L else 4
	I.update(pair_post=19,bp_scan=5*(G//8)+2*k+8*(C(D)-1),pair_arr_init=9,pair_arr=W+3,rows_fast=J,rows_slow=X,rows_post=Y);return I
def BO(O,A,keys,fl=8,stop=0):
	P=A.sym;I=pt_kv(A);L=P[A0];U=P[Ax];pt_bmem(O,A,fl);C=E(cases=0,bad=0,arrays=0,instr=0,count_dev=0,slow_pairs=0,empty_pairs=0)
	if AI(A,Ch)!=d:C[e]+=1
	if[MEM.rd(AV,8),MEM.rd(AV+8,8),MEM.rd(AV+16,8)]!=[0,0,I['K']*(I[Bh]+I[AP])]or MEM.rd(BK,8)!=0 or MEM.rd(BK+8,4)!=1<<31 or MEM.rd(DC,4)!=1<<31:C[e]+=1;C['empty_init_bad']=1
	for(F,G)in keys:
		A.clear();V=AI(A,'pt_pair',F,G);J=A.counts();C[C2]+=1;K=V==d;C['instr']+=H(J.values())
		try:
			for Q in B(1<<L):
				R=pt_rows(O,G,Q,F);M=MEM.rd(DIRB+8*(G<<L+U|F<<L|Q),8);W=DE(O,R,I);C['arrays']+=1;K&=M==AV if not R else M!=AV and Di(I,M)==W
				if stop and not K:break
			N=pt_pair_cost(O,A,G,F);S={A:(J.get(A,0),N.get(A,0))for A in X(J)|X(N)if J.get(A,0)!=N.get(A,0)}
			if S:C[Am]+=1;C.setdefault(Cg,(F,G,S))
			C['empty_pairs']+=not pt_geo(O,G,F);C[Cf]+=J.get('rows_slow',0)>0
		except Fault as Y:K=A5;C[Aw]=T(Y)
		C[e]+=not K
		if stop and(not K or C[Am]):break
	A.use();C[D]=C[e]==0 and C[Am]==0 and C[C2]>0;return C
def CA(O,A,cells,bins,fl=8):
	V='cells';K=bins;W=A.sym;c=W[A0];Y=W[AE];F=E(cells=0,bad=0,lists=0,empty=0,instr=0,count_dev=0);f=(1<<Y)+1;K=a(X(K)|{0,f-1});j=pt_kv(A)
	for N in cells:
		pt_bmem(O,A,fl,cell=(N,N+1));AI(A,Ch);g=iter(K[1:]);k=[0]
		def h():
			A=BE(g,G)
			if A is not G:R[7]+=8*(A-1-R[9]);R[9]=A-1
		A.clear();i=AI(A,'pt_e3_build',hooks={'.Le3_nx':h});Q=A.counts();F[V]+=1;S=i==d;F['instr']+=H(Q.values());Z=0;J=E(e3_build_cell=21,e3_cell=16,e3_cell_neg=1089,e3_cell_mid=2,e3_cell_pos=1080,e3_cell_end=5,e3_build_bin=0,e3_build_cand=0,e3_build_list_end=0,e3_build_empty=0,e3_build_next=3*C(K)+7+3)
		for b in K:
			L=pt_e3(O,N,b);P=C(L[1])if L else 0;T=MEM.rd(AD+8*(N<<Y+1|b),8);F['lists']+=1
			if not L:S&=T==BK;J[Ce]+=15;J['e3_build_empty']+=1;F['empty']+=1
			else:S&=MEM.rd(T,8)==L[0]&M and[MEM.rd(T+8+4*A,4)for A in B(P+1)]==[A<<c for A in L[1]]+[1<<31];J[Ce]+=20+5*(P-Z);J['e3_build_cand']+=9*P;J['e3_build_list_end']+=6
			Z=P
		U={A:(Q.get(A,0),B)for(A,B)in J.items()if Q.get(A,0)!=B};F[Am]+=I(U)
		if U:F.setdefault(Cg,U)
		F[e]+=not S
	A.use();F[D]=F[e]==0 and F[Am]==0 and F[V]>0;return F
def CB(O,A,fl=8,only=3):
	M=A.sym;G=Q._add_st_f3;P=O[r];pt_bmem(O,A,fl);A.clear();S=E(bad=0)
	for X in B(C(R)):R[X]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;D=A.run('pt_wheel_static')==d
	for Y in('pt_bms_build','pt_rec_build','pt_p2_build'):D&=AI(A,Y)==d
	D&=N(MEM.rd(C8+M['S_BMS']+A,1)==O[BB][A]for A in B(729));J=[]
	for F in B(729 if only&1 else 0):
		T=[MEM.rd(g+80*F+8*A,8)for A in B(10)];J.append(T[0]==g+80*G(F,P[2]))
		for U in B(3):J+=[T[1+3*U+A]==AH[fl-8]+DF(O,F,U)*M[Az]+8*A for A in B(3)]
	D&=N(J)
	for V in B(3 if only&2 else 0):
		for F in B(729):
			L=0
			for Z in B(V):L=G(L,P[2])
			D&=MEM.rd(AG+8*(V*729+F),8)==g+80*G(F,L)
	W=A.counts();A.use();S.update(ok=I(D),instr=H(W.values()),counts=E((A,W.get(A,0))for A in('wheel_static','ladd','bms_build','rec_build','p2_build')),bad=K(not D));return S
def CC(O,A):
	F=A.sym;pt_bmem(O,A);D=F[Cd];B=[]
	for(G,H,I)in((BZ,D,0),(BZ,D+1,1),('O_EK1',(1<<39)-1,3),('O_EK2',(1<<39)-1,5),('O_GW0',1<<63,4)):pt_bmem(O,A);MEM.wr(ORBA+F[G],8,H);AI(A,Cc);B.append(R[0]==I)
	pt_bmem(O,A);AI(A,Cc);B.append(R[0]==0);return E(ok=N(B),cases=C(B),CHK_K1=D)
def CD(A,rows=6,only=3):
	J=rows;F=only;K=A.sym;G=K['M3XR'];O=K['MBT0'];MEM.reg=[];MEM.pg={};P=AF-2*(4096*O+2048);D=1;A.clear()
	for(Q,L)in((GCA-4096,16384),(STKB,8192),(A1-2*G-256,4*G+512),(m,4194304),(P,J*8192+4096)):MEM.add(Q,Q+L)
	for(L,S)in(('G_M3X',A1),('G_MB',AF),(C1,m)):MEM.wr(GCA+K[L],8,S)
	for M in B(C(R)):R[M]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA
	if F&1:D&=A.run('pt_m3x_build')==d and N(MEM.rd(A1+2*A,2)==A%3*729 for A in B(-G,G))
	if F&2:
		for M in B(C(R)):R[M]=0
		R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;D&=A.run('pt_mb_build',stops=(C3,))==C3;D&=N(MEM.rd(m+2*(4096*A+C),2)==8+8*(3*((C-2048)%3)+A)for A in B(3)for C in B(4096));R[10]=J;D&=A.run(C3)==d;D&=N(MEM.rd(P+2*(4096*A+C),2)==8+8*(3*((C-2048)%3)+(A-O)%3)for A in B(J)for C in B(4096))
	T=A.counts();A.use();return E(ok=I(D),instr=H(T.values()),m3x_entries=2*G if F&1 else 0,mb_blocks_entries=12288 if F&2 else 0,mb_copy_rows=J if F&2 else 0)
def Dj(O,A,npairs=10,ncells=2,nbins=24,seed=1):
	U=npairs;I=A.sym;V,P,W,Q=I[A0],I[Ax],I[AN],I[AE];K=random.Random(seed);F=[]
	for a in B(U):b=K.randrange(1<<V);c=K.randrange(1<<P);F.append(H(pt_pair_cost(O,A,b,c).values())+8)
	L=H(F)/C(F);d=H((A-L)**2 for A in F)/(C(F)-1)/C(F);D=[]
	for a in B(ncells):
		X=K.randrange(1<<W);e=[K.randrange((1<<Q)+1)for A in B(nbins)];R=[]
		for f in e:G=pt_e3(O,X,f);Y=C(G[1])if G else 0;R.append(19 if not Y else 29+9*Y)
		G=pt_e3(O,X,1<<Q);D.append(2216+(1<<Q)*H(R)/C(R)+5*(C(G[1])if G else 0)+0)
	S=H(D)/C(D);g=H((A-S)**2 for A in D)/(C(D)-1)/C(D)if C(D)>1 else .0;M=1<<V+P;N=1<<W;T=120811+8*(1<<P)+7+M*L+N*S;Z=(M*M*d+N*N*g)**.5;return E(pairs_sampled=U,mean_pair=J(L),est=J(T),se=J(Z),pair_part=J(M*L),e3_part=J(N*S),log2_est=J(log2(T),3),log2_bound=J(log2(T+3*Z),3))
def Dk(O,A):
	D=A.sym;pt_bmem(O,A);MEM.add(SPB-4096,SPB+8192)
	for G in B(C(R)):R[G]=0
	R[28]=ORBA;R[30]=STOPA;R[32]=SPB;MEM.wr(SPB+D[Bf],2,4660);F=A.run('pt_frame_init')==d;F&=N(MEM.rd(SPB+A,8)==B&M for(A,B)in C9(O,D))and MEM.rd(SPB+D[Bf],2)==0;F&=[R[16],R[17],R[26],R[27],R[29],R[28]]==[Ao,PTB,O[p][0],O[t][0],O[c][1][0]&M,DIRB];A.use();return E(ok=I(F),slots=C(C9(O,D))+1)
Aq=29184<<32,29440<<32
def BP(A,fl=8,regs=(5,300),full=1):
	V=regs;O=full;G=fl;F=A.sym;P=F[z];K=F[Bi];D=F['SLOTN'];Q=F[Az];Y={};MEM.reg=[];MEM.pg={};l=28*P+2;S=AC+4*l;J=1;L=lambda l:Y.setdefault(l,C(Y)+1)
	def n(a):
		B=a-AC>>2
		if B>=28*P:return 4*L(A.lw[A.lp[Bg]+B-28*P][0])
		C,E=b(B,P);C,F=b(C,7);G,H=b(C,2);D=A.cte(8+G,H,F,E+1);return 4*L(D)if D else 0
	MEM.add(AC,S,n);MEM.add(S,S+16,lambda a:A.by[a-S])
	for(Z,W)in((GCA-4096,16384),(STKB,8192),(m,4194304),(Aq[0],512*Q),(Aq[1],512*Q)):MEM.add(Z,Z+W)
	for(W,o)in((C1,m),('G_TB8',Aq[0]),('G_TB9',Aq[1])):MEM.wr(GCA+F[W],8,o)
	for M in B(C(R)):R[M]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;R[1]=G-8;A.clear();a=Cb if O else'pt_tb_fb';J&=A.run('pt_tb_build',stops=(a,))==a;X=random.Random(G)
	for N in B(8):
		for c in B(2):
			for d in B(D):J&=MEM.rd(m+8*((N*2+c)*D+d),8)==AC+4*L(BN(A,G,N,0,d,c))
	e=0
	if O:
		for N in B(8):
			for M in B(2*D):
				for T in(0,X.randrange(K),X.randrange(K),K-1):J&=MEM.rd(m+65536+8*((N*2*D+M)*K+T),8)==AC+4*L(BN(A,G,N,T%3,M%D,M//D));e+=1
		f,p=R[0],R[1]
		for U in V:
			g=[0]
			def q():
				g[0]+=1
				if g[0]==1:R[5]=U;R[0]=f+U*Q
				else:raise Ak(Ca)
			R[0]=f;R[1]=p;J&=A.run(Cb,hooks={'.Lrg_r':q})==Ca
			for h in B(3):
				r=U>>3*(2-h)&7
				for s in B(800):i=X.randrange(F[AO]);j,T=b(i,K);J&=MEM.rd(Aq[0]+U*Q+8*(h*F[AO]+i),8)==AC+4*L(BN(A,G,r,T%3,j%D,j//D))
	k=A.counts();A.use();return E(ok=I(J),instr=H(k.values()),counts=E((A,k.get(A,0))for A in('tb_driver','tb_chb3','tb_fb','tb_regions')),chb3_entries=16*D,fb_entries_checked=e,regions=BF(V)if O else[],region_entries_checked=2400*C(V)if O else 0,flavour=G)
CE=K(J(1764*389.**2*SB.G_SC))
def AX(txt,seg=G,mac=G):
	H=W.compile(CZ);E=[];C=G;D=0
	for F in txt.split(B3):
		A=F.strip()
		if A[:6]==B1:C=A.split()[1];continue
		if A[:6]==A_:C=G;continue
		if A.startswith('.macro '):D=A.split()[1]
		elif A=='.endm':D=0
		B=F.split(Ad,1)[0].rstrip()
		if(seg and C==seg or mac and D==mac)and B.strip()and not B.endswith(':')and not B.strip().startswith('.')and H.match(B):E.append(B.strip())
	return E
def DJ(txt):
	F=W.compile(CZ);C={};A=G
	for E in txt.split(B3):
		D=E.strip()
		if D[:6]==B1:A=D.split()[1];C.setdefault(A,0);continue
		if D[:6]==A_:A=G;continue
		B=E.split(Ad,1)[0].rstrip()
		if A is G or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if F.match(B):C[A]+=1
	return C
def BQ(d,fn='kernels_pt.s',txt=G,H=G):
	L=txt;H=H or Q.HT_NEW;C=(L if L is not G else Aj.ko(d+'/'+fn).read()).split(CH)[0];B=DJ(C);M=Q.count_kernel_segments(d+'/'+fn)if L is G else G;S=AX(C,Ab);O=1+BE(A for(A,B)in h(S)if B.startswith(B5));P=B[Cl]+B[Ck]+B[Cj];A=E(row=B[Aa],node_L2=B[Ab],last_tail=B[AM],node=B[Ab]+B[AM],hand_segments=P,sentinel=O,exit=B[Bd],jump_in=BM,hand=BM+P+O+B[Bd],empty_patch=B[Ab]+B[Aa]+B[AM]);A[CY]=AX(C,mac='ROWDISP')==AX(C,Aa)and AX(C,AM)==['b .Lp_top2']and AX(C,Cm)==AX(C,Aa)and CX in C;F=J=0
	for R in Aj.ko(d+CV):
		K=R.strip()
		if K.startswith(B1):J=K.split()[1]=='body_3';continue
		if K.startswith(A_):J=0
		if J and K.startswith('stp x6, x7, [sp, #336]'):F=1
		if J and F and W.match('\\s+[a-z][a-z0-9.]*\\b',R.split(Ad,1)[0].rstrip()):F+=1
	A[BY]=F-1 if F else 0;A[CU]=Q.fp_prices_from_kernels(d+CV)[0][2]-A[BY]+A[Bc];A[CT]=M is G or N(M.get(A,0)==B for(A,B)in B.items());A['charged']=E(row=H[AJ],cand=H[AK],hand=H[A8],source='v20_lat_b2.HT_NEW');A[D]=I(A[AL]==H[AJ]and A[Bv]==H[AK]and A[Bc]==H[A8]and A['empty_patch']==A[Bv]+A[AL]and A[BY]==Q.PT_OLD_HAND and A[CU]==Q.FP_CL[2]-Q.PT_OLD_HAND+H[A8]and A[CT]and A[CY]);A['segment_ops']={A:B for(A,B)in a(B.items())if A[:2]in('ha','no','ro','l3','nu')};return A
def Dl(t,old,new,n=1):A=old;assert t.count(A)==n,A;return t.replace(A,new)
Dm=('node_L2: wrong ubfx field of f1 (directory key)',L,' ubfx x2, x21, #CW, #NF\n',' ubfx x2, x21, #(CW+1), #NF\n'),('hand-off: msub -> madd (sign of the level-1 centre)',L,' msub x21, x11, x3, x7\n',' madd x21, x11, x3, x7\n'),('node_L2: C1 recurrence with the wrong sign',L,' sub x21, x21, x2\n sub x22, x22, x8\n',' add x21, x21, x2\n sub x22, x22, x8\n'),('node_L2: c0 recurrence uses MU21 instead of MU20 (wrong recurrence register)',L,' sub x22, x22, x8\n',' sub x22, x22, x2\n'),('node_L2: node base built from the wrong register',L,' madd x24, x3, x8, x20\n',' madd x24, x3, x8, x23\n'),('node_L2: directory index f1 field one bit too high (wrong key bit)',L,' bfi x6, x2, #DIRF1SH, #NF\n',' bfi x6, x2, #(DIRF1SH+1), #NF\n'),('node_L2: t0 = d0 >> 31 (wrong asr)',L,' asr x5, x8, #32\n',' asr x5, x8, #31\n'),('hand-off: wheel state of the prefix (U3) ignored',L,' ldrh w8, [sp, #FR_U3]\n',' mov x8, xzr\n'),('chain tails swapped (last <-> non-last)',L,' .if \\ell == 0\n ROWDISP\n',' .if \\ell == 1\n ROWDISP\n'),('wrong chain tail: the last chain branches to the row dispatch',L,CX,' b .Lp_row\n .endif\n .endm\n .macro LBLT'),('chain advance ADV9: x5 advances by 3*DB0 instead of 9*DB0 (wrong stride)',CG,' add x5, x5, x14\n',' add x5, x5, x13\n'),('chain family map (famof_tab): masks 4 and 5 swapped (wheel pattern)',L,' .byte 0, 4, 2, 6, 1, 5, 3, 255\n',' .byte 0, 4, 2, 6, 5, 1, 3, 255\n'),('chain-start table CHAFAM: family-1 mapped to family-2 tower',L,' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 1, %_n\n',' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 2, %_n\n'),('E9 flush stub: pointer reset one word short (E9, forced flush)',BX,' add x0, x3, #56\n str x0, [x2]\n',' add x0, x3, #8\n str x0, [x2]\n'),('builder: LUT index +1 (T[i] convention off by one)',AZ,' umulh x4, x3, x22\n ldr x4, [x24, x4, lsl #3]\n',' umulh x4, x3, x22\n add x4, x4, #1\n ldr x4, [x24, x4, lsl #3]\n',2),('builder: BL initial value loses its -1 (outward rounding)',AZ,' sub x5, x27, x2\n sub x5, x5, #1\n mov x3, #CELLW',' sub x5, x27, x2\n mov x3, #CELLW'),('builder: row key adds n0 instead of lo',AZ,' madd x6, x7, x12, x6\n add x6, x6, x2\n stp x4, x5, [x22], #16\n',' madd x6, x7, x12, x6\n add x6, x6, x7\n stp x4, x5, [x22], #16\n'),('builder: dropped null row (shared empty entry loses the last flag)',AZ,' mov x3, #(KKEY*(NULLSLOT+LASTADD))\n str x3, [x2, #16]\n',' mov x3, #(KKEY*NULLSLOT)\n str x3, [x2, #16]\n'),('builder: E3 list bin index shift PB+1','t3e',' lsr x2, x2, #PB\n cmp x2, x25\n',' lsr x2, x2, #(PB+1)\n cmp x2, x25\n'),('builder: wheel record block c=1 mixes the masks',BW,' lsl x2, x23, #6\n add x2, x2, x24, lsl #3\n add x2, x2, x22\n',' lsl x2, x23, #6\n add x2, x2, x22, lsl #3\n add x2, x2, x24\n'),('builder: P2 multiple of AE2 for c2=1,2 swapped',BW,' csel x7, x8, x9, eq\n',' csel x7, x9, x8, eq\n'),('builder: rec_build region base always from the emit8 table (flavour ignored)','t3w9',' ldr x15, [x3, x2, lsl #3]\n',' ldr x15, [x3]\n'),('gate: EK2 comparison inverted',n,' mov x0, #5\n b.lo .Lck_ret\n',' mov x0, #5\n b.hs .Lck_ret\n'),('row dispatch: key load advances 16 bytes',L,'.Lp_row:\n ldp x2, x5, [x19], #16\n ldr x9, [x19], #8\n','.Lp_row:\n ldp x2, x5, [x19], #16\n ldr x9, [x19], #16\n'),('global: M3X table value step 728 instead of 729','t3g1',' add x5, x5, #729\n cmp x5, #2187\n',' add x5, x5, #728\n cmp x5, #2187\n'),('global: MB table increment 8 instead of 24','t3g2',' add x6, x6, #24\n sub x8, x6, #72\n',' add x6, x6, #8\n sub x8, x6, #72\n'),('global: chain table region block r=2 copies the b1 block','t3t2',' csel x10, x8, x10, eq\n',' csel x10, x7, x10, eq\n'),('gate: K1 limit raised by 64',n,' mov x2, #CHK_K1\n',' mov x2, #(CHK_K1+64)\n'),('hand-off count off by one (an extra instruction in handoff3a)',Au,' ldr x13, [sp, #FR_E3]\n',' nop\n ldr x13, [sp, #FR_E3]\n'),('candidate price 26 -> 27 (an extra instruction in node_L2)',Au,' ldr w6, [x10], #4\n tbnz w6, #31, .Lp_exit',' nop\n ldr w6, [x10], #4\n tbnz w6, #31, .Lp_exit')
def Dn(d,O,nodes,keys,cells,bins,e,n1,fl_nodes=G):
	W=fl_nodes;R=nodes;X=Aj.ko(d+Bz).read();M=[];l=G
	for(S,B,b,c,*f)in Dm:
		g=time.time();P=Dl(X,b,c,*f);K=E(name=S,test=B)
		try:
			if B==Au:A=BQ(d,txt=P)[D]
			else:
				F=AU(P,ext=(AS,AB),sink=B in(L,BX))
				if B==L:A=Z(O,F,R,8,stop=1)[D]
				elif B==CG:A=Z(W[0],F,W[1],8,stop=1)[D]
				elif B==BX:A=Z(O,F,R[:2],9,p0=EBB+32768-24,stop=1)[D]
				elif B==AZ:A=BO(O,F,keys,stop=1)[D]
				elif B=='t3e':A=CA(O,F,cells,bins)[D]
				elif B==BW:A=CB(O,F,only=1 if'block c=1'in S else 2)[D]
				elif B=='t3t':A=BP(F,8,())[D]
				elif B=='t3t2':A=BP(F,8,(300,))[D]
				elif B=='t3w9':A=CB(O,F,9,only=1)[D]
				elif B=='t3g1':A=CD(F,2,1)[D]
				elif B=='t3g2':A=CD(F,2,2)[D]
				else:A=CC(O,F)[D]
		except(Fault,KeyError,Cu,IndexError,TypeError,StopIteration,AssertionError)as h:A=A5;K['exception']=type(h).__name__
		K[BV]=not A;K['sec']=J(time.time()-g,3);M.append(K)
	T=AU(X,ext=(AS,AB),sink=1);A=Z(O,T,R,8,tmut=1,stop=1)[D];M.append(E(name='chain table ignores the wheel rule (bad_f3): test-sensitivity control on the table spec',test=L,caught=not A));Y=E(Q.HT_NEW)
	for(U,P)in((AJ,5),(AK,25),(A8,37)):a=E(Y);a[U]=P;M.append(E(name='charged %s %d -> %d'%(U,Y[U],P),test=Au,caught=not BQ(d,H=a)[D]))
	for(S,i,j)in(('spec: rho-bin top of the patch rows replaced by the bin bottom (outward rounding dropped)',2,0),('spec: E3 patch-bin index one bin too low (one-bin margin dropped)',3,0),('spec: cell extents of the patch rows dropped (cells as points): INFORMATIONAL: not resolved by sampled nodes, the exhaustive key-space scans are the evidence for the cell extents',1,1)):K=BG(O,n1,e,i,kv=pt_kv(T));M.append(E(name=S,test=A4,caught=not K[D],missed=K[AA],informational=I(j)))
	K=BG(O,n1,e//5,kv=pt_kv(T));M.append(E(name='certificate weakened to eps/5',test=A4,caught=not K[D],over_eps=K[A9]));k=E(O,DA=[Q._mr_da(A[:6])for A in O['B']],DB=[Q._mr_db5(A[6:])for A in O['B']],A0=Q.A_OFF_MR,B0=Q.B_OFF_MR<<5);M.append(E(name='descriptor in the units of v20_lat_b2.py',test=L,caught=not Z(k,T,R,8,stop=1)[D]));V=[A for A in M if not A.get('informational')];return E(mutants=M,n=C(V),n_caught=H(A[BV]for A in V),all_caught=N(A[BV]for A in V))
def DK(pb):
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
	S,U,V=Q.DESC.bareiss_lll_12d(F,O.G6,1764,1000,A5,3,4,(24,25),True);return A,F,U,V,CE
def Do(orbs,k):A=orbs;D=a(B(C(A)),key=lambda i:A[i][0]);E=C(D);return[A[D[S(E-1,(2*B+1)*E//(2*k))]]for B in B(k)]if k>1 else[A[D[E//2]]]
def Dp(A):D=A.sym[z];E=A.mac['CHAFL'][1];F=BE(A for A in A.mac[Cr][1]if A[0]=='r');return I([A[1]for A in A.dq]==[('8','0'),('8','1'),('9','0'),('9','1')]and[A[1]for A in E]==['CHAFAM \\f, \\ell, %d'%A for A in B(7)]and A6(F[1],A.sym)==D and A.da.get('ct_base')==(0,0,0)and A.da.get(Bg)==(0,0,4)and A.da.get(Cp)==(2,0,4)and C(A.by)==8 and A.by[7]==255)
def DL(A):return N(A.sym.get(B)==C for(B,C)in k.items())and Dp(A)
def AY(t,q,ks):
	for A in ks:t[A]=t.get(A,0)+q[A]
def DM(orbs):A=E(pt_gate_pct=PT_GATES[PT_G]/100,stor_bound_eps_or_max_pct=float(SB.EPS_OR_MAX)*100,ok=Fr(PT_GATES[PT_G],10000)==SB.EPS_OR_MAX);return A,E(orbit_T_is_production=N(A[4]==CE for A in orbs),ok=N(A[4]==CE for A in orbs))
def DN(A,d=G):
	assert EBB%65536==0;G=EBB;L=EBB+65536;D=EBB+131072;H=A2+800;S=A2+808;J=A2+1600;T=A2+2400;MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(G,G+(1<<20));MEM.add(PTB,PTB+4096);MEM.wr(G,8,H);MEM.wr(G+24,8,1);MEM.wr(L,8,S);MEM.wr(L+24,8,2);MEM.wr(D,8,0);MEM.wr(D+24,8,0);MEM.wr(SPB+480,8,19);V.clear();V[H]=G+64;V[S]=L+64;V[J]=D+64;V[T]=D+64;BI[0]=1;M={1:{},2:{}};N={1:{},2:{}};W=[]
	def i():
		A=R[3]-8;C=MEM.rd(A+24,8);assert A in(G,L)and C==(1 if A==G else 2)and MEM.rd(A,8)!=0 and MEM.rd(A+8,8)==4089 and MEM.rd(A+16,8)==19;W.append(C);import struct as F
		for D in B(64,32776,8):E=F.unpack_from('<Q',MEM.pg[A+D>>12],A+D&4095)[0];M[C][E]=M[C].get(E,0)+19&255
	try:
		def F(a,b):
			for D in B(C(R)):R[D]=0
			R[1]=8;R[2]=a;R[5]=b;R[32]=SPB;A.run('.Lpt91_0_1',stops=(CI,),mx=96,hooks={'.Lpf_apply':i})
		V[J]=D+64+32696;F(H,U+8);F(H,U+16);F(S,U+24)
		for X in B(3):F(T,U+8*(10+X))
		F(J,U+32704);Z=V[J]==D+32768 and MEM.rd(D+32760,8)==U+32704 and C(W)==0;F(J,U+32712);a=V[J]==D+64 and MEM.rd(D+32768,8)==U+32712 and C(W)==0 and MEM.rd(D+24,8)==0 and V[T]==D+88 and V[H]==G+80;F(J,U+32720);b=V[J]==D+72 and MEM.rd(D+64,8)==U+32720 and MEM.rd(G+64,8)==U+8 and MEM.rd(L+64,8)==U+24
		for(P,O,Q,j)in((1,H,G,(1,10001)),(2,S,L,(20001,))):
			V[O]=Q+64
			for K in j:
				F(O,U+8*K);N[P][U+8*K]=19;import struct as k
				for X in B(1,4087):c=U+8*(K+X);e=Q+64+8*X;l=MEM.pg.setdefault(e>>12,DO(4096));k.pack_into('<Q',l,e&4095,c);N[P][c]=19
				V[O]=Q+64+32696;F(O,U+8*(K+4087));F(O,U+8*(K+4088));N[P][U+8*(K+4087)]=19;N[P][U+8*(K+4088)]=19;assert V[O]==Q+64 and MEM.rd(Q+24,8)==P
		F(H,U+240008);F(H,U+240016);F(T,U+7992);f=MEM.rd(G,8);g=f==H and(V[f]-(G+64))//8==2 and MEM.rd(D,8)==0;h=W==[1,1,2]and M[1]==N[1]and C(M[1])==8178 and M[2]==N[2]and C(M[2])==4089;Y=__import__('v25_verify').verify_fb_swap(d)if d else True;return E(ok=I(Z and a and b and g and h and Y),align_64k=True,hit_4088_ok=I(Z),hit_4089_dummy_no_wake_ok=I(a),hit_4090_reset_ok=I(b),oob_isolation_and_tail_ok=I(g),multi_node_reuse_ok=I(h),fallback_e2e_ok=I(Y),nzcv_final_row_flush_ok=I(Y))
	finally:BI[0]=0;V.clear()
def pt_light(d,orbs=G):
	try:return Dq(d,orbs)
	except A as B:return E(ok=A5,error=type(B).__name__+': '+T(B)[:300],prices=E(ok=A5))
def Dq(d,orbs=G,n1=6,n2=2):
	O=orbs;import fd_bounds as l;b=l.main()['delta1_levels_11_to_2'];assert Fr(C_,1<<64)>=Fr(b)*(1+Fr(1,1<<50)),'PT_D1 below fd_bounds delta1';F=time.time();d=T(d);m=O is G and C(Q.PT_ORB)in(128,256);O=O or BF(Q.PT_ORB)or[DK(A)for A in(47,54,60)];A=E(geometry=E(k),orbits=C(O));M={};A['fd_delta1']=b;A[n],A[q]=DM(O);A[BU]=p=D0(O);M[BU]=time.time()-F;F=time.time();A[BT]=r=BQ(d);M[BT]=time.time()-F;F=time.time();H=AU(Aj.ko(d+Bz).read(),ext=(AS,AB),sink=1);t=pt_kv(H);M['asm']=time.time()-F;F=time.time();K=E(nodes=0,E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0,per_orbit=[])
	for(c,u)in h(Do(O,3)):
		R=pt_orb(u);AC,(X,e),w=pt_cert(R['d'],R[Ah],R[q],gate=1<<64);f=D6(R,n1,1+c);V=BG(R,f,X,kv=t);AY(K,V,(v,j,'N',AA,A9,x,s,Bw,B7,B8,B9));K[o]=P(K[o],V[o]);K[i].append(E(log2p=J(log2(R['p']),2),eps_cert_pct=J(X*100/e,4),E=V[j],size_biased=[V[Bx][A]for A in(x,s,'extra')],ok=V[D]))
		if c==1:S,y,Y,A0=R,X,f,w
	K[D]=K[AA]==0 and K[A9]==0 and K[j]>0 and N(A[D]for A in K[i]);A[A4]=C5(K);A['orbit']=E(log2p=J(log2(S['p']),3),eps_cert_pct=J(y*100/e,5),checks=A0);M[A4]=time.time()-F;F=time.time();A[L]=A1=Z(S,H,Y[:n2],8);A[L][CS]=A2=DL(H);A['t2_e9']=A3=Z(S,H,Y[:1],9,p0=EBB+32768-24);M[L]=time.time()-F;F=time.time();Ap[z]=7
	try:A[BS]=g=Z(S,H,Y[:1],8);g[CR]=7
	finally:Ap.clear()
	M[BS]=time.time()-F;F=time.time();W=random.Random(5);A5=[(W.choice([0,1,W.randrange(1024),1023]),W.randrange(1<<Dr(H)))for A in B(2)];H.sink=0;U=H;A[A7]=E(gate=CC(S,U),pairs=BO(S,U,A5),e3=CA(S,U,[W.randrange(1<<U.sym[AN])],[W.randrange((1<<U.sym[AE])+1)for A in B(8)]));A[A7][D]=N(A[D]for A in A[A7].values());H.sink=1;M[A7]=time.time()-F
	if m:import pt_pop as A6;F=time.time();A[At]=A6.pp_light(d,H.sym[Cd]);M[At]=time.time()-F
	A[CQ]=a(H.used|U.used);A[CP]=E((A,J(B,3))for(A,B)in M.items());A[CF]=A8=DN(H,d);A[D]=I(p[D]and r[D]and K[D]and A1[D]and A3[D]and g[D]and A2 and A8[D]and A[n][D]and A[q][D]and A[A7][D]and(A[At][D]if A.get(At)else 1));return A
def Dr(A):return A.sym[A0]
def pt_full(d,orbs=G,hb=5):
	try:return Ds(d,orbs,hb=hb)
	except A as B:import traceback as C;return E(ok=A5,error=type(B).__name__+': '+T(B)[:300],where=C.format_exc()[-400:])
def Ds(d,orbs=G,seed=7,hb=5):
	t=hb;u=orbs;R=time.time();d=T(d);X={};AO=u is G;A3=G;w=u;t=S(P(t,1),16)
	if AO:u=[DK(A)for A in(46,47,49,51,53,55,57,59,61)];X['gen_orbits']=time.time()-R;R=time.time();A3,w=Q.ht_stream(t);X['stream']=time.time()-R;R=time.time()
	F=E(geometry=E(k),orbits=C(w),orbits_generated=AO,ht_run=t,orbits_in_T1_T3_T5=C(u),orbits_T1_T3_T5='generated at 2^46..2^61 (pt_gen), as in the first version of this part; the replayed orbits of the run enter T0 and pt_pop');F[n],F[q]=DM(w);F[BU]=Ae=D0(w);F[BT]=Af=BQ(d);X['cert_prices']=time.time()-R;R=time.time();y=Aj.ko(d+Bz).read();Y=AU(y,ext=(AS,AB),sink=1);A5=pt_kv(Y);F[CS]=Ag=DL(Y);F['key_layout']=E(A5);AP=v,j,'N',AA,A9,x,s,Bw,B7,B8,B9;U=E(maxover_ppm=0,per_orbit=[],**{A:0 for A in AP});K=E(E8=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,E=0,dyn=0,bad=0,faults=0,ball_missing=0,flushes=0,rows_emitting=0,rows_skip=0),E9=G,orbits=0);c=E(K[f]);g=E(K[f]);V=[];A6=E(t1=0,t2=0)
	for(AG,Ai)in h(u):
		AH=time.time();b=pt_orb(Ai);Au,(AI,Ak),Aw=pt_cert(b['d'],b[Ah],b[q],gate=1<<64);A1=D6(b,14,seed+AG);A=BG(b,A1,AI,kv=A5);V.append((b,A1,AI));AY(U,A,AP);U[o]=P(U[o],A[o]);U[i].append(E(log2p=J(log2(b['p']),2),eps_cert_pct=J(AI*100/Ak,4),E=A[j],size_biased=[A[Bx][B]for B in(x,s,'extra')],maxover_ppm=A[o],ok=A[D]));A6[A4]+=time.time()-AH;AH=time.time();A=Z(b,Y,A1[:4],8);AY(K[f],A,[A for A in K[f]if A!=D]);K[f][D]+=A[D]and 1 or 0;K[CO]+=A[v]>0
		if AG%2==0:A=Z(b,Y,A1[:2],9);AY(c,A,[A for A in c if A!=D]);c[D]+=A[D]and 1 or 0
		if AG in(2,6):A=Z(b,Y,A1[:2],9,p0=EBB+32768-24);AY(g,A,[A for A in g if A!=D]);g[D]+=A[D]and 1 or 0
		A6[L]+=time.time()-AH
	C5(U);U[CN]=H(Da(V[0][0],A)for A in V[0][1][:2]);U[D]=U[AA]==0 and U[A9]==0 and U[j]>0 and U[CN]==0 and N(A[D]for A in U[i]);F[A4]=U;X[A4]=A6[A4];X['t2_runs']=A6[L];R=time.time();Ap[z]=7
	try:l=E(K[f]);l=E((A,0)for A in l);A=Z(V[1][0],Y,V[1][1][:4],8);AY(l,A,[A for A in l if A!=D]);l[D]=A[D];l[CR]=7
	finally:Ap.clear()
	K[f]['ok_orbits']=K[f].pop(D);c[CM]=c.pop(D);g[CM]=g.pop(D);K['E9']=c;K[CL]=g;K['chunked']=l;K[CK]=K.pop(CO);AL=K[f];K[D]=AL[e]==0 and AL[v]>=30 and K[CK]>=8 and c[e]==0 and c[v]>0 and g[e]==0 and g[Av]>0 and l[D]and Ag;r=Q.HT_NEW;A2=E(identity='ops = (PRICE_HAND-1) + PRICE_CAND c + PRICE_ROW R + E ;  E = (5 if E9 else 4) L + B_delta + 15 F',charged=E(PRICE_ROW=r[AJ],PRICE_CAND=r[AK],PRICE_HAND=r[A8]),sets={})
	for(AQ,A)in((f,AL),('E9',c),(CL,g)):Al=AQ!=f;A2['sets'][AQ]=E(hand_offs=A[v],cands_c=A[s],rows_R=A[x],records_L=A[B_],rows_emitting_Rg=A[Cv],rows_skip_Rs=A[Ba],flushes_F=A[Av],E=A[j],ops=A[Bb],ok=I(A[Bb]==A[v]*(r[A8]-BM)+r[AK]*A[s]+r[AJ]*A[x]+A[j]and A[j]==(5 if Al else 4)*A[B_]+A[Ba]+15*A[Av]))
	A2[D]=N(A[D]for A in A2['sets'].values());F['accounting']=A2;K[D]=K[D]and A2[D];F[L]=K;X[BS]=time.time()-R;R=time.time();AC,AR=V[0][0],V[-1][0];Am=V[C(V)//2][0];m=random.Random(seed);O=AU(y,ext=(AS,AB));M=E(per_orbit=[],gate=G);AT=O.sym[A0]
	for p in(AC,AR):AV=[(m.choice([0,1,2,m.randrange(1024),m.randrange(1024),1023]),m.randrange(1<<AT))for A in B(14)];An=a({0,(1<<O.sym[AN])-1,m.randrange(1<<O.sym[AN])});AW=[m.randrange((1<<O.sym[AE])+1)for A in B(24)]+[1,2,(1<<O.sym[AE])-1];M[i].append(E(log2p=J(log2(p['p']),2),pairs=BO(p,O,AV),e3=CA(p,O,An,AW),wheel=CB(p,O,8+C(M[i]))))
	M[n]=CC(AC,O);M[D1]=CD(O);M[D2]=BP(O,8,(300,));M[CJ]=BP(O,9,(),0);M['frame']=Dk(AC,O);AM=AU(y,ext=(AS,AB),over=E(KKEY=12,OFFKEY=6));M['slow_path_variant']=AD=BO(Am,AM,[(m.randrange(1024),m.randrange(1<<AT))for A in B(3)]);AD[Bi]=12;AD[Cq]=6;M[D]=M[n][D]and M[D1][D]and M[D2][D]and M[CJ][D]and M['frame'][D]and AD[D]and AD[Cf]>0 and N(A['pairs'][D]and A['e3'][D]and A['wheel'][D]for A in M[i])and N(A['pairs'][C2]>=14 for A in M[i]);F[A7]=M;X[A7]=time.time()-R;R=time.time();F['build_estimate']=AX=E(declared_PT_BUILD_IR=Q.M.PT_BUILD_IR,declared_log2=J(log2(Q.M.PT_BUILD_IR),3),per_orbit=[]);Ao=V[C(V)//2][0]
	for p in(AC,Ao,AR):AZ=Dj(p,O);AZ['log2p']=J(log2(p['p']),2);AX[i].append(AZ)
	AX['note']='INFORMATIONAL: build estimates of single orbits (2^46, 2^53, 2^61); PT_BUILD_IR bounds the production-weighted MEAN per orbit (pt_pop.pp_acct); full-orbit builds are not executed in this package';X['build_est']=time.time()-R;R=time.time();AF,Aa,Aq=V[3];Ar=a(Aa,key=lambda n:(0 if H(C(pt_pieces(B,A5))for(A,A,A,A,B)in pt_cands(AF,n))>=20 else 1,C(pt_cands(AF,n))if C(pt_cands(AF,n))>=3 else 99))[:4];F['t5']=Dn(d,AF,Ar,AV[:1],[0],AW[:5],Aq,Aa[:8],fl_nodes=(V[0][0],V[0][1][:4]));X['t5']=time.time()-R;R=time.time()
	if A3:import pt_pop as As;F[BR]=As.pp_part(d,A3,w,t,O,A5,M[i][0]['wheel']['counts'],DJ(y),Y);X[BR]=time.time()-R
	Y.use();O.use();AM.use();Ab=Y.used|O.used|AM.used;Ac={B.group(1)for A in y.split(B3)for B in[W.match('^\\s+([a-z][a-z0-9.]*)\\b',A.split(Ad,1)[0].rstrip())]if B and not A.strip().startswith('.')};F['mnemonics_supported']=DA;F[CQ]=a(Ab);F['mnemonics_in_file']=C(Ac);F['mnemonics_not_executed']=a(Ac-Ab);F[CP]=E((A,J(B,3))for(A,B)in X.items());F[CF]=At=DN(Y);F[D]=I(Ae[D]and Af[D]and U[D]and K[D]and M[D]and At[D]and F['t5']['all_caught']and F[n][D]and F[q][D]and(F[BR][D]if A3 else 1));return F