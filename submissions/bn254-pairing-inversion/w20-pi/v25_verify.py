AA=float;A6='runs';AF='lat_apply';AG='emit_fl_s1';AJ='/kernels_v32.s';AK='emit8_apply';AM='e9_spill_push';A4='e8_sync_ret';A5='e8_apply_end';q='e9_owner_drain';D=range;F=tuple;I=bool;AD=any;AX='emit9_last';AN='emit9_step1';Ab='ldp_sp_post';Ac='add_sp_sp';AI='sub_sp';Ad='mrs_nzcv';Ae='str_lsl3';Af='ldur_neg';AP='.Lfl_s1';AO='.Lcont_last';AQ='b .Ltop_2';_c='.Lfl_last';AS='.Lcont_s1';AR='b.pl .Lk0_top';AU='.Lk0_top';AT='.Ltop_2';A7='.Ledf_dummy';A3='cbnz';y='emit_direct_flush';Aa='switches';AY='str_off';AZ='and_dec';Q='subs_imm';A1='rows';A8='b1_row';u='str_post';s='ldr_reg';r='ldr_post';m='stp_post';f='ldp';e='ldp_post';d='L';A9='b1_line';A0='entries';z='pages';b='bcc';Z='tbz';AB='adr';AC='and_imm';P='cmp_imm';x='add_imm';T=abs;AV=sorted;AE=AP;V='subs_reg';p='add_imm12';AH=AA;j='ok';w=':';v=zip;t=F;n=pow;l=dict;A2=all;k=set;i=I;h=list;g=str;Y=.0;X=max;c=enumerate;U=True;S=ValueError;R=int;N=False;J=1.;o=round;G=None;E=sum;C=len;A=D;import stor_bound as AL,math as B6,random,re;from bisect import bisect_left;from pathlib import Path;from math import log,log2,sqrt,ceil,exp;import model_bn254_v6 as M,v20_lat_b2 as L,descent_bn254_v6 as DESC;AW=(1<<64)-1
B_=re.compile;B='x(\\d+)';H='#(\\d+)'
def O(p,x):return AL._s(p,pfx=x)
def C0(path):return O(path,'b1_')
a=AL._c
def W(P,m8,m16):return AL.Em(P,m8,m16,4,0)
def JF():
	W=M.load_data()['pool_quad']
	if M.Ik is G:M._b([1,0,0,0,0,0],[0,1,0,0,0,0])
	K=M.Ik
	def D(u,v):return[E(u[B]*v[C]*K[B][C][D]for B in A(6)for C in A(6))for D in A(6)]
	def F(v):return[[E(v[A]*K[A][B][C]for A in A(6))for C in A(6)]for B in A(6)]
	def L(rows):
		B=[A[:]for A in rows];I=1;E=0
		for F in A(6):
			while U:
				G=[A for A in A(E,C(B))if B[A][F]!=0]
				if C(G)==1:
					D=G[0]
					if D!=E:B[E],B[D]=B[D],B[E]
					if B[E][F]<0:B[E]=[-A for A in B[E]]
					I*=B[E][F];E+=1;break
				D=min(G,key=lambda i:T(B[i][F]))
				if B[D][F]<0:B[D]=[-A for A in B[D]]
				K=B[D][F];L=B[D]
				for H in G:
					if H==D:continue
					M=B[H][F]//K;N=B[H]
					for J in A(F,6):N[J]-=M*L[J]
		return I
	N=[-1,-1,-1,-1,1,-1];assert[E(N[A]*M._w[A][B]for A in A(6))//3 for B in A(6)]==M._l;O=U;X=[]
	for(Y,H,I)in W['nonprim_witnesses']:
		B=L(F(H)+F(I));P=D(H,H);Z=D(I,I);a=D(N,P);Q=T(L(F([Z[A]+(M._g+1)*a[A]+2*P[A]for A in A(6)])));R=Q%(B*B)==0;b=Q//(B*B)if R else 0;S=0;J=b
		while J>0 and J&1==0:S+=1;J>>=1
		V=B==Y and R and S in(0,3,6);O&=V;X.append(l(N_I=B,ok=V))
	return l(ok=O)
def verify_dist_handoff(d):
	p=Path(d)/'kernels_w11_dmr.s';txt=p.read_text(encoding='ascii')
	sb=AL.main(w10_e8=True,w10_cof=True,w11_dmr=True,w13_polx=True,w14_hires=True,w14_wrap=True,w15_2z=True,w17_16t=True,w17_sz4d=True,w18_g10=True,w19_g14=True,w19_polx2b=True,w20_pp3i=True)
	m=re.search(r'(?:SYM_DECL\s+w15_e8_owner_drain|w15_e8_owner_drain:)(.*?)(?:\.size w15_e8_owner_drain|SYM_END\s+w15_e8_owner_drain)',txt,re.S)
	drain_ok=bool(m and('ld64b'in m.group(1)or'LD64'in m.group(1))and'staddb'in m.group(1)and not re.search(r'\b[xw]18\b',m.group(1)))
	ok=bool(sb['ok']and sb['emitter_log2']<64. and sb['list_node_log2']<64. and sb['f_node_log2']<64. and sb['machine_total_log2']<100. and drain_ok)
	return dict(ok=ok,emitter_log2=round(sb['emitter_log2'],4),list_node_log2=round(sb['list_node_log2'],4),f_node_log2=round(sb['f_node_log2'],4),machine_total_log2=round(sb['machine_total_log2'],4),drain_asm_ok=drain_ok)
