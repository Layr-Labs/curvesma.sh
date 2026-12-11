Ai=tuple
BC='N_sw_U'
AW='u19'
Ch=RuntimeError
Aa=list
Ab=round
u=enumerate
t=float
q=min
W=int
L=sum
I=len
J=range
BD='pool_quad'
BE=BD
A3=.0
y=1.
U=False
Ci=BE
Q=A3
V=None
M=y
Ay=U
AJ=True
BF='sensitivity'
BG='boot_dp_surv_margin'
BH='f_node_log2'
BI='boot_x_ea'
BJ='boot_root_retained_bytes_log2'
BK='mem_1own_log2'
BM='b2_build_1p_ram_log2'
BA='b2_1p_ram_log2'
BN='score_1node_ram_log2'
BO='emit_1own_ram_log2'
BP='list_1node_ram_log2'
BQ='fail_terms'
BR='ram_log2'
AX='success'
BS='succ_exact'
B2='merge_backsub_errors'
O='k5_exp'
B0=BC
BL='n_nonprim_in'
BT='n_prim_in'
BU='diagnostics'
BV='boot_mini'
As='ht_run'
BW='zero_float_geom'
BX='all_off'
CN='descbk'
CO='lat_lll'
BY='lat_b2'
CP='phi_dag_one'
BZ='declared.json'
B='files'
AY='checks'
At='boot_root_bytes_log2'
Au='score_numerator'
CQ='post_merge_cols_lost'
f='filtsim_cur20'
g='plan59'
AK=J
AZ='kernel/boot checks: run part kernels'
AC='K_gate'
Ac='boot_dp'
A1='kernels_v32.s'
Ad='two_logs'
Ae=bool
j=AW
AL='kernels'
AD=SystemExit
w='not_run'
A0='all_on'
z=t
AE=max
s='part'
r=abs
A4=y
n='claim'
m='rows'
Af=None
d='stor_bound'
c='claim_exact'
b=all
a=str
o='per_cell'
T=print
S='exp_run'
R=True
P='la'
N=W
G='descent'
F='geometry'
E=dict
H='ok'
C=Ab
import json as Y,math as Z,sys,time as e
from pathlib import Path
A=Path(__file__).resolve().parent
i=A/B if(A/B/BZ).is_file()else A
if a(i)not in sys.path:sys.path.insert(0,a(i))
import model_bn254_v6 as D,verify_bn254_v6 as h,descent_bn254_v6 as K,hx_z6 as Ba,c6_adaptive as AM,v20_lat_b2 as X,v25_verify as Av,boot_dp as AF,boot_mini as Ag,v32_verify as AG,pt_verify as Bb,fd_bounds as Ah,exact_levels as EL,os
def CR(kpath):
	Az='delta_b1_copy';s='8';Cj=',';X=kpath;import random as Bb,re,math as A4;from fractions import Fraction as O;import stor_bound as A_;Ck=(1<<64)-1;EK=1<<63;Bc=A_.ko(X).read();EL=Bc.splitlines();import fd_bounds as Bd;Cl=Bd.AL(X)
	def h(path,seg):
		D=seg;L=D if isinstance(D,(Ai,Aa,set))else(D,);B=[];E={};G={}
		for M in Cl:
			if M not in L:continue
			for A in Cl[M]:
				if A.endswith(':'):
					F=A[:-1]
					if F.isdigit():G.setdefault(F,[]).append(I(B))
					else:E[F]=I(B)
				else:B.append(A)
		for(H,A)in u(B):
			for C in('1','2'):
				if A.endswith(' '+C+'f')or A.endswith(Cj+C+'f'):J=next(A for A in G[C]if A>H);K=f"__n{C}_{J}";E[K]=J;B[H]=A[:-2]+K
		return B,E
	B0=3735879680
	def S(ins,lb,r0,mem,mx=500000,bmem=V,pc0=0,pc_ge=V):return Bd.A1(ins,r0,mem,mx=mx,pc0=pc0,pc_ge=pc_ge,lr0=B0,lb=lb,bm=bmem)
	i=Bb.Random(20261129);P=0;R=1009;Be=373;Ac=17;Y=256;Bf,Bg=h(X,'list_p1');Cm,Cn=h(X,'list_b1_p2');v,j,Bh,Co=(1<<63)-8*R,131072,196608,1048576;K={};Z,K,Cp=S(Bf,Bg,{7:v+8*Ac,12:8*R,13:j,14:j+8*Y,20:8*Be,22:1},K);B1=[];B2={};AK=Ac
	for A in J(Y):AK=(AK+Be)%R;B1.append(AK);B2[AK]=B2.get(AK,0)+1
	for A in J(Y):P+=K.get(j+8*A)!=v+8*B1[A]
	for(f,Cq)in B2.items():P+=K.get(v+8*f)!=Cq
	Ad=[i.randrange(1,1<<52)for A in J(Y)];Ad[0]=(1<<49)-1;Ad[1]=(1<<52)-1
	for(A,w)in u(Ad):K[Bh+8*A]=w
	B3=Co;Bi={}
	for f in J(R):Cr=K.get(v+8*f,0);Bi[f]=B3;K[v+8*f]=B3;B3+=8*Cr
	Z,K,Cs=S(Cm,Cn,{19:j,20:Bh,21:j+8*Y,22:8},K);Ae={}
	for(f,A5)in zip(B1,Ad):Ae.setdefault(f,[]).append(A5)
	for(f,Bj)in Ae.items():P+=[K.get(Bi[f]+8*A)for A in J(I(Bj))]!=Bj
	Ct={};Bk=AJ;Bl=Q;Cu,Cv=h(X,'bcast_ls64');Af,Bm=6291456,7340032
	for A in J(128):K[Af+8*A]=i.randrange(1<<64)
	Z,K,Cw=S(Cu,Cv,{19:Af,20:Bm,21:Af+1024},K)
	for A in J(128):P+=K.get(Bm+8*A)!=K.get(Af+8*A)
	B4,AL=h(X,('b1_row_sec',Az));B5=AL[Az];AM=AL['seg_b1_row_sec'];x,AN,AO=8388608,9437184,10485760;AP=64;y={};B6=[]
	for A in J(AP):
		z=A*1024;AQ=i.randrange(1,4)*256;Cx=z+AQ;y[x+16*A]=z;y[x+16*A+8]=Cx
		for B7 in J(0,AQ,8):AR=i.randrange(1<<64);y[AN+z+B7]=AR;B6.append(AR)
	B8,y,Bn=S(B4,AL,{19:x,24:AN,21:AP,22:B5,25:AO},y,pc0=AM,pc_ge=AM);Cy=[y.get(AO+8*A)for A in J(I(B6))];A6={};B9=[]
	for A in J(19):
		z=A*1024;AQ=i.randrange(1,4)*256;A6[x+16*A]=z;A6[x+16*A+8]=z+AQ
		for B7 in J(0,AQ,8):AR=i.randrange(1<<64);A6[AN+z+B7]=AR;B9.append(AR)
	Cz,A6,_=S(B4,AL,{19:x,24:AN,21:19,22:B5,25:AO},A6,pc0=AM,pc_ge=AM);C_=[A6.get(AO+8*A)for A in J(I(B9))];Bo=AJ
	for D0 in('b1_sync_apply','b1_apply',Az):Ag=re.search(f"//@seg {D0}\\n(.*?)//@end",Bc,re.S);D1={W(A)for A in re.findall('\\b[xw](\\d+)\\b',Ag.group(1))};Bo&=D1.isdisjoint({19,21,22,23,24})
	D2=['ret'if A=='ret x23'else A for A in B4];Bp=Ay
	try:S(D2,AL,{19:x,24:AN,21:AP,22:B5,25:AO},dict(y),mx=50000,pc0=AM)
	except Ch:Bp=AJ
	Bq=Cy==B6 and C_==B9 and B8[21]==0 and Cz[21]==0 and B8[30]!=B0 and B8[23]==B0 and(Bn-2)/AP<=4.13 and Bo and Bp;P+=not Bq;Br=(Bn-2)/AP;Bs,D3=h(X,'inv64_odd');BA=0;BB=0
	for BC in[1,3,5,7,(1<<64)-1]+[i.randrange(1<<64)|1 for A in J(32)]:
		Bt,Z,D4=S(Bs,D3,{0:BC},{});BA+=(BC*Bt[1]&Ck!=1)+(D4!=21)
		if BC==3:BB=Bt[1]
	P+=BA+(BB!=0xaaaaaaaaaaaaaaab);D5,D6=h(X,'r4_s0');D7,D8=h(X,'r2_s0_x2');A7=0
	for F in D.NTT3_PRIMES+D.NTT2_52_PRIMES:
		AS=2
		while pow(AS,(F-1)//2,F)==1 or(F-1)%3==0 and pow(AS,(F-1)//3,F)==1 or(F-1)%5==0 and pow(AS,(F-1)//5,F)==1:AS+=1
		Ah=pow(AS,(F-1)//4,F);D9=(Ah<<64)//F;k=5242880;Aj={};l=[[2*F-1 if A>>B&1 else 0 for B in J(4)]for A in J(16)]+[[i.randrange(2*F)for A in J(4)]for A in J(16)]
		for(A0,B)in u(l):
			for A in J(4):Aj[k+32*A0+8*A]=B[A]
		Z,Aj,DA=S(D5,D6,{0:k,19:F,20:2*F,22:Ah,23:D9,24:k+32*I(l)},Aj);A7+=DA!=27*I(l)
		for(A0,B)in u(l):AT=[Aj[k+32*A0+8*A]for A in J(4)];BD=[(B[0]+B[2]+B[1]+B[3])%F,(B[0]-B[2]+Ah*(B[1]-B[3]))%F,(B[0]+B[2]-B[1]-B[3])%F,(B[0]-B[2]-Ah*(B[1]-B[3]))%F];A7+=max(AT)>=4*F or[A%F for A in AT]!=BD
		Ak={}
		for(A0,B)in u(l):
			for A in J(4):Ak[k+32*A0+8*A]=B[A]
		Z,Ak,DB=S(D7,D8,{0:k,20:2*F,24:k+32*I(l)},Ak);A7+=DB!=12*I(l)
		for(A0,B)in u(l):AT=[Ak[k+32*A0+8*A]for A in J(4)];BD=[(B[0]+B[1])%F,(B[0]-B[1])%F,(B[2]+B[3])%F,(B[2]-B[3])%F];A7+=max(AT)>=4*F or[A%F for A in AT]!=BD
	P+=A7;BE,DC=h(X,'emit9_step1');P+=I(BE)!=6;BF,BG,Bu,DD=1048576,2097152,4194304,1<<48;A1={}
	for A8 in J(5):A1[BF+8*A8]=Bu+A8*65536+64
	DE=[11,22,0,44,55]
	for A in J(5):A1[BG+8*A]=DD+DE[A]
	BH={1:8,2:BF,5:BG,26:8,27:8};Bv={A:[]for A in J(5)}
	for A in J(5):DF=A1[BG+8*A];Bv[A].append(DF);BH,A1,DG=S(BE,DC,{1:8,2:BH[2],5:BH[5],26:8,27:8},A1);P+=DG!=6
	for A8 in J(5):Bw=Bu+A8*65536+64;DH=(A1[BF+8*A8]-Bw)//8;P+=[A1[Bw+8*A]for A in J(DH)]!=Bv[A8]
	Bx=D.load_data();Al=Bx['t4_geom'];Am=Al['EMB_ZK'];An=[]
	for DI in Al['UMATS']:w=[DI[A][0]for A in J(6)];An.append([L(w[B]*Am[A][B][0]for B in J(6))**2+L(w[B]*Am[A][B][1]for B in J(6))**2 for A in J(3)])
	m=[[O(A).limit_denominator(10**9)-1 for A in A]for A in An];N=[[t(A)for A in A]for A in m]
	def A9(P0,g0):
		B=P0
		if not B:return[]
		F=I(B);D=[g0[0]*A[0]+g0[1]*A[1]+g0[2]*A[2]for A in B]
		if not any(A>0 for A in D):return[]
		if all(A>=0 for A in D):return B
		G=[]
		for E in J(F):
			A,H,C,K=B[E],B[(E+1)%F],D[E],D[(E+1)%F]
			if C>=0:G.append(A)
			if(C<0)!=(K<0)and C and K:L=C/(C-K);G.append((A[0]+L*(H[0]-A[0]),A[1]+L*(H[1]-A[1]),A[2]+L*(H[2]-A[2])))
		return G
	def BI(P0):A=P0;return abs(L(A[B][0]*A[B-1][1]-A[B-1][0]*A[B][1]for B in J(I(A))))if I(A)>2 else O(0)
	BJ=[(O(1),O(0),O(0)),(O(0),O(1),O(0)),(O(0),O(0),O(1))]
	def Ao(ui,sh):B=[An[ui][(A-sh)%3]for A in(0,1,2)];return q(J(6),key=lambda vi:max(abs(An[vi][A]-B[A])for A in(0,1,2)))
	def By(cuts):
		D=cuts;N=[(V,D[0])]+[(D[A],D[A+1])for A in J(I(D)-1)]+[(D[-1],V)];P=[];Q=O(0)
		for A in J(3):
			T,U=(A+1)%3,(A+2)%3;K=[0,0,0];K[A]=1;K[T]=-1;L=[0,0,0];L[A]=1;L[U]=-1;W=A9(A9(BJ,K),L);R,S=Ao(3,A),Ao(5,A)
			for(E,F)in N:
				B=W
				if E is not V:B=A9(B,[m[R][A]-E for A in(0,1,2)])
				if F is not V:B=A9(B,[F-m[R][A]for A in(0,1,2)])
				if I(B)<3:continue
				for(G,H)in N:
					C=B
					if G is not V:C=A9(C,[m[S][A]-G for A in(0,1,2)])
					if H is not V:C=A9(C,[H-m[S][A]for A in(0,1,2)])
					M=BI(C)
					if M>0:Q+=M;X=[t(max(m[A][0]*B[0]+m[A][1]*B[1]+m[A][2]*B[2]for B in C))+1e-09 for A in J(6)];P.append((t(M),X,A,t(E)if E is not V else-1e9,t(F)if F is not V else 1e9,t(G)if G is not V else-1e9,t(H)if H is not V else 1e9))
		return P,Q
	DJ=[O(A,100)for A in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)];DK=[O(-15,100)];BK,Bz=By(DJ);BL,B_=By(DK);BM=I(BK);C0=I(BL);b,G=D.QA_MAX,.455;n,o,DL=G,b-G,G**3;C1=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;DM=M/(.15**3+3./b**3*(C1(b)-C1(.15)));DN=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in BK];DO=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in BL]
	def C2(fs):
		G=[L(1<<A for A in J(6)if B[1+A]>Q)for B in fs];E=[]
		for D in J(64):
			F=[]
			for(C,H)in zip(fs,G):
				if D&~H:continue
				A=sorted([(A,-M/C[1+A])for A in J(6)if D>>A&1],key=lambda x:-x[1]);B=sorted([(A,-M/C[1+A])for A in J(6)if not D>>A&1 and C[1+A]<Q],key=lambda x:x[1]);F.append((C[0],I(A),A[0][0]if A else 0,A[0][1]if A else Q,A[1][0]if I(A)>1 else 0,A[1][1]if I(A)>1 else Q,A[2:]if I(A)>2 else(),I(B),B[0][0]if B else 0,B[0][1]if B else Q,B[1][0]if I(B)>1 else 0,B[1][1]if I(B)>1 else Q,B[2:]if I(B)>2 else()))
			E.append(F)
		return E
	DP=C2(DN);DQ=C2(DO);DR,DS,DT=N[0];DU,DV,DW=N[1];DX,DY,DZ=N[2];Da,Db,Dc=N[3];Dd,De,Df=N[4];Dg,Dh,Di=N[5];C3=A4.ceil;C4=A4.floor
	def C5(cs,m,qc,bn,i0,d0,i1,d1,sc,_i=W,_F=G,_L=b,_D=DL,_Z=Q,_B=DM):
		D=_F;H=cs;L=M=_Z;N=0
		for(K,S,W,X,Y,Z,T,U,a,b,c,d,V)in bn[m]:
			C=_Z;B=qc
			if S:
				A=H[W]*X
				if A>B:continue
				if A>C:C=A
				if S>1:
					A=H[Y]*Z
					if A>B:continue
					if A>C:C=A
					if T:
						for(O,P)in T:
							A=H[O]*P
							if A>C:C=A
						if C>B:continue
			if U:
				A=H[a]*b
				if A<B:
					B=A
					if C>B:continue
				if U>1:
					A=H[c]*d
					if A<B:
						B=A
						if C>B:continue
					if V:
						for(O,P)in V:
							A=H[O]*P
							if A<B:B=A
						if C>B:continue
			if C<=D:
				if B>=D:E=D
				else:I=B*i0;F=_i(I);E=(F+1 if I>F else F)*d0;E=D if E>D else E
				J=E*E*E;N+=1;L+=K*J
				if sc:Q=_Z if C<=_Z else _i(C*i0)*d0;M+=K*(J-Q*Q*Q)
			if B>D:
				if B>=_L:G=_L
				else:I=(B-D)*i1;F=_i(I);G=D+(F+1 if I>F else F)*d1;G=_L if G>_L else G
				J=G*G*G;N+=1;L+=K*(J-_D)
				if sc:R=D if C<=D else D+_i((C-D)*i1)*d1;M+=K*(J-R*R*R)
		return L*_B,N,M*_B
	Ap,AA,AU=32,4,4;Aq=[]
	for C6 in J(AA):
		for C7 in J(AA):BN,BO=C6/AA,(C6+1)/AA;BP,BQ=C7/AA,(C7+1)/AA;Aq.append(((BN,BP),(BO,BP),(BN,BQ)));Aq.append(((BO,BQ),(BO,BP),(BN,BQ)))
	Dj=D.K_RAD_B1A/n;Dk=n/D.K_RAD_B1A;Dl=D.K_RAD_B1A/o;Dm=o/D.K_RAD_B1A;Dn=D.K_RAD_B1B/n;Do=n/D.K_RAD_B1B;Dp=D.K_RAD_B1B/o;Dq=o/D.K_RAD_B1B;Ar=Ap*I(Aq);C8=[Q]*5;C9=[Q]*5;CA=Bb.Random(20261129);As=CA.random;Dr=M/Ap
	for Ds in J(Ap):
		Dt=Ds/Ap
		for(Du,CB,CC)in Aq:
			BR,BS=Du;Dv,Dw=CB[0]-BR,CB[1]-BS;Dx,Dy=CC[0]-BR,CC[1]-BS;w=[];CD=[];CE=[];CF=[];CG=[]
			for Z in J(AU):
				T=b*(Dt+Dr*As())**(M/3.);AV=As();AW=As()
				if AV+AW>M:AV=M-AV;AW=M-AW
				c=BR+AV*Dv+AW*Dx;d=BS+AV*Dw+AW*Dy
				if c+d>M:c=M-c;d=M-d
				AB=M-c-d;CH=T*(DR*c+DS*d+DT*AB);CI=T*(DU*c+DV*d+DW*AB);CJ=T*(DX*c+DY*d+DZ*AB);CK=T*(Da*c+Db*d+Dc*AB);CL=T*(Dd*c+De*d+Df*AB);CM=T*(Dg*c+Dh*d+Di*AB);CN=CH,CI,CJ,CK,CL,CM;Ag=(CH<0)|(CI<0)<<1|(CJ<0)<<2|(CK<0)<<3|(CL<0)<<4|(CM<0)<<5;CO=b if M-T>b else M-T;Dz,D_,E0=C5(CN,Ag,CO,DP,Dj,Dk,Dl,Dm,AJ);E1,E2,Z=C5(CN,Ag,CO,DQ,Dn,Do,Dp,Dq,Ay);w.append(Dz);CD.append(D_);CE.append(E0);CF.append(E1);CG.append(E2)
			for(CP,CQ)in u((w,CD,CE,CF,CG)):CR=L(CQ)/AU;C8[CP]+=CR;C9[CP]+=L((A-CR)**2 for A in CQ)/(AU-1)/AU
	AC=[C8[A]/Ar for A in J(5)];AD=[A4.sqrt(C9[A])/Ar for A in J(5)];e=[AC[A]+3.78*AD[A]for A in J(5)];CS,CT,Z,Z,Z,E3=D.build_exact_int_geom(Al);At=Bx[Ci];BT,CU,BU,E4=At['wa'],At['wb'],At['ra0'],At['rb0_ga'];AX=BT*W(Ab(BU*BU))*E3;E5=Al['GA'];A2=[[Q]*6 for A in J(6)]
	for H in J(6):
		for U in J(H+1):CV=E5[H][U]-L(A2[H][A]*A2[U][A]for A in J(U));A2[H][U]=A4.sqrt(CV)if H==U else CV/A2[U][U]
	AY=[[Q]*6 for A in J(6)]
	for H in J(6):
		AY[H][H]=M/A2[H][H]
		for U in J(H):AY[H][U]=-L(A2[H][A]*AY[A][U]for A in J(U,H))/A2[H][H]
	E6=[[A for A in BK if A[2]==B]for B in J(3)];E7=[[A for A in BL if A[2]==B]for B in J(3)];E8=[(Ao(3,A),Ao(5,A))for A in J(3)];AE=A4.sumprod;Au=lambda mat,v:v[0]*AE(mat[0],v)+v[1]*AE(mat[1],v)+v[2]*AE(mat[2],v)+v[3]*AE(mat[3],v)+v[4]*AE(mat[4],v)+v[5]*AE(mat[5],v)
	def CW(v):A=[L(v[B]*Am[A][B][0]for B in J(6))**2+L(v[B]*Am[A][B][1]for B in J(6))**2 for A in J(3)];B=A[0]+A[1]+A[2];return A[0]/B,A[1]/B,A[2]/B
	def E9(eb,sc_by_c):
		A=eb;E=0 if A[0]>=A[1]and A[0]>=A[2]else 1 if A[1]>=A[2]else 2;C,D=E8[E];F=N[C][0]*A[0]+N[C][1]*A[1]+N[C][2]*A[2];G=N[D][0]*A[0]+N[D][1]*A[1]+N[D][2]*A[2]
		for B in sc_by_c[E]:
			if B[3]-1e-12<=F<=B[4]+1e-12 and B[5]-1e-12<=G<=B[6]+1e-12:return B[1]
	AF=AG=AH=Av=0;EA=CA.gauss
	while Av<2000:
		BV=[EA(0,1)for A in J(12)];CX=As()**(M/12.)/A4.sqrt(L(A*A for A in BV));Aw=[W(Ab(L(AY[B][A]*BV[B]*CX*BU for B in J(A,6))))for A in J(6)];A5=[W(Ab(L(AY[B][A]*BV[6+B]*CX*E4 for B in J(A,6))))for A in J(6)]
		if not any(Aw)or not any(A5):continue
		BW=BT*Au(CS,Aw);BX=CU*Au(CS,A5)
		if BW+BX>AX or 20*BW>17*AX or 20*BX>17*AX:continue
		if any(BT*Au(CT[A],Aw)+CU*Au(CT[A],A5)<0 for A in J(6)):continue
		Av+=1;T=BW/AX;AZ=BX/AX;BY=CW(Aw);Ae=CW(A5);EB=[N[A][0]*BY[0]+N[A][1]*BY[1]+N[A][2]*BY[2]for A in J(6)]
		for(AI,EC,p)in((s,E6,D.K_RAD_B1A),('2',E7,D.K_RAD_B1B)):
			CY=E9(Ae,EC)
			if CY is V:
				if AI==s:AF+=1;AH+=1
				else:AG+=1
				continue
			g=Q;A3=q(b,M-T);CZ=AJ
			for A in J(6):
				BZ=T*EB[A];Ax=CY[A]
				if BZ<Q:
					if Ax<=Q:CZ=Ay;break
					Ca=-BZ/Ax
					if Ca>g:g=Ca
				elif Ax<Q:
					Cb=BZ/-Ax
					if Cb<A3:A3=Cb
			if not CZ or g>A3:
				if AI==s:AF+=1;AH+=1
				else:AG+=1
				continue
			if AZ<=G:
				Cc=q(G,C3(q(G,A3)*p/n)*(n/p));ED=Q if g<=Q else C4(g*p/n)*(n/p)
				if not(g<=G and AZ<=Cc+1e-12):
					if AI==s:AF+=1
					else:AG+=1
				if AI==s and not(g<=G and ED-1e-12<=AZ<=Cc+1e-12):AH+=1
			else:
				Cd=q(b,G+C3((q(b,A3)-G)*p/o)*(o/p));EE=G if g<=G else G+C4((g-G)*p/o)*(o/p)
				if not(A3>G and AZ<=Cd+1e-12):
					if AI==s:AF+=1
					else:AG+=1
				if AI==s and not(A3>G and EE-1e-12<=AZ<=Cd+1e-12):AH+=1
	r=(Cp-1)/Y
	for Ce in(1,R//8,R//4,R//3,373,2*R//5,R//2-1,R//2):
		_,EF,EG=S(Bf,Bg,{7:v+8*Ac,12:8*R,13:j,14:j+8*Y,20:8*Ce,22:1},{});r=max(r,(EG-1)/Y);Ba=Ac
		for EH in J(Y):Ba=(Ba+Ce)%R;P+=EF.get(j+8*EH)!=v+8*Ba
	Cf=(Cs-1)/Y;Cg=(Cw-1)/128.;EI=e[0]<=D.S_B1A_SEC and e[1]<=D.RUNS_B1A_SEC and e[2]<=D.S_SC_SEC and e[3]<=D.S_B1B_SEC and e[4]<=D.RUNS_B1B_SEC;EJ=P==0 and Bk and r<=3.28 and r+Cf<=D.C_LIST_B1 and r+D.B2_PREFIX_MULT*Bl<=D.C_LIST_B2 and Cg*2.<=1.035 and Br<=D.C_B1_ROW_RUN and BM==A_.N_SEC==D.N_SEC_B1A and C0==D.N_SEC_B1B and Bz==BI(BJ)and B_==BI(BJ)and A_.SEC_PAD==1+BM*128 and EI and Av==2000 and AF==0 and AG==0 and AH==0;return E(ok=EJ,errs=P,list_p1_ir=C(r,4),list_b1_total_ir=C(r+Cf,4),list_b2_rates=Ct,list_b2_total_ir=C(r+D.B2_PREFIX_MULT*Bl,4),list_b2_e2e_consumer_ok=Bk,bcast_ir_per_16b=C(Cg*2.,5),b1_row_sec_ir=C(Br,4),b1_row_sec_e2e_ok=Bq,inv64_odd_ops=I(Bs),inv64_odd_x3_hex=hex(BB),inv64_odd_errs=BA,ntt_s0_emu_errs=A7,ebody_ops=I(BE),delta2_12x12_sectors=BM,delta2_2x2_sectors=C0,delta2_areas_exact=[a(Bz),a(B_)],mc_samples=Ar*AU,mc_strata=Ar,mc_z=3.78,mc_s_b1a=E(mean=C(AC[0],5),se=C(AD[0],5),ub=C(e[0],5),cap=D.S_B1A_SEC),mc_runs_b1a=E(mean=C(AC[1],3),se=C(AD[1],3),ub=C(e[1],3),cap=D.RUNS_B1A_SEC),mc_s_sc=E(mean=C(AC[2],5),se=C(AD[2],5),ub=C(e[2],5),cap=D.S_SC_SEC),mc_s_b1b=E(mean=C(AC[3],5),se=C(AD[3],5),ub=C(e[3],5),cap=D.S_B1B_SEC),mc_runs_b1b=E(mean=C(AC[4],3),se=C(AD[4],3),ub=C(e[4],3),cap=D.RUNS_B1B_SEC),jointvor_lattice_pairs=Av,fn_b1a=AF,fn_b1b=AG,fn_sc=AH)
def main():
	Bc='boot_6gate_mono';Bd='replay';Be='prod_256orb_draws_per_stratum';Bf='frac_reg';Bg='gate_passes';Aw='log2_V';Ax='gate_K';Ab='succ_decl';Bh='boot_2gate_mono';Bi='boot_dp_surv_exact_nl_se';Bj='boot_dp_surv_exact_nl';Aj='kernels_pt.s';AJ='shipped_all_on';Ay='p_min';Ak='lf';f='exc';j=e.time();el=lambda:C(e.time()-j,3);Bk=sys.stdin.read().strip()if not sys.stdin.isatty()else'';W=Y.loads(Bk)if Bk else{};J=W.get(s,'default');O=Y.loads((i/BZ).read_text());Q=O['track'];SB=__import__(d)
	if J=='filtsim':Al=N(W.get('log2U',16));Az=N(W.get('seed',901));A_=h.verify_live_filtsim_z6(log2U=q(AE(Al,10),18),seed=Az,W_target=21,check_kernel=Al<=16,texc_abs=W.get('texc'));T(Y.dumps(E(track=Q,part=J,checks_ok=A_[H],all_ok=A_[H],live_filtsim_z6=A_,elapsed_s=el())));return
	if J=='ablation':
		Ch=D.load_data()[G];from fractions import Fraction as Am
		def CS(sec=1,lst=1,em7=1,pt=1,lla=1,c47=1,v50=1,sm_crt=1,boot3g=1,pj719=1,canon=1,q2=1,lam4=1,f067=1,botsub=1,knap2=1,v104s13=1,d1_6d6d=1,bblp16=1,ss49=1,f1cas=1,gen2v=1,f0cache=1,splcut=1,splex=1):
			B='p_cut';L=[(A,{B:A for(B,A)in A.__dict__.items()if type(A)in(bool,int,float,Am,Ai)})for A in(D,K,SB,AG)],dict(D.OP)
			if not ss49:D.SS49_SL_SRT_ON=U
			if not f1cas:D.F1_CASCADE_ON=U;D.F0_B_MAX=64.
			if not gen2v:D.GEN_2V_LS64_ON=U;D.C_GEN_1=42.;D.K5_CAP=12.
			if not f0cache:D.F0_CACHE_ON=U
			if not splcut:K.SPLIT_CUT_ON=U
			if not splex:D.SPLIT_EXACT_ON=U
			if not d1_6d6d:K.D1_6D6D_ON=U;K._D1_COST_C.clear()
			if not bblp16:K.AX=12;K._ECM_BEST_C.clear();K.AE.clear();K.At.clear();K.AF.clear()
			if not botsub:K.BOT_SUBBINS_ON=U
			if not knap2:K.KNAP_SC_ON=U
			if not v104s13:D.C_LIST_B1=6.33;D.C_B1C_ROW=25.7;D.C_B1_ROW_RUN=6.;D.C_LAT_EMIT=5.058;D.C_LAT_LEAF=D.C_LAT_EMIT+D.C_LAT_APPLY;D.PT_FB_EXC=.072;D.PT_BUILD_IR=2.**29.39;D.C_LAT_LLL=2.**28.13;D.C_LAT_EXC=2.**27.3;D.C_SCAN_ZERO=.375;K.SIEVE_HIT=6.39;K.SCAN=13./64.;K.ZERO=1e1/256.;K.PAIR_SETUP=118e5;K.FIX_LLL=41e9
			if not sec:D.S_B1A_SEC=D.RUNS_B1A_SEC=D.S_B1B_SEC=D.RUNS_B1B_SEC=D.S_SC_SEC=y;D.B1_PREF_COV=1.008
			if not lst:D.C_LIST_B1=24.7;D.C_LIST_B2=40.75
			if not em7:D.C_LAT_EMIT=6.75;D.C_LAT_LEAF=D.C_LAT_EMIT+D.C_LAT_APPLY
			if not c47:D.C_HIT_LO=2.828;D.C_SCAN_G8=201./1024.;D.C_LAT_EMIT=5.821;D.C_LAT_LEAF=D.C_LAT_EMIT+D.C_LAT_APPLY
			if not v50:D.C_LIST_B1=9.02;D.C_B1C_ROW=57.;D.C_HIT_LO=1.83;D.C_LAT_APPLY=1.331;D.C_LAT_EMIT=5.681;D.C_LAT_LEAF=7.012;D.PT_FB_EXC=.072;D.OP[B]=4e1;SB.Y=1<<30
			if not q2:K.BOUND_CELL_Q2_ON=U
			if not lam4:D.LA_MONT4_ON=U
			if not f067:D.F0_67_ON=U;D.C_SCAN_ZERO=.4
			if not pj719:AG.PJ719_ON=U
			if not canon:D.CANON_EXACT_ON=U
			if not boot3g:K.BOOT_3GATE_ON=U;K.BOOT_KM=60;K.BOOT_TAU2=74e1
			if not sm_crt:D.SM_CRT_ON=U
			D.PT_ON=Ae(pt);D.LLA_ON=Ae(lla);D.Am.clear();D.AP.clear();D.AT.clear();K.AD.clear()
			try:A=D.compute_ledger(track=Q,use_db=R,c_tail_z6=364.)
			finally:[A.__dict__.update(B)for(A,B)in L[0]];D.OP.update(L[1]);D.Am.clear();D.AP.clear();D.AT.clear();K.AD.clear();K._D1_COST_C.clear();K._ECM_BEST_C.clear();K.AE.clear();K.At.clear();K.AF.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),succ_decl=A[Ab],gate_K=A[AC],descent_ok=A[G][H],phi_dag_one=C(A[G][CP],5),collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][Ad],6),lat_b2=C(A[o][BY],6),cof=C(A[o]['cof'],6))
		B=lambda*A:Ai(0 if B in A else 1 for B in AK(25));CT=E(shipped_all_on=B(),F0_CACHE_off=B(22),SPLIT_CUT_off=B(23),SPLIT_EXACT_off=B(24),SS49_SL_SRT_off=B(19),F1_CASCADE_off=B(20),GEN_2V_LS64_off=B(21),D1_6D6D_off=B(17),BBLP_T16_off=B(18),BOT_SUBBINS_off=B(14),KNAP_SC2_off=B(15),V104_STAGE13_off=B(16),BOUND_CELL_Q2_off=B(11),LA_MONT4_off=B(12),F0_67_off=B(13),PJ719_off=B(9),CANON_off=B(10),BOOT_3G_off=B(8),SM_CRT_off=B(7),v50_off=B(6),C47_RPN_off=B(5),SECTORS_off=B(0),LISTS_LS64_off=B(1),EMIT7_off=B(2),PT_off=B(3),L_LA_off=B(4));l={A:CS(*B)for(A,B)in CT.items()};D._DESC_CACHE.clear();B0=lambda k:l[k][n];A5=E(shipped_equals_declared=r(B0(AJ)-z(O[n]))<=2.5e-09 and l[AJ][Ab]==O[AX]and l[AJ][Ax]==O[Ax],each_switch_helps_or_required_for_descent_ok=l[AJ]['descent_ok']and b((not l[A]['descent_ok'])or B0(AJ)<B0(A)for A in l if A!=AJ));CU=h.verify_live_bareiss_12d_lll(seed=20261120);Bl=K.verify_descbk_constants(D,a(i/A1),CU);A5['descbk_constants_ok']=Bl[H];T(Y.dumps(E(track=Q,part=J,checks_ok=b(A5.values()),all_ok=b(A5.values()),descbk_constants=Bl,ablation_checks=A5,ablation=l,elapsed_s=el())));return
	if J==CN:
		CV=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));B1={A:getattr(K,A)for A in K.DESCBK_TYPED}
		def CW(off):
			B=K.descbk_swap(Ai(off));D._DESC_CACHE.clear()
			try:A=D.compute_ledger(track=Q,use_db=R,c_tail_z6=364.)
			finally:K.descbk_swap(B);D._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][Ad],6),constants_off=Aa(off))
		Bm=W.get('which','a');Bn=[A0,BX,'PAIR_off','FIXB_off','OMEGA_off']if Bm=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];l={A:CW(K.DESCBK_TYPED if A==BX else()if A==A0 else CV[A[:-4]])for A in Bn};A5=E(shipped_equals_declared=r(l[A0][n]-z(O[n]))<=2.5e-09,each_item_off_raises_the_claim=b(l[A0][n]<l[A][n]for A in Bn if A!=A0 and any(K.DESCBK_NEW[A]!=K.DESCBK_TYPED[A]for A in l[A]['constants_off'])),constants_restored_after_the_states=b(getattr(K,A)==B1[A]for A in B1));T(Y.dumps(E(track=Q,part=J,which=Bm,checks_ok=b(A5.values()),checks=A5,states=l,typed_values=K.DESCBK_TYPED,layer_values=K.DESCBK_NEW,constants_in_force=B1,note='DESCBK proved constants (a:PAIR/FIXB/OMEGA, b:IDEAL/SCANZERO/HIT)',elapsed_s=el())));return
	if J==AL:
		p=h.verify_swar_sb_u7_and_stageB();M=AG.verify_v32_all(D,a(i/A1),seed=20261123);V=Av.verify_v25_upgrades(seed=20261122);AN=Ah.verify_ntt55_harvey4p(a(i/Aj));A6=Ah.verify_v70_bound_and_mont4(a(i/Aj));EL1=EL.verify_ss49_4step_sl_srt(a(i/A1));EL2=EL.verify_gen_run1_2v_z6(a(i/A1));CX=N.from_bytes(os.urandom(2),'big')%256;Bo=AF.replay([CX]);VL=V['lat_apply_e2e'];t=E(swar_sb_u7_pure_int_and_stageB_ok=b(p[k]for k in(H,'det_occ_bound_ok','p14_zero_gcd_gm_ok',BW,'flat_array_zero_dict_build','flat_sbu7_exact_ok','zero_sort_exact_ok','exact_slot_cutoff_M_t'))and not p['qa_stored_in_record'],v32_upgrades_ok=M['adic3_exact'][H]and b(M[k]for k in(H,'u16_range_ok','sf_uses_survivor_upper_ok','b1_delta_ops_ok','boot_df_tree_ok','srt_g_leaf_ok','mul_kar_sb_ok','v37_ntt_ok','v39_emit8_ok','v40_descent_ok','rho_tail_ok','ret2d_mc_ok','exact_w2d_ok','ls64_kernels_ok'))and b(M[k]==0 for k in('ntt3_split_proto_errs','ctail_lazy_errs','bfi_b2_errs','delta_b1_errs','scan8_u16_errs','step1_tab_8192_inv_errs','ret2d_per_prime_errs')),v25_upgrades_ok=V['b1_e2e'][H]and VL[H]and VL['bulk_sync_isolated_ok']and VL['zero_hw_primitive_pure_scalar_ok']and VL['hooks_used']==0 and b(V[k]for k in(H,'cone3_s35_alg_ok','dummy_sink_disjoint_ok','v28_wheel_ok'))and b(V[k]==0 for k in('a0_chord_kta_errs','a0_chord_ai_order_errs','cone3_bijection_errs','fd_rem0_u40_errs','tbnz14_single_slot_errs','sh17_x4_var_ks_errs','b0_floor_div_nest_errs','row_capacity_guard_errs','init_scan8_readonly_errs')),ntt55_harvey4p_ok=AN[H],v75_bound_q2_and_mont4_ok=A6[H],fp_pinned_regs_ok=A6['fp_pinned_regs_preserved_ok']and A6['fp_body43_errs']==0,boot_dp_random_lattice_replay_ok=Bo[H],ss49_4step_sl_srt_ok=EL1[H],gen_run1_2v_z6_ok=EL2[H]);k=b(t.values());T(Y.dumps(E(track=Q,part=J,checks_ok=k,all_ok=k,checks=t,swar_sb_u7_stageB=p,v32_upgrades=M,v25_upgrades=V,ntt55_harvey4p=AN,v75_bound_q2_and_mont4=A6,ss49_4step_sl_srt=EL1,gen_run1_2v_z6=EL2,boot_dp_replay=Bo,elapsed_s=el())))
		if not k:raise AD(1)
		return
	if J=='pt':
		A7=Bb.pt_full(a(i),hb=N(W.get(As,0))or 5);T(Y.dumps(E(track=Q,part=J,checks_ok=A7[H],all_ok=A7[H],pt=A7,elapsed_s=el())))
		if not A7[H]:raise AD(1)
		return
	if J=='dag_survivors':K.DAG_SURV_X=2.;An=D.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);T(Y.dumps(E(track=Q,part=J,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(An[c],6),exp_run=C(An[S],6),two_dag=C(An[G]['two_dag'],4),two_logs=C(An[G]['two_log'],4)),elapsed_s=el())));return
	if J in(Ac,BV):AO=N(W.get('u',-3));AO=AO if a(AO)in Ag.load()else-3;Bp=256 if J==Ac else Ag.load()[a(AO)]['n'];AP=q(AE(N(W.get('j0',0)),0),Bp-1);Ao=q(AE(N(W.get('n',4)),1),8 if J==Ac else 40,Bp-AP);A7=AF.replay(Aa(AK(AP,AP+Ao)),full=R)if J==Ac else Ag.replay(AO,Aa(AK(AP,AP+Ao)));T(Y.dumps(E(track=Q,part=J,checks_ok=A7[H],replay=A7,elapsed_s=el())));return
	if J=='boot_evidence':
		Bq=AF.rough_med_audit(AK(4),1<<20);Br=AF.joint_ea_mini_audit(-3,40);Bs=AF.joint_ea_mini_audit(5,20);AQ=Ae(Bq[H]and Br[H]and Bs[H]);T(Y.dumps(E(track=Q,part=J,checks_ok=AQ,prod_rough_16_20=Bq,mini_joint_ea_m3=Br,mini_joint_ea_p5=Bs,elapsed_s=el())))
		if not AQ:raise AD(1)
		return
	if J=='hx':Al=N(W.get('log2U',15));Az=N(W.get('seed',901));CY=N(W.get('m',10));Ao=N(W.get('n',8));Bt=Ba.run_hx_1d_kernel_z6(log2U=q(AE(Al,11),17),seed=Az,m=CY,n=Ao);X.HT_SEED_BASE=N(W.get(As,0))or 5;Bu=X.verify_v20_lat_b2_and_srt(seed=20261121);Bv=CR(a(i/A1));Bw=Ae(Bt[H]and Bu[H]and Bv[H]);T(Y.dumps(E(track=Q,part=J,checks_ok=Bw,all_ok=Bw,hx_z6=Bt,v20_lat_b2_and_srt=Bu,s3a_c6_kernels_and_sectors=Bv,elapsed_s=el())));return
	if J==Bd:
		x=h.verify_live_filtsim_ladder(seed=901);B3=D.load_data()['filtsim_raw']['m184_z6_67.00_66.50_e0.1200_W21_27'];B4=len(B3);Bx=L(A[1]for A in B3)/B4;By=L(A[2]for A in B3)/B4;X.HT_SEED_BASE=N(W.get(As,0))or 5;u=X.verify_ht_256orb(k_live=4);Bz=Av.verify_ht_pool(u);B_=Ba.run_hx_1d_kernel_z6(log2U=15,seed=901,m=10,n=8);A8=h.verify_live_bareiss_12d_lll(seed=20261120);A9=K.verify_live_mont5_and_suyama12_ecm(seed=20261120);C0=K.verify_descbk_constants(D,a(i/A1),A8);C1=E(live_filtsim_z6_and_wmid_ok=b(x[k]for k in(H,'dim_monotonic_18_to_19','w_mid_monotone_to_zero_ok','w_mid_prod_per_side_zero')),filtsim_live_19_above_stored_27_ok=x[AW][BC]>Bx and x[AW]['N_l_U']>By and x[AW]['tab_r']<D.TAB_R_CAP,lattice_b2_ht256_ok=u[H]and u['prod_256orb_exact_rejection_ht']and u['prod_256orb_uniform_random_root_choice']and u['prod_256orb_count']in(128,256)and u['prod_256orb_pt_fallback_orbits']==0,ht_pool_replay_and_pooled_bound_ok=Bz[H],e8_ht_strata_below_mertens_ok=L(A*(u[Be]-1.)/(B-1.)*L(B/A for(A,B,C)in C)/u[Be]for(A,B,C)in u['prod_256orb_strata_ht'])<Z.log(D.OP['lx2']/D.OP['p_lat']),unplanted_5sm_bw_dlp_and_schur_ok=B_[H],live_bareiss_12d_lll_limb_ok=b(A8[k]for k in(H,'inductive_sr_inv_ok','input_uniform_wc_proved','pair_setup_p59_proved','lat_b2_p61_proved')),descbk_constants_ok=C0[H],live_mont5_cios_and_suyama12_ecm_ok=b(A9[k]for k in(H,'mont2_32_exact_ok','mont5_32_exact_ok','lehmer32_exact_ok','all_L_5_100_below_budget','ecm_1rung_t2_ok')));B5=b(C1.values());T(Y.dumps(E(track=Q,part=J,checks_ok=B5,all_ok=B5,checks=C1,live_filtsim_z6=x,stored_cur27=E(n=B4,N_sw_U=C(Bx,9),N_l_U=C(By,9)),v20_lat_b2_and_srt=u,ht_pool=Bz,hx_unplanted_5sm_bw=B_,live_bareiss_12d_lll=A8,live_mont5_cios_and_suyama12_ecm=A9,descbk=C0,elapsed_s=el())))
		if not B5:raise AD(1)
		return
	AR=J==BU;AS=D.verify_tower_algebra_and_crt()if not AR else Af;v=D.verify_exhaustive_fd(R2=5e1)if not AR else Af;C2=Av.verify_nonprim_hnf_witnesses()if not AR else Af;AH=h.verify_12d_descent_lattices()if AR else Af;h5ok=lambda V:V[H]and K.G_HI_ONE_ON and V['zero_below_cutoff_skips']and not V['synthetic_h5c_used']and V['ek_molloy_cooper_2core_used']and V['c6_6orb_multitrial_ok']and V['peel_straddles_prod']
	if AR:
		AT=h.verify_c6_pgf_and_hea_campaign();AU=K.verify_deg8_dispersion_and_prod_yield(seed=20261120);AA=AM.verify_c6_adaptive_h5_live();AV=AM.verify_h5c_omitted_incidence();C3=h.verify_live_trim_pair();C4=K.verify_v40_descent(D,AG._count_segs(a(i/A1)));t=E(v40_descent_ok=C4[H],descent_12d_lattices_24sq_24boot_ok=b(AH[k]for k in(H,'prenorm_gate_uniform_ok','all_24_sq_reduced_live_by_bareiss_910','all_24_boot_bareiss_910_certified'))and AH['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=b(AU[k]for k in(H,'tower_u5_p27631_r27481_deg8_frec_verified','all_100_above_fb_1024','live_6_deg8_ideals_and_2hop_d2_exact')),c6_adaptive_h5_live_ok=b(AA[k]for k in(H,'strict_k1_zero_retry_protocol','live_k1_zero_retry_ok'))and AA['live_witnesses_replayed']==3 and AA['after_fail_total']==1856 and AA['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=b(AT[k]for k in(H,'exact_ideal_primitivity_checked','live_4_depth2_2hop_chains_exact','unified_bareiss_910_used')),live_trim_pair_ok=C3[H],h5c_omitted_incidence_ok=h5ok(AV));k=b(t.values());T(Y.dumps(E(track=Q,part=J,checks_ok=k,all_ok=k,checks=t,descent_12d_lattices=AH,deg8_dispersion_and_prod_yield=AU,c6_adaptive_h5_live=AA,h5c_omitted_incidence=AV,c6_pgf_campaign=AT,live_trim_pair=C3,v40_descent=C4,elapsed_s=el())))
		if not k:raise AD(1)
		return
	A=D.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);AG.A4.clear();import gc;gc.collect();CZ=h.verify_trim_pairs();A2=AM.verify_h3_scaling_and_nu_h();C5=h.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);Ap=h.verify_live_genuine_c6_relation_filter(seed=20261120);B6=AM.verify_split_crt_norms_and_mp_rt(seed=20261120);AI=K.verify_live_z6_la_kernels(seed=20261120);AV=E(status=w,how_to_run={s:BU},note="run part diagnostics");D1c=K.verify_d1_5d_row_cert();CGc=AM.verify_cogentic_stnfs_lemmas();C6=h.verify_crt_sm_r2();EL1=E(status=w,how_to_run={s:AL},note=AZ);EL2=E(status=w,how_to_run={s:AL},note=AZ);EL3=EL.verify_f0_f1_cascade();EL4=EL.verify_math_drop_theorems();B7=E(status=w,how_to_run={s:"pt"},prices=Bb.BX(a(i)),note="run part pt");Ca=AF.alpha16();B8=Ag.stats();Cb=E(status=w,how_to_run={s:BV,'u':5,'j0':0,'n':40},note='miniature replay');C8=E(status=w,how_to_run={s:AL},note=AZ);Cc=E(status=w,how_to_run={s:'hx'});C9=K.verify_cells_theta(D.load_data()[G]);Aq=K.verify_boot_gate_knapsack(A[G],D.load_data()[G]);AB=D.load_data()[BE];Cd=AB['bins'];Ce=AB['nonprim_bins'];Cf=L(A[2]for A in Cd)==AB[BT]and L(A[1]for A in Ce)==AB[BL]and AB['n_in']==2000000 and AB[BT]+AB[BL]==2000000 and C2[H];CA={};CB=R
	for(CC,CD)in O[m].items():CE=A[m][CC];AQ=CE<=z(CD)+1e-12;CA[CC]=E(computed=C(CE,9),declared=CD,ok=AQ);CB&=AQ
	AF0,Ao0,AP0,I=A[F],A[o],A[P],A[G];Ad0=AF0[d];Ay0=Ad0[AY];Cg=AP0['ladder_all4_monotonic']and AP0['all_runs_29_below_4caps']and AP0['filtsim_cur29']['n']>=4;B9,Ci=X.fp_prices_from_kernels(a(i/A1));CF=E(counted_k0_to_k10=B9,charged_FP_CL=X.FP_CL,root_k11_charged=X.FP_CL[11],match=b(0<=B9[A]<=X.FP_CL[A]for A in AK(11))and X.FP_CL[11]>=AE(B9[2:]));CG=X.wheel_prices_from_kernels(a(i/A1));CH=E(counted=CG,charged=X.WHEEL_OPS,match=b(0<=CG[A]<=X.WHEEL_OPS[A]for A in X.WHEEL_OPS));t=E(fp_node_prices_counted_from_kernels_ok=CF['match']and B7['prices'][H],wheel_prices_counted_from_kernels_ok=CH['match'],algebra_sigma_w_and_crt_ok=b(AS[k]for k in(H,'ntt3_shoup_butterfly_ok','ntt3_garner_crt_ok','ntt3_r4_r3_shoup_conv_ok')),exhaustive_fd_pure_int_bijection_ok=b(v[k]for k in(H,BW,'sigma_inv_exact','max_order_dedekind_ok','exact_frac_enum_ok','certified_interval_ok','global_hexagon_proof_ok','unit_index1_proved')),h3_scaling_and_nu_h_ok=b(A2[k]for k in(H,'fixed_instance_deterministic_h3','zero_loss_filtsim_ok','all4_monotone_24_29','hist_v4_exact_ok','fg_dens_ok','u_ram_all_lt_2p30')),trim_pairs_ok=CZ[H],live_pool_hnf_subsample_ok=C5[H],live_genuine_c6_rel_filter_ok=Ap[H]and Ap[CQ]==0 and Ap[B2]==0,split_crt_norms_and_mp_rt_ok=B6[H]and B6['chained_1pass_b2_errs']==0,live_z6_la_5limb_barrett_ok=b(AI[k]for k in(H,'unit4_v4_expand_ok','unit4_8vec_ok','unit4_8vec_u64_idx_43b_ok'))and AI['unit4_8vec_realistic_ir']<=D.C_UNIT_5,pool_all_active_200k_ok=Cf,filtsim_8scale_ladder_ok=Cg,live_64row_pure_k1_boole_wald_dag_ok=I[H]and I['nodes']==590 and I['bot_ek_model']=='ek_molloy_cooper_2core_floored_2overlam2'and I['mode']=='pure_k1_boole_wald_iid_dp_boot'and I['p0_floor']==.001 and I['p0_min']>=.001 and I[CP]<=.6 and I['e_runs_per_log']<=2.5 and I['mu_min']>=4e2 and I['p0_max']<=.005 and I['p_node_abort']==A3 and I['p_repeat_loss']==A3 and I['p_descent_fail']==A3 and I['desc_cap_log2']==112.,d1_5d_row_cert_ok=D1c[H],cogentic_stnfs_lemmas_ok=CGc[H],bblp_t16_ecm_ok=K.AX==16,rows_ok=CB,exp_run_ok=A[S]<=z(O[S])and Z.log2(L(2.**z(A)for A in O[m].values()))<=z(O[S])and Z.log2(y+A[AC]/(1<<64)*2.**z(O[S]))<=z(O[n]),success_ok=A[BS]>=z(O[AX])and A[Ab]==O[AX],gate_K_ok=A[AC]==O[Ax]and A[Bg]and A['gate_prev_fails'],claim_ok=A[c]<=z(O[n])and N(A[Au])<=N(O[Au]),ram_ok=AF0[BR]<=96.0 and AF0[BR]<1e2 and AF0['peak_global_ram_cap_log2']<=96.0 and Ad0[H]and AF0['n_sc_nodes_exp']==46 and AF0['cs_blocks_max']<1<<26 and A[BQ]['storage_cap_abort']==A3 and AF0[BP]<=63.9191 and AF0[BO]<=63.9 and AF0[BN]<=50.91 and AF0['score_arena_log2']<64. and AF0[BA]<=61.2 and AF0[BM]<=56.7 and Ay0['bcoord_node_lt_2_64']and Ay0['score_group32_lt_2_64']and AP0[BK]<=61.2187 and AP0['fits_1own']and I[BJ]<=60.3102 and r(I[BJ]-Z.ceil(Z.log2(D.pbits(0,I[BI],A4)/8.)*1e4)/1e4)<.0001 and I[At]<=63.3102 and r(I[At]-Z.ceil(Z.log2(8.*D.pbits(0,I[BI],A4)/8.)*1e4)/1e4)<.0001 and Ay0['stageb_g_fits_ok']and Ay0['f_node_lt_2_64']and Ay0['f0_67_lt_2_64']and Ay0['f1_shard_lt_2_64']and Ad0['stageb_g_L']==8 and Ad0['f_node_L']==46 and Ad0['f_node_kg']==18 and Ad0['f1_shards']==8 and SB.STAGEB_G_SP>=Z.ceil(D.pbits(0,D.OP[Ay],D.KH_G_CAP)/64.)and SB.F_NODE_SP>=Z.ceil(D.pbits(0,q(D.OP[Ak],D.F0_B_MAX),D.KH_F_CAP)/64.)and SB.F1_SP>=Z.ceil((D.pbits(0,D.OP[Ak],D.KH_F_CAP)-D.pbits(0,D.F0_B_MAX,D.KH_F_CAP))/(SB.N_F1_SHARDS*64.))and Ad0[BH]<=63.94 and Ad0['f0_67_log2']<=63.94 and Ad0['f1_shard_log2']<=63.94 and AG.split_ntt3_parts(D,2.**(AF0[Aw]+2.25*AF0['se_bits']),D.OP[Ak],D.OP['lg'])['ram_log2']<64. and Ay0['machine_lt_2_100']and AE(AF0[BP],AF0[BO],AF0[BN],Ad0[BH],Ad0['f0_67_log2'],Ad0['f1_shard_log2'],AF0[BA],AF0[BM],AP0[BK],I[At])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool'][Bf])<.005 and AF0['max_sb']<=8 and AF0['sup_nf_bits']<448. and AF0['sup_ng_bits']<=512. and AF0['log2_Na_shell']<47.,manifest_subbounds_ok=AF0[Aw]<=94.0 and 455.<=AF0['Ra']<=540. and AF0['Rb_GA']<=720. and Ao0['rep_lo']<=1.15 and Ao0['occ_sb']==A3 and Ao0['hi_ap']==A3 and Ao0[BY]<=4.25 and Ao0[CO]<=.85 and Ao0['scan_zero']<=.23 and Ao0['cof']<=1.30 and Ao0['total']<=7.05,e8_denom_le_current_pop_ok=X.E8_LOG2_V_LO<=AF0[Aw]-.05 and AF0[Aw]-Z.log2(D.load_data()[BD][Bf])>X.E8_LOG2_V_LO,peel_ok=not AP0['peel']['stalls']and AP0['peel']['exc_crit']<D.OP[f]);Ar=E(A[m]);Ar[Ad]=I['boot_two_log_if_charge8'];I['claim_if_boot_charge_8']=C(Z.log2(A4+A[AC]/2.**64*2.**Z.log2(L(2.**A for A in Ar.values()))),6);Ar[Ad]=I['boot_two_log_if_survivors_x4'];I['claim_if_boot_survivors_x4']=C(Z.log2(A4+A[AC]/2.**64*2.**Z.log2(L(2.**A for A in Ar.values()))),6);t.update(gt_verify_bound_ok=508*(75*K.MONT5+6875)+5000<=143941e2 and z(O[m]['verify'])>=Z.log2((508*(75*K.MONT5+6875)+5000)/2e4)and(Q!='bn254-pairing-inversion'or(40297005/2e4<=2.**z(O[m]['verify'])and 5422256<=D.G2_OUTPUT_BOUND and z(O[m]['output'])>=Z.log2(D.G2_OUTPUT_BOUND/2e4))),cells_exact_ok=C9[H],boot_gate_knapsack_ok=Aq[H],boot_kept_rule_ledger_ok=I['boot_dp_lattices']==256 and I['boot_charge']==4. and I['boot_dp_surv_monotone']and I['boot_dp_pair_loss']<.001 and I['boot_dp_first_moment_factor']-3.*I['boot_dp_first_moment_factor_se']>=A4 and I['boot_dp_first_moment_exact_nl']-3.*I['boot_dp_first_moment_exact_nl_se']>=A4 and I[Bj]+3.*I[Bi]<=2. and I[Bj]+3.*I[Bi]<=I[BG]/2. and I[BG]>=A4,boot_mini_ratios_above_charge_ok=b(A['exhaustive']and A['tower_ok']and b(A['first_moment_ratio']>=.5 and A['lattice_ratio']>=.5 for A in A['by_L'].values())for A in B8.values())and L(1 for B in B8.values()for A in B['by_L'].values()if A['first_moment_ci95'][0]>=.5 and A['lattice_ci95'][0]>=.5)>=5,boot_2gate_ok=I['boot_2gate_on']and I[Bh],boot_3gate_ok=I['boot_3gate_on']and I[Bh],boot_3gate_knap_ok=not I['boot_6gate_on']and Aq['knap_gates']==3 and I[Bh],bot_subbins_ok=I['bot_subbins_on']and I['bot_part_err']<=1e-12 and I['nodes']==590,knap_sc2_ok=Aq['knap_sc']==2,barrier_misc_budget_ok=A[m]['misc']>=68. and 2e4*2.**A[m]['misc']>1e4*(8.*SB.Y)and 128.*SB.Y*SB.N_SC<2e4*2.**A[m]['lists'],crt_sm_r2_ok=C6[H],f0_f1_cascade_ok=EL3[H],math_drop_theorems_ok=EL4[H]);k=b(t.values());NR=E(status=w,how_to_run={s:AL},note=AZ);BB=E(pt_light=B7,exact_w2d_default=NR,ls64_default=C8,ntt55_harvey4p=NR,v75_bound_q2_and_mont4=NR,h5c_omitted_incidence=AV,d1_5d_row_cert=D1c,cogentic_stnfs_lemmas=CGc,crt_sm_r2=C6,ss49_4step_sl_srt=EL1,gen_run1_2v_z6=EL2,f0_f1_cascade=EL3,math_drop_theorems=EL4,s3a_c6_kernels_and_sectors=Cc,descent_cells_theta=C9,boot_gate_knapsack=Aq,boot_dp_replay=NR,boot_dp_small_primes=Ca,boot_mini_replay=Cb,boot_mini_stats=B8,track=Q,part=J,checks_ok=k,all_ok=k,checks=t,algebra=AS,exhaustive_fd=v,swar_sb_u7_stageB=NR,fp_kernel_prices=CF,wheel_kernel_prices=CH,v25_upgrades=NR,v32_upgrades=NR,live_pool_hnf_subsample=C5,live_genuine_c6_rel_filter=Ap,live_z6_la_kernels=AI,nonprim_hnf_witnesses=C2,diagnostics_part=E(status=w,how_to_run={s:BU},note='run part diagnostics'),h3_scaling_and_nu_h=A2,split_crt_norms_and_mp_rt=B6,replay_part=E(status=w,how_to_run={s:Bd},note='run part replay'),ledger=E(rows=CA,exp_run=C(A[S],9),exp_run_decl=O[S],success=C(A[BS],8),success_decl=A[Ab],success_decl_file=O[AX],gate_K=A[AC],gate_passes=A[Bg],claim=C(A[c],9),claim_decl=O[n],score_numerator=O[Au],fail_terms=A[BQ]),geometry=AF0,per_cell=Ao0,la=AP0,descent=I)
	if J in(BF,'full'):
		CI=D.compute_ledger(track=Q,use_db=U);CJ=D.compute_ledger(track=Q,use_db=R,strict_per_owner=R,swar_probe=1e1);CK=D.compute_ledger(track=Q,use_db=R,strict_per_owner=U);CL=D.compute_ledger(track=Q,use_db=R,cap_scale=.8);CM=D.compute_ledger(track=Q,use_db=R,srt_g_cap=.3)
		def _ls(sc):
			K.BOT_LAM_SCALE=sc;D._DESC_CACHE.clear()
			try:
				r0=D.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);ok_=r0[G][H]
				return E(ok=ok_,exp_run=C(r0[S],6)if ok_ else None,claim=C(r0[c],6)if ok_ else None,phi=C(r0[G][CP],6))
			finally:K.BOT_LAM_SCALE=1.;D._DESC_CACHE.clear()
		BB[BF]=E(plain_dickman_rho=E(exp_run=C(CI[S],6),claim=C(CI[c],6)),conservative_lat_b2_plus10=E(exp_run=C(CJ[S],6),claim=C(CJ[c],6)),conservative_srt_030_cap=E(exp_run=C(CM[S],6),claim=C(CM[c],6)),flat_shared_arena_ref=E(exp_run=C(CK[S],6),claim=C(CK[c],6)),de_bruijn_tighter_cap=E(exp_run=C(CL[S],6),claim=C(CL[c],6)),below_cut_lam_threequarter=_ls(.75),below_cut_lam_half=_ls(.5),below_cut_lam_quarter=_ls(.25))
	BB['elapsed_s']=el();T(Y.dumps(BB))
	if not k:raise AD(1)
if __name__=='__main__':main()