r=tuple
j=next
V=None
U=all
T=zip
M=round
N=max
K=float
I=int
H=len
D=sum
C=range
import sys
from fractions import Fraction as F
from itertools import product
from math import isqrt,log2
G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]]
S=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]]
G_SC=196608
R_A_MAX=F(572,1)
W_A,s=1764,1000
DELTA=F(1,200)
EPS_OR_MAX=F(35,10000)
QA_MAX,QB_MAX=F(17,20),F(17,20)
SHELL_Q=F(45,100),F(85,100)
K_STRIDES=49,52
K_MIN_STRIDE=49
ROW_VBASE=1<<48
N_SEC=423
SEC_ALIGN=128
SEC_PAD=1+N_SEC*SEC_ALIGN
BLK=38
J=64
Y=1<<33
N_B=1<<16
P=1<<14
P_LAT=1<<16
S_SKEW=1<<16
DUMMY_ARENA=1<<60
E8_INNER_SHELLS=10
k=405,377,352,269,269,269
l=537,500,468,357,357,357
v=r(2*A+1 for A in k)
w=r(2*A+1 for A in l)
Q=1
for W in v:Q*=W
Z=1
for W in w:Z*=W
m=Z
a=1<<52
y=(1<<37)*8
WHEEL_TABS=1<<31
PT_E3_ENTRIES=1024<<13
PT_E3_BYTES=8*PT_E3_ENTRIES
PT_TABLES_CAP=1<<42
STAGEB=1<<25
B=13
STAGEB_G_SP=64388
E=50
F_NODE_SP=8316803598542081
z=30*(1<<59)
A0=56.5
A9,AA,AB=63.8,62.5,59.5
A=96
X=F(355,113)
def up(q):q=F(q);return F(-((-q.numerator<<A)//q.denominator),1<<A)
def dn(q):q=F(q);return F((q.numerator<<A)//q.denominator,1<<A)
def sqrt_up(q):q=F(q);assert q>=0;C=(q.numerator<<2*A)//q.denominator+1;B=isqrt(C);B+=B*B<C;return F(B,1<<A)
def sqrt_dn(q):q=F(q);return F(isqrt((q.numerator<<2*A)//q.denominator),1<<A)
def det(M):
	M=[[F(A)for A in A]for A in M];B=H(M);D=F(1)
	for A in C(B):
		E=j(B for B in C(A,B)if M[B][A]!=0)
		if E!=A:M[A],M[E]=M[E],M[A];D=-D
		D*=M[A][A]
		for G in C(A+1,B):I=M[G][A]/M[A][A];M[G]=[M[G][B]-I*M[A][B]for B in C(B)]
	return D
def inv(M):
	D=H(M);A=[[F(M[A][B])for B in C(D)]+[F(I(A==B))for B in C(D)]for A in C(D)]
	for B in C(D):
		G=j(C for C in C(B,D)if A[C][B]!=0);A[B],A[G]=A[G],A[B];J=A[B][B];A[B]=[A/J for A in A[B]]
		for E in C(D):
			if E!=B and A[E][B]:K=A[E][B];A[E]=[A[E][C]-K*A[B][C]for C in C(2*D)]
	return[A[D:]for A in A]
mm=lambda A,B:[[D(A[E][C]*B[C][F]for C in C(H(B)))for F in C(H(B[0]))]for E in C(H(A))]
L=lambda A:[list(A)for A in T(*A)]
def x(M):A=H(M);return N(F(D(B[D]*M[D][E]*B[E]for D in C(A)for E in C(A)),4)for B in product((1,-1),repeat=A))
b={6:up(X**3/6),5:up(8*X**2/15),4:up(X**2/2),3:up(4*X/3),2:up(X)}
class c:
	def __init__(A,M):A.n=H(M);A.h=sqrt_up(x(M));A.isd=up(1/sqrt_dn(det(M)))
	def vol(A,R2,pad=True):B=sqrt_up(R2)+(A.h if pad else 0);return up(b[A.n]*B**A.n*A.isd)
assert mm(L(S),mm(G,S))==G,'G not S-invariant'
A1=mm(S,S)
assert mm(S,A1)==[[I(A==B)for B in C(6)]for A in C(6)]
for O in([1,2,3,4,5,6],[0,0,0,7,-2,5]):d=O[3],-O[4],O[5];f=[D(S[B][A]*O[A]for A in C(6))for B in C(6)];assert(f[3],-f[4],f[5])==(d[1],d[2],d[0])
assert DELTA>=EPS_OR_MAX
T12_MAX=W_A*G_SC*R_A_MAX**2
assert(1+EPS_OR_MAX)*W_A*G_SC*F(56905,100)**2<=(1+DELTA)*T12_MAX
R=T12_MAX/W_A
B2=T12_MAX/s
E6=c(G)
def e(i):return[I(i==A)for A in C(6)]
def add(*A):return[D(A)for A in T(*A)]
def neg(v):return[-A for A in v]
A2={'s_x=0':([0,0,0,1,-1,1],[e(0),e(1),e(2),add(e(3),e(4)),add(e(4),e(5))]),'x0=x1':([0,0,0,1,1,0],[e(0),e(1),e(2),add(e(3),neg(e(4))),e(5)]),'x1=x2':([0,0,0,0,1,1],[e(0),e(1),e(2),e(3),add(e(4),neg(e(5)))]),'x2=x0':([0,0,0,1,0,-1],[e(0),e(1),e(2),add(e(3),e(5)),e(4)])}
n=[]
for(AC,(o,g))in A2.items():assert U(D(A*B for(A,B)in T(o,A))==0 for A in g);A3=j(e(A)for A in C(6)if abs(D(A*B for(A,B)in T(o,e(A))))==1);assert abs(det(L(g+[A3])))==1;p=L(g);n.append(c(mm(L(p),mm(G,p))))
A4=c([A[:3]for A in G[:3]])
E5_B0=c([A[1:]for A in G[1:]])
def cnt_a_up(s):A=s*R;return up((E6.vol(A)+D(B.vol(A)for B in n)+A4.vol(A))/6)
def cnt_b_up(s):A=s*B2;return up((E6.vol(A)+E5_B0.vol(A)+2)/2)
def CB(u):return I(cnt_b_up(min(u,QB_MAX)+DELTA))+1+SEC_PAD
S5=[[F(G[A][B])-F(G[A][0]*G[0][B],G[0][0])for B in C(1,6)]for A in C(1,6)]
A6=up(1/sqrt_dn(det(S5)))
E5_S5=c(S5)
A2_5=[]
for(AC,(o,g))in A2.items():g5=[A[1:]for A in g if A[0]==0];assert H(g5)==4;p5=L(g5);A2_5.append(c(mm(L(p5),mm(S5,p5))))
A4_5=c([A[:2]for A in S5[:2]])
def SA(s):A=s*R;B=up((E5_S5.vol(A)+D(B.vol(A)for B in A2_5)+A4_5.vol(A))/6);return up(cnt_a_up(s)/J+B)
def SB(s):return SA(s)
Ha_EXACT=I(cnt_a_up(QA_MAX+DELTA))+1
N_SC=1+Ha_EXACT
def main():T=CB(SHELL_Q[0]);H=CB(SHELL_Q[1]);O,L=K_STRIDES;assert T<=1<<O and H<=1<<L;A7=1<<O;A8=1<<L;S=SA(QA_MAX);u=min(QA_MAX,F(1)-SHELL_Q[0]+DELTA);v=SA(u);i=up(F(N_SC)*F(H));W=I(cnt_b_up(QB_MAX+DELTA))+1;j=Ha_EXACT;assert j<=I(J*S);X=inv(G);w=[sqrt_up((QA_MAX+DELTA)*R*X[A][A])for A in C(6)];x=[sqrt_up((QB_MAX+DELTA)*B2*X[A][A])for A in C(6)];A1=[sqrt_up((F(1)+DELTA)*R*X[A][A])for A in C(6)];A2=[sqrt_up((F(1)+DELTA)*B2*X[A][A])for A in C(6)];n=U(A1[A]<F(k[A]+1)for A in C(6))and U(A2[A]<F(l[A]+1)for A in C(6))and 8*Q<1<<64 and Z<1<<59;o=H<=a and T<=1<<O and H<=1<<L and W<a and ROW_VBASE+H<1<<52;A3=P_LAT;A4=1;p=8*(1<<B);q=STAGEB_G_SP*8+(B+1)*p*8+D((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(STAGEB_G_SP,p)*8+24*(1<<B);r=7*(1<<E);c=F_NODE_SP*8+(E+1)*r*8+D((1<<E-A)*(7*(1<<A)+E+4)for A in C(E+1))*8+8*N(F_NODE_SP,r)*8+24*(1<<E)+N_B*P;d=16*W+STAGEB+(1<<30);b=up(F(H)+2*P_LAT+(1<<20));e=-(-b.numerator//b.denominator>>BLK)+1;pt_b=pi_tab_bytes();f=8*Q+8*m+(N_SC+((N_SC*E8_INNER_SHELLS+63)//64))*S_SKEW+DUMMY_ARENA+32*W+(1<<14)+y+WHEEL_TABS+PT_TABLES_CAP+pt_b;A5=F(2)**57 if A0<=57 else V;g=z+A5+1072*S+pt_b;s=up(i+N_SC*(2*P_LAT+(1<<20))+Y*g+N_B*d+f+c+F(2)**64+F(2)**64+F(2)**60);A=lambda x:K(log2(F(x).numerator)-log2(F(x).denominator))+5e-07;A6=[(O,M(K(SHELL_Q[0]+DELTA),7),M(A(S),4)),(L,M(K(SHELL_Q[1]+DELTA),7),M(A(v),4))];h=dict(T12_MAX_log2=A(T12_MAX),corner_h_a=K(E6.h/sqrt_dn(R)),corner_h_b=K(E6.h/sqrt_dn(B2)),CB0_log2=A(T),CB1_log2=A(H),kappa_max=L,Ea_plus_log2=A(j),Eb_plus_log2=A(W),SA1_log2=A(S),SB1_log2=A(S),n_sc_nodes=N_SC,n_list_nodes=Y,n_bcoord_nodes=N_B,max_rows_per_Cs=A4,epoch_buf_bytes=A3,skew_stride_bytes=S_SKEW,row_vbase=ROW_VBASE,stageb_g_L=B,stageb_g_bytes=q,stageb_cap_bytes=STAGEB,bcoord_node_log2=A(d),f_node_L=E,f_node_log2=A(c),levels=A6,score_rows_total_log2=A(i),score_node_log2=A(b),score_node_blocks_log2=A(e),emitter_log2=A(f),list_node_log2=A(g),list_pool_cap_log2=A(z),machine_total_log2=A(s),box_ok=n,sink_ok=o,amax=[M(K(A),2)for A in w],bmax=[M(K(A),2)for A in x]);t=dict(delta_ge_eps_or=DELTA>=EPS_OR_MAX,box_ok=n,sink_ok=o,shell0_fits_2_49=T<=1<<O,shell1_fits_2_52=H<=1<<L,stageb_g_fits_ok=q<=STAGEB,bcoord_node_lt_2_64=d<1<<64,f_node_lt_2_64=c<1<<64,score_node_lt_2_64=b<F(2)**64,row_block_fits_26_bits=e<1<<26,row_block_fits_29_bits=e<1<<29,max_rec_addr_lt_2_52=ROW_VBASE+H<1<<52,max_rec_addr_lt_2_64=ROW_VBASE+H<1<<64,a_tab_8b_and_1plane_btab_ok=8*Q+8*m<1<<64,dummy_arena_ok=21*2*W*8<DUMMY_ARENA,pt_e3_bounds_ok=PT_E3_ENTRIES>((1023<<13)|4096)and PT_E3_BYTES<PT_TABLES_CAP,emitter_lt_2_64=f<2**64,list_node_lt_2_64=g<2**64,b1_disjoint_va_ok=(1<<52)+g<2**64,machine_lt_2_100=s<F(2)**100);h['checks']=t;h['ok']=U(t.values());return h
def ko(p):import io;return io.StringIO('\n'.join(A if A==''or A[:2]=='//'or A[-1]==':'or A[0]==' 'else' '+A.replace(',',', ')for A in open(p,encoding='ascii').read().split('\n')))

# --- SIGMA-lite Band-1c automorphism-shared lists ---
import math, os, random
Fraction = F
import os
import random
SIGMA_ON = True
C_SIGMA = 1.52             # sigma_list8, Ir per derived list word
C_REBASE = 1.52            # sigma_rebase8, Ir per derived table word
PAD_MAX = 7                # max 64 B alignment padding words per bucket (P64 = 56 B)
TABLE_WORDS_PER_BKT = 2    # Direct-Apply Band-1c 16 B (start_k, end_k) pair
TABLE_EXTRA = 128          # per (derived list, shell): rounding to 16x (128-word) blocks
PI_TAB_BYTES = 1 << 55     # 8 B per score offset b_off < 2^52 (32 PiB)
C_BCAST_16B = 1.035        # bcast_ls64 price per 16 B
PI_BUILD_IR = 4096.0       # master build of PI_TAB on E_0 per b-class
N_SHELL_TAIL=1024;_bands=[];_HERE=os.path.dirname(os.path.abspath(__file__));M64=(1<<64)-1
def _n_bclasses():return int(cnt_b_up(QB_MAX+DELTA))+1
def list_factor(c_list):return(c_list+2.*C_SIGMA)/(3.*c_list)if SIGMA_ON else 1.
def bucket_factor(dc):return(dc+PAD_MAX*2.+2.*(PAD_MAX*C_SIGMA+TABLE_WORDS_PER_BKT*C_REBASE))/(3.*dc)if SIGMA_ON else 1.
def extra_ir(n_lists,n_shells,n_list_nodes=float(1<<33)):return 0. if not SIGMA_ON else(2./3.)*n_lists*n_shells*(TABLE_EXTRA*(C_SIGMA+C_REBASE))+(1./3.)*n_lists*n_shells*(4.*TABLE_EXTRA)+PI_BUILD_IR*_n_bclasses()+n_list_nodes*PI_TAB_BYTES/16.*C_BCAST_16B
def pi_tab_bytes():return PI_TAB_BYTES if SIGMA_ON else 0
def pi_upper(x):assert x>=355991;l=math.log(x);return x/l*(1.+1./l+2.51/(l*l))*(1.+1e-12)
def pi_lower(x):assert x>=88783;l=math.log(x);return x/l*(1.+1./l+2./(l*l))*(1.-1e-12)
def band1c_unit_and_bytes(lo,hi,n_shells,max_ideals_per_prime=6.):W=_n_bclasses();pm=2.**hi;nl=max_ideals_per_prime*(pi_upper(pm)-pi_lower(2.**lo));pl=8.*W+n_shells*(72.*pm+2.*N_SHELL_TAIL);return nl*pl,3.*pl,nl
def band1ab_unit_and_bytes(lo,hi,n_shells,n_sec,k_rad,max_ideals_per_prime=6.):W=_n_bclasses();pm=2.**hi;nl=max_ideals_per_prime*(pi_upper(pm)-pi_lower(2.**lo));pl=64.*W+n_shells*(64.*pm*n_sec*k_rad)+3584.*pm*n_sec;return nl*pl,pl,nl
def band_shards_uncond(lo,hi,ps,cap,ns,pc,psp,nsa,kra,nsb,krb):
	if not SIGMA_ON:return ps
	if lo<pc:a,b=(nsa,kra)if hi<=psp else(nsb,krb);by,mu,nl=band1ab_unit_and_bytes(lo,hi,ns,a,b);k='b1a'if hi<=psp else'b1b'
	else:by,mu,nl=band1c_unit_and_bytes(lo,hi,ns);k='b1c'
	assert mu<cap;sh=int(math.ceil(by/(cap-mu)))+1;_bands.append(dict(kind=k,lo=lo,hi=hi,band=[round(lo,4),round(hi,4)],lists_ub=round(nl),bytes_log2=round(math.log2(by),4),max_unit_log2=round(math.log2(mu),4),shards=sh,parent_shards=ps));return sh
def last_bands():o=list(_bands);_bands.clear();return o
SEG_WRITES={k:{f'x{i}'for i in range(16)}|{'x19','x20'}for k in('sigma_list8','sigma_rebase8')}
def _segments(p,pre):import v25_verify as V;a,b,c=V.AC(p,pre);return a,b,c,V._b1_decode(a,dict(b))
def reg_scan(p):
	pr,_,sg,dc=_segments(p,'sigma_');o={}
	for nm,al in SEG_WRITES.items():
		w,x18=set(),False
		for tx,d,s in zip(pr,dc,sg):
			if s!=nm:continue
			x18|='x18'in tx.replace(',',' ').split()or'w18'in tx;op=d[0]
			if op=='ld64b':w|={f'x{d[1]+k}'for k in range(8)}
			elif op in('ldr_lsl3','add_reg','add_imm'):w.add(f'x{d[1]}')
			elif op not in('st64b','cmp','bcc','ret'):w.add('unknown:'+op)
		o[nm]=dict(writes=sorted(w,key=lambda r:(len(r),r)),uses_x18=x18,writes_x30='x30'in w,ok=not x18 and w<=al)
	return o
def _run(dc,lb,en,rg,mm):
	import v25_verify as V;c=V._B1CPU(dc,mm,{})
	for r,v in rg.items():c.x[r]=v&M64
	c.x[30]=0;t={};c.run(lb[en],set(),{},t);return c.x,sum(t.values())-sum(v for k,v in t.items()if dc[k][0]=='ret')
def sigma_matrix():
	import model_bn254_v6 as M;H=M.H_COEFFS;F=Fraction
	def mm(a,b):
		r=[F(0)]*(len(a)+len(b)-1)
		for i,x in enumerate(a):
			for j,y in enumerate(b):r[i+j]+=x*y
		for k in range(len(r)-1,5,-1):
			if r[k]:
				for j in range(7):r[k-6+j]-=r[k]*H[j]
		return(r+[F(0)]*6)[:6]
	ZK=[[F(c,3)for c in r]for r in M.ZK_NUM];A=[r[:]+[F(int(i==j))for j in range(6)]for i,r in enumerate(ZK)]
	for c in range(6):
		p=next(r for r in range(c,6)if A[r][c]!=0);A[c],A[p]=A[p],A[c];A[c]=[x/A[c][c]for x in A[c]]
		for r in range(6):
			if r!=c and A[r][c]!=0:A[r]=[x-A[r][c]*y for x,y in zip(A[r],A[c])]
	Zi=[r[6:]for r in A];sg=[F(c,3)for c in M.SIGMA_NUM];rs=[]
	for i in range(6):
		ac,pw=[F(0)]*6,[F(1)]+[F(0)]*5
		for c in ZK[i]:ac=[x+c*y for x,y in zip(ac,pw)];pw=mm(pw,sg)
		rs.append([sum(ac[k]*Zi[k][j]for k in range(6))for j in range(6)])
	assert all(x.denominator==1 for r in rs for x in r);return[[int(x)for x in r]for r in rs]
EK=(0,5,1,2,3,4)
def _canon(b):import v20_lat_b2 as Z;I6=[[int(i==j)for j in range(6)]for i in range(6)];return tuple(Z._canon_cone_ref((0,0,0,1,0,0),tuple(b),I6,I6)[1])
def _canon_fast(b):
	for j in EK:
		if b[j]:return tuple(b)if b[j]>0 else tuple(-x for x in b)
	return tuple(b)
def _ball(G,T):
	n=len(G);Lm=[[0.]*n for _ in range(n)];Dg=[0.]*n
	for i in range(n):
		Dg[i]=G[i][i]-sum(Lm[i][k]**2*Dg[k]for k in range(i))
		for j in range(i+1,n):Lm[j][i]=(G[j][i]-sum(Lm[j][k]*Lm[i][k]*Dg[k]for k in range(i)))/Dg[i]
	o,b=[],[0]*n
	def rc(i,rm):
		c=sum(Lm[j][i]*b[j]for j in range(i+1,n));r=math.sqrt(max(rm,0.)/Dg[i])
		for v in range(math.floor(-c-r)-1,math.ceil(-c+r)+2):
			t=rm-Dg[i]*(v+c)**2
			if t<-1e-6*T:continue
			b[i]=v
			if i==0:
				if sum(b[x]*G[x][y]*b[y]for x in range(n)for y in range(n))<=T and any(b):o.append(tuple(b))
			else:rc(i-1,t)
		b[i]=0
	rc(n-1,float(T));return o
def chain_test(n_primes=2,n_cells=1200,n_rows=6,p_lo=60,seed=1):
	import model_bn254_v6 as M,v20_lat_b2 as Z,v25_verify as V
	rg=random.Random(seed);Sg=sigma_matrix();sv=lambda b:tuple(sum(b[i]*Sg[i][j]for i in range(6))for j in range(6));ng=lambda b:tuple(-x for x in b)
	ST=[list(r)for r in zip(*Sg)];mm=lambda A,B:[[sum(A[i][k]*B[k][j]for k in range(6))for j in range(6)]for i in range(6)]
	gi=mm(Sg,mm(G,ST))==G;se=ST==S;T=4*10**6
	while 1:
		cs=[b for b in _ball(G,T)if _canon_fast(b)==b]
		if len(cs)>=n_cells:break
		T=int(T*1.25)
	cst=set(cs);stb=all(_canon_fast(sv(b))in cst for b in cs);cro=all(_canon(v)==_canon_fast(v)for b in cs[:200]for v in(b,ng(b),sv(b),ng(sv(b))))
	en={b:ROW_VBASE+o for b,o in zip(cs,rg.sample(range(1,1<<51),len(cs)))};ev_=lambda v:en[_canon_fast(v)]
	SK=ROW_VBASE;PB=1<<58;PBI=(PB-8*ROW_VBASE)&M64;pm={PB+8*(en[b]-ROW_VBASE):ev_(sv(b))for b in cs};pm[PB]=SK
	bo=all((PBI+8*(ROW_VBASE+o))&M64==PB+8*o for o in(0,1,(1<<52)-1))
	kp=os.path.join(_HERE,'kernels_v32.s');_,kl,_,kd=_segments(kp,'sigma_');bp,bl,_=V.AC(kp,'b1c_');bd=V._b1_decode(bp,bl)
	ev=lambda co,y,p:sum(c*pow(y,i,p)for i,c in enumerate(co))%p;cp=[(M.U_BN254+1)*c+(2 if i==0 else 0)for i,c in enumerate(M.W_COEFFS)]
	zk=lambda y,p:[ev(M.ZK_NUM[i],y,p)*pow(3,-1,p)%p for i in range(6)];rr=lambda v,rz,p:sum(v[i]*rz[i]for i in range(6))%p
	un=[tuple(int(k==i)for k in range(6))for i in range(6)];od=list(cs);rg.shuffle(od)
	st=dict(pr=0,s1=0,wm=0,tm=0,sc=0,nm=0,sk=0,fa=0,ap=0,lg=0,af=0,fl=0,rw=0,br=0,mb=0,qa=True,ol=set(),ot=set(),pu=[]);p=p_lo
	while st['pr']<n_primes and p<100000:
		p+=1
		if not M._isp(p):continue
		rt=[y for y in range(p)if ev(M.H_COEFFS,y,p)==0]
		if len(rt)!=6:continue
		sr=lambda rz:([y for y in rt if all(rr(sv(un[i]),zk(y,p),p)==rz[i]for i in range(6))]+[None])[0]
		y0=rt[0];y1=sr(zk(y0,p));y2=sr(zk(y1,p))if y1 is not None else None
		if y2 is None:continue
		rzs=[zk(y,p)for y in(y0,y1,y2)];cvs=[ev(cp,y,p)for y in(y0,y1,y2)];ss=[Z._sqrt_mod((-c)%p,p)for c in cvs];st['qa']&=len({s>0 for s in ss})==1
		if min(ss)<=0:continue
		rp=[od,[sv(b)for b in od],[sv(sv(b))for b in od]];st['s1']+=sum(rr(rp[j][i],rzs[j],p)!=rr(od[i],rzs[0],p)for j in(1,2)for i in range(len(od)))
		st['fl']+=sum(_canon_fast(v)!=v for v in rp[1]+rp[2]);me=dict(pm);LB=[1<<40,(1<<40)+(1<<36),(1<<40)+(2<<36)];TB=[1<<37,(1<<37)+(1<<33),(1<<37)+(2<<33)];tw=-(-(2*p)//128)*128
		def bld(ds,j,lb,tb):
			bk={}
			for v in rp[j]:bk.setdefault(rr(v,rzs[j],p),[]).append(ev_(v))
			a=lb
			for k in range(p):
				a=(a+63)&~63;ds[tb+16*k]=a
				for e in bk.get(k,()):ds[a]=e;a+=8
				ds[tb+16*k+8]=a
				while a&63:ds[a]=SK;a+=8
			nw=(a-lb)//8;np=-(-nw//128)*128
			for ix in range(nw,np):ds[lb+8*ix]=SK
			for ix in range(2*p,tw):ds[tb+8*ix]=lb
			return np
		nw=bld(me,0,LB[0],TB[0])
		try:
			for j in(1,2):
				_,o1=_run(kd,kl,'sigma_list8',{19:LB[j-1],20:LB[j],21:LB[j-1]+8*nw,25:PBI},me)
				_,o2=_run(kd,kl,'sigma_rebase8',{19:TB[0],20:TB[j],21:TB[0]+8*tw,25:(LB[j]-LB[0])&M64},me)
				st['ol'].add(o1/(nw/128));st['ot'].add(o2/(tw/128))
		except ValueError:st['af']+=1;continue
		for j in(1,2):
			dm={};dn=bld(dm,j,LB[j],TB[j]);st['wm']+=(dn!=nw)+sum(me.get(LB[j]+8*i)!=dm.get(LB[j]+8*i)for i in range(nw));st['tm']+=sum(me.get(TB[j]+8*k)!=dm.get(TB[j]+8*k)for k in range(2*p))
		CU=1<<52;ns=3*n_rows;gt=[{}for _ in range(ns)];wt=[{}for _ in range(ns)]
		a0=tuple(rg.randint(-60,60)for _ in range(6));dv=tuple(rg.randint(-9,9)for _ in range(6));rl=[tuple(a0[k]+i*dv[k]for k in range(6))for i in range(n_rows)]
		try:
			for j in range(3):
				rz,s,cv=rzs[j],ss[j],cvs[j];ms=(p-s,s)
				for mi,m in enumerate(ms):k0=m*rr(rl[0],rz,p)%p;kd_=m*rr(dv,rz,p)%p;me[CU+32*mi]=16*((k0-kd_)%p);me[CU+32*mi+8]=16*kd_;me[CU+32*mi+16]=16*p;me[CU+32*mi+24]=TB[j]
				for i,a in enumerate(rl):
					for m in ms:k=m*rr(a,rz,p)%p;sp=(me[TB[j]+16*k+8]-me[TB[j]+16*k])//8;st['br']+=sp>=8;st['mb']=max(st['mb'],sp//8);st['rw']+=1
					c=V._B1CPU(bd,me,gt[j*n_rows+i]);D=c.x;D[20],D[27]=CU,CU+64;D[26],D[28]=4*bl['b1c_sync_ret'],4*bl['b1c_apply_end'];D[29],D[30]=1,0;c.run(bl['b1c_row'],set(),{},{})
				for i,a in enumerate(rl):
					ra=rr(a,rz,p);wd=wt[j*n_rows+i]
					for b in cs:
						rb=rr(b,rz,p);c=((rb+s*ra)%p==0)+((rb-s*ra)%p==0);st['nm']+=(bool(c)!=((cv*ra*ra+rb*rb)%p==0))
						if c:wd[en[b]]=wd.get(en[b],0)+c
		except(ValueError,KeyError,IndexError):st['af']+=1;continue
		for li in range(ns):
			g=dict(gt[li]);st['sk']+=g.pop(SK,0);st['fa']+=sum(1 for a in g if a not in wt[li])
			st['sc']+=sum(g.get(a,0)!=(c&255)for a,c in wt[li].items())+sum(1 for a in g if a not in wt[li]);st['lg']+=sum(wt[li].values());st['ap']+=sum(g.values())
		st['pr']+=1;st['pu'].append(p)
	ok=(gi and se and stb and cro and bo and st['qa']and st['pr']==n_primes and st['s1']==st['wm']==st['tm']==st['sc']==st['nm']==st['sk']==st['fa']==st['af']==0 and st['ap']==st['lg']>0 and st['fl']>0)
	return dict(ok=ok,sigma_matrix_matches_stor_bound_S=se,gram_G_sigma_invariant_exact=gi,cells=len(cs),cell_set_sigma_stable=stb,sign_rule_matches_canon_cone_ref=cro,pi_bias_ok=bo,qr_of_minus_c_agrees_on_orbit=st['qa'],primes_used=st['pu'],ideals_per_prime=3,rows_per_line=n_rows,row_reads=st['rw'],lemma_s1_residue_errors=st['s1'],reps_flipped_by_sign_rule=st['fl'],derived_word_mismatches=st['wm'],derived_table_mismatches=st['tm'],score_byte_errors=st['sc'],prod_norm_predicate_errors=st['nm'],foreign_addresses=st['fa'],sink_dummy_hits_executed=st['sk'],logical_hits=st['lg'],applied_hits=st['ap'],rows_reading_multiblock_buckets=st['br'],max_bucket_blocks=st['mb'],faults=st['af'],sigma_list8_ops_per_128_words=sorted(st['ol']),sigma_rebase8_ops_per_128_words=sorted(st['ot']))
def layout_check(g):
	import model_bn254_v6 as M;cap=float(z);bs=g.get('sigma_band1')or[];er=0
	for b in bs:
		by,mu,_=band1c_unit_and_bytes(b['lo'],b['hi'],float(M.B_A_SHELLS))if b['kind']=='b1c'else band1ab_unit_and_bytes(b['lo'],b['hi'],float(M.B_A_SHELLS),*(M.N_SEC_B1A,M.K_RAD_B1A)if b['kind']=='b1a'else(M.N_SEC_B1B,M.K_RAD_B1B))
		er+=not(mu<cap and b['shards']==int(math.ceil(by/(cap-mu)))+1)
	tot=g['b1_band_shards_total'];nd=g['stor_bound']['list_node_log2'];e0=g['stor_bound']['emitter_log2'];bv=g['stor_bound']['checks']['b1_disjoint_va_ok']
	mbi=6*int(math.ceil(pi_upper(1<<44)));mcb=32*mbi;cf=18.*(2.**g['stor_bound']['Eb_plus_log2'])+256.*(1<<44)+mcb<float(1<<57)
	ok=er==0 and len(bs)>=8 and tot<=Y and nd<64. and e0<64. and bv and cf and g['list_1node_ram_log2']<=nd
	return dict(ok=ok,unconditional_ideals_per_prime_bound=6,n_subbands=len(bs),mismatches=er,shards_total_uncond=tot,n_list_nodes=Y,shards_le_N_L=tot<=Y,list_node_log2=round(nd,6),emitter_log2=round(e0,6),b1_disjoint_va_ok=bv,max_b1_ideals_uncond=mbi,max_cursor_bytes_log2=round(math.log2(mcb),4),scratch_plus_cursors_lt_2_57=cf,cap_log2=round(math.log2(cap),6))
def verify_sigma(geometry=None,n_primes=2,n_cells=1200,n_rows=6,p_lo=30,big=False):
	kp=os.path.join(_HERE,'kernels_v32.s');rs=[chain_test(4,2500,8,200,2),chain_test(1,4500,8,30,3)]if big else[chain_test(n_primes,n_cells,n_rows,p_lo,1)]
	lo=sorted({x for r in rs for x in r['sigma_list8_ops_per_128_words']});to=sorted({x for r in rs for x in r['sigma_rebase8_ops_per_128_words']})
	pk=len(lo)==1 and lo[0]/128.<=C_SIGMA and len(to)==1 and to[0]/128.<=C_REBASE;rg=reg_scan(kp);rk=all(r['ok']for r in rg.values());ly=layout_check(geometry)if geometry is not None else dict(ok=True)
	return dict(ok=pk and rk and all(r['ok']for r in rs)and ly['ok'],sigma_on=SIGMA_ON,prices_from_emulation=dict(sigma_list8_per_word=round(lo[0]/128.,6)if len(lo)==1 else lo,sigma_rebase8_per_word=round(to[0]/128.,6)if len(to)==1 else to),prices_match_ledger=pk,c_sigma=C_SIGMA,c_rebase=C_REBASE,register_scan=rg,register_scan_ok=rk,layout=ly,chain=rs)
if __name__=='__main__':import json,time as q;A8=q.time();i=main();i['seconds']=M(q.time()-A8,3);print(json.dumps(i,indent=1,default=str));sys.exit(0 if i['ok']else 1)
