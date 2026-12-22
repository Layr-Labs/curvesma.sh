Ak='pop';AK='all';Bu='null_ev';Bw='//@end';BF='ev_c';AA='K';U='p';Bx=enumerate;BG=divmod;By=bytearray;Bz='in_place_atab_flush';D3='t2_long';Al='//@ntt55_start';B_='.Lp_top2';D4='bl';An=None;C0='chain_table_E9';C4='chain_table_E8';D1='global';C7='orbits_with_runs';C8='flush_E9';C9='ok_runs';CA='exact_ball_selfcheck_bad';CB='orbits';CC='seconds';CD='mnemonics_executed';CE='nmaxpos';CF='geometry_matches_file';CG='pkg_counter_agrees';CH='l3_counted';BH='/kernels_v32.s';D5=' b .Lp_top2\n .else\n ROWDISP_EVEN\n .endif\n .endm\n .macro LBLT';CI='tails_are_the_segments';CJ='^\\s+[a-z][a-z0-9.]*\\b';CK='region';CL='pt_tb_regions';CM='pt_orbit_check';CN='CHK_K1';Ao='e3_build_bin';CO='slow_pairs';CP='dev_ex';CQ='pt_empty_init';CR='first_bad';CS='handoff3c';CT='handoff3b';CU='handoff3a';CV='null_nl';CX=B_;CY='FR_DA2';CW='FR_DA1';CZ='famof_tab';Ca='OFFKEY';Cb='CHAFAM';Cc='.ifndef';Cd=ValueError;Ap=Ak;BM='t2_chunked';BN='prices';BO='cert';BP='caught';D6='t3w';Ce='t2f';BQ='removed_old_handoff_lines';C3='.Lmb_t';C2='cases';C1='G_SCR';BR='O_K1';Cf='rows_skip';D7='rows_emitting';BS='dyn';BT='hand';BU='l3_exit';Bv='node';BV='last';BW='FR_U3';BX='cha_null';BY='NULLSLOT';BZ='KKEY';Ba='.ifdef';Bb='.rept';Bc='.macro';D9='blr';DC='tbz';DD='cbz';DE='wzr';DG='xzr';DH='little';Bd='empty_nodes';Be='unweighted_size_biased_sample';Bf='CW3';Ar='fallback';DI='/kernels_pt.s';Cg='t6';Bg='flushes';Ch='leaves';As='fault';At='PBITS';Au='OFF';Av='REGBYTES';Aw=Bw;Ax='//@seg';Ay='\n';Bh='tbnz';Az='cands_P';A_='rows_P';B1='rows_exec';B3='BMS';B2='c4';BD='GW';B0='EK';B4='C2';B5=next;A=Exception;Bi=list;AZ='t3p';Am='count_dev';AX='row_disp';Aa='node_L2';Ab='.if';Ac='//';Ad='lam';Ae='CW';AM='PRICE_ROW';AN='PRICE_CAND';AL='row';Af='null_last';AO='NF3';A4='SPANK';AP='LASTADD';AQ=tuple;AD='t3';AS='.Ltop_3';A8='PRICE_HAND';AE='EBITS';A9='over';AF='miss';Bj='c3';A3='GX';A5='t1';AB='pt_l3_next';A0='NF';z='NMAXPOS';A6=False;x='rows';w=abs;v='nodes';q='maxover_ppm';u='x';s='cands';y='T';r='AE';t='DB';p='DA';n='gate';i='per_orbit';h=Bx;f='E8';e='bad';d='ret';c='MU';b=BG;o=sorted;Y='#';X=set;a='E';T=str;S=min;j=bool;P=max;N=all;L='t2';J=round;H=sum;K=int;G=An;E=dict;D='ok';C=len;B=range;import random,re as W,struct as C5,time,stor_bound as B6;Ci,Cj,Ck=C5.Struct('<Q'),C5.Struct('<I'),C5.Struct('<H');DJ,DK,DL,DM,DN,DY,DO=W.compile('(\\S+)\\s*-\\s*(\\S+)'),W.compile('\\.[A-Za-z_]\\w*:'),W.compile('([A-Za-z_.$][\\w.$]*|\\d+):\\s*(.*)$'),W.compile('\\s*,\\s*'),W.compile('\\s+'),W.compile('-?(0x[0-9a-fA-F]+|\\d+)'),W.compile('#([^,\\]!\\s][^,\\]!]*)');DP=W.compile('#([^,\\]!]*)');from fractions import Fraction as Fr;from math import isqrt,log2;import v20_lat_b2 as Q,stor_bound as Ag;M=(1<<64)-1;DQ=(1<<32)-1;Cl=1<<32;k=E(CW=26,PB=28,CW3=24,EB=26);k_B=E(CW=28,PB=30,CW3=26,EB=28);PT_SPLIT=1<<58;Ju=700;Cm=40*(1<<64)//10**6+1;KW=100,125,150;Ot=2
def K8(d,lam,T,gate=G,geo=G,isq=isqrt):
	Q=isq;L=gate;M=geo or k;Y,o,R,p=M[Ae],M['PB'],M[Bf],M['EB'];L=L if L is not G else KW[Ot]*(1<<64)//10000;Z=lambda n:Q(n-1)+1;I=lambda a,b:-(-a//b);a=(1<<64)-1;U=1<<32;C=12;V=[S(a,(d[A+1]<<64)//(d[A]*T))for A in B(C)];q=[((d[A]*T<<38)+d[A+1]-1)//d[A+1]for A in B(C)];W=[0]*C
	for A in B(C-1,-1,-1):W[A]=Q((d[A]*T+d[A+1]-1)//d[A+1])+1+H((A+1)//2 for A in W[A+1:])
	J=[H(W[A+1:])+1 for A in B(C)];b=lambda k,D:(P(D-J[k],0)>>13)**2*V[k]>>64;X=E(C1=N(2*w(lam[A][C])<=d[C+1]for A in B(C)for C in B(A)),C2=N(1<<39<=V[A]<a and 0<d[A+1]<d[A]*T for A in B(3)),C3=b(1,120*U+1)>1<<38 and b(2,120*U+1)>1<<38);K=[0]*C;c=0
	for A in B(C-1,0,-1):K[A]=I(J[A]+Q((q[A]>>26)+1<<52)+1+(1<<25),U)+c;c+=K[A]+1>>1
	e=H(K[3:]);f=e+K[2];r=f+K[1];g=(1<<Y)-1+f;h=(1<<Y)-1+J[0]+r;D=[A+1 for A in V[:3]];F=[Z(A)for A in D];i=I(D[1]*g*g+D[0]*h*h,1<<64);j=Z(i);O=8192+J[1];l=(1<<27)+2*O*F[1]+(2*O*F[1]>>30)+I(D[1]*O*O,1<<64)+4+(D[0]>>12)+(D[0]>>37)+2*F[0]+(2*F[0]>>12)+5;s=l+i+(j<<33)+I(j*l,1<<32)+1;t=((1<<p)+(1<<o)<<26)+(F[2]<<R+1)+(F[2]>>38-R)+(D[2]>>64-2*R)+(1<<26)+3;u=I(2*(8192+J[2]+e)*F[2]*1003,1000)+(1<<27)+2;m=Cm+u+t+s;X[n]=m<=L;return N(X.values()),(m,1<<64),X
CERT=[]
def Cn(orbs,gates=KW):
	A=gates;N=Q.M.OP['p_lat'];B=[];O={};D=E(C1=0,C2=0,C3=0);I={A:0 for A in A};R=0;del CERT[:]
	for(T,g,Z,a,b)in orbs:
		F=T>=PT_SPLIT;c=k_B if F else k;d=Ju if F else A[Ot];U,(L,i),G=K8(Z,a,b,gate=d*(1<<64)//10000,geo=c);B.append(L);CERT.append((U,L))
		for V in D:D[V]+=not G[V]
		e=K((log2(T)-N)//1.5);W=O.setdefault(e,[0]*(1+C(A)));W[0]+=1
		if F:R+=not U
		for(f,X)in h(A):Y=not(G['C1']and G[B4]and G['C3'])or L>(Ju if F else X)*(1<<64)//10000;I[X]+=Y;W[1+f]+=Y
	M=lambda e:J(e*100/(1<<64),5);return E(n=C(B),eps_min_pct=M(S(B)),eps_mean_pct=M(H(B)//C(B)),eps_max_pct=M(P(B)),fallbacks_at_gate_pct={A/100:I[A]for A in A},gate_pct=A[Ot]/100,gate_b_pct=Ju/100,bands_1p5bit=[(N+1.5*B,A[0],A[1:])for(B,A)in o(O.items())],ok=D['C1']+D[B4]+D['C3']==0 and I[A[Ot]]==0 and R==0)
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
def Cq(O,x,t):
	C,F=O['d'],O[Ad];D=[t[2],t[1],t[0]]+Bi(x[3:]);E=0
	for A in B(12):E+=Fr((C[A+1]*D[A]+H(F[B][A]*D[B]for B in B(A+1,12)))**2,C[A]*C[A+1])
	return E/O[y]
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
def C6(r):A=r[B1]/P(r[A_],1);B=r[s]/P(r[Az],1);C=(r['N']-r[a])/P(r[a],1);r[Be]=E(rows=J(A,5),cands=J(B,5),extra=J(C,5),note='not production means (weighted by budget+1); production factors derived in pt_pop');return r
def B7(O,nodes,e,mut=0,kv=G):
	J=nodes;A=E(nodes=C(J),E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0)
	for B in J:
		F=KE(O,B[u]);G=Db(O,B,mut);L=KE(O,B[u],e);I=JT(O,B,mut);A[s]+=C(I);A[x]+=H(C(A[4])for A in I);A[B1]+=H(P(1,C(Ke(A[4],kv)))for A in I);A[Az]+=C({A[0]for A in F});A[A_]+=C({A[:2]for A in F});A[a]+=C(F);A['N']+=C(G);A[AF]+=C(F-G);A[A9]+=C(G-L);A[Bd]+=not G
		for M in G-F:A[q]=P(A[q],K((Cq(O,B[u],M)-1)*10**6))
	A[D]=A[AF]==0 and A[A9]==0 and A[a]>0;return C6(A)
def DR(O,nd):
	A=KE(O,nd[u]);J=nd[u];C=0
	if not A:return 0
	D=[A[0]for A in A];E=[A[1]for A in A];F=[A[2]for A in A]
	for G in B(S(D)-1,P(D)+2):
		for H in B(S(E)-1,P(E)+2):
			for I in B(S(F)-1,P(F)+2):C+=((G,H,I)in A)!=(Cq(O,J,(G,H,I))<=1)
	return C
R=[0]*40;DT=[0,0,0,0];NC=0x600000000000;Mq=0x5ffffffffff0;AC=31232<<32
class Fault(A):0
class Ah(A):0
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
MEM=DU();EM=[];Do={};DV={'||':lambda a,b:K(j(a or b)),'&&':lambda a,b:K(j(a and b)),'|':lambda a,b:a|b,'^':lambda a,b:a^b,'&':lambda a,b:a&b,'==':lambda a,b:K(a==b),'!=':lambda a,b:K(a!=b),'<':lambda a,b:K(a<b),'>':lambda a,b:K(a>b),'<=':lambda a,b:K(a<=b),'>=':lambda a,b:K(a>=b),'<<':lambda a,b:a<<b,'>>':lambda a,b:a>>b,'+':lambda a,b:a+b,'-':lambda a,b:a-b,'*':lambda a,b:a*b,'/':lambda a,b:a//b,'%':lambda a,b:a%b};Bk={'||':1,'&&':1,'==':2,'!=':2,'<':2,'>':2,'<=':2,'>=':2,'+':3,'-':3,'|':4,'&':4,'^':4,'*':5,'/':5,'%':5,'<<':5,'>>':5};Cr={}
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
Cs='ldr x28, [x5]','ldr x28, [x5, x27]','ldr x28, [x5, x11]','ldr x28, [x5, x13]','ldr x28, [x5, x15]','ldr x28, [x5, x17]','ldr x28, [x5, x16]','ldr x28, [x5, x4]','ldr x28, [x5, x27, lsl #3]';V={};BJ=[0]
def DW(t,pc,A):
	D='emit address a'
	if A.sink and t=='ldadd x1, x0, [x2]':
		def B():
			B=R[2]&M;C=B-A2
			if C<0 or C&7 or C>>3>=Q.LM:raise Fault(D)
			Cv[0]=B
			if BJ[0]:A=V.get(B,MEM.rd(PTB,8));V[B]=A+R[1]&M;R[0]=A
			else:A=MEM.rd(PTB,8);MEM.wr(PTB,8,A+R[1]&M);R[0]=A
		return B
	if A.sink and t=='str x0, [x2]':
		def B():
			B=R[2]&M;A=B-A2
			if A<0 or A&7 or A>>3>=Q.LM:raise Fault(D)
			if BJ[0]:V[B]=R[0]&M
			else:MEM.wr(PTB,8,R[0]&M)
		return B
	if t in Cs and A.sink:
		C=Cs.index(t);E=(An,27,11,13,15,17,16,4,27)[C];G=3 if C==8 else 0
		def B(_rm=E,_sh=G):
			A=R[5]+(R[_rm]<<_sh if _rm is not An else 0)&M;B=A-F
			if B<0 or B&7 or B>>3>=Q.LK:raise Fault('emit address b')
			EM.append((Cv[0],A));R[28]=A
		return B
	import stor_bound as H;return H._p(t,pc,A,R,DT,MEM,NC,Fault)
DX='b',D4,'br',D9,d,'adr',DD,'cbnz',DC,Bh;DA='add sub adds subs cmp cmn ccmp ccmn rbit clz sdiv udiv neg mvn orn eon movz movk and orr eor ands tst bic mov lsl lsr asr ubfx sbfx bfi bfxil ubfiz sxtw uxtw mul madd msub mneg umulh smulh umull smull csel csinc csneg cneg cset cinc ldr ldrh ldrb ldrsw ldrsh ldrsb str strh strb ldp ldpsw stp ld64b st64b ldadd stadd staddb b bl br blr ret b.cond cbz cbnz tbz tbnz adr nop'.split();Ct={}
class AU:
	def __init__(A,text,ext=(),sink=0,over=G,lazy=('RTOWER',),dl=('CHAFL',)):
		A.mac={};A.sym={};A.code=[];A.txt=[];A.sg=[];A.hits=[];A.lab={};A.alt=0;A.cs=G;A.ext=X(ext);A.nl={};A.dc={};A.cls={};A.sink=sink;A.over=over or{};A.lazy=lazy;A.dl=dl;A.lz={};A.lw=[];A.by=[];A.lp={};A.bp={};A.sc=0;A.nm={};A.nn={};A.labs=[];A.ct={};A.dq=[];A.used=X();A.mm={};A.fx=0;A.da={};A.pd=G;B=[]
		for D in text.split(Al)[0].split(Ay):
			C=D.strip()
			if C[:6]==Ax:B.append('@seg '+C.split()[1]);continue
			if C[:6]==Aw:B.append('@end');continue
			E=D.split(Ac,1)[0].strip()
			if E:B.append(E)
		F=A.parse(B);A.sig=hash((repr(o(A.mac.items())),AQ(A for A in B if A[0]=='.')));A.ex(F,{})
	def parse(K,L):
		Q='.irp';M='=';F=[];B=0
		while B<C(L):
			N=L[B];B+=1;E=N.split(G,1)[0];H=N[C(E):].strip()
			if E in(Bc,Bb,Q):
				I=B;A=0
				while 1:
					D=L[I].split(G,1)[0]
					if D in(Bc,Bb,Q,'.irpc'):A+=1
					elif D in('.endm','.endr'):
						if A==0:break
						A-=1
					I+=1
				O=K.parse(L[B:I]);B=I+1
				if E==Bc:R=split(H.replace(' ',',',1));K.mac[R[0]]=[(A.split(M)[0].split(':')[0],A.split(M)[1]if M in A else G,A.endswith(':vararg'))for A in R[1:]],O
				elif E==Bb:F.append(('r',H,O))
				else:S=split(H);F.append(('i',S[0],S[1:],O))
			elif E in(Ab,Ba,Cc):
				J=[(E,H,[])];A=0
				while 1:
					P=L[B];B+=1;D=P.split(G,1)[0]
					if D in(Ab,Ba,Cc):A+=1
					elif D=='.endif':
						if A==0:break
						A-=1
					elif A==0 and D=='.elseif':J.append((Ab,P[7:].strip(),[]));continue
					elif A==0 and D=='.else':J.append((Ab,'1',[]));continue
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
					if O(D,A.sym)if G==Ab else(D in A.sym or D in A.lab)==(G==Ba):A.ex(I,e);break
			elif F=='r':
				for K in B(O(A.sub(C[1],e),A.sym)):A.ex(C[2],e)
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
		if B=='.error':raise Cd('assembler .error: '+D)
		if B in('.set','.equ'):E,L=split(D);A.sym[E]=A.over[E]if E in A.over else O(L,A.sym);A.fx+=1;return
		if B=='.altmacro':A.alt=1;return
		if B=='.noaltmacro':A.alt=0;return
		if B in(I,H)and A.pd and not A.sc:A.da[A.pd]=C(A.lw),C(A.by),C(A.dq);A.pd=G
		if B==I:
			if not A.sc:K=DJ.fullmatch(D);A.lw.append(K.groups()if K else O(D,A.sym));A.fx+=1
			return
		if B==H:
			if not A.sc:A.by+=[O(B,A.sym)for B in split(D)];A.fx+=1
			return
		if B[0]=='.'and B[-1]!=':'and not DK.match(l):return
		F=DL.match(l)
		if F:
			if not A.sc:A.defl(F.group(1))
			l=F.group(2)
			if not l:return
			B=l.split(G,1)[0];D=l[C(B):].strip()
		if B in A.mac:A.call(B,D)
		elif not A.sc:A.add(l)
	def call(A,d,a):
		Q,H=A.mac[d];J=split(a);B={}
		for(D,(K,R,S))in h(Q):
			if S:B[K]=','.join(J[D:]);break
			F=J[D]if D<C(J)else R
			if F and F[0]=='%'and A.alt:F=T(O(F[1:],A.sym))
			B[K]=F
		if A.sc:
			L=A.pure(d)
			if L==2:A.labs.append(A.sub(H[0][1],B)[:-1])
			elif L:A.ex(H,B)
			return
		if d in A.dl:
			if A.pd:A.da[A.pd]=C(A.lw),C(A.by),C(A.dq);A.pd=G
			A.dq.append((d,AQ(B.values()),A.alt));return
		if d in A.lazy:
			M=E(A.sym);D=A.sig,d,AQ(B.items());I=Ct.get(D)
			if I is G:
				A.sc=1;A.labs=[]
				try:A.ex(H,B)
				finally:A.sc=0;A.sym=E(M)
				I=Ct[D]=A.labs
			U=[d,B,M,I,A.alt]
			for F in I:A.lz[F]=U
			return
		D=d,AQ(B.values())
		if A.sc:A.ex(H,B);return
		N=A.mm.get(D)
		if N is not G:
			for P in N:A.addn((P,P.split(G,1)[0],A6))
			return
		V=A.fx;W=C(A.code);A.ex(H,B)
		if A.fx==V:A.mm[D]=A.txt[W:]
	def defl(A,n):
		A.fx+=1;A.pd=n
		if n.isdigit():A.nl.setdefault(K(n),[]).append(C(A.code))
		else:A.lab[n]=C(A.code);A.lp[n]=C(A.lw);A.bp[n]=C(A.by)
	def add(B,l):A=DM.sub(', ',DN.sub(' ',l));C=B.cls[l]=A,A.split()[0],'#'in A and any(not DY.fullmatch(A.strip())for A in DP.findall(A));B.addn(C)
	def addn(A,c):
		B,D,E=c
		if E and'#'in B:B=DO.sub(lambda m:Y+T(O(m.group(1).strip(),A.sym)),B)
		if B not in A.dc or D in DX or D[:2]=='b.':A.dc[B]=DW(B,C(A.code),A)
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
		if n in A.ext:A.lab[n]=C(A.code);A.code.append(lambda:(A for A in()).throw(Ah(n)));A.txt.append('@halt '+n);A.sg.append(G);A.hits.append(0);return A.lab[n]
		raise Fault('undefined label '+n)
	def ja(B,a):
		if a==Mq:raise Ah(d)
		A=a-NC
		if A<0 or A&3 or A>>2>=C(B.code):raise Fault('branch to non-code %x'%a)
		return A>>2
	def dadr(B,l):A=B.da.get(l);return G if A is G else AC+4*(A[0]+7*B.sym[z]*A[2])+A[1]
	def cte(A,f,ell,fam,n):
		B=f,ell,fam,n
		if B not in A.ct:
			F=B5(A for A in A.mac[Cb][1]if A[0]=='r');H=A.lw;A.lw=[];I=E(A.sym);J=A.alt;A.alt=A.dq[0][2];A.sym['_n']=n
			try:A.ex(F[2],E(f=T(f),ell=T(ell),fam=T(fam)))
			finally:D=A.lw;A.lw=H;A.sym=I;A.alt=J
			assert C(D)==1;A.ct[B]=D[0][0]if D[0]else G
		return A.ct[B]
	def run(D,start,stops=(),mx=4*10**6,hooks=G):
		I=stops;E=D.pcof(start);C=D.code;J=D.hits;H=[]
		for F in I:A=D.pcof(F);H.append((A,C[A]));C[A]=lambda n=F:(A for A in()).throw(Ah(n))
		for(F,N)in(hooks or{}).items():A=D.pcof(F);K=C[A];H.append((A,K));C[A]=lambda fn=N,o=K:(fn(),o())[1]
		try:
			try:
				for P in B(mx):J[E]+=1;L=C[E]();E=E+1 if L is G else L
			except Ah as M:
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
SPB=1048576;Ai=SPB+512;PTB=10485760;EBB=11534336;AR=28672<<32;Oa=65536;GCA=69632;Bl=536870912;Cu=73728;BL=73984;AT=74240;DIRB,AG,AV,A7,g,AJ,A1,AW=1<<44,2<<44,3<<44,4<<44,5<<44,30720<<32,31744<<32,32256<<32;A2=1<<60;F=1<<62;Cv=[0];AH=26624<<32,27136<<32;Bm=1;Aj={}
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
def DF(O,u,c):
	D=Q.If;E=O[r];A=[]
	for F in B(3):
		C=0
		for G in B((c+F)%3):C=D(C,E[1])
		A.append(O[B3][D(u,C)])
	return A[0]*64+A[1]*8+A[2]
def JI(O,A,fl=8,cell=(0,1),bins=(0,1),add=0):
	B=A.sym;F,G,H,I=B[A0],B[At],B[AO],B[AE]
	if not add:MEM.reg=[];MEM.pg={}
	for(E,C)in((Oa,16384),(STKB,8192),(Bl,B['S_SIZE']+8192),(AV,1<<36),(DIRB,8<<2*F+G),(AG,8<<H+I+1),(g,58320),(AJ,17496),(A1-(1<<20),2<<20),(Cx,65536),(Cy,1<<19),(Cz,4096),(m,4194304)):MEM.add(E,E+C)
	MEM.add(AR,AR+(8<<40),lambda a:Cp((a-AR>>3)+1));J=lambda n,v:MEM.wr(Oa+B[n],8,v&M)
	for(C,D)in((BR,O[A3][1]),('O_EK1',O[B0][1]),('O_GW0',O[BD][0]),('O_MU10',O[c][1][0]),('O_K0',O[A3][0]),('O_DA1',O[p][1]),('O_DB1',O[t][1]),('O_LUT',AR),('O_DA0',O[p][0]),('O_DB0',O[t][0]),('O_MU21',O[c][2][1]),('O_MU20',O[c][2][0]),('O_DA2',O[p][2]),('O_DB2',O[t][2]),('O_K2',O[A3][2]),('O_EK2',O[B0][2]),('O_AE0',O[r][0]),('O_AE1',O[r][1]),('O_AE2',O[r][2]),('O_FLAV',fl-8),('O_A0',O['A0']),('O_B0',O['B0']),('O_PTRS',PTB),('O_PTR0',EBB),('O_DIR',DIRB),('O_E3',AG),('O_ARENA',AV),('O_REC',g),('O_P2',AJ),('O_EMPTY',AT),('O_EMPTY3',BL),('O_SCR',Bl),('O_GLB',GCA),('O_SENT',Cu),('O_CELL0',cell[0]),('O_CELL1',cell[1]),('O_BIN0',bins[0]),('O_BIN1',bins[1])):J(C,D)
	for(C,D)in(('G_M3X',A1),('G_MB',A7),('G_TB8',AH[0]),('G_TB9',AH[1]),('G_LANE',Cx),('G_SOFL',Cy),('G_BAD',Cz),(C1,m)):MEM.wr(GCA+B[C],8,D)
def AI(A,lab,x0=0,x1=0,stops=(),hooks=G):
	for D in B(C(R)):R[D]=0
	R[28]=Oa;R[30]=Mq;R[32]=STKB+4096;R[0]=x0;R[1]=x1;return A.run(lab,stops=stops,hooks=hooks)
def Dd(kv,p):
	A=kv;D=[];E=A[AP]
	for F in B(600):
		C=[MEM.rd(p+8*A,8)for A in B(8)];D+=C;p+=64
		if C[0]%A[A4]//A[AA]//E==1 or C[3]%A[A4]//A[AA]//E==1:return D
def JW(O,A,f1,bp):
	L=Mo(A);d=A.sym;G=1<<d[A0];e=d[Ae];I=MP(O,f1,bp);W=H(1 for(A,B,B)in I if A<=0);f=C(I)-W;D=C(I);J=E(pair_init=38,gen_neg=29*W+W//3+7,gn_to_gp=22,gen_pos=29*f+f//3+7)
	if not I:J.update(pair_post=14,pair_empty=9+10*(G//32)+2 if G>=32 else 9+4*(G//8)+2);return J
	x=not(S(B for(A,B,A)in I)>>32>=-L[Au]and P(B for(A,A,B)in I)>>32<=L[AA]-4-L[Au]);X={0};g=i=0;Y={};Z={};a={};b={};Q={}
	for(c,(A7,y,z))in h(I):
		j=y>>e&G-1
		if j:
			B=G-j;X.add(B);g+=1
			if c&1:Z[B]=Z.get(B,0)+1
			else:Y[B]=Y.get(B,0)+1
			if B not in Q:Q[B]=1
		k=z>>e&G-1
		if k:
			B=G-k;X.add(B);i+=1
			if c&1:b[B]=b.get(B,0)+1
			else:a[B]=a.get(B,0)+1
			if B not in Q:Q[B]=0 if c&1 else 1
	F=o(X);A1=C({A>>4 for A in F if A});A2=C({A>>4 for A in F if A and A>>3&1==1});J.update(pair_post=19,bp_scan=5*(G//16)+5*A1+A2+7*(C(F)-1),pair_arr_init=10)
	if x:
		l=m=n=p=0
		for(M,q)in h(F):R=(F[M+1]if M+1<C(F)else G)-q;A3=K7(O,f1,q,bp);r=Ke(A3,L);U=C(r);l+=8+(R&1)+2+(3*(R>>1)if R>>1 else 0)+2;m+=4;n+=11*D+22*U+2*(U&1)+6*H(1 for(B,A,C)in r if not 0<=A+L[Au]<=L[AA]-3);p+=(11 if U&1 else 8)if U else 4
		J.update(pair_arr=l+3,rows_fast=m,rows_slow=n,rows_post=p);return J
	V=C(K7(O,f1,0,bp));A4=16+26*D+(D&1)+6*g+7*i+5*V+(V+1>>1)+19+4*(D&1)+(3 if not V else 10 if V&1 else 7);s=lambda K:3+(10*(K>>4)if K>>4 else 0)+4+(K>>1&7)+1+(1 if K&1 else 0)+2;T=s(F[1]if C(F)>1 else G);t=D+1>>1;u=t-1>>4
	for M in range(1,C(F)):
		K=F[M];R=(F[M+1]if M+1<C(F)else G)-K;T+=4+22*Y.get(K,0)+20*Z.get(K,0)+16*(a.get(K,0)+b.get(K,0))+Q[K];v=K7(O,f1,K,bp);N=C(v)
		if N==D:T+=4*t+3+(2*u+5 if u else 0)
		else:A5={A for(A,B)in h(I)if B[0]in{A[0]for A in v}};w=H(1 for A in A5 if not A&1);A6=N-w;T+=13+(D&1)+2*D+5*w+4*A6+6*N+(N&1)+4*(D+1>>1)+5*(D>>1)+(D&1)+6+(D&1)+(2 if not N else 8 if N&1 else 5)
		T+=s(R)
	J.update(pair_inc_init=A4,pair_inc_bp=T+3);return J
def B9(O,A,keys,fl=8,stop=0):
	P=A.sym;I=Mo(A);L=P[A0];U=P[At];JI(O,A,fl);C=E(cases=0,bad=0,arrays=0,instr=0,count_dev=0,slow_pairs=0,empty_pairs=0)
	if AI(A,CQ)!=d:C[e]+=1
	if[MEM.rd(AT,8),MEM.rd(AT+8,8),MEM.rd(AT+32,8)]!=[I[AA]*(I[BY]+I[AP]),8,7*O[t][0]&(1<<64)-1]or MEM.rd(BL,8)!=0 or MEM.rd(BL+8,4)!=1<<31 or MEM.rd(Cu,4)!=1<<31:C[e]+=1;C['empty_init_bad']=1
	for(F,G)in keys:
		A.clear();V=AI(A,'pt_pair',F,G);J=A.counts();C[C2]+=1;K=V==d;C['instr']+=H(J.values())
		try:
			for Q in B(1<<L):
				R=K7(O,G,Q,F);M=MEM.rd(DIRB+8*(G<<L+U|F<<L|Q),8);W=Cw(O,R,I);C['arrays']+=1;K&=M==AT if not R else M!=AT and Dd(I,M)==W
				if stop and not K:break
			N=JW(O,A,G,F);S={A:(J.get(A,0),N.get(A,0))for A in X(J)|X(N)if J.get(A,0)!=N.get(A,0)}
			if S:C[Am]+=1;C.setdefault(CP,(F,G,S))
			C['empty_pairs']+=not MP(O,G,F);C[CO]+=J.get('rows_slow',0)>0
		except Fault as Y:K=A6;C[As]=T(Y)
		C[e]+=not K
		if stop and(not K or C[Am]):break
	A.use();C[D]=C[e]==0 and C[Am]==0 and C[C2]>0;return C
def Bo(O,A,cells,bins,fl=8):
	f='e3_build_last';U='e3_build_empty';V='e3_build_grow';g='cells';S=bins;h=A.sym;l=h[A0];T=h[AE];I=E(cells=0,bad=0,lists=0,empty=0,instr=0,count_dev=0);m=(1<<T)+1;S=o(X(S)|{0,m-1});t=Mo(A)
	for L in cells:
		JI(O,A,fl,cell=(L,L+1));AI(A,CQ);n=iter(S[1:]);u=[0]
		def p():
			A=B5(n,G)
			if A is not G:R[7]+=8*(A-1-R[9]);R[9]=A-1
		A.clear();q=AI(A,'pt_e3_build',hooks={'.Le3_nx':p});W=A.counts();I[g]+=1;Y=q==d;I['instr']+=H(W.values());N=0;K=L6(O,L,1<<T);i=C(K[1])if K else 0;r=max(0,min(0,K[0]+i-1)-K[0]+1)if K and K[0]<=0 else 0;v=i-r;F=E(e3_cell=20,e3_build_bin=0,e3_build_cand=0,e3_build_grow=0,e3_build_last=0,e3_build_empty=0)
		for(s,Z)in Bx(S):
			P=L6(O,L,Z);J=C(P[1])if P else 0;a=MEM.rd(AG+8*(L<<T+1|Z),8);I['lists']+=1
			if not P:Y&=a==BL;I['empty']+=1
			else:Y&=MEM.rd(a,8)==P[0]&M and[MEM.rd(a+8+4*A,4)for A in B(J+1)]==[A<<l for A in P[1]]+[1<<31]
			if Z==1<<T:
				F[Ao]+=2;F[V]+=2;Q=J-N
				if J:F[f]+=25+5*Q+9*J
				else:F[f]+=10+5*Q;F[U]+=2
			else:
				F[Ao]+=2
				if s==0 or J>N:
					Q=J-N
					if J:F[V]+=29+5*Q
					else:F[V]+=19+5*Q;F[U]+=2;N=J;continue
				if not J:F[Ao]+=1;F[U]+=2
				else:k,b=BG(J,8);F[Ao]+=10+(1 if k else 0);F['e3_build_cand']+=10*k+1+(4 if b&4 else 0)+1+(3 if b&2 else 0)+1+(5 if b&1 else 1)
			N=J
		c={A:(W.get(A,0),B)for(A,B)in F.items()if W.get(A,0)!=B};I[Am]+=j(c)
		if c:I.setdefault(CP,c)
		I[e]+=not Y
	A.use();I[D]=I[e]==0 and I[Am]==0 and I[g]>0;return I
def Bp(O,A,fl=8,only=3):
	L=A.sym;G=Q.If;M=O[r];JI(O,A,fl);A.clear();P=E(bad=0)
	for W in B(C(R)):R[W]=0
	R[30]=Mq;R[32]=STKB+4096;R[0]=GCA;D=A.run('pt_wheel_static')==d
	for X in('pt_bms_build','pt_rec_build','pt_p2_build'):D&=AI(A,X)==d
	D&=N(MEM.rd(Bl+L['S_BMS']+A,1)==O[B3][A]for A in B(729));I=[]
	for F in B(729 if only&1 else 0):
		S=[MEM.rd(g+80*F+8*A,8)for A in B(10)];I.append(S[0]==g+80*G(F,M[2]))
		for T in B(3):I+=[S[1+3*T+A]==AH[fl-8]+DF(O,F,T)*L[Av]+8*A for A in B(3)]
	D&=N(I)
	for U in B(3 if only&2 else 0):
		for F in B(729):
			J=0
			for Y in B(U):J=G(J,M[2])
			D&=MEM.rd(AJ+8*(U*729+F),8)==g+80*G(F,J)
	V=A.counts();A.use();P.update(ok=j(D),instr=H(V.values()),counts=E((A,V.get(A,0))for A in('wheel_static','ladd','bms_build','rec_build','p2_build')),bad=K(not D));return P
def Bq(O,A):
	F=A.sym;JI(O,A);D=F[CN];B=[]
	for(G,H,I)in((BR,D,0),(BR,D+1,1),('O_EK1',(1<<39)-1,3),('O_EK2',(1<<39)-1,5),('O_GW0',1<<63,4)):JI(O,A);MEM.wr(Oa+F[G],8,H);AI(A,CM);B.append(R[0]==I)
	JI(O,A);AI(A,CM);B.append(R[0]==0);return E(ok=N(B),cases=C(B),CHK_K1=D)
def Br(A,rows=6,only=3):
	G=rows;L=only;I=A.sym;F=I['M3XR'];M=I['MBT0'];MEM.reg=[];MEM.pg={};O=A7-2*(4096*M+2048);D=1;A.clear()
	for(P,J)in((GCA-4096,16384),(STKB,8192),(A1-2*F-256,4*F+512),(m,4194304),(O,G*8192+4096)):MEM.add(P,P+J)
	for(J,Q)in(('G_M3X',A1),('G_MB',A7),(C1,m)):MEM.wr(GCA+I[J],8,Q)
	for K in B(C(R)):R[K]=0
	R[30]=Mq;R[32]=STKB+4096;R[0]=GCA
	if L&1:D&=A.run('pt_m3x_build')==d and N(MEM.rd(A1+2*A,2)==A%3*729 for A in B(-F,F))
	if L&2:
		for K in B(C(R)):R[K]=0
		R[30]=Mq;R[32]=STKB+4096;R[0]=GCA;D&=A.run('pt_mb_build',stops=(C3,))==C3;D&=N(MEM.rd(m+2*(4096*A+C),2)==8+8*(3*((C-2048)%3)+A)for A in B(3)for C in B(4096));R[10]=G;D&=A.run(C3)==d;D&=N(MEM.rd(O+2*(4096*A+C),2)==8+8*(3*((C-2048)%3)+(A-M)%3)for A in B(G)for C in B(4096))
	S=A.counts();A.use();return E(ok=j(D),instr=H(S.values()))
def De(O,A,npairs=10,ncells=2,nbins=24,seed=1):
	c=npairs;K=A.sym;U,N,V,P=K[A0],K[At],K[AO],K[AE];L=random.Random(seed);G=[]
	Q0=L.randrange
	for d in B(c):e=Q0(1<<U);f=Q0(1<<N);G.append(H(JW(O,A,e,f).values())+8)
	W=H(G)/C(G);g=H((A-W)**2 for A in G)/(C(G)-1)/C(G);F=[]
	for d in B(ncells):
		X=Q0(1<<V);h=[Q0(1<<P)for A in B(nbins)];M=[]
		for i in h:
			D=L6(O,X,i);Y=C(D[1])if D else 0
			if not Y:M.append(8)
			else:Z,Q=BG(Y,8);M.append(18+(1 if Z else 0)+10*Z+(4 if Q&4 else 0)+(3 if Q&2 else 0)+(5 if Q&1 else 1))
		D=L6(O,X,1<<P);I=C(D[1])if D else 0;R=max(0,min(0,D[0]+I-1)-D[0]+1)if D and D[0]<=0 else 0;a=I-R;j=63+28*R+(9 if R<121 else 2)+28*a+(9 if a<120 else 2)+29*(I+1)+5*I+13+(19+9*I if I else 6);F.append(j+(1<<P)*H(M)/C(M))
	b=H(F)/C(F);k=H((A-b)**2 for A in F)/(C(F)-1)/C(F)if C(F)>1 else .0;S=1<<U+N;T=1<<V;l=120811+8*(1<<N)+7+S*W+T*b;m=(S*S*g+T*T*k)**.5;return E(est=J(l),se=J(m))
def Df(O,A):
	D=A.sym;JI(O,A);MEM.add(SPB-4096,SPB+8192)
	for G in B(C(R)):R[G]=0
	R[28]=Oa;R[30]=Mq;R[32]=SPB;MEM.wr(SPB+D[BW],2,4660);F=A.run('pt_frame_init')==d;F&=N(MEM.rd(SPB+A,8)==B&M for(A,B)in Bn(O,D))and MEM.rd(SPB+D[BW],2)==0;F&=[R[16],R[17],R[26],R[27],R[29],R[28]]==[AR,PTB,O[p][0],O[t][0],O[c][1][0]&M,DIRB];A.use();return E(ok=j(F),slots=C(Bn(O,D))+1)
Aq=29184<<32,29440<<32
def BB(A,fl=8,regs=(5,300),full=1):
	i=regs;V=full;I=fl;F=A.sym;N=F[z];J=F[BZ];D=F['SLOTN'];O=F[Av];W={};MEM.reg=[];MEM.pg={};k=42*N+3;P=AC+4*k;G=1;K=lambda l:W.setdefault(l,C(W)+1)
	def l(a):
		B=a-AC>>2
		if B>=42*N:return 4*K(A.lw[A.lp[BX]+B-42*N][0])
		C,E=b(B,N);C,F=b(C,7);G,H=b(C,3);D=A.cte(8+G,H,F,E+1);return 4*K(D)if D else 0
	MEM.add(AC,P,l);MEM.add(P,P+16,lambda a:A.by[a-P])
	for(X,T)in((GCA-4096,16384),(STKB,8192),(m,4194304),(Aq[0],512*O),(Aq[1],512*O)):MEM.add(X,X+T)
	for(T,n)in((C1,m),('G_TB8',Aq[0]),('G_TB9',Aq[1])):MEM.wr(GCA+F[T],8,n)
	for L in B(C(R)):R[L]=0
	R[30]=Mq;R[32]=STKB+4096;R[0]=GCA;R[1]=I-8;A.clear();Y=CL if V else'pt_tb_fb';G&=A.run('pt_tb_build',stops=(Y,))==Y;U=random.Random(I)
	Q0=U.randrange
	for M in B(8):
		for Z in B(3):
			for a in B(D):G&=MEM.rd(m+8*((M*3+Z)*D+a),8)==AC+4*K(B8(A,I,M,0,a,Z))
	o=0
	if V:
		for M in B(8):
			for L in B(3*D):
				for Q in(0,Q0(J),Q0(J),J-1):G&=MEM.rd(m+65536+8*((M*3*D+L)*J+Q),8)==AC+4*K(B8(A,I,M,Q%3,L%D,L//D));o+=1
		c,p=R[0],R[1]
		for S in i:
			d=[0]
			def q():
				d[0]+=1
				if d[0]==1:R[5]=S;R[0]=c+S*O
				else:raise Ah(CK)
			R[0]=c;R[1]=p;G&=A.run(CL,hooks={'.Lrg_r':q})==CK
			for e in B(3):
				r=S>>3*(2-e)&7
				for s in B(800):f=Q0(F[A4]);g,Q=b(f,J);G&=MEM.rd(Aq[0]+S*O+8*(e*F[A4]+f),8)==AC+4*K(B8(A,I,r,Q%3,g%D,g//D))
	h=A.counts();A.use();return E(ok=j(G),instr=H(h.values()),counts=E((A,h.get(A,0))for A in('tb_driver','tb_chb3','tb_fb','tb_regions')))
Bs=K(J(1764*float(Ag.R_A_MAX)**2*Ag.G_SC))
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
def C_(txt):
	F=W.compile(CJ);C={};A=G
	for E in txt.split(Ay):
		D=E.strip()
		if D[:6]==Ax:A=D.split()[1];C.setdefault(A,0);continue
		if D[:6]==Aw:A=G;continue
		B=E.split(Ac,1)[0].rstrip()
		if A is G or not B.strip()or B.endswith(':')or B.strip().startswith('.'):continue
		if F.match(B):C[A]+=1
	return C
def BC(d,fn='kernels_pt.s',txt=G,H=G):
	M='ROWDISP_EVEN';O='ROWDISP_ODD';L=txt;H=H or Q.HT_NEW;C=(L if L is not G else B6.ko(d+'/'+fn).read()).split(Al)[0];B=C_(C);P=Q._Y(d+'/'+fn)if L is G else G;T=I(C,Aa);U=1+B5(A for(A,B)in h(T)if B.startswith(Bh));V=B[CU]+B[CT]+B[CS];A=E(row=B[AX],node_L2=B[Aa],node=B[Aa]+B[Af],exit=B[BU],hand=Bm+V+U+B[BU],empty_patch=B[Aa]+B[AX]+B[Af]);A[CI]=I(C,mac='ROWDISP')==I(C,AX)and I(C,Af)==['b .Lp_top2']and I(C,CV)==I(C,mac=O)and I(C,Bu)==I(C,mac=M)and len(I(C,mac=O))+len(I(C,mac=M))==2*len(I(C,AX))and D5 in C;F=J=0
	for R in B6.ko(d+BH):
		K=R.strip()
		if K.startswith(Ax):J=K.split()[1]=='body_3';continue
		if K.startswith(Aw):J=0
		if J and K.startswith('stp x6, x7, [sp, #336]'):F=1
		if J and F and W.match('\\s+[a-z][a-z0-9.]*\\b',R.split(Ac,1)[0].rstrip()):F+=1
	A[BQ]=F-1 if F else 0;X,Y=Q.Jn(d+BH);S=Y['top_2'];A[CH]=X[2]-S-A[BQ]+A[BT];A[CG]=P is G or N(P.get(A,0)==B for(A,B)in B.items());A['charged']=E(row=H[AM],cand=H[AN],hand=H[A8],source='v20_lat_b2.HT_NEW');A[D]=j(A[AL]==H[AM]and A[Bv]==H[AN]and A[BT]==H[A8]and A['empty_patch']==A[Bv]+A[AL]and A[BQ]==Q.Lh and A[CH]==Q.Mt[2]-S-Q.Lh+H[A8]and A[CG]and A[CI]);A['segment_ops']={A:B for(A,B)in o(B.items())if A[:2]in('ha','no','ro','l3','nu')};return A
def Dg(t,old,new,n=1):A=old;assert t.count(A)==n,A;return t.replace(A,new)
Dh=__import__('pt_pop').OS
def _ps(d):C=B6.ko(d+DI).read();A=B6.ko(d+BH).read();B=A.index('//@seg e9_spill_push');D=A.index(Bw,B)+6;return C.replace(Al,'\n'+A[B:D]+'\n'+Al,1)
def Di(d,O,nodes,keys,cells,bins,e,n1,fl_nodes=G):
	V=fl_nodes;P=nodes;W=_ps(d);K=[];l=G
	for(R,B,a,b,*c)in Dh:
		f=time.time();M=Dg(W,a,b,*c);I=E(name=R,test=B)
		try:
			if B==Cg:A=BC(d,txt=M)[D]
			else:
				F=AU(M,ext=(AS,AB),sink=B in(L,Ce))
				if B==L:A=Z(O,F,P,8,stop=1)[D]
				elif B==D3:A=Z(V[0],F,V[1],8,stop=1)[D]
				elif B==Ce:A=Z(O,F,P[:2],9,p0=EBB+32768-24,stop=1)[D]and Bt(F)[D]
				elif B==AZ:A=B9(O,F,keys,stop=1)[D]
				elif B=='t3e':A=Bo(O,F,cells,bins)[D]
				elif B==D6:A=Bp(O,F,only=1 if'block c=1'in R else 2)[D]
				elif B=='t3t':A=BB(F,8,())[D]
				elif B=='t3t2':A=BB(F,8,(300,))[D]
				elif B=='t3w9':A=Bp(O,F,9,only=1)[D]
				elif B=='t3g1':A=Br(F,2,1)[D]
				elif B=='t3g2':A=Br(F,2,2)[D]
				else:A=Bq(O,F)[D]
		except(Fault,KeyError,Cd,IndexError,TypeError,StopIteration,AssertionError)as g:A=A6;I['exception']=type(g).__name__
		I[BP]=not A;I['sec']=J(time.time()-f,3);K.append(I)
	S=AU(W,ext=(AS,AB),sink=1);A=Z(O,S,P,8,tmut=1,stop=1)[D];K.append(E(name='bad_f3 table control',test=L,caught=not A));X=E(Q.HT_NEW)
	for(T,M)in((AM,4),(AN,22),(A8,31)):Y=E(X);Y[T]=M;K.append(E(name='%s %d->%d'%(T,X[T],M),test=Cg,caught=not BC(d,H=Y)[D]))
	for(R,h,i)in(('rho-bin top->bot',2,0),('E3 bin -1',3,0),('extents drop (INFO)',1,1)):I=B7(O,n1,e,h,kv=Mo(S));K.append(E(name=R,test=A5,caught=not I[D],missed=I[AF],informational=j(i)))
	I=B7(O,n1,e//5,kv=Mo(S));K.append(E(name='cert eps/5',test=A5,caught=not I[D]));k=E(O,DA=[Q.Nm(A[:6])for A in O['B']],DB=[Q.Ne(A[6:])for A in O['B']],A0=Q.L5,B0=Q.L4<<5);K.append(E(name='v20_lat_b2 units',test=L,caught=not Z(k,S,P,8,stop=1)[D]));U=[A for A in K if not A.get('informational')];return E(mutants=K,n=C(U),n_caught=H(A[BP]for A in U),all_caught=N(A[BP]for A in U))
def D0(pb):
	import fd_bounds as O;C=Q.M;A=(1<<pb)+1
	while 1:
		if C.LE(A):
			D=Q.Iw(A)
			if D is not G:
				P=Q._N(C._l,D,A);J=-((C._g+1)%A*P+2)%A
				if J!=0:
					K=Q.Ic(pow(J,-1,A),A)
					if K>0:break
		A+=2
	R=pow(3,-1,A);E=[1]
	for S in B(5):E.append(E[-1]*D%A)
	L=[H(C._w[D][A]*E[A]for A in B(6))*R%A for D in B(6)];M=L+[-K*B%A for B in L];T=pow(M[0],-1,A);F=[[A]+[0]*11]
	for N in B(1,12):
		I=-M[N]*T%A
		if I>A//2:I-=A
		F.append([I if A==0 else 1 if A==N else 0 for A in B(12)])
	S,U,V=Q.DESC._d(F,O.G6,1764,1000,A6,13,50,((3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16)),True);return A,F,U,V,Bs
def Dj(orbs,k):A=orbs;D=o(B(C(A)),key=lambda i:A[i][0]);E=C(D);return[A[D[S(E-1,(2*B+1)*E//(2*k))]]for B in B(k)]if k>1 else[A[D[E//2]]]
def Dk(A):D='9';E='8';F=A.sym[z];G=A.mac['CHAFL'][1];H=B5(A for A in A.mac[Cb][1]if A[0]=='r');return j([A[1]for A in A.dq]==[(E,'0'),(E,'1'),(E,'2'),(D,'0'),(D,'1'),(D,'2')]and[A[1]for A in G]==['CHAFAM \\f, \\ell, %d'%A for A in B(7)]and O(H[1],A.sym)==F and A.da.get('ct_base')==(0,0,0)and A.da.get(BX)==(0,0,6)and A.da.get(CZ)==(3,0,6)and C(A.by)==8 and A.by[7]==255)
def BE(A,g=G):g=g or k;return N(A.sym.get(B)==C for(B,C)in g.items())and Dk(A)
def AY(t,q,ks):
	for A in ks:t[A]=t.get(A,0)+q[A]
def D2(orbs):A=E(stor_bound_eps_or_max_pct=float(Ag._6)*100,ok=Fr(KW[Ot],10000)<=Ag._6 and Fr(Ju,10000)==Ag._6);return A,E(orbit_T_is_production=N(A[4]==Bs for A in orbs),ok=N(A[4]==Bs for A in orbs))
def Bt(A,d=G):
	assert EBB%65536==0;K=EBB;S=EBB+65536;G=EBB+131072;g=EBB+262144;I=A2+800;U=A2+808;L=A2+1600;W=A2+2400;MEM.reg=[];MEM.pg={};MEM.add(SPB-4096,SPB+8192);MEM.add(K,K+(1<<21));MEM.add(PTB,PTB+4096);MEM.wr(K,8,I);MEM.wr(K+24,8,1);MEM.wr(S,8,U);MEM.wr(S+24,8,2);MEM.wr(G,8,0);MEM.wr(G+24,8,0);MEM.wr(SPB+480,8,19);MEM.wr(SPB+400,8,PTB+256);MEM.wr(PTB+256,8,g);MEM.wr(PTB+264,8,PTB+512);MEM.wr(PTB+520,8,0);MEM.wr(PTB+528,8,0);V.clear();V[I]=K+64;V[U]=S+64;V[L]=G+64;V[W]=G+64;BJ[0]=1;O={1:{},2:{}};P={1:{},2:{}};import struct as a
	try:
		def H(a,b):
			for D in B(C(R)):R[D]=0
			R[1]=8;R[2]=a;R[5]=b;R[32]=SPB+A.sym['FR_MU'];A.run('.Lpt91_0_1',stops=(B_,),mx=96)
		V[L]=G+64+32696;H(I,F+8);H(I,F+16);H(U,F+24)
		for X in B(3):H(W,F+8*(10+X))
		H(L,F+32704);h=V[L]==G+32768 and MEM.rd(G+32760,8)==F+32704 and MEM.rd(PTB+520,8)==0;H(L,F+32712);i=V[L]==G+64 and MEM.rd(G+32768,8)==F+32712 and MEM.rd(PTB+520,8)==0 and MEM.rd(G+24,8)==0 and V[W]==G+88 and V[I]==K+80;H(L,F+32720);k=V[L]==G+72 and MEM.rd(G+64,8)==F+32720 and MEM.rd(K+64,8)==F+8 and MEM.rd(S+64,8)==F+24;T={1:K,2:S}
		for(D,N,l)in((1,I,(1,10001)),(2,U,(20001,))):
			V[N]=T[D]+64
			for M in l:
				Y=T[D];H(N,F+8*M);P[D][F+8*M]=19
				for X in B(1,4087):b=F+8*(M+X);c=Y+64+8*X;m=MEM.pg.setdefault(c>>12,By(4096));a.pack_into('<Q',m,c&4095,b);P[D][b]=19
				V[N]=Y+64+32696;H(N,F+8*(M+4087));H(N,F+8*(M+4088));P[D][F+8*(M+4087)]=19;P[D][F+8*(M+4088)]=19;Q=V[N]-64;assert Q%65536==0 and Q!=Y and Q+64>>15&1==0 and MEM.rd(Q,8)==N and MEM.rd(Q+24,8)==D and MEM.rd(Y+32768,8)==F+8*(M+4088);T[D]=Q
		H(I,F+240008);H(I,F+240016);H(W,F+7992);n=MEM.rd(T[1],8)==I and(V[I]-(T[1]+64))//8==2 and MEM.rd(G,8)==0;Z={}
		for D in(1,2):
			J=MEM.rd(PTB+512+8*D,8);Z[D]=0
			while J:
				assert J%65536==0 and MEM.rd(J+8,8)==4089 and MEM.rd(J+16,8)==19 and MEM.rd(J+24,8)==D;Z[D]+=1
				for e in B(64,32776,8):f=a.unpack_from('<Q',MEM.pg[J+e>>12],J+e&4095)[0];O[D][f]=O[D].get(f,0)+19&255
				J=MEM.rd(J+32,8)
		o=Z=={1:2,2:1}and O[1]==P[1]and C(O[1])==8178 and O[2]==P[2]and C(O[2])==4089;p=__import__('v25_verify').Mx(d)if d else True;return E(ok=j(h and i and k and n and o and p))
	finally:BJ[0]=0;V.clear()
def pt_light(d,orbs=G):
	try:return Dl(d,orbs)
	except A as B:return E(ok=A6,error=type(B).__name__+': '+T(B)[:300],prices=E(ok=A6))
def Dl(d,orbs=G,n1=6,n2=2):
	Q0=time.time
	g='t2_tierB';O=orbs;import fd_bounds as t;l=t.main()['delta1_levels_11_to_2'];assert Fr(Cm,1<<64)>=Fr(l)*(1+Fr(1,1<<50)),'PT_D1 below fd_bounds delta1';F=Q0();d=T(d);u=O is G and C(Q.MS)in(128,256);O=O or Bi(Q.MS)or[D0(A)for A in(47,54,60)];A=E(geometry=E(k),orbits=C(O));I={};A['fd_delta1']=l;A[n],A[y]=D2(O);A[BO]=w=Cn(O);I[BO]=Q0()-F;F=Q0();A[BN]=A0=BC(d);I[BN]=Q0()-F;F=Q0();R=AU(_ps(d),ext=(AS,AB),sink=1);Y=AU(_ps(d),ext=(AS,AB),sink=1,over=k_B);A1=Mo(R);I['asm']=Q0()-F;F=Q0();H=E(nodes=0,E=0,N=0,miss=0,over=0,rows=0,cands=0,maxover_ppm=0,empty_nodes=0,cands_P=0,rows_P=0,rows_exec=0,per_orbit=[])
	for(b,A2)in h(Dj(O,3)):
		K=Lp(A2);A3=k_B if K[U]>=PT_SPLIT else k;AK,(c,m),A4=K8(K['d'],K[Ad],K[y],gate=1<<64,geo=A3);e=D8(K,n1,1+b);W=B7(K,e,c,kv=A1);AY(H,W,(v,a,'N',AF,A9,x,s,Bd,Az,A_,B1));H[q]=P(H[q],W[q]);H[i].append(E(log2p=J(log2(K[U]),2),eps_cert_pct=J(c*100/m,4),E=W[a],size_biased=[W[Be][A]for A in(x,s,'extra')],ok=W[D]))
		if b==1:M,A6,f,A7=K,c,e,A4
		if b==2:p,A8=K,e
	H[D]=H[AF]==0 and H[A9]==0 and H[a]>0 and N(A[D]for A in H[i]);A[A5]=C6(H);A['orbit']=E(log2p=J(log2(M[U]),3),eps_cert_pct=J(A6*100/m,5),checks=A7);I[A5]=Q0()-F;F=Q0();S=Y if M[U]>=PT_SPLIT else R;A[L]=AA=Z(M,S,f[:n2],8);A[L][CF]=AC=BE(R)and BE(Y,k_B);A[g]=Z(p,Y if p[U]>=PT_SPLIT else R,A8[:1],8);A['t2_e9']=AG=Z(M,S,f[:1],9,p0=EBB+32768-24);I[L]=Q0()-F;F=Q0();Aj[z]=7
	try:A[BM]=r=Z(M,S,f[:1],8);r[CE]=7
	finally:Aj.clear()
	I[BM]=Q0()-F;F=Q0();X=random.Random(5);AH=[(X.choice([0,1,X.randrange(1024),1023]),X.randrange(1<<Dm(S)))for A in B(2)];S.sink=0;V=S;A[AD]=E(gate=Bq(M,V),pairs=B9(M,V,AH),e3=Bo(M,V,[X.randrange(1<<V.sym[AO])],[X.randrange((1<<V.sym[AE])+1)for A in B(8)]));A[AD][D]=N(A[D]for A in A[AD].values());S.sink=1;I[AD]=Q0()-F
	if u:import pt_pop as AI;F=Q0();A[Ar]=AI.Oi(d,R.sym[CN]);I[Ar]=Q0()-F
	A[CD]=o(R.used|Y.used|V.used);A[CC]=E((A,J(B,3))for(A,B)in I.items());A[Bz]=AJ=Bt(R,d);A[D]=j(w[D]and A0[D]and H[D]and AA[D]and A[g][D]and AG[D]and r[D]and AC and AJ[D]and A[n][D]and A[y][D]and A[AD][D]and(A[Ar][D]if A.get(Ar)else 1));return A
def Dm(A):return A.sym[A0]
def NR(d,orbs=G,hb=5,phases=AK):
	try:return Dn(d,orbs,hb=hb,phases=phases)
	except A as B:import traceback as C;return E(ok=A6,error=type(B).__name__+': '+T(B)[:300],where=C.format_exc()[-400:])
def Dn(d,orbs=G,seed=7,hb=5,phases=AK):
	Q0=time.time
	Aa='not_run';AA=phases;t='t5';A1=hb;AC=orbs;M=Q0();d=T(d);Y={};Aq=AC is G;A2=G;A3=AC;A1=S(P(A1,1),16)
	if Aq:AC=[D0(A)for A in(46,48,51,54,57,60,62,64,66)];Y['gen_orbits']=Q0()-M;M=Q0();A2,A3=Q.NZ(A1);Y['stream']=Q0()-M;M=Q0()
	F=E(geometry=E(k),geometry_b=E(k_B),pt_split_log2=PT_SPLIT.bit_length()-1,orbits=C(A3),ht_run=A1);F[n],F[y]=D2(A3);F[BO]=Ar=Cn(A3);F[BN]=As=BC(d);Y['cert_prices']=Q0()-M;M=Q0();u=_ps(d);m=AU(u,ext=(AS,AB),sink=1);AG=AU(u,ext=(AS,AB),sink=1,over=k_B);AH=Mo(m);F[CF]=At=BE(m)and BE(AG,k_B);F['key_layout']=E(AH);Ab=v,a,'N',AF,A9,x,s,Bd,Az,A_,B1;O=E(maxover_ppm=0,per_orbit=[],**{A:0 for A in Ab});I=E(E8=E(nodes=0,ok=0,leaves=0,cands=0,rows=0,ev_c=0,E=0,dyn=0,bad=0,faults=0,ball_missing=0,flushes=0,rows_emitting=0,rows_skip=0),E9=G,orbits=0);b=E(I[f]);c=E(I[f]);R=[];AI=E(t1=0,t2=0)
	for(AQ,Au)in h(AC):
		AR=Q0();V=Lp(Au);Ae=V[U]>=PT_SPLIT;Av=k_B if Ae else k;AT=AG if Ae else m;BG,(AV,Aw),BH=K8(V['d'],V[Ad],V[y],gate=1<<64,geo=Av);A4=D8(V,14,seed+AQ);A=B7(V,A4,AV,kv=AH);R.append((V,A4,AV));AY(O,A,Ab);O[q]=P(O[q],A[q]);O[i].append(E(log2p=J(log2(V[U]),2),eps_cert_pct=J(AV*100/Aw,4),E=A[a],size_biased=[A[Be][B]for B in(x,s,'extra')],maxover_ppm=A[q],ok=A[D]));AI[A5]+=Q0()-AR;AR=Q0();A=Z(V,AT,A4[:4],8);AY(I[f],A,[A for A in I[f]if A!=D]);I[f][D]+=A[D]and 1 or 0;I[CB]+=A[v]>0
		if AQ%2==0:A=Z(V,AT,A4[:2],9);AY(b,A,[A for A in b if A!=D]);b[D]+=A[D]and 1 or 0
		if AQ in(2,6):A=Z(V,AT,A4[:2],9,p0=EBB+32768-24);AY(c,A,[A for A in c if A!=D]);c[D]+=A[D]and 1 or 0
		AI[L]+=Q0()-AR
	C6(O);O[CA]=H(DR(R[0][0],A)for A in R[0][1][:2]);O[D]=O[AF]==0 and O[A9]==0 and O[a]>0 and O[CA]==0 and N(A[D]for A in O[i]);F[A5]=O;Y[A5]=AI[A5];Y['t2_runs']=AI[L];M=Q0();Aj[z]=7
	try:p=E(I[f]);p=E((A,0)for A in p);A=Z(R[1][0],m,R[1][1][:4],8);AY(p,A,[A for A in p if A!=D]);p[D]=A[D];p[CE]=7
	finally:Aj.clear()
	I[f]['ok_orbits']=I[f].pop(D);b[C9]=b.pop(D);c[C9]=c.pop(D);I['E9']=b;I[C8]=c;I['chunked']=p;I[C7]=I.pop(CB);AW=I[f];I[D]=AW[e]==0 and AW[v]>=30 and I[C7]>=8 and b[e]==0 and b[v]>0 and c[e]==0 and c[Bg]>0 and p[D]and At;w=Q.HT_NEW;A6=E(charged=E(PRICE_ROW=w[AM],PRICE_CAND=w[AN],PRICE_HAND=w[A8]),sets={})
	for(Af,A)in((f,AW),('E9',b),(C8,c)):Ax=Af!=f;A6['sets'][Af]=E(ev_c=A[BF],E=A[a],ops=A[BS],ok=j(A[BS]==A[v]*(w[A8]-Bm)+w[AN]*A[s]+w[AM]*A[x]-A[BF]+A[a]and A[a]==(5 if Ax else 4)*A[Ch]+A[Cf]+31*A[Bg]))
	A6[D]=N(A[D]for A in A6['sets'].values());F['accounting']=A6;I[D]=I[D]and A6[D];F[L]=I;Y[BM]=Q0()-M;M=Q0();AJ,Ag=R[0][0],R[-1][0];B0=R[C(R)//2][0];r=random.Random(seed);X=AU(u,ext=(AS,AB));A7=AU(u,ext=(AS,AB),over=k_B);K=E(per_orbit=[],gate=G)
	Q1=r.randrange
	for g in(AJ,Ag):l=A7 if g[U]>=PT_SPLIT else X;B2=l.sym[A0];AX=1<<l.sym['PBITS'];Ah=[(r.choice([0,1,2,Q1(AX),Q1(AX),AX-1]),Q1(1<<B2))for A in B(14)];B3=o({0,(1<<l.sym[AO])-1,Q1(1<<l.sym[AO])});Ai=[Q1((1<<l.sym[AE])+1)for A in B(24)]+[1,2,(1<<l.sym[AE])-1];K[i].append(E(log2p=J(log2(g[U]),2),pairs=B9(g,l,Ah),e3=Bo(g,l,B3,Ai),wheel=Bp(g,l,8+C(K[i]))))
	K[n]=Bq(AJ,X);K[D1]=Br(X);K[C4]=BB(X,8,(300,));K[C0]=BB(X,9,(),0);K['frame']=Df(AJ,X);AZ=AU(u,ext=(AS,AB),over=E(KKEY=24,OFFKEY=6));K['slow_path_variant']=AL=B9(B0,AZ,[(Q1(1024),Q1(1<<X.sym[A0]))for A in B(12)]+[(1023,0)]);AL[BZ]=24;AL[Ca]=6;K[D]=K[n][D]and K[D1][D]and K[C4][D]and K[C0][D]and K['frame'][D]and AL[D]and AL[CO]>0 and N(A['pairs'][D]and A['e3'][D]and A['wheel'][D]for A in K[i])and N(A['pairs'][C2]>=14 for A in K[i]);F[AD]=K;Y[AD]=Q0()-M;M=Q0();F['build_estimate']=B4=E(declared_PT_BUILD_IR=Q.M.PT_BUILD_IR,declared_PT_BUILD_IR_B=Q.M._z,declared_log2=J(log2(Q.M.PT_BUILD_IR),3),declared_b_log2=J(log2(Q.M._z),3),per_orbit=[]);B5=R[C(R)//2][0]
	for g in(AJ,B5,Ag):Al=De(g,A7 if g[U]>=PT_SPLIT else X);Al['log2p']=J(log2(g[U]),2);B4[i].append(Al)
	if AA in(AK,t):AP,Am,B6=R[1];B8=o(Am,key=lambda n:(0 if H(C(Ke(B,AH))for(A,A,A,A,B)in JT(AP,n))>=20 else 1,C(JT(AP,n))if C(JT(AP,n))>=3 else 99))[:4];F[t]=Di(d,AP,B8,Ah[:4],[0],Ai[:5],B6,Am,fl_nodes=(R[0][0],R[0][1][:4]));Y[t]=Q0()-M;M=Q0()
	else:F[t]=E(status=Aa,how_to_run={'part':'pt','which':t})
	if A2 and AA in(AK,Ak):import pt_pop as BA;F[Ap]=BA.OC(d,A2,A3,A1,X,AH,K[i][0]['wheel']['counts'],C_(u),m,A_b=A7);Y[Ap]=Q0()-M
	elif A2:F[Ap]=E(status=Aa,how_to_run={'part':'pt','which':Ak})
	m.use();AG.use();X.use();A7.use();AZ.use();An=m.used|AG.used|X.used|A7.used|AZ.used;Ao={B.group(1)for A in u.split(Ay)for B in[W.match('^\\s+([a-z][a-z0-9.]*)\\b',A.split(Ac,1)[0].rstrip())]if B and not A.strip().startswith('.')};F['mnemonics_supported']=DA;F[CD]=o(An);F['mnemonics_in_file']=C(Ao);F['mnemonics_not_executed']=o(Ao-An);F[CC]=E((A,J(B,3))for(A,B)in Y.items());F[Bz]=BD=Bt(m);F[D]=j(Ar[D]and As[D]and O[D]and I[D]and K[D]and BD[D]and(F[t]['all_caught']if AA in(AK,t)else 1)and F[n][D]and F[y][D]and(F[Ap][D]if A2 and AA in(AK,Ak)else 1));return F