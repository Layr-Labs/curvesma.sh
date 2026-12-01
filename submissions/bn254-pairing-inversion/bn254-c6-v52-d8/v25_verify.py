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
	Cg=568.83*sqrt(M.QA_MAX)*sqrt(196608./753729.);AK=20000;Ch=E(5.*((A+.5)/AK)**4*sqrt(J-((A+.5)/AK)**2)for A in A(AK))/AK;BV=2.*Cg*Ch;BW=J+2.*E(((A/AF(M.B_A_SHELLS))**(J/3.))**2.5 for A in A(1,M.B_A_SHELLS));BX=BV/BW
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
Aq=[(e,D(rf"ldp {B}, {B}, \[{B}\], {H}$")),(f,D(rf"ldp {B}, {B}, \[{B}\]$")),(m,D(rf"stp {B}, {B}, \[{B}\], {H}$")),(_J,D(rf"stp {B}, {B}, \[{B}, #-(\d+)\]!$")),(_K,D(rf"str {B}, \[{B}, #-(\d+)\]!$")),('ld64b',D(rf"ld64b {B}, \[{B}\]$")),('st64b',D(rf"st64b {B}, \[{B}\]$")),(q,D(rf"stp {B}, {B}, \[{B}\]$")),(r,D(rf"ldr {B}, \[{B}\], {H}$")),(s,D(rf"ldr {B}, \[{B}, {B}\]$")),(u,D(rf"str {B}, \[{B}\], {H}$")),(A3,D(f"add {B}, {B}, {B}, lsl {H}$")),(A5,D(f"add {B}, {B}, {B}$")),(p,D(f"add {B}, {B}, {H}, lsl #12$")),(x,D(f"add {B}, {B}, {H}$")),(A6,D(f"sub {B}, {B}, {B}, lsl {H}$")),(A7,D(f"sub {B}, {B}, {H}$")),(_L,D(f"sub {B}, xzr, {B}$")),(A8,D(f"sub {B}, {B}, {B}$")),(O,D(f"subs {B}, {B}, {B}$")),(_D,D(f"subs {B}, {B}, {H}$")),(P,D(f"cmp {B}, {H}$")),('cmp',D(f"cmp {B}, {B}$")),(A9,D(f"csel {B}, {B}, {B}, hs$")),(_M,D(f"csel {B}, {B}, {B}, hi$")),(Q,D(f"and {B}, {B}, #0x([0-9a-f]+)$")),(_N,D(f"and {B}, {B}, {H}$")),('lsr',D(f"lsr {B}, {B}, {H}$")),('ubfx',D(f"ubfx {B}, {B}, {H}, {H}$")),(U,D(f"adr {B}, ([.\\w]+)$")),('blr',D(f"blr {B}$")),('br',D(f"br {B}$")),(W,D('b ([.\\w]+)$')),(AD,D('ret(?: x\\d+)?$')),(_G,D(f"cbz {B}, ([.\\w]+)$")),(Z,D(f"tbz {B}, {H}, ([.\\w]+)$")),(a,D(f"tbnz {B}, {H}, ([.\\w]+)$")),(b,D('b\\.(eq|ne|hi|lo|ls|hs|pl) ([.\\w]+)$')),(AA,D(rf"staddh w(\d+), \[{B}\]$")),(AB,D(rf"staddb w(\d+), \[{B}\]$")),(AL,D(rf"ldp {B}, {B}, \[sp, {H}\]$")),(AM,D(rf"stp {B}, {B}, \[sp, {H}\]$")),(AN,D(rf"ldp {B}, {B}, \[{B}, {H}\]$")),(AO,D(rf"ldr {B}, \[{B}, {H}\]$")),('ldr',D(rf"ldr {B}, \[{B}\]$")),(AP,D(rf"ldr {B}, \[{B}, {B}, lsl #3\]$")),(AQ,D(rf"ldr {B}, \[sp, {H}\]$")),(AR,D(rf"str {B}, \[sp, {H}\]$")),(_O,D(rf"str {B}, \[{B}, {H}\]$")),('str_neg',D(rf"str {B}, \[{B}, #-(\d+)\]$")),('ldur_neg',D(rf"ldur {B}, \[{B}, #-(\d+)\]$")),(_P,D(rf"str xzr, \[{B}, {H}\]$")),('str',D(rf"str {B}, \[{B}\]$")),('str_lsl3',D(rf"str {B}, \[{B}, {B}, lsl #3\]$")),('ldar',D(rf"ldar {B}, \[{B}\]$")),('bl',D('^bl ([.\\w]+)$')),('mrs_nzcv',D(f'^mrs {B}, nzcv$')),('msr_nzcv',D(f'^msr nzcv, {B}$')),('sub_sp',D(f'sub sp, sp, {H}$')),('add_sp_sp',D(f'add sp, sp, {H}$')),('stp_sp_pre',D(rf'stp {B}, {B}, \[sp, #-(\d+)\]!$')),('ldp_sp_post',D(rf'ldp {B}, {B}, \[sp\], {H}$')),('cbnz',D(f"cbnz {B}, ([.\\w]+)$")),('add_sp',D(f"add {B}, sp, {H}$")),('ldadd',D(rf"ldadd {B}, {B}, \[{B}\]$")),(AS,D(f"add {B}, {B}, {B}, lsr {H}$")),(AT,D(f"sub {B}, {B}, {H}, lsl #12$")),(AU,D(f"mov {B}, {H}$")),(_Q,D(f"mov {B}, {B}$")),('extr',D(f"extr {B}, {B}, {B}, {H}$")),('sbfx',D(f"sbfx {B}, {B}, {H}, {H}$")),('mul',D(f"mul {B}, {B}, {B}$")),('madd',D(f"madd {B}, {B}, {B}, {B}$")),('msub',D(f"msub {B}, {B}, {B}, {B}$")),('udiv',D(f"udiv {B}, {B}, {B}$")),(AV,D(f"lsl {B}, {B}, {B}$")),('bfi_w',D('bfi w(\\d+), w(\\d+), #(\\d+), #(\\d+)$')),(AW,D(rf"ldr {B}, \[{B}, w(\d+), sxtw #3\]$")),(AX,D(rf"ldr {B}, \[{B}, w(\d+), uxtw #3\]$"))]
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
		CP=exit_ok and k(J[n+8*A]==o[A]+64 and AyN[A]==AzN[A]for A in Bi);O=CF and C(x)==4 and C(Aq)==2 and C(AN)==6 and C(Ar)==6 and C(As)==6 and C(At)==4 and AO==8 and BWK==0 and prod_ops==AQ*27+2+1+8*15 and cons_ops<=8*int(4089*1.268)and CP and H[1]==8 and H[31]==B0 and J[B0+488]==0xcafebabe12345678 and k(A[0]!=AK for A in Bh)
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
	e8p,e8l,e8s=AC(t,'emit8_epoch_flush');e8a,e8al,e8as=AC(t,'emit8_apply')
	e8_prog=e8p+e8a;e8_lab=dict(e8l)
	for _k,_v in e8al.items():e8_lab[_k]=C(e8p)+_v
	e8_dec=_b1_decode(e8_prog,e8_lab);e8_mem,e8_sc,e8_ref,e8_tal={},{},{},{}
	e8_atab=1<<40;e8_base=1<<44;e8_cnts=(0,0,1,7,8,9,63,64,65,1024,1027,2048,4095,8184,0);e8_wlp=17
	for _bi,_nh in c(e8_cnts):
		_sp=e8_base+_bi*65536;_bp=_sp+64;_ap=e8_atab+8*(37*_bi+5);e8_mem[_sp]=_ap;e8_mem[_ap]=_bp+8*_nh
		for _hi in A(_nh):_sa=(1<<36)+CD.randrange(1,2048);e8_mem[_bp+8*_hi]=_sa;e8_ref[_sa]=e8_ref.get(_sa,0)+e8_wlp&255
	e8_cpu=_B1CPU(e8_dec,e8_mem,e8_sc);e8_cpu.x[21]=e8_wlp;e8_cpu.x[23]=e8_base+64;e8_cpu.x[24]=65536;e8_cpu.x[25]=e8_base+64+65536*C(e8_cnts);e8_cpu.x[26]=4*e8_lab['e8_apply_end'];e8_cpu.x[27]=4*e8_lab['.Le8f_empty']
	e8_cpu.run(e8_lab['emit8_epoch_flush'],j(),{},e8_tal)
	e8_ok=e8_sc==e8_ref and k(e8_mem[e8_base+_bi*65536]==e8_atab+8*(37*_bi+5)and e8_mem[e8_atab+8*(37*_bi+5)]==e8_base+_bi*65536+64 for _bi in A(C(e8_cnts)))
	e8_em,e8_et={e8_base:e8_atab,e8_atab:e8_base+64,e8_base+65536:e8_atab+40,e8_atab+40:e8_base+65536+64},{};e8_c2=_B1CPU(e8_dec,e8_em,{});e8_c2.x[23]=e8_base+64;e8_c2.x[24]=65536;e8_c2.x[25]=e8_base+64+131072;e8_c2.x[26]=4*e8_lab['e8_apply_end'];e8_c2.x[27]=4*e8_lab['.Le8f_empty'];e8_c2.run(e8_lab['emit8_epoch_flush'],j(),{},e8_et)
	e8_empty_ops=(E(e8_et.values())-1)/2.;e8_body=e8_lab['e8_apply_end']-e8_lab['e8_apply'];e8_bulk=(e8_body+2)/(e8_body//10*8)
	m_ok=V;_g6=L._E8_G;_Rc=[[0.]*6 for _ in A(6)]
	for _i in A(6):
		for _j in A(_i,6):_s=_g6[_i][_j]-E(_Rc[_k][_i]*_Rc[_k][_j]for _k in A(_i));_Rc[_i][_j]=math.sqrt(_s)if _i==_j else _s/_Rc[_i][_i]
	_pts=[];_vv=[0]*6
	def _fp(ix,rm):
		of=E(_Rc[ix][j]*_vv[j]for j in A(ix+1,6));ri=_Rc[ix][ix];hw=math.sqrt(max(0.,rm))/ri;ct=-of/ri
		for x in A(math.ceil(ct-hw-1e-9),math.floor(ct+hw+1e-9)+1):
			_vv[ix]=x;dd=ri*x+of;nr=rm-dd*dd
			if nr>=-1e-9:
				if ix==0:
					if E(_vv[a1]*_g6[a1][a2]*_vv[a2]for a1 in A(6)for a2 in A(6))<=42.25+1e-12:_pts.append(tuple(_vv))
				else:_fp(ix-1,max(0.,nr))
	_fp(5,(6.5*(1.+1e-9))**2)
	if(4,-1,-1,-1,0,-1)not in _pts or C(_pts)!=3495:m_ok=N
	def _zkt(pp,rt):
		i3=pow(3,-1,pp);pw=[1]
		for _ in A(5):pw.append(pw[-1]*rt%pp)
		return[E(M.ZK_NUM[a_][b_]*pw[b_]for b_ in A(6))*i3%pp for a_ in A(6)]
	_zb=lambda pp,T:[[pp,0,0,0,0,0]]+[([(-T[a_])%pp]+[1 if b_==a_ else 0 for b_ in A(1,6)])for a_ in A(1,6)]
	for _pp in(107,379,419):
		_Ts=[_zkt(_pp,r_)for r_ in L.Y(_pp)];_mv=[];_mx=[]
		for _T in _Ts:
			_,_n2=L._lll6(_zb(_pp,_T),_g6);_mv.append(L.m_gs_ell_dp([math.sqrt(x)*.9999 for x in _n2],[6.5],K=24,G=512)[0]);_cs={}
			for _v in _pts:_r=E(_v[b_]*_T[b_]for b_ in A(6))%_pp;_cs[_r]=_cs.get(_r,0)+1
			_mx.append(max(_cs.values()))
		_Br0,_=L._lll6(_zb(_pp,_Ts[0]),_g6);_Br1=[[E(Ab.S[r_][c_]*v_[c_]for c_ in A(6))for r_ in A(6)]for v_ in _Br0]
		_gm=lambda B_:[[E(u_[a1]*_g6[a1][a2]*v_[a2]for a1 in A(6)for a2 in A(6))for v_ in B_]for u_ in B_]
		_g0,_g1=_gm(_Br0),_gm(_Br1);_pm=any(k(E(v_[b_]*_Tk[b_]for b_ in A(6))%_pp==0 for v_ in _Br1)for _Tk in _Ts)
		if not _pm or any(abs(_g0[a1][a2]-_g1[a1][a2])>1e-9 for a1 in A(6)for a2 in A(6))or any(a>b for a,b in v(_mx,_mv)):m_ok=N
	_q12=M.build_exact_int_geom(M.load_data()[L.EL])[0];_,_p12,_,_K12,_,_,_=L.ht_orbit(1,0,0,(1<<44)+1,1<<38,_q12);_fok=N
	for _r12 in L.Y(_p12):
		_T12=_zkt(_p12,_r12);_s12=-((M.U_BN254+1)%_p12*L._eval_poly(M.W_COEFFS,_r12,_p12)+2)%_p12;_e12=L._sqrt_mod(pow(_s12,-1,_p12),_p12)if _s12 else-1
		for _z12 in((_e12,_p12-_e12)if _e12>0 else()):
			if k((E(rw[b_]*_T12[b_]for b_ in A(6))-_z12*E(rw[6+b_]*_T12[b_]for b_ in A(6)))%_p12==0 for rw in _K12):_fok=V
	if not _fok:m_ok=N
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
			elif C==A9:B[A[1]]=B[A[2]]if E.C else B[A[3]]
			elif C==_M:B[A[1]]=B[A[2]]if E.C and not E.Z else B[A[3]]
			elif C in(Q,_N):B[A[1]]=B[A[2]]&A[3]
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
			elif C=='madd':B[A[1]]=B[A[2]]*B[A[3]]+B[A[4]]&F
			elif C=='msub':B[A[1]]=B[A[4]]-B[A[2]]*B[A[3]]&F
			elif C=='udiv':B[A[1]]=B[A[2]]//B[A[3]]if B[A[3]]else 0
			elif C==AV:B[A[1]]=B[A[2]]<<(B[A[3]]&63)&F
			elif C=='bfi_w':Y=(1<<A[4])-1<<A[3];B[A[1]]=(B[A[1]]&~Y|B[A[2]]<<A[3]&Y)&4294967295
			elif C==AW:G=B[A[3]]&4294967295;B[A[1]]=D[B[A[2]]+((G-(1<<32)if G>>31 else G)<<3)&F]
			elif C==AX:B[A[1]]=D[B[A[2]]+((B[A[3]]&4294967295)<<3)&F]
			else:raise S('instruction outside the executed set: '+g(A[1]))
			I=H
def CQ(path,seed=20261124,NA=2000,primes=((7,45,8,256),(61,94,24,8),(89,103,24,8)),nstreams=3):
	a=nstreams;b=NA;Ai,H,Aj=As(path);u=_b1_decode(Ai,H);J={}
	for AH in Aj:J[AH]=J.get(AH,0)+1
	d=H[_R]-H[_H];Ar=(d+2)/(d//10*8);AI=J[AY]+J['b1_sync_apply']+7+2.62
	K=random.Random(seed);B={};A3=[{}for _ in A(a)];p=[{}for _ in A(a)];AM=1<<48
	G=[1+i_*b//4 for i_ in A(4)]+[b+1];AN={B_:E(1<<i_ for i_ in A(3)if K.random()<1/3)for B_ in A(1,b+1)}
	F=l(rows=0,empty_rows=0,entries=0,lines=0,pages=0,switches=0);At,AO,A4=1<<40,1<<36,1<<34;A5={};q=0
	def _sw_in(cpu):cpu.m16=A3[cpu.x[9]]
	def _sw_out(cpu):cpu.m16={}
	AR={H['b1_sync_apply']:_sw_in,H['b1_sync_ret']:_sw_out};e=V
	try:
		for(L_,AS,Aw,O)in primes:
			f=O*8;A8=32*f;Ax={i_:K.randrange(L_)for i_ in A(1,b+1)};A9={}
			for P_ in A(1,b+1):A9.setdefault(Ax[P_],[]).append(P_)
			W=At
			for g_ in A(L_+1):
				for AT in A(8):
					W=W+63&~63
					for Q_ in A(4):
						r=AO+g_*A8+(4*AT+Q_)*f
						if g_==L_:B[r]=W;continue
						AU=[i_ for i_ in A9.get(g_,())if G[Q_]<=i_<G[Q_+1]and not AN[i_]&AT];Z=O-1 if Q_==3 else O;AA=-(-(G[Q_+1]-G[Q_])//Z)
						for AV in A(Z):B[r+8*AV]=W+8*bisect_left(AU,G[Q_]+AV*AA)
						if Q_==0 and B[r]&63:raise S('unaligned b1 list start')
						for P_ in AU:B[W]=AM+P_;W+=8
						if Q_==3:B[r+8*Z]=W
			AB=[K.randrange(L_)for _ in A(6)];AW=1<<30
			for(Ay,Az)in c(AB):B[AW+8*Ay]=Az
			AC=_B1CPU(u,B,{});D_=AC.x;D_[23]=L_*A8;D_[24]=AO;D_[29]=AS
			for AD in A(Aw):
				AX=K.randrange(1,40);AE=[K.randrange(-559,560-AX)]+[K.randrange(-510,511)for _ in A(5)];A_=E(x_*y_ for(x_,y_)in v(AE,AB))%L_;B0=AB[0];s_=A4+AD*4096;h_=A4-(1<<24)+32*AD
				for AZ in A(AX):
					if AZ==0 and L_<16:m_,M_,t_=0,3,O-1
					else:m_,M_=E(1<<i_ for i_ in A(3)if K.random()<1/3),K.randrange(4);t_=K.randrange(1,(O-1 if M_==3 else O)+1)
					AF=K.randrange(a);B[s_]=AF;B[s_+8]=(4*m_+M_)*f+8*t_<<32|4*m_*f;s_+=16;q=X(q,4*m_*f);F[Ap]+=1;g_=(A_+AZ*B0)%L_;Z=O-1 if M_==3 else O;AA=-(-(G[M_+1]-G[M_])//Z);B1=G[M_]+(t_*AA if t_<Z else G[M_+1]-G[M_]);AG=0
					for P_ in A9.get(g_,()):
						if not AN[P_]&m_ and P_<B1 and P_<G[M_+1]:Aa=AM+P_;p[AF][Aa]=p[AF].get(Aa,0)+AS&255;AG+=1
					F[_B]+=1;F[A0]+=AG;F[_I]+=AG==0
				Ab_=lambda vs:E((B_&65535)<<16*i_ for(i_,B_)in c(vs));B[h_]=A4+AD*4096;B[h_+8]=s_;B[h_+16]=Ab_(AE[:4]);B[h_+24]=Ab_(AE[4:]);D_[1]=h_;D_[2]=AW;D_[5]=L_;D_[6]=A8.bit_length()-1;D_[7]=L_*(6<<15);D_[30]=0;F['lines']+=1;AC.run(H[A1],j(),AR,A5)
		e=A3==p
	except(Ac,S,Ad):e=N
	Ae=E(A5.values());Ag=F[_B]*M.C_B1_ROW+F[A0]*M.C_HIT_LO+F['lines']*(J[A1]+1)
	e=i(e and Ae<=Ag and J[AY]==16 and J['b1_sync_apply']==7 and J[A1]+1<=64 and d==2560 and Ar<=M.C_HIT_LO and AI<=M.C_B1_ROW and q>=1<<15 and k(x_[0]!=AK for x_ in u))
	return l(ok=e,cells=E(C(x_)for x_ in p),stats=F,seg_counts=J,row_static=I(AI,2),c_hit_lo_exact=I(Ar,6),switch_allow=.0,direct_apply_b1=V,exec_ir=Ae,charged_ir=I(Ag,2))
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
	AB='real_entries';e=path;d='b1c_row';O=nstreams;AN,G,AF=AC(e,'b1c_')
	g_dec=_b1_decode(AN,G);H={}
	for z_ in AF:H[z_]=H.get(z_,0)+1
	A0_=G['b1c_apply_end']-G['b1c_apply'];A1=(A0_+2)/(A0_//10*8);A2=H[d]+7+2.62
	T_=random.Random(seed);B={};a=[{}for _ in A(O)];n_=[{}for _ in A(O)];b=1<<48;AO,o_,AP=1<<40,1<<36,1<<34;p={}
	F=l(rows=0,empty_rows=0,real_entries=0,pad_entries=0,pages=0)
	def _sw_in(cpu):cpu.m16=a[cpu.x[9]]
	def _sw_out(cpu):cpu.m16={}
	A5={G['b1c_sync_enter']:_sw_in,G['b1c_sync_ret']:_sw_out};W=V
	try:
		for K_ in primes:
			r={}
			for X_ in A(1,NA+1):r.setdefault(T_.randrange(K_),[]).append(X_)
			Q_=AO
			for A6 in A(K_):
				Q_=Q_+63&~63;B[o_+16*A6]=Q_;J_=r.get(A6,())
				for X_ in J_:B[Q_]=b+X_;Q_+=8
				B[o_+16*A6+8]=Q_
			s=_B1CPU(g_dec,B,{});D_=s.x;D_[23]=16*K_;D_[24]=o_;D_[26]=4*G['b1c_sync_ret'];D_[28]=4*G['b1c_apply_end'];D_[29]=19
			for AS in A(12):
				t_=T_.randrange(5,25);c_=T_.randrange(K_);u_=T_.randrange(1,K_);v_=AP+AS*512
				for R_ in A(t_):
					Y_=T_.randrange(O);B[v_+8*R_]=Y_;c_=(c_+u_)%K_;J_=r.get(c_,())
					for X_ in J_:A7=b+X_;n_[Y_][A7]=n_[Y_].get(A7,0)+19&255
					F[_B]+=1;F[_I]+=C(J_)==0;F[AB]+=C(J_)
				D_[20]=v_;D_[27]=v_+8*t_;D_[21]=16*((c_-t_*u_)%K_);D_[22]=16*u_;D_[30]=0;s.run(G[d],j(),A5,p)
		W=a==n_
	except(Ac,S,Ad):W=N
	A8=E(p.values());AA=F[_B]*M.C_B1C_ROW+F[AB]*M.C_HIT_LO
	W=i(W and F[_I]>0 and H[d]==14 and A0_==2560 and A1<=M.C_HIT_LO and A2<=M.C_B1C_ROW and A8<=AA and k(x_[0]!=AK for x_ in g_dec))
	return l(ok=W,stats=F,b1c_row_ops=H[d],c_hit_exact=I(A1,6),c_b1c_row_avg=I(A2,4),c_b1c_row_wc=I(A2,4),c_b1c_row_budget=M.C_B1C_ROW,direct_apply_b1c=V,exec_ir=A8,charged_ir=I(AA,2))
def _ht_load(raw):
	import json,lzma,base64 as Q;S,Y,K=lzma.decompress(Q.b85decode(raw)).partition(b'\n');F=json.loads(S);H,G,I,L,O=F['R'],F['G'],F['kw'],F['stw'],F['iuw'];M=C(I);B=0;J=H*M;D=H*G;T=[R.from_bytes(K[B+A:B+A+L],'little')for A in A(0,J*L,L)];B+=J*L;P=[]
	for N in A(M):U=[K[B+A*D:B+A*D+D]for A in A(I[N])];B+=I[N]*D;P.append([E(U[A][B]<<8*(I[N]-1-A)for A in A(I[N]))for B in A(D)])
	V=K[B:B+J*G];B+=J*G;D=J*G;W=[K[B+A*D:B+A*D+D]for A in A(O)];X=[E(W[A][B]<<8*(O-1-A)for A in A(O))+F['iu0']for B in A(D)];return{d:F[d],'runs':[[[F['M'][B],T[C*M+B],[[P[B][C*G+A],V[(B*H+C)*G+A],X[(B*H+C)*G+A]]for A in A(G)]]for B in A(M)]for C in A(H)]}
def verify_ht_pool(lat,extrap_factor=G):
	W=extrap_factor;H=lat;import json,lzma,base64;X=_ht_load((Path(__file__).resolve().parent/'ht_pool.b85').read_bytes());B,K=X['runs'],X[d];Z=H['prod_256orb_run'];s=H['prod_256orb_strata_ht'];t=B[Z-1];P=0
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
	import re;p=d+'/kernels_v32.s';s32=Ab.ko(p).read()
	e1=re.search(r'//@seg emit9_step1\n(.*?)//@end',s32,re.S).group(1);f1=re.search(r'//@seg emit_fl_s1\n(.*?)//@end',s32,re.S).group(1);ed=re.search(r'//@seg emit_direct_flush\n(.*?)//@end',s32,re.S).group(1)
	_sg=lambda n:re.search(rf'//@seg {n}\n(.*?)//@end',s32,re.S).group(1);b2_,b3_,k0_=_sg('body_2'),_sg('body_3'),_sg('k0_body');cf='#416'not in b2_ and'[x17]'not in b2_ and'mov x1, #8'in b3_ and not re.search(r'\b[xw]1,',b2_+k0_) and'ldr x8'not in e1 and'ldadd x1, x0, [x2]'in e1 and'b emit_direct_flush'in f1 and'bl lat_sync_apply'in ed and'wfe'not in s32 and'ldaxr'not in s32
	li=[z.strip()for z in e1.splitlines()if z.strip()and not z.strip().endswith(':')]+['b .Ld']+[z.strip()for z in f1.splitlines()+ed.splitlines()if z.strip()and not z.strip().endswith(':')]
	la_i,la_l,_=AC(p,'lat_');lb=len(li);ld_pc=lb+len(la_i);flab={'.Lcont_s1':4,'.Lfl_s1':7,'emit_direct_flush':9,'.Ledf_dummy':22,'.Ld':ld_pc};flab.update({k_:lb+v_ for k_,v_ in la_l.items()});lc=_b1_decode(li+la_i,flab)
	JM={};K0=1<<48;B0=1<<50;S1=1<<54;S2=S1+65536;SP=1<<46;JM[SP+480]=19;JM[SP+488]=0xcafebabe12345678;SC={1:{},2:{}};O2={1:{},2:{}}
	for idx,sl,ka in((1,S1,K0),(2,S2,K0+8)):
		JM[ka]=sl+64+4087*8;JM[sl]=ka;JM[sl+24]=idx
		for q in range(4087):va=K0+idx*10000+q;JM[sl+64+8*q]=va;O2[idx][va]=19
	for idx,ka in((1,K0),(2,K0+8)):
		for q in range(3):JM[B0+8*q]=K0+idx*10000+4087+q
		O2[idx][K0+idx*10000+4087]=19;O2[idx][K0+idx*10000+4088]=19
		for q in range(3):
			cp=_B1CPU(lc,JM,{});cp.x[1]=8;cp.x[2]=ka;cp.x[5]=B0+8*q;cp.x[26]=8;cp.x[27]=8;cp.x[31]=SP;cp.x[30]=0x12345678
			def _in(cpu):
				if cpu.x[14]!=idx or cpu.x[28]!=(S1 if idx==1 else S2)+8:raise S('bad fb node')
				cpu.m16=SC[cpu.x[14]]
			def _out(cpu):cpu.m16={}
			cp.run(0,{ld_pc},{flab['apply_page']:_in,flab['.Lla_ret']+1:_out},{})
			if q==1 and(JM[ka]!=(S1 if idx==1 else S2)+64 or cp.x[2]!=ka+8 or cp.x[30]!=0x12345678 or cp.x[31]!=SP):cf=False
	if JM[K0]!=S1+72 or JM[K0+8]!=S2+72:cf=False
	el_=_sg('emit9_last');fl_=re.search(r'\.Lfl_last:\n(.*?b emit_direct_flush)',s32,re.S).group(1)
	li2=[z.strip()for z in el_.splitlines()if z.strip()and not z.strip().endswith(':')]+['b.pl .Lk0_top','b .Ltop_2']+[z.strip()for z in fl_.splitlines()+ed.splitlines()if z.strip()and not z.strip().endswith(':')]
	lb2=len(li2);lk0=lb2+len(la_i);lt2=lk0+1;fl2={'.Lcont_last':4,'.Lfl_last':6,'emit_direct_flush':8,'.Ledf_dummy':21,'.Lk0_top':lk0,'.Ltop_2':lt2};fl2.update({k_:lb2+v_ for k_,v_ in la_l.items()});lc2=_b1_decode(li2+la_i,fl2)
	for neg_flag,want_pc in((True,lt2),(False,lk0)):
		JM[K0]=S1+64+4088*8;JM[B0]=K0+14088;SC3={}
		cp2=_B1CPU(lc2,JM,{});cp2.x[1]=8;cp2.x[2]=K0;cp2.x[5]=B0;cp2.x[31]=SP;cp2.x[30]=0x12345678;cp2.N=neg_flag;cp2.Z=False;cp2.C=not neg_flag
		def _in2(cpu):cpu.m16=SC3
		def _out2(cpu):cpu.m16={}
		r2=cp2.run(0,{lk0,lt2},{fl2['apply_page']:_in2,fl2['.Lla_ret']+1:_out2},{})
		if r2!=want_pc or cp2.N!=neg_flag or JM[K0]!=S1+64 or cp2.x[30]!=0x12345678 or cp2.x[31]!=SP or JM[SP+488]!=0xcafebabe12345678 or SC3.get(K0+14088)!=19:cf=False
	return bool(cf and SC[1]==O2[1]and SC[2]==O2[2]and JM[S1+64]==K0+14089 and JM[S2+64]==K0+24089)
