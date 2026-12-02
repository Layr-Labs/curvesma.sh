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
R_A_MAX=F(530,1)
W_A,s=1764,1000
DELTA=F(1,200)
EPS_OR_MAX=F(1,200)
QA_MAX,QB_MAX=F(17,20),F(17,20)
SHELL_Q=F(45,100),F(85,100)
K_STRIDES=49,52
K_MIN_STRIDE=49
ROW_VBASE=1<<48
N_SEC=744
SEC_ALIGN=128
SEC_PAD=1+N_SEC*SEC_ALIGN
BLK=38
J=64
Y=1<<30
N_B=1<<16
P=1<<14
P_LAT=1<<16
S_SKEW=1<<16
DUMMY_ARENA=1<<60
E8_INNER_SHELLS=24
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
F_NODES=1
E=51
F_NODE_SP=33267214297347988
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
assert(1+EPS_OR_MAX)*W_A*G_SC*F(52600,100)**2<=(1+DELTA)*T12_MAX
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
def main():T=CB(SHELL_Q[0]);H=CB(SHELL_Q[1]);O,L=K_STRIDES;assert T<=1<<O and H<=1<<L;A7=1<<O;A8=1<<L;S=SA(QA_MAX);u=min(QA_MAX,F(1)-SHELL_Q[0]+DELTA);v=SA(u);i=up(F(N_SC)*F(H));W=I(cnt_b_up(QB_MAX+DELTA))+1;j=Ha_EXACT;assert j<=I(J*S);X=inv(G);w=[sqrt_up((QA_MAX+DELTA)*R*X[A][A])for A in C(6)];x=[sqrt_up((QB_MAX+DELTA)*B2*X[A][A])for A in C(6)];A1=[sqrt_up((F(1)+DELTA)*R*X[A][A])for A in C(6)];A2=[sqrt_up((F(1)+DELTA)*B2*X[A][A])for A in C(6)];n=U(A1[A]<F(k[A]+1)for A in C(6))and U(A2[A]<F(l[A]+1)for A in C(6))and 8*Q<1<<64 and Z<1<<59;o=H<=a and T<=1<<O and H<=1<<L and W<a and ROW_VBASE+H<1<<52;A3=P_LAT;A4=1;p=8*(1<<B);q=STAGEB_G_SP*8+(B+1)*p*8+D((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(STAGEB_G_SP,p)*8+24*(1<<B);r=7*(1<<E);c=F_NODE_SP*8+(E+1)*r*8+D((1<<E-A)*(7*(1<<A)+E+4)for A in C(E+1))*8+8*N(F_NODE_SP,r)*8+24*(1<<E)+N_B*P;d=16*W+STAGEB+(1<<30);b=up(F(H)+2*P_LAT+(1<<20));e=-(-b.numerator//b.denominator>>BLK)+1;f=8*Q+8*m+(N_SC+((N_SC*E8_INNER_SHELLS+63)//64))*S_SKEW+DUMMY_ARENA+32*W+(1<<14)+y+WHEEL_TABS+PT_TABLES_CAP;A5=F(2)**57 if A0<=57 else V;g=z+A5+1072*S;s=up(i+N_SC*(2*P_LAT+(1<<20))+Y*g+N_B*d+f+F_NODES*c+F(2)**64+F(2)**64+F(2)**60);A=lambda x:K(log2(F(x).numerator)-log2(F(x).denominator))+5e-07;A6=[(O,M(K(SHELL_Q[0]+DELTA),7),M(A(S),4)),(L,M(K(SHELL_Q[1]+DELTA),7),M(A(v),4))];h=dict(T12_MAX_log2=A(T12_MAX),corner_h_a=K(E6.h/sqrt_dn(R)),corner_h_b=K(E6.h/sqrt_dn(B2)),CB0_log2=A(T),CB1_log2=A(H),kappa_max=L,Ea_plus_log2=A(j),Eb_plus_log2=A(W),SA1_log2=A(S),SB1_log2=A(S),n_sc_nodes=N_SC,n_list_nodes=Y,n_bcoord_nodes=N_B,max_rows_per_Cs=A4,epoch_buf_bytes=A3,skew_stride_bytes=S_SKEW,row_vbase=ROW_VBASE,stageb_g_L=B,stageb_g_bytes=q,stageb_cap_bytes=STAGEB,bcoord_node_log2=A(d),f_nodes=F_NODES,f_node_L=E,f_node_log2=A(c),levels=A6,score_rows_total_log2=A(i),score_node_log2=A(b),score_node_blocks_log2=A(e),emitter_log2=A(f),list_node_log2=A(g),list_pool_cap_log2=A(z),machine_total_log2=A(s),box_ok=n,sink_ok=o,amax=[M(K(A),2)for A in w],bmax=[M(K(A),2)for A in x]);t=dict(delta_ge_eps_or=DELTA>=EPS_OR_MAX,box_ok=n,sink_ok=o,shell0_fits_2_49=T<=1<<O,shell1_fits_2_52=H<=1<<L,stageb_g_fits_ok=q<=STAGEB,bcoord_node_lt_2_64=d<1<<64,f_node_lt_2_64=c<1<<64 and 4*F_NODE_SP*8<1<<64,score_node_lt_2_64=b<F(2)**64,row_block_fits_26_bits=e<1<<26,row_block_fits_29_bits=e<1<<29,max_rec_addr_lt_2_52=ROW_VBASE+H<1<<52,max_rec_addr_lt_2_64=ROW_VBASE+H<1<<64,a_tab_8b_and_1plane_btab_ok=8*Q+8*m<1<<64,dummy_arena_ok=21*2*W*8<DUMMY_ARENA,pt_e3_bounds_ok=PT_E3_ENTRIES>((1023<<13)|4096)and PT_E3_BYTES<PT_TABLES_CAP,emitter_lt_2_64=f<2**64,list_node_lt_2_64=g<2**64,b1_disjoint_va_ok=(1<<52)+g<2**64,machine_lt_2_100=s<F(2)**100);h['checks']=t;h['ok']=U(t.values());return h
if __name__=='__main__':import json,time as q;A8=q.time();i=main();i['seconds']=M(q.time()-A8,3);print(json.dumps(i,indent=1,default=str));sys.exit(0 if i['ok']else 1)
def ko(p):import io;return io.StringIO('\n'.join(A if A==''or A[:2]=='//'or A[-1]==':'or A[0]==' 'else' '+A.replace(',',', ')for A in open(p,encoding='ascii').read().split('\n')))