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
def bareiss_lll_12d_counted(B_,G6,sa_num,sa_den,sched=((11,40),(9,10))):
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
	for(A0_,A1_)in sched:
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
def lll_pair_b2_eb_audit(js=(0,1,2,3)):
	import v20_lat_b2 as V20
	S_=load();pr_all=S_['pair_ir'];b2_all=S_['b2_ir'];G6=ctx()['G6'];I6=[[1 if i_==j_ else 0 for j_ in A(6)]for i_ in A(6)]
	SP=((9,32),(5,16),(3,8),(7,16),(1,2),(5,8),(11,16),(3,4));SB2=((5,16),(3,8),(1,2),(5,8),(3,4),(7,8),(24,25))
	AE=M.load_witnesses();sq_l=AE['sq_witnesses']if'sq_witnesses'in AE else K(AE.values())[0];BQs=[]
	for idx in(18,23):
		_,sR,sRh,sRy=sq_l[idx];Rv,Rh,Ry=M.b62d(sR),M.b62d(sRh),M.b62d(sRy);i3=pow(3,-1,Rv);Kv=[1]
		for _ in A(5):Kv.append(Kv[-1]*Rh%Rv)
		Uv=[B(M.ZK_NUM[d_][k_]*Kv[k_]for k_ in A(6))*i3%Rv for d_ in A(6)];Vv=Uv+[-Ry*x_%Rv for x_ in Uv];cv=pow(Vv[0],-1,Rv)
		Lv=[[Rv if c_==0 else 0 for c_ in A(12)]]+[[(-Vv[w_]*cv%Rv)-(Rv if(-Vv[w_]*cv%Rv)>Rv//2 else 0)if c_==0 else(1 if c_==w_ else 0)for c_ in A(12)]for w_ in A(1,12)]
		G1,_=DESC.bareiss_lll_12d(Lv,G6,1,1,True,11,40);G2,_=DESC.bareiss_lll_12d(G1,G6,1,1,True,9,10);BQs.append(G2)
	def evp(cs,x_,m_):
		r_=0
		for c_ in reversed(cs):r_=(r_*x_+c_)%m_
		return r_
	def pmul(a_,b_,m_,f_):
		d_=C(f_)-1;r_=[0]*(C(a_)+C(b_)-1)
		for i_,x_ in T(a_):
			if x_:
				for j_,y_ in T(b_):r_[i_+j_]=(r_[i_+j_]+x_*y_)%m_
		for i_ in A(C(r_)-1,d_-1,-1):
			c_=r_[i_]
			if c_:
				for j_ in A(d_):r_[i_-d_+j_]=(r_[i_-d_+j_]-c_*f_[j_])%m_
		return r_[:d_]
	def ppow(b_,e_,m_,f_):
		d_=C(f_)-1;r_=[1]+[0]*(d_-1);bb=b_[:]+[0]*(d_-C(b_))
		while e_>0:
			if e_&1:r_=pmul(r_,bb,m_,f_)
			e_>>=1
			if e_:bb=pmul(bb,bb,m_,f_)
		return r_
	def smp(rng,lo_,hi_,sd_):
		sp_=(hi_-lo_)//2;lo_o=lo_|1
		while 1:
			Bv=lo_o+2*rng.randrange(sp_)
			if sd_=='g':
				if Bv&7 not in(1,3)or not M._isp(Bv):continue
			elif not M._isp(Bv):continue
			Gv=M._ppow_h([0,1,0,0,0,0],Bv,Bv);Gv[1]=(Gv[1]-1)%Bv;Pv=M.H_COEFFS if not any(Gv)else M._pgcd(Gv,M.H_COEFFS,Bv)
			if C(Pv)<=1:continue
			Qv=M._roots_mod(Pv,Bv)
			if not Qv:continue
			Iv=[]
			if sd_=='g':
				for Rv in Qv:
					Xv=evp(M.W_COEFFS,Rv,Bv);Sv=-((M.U_BN254+1)%Bv*Xv+2)%Bv
					if Sv!=0:
						Ev=V20._sqrt_mod(pow(Sv,-1,Bv),Bv)
						if Ev>0:Iv.append((Rv,Ev));Iv.append((Rv,Bv-Ev))
			else:
				for Rv in Qv:
					f4=[evp(M.F_REC_COEFFS[2*k_],Rv,Bv)for k_ in A(5)];xp=ppow([0,1,0,0],Bv,Bv,f4);xp[1]=(xp[1]-1)%Bv
					while C(xp)>1 and xp[-1]==0:xp.pop()
					g4=f4 if(C(xp)==1 and xp[0]==0)else M._pgcd(xp,f4,Bv)
					if C(g4)<=1:continue
					for uv in M._roots_mod(g4,Bv):
						if uv!=0:
							Ev=V20._sqrt_mod(uv,Bv)
							if Ev>0:Iv.append((Rv,Ev));Iv.append((Rv,Bv-Ev))
			if Iv:
				Tv,Zv=rng.choice(Iv);av=pow(3,-1,Bv);Kv=[1]
				for _ in A(5):Kv.append(Kv[-1]*Tv%Bv)
				Uv=[B(M.ZK_NUM[d_][k_]*Kv[k_]for k_ in A(6))*av%Bv for d_ in A(6)];Vv=Uv+[-Zv*x_%Bv for x_ in Uv]
				if Vv[0]==0:continue
				cv=pow(Vv[0],-1,Bv);Lv=[[Bv if c_==0 else 0 for c_ in A(12)]]+[[(-Vv[w_]*cv%Bv)-(Bv if(-Vv[w_]*cv%Bv)>Bv//2 else 0)if c_==0 else(1 if c_==w_ else 0)for c_ in A(12)]for w_ in A(1,12)]
				return Bv,Vv,Lv
	pr_mis=[];b2_mis=[];hi_p=(1<<59)-1;lo_p=1<<58;hi_b=L(2.**63.5);lo_b=L(2.**62.5)
	for j_ in js:
		Bv,Vv,_=smp(random.Random(202612081+j_),lo_p,hi_p,'g'if(j_&1)==0 else'f')
		BQ=BQs[(j_>>1)&1];cv=[B(Vv[k_]*BQ[i_][k_]for k_ in A(12))%Bv for i_ in A(12)];pv=next(i_ for i_ in A(12)if cv[i_]!=0)
		if pv!=0:cv[0],cv[pv]=cv[pv],cv[0]
		iv=pow(cv[0],-1,Bv);Lp=[[Bv if c_==0 else 0 for c_ in A(12)]]+[[(-cv[w_]*iv%Bv)-(Bv if(-cv[w_]*iv%Bv)>Bv//2 else 0)if c_==0 else(1 if c_==w_ else 0)for c_ in A(12)]for w_ in A(1,12)]
		_,ir_p=bareiss_lll_12d_counted(Lp,I6,1,1,SP)
		if ir_p+13828!=pr_all[j_]:pr_mis.append(j_)
		_,_,Lb=smp(random.Random(202612082+j_),lo_b,hi_b,'g')
		_,ir_b=bareiss_lll_12d_counted(Lb,G6,1764,1000,SB2)
		if ir_b!=b2_all[j_]:b2_mis.append(j_)
	def st_eb(arr,wc,univ_wc,charged):
		n_=C(arr);mu=B(arr)/n_;var=B((x_-mu)**2 for x_ in arr)/(n_-1);sd=J.sqrt(var);ln2d=J.log(2e9)
		ub=mu+J.sqrt(2.*var*ln2d/n_)+7.*wc*ln2d/(3.*(n_-1))
		return X(n_samples=n_,wc_bound=wc,univ_wc_ir=univ_wc,mean_ir=D(mu,1),std_ir=D(sd,1),min_ir=j(arr),max_ir=E(arr),iid_surrogate_eb_envelope_1e9=D(ub,1),charged_eb=charged,all_below_wc=all(x_<=wc for x_ in arr),ok=wc>=univ_wc and ub<=charged and all(x_<=wc for x_ in arr))
	ps_st=st_eb(pr_all,11640000,11630688,L(DESC.DESCBK_NEW['PAIR_SETUP']))
	b2_st=st_eb(b2_all,252000000,250685918,L(M.C_LAT_LLL))
	return X(mode='zero_abort_uncapped_bareiss_top1b_real_ideals',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=0.0,replayed=K(js),pair_mismatches=pr_mis,b2_mismatches=b2_mis,pair_setup=ps_st,lat_b2_lll=b2_st,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',ok=not pr_mis and not b2_mis and ps_st['ok']and b2_st['ok'])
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
	S_=load();rows=S_['s20_rows'];K_=ctx();mis=[]
	for j_ in js:
		G_=_LIVE_B0.get(j_)
		if G_ is O:
			e_=random.Random(f+j_).randrange(1,K_['r']);G_=lattice_e(K_,e_)[0]
		prim=1 if(E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160 and M.is_ideal_primitive_oh(G_[:6],G_[6:]))else 0
		if prim:
			N_=ng(K_,G_);b16,b20=s20_split(N_);got=[1,N_.bit_length(),D(100*b16),D(100*b20)]
		else:got=[0,0,0,0]
		if got!=rows[j_]:mis.append(j_)
	rng=random.Random(20261206);p16=[];p20=[];r16=[];r20=[];Rs=[]
	for pr_,bl_,b16_,b20_ in rows:
		if not pr_:continue
		p16.append(b16_/1e2);p20.append(b20_/1e2);Rs.append(rng.randrange(1<<(bl_-1),1<<bl_))
	if _P20[0]is O:s20_split(1)
	P16_,P20_=_P20[0]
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
	r16=batch_sb(Rs,P16_);r20=batch_sb(Rs,P20_)
	def st(arr):n_=C(arr);mu=B(arr)/n_;return D(mu,4),D(J.sqrt(B((x_-mu)**2 for x_ in arr)/(n_-1)/n_),4)
	tp=[a_+b_ for a_,b_ in N(p16,p20)];tr=[a_+b_ for a_,b_ in N(r16,r20)]
	tails={str(t_):X(prod=B(1 for x_ in tp if x_>=t_),rand=B(1 for x_ in tr if x_>=t_),ratio=D(B(1 for x_ in tp if x_>=t_)/E(1,B(1 for x_ in tr if x_>=t_)),3))for t_ in(15,25,35,45,55)}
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
		out_={c:N}
		if'ir0'in E:
			ir_raw=F[C+2*I:C+2*I+4*C];out_['lll_ir']=[L.from_bytes(ir_raw[4*A:4*A+4],b)+E['ir0']for A in A(C)]
		if'pr0'in E:
			of_=C+2*I+4*C;p0=F[of_:of_+3*C];b0=F[of_+3*C:of_+6*C]
			out_['pair_ir']=[E['pr0']+(p0[i_]|(p0[C+i_]<<8)|(p0[2*C+i_]<<16))for i_ in A(C)]
			out_['b2_ir']=[E['b20']+(b0[i_]|(b0[C+i_]<<8)|(b0[2*C+i_]<<16))for i_ in A(C)]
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
		if'pair_ir'in D_:A['pair_ir']=D_['pair_ir'];A['b2_ir']=D_['b2_ir']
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
def matched_3g_accept_audit(u_val=-3,n_lat=300):
	global _SC;import functools as p,fd_bounds as FB;from math import floor as d,ceil,sqrt
	N,e,r,V,Z,s,U=(13.,38.6,91,13,96,2,57.5)if u_val==-3 else(16.,47.5,91,13,96,2,74.)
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
		ps=[a for a in A(2,k_+1)if sv[a]];_SC=[]
		for i in A(0,C(ps),256):
			ch=ps[i:i+256];pr=1
			for S_ in ch:pr*=S_
			_SC.append((pr,ch))
	AN=ctx(u_val);H_=N+s*Q;AE=N+r*Q;Ag,Ah,Ai,Aj,Ak=2.**H_,2.**N,2.**AE,2.**e,2.**U;gb=[(2.**a,2.**b)for a,b in gs];rng=random.Random(20261206+u_val);o3=[];m3=[];o1=[];m1=[];c3=[];c1=[];kp=0
	for _ in A(n_lat):
		An=lattice_e(AN,rng.randrange(1,AN['r']));ns=[];b_=An[0]
		if E(I(a)for a in b_[:6]).bit_length()<128 and E(I(a)for a in b_[6:]).bit_length()<160:
			o_=ng(AN,b_)
			if o_ and M.is_ideal_primitive_oh(b_[:6],b_[6:]):ns.append(o_)
		kp+=C(ns)
		def ev(nums):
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
				if not bb and P_<=Ak and R_<=V and S_<=1:
					k1+=1
					if all(qs[ix]<=gb[ix][1]for ix in A(C(gs))):k3+=1
			return k3,s3,k1,s1
		k3,s3,k1,s1=ev(ns);kc3,_,kc1,_=ev([rng.randrange(E(2,L(a*.99)),L(a*1.01)+2)for a in ns]);o3.append(k3);m3.append(s3);o1.append(k1);m1.append(s1);c3.append(kc3);c1.append(kc1)
	s3o,s3m,s1o,s1m,s3c,s1c=B(o3),B(m3),B(o1),B(m1),B(c3),B(c1);r3=s3o/E(1e-30,s3m);br=random.Random(42);_ixs=[[br.randrange(n_lat)for _ in A(n_lat)]for _ in A(2000)];bt=sorted(B(o3[ix]for ix in _s)/E(1e-30,B(m3[ix]for ix in _s))for _s in _ixs);btc=sorted(B(o3[ix]for ix in _s)/E(1,B(c3[ix]for ix in _s))for _s in _ixs);lo,hi=bt[50],bt[1949];loc,hic=btc[50],btc[1949];_ib=F/DESC.BA
	return X(u=u_val,sampling='zero_abort_1cand_B0_only_iid_uniform_e',bootstrap='paired_lattice_ratio_resample_o3_m3_and_o3_c3',lattices=n_lat,kept=kp,LB=N,L_top=e,cap_A=V,ratio_Ltop_LB=D(e/N,3),n_gates=1+C(gs),use_3g_obs=s3o,use_3g_ctrl=s3c,use_3g_mod=D(s3m,2),use_3g_obs_vs_mod=D(r3,4),use_3g_obs_vs_ctrl=D(s3o/E(1,s3c),4),use_3g_paired_boot_ci95=[D(lo,4),D(hi,4)],use_3g_paired_ctrl_ci95=[D(loc,4),D(hic,4)],min_ratio_req=D(_ib,4),use_1g_obs=s1o,use_1g_ctrl=s1c,use_1g_mod=D(s1m,2),ret_3g_vs_1g_obs=D(s3o/E(1,s1o),4),ret_3g_vs_1g_ctrl=D(s3c/E(1,s1c),4),ret_3g_vs_1g_mod=D(s3m/E(1e-30,s1m),4),scope='miniature_structural_corroboration_only_prod_transfer_via_declared_H1_and_H_EB1',ok=bool(s3o>=10 and r3>=_ib and lo>=_ib))
def prod_df_sg_bridge_audit(n_mc=4000):
	import fd_bounds as FB;from math import floor as d,log,factorial,sqrt
	b,n,kA,r_mid,t1=59.,175.,13,91,1320.;g3=((DESC.BOOT_KM1,DESC.BOOT_TAU15),(DESC.BOOT_KM,DESC.BOOT_TAU2));ms_r={}
	for ms in(96,192):
		sc=ms//96;W,E_=FB.df_sg(b,n,r_mid*sc,kA,ms,2*sc,t1,tuple((k*sc,t)for k,t in g3))
		ms_r[ms]={m:B(v*(M.rho((m-k*b-ix*E_+DESC.BOOT_ALPHA_G)/b)if m-k*b-ix*E_+DESC.BOOT_ALPHA_G>0 else F)for k,ar in W.items()for ix,v in T(ar[:E(0,j(C(ar)-1,d((m-k*E_-k*b)/E_))+1)])if v)for m in(1800,1850,1900)}
	out=X(params=X(LB=b,L_top=n,cap_A=kA,r_mid=r_mid,tau1=t1,n_gates=3,boot_alpha_g=DESC.BOOT_ALPHA_G),df96_over_df192={str(m):D(ms_r[96][m]/ms_r[192][m],5)for m in(1800,1850,1900)})
	ok=all(ms_r[96][m]<ms_r[192][m]for m in(1800,1850,1900))
	if n_mc>0:
		Lam=log(n/b);nA=b+r_mid*(n-b)/96.;xea=b+2*(n-b)/96.;gc=[(b+k*(n-b)/96.,t)for k,t in g3];wt=[Lam**k/factorial(k)for k in A(kA+2)];rn=n/b;rng=random.Random(20261206);s3={m:G for m in(1800,1850,1900)};s3q={m:G for m in(1800,1850,1900)};s1={m:G for m in(1800,1850,1900)}
		for _ in A(n_mc):
			xs=[b*(rn**rng.random())for _ in A(kA+1)]
			for K_ in A(kA+2):
				sub=xs[:K_];nb=B(1 for x in sub if x>nA)
				if nb>1 or K_-nb>kA:continue
				if B(x for x in sub if x>xea)>t1:continue
				ok3=all(B(x for x in sub if x>c_)<=t_ for c_,t_ in gc);sx=B(sub);wk=wt[K_]
				for m in(1800,1850,1900):
					rm=m-sx+DESC.BOOT_ALPHA_G;v=wk*(M.rho(rm/b)if rm>0 else F);s1[m]+=v
					if ok3:s3[m]+=v;s3q[m]+=v*v
		mc={}
		for m in(1800,1850,1900):
			mu=s3[m]/n_mc;se=sqrt(E(G,s3q[m]/n_mc-mu*mu)/n_mc);rat=mu/ms_r[96][m];mc[str(m)]=X(cont_over_df96=D(rat,3),se_rel=D(se/mu,4),cont_3g_over_1g=D(mu/(s1[m]/n_mc),4));ok&=rat>=1.75
		out['cont_mc']=mc;out['n_mc']=n_mc
	out['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';out['ok']=bool(ok);return out
