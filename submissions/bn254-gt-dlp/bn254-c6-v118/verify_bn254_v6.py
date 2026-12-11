x=any
v=next
p=1.
m=len
z=enumerate
A0=reversed
A1=round
q=all
t=set
f=sum
V=pow
U=range
M='ncols'
u='N_sw'
Ai='two_sided_surv_max_over_up'
b='N_l_U'
Z='N_sw_U'
A2=u
A3=M
Ao='descent'
Bg='pool_quad'
Bh=bytearray
AM='boot'
AE='special_q'
B5=A0
a='frac_reg'
AB='res_fano_v_over_m'
T='texc'
N='surplus'
AT='EMB_ZK'
AU='t4_geom'
A8=v
y='mean_M_over_mu'
s='pgf_ok'
r='ok'
AL=list
o=complex
l=sorted
h=float
j=q
g=z
c=zip
Y=dict
X=V
W=x
S=None
Q=tuple
R=min
P=int
L=True
K=.0
I=abs
J=False
H=A1
G=p
B=max
F=f
A=m
C=U
import bisect as B6,functools as Ci,heapq as A9,json,math as k,random as AA
from fractions import Fraction as A4
from math import ceil as i,exp,floor as w,log2 as O,pi,sqrt as n
from pathlib import Path
import model_bn254_v6 as D,descent_bn254_v6 as e
E=k.sumprod
def _mv6(Mat,v):A=Mat;return[E(A[0],v),E(A[1],v),E(A[2],v),E(A[3],v),E(A[4],v),E(A[5],v)]
def D0(A,B):return[[F(A[D][C]*B[C][E]for C in C(6))for E in C(6)]for D in C(6)]
def Bi(G,v):return E(v,(E(G[0],v),E(G[1],v),E(G[2],v),E(G[3],v),E(G[4],v),E(G[5],v)))
def _det_int(Mat):
	E=A(Mat);B=[A[:]for A in Mat];G=J=1
	for D in C(E-1):
		if B[D][D]==0:
			F=A8((A for A in C(D+1,E)if B[A][D]),-1)
			if F<0:return 0
			B[D],B[F]=B[F],B[D];G=-G
		F=B[D][D]
		for H in C(D+1,E):
			for I in C(D+1,E):B[H][I]=(B[H][I]*F-B[H][D]*B[D][I])//J
		J=F
	return G*B[E-1][E-1]
def _eval_poly_mod(cs,s,p):
	A=0
	for B in B5(cs):A=(A*s+B)%p
	return A
def _eval_zk_mod(vec,s,p):
	B=X(3,-1,p);A=[1]
	for E in C(5):A.append(A[-1]*s%p)
	return F(vec[B]*(F(D.ZK_NUM[B][C]*A[C]for C in C(6))%p)for B in C(6)if vec[B])*B%p
