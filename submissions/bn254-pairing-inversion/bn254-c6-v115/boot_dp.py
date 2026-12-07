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
from math import log2,gcd as GD,exp as EX,sqrt as SQ,prod as PR
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
RR=random.Random;Q1=True;T1=tuple;ST=str;SO=sorted;AL=all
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
def k(c,j):return lattice_e(c,RR(f+j).randrange(1,c['r']))
def _lat_b(c,e):
	p=c['p'];G_,K_=M._pmul_h,M._pinv_h;L_=M.ZK_NUM;H_=c['pw'](c['gg'],e);I_=G_(H_[1],K_(H_[0],p),p);E_=[[p if a_==6+b_ else 0 for a_ in A(12)]for b_ in A(6)]
	for J_ in A(6):
		N_=G_(I_,[a_*c['i3']%p for a_ in L_[J_]],p);D_=[1 if a_==J_ else 0 for a_ in A(6)]
		for O_ in A(6):F_=B(W[O_][a_]*N_[a_]for a_ in A(6))%p;D_.append(F_-p if F_>p//2 else F_)
		E_.append(D_)
	return E_,I_
def lattice_e(c,e):
	E_,I_=_lat_b(c,e);DESC.bareiss_lll_12d(E_,c['G6'],c['wa'],c['wb'],V,11,40,(9,10));p=c['p']
	for D_ in E_:assert M._pmul_h(I_,Y(D_[:6],p,c['i3']),p)==Y(D_[6:],p,c['i3'])
	return E_
def Y(v,p,i3=O):i3=pow(3,-1,p)if i3 is O else i3;return[B(v[A]*M.ZK_NUM[A][C]for A in A(6))*i3%p for C in A(6)]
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
C_LLL_EB=C_LLL_CAP=1370000000;C_LLL_WC=40000000000;K_TRY_CAP=1
def dv_wc(u,d):
	if d==2 and u<=3:return 48
	if d==1 and u<=2:return 20
	q=E(1,u-d+1);return j(12*u*d,q*(16*d+56))if d>=2 else 19*q+8*u+68
def bareiss_lll_12d_counted(B_,G6,sn,sd):
	K_=[1]+[0]*12;R_=[[0]*12 for _ in A(12)];sp=J.sumprod;AG=[[sp(b_,a_[:6])for b_ in G6]for a_ in B_];AH=[[sp(b_,a_[6:])for b_ in G6]for a_ in B_];gs=288000;bt=lambda z:I(z).bit_length();bl=lambda z:E(1,(bt(z)+63)//64)
	for d in A(12):
		a1,a2,u=AG[d],AH[d],R_[d]
		for v in A(d+1):
			q,w=B_[v],R_[v];r=sp(a1,q[:6])*sn+sp(a2,q[6:])*sd
			for a in A(v):nm=K_[a+1]*r-u[a]*w[a];dl=bl(K_[a]);gs+=12*dl*dl+dv_wc(bl(nm),dl);r=nm//K_[a]
			if v<d:u[v]=r
			else:K_[d+1]=r
	d12=bl(K_[12]);ir=E(gs,6188*d12*d12)
	for(s0,s1)in((11,40),(9,10)):
		a=1
		while a<12:
			ir+=20;Fr=R_[a];Mr=B_[a]
			for d in A(a-1,-1,-1):
				Nv=Fr[d]
				if not Nv:continue
				Lv=K_[d+1];dl=bl(Lv);nb=bt(Nv);lb=bt(Lv);ir+=9 if dl==1 and nb<=127 else 12 if dl<=2 and nb<=191 else 8*dl+28
				if Nv>0:
					if(Nv<<1)>Lv:p=((Nv<<1)+Lv)//(Lv<<1)
					else:continue
				elif(-Nv<<1)>Lv:p=-(((-Nv<<1)+Lv)//(Lv<<1))
				else:continue
				ul=E(1,(nb+64)//64);d2=E(1,(lb+64)//64);pb=bt(p);pl=E(1,(pb+63)//64);er=B_[d];i_=R_[d];bb=E(I(x)for x in er).bit_length();b1=E(1,(bb+63)//64);vc=86 if pb<=127 and bb<=127 else 60*pl*b1+240;lc=0
				for v in A(d):vl=bl(i_[v]);lc+=j(5*pl*vl+12,34 if pl<=2 and vl<=4 else 67 if pl<=2 and vl<=8 else 999999)
				lc+=j(5*pl*dl+12,34 if pl<=2 and dl<=4 else 67 if pl<=2 and dl<=8 else 999999);ir+=dv_wc(ul,d2)+vc+lc
				if p==1:Mr[:]=K(map(L.__sub__,Mr,er));Fr[:d]=K(map(L.__sub__,Fr[:d],i_[:d]))if d else[]
				elif p==-1:Mr[:]=K(map(L.__add__,Mr,er));Fr[:d]=K(map(L.__add__,Fr[:d],i_[:d]))if d else[]
				else:Mr[:]=[Mr[t]-p*er[t]for t in A(12)];Fr[:d]=[Fr[t]-p*i_[t]for t in A(d)]if d else[]
				Fr[d]=Nv-p*Lv
			x,f_,g_,b_=K_[a],K_[a-1],K_[a+1],Fr[a-1];xb,fb,gb,bb=bt(x),bt(f_),bt(g_),bt(b_);hx,hf,hg,hb=bl(x),bl(f_),bl(g_),bl(b_);ir+=850 if E(hx,hf,hg,hb)<=8 else 15*hx*hx+5*(hf*hg+hb*hb)+20*(hx+hf+hg+hb)+40
			if s1*(f_*g_+b_*b_)<s0*x*x:
				B_[a-1],B_[a]=Mr,B_[a-1];jr=R_[a-1]
				if a>1:jr[:a-1],Fr[:a-1]=Fr[:a-1],jr[:a-1]
				ab=E(fb,xb,gb)
				for d in A(a+1,12):u=R_[d];lv,mv=u[a-1],u[a];an=lv*b_+mv*f_;ao=lv*g_-mv*b_;lb,mb=bt(lv),bt(mv);hl,hm=bl(lv),bl(mv);ub=E(lb,mb);ir+=80 if ab<=64 and ub<=127 else 116 if ab<=64 and ub<=191 else 126 if E(fb,xb)<=64 and gb<=128 and ub<=191 else 154 if fb<=64 and E(xb,gb)<=128 and ub<=191 and ub+E(xb,gb)<=254 else 177 if ab<=128 and ub<=191 else 228 if ab<=128 and ub<=255 else j(44*E(hl,hm)*hx,5*(hl*hb+hm*hf+hl*hg+hm*hb)+dv_wc(bl(an),hx)+dv_wc(bl(ao),hx)+40);u[a-1]=an//x;u[a]=ao//x
				s_=f_*g_+b_*b_;ir+=dv_wc(bl(s_),hx)+22*hx+35;K_[a]=s_//x;a=a-1 if a>1 else 1
			else:a+=1
	return B_,ir
def lattice_e_counted(c,e):
	E_,I_=_lat_b(c,e);Br,ir=bareiss_lll_12d_counted(E_,c['G6'],c['wa'],c['wb']);p=c['p']
	for D_ in Br:assert M._pmul_h(I_,Y(D_[:6],p),p)==Y(D_[6:],p)
	return Br,ir
_LIVE_B0={}
def sample_with_ir(j,u=O):
	K_=ctx(u);Br,ir=lattice_e_counted(K_,RR(f+j).randrange(1,K_['r']));G_=Br[0]
	if u is O:_LIVE_B0[j]=G_
	if E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160:
		F_=ng(K_,G_)
		if F_ and M.is_ideal_primitive_oh(G_[:6],G_[6:]):return[1,1,[0],[D(100*(log2(F_)-K_['ref']))],[0,0],[D(100*s16(F_))]],ir
	return[0,0,[],[],[0,0],[]],ir
def sample(j,u=O):return sample_with_ir(j,u)[0]
def lll_eb_replay_audit(js):
	S_=load();ia=S_['lll_ir'];n_=C(ia);mu=B(ia)/n_;vr=B((x_-mu)**2 for x_ in ia)/(n_-1);sd=SQ(vr);dl=1e-9;ln=J.log(2./dl);eu=mu+SQ(2.*vr*ln/n_)+7.*C_LLL_WC*ln/(3.*(n_-1));mi=[];im=[]
	for j_ in js:
		rc,ir=sample_with_ir(j_)
		if rc!=S_[H][j_]:mi.append(j_)
		if ir!=ia[j_]:im.append(j_)
	aw=AL(x_<=C_LLL_WC for x_ in ia);return X(mode='zero_abort_uncapped_bareiss_B0_only',sampling='deterministic_MT19937_seeded_empirical_surrogate_under_H_EB3',abort_prob=G,replayed=K(js),rec_mismatches=mi,ir_mismatches=im,n_iid=n_,wc_bound=C_LLL_WC,univ_wc_ir=39973153212,mean_ir=D(mu,1),std_ir=D(sd,1),max_ir=E(ia),min_ir=j(ia),delta=dl,iid_surrogate_eb_envelope_1e9=D(eu,1),c_lll_eb_charged=C_LLL_EB,eb_scope='exploratory_iid_surrogate_diagnostic_envelope_under_H_EB3_not_unconditional_PRNG_certificate',all_below_wc=aw,ok=not mi and not im and C_LLL_WC>=39973153212 and eu<=C_LLL_EB and aw)
_P20=[O];_R20=[O]
def _p20_sb(v,cs):
	E_=v;F_=1
	for P_ in cs:
		D_=GD(P_,E_)
		while D_>1:
			while E_%D_==0:E_//=D_;F_*=D_
			D_=GD(D_,E_)
	return log2(F_)
def s20_split(N_):
	if _P20[0]is O:
		pr=K(M._primes_upto(1<<20))
		def pt(ar):
			z_=K(ar)
			while C(z_)>1:z_=[z_[i_]*z_[i_+1]if i_+1<C(z_)else z_[i_]for i_ in A(0,C(z_),2)]
			return z_[0]
		_P20[0]=[pt([p_ for p_ in pr if p_<=(1<<16)])],[pt(pr[i_:i_+16384])for i_ in A(6542,C(pr),16384)]
	return _p20_sb(N_,_P20[0][0]),_p20_sb(N_,_P20[0][1])
def prod_s20_audit(js):
	S_=load();rw=S_['s20_rows'];K_=ctx();mi=[]
	for j_ in js:
		G_=_LIVE_B0.get(j_)or lattice_e(K_,RR(f+j_).randrange(1,K_['r']))[0];n_=ng(K_,G_)
		if([1,n_.bit_length(),*(D(100*x)for x in s20_split(n_))]if E(I(a_)for a_ in G_[:6]).bit_length()<128 and E(I(a_)for a_ in G_[6:]).bit_length()<160 and M.is_ideal_primitive_oh(G_[:6],G_[6:])else[0,0,0,0])!=rw[j_]:mi.append(j_)
	rg=RR(20261206);p16=[];p20=[];Rs=[]
	for pr_,bl_,b16_,b20_ in rw:
		if pr_:p16.append(b16_/1e2);p20.append(b20_/1e2);Rs.append(rg.randrange(1<<(bl_-1),1<<bl_))
	if _P20[0]is O:s20_split(1)
	def bs(vs,cs):
		o=[]
		for i_ in A(0,C(vs),64):ch=vs[i_:i_+64];pd=PR(ch);gs=[g_ for P_ in cs if(g_:=GD(P_,pd))>1];o.extend(_p20_sb(v_,gs)for v_ in ch)
		return o
	r16,r20=bs(Rs,_P20[0][0]),bs(Rs,_P20[0][1]);st=lambda ar:(D(B(ar)/C(ar),4),D(SQ(B((x_-B(ar)/C(ar))**2 for x_ in ar)/(C(ar)-1)/C(ar)),4));tp=[a_+b_ for a_,b_ in N(p16,p20)];tr=[a_+b_ for a_,b_ in N(r16,r20)];_R20[0]=tr;tl={ST(t_):X(prod=(pc:=B(x_>=t_ for x_ in tp)),rand=(rc:=B(x_>=t_ for x_ in tr)),ratio=D(pc/E(1,rc),3))for t_ in(15,25,35,45,55)};mp2,sp2=st(p20);mr2,sr2=st(r20);mp1,sp1=st(p16);mr1,sr1=st(r16);return X(replayed=K(js),mismatches=mi,n_lattices=C(rw),n_primitive_B0=C(p16),s16_prod=[mp1,sp1],s16_rand=[mr1,sr1],s16_20_prod=[mp2,sp2],s16_20_rand=[mr2,sr2],s16_20_ratio=D(mp2/E(1e-9,mr2),4),tail_s20_survival=tl,ok=not mi and mp2>=.75*mr2 and AL(v_['ratio']>=.95 for v_ in tl.values()))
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
		o={c:N};off=C+2*I
		if'ir0'in E:
			ir=F[off:off+4*C];off+=4*C
			o['lll_ir']=[E['ir0']+ir[A_]+(ir[C+A_]<<8)+(ir[2*C+A_]<<16)+(ir[3*C+A_]<<24)for A_ in A(C)]if E.get('irp')else[L.from_bytes(ir[4*A_:4*A_+4],b)+E['ir0']for A_ in A(C)]
		if's20n'in E:
			n2=E['s20n'];bs_=F[off:off+n2];b1_=F[off+n2:off+3*n2];b2_=F[off+3*n2:off+5*n2];off+=5*n2
			o['s20_rows']=[[1 if bs_[A_]else 0,bs_[A_]+1650 if bs_[A_]else 0,L.from_bytes(b1_[2*A_:2*A_+2],b),L.from_bytes(b2_[2*A_:2*A_+2],b)]for A_ in A(n2)]
		elif's20_rows'in E:o['s20_rows']=E['s20_rows']
		if's59pn'in E:
			sp={};sr=[]
			for _ in A(E['s59pn']):
				j_=L.from_bytes(F[off:off+2],b);bl_=F[off+2]+1650;np_=F[off+3];off+=4;ps_=[]
				for _ in A(np_):nb=F[off];off+=1;ps_.append(L.from_bytes(F[off:off+nb],b));off+=nb
				sp[j_]=(bl_,ps_)
			for _ in A(E['s59rn']):
				np_=F[off];off+=1;sr.append([L.from_bytes(F[off+2*A_:off+2*A_+2],b)/1e2 for A_ in A(np_)]);off+=2*np_
			o['s59p']=sp;o['s59r']=sr
		if'mcp'in E:
			mc_=[];pv_=0
			for _ in A(E['mcp']):nb=F[off];off+=1;pv_+=L.from_bytes(F[off:off+nb],b);off+=nb;mc_.append(pv_)
			o['mcp']=mc_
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
		if's59p'in D_:A['s59p']=D_['s59p'];A['s59r']=D_['s59r']
		if'mcp'in D_:A['mcp']=D_['mcp']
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
_MR24=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89)
def _isp24(n):
	if n<(1<<64):return M._isp(n)
	if n%2==0:return V
	d_=n-1;s_=0
	while d_%2==0:d_>>=1;s_+=1
	for a_ in _MR24:
		x_=pow(a_,d_,n)
		if x_ in(1,n-1):continue
		for _ in A(s_-1):
			x_=x_*x_%n
			if x_==n-1:break
		else:return V
	return True
def prod_s59_audit(js):
	S=load();sp,sr,rw=S['s59p'],S['s59r'],S['s20_rows'];K_=ctx();dv=0
	for k in js:
		if k in sp:g=_LIVE_B0.get(k)or lattice_e(K_,RR(f+k).randrange(1,K_['r']))[0];n_=ng(K_,g);bl,ps=sp[k];dv+=(n_.bit_length()!=bl)+B(p<=(1<<20)or not _isp24(p)or n_%p!=0 for p in ps)
	pr=B(p<=(1<<20)or not _isp24(p)for _,ps in sp.values()for p in ps);ks=SO(sp);pb=[[log2(p)for p in sp[k][1]]for k in ks];m,ms=C(pb),C(sr);bs=lambda a,lo,hi:[B(x for x in r if lo<x<=hi)for r in a];res={}
	for lo,hi in((20,28),(28,36),(36,48),(48,59),(59,75)):pc=B(lo<x<=hi for r in pb for x in r);rc=B(lo<x<=hi for r in sr for x in r);res[f"{lo}_{hi}"]=X(prod_cnt=pc,rand_cnt=rc,cnt_ratio=D(pc/E(1,rc),3),prod_bits=D(B(bs(pb,lo,hi))/m,2),rand_bits=D(B(bs(sr,lo,hi))/ms,2))
	pc59=B(20<x<=59 for r in pb for x in r);rc59=B(20<x<=59 for r in sr for x in r);p59=bs(pb,20,59);r59=bs(sr,20,59);tl={ST(t):X(prod=(a_:=B(x>=t for x in p59)),rand=(b_:=B(x>=t for x in r59)),ratio=D(a_/E(1,b_),3))for t in(30,50,75)};mgf={}
	for th in(.01,.02,.03,.0509,.0536,.0563):mp=B(EX(th*x)for x in p59)/m;mr=B(EX(th*x)for x in r59)/ms;mgf[ST(th)]=X(prod=D(mp,4),rand=D(mr,4),ratio=D(mp/mr,4))
	def cr(x,y):mx,my=B(x)/C(x),B(y)/C(y);vx=B((u-mx)**2 for u in x);vy=B((u-my)**2 for u in y);return D(B((u-mx)*(v-my)for u,v in N(x,y))/SQ(vx*vy),4)if vx>0 and vy>0 else G
	p20=[(rw[k][2]+rw[k][3])/1e2 for k in ks];p75=bs(pb,59,75);ptot=[a_+b_ for a_,b_ in N(p20,p59)];bc=X(s1_20_vs_20_59_prod=cr(p20,p59),s20_40_vs_40_59_prod=cr(bs(pb,20,40),bs(pb,40,59)),s20_40_vs_40_59_rand=cr(bs(sr,20,40),bs(sr,40,59)),s20_59_vs_59_75_prod=cr(p59,p75),s20_59_vs_59_75_rand=cr(r59,bs(sr,59,75)));tr20=_R20[0]or prod_s20_audit([])and _R20[0];mtot={}
	for th in(.0509,.0536,.0563):wp=[EX(th*x)for x in ptot];wr2=[EX(th*x)for x in tr20];wr5=[EX(th*x)for x in r59];mtot[ST(th)]=X(prod_over_rand_indep=D((B(wp)/m)/((B(wr2)/C(tr20))*(B(wr5)/ms)),4),tilted_mean_prod=D(B(w*x for w,x in N(wp,ptot))/B(wp),2),tilted_mean_rand=D(B(w*x for w,x in N(wr2,tr20))/B(wr2)+B(w*x for w,x in N(wr5,r59))/B(wr5),2))
	tf=lambda x,y,th=.053:D((B(EX(th*(u+v))for u,v in N(x,y))/C(x))/((B(EX(th*u)for u in x)/C(x))*(B(EX(th*v)for v in y)/C(y))),4);tfac=X(theta=.053,s1_20_x_20_59_prod=tf(p20,p59),s20_40_x_40_59_prod=tf(bs(pb,20,40),bs(pb,40,59)),s20_59_x_59_75_prod=tf(p59,p75),s1_20_x_59_75_prod=tf(p20,p75));pois={}
	for lo,hi in((20,28),(28,36),(36,48)):cs_=[B(lo<x<=hi for x in r)for r in pb];mu_=B(cs_)/m;vr_=B((u-mu_)**2 for u in cs_)/(m-1);an_=J.log(hi/lo);pois[f"{lo}_{hi}"]=X(mean=D(mu_,4),ana=D(an_,4),z=D((mu_-an_)/SQ(an_/m),2),var_over_mean=D(vr_/mu_,3))
	cs59=[B(20<x<=59 for x in r)for r in pb];mu59=B(cs59)/m;pois['20_59_matched_ecm_var_over_mean']=D(B((u-mu59)**2 for u in cs59)/(m-1)/mu59,3);sp16=[r[5][0]/1e2 for r in S[H]if r[0]==1 and r[5]];rg=RR(20261207);s16(1);r16=[];nr=1000;rns=[rg.randrange(1<<1710,1<<1711)for _ in A(nr)]
	for i in A(0,nr,64):ch=rns[i:i+64];g=GD(Q[0],PR(ch));r16.extend(_p20_sb(v,(g,))for v in ch)
	sc=C(sp16)/nr;t16={ST(t):X(prod=(a_:=B(x>=t for x in sp16)),rand_scaled=D((b_:=B(x>=t for x in r16)*sc),1),ratio=D(a_/E(1.,b_),3))for t in(30,40,60)};m16={ST(th):D((B(EX(th*x)for x in sp16)/C(sp16))/(B(EX(th*x)for x in r16)/nr),4)for th in(.03,.0509,.0536,.0563,.08)};return X(n_prod_1711b=m,n_rand_1711b=ms,replayed_js=K(js),div_errs=dv,primality_errs=pr,total_20_59_cnt=[pc59,rc59,D(pc59/E(1,rc59),4)],mean_s20_59_bits=[D(B(p59)/m,3),D(B(r59)/ms,3),D(B(p59)/E(1e-9,B(r59)),4)],max_s_le59_prod=D(E(ptot),2),bands=res,unthinned_poisson_20_48=pois,tail_s20_59=tl,saddle_mgf_s20_59=mgf,saddle_mgf_s_le59_tot=mtot,tilted_joint_factorization=tfac,band_correlations=bc,prod_4028_s16_tail=t16,prod_4028_s16_mgf_ratio=m16,scope='saddle_point_tilt_0p0509_0p0563_and_band_factorization_check_48_75_matched_ecm_thinned_n249_truncated_at_max_213b_prod_rare_tail_transfers_via_H1_H_EB0_H_EB1',ok=dv==0 and pr==0 and pc59>=.85*rc59 and B(p59)>=.85*B(r59)and mgf['0.0536']['ratio']>=.85 and mtot['0.0536']['prod_over_rand_indep']>=1. and AL(.85<=tfac[k_]<=1.25 for k_ in('s1_20_x_20_59_prod','s20_40_x_40_59_prod','s20_59_x_59_75_prod','s1_20_x_59_75_prod'))and m16['0.0536']>=1.)
_MC=[O]
def _fac_exact(n):
	if _MC[0]is O:
		mc=load().get('mcp',[]);pr=1
		for p_ in mc:assert _isp24(p_);pr*=p_
		_MC[0]=pr,mc
	pc,ml=_MC[0];orig=n;fs=[];un=0;g_=J.gcd(n,pc)
	if g_>1:
		for p_ in ml:
			if g_%p_==0:
				while n%p_==0:n//=p_;fs.append(p_)
	st=[n]if n>1 else[]
	while st:
		v=st.pop()
		if v<=1:continue
		if _isp24(v):fs.append(v);continue
		d_=_brent(v,5000)
		if d_<=1 or d_==v:un+=1;fs.append(v);continue
		st+=[d_,v//d_]
	pd=1;n64=mb=0
	for p_ in fs:pd*=p_;mb=E(mb,p_.bit_length());n64+=p_>=(1<<64)
	return fs,un,L(pd!=orig),B(1 for p_ in fs if not _isp24(p_)),C(fs)-n64,n64,mb
_SC={}
def matched_3g_accept_audit(u=-3,nl=250,ro=V):
	import functools as p,fd_bounds as FB;from math import floor as d,ceil
	N,e,U=(13.,38.6,59.5)if u==-3 else(16.,47.5,80.)if u==5 else(17.5,51.9,118.)if u==-15 else(16.,47.5,134.)if u==-31 else(16.,47.5,185.)
	r,V_,Z_,s=96,L(U//N),96,0;Q=(e-N)/Z_;gk=T1((k_,D(t_/1330.*U,2))for k_,t_ in DESC.BOOT_SG_GATES)if DESC.BOOT_SG_ON else((DESC.BOOT_KM1,D(DESC.BOOT_TAU15/1320.*U,2)),(DESC.BOOT_KM,D(DESC.BOOT_TAU2/1320.*U,2)));gs=T1((N+a*Q,b)for a,b in gk);ng_=1+C(gk);W3,E3=FB.df_sg(N,e,r,V_,Z_,s,U,gk);ks=[0]+[a for a,_ in gk]+[96];ts=[U]+[b for _,b in gk];ju=[O]+[FB.joint_u2(N,Q,96,0,ks[ix],U,N,DESC._conv)for ix in A(1,ng_)]
	@p.lru_cache(O)
	def sr(ix,m):return j(F,DESC.BI(m,N,U,512))if ix==0 else j(sr(ix-1,m),B(b*DESC.BI(m-j(U,a),N,j(U-a,ts[ix]),512)for a,b in ju[ix]))
	@p.lru_cache(O)
	def Aa(m):
		t=G
		for k,ar in W3.items():
			for ix in A(E(0,j(C(ar)-1,d((m-k*E3-k*N)/E3))+1)):
				v=ar[ix]
				if v:rm=m-k*N-ix*E3+DESC.BOOT_ALPHA_G;t+=v*(M.rho(rm/N)if rm>0 else F)
		return t
	lim=L(2.**N)
	if lim not in _SC:
		sv=A0(b'\x01')*(lim+1);sv[:2]=AB
		for S_ in A(2,L(lim**.5)+1):
			if sv[S_]:sv[S_*S_::S_]=b'\x00'*((lim-S_*S_)//S_+1)
		ps=[a for a in A(2,lim+1)if sv[a]];ch_=[(PR(ch),ch)for i in A(0,C(ps),512)for ch in(ps[i:i+512],)];_SC[lim]=PR(pr for pr,_ in ch_),ch_
	PR_,SC_=_SC[lim];AN=ctx(u);Ag,Aj,Ak=2.**N,2.**e,2.**U;gb=[(2.**a,2.**b)for a,b in gs];rg=RR(20261206+u);o3=[];m3=[];c3=[];kp=0;go=[0]*ng_;goh=[0]*ng_;gc=[0]*ng_;gm=[G]*ng_;ms=G;uc=pe=re_=fl=fg_=mb=0
	for _ in A(nl):
		b_=lattice_e(AN,rg.randrange(1,AN['r']))[0];ns=[]
		if E(I(a)for a in b_[:6]).bit_length()<128 and E(I(a)for a in b_[6:]).bit_length()<160:
			o_=ng(AN,b_)
			if o_ and M.is_ideal_primitive_oh(b_[:6],b_[6:]):ns.append(o_)
		kp+=C(ns)
		def ev(nm,ic=0):
			nonlocal ms,uc,pe,re_,fl,fg_,mb
			k3=0;s3=G
			for b_ in nm:
				D_=log2(b_)
				if not ic:
					ms+=D_;s3+=Aa(ceil(D_))
					for ix in A(ng_):gm[ix]+=sr(ix,d(D_))
				P_=rm=b_;fs=[];g0=GD(rm,PR_)
				if g0>1:
					for pr,ch in SC_:
						g_=GD(g0,pr)
						if g_>1:
							for a in ch:
								if g_%a==0:
									while rm%a==0:
										rm//=a;fs.append(a)
										if a<=Ag:P_//=a
				if P_>Ak:continue
				(gc if ic else go)[0]+=1
				if not ic:goh[0]+=1
				un_=0
				if rm>1:
					fb,un_,p1,p2,n1,n2,m_=_fac_exact(rm);uc+=un_;pe+=p1;re_+=p2;fl+=n1;fg_+=n2
					if m_>mb:mb=m_
					fs.extend(fb)
				bg=[a for a in fs if a>Aj];qs=[b_]*C(gs)
				for a in fs:
					for ix in A(C(gs)):
						if a<=gb[ix][0]:qs[ix]//=a
				ag=Q1
				for ix in A(C(gs)):
					if qs[ix]<=gb[ix][1]:
						(gc if ic else go)[ix+1]+=1
						if not ic:goh[ix+1]+=1
					else:
						if not ic and un_>0:
							for jx in A(ix,C(gs)):goh[jx+1]+=1
						ag=V;break
				if ag and not bg and un_==0:k3+=1
			return k3,s3
		k3,s3=ev(ns,0);kc3,_=ev([rg.randrange(E(2,L(a*.99)),L(a*1.01)+2)for a in ns],1);o3.append(k3);m3.append(s3);c3.append(kc3)
	s3o,s3m,s3c=B(o3),B(m3),B(c3);r3=s3o/E(1e-30,s3m)
	if ro:cb=cc=O
	else:br=RR(42);ixs=[[br.randrange(nl)for _ in A(nl)]for _ in A(500)];bt=SO(B(o3[i]for i in s_)/E(1e-30,B(m3[i]for i in s_))for s_ in ixs);btc=SO(B(o3[i]for i in s_)/E(1,B(c3[i]for i in s_))for s_ in ixs);cb=[D(bt[12],4),D(bt[487],4)];cc=[D(btc[12],4),D(btc[487],4)]
	ib=F/DESC.BA;hr=[D(go[ix]/E(1e-30,gm[ix]),3)for ix in A(ng_)];ok_c=(uc==0 and pe==0 and re_==0 and go==goh and E(hr)<=1.5 and E(hr)<DESC.D2);ok_e=Q1 if ro else(s3o>=4 and r3>=ib and cb[0]>=ib);return X(u=u,audit_mode='gate_survival_only_rare_regime'if ro else f'full_{ng_}g_and_gate_survival',sampling='zero_abort_zero_count_cap_B0_only_iid_uniform_e',lattices=nl,kept=kp,m_avg=D(ms/E(1,kp),2),LB=N,L_top=e,t1=U,m_over_LB=D(ms/E(1,kp)/N,2),ratio_Ltop_LB=D(e/N,3),cap_A_taut=V_,n_gates=ng_,primality_test='mr7_det_lt_2p64_mr24_prp_ge_2p64',unresolved_composites=uc,prod_errs=pe,mr24_errs=re_,n_factors_lt_2p64=fl,n_factors_ge_2p64=fg_,max_factor_bits=mb,use_sg_obs=s3o,use_sg_ctrl=s3c,use_sg_mod=D(s3m,2),use_sg_obs_vs_mod=O if ro else D(r3,4),use_sg_obs_vs_ctrl=O if ro else D(s3o/E(1,s3c),4),use_sg_paired_boot_ci95=cb,use_sg_paired_ctrl_ci95=cc,min_ratio_req=O if ro else D(ib,4),h_eb0_gate_obs=go,h_eb0_gate_obs_hi=goh,h_eb0_gate_ctrl=gc,h_eb0_gate_psurv512_raw=[D(x,2)for x in gm],h_eb0_obs_over_psurv512=hr,h_eb0_D2_charged=DESC.D2,gate_surv_obs_vs_ctrl=[D(go[ix]/E(1,gc[ix]),3)for ix in A(ng_)],scope='mr24_verified_complete_fac_miniature_m_over_LB_and_H_EB0_scaling_corroboration_prod_transfer_via_H1_H_EB0_H_EB1',ok=bool(ok_c and ok_e))
def prod_df_sg_bridge_audit(n_mc=4000):
	import fd_bounds as FB;from math import floor as d,log,factorial
	b,n,kA,rm=59.,175.,22,96;t1=1330. if DESC.BOOT_SG_ON else 1320.;g_=DESC.BOOT_SG_GATES if DESC.BOOT_SG_ON else((DESC.BOOT_KM1,DESC.BOOT_TAU15),(DESC.BOOT_KM,DESC.BOOT_TAU2));ms_=(1800,1850,1900);mr={}
	for ms in(96,192):sc=ms//96;W_,E_=FB.df_sg(b,n,rm*sc,kA,ms,0,t1,T1((k*sc,t)for k,t in g_));mr[ms]={m:B(v*(M.rho((m-k*b-ix*E_+DESC.BOOT_ALPHA_G)/b)if m-k*b-ix*E_+DESC.BOOT_ALPHA_G>0 else F)for k,ar in W_.items()for ix,v in T(ar[:E(0,j(C(ar)-1,d((m-k*E_-k*b)/E_))+1)])if v)for m in ms_}
	out=X(params=X(LB=b,L_top=n,cap_A_taut=kA,r_mid=rm,kx=0,tau1=t1,n_gates=1+C(g_),BA_charged=DESC.BA,D2_charged=DESC.D2,boot_alpha_g=DESC.BOOT_ALPHA_G),df96_over_df192={ST(m):D(mr[96][m]/mr[192][m],5)for m in ms_});ok=AL(mr[96][m]<mr[192][m]for m in ms_)
	if n_mc>0:
		Lm=log(n/b);gc=[(b+k*(n-b)/96.,t)for k,t in g_];wt=[Lm**k/factorial(k)for k in A(kA+1)];rn=n/b;rg=RR(20261206);s3={m:G for m in ms_};sq={m:G for m in ms_};s1={m:G for m in ms_}
		for _ in A(n_mc):
			xs=[b*(rn**rg.random())for _ in A(kA)]
			for K_ in A(kA+1):
				sb=xs[:K_];sx=B(sb)
				if sx>t1:continue
				o3=AL(B(x for x in sb if x>c_)<=t_ for c_,t_ in gc);wk=wt[K_]
				for m in ms_:
					r_=m-sx+DESC.BOOT_ALPHA_G;v=wk*(M.rho(r_/b)if r_>0 else F);s1[m]+=v
					if o3:s3[m]+=v;sq[m]+=v*v
		mc={}
		for m in ms_:mu=s3[m]/n_mc;se=SQ(E(G,sq[m]/n_mc-mu*mu)/n_mc);rt=mu/mr[96][m];mc[ST(m)]=X(cont_over_df96=D(rt,3),total_lower_cushion=D(DESC.BA*rt,2),se_rel=D(se/mu,4),cont_sg_over_1g=D(mu/(s1[m]/n_mc),4));ok&=rt>=1.8
		out['cont_mc']=mc;out['n_mc']=n_mc
	out['scope']='dp_numerical_quadrature_verification_only_not_production_transfer_proof';out['ok']=bool(ok);return out
