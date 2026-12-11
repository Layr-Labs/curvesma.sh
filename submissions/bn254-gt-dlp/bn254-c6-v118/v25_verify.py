A4=range
BP=tuple
V=bool
A6=any
CC='emit9_last'
CD='emit9_step1'
_p='add_sp'
AG='ldp_sp_post'
_n='stp_sp_pre'
AH='add_sp_sp'
AN='sub_sp'
_k='msr_nzcv'
AO='mrs_nzcv'
AP='str_lsl3'
AQ='ldur_neg'
AR='str_neg'
AS='.Lfl_s1'
AT='.Lcont_last'
AU='b .Ltop_2'
_c='.Lfl_last'
AV='.Lcont_s1'
AW='b.pl .Lk0_top'
AX='.Lk0_top'
AY='.Ltop_2'
BQ='.Lla_ret'
BR='.Ledf_dummy'
A5='cbnz'
At='apply_page'
AK='emit_direct_flush'
U='switches'
BH='b1_apply_end'
AZ='mov_reg'
Ac='str_xzr_off'
Ad='str_off'
Ae='and_dec'
Af='csel_hi'
Ai='sub_xzr'
Aj='str_pre'
Ak='stp_pre'
A8='empty_rows'
BI='b1_apply'
A9='cbz'
BJ='term_pages'
BZ='mid_flushes'
Q='subs_imm'
BK='min_page'
A1='rows'
BM='b1_page'
Ba=U
Bb='max_page'
Bc=BM
Am='b1_term'
Bd='b1_switch'
AA='b1_row'
CE='.Lchunk_loop'
CF='.Lfl_g_'
CG='.rept '
DW=At
CH='wheel_disp4'
CI='wheel_skip2_stub'
CJ='emit8_step1:'
CK='emit9_step1:'
CL='.Lchain_entry'
CM='.Lchord_split'
CN='//@end'
CO='//@seg'
Al='ldr_uxtw3'
An='ldr_sxtw3'
Ao='lsl_reg'
Ap='mov_imm'
Aq='sub_imm12'
Ar='add_lsr'
As='str_sp_off'
B2='ldr_sp_off'
B3='ldr_lsl3'
B4='ldr_off'
B5='ldp_off'
B6='stp_sp_off'
B7='ldp_sp_off'
B8='staddb'
B9='staddh'
BA='csel_hs'
BB='sub_reg'
BC='sub_imm'
BD='sub_lsl'
BE='add_reg'
BF='add_lsl'
u='str_post'
s='ldr_reg'
r='ldr_post'
BG='stp'
m='stp_post'
f='ldp'
e='ldp_post'
Ag='kernels_v32.s'
d='L'
Be=BJ
AB='b1_line'
A0='entries'
z='pages'
Bf=BK
BS=AY
BT=AX
BU=AW
BV='wheel_skip1_stub'
BX='.Lcont_s3'
BY='.Lcont_s2'
BW=AV
Au=_c
b='bcc'
a='tbnz'
Z='tbz'
AC='b'
AD='adr'
AF='and_imm'
P='cmp_imm'
x='add_imm'
T=abs
Av=IndexError
Aw=KeyError
Ah=sorted
Aa='other'
Ax=AU
Ay=AT
Az='.Lfl_s3'
A_='.Lfl_s2'
AE=AS
B0='ret'
A3='subs_reg'
p='add_imm12'
AI=float
Ab='.Lmask0'
o='ok'
w=':'
v=zip
t=BP
n=pow
l=dict
j=all
k=set
i=V
h=list
g=str
Y=.0
X=max
c=enumerate
O=True
S=ValueError
R=int
N=False
M=1.
I=round
G=None
E=sum
C=len
A=A4
from builtins import eval as DX
import stor_bound as AL,math as A7,random as B1,re
from bisect import bisect_left as BN
from pathlib import Path as AJ
from math import log,log2 as AM,sqrt as A2,ceil,exp
import model_bn254_v6 as J,v20_lat_b2 as L,descent_bn254_v6 as CY
F=(1<<64)-1
def verify_v25_upgrades(seed=20261122):
	AK=seed;P=B1.Random(AK);Cb=J.load_data()['t4_geom'];BO,T,T,V,BP,Cc=J.build_exact_int_geom(Cb)
	def BQ(K):
		B,E=J.QA_MAX,J.QB_MAX;F=lambda t:20*t**3-45*t**4+36*t**5-10*t**6;N=.05*(F(B)+F(E)-M);O=X(Y,M-B);G=O**3*B**3;P=M-E;H=J.B_A_SHELLS*K;C=M/H
		for D in A(1,H+1):
			I=X(P,B*((D-1)*C)**(M/3.));L=min(B,B*(D*C)**(M/3.))
			if L>I:G+=D*C*B**3*((M-I)**3-(M-L)**3)
		return G/N
	BR=BQ(64);Ai=BQ(J.K_B1_PREF-1);Cd=BR<=1.031 and(Ai<=J.B1_PREF_COV if J.S_B1A_SEC>=1. else Ai<=1.008 and J.B1_PREF_COV>=1.)
	for T in A(5):P.sample(A(1,1024),320);[P.randrange(0,32768)for A in A(1024)]
	u=CZ(g(AJ(__file__).resolve().parent/Ag),seed=AK+2);Aj=Ca(g(AJ(__file__).resolve().parent/Ag),seed=AK+4);BS=lat_apply_e2e(g(AJ(__file__).resolve().parent/Ag),seed=AK+3);Ce=0 if u[o]and Aj[o]and BS[o]else 1;BT=u['c_hit_lo_exact'];Cf=BT<=J.C_HIT_LO and u['row_static']+u['switch_allow']<=J.C_B1_ROW and Aj['c_b1c_row_wc']<=J.C_B1C_ROW;AL=0;Ak=0;Al=0
	for Am in(42,46,48):
		D=(1<<Am)+1
		while O:
			if D&7 in(1,3)and J._isp(D):
				An=L._find_root_h(D)
				if An is not G:
					Cg=L._eval_poly(J.W_COEFFS,An,D);BU=-((J.U_BN254+1)%D*Cg+2)%D
					if BU!=0:
						BV=L._sqrt_mod(n(BU,-1,D),D)
						if BV>0:break
			D+=2
		Ch=n(3,-1,D);Ao=[1]
		for T in A(5):Ao.append(Ao[-1]*An%D)
		Ci=[E(J.ZK_NUM[B][A]*Ao[A]for A in A(6))*Ch%D for B in A(6)];Cj=-n(BV,-1,D)%D;AN=[A*Cj%D for A in Ci];U=AN[0];m=[];BW=[]
		for DV in A(32):Ck=[P.randint(-300,300)for A in A(5)];Cl=P.randint(-200,150);v=[[Cl+A]+Ck for A in A(32)];BW.append(v);m.extend(v)
		Cm=lambda v:A7.sumprod(L._mv6(BO,v),v);BX=Ah(A(C(m)),key=lambda idx:(Cm(m[idx]),m[idx]));BY=[0]*C(m)
		for(Z,Ap)in c(BX):BY[Ap]=Z
		BZ=[-1]*C(m);Ba=0
		for v in BW:
			Cn=v[0];AO=E(Cn[A]*AN[A]for A in A(6))%D
			for W in v:
				Z=BY[Ba];Ba+=1;BZ[Z]=AO;w=E(W[A]*AN[A]for A in A(6))%D
				if AO!=w:AL+=1
				Ak+=1;p=AO+U;AO=p-D if p>=D else p
		for(Z,Ap)in c(BX):
			W=m[Ap];w=E(W[A]*AN[A]for A in A(6))%D
			if BZ[Z]!=w:Al+=1
	Co=462.92*A2(J.QA_MAX)*A2(196608./753729.);AP=20000;Cp=E(5.*((A+.5)/AP)**4*A2(M-((A+.5)/AP)**2)for A in A(AP))/AP;Bb=2.*Co*Cp;Bc=M+2.*E(((A/AI(J.B_A_SHELLS))**(M/3.))**2.5 for A in A(1,J.B_A_SHELLS));Bd=Bb/Bc
	if not Bd>=34.:AL+=1
	Be=V[3]==[0,0,0,0,-1,0]and V[4]==[0,0,0,0,0,-1]and V[5]==[0,0,0,1,0,0];x=0;Aq=0
	for T in A(450):
		q=[P.randint(-300,300)for A in A(6)];y=[P.randint(-400,400)for A in A(6)];W=q+y;Ar=[];As,At=q[:],y[:]
		for T in A(3):
			for Cq in(1,-1):
				for Cr in(1,-1):Ar.append([Cq*A for A in As]+[Cr*A for A in At])
			As=L._mv6(V,As);At=L._mv6(V,At)
		Cs=q[3]-q[4]+q[5];Au=L._mv6(V,q)
		if Au[3]-Au[4]+Au[5]!=Cs:x+=1
		U=L._cone_of(W)
		if U>=0:
			Bf,Bg=L._canon_cone_ref(t(W[:6]),t(W[6:]),V,BP);Ct=h(Bf)+h(Bg);Bh=[A for A in Ar if A[3]-A[4]+A[5]>0 and A[3]>-A[4]and A[3]>A[5]and A[6]>0]
			if C(Bh)!=1 or Bh[0]!=Ct:x+=1
			for z in Ar:
				Cu,Cv=L._canon_cone_ref(t(z[:6]),t(z[6:]),V,BP)
				if(Cu,Cv)!=(Bf,Bg):x+=1
			Aq+=1
	Av=R(I(1764*572.**2*Cc));Cw=1<<38;AQ=Y;Aw=0;Ax=1<<64
	for Am in(47,52,56,61):
		H=(1<<Am)+1
		while O:
			if H&7 in(1,3)and J._isp(H):
				Ay=L._find_root_h(H)
				if Ay is not G:
					Cx=L._eval_poly(J.W_COEFFS,Ay,H);Bi=-((J.U_BN254+1)%H*Cx+2)%H
					if Bi!=0:
						Bj=L._sqrt_mod(n(Bi,-1,H),H)
						if Bj>0:break
			H+=2
		Cy=n(3,-1,H);Az=[1]
		for T in A(5):Az.append(Az[-1]*Ay%H)
		Bk=[E(J.ZK_NUM[B][A]*Az[A]for A in A(6))*Cy%H for B in A(6)];Bl=Bk+[-Bj*A%H for A in Bk];Cz=n(Bl[0],-1,H);Bm=[[H if A==0 else 0 for A in A(12)]]
		for Bn in A(1,12):
			A_=-Bl[Bn]*Cz%H
			if A_>H//2:A_-=H
			Bm.append([A_ if A==0 else 1 if A==Bn else 0 for A in A(12)])
		T,a,T=CY.bareiss_lll_12d(Bm,BO,1764,1000,N,9,10,(99,100),O);C_=((a[0]*Av<<38)+a[1]-1)//a[1];Bo=(a[2]<<38)//(a[1]*Av);Ax=min(Ax,Bo);AR=[0]*12
		for A0 in A(11,-1,-1):D0=A7.isqrt((a[A0]*Av+a[A0+1]-1)//a[A0+1])+1;AR[A0]=D0+E((AR[A]+1)//2 for A in A(A0+1,12))
		D1=E(AR[A]for A in A(2,12))+1;B0=2*AR[1]+2;D2=(2*B0*D1*Bo>>32)+2;D3=Cw+D2+B0*B0;Bp=(D3*C_>>64)+1
		if Bp>=1<<40:Aw+=1
		AQ=X(AQ,AM(Bp))
	r=0;D4=1<<40;Bq=0
	for D5 in(0,1,17,(1<<34)-1):
		AS=D4+(D5<<15)+8;B2=AS+56
		for D6 in A(1,4100):
			AT=B2;B2+=8
			if not(AS+56<=AT and AT+8<=AS+16384):r+=1
			Br=AT>>14&1;D7=D6%2041==0
			if i(Br)!=D7:r+=1
			if Br:
				Bs=AT-16384+8
				if Bs!=AS:r+=1
				B2=Bs+56;Bq+=1
	if Bq!=8:r+=1
	AU=0
	for B3 in(8,16):
		for AV in(35,42,48,50):
			D8=1<<AV;AW=4000;B4=AW<<17|15;Bt=Ah((P.randint(1,5000),P.randrange(B3))for A in A(200));D9=[A<<17|B for(A,B)in Bt]
			for B5 in(1,-1):
				B6={};B7={};Bu=1<<55 if B5>0 else(1<<55)+(B3-1)*D8
				for B8 in D9:
					if B8>B4:break
					A1=B8&15;DA=Bu+(A1<<AV)if B5>0 else Bu-(A1<<AV);A3=DA+(B8>>16);B6[A3]=B6.get(A3,0)+720&65535
				for(Z,A1)in Bt:
					if Z>AW:break
					DB=A1 if B5>0 else B3-1-A1;A3=(1<<55)+(DB<<AV)+(Z<<1);B7[A3]=B7.get(A3,0)+720&65535
				if B6!=B7:AU+=1
			if AW<<17|15>B4 or AW+1<<17|0<=B4:AU+=1
	B9=0
	for Bv in(-64,-63,-1,0,1,63,64,559):
		Bw=Bv>>6
		for Bx in(8,16,32,64):
			By=R(I(AM(Bx)));Bz=Bv>>By<<By;DC=Bz+Bx-1
			if Bz>>6!=Bw or DC>>6!=Bw:B9+=1
	import fd_bounds as DD;AX=DD.main();import exact_levels as DE;B_=DE.main();BA=AX['eps_or_bound'];A4=0
	if not BA<=J.SC_GUARD_DELTA:A4+=1
	import stor_bound as AY;A5=AY.main()
	if not(A5[o]and AX[o]and BA<=AI(AY.EPS_OR_MAX)and AI(AY.EPS_OR_MAX)<=AI(AY.DELTA)and AX['exact_per_orbit_ir_log2']<=AM(J.C_LAT_EXC)and B_[o]):A4+=1
	C0=i(A5['sink_ok']);C1=C2=Y;C3=462.92
	for DF in A(120):
		C4=((DF+.5)/12e1)**.4;C5=A2(M-C4)*C3
		for DG in A(8):
			BB=8.*(DG+.5)/8.;C6={}
			for y in A(ceil(BB-C5),R(BB+C5)+1):W=X(Y,M-C4-((y-BB)/C3)**2)**3;C6.setdefault(y>>3,[]).append(W)
			for C7 in C6.values():C1+=8.*X(C7);C2+=E(C7)
	C8=C1/C2
	if not C8<=1.05:A4+=1
	BC=0;BD=256;DH=[32768-P.randint(2000,8000)for A in A(BD)];b=[DH[:]for A in A(8)];C9=k()
	for Q in A(8):
		for AZ in A(BD):
			if P.random()<.03:b[Q][AZ]=b[Q][AZ]+9000&65535
			if b[Q][AZ]&32768:C9.add((Q,AZ))
	CA=k()
	for U in A(0,BD,4):
		CB=0
		for Q in A(8):DI=b[Q][U]|b[Q][U+1]<<16|b[Q][U+2]<<32|b[Q][U+3]<<48;CB|=DI
		if CB&0x8000800080008000:
			for Q in A(8):
				for CC in A(4):
					if b[Q][U+CC]&32768:CA.add((Q,U+CC))
	if CA!=C9:BC+=1
	from fractions import Fraction as A8;DJ=[A8(A)for A in J.H_COEFFS];BE=[[A8(A,3)for A in A]for A in J.ZK_NUM];B=L.PHI_F3
	def DK(a,b):
		B=[A8(0)]*(C(a)+C(b)-1)
		for(F,G)in c(a):
			for(H,I)in c(b):B[F+H]+=G*I
		while C(B)>6:
			D=B.pop()
			if D:
				J=C(B)-6
				for E in A(6):B[J+E]-=D*DJ[E]
		return B+[A8(0)]*(6-C(B))
	K=[BE[B][:]+[A8(1 if B==A else 0)for A in A(6)]for B in A(6)]
	for S in A(6):
		CD=next(A for A in A(S,6)if K[A][S]!=0);K[S],K[CD]=K[CD],K[S];DL=K[S][S];K[S]=[A/DL for A in K[S]]
		for A9 in A(6):
			if A9!=S and K[A9][S]:DM=K[A9][S];K[A9]=[K[A9][A]-DM*K[S][A]for A in A(12)]
	DN=[A[6:]for A in K];Aa=0
	for d in A(6):
		for e in A(6):
			DO=DK(BE[d],BE[e]);CE=[E(DO[A]*DN[A][B]for A in A(6))for B in A(6)]
			if A6(A.denominator!=1 for A in CE):Aa+=1
			else:
				DP=[A.numerator for A in CE]
				for BF in A(3):
					if E(B[BF][A]*DP[A]for A in A(6))%3!=B[BF][d]*B[BF][e]%3:Aa+=1
	CF=(B[0][0]*(B[1][1]*B[2][2]-B[1][2]*B[2][1])-B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0])+B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]))%3;DQ=CF!=0 and j(B[A][0]==1 for A in A(3));BG=[B.index(t(E(B[C][A]*V[A][D]for A in A(6))%3 for D in A(6)))for C in A(3)];DR=Ah(BG)==[0,1,2]and BG!=[0,1,2];CG=E(1 for B in A(729)if A6(B//3**A%3==0 and B//3**(3+A)%3==0 for A in A(3)));CH=E(1<<3-E(1 for A in A(3)if B//3**A%3==0)for B in A(27));BH=0;CI=0
	for T in A(250):
		BI=[P.randint(-40,40)for A in A(6)];BJ=[P.randint(-40,40)for A in A(6)]
		if not A6(BI)or not A6(BJ):continue
		if L._bad_f3(BI+BJ):
			CI+=1
			if J.is_ideal_primitive_oh(BI,BJ):BH+=1
	BK=0;Ab=[G]*448
	for AA in A(1,7):
		for AB in A(1,61):
			BL=AA<<6|AB;f=[A for A in A(AB)if not AA>>A%3&1]
			if not f:Ab[BL]='NONE',0,0
			elif C(f)==1:Ab[BL]='TAIL1',f[0],1
			else:CJ=[f[A+1]-f[A]for A in A(C(f)-1)];AC='C3'if j(A==3 for A in CJ)else'C12'if CJ[-1]==1 else'C21';Ab[BL]=AC,f[0],C(f)
	Ac=[(0,2880),(2880,2904),(3840,3864)]+[(8192*A,8192*A+5554)for A in A(1,12)]+[(131072,139264)];Ac.sort();CK=E(1 for A in A(C(Ac)-1)if Ac[A][1]>Ac[A+1][0])
	for AA in A(1,7):
		for CL in h(A(0,64))+[120,121,125]:
			Ad=[];CM,CN,AD=1000,2000,CL
			while AD>0:
				AB=60 if AD>60 else AD;AC,CO,e=Ab[AA<<6|AB]
				if e>0:
					AE,AF=CM+CO*7,CN+CO*13
					if AC=='TAIL1':Ad.append((AE,AF))
					elif AC=='C3':
						for d in A(e):
							Ad.append((AE,AF))
							if d+1<e:AE+=21;AF+=39
					else:
						BM=1 if AC=='C12'else 2;AG=[]
						for T in A(e-1):AG.append(BM);BM=3-BM
						AG.reverse()
						for d in A(e):
							Ad.append((AE,AF))
							if d<C(AG):AE+=AG[d]*7;AF+=AG[d]*13
				AD-=AB
				if AD>0:CM+=420;CN+=780
			w=[(1000+A*7,2000+A*13)for A in A(CL)if not AA>>A%3&1]
			if Ad!=w:BK+=1
	AH=0
	for CP in(-3145728,-100000,-17,-1,0,1,2,3,17,100000,3145728):
		z=CP+(768<<12)&4294967295;DS=z*1431655766>>32;DT=z-3*DS
		if DT!=CP%3:AH+=1
	for CQ in(0,1,2,50,400):
		Ae=2369;s=CQ<<12|Ae;CR=0
		while O:
			if s&4095!=Ae:AH+=1
			p=2048+((Ae-2048)*5+7)%729;s=s&~4095|p;s=s-4096&F;Ae=p;CR+=1
			if s>>63&1:break
		if CR!=CQ+1:AH+=1
	Af=0;BN=ceil(2.**A5['score_node_log2']/2.**38);CS=R(2.**A5['Ea_plus_log2'])+1
	if not(BN<1<<26 and(BN-1<<38)+CS+1<1<<64):Af+=1
	for CT in(0,1,(1<<34)-1,(1<<35)-1):
		for CU in(0,1,BN-1):
			for CV in(1,CS):
				CW=CT<<29|CU
				if CW>>26!=8*CT or CV+(CW<<38&F)&F!=(CU<<38)+CV:Af+=1
	CX=Aa==0 and DQ and DR and CG==217 and CH==125 and BH==0 and CI>=40 and BK==0 and CK==0 and AH==0 and Af==0;DU=CX and Cd and Cf and Ce==0 and AL==0 and Al==0 and Ak==3072 and Be and x==0 and Aq>=300 and Aw==0 and AQ<25. and r==0 and AU==0 and B9==0 and A4==0 and C0 and BC==0;return l(ok=DU,b1_cov_k64_exact=I(BR,5),b1_cov_k256_exact=I(Ai,5),b1_pref_cov_budget=J.B1_PREF_COV,b1_c_hit_lo_exact=I(BT,6),b1_c_hit_lo_budget=J.C_HIT_LO,b1_c_b1_row_budget=J.C_B1_ROW,b1_e2e=u,b1c_e2e=Aj,lat_apply_e2e=BS,a0_chord_kta_tested=Ak,a0_chord_kta_errs=AL,a0_chord_ai_order_errs=Al,a0_chord_mean_points=I(Bb,2),a0_chord_mean_pieces=I(Bc,4),a0_chord_piece_mean_points=I(Bd,2),cone3_s35_alg_ok=Be,cone3_bijection_tested=Aq,cone3_bijection_errs=x,fd_rem0_max_r2_bits=I(AQ,2),fd_rem0_u40_errs=Aw,tbnz14_single_slot_errs=r,sh17_x4_var_ks_errs=AU,b0_floor_div_nest_errs=B9,over_radius_eps_bound=I(BA,7),fd_bounds=AX,exact_levels=B_,scan_group_overhead=I(C8,4),stor_bound=A5,fd_A1_min_log2=I(AM(Ax),2),row_capacity_guard_errs=A4,dummy_sink_blocks_c0=1<<15,dummy_sink_disjoint_ok=C0,init_scan8_readonly_errs=BC,v28_wheel_ok=CX,v28_wheel_hom_errs=Aa,v28_wheel_det3_f3=CF,v28_wheel_sigma_perm=BG,v28_wheel_bad_729=CG,v28_wheel_rep_27=CH,v28_wheel_false_discards=BH,v28_wheel_wtab_errs=BK,v28_sp_alias_errs=CK,v28_wheel_x23_barrett_errs=AH,v28_emit10_errs=Af)
D=re.compile
B='x(\\d+)'
H='#(\\d+)'
BL=[(e,D(rf"ldp {B}, {B}, \[{B}\], {H}$")),(f,D(rf"ldp {B}, {B}, \[{B}\]$")),(m,D(rf"stp {B}, {B}, \[{B}\], {H}$")),(Ak,D(rf"stp {B}, {B}, \[{B}, #-(\d+)\]!$")),(Aj,D(rf"str {B}, \[{B}, #-(\d+)\]!$")),('ld64b',D(rf"ld64b {B}, \[{B}\]$")),('st64b',D(rf"st64b {B}, \[{B}\]$")),(BG,D(rf"stp {B}, {B}, \[{B}\]$")),(r,D(rf"ldr {B}, \[{B}\], {H}$")),(s,D(rf"ldr {B}, \[{B}, {B}\]$")),(u,D(rf"str {B}, \[{B}\], {H}$")),(BF,D(f"add {B}, {B}, {B}, lsl {H}$")),(BE,D(f"add {B}, {B}, {B}$")),(p,D(f"add {B}, {B}, {H}, lsl #12$")),(x,D(f"add {B}, {B}, {H}$")),(BD,D(f"sub {B}, {B}, {B}, lsl {H}$")),(BC,D(f"sub {B}, {B}, {H}$")),(Ai,D(f"sub {B}, xzr, {B}$")),(BB,D(f"sub {B}, {B}, {B}$")),(A3,D(f"subs {B}, {B}, {B}$")),(Q,D(f"subs {B}, {B}, {H}$")),(P,D(f"cmp {B}, {H}$")),('cmp',D(f"cmp {B}, {B}$")),('tst',D(f"tst {B}, {B}$")),('orr',D(f"orr {B}, {B}, {B}$")),(BA,D(f"csel {B}, {B}, {B}, hs$")),(Af,D(f"csel {B}, {B}, {B}, hi$")),(AF,D(f"and {B}, {B}, #0x([0-9a-f]+)$")),(Ae,D(f"and {B}, {B}, {H}$")),('lsr',D(f"lsr {B}, {B}, {H}$")),('ubfx',D(f"ubfx {B}, {B}, {H}, {H}$")),(AD,D(f"adr {B}, ([.\\w]+)$")),('blr',D(f"blr {B}$")),('br',D(f"br {B}$")),(AC,D('b ([.\\w]+)$')),(B0,D('ret(?: x\\d+)?$')),(A9,D(f"cbz {B}, ([.\\w]+)$")),(Z,D(f"tbz {B}, {H}, ([.\\w]+)$")),(a,D(f"tbnz {B}, {H}, ([.\\w]+)$")),(b,D('b\\.(eq|ne|hi|lo|ls|hs|pl) ([.\\w]+)$')),(B9,D(rf"staddh w(\d+), \[{B}\]$")),(B8,D(rf"staddb w(\d+), \[{B}\]$")),(B7,D(rf"ldp {B}, {B}, \[sp, {H}\]$")),(B6,D(rf"stp {B}, {B}, \[sp, {H}\]$")),(B5,D(rf"ldp {B}, {B}, \[{B}, {H}\]$")),(B4,D(rf"ldr {B}, \[{B}, {H}\]$")),('ldr',D(rf"ldr {B}, \[{B}\]$")),(B3,D(rf"ldr {B}, \[{B}, {B}, lsl #3\]$")),(B2,D(rf"ldr {B}, \[sp, {H}\]$")),(As,D(rf"str {B}, \[sp, {H}\]$")),(Ad,D(rf"str {B}, \[{B}, {H}\]$")),(AR,D(rf"str {B}, \[{B}, #-(\d+)\]$")),(AQ,D(rf"ldur {B}, \[{B}, #-(\d+)\]$")),(Ac,D(rf"str xzr, \[{B}, {H}\]$")),('str',D(rf"str {B}, \[{B}\]$")),(AP,D(rf"str {B}, \[{B}, {B}, lsl #3\]$")),('ldar',D(rf"ldar {B}, \[{B}\]$")),('bl',D('^bl ([.\\w]+)$')),(AO,D(f"^mrs {B}, nzcv$")),(_k,D(f"^msr nzcv, {B}$")),(AN,D(f"sub sp, sp, {H}$")),(AH,D(f"add sp, sp, {H}$")),(_n,D(rf"stp {B}, {B}, \[sp, #-(\d+)\]!$")),(AG,D(rf"ldp {B}, {B}, \[sp\], {H}$")),(A5,D(f"cbnz {B}, ([.\\w]+)$")),(_p,D(f"add {B}, sp, {H}$")),('ldadd',D(rf"ldadd {B}, {B}, \[{B}\]$")),(Ar,D(f"add {B}, {B}, {B}, lsr {H}$")),(Aq,D(f"sub {B}, {B}, {H}, lsl #12$")),(Ap,D(f"mov {B}, {H}$")),(AZ,D(f"mov {B}, {B}$")),('extr',D(f"extr {B}, {B}, {B}, {H}$")),('sbfx',D(f"sbfx {B}, {B}, {H}, {H}$")),('mul',D(f"mul {B}, {B}, {B}$")),('madd',D(f"madd {B}, {B}, {B}, {B}$")),('msub',D(f"msub {B}, {B}, {B}, {B}$")),('udiv',D(f"udiv {B}, {B}, {B}$")),(Ao,D(f"lsl {B}, {B}, {B}$")),('bfi_w',D('bfi w(\\d+), w(\\d+), #(\\d+), #(\\d+)$')),(An,D(rf"ldr {B}, \[{B}, w(\d+), sxtw #3\]$")),(Al,D(rf"ldr {B}, \[{B}, w(\d+), uxtw #3\]$"))]
def y(path,prefix):
	D,J,F,B,E,H=[],{},[],G,G,[]
	for K in AL.ko(path):
		I=K.strip()
		if I.startswith(CO):B=I.split()[1];continue
		if I.startswith(CN):B=G;continue
		A=K.split('//',1)[0].strip()
		if B is G or not B.startswith(prefix)or not A:continue
		if A.startswith('.rept'):E,H=R(A.split()[1]),[];continue
		if A.startswith('.endr'):
			for L in H*E:D.append(L);F.append(B)
			E=G;continue
		if A.endswith(w):J[A[:-1]]=C(D);continue
		if A.startswith('.'):continue
		if E is not G:H.append(A)
		else:D.append(A);F.append(B)
	return D,J,F
def BO(path):return y(path,'b1_')
def lat_apply_e2e(path,seed=20261125):
	LR='lat_drain_list';BZ='emit8_lazy_flush';B2='e8_apply_end';B3='emit8_epoch_flush';Ac='e8_sync_ret';x=path;PS=65536;CQs,Ads,_=y(x,'lat_sync_apply');CQr,Adr,_=y(x,LR);CQa,Ada,DY=y(x,'lat_apply');CQ=CQr+CQa;Ad=l(Adr);Ad.update({A:C(CQr)+B for(A,B)in Ada.items()});CR=q(CQ,Ad);CS=L.count_kernel_segments(x);Ba=CS.get(AK,-1);B4=E(1 for A in DY if A=='lat_apply_page');AM=Ad['apply_end']-Ad['apply'];CT=CS.get('lat_sync_apply',-1);CRo=CS.get(LR,-1);CU=(Ba-3+2)/4089.;CV=(AM+2)/(AM//10*8)+(B4+8+CT+CRo+11)/4089.;Bb=B1.Random(seed);DZ,ET,p=y(x,'emit');EU=[A for A in DZ];A2,a,Ae,r,Bc={},{},G,G,G;s={AE:[],A_:[],Az:[],Au:[]};B5=G
	for CW in AL.ko(x):
		Bd=CW.strip()
		if Bd.startswith(CO):Ae=Bd.split()[1];continue
		if Bd.startswith(CN):Ae=G;continue
		D=CW.split('//',1)[0].strip()
		if not D or D.startswith('.')and not D.endswith(w):continue
		if D.endswith(w):
			if r is not G and r!=Ab:a.setdefault(r,[]).append(D)
			if r!=Ab:r=D[:-1]if D[:-1]in(CM,BW,BY,BX,Ay,CL,Ab)else G
			B5=D[:-1]if D[:-1]in s else G
			if D in(CK,CJ)and Bc in(BV,CI):a[Bc]=D
			continue
		if r is not G:
			a.setdefault(r,[]).append(D)
			if r not in(Ay,CL,Ab)or C(a[r])>=2:r=G
		if Ae:A2.setdefault(Ae,[]).append(D);Bc=Ae
		if B5:
			s[B5].append(D)
			if D.startswith('b '):B5=G
	B6=a.get(Ab,[]);Da=a.get(CM)==['wheel_disp4:']and a.get(BV)==CK and a.get(CI)==CJ and a.get(BW)==['add x2, x2, x26']and a.get(BY)==['add x2, x2, x26, lsl #1']and a.get(BX)==['add x2, x2, x16']and a.get(Ay)==[BU,Ax]and B6==[BU,Ax]and B0 not in B6;AN=A2.get(CH,[]);Be=A2.get(BV,[]);B7=A2.get(CD,[]);Bf=A2.get('emit9_step2',[]);Bg=A2.get('emit9_step3',[]);Bh=A2.get(CC,[]);Db=A2.get(AK,[]);Dc=[BU,Ax];CX=AN+Be+B7+Bf+Bg+Bh+Dc;CY=C(AN);Bi=CY+C(Be);CZ=Bi+C(B7);Ca=CZ+C(Bf);Dd=Ca+C(Bg);De=Dd+C(Bh);Cb=C(CX);Cc=Cb+C(s[AE]);Cd=Cc+C(s[A_]);Ce=Cd+C(s[Az]);Cf=Ce+C(s[Au]);Bj=CX+s[AE]+s[A_]+s[Az]+s[Au]+Db;AO=C(Bj);B8=AO+1;Bk=C(Bj);Cg=Bj+CQs;AO=C(Cg);B8=AO+1;B9={BW:Bi+4,BY:CZ+4,BX:Ca+4,Ay:De,AE:Cb,A_:Cc,Az:Cd,Au:Ce,AK:Cf,BR:Cf+13,BT:AO,BS:B8,'lat_epoch_barrier':AO+2};B9.update({A:Bk+B for(A,B)in Ads.items()});Ch=q(Cg,B9);b={};f=1<<48;Af=1<<50;AP=1<<46;A3=1<<45;AQ=A3+(1<<20);Ci=19;b[AP+480]=Ci;b[AP+488]=0xcafebabe12345678;Ag=0,1,3,6;Ah={A:(1<<54)+65536*(A+1)for A in Ag};PaO={B:A for(A,B)in Ah.items()};Bl={A:{}for A in Ag};Bm={A:{}for A in Ag}
	for AR in Ag:b[f+8*AR]=Ah[AR]+64;b[Ah[AR]]=f+8*AR;b[Ah[AR]+24]=AP+1024+8*AR;b[AP+1024+8*AR]=0
	for _c3 in A(4):b[AP+512+8*_c3]=0x51200001+_c3
	b[AP+2880]=AP+8192;b[AP+2888]=AP+16384;b[AP+2896]=AP+8192+128
	for _ri in A(16):b[AP+8192+8*_ri]=(1<<55)+65536*_ri
	Bn=4294967291&~(7<<23)|1<<23;Df=Bn-(1<<32)if Bn>>31 else Bn;b[A3+(Df<<3)&F]=AQ;b[AQ+48]=4*Bi;b[AQ+56]=4*CY;Ai=0;Dg=0;Q=O
	try:
		BA=W(Ch,b,G);K=BA.x;K[1]=8;K[10]=A3;K[16]=24;K[17]=24;K[26]=8;K[27]=8;K[31]=AP;Cj=1<<48;Dh=0,1,3,6;Aj=8178
		for _sr in A(11,16):K[_sr]=0x1100+_sr
		for t in A(Aj):
			for Ak in Dh:Ck=1+(t*37+Ak*13)%4096 if t<4089 else 5001+(t*53+Ak*17)%4096;b[Af+8*(t*7+Ak)]=Cj+Ck;AS=Cj+Ck;Bm[Ak][AS]=Bm[Ak].get(AS,0)+Ci&255
		Bo={};Bo_o={};K[23]=Aj-1;Cl=O
		for t in A(Aj):
			K[10]=A3;K[2]=f-(8 if t==0 else 0);K[5]=Af+8*(t*7-(1 if t==0 else 0));K[6]=4294967291;K[14]=1;K[0]=7 if t==0 else 6;K[23]=K[23]-1&F;BA.N=i(K[23]>>63)
			Dk=BA.run(0,{AO,B8},{},Bo)
			if Dk!=(B8 if t==Aj-1 else AO)or BA.N!=i(K[23]>>63):Cl=N
		if any(K[_sr]!=0x1100+_sr for _sr in(11,12,13,15))or K[16]!=24 or K[17]!=24 or any(b[AP+512+8*_c3]!=0x51200001+_c3 for _c3 in A(4)):Cl=N
		for AR in Ag:
			ha=AP+1024+8*AR;rngs=[(ha,ha+8),(AP+4096-128,AP+4096+128)];cur=b[ha]
			while cur:Ai+=1;p0=cur-8;rngs.append((p0,p0+PS));cur=b[cur+24]
			cn=W(CR,_MemView(b,rngs),Bl[AR]);cn.x[28]=ha;cn.x[30]=0;cn.x[31]=AP+4096;cn.run(Ad[LR],k(),{},Bo_o)
		Dl=E(B for(A,B)in Bo.items()if A<Bk);Dm=E(B for(A,B)in Bo.items()if A>=Bk)+E(Bo_o.values());Dn=Cl and j(b[AP+1024+8*A]==0 and Bl[A]==Bm[A]for A in Ag);Q=Da and C(AN)==4 and C(Be)==2 and C(B7)==6 and C(Bf)==6 and C(Bg)==6 and C(Bh)==4 and Ai==8 and Dg==0 and Dl==Aj*27+2+1+120 and Dm<=8*int(4089*J.C_LAT_APPLY)and Dn and K[1]==8 and K[31]==AP and b[AP+488]==0xcafebabe12345678 and j(A[0]!=Aa for A in Ch)
		if Q:
			Do=[A.split('//',1)[0].strip()for A in AL.ko(x)];BB,Cm,Bp,BC={},[],N,G
			for D in Do:
				if not D:continue
				if D=='.altmacro':Bp=O;continue
				if D=='.noaltmacro':Bp=N;continue
				if not Bp:continue
				if D.startswith('.macro '):Bq=D[7:].strip().split(G,1);Cn=Bq[0];Dp=[A.strip()for A in Bq[1].split(',')]if C(Bq)>1 else[];BC=Cn;BB[Cn]=Dp,[];continue
				if D=='.endm':BC=G;continue
				if BC is not G:BB[BC][1].append(D)
				else:Cm.append(D)
			A8={};d=[];z={};Co={};Br={};Dq={'__builtins__':{}}
			def Bs(expr):
				A=expr
				if A in A8:return A8[A]
				if A.isdigit():return R(A)
				B=Co.get(A)
				if B is G:B=compile(A,'','eval');Co[A]=B
				return R(DX(B,Dq,A8))
			def Cp(ln,env):
				if not env or'\\'not in ln:return ln
				A=ln
				for(B,C)in env.items():A=A.replace(rf"\{B}\()",g(C)).replace(f"\\{B}",g(C))
				return A
			def BD(lines,env):
				P='.if ';J=env;L=lines;E,M=0,C(L)
				while E<M:
					B=L[E];E+=1
					if J and'\\'in B:B=Cp(B,J)
					if not B:continue
					if B.startswith('.set '):R,S=B[5:].split(',',1);A8[R.strip()]=Bs(S.strip());continue
					if B.startswith(P):
						H=[(B[4:].strip(),[])];F=0
						while E<M:
							D=L[E];E+=1
							if D.startswith(P):F+=1;H[-1][1].append(D)
							elif D=='.endif':
								if F==0:break
								F-=1;H[-1][1].append(D)
							elif F==0 and D.startswith('.elseif '):H.append((D[8:].strip(),[]))
							elif F==0 and D=='.else':H.append(('1',[]))
							else:H[-1][1].append(D)
						for(T,I)in H:
							if Bs(Cp(T,J)):BD(I,J);break
						continue
					if B.startswith(CG):
						U=Bs(B[6:].strip());I=[];F=0
						while E<M:
							D=L[E];E+=1
							if D.startswith(CG):F+=1;I.append(D)
							elif D=='.endr':
								if F==0:break
								F-=1;I.append(D)
							else:I.append(D)
						for c in A(U):BD(I,J)
						continue
					if w in B and not B.startswith('.'):
						N,V=B.split(w,1)
						if N.strip()and' 'not in N.strip():
							z[N.strip()]=C(d);B=V.strip()
							if not B:continue
					elif B.endswith(w):z[B[:-1].strip()]=C(d);continue
					K=B.split(G,1)
					if K[0]in BB:
						W,X=BB[K[0]];Y=[A.strip()for A in(K[1].split(',')if C(K)>1 else[])];Q={B:g(A8[A[1:]])if A.startswith('%')else A for(B,A)in v(W,Y)};O=K[0],BP(Q.items())
						if O in Br:d.extend(Br[O]);continue
						Z,a,b=C(d),C(z),dict(A8);BD(X,Q)
						if C(z)==a and A8==b:Br[O]=d[Z:]
						continue
					d.append(B)
			BD(Cm,{})
			def BE(start_idx):
				B=[]
				for D in A(start_idx,C(d)):
					B.append(d[D])
					if d[D]==Ax:break
				return B
			M={};A9=(1<<54)+8
			for BF in A(790):M[f+8*BF]=A9+56+65536*BF;M[Af+8*BF]=(1<<48)+BF+1
			def Cq(mode,s_op,bm,r0,Lc):
				E=mode;B=[A for A in A(Lc)if not bm>>(r0+A)%3&1]
				if not B:return B,h(B6)
				if C(B)==1:
					D=B[0]
					if D==0:return B,BE(z[f"e{E}_s0_p0"]+127*s_op)
					return B,BE(z[f"wheel_skip{D}_emit{E}_last"])
				D=B[0];H=[B-A for(A,B)in v(B,B[1:])];G=bin(bm).count('1');F=0 if G==0 else 3 if G==2 else 1 if H[-1]==1 else 2
				if D==0:I=128 if F==0 else 43 if F==3 else 86;return B,BE(z[f"e{E}_s0_p{F}"]+(I-C(B))*s_op)
				return B,BE(z[f"e{E}_s{D}_p{F}_k{C(B)}"])
			for(BG,Al,Bt)in((8,5,3),(9,6,4)):
				for X in(0,1,3,7):
					for A4 in(0,1):
						for U in(1,2,3,12,128):
							m,Cr=Cq(BG,Al,X,A4,U);Cs=h(AN)+Cr;Dr=C(AN);Y=C(Cs);Am={BT:Y,BS:Y+1}
							for AA in Cr:
								if AA.startswith('tbnz ')and CF in AA:Am[AA.rsplit(',',1)[1].strip()]=Y+2
							Ds=q(Cs,Am);AB=A4&4294967295&~(7<<23)|X<<23;Bu=AB-(1<<32)if AB>>31 else AB;M[A3+(Bu<<3)&F]=AQ;M[AQ+(U-1)*8]=4*Dr;M.update({f+8*A:A9+56+65536*A for A in A(U)});AT=W(Ds,M,{});B=AT.x;B[1],B[2],B[5],B[6],B[0],B[14]=8,f,Af,A4,U-1,X;B[10],B[16],B[17],B[23],B[26],B[27]=A3,24,24,1,8,8;An={};AT.run(0,{Y,Y+1},{},An);Bv=[M[A9+56+65536*A]-(1<<48)-1 for A in A(U)if M[f+8*A]==A9+64+65536*A];Dt=4+(2 if m and m[0]>0 else 0)+(Al*(C(m)-1)+Bt if m else 0)+1
							if Bv!=m or E(An.values())!=Dt:Q=N;break
						if not Q:break
					if not Q:break
				if not Q:break
			if Q:
				Du,Dv,p=y(x,'chord_chunk')
				def Dw(start_idx):
					B=[]
					for D in A(start_idx,C(d)):
						B.append(d[D])
						if d[D]==B0:break
					return B
				Ct=(0,0,128),(0,1,86),(0,1,85),(1,2,85),(0,3,43),(1,3,43),(2,3,42);Cu=[AQ+8192*(A+1)for A in A(3)]
				for(BG,Al,Bt)in((8,5,3),(9,6,4)):
					Dx={A:Dw(z[f"c{BG}_s{A[0]}_p{A[1]}_k{A[2]}"])for A in Ct}
					for X in(0,1,3,7):
						for A4 in(-5,-4):
							for U in(129,256,781):
								m=[A for A in A(U)if not X>>(A4+A)%3&1];BH=(U+127)//128;Cv=U-128*(BH-1);Dy=(A4+128*(BH-1))%3;p,Dz=Cq(BG,Al,X,Dy,Cv);n=h(AN);Cw=C(n);n.extend(Du);D_=C(n);n.extend(B6);E0=C(n);n.extend(Dz);Cx={}
								for Cy in Ct:Cx[Cy]=C(n);n.extend(Dx[Cy])
								Y=C(n);Am={CH:0,CE:Cw+Dv[CE],BT:Y,BS:Y+1}
								for AA in n:
									if AA.startswith('tbnz ')and CF in AA:Am[AA.rsplit(',',1)[1].strip()]=Y+2
								E1=q(n,Am)
								for Cz in A(3):
									Bw=Cu[Cz];M[Bw+(U-1)*8]=4*(D_ if X==7 else Cw);M[Bw+(Cv-1)*8]=4*E0
									if X<7:BI=[A for A in A(128)if not X>>(Cz+A)%3&1];E2=BI[0];E3=BI[-1]-BI[-2];C_=bin(X).count('1');E4=0 if C_==0 else 3 if C_==2 else 1 if E3==1 else 2;M[Bw+6248]=4*Cx[E2,E4,C(BI)]
								for E5 in A(BH):D0=A4+128*E5;AB=D0&4294967295&~(7<<23)|X<<23;Bu=AB-(1<<32)if AB>>31 else AB;M[A3+(Bu<<3)&F]=Cu[D0%3]
								M.update({f+8*A:A9+56+65536*A for A in A(U)});AT=W(E1,M,{});B=AT.x;Bx=0 if U==781 else F;AT.N=i(Bx>>63);B[1],B[2],B[5],B[6],B[0],B[14]=8,f,Af,A4&4294967295,U-1,X;B[10],B[16],B[17],B[23],B[26],B[27]=A3,24,24,Bx,8,8;B[30],B[31]=0xcafebabe12345678,AP;An={};E6=AT.run(0,{Y,Y+1},{},An);Bv=[M[A9+56+65536*A]-(1<<48)-1 for A in A(U)if M[f+8*A]==A9+64+65536*A];D1=2 if m and m[0]>0 else 0;E7=8 if X==7 else 7+D1+(BH-1)*(6+D1+21)+(Al*(C(m)-1)+Bt if m else 0)+2;E8=Y if Bx==0 else Y+1
								if Bv!=m or B[30]!=0xcafebabe12345678 or E6!=E8 or E(An.values())>E7:Q=N;break
							if not Q:break
						if not Q:break
					if not Q:break
	except(Aw,S,Av):Q=N
	BJ,D2,By={},{},{};E9=1<<44;D3={};AC=Q
	try:
		for(Bz,D4,EA)in((4089,19,8),(4089,13,72),(4089,11,136),(257,17,8),(64,9,72),(1,15,8),(0,7,8)):
			Ao=E9+EA;BJ[Ao]=Bz;BJ[Ao+8]=D4
			for EB in A(Bz):AS=(1<<40)+Bb.randrange(1,512);BJ[Ao+56+8*EB]=AS;By[AS]=By.get(AS,0)+D4&255
			B_=W(CR,BJ,D2);B_.x[28]=Ao;B_.run(Ad[DW],k(),{},D3)
			if B_.x[4]!=Ao+56+8*Bz:AC=N
		AC=AC and D2==By
	except(Aw,S,Av):AC=N
	D5=E(D3.values());D6=12589;D7=D6*(AM+2)/(AM//10*8)+7*(B4+34);C0,T,p=y(x,B3);D8,EC,p=y(x,'emit8_apply');T=l(T)
	for(ED,C1)in EC.items():T[ED]=C(C0)+C1
	D9=q(C0+D8,T);AD,DA={},{};u,H,A0,BK=1<<40,1<<54,(0,0,1,7,8,9,63,64,65,1024,1027,2048,4095,8184,0),17;DB={};C2={}
	for(P,Ap)in c(A0):
		AF=H+P*PS;Aq=AF+64;A1=u+8*(37*P+5);AD[AF]=A1;AD[AF+24]=P;AD[A1]=Aq+8*Ap
		for C3 in A(Ap):AG=(1<<48)+(P<<51)+Bb.randrange(1,2048);AD[Aq+8*C3]=AG;C2[AG]=C2.get(AG,0)+BK&255
	AH=W(D9,_MemView(AD,[(H,H+PS*C(A0)),(u,u+65536)]),DB);AH.x[21]=BK;AH.x[23]=H+64;AH.x[24]=PS;AH.x[25]=H+64+PS*C(A0);AH.run(T[B3],k(),{},DA);Ar=E(1 for A in A0 if A>0);BL=DB==C2 and E(DA.values())<=C(A0)*7.+Ar*48.+E(A0)*1.251+3. and j(AD[H+A*PS]==u+8*(37*A+5)and AD[u+8*(37*A+5)]==H+A*PS+64 for A in A(C(A0)));EF,DD={H:u,u:H+64,H+PS:u+40,u+40:H+PS+64},{};AU=W(D9,EF,G);AU.x[23]=H+64;AU.x[24]=PS;AU.x[25]=H+64+131072;AU.run(T[B3],k(),{},DD);DE=(E(DD.values())-3)/2.;C4=EC[B2]-EC['e8_apply'];DF=(C4+2)/(C4//10*8);DG,o,p=y(x,BZ);o=l(o);o.update({A:C(DG)+B for(A,B)in T.items()});DH=q(DG+C0+D8,o);Z=0,1,2040,7,8,63,4095,64,0,9,1024,2041,2039,0,5,17,8183,12,2040,0,3,4,5,6,7,2048,0,1,2,3,4,2040,5,0,2041;AI,C5={},{};C6=[{},{}];BM=[{},{}];AV=5242880
	for(P,Ap)in c(Z):
		gi=P>>5;AF=H+P*PS;Aq=AF+64;A1=u+8*(37*P+5);AI[AF]=A1;AI[AF+24]=P;AI[A1]=Aq+8*Ap;AI[AV+8*P]=A1
		for C3 in A(Ap):AG=(1<<48)+((P&31)<<51)+Bb.randrange(1,2048);AI[Aq+8*C3]=AG;BM[gi][AG]=BM[gi].get(AG,0)+BK&255
	for gi,(g0,g1)in c(((0,32),(32,C(Z)))):
		mv=_MemView(AI,[(H+g0*PS,H+g1*PS),(u+8*(37*g0+5),u+8*(37*g1+5)),(AV+8*g0,AV+8*g1),(9437184-128,9437184+128)]);V=W(DH,mv,C6[gi]);V.x[15]=49152;V.x[19]=H+64+PS*g1;V.x[21]=BK;V.x[22]=AV+8*g0;V.x[23]=H+64+PS*g0;V.x[24]=PS;V.x[25]=AV+8*max(g0,g1-31);V.x[31]=9437184;V.run(o[BZ],k(),{},C5)
	C8=E(A>=2040 for A in Z);EH=E(A for A in Z if A>=2040);EI=E(C5.values());BM_lz=[{},{}]
	for(P,Ap)in c(Z):
		if Ap>=2040:
			for C3 in A(Ap):AG=AI[H+P*PS+64+8*C3];BM_lz[P>>5][AG]=BM_lz[P>>5].get(AG,0)+BK&255
	EJ=C6==BM_lz and EI<=2.38*C(Z)+98.*C8+1.251*EH+30;C9,DJ={},{}
	for P in A(32):A1=u+8*(37*P+5);C9[AV+8*P]=A1;C9[A1]=H+P*PS+64+800
	AJ=W(DH,C9,G);AJ.x[15]=49152;AJ.x[19]=H+64+2097152;AJ.x[22]=AV;AJ.x[23]=H+64;AJ.x[24]=PS;AJ.x[25]=AV+8;AJ.run(o[BZ],k(),{},DJ);EK=(E(DJ.values())-8)/32.;EL=EJ and EK<=2.38 and j(AI[u+8*(37*A+5)]==H+A*PS+64+(0 if B>=2040 else 8*B)for(A,B)in c(Z))
	for gi,(g0,g1)in c(((0,32),(32,C(Z)))):
		mv=_MemView(AI,[(H+g0*PS,H+g1*PS),(u+8*(37*g0+5),u+8*(37*g1+5))]);V=W(DH,mv,C6[gi]);V.x[21]=BK;V.x[23]=H+64+PS*g0;V.x[24]=PS;V.x[25]=H+64+PS*g1;V.run(o[B3],k(),{},C5)
	_ie0=_ipa=_ie9=N
	try:t0=W(D9,AD,G);t0.x[23]=H+2*PS+64;t0.x[11]=8;t0.x[21]=BK;t0.run(T['e8_sync_apply'],k(),{},{})
	except S:_ie0=O
	try:b[AP+1024]=Ah[0]+8;t9=W(CR,b,G);t9.x[28]=AP+1024;t9.x[31]=AP+4096;t9.run(Ad[LR],k(),{},{})
	except S:_ie9=O
	try:_MemView(AD,[(H,H+PS)])[H+PS]
	except S:_ipa=O
	BL=BL and EL and C6==BM and _ie0 and _ie9 and _ipa and j(A[0]!=Aa for A in D9)and j(A[0]!=Aa for A in DH);AW=O;DK=L._E8_G;AX=[[.0]*6 for A in A(6)]
	for A5 in A(6):
		for BN in A(A5,6):DL=DK[A5][BN]-E(AX[A][A5]*AX[A][BN]for A in A(A5));AX[A5][BN]=A7.sqrt(DL)if A5==BN else DL/AX[A5][A5]
	BO=[];As=[0]*6
	def DM(ix,rm):
		B=ix;D=E(AX[B][A]*As[A]for A in A(B+1,6));C=AX[B][B];F=A7.sqrt(max(.0,rm))/C;G=-D/C
		for H in A(A7.ceil(G-F-1e-09),A7.floor(G+F+1e-09)+1):
			As[B]=H;I=C*H+D;J=rm-I*I
			if J>=-1e-09:
				if B==0:
					if E(As[B]*DK[B][C]*As[C]for B in A(6)for C in A(6))<=42.25+1e-12:BO.append(BP(As))
				else:DM(B-1,max(.0,J))
	DM(5,(6.5*(1.+1e-09))**2)
	if(4,-1,-1,-1,0,-1)not in BO or C(BO)!=3495:AW=N
	def DN(pp,rt):
		C=pow(3,-1,pp);B=[1]
		for D in A(5):B.append(B[-1]*rt%pp)
		return[E(J.ZK_NUM[D][A]*B[A]for A in A(6))*C%pp for D in A(6)]
	EM=A7.ceil(42.25*AL.G_SC)
	for AY in(107,379,419):
		DO=L.Y(AY);DP=[];DQ=[]
		for DR in DO:
			DS=L._cert_fiber_D(AY,DR);EN=DN(AY,DR)
			if DS is G:AW=N;break
			DP.append(L.m_gs_ell_dp(DS,[EM],K=24,G=512)[0]);CA={}
			for C1 in BO:DT=E(C1[A]*EN[A]for A in A(6))%AY;CA[DT]=CA.get(DT,0)+1
			DQ.append(max(CA.values()))
		if AY==107 and C({L._eval_poly(J.W_COEFFS,A,AY)for A in DO})<2 or A6(A>B for(A,B)in v(DQ,DP)):AW=N
	EO=J.build_exact_int_geom(J.load_data()[L.EL])[0];p,e,p,EP,p,p,p=L.ht_orbit(1,0,0,(1<<44)+1,1<<38,EO);AZ=L.ht_orbit._last_rt;DU=DN(e,AZ);DV=-((J.U_BN254+1)%e*L._eval_poly(J.W_COEFFS,AZ,e)+2)%e;CB=L._sqrt_mod(pow(DV,-1,e),e)if DV else-1;EQ=AZ in L.Y(e)and CB>0 and A6(j((E(B[A]*DU[A]for A in A(6))-C*E(B[6+A]*DU[A]for A in A(6)))%e==0 for B in EP)for C in(CB,e-CB))and L._cert_fiber_D(e,AZ)is not G;L.e8_orbit_flush_ir(e,AZ);ER=[B*100**A for(A,B)in c((4,4,3,300,30000,3000000,300000000))]
	if not EQ or(e,AZ)not in L._E8_FL_C or L._E8_R2[0]*200<201*AL.B2 or A6(A<7 for A in L.m_gs_ell_dp(ER,[100,101],K=24,G=512)):AW=N
	AC=i(AC and BL and AW and DE==7. and C4==2560 and DF<=1.251 and Ba==16 and CT==21 and CRo==11 and B4==11 and AM==1280 and CU<=.008 and CV<=J.C_LAT_APPLY and D5<=D7 and j(A[0]!=Aa for A in CR));return l(ok=AC,emit9_e2e_ok=Q,emit8_e2e_ok=i(BL),bulk_sync_isolated_ok=i(_ie0 and _ie9 and _ipa),zero_hw_primitive_pure_scalar_ok=i(Q and BL and _ie0 and _ie9 and _ipa),lat_queue_ops=CT,lat_drain_ops=CRo,hooks_used=0,m_gs_ell_exhaustive_ok=i(AW),e8_empty_ops=DE,e8_bulk_ir=I(DF,6),nzcv_final_row_flush_ok=i(Q),emit9_flushes=Ai,emit9_ops=C(B7),emit_direct_flush_ops=Ba,flush_ir_per_rec=I(CU,6),apply_page_ops=B4,apply_body_ops=AM,apply_ir_per_rec=I(CV,6),c_lat_apply_budget=J.C_LAT_APPLY,pages_tested=7,recs_tested=D6,executed_ir=D5,charged_ir=I(D7,2))
K={}
def q(prog,labels):
	F=labels;D=[]
	for B in prog:
		if B in K and not F:D.append(K[B]);continue
		A=G
		if B in K:A=K[B]
		else:
			for(E,I)in BL:
				H=I.match(B)
				if H:
					J=h(H.groups());A=(E,)+t(R(A)if isinstance(A,g)and A.isdigit()else A for A in J)
					if E==AF:A=(E,A[1],A[2],R(A[3],16))if C(A)>3 else(E,A[1],R(A[2],16))
					K[B]=A;break
			else:A=Aa,B;K[B]=A
		if A[0]in(AD,AC,Z,a,b,A9,A5,'bl'):D.append(A[:-1]+(F[A[-1]],))
		else:D.append(A)
	return D
class _MemView:
	def __init__(A,m,rs):A.m,A.rs=m,rs
	def _ok(A,k):
		if not A6(lo<=k<hi for(lo,hi)in A.rs):raise S('mem iso')
	def __getitem__(A,k):A._ok(k);return A.m[k]
	def __setitem__(A,k,v):A._ok(k);A.m[k]=v
class W:
	def __init__(A,P,m8,m16):A.P,A.x,A.m8,A.m16,A.Z,A.C,A.N=P,[0]*32,m8,m16,N,N,N
	def run(E,pc,stop,hook,tally):
		N=tally;I=pc;Y,B,D,M=E.P,E.x,E.m8,E.m16
		while O:
			if I in stop:return I
			if I in hook:hook[I](E);M=E.m16
			A=Y[I];C=A[0];G=I+1;N[I]=N.get(I,0)+1
			if C==e:B[A[1]]=D[B[A[3]]];B[A[2]]=D[B[A[3]]+8];B[A[3]]=B[A[3]]+A[4]&F
			elif C==f:B[A[1]]=D[B[A[3]]];B[A[2]]=D[B[A[3]]+8]
			elif C==m:D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]];B[A[3]]=B[A[3]]+A[4]&F
			elif C==Ak:B[A[3]]=B[A[3]]-A[4]&F;D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]]
			elif C==Aj:B[A[2]]=B[A[2]]-A[3]&F;D[B[A[2]]]=B[A[1]]
			elif C=='ld64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid ld64b')
				for H in A4(8):B[A[1]+H]=D[J+8*H]
			elif C=='st64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid st64b')
				for H in A4(8):D[J+8*H]=B[A[1]+H]
			elif C==BG:D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]]
			elif C==r:B[A[1]]=D[B[A[2]]];B[A[2]]=B[A[2]]+A[3]&F
			elif C==s:B[A[1]]=D[B[A[2]]+B[A[3]]&F]
			elif C==u:D[B[A[2]]]=B[A[1]];B[A[2]]=B[A[2]]+A[3]&F
			elif C==BF:B[A[1]]=B[A[2]]+(B[A[3]]<<A[4])&F
			elif C==BE:B[A[1]]=B[A[2]]+B[A[3]]&F
			elif C==p:B[A[1]]=B[A[2]]+(A[3]<<12)&F
			elif C==x:B[A[1]]=B[A[2]]+A[3]&F
			elif C==BD:B[A[1]]=B[A[2]]-(B[A[3]]<<A[4])&F
			elif C==BC:B[A[1]]=B[A[2]]-A[3]&F
			elif C==Ai:B[A[1]]=-B[A[2]]&F
			elif C==BB:B[A[1]]=B[A[2]]-B[A[3]]&F
			elif C in(A3,Q,'cmp',P):
				T,U=(B[A[2]],B[A[3]])if C==A3 else(B[A[2]],A[3])if C==Q else(B[A[1]],A[2])if C==P else(B[A[1]],B[A[2]]);K=T-U&F;E.Z,E.C,E.N=K==0,T>=U,i(K>>63)
				if C in(A3,Q):B[A[1]]=K
			elif C=='tst':K=B[A[1]]&B[A[2]];E.Z=K==0;E.N=i(K>>63);E.C=N
			elif C=='orr':B[A[1]]=B[A[2]]|B[A[3]]
			elif C==BA:B[A[1]]=B[A[2]]if E.C else B[A[3]]
			elif C==Af:B[A[1]]=B[A[2]]if E.C and not E.Z else B[A[3]]
			elif C in(AF,Ae):B[A[1]]=B[A[2]]&A[3]
			elif C=='lsr':B[A[1]]=B[A[2]]>>A[3]
			elif C=='ubfx':B[A[1]]=B[A[2]]>>A[3]&(1<<A[4])-1
			elif C==AD:B[A[1]]=4*A[2]
			elif C=='blr':
				if B[A[1]]&3:raise S('misaligned blr')
				B[30]=4*G;G=B[A[1]]>>2
			elif C=='br':
				if B[A[1]]&3:raise S('misaligned br')
				G=B[A[1]]>>2
			elif C==AC:G=A[1]
			elif C==B0:
				if B[30]==0:return
				if B[30]&3:raise S('misaligned ret')
				G=B[30]>>2
			elif C==A9:
				if B[A[1]]==0:G=A[2]
			elif C==Z:
				if not B[A[1]]>>A[2]&1:G=A[3]
			elif C==a:
				if B[A[1]]>>A[2]&1:G=A[3]
			elif C==b:
				c={'eq':E.Z,'ne':not E.Z,'hi':E.C and not E.Z,'lo':not E.C,'ls':not E.C or E.Z,'hs':E.C,'pl':not E.N}[A[1]]
				if c:G=A[2]
			elif C==B9:
				if M is None:raise S('staddh on node without score-row VA')
				L=B[A[2]]
				if L&1:raise S('unaligned staddh')
				M[L]=M.get(L,0)+(B[A[1]]&65535)&65535
			elif C==B8:
				if M is None:raise S('staddb on node without score-row VA')
				L=B[A[2]];M[L]=M.get(L,0)+(B[A[1]]&255)&255
			elif C==B7:B[A[1]]=D[B[31]+A[3]&F];B[A[2]]=D[B[31]+A[3]+8&F]
			elif C==B6:D[B[31]+A[3]&F]=B[A[1]];D[B[31]+A[3]+8&F]=B[A[2]]
			elif C==B5:B[A[1]]=D[B[A[3]]+A[4]];B[A[2]]=D[B[A[3]]+A[4]+8]
			elif C==B4:B[A[1]]=D[B[A[2]]+A[3]&F]
			elif C=='ldr':B[A[1]]=D[B[A[2]]]
			elif C==B3:B[A[1]]=D[B[A[2]]+(B[A[3]]<<3)&F]
			elif C==B2:B[A[1]]=D[B[31]+A[2]&F]
			elif C==As:D[B[31]+A[2]&F]=B[A[1]]
			elif C==Ad:D[B[A[2]]+A[3]&F]=B[A[1]]
			elif C==AR:D[B[A[2]]-A[3]&F]=B[A[1]]
			elif C==AQ:B[A[1]]=D[B[A[2]]-A[3]&F]
			elif C==Ac:D[B[A[1]]+A[2]&F]=0
			elif C=='str':D[B[A[2]]]=B[A[1]]
			elif C==AP:D[B[A[2]]+(B[A[3]]<<3)&F]=B[A[1]]
			elif C=='ldar':B[A[1]]=D[B[A[2]]]
			elif C=='bl':B[30]=4*G;G=A[1]
			elif C==AN:B[31]=B[31]-A[1]&F
			elif C==AH:B[31]=B[31]+A[1]&F
			elif C==_n:B[31]=B[31]-A[3]&F;D[B[31]]=B[A[1]];D[B[31]+8]=B[A[2]]
			elif C==AG:B[A[1]]=D[B[31]];B[A[2]]=D[B[31]+8];B[31]=B[31]+A[3]&F
			elif C==AO:B[A[1]]=int(E.N)<<31|int(E.Z)<<30|int(E.C)<<29
			elif C==_k:R=B[A[1]];E.N=V(R>>31&1);E.Z=V(R>>30&1);E.C=V(R>>29&1)
			elif C==A5:
				if B[A[1]]!=0:G=A[2]
			elif C==_p:B[A[1]]=B[31]+A[2]&F
			elif C=='ldadd':J=B[A[3]];W=D[J];D[J]=W+B[A[1]]&F;B[A[2]]=W
			elif C==Ar:B[A[1]]=B[A[2]]+(B[A[3]]>>A[4])&F
			elif C==Aq:B[A[1]]=B[A[2]]-(A[3]<<12)&F
			elif C==Ap:B[A[1]]=A[2]&F
			elif C==AZ:B[A[1]]=B[A[2]]&F
			elif C=='extr':B[A[1]]=(B[A[2]]<<64|B[A[3]])>>A[4]&F
			elif C=='sbfx':H=B[A[2]]>>A[3]&(1<<A[4])-1;B[A[1]]=H-(1<<A[4])&F if H>>A[4]-1 else H
			elif C=='mul':B[A[1]]=B[A[2]]*B[A[3]]&F
			elif C=='madd':B[A[1]]=B[A[2]]*B[A[3]]+B[A[4]]&F
			elif C=='msub':B[A[1]]=B[A[4]]-B[A[2]]*B[A[3]]&F
			elif C=='udiv':B[A[1]]=B[A[2]]//B[A[3]]if B[A[3]]else 0
			elif C==Ao:B[A[1]]=B[A[2]]<<(B[A[3]]&63)&F
			elif C=='bfi_w':X=(1<<A[4])-1<<A[3];B[A[1]]=(B[A[1]]&~X|B[A[2]]<<A[3]&X)&4294967295
			elif C==An:H=B[A[3]]&4294967295;B[A[1]]=D[B[A[2]]+((H-(1<<32)if H>>31 else H)<<3)&F]
			elif C==Al:B[A[1]]=D[B[A[2]]+((B[A[3]]&4294967295)<<3)&F]
			else:raise S('instruction outside the executed set: '+g(A[1]))
			I=G
