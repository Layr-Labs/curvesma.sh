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
def lattice_e(c,e,cnt=V):
	C=c['p'];G,K=M._pmul_h,M._pinv_h;L=M.ZK_NUM;H=c['pw'](c['gg'],e);I=G(H[1],K(H[0],C),C);E=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for J in A(6):
		N=G(I,[A*c['i3']%C for A in L[J]],C);D=[1 if A==J else 0 for A in A(6)]
		for O in A(6):F=B(W[O][A]*N[A]for A in A(6))%C;D.append(F-C if F>C//2 else F)
		E.append(D)
	ir=0
	if cnt:E,ir=bareiss_lll_12d_counted(E,c['G6'],c['wa'],c['wb'])
	else:DESC.bareiss_lll_12d(E,c['G6'],c['wa'],c['wb'],V,11,40,(9,10))
	for D in E:assert M._pmul_h(I,Y(D[:6],C),C)==Y(D[6:],C)
	return(E,ir)if cnt else E
def Y(v,p):return[B(v[A]*M.ZK_NUM[A][C]for A in A(6))*pow(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in N(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):D,J,C=M.ZK_NUM,M.W_COEFFS,M._mh_int;E=[B(v[A]*D[A][C]for A in A(6))for C in A(6)];F=[B(v[6+A]*D[A][C]for A in A(6))for C in A(6)];G=C(E,E);K=C(J,G);L=C(F,F);H=I(M._norm_Kh_exact([(c['u']+1)*K[A]+2*G[A]+L[A]for A in A(6)]));assert H%9**6==0;return H//9**6
Q=[O]
def _sb(v,P_):
	D_=J.gcd(P_,v);F_=1
	while D_>1:
		while v%D_==0:v//=D_;F_*=D_
		D_=J.gcd(D_,v)
	return log2(F_)
def s16(N):
	if Q[0]is O:Q[0]=J.prod(M._primes_upto(1<<16))
	return _sb(N,Q[0])
C_LLL_EB=1500000000;C_LLL_CAP=C_LLL_EB;C_LLL_WC=35800000000;K_TRY_CAP=1
def dv_wc(u,d):q=E(1,u-d+1);return(17*q*d+68*q+8*u+8*d+60)if d>=2 else(19*q+8*u+68)
def bareiss_lll_12d_counted(Bm,G6,sn,sd):
	l6=lambda v:E(1,(v+63)//64);Km=[1]+[0]*12;Rm=[[0]*12 for _ in A(12)];AG=[[J.sumprod(b_,a_[:6])for b_ in G6]for a_ in Bm];AH=[[J.sumprod(b_,a_[6:])for b_ in G6]for a_ in Bm];gi=288000
	for d_ in A(12):
		AI,AJ,Ur=AG[d_],AH[d_],Rm[d_]
		for v_ in A(d_+1):
			A8,AK=Bm[v_],Rm[v_];r_=J.sumprod(AI,A8[:6])*sn+J.sumprod(AJ,A8[6:])*sd
			for a_ in A(v_):nm=Km[a_+1]*r_-Ur[a_]*AK[a_];dl=l6(Km[a_].bit_length());gi+=12*dl*dl+dv_wc(l6(I(nm).bit_length()),dl);r_=nm//Km[a_]
			if v_<d_:Ur[v_]=r_
			else:Km[d_+1]=r_
	dl=l6(Km[12].bit_length());ir=E(gi,6188*dl*dl)
	for(A0_,A1_)in((11,40),(9,10)):
		a_=1
		while a_<12:
			ir+=20;Fr=Rm[a_];Mr=Bm[a_]
			for d_ in A(a_-1,-1,-1):
				Nv=Fr[d_]
				if not Nv:continue
				Lv=Km[d_+1];dl=l6(Lv.bit_length());ir+=8*dl+28
				P_=((Nv<<1)+Lv)//(Lv<<1)if Nv>0 and(Nv<<1)>Lv else-(((-Nv<<1)+Lv)//(Lv<<1))if Nv<0 and(-Nv<<1)>Lv else 0
				if not P_:continue
				pb=I(P_).bit_length();pl=l6(pb);er,ir_=Bm[d_],Rm[d_];bb=E(I(x_)for x_ in er).bit_length()
				ir+=dv_wc(l6(I(Nv).bit_length()+1),l6(Lv.bit_length()+1))+(109 if pb<=127 and bb<=127 else 60*pl*l6(bb)+240)+B(5*pl*l6(I(ir_[v_]).bit_length())+12 for v_ in A(d_))+5*pl*dl+12
				Mr[:]=[Mr[t_]-P_*er[t_]for t_ in A(12)]
				if d_:Fr[:d_]=[Fr[t_]-P_*ir_[t_]for t_ in A(d_)]
				Fr[d_]=Nv-P_*Lv
			X_,f_,g_,b_=Km[a_],Km[a_-1],Km[a_+1],Fr[a_-1];xb,fb,gb,bb=X_.bit_length(),f_.bit_length(),g_.bit_length(),I(b_).bit_length();hx,hf,hg,hb=l6(xb),l6(fb),l6(gb),l6(bb);ir+=15*hx*hx+5*(hf*hg+hb*hb)+20*(hx+hf+hg+hb)+40
			if A1_*(f_*g_+b_*b_)<A0_*X_*X_:
				Bm[a_-1],Bm[a_]=Mr,Bm[a_-1];jr=Rm[a_-1]
				if a_>1:jr[:a_-1],Fr[:a_-1]=Fr[:a_-1],jr[:a_-1]
				am=E(fb,xb,gb)
				for d_ in A(a_+1,12):
					Ur=Rm[d_];lv,mv=Ur[a_-1],Ur[a_];an,ao=lv*b_+mv*f_,lv*g_-mv*b_;lb,mb=I(lv).bit_length(),I(mv).bit_length();hl,hm=l6(lb),l6(mb)
					ir+=116 if am<=64 and E(lb,mb)<=191 else 207 if am<=128 and E(lb,mb)<=191 else E(44*E(hl,hm)*hx,5*(hl*hb+hm*hf+hl*hg+hm*hb)+dv_wc(l6(I(an).bit_length()),hx)+dv_wc(l6(I(ao).bit_length()),hx)+40)
					Ur[a_-1],Ur[a_]=an//X_,ao//X_
				s_=f_*g_+b_*b_;ir+=dv_wc(l6(s_.bit_length()),hx)+22*hx+35;Km[a_]=s_//X_;a_=a_-1 if a_>1 else 1
			else:a_+=1
	return Bm,ir
def lattice_e_counted(c,e):return lattice_e(c,e,True)
_LIVE_B0={}
def sample_with_ir(j,u=O):
	K_=ctx(u);Br,ir=lattice_e(K_,random.Random(f+j).randrange(1,K_['r']),True);G_=Br[0]
	if u is O:_LIVE_B0[j]=G_
	if E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160:
		F_=ng(K_,G_)
		if F_ and M.is_ideal_primitive_oh(G_[:6],G_[6:]):return[1,1,[0],[D(100*(log2(F_)-K_['ref']))],[0,0],[D(100*s16(F_))]],ir
	return[0,0,[],[],[0,0],[]],ir
def sample(j,u=O):return sample_with_ir(j,u)[0]
def lll_eb_replay_audit(js):
	S_=load();ia=S_['lll_ir'];N_=C(ia);mu=B(ia)/N_;vr=B((x_-mu)**2 for x_ in ia)/(N_-1);ln2=J.log(2e9);eb=mu+J.sqrt(2.*vr*ln2/N_)+7.*C_LLL_WC*ln2/(3.*(N_-1));mis=[];im=[]
	for j_ in js:
		rc,ir=sample_with_ir(j_)
		if rc!=S_[H][j_]:mis.append(j_)
		if ir!=ia[j_]:im.append(j_)
	return X(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=G,replayed=K(js),rec_mismatches=mis,ir_mismatches=im,n_iid=N_,wc_bound=C_LLL_WC,univ_wc_ir=35743665310,mean_ir=D(mu,1),std_ir=D(J.sqrt(vr),1),max_ir=E(ia),min_ir=j(ia),delta=1e-9,iid_surrogate_eb_envelope_1e9=D(eb,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=all(x_<=C_LLL_WC for x_ in ia),ok=not mis and not im and C_LLL_WC>=35743665310 and eb<=C_LLL_EB and all(x_<=C_LLL_WC for x_ in ia))
_P20=[O]
def s20_split(N_):
	if _P20[0]is O:pr=K(M._primes_upto(1<<20));_P20[0]=(J.prod(p_ for p_ in pr if p_<=(1<<16)),J.prod(p_ for p_ in pr if p_>(1<<16)))
	return _sb(N_,_P20[0][0]),_sb(N_,_P20[0][1])
def prod_s20_audit(js):
	S_=load();rows=S_['s20_rows'];K_=ctx();mis=[]
	for j_ in js:
		G_=_LIVE_B0.get(j_)or lattice_e(K_,random.Random(f+j_).randrange(1,K_['r']))[0]
		if E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160 and M.is_ideal_primitive_oh(G_[:6],G_[6:]):N_=ng(K_,G_);b16,b20=s20_split(N_);got=[1,N_.bit_length(),D(100*b16),D(100*b20)]
		else:got=[0,0,0,0]
		if got!=rows[j_]:mis.append(j_)
	rng=random.Random(20261206);p16=[b16_/1e2 for pr_,bl_,b16_,b20_ in rows if pr_];p20=[b20_/1e2 for pr_,bl_,b16_,b20_ in rows if pr_];Rs=[rng.randrange(1<<(bl_-1),1<<bl_)for pr_,bl_,b16_,b20_ in rows if pr_]
	if _P20[0]is O:s20_split(1)
	def bsb(vs,P_):
		o_=[]
		for i_ in A(0,C(vs),64):
			ch=vs[i_:i_+64];p_=1
			for v_ in ch:p_*=v_
			g_=J.gcd(P_,p_)
			for v_ in ch:o_.append(_sb(v_,g_))
		return o_
	r16,r20=bsb(Rs,_P20[0][0]),bsb(Rs,_P20[0][1]);st=lambda ar:(D(B(ar)/C(ar),4),D(J.sqrt(B((x_-B(ar)/C(ar))**2 for x_ in ar)/(C(ar)-1)/C(ar)),4))
	tp=[a_+b_ for a_,b_ in N(p16,p20)];tr=[a_+b_ for a_,b_ in N(r16,r20)];tails={str(t_):X(prod=B(x_>=t_ for x_ in tp),rand=B(x_>=t_ for x_ in tr),ratio=D(B(x_>=t_ for x_ in tp)/E(1,B(x_>=t_ for x_ in tr)),3))for t_ in(15,25,35,45,55)}
	m_p20,se_p20=st(p20);m_r20,se_r20=st(r20);m_p16,se_p16=st(p16);m_r16,se_r16=st(r16)
	return X(replayed=K(js),mismatches=mis,n_lattices=C(rows),n_primitive_B0=C(p16),s16_prod=[m_p16,se_p16],s16_rand=[m_r16,se_r16],s16_20_prod=[m_p20,se_p20],s16_20_rand=[m_r20,se_r20],s16_20_ratio=D(m_p20/E(1e-9,m_r20),4),tail_s20_survival=tails,ok=not mis and m_p20>=.75*m_r20 and all(v_['ratio']>=.95 for v_ in tails.values()))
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
		out_={c:N};off=C+2*I
		if'ir_s'in E:
			sh_=E['ir_s'];hi_=F[off:off+C];off+=C;lb_=(C*sh_+7)//8;lo_=F[off:off+lb_];off+=lb_;lv_=L.from_bytes(lo_,b);mk_=(1<<sh_)-1
			out_['lll_ir']=[E['ir0']+((hi_[i_]<<sh_)|((lv_>>(i_*sh_))&mk_))for i_ in A(C)]
		if's20_bin'in E:
			ns20=E['s20_bin'];s20=[]
			for _ in A(ns20):bl_=L.from_bytes(F[off:off+2],b);b16_=L.from_bytes(F[off+2:off+4],b);b20_=L.from_bytes(F[off+4:off+6],b);off+=6;s20.append([1 if bl_ else 0,bl_,b16_,b20_])
			out_['s20_rows']=s20
		if's24_v2'in E:
			ns24=E['s24_v2'];s24=[]
			for j_ in A(ns24):
				b_=F[off];bl_=1600+b_ if b_ else 0;cnt=F[off+1];off+=2;ps_=[];pv_=0
				for _ in A(cnt):
					d_=sh_=0
					while 1:
						by_=F[off];off+=1;d_|=(by_&127)<<sh_;sh_+=7
						if by_<128:break
					pv_+=d_;ps_.append(pv_)
				s24.append([j_,bl_,ps_])
			out_['s24_rows']=s24
		for k_ in('u15','rho_b0','rho_b1','rho_rb','rho_n','u7_b0','u7_b1'):
			if k_ in E:out_[k_]=E[k_]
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
		for k_ in('lll_ir','s20_rows','s24_rows','u15','rho_b0','rho_b1','rho_rb','rho_n','u7_b0','u7_b1'):
			if k_ in D_:A[k_]=D_[k_]
		S[0]=A
	return S[0]
def replay(js,full=V):
	if full:ctx(full=True)
	B=load();A=[A for A in js if sample(A)!=B[H][A]];return X(replayed=K(js),mismatches=A,generator_recomputed=full,ok=not A)
def alpha16(S=O):
	S=S or load();L_=[B(a_[5])/1e2 for a_ in S[H]];F_=[C(a_[5])for a_ in S[H]];A_=C(L_);I_=B(L_)/B(F_);R_=B(F_)/A_;T_=J.sqrt(B((a_-I_*b_)**2 for(a_,b_)in N(L_,F_))/(A_-1)/A_)/R_;O_=B(log2(a_)/(a_-1)for a_ in M._primes_upto(1<<16));W_=.08;G_=[[2.**(W_*a_/1e2)for a_ in a_[5]]for a_ in S[H]];K_=B(F_);P_=B(map(B,G_))/K_;U_=[(B(a_)**2-B(x_*x_ for x_ in a_))/P_**2 for a_ in G_];Q_=[C(a_)*(C(a_)-1)for a_ in G_];sq=B(Q_);V_=B(U_)/sq if sq else G;Y_=J.sqrt(B((a_-V_*b_)**2 for(a_,b_)in N(U_,Q_))/(A_-1)/A_)/(sq/A_)if sq else G;Z_=((K_*P_)**2-B(B(a_)**2 for a_ in G_))/P_**2/(K_*K_-B(C(a_)**2 for a_ in G_));a_=B(x_[4][0]for x_ in S[H]);b_=B(C(x_[5])*(C(x_[5])-1)//2 for x_ in S[H]);return X(kept_pairs=b_,kept_pairs_sharing_a_prime_above_2_16=a_,max_shared_rough_bits=E(x_[4][1]for x_ in S[H]),kept=B(F_),lattices=A_,mean_kept=D(R_,3),mean_s16=D(I_,4),se_lattice=D(T_,4),e_uniform=D(O_,4),alpha_emp=D(O_-I_,4),alpha_emp_plus_3se=D(O_-I_+3*T_,4),pair_moment_k008_within_lattice=D(V_,4),pair_moment_k008_within_se=D(Y_,4),pair_moment_k008_between_lattices=D(Z_,4))
def _brent(n,lim=15000):
	if n%2==0:return 2
	for c_ in(1,3,5,7):
		y=2;g=r=q=1;it=0
		while g==1 and it<lim:
			x=y
			for _ in A(r):y=(y*y+c_)%n
			k_=0
			while k_<r and g==1 and it<lim:
				ys=y;st=j(128,r-k_)
				for _ in A(st):y=(y*y+c_)%n;q=q*I(x-y)%n
				g=J.gcd(q,n);k_+=st;it+=st
			r<<=1
		if g==n:
			while 1:
				ys=(ys*ys+c_)%n;g=J.gcd(I(x-ys),n)
				if g>1:break
		if 1<g<n:return g
	return 0
def _fs(n,mp):
	rs=[];st=[n]
	while st:
		v=st.pop()
		if v<=1:continue
		if M._isp(v):
			if v>mp:return False,()
			rs.append(v);continue
		d_=_brent(v,30000 if v<=mp else 15000)
		if d_<=1 or d_==v:return False,()
		st.append(d_);st.append(v//d_)
	return True,rs
_SC=O
def matched_3g_accept_audit(u_val=-3,n_lat=300):
	global _SC;import functools as p,fd_bounds as FB;from math import floor as d,ceil,sqrt
	N,e,r,V,Z,s,U=(13.,38.6,91,14,96,2,57.5)if u_val==-3 else(16.,47.5,91,14,96,2,74.)
	Q=(e-N)/Z;gk=((DESC.BOOT_KM1,D(DESC.BOOT_TAU15/1320.*U,2)),(DESC.BOOT_KM,D(DESC.BOOT_TAU2/1320.*U,2)));gs=tuple((N+a*Q,b)for a,b in gk);W3,E3=FB.df_sg(N,e,r,V,Z,s,U,gk);W1,E1=FB.df_sg(N,e,r,V,Z,s,U,())
	@p.lru_cache(O)
	def Aa(m,fg=1):
		W_,E_=(W3,E3)if fg else(W1,E1);t=G
		for k,ar in W_.items():
			l=j(C(ar)-1,d((m-k*E_-k*N)/E_))+1
			for ix in A(E(0,l)):
				v=ar[ix]
				if v:rm=m-k*N-ix*E_+DESC.BOOT_ALPHA_G;t+=v*(M.rho(rm/N)if rm>0 else F)
		return t
	if _SC is O:
		k_=1<<17;sv=A0(b'\x01')*(k_+1);sv[:2]=AB
		for S_ in A(2,L(k_**.5)+1):
			if sv[S_]:sv[S_*S_::S_]=b'\x00'*((k_-S_*S_)//S_+1)
		ps=[a for a in A(2,k_+1)if sv[a]];_SC=[(J.prod(ps[i:i+256]),ps[i:i+256])for i in A(0,C(ps),256)]
	AN=ctx(u_val);Ag,Ah,Ai,Aj,Ak=2.**(N+s*Q),2.**N,2.**(N+r*Q),2.**e,2.**U;gb=[(2.**a,2.**b)for a,b in gs];rng=random.Random(20261206+u_val);o3,m3,o1,m1,c3,c1=[],[],[],[],[],[];kp=kA4=cA4=u_all=u_c_all=0;gs_o,gs_c=[0,0,0],[0,0,0]
	for _ in A(n_lat):
		b_=lattice_e(AN,rng.randrange(1,AN['r']))[0];ns=[]
		if E(I(a)for a in b_[:6]).bit_length()<128 and E(I(a)for a in b_[6:]).bit_length()<160:
			o_=ng(AN,b_)
			if o_ and M.is_ideal_primitive_oh(b_[:6],b_[6:]):ns.append(o_)
		kp+=C(ns)
		def ev(nums,ic=0):
			nonlocal kA4,cA4,u_all,u_c_all
			Pa=J.prod(nums);ps_=[a for pr,ch in _SC for g_ in(J.gcd(Pa,pr),)if g_>1 for a in ch if g_%a==0];k3=k1=0;s3=s1=G;gs_=gs_c if ic else gs_o
			for b_ in nums:
				D_=J.ceil(log2(b_));s3+=Aa(D_,1);s1+=Aa(D_,0);P_=rm=b_;fs=[]
				for a in ps_:
					while rm%a==0:
						rm//=a;fs.append(a)
						if a<=Ag:P_//=a
				if P_>Ak:continue
				gs_[0]+=1
				if rm>1:
					oks,fb=_fs(rm,L(Aj))
					if not oks:continue
					fs.extend(fb)
				P_=b_;qs=[b_]*C(gs);R_=S_=bb=0
				for a in fs:
					if a<=Ag:P_//=a
					for ix in A(C(gs)):
						if a<=gb[ix][0]:qs[ix]//=a
					if a>Aj:bb=1
					elif a>Ai:S_+=1
					elif a>Ah:R_+=1
				if qs[0]<=gb[0][1]:
					gs_[1]+=1
					if qs[1]<=gb[1][1]:gs_[2]+=1
				if not bb and P_<=Ak and R_<=V and S_<=1:
					k1+=1
					if all(qs[ix]<=gb[ix][1]for ix in A(C(gs))):
						k3+=1
						if ic:u_c_all+=1;cA4+=R_<=2
						else:u_all+=1;kA4+=R_<=2
			return k3,s3,k1,s1
		k3,s3,k1,s1=ev(ns);kc3,_,kc1,_=ev([rng.randrange(E(2,L(a*.99)),L(a*1.01)+2)for a in ns],1);o3.append(k3);m3.append(s3);o1.append(k1);m1.append(s1);c3.append(kc3);c1.append(kc1)
	s3o,s3m,s1o,s1m,s3c,s1c=B(o3),B(m3),B(o1),B(m1),B(c3),B(c1);r3=s3o/E(1e-30,s3m);br=random.Random(42);ixs=[br.choices(A(n_lat),k=n_lat)for _ in A(1000)];bt=sorted(B(o3[i]for i in s)/E(1e-30,B(m3[i]for i in s))for s in ixs);btc=sorted(B(o3[i]for i in s)/E(1,B(c3[i]for i in s))for s in ixs);lo,hi,loc,hic,_ib=bt[25],bt[974],btc[25],btc[974],F/DESC.BA
	return X(u=u_val,sampling='zero_abort_1cand_B0_only_iid_uniform_e',bootstrap='paired_lattice_ratio_resample_o3_m3_and_o3_c3',lattices=n_lat,kept=kp,LB=N,L_top=e,cap_A=V,ratio_Ltop_LB=D(e/N,3),n_gates=1+C(gs),use_3g_obs=s3o,use_3g_ctrl=s3c,use_3g_mod=D(s3m,2),use_3g_obs_vs_mod=D(r3,4),use_3g_obs_vs_ctrl=D(s3o/E(1,s3c),4),use_3g_paired_boot_ci95=[D(lo,4),D(hi,4)],use_3g_paired_ctrl_ci95=[D(loc,4),D(hic,4)],min_ratio_req=D(_ib,4),use_1g_obs=s1o,use_1g_ctrl=s1c,use_1g_mod=D(s1m,2),ret_3g_vs_1g_obs=D(s3o/E(1,s1o),4),ret_3g_vs_1g_ctrl=D(s3c/E(1,s1c),4),ret_3g_vs_1g_mod=D(s3m/E(1e-30,s1m),4),gate_surv_obs_vs_ctrl=[D(gs_o[i]/E(1,gs_c[i]),3)for i in A(3)],cap_A2_ret_obs_vs_ctrl=[D(kA4/E(1,u_all),3),D(cA4/E(1,u_c_all),3)],scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(s3o>=10 and r3>=_ib and lo>=_ib))
def prod_df_sg_bridge_audit(n_mc=4000):
	import fd_bounds as FB
	b,n,kA,rm,t1=59.,175.,14,91,1320.;g3=((DESC.BOOT_KM1,DESC.BOOT_TAU15),(DESC.BOOT_KM,DESC.BOOT_TAU2));ms_r={};ms3=(1800,1850,1900)
	for ms in(96,192):
		sc=ms//96;W,E_=FB.df_sg(b,n,rm*sc,kA,ms,2*sc,t1,tuple((k*sc,t)for k,t in g3))
		ms_r[ms]={m:B(v*(M.rho((m-k*b-i*E_+DESC.BOOT_ALPHA_G)/b)if m-k*b-i*E_+DESC.BOOT_ALPHA_G>0 else F)for k,ar in W.items()for i,v in T(ar[:E(0,j(C(ar)-1,J.floor((m-k*E_-k*b)/E_))+1)])if v)for m in ms3}
	out=X(params=X(LB=b,L_top=n,cap_A=kA,r_mid=rm,tau1=t1,n_gates=3,boot_alpha_g=DESC.BOOT_ALPHA_G),df96_over_df192={str(m):D(ms_r[96][m]/ms_r[192][m],5)for m in ms3});ok=all(ms_r[96][m]<ms_r[192][m]for m in ms3)
	if n_mc>0:
		Lm=J.log(n/b);nA,xea=b+rm*(n-b)/96.,b+2*(n-b)/96.;gc=[(b+k*(n-b)/96.,t)for k,t in g3];wt=[Lm**k/J.factorial(k)for k in A(kA+2)];rn=n/b;rng=random.Random(20261206);s3={m:G for m in ms3};s3q={m:G for m in ms3};s1={m:G for m in ms3}
		for _ in A(n_mc):
			xs=[b*(rn**rng.random())for _ in A(kA+1)]
			for K_ in A(kA+2):
				sub=xs[:K_];nb=B(x>nA for x in sub)
				if nb>1 or K_-nb>kA or B(x for x in sub if x>xea)>t1:continue
				ok3=all(B(x for x in sub if x>c_)<=t_ for c_,t_ in gc);sx=B(sub);wk=wt[K_]
				for m in ms3:
					r_=m-sx+DESC.BOOT_ALPHA_G;v=wk*(M.rho(r_/b)if r_>0 else F);s1[m]+=v
					if ok3:s3[m]+=v;s3q[m]+=v*v
		mc={}
		for m in ms3:mu=s3[m]/n_mc;se=J.sqrt(E(G,s3q[m]/n_mc-mu*mu)/n_mc);rat=mu/ms_r[96][m];mc[str(m)]=X(cont_over_df96=D(rat,3),se_rel=D(se/mu,4),cont_3g_over_1g=D(mu/(s1[m]/n_mc),4));ok&=rat>=1.75
		out['cont_mc']=mc;out['n_mc']=n_mc
	out['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';out['ok']=bool(ok);return out
_P24=[O]
def _s24_p():
	if _P24[0]is O:pr=K(M._primes_upto(1<<24));_P24[0]=[(J.prod(pr[i:i+4096]),pr[i:i+4096])for i in A(0,C(pr),4096)]
	return _P24[0]
def _s24_ex(val,rm,pl,out):
	for p_ in pl:
		if rm%p_==0:
			if p_>256:
				vv=val
				while vv%p_==0:vv//=p_;out.append(p_)
			while rm%p_==0:rm//=p_
			if rm==1:break
def prod_band24_joint_audit(js):
	S_=load();rows,s20,K_,ch,mis=S_['s24_rows'],S_['s20_rows'],ctx(),_s24_p(),[]
	for j_ in js:
		G_=_LIVE_B0.get(j_)or lattice_e(K_,random.Random(f+j_).randrange(1,K_['r']))[0]
		if E(I(a)for a in G_[:6]).bit_length()<128 and E(I(a)for a in G_[6:]).bit_length()<160 and M.is_ideal_primitive_oh(G_[:6],G_[6:]):
			nv=ng(K_,G_);ps_=[]
			for cp,pl in ch:
				g_=J.gcd(cp,nv)
				if g_>1:_s24_ex(nv,g_,pl,ps_)
			got=[j_,nv.bit_length(),ps_]
		else:got=[j_,0,[]]
		if got!=rows[j_]:mis.append(j_)
	rng=random.Random(20261207);rr=[rng.randrange(1<<95,1<<96)if bl else 0 for _,bl,_ in rows];rf=[[]for _ in rows]
	for b0 in A(0,C(rr),64):
		sub=rr[b0:b0+64];pv=J.prod(v for v in sub if v)
		for cp,pl in ch:
			g_=J.gcd(cp,pv)
			if g_==1:continue
			for ix,v in T(sub):
				if v:
					gv=J.gcd(g_,v)
					if gv>1:_s24_ex(v,gv,pl,rf[b0+ix])
	pf=[r[2]for r in rows];nk=B(r[1]>0 for r in rows);bands={}
	for lo,hi in((8,12),(12,18),(18,20),(20,22),(22,24),(20,24)):
		pc=B((1<<lo)<p_<=(1<<hi)for fs in pf for p_ in fs);rc=B((1<<lo)<p_<=(1<<hi)for fs in rf for p_ in fs);em=nk*J.log(hi/lo)
		bands[f'b{lo}_{hi}']=X(prod=pc,rand=rc,mertens=D(em,1),prod_over_rand=D(pc/E(1,rc),3),prod_over_mertens=D(pc/em,3))
	slo=[s20[j_][2]/1e2 for j_,bl,_ in rows if bl];shi=[B(log2(p_)for p_ in fs if p_>65536)for _,bl,fs in rows if bl]
	m1,m2=B(slo)/nk,B(shi)/nk;rc_=B((a-m1)*(b-m2)for a,b in N(slo,shi))/J.sqrt(B((a-m1)**2 for a in slo)*B((b-m2)**2 for b in shi));s3g={}
	for nm,(t1,t2,t3,kc)in(('tight',(24.,18.,12.,2)),('mid',(36.,24.,18.,3)),('wide',(48.,32.,20.,4))):
		sv=lambda fl:B(bl>0 and B(log2(p_)for p_ in fl[ix])<=t1 and B(log2(p_)for p_ in fl[ix]if p_>4096)<=t2 and B(log2(p_)for p_ in fl[ix]if p_>262144)<=t3 and C(fl[ix])<=kc for ix,(_,bl,_)in T(rows))
		ps_,rs_=sv(pf),sv(rf);s3g[nm]=X(prod=ps_,rand=rs_,n=nk,prod_over_rand=D(ps_/E(1,rs_),4))
	return X(replayed=K(js),mismatches=mis,n_lattices=C(rows),n_primitive_B0=nk,prime_ceiling_log2=24,dyadic_bands=bands,cross_band_corr_le16_vs_16_24=D(rc_,4),scaled_3g_cap_window_8_24=s3g,ok=bool(not mis and bands['b20_24']['prod_over_rand']>=.75 and abs(rc_)<=.15 and all(v['prod_over_rand']>=.85 for v in s3g.values())))
def _p3g(LB,Lt,Ug):
	Q=(Lt-LB)/96.;gk=((DESC.BOOT_KM1,D(DESC.BOOT_TAU15/1320.*Ug,2)),(DESC.BOOT_KM,D(DESC.BOOT_TAU2/1320.*Ug,2)))
	return gk,2.**(LB+2*Q),2.**LB,2.**(LB+91*Q),2.**Lt,2.**Ug,[(2.**(LB+a*Q),2.**b)for a,b in gk]
def _chk_3g(AN,bv,Ag,Ah,Ai,Aj,Ak,gb):
	v=ng(AN,bv)if E(I(a)for a in bv[:6]).bit_length()<128 and E(I(a)for a in bv[6:]).bit_length()<160 else 0
	if not(v and M.is_ideal_primitive_oh(bv[:6],bv[6:])):return 0,V,0
	P_=rm=v;fs=[]
	for pr,ch in _SC:
		g_=J.gcd(v,pr)
		if g_>1:
			for a in ch:
				if g_%a==0:
					while rm%a==0:
						rm//=a;fs.append(a)
						if a<=Ag:P_//=a
	hit=V;R_=0
	if P_<=Ak:
		oks,fb=(True,())if rm<=1 else _fs(rm,L(Aj))
		if oks:
			fs.extend(fb);P_=v;qs=[v]*C(gb);S_=bb=0
			for a in fs:
				if a<=Ag:P_//=a
				for iq in A(C(gb)):
					if a<=gb[iq][0]:qs[iq]//=a
				if a>Aj:bb=1
				elif a>Ai:S_+=1
				elif a>Ah:R_+=1
			hit=bool(not bb and P_<=Ak and R_<=14 and S_<=1 and all(qs[iq]<=gb[iq][1]for iq in A(C(gb))))
	return J.ceil(log2(v)),hit,R_
def _nh_stats(ud,LB,Lt,Ug,gk,nb=500):
	import functools as p,fd_bounds as FB
	nh,hts,N_=ud['nh'],ud['hits'],ud['N'];assert B(c for _,c in nh)+C(hts)==N_
	kp=B(c for cb,c in nh if cb>0)+C(hts);mb=(B(cb*c for cb,c in nh if cb>0)+B(cb for _,cb,_ in hts))/kp;oc={}
	for cA in(14,3):
		W3,E3=FB.df_sg(LB,Lt,91,cA,96,2,Ug,gk)
		@p.lru_cache(O)
		def Aa(m):return B(v*(M.rho((m-k*LB-i*E3+DESC.BOOT_ALPHA_G)/LB)if m-k*LB-i*E3+DESC.BOOT_ALPHA_G>0 else F)for k,ar in W3.items()for i,v in T(ar[:E(0,j(C(ar)-1,J.floor((m-k*E3-k*LB)/E3))+1)])if v)
		kh={};os_=[];ms_=[]
		for _,cb,ka in hts:
			ok_=ka<=cA;os_.append(L(ok_));ms_.append(Aa(cb))
			if ok_:kh[str(ka)]=kh.get(str(ka),0)+1
		for cb,c in nh:os_.extend([0]*c);ms_.extend([Aa(cb)if cb else G]*c)
		so,sm=B(os_),B(ms_);br=random.Random(42);rg=A(N_);bt=sorted(B(os_[i]for i in s)/E(1e-30,B(ms_[i]for i in s))for s in(br.choices(rg,k=N_)for _ in A(nb)))
		oc[f'capA_{cA}']=X(obs=so,mod=D(sm,2),obs_over_mod=D(so/sm,4),paired_boot_ci95=[D(bt[nb//40],4),D(bt[nb-1-nb//40],4)],kA_hist=kh)
	return X(kept=kp,mean_ceil_bits=D(mb,2),norm_over_LB=D(mb/LB,2),norm_over_Ltop=D(mb/Lt,2),results=oc)
def u15_high_mult_audit(n_neg=12):
	S_=load();ud=S_['u15'];N_=ud['N'];ad={i:(cb,ka)for i,cb,ka in ud['hits']};AN=ctx(-15);LB,Lt,Ug=16.,47.5,108.;gk,Ag,Ah,Ai,Aj,Ak,gb=_p3g(LB,Lt,Ug)
	if _SC is O:matched_3g_accept_audit(-3,1)
	rr=random.Random(20261207);negs=[]
	while C(negs)<n_neg:
		i=rr.randrange(N_)
		if i not in ad and i not in negs:negs.append(i)
	mis=[]
	for i in sorted(ad)+negs:
		cb,hit,R_=_chk_3g(AN,lattice_e(AN,random.Random(20261207+i).randrange(1,AN['r']))[0],Ag,Ah,Ai,Aj,Ak,gb)
		if(i in ad)!=hit or(hit and(cb,R_)!=ad[i]):mis.append(i)
	st=_nh_stats(ud,LB,Lt,Ug,gk,1000);oc=st['results'];_ib=F/DESC.BA
	return X(u=-15,n_lattices=N_,kept=st['kept'],mean_ceil_bits=st['mean_ceil_bits'],LB=LB,L_top=Lt,U_gate=Ug,norm_over_LB=st['norm_over_LB'],norm_over_Ltop=st['norm_over_Ltop'],replayed_all_pos=C(ad),replayed_neg=n_neg,mismatches=mis,results=oc,min_ratio_req=D(_ib,4),ok=bool(not mis and oc['capA_14']['obs']>=10 and oc['capA_14']['obs_over_mod']>=_ib and oc['capA_14']['paired_boot_ci95'][0]>=_ib and oc['capA_3']['obs']>=8 and oc['capA_3']['obs_over_mod']>=_ib))
def u7_b0_b1_audit(n_neg=8):
	S_=load();u0,u1=S_['u7_b0'],S_['u7_b1'];AN=ctx(-7);LB,Lt,Ug=11.,32.63,83.9;N_=u0['N'];gk,Ag,Ah,Ai,Aj,Ak,gb=_p3g(LB,Lt,Ug)
	if _SC is O:matched_3g_accept_audit(-3,1)
	d0={i:(cb,ka)for i,cb,ka in u0['hits']};d1={i:(cb,ka)for i,cb,ka in u1['hits']};pos=sorted(n(d0)|n(d1));rr=random.Random(20261209);negs=[]
	while C(negs)<n_neg:
		i=rr.randrange(N_)
		if i not in d0 and i not in d1 and i not in negs:negs.append(i)
	mis=[]
	for i in pos+negs:
		Em=lattice_e(AN,random.Random(20261207+i).randrange(1,AN['r']))
		for bi,dd in((0,d0),(1,d1)):
			cb,hit,R_=_chk_3g(AN,Em[bi],Ag,Ah,Ai,Aj,Ak,gb)
			if(i in dd)!=hit or(hit and(cb,R_)!=dd[i]):mis.append((i,bi))
	b0,b1=_nh_stats(u0,LB,Lt,Ug,gk,500),_nh_stats(u1,LB,Lt,Ug,gk,500);_ib=F/DESC.BA
	r14=b0['results']['capA_14']['obs_over_mod']/b1['results']['capA_14']['obs_over_mod'];r3=b0['results']['capA_3']['obs_over_mod']/b1['results']['capA_3']['obs_over_mod']
	return X(u=-7,n_lattices=N_,LB=LB,L_top=Lt,U_gate=Ug,replayed_unique_pos=C(pos),replayed_b0_pos=C(d0),replayed_b1_pos=C(d1),replayed_neg=n_neg,mismatches=mis,B0=b0,B1=b1,b0_over_b1_capA14=D(r14,4),b0_over_b1_capA3=D(r3,4),min_ratio_req=D(_ib,4),ok=bool(not mis and b0['results']['capA_14']['obs']>=15 and b0['results']['capA_14']['paired_boot_ci95'][0]>=_ib and b0['results']['capA_3']['obs']>=5 and b0['results']['capA_3']['paired_boot_ci95'][0]>=_ib and b1['results']['capA_14']['obs']>=12 and b1['results']['capA_14']['paired_boot_ci95'][0]>=_ib))
def prod_rho_b0_b1_audit(js=(9,10)):
	S_=load();r0,r1,rb,rn=S_['rho_b0'],S_['rho_b1'],S_['rho_rb'],S_['rho_n'];n0,n1=rn;K_=ctx();d0={j_:ps_ for j_,ps_ in r0};d1={j_:ps_ for j_,ps_ in r1}
	p0=[p_ for _,ps_ in r0 for p_ in ps_];p1=[p_ for _,ps_ in r1 for p_ in ps_];all_p=all(p_>(1<<24)and M._isp(p_)for p_ in p0+p1);mis=[]
	for j_ in js:
		Em=lattice_e(K_,random.Random(f+j_).randrange(1,K_['r']))
		if j_ in d0:
			nv=ng(K_,Em[0])
			if not all(nv%p_==0 for p_ in d0[j_]):mis.append((j_,0))
		if j_ in d1:
			nv=ng(K_,Em[1])
			if not all(nv%p_==0 for p_ in d1[j_]):mis.append((j_,1))
	c0_28=B(1 for p_ in p0 if p_<=(1<<28));c1_28=B(1 for p_ in p1 if p_<=(1<<28));cr_28=B(1 for b_ in rb if b_<=28)
	rt0_28,rt1_28,rtr_28=c0_28/n0,c1_28/n1,cr_28/n0;rt0_a,rt1_a,rtr_a=C(p0)/n0,C(p1)/n1,C(rb)/n0
	return X(method='unbiased_brent_pollard_rho_B0_vs_B1_vs_rand_1711b',replayed_hit_lattices=K(js),mismatches=mis,all_primes_gt24_verified=all_p,n_lattices=256,n_prim_B0=n0,n_prim_B1=n1,band_24_28=X(B0=c0_28,B1=c1_28,rand=cr_28,rate_B0=D(rt0_28,4),rate_B1=D(rt1_28,4),rate_rand=D(rtr_28,4),B0_over_B1=D(rt0_28/rt1_28,3),B0_over_rand=D(rt0_28/rtr_28,3)),all_gt24=X(B0=C(p0),B1=C(p1),rand=C(rb),rate_B0=D(rt0_a,4),rate_B1=D(rt1_a,4),rate_rand=D(rtr_a,4),B0_over_B1=D(rt0_a/rt1_a,3),B0_over_rand=D(rt0_a/rtr_a,3),max_B0_bits=E(p_.bit_length()for p_ in p0),max_B1_bits=E(p_.bit_length()for p_ in p1)),ok=bool(not mis and all_p and c0_28>=30 and rt0_28>=.75*rt1_28 and rt0_28>=.75*rtr_28 and rt0_a>=.75*rtr_a and E(p_.bit_length()for p_ in p0)>=33))
