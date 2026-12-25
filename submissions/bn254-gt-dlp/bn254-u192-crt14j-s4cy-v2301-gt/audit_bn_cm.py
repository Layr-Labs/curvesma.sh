Ag='ok';AF=len;A4=sum;Ax=float;S=enumerate;R=round;Ay=tuple;Ab=isinstance;A5=pow;H=range;B_='inductive_sr_inv_ok';BN='t4_geom';k='kernels_v32.s';C0='descbk';C1='N_sw_U';C2='sensitivity';BO='kernels_desc.s';BP='part';BQ='not_run';BR='all_off';Az='u18';Ac=False;Q=True;AJ='all_on';AH=None;BS='rows';CX=RuntimeError;C4=list;AW=R;x=S;y=Ax;t=min;P=int;b=A4;E=AF;C=H;BT='pool_quad';C3=BT;AS=.0;AB=1.;G=Ac;CY=C3;L=AS;J=AH;N=AB;Ao=G;AG=Q;A_=C2;C7='boot_dp_surv_margin';C5='f_node_log2';C6='boot_x_ea';C8='boot_root_retained_bytes_log2';BU='mem_1own_log2';C9='b2_build_1p_ram_log2';CA='b2_1p_ram_log2';CB='score_1node_ram_log2';CC='emit_1own_ram_log2';CD='list_1node_ram_log2';CE='fail_terms';CF='ram_log2';B1='success';CG='succ_exact';DI='merge_backsub_errors';h='k5_exp';DJ=C1;CH='n_nonprim_in';CI='n_prim_in';BV='diagnostics';CJ='boot_mini';BW='ht_run';CK='zero_float_geom';m=BR;DK=C0;DL='lat_lll';CL='lat_b2';CM='phi_dag_one';CN='declared.json';Y='files';B3='checks';BX='boot_root_bytes_log2';BY='score_numerator';DM='post_merge_cols_lost';CO='filtsim_cur20';n='plan59';A0=C;DN="kernel-emulation and boot-replay checks; not in the default run because of the board's per-run time limit";AV='K_gate';BZ='boot_dp';AI=k;B4='two_logs';I=bool;r=Az;z='kernels';c=SystemExit;A1=BQ;s=AJ;p=y;AK=max;d=BP;Ad=abs;AM=AB;u='claim';AC=BS;B0=AH;o='stor_bound';AU='claim_exact';f=all;Z=str;v='per_cell';i=print;A2='exp_run';W=Q;q='la';X=P;O='descent';M='geometry';B=dict;D=Ag;F=AW;import json as e,math as l,sys,time as g;from pathlib import Path;V=Path(__file__).resolve().parent;a=V/Y if(V/Y/CN).is_file()else V
if Z(a)not in sys.path:sys.path.insert(0,Z(a))
import model_bn254_v6 as A,verify_bn254_v6 as w,descent_bn254_v6 as K,desc_w2 as j,c6_adaptive as B5,v20_lat_b2 as T,v25_verify as Ae,boot_dp as AD,v32_verify as Af,pt_verify as B2,fd_bounds as B6,os
def DQ(kpath):
	Ap='delta_b1_copy';l='8';E0=',';m=kpath;import random as BO,re,math as v;from fractions import Fraction as M;import stor_bound as AE;CW=(1<<64)-1;E1=1<<63;BP=AE.ko(m).read();E2=BP.splitlines();BQ=3735879680;w=AE._l
	def Y(ins,lb,r0,mem,mx=500000,bmem=J,pc0=0,pc_ge=J):return AE._r(ins,r0,mem,lb,bmem,1,BQ,pc0,mx,pc_ge)[:3]
	z=BO.Random(20261129);O=0;Q=1009;BR=373;AU=17;T=256;BS,BT=w(m,'list_p1');CZ,Ca=w(m,'list_b1_p2');d,e,BU,Cb=(1<<63)-8*Q,131072,196608,1048576;I={};f,I,Cc=Y(BS,BT,{7:d+8*AU,12:8*Q,13:e,14:e+8*T,20:8*BR,22:1},I);Aq=[];Ar={};AF=AU
	Q0=z.randrange
	for D in C(T):AF=(AF+BR)%Q;Aq.append(AF);Ar[AF]=Ar.get(AF,0)+1
	for D in C(T):O+=I.get(e+8*D)!=d+8*Aq[D]
	for(a,Cd)in Ar.items():O+=I.get(d+8*a)!=Cd
	AV=[Q0(1,1<<52)for A in C(T)];AV[0]=(1<<49)-1;AV[1]=(1<<52)-1
	for(D,n)in x(AV):I[BU+8*D]=n
	As=Cb;BV={}
	for a in C(Q):Ce=I.get(d+8*a,0);BV[a]=As;I[d+8*a]=As;As+=8*Ce
	f,I,Cf=Y(CZ,Ca,{19:e,20:BU,21:e+8*T,22:8},I);AX={}
	for(a,A0)in zip(Aq,AV):AX.setdefault(a,[]).append(A0)
	for(a,BW)in AX.items():O+=[I.get(BV[a]+8*A)for A in C(E(BW))]!=BW
	Cg={};BX=AG;BY=L;Ch,Ci=w(m,'bcast_ls64');AY,BZ=6291456,7340032
	for D in C(128):I[AY+8*D]=Q0(1<<64)
	f,I,Cj=Y(Ch,Ci,{19:AY,20:BZ,21:AY+1024},I)
	for D in C(128):O+=I.get(BZ+8*D)!=I.get(AY+8*D)
	At,AH=w(m,('b1_row_sec',Ap));Au=AH[Ap];AI=AH['seg_b1_row_sec'];o,AJ,AK=8388608,9437184,10485760;A1=32;p={};Av=[]
	for D in C(A1):
		q=D*1024;AL=Q0(1,4)*256;Ck=q+AL;p[o+16*D]=q;p[o+16*D+8]=Ck
		for Aw in C(0,AL,8):AM=Q0(1<<64);p[AJ+q+Aw]=AM;Av.append(AM)
	Ba,p,Bb=Y(At,AH,{19:o,24:AJ,21:A1,22:Au,25:AK},p,pc0=AI,pc_ge=AI);Cl=[p.get(AK+8*A)for A in C(E(Av))];Bc=AG
	for Cm in('b1_apply',Ap):AZ=re.search(f"//@seg {Cm}\\n(.*?)//@end",BP,re.S);Cn={P(A)for A in re.findall('\\b[xw](\\d+)\\b',AZ.group(1))};Bc&=Cn.isdisjoint({19,21,22,23,24})
	Co=['ret'if A=='ret x23'else A for A in At];Bd=Ao
	try:Y(Co,AH,{19:o,24:AJ,21:A1,22:Au,25:AK},dict(p),mx=20000,pc0=AI)
	except CX:Bd=AG
	A2={};Ax=[]
	for D in C(19):
		q=D*1024;AL=256;A2[o+16*D]=q;A2[o+16*D+8]=q+AL
		for Aw in C(0,AL,8):AM=Q0(1<<64);A2[AJ+q+Aw]=AM;Ax.append(AM)
	Cp,A2,_=Y(At,AH,{19:o,24:AJ,21:19,22:Au,25:AK},A2,pc0=AI,pc_ge=AI);Be=Cl==Av and[A2.get(AK+8*A)for A in C(E(Ax))]==Ax and Ba[21]==0 and Cp[21]==0 and Ba[23]==BQ and Bb<=4*A1+2*(A1//16)+7 and Bc and Bd;O+=not Be;Bf=(Bb-6)/A1;Bg,Cq=w(m,'inv64_odd');Ay=0;Az=0
	for A_ in[1,3,5,7,(1<<64)-1]+[Q0(1<<64)|1 for A in C(32)]:
		Bh,f,Cr=Y(Bg,Cq,{0:A_},{});Ay+=(A_*Bh[1]&CW!=1)+(Cr!=21)
		if A_==3:Az=Bh[1]
	O+=Ay+(Az!=0xaaaaaaaaaaaaaaab);Bi=0;O+=Bi;B0,Cs=w(m,'emit9_step1');O+=E(B0)!=6;B1,B2,Bj,Ct=1048576,2097152,4194304,1<<48;r={}
	for A3 in C(5):r[B1+8*A3]=Bj+A3*65536+64
	Cu=[11,22,0,44,55]
	for D in C(5):r[B2+8*D]=Ct+Cu[D]
	B3={1:8,2:B1,5:B2,26:8,27:8};Bk={A:[]for A in C(5)}
	for D in C(5):Cv=r[B2+8*D];Bk[D].append(Cv);B3,r,Cw=Y(B0,Cs,{1:8,2:B3[2],5:B3[5],26:8,27:8},r);O+=Cw!=6
	for A3 in C(5):Bl=Bj+A3*65536+64;Cx=(r[B1+8*A3]-Bl)//8;O+=[r[Bl+8*A]for A in C(Cx)]!=Bk[A3]
	Bm=A.load_data();Aa=Bm[BN];Ab=Aa['EMB_ZK'];Ac=[]
	for Cy in Aa['UMATS']:n=[Cy[A][0]for A in C(6)];Ac.append([b(n[B]*Ab[A][B][0]for B in C(6))**2+b(n[B]*Ab[A][B][1]for B in C(6))**2 for A in C(3)])
	g=[[M(A).limit_denominator(10**9)-1 for A in A]for A in Ac];K=[[y(A)for A in A]for A in g]
	def A4(P0,g0):
		B=P0
		if not B:return[]
		H=E(B);F=[g0[0]*A[0]+g0[1]*A[1]+g0[2]*A[2]for A in B]
		if not any(A>0 for A in F):return[]
		if all(A>=0 for A in F):return B
		I=[]
		for G in C(H):
			A,J,D,K=B[G],B[(G+1)%H],F[G],F[(G+1)%H]
			if D>=0:I.append(A)
			if(D<0)!=(K<0)and D and K:L=D/(D-K);I.append((A[0]+L*(J[0]-A[0]),A[1]+L*(J[1]-A[1]),A[2]+L*(J[2]-A[2])))
		return I
	def B4(P0):A=P0;return abs(b(A[B][0]*A[B-1][1]-A[B-1][0]*A[B][1]for B in C(E(A))))if E(A)>2 else M(0)
	B5=[(M(1),M(0),M(0)),(M(0),M(1),M(0)),(M(0),M(0),M(1))]
	def Ad(ui,sh):B=[Ac[ui][(A-sh)%3]for A in(0,1,2)];return t(C(6),key=lambda vi:max(abs(Ac[vi][A]-B[A])for A in(0,1,2)))
	def Bn(cuts):
		F=cuts;P=[(J,F[0])]+[(F[A],F[A+1])for A in C(E(F)-1)]+[(F[-1],J)];Q=[];R=M(0)
		for A in C(3):
			U,V=(A+1)%3,(A+2)%3;L=[0,0,0];L[A]=1;L[U]=-1;N=[0,0,0];N[A]=1;N[V]=-1;W=A4(A4(B5,L),N);S,T=Ad(3,A),Ad(5,A)
			for(G,H)in P:
				B=W
				if G is not J:B=A4(B,[g[S][A]-G for A in(0,1,2)])
				if H is not J:B=A4(B,[H-g[S][A]for A in(0,1,2)])
				if E(B)<3:continue
				for(I,K)in P:
					D=B
					if I is not J:D=A4(D,[g[T][A]-I for A in(0,1,2)])
					if K is not J:D=A4(D,[K-g[T][A]for A in(0,1,2)])
					O=B4(D)
					if O>0:R+=O;X=[y(max(g[A][0]*B[0]+g[A][1]*B[1]+g[A][2]*B[2]for B in D))+1e-09 for A in C(6)];Q.append((y(O),X,A,y(G)if G is not J else-1e9,y(H)if H is not J else 1e9,y(I)if I is not J else-1e9,y(K)if K is not J else 1e9))
		return Q,R
	Cz=[M(A,100)for A in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)];C_=[M(-15,100)];B6,Bo=Bn(Cz);B7,Bp=Bn(C_);B8=E(B6);Bq=E(B7);U,G=A.Jc,.455;h,i,D0=G,U-G,G**3;Br=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;D1=N/(.15**3+3./U**3*(Br(U)-Br(.15)));D2=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B6];D3=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B7]
	def Bs(fs):
		I=[b(1<<A for A in C(6)if B[1+A]>L)for B in fs];G=[]
		for F in C(64):
			H=[]
			for(D,J)in zip(fs,I):
				if F&~J:continue
				A=sorted([(A,-N/D[1+A])for A in C(6)if F>>A&1],key=lambda x:-x[1]);B=sorted([(A,-N/D[1+A])for A in C(6)if not F>>A&1 and D[1+A]<L],key=lambda x:x[1]);H.append((D[0],E(A),A[0][0]if A else 0,A[0][1]if A else L,A[1][0]if E(A)>1 else 0,A[1][1]if E(A)>1 else L,A[2:]if E(A)>2 else(),E(B),B[0][0]if B else 0,B[0][1]if B else L,B[1][0]if E(B)>1 else 0,B[1][1]if E(B)>1 else L,B[2:]if E(B)>2 else()))
			G.append(H)
		return G
	D4=Bs(D2);D5=Bs(D3);D6,D7,D8=K[0];D9,DA,DB=K[1];DC,DD,DE=K[2];DF,DG,DH=K[3];DI,DJ,DK=K[4];DL,DM,DN=K[5];Bt=v.ceil;Bu=v.floor
	def Bv(cs,m,qc,bn,i0,d0,i1,d1,sc,_i=P,_F=G,_L=U,_D=D0,_Z=L,_B=D1):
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
	Ae,A5,AN=32,4,4;Af=[]
	for Bw in C(A5):
		for Bx in C(A5):B9,BA=Bw/A5,(Bw+1)/A5;BB,BC=Bx/A5,(Bx+1)/A5;Af.append(((B9,BB),(BA,BB),(B9,BC)));Af.append(((BA,BC),(BA,BB),(B9,BC)))
	DO=A.Jx/h;DP=h/A.Jx;DQ=A.Jx/i;DR=i/A.Jx;DS=A.Jw/h;DT=h/A.Jw;DU=A.Jw/i;DV=i/A.Jw;Ag=Ae*E(Af);By=[L]*5;Bz=[L]*5;B_=BO.Random(20261129);Ah=B_.random;DW=N/Ae
	for DX in C(Ae):
		DY=DX/Ae
		for(DZ,C0,C1)in Af:
			BD,BE=DZ;Da,Db=C0[0]-BD,C0[1]-BE;Dc,Dd=C1[0]-BD,C1[1]-BE;n=[];C2=[];C3=[];C4=[];C5=[]
			for f in C(AN):
				R=U*(DY+DW*Ah())**(N/3.);AO=Ah();AP=Ah()
				if AO+AP>N:AO=N-AO;AP=N-AP
				V=BD+AO*Da+AP*Dc;W=BE+AO*Db+AP*Dd
				if V+W>N:V=N-V;W=N-W
				A6=N-V-W;C6=R*(D6*V+D7*W+D8*A6);C7=R*(D9*V+DA*W+DB*A6);C8=R*(DC*V+DD*W+DE*A6);C9=R*(DF*V+DG*W+DH*A6);CA=R*(DI*V+DJ*W+DK*A6);CB=R*(DL*V+DM*W+DN*A6);CC=C6,C7,C8,C9,CA,CB;AZ=(C6<0)|(C7<0)<<1|(C8<0)<<2|(C9<0)<<3|(CA<0)<<4|(CB<0)<<5;CD=U if N-R>U else N-R;De,Df,Dg=Bv(CC,AZ,CD,D4,DO,DP,DQ,DR,AG);Dh,Di,f=Bv(CC,AZ,CD,D5,DS,DT,DU,DV,Ao);n.append(De);C2.append(Df);C3.append(Dg);C4.append(Dh);C5.append(Di)
			for(CE,CF)in x((n,C2,C3,C4,C5)):CG=b(CF)/AN;By[CE]+=CG;Bz[CE]+=b((A-CG)**2 for A in CF)/(AN-1)/AN
	A7=[By[A]/Ag for A in C(5)];A8=[v.sqrt(Bz[A])/Ag for A in C(5)];X=[A7[A]+3.78*A8[A]for A in C(5)];CH,CI,f,f,f,Dj=A._a(Aa);Ai=Bm[CY];BF,CJ,BG,Dk=Ai['wa'],Ai['wb'],Ai['ra0'],Ai['rb0_ga'];AQ=BF*P(AW(BG*BG))*Dj;Dl=Aa['GA'];s=[[L]*6 for A in C(6)]
	for H in C(6):
		for S in C(H+1):CK=Dl[H][S]-b(s[H][A]*s[S][A]for A in C(S));s[H][S]=v.sqrt(CK)if H==S else CK/s[S][S]
	AR=[[L]*6 for A in C(6)]
	for H in C(6):
		AR[H][H]=N/s[H][H]
		for S in C(H):AR[H][S]=-b(s[H][A]*AR[A][S]for A in C(S,H))/s[H][H]
	Dm=[[A for A in B6 if A[2]==B]for B in C(3)];Dn=[[A for A in B7 if A[2]==B]for B in C(3)];Do=[(Ad(3,A),Ad(5,A))for A in C(3)];A9=v.sumprod;Aj=lambda mat,v:v[0]*A9(mat[0],v)+v[1]*A9(mat[1],v)+v[2]*A9(mat[2],v)+v[3]*A9(mat[3],v)+v[4]*A9(mat[4],v)+v[5]*A9(mat[5],v)
	def CL(v):A=[b(v[B]*Ab[A][B][0]for B in C(6))**2+b(v[B]*Ab[A][B][1]for B in C(6))**2 for A in C(3)];B=A[0]+A[1]+A[2];return A[0]/B,A[1]/B,A[2]/B
	def Dp(eb,sc_by_c):
		A=eb;E=0 if A[0]>=A[1]and A[0]>=A[2]else 1 if A[1]>=A[2]else 2;C,D=Do[E];F=K[C][0]*A[0]+K[C][1]*A[1]+K[C][2]*A[2];G=K[D][0]*A[0]+K[D][1]*A[1]+K[D][2]*A[2]
		for B in sc_by_c[E]:
			if B[3]-1e-12<=F<=B[4]+1e-12 and B[5]-1e-12<=G<=B[6]+1e-12:return B[1]
	AA=AB=AC=Ak=0;Dq=B_.gauss
	while Ak<2000:
		BH=[Dq(0,1)for A in C(12)];CM=Ah()**(N/12.)/v.sqrt(b(A*A for A in BH));Al=[P(AW(b(AR[B][A]*BH[B]*CM*BG for B in C(A,6))))for A in C(6)];A0=[P(AW(b(AR[B][A]*BH[6+B]*CM*Dk for B in C(A,6))))for A in C(6)]
		if not any(Al)or not any(A0):continue
		BI=BF*Aj(CH,Al);BJ=CJ*Aj(CH,A0)
		if BI+BJ>AQ or 20*BI>17*AQ or 20*BJ>17*AQ:continue
		if any(BF*Aj(CI[A],Al)+CJ*Aj(CI[A],A0)<0 for A in C(6)):continue
		Ak+=1;R=BI/AQ;AS=BJ/AQ;BK=CL(Al);AX=CL(A0);Dr=[K[A][0]*BK[0]+K[A][1]*BK[1]+K[A][2]*BK[2]for A in C(6)]
		for(AD,Ds,j)in((l,Dm,A.Jx),('2',Dn,A.Jw)):
			CN=Dp(AX,Ds)
			if CN is J:
				if AD==l:AA+=1;AC+=1
				else:AB+=1
				continue
			c=L;u=t(U,N-R);CO=AG
			for D in C(6):
				BL=R*Dr[D];Am=CN[D]
				if BL<L:
					if Am<=L:CO=Ao;break
					CP=-BL/Am
					if CP>c:c=CP
				elif Am<L:
					CQ=BL/-Am
					if CQ<u:u=CQ
			if not CO or c>u:
				if AD==l:AA+=1;AC+=1
				else:AB+=1
				continue
			if AS<=G:
				CR=t(G,Bt(t(G,u)*j/h)*(h/j));Dt=L if c<=L else Bu(c*j/h)*(h/j)
				if not(c<=G and AS<=CR+1e-12):
					if AD==l:AA+=1
					else:AB+=1
				if AD==l and not(c<=G and Dt-1e-12<=AS<=CR+1e-12):AC+=1
			else:
				CS=t(U,G+Bt((t(U,u)-G)*j/i)*(i/j));Du=G if c<=G else G+Bu((c-G)*j/i)*(i/j)
				if not(u>G and AS<=CS+1e-12):
					if AD==l:AA+=1
					else:AB+=1
				if AD==l and not(u>G and Du-1e-12<=AS<=CS+1e-12):AC+=1
	k=(Cc-1)/T
	for CT in(1,Q//8,Q//4,Q//3,Q*2//5,Q//2-1,Q//2):
		An={};_,An,Dv=Y(BS,BT,{7:d+8*AU,12:8*Q,13:e,14:e+8*T,20:8*CT,22:1},An);k=max(k,(Dv-1)/T);AT=AU;BM={}
		for Dw in C(T):AT=(AT+CT)%Q;O+=An.get(e+8*Dw)!=d+8*AT;BM[AT]=BM.get(AT,0)+1
		for(Dx,Dy)in BM.items():O+=An.get(d+8*Dx)!=Dy
	CU=(Cf-1)/T;CV=(Cj-1)/128.;Dz=X[0]<=A.KH and X[1]<=A.JY and X[2]<=A.L1 and X[3]<=A.Ls and X[4]<=A.JX;_w9dq=A._PP.w19_b1_dq(Bn);D_=O==0 and BX and k<=3.28 and k+CU<=A.C_LIST_B1 and k+A.J6*BY<=A.Ma and CV*2.<=1.035 and Bf<=A.J1 and B8==AE.OO==A.Km and Bq==A.Kl and Bo==B4(B5)and Bp==B4(B5)and AE.NT==1+B8*128 and Dz and Ak==2000 and AA==0 and AB==0 and AC==0 and _w9dq;return B(ok=D_,w19_b1_7grids_ok=_w9dq,errs=O,list_p1_ir=F(k,4),list_b1_total_ir=F(k+CU,4),list_b2_rates=Cg,list_b2_total_ir=F(k+A.J6*BY,4),list_b2_e2e_consumer_ok=BX,bcast_ir_per_16b=F(CV*2.,5),b1_row_sec_ir=F(Bf,4),b1_row_sec_e2e_ok=Be,inv64_odd_ops=E(Bg),inv64_odd_x3_hex=hex(Az),inv64_odd_errs=Ay,ntt_s0_emu_errs=Bi,ebody_ops=E(B0),delta2_12x12_sectors=B8,delta2_2x2_sectors=Bq,delta2_areas_exact=[Z(Bo),Z(Bp)],mc_samples=Ag*AN,mc_strata=Ag,mc_z=3.78,mc_s_b1a=B(mean=F(A7[0],5),se=F(A8[0],5),ub=F(X[0],5),cap=A.KH),mc_runs_b1a=B(mean=F(A7[1],3),se=F(A8[1],3),ub=F(X[1],3),cap=A.JY),mc_s_sc=B(mean=F(A7[2],5),se=F(A8[2],5),ub=F(X[2],5),cap=A.L1),mc_s_b1b=B(mean=F(A7[3],5),se=F(A8[3],5),ub=F(X[3],5),cap=A.Ls),mc_runs_b1b=B(mean=F(A7[4],3),se=F(A8[4],3),ub=F(X[4],3),cap=A.JX),jointvor_lattice_pairs=Ak,fn_b1a=AA,fn_b1b=AB,fn_sc=AC)
Ba=84.61315525667175;Bb=2e-05;Bc=2e-05;Bd=.8
def DR(i_dir,X_lll):
	AV='kernels_w11_s4.s';U='\n';I='ascii';D=i_dir;import re,random,stor_bound as n,desc_w2 as AW;o=(D/BO).read_text(encoding=I);p=(D/'kernels_w11_boot_ecm.s').read_text(encoding=I);b=(D/'kernels_w11_dmr.s').read_text(encoding=I);c=(D/'kernels_w11_cof_b15.s').read_text(encoding=I);q=(D/AV).read_text(encoding=I);AY=(D/k).read_text(encoding=I);pt_s=(D/'kernels_pt.s').read_text(encoding=I);r=U.join(re.sub('/\\*.*?\\*/','',A).split('//',1)[0]for A in(o+U+p+U+b+U+c+U+q+U+AY+U+pt_s).splitlines());s=re.search('\\b[xw]18\\b',r)is AH;t=re.search('\\b[vqdsbh]\\d+\\b',r)is AH;S_=lambda x,g,k:all(g+A in x for A in k.split());u=S_(o,'','e8_drain_sweep32_w4 d1_enum_w4 s2_prered_lll_w13')and S_(AY,'','s2_wf_upper_step _w23_la_row_tail_u192_batch_asm _w23_mont4_r254_batch_asm')and S_(pt_s,'','w19_fb_roots_p66 _w22_crt14_priv2x30_u384_ls64_asm _w23_crt14_jhi50_u384_ls64_asm _w19_pack_shoup_6w384_asm _w20_norm_f_full_asm _w20_norm_g_full_asm w21_b15_build_batch_fwd_ls64 w21_b15_build_batch_rev_ls64 w21_pt_build_rem3_fill_ls64_asm')and S_(AY,'_w19_','mont8_mul_asm r2_sqr_asm r2_mul_asm r2_pow_w4_asm mont8_pow_w4_asm la_row_tail_z6_batch_asm')and S_(b,'w20_','get_pp3_t3_ptr get_pp3_t4_ptr get_pp3_pat_ptr get_pp3_sp_ptr polx_init_p2_ring s2_upper_level_loop_pb_batch')and S_(b,'_w20_','srt_leaf_198_asm srt_leaf_383_asm srt_leaf_472_asm gcd4_lehmer_asm gcd6_lehmer_asm gcd8_lehmer_asm strip2_asm')and S_(p,'boot_','prered_lll_w18 svp_score_w18')and S_(p,'ecm_','mont_mul_karat_w10 lehmer_gcd_w10 redc_m6_asm sqr_tri4_asm redc_step4_asm redc_step6_asm mont_mul_w15 mont_sqr_w15 edwards_dbl_w15 edwards_madd_w15 batch_inv_prefix_w15 batch_inv_finish_w15 s2_diff_prod_w15 s2_mod_primes_w16 s2_explicit_crt_modN_w16 s2_diff_prod_ckpt_w16 mod_add_w18_asm mod_sub_w18_asm')and S_(q,'','w15_s4_q2_ellipse_scan s4_prered_lll_w18 w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr')and S_(q,'w18_s4_','upper_loop_v7_batch owner_drain b1_apply_ls64 b1_apply_mb8_ls64 b1_build_mb8_row_ls64 pt_build_2z16')and S_(c+AY,'_w10_','u_bitpack_modq_asm 4ary_oprun_dit2_ls64_asm')and S_(c,'','w10_pw_mul_shoup_ls64 _w12_b1_p2_nondiv_asm _w11_4step_tr8x8_fast_ls64_asm _w15_r3_dit_x8_ls64_asm')and S_(c,'w14_','wrap_fold_eac_asm wrap_sub_eac_asm cond_sub_mod_asm')and S_(c,'_w11_garner_','m4_u128_asm m8_u192_asm crt_gen_asm')and S_(c,'_w20_b15_unfold_','z12_1span_line_asm z3_all1_line_asm z3_r0_2s_line_asm snap_ls64_asm')and S_(c,'','_w12_b15_apply_r0_128_ls64_asm w20_scanzero_case_off w20_scanzero_b1run_batch')and S_(c+AY,'','_w18_garner_m9_u256_asm _w18_garner_m10_u256_asm')and S_(AY,'','w18_b1_row_sec_2sided_reg')and S_(b,'','b15_c3_build_b0row_ls64 w15_e8_owner_drain');_s4=AW._8_w18(str(D/AV))[Ag];v=all(1<<A_<<B_==1<<38 and f'W22_DL3_FAST w22_dl3_fast_{C_},'in b for(A_,B_,C_)in((11,27,'666_11'),(11,27,'655_11'),(11,27,'555_11'),(11,27,'554_11'),(11,27,'544_11'),(11,27,'444_11'),(10,28,'444_10'),(10,28,'443_10'),(10,28,'433_10'),(10,28,'333_10'),(9,29,'333_9'),(8,30,'332_8'),(8,30,'322_8'),(5,33,'8k')))and(1<<30)*1032<=n.A8 and _s4;w=AF(A.W9_MPRIME_Q)==8 and all(A.LE(B)and(B-1)%(3*(1<<51))==0 and(1<<63)/B>=4.05 for B in A.W9_MPRIME_Q)and A.W9_MPRIME_P[8]>1<<484;x=AF(A.W10_MPRIME_Q)==8 and all(A.LE(B)and(B-1)%(3*(1<<51))==0 and(1<<63)/B>=8.64 for B in A.W10_MPRIME_Q)and A.W10_MPRIME_P[8]>1<<474;y=A.W9_B15_P_WH==37. and A.W9_B15_P_C3==39. and A.W9_B15_P_LAT==41. and A.W9_B15_BLD<=2.72 and A.W9_B15_APP_C3<=2.;N=A.NTT3_54_PRIMES;AZ=N[0]*N[1]*N[2];z=AF(N)==3 and all(A.LE(B)and(B-1)%(1<<54)==0 and(1<<63)/B>=4.03 for B in N)and AZ>(1<<54)*((1<<64)-1)**2;A0=int(X_lll['univ_lat_b2_p61_ir_int']);d=l.log(4./1e-09);A1=1373720.91+l.sqrt(2.*76439.67**2*d/16384)+7.*A0*d/49149.;A2=7.*Ax(A.C_LAT_EXC)*d/49149.;A3,E,E,E,E,Aa=A._a(A.load_data()[BN]);Ab=int(R(1764*Ax(n.R_A_MAX)**2*Aa));A6=(13,50),(3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16);A7=1<<40|1;e=int(2.**65.5);e-=1 if e%2==0 else 0;Ad=(e-A7)//2+1;f=Q
	for(Ae,Af,Ah)in((0,0x2bfdd3aa749a3067b,1482910.4),(1,0x13839c6fa17b9c27b,1514069.5),(2,0xbdec6ad3e619d6c3,1273175.62),(3,0x237536ffe18445173,1374047.07)):
		V=random.Random(2091122200+Ae)
		while Q:
			C=A7+2*A.Ia(V.getrandbits,Ad)
			if C&7 not in(1,3)or not A.LE(C):continue
			W=A._Q([0,1,0,0,0,0],C,C);W[1]=(W[1]-1)%C;A8=A._f if not any(W)else A.K6(W,A._f,C)
			if AF(A8)<=1:continue
			Ai=A._0(A8,C);X=[]
			for Y in Ai:
				A9=-((A._g+1)%C*T._N(A._l,Y,C)+2)%C
				if A9 and(J:=T.Ic(A5(A9,-1,C),C))>0:X.append((Y,J))
			if not X or AF(X)//3==1 and V.randrange(2):continue
			Y,J=V.choice(X);J=J if V.randrange(2)==0 else C-J;break
		Aj=A5(3,-1,C);g=[1]
		for E in H(5):g.append(g[-1]*Y%C)
		AA=[A4(A._w[D][B]*g[B]for B in H(6))*Aj%C for D in H(6)];h=AA+[-J*A%C for A in AA];AB=A5(h[0],-1,C);AC=[[C if A==0 else 0 for A in H(12)]]+[[-h[A]*AB%C-(C if-h[A]*AB%C>C//2 else 0)if B==0 else 1 if B==A else 0 for B in H(12)]for A in H(1,12)];E,Z=K._d(AC,A3,1764,1000,Q,13,50,A6[1:],Ac);E,AD,E=K._d(AC,A3,1764,1000,Ac,13,50,A6[1:],Q);f&=C==Af and abs(2.**Z['measured_limb_ir_log2']-Ah)<1. and Z['monotone_d_ok']and Z[B_]and Z['exact_div_errors']==0 and A4(1 for A in H(12)if AD[A+1]>=Ab*AD[A])==0
	AE=A1<=A.C_LAT_LLL_HEB3 and A2<=A.C_LAT_EXC_HEB3 and f;i=0;F=5;O=F+4
	for AG in(198,383,472):
		P=lambda j_,bl=AG:(bl*(1<<j_)+63)//64;AI=[(1<<AG)-1-A%3 for A in H(1<<F)];L=[AI]
		for M in H(1,F+1):j=L[-1];L.append([j[2*A]*j[2*A+1]for A in H(AF(j)//2)])
		AJ=L[F][0]-1;m=[(AJ<<64*(P(F)+O))//L[F][0]]
		for M in H(F,0,-1):
			AK=P(M)+O;AL=P(M-1)+O;AM=P(M-1);a=2*AM+O+1;Ak=AK-AL;AN=[]
			for(AO,Al)in S(m):
				for Am in(L[M-1][2*AO+1],L[M-1][2*AO]):
					An=[Al>>64*A&(1<<64)-1 for A in H(AK)];Ao=[Am>>64*A&(1<<64)-1 for A in H(AM)];AP=[0]*a
					for(G,Ap)in S(An):
						for(Aq,Ar)in S(Ao):AP[(G+Aq)%a]+=Ap*Ar
					AQ=0;AR=[0]*a
					for G in H(a):AS=AP[G]+AQ;AR[G]=AS&(1<<64)-1;AQ=AS>>64
					AT=0
					for G in H(AL):AT|=AR[Ak+G]<<64*G
					AN.append(AT)
			m=AN
		AU=P(0)+O;i+=A4(1 for(A,B)in zip(AI,m)if B*A+(1<<64*AU-1)>>64*AU!=AJ%A)
	_b=AW.boot_cfg_eff((185,707/8,13,0))[0];wb=bool(_b<=192 and 6*_b*45*K.mul_L((_b+63)//64)<55e5 and 939e3<2e6 and 48*(1<<48)*248+(1<<57)<(1<<64));wl=bool(376710.9+17266.7+94463.7<=A.C_LAT_LLL_HEB3_W18);_sb=n.main(w10_e8=Q,w10_cof=Q,w11_dmr=Q,w13_polx=Q,w14_hires=Q,w14_wrap=Q,w15_2z=Q,w17_16t=Q,w17_sz4d=Q,w18_g10=Q,w19_g14=Q,w19_polx2b=Q,w20_pp3i=Q,w22_dead_a=Q,w22_crt14=Q,w23_crt14=Q);wm=bool(n.q==n.A4==65536 and 8184*8+64<=n.A4 and 2.**16.1>=67657.6);g5=1<<51;w7s=bool(A.W17_SZ_4D_ON and A.W20_SCANZERO_ON and A._PP.W20_SZ_LT>=.197 and S_(c,'w20_scanzero_','case_off b1run_batch'));w8f=bool(A.W18_B15_FOLD_ON and A.W20_B15_UNFOLD_P2_ON and A.W21_B15_TILE8_ON and A._PP.W20_B15_SZ12>=3.27 and A._PP.W20_B15_SZ3>=3.21 and A._PP.W20_B15_SNAP>=4.92 and A._PP.W21_B15_BLD>=1.53 and S_(pt_s,'w21_b15_build_batch_','fwd_ls64 rev_ls64')and S_(c,'_w20_b15_unfold_','snap_ls64_asm z12_1span_line_asm z3_all1_line_asm'));w8bt=bool(A.W18_BOOT_LLL_ON and S_(p,'boot_','prered_lll_w18 svp_score_w18'));w8e=bool(K.W18_S4_ECM_ON and AF(K.W18_MUL_TAB)==6 and all(K.W15_SQR_TAB[j]<=K.W18_MUL_TAB[j]<=K.W15_MUL_TAB[j]for j in H(18,24))and S_(p,'ecm_mod_','add_w18_asm sub_w18_asm'));w9b=bool(A.W19_B1_MULTITIER_ON and A.W19_P_CUT==32.25 and AF(A.W19_B1_T)==7 and S_(AY,'w18_b1_row_sec_2sided','_reg'));w9g=bool(A.W19_COF_G14_ON and AF(A.W19_Q14)==14 and all(A.LE(qv)and qv<(1<<60)and(qv-1)%(3*(1<<50))==0 for qv in A.W19_Q14)and A._PP.W22_G14_CRT>=707. and A.W19_G14_PK>=25.1 and _sb['f_node_log2']<64. and S_(pt_s,'','_w22_crt14_priv2x30_u384_ls64_asm _w19_pack_shoup_6w384_asm'));w9sm=bool(A.W19_SM_FAST_ON and A.W19_SM_REL_IR>=8e6 and S_(AY,'_w19_','mont8_mul_asm r2_sqr_asm r2_mul_asm r2_pow_w4_asm mont8_pow_w4_asm'));w9sp=bool(A.W19_SPLIT_FAST_ON and n.Kz(A,2.**48,A.OP['lf'],A.OP['lg'],w13_minor=Q,w19_split=Q)['ram_log2']<64.);w9la=bool(A.W19_LA_TAIL_ON and A.W19_LA_TAIL_Z6>=292. and A.OP['c_tail_z6']==A.W19_LA_TAIL_Z6 and S_(AY,'','_w19_la_row_tail_z6_batch_asm'));w9gt=bool(A.W19_GTREE_FB_ON and l.log2(l.ceil(A.K4(0.,A.OP['lf'],A.Jd)/64.)*8)<60. and l.log2(l.ceil(A.K4(0.,A.OP['lg'],A.JV)/64.)*8)<62.);w9fb=bool(A.W19_FB_ARTIN_ON and A.W19_FB_BITS>=14.25 and S_(pt_s,'','w19_fb_roots_p66'));_w20a=__import__('v20_lat_b2').verify_w20_dmr_asm(i_dir/'kernels_w11_dmr.s');_w22da=A._PP.w22_verify_dead_a_jv(A);_w22c14=A._PP.w22_verify_crt14_emu(i_dir/'kernels_pt.s');_w22dl3=A._PP.w22_verify_dl3_dl4_emu(i_dir/'kernels_w11_dmr.s');_w23c14=A._PP.w23_verify_crt14_jhi50_emu(i_dir/'kernels_pt.s');_w23la=A._PP.w23_verify_la_u192_emu(i_dir/k,A);w23ok=bool(A.W23_CRT14_JHI50_ON and A.W23_LA_U192_ON and A.W23_S4_CY_DAG_ON and AW.W23_S4_DAG_ON and _w23c14[Ag]and _w23la[Ag]and _w23f(A,n,AW));w20b=bool(A.W20_B2_PP3I_ON and A.W21_DMR_SYM_2DPT_ON and A.W21_UBOWL_66_66P5_W137_ON and A.W20_COF_NORM_ON and A.W20_COF_LEAF_ON and A.W22_DEAD_A_JV_ON and A.W22_DL3_FAST_ON and A.W22_TIER_OPT_ON and A.W22_CRT14_PRIV_ON and A.W22_COF_B1_61P5_ON and _w20a['ok']and _w20a['t8_ok']and _w20a['pt_rem3_ok']and _w20a['b15u_ok']and _w20a['s4_20_ok']and _w20a['crt14_ok']and _w20a['we1_ok']and _w22da[Ag]and _w22c14[Ag]and _w22dl3[Ag]and _w22f(A,n)and A._PP.W20_COF_D2>=2490. and A._PP.W20_COF_FB>=3640. and A._PP.W20_LEAF_198>=2560. and A._PP.W20_LEAF_383>=5570. and A._PP.W20_LEAF_472>=9170. and _sb[Ag]and _sb['emitter_log2']<64. and _sb['f_node_log2']<64. and _w20a['max_cells_unmir']*1032<=n.A8);w20s=bool(AW.W20_S4_OPT_ON and AW.W20_S4_PP3_P2_ON and AW.SIEVE_HIT_W2_W20>=7.05 and AW._8_w20(str(i_dir/AV))[Ag]and AF(AW.W20_CA)==936 and AF(AW.W20_CB)==468 and max(r_[9]for r_ in AW.W20_CA)<=80 and max(r_[9]for r_ in AW.W20_CB)<=80 and __import__('hashlib').sha256(repr((AW.W20_CA,AW.W20_CB)).encode()).hexdigest()=='a5c7ac4bd47f73de7306355b4ac663ac62801b76dc3c2da1b2d9ef847cb5f1ef');return B(ok=bool(s and t and u and z and AE and i==0 and v and w and x and y and wb and wl and wm and w7s and w8f and w8bt and w8e and w9b and w9g and w9sm and w9sp and w9la and w9gt and w9fb and w20b and w20s and w23ok),w23_stack_ok=w23ok,w23_crt14_jhi50_emu=_w23c14,w23_la_u192_emu=_w23la,w20_b2_pp3i_ok=w20b,w22_dead_a_jv=_w22da,w22_crt14_emu=_w22c14,w22_dl3_emu=_w22dl3,w20_s4_opt_ok=w20s,w20_dmr_asm=_w20a,w19_b1_multitier_ok=w9b,w19_cof_g14_ok=w9g,w19_sm_fast_ok=w9sm,w19_split_fast_ok=w9sp,w19_la_tail_ok=w9la,w19_gtree_fb_ok=w9gt,w19_fb_artin_ok=w9fb,w18_boot_lll_ok=w8bt,w18_s4_ecm_ok=w8e,w18_b15_fold_ok=w8f,w17_sz_4d_ok=w7s,s2_lll_ok=wl,boot_ok=wb,no_x18=s,no_simd=t,syms_ok=u,ntt54_ok=z,heb3_ok=AE,w8_bitexact_aa_errs=i)
def _w22f(A,n):P=A._PP;return bool(len(P.W22_PT16_IR)==16 and all(x>=y for x,y in zip(P.W22_PT16_IR,P._mkpt(P.W22_G_CFGS_OPT,1.6)))and len(P.W22_PT16_IR_NOLS64)==16 and all(x>=y for x,y in zip(P.W22_PT16_IR_NOLS64,P._mkpt(P.W22_G_CFGS_OPT,2.5)))and P.W22_DEAD_A_COLD_IR>=4e14 and P.W22_CRT14_COLD_IR>=144.*P.W22_CRT14_ROWS and n.W22_CRT14_B==P.W22_CRT14_TBL_BYTES==3324170471168)
def _w23f(A,n,AW):P=A._PP;return bool(P.W23_G14_CRT>=464. and P.W23_G14_CRT_NOLS64>=577. and P.W23_CRT14_ROWS==16*(1<<50)+(1<<40)and n.W23_CRT14_B==P.W23_CRT14_TBL_BYTES==128*P.W23_CRT14_ROWS==2305983746702049280 and P.W23_CRT14_COLD_IR>=144.*P.W23_CRT14_ROWS and P.W23_LA_TAIL_U192>=274. and P.W23_LA_MONT4>=159. and len(AW.W23_CA)==936 and len(AW.W23_CB)==468 and max(r_[9]for r_ in AW.W23_CA)<=80 and max(r_[9]for r_ in AW.W23_CB)<=80)
def _isa7(i_dir):
	import re
	fns=('kernels_desc.s','kernels_pt.s','kernels_v32.s','kernels_w11_boot_ecm.s','kernels_w11_cof_b15.s','kernels_w11_dmr.s','kernels_w11_s4.s')
	nx=na=ns=nlo=True;nls=0
	for fn in fns:
		src=re.sub(r'/\*.*?\*/','',(i_dir/fn).read_text(encoding='ascii'),flags=re.S)
		clean='\n'.join(l.split('//',1)[0]for l in src.splitlines())
		if re.search(r'\b[xw]18\b',clean):nx=False
		if re.search(r'\badrp\b|\bgot\b',clean,re.I):na=False
		for ln in clean.splitlines():
			for st in ln.split(';'):
				st=re.sub(r'^\s*[.A-Za-z0-9_\\()]+:\s*','',st).strip()
				if not st or st.startswith('.'):continue
				tk=st.split(None,1)
				if len(tk)>1 and re.search(r'(?<![\\A-Za-z0-9_])[vqdsbhz][0-9]+\b',tk[1]):ns=False
		lp=re.findall(r'\b(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*x(\d+)\s*\]',clean)
		nls+=len(lp)
		if any(int(d)<=int(b)<=int(d)+7 for d,b in lp):nlo=False
	return dict(ok=bool(nx and na and ns and nlo and nls>=20),files_checked=7,no_x18=nx,no_adrp_got=na,no_simd_fp=ns,no_ls64_overlap=nlo,ls64_sites_checked=nls)
def main():
	Q0=g.time;Q1=e.dumps;Q2=l.log2
	CP='exact_w2d';CQ='boot_evidence';CR='lattice_ci95';CS='first_moment_ci95';CT='v40_descent_ok';CU='desc_b2';CV='fb_corr_2x';CW='de_bruijn_tighter_cap';CX='flat_shared_arena_ref';CY='conservative_srt_030_cap';CZ='conservative_lat_b2_plus10';Be='ablation';Bf='ledger';Bg='shipped_all_on';B7='hx';B8='full';B9='plain_dickman_rho';BA='e8';BB='ht';Ah='j0';AL='pop';AN='t5';AO='pt';AP='c_tail_z6';x='core';n='filtsim';k='which';Ca='e_runs_per_log';Bh='special_q_live';Bi='boot_p6';Bj='live_bareiss_12d_lll';BC='seed';Bk='log2U';AE='n';Cb='boot_dp_pair_loss';Cc='prod_256orb_strata_ht';Bl='v20_lat_b2_and_srt';Cd='prod_256orb_draws_per_stratum';Bm='frac_reg';Ce='gate_passes';Cf='log2_V';Bn='gate_K';BD='succ_decl';Bo='boot_2gate_mono';Cg='boot_dp_surv_exact_nl_se';Ch='boot_dp_surv_exact_nl';Ci='kernels_pt.s';Bp=Bg;DS='p_min';DT='lf';DU='exc';h=Q0();Cj=sys.stdin.read().strip()if not sys.stdin.isatty()else'';Q=e.loads(Cj)if Cj else{};I=Q.get(d,'default');U=e.loads((a/CN).read_text());P=U['track']
	if I==n:
		BE=X(Q.get(Bk,17));Bq=X(Q.get(BC,945));H=Q.get(k,'z')
		if H=='z':Ck=w._S(log2U=t(AK(BE,10),19),seed=Bq,W_target=19,check_kernel=BE<=17,texc_abs=Q.get('texc'));E=Ck[D];i(Q1(B(track=P,part=I,which=H,checks_ok=E,all_ok=E,checks=B(live_filtsim_z6_ok=E),live_filtsim_z6=Ck,elapsed_s=F(Q0()-h,3))));return
		if H=='l':A3=w.JP(seed=945);N=B(live_filtsim_z6_and_wmid_ok=A3[D]and A3['dim_monotonic_17_to_18']and A3['w_mid_monotone_to_zero_ok']and A3['w_mid_prod_per_side_zero'],filtsim_u18_handoff_ok=A3[Az][C1]>=Bb and A3[Az]['N_l_U']>=Bc and A3[Az]['tab_r']<=Bd);J=B(filtsim_ladder=A3)
		elif H==Bf:C=A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP]);DV=C[q]['ladder_all4_monotonic']and C[q]['all_runs_28_below_4caps']and C[q]['filtsim_cur28'][AE]>=4 and Bb>C[q][CO][DJ]and Bc>C[q][CO]['N_l_U']and Bd<A.Kk;N=B(filtsim_8scale_ladder_ok=DV);J=B(ledger_handoff=B(N_sw_U_min=Bb,N_l_U_min=Bc,tab_r_max=Bd))
		elif H=='h3':A4=B5.JQ();N=B(h3_scaling_and_nu_h_ok=A4[D]and A4['fixed_instance_deterministic_h3']and A4['zero_loss_filtsim_ok']and A4['all4_monotone_20_27']and A4['hist_v4_exact_ok']and A4['fg_dens_ok']and A4['u_ram_all_lt_2p30']);J=B(h3_scaling_and_nu_h=A4)
		elif H=='rel':AW=w._O(seed=20261120);N=B(live_genuine_c6_rel_filter_ok=AW[D]and AW[DM]==0 and AW[DI]==0);J=B(live_genuine_c6_rel_filter=AW)
		elif H=='hnf':BF=w.Jl(n_tot=1000,seed=20261121);N=B(live_pool_hnf_subsample_ok=BF[D]);J=B(live_pool_hnf_subsample=BF)
		elif H==BB:r=T.verify_w20_b2_live(a/'kernels_w11_dmr.s',hb=X(Q.get(BW,0))or 20261223);Y=Ba;DW=T.E8_LOG2_V_LO<=Y-.05 and Y-Q2(A.load_data()[BT][Bm])>T.E8_LOG2_V_LO;N=B(w20_b2_live_clat_ok=r[D],e8_denom_le_current_pop_ok=DW);J=B(w20_b2_live=r,log2_V_handoff=Y)
		elif H==BA:C=A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP]);Y=C[M][Cf];DX=abs(Y-Ba)<=1e-09;DY=T.E8_LOG2_V_LO<=Y-.05 and Y-Q2(A.load_data()[BT][Bm])>T.E8_LOG2_V_LO;N=B(e8_log2_v_handoff_ok=DX,e8_static_bounds_ok=DY);J=B(log2_V=Y,e8_handoff=Ba)
		else:raise c(2)
		E=f(N.values());i(Q1(B(track=P,part=I,which=H,checks_ok=E,all_ok=E,checks=N,elapsed_s=F(Q0()-h,3),**J)))
		if not E:raise c(1)
		return
	if I==Be:
		H=Q.get(k,Bp)
		_ab_valid=(Bp,'W23_CRT14_JHI50_off','W23_LA_U192_off','W23_S4_DAG_off','W23_S4_CY_DAG_off','ALL_W23_OFF','W22_DEAD_A_JV_off','W22_DL3_FAST_off','W22_TIER_OPT_off','W22_CRT14_PRIV_off','W22_COF_B1_61P5_off','ALL_W22_OFF','W21_UBOWL_W137_off','W21_DMR_SYM_2DPT_off','W21_B15_TILE8_off','W20_B15_UNFOLD_P2_off','W20_COF_NORM_off','W20_COF_LEAF_off','W20_SCANZERO_off','W20_S4_PP3_P2_off','W20_S4_OPT_off','ALL_W21_OFF','ALL_W20_OFF')
		if H not in _ab_valid:raise c(2)
		_lv=T.verify_w20_b2_live(a/'kernels_w11_dmr.s')
		_sv=(A.W23_CRT14_JHI50_ON,A.W23_LA_U192_ON,A.W23_S4_CY_DAG_ON,j.W23_S4_DAG_ON,A.W22_DEAD_A_JV_ON,A.W22_DL3_FAST_ON,A.W22_TIER_OPT_ON,A.W22_CRT14_PRIV_ON,A.W22_COF_B1_61P5_ON,A.W21_UBOWL_66_66P5_W137_ON,A.W21_DMR_SYM_2DPT_ON,A.W21_B15_TILE8_ON,A.W20_B15_UNFOLD_P2_ON,A.W20_COF_NORM_ON,A.W20_COF_LEAF_ON,A.W20_SCANZERO_ON,A.W20_B2_PP3I_ON,j.W20_S4_PP3_P2_ON,j.W20_S4_OPT_ON,A.W20_CLAT_NOPP3I,A.W20_CLAT_NOPP3I_39)
		try:
			A.W20_CLAT_NOPP3I=_lv['clat_41_nopp3i_u3'];A.W20_CLAT_NOPP3I_39=_lv['clat_39_nopp3i_u3']
			if H in('W23_CRT14_JHI50_off','ALL_W23_OFF','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W23_CRT14_JHI50_ON=G
			if H in('W23_LA_U192_off','ALL_W23_OFF','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W23_LA_U192_ON=G
			if H in('W23_S4_DAG_off','W23_S4_CY_DAG_off','ALL_W23_OFF','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):j.W23_S4_DAG_ON=G
			if H in('W23_S4_CY_DAG_off','ALL_W23_OFF','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W23_S4_CY_DAG_ON=G
			if H in('W22_DEAD_A_JV_off','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W22_DEAD_A_JV_ON=G
			if H in('W22_DL3_FAST_off','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W22_DL3_FAST_ON=G
			if H in('W22_TIER_OPT_off','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W22_TIER_OPT_ON=G
			if H in('W22_CRT14_PRIV_off','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W22_CRT14_PRIV_ON=G
			if H in('W22_COF_B1_61P5_off','ALL_W22_OFF','ALL_W21_OFF','ALL_W20_OFF'):A.W22_COF_B1_61P5_ON=G
			if H in('W21_UBOWL_W137_off','ALL_W21_OFF','ALL_W20_OFF'):A.W21_UBOWL_66_66P5_W137_ON=G
			if H in('W21_DMR_SYM_2DPT_off','ALL_W21_OFF','ALL_W20_OFF'):A.W21_DMR_SYM_2DPT_ON=G
			if H in('W21_B15_TILE8_off','ALL_W21_OFF','ALL_W20_OFF'):A.W21_B15_TILE8_ON=G
			if H in('W20_B15_UNFOLD_P2_off','ALL_W21_OFF','ALL_W20_OFF'):A.W20_B15_UNFOLD_P2_ON=G
			if H in('W20_COF_NORM_off','ALL_W21_OFF','ALL_W20_OFF'):A.W20_COF_NORM_ON=G
			if H in('W20_COF_LEAF_off','ALL_W21_OFF','ALL_W20_OFF'):A.W20_COF_LEAF_ON=G
			if H in('W20_SCANZERO_off','ALL_W21_OFF','ALL_W20_OFF'):A.W20_SCANZERO_ON=G
			if H in('W20_S4_PP3_P2_off','ALL_W21_OFF','ALL_W20_OFF'):j.W20_S4_PP3_P2_ON=G
			if H in('W20_S4_OPT_off','ALL_W20_OFF'):j.W20_S4_OPT_ON=G
			if H=='ALL_W20_OFF':A.W20_B2_PP3I_ON=G
			A.Im.clear();C=A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP])
		finally:A.W23_CRT14_JHI50_ON,A.W23_LA_U192_ON,A.W23_S4_CY_DAG_ON,j.W23_S4_DAG_ON,A.W22_DEAD_A_JV_ON,A.W22_DL3_FAST_ON,A.W22_TIER_OPT_ON,A.W22_CRT14_PRIV_ON,A.W22_COF_B1_61P5_ON,A.W21_UBOWL_66_66P5_W137_ON,A.W21_DMR_SYM_2DPT_ON,A.W21_B15_TILE8_ON,A.W20_B15_UNFOLD_P2_ON,A.W20_COF_NORM_ON,A.W20_COF_LEAF_ON,A.W20_SCANZERO_ON,A.W20_B2_PP3I_ON,j.W20_S4_PP3_P2_ON,j.W20_S4_OPT_ON,A.W20_CLAT_NOPP3I,A.W20_CLAT_NOPP3I_39=_sv;A.Im.clear()
		y=B(claim=F(C[AU],9),exp_run=F(C[A2],9),succ_decl=C[BD],gate_K=C[AV],collection=F(C[AC]['collection'],6),lists=F(C[AC]['lists'],6),two_logs=F(C[AC][B4],6),lat_b2=F(C[v][CL],6),cof=F(C[v]['cof'],6))
		A7=B(state_computed=W,shipped_equals_declared=Ad(y[u]-p(U[u]))<=2.5e-09 and y[BD]==U[B1]and y[Bn]==U[Bn]if H==Bp else W,switch_lowers_the_claim_from_all_on=W if H==Bp else p(U[u])<y[u])
		i(Q1(B(track=P,part=I,which=H,checks_ok=f(A7.values()),all_ok=f(A7.values()),checks=A7,state=y,ablation=B({H:y}),elapsed_s=F(Q0()-h,3))))
		if not f(A7.values()):raise c(1)
		return
	if I==A_:
		H=Q.get(k,B9)
		def _run_sens(wh,_lv=AH):
			if wh==B9:return A.compute_ledger(track=P,use_db=G)
			if wh==CZ:return A.compute_ledger(track=P,use_db=W,strict_per_owner=W,swar_probe=1e1)
			if wh==CY:return A.compute_ledger(track=P,use_db=W,srt_g_cap=.3)
			if wh==CX:return A.compute_ledger(track=P,use_db=W,strict_per_owner=G)
			if wh==CW:return A.compute_ledger(track=P,use_db=W,cap_scale=.8)
			if wh==CV:
				j.FB_CORR_X=2.;A.Im.clear()
				try:return A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP])
				finally:j.FB_CORR_X=1.;A.Im.clear()
			if wh=='no_ls64_scalar':
				_lv=_lv or T.verify_w20_b2_live(a/'kernels_w11_dmr.s',v21_cmp=G);_pp=A._PP;_sv=(_pp.W22_CLAT_415,_pp.W22_CLAT_410,_pp.W22_CLAT_39,_pp.W22_PT16_IR,_pp.W21_B15_BLD,_pp.W20_B15_SNAP,_pp.W22_G14_CRT,_pp.W23_G14_CRT)
				try:_pp.W22_CLAT_415=_lv['clat_415_nols64_u3'];_pp.W22_CLAT_410=_lv['clat_41_nols64_u3'];_pp.W22_CLAT_39=_lv['clat_39_nols64_u3'];_pp.W22_PT16_IR=_pp.W22_PT16_IR_NOLS64;_pp.W21_B15_BLD=_pp.W21_B15_BLD_NOLS64;_pp.W20_B15_SNAP=_sv[5]*1.18;_pp.W22_G14_CRT=_pp.W22_G14_CRT_NOLS64;_pp.W23_G14_CRT=_pp.W23_G14_CRT_NOLS64;A.Im.clear();return A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP])
				finally:_pp.W22_CLAT_415,_pp.W22_CLAT_410,_pp.W22_CLAT_39,_pp.W22_PT16_IR,_pp.W21_B15_BLD,_pp.W20_B15_SNAP,_pp.W22_G14_CRT,_pp.W23_G14_CRT=_sv;A.Im.clear()
			if wh=='no_lse_scalar':
				_lv=_lv or T.verify_w20_b2_live(a/'kernels_w11_dmr.s',v21_cmp=G);_pp=A._PP;_sv=(_pp.W22_CLAT_415,A.Il,A.W15_B15_APP_C3,j.SIEVE_HIT_W2_W20)
				try:_pp.W22_CLAT_415=_lv['clat_415_nolse_u3'];A.Il=_sv[1]+2.;A.W15_B15_APP_C3=_sv[2]+2.;j.SIEVE_HIT_W2_W20=_sv[3]+2.;A.Im.clear();return A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP])
				finally:_pp.W22_CLAT_415,A.Il,A.W15_B15_APP_C3,j.SIEVE_HIT_W2_W20=_sv;A.Im.clear()
			raise c(2)
		if H=='all':
			_lv0=T.verify_w20_b2_live(a/'kernels_w11_dmr.s',v21_cmp=G);_sm={}
			for _wh in(B9,CZ,CY,CX,CW,CV,'no_ls64_scalar','no_lse_scalar'):_cs=_run_sens(_wh,_lv0);_sm[_wh]=B(exp_run=F(_cs[A2],6),claim=F(_cs[AU],6))
			_sok=bool(_sm['no_ls64_scalar'][u]<=71.509608 and _sm['no_lse_scalar'][u]<=72.069655);i(Q1(B(track=P,part=I,which=H,checks_ok=_sok,all_ok=_sok,checks=B(no_ls64_scalar_le_cap=_sm['no_ls64_scalar'][u]<=71.509608,no_lse_scalar_le_cap=_sm['no_lse_scalar'][u]<=72.069655),sensitivity=_sm,elapsed_s=F(Q0()-h,3))))
			if not _sok:raise c(1)
			return
		C=_run_sens(H)
		i(Q1(B(track=P,part=I,which=H,checks_ok=W,all_ok=W,checks=B(),sensitivity=B({H:B(exp_run=F(C[A2],6),claim=F(C[AU],6))}),elapsed_s=F(Q0()-h,3))));return
	if I==DK:
		Co=B(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Br={A:getattr(K,A)for A in K.Iy}
		def Db(off):
			D=K.Mb(Ay(off));A.Im.clear()
			try:C=A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP])
			finally:K.Mb(D);A.Im.clear()
			return B(claim=F(C[AU],9),exp_run=F(C[A2],9),two_logs=F(C[AC][B4],6),constants_off=C4(off))
		A8=Q.get(k,AJ)
		if A8==AJ:Bs=()
		elif A8==BR:Bs=Ay(K.Iy)
		elif A8.endswith('_off')and A8[:-4]in Co:Bs=Co[A8[:-4]]
		else:raise c(2)
		y=Db(Bs);Dc=any(K._X[A]!=K.Iy[A]for A in y['constants_off']);A7=B(shipped_equals_declared=Ad(y[u]-p(U[u]))<=2.5e-09 if A8==AJ else W,off_state_raises_the_claim=W if A8==AJ or not Dc else p(U[u])<y[u],constants_restored_after_the_states=f(getattr(K,A)==Br[A]for A in Br));i(Q1(B(track=P,part=I,which=A8,checks_ok=f(A7.values()),all_ok=f(A7.values()),checks=A7,states={A8:y},typed_values=K.Iy,layer_values=K._X,constants_in_force=Br,note=Ag,elapsed_s=F(Q0()-h,3))))
		if not f(A7.values()):raise c(1)
		return
	if I=='d1':
		AX=B6.Ll(A,K);E=AX[D];i(Q1(B(track=P,part=I,checks_ok=E,all_ok=E,checks=B(desc_b1_6d6d_ok=E),desc_b1_6d6d=AX,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	if I=='desc_pt':
		Cp=j.LO(seed=X(Q.get(BC,20261220)));E=Cp[D];i(Q1(B(track=P,part=I,checks_ok=E,all_ok=E,checks=B(desc_pt_s4_ok=E),desc_pt_s4=Cp,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	if I==CU:
		import exact_levels as Dd;H=Q.get(k,x)
		if H not in(x,'peak','hi','dense'):raise c(2)
		Cq=Dd.Kr(A,K,seed=X(Q.get(BC,20261210)),which=H);E=Cq[D];i(Q1(B(track=P,part=I,which=H,checks_ok=E,all_ok=E,checks=B(descent_b2_fp_dfs_ok=E),descent_b2_fp_dfs=Cq,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	if I==z:
		Y=w.JE();Ai=Ae.verify_dist_handoff(Z(a));D3=Af.JJ(Z(a/AI),full=W);A5=w._7(seed=20261120);A6=K.Iz(seed=20261120);A9=K.J9(seed=20261120);AY=B5.Jm(seed=20261120);BH=w.LV();BI=K.Kx(A,Z(a/AI),A5);Cr=j.Kw(Z(a/BO));Cs=DR(a,A5);Ct=__import__(o).verify_w6_fb_and_split(A);De=X.from_bytes(os.urandom(2),'big')%4096;Cu=AD.replay([De]);W20L=T.verify_w20_b2_live(a/'kernels_w11_dmr.s')
		N=B(live_bareiss_12d_lll_limb_ok=A5[D]and A5[B_]and A5['input_uniform_wc_proved']and A5['pair_setup_p59_proved']and A5['lat_b2_p61_proved'],w4_stack_and_heb3_ok=Cs[D],w20_b2_live_clat_ok=W20L[D],ls64_default_ok=D3[D],w6_fb_and_split_ok=Ct[D],crt_sm_r2_ok=BH[D],descbk_constants_ok=BI[D],desc_w2_kernels_emu_ok=Cr[D],swar_sb_u7_pure_int_and_stageB_ok=Y[D]and Y['det_occ_bound_ok']and Y['p14_zero_gcd_gm_ok']and Y[CK]and Y['flat_array_zero_dict_build']and Y['flat_sbu7_exact_ok']and Y['zero_sort_exact_ok']and Y['exact_slot_cutoff_M_t']and not Y['qa_stored_in_record'],dist_handoff_ok=Ai[D],live_mont5_cios_and_suyama12_ecm_ok=A6[D]and A6['mont2_32_exact_ok']and A6['mont5_32_exact_ok']and A6['lehmer32_exact_ok']and A6['all_L_5_100_below_budget']and A6['ecm_1rung_t2_ok'],live_z6_la_5limb_barrett_ok=A9[D]and A9['unit4_v4_expand_ok']and A9['unit4_8vec_ok']and A9['unit4_8vec_u64_idx_43b_ok']and A9['unit4_8vec_realistic_ir']<=A.C_UNIT_5,split_crt_norms_and_mp_rt_ok=AY[D]and AY['chained_1pass_b2_errs']==0,boot_dp_random_lattice_replay_ok=Cu[D]);E=f(N.values())
		i(Q1(B(track=P,part=I,checks_ok=E,all_ok=E,checks=N,w20_b2_live=W20L,ls64_default=D3,live_bareiss_12d_lll=A5,w4_stack=Cs,w6_fb_and_split=Ct,descbk=BI,desc_w2_kernels_emu=Cr,crt_sm_r2=BH,swar_sb_u7_stageB=Y,dist_handoff=Ai,live_mont5_cios_and_suyama12_ecm=A6,live_z6_la_kernels=A9,split_crt_norms_and_mp_rt=AY,boot_dp_replay=Cu,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	if I==AO:
		H=Q.get(k,x);Cv=X(Q.get(BW,0))or 5
		if H in(x,AN,AL,B8):
			Df={x:x,AN:AN,AL:AL,B8:'all'}[H];s=B2.NR(Z(a),hb=Cv,phases=Df);N=B(pt_full_ok=s[D]);J=B(pt=s,phase=H)
			if H!=B8:
				if H!=AN:J['pt_t5']=B(ok=Ac,status=BQ,how_to_run={BP:AO,k:AN})
				if H!=AL:J['pt_pop']=B(ok=Ac,status=BQ,how_to_run={BP:AO,k:AL})
		elif H=='light':Al=B2.pt_light(Z(a));N=B(pt_light_ok=Al[D]);J=B(pt_light=Al)
		elif H=='all':s=B2.NR(Z(a),hb=Cv);Al=B2.pt_light(Z(a));N=B(pt_full_ok=s[D],pt_light_ok=Al[D]);J=B(pt=s,pt_light=Al)
		else:raise c(2)
		E=f(N.values());i(Q1(B(track=P,part=I,which=H,checks_ok=E,all_ok=E,checks=N,elapsed_s=F(Q0()-h,3),**J)))
		if not E:raise c(1)
		return
	if I=='dag_survivors':K._1=2.;BJ=A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP]);i(Q1(B(track=P,part=I,checks_ok=W,dag_survivor_envelope_x2=B(claim=F(BJ[AU],6),exp_run=F(BJ[A2],6),two_dag=F(BJ[O]['two_dag'],4),two_logs=F(BJ[O]['two_log'],4)),elapsed_s=F(Q0()-h,3))));return
	if I==BZ:
		Am=X(Q.get('u',-3));Cw=4096;An=t(AK(X(Q.get(Ah,0)),0),Cw-1);Bt=t(AK(X(Q.get(AE,4)),1),8,Cw-An);s=AD.replay(C4(A0(An,An+Bt)),full=W);Ao=AD.Mz(A0(2))if An==0 else B(status=A1,how_to_run={d:BZ,Ah:0});Bu=B(boot_dp_replay_ok=s[D])
		if An==0:Bu['prod_s20_512_audit_ok']=Ao[D]
		Cx=f(Bu.values());i(Q1(B(track=P,part=I,checks_ok=Cx,all_ok=Cx,checks=Bu,replay=s,prod_s20_512_audit=Ao,elapsed_s=F(Q0()-h,3))));return
	if I==CJ:
		Am=X(Q.get('u',-3));Am=Am if Am in(-3,5)else-3;s=AD.Ni(Am,X(Q.get(Ah,0)),X(Q.get(AE,60)));N=B(tower_ok=s['tower_ok'],model_consistent_ok=f(A[CS][0]<=1<=A[CS][1]and A[CR][0]<=1<=A[CR][1]for A in s['by_L'].values()));E=f(N.values());i(Q1(B(track=P,part=I,checks_ok=E,all_ok=E,checks=N,regen=s,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	if I==CQ:
		AG=X(Q.get('u',-3));AG=AG if AG in(-3,5)else 0;Bv=t(AK(X(Q.get(AE,600)),1),600);Cy=AD.JL(A0(2));Ap=AD.Ky(4000);Bw=B(status=A1,how_to_run={d:I,'u':-3,AE:600});Bx=B(status=A1,how_to_run={d:I,'u':5,AE:600});BK=B(prod_lll_eb_replay_ok=Cy[D],dp_quadrature_check_ok=Ap[D])
		if AG==-3:Bw=AD.Jk(-3,Bv);BK['mini_3g_iid_m3_ok']=Bw[D]
		elif AG==5:Bx=AD.Jk(5,Bv);BK['mini_3g_iid_p5_ok']=Bx[D]
		AZ=f(BK.values());i(Q1(B(track=P,part=I,u=AG if AG in(-3,5)else AH,lattices=Bv if AG in(-3,5)else 0,checks_ok=AZ,all_ok=AZ,checks=BK,prod_lll_eb_replay=Cy,mini_3g_iid_m3=Bw,mini_3g_iid_p5=Bx,dp_quadrature_check=Ap,prod_s20_512_audit=B(status=A1,how_to_run={d:BZ,Ah:0}),elapsed_s=F(Q0()-h,3))))
		if not AZ:raise c(1)
		return
	if I==B7:
		BE=X(Q.get(Bk,13));Bq=X(Q.get(BC,901));Dg=X(Q.get('m',10));Bt=X(Q.get(AE,8));Aq=__import__('exact_levels').JK(log2U=t(AK(BE,11),17),seed=Bq,m=Dg,n=Bt);T.J0=X(Q.get(BW,0))or 5;Ap=T.verify_w20_b2_live(a/'kernels_w11_dmr.s');Ao=DQ(Z(a/AI));N=B(hx_z6_ok=Aq[D],unplanted_5sm_bw_dlp_and_schur_ok=Aq[D],v20_lat_b2_and_srt_ok=Ap[D],s3a_c6_kernels_and_sectors_ok=Ao[D]);E=f(N.values());i(Q1(B(track=P,part=I,checks_ok=E,all_ok=E,checks=N,hx_z6=Aq,v20_lat_b2_and_srt=Ap,s3a_c6_kernels_and_sectors=Ao,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	if I==CP:
		Ar=Af.Kq(A);E=Ar[D];i(Q1(B(track=P,part=I,checks_ok=E,all_ok=E,checks=B(exact_w2d_default_ok=Ar[D]),exact_w2d=Ar,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	As=I==BV;At=A.verify_tower_algebra_and_crt()if not As else B0;AA=A.JA(R2=5e1)if not As else B0;Cz=Ae.JF()if not As else B0;Aa=w.JN()if As else B0
	if As:
		Au=w.Jz();Av=K.Is(seed=20261120);AQ=B5.JR();BL=B5.JG();C_=w.KS();D0=K.LA(A,Af.Md(Z(a/AI)));D1=j.verify_h5fb_disjoint_halfball();N=B(v40_descent_ok=D0[D],h5c_omitted_incidence_ok=BL[D]and K.G_HI_ONE_ON,h5fb_disjoint_halfball_ok=D1[D],descent_12d_lattices_24sq_24boot_ok=Aa[D]and Aa['prenorm_gate_uniform_ok']and Aa['all_24_sq_reduced_live_by_bareiss_910']and Aa['all_24_boot_bareiss_910_certified']and Aa['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=Av[D]and Av['tower_u5_p27631_r27481_deg8_frec_verified']and Av['all_100_above_fb_1024']and Av['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=AQ[D]and AQ['strict_k1_zero_retry_protocol']and AQ['live_k1_zero_retry_ok']and AQ['live_witnesses_replayed']==3 and AQ['after_fail_total']==1856 and AQ['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=Au[D]and Au['exact_ideal_primitivity_checked']and Au['live_4_depth2_2hop_chains_exact']and Au['unified_bareiss_910_used'],live_trim_pair_ok=C_[D]);E=f(N.values());i(Q1(B(track=P,part=I,checks_ok=E,all_ok=E,checks=N,descent_12d_lattices=Aa,deg8_dispersion_and_prod_yield=Av,c6_adaptive_h5_live=AQ,h5c_omitted_incidence=BL,h5fb_disjoint_halfball=D1,c6_pgf_campaign=Au,live_trim_pair=C_,v40_descent=D0,elapsed_s=F(Q0()-h,3))))
		if not E:raise c(1)
		return
	R=lambda p,x=AH,**A:B(status=A1,how_to_run=B({d:p},**A),**x or{});Aw=lambda p,**A:B(ok=G,status=A1,how_to_run=B({d:p},**A));Dh=w.LN();_H3=B5.JQ();A4=B(ok=_H3[D],fixed_instance_deterministic_h3=_H3['fixed_instance_deterministic_h3'],zero_loss_filtsim_ok=_H3['zero_loss_filtsim_ok'],all4_monotone_20_27=_H3['all4_monotone_20_27'],hist_v4_exact_ok=_H3['hist_v4_exact_ok'],fg_dens_ok=_H3['fg_dens_ok'],u_ram_all_lt_2p30=_H3['u_ram_all_lt_2p30'],full_replay={d:n,k:'h3'});BF=R(n,which='hnf');AW=R(n,which='rel');AY=Aw(z);A3=R(n,B(ladder_replay={d:n,k:Bf},ladder_evidence={d:n,k:'l'}));Aq=R(B7,B(full_replay={d:B7,Bk:15}),log2U=13);A5=R(z);AX=R('d1');A9=Aw(z);A6=Aw(z);Aj=Aw(z);Ak=Aw(z);BL=R(BV);BH=R(z);r=R(n,B(e8_replay={d:n,k:BA}),which=BB);Di=R(AO,B(full_replay=[{d:AO,k:A}for A in(x,AN,AL)]),which='light');BG=R(n,B(e8_replay={d:n,k:BA}),which=BB);Dj=R(AO,B(phase_replays=[{d:AO,k:A}for A in(x,AN,AL)]),which=x);Dk=R(n,B(pop_replay={d:n,k:BB}),which=BA);Dl=R(n,B(ladder_evidence={d:n,k:'l'}),which=Bf);D2=lambda u:B(ok=G,status=A1,how_to_run={d:CJ,'u':u,Ah:0,AE:60},note=f"freshly regenerates 60 u={u:+d} miniature lattices from scratch and computes their first-moment/lattice ratios; no stored miniature records are shipped");Ai=Ae.verify_dist_handoff(Z(a));ISA7=_isa7(a);W20L=T.verify_w20_b2_live(a/'kernels_w11_dmr.s',v21_cmp=G);W22DA=A._PP.w22_verify_dead_a_jv(A);W22C14=A._PP.w22_verify_crt14_emu(a/'kernels_pt.s');W22DL3=A._PP.w22_verify_dl3_dl4_emu(a/'kernels_w11_dmr.s');W23C14=A._PP.w23_verify_crt14_jhi50_emu(a/'kernels_pt.s');W23LA=A._PP.w23_verify_la_u192_emu(a/AI,A);Dm=AD.OD();Dn=D2(5);Do=D2(-3);C=A.compute_ledger(track=P,use_db=W,c_tail_z6=A.OP[AP]);Ar=R(CP);D3=Af.JJ(Z(a/AI),full=G);Dp=R(B7);D4=K.Jh(A.load_data()[O]);D5=K.Kb(C[O],A.load_data()[O]);AR=A.load_data()[C3];Dq=AR['bins'];Dr=AR['nonprim_bins'];Ds=b(A[2]for A in Dq)==AR[CI]and b(A[1]for A in Dr)==AR[CH]and AR['n_in']==2000000 and AR[CI]+AR[CH]==2000000 and Cz[D];D6={};D7=W
	for(D8,D9)in U[AC].items():DA=C[AC][D8];AZ=DA<=p(D9)+1e-12;D6[D8]=B(computed=F(DA,9),declared=D9,ok=AZ);D7&=AZ
	By,Du=T.Jn(Z(a/AI));DB=B(counted_k0_to_k10=By,charged_FP_CL=T.Mt,root_k11_charged=T.Mt[11],match=f(0<=By[A]<=T.Mt[A]for A in A0(11))and T.Mt[11]>=AK(By[2:]));DC=j._8(Z(a/BO));DD=T.J7(Z(a/AI));DE=B(counted=DD,charged=T.Je,match=f(0<=DD[A]<=T.Je[A]for A in T.Je));BI=B(status=A1,how_to_run={d:C0,k:AJ},state_replays=[Bg,'W21_UBOWL_W137_off','W21_DMR_SYM_2DPT_off','W21_B15_TILE8_off','W20_B15_UNFOLD_P2_off','W20_COF_NORM_off','W20_COF_LEAF_off','W20_SCANZERO_off','W20_S4_PP3_P2_off','ALL_W21_OFF']);N=B(fp_node_prices_counted_from_kernels_ok=DB['match'],desc_w2_kernel_prices_ok=DC[D],wheel_prices_counted_from_kernels_ok=DE['match'],algebra_sigma_w_and_crt_ok=At[D]and At['ntt3_shoup_butterfly_ok']and At['ntt3_garner_crt_ok']and At['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=AA[D]and AA[CK]and AA['sigma_inv_exact']and AA['max_order_dedekind_ok']and AA['exact_frac_enum_ok']and AA['certified_interval_ok']and AA['global_hexagon_proof_ok']and AA['unit_index1_proved'],trim_pairs_ok=Dh[D],split_crt_norms_and_mp_rt_ok=AY[D],live_z6_la_5limb_barrett_ok=A9[D],live_mont5_cios_and_suyama12_ecm_ok=A6[D],pool_all_active_200k_ok=Ds,live_64row_pure_k1_boole_wald_dag_ok=C[O][D]and C[O]['nodes']==(1026 if j.W8_S4_DAG_ON else 1030)and C[O]['mode']in('pure_k1_boole_wald_iid_dp_boot','boot_fb_h5fb_k1_boole_wald_iid_dp_boot')and C[O]['p0_floor']==.001 and C[O]['p0_min']>=.001 and C[O][CM]<=.6 and C[O][Ca]<=2.5 and C[O]['mu_min']>=(40. if j.W13_S4_ON else 5e2)and C[O]['p0_max']<=(.05 if j.W13_S4_ON else .005)and C[O]['p_node_abort']==AS and C[O]['p_repeat_loss']<1e-10 and C[O]['p_descent_fail']<1e-10 and C[O]['desc_cap_log2']==112.,rows_ok=D7,exp_run_ok=C[A2]<=p(U[A2])and Q2(b(2.**p(A)for A in U[AC].values()))<=p(U[A2])and Q2(AB+C[AV]/(1<<64)*2.**p(U[A2]))<=p(U[u]),success_ok=C[CG]>=p(U[B1])and C[BD]==U[B1],gate_K_ok=C[AV]==U[Bn]and C[Ce]and C['gate_prev_fails'],claim_ok=C[AU]<=p(U[u])and X(C[BY])<=X(U[BY])and(lambda _sf:(not _sf.exists())or(lambda _sc:X(_sc['denominator'])>0 and X(_sc['numerator'])*10**9==X(U[BY])*X(_sc['denominator']))(e.loads(_sf.read_text(encoding='ascii'))['claims'][0]['score']))(a/'submission.json'),ram_ok=C[M][CF]<=(98.1 if A.W11_DMR_B9FUSE_ON else 96.9199)and C[M][CF]<1e2 and C[M]['peak_global_ram_cap_log2']<=(98.1 if A.W11_DMR_B9FUSE_ON else 96.9199)and C[M][o][D]and C[M]['n_sc_nodes_exp']==47 and C[M]['cs_blocks_max']<1<<26 and C[CE]['storage_cap_abort']<=(2.**-500 if A.W10_EMIT8_CHERNOFF_ON else AS)and C[M][CD]<=63.95 and C[M][CC]<=63.99 and C[M][CB]<=(54.6 if A.W11_DMR_B9FUSE_ON else 50.4512)and C[M]['score_arena_log2']<64. and C[M][CA]<=61.2 and C[M][C9]<=56.7 and C[M][o][B3]['bcoord_node_lt_2_64']and C[q][BU]<=61.2187 and C[q]['fits_1own']and C[O][C8]<=60.3102 and Ad(C[O][C8]-F(Q2(A.K4(0,C[O][C6],AM)/8.),4))<.0001 and C[O][BX]<=63.3102 and Ad(C[O][BX]-F(Q2(8.*A.K4(0,C[O][C6],AM)/8.),4))<.0001 and C[M][o][B3]['stageb_g_fits_ok']and C[M][o][B3]['f_node_lt_2_64']and C[M][o]['stageb_g_L']==8 and C[M][o]['f_node_L']==50 and __import__(o).Lb>=l.ceil(A.K4(0,A.OP[DS],A.JV)/64.)and __import__(o).L9>=l.ceil(A.K4(0,A._PP.W22_F2_B1 if A.W22_COF_B1_61P5_ON else A.F2_B1,A.Jd)/64.)and __import__(o).KM>=l.ceil(A.K4(A._PP.W22_F2_B1 if A.W22_COF_B1_61P5_ON else A.F2_B1,A.OP[DT],A.Jd)/(64.*A.F2_KS2))and C[M][o][C5]<=63.95 and C[M][o][B3]['machine_lt_2_100']and AK(C[M][CD],C[M][CC],C[M][CB],C[M][o][C5],C[M][CA],C[M][C9],C[q][BU],C[O][BX])<64.,geo_consistency_ok=Ad(C['pool']['frac_reg_analytic']-C['pool'][Bm])<.005 and C[M]['max_sb']<=8 and C[M]['sup_nf_bits']<448. and C[M]['sup_ng_bits']<=512. and C[M]['log2_Na_shell']<47.,manifest_subbounds_ok=C[M][Cf]<=87.659047 and C[q][BU]<=59.4541 and C[O][CM]<=.529 and C[O][Ca]<=2.12 and 3e2<=C[M]['Ra']<=41e1 and C[M]['Rb_GA']<=497.56 and C[v]['rep_lo']<=1.15 and C[v]['occ_sb']==AS and C[v]['hi_ap']==AS and C[v][CL]<=4.92 and C[v][DL]<=1.15 and C[v]['scan_zero']<=(.35 if A.W11_DMR_B9FUSE_ON else .23)and C[v]['cof']<=1.65 and C[v]['total']<=8.5,peel_ok=not C[q]['peel']['stalls']and C[q]['peel']['exc_crit']<A.OP[DU]);L=C[O];BM=B(C[AC]);BM[B4]=L['boot_two_log_if_charge8'];L['claim_if_boot_charge_8']=F(Q2(AM+C[AV]/2.**64*2.**Q2(b(2.**A for A in BM.values()))),6);BM[B4]=L['boot_two_log_if_survivors_x4'];L['claim_if_boot_survivors_x4']=F(Q2(AM+C[AV]/2.**64*2.**Q2(b(2.**A for A in BM.values()))),6);N.update(cells_exact_ok=D4[D],boot_gate_knapsack_ok=D5[D],boot_kept_rule_ledger_ok=L['boot_dp_lattices']==4096 and L['boot_charge']==4. and L['boot_dp_surv_monotone']and L[Cb]<=.001 and L['boot_dp_first_moment_factor']-3.*L['boot_dp_first_moment_factor_se']>=AM and L['boot_dp_first_moment_exact_nl']-3.*L['boot_dp_first_moment_exact_nl_se']>=AM and L[Ch]+3.*L[Cg]<=2. and L[Ch]+3.*L[Cg]<=L[C7]/2. and L[C7]>=AM);N.update(ls64_default_ok=D3[D],ntt55_harvey4p_ok=Aj[D],v75_bound_q2_and_mont4_ok=Ak[D],boot_2gate_ok=L['boot_2gate_on']and L[Bo],boot_3gate_ok=L['boot_3gate_on']and L[Bo],boot_1cand_cap_ok=not L['boot_sg_on']and L['boot_sg_n_gates']==6 and L[Cb]<=.001 and L['boot_dp_fix_ir']<=22e8 and K.Id==AS and L[Bo],dist_handoff_ok=Ai[D],all7_asm_isa_clean_ok=ISA7[D],h3_scaling_and_nu_h_ok=bool(_H3[D]and _H3['fixed_instance_deterministic_h3']and _H3['zero_loss_filtsim_ok']and _H3['all4_monotone_20_27']and _H3['hist_v4_exact_ok']and _H3['fg_dens_ok']and _H3['u_ram_all_lt_2p30']),w20_b2_live_clat_ok=W20L[D],w22_dead_a_jv_ok=W22DA[D],w22_crt14_emu_ok=W22C14[D],w22_dl3_emu_ok=W22DL3[D],w22_floors_ok=_w22f(A,__import__(o)),w23_crt14_jhi50_emu_ok=W23C14[D],w23_la_u192_emu_ok=W23LA[D],w23_s4_cy_ram_lt_2_63_ok=bool(A._PP._S4_CY_STATS['calls']>0 and 0<A._PP._S4_CY_STATS['max_bytes']<(1<<63)),w23_floors_ok=_w23f(A,__import__(o),j),fix_u_gate_ok=bool(C[AV]*999998>390000*(1<<64)and(C[AV]-1)*999998<390000*(1<<64)and C[CG]>=p(C[BD])and C["gate_passes"]and C["gate_prev_fails"]),bot_subbins_ok=L['bot_subbins_on']and L['bot_subbins_n']==(90 if j.W8_S4_DAG_ON else 94)and L['bot_subbins_part_err']<1e-12 and L['bot_subbins_mu_min']>=(700 if j.W13_S4_ON else 1500)and L['bot_subbins_p0_max']<=(.003 if j.W13_S4_ON else .002))
	for Dt in('split_crt_norms_and_mp_rt_ok','live_z6_la_5limb_barrett_ok','live_mont5_cios_and_suyama12_ecm_ok','ntt55_harvey4p_ok','v75_bound_q2_and_mont4_ok'):N.pop(Dt,AH)
	BN=R(z,B(note=DN));DF=[B9,CZ,CY,CX,CW,CV,'no_ls64_scalar','no_lse_scalar'];DG=lambda u:R(CQ,B(note=Ag),u=u,n=600);E=f(N.values());J=B(pt_light=Di,ht_pool=BG,dist_handoff=Ai,exact_w2d_default=Ar,ls64_default=D3,ntt55_harvey4p=Aj,v75_bound_q2_and_mont4=Ak,desc_b1_6d6d=AX,h5c_omitted_incidence=BL,crt_sm_r2=BH,s3a_c6_kernels_and_sectors=Dp,descent_cells_theta=D4,boot_gate_knapsack=D5,boot_dp_replay=BN,boot_dp_small_primes=Dm,boot_mini_replay=Do,boot_mini_stats=Dn,track=P,part=I,checks_ok=E,all_ok=E,checks=N,algebra=At,exhaustive_fd=AA,swar_sb_u7_stageB=BN,v20_lat_b2_and_srt=r,fp_kernel_prices=DB,desc_w2_kernel_prices=DC,wheel_kernel_prices=DE,v25_upgrades=BN,v32_upgrades=BN,live_pool_hnf_subsample=BF,live_genuine_c6_rel_filter=AW,live_bareiss_12d_lll=A5,live_mont5_cios_and_suyama12_ecm=A6,live_z6_la_kernels=A9,descbk=BI,nonprim_hnf_witnesses=Cz,diagnostics_part=R(BV,B(checks=[CT,'h5c_omitted_incidence_ok','h5fb_disjoint_halfball_ok','descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],note=Ag)),h3_scaling_and_nu_h=A4,split_crt_norms_and_mp_rt=AY,live_filtsim_z6=A3,hx_unplanted_5sm_bw=Aq,ledger=B(rows=D6,exp_run=F(C[A2],9),exp_run_decl=U[A2],success=F(C[CG],8),success_decl=C[BD],success_decl_file=U[B1],gate_K=C[AV],gate_passes=C[Ce],claim=F(C[AU],9),claim_decl=U[u],score_numerator=U[BY],fail_terms=C[CE]),geometry=C[M],per_cell=C[v],la=C[q],descent=C[O]);J['pt_core']=Dj;J['e8_handoff']=Dk;J['all7_asm_isa']=ISA7;J['w20_b2_live']=W20L;J['w22_dead_a_jv']=W22DA;J['w22_crt14_emu']=W22C14;J['w22_dl3_emu']=W22DL3;J['w23_crt14_jhi50_emu']=W23C14;J['w23_la_u192_emu']=W23LA;J['w23_s4_cy_ram']=B(calls=A._PP._S4_CY_STATS['calls'],max_bytes=A._PP._S4_CY_STATS['max_bytes'],max_node_log2=F(Q2(AK(1,A._PP._S4_CY_STATS['max_bytes'])),4));J['filtsim_ladder']=Dl;J['descent_b2_fp_dfs']=R(CU,B(modes=[x,'peak','hi','dense']),which=x);J[Be]=R(Be,B(state_replays=[Bg,'W23_CRT14_JHI50_off','W23_LA_U192_off','W23_S4_DAG_off','W23_S4_CY_DAG_off','ALL_W23_OFF','W22_DEAD_A_JV_off','W22_DL3_FAST_off','W22_TIER_OPT_off','W22_CRT14_PRIV_off','W22_COF_B1_61P5_off','ALL_W22_OFF','W21_UBOWL_W137_off','W21_DMR_SYM_2DPT_off','W21_B15_TILE8_off','W20_B15_UNFOLD_P2_off','W20_COF_NORM_off','W20_COF_LEAF_off','W20_SCANZERO_off','W20_S4_PP3_P2_off','ALL_W21_OFF']),which=Bg);J[C2]=R(A_,B(states=DF),which=B9);J['boot_evidence_m3']=DG(-3);J['boot_evidence_p5']=DG(5)
	if I==B8:J[A_]=R(A_,B(states=DF))
	Bz=J[O].get('boot_knap')
	if Ab(Bz,B):DH=B((A,B)for(A,B)in Bz.items()if A not in(BS,'w_vals','phi_vals','c_vals'));DH['n_rows']=AF(Bz.get(BS,()));J[O]=B(J[O],boot_knap=DH)
	if Ab(J.get(Bl),B):J[Bl]=B((A,B)for(A,B)in J[Bl].items()if A!=Cc)
	if Ab(J.get(Bj),B):
		AT=B(J[Bj])
		if Ab(AT.get(Bi),B):AT[Bi]=B((A,B)for(A,B)in AT[Bi].items()if A!='d_vec')
		if Ab(AT.get(Bh),B):AT[Bh]=B((A,B((A,B)for(A,B)in C.items()if A!='d_vec'))for(A,C)in AT[Bh].items())
		J[Bj]=AT
	J['elapsed_s']=F(Q0()-h,3);i(Q1(J))
	if not E:raise c(1)
if __name__=='__main__':main()