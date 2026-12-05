Ad='two_sided_surv_max_over_up'
b='N_l_U'
Z='N_sw_U'
V='N_sw'
U='ncols'
Aj='descent'
Be='pool_quad'
Bd=bytearray
AF='boot'
AE='special_q'
Ap=reversed
a='frac_reg'
A7='res_fano_v_over_m'
T='texc'
N='surplus'
AQ='EMB_ZK'
AP='t4_geom'
AY=next
t='mean_M_over_mu'
s='pgf_ok'
r='ok'
A6=list
o=complex
l=sorted
h=float
j=all
g=enumerate
c=zip
Y=dict
X=pow
W=any
S=None
O=tuple
R=min
P=int
L=True
K=.0
J=abs
I=False
H=round
G=1.
B=max
D=sum
A=len
C=range
import bisect as AX,functools as CK,heapq as z,json,math as Q,random
from fractions import Fraction as F
from math import ceil,exp,floor,log2,pi,sqrt
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC
E=Q.sumprod
def _mv6(Mat,v):A=Mat;return[E(A[0],v),E(A[1],v),E(A[2],v),E(A[3],v),E(A[4],v),E(A[5],v)]
def Cx(A,B):return[[D(A[E][C]*B[C][F]for C in C(6))for F in C(6)]for E in C(6)]
def Bc(G,v):return E(v,(E(G[0],v),E(G[1],v),E(G[2],v),E(G[3],v),E(G[4],v),E(G[5],v)))
def _det_int(Mat):
	E=A(Mat);B=[A[:]for A in Mat];G=J=1
	for D in C(E-1):
		if B[D][D]==0:
			F=AY((A for A in C(D+1,E)if B[A][D]),-1)
			if F<0:return 0
			B[D],B[F]=B[F],B[D];G=-G
		F=B[D][D]
		for H in C(D+1,E):
			for I in C(D+1,E):B[H][I]=(B[H][I]*F-B[H][D]*B[D][I])//J
		J=F
	return G*B[E-1][E-1]
def _eval_poly_mod(cs,s,p):
	A=0
	for B in Ap(cs):A=(A*s+B)%p
	return A
def _eval_zk_mod(vec,s,p):
	B=X(3,-1,p);A=[1]
	for E in C(5):A.append(A[-1]*s%p)
	return D(vec[B]*(D(M.ZK_NUM[B][C]*A[C]for C in C(6))%p)for B in C(6)if vec[B])*B%p
