f=len
R=None
r=tuple
g=next
AF=R
X=all
Z=zip
L=round
h=max
M=float
N=int
I=f
H=sum
C=range
import sys
from fractions import Fraction as F
from itertools import product
from math import isqrt as t,log2 as u
G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]]
P=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]]
G_SC=196608
R_A_MAX=F(470,1)
W_A,s=1764,1000
DELTA=F(150,10000)
EPS_OR_MAX=F(150,10000)
QA_MAX,QB_MAX=F(17,20),F(17,20)
S=F(45,100),F(85,100)
K_STRIDES=49,52
Aa=49
a=1<<48
N_SEC=423
AG=128
SEC_PAD=1+N_SEC*AG
AH=38
v=64
Y=1<<28
N_B=1<<16
AI=1<<14
i=1<<17
w=1<<16
x=6<<57
E8_INNER_SHELLS=64
y=355,330,309,236,236,236
z=472,439,411,314,314,314
AJ=r(2*A+1 for A in y)
AK=r(2*A+1 for A in z)
b=1
for j in AJ:b*=j
k=1
for j in AK:k*=j
A0=k
A1=1<<52
AL=(1<<37)*8
AM=1<<31
A2=8388608
AN=8*A2
A3=1<<42
l=1<<25
B=8
STAGEB_G_SP=1909
E=46
F0_KG=18
F0_KC=36
F0_67_L,F0_67_KG,F0_67_KC=46,21,36
F_NODE_SP=11761736433758974
N_F_SHARDS=1
N_F1_SHARDS=8
F1_3_L,F1_3_KG,F1_3_KC=48,21,10
F1_4_L,F1_4_KG,F1_4_KC=47,31,10
F1_SP=31796997180538940
E9_FREE_RING_BYTES=1<<33
E9_TOUCHED_BYTES=1<<33
A4=30*(1<<59)
AO=57.
Ab,Ac,Ad=67.,66.5,59.5
N_SPLIT_NODES=13
def ntt_cached_spec(G):
	G=N(-(-M(G)//1))if G>1 else 1;u4=152.;rt=67108864;cs=[];A=h(2,(G-1).bit_length())
	for(Nv,kl,r3,l3)in((1<<A,A,0.,144.),(3*(1<<(A-2))if A>=3 and A-2<=49 and 3*(1<<(A-2))>=G else 0,A-2,86.,144.)):
		if not Nv or kl>(49 if r3 else 53):continue
		if kl<=49:od=kl&1;bn=27.5*kl+16.*od+r3;ln=144.+(u4 if Nv>rt else 0.);cs.append((Nv*(2.*bn+3.*ln),Nv*(bn+ln),Nv*(bn+2.*ln),24*Nv))
		else:Lc=28.27 if kl>=5 else 29.85;ln=l3+(u4 if Nv>rt else 0.);cs.append((Nv*(2.*Lc*kl+3.*ln),Nv*(Lc*kl+ln),Nv*(Lc*kl+2.*ln),24*Nv))
	if not cs:return R
	b_=min(cs,key=lambda x:x[0]);return b_[1],b_[2],b_[3]
def tree_ram_bytes(sp,lf,Lv,kgv,kcv):
	Mp=Lv+4;ls=lf*kgv;r_=ls*(1<<Lv);cb=0;cl=0
	if kcv:
		for A in C(Lv-kcv+1,Lv+1):
			sp_=ntt_cached_spec(ls*(1<<A)+Mp+2)
			if sp_ is not R:cb+=2*(1<<(Lv-A))*sp_[2];cl+=1
	nrz=(Lv+1-cl)+(1 if cl else 0);Rpp=((1<<Lv)*(ls+Mp)+(1<<(Lv-1))*(2*ls+Mp))*8;return sp*8+nrz*r_*8+cb+Rpp+8*h(sp,r_)*8+24*kgv*(1<<Lv)+N_B*AI+(1<<34)
J=96
T=F(355,113)
def D(q):q=F(q);return F(-((-q.numerator<<J)//q.denominator),1<<J)
def dn(q):q=F(q);return F((q.numerator<<J)//q.denominator,1<<J)
def sqrt_up(q):q=F(q);assert q>=0;B=(q.numerator<<2*J)//q.denominator+1;A=t(B);A+=A*A<B;return F(A,1<<J)
def sqrt_dn(q):q=F(q);return F(t((q.numerator<<2*J)//q.denominator),1<<J)
def det(M):
	M=[[F(A)for A in A]for A in M];B=I(M);D=F(1)
	for A in C(B):
		E=g(B for B in C(A,B)if M[B][A]!=0)
		if E!=A:M[A],M[E]=M[E],M[A];D=-D
		D*=M[A][A]
		for G in C(A+1,B):H=M[G][A]/M[A][A];M[G]=[M[G][B]-H*M[A][B]for B in C(B)]
	return D
def AP(M):
	D=I(M);A=[[F(M[A][B])for B in C(D)]+[F(N(A==B))for B in C(D)]for A in C(D)]
	for B in C(D):
		G=g(C for C in C(B,D)if A[C][B]!=0);A[B],A[G]=A[G],A[B];H=A[B][B];A[B]=[A/H for A in A[B]]
		for E in C(D):
			if E!=B and A[E][B]:J=A[E][B];A[E]=[A[E][C]-J*A[B][C]for C in C(2*D)]
	return[A[D:]for A in A]
K=lambda A,B:[[H(A[D][C]*B[C][E]for C in C(I(B)))for E in C(I(B[0]))]for D in C(I(A))]
Q=lambda A:[list(A)for A in Z(*A)]
def AQ(M):A=I(M);return h(F(H(B[D]*M[D][E]*B[E]for D in C(A)for E in C(A)),4)for B in product((1,-1),repeat=A))
AR={6:D(T**3/6),5:D(8*T**2/15),4:D(T**2/2),3:D(4*T/3),2:D(T)}
class O:
	def __init__(A,M):A.n=I(M);A.h=sqrt_up(AQ(M));A.isd=D(1/sqrt_dn(det(M)))
	def vol(A,R2,pad=True):B=sqrt_up(R2)+(A.h if pad else 0);return D(AR[A.n]*B**A.n*A.isd)
assert K(Q(P),K(G,P))==G,'G not S-invariant'
AS=K(P,P)
assert K(P,AS)==[[N(A==B)for B in C(6)]for A in C(6)]
for c in([1,2,3,4,5,6],[0,0,0,7,-2,5]):m=c[3],-c[4],c[5];n=[H(P[B][A]*c[A]for A in C(6))for B in C(6)];assert(n[3],-n[4],n[5])==(m[1],m[2],m[0])
assert DELTA>=EPS_OR_MAX
d=W_A*G_SC*R_A_MAX**2
assert(1+EPS_OR_MAX)*W_A*G_SC*F(47000,100)**2<=(1+DELTA)*d
U=d/W_A
B2=d/s
E6=O(G)
def A(i):return[N(i==A)for A in C(6)]
def V(*A):return[H(A)for A in Z(*A)]
def A5(v):return[-A for A in v]
A6={'s_x=0':([0,0,0,1,-1,1],[A(0),A(1),A(2),V(A(3),A(4)),V(A(4),A(5))]),'x0=x1':([0,0,0,1,1,0],[A(0),A(1),A(2),V(A(3),A5(A(4))),A(5)]),'x1=x2':([0,0,0,0,1,1],[A(0),A(1),A(2),A(3),V(A(4),A5(A(5)))]),'x2=x0':([0,0,0,1,0,-1],[A(0),A(1),A(2),V(A(3),A(5)),A(4)])}
A7=[]
for(AT,(o,W))in A6.items():assert X(H(A*B for(A,B)in Z(o,A))==0 for A in W);AU=g(A(B)for B in C(6)if abs(H(A*B for(A,B)in Z(o,A(B))))==1);assert abs(det(Q(W+[AU])))==1;A8=Q(W);A7.append(O(K(Q(A8),K(G,A8))))
AV=O([A[:3]for A in G[:3]])
AW=O([A[1:]for A in G[1:]])
def A9(s):A=s*U;return D((E6.vol(A)+H(B.vol(A)for B in A7)+AV.vol(A))/6)
def cnt_b_up(s):A=s*B2;return D((E6.vol(A)+AW.vol(A)+2)/2)
def AA(u):return N(cnt_b_up(min(u,QB_MAX)+DELTA))+1+SEC_PAD
e=[[F(G[A][B])-F(G[A][0]*G[0][B],G[0][0])for B in C(1,6)]for A in C(1,6)]
Ae=D(1/sqrt_dn(det(e)))
AX=O(e)
AB=[]
for(AT,(o,W))in A6.items():AC=[A[1:]for A in W if A[0]==0];assert I(AC)==4;AD=Q(AC);AB.append(O(K(Q(AD),K(e,AD))))
AY=O([A[:2]for A in e[:2]])
def p(s):A=s*U;B=D((AX.vol(A)+H(B.vol(A)for B in AB)+AY.vol(A))/6);return D(A9(s)/v+B)
def SB(s):return p(s)
Ha_EXACT=N(A9(QA_MAX+DELTA))+1
N_SC=1+Ha_EXACT
def main():Q=AA(S[0]);I=AA(S[1]);K,J=K_STRIDES;assert Q<=1<<K and I<=1<<J;AJ=1<<K;AK=1<<J;O=p(QA_MAX);A5=min(QA_MAX,F(1)-S[0]+DELTA);A6=p(A5);g=D(F(N_SC)*F(I));P=N(cnt_b_up(QB_MAX+DELTA))+1;j=Ha_EXACT;assert j<=N(v*O);R=AP(G);A7=[sqrt_up((QA_MAX+DELTA)*U*R[A][A])for A in C(6)];A8=[sqrt_up((QB_MAX+DELTA)*B2*R[A][A])for A in C(6)];A9=[sqrt_up((F(1)+DELTA)*U*R[A][A])for A in C(6)];AB=[sqrt_up((F(1)+DELTA)*B2*R[A][A])for A in C(6)];m=X(A9[A]<F(y[A]+1)for A in C(6))and X(AB[A]<F(z[A]+1)for A in C(6))and 8*b<1<<64 and k<1<<59;n=I<=A1 and Q<=1<<K and I<=1<<J and P<A1 and a+I<1<<52;AC=i;AD=1;o=8*(1<<B);q=STAGEB_G_SP*8+(B+1)*o*8+H((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*h(STAGEB_G_SP,o)*8+24*(1<<B);W=tree_ram_bytes(F_NODE_SP,7,E,F0_KG,F0_KC);W67=tree_ram_bytes(F_NODE_SP,6,F0_67_L,F0_67_KG,F0_67_KC);W13=tree_ram_bytes(F1_SP,3,F1_3_L,F1_3_KG,F1_3_KC);W14=tree_ram_bytes(F1_SP,4,F1_4_L,F1_4_KG,F1_4_KC);Wf1=h(W13,W14);Z=16*P+l+(1<<30);T=D(F(I)+2*i+(1<<20));Tg=D(32*T);c=-(-T.numerator//T.denominator>>AH)+1;e=8*b+8*A0+(N_SC+(N_SC*E8_INNER_SHELLS+63)//64)*w+x+16*N_SC+8*N_SC+(1<<46)+E9_FREE_RING_BYTES+E9_TOUCHED_BYTES+32*P+(1<<14)+AL+AM+A3;AE=F(2)**57 if AO<=57 else AF;V=A4+AE+1072*O;s=D(g+N_SC*(2*i+(1<<20))+Y*V+N_B*Z+e+N_F_SHARDS*h(W,W67)+N_F1_SHARDS*Wf1+N_SPLIT_NODES*F(2)**64+F(2)**64+F(2)**64+F(2)**60);A=lambda x:M(u(F(x).numerator)-u(F(x).denominator))+5e-07;AG=[(K,L(M(S[0]+DELTA),7),L(A(O),4)),(J,L(M(S[1]+DELTA),7),L(A(A6),4))];f=dict(T12_MAX_log2=A(d),corner_h_a=M(E6.h/sqrt_dn(U)),corner_h_b=M(E6.h/sqrt_dn(B2)),CB0_log2=A(Q),CB1_log2=A(I),kappa_max=J,Ea_plus_log2=A(j),Eb_plus_log2=A(P),SA1_log2=A(O),SB1_log2=A(O),n_sc_nodes=N_SC,n_list_nodes=Y,n_bcoord_nodes=N_B,max_rows_per_Cs=AD,epoch_buf_bytes=AC,skew_stride_bytes=w,row_vbase=a,stageb_g_L=B,stageb_g_bytes=q,stageb_cap_bytes=l,bcoord_node_log2=A(Z),f_node_L=E,f_node_kg=F0_KG,f_node_log2=A(W),f0_67_log2=A(W67),f1_shards=N_F1_SHARDS,f1_shard_log2=A(Wf1),split_nodes=N_SPLIT_NODES,levels=AG,score_rows_total_log2=A(g),score_node_log2=A(T),score_group32_log2=A(Tg),score_node_blocks_log2=A(c),emitter_log2=A(e),list_node_log2=A(V),list_pool_cap_log2=A(A4),machine_total_log2=A(s),box_ok=m,sink_ok=n,amax=[L(M(A),2)for A in A7],bmax=[L(M(A),2)for A in A8]);t=dict(delta_ge_eps_or=DELTA>=EPS_OR_MAX,box_ok=m,sink_ok=n,shell0_fits_2_49=Q<=1<<K,shell1_fits_2_52=I<=1<<J,stageb_g_fits_ok=q<=l,bcoord_node_lt_2_64=Z<1<<64,f_node_lt_2_64=W<1<<64,f0_67_lt_2_64=W67<1<<64,f1_shard_lt_2_64=Wf1<1<<64,score_node_lt_2_64=T<F(2)**64,score_group32_lt_2_64=Tg<F(2)**64,row_block_fits_26_bits=c<1<<26,row_block_fits_29_bits=c<1<<29,max_rec_addr_lt_2_52=a+I<1<<52,max_rec_addr_lt_2_64=a+I<1<<64,a_tab_8b_and_1plane_btab_ok=8*b+8*A0<1<<64,dummy_arena_ok=42*P*8<x,pt_e3_bounds_ok=A2>8384512 and AN<A3,emitter_lt_2_64=e<2**64,list_node_lt_2_64=V<2**64,b1_disjoint_va_ok=(1<<52)+V<2**64,machine_lt_2_100=s<F(2)**100);f['checks']=t;f['ok']=X(t.values());return f
if __name__=='__main__':import json,time as AE;AZ=AE.time();q=main();q['seconds']=L(AE.time()-AZ,3);print(json.dumps(q,indent=1,default=str));sys.exit(0 if q['ok']else 1)
def ko(p):
	E=',';import io;C={};A=R;F=[]
	for B in open(p,encoding='ascii').read().split('\n'):
		if B.startswith('.macro K_'):D=B.split(R,2);A=D[1];C[A]=[A.strip()for A in D[2].split(E)]if f(D)>2 else[],[];continue
		if A is not R:
			if B=='.endm':A=R
			else:C[A][1].append(B)
			continue
		F.append(B)
	def G(xs):
		B=[]
		for F in xs:
			A=F.split(R,1)
			if A and A[0]in C:
				I,J=C[A[0]];K=[A.strip()for A in A[1].split(E)]if f(A)>1 else[];L=sorted(zip(I,K),key=lambda t:-f(t[0]));H=[]
				for D in J:
					for(M,N)in L:D=D.replace('\\'+M,N)
					H.append(D)
				B.extend(G(H))
			else:B.append(F)
		return B
	return io.StringIO('\n'.join(A if A==''or A[:2]=='//'or A[-1]==':'or A[0]==' 'else' '+A.replace(E,', ')for A in G(F)))