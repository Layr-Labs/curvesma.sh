j=min
AB=b'\x00\x00'
d='seed0'
c='s16'
b='little'
a='boot_s16.b85'
A0=bytearray
U='n'
V=False
n=set
X=dict
N=zip
T=enumerate
H='rec'
O=None
L=int
K=list
I=abs
G=.0
F=1.
E=max
D=round
C=len
B=sum
A=range
import base64 as e,json,lzma,math as J,random
from math import log2
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
f=20261123
W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
R={}
def ctx(u=O,full=V):
	C=full;u=M.U_BN254 if u is O else u
	if u in R and not C:return R[u]
	A=36*u**4+36*u**3+24*u**2+6*u+1;E=36*u**4+36*u**3+18*u**2+6*u+1;B,H=M._pmul_h,M._pinv_h;U=M.W_COEFFS;J=H([-((u+1)*C+(2 if B==0 else 0))%A for(B,C)in T(U)],A)
	def F(x,y):return[(B+C)%A for(B,C)in N(B(x[0],y[0],A),B(B(x[1],y[1],A),J,A))],[(B+C)%A for(B,C)in N(B(x[0],y[1],A),B(x[1],y[0],A))]
	def V(x):C=H([(B-C)%A for(B,C)in N(B(x[0],x[0],A),B(B(x[1],x[1],A),J,A))],A);return B(x[0],C,A),B([-B%A for B in x[1]],C,A)
	def G(x,e):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(e)[2:]:
			A=F(A,A)
			if B=='1':A=F(A,x)
		return A
	L=[1,0,0,0,0,0],[0]*6;W=lambda:G(F(([3,1,0,0,0,0],[A-1,A-2,0,0,0,0]),V(([3,1,0,0,0,0],[1,2,0,0,0,0]))),(A**6+1)//E);D=(K(P[0]),K(P[1]))if u==M.U_BN254 and not C else W();assert D!=L and G(D,E)==L
	if C and u==M.U_BN254:assert D==(K(P[0]),K(P[1]))
	Y=M.build_exact_int_geom(M.load_data()['t4_geom'])[0];from fractions import Fraction as Z;Q=Z(0xa8ccdee3ccdbd36d*I(u),M.U_BN254);S=X(u=u,p=A,r=E,pw=G,gg=D,G6=Y,i3=pow(3,-1,A),ref=6*log2(A)+6*log2(I(u)),wa=Q.numerator,wb=Q.denominator)
	if not C:R[u]=S
	return S
def k(c,j):return lattice_e(c,random.Random(f+j).randrange(1,c['r']))
def lattice_e(c,e):
	C=c['p'];G,K=M._pmul_h,M._pinv_h;L=M.ZK_NUM;H=c['pw'](c['gg'],e);I=G(H[1],K(H[0],C),C);E=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for J in A(6):
		N=G(I,[A*c['i3']%C for A in L[J]],C);D=[1 if A==J else 0 for A in A(6)]
		for O in A(6):F=B(W[O][A]*N[A]for A in A(6))%C;D.append(F-C if F>C//2 else F)
		E.append(D)
	DESC.bareiss_lll_12d(E,c['G6'],c['wa'],c['wb'],V,11,40,(9,10))
	for D in E:assert M._pmul_h(I,Y(D[:6],C),C)==Y(D[6:],C)
	return E
def Y(v,p):return[B(v[A]*M.ZK_NUM[A][C]for A in A(6))*pow(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in N(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):D,J,C=M.ZK_NUM,M.W_COEFFS,M._mh_int;E=[B(v[A]*D[A][C]for A in A(6))for C in A(6)];F=[B(v[6+A]*D[A][C]for A in A(6))for C in A(6)];G=C(E,E);K=C(J,G);L=C(F,F);H=I(M._norm_Kh_exact([(c['u']+1)*K[A]+2*G[A]+L[A]for A in A(6)]));assert H%9**6==0;return H//9**6
Q=[O]
def s16(N):
	if Q[0]is O:
		B=K(M._primes_upto(1<<16))
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		Q[0]=B[0]
	E=N;D=J.gcd(Q[0],E);F=1
	while D>1:
		while E%D==0:E//=D;F*=D
		D=J.gcd(D,E)
	return log2(F)
C_LLL_EB=1560000000
C_LLL_CAP=C_LLL_EB
C_LLL_WC=41000000000
K_TRY_CAP=1
def dv_wc(u_l,d_l):
	ql=E(1,u_l-d_l+1)
	return(17*ql*d_l+68*ql+8*u_l+8*d_l+60)if d_l>=2 else(19*ql+8*u_l+68)
def bareiss_lll_12d_counted(B_,G6,sa_num,sa_den):
	K_=[1]+[0]*12;R_=[[0]*12 for _ in A(12)]
	AG=[[J.sumprod(b_,a_[:6])for b_ in G6]for a_ in B_]
	AH=[[J.sumprod(b_,a_[6:])for b_ in G6]for a_ in B_]
	gs_ir=288000
	for d_ in A(12):
		AI,AJ,U_r=AG[d_],AH[d_],R_[d_]
		for V_ in A(d_+1):
			A8,AK=B_[V_],R_[V_]
			r_=J.sumprod(AI,A8[:6])*sa_num+J.sumprod(AJ,A8[6:])*sa_den
			for a_ in A(V_):
				num=K_[a_+1]*r_-U_r[a_]*AK[a_]
				u_l=E(1,(I(num).bit_length()+63)//64);d_l=E(1,(K_[a_].bit_length()+63)//64)
				gs_ir+=12*d_l*d_l+dv_wc(u_l,d_l);r_=num//K_[a_]
			if V_<d_:U_r[V_]=r_
			else:K_[d_+1]=r_
	d12_l=E(1,(K_[12].bit_length()+63)//64);ir=E(gs_ir,6188*d12_l*d12_l)
	for(A0_,A1_)in((11,40),(9,10)):
		a_=1
		while a_<12:
			ir+=20;F_r=R_[a_];M_r=B_[a_]
			for d_ in A(a_-1,-1,-1):
				N_v=F_r[d_]
				if not N_v:continue
				L_v=K_[d_+1];d_l=E(1,(L_v.bit_length()+63)//64);ir+=8*d_l+28
				if N_v>0:
					if(N_v<<1)>L_v:P_=((N_v<<1)+L_v)//(L_v<<1)
					else:continue
				elif(-N_v<<1)>L_v:P_=-(((-N_v<<1)+L_v)//(L_v<<1))
				else:continue
				u_l=E(1,(I(N_v).bit_length()+64)//64);d_l2=E(1,(L_v.bit_length()+64)//64);pb=I(P_).bit_length();p_l=E(1,(pb+63)//64);e_r=B_[d_];i_r=R_[d_];bd_b=E(I(x_)for x_ in e_r).bit_length();bd_l=E(1,(bd_b+63)//64)
				ir+=dv_wc(u_l,d_l2)+(109 if(pb<=127 and bd_b<=127)else(60*p_l*bd_l+240))
				for V_ in A(d_):ir+=5*p_l*E(1,(I(i_r[V_]).bit_length()+63)//64)+12
				ir+=5*p_l*d_l+12
				if P_==1:
					M_r[:]=K(map(L.__sub__,M_r,e_r))
					if d_:F_r[:d_]=K(map(L.__sub__,F_r[:d_],i_r[:d_]))
				elif P_==-1:
					M_r[:]=K(map(L.__add__,M_r,e_r))
					if d_:F_r[:d_]=K(map(L.__add__,F_r[:d_],i_r[:d_]))
				else:
					M_r[:]=[M_r[t_]-P_*e_r[t_]for t_ in A(12)]
					if d_:F_r[:d_]=[F_r[t_]-P_*i_r[t_]for t_ in A(d_)]
				F_r[d_]=N_v-P_*L_v
			X_,f_,g_,b_=K_[a_],K_[a_-1],K_[a_+1],F_r[a_-1]
			hx_b=X_.bit_length();hf_b=f_.bit_length();hg_b=g_.bit_length();hb_b=I(b_).bit_length()
			hx=E(1,(hx_b+63)//64);hf=E(1,(hf_b+63)//64);hg=E(1,(hg_b+63)//64);hb=E(1,(hb_b+63)//64)
			ir+=15*hx*hx+5*(hf*hg+hb*hb)+20*(hx+hf+hg+hb)+40
			if A1_*(f_*g_+b_*b_)<A0_*X_*X_:
				B_[a_-1],B_[a_]=M_r,B_[a_-1];j_r=R_[a_-1]
				if a_>1:j_r[:a_-1],F_r[:a_-1]=F_r[:a_-1],j_r[:a_-1]
				am_b=E(hf_b,hx_b,hg_b)
				for d_ in A(a_+1,12):
					U_r=R_[d_];lv,mv=U_r[a_-1],U_r[a_];an=lv*b_+mv*f_;ao=lv*g_-mv*b_
					hl_b=I(lv).bit_length();hm_b=I(mv).bit_length();hl=E(1,(hl_b+63)//64);hm=E(1,(hm_b+63)//64)
					an_l=E(1,(I(an).bit_length()+63)//64);ao_l=E(1,(I(ao).bit_length()+63)//64)
					ir+=116 if(am_b<=64 and E(hl_b,hm_b)<=191)else 207 if(am_b<=128 and E(hl_b,hm_b)<=191)else E(44*E(hl,hm)*hx,5*(hl*hb+hm*hf+hl*hg+hm*hb)+dv_wc(an_l,hx)+dv_wc(ao_l,hx)+40)
					U_r[a_-1]=an//X_;U_r[a_]=ao//X_
				s_=f_*g_+b_*b_;ir+=dv_wc(E(1,(s_.bit_length()+63)//64),hx)+22*hx+35
				K_[a_]=s_//X_;a_=a_-1 if a_>1 else 1
			else:a_+=1
	return B_,ir
bareiss_lll_12d_capped=bareiss_lll_12d_counted
def lattice_e_counted(c,e):
	C_=c['p'];G_,K_=M._pmul_h,M._pinv_h;L_=M.ZK_NUM;H_=c['pw'](c['gg'],e);I_=G_(H_[1],K_(H_[0],C_),C_);E_=[[C_ if a_==6+b_ else 0 for a_ in A(12)]for b_ in A(6)]
	for J_ in A(6):
		N_=G_(I_,[a_*c['i3']%C_ for a_ in L_[J_]],C_);D_=[1 if a_==J_ else 0 for a_ in A(6)]
		for O_ in A(6):F_=B(W[O_][a_]*N_[a_]for a_ in A(6))%C_;D_.append(F_-C_ if F_>C_//2 else F_)
		E_.append(D_)
	B_red,ir=bareiss_lll_12d_counted(E_,c['G6'],c['wa'],c['wb'])
	for D_ in B_red:assert M._pmul_h(I_,Y(D_[:6],C_),C_)==Y(D_[6:],C_)
	return B_red,ir
lattice_e_capped=lattice_e_counted
_LIVE_B0={}
def sample_with_ir(j,u=O):
	K_=ctx(u);e_=random.Random(f+j).randrange(1,K_['r']);B_red,ir=lattice_e_counted(K_,e_)
	G_=B_red[0]
	if u is O:_LIVE_B0[j]=G_
	if E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160:
		F_=ng(K_,G_)
		if F_ and M.is_ideal_primitive_oh(G_[:6],G_[6:]):return[1,1,[0],[D(100*(log2(F_)-K_['ref']))],[0,0],[D(100*s16(F_))]],ir
	return[0,0,[],[],[0,0],[]],ir
def sample(j,u=O):return sample_with_ir(j,u)[0]
def lll_eb_replay_audit(js):
	S_=load();irs_all=S_['lll_ir'];N_=C(irs_all);mu=B(irs_all)/N_;var=B((x_-mu)**2 for x_ in irs_all)/(N_-1);sd=J.sqrt(var)
	dlt=1e-9;ln2d=J.log(2./dlt);eb_rad=J.sqrt(2.*var*ln2d/N_)+7.*C_LLL_WC*ln2d/(3.*(N_-1));eb_ub=mu+eb_rad
	irs=[];mis=[];ir_mis=[]
	for j_ in js:
		rec,ir=sample_with_ir(j_)
		irs.append(ir)
		if rec!=S_[H][j_]:mis.append(j_)
		if ir!=irs_all[j_]:ir_mis.append(j_)
	return X(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=0.0,replayed=K(js),rec_mismatches=mis,ir_mismatches=ir_mis,n_iid=N_,wc_bound=C_LLL_WC,univ_wc_ir=40692920651,mean_ir=D(mu,1),std_ir=D(sd,1),max_ir=E(irs_all),min_ir=j(irs_all),delta=dlt,iid_surrogate_eb_envelope_1e9=D(eb_ub,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=all(x_<=C_LLL_WC for x_ in irs_all),ok=not mis and not ir_mis and C_LLL_WC>=40692920651 and eb_ub<=C_LLL_EB and all(x_<=C_LLL_WC for x_ in irs_all))
lll_cap_replay_audit=lll_eb_replay_audit
def g(g):
	s16(1);A=J.gcd(Q[0],g)
	while A>1:
		while g%A==0:g//=A
		A=J.gcd(A,g)
	return g
def gate_norm_bits():
	from fractions import Fraction as D;F=[[D(A,3)for A in A]for A in M.ZK_NUM]
	def H(a,b):
		B=[D(0)]*11
		for F in A(6):
			for C in A(6):B[F+C]+=a[F]*b[C]
		for E in A(10,5,-1):
			G=B[E]
			if G:
				for C in A(6):B[E-6+C]-=G*M.H_COEFFS[C]
				B[E]=D(0)
		return B[:6]
	G=lambda q:[L(B(W[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];C=[[G(H(F[B],F[A]))for A in A(6)]for B in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));N=J.sqrt(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));O=G([D(A)for A in M.W_COEFFS]);P=E(B(I(B(O[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(log2(N)+log2(((M.U_BN254+1)*P+2.)*2.**256+2.**320)+log2(K))
def h(name,raw):
	R,X,F=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');E=json.loads(R);C=E[U];K=F[:C];I=B(K)
	if name==a:
		M=F[C:C+2*I];D=0;N=[]
		for G in K:N.append([L.from_bytes(M[2*(D+A):2*(D+A)+2],b)+E['v0']for A in A(G)]);D+=G
		out_={c:N}
		if'ir0'in E:
			ir_raw=F[C+2*I:C+2*I+4*C];out_['lll_ir']=[L.from_bytes(ir_raw[4*A:4*A+4],b)+E['ir0']for A in A(C)]
		if's20_rows'in E:out_['s20_rows']=E['s20_rows']
		return out_
	S=F[C:2*C];T=F[2*C:3*C];V=F[3*C:3*C+I];M=F[3*C+I:3*C+3*I];D=0;O=[]
	for J in A(C):
		G=K[J];P=0;Q=[]
		for W in V[D:D+G]:P+=W;Q.append(P)
		O.append([S[J]+E['a0'],T[J]+E['a1'],Q,[L.from_bytes(M[2*(D+A):2*(D+A)+2],b)+E['v0']for A in A(G)],E['xy'][J]]);D+=G
	return{d:E[d],U:C,H:O}
def Z(name):return h(name,(Path(__file__).resolve().parent/name).read_bytes())
S=[O]
def load():
	if S[0]is O:
		A=Z('boot_dp.b85');D_=Z(a);D=D_[c];assert C(D)==C(A[H])==A[U]
		for(B,E)in N(A[H],D):assert C(E)==C(B[2])==C(B[3]);B.append(E)
		if'lll_ir'in D_:A['lll_ir']=D_['lll_ir']
		if's20_rows'in D_:A['s20_rows']=D_['s20_rows']
		S[0]=A
	return S[0]
def replay(js,full=V):
	if full:ctx(full=True)
	B=load();A=[A for A in js if sample(A)!=B[H][A]];return X(replayed=K(js),mismatches=A,generator_recomputed=full,ok=not A)
def alpha16(S=O):
	S=S or load();L_=[B(a_[5])/1e2 for a_ in S[H]];F_=[C(a_[5])for a_ in S[H]];A_=C(L_);I_=B(L_)/B(F_);R_=B(F_)/A_;T_=J.sqrt(B((a_-I_*b_)**2 for(a_,b_)in N(L_,F_))/(A_-1)/A_)/R_;O_=B(log2(a_)/(a_-1)for a_ in M._primes_upto(1<<16));W_=.08;G_=[[2.**(W_*a_/1e2)for a_ in a_[5]]for a_ in S[H]];K_=B(F_);P_=B(map(B,G_))/K_;U_=[(B(a_)**2-B(x_*x_ for x_ in a_))/P_**2 for a_ in G_];Q_=[C(a_)*(C(a_)-1)for a_ in G_];sq=B(Q_);V_=B(U_)/sq if sq else G;Y_=J.sqrt(B((a_-V_*b_)**2 for(a_,b_)in N(U_,Q_))/(A_-1)/A_)/(sq/A_)if sq else G;Z_=((K_*P_)**2-B(B(a_)**2 for a_ in G_))/P_**2/(K_*K_-B(C(a_)**2 for a_ in G_));a_=B(x_[4][0]for x_ in S[H]);b_=B(C(x_[5])*(C(x_[5])-1)//2 for x_ in S[H]);return X(kept_pairs=b_,kept_pairs_sharing_a_prime_above_2_16=a_,max_shared_rough_bits=E(x_[4][1]for x_ in S[H]),kept=B(F_),lattices=A_,mean_kept=D(R_,3),mean_s16=D(I_,4),se_lattice=D(T_,4),e_uniform=D(O_,4),alpha_emp=D(O_-I_,4),alpha_emp_plus_3se=D(O_-I_+3*T_,4),pair_moment_k008_within_lattice=D(V_,4),pair_moment_k008_within_se=D(Y_,4),pair_moment_k008_between_lattices=D(Z_,4))
