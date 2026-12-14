_A=None;r=tuple;o=next;AH=_A;U=all;T=zip;M=round;N=max;K=float;J=int;I=len;H=sum;C=range;import sys;from fractions import Fraction as F;from itertools import product;from math import isqrt,log2;G=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];S=[[1,0,1,0,1,0],[0,0,-1,0,-1,1],[0,1,-1,0,0,1],[0,0,0,0,-1,0],[0,0,0,0,0,-1],[0,0,0,1,0,0]];G_SC=196608;R_A_MAX=F(364,1);W_A,s=1764,1000;DELTA=F(250,10000);EPS_OR_MAX=F(250,10000);QA_MAX,QB_MAX=F(17,20),F(17,20);O=F(45,100),F(85,100);K_STRIDES=49,52;AW=49;V=1<<48;N_SEC=423;AI=128;SEC_PAD=1+N_SEC*AI;AJ=38;A3=64;Y=1<<27;N_B=1<<16;P=1<<14;q=1<<16;A4=1<<16;A5=1<<57;E8_INNER_SHELLS=64;A6=261,243,228,173,173,173;l=347,323,302,230,230,230;v=r(2*A+1 for A in A6);w=r(2*A+1 for A in l);W=1
for t in v:W*=t
Z=1
for t in w:Z*=t
m=Z;a=1<<52;AK=(1<<37)*8;AL=1<<31;A7=8388608;AM=8*A7;A8=1<<42;y=1<<25;B=8;STAGEB_G_SP=1909;E=50;F_NODE_SP=8316803598542081;E_S2=51;F_NODE_SP_S2=33267214200528652;z=30*(1<<59);A0=56.5;AX,AY,AZ=63.8,62.5,59.5;A=96;X=F(355,113)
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
assert DELTA>=EPS_OR_MAX;j=W_A*G_SC*R_A_MAX**2;assert(1+EPS_OR_MAX)*W_A*G_SC*F(36400,100)**2<=(1+DELTA)*j;R=j/W_A;B2=j/s;E6=c(G)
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
def main():X=AB(O[0]);I=AB(O[1]);Q,L=K_STRIDES;assert X<=1<<Q and I<=1<<L;AQ=1<<Q;AR=1<<L;S=A2(QA_MAX);x=min(QA_MAX,F(1)-O[0]+DELTA);A1=A2(x);n=D(F(N_SC)*F(I));T=J(cnt_b_up(QB_MAX+DELTA))+1;o=Ha_EXACT;assert o<=J(A3*S);b=AN(G);A9=[sqrt_up((QA_MAX+DELTA)*R*b[A][A])for A in C(6)];AA=[sqrt_up((QB_MAX+DELTA)*B2*b[A][A])for A in C(6)];AC=[sqrt_up((F(1)+DELTA)*R*b[A][A])for A in C(6)];AD=[sqrt_up((F(1)+DELTA)*B2*b[A][A])for A in C(6)];p=U(AC[A]<F(A6[A]+1)for A in C(6))and U(AD[A]<F(l[A]+1)for A in C(6))and 8*W<1<<64 and Z<1<<59;r=I<=a and X<=1<<Q and I<=1<<L and T<a and V+I<1<<52;AE=q;AF=1;s=8*(1<<B);t=STAGEB_G_SP*8+(B+1)*s*8+H((1<<B-A)*(8*(1<<A)+B+4)for A in C(B+1))*8+8*N(STAGEB_G_SP,s)*8+24*(1<<B);u=7*(1<<E);AG=F_NODE_SP*8+(E+1)*u*8+H((1<<E-A)*(7*(1<<A)+E+4)for A in C(E+1))*8+8*N(F_NODE_SP,u)*8+24*(1<<E)+N_B*P;e=4*(1<<E_S2);AI=(F_NODE_SP_S2+e)*8+(E_S2+1)*e*8+H((1<<E_S2-A)*(4*(1<<A)+E_S2+4)for A in C(E_S2+1))*8+8*N(F_NODE_SP_S2,e)*8+24*(1<<E_S2)+N_B*P;f=N(AG,AI);g=16*T+y+(1<<30);c=D(F(I)+17*q+(1<<20));h=-(-c.numerator//c.denominator>>AJ)+1;i=8*W+8*m+17*N_SC*A4+A5+8*N_SC+32*T+(1<<14)+AK+AL+A8+(1<<61);AO=F(2)**57 if A0<=57 else AH;aa=1<<38;d=z+AO+1072*S+aa;v=D(n+N_SC*(17*q+(1<<20))+Y*d+N_B*g+i+f+F(2)**64+F(2)**64+F(2)**60);A=lambda x:K(log2(F(x).numerator)-log2(F(x).denominator))+5e-07;AP=[(Q,M(K(O[0]+DELTA),7),M(A(S),4)),(L,M(K(O[1]+DELTA),7),M(A(A1),4))];k=dict(T12_MAX_log2=A(j),corner_h_a=K(E6.h/sqrt_dn(R)),corner_h_b=K(E6.h/sqrt_dn(B2)),CB0_log2=A(X),CB1_log2=A(I),kappa_max=L,Ea_plus_log2=A(o),Eb_plus_log2=A(T),SA1_log2=A(S),SB1_log2=A(S),n_sc_nodes=N_SC,n_list_nodes=Y,n_bcoord_nodes=N_B,max_rows_per_Cs=AF,epoch_buf_bytes=AE,skew_stride_bytes=A4,row_vbase=V,stageb_g_L=B,stageb_g_bytes=t,stageb_cap_bytes=y,bcoord_node_log2=A(g),f_node_L=E,f_node_log2=A(f),levels=AP,score_rows_total_log2=A(n),score_node_log2=A(c),score_node_blocks_log2=A(h),emitter_log2=A(i),peel_stack_1node_log2=A(aa),list_node_log2=A(d),list_pool_cap_log2=A(z),machine_total_log2=A(v),box_ok=p,sink_ok=r,amax=[M(K(A),2)for A in A9],bmax=[M(K(A),2)for A in AA]);w=dict(delta_ge_eps_or=DELTA>=EPS_OR_MAX,box_ok=p,sink_ok=r,shell0_fits_2_49=X<=1<<Q,shell1_fits_2_52=I<=1<<L,stageb_g_fits_ok=t<=y,bcoord_node_lt_2_64=g<1<<64,f_node_lt_2_64=f<1<<64,score_node_lt_2_64=c<F(2)**64,row_block_fits_26_bits=h<1<<26,row_block_fits_29_bits=h<1<<29,max_rec_addr_lt_2_52=V+I<1<<52,max_rec_addr_lt_2_64=V+I<1<<64,a_tab_8b_and_1plane_btab_ok=8*W+8*m<1<<64,dummy_arena_ok=42*T*8<A5,pt_e3_bounds_ok=A7>8384512 and AM<A8,emitter_lt_2_64=i<2**64,list_node_lt_2_64=d<2**64,b1_disjoint_va_ok=(1<<52)+d<2**64,machine_lt_2_100=v<F(2)**100);k['checks']=w;k['ok']=U(w.values());return k
if __name__=='__main__':import json,time as AG;AV=AG.time();i=main();i['seconds']=M(AG.time()-AV,3);print(json.dumps(i,indent=1,default=str));sys.exit(0 if i['ok']else 1)
def ko(p):
	H=',';import io;D={};B=_A;E=[]
	for A in open(p,encoding='ascii').read().split('\n'):
		if A.startswith('.macro K_'):F=A.split(_A,2);B=F[1];D[B]=[A.strip()for A in F[2].split(H)]if len(F)>2 else[],[];continue
		if B is not _A:
			if A=='.endm':B=_A
			else:D[B][1].append(A)
			continue
		C=A.split(_A,1)
		if C and C[0]in D:
			I,J=D[C[0]];K=[A.strip()for A in C[1].split(H)]if len(C)>1 else[]
			for G in J:
				for(L,M)in zip(I,K):G=G.replace('\\'+L,M)
				E.append(G)
		else:E.append(A)
	return io.StringIO('\n'.join(A if A==''or A[:2]=='//'or A[-1]==':'or A[0]==' 'else' '+A.replace(H,', ')for A in E))
_D1_ASM='''//@seg d1_enum\nd1_enum:\n stp x19, x20, [sp, #-16]!\n stp x21, x22, [sp, #-16]!\n stp x23, x24, [sp, #-16]!\n stp x25, x26, [sp, #-16]!\n stp x27, x28, [sp, #-16]!\n stp x29, x30, [sp, #-16]!\n sub sp, sp, #80\n str x3, [sp, #72]\n ldp x4, x5, [x3]\n ldp x6, x7, [x3, #16]\n ldp x8, x9, [x3, #32]\n ldp x10, x11, [x3, #48]\n ldr x12, [x3, #64]\n stp x7, x8, [sp, #56]\n sub x1, x0, x1\n mov x13, #0\n ldr x16, [x2, x0, lsl #3]\n sub x17, xzr, x16\n msub x19, x16, x8, x11\n stp x16, x17, [sp, #0]\n str x19, [sp, #16]\nd1_l4:\n ldp x17, x19, [sp, #8]\n msub x20, x17, x17, x0\n ldr x21, [x2, x20, lsl #3]\n sub x22, xzr, x21\n ldr x7, [sp, #56]\n msub x23, x21, x7, x19\n stp x20, x21, [sp, #24]\n stp x22, x23, [sp, #40]\nd1_l3:\n ldp x20, x21, [sp, #24]\n ldp x22, x23, [sp, #40]\n msub x24, x22, x22, x20\n ldr x25, [x2, x24, lsl #3]\n sub x26, xzr, x25\n msub x27, x25, x6, x23\nd1_l2:\n msub x28, x26, x26, x24\n ldr x29, [x2, x28, lsl #3]\n sub x30, xzr, x29\n msub x3, x29, x5, x27\nd1_l1:\n msub x16, x30, x30, x28\n ldr x17, [x2, x16, lsl #3]\n sub x19, xzr, x17\n msub x20, x17, x4, x3\nd1_l0:\n msub x21, x19, x19, x16\n ldr x22, [x2, x21, lsl #3]\n add x13, x13, #1\n subs x23, x21, x1\n b.lo d1_one\n ldr x21, [x2, x23, lsl #3]\n subs x23, x22, x21\n b.eq d1_n0\n msub x7, x22, x9, x20\n udiv x8, x7, x10\n msub x7, x8, x10, x7\n add x21, x21, #1\n madd x8, x21, x9, x20\n udiv x21, x8, x10\n msub x8, x21, x10, x8\n stp x7, x23, [x12], #16\n stp x8, x23, [x12], #16\n b d1_n0\nd1_one:\n msub x7, x22, x9, x20\n udiv x8, x7, x10\n msub x7, x8, x10, x7\n add x23, x22, x22\n add x23, x23, #1\n stp x7, x23, [x12], #16\nd1_n0:\n add x20, x20, x4\n add x19, x19, #1\n cmp x17, x19\n b.pl d1_l0\n add x3, x3, x5\n add x30, x30, #1\n cmp x29, x30\n b.pl d1_l1\n add x27, x27, x6\n add x26, x26, #1\n cmp x25, x26\n b.pl d1_l2\n ldp x20, x21, [sp, #24]\n ldp x22, x23, [sp, #40]\n ldr x7, [sp, #56]\n add x23, x23, x7\n add x22, x22, #1\n stp x22, x23, [sp, #40]\n cmp x21, x22\n b.pl d1_l3\n ldp x16, x17, [sp, #0]\n ldr x19, [sp, #16]\n ldr x8, [sp, #64]\n add x19, x19, x8\n add x17, x17, #1\n stp x17, x19, [sp, #8]\n cmp x16, x17\n b.pl d1_l4\n ldr x3, [sp, #72]\n str x12, [x3, #64]\n str x13, [x3, #72]\n add sp, sp, #80\n ldp x29, x30, [sp], #16\n ldp x27, x28, [sp], #16\n ldp x25, x26, [sp], #16\n ldp x23, x24, [sp], #16\n ldp x21, x22, [sp], #16\n ldp x19, x20, [sp], #16\n ret\n//@end\n//@seg d1_isqrt\nd1_isqrt:\n mov x3, #0\n mov x4, #0\n mov x5, #1\nd1_isqrt_loop:\n cmp x3, x0\n b.hi d1_isqrt_done\n cmp x3, x5\n b.lo d1_isqrt_store\n add x4, x4, #1\n add x6, x4, x4\n add x6, x6, #1\n add x5, x5, x6\nd1_isqrt_store:\n str x4, [x1, x3, lsl #3]\n add x3, x3, #1\n b d1_isqrt_loop\nd1_isqrt_done:\n ret\n//@end\n//@seg d1_count
d1_count:
cmp x1,x2
b.hs d1_count_ret
d1_count_ch:
ldp x8,x9,[x1],#16
add x0,x3,x8,lsl #4
d1_count_lp:
ldadd x7,x16,[x0]
add x0,x0,x6
cmp x0,x4
sub x16,x0,x5
csel x0,x16,x0,hs
subs x9,x9,#1
b.ne d1_count_lp
cmp x1,x2
b.lo d1_count_ch
d1_count_ret:
ret
//@end
//@seg d1_prefix
d1_prefix:
cbz x2,d1_prefix_ret
mov x5,#64
d1_prefix_lp:
ldr x4,[x1]
stp x3,x3,[x1],#16
add x3,x3,x4,lsl #3
add x3,x3,#63
lsr x3,x3,#6
mul x3,x3,x5
subs x2,x2,#1
b.ne d1_prefix_lp
d1_prefix_ret:
ret
//@end
//@seg d1_fill64
d1_fill64:
cmp x0,x1
b.hs d1_fill64_ret
d1_fill64_lp:
st64b x4,[x0]
add x0,x0,#64
cmp x0,x1
b.lo d1_fill64_lp
d1_fill64_ret:
ret
//@end
//@seg d1_scatter
d1_scatter:
cmp x1,x2
b.hs d1_scatter_ret
d1_scatter_ch:
ldp x8,x9,[x1],#16
add x0,x3,x8,lsl #4
d1_scatter_lp:
ldr x16,[x0,#8]
str x7,[x16],#8
str x16,[x0,#8]
add x7,x7,#1
add x0,x0,x6
cmp x0,x4
sub x17,x0,x5
csel x0,x17,x0,hs
subs x9,x9,#1
b.ne d1_scatter_lp
cmp x1,x2
b.lo d1_scatter_ch
d1_scatter_ret:
mov x0,x7
ret
//@end
//@seg d1_probe_a
d1_probe_a:
cbz x1,d1_probe_ret
stp x19,x20,[sp,#-16]!
stp x21,x22,[sp,#-16]!
stp x23,x24,[sp,#-16]!
stp x25,x26,[sp,#-16]!
stp x27,x28,[sp,#-16]!
mov x19,x0
mov x28,x1
mov x21,#1
ldp x22,x23,[x2]
ldp x24,x25,[x2,#16]
ldp x26,x27,[x2,#32]
mov x12,#702
d1_probe_lp:
ld64b x4,[x19]
mul x13,x10,x12
msub x13,x22,x4,x13
msub x13,x23,x5,x13
msub x13,x24,x6,x13
msub x13,x25,x7,x13
msub x13,x26,x8,x13
msub x13,x27,x9,x13
udiv x14,x13,x10
msub x13,x14,x10,x13
add x14,x11,x13,lsl #4
ldp x20,x15,[x14]
add x19,x19,#64
cmp x20,x15
b.hs d1_probe_next
d1_probe_bkt:
ld64b x4,[x20]
staddb w21,[x4]
staddb w21,[x5]
staddb w21,[x6]
staddb w21,[x7]
staddb w21,[x8]
staddb w21,[x9]
staddb w21,[x10]
staddb w21,[x11]
add x20,x20,#64
cmp x20,x15
b.lo d1_probe_bkt
d1_probe_next:
subs x28,x28,#1
b.ne d1_probe_lp
ldp x27,x28,[sp],#16
ldp x25,x26,[sp],#16
ldp x23,x24,[sp],#16
ldp x21,x22,[sp],#16
ldp x19,x20,[sp],#16
d1_probe_ret:
ret
//@end
'''
def _encode_d1_armv8(txt):
	ab=[];lb={}
	for rw in txt.splitlines():
		s=rw.split('//',1)[0].strip()
		if not s or s.startswith('//@'):continue
		if s.endswith(':'):lb[s[:-1]]=len(ab)
		else:ab.append(s)
	def rg(r,sp=0,zr=0,w=0):
		assert r not in('x18','w18')
		if r=='sp':assert sp;return 31
		if r=='xzr':assert zr;return 31
		assert(r[0]=='x'or(w and r[0]=='w'))and r[1:].isdigit();n=int(r[1:]);assert 0<=n<=30;return n
	for pc,s in enumerate(ab):
		u,*rs=s.split(None,1);h=[x.strip()for x in rs[0].split(',')]if rs else[]
		if u in('stp','ldp'):
			r1,r2=rg(h[0]),rg(h[1]);mm=','.join(h[2:])
			if u=='ldp':assert r1!=r2
			if mm.endswith(']!'):b,o=mm[1:-2].split(',');rn=rg(b.strip(),1);of=int(o.strip()[1:]);assert of%8==0 and-512<=of<=504 and(u!='ldp'or rn not in(r1,r2))
			elif'],'in mm:b,o=mm.split('],');rn=rg(b[1:].strip(),1);of=int(o.strip()[1:]);assert of%8==0 and-512<=of<=504 and rn not in(r1,r2)
			else:ps=[p.strip()for p in mm[1:-1].split(',')];rn=rg(ps[0],1);of=int(ps[1][1:])if len(ps)>1 else 0;assert of%8==0 and-512<=of<=504
		elif u in('ldr','str'):
			rt=rg(h[0]);mm=','.join(h[1:])
			if'],'in mm:b,o=mm.split('],');rn=rg(b[1:].strip(),1);of=int(o.strip()[1:]);assert-256<=of<=255 and rn!=rt
			elif'lsl #3'in mm:p0,p1,p2=[p.strip()for p in mm[1:-1].split(',')];assert p2=='lsl #3';rg(p0,1);rg(p1)
			else:ps=[p.strip()for p in mm[1:-1].split(',')];rg(ps[0],1);of=int(ps[1][1:])if len(ps)>1 else 0;assert of>=0 and of%8==0 and of//8<4096
		elif u=='ldadd':rg(h[0]);rg(h[1],0,1);rg(h[2][1:-1],1)
		elif u=='staddb':rg(h[0],0,0,1);rg(h[1][1:-1],1)
		elif u in('ld64b','st64b'):rt=rg(h[0]);rn=rg(h[1][1:-1],1);assert rt%2==0 and 0<=rt<=22 and rn not in range(rt,rt+8)and 18 not in range(rt,rt+8)
		elif u=='mov':
			rg(h[0])
			if h[1].startswith('#'):assert 0<=int(h[1][1:])<65536
			else:rg(h[1])
		elif u=='lsr':rg(h[0]);rg(h[1]);assert 0<=int(h[2][1:])<64
		elif u=='mul':rg(h[0]);rg(h[1]);rg(h[2])
		elif u in('add','sub','subs'):
			ss=u=='subs';rg(h[0],not ss);rg(h[1],len(h)==3 and h[2].startswith('#')and not ss,1)
			if h[2].startswith('#'):assert 0<=int(h[2][1:])<4096
			else:
				rg(h[2])
				if len(h)==4:assert h[3].startswith('lsl #')and 0<=int(h[3].split('#')[1])<=4
		elif u=='cmp':
			rg(h[0],1)
			if h[1].startswith('#'):assert 0<=int(h[1][1:])<4096
			else:rg(h[1])
		elif u=='csel':rg(h[0]);rg(h[1]);rg(h[2]);assert h[3]in('eq','ne','hs','lo','pl','hi','ls')
		elif u in('msub','madd'):rg(h[0]);rg(h[1]);rg(h[2]);rg(h[3])
		elif u=='udiv':rg(h[0]);rg(h[1]);rg(h[2])
		elif u in('cbz','cbnz'):rg(h[0]);assert-(1<<18)<=lb[h[1]]-pc<1<<18
		elif u=='b':assert-(1<<25)<=lb[h[0]]-pc<1<<25
		elif u.startswith('b.'):assert u[2:]in('eq','ne','hs','lo','pl','hi','ls')and-(1<<18)<=lb[h[0]]-pc<1<<18
		elif u=='ret':assert not h
		else:raise AssertionError(s)
	return len(ab)
def verify_d1_concrete(ND,fast=False):
	import os,tempfile;MD='arm64-emulation-fast'if fast else'arm64-emulation';av=(1<<64)-1
	try:
		ni=_encode_d1_armv8(_D1_ASM);import v25_verify as Z;fd,pt=tempfile.mkstemp(prefix='d1_',suffix='.s')
		try:
			with os.fdopen(fd,'w',encoding='ascii')as f:f.write(_D1_ASM)
			pr,lb,_=Z.y(pt,'d1_')
		finally:
			try:os.unlink(pt)
			except OSError:pass
		P=Z.q(pr,lb);bd=[x for x in P if x[0]=='other'];nd={'d1_enum','d1_one','d1_isqrt','d1_isqrt_done','d1_count','d1_prefix','d1_fill64','d1_scatter','d1_probe_a'}
		if bd or not nd<=set(lb):return dict(ok=False,mode=MD,bad_ops=bd,missing_labels=sorted(nd-set(lb)))
		SQ,u,OU,am,a1,a2,XA,VB,DM,SP=1<<20,2<<20,3<<20,4<<20,5<<20,6<<20,7<<20,8<<20,9<<20,10<<20;ah=0x7FFF0000
		def _call(lbl,rg_,mm_,bm_):
			Em=Z.W(P,mm_,bm_);sv={r_:0x55aa0000+r_ for r_ in range(19,30)}
			for r_,v_ in sv.items():Em.x[r_]=v_
			for k_,v_ in rg_.items():Em.x[k_]=v_&av
			Em.x[30],Em.x[31]=ah,SP;tr={};Em.run(lb[lbl],{ah//4},{},tr)
			if Em.x[31]!=SP or Em.x[30]!=ah or any(Em.x[r_]!=v_ for r_,v_ in sv.items()):raise AssertionError(f'AAPCS64 violation in {lbl}')
			return Em,sum(tr.values())
		bl=[]
		for a in((0,1,2,3,4,9,16,35,58,80,104,117)if fast else range(118)):
			D_={SQ+8*n:0 for n in range(a+1)};_,ir=_call('d1_isqrt',{0:a,1:SQ},D_,{});fm=13+7*a+4*isqrt(a)
			if[D_[SQ+8*n]for n in range(a+1)]!=[isqrt(n)for n in range(a+1)]or ir!=fm or ir>8*(a+1)+64:return dict(ok=False,mode=MD,builder_failure_A=a,builder_ir=ir)
			bl.append(ir)
		pm=(1<<40)-87;cf=[pm-19,pm-101,12345678901,pm-3,77777777777,pm-1];rn=[]
		for eh,ep in(((0,-1),(4,-1),(4,2),(9,4))if fast else((0,-1),(1,-1),(4,-1),(9,-1),(16,-1),(4,0),(4,2),(9,4),(16,9),(16,12))):
			rm=isqrt(eh);rp=[];rl=0
			for v in product(range(-rm,rm+1),repeat=5):
				s5=sum(x*x for x in v)
				if s5<=eh:
					rl+=1
					for x5 in range(-rm,rm+1):
						if ep<s5+x5*x5<=eh:rp.append((v[4]*cf[0]+v[3]*cf[1]+v[2]*cf[2]+v[1]*cf[3]+v[0]*cf[4]+x5*cf[5])%pm)
			rp.sort();D_={SQ+8*n:isqrt(n)for n in range(eh+1)}|{u+8*i:cf[i]for i in range(6)}|{u+48:pm,u+56:702*pm,u+64:OU,u+72:0};_,ir=_call('d1_enum',{0:eh,1:ep&av,2:SQ,3:u},D_,{});oe,gl=D_[u+64],D_[u+72];gc=(oe-OU)//16;gp=sum(D_[OU+16*ci+8]for ci in range(gc))
			aB=sorted(((D_[OU+16*ci]+st*cf[5])%pm)for ci in range(gc)for st in range(D_[OU+16*ci+8]))
			ub=33+17*ND[1][rm]+15*ND[2][rm]+8*ND[3][rm]+8*ND[4][rm]+23*gl
			if gl!=rl or gp!=len(rp)or aB!=rp or ir>ub:return dict(ok=False,mode=MD,case=(eh,ep,ir,ub))
			rn.append(dict(e_hi=eh,e_prev=ep,leaves=gl,chords=gc,points=gp,executed_ir=ir,bound_ir=ub))
		fd,pt=tempfile.mkstemp(prefix='d1m_',suffix='.s')
		try:
			with os.fdopen(fd,'w',encoding='ascii')as f:f.write(_D1_ASM.replace('add x21, x21, #1','add x21, x21, #2',1))
			a6,aH,_=Z.y(pt,'d1_')
		finally:
			try:os.unlink(pt)
			except OSError:pass
		Pm=Z.q(a6,aH);Dm={SQ+8*n:isqrt(n)for n in range(10)}|{u+8*i:cf[i]for i in range(6)}|{u+48:pm,u+56:702*pm,u+64:OU};Em=Z.W(Pm,Dm,{});Em.x[0],Em.x[1],Em.x[2],Em.x[3],Em.x[30],Em.x[31]=9,4,SQ,u,ah,SP;Em.run(aH['d1_enum'],{ah//4},{},{})
		mp=sorted((Dm[OU+16*ci]+st*cf[5])%pm for ci in range((Dm[u+64]-OU)//16)for st in range(Dm[OU+16*ci+8]));aZ=sorted((v[4]*cf[0]+v[3]*cf[1]+v[2]*cf[2]+v[1]*cf[3]+v[0]*cf[4]+v[5]*cf[5])%pm for v in product(range(-3,4),repeat=6)if 4<sum(x*x for x in v)<=9);ad=mp!=aZ
		Rt,At,aF=(1,2,[1,2])if fast else(2,4,[1,2,4]);aw=[(13,(1,3,5,7,11,2),(4,6,8,10,12,9)),(17,(2,5,7,11,13,15),(3,6,9,12,14,16))];mm={SQ+8*n:isqrt(n)for n in range(At+1)};bm={DM:0};hc,bc,bo=a1,a2,None
		h=True
		for pi,(p_,cA,cB)in enumerate(aw):
			hp=hc;hc+=16*p_
			for u_ in range(p_):mm[hp+16*u_]=mm[hp+16*u_+8]=0
			for i_ in range(6):mm[u+8*i_]=cB[i_]
			mm[u+48],mm[u+56],mm[u+64],mm[u+72]=p_,702*p_,OU,0;_call('d1_enum',{0:At,1:-1,2:SQ,3:u},mm,bm);oe=mm[u+64];aM=(oe-OU)//16;a7=sum(mm[OU+16*k_+8]for k_ in range(aM))
			_,ic=_call('d1_count',{1:OU,2:oe,3:hp,4:hp+16*p_,5:16*p_,6:16*cB[5],7:1},mm,bm);h&=ic==3+4*aM+7*a7
			aB,ip=_call('d1_prefix',{1:hp,2:p_,3:bc},mm,bm);be=aB.x[3];h&=ip<=16*p_ and be&63==0
			_,a_=_call('d1_fill64',{0:bc,1:be,4:DM,5:DM,6:DM,7:DM,8:DM,9:DM,10:DM,11:DM},mm,bm);h&=a_<=3+4*((be-bc)//64)
			vp,pv,od=VB,-1,[]
			for ej in aF:
				for i_ in range(6):mm[u+8*i_]=cB[i_]
				mm[u+48],mm[u+56],mm[u+64],mm[u+72]=p_,702*p_,OU,0;_call('d1_enum',{0:ej,1:pv,2:SQ,3:u},mm,bm);oe=mm[u+64];aO=(oe-OU)//16;bf=sum(mm[OU+16*k_+8]for k_ in range(aO))
				bi,bj=_call('d1_scatter',{1:OU,2:oe,3:hp,4:hp+16*p_,5:16*p_,6:16*cB[5],7:vp},mm,bm);vp=bi.x[0];h&=bj==4+4*aO+10*bf
				if pi==0:
					aQ=isqrt(ej)
					for v in product(range(-aQ,aQ+1),repeat=5):
						s5=sum(x*x for x in v)
						if s5<=ej:
							hh=isqrt(ej-s5)
							if ej-s5>=ej-pv and pv>=0:
								hl=isqrt(pv-s5)
								for x5 in list(range(-hh,-hl))+list(range(hl+1,hh+1)):od.append((v[4],v[3],v[2],v[1],v[0],x5))
							else:
								for x5 in range(-hh,hh+1):od.append((v[4],v[3],v[2],v[1],v[0],x5))
				pv=ej
			if pi==0:bo=od
			h&=vp-VB==len(bo)
			for k_ in range(6):mm[am+64*pi+8*k_]=cA[k_]
			mm[am+64*pi+48],mm[am+64*pi+56]=p_,hp;bc=be
		pv=-1;ax=ay=0;ai=lambda v:next((c>0 for c in v if c),False)
		for ej in aF:
			n6=sum(1 for xb in bo if sum(c*c for c in xb)<=ej);bg,bh=At-ej,At-pv-1
			for xa in product(range(-Rt,Rt+1),repeat=6):
				aP=sum(c*c for c in xa);aj=ej==At and aP==0
				if not((ai(xa)and bg<=aP<=bh)or aj):continue
				for ib in range(n6):bm[VB+ib]=0
				bm[DM]=0
				for k_ in range(6):mm[XA+8*k_]=xa[k_]&av
				_,bH=_call('d1_probe_a',{0:am,1:len(aw),2:XA},mm,bm)
				if aj:
					for ib in range(n6):
						if not ai(bo[ib]):bm[VB+ib]=0
				for ib in range(n6):
					xb=bo[ib]
					if aj and not ai(xb):
						if bm[VB+ib]!=0:return dict(ok=False,mode=MD,origin_leak=xb)
						continue
					ex=sum(1 for p_,cA,cB in aw if sum(xa[k_]*cA[k_]+xb[k_]*cB[k_]for k_ in range(6))%p_==0)
					if bm[VB+ib]!=ex:return dict(ok=False,mode=MD,mismatch=(xa,xb,bm[VB+ib],ex))
					ax+=1;ay+=ex
			pv=ej
		return dict(ok=bool(ad and h and ni==219 and ax>(400 if fast else 8000)and ay>(50 if fast else 1100)),mode=MD,armv8_encoded_insns=ni,program_ops=len(P),builder_cases=len(bl),builder_max_ir=max(bl),builder_formula='13+7A+4sqrt(A)',runs=rn,negative_control_caught=ad,e2e_2pass_aapcs64_ok=h,e2e_halfball_pairs_verified=ax,e2e_prime_hits_verified=ay,b_count_pt_ir=7.,b_fill_pt_ir=.5,b_scatter_pt_ir=10.,a_probe_pair_ir=29.)
	except Exception as e:return dict(ok=False,mode=MD,error=type(e).__name__+': '+str(e))