def _is_prime(n):return n>=2 and j(n%A for A in C(2,P(n**.5)+1))
def verify_swar_sb_u7_and_stageB():
	Bf=M.load_data();s=Bf[AP];Du=Bf[Be]['kap'];Cy,Cz,AR,Dv,Bg=s['GA'],s['GB'],s['SMAT'],s['FAC6'],s['UMATS'];Bh=[[o(A,B)for(A,B)in A]for A in s[AQ]];C_=[o(A,B)for(A,B)in s['EMB_W']];Bi=Cx(AR,AR);b=random.Random(20261120);AS=0;D0=0x8000800080008000;Bj=M.rand_below;Bk=b.getrandbits
	for k in C(2000):
		D1=b.random()<G/9.;Bl=48 if D1 else 0;Bm=0;Bn=I
		for Dw in C(16):
			Bo=[3520+Bj(Bk,2401)for A in C(4)];Bp=[Bj(Bk,8481)for A in C(4)];D2=[32768-A+Bl for A in Bo];A4=[D2[A]+Bp[A]for A in C(4)]
			if W(A>=65536 for A in A4):AS+=1
			D3=A4[0]|A4[1]<<16|A4[2]<<32|A4[3]<<48;Bm|=D3
			if W(Bp[A]+Bl>=Bo[A]for A in C(4)):Bn=L
		if(Bm&D0!=0)!=Bn:AS+=1
	AT=K
	for k in C(500):
		Bq=[b.randint(-450,450)for A in C(6)];Br=[b.randint(-750,750)for A in C(6)]
		if not W(Bq)or not W(Br):continue
		Bs=Bt=K
		for z in C(3):Bu=D(Bh[z][A]*Bq[A]for A in C(6));Bv=D(Bh[z][A]*Br[A]for A in C(6));An=M.U_BN254*C_[z]*(Bu*Bu);Bw=An-Bv*Bv;Bs+=log2(Bw.real**2+Bw.imag**2);Bt+=log2(An.real**2+An.imag**2)
		AT=B(AT,J(Bs-Bt))
	Bx=M._primes_upto(16383);Ao=Bx[1:];V=(1<<64)-1
	if M._P17_G_CACHE is S:
		D4=M._primes_upto((1<<17)-1);m=[]
		for E in D4:
			if E>=16384:
				if M.U_BN254%E==0:m.append(E);continue
				if E&7 not in(1,3):continue
				Ap=M._ppow_h([0,1,0,0,0,0],E,E);Ap[1]=(Ap[1]-1)%E;A5=M._pgcd(Ap,M.H_COEFFS,E)
				if A(A5)>1:
					By=M._pmod([-A%E for A in M.G_LEAD_COEFFS],A5,E)
					if A(M._pgcd(By,A5,E))>1:m.append(E);continue
					p=M._ppowmod(By,(E-1)//2,A5,E);p[0]=(p[0]-1)%E
					if A(M._pgcd(p,A5,E))>1:m.append(E)
		M._P17_G_CACHE=m
	m=M._P17_G_CACHE;A7=l(Ao+m,reverse=L);AU,Aq=[],[];D5=(1<<64)-1
	for E in A7:
		Bz=I
		for(B_,C0)in g(AU):
			if C0*E<=D5:AU[B_]=C0*E;Aq[B_].append(E);Bz=L;break
		if not Bz:AU.append(E);Aq.append([E])
	AV=A6(c(AU,Aq));C1=[]
	for(C2,D6)in AV:n=C2<<64-C2.bit_length();Ar=((1<<128)-1)//n-(1<<64);C1.append((n,Ar,[X(1<<64,A,n)for A in C(1,8)],[(A,X(A,-1,1<<64),V//A)for A in D6]))
	As=[2]+A7;AW=0;AX=0;D7=Q.sumprod
	for k in C(20):
		t=b.getrandbits(390)|1<<389
		for k in C(3):t*=As[b.randrange(A(As))]
		if m:t*=m[b.randrange(A(m))]
		C3=Ao[b.randrange(A(Ao))]
		if t.bit_length()+3*C3.bit_length()<=511:t*=C3**3
		At=1;C4=(t&-t).bit_length()-1;D8=t>>C4;At<<=C4;A8=[D8>>64*A&V for A in C(8)];Au=30
		for(n,Ar,AY,C5)in C1:
			Au+=66+4*A(C5);Av=A8[0]+D7(A8[1:],AY);A9=Av&V;D9=Av>>64&V;DA=Av>>128;Aw=A9+D9*AY[0]+DA*AY[1];AA=Aw&V;AB=Aw>>64&V;DB=Aw>>128
			if DB:AA+=AY[1];AB+=AA>>64;AA&=V
			if AB>=n:AB-=n
			C6=Ar*AB;Ax=(C6&V)+AA;DC=(C6>>64)+AB+(Ax>>64)+1&V;Ax&=V;x=AA-DC*n&V
			if x>Ax:x=x+n&V
			if x>=n:x=x-n&V
			for(E,C7,DD)in C5:
				if x*C7&V<=DD:
					while L:
						Au+=50;C8=[0]*8;Ay=0
						for AC in C(8):C9=A8[AC]-Ay;Az=1 if C9<0 else 0;CA=(C9&V)*C7&V;C8[AC]=CA;Ay=(CA*E>>64)+Az
						if Ay==0:A8=C8;At*=E
						else:break
		AX=B(AX,Au);DE=D(A8[A]<<64*A for A in C(8));A_=t;CB=1
		for E in As:
			while A_%E==0:A_//=E;CB*=E
		if At!=CB or DE!=A_:AW+=1
	CC,DF,Bg,AR,Bi,CD=M.build_exact_int_geom(s);B0=Bc
	def DG(a):
		if O(-A for A in a)<O(a):return I
		for D in C(6):
			E=B0(DF[D],a)
			if E<0:return I
			if E==0:
				A=_mv6(Bg[D],a);F=[-A for A in A]
				if O(F if O(F)<O(A)else A)<O(a):return I
		for H in(AR,Bi):
			B=_mv6(H,a);G=[-A for A in B]
			if O(G if O(G)<O(B)else B)<O(a):return I
		return L
	A0=[]
	for E in C(101,1800,2):
		if not _is_prime(E):continue
		for h in C(E):
			if _eval_poly_mod(M.H_COEFFS,h,E)==0:
				CE=-((M.U_BN254+1)%E*_eval_poly_mod(M.W_COEFFS,h,E)+2)%E
				if CE==0:continue
				CF=X(CE,-1,E)
				if X(CF,(E-1)//2,E)==1:
					for B1 in C(1,(E+1)//2):
						if B1*B1%E==CF:A0.append((E,h,B1));break
		if A(A0)>=24:break
	DH=36*CD;DI=P(H(11e1/(Cz[0][0]/Cy[0][0])*CD));Z=[]
	for DJ in C(-2,3):
		for DK in C(-2,3):
			for DL in C(-2,3):
				for DM in C(-2,3):
					for DN in C(-2,3):
						for AZ in C(-2,3):
							T=[AZ,DN,DM,DL,DK,DJ]
							if W(T)and(B2:=B0(CC,T))<=DH and DG(T):Z.append((B2,T))
	Z.sort(key=lambda x:x[0]);Z=Z[:80];u,AD=[],[]
	for DO in C(1,3):
		for DP in C(-2,3):
			for DQ in C(-2,3):
				for DR in C(-2,3):
					for DS in C(-2,3):
						AE=[(A,B3,B2)for A in C(-6,7)if(B2:=B0(CC,(B3:=[A,DS,DR,DQ,DP,DO])))<=DI]
						if AE:
							u.append((A(AE),[A[1]for A in AE],[A[2]for A in AE]))
							for(k,B3,DT)in AE:AD.append((B3,DT,A(AD)))
						if A(u)>=50:break
					if A(u)>=50:break
				if A(u)>=50:break
			if A(u)>=50:break
		if A(u)>=50:break
	v={(B,D):0 for B in C(A(Z))for D in C(A(AD))};Aa=0
	for(E,h,AF)in A0:
		DU=[_eval_zk_mod(A,h,E)for(B,A)in Z];DV=[_eval_zk_mod(A,h,E)for(A,B,B)in AD];B4={}
		for(N,DW)in g(DU):B4.setdefault(DW,[]).append(N)
		for(Ab,DX)in g(DV):
			AG=AF*DX%E;DY=(E-AG)%E
			for N in B4.get(AG,()):v[N,Ab]+=1;Aa+=1
			for N in B4.get(DY,()):v[N,Ab]+=1;Aa+=1
	a=4;CG={A:0 for A in v};CH={O(A):B for(A,C,B)in AD};CI=[A for(A,B)in Z];CJ=A(set(CI))<A(CI);CK=B5=B6=0;B7=S;B8=L
	for(E,h,AF)in A0:
		B9=X(AF,-1,E);w=(E+a-1)//a;d=A(Z);Ac=[0]*w;CL=[0]*d;CM=[0]*d
		for(N,(k,T))in g(Z):e=_eval_zk_mod(T,h,E)*B9%E;F=e//a;Ac[F]+=1;CL[N]=F;CM[N]=N<<8|e&a-1
		Ad=[0]*(w+1);BA=[0]*w;Ae=0;Af=Bd((w+15)//8+1);CN=0
		for F in C(w):
			Ad[F]=Ae;BA[F]=Ae
			if Ac[F]:Af[F>>3]|=1<<(F&7);CN+=1
			Ae+=Ac[F];Ac[F]=0
		if CN>R(w,d):B8=I
		Ad[w]=Ae;CO=[0]*d
		if B7 is S:B7=bytes(Af)
		for N in C(d):F=CL[N];CP=BA[F];CO[CP]=CM[N];BA[F]=CP+1
		for(AH,AI,k)in u:
			A1=_eval_zk_mod(AI[0],h,E)
			for BB in(1,-1):
				BC=A1 if BB==1 else-(A1+AH-1)%E;BD=(A1+AH-1)%E if BB==1 else-A1%E;DZ=[(BC//a,BD//a)]if BC<=BD else[(BC//a,w-1),(0,BD//a)]
				for(Ag,Da)in DZ:
					AJ=Da-Ag+1;CK+=AJ;assert AJ<=8,f"1-byte occ_bm overflow: n_span={AJ} > 8";CQ=Ag>>3;Db=Ag&7;Dc=Af[CQ]|Af[CQ+1]<<8;CR=Dc>>Db&(1<<AJ)-1
					if CR==0:continue
					for z in C(AJ):
						if CR>>z&1:
							B5+=1;B6+=1;F=Ag+z
							for Dd in C(Ad[F],Ad[F+1]):
								CS=CO[Dd];e=F*a|CS&a-1;N=CS>>8;p=(e-A1)%E if BB==1 else(-e-A1)%E
								if p<AH:CG[N,CH[O(AI[p])]]+=1
	CT=D(1 for A in v if CG[A]!=v[A]);BE=BF=BG=0;AK=(1<<64)-1;y=835
	for U in((1<<44)+7,(1<<55)-55):
		for q in(0,1,255,256,U-1,U-y,U-y+5,U-100):
			for AL in(1,-1):
				BH=q if AL==1 else-(q+y-1)%U;A2=(q+y-1)%U if AL==1 else-q%U;De=A6(C(BH>>8,(A2>>8)+1))if BH<=A2 else A6(C(BH>>8,U+255>>8))+A6(C(0,(A2>>8)+1))
				for BI in De:
					AM=BI<<8;CU=((AM-q if BI>=q>>8 else U-q+AM)if AL==1 else A2-AM if BI<=A2>>8 else A2+U-AM)&AK
					for BJ in(0,1,7,127,128,254,255):
						BK=AM+BJ
						if BK>=U:continue
						BL=(BK-q)%U if AL==1 else(-BK-q)%U;CV=BJ+CU&AK if AL==1 else CU-BJ&AK
						if(CV<y)!=(BL<y)or BL<y and CV!=BL:BE+=1
		BM=[b.randrange(U)for A in C(6)];Df=[A&268435455 for A in BM];Dg=[A>>28 for A in BM];Dh=(1<<64)%U
		for k in C(32):
			T=[b.randrange(0,8192)for A in C(6)];CW=D(T[A]*Df[A]for A in C(6));BN=D(T[A]*Dg[A]for A in C(6));CX=BN>>36;Di=(BN<<28)+CW&AK;Dj=(BN<<28&AK)+CW>>64;CX+=Dj;Az=(Di+CX*Dh)%U
			if Az!=D(T[A]*BM[A]for A in C(6))%U:BG+=1
	CY=[];CZ={}
	for(N,(Dk,T))in g(Z):CZ.setdefault(O(T[1:]),[]).append((T[0],N,T))
	for Ah in CZ.values():Ah.sort();CY.append(Ah)
	r,A9,Dl=A0[0];BO=X(Dl,-1,r);Dm=_eval_zk_mod([1,0,0,0,0,0],A9,r)*BO%r;i=(r+a-1)//a;d=A(Z);Ca=[0]*i;Cb=[0]*d;Cc=[0]*d
	for(N,(Dk,T))in g(Z):e=_eval_zk_mod(T,A9,r)*BO%r;F=e//a;Ca[F]+=1;Cb[N]=F;Cc[N]=N<<8|e&a-1
	AN=[0]*(i+1);BP=[0]*i;f=0
	for F in C(i):AN[F]=f;BP[F]=f;f+=Ca[F]
	AN[i]=f;Cd=[0]*d
	for N in C(d):F=Cb[N];Cd[BP[F]]=Cc[N];BP[F]+=1
	Ai=[0]*i;Ce=[0]*d;Cf=[0]*d;BQ=0
	for Ah in CY:
		BR=S;Aj=0
		for(AZ,N,T)in Ah:Aj=(Aj+Dm)%r if BR is not S and AZ==BR+1 else _eval_zk_mod(T,A9,r)*BO%r;BR=AZ;F=Aj//a;Ai[F]+=1;Ce[BQ]=F;Cf[BQ]=N<<8|Aj&a-1;BQ+=1
	AO=[0]*(i+1);BS=[0]*i;f=0;Cg=Bd((i+15)//8+1)
	for F in C(i):
		AO[F]=f;BS[F]=f
		if Ai[F]:Cg[F>>3]|=1<<(F&7)
		f+=Ai[F];Ai[F]=0
	AO[i]=f;Ch=[0]*d
	for AC in C(d):F=Ce[AC];Ch[BS[F]]=Cf[AC];BS[F]+=1
	BT=bytes(Cg)==B7;BU=AO==AN and j(l(Ch[AO[A]:AO[A+1]])==l(Cd[AN[A]:AN[A+1]])for A in C(i))and BT
	if not BU:BF=1
	Ci={A:0 for A in v}
	for(E,h,AF)in A0:
		B9=X(AF,-1,E);Cj=[0]*E;Ck=[0]*A(Z)
		for(N,(k,T))in g(Z):e=_eval_zk_mod(T,h,E)*B9%E;Cj[e]+=1;Ck[N]=e
		Ak=[0]*(E+1);BV=[0]*E;f=0
		for BW in C(E):Ak[BW]=f;BV[BW]=f;f+=Cj[BW]
		Ak[E]=f;Cl=[0]*A(Z)
		for N in C(A(Z)):e=Ck[N];Cl[BV[e]]=N;BV[e]+=1
		for(AH,AI,k)in u:
			for p in C(AH):
				AG=_eval_zk_mod(AI[p],h,E);Ab=CH[O(AI[p])]
				for Cm in(AG,-AG%E):
					for Dn in C(Ak[Cm],Ak[Cm+1]):Ci[Cl[Dn],Ab]+=1
	Cn=D(1 for A in v if Ci[A]!=v[A]);BX=0;Al=floor(468/14);Am=[(0,Al+1),(883.,960+Al+1),(1767.,1920+Al+1)];Co=j(Am[A][1]<Am[A+1][0]for A in C(A(Am)-1))
	for Do in(0,1,2):
		for k in C(50):
			BY=D(b.uniform(55.25,6e1)for A in C(Do))
			if BY>14e1:continue
			Cp=b.uniform(K,B(.5,R(11e1,168.-BY)));Cq=468.-BY-Cp;Cr=b.randint(8,R(Al,P(Cq/14.)));Dp=[Cq/Cr]*Cr;Dq=D(floor(16.*A)for A in Dp);Cs=floor(7488.)-Dq-floor(16.*Cp)
			if Cs<=2240:
				if not W(A<=Cs<=B for(A,B)in Am):BX+=1
	BZ=0
	for k in C(1000):
		Ct=b.randint(6400,8000);Cu=Ct-2720;Dr=32768-Cu;Cv=b.randint(0,Cu+200);Ds=Cv+48+Dr&32768!=0;Dt=Ct-48-Cv<=2720
		if Ds!=Dt:BZ+=1
	A3=P(2.**45.352);Ba=[(A,B)for A in(0,400,795)for B in(0,1,(1<<32)-1,1<<32,(1<<32)+1,(1<<44)+12345,A3-1)];Bb=[A*A3+B for(A,B)in Ba];Cw=A(set(Bb))==A(Ba)and j(0<=A<1<<56 for A in Bb)and j((A//A3,A%A3)==(B,C)for(A,(B,C))in c(Bb,Ba))and 0*A3+0!=0*A3+(1<<32);return Y(ok=CT==0 and B8 and BE==0 and BF==0 and BT and BG==0 and BU and Cn==0 and CJ and AS==0 and AW==0 and Co and BX==0 and BZ==0 and Cw and AT<=1e-12 and Aa>=1400,zero_float_geom=L,det_occ_bound_ok=B8,flat_array_zero_dict_build=L,flat_sbu7_exact_ok=BT,zero_sort_exact_ok=BU,exact_slot_cutoff_M_t=L,packed_8b_u64_wrap_errors=BE,band2_a0_line_build_errors=BF,split28_6coord_res_errors=BG,band0_block_direct_apply_mismatches=Cn,qa_stored_in_record=I,qa_ties_tested=CJ,scalar_swar_10k_errors=AS,p2_shift_threshold_errors=BZ,a_slot_64bit_linear_ok=Cw,max_ng_invariance_bits=AT,p14_primes=A(Bx),p17_g_split_primes=A(m),p17_strip_odd_primes=A(A7),p17_word_chunks=A(AV),p14_zero_gcd_gm_ok=AW==0 and AX<=M.C_SB and A(AV)*66+A(A7)*4+30+1600<=M.C_SB,p14_strip_ops_max=AX,p14_strip_ops_e16=A(AV)*66+A(A7)*4+30+800,p14_strip_errors=AW,stageB_window_disjoint=Co,stageB_window_false_neg=BX,sb_u7_hits=Aa,sb_u7_mismatches=CT,sb_total=CK,sb_occ=B5,sb_ent=B6,sb_occ_skip_pct=H(1e2*(G-B6/B(1,B5)),2))
def verify_12d_descent_lattices():
	AG=M.load_data();AH=AG[AP];f=M.load_witnesses();AI=[[o(A,B)for(A,B)in A]for A in AH[AQ]];BQ=[o(A,B)for(A,B)in AH['EMB_W']];q={A:[D(B[A]*AI[E][1]**A for A in C(6))for E in C(3)]for(A,B)in M.F_REC_COEFFS.items()};AJ,Br=6.*log2(M.U_BN254),6.*log2(M.P_BN254);Ak=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];AK=_det_int
	def d(a,b):
		A=[0]*11
		for D in C(6):
			if a[D]:
				for B in C(6):A[D+B]+=a[D]*b[B]
		for E in C(10,5,-1):
			F=A[E]
			if F:
				A[E]=0
				for B in C(6):A[E-6+B]-=F*M.H_COEFFS[B]
		return A[:6]
	def Al(poly_num,denom):
		B=denom;D,A=[],poly_num[:]
		for I in C(6):
			D.append(A)
			if I<5:
				E=[0]+A[:5];F=A[5]
				if F:
					for G in C(6):E[G]-=F*M.H_COEFFS[G]
				A=E
		H=J(AK([[D[B][A]for B in C(6)]for A in C(6)]));assert H%B**6==0;return H//B**6
	def BR(a,b):
		G=[D(a[A]*M.ZK_NUM[A][B]for A in C(6))for B in C(6)];H=[D(b[A]*M.ZK_NUM[A][B]for A in C(6))for B in C(6)];A,B=d(G,G),d(H,H);L=d(M.W_COEFFS,A);N=Al([(M.U_BN254+1)*L[C]+2*A[C]+B[C]for C in C(6)],9);E=[[1,0,0,0,0,0],A];F=[[1,0,0,0,0,0],B]
		for Q in C(3):E.append(d(E[-1],A));F.append(d(F[-1],B))
		I=[0]*6
		for(J,O)in M.F_REC_COEFFS.items():
			P=d(d(O,E[J//2]),F[4-J//2])
			for K in C(6):I[K]+=P[K]
		return Al(I,3**8),N
	def Am(vec,mod):A=X(3,-1,mod);return[D(vec[A]*M.ZK_NUM[A][B]for A in C(6))*A%mod for B in C(6)]
	An=O(O(A.real for A in A)for A in AI);Ao=O(O(A.imag for A in A)for A in AI);g=Q.sumprod
	def AL(a,b,need_f=L):
		N=O=K;U=B(B(J(A)for A in a),B(J(A)for A in b),1);L=B(0,U.bit_length()-40);P=h(1<<L);Q=[A/P for A in a];R=[A/P for A in b]
		for A in C(3):
			S=o(g(An[A],Q),g(Ao[A],Q));T=o(g(An[A],R),g(Ao[A],R));D,E=S*S,T*T;F=((M.U_BN254+1)*BQ[A]+2.)*D+E;O+=log2(F.real*F.real+F.imag*F.imag)+4.*L
			if need_f:G,H=D*D,E*E;I=q[8][A]*G*G+q[6][A]*G*D*E+q[4][A]*G*H+q[2][A]*D*H*E+q[0][A]*H*H;N+=log2(I.real*I.real+I.imag*I.imag)+16.*L
		return N,O
	BS=log2(AG[Aj]['cells']['4']);i=[Q.factorial(A)for A in C(13)];AM=[]
	for r in C(2):
		for s in C(2):
			for t in C(5):
				Ap=16-16*r-9*s-4*t
				if Ap<0:continue
				for AN in C(R(Ap,12-r-s-t)+1):
					AO=AN+t+s+r
					if AO==0:continue
					AR=i[12]//(i[12-AO]*i[AN]*i[t]*i[s]*i[r])*(1<<AO);AM.append((AR,(AN,t,s,r)))
	Aq,A1=[],0
	for(AR,_)in AM:A1+=AR;Aq.append(A1)
	Ar=A1//2==AG[Aj]['cells']['4']
	def BT(rng_loc):A=rng_loc;G=AX.bisect_left(Aq,A.randrange(A1)+1);B,C,D,E=AM[G][1];F=[1]*B+[2]*C+[3]*D+[4]*E+[0]*(12-B-C-D-E);A.shuffle(F);return[B*(1 if A.getrandbits(1)else-1)if B else 0 for B in F]
	As=M.build_exact_int_geom(AH)[0];BU=random.Random(42);At=random.Random(20261121);A2=AS=L;A3=K;A4=0;k=0;Au,Av,AT,AU,a,b=[],[],[],[],[],[]
	for e in f[AE]:
		l,F,AV,Aw=e[0],M.b62d(e[1]),M.b62d(e[2]),M.b62d(e[3]);AW=F.bit_length();Au.append(AW);Av.append(l);BV=X(3,-1,F);AY=[1]
		for _ in C(5):AY.append(AY[-1]*AV%F)
		Ax=[D(M.ZK_NUM[B][A]*AY[A]for A in C(6))*BV%F for B in C(6)];V=Ax+[-Aw*A%F for A in Ax];Ay=X(V[0],-1,F);AZ=[[F if A==0 else 0 for A in C(12)]]+[[-V[A]*Ay%F-(F if-V[A]*Ay%F>F//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];DESC.bareiss_lll_12d(AZ,As,1,1,I,11,40,(9,10));N=[[AZ[B][A]for B in C(12)]for A in C(12)]
		if J(AK(N))!=F:A2=I
		for Z in C(12):
			m=[N[A][Z]for A in C(6)];A5=[N[6+A][Z]for A in C(6)]
			if(_eval_zk_mod(m,AV,F)-Aw*_eval_zk_mod(A5,AV,F))%F!=0:A2=I
		A6=[N[A][0]+N[A][1]for A in C(12)];Az,A_=BR(A6[:6],A6[6:])
		if Az%F!=0 if l=='f'else A_%F!=0:AS=I
		BW,BX=AL(A6[:6],A6[6:],L);A3=B(A3,J(log2(Az)-BW),J(log2(A_)-BX));A7=(log2(F)+BS)/12.;A8=AW if l=='f'else K;A9=AW if l=='g'else K;BY=D(A*M.rho((48.*A7+B-A8)/59.)*M.rho((12.*A7+AJ+C-A9)/59.)for(A,B,C)in DESC.QBINS);Aa=[];B0=[]
		for _ in C(60):
			u=BT(BU);U=[g(N[A],u)for A in C(12)];S=B(J(A).bit_length()for A in U);k=B(k,S)
			if S>=48:A4+=1
			V,v=AL(U[:6],U[6:],L);B0.append((V,v));a.append(V-48.*A7);b.append(v-12.*A7-AJ);Aa.append(M._rho_fast((V-A8)/59.)*M._rho_fast((v-A9)/59.))
		DESC._SQ_NORMS_CACHE[l,F]=B0;DESC._SQ_BASIS_CACHE[l,F]=AZ;AT.append(H(D(Aa)/A(Aa)/B(BY,1e-300),2))
		for B1 in(16,64,128):
			BZ=log2(.5*(pi**6/72e1)*B1**12);B2=(log2(F)+BZ)/12.;Ba=D(A*M._rho_fast((48.*B2+B-A8)/59.)*M._rho_fast((12.*B2+AJ+C-A9)/59.)for(A,B,C)in DESC.QBINS);Ab=[]
			for _ in C(32):
				B3=[At.gauss(K,G)for A in C(12)];Bb=sqrt(D(A*A for A in B3));Bc=B1*At.random()**(G/12.);u=[P(H(A*Bc/Bb))for A in B3]
				if not W(u):u[0]=1
				U=[g(N[A],u)for A in C(12)];S=B(J(A).bit_length()for A in U);k=B(k,S)
				if S>=48:A4+=1
				V,v=AL(U[:6],U[6:],L);Ab.append(M._rho_fast((V-A8)/59.)*M._rho_fast((v-A9)/59.))
			AU.append(D(Ab)/A(Ab)/B(Ba,1e-300))
	a.sort();b.sort()
	def AA(arr,qv):C=arr;return H(C[R(A(C)-1,B(0,ceil(qv*A(C))-1))],2)
	B4=j(a[R(A(a)-1,floor(B/6.*A(a)))]>=DESC.QBINS_LO[B][0]and b[R(A(b)-1,floor(B/6.*A(b)))]>=DESC.QBINS_LO[B][1]for B in C(6));B5=[AA(a,(A+1)/6.)for A in C(6)];B6=[AA(b,(A+1)/6.)for A in C(6)];B7=j(B5[A]<=DESC.QBINS[A][1]and B6[A]<=DESC.QBINS[A][2]for A in C(6));B8=.1,.25,.5,.75,.9,G;n=Ac=L;Ad=0;AB=0;T=[0,0];E=M.P_BN254;Bd=X(3,-1,E);Be=[-A%E for A in M.G_LEAD_COEFFS];B9=M._pinv_h(Be,E)
	def Bf(a12,b12):A=b12;B=a12;C=[(A+B)%E for(A,B)in c(M._pmul_h(B[0],A[0],E),M._pmul_h(M._pmul_h(B[1],A[1],E),B9,E))];D=[(A+B)%E for(A,B)in c(M._pmul_h(B[0],A[1],E),M._pmul_h(B[1],A[0],E))];return C,D
	def BA(a):
		D,F,G,H,I,J=a;R=D*D;P=2*D*F;Q=2*D*G+F*F;O=2*(D*H+F*G);M=2*(D*I+F*H)+G*G;N=2*(D*J+F*I+G*H);A=2*(F*J+G*I)+H*H;B=2*(G*J+H*I);C=2*H*J+I*I;K=2*I*J;L=J*J
		if L:K+=2*L;C-=L;B-=2*L;N+=4*L;M-=3*L
		if K:C+=2*K;B-=K;A-=2*K;M+=4*K;O-=3*K
		if C:B+=2*C;A-=C;N-=2*C;O+=4*C;Q-=3*C
		if B:A+=2*B;N-=B;M-=2*B;Q+=4*B;P-=3*B
		if A:N+=2*A;M-=A;O-=2*A;P+=4*A;R-=3*A
		return[R%E,P%E,Q%E,O%E,M%E,N%E]
	def Bg(a12):A=a12;B=[(A+B)%E for(A,B)in c(BA(A[0]),M._pmul_h(BA(A[1]),B9,E))];C=[2*A%E for A in M._pmul_h(A[0],A[1],E)];return B,C
	def Bh(base12,exp_v):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(exp_v)[2:]:
			A=Bg(A)
			if B=='1':A=Bf(A,base12)
		return A
	for e in f[AF]:
		AC=[M.b62d(A)for A in e[0].split()];Bi=[M.b62d(A)for A in e[1].split()];BB=[Bi[A*12:(A+1)*12]for A in C(6)];Bj=Bh(([1,0,0,0,0,0],[A%E for A in AC]),M.R_BN254)
		if Bj[1]!=[0]*6 or not W(AC):Ac=I
		BC=[[0]*12 for A in C(6)]
		for Z in C(12):
			m=[BB[A][Z]for A in C(6)];Bk=[D(m[A]*M.ZK_NUM[A][B]for A in C(6))*Bd%E for B in C(6)];Bl=M._pmul_h(AC,Bk,E);Ae=[3*A%E for A in Bl];Ae=[A-E if A>E//2 else A for A in Ae]
			for BD in C(6):
				BE=D(Ak[BD][A]*Ae[A]for A in C(6))
				if BE%3!=0:n=I
				BC[BD][Z]=BE//3
		N=BB+BC
		if J(AK(N))!=E**6:n=I
		if not DESC.verify_bareiss_910_cert([[N[B][A]for B in C(12)]for A in C(12)],As,0xa8ccdee3ccdbd36d,1):n=I
		for Z in C(12):
			m=[N[A][Z]for A in C(6)];A5=[N[6+A][Z]for A in C(6)]
			if M._pmul_h(AC,Am(m,E),E)!=Am(A5,E):n=I
			w=B(J(A).bit_length()for A in m);S=B(J(A).bit_length()for A in A5);T[0]=B(T[0],w);T[1]=B(T[1],S)
			if w>=128 or S>=160:AB+=1
		Af=[[N[B][A]for B in C(12)]for A in C(12)]
		for U in[Af[A]+[]for A in C(12)]+[[A+D*B for(A,B)in c(Af[A],Af[B])]for A in C(12)for B in C(A+1,12)for D in(1,-1)]:
			w=B(J(A).bit_length()for A in U[:6]);S=B(J(A).bit_length()for A in U[6:]);T[0]=B(T[0],w);T[1]=B(T[1],S)
			if w>=128 or S>=160:AB+=1
		Ad+=1
	from fractions import Fraction as x;BF=[[x(A,3)for A in A]for A in M.ZK_NUM]
	def Bm(a,b):
		A=[x(0)]*11
		for E in C(6):
			for B in C(6):A[E+B]+=a[E]*b[B]
		for D in C(10,5,-1):
			F=A[D]
			if F:
				for B in C(6):A[D-6+B]-=F*M.H_COEFFS[B]
				A[D]=x(0)
		return A[:6]
	def Ag(p):return[P(D(Ak[B][A]*(3*p[A])for A in C(6)))//3 for B in C(6)]
	AD=[[Ag(Bm(BF[A],BF[B]))for B in C(6)]for A in C(6)];Ah=B(D(J(AD[B][D][A])for B in C(6)for D in C(6))for A in C(6));p=sqrt(B(D(D(J(AD[C][A][B])for C in C(6))**2 for B in C(6))for A in C(6)));Bn=Ag([x(A)for A in M.W_COEFFS]);Bo={A:Ag([x(A)for A in M.F_REC_COEFFS[A]])for A in(0,2,4,6,8)};Bp=D(B(D(J(D(Bo[E][A]*AD[A][F][B]for A in C(6)))for F in C(6))for B in C(6))for E in(0,2,4,6,8));BG=B(D(J(D(Bn[A]*AD[A][E][B]for A in C(6)))for E in C(6))for B in C(6));BH=log2(Bp)+7.*log2(Ah)+384.;BI=log2((M.U_BN254+1)*BG+3.)+log2(Ah)+96.;BJ=log2(((M.U_BN254+1)*BG+2.)*2.**256+2.**320)+log2(Ah);BK=H(6.*(log2(p)+BH),2);BL=H(6.*(log2(p)+BI),2);BM=H(6.*(log2(p)+BJ),2)
	def Ai(rb):return D((5-A)**2*(24*ceil((A+1)*rb/64.)**2+16*ceil((A+1)*rb/64.)*(ceil(A*rb/64.)if A else 1)+60*ceil((A+1)*rb/64.))for A in C(5))
	y=ceil(BK/64.);z=ceil(BL/64.);A0=ceil(BM/64.);BN=B(Ai(log2(p)+BH)+Ai(log2(p)+BI)+450000,Ai(log2(p)+BJ)+150000);BO=B(4*(y+z)+4170*(y+z)+18990+41*y*(6*y+10)+41*z*(6*z+10),4*A0+4170*A0+9495+41*A0*(6*A0+10));BP=A4==0 and AB==0 and k<48 and T[0]<128 and T[1]<160 and y<=40 and z<=16 and A0<=32 and BN<DESC.NORMS and BO<DESC.TDIV;Bq=Ar and AS and A3<1e-08 and j(A>=G for A in AT)and B4 and B7 and R(AU)>=G and Ad==24 and A(f[AE])==24 and A(f[AF])==24;return Y(ok=A2 and n and Ac and Bq and BP,prenorm_gate_uniform_ok=BP,sq_gate_max_cb=k,bt_gate_max_ab=T,sq_gate_fails=A4,bt_gate_fails=AB,sq_nf_hi_bits=BK,sq_ng_hi_bits=BL,bt_ng_hi_bits=BM,gate_norms_wc=BN,gate_tdiv_wc=BO,all_24_sq_reduced_live_by_bareiss_910=A2,all_24_boot_bareiss_910_certified=n,boot_gt_subgroup_ok=Ac,cells4_exact_cardinality_ok=Ar,special_q_count=A(f[AE]),special_q_sides=Av,special_q_bits=Au,exact_side_divisibility_ok=AS,boot_count=A(f[AF]),boot_candidates_gated=144*Ad,exact_int_vs_fp_max_err_bits=H(A3,12),paired_joint_smooth_ratios_r4=AT,hi_radius_R16_128_min_paired_ratio=H(R(AU),2),cf_sextiles_obs=B5,cg_sextiles_obs=B6,cf_quantiles_p10_25_50_75_90_max=[AA(a,A)for A in B8],cg_quantiles_p10_25_50_75_90_max=[AA(b,A)for A in B8],qbins_hi_6_of_6_ok=B7,qbins_lo_6_of_6_ok=B4)
def d(log2U,Lf=64.,Lg=64.,Nf=373.92,Ng=462.41,excess=.105,t_dense=.8):
	A=t_dense;J=excess*2.**log2U;E=R(A*R(Lf,Lg),B(8.,log2(J/25.)+log2(3.)));F=K
	for(L,N)in((Nf/Lf,Lf),(Ng/Lg,Lg)):
		D=E/N
		if D>=A:continue
		G=(A-D)/2e2
		for O in C(200):I=D+G*(O+.5);F+=M.kappa_rho(L,I)*G/I
	return H(E,4),H(F,6)
def verify_live_filtsim_z6(log2U=13,seed=20261120,W_target=19,check_kernel=I,export_hx=I,texc_abs=S,drop_to=S,exc_override=S):
	BM=exc_override;BN=texc_abs;BO=export_hx;BP=W_target;A7=check_kernel;o=random.Random(seed);BQ=Q.log(2.);p,q,CM,CN,Aq=64.,64.,373.92,462.41,.105 if BM is S else BM;Ar=(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1);BR={(1,0):(1,0),(0,1):(1,-1),(-1,1):(0,-1),(-1,0):(-1,0),(0,-1):(-1,1),(1,-1):(0,1)}
	def Aa(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]
	def Ab(a,b):
		if a>=0 and b>=0 or a<=0 and b<=0:return a,b,0
		if J(a)<=J(b):return 0,a+b,-a
		return a+b,0,b
	_rl={(a,b):(Ab(a,b)[0]!=0)+(Ab(a,b)[1]!=0)+(Ab(a,b)[2]!=0)for a in C(-6,7)for b in C(-6,7)};_bs={(a,b):J(Ab(a,b)[0])+J(Ab(a,b)[1])+J(Ab(a,b)[2])for a in C(-6,7)for b in C(-6,7)};_co={(a,b):B(J(Ab(a,b)[0]),J(Ab(a,b)[1]),J(Ab(a,b)[2]))for a in C(-6,7)for b in C(-6,7)}
	def r(v):x=_rl.get(v);return x if x is not S else(Ab(v[0],v[1])[0]!=0)+(Ab(v[0],v[1])[1]!=0)+(Ab(v[0],v[1])[2]!=0)
	def BS(v):x=_bs.get(v);return x if x is not S else J(Ab(v[0],v[1])[0])+J(Ab(v[0],v[1])[1])+J(Ab(v[0],v[1])[2])
	def CO(v):x=_co.get(v);return x if x is not S else B(J(Ab(v[0],v[1])[0]),J(Ab(v[0],v[1])[1]),J(Ab(v[0],v[1])[2]))
	def Ac(v):return v in BR
	As,At=CM/p,CN/q;BT=2.**p/(p*BQ);CP=2.**q/(q*BQ);Au=BT+CP;CQ=BT/Au;k=1<<log2U;BU=P(H(k*CQ));CR=k-BU;f=P(H(Aq*k));AI=.8;Av=R(AI*R(p,q),B(8.,log2(f/25.)+log2(3.)));Aw=M._primes_upto(P(floor(2.**Av)));CS=(A(Aw)+5)//6;A8=k+2*CS;AJ=400;AK=[AI+(G-AI)*(A+.5)/AJ for A in C(AJ)];Ad,Ae=[],[];Ax=Ay=K
	for b in AK:Ax+=2.**(p*(b-G))/b;Ay+=2.**(q*(b-G))/b;Ad.append(Ax);Ae.append(Ay)
	Ad=[A/Ax for A in Ad];Ae=[A/Ay for A in Ae];CT=[M.kappa_rho(As,A)for A in AK];CU=[M.kappa_rho(At,A)for A in AK];A0=[K]*A8;Af=[K]*A8;m=0;BV=(G-AI)/AJ
	for _ in C(BU):AL=R(AJ-1,AX.bisect_left(Ad,o.random()));b=AK[AL]+(o.random()-.5)*BV;A0[m]=R(G,Aq*Au*CT[AL]/2.**(p*b)/f);Af[m]=p*b;m+=1
	for _ in C(CR):AL=R(AJ-1,AX.bisect_left(Ae,o.random()));b=AK[AL]+(o.random()-.5)*BV;A0[m]=R(G,Aq*Au*CU[AL]/2.**(q*b)/f);Af[m]=q*b;m+=1
	BW=[]
	for(Az,Ag)in((As,p),(At,q)):
		for T in C(0,A(Aw),6):A9=Aw[T];U=R(G,6.*M.kappa_rho(Az,log2(A9)/Ag)/A9);A0[m]=U;Af[m]=log2(A9);BW.append((m,U,A9));m+=1
	AA=BX=K
	for(Az,Ag)in((As,p),(At,q)):
		BY=Av/Ag;BZ=(AI-BY)/2e2
		for T in C(200):
			b=BY+BZ*(T+.5);Ba=M.kappa_rho(Az,b)*BZ/b;AA+=Ba
			if Ag*b<=28.:BX+=Ba
	CV=[A for A in C(k)if A0[A]>=.2];A_=[A for A in C(k)if A0[A]<.2];Bb=[];Ah=K
	for T in A_:Ah+=A0[T];Bb.append(Ah)
	def Bc(lam):
		A=lam
		if A<3e1:
			E=exp(-A);C=G;D=0
			while L:
				C*=o.random()
				if C<=E:return D
				D+=1
		return B(0,P(H(A+sqrt(A)*o.gauss(K,G))))
	g=1000000009;CW=AY(A for B in C(2,50)for A in[X(B,(g-1)//6,g)]if(A*A-A+1)%g==0)
	def u(v):return(v[0]+v[1]*CW)%g
	_rb=o._randbelow;AB=[1+_rb(g-1)for A in C(A8)]if A7 else S;E=[];N=[set()for A in C(A8)];Ai=o.random;B0=CK.partial(M.rand_below,o.getrandbits);CX=AX.bisect_left;Bd=A(A_)-1;CY=Q.log;CZ=[(A,A0[A])for A in CV];Be=[{}for A in C(f)]
	def B1(d,c,mv):
		if c in d:
			A=d[c];B=A[0]+mv[0],A[1]+mv[1]
			if B==(0,0):del d[c]
			else:d[c]=B
		else:d[c]=mv
	for(F,U,A9)in BW:
		if U<=K:continue
		Ca=G/A9;Bf=G/Q.log1p(-U)if U<.999999 else K;O=-1
		while L:
			O=O+1 if Bf==K else O+1+P(CY(Ai()or 1e-300)*Bf)
			if O>=f:break
			Z=1
			while Ai()<Ca:Z+=1
			Bg=Ar[B0(6)];B1(Be[O],F,(Z*Bg[0],Z*Bg[1]))
	_gb=o.getrandbits
	for O in C(f):
		AC=Be[O]
		for(F,Cb)in CZ:
			if Ai()<Cb:
				v6=_gb(3)
				while v6>=6:v6=_gb(3)
				B1(AC,F,Ar[v6])
		for _ in C(Bc(Ah)):
			Bh=CX(Bb,Ai()*Ah);v6=_gb(3)
			while v6>=6:v6=_gb(3)
			B1(AC,A_[Bd if Bh>Bd else Bh],Ar[v6])
		Cc=AA+D(map(r,AC.values()))
		if A7:
			Cd=0
			for _k,_v in AC.items():Cd+=((_v[0]+_v[1]*CW)%g)*AB[_k]
			Cd=-Cd%g
		else:Cd=0
		E.append([AC,1,AA,AA,Cc,L,Cd])
		for F in AC:N[F].add(O)
	c={A for A in C(A8)if N[A]}
	def B2(nalive,stack=S,seeds=S):
		H=seeds;J=stack;K=nalive;F=[B for B in c if A(N[B])==1]if H is S else A6(H)
		while F:
			C=F.pop();L=N[C]
			if A(L)!=1:continue
			M=AY(iter(L));D=E[M]
			if not D[5]:continue
			B=D[0]
			if J is not S:
				if W(A(N[B])<2 for B in B if B!=C):continue
				if u(B[C])==0:continue
				J.append((C,Y(B),D[6]))
			D[5]=I;K-=1
			for G in B:
				O=N[G];O.discard(M);P=A(O)
				if P==1:F.append(G)
				elif P==0:c.discard(G)
			B.clear()
		return K
	d=B2(f);Aj=A(c);Ce=set(c);AM=[];Bi=0;AN=B(6 if BO else 2,P(M.TEXC_REL*k))if BN is S else B(2,P(BN));Cf=d-Aj
	while d-Aj>AN:
		Bi+=1;AD=A6(C(f))
		def Ak(x):
			while AD[x]!=x:AD[x]=AD[AD[x]];x=AD[x]
			return x
		for F in c:
			Bj=N[F]
			if A(Bj)==2:
				Cg,Ch=Bj;Bk,Bl=Ak(Cg),Ak(Ch)
				if Bk!=Bl:AD[Bk]=Bl
		B3={}
		for T in C(f):
			O=E[T]
			if O[5]:Bm=Ak(T);B3[Bm]=B3.get(Bm,K)+O[4]
		Bn=l(B3.items(),key=lambda kv:-kv[1]);Bo=d-Aj-AN;Ci=B(1,R(Bo//2+1,B(1,A(Bn)//100)));Cj={A for(A,B)in Bn[:Ci]};Bp=I
		for T in C(f):
			O=E[T]
			if O[5]and Ak(T)in Cj:
				A1=O[0]
				if W(A(N[B])<2 for B in A1):continue
				O[5]=I;d-=1;Bp=L;A2=[]
				for a in A1:
					AO=N[a];AO.discard(T);AP=A(AO)
					if AP==1:A2.append(a)
					elif AP==0:c.discard(a)
				A1.clear()
				if A2:d=B2(d,stack=AM,seeds=A2)
				if d-A(c)<=AN:break
		if not Bp:
			Bq=l([(E[B][4],B)for B in C(f)if E[B][5]and j(A(N[B])>=2 for B in E[B][0])],reverse=L)
			if not Bq:break
			for(_,T)in Bq[:B(1,Bo//2)]:
				O=E[T]
				if not O[5]:continue
				A1=O[0]
				if W(A(N[B])<2 for B in A1):continue
				O[5]=I;d-=1;A2=[]
				for a in A1:
					AO=N[a];AO.discard(T);AP=A(AO)
					if AP==1:A2.append(a)
					elif AP==0:c.discard(a)
				A1.clear()
				if A2:d=B2(d,stack=AM,seeds=A2)
				if d-A(c)<=AN:break
		Aj=A(c)
	Br=A(Ce-(c|{A for(A,B,B)in AM}));B4=0
	if A7:
		Bs={A:AB[A]for A in c}
		for(Al,Bt,Ck)in Ap(AM):
			B5=u(Bt[Al]);B6=D(u(B)*Bs[A]for(A,B)in Bt.items()if A!=Al)%g;Bu=-(Ck+B6)*X(B5,-1,g)%g;Bs[Al]=Bu
			if Bu!=AB[Al]:B4+=1
	AE,Bv=64,255;v=D(E[A][4]for A in C(f)if E[A][5])
	def AF(c):
		B=A(N[c])
		if B<=2:return h(B-3)
		C=1e18
		for D in N[c]:
			if Ac(E[D][0][c])and E[D][4]<C:C=E[D][4]
		return h(B-2)*C
	w=[(AF(B),B)for B in C(A8)if 1<=A(N[B])<=AE];z.heapify(w);B7=0;AQ=[];Cl=set(c)
	while w and v/B(1,d)<BP:
		Cm,F=z.heappop(w);B8=A(N[F])
		if B8==0 or B8>AE:continue
		Bw=AF(F)
		if Bw>Cm+1e-09:z.heappush(w,(Bw,F));continue
		if B8==1:
			AR=AY(iter(N[F]));AS=E[AR][0]
			if not Ac(AS[F])or W(A(N[B])<2 for B in AS if B!=F):continue
			AQ.append((F,Y(AS),E[AR][6]));E[AR][5]=I;d-=1;v-=E[AR][4]
			for a in AS:
				N[a].discard(AR)
				if 1<=A(N[a])<=AE:z.heappush(w,(AF(a),a))
			AS.clear();continue
		AT=-1;Bx=1e18
		for e in N[F]:
			if Ac(E[e][0][F])and E[e][4]<Bx:Bx=E[e][4];AT=e
		if AT<0:continue
		U=E[AT];A3=U[0];By=BR[A3[F]];Bz=[A for A in N[F]if A!=AT];AG=L;B9=-U[4];AU={}
		for T in Bz:
			O=E[T];x=Aa(O[0][F],By);AV=r(x)
			if O[1]+BS(x)*U[1]>Bv:AG=I;break
			B9+=U[2]if AV==1 else AV*U[3];s=O[0]
			for(V,BA)in A3.items():
				i=s.get(V);t=Aa(x,BA);n=(-t[0],-t[1])if i is S else(i[0]-t[0],i[1]-t[1])
				if CO(n)>Bv:AG=I;break
				B9+=r(n)-(0 if i is S else r(i))
				if V!=F:
					if i is S:AU[V]=AU.get(V,0)+1
					elif n==(0,0):AU[V]=AU.get(V,0)-1
			if not AG:break
		if AG and W(A(N[B])-1+AU.get(B,0)<=0 for B in A3 if B!=F):AG=I
		if not AG:continue
		if v+B9>M.W_ROW*B(1,d-1):break
		AQ.append((F,Y(A3),U[6]))
		for T in Bz:
			O=E[T];s=O[0];x=Aa(s[F],By);AV=r(x);O[1]+=BS(x)*U[1];B_=U[2]if AV==1 else AV*U[3];O[2]+=B_;O[3]+=U[3];v+=B_
			if A7:O[6]=(O[6]-u(x)*U[6])%g
			for(V,BA)in A3.items():
				i=s.get(V);t=Aa(x,BA)
				if i is S:n=-t[0],-t[1];s[V]=n;N[V].add(T);v+=r(n)
				else:
					n=i[0]-t[0],i[1]-t[1];v+=r(n)-r(i)
					if n==(0,0):
						del s[V];N[V].discard(T)
						if 1<=A(N[V])<=AE:z.heappush(w,(AF(V),V))
					else:s[V]=n
			O[4]=O[2]+D(r(A)for A in s.values())
			for V in s:
				if A(N[V])<=AE:z.heappush(w,(AF(V),V))
			B7+=1
		U[5]=I;d-=1;v-=U[4]
		for a in A3:
			N[a].discard(AT)
			if 1<=A(N[a])<=AE:z.heappush(w,(AF(a),a))
		A3.clear()
	A4=[A for A in C(f)if E[A][5]];Am={B for A in A4 for B in E[A][0]};C0=A(Cl-(Am|{A for(A,B,B)in AQ}));BB=0
	if A7:
		C1={A:AB[A]for A in Am}
		for(An,C2,Cn)in Ap(AQ):
			B5=u(C2[An]);B6=D(u(B)*C1[A]for(A,B)in C2.items()if A!=An)%g;C3=-(Cn+B6)*X(B5,-1,g)%g;C1[An]=C3
			if C3!=AB[An]:BB+=1
	BC,Co=M.C_UNIT_5,M.C_GEN_1;C4=BX/B(AA,1e-12);AH=A(A4);BD=0
	if A7:
		for e in A4:
			if(D(u(B)*AB[A]for(A,B)in E[e][0].items())+E[e][6])%g!=0:BD+=1
	Cp=l([(A(N[B]),B)for B in C(k)if N[B]]);A5={};AW={};BE={};BF=0
	for(_,F)in Cp:
		C5=BE.get(F,G);Cq=l([(E[A][4],A)for A in N[F]if A not in A5 and Ac(E[A][0][F])])
		for(_,e)in Cq:
			AZ=K
			for y in E[e][0]:
				if y!=F and y in AW and AW[y]>AZ:AZ=AW[y]
			Z=AZ+.5*(C5-AZ)
			if AZ<Z<C5:
				A5[e]=F;AW[F]=Z;BF+=1
				for y in E[e][0]:
					if y!=F and BE.get(y,G)>Z:BE[y]=Z
				break
	BG=AH-BF;BH=C6=C7=C8=C9=K
	for e in A4:
		Cr=A5.get(e,-1);BI=CA=BJ=0;Ao=K
		for(F,CB)in E[e][0].items():
			BK=Af[F];Cs=F==Cr
			for b in Ab(CB[0],CB[1]):
				Z=J(b)
				if Z==0:continue
				BH+=G
				if Z==1:C6+=G
				CC=BC*Z if Z<=4 else Co;C7+=CC
				if not Cs:
					Ao+=CC
					if Z<=4 and BK<=28.:
						if BK<=14.:BI+=Z
						elif BK<=18.25:CA+=Z
						else:BJ+=Z
		BL=E[e][3];Ao+=BL*BC
		if C4>K and BL>K:BJ+=Bc(BL*C4)
		CD=BI//4;Ct=BI-4*CD;CE=CA+Ct;CF=CE//3;Cu=CE-3*CF;Cv=(BJ+Cu)//2;Cw=(3*CD+2*CF+Cv)*BC;C8+=Ao;C9+=Ao-Cw
	Cx=C6/B(BH,G);Cy=C7/B(BH,G);CG=C9/B(C8,1e-12);CH=v/B(1,AH);CI=Y(ok=BD==0 and Br==0 and C0==0 and B4==0 and BB==0 and AH>0 and BG>0 and B7>0 and CH<=M.W_ROW and CG<M.TAB_R_CAP,passes=Bi,s0=Cf,log2U=log2U,seed=seed,W_target=BP,initial_rows=f,texc=AN,ncols=A(Am),surplus=AH-A(Am),nrec=BF,N_sw=AH,N_l=BG,N_sw_U=H(AH/k,6),N_l_U=H(BG/k,6),avg_w=H(CH,2),merges=B7,w_mid=H(AA,4),lsmall=H(Av,3),exp_unit=H(Cx,5),k5_exp=H(Cy,4),tab_r=H(CG,5),kernel_errors=BD,post_peel_cols_lost=Br,post_merge_cols_lost=C0,repurge_stack_len=A(AM),merge_stack_len=A(AQ),repurge_backsub_errors=B4,merge_backsub_errors=BB)
	if BO:CJ=l([(AW[A5[A]],A5[A],A)for A in A4 if A in A5]);CL=[B for(A,B,A)in CJ];Cz=set(CL);C_=[A for A in A4 if A not in A5];c=l({B for A in A4 for B in E[A][0]});D0=[A for A in c if A not in Cz];D1=[(A,E[B][0][A],[(B,C)for(B,C)in E[B][0].items()if B!=A])for(C,A,B)in CJ];D2=[[(A,B)for(A,B)in E[A][0].items()]for A in C_];CI['hx_export']=Y(rec_order=CL,recorded_pivots=D1,live_col_set=D0,live_rows_full=D2)
	return CI
def verify_trim_pairs():
	b=2.**M.log2_U_z6(M.OP['lf'],M.OP['lg']);V=M.NU_SW_CAP*b;e=M.W_ROW;n=64.*V*e+1e1*V*(e*M.K5_CAP+364.+286.)+286e2*V;o=V*(2.*e*M.K5_CAP*M.TAB_R_CAP+364.+286.);p=M.NC27*b;c=[A*b*(o+A*b*(728.+M.DS))for A in(1e-12,1e-10,5.27e-08,2.35e-07,5e-07,M.NC27)];q=j(c[A]<=c[A+1]for A in C(A(c)-1))and c[-1]<=p*(o+p*(728.+M.DS))+1.;R=random.Random(20261204);B=1000000009;A3=AY(A for C in C(2,50)for A in[X(C,(B-1)//6,B)]if(A*A-A+1)%B==0);E,N=20,1020;r=[R.randrange(1,B)for A in C(E)];s=[R.randrange(1,B)for A in C(5)];W=[[0]*E for A in C(N)];U=[[0]*5 for A in C(N)];A4=X(s[4],B-2,B)
	for J in C(N):
		A5=[J,(J+1)%E,(J+2)%E]if J<E else R.sample(C(E),R.randrange(2,6))
		for F in set(A5):f,t=R.randrange(-3,4),R.randrange(-3,4);f=f or(0 if t else 1);W[J][F]=(f+t*A3)%B
		for Z in C(4):U[J][Z]=R.randrange(B)
		U[J][4]=-(D(W[J][A]*r[A]for A in C(E))+D(U[J][A]*s[A]for A in C(4)))*A4%B
	A6=[R.randrange(1,B)for A in C(N)];a=[[0]*E for A in C(E)];g=[[0]*5 for A in C(E)]
	for J in C(N):
		A7=A6[J];u=W[J];v=[(A,u[A])for A in C(E)if u[A]]
		for(F,A8)in v:
			w=A7*A8%B
			for(x,A9)in v:a[F][x]=(a[F][x]+w*A9)%B
			for Z in C(5):g[F][Z]=(g[F][Z]+w*U[J][Z])%B
	y=j(a[A][B]==a[B][A]for A in C(E)for B in C(E));G=[a[A]+[-g[A][C]%B for C in C(5)]for A in C(E)];K=0
	for F in C(E):
		T=AY((A for A in C(K,E)if G[A][F]),S)
		if T is S:continue
		G[K],G[T]=G[T],G[K];h=X(G[K][F],B-2,B);G[K]=[A*h%B for A in G[K]]
		for O in C(E):
			if O!=K and G[O][F]:i=G[O][F];G[O]=[(G[O][A]-i*G[K][A])%B for A in C(E+5)]
		K+=1
	z=[[G[A][E+B]for B in C(5)]for A in C(E)];AA=[[(D(W[A][B]*z[B][F]for B in C(E))+U[A][F])%B for F in C(5)]for A in C(N)];P=0;I=[A[:]for A in AA];k=[]
	for F in C(5):
		T=AY((A for A in C(P,N)if I[A][F]),S)
		if T is S:continue
		I[P],I[T]=I[T],I[P];h=X(I[P][F],B-2,B);I[P]=[A*h%B for A in I[P]]
		for O in C(N):
			if O!=P and I[O][F]:i=I[O][F];I[O]=[(I[O][A]-i*I[P][A])%B for A in C(5)]
		k.append(F);P+=1
	l=[A for A in C(5)if A not in k];d=[0]*5
	if A(l)==1:
		d[l[0]]=1
		for(AB,F)in enumerate(k):d[F]=-I[AB][l[0]]%B
	A0=[D(z[E][A]*d[A]for A in C(5))%B for E in C(E)];A1=D(1 for A in C(N)if(D(W[A][B]*A0[B]for B in C(E))+D(U[A][B]*d[B]for B in C(5)))%B);m={A0[A]*X(r[A],B-2,B)%B for A in C(E)};A2=y and K==E and P==4 and A1==0 and A(m)==1 and 0 not in m;AC=M.K5_LLA==1. and M.TAB_R_CAP==1. and n<2.**57 and q and A2;return Y(ok=AC,mode='unconditional_cauchy_binet_gram_operator',h_trim_premise_eliminated=L,custom_post_merge_drop_eliminated=L,k5_lla_removed=M.K5_LLA==1.,dropped_rows=0,merges_after_h3=0,N_M_cap_log2=H(Q.log2(V),4),gram_setup_ir_log2=H(Q.log2(n),4),gram_setup_budget_log2=57.,joint_bound_monotone_all_c_le_nc_ok=q,no_lower_bound_on_c_needed=L,adv_50x_z6_gram=Y(ok=A2,rows=N,cols=E,surplus_over_c=H((N-E)/E,1),dropped_rows=0,gram_symmetric=y,rank_M_gram=K,full_rank_ok=K==E,rank_R_residual=P,all_1020_rows_kernel_errors=A1,unique_true_kernel_ratio_ok=A(m)==1))
def verify_live_trim_pair(seed=901):D='kernel_errors';C='post_merge_cols_lost';import gc;A=verify_live_filtsim_z6(log2U=18,seed=seed,W_target=20,check_kernel=L,texc_abs=12);gc.collect();B=verify_live_filtsim_z6(log2U=18,seed=seed+6,W_target=20,check_kernel=L,texc_abs=12);gc.collect();return Y(ok=A[r]and B[r]and A['N_sw']>A['ncols']and B['N_sw']>B['ncols']and A[C]==0 and B[C]==0 and A[D]==0 and B[D]==0,mode='unmodified_h3_for_cauchy_binet_gram',u18_s901=A,u18_s907=B)
def verify_live_filtsim_ladder(seed=945):import gc;B=verify_live_filtsim_z6(log2U=17,seed=seed,W_target=20,check_kernel=L);gc.collect();D=verify_live_filtsim_z6(log2U=18,seed=seed,W_target=20,check_kernel=L);gc.collect();F=D[Z]<B[Z]and D[b]<B[b];G=[17,18,19,20,21,22,23,56.98];E=[d(A)for A in G];H=j(E[A][1]>E[A+1][1]for A in C(A(E)-1))and E[-1][1]<.25;return Y(ok=B[r]and D[r]and F and H and B[N]==B[T]and D[N]==D[T],dim_monotonic_17_to_18=F,w_mid_monotone_to_zero_ok=H,w_mid_prod_per_side_zero=L,w_mid_ladder={str(A):Y(lsmall=B,w_mid=C)for(A,(B,C))in c(G,E)},u17=B,u18=D)
def verify_c6_pgf_and_hea_campaign():
	from fractions import Fraction as b;BH=M.load_data();Ae=BH[AP];Z=M.load_witnesses()['pgf_campaign'];F=Z['tower'];U,V,Bg=P(F['u_t']),P(F['p_t']),h(F['wa_lll']);E,AM,A6,u,v=P(F['lb']),P(F['nA']),P(F['nB']),P(F['b_d2']),P(F['T_surv']);AN,BI=h(F['p_ecm']),P(F['miss_fb_step']);A8,d,e,Af=1<<E,1<<AM,1<<A6,1<<v;Ag,Ah,BJ,BK=F['qbins_hi_f'],F['qbins_hi_g'],F['qbins_lo_f'],F['qbins_lo_g'];BL,BM,Ai,A9=h(F['alpha_f']),h(F['alpha_g']),M.ZK_NUM,M.W_COEFFS;Aj=[-4-A if B==0 else-A for(B,A)in g(A9)];Bh=[[o(A,B)for(A,B)in A]for A in Ae[AQ]];AO=sqrt(2.);BN=M._pmul_h_q([b(A)for A in A9],[b(A)for A in Aj]);BO=M._ppow_h([0,1,0,0,0,0],V,V);Ak=M._ppow_h(BO,V,V);Al=M._ppow_h(Ak,V,V);BP=M._ppow_h(Al,V**3,V);Am=BN==[b(6)]+[b(0)]*5 and 1+U*6==V and BP==[0,1,0,0,0,0]and Ak!=[0,1,0,0,0,0]and Al!=[0,1,0,0,0,0];An=[b(A,3)for A in M.SIGMA_NUM];AR=[[b(1)]+[b(0)]*5,An]
	for _ in C(4):AR.append(M._pmul_h_q(AR[-1],An))
	Ao=O(O(P(3*AR[B][A])for B in C(6))for A in C(6));m=M._mh_k;Ap=Q.sumprod
	def AA(p):B=O(Ap(A,p)for A in Ao);E=O(Ap(A,B)for A in Ao);C=m(m(p,B,44),E,88);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def Aq(pa2,pb2):A=pb2;B=m(A9,pa2,44);return AA((U*B[0]-A[0],U*B[1]-A[1],U*B[2]-A[2],U*B[3]-A[3],U*B[4]-A[4],U*B[5]-A[5]))//729
	def Ar(pa2,pb2):A=pa2;B=m(Aj,pb2,44);return AA((A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5]))//729
	def AB(xs):
		B=xs
		while A(B)>1:B=[B[C]*B[C+1]if C+1<A(B)else B[C]for C in C(0,A(B),2)]
		return B[0]if B else 1
	AC=M._primes_upto(A8);BQ=[A for A in AC if A>2048];AS=[B for(A,B)in g(BQ)if A%BI==0];As=AB(AS);BR,At,Au=AB([A for A in AC if A<=256]),AB([A for A in AC if 256<A<=2048]),AB([A for A in AC if 2048<A<=A8]);BS=At*Au;AD=M._isp;Av=M._brent;w=Q.gcd;Aw=1<<2*E;Bi=e*e;BT=H(AN*1000)
	def Ax(n):
		for B in(BR,At,Au):
			while n>1:
				A=w(n,B)
				if A==1:break
				n//=A
			if n==1:return 1
		return n
	def Ay(n):
		D=0
		while L:
			A=w(n,BS)
			if A==1:break
			n//=A
			if A<65536 or AD(A):D+=1
			else:
				B=[A]
				while B:
					C=B.pop()
					if C<65536 or AD(C):D+=1
					else:E=Av(C);B.append(E);B.append(C//E)
		return D
	def BU(side,q,sp_idx,n_fac):
		B=side<<56^q<<24^sp_idx<<8^1371938854
		for D in C(n_fac):
			A=(B^D)+0x9e3779b97f4a7c15&0xffffffffffffffff;A=(A^A>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;A=(A^A>>27)*0x94d049bb133111eb&0xffffffffffffffff
			if(A^A>>31)%1000>=BT:return I
		return L
	def Az(cof,b_a=d,b_b=e):
		E=b_b;B=cof
		if B==1:return L,[]
		if B<Aw:return B<=E,[B]if B<=E else[]
		if B>E*E or AD(B):return I,[]
		F,G=[],[B]
		while G:
			C=G.pop()
			if C==1:continue
			if C<Aw or AD(C):
				if C>E:return I,[]
				F.append(C)
				if A(F)>2:return I,[]
				continue
			H=Av(C)
			if H==C:return I,[]
			G.append(H);G.append(C//H)
		J=D(1 for A in F if A>b_a);return A(F)-J<=1 and J<=1,F
	BV=M.build_exact_int_geom(Ae)[0]
	def BW(q,s,rho):
		E=[_eval_zk_mod([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];F=X(E[0],-1,q);B=[[0]*12 for A in C(12)];B[0][0]=q
		for A in C(1,6):B[A][A]=1;B[A][0]=-E[A]*F%q
		for A in C(6):B[6+A][6+A]=1;B[6+A][0]=rho*E[A]*F%q
		DESC.bareiss_lll_12d(B,BV,121,25,I);return B,[([D(A[B]*Ai[B][E]for B in C(6))for E in C(6)],[D(A[6+B]*Ai[B][E]for B in C(6))for E in C(6)])for A in B]
	BX=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def AT(cside,cq,av,bv):
		F=cside;B=cq;C=M._ppowmod([0,1],B,M.H_COEFFS,B)
		if A(C)<2:C+=[0]*(2-A(C))
		C[1]=(C[1]-1)%B
		for E in M._roots_mod(M._pgcd(C,M.H_COEFFS,B),B):
			I,G=_eval_zk_mod(av,E,B),_eval_zk_mod(bv,E,B)
			if G==0:continue
			D=I*X(G,-1,B)%B
			if D==0:continue
			H=_eval_poly_mod(A9,E,B)
			if F==0 and(U*H*D*D-1)%B==0 or F==1 and(D*D-4-H)%B==0:return F,B,E,D
	def A_(side,q,s,rho,b_a=d,b_b=e,first=I):
		X=first;Y=side;o,U=BW(q,s,rho);c=d=0;I=[A[0]for A in U]+[[-A for A in A[0]]for A in U];J=[A[1]for A in U]+[[-A for A in A[1]]for A in U];p,r=(Ar,Aq)if Y==0 else(Aq,Ar)
		for(t,B)in g(BX):
			if A(B)==3:R,T,e=B[0][0],B[1][0]+(0 if B[1][1]==1 else 12),B[2][0]+(0 if B[2][1]==1 else 12);D,E,K=I[R],I[T],I[e];F,G,L=J[R],J[T],J[e];N=D[0]+E[0]+K[0],D[1]+E[1]+K[1],D[2]+E[2]+K[2],D[3]+E[3]+K[3],D[4]+E[4]+K[4],D[5]+E[5]+K[5];P=F[0]+G[0]+L[0],F[1]+G[1]+L[1],F[2]+G[2]+L[2],F[3]+G[3]+L[3],F[4]+G[4]+L[4],F[5]+G[5]+L[5]
			elif A(B)==2:R,T=B[0][0],B[1][0]+(0 if B[1][1]==1 else 12);D,E=I[R],I[T];F,G=J[R],J[T];N=D[0]+E[0],D[1]+E[1],D[2]+E[2],D[3]+E[3],D[4]+E[4],D[5]+E[5];P=F[0]+G[0],F[1]+G[1],F[2]+G[2],F[3]+G[3],F[4]+G[4],F[5]+G[5]
			else:N,P=O(I[B[0][0]]),O(J[B[0][0]])
			if not W(N)or not W(P):continue
			f=O(A//3 for A in m(N,N,32));h=O(A//3 for A in m(P,P,32));V=p(f,h)
			if V<=0:continue
			i=Ax(V);j=not X and i<Af;k,Z=Az(i,b_a,b_b)
			if not j and not k:continue
			Q=r(f,h)
			if Q%q!=0:continue
			Q//=q
			if Q<=0:continue
			l=Ax(Q)
			if j and l<Af:d+=1
			if k:
				u,a=Az(l,b_a,b_b)
				if u and w(V,As)==1 and w(Q,As)==1 and BU(Y,q,t,A(Z)+A(a)+Ay(V)+Ay(Q)):
					H=[0]*12
					for(v,x)in B:
						n=o[v]
						for b in C(12):H[b]+=n[b]if x==1 else-n[b]
					if w(AA(N)//729,AA(P)//729)==1 or M.is_ideal_primitive_oh(H[:6],H[6:]):
						if X:return(H[:6],H[6:],a,Z)if Y==0 else(H[:6],H[6:],Z,a)
						c+=1
		return S if X else(c,d)
	AU=lambda ps,qp,spy,rhp,b_a=d,b_b=e:A_(ps,qp,spy,rhp,b_a,b_b,L);AE=lambda side,q,s,rho:A_(side,q,s,rho);B0={}
	def B1(u):
		A=B0.get(u)
		if A is S:A=M.rho(u);B0[u]=A
		return A
	AV=lambda u:G if u<=G else B1(ceil(u*1024.)/1024.);AW=lambda u:G if u<=G else B1(floor(u*1024.)/1024.);B2=P(H(48*(AM-E)/(A6-E)));f=(A6-E)/48.;B3=[Q.log1p(f/(E+A*f))if A<B2 else K for A in C(48)];B4=[Q.log1p(f/(E+A*f))if A>=B2 else K for A in C(48)];BY=[(0,[G]),(1,B3),(1,B4),(2,DESC._conv(B3,B4))]
	def B5(m,alp):m=ceil(m);return R(G,D(C*AV((m-A*E-B*f+alp)/E)for(A,D)in BY for(B,C)in g(D)if C and A*E+B*f+A*f<=m))
	B6=lambda m:G if v>=m else R(G,B(G,v/E)*AW((floor(m)-v)/E));AX=6.*log2(U)
	def AF(side,q):F=log2(q);A=(F+1e1)/12.;I=F if side==1 else K;J=F if side==0 else K;L=D(G/6.*B5(12.*A+Ag[B]-I,BL)*B5(12.*A+AX+Ah[B]-J,BM)for B in C(6));Q=D(G/6.*B6(12.*A+BJ[B]-I)*B6(12.*A+AX+BK[B]-J)for B in C(6));M=12.*A+Ag[-1]-I;N=12.*A+AX+Ah[-1]-J;S=B(K,G-(G-AN)*((M+N)/8.+4.));O,P=M/E,N/E;T,U=B(AV(O),1e-300),B(AV(P),1e-300);V=D((AW(B(K,O-log2(A)/E))/T+AW(B(K,P-log2(A)/E))/U)/A for A in AS);return H(699.947008*L*S*B(K,G-V),2),H(1024.*R(G,Q+L),2)
	N=L;n=[];a=L
	for((x,B7,AG,B8,AY),(AH,AI))in c(Z['live_d2_chains'][:2],Z['live_d2_expected'][:2]):
		T=AU(*x,d,e)
		if T is S or AG not in(T[2]if B7==0 else T[3])or not u<AG<=d<x[1]:N=a=I;continue
		i=AT(B7,AG,T[0],T[1])
		if i is S:N=a=I;continue
		B9,BA=AE(*i);BB,BC=AF(i[0],i[1])
		if B9!=AH[3]or BA!=AH[5]or J(BB-AH[2])>.02 or J(BC-AH[4])>.02:N=a=I
		n.append([i[0],i[1],1,BB,B9,BC,BA]);y=AU(*i,u,u)
		if y is S or AY not in(y[2]if B8==0 else y[3])or not A8<AY<=u<AG:N=a=I;continue
		p=AT(B8,AY,y[0],y[1])
		if p is S:N=a=I;continue
		BD,AO=AE(*p);BE,BF=AF(p[0],p[1])
		if BD!=AI[3]or AO!=AI[5]or J(BE-AI[2])>.02 or J(BF-AI[4])>.02:N=a=I
		n.append([p[0],p[1],2,BE,BD,BF,AO])
	for((x,BG,AZ),AJ)in c(Z['live_d1_parents'][:2],Z['live_d1_expected'][:2]):
		T=AU(*x,d,e)
		if T is S or AZ not in(T[2]if BG==0 else T[3])or not A8<AZ<=d<x[1]:N=I;continue
		q=AT(BG,AZ,T[0],T[1])
		if q is S:N=I;continue
		z,A0=AE(*q);A1,A2=AF(q[0],q[1])
		if z!=AJ[3]or A0!=AJ[5]or J(A1-AJ[2])>.02 or J(A2-AJ[4])>.02:N=I
		n.append([q[0],q[1],1,A1,z,A2,A0])
	for(Aa,Ab,BZ,Ba,Bb,Bc,Bd,Be)in Z['live_ctrl_ideals'][:2]:
		z,A0=AE(Aa,Ab,BZ,Ba);A1,A2=AF(Aa,Ab)
		if z!=Bc or A0!=Be or J(A1-Bb)>.02 or J(A2-Bd)>.02:N=I
		n.append([Aa,Ab,0,A1,z,A2,A0])
	A3=[[P(A[0]),M.b62d(A[1]),P(A[2]),M.b62d(A[3])/1e2,M.b62d(A[4]),M.b62d(A[5])/1e2,M.b62d(A[6])]for A in(A.split()for A in Z['compact_224_b62'].split(';'))]
	def A4(rs):I=rs;C=A(I);E=[A[3]for A in I];F=[A[4]for A in I];L=[A[5]for A in I];M=[A[6]for A in I];Q=D(F)/B(D(E),1e-12);S=D(F)/C;T=H(D((A-Q*B)**2 for(A,B)in c(F,E))/B(1,C-1)/B(S,1e-12),3);U=H(D((G+.5*A)**-G for A in E)/C,6);N=H(D((G+.5*A)**-G for A in E),3);J=l(A/B for(A,B)in c(F,E));O={str(A):Y(emp=H(D(A**B for B in F)/C,8),h_pgf_1_r1=H(D((G+B*(G-A))**-G for B in E)/C,8),h_pgf_05_r1=H(D((G+.5*B*(G-A))**-G for B in E)/C,8),ok=D(A**B for B in F)/C<=D((G+B*(G-A))**-G for B in E)/C and D(A**B for B in F)/C<=D((G+.5*B*(G-A))**-G for B in E)/C)for A in(K,.2,.5,.8)};return Y(n=C,mu_min=H(R(E),2),mu_max=H(B(E),2),M_min=R(F),M_max=B(F),n_zero=D(1 for A in F if A==0),nb_r1_p0=U,exp_p0_sum=N,direct_oe_p0=H(D(1 for A in F if A==0)/B(N,1e-12),4),min_M_over_mu=H(J[0],4),p05_M_over_mu=H(J[B(0,P(.05*C))],4),below_half_mu=D(1 for A in J if A<=.5),below_08_mu=D(1 for A in J if A<=.8),res_fano_v_over_m=T,mean_M_over_mu=H(D(J)/C,4),two_sided_surv_obs_over_up=H(D(M)/D(L),4),two_sided_surv_max_over_up=H(B(A/B for(A,B)in c(M,L)),4),pgf_ok=j(A[r]for A in O.values()),pgf=O)
	k,AK,AL,A5,Ac=A4(A3),A4([A for A in A3 if A[2]==1]),A4([A for A in A3 if A[2]==2]),A4([A for A in A3 if A[2]==0]),A4(n);Bf=Am and N and a and A(A3)==224 and A(n)==8 and k['n_zero']==0 and k['mu_min']>=25. and B(k[A7],AK[A7],AL[A7],A5[A7])<3. and k[s]and AK[s]and AL[s]and A5[s]and Ac[s]and k[t]>=G and k[Ad]<G and Ac[Ad]<G;return Y(ok=Bf,unified_bareiss_910_used=L,exact_ideal_primitivity_checked=L,tower_verified=Am,live_16_usable_and_depth2_exact=N,live_4_depth2_2hop_chains_exact=a,tower_params=Y(u_t=U,p_t=V,lb=E,nA=AM,nB=A6,b_d2=u,T_surv=v,ball_pts=1024,p_ecm=AN,miss_fb_primes=A(AS)),usable_thinning_totals=Z['usable_thinning_totals'],slot_d1_vs_ctrl_M_over_mu=H(AK[t]/A5[t],4),slot_d2_vs_ctrl_M_over_mu=H(AL[t]/A5[t],4),all_224=k,slot_d1_100=AK,slot_d2_24=AL,ctrl_100=A5,live_16=Ac)
def verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121):
	w=M.load_data();j=w[AP];E=w[Be];AO=j['GA'];k=[[o(A,B)for(A,B)in A]for A in j[AQ]];x,y,An,Ao,Ap,AR=M.build_exact_int_geom(j);d=Bc;l=E['wa'];z=E['wb'];m=E['ra0'];AS=E['rb0_ga'];n=l*P(H(m*m))*AR
	def AT(a,b):
		for A in C(6):
			if l*d(y[A],a)+z*d(y[A],b)<0:return I
		return L
	AU=M.is_ideal_primitive_oh
	def AV(z):return((((z-2)*z+1)*z+2)*z*z-4)*z+3
	V=[o(.4+0.9j)**A for A in C(6)]
	for _ in C(150):
		for b in C(6):
			A0=G+0j
			for O in C(6):
				if b!=O:A0*=V[b]-V[O]
			V[b]-=AV(V[b])/A0
	A1=[R(V,key=lambda r:J(r-k[A][1]))for A in C(3)];A2=lambda cs,z:D(B*z**A for(A,B)in g(cs));AW=[A2([0,-2,-1,0,1,-1],A)for A in A1];AX=[[A2(M.F_REC_COEFFS[B],A)for B in(0,2,4,6,8)]for A in A1];AY=h(M.U_BN254)
	def AZ(G):
		B=[[K]*6 for A in C(6)]
		for E in C(6):
			for A in C(E+1):F=G[E][A]-D(B[E][C]*B[A][C]for C in C(A));B[E][A]=sqrt(F)if E==A else F/B[A][A]
		return B
	def Aa(L):
		B=[[K]*6 for A in C(6)]
		for A in C(6):
			B[A][A]=G/L[A][A]
			for E in C(A):B[A][E]=-D(L[A][C]*B[C][E]for C in C(E,A))/L[A][A]
		return B
	A3=Aa(AZ(AO));A4=random.Random(seed);X=N=e=p=0;Q=[];S=[];Ab=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2);q=r=0
	def Ac(a,b):return W(D(A*B for(A,B)in c(A,a))%3==0 and D(A*B for(A,B)in c(A,b))%3==0 for A in Ab)
	while X<n_tot:
		s=[A4.gauss(0,1)for A in C(12)];A5=A4.random()**(G/12.)/sqrt(D(A*A for A in s));T=[P(H(D(A3[B][A]*s[B]*A5*m for B in C(A,6))))for A in C(6)];U=[P(H(D(A3[B][A]*s[6+B]*A5*AS for B in C(A,6))))for A in C(6)]
		if not W(T)or not W(U):continue
		A6=l*d(x,T);A7=z*d(x,U)
		if A6+A7>n:continue
		X+=1
		if 20*A6>17*n or 20*A7>17*n:continue
		if not AT(T,U):continue
		N+=1;A8=Ac(T,U);q+=A8
		if AU(T,U):
			r+=A8;e+=1;A9=AA=K
			for O in C(3):AB=D(k[O][A]*T[A]for A in C(6));AC=D(k[O][A]*U[A]for A in C(6));Z,F=AB*AB,AC*AC;Ad,Ae,Af,Ag,Ah=AX[O];Ai=(((Ah*Z+Ag*F)*Z+Af*F*F)*Z+Ae*F*F*F)*Z+Ad*F*F*F*F;Aj=F+((AY+1)*AW[O]+2.)*Z;A9+=2.*log2(J(Ai));AA+=2.*log2(J(Aj))
			Q.append(A9+M.CONTENT_BITS);S.append(AA)
		else:p+=1
	t=E['bins'];AD=D(A[2]for A in t);AE=D(A[0]*A[2]for A in t)/AD;AF=D(A[1]*A[2]for A in t)/AD;AG=N/h(X);AH=e/B(1,N);f=E['n_prim_in']/h(E['n_in']);u=D(Q)/A(Q);v=D(S)/A(S);AI=(AG-E[a])/sqrt(B(1e-12,E[a]*(G-E[a])/X));AJ=(AH-f)/sqrt(f*(G-f)/B(1,N));Ak=sqrt(D((A-u)**2 for A in Q)/B(1,A(Q)-1)/A(Q));Al=sqrt(D((A-v)**2 for A in S)/B(1,A(S)-1)/A(S));AK=(u-AE)/Ak;AL=(v-AF)/Al;i=217./729.;AM=q/h(B(1,N));AN=(AM-i)/sqrt(i*(G-i)/B(1,N));Am=J(AI)<=2.5 and J(AJ)<=2.5 and J(AK)<=2.5 and J(AL)<=2.5 and e+p==N and r==0 and J(AN)<=2.5;return Y(ok=Am,mod3_bad_cells=q,mod3_bad_frac=H(AM,4),mod3_bad_frac_exact=H(i,4),z_mod3_bad=H(AN,2),mod3_bad_but_primitive=r,zero_float_fd_and_hnf=L,region='E12_JointVor',n_samples=X,n_active=N,n_prim=e,n_nonprim=p,frac_reg=H(AG,4),frac_reg_200k=E[a],z_frac_reg=H(AI,2),prim_rate=H(AH,4),prim_rate_200k=H(f,4),z_prim_rate=H(AJ,2),mean_lnf=H(u,2),mean_lnf_200k=H(AE,2),z_lnf=H(AK,2),mean_lng=H(v,2),mean_lng_200k=H(AF,2),z_lng=H(AL,2))
def verify_live_genuine_c6_relation_filter(seed=20261120):import c6_adaptive as A;return A.verify_live_genuine_c6_relation_filter(seed=seed)
verify_live_bareiss_12d_lll=DESC.verify_live_bareiss_12d_lll
def verify_crt_sm_r2(seed=20261204):
	D=M.R_BN254;E=D*D;R=M._pmod;l=M._pgcd;I=M._ppowmod
	def K(cs,x,md):
		A=0
		for B in reversed(cs):A=(A*x+B)%md
		return A
	def U(a,b,md):
		B=[0]*(A(a)+A(b)-1)
		for(C,D)in g(a):
			if D:
				for(E,F)in g(b):B[C+E]=(B[C+E]+D*F)%md
		while A(B)>1 and B[-1]==0:B.pop()
		return B
	N=random.Random(seed);x=M._roots_mod(M.H_COEFFS,D);y=[A*M.H_COEFFS[A]%E for A in C(1,A(M.H_COEFFS))];O=[(A-K(M.H_COEFFS,A,E)*pow(K(y,A,D),-1,D))%E for A in x];z=A(O)==6 and all(K(M.H_COEFFS,A,E)==0 for A in O);a=L;b=0
	for c in O:P=((M.U_BN254+1)*K(M.W_COEFFS,c,E)+2)%E;G=M._roots_mod([P%D,0,1],D)[0];J=(G-(G*G+P)*pow(2*G%D,-1,D))%E;a&=(J*J+P)%E==0 and J%D!=-J%D;b+=2
	def _sr(a0):
		if a0==0:return 0
		if pow(a0,(D-1)//2,D)!=1:return S
		q0,s0=D-1,0
		while q0%2==0:q0//=2;s0+=1
		z0=2
		while pow(z0,(D-1)//2,D)!=D-1:z0+=1
		m0,c0,t0,r0=s0,pow(z0,q0,D),pow(a0,q0,D),pow(a0,(q0+1)//2,D)
		while t0!=1:
			i0,tp=1,t0*t0%D
			while tp!=1:tp=tp*tp%D;i0+=1
			b0=pow(c0,1<<(m0-i0-1),D);m0,c0,t0,r0=i0,b0*b0%D,t0*b0*b0%D,r0*b0%D
		return r0
	def A0(f):
		W4=[f[0],f[2],f[4],f[6],1];S2=(E-1)//2
		while L:
			M0=I([N.randrange(D),N.randrange(1,D)],S2,W4,D);M0[0]=(M0[0]-1)%D;G0=l(M0,W4,D)
			if A(G0)==3:
				F0=list(W4);Q0=[0]*3
				for J0 in C(2,-1,-1):
					rv=F0[J0+2]%D;Q0[J0]=rv
					for O0 in C(3):F0[J0+O0]=(F0[J0+O0]-rv*G0[O0])%D
				break
		P=[]
		for qz in(G0,Q0):
			t0=_sr(qz[0]);s0=_sr((2*t0-qz[1])%D)
			if s0 is S:t0=(-t0)%D;s0=_sr((2*t0-qz[1])%D)
			P.append([t0,s0,1]);P.append([t0,(-s0)%D,1])
		return P
	V=L;d=e=f=0;m=[]
	for c in O:
		H=[0]*9
		for n in(0,2,4,6,8):H[n]=K(M.F_REC_COEFFS[n],c,E)
		A1=pow(H[8],-1,E);H=[A*A1%E for A in H];W=[A%D for A in H];Q=I([0,1],D,W,D);Q=(Q+[0])[:B(2,A(Q))];Q[1]=(Q[1]-1)%D;V&=A(l(Q,W,D))==1;A2=[A*W[A]%D for A in C(1,9)];S=[]
		for F in A0(W):o=R(H,F,E);assert all(A%D==0 for A in o);A3=[A//D for A in o];p=R(U(U(A3,[F[1],2],D),I(R(A2,F,D),E-2,F,D),D),F,D);S.append([(F[B]+D*(p[B]if B<A(p)else 0))%E for B in C(3)])
		h=[1]
		for F in S:h=U(h,F,E)
		V&=A(S)==4 and h==H;d+=A(S);m.append((H,S))
	A4,A5=m[0];T=[N.randrange(1,1<<40),N.randrange(1,1<<40)];X=[N.randrange(1,1<<40),N.randrange(1,1<<40)];i=I(T,E-1,A4,E);V&=i[0]%D==1 and all(A%D==0 for A in i[1:])
	for F in A5:Z=I(T,E-1,F,E);j=I(X,E-1,F,E);k=I(R(U(T,X,E),F,E),E-1,F,E);f+=Z!=R(i,F,E);q=[(Z[0]-1)//D,(Z[1]if A(Z)>1 else 0)//D];r=[(j[0]-1)//D,(j[1]if A(j)>1 else 0)//D];s=[(k[0]-1)//D,(k[1]if A(k)>1 else 0)//D];e+=(q[0]+r[0])%D!=s[0]or(q[1]+r[1])%D!=s[1]
	P=((M.U_BN254+1)*K(M.W_COEFFS,O[0],E)+2)%E;G=M._roots_mod([P%D,0,1],D)[0];J=(G-(G*G+P)*pow(2*G%D,-1,D))%E;t=(T[0]+T[1]*J)%E;u=(X[0]+X[1]*J)%E;v=pow(t,D-1,E);w=pow(u,D-1,E);A6=pow(t*u%E,D-1,E);a&=v%D==1 and w%D==1 and((v-1)//D+(w-1)//D)%D==(A6-1)//D;return Y(ok=bool(z and a and V and b==12 and d==24 and f==0 and e==0),h_roots_r2=A(O),g_linear_factors_r2=b,f_quad_factors_r2=d,eps_f_bits=(E-1).bit_length(),eps_g_bits=(D-1).bit_length(),r2_limbs=8,iso_errs=f,hom_errs=e)
def _et_verify(M,E,seed=20261123):
	import random as _rn;from fractions import Fraction as S
	L=(1,473,344,58,71,434),(1,642,473,17,681,58),(1,344,642,434,199,17)
	if M._OHM_CACHE is None:M.is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	n=M._OHM_CACHE;R=sum(1 for F in L for N in range(6)for Z in range(6)if F[N]*F[Z]%729!=sum(n[N][Z][A]*F[A]for A in range(6))%729)
	a=len({tuple(A%3 for A in x)for x in L})==3;r=[[S(x,3)for x in rw]for rw in M.ZK_NUM];A=[r[i][:]+[S(1 if i==j else 0)for j in range(6)]for i in range(6)]
	for B in range(6):
		b=next(j for j in range(B,6)if A[j][B]!=0);A[B],A[b]=A[b],A[B];s=A[B][B];A[B]=[x/s for x in A[B]]
		for P in range(6):
			if P!=B and A[P][B]:t=A[P][B];A[P]=[A[P][j]-t*A[B][j]for j in range(12)]
	u=[rw[6:]for rw in A]
	def c(p):x=[sum(S(p[i])*u[i][j]for i in range(6))for j in range(6)];assert all(z.denominator==1 for z in x);return[z.numerator for z in x]
	v={k:c(M.F_REC_COEFFS[k])for k in(8,6,4,2,0)};w=c(M.G_LEAD_COEFFS);T=sum(1 for F in L if[sum(v[k][i]*F[i]for i in range(6))%729 for k in(8,6,4,2,0)]!=[1,374,615,650,286]or[sum(w[i]*F[i]for i in range(6))%729,F[0]%729]!=[68,1])
	f=_rn.Random(seed);h=lambda x:6 if x%729==0 else next(i for i in range(6)if x//3**i%3!=0);Q=U=0
	while U<1500:
		A0=[f.randrange(729)for _ in range(6)];A1=[f.randrange(729)for _ in range(6)];i=[sum(A0[j]*B[j]for j in range(6))%729 for B in L];j=[sum(A1[j]*B[j]for j in range(6))%729 for B in L]
		if any(i[k]%3==0 and j[k]%3==0 for k in range(3)):continue
		U+=1
		for N in range(3):
			V,W=i[N],j[N];H,J=V*V%729,W*W%729;k=h((pow(H,4,729)+374*pow(H,3,729)*J+615*H*H*J*J+650*H*pow(J,3,729)+286*pow(J,4,729))%729);m=h((68*H+J)%729)
			if(V%3==0 or W%3==0)and(k!=0 or m!=0)or V%3 and W%3 and(k!=2 or m<1):Q+=1
	q7=[(c0,c1)for c1 in range(7)for c0 in range(7)if not any((x*x+c1*x+c0)%7==0 for x in range(7))and(lambda z:[z.__setitem__(k-1,(z[k-1]-z[k]*c1)%7)or z.__setitem__(k-2,(z[k-2]-z[k]*c0)%7)for k in range(6,1,-1)]and z[0]%7==0 and z[1]%7==0)([3,3,0,2,1,5,1])];u7=M.U_BN254%7;p7=len(q7)==3
	for(c0,c1)in q7:
		fm=lambda x,y:((x[0]*y[0]-x[1]*y[1]*c0)%7,(x[0]*y[1]+x[1]*y[0]-x[1]*y[1]*c1)%7);fa=lambda x,y:((x[0]+y[0])%7,(x[1]+y[1])%7);y2=fm((0,1),(0,1));y4=fm(y2,y2);y5=fm(y4,(0,1));w7=((-y5[0]+y4[0]-y2[0])%7,(-y5[1]+y4[1]-y2[1]-2)%7);f6=((8+5*w7[0])%7,5*w7[1]%7);f4=((30+6*w7[0])%7,6*w7[1]%7);f2=((-4-7*w7[0])%7,(-7*w7[1])%7);f0=((-5-2*w7[0])%7,(-2*w7[1])%7);g0=(((u7+1)*w7[0]+2)%7,(u7+1)*w7[1]%7);fr=gr=sh=0
		for a0 in range(7):
			for a1 in range(7):
				x2=fm((a0,a1),(a0,a1));x4=fm(x2,x2);fv=fa(fm(x4,x4),fa(fm(f6,fm(x4,x2)),fa(fm(f4,x4),fa(fm(f2,x2),f0))));gv=fa(g0,x2);fr+=fv==(0,0);gr+=gv==(0,0);sh+=fv==(0,0)==gv
		p7=p7 and fr==4 and gr==2 and sh==0
	w9=(-13**5+13**4-13**2-26)%19;fc=[(-5-2*w9)%19,0,(-4-7*w9)%19,0,(30+6*w9)%19,0,(8+5*w9)%19,0,1];f9=[x for x in range(19)if sum(fc[k]*pow(x,k,19)for k in range(9))%19==0];g9=[x for x in range(19)if(((M.U_BN254%19+1)*w9+2)+x*x)%19==0];p9=[y for y in range(19)if(y**6-2*y**5+y**4+2*y**3-4*y+3)%19==0]==[13]and len(f9)==4 and len(g9)==2 and not(set(f9)&set(g9))
	return dict(ok=R==0 and a and T==0 and Q==0 and p7 and p9 and E['trunc_f_bits']<=E['ex_f_bits']+1e-12 and E['trunc_g_bits']<=E['ex_g_bits']+1e-12,hom_errs=R,distinct_3_primes_ok=a,coeff_mod729_errs=T,law_errs=Q,tested=U,n_classes=E['n_classes'],ex_f_bits=round(E['ex_f_bits'],5),ex_g_bits=round(E['ex_g_bits'],5),trunc_f_bits=round(E['trunc_f_bits'],5),trunc_g_bits=round(E['trunc_g_bits'],5))