A1=b'\x00\x00'
d='seed0'
c='s16'
b='little'
a='boot_s16.b85'
A0=bytearray
V='n'
U=False
n=set
X=dict
N=zip
T=enumerate
J='rec'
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
import base64 as e,json,lzma,math as H,random
from math import log2,ceil,floor
from pathlib import Path
from fractions import Fraction as Fr
import model_bn254_v6 as M,verify_bn254_v6 as VER,descent_bn254_v6 as DESC
f=20261130
W=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]]
P=[[0x13482b02e61085c8075c496b702953db8adb7d3406418007134e068338224da0,0x6f4f657a5d7d146a56a61a06011ee7443242e98d5dbde5a98c00952f77534c8,0x1a5a1b16367b977b2b01214f4018db8cedf9ebbf96c0bf4830bce5241e9af460,0x1f404dd1e5b65a1532934f7fcb09469589466a249aad1e9fc1e272dc09a5120e,0x2ef6ac4e331c03e9864bc9e7cebc0f061761dfef57875e074a8ad1c7ff506ac5,0x10ffb558754f7da7cd6107c7883f9ecf13ced8c611ff6d6e69d96d2ce4f8cd59],[0xa197ee65f48459da3dfdc12fae53f5965880ad4087e407ce118bac14f75fe38,0x16efb7210e98f80f88c5eae967b5491aa15931bbfee9e7cd8c6c03a57b51d218,0xb7ce411b9d0f2a9a9e636a7afe08d25625e807cc6de2ef147e9d1c8b0db2139,0x10761b9d6a5cfadd2f4e6f1db3afcaab25e9b2f5376ef8a44c81afd86b773bfe,0x17eb64652a8b4fd40a590d99908f4bcc97d050c934b447a1c9ce90f3730d46a0,0x18368a88b76285239e2274abe3f65a8410557f8de9928d5e846d1703c377fc69]]
R={}
def ctx(u=O,full=U):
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
	Y=M.build_exact_int_geom(M.load_data()['t4_geom'])[0];Q=Fr(0xa8ccdee3ccdbd36d*I(u),M.U_BN254);S=X(u=u,p=A,r=E,pw=G,gg=D,G6=Y,i3=pow(3,-1,A),ref=6*log2(A)+6*log2(I(u)),wa=Q.numerator,wb=Q.denominator)
	if not C:R[u]=S
	return S