def CZ(path,seed=20261124,NA=2000,shards=(((7,13),45,8,256),((61,89),94,16,8)),nstreams=3):
	A7='b1_sync_apply';u,a=nstreams,NA;AX,b,AY=BO(path);w=q(AX,b);M={}
	for A9 in AY:M[A9]=M.get(A9,0)+1
	x=b[BH]-b[BI];AC=(x+2)/(x//10*8);AD=M[AA]+M[A7]+7+2.62;K=B1.Random(seed);D={};AE=[{}for A in A(u)];h=[{}for A in A(u)];AF=1<<48;G=[1+A*a//4 for A in A(4)]+[a+1];AG={B:E(1<<A for A in A(3)if K.random()<1/3)for B in A(1,a+1)};H=l(rows=0,empty_rows=0,entries=0,lines=0,pages=0,switches=0);T,AH,AI,AZ,d=1<<56,1<<54,(1<<53)+(1<<30),1<<53,1<<52;y={};z=0;e=O
	try:
		for(Ab,AJ,Ac,P)in shards:
			m=P*8;n=32*m;o=[]
			for(p,F)in c(Ab):
				Ad={A:K.randrange(F)for A in A(1,a+1)};V={}
				for Q in A(1,a+1):V.setdefault(Ad[Q],[]).append(Q)
				AK=AH;AH+=(F+1)*n+4095&~4095
				for f in A(F+1):
					for AL in A(8):
						T=T+63&~63
						for R in A(4):
							r=AK+f*n+(4*AL+R)*m
							if f==F:D[r]=T;continue
							AM=[A for A in V.get(f,())if G[R]<=A<G[R+1]and not AG[A]&AL];Y=P-1 if R==3 else P;A2=-(-(G[R+1]-G[R])//Y)
							for AN in A(Y):D[r+8*AN]=T+8*BN(AM,G[R]+AN*A2)
							if R==0 and D[r]&63:raise S('unaligned b1 list start')
							for Q in AM:D[T]=AF+Q;T+=8
							if R==3:D[r+8*Y]=T
				Z=[K.randrange(F)for A in A(6)];g=AI;AI+=64
				for(Ae,Af)in c(Z):D[g+8*Ae]=Af
				D[d+32*p+16]=F*n;D[d+32*p+24]=AK;o.append((F,V,Z,g))
			for Ag in A(Ac):
				AO=K.randrange(1,25);A3=[K.randrange(-559,560-AO)]+[K.randrange(-510,511)for A in A(5)];A4=AZ+32*Ag;AP=lambda vs:E((B&65535)<<16*A for(A,B)in c(vs));D[A4]=AP(A3[:4]);D[A4+8]=AP(A3[4:])
				for(p,(F,V,Z,g))in c(o):AQ=W(w,D,{});B=AQ.x;B[1],B[2],B[5],B[6],B[7],B[20],B[30]=A4,g,F,n.bit_length()-1,F*(6<<15),d+32*p,0;AQ.run(b[AB],k(),{},y);H['lines']+=1
				for AR in A(AO):
					if AR==0 and P==256:s,L,t=0,3,P-1
					else:s,L=E(1<<A for A in A(3)if K.random()<1/3),K.randrange(4);t=K.randrange(1,(P-1 if L==3 else P)+1)
					A5=K.randrange(u);AS=4*s*m;Ah=(4*s+L)*m+8*t;z=X(z,AS);AT=W(w,D,AE[A5]);B=AT.x;B[13],B[14],B[20],B[27],B[29],B[30]=AS,Ah,d,d+32*C(o),AJ,0;AT.run(b[AA],k(),{},y);H[U]+=1
					for(F,V,Z,g)in o:
						f=(E(A*B for(A,B)in v(A3,Z))+AR*Z[0])%F;Y=P-1 if L==3 else P;A2=-(-(G[L+1]-G[L])//Y);Ai=G[L]+(t*A2 if t<Y else G[L+1]-G[L]);A6=0
						for Q in V.get(f,()):
							if not AG[Q]&s and Q<Ai and Q<G[L+1]:AU=AF+Q;h[A5][AU]=h[A5].get(AU,0)+AJ&255;A6+=1
						H[A1]+=1;H[A0]+=A6;H[A8]+=A6==0
		e=AE==h
	except(Aw,S,Av):e=N
	AV=E(y.values())+64*H[U];AW=H[A1]*J.C_B1_ROW+H[A0]*J.C_HIT_LO+H['lines']*(M[AB]+1)+64*H[U];e=i(e and AV<=AW and M[AA]==16 and M[A7]==7 and M[AB]+1<=28 and x==2560 and AC<=J.C_HIT_LO and AD<=J.C_B1_ROW and z>=1<<15 and j(A[0]!=Aa for A in w));return l(ok=e,cells=E(C(A)for A in h),stats=H,seg_counts=M,row_static=I(AD,2),c_hit_lo_exact=I(AC,6),switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1=O,exec_ir=AV,charged_ir=I(AW,2))
def verify_nonprim_hnf_witnesses():
	X=J.load_data()['pool_quad']
	if J._OHM_CACHE is G:J.is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	P=J._OHM_CACHE
	def D(u,v):return[E(u[B]*v[C]*P[B][C][D]for B in A(6)for C in A(6))for D in A(6)]
	def F(v):return[[E(v[A]*P[A][B][C]for A in A(6))for C in A(6)]for B in A(6)]
	def Q(rows):
		B=[A[:]for A in rows];I=1;E=0
		for F in A(6):
			while O:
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
	R=[-1,-1,-1,-1,1,-1];assert[E(R[A]*J.ZK_NUM[A][B]for A in A(6))//3 for B in A(6)]==J.W_COEFFS;S=O;H=[]
	for(Y,I,K)in X['nonprim_witnesses']:
		B=Q(F(I)+F(K));U=D(I,I);Z=D(K,K);a=D(R,U);V=T(Q(F([Z[A]+(J.U_BN254+1)*a[A]+2*U[A]for A in A(6)])));L=V%(B*B)==0;b=V//(B*B)if L else 0;M=0;N=b
		while N>0 and N&1==0:M+=1;N>>=1
		W=B==Y and L and M in(0,3,6);S&=W;H.append(l(N_I=B,divides_Ng_sq=L,v2_NJ=M,ok=W))
	return l(ok=S,n_checked=C(H),witnesses=H)
def Ca(path,seed=20261129,NA=2400,primes=(7,61,89,4001),nstreams=3):
	p='b1c_apply_end';r,AA,b,d='real_entries',path,'b1c_row',nstreams;AB,H,AC=y(AA,'b1c_');s=q(AB,H);Z={}
	for t in AC:Z[t]=Z.get(t,0)+1
	e=H[p]-H['b1c_apply'];u=(e+2)/(e//10*8);f=21.125;Q=B1.Random(seed);D={};v=[{}for A in A(d)];g=[{}for A in A(d)];w,K,x,L=1<<48,1<<56,1<<54,1<<52;z,A0=1<<50,(1<<50)+4096
	for A2 in A(256):D[z+8*A2]=4*(H[p]-10*A2)
	for A3 in A(8):D[A0+8*A3]=4*H[f"b1c_t{A3}"]
	A4={};F=l(rows=0,empty_rows=0,real_entries=0,pad_entries=0,pages=0,switches=0);R=O
	try:
		a=[]
		for(G,B)in c(primes):
			M={}
			for T in A(1,NA+1):M.setdefault(Q.randrange(B),[]).append(T)
			h=x;x+=16*B+4095&~4095
			for m in A(B):
				K=K+63&~63;D[h+16*m]=K;V=M.get(m,())
				for T in V:D[K]=w+T;K+=8
				D[h+16*m+8]=K
			D[L+32*G+16]=16*B;D[L+32*G+24]=h;a.append((B,M))
		for _ in A(12):
			AD=Q.randrange(5,25);n=[]
			for(G,(B,M))in c(a):X=Q.randrange(B);Y=Q.randrange(1,B);D[L+32*G]=16*((X-Y)%B);D[L+32*G+8]=16*Y;n.append([X,Y])
			for _ in A(AD):
				o=Q.randrange(d);A5=W(s,D,v[o]);P=A5.x;P[11],P[10],P[8],P[9],P[29],P[30]=L,L+32*C(a),z,A0,19,0;A5.run(H[b],k(),{},A4);F[U]+=1
				for(G,(B,M))in c(a):
					X,Y=n[G];V=M.get(X,())
					for T in V:A6=w+T;g[o][A6]=g[o].get(A6,0)+19&255
					F[A1]+=1;F[A8]+=C(V)==0;F[r]+=C(V);n[G][0]=(X+Y)%B
		R=v==g
	except(Aw,S,Av):R=N
	A7=E(A4.values())+64*F[U];A9=F[A1]*J.C_B1C_ROW+F[r]*J.C_HIT_LO+64*F[U];R=i(R and F[A8]>0 and Z[b]==25 and e==2560 and u<=J.C_HIT_LO and f<=J.C_B1C_ROW and A7<=A9 and j(A[0]!=Aa for A in s));return l(ok=R,stats=F,b1c_row_ops=Z[b],c_hit_exact=I(u,6),c_b1c_row_avg=I(f,4),c_b1c_row_wc=I(f,4),c_b1c_row_budget=J.C_B1C_ROW,switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1c=O,exec_ir=A7,charged_ir=I(A9,2))
def _ht_load(raw):
	import json,lzma,base64 as X;Q,Y,K=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');F=json.loads(Q);H,G,I,L,O=F['R'],F['G'],F['kw'],F['stw'],F['iuw'];M=C(I);B=0;J=H*M;D=H*G;S=[R.from_bytes(K[B+A:B+A+L],'little')for A in A(0,J*L,L)];B+=J*L;P=[]
	for N in A(M):T=[K[B+A*D:B+A*D+D]for A in A(I[N])];B+=I[N]*D;P.append([E(T[A][B]<<8*(I[N]-1-A)for A in A(I[N]))for B in A(D)])
	U=K[B:B+J*G];B+=J*G;D=J*G;V=[K[B+A*D:B+A*D+D]for A in A(O)];W=[E(V[A][B]<<8*(O-1-A)for A in A(O))+F['iu0']for B in A(D)];return{d:F[d],'runs':[[[F['M'][B],S[C*M+B],[[P[B][C*G+A],U[(B*H+C)*G+A],W[(B*H+C)*G+A]]for A in A(G)]]for B in A(M)]for C in A(H)]}
def verify_ht_pool(lat,extrap_factor=G):
	Z=extrap_factor;H=lat;import json,lzma,base64;a=_ht_load((AJ(__file__).resolve().parent/'ht_pool.b85').read_bytes());B,K=a['runs'],a[d];b=H['prod_256orb_run'];s=H['prod_256orb_strata_ht'];t=B[b-1];P=0
	for(u,((L,N,U),(w,x,Q)))in c(v(t,s)):
		if L!=w or C(Q)==C(U)and N!=x or C(Q)>C(U):P+=1;continue
		for((y,z,A0),(A1,A3,A4))in v(U[:C(Q)],Q):
			if K[u]+2*y!=A1 or z!=A3 or T(A0-A4*1e6)>M:P+=1
	D=8*C(B);e=[(B[0][A][0],E(B[A][1]for B in B),[(K[A]+2*C,D,E/1e6)for B in B for(C,D,E)in B[A][2]])for A in A(C(K))];f=V=Y
	for(L,N,R)in e:F=L*(D-M)/(N-M);f+=F*E(B*C/A for(A,B,C)in R)/D;V+=F*E(B/A for(A,B,C)in R)/D
	S=f/V;g=Y
	for(L,N,R)in e:F=L*(D-M)/(N-M);h=[B/A*(C-S)for(A,B,C)in R];W=E(h)/D;A5=E((A-W)**2 for A in h)/(D-1);i=F*F/(D-2.);g+=(F*F+i)*(A5/D)+i*W*W
	X=A2(g)/V;O=Z if Z is not G else H['prod_256orb_extrap_factor'];k=H['prod_256orb_gauss_wmean_ht_ir'];m=H['prod_256orb_gauss_se_strat_ir'];n=k+3.*m;A6=O*(S+3.*X);o=S+(O-M)*n+O*3.*X
	def A7(strata,Kd):
		I=strata;A=Kd;J=D=Y
		for(F,G,C)in I:B=F*(A-M)/(G-M);J+=B*E(B*C/A for(A,B,C)in C)/A;D+=B*E(B/A for(A,B,C)in C)/A
		K=J/D;L=Y
		for(F,G,C)in I:B=F*(A-M)/(G-M);N=[B/A*(C-K)for(A,B,C)in C];H=E(N)/A;L+=(B*B+B*B/(A-2.))*(E((A-H)**2 for A in N)/(A-1)/A)+B*B/(A-2.)*H*H
		return K,A2(L)/D
	p=[];q=[]
	for A8 in B:r,A9=A7([(B,C,[(K[A]+2*B,C,D/1e6)for(B,C,D)in D])for(A,(B,C,D))in c(A8)],8);p.append(I(r,3));q.append(I(O*(r+3.*A9),3))
	AA=P==0 and o<=J.C_LAT_LEAF and C(B)==16 and j(C(A)==32 for A in B);return l(ok=AA,runs=C(B),orbits=E(C(B[D][2])for B in B for D in A(C(K))),replay_run=b,replay_errs=P,pooled_R=I(S,4),pooled_SE=I(X,4),extrap_factor=O,live_gauss_wmean=I(k,4),live_gauss_se=I(m,4),live_gauss_ub=I(n,4),pooled_bound_uniform_103=I(A6,4),pooled_bound=I(o,4),c_lat_leaf=J.C_LAT_LEAF,per_run_R=p,per_run_bound_uniform_103=q)
def verify_fb_swap(d):
	import re as M;k=d+'/kernels_v32.s';R=AL.ko(k).read();J=lambda n:M.search(f"//@seg {n}\\n(.*?)//@end",R,M.S).group(1);c,l,e,f,u,w=J(CD),J('emit_fl_s1'),J(AK),J('body_2'),J('body_3'),J('k0_body');T='#416'not in f and'[x17]'not in f and'mov x1, #8'in u and not M.search('\\b[xw]1,',f+w)and'ldr x8'not in c and'ldadd x1, x0, [x2]'in c and'b emit_direct_flush'in l and'bl lat_sync_apply'in e and'wfe'not in R and'ldaxr'not in R;U=lambda s:[A.strip()for A in s.splitlines()if A.strip()and not A.strip().endswith(':')];m=U(c)+['b .Ld']+U(l+e);Vs,ns,_=y(k,'lat_sync_apply');Vr,nr,_=y(k,'lat_drain_list');Va,na,_=y(k,'lat_apply');V=Vr+Va;n=dict(nr);n.update({A:C(Vr)+B for(A,B)in na.items()});o=C(m);p=o+C(Vs);ep_s=p+1;X={AV:4,AS:7,AK:9,BR:22,'.Ld':p,'lat_epoch_barrier':ep_s}|{A:o+B for(A,B)in ns.items()};x=q(m+Vs,X);lp=q(V,n);B={};D,Y,H,K=1<<48,1<<50,1<<54,1<<46;RB,TB=K+8192,K+16384;B[K+480]=19;B[K+488]=0xcafebabe12345678;g={1:{},2:{}};Q={1:{},2:{}};K_RING=2;P_POOL=[H+65536*i for i in A(2+K_RING)];ep_hits=0
	def _dr(ha,owm):
		rs=[(ha,ha+8),(K+4096-128,K+4096+128)];cur=B[ha]
		while cur:p0=cur-8;rs.append((p0,p0+65536));cur=B[cur+24]
		cn=W(lp,_MemView(B,rs),owm);cn.x[28]=ha;cn.x[30]=0;cn.x[31]=K+4096;cn.run(n['lat_drain_list'],set(),{},{})
	for(E,Z,L)in((1,P_POOL[0],D),(2,P_POOL[1],D+8)):
		B[L]=Z+64;B[Z]=L;B[Z+24]=K+1024+8*E;B[K+1024+8*E]=0
	for _ri in A(K_RING):B[RB+8*_ri]=P_POOL[2+_ri]
	for _c3 in A(4):B[K+512+8*_c3]=0x51200001+_c3
	B[K+2880]=RB;B[K+2888]=TB;B[K+2896]=RB+8*K_RING
	for ep in A(3):
		for(E,L)in((1,D),(2,D+8)):
			pg=B[L]&~65535;n_pre=(B[L]-(pg+64))//8
			for I in A(n_pre,4087):r=D+ep*100000+E*10000+I;B[pg+64+8*I]=r;Q[E][r]=Q[E].get(r,0)+19&255
			B[L]=pg+64+32696
			for I in A(3):B[Y+8*I]=D+ep*100000+E*10000+4087+I
			Q[E][D+ep*100000+E*10000+4087]=Q[E].get(D+ep*100000+E*10000+4087,0)+19&255
			Q[E][D+ep*100000+E*10000+4088]=Q[E].get(D+ep*100000+E*10000+4088,0)+19&255
			for I in A(3):
				G_=W(x,B,G);G_.x[1]=8;G_.x[2]=L;G_.x[5]=Y+8*I;G_.x[26]=8;G_.x[27]=8;G_.x[31]=K;G_.x[30]=305419896
				for _sr in A(11,18):G_.x[_sr]=0x1100+_sr
				rc=G_.run(0,{p,ep_s},{},{})
				if rc==ep_s:
					if not(E==2 and I==1):T=N
					ep_hits+=1;n_fl=(B[K+2888]-TB)//8
					if n_fl!=K_RING or(B[K+2880]-RB)//8!=K_RING:T=N
					for ti in A(n_fl):
						ha=B[TB+8*ti];ow=1 if ha==K+1024+8 else 2;_dr(ha,g[ow])
					B[K+2880]=RB;B[K+2888]=TB;rc=G_.run(G_.x[30]//4,{p},{},{})
				elif E==2 and I==1:T=N
				if rc!=p or any(G_.x[_sr]!=0x1100+_sr for _sr in A(11,18))or any(B[K+512+8*_c3]!=0x51200001+_c3 for _c3 in A(4)):T=N
				if I==1 and(G_.x[2]!=L+8 or G_.x[30]!=305419896 or G_.x[31]!=K):T=N
		act_pgs={B[D]&~65535,B[D+8]&~65535};free_pgs={B[RB+8*_ri]for _ri in A(K_RING)};part_rec=(B[(B[D]&~65535)+64],B[(B[D+8]&~65535)+64])
		if act_pgs&free_pgs or act_pgs|free_pgs!=set(P_POOL)or B[K+1032]!=0 or B[K+1040]!=0 or part_rec!=(D+ep*100000+14089,D+ep*100000+24089):T=N
		for(E,L)in((1,D),(2,D+8)):
			r_tail=B[(B[L]&~65535)+64];Q[E][r_tail]=Q[E].get(r_tail,0)+19&255
	A1=J(CC);A2=M.search('\\.Lfl_last:\\n(.*?b emit_direct_flush)',R,M.S).group(1);s=U(A1)+[AW,AU]+U(A2+e);t=C(s);a=t+C(Vs);h=a+1;b={AT:4,_c:6,AK:8,BR:21,AX:a,AY:h,'lat_epoch_barrier':h+1}|{A:t+B for(A,B)in ns.items()};A3=q(s+Vs,b)
	for(j,A4)in((O,h),(N,a)):
		B[K+2880]=RB;B[K+2888]=TB;B[K+2896]=RB+16;pg0=B[D]&~65535;B[D]=pg0+64+32704;B[Y]=D+999999;B[K+1032]=0;v={};F_=W(A3,B,G);F_.x[1]=8;F_.x[2]=D;F_.x[5]=Y;F_.x[31]=K;F_.x[30]=305419896;F_.N=j;F_.Z=N;F_.C=not j
		for _sr in A(11,18):F_.x[_sr]=0x1100+_sr
		A7=F_.run(0,{a,h},{},{});_dr(K+1032,v)
		if A7!=A4 or F_.N!=j or F_.Z!=N or F_.C!=(not j)or any(F_.x[_sr]!=0x1100+_sr for _sr in A(11,18))or any(B[K+512+8*_c3]!=0x51200001+_c3 for _c3 in A(4))or B[K+1032]!=0 or F_.x[30]!=305419896 or F_.x[31]!=K or B[K+488]!=0xcafebabe12345678 or v.get(D+999999)!=19:T=N
	for(E,L)in((1,D),(2,D+8)):
		r_last=D+200000+E*10000+4089;Q[E][r_last]=Q[E][r_last]-19&255
		if Q[E][r_last]==0:del Q[E][r_last]
	return i(T and ep_hits==3 and g[1]==Q[1]and g[2]==Q[2]and C(Vs)==21)