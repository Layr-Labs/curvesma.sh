AD=range
BX=tuple
A2=bool
A7=any
CB='emit9_last'
CC='emit9_step1'
_p='add_sp'
AF='ldp_sp_post'
_n='stp_sp_pre'
AG='add_sp_sp'
AI='sub_sp'
_k='msr_nzcv'
AJ='mrs_nzcv'
AM='str_lsl3'
AN='ldur_neg'
AO='str_neg'
AP='.Lfl_s1'
AQ='.Lcont_last'
AR='b .Ltop_2'
_c='.Lfl_last'
AS='.Lcont_s1'
AT='b.pl .Lk0_top'
AU='.Lk0_top'
AV='.Ltop_2'
BO='.Lla_ret'
BP='.Ledf_dummy'
A3='cbnz'
At='apply_page'
AK='emit_direct_flush'
U='switches'
BG='b1_apply_end'
AW='mov_reg'
AX='str_xzr_off'
AY='str_off'
AZ='and_dec'
Ac='csel_hi'
Af='sub_xzr'
Ag='str_pre'
Ah='stp_pre'
A4='empty_rows'
BH='b1_apply'
A5='cbz'
BI='term_pages'
BN='mid_flushes'
Q='subs_imm'
BJ='min_page'
A1='rows'
BK='b1_page'
BY=U
BZ='max_page'
Ba=BK
Am='b1_term'
Bb='b1_switch'
A8='b1_row'
CD='.Lchunk_loop'
CE='.Lfl_g_'
CF='.rept '
DV=At
CG='wheel_disp4'
CH='wheel_skip2_stub'
CI='emit8_step1:'
CJ='emit9_step1:'
CK='.Lchain_entry'
CL='.Lchord_split'
CM='//@end'
CN='//@seg'
Ai='ldr_uxtw3'
Aj='ldr_sxtw3'
Ak='lsl_reg'
Al='mov_imm'
An='sub_imm12'
Ao='add_lsr'
Ap='str_sp_off'
Aq='ldr_sp_off'
Ar='ldr_lsl3'
As='ldr_off'
B3='ldp_off'
B4='stp_sp_off'
B5='ldp_sp_off'
B6='staddb'
B7='staddh'
B8='csel_hs'
B9='sub_reg'
BB='sub_imm'
BC='sub_lsl'
BD='add_reg'
BE='add_lsl'
u='str_post'
s='ldr_reg'
r='ldr_post'
BF='stp'
m='stp_post'
f='ldp'
e='ldp_post'
Ad='kernels_v32.s'
d='L'
Bc=BI
A9='b1_line'
A0='entries'
z='pages'
Bd=BJ
BQ=AV
BR=AU
BS=AT
BT='wheel_skip1_stub'
BU='.Lcont_s3'
BV='.Lcont_s2'
BW=AS
Au=_c
b='bcc'
a='tbnz'
Z='tbz'
AA='b'
AB='adr'
AC='and_imm'
P='cmp_imm'
x='add_imm'
T=abs
Av=IndexError
Aw=KeyError
Ae=sorted
Aa='other'
Ax=AR
Ay=AQ
Az='.Lfl_s3'
A_='.Lfl_s2'
AE=AP
B1='ret'
V='subs_reg'
p='add_imm12'
AH=float
Ab='.Lmask0'
o='ok'
w=':'
v=zip
t=BX
n=pow
l=dict
j=all
k=set
i=A2
h=list
g=str
Y=.0
X=max
c=enumerate
O=True
S=ValueError
R=int
N=False
J=1.
I=round
G=None
E=sum
C=len
A=AD
from builtins import eval as DW
import stor_bound as AL,math as A6,random,re
from bisect import bisect_left
from pathlib import Path
from math import log,log2,sqrt,ceil,exp
import model_bn254_v6 as M,v20_lat_b2 as L,descent_bn254_v6 as DESC
F=(1<<64)-1
def verify_v25_upgrades(seed=20261122):
	AI=seed;P=random.Random(AI);CW=M.load_data()['t4_geom'];BK,T,T,V,BL,CX=M.build_exact_int_geom(CW)
	def BM(K):
		B,E=M.QA_MAX,M.QB_MAX;F=lambda t:20*t**3-45*t**4+36*t**5-10*t**6;N=.05*(F(B)+F(E)-J);O=X(Y,J-B);G=O**3*B**3;P=J-E;H=M.B_A_SHELLS*K;C=J/H
		for D in A(1,H+1):
			I=X(P,B*((D-1)*C)**(J/3.));L=min(B,B*(D*C)**(J/3.))
			if L>I:G+=D*C*B**3*((J-I)**3-(J-L)**3)
		return G/N
	BN=BM(64);Af=BM(M.K_B1_PREF-1);CY=BN<=1.031 and(Af<=M.B1_PREF_COV if M.S_B1A_SEC>=1. else Af<=1.008 and M.B1_PREF_COV>=1.)
	for T in A(5):P.sample(A(1,1024),320);[P.randrange(0,32768)for A in A(1024)]
	u=CU(g(Path(__file__).resolve().parent/Ad),seed=AI+2);Ag=CV(g(Path(__file__).resolve().parent/Ad),seed=AI+4);BO=lat_apply_e2e(g(Path(__file__).resolve().parent/Ad),seed=AI+3);BP2=desc_flush_e2e(g(Path(__file__).resolve().parent/Ad),seed=AI+5);BP3=cbig_copy_coverage(g(Path(__file__).resolve().parent/Ad));CZ=0 if u[o]and Ag[o]and BO[o]and BP2[o]and BP3[o]else 1;BP=u['c_hit_lo_exact'];Ca=BP<=M.C_HIT_LO and u['row_static']+u['switch_allow']<=M.C_B1_ROW and Ag['c_b1c_row_wc']<=M.C_B1C_ROW;AJ=0;Ah=0;Ai=0
	for Aj in(42,46,48):
		D=(1<<Aj)+1
		while O:
			if D&7 in(1,3)and M._isp(D):
				Ak=L._find_root_h(D)
				if Ak is not G:
					Cb=L._eval_poly(M.W_COEFFS,Ak,D);BQ=-((M.U_BN254+1)%D*Cb+2)%D
					if BQ!=0:
						BR=L._sqrt_mod(n(BQ,-1,D),D)
						if BR>0:break
			D+=2
		Cc=n(3,-1,D);Al=[1]
		for T in A(5):Al.append(Al[-1]*Ak%D)
		Cd=[E(M.ZK_NUM[B][A]*Al[A]for A in A(6))*Cc%D for B in A(6)];Ce=-n(BR,-1,D)%D;AK=[A*Ce%D for A in Cd];U=AK[0];m=[];BS=[]
		for DQ in A(32):Cf=[P.randint(-300,300)for A in A(5)];Cg=P.randint(-200,150);v=[[Cg+A]+Cf for A in A(32)];BS.append(v);m.extend(v)
		Ch=lambda v:A6.sumprod(L._mv6(BK,v),v);BT=Ae(A(C(m)),key=lambda idx:(Ch(m[idx]),m[idx]));BU=[0]*C(m)
		for(Z,Am)in c(BT):BU[Am]=Z
		BV=[-1]*C(m);BW=0
		for v in BS:
			Ci=v[0];AL=E(Ci[A]*AK[A]for A in A(6))%D
			for W in v:
				Z=BU[BW];BW+=1;BV[Z]=AL;w=E(W[A]*AK[A]for A in A(6))%D
				if AL!=w:AJ+=1
				Ah+=1;p=AL+U;AL=p-D if p>=D else p
		for(Z,Am)in c(BT):
			W=m[Am];w=E(W[A]*AK[A]for A in A(6))%D
			if BV[Z]!=w:Ai+=1
	Cj=546.1*sqrt(M.QA_MAX)*sqrt(196608./753729.);AM=20000;Ck=E(5.*((A+.5)/AM)**4*sqrt(J-((A+.5)/AM)**2)for A in A(AM))/AM;BX=2.*Cj*Ck;BY=J+2.*E(((A/AH(M.B_A_SHELLS))**(J/3.))**2.5 for A in A(1,M.B_A_SHELLS));BZ=BX/BY
	if not BZ>=34.:AJ+=1
	Ba=V[3]==[0,0,0,0,-1,0]and V[4]==[0,0,0,0,0,-1]and V[5]==[0,0,0,1,0,0];x=0;An=0
	for T in A(450):
		q=[P.randint(-300,300)for A in A(6)];y=[P.randint(-400,400)for A in A(6)];W=q+y;Ao=[];Ap,Aq=q[:],y[:]
		for T in A(3):
			for Cl in(1,-1):
				for Cm in(1,-1):Ao.append([Cl*A for A in Ap]+[Cm*A for A in Aq])
			Ap=L._mv6(V,Ap);Aq=L._mv6(V,Aq)
		Cn=q[3]-q[4]+q[5];Ar=L._mv6(V,q)
		if Ar[3]-Ar[4]+Ar[5]!=Cn:x+=1
		U=L._cone_of(W)
		if U>=0:
			Bb,Bc=L._canon_cone_ref(t(W[:6]),t(W[6:]),V,BL);Co=h(Bb)+h(Bc);Bd=[A for A in Ao if A[3]-A[4]+A[5]>0 and A[3]>-A[4]and A[3]>A[5]and A[6]>0]
			if C(Bd)!=1 or Bd[0]!=Co:x+=1
			for z in Ao:
				Cp,Cq=L._canon_cone_ref(t(z[:6]),t(z[6:]),V,BL)
				if(Cp,Cq)!=(Bb,Bc):x+=1
			An+=1
	As=R(I(1764*572.**2*CX));Cr=1<<38;AN=Y;At=0;Au=1<<64
	for Aj in(47,52,56,61):
		H=(1<<Aj)+1
		while O:
			if H&7 in(1,3)and M._isp(H):
				Av=L._find_root_h(H)
				if Av is not G:
					Cs=L._eval_poly(M.W_COEFFS,Av,H);Be=-((M.U_BN254+1)%H*Cs+2)%H
					if Be!=0:
						Bf=L._sqrt_mod(n(Be,-1,H),H)
						if Bf>0:break
			H+=2
		Ct=n(3,-1,H);Aw=[1]
		for T in A(5):Aw.append(Aw[-1]*Av%H)
		Bg=[E(M.ZK_NUM[B][A]*Aw[A]for A in A(6))*Ct%H for B in A(6)];Bh=Bg+[-Bf*A%H for A in Bg];Cu=n(Bh[0],-1,H);Bi=[[H if A==0 else 0 for A in A(12)]]
		for Bj in A(1,12):
			Ax=-Bh[Bj]*Cu%H
			if Ax>H//2:Ax-=H
			Bi.append([Ax if A==0 else 1 if A==Bj else 0 for A in A(12)])
		T,a,T=DESC.bareiss_lll_12d(Bi,BK,1764,1000,N,9,10,(99,100),O);Cv=((a[0]*As<<38)+a[1]-1)//a[1];Bk=(a[2]<<38)//(a[1]*As);Au=min(Au,Bk);AO=[0]*12
		for A0 in A(11,-1,-1):Cw=A6.isqrt((a[A0]*As+a[A0+1]-1)//a[A0+1])+1;AO[A0]=Cw+E((AO[A]+1)//2 for A in A(A0+1,12))
		Cx=E(AO[A]for A in A(2,12))+1;Ay=2*AO[1]+2;Cy=(2*Ay*Cx*Bk>>32)+2;Cz=Cr+Cy+Ay*Ay;Bl=(Cz*Cv>>64)+1
		if Bl>=1<<40:At+=1
		AN=X(AN,log2(Bl))
	r=0;C_=1<<40;Bm=0;Bt=0
	for D0 in(0,1,17,(1<<34)-1):
		AP=C_+(D0<<16)+8;Az=AP+56
		for D1 in A(1,8200):
			AQ=Az;Az+=8
			if not(AP+56<=AQ and AQ+8<=AP+32768):r+=1
			Bn=AQ>>15&1;D2=D1%4089==0
			if i(Bn)!=D2:r+=1
			if Bn:
				Bo=AQ-32768+8
				if Bo!=AP:r+=1
				Az=Bo+56;Bm+=1
		Bt+=(Az-(AP+56))>>3;Az=AP+56
	if Bm!=8 or Bt!=84 or Bm*4089+Bt!=4*8199:r+=1
	AR=0
	for A_ in(8,16):
		for AS in(35,42,48,50):
			D3=1<<AS;AT=4000;B0=AT<<17|15;Bp=Ae((P.randint(1,5000),P.randrange(A_))for A in A(200));D4=[A<<17|B for(A,B)in Bp]
			for B1 in(1,-1):
				B2={};B3={};Bq=1<<55 if B1>0 else(1<<55)+(A_-1)*D3
				for B4 in D4:
					if B4>B0:break
					A1=B4&15;D5=Bq+(A1<<AS)if B1>0 else Bq-(A1<<AS);A2=D5+(B4>>16);B2[A2]=B2.get(A2,0)+720&65535
				for(Z,A1)in Bp:
					if Z>AT:break
					D6=A1 if B1>0 else A_-1-A1;A2=(1<<55)+(D6<<AS)+(Z<<1);B3[A2]=B3.get(A2,0)+720&65535
				if B2!=B3:AR+=1
			if AT<<17|15>B0 or AT+1<<17|0<=B0:AR+=1
	B5=0
	for Br in(-64,-63,-1,0,1,63,64,559):
		Bs=Br>>6
		for Bt in(8,16,32,64):
			Bu=R(I(log2(Bt)));Bv=Br>>Bu<<Bu;D7=Bv+Bt-1
			if Bv>>6!=Bs or D7>>6!=Bs:B5+=1
	import fd_bounds as D8;AU=D8.main();import exact_levels as D9;Bw=D9.main();B6=AU['eps_or_bound'];A3=0
	if not B6<=M.SC_GUARD_DELTA:A3+=1
	import stor_bound as AV;A4=AV.main()
	if not(A4[o]and AU[o]and B6<=AH(AV.EPS_OR_MAX)and AH(AV.EPS_OR_MAX)<=AH(AV.DELTA)and AU['exact_per_orbit_ir_log2']<=log2(M.C_LAT_EXC)and Bw[o]):A3+=1
	Bx=i(A4['sink_ok']);By=Bz=Y;B_=551.94
	for DA in A(120):
		C0=((DA+.5)/12e1)**.4;C1=sqrt(J-C0)*B_
		for DB in A(8):
			B7=8.*(DB+.5)/8.;C2={}
			for y in A(ceil(B7-C1),R(B7+C1)+1):W=X(Y,J-C0-((y-B7)/B_)**2)**3;C2.setdefault(y>>3,[]).append(W)
			for C3 in C2.values():By+=8.*X(C3);Bz+=E(C3)
	C4=By/Bz
	if not C4<=1.05:A3+=1
	B8=0;B9=256;DC=[32768-P.randint(2000,8000)for A in A(B9)];b=[DC[:]for A in A(8)];C5=k()
	for Q in A(8):
		for AW in A(B9):
			if P.random()<.03:b[Q][AW]=b[Q][AW]+9000&65535
			if b[Q][AW]&32768:C5.add((Q,AW))
	C6=k()
	for U in A(0,B9,4):
		C7=0
		for Q in A(8):DD=b[Q][U]|b[Q][U+1]<<16|b[Q][U+2]<<32|b[Q][U+3]<<48;C7|=DD
		if C7&0x8000800080008000:
			for Q in A(8):
				for C8 in A(4):
					if b[Q][U+C8]&32768:C6.add((Q,U+C8))
	if C6!=C5:B8+=1
	from fractions import Fraction as A5;DE=[A5(A)for A in M.H_COEFFS];BA=[[A5(A,3)for A in A]for A in M.ZK_NUM];B=L.PHI_F3
	def DF(a,b):
		B=[A5(0)]*(C(a)+C(b)-1)
		for(F,G)in c(a):
			for(H,I)in c(b):B[F+H]+=G*I
		while C(B)>6:
			D=B.pop()
			if D:
				J=C(B)-6
				for E in A(6):B[J+E]-=D*DE[E]
		return B+[A5(0)]*(6-C(B))
	K=[BA[B][:]+[A5(1 if B==A else 0)for A in A(6)]for B in A(6)]
	for S in A(6):
		C9=next(A for A in A(S,6)if K[A][S]!=0);K[S],K[C9]=K[C9],K[S];DG=K[S][S];K[S]=[A/DG for A in K[S]]
		for A8 in A(6):
			if A8!=S and K[A8][S]:DH=K[A8][S];K[A8]=[K[A8][A]-DH*K[S][A]for A in A(12)]
	DI=[A[6:]for A in K];AX=0
	for d in A(6):
		for e in A(6):
			DJ=DF(BA[d],BA[e]);CA=[E(DJ[A]*DI[A][B]for A in A(6))for B in A(6)]
			if A7(A.denominator!=1 for A in CA):AX+=1
			else:
				DK=[A.numerator for A in CA]
				for BB in A(3):
					if E(B[BB][A]*DK[A]for A in A(6))%3!=B[BB][d]*B[BB][e]%3:AX+=1
	CB=(B[0][0]*(B[1][1]*B[2][2]-B[1][2]*B[2][1])-B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0])+B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]))%3;DL=CB!=0 and j(B[A][0]==1 for A in A(3));BC=[B.index(t(E(B[C][A]*V[A][D]for A in A(6))%3 for D in A(6)))for C in A(3)];DM=Ae(BC)==[0,1,2]and BC!=[0,1,2];CC=E(1 for B in A(729)if A7(B//3**A%3==0 and B//3**(3+A)%3==0 for A in A(3)));CD=E(1<<3-E(1 for A in A(3)if B//3**A%3==0)for B in A(27));BD=0;CE=0
	for T in A(250):
		BE=[P.randint(-40,40)for A in A(6)];BF=[P.randint(-40,40)for A in A(6)]
		if not A7(BE)or not A7(BF):continue
		if L._bad_f3(BE+BF):
			CE+=1
			if M.is_ideal_primitive_oh(BE,BF):BD+=1
	BG=0;AY=[G]*448
	for A9 in A(1,7):
		for AA in A(1,61):
			BH=A9<<6|AA;f=[A for A in A(AA)if not A9>>A%3&1]
			if not f:AY[BH]='NONE',0,0
			elif C(f)==1:AY[BH]='TAIL1',f[0],1
			else:CF=[f[A+1]-f[A]for A in A(C(f)-1)];AB='C3'if j(A==3 for A in CF)else'C12'if CF[-1]==1 else'C21';AY[BH]=AB,f[0],C(f)
	AZ=[(0,2880),(3840,3864)]+[(8192*A,8192*A+5554)for A in A(1,12)]+[(131072,139264)];AZ.sort();CG=E(1 for A in A(C(AZ)-1)if AZ[A][1]>AZ[A+1][0])
	for A9 in A(1,7):
		for CH in h(A(0,64))+[120,121,125]:
			Aa=[];CI,CJ,AC=1000,2000,CH
			while AC>0:
				AA=60 if AC>60 else AC;AB,CK,e=AY[A9<<6|AA]
				if e>0:
					AD,AE=CI+CK*7,CJ+CK*13
					if AB=='TAIL1':Aa.append((AD,AE))
					elif AB=='C3':
						for d in A(e):
							Aa.append((AD,AE))
							if d+1<e:AD+=21;AE+=39
					else:
						BI=1 if AB=='C12'else 2;AF=[]
						for T in A(e-1):AF.append(BI);BI=3-BI
						AF.reverse()
						for d in A(e):
							Aa.append((AD,AE))
							if d<C(AF):AD+=AF[d]*7;AE+=AF[d]*13
				AC-=AA
				if AC>0:CI+=420;CJ+=780
			w=[(1000+A*7,2000+A*13)for A in A(CH)if not A9>>A%3&1]
			if Aa!=w:BG+=1
	AG=0
	for CL in(-3145728,-100000,-17,-1,0,1,2,3,17,100000,3145728):
		z=CL+(768<<12)&4294967295;DN=z*1431655766>>32;DO=z-3*DN
		if DO!=CL%3:AG+=1
	for CM in(0,1,2,50,400):
		Ab=2369;s=CM<<12|Ab;CN=0
		while O:
			if s&4095!=Ab:AG+=1
			p=2048+((Ab-2048)*5+7)%729;s=s&~4095|p;s=s-4096&F;Ab=p;CN+=1
			if s>>63&1:break
		if CN!=CM+1:AG+=1
	Ac=0;BJ=ceil(2.**A4['score_node_log2']/2.**38);CO=R(2.**A4['Ea_plus_log2'])+1
	if not(BJ<1<<26 and(BJ-1<<38)+CO+1<1<<64):Ac+=1
	for CP in(0,1,(1<<34)-1,(1<<35)-1):
		for CQ in(0,1,BJ-1):
			for CR in(1,CO):
				CS=CP<<29|CQ
				if CS>>26!=8*CP or CR+(CS<<38&F)&F!=(CQ<<38)+CR:Ac+=1
	CT=AX==0 and DL and DM and CC==217 and CD==125 and BD==0 and CE>=40 and BG==0 and CG==0 and AG==0 and Ac==0;DP=CT and CY and Ca and CZ==0 and AJ==0 and Ai==0 and Ah==3072 and Ba and x==0 and An>=300 and At==0 and AN<25. and r==0 and AR==0 and B5==0 and A3==0 and Bx and B8==0 and BP2[o]and BP3[o];return l(ok=DP,desc_flush_e2e=BP2,cbig_copy_coverage=BP3,b1_cov_k64_exact=I(BN,5),b1_cov_k256_exact=I(Af,5),b1_pref_cov_budget=M.B1_PREF_COV,b1_c_hit_lo_exact=I(BP,6),b1_c_hit_lo_budget=M.C_HIT_LO,b1_c_b1_row_budget=M.C_B1_ROW,b1_e2e=u,b1c_e2e=Ag,lat_apply_e2e=BO,a0_chord_kta_tested=Ah,a0_chord_kta_errs=AJ,a0_chord_ai_order_errs=Ai,a0_chord_mean_points=I(BX,2),a0_chord_mean_pieces=I(BY,4),a0_chord_piece_mean_points=I(BZ,2),cone3_s35_alg_ok=Ba,cone3_bijection_tested=An,cone3_bijection_errs=x,fd_rem0_max_r2_bits=I(AN,2),fd_rem0_u40_errs=At,desc_ring_cadence_errs=r,sh17_x4_var_ks_errs=AR,b0_floor_div_nest_errs=B5,over_radius_eps_bound=I(B6,7),fd_bounds=AU,exact_levels=Bw,scan_group_overhead=I(C4,4),stor_bound=A4,fd_A1_min_log2=I(log2(Au),2),row_capacity_guard_errs=A3,dummy_sink_blocks_c0=1<<15,dummy_sink_disjoint_ok=Bx,init_scan8_readonly_errs=B8,v28_wheel_ok=CT,v28_wheel_hom_errs=AX,v28_wheel_det3_f3=CB,v28_wheel_sigma_perm=BC,v28_wheel_bad_729=CC,v28_wheel_rep_27=CD,v28_wheel_false_discards=BD,v28_wheel_wtab_errs=BG,v28_sp_alias_errs=CG,v28_wheel_x23_barrett_errs=AG,v28_emit10_errs=Ac)
D=re.compile
B='x(\\d+)'
H='#(\\d+)'
BL=[(e,D(rf"ldp {B}, {B}, \[{B}\], {H}$")),(f,D(rf"ldp {B}, {B}, \[{B}\]$")),(m,D(rf"stp {B}, {B}, \[{B}\], {H}$")),(Ah,D(rf"stp {B}, {B}, \[{B}, #-(\d+)\]!$")),(Ag,D(rf"str {B}, \[{B}, #-(\d+)\]!$")),('ld64b',D(rf"ld64b {B}, \[{B}\]$")),('st64b',D(rf"st64b {B}, \[{B}\]$")),(BF,D(rf"stp {B}, {B}, \[{B}\]$")),(r,D(rf"ldr {B}, \[{B}\], {H}$")),(s,D(rf"ldr {B}, \[{B}, {B}\]$")),(u,D(rf"str {B}, \[{B}\], {H}$")),(BE,D(f"add {B}, {B}, {B}, lsl {H}$")),(BD,D(f"add {B}, {B}, {B}$")),(p,D(f"add {B}, {B}, {H}, lsl #12$")),(x,D(f"add {B}, {B}, {H}$")),(BC,D(f"sub {B}, {B}, {B}, lsl {H}$")),(BB,D(f"sub {B}, {B}, {H}$")),(Af,D(f"sub {B}, xzr, {B}$")),(B9,D(f"sub {B}, {B}, {B}$")),(V,D(f"subs {B}, {B}, {B}$")),(Q,D(f"subs {B}, {B}, {H}$")),(P,D(f"cmp {B}, {H}$")),('cmp',D(f"cmp {B}, {B}$")),('tst',D(f"tst {B}, {B}$")),('orr',D(f"orr {B}, {B}, {B}$")),(B8,D(f"csel {B}, {B}, {B}, hs$")),(Ac,D(f"csel {B}, {B}, {B}, hi$")),(AC,D(f"and {B}, {B}, #0x([0-9a-f]+)$")),(AZ,D(f"and {B}, {B}, {H}$")),('lsr',D(f"lsr {B}, {B}, {H}$")),('ubfx',D(f"ubfx {B}, {B}, {H}, {H}$")),(AB,D(f"adr {B}, ([.\\w]+)$")),('blr',D(f"blr {B}$")),('br',D(f"br {B}$")),(AA,D('b ([.\\w]+)$')),(B1,D('ret(?: x\\d+)?$')),(A5,D(f"cbz {B}, ([.\\w]+)$")),(Z,D(f"tbz {B}, {H}, ([.\\w]+)$")),(a,D(f"tbnz {B}, {H}, ([.\\w]+)$")),(b,D('b\\.(eq|ne|hi|lo|ls|hs|pl) ([.\\w]+)$')),(B7,D(rf"staddh w(\d+), \[{B}\]$")),(B6,D(rf"staddb w(\d+), \[{B}\]$")),(B5,D(rf"ldp {B}, {B}, \[sp, {H}\]$")),(B4,D(rf"stp {B}, {B}, \[sp, {H}\]$")),(B3,D(rf"ldp {B}, {B}, \[{B}, {H}\]$")),(As,D(rf"ldr {B}, \[{B}, {H}\]$")),('ldr',D(rf"ldr {B}, \[{B}\]$")),(Ar,D(rf"ldr {B}, \[{B}, {B}, lsl #3\]$")),(Aq,D(rf"ldr {B}, \[sp, {H}\]$")),(Ap,D(rf"str {B}, \[sp, {H}\]$")),(AY,D(rf"str {B}, \[{B}, {H}\]$")),(AO,D(rf"str {B}, \[{B}, #-(\d+)\]$")),(AN,D(rf"ldur {B}, \[{B}, #-(\d+)\]$")),(AX,D(rf"str xzr, \[{B}, {H}\]$")),('str',D(rf"str {B}, \[{B}\]$")),(AM,D(rf"str {B}, \[{B}, {B}, lsl #3\]$")),('ldar',D(rf"ldar {B}, \[{B}\]$")),('bl',D('^bl ([.\\w]+)$')),(AJ,D(f"^mrs {B}, nzcv$")),(_k,D(f"^msr nzcv, {B}$")),(AI,D(f"sub sp, sp, {H}$")),(AG,D(f"add sp, sp, {H}$")),(_n,D(rf"stp {B}, {B}, \[sp, #-(\d+)\]!$")),(AF,D(rf"ldp {B}, {B}, \[sp\], {H}$")),(A3,D(f"cbnz {B}, ([.\\w]+)$")),(_p,D(f"add {B}, sp, {H}$")),('ldadd',D(rf"ldadd {B}, {B}, \[{B}\]$")),(Ao,D(f"add {B}, {B}, {B}, lsr {H}$")),(An,D(f"sub {B}, {B}, {H}, lsl #12$")),(Al,D(f"mov {B}, {H}$")),(AW,D(f"mov {B}, {B}$")),('extr',D(f"extr {B}, {B}, {B}, {H}$")),('sbfx',D(f"sbfx {B}, {B}, {H}, {H}$")),('mul',D(f"mul {B}, {B}, {B}$")),('madd',D(f"madd {B}, {B}, {B}, {B}$")),('msub',D(f"msub {B}, {B}, {B}, {B}$")),('udiv',D(f"udiv {B}, {B}, {B}$")),(Ak,D(f"lsl {B}, {B}, {B}$")),('bfi_w',D('bfi w(\\d+), w(\\d+), #(\\d+), #(\\d+)$')),(Aj,D(rf"ldr {B}, \[{B}, w(\d+), sxtw #3\]$")),(Ai,D(rf"ldr {B}, \[{B}, w(\d+), uxtw #3\]$"))]
def y(path,prefix):
	D,J,F,B,E,H=[],{},[],G,G,[]
	for K in AL.ko(path):
		I=K.strip()
		if I.startswith(CN):B=I.split()[1];continue
		if I.startswith(CM):B=G;continue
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
def BM(path):return y(path,'b1_')
def lat_apply_e2e(path,seed=20261125):
	CO='e8_sync_apply';BY='emit8_lazy_flush';B0='e8_apply_end';B2='emit8_epoch_flush';Ac='e8_sync_ret';x=path;CP,Ad,DX=y(x,'lat_');CQ=q(CP,Ad);CR=L.count_kernel_segments(x);BZ=CR.get(AK,-1);B3=E(1 for A in DX if A=='lat_apply_page');AM=Ad['apply_end']-Ad['apply'];CS=CR.get('lat_sync_apply',-1);CT=(BZ-3+2)/4089.;CU=(AM+2)/(AM//10*8)+(B3+8+CS)/4089.;Ba=random.Random(seed);DY,ES,p=y(x,'emit');ET=[A for A in DY];A2,a,Ae,r,Bb={},{},G,G,G;s={AE:[],A_:[],Az:[],Au:[]};B4=G
	for CV in AL.ko(x):
		Bc=CV.strip()
		if Bc.startswith(CN):Ae=Bc.split()[1];continue
		if Bc.startswith(CM):Ae=G;continue
		D=CV.split('//',1)[0].strip()
		if not D or D.startswith('.')and not D.endswith(w):continue
		if D.endswith(w):
			if r is not G and r!=Ab:a.setdefault(r,[]).append(D)
			if r!=Ab:r=D[:-1]if D[:-1]in(CL,BW,BV,BU,Ay,CK,Ab)else G
			B4=D[:-1]if D[:-1]in s else G
			if D in(CJ,CI)and Bb in(BT,CH):a[Bb]=D
			continue
		if r is not G:
			a.setdefault(r,[]).append(D)
			if r not in(Ay,CK,Ab)or C(a[r])>=2:r=G
		if Ae:A2.setdefault(Ae,[]).append(D);Bb=Ae
		if B4:
			s[B4].append(D)
			if D.startswith('b '):B4=G
	B5=a.get(Ab,[]);DZ=a.get(CL)==['wheel_disp4:']and a.get(BT)==CJ and a.get(CH)==CI and a.get(BW)==['add x2, x2, x26']and a.get(BV)==['add x2, x2, x26, lsl #1']and a.get(BU)==['add x2, x2, x16']and a.get(Ay)==[BS,Ax]and B5==[BS,Ax]and B1 not in B5;AN=A2.get(CG,[]);Bd=A2.get(BT,[]);B6=A2.get(CC,[]);Be=A2.get('emit9_step2',[]);Bf=A2.get('emit9_step3',[]);Bg=A2.get(CB,[]);Da=A2.get(AK,[]);Db=[BS,Ax];CW=AN+Bd+B6+Be+Bf+Bg+Db;CX=C(AN);Bh=CX+C(Bd);CY=Bh+C(B6);CZ=CY+C(Be);Dc=CZ+C(Bf);Dd=Dc+C(Bg);Ca=C(CW);Cb=Ca+C(s[AE]);Cc=Cb+C(s[A_]);Cd=Cc+C(s[Az]);Ce=Cd+C(s[Au]);Bi=CW+s[AE]+s[A_]+s[Az]+s[Au]+Da;AO=C(Bi);B7=AO+1;Bj=C(Bi);Cf=Bi+CP;AO=C(Cf);B7=AO+1;B8={BW:Bh+4,BV:CY+4,BU:CZ+4,Ay:Dd,AE:Ca,A_:Cb,Az:Cc,Au:Cd,AK:Ce,BP:Ce+13,BR:AO,BQ:B7};B8.update({A:Bj+B for(A,B)in Ad.items()});Cg=q(Cf,B8);b={};f=1<<48;Af=1<<50;AP=1<<46;A3=1<<45;AQ=A3+(1<<20);Ch=19;b[AP+480]=Ch;b[AP+488]=0xcafebabe12345678;Ag=0,1,3,6;Ah={A:(1<<54)+65536*(A+1)for A in Ag};Bk={A:{}for A in Ag};Bl={A:{}for A in Ag}
	for AR in Ag:b[f+8*AR]=Ah[AR]+64;b[Ah[AR]]=f+8*AR;b[Ah[AR]+24]=AR
	Bm=4294967291&~(7<<23)|1<<23;De=Bm-(1<<32)if Bm>>31 else Bm;b[A3+(De<<3)&F]=AQ;b[AQ+48]=4*Bh;b[AQ+56]=4*CX;Ai=0;Df=0;Q=O
	try:
		B9=W(Cg,b,{});J=B9.x;J[1]=8;J[10]=A3;J[16]=24;J[17]=24;J[26]=8;J[27]=8;J[31]=AP;Ci=1<<48;Dg=0,1,3,6;Aj=8178
		for t in A(Aj):
			for Ak in Dg:Cj=1+(t*37+Ak*13)%4096 if t<4089 else 5001+(t*53+Ak*17)%4096;b[Af+8*(t*7+Ak)]=Ci+Cj;AS=Ci+Cj;Bl[Ak][AS]=Bl[Ak].get(AS,0)+Ch&255
		Bn={};J[23]=Aj-1;Ck=O
		for t in A(Aj):
			J[10]=A3;J[2]=f-(8 if t==0 else 0);J[5]=Af+8*(t*7-(1 if t==0 else 0));J[6]=4294967291;J[14]=1;J[0]=7 if t==0 else 6;J[23]=J[23]-1&F;B9.N=i(J[23]>>63)
			def Dh(cpu):
				A=cpu;nonlocal Ai;Ai+=1;B=A.x[14]
				if B not in Bk or A.x[28]!=Ah[B]+8:raise S('bad node id')
				A.m16=Bk[B]
			def Di(cpu):cpu.m16={}
			Dj=B9.run(0,{AO,B7},{B8[At]:Dh,B8[BO]+1:Di},Bn)
			if Dj!=(B7 if t==Aj-1 else AO)or B9.N!=i(J[23]>>63):Ck=N
		Dk=E(B for(A,B)in Bn.items()if A<Bj);Dl=E(B for(A,B)in Bn.items()if A>=Bj);Dm=Ck and j(b[f+8*A]==Ah[A]+64 and Bk[A]==Bl[A]for A in Ag);Q=DZ and C(AN)==4 and C(Bd)==2 and C(B6)==6 and C(Be)==6 and C(Bf)==6 and C(Bg)==4 and Ai==8 and Df==0 and Dk==Aj*27+2+1+120 and Dl+16*Ai<=8*int(5184.852)and Dm and J[1]==8 and J[31]==AP and b[AP+488]==0xcafebabe12345678 and j(A[0]!=Aa for A in Cg)
		if Q:
			Dn=[A.split('//',1)[0].strip()for A in AL.ko(x)];BA,Cl,Bo,BB={},[],N,G
			for D in Dn:
				if not D:continue
				if D=='.altmacro':Bo=O;continue
				if D=='.noaltmacro':Bo=N;continue
				if not Bo:continue
				if D.startswith('.macro '):Bp=D[7:].strip().split(G,1);Cm=Bp[0];Do=[A.strip()for A in Bp[1].split(',')]if C(Bp)>1 else[];BB=Cm;BA[Cm]=Do,[];continue
				if D=='.endm':BB=G;continue
				if BB is not G:BA[BB][1].append(D)
				else:Cl.append(D)
			A8={};d=[];z={};Cn={};Bq={};Dp={'__builtins__':{}}
			def Br(expr):
				A=expr
				if A in A8:return A8[A]
				if A.isdigit():return R(A)
				B=Cn.get(A)
				if B is G:B=compile(A,'','eval');Cn[A]=B
				return R(DW(B,Dp,A8))
			def Co(ln,env):
				if not env or'\\'not in ln:return ln
				A=ln
				for(B,C)in env.items():A=A.replace(rf"\{B}\()",g(C)).replace(f"\\{B}",g(C))
				return A
			def BC(lines,env):
				P='.if ';J=env;L=lines;E,M=0,C(L)
				while E<M:
					B=L[E];E+=1
					if J and'\\'in B:B=Co(B,J)
					if not B:continue
					if B.startswith('.set '):R,S=B[5:].split(',',1);A8[R.strip()]=Br(S.strip());continue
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
							if Br(Co(T,J)):BC(I,J);break
						continue
					if B.startswith(CF):
						U=Br(B[6:].strip());I=[];F=0
						while E<M:
							D=L[E];E+=1
							if D.startswith(CF):F+=1;I.append(D)
							elif D=='.endr':
								if F==0:break
								F-=1;I.append(D)
							else:I.append(D)
						for c in A(U):BC(I,J)
						continue
					if w in B and not B.startswith('.'):
						N,V=B.split(w,1)
						if N.strip()and' 'not in N.strip():
							z[N.strip()]=C(d);B=V.strip()
							if not B:continue
					elif B.endswith(w):z[B[:-1].strip()]=C(d);continue
					K=B.split(G,1)
					if K[0]in BA:
						W,X=BA[K[0]];Y=[A.strip()for A in(K[1].split(',')if C(K)>1 else[])];Q={B:g(A8[A[1:]])if A.startswith('%')else A for(B,A)in v(W,Y)};O=K[0],BX(Q.items())
						if O in Bq:d.extend(Bq[O]);continue
						Z,a,b=C(d),C(z),dict(A8);BC(X,Q)
						if C(z)==a and A8==b:Bq[O]=d[Z:]
						continue
					d.append(B)
			BC(Cl,{})
			def BD(start_idx):
				B=[]
				for D in A(start_idx,C(d)):
					B.append(d[D])
					if d[D]==Ax:break
				return B
			K={};A9=(1<<54)+8
			for BE in A(790):K[f+8*BE]=A9+56+65536*BE;K[Af+8*BE]=(1<<48)+BE+1
			def Cp(mode,s_op,bm,r0,Lc):
				E=mode;B=[A for A in A(Lc)if not bm>>(r0+A)%3&1]
				if not B:return B,h(B5)
				if C(B)==1:
					D=B[0]
					if D==0:return B,BD(z[f"e{E}_s0_p0"]+127*s_op)
					return B,BD(z[f"wheel_skip{D}_emit{E}_last"])
				D=B[0];H=[B-A for(A,B)in v(B,B[1:])];G=bin(bm).count('1');F=0 if G==0 else 3 if G==2 else 1 if H[-1]==1 else 2
				if D==0:I=128 if F==0 else 43 if F==3 else 86;return B,BD(z[f"e{E}_s0_p{F}"]+(I-C(B))*s_op)
				return B,BD(z[f"e{E}_s{D}_p{F}_k{C(B)}"])
			for(BF,Al,Bs)in((8,5,3),(9,6,4)):
				for X in(0,1,3,7):
					for A4 in(0,1):
						for U in(1,2,3,12,128):
							m,Cq=Cp(BF,Al,X,A4,U);Cr=h(AN)+Cq;Dq=C(AN);Y=C(Cr);Am={BR:Y,BQ:Y+1}
							for AA in Cq:
								if AA.startswith('tbnz ')and CE in AA:Am[AA.rsplit(',',1)[1].strip()]=Y+2
							Dr=q(Cr,Am);AB=A4&4294967295&~(7<<23)|X<<23;Bt=AB-(1<<32)if AB>>31 else AB;K[A3+(Bt<<3)&F]=AQ;K[AQ+(U-1)*8]=4*Dq;K.update({f+8*A:A9+56+65536*A for A in A(U)});AT=W(Dr,K,{});B=AT.x;B[1],B[2],B[5],B[6],B[0],B[14]=8,f,Af,A4,U-1,X;B[10],B[16],B[17],B[23],B[26],B[27]=A3,24,24,1,8,8;An={};AT.run(0,{Y,Y+1},{},An);Bu=[K[A9+56+65536*A]-(1<<48)-1 for A in A(U)if K[f+8*A]==A9+64+65536*A];Ds=4+(2 if m and m[0]>0 else 0)+(Al*(C(m)-1)+Bs if m else 0)+1
							if Bu!=m or E(An.values())!=Ds:Q=N;break
						if not Q:break
					if not Q:break
				if not Q:break
			if Q:
				Dt,Du,p=y(x,'chord_chunk')
				def Dv(start_idx):
					B=[]
					for D in A(start_idx,C(d)):
						B.append(d[D])
						if d[D]==B1:break
					return B
				Cs=(0,0,128),(0,1,86),(0,1,85),(1,2,85),(0,3,43),(1,3,43),(2,3,42);Ct=[AQ+8192*(A+1)for A in A(3)]
				for(BF,Al,Bs)in((8,5,3),(9,6,4)):
					Dw={A:Dv(z[f"c{BF}_s{A[0]}_p{A[1]}_k{A[2]}"])for A in Cs}
					for X in(0,1,3,7):
						for A4 in(-5,-4):
							for U in(129,256,781):
								m=[A for A in A(U)if not X>>(A4+A)%3&1];BG=(U+127)//128;Cu=U-128*(BG-1);Dx=(A4+128*(BG-1))%3;p,Dy=Cp(BF,Al,X,Dx,Cu);n=h(AN);Cv=C(n);n.extend(Dt);Dz=C(n);n.extend(B5);D_=C(n);n.extend(Dy);Cw={}
								for Cx in Cs:Cw[Cx]=C(n);n.extend(Dw[Cx])
								Y=C(n);Am={CG:0,CD:Cv+Du[CD],BR:Y,BQ:Y+1}
								for AA in n:
									if AA.startswith('tbnz ')and CE in AA:Am[AA.rsplit(',',1)[1].strip()]=Y+2
								E0=q(n,Am)
								for Cy in A(3):
									Bv=Ct[Cy];K[Bv+(U-1)*8]=4*(Dz if X==7 else Cv);K[Bv+(Cu-1)*8]=4*D_
									if X<7:BH=[A for A in A(128)if not X>>(Cy+A)%3&1];E1=BH[0];E2=BH[-1]-BH[-2];Cz=bin(X).count('1');E3=0 if Cz==0 else 3 if Cz==2 else 1 if E2==1 else 2;K[Bv+6248]=4*Cw[E1,E3,C(BH)]
								for E4 in A(BG):C_=A4+128*E4;AB=C_&4294967295&~(7<<23)|X<<23;Bt=AB-(1<<32)if AB>>31 else AB;K[A3+(Bt<<3)&F]=Ct[C_%3]
								K.update({f+8*A:A9+56+65536*A for A in A(U)});AT=W(E0,K,{});B=AT.x;Bw=0 if U==781 else F;AT.N=i(Bw>>63);B[1],B[2],B[5],B[6],B[0],B[14]=8,f,Af,A4&4294967295,U-1,X;B[10],B[16],B[17],B[23],B[26],B[27]=A3,24,24,Bw,8,8;B[30],B[31]=0xcafebabe12345678,AP;An={};E5=AT.run(0,{Y,Y+1},{},An);Bu=[K[A9+56+65536*A]-(1<<48)-1 for A in A(U)if K[f+8*A]==A9+64+65536*A];D0=2 if m and m[0]>0 else 0;E6=8 if X==7 else 7+D0+(BG-1)*(6+D0+21)+(Al*(C(m)-1)+Bs if m else 0)+2;E7=Y if Bw==0 else Y+1
								if Bu!=m or B[30]!=0xcafebabe12345678 or E5!=E7 or E(An.values())>E6:Q=N;break
							if not Q:break
						if not Q:break
					if not Q:break
	except(Aw,S,Av):Q=N
	BI,D1,Bx={},{},{};E8=1<<44;D2={};AC=Q
	try:
		for(By,D3,E9)in((4089,19,8),(4089,13,72),(4089,11,136),(257,17,8),(64,9,72),(1,15,8),(0,7,8)):
			Ao=E8+E9;BI[Ao]=By;BI[Ao+8]=D3
			for EA in A(By):AS=(1<<40)+Ba.randrange(1,512);BI[Ao+56+8*EA]=AS;Bx[AS]=Bx.get(AS,0)+D3&255
			Bz=W(CQ,BI,D1);Bz.x[28]=Ao;Bz.run(Ad[DV],k(),{},D2)
			if Bz.x[4]!=Ao+56+8*By:AC=N
		AC=AC and D1==Bx
	except(Aw,S,Av):AC=N
	D4=E(D2.values());D5=12589;D6=D5*(AM+2)/(AM//10*8)+7*(B3+34);B_,T,p=y(x,B2);D7,EB,p=y(x,'emit8_apply');T=l(T)
	for(EC,C0)in EB.items():T[EC]=C(B_)+C0
	D8=q(B_+D7,T);AD,D9={},{};u,H,A0,BJ=1<<40,1<<54,(0,0,1,7,8,9,63,64,65,1024,1027,2048,4095,8184,0),17;DA=[{}for A in A(C(A0))];C1=[{}for A in A(C(A0))]
	for(P,Ap)in c(A0):
		AF=H+P*65536;Aq=AF+64;A1=u+8*(37*P+5);AD[AF]=A1;AD[AF+24]=P;AD[A1]=Aq+8*Ap
		for C2 in A(Ap):AG=(1<<48)+Ba.randrange(1,2048);AD[Aq+8*C2]=AG;C1[P][AG]=C1[P].get(AG,0)+BJ&255
	Ar=0
	def ED(u):
		nonlocal Ar;Ar+=1;A=u.x[14]
		if A<0 or A>=C(A0)or u.x[23]!=H+A*65536+64:raise S('bad e8 node')
		u.x[28]=u.x[23];u.m16=DA[A]
	def DB(u):u.m16={}
	AH=W(D8,AD,{});AH.x[21]=BJ;AH.x[23]=H+64;AH.x[24]=65536;AH.x[25]=H+64+65536*C(A0);AH.x[26]=4*T[B0];AH.x[27]=4*T[Ac];AH.run(T[B2],k(),{T[CO]:ED,T[Ac]:DB},D9);BK=DA==C1 and Ar==E(1 for A in A0 if A>0)and E(D9.values())+16*Ar<=C(A0)*7.+Ar*38.5+E(A0)*1.251+3. and j(AD[H+A*65536]==u+8*(37*A+5)and AD[u+8*(37*A+5)]==H+A*65536+64 for A in A(C(A0)));EE,DC={H:u,u:H+64,H+65536:u+40,u+40:H+65536+64},{};AU=W(D8,EE,{});AU.x[23]=H+64;AU.x[24]=65536;AU.x[25]=H+64+131072;AU.x[26]=4*T[B0];AU.x[27]=4*T[Ac];AU.run(T[B2],k(),{},DC);DD=(E(DC.values())-3)/2.;C3=T[B0]-T['e8_apply'];DE=(C3+2)/(C3//10*8);DF,o,p=y(x,BY);o=l(o);o.update({A:C(DF)+B for(A,B)in T.items()});DG=q(DF+B_+D7,o);Z=0,1,2040,7,8,63,4095,64,0,9,1024,2041,2039,0,5,17,8183,12,2040;AI,C4={},{};C5=[{}for A in Z];BL=[{}for A in Z];AV=5242880
	for(P,Ap)in c(Z):
		AF=H+P*65536;Aq=AF+64;A1=u+8*(37*P+5);AI[AF]=A1;AI[AF+24]=P;AI[A1]=Aq+8*Ap;AI[AV+8*P]=A1
		for C2 in A(Ap):AG=(1<<48)+Ba.randrange(1,2048);AI[Aq+8*C2]=AG;BL[P][AG]=BL[P].get(AG,0)+BJ&255
	C6=[0]
	def EF(u):
		C6[0]+=1;A=u.x[14]
		if A<0 or A>=C(Z)or u.x[23]!=H+A*65536+64:raise S('e8l')
		u.x[28]=u.x[23];u.m16=C5[A]
	V=W(DG,AI,{});V.x[15]=49152;V.x[19]=H+64+65536*C(Z);V.x[21]=BJ;V.x[22]=AV;V.x[23]=H+64;V.x[24]=65536;V.x[25]=AV+8*(C(Z)&~7);V.x[26]=4*o[B0];V.x[27]=4*o[Ac];V.x[31]=9437184;DH={o[CO]:EF,o[Ac]:DB};V.run(o[BY],k(),DH,C4);C7=C6[0];EG=E(A for A in Z if A>=2040);EH=E(C4.values())+16*C7;EI=j(C5[A]==(BL[A]if B>=2040 else{})for(A,B)in c(Z))and EH<=2.75*C(Z)+98.*C7+1.251*EG+16;C8,DI={},{}
	for P in A(16):A1=u+8*(37*P+5);C8[AV+8*P]=A1;C8[A1]=H+P*65536+64+800
	AJ=W(DG,C8,{});AJ.x[15]=49152;AJ.x[19]=H+64+1048576;AJ.x[22]=AV;AJ.x[23]=H+64;AJ.x[24]=65536;AJ.x[25]=AV+128;AJ.run(o[BY],k(),{},DI);EJ=(E(DI.values())-8)/16.;EK=EI and C7==E(A>=2040 for A in Z)and EJ<=2.75 and j(AI[u+8*(37*A+5)]==H+A*65536+64+(0 if B>=2040 else 8*B)for(A,B)in c(Z));V.x[23]=H+64;V.x[25]=H+64+65536*C(Z);V.run(o[B2],k(),DH,C4);BK=BK and EK and C5==BL and C6[0]==E(A>0 for A in Z);AW=O;DJ=L._E8_G;AX=[[.0]*6 for A in A(6)]
	for A5 in A(6):
		for BM in A(A5,6):DK=DJ[A5][BM]-E(AX[A][A5]*AX[A][BM]for A in A(A5));AX[A5][BM]=A6.sqrt(DK)if A5==BM else DK/AX[A5][A5]
	BN=[];As=[0]*6
	def DL(ix,rm):
		B=ix;D=E(AX[B][A]*As[A]for A in A(B+1,6));C=AX[B][B];F=A6.sqrt(max(.0,rm))/C;G=-D/C
		for H in A(A6.ceil(G-F-1e-09),A6.floor(G+F+1e-09)+1):
			As[B]=H;I=C*H+D;J=rm-I*I
			if J>=-1e-09:
				if B==0:
					if E(As[B]*DJ[B][C]*As[C]for B in A(6)for C in A(6))<=42.25+1e-12:BN.append(BX(As))
				else:DL(B-1,max(.0,J))
	DL(5,(6.5*(1.+1e-09))**2)
	if(4,-1,-1,-1,0,-1)not in BN or C(BN)!=3495:AW=N
	def DM(pp,rt):
		C=pow(3,-1,pp);B=[1]
		for D in A(5):B.append(B[-1]*rt%pp)
		return[E(M.ZK_NUM[D][A]*B[A]for A in A(6))*C%pp for D in A(6)]
	EL=A6.ceil(42.25*AL.G_SC)
	for AY in(107,379,419):
		DN=L.Y(AY);DO=[];DP=[]
		for DQ in DN:
			DR=L._cert_fiber_D(AY,DQ);EM=DM(AY,DQ)
			if DR is G:AW=N;break
			DO.append(L.m_gs_ell_dp(DR,[EL],K=24,G=512)[0]);C9={}
			for C0 in BN:DS=E(C0[A]*EM[A]for A in A(6))%AY;C9[DS]=C9.get(DS,0)+1
			DP.append(max(C9.values()))
		if AY==107 and C({L._eval_poly(M.W_COEFFS,A,AY)for A in DN})<2 or A7(A>B for(A,B)in v(DP,DO)):AW=N
	EN=M.build_exact_int_geom(M.load_data()[L.EL])[0];p,e,p,EO,p,p,p=L.ht_orbit(1,0,0,(1<<44)+1,1<<38,EN);AZ=L.ht_orbit._last_rt;DT=DM(e,AZ);DU=-((M.U_BN254+1)%e*L._eval_poly(M.W_COEFFS,AZ,e)+2)%e;CA=L._sqrt_mod(pow(DU,-1,e),e)if DU else-1;EP=AZ in L.Y(e)and CA>0 and A7(j((E(B[A]*DT[A]for A in A(6))-C*E(B[6+A]*DT[A]for A in A(6)))%e==0 for B in EO)for C in(CA,e-CA))and L._cert_fiber_D(e,AZ)is not G;L.e8_orbit_flush_ir(e,AZ);EQ=[B*100**A for(A,B)in c((4,4,3,300,30000,3000000,300000000))]
	if not EP or(e,AZ)not in L._E8_FL_C or L._E8_R2[0]*200<201*AL.B2 or A7(A<7 for A in L.m_gs_ell_dp(EQ,[100,101],K=24,G=512)):AW=N
	ER=M.desc_apply_ceiling(x);AC=i(AC and BK and AW and DD==7. and C3==2560 and DE<=1.251 and BZ==16 and CS==28 and B3==11 and AM==1280 and CT<=.008 and CU+.004<=1.268 and ER['ok'] and ER['complete']<=DESC.SIEVE_HIT and D4<=D6 and j(A[0]!=Aa for A in CQ));return l(ok=AC,emit9_e2e_ok=Q,emit8_e2e_ok=i(BK),m_gs_ell_exhaustive_ok=i(AW),e8_empty_ops=DD,e8_bulk_ir=I(DE,6),nzcv_final_row_flush_ok=i(Q),emit9_flushes=Ai,emit9_ops=C(B6),emit_direct_flush_ops=BZ,flush_ir_per_rec=I(CT,6),apply_page_ops=B3,apply_body_ops=AM,apply_ir_per_rec=I(CU,6),c_lat_apply_budget=M.C_LAT_APPLY,desc_apply_ceiling=ER,desc_sieve_hit_charged=DESC.SIEVE_HIT,pages_tested=7,recs_tested=D5,executed_ir=D4,charged_ir=I(D6,2))
K={}
def desc_flush_e2e(path,seed=20261127):
	# End-to-end live replay of the shipped descent ring/flush/tail path on the real segments of
	# kernels_v32.s: desc_sieve_hit8 (with its .Ldsc_0..8 mid-group continuation labels) -> on a
	# tbnz x0,#15 marker exit desc_fl_stubs (2-op exit stub + 2-op continuation stub) ->
	# emit_direct_flush (page-header refill mov x7,#4089, lat_sync_apply call, tab re-arm,
	# br x9 resume) -> lat_sync_apply -> apply_page -> apply; at descent end each lane's partial
	# ring is applied as one page event via desc_tail_apply -> lat_sync_apply -> apply_page ->
	# apply. Ring contract under test: 8 tab lanes, one 64-KiB-aligned line each; a hit appends
	# one 8-B record at the lane's old pointer from line+64; the marker fires exactly at the
	# 4,089th record per lane (old pointer = line+32768, the page's last record); every serviced
	# page applies exactly 4,089 records with the page tag; the residual records per lane are
	# applied once at descent end. The replay is run for residual counts FB in {1,2,7,8,14,1031}
	# (1031 = 7 mod 8 is the measured worst case of the apply ladder's sub-8-record 4-Ir/record
	# .Lla_tail remainder). Every executed instruction is tallied per segment and checked exactly
	# against the shipped structure, and in aggregate against the charged decomposition
	# 41/8 per hit + (AM+2)/1024 per record + 63 per full-page event + 76 per tail event.
	x=path
	PD,LD,FD=y(x,'desc_');PE,LE,FE=y(x,'emit_direct');PL,LF,FF=y(x,'lat_')
	KEEP=('desc_sieve_hit8','desc_fl_stubs','desc_tail_apply')
	rev=l()
	for K2,V2 in LD.items():rev.setdefault(V2,[]).append(K2)
	PD2=[];FD2=[];LD2=l()
	for idx2 in A(C(PD)):
		sn2=FD[idx2]
		if sn2 not in KEEP:continue
		if sn2=='desc_fl_stubs'and FD2 and FD2[-1]=='desc_sieve_hit8':PD2.append('ret');FD2.append('desc_sieve_hit8')
		for K2 in rev.get(idx2,[]):LD2[K2]=C(PD2)
		PD2.append(PD[idx2]);FD2.append(sn2)
	if LD2.get('seg_desc_fl_stubs')is G or PD2[LD2['seg_desc_fl_stubs']-2]!='add x5, x5, x27, lsl #3' or PD2[LD2['seg_desc_fl_stubs']-1]!='ret':raise S('desc seg layout changed')
	o1=C(PD2);o2=o1+C(PE)
	lab=l(LD2);lab.update({K2:V2+o1 for K2,V2 in LE.items()});lab.update({K2:V2+o2 for K2,V2 in LF.items()})
	AM=LF['apply_end']-LF['apply'];P2=q(PD2+PE+PL,lab)
	LANES=8;LB=1<<40;TAB=1<<20;REC=2<<20;CNT=1<<48;SP=1<<46;STR=1<<16;TAG=19
	EVT=63.;TLANE=76.
	kstart=lab['seg_desc_sieve_hit8'];ktail=lab['seg_desc_tail_apply']
	runs=l();ok=AM==1280
	for FB in(1,2,7,8,14,1031):
		GROUPS=4089+FB
		b=l();m16=l();expct=l();Rn=random.Random(seed+FB)
		for i2 in A(LANES):
			l2=LB+i2*STR;b[l2]=1
			for off2 in A(8,64,8):b[l2+off2]=0
			b[TAB+24*i2]=l2+64
		b[SP+480]=TAG
		for g2 in A(GROUPS):
			for h2 in A(8):
				ca=CNT+8*((g2*8+h2)&4095);b[REC+320*g2+40*h2]=ca;expct[ca]=(expct.get(ca,0)+TAG)&255
		B_=W(P2,b,m16);J=B_.x
		J[31]=SP;J[1]=8;J[26]=24;J[27]=40;J[24]=80;J[25]=120;J[20]=160;J[21]=200;J[22]=240;J[23]=280
		tally=l()
		for g2 in A(GROUPS):
			J[2]=TAB;J[5]=REC+320*g2;J[30]=0
			B_.run(kstart,k(),{},tally)
		for i2 in A(LANES):
			J[2]=TAB+24*i2;J[3]=LB+i2*STR+8;J[4]=TAG;J[30]=0
			B_.run(ktail,k(),{},tally)
		segops=l()
		for pc,nn in tally.items():
			sn=FD2[pc]if pc<o1 else FE[pc-o1]if pc<o2 else FF[pc-o2]
			segops[sn]=segops.get(sn,0)+nn
		hits=8*GROUPS;fires=segops.get('desc_fl_stubs',0)//4
		ker=segops.get('desc_sieve_hit8',0);em=segops.get('emit_direct_flush',0);ls=segops.get('lat_sync_apply',0)
		ap=segops.get('lat_apply_page',0);aa=segops.get('lat_apply',0);tl=segops.get('desc_tail_apply',0)
		struct=(ker==41*GROUPS-fires+GROUPS and em==13*fires and ls==28*(fires+LANES) and ap==11*(fires+LANES) and tl==6*LANES and segops.get('desc_fl_stubs',0)==4*fires)
		tot=E(tally.values());head=tot-GROUPS<=(41./8.+(AM+2)/(AM//10*8))*hits+EVT*fires+TLANE*LANES+1e-9
		state_ok=(m16==expct and all(b[TAB+24*i2]==LB+i2*STR+64+8*FB for i2 in A(LANES)) and all(b[LB+i2*STR+8]==FB and b[LB+i2*STR+16]==TAG for i2 in A(LANES)))
		tail_fixed=aa-8*5126 if FB<9 else None
		runs[FB]=l(groups=GROUPS,hits=hits,fires=fires,seg_ops=segops,total_ops=tot,total_ops_excl_driver_ret=tot-GROUPS,charged_total=(41./8.+(AM+2)/(AM//10*8))*hits+EVT*fires+TLANE*LANES,struct_exact=struct,headline_within_charged=head,final_counters_exact=state_ok,apply_ops=aa)
		ok=ok and fires==LANES and struct and head and state_ok
	return l(ok=ok,lanes=LANES,page_records=4089,fb_tested=sorted(runs),apply_block_ops=AM,event_overhead_charged=EVT,tail_lane_charged=TLANE,runs=runs,note='driver per-group loop is outside the charged scope exactly as in the base 41/8 accounting; the per-lane tail driver setup is priced inside the 76-Ir tail event (6 seg + 5 driver + 11 apply_page + 28 lat_sync + 26 worst-case apply fixed)')
def cbig_copy_coverage(path):
	# Branch coverage, static dead-register proof and executed==charged op certificate for the
	# pair_inc_bp bulk-copy ladder of kernels_pt.s (the `n64>16` 16-block LD64B/ST64B group loop).
	# Static: the shipped ladder is exactly `lsr xN,x12,#4` / 16 x (ld64b x2; add x17; st64b x2;
	# add x22) / `subs xN,xN,#1; b.ne .Li_c16` / `and x3,x12,#15; adr; sub; br` / 15 blocks + the
	# 3-op final block; N is outside the LD64B group x2..x9, the loop pointers x17/x22 and x12; the
	# only operands referencing N inside pair_inc_bp are the two ladder ops (so the loop cannot
	# clobber its own counter and N's earlier value has no later reader), every LD64B of the flow
	# targets x2, N's last use in pair_inc_init precedes the flow's exit into the column loop, and
	# the ladder has no entry other than the computed `br x11` (its labels are referenced exactly
	# twice each: definition + one branch/adr).
	# Live: the real assembled pair_inc_init/pair_inc_bp flow is driven from .Lp_fast with r fully
	# active rows (n64=ceil(24*r/64)=1..96: the no-loop tail entry for every n64<=16, the group loop
	# for 1..5 groups with every tail residue; smallest and largest r per n64) over 3 bulk-copy
	# columns. Every run must copy exactly n64 blocks per column (exact records, exact 0x5A patch
	# padding, exact arena and directory extents, exact .Li_cbig/.Li_c16/.Li_cfin hit counts, `ret`)
	# and execute exactly the pt-price term 4*n64+(2*q+8 if q else 3) ops per column between
	# .Li_evdone and .Lf_fill (q = group count) - the count is unchanged by the register choice.
	# Mutants: the counter relocated into the LD64B group (x3 = the pairing-track form of this
	# loop; x5) is assembled in memory and must pass every no-loop case (the loop is not entered)
	# and fail every loop case.
	import pt_verify as PV
	src=(Path(path).resolve().parent/'kernels_pt.s').read_text()
	seg=lambda a:src[src.index(a):src.index('//@end',src.index(a))]
	init=seg('//@seg pair_inc_init');bp=seg('//@seg pair_inc_bp')
	blk='ld64b x2,[x17]\nadd x17,x17,#64\nst64b x2,[x22]\nadd x22,x22,#64\n'
	lad=re.compile(r'\.Li_cbig:\nlsr x(\d+),x12,#4\n\.Li_c16:\n\.rept 16\n'+re.escape(blk)+r'\.endr\nsubs x(\d+),x\1,#1\nb\.ne \.Li_c16\nand x3,x12,#15\nadr x4,\.Li_cfin\nsub x4,x4,x3,lsl #4\nbr x4\n\.rept 15\n'+re.escape(blk)+r'\.endr\n\.Li_cfin:\nld64b x2,\[x17\]\nst64b x2,\[x22\]\nadd x22,x22,#64\n\.Lf_fill:\n')
	m=lad.search(bp);N=int(m.group(1))if m else-1;rt=r'(?<![A-Za-z0-9])[xw]%d(?![0-9])'%N
	bprefs=len(re.findall(rt,bp))if m else-1
	static=l(ladder_shape=bool(m),counter_reg=N,same_register_in_both_ops=bool(m)and N==int(m.group(2)),outside_ld64b_group_x2_x9_and_loop_pointers_x17_x22_and_x12=N not in A(2,10)and N not in(17,22,12),counter_operand_refs_in_pair_inc_bp=bprefs,only_the_two_ladder_ops_reference_it=bprefs==3,ld64b_destinations=sorted({int(a)for a in re.findall(r'ld64b x(\d+),',init+bp)}),last_use_in_pair_inc_init_precedes_column_loop=bool(m)and init.rfind('x%d'%N)<init.index('b .Lf_fill'),cbig_label_refs=src.count('.Li_cbig'),c16_label_refs=src.count('.Li_c16'))
	S0=bool(m)and static['same_register_in_both_ops']and static['outside_ld64b_group_x2_x9_and_loop_pointers_x17_x22_and_x12']and bprefs==3 and static['ld64b_destinations']==[2]and static['last_use_in_pair_inc_init_precedes_column_loop']and static['cbig_label_refs']==2 and static['c16_label_refs']==2
	KEEP=(PV.MEM.reg,PV.MEM.pg,PV.R[:]);M64=(1<<64)-1;STOPA=PV.STOPA;ORBA=0x10000;SCR=0x20000000;ROWS=SCR+262144;OUT=SCR+49152;DIRFILL=0x40000000;ARENA=0x8000000000;X21=96*129;COLS=(1,5,9);PAR=(0,)+COLS+(256,);NC=len(COLS)
	P1=lambda i:0xA0000000+7*i;P2=lambda i:0xB0000000+11*i;P3=lambda i:0xC0000000+13*i
	def replay(asm,r):
		n64=(24*r+63)>>6;dummy=r+5;MEM=PV.MEM;MEM.reg=[];MEM.pg={}
		MEM.add(ORBA,ORBA+4096);MEM.add(SCR,SCR+280000);MEM.add(ARENA,ARENA+(1<<24));MEM.add(DIRFILL,DIRFILL+65536);MEM.wr(ORBA+312,8,STOPA)
		for i in A(r):
			u=1000+i
			for k,w in enumerate([(u<<32)&M64,(u<<32)&M64,P1(i)&M64,P2(i)&M64,P3(i)&M64]):MEM.wr(ROWS+40*i+8*k,8,w)
		for off in A(24*r,24*(dummy+2)):MEM.wr(OUT+off,1,0x5A)
		MEM.wr(SCR+245760+2*dummy,2,100);MEM.wr(SCR+16384+4,4,(dummy<<17)&0xffffffff)
		for c in COLS:MEM.wr(SCR+1024+2*c,2,1)
		for k,p in enumerate(PAR):MEM.wr(SCR+2048+2*k,2,p)
		R=PV.R
		for i in A(40):R[i]=0
		R[28]=ORBA;R[30]=STOPA;R[15]=SCR;R[11]=ROWS;R[16]=ROWS+40*r;R[22]=ARENA;R[20]=DIRFILL;R[21]=X21;R[12]=96;R[24]=0xE0E0E0E0E0E0E0E0;R[26]=24;R[27]=40
		hg=l(cbig=0,c16=0,cfin=0,win=[]);tot=lambda:E(asm.hits)
		def hc():hg['cbig']+=1
		def h6():hg['c16']+=1
		def hf():hg['cfin']+=1
		def he():hg['win'].append(-tot())
		def hl():
			if hg['win']and hg['win'][-1]<0:hg['win'][-1]+=tot()
		asm.clear();ret=None;fault=None
		try:ret=asm.run('.Lp_fast',mx=400000,hooks={'.Li_cbig':hc,'.Li_c16':h6,'.Li_cfin':hf,'.Li_evdone':he,'.Lf_fill':hl})
		except Exception as e:ret=None;fault=type(e).__name__
		rd=PV.MEM.rd;cb=lambda j:ARENA+j*n64*64
		exp=[]
		for i in A(r):
			u=1000+i;exp+=[(P1(i)+24*u)&M64,(P2(i)+40*u)&M64,(P3(i)+u+(X21 if i==r-1 else 0))&M64]
		g=(n64-1)>>4;loop=n64>=17;price=4*n64+(2*g+8 if loop else 3);npad=n64*64-24*r
		df=[cb(0)]*(PAR[1]-PAR[0])
		for j in A(1,NC+1):df+=[cb(j)]*(PAR[j+1]-PAR[j])
		ok=l(column0_written_directly=[rd(cb(0)+8*k,8)for k in A(3*r)]==exp,copied_records_exact=all([rd(cb(j)+8*k,8)for k in A(3*r)]==exp for j in A(1,NC+1)),copied_padding_exact=all([rd(cb(j)+24*r+k,1)for k in A(npad)]==[0x5A]*npad for j in A(1,NC+1))if npad else R,exact_arena_extent=R[22]==ARENA+(NC+1)*n64*64,directory_exact=[rd(DIRFILL+8*k,8)for k in A(C(df))]==df and R[20]==DIRFILL+8*C(df),cbig_entries=hg['cbig']==(NC if loop else 0),c16_iterations=hg['c16']==(NC*g if loop else 0),cfin_blocks=hg['cfin']==NC,returns=ret=='ret'and fault is None,executed_ops_equal_pt_price_term=C(hg['win'])==NC and all(w==price for w in hg['win']))
		return l(ok=all(ok.values()),n64=n64,rows=r,groups=g,branch='loop'if loop else'tail',price=price,win=hg['win'],fault=fault,c16=hg['c16'],arena_extent=R[22]-ARENA,fails=[k for k,v in ok.items()if not v])
	try:
		asm={};asm['shipped']=PV.AU(src,ext=(PV.AS,PV.AB))
		for k,reg in(('x3',3),('x5',5)):
			t=bp.replace('lsr x%d,x12,#4\n'%N,'lsr x%d,x12,#4\n'%reg,1).replace('subs x%d,x%d,#1\n'%(N,N),'subs x%d,x%d,#1\n'%(reg,reg),1);assert t!=bp and N!=reg
			asm[k]=PV.AU(src.replace(bp,t,1),ext=(PV.AS,PV.AB))
		n64s=tuple(A(1,34))+(47,48,49,63,64,65,80,81,96);rows=sorted({64*(n-1)//24+1 for n in n64s}|{64*n//24 for n in n64s})
		runs=[replay(asm['shipped'],r)for r in rows];ok=S0 and all(x['ok']for x in runs)
		mut=l()
		for k in('x3','x5'):
			mr=[replay(asm[k],r)for r in rows if(24*r+63)>>6 in(8,16,17,31,32,33,64,96)]
			tl=[x for x in mr if x['branch']=='tail'];lp=[x for x in mr if x['branch']=='loop']
			det=all(x['ok']for x in tl)and lp and all(not x['ok']for x in lp);ok=ok and det
			mut[k]=l(counter_in_ld64b_group=k,passes_every_no_loop_case=all(x['ok']for x in tl),fails_every_loop_case=bool(lp)and all(not x['ok']for x in lp),detected=det,first_loop_case={k:lp[0][k]for k in('n64','rows','c16','fault','arena_extent','fails')}if lp else G)
	finally:PV.MEM.reg,PV.MEM.pg,PV.R[:]=KEEP
	return l(ok=ok,static=static,static_ok=S0,price_term='4*n64+(2*q+8 if q else 3)',columns_per_run=NC,runs=C(runs),no_loop_runs=E(1 for x in runs if x['branch']=='tail'),loop_runs=E(1 for x in runs if x['branch']=='loop'),n64_range=[runs[0]['n64'],runs[-1]['n64']],all_runs_pass=all(x['ok']for x in runs),op_counts_n64_rows_groups_price=[[x['n64'],x['rows'],x['groups'],x['price']]for x in runs],every_column_window_equals_price=all(all(w==x['price']for w in x['win'])and C(x['win'])==NC for x in runs),mutants=mut)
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
					if E==AC:A=(E,A[1],A[2],R(A[3],16))if C(A)>3 else(E,A[1],R(A[2],16))
					K[B]=A;break
			else:A=Aa,B;K[B]=A
		if A[0]in(AB,AA,Z,a,b,A5,A3,'bl'):D.append(A[:-1]+(F[A[-1]],))
		else:D.append(A)
	return D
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
			elif C==Ah:B[A[3]]=B[A[3]]-A[4]&F;D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]]
			elif C==Ag:B[A[2]]=B[A[2]]-A[3]&F;D[B[A[2]]]=B[A[1]]
			elif C=='ld64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid ld64b')
				for H in AD(8):B[A[1]+H]=D[J+8*H]
			elif C=='st64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid st64b')
				for H in AD(8):D[J+8*H]=B[A[1]+H]
			elif C==BF:D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]]
			elif C==r:B[A[1]]=D[B[A[2]]];B[A[2]]=B[A[2]]+A[3]&F
			elif C==s:B[A[1]]=D[B[A[2]]+B[A[3]]&F]
			elif C==u:D[B[A[2]]]=B[A[1]];B[A[2]]=B[A[2]]+A[3]&F
			elif C==BE:B[A[1]]=B[A[2]]+(B[A[3]]<<A[4])&F
			elif C==BD:B[A[1]]=B[A[2]]+B[A[3]]&F
			elif C==p:B[A[1]]=B[A[2]]+(A[3]<<12)&F
			elif C==x:B[A[1]]=B[A[2]]+A[3]&F
			elif C==BC:B[A[1]]=B[A[2]]-(B[A[3]]<<A[4])&F
			elif C==BB:B[A[1]]=B[A[2]]-A[3]&F
			elif C==Af:B[A[1]]=-B[A[2]]&F
			elif C==B9:B[A[1]]=B[A[2]]-B[A[3]]&F
			elif C in(V,Q,'cmp',P):
				T,U=(B[A[2]],B[A[3]])if C==V else(B[A[2]],A[3])if C==Q else(B[A[1]],A[2])if C==P else(B[A[1]],B[A[2]]);K=T-U&F;E.Z,E.C,E.N=K==0,T>=U,i(K>>63)
				if C in(V,Q):B[A[1]]=K
			elif C=='tst':K=B[A[1]]&B[A[2]];E.Z=K==0;E.N=i(K>>63);E.C=N
			elif C=='orr':B[A[1]]=B[A[2]]|B[A[3]]
			elif C==B8:B[A[1]]=B[A[2]]if E.C else B[A[3]]
			elif C==Ac:B[A[1]]=B[A[2]]if E.C and not E.Z else B[A[3]]
			elif C in(AC,AZ):B[A[1]]=B[A[2]]&A[3]
			elif C=='lsr':B[A[1]]=B[A[2]]>>A[3]
			elif C=='ubfx':B[A[1]]=B[A[2]]>>A[3]&(1<<A[4])-1
			elif C==AB:B[A[1]]=4*A[2]
			elif C=='blr':
				if B[A[1]]&3:raise S('misaligned blr')
				B[30]=4*G;G=B[A[1]]>>2
			elif C=='br':
				if B[A[1]]&3:raise S('misaligned br')
				G=B[A[1]]>>2
			elif C==AA:G=A[1]
			elif C==B1:
				if B[30]==0:return
				if B[30]&3:raise S('misaligned ret')
				G=B[30]>>2
			elif C==A5:
				if B[A[1]]==0:G=A[2]
			elif C==Z:
				if not B[A[1]]>>A[2]&1:G=A[3]
			elif C==a:
				if B[A[1]]>>A[2]&1:G=A[3]
			elif C==b:
				c={'eq':E.Z,'ne':not E.Z,'hi':E.C and not E.Z,'lo':not E.C,'ls':not E.C or E.Z,'hs':E.C,'pl':not E.N}[A[1]]
				if c:G=A[2]
			elif C==B7:
				L=B[A[2]]
				if L&1:raise S('unaligned staddh')
				M[L]=M.get(L,0)+(B[A[1]]&65535)&65535
			elif C==B6:L=B[A[2]];M[L]=M.get(L,0)+(B[A[1]]&255)&255
			elif C==B5:B[A[1]]=D[B[31]+A[3]&F];B[A[2]]=D[B[31]+A[3]+8&F]
			elif C==B4:D[B[31]+A[3]&F]=B[A[1]];D[B[31]+A[3]+8&F]=B[A[2]]
			elif C==B3:B[A[1]]=D[B[A[3]]+A[4]];B[A[2]]=D[B[A[3]]+A[4]+8]
			elif C==As:B[A[1]]=D[B[A[2]]+A[3]&F]
			elif C=='ldr':B[A[1]]=D[B[A[2]]]
			elif C==Ar:B[A[1]]=D[B[A[2]]+(B[A[3]]<<3)&F]
			elif C==Aq:B[A[1]]=D[B[31]+A[2]&F]
			elif C==Ap:D[B[31]+A[2]&F]=B[A[1]]
			elif C==AY:D[B[A[2]]+A[3]&F]=B[A[1]]
			elif C==AO:D[B[A[2]]-A[3]&F]=B[A[1]]
			elif C==AN:B[A[1]]=D[B[A[2]]-A[3]&F]
			elif C==AX:D[B[A[1]]+A[2]&F]=0
			elif C=='str':D[B[A[2]]]=B[A[1]]
			elif C==AM:D[B[A[2]]+(B[A[3]]<<3)&F]=B[A[1]]
			elif C=='ldar':B[A[1]]=D[B[A[2]]]
			elif C=='bl':B[30]=4*G;G=A[1]
			elif C==AI:B[31]=B[31]-A[1]&F
			elif C==AG:B[31]=B[31]+A[1]&F
			elif C==_n:B[31]=B[31]-A[3]&F;D[B[31]]=B[A[1]];D[B[31]+8]=B[A[2]]
			elif C==AF:B[A[1]]=D[B[31]];B[A[2]]=D[B[31]+8];B[31]=B[31]+A[3]&F
			elif C==AJ:B[A[1]]=int(E.N)<<31|int(E.Z)<<30|int(E.C)<<29
			elif C==_k:R=B[A[1]];E.N=A2(R>>31&1);E.Z=A2(R>>30&1);E.C=A2(R>>29&1)
			elif C==A3:
				if B[A[1]]!=0:G=A[2]
			elif C==_p:B[A[1]]=B[31]+A[2]&F
			elif C=='ldadd':J=B[A[3]];W=D[J];D[J]=W+B[A[1]]&F;B[A[2]]=W
			elif C==Ao:B[A[1]]=B[A[2]]+(B[A[3]]>>A[4])&F
			elif C==An:B[A[1]]=B[A[2]]-(A[3]<<12)&F
			elif C==Al:B[A[1]]=A[2]&F
			elif C==AW:B[A[1]]=B[A[2]]&F
			elif C=='extr':B[A[1]]=(B[A[2]]<<64|B[A[3]])>>A[4]&F
			elif C=='sbfx':H=B[A[2]]>>A[3]&(1<<A[4])-1;B[A[1]]=H-(1<<A[4])&F if H>>A[4]-1 else H
			elif C=='mul':B[A[1]]=B[A[2]]*B[A[3]]&F
			elif C=='madd':B[A[1]]=B[A[2]]*B[A[3]]+B[A[4]]&F
			elif C=='msub':B[A[1]]=B[A[4]]-B[A[2]]*B[A[3]]&F
			elif C=='udiv':B[A[1]]=B[A[2]]//B[A[3]]if B[A[3]]else 0
			elif C==Ak:B[A[1]]=B[A[2]]<<(B[A[3]]&63)&F
			elif C=='bfi_w':X=(1<<A[4])-1<<A[3];B[A[1]]=(B[A[1]]&~X|B[A[2]]<<A[3]&X)&4294967295
			elif C==Aj:H=B[A[3]]&4294967295;B[A[1]]=D[B[A[2]]+((H-(1<<32)if H>>31 else H)<<3)&F]
			elif C==Ai:B[A[1]]=D[B[A[2]]+((B[A[3]]&4294967295)<<3)&F]
			else:raise S('instruction outside the executed set: '+g(A[1]))
			I=G
def CU(path,seed=20261124,NA=2000,shards=(((7,13),45,8,256),((61,89),94,16,8)),nstreams=3):
	AA='b1_sync_apply';u,a=nstreams,NA;AX,b,AY=BM(path);w=q(AX,b);L={}
	for AB in AY:L[AB]=L.get(AB,0)+1
	x=b[BG]-b[BH];AC=(x+2)/(x//10*8);AD=L[A8]+L[AA]+7+2.62;J=random.Random(seed);D={};AE=[{}for A in A(u)];h=[{}for A in A(u)];AF=1<<48;G=[1+A*a//4 for A in A(4)]+[a+1];AG={B:E(1<<A for A in A(3)if J.random()<1/3)for B in A(1,a+1)};H=l(rows=0,empty_rows=0,entries=0,lines=0,pages=0,switches=0);T,AH,AI,AZ,d=1<<56,1<<54,(1<<53)+(1<<30),1<<53,1<<52;y={};z=0;e=O
	try:
		for(Ab,AJ,Ac,P)in shards:
			m=P*8;n=32*m;o=[]
			for(p,F)in c(Ab):
				Ad={A:J.randrange(F)for A in A(1,a+1)};V={}
				for Q in A(1,a+1):V.setdefault(Ad[Q],[]).append(Q)
				AK=AH;AH+=(F+1)*n+4095&~4095
				for f in A(F+1):
					for AL in A(8):
						T=T+63&~63
						for R in A(4):
							r=AK+f*n+(4*AL+R)*m
							if f==F:D[r]=T;continue
							AM=[A for A in V.get(f,())if G[R]<=A<G[R+1]and not AG[A]&AL];Y=P-1 if R==3 else P;A2=-(-(G[R+1]-G[R])//Y)
							for AN in A(Y):D[r+8*AN]=T+8*bisect_left(AM,G[R]+AN*A2)
							if R==0 and D[r]&63:raise S('unaligned b1 list start')
							for Q in AM:D[T]=AF+Q;T+=8
							if R==3:D[r+8*Y]=T
				Z=[J.randrange(F)for A in A(6)];g=AI;AI+=64
				for(Ae,Af)in c(Z):D[g+8*Ae]=Af
				D[d+32*p+16]=F*n;D[d+32*p+24]=AK;o.append((F,V,Z,g))
			for Ag in A(Ac):
				AO=J.randrange(1,25);A3=[J.randrange(-559,560-AO)]+[J.randrange(-510,511)for A in A(5)];A5=AZ+32*Ag;AP=lambda vs:E((B&65535)<<16*A for(A,B)in c(vs));D[A5]=AP(A3[:4]);D[A5+8]=AP(A3[4:])
				for(p,(F,V,Z,g))in c(o):AQ=W(w,D,{});B=AQ.x;B[1],B[2],B[5],B[6],B[7],B[20],B[30]=A5,g,F,n.bit_length()-1,F*(6<<15),d+32*p,0;AQ.run(b[A9],k(),{},y);H['lines']+=1
				for AR in A(AO):
					if AR==0 and P==256:s,K,t=0,3,P-1
					else:s,K=E(1<<A for A in A(3)if J.random()<1/3),J.randrange(4);t=J.randrange(1,(P-1 if K==3 else P)+1)
					A6=J.randrange(u);AS=4*s*m;Ah=(4*s+K)*m+8*t;z=X(z,AS);AT=W(w,D,AE[A6]);B=AT.x;B[13],B[14],B[20],B[27],B[29],B[30]=AS,Ah,d,d+32*C(o),AJ,0;AT.run(b[A8],k(),{},y);H[U]+=1
					for(F,V,Z,g)in o:
						f=(E(A*B for(A,B)in v(A3,Z))+AR*Z[0])%F;Y=P-1 if K==3 else P;A2=-(-(G[K+1]-G[K])//Y);Ai=G[K]+(t*A2 if t<Y else G[K+1]-G[K]);A7=0
						for Q in V.get(f,()):
							if not AG[Q]&s and Q<Ai and Q<G[K+1]:AU=AF+Q;h[A6][AU]=h[A6].get(AU,0)+AJ&255;A7+=1
						H[A1]+=1;H[A0]+=A7;H[A4]+=A7==0
		e=AE==h
	except(Aw,S,Av):e=N
	AV=E(y.values())+64*H[U];AW=H[A1]*M.C_B1_ROW+H[A0]*M.C_HIT_LO+H['lines']*(L[A9]+1)+64*H[U];e=i(e and AV<=AW and L[A8]==16 and L[AA]==7 and L[A9]+1<=28 and x==2560 and AC<=M.C_HIT_LO and AD<=M.C_B1_ROW and z>=1<<15 and j(A[0]!=Aa for A in w));return l(ok=e,cells=E(C(A)for A in h),stats=H,seg_counts=L,row_static=I(AD,2),c_hit_lo_exact=I(AC,6),switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1=O,exec_ir=AV,charged_ir=I(AW,2))
def verify_nonprim_hnf_witnesses():
	X=M.load_data()['pool_quad']
	if M._OHM_CACHE is G:M.is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	P=M._OHM_CACHE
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
	R=[-1,-1,-1,-1,1,-1];assert[E(R[A]*M.ZK_NUM[A][B]for A in A(6))//3 for B in A(6)]==M.W_COEFFS;S=O;H=[]
	for(Y,I,J)in X['nonprim_witnesses']:
		B=Q(F(I)+F(J));U=D(I,I);Z=D(J,J);a=D(R,U);V=T(Q(F([Z[A]+(M.U_BN254+1)*a[A]+2*U[A]for A in A(6)])));K=V%(B*B)==0;b=V//(B*B)if K else 0;L=0;N=b
		while N>0 and N&1==0:L+=1;N>>=1
		W=B==Y and K and L in(0,3,6);S&=W;H.append(l(N_I=B,divides_Ng_sq=K,v2_NJ=L,ok=W))
	return l(ok=S,n_checked=C(H),witnesses=H)
def CV(path,seed=20261129,NA=2400,primes=(7,61,89,4001),nstreams=3):
	p='b1c_apply_end';r,A6,a,d='real_entries',path,'b1c_row',nstreams;A7,H,A8=y(A6,'b1c_');s=q(A7,H);Q={}
	for t in A8:Q[t]=Q.get(t,0)+1
	e=H[p]-H['b1c_apply'];u=(e+2)/(e//10*8);f=Q[a]+7+2.62;R=random.Random(seed);F={};v=[{}for A in A(d)];g=[{}for A in A(d)];w,J,x,K=1<<48,1<<56,1<<54,1<<52;z={};D=l(rows=0,empty_rows=0,real_entries=0,pad_entries=0,pages=0,switches=0);T=O
	try:
		b=[]
		for(G,B)in c(primes):
			L={}
			for V in A(1,NA+1):L.setdefault(R.randrange(B),[]).append(V)
			h=x;x+=16*B+4095&~4095
			for m in A(B):
				J=J+63&~63;F[h+16*m]=J;X=L.get(m,())
				for V in X:F[J]=w+V;J+=8
				F[h+16*m+8]=J
			F[K+32*G+16]=16*B;F[K+32*G+24]=h;b.append((B,L))
		for _ in A(12):
			A9=R.randrange(5,25);n=[]
			for(G,(B,L))in c(b):Y=R.randrange(B);Z=R.randrange(1,B);F[K+32*G]=16*((Y-Z)%B);F[K+32*G+8]=16*Z;n.append([Y,Z])
			for _ in A(A9):
				o=R.randrange(d);A0=W(s,F,v[o]);P=A0.x;P[20],P[27],P[26],P[28],P[29],P[30]=K,K+32*C(b),4*H['b1c_sync_ret'],4*H[p],19,0;A0.run(H[a],k(),{},z);D[U]+=1
				for(G,(B,L))in c(b):
					Y,Z=n[G];X=L.get(Y,())
					for V in X:A2=w+V;g[o][A2]=g[o].get(A2,0)+19&255
					D[A1]+=1;D[A4]+=C(X)==0;D[r]+=C(X);n[G][0]=(Y+Z)%B
		T=v==g
	except(Aw,S,Av):T=N
	A3=E(z.values())+64*D[U];A5=D[A1]*M.C_B1C_ROW+D[r]*M.C_HIT_LO+64*D[U];T=i(T and D[A4]>0 and Q[a]==16 and e==2560 and u<=M.C_HIT_LO and f<=M.C_B1C_ROW and A3<=A5 and j(A[0]!=Aa for A in s));return l(ok=T,stats=D,b1c_row_ops=Q[a],c_hit_exact=I(u,6),c_b1c_row_avg=I(f,4),c_b1c_row_wc=I(f,4),c_b1c_row_budget=M.C_B1C_ROW,switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1c=O,exec_ir=A3,charged_ir=I(A5,2))
def _ht_load(raw):
	import json,lzma,base64 as X;Q,Y,K=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');F=json.loads(Q);H,G,I,L,O=F['R'],F['G'],F['kw'],F['stw'],F['iuw'];M=C(I);B=0;J=H*M;D=H*G;S=[R.from_bytes(K[B+A:B+A+L],'little')for A in A(0,J*L,L)];B+=J*L;P=[]
	for N in A(M):T=[K[B+A*D:B+A*D+D]for A in A(I[N])];B+=I[N]*D;P.append([E(T[A][B]<<8*(I[N]-1-A)for A in A(I[N]))for B in A(D)])
	U=K[B:B+J*G];B+=J*G;D=J*G;V=[K[B+A*D:B+A*D+D]for A in A(O)];W=[E(V[A][B]<<8*(O-1-A)for A in A(O))+F['iu0']for B in A(D)];return{d:F[d],'runs':[[[F['M'][B],S[C*M+B],[[P[B][C*G+A],U[(B*H+C)*G+A],W[(B*H+C)*G+A]]for A in A(G)]]for B in A(M)]for C in A(H)]}
def verify_ht_pool(lat,extrap_factor=G):
	Z=extrap_factor;H=lat;import json,lzma,base64;a=_ht_load((Path(__file__).resolve().parent/'ht_pool.b85').read_bytes());B,K=a['runs'],a[d];b=H['prod_256orb_run'];s=H['prod_256orb_strata_ht'];t=B[b-1];P=0
	for(u,((L,N,U),(w,x,Q)))in c(v(t,s)):
		if L!=w or C(Q)==C(U)and N!=x or C(Q)>C(U):P+=1;continue
		for((y,z,A0),(A1,A2,A3))in v(U[:C(Q)],Q):
			if K[u]+2*y!=A1 or z!=A2 or T(A0-A3*1e6)>J:P+=1
	D=8*C(B);e=[(B[0][A][0],E(B[A][1]for B in B),[(K[A]+2*C,D,E/1e6)for B in B for(C,D,E)in B[A][2]])for A in A(C(K))];f=V=Y
	for(L,N,R)in e:F=L*(D-J)/(N-J);f+=F*E(B*C/A for(A,B,C)in R)/D;V+=F*E(B/A for(A,B,C)in R)/D
	S=f/V;g=Y
	for(L,N,R)in e:F=L*(D-J)/(N-J);h=[B/A*(C-S)for(A,B,C)in R];W=E(h)/D;A4=E((A-W)**2 for A in h)/(D-1);i=F*F/(D-2.);g+=(F*F+i)*(A4/D)+i*W*W
	X=sqrt(g)/V;O=Z if Z is not G else H['prod_256orb_extrap_factor'];k=H['prod_256orb_gauss_wmean_ht_ir'];m=H['prod_256orb_gauss_se_strat_ir'];n=k+3.*m;A5=O*(S+3.*X);o=S+(O-J)*n+O*3.*X
	def A6(strata,Kd):
		I=strata;A=Kd;K=D=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);K+=B*E(B*C/A for(A,B,C)in C)/A;D+=B*E(B/A for(A,B,C)in C)/A
		L=K/D;M=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);N=[B/A*(C-L)for(A,B,C)in C];H=E(N)/A;M+=(B*B+B*B/(A-2.))*(E((A-H)**2 for A in N)/(A-1)/A)+B*B/(A-2.)*H*H
		return L,sqrt(M)/D
	p=[];q=[]
	for A7 in B:r,A8=A6([(B,C,[(K[A]+2*B,C,D/1e6)for(B,C,D)in D])for(A,(B,C,D))in c(A7)],8);p.append(I(r,3));q.append(I(O*(r+3.*A8),3))
	A9=P==0 and o<=M.C_LAT_LEAF and C(B)==16 and j(C(A)==32 for A in B);return l(ok=A9,runs=C(B),orbits=E(C(B[D][2])for B in B for D in A(C(K))),replay_run=b,replay_errs=P,pooled_R=I(S,4),pooled_SE=I(X,4),extrap_factor=O,live_gauss_wmean=I(k,4),live_gauss_se=I(m,4),live_gauss_ub=I(n,4),pooled_bound_uniform_103=I(A5,4),pooled_bound=I(o,4),c_lat_leaf=M.C_LAT_LEAF,per_run_R=p,per_run_bound_uniform_103=q)
def verify_fb_swap(d):
	import re as M;k=d+'/kernels_v32.s';R=AL.ko(k).read();J=lambda n:M.search(f"//@seg {n}\\n(.*?)//@end",R,M.S).group(1);c,l,e,f,u,w=J(CC),J('emit_fl_s1'),J(AK),J('body_2'),J('body_3'),J('k0_body');T='#416'not in f and'[x17]'not in f and'mov x1, #8'in u and not M.search('\\b[xw]1,',f+w)and'ldr x8'not in c and'ldadd x1, x0, [x2]'in c and'b emit_direct_flush'in l and'bl lat_sync_apply'in e and'wfe'not in R and'ldaxr'not in R;U=lambda s:[A.strip()for A in s.splitlines()if A.strip()and not A.strip().endswith(':')];m=U(c)+['b .Ld']+U(l+e);V,n,_=y(k,'lat_');o=C(m);p=o+C(V);X={AS:4,AP:7,AK:9,BP:22,'.Ld':p};X.update({A:o+B for(A,B)in n.items()});x=q(m+V,X);B={};D,Y,H,K=1<<48,1<<50,1<<54,1<<46;P=H+65536;B[K+480]=19;B[K+488]=0xcafebabe12345678;g={1:{},2:{}};Q={1:{},2:{}}
	for(E,Z,L)in((1,H,D),(2,P,D+8)):
		B[L]=Z+64+32696;B[Z]=L;B[Z+24]=E
		for I in A(4087):r=D+E*10000+I;B[Z+64+8*I]=r;Q[E][r]=19
	for(E,L)in((1,D),(2,D+8)):
		for I in A(3):B[Y+8*I]=D+E*10000+4087+I
		Q[E][D+E*10000+4087]=19;Q[E][D+E*10000+4088]=19
		for I in A(3):
			G=W(x,B,{});G.x[1]=8;G.x[2]=L;G.x[5]=Y+8*I;G.x[26]=8;G.x[27]=8;G.x[31]=K;G.x[30]=305419896
			def z(u):
				if u.x[14]!=E or u.x[28]!=(H if E==1 else P)+8:raise S('bad fb node')
				u.m16=g[u.x[14]]
			def A0(u):u.m16={}
			G.run(0,{p},{X[At]:z,X[BO]+1:A0},{})
			if I==1 and(B[L]!=(H if E==1 else P)+64 or G.x[2]!=L+8 or G.x[30]!=305419896 or G.x[31]!=K):T=N
	if B[D]!=H+72 or B[D+8]!=P+72:T=N
	A1=J(CB);A2=M.search('\\.Lfl_last:\\n(.*?b emit_direct_flush)',R,M.S).group(1);s=U(A1)+[AT,AR]+U(A2+e);t=C(s);a=t+C(V);h=a+1;b={AQ:4,_c:6,AK:8,BP:21,AU:a,AV:h};b.update({A:t+B for(A,B)in n.items()});A3=q(s+V,b)
	for(j,A4)in((O,h),(N,a)):
		B[D]=H+64+32704;B[Y]=D+14088;v={};F=W(A3,B,{});F.x[1]=8;F.x[2]=D;F.x[5]=Y;F.x[31]=K;F.x[30]=305419896;F.N=j;F.Z=N;F.C=not j
		def A5(u):u.m16=v
		def A6(u):u.m16={}
		A7=F.run(0,{a,h},{b[At]:A5,b[BO]+1:A6},{})
		if A7!=A4 or F.N!=j or B[D]!=H+64 or F.x[30]!=305419896 or F.x[31]!=K or B[K+488]!=0xcafebabe12345678 or v.get(D+14088)!=19:T=N
	return i(T and g[1]==Q[1]and g[2]==Q[2]and B[H+64]==D+14089 and B[P+64]==D+24089)