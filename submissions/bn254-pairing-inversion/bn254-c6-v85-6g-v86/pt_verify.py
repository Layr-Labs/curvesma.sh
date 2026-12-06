DQ=enumerate
CG=divmod
CH=bytearray
CI='in_place_atab_flush'
CJ='t2_long'
CK='//@ntt55_start'
CL='.Lp_top2'
Ar='bl'
As=None
CM='chain_table_E9'
D2='chain_table_E8'
D1='global'
CN='orbits_with_runs'
CO='flush_E9'
CP='ok_runs'
CQ='exact_ball_selfcheck_bad'
CR='orbits'
CS='seconds'
CT='mnemonics_executed'
CU='nmaxpos'
CV='geometry_matches_file'
CX='pkg_counter_agrees'
CY='l3_counted'
CZ='/kernels_v32.s'
Ca=' b .Lp_top2\n .endif\n .endm\n .macro LBLT'
Cb='tails_are_the_segments'
Cc='^\\s+[a-z][a-z0-9.]*\\b'
Cd='region'
Ce='pt_tb_regions'
Cf='pt_orbit_check'
Cg='CHK_K1'
At='e3_build_bin'
Ch='slow_pairs'
Ci='dev_ex'
Cj='pt_empty_init'
Ck='first_bad'
Cl='handoff3c'
Cm='handoff3b'
Cn='handoff3a'
Co='null_nl'
Cp=CL
Dv='FR_3DA0'
Cq='FR_DA2'
CW='FR_DA1'
Cr='famof_tab'
Cs='OFFKEY'
Ct='CHAFAM'
Cu='.ifndef'
Cv='staddb'
Cw=ValueError
BS='pop'
BT='t2_chunked'
BU='prices'
BV='cert'
BW='caught'
BX='t3w'
BY='t2f'
BZ='removed_old_handoff_lines'
C3='.Lmb_t'
C2='cases'
C1='G_SCR'
Ba='O_K1'
Bb='rows_skip'
Cx='rows_emitting'
Bc='dyn'
Bd='hand'
Be='l3_exit'
Bv='node'
Bf='last'
Bg='FR_U3'
Bh='cha_null'
Bi='NULLSLOT'
Bj='KKEY'
Bk='.ifdef'
Bl='.rept'
Bm='.macro'
Bn='neg'
Bo='csneg'
Bp='ands'
Bq='cmp'
Br='blr'
Bs='tbz'
Bt='cbz'
Bu='wzr'
Bw='xzr'
DR='little'
Bx='empty_nodes'
By='unweighted_size_biased_sample'
Bz='CW3'
Au='fallback'
B_='/kernels_pt.s'
Av='t6'
Aw='flushes'
C0='leaves'
Ax='fault'
Ay='PBITS'
Az='OFF'
A_='REGBYTES'
B1='//@end'
B3='//@seg'
B4='\n'
BA='ldp'
B5='csinc'
B6='tbnz'
B7='uxtw'
B8='cands_P'
B9='rows_P'
BB='rows_exec'
BC='BMS'
B2='c4'
BD='GW'
B0='EK'
BE='C2'
BF=next
A=Exception
BG=list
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
C4='c3'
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
h=DQ
f='E8'
e='bad'
d='ret'
c='MU'
b=CG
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
import random,re as W,struct as C5,time,stor_bound as Aj
Cy,Cz,C_=C5.Struct('<Q'),C5.Struct('<I'),C5.Struct('<H')
DT,DU,DV,DW,DX,DY,DZ=W.compile('(\\S+)\\s*-\\s*(\\S+)'),W.compile('\\.[A-Za-z_]\\w*:'),W.compile('([A-Za-z_.$][\\w.$]*|\\d+):\\s*(.*)$'),W.compile('\\s*,\\s*'),W.compile('\\s+'),W.compile('-?(0x[0-9a-fA-F]+|\\d+)'),W.compile('#([^,\\]!\\s][^,\\]!]*)')
Da=W.compile('#([^,\\]!]*)')
from fractions import Fraction as Fr
from math import isqrt,log2
import v20_lat_b2 as Q,stor_bound as SB
M=(1<<64)-1
y=(1<<32)-1
D0=1<<32
k=E(CW=24,PB=28,CW3=22,EB=26)
D3=39*(1<<64)//10**6+1
PT_GATES=25,35,50
PT_G=2
def pt_cert(d,lam,T,gate=G,geo=G,isq=isqrt):
	Q=isq;L=gate;M=geo or k;Y,o,R,p=M[Ai],M['PB'],M[Bz],M['EB'];L=L if L is not G else PT_GATES[PT_G]*(1<<64)//10000;Z=lambda n:Q(n-1)+1;I=lambda a,b:-(-a//b);a=(1<<64)-1;U=1<<32;C=12;V=[S(a,(d[A+1]<<64)//(d[A]*T))for A in B(C)];q=[((d[A]*T<<38)+d[A+1]-1)//d[A+1]for A in B(C)];W=[0]*C
	for A in B(C-1,-1,-1):W[A]=Q((d[A]*T+d[A+1]-1)//d[A+1])+1+H((A+1)//2 for A in W[A+1:])
	J=[H(W[A+1:])+1 for A in B(C)];b=lambda k,D:(P(D-J[k],0)>>13)**2*V[k]>>64;X=E(C1=N(2*w(lam[A][C])<=d[C+1]for A in B(C)for C in B(A)),C2=N(1<<39<=V[A]<a and 0<d[A+1]<d[A]*T for A in B(3)),C3=b(1,120*U+1)>1<<38 and b(2,120*U+1)>1<<38);K=[0]*C;c=0
	for A in B(C-1,0,-1):K[A]=I(J[A]+Q((q[A]>>26)+1<<52)+1+(1<<25),U)+c;c+=K[A]+1>>1
	e=H(K[3:]);f=e+K[2];r=f+K[1];g=(1<<Y)-1+f;h=(1<<Y)-1+J[0]+r;D=[A+1 for A in V[:3]];F=[Z(A)for A in D];i=I(D[1]*g*g+D[0]*h*h,1<<64);j=Z(i);O=8192+J[1];l=(1<<27)+2*O*F[1]+(2*O*F[1]>>30)+I(D[1]*O*O,1<<64)+4+(D[0]>>12)+(D[0]>>37)+2*F[0]+(2*F[0]>>12)+5;s=l+i+(j<<33)+I(j*l,1<<32)+1;t=((1<<p)+(1<<o)<<26)+(F[2]<<R+1)+(F[2]>>38-R)+(D[2]>>64-2*R)+(1<<26)+3;u=I(2*(8192+J[2]+e)*F[2]*1003,1000)+(1<<27)+2;m=D3+u+t+s;X[n]=m<=L;return N(X.values()),(m,1<<64),X
CERT=[]
def D4(orbs,gates=PT_GATES):
	A=gates;M=Q.M.OP['p_lat'];B=[];N={};D=E(C1=0,C2=0,C3=0);G={A:0 for A in A};del CERT[:]
	for(V,d,W,X,Y)in orbs:
		Z,(I,e),F=pt_cert(W,X,Y,gate=1<<64);B.append(I);CERT.append((Z,I))
		for O in D:D[O]+=not F[O]
		b=K((log2(V)-M)//1.5);R=N.setdefault(b,[0]*(1+C(A)));R[0]+=1
		for(c,T)in h(A):U=not(F['C1']and F[BE]and F['C3'])or I>T*(1<<64)//10000;G[T]+=U;R[1+c]+=U
	L=lambda e:J(e*100/(1<<64),5);return E(n=C(B),eps_min_pct=L(S(B)),eps_mean_pct=L(H(B)//C(B)),eps_max_pct=L(P(B)),fallbacks_at_gate_pct={A/100:G[A]for A in A},gate_pct=A[PT_G]/100,failed_checks=D,bands_1p5bit=[(M+1.5*B,A[0],A[1:])for(B,A)in a(N.items())],ok=D['C1']+D[BE]+D['C3']==0 and G[A[PT_G]]==0)
def pt_orb(o,full=1):
	O,G,C,N,I=o;D=12;A=E(p=O,B=G,d=C,lam=N,T=I);A[c]=[[(N[E][A]<<32)//C[A+1]if E>A else 0 for A in B(D)]for E in B(D)];A[B0]=[S(M,(C[A+1]<<64)//(C[A]*I))for A in B(D)];A[BD]=[((C[A]*I<<38)+C[A+1]-1)//C[A+1]for A in B(D)];J=[0]*D
	for F in B(D-1,-1,-1):J[F]=isqrt((C[F]*I+C[F+1]-1)//C[F+1])+1+H((A+1)//2 for A in J[F+1:])
	A[A3]=[H(J[A+1:])+1 for A in B(D)];A[C4]={};A[B2]={};A['c5']={}
	if not full:return A
	A[p]=[8*Q._mr_da(G[A][:6])&M for A in B(D)];A[t]=[8*H(G[C][6+A]*Q.WB_MR[A]for A in B(6))&M for C in B(D)];A['A0']=A2+8*Q.A_OFF_MR&M;A['B0']=U+8*Q.B_OFF_MR&M;A[r]=[Q._st_f3(G[A])for A in B(D)];K=Q._add_st_f3;L=A[r][0];P=K(L,L);A[BC]=[(1 if Q._bad_st_f3(A)else 0)|(2 if Q._bad_st_f3(K(A,L))else 0)|(4 if Q._bad_st_f3(K(A,P))else 0)for A in B(729)];return A
def D5(O,k,D):return(P(D-O[A3][k],0)>>13)**2*O[B0][k]>>64
def D6(M):return isqrt(M<<52)+1
def pt_geo(O,f1,bp,mut=0):
	C=mut;G='g',f1,bp,C;H=O[C4]
	if G in H:return H[G]
	I,J=k[Ai],k['PB'];T=1<<38-J;U=((bp+1<<J)-1 if C!=2 else bp<<J)if bp<T-1 else 1<<38;D=f1<<I;M=D if C==1 else(f1+1<<I)-1;N=O[A3][0];V=O[A3][1];W=O[B0][1];X=O[BD][0];Y=O[c][1][0];Z=0 if C==1 else 1<<I;A=[]
	for E in(-1,1):
		K=[]
		for L in B(0 if E<0 else 1,-121 if E<0 else 121,E):
			F=L<<32;a=0 if D<=F<=M else D-F if F<D else F-M;P=a-V;Q=U-((P>>13)**2*W>>64 if P>0 else 0)
			if Q<0:break
			R=isqrt((Q*X>>64)+1<<52)+1;S=-Y*L;K.append((L,S-N-R+D0-1,S+N+R-1+Z))
		A=K[::-1]+A if E<0 else A+K
	H[G]=A;return A
def pt_rows(O,f1,f0,bp,mut=0):
	B=f1,f0,bp,mut;C=O[C4]
	if B in C:return C[B]
	A=f0<<k[Ai];D=[(D,B+A>>32,C+A>>32)for(D,B,C)in pt_geo(O,f1,bp,mut)if B+A>>32<=C+A>>32];C[B]=D;return D
def pt_e3(O,cell,b3,mut=0):
	E=cell;F=E,b3,mut
	if F in O[B2]:return O[B2][F]
	J,K,L=k[Bz],k['EB'],k['PB'];W=1<<38-L;M=E<<J;Q=(E+1<<J)-1;R=(b3+1<<K)-1 if b3<1<<38-K else 1<<38;A=[]
	for D in(-1,1):
		H=[]
		for T in B(0 if D<0 else 1,-121 if D<0 else 121,D):
			I=T<<32;X=0 if M<=I<=Q else S(w(M-I),w(Q-I));U=D5(O,2,X)
			if U>R:break
			H.append((T,P(S(R-U>>L,W-1)-(mut==3),0)))
		A=H[::-1]+A if D<0 else A+H
	assert N(A[B][0]+1==A[B+1][0]for B in B(C(A)-1));V=(A[0][0],[A for(B,A)in A])if A else G;O[B2][F]=V;return V
def pt_node_data(O,x,rem3):C=O[c];A=lambda k:-H(C[A][k]*x[A]for A in B(k+1,12));return E(x=BG(x),C2=A(2),c1b=A(1),c0b=A(0),rem3=rem3)
def pt_cands(O,nd,mut=0):
	B=mut;A,H,Q=k[Ai],k[Bz],k['EB'];C=O[c];I=nd[BE];R=I>>32;D=pt_e3(O,I>>H&(1<<32-H)-1,nd['rem3']>>Q,B==3 and 3);E=[];S=B if B<3 else 0
	if D is G:return E
	for(T,J)in h(D[1]):F=R+D[0]+T;K=nd['c1b']-C[2][1]*F;U=nd['c0b']-C[2][0]*F;L=K>>32;M=U-C[1][0]*L;N=K>>A&(1<<32-A)-1;P=M>>A&(1<<32-A)-1;E.append((F,(N,P,J),M>>32,L,pt_rows(O,N,P,J,S)))
	return E
def Db(O,nd,mut=0):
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
def D7(O,x,t):
	C,F=O['d'],O[Ah];D=[t[2],t[1],t[0]]+BG(x[3:]);E=0
	for A in B(12):E+=Fr((C[A+1]*D[A]+H(F[B][A]*D[B]for B in B(A+1,12)))**2,C[A]*C[A+1])
	return E/O[q]
def pt_ch(O,x,k,rem):
	D=rem;A,R,G=O['d'],O[Ah],O[q];S,T,I=O[c],O[BD],O[A3];E=[]
	if A[k+1]>=G*A[k]:
		J=H(R[A][k]*x[A]for A in B(k+1,12));K=-J//A[k+1];L=G*A[k]*A[k+1];M=D*L
		for C in B(K-1,K+3):
			N=(1<<38)*(A[k+1]*C+J)**2
			if N<=M:E.append((C,-((N-M)//L)))
	else:
		F=-H(S[A][k]*x[A]for A in B(k+1,12));P=D6((D*T[k]>>64)+1)
		for C in B(F-I[k]-P+D0-1>>32,(F+I[k]+P>>32)+1):
			Q=D5(O,k,w((C<<32)-F))
			if Q<=D:E.append((C,D-Q))
	return E
def D8(O,n,seed,tries=300):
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
def C6(r):A=r[BB]/P(r[B9],1);B=r[s]/P(r[B8],1);C=(r['N']-r[j])/P(r[j],1);r[By]=E(rows=J(A,5),cands=J(B,5),extra=J(C,5),note='not production means (weighted by budget+1); production factors derived in pt_pop');return r
def BH(O,nodes,e,mut=0,kv=G):
	J=nodes;A=E(nodes=C(J),E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0)
	for B in J:
		F=pt_ball(O,B[u]);G=Db(O,B,mut);L=pt_ball(O,B[u],e);I=pt_cands(O,B,mut);A[s]+=C(I);A[x]+=H(C(A[4])for A in I);A[BB]+=H(P(1,C(pt_pieces(A[4],kv)))for A in I);A[B8]+=C({A[0]for A in F});A[B9]+=C({A[:2]for A in F});A[j]+=C(F);A['N']+=C(G);A[AA]+=C(F-G);A[A9]+=C(G-L);A[Bx]+=not G
		for M in G-F:A[o]=P(A[o],K((D7(O,B[u],M)-1)*10**6))
	A[D]=A[AA]==0 and A[A9]==0 and A[j]>0;return C6(A)
def Dc(O,nd):
	A=pt_ball(O,nd[u]);J=nd[u];C=0
	if not A:return 0
	D=[A[0]for A in A];E=[A[1]for A in A];F=[A[2]for A in A]
	for G in B(S(D)-1,P(D)+2):
		for H in B(S(E)-1,P(E)+2):
			for I in B(S(F)-1,P(F)+2):C+=((G,H,I)in A)!=(D7(O,J,(G,H,I))<=1)
	return C
R=[0]*40
F=[0,0,0,0]
CODEB=0x600000000000
STOPA=0x5ffffffffff0
AC=31232<<32
class Fault(A):0
class Ak(A):0
def BI(v):v&=M;return v-(1<<64)if v>>63 else v
def l(v):v&=y;return v-(1<<32)if v>>31 else v
class Dd:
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
		if B is not G and A+n<=4096:return Cy.unpack_from(B,A)[0]if n==8 else Cz.unpack_from(B,A)[0]if n==4 else C_.unpack_from(B,A)[0]if n==2 else B[A]
		D=C.chk(a,n,0)
		if D:return D(a)
		if B is G and A+n<=4096:return 0
		return C.rd(a,4096-A)|C.rd(a+4096-A,n-4096+A)<<8*(4096-A)
	def wr(D,a,n,v):
		A=a&4095;B=D.pg.get(a>>12);v&=(1<<8*n)-1
		if B is not G and A+n<=4096:
			if n==8:Cy.pack_into(B,A,v)
			elif n==4:Cz.pack_into(B,A,v)
			elif n==2:C_.pack_into(B,A,v)
			else:B[A]=v
			return
		D.chk(a,n,1)
		while n:A=a&4095;C=S(n,4096-A);B=D.pg.setdefault(a>>12,CH(4096));B[A:A+C]=(v&(1<<8*C)-1).to_bytes(C,DR);v>>=8*C;a+=C;n-=C
MEM=Dd()
EM=[]
Dw={}
De={'||':lambda a,b:K(I(a or b)),'&&':lambda a,b:K(I(a and b)),'|':lambda a,b:a|b,'^':lambda a,b:a^b,'&':lambda a,b:a&b,'==':lambda a,b:K(a==b),'!=':lambda a,b:K(a!=b),'<':lambda a,b:K(a<b),'>':lambda a,b:K(a>b),'<=':lambda a,b:K(a<=b),'>=':lambda a,b:K(a>=b),'<<':lambda a,b:a<<b,'>>':lambda a,b:a>>b,'+':lambda a,b:a+b,'-':lambda a,b:a-b,'*':lambda a,b:a*b,'/':lambda a,b:a//b,'%':lambda a,b:a%b}
C7={'||':1,'&&':1,'==':2,'!=':2,'<':2,'>':2,'<=':2,'>=':2,'+':3,'-':3,'|':4,'&':4,'^':4,'*':5,'/':5,'%':5,'<<':5,'>>':5}
D9={}
def A6(e,sym):
	B=D9.get(e)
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
			while A[0]<C(D)and D[A[0]]in C7 and C7[D[A[0]]]>m:G=D[A[0]];A[0]+=1;H=E(C7[G]);B=(lambda a,b,g:lambda S:g(a(S),b(S)))(B,H,De[G])
			return B
		B=D9[e]=E(0)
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
	if t in(Bw,Bu):return 33 if d else 31
	return 32 if t in('sp','wsp')else K(t[1:])
AT={'eq':lambda:F[1],'ne':lambda:not F[1],'cs':lambda:F[2],'hs':lambda:F[2],'cc':lambda:not F[2],'lo':lambda:not F[2],'mi':lambda:F[0],'pl':lambda:not F[0],'vs':lambda:F[3],'vc':lambda:not F[3],'hi':lambda:F[2]and not F[1],'ls':lambda:not F[2]or F[1],'ge':lambda:F[0]==F[3],'lt':lambda:F[0]!=F[3],'gt':lambda:not F[1]and F[0]==F[3],'le':lambda:F[1]or F[0]!=F[3],'al':lambda:1}
C8={'eq':'ne','ne':'eq','cs':'cc','cc':'cs','hs':'lo','lo':'hs','mi':'pl','pl':'mi','hi':'ls','ls':'hi','ge':'lt','lt':'ge','gt':'le','le':'gt'}
DC='ldr x3, [x5]','ldr x3, [x5, x27]','ldr x3, [x5, x11]','ldr x3, [x5, x13]','ldr x3, [x5, x15]','ldr x3, [x5, x17]','ldr x3, [x5, x16]','ldr x3, [x5, x4]','ldr x3, [x5, x27, lsl #3]'
V={}
BJ=[0]
def BK(o,i,m):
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
		if D==Af:G=l if m==y else BI;return lambda:G(R[B])>>A&m
		if D==Ae:return lambda:l(R[B])<<A&m
		if D==B7:return lambda:(R[B]&y)<<A&m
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
	if I==B7:return lambda:R[A]+((R[G]&y)<<H)&M
	return lambda:R[A]+(R[G]<<H)&M
def Df(t,pc,A):
	m='emit address a';n='orr';o='and';p='cmn';q='subs';r='adds';s='sub';W=pc;D,AA,A3=t.partition(' ');B=split(A3)
	if A.sink and t=='ldadd x1, x0, [x2]':
		def J():
			B=R[2]&M;C=B-A2
			if C<0 or C&7 or C>>3>=Q.PROD_MA_MR:raise Fault(m)
			DG[0]=B
			if BJ[0]:A=V.get(B,MEM.rd(PTB,8));V[B]=A+R[1]&M;R[0]=A
			else:A=MEM.rd(PTB,8);MEM.wr(PTB,8,A+R[1]&M);R[0]=A
		return J
	if A.sink and t=='str x0, [x2]':
		def J():
			B=R[2]&M;A=B-A2
			if A<0 or A&7 or A>>3>=Q.PROD_MA_MR:raise Fault(m)
			if BJ[0]:V[B]=R[0]&M
			else:MEM.wr(PTB,8,R[0]&M)
		return J
	if t in DC and A.sink:
		v=DC.index(t);A4=(As,27,11,13,15,17,16,4,27)[v];A5=3 if v==8 else 0
		def J(_rm=A4,_sh=A5):
			A=R[5]+(R[_rm]<<_sh if _rm is not As else 0)&M;B=A-U
			if B<0 or B&7 or B>>3>=Q.PROD_MB_MR:raise Fault('emit address b')
			EM.append((DG[0],A));R[3]=A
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
	if D in(Bt,'cbnz'):
		H=O(B[0]);E=y if B[0][0]=='w'else M;h=D==Bt
		def J():
			if(R[H]&E==0)==h:return A.pcof(B[1],W)
		return J
	if D in(Bs,B6):
		H=O(B[0]);S=K(B[1][1:],0);h=D==Bs
		def J():
			if(not R[H]>>S&1)==h:return A.pcof(B[2],W)
		return J
	if D in('br',Br,d):
		H=O(B[0])if B else 30
		def J():
			B=R[H]
			if D==Br:R[30]=CODEB+4*(W+1)
			return A.ja(B)
		return J
	if D=='adr':
		I=O(B[0],1)
		def J():C=A.dadr(B[1]);R[I]=CODEB+4*A.pcof(B[1],W)if C is G else C
		return J
	if D=='nop':return lambda:G
	a=B[0][0]=='w'if B else 0;E=y if a else M;N=l if a else BI;S=32 if a else 64
	if D in('add',s,r,q,Bq,p):
		if D in(Bq,p):B=[Bu if a else Bw]+B;D=q if D==Bq else r
		I=O(B[0],1);H=O(B[1]);P=BK(B,2,E);x=D[:3]==s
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
	if D in(o,n,'eor',Bp,'tst','bic'):
		if D=='tst':B=[Bu if a else Bw]+B;D=Bp
		I=O(B[0],1);H=O(B[1]);P=BK(B,2,E);A6=D==Bp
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
	if D in('ubfx','sbfx','bfi','bfxil','ubfiz',Ae,B7):
		I=O(B[0],1);H=O(B[1])
		if D in(Ae,B7):return lambda:R.__setitem__(I,(l(R[H])if D==Ae else R[H]&y)&M)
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
			elif D=='smulh':R[I]=BI(R[H])*BI(R[L])>>64&M
			elif D=='umull':R[I]=(R[H]&y)*(R[L]&y)&M
			elif D=='smull':R[I]=l(R[H])*l(R[L])&M
			elif D=='madd':R[I]=R[Z]+(R[H]&E)*(R[L]&E)&E
			elif D=='msub':R[I]=R[Z]-(R[H]&E)*(R[L]&E)&E
			elif D=='mul':R[I]=(R[H]&E)*(R[L]&E)&E
			else:R[I]=-(R[H]&E)*(R[L]&E)&E
		return J
	if D in('csel',B5,Bo,'cneg','cset','cinc'):
		I=O(B[0],1)
		if D=='cset':H=L=31;X=AT[C8[B[1]]];D=B5
		elif D=='cinc':H=L=O(B[1]);X=AT[C8[B[2]]];D=B5
		elif D=='cneg':H=L=O(B[1]);X=AT[C8[B[2]]];D=Bo
		else:H=O(B[1]);L=O(B[2]);X=AT[B[3]]
		def J():
			if X():R[I]=R[H]&E
			else:R[I]=(R[L]+1 if D==B5 else-R[L]if D==Bo else R[L])&E
		return J
	if D in('sdiv','udiv'):
		I=O(B[0],1);H=O(B[1]);L=O(B[2])
		def J():
			C=R[H]&E;A=R[L]&E
			if D=='udiv':R[I]=C//A if A else 0
			else:F=N(C);B=N(A);R[I]=w(F)//w(B)*(1 if(F<0)==(B<0)else-1)&E if B else 0
		return J
	if D in(Bn,'mvn','orn','eon','negs'):
		I=O(B[0],1)
		if D in(Bn,'mvn'):P=BK(B,1,E);return(lambda:R.__setitem__(I,-P()&E))if D==Bn else lambda:R.__setitem__(I,~P()&E)
		H=O(B[1]);P=BK(B,2,E);return lambda:R.__setitem__(I,(R[H]&E|~P()&E if D=='orn'else R[H]&E^~P()&E)&E)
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
	if D in('ld64b','st64b'):
		I=O(B[0],D=='ld64b');H=O(B[1][1:B[1].index(']')].strip())
		if I&1 or I>22 or I<=H<I+8:raise Fault('ls64 reg: '+t)
		if D=='ld64b':
			def J():
				A=R[H]&M
				if A&63:raise Fault('ls64 align %x'%A)
				for K in range(8):R[I+K]=MEM.rd(A+8*K,8)
			return J
		def J():
			A=R[H]&M
			if A&63:raise Fault('ls64 align %x'%A)
			for K in range(8):MEM.wr(A+8*K,8,R[I+K])
		return J
	if D in('ldadd',Cv,'stadd'):
		if D=='ldadd':A0=O(B[0]);A1=O(B[1],1);T=Al(B,2);k=8 if B[0][0]==u else 4
		else:A0=O(B[0]);A1=33;T=Al(B,1);k=1 if D==Cv else 8 if B[0][0]==u else 4
		def J():A=T();B=MEM.rd(A,k);MEM.wr(A,k,B+R[A0]);R[A1]=B
		return J
	raise Fault('unsupported instruction: '+t)
Dg='b',Ar,'br',Br,d,'adr',Bt,'cbnz',Bs,B6
DA='add sub adds subs cmp cmn ccmp ccmn rbit clz sdiv udiv neg mvn orn eon movz movk and orr eor ands tst bic mov lsl lsr asr ubfx sbfx bfi bfxil ubfiz sxtw uxtw mul madd msub mneg umulh smulh umull smull csel csinc csneg cneg cset cinc ldr ldrh ldrb ldrsw ldrsh ldrsb str strh strb ldp ldpsw stp ld64b st64b ldadd stadd staddb b bl br blr ret b.cond cbz cbnz tbz tbnz adr nop'.split()
DD={}
class AU:
	def __init__(A,text,ext=(),sink=0,over=G,lazy=('RTOWER',),dl=('CHAFL',)):
		A.mac={};A.sym={};A.code=[];A.txt=[];A.sg=[];A.hits=[];A.lab={};A.alt=0;A.cs=G;A.ext=X(ext);A.nl={};A.dc={};A.cls={};A.sink=sink;A.over=over or{};A.lazy=lazy;A.dl=dl;A.lz={};A.lw=[];A.by=[];A.lp={};A.bp={};A.sc=0;A.nm={};A.nn={};A.labs=[];A.ct={};A.dq=[];A.used=X();A.mm={};A.fx=0;A.da={};A.pd=G;B=[]
		for D in text.split(CK)[0].split(B4):
			C=D.strip()
			if C[:6]==B3:B.append('@seg '+C.split()[1]);continue
			if C[:6]==B1:B.append('@end');continue
			E=D.split(Ad,1)[0].strip()
			if E:B.append(E)
		F=A.parse(B);A.sig=hash((repr(a(A.mac.items())),AR(A for A in B if A[0]=='.')));A.ex(F,{})
	def parse(K,L):
		Q='.irp';M='=';F=[];B=0
		while B<C(L):
			N=L[B];B+=1;E=N.split(G,1)[0];H=N[C(E):].strip()
			if E in(Bm,Bl,Q):
				I=B;A=0
				while 1:
					D=L[I].split(G,1)[0]
					if D in(Bm,Bl,Q,'.irpc'):A+=1
					elif D in('.endm','.endr'):
						if A==0:break
						A-=1
					I+=1
				O=K.parse(L[B:I]);B=I+1
				if E==Bm:R=split(H.replace(' ',',',1));K.mac[R[0]]=[(A.split(M)[0].split(':')[0],A.split(M)[1]if M in A else G,A.endswith(':vararg'))for A in R[1:]],O
				elif E==Bl:F.append(('r',H,O))
				else:S=split(H);F.append(('i',S[0],S[1:],O))
			elif E in(Ac,Bk,Cu):
				J=[(E,H,[])];A=0
				while 1:
					P=L[B];B+=1;D=P.split(G,1)[0]
					if D in(Ac,Bk,Cu):A+=1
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
					if A6(D,A.sym)if G==Ac else(D in A.sym or D in A.lab)==(G==Bk):A.ex(I,e);break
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
		if B=='.error':raise Cw('assembler .error: '+D)
		if B in('.set','.equ'):E,L=split(D);A.sym[E]=A.over[E]if E in A.over else A6(L,A.sym);A.fx+=1;return
		if B=='.altmacro':A.alt=1;return
		if B=='.noaltmacro':A.alt=0;return
		if B in(I,H)and A.pd and not A.sc:A.da[A.pd]=C(A.lw),C(A.by),C(A.dq);A.pd=G
		if B==I:
			if not A.sc:K=DT.fullmatch(D);A.lw.append(K.groups()if K else A6(D,A.sym));A.fx+=1
			return
		if B==H:
			if not A.sc:A.by+=[A6(B,A.sym)for B in split(D)];A.fx+=1
			return
		if B[0]=='.'and B[-1]!=':'and not DU.match(l):return
		F=DV.match(l)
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
			M=E(A.sym);D=A.sig,d,AR(B.items());I=DD.get(D)
			if I is G:
				A.sc=1;A.labs=[]
				try:A.ex(H,B)
				finally:A.sc=0;A.sym=E(M)
				I=DD[D]=A.labs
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
	def add(B,l):A=DW.sub(', ',DX.sub(' ',l));C=B.cls[l]=A,A.split()[0],'#'in A and any(not DY.fullmatch(A.strip())for A in Da.findall(A));B.addn(C)
	def addn(A,c):
		B,D,E=c
		if E and'#'in B:B=DZ.sub(lambda m:Y+T(A6(m.group(1).strip(),A.sym)),B)
		if B not in A.dc or D in Dg or D[:2]=='b.':A.dc[B]=Df(B,C(A.code),A)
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
			F=BF(A for A in A.mac[Ct][1]if A[0]=='r');H=A.lw;A.lw=[];I=E(A.sym);J=A.alt;A.alt=A.dq[0][2];A.sym['_n']=n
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
C9=536870912
DS=131072
DE=73728
BL=73984
AV=74240
DIRB,AD,AW,AF,g,AG,A1,BM=1<<44,2<<44,3<<44,4<<44,5<<44,30720<<32,31744<<32,32256<<32
A2=1<<60
U=1<<62
DG=[0]
AH=26624<<32,27136<<32
BN=1
Ap={}
def pt_kv(A):B=A.sym;C=E(K=B[Bj],OFF=B[Cs],NMAXPOS=B[z],NULLSLOT=B[Bi],LASTADD=B[AP],SLOTN=B['SLOTN'],SPANK=B[AO],REGBYTES=B[A_]);C.update(Ap);return C
def pt_pieces(rows,kv):
	C=[];D=kv[z]-1
	for(E,A,B)in rows:
		if B-A<=D:C.append((E,A,B))
		else:
			while A<=B:F=B if B<A+D else A+D;C.append((E,A,F));A=F+1
	return C
def DH(O,rows,kv):
	A=kv;F,G=A['K'],A[Az];H=pt_pieces(rows,A);I=[]
	for(J,(D,B,K))in h(H):
		E=B+G
		if not 0<=E<=F-3:E=G+B%3
		I+=[D*O[p][1]+B*O[p][0]&M,D*O[t][1]+B*O[t][0]&M,E+F*(K-B+(A[AP]if J==C(H)-1 else 0))+A[AO]*(D%3)]
	return I
def BO(A,fl,b,ph,sl,la,mut=0):
	C=fl,b,ph,sl,la,mut;D=A.__dict__.setdefault('pc',{})
	if C in D:return D[C]
	F=A.sym[z];E=(b>>ph|b<<3-ph)&7;J=A.lw[A.lp[Bh]+la][0]
	if mut==1:E=0
	G=A.by[A.bp[Cr]+E];I=H((~E&7)>>A%3&1 for A in B(sl+1))if sl<F else 0;D[C]=J if sl>=F or G==255 or not I else A.cte(fl,la,G,I);return D[C]
def pt_mem(O,A,fl=8,tmut=0):
	F=fl;D=pt_kv(A);J=A.sym;K=Q._add_st_f3;N=O[r];H=[AW+8];E=O['c5'];E.clear();I,P,S,L=J[A0],J[Ay],J[AN],J[AE];R,V,T,W=D[A_],D[AO],D['K'],D[AP];MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(AW,AW+(1<<36));MEM.add(PTB,PTB+4096);MEM.add(EBB,EBB+(1<<24));MEM.add(BM,BM+64);MEM.wr(BM+16,8,T*(D[Bi]+D[AP]))
	def X(ws):
		A=H[0]
		for(B,D)in h(ws):MEM.wr(A+8*B,8,D)
		H[0]+=8*C(ws);return A
	def U(s,n):
		A=0
		for C in B(n):A=K(A,s)
		return A
	def Y(u,c):A=[O[BC][K(u,U(N[1],(c+A)%3))]for A in B(3)];return A[0]*64+A[1]*8+A[2]
	def Z(a):
		A=a-DIRB>>3;B='d',A
		if B not in E:F=A&(1<<I)-1;G=A>>I&(1<<P)-1;H=A>>I+P;C=pt_rows(O,H,F,G);E[B]=X(DH(O,C,D))if C else BM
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
		G,H=b(E,T);I,J=b(G,W);return CODEB+4*A.pcof(BO(A,F,C>>3*(2-B)&7,H%3,J,I,tmut))
	def e(a):A,B=b(a-AG>>3,729);return g+80*K(B,U(N[2],A))
	def f(a):A=a-AF>>1;B=(A+2048)//4096;C=A-4096*B;return 8+8*(3*(C%3)+B%3)
	MEM.add(DIRB,DIRB+(8<<2*I+P),Z);MEM.add(AD,AD+(8<<S+L+1),a);MEM.add(AH[F-8],AH[F-8]+512*R,d);MEM.add(g,g+58320,c);MEM.add(AG,AG+17496,e);MEM.add(A1-(1<<20),A1+(1<<20),lambda a:(a-A1>>1)%3*729);MEM.add(AF-(1<<28),AF+(1<<28),f)
def CA(O,S,p0=EBB):C='FR_S3';D='FR_S2';E='FR_S1';F='FR_S0';G='FR_MU';H,B,A=O[c],O[p],O[t];return[(S[G],H[2][1]),(S[G]+8,H[2][0]),(S[CW],B[1]),(S[CW]+8,A[1]),(S[Cq],B[2]),(S[Cq]+8,A[2]),(S['FR_E3'],AD),(S['FR_M3X'],A1),(S['FR_P2'],AG),(S['FR_MB'],AF),(S[F],7*A[0]),(S[F]+8,2*A[0]),(S[E],3*B[0]),(S[E]+8,3*A[0]),(S[D],9*A[0]),(S[D]+8,4*A[0]),(S[C],6*A[0]),(S[C]+8,5*A[0])]
def DB(O,x):
	A=0
	for C in B(3,12):
		for D in B(x[C]%3):A=Q._add_st_f3(A,O[r][C])
	return A
def pt_pk(O,base,x2,x1,x0):C=O['B'];A=[base[A]+x2*C[2][A]+x1*C[1][A]+x0*C[0][A]for A in B(12)];return G if Q._bad_f3(A)else(A2+8*Q._mr_pack_a(A[:6])&M,U+8*Q._mr_pack_b(A[6:])&M)
def Dh(O,nd,kv,fl,p0=EBB):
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
def Di(O,A,nd,fl=8,p0=EBB):
	j='ball';k='L3_D3';l='L3_AB';K=nd;A0=pt_kv(A);U=K[u];A1,b,d=O[c],O[p],O[t];S=A.sym
	for A3 in[A for A in MEM.pg if A<<12<AW]:del MEM.pg[A3]
	for A4 in B(C(R)):R[A4]=0
	EM.clear();A.clear();F=lambda a,v:MEM.wr(a,8,v&M);F(An+S[l],O['A0']+H(U[A]*b[A]for A in B(4,12)));F(An+S[l]+8,O['B0']+H(U[A]*d[A]for A in B(4,12)));F(An+S[k],b[3]);F(An+S[k]+8,d[3])
	for(A6,A7)in CA(O,S,p0):F(SPB+A6,A7)
	F(SPB+480,19088743);F(EBB,A2);F(EBB+24,0);MEM.wr(SPB+S[Bg],2,DB(O,U));F(PTB,p0);R[17]=PTB;R[26]=b[0];R[27]=d[0];R[28]=DIRB;R[29]=A1[1][0]&M;R[0]=U[3]&M;R[2]=K[BE]&M;R[6]=K['rem3'];R[7]=K['c1b']&M;R[4]=K['c0b']&M;R[30]=An;R[32]=SPB;W,D,L,V,m,A9,AA,AC,n=Dh(O,K,A0,fl,p0)
	try:Y=A.run('pt_handoff3',mx=3*(40+31*D+6*L+V)+2000);o=''
	except Fault as AD:Y=Ax;o=T(AD)
	P={}
	for q in EM:P[q]=P.get(q,0)+1
	Z=A.hits;e=A.txt;f=H(B for(A,B)in zip(e,Z)if A[0]!='@');r=Z[A.lab[Cp]]-1;s=H(B for(A,B)in zip(e,Z)if A=='br x8');J=Dj(A);a=A.counts();v=a.get('chain',0)+a.get(Co,0)+a.get(AM,0)+a.get('pt_flush_sync',0);g=Q.HT_NEW;h=w=0
	if Y!=Ax and K.get(j)is not G:AE=[H(U[A]*O['B'][A][C]for A in B(3,12))for C in B(12)];x={AF for A in K[j]if(AF:=pt_pk(O,AE,A[0],A[1],A[2]))};h=C(x-X(P));w=C(X(P)-x)
	AG=C(EM);AH=v-J[AL]*(L-D)-J[Bf]*D;y=H(B for(A,B)in zip(e,Z)if A=='sub x3, x0, #8, lsl #12');z=AH==(5 if fl==9 else 4)*AG+n+15*y
	try:i=MEM.rd(PTB,8)==A9 and N(MEM.rd(A,8)==4089 and MEM.rd(A+8,8)==19088743 for A in AA)
	except Fault:i=A5
	AI=Y==AB and P==W and h==0 and i and z and y==m and r==D and s==L and f==J['pre']+(J[Bv]+J[AL])*D+J[AL]*(L-D)+J[Bf]*D+V and v==V+J[AL]*(L-D)+J[Bf]*D and f==g[A8]-BN+g[AK]*D+g[AJ]*L+V;return E(ok=I(AI),end=Y,fault=o,leaves=C(EM),want=H(W.values()),cands=D,rows=L,E=V,flushes=m,rows_emitting=AC,rows_skip=n,ident=I(z),dyn=f,c_run=r,R_run=s,ball_missing=h,state_ok=I(i),extras=w,mismatch=0 if P==W else C(X(P.items())^X(W.items())))
def Dj(A):
	if hasattr(A,'sh'):return A.sh
	B=lambda g:H(1 for A in A.sg if A==g);D=A.lab[Cp];C=D
	while not A.txt[C].startswith(B6):C+=1
	A.sh=E(hand=B(Cn)+B(Cm)+B(Cl),sent=C-D+1,exit=B(Be),node=B(Ab),row=B(Aa),last=B(AM));A.sh['pre']=A.sh[Bd]+A.sh['sent']+A.sh['exit'];return A.sh
def Z(O,A,nodes,fl=8,tmut=0,p0=EBB,keep=0,stop=0):
	pt_mem(O,A,fl,tmut);B=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,E=0,dyn=0,faults=0,bad=0,flushes=0,ball_missing=0,rows_emitting=0,rows_skip=0,flavour=fl)
	for G in nodes:
		C=Di(O,A,G,fl,p0);B[v]+=1;B[D]+=C[D];B[e]+=not C[D];B['faults']+=C['end']==Ax
		for F in(C0,s,x,j,Bc,Aw,'ball_missing',Cx,Bb):B[F]+=C[F]
		if not C[D]and Ck not in B:B[Ck]=C
		if keep:B.setdefault('runs',[]).append(C)
		if stop and not C[D]:break
	A.use();B[D]=B[e]==0 and B[v]>0;return B
DI,DJ,DK,m,STKB=1879048192,1895825408,1912602624,1929379840,1946157056
def DF(O,u,c):
	D=Q._add_st_f3;E=O[r];A=[]
	for F in B(3):
		C=0
		for G in B((c+F)%3):C=D(C,E[1])
		A.append(O[BC][D(u,C)])
	return A[0]*64+A[1]*8+A[2]
def pt_bmem(O,A,fl=8,cell=(0,1),bins=(0,1),add=0):
	B=A.sym;F,G,H,I=B[A0],B[Ay],B[AN],B[AE]
	if not add:MEM.reg=[];MEM.pg={}
	for(E,C)in((ORBA,16384),(STKB,8192),(C9,B['S_SIZE']+8192),(AW,1<<36),(DIRB,8<<2*F+G),(AD,8<<H+I+1),(g,58320),(AG,17496),(A1-(1<<20),2<<20),(DI,65536),(DJ,1<<19),(DK,4096),(m,4194304)):MEM.add(E,E+C)
	MEM.add(Ao,Ao+(8<<40),lambda a:D6((a-Ao>>3)+1));J=lambda n,v:MEM.wr(ORBA+B[n],8,v&M)
	for(C,D)in((Ba,O[A3][1]),('O_EK1',O[B0][1]),('O_GW0',O[BD][0]),('O_MU10',O[c][1][0]),('O_K0',O[A3][0]),('O_DA1',O[p][1]),('O_DB1',O[t][1]),('O_LUT',Ao),('O_DA0',O[p][0]),('O_DB0',O[t][0]),('O_MU21',O[c][2][1]),('O_MU20',O[c][2][0]),('O_DA2',O[p][2]),('O_DB2',O[t][2]),('O_K2',O[A3][2]),('O_EK2',O[B0][2]),('O_AE0',O[r][0]),('O_AE1',O[r][1]),('O_AE2',O[r][2]),('O_FLAV',fl-8),('O_A0',O['A0']),('O_B0',O['B0']),('O_PTRS',PTB),('O_PTR0',EBB),('O_DIR',DIRB),('O_E3',AD),('O_ARENA',AW),('O_REC',g),('O_P2',AG),('O_EMPTY',AV),('O_EMPTY3',BL),('O_SCR',C9),('O_GLB',GCA),('O_SENT',DE),('O_CELL0',cell[0]),('O_CELL1',cell[1]),('O_BIN0',bins[0]),('O_BIN1',bins[1])):J(C,D)
	for(C,D)in(('G_M3X',A1),('G_MB',AF),('G_TB8',AH[0]),('G_TB9',AH[1]),('G_LANE',DI),('G_SOFL',DJ),('G_BAD',DK),(C1,m)):MEM.wr(GCA+B[C],8,D)
def AI(A,lab,x0=0,x1=0,stops=(),hooks=G):
	for D in B(C(R)):R[D]=0
	R[28]=ORBA;R[30]=STOPA;R[32]=STKB+4096;R[0]=x0;R[1]=x1;return A.run(lab,stops=stops,hooks=hooks)
def Dk(kv,p):
	A=[]
	for C in B(1200):
		A+=[MEM.rd(p,8),MEM.rd(p+8,8),MEM.rd(p+16,8)];p+=24
		if A[-1]%kv[AO]//kv['K']>=kv[AP]:return A
def pt_pair_cost(O,A,f1,bp):
	K=pt_kv(A);b=A.sym;F=1<<b[A0];c=b[Ai];G=pt_geo(O,f1,bp);d=H(1 for(A,B,B)in G if A<=0);s=C(G)-d;I=C(G);J=E(pair_init=38,gen_neg=29*d+d//3+7,gn_to_gp=22,gen_pos=29*s+s//3+7)
	if not G:J.update(pair_post=14,pair_empty=9+10*(F//32)+2);return J
	t=not(S(B for(A,B,A)in G)>>32>=-K[Az]and P(B for(A,A,B)in G)>>32<=K['K']-4-K[Az]);U={0};e=f=0;V={};W={};M={}
	for(A2,u,v)in G:
		g=u>>c&F-1
		if g:
			D=F-g;U.add(D);e+=1;V[D]=V.get(D,0)+1
			if D not in M:M[D]=1
		i=v>>c&F-1
		if i:
			D=F-i;U.add(D);f+=1;W[D]=W.get(D,0)+1
			if D not in M:M[D]=0
	B=a(U);w=C({A>>4 for A in B if A});x=C({A>>4 for A in B if A and A>>3&1==1});J.update(pair_post=19,bp_scan=5*(F//16)+5*w+x+7*(C(B)-1),pair_arr_init=10)
	if t:
		j=k=l=m=0
		for(L,n)in h(B):
			N=(B[L+1]if L+1<C(B)else F)-n;X=pt_rows(O,f1,n,bp);o=pt_pieces(X,K);y=C(X);j+=8+(N&1)+2+(3*(N>>1)if N>>1 else 0)+2;k+=2;Y={}
			for(p,A3,A4)in o:Y[p]=Y.get(p,0)+1
			l+=H(11+17*A for A in Y.values())+11*(I-y)+6*H(1 for(B,A,C)in o if not 0<=A+K[Az]<=K['K']-3);m+=7 if X else 4
		J.update(pair_arr=j+3,rows_fast=k,rows_slow=l,rows_post=m);return J
	Z=C(pt_rows(O,f1,0,bp));z=20+21*I+6*e+7*f+3*Z+(I-Z)+(20 if Z else 15);q=lambda K:3+(10*(K>>4)if K>>4 else 0)+4+((K>>1)&7)+1+(1 if K&1 else 0)+2;Q=q(B[1]if C(B)>1 else F);_n64=(24*I+63)>>6;_q=(_n64-1)>>4
	for L in range(1,C(B)):
		R=B[L];N=(B[L+1]if L+1<C(B)else F)-R;Q+=4+19*V.get(R,0)+15*W.get(R,0)+M[R];T=C(pt_rows(O,f1,R,bp))
		if T==I:Q+=4*_n64+(2*_q+8 if _q else 3)
		else:Q+=8+9*T+5*(I-T)+5+(6 if T else 2)
		Q+=q(N)
	J.update(pair_inc_init=z,pair_inc_bp=Q+3);return J
def BP(O,A,keys,fl=8,stop=0):
	P=A.sym;I=pt_kv(A);L=P[A0];U=P[Ay];pt_bmem(O,A,fl);C=E(cases=0,bad=0,arrays=0,instr=0,count_dev=0,slow_pairs=0,empty_pairs=0)
	if AI(A,Cj)!=d:C[e]+=1
	if[MEM.rd(AV,8),MEM.rd(AV+8,8),MEM.rd(AV+16,8)]!=[0,0,I['K']*(I[Bi]+I[AP])]or MEM.rd(BL,8)!=0 or MEM.rd(BL+8,4)!=1<<31 or MEM.rd(DE,4)!=1<<31:C[e]+=1;C['empty_init_bad']=1
	for(F,G)in keys:
		A.clear();V=AI(A,'pt_pair',F,G);J=A.counts();C[C2]+=1;K=V==d;C['instr']+=H(J.values())
		try:
			for Q in B(1<<L):
				R=pt_rows(O,G,Q,F);M=MEM.rd(DIRB+8*(G<<L+U|F<<L|Q),8);W=DH(O,R,I);C['arrays']+=1;K&=M==AV if not R else M!=AV and Dk(I,M)==W
				if stop and not K:break
			N=pt_pair_cost(O,A,G,F);S={A:(J.get(A,0),N.get(A,0))for A in X(J)|X(N)if J.get(A,0)!=N.get(A,0)}
			if S:C[Am]+=1;C.setdefault(Ci,(F,G,S))
			C['empty_pairs']+=not pt_geo(O,G,F);C[Ch]+=J.get('rows_slow',0)>0
		except Fault as Y:K=A5;C[Ax]=T(Y)
		C[e]+=not K
		if stop and(not K or C[Am]):break
	A.use();C[D]=C[e]==0 and C[Am]==0 and C[C2]>0;return C
def CB(O,A,cells,bins,fl=8):
	n='e3_build_last';h='e3_build_empty';g='e3_build_grow';i='cells';N=bins;j=A.sym;o=j[A0];U=j[AE];J=E(cells=0,bad=0,lists=0,empty=0,instr=0,count_dev=0);p=(1<<U)+1;N=a(X(N)|{0,p-1});u=pt_kv(A)
	for P in cells:
		pt_bmem(O,A,fl,cell=(P,P+1));AI(A,Cj);q=iter(N[1:]);v=[0]
		def r():
			A=BF(q,G)
			if A is not G:R[7]+=8*(A-1-R[9]);R[9]=A-1
		A.clear();s=AI(A,'pt_e3_build',hooks={'.Le3_nx':r});V=A.counts();J[i]+=1;W=s==d;J['instr']+=H(V.values());Q=0;L=pt_e3(O,P,1<<U);k=C(L[1])if L else 0;Y=max(0,min(0,L[0]+k-1)-L[0]+1)if L and L[0]<=0 else 0;l=k-Y;F=E(e3_build_cell=24,e3_cell=20,e3_cell_neg=28*Y+(9 if Y<121 else 2),e3_cell_mid=5,e3_cell_pos=28*l+(9 if l<120 else 2),e3_cell_end=4,e3_build_bin=0,e3_build_cand=0,e3_build_grow=0,e3_build_last=0,e3_build_empty=0,e3_build_next=3*C(N)+10)
		for(t,Z)in DQ(N):
			S=pt_e3(O,P,Z);K=C(S[1])if S else 0;b=MEM.rd(AD+8*(P<<U+1|Z),8);J['lists']+=1
			if not S:W&=b==BL;J['empty']+=1
			else:W&=MEM.rd(b,8)==S[0]&M and[MEM.rd(b+8+4*A,4)for A in B(K+1)]==[A<<o for A in S[1]]+[1<<31]
			if Z==1<<U:
				F[At]+=2;F[g]+=2;T=K-Q
				if K:F[n]+=25+5*T+9*K
				else:F[n]+=10+5*T;F[h]+=2
			else:
				F[At]+=2
				if t==0 or K>Q:
					T=K-Q
					if K:F[g]+=29+5*T
					else:F[g]+=19+5*T;F[h]+=2;Q=K;continue
				if not K:F[At]+=1;F[h]+=2
				else:m,c=CG(K,8);F[At]+=10+(1 if m else 0);F['e3_build_cand']+=10*m+1+(4 if c&4 else 0)+1+(3 if c&2 else 0)+1+(5 if c&1 else 1)
			Q=K
		f={A:(V.get(A,0),B)for(A,B)in F.items()if V.get(A,0)!=B};J[Am]+=I(f)
		if f:J.setdefault(Ci,f)
		J[e]+=not W
	A.use();J[D]=J[e]==0 and J[Am]==0 and J[i]>0;return J
def CC(O,A,fl=8,only=3):
	M=A.sym;G=Q._add_st_f3;P=O[r];pt_bmem(O,A,fl);A.clear();S=E(bad=0)
	for X in B(C(R)):R[X]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;D=A.run('pt_wheel_static')==d
	for Y in('pt_bms_build','pt_rec_build','pt_p2_build'):D&=AI(A,Y)==d
	D&=N(MEM.rd(C9+M['S_BMS']+A,1)==O[BC][A]for A in B(729));J=[]
	for F in B(729 if only&1 else 0):
		T=[MEM.rd(g+80*F+8*A,8)for A in B(10)];J.append(T[0]==g+80*G(F,P[2]))
		for U in B(3):J+=[T[1+3*U+A]==AH[fl-8]+DF(O,F,U)*M[A_]+8*A for A in B(3)]
	D&=N(J)
	for V in B(3 if only&2 else 0):
		for F in B(729):
			L=0
			for Z in B(V):L=G(L,P[2])
			D&=MEM.rd(AG+8*(V*729+F),8)==g+80*G(F,L)
	W=A.counts();A.use();S.update(ok=I(D),instr=H(W.values()),counts=E((A,W.get(A,0))for A in('wheel_static','ladd','bms_build','rec_build','p2_build')),bad=K(not D));return S
def CD(O,A):
	F=A.sym;pt_bmem(O,A);D=F[Cg];B=[]
	for(G,H,I)in((Ba,D,0),(Ba,D+1,1),('O_EK1',(1<<39)-1,3),('O_EK2',(1<<39)-1,5),('O_GW0',1<<63,4)):pt_bmem(O,A);MEM.wr(ORBA+F[G],8,H);AI(A,Cf);B.append(R[0]==I)
	pt_bmem(O,A);AI(A,Cf);B.append(R[0]==0);return E(ok=N(B),cases=C(B),CHK_K1=D)
def CE(A,rows=6,only=3):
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
def Dl(O,A,npairs=10,ncells=2,nbins=24,seed=1):
	X=npairs;K=A.sym;Y,R,Z,S=K[A0],K[Ay],K[AN],K[AE];L=random.Random(seed);G=[]
	for f in B(X):g=L.randrange(1<<Y);h=L.randrange(1<<R);G.append(H(pt_pair_cost(O,A,g,h).values())+8)
	M=H(G)/C(G);i=H((A-M)**2 for A in G)/(C(G)-1)/C(G);F=[]
	for f in B(ncells):
		a=L.randrange(1<<Z);j=[L.randrange(1<<S)for A in B(nbins)];N=[]
		for k in j:
			D=pt_e3(O,a,k);b=C(D[1])if D else 0
			if not b:N.append(8)
			else:c,T=CG(b,8);N.append(18+(1 if c else 0)+10*c+(4 if T&4 else 0)+(3 if T&2 else 0)+(5 if T&1 else 1))
		D=pt_e3(O,a,1<<S);I=C(D[1])if D else 0;U=max(0,min(0,D[0]+I-1)-D[0]+1)if D and D[0]<=0 else 0;d=I-U;l=63+28*U+(9 if U<121 else 2)+28*d+(9 if d<120 else 2)+29*(I+1)+5*I+13+(19+9*I if I else 6);F.append(l+(1<<S)*H(N)/C(N))
	V=H(F)/C(F);m=H((A-V)**2 for A in F)/(C(F)-1)/C(F)if C(F)>1 else .0;P=1<<Y+R;Q=1<<Z;W=120811+8*(1<<R)+7+P*M+Q*V;e=(P*P*i+Q*Q*m)**.5;return E(pairs_sampled=X,mean_pair=J(M),est=J(W),se=J(e),pair_part=J(P*M),e3_part=J(Q*V),log2_est=J(log2(W),3),log2_bound=J(log2(W+3*e),3))
def Dm(O,A):
	D=A.sym;pt_bmem(O,A);MEM.add(SPB-4096,SPB+8192)
	for G in B(C(R)):R[G]=0
	R[28]=ORBA;R[30]=STOPA;R[32]=SPB;MEM.wr(SPB+D[Bg],2,4660);F=A.run('pt_frame_init')==d;F&=N(MEM.rd(SPB+A,8)==B&M for(A,B)in CA(O,D))and MEM.rd(SPB+D[Bg],2)==0;F&=[R[16],R[17],R[26],R[27],R[29],R[28]]==[Ao,PTB,O[p][0],O[t][0],O[c][1][0]&M,DIRB];A.use();return E(ok=I(F),slots=C(CA(O,D))+1)
Aq=29184<<32,29440<<32
def BQ(A,fl=8,regs=(5,300),full=1):
	V=regs;O=full;G=fl;F=A.sym;P=F[z];K=F[Bj];D=F['SLOTN'];Q=F[A_];Y={};MEM.reg=[];MEM.pg={};l=28*P+2;S=AC+4*l;J=1;L=lambda l:Y.setdefault(l,C(Y)+1)
	def n(a):
		B=a-AC>>2
		if B>=28*P:return 4*L(A.lw[A.lp[Bh]+B-28*P][0])
		C,E=b(B,P);C,F=b(C,7);G,H=b(C,2);D=A.cte(8+G,H,F,E+1);return 4*L(D)if D else 0
	MEM.add(AC,S,n);MEM.add(S,S+16,lambda a:A.by[a-S])
	for(Z,W)in((GCA-4096,16384),(STKB,8192),(m,4194304),(Aq[0],512*Q),(Aq[1],512*Q)):MEM.add(Z,Z+W)
	for(W,o)in((C1,m),('G_TB8',Aq[0]),('G_TB9',Aq[1])):MEM.wr(GCA+F[W],8,o)
	for M in B(C(R)):R[M]=0
	R[30]=STOPA;R[32]=STKB+4096;R[0]=GCA;R[1]=G-8;A.clear();a=Ce if O else'pt_tb_fb';J&=A.run('pt_tb_build',stops=(a,))==a;X=random.Random(G)
	for N in B(8):
		for c in B(2):
			for d in B(D):J&=MEM.rd(m+8*((N*2+c)*D+d),8)==AC+4*L(BO(A,G,N,0,d,c))
	e=0
	if O:
		for N in B(8):
			for M in B(2*D):
				for T in(0,X.randrange(K),X.randrange(K),K-1):J&=MEM.rd(m+65536+8*((N*2*D+M)*K+T),8)==AC+4*L(BO(A,G,N,T%3,M%D,M//D));e+=1
		f,p=R[0],R[1]
		for U in V:
			g=[0]
			def q():
				g[0]+=1
				if g[0]==1:R[5]=U;R[0]=f+U*Q
				else:raise Ak(Cd)
			R[0]=f;R[1]=p;J&=A.run(Ce,hooks={'.Lrg_r':q})==Cd
			for h in B(3):
				r=U>>3*(2-h)&7
				for s in B(800):i=X.randrange(F[AO]);j,T=b(i,K);J&=MEM.rd(Aq[0]+U*Q+8*(h*F[AO]+i),8)==AC+4*L(BO(A,G,r,T%3,j%D,j//D))
	k=A.counts();A.use();return E(ok=I(J),instr=H(k.values()),counts=E((A,k.get(A,0))for A in('tb_driver','tb_chb3','tb_fb','tb_regions')),chb3_entries=16*D,fb_entries_checked=e,regions=BG(V)if O else[],region_entries_checked=2400*C(V)if O else 0,flavour=G)
CF=K(J(1764*389.**2*SB.G_SC))
def AX(txt,seg=G,mac=G):
	H=W.compile(Cc);E=[];C=G;D=0
	for F in txt.split(B4):
		A=F.strip()
		if A[:6]==B3:C=A.split()[1];continue
		if A[:6]==B1:C=G;continue
		if A.startswith('.macro '):D=A.split()[1]
		elif A=='.endm':D=0
		B=F.split(Ad,1)[0].rstrip()
		if(seg and C==seg or mac and D==mac)and B.strip()and not B.endswith(':')and not B.strip().startswith('.')and H.match(B):E.append(B.strip())
	return E
def DL(txt):
	F=W.compile(Cc);C={};A=G
	for E in txt.split(B4):
		D=E.strip()
		if D[:6]==B3:A=D.split()[1];C.setdefault(A,0);continue
		if D[:6]==B1:A=G;continue
		B=E.split(Ad,1)[0].rstrip()
		if A is G or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if F.match(B):C[A]+=1
	return C
def BR(d,fn='kernels_pt.s',txt=G,H=G):
	L=txt;H=H or Q.HT_NEW;C=(L if L is not G else Aj.ko(d+'/'+fn).read()).split(CK)[0];B=DL(C);M=Q.count_kernel_segments(d+'/'+fn)if L is G else G;S=AX(C,Ab);O=1+BF(A for(A,B)in h(S)if B.startswith(B6));P=B[Cn]+B[Cm]+B[Cl];A=E(row=B[Aa],node_L2=B[Ab],last_tail=B[AM],node=B[Ab]+B[AM],hand_segments=P,sentinel=O,exit=B[Be],jump_in=BN,hand=BN+P+O+B[Be],empty_patch=B[Ab]+B[Aa]+B[AM]);A[Cb]=AX(C,mac='ROWDISP')==AX(C,Aa)and AX(C,AM)==['b .Lp_top2']and AX(C,Co)==AX(C,Aa)and Ca in C;F=J=0
	for R in Aj.ko(d+CZ):
		K=R.strip()
		if K.startswith(B3):J=K.split()[1]=='body_3';continue
		if K.startswith(B1):J=0
		if J and K.startswith('stp x6, x7, [sp, #336]'):F=1
		if J and F and W.match('\\s+[a-z][a-z0-9.]*\\b',R.split(Ad,1)[0].rstrip()):F+=1
	A[BZ]=F-1 if F else 0;A[CY]=Q.fp_prices_from_kernels(d+CZ)[0][2]-A[BZ]+A[Bd];A[CX]=M is G or N(M.get(A,0)==B for(A,B)in B.items());A['charged']=E(row=H[AJ],cand=H[AK],hand=H[A8],source='v20_lat_b2.HT_NEW');A[D]=I(A[AL]==H[AJ]and A[Bv]==H[AK]and A[Bd]==H[A8]and A['empty_patch']==A[Bv]+A[AL]and A[BZ]==Q.PT_OLD_HAND and A[CY]==Q.FP_CL[2]-Q.PT_OLD_HAND+H[A8]and A[CX]and A[Cb]);A['segment_ops']={A:B for(A,B)in a(B.items())if A[:2]in('ha','no','ro','l3','nu')};return A
def Dn(t,old,new,n=1):A=old;assert t.count(A)==n,A;return t.replace(A,new)
Do=('node_L2: wrong ubfx field of f1 (directory key)',L,' ubfx x2, x21, #CW, #NF\n',' ubfx x2, x21, #(CW+1), #NF\n'),('hand-off: msub -> madd (sign of the level-1 centre)',L,' msub x21, x11, x3, x7\n',' madd x21, x11, x3, x7\n'),('node_L2: C1 recurrence with the wrong sign',L,' sub x21, x21, x2\n sub x22, x22, x8\n',' add x21, x21, x2\n sub x22, x22, x8\n'),('node_L2: c0 recurrence uses MU21 instead of MU20 (wrong recurrence register)',L,' sub x22, x22, x8\n',' sub x22, x22, x2\n'),('node_L2: node base built from the wrong register',L,' madd x24, x3, x8, x20\n',' madd x24, x3, x8, x23\n'),('node_L2: directory index f1 field one bit too high (wrong key bit)',L,' bfi x6, x2, #DIRF1SH, #NF\n',' bfi x6, x2, #(DIRF1SH+1), #NF\n'),('node_L2: t0 = d0 >> 31 (wrong asr)',L,' asr x5, x8, #32\n',' asr x5, x8, #31\n'),('hand-off: wheel state of the prefix (U3) ignored',L,' ldrh w8, [sp, #FR_U3]\n',' mov x8, xzr\n'),('chain tails swapped (last <-> non-last)',L,' .if \\ell == 0\n ROWDISP\n',' .if \\ell == 1\n ROWDISP\n'),('wrong chain tail: the last chain branches to the row dispatch',L,Ca,' b .Lp_row\n .endif\n .endm\n .macro LBLT'),('chain advance ADV9: x5 advances by 3*DB0 instead of 9*DB0 (wrong stride)',CJ,' add x5, x5, x14\n',' add x5, x5, x13\n'),('chain family map (famof_tab): masks 4 and 5 swapped (wheel pattern)',L,' .byte 0, 4, 2, 6, 1, 5, 3, 255\n',' .byte 0, 4, 2, 6, 5, 1, 3, 255\n'),('chain-start table CHAFAM: family-1 mapped to family-2 tower',L,' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 1, %_n\n',' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 2, %_n\n'),('E9 flush stub: pointer reset one word short (E9, forced flush)',BY,' add x0, x3, #56\n str x0, [x2]\n',' add x0, x3, #8\n str x0, [x2]\n'),('builder: LUT index +1 (T[i] convention off by one)',AZ,' umulh x4, x3, x22\n ldr x4, [x24, x4, lsl #3]\n',' umulh x4, x3, x22\n add x4, x4, #1\n ldr x4, [x24, x4, lsl #3]\n',2),('builder: BL initial value loses its -1 (outward rounding)',AZ,' sub x5, x27, x2\n sub x5, x5, #1\n mov x3, #CELLW',' sub x5, x27, x2\n mov x3, #CELLW'),('builder: row key drops +1 on lo increment',AZ,' sub x4, x4, #(KKEY-1)\n str x4, [x8, #16]\n',' sub x4, x4, #KKEY\n str x4, [x8, #16]\n'),('builder: dropped null row (shared empty entry loses the last flag)',AZ,' mov x3, #(KKEY*(NULLSLOT+LASTADD))\n str x3, [x2, #16]\n',' mov x3, #(KKEY*NULLSLOT)\n str x3, [x2, #16]\n'),('builder: E3 list bin index shift PB+1','t3e',' lsr x2, x2, #PB\n cmp x2, x25\n',' lsr x2, x2, #(PB+1)\n cmp x2, x25\n'),('builder: wheel record block c=1 mixes the masks',BX,' lsl x2, x23, #6\n add x2, x2, x24, lsl #3\n add x2, x2, x22\n',' lsl x2, x23, #6\n add x2, x2, x22, lsl #3\n add x2, x2, x24\n'),('builder: P2 multiple of AE2 for c2=1,2 swapped',BX,' csel x7, x8, x9, eq\n',' csel x7, x9, x8, eq\n'),('builder: rec_build region base always from the emit8 table (flavour ignored)','t3w9',' ldr x15, [x3, x2, lsl #3]\n',' ldr x15, [x3]\n'),('gate: EK2 comparison inverted',n,' mov x0, #5\n b.lo .Lck_ret\n',' mov x0, #5\n b.hs .Lck_ret\n'),('row dispatch: key load advances 16 bytes',L,'.Lp_row:\n ldp x2, x5, [x19], #16\n ldr x9, [x19], #8\n','.Lp_row:\n ldp x2, x5, [x19], #16\n ldr x9, [x19], #16\n'),('global: M3X table value step 728 instead of 729','t3g1',' add x5, x5, #729\n cmp x5, #2187\n',' add x5, x5, #728\n cmp x5, #2187\n'),('global: MB table increment 8 instead of 24','t3g2',' add x6, x6, #24\n sub x8, x6, #72\n',' add x6, x6, #8\n sub x8, x6, #72\n'),('global: chain table region block r=2 copies the b1 block','t3t2',' csel x10, x8, x10, eq\n',' csel x10, x7, x10, eq\n'),('gate: K1 limit raised by 64',n,' mov x2, #CHK_K1\n',' mov x2, #(CHK_K1+64)\n'),('hand-off count off by one (an extra instruction in handoff3a)',Av,' ldr x13, [sp, #FR_E3]\n',' nop\n ldr x13, [sp, #FR_E3]\n'),('candidate price 26 -> 27 (an extra instruction in node_L2)',Av,' ldr w6, [x10], #4\n tbnz w6, #31, .Lp_exit',' nop\n ldr w6, [x10], #4\n tbnz w6, #31, .Lp_exit')
def Dp(d,O,nodes,keys,cells,bins,e,n1,fl_nodes=G):
	W=fl_nodes;R=nodes;X=Aj.ko(d+B_).read();M=[];l=G
	for(S,B,b,c,*f)in Do:
		g=time.time();P=Dn(X,b,c,*f);K=E(name=S,test=B)
		try:
			if B==Av:A=BR(d,txt=P)[D]
			else:
				F=AU(P,ext=(AS,AB),sink=B in(L,BY))
				if B==L:A=Z(O,F,R,8,stop=1)[D]
				elif B==CJ:A=Z(W[0],F,W[1],8,stop=1)[D]
				elif B==BY:A=Z(O,F,R[:2],9,p0=EBB+32768-24,stop=1)[D]
				elif B==AZ:A=BP(O,F,keys,stop=1)[D]
				elif B=='t3e':A=CB(O,F,cells,bins)[D]
				elif B==BX:A=CC(O,F,only=1 if'block c=1'in S else 2)[D]
				elif B=='t3t':A=BQ(F,8,())[D]
				elif B=='t3t2':A=BQ(F,8,(300,))[D]
				elif B=='t3w9':A=CC(O,F,9,only=1)[D]
				elif B=='t3g1':A=CE(F,2,1)[D]
				elif B=='t3g2':A=CE(F,2,2)[D]
				else:A=CD(O,F)[D]
		except(Fault,KeyError,Cw,IndexError,TypeError,StopIteration,AssertionError)as h:A=A5;K['exception']=type(h).__name__
		K[BW]=not A;K['sec']=J(time.time()-g,3);M.append(K)
	T=AU(X,ext=(AS,AB),sink=1);A=Z(O,T,R,8,tmut=1,stop=1)[D];M.append(E(name='chain table ignores the wheel rule (bad_f3): test-sensitivity control on the table spec',test=L,caught=not A));Y=E(Q.HT_NEW)
	for(U,P)in((AJ,5),(AK,25),(A8,37)):a=E(Y);a[U]=P;M.append(E(name='charged %s %d -> %d'%(U,Y[U],P),test=Av,caught=not BR(d,H=a)[D]))
	for(S,i,j)in(('spec: rho-bin top of the patch rows replaced by the bin bottom (outward rounding dropped)',2,0),('spec: E3 patch-bin index one bin too low (one-bin margin dropped)',3,0),('spec: cell extents dropped (INFO: exhaustive key-space scans cover cell extents)',1,1)):K=BH(O,n1,e,i,kv=pt_kv(T));M.append(E(name=S,test=A4,caught=not K[D],missed=K[AA],informational=I(j)))
	K=BH(O,n1,e//5,kv=pt_kv(T));M.append(E(name='certificate weakened to eps/5',test=A4,caught=not K[D],over_eps=K[A9]));k=E(O,DA=[Q._mr_da(A[:6])for A in O['B']],DB=[Q._mr_db5(A[6:])for A in O['B']],A0=Q.A_OFF_MR,B0=Q.B_OFF_MR<<5);M.append(E(name='descriptor in the units of v20_lat_b2.py',test=L,caught=not Z(k,T,R,8,stop=1)[D]));V=[A for A in M if not A.get('informational')];return E(mutants=M,n=C(V),n_caught=H(A[BW]for A in V),all_caught=N(A[BW]for A in V))
def DM(pb):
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
	S,U,V=Q.DESC.bareiss_lll_12d(F,O.G6,1764,1000,A5,3,4,(24,25),True);return A,F,U,V,CF
def Dq(orbs,k):A=orbs;D=a(B(C(A)),key=lambda i:A[i][0]);E=C(D);return[A[D[S(E-1,(2*B+1)*E//(2*k))]]for B in B(k)]if k>1 else[A[D[E//2]]]
def Dr(A):D=A.sym[z];E=A.mac['CHAFL'][1];F=BF(A for A in A.mac[Ct][1]if A[0]=='r');return I([A[1]for A in A.dq]==[('8','0'),('8','1'),('9','0'),('9','1')]and[A[1]for A in E]==['CHAFAM \\f, \\ell, %d'%A for A in B(7)]and A6(F[1],A.sym)==D and A.da.get('ct_base')==(0,0,0)and A.da.get(Bh)==(0,0,4)and A.da.get(Cr)==(2,0,4)and C(A.by)==8 and A.by[7]==255)
def DN(A):return N(A.sym.get(B)==C for(B,C)in k.items())and Dr(A)
def AY(t,q,ks):
	for A in ks:t[A]=t.get(A,0)+q[A]
def DO(orbs):A=E(pt_gate_pct=PT_GATES[PT_G]/100,stor_bound_eps_or_max_pct=float(SB.EPS_OR_MAX)*100,ok=Fr(PT_GATES[PT_G],10000)==SB.EPS_OR_MAX);return A,E(orbit_T_is_production=N(A[4]==CF for A in orbs),ok=N(A[4]==CF for A in orbs))
def DP(A,d=G):
	assert EBB%65536==0;G=EBB;L=EBB+65536;D=EBB+131072;H=A2+800;S=A2+808;J=A2+1600;T=A2+2400;MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(G,G+(1<<20));MEM.add(PTB,PTB+4096);MEM.wr(G,8,H);MEM.wr(G+24,8,1);MEM.wr(L,8,S);MEM.wr(L+24,8,2);MEM.wr(D,8,0);MEM.wr(D+24,8,0);MEM.wr(SPB+480,8,19);V.clear();V[H]=G+64;V[S]=L+64;V[J]=D+64;V[T]=D+64;BJ[0]=1;M={1:{},2:{}};N={1:{},2:{}};W=[]
	def i():
		A=R[3]-8;C=MEM.rd(A+24,8);assert A in(G,L)and C==(1 if A==G else 2)and MEM.rd(A,8)!=0 and MEM.rd(A+8,8)==4089 and MEM.rd(A+16,8)==19;W.append(C);import struct as F
		for D in B(64,32776,8):E=F.unpack_from('<Q',MEM.pg[A+D>>12],A+D&4095)[0];M[C][E]=M[C].get(E,0)+19&255
	try:
		def F(a,b):
			for D in B(C(R)):R[D]=0
			R[1]=8;R[2]=a;R[5]=b;R[32]=SPB;A.run('.Lpt91_0_1',stops=(CL,),mx=96,hooks={'.Lpf_apply':i})
		V[J]=D+64+32696;F(H,U+8);F(H,U+16);F(S,U+24)
		for X in B(3):F(T,U+8*(10+X))
		F(J,U+32704);Z=V[J]==D+32768 and MEM.rd(D+32760,8)==U+32704 and C(W)==0;F(J,U+32712);a=V[J]==D+64 and MEM.rd(D+32768,8)==U+32712 and C(W)==0 and MEM.rd(D+24,8)==0 and V[T]==D+88 and V[H]==G+80;F(J,U+32720);b=V[J]==D+72 and MEM.rd(D+64,8)==U+32720 and MEM.rd(G+64,8)==U+8 and MEM.rd(L+64,8)==U+24
		for(P,O,Q,j)in((1,H,G,(1,10001)),(2,S,L,(20001,))):
			V[O]=Q+64
			for K in j:
				F(O,U+8*K);N[P][U+8*K]=19;import struct as k
				for X in B(1,4087):c=U+8*(K+X);e=Q+64+8*X;l=MEM.pg.setdefault(e>>12,CH(4096));k.pack_into('<Q',l,e&4095,c);N[P][c]=19
				V[O]=Q+64+32696;F(O,U+8*(K+4087));F(O,U+8*(K+4088));N[P][U+8*(K+4087)]=19;N[P][U+8*(K+4088)]=19;assert V[O]==Q+64 and MEM.rd(Q+24,8)==P
		F(H,U+240008);F(H,U+240016);F(T,U+7992);f=MEM.rd(G,8);g=f==H and(V[f]-(G+64))//8==2 and MEM.rd(D,8)==0;h=W==[1,1,2]and M[1]==N[1]and C(M[1])==8178 and M[2]==N[2]and C(M[2])==4089;Y=__import__('v25_verify').verify_fb_swap(d)if d else True;return E(ok=I(Z and a and b and g and h and Y),align_64k=True,hit_4088_ok=I(Z),hit_4089_dummy_no_wake_ok=I(a),hit_4090_reset_ok=I(b),oob_isolation_and_tail_ok=I(g),multi_node_reuse_ok=I(h),fallback_e2e_ok=I(Y),nzcv_final_row_flush_ok=I(Y))
	finally:BJ[0]=0;V.clear()
def pt_light(d,orbs=G):
	try:return Ds(d,orbs)
	except A as B:return E(ok=A5,error=type(B).__name__+': '+T(B)[:300],prices=E(ok=A5))
def Ds(d,orbs=G,n1=6,n2=2):
	O=orbs;import fd_bounds as l;b=l.main()['delta1_levels_11_to_2'];assert Fr(D3,1<<64)>=Fr(b)*(1+Fr(1,1<<50)),'PT_D1 below fd_bounds delta1';F=time.time();d=T(d);m=O is G and C(Q.PT_ORB)in(128,256);O=O or BG(Q.PT_ORB)or[DM(A)for A in(47,54,60)];A=E(geometry=E(k),orbits=C(O));M={};A['fd_delta1']=b;A[n],A[q]=DO(O);A[BV]=p=D4(O);M[BV]=time.time()-F;F=time.time();A[BU]=r=BR(d);M[BU]=time.time()-F;F=time.time();H=AU(Aj.ko(d+B_).read(),ext=(AS,AB),sink=1);t=pt_kv(H);M['asm']=time.time()-F;F=time.time();K=E(nodes=0,E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0,per_orbit=[])
	for(c,u)in h(Dq(O,3)):
		R=pt_orb(u);AC,(X,e),w=pt_cert(R['d'],R[Ah],R[q],gate=1<<64);f=D8(R,n1,1+c);V=BH(R,f,X,kv=t);AY(K,V,(v,j,'N',AA,A9,x,s,Bx,B8,B9,BB));K[o]=P(K[o],V[o]);K[i].append(E(log2p=J(log2(R['p']),2),eps_cert_pct=J(X*100/e,4),E=V[j],size_biased=[V[By][A]for A in(x,s,'extra')],ok=V[D]))
		if c==1:S,y,Y,A0=R,X,f,w
	K[D]=K[AA]==0 and K[A9]==0 and K[j]>0 and N(A[D]for A in K[i]);A[A4]=C6(K);A['orbit']=E(log2p=J(log2(S['p']),3),eps_cert_pct=J(y*100/e,5),checks=A0);M[A4]=time.time()-F;F=time.time();A[L]=A1=Z(S,H,Y[:n2],8);A[L][CV]=A2=DN(H);A['t2_e9']=A3=Z(S,H,Y[:1],9,p0=EBB+32768-24);M[L]=time.time()-F;F=time.time();Ap[z]=7
	try:A[BT]=g=Z(S,H,Y[:1],8);g[CU]=7
	finally:Ap.clear()
	M[BT]=time.time()-F;F=time.time();W=random.Random(5);A5=[(W.choice([0,1,W.randrange(1024),1023]),W.randrange(1<<Dt(H)))for A in B(2)];H.sink=0;U=H;A[A7]=E(gate=CD(S,U),pairs=BP(S,U,A5),e3=CB(S,U,[W.randrange(1<<U.sym[AN])],[W.randrange((1<<U.sym[AE])+1)for A in B(8)]));A[A7][D]=N(A[D]for A in A[A7].values());H.sink=1;M[A7]=time.time()-F
	if m:import pt_pop as A6;F=time.time();A[Au]=A6.pp_light(d,H.sym[Cg]);M[Au]=time.time()-F
	A[CT]=a(H.used|U.used);A[CS]=E((A,J(B,3))for(A,B)in M.items());A[CI]=A8=DP(H,d);A[D]=I(p[D]and r[D]and K[D]and A1[D]and A3[D]and g[D]and A2 and A8[D]and A[n][D]and A[q][D]and A[A7][D]and(A[Au][D]if A.get(Au)else 1));return A
def Dt(A):return A.sym[A0]
def pt_full(d,orbs=G,hb=5):
	try:return Du(d,orbs,hb=hb)
	except A as B:import traceback as C;return E(ok=A5,error=type(B).__name__+': '+T(B)[:300],where=C.format_exc()[-400:])
def Du(d,orbs=G,seed=7,hb=5):
	t=hb;u=orbs;R=time.time();d=T(d);X={};AO=u is G;A3=G;w=u;t=S(P(t,1),16)
	if AO:u=[DM(A)for A in(46,47,49,51,53,55,57,59,61)];X['gen_orbits']=time.time()-R;R=time.time();A3,w=Q.ht_stream(t);X['stream']=time.time()-R;R=time.time()
	F=E(geometry=E(k),orbits=C(w),orbits_generated=AO,ht_run=t,orbits_in_T1_T3_T5=C(u),orbits_T1_T3_T5='generated at 2^46..2^61 (pt_gen), as in the first version of this part; the replayed orbits of the run enter T0 and pt_pop');F[n],F[q]=DO(w);F[BV]=Ae=D4(w);F[BU]=Af=BR(d);X['cert_prices']=time.time()-R;R=time.time();y=Aj.ko(d+B_).read();Y=AU(y,ext=(AS,AB),sink=1);A5=pt_kv(Y);F[CV]=Ag=DN(Y);F['key_layout']=E(A5);AP=v,j,'N',AA,A9,x,s,Bx,B8,B9,BB;U=E(maxover_ppm=0,per_orbit=[],**{A:0 for A in AP});K=E(E8=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,E=0,dyn=0,bad=0,faults=0,ball_missing=0,flushes=0,rows_emitting=0,rows_skip=0),E9=G,orbits=0);c=E(K[f]);g=E(K[f]);V=[];A6=E(t1=0,t2=0)
	for(AG,Ai)in h(u):
		AH=time.time();b=pt_orb(Ai);Au,(AI,Ak),Av=pt_cert(b['d'],b[Ah],b[q],gate=1<<64);A1=D8(b,14,seed+AG);A=BH(b,A1,AI,kv=A5);V.append((b,A1,AI));AY(U,A,AP);U[o]=P(U[o],A[o]);U[i].append(E(log2p=J(log2(b['p']),2),eps_cert_pct=J(AI*100/Ak,4),E=A[j],size_biased=[A[By][B]for B in(x,s,'extra')],maxover_ppm=A[o],ok=A[D]));A6[A4]+=time.time()-AH;AH=time.time();A=Z(b,Y,A1[:4],8);AY(K[f],A,[A for A in K[f]if A!=D]);K[f][D]+=A[D]and 1 or 0;K[CR]+=A[v]>0
		if AG%2==0:A=Z(b,Y,A1[:2],9);AY(c,A,[A for A in c if A!=D]);c[D]+=A[D]and 1 or 0
		if AG in(2,6):A=Z(b,Y,A1[:2],9,p0=EBB+32768-24);AY(g,A,[A for A in g if A!=D]);g[D]+=A[D]and 1 or 0
		A6[L]+=time.time()-AH
	C6(U);U[CQ]=H(Dc(V[0][0],A)for A in V[0][1][:2]);U[D]=U[AA]==0 and U[A9]==0 and U[j]>0 and U[CQ]==0 and N(A[D]for A in U[i]);F[A4]=U;X[A4]=A6[A4];X['t2_runs']=A6[L];R=time.time();Ap[z]=7
	try:l=E(K[f]);l=E((A,0)for A in l);A=Z(V[1][0],Y,V[1][1][:4],8);AY(l,A,[A for A in l if A!=D]);l[D]=A[D];l[CU]=7
	finally:Ap.clear()
	K[f]['ok_orbits']=K[f].pop(D);c[CP]=c.pop(D);g[CP]=g.pop(D);K['E9']=c;K[CO]=g;K['chunked']=l;K[CN]=K.pop(CR);AL=K[f];K[D]=AL[e]==0 and AL[v]>=30 and K[CN]>=8 and c[e]==0 and c[v]>0 and g[e]==0 and g[Aw]>0 and l[D]and Ag;r=Q.HT_NEW;A2=E(identity='ops = (PRICE_HAND-1) + PRICE_CAND c + PRICE_ROW R + E ;  E = (5 if E9 else 4) L + B_delta + 15 F',charged=E(PRICE_ROW=r[AJ],PRICE_CAND=r[AK],PRICE_HAND=r[A8]),sets={})
	for(AQ,A)in((f,AL),('E9',c),(CO,g)):Al=AQ!=f;A2['sets'][AQ]=E(hand_offs=A[v],cands_c=A[s],rows_R=A[x],records_L=A[C0],rows_emitting_Rg=A[Cx],rows_skip_Rs=A[Bb],flushes_F=A[Aw],E=A[j],ops=A[Bc],ok=I(A[Bc]==A[v]*(r[A8]-BN)+r[AK]*A[s]+r[AJ]*A[x]+A[j]and A[j]==(5 if Al else 4)*A[C0]+A[Bb]+15*A[Aw]))
	A2[D]=N(A[D]for A in A2['sets'].values());F['accounting']=A2;K[D]=K[D]and A2[D];F[L]=K;X[BT]=time.time()-R;R=time.time();AC,AR=V[0][0],V[-1][0];Am=V[C(V)//2][0];m=random.Random(seed);O=AU(y,ext=(AS,AB));M=E(per_orbit=[],gate=G);AT=O.sym[A0]
	for p in(AC,AR):AV=[(m.choice([0,1,2,m.randrange(1024),m.randrange(1024),1023]),m.randrange(1<<AT))for A in B(14)];An=a({0,(1<<O.sym[AN])-1,m.randrange(1<<O.sym[AN])});AW=[m.randrange((1<<O.sym[AE])+1)for A in B(24)]+[1,2,(1<<O.sym[AE])-1];M[i].append(E(log2p=J(log2(p['p']),2),pairs=BP(p,O,AV),e3=CB(p,O,An,AW),wheel=CC(p,O,8+C(M[i]))))
	M[n]=CD(AC,O);M[D1]=CE(O);M[D2]=BQ(O,8,(300,));M[CM]=BQ(O,9,(),0);M['frame']=Dm(AC,O);AM=AU(y,ext=(AS,AB),over=E(KKEY=12,OFFKEY=6));M['slow_path_variant']=AD=BP(Am,AM,[(m.randrange(1024),m.randrange(1<<AT))for A in B(3)]);AD[Bj]=12;AD[Cs]=6;M[D]=M[n][D]and M[D1][D]and M[D2][D]and M[CM][D]and M['frame'][D]and AD[D]and AD[Ch]>0 and N(A['pairs'][D]and A['e3'][D]and A['wheel'][D]for A in M[i])and N(A['pairs'][C2]>=14 for A in M[i]);F[A7]=M;X[A7]=time.time()-R;R=time.time();F['build_estimate']=AX=E(declared_PT_BUILD_IR=Q.M.PT_BUILD_IR,declared_log2=J(log2(Q.M.PT_BUILD_IR),3),per_orbit=[]);Ao=V[C(V)//2][0]
	for p in(AC,Ao,AR):AZ=Dl(p,O);AZ['log2p']=J(log2(p['p']),2);AX[i].append(AZ)
	AX['note']='INFO: single-orbit estimates (2^46,2^53,2^61); PT_BUILD_IR bounds production-weighted mean (pt_pop)';X['build_est']=time.time()-R;R=time.time();AF,Aa,Aq=V[3];Ar=a(Aa,key=lambda n:(0 if H(C(pt_pieces(B,A5))for(A,A,A,A,B)in pt_cands(AF,n))>=20 else 1,C(pt_cands(AF,n))if C(pt_cands(AF,n))>=3 else 99))[:4];F['t5']=Dp(d,AF,Ar,AV[:1],[0],AW[:5],Aq,Aa[:8],fl_nodes=(V[0][0],V[0][1][:4]));X['t5']=time.time()-R;R=time.time()
	if A3:import pt_pop as As;F[BS]=As.pp_part(d,A3,w,t,O,A5,M[i][0]['wheel']['counts'],DL(y),Y);X[BS]=time.time()-R
	Y.use();O.use();AM.use();Ab=Y.used|O.used|AM.used;Ac={B.group(1)for A in y.split(B4)for B in[W.match('^\\s+([a-z][a-z0-9.]*)\\b',A.split(Ad,1)[0].rstrip())]if B and not A.strip().startswith('.')};F['mnemonics_supported']=DA;F[CT]=a(Ab);F['mnemonics_in_file']=C(Ac);F['mnemonics_not_executed']=a(Ac-Ab);F[CS]=E((A,J(B,3))for(A,B)in X.items());F[CI]=At=DP(Y);F[D]=I(Ae[D]and Af[D]and U[D]and K[D]and M[D]and At[D]and F['t5']['all_caught']and F[n][D]and F[q][D]and(F[BS][D]if A3 else 1));return F