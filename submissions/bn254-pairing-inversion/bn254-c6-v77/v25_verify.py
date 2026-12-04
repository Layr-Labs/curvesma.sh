_r='emit9_last'
_q='emit9_step1'
_p='add_sp'
_o='ldp_sp_post'
_n='stp_sp_pre'
_m='add_sp_sp'
_l='sub_sp'
_k='msr_nzcv'
_j='mrs_nzcv'
_i='str_lsl3'
_h='ldur_neg'
_g='str_neg'
_f='.Lfl_s1'
_e='.Lcont_last'
_d='b .Ltop_2'
_c='.Lfl_last'
_b='.Lcont_s1'
_a='b.pl .Lk0_top'
_Z='.Lk0_top'
_Y='.Ltop_2'
_X='.Lla_ret'
_W='.Ledf_dummy'
_V='cbnz'
_U='apply_page'
_T='emit_direct_flush'
_S='switches'
_R='b1_apply_end'
_Q='mov_reg'
_P='str_xzr_off'
_O='str_off'
_N='and_dec'
_M='csel_hi'
_L='sub_xzr'
_K='str_pre'
_J='stp_pre'
_I='empty_rows'
_H='b1_apply'
_G='cbz'
_F='term_pages'
_E='mid_flushes'
_D='subs_imm'
_C='min_page'
_B='rows'
_A='b1_page'
Ap=_S
Ao='max_page'
An=_A
Am='b1_term'
AZ='b1_switch'
AY='b1_row'
BT='.Lchunk_loop'
BS='.Lfl_g_'
BR='.rept '
BQ=_U
BP='wheel_disp4'
BO='wheel_skip2_stub'
BN='emit8_step1:'
BM='emit9_step1:'
BL='.Lchain_entry'
BK='.Lchord_split'
BJ='//@end'
BI='//@seg'
AX='ldr_uxtw3'
AW='ldr_sxtw3'
AV='lsl_reg'
AU='mov_imm'
AT='sub_imm12'
AS='add_lsr'
AR='str_sp_off'
AQ='ldr_sp_off'
AP='ldr_lsl3'
AO='ldr_off'
AN='ldp_off'
AM='stp_sp_off'
AL='ldp_sp_off'
AB='staddb'
AA='staddh'
A9='csel_hs'
A8='sub_reg'
A7='sub_imm'
A6='sub_lsl'
A5='add_reg'
A3='add_lsl'
u='str_post'
s='ldr_reg'
r='ldr_post'
q='stp'
m='stp_post'
f='ldp'
e='ldp_post'
BE='kernels_v32.s'
d='L'
A2=_F
A1='b1_line'
A0='entries'
z='pages'
y=_C
Al=_Y
Ak=_Z
Aj=_a
Ai='wheel_skip1_stub'
Ah='.Lcont_s3'
Ag='.Lcont_s2'
Af=_b
Ae=_c
b='bcc'
a='tbnz'
Z='tbz'
W='b'
U='adr'
Q='and_imm'
P='cmp_imm'
x='add_imm'
T=abs
Ad=IndexError
Ac=KeyError
Aa=sorted
AK='other'
AJ=_d
AI=_e
AH='.Lfl_s3'
AG='.Lfl_s2'
AE=_f
AD='ret'
O='subs_reg'
p='add_imm12'
AF=float
A4='.Lmask0'
t='ok'
w=':'
v=zip
o=tuple
n=pow
l=dict
k=all
j=set
i=bool
h=list
g=str
Y=.0
X=max
c=enumerate
V=True
S=ValueError
R=int
N=False
J=1.
I=round
G=None
E=sum
C=len
A=range
from builtins import eval as C9
import stor_bound as Ab,math,random,re
from bisect import bisect_left
from pathlib import Path
from math import log,log2,sqrt,ceil,exp
import model_bn254_v6 as M,v20_lat_b2 as L,descent_bn254_v6 as DESC
F=(1<<64)-1
def verify_v25_upgrades(seed=20261122):
	AG=seed;O=random.Random(AG);CT=M.load_data()['t4_geom'];BI,S,S,U,BJ,CU=M.build_exact_int_geom(CT)
	def BK(K):
		B,E=M.QA_MAX,M.QB_MAX;F=lambda t:20*t**3-45*t**4+36*t**5-10*t**6;N=.05*(F(B)+F(E)-J);O=X(Y,J-B);G=O**3*B**3;P=J-E;H=M.B_A_SHELLS*K;C=J/H
		for D in A(1,H+1):
			I=X(P,B*((D-1)*C)**(J/3.));L=min(B,B*(D*C)**(J/3.))
			if L>I:G+=D*C*B**3*((J-I)**3-(J-L)**3)
		return G/N
	BL=BK(64);Ac=BK(M.K_B1_PREF-1);CV=BL<=1.031 and(Ac<=M.B1_PREF_COV if M.S_B1A_SEC>=1. else Ac<=1.008 and M.B1_PREF_COV>=1.)
	for S in A(5):O.sample(A(1,1024),320);[O.randrange(0,32768)for A in A(1024)]
	u=CQ(g(Path(__file__).resolve().parent/BE),seed=AG+2);Ad=b1c_e2e(g(Path(__file__).resolve().parent/BE),seed=AG+4);BM=lat_apply_e2e(g(Path(__file__).resolve().parent/BE),seed=AG+3);CW=0 if u[t]and Ad[t]and BM[t]else 1;BN=u['c_hit_lo_exact'];CX=BN<=M.C_HIT_LO and u['row_static']+u['switch_allow']<=M.C_B1_ROW and Ad['c_b1c_row_wc']<=M.C_B1C_ROW;AH=0;Ae=0;Af=0
	for Ag in(42,46,48):
		D=(1<<Ag)+1
		while V:
			if D&7 in(1,3)and M._isp(D):
				Ah=L._find_root_h(D)
				if Ah is not G:
					CY=L._eval_poly(M.W_COEFFS,Ah,D);BO=-((M.U_BN254+1)%D*CY+2)%D
					if BO!=0:
						BP=L._sqrt_mod(n(BO,-1,D),D)
						if BP>0:break
			D+=2
		CZ=n(3,-1,D);Ai=[1]
		for S in A(5):Ai.append(Ai[-1]*Ah%D)
		Ca=[E(M.ZK_NUM[B][A]*Ai[A]for A in A(6))*CZ%D for B in A(6)];Cb=-n(BP,-1,D)%D;AI=[A*Cb%D for A in Ca];T=AI[0];m=[];BQ=[]
		for DN in A(32):Cc=[O.randint(-300,300)for A in A(5)];Cd=O.randint(-200,150);v=[[Cd+A]+Cc for A in A(32)];BQ.append(v);m.extend(v)
		Ce=lambda v:math.sumprod(L._mv6(BI,v),v);BR=Aa(A(C(m)),key=lambda idx:(Ce(m[idx]),m[idx]));BS=[0]*C(m)
		for(Z,Aj)in c(BR):BS[Aj]=Z
		BT=[-1]*C(m);BU=0
		for v in BQ:
			Cf=v[0];AJ=E(Cf[A]*AI[A]for A in A(6))%D
			for W in v:
				Z=BS[BU];BU+=1;BT[Z]=AJ;w=E(W[A]*AI[A]for A in A(6))%D
				if AJ!=w:AH+=1
				Ae+=1;p=AJ+T;AJ=p-D if p>=D else p
		for(Z,Aj)in c(BR):
			W=m[Aj];w=E(W[A]*AI[A]for A in A(6))%D
			if BT[Z]!=w:Af+=1
	Cg=546.1*sqrt(M.QA_MAX)*sqrt(196608./753729.);AK=20000;Ch=E(5.*((A+.5)/AK)**4*sqrt(J-((A+.5)/AK)**2)for A in A(AK))/AK;BV=2.*Cg*Ch;BW=J+2.*E(((A/AF(M.B_A_SHELLS))**(J/3.))**2.5 for A in A(1,M.B_A_SHELLS));BX=BV/BW
	if not BX>=34.:AH+=1
	BY=U[3]==[0,0,0,0,-1,0]and U[4]==[0,0,0,0,0,-1]and U[5]==[0,0,0,1,0,0];x=0;Ak=0
	for S in A(450):
		q=[O.randint(-300,300)for A in A(6)];y=[O.randint(-400,400)for A in A(6)];W=q+y;Al=[];Am,An=q[:],y[:]
		for S in A(3):
			for Ci in(1,-1):
				for Cj in(1,-1):Al.append([Ci*A for A in Am]+[Cj*A for A in An])
			Am=L._mv6(U,Am);An=L._mv6(U,An)
		Ck=q[3]-q[4]+q[5];Ao=L._mv6(U,q)
		if Ao[3]-Ao[4]+Ao[5]!=Ck:x+=1
		T=L._cone_of(W)
		if T>=0:
			BZ,Ba=L._canon_cone_ref(o(W[:6]),o(W[6:]),U,BJ);Cl=h(BZ)+h(Ba);Bb=[A for A in Al if A[3]-A[4]+A[5]>0 and A[3]>-A[4]and A[3]>A[5]and A[6]>0]
			if C(Bb)!=1 or Bb[0]!=Cl:x+=1
			for z in Al:
				Cm,Cn=L._canon_cone_ref(o(z[:6]),o(z[6:]),U,BJ)
				if(Cm,Cn)!=(BZ,Ba):x+=1
			Ak+=1
	Ap=R(I(1764*572.**2*CU));Co=1<<38;AL=Y;Aq=0;Ar=1<<64
	for Ag in(47,52,56,61):
		H=(1<<Ag)+1
		while V:
			if H&7 in(1,3)and M._isp(H):
				As=L._find_root_h(H)
				if As is not G:
					Cp=L._eval_poly(M.W_COEFFS,As,H);Bc=-((M.U_BN254+1)%H*Cp+2)%H
					if Bc!=0:
						Bd=L._sqrt_mod(n(Bc,-1,H),H)
						if Bd>0:break
			H+=2
		Cq=n(3,-1,H);At=[1]
		for S in A(5):At.append(At[-1]*As%H)
		Be=[E(M.ZK_NUM[B][A]*At[A]for A in A(6))*Cq%H for B in A(6)];Bf=Be+[-Bd*A%H for A in Be];Cr=n(Bf[0],-1,H);Bg=[[H if A==0 else 0 for A in A(12)]]
		for Bh in A(1,12):
			Au=-Bf[Bh]*Cr%H
			if Au>H//2:Au-=H
			Bg.append([Au if A==0 else 1 if A==Bh else 0 for A in A(12)])
		S,a,S=DESC.bareiss_lll_12d(Bg,BI,1764,1000,N,9,10,(99,100),V);Cs=((a[0]*Ap<<38)+a[1]-1)//a[1];Bi=(a[2]<<38)//(a[1]*Ap);Ar=min(Ar,Bi);AM=[0]*12
		for A0 in A(11,-1,-1):Ct=math.isqrt((a[A0]*Ap+a[A0+1]-1)//a[A0+1])+1;AM[A0]=Ct+E((AM[A]+1)//2 for A in A(A0+1,12))
		Cu=E(AM[A]for A in A(2,12))+1;Av=2*AM[1]+2;Cv=(2*Av*Cu*Bi>>32)+2;Cw=Co+Cv+Av*Av;Bj=(Cw*Cs>>64)+1
		if Bj>=1<<40:Aq+=1
		AL=X(AL,log2(Bj))
	r=0;Cx=1<<40;Bk=0
	for Cy in(0,1,17,(1<<34)-1):
		AN=Cx+(Cy<<15)+8;Aw=AN+56
		for Cz in A(1,4100):
			AO=Aw;Aw+=8
			if not(AN+56<=AO and AO+8<=AN+16384):r+=1
			Bl=AO>>14&1;C_=Cz%2041==0
			if i(Bl)!=C_:r+=1
			if Bl:
				Bm=AO-16384+8
				if Bm!=AN:r+=1
				Aw=Bm+56;Bk+=1
	if Bk!=8:r+=1
	AP=0
	for Ax in(8,16):
		for AQ in(35,42,48,50):
			D0=1<<AQ;AR=4000;Ay=AR<<17|15;Bn=Aa((O.randint(1,5000),O.randrange(Ax))for A in A(200));D1=[A<<17|B for(A,B)in Bn]
			for Az in(1,-1):
				A_={};B0={};Bo=1<<55 if Az>0 else(1<<55)+(Ax-1)*D0
				for B1 in D1:
					if B1>Ay:break
					A1=B1&15;D2=Bo+(A1<<AQ)if Az>0 else Bo-(A1<<AQ);A2=D2+(B1>>16);A_[A2]=A_.get(A2,0)+720&65535
				for(Z,A1)in Bn:
					if Z>AR:break
					D3=A1 if Az>0 else Ax-1-A1;A2=(1<<55)+(D3<<AQ)+(Z<<1);B0[A2]=B0.get(A2,0)+720&65535
				if A_!=B0:AP+=1
			if AR<<17|15>Ay or AR+1<<17|0<=Ay:AP+=1
	B2=0
	for Bp in(-64,-63,-1,0,1,63,64,559):
		Bq=Bp>>6
		for Br in(8,16,32,64):
			Bs=R(I(log2(Br)));Bt=Bp>>Bs<<Bs;D4=Bt+Br-1
			if Bt>>6!=Bq or D4>>6!=Bq:B2+=1
	import fd_bounds as D5;AS=D5.main();import exact_levels as D6;Bu=D6.main();B3=AS['eps_or_bound'];A3=0
	if not B3<=M.SC_GUARD_DELTA:A3+=1
	import stor_bound as AT;A4=AT.main()
	if not(A4[t]and AS[t]and B3<=AF(AT.EPS_OR_MAX)and AF(AT.EPS_OR_MAX)<=AF(AT.DELTA)and AS['exact_per_orbit_ir_log2']<=log2(M.C_LAT_EXC)and Bu[t]):A3+=1
	Bv=i(A4['sink_ok']);Bw=Bx=Y;By=551.94
	for D7 in A(120):
		Bz=((D7+.5)/12e1)**.4;B_=sqrt(J-Bz)*By
		for D8 in A(8):
			B4=8.*(D8+.5)/8.;C0={}
			for y in A(ceil(B4-B_),R(B4+B_)+1):W=X(Y,J-Bz-((y-B4)/By)**2)**3;C0.setdefault(y>>3,[]).append(W)
			for C1 in C0.values():Bw+=8.*X(C1);Bx+=E(C1)
	C2=Bw/Bx
	if not C2<=1.05:A3+=1
	B5=0;B6=256;D9=[32768-O.randint(2000,8000)for A in A(B6)];b=[D9[:]for A in A(8)];C3=j()
	for P in A(8):
		for AU in A(B6):
			if O.random()<.03:b[P][AU]=b[P][AU]+9000&65535
			if b[P][AU]&32768:C3.add((P,AU))
	C4=j()
	for T in A(0,B6,4):
		C5=0
		for P in A(8):DA=b[P][T]|b[P][T+1]<<16|b[P][T+2]<<32|b[P][T+3]<<48;C5|=DA
		if C5&0x8000800080008000:
			for P in A(8):
				for C6 in A(4):
					if b[P][T+C6]&32768:C4.add((P,T+C6))
	if C4!=C3:B5+=1
	from fractions import Fraction as A5;DB=[A5(A)for A in M.H_COEFFS];B7=[[A5(A,3)for A in A]for A in M.ZK_NUM];B=L.PHI_F3
	def DC(a,b):
		B=[A5(0)]*(C(a)+C(b)-1)
		for(F,G)in c(a):
			for(H,I)in c(b):B[F+H]+=G*I
		while C(B)>6:
			D=B.pop()
			if D:
				J=C(B)-6
				for E in A(6):B[J+E]-=D*DB[E]
		return B+[A5(0)]*(6-C(B))
	K=[B7[B][:]+[A5(1 if B==A else 0)for A in A(6)]for B in A(6)]
	for Q in A(6):
		C7=next(A for A in A(Q,6)if K[A][Q]!=0);K[Q],K[C7]=K[C7],K[Q];DD=K[Q][Q];K[Q]=[A/DD for A in K[Q]]
		for A6 in A(6):
			if A6!=Q and K[A6][Q]:DE=K[A6][Q];K[A6]=[K[A6][A]-DE*K[Q][A]for A in A(12)]
	DF=[A[6:]for A in K];AV=0
	for d in A(6):
		for e in A(6):
			DG=DC(B7[d],B7[e]);C8=[E(DG[A]*DF[A][B]for A in A(6))for B in A(6)]
			if any(A.denominator!=1 for A in C8):AV+=1
			else:
				DH=[A.numerator for A in C8]
				for B8 in A(3):
					if E(B[B8][A]*DH[A]for A in A(6))%3!=B[B8][d]*B[B8][e]%3:AV+=1
	C9=(B[0][0]*(B[1][1]*B[2][2]-B[1][2]*B[2][1])-B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0])+B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]))%3;DI=C9!=0 and k(B[A][0]==1 for A in A(3));B9=[B.index(o(E(B[C][A]*U[A][D]for A in A(6))%3 for D in A(6)))for C in A(3)];DJ=Aa(B9)==[0,1,2]and B9!=[0,1,2];CA=E(1 for B in A(729)if any(B//3**A%3==0 and B//3**(3+A)%3==0 for A in A(3)));CB=E(1<<3-E(1 for A in A(3)if B//3**A%3==0)for B in A(27));BA=0;CC=0
	for S in A(250):
		BB=[O.randint(-40,40)for A in A(6)];BC=[O.randint(-40,40)for A in A(6)]
		if not any(BB)or not any(BC):continue
		if L._bad_f3(BB+BC):
			CC+=1
			if M.is_ideal_primitive_oh(BB,BC):BA+=1
	BD=0;AW=[G]*448
	for A7 in A(1,7):
		for A8 in A(1,61):
			BF=A7<<6|A8;f=[A for A in A(A8)if not A7>>A%3&1]
			if not f:AW[BF]='NONE',0,0
			elif C(f)==1:AW[BF]='TAIL1',f[0],1
			else:CD=[f[A+1]-f[A]for A in A(C(f)-1)];A9='C3'if k(A==3 for A in CD)else'C12'if CD[-1]==1 else'C21';AW[BF]=A9,f[0],C(f)
	AX=[(0,2880),(3840,3864)]+[(8192*A,8192*A+5554)for A in A(1,12)]+[(131072,139264)];AX.sort();CE=E(1 for A in A(C(AX)-1)if AX[A][1]>AX[A+1][0])
	for A7 in A(1,7):
		for CF in h(A(0,64))+[120,121,125]:
			AY=[];CG,CH,AA=1000,2000,CF
			while AA>0:
				A8=60 if AA>60 else AA;A9,CI,e=AW[A7<<6|A8]
				if e>0:
					AB,AC=CG+CI*7,CH+CI*13
					if A9=='TAIL1':AY.append((AB,AC))
					elif A9=='C3':
						for d in A(e):
							AY.append((AB,AC))
							if d+1<e:AB+=21;AC+=39
					else:
						BG=1 if A9=='C12'else 2;AD=[]
						for S in A(e-1):AD.append(BG);BG=3-BG
						AD.reverse()
						for d in A(e):
							AY.append((AB,AC))
							if d<C(AD):AB+=AD[d]*7;AC+=AD[d]*13
				AA-=A8
				if AA>0:CG+=420;CH+=780
			w=[(1000+A*7,2000+A*13)for A in A(CF)if not A7>>A%3&1]
			if AY!=w:BD+=1
	AE=0
	for CJ in(-3145728,-100000,-17,-1,0,1,2,3,17,100000,3145728):
		z=CJ+(768<<12)&4294967295;DK=z*1431655766>>32;DL=z-3*DK
		if DL!=CJ%3:AE+=1
	for CK in(0,1,2,50,400):
		AZ=2369;s=CK<<12|AZ;CL=0
		while V:
			if s&4095!=AZ:AE+=1
			p=2048+((AZ-2048)*5+7)%729;s=s&~4095|p;s=s-4096&F;AZ=p;CL+=1
			if s>>63&1:break
		if CL!=CK+1:AE+=1
	Ab=0;BH=ceil(2.**A4['score_node_log2']/2.**38);CM=R(2.**A4['Ea_plus_log2'])+1
	if not(BH<1<<26 and(BH-1<<38)+CM+1<1<<64):Ab+=1
	for CN in(0,1,(1<<34)-1,(1<<35)-1):
		for CO in(0,1,BH-1):
			for CP in(1,CM):
				CR=CN<<29|CO
				if CR>>26!=8*CN or CP+(CR<<38&F)&F!=(CO<<38)+CP:Ab+=1
	CS=AV==0 and DI and DJ and CA==217 and CB==125 and BA==0 and CC>=40 and BD==0 and CE==0 and AE==0 and Ab==0;DM=CS and CV and CX and CW==0 and AH==0 and Af==0 and Ae==3072 and BY and x==0 and Ak>=300 and Aq==0 and AL<25. and r==0 and AP==0 and B2==0 and A3==0 and Bv and B5==0;return l(ok=DM,b1_cov_k64_exact=I(BL,5),b1_cov_k256_exact=I(Ac,5),b1_pref_cov_budget=M.B1_PREF_COV,b1_c_hit_lo_exact=I(BN,6),b1_c_hit_lo_budget=M.C_HIT_LO,b1_c_b1_row_budget=M.C_B1_ROW,b1_e2e=u,b1c_e2e=Ad,lat_apply_e2e=BM,a0_chord_kta_tested=Ae,a0_chord_kta_errs=AH,a0_chord_ai_order_errs=Af,a0_chord_mean_points=I(BV,2),a0_chord_mean_pieces=I(BW,4),a0_chord_piece_mean_points=I(BX,2),cone3_s35_alg_ok=BY,cone3_bijection_tested=Ak,cone3_bijection_errs=x,fd_rem0_max_r2_bits=I(AL,2),fd_rem0_u40_errs=Aq,tbnz14_single_slot_errs=r,sh17_x4_var_ks_errs=AP,b0_floor_div_nest_errs=B2,over_radius_eps_bound=I(B3,7),fd_bounds=AS,exact_levels=Bu,scan_group_overhead=I(C2,4),stor_bound=A4,fd_A1_min_log2=I(log2(Ar),2),row_capacity_guard_errs=A3,dummy_sink_blocks_c0=1<<15,dummy_sink_disjoint_ok=Bv,init_scan8_readonly_errs=B5,v28_wheel_ok=CS,v28_wheel_hom_errs=AV,v28_wheel_det3_f3=C9,v28_wheel_sigma_perm=B9,v28_wheel_bad_729=CA,v28_wheel_rep_27=CB,v28_wheel_false_discards=BA,v28_wheel_wtab_errs=BD,v28_sp_alias_errs=CE,v28_wheel_x23_barrett_errs=AE,v28_emit10_errs=Ab)
D=re.compile
B='x(\\d+)'
H='#(\\d+)'
Aq=[(e,D(rf"ldp {B}, {B}, \[{B}\], {H}$")),(f,D(rf"ldp {B}, {B}, \[{B}\]$")),(m,D(rf"stp {B}, {B}, \[{B}\], {H}$")),(_J,D(rf"stp {B}, {B}, \[{B}, #-(\d+)\]!$")),(_K,D(rf"str {B}, \[{B}, #-(\d+)\]!$")),('ld64b',D(rf"ld64b {B}, \[{B}\]$")),('st64b',D(rf"st64b {B}, \[{B}\]$")),(q,D(rf"stp {B}, {B}, \[{B}\]$")),(r,D(rf"ldr {B}, \[{B}\], {H}$")),(s,D(rf"ldr {B}, \[{B}, {B}\]$")),(u,D(rf"str {B}, \[{B}\], {H}$")),(A3,D(f"add {B}, {B}, {B}, lsl {H}$")),(A5,D(f"add {B}, {B}, {B}$")),(p,D(f"add {B}, {B}, {H}, lsl #12$")),(x,D(f"add {B}, {B}, {H}$")),(A6,D(f"sub {B}, {B}, {B}, lsl {H}$")),(A7,D(f"sub {B}, {B}, {H}$")),(_L,D(f"sub {B}, xzr, {B}$")),(A8,D(f"sub {B}, {B}, {B}$")),(O,D(f"subs {B}, {B}, {B}$")),(_D,D(f"subs {B}, {B}, {H}$")),(P,D(f"cmp {B}, {H}$")),('cmp',D(f"cmp {B}, {B}$")),('tst',D(f"tst {B}, {B}$")),('orr',D(f"orr {B}, {B}, {B}$")),(A9,D(f"csel {B}, {B}, {B}, hs$")),(_M,D(f"csel {B}, {B}, {B}, hi$")),(Q,D(f"and {B}, {B}, #0x([0-9a-f]+)$")),(_N,D(f"and {B}, {B}, {H}$")),('lsr',D(f"lsr {B}, {B}, {H}$")),('ubfx',D(f"ubfx {B}, {B}, {H}, {H}$")),(U,D(f"adr {B}, ([.\\w]+)$")),('blr',D(f"blr {B}$")),('br',D(f"br {B}$")),(W,D('b ([.\\w]+)$')),(AD,D('ret(?: x\\d+)?$')),(_G,D(f"cbz {B}, ([.\\w]+)$")),(Z,D(f"tbz {B}, {H}, ([.\\w]+)$")),(a,D(f"tbnz {B}, {H}, ([.\\w]+)$")),(b,D('b\\.(eq|ne|hi|lo|ls|hs|pl) ([.\\w]+)$')),(AA,D(rf"staddh w(\d+), \[{B}\]$")),(AB,D(rf"staddb w(\d+), \[{B}\]$")),(AL,D(rf"ldp {B}, {B}, \[sp, {H}\]$")),(AM,D(rf"stp {B}, {B}, \[sp, {H}\]$")),(AN,D(rf"ldp {B}, {B}, \[{B}, {H}\]$")),(AO,D(rf"ldr {B}, \[{B}, {H}\]$")),('ldr',D(rf"ldr {B}, \[{B}\]$")),(AP,D(rf"ldr {B}, \[{B}, {B}, lsl #3\]$")),(AQ,D(rf"ldr {B}, \[sp, {H}\]$")),(AR,D(rf"str {B}, \[sp, {H}\]$")),(_O,D(rf"str {B}, \[{B}, {H}\]$")),(_g,D(rf"str {B}, \[{B}, #-(\d+)\]$")),(_h,D(rf"ldur {B}, \[{B}, #-(\d+)\]$")),(_P,D(rf"str xzr, \[{B}, {H}\]$")),('str',D(rf"str {B}, \[{B}\]$")),(_i,D(rf"str {B}, \[{B}, {B}, lsl #3\]$")),('ldar',D(rf"ldar {B}, \[{B}\]$")),('bl',D('^bl ([.\\w]+)$')),(_j,D(f"^mrs {B}, nzcv$")),(_k,D(f"^msr nzcv, {B}$")),(_l,D(f"sub sp, sp, {H}$")),(_m,D(f"add sp, sp, {H}$")),(_n,D(rf"stp {B}, {B}, \[sp, #-(\d+)\]!$")),(_o,D(rf"ldp {B}, {B}, \[sp\], {H}$")),(_V,D(f"cbnz {B}, ([.\\w]+)$")),(_p,D(f"add {B}, sp, {H}$")),('ldadd',D(rf"ldadd {B}, {B}, \[{B}\]$")),(AS,D(f"add {B}, {B}, {B}, lsr {H}$")),(AT,D(f"sub {B}, {B}, {H}, lsl #12$")),(AU,D(f"mov {B}, {H}$")),(_Q,D(f"mov {B}, {B}$")),('extr',D(f"extr {B}, {B}, {B}, {H}$")),('sbfx',D(f"sbfx {B}, {B}, {H}, {H}$")),('mul',D(f"mul {B}, {B}, {B}$")),('madd',D(f"madd {B}, {B}, {B}, {B}$")),('msub',D(f"msub {B}, {B}, {B}, {B}$")),('udiv',D(f"udiv {B}, {B}, {B}$")),(AV,D(f"lsl {B}, {B}, {B}$")),('bfi_w',D('bfi w(\\d+), w(\\d+), #(\\d+), #(\\d+)$')),(AW,D(rf"ldr {B}, \[{B}, w(\d+), sxtw #3\]$")),(AX,D(rf"ldr {B}, \[{B}, w(\d+), uxtw #3\]$"))]
def AC(path,prefix):
	D,J,F,B,E,H=[],{},[],G,G,[]
	for K in Ab.ko(path):
		I=K.strip()
		if I.startswith(BI):B=I.split()[1];continue
		if I.startswith(BJ):B=G;continue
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
def As(path):return AC(path,'b1_')
def lat_apply_e2e(path,seed=20261125):
	DL='e8_sync_apply';CE='emit8_lazy_flush';Ba='e8_apply_end';BZ='emit8_epoch_flush';B1='e8_sync_ret';t=path;CF,Am,DM=AC(t,'lat_');CG=_b1_decode(CF,Am);CH=L.count_kernel_segments(t);Bb=CH.get(_T,-1);B2=E(1 for A in DM if A=='lat_apply_page');AN=Am['apply_end']-Am['apply'];CI=CH.get('lat_sync_apply',-1);CJ=(Bb-3+2)/4089.;CK=(AN+2)/(AN//10*8)+(B2+8+CI)/4089.;Bc=random.Random(seed);DN,EH,o=AC(t,'emit');EI=[A for A in DN];z,Z,An,p,Bd={},{},G,G,G;q={AE:[],AG:[],AH:[],Ae:[]};B3=G
	for CL in Ab.ko(t):
		Be=CL.strip()
		if Be.startswith(BI):An=Be.split()[1];continue
		if Be.startswith(BJ):An=G;continue
		D=CL.split('//',1)[0].strip()
		if not D or D.startswith('.')and not D.endswith(w):continue
		if D.endswith(w):
			if p is not G and p!=A4:Z.setdefault(p,[]).append(D)
			if p!=A4:p=D[:-1]if D[:-1]in(BK,Af,Ag,Ah,AI,BL,A4)else G
			B3=D[:-1]if D[:-1]in q else G
			if D in(BM,BN)and Bd in(Ai,BO):Z[Bd]=D
			continue
		if p is not G:
			Z.setdefault(p,[]).append(D)
			if p not in(AI,BL,A4)or C(Z[p])>=2:p=G
		if An:z.setdefault(An,[]).append(D);Bd=An
		if B3:
			q[B3].append(D)
			if D.startswith('b '):B3=G
	B4=Z.get(A4,[]);DO=Z.get(BK)==['wheel_disp4:']and Z.get(Ai)==BM and Z.get(BO)==BN and Z.get(Af)==['add x2, x2, x26']and Z.get(Ag)==['add x2, x2, x26, lsl #1']and Z.get(Ah)==['add x2, x2, x16']and Z.get(AI)==[Aj,AJ]and B4==[Aj,AJ]and AD not in B4;AO=z.get(BP,[]);Bf=z.get(Ai,[]);B5=z.get(_q,[]);Bg=z.get('emit9_step2',[]);Bh=z.get('emit9_step3',[]);Bi=z.get(_r,[]);DP=z.get(_T,[]);DQ=[Aj,AJ];CM=AO+Bf+B5+Bg+Bh+Bi+DQ;CN=C(AO);Bj=CN+C(Bf);CO=Bj+C(B5);CP=CO+C(Bg);DR=CP+C(Bh);DS=DR+C(Bi);CQ=C(CM);CR=CQ+C(q[AE]);CS=CR+C(q[AG]);CT=CS+C(q[AH]);CU=CT+C(q[Ae]);Bk=CM+q[AE]+q[AG]+q[AH]+q[Ae]+DP;AP=C(Bk);B6=AP+1;Bl=C(Bk);CV=Bk+CF;AP=C(CV);B6=AP+1;B7={Af:Bj+4,Ag:CO+4,Ah:CP+4,AI:DS,AE:CQ,AG:CR,AH:CS,Ae:CT,_T:CU,_W:CU+13,Ak:AP,Al:B6};B7.update({A:Bl+B for(A,B)in Am.items()});CW=_b1_decode(CV,B7);a={};e=1<<48;Ao=1<<50;AQ=1<<46;A0=1<<45;AR=A0+(1<<20);CX=19;a[AQ+480]=CX;a[AQ+488]=0xcafebabe12345678;Ap=0,1,3,6;Aq={A:(1<<54)+65536*(A+1)for A in Ap};Bm={A:{}for A in Ap};Bn={A:{}for A in Ap}
	for AS in Ap:a[e+8*AS]=Aq[AS]+64;a[Aq[AS]]=e+8*AS;a[Aq[AS]+24]=AS
	Bo=4294967291&~(7<<23)|1<<23;DT=Bo-(1<<32)if Bo>>31 else Bo;a[A0+(DT<<3)&F]=AR;a[AR+48]=4*Bj;a[AR+56]=4*CN;Ar=0;DU=0;P=V
	try:
		B8=_B1CPU(CW,a,{});J=B8.x;J[1]=8;J[10]=A0;J[16]=24;J[17]=24;J[26]=8;J[27]=8;J[31]=AQ;CY=1<<48;DV=0,1,3,6;As=8178
		for r in A(As):
			for At in DV:CZ=1+(r*37+At*13)%4096 if r<4089 else 5001+(r*53+At*17)%4096;a[Ao+8*(r*7+At)]=CY+CZ;AT=CY+CZ;Bn[At][AT]=Bn[At].get(AT,0)+CX&255
		Bp={};J[23]=As-1;Ca=V
		for r in A(As):
			J[10]=A0;J[2]=e-(8 if r==0 else 0);J[5]=Ao+8*(r*7-(1 if r==0 else 0));J[6]=4294967291;J[14]=1;J[0]=7 if r==0 else 6;J[23]=J[23]-1&F;B8.N=i(J[23]>>63)
			def DW(cpu):
				A=cpu;nonlocal Ar;Ar+=1;B=A.x[14]
				if B not in Bm or A.x[28]!=Aq[B]+8:raise S('bad node id')
				A.m16=Bm[B]
			def DX(cpu):cpu.m16={}
			DY=B8.run(0,{AP,B6},{B7[_U]:DW,B7[_X]+1:DX},Bp)
			if DY!=(B6 if r==As-1 else AP)or B8.N!=i(J[23]>>63):Ca=N
		DZ=E(B for(A,B)in Bp.items()if A<Bl);Da=E(B for(A,B)in Bp.items()if A>=Bl);Db=Ca and k(a[e+8*A]==Aq[A]+64 and Bm[A]==Bn[A]for A in Ap);P=DO and C(AO)==4 and C(Bf)==2 and C(B5)==6 and C(Bg)==6 and C(Bh)==6 and C(Bi)==4 and Ar==8 and DU==0 and DZ==As*27+2+1+120 and Da+16*Ar<=8*int(5184.852)and Db and J[1]==8 and J[31]==AQ and a[AQ+488]==0xcafebabe12345678 and k(A[0]!=AK for A in CW)
		if P:
			Dc=[A.split('//',1)[0].strip()for A in Ab.ko(t)];B9,Cb,Bq,BA={},[],N,G
			for D in Dc:
				if not D:continue
				if D=='.altmacro':Bq=V;continue
				if D=='.noaltmacro':Bq=N;continue
				if not Bq:continue
				if D.startswith('.macro '):Br=D[7:].strip().split(G,1);Cc=Br[0];Dd=[A.strip()for A in Br[1].split(',')]if C(Br)>1 else[];BA=Cc;B9[Cc]=Dd,[];continue
				if D=='.endm':BA=G;continue
				if BA is not G:B9[BA][1].append(D)
				else:Cb.append(D)
			A3={};b=[];u={};Cd={};Bs={};De={'__builtins__':{}}
			def Bt(expr):
				A=expr
				if A in A3:return A3[A]
				if A.isdigit():return R(A)
				B=Cd.get(A)
				if B is G:B=compile(A,'','eval');Cd[A]=B
				return R(C9(B,De,A3))
			def Ce(ln,env):
				if not env or'\\'not in ln:return ln
				A=ln
				for(B,C)in env.items():A=A.replace(rf"\{B}\()",g(C)).replace(f"\\{B}",g(C))
				return A
			def BB(lines,env):
				P='.if ';J=env;L=lines;E,M=0,C(L)
				while E<M:
					B=L[E];E+=1
					if J and'\\'in B:B=Ce(B,J)
					if not B:continue
					if B.startswith('.set '):R,S=B[5:].split(',',1);A3[R.strip()]=Bt(S.strip());continue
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
							if Bt(Ce(T,J)):BB(I,J);break
						continue
					if B.startswith(BR):
						U=Bt(B[6:].strip());I=[];F=0
						while E<M:
							D=L[E];E+=1
							if D.startswith(BR):F+=1;I.append(D)
							elif D=='.endr':
								if F==0:break
								F-=1;I.append(D)
							else:I.append(D)
						for d in A(U):BB(I,J)
						continue
					if w in B and not B.startswith('.'):
						N,V=B.split(w,1)
						if N.strip()and' 'not in N.strip():
							u[N.strip()]=C(b);B=V.strip()
							if not B:continue
					elif B.endswith(w):u[B[:-1].strip()]=C(b);continue
					K=B.split(G,1)
					if K[0]in B9:
						W,X=B9[K[0]];Y=[A.strip()for A in(K[1].split(',')if C(K)>1 else[])];Q={B:g(A3[A[1:]])if A.startswith('%')else A for(B,A)in v(W,Y)};O=K[0],tuple(Q.items())
						if O in Bs:b.extend(Bs[O]);continue
						Z,a,c=C(b),C(u),dict(A3);BB(X,Q)
						if C(u)==a and A3==c:Bs[O]=b[Z:]
						continue
					b.append(B)
			BB(Cb,{})
			def BC(start_idx):
				B=[]
				for D in A(start_idx,C(b)):
					B.append(b[D])
					if b[D]==AJ:break
				return B
			K={};A5=(1<<54)+8
			for BD in A(790):K[e+8*BD]=A5+56+65536*BD;K[Ao+8*BD]=(1<<48)+BD+1
			def Cf(mode,s_op,bm,r0,Lc):
				E=mode;B=[A for A in A(Lc)if not bm>>(r0+A)%3&1]
				if not B:return B,h(B4)
				if C(B)==1:
					D=B[0]
					if D==0:return B,BC(u[f"e{E}_s0_p0"]+127*s_op)
					return B,BC(u[f"wheel_skip{D}_emit{E}_last"])
				D=B[0];H=[B-A for(A,B)in v(B,B[1:])];G=bin(bm).count('1');F=0 if G==0 else 3 if G==2 else 1 if H[-1]==1 else 2
				if D==0:I=128 if F==0 else 43 if F==3 else 86;return B,BC(u[f"e{E}_s0_p{F}"]+(I-C(B))*s_op)
				return B,BC(u[f"e{E}_s{D}_p{F}_k{C(B)}"])
			for(BE,Au,Bu)in((8,5,3),(9,6,4)):
				for W in(0,1,3,7):
					for A1 in(0,1):
						for T in(1,2,3,12,128):
							f,Cg=Cf(BE,Au,W,A1,T);Ch=h(AO)+Cg;Df=C(AO);X=C(Ch);Av={Ak:X,Al:X+1}
							for A6 in Cg:
								if A6.startswith('tbnz ')and BS in A6:Av[A6.rsplit(',',1)[1].strip()]=X+2
							Dg=_b1_decode(Ch,Av);A7=A1&4294967295&~(7<<23)|W<<23;Bv=A7-(1<<32)if A7>>31 else A7;K[A0+(Bv<<3)&F]=AR;K[AR+(T-1)*8]=4*Df;K.update({e+8*A:A5+56+65536*A for A in A(T)});AU=_B1CPU(Dg,K,{});B=AU.x;B[1],B[2],B[5],B[6],B[0],B[14]=8,e,Ao,A1,T-1,W;B[10],B[16],B[17],B[23],B[26],B[27]=A0,24,24,1,8,8;Aw={};AU.run(0,{X,X+1},{},Aw);Bw=[K[A5+56+65536*A]-(1<<48)-1 for A in A(T)if K[e+8*A]==A5+64+65536*A];Dh=4+(2 if f and f[0]>0 else 0)+(Au*(C(f)-1)+Bu if f else 0)+1
							if Bw!=f or E(Aw.values())!=Dh:P=N;break
						if not P:break
					if not P:break
				if not P:break
			if P:
				Di,Dj,o=AC(t,'chord_chunk')
				def Dk(start_idx):
					B=[]
					for D in A(start_idx,C(b)):
						B.append(b[D])
						if b[D]==AD:break
					return B
				Ci=(0,0,128),(0,1,86),(0,1,85),(1,2,85),(0,3,43),(1,3,43),(2,3,42);Cj=[AR+8192*(A+1)for A in A(3)]
				for(BE,Au,Bu)in((8,5,3),(9,6,4)):
					Dl={A:Dk(u[f"c{BE}_s{A[0]}_p{A[1]}_k{A[2]}"])for A in Ci}
					for W in(0,1,3,7):
						for A1 in(-5,-4):
							for T in(129,256,781):
								f=[A for A in A(T)if not W>>(A1+A)%3&1];BF=(T+127)//128;Ck=T-128*(BF-1);Dm=(A1+128*(BF-1))%3;o,Dn=Cf(BE,Au,W,Dm,Ck);m=h(AO);Cl=C(m);m.extend(Di);Do=C(m);m.extend(B4);Dp=C(m);m.extend(Dn);Cm={}
								for Cn in Ci:Cm[Cn]=C(m);m.extend(Dl[Cn])
								X=C(m);Av={BP:0,BT:Cl+Dj[BT],Ak:X,Al:X+1}
								for A6 in m:
									if A6.startswith('tbnz ')and BS in A6:Av[A6.rsplit(',',1)[1].strip()]=X+2
								Dq=_b1_decode(m,Av)
								for Co in A(3):
									Bx=Cj[Co];K[Bx+(T-1)*8]=4*(Do if W==7 else Cl);K[Bx+(Ck-1)*8]=4*Dp
									if W<7:BG=[A for A in A(128)if not W>>(Co+A)%3&1];Dr=BG[0];Ds=BG[-1]-BG[-2];Cp=bin(W).count('1');Dt=0 if Cp==0 else 3 if Cp==2 else 1 if Ds==1 else 2;K[Bx+6248]=4*Cm[Dr,Dt,C(BG)]
								for Du in A(BF):Cq=A1+128*Du;A7=Cq&4294967295&~(7<<23)|W<<23;Bv=A7-(1<<32)if A7>>31 else A7;K[A0+(Bv<<3)&F]=Cj[Cq%3]
								K.update({e+8*A:A5+56+65536*A for A in A(T)});AU=_B1CPU(Dq,K,{});B=AU.x;By=0 if T==781 else F;AU.N=i(By>>63);B[1],B[2],B[5],B[6],B[0],B[14]=8,e,Ao,A1&4294967295,T-1,W;B[10],B[16],B[17],B[23],B[26],B[27]=A0,24,24,By,8,8;B[30],B[31]=0xcafebabe12345678,AQ;Aw={};Dv=AU.run(0,{X,X+1},{},Aw);Bw=[K[A5+56+65536*A]-(1<<48)-1 for A in A(T)if K[e+8*A]==A5+64+65536*A];Cr=2 if f and f[0]>0 else 0;Dw=8 if W==7 else 7+Cr+(BF-1)*(6+Cr+21)+(Au*(C(f)-1)+Bu if f else 0)+2;Dx=X if By==0 else X+1
								if Bw!=f or B[30]!=0xcafebabe12345678 or Dv!=Dx or E(Aw.values())>Dw:P=N;break
							if not P:break
						if not P:break
					if not P:break
	except(Ac,S,Ad):P=N
	BH,Cs,Bz={},{},{};Dy=1<<44;Ct={};A8=P
	try:
		for(B_,Cu,Dz)in((4089,19,8),(4089,13,72),(4089,11,136),(257,17,8),(64,9,72),(1,15,8),(0,7,8)):
			Ax=Dy+Dz;BH[Ax]=B_;BH[Ax+8]=Cu
			for D_ in A(B_):AT=(1<<40)+Bc.randrange(1,512);BH[Ax+56+8*D_]=AT;Bz[AT]=Bz.get(AT,0)+Cu&255
			C0=_B1CPU(CG,BH,Cs);C0.x[28]=Ax;C0.run(Am[BQ],j(),{},Ct)
			if C0.x[4]!=Ax+56+8*B_:A8=N
		A8=A8 and Cs==Bz
	except(Ac,S,Ad):A8=N
	Cv=E(Ct.values());Cw=12589;Cx=Cw*(AN+2)/(AN//10*8)+7*(B2+34);C1,Q,o=AC(t,BZ);Cy,E0,o=AC(t,'emit8_apply');Q=l(Q)
	for(E1,C2)in E0.items():Q[E1]=C(C1)+C2
	Cz=_b1_decode(C1+Cy,Q);A9,C_={},{};s,H,x,BU=1<<40,1<<54,(0,0,1,7,8,9,63,64,65,1024,1027,2048,4095,8184,0),17;D0=[{}for A in A(C(x))];C3=[{}for A in A(C(x))]
	for(O,Ay)in c(x):
		AA=H+O*65536;Az=AA+64;y=s+8*(37*O+5);A9[AA]=y;A9[AA+24]=O;A9[y]=Az+8*Ay
		for C4 in A(Ay):AB=(1<<48)+Bc.randrange(1,2048);A9[Az+8*C4]=AB;C3[O][AB]=C3[O].get(AB,0)+BU&255
	A_=0
	def E2(u):
		nonlocal A_;A_+=1;A=u.x[14]
		if A<0 or A>=C(x)or u.x[23]!=H+A*65536+64:raise S('bad e8 node')
		u.x[28]=u.x[23];u.m16=D0[A]
	def D1(u):u.m16={}
	AF=_B1CPU(Cz,A9,{});AF.x[21]=BU;AF.x[23]=H+64;AF.x[24]=65536;AF.x[25]=H+64+65536*C(x);AF.x[26]=4*Q[Ba];AF.x[27]=4*Q[B1];AF.run(Q[BZ],j(),{Q[DL]:E2,Q[B1]:D1},C_);BV=D0==C3 and A_==E(1 for A in x if A>0)and E(C_.values())+16*A_<=C(x)*7.+A_*38.5+E(x)*1.251+3. and k(A9[H+A*65536]==s+8*(37*A+5)and A9[s+8*(37*A+5)]==H+A*65536+64 for A in A(C(x)));E3,D2={H:s,s:H+64,H+65536:s+40,s+40:H+65536+64},{};AV=_B1CPU(Cz,E3,{});AV.x[23]=H+64;AV.x[24]=65536;AV.x[25]=H+64+131072;AV.x[26]=4*Q[Ba];AV.x[27]=4*Q[B1];AV.run(Q[BZ],j(),{},D2);D3=(E(D2.values())-3)/2.;C5=Q[Ba]-Q['e8_apply'];D4=(C5+2)/(C5//10*8);D5,n,o=AC(t,CE);n=l(n);n.update({A:C(D5)+B for(A,B)in Q.items()});D6=_b1_decode(D5+C1+Cy,n);Y=0,1,2040,7,8,63,4095,64,0,9,1024,2041,2039,0,5,17,8183,12,2040;AL,C6={},{};C7=[{}for A in Y];BW=[{}for A in Y];AW=5242880
	for(O,Ay)in c(Y):
		AA=H+O*65536;Az=AA+64;y=s+8*(37*O+5);AL[AA]=y;AL[AA+24]=O;AL[y]=Az+8*Ay;AL[AW+8*O]=y
		for C4 in A(Ay):AB=(1<<48)+Bc.randrange(1,2048);AL[Az+8*C4]=AB;BW[O][AB]=BW[O].get(AB,0)+BU&255
	C8=[0]
	def E4(u):
		C8[0]+=1;A=u.x[14]
		if A<0 or A>=C(Y)or u.x[23]!=H+A*65536+64:raise S('e8l')
		u.x[28]=u.x[23];u.m16=C7[A]
	U=_B1CPU(D6,AL,{});U.x[15]=49152;U.x[19]=H+64+65536*C(Y);U.x[21]=BU;U.x[22]=AW;U.x[23]=H+64;U.x[24]=65536;U.x[25]=AW+8*(C(Y)&~7);U.x[26]=4*n[Ba];U.x[27]=4*n[B1];U.x[31]=9437184;D7={n[DL]:E4,n[B1]:D1};U.run(n[CE],j(),D7,C6);CA=C8[0];E5=E(A for A in Y if A>=2040);E6=E(C6.values())+16*CA;E7=k(C7[A]==(BW[A]if B>=2040 else{})for(A,B)in c(Y))and E6<=2.75*C(Y)+98.*CA+1.251*E5+16;CB,D8={},{}
	for O in A(16):y=s+8*(37*O+5);CB[AW+8*O]=y;CB[y]=H+O*65536+64+800
	AM=_B1CPU(D6,CB,{});AM.x[15]=49152;AM.x[19]=H+64+1048576;AM.x[22]=AW;AM.x[23]=H+64;AM.x[24]=65536;AM.x[25]=AW+128;AM.run(n[CE],j(),{},D8);E8=(E(D8.values())-8)/16.;E9=E7 and CA==E(A>=2040 for A in Y)and E8<=2.75 and k(AL[s+8*(37*A+5)]==H+A*65536+64+(0 if B>=2040 else 8*B)for(A,B)in c(Y));U.x[23]=H+64;U.x[25]=H+64+65536*C(Y);U.run(n[BZ],j(),D7,C6);BV=BV and E9 and C7==BW and C8[0]==E(A>0 for A in Y);AX=V;D9=L._E8_G;AY=[[.0]*6 for A in A(6)]
	for A2 in A(6):
		for BX in A(A2,6):DA=D9[A2][BX]-E(AY[A][A2]*AY[A][BX]for A in A(A2));AY[A2][BX]=math.sqrt(DA)if A2==BX else DA/AY[A2][A2]
	BY=[];B0=[0]*6
	def DB(ix,rm):
		B=ix;D=E(AY[B][A]*B0[A]for A in A(B+1,6));C=AY[B][B];F=math.sqrt(max(.0,rm))/C;G=-D/C
		for H in A(math.ceil(G-F-1e-09),math.floor(G+F+1e-09)+1):
			B0[B]=H;I=C*H+D;J=rm-I*I
			if J>=-1e-09:
				if B==0:
					if E(B0[B]*D9[B][C]*B0[C]for B in A(6)for C in A(6))<=42.25+1e-12:BY.append(tuple(B0))
				else:DB(B-1,max(.0,J))
	DB(5,(6.5*(1.+1e-09))**2)
	if(4,-1,-1,-1,0,-1)not in BY or C(BY)!=3495:AX=N
	def DC(pp,rt):
		C=pow(3,-1,pp);B=[1]
		for D in A(5):B.append(B[-1]*rt%pp)
		return[E(M.ZK_NUM[D][A]*B[A]for A in A(6))*C%pp for D in A(6)]
	EA=math.ceil(42.25*Ab.G_SC)
	for AZ in(107,379,419):
		DD=L.Y(AZ);DE=[];DF=[]
		for DG in DD:
			DH=L._cert_fiber_D(AZ,DG);EB=DC(AZ,DG)
			if DH is G:AX=N;break
			DE.append(L.m_gs_ell_dp(DH,[EA],K=24,G=512)[0]);CC={}
			for C2 in BY:DI=E(C2[A]*EB[A]for A in A(6))%AZ;CC[DI]=CC.get(DI,0)+1
			DF.append(max(CC.values()))
		if AZ==107 and C({L._eval_poly(M.W_COEFFS,A,AZ)for A in DD})<2 or any(A>B for(A,B)in v(DF,DE)):AX=N
	EC=M.build_exact_int_geom(M.load_data()[L.EL])[0];o,d,o,ED,o,o,o=L.ht_orbit(1,0,0,(1<<44)+1,1<<38,EC);Aa=L.ht_orbit._last_rt;DJ=DC(d,Aa);DK=-((M.U_BN254+1)%d*L._eval_poly(M.W_COEFFS,Aa,d)+2)%d;CD=L._sqrt_mod(pow(DK,-1,d),d)if DK else-1;EE=Aa in L.Y(d)and CD>0 and any(k((E(B[A]*DJ[A]for A in A(6))-C*E(B[6+A]*DJ[A]for A in A(6)))%d==0 for B in ED)for C in(CD,d-CD))and L._cert_fiber_D(d,Aa)is not G;L.e8_orbit_flush_ir(d,Aa);EF=[B*100**A for(A,B)in c((4,4,3,300,30000,3000000,300000000))]
	if not EE or(d,Aa)not in L._E8_FL_C or L._E8_R2[0]*200<201*Ab.B2 or any(A<7 for A in L.m_gs_ell_dp(EF,[100,101],K=24,G=512)):AX=N
	EG=1.25644;A8=i(A8 and BV and AX and D3==7. and C5==2560 and D4<=1.251 and Bb==16 and CI==28 and B2==11 and AN==1280 and CJ<=.008 and CK+.004<=1.268 and EG<=M.C_LAT_APPLY and Cv<=Cx and k(A[0]!=AK for A in CG));return l(ok=A8,emit9_e2e_ok=P,emit8_e2e_ok=i(BV),m_gs_ell_exhaustive_ok=i(AX),e8_empty_ops=D3,e8_bulk_ir=I(D4,6),nzcv_final_row_flush_ok=i(P),emit9_flushes=Ar,emit9_ops=C(B5),emit_direct_flush_ops=Bb,flush_ir_per_rec=I(CJ,6),apply_page_ops=B2,apply_body_ops=AN,apply_ir_per_rec=I(CK,6),c_lat_apply_budget=M.C_LAT_APPLY,pages_tested=7,recs_tested=Cw,executed_ir=Cv,charged_ir=I(Cx,2))
K={}
def _b1_decode(prog,labels):
	F=labels;D=[]
	for B in prog:
		if B in K and not F:D.append(K[B]);continue
		A=G
		if B in K:A=K[B]
		else:
			for(E,I)in Aq:
				H=I.match(B)
				if H:
					J=h(H.groups());A=(E,)+o(R(A)if isinstance(A,g)and A.isdigit()else A for A in J)
					if E==Q:A=(E,A[1],A[2],R(A[3],16))if C(A)>3 else(E,A[1],R(A[2],16))
					K[B]=A;break
			else:A=AK,B;K[B]=A
		if A[0]in(U,W,Z,a,b,_G,_V,'bl'):D.append(A[:-1]+(F[A[-1]],))
		else:D.append(A)
	return D
class _B1CPU:
	def __init__(A,P,m8,m16):A.P,A.x,A.m8,A.m16,A.Z,A.C,A.N=P,[0]*32,m8,m16,N,N,N
	def run(E,pc,stop,hook,tally):
		N=tally;I=pc;d,B,D,M=E.P,E.x,E.m8,E.m16
		while V:
			if I in stop:return I
			if I in hook:hook[I](E);M=E.m16
			A=d[I];C=A[0];G=I+1;N[I]=N.get(I,0)+1
			if C==e:B[A[1]]=D[B[A[3]]];B[A[2]]=D[B[A[3]]+8];B[A[3]]=B[A[3]]+A[4]&F
			elif C==f:B[A[1]]=D[B[A[3]]];B[A[2]]=D[B[A[3]]+8]
			elif C==m:D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]];B[A[3]]=B[A[3]]+A[4]&F
			elif C==_J:B[A[3]]=B[A[3]]-A[4]&F;D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]]
			elif C==_K:B[A[2]]=B[A[2]]-A[3]&F;D[B[A[2]]]=B[A[1]]
			elif C=='ld64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid ld64b')
				for H in range(8):B[A[1]+H]=D[J+8*H]
			elif C=='st64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid st64b')
				for H in range(8):D[J+8*H]=B[A[1]+H]
			elif C==q:D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]]
			elif C==r:B[A[1]]=D[B[A[2]]];B[A[2]]=B[A[2]]+A[3]&F
			elif C==s:B[A[1]]=D[B[A[2]]+B[A[3]]&F]
			elif C==u:D[B[A[2]]]=B[A[1]];B[A[2]]=B[A[2]]+A[3]&F
			elif C==A3:B[A[1]]=B[A[2]]+(B[A[3]]<<A[4])&F
			elif C==A5:B[A[1]]=B[A[2]]+B[A[3]]&F
			elif C==p:B[A[1]]=B[A[2]]+(A[3]<<12)&F
			elif C==x:B[A[1]]=B[A[2]]+A[3]&F
			elif C==A6:B[A[1]]=B[A[2]]-(B[A[3]]<<A[4])&F
			elif C==A7:B[A[1]]=B[A[2]]-A[3]&F
			elif C==_L:B[A[1]]=-B[A[2]]&F
			elif C==A8:B[A[1]]=B[A[2]]-B[A[3]]&F
			elif C in(O,_D,'cmp',P):
				T,X=(B[A[2]],B[A[3]])if C==O else(B[A[2]],A[3])if C==_D else(B[A[1]],A[2])if C==P else(B[A[1]],B[A[2]]);K=T-X&F;E.Z,E.C,E.N=K==0,T>=X,i(K>>63)
				if C in(O,_D):B[A[1]]=K
			elif C=='tst':K=B[A[1]]&B[A[2]];E.Z=K==0;E.N=i(K>>63);E.C=N
			elif C=='orr':B[A[1]]=B[A[2]]|B[A[3]]
			elif C==A9:B[A[1]]=B[A[2]]if E.C else B[A[3]]
			elif C==_M:B[A[1]]=B[A[2]]if E.C and not E.Z else B[A[3]]
			elif C in(Q,_N):B[A[1]]=B[A[2]]&A[3]
			elif C=='lsr':B[A[1]]=B[A[2]]>>A[3]
			elif C=='ubfx':B[A[1]]=B[A[2]]>>A[3]&(1<<A[4])-1
			elif C==U:B[A[1]]=4*A[2]
			elif C=='blr':
				if B[A[1]]&3:raise S('misaligned blr')
				B[30]=4*G;G=B[A[1]]>>2
			elif C=='br':
				if B[A[1]]&3:raise S('misaligned br')
				G=B[A[1]]>>2
			elif C==W:G=A[1]
			elif C==AD:
				if B[30]==0:return
				if B[30]&3:raise S('misaligned ret')
				G=B[30]>>2
			elif C==_G:
				if B[A[1]]==0:G=A[2]
			elif C==Z:
				if not B[A[1]]>>A[2]&1:G=A[3]
			elif C==a:
				if B[A[1]]>>A[2]&1:G=A[3]
			elif C==b:
				h={'eq':E.Z,'ne':not E.Z,'hi':E.C and not E.Z,'lo':not E.C,'ls':not E.C or E.Z,'hs':E.C,'pl':not E.N}[A[1]]
				if h:G=A[2]
			elif C==AA:
				L=B[A[2]]
				if L&1:raise S('unaligned staddh')
				M[L]=M.get(L,0)+(B[A[1]]&65535)&65535
			elif C==AB:L=B[A[2]];M[L]=M.get(L,0)+(B[A[1]]&255)&255
			elif C==AL:B[A[1]]=D[B[31]+A[3]&F];B[A[2]]=D[B[31]+A[3]+8&F]
			elif C==AM:D[B[31]+A[3]&F]=B[A[1]];D[B[31]+A[3]+8&F]=B[A[2]]
			elif C==AN:B[A[1]]=D[B[A[3]]+A[4]];B[A[2]]=D[B[A[3]]+A[4]+8]
			elif C==AO:B[A[1]]=D[B[A[2]]+A[3]&F]
			elif C=='ldr':B[A[1]]=D[B[A[2]]]
			elif C==AP:B[A[1]]=D[B[A[2]]+(B[A[3]]<<3)&F]
			elif C==AQ:B[A[1]]=D[B[31]+A[2]&F]
			elif C==AR:D[B[31]+A[2]&F]=B[A[1]]
			elif C==_O:D[B[A[2]]+A[3]&F]=B[A[1]]
			elif C==_g:D[B[A[2]]-A[3]&F]=B[A[1]]
			elif C==_h:B[A[1]]=D[B[A[2]]-A[3]&F]
			elif C==_P:D[B[A[1]]+A[2]&F]=0
			elif C=='str':D[B[A[2]]]=B[A[1]]
			elif C==_i:D[B[A[2]]+(B[A[3]]<<3)&F]=B[A[1]]
			elif C=='ldar':B[A[1]]=D[B[A[2]]]
			elif C=='bl':B[30]=4*G;G=A[1]
			elif C==_l:B[31]=B[31]-A[1]&F
			elif C==_m:B[31]=B[31]+A[1]&F
			elif C==_n:B[31]=B[31]-A[3]&F;D[B[31]]=B[A[1]];D[B[31]+8]=B[A[2]]
			elif C==_o:B[A[1]]=D[B[31]];B[A[2]]=D[B[31]+8];B[31]=B[31]+A[3]&F
			elif C==_j:B[A[1]]=int(E.N)<<31|int(E.Z)<<30|int(E.C)<<29
			elif C==_k:R=B[A[1]];E.N=bool(R>>31&1);E.Z=bool(R>>30&1);E.C=bool(R>>29&1)
			elif C==_V:
				if B[A[1]]!=0:G=A[2]
			elif C==_p:B[A[1]]=B[31]+A[2]&F
			elif C=='ldadd':J=B[A[3]];Y=D[J];D[J]=Y+B[A[1]]&F;B[A[2]]=Y
			elif C==AS:B[A[1]]=B[A[2]]+(B[A[3]]>>A[4])&F
			elif C==AT:B[A[1]]=B[A[2]]-(A[3]<<12)&F
			elif C==AU:B[A[1]]=A[2]&F
			elif C==_Q:B[A[1]]=B[A[2]]&F
			elif C=='extr':B[A[1]]=(B[A[2]]<<64|B[A[3]])>>A[4]&F
			elif C=='sbfx':H=B[A[2]]>>A[3]&(1<<A[4])-1;B[A[1]]=H-(1<<A[4])&F if H>>A[4]-1 else H
			elif C=='mul':B[A[1]]=B[A[2]]*B[A[3]]&F
			elif C=='madd':B[A[1]]=B[A[2]]*B[A[3]]+B[A[4]]&F
			elif C=='msub':B[A[1]]=B[A[4]]-B[A[2]]*B[A[3]]&F
			elif C=='udiv':B[A[1]]=B[A[2]]//B[A[3]]if B[A[3]]else 0
			elif C==AV:B[A[1]]=B[A[2]]<<(B[A[3]]&63)&F
			elif C=='bfi_w':c=(1<<A[4])-1<<A[3];B[A[1]]=(B[A[1]]&~c|B[A[2]]<<A[3]&c)&4294967295
			elif C==AW:H=B[A[3]]&4294967295;B[A[1]]=D[B[A[2]]+((H-(1<<32)if H>>31 else H)<<3)&F]
			elif C==AX:B[A[1]]=D[B[A[2]]+((B[A[3]]&4294967295)<<3)&F]
			else:raise S('instruction outside the executed set: '+g(A[1]))
			I=G