def lattice(c,j):return lattice_e(c,random.Random(f+j).randrange(1,c['r']))
def lattice_e(c,e):
	C=c['p'];G,K=M._pmul_h,M._pinv_h;L=M.ZK_NUM;H=c['pw'](c['gg'],e);I=G(H[1],K(H[0],C),C);E=[[C if A==6+B else 0 for A in A(12)]for B in A(6)]
	for J in A(6):
		N=G(I,[A*c['i3']%C for A in L[J]],C);D=[1 if A==J else 0 for A in A(6)]
		for O in A(6):F=B(W[O][A]*N[A]for A in A(6))%C;D.append(F-C if F>C//2 else F)
		E.append(D)
	DESC.bareiss_lll_12d(E,c['G6'],c['wa'],c['wb'],U,11,40,(9,10))
	for D in E:assert M._pmul_h(I,Y(D[:6],C),C)==Y(D[6:],C)
	return E
def Y(v,p):return[B(v[A]*M.ZK_NUM[A][C]for A in A(6))*pow(3,-1,p)%p for C in A(6)]
def cands(B):return[B[A]for A in A(12)]+[[A+E*B for(A,B)in N(B[C],B[D])]for C in A(12)for D in A(C+1,12)for E in(1,-1)]
def ng(c,v):D=M.ZK_NUM;Z=c['u']+1;p=tuple(B(v[k]*D[k][j]for k in A(6))for j in A(6));q=tuple(B(v[6+k]*D[k][j]for k in A(6))for j in A(6));G=M._mh_sq(p);K=M._mh_w(G);L=M._mh_sq(q);return M._b2_norm((Z*K[0]+2*G[0]+L[0],Z*K[1]+2*G[1]+L[1],Z*K[2]+2*G[2]+L[2],Z*K[3]+2*G[3]+L[3],Z*K[4]+2*G[4]+L[4],Z*K[5]+2*G[5]+L[5]))//729
Q=[O]
def s16(N):
	if Q[0]is O:
		B=K(M._primes_upto(1<<16))
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		Q[0]=B[0]
	E=N;D=H.gcd(Q[0],E);F=1
	while D>1:
		while E%D==0:E//=D;F*=D
		D=H.gcd(D,E)
	return log2(F)
def sample(j,u=O,need_s16=True):
	K0=ctx(u);Sn=n();B0=[];O0=0;T0=DESC.Br+DESC.LOG2U6 if u is O else K0['ref']
	for(R0,G0)in T(cands(lattice(K0,j))):
		if E(I(A)for A in G0[:6]).bit_length()>=128 or E(I(A)for A in G0[6:]).bit_length()>=160:continue
		F0=ng(K0,G0)
		if F0==0:continue
		S0=F0 not in Sn;Sn.add(F0)
		if not S0:continue
		if not M.is_ideal_primitive_oh(G0[:6],G0[6:]):continue
		O0+=1;B0.append((R0,L(D(100*(log2(F0)-T0))),L(D(100*s16(F0)))if need_s16 else 0,F0))
	return[C(Sn),O0,[A[0]for A in B0],[A[1]for A in B0],[0,0],[A[2]for A in B0]if need_s16 else[]]
def gate_norm_bits():
	F=[[Fr(A,3)for A in A]for A in M.ZK_NUM]
	def J(a,b):
		B=[Fr(0)]*11
		for F in A(6):
			for C in A(6):B[F+C]+=a[F]*b[C]
		for E in A(10,5,-1):
			G=B[E]
			if G:
				for C in A(6):B[E-6+C]-=G*M.H_COEFFS[C]
				B[E]=Fr(0)
		return B[:6]
	G=lambda q:[L(B(W[C][A]*(3*q[A])for A in A(6)))//3 for C in A(6)];C=[[G(J(F[B],F[A]))for A in A(6)]for B in A(6)];K=E(B(I(C[B][E][D])for B in A(6)for E in A(6))for D in A(6));N=H.sqrt(E(B(B(I(C[A][D][E])for A in A(6))**2 for E in A(6))for D in A(6)));O=G([Fr(A)for A in M.W_COEFFS]);P=E(B(I(B(O[A]*C[A][E][D]for A in A(6)))for E in A(6))for D in A(6));return 6.*(log2(N)+log2(((M.U_BN254+1)*P+2.)*2.**256+2.**320)+log2(K))
S=[O]
_EV=[O]
def load_evidence():
	if _EV[0]is O:_EV[0]=json.loads(lzma.decompress(e.b85decode((Path(__file__).resolve().parent/a).read_bytes())))
	return _EV[0]
def load():
	if S[0]is O:
		raw=lzma.decompress(e.b85decode((Path(__file__).resolve().parent/'boot_dp.b85').read_bytes()))
		R0,_,F0=raw.partition(b'\n');hd=json.loads(R0);n_tot=hd['n'];nf=hd['n_full'];m0=hd['m0'];s0=hd['s0'];mab=hd['max_ab']
		ks=K(F0[:n_tot]);pos=n_tot;T0=DESC.Br+DESC.LOG2U6;rec=[]
		k_full=B(ks[:nf])
		idx_bytes=F0[pos:pos+k_full];pos+=k_full
		m_bytes=F0[pos:pos+2*k_full];pos+=2*k_full
		s_bytes=F0[pos:pos+2*k_full];pos+=2*k_full
		off=0
		for j in A(nf):
			kj=ks[j];prev=0;idxs=[]
			for dv in idx_bytes[off:off+kj]:prev+=dv;idxs.append(prev)
			ms=[L.from_bytes(m_bytes[2*(off+t):2*(off+t)+2],b)+m0 for t in A(kj)]
			ss=[L.from_bytes(s_bytes[2*(off+t):2*(off+t)+2],b)+s0 for t in A(kj)]
			rec.append([mab[j][0],mab[j][1],idxs,ms,[0,0],ss]);off+=kj
		LUT=[L(D((((cf&127)+1680-(1. if(cf&128)else .5))-T0)*1e2))for cf in A(256)]
		for j in A(nf,n_tot):
			kj=ks[j];rec.append([0,0,[],[LUT[cf]for cf in F0[pos:pos+kj]],[0,0],[]]);pos+=kj
		assert pos==C(F0)
		S[0]={d:hd[d],V:n_tot,'n_full':nf,J:rec}
	return S[0]
def replay(js,full=U):
	if full:ctx(full=True)
	B0=load();nf=B0['n_full'];T0=DESC.Br+DESC.LOG2U6;mism=[]
	for j in js:
		rec=B0[J][j];got=sample(j,need_s16=(j<nf))
		if j<nf:
			if got[2]!=rec[2]or got[3]!=rec[3]or got[5]!=rec[5]:mism.append(j)
		else:
			g_cf=sorted((ceil(T0+x/1e2+.005),floor(T0+x/1e2-.005))for x in got[3])
			r_cf=sorted((ceil(T0+x/1e2+.005),floor(T0+x/1e2-.005))for x in rec[3])
			if g_cf!=r_cf:mism.append(j)
	return X(replayed=K(js),mismatches=mism,generator_recomputed=full,n_lattices_total=B0[V],n_full_lattices=nf,ok=not mism)
def alpha16(S=O):
	S=S or load();Sf=[A for A in S[J]if A[5]];L0=[B(A[5])/1e2 for A in Sf];F0=[C(A[5])for A in Sf];A0=C(L0);I0=B(L0)/B(F0);R0=B(F0)/A0;T0=H.sqrt(B((A-I0*B)**2 for(A,B)in N(L0,F0))/(A0-1)/A0)/R0;O0=B(log2(A)/(A-1)for A in M._primes_upto(1<<16));ev=load_evidence()['heb1_prod_1024']
	return X(kept_full=B(F0),lattices_full=A0,lattices_total=S[V],kept_total=ev['n_norms'],mean_kept=D(ev['n_norms']/ev['n_lat'],3),mean_s16_full64=D(I0,4),se_lattice_full64=D(T0,4),e_uniform=D(O0,4),alpha_emp_full64=D(O0-I0,4),mean_s16_1024=ev['b16_prod_mean'],mean_b20_1024=ev['b20_prod_mean'],mean_b20_ctrl_1024=ev['b20_ctrl_mean'],alpha_emp_1024=D(O0-ev['b16_prod_mean'],4))
def _bmod(P,xs):
	if not xs:return[]
	t=[xs]
	while C(xs)>1:xs=[xs[i]*xs[i+1]if i+1<C(xs)else xs[i]for i in A(0,C(xs),2)];t.append(xs)
	r=[P%t[-1][0]]
	for v in t[-2::-1]:r=[r[i>>1]%b for(i,b)in T(v)]
	return r
_RMC={}
def rough_med_audit(js=O,max_p=1<<20,seed=O,n_lat=4):
	if js is O:js=random.Random(seed if seed is not O else 20261120).sample(A(1024),n_lat)
	Q=max_p
	if Q not in _RMC:
		P=A0(b'\x01')*(Q+1);P[:2]=A1
		for k in A(2,L(Q**.5)+1):
			if P[k]:P[k*k::k]=b'\x00'*((Q-k*k)//k+1)
		W=[k for k in A((1<<16)+1,Q+1)if P[k]];J=K(W)
		while C(J)>1:J=[J[k]*J[k+1]if k+1<C(J)else J[k]for k in A(0,C(J),2)]
		c=B(log2(k)/(k-F)for k in W);d=F
		for Y in W:d*=(F-F/Y)/(F-Y**.08/Y)
		_RMC[Q]=(J[0],c,d)
	i,c,d=_RMC[Q];e=ctx();R=[];Z=[];a=0;f=G
	for j in js:
		k=lattice(e,j);g=n();Us=[]
		for S in cands(k):
			if E(I(k0)for k0 in S[:6]).bit_length()>=128 or E(I(k0)for k0 in S[6:]).bit_length()>=160:continue
			U=ng(e,S)
			if U and U not in g:
				g.add(U)
				if M.is_ideal_primitive_oh(S[:6],S[6:]):Us.append(U)
		Os=[]
		for(V,rm)in zip(Us,_bmod(i,Us)):
			P=H.gcd(rm,V);h=1
			while P>1:
				while V%P==0:V//=P;h*=P
				P=H.gcd(P,V)
			Os.append(log2(h))
		a+=C(Os);f+=B(Os);R.append(B(Os)/C(Os));Z.append(B(2.**(.08*k0)for k0 in Os)/C(Os))
	b=f/a;m=H.sqrt(B((k0-b)**2 for k0 in R)/(C(R)-1)/C(R))if C(R)>1 else G;return X(lattices=K(js),kept_norms=a,band_bits=[16,L(D(log2(Q)))],mean=D(b,4),se=D(m,4),e_unif=D(c,4),alpha_med=D(c-b,4),moment_008_ratio=D(B(Z)/C(Z)/d,4),ok=True)
def joint_ea_mini_audit(u_val=-3,n_lat=40,seed=O):
	c=u_val;import functools as A2;from math import log1p as A3,floor as o,ceil,sqrt;J,d,p,U,Y,q,W=(14.,2e1,72,4,96,16,64.)if c==-3 else(17.,23.,72,5,96,16,78.)
	def Z(a,b):
		A=[G]*(C(a)+C(b)-1)
		for(D,B)in T(a):
			if B:
				for(E,F)in T(b):A[D+E]+=B*F
		return A
	P=(d-J)/Y;r=[A3(P/(J+A*P))for A in A(Y)];AK=[r[A]if A<q else G for A in A(Y)];AL=[r[A]if q<=A<p else G for A in A(Y)];AM=[r[A]if A>=p else G for A in A(Y)];s=[[F]];e=[[F]]
	for V in A(1,U+1):s.append([A/V for A in Z(s[-1],AK)]);e.append([A/V for A in Z(e[-1],AL)])
	A4={}
	for N in A(U+2):
		t=o((W+1e-09-N*J)/P-N)
		if t<0:continue
		A5=e[N][:t+1]if N<=U else[];a=Z(e[N-1],AM)[:t+1]if N>=1 else[]
		for f in A(U-N+2):
			Q=K(A5)if A5 and f<=U-N else[]
			if a and f<=U-N+1:
				if not Q:Q=K(a)
				else:AN=E(C(Q),C(a));Q=[(Q[A]if A<C(Q)else G)+(a[A]if A<C(a)else G)for A in A(AN)]
			if not Q or not any(Q):continue
			u=Z(s[f],Q);g=A4.setdefault(f+N,[])
			if C(g)<C(u):g.extend([G]*(C(u)-C(g)))
			for(h,AO)in T(u):g[h]+=AO
	R=J+q*P;A6=J+p*P
	@A2.lru_cache(O)
	def AP(m):
		E=G
		for(D,H)in A4.items():
			I=min(C(H)-1,o((m-D*P-D*J)/P))+1
			if I<=0:continue
			E+=B(H[A]*(M.rho((m-D*J-A*P)/J)if m-D*J-A*P>0 else F)for A in A(I))
		return E
	A7=96;i=(W-R)/A7;AQ=[A3(i/(R+A*i))for A in A(A7)];v=[F];A8=[]
	for V in A(1,L(W//R)+1):v=[A/V for A in Z(v,AQ)];A8.append([(A,B)for(A,B)in T(v)if B and V*R+A*i<=W+1e-09])
	@A2.lru_cache(O)
	def AR(m):
		A=M.rho(m/R)if m>0 else F
		for(B,H)in T(A8,1):
			C=G
			for(I,J)in H:D=E(m-B*R-(I+B)*i,G)/R;C+=J*(F if D<=F else M.rho(D))
			A+=C
		return min(F,A)
	AT,AU,AV,AW,AX=L(round(2.**R)),L(round(2.**J)),L(round(2.**A6)),L(round(2.**d)),2.**W
	ps_ea=M._primes_upto(AT);Q_ea=K(ps_ea)
	while C(Q_ea)>1:Q_ea=[Q_ea[k]*Q_ea[k+1]if k+1<C(Q_ea)else Q_ea[k]for k in A(0,C(Q_ea),2)]
	P_ea=Q_ea[0];Q_fb=[k for k in ps_ea if k<=AU]
	while C(Q_fb)>1:Q_fb=[Q_fb[k]*Q_fb[k+1]if k+1<C(Q_fb)else Q_fb[k]for k in A(0,C(Q_fb),2)]
	P_fb=Q_fb[0]
	AD=ctx(c);AS=random.Random((20261123 if seed is O else seed)+c)
	def AE(nums,rems):
		I0=J0=0;K0=L0=G
		for(B0,rm)in zip(nums,rems):
			m0=log2(B0);K0+=AR(o(m0));L0+=AP(ceil(m0));N0=B0;g0=H.gcd(N0,rm)
			while g0>1:N0//=g0;g0=H.gcd(N0,g0)
			if N0<=AX:
				I0+=1;st=[N0]if N0>1 else[];facs=[];ok=True
				while st:
					x0=st.pop()
					if x0<=1:continue
					if M._isp(x0):
						if x0>AW:ok=False;break
						facs.append(x0)
					else:
						y0=M._brent(x0)
						if y0==x0:ok=False;break
						st.extend((y0,x0//y0))
				if not ok:continue
				ne=B0//N0;g0=H.gcd(ne,P_fb)
				while g0>1:ne//=g0;g0=H.gcd(ne,g0)
				st=[ne]if ne>1 else[]
				while st:
					x0=st.pop()
					if x0<=1:continue
					if M._isp(x0):facs.append(x0)
					else:y0=M._brent(x0);st.extend((y0,x0//y0))
				nA=B(1 for p0 in facs if AU<p0<=AV);nB=B(1 for p0 in facs if AV<p0<=AW)
				if nA<=U and nB<=1:J0+=1
		return I0,K0,J0,L0
	w=[];x=[];y=[];z=[];AF=AG=AH=0;bs=[];ls=[];cs=[]
	for V in A(n_lat):
		exp_e=(V+1)if seed is O else AS.randrange(1,AD['r']);AY=lattice_e(AD,exp_e);AI=n();l=[]
		for b in cands(AY):
			if E(I(k0)for k0 in b[:6]).bit_length()>=128 or E(I(k0)for k0 in b[6:]).bit_length()>=160:continue
			m=ng(AD,b)
			if m==0 or m in AI:continue
			AI.add(m)
			if M.is_ideal_primitive_oh(b[:6],b[6:]):l.append(m);bs.append(log2(m))
		AH+=C(l);ls.append(l);cs.append([AS.randrange(E(2,L(k0*.99)),L(k0*1.01)+2)for k0 in l])
	all_n=[k0 for l in ls for k0 in l]+[k0 for l in cs for k0 in l];all_r=[r0 for k1 in A(0,C(all_n),128)for r0 in _bmod(P_ea,all_n[k1:k1+128])];off=0
	for l in ls:k1=C(l);Aa,Ab,Ac,Ad=AE(l,all_r[off:off+k1]);w.append(Aa);x.append(Ab);y.append(Ac);z.append(Ad);off+=k1
	for l in cs:k1=C(l);Ae,_,Af,_=AE(l,all_r[off:off+k1]);AF+=Ae;AG+=Af;off+=k1
	AJ=B(w)/B(x);Ag=B(y)/B(z);se_u=sqrt(B((a0-Ag*b0)**2 for(a0,b0)in zip(y,z))/E(1,n_lat-1)/n_lat)/(B(z)/n_lat)if B(z)>0 else G;cg_o=B(y)/E(1,B(w));cg_m=B(z)/E(1e-12,B(x));return X(u=c,lattices=n_lat,kept=AH,norm_bits_min_mean_max=[D(min(bs),2),D(B(bs)/C(bs),2),D(E(bs),2)],x_ea=D(R,2),tau=W,LB=J,L_mid=D(A6,2),L_top=d,surv_obs=B(w),surv_ctrl=AF,surv_mod=D(B(x),1),surv_vs_mod=D(AJ,4),use_obs=B(y),use_ctrl=AG,use_mod=D(B(z),1),use_vs_mod=D(Ag,4),use_vs_mod_se=D(se_u,4),use_given_surv_obs=D(cg_o,5),use_given_surv_mod=D(cg_m,5),use_given_surv_ratio=D(cg_o/cg_m,4)if cg_m>0 else G,ok=AJ<=F)

# --- Live algebraic verifiers for H-EB1 (1024-lat prod + 5-scale ladder) and H5 (u=13 50-tree + u=5 MONIC_M1) ---
def _monic_f_norm(u,a,b):
	def pm(x,y):
		t=[0]*11
		for i in A(6):
			if x[i]:
				for j in A(6):t[i+j]+=x[i]*y[j]
		for e0 in A(10,5,-1):
			f0=t[e0]
			if f0:
				t[e0]=0
				for j in A(6):t[e0-6+j]-=f0*M.H_COEFFS[j]
		return t[:6]
	G0=[B(a[i]*M.ZK_NUM[i][j]for i in A(6))for j in A(6)];H0=[B(b[i]*M.ZK_NUM[i][j]for i in A(6))for j in A(6)]
	A2,B2=pm(G0,G0),pm(H0,H0);Ep=[[1,0,0,0,0,0],A2];Fp=[[1,0,0,0,0,0],B2]
	for _ in A(3):Ep.append(pm(Ep[-1],A2));Fp.append(pm(Fp[-1],B2))
	Iv=[0]*6
	for k,c0 in M.F_REC_COEFFS.items():
		tm=pm(c0,pm(Ep[k//2],Fp[4-k//2]))
		for j in A(6):Iv[j]+=tm[j]
	cols,cur=[],Iv[:]
	for i in A(6):
		cols.append(cur)
		if i<5:
			nxt=[0]+cur[:5];f0=cur[5]
			if f0:
				for j in A(6):nxt[j]-=f0*M.H_COEFFS[j]
			cur=nxt
	return I(VER._det_int([[cols[j][i]for j in A(6)]for i in A(6)]))//(3**48)
def _check_monic_deg1(u,side,q,s,rho,a,b):
	if not M._isp(q)or VER._eval_poly_mod(M.H_COEFFS,s,q)%q!=0:return U
	ev_a=VER._eval_zk_mod(a,s,q);ev_b=VER._eval_zk_mod(b,s,q)
	if(ev_a+rho*ev_b)%q!=0 and(ev_a-rho*ev_b)%q!=0:return U
	if side==1:
		w=VER._eval_poly_mod(M.W_COEFFS,s,q)
		return(((u+1)*w+2)*rho*rho+1)%q==0
	tot=0;p2=rho*rho%q;pw=1
	for kk in(0,2,4,6,8):
		tot=(tot+VER._eval_poly_mod(M.F_REC_COEFFS[kk],s,q)*pw)%q;pw=pw*p2%q
	return tot%q==0
def verify_heb1_prod_certs(k=16,replay_lll=U):
	ev=load_evidence();pr=ev['heb1_prod_1024'];b2c=ev['heb1_b2_clustered'];c_bn=ctx();p0=c_bn['p'];ok_n=0
	certs=pr['certs_64'][:k]if replay_lll else pr['certs_16_full'][:k]
	for item in certs:
		if replay_lll:
			j,vi,b20,h2=item;B0=lattice(c_bn,j);v=cands(B0)[vi];a0,b0=v[:6],v[6:]
		else:
			j,vi,b20,h2,a0,b0=item;v=a0+b0
			if E(I(x)for x in a0).bit_length()>=128 or E(I(x)for x in b0).bit_length()>=160:continue
			e_v=random.Random(f+j).randrange(1,c_bn['r']);H0=c_bn['pw'](c_bn['gg'],e_v)
			Iv=M._pmul_h(H0[1],M._pinv_h(H0[0],p0),p0)
			if M._pmul_h(Iv,Y(a0,p0),p0)!=Y(b0,p0):continue
		if not M.is_ideal_primitive_oh(a0,b0):continue
		nv=ng(c_bn,v)
		if nv==0 or nv%h2!=0 or h2<=1:continue
		st=[h2];ps=[]
		while st:
			x0=st.pop()
			if x0==1:continue
			if M._isp(x0):ps.append(x0)
			else:y0=M._brent(x0);st.extend((y0,x0//y0))
		if ps and all((1<<20)<p1<=(1<<24)for p1 in ps):ok_n+=1
	return X(ok=ok_n==C(certs)and pr['n_lat']==1024 and pr['n_norms']==88427,certs_replayed=ok_n,certs_available=C(pr['certs_64']),replay_lll=replay_lll,n_lat=pr['n_lat'],n_norms=pr['n_norms'],b16_prod_mean=pr['b16_prod_mean'],b20_prod_mean=pr['b20_prod_mean'],b20_ctrl_mean=pr['b20_ctrl_mean'],ea55_ratio=pr['ea_tail'][3]['ratio'],b2_diff_ea_vs_ctrl=b2c['diff_ea_prod_vs_ea_ctrl_all'],b2_diff_nonov=b2c['diff_ea_prod_32_1023_vs_uncond_prod_0_31'])
def verify_heb1_ladder_certs():
	ev=load_evidence();lad=ev['heb1_5scale_ladder'];tot_c=0;ok_c=0;scales=[]
	for row in lad:
		u=row['u'];c_u=ctx(u);pm=row['params'];LB=1<<L(pm['LB']);B2=1<<L(pm['B2'])
		for(li,e_val,vi,mb,ids)in row['certs'][:2]:
			tot_c+=1;B0=lattice_e(c_u,e_val);v=cands(B0)[vi];a0,b0=v[:6],v[6:]
			if not M.is_ideal_primitive_oh(a0,b0):continue
			nv=ng(c_u,v)
			if nv==0 or abs(log2(nv)-mb)>0.02:continue
			if all(LB<q0<=B2 and nv%q0==0 and nv%(q0*q0)!=0 and _check_monic_deg1(u,1,q0,s0,r0,a0,b0)for(q0,s0,r0)in ids):ok_c+=1
		scales.append(X(u=u,n_lat=row['n_lat'],kept=row['kept'],m_mean=row['m_mean'],use_obs=row['use_obs'],use_sqf_deg1=row['use_sqf_deg1'],use_ctrl=row['use_ctrl'],use_mod0=row['use_mod0'],use_vs_mod0=row['use_vs_mod0'],use_vs_mod0_se=row['use_vs_mod0_se'],use_vs_ctrl=row['use_vs_ctrl']))
	tot_use=B(r['use_obs']for r in lad);tot_sqf=B(r['use_sqf_deg1']for r in lad);tot_ctrl=B(r['use_ctrl']for r in lad)
	return X(ok=ok_c==tot_c and tot_c>=8 and tot_sqf==tot_use,certs_replayed=ok_c,certs_checked=tot_c,scales=scales,pooled_kept=B(r['kept']for r in lad),pooled_use=tot_use,pooled_sqf_deg1=tot_sqf,pooled_ctrl=tot_ctrl,pooled_obs_vs_ctrl=D(tot_use/tot_ctrl,4))
_U13_AO=[O]
def _u13_norms(a,b):
	if _U13_AO[0]is O:
		An=[Fr(x,3)for x in M.SIGMA_NUM];AR=[[Fr(1)]+[Fr(0)]*5,An]
		for _ in A(4):AR.append(M._pmul_h_q(AR[-1],An))
		_U13_AO[0]=(tuple(tuple(L(3*AR[j][i])for j in A(6))for i in A(6)),[-4-x if i==0 else-x for(i,x)in T(M.W_COEFFS)])
	Ao,Aj=_U13_AO[0];Ai=M.ZK_NUM;A9=M.W_COEFFS;mh=M._mh_k
	def n6(p):
		B0=tuple(H.sumprod(rw,p)for rw in Ao);E0=tuple(H.sumprod(rw,B0)for rw in Ao);C0=mh(mh(p,B0,44),E0,88);A2=-C0[2]//27;Dv=C0[0]//27-2*A2;return Dv*Dv+2*A2*A2
	na=[B(a[i]*Ai[i][j]for i in A(6))for j in A(6)];nb=[B(b[i]*Ai[i][j]for i in A(6))for j in A(6)]
	pa2=tuple(x//3 for x in mh(na,na,32));pb2=tuple(x//3 for x in mh(nb,nb,32));Bf=mh(A9,pa2,44);Bg=mh(Aj,pb2,44)
	return n6(tuple(13*Bf[k]-pb2[k]for k in A(6)))//729,n6(tuple(pa2[k]+Bg[k]for k in A(6)))//729
def verify_h5_u13_trees50():
	ev=load_evidence();t50=ev['h5_u13_trees50'];B_FB=t50['B_FB'];_PFB=M._primes_upto(B_FB);Aj=[-4-x if i==0 else-x for(i,x)in T(M.W_COEFFS)]
	def chk_id(sd,q,s,rho,a,b):
		if not M._isp(q)or VER._eval_poly_mod(M.H_COEFFS,s,q)%q!=0:return U
		if(VER._eval_zk_mod(a,s,q)-rho*VER._eval_zk_mod(b,s,q))%q!=0:return U
		if sd==0:return(13*VER._eval_poly_mod(M.W_COEFFS,s,q)*rho*rho-1)%q==0
		return(rho*rho+VER._eval_poly_mod(Aj,s,q))%q==0
	replayed=0;nodes_chk=0;bad=0
	for tr in t50['trees']:
		if not tr['ok']:continue
		# Check every node in tree: parent divisibility, O_K-primitivity, strict decrease < q, sqf deg-1 on ALL children, zero skipped ideals!
		need={(1,q,s,r)for(q,s,r)in tr['root_ideals']};done=n();tok=True
		for nd in tr['nodes']:
			sd,q,s,r,dep,bi,a0,b0,fch,gch=nd;key=(sd,q,s,r)
			if key not in need or not M.is_ideal_primitive_oh(a0,b0):tok=U;break
			nf,ngv=_u13_norms(a0,b0)
			if(nf if sd==0 else ngv)%q!=0 or not chk_id(sd,q,s,r,a0,b0):tok=U;break
			cf_f=nf//q if sd==0 else nf;cf_g=ngv if sd==0 else ngv//q
			for(cp,cs,cr)in fch:
				if not(B_FB<cp<q)or cf_f%cp!=0 or nf%(cp*cp)==0 or not chk_id(0,cp,cs,cr,a0,b0):tok=U;break
				cf_f//=cp;need.add((0,cp,cs,cr))
			for(cp,cs,cr)in gch:
				if not(B_FB<cp<q)or cf_g%cp!=0 or ngv%(cp*cp)==0 or not chk_id(1,cp,cs,cr,a0,b0):tok=U;break
				cf_g//=cp;need.add((1,cp,cs,cr))
			if not tok:break
			# Verify remaining cofactors are B_FB-smooth!
			for rem in(cf_f,cf_g):
				x0=rem
				for p0 in _PFB:
					while x0%p0==0:x0//=p0
					if x0==1:break
				if x0!=1:tok=U;break
			if not tok:break
			done.add(key);nodes_chk+=1
		if tok and need==done:replayed+=1
		else:bad+=1
	return X(ok=bad==0 and replayed==t50['trees_completed_ok']==49 and t50['roots_emitted']==50,roots_emitted=t50['roots_emitted'],trees_completed_ok=t50['trees_completed_ok'],trees_replayed=replayed,nodes_replayed=nodes_chk,max_depth=t50['max_depth'],bad=bad)
def verify_h5_u5_monic_certs():
	ev=load_evidence();u5=ev['h5_u5_monic_fano'];c5=ctx(5);ok_n=0
	for rc in u5['replay_certs']:
		a0,b0=rc['a'],rc['b'];n0=ng(c5,a0+b0)
		if not M.is_ideal_primitive_oh(a0,b0)or n0==0:continue
		if not all(n0%q0==0 and n0%(q0*q0)!=0 and _check_monic_deg1(5,1,q0,s0,r0,a0,b0)for(q0,s0,r0)in rc['ideals']):continue
		rl=rc['rel'];sd,q,s,r=rl['parent'];ra,rb=rl['a'],rl['b']
		if not M.is_ideal_primitive_oh(ra,rb)or not _check_monic_deg1(5,sd,q,s,r,ra,rb):continue
		nf=_monic_f_norm(5,ra,rb);ngv=ng(c5,ra+rb)
		if(nf if sd==0 else ngv)%q!=0:continue
		if not all(nf%cp==0 and nf%(cp*cp)!=0 and _check_monic_deg1(5,0,cp,cs,cr,ra,rb)for(cp,cs,cr)in rl['f_ch']):continue
		if not all(ngv%cp==0 and ngv%(cp*cp)!=0 and _check_monic_deg1(5,1,cp,cs,cr,ra,rb)for(cp,cs,cr)in rl['g_ch']):continue
		ok_n+=1
	return X(ok=ok_n==C(u5['replay_certs'])and ok_n>=6,certs_replayed=ok_n,roots_emitted=u5['roots_emitted'],d0_all=u5['d0_all'],d0_ctrl=u5['d0_ctrl'],d1_f_le20=u5['d1_f_le20'],d1_f_ctrl=u5['d1_f_ctrl'],d1_g_le20=u5['d1_g_le20'],d1_g_ctrl=u5['d1_g_ctrl'])