def _is_prime(n):return n>=2 and j(n%A for A in C(2,P(n**.5)+1))
def verify_swar_sb_u7_and_stageB():
	Bj=D.load_data();u=Bj[AU];Dy=Bj[Bg]['kap'];D1,D2,AV,Dz,Bk=u['GA'],u['GB'],u['SMAT'],u['FAC6'],u['UMATS'];Bl=[[o(A,B)for(A,B)in A]for A in u[AT]];D3=[o(A,B)for(A,B)in u['EMB_W']];Bm=D0(AV,AV);b=AA.Random(20261120);AW=0;D4=0x8000800080008000;Bn=D.rand_below;Bo=b.getrandbits
	for m in C(2000):
		D5=b.random()<G/9.;Bp=48 if D5 else 0;Bq=0;Br=J
		for D_ in C(16):
			Bs=[3520+Bn(Bo,2401)for A in C(4)];Bt=[Bn(Bo,8481)for A in C(4)];D6=[32768-A+Bp for A in Bs];A7=[D6[A]+Bt[A]for A in C(4)]
			if W(A>=65536 for A in A7):AW+=1
			D7=A7[0]|A7[1]<<16|A7[2]<<32|A7[3]<<48;Bq|=D7
			if W(Bt[A]+Bp>=Bs[A]for A in C(4)):Br=L
		if(Bq&D4!=0)!=Br:AW+=1
	AX=K
	for m in C(500):
		Bu=[b.randint(-450,450)for A in C(6)];Bv=[b.randint(-750,750)for A in C(6)]
		if not W(Bu)or not W(Bv):continue
		Bw=Bx=K
		for A2 in C(3):By=F(Bl[A2][A]*Bu[A]for A in C(6));Bz=F(Bl[A2][A]*Bv[A]for A in C(6));Ar=D.U_BN254*D3[A2]*(By*By);B_=Ar-Bz*Bz;Bw+=O(B_.real**2+B_.imag**2);Bx+=O(Ar.real**2+Ar.imag**2)
		AX=B(AX,I(Bw-Bx))
	C0=D._primes_upto(16383);As=C0[1:];V=(1<<64)-1
	if D._P17_G_CACHE is S:
		D8=D._primes_upto((1<<17)-1);n=[]
		for E in D8:
			if E>=16384:
				if D.U_BN254%E==0:n.append(E);continue
				if E&7 not in(1,3):continue
				At=D._ppow_h([0,1,0,0,0,0],E,E);At[1]=(At[1]-1)%E;A8=D._pgcd(At,D.H_COEFFS,E)
				if A(A8)>1:
					C1=D._pmod([-A%E for A in D.G_LEAD_COEFFS],A8,E)
					if A(D._pgcd(C1,A8,E))>1:n.append(E);continue
					q=D._ppowmod(C1,(E-1)//2,A8,E);q[0]=(q[0]-1)%E
					if A(D._pgcd(q,A8,E))>1:n.append(E)
		D._P17_G_CACHE=n
	n=D._P17_G_CACHE;A9=l(As+n,reverse=L);AY,Au=[],[];D9=(1<<64)-1
	for E in A9:
		C2=J
		for(C3,C4)in g(AY):
			if C4*E<=D9:AY[C3]=C4*E;Au[C3].append(E);C2=L;break
		if not C2:AY.append(E);Au.append([E])
	AZ=AL(c(AY,Au));C5=[]
	for(C6,DA)in AZ:p=C6<<64-C6.bit_length();Av=((1<<128)-1)//p-(1<<64);C5.append((p,Av,[X(1<<64,A,p)for A in C(1,8)],[(A,X(A,-1,1<<64),V//A)for A in DA]))
	Aw=[2]+A9;Aa=0;Ab=0;DB=k.sumprod
	for m in C(20):
		v=b.getrandbits(390)|1<<389
		for m in C(3):v*=Aw[b.randrange(A(Aw))]
		if n:v*=n[b.randrange(A(n))]
		C7=As[b.randrange(A(As))]
		if v.bit_length()+3*C7.bit_length()<=511:v*=C7**3
		Ax=1;C8=(v&-v).bit_length()-1;DC=v>>C8;Ax<<=C8;AB=[DC>>64*A&V for A in C(8)];Ay=30
		for(p,Av,Ac,C9)in C5:
			Ay+=66+4*A(C9);Az=AB[0]+DB(AB[1:],Ac);AC=Az&V;DD=Az>>64&V;DE=Az>>128;A_=AC+DD*Ac[0]+DE*Ac[1];AD=A_&V;AE=A_>>64&V;DF=A_>>128
			if DF:AD+=Ac[1];AE+=AD>>64;AD&=V
			if AE>=p:AE-=p
			CA=Av*AE;B0=(CA&V)+AD;DG=(CA>>64)+AE+(B0>>64)+1&V;B0&=V;A0=AD-DG*p&V
			if A0>B0:A0=A0+p&V
			if A0>=p:A0=A0-p&V
			for(E,CB,DH)in C9:
				if A0*CB&V<=DH:
					while L:
						Ay+=50;CC=[0]*8;B1=0
						for AF in C(8):CD=AB[AF]-B1;B2=1 if CD<0 else 0;CE=(CD&V)*CB&V;CC[AF]=CE;B1=(CE*E>>64)+B2
						if B1==0:AB=CC;Ax*=E
						else:break
		Ab=B(Ab,Ay);DI=F(AB[A]<<64*A for A in C(8));B3=v;CF=1
		for E in Aw:
			while B3%E==0:B3//=E;CF*=E
		if Ax!=CF or DI!=B3:Aa+=1
	CG,DJ,Bk,AV,Bm,CH=D.build_exact_int_geom(u);B4=Bi
	def DK(a):
		if Q(-A for A in a)<Q(a):return J
		for D in C(6):
			E=B4(DJ[D],a)
			if E<0:return J
			if E==0:
				A=_mv6(Bk[D],a);F=[-A for A in A]
				if Q(F if Q(F)<Q(A)else A)<Q(a):return J
		for H in(AV,Bm):
			B=_mv6(H,a);G=[-A for A in B]
			if Q(G if Q(G)<Q(B)else B)<Q(a):return J
		return L
	A3=[]
	for E in C(101,1800,2):
		if not _is_prime(E):continue
		for h in C(E):
			if _eval_poly_mod(D.H_COEFFS,h,E)==0:
				CI=-((D.U_BN254+1)%E*_eval_poly_mod(D.W_COEFFS,h,E)+2)%E
				if CI==0:continue
				CJ=X(CI,-1,E)
				if X(CJ,(E-1)//2,E)==1:
					for B5 in C(1,(E+1)//2):
						if B5*B5%E==CJ:A3.append((E,h,B5));break
		if A(A3)>=24:break
	DL=36*CH;DM=P(H(11e1/(D2[0][0]/D1[0][0])*CH));Z=[]
	for DN in C(-2,3):
		for DO in C(-2,3):
			for DP in C(-2,3):
				for DQ in C(-2,3):
					for DR in C(-2,3):
						for Ad in C(-2,3):
							T=[Ad,DR,DQ,DP,DO,DN]
							if W(T)and(B6:=B4(CG,T))<=DL and DK(T):Z.append((B6,T))
	Z.sort(key=lambda x:x[0]);Z=Z[:80];x,AG=[],[]
	for DS in C(1,3):
		for DT in C(-2,3):
			for DU in C(-2,3):
				for DV in C(-2,3):
					for DW in C(-2,3):
						AH=[(A,B7,B6)for A in C(-6,7)if(B6:=B4(CG,(B7:=[A,DW,DV,DU,DT,DS])))<=DM]
						if AH:
							x.append((A(AH),[A[1]for A in AH],[A[2]for A in AH]))
							for(m,B7,DX)in AH:AG.append((B7,DX,A(AG)))
						if A(x)>=50:break
					if A(x)>=50:break
				if A(x)>=50:break
			if A(x)>=50:break
		if A(x)>=50:break
	y={(B,D):0 for B in C(A(Z))for D in C(A(AG))};Ae=0
	for(E,h,AI)in A3:
		DY=[_eval_zk_mod(A,h,E)for(B,A)in Z];DZ=[_eval_zk_mod(A,h,E)for(A,B,B)in AG];B8={}
		for(N,Da)in g(DY):B8.setdefault(Da,[]).append(N)
		for(Af,Db)in g(DZ):
			AJ=AI*Db%E;Dc=(E-AJ)%E
			for N in B8.get(AJ,()):y[N,Af]+=1;Ae+=1
			for N in B8.get(Dc,()):y[N,Af]+=1;Ae+=1
	a=4;CK={A:0 for A in y};CL={Q(A):B for(A,C,B)in AG};CM=[A for(A,B)in Z];CN=A(t(CM))<A(CM);CO=B9=BA=0;BB=S;BC=L
	for(E,h,AI)in A3:
		BD=X(AI,-1,E);z=(E+a-1)//a;d=A(Z);Ag=[0]*z;CP=[0]*d;CQ=[0]*d
		for(N,(m,T))in g(Z):e=_eval_zk_mod(T,h,E)*BD%E;M=e//a;Ag[M]+=1;CP[N]=M;CQ[N]=N<<8|e&a-1
		Ah=[0]*(z+1);BE=[0]*z;Ai=0;Aj=Bh((z+15)//8+1);CR=0
		for M in C(z):
			Ah[M]=Ai;BE[M]=Ai
			if Ag[M]:Aj[M>>3]|=1<<(M&7);CR+=1
			Ai+=Ag[M];Ag[M]=0
		if CR>R(z,d):BC=J
		Ah[z]=Ai;CS=[0]*d
		if BB is S:BB=bytes(Aj)
		for N in C(d):M=CP[N];CT=BE[M];CS[CT]=CQ[N];BE[M]=CT+1
		for(AK,AM,m)in x:
			A4=_eval_zk_mod(AM[0],h,E)
			for BF in(1,-1):
				BG=A4 if BF==1 else-(A4+AK-1)%E;BH=(A4+AK-1)%E if BF==1 else-A4%E;Dd=[(BG//a,BH//a)]if BG<=BH else[(BG//a,z-1),(0,BH//a)]
				for(Ak,De)in Dd:
					AN=De-Ak+1;CO+=AN;assert AN<=8,f"1-byte occ_bm overflow: n_span={AN} > 8";CU=Ak>>3;Df=Ak&7;Dg=Aj[CU]|Aj[CU+1]<<8;CV=Dg>>Df&(1<<AN)-1
					if CV==0:continue
					for A2 in C(AN):
						if CV>>A2&1:
							B9+=1;BA+=1;M=Ak+A2
							for Dh in C(Ah[M],Ah[M+1]):
								CW=CS[Dh];e=M*a|CW&a-1;N=CW>>8;q=(e-A4)%E if BF==1 else(-e-A4)%E
								if q<AK:CK[N,CL[Q(AM[q])]]+=1
	CX=F(1 for A in y if CK[A]!=y[A]);BI=BJ=BK=0;AO=(1<<64)-1;A1=835
	for U in((1<<44)+7,(1<<55)-55):
		for r in(0,1,255,256,U-1,U-A1,U-A1+5,U-100):
			for AP in(1,-1):
				BL=r if AP==1 else-(r+A1-1)%U;A5=(r+A1-1)%U if AP==1 else-r%U;Di=AL(C(BL>>8,(A5>>8)+1))if BL<=A5 else AL(C(BL>>8,U+255>>8))+AL(C(0,(A5>>8)+1))
				for BM in Di:
					AQ=BM<<8;CY=((AQ-r if BM>=r>>8 else U-r+AQ)if AP==1 else A5-AQ if BM<=A5>>8 else A5+U-AQ)&AO
					for BN in(0,1,7,127,128,254,255):
						BO=AQ+BN
						if BO>=U:continue
						BP=(BO-r)%U if AP==1 else(-BO-r)%U;CZ=BN+CY&AO if AP==1 else CY-BN&AO
						if(CZ<A1)!=(BP<A1)or BP<A1 and CZ!=BP:BI+=1
		BQ=[b.randrange(U)for A in C(6)];Dj=[A&268435455 for A in BQ];Dk=[A>>28 for A in BQ];Dl=(1<<64)%U
		for m in C(32):
			T=[b.randrange(0,8192)for A in C(6)];Ca=F(T[A]*Dj[A]for A in C(6));BR=F(T[A]*Dk[A]for A in C(6));Cb=BR>>36;Dm=(BR<<28)+Ca&AO;Dn=(BR<<28&AO)+Ca>>64;Cb+=Dn;B2=(Dm+Cb*Dl)%U
			if B2!=F(T[A]*BQ[A]for A in C(6))%U:BK+=1
	Cc=[];Cd={}
	for(N,(Do,T))in g(Z):Cd.setdefault(Q(T[1:]),[]).append((T[0],N,T))
	for Al in Cd.values():Al.sort();Cc.append(Al)
	s,AC,Dp=A3[0];BS=X(Dp,-1,s);Dq=_eval_zk_mod([1,0,0,0,0,0],AC,s)*BS%s;i=(s+a-1)//a;d=A(Z);Ce=[0]*i;Cf=[0]*d;Cg=[0]*d
	for(N,(Do,T))in g(Z):e=_eval_zk_mod(T,AC,s)*BS%s;M=e//a;Ce[M]+=1;Cf[N]=M;Cg[N]=N<<8|e&a-1
	AR=[0]*(i+1);BT=[0]*i;f=0
	for M in C(i):AR[M]=f;BT[M]=f;f+=Ce[M]
	AR[i]=f;Ch=[0]*d
	for N in C(d):M=Cf[N];Ch[BT[M]]=Cg[N];BT[M]+=1
	Am=[0]*i;Ci=[0]*d;Cj=[0]*d;BU=0
	for Al in Cc:
		BV=S;An=0
		for(Ad,N,T)in Al:An=(An+Dq)%s if BV is not S and Ad==BV+1 else _eval_zk_mod(T,AC,s)*BS%s;BV=Ad;M=An//a;Am[M]+=1;Ci[BU]=M;Cj[BU]=N<<8|An&a-1;BU+=1
	AS=[0]*(i+1);BW=[0]*i;f=0;Ck=Bh((i+15)//8+1)
	for M in C(i):
		AS[M]=f;BW[M]=f
		if Am[M]:Ck[M>>3]|=1<<(M&7)
		f+=Am[M];Am[M]=0
	AS[i]=f;Cl=[0]*d
	for AF in C(d):M=Ci[AF];Cl[BW[M]]=Cj[AF];BW[M]+=1
	BX=bytes(Ck)==BB;BY=AS==AR and j(l(Cl[AS[A]:AS[A+1]])==l(Ch[AR[A]:AR[A+1]])for A in C(i))and BX
	if not BY:BJ=1
	Cm={A:0 for A in y}
	for(E,h,AI)in A3:
		BD=X(AI,-1,E);Cn=[0]*E;Co=[0]*A(Z)
		for(N,(m,T))in g(Z):e=_eval_zk_mod(T,h,E)*BD%E;Cn[e]+=1;Co[N]=e
		Ao=[0]*(E+1);BZ=[0]*E;f=0
		for Ba in C(E):Ao[Ba]=f;BZ[Ba]=f;f+=Cn[Ba]
		Ao[E]=f;Cp=[0]*A(Z)
		for N in C(A(Z)):e=Co[N];Cp[BZ[e]]=N;BZ[e]+=1
		for(AK,AM,m)in x:
			for q in C(AK):
				AJ=_eval_zk_mod(AM[q],h,E);Af=CL[Q(AM[q])]
				for Cq in(AJ,-AJ%E):
					for Dr in C(Ao[Cq],Ao[Cq+1]):Cm[Cp[Dr],Af]+=1
	Cr=F(1 for A in y if Cm[A]!=y[A]);Bb=0;Ap=w(468/14);Aq=[(0,Ap+1),(883.,960+Ap+1),(1767.,1920+Ap+1)];Cs=j(Aq[A][1]<Aq[A+1][0]for A in C(A(Aq)-1))
	for Ds in(0,1,2):
		for m in C(50):
			Bc=F(b.uniform(55.25,6e1)for A in C(Ds))
			if Bc>14e1:continue
			Ct=b.uniform(K,B(.5,R(11e1,168.-Bc)));Cu=468.-Bc-Ct;Cv=b.randint(8,R(Ap,P(Cu/14.)));Dt=[Cu/Cv]*Cv;Du=F(w(16.*A)for A in Dt);Cw=w(7488.)-Du-w(16.*Ct)
			if Cw<=2240:
				if not W(A<=Cw<=B for(A,B)in Aq):Bb+=1
	Bd=0
	for m in C(1000):
		Cx=b.randint(6400,8000);Cy=Cx-2720;Dv=32768-Cy;Cz=b.randint(0,Cy+200);Dw=Cz+48+Dv&32768!=0;Dx=Cx-48-Cz<=2720
		if Dw!=Dx:Bd+=1
	A6=P(2.**45.352);Be=[(A,B)for A in(0,400,795)for B in(0,1,(1<<32)-1,1<<32,(1<<32)+1,(1<<44)+12345,A6-1)];Bf=[A*A6+B for(A,B)in Be];C_=A(t(Bf))==A(Be)and j(0<=A<1<<56 for A in Bf)and j((A//A6,A%A6)==(B,C)for(A,(B,C))in c(Bf,Be))and 0*A6+0!=0*A6+(1<<32);return Y(ok=CX==0 and BC and BI==0 and BJ==0 and BX and BK==0 and BY and Cr==0 and CN and AW==0 and Aa==0 and Cs and Bb==0 and Bd==0 and C_ and AX<=1e-12 and Ae>=1400,zero_float_geom=L,det_occ_bound_ok=BC,flat_array_zero_dict_build=L,flat_sbu7_exact_ok=BX,zero_sort_exact_ok=BY,exact_slot_cutoff_M_t=L,packed_8b_u64_wrap_errors=BI,band2_a0_line_build_errors=BJ,split28_6coord_res_errors=BK,band0_block_direct_apply_mismatches=Cr,qa_stored_in_record=J,qa_ties_tested=CN,scalar_swar_10k_errors=AW,p2_shift_threshold_errors=Bd,a_slot_64bit_linear_ok=C_,max_ng_invariance_bits=AX,p14_primes=A(C0),p17_g_split_primes=A(n),p17_strip_odd_primes=A(A9),p17_word_chunks=A(AZ),p14_zero_gcd_gm_ok=Aa==0 and Ab<=D.C_SB and A(AZ)*66+A(A9)*4+30+1600<=D.C_SB,p14_strip_ops_max=Ab,p14_strip_ops_e16=A(AZ)*66+A(A9)*4+30+800,p14_strip_errors=Aa,stageB_window_disjoint=Cs,stageB_window_false_neg=Bb,sb_u7_hits=Ae,sb_u7_mismatches=CX,sb_total=CO,sb_occ=B9,sb_ent=BA,sb_occ_skip_pct=H(1e2*(G-BA/B(1,B9)),2))
def verify_12d_descent_lattices():
	AL=D.load_data();AN=AL[AU];g=D.load_witnesses();AO=[[o(A,B)for(A,B)in A]for A in AN[AT]];BW=[o(A,B)for(A,B)in AN['EMB_W']];u={A:[F(B[A]*AO[D][1]**A for A in C(6))for D in C(3)]for(A,B)in D.F_REC_COEFFS.items()};AP,Bx=6.*O(D.U_BN254),6.*O(D.P_BN254);Ap=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];AQ=_det_int
	def d(a,b):
		A=[0]*11
		for E in C(6):
			if a[E]:
				for B in C(6):A[E+B]+=a[E]*b[B]
		for F in C(10,5,-1):
			G=A[F]
			if G:
				A[F]=0
				for B in C(6):A[F-6+B]-=G*D.H_COEFFS[B]
		return A[:6]
	def Aq(poly_num,denom):
		B=denom;E,A=[],poly_num[:]
		for K in C(6):
			E.append(A)
			if K<5:
				F=[0]+A[:5];G=A[5]
				if G:
					for H in C(6):F[H]-=G*D.H_COEFFS[H]
				A=F
		J=I(AQ([[E[B][A]for B in C(6)]for A in C(6)]));assert J%B**6==0;return J//B**6
	def BX(a,b):
		H=[F(a[A]*D.ZK_NUM[A][B]for A in C(6))for B in C(6)];I=[F(b[A]*D.ZK_NUM[A][B]for A in C(6))for B in C(6)];A,B=d(H,H),d(I,I);M=d(D.W_COEFFS,A);N=Aq([(D.U_BN254+1)*M[C]+2*A[C]+B[C]for C in C(6)],9);E=[[1,0,0,0,0,0],A];G=[[1,0,0,0,0,0],B]
		for Q in C(3):E.append(d(E[-1],A));G.append(d(G[-1],B))
		J=[0]*6
		for(K,O)in D.F_REC_COEFFS.items():
			P=d(d(O,E[K//2]),G[4-K//2])
			for L in C(6):J[L]+=P[L]
		return Aq(J,3**8),N
	def Ar(vec,mod):A=X(3,-1,mod);return[F(vec[A]*D.ZK_NUM[A][B]for A in C(6))*A%mod for B in C(6)]
	As=Q(Q(A.real for A in A)for A in AO);At=Q(Q(A.imag for A in A)for A in AO);l=k.sumprod
	def AR(a,b,need_f=L):
		N=P=K;V=B(B(I(A)for A in a),B(I(A)for A in b),1);M=B(0,V.bit_length()-40);Q=h(1<<M);R=[A/Q for A in a];S=[A/Q for A in b]
		for A in C(3):
			T=o(l(As[A],R),l(At[A],R));U=o(l(As[A],S),l(At[A],S));E,F=T*T,U*U;G=((D.U_BN254+1)*BW[A]+2.)*E+F;P+=O(G.real*G.real+G.imag*G.imag)+4.*M
			if need_f:H,J=E*E,F*F;L=u[8][A]*H*H+u[6][A]*H*E*F+u[4][A]*H*J+u[2][A]*E*J*F+u[0][A]*J*J;N+=O(L.real*L.real+L.imag*L.imag)+16.*M
		return N,P
	BY=O(AL[Ao]['cells']['4']);m=[k.factorial(A)for A in C(13)];AS=[]
	for v in C(2):
		for x in C(2):
			for y in C(5):
				Au=16-16*v-9*x-4*y
				if Au<0:continue
				for AV in C(R(Au,12-v-x-y)+1):
					AW=AV+y+x+v
					if AW==0:continue
					AX=m[12]//(m[12-AW]*m[AV]*m[y]*m[x]*m[v])*(1<<AW);AS.append((AX,(AV,y,x,v)))
	Av,A6=[],0
	for(AX,_)in AS:A6+=AX;Av.append(A6)
	Aw=A6//2==AL[Ao]['cells']['4']
	def BZ(rng_loc):A=rng_loc;G=B6.bisect_left(Av,A.randrange(A6)+1);B,C,D,E=AS[G][1];F=[1]*B+[2]*C+[3]*D+[4]*E+[0]*(12-B-C-D-E);A.shuffle(F);return[B*(1 if A.getrandbits(1)else-1)if B else 0 for B in F]
	Ax=D.build_exact_int_geom(AN)[0];Ba=AA.Random(42);Ay=AA.Random(20261121);A7=AY=L;A8=K;A9=0;p=0;Az,A_,AZ,Aa,a,b=[],[],[],[],[],[]
	for f in g[AE]:
		q,M,Ab,B0=f[0],D.b62d(f[1]),D.b62d(f[2]),D.b62d(f[3]);Ac=M.bit_length();Az.append(Ac);A_.append(q);Bb=X(3,-1,M);Ad=[1]
		for _ in C(5):Ad.append(Ad[-1]*Ab%M)
		B1=[F(D.ZK_NUM[B][A]*Ad[A]for A in C(6))*Bb%M for B in C(6)];V=B1+[-B0*A%M for A in B1];B2=X(V[0],-1,M);Ae=[[M if A==0 else 0 for A in C(12)]]+[[-V[A]*B2%M-(M if-V[A]*B2%M>M//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];e.bareiss_lll_12d(Ae,Ax,1,1,J,11,40,(9,10));N=[[Ae[B][A]for B in C(12)]for A in C(12)]
		if I(AQ(N))!=M:A7=J
		for Z in C(12):
			r=[N[A][Z]for A in C(6)];AB=[N[6+A][Z]for A in C(6)]
			if(_eval_zk_mod(r,Ab,M)-B0*_eval_zk_mod(AB,Ab,M))%M!=0:A7=J
		AC=[N[A][0]+N[A][1]for A in C(12)];B3,B4=BX(AC[:6],AC[6:])
		if B3%M!=0 if q=='f'else B4%M!=0:AY=J
		Bc,Bd=AR(AC[:6],AC[6:],L);A8=B(A8,I(O(B3)-Bc),I(O(B4)-Bd));AD=(O(M)+BY)/12.;AF=Ac if q=='f'else K;AG=Ac if q=='g'else K;Be=F(A*D.rho((48.*AD+B-AF)/59.)*D.rho((12.*AD+AP+C-AG)/59.)for(A,B,C)in e.QBINS);Af=[];B5=[]
		for _ in C(60):
			z=BZ(Ba);U=[l(N[A],z)for A in C(12)];S=B(I(A).bit_length()for A in U);p=B(p,S)
			if S>=48:A9+=1
			V,A0=AR(U[:6],U[6:],L);B5.append((V,A0));a.append(V-48.*AD);b.append(A0-12.*AD-AP);Af.append(D._rho_fast((V-AF)/59.)*D._rho_fast((A0-AG)/59.))
		e._SQ_NORMS_CACHE[q,M]=B5;e._SQ_BASIS_CACHE[q,M]=Ae;AZ.append(H(F(Af)/A(Af)/B(Be,1e-300),2))
		for B7 in(16,64,128):
			Bf=O(.5*(pi**6/72e1)*B7**12);B8=(O(M)+Bf)/12.;Bg=F(A*D._rho_fast((48.*B8+B-AF)/59.)*D._rho_fast((12.*B8+AP+C-AG)/59.)for(A,B,C)in e.QBINS);Ag=[]
			for _ in C(32):
				B9=[Ay.gauss(K,G)for A in C(12)];Bh=n(F(A*A for A in B9));Bi=B7*Ay.random()**(G/12.);z=[P(H(A*Bi/Bh))for A in B9]
				if not W(z):z[0]=1
				U=[l(N[A],z)for A in C(12)];S=B(I(A).bit_length()for A in U);p=B(p,S)
				if S>=48:A9+=1
				V,A0=AR(U[:6],U[6:],L);Ag.append(D._rho_fast((V-AF)/59.)*D._rho_fast((A0-AG)/59.))
			Aa.append(F(Ag)/A(Ag)/B(Bg,1e-300))
	a.sort();b.sort()
	def AH(arr,qv):C=arr;return H(C[R(A(C)-1,B(0,i(qv*A(C))-1))],2)
	BA=j(a[R(A(a)-1,w(B/6.*A(a)))]>=e.QBINS_LO[B][0]and b[R(A(b)-1,w(B/6.*A(b)))]>=e.QBINS_LO[B][1]for B in C(6));BB=[AH(a,(A+1)/6.)for A in C(6)];BC=[AH(b,(A+1)/6.)for A in C(6)];BD=j(BB[A]<=e.QBINS[A][1]and BC[A]<=e.QBINS[A][2]for A in C(6));BE=.1,.25,.5,.75,.9,G;s=Ah=L;Ai=0;AI=0;T=[0,0];E=D.P_BN254;Bj=X(3,-1,E);Bk=[-A%E for A in D.G_LEAD_COEFFS];BF=D._pinv_h(Bk,E)
	def Bl(a12,b12):A=b12;B=a12;C=[(A+B)%E for(A,B)in c(D._pmul_h(B[0],A[0],E),D._pmul_h(D._pmul_h(B[1],A[1],E),BF,E))];F=[(A+B)%E for(A,B)in c(D._pmul_h(B[0],A[1],E),D._pmul_h(B[1],A[0],E))];return C,F
	def BG(a):
		D,F,G,H,I,J=a;R=D*D;P=2*D*F;Q=2*D*G+F*F;O=2*(D*H+F*G);M=2*(D*I+F*H)+G*G;N=2*(D*J+F*I+G*H);A=2*(F*J+G*I)+H*H;B=2*(G*J+H*I);C=2*H*J+I*I;K=2*I*J;L=J*J
		if L:K+=2*L;C-=L;B-=2*L;N+=4*L;M-=3*L
		if K:C+=2*K;B-=K;A-=2*K;M+=4*K;O-=3*K
		if C:B+=2*C;A-=C;N-=2*C;O+=4*C;Q-=3*C
		if B:A+=2*B;N-=B;M-=2*B;Q+=4*B;P-=3*B
		if A:N+=2*A;M-=A;O-=2*A;P+=4*A;R-=3*A
		return[R%E,P%E,Q%E,O%E,M%E,N%E]
	def Bm(a12):A=a12;B=[(A+B)%E for(A,B)in c(BG(A[0]),D._pmul_h(BG(A[1]),BF,E))];C=[2*A%E for A in D._pmul_h(A[0],A[1],E)];return B,C
	def Bn(base12,exp_v):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(exp_v)[2:]:
			A=Bm(A)
			if B=='1':A=Bl(A,base12)
		return A
	for f in g[AM]:
		AJ=[D.b62d(A)for A in f[0].split()];Bo=[D.b62d(A)for A in f[1].split()];BH=[Bo[A*12:(A+1)*12]for A in C(6)];Bp=Bn(([1,0,0,0,0,0],[A%E for A in AJ]),D.R_BN254)
		if Bp[1]!=[0]*6 or not W(AJ):Ah=J
		BI=[[0]*12 for A in C(6)]
		for Z in C(12):
			r=[BH[A][Z]for A in C(6)];Bq=[F(r[A]*D.ZK_NUM[A][B]for A in C(6))*Bj%E for B in C(6)];Br=D._pmul_h(AJ,Bq,E);Aj=[3*A%E for A in Br];Aj=[A-E if A>E//2 else A for A in Aj]
			for BJ in C(6):
				BK=F(Ap[BJ][A]*Aj[A]for A in C(6))
				if BK%3!=0:s=J
				BI[BJ][Z]=BK//3
		N=BH+BI
		if I(AQ(N))!=E**6:s=J
		if not e.verify_bareiss_910_cert([[N[B][A]for B in C(12)]for A in C(12)],Ax,0xa8ccdee3ccdbd36d,1):s=J
		for Z in C(12):
			r=[N[A][Z]for A in C(6)];AB=[N[6+A][Z]for A in C(6)]
			if D._pmul_h(AJ,Ar(r,E),E)!=Ar(AB,E):s=J
			A1=B(I(A).bit_length()for A in r);S=B(I(A).bit_length()for A in AB);T[0]=B(T[0],A1);T[1]=B(T[1],S)
			if A1>=128 or S>=160:AI+=1
		Ak=[[N[B][A]for B in C(12)]for A in C(12)]
		for U in[Ak[A]+[]for A in C(12)]+[[A+D*B for(A,B)in c(Ak[A],Ak[B])]for A in C(12)for B in C(A+1,12)for D in(1,-1)]:
			A1=B(I(A).bit_length()for A in U[:6]);S=B(I(A).bit_length()for A in U[6:]);T[0]=B(T[0],A1);T[1]=B(T[1],S)
			if A1>=128 or S>=160:AI+=1
		Ai+=1
	from fractions import Fraction as A2;BL=[[A2(A,3)for A in A]for A in D.ZK_NUM]
	def Bs(a,b):
		A=[A2(0)]*11
		for F in C(6):
			for B in C(6):A[F+B]+=a[F]*b[B]
		for E in C(10,5,-1):
			G=A[E]
			if G:
				for B in C(6):A[E-6+B]-=G*D.H_COEFFS[B]
				A[E]=A2(0)
		return A[:6]
	def Al(p):return[P(F(Ap[B][A]*(3*p[A])for A in C(6)))//3 for B in C(6)]
	AK=[[Al(Bs(BL[A],BL[B]))for B in C(6)]for A in C(6)];Am=B(F(I(AK[B][D][A])for B in C(6)for D in C(6))for A in C(6));t=n(B(F(F(I(AK[C][A][B])for C in C(6))**2 for B in C(6))for A in C(6)));Bt=Al([A2(A)for A in D.W_COEFFS]);Bu={A:Al([A2(A)for A in D.F_REC_COEFFS[A]])for A in(0,2,4,6,8)};Bv=F(B(F(I(F(Bu[D][A]*AK[A][E][B]for A in C(6)))for E in C(6))for B in C(6))for D in(0,2,4,6,8));BM=B(F(I(F(Bt[A]*AK[A][D][B]for A in C(6)))for D in C(6))for B in C(6));BN=O(Bv)+7.*O(Am)+384.;BO=O((D.U_BN254+1)*BM+3.)+O(Am)+96.;BP=O(((D.U_BN254+1)*BM+2.)*2.**256+2.**320)+O(Am);BQ=H(6.*(O(t)+BN),2);BR=H(6.*(O(t)+BO),2);BS=H(6.*(O(t)+BP),2)
	def An(rb):return F((5-A)**2*(24*i((A+1)*rb/64.)**2+16*i((A+1)*rb/64.)*(i(A*rb/64.)if A else 1)+60*i((A+1)*rb/64.))for A in C(5))
	A3=i(BQ/64.);A4=i(BR/64.);A5=i(BS/64.);BT=B(An(O(t)+BN)+An(O(t)+BO)+450000,An(O(t)+BP)+150000);BU=B(4*(A3+A4)+4170*(A3+A4)+18990+41*A3*(6*A3+10)+41*A4*(6*A4+10),4*A5+4170*A5+9495+41*A5*(6*A5+10));BV=A9==0 and AI==0 and p<48 and T[0]<128 and T[1]<160 and A3<=40 and A4<=16 and A5<=32 and BT<e.NORMS and BU<e.TDIV;Bw=Aw and AY and A8<1e-08 and j(A>=G for A in AZ)and BA and BD and R(Aa)>=G and Ai==24 and A(g[AE])==24 and A(g[AM])==24;return Y(ok=A7 and s and Ah and Bw and BV,prenorm_gate_uniform_ok=BV,sq_gate_max_cb=p,bt_gate_max_ab=T,sq_gate_fails=A9,bt_gate_fails=AI,sq_nf_hi_bits=BQ,sq_ng_hi_bits=BR,bt_ng_hi_bits=BS,gate_norms_wc=BT,gate_tdiv_wc=BU,all_24_sq_reduced_live_by_bareiss_910=A7,all_24_boot_bareiss_910_certified=s,boot_gt_subgroup_ok=Ah,cells4_exact_cardinality_ok=Aw,special_q_count=A(g[AE]),special_q_sides=A_,special_q_bits=Az,exact_side_divisibility_ok=AY,boot_count=A(g[AM]),boot_candidates_gated=144*Ai,exact_int_vs_fp_max_err_bits=H(A8,12),paired_joint_smooth_ratios_r4=AZ,hi_radius_R16_128_min_paired_ratio=H(R(Aa),2),cf_sextiles_obs=BB,cg_sextiles_obs=BC,cf_quantiles_p10_25_50_75_90_max=[AH(a,A)for A in BE],cg_quantiles_p10_25_50_75_90_max=[AH(b,A)for A in BE],qbins_hi_6_of_6_ok=BD,qbins_lo_6_of_6_ok=BA)
def d(log2U,Lf=67.,Lg=66.5,Nf=377.35,Ng=463.26,excess=.120,t_dense=.732):
	A=t_dense;L=excess*2.**log2U;F=R(A*R(Lf,Lg),B(8.,O(L/25.)+O(3.)));G=K
	for(M,N)in((Nf/Lf,Lf),(Ng/Lg,Lg)):
		E=F/N
		if E>=A:continue
		I=(A-E)/2e2
		for P in C(200):J=E+I*(P+.5);G+=D.kappa_rho(M,J)*I/J
	return H(F,4),H(G,6)
def verify_live_filtsim_z6(log2U=13,seed=20261120,W_target=21,check_kernel=J,export_hx=J,texc_abs=S,drop_to=S,exc_override=S):
	Bc=exc_override;Bd=texc_abs;Be=export_hx;Bf=W_target;AM=check_kernel;AZ=AA.Random(seed);Bg=k.log(2.);x,y,Cj,Ck,Bh=67.,66.5,377.35,463.26,.120 if Bc is S else Bc;B7=(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1);Bi={(1,0):(1,0),(0,1):(1,-1),(-1,1):(0,-1),(-1,0):(-1,0),(0,-1):(-1,1),(1,-1):(0,1)}
	def Ar(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]
	def Z(a,b):
		if a>=0 and b>=0 or a<=0 and b<=0:return a,b,0
		if I(a)<=I(b):return 0,a+b,-a
		return a+b,0,b
	Bj={(A,B):(Z(A,B)[0]!=0)+(Z(A,B)[1]!=0)+(Z(A,B)[2]!=0)for A in C(-6,7)for B in C(-6,7)};Cl={(A,B):I(Z(A,B)[0])+I(Z(A,B)[1])+I(Z(A,B)[2])for A in C(-6,7)for B in C(-6,7)};Cm={(A,D):B(I(Z(A,D)[0]),I(Z(A,D)[1]),I(Z(A,D)[2]))for A in C(-6,7)for D in C(-6,7)}
	def z(v):A=Bj.get(v);return A if A is not S else(Z(v[0],v[1])[0]!=0)+(Z(v[0],v[1])[1]!=0)+(Z(v[0],v[1])[2]!=0)
	def Bk(v):A=Cl.get(v);return A if A is not S else I(Z(v[0],v[1])[0])+I(Z(v[0],v[1])[1])+I(Z(v[0],v[1])[2])
	def Cn(v):A=Cm.get(v);return A if A is not S else B(I(Z(v[0],v[1])[0]),I(Z(v[0],v[1])[1]),I(Z(v[0],v[1])[2]))
	def As(v):return v in Bi
	B8,B9=Cj/x,Ck/y;Bl=2.**x/(x*Bg);Co=2.**y/(y*Bg);Bm=Bl+Co;Cp=Bl/Bm;s=1<<log2U;Bn=P(H(s*Cp));Cq=s-Bn;m=P(H(Bh*s));Aa=.732;BA=R(Aa*R(x,y),B(8.,O(m/25.)+O(3.)));BB=D._primes_upto(P(w(2.**BA)));Cr=(A(BB)+5)//6;AN=s+2*Cr;At=400;Ab=[Aa+(G-Aa)*(A+.5)/At for A in C(At)];AO,AP=[],[];BC=BD=K
	for c in Ab:BC+=2.**(x*(c-G))/c;BD+=2.**(y*(c-G))/c;AO.append(BC);AP.append(BD)
	AO=[A/BC for A in AO];AP=[A/BD for A in AP];Cs=[D.kappa_rho(B8,A)for A in Ab];Ct=[D.kappa_rho(B9,A)for A in Ab];AB=[K]*AN;Au=[K]*AN;u=0;Bo=(G-Aa)/At;AQ=B6.bisect_left;Av=AZ.random;Aw=At-1;Cu=[AQ(AO,A/512.)for A in C(512)];Cv=[AQ(AO,(A+1)/512.)for A in C(512)];Cw=[AQ(AP,A/512.)for A in C(512)];Cx=[AQ(AP,(A+1)/512.)for A in C(512)];Bp=Bh*Bm/m
	for _ in C(Bn):A2=Av();o=P(A2*512.);p=AQ(AO,A2,Cu[o],Cv[o]);p=Aw if p>Aw else p;c=Ab[p]+(Av()-.5)*Bo;q=Bp*Cs[p]/2.**(x*c);AB[u]=G if q>G else q;Au[u]=x*c;u+=1
	for _ in C(Cq):A2=Av();o=P(A2*512.);p=AQ(AP,A2,Cw[o],Cx[o]);p=Aw if p>Aw else p;c=Ab[p]+(Av()-.5)*Bo;q=Bp*Ct[p]/2.**(y*c);AB[u]=G if q>G else q;Au[u]=y*c;u+=1
	Bq=[]
	for(BE,Ax)in((B8,x),(B9,y)):
		for T in C(0,A(BB),6):AR=BB[T];U=R(G,6.*D.kappa_rho(BE,O(AR)/Ax)/AR);AB[u]=U;Au[u]=O(AR);Bq.append((u,U,AR));u+=1
	AS=Br=K
	for(BE,Ax)in((B8,x),(B9,y)):
		Bs=BA/Ax;Bt=(Aa-Bs)/2e2
		for T in C(200):
			c=Bs+Bt*(T+.5);Bu=D.kappa_rho(BE,c)*Bt/c;AS+=Bu
			if Ax*c<=28.:Br+=Bu
	Cy=[A for A in C(s)if AB[A]>=.2];BF=[A for A in C(s)if AB[A]<.2];Ay=[];AT=K
	for T in BF:AT+=AB[T];Ay.append(AT)
	def Bv(lam):
		A=lam
		if A<3e1:
			E=exp(-A);C=G;D=0
			while L:
				C*=AZ.random()
				if C<=E:return D
				D+=1
		return B(0,P(H(A+n(A)*AZ.gauss(K,G))))
	d=1000000009;Bw=A8(A for B in C(2,50)for A in[X(B,(d-1)//6,d)]if(A*A-A+1)%d==0)
	def AC(v):return(v[0]+v[1]*Bw)%d
	AD=AZ.getrandbits
	if AM:
		Cz=d-1;A3=[];C_=A3.append
		for _ in C(AN):
			BG=AD(30)
			while BG>=Cz:BG=AD(30)
			C_(1+BG)
	else:A3=S
	M=[];Q=[t()for A in C(AN)];Az=AZ.random;D0=Ci.partial(D.rand_below,AD);BH=B6.bisect_left;Bx=A(BF)-1;D1=k.log;D2=[(A,AB[A])for A in Cy];By=[{}for A in C(m)]
	def D3(d,c,mv):
		if c in d:
			A=d[c];B=A[0]+mv[0],A[1]+mv[1]
			if B==(0,0):del d[c]
			else:d[c]=B
		else:d[c]=mv
	for(E,U,AR)in Bq:
		if U<=K:continue
		D4=G/AR;Bz=G/k.log1p(-U)if U<.999999 else K;N=-1
		while L:
			N=N+1 if Bz==K else N+1+P(D1(Az()or 1e-300)*Bz)
			if N>=m:break
			a=1
			while Az()<D4:a+=1
			B_=B7[D0(6)];D3(By[N],E,(a*B_[0],a*B_[1]))
	D5=Bj.get;D6=[BH(Ay,A*AT/4096.)for A in C(4096)];D7=[BH(Ay,(A+1)*AT/4096.)for A in C(4096)];D8=M.append
	for N in C(m):
		g=By[N]
		for(E,D9)in D2:
			if Az()<D9:
				AE=AD(3)
				while AE>=6:AE=AD(3)
				AF=B7[AE]
				if E in g:
					Ac=g[E];o=Ac[0]+AF[0],Ac[1]+AF[1]
					if o==(0,0):del g[E]
					else:g[E]=o
				else:g[E]=AF
		for _ in C(Bv(AT)):
			A2=Az();C0=P(A2*4096.);C1=BH(Ay,A2*AT,D6[C0],D7[C0]);AE=AD(3)
			while AE>=6:AE=AD(3)
			Ad=BF[Bx if C1>Bx else C1];AF=B7[AE]
			if Ad in g:
				Ac=g[Ad];o=Ac[0]+AF[0],Ac[1]+AF[1]
				if o==(0,0):del g[Ad]
				else:g[Ad]=o
			else:g[Ad]=AF
		C2=0
		for q in g.values():C3=D5(q);C2+=C3 if C3 is not S else z(q)
		DA=AS+C2
		if AM:
			Ae=0
			for(DB,q)in g.items():Ae+=(q[0]+q[1]*Bw)%d*A3[DB]
			Ae=-Ae%d
		else:Ae=0
		D8([g,1,AS,AS,DA,L,Ae])
		for E in g:Q[E].add(N)
	i={A for A in C(AN)if Q[A]}
	def BI(nalive,stack=S,seeds=S):
		I=seeds;K=stack;L=nalive;C=A;D=Q;U=M;N=i;V=N.discard;G=[A for A in N if C(D[A])==1]if I is S else AL(I);X=G.pop;Z=G.append
		while G:
			E=X();O=D[E]
			if C(O)!=1:continue
			P=A8(iter(O));F=U[P]
			if not F[5]:continue
			B=F[0]
			if K is not S:
				if W(C(D[A])<2 for A in B if A!=E):continue
				if AC(B[E])==0:continue
				K.append((E,Y(B),F[6]))
			F[5]=J;L-=1
			for H in B:
				R=D[H];R.discard(P);T=C(R)
				if T==1:Z(H)
				elif T==0:V(H)
			B.clear()
		return L
	e=BI(m);A_=A(i);DC=t(i);Af=[];C4=0;Ag=B(6 if Be else 2,P(D.TEXC_REL*s))if Bd is S else B(2,P(Bd));DD=e-A_
	while e-A_>Ag:
		C4+=1;AU=AL(C(m))
		def B0(x):
			while AU[x]!=x:AU[x]=AU[AU[x]];x=AU[x]
			return x
		for E in i:
			C5=Q[E]
			if A(C5)==2:
				DE,DF=C5;C6,C7=B0(DE),B0(DF)
				if C6!=C7:AU[C6]=C7
		BJ={}
		for T in C(m):
			N=M[T]
			if N[5]:C8=B0(T);BJ[C8]=BJ.get(C8,K)+N[4]
		C9=l(BJ.items(),key=lambda kv:-kv[1]);CA=e-A_-Ag;DG=B(1,R(CA//2+1,B(1,A(C9)//100)));DH={A for(A,B)in C9[:DG]};CB=J
		for T in C(m):
			N=M[T]
			if N[5]and B0(T)in DH:
				AG=N[0]
				if W(A(Q[B])<2 for B in AG):continue
				N[5]=J;e-=1;CB=L;AH=[]
				for b in AG:
					Ah=Q[b];Ah.discard(T);Ai=A(Ah)
					if Ai==1:AH.append(b)
					elif Ai==0:i.discard(b)
				AG.clear()
				if AH:e=BI(e,stack=Af,seeds=AH)
				if e-A(i)<=Ag:break
		if not CB:
			CC=l([(M[B][4],B)for B in C(m)if M[B][5]and j(A(Q[B])>=2 for B in M[B][0])],reverse=L)
			if not CC:break
			for(_,T)in CC[:B(1,CA//2)]:
				N=M[T]
				if not N[5]:continue
				AG=N[0]
				if W(A(Q[B])<2 for B in AG):continue
				N[5]=J;e-=1;AH=[]
				for b in AG:
					Ah=Q[b];Ah.discard(T);Ai=A(Ah)
					if Ai==1:AH.append(b)
					elif Ai==0:i.discard(b)
				AG.clear()
				if AH:e=BI(e,stack=Af,seeds=AH)
				if e-A(i)<=Ag:break
		A_=A(i)
	CD=A(DC-(i|{A for(A,B,B)in Af}));BK=0
	if AM:
		CE={A:A3[A]for A in i}
		for(B1,CF,DI)in B5(Af):
			BL=AC(CF[B1]);BM=F(AC(B)*CE[A]for(A,B)in CF.items()if A!=B1)%d;CG=-(DI+BM)*X(BL,-1,d)%d;CE[B1]=CG
			if CG!=A3[B1]:BK+=1
	AV,CH=64,255;A4=F(M[A][4]for A in C(m)if M[A][5])
	def AW(c):
		B=A(Q[c])
		if B<=2:return h(B-3)
		C=1e18
		for D in Q[c]:
			if As(M[D][0][c])and M[D][4]<C:C=M[D][4]
		return h(B-2)*C
	A5=[(AW(B),B)for B in C(AN)if 1<=A(Q[B])<=AV];A9.heapify(A5);BN=0;Aj=[];DJ=t(i)
	while A5 and A4/B(1,e)<Bf:
		DK,E=A9.heappop(A5);BO=A(Q[E])
		if BO==0 or BO>AV:continue
		CI=AW(E)
		if CI>DK+1e-09:A9.heappush(A5,(CI,E));continue
		if BO==1:
			Ak=A8(iter(Q[E]));Al=M[Ak][0]
			if not As(Al[E])or W(A(Q[B])<2 for B in Al if B!=E):continue
			Aj.append((E,Y(Al),M[Ak][6]));M[Ak][5]=J;e-=1;A4-=M[Ak][4]
			for b in Al:
				Q[b].discard(Ak)
				if 1<=A(Q[b])<=AV:A9.heappush(A5,(AW(b),b))
			Al.clear();continue
		Am=-1;CJ=1e18
		for f in Q[E]:
			if As(M[f][0][E])and M[f][4]<CJ:CJ=M[f][4];Am=f
		if Am<0:continue
		U=M[Am];AI=U[0];CK=Bi[AI[E]];CL=[A for A in Q[E]if A!=Am];AX=L;BP=-U[4];An={}
		for T in CL:
			N=M[T];A6=Ar(N[0][E],CK);Ao=z(A6)
			if N[1]+Bk(A6)*U[1]>CH:AX=J;break
			BP+=U[2]if Ao==1 else Ao*U[3];A0=N[0]
			for(V,BQ)in AI.items():
				r=A0.get(V);A1=Ar(A6,BQ);v=(-A1[0],-A1[1])if r is S else(r[0]-A1[0],r[1]-A1[1])
				if Cn(v)>CH:AX=J;break
				BP+=z(v)-(0 if r is S else z(r))
				if V!=E:
					if r is S:An[V]=An.get(V,0)+1
					elif v==(0,0):An[V]=An.get(V,0)-1
			if not AX:break
		if AX and W(A(Q[B])-1+An.get(B,0)<=0 for B in AI if B!=E):AX=J
		if not AX:continue
		if A4+BP>D.W_ROW*B(1,e-1):break
		Aj.append((E,Y(AI),U[6]))
		for T in CL:
			N=M[T];A0=N[0];A6=Ar(A0[E],CK);Ao=z(A6);N[1]+=Bk(A6)*U[1];CM=U[2]if Ao==1 else Ao*U[3];N[2]+=CM;N[3]+=U[3];A4+=CM
			if AM:N[6]=(N[6]-AC(A6)*U[6])%d
			for(V,BQ)in AI.items():
				r=A0.get(V);A1=Ar(A6,BQ)
				if r is S:v=-A1[0],-A1[1];A0[V]=v;Q[V].add(T);A4+=z(v)
				else:
					v=r[0]-A1[0],r[1]-A1[1];A4+=z(v)-z(r)
					if v==(0,0):
						del A0[V];Q[V].discard(T)
						if 1<=A(Q[V])<=AV:A9.heappush(A5,(AW(V),V))
					else:A0[V]=v
			N[4]=N[2]+F(z(A)for A in A0.values())
			for V in A0:
				if A(Q[V])<=AV:A9.heappush(A5,(AW(V),V))
			BN+=1
		U[5]=J;e-=1;A4-=U[4]
		for b in AI:
			Q[b].discard(Am)
			if 1<=A(Q[b])<=AV:A9.heappush(A5,(AW(b),b))
		AI.clear()
	AJ=[A for A in C(m)if M[A][5]];B2={B for A in AJ for B in M[A][0]};CN=A(DJ-(B2|{A for(A,B,B)in Aj}));BR=0
	if AM:
		CO={A:A3[A]for A in B2}
		for(B3,CP,DL)in B5(Aj):
			BL=AC(CP[B3]);BM=F(AC(B)*CO[A]for(A,B)in CP.items()if A!=B3)%d;CQ=-(DL+BM)*X(BL,-1,d)%d;CO[B3]=CQ
			if CQ!=A3[B3]:BR+=1
	BS,DM=D.C_UNIT_5,D.C_GEN_1;CR=Br/B(AS,1e-12);AY=A(AJ);BT=0
	if AM:
		for f in AJ:
			if(F(AC(B)*A3[A]for(A,B)in M[f][0].items())+M[f][6])%d!=0:BT+=1
	DN=l([(A(Q[B]),B)for B in C(s)if Q[B]]);AK={};Ap={};BU={};BV=0
	for(_,E)in DN:
		CS=BU.get(E,G);DO=l([(M[A][4],A)for A in Q[E]if A not in AK and As(M[A][0][E])])
		for(_,f)in DO:
			Aq=K
			for A7 in M[f][0]:
				if A7!=E and A7 in Ap and Ap[A7]>Aq:Aq=Ap[A7]
			a=Aq+.5*(CS-Aq)
			if Aq<a<CS:
				AK[f]=E;Ap[E]=a;BV+=1
				for A7 in M[f][0]:
					if A7!=E and BU.get(A7,G)>a:BU[A7]=a
				break
	BW=AY-BV;BX=CT=CU=CV=CW=K
	for f in AJ:
		DP=AK.get(f,-1);BY=CX=BZ=0;B4=K
		for(E,CY)in M[f][0].items():
			Ba=Au[E];DQ=E==DP
			for c in Z(CY[0],CY[1]):
				a=I(c)
				if a==0:continue
				BX+=G
				if a==1:CT+=G
				CZ=BS*a if a<=4 else DM;CU+=CZ
				if not DQ:
					B4+=CZ
					if a<=4 and Ba<=28.:
						if Ba<=14.:BY+=a
						elif Ba<=18.25:CX+=a
						else:BZ+=a
		Bb=M[f][3];B4+=Bb*BS
		if CR>K and Bb>K:BZ+=Bv(Bb*CR)
		Ca=BY//4;DR=BY-4*Ca;Cb=CX+DR;Cc=Cb//3;DS=Cb-3*Cc;DT=(BZ+DS)//2;DU=(3*Ca+2*Cc+DT)*BS;CV+=B4;CW+=B4-DU
	DV=CT/B(BX,G);DW=CU/B(BX,G);Cd=CW/B(CV,1e-12);Ce=A4/B(1,AY);Cf=Y(ok=BT==0 and CD==0 and CN==0 and BK==0 and BR==0 and AY>0 and BW>0 and BN>0 and Ce<=D.W_ROW and Cd<D.TAB_R_CAP,passes=C4,s0=DD,log2U=log2U,seed=seed,W_target=Bf,initial_rows=m,texc=Ag,ncols=A(B2),surplus=AY-A(B2),nrec=BV,N_sw=AY,N_l=BW,N_sw_U=H(AY/s,6),N_l_U=H(BW/s,6),avg_w=H(Ce,2),merges=BN,w_mid=H(AS,4),lsmall=H(BA,3),exp_unit=H(DV,5),k5_exp=H(DW,4),tab_r=H(Cd,5),kernel_errors=BT,post_peel_cols_lost=CD,post_merge_cols_lost=CN,repurge_stack_len=A(Af),merge_stack_len=A(Aj),repurge_backsub_errors=BK,merge_backsub_errors=BR)
	if Be:Cg=l([(Ap[AK[A]],AK[A],A)for A in AJ if A in AK]);Ch=[B for(A,B,A)in Cg];DX=t(Ch);DY=[A for A in AJ if A not in AK];i=l({B for A in AJ for B in M[A][0]});DZ=[A for A in i if A not in DX];Da=[(A,M[B][0][A],[(B,C)for(B,C)in M[B][0].items()if B!=A])for(C,A,B)in Cg];Db=[[(A,B)for(A,B)in M[A][0].items()]for A in DY];Cf['hx_export']=Y(rec_order=Ch,recorded_pivots=Da,live_col_set=DZ,live_rows_full=Db)
	return Cf
def verify_trim_pairs():
	a=2.**D.log2_U_z6(D.OP['lf'],D.OP['lg']);U=D.NU_SW_CAP*a;d=D.W_ROW;n=64.*U*d+1e1*U*(d*D.K5_CAP+364.+286.)+286e2*U;o=U*(2.*d*D.K5_CAP*D.TAB_R_CAP+364.+286.);q=D.NC27*a;b=[A*a*(o+A*a*(728.+D.DS))for A in(1e-12,1e-10,5.27e-08,1e-07,1.5e-07,D.NC27)];r=j(b[A]<=b[A+1]for A in C(A(b)-1))and b[-1]<=q*(o+q*(728.+D.DS))+p;Q=AA.Random(20261204);B=1000000009;A6=A8(A for C in C(2,50)for A in[X(C,(B-1)//6,B)]if(A*A-A+1)%B==0);E,N=20,1020;s=[Q.randrange(1,B)for A in C(E)];u=[Q.randrange(1,B)for A in C(5)];V=[[0]*E for A in C(N)];T=[[0]*5 for A in C(N)];A7=X(u[4],B-2,B)
	for K in C(N):
		A9=[K,(K+1)%E,(K+2)%E]if K<E else Q.sample(C(E),Q.randrange(2,6))
		for G in t(A9):e,v=Q.randrange(-3,4),Q.randrange(-3,4);e=e or(0 if v else 1);V[K][G]=(e+v*A6)%B
		for W in C(4):T[K][W]=Q.randrange(B)
		T[K][4]=-(F(V[K][A]*s[A]for A in C(E))+F(T[K][A]*u[A]for A in C(4)))*A7%B
	AB=[Q.randrange(1,B)for A in C(N)];Z=[[0]*E for A in C(E)];f=[[0]*5 for A in C(E)]
	for K in C(N):
		AC=AB[K];w=V[K];x=[(A,w[A])for A in C(E)if w[A]]
		for(G,AD)in x:
			y=AC*AD%B
			for(A0,AE)in x:Z[G][A0]=(Z[G][A0]+y*AE)%B
			for W in C(5):f[G][W]=(f[G][W]+y*T[K][W])%B
	A1=j(Z[A][B]==Z[B][A]for A in C(E)for B in C(E));I=[Z[A]+[-f[A][C]%B for C in C(5)]for A in C(E)];M=0
	for G in C(E):
		R=A8((A for A in C(M,E)if I[A][G]),S)
		if R is S:continue
		I[M],I[R]=I[R],I[M];g=X(I[M][G],B-2,B);I[M]=[A*g%B for A in I[M]]
		for O in C(E):
			if O!=M and I[O][G]:h=I[O][G];I[O]=[(I[O][A]-h*I[M][A])%B for A in C(E+5)]
		M+=1
	A2=[[I[A][E+B]for B in C(5)]for A in C(E)];AF=[[(F(V[A][B]*A2[B][D]for B in C(E))+T[A][D])%B for D in C(5)]for A in C(N)];P=0;J=[A[:]for A in AF];i=[]
	for G in C(5):
		R=A8((A for A in C(P,N)if J[A][G]),S)
		if R is S:continue
		J[P],J[R]=J[R],J[P];g=X(J[P][G],B-2,B);J[P]=[A*g%B for A in J[P]]
		for O in C(N):
			if O!=P and J[O][G]:h=J[O][G];J[O]=[(J[O][A]-h*J[P][A])%B for A in C(5)]
		i.append(G);P+=1
	l=[A for A in C(5)if A not in i];c=[0]*5
	if A(l)==1:
		c[l[0]]=1
		for(AG,G)in z(i):c[G]=-J[AG][l[0]]%B
	A3=[F(A2[D][A]*c[A]for A in C(5))%B for D in C(E)];A4=F(1 for A in C(N)if(F(V[A][B]*A3[B]for B in C(E))+F(T[A][B]*c[B]for B in C(5)))%B);m={A3[A]*X(s[A],B-2,B)%B for A in C(E)};A5=A1 and M==E and P==4 and A4==0 and A(m)==1 and 0 not in m;AH=D.K5_LLA==p and D.TAB_R_CAP==p and n<2.**58 and r and A5;return Y(ok=AH,mode='unconditional_cauchy_binet_gram_operator',h_trim_premise_eliminated=L,custom_post_merge_drop_eliminated=L,k5_lla_removed=D.K5_LLA==p,dropped_rows=0,merges_after_h3=0,N_M_cap_log2=H(k.log2(U),4),gram_setup_ir_log2=H(k.log2(n),4),gram_setup_budget_log2=58.,joint_bound_monotone_all_c_le_nc_ok=r,no_lower_bound_on_c_needed=L,adv_50x_z6_gram=Y(ok=A5,rows=N,cols=E,surplus_over_c=H((N-E)/E,1),dropped_rows=0,gram_symmetric=A1,rank_M_gram=M,full_rank_ok=M==E,rank_R_residual=P,all_1020_rows_kernel_errors=A4,unique_true_kernel_ratio_ok=A(m)==1))
def verify_live_trim_pair(seed=901):C='kernel_errors';D='post_merge_cols_lost';import gc;A=verify_live_filtsim_z6(log2U=17,seed=seed,W_target=22,check_kernel=L,texc_abs=12,exc_override=.25);gc.collect();B=verify_live_filtsim_z6(log2U=17,seed=seed+6,W_target=22,check_kernel=L,texc_abs=12,exc_override=.25);gc.collect();return Y(ok=A[r]and B[r]and A[u]>A[M]and B[u]>B[M]and A[D]==0 and B[D]==0 and A[C]==0 and B[C]==0,mode='unmodified_h3_for_cauchy_binet_gram',u17_s901=A,u17_s907=B)
def verify_live_filtsim_ladder(seed=901):import gc;B=verify_live_filtsim_z6(log2U=18,seed=seed,W_target=21,check_kernel=L);gc.collect();D=verify_live_filtsim_z6(log2U=19,seed=seed,W_target=21,check_kernel=L);gc.collect();F=D[Z]<B[Z]and D[b]<B[b];G=[17,18,19,20,21,22,23,59.69];E=[d(A)for A in G];H=j(E[A][1]>E[A+1][1]for A in C(A(E)-1))and E[-1][1]<.25;return Y(ok=B[r]and D[r]and F and H and 0<B[N]<=B[T]and D[N]==D[T],dim_monotonic_18_to_19=F,w_mid_monotone_to_zero_ok=H,w_mid_prod_per_side_zero=L,w_mid_ladder={str(A):Y(lsmall=B,w_mid=C)for(A,(B,C))in c(G,E)},u18=B,u19=D)
def verify_c6_pgf_and_hea_campaign():
	from fractions import Fraction as b;BM=D.load_data();Aj=BM[AU];Z=D.load_witnesses()['pgf_campaign'];M=Z['tower'];U,V,Bl=P(M['u_t']),P(M['p_t']),h(M['wa_lll']);E,AR,AC,z,A0=P(M['lb']),P(M['nA']),P(M['nB']),P(M['b_d2']),P(M['T_surv']);AS,BN=h(M['p_ecm']),P(M['miss_fb_step']);AD,d,f,Ak=1<<E,1<<AR,1<<AC,1<<A0;Al,Am,BO,BP=M['qbins_hi_f'],M['qbins_hi_g'],M['qbins_lo_f'],M['qbins_lo_g'];BQ,BR,An,AE=h(M['alpha_f']),h(M['alpha_g']),D.ZK_NUM,D.W_COEFFS;Ao=[-4-A if B==0 else-A for(B,A)in g(AE)];Bm=[[o(A,B)for(A,B)in A]for A in Aj[AT]];AV=n(2.);BS=D._pmul_h_q([b(A)for A in AE],[b(A)for A in Ao]);BT=D._ppow_h([0,1,0,0,0,0],V,V);Ap=D._ppow_h(BT,V,V);Aq=D._ppow_h(Ap,V,V);BU=D._ppow_h(Aq,V**3,V);Ar=BS==[b(6)]+[b(0)]*5 and 1+U*6==V and BU==[0,1,0,0,0,0]and Ap!=[0,1,0,0,0,0]and Aq!=[0,1,0,0,0,0];As=[b(A,3)for A in D.SIGMA_NUM];AW=[[b(1)]+[b(0)]*5,As]
	for _ in C(4):AW.append(D._pmul_h_q(AW[-1],As))
	At=Q(Q(P(3*AW[B][A])for B in C(6))for A in C(6));t=D._mh_k;Au=k.sumprod
	def AF(p):B=Q(Au(A,p)for A in At);E=Q(Au(A,B)for A in At);C=t(t(p,B,44),E,88);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def Av(pa2,pb2):A=pb2;B=t(AE,pa2,44);return AF((U*B[0]-A[0],U*B[1]-A[1],U*B[2]-A[2],U*B[3]-A[3],U*B[4]-A[4],U*B[5]-A[5]))//729
	def Aw(pa2,pb2):A=pa2;B=t(Ao,pb2,44);return AF((A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5]))//729
	def AG(xs):
		B=xs
		while A(B)>1:B=[B[C]*B[C+1]if C+1<A(B)else B[C]for C in C(0,A(B),2)]
		return B[0]if B else 1
	AH=D._primes_upto(AD);BV=[A for A in AH if A>2048];AX=[B for(A,B)in g(BV)if A%BN==0];Ax=AG(AX);BW,Ay,Az=AG([A for A in AH if A<=256]),AG([A for A in AH if 256<A<=2048]),AG([A for A in AH if 2048<A<=AD]);BX=Ay*Az;AI=D._isp;A_=D._brent;A1=k.gcd;B0=1<<2*E;Bn=f*f;BY=H(AS*1000)
	def B1(n):
		for B in(BW,Ay,Az):
			while n>1:
				A=A1(n,B)
				if A==1:break
				n//=A
			if n==1:return 1
		return n
	def B2(n):
		D=0
		while L:
			A=A1(n,BX)
			if A==1:break
			n//=A
			if A<65536 or AI(A):D+=1
			else:
				B=[A]
				while B:
					C=B.pop()
					if C<65536 or AI(C):D+=1
					else:E=A_(C);B.append(E);B.append(C//E)
		return D
	def BZ(side,q,sp_idx,n_fac):
		B=side<<56^q<<24^sp_idx<<8^1371938854
		for D in C(n_fac):
			A=(B^D)+0x9e3779b97f4a7c15&0xffffffffffffffff;A=(A^A>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;A=(A^A>>27)*0x94d049bb133111eb&0xffffffffffffffff
			if(A^A>>31)%1000>=BY:return J
		return L
	def B3(cof,b_a=d,b_b=f):
		D=b_b;B=cof
		if B==1:return L,[]
		if B<B0:return B<=D,[B]if B<=D else[]
		if B>D*D or AI(B):return J,[]
		E,G=[],[B]
		while G:
			C=G.pop()
			if C==1:continue
			if C<B0 or AI(C):
				if C>D:return J,[]
				E.append(C)
				if A(E)>2:return J,[]
				continue
			H=A_(C)
			if H==C:return J,[]
			G.append(H);G.append(C//H)
		I=F(1 for A in E if A>b_a);return A(E)-I<=1 and I<=1,E
	Ba=D.build_exact_int_geom(Aj)[0]
	def Bb(q,s,rho):
		D=[_eval_zk_mod([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];E=X(D[0],-1,q);B=[[0]*12 for A in C(12)];B[0][0]=q
		for A in C(1,6):B[A][A]=1;B[A][0]=-D[A]*E%q
		for A in C(6):B[6+A][6+A]=1;B[6+A][0]=rho*D[A]*E%q
		e.bareiss_lll_12d(B,Ba,121,25,J);return B,[([F(A[B]*An[B][D]for B in C(6))for D in C(6)],[F(A[6+B]*An[B][D]for B in C(6))for D in C(6)])for A in B]
	Bc=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def AY(cside,cq,av,bv):
		G=cside;B=cq;C=D._ppowmod([0,1],B,D.H_COEFFS,B)
		if A(C)<2:C+=[0]*(2-A(C))
		C[1]=(C[1]-1)%B
		for F in D._roots_mod(D._pgcd(C,D.H_COEFFS,B),B):
			J,H=_eval_zk_mod(av,F,B),_eval_zk_mod(bv,F,B)
			if H==0:continue
			E=J*X(H,-1,B)%B
			if E==0:continue
			I=_eval_poly_mod(AE,F,B)
			if G==0 and(U*I*E*E-1)%B==0 or G==1 and(E*E-4-I)%B==0:return G,B,F,E
	def B4(side,q,s,rho,b_a=d,b_b=f,first=J):
		X=first;Y=side;n,U=Bb(q,s,rho);c=d=0;J=[A[0]for A in U]+[[-A for A in A[0]]for A in U];K=[A[1]for A in U]+[[-A for A in A[1]]for A in U];o,p=(Aw,Av)if Y==0 else(Av,Aw)
		for(r,B)in g(Bc):
			if A(B)==3:R,T,e=B[0][0],B[1][0]+(0 if B[1][1]==1 else 12),B[2][0]+(0 if B[2][1]==1 else 12);E,F,L=J[R],J[T],J[e];G,H,M=K[R],K[T],K[e];N=E[0]+F[0]+L[0],E[1]+F[1]+L[1],E[2]+F[2]+L[2],E[3]+F[3]+L[3],E[4]+F[4]+L[4],E[5]+F[5]+L[5];O=G[0]+H[0]+M[0],G[1]+H[1]+M[1],G[2]+H[2]+M[2],G[3]+H[3]+M[3],G[4]+H[4]+M[4],G[5]+H[5]+M[5]
			elif A(B)==2:R,T=B[0][0],B[1][0]+(0 if B[1][1]==1 else 12);E,F=J[R],J[T];G,H=K[R],K[T];N=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5];O=G[0]+H[0],G[1]+H[1],G[2]+H[2],G[3]+H[3],G[4]+H[4],G[5]+H[5]
			else:N,O=Q(J[B[0][0]]),Q(K[B[0][0]])
			if not W(N)or not W(O):continue
			f=Q(A//3 for A in t(N,N,32));h=Q(A//3 for A in t(O,O,32));V=o(f,h)
			if V<=0:continue
			i=B1(V);j=not X and i<Ak;k,Z=B3(i,b_a,b_b)
			if not j and not k:continue
			P=p(f,h)
			if P%q!=0:continue
			P//=q
			if P<=0:continue
			l=B1(P)
			if j and l<Ak:d+=1
			if k:
				u,a=B3(l,b_a,b_b)
				if u and A1(V,Ax)==1 and A1(P,Ax)==1 and BZ(Y,q,r,A(Z)+A(a)+B2(V)+B2(P)):
					I=[0]*12
					for(v,w)in B:
						m=n[v]
						for b in C(12):I[b]+=m[b]if w==1 else-m[b]
					if A1(AF(N)//729,AF(O)//729)==1 or D.is_ideal_primitive_oh(I[:6],I[6:]):
						if X:return(I[:6],I[6:],a,Z)if Y==0 else(I[:6],I[6:],Z,a)
						c+=1
		return S if X else(c,d)
	AZ=lambda ps,qp,spy,rhp,b_a=d,b_b=f:B4(ps,qp,spy,rhp,b_a,b_b,L);AJ=lambda side,q,s,rho:B4(side,q,s,rho);B5={}
	def B6(u):
		A=B5.get(u)
		if A is S:A=D.rho(u);B5[u]=A
		return A
	Aa=lambda u:G if u<=G else B6(i(u*1024.)/1024.);Ab=lambda u:G if u<=G else B6(w(u*1024.)/1024.);B7=P(H(48*(AR-E)/(AC-E)));p=(AC-E)/48.;B8=[k.log1p(p/(E+A*p))if A<B7 else K for A in C(48)];B9=[k.log1p(p/(E+A*p))if A>=B7 else K for A in C(48)];Bd=[(0,[G]),(1,B8),(1,B9),(2,e._conv(B8,B9))]
	def BA(m,alp):m=i(m);return R(G,F(C*Aa((m-A*E-B*p+alp)/E)for(A,D)in Bd for(B,C)in g(D)if C and A*E+B*p+A*p<=m))
	BB=lambda m:G if A0>=m else R(G,B(G,A0/E)*Ab((w(m)-A0)/E));Ac=6.*O(U)
	def AK(side,q):D=O(q);A=(D+1e1)/12.;I=D if side==1 else K;J=D if side==0 else K;L=F(G/6.*BA(12.*A+Al[B]-I,BQ)*BA(12.*A+Ac+Am[B]-J,BR)for B in C(6));S=F(G/6.*BB(12.*A+BO[B]-I)*BB(12.*A+Ac+BP[B]-J)for B in C(6));M=12.*A+Al[-1]-I;N=12.*A+Ac+Am[-1]-J;T=B(K,G-(G-AS)*((M+N)/8.+4.));P,Q=M/E,N/E;U,V=B(Aa(P),1e-300),B(Aa(Q),1e-300);W=F((Ab(B(K,P-O(A)/E))/U+Ab(B(K,Q-O(A)/E))/V)/A for A in AX);return H(699.947008*L*T*B(K,G-W),2),H(1024.*R(G,S+L),2)
	N=L;u=[];a=L
	for((A2,BC,AL,BD,Ad),(AM,AN))in c(Z['live_d2_chains'][:2],Z['live_d2_expected'][:2]):
		T=AZ(*A2,d,f)
		if T is S or AL not in(T[2]if BC==0 else T[3])or not z<AL<=d<A2[1]:N=a=J;continue
		m=AY(BC,AL,T[0],T[1])
		if m is S:N=a=J;continue
		BE,BF=AJ(*m);BG,BH=AK(m[0],m[1])
		if BE!=AM[3]or BF!=AM[5]or I(BG-AM[2])>.02 or I(BH-AM[4])>.02:N=a=J
		u.append([m[0],m[1],1,BG,BE,BH,BF]);A3=AZ(*m,z,z)
		if A3 is S or Ad not in(A3[2]if BD==0 else A3[3])or not AD<Ad<=z<AL:N=a=J;continue
		v=AY(BD,Ad,A3[0],A3[1])
		if v is S:N=a=J;continue
		BI,AV=AJ(*v);BJ,BK=AK(v[0],v[1])
		if BI!=AN[3]or AV!=AN[5]or I(BJ-AN[2])>.02 or I(BK-AN[4])>.02:N=a=J
		u.append([v[0],v[1],2,BJ,BI,BK,AV])
	for((A2,BL,Ae),AO)in c(Z['live_d1_parents'][:2],Z['live_d1_expected'][:2]):
		T=AZ(*A2,d,f)
		if T is S or Ae not in(T[2]if BL==0 else T[3])or not AD<Ae<=d<A2[1]:N=J;continue
		x=AY(BL,Ae,T[0],T[1])
		if x is S:N=J;continue
		A4,A5=AJ(*x);A6,A7=AK(x[0],x[1])
		if A4!=AO[3]or A5!=AO[5]or I(A6-AO[2])>.02 or I(A7-AO[4])>.02:N=J
		u.append([x[0],x[1],1,A6,A4,A7,A5])
	for(Af,Ag,Be,Bf,Bg,Bh,Bi,Bj)in Z['live_ctrl_ideals'][:2]:
		A4,A5=AJ(Af,Ag,Be,Bf);A6,A7=AK(Af,Ag)
		if A4!=Bh or A5!=Bj or I(A6-Bg)>.02 or I(A7-Bi)>.02:N=J
		u.append([Af,Ag,0,A6,A4,A7,A5])
	A8=[[P(A[0]),D.b62d(A[1]),P(A[2]),D.b62d(A[3])/1e2,D.b62d(A[4]),D.b62d(A[5])/1e2,D.b62d(A[6])]for A in(A.split()for A in Z['compact_224_b62'].split(';'))]
	def A9(rs):I=rs;C=A(I);D=[A[3]for A in I];E=[A[4]for A in I];L=[A[5]for A in I];M=[A[6]for A in I];Q=F(E)/B(F(D),1e-12);S=F(E)/C;T=H(F((A-Q*B)**2 for(A,B)in c(E,D))/B(1,C-1)/B(S,1e-12),3);U=H(F((G+.5*A)**-G for A in D)/C,6);N=H(F((G+.5*A)**-G for A in D),3);J=l(A/B for(A,B)in c(E,D));O={str(A):Y(emp=H(F(A**B for B in E)/C,8),h_pgf_1_r1=H(F((G+B*(G-A))**-G for B in D)/C,8),h_pgf_05_r1=H(F((G+.5*B*(G-A))**-G for B in D)/C,8),ok=F(A**B for B in E)/C<=F((G+B*(G-A))**-G for B in D)/C and F(A**B for B in E)/C<=F((G+.5*B*(G-A))**-G for B in D)/C)for A in(K,.2,.5,.8)};return Y(n=C,mu_min=H(R(D),2),mu_max=H(B(D),2),M_min=R(E),M_max=B(E),n_zero=F(1 for A in E if A==0),nb_r1_p0=U,exp_p0_sum=N,direct_oe_p0=H(F(1 for A in E if A==0)/B(N,1e-12),4),min_M_over_mu=H(J[0],4),p05_M_over_mu=H(J[B(0,P(.05*C))],4),below_half_mu=F(1 for A in J if A<=.5),below_08_mu=F(1 for A in J if A<=.8),res_fano_v_over_m=T,mean_M_over_mu=H(F(J)/C,4),two_sided_surv_obs_over_up=H(F(M)/F(L),4),two_sided_surv_max_over_up=H(B(A/B for(A,B)in c(M,L)),4),pgf_ok=j(A[r]for A in O.values()),pgf=O)
	q,AP,AQ,AA,Ah=A9(A8),A9([A for A in A8 if A[2]==1]),A9([A for A in A8 if A[2]==2]),A9([A for A in A8 if A[2]==0]),A9(u);Bk=Ar and N and a and A(A8)==224 and A(u)==8 and q['n_zero']==0 and q['mu_min']>=25. and B(q[AB],AP[AB],AQ[AB],AA[AB])<3. and q[s]and AP[s]and AQ[s]and AA[s]and Ah[s]and q[y]>=G and q[Ai]<G and Ah[Ai]<G;return Y(ok=Bk,unified_bareiss_910_used=L,exact_ideal_primitivity_checked=L,tower_verified=Ar,live_16_usable_and_depth2_exact=N,live_4_depth2_2hop_chains_exact=a,tower_params=Y(u_t=U,p_t=V,lb=E,nA=AR,nB=AC,b_d2=z,T_surv=A0,ball_pts=1024,p_ecm=AS,miss_fb_primes=A(AX)),usable_thinning_totals=Z['usable_thinning_totals'],slot_d1_vs_ctrl_M_over_mu=H(AP[y]/AA[y],4),slot_d2_vs_ctrl_M_over_mu=H(AQ[y]/AA[y],4),all_224=q,slot_d1_100=AP,slot_d2_24=AQ,ctrl_100=AA,live_16=Ah)
def verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121):
	y=D.load_data();k=y[AU];E=y[Bg];AR=k['GA'];l=[[o(A,B)for(A,B)in A]for A in k[AT]];z,A0,Aq,Ar,As,AS=D.build_exact_int_geom(k);d=Bi;m=E['wa'];A1=E['wb'];p=E['ra0'];AV=E['rb0_ga'];q=m*P(H(p*p))*AS
	def AW(a,b):
		for A in C(6):
			if m*d(A0[A],a)+A1*d(A0[A],b)<0:return J
		return L
	AX=D.is_ideal_primitive_oh
	def AY(z):return((((z-2)*z+1)*z+2)*z*z-4)*z+3
	X=[o(.4+0.9j)**A for A in C(6)]
	for _ in C(150):
		for e in C(6):
			A2=G+0j
			for Q in C(6):
				if e!=Q:A2*=X[e]-X[Q]
			X[e]-=AY(X[e])/A2
	A3=[R(X,key=lambda r:I(r-l[A][1]))for A in C(3)];A4=lambda cs,z:F(B*z**A for(A,B)in g(cs));AZ=[A4([0,-2,-1,0,1,-1],A)for A in A3];Aa=[[A4(D.F_REC_COEFFS[B],A)for B in(0,2,4,6,8)]for A in A3];Ab=h(D.U_BN254)
	def Ac(G):
		B=[[K]*6 for A in C(6)]
		for D in C(6):
			for A in C(D+1):E=G[D][A]-F(B[D][C]*B[A][C]for C in C(A));B[D][A]=n(E)if D==A else E/B[A][A]
		return B
	def Ad(L):
		B=[[K]*6 for A in C(6)]
		for A in C(6):
			B[A][A]=G/L[A][A]
			for D in C(A):B[A][D]=-F(L[A][C]*B[C][D]for C in C(D,A))/L[A][A]
		return B
	A5=Ad(Ac(AR));A6=AA.Random(seed);Z=N=f=r=0;S=[];T=[];Ae=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2);s=t=0
	def Af(a,b):return W(F(A*B for(A,B)in c(A,a))%3==0 and F(A*B for(A,B)in c(A,b))%3==0 for A in Ae)
	while Z<n_tot:
		u=[A6.gauss(0,1)for A in C(12)];A7=A6.random()**(G/12.)/n(F(A*A for A in u));U=[P(H(F(A5[B][A]*u[B]*A7*p for B in C(A,6))))for A in C(6)];V=[P(H(F(A5[B][A]*u[6+B]*A7*AV for B in C(A,6))))for A in C(6)]
		if not W(U)or not W(V):continue
		A8=m*d(z,U);A9=A1*d(z,V)
		if A8+A9>q:continue
		Z+=1
		if 20*A8>17*q or 20*A9>17*q:continue
		if not AW(U,V):continue
		N+=1;AB=Af(U,V);s+=AB
		if AX(U,V):
			t+=AB;f+=1;AC=AD=K
			for Q in C(3):AE=F(l[Q][A]*U[A]for A in C(6));AF=F(l[Q][A]*V[A]for A in C(6));b,M=AE*AE,AF*AF;Ag,Ah,Ai,Aj,Ak=Aa[Q];Al=(((Ak*b+Aj*M)*b+Ai*M*M)*b+Ah*M*M*M)*b+Ag*M*M*M*M;Am=M+((Ab+1)*AZ[Q]+2.)*b;AC+=2.*O(I(Al));AD+=2.*O(I(Am))
			S.append(AC+D.CONTENT_BITS);T.append(AD)
		else:r+=1
	v=E['bins'];AG=F(A[2]for A in v);AH=F(A[0]*A[2]for A in v)/AG;AI=F(A[1]*A[2]for A in v)/AG;AJ=N/h(Z);AK=f/B(1,N);i=E['n_prim_in']/h(E['n_in']);w=F(S)/A(S);x=F(T)/A(T);AL=(AJ-E[a])/n(B(1e-12,E[a]*(G-E[a])/Z));AM=(AK-i)/n(i*(G-i)/B(1,N));An=n(F((A-w)**2 for A in S)/B(1,A(S)-1)/A(S));Ao=n(F((A-x)**2 for A in T)/B(1,A(T)-1)/A(T));AN=(w-AH)/An;AO=(x-AI)/Ao;j=217./729.;AP=s/h(B(1,N));AQ=(AP-j)/n(j*(G-j)/B(1,N));Ap=I(AL)<=2.5 and I(AM)<=2.5 and I(AN)<=2.5 and I(AO)<=2.5 and f+r==N and t==0 and I(AQ)<=2.5;return Y(ok=Ap,mod3_bad_cells=s,mod3_bad_frac=H(AP,4),mod3_bad_frac_exact=H(j,4),z_mod3_bad=H(AQ,2),mod3_bad_but_primitive=t,zero_float_fd_and_hnf=L,region='E12_JointVor',n_samples=Z,n_active=N,n_prim=f,n_nonprim=r,frac_reg=H(AJ,4),frac_reg_200k=E[a],z_frac_reg=H(AL,2),prim_rate=H(AK,4),prim_rate_200k=H(i,4),z_prim_rate=H(AM,2),mean_lnf=H(w,2),mean_lnf_200k=H(AH,2),z_lnf=H(AN,2),mean_lng=H(x,2),mean_lng_200k=H(AI,2),z_lng=H(AO,2))
def verify_live_genuine_c6_relation_filter(seed=20261120):import c6_adaptive as A;return A.verify_live_genuine_c6_relation_filter(seed=seed)
verify_live_bareiss_12d_lll=e.verify_live_bareiss_12d_lll
def verify_crt_sm_r2(seed=20261204):
	E=D.R_BN254;F=E*E;S=D._pmod;n=D._pgcd;J=D._ppowmod
	def N(cs,x,md):
		A=0
		for B in A0(cs):A=(A*x+B)%md
		return A
	def U(a,b,md):
		B=[0]*(A(a)+A(b)-1)
		for(C,D)in g(a):
			if D:
				for(E,F)in g(b):B[C+E]=(B[C+E]+D*F)%md
		while A(B)>1 and B[-1]==0:B.pop()
		return B
	O=AA.Random(seed);A1=D._roots_mod(D.H_COEFFS,E);A2=[A*D.H_COEFFS[A]%F for A in C(1,A(D.H_COEFFS))];P=[(A-N(D.H_COEFFS,A,F)*V(N(A2,A,E),-1,E))%F for A in A1];A3=A(P)==6 and q(N(D.H_COEFFS,A,F)==0 for A in P);b=L;c=0
	for d in P:Q=((D.U_BN254+1)*N(D.W_COEFFS,d,F)+2)%F;H=D._roots_mod([Q%E,0,1],E)[0];K=(H-(H*H+Q)*V(2*H%E,-1,E))%F;b&=(K*K+Q)%F==0 and K%E!=-K%E;c+=2
	def e(a0):
		if a0==0:return 0
		if V(a0,(E-1)//2,E)!=1:return M
		A,I=E-1,0
		while A%2==0:A//=2;I+=1
		F=2
		while V(F,(E-1)//2,E)!=E-1:F+=1
		J,K,B,G=I,V(F,A,E),V(a0,A,E),V(a0,(A+1)//2,E)
		while B!=1:
			H,D=1,B*B%E
			while D!=1:D=D*D%E;H+=1
			C=V(K,1<<J-H-1,E);J,K,B,G=H,C*C%E,B*C*C%E,G*C%E
		return G
	def A4(f):
		H=[f[0],f[2],f[4],f[6],1];U=(F-1)//2
		while L:
			I=J([O.randrange(E),O.randrange(1,E)],U,H,E);I[0]=(I[0]-1)%E;K=n(I,H,E)
			if A(K)==3:
				N=list(H);S=[0]*3
				for D in C(2,-1,-1):
					T=N[D+2]%E;S[D]=T
					for P in C(3):N[D+P]=(N[D+P]-T*K[P])%E
				break
		Q=[]
		for R in(K,S):
			B=e(R[0]);G=e((2*B-R[1])%E)
			if G is M:B=-B%E;G=e((2*B-R[1])%E)
			Q.append([B,G,1]);Q.append([B,-G%E,1])
		return Q
	W=L;f=h=i=0;o=[]
	for d in P:
		I=[0]*9
		for p in(0,2,4,6,8):I[p]=N(D.F_REC_COEFFS[p],d,F)
		A5=V(I[8],-1,F);I=[A*A5%F for A in I];X=[A%E for A in I];R=J([0,1],E,X,E);R=(R+[0])[:B(2,A(R))];R[1]=(R[1]-1)%E;W&=A(n(R,X,E))==1;A6=[A*X[A]%E for A in C(1,9)];M=[]
		for G in A4(X):r=S(I,G,F);assert q(A%E==0 for A in r);A7=[A//E for A in r];s=S(U(U(A7,[G[1],2],E),J(S(A6,G,E),F-2,G,E),E),G,E);M.append([(G[B]+E*(s[B]if B<A(s)else 0))%F for B in C(3)])
		j=[1]
		for G in M:j=U(j,G,F)
		W&=A(M)==4 and j==I;f+=A(M);o.append((I,M))
	A8,A9=o[0];T=[O.randrange(1,1<<40),O.randrange(1,1<<40)];Z=[O.randrange(1,1<<40),O.randrange(1,1<<40)];k=J(T,F-1,A8,F);W&=k[0]%E==1 and q(A%E==0 for A in k[1:])
	for G in A9:a=J(T,F-1,G,F);l=J(Z,F-1,G,F);m=J(S(U(T,Z,F),G,F),F-1,G,F);i+=a!=S(k,G,F);t=[(a[0]-1)//E,(a[1]if A(a)>1 else 0)//E];u=[(l[0]-1)//E,(l[1]if A(l)>1 else 0)//E];v=[(m[0]-1)//E,(m[1]if A(m)>1 else 0)//E];h+=(t[0]+u[0])%E!=v[0]or(t[1]+u[1])%E!=v[1]
	Q=((D.U_BN254+1)*N(D.W_COEFFS,P[0],F)+2)%F;H=D._roots_mod([Q%E,0,1],E)[0];K=(H-(H*H+Q)*V(2*H%E,-1,E))%F;w=(T[0]+T[1]*K)%F;x=(Z[0]+Z[1]*K)%F;y=V(w,E-1,F);z=V(x,E-1,F);AB=V(w*x%F,E-1,F);b&=y%E==1 and z%E==1 and((y-1)//E+(z-1)//E)%E==(AB-1)//E;return Y(ok=bool(A3 and b and W and c==12 and f==24 and i==0 and h==0),h_roots_r2=A(P),g_linear_factors_r2=c,f_quad_factors_r2=f,eps_f_bits=(F-1).bit_length(),eps_g_bits=(E-1).bit_length(),r2_limbs=8,iso_errs=i,hom_errs=h)
def _et_verify(M,E,seed=20261123):
	Y='ex_g_bits';Z='trunc_g_bits';a='ex_f_bits';b='trunc_f_bits';import random as A7;from fractions import Fraction as R;H=(1,473,344,58,71,434),(1,642,473,17,681,58),(1,344,642,434,199,17)
	if M._OHM_CACHE is None:M.is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	A8=M._OHM_CACHE;c=f(1 for A in H for B in U(6)for C in U(6)if A[B]*A[C]%729!=f(A8[B][C][D]*A[D]for D in U(6))%729);d=m({tuple(A%3 for A in A)for A in H})==3;A9=[[R(A,3)for A in A]for A in M.ZK_NUM];A=[A9[A][:]+[R(1 if A==B else 0)for B in U(6)]for A in U(6)]
	for B in U(6):
		e=v(C for C in U(B,6)if A[C][B]!=0);A[B],A[e]=A[e],A[B];AA=A[B][B];A[B]=[A/AA for A in A[B]]
		for I in U(6):
			if I!=B and A[I][B]:AB=A[I][B];A[I]=[A[I][C]-AB*A[B][C]for C in U(12)]
	AC=[A[6:]for A in A]
	def g(p):A=[f(R(p[A])*AC[A][B]for A in U(6))for B in U(6)];assert q(A.denominator==1 for A in A);return[A.numerator for A in A]
	AD={A:g(M.F_REC_COEFFS[A])for A in(8,6,4,2,0)};AE=g(M.G_LEAD_COEFFS);h=f(1 for A in H if[f(AD[C][B]*A[B]for B in U(6))%729 for C in(8,6,4,2,0)]!=[1,374,615,650,286]or[f(AE[B]*A[B]for B in U(6))%729,A[0]%729]!=[68,1]);i=A7.Random(seed);j=lambda x:6 if x%729==0 else v(A for A in U(6)if x//3**A%3!=0);S=T=0
	while T<1500:
		AF=[i.randrange(729)for A in U(6)];AG=[i.randrange(729)for A in U(6)];k=[f(AF[A]*B[A]for A in U(6))%729 for B in H];l=[f(AG[A]*B[A]for A in U(6))%729 for B in H]
		if x(k[A]%3==0 and l[A]%3==0 for A in U(3)):continue
		T+=1
		for n in U(3):
			N,O=k[n],l[n];F,G=N*N%729,O*O%729;o=j((V(F,4,729)+374*V(F,3,729)*G+615*F*F*G*G+650*F*V(G,3,729)+286*V(G,4,729))%729);p=j((68*F+G)%729)
			if(N%3==0 or O%3==0)and(o!=0 or p!=0)or N%3 and O%3 and(o!=2 or p<1):S+=1
	r=[(C,B)for B in U(7)for C in U(7)if not x((A*A+B*A+C)%7==0 for A in U(7))and(lambda z:[z.__setitem__(A-1,(z[A-1]-z[A]*B)%7)or z.__setitem__(A-2,(z[A-2]-z[A]*C)%7)for A in U(6,1,-1)]and z[0]%7==0 and z[1]%7==0)([3,3,0,2,1,5,1])];s=M.U_BN254%7;W=m(r)==3
	for(AH,AI)in r:
		C=lambda x,y:((x[0]*y[0]-x[1]*y[1]*AH)%7,(x[0]*y[1]+x[1]*y[0]-x[1]*y[1]*AI)%7);J=lambda x,y:((x[0]+y[0])%7,(x[1]+y[1])%7);P=C((0,1),(0,1));X=C(P,P);u=C(X,(0,1));D=(-u[0]+X[0]-P[0])%7,(-u[1]+X[1]-P[1]-2)%7;AJ=(8+5*D[0])%7,5*D[1]%7;AK=(30+6*D[0])%7,6*D[1]%7;AL=(-4-7*D[0])%7,-7*D[1]%7;AM=(-5-2*D[0])%7,-2*D[1]%7;AN=((s+1)*D[0]+2)%7,(s+1)*D[1]%7;w=y=z=0
		for A0 in U(7):
			for A2 in U(7):K=C((A0,A2),(A0,A2));Q=C(K,K);A3=J(C(Q,Q),J(C(AJ,C(Q,K)),J(C(AK,Q),J(C(AL,K),AM))));A4=J(AN,K);w+=A3==(0,0);y+=A4==(0,0);z+=A3==(0,0)==A4
		W=W and w==4 and y==2 and z==0
	L=(-13**5+13**4-13**2-26)%19;AO=[(-5-2*L)%19,0,(-4-7*L)%19,0,(30+6*L)%19,0,(8+5*L)%19,0,1];A5=[A for A in U(19)if f(AO[B]*V(A,B,19)for B in U(9))%19==0];A6=[A for A in U(19)if((M.U_BN254%19+1)*L+2+A*A)%19==0];AP=[A for A in U(19)if(A**6-2*A**5+A**4+2*A**3-4*A+3)%19==0]==[13]and m(A5)==4 and m(A6)==2 and not t(A5)&t(A6);return dict(ok=c==0 and d and h==0 and S==0 and W and AP and E[b]<=E[a]+1e-12 and E[Z]<=E[Y]+1e-12,hom_errs=c,distinct_3_primes_ok=d,coeff_mod729_errs=h,law_errs=S,tested=T,n_classes=E['n_classes'],ex_f_bits=A1(E[a],5),ex_g_bits=A1(E[Y],5),trunc_f_bits=A1(E[b],5),trunc_g_bits=A1(E[Z],5))