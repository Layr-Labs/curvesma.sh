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
Ap='switches'
Ao='max_page'
An=_A
Am='b1_term'
AZ='b1_switch'
AY='b1_row'
BT='.Lchunk_loop'
BS='.Lfl_g_'
BR='.rept '
BQ='apply_page'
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
Al='.Ltop_2'
Ak='.Lk0_top'
Aj='b.pl .Lk0_top'
Ai='wheel_skip1_stub'
Ah='.Lcont_s3'
Ag='.Lcont_s2'
Af='.Lcont_s1'
Ae='.Lfl_last'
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
AJ='b .Ltop_2'
AI='.Lcont_last'
AH='.Lfl_s3'
AG='.Lfl_s2'
AE='.Lfl_s1'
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
	Cg=560.20*sqrt(M.QA_MAX)*sqrt(196608./753729.);AK=20000;Ch=E(5.*((A+.5)/AK)**4*sqrt(J-((A+.5)/AK)**2)for A in A(AK))/AK;BV=2.*Cg*Ch;BW=J+2.*E(((A/AF(M.B_A_SHELLS))**(J/3.))**2.5 for A in A(1,M.B_A_SHELLS));BX=BV/BW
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
		S,a,S=DESC.bareiss_lll_12d(Bg,BI,1764,1000,N,3,4,(24,25),V);Cs=((a[0]*Ap<<38)+a[1]-1)//a[1];Bi=(a[2]<<38)//(a[1]*Ap);Ar=min(Ar,Bi);AM=[0]*12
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
	import fd_bounds as D5;AS=D5.main();Bu=D5.exact_levels_main();B3=AS['eps_or_bound'];A3=0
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
	if not C2<=M.SCAN_OV:A3+=1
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
Aq=[(e,D(rf"ldp {B}, {B}, \[{B}\], {H}$")),(f,D(rf"ldp {B}, {B}, \[{B}\]$")),(m,D(rf"stp {B}, {B}, \[{B}\], {H}$")),(_J,D(rf"stp {B}, {B}, \[{B}, #-(\d+)\]!$")),(_K,D(rf"str {B}, \[{B}, #-(\d+)\]!$")),('ld64b',D(rf"ld64b {B}, \[{B}\]$")),('st64b',D(rf"st64b {B}, \[{B}\]$")),(q,D(rf"stp {B}, {B}, \[{B}\]$")),(r,D(rf"ldr {B}, \[{B}\], {H}$")),(s,D(rf"ldr {B}, \[{B}, {B}\]$")),(u,D(rf"str {B}, \[{B}\], {H}$")),(A3,D(f"add {B}, {B}, {B}, lsl {H}$")),(A5,D(f"add {B}, {B}, {B}$")),(p,D(f"add {B}, {B}, {H}, lsl #12$")),(x,D(f"add {B}, {B}, {H}$")),(A6,D(f"sub {B}, {B}, {B}, lsl {H}$")),(A7,D(f"sub {B}, {B}, {H}$")),(_L,D(f"sub {B}, xzr, {B}$")),(A8,D(f"sub {B}, {B}, {B}$")),(O,D(f"subs {B}, {B}, {B}$")),(_D,D(f"subs {B}, {B}, {H}$")),(P,D(f"cmp {B}, {H}$")),('cmp',D(f"cmp {B}, {B}$")),('tst',D(f"tst {B}, {B}$")),(A9,D(f"csel {B}, {B}, {B}, hs$")),(_M,D(f"csel {B}, {B}, {B}, hi$")),(Q,D(f"and {B}, {B}, #0x([0-9a-f]+)$")),(_N,D(f"and {B}, {B}, {H}$")),('and_reg',D(f"and {B}, {B}, {B}$")),('orr_reg',D(f"orr {B}, {B}, {B}$")),('lsr',D(f"lsr {B}, {B}, {H}$")),('ubfx',D(f"ubfx {B}, {B}, {H}, {H}$")),(U,D(f"adr {B}, ([.\\w]+)$")),('blr',D(f"blr {B}$")),('br',D(f"br {B}$")),(W,D('b ([.\\w]+)$')),(AD,D('ret(?: x\\d+)?$')),(_G,D(f"cbz {B}, ([.\\w]+)$")),(Z,D(f"tbz {B}, {H}, ([.\\w]+)$")),(a,D(f"tbnz {B}, {H}, ([.\\w]+)$")),(b,D('b\\.(eq|ne|hi|lo|ls|hs|pl) ([.\\w]+)$')),(AA,D(rf"staddh w(\d+), \[{B}\]$")),(AB,D(rf"staddb w(\d+), \[{B}\]$")),(AL,D(rf"ldp {B}, {B}, \[sp, {H}\]$")),(AM,D(rf"stp {B}, {B}, \[sp, {H}\]$")),(AN,D(rf"ldp {B}, {B}, \[{B}, {H}\]$")),(AO,D(rf"ldr {B}, \[{B}, {H}\]$")),('ldr',D(rf"ldr {B}, \[{B}\]$")),(AP,D(rf"ldr {B}, \[{B}, {B}, lsl #3\]$")),(AQ,D(rf"ldr {B}, \[sp, {H}\]$")),(AR,D(rf"str {B}, \[sp, {H}\]$")),(_O,D(rf"str {B}, \[{B}, {H}\]$")),('str_neg',D(rf"str {B}, \[{B}, #-(\d+)\]$")),('ldur_neg',D(rf"ldur {B}, \[{B}, #-(\d+)\]$")),(_P,D(rf"str xzr, \[{B}, {H}\]$")),('str',D(rf"str {B}, \[{B}\]$")),('str_lsl3',D(rf"str {B}, \[{B}, {B}, lsl #3\]$")),('ldar',D(rf"ldar {B}, \[{B}\]$")),('bl',D('^bl ([.\\w]+)$')),('mrs_nzcv',D(f'^mrs {B}, nzcv$')),('msr_nzcv',D(f'^msr nzcv, {B}$')),('sub_sp',D(f'sub sp, sp, {H}$')),('add_sp_sp',D(f'add sp, sp, {H}$')),('stp_sp_pre',D(rf'stp {B}, {B}, \[sp, #-(\d+)\]!$')),('ldp_sp_post',D(rf'ldp {B}, {B}, \[sp\], {H}$')),('cbnz',D(f"cbnz {B}, ([.\\w]+)$")),('add_sp',D(f"add {B}, sp, {H}$")),('ldadd',D(rf"ldadd {B}, {B}, \[{B}\]$")),(AS,D(f"add {B}, {B}, {B}, lsr {H}$")),(AT,D(f"sub {B}, {B}, {H}, lsl #12$")),(AU,D(f"mov {B}, {H}$")),(_Q,D(f"mov {B}, {B}$")),('extr',D(f"extr {B}, {B}, {B}, {H}$")),('sbfx',D(f"sbfx {B}, {B}, {H}, {H}$")),('mul',D(f"mul {B}, {B}, {B}$")),('mneg',D(f"mneg {B}, {B}, {B}$")),('ldp_neg',D(rf"ldp {B}, {B}, \[{B}, #-(\d+)\]$")),('stp_neg',D(rf"stp {B}, {B}, \[{B}, #-(\d+)\]$")),('madd',D(f"madd {B}, {B}, {B}, {B}$")),('msub',D(f"msub {B}, {B}, {B}, {B}$")),('udiv',D(f"udiv {B}, {B}, {B}$")),(AV,D(f"lsl {B}, {B}, {B}$")),('bfi_w',D('bfi w(\\d+), w(\\d+), #(\\d+), #(\\d+)$')),(AW,D(rf"ldr {B}, \[{B}, w(\d+), sxtw #3\]$")),(AX,D(rf"ldr {B}, \[{B}, w(\d+), uxtw #3\]$"))]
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
	t=path;CA,A5,CB=AC(t,'lat_');Am=_b1_decode(CA,A5);CC=L.count_kernel_segments(t);An=CC.get('emit_direct_flush',-1);AF=E(1 for A in CB if A=='lat_apply_page');u=A5['apply_end']-A5['apply'];Asa=CC.get('lat_sync_apply',-1);BV=(An-3+2)/4089.;BW=(u+2)/(u//10*8)+(AF+8+Asa)/4089.;CD=random.Random(seed);CE,Cp,_=AC(t,'emit');Cq=[A for A in CE];m,T,A6,Y,Ao={},{},G,G,G;a={AE:[],AG:[],AH:[],Ae:[]};AL=G
	for BX in Ab.ko(t):
		Ap=BX.strip()
		if Ap.startswith(BI):A6=Ap.split()[1];continue
		if Ap.startswith(BJ):A6=G;continue
		D=BX.split('//',1)[0].strip()
		if not D or D.startswith('.')and not D.endswith(w):continue
		if D.endswith(w):
			if Y is not G and Y!=A4:T.setdefault(Y,[]).append(D)
			if Y!=A4:Y=D[:-1]if D[:-1]in(BK,Af,Ag,Ah,AI,BL,A4)else G
			AL=D[:-1]if D[:-1]in a else G
			if D in(BM,BN)and Ao in(Ai,BO):T[Ao]=D
			continue
		if Y is not G:
			T.setdefault(Y,[]).append(D)
			if Y not in(AI,BL,A4)or C(T[Y])>=2:Y=G
		if A6:m.setdefault(A6,[]).append(D);Ao=A6
		if AL:
			a[AL].append(D)
			if D.startswith('b '):AL=G
	AM=T.get(A4,[]);CF=T.get(BK)==['wheel_disp4:']and T.get(Ai)==BM and T.get(BO)==BN and T.get(Af)==['add x2, x2, x26']and T.get(Ag)==['add x2, x2, x26, lsl #1']and T.get(Ah)==['add x2, x2, x16']and T.get(AI)==[Aj,AJ]and AM==[Aj,AJ]and AD not in AM;x=m.get(BP,[]);Aq=m.get(Ai,[]);AN=m.get('emit9_step1',[]);Ar=m.get('emit9_step2',[]);As=m.get('emit9_step3',[]);At=m.get('emit9_last',[]);Edf=m.get('emit_direct_flush',[]);CG=[Aj,AJ];BY=x+Aq+AN+Ar+As+At+CG;BZ=C(x);Ba=BZ+C(Aq);Bb=Ba+C(AN);Bc=Bb+C(Ar);Bd=Bc+C(As);CH=Bd+C(At);Be=C(BY);Au=Be+C(a[AE]);Av=Au+C(a[AG]);Bf=Av+C(a[AH]);Be2=Bf+C(a[Ae]);Aw=BY+a[AE]+a[AG]+a[AH]+a[Ae]+Edf;Ax=C(Aw);Bg=Ax+1;LsBase=C(Aw);Aw_all=Aw+CA;Ax=C(Aw_all);Bg=Ax+1;CI={Af:Ba+4,Ag:Bb+4,Ah:Bc+4,AI:CH,AE:Be,AG:Au,AH:Av,Ae:Bf,'emit_direct_flush':Be2,'.Ledf_dummy':Be2+13,Ak:Ax,Al:Bg};CI.update({k_:LsBase+v_ for k_,v_ in A5.items()});Bh=_b1_decode(Aw_all,CI);J={};n=1<<48;A_=1<<50;B0=1<<46;d=1<<45;y=d+(1<<20);B1=19;J[B0+480]=B1;J[B0+488]=0xcafebabe12345678;Bi=0,1,3,6;o={A:(1<<54)+65536*(A+1)for A in Bi};AyN={A:{}for A in Bi};AzN={A:{}for A in Bi}
	for Bj in Bi:J[n+8*Bj]=o[Bj]+64;J[o[Bj]]=n+8*Bj;J[o[Bj]+24]=Bj
	B2=4294967291&~(7<<23)|1<<23;CK=B2-(1<<32)if B2>>31 else B2;J[d+(CK<<3)&F]=y;J[y+48]=4*Ba;J[y+56]=4*BZ;AO=0;BWK=0;O=V
	try:
		B3=_B1CPU(Bh,J,{});H=B3.x;H[1]=8;H[10]=d;H[16]=24;H[17]=24;H[26]=8;H[27]=8;H[31]=B0;B4=1<<48;CL=0,1,3,6;AQ=8178
		for e in A(AQ):
			for CN in CL:
				Bk=(1+(e*37+CN*13)%4096)if e<4089 else(5001+(e*53+CN*17)%4096);J[A_+8*(e*7+CN)]=B4+Bk
				A1=B4+Bk;AzN[CN][A1]=AzN[CN].get(A1,0)+B1&255
		Bm={};H[23]=AQ-1;exit_ok=V
		for e in A(AQ):
			H[10]=d;H[2]=n-(8 if e==0 else 0);H[5]=A_+8*(e*7-(1 if e==0 else 0));H[6]=4294967291;H[14]=1;H[0]=7 if e==0 else 6;H[23]=H[23]-1&F;B3.N=i(H[23]>>63)
			def _sw_in(cpu):
				nonlocal AO;AO+=1;nid=cpu.x[14]
				if nid not in AyN or cpu.x[28]!=o[nid]+8:raise S('bad node id')
				cpu.m16=AyN[nid]
			def _sw_out(cpu):cpu.m16={}
			ex_=B3.run(0,{Ax,Bg},{CI['apply_page']:_sw_in,CI['.Lla_ret']+1:_sw_out},Bm)
			if ex_!=(Bg if e==AQ-1 else Ax)or B3.N!=i(H[23]>>63):exit_ok=N
		prod_ops=E(v_ for k_,v_ in Bm.items()if k_<LsBase);cons_ops=E(v_ for k_,v_ in Bm.items()if k_>=LsBase)
		CP=exit_ok and k(J[n+8*A]==o[A]+64 and AyN[A]==AzN[A]for A in Bi);O=CF and C(x)==4 and C(Aq)==2 and C(AN)==6 and C(Ar)==6 and C(As)==6 and C(At)==4 and AO==8 and BWK==0 and prod_ops==AQ*27+2+1+8*15 and cons_ops+16*AO<=8*int(4089*1.268)and CP and H[1]==8 and H[31]==B0 and J[B0+488]==0xcafebabe12345678 and k(A[0]!=AK for A in Bh)
		if O:
			CQ=[A.split('//',1)[0].strip()for A in Ab.ko(t)];AS,Bn,B7,AT={},[],N,G
			for D in CQ:
				if not D:continue
				if D=='.altmacro':B7=V;continue
				if D=='.noaltmacro':B7=N;continue
				if not B7:continue
				if D.startswith('.macro '):B8=D[7:].strip().split(G,1);Bo=B8[0];CR=[A.strip()for A in B8[1].split(',')]if C(B8)>1 else[];AT=Bo;AS[Bo]=CR,[];continue
				if D=='.endm':AT=G;continue
				if AT is not G:AS[AT][1].append(D)
				else:Bn.append(D)
			A7={};b=[];p={};Bp={};_mc={};CS={'__builtins__':{}}
			def B9(expr):
				A=expr
				if A in A7:return A7[A]
				if A.isdigit():return R(A)
				B=Bp.get(A)
				if B is G:B=compile(A,'','eval');Bp[A]=B
				return R(C9(B,CS,A7))
			def Bq(ln,env):
				if not env or'\\'not in ln:return ln
				A=ln
				for(B,C)in env.items():A=A.replace(rf"\{B}\()",g(C)).replace(f"\\{B}",g(C))
				return A
			def AU(lines,env):
				O='.if ';J=env;K=lines;E,M=0,C(K)
				while E<M:
					B=K[E];E+=1
					if J and'\\'in B:B=Bq(B,J)
					if not B:continue
					if B.startswith('.set '):P,Q=B[5:].split(',',1);A7[P.strip()]=B9(Q.strip());continue
					if B.startswith(O):
						H=[(B[4:].strip(),[])];F=0
						while E<M:
							D=K[E];E+=1
							if D.startswith(O):F+=1;H[-1][1].append(D)
							elif D=='.endif':
								if F==0:break
								F-=1;H[-1][1].append(D)
							elif F==0 and D.startswith('.elseif '):H.append((D[8:].strip(),[]))
							elif F==0 and D=='.else':H.append(('1',[]))
							else:H[-1][1].append(D)
						for(R,I)in H:
							if B9(Bq(R,J)):AU(I,J);break
						continue
					if B.startswith(BR):
						S=B9(B[6:].strip());I=[];F=0
						while E<M:
							D=K[E];E+=1
							if D.startswith(BR):F+=1;I.append(D)
							elif D=='.endr':
								if F==0:break
								F-=1;I.append(D)
							else:I.append(D)
						for Y in A(S):AU(I,J)
						continue
					if w in B and not B.startswith('.'):
						N,T=B.split(w,1)
						if N.strip()and' 'not in N.strip():
							p[N.strip()]=C(b);B=T.strip()
							if not B:continue
					elif B.endswith(w):p[B[:-1].strip()]=C(b);continue
					L=B.split(G,1)
					if L[0]in AS:
						U,V=AS[L[0]];W=[A.strip()for A in(L[1].split(',')if C(L)>1 else[])];X={B:g(A7[A[1:]])if A.startswith('%')else A for(B,A)in v(U,W)};K_=L[0],tuple(X.items())
						if K_ in _mc:b.extend(_mc[K_]);continue
						n0,p0,a0=C(b),C(p),dict(A7);AU(V,X)
						if C(p)==p0 and A7==a0:_mc[K_]=b[n0:]
						continue
					b.append(B)
			AU(Bn,{})
			def AV(start_idx):
				B=[]
				for D in A(start_idx,C(b)):
					B.append(b[D])
					if b[D]==AJ:break
				return B
			K={};A2=(1<<54)+8
			for AW in A(790):K[n+8*AW]=A2+56+65536*AW;K[A_+8*AW]=(1<<48)+AW+1
			def Br(mode,s_op,bm,r0,Lc):
				E=mode;B=[A for A in A(Lc)if not bm>>(r0+A)%3&1]
				if not B:return B,h(AM)
				if C(B)==1:
					D=B[0]
					if D==0:return B,AV(p[f"e{E}_s0_p0"]+127*s_op)
					return B,AV(p[f"wheel_skip{D}_emit{E}_last"])
				D=B[0];H=[B-A for(A,B)in v(B,B[1:])];G=bin(bm).count('1');F=0 if G==0 else 3 if G==2 else 1 if H[-1]==1 else 2
				if D==0:I=128 if F==0 else 43 if F==3 else 86;return B,AV(p[f"e{E}_s0_p{F}"]+(I-C(B))*s_op)
				return B,AV(p[f"e{E}_s{D}_p{F}_k{C(B)}"])
			for(AX,A8,BA)in((8,5,3),(9,6,4)):
				for P in(0,1,3,7):
					for f in(0,1):
						for Z in(1,2,3,12,128):
							W,Bs=Br(AX,A8,P,f,Z);Bt=h(x)+Bs;CT=C(x);Q=C(Bt);A9={Ak:Q,Al:Q+1}
							for q in Bs:
								if q.startswith('tbnz ')and BS in q:A9[q.rsplit(',',1)[1].strip()]=Q+2
							CU=_b1_decode(Bt,A9);r=f&4294967295&~(7<<23)|P<<23;BB=r-(1<<32)if r>>31 else r;K[d+(BB<<3)&F]=y;K[y+(Z-1)*8]=4*CT;K.update({n+8*AW:A2+56+65536*AW for AW in A(Z)});A3=_B1CPU(CU,K,{});B=A3.x;B[1],B[2],B[5],B[6],B[0],B[14]=8,n,A_,f,Z-1,P;B[10],B[16],B[17],B[23],B[26],B[27]=d,24,24,1,8,8;AA={};A3.run(0,{Q,Q+1},{},AA);BD=[K[A2+56+65536*AW]-(1<<48)-1 for AW in A(Z)if K[n+8*AW]==A2+64+65536*AW];CV=4+(2 if W and W[0]>0 else 0)+(A8*(C(W)-1)+BA if W else 0)+1
							if BD!=W or E(AA.values())!=CV:O=N;break
						if not O:break
					if not O:break
				if not O:break
			if O:
				CW,CX,_=AC(t,'chord_chunk')
				def CY(start_idx):
					B=[]
					for D in A(start_idx,C(b)):
						B.append(b[D])
						if b[D]==AD:break
					return B
				Bu=(0,0,128),(0,1,86),(0,1,85),(1,2,85),(0,3,43),(1,3,43),(2,3,42);Bv=[y+8192*(A+1)for A in A(3)]
				for(AX,A8,BA)in((8,5,3),(9,6,4)):
					CZ={A:CY(p[f"c{AX}_s{A[0]}_p{A[1]}_k{A[2]}"])for A in Bu}
					for P in(0,1,3,7):
						for f in(-5,-4):
							for Z in(129,256,781):
								W=[A for A in A(Z)if not P>>(f+A)%3&1];AY=(Z+127)//128;Bw=Z-128*(AY-1);Ca=(f+128*(AY-1))%3;_,Cb=Br(AX,A8,P,Ca,Bw);X=h(x);Bx=C(X);X.extend(CW);Cc=C(X);X.extend(AM);Cd=C(X);X.extend(Cb);By={}
								for Bz in Bu:By[Bz]=C(X);X.extend(CZ[Bz])
								Q=C(X);A9={BP:0,BT:Bx+CX[BT],Ak:Q,Al:Q+1}
								for q in X:
									if q.startswith('tbnz ')and BS in q:A9[q.rsplit(',',1)[1].strip()]=Q+2
								Ce=_b1_decode(X,A9)
								for B_ in A(3):
									BE=Bv[B_];K[BE+(Z-1)*8]=4*(Cc if P==7 else Bx);K[BE+(Bw-1)*8]=4*Cd
									if P<7:AZ=[A for A in A(128)if not P>>(B_+A)%3&1];Cf=AZ[0];Cg=AZ[-1]-AZ[-2];C0=bin(P).count('1');Ch=0 if C0==0 else 3 if C0==2 else 1 if Cg==1 else 2;K[BE+6248]=4*By[Cf,Ch,C(AZ)]
								for Ci in A(AY):C1=f+128*Ci;r=C1&4294967295&~(7<<23)|P<<23;BB=r-(1<<32)if r>>31 else r;K[d+(BB<<3)&F]=Bv[C1%3]
								K.update({n+8*AW:A2+56+65536*AW for AW in A(Z)});A3=_B1CPU(Ce,K,{});B=A3.x;BF=0 if Z==781 else F;A3.N=i(BF>>63);B[1],B[2],B[5],B[6],B[0],B[14]=8,n,A_,f&4294967295,Z-1,P;B[10],B[16],B[17],B[23],B[26],B[27]=d,24,24,BF,8,8;B[30],B[31]=0xcafebabe12345678,B0;AA={};Cj=A3.run(0,{Q,Q+1},{},AA);BD=[K[A2+56+65536*AW]-(1<<48)-1 for AW in A(Z)if K[n+8*AW]==A2+64+65536*AW];C2=2 if W and W[0]>0 else 0;Ck=8 if P==7 else 7+C2+(AY-1)*(6+C2+21)+(A8*(C(W)-1)+BA if W else 0)+2;Cl=Q if BF==0 else Q+1
								if BD!=W or B[30]!=0xcafebabe12345678 or Cj!=Cl or E(AA.values())>Ck:O=N;break
							if not O:break
						if not O:break
					if not O:break
	except(Ac,S,Ad):O=N
	Aa,C3,BG={},{},{};Cm=1<<44;C4={};s=O
	try:
		for(BH,C5,Cn)in((4089,19,8),(4089,13,72),(4089,11,136),(257,17,8),(64,9,72),(1,15,8),(0,7,8)):
			AB=Cm+Cn;Aa[AB]=BH;Aa[AB+8]=C5
			for Co in A(BH):A1=(1<<40)+CD.randrange(1,512);Aa[AB+56+8*Co]=A1;BG[A1]=BG.get(A1,0)+C5&255
			BU=_B1CPU(Am,Aa,C3);BU.x[28]=AB;BU.run(A5[BQ],j(),{},C4)
			if BU.x[4]!=AB+56+8*BH:s=N
		s=s and C3==BG
	except(Ac,S,Ad):s=N
	C6=E(C4.values());C7=12589;C8=C7*(u+2)/(u//10*8)+7*(AF+34)
	ep,el,_=AC(t,'emit8_epoch_flush');ea,al,_=AC(t,'emit8_apply');el=l(el)
	for k_,v_ in al.items():el[k_]=C(ep)+v_
	ed=_b1_decode(ep+ea,el);em,et={},{}
	at,eb,ec,ew=1<<40,1<<54,(0,0,1,7,8,9,63,64,65,1024,1027,2048,4095,8184,0),17
	es=[{}for _ in A(C(ec))];er=[{}for _ in A(C(ec))]
	for bi,nh in c(ec):
		sp=eb+bi*65536;bp=sp+64;ap=at+8*(37*bi+5);em[sp]=ap;em[sp+24]=bi;em[ap]=bp+8*nh
		for hi in A(nh):sa=(1<<48)+CD.randrange(1,2048);em[bp+8*hi]=sa;er[bi][sa]=er[bi].get(sa,0)+ew&255
	sw=0
	def _in(u):
		nonlocal sw;sw+=1;ni=u.x[14]
		if ni<0 or ni>=C(ec)or u.x[23]!=eb+ni*65536+64 or u.x[28]!=u.x[23]:raise S('bad e8 node')
		u.m16=es[ni]
	def _ou(u):u.m16={}
	u1=_B1CPU(ed,em,{});u1.x[21]=ew;u1.x[23]=eb+64;u1.x[24]=65536;u1.x[25]=eb+64+65536*C(ec);u1.x[26]=4*el['e8_apply_end'];u1.x[27]=4*el['e8_sync_ret']
	u1.run(el['emit8_epoch_flush'],j(),{el['e8_sync_apply']:_in,el['e8_sync_ret']:_ou},et)
	e8_ok=es==er and sw==E(1 for x in ec if x>0)and E(et.values())+16*sw<=C(ec)*7.+sw*38.5+E(ec)*1.251+3. and k(em[eb+bi*65536]==at+8*(37*bi+5)and em[at+8*(37*bi+5)]==eb+bi*65536+64 for bi in A(C(ec)))
	e2,t2={eb:at,at:eb+64,eb+65536:at+40,at+40:eb+65536+64},{};u2=_B1CPU(ed,e2,{});u2.x[23]=eb+64;u2.x[24]=65536;u2.x[25]=eb+64+131072;u2.x[26]=4*el['e8_apply_end'];u2.x[27]=4*el['e8_sync_ret'];u2.run(el['emit8_epoch_flush'],j(),{},t2)
	e8_empty_ops=(E(t2.values())-3)/2.;e8_body=el['e8_apply_end']-el['e8_apply'];e8_bulk=(e8_body+2)/(e8_body//10*8)
	lp,ll,_=AC(t,'emit8_lazy_flush');ll=l(ll);ll.update({k:C(lp)+v for k,v in el.items()})
	ld=_b1_decode(lp+ep+ea,ll);lm,lt={},{};ls=[{}for _ in A(C(ec))];el_=(0,0,1,7,8,9,63,64,65,1024,2039,2040,4095,8183,0);rl=[{}for _ in el_]
	for bi,nh in c(el_):
		sp=eb+bi*65536;bp=sp+64;ap=at+8*(37*bi+5);lm[sp]=ap;lm[sp+24]=bi;lm[ap]=bp+8*nh
		for hi in A(nh):sa=(1<<48)+CD.randrange(1,2048);lm[bp+8*hi]=sa;rl[bi][sa]=rl[bi].get(sa,0)+ew&255
	lw=[0]
	def _li(u):
		lw[0]+=1;ni=u.x[14]
		if ni<0 or ni>=C(ec)or u.x[23]!=eb+ni*65536+64 or u.x[28]!=u.x[23]:raise S('e8l')
		u.m16=ls[ni]
	u3=_B1CPU(ld,lm,{});u3.x[15]=0xC000;u3.x[21]=ew;u3.x[23]=eb+64;u3.x[24]=65536;u3.x[25]=eb+64+65536*C(ec);u3.x[26]=4*ll['e8_apply_end'];u3.x[27]=4*ll['e8_sync_ret'];hk={ll['e8_sync_apply']:_li,ll['e8_sync_ret']:_ou}
	u3.run(ll['emit8_lazy_flush'],j(),hk,lt);w1=lw[0];f1=E(x for x in el_ if x>=2040)
	m1=w1==E(x>=2040 for x in el_)and E(lt.values())+16*w1<=C(el_)*7.+w1*39.5+f1*1.251+3. and k(lm[at+8*(37*bi+5)]==eb+bi*65536+64+(0 if nh>=2040 else 8*nh)for bi,nh in c(el_))
	u3.x[23]=eb+64;u3.x[25]=eb+64+65536*C(ec);u3.run(ll['emit8_epoch_flush'],j(),hk,lt);e8_ok=e8_ok and m1 and ls==rl and lw[0]==E(x>0 for x in el_)
	m_ok=V;g6=L._E8_G;Rc=[[0.]*6 for _ in A(6)]
	for i_ in A(6):
		for j_ in A(i_,6):s_=g6[i_][j_]-E(Rc[k_][i_]*Rc[k_][j_]for k_ in A(i_));Rc[i_][j_]=math.sqrt(s_)if i_==j_ else s_/Rc[i_][i_]
	pts=[];vv=[0]*6
	def fp(ix,rm):
		of=E(Rc[ix][j_]*vv[j_]for j_ in A(ix+1,6));ri=Rc[ix][ix];hw=math.sqrt(max(0.,rm))/ri;ct=-of/ri
		for x_ in A(math.ceil(ct-hw-1e-9),math.floor(ct+hw+1e-9)+1):
			vv[ix]=x_;dd=ri*x_+of;nr=rm-dd*dd
			if nr>=-1e-9:
				if ix==0:
					if E(vv[a1]*g6[a1][a2]*vv[a2]for a1 in A(6)for a2 in A(6))<=42.25+1e-12:pts.append(tuple(vv))
				else:fp(ix-1,max(0.,nr))
	fp(5,(6.5*(1.+1e-9))**2)
	if(4,-1,-1,-1,0,-1)not in pts or C(pts)!=3495:m_ok=N
	def zkt(pp,rt):
		i3=pow(3,-1,pp);pw=[1]
		for _ in A(5):pw.append(pw[-1]*rt%pp)
		return[E(M.ZK_NUM[a_][b_]*pw[b_]for b_ in A(6))*i3%pp for a_ in A(6)]
	r2_65=math.ceil(42.25*Ab.G_SC)
	for pp in(107,379,419):
		Rs=L.Y(pp);mv=[];mx=[]
		for r_ in Rs:
			Dm=L._cert_fiber_D(pp,r_);T_=zkt(pp,r_)
			if Dm is G:m_ok=N;break
			mv.append(L.m_gs_ell_dp(Dm,[r2_65],K=24,G=512)[0]);cs={}
			for v_ in pts:rv=E(v_[b_]*T_[b_]for b_ in A(6))%pp;cs[rv]=cs.get(rv,0)+1
			mx.append(max(cs.values()))
		if(pp==107 and C({L._eval_poly(M.W_COEFFS,r_,pp)for r_ in Rs})<2)or any(a>b for a,b in v(mx,mv)):m_ok=N
	q12=M.build_exact_int_geom(M.load_data()[L.EL])[0];_,p12,_,K12,_,_,_=L.ht_orbit(1,0,0,L.EMIT8_P_MIN|1,1<<38,q12);r12=L.ht_orbit._last_rt
	T12=zkt(p12,r12);s12=-((M.U_BN254+1)%p12*L._eval_poly(M.W_COEFFS,r12,p12)+2)%p12;e12=L._sqrt_mod(pow(s12,-1,p12),p12)if s12 else-1
	fok=r12 in L.Y(p12)and e12>0 and any(k((E(rw[b_]*T12[b_]for b_ in A(6))-z12*E(rw[6+b_]*T12[b_]for b_ in A(6)))%p12==0 for rw in K12)for z12 in(e12,p12-e12))and L._cert_fiber_D(p12,r12)is not G
	L.e8_orbit_flush_ir(p12,r12)
	D_hx=[x*100**i_ for i_,x in c((4,4,3,300,30000,3000000,300000000))]
	if not fok or(p12,r12)not in L._E8_FL_C or L._E8_R2[0]*200<201*Ab.B2 or any(x<7 for x in L.m_gs_ell_dp(D_hx,[100,101],K=24,G=512)):m_ok=N
	_w_app=.68*1.251+.32*1.268;s=i(s and e8_ok and m_ok and e8_empty_ops==7. and e8_body==2560 and e8_bulk<=1.251 and An==16 and Asa==28 and AF==11 and u==1280 and BV<=.008 and BW+.004<=1.268 and _w_app<=M.C_LAT_APPLY and C6<=C8 and k(A[0]!=AK for A in Am));return l(ok=s,emit9_e2e_ok=O,emit8_e2e_ok=i(e8_ok),m_gs_ell_exhaustive_ok=i(m_ok),e8_empty_ops=e8_empty_ops,e8_bulk_ir=I(e8_bulk,6),nzcv_final_row_flush_ok=i(O),emit9_flushes=AO,emit9_ops=C(AN),emit_direct_flush_ops=An,flush_ir_per_rec=I(BV,6),apply_page_ops=AF,apply_body_ops=u,apply_ir_per_rec=I(BW,6),c_lat_apply_budget=M.C_LAT_APPLY,pages_tested=7,recs_tested=C7,executed_ir=C6,charged_ir=I(C8,2))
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
		if A[0]in(U,W,Z,a,b,_G,'cbnz','bl'):D.append(A[:-1]+(F[A[-1]],))
		else:D.append(A)
	return D
class _B1CPU:
	def __init__(A,P,m8,m16):A.P,A.x,A.m8,A.m16,A.Z,A.C,A.N=P,[0]*32,m8,m16,N,N,N
	def run(E,pc,stop,hook,tally):
		N=tally;I=pc;c,B,D,L=E.P,E.x,E.m8,E.m16
		while V:
			if I in stop:return I
			if I in hook:hook[I](E);L=E.m16
			A=c[I];C=A[0];H=I+1;N[I]=N.get(I,0)+1
			if C==e:B[A[1]]=D[B[A[3]]];B[A[2]]=D[B[A[3]]+8];B[A[3]]=B[A[3]]+A[4]&F
			elif C==f:B[A[1]]=D[B[A[3]]];B[A[2]]=D[B[A[3]]+8]
			elif C==m:D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]];B[A[3]]=B[A[3]]+A[4]&F
			elif C==_J:B[A[3]]=B[A[3]]-A[4]&F;D[B[A[3]]]=B[A[1]];D[B[A[3]]+8]=B[A[2]]
			elif C==_K:B[A[2]]=B[A[2]]-A[3]&F;D[B[A[2]]]=B[A[1]]
			elif C=='ld64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid ld64b')
				for G in range(8):B[A[1]+G]=D[J+8*G]
			elif C=='st64b':
				J=B[A[2]]
				if J&63 or A[1]&1 or A[1]>22 or A[1]<=A[2]<A[1]+8:raise S('misaligned or invalid st64b')
				for G in range(8):D[J+8*G]=B[A[1]+G]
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
				R,T=(B[A[2]],B[A[3]])if C==O else(B[A[2]],A[3])if C==_D else(B[A[1]],A[2])if C==P else(B[A[1]],B[A[2]]);M=R-T&F;E.Z,E.C,E.N=M==0,R>=T,i(M>>63)
				if C in(O,_D):B[A[1]]=M
			elif C=='tst':M=B[A[1]]&B[A[2]];E.Z=M==0;E.N=i(M>>63);E.C=N
			elif C==A9:B[A[1]]=B[A[2]]if E.C else B[A[3]]
			elif C==_M:B[A[1]]=B[A[2]]if E.C and not E.Z else B[A[3]]
			elif C in(Q,_N):B[A[1]]=B[A[2]]&A[3]
			elif C=='and_reg':B[A[1]]=B[A[2]]&B[A[3]]
			elif C=='orr_reg':B[A[1]]=B[A[2]]|B[A[3]]
			elif C=='lsr':B[A[1]]=B[A[2]]>>A[3]
			elif C=='ubfx':B[A[1]]=B[A[2]]>>A[3]&(1<<A[4])-1
			elif C==U:B[A[1]]=4*A[2]
			elif C=='blr':
				if B[A[1]]&3:raise S('misaligned blr')
				B[30]=4*H;H=B[A[1]]>>2
			elif C=='br':
				if B[A[1]]&3:raise S('misaligned br')
				H=B[A[1]]>>2
			elif C==W:H=A[1]
			elif C==AD:
				if B[30]==0:return
				if B[30]&3:raise S('misaligned ret')
				H=B[30]>>2
			elif C==_G:
				if B[A[1]]==0:H=A[2]
			elif C==Z:
				if not B[A[1]]>>A[2]&1:H=A[3]
			elif C==a:
				if B[A[1]]>>A[2]&1:H=A[3]
			elif C==b:
				d={'eq':E.Z,'ne':not E.Z,'hi':E.C and not E.Z,'lo':not E.C,'ls':not E.C or E.Z,'hs':E.C,'pl':not E.N}[A[1]]
				if d:H=A[2]
			elif C==AA:
				K=B[A[2]]
				if K&1:raise S('unaligned staddh')
				L[K]=L.get(K,0)+(B[A[1]]&65535)&65535
			elif C==AB:K=B[A[2]];L[K]=L.get(K,0)+(B[A[1]]&255)&255
			elif C==AL:B[A[1]]=D[B[31]+A[3]&F];B[A[2]]=D[B[31]+A[3]+8&F]
			elif C==AM:D[B[31]+A[3]&F]=B[A[1]];D[B[31]+A[3]+8&F]=B[A[2]]
			elif C==AN:B[A[1]]=D[B[A[3]]+A[4]];B[A[2]]=D[B[A[3]]+A[4]+8]
			elif C==AO:B[A[1]]=D[B[A[2]]+A[3]&F]
			elif C=='ldr':B[A[1]]=D[B[A[2]]]
			elif C==AP:B[A[1]]=D[B[A[2]]+(B[A[3]]<<3)&F]
			elif C==AQ:B[A[1]]=D[B[31]+A[2]&F]
			elif C==AR:D[B[31]+A[2]&F]=B[A[1]]
			elif C==_O:D[B[A[2]]+A[3]&F]=B[A[1]]
			elif C=='str_neg':D[B[A[2]]-A[3]&F]=B[A[1]]
			elif C=='ldur_neg':B[A[1]]=D[B[A[2]]-A[3]&F]
			elif C==_P:D[B[A[1]]+A[2]&F]=0
			elif C=='str':D[B[A[2]]]=B[A[1]]
			elif C=='str_lsl3':D[B[A[2]]+(B[A[3]]<<3)&F]=B[A[1]]
			elif C=='ldar':B[A[1]]=D[B[A[2]]]
			elif C=='bl':B[30]=4*H;H=A[1]
			elif C=='sub_sp':B[31]=B[31]-A[1]&F
			elif C=='add_sp_sp':B[31]=B[31]+A[1]&F
			elif C=='stp_sp_pre':B[31]=B[31]-A[3]&F;D[B[31]]=B[A[1]];D[B[31]+8]=B[A[2]]
			elif C=='ldp_sp_post':B[A[1]]=D[B[31]];B[A[2]]=D[B[31]+8];B[31]=B[31]+A[3]&F
			elif C=='mrs_nzcv':B[A[1]]=(int(E.N)<<31)|(int(E.Z)<<30)|(int(E.C)<<29)
			elif C=='msr_nzcv':v_=B[A[1]];E.N=bool((v_>>31)&1);E.Z=bool((v_>>30)&1);E.C=bool((v_>>29)&1)
			elif C=='cbnz':
				if B[A[1]]!=0:H=A[2]
			elif C=='add_sp':B[A[1]]=B[31]+A[2]&F
			elif C=='ldadd':J=B[A[3]];X=D[J];D[J]=X+B[A[1]]&F;B[A[2]]=X
			elif C==AS:B[A[1]]=B[A[2]]+(B[A[3]]>>A[4])&F
			elif C==AT:B[A[1]]=B[A[2]]-(A[3]<<12)&F
			elif C==AU:B[A[1]]=A[2]&F
			elif C==_Q:B[A[1]]=B[A[2]]&F
			elif C=='extr':B[A[1]]=(B[A[2]]<<64|B[A[3]])>>A[4]&F
			elif C=='sbfx':G=B[A[2]]>>A[3]&(1<<A[4])-1;B[A[1]]=G-(1<<A[4])&F if G>>A[4]-1 else G
			elif C=='mul':B[A[1]]=B[A[2]]*B[A[3]]&F
			elif C=='mneg':B[A[1]]=(-B[A[2]]*B[A[3]])&F
			elif C=='ldp_neg':B[A[1]]=D[B[A[3]]-A[4]&F];B[A[2]]=D[B[A[3]]-A[4]+8&F]
			elif C=='stp_neg':D[B[A[3]]-A[4]&F]=B[A[1]];D[B[A[3]]-A[4]+8&F]=B[A[2]]
			elif C=='madd':B[A[1]]=B[A[2]]*B[A[3]]+B[A[4]]&F
			elif C=='msub':B[A[1]]=B[A[4]]-B[A[2]]*B[A[3]]&F
			elif C=='udiv':B[A[1]]=B[A[2]]//B[A[3]]if B[A[3]]else 0
			elif C==AV:B[A[1]]=B[A[2]]<<(B[A[3]]&63)&F
			elif C=='bfi_w':Y=(1<<A[4])-1<<A[3];B[A[1]]=(B[A[1]]&~Y|B[A[2]]<<A[3]&Y)&4294967295
			elif C==AW:G=B[A[3]]&4294967295;B[A[1]]=D[B[A[2]]+((G-(1<<32)if G>>31 else G)<<3)&F]
			elif C==AX:B[A[1]]=D[B[A[2]]+((B[A[3]]&4294967295)<<3)&F]
			else:raise S('instruction outside the executed set: '+g(A[1]))
			I=H
