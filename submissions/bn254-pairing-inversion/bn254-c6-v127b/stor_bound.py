_A=None;r=tuple;o=next;AH=_A;U=all;T=zip;M=round;N=max;K=float;J=int;I=len;H=sum;C=range;import sys;from fractions import Fraction as F;from itertools import product;from math import isqrt,log2;G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];S=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]];G_SC=196608;R_A_MAX=F(410,1);W_A,s=1764,1000;DELTA=F(150,10000);EPS_OR_MAX=F(150,10000);QA_MAX,QB_MAX=F(17,20),F(17,20);O=F(45,100),F(85,100);K_STRIDES=49,52;AW=49;V=1<<48;N_SEC=423;AI=128;SEC_PAD=1+N_SEC*AI;AJ=38;A3=64;Y=1<<27;N_B=1<<16;P=1<<14;q=1<<16;A4=1<<16;A5=6<<57;E8_INNER_SHELLS=64;A6=391,364,341,260,260,260;l=520,484,452,345,345,345;v=r(2*A+1 for A in A6);w=r(2*A+1 for A in l);W=1
for t in v:W*=t
Z=1
for t in w:Z*=t
m=Z;a=1<<52;AK=(1<<37)*8;AL=1<<31;A7=8388608;AM=8*A7;A8=1<<42;y=1<<25;B=8;STAGEB_G_SP=1909;E=51;F_NODE_SP=0x76305aeadc3794;z=30*(1<<59);A0=56.5;AX,AY,AZ=63.8,62.5,59.5;A=96;X=F(355,113)
def D(q):q=F(q);return F(-((-q.numerator<<A)//q.denominator),1<<A)
def dn(q):q=F(q);return F((q.numerator<<A)//q.denominator,1<<A)
def sqrt_up(q):q=F(q);assert q>=0;C=(q.numerator<<2*A)//q.denominator+1;B=isqrt(C);B+=B*B<C;return F(B,1<<A)
def sqrt_dn(q):q=F(q);return F(isqrt((q.numerator<<2*A)//q.denominator),1<<A)
def det(M):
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
	def __init__(A,M):A.n=I(M);A.h=sqrt_up(x(M));A.isd=D(1/sqrt_dn(det(M)))
	def vol(A,R2,pad=True):B=sqrt_up(R2)+(A.h if pad else 0);return D(b[A.n]*B**A.n*A.isd)
assert mm(L(S),mm(G,S))==G,'G not S-invariant';AO=mm(S,S);assert mm(S,AO)==[[J(A==B)for B in C(6)]for A in C(6)]
for Q in([1,2,3,4,5,6],[0,0,0,7,-2,5]):d=Q[3],-Q[4],Q[5];f=[H(S[B][A]*Q[A]for A in C(6))for B in C(6)];assert(f[3],-f[4],f[5])==(d[1],d[2],d[0])
assert DELTA>=EPS_OR_MAX;j=W_A*G_SC*R_A_MAX**2;assert(1+EPS_OR_MAX)*W_A*G_SC*F(41000,100)**2<=(1+DELTA)*j;R=j/W_A;B2=j/s;E6=c(G)
def e(i):return[J(i==A)for A in C(6)]
def add(*A):return[H(A)for A in T(*A)]
def neg(v):return[-A for A in v]
A9={'s_x=0':([0,0,0,1,-1,1],[e(0),e(1),e(2),add(e(3),e(4)),add(e(4),e(5))]),'x0=x1':([0,0,0,1,1,0],[e(0),e(1),e(2),add(e(3),neg(e(4))),e(5)]),'x1=x2':([0,0,0,0,1,1],[e(0),e(1),e(2),e(3),add(e(4),neg(e(5)))]),'x2=x0':([0,0,0,1,0,-1],[e(0),e(1),e(2),add(e(3),e(5)),e(4)])};n=[]
for(AP,(A1,g))in A9.items():assert U(H(A*B for(A,B)in T(A1,A))==0 for A in g);AQ=o(e(A)for A in C(6)if abs(H(A*B for(A,B)in T(A1,e(A))))==1);assert abs(det(L(g+[AQ])))==1;p=L(g);n.append(c(mm(L(p),mm(G,p))))
AR=c([A[:3]for A in G[:3]]);AS=c([A[1:]for A in G[1:]])
def AA(s):A=s*R;return D((E6.vol(A)+H(B.vol(A)for B in n)+AR.vol(A))/6)
def cnt_b_up(s):A=s*B2;return D((E6.vol(A)+AS.vol(A)+2)/2)
def AB(u):return J(cnt_b_up(min(u,QB_MAX)+DELTA))+1+SEC_PAD
k=[[F(G[A][B])-F(G[A][0]*G[0][B],G[0][0])for B in C(1,6)]for A in C(1,6)];Aa=D(1/sqrt_dn(det(k)));AT=c(k);AC=[]
for(AP,(A1,g))in A9.items():AD=[A[1:]for A in g if A[0]==0];assert I(AD)==4;AF=L(AD);AC.append(c(mm(L(AF),mm(k,AF))))
AU=c([A[:2]for A in k[:2]])
def A2(s):A=s*R;B=D((AT.vol(A)+H(B.vol(A)for B in AC)+AU.vol(A))/6);return D(AA(s)/A3+B)
def SB(s):return A2(s)
Ha_EXACT=J(AA(QA_MAX+DELTA))+1;N_SC=1+Ha_EXACT
def main():X=AB(O[0]);I=AB(O[1]);Q,L=K_STRIDES;assert X<=1<<Q and I<=1<<L;AI=1<<Q;AO=1<<L;S=A2(QA_MAX);w=min(QA_MAX,F(1)-O[0]+DELTA);x=A2(w);k=D(F(N_SC)*F(I));T=J(cnt_b_up(QB_MAX+DELTA))+1;n=Ha_EXACT;assert n<=J(A3*S);b=AN(G);A1=[sqrt_up((QA_MAX+DELTA)*R*b[A][A])for A in C(6)];A9=[sqrt_up((QB_MAX+DELTA)*B2*b[A][A])for A in C(6)];AA=[sqrt_up((F(1)+DELTA)*R*b[A][A])for A in C(6)];AC=[sqrt_up((F(1)+DELTA)*B2*b[A][A])for A in C(6)];o=U(AA[A]<F(A6[A]+1)for A in C(6))and U(AC[A]<F(l[A]+1)for A in C(6))and 8*W<1<<64 and Z<1<<59;p=I<=a and X<=1<<Q and I<=1<<L and T<a and V+I<1<<52;AD=q;AE=1;r=8*(1<<B);s=STAGEB_G_SP*8+(B+1)*r*8+H((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(STAGEB_G_SP,r)*8+24*(1<<B);t=7*(1<<E);e=F_NODE_SP*8+(E+1)*t*8+H((1<<E-A)*(7*(1<<A)+E+4)for A in C(E+1))*8+8*N(F_NODE_SP,t)*8+24*(1<<E)+N_B*P;f=16*T+y+(1<<30);c=D(F(I)+8*q+(1<<20));g=-(-c.numerator//c.denominator>>AJ)+1;h=8*W+8*m+8*N_SC*A4+A5+8*N_SC+32*T+(1<<14)+AK+AL+A8+(1<<60)+(1<<16);AF=F(2)**57 if A0<=57 else AH;d=z+AF+1072*S;u=D(k+N_SC*(8*q+(1<<20))+Y*d+N_B*f+h+e+F(2)**64+F(2)**64+F(2)**60);A=lambda x:K(log2(F(x).numerator)-log2(F(x).denominator))+5e-07;AG=[(Q,M(K(O[0]+DELTA),7),M(A(S),4)),(L,M(K(O[1]+DELTA),7),M(A(x),4))];i=dict(T12_MAX_log2=A(j),corner_h_a=K(E6.h/sqrt_dn(R)),corner_h_b=K(E6.h/sqrt_dn(B2)),CB0_log2=A(X),CB1_log2=A(I),kappa_max=L,Ea_plus_log2=A(n),Eb_plus_log2=A(T),SA1_log2=A(S),SB1_log2=A(S),n_sc_nodes=N_SC,n_list_nodes=Y,n_bcoord_nodes=N_B,max_rows_per_Cs=AE,epoch_buf_bytes=AD,skew_stride_bytes=A4,row_vbase=V,stageb_g_L=B,stageb_g_bytes=s,stageb_cap_bytes=y,bcoord_node_log2=A(f),f_node_L=E,f_node_log2=A(e),levels=AG,score_rows_total_log2=A(k),score_node_log2=A(c),score_node_blocks_log2=A(g),emitter_log2=A(h),list_node_log2=A(d),list_pool_cap_log2=A(z),machine_total_log2=A(u),box_ok=o,sink_ok=p,amax=[M(K(A),2)for A in A1],bmax=[M(K(A),2)for A in A9]);v=dict(delta_ge_eps_or=DELTA>=EPS_OR_MAX,box_ok=o,sink_ok=p,shell0_fits_2_49=X<=1<<Q,shell1_fits_2_52=I<=1<<L,stageb_g_fits_ok=s<=y,bcoord_node_lt_2_64=f<1<<64,f_node_lt_2_64=e<1<<64,score_node_lt_2_64=c<F(2)**64,row_block_fits_26_bits=g<1<<26,row_block_fits_29_bits=g<1<<29,max_rec_addr_lt_2_52=V+I<1<<52,max_rec_addr_lt_2_64=V+I<1<<64,a_tab_8b_and_1plane_btab_ok=8*W+8*m<1<<64,dummy_arena_ok=42*T*8<A5,pt_e3_bounds_ok=A7>8384512 and AM<A8,emitter_lt_2_64=h<2**64,list_node_lt_2_64=d<2**64,b1_disjoint_va_ok=(1<<52)+d<2**64,machine_lt_2_100=u<F(2)**100);i['checks']=v;i['ok']=U(v.values());return i
if __name__=='__main__':import json,time as AG;AV=AG.time();i=main();i['seconds']=M(AG.time()-AV,3);print(json.dumps(i,indent=1,default=str));sys.exit(0 if i['ok']else 1)
def ko(p):
	E=',';import io;C={};A=_A;F=[]
	def G(out,A):
		B=A.split(_A,1)
		if B and B[0]in C:
			F,H=C[B[0]];I=[A.strip()for A in B[1].split(E)]if len(B)>1 else[]
			for D in H:
				for(J,K)in zip(F,I):D=D.replace('\\'+J,K)
				G(out,D)
		else:out.append(A)
	for B in open(p,encoding='ascii').read().split('\n'):
		if B.startswith('.macro K_'):D=B.split(_A,2);A=D[1];C[A]=[A.strip()for A in D[2].split(E)]if len(D)>2 else[],[];continue
		if A is not _A:
			if B=='.endm':A=_A
			else:C[A][1].append(B)
			continue
		G(F,B)
	return io.StringIO('\n'.join(A if A==''or A[:2]=='//'or A[-1]==':'or A[0]==' 'else' '+A.replace(E,', ')for A in F))
def verify_descbk_constants(DC,M,path,bare):
	n='OMEGA_BITS';m='FIX_LLL';l='IDEAL';k='PAIR_SETUP';j='ZERO';i='SCAN';h='SIEVE_HIT';g='univ_boot_wc_ir_int';f='univ_pair_setup_p59_ir_int';H=bare;A=DC;import re,math as L;o=re.compile(r"^\s+[a-z][a-z0-9.]*\b");C={};I=_A;J=1
	for T in ko(path):
		N=T.strip()
		if N.startswith('//@seg'):I=N.split()[1];C.setdefault(I,0);J=1;continue
		if N.startswith('//@end'):I=_A;J=1;continue
		D=T.split('//',1)[0].rstrip()
		if I is _A or not D.strip()or D.endswith(':'):continue
		if D.strip().startswith('.rept'):J=int(D.strip().split()[1]);continue
		if D.strip().startswith('.endr'):J=1;continue
		if D.strip().startswith('.'):continue
		if o.match(D):C[I]+=J
	O,P=C.get('desc_zero16',-1),C.get('desc_scan8_u8',-1);U=C.get('desc_fp_leaf4',-1);V=C.get('desc_fp_apply8',-1);Q=C.get('desc_fp_line',-1);R=C.get('desc_fp_node',-1);W=O>0 and P>0 and O/1024.<=A.ZERO and P/256.<=A.SCAN;X=U>0 and V>0 and Q>0 and R>0 and 8.25<=A.SIEVE_HIT and R<=20 and Q<=30;Y=max(float(A[1])for A in M.load_data()['descent']['plan59']);Z=6.*Y*45.*A.mul_L(max(4,L.ceil(Y/64.)));a=Z<A.IDEAL;b=H[f]+20000<=A.PAIR_SETUP and all(H['univ_pair_setup_by_nb'][B]+20000<=A.PAIR_SETUP_BY_LB[B]for B in A.PAIR_SETUP_BY_LB);c=H[g]<=A.FIX_LLL;K=1<<min(A.OMEGA_BITS,24);F=bytearray([1])*(K+1);F[0]=F[1]=0
	for E in range(2,L.isqrt(K)+1):
		if F[E]:F[E*E::E]=bytes(len(range(E*E,K+1,E)))
	G=K+1
	while any(G%A==0 for A in range(2,L.isqrt(G)+1)):G+=1
	def p(nb):
		A=0;B=G
		while B<1<<nb:B*=G;A+=1
		return A
	S=dict(A.Al);d=A.OMEGA_BITS<=24 and sum(F)<=A.BL and len(S)>=40 and all(B>=p(A[1])for(A,B)in S.items());B=A.DESCBK_TYPED;e=A.p==(A.SIEVE_HIT!=B[h])and A.r==(A.SCAN!=B[i]and A.ZERO!=B[j])and A.AN==(A.PAIR_SETUP!=B[k])and A.s==(A.IDEAL!=B[l])and A.v==(A.FIX_LLL!=B[m])and A.w==(A.OMEGA_BITS!=B[n]);return dict(ok=bool(W and X and a and b and c and d and e),switches_on=dict(HIT=A.p,SCANZERO=A.r,PAIR=A.AN,IDEAL=A.s,FIXB=A.v,OMEGA=A.w),switches_match_constants=e,scan_zero=dict(ok=bool(W),scan=A.SCAN,scan_typed=B[i],counted_scan_ops_per_256_cells=P,zero=A.ZERO,zero_typed=B[j],counted_zero_ops_per_1024_cells=O),sieve_hit=dict(ok=bool(X),used=A.SIEVE_HIT,typed=B[h],desc_fp_leaf4_ops=U,desc_fp_apply8_ops=V,desc_fp_line_ops=Q,desc_fp_node_ops=R,leaf_emit_flush_apply_ir=8.25,zero_pt_transfer=True),ideal=dict(ok=bool(a),used=A.IDEAL,typed=B[l],worst_case=Z),pair_setup=dict(ok=bool(b),used=A.PAIR_SETUP,typed=B[k],proved_bareiss_ir=H[f],gs_q32_setup_ir=20000),boot_lll=dict(ok=bool(c),used=A.FIX_LLL,typed=B[m],proved_ir=H[g]),omega=dict(ok=bool(d),bits=A.OMEGA_BITS,typed_bits=B[n],primes_up_to_2_bits=sum(F),tdiv_primes_charged=A.BL,smallest_prime_entering_ecm=G,ecm_targets_checked=len(S)))