def CQ(path,seed=20261124,NA=2000,shards=(((7,13),45,8,256),((61,89),94,16,8)),nstreams=3):
	AR='b1_sync_apply';r,Y=nstreams,NA;AS,Z,AT=As(path);s=_b1_decode(AS,Z);L={}
	for A4 in AT:L[A4]=L.get(A4,0)+1
	t=Z[_R]-Z[_H];A5=(t+2)/(t//10*8);A6=L[AY]+L[AR]+7+2.62;J=random.Random(seed);D={};A7=[{}for A in A(r)];f=[{}for A in A(r)];A8=1<<48;G=[1+A*Y//4 for A in A(4)]+[Y+1];A9={B:E(1<<A for A in A(3)if J.random()<1/3)for B in A(1,Y+1)};H=l(rows=0,empty_rows=0,entries=0,lines=0,pages=0,switches=0);R,AA,AB,AU,a=1<<56,1<<54,(1<<53)+(1<<30),1<<53,1<<52;u={};w=0;b=V
	try:
		for(AV,AC,AW,O)in shards:
			g=O*8;h=32*g;m=[]
			for(n,F)in c(AV):
				AX={A:J.randrange(F)for A in A(1,Y+1)};T={}
				for P in A(1,Y+1):T.setdefault(AX[P],[]).append(P)
				AD=AA;AA+=(F+1)*h+4095&~4095
				for d in A(F+1):
					for AE in A(8):
						R=R+63&~63
						for Q in A(4):
							o=AD+d*h+(4*AE+Q)*g
							if d==F:D[o]=R;continue
							AF=[A for A in T.get(d,())if G[Q]<=A<G[Q+1]and not A9[A]&AE];U=O-1 if Q==3 else O;x=-(-(G[Q+1]-G[Q])//U)
							for AG in A(U):D[o+8*AG]=R+8*bisect_left(AF,G[Q]+AG*x)
							if Q==0 and D[o]&63:raise S('unaligned b1 list start')
							for P in AF:D[R]=A8+P;R+=8
							if Q==3:D[o+8*U]=R
				W=[J.randrange(F)for A in A(6)];e=AB;AB+=64
				for(AZ,Aa)in c(W):D[e+8*AZ]=Aa
				D[a+32*n+16]=F*h;D[a+32*n+24]=AD;m.append((F,T,W,e))
			for Ab in A(AW):
				AH=J.randrange(1,25);y=[J.randrange(-559,560-AH)]+[J.randrange(-510,511)for A in A(5)];z=AU+32*Ab;AI=lambda vs:E((B&65535)<<16*A for(A,B)in c(vs));D[z]=AI(y[:4]);D[z+8]=AI(y[4:])
				for(n,(F,T,W,e))in c(m):AJ=_B1CPU(s,D,{});B=AJ.x;B[1],B[2],B[5],B[6],B[7],B[20],B[30]=z,e,F,h.bit_length()-1,F*(6<<15),a+32*n,0;AJ.run(Z[A1],j(),{},u);H['lines']+=1
				for AL in A(AH):
					if AL==0 and O==256:p,K,q=0,3,O-1
					else:p,K=E(1<<A for A in A(3)if J.random()<1/3),J.randrange(4);q=J.randrange(1,(O-1 if K==3 else O)+1)
					A2=J.randrange(r);AM=4*p*g;Ae=(4*p+K)*g+8*q;w=X(w,AM);AN=_B1CPU(s,D,A7[A2]);B=AN.x;B[13],B[14],B[20],B[27],B[29],B[30]=AM,Ae,a,a+32*C(m),AC,0;AN.run(Z[AY],j(),{},u);H[_S]+=1
					for(F,T,W,e)in m:
						d=(E(A*B for(A,B)in v(y,W))+AL*W[0])%F;U=O-1 if K==3 else O;x=-(-(G[K+1]-G[K])//U);Af=G[K]+(q*x if q<U else G[K+1]-G[K]);A3=0
						for P in T.get(d,()):
							if not A9[P]&p and P<Af and P<G[K+1]:AO=A8+P;f[A2][AO]=f[A2].get(AO,0)+AC&255;A3+=1
						H[_B]+=1;H[A0]+=A3;H[_I]+=A3==0
		b=A7==f
	except(Ac,S,Ad):b=N
	AP=E(u.values())+64*H[_S];AQ=H[_B]*M.C_B1_ROW+H[A0]*M.C_HIT_LO+H['lines']*(L[A1]+1)+64*H[_S];b=i(b and AP<=AQ and L[AY]==16 and L[AR]==7 and L[A1]+1<=28 and t==2560 and A5<=M.C_HIT_LO and A6<=M.C_B1_ROW and w>=1<<15 and k(A[0]!=AK for A in s));return l(ok=b,cells=E(C(A)for A in f),stats=H,seg_counts=L,row_static=I(A6,2),c_hit_lo_exact=I(A5,6),switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1=V,exec_ir=AP,charged_ir=I(AQ,2))
def verify_nonprim_hnf_witnesses():
	X=M.load_data()['pool_quad']
	if M._OHM_CACHE is G:M.is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	O=M._OHM_CACHE
	def D(u,v):return[E(u[B]*v[C]*O[B][C][D]for B in A(6)for C in A(6))for D in A(6)]
	def F(v):return[[E(v[A]*O[A][B][C]for A in A(6))for C in A(6)]for B in A(6)]
	def P(rows):
		B=[A[:]for A in rows];I=1;E=0
		for F in A(6):
			while V:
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
	Q=[-1,-1,-1,-1,1,-1];assert[E(Q[A]*M.ZK_NUM[A][B]for A in A(6))//3 for B in A(6)]==M.W_COEFFS;R=V;H=[]
	for(Y,I,J)in X['nonprim_witnesses']:
		B=P(F(I)+F(J));S=D(I,I);Z=D(J,J);a=D(Q,S);U=T(P(F([Z[A]+(M.U_BN254+1)*a[A]+2*S[A]for A in A(6)])));K=U%(B*B)==0;b=U//(B*B)if K else 0;L=0;N=b
		while N>0 and N&1==0:L+=1;N>>=1
		W=B==Y and K and L in(0,3,6);R&=W;H.append(l(N_I=B,divides_Ng_sq=K,v2_NJ=L,ok=W))
	return l(ok=R,n_checked=C(H),witnesses=H)
def b1c_e2e(path,seed=20261129,NA=2400,primes=(7,61,89,4001),nstreams=3):
	z='b1c_apply_end';n,A0,Y,a='real_entries',path,'b1c_row',nstreams;A1,H,A2=AC(A0,'b1c_');o=_b1_decode(A1,H);P={}
	for p in A2:P[p]=P.get(p,0)+1
	b=H[z]-H['b1c_apply'];q=(b+2)/(b//10*8);d=P[Y]+7+2.62;Q=random.Random(seed);F={};r=[{}for A in A(a)];e=[{}for A in A(a)];s,J,t,K=1<<48,1<<56,1<<54,1<<52;u={};D=l(rows=0,empty_rows=0,real_entries=0,pad_entries=0,pages=0,switches=0);R=V
	try:
		Z=[]
		for(G,B)in c(primes):
			L={}
			for T in A(1,NA+1):L.setdefault(Q.randrange(B),[]).append(T)
			f=t;t+=16*B+4095&~4095
			for g in A(B):
				J=J+63&~63;F[f+16*g]=J;U=L.get(g,())
				for T in U:F[J]=s+T;J+=8
				F[f+16*g+8]=J
			F[K+32*G+16]=16*B;F[K+32*G+24]=f;Z.append((B,L))
		for _ in A(12):
			A3=Q.randrange(5,25);h=[]
			for(G,(B,L))in c(Z):W=Q.randrange(B);X=Q.randrange(1,B);F[K+32*G]=16*((W-X)%B);F[K+32*G+8]=16*X;h.append([W,X])
			for _ in A(A3):
				m=Q.randrange(a);v=_B1CPU(o,F,r[m]);O=v.x;O[20],O[27],O[26],O[28],O[29],O[30]=K,K+32*C(Z),4*H['b1c_sync_ret'],4*H[z],19,0;v.run(H[Y],j(),{},u);D[_S]+=1
				for(G,(B,L))in c(Z):
					W,X=h[G];U=L.get(W,())
					for T in U:w=s+T;e[m][w]=e[m].get(w,0)+19&255
					D[_B]+=1;D[_I]+=C(U)==0;D[n]+=C(U);h[G][0]=(W+X)%B
		R=r==e
	except(Ac,S,Ad):R=N
	x=E(u.values())+64*D[_S];y=D[_B]*M.C_B1C_ROW+D[n]*M.C_HIT_LO+64*D[_S];R=i(R and D[_I]>0 and P[Y]==16 and b==2560 and q<=M.C_HIT_LO and d<=M.C_B1C_ROW and x<=y and k(A[0]!=AK for A in o));return l(ok=R,stats=D,b1c_row_ops=P[Y],c_hit_exact=I(q,6),c_b1c_row_avg=I(d,4),c_b1c_row_wc=I(d,4),c_b1c_row_budget=M.C_B1C_ROW,switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1c=V,exec_ir=x,charged_ir=I(y,2))
def _ht_load(raw):
	import json,lzma,base64 as Q;S,Y,K=lzma.decompress(__import__('model_bn254_v6').b94d(raw)).partition(b'\n');F=json.loads(S);H,G,I,L,O=F['R'],F['G'],F['kw'],F['stw'],F['iuw'];M=C(I);B=0;J=H*M;D=H*G;T=[R.from_bytes(K[B+A:B+A+L],'little')for A in A(0,J*L,L)];B+=J*L;P=[]
	for N in A(M):U=[K[B+A*D:B+A*D+D]for A in A(I[N])];B+=I[N]*D;P.append([E(U[A][B]<<8*(I[N]-1-A)for A in A(I[N]))for B in A(D)])
	V=K[B:B+J*G];B+=J*G;D=J*G;W=[K[B+A*D:B+A*D+D]for A in A(O)];X=[E(W[A][B]<<8*(O-1-A)for A in A(O))+F['iu0']for B in A(D)];return{d:F[d],'runs':[[[F['M'][B],T[C*M+B],[[P[B][C*G+A],V[(B*H+C)*G+A],X[(B*H+C)*G+A]]for A in A(G)]]for B in A(M)]for C in A(H)]}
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
	X=sqrt(g)/V;O=Z if Z is not G else H['prod_256orb_extrap_factor'];j=H['prod_256orb_gauss_wmean_ht_ir'];m=H['prod_256orb_gauss_se_strat_ir'];n=j+3.*m;A5=O*(S+3.*X);o=S+(O-J)*n+O*3.*X
	def A6(strata,Kd):
		I=strata;A=Kd;K=D=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);K+=B*E(B*C/A for(A,B,C)in C)/A;D+=B*E(B/A for(A,B,C)in C)/A
		L=K/D;M=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);N=[B/A*(C-L)for(A,B,C)in C];H=E(N)/A;M+=(B*B+B*B/(A-2.))*(E((A-H)**2 for A in N)/(A-1)/A)+B*B/(A-2.)*H*H
		return L,sqrt(M)/D
	p=[];q=[]
	for A7 in B:r,A8=A6([(B,C,[(K[A]+2*B,C,D/1e6)for(B,C,D)in D])for(A,(B,C,D))in c(A7)],8);p.append(I(r,3));q.append(I(O*(r+3.*A8),3))
	A9=P==0 and o<=M.C_LAT_LEAF and C(B)==16 and k(C(A)==32 for A in B);return l(ok=A9,runs=C(B),orbits=E(C(B[D][2])for B in B for D in A(C(K))),replay_run=b,replay_errs=P,pooled_R=I(S,4),pooled_SE=I(X,4),extrap_factor=O,live_gauss_wmean=I(j,4),live_gauss_se=I(m,4),live_gauss_ub=I(n,4),pooled_bound_uniform_103=I(A5,4),pooled_bound=I(o,4),c_lat_leaf=M.C_LAT_LEAF,per_run_R=p,per_run_bound_uniform_103=q)
def verify_fb_swap(d):
	import re as M;j=d+'/kernels_v32.s';Q=Ab.ko(j).read();J=lambda n:M.search(f"//@seg {n}\\n(.*?)//@end",Q,M.S).group(1);b,k,c,e,t,u=J(_q),J('emit_fl_s1'),J(_T),J('body_2'),J('body_3'),J('k0_body');R='#416'not in e and'[x17]'not in e and'mov x1, #8'in t and not M.search('\\b[xw]1,',e+u)and'ldr x8'not in b and'ldadd x1, x0, [x2]'in b and'b emit_direct_flush'in k and'bl lat_sync_apply'in c and'wfe'not in Q and'ldaxr'not in Q;T=lambda s:[A.strip()for A in s.splitlines()if A.strip()and not A.strip().endswith(':')];l=T(b)+['b .Ld']+T(k+c);U,m,_=AC(j,'lat_');n=C(l);o=n+C(U);W={_b:4,_f:7,_T:9,_W:22,'.Ld':o};W.update({A:n+B for(A,B)in m.items()});v=_b1_decode(l+U,W);B={};D,X,H,K=1<<48,1<<50,1<<54,1<<46;O=H+65536;B[K+480]=19;B[K+488]=0xcafebabe12345678;f={1:{},2:{}};P={1:{},2:{}}
	for(E,Y,L)in((1,H,D),(2,O,D+8)):
		B[L]=Y+64+32696;B[Y]=L;B[Y+24]=E
		for I in A(4087):p=D+E*10000+I;B[Y+64+8*I]=p;P[E][p]=19
	for(E,L)in((1,D),(2,D+8)):
		for I in A(3):B[X+8*I]=D+E*10000+4087+I
		P[E][D+E*10000+4087]=19;P[E][D+E*10000+4088]=19
		for I in A(3):
			G=_B1CPU(v,B,{});G.x[1]=8;G.x[2]=L;G.x[5]=X+8*I;G.x[26]=8;G.x[27]=8;G.x[31]=K;G.x[30]=305419896
			def w(u):
				if u.x[14]!=E or u.x[28]!=(H if E==1 else O)+8:raise S('bad fb node')
				u.m16=f[u.x[14]]
			def x(u):u.m16={}
			G.run(0,{o},{W[_U]:w,W[_X]+1:x},{})
			if I==1 and(B[L]!=(H if E==1 else O)+64 or G.x[2]!=L+8 or G.x[30]!=305419896 or G.x[31]!=K):R=N
	if B[D]!=H+72 or B[D+8]!=O+72:R=N
	y=J(_r);z=M.search('\\.Lfl_last:\\n(.*?b emit_direct_flush)',Q,M.S).group(1);q=T(y)+[_a,_d]+T(z+c);r=C(q);Z=r+C(U);g=Z+1;a={_e:4,_c:6,_T:8,_W:21,_Z:Z,_Y:g};a.update({A:r+B for(A,B)in m.items()});A0=_b1_decode(q+U,a)
	for(h,A1)in((V,g),(N,Z)):
		B[D]=H+64+32704;B[X]=D+14088;s={};F=_B1CPU(A0,B,{});F.x[1]=8;F.x[2]=D;F.x[5]=X;F.x[31]=K;F.x[30]=305419896;F.N=h;F.Z=N;F.C=not h
		def A2(u):u.m16=s
		def A3(u):u.m16={}
		A4=F.run(0,{Z,g},{a[_U]:A2,a[_X]+1:A3},{})
		if A4!=A1 or F.N!=h or B[D]!=H+64 or F.x[30]!=305419896 or F.x[31]!=K or B[K+488]!=0xcafebabe12345678 or s.get(D+14088)!=19:R=N
	return i(R and f[1]==P[1]and f[2]==P[2]and B[H+64]==D+14089 and B[O+64]==D+24089)