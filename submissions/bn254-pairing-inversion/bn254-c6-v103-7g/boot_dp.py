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
	a6=288000
	for d_ in A(12):
		AI,AJ,a1=AG[d_],AH[d_],R_[d_]
		for V_ in A(d_+1):
			A8,AK=B_[V_],R_[V_]
			r_=J.sumprod(AI,A8[:6])*sa_num+J.sumprod(AJ,A8[6:])*sa_den
			for a_ in A(V_):
				ag=K_[a_+1]*r_-a1[a_]*AK[a_]
				ae=E(1,(I(ag).bit_length()+63)//64);a2=E(1,(K_[a_].bit_length()+63)//64)
				a6+=12*a2*a2+dv_wc(ae,a2);r_=ag//K_[a_]
			if V_<d_:a1[V_]=r_
			else:K_[d_+1]=r_
	a4=E(1,(K_[12].bit_length()+63)//64);ir=E(a6,6188*a4*a4)
	for(ap,aq)in((11,40),(9,10)):
		a_=1
		while a_<12:
			ir+=20;o=R_[a_];a0=B_[a_]
			for d_ in A(a_-1,-1,-1):
				z=o[d_]
				if not z:continue
				w=K_[d_+1];a2=E(1,(w.bit_length()+63)//64);ir+=8*a2+28
				if z>0:
					if(z<<1)>w:P_=((z<<1)+w)//(w<<1)
					else:continue
				elif(-z<<1)>w:P_=-(((-z<<1)+w)//(w<<1))
				else:continue
				ae=E(1,(I(z).bit_length()+64)//64);aj=E(1,(w.bit_length()+64)//64);pb=I(P_).bit_length();af=E(1,(pb+63)//64);a7=B_[d_];a8=R_[d_];ac=E(I(x_)for x_ in a7).bit_length();ah=E(1,(ac+63)//64)
				ir+=dv_wc(ae,aj)+(109 if(pb<=127 and ac<=127)else(60*af*ah+240))
				for V_ in A(d_):ir+=5*af*E(1,(I(a8[V_]).bit_length()+63)//64)+12
				ir+=5*af*a2+12
				if P_==1:
					a0[:]=K(map(L.__sub__,a0,a7))
					if d_:o[:d_]=K(map(L.__sub__,o[:d_],a8[:d_]))
				elif P_==-1:
					a0[:]=K(map(L.__add__,a0,a7))
					if d_:o[:d_]=K(map(L.__add__,o[:d_],a8[:d_]))
				else:
					a0[:]=[a0[t_]-P_*a7[t_]for t_ in A(12)]
					if d_:o[:d_]=[o[t_]-P_*a8[t_]for t_ in A(d_)]
				o[d_]=z-P_*w
			X_,f_,g_,b_=K_[a_],K_[a_-1],K_[a_+1],o[a_-1]
			a9=X_.bit_length();aa=f_.bit_length();ad=g_.bit_length();al=I(b_).bit_length()
			hx=E(1,(a9+63)//64);hf=E(1,(aa+63)//64);hg=E(1,(ad+63)//64);hb=E(1,(al+63)//64)
			ir+=15*hx*hx+5*(hf*hg+hb*hb)+20*(hx+hf+hg+hb)+40
			if aq*(f_*g_+b_*b_)<ap*X_*X_:
				B_[a_-1],B_[a_]=a0,B_[a_-1];ak=R_[a_-1]
				if a_>1:ak[:a_-1],o[:a_-1]=o[:a_-1],ak[:a_-1]
				ab=E(aa,a9,ad)
				for d_ in A(a_+1,12):
					a1=R_[d_];lv,mv=a1[a_-1],a1[a_];an=lv*b_+mv*f_;ao=lv*g_-mv*b_
					a3=I(lv).bit_length();a5=I(mv).bit_length();hl=E(1,(a3+63)//64);hm=E(1,(a5+63)//64)
					am=E(1,(I(an).bit_length()+63)//64);ai=E(1,(I(ao).bit_length()+63)//64)
					ir+=116 if(ab<=64 and E(a3,a5)<=191)else 207 if(ab<=128 and E(a3,a5)<=191)else E(44*E(hl,hm)*hx,5*(hl*hb+hm*hf+hl*hg+hm*hb)+dv_wc(am,hx)+dv_wc(ai,hx)+40)
					a1[a_-1]=an//X_;a1[a_]=ao//X_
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
	o,ir=bareiss_lll_12d_counted(E_,c['G6'],c['wa'],c['wb'])
	for D_ in o:assert M._pmul_h(I_,Y(D_[:6],C_),C_)==Y(D_[6:],C_)
	return o,ir
lattice_e_capped=lattice_e_counted
_LIVE_B0={}
def sample_with_ir(j,u=O):
	K_=ctx(u);e_=random.Random(f+j).randrange(1,K_['r']);o,ir=lattice_e_counted(K_,e_)
	G_=o[0]
	if u is O:_LIVE_B0[j]=G_
	if E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160:
		F_=ng(K_,G_)
		if F_ and M.is_ideal_primitive_oh(G_[:6],G_[6:]):return[1,1,[0],[D(100*(log2(F_)-K_['ref']))],[0,0],[D(100*s16(F_))]],ir
	return[0,0,[],[],[0,0],[]],ir
def sample(j,u=O):return sample_with_ir(j,u)[0]
def lll_eb_replay_audit(js):
	S_=load();o=S_['lll_ir'];N_=C(o);mu=B(o)/N_;a3=B((x_-mu)**2 for x_ in o)/(N_-1);sd=J.sqrt(a3)
	a4=1e-9;a1=J.log(2./a4);a0=J.sqrt(2.*a3*a1/N_)+7.*C_LLL_WC*a1/(3.*(N_-1));z=mu+a0
	a6=[];a2=[];w=[]
	for j_ in js:
		a5,ir=sample_with_ir(j_)
		a6.append(ir)
		if a5!=S_[H][j_]:a2.append(j_)
		if ir!=o[j_]:w.append(j_)
	return X(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=0.0,replayed=K(js),rec_mismatches=a2,ir_mismatches=w,n_iid=N_,wc_bound=C_LLL_WC,univ_wc_ir=40692920651,mean_ir=D(mu,1),std_ir=D(sd,1),max_ir=E(o),min_ir=j(o),delta=a4,iid_surrogate_eb_envelope_1e9=D(z,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=all(x_<=C_LLL_WC for x_ in o),ok=not a2 and not w and C_LLL_WC>=40692920651 and z<=C_LLL_EB and all(x_<=C_LLL_WC for x_ in o))
lll_cap_replay_audit=lll_eb_replay_audit
_P20=[O]
def s20_split(N_):
	if _P20[0]is O:
		pr=K(M._primes_upto(1<<20))
		def pt(arr):
			z_=K(arr)
			while C(z_)>1:z_=[z_[i_]*z_[i_+1]if i_+1<C(z_)else z_[i_]for i_ in A(0,C(z_),2)]
			return z_[0]
		_P20[0]=(pt([p_ for p_ in pr if p_<=(1<<16)]),pt([p_ for p_ in pr if p_>(1<<16)]))
	def sb(val,P_):
		E_=val;D_=J.gcd(P_,E_);F_=1
		while D_>1:
			while E_%D_==0:E_//=D_;F_*=D_
			D_=J.gcd(D_,E_)
		return log2(F_)
	return sb(N_,_P20[0][0]),sb(N_,_P20[0][1])
def prod_s20_audit(js):
	S_=load();aw=S_['s20_rows'];K_=ctx();aC=[]
	for j_ in js:
		G_=_LIVE_B0.get(j_)
		if G_ is O:
			e_=random.Random(f+j_).randrange(1,K_['r']);G_=lattice_e(K_,e_)[0]
		aJ=1 if(E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160 and M.is_ideal_primitive_oh(G_[:6],G_[6:]))else 0
		if aJ:
			N_=ng(K_,G_);aP,aQ=s20_split(N_);aK=[1,N_.bit_length(),D(100*aP),D(100*aQ)]
		else:aK=[0,0,0,0]
		if aK!=aw[j_]:aC.append(j_)
	aS=random.Random(20261206);ay=[];aH=[];aE=[];aF=[];Rs=[]
	for aR,aI,aN,aM in aw:
		if not aR:continue
		ay.append(aN/1e2);aH.append(aM/1e2);Rs.append(aS.randrange(1<<(aI-1),1<<aI))
	if _P20[0]is O:s20_split(1)
	aL,aO=_P20[0]
	def batch_sb(vals,P_):
		out_=[]
		for i_ in A(0,C(vals),64):
			ch=vals[i_:i_+64];prod_=1
			for v_ in ch:prod_*=v_
			g_=J.gcd(P_,prod_)
			for v_ in ch:
				E_=v_;D_=J.gcd(g_,E_);F_=1
				while D_>1:
					while E_%D_==0:E_//=D_;F_*=D_
					D_=J.gcd(D_,E_)
				out_.append(log2(F_))
		return out_
	aE=batch_sb(Rs,aL);aF=batch_sb(Rs,aO)
	def st(arr):n_=C(arr);mu=B(arr)/n_;return D(mu,4),D(J.sqrt(B((x_-mu)**2 for x_ in arr)/(n_-1)/n_),4)
	tp=[a_+b_ for a_,b_ in N(ay,aH)];tr=[a_+b_ for a_,b_ in N(aE,aF)]
	av={str(t_):X(prod=B(1 for x_ in tp if x_>=t_),rand=B(1 for x_ in tr if x_>=t_),ratio=D(B(1 for x_ in tp if x_>=t_)/E(1,B(1 for x_ in tr if x_>=t_)),3))for t_ in(15,25,35,45,55)}
	au,aB=st(aH);at,ax=st(aF);aG,az=st(ay);aD,aA=st(aE)
	return X(replayed=K(js),mismatches=aC,n_lattices=C(aw),n_primitive_B0=C(ay),s16_prod=[aG,az],s16_rand=[aD,aA],s16_20_prod=[au,aB],s16_20_rand=[at,ax],s16_20_ratio=D(au/E(1e-9,at),4),tail_s20_survival=av,ok=not aC and au>=.75*at and all(v_['ratio']>=.95 for v_ in av.values()))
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
	R,X,F=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');E=json.loads(R)
	if E.get('tr4'):q_=len(F)//4;F=bytes(F[k_*q_+i_]for i_ in A(q_)for k_ in A(4))
	C=E[U];K=F[:C];I=B(K)
	if name==a:
		M=F[C:C+2*I];D=0;N=[]
		for G in K:N.append([L.from_bytes(M[2*(D+A):2*(D+A)+2],b)+E['v0']for A in A(G)]);D+=G
		o={c:N}
		if'ir0'in E:
			w=F[C+2*I:C+2*I+4*C];o['lll_ir']=[L.from_bytes(w[4*A:4*A+4],b)+E['ir0']for A in A(C)]
		if's20_rows'in E:o['s20_rows']=E['s20_rows']
		return o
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
_MC={}
def matched_3g_accept_audit(u_val=-3,n_lat=300,b1_mode=V):
	global _SC;import functools as p,fd_bounds as FB;from math import floor as d,ceil,sqrt
	_sgo=bool(DESC.BOOT_2GATE_ON and DESC.BOOT_SG_ON and DESC.BOOT_SG_GATES)
	if b1_mode:N,e,r,V_,Z,s,U=12.5,37.1,84,5,96,2,101.
	elif _sgo:N,e,r,V_,Z,s,U=(13.,38.6,91,13,96,2,59.)if u_val==-3 else(16.,47.5,91,13,96,2,76.)
	else:N,e,r,V_,Z,s,U=(13.,38.6,91,13,96,2,57.5)if u_val==-3 else(16.,47.5,91,13,96,2,74.)
	_t1p=1350. if _sgo else 1320.;Q=(e-N)/Z
	gk=tuple((a,D(b/_t1p*U,2))for a,b in DESC.BOOT_SG_GATES)if _sgo else((DESC.BOOT_KM1,D(DESC.BOOT_TAU15/1320.*U,2)),(DESC.BOOT_KM,D(DESC.BOOT_TAU2/1320.*U,2)))
	gs=tuple((N+a*Q,b)for a,b in gk);W3,E3=FB.df_sg(N,e,r,V_,Z,s,U,gk);W1,E1=FB.df_sg(N,e,r,V_,Z,s,U,())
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
		ps=[a for a in A(2,k_+1)if sv[a]];_SC=[]
		for i in A(0,C(ps),256):
			ch=ps[i:i+256];pr=1
			for S_ in ch:pr*=S_
			_SC.append((pr,ch))
	AN=ctx(u_val);H_=N+s*Q;AE=N+r*Q;Ag,Ah,Ai,Aj,Ak=2.**H_,2.**N,2.**AE,2.**e,2.**U;gb=[(2.**a,2.**b)for a,b in gs];rng=random.Random(20261206+u_val);ck=(u_val,n_lat)
	if ck not in _MC:
		_l=[]
		for _ in A(n_lat):
			An=lattice_e(AN,rng.randrange(1,AN['r']));ns=[];b_=An[0]
			if E(I(a)for a in b_[:6]).bit_length()<128 and E(I(a)for a in b_[6:]).bit_length()<160:
				o_=ng(AN,b_)
				if o_ and M.is_ideal_primitive_oh(b_[:6],b_[6:]):ns.append(o_)
			_l.append((ns,[rng.randrange(E(2,L(a*.99)),L(a*1.01)+2)for a in ns]))
		_MC[ck]=_l
	o3=[];m3=[];o1=[];m1=[];c3=[];c1=[];kp=0;ng_=1+C(gs);gs_o=[0]*ng_;gs_c=[0]*ng_;kA4=cA4=u_all=u_c_all=b1o=b1c=0
	for ns,cs in _MC[ck]:
		kp+=C(ns)
		def ev(nums,is_c=0):
			nonlocal kA4,cA4,u_all,u_c_all,b1o,b1c
			Pa=1
			for b_ in nums:Pa*=b_
			ps_=[]
			for pr,ch in _SC:
				g_=J.gcd(Pa,pr)
				if g_>1:ps_+=[a for a in ch if g_%a==0]
			k3=k1=0;s3=s1=G
			for b_ in nums:
				D_=log2(b_);s3+=Aa(ceil(D_),1);s1+=Aa(ceil(D_),0);P_=rm=b_;fs=[]
				for a in ps_:
					while rm%a==0:
						rm//=a;fs.append(a)
						if a<=Ag:P_//=a
				if P_>Ak:continue
				(gs_c if is_c else gs_o)[0]+=1
				if rm>1:
					oks,fb=_fs(rm,L(Aj))
					if not oks:continue
					fs.extend(fb)
				P_=b_;qs=[b_]*C(gs);R_=S_=0;bb=0
				for a in fs:
					if a<=Ag:P_//=a
					for ix in A(C(gs)):
						if a<=gb[ix][0]:qs[ix]//=a
					if a>Aj:bb=1
					elif a>Ai:S_+=1
					elif a>Ah:R_+=1
				for ix in A(C(gs)):
					if qs[ix]<=gb[ix][1]:(gs_c if is_c else gs_o)[ix+1]+=1
					else:break
				if not bb and P_<=Ak and R_<=V_ and S_<=1:
					k1+=1
					if all(qs[ix]<=gb[ix][1]for ix in A(C(gs))):
						k3+=1
						if is_c:u_c_all+=1;cA4+=R_<=2;b1c+=S_==1
						else:u_all+=1;kA4+=R_<=2;b1o+=S_==1
			return k3,s3,k1,s1
		k3,s3,k1,s1=ev(ns,0);kc3,_,kc1,_=ev(cs,1);o3.append(k3);m3.append(s3);o1.append(k1);m1.append(s1);c3.append(kc3);c1.append(kc1)
	s3o,s3m,s1o,s1m,s3c,s1c=B(o3),B(m3),B(o1),B(m1),B(c3),B(c1);r3=s3o/E(1e-30,s3m);br=random.Random(42);_ixs=[[br.randrange(n_lat)for _ in A(n_lat)]for _ in A(2000)];bt=sorted(B(o3[ix]for ix in _s)/E(1e-30,B(m3[ix]for ix in _s))for _s in _ixs);btc=sorted(B(o3[ix]for ix in _s)/E(1,B(c3[ix]for ix in _s))for _s in _ixs);lo,hi=bt[50],bt[1949];loc,hic=btc[50],btc[1949];_ib=F/DESC.BA
	return X(u=u_val,b1_active_regime=bool(b1_mode),sampling='zero_abort_1cand_B0_only_iid_uniform_e',bootstrap='paired_lattice_ratio_resample_o_m_and_o_c',lattices=n_lat,kept=kp,LB=N,L_top=e,nA=D(AE,2),tau_last=D(gs[-1][1],2),cap_A=V_,ratio_Ltop_LB=D(e/N,3),n_gates=ng_,use_sg_obs=s3o,use_sg_ctrl=s3c,use_sg_mod=D(s3m,2),use_sg_obs_vs_mod=D(r3,4),use_sg_obs_vs_ctrl=D(s3o/E(1,s3c),4),use_sg_paired_boot_ci95=[D(lo,4),D(hi,4)],use_sg_paired_ctrl_ci95=[D(loc,4),D(hic,4)],min_ratio_req=D(_ib,4),use_1g_obs=s1o,use_1g_ctrl=s1c,use_1g_mod=D(s1m,2),ret_sg_vs_1g_obs=D(s3o/E(1,s1o),4),ret_sg_vs_1g_ctrl=D(s3c/E(1,s1c),4),ret_sg_vs_1g_mod=D(s3m/E(1e-30,s1m),4),gate_surv_obs_vs_ctrl=[D(gs_o[ix]/E(1,gs_c[ix]),3)for ix in A(ng_)],b1_hits_obs_vs_ctrl=[b1o,b1c],cap_A2_ret_obs_vs_ctrl=[D(kA4/E(1,u_all),3),D(cA4/E(1,u_c_all),3)],scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(s3o>=10 and r3>=_ib and lo>=_ib and(not b1_mode or b1o>=1)))
def prod_df_sg_bridge_audit(n_mc=4000):
	import fd_bounds as FB;from math import floor as d,log,factorial,sqrt
	a1=bool(DESC.BOOT_2GATE_ON and DESC.BOOT_SG_ON and DESC.BOOT_SG_GATES);b,n,kA,w=59.,175.,13,91;t1=1350. if a1 else 1320.;g3=tuple(DESC.BOOT_SG_GATES)if a1 else((DESC.BOOT_KM1,DESC.BOOT_TAU15),(DESC.BOOT_KM,DESC.BOOT_TAU2));o={}
	for ms in(96,192):
		sc=ms//96;W,E_=FB.df_sg(b,n,w*sc,kA,ms,2*sc,t1,tuple((k*sc,t)for k,t in g3))
		o[ms]={m:B(v*(M.rho((m-k*b-ix*E_+DESC.BOOT_ALPHA_G)/b)if m-k*b-ix*E_+DESC.BOOT_ALPHA_G>0 else F)for k,ar in W.items()for ix,v in T(ar[:E(0,j(C(ar)-1,d((m-k*E_-k*b)/E_))+1)])if v)for m in(1800,1850,1900)}
	z=X(params=X(LB=b,L_top=n,cap_A=kA,r_mid=w,tau1=t1,n_gates=1+C(g3),boot_alpha_g=DESC.BOOT_ALPHA_G),df96_over_df192={str(m):D(o[96][m]/o[192][m],5)for m in(1800,1850,1900)})
	ok=all(o[96][m]<o[192][m]for m in(1800,1850,1900))
	if n_mc>0:
		a7=log(n/b);nA=b+w*(n-b)/96.;a5=b+2*(n-b)/96.;gc=[(b+k*(n-b)/96.,t)for k,t in g3];wt=[a7**k/factorial(k)for k in A(kA+2)];rn=n/b;a6=random.Random(20261206);s3={m:G for m in(1800,1850,1900)};a3={m:G for m in(1800,1850,1900)};s1={m:G for m in(1800,1850,1900)}
		for _ in A(n_mc):
			xs=[b*(rn**a6.random())for _ in A(kA+1)]
			for K_ in A(kA+2):
				a0=xs[:K_];nb=B(1 for x in a0 if x>nA)
				if nb>1 or K_-nb>kA:continue
				if B(x for x in a0 if x>a5)>t1:continue
				a4=all(B(x for x in a0 if x>c_)<=t_ for c_,t_ in gc);sx=B(a0);wk=wt[K_]
				for m in(1800,1850,1900):
					rm=m-sx+DESC.BOOT_ALPHA_G;v=wk*(M.rho(rm/b)if rm>0 else F);s1[m]+=v
					if a4:s3[m]+=v;a3[m]+=v*v
		mc={}
		for m in(1800,1850,1900):
			mu=s3[m]/n_mc;se=sqrt(E(G,a3[m]/n_mc-mu*mu)/n_mc);a2=mu/o[96][m];mc[str(m)]=X(cont_over_df96=D(a2,3),se_rel=D(se/mu,4),cont_sg_over_1g=D(mu/(s1[m]/n_mc),4));ok&=a2>=1.75
		z['cont_mc']=mc;z['n_mc']=n_mc
	z['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';z['ok']=bool(ok);return z