def CQ(path,seed=20261124,NA=2000,shards=(((7,13),45,8,256),((61,89),94,16,8)),nstreams=3):
	a,b=nstreams,NA;Ai,H,Aj=As(path);u=_b1_decode(Ai,H);J={}
	for AH in Aj:J[AH]=J.get(AH,0)+1
	d=H[_R]-H[_H];Ar=(d+2)/(d//10*8);AI=J[AY]+J['b1_sync_apply']+7+2.62;K=random.Random(seed);B={};A3=[{}for _ in A(a)];p=[{}for _ in A(a)];AM=1<<48
	G=[1+i_*b//4 for i_ in A(4)]+[b+1];AN={x:E(1<<i_ for i_ in A(3)if K.random()<1/3)for x in A(1,b+1)}
	F=l(rows=0,empty_rows=0,entries=0,lines=0,pages=0,switches=0);W,Ao,Aw,A4,CU=1<<56,1<<54,(1<<53)+(1<<30),1<<53,1<<52;A5={};q=0;e=V
	try:
		for(ps,AS,nw,O)in shards:
			f=O*8;A8=32*f;sp=[]
			for pi_,L_ in c(ps):
				Ax={x:K.randrange(L_)for x in A(1,b+1)};A9={}
				for P_ in A(1,b+1):A9.setdefault(Ax[P_],[]).append(P_)
				Op=Ao;Ao+=((L_+1)*A8+4095)&~4095
				for g_ in A(L_+1):
					for AT in A(8):
						W=W+63&~63
						for Q_ in A(4):
							r=Op+g_*A8+(4*AT+Q_)*f
							if g_==L_:B[r]=W;continue
							AU=[x for x in A9.get(g_,())if G[Q_]<=x<G[Q_+1]and not AN[x]&AT];Z=O-1 if Q_==3 else O;AA=-(-(G[Q_+1]-G[Q_])//Z)
							for AV in A(Z):B[r+8*AV]=W+8*bisect_left(AU,G[Q_]+AV*AA)
							if Q_==0 and B[r]&63:raise S('unaligned b1 list start')
							for P_ in AU:B[W]=AM+P_;W+=8
							if Q_==3:B[r+8*Z]=W
				AB=[K.randrange(L_)for _ in A(6)];AW=Aw;Aw+=64
				for(Ay,Az)in c(AB):B[AW+8*Ay]=Az
				B[CU+32*pi_+16]=L_*A8;B[CU+32*pi_+24]=Op;sp.append((L_,A9,AB,AW))
			for AD in A(nw):
				AX=K.randrange(1,25);AE=[K.randrange(-559,560-AX)]+[K.randrange(-510,511)for _ in A(5)];h_=A4+32*AD;pk=lambda vs:E((x&65535)<<16*i_ for(i_,x)in c(vs));B[h_]=pk(AE[:4]);B[h_+8]=pk(AE[4:])
				for pi_,(L_,A9,AB,AW)in c(sp):ci=_B1CPU(u,B,{});D_=ci.x;D_[1],D_[2],D_[5],D_[6],D_[7],D_[20],D_[30]=h_,AW,L_,A8.bit_length()-1,L_*(6<<15),CU+32*pi_,0;ci.run(H[A1],j(),{},A5);F['lines']+=1
				for AZ in A(AX):
					if AZ==0 and O==256:m_,M_,t_=0,3,O-1
					else:m_,M_=E(1<<i_ for i_ in A(3)if K.random()<1/3),K.randrange(4);t_=K.randrange(1,(O-1 if M_==3 else O)+1)
					AF=K.randrange(a);x3=4*m_*f;x4=(4*m_+M_)*f+8*t_;q=X(q,x3);cr=_B1CPU(u,B,A3[AF]);D_=cr.x;D_[13],D_[14],D_[20],D_[27],D_[29],D_[30]=x3,x4,CU,CU+32*C(sp),AS,0;cr.run(H[AY],j(),{},A5);F['switches']+=1
					for(L_,A9,AB,AW)in sp:
						g_=(E(x*y for(x,y)in v(AE,AB))+AZ*AB[0])%L_;Z=O-1 if M_==3 else O;AA=-(-(G[M_+1]-G[M_])//Z);B1=G[M_]+(t_*AA if t_<Z else G[M_+1]-G[M_]);AG=0
						for P_ in A9.get(g_,()):
							if not AN[P_]&m_ and P_<B1 and P_<G[M_+1]:Aa=AM+P_;p[AF][Aa]=p[AF].get(Aa,0)+AS&255;AG+=1
						F[_B]+=1;F[A0]+=AG;F[_I]+=AG==0
		e=A3==p
	except(Ac,S,Ad):e=N
	Ae=E(A5.values())+64*F['switches'];Ag=F[_B]*M.C_B1_ROW+F[A0]*M.C_HIT_LO+F['lines']*(J[A1]+1)+64*F['switches']
	e=i(e and Ae<=Ag and J[AY]==16 and J['b1_sync_apply']==7 and J[A1]+1<=64 and d==2560 and Ar<=M.C_HIT_LO and AI<=M.C_B1_ROW and q>=1<<15 and k(x[0]!=AK for x in u))
	return l(ok=e,cells=E(C(x)for x in p),stats=F,seg_counts=J,row_static=I(AI,2),c_hit_lo_exact=I(Ar,6),switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1=V,exec_ir=Ae,charged_ir=I(Ag,2))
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
	AB,e,d,O='real_entries',path,'b1c_row',nstreams;AN,G,AF=AC(e,'b1c_');gd=_b1_decode(AN,G);H={}
	for z_ in AF:H[z_]=H.get(z_,0)+1
	A0_=G['b1c_apply_end']-G['b1c_apply'];A1=(A0_+2)/(A0_//10*8);A2=H[d]+7+2.62;T_=random.Random(seed);B={};a=[{}for _ in A(O)];n_=[{}for _ in A(O)];b,Q_,oc,CU=1<<48,1<<56,1<<54,1<<52;p={};F=l(rows=0,empty_rows=0,real_entries=0,pad_entries=0,pages=0,switches=0);W=V
	try:
		sp=[]
		for pi_,K_ in c(primes):
			r={}
			for x in A(1,NA+1):r.setdefault(T_.randrange(K_),[]).append(x)
			op=oc;oc+=(16*K_+4095)&~4095
			for A6 in A(K_):
				Q_=Q_+63&~63;B[op+16*A6]=Q_;J_=r.get(A6,())
				for x in J_:B[Q_]=b+x;Q_+=8
				B[op+16*A6+8]=Q_
			B[CU+32*pi_+16]=16*K_;B[CU+32*pi_+24]=op;sp.append((K_,r))
		for _ in A(12):
			t_=T_.randrange(5,25);st=[]
			for pi_,(K_,r)in c(sp):c_=T_.randrange(K_);u_=T_.randrange(1,K_);B[CU+32*pi_]=16*((c_-u_)%K_);B[CU+32*pi_+8]=16*u_;st.append([c_,u_])
			for _ in A(t_):
				Y_=T_.randrange(O);s=_B1CPU(gd,B,a[Y_]);D_=s.x;D_[20],D_[27],D_[26],D_[28],D_[29],D_[30]=CU,CU+32*C(sp),4*G['b1c_sync_ret'],4*G['b1c_apply_end'],19,0;s.run(G[d],j(),{},p);F['switches']+=1
				for pi_,(K_,r)in c(sp):
					c_,u_=st[pi_];J_=r.get(c_,())
					for x in J_:A7=b+x;n_[Y_][A7]=n_[Y_].get(A7,0)+19&255
					F[_B]+=1;F[_I]+=C(J_)==0;F[AB]+=C(J_);st[pi_][0]=(c_+u_)%K_
		W=a==n_
	except(Ac,S,Ad):W=N
	A8=E(p.values())+64*F['switches'];AA=F[_B]*M.C_B1C_ROW+F[AB]*M.C_HIT_LO+64*F['switches']
	W=i(W and F[_I]>0 and H[d]==16 and A0_==2560 and A1<=M.C_HIT_LO and A2<=M.C_B1C_ROW and A8<=AA and k(x[0]!=AK for x in gd))
	return l(ok=W,stats=F,b1c_row_ops=H[d],c_hit_exact=I(A1,6),c_b1c_row_avg=I(A2,4),c_b1c_row_wc=I(A2,4),c_b1c_row_budget=M.C_B1C_ROW,switch_allow=.0,outer_switch_ops=64,hooks_used=0,direct_apply_b1c=V,exec_ir=A8,charged_ir=I(AA,2))
def _ht_load(raw):
	import json,lzma,boot_dp as _BD;S,Y,K=lzma.decompress(_BD._b94d(raw)).partition(b'\n');F=json.loads(S);H,G,I,L,O=F['R'],F['G'],F['kw'],F['stw'],F['iuw'];M=C(I);B=0;J=H*M;D=H*G;T=[R.from_bytes(K[B+A:B+A+L],'little')for A in A(0,J*L,L)];B+=J*L;P=[]
	for N in A(M):U=[K[B+A*D:B+A*D+D]for A in A(I[N])];B+=I[N]*D;P.append([E(U[A][B]<<8*(I[N]-1-A)for A in A(I[N]))for B in A(D)])
	V=K[B:B+J*G];B+=J*G;D=J*G;W=[K[B+A*D:B+A*D+D]for A in A(O)];X=[E(W[A][B]<<8*(O-1-A)for A in A(O))+F['iu0']for B in A(D)];return{d:F[d],'runs':[[[F['M'][B],T[C*M+B],[[P[B][C*G+A],V[(B*H+C)*G+A],X[(B*H+C)*G+A]]for A in A(G)]]for B in A(M)]for C in A(H)]}
def verify_ht_pool(lat,extrap_factor=G):
	W=extrap_factor;H=lat;import json,lzma,base64;X=_ht_load((Path(__file__).resolve().parent/'ht_pool.b94').read_bytes());B,K=X['runs'],X[d];Z=H['prod_256orb_run'];s=H['prod_256orb_strata_ht'];t=B[Z-1];P=0
	for(u,((L,N,a),(w,x,b)))in c(v(t,s)):
		if L!=w or(C(b)==C(a)and N!=x)or C(b)>C(a):P+=1;continue
		for((y,z,A0),(A1,A2,A3))in v(a[:C(b)],b):
			if K[u]+2*y!=A1 or z!=A2 or T(A0-A3*1e6)>J:P+=1
	D=8*C(B);e=[(B[0][A][0],E(B[A][1]for B in B),[(K[A]+2*C,D,E/1e6)for B in B for(C,D,E)in B[A][2]])for A in A(C(K))];f=S=Y
	for(L,N,Q)in e:F=L*(D-J)/(N-J);f+=F*E(B*C/A for(A,B,C)in Q)/D;S+=F*E(B/A for(A,B,C)in Q)/D
	R=f/S;g=Y
	for(L,N,Q)in e:F=L*(D-J)/(N-J);h=[B/A*(C-R)for(A,B,C)in Q];U=E(h)/D;A4=E((A-U)**2 for A in h)/(D-1);i=F*F/(D-2.);g+=(F*F+i)*(A4/D)+i*U*U
	V=sqrt(g)/S;O=W if W is not G else H['prod_256orb_extrap_factor'];j=H['prod_256orb_gauss_wmean_ht_ir'];m=H['prod_256orb_gauss_se_strat_ir'];n=j+3.*m;A5=O*(R+3.*V);o=R+(O-J)*n+O*3.*V
	def A6(strata,Kd):
		I=strata;A=Kd;K=D=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);K+=B*E(B*C/A for(A,B,C)in C)/A;D+=B*E(B/A for(A,B,C)in C)/A
		L=K/D;M=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);N=[B/A*(C-L)for(A,B,C)in C];H=E(N)/A;M+=(B*B+B*B/(A-2.))*(E((A-H)**2 for A in N)/(A-1)/A)+B*B/(A-2.)*H*H
		return L,sqrt(M)/D
	p=[];q=[]
	for A7 in B:r,A8=A6([(B,C,[(K[A]+2*B,C,D/1e6)for(B,C,D)in D])for(A,(B,C,D))in c(A7)],8);p.append(I(r,3));q.append(I(O*(r+3.*A8),3))
	A9=P==0 and o<=M.C_LAT_LEAF and C(B)==16 and k(C(A)==32 for A in B);return l(ok=A9,runs=C(B),orbits=E(C(B[D][2])for B in B for D in A(C(K))),replay_run=Z,replay_errs=P,pooled_R=I(R,4),pooled_SE=I(V,4),extrap_factor=O,live_gauss_wmean=I(j,4),live_gauss_se=I(m,4),live_gauss_ub=I(n,4),pooled_bound_uniform_103=I(A5,4),pooled_bound=I(o,4),c_lat_leaf=M.C_LAT_LEAF,per_run_R=p,per_run_bound_uniform_103=q)
def verify_fb_swap(d):
	import re;p=d+'/kernels_v32.s';s3=Ab.ko(p).read();sg=lambda n:re.search(rf'//@seg {n}\n(.*?)//@end',s3,re.S).group(1)
	e1,f1,ed,b2,b3,k0=sg('emit9_step1'),sg('emit_fl_s1'),sg('emit_direct_flush'),sg('body_2'),sg('body_3'),sg('k0_body')
	cf='#416'not in b2 and'[x17]'not in b2 and'mov x1, #8'in b3 and not re.search(r'\b[xw]1,',b2+k0)and'ldr x8'not in e1 and'ldadd x1, x0, [x2]'in e1 and'b emit_direct_flush'in f1 and'bl lat_sync_apply'in ed and'wfe'not in s3 and'ldaxr'not in s3
	ln=lambda s:[z.strip()for z in s.splitlines()if z.strip()and not z.strip().endswith(':')]
	li=ln(e1)+['b .Ld']+ln(f1+ed);la,ll,_=AC(p,'lat_');lb=C(li);lp=lb+C(la);fl={'.Lcont_s1':4,'.Lfl_s1':7,'emit_direct_flush':9,'.Ledf_dummy':22,'.Ld':lp};fl.update({k_:lb+v_ for k_,v_ in ll.items()});lc=_b1_decode(li+la,fl)
	JM={};K0,B0,S1,SP=1<<48,1<<50,1<<54,1<<46;S2=S1+65536;JM[SP+480]=19;JM[SP+488]=0xcafebabe12345678;SC={1:{},2:{}};O2={1:{},2:{}}
	for ix,sl,ka in((1,S1,K0),(2,S2,K0+8)):
		JM[ka]=sl+64+4087*8;JM[sl]=ka;JM[sl+24]=ix
		for q_ in A(4087):va=K0+ix*10000+q_;JM[sl+64+8*q_]=va;O2[ix][va]=19
	for ix,ka in((1,K0),(2,K0+8)):
		for q_ in A(3):JM[B0+8*q_]=K0+ix*10000+4087+q_
		O2[ix][K0+ix*10000+4087]=19;O2[ix][K0+ix*10000+4088]=19
		for q_ in A(3):
			cp=_B1CPU(lc,JM,{});cp.x[1]=8;cp.x[2]=ka;cp.x[5]=B0+8*q_;cp.x[26]=8;cp.x[27]=8;cp.x[31]=SP;cp.x[30]=0x12345678
			def _in(u):
				if u.x[14]!=ix or u.x[28]!=(S1 if ix==1 else S2)+8:raise S('bad fb node')
				u.m16=SC[u.x[14]]
			def _ou(u):u.m16={}
			cp.run(0,{lp},{fl['apply_page']:_in,fl['.Lla_ret']+1:_ou},{})
			if q_==1 and(JM[ka]!=(S1 if ix==1 else S2)+64 or cp.x[2]!=ka+8 or cp.x[30]!=0x12345678 or cp.x[31]!=SP):cf=N
	if JM[K0]!=S1+72 or JM[K0+8]!=S2+72:cf=N
	el=sg('emit9_last');fl_=re.search(r'\.Lfl_last:\n(.*?b emit_direct_flush)',s3,re.S).group(1)
	l2=ln(el)+['b.pl .Lk0_top','b .Ltop_2']+ln(fl_+ed);b2_=C(l2);lk=b2_+C(la);lt=lk+1;f2={'.Lcont_last':4,'.Lfl_last':6,'emit_direct_flush':8,'.Ledf_dummy':21,'.Lk0_top':lk,'.Ltop_2':lt};f2.update({k_:b2_+v_ for k_,v_ in ll.items()});c2=_b1_decode(l2+la,f2)
	for nf,wp in((V,lt),(N,lk)):
		JM[K0]=S1+64+4088*8;JM[B0]=K0+14088;S3={}
		u2=_B1CPU(c2,JM,{});u2.x[1]=8;u2.x[2]=K0;u2.x[5]=B0;u2.x[31]=SP;u2.x[30]=0x12345678;u2.N=nf;u2.Z=N;u2.C=not nf
		def _i2(u):u.m16=S3
		def _o2(u):u.m16={}
		r2=u2.run(0,{lk,lt},{f2['apply_page']:_i2,f2['.Lla_ret']+1:_o2},{})
		if r2!=wp or u2.N!=nf or JM[K0]!=S1+64 or u2.x[30]!=0x12345678 or u2.x[31]!=SP or JM[SP+488]!=0xcafebabe12345678 or S3.get(K0+14088)!=19:cf=N
	return i(cf and SC[1]==O2[1]and SC[2]==O2[2]and JM[S1+64]==K0+14089 and JM[S2+64]==K0+24089)

def verify_v54_kernels(kp,full=False):
	import re as R,random as N,model_bn254_v6 as M
	src=open(kp,encoding='ascii').read();Q=(1<<64)-1;x18=not R.search(r'\b[xw]18\b','\n'.join(l.split('//',1)[0]for l in src.splitlines()))
	def ps(nm):
		on=False;w=[]
		for l in src.splitlines():
			s=l.split('//',1)[0].strip()
			if l.strip()==f'//@seg {nm}':on=True;continue
			if on and l.strip()=='//@end':break
			if on and s and not s.startswith('.global'):w.append(s)
		def ex(ls):
			o=[];i=0
			while i<len(ls):
				s=ls[i]
				if s.startswith('.rept '):
					c=int(s.split()[1]);d=1;j=i+1;b=[]
					while j<len(ls):
						if ls[j].startswith('.rept '):d+=1
						elif ls[j]=='.endr':
							d-=1
							if d==0:break
						b.append(ls[j]);j+=1
					o.extend(ex(b)*c);i=j+1
				else:o.append(s);i+=1
			return o
		rg_=lambda n:32 if n=='xzr'else 31 if n=='sp'else int(n[1:]);im_=lambda t:int(t.lstrip('#'),0);ins,lb=[],{}
		for s in ex(w):
			if s.endswith(':'):lb[s[:-1]]=len(ins)
			else:ins.append(s)
		ci=[];bo=('and','orr','lsr','lsl','mul','umulh')
		for s in ins:
			op=s.split()[0];rs=s[len(op):].strip();p=[x.strip()for x in rs.split(',')]
			if op=='ret':ci.append((0,))
			elif op=='bl':ci.append((1,lb[rs]))
			elif op=='b':ci.append((2,lb[rs]))
			elif op.startswith('b.'):ci.append((3,op[2:],lb[rs]))
			elif op in('cbz','cbnz'):ci.append((4+(op=='cbnz'),rg_(p[0]),lb[p[1]]))
			elif op in('clz','rbit'):ci.append((6+(op=='rbit'),rg_(p[0]),rg_(p[1])))
			elif op=='blr':ci.append((8,))
			elif op=='mov':ci.append((9,rg_(p[0]),p[1][0]=='#',im_(p[1])if p[1][0]=='#'else rg_(p[1])))
			elif op=='add':ci.append((10,rg_(p[0]),rg_(p[1]),rg_(p[2]),im_(p[3][4:]))if len(p)==4 else(11 if p[2][0]=='#'else 12,rg_(p[0]),rg_(p[1]),im_(p[2])if p[2][0]=='#'else rg_(p[2])))
			elif op in('adds','adc','adcs'):ci.append((13,0 if op=='adds'else 1 if op=='adc'else 2,rg_(p[0]),rg_(p[1]),p[2][0]=='#',im_(p[2])if p[2][0]=='#'else rg_(p[2])))
			elif op in('sub','subs','cmp'):d,a,b=(32,p[0],p[1])if op=='cmp'else(rg_(p[0]),p[1],p[2]);ci.append((14,0 if op=='sub'else 1 if op=='subs'else 2,d,rg_(a),b[0]=='#',im_(b)if b[0]=='#'else rg_(b)))
			elif op=='tst':ci.append((15,rg_(p[0]),p[1][0]=='#',im_(p[1])if p[1][0]=='#'else rg_(p[1])))
			elif op in bo:ci.append((16,bo.index(op),rg_(p[0]),rg_(p[1]),p[2][0]=='#',(im_(p[2])&Q)if p[2][0]=='#'else rg_(p[2])))
			elif op=='extr':ci.append((17,rg_(p[0]),rg_(p[1]),rg_(p[2]),im_(p[3])))
			elif op=='msub':ci.append((18,rg_(p[0]),rg_(p[1]),rg_(p[2]),rg_(p[3])))
			elif op=='csel':ci.append((19,rg_(p[0]),rg_(p[1]),rg_(p[2]),p[3]))
			elif op=='ldadd':sr_,dr_,bs=R.match(r'(\w+),\s*(\w+),\s*\[(\w+)\]',rs).groups();ci.append((20,rg_(sr_),rg_(dr_),rg_(bs)))
			elif op in('ldr','ldur','str'):rt,bs,of,po=R.match(r'(\w+),\s*\[(\w+)(?:,\s*(#-?\d+))?\](?:,\s*(#-?\d+))?',rs).groups();ci.append((21,op=='str',rg_(rt),rg_(bs),im_(of)if of else 0,im_(po)if po else 0))
			elif op in('ldp','stp'):r1,r2,bs,of,pr,po=R.match(r'(\w+),\s*(\w+),\s*\[(\w+)(?:,\s*(#-?\d+))?\](!)?(?:,\s*(#-?\d+))?',rs).groups();ci.append((22,op=='stp',rg_(r1),rg_(r2),rg_(bs),im_(of)if of else 0,bool(pr),im_(po)if po else 0))
			elif op in('ld64b','st64b'):rt,bs=R.match(r'(\w+),\s*\[(\w+)\]',rs).groups();ci.append((23,op=='st64b',int(rt[1:]),rg_(bs)))
			else:ci.append((-1,))
		return ci,lb
	def rn(ins,lb,r0,mm,cb=None,rd_max=None):
		G=[0]*33;n_=len(ins);rm0,rm1=rd_max if rd_max is not None else(0,0);hr=rd_max is not None
		for k,v in r0.items():G[k]=v&Q
		def r8(a):
			a&=Q
			if hr and rm0<=a<rm1:raise IndexError(f'oob_read@{hex(a)}')
			return mm.get(a,0)&Q
		N_=Z=C=V=pc=st=0
		while 0<=pc<n_:
			st+=1;t=ins[pc];op=t[0]
			if op==21:
				ad=G[t[3]]+t[4]&Q
				if t[1]:mm[ad]=G[t[2]]
				else:
					v=r8(ad)
					if t[2]<32:G[t[2]]=v
				if t[5]and t[3]<32:G[t[3]]=G[t[3]]+t[5]&Q
			elif op==13:
				va=G[t[3]];vb=t[5]if t[4]else G[t[5]];u=va+vb+(C if t[1]else 0);rr=u&Q
				if t[2]<32:G[t[2]]=rr
				if t[1]!=1:N_=rr>>63;Z=rr==0;C=u>>64;V=((~(va^vb))&(va^rr))>>63&1
			elif op==16:
				va=G[t[3]];vb=t[5]if t[4]else G[t[5]];k_=t[1]
				v=va&vb if k_==0 else va|vb if k_==1 else va>>(vb&63)if k_==2 else va<<(vb&63)if k_==3 else va*vb if k_==4 else(va*vb)>>64
				if t[2]<32:G[t[2]]=v&Q
			elif op==23:
				ix,bn=t[2],t[3];ad=G[bn]&Q;assert ix%2==0 and ix<=22 and not(ix<=bn<ix+8)and ad%64==0
				if t[1]:
					for k in range(8):mm[ad+8*k&Q]=G[ix+k]
				else:
					for k in range(8):G[ix+k]=r8(ad+8*k)
			elif op==14:
				va=G[t[3]];vb=t[5]if t[4]else G[t[5]];u=va+((~vb)&Q)+1;rr=u&Q
				if t[2]<32:G[t[2]]=rr
				if t[1]:N_=rr>>63;Z=rr==0;C=u>>64;V=((va^vb)&(va^rr))>>63&1
			elif op==22:
				ad=G[t[4]]+t[5]&Q
				if t[1]:mm[ad]=G[t[2]];mm[ad+8&Q]=G[t[3]]
				else:
					v1,v2=r8(ad),r8(ad+8)
					if t[2]<32:G[t[2]]=v1
					if t[3]<32:G[t[3]]=v2
				if t[6]and t[4]<32:G[t[4]]=ad
				if t[7]and t[4]<32:G[t[4]]=G[t[4]]+t[7]&Q
			elif op==3:
				cc=t[1];pc=t[2]if(Z if cc=='eq'else not Z if cc=='ne'else C if cc in('hs','cs')else not C if cc in('lo','cc')else(C and not Z)if cc=='hi'else(not C or Z))else pc+1;continue
			elif op==11:
				if t[1]<32:G[t[1]]=G[t[2]]+t[3]&Q
			elif op==12:
				if t[1]<32:G[t[1]]=G[t[2]]+G[t[3]]&Q
			elif op==10:
				if t[1]<32:G[t[1]]=G[t[2]]+(G[t[3]]<<t[4])&Q
			elif op==9:
				if t[1]<32:G[t[1]]=(t[3]if t[2]else G[t[3]])&Q
			elif op==20:
				ad=G[t[3]]&Q;ol=r8(ad);mm[ad]=ol+G[t[1]]&Q
				if t[2]<32:G[t[2]]=ol
			elif op==4:pc=t[2]if G[t[1]]==0 else pc+1;continue
			elif op==5:pc=t[2]if G[t[1]]!=0 else pc+1;continue
			elif op==2:pc=t[1];continue
			elif op==1:G[30]=(pc+1)<<2;pc=t[1];continue
			elif op==0:
				if G[30]==0:break
				pc=G[30]>>2;continue
			elif op==15:rr=G[t[1]]&(t[3]if t[2]else G[t[3]]);N_=rr>>63;Z=rr==0;C=V=0
			elif op==19:cc=t[4];ok=C if cc in('hs','cs')else not C if cc in('lo','cc')else not Z if cc=='ne'else Z;G[t[1]]=G[t[2]]if ok else G[t[3]]
			elif op==17:G[t[1]]=(((G[t[2]]<<64)|G[t[3]])>>t[4])&Q
			elif op==18:G[t[1]]=G[t[4]]-G[t[2]]*G[t[3]]&Q
			elif op==6:G[t[1]]=64-G[t[2]].bit_length()
			elif op==7:G[t[1]]=int(f'{G[t[2]]:064b}'[::-1],2)
			elif op==8:cb(G,mm)
			pc+=1
		return G[:32],st
	rg=N.Random(20261124);er=0;i0,l0=ps('list_b1c_zero_diff');i1,l1=ps('list_p1_diff');i2,l2=ps('list_b1c_prefix_align');i3,l3=ps('list_b1_p2_contig')
	m={};db,pb,bt,dt=0x100000,0x200000,0x300000,0x400000;b1c=b1p=b1z=0.
	for k in range(280):m[db+8*k]=0xdeadbeefcafebabe^k
	for p in(257,263):
		ze=db+(((p+1)*8+63)&~63);_,sz=rn(i0,l0,{0:db,1:ze},m)
		if any(m.get(db+8*r,1)!=0 for r in range(p+1)):er+=1
		ch=[(rg.randrange(p),rg.randrange(120,200))for _ in range(16 if full else 8)];s1=s3=np_=0;eb={r:[]for r in range(p)}
		for ci,(r0,L)in enumerate(ch):
			_,st=rn(i1,l1,{0:db,1:r0,2:L,3:p,4:8,5:(-8)&Q},m);s1+=st
			for k in range(L):v=(ci<<16)|k;m[bt+8*(np_+k)]=v;eb[(r0+k)%p].append(v)
			np_+=L
		_,s2=rn(i2,l2,{0:db,1:pb,2:db+8*((p+1)&~1),3:dt,4:0},m);of=0
		for r0,L in ch:
			if r0+L<=p:_,st=rn(i3,l3,{19:db+8*r0,20:bt+8*of,21:L},m);s3+=st
			else:la=p-r0;_,a1=rn(i3,l3,{19:db+8*r0,20:bt+8*of,21:la},m);_,a2=rn(i3,l3,{19:db,20:bt+8*(of+la),21:L-la},m);s3+=a1+a2
			of+=L
		for r in range(p):
			a0,a1=m.get(pb+16*r,0),m.get(pb+16*r+8,0)
			if a0%64 or[m.get(a0+8*k,0)for k in range((a1-a0)//8)]!=eb[r]:er+=1
		b1c=max(b1c,(s1+s3)/np_);b1z=max(b1z,sz/p);b1p=max(b1p,(sz+s2)/p)
	b1c,b1z,b1p=round(b1c,4),round(b1z,4),round(b1p,4);i4,l4=ps('z6_spmv_ls64_2vec');rb=M.R_BN254;vb,ptb,ab,bpb=0x100000,0x200000,0x300000,0x380000;vs=[(rg.randrange(rb),rg.randrange(rb))for _ in range(32)];mx_ex=0.;sp=0.
	for Ls in[(L,)*6 for L in list(range(35))+[100]]+[(0,1,4,5,9,10),(0,2,7,13,19,34)]:
		m2={};ai=[(rg.randrange(rb),rg.randrange(rb))for _ in range(6)];rcs=[[rg.randrange(32)for _ in range(L)]for L in Ls]
		for b,(a0i,a1i)in enumerate(ai):
			ba=ab+80*b
			for k in range(4):m2[ba+8*k]=(a0i>>(64*k))&Q;m2[ba+32+8*k]=(a1i>>(64*k))&Q
			m2[ba+64]=0;m2[ba+72]=0
		for c,(v0,v1)in enumerate(vs):
			for k in range(4):m2[vb+64*c+8*k]=(v0>>(64*k))&Q;m2[vb+64*c+32+8*k]=(v1>>(64*k))&Q
		of=0;m2[bpb]=ptb
		for b,rc in enumerate(rcs):
			for c in rc:m2[ptb+8*of]=vb+64*c;of+=1
			m2[bpb+8*(b+1)]=ptb+8*of
		cs={k:0x11110000+k for k in range(19,30)};r0={0:bpb,1:ab,31:0x400000,**cs}
		try:Go,s4=rn(i4,l4,r0,m2,rd_max=(ptb+8*of,ptb+8*(of+32)))
		except IndexError:er+=1;Go=[0]*32;s4=0
		if Go[31]!=0x400000 or Go[30]!=0 or any(Go[k]!=cs[k]for k in cs):er+=1
		for b,((a0i,a1i),rc)in enumerate(zip(ai,rcs)):
			ba=ab+80*b;g0=sum(m2.get(ba+8*k,0)<<(64*k)for k in range(4))+(m2.get(ba+64,0)<<256);g1=sum(m2.get(ba+32+8*k,0)<<(64*k)for k in range(4))+(m2.get(ba+72,0)<<256)
			if g0!=a0i+sum(vs[c][0]for c in rc)or g1!=a1i+sum(vs[c][1]for c in rc):er+=1
		if len(set(Ls))==1 and Ls[0]<=34:mx_ex=max(mx_ex,s4/2.-M.C_UNIT_5*6*Ls[0])
		if Ls==(100,)*6:sp=round(s4/1200.,4)
	sp_twc=round(323.+mx_ex,2);ef=0.;ef_fl=0.;p_ls,l_ls,_=AC(kp,'emit8_lazy_flush_ls64');p_ep,l_ep,_=AC(kp,'emit8_epoch_flush');p_ea,l_ea,_=AC(kp,'emit8_apply');l_all=dict(l_ls);l_all.update({k:len(p_ls)+v for k,v in l_ep.items()});l_all.update({k:len(p_ls)+len(p_ep)+v for k,v in l_ea.items()});cd_e8=_b1_decode(p_ls+p_ep+p_ea,l_all)
	for bs,tm,bm,T_m,nhl in((1<<18,0x30000,(~0x3FFFF)&Q,8184,(0,1,7,8183,8184,8185,12000,16375,0,1,7,15,63,64,65,32759)),(1<<17,0x18000,(~0x1FFFF)&Q,4088,(0,1,7,4088,63,64,65,2039,2040,4087,4088,4089,8183,16375,0,1)),(1<<16,0xC000,(~0xFFFF)&Q,2040,(0,1,7,2040,63,64,65,1024,2039,2040,2041,4095,8183,0,7,15))):
		ew=17;at,eb=0x100000,1<<54;lm={};ls=[{}for _ in nhl];rl=[{}for _ in nhl]
		for bi,nh in enumerate(nhl):
			sp_=eb+bi*bs;bp=sp_+64;ap=at+8*bi;lm[sp_]=ap;lm[sp_+24]=bi;lm[ap]=bp+8*nh
			for hi in range(nh):sa=(1<<48)+rg.randrange(1,2048);lm[bp+8*hi]=sa;rl[bi][sa]=rl[bi].get(sa,0)+ew&255
		lw=[0]
		def _li(u):
			lw[0]+=1;ni=u.x[14]
			if ni<0 or ni>=len(nhl)or u.x[28]!=eb+ni*bs+64 or u.x[21]!=ew:raise S('e8ls')
			u.m16=ls[ni]
		def _ou(u):u.m16={}
		u3=_B1CPU(cd_e8,lm,{});cs8={19:0xaa19,20:0xaa20,21:ew,22:bm,24:at+8*len(nhl),25:0xaa25,26:4*l_all['e8_apply_end'],27:4*l_all['e8_sync_ret'],28:0xaa28,29:0xaa29,30:0,31:0x500000}
		for k,v in cs8.items():u3.x[k]=v
		u3.x[15]=tm;u3.x[23]=at;lt={};hk={l_all['e8_sync_apply']:_li,l_all['e8_sync_ret']:_ou};u3.run(l_all['emit8_lazy_flush_ls64'],set(),hk,lt)
		w1=lw[0];f1=sum(x for x in nhl if x>=T_m);nt=sum(x>=T_m for x in nhl)
		if w1!=nt or any(u3.x[k]!=cs8[k]for k in cs8)or u3.x[23]!=at+8*len(nhl)or any(lm[at+8*bi]!=eb+bi*bs+64+(0 if nh>=T_m else 8*nh)for bi,nh in enumerate(nhl)):er+=1
		if w1:ef_fl=max(ef_fl,(sum(lt.values())+16*w1-len(nhl)*1.75-f1*1.251-4.)/w1)
		u3.x[23]=eb+64;u3.x[24]=bs;u3.x[25]=eb+64+bs*len(nhl);u3.run(l_all['emit8_epoch_flush'],set(),hk,{})
		if ls!=rl or lw[0]!=sum(x>0 for x in nhl):er+=1
		m_1={at+8*k:eb+k*bs+(64+8*T_m if k==3 else 128)for k in range(8)};m_1[eb+3*bs+24]=0
		for hi in range(T_m):m_1[eb+3*bs+64+8*hi]=(1<<48)+1+(hi&255)
		u5=_B1CPU(cd_e8,m_1,{});u5.x[15]=tm;u5.x[21]=ew;u5.x[22]=bm;u5.x[23]=at;u5.x[24]=at+64;u5.x[26]=4*l_all['e8_apply_end'];u5.x[27]=4*l_all['e8_sync_ret'];u5.x[31]=0x500000;t_1={};u5.run(l_all['emit8_lazy_flush_ls64'],set(),{l_all['e8_sync_apply']:lambda u:setattr(u,'m16',{}),l_all['e8_sync_ret']:_ou},t_1);ef_fl=max(ef_fl,sum(t_1.values())+16.-8*1.75-T_m*1.251-4.)
		m_em={at+8*k:eb+k*bs+128 for k in range(64)};u4=_B1CPU(cd_e8,m_em,{});u4.x[15]=tm;u4.x[21]=ew;u4.x[22]=bm;u4.x[23]=at;u4.x[24]=at+512;u4.x[31]=0x500000;t_em={};u4.run(l_all['emit8_lazy_flush_ls64'],set(),{},t_em);ef=max(ef,sum(t_em.values())/64.)
	i6,l6=ps('stage1_barrett59_g');i7,l7=ps('stage1_gm_check_g');i8,l8=ps('stage1_hensel_div8');i9,l9=ps('stage1_bitlen_gate_g');p14=M._primes_upto(1<<14);a1=[q for q in p14 if 3<=q<(1<<12)]
	for q in p14:
		if q<(1<<12):continue
		b=M._ppow_h([0,1,0,0,0,0],q,q);b[1]=(b[1]-1)%q;a=[c%q for c in M.H_COEFFS]
		while b and b[-1]==0:b.pop()
		while b:
			while len(a)>=len(b):
				if a[-1]:
					f=a[-1]*pow(b[-1],-1,q)%q;o=len(a)-len(b)
					for k,x in enumerate(b):a[o+k]=(a[o+k]-f*x)%q
				a.pop()
			while a and a[-1]==0:a.pop()
			a,b=b,a
		if len(a)<=1:continue
		iv=pow(a[-1],-1,q);g=[x*iv%q for x in a];dg=len(g)-1;az=[(-((M.U_BN254+1)%q*c+(2 if k==0 else 0)))%q for k,c in enumerate(M.W_COEFFS)]
		def pm(p):
			p=p[:]
			while len(p)>dg:
				if p[-1]:
					f=p[-1];o=len(p)-dg-1
					for k in range(dg):p[o+k]=(p[o+k]-f*g[k])%q
				p.pop()
			return p+[0]*(dg-len(p))
		def ml(u,v):
			c=[0]*(2*dg-1)
			for k,x in enumerate(u):
				if x:
					for j,y in enumerate(v):c[k+j]=(c[k+j]+x*y)%q
			return pm(c)
		r=[1]+[0]*(dg-1);bs=pm(az);e=(q-1)//2
		while e:
			if e&1:r=ml(r,bs)
			bs=ml(bs,bs);e>>=1
		if r!=[q-1]+[0]*(dg-1):a1.append(q)
	bn=[]
	for q in sorted(a1,reverse=True):
		for b in bn:
			if b[0]*q<(1<<56):b[0]*=q;b[1].append(q);break
		else:bn.append([q,[q]])
	for b in bn:
		while b[0]<=(1<<52):b[0]*=2
	Ng_rem=rg.randrange(1<<420,1<<424)|1
	while any(Ng_rem%qq==0 for qq in(3,5,7,101,4099)):Ng_rem+=2
	Ng=Ng_rem*(1<<7)*(3**3)*(5**2)*(101**2)*4099
	for Mj,qs in(bn if full else bn[:16]):
		m4={0x10000+8*(k-1):pow(2,64*k,Mj)for k in range(1,8)};m4[0x10038]=Mj;m4[0x10040]=(1<<116)//Mj;R6,_=rn(i6,l6,{0:0x10000,**{8+k:(Ng>>(64*k))&Q for k in range(8)}},m4)
		if R6[0]!=Ng%Mj:er+=1
		m5={}
		for i,q in enumerate(qs):m5[0x20000+16*i]=pow(q,-1,1<<64);m5[0x20000+16*i+8]=Q//q
		R7,_=rn(i7,l7,{0:R6[0],1:0x20000,2:0x20000+16*len(qs)},m5)
		if R7[0]!=sum((1<<i)for i,q in enumerate(qs)if Ng%q==0):er+=1
	m6={0x30000+8*k:(Ng>>(64*k))&Q for k in range(8)};hd_ops=0
	for q in(3,5,7,101,4099):
		qi=pow(q,-1,1<<64)
		while True:
			R8,s8=rn(i8,l8,{0:0x30000,1:0x30040,2:q,3:qi},m6);hd_ops=max(hd_ops,s8)
			if R8[0]!=0:break
	Ng_got=sum(m6[0x30000+8*k]<<(64*k)for k in range(8))
	if Ng_got!=Ng_rem*(1<<7):er+=1
	bg_max=0
	for b1_t,s2_t,wg_t,bi_t in((60,0,0,0),(61,0,0,0),(81,7,7,15),(82,7,7,15),(354,11,98,22),(355,11,98,22),(432,0,124,4),(433,0,124,4),(480,0,139,11),(480,0,140,11),(0,448,0,0)):
		vt=(1<<b1_t)|(1 if b1_t>0 else 0);vt<<=s2_t;m7={0x40000+8*k:(vt>>(64*k))&Q for k in range(8)};R9,s9=rn(i9,l9,{0:0x40000,1:wg_t+bi_t,2:bi_t},m7);bg_max=max(bg_max,s9)
		if R9[0]!=(1 if b1_t-60<=3*wg_t else 0):er+=1
	for _ in range(64):
		U_b=rg.uniform(220.,380.);R_b=rg.uniform(30.,110.);wg_t=max(0,min(170,int(round(U_b/3.))+rg.randint(-3,3)));bi_t=rg.randint(0,30);s2_t=rg.randrange(12);b1_t=int(U_b+R_b);vt=((1<<b1_t)|1)<<s2_t
		if vt>=1<<512:continue
		m7={0x40000+8*k:(vt>>(64*k))&Q for k in range(8)};R9,_=rn(i9,l9,{0:0x40000,1:wg_t+bi_t,2:bi_t},m7);Ui=int(round(U_b*2))*.5;Ri=int(round(R_b*2))*.5
		if(Ri<=58.5+3.*wg_t-Ui and R9[0]!=1)or(R9[0]==1 and Ri>62.0+3.*wg_t-Ui):er+=1
	p_b4,_,_=AC(kp,'body_4');p_b3,_,_=AC(kp,'body_3')
	i_b4=[l for l in p_b4 if l.startswith(('ldp x21, x22, [x30, #-','mneg x1, ','msub x1, ','mneg x3, ','msub x3, ','stp x1, x3, [x30, #-224]'))]+['ret']
	i_b3=[l for l in p_b3 if l.startswith(('ldp x7, x4, [x30, #96]','ldr x22, [x30, #176]','ldr x23, [x30, #248]','msub x7, x22, ','msub x4, x23, '))]+['ret']
	b43_er=0 if len(i_b4)==26 and len(i_b3)==6 else 1
	cd_b4=_b1_decode(i_b4,{});cd_b3=_b1_decode(i_b3,{})
	for _ in range(16):
		cs_=[rg.randint(-200,200)for _ in range(9)];m1_=[rg.randint(-(1<<40),1<<40)for _ in range(9)];m0_=[rg.randint(-(1<<40),1<<40)for _ in range(9)]
		x30_3=0x80000;x30_4=x30_3+320;mm_={}
		for j_ in range(9):mm_[x30_3+176+8*j_]=m1_[j_]&Q;mm_[x30_3+248+8*j_]=m0_[j_]&Q
		u4_=_B1CPU(cd_b4,mm_,{});u4_.x[30]=x30_4;u4_.x[0]=cs_[1]&Q;u4_.x[10]=cs_[2]&Q;u4_.x[11]=cs_[3]&Q;u4_.x[12]=cs_[4]&Q;u4_.x[13]=cs_[5]&Q;u4_.x[14]=cs_[6]&Q;u4_.x[19]=cs_[7]&Q;u4_.x[20]=cs_[8]&Q;u4_.run(0,{len(cd_b4)-1},{},{})
		u3_=_B1CPU(cd_b3,mm_,{});u3_.x[30]=x30_3;u3_.x[0]=cs_[0]&Q;u3_.run(0,{len(cd_b3)-1},{},{})
		e1=(-sum(m1_[j_]*cs_[j_]for j_ in range(9)))&Q;e0=(-sum(m0_[j_]*cs_[j_]for j_ in range(9)))&Q
		if u3_.x[7]!=e1 or u3_.x[4]!=e0:b43_er+=1
	er+=b43_er
	s1o=len(bn)*47+len(a1)*7+len(bn)*4+350+9*hd_ops+bg_max;ok=x18 and er==0 and b1c<=M.C_LIST_B1C and b1p<=M.DC_B1C and sp<=M.C_UNIT_5 and sp_twc<=M.OP['c_tail_z6']and ef<=1.75 and ef_fl<=96. and s1o<=M.C_SRT_G_S1
	return dict(ok=ok,x18_free=x18,errs=er,b43_inc_ok=b43_er==0,b1c_list_ir=b1c,b1c_zero_ir=b1z,b1c_prefix_plus_zero_ir=b1p,b1c_consec_primes_reused_ok=er==0,z6_spmv_ls64_ir=sp,z6_spmv_rem0_to_9_ok=er==0,z6_spmv_row_tail_wc_ir=sp_twc,emit8_ls64_fast_ir=round(ef,4),emit8_ls64_flush_oh_ir=round(ef_fl,2),emit8_ls64_e2e_ok=er==0,s1_g_primes=len(a1),s1_g_groups=len(bn),s1_hensel_div8_ir=hd_ops,s1_gate_wc_ir=bg_max,s1_gate_sandwich_ok=er==0,s1_g_ops_ub=s1o)
