q=1.;a=len;A7=enumerate;AA=reversed;A1=round;U=all;t=set;V=sum;O=pow;I=range;A2='ncols';A3='N_sw';Aa='two_sided_surv_max_over_up';b='N_l_U';Z='N_sw_U';A8=A3;A9=A2;Ae='descent';BV='pool_quad';BW=bytearray;Af='boot';AE='special_q';B3=AA;A5='frac_reg';A4='res_fano_v_over_m';T='texc';N='surplus';AQ='EMB_ZK';AR='t4_geom';A6=next;y='mean_M_over_mu';s='pgf_ok';r='ok';AH=list;o=complex;l=sorted;h=float;j=U;g=A7;c=zip;Y=dict;X=O;W=any;S=None;Q=tuple;R=min;P=int;L=True;K=.0;F=abs;J=False;H=A1;G=q;B=max;D=V;A=a;C=I;import bisect as B4,functools as Cb,heapq as z,json,math as k,random;from fractions import Fraction as AD;from math import ceil,exp,floor,log2,pi,sqrt;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;E=k.sumprod
def Lo(a,v):A=a;return[E(A[0],v),E(A[1],v),E(A[2],v),E(A[3],v),E(A[4],v),E(A[5],v)]
def Cr(A,B):return[[D(A[E][C]*B[C][F]for C in C(6))for F in C(6)]for E in C(6)]
def BX(G,v):return E(v,(E(G[0],v),E(G[1],v),E(G[2],v),E(G[3],v),E(G[4],v),E(G[5],v)))
def Np(a):
	E=A(a);B=[A[:]for A in a];G=J=1
	for D in C(E-1):
		if B[D][D]==0:
			F=A6((A for A in C(D+1,E)if B[A][D]),-1)
			if F<0:return 0
			B[D],B[F]=B[F],B[D];G=-G
		F=B[D][D]
		for H in C(D+1,E):
			for I in C(D+1,E):B[H][I]=(B[H][I]*F-B[H][D]*B[D][I])//J
		J=F
	return G*B[E-1][E-1]
def _2(cs,s,p):
	A=0
	for B in B3(cs):A=(A*s+B)%p
	return A
def _u(a,s,p):
	B=X(3,-1,p);A=[1]
	for E in C(5):A.append(A[-1]*s%p)
	return D(a[B]*(D(M._w[B][C]*A[C]for C in C(6))%p)for B in C(6)if a[B])*B%p
def MW(n):return n>=2 and j(n%A for A in C(2,P(n**.5)+1))
def JE():
	BY=M.load_data();s=BY[AR];Dv=BY[BV]['kap'];Cs,Ct,AP,Dw,BZ=s['GA'],s['GB'],s['SMAT'],s['FAC6'],s['UMATS'];Ba=[[o(A,B)for(A,B)in A]for A in s[AQ]];Cu=[o(A,B)for(A,B)in s['EMB_W']];Bb=Cr(AP,AP);a=random.Random(20261120);Ah=0;Cv=0x8000800080008000;Bc=M.Ia;Bd=a.getrandbits;Q0=a.randint;Q1=a.randrange
	for i in C(2000):
		Cw=a.random()<G/9.;Be=48 if Cw else 0;Bf=0;Bg=J
		for Dx in C(16):
			Bh=[3520+Bc(Bd,2401)for A in C(4)];Bi=[Bc(Bd,8481)for A in C(4)];Cx=[32768-A+Be for A in Bh];A5=[Cx[A]+Bi[A]for A in C(4)]
			if W(A>=65536 for A in A5):Ah+=1
			Cy=A5[0]|A5[1]<<16|A5[2]<<32|A5[3]<<48;Bf|=Cy
			if W(Bi[A]+Be>=Bh[A]for A in C(4)):Bg=L
		if(Bf&Cv!=0)!=Bg:Ah+=1
	Ai=K
	for i in C(500):
		Bj=[Q0(-450,450)for A in C(6)];Bk=[Q0(-750,750)for A in C(6)]
		if not W(Bj)or not W(Bk):continue
		Bl=Bm=K
		for A0 in C(3):Bn=D(Ba[A0][A]*Bj[A]for A in C(6));Bo=D(Ba[A0][A]*Bk[A]for A in C(6));Aj=M._g*Cu[A0]*(Bn*Bn);Bp=Aj-Bo*Bo;Bl+=log2(Bp.real**2+Bp.imag**2);Bm+=log2(Aj.real**2+Aj.imag**2)
		Ai=B(Ai,F(Bl-Bm))
	Cz=M._j(16383);Ak=Cz[1:];U=(1<<64)-1
	if M.Ix is S:
		C_=M._j((1<<17)-1);n=[]
		for E in C_:
			if E>=16384:
				if M._g%E==0:n.append(E);continue
				if E&7 not in(1,3):continue
				Al=M._Q([0,1,0,0,0,0],E,E);Al[1]=(Al[1]-1)%E;A6=M.K6(Al,M._f,E)
				if A(A6)>1:
					Bq=M.Mp([-A%E for A in M.Jg],A6,E)
					if A(M.K6(Bq,A6,E))>1:n.append(E);continue
					p=M.JU(Bq,(E-1)//2,A6,E);p[0]=(p[0]-1)%E
					if A(M.K6(p,A6,E))>1:n.append(E)
		M.Ix=n
	n=M.Ix;Am=l(Ak+n,reverse=L);AS,An=[],[];D0=(1<<64)-1
	for E in Am:
		Br=J
		for(Bs,Bt)in g(AS):
			if Bt*E<=D0:AS[Bs]=Bt*E;An[Bs].append(E);Br=L;break
		if not Br:AS.append(E);An.append([E])
	Bu=AH(c(AS,An));Bv=[]
	for(Bw,D1)in Bu:m=Bw<<64-Bw.bit_length();Ao=((1<<128)-1)//m-(1<<64);Bv.append((m,Ao,[X(1<<64,A,m)for A in C(1,8)],[(A,X(A,-1,1<<64),U//A)for A in D1]))
	Ap=[2]+Am;Aq=0;Ar=0;D2=k.sumprod
	for i in C(20):
		u=a.getrandbits(390)|1<<389
		for i in C(3):u*=Ap[Q1(A(Ap))]
		if n:u*=n[Q1(A(n))]
		Bx=Ak[Q1(A(Ak))]
		if u.bit_length()+3*Bx.bit_length()<=511:u*=Bx**3
		As=1;By=(u&-u).bit_length()-1;D3=u>>By;As<<=By;A7=[D3>>64*A&U for A in C(8)];At=30
		for(m,Ao,AT,Bz)in Bv:
			At+=66+4*A(Bz);Au=A7[0]+D2(A7[1:],AT);A8=Au&U;D4=Au>>64&U;D5=Au>>128;Av=A8+D4*AT[0]+D5*AT[1];A9=Av&U;AA=Av>>64&U;D6=Av>>128
			if D6:A9+=AT[1];AA+=A9>>64;A9&=U
			if AA>=m:AA-=m
			B_=Ao*AA;Aw=(B_&U)+A9;D7=(B_>>64)+AA+(Aw>>64)+1&U;Aw&=U;y=A9-D7*m&U
			if y>Aw:y=y+m&U
			if y>=m:y=y-m&U
			for(E,C0,D8)in Bz:
				if y*C0&U<=D8:
					while L:
						At+=50;C1=[0]*8;Ax=0
						for AB in C(8):C2=A7[AB]-Ax;Ay=1 if C2<0 else 0;C3=(C2&U)*C0&U;C1[AB]=C3;Ax=(C3*E>>64)+Ay
						if Ax==0:A7=C1;As*=E
						else:break
		Ar=B(Ar,At);D9=D(A7[A]<<64*A for A in C(8));Az=u;C4=1
		for E in Ap:
			while Az%E==0:Az//=E;C4*=E
		if As!=C4 or D9!=Az:Aq+=1
	C5,DA,BZ,AP,Bb,C6=M._a(s);A_=BX
	def DB(a):
		if Q(-A for A in a)<Q(a):return J
		for D in C(6):
			E=A_(DA[D],a)
			if E<0:return J
			if E==0:
				A=Lo(BZ[D],a);F=[-A for A in A]
				if Q(F if Q(F)<Q(A)else A)<Q(a):return J
		for H in(AP,Bb):
			B=Lo(H,a);G=[-A for A in B]
			if Q(G if Q(G)<Q(B)else B)<Q(a):return J
		return L
	A1=[]
	for E in C(101,1800,2):
		if not MW(E):continue
		for f in C(E):
			if _2(M._f,f,E)==0:
				C7=-((M._g+1)%E*_2(M._l,f,E)+2)%E
				if C7==0:continue
				C8=X(C7,-1,E)
				if X(C8,(E-1)//2,E)==1:
					for B0 in C(1,(E+1)//2):
						if B0*B0%E==C8:A1.append((E,f,B0));break
		if A(A1)>=24:break
	DC=36*C6;DD=P(H(11e1/(Ct[0][0]/Cs[0][0])*C6));V=[]
	for DE in C(-2,3):
		for DF in C(-2,3):
			for DG in C(-2,3):
				for DH in C(-2,3):
					for DI in C(-2,3):
						for AU in C(-2,3):
							O=[AU,DI,DH,DG,DF,DE]
							if W(O)and(B1:=A_(C5,O))<=DC and DB(O):V.append((B1,O))
	V.sort(key=lambda x:x[0]);V=V[:80];v,AC=[],[]
	for DJ in C(1,3):
		for DK in C(-2,3):
			for DL in C(-2,3):
				for DM in C(-2,3):
					for DN in C(-2,3):
						AD=[(A,B2,B1)for A in C(-6,7)if(B1:=A_(C5,(B2:=[A,DN,DM,DL,DK,DJ])))<=DD]
						if AD:
							v.append((A(AD),[A[1]for A in AD],[A[2]for A in AD]))
							for(i,B2,DO)in AD:AC.append((B2,DO,A(AC)))
						if A(v)>=50:break
					if A(v)>=50:break
				if A(v)>=50:break
			if A(v)>=50:break
		if A(v)>=50:break
	w={(B,D):0 for B in C(A(V))for D in C(A(AC))};B3=0
	for(E,f,AE)in A1:
		DP=[_u(A,f,E)for(B,A)in V];DQ=[_u(A,f,E)for(A,B,B)in AC];B4={}
		for(N,DR)in g(DP):B4.setdefault(DR,[]).append(N)
		for(AV,DS)in g(DQ):
			AF=AE*DS%E;DT=(E-AF)%E
			for N in B4.get(AF,()):w[N,AV]+=1;B3+=1
			for N in B4.get(DT,()):w[N,AV]+=1;B3+=1
	Z=4;C9={A:0 for A in w};CA={Q(A):B for(A,C,B)in AC};CB=[A for(A,B)in V];DU=A(t(CB))<A(CB);DV=CC=CD=0;B5=S;B6=L
	for(E,f,AE)in A1:
		B7=X(AE,-1,E);x=(E+Z-1)//Z;b=A(V);AW=[0]*x;CE=[0]*b;CF=[0]*b
		for(N,(i,O))in g(V):d=_u(O,f,E)*B7%E;I=d//Z;AW[I]+=1;CE[N]=I;CF[N]=N<<8|d&Z-1
		AX=[0]*(x+1);B8=[0]*x;AY=0;AZ=BW((x+15)//8+1);CG=0
		for I in C(x):
			AX[I]=AY;B8[I]=AY
			if AW[I]:AZ[I>>3]|=1<<(I&7);CG+=1
			AY+=AW[I];AW[I]=0
		if CG>R(x,b):B6=J
		AX[x]=AY;CH=[0]*b
		if B5 is S:B5=bytes(AZ)
		for N in C(b):I=CE[N];CI=B8[I];CH[CI]=CF[N];B8[I]=CI+1
		for(AG,AI,i)in v:
			A2=_u(AI[0],f,E)
			for B9 in(1,-1):
				BA=A2 if B9==1 else-(A2+AG-1)%E;BB=(A2+AG-1)%E if B9==1 else-A2%E;DW=[(BA//Z,BB//Z)]if BA<=BB else[(BA//Z,x-1),(0,BB//Z)]
				for(Aa,DX)in DW:
					AJ=DX-Aa+1;DV+=AJ;assert AJ<=8,f"1-byte occ_bm overflow: n_span={AJ} > 8";CJ=Aa>>3;DY=Aa&7;DZ=AZ[CJ]|AZ[CJ+1]<<8;CK=DZ>>DY&(1<<AJ)-1
					if CK==0:continue
					for A0 in C(AJ):
						if CK>>A0&1:
							CC+=1;CD+=1;I=Aa+A0
							for Da in C(AX[I],AX[I+1]):
								CL=CH[Da];d=I*Z|CL&Z-1;N=CL>>8;p=(d-A2)%E if B9==1 else(-d-A2)%E
								if p<AG:C9[N,CA[Q(AI[p])]]+=1
	Db=D(1 for A in w if C9[A]!=w[A]);CM=CN=CO=0;AK=(1<<64)-1;z=835
	for T in((1<<44)+7,(1<<55)-55):
		for q in(0,1,255,256,T-1,T-z,T-z+5,T-100):
			for AL in(1,-1):
				BC=q if AL==1 else-(q+z-1)%T;A3=(q+z-1)%T if AL==1 else-q%T;Dc=AH(C(BC>>8,(A3>>8)+1))if BC<=A3 else AH(C(BC>>8,T+255>>8))+AH(C(0,(A3>>8)+1))
				for BD in Dc:
					AM=BD<<8;CP=((AM-q if BD>=q>>8 else T-q+AM)if AL==1 else A3-AM if BD<=A3>>8 else A3+T-AM)&AK
					for BE in(0,1,7,127,128,254,255):
						BF=AM+BE
						if BF>=T:continue
						BG=(BF-q)%T if AL==1 else(-BF-q)%T;CQ=BE+CP&AK if AL==1 else CP-BE&AK
						if(CQ<z)!=(BG<z)or BG<z and CQ!=BG:CM+=1
		BH=[Q1(T)for A in C(6)];Dd=[A&268435455 for A in BH];De=[A>>28 for A in BH];Df=(1<<64)%T
		for i in C(32):
			O=[Q1(0,8192)for A in C(6)];CR=D(O[A]*Dd[A]for A in C(6));BI=D(O[A]*De[A]for A in C(6));CS=BI>>36;Dg=(BI<<28)+CR&AK;Dh=(BI<<28&AK)+CR>>64;CS+=Dh;Ay=(Dg+CS*Df)%T
			if Ay!=D(O[A]*BH[A]for A in C(6))%T:CO+=1
	CT=[];CU={}
	for(N,(Di,O))in g(V):CU.setdefault(Q(O[1:]),[]).append((O[0],N,O))
	for Ab in CU.values():Ab.sort();CT.append(Ab)
	r,A8,Dj=A1[0];BJ=X(Dj,-1,r);Dk=_u([1,0,0,0,0,0],A8,r)*BJ%r;h=(r+Z-1)//Z;b=A(V);CV=[0]*h;CW=[0]*b;CX=[0]*b
	for(N,(Di,O))in g(V):d=_u(O,A8,r)*BJ%r;I=d//Z;CV[I]+=1;CW[N]=I;CX[N]=N<<8|d&Z-1
	AN=[0]*(h+1);BK=[0]*h;e=0
	for I in C(h):AN[I]=e;BK[I]=e;e+=CV[I]
	AN[h]=e;CY=[0]*b
	for N in C(b):I=CW[N];CY[BK[I]]=CX[N];BK[I]+=1
	Ac=[0]*h;CZ=[0]*b;Ca=[0]*b;BL=0
	for Ab in CT:
		BM=S;Ad=0
		for(AU,N,O)in Ab:Ad=(Ad+Dk)%r if BM is not S and AU==BM+1 else _u(O,A8,r)*BJ%r;BM=AU;I=Ad//Z;Ac[I]+=1;CZ[BL]=I;Ca[BL]=N<<8|Ad&Z-1;BL+=1
	AO=[0]*(h+1);BN=[0]*h;e=0;Cb=BW((h+15)//8+1)
	for I in C(h):
		AO[I]=e;BN[I]=e
		if Ac[I]:Cb[I>>3]|=1<<(I&7)
		e+=Ac[I];Ac[I]=0
	AO[h]=e;Cc=[0]*b
	for AB in C(b):I=CZ[AB];Cc[BN[I]]=Ca[AB];BN[I]+=1
	BO=bytes(Cb)==B5;BP=AO==AN and j(l(Cc[AO[A]:AO[A+1]])==l(CY[AN[A]:AN[A+1]])for A in C(h))and BO
	if not BP:CN=1
	Cd={A:0 for A in w}
	for(E,f,AE)in A1:
		B7=X(AE,-1,E);Ce=[0]*E;Cf=[0]*A(V)
		for(N,(i,O))in g(V):d=_u(O,f,E)*B7%E;Ce[d]+=1;Cf[N]=d
		Ae=[0]*(E+1);BQ=[0]*E;e=0
		for BR in C(E):Ae[BR]=e;BQ[BR]=e;e+=Ce[BR]
		Ae[E]=e;Cg=[0]*A(V)
		for N in C(A(V)):d=Cf[N];Cg[BQ[d]]=N;BQ[d]+=1
		for(AG,AI,i)in v:
			for p in C(AG):
				AF=_u(AI[p],f,E);AV=CA[Q(AI[p])]
				for Ch in(AF,-AF%E):
					for Dl in C(Ae[Ch],Ae[Ch+1]):Cd[Cg[Dl],AV]+=1
	Dm=D(1 for A in w if Cd[A]!=w[A]);Ci=0;Af=floor(468/14);Ag=[(0,Af+1),(883.,960+Af+1),(1767.,1920+Af+1)];Dn=j(Ag[A][1]<Ag[A+1][0]for A in C(A(Ag)-1))
	for Do in(0,1,2):
		for i in C(50):
			BS=D(a.uniform(55.25,6e1)for A in C(Do))
			if BS>14e1:continue
			Cj=a.uniform(K,B(.5,R(11e1,168.-BS)));Ck=468.-BS-Cj;Cl=Q0(8,R(Af,P(Ck/14.)));Dp=[Ck/Cl]*Cl;Dq=D(floor(16.*A)for A in Dp);Cm=floor(7488.)-Dq-floor(16.*Cj)
			if Cm<=2240:
				if not W(A<=Cm<=B for(A,B)in Ag):Ci+=1
	Cn=0
	for i in C(1000):
		Co=Q0(6400,8000);Cp=Co-2720;Dr=32768-Cp;Cq=Q0(0,Cp+200);Ds=Cq+48+Dr&32768!=0;Dt=Co-48-Cq<=2720
		if Ds!=Dt:Cn+=1
	A4=P(2.**45.352);BT=[(A,B)for A in(0,400,795)for B in(0,1,(1<<32)-1,1<<32,(1<<32)+1,(1<<44)+12345,A4-1)];BU=[A*A4+B for(A,B)in BT];Du=A(t(BU))==A(BT)and j(0<=A<1<<56 for A in BU)and j((A//A4,A%A4)==(B,C)for(A,(B,C))in c(BU,BT))and 0*A4+0!=0*A4+(1<<32);return Y(ok=Db==0 and B6 and CM==0 and CN==0 and BO and CO==0 and BP and Dm==0 and DU and Ah==0 and Aq==0 and Dn and Ci==0 and Cn==0 and Du and Ai<=1e-12 and B3>=1400,zero_float_geom=L,det_occ_bound_ok=B6,flat_array_zero_dict_build=L,flat_sbu7_exact_ok=BO,zero_sort_exact_ok=BP,exact_slot_cutoff_M_t=L,qa_stored_in_record=J,p14_zero_gcd_gm_ok=Aq==0 and Ar<=M.Kt and A(Bu)*66+A(Am)*4+30+1600<=M.Kt,sb_occ_skip_pct=H(1e2*(G-CD/B(1,CC)),2))
def JN():
	AC=M.load_data();AD=AC[AR];A0=M.It();AF=[[o(A,B)for(A,B)in A]for A in AD[AQ]];BE=[o(A,B)for(A,B)in AD['EMB_W']];n={A:[D(B[A]*AF[E][1]**A for A in C(6))for E in C(3)]for(A,B)in M._y.items()};AG,Br=6.*log2(M._g),6.*log2(M._q);Ag=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];AH=Np
	def Z(a,b):
		A=[0]*11
		for D in C(6):
			if a[D]:
				for B in C(6):A[D+B]+=a[D]*b[B]
		for E in C(10,5,-1):
			F=A[E]
			if F:
				A[E]=0
				for B in C(6):A[E-6+B]-=F*M._f[B]
		return A[:6]
	def Ah(g,f):
		B=f;D,A=[],g[:]
		for e in C(6):
			D.append(A)
			if e<5:
				a=[0]+A[:5];b=A[5]
				if b:
					for c in C(6):a[c]-=b*M._f[c]
				A=a
		d=F(AH([[D[B][A]for B in C(6)]for A in C(6)]));assert d%B**6==0;return d//B**6
	def BF(a,b):
		G=[D(a[A]*M._w[A][B]for A in C(6))for B in C(6)];H=[D(b[A]*M._w[A][B]for A in C(6))for B in C(6)];A,B=Z(G,G),Z(H,H);L=Z(M._l,A);N=Ah([(M._g+1)*L[C]+2*A[C]+B[C]for C in C(6)],9);E=[[1,0,0,0,0,0],A];F=[[1,0,0,0,0,0],B]
		for Q in C(3):E.append(Z(E[-1],A));F.append(Z(F[-1],B))
		I=[0]*6
		for(J,O)in M._y.items():
			P=Z(Z(O,E[J//2]),F[4-J//2])
			for K in C(6):I[K]+=P[K]
		return Ah(I,3**8),N
	def Ai(b,a):A=X(3,-1,a);return[D(b[A]*M._w[A][B]for A in C(6))*A%a for B in C(6)]
	Aj=Q(Q(A.real for A in A)for A in AF);Ak=Q(Q(A.imag for A in A)for A in AF);e=k.sumprod
	def AI(a,b,need_f=L):
		N=O=K;U=B(B(F(A)for A in a),B(F(A)for A in b),1);L=B(0,U.bit_length()-40);P=h(1<<L);Q=[A/P for A in a];R=[A/P for A in b]
		for A in C(3):
			S=o(e(Aj[A],Q),e(Ak[A],Q));T=o(e(Aj[A],R),e(Ak[A],R));D,E=S*S,T*T;G=((M._g+1)*BE[A]+2.)*D+E;O+=log2(G.real*G.real+G.imag*G.imag)+4.*L
			if need_f:H,I=D*D,E*E;J=n[8][A]*H*H+n[6][A]*H*D*E+n[4][A]*H*I+n[2][A]*D*I*E+n[0][A]*I*I;N+=log2(J.real*J.real+J.imag*J.imag)+16.*L
		return N,O
	BG=log2(AC[Ae]['cells']['4']);f=[k.factorial(A)for A in C(13)];AJ=[]
	for p in C(2):
		for q in C(2):
			for r in C(5):
				Al=16-16*p-9*q-4*r
				if Al<0:continue
				for AK in C(R(Al,12-p-q-r)+1):
					AL=AK+r+q+p
					if AL==0:continue
					AM=f[12]//(f[12-AL]*f[AK]*f[r]*f[q]*f[p])*(1<<AL);AJ.append((AM,(AK,r,q,p)))
	Am,A1=[],0
	for(AM,_)in AJ:A1+=AM;Am.append(A1)
	BH=A1//2==AC[Ae]['cells']['4']
	def BI(e):A=e;d=B4.bisect_left(Am,A.randrange(A1)+1);B,a,b,c=AJ[d][1];F=[1]*B+[2]*a+[3]*b+[4]*c+[0]*(12-B-a-b-c);A.shuffle(F);return[B*(1 if A.getrandbits(1)else-1)if B else 0 for B in F]
	An=M._a(AD)[0];BJ=random.Random(42);Ao=random.Random(20261121);A2=Ap=L;A3=K;AN=0;s=0;BK,BL,Aq,AO,a,b=[],[],[],[],[],[]
	for d in A0[AE]:
		g,I,AP,Ar=d[0],M.MO(d[1]),M.MO(d[2]),M.MO(d[3]);AS=I.bit_length();BK.append(AS);BL.append(g);BM=X(3,-1,I);AT=[1]
		for _ in C(5):AT.append(AT[-1]*AP%I)
		As=[D(M._w[B][A]*AT[A]for A in C(6))*BM%I for B in C(6)];U=As+[-Ar*A%I for A in As];At=X(U[0],-1,I);AU=[[I if A==0 else 0 for A in C(12)]]+[[-U[A]*At%I-(I if-U[A]*At%I>I//2 else 0)if B==0 else 1 if B==A else 0 for B in C(12)]for A in C(1,12)];DESC._d(AU,An,1,1,J,11,40,(9,10));N=[[AU[B][A]for B in C(12)]for A in C(12)]
		if F(AH(N))!=I:A2=J
		for V in C(12):
			i=[N[A][V]for A in C(6)];A4=[N[6+A][V]for A in C(6)]
			if(_u(i,AP,I)-Ar*_u(A4,AP,I))%I!=0:A2=J
		A5=[N[A][0]+N[A][1]for A in C(12)];Au,Av=BF(A5[:6],A5[6:])
		if Au%I!=0 if g=='f'else Av%I!=0:Ap=J
		BN,BO=AI(A5[:6],A5[6:],L);A3=B(A3,F(log2(Au)-BN),F(log2(Av)-BO));A6=(log2(I)+BG)/12.;A7=AS if g=='f'else K;A8=AS if g=='g'else K;BP=D(A*M.rho((48.*A6+B-A7)/59.)*M.rho((12.*A6+AG+C-A8)/59.)for(A,B,C)in DESC.Mr);AV=[];Aw=[]
		for _ in C(60):
			t=BI(BJ);S=[e(N[A],t)for A in C(12)];O=B(F(A).bit_length()for A in S);s=B(s,O)
			if O>=48:AN+=1
			U,u=AI(S[:6],S[6:],L);Aw.append((U,u));a.append(U-48.*A6);b.append(u-12.*A6-AG);AV.append(M.Ki((U-A7)/59.)*M.Ki((u-A8)/59.))
		DESC.KN[g,I]=Aw;DESC.Mj[g,I]=AU;Aq.append(H(D(AV)/A(AV)/B(BP,1e-300),2))
		for Ax in(16,64,128):
			BQ=log2(.5*(pi**6/72e1)*Ax**12);Ay=(log2(I)+BQ)/12.;BR=D(A*M.Ki((48.*Ay+B-A7)/59.)*M.Ki((12.*Ay+AG+C-A8)/59.)for(A,B,C)in DESC.Mr);AW=[]
			for _ in C(32):
				Az=[Ao.gauss(K,G)for A in C(12)];BS=sqrt(D(A*A for A in Az));BT=Ax*Ao.random()**(G/12.);t=[P(H(A*BT/BS))for A in Az]
				if not W(t):t[0]=1
				S=[e(N[A],t)for A in C(12)];O=B(F(A).bit_length()for A in S);s=B(s,O)
				if O>=48:AN+=1
				U,u=AI(S[:6],S[6:],L);AW.append(M.Ki((U-A7)/59.)*M.Ki((u-A8)/59.))
			AO.append(D(AW)/A(AW)/B(BR,1e-300))
	a.sort();b.sort()
	def A9(c,b):a=c;return H(a[R(A(a)-1,B(0,ceil(b*A(a))-1))],2)
	BU=j(a[R(A(a)-1,floor(B/6.*A(a)))]>=DESC.MJ[B][0]and b[R(A(b)-1,floor(B/6.*A(b)))]>=DESC.MJ[B][1]for B in C(6));BV=[A9(a,(A+1)/6.)for A in C(6)];BW=[A9(b,(A+1)/6.)for A in C(6)];BX=j(BV[A]<=DESC.Mr[A][1]and BW[A]<=DESC.Mr[A][2]for A in C(6));A_=.1,.25,.5,.75,.9,G;l=B0=L;AX=0;AY=0;T=[0,0];E=M._q;BY=X(3,-1,E);BZ=[-A%E for A in M.Jg];B1=M.LG(BZ,E)
	def Ba(d,e):A=e;B=d;a=[(A+B)%E for(A,B)in c(M._R(B[0],A[0],E),M._R(M._R(B[1],A[1],E),B1,E))];b=[(A+B)%E for(A,B)in c(M._R(B[0],A[1],E),M._R(B[1],A[0],E))];return a,b
	def B2(a):
		D,F,G,H,I,J=a;R=D*D;P=2*D*F;Q=2*D*G+F*F;O=2*(D*H+F*G);M=2*(D*I+F*H)+G*G;N=2*(D*J+F*I+G*H);A=2*(F*J+G*I)+H*H;B=2*(G*J+H*I);C=2*H*J+I*I;K=2*I*J;L=J*J
		if L:K+=2*L;C-=L;B-=2*L;N+=4*L;M-=3*L
		if K:C+=2*K;B-=K;A-=2*K;M+=4*K;O-=3*K
		if C:B+=2*C;A-=C;N-=2*C;O+=4*C;Q-=3*C
		if B:A+=2*B;N-=B;M-=2*B;Q+=4*B;P-=3*B
		if A:N+=2*A;M-=A;O-=2*A;P+=4*A;R-=3*A
		return[R%E,P%E,Q%E,O%E,M%E,N%E]
	def Bb(b):A=b;B=[(A+B)%E for(A,B)in c(B2(A[0]),M._R(B2(A[1]),B1,E))];a=[2*A%E for A in M._R(A[0],A[1],E)];return B,a
	def Bc(d,c):
		a=[1,0,0,0,0,0],[0]*6
		for b in bin(c)[2:]:
			a=Bb(a)
			if b=='1':a=Ba(a,d)
		return a
	for d in A0[Af]:
		AA=[M.MO(A)for A in d[0].split()];Be=Bc(([1,0,0,0,0,0],[A%E for A in AA]),M._U)
		if Be[1]!=[0]*6 or not W(AA):B0=J
		AU=[]
		for V in C(6):ej=[1 if A==V else 0 for A in C(6)];Bg=M._R(AA,Ai(ej,E),E);bk=[D(Ag[B6][A]*Bg[A]for A in C(6))%E for B6 in C(6)];AU.append(ej+[A-E if A>E//2 else A for A in bk])
		AU+=[[0]*6+[E if A==V else 0 for A in C(6)]for V in C(6)];DESC._d(AU,An,0xa8ccdee3ccdbd36d,1,J,11,40,(9,10),pre_lll=L);N=[[AU[B][A]for B in C(12)]for A in C(12)]
		if F(AH(N))!=E**6:l=J
		if not DESC.Jj([[N[B][A]for B in C(12)]for A in C(12)],An,0xa8ccdee3ccdbd36d,1):l=J
		for V in C(12):
			i=[N[A][V]for A in C(6)];A4=[N[6+A][V]for A in C(6)]
			if M._R(AA,Ai(i,E),E)!=Ai(A4,E):l=J
			v=B(F(A).bit_length()for A in i);O=B(F(A).bit_length()for A in A4);T[0]=B(T[0],v);T[1]=B(T[1],O)
			if v>=128 or O>=160:AY+=1
		Aa=[[N[B][A]for B in C(12)]for A in C(12)]
		for S in[Aa[A]+[]for A in C(12)]+[[A+D*B for(A,B)in c(Aa[A],Aa[B])]for A in C(12)for B in C(A+1,12)for D in(1,-1)]:
			v=B(F(A).bit_length()for A in S[:6]);O=B(F(A).bit_length()for A in S[6:]);T[0]=B(T[0],v);T[1]=B(T[1],O)
			if v>=128 or O>=160:AY+=1
		AX+=1
	from fractions import Fraction as w;B8=[[w(A,3)for A in A]for A in M._w]
	def Bh(a,b):
		A=[w(0)]*11
		for E in C(6):
			for B in C(6):A[E+B]+=a[E]*b[B]
		for D in C(10,5,-1):
			F=A[D]
			if F:
				for B in C(6):A[D-6+B]-=F*M._f[B]
				A[D]=w(0)
		return A[:6]
	def Ab(p):return[P(D(Ag[B][A]*(3*p[A])for A in C(6)))//3 for B in C(6)]
	AB=[[Ab(Bh(B8[A],B8[B]))for B in C(6)]for A in C(6)];Ac=B(D(F(AB[B][D][A])for B in C(6)for D in C(6))for A in C(6));m=sqrt(B(D(D(F(AB[C][A][B])for C in C(6))**2 for B in C(6))for A in C(6)));Bi=Ab([w(A)for A in M._l]);Bj={A:Ab([w(A)for A in M._y[A]])for A in(0,2,4,6,8)};Bk=D(B(D(F(D(Bj[E][A]*AB[A][G][B]for A in C(6)))for G in C(6))for B in C(6))for E in(0,2,4,6,8));B9=B(D(F(D(Bi[A]*AB[A][E][B]for A in C(6)))for E in C(6))for B in C(6));BA=log2(Bk)+7.*log2(Ac)+384.;BB=log2((M._g+1)*B9+3.)+log2(Ac)+96.;BC=log2(((M._g+1)*B9+2.)*2.**256+2.**320)+log2(Ac);Bl=H(6.*(log2(m)+BA),2);Bm=H(6.*(log2(m)+BB),2);Bn=H(6.*(log2(m)+BC),2)
	def Ad(rb):return D((5-A)**2*(24*ceil((A+1)*rb/64.)**2+16*ceil((A+1)*rb/64.)*(ceil(A*rb/64.)if A else 1)+60*ceil((A+1)*rb/64.))for A in C(5))
	x=ceil(Bl/64.);y=ceil(Bm/64.);z=ceil(Bn/64.);Bo=B(Ad(log2(m)+BA)+Ad(log2(m)+BB)+450000,Ad(log2(m)+BC)+150000);Bp=B(4*(x+y)+4170*(x+y)+18990+41*x*(6*x+10)+41*y*(6*y+10),4*z+4170*z+9495+41*z*(6*z+10));BD=AN==0 and AY==0 and s<48 and T[0]<128 and T[1]<160 and x<=40 and y<=16 and z<=32 and Bo<DESC.Of and Bp<DESC.IL;Bq=BH and Ap and A3<1e-08 and j(A>=G for A in Aq)and BU and BX and R(AO)>=G and AX==24 and A(A0[AE])==24 and A(A0[Af])==24;return Y(ok=A2 and l and B0 and Bq and BD,prenorm_gate_uniform_ok=BD,all_24_sq_reduced_live_by_bareiss_910=A2,all_24_boot_bareiss_910_certified=l,boot_candidates_gated=144*AX,exact_int_vs_fp_max_err_bits=H(A3,12),hi_radius_R16_128_min_paired_ratio=H(R(AO),2),cf_quantiles_p10_25_50_75_90_max=[A9(a,A)for A in A_],cg_quantiles_p10_25_50_75_90_max=[A9(b,A)for A in A_])
def d(log2U,f=64.,e=64.,h=373.92,i=462.41,d=.105,a=.8):
	A=a;J=d*2.**log2U;E=R(A*R(f,e),B(8.,log2(J/25.)+log2(3.)));F=K
	for(L,N)in((h/f,f),(i/e,e)):
		D=E/N
		if D>=A:continue
		G=(A-D)/2e2
		for O in C(200):I=D+G*(O+.5);F+=M.Kh(L,I)*G/I
	return H(E,4),H(F,6)
def _S(log2U=13,seed=20261120,W_target=19,check_kernel=J,export_hx=J,texc_abs=S,a0=S,exc_override=S):
	Q0=z.heappush;Q2=B4.bisect_left;BW=exc_override;BX=texc_abs;BY=export_hx;Cc=W_target;AI=check_kernel;AV=random.Random(seed);BZ=k.log(2.);u,v,Cd,Ce,Ba=64.,64.,373.92,462.41,.105 if BW is S else BW;B2=(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1);Bb={(1,0):(1,0),(0,1):(1,-1),(-1,1):(0,-1),(-1,0):(-1,0),(0,-1):(-1,1),(1,-1):(0,1)};Q1=AV.random
	def Al(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]
	def Z(a,b):
		if a>=0 and b>=0 or a<=0 and b<=0:return a,b,0
		if F(a)<=F(b):return 0,a+b,-a
		return a+b,0,b
	Bc={(A,B):(Z(A,B)[0]!=0)+(Z(A,B)[1]!=0)+(Z(A,B)[2]!=0)for A in C(-6,7)for B in C(-6,7)};Cf={(A,B):F(Z(A,B)[0])+F(Z(A,B)[1])+F(Z(A,B)[2])for A in C(-6,7)for B in C(-6,7)};Cg={(A,D):B(F(Z(A,D)[0]),F(Z(A,D)[1]),F(Z(A,D)[2]))for A in C(-6,7)for D in C(-6,7)}
	def w(v):A=Bc.get(v);return A if A is not S else(Z(v[0],v[1])[0]!=0)+(Z(v[0],v[1])[1]!=0)+(Z(v[0],v[1])[2]!=0)
	def Bd(v):A=Cf.get(v);return A if A is not S else F(Z(v[0],v[1])[0])+F(Z(v[0],v[1])[1])+F(Z(v[0],v[1])[2])
	def Ch(v):A=Cg.get(v);return A if A is not S else B(F(Z(v[0],v[1])[0]),F(Z(v[0],v[1])[1]),F(Z(v[0],v[1])[2]))
	def Am(v):return v in Bb
	B5,B6=Cd/u,Ce/v;Be=2.**u/(u*BZ);Ci=2.**v/(v*BZ);Bf=Be+Ci;Cj=Be/Bf;q=1<<log2U;Bg=P(H(q*Cj));Ck=q-Bg;i=P(H(Ba*q));AW=.8;B7=R(AW*R(u,v),B(8.,log2(i/25.)+log2(3.)));B8=M._j(P(floor(2.**B7)));Cl=(A(B8)+5)//6;AJ=q+2*Cl;An=400;AX=[AW+(G-AW)*(A+.5)/An for A in C(An)];AK,AL=[],[];B9=BA=K
	for b in AX:B9+=2.**(u*(b-G))/b;BA+=2.**(v*(b-G))/b;AK.append(B9);AL.append(BA)
	AK=[A/B9 for A in AK];AL=[A/BA for A in AL];Cm=[M.Kh(B5,A)for A in AX];Cn=[M.Kh(B6,A)for A in AX];A7=[K]*AJ;Ao=[K]*AJ;r=0;Bh=(G-AW)/An;AM=Q2;Ap=Q1;Aq=An-1;Co=[AM(AK,A/512.)for A in C(512)];Cp=[AM(AK,(A+1)/512.)for A in C(512)];Cq=[AM(AL,A/512.)for A in C(512)];Cr=[AM(AL,(A+1)/512.)for A in C(512)];Bi=Ba*Bf/i
	for _ in C(Bg):A0=Ap();m=P(A0*512.);n=AM(AK,A0,Co[m],Cp[m]);n=Aq if n>Aq else n;b=AX[n]+(Ap()-.5)*Bh;o=Bi*Cm[n]/2.**(u*b);A7[r]=G if o>G else o;Ao[r]=u*b;r+=1
	for _ in C(Ck):A0=Ap();m=P(A0*512.);n=AM(AL,A0,Cq[m],Cr[m]);n=Aq if n>Aq else n;b=AX[n]+(Ap()-.5)*Bh;o=Bi*Cn[n]/2.**(v*b);A7[r]=G if o>G else o;Ao[r]=v*b;r+=1
	Bj=[]
	for(BB,Ar)in((B5,u),(B6,v)):
		for Q in C(0,A(B8),6):AN=B8[Q];T=R(G,6.*M.Kh(BB,log2(AN)/Ar)/AN);A7[r]=T;Ao[r]=log2(AN);Bj.append((r,T,AN));r+=1
	AO=Bk=K
	for(BB,Ar)in((B5,u),(B6,v)):
		Bl=B7/Ar;Bm=(AW-Bl)/2e2
		for Q in C(200):
			b=Bl+Bm*(Q+.5);Bn=M.Kh(BB,b)*Bm/b;AO+=Bn
			if Ar*b<=28.:Bk+=Bn
	Cs=[A for A in C(q)if A7[A]>=.2];BC=[A for A in C(q)if A7[A]<.2];As=[];AP=K
	for Q in BC:AP+=A7[Q];As.append(AP)
	def Bo(lam):
		A=lam
		if A<3e1:
			E=exp(-A);C=G;D=0
			while L:
				C*=Q1()
				if C<=E:return D
				D+=1
		return B(0,P(H(A+sqrt(A)*AV.gauss(K,G))))
	c=1000000009;Bp=A6(A for B in C(2,50)for A in[X(B,(c-1)//6,c)]if(A*A-A+1)%c==0)
	def A8(v):return(v[0]+v[1]*Bp)%c
	A9=AV.getrandbits
	if AI:
		Ct=c-1;A1=[];Cu=A1.append
		for _ in C(AJ):
			BD=A9(30)
			while BD>=Ct:BD=A9(30)
			Cu(1+BD)
	else:A1=S
	I=[];O=[t()for A in C(AJ)];At=Q1;Cv=Cb.partial(M.Ia,A9);BE=Q2;Bq=A(BC)-1;Cw=k.log;Cx=[(A,A7[A])for A in Cs];Br=[{}for A in C(i)]
	def Cy(d,a,b):
		if a in d:
			c=d[a];e=c[0]+b[0],c[1]+b[1]
			if e==(0,0):del d[a]
			else:d[a]=e
		else:d[a]=b
	for(E,T,AN)in Bj:
		if T<=K:continue
		Cz=G/AN;Bs=G/k.log1p(-T)if T<.999999 else K;N=-1
		while L:
			N=N+1 if Bs==K else N+1+P(Cw(At()or 1e-300)*Bs)
			if N>=i:break
			U=1
			while At()<Cz:U+=1
			Bt=B2[Cv(6)];Cy(Br[N],E,(U*Bt[0],U*Bt[1]))
	C_=Bc.get;D0=[BE(As,A*AP/4096.)for A in C(4096)];D1=[BE(As,(A+1)*AP/4096.)for A in C(4096)];D2=I.append
	for N in C(i):
		f=Br[N]
		for(E,D3)in Cx:
			if At()<D3:
				AA=A9(3)
				while AA>=6:AA=A9(3)
				AB=B2[AA]
				if E in f:
					AY=f[E];m=AY[0]+AB[0],AY[1]+AB[1]
					if m==(0,0):del f[E]
					else:f[E]=m
				else:f[E]=AB
		for _ in C(Bo(AP)):
			A0=At();Bu=P(A0*4096.);Bv=BE(As,A0*AP,D0[Bu],D1[Bu]);AA=A9(3)
			while AA>=6:AA=A9(3)
			AZ=BC[Bq if Bv>Bq else Bv];AB=B2[AA]
			if AZ in f:
				AY=f[AZ];m=AY[0]+AB[0],AY[1]+AB[1]
				if m==(0,0):del f[AZ]
				else:f[AZ]=m
			else:f[AZ]=AB
		Bw=0
		for o in f.values():Bx=C_(o);Bw+=Bx if Bx is not S else w(o)
		D4=AO+Bw
		if AI:
			Aa=0
			for(D5,o)in f.items():Aa+=(o[0]+o[1]*Bp)%c*A1[D5]
			Aa=-Aa%c
		else:Aa=0
		D2([f,1,AO,AO,D4,L,Aa])
		for E in f:O[E].add(N)
	g={A for A in C(AJ)if O[A]}
	def BF(p,stack=S,seeds=S):
		d=seeds;e=stack;f=p;C=A;D=O;l=I;N=g;m=N.discard;b=[A for A in N if C(D[A])==1]if d is S else AH(d);n=b.pop;o=b.append
		while b:
			E=n();h=D[E]
			if C(h)!=1:continue
			i=A6(iter(h));a=l[i]
			if not a[5]:continue
			B=a[0]
			if e is not S:
				if W(C(D[A])<2 for A in B if A!=E):continue
				if A8(B[E])==0:continue
				e.append((E,Y(B),a[6]))
			a[5]=J;f-=1
			for c in B:
				j=D[c];j.discard(i);k=C(j)
				if k==1:o(c)
				elif k==0:m(c)
			B.clear()
		return f
	d=BF(i);Au=A(g);D6=t(g);Av=[];D7=0;Ab=B(6 if BY else 2,P(M.HN*q))if BX is S else B(2,P(BX));D8=d-Au
	while d-Au>Ab:
		D7+=1;AQ=AH(C(i))
		def Aw(x):
			while AQ[x]!=x:AQ[x]=AQ[AQ[x]];x=AQ[x]
			return x
		for E in g:
			By=O[E]
			if A(By)==2:
				D9,DA=By;Bz,B_=Aw(D9),Aw(DA)
				if Bz!=B_:AQ[Bz]=B_
		BG={}
		for Q in C(i):
			N=I[Q]
			if N[5]:C0=Aw(Q);BG[C0]=BG.get(C0,K)+N[4]
		C1=l(BG.items(),key=lambda kv:-kv[1]);C2=d-Au-Ab;DB=B(1,R(C2//2+1,B(1,A(C1)//100)));DC={A for(A,B)in C1[:DB]};C3=J
		for Q in C(i):
			N=I[Q]
			if N[5]and Aw(Q)in DC:
				AC=N[0]
				if W(A(O[B])<2 for B in AC):continue
				N[5]=J;d-=1;C3=L;AD=[]
				for a in AC:
					Ac=O[a];Ac.discard(Q);Ad=A(Ac)
					if Ad==1:AD.append(a)
					elif Ad==0:g.discard(a)
				AC.clear()
				if AD:d=BF(d,stack=Av,seeds=AD)
				if d-A(g)<=Ab:break
		if not C3:
			C4=l([(I[B][4],B)for B in C(i)if I[B][5]and j(A(O[B])>=2 for B in I[B][0])],reverse=L)
			if not C4:break
			for(_,Q)in C4[:B(1,C2//2)]:
				N=I[Q]
				if not N[5]:continue
				AC=N[0]
				if W(A(O[B])<2 for B in AC):continue
				N[5]=J;d-=1;AD=[]
				for a in AC:
					Ac=O[a];Ac.discard(Q);Ad=A(Ac)
					if Ad==1:AD.append(a)
					elif Ad==0:g.discard(a)
				AC.clear()
				if AD:d=BF(d,stack=Av,seeds=AD)
				if d-A(g)<=Ab:break
		Au=A(g)
	DD=A(D6-(g|{A for(A,B,B)in Av}));C5=0
	if AI:
		C6={A:A1[A]for A in g}
		for(Ax,C7,DE)in B3(Av):
			BH=A8(C7[Ax]);BI=D(A8(B)*C6[A]for(A,B)in C7.items()if A!=Ax)%c;C8=-(DE+BI)*X(BH,-1,c)%c;C6[Ax]=C8
			if C8!=A1[Ax]:C5+=1
	AR,C9=64,255;A2=D(I[A][4]for A in C(i)if I[A][5])
	def AS(c):
		B=A(O[c])
		if B<=2:return h(B-3)
		C=1e18
		for D in O[c]:
			if Am(I[D][0][c])and I[D][4]<C:C=I[D][4]
		return h(B-2)*C
	A3=[(AS(B),B)for B in C(AJ)if 1<=A(O[B])<=AR];z.heapify(A3);CA=0;Ay=[];DF=t(g)
	while A3 and A2/B(1,d)<Cc:
		DG,E=z.heappop(A3);BJ=A(O[E])
		if BJ==0 or BJ>AR:continue
		CB=AS(E)
		if CB>DG+1e-09:Q0(A3,(CB,E));continue
		if BJ==1:
			Ae=A6(iter(O[E]));Af=I[Ae][0]
			if not Am(Af[E])or W(A(O[B])<2 for B in Af if B!=E):continue
			Ay.append((E,Y(Af),I[Ae][6]));I[Ae][5]=J;d-=1;A2-=I[Ae][4]
			for a in Af:
				O[a].discard(Ae)
				if 1<=A(O[a])<=AR:Q0(A3,(AS(a),a))
			Af.clear();continue
		Ag=-1;CC=1e18
		for e in O[E]:
			if Am(I[e][0][E])and I[e][4]<CC:CC=I[e][4];Ag=e
		if Ag<0:continue
		T=I[Ag];AE=T[0];CD=Bb[AE[E]];CE=[A for A in O[E]if A!=Ag];AT=L;BK=-T[4];Ah={}
		for Q in CE:
			N=I[Q];A4=Al(N[0][E],CD);Ai=w(A4)
			if N[1]+Bd(A4)*T[1]>C9:AT=J;break
			BK+=T[2]if Ai==1 else Ai*T[3];x=N[0]
			for(V,BL)in AE.items():
				p=x.get(V);y=Al(A4,BL);s=(-y[0],-y[1])if p is S else(p[0]-y[0],p[1]-y[1])
				if Ch(s)>C9:AT=J;break
				BK+=w(s)-(0 if p is S else w(p))
				if V!=E:
					if p is S:Ah[V]=Ah.get(V,0)+1
					elif s==(0,0):Ah[V]=Ah.get(V,0)-1
			if not AT:break
		if AT and W(A(O[B])-1+Ah.get(B,0)<=0 for B in AE if B!=E):AT=J
		if not AT:continue
		if A2+BK>M.Oe*B(1,d-1):break
		Ay.append((E,Y(AE),T[6]))
		for Q in CE:
			N=I[Q];x=N[0];A4=Al(x[E],CD);Ai=w(A4);N[1]+=Bd(A4)*T[1];CF=T[2]if Ai==1 else Ai*T[3];N[2]+=CF;N[3]+=T[3];A2+=CF
			if AI:N[6]=(N[6]-A8(A4)*T[6])%c
			for(V,BL)in AE.items():
				p=x.get(V);y=Al(A4,BL)
				if p is S:s=-y[0],-y[1];x[V]=s;O[V].add(Q);A2+=w(s)
				else:
					s=p[0]-y[0],p[1]-y[1];A2+=w(s)-w(p)
					if s==(0,0):
						del x[V];O[V].discard(Q)
						if 1<=A(O[V])<=AR:Q0(A3,(AS(V),V))
					else:x[V]=s
			N[4]=N[2]+D(w(A)for A in x.values())
			for V in x:
				if A(O[V])<=AR:Q0(A3,(AS(V),V))
			CA+=1
		T[5]=J;d-=1;A2-=T[4]
		for a in AE:
			O[a].discard(Ag)
			if 1<=A(O[a])<=AR:Q0(A3,(AS(a),a))
		AE.clear()
	AF=[A for A in C(i)if I[A][5]];Az={B for A in AF for B in I[A][0]};CG=A(DF-(Az|{A for(A,B,B)in Ay}));BM=0
	if AI:
		CH={A:A1[A]for A in Az}
		for(A_,CI,DH)in B3(Ay):
			BH=A8(CI[A_]);BI=D(A8(B)*CH[A]for(A,B)in CI.items()if A!=A_)%c;CJ=-(DH+BI)*X(BH,-1,c)%c;CH[A_]=CJ
			if CJ!=A1[A_]:BM+=1
	B0,DI=M.HZ,M.LI;CK=Bk/B(AO,1e-12);AU=A(AF);BN=0
	if AI:
		for e in AF:
			if(D(A8(B)*A1[A]for(A,B)in I[e][0].items())+I[e][6])%c!=0:BN+=1
	DJ=l([(A(O[B]),B)for B in C(q)if O[B]]);AG={};Aj={};BO={};BP=0
	for(_,E)in DJ:
		CL=BO.get(E,G);DK=l([(I[A][4],A)for A in O[E]if A not in AG and Am(I[A][0][E])])
		for(_,e)in DK:
			Ak=K
			for A5 in I[e][0]:
				if A5!=E and A5 in Aj and Aj[A5]>Ak:Ak=Aj[A5]
			U=Ak+.5*(CL-Ak)
			if Ak<U<CL:
				AG[e]=E;Aj[E]=U;BP+=1
				for A5 in I[e][0]:
					if A5!=E and BO.get(A5,G)>U:BO[A5]=U
				break
	BQ=AU-BP;BR=CM=CN=CO=CP=K
	for e in AF:
		DL=AG.get(e,-1);BS=CQ=BT=0;B1=K
		for(E,CR)in I[e][0].items():
			BU=Ao[E];DM=E==DL
			for b in Z(CR[0],CR[1]):
				U=F(b)
				if U==0:continue
				BR+=G
				if U==1:CM+=G
				CS=(B0*U if U<=3 else M.Hy if U==4 else M.Hp)if M.NS else B0*U if U<=4 else DI;CN+=CS
				if not DM:
					B1+=CS
					if U<=4 and BU<=28.:
						if BU<=14.:BS+=U
						elif BU<=18.25:CQ+=U
						else:BT+=U
		BV=I[e][3];B1+=BV*B0
		if CK>K and BV>K:BT+=Bo(BV*CK)
		CT=BS//4;DN=BS-4*CT;CU=CQ+DN;CV=CU//3;DO=CU-3*CV;DP=(BT+DO)//2;DQ=(3*CT+2*CV+DP)*B0;CO+=B1;CP+=B1-DQ
	DR=CM/B(BR,G);DS=CN/B(BR,G);CW=CP/B(CO,1e-12);CX=A2/B(1,AU);CY=Y(ok=BN==0 and DD==0 and CG==0 and C5==0 and BM==0 and AU>0 and BQ>0 and CA>0 and CX<=M.Oe and CW<M.Kk,s0=D8,log2U=log2U,seed=seed,texc=Ab,ncols=A(Az),surplus=AU-A(Az),nrec=BP,N_sw=AU,N_l=BQ,N_sw_U=H(AU/q,6),N_l_U=H(BQ/q,6),avg_w=H(CX,2),w_mid=H(AO,4),lsmall=H(B7,3),exp_unit=H(DR,5),k5_exp=H(DS,4),tab_r=H(CW,5),kernel_errors=BN,post_merge_cols_lost=CG,merge_backsub_errors=BM)
	if BY:CZ=l([(Aj[AG[A]],AG[A],A)for A in AF if A in AG]);Ca=[B for(A,B,A)in CZ];DT=t(Ca);DU=[A for A in AF if A not in AG];g=l({B for A in AF for B in I[A][0]});DV=[A for A in g if A not in DT];DW=[(A,I[B][0][A],[(B,C)for(B,C)in I[B][0].items()if B!=A])for(C,A,B)in CZ];DX=[[(A,B)for(A,B)in I[A][0].items()]for A in DU];CY['hx_export']=Y(rec_order=Ca,recorded_pivots=DW,live_col_set=DV,live_rows_full=DX)
	return CY
def LN():
	s=2.**M.KG(M.OP['lf'],M.OP['lg']);l=M.Kn*s;w=M.Oe;K=M.Kg();L=64.*l*w+1e1*l*(w*M.MC+K+286.)+286e2*l;N=l*(2.*w*M.MC*M.Kk+K+286.);O=M.Hk*s;u=[A*s*(N+A*s*(2.*K+M.DS))for A in(1e-12,1e-10,.25*M.Hk,.5*M.Hk,.75*M.Hk,M.Hk)];a3=j(u[A]<=u[A+1]for A in C(A(u)-1))and u[-1]<=O*(N+O*(728.+M.DS))+q;r=random.Random(20261204);B=1000000009;a4=A6(A for C in C(2,50)for A in[X(C,(B-1)//6,B)]if(A*A-A+1)%B==0);E,d=20,1020;P=[r.randrange(1,B)for A in C(E)];Q=[r.randrange(1,B)for A in C(5)];m=[[0]*E for A in C(d)];i=[[0]*5 for A in C(d)];a5=X(Q[4],B-2,B);p=r.randrange
	for c in C(d):
		a6=[c,(c+1)%E,(c+2)%E]if c<E else r.sample(C(E),p(2,6))
		for F in t(a6):x,R=p(-3,4),p(-3,4);x=x or(0 if R else 1);m[c][F]=(x+R*a4)%B
		for n in C(4):i[c][n]=p(B)
		i[c][4]=-(D(m[c][A]*P[A]for A in C(E))+D(i[c][A]*Q[A]for A in C(4)))*a5%B
	a7=[p(1,B)for A in C(d)];o=[[0]*E for A in C(E)];y=[[0]*5 for A in C(E)]
	for c in C(d):
		a8=a7[c];T=m[c];U=[(A,T[A])for A in C(E)if T[A]]
		for(F,a9)in U:
			V=a8*a9%B
			for(W,aa)in U:o[F][W]=(o[F][W]+V*aa)%B
			for n in C(5):y[F][n]=(y[F][n]+V*i[c][n])%B
	ab=j(o[A][B]==o[B][A]for A in C(E)for B in C(E));a=[o[A]+[-y[A][C]%B for C in C(5)]for A in C(E)];e=0
	for F in C(E):
		h=A6((A for A in C(e,E)if a[A][F]),S)
		if h is S:continue
		a[e],a[h]=a[h],a[e];z=X(a[e][F],B-2,B);a[e]=[A*z%B for A in a[e]]
		for f in C(E):
			if f!=e and a[f][F]:G=a[f][F];a[f]=[(a[f][A]-G*a[e][A])%B for A in C(E+5)]
		e+=1
	Z=[[a[A][E+B]for B in C(5)]for A in C(E)];ac=[[(D(m[A][B]*Z[B][F]for B in C(E))+i[A][F])%B for F in C(5)]for A in C(d)];g=0;b=[A[:]for A in ac];I=[]
	for F in C(5):
		h=A6((A for A in C(g,d)if b[A][F]),S)
		if h is S:continue
		b[g],b[h]=b[h],b[g];z=X(b[g][F],B-2,B);b[g]=[A*z%B for A in b[g]]
		for f in C(d):
			if f!=g and b[f][F]:G=b[f][F];b[f]=[(b[f][A]-G*b[g][A])%B for A in C(5)]
		I.append(F);g+=1
	J=[A for A in C(5)if A not in I];v=[0]*5
	if A(J)==1:
		v[J[0]]=1
		for(ad,F)in A7(I):v[F]=-b[ad][J[0]]%B
	a0=[D(Z[E][A]*v[A]for A in C(5))%B for E in C(E)];ae=D(1 for A in C(d)if(D(m[A][B]*a0[B]for B in C(E))+D(i[A][B]*v[B]for B in C(5)))%B);a1={a0[A]*X(P[A],B-2,B)%B for A in C(E)};a2=ab and e==E and g==4 and ae==0 and A(a1)==1 and 0 not in a1;af=M.NP==q and M.Kk==q and L<2.**57 and a3 and a2;return Y(ok=af,mode='unconditional_cauchy_binet_gram_operator',N_M_cap_log2=H(k.log2(l),4),gram_setup_ir_log2=H(k.log2(L),4),adv_50x_z6_gram=Y(ok=a2,rows=d,cols=E,surplus_over_c=H((d-E)/E,1),full_rank_ok=e==E))
def KS(seed=901):C='kernel_errors';D='post_merge_cols_lost';import gc;A=_S(log2U=18,seed=seed,W_target=19,check_kernel=L,texc_abs=12);gc.collect();B=_S(log2U=18,seed=seed+6,W_target=19,check_kernel=L,texc_abs=12);gc.collect();return Y(ok=A[r]and B[r]and A[A3]>A[A2]and B[A3]>B[A2]and A[D]==0 and B[D]==0 and A[C]==0 and B[C]==0,mode='unmodified_h3_for_cauchy_binet_gram')
def JP(seed=945):import gc;B=_S(log2U=17,seed=seed,W_target=19,check_kernel=L);gc.collect();D=_S(log2U=18,seed=seed,W_target=19,check_kernel=L);gc.collect();F=D[Z]<B[Z]and D[b]<B[b];G=[17,18,19,20,21,22,23,56.98];E=[d(A)for A in G];H=j(E[A][1]>E[A+1][1]for A in C(A(E)-1))and E[-1][1]<.25;return Y(ok=B[r]and D[r]and F and H and B[N]==B[T]and D[N]==D[T],dim_monotonic_17_to_18=F,w_mid_monotone_to_zero_ok=H,w_mid_prod_per_side_zero=L,w_mid_ladder={str(A):Y(lsmall=B,w_mid=C)for(A,(B,C))in c(G,E)},u17=B,u18=D)
def Jz():
	from fractions import Fraction as a;BG=M.load_data();AZ=BG[AR];V=M.It()['pgf_campaign'];E=V['tower'];T,U,Bg=P(E['u_t']),P(E['p_t']),h(E['wa_lll']);I,Ab,AJ,A3,A5=P(E['lb']),P(E['nA']),P(E['nB']),P(E['b_d2']),P(E['T_surv']);Ac,BH=h(E['p_ecm']),P(E['miss_fb_step']);A6,b,d,Ad=1<<I,1<<Ab,1<<AJ,1<<A5;Ae,Af,BI,BJ=E['qbins_hi_f'],E['qbins_hi_g'],E['qbins_lo_f'],E['qbins_lo_g'];BK,BL,Ag,A7=h(E['alpha_f']),h(E['alpha_g']),M._w,M._l;Ah=[-4-A if B==0 else-A for(B,A)in g(A7)];Bh=[[o(A,B)for(A,B)in A]for A in AZ[AQ]];AK=sqrt(2.);BM=M.Kj([a(A)for A in A7],[a(A)for A in Ah]);BN=M._Q([0,1,0,0,0,0],U,U);Ai=M._Q(BN,U,U);Aj=M._Q(Ai,U,U);BO=M._Q(Aj,U**3,U);BP=BM==[a(6)]+[a(0)]*5 and 1+T*6==U and BO==[0,1,0,0,0,0]and Ai!=[0,1,0,0,0,0]and Aj!=[0,1,0,0,0,0];Ak=[a(A,3)for A in M.Ij];AL=[[a(1)]+[a(0)]*5,Ak]
	for _ in C(4):AL.append(M.Kj(AL[-1],Ak))
	Al=Q(Q(P(3*AL[B][A])for B in C(6))for A in C(6));i=M.Mk;Am=k.sumprod
	def A8(p):B=Q(Am(A,p)for A in Al);E=Q(Am(A,B)for A in Al);C=i(i(p,B,44),E,88);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def An(c,d):a=d;b=i(A7,c,44);return A8((T*b[0]-a[0],T*b[1]-a[1],T*b[2]-a[2],T*b[3]-a[3],T*b[4]-a[4],T*b[5]-a[5]))//729
	def Ao(c,d):a=c;b=i(Ah,d,44);return A8((a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3],a[4]+b[4],a[5]+b[5]))//729
	def A9(a):
		B=a
		while A(B)>1:B=[B[C]*B[C+1]if C+1<A(B)else B[C]for C in C(0,A(B),2)]
		return B[0]if B else 1
	AA=M._j(A6);BQ=[A for A in AA if A>2048];Ap=[B for(A,B)in g(BQ)if A%BH==0];Aq=A9(Ap);BR,Ar,As=A9([A for A in AA if A<=256]),A9([A for A in AA if 256<A<=2048]),A9([A for A in AA if 2048<A<=A6]);BS=Ar*As;AB=M.LE;At=M.MR;t=k.gcd;Au=1<<2*I;Bi=d*d;BT=H(Ac*1000)
	def Av(n):
		for B in(BR,Ar,As):
			while n>1:
				A=t(n,B)
				if A==1:break
				n//=A
			if n==1:return 1
		return n
	def Aw(n):
		D=0
		while L:
			A=t(n,BS)
			if A==1:break
			n//=A
			if A<65536 or AB(A):D+=1
			else:
				B=[A]
				while B:
					C=B.pop()
					if C<65536 or AB(C):D+=1
					else:E=At(C);B.append(E);B.append(C//E)
		return D
	def BU(d,q,f,e):
		b=d<<56^q<<24^f<<8^1371938854
		for c in C(e):
			a=(b^c)+0x9e3779b97f4a7c15&0xffffffffffffffff;a=(a^a>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;a=(a^a>>27)*0x94d049bb133111eb&0xffffffffffffffff
			if(a^a>>31)%1000>=BT:return J
		return L
	def Ax(cof,b_a=b,b_b=d):
		E=b_b;B=cof
		if B==1:return L,[]
		if B<Au:return B<=E,[B]if B<=E else[]
		if B>E*E or AB(B):return J,[]
		F,G=[],[B]
		while G:
			C=G.pop()
			if C==1:continue
			if C<Au or AB(C):
				if C>E:return J,[]
				F.append(C)
				if A(F)>2:return J,[]
				continue
			H=At(C)
			if H==C:return J,[]
			G.append(H);G.append(C//H)
		I=D(1 for A in F if A>b_a);return A(F)-I<=1 and I<=1,F
	BV=M._a(AZ)[0]
	def BW(q,s,rho):
		E=[_u([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];F=X(E[0],-1,q);B=[[0]*12 for A in C(12)];B[0][0]=q
		for A in C(1,6):B[A][A]=1;B[A][0]=-E[A]*F%q
		for A in C(6):B[6+A][6+A]=1;B[6+A][0]=rho*E[A]*F%q
		DESC._d(B,BV,121,25,J);return B,[([D(A[B]*Ag[B][E]for B in C(6))for E in C(6)],[D(A[6+B]*Ag[B][E]for B in C(6))for E in C(6)])for A in B]
	BX=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def AM(l,k,i,j):
		e=l;a=k;b=M.JU([0,1],a,M._f,a)
		if A(b)<2:b+=[0]*(2-A(b))
		b[1]=(b[1]-1)%a
		for d in M._0(M.K6(b,M._f,a),a):
			h,f=_u(i,d,a),_u(j,d,a)
			if f==0:continue
			c=h*X(f,-1,a)%a
			if c==0:continue
			g=_2(A7,d,a)
			if e==0 and(T*g*c*c-1)%a==0 or e==1 and(c*c-4-g)%a==0:return e,a,d,c
	def Ay(Y,q,s,rho,b_a=b,b_b=d,first=J):
		u=first;v=Y;K,U=BW(q,s,rho);y=d=0;k=[A[0]for A in U]+[[-A for A in A[0]]for A in U];J=[A[1]for A in U]+[[-A for A in A[1]]for A in U];L,P=(Ao,An)if v==0 else(An,Ao)
		for(R,a)in g(BX):
			if A(a)==3:o,p,z=a[0][0],a[1][0]+(0 if a[1][1]==1 else 12),a[2][0]+(0 if a[2][1]==1 else 12);c,e,l=k[o],k[p],k[z];f,h,m=J[o],J[p],J[z];N=c[0]+e[0]+l[0],c[1]+e[1]+l[1],c[2]+e[2]+l[2],c[3]+e[3]+l[3],c[4]+e[4]+l[4],c[5]+e[5]+l[5];O=f[0]+h[0]+m[0],f[1]+h[1]+m[1],f[2]+h[2]+m[2],f[3]+h[3]+m[3],f[4]+h[4]+m[4],f[5]+h[5]+m[5]
			elif A(a)==2:o,p=a[0][0],a[1][0]+(0 if a[1][1]==1 else 12);c,e=k[o],k[p];f,h=J[o],J[p];N=c[0]+e[0],c[1]+e[1],c[2]+e[2],c[3]+e[3],c[4]+e[4],c[5]+e[5];O=f[0]+h[0],f[1]+h[1],f[2]+h[2],f[3]+h[3],f[4]+h[4],f[5]+h[5]
			else:N,O=Q(k[a[0][0]]),Q(J[a[0][0]])
			if not W(N)or not W(O):continue
			B=Q(A//3 for A in i(N,N,32));D=Q(A//3 for A in i(O,O,32));r=L(B,D)
			if r<=0:continue
			E=Av(r);F=not u and E<Ad;G,w=Ax(E,b_a,b_b)
			if not F and not G:continue
			n=P(B,D)
			if n%q!=0:continue
			n//=q
			if n<=0:continue
			H=Av(n)
			if F and H<Ad:d+=1
			if G:
				T,x=Ax(H,b_a,b_b)
				if T and t(r,Aq)==1 and t(n,Aq)==1 and BU(v,q,R,A(w)+A(x)+Aw(r)+Aw(n)):
					j=[0]*12
					for(V,X)in a:
						I=K[V]
						for b in C(12):j[b]+=I[b]if X==1 else-I[b]
					if t(A8(N)//729,A8(O)//729)==1 or M._b(j[:6],j[6:]):
						if u:return(j[:6],j[6:],x,w)if v==0 else(j[:6],j[6:],w,x)
						y+=1
		return S if u else(y,d)
	AN=lambda ps,qp,spy,rhp,b_a=b,b_b=d:Ay(ps,qp,spy,rhp,b_a,b_b,L);AC=lambda side,q,s,rho:Ay(side,q,s,rho);Az={}
	def A_(u):
		A=Az.get(u)
		if A is S:A=M.rho(u);Az[u]=A
		return A
	AO=lambda u:G if u<=G else A_(ceil(u*1024.)/1024.);AP=lambda u:G if u<=G else A_(floor(u*1024.)/1024.);B0=P(H(48*(Ab-I)/(AJ-I)));e=(AJ-I)/48.;B1=[k.log1p(e/(I+A*e))if A<B0 else K for A in C(48)];B2=[k.log1p(e/(I+A*e))if A>=B0 else K for A in C(48)];BY=[(0,[G]),(1,B1),(1,B2),(2,DESC.Nz(B1,B2))]
	def B3(m,a):m=ceil(m);return R(G,D(C*AO((m-A*I-B*e+a)/I)for(A,D)in BY for(B,C)in g(D)if C and A*I+B*e+A*e<=m))
	B4=lambda m:G if A5>=m else R(G,B(G,A5/I)*AP((floor(m)-A5)/I));AS=6.*log2(T)
	def AD(e,q):a=log2(q);A=(a+1e1)/12.;F=a if e==1 else K;J=a if e==0 else K;b=D(G/6.*B3(12.*A+Ae[B]-F,BK)*B3(12.*A+AS+Af[B]-J,BL)for B in C(6));f=D(G/6.*B4(12.*A+BI[B]-F)*B4(12.*A+AS+BJ[B]-J)for B in C(6));c=12.*A+Ae[-1]-F;d=12.*A+AS+Af[-1]-J;g=B(K,G-(G-Ac)*((c+d)/8.+4.));O,P=c/I,d/I;T,U=B(AO(O),1e-300),B(AO(P),1e-300);h=D((AP(B(K,O-log2(A)/I))/T+AP(B(K,P-log2(A)/I))/U)/A for A in Ap);return H(699.947008*b*g*B(K,G-h),2),H(1024.*R(G,f+b),2)
	N=L;m=[];Z=L
	for((u,B5,AE,B6,AT),(AF,AG))in c(V['live_d2_chains'][:2],V['live_d2_expected'][:2]):
		O=AN(*u,b,d)
		if O is S or AE not in(O[2]if B5==0 else O[3])or not A3<AE<=b<u[1]:N=Z=J;continue
		f=AM(B5,AE,O[0],O[1])
		if f is S:N=Z=J;continue
		B7,B8=AC(*f);B9,BA=AD(f[0],f[1])
		if B7!=AF[3]or B8!=AF[5]or F(B9-AF[2])>.02 or F(BA-AF[4])>.02:N=Z=J
		m.append([f[0],f[1],1,B9,B7,BA,B8]);v=AN(*f,A3,A3)
		if v is S or AT not in(v[2]if B6==0 else v[3])or not A6<AT<=A3<AE:N=Z=J;continue
		n=AM(B6,AT,v[0],v[1])
		if n is S:N=Z=J;continue
		BB,AK=AC(*n);BC,BD=AD(n[0],n[1])
		if BB!=AG[3]or AK!=AG[5]or F(BC-AG[2])>.02 or F(BD-AG[4])>.02:N=Z=J
		m.append([n[0],n[1],2,BC,BB,BD,AK])
	for((u,BE,AU),AH)in c(V['live_d1_parents'][:2],V['live_d1_expected'][:2]):
		O=AN(*u,b,d)
		if O is S or AU not in(O[2]if BE==0 else O[3])or not A6<AU<=b<u[1]:N=J;continue
		p=AM(BE,AU,O[0],O[1])
		if p is S:N=J;continue
		w,x=AC(*p);z,A0=AD(p[0],p[1])
		if w!=AH[3]or x!=AH[5]or F(z-AH[2])>.02 or F(A0-AH[4])>.02:N=J
		m.append([p[0],p[1],1,z,w,A0,x])
	for(AV,AW,BZ,Ba,Bb,Bc,Bd,Be)in V['live_ctrl_ideals'][:2]:
		w,x=AC(AV,AW,BZ,Ba);z,A0=AD(AV,AW)
		if w!=Bc or x!=Be or F(z-Bb)>.02 or F(A0-Bd)>.02:N=J
		m.append([AV,AW,0,z,w,A0,x])
	A1=[[P(A[0]),M.MO(A[1]),P(A[2]),M.MO(A[3])/1e2,M.MO(A[4]),M.MO(A[5])/1e2,M.MO(A[6])]for A in(A.split()for A in V['compact_224_b62'].split(';'))]
	def A2(e):I=e;C=A(I);E=[A[3]for A in I];F=[A[4]for A in I];L=[A[5]for A in I];M=[A[6]for A in I];O=D(F)/B(D(E),1e-12);a=D(F)/C;b=H(D((A-O*B)**2 for(A,B)in c(F,E))/B(1,C-1)/B(a,1e-12),3);f=H(D((G+.5*A)**-G for A in E)/C,6);d=H(D((G+.5*A)**-G for A in E),3);J=l(A/B for(A,B)in c(F,E));N={str(A):Y(emp=H(D(A**B for B in F)/C,8),h_pgf_1_r1=H(D((G+B*(G-A))**-G for B in E)/C,8),h_pgf_05_r1=H(D((G+.5*B*(G-A))**-G for B in E)/C,8),ok=D(A**B for B in F)/C<=D((G+B*(G-A))**-G for B in E)/C and D(A**B for B in F)/C<=D((G+.5*B*(G-A))**-G for B in E)/C)for A in(K,.2,.5,.8)};return Y(n=C,mu_min=H(R(E),2),mu_max=H(B(E),2),n_zero=D(1 for A in F if A==0),direct_oe_p0=H(D(1 for A in F if A==0)/B(d,1e-12),4),min_M_over_mu=H(J[0],4),p05_M_over_mu=H(J[B(0,P(.05*C))],4),below_half_mu=D(1 for A in J if A<=.5),below_08_mu=D(1 for A in J if A<=.8),res_fano_v_over_m=b,mean_M_over_mu=H(D(J)/C,4),two_sided_surv_obs_over_up=H(D(M)/D(L),4),two_sided_surv_max_over_up=H(B(A/B for(A,B)in c(M,L)),4),pgf_ok=j(A[r]for A in N.values()),pgf=N)
	q,AX,AY,AI,BF=A2(A1),A2([A for A in A1 if A[2]==1]),A2([A for A in A1 if A[2]==2]),A2([A for A in A1 if A[2]==0]),A2(m);Bf=BP and N and Z and A(A1)==224 and A(m)==8 and q['n_zero']==0 and q['mu_min']>=25. and B(q[A4],AX[A4],AY[A4],AI[A4])<3. and q[s]and AX[s]and AY[s]and AI[s]and BF[s]and q[y]>=G and q[Aa]<G and BF[Aa]<G;return Y(ok=Bf,unified_bareiss_910_used=L,exact_ideal_primitivity_checked=L,live_4_depth2_2hop_chains_exact=Z,usable_thinning_totals=V['usable_thinning_totals'],slot_d1_vs_ctrl_M_over_mu=H(AX[y]/AI[y],4),slot_d2_vs_ctrl_M_over_mu=H(AY[y]/AI[y],4))
def Jl(n_tot=1000,seed=20261121):
	s=M.load_data();f=s[AR];I=s[BV];AO=f['GA'];i=[[o(A,B)for(A,B)in A]for A in f[AQ]];t,u,An,Ao,Ap,AP=M._a(f);Z=BX;j=I['wa'];v=I['wb'];k=I['ra0'];AS=I['rb0_ga'];l=j*P(H(k*k))*AP
	def AT(a,b):
		for A in C(6):
			if j*Z(u[A],a)+v*Z(u[A],b)<0:return J
		return L
	AU=M._b
	def AV(z):return((((z-2)*z+1)*z+2)*z*z-4)*z+3
	V=[o(.4+0.9j)**A for A in C(6)]
	for _ in C(150):
		for a in C(6):
			w=G+0j
			for N in C(6):
				if a!=N:w*=V[a]-V[N]
			V[a]-=AV(V[a])/w
	x=[R(V,key=lambda r:F(r-i[A][1]))for A in C(3)];y=lambda cs,z:D(B*z**A for(A,B)in g(cs));AW=[y([0,-2,-1,0,1,-1],A)for A in x];AX=[[y(M._y[B],A)for B in(0,2,4,6,8)]for A in x];AY=h(M._g)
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
	z=Aa(AZ(AO));A0=random.Random(seed);b=O=m=A1=0;Q=[];S=[];Ab=(1,0,2,2,0,1),(1,2,0,2,1,2),(1,2,2,1,2,2);A2=A3=0
	def Ac(a,b):return W(D(A*B for(A,B)in c(A,a))%3==0 and D(A*B for(A,B)in c(A,b))%3==0 for A in Ab)
	while b<n_tot:
		n=[A0.gauss(0,1)for A in C(12)];A4=A0.random()**(G/12.)/sqrt(D(A*A for A in n));T=[P(H(D(z[B][A]*n[B]*A4*k for B in C(A,6))))for A in C(6)];U=[P(H(D(z[B][A]*n[6+B]*A4*AS for B in C(A,6))))for A in C(6)]
		if not W(T)or not W(U):continue
		A6=j*Z(t,T);A7=v*Z(t,U)
		if A6+A7>l:continue
		b+=1
		if 20*A6>17*l or 20*A7>17*l:continue
		if not AT(T,U):continue
		O+=1;A8=Ac(T,U);A2+=A8
		if AU(T,U):
			A3+=A8;m+=1;A9=AA=K
			for N in C(3):AB=D(i[N][A]*T[A]for A in C(6));AC=D(i[N][A]*U[A]for A in C(6));X,E=AB*AB,AC*AC;Ad,Ae,Af,Ag,Ah=AX[N];Ai=(((Ah*X+Ag*E)*X+Af*E*E)*X+Ae*E*E*E)*X+Ad*E*E*E*E;Aj=E+((AY+1)*AW[N]+2.)*X;A9+=2.*log2(F(Ai));AA+=2.*log2(F(Aj))
			Q.append(A9+M.LT);S.append(AA)
		else:A1+=1
	p=I['bins'];AD=D(A[2]for A in p);AE=D(A[0]*A[2]for A in p)/AD;AF=D(A[1]*A[2]for A in p)/AD;AG=O/h(b);AH=m/B(1,O);d=I['n_prim_in']/h(I['n_in']);q=D(Q)/A(Q);r=D(S)/A(S);AI=(AG-I[A5])/sqrt(B(1e-12,I[A5]*(G-I[A5])/b));AJ=(AH-d)/sqrt(d*(G-d)/B(1,O));Ak=sqrt(D((A-q)**2 for A in Q)/B(1,A(Q)-1)/A(Q));Al=sqrt(D((A-r)**2 for A in S)/B(1,A(S)-1)/A(S));AK=(q-AE)/Ak;AL=(r-AF)/Al;e=217./729.;AM=A2/h(B(1,O));AN=(AM-e)/sqrt(e*(G-e)/B(1,O));Am=F(AI)<=2.5 and F(AJ)<=2.5 and F(AK)<=2.5 and F(AL)<=2.5 and m+A1==O and A3==0 and F(AN)<=2.5;return Y(ok=Am,mod3_bad_frac=H(AM,4),mod3_bad_frac_exact=H(e,4),z_mod3_bad=H(AN,2),region='E12_JointVor',frac_reg=H(AG,4),z_frac_reg=H(AI,2),prim_rate=H(AH,4),prim_rate_200k=H(d,4),z_prim_rate=H(AJ,2),mean_lnf=H(q,2),mean_lnf_200k=H(AE,2),z_lnf=H(AK,2),mean_lng=H(r,2),mean_lng_200k=H(AF,2),z_lng=H(AL,2))
def _O(seed=20261120):import c6_adaptive as A;return A._O(seed=seed)
_7=DESC._7
def LV(seed=20261204):
	D=M._U;E=D*D;S=M.Mp;k=M.K6;I=M.JU
	def N(cs,x,c):
		a=0
		for b in AA(cs):a=(a*x+b)%c
		return a
	def W(f,b,i):
		a=[0]*(A(f)+A(b)-1)
		for(c,d)in g(f):
			if d:
				for(e,h)in g(b):a[c+e]=(a[c+e]+d*h)%i
		while A(a)>1 and a[-1]==0:a.pop()
		return a
	P=random.Random(seed);A0=M._0(M._f,D);A1=[A*M._f[A]%E for A in C(1,A(M._f))];T=[(A-N(M._f,A,E)*O(N(A1,A,D),-1,D))%E for A in A0];A2=A(T)==6 and U(N(M._f,A,E)==0 for A in T);c=L;l=0;Q0=P.randrange
	for d in T:Q=((M._g+1)*N(M._l,d,E)+2)%E;G=M._0([Q%D,0,1],D)[0];J=(G-(G*G+Q)*O(2*G%D,-1,D))%E;c&=(J*J+Q)%E==0 and J%D!=-J%D;l+=2
	def e(e):
		if e==0:return 0
		if O(e,(D-1)//2,D)!=1:return K
		a,i=D-1,0
		while a%2==0:a//=2;i+=1
		f=2
		while O(f,(D-1)//2,D)!=D-1:f+=1
		j,k,b,g=i,O(f,a,D),O(e,a,D),O(e,(a+1)//2,D)
		while b!=1:
			h,d=1,b*b%D
			while d!=1:d=d*d%D;h+=1
			c=O(k,1<<j-h-1,D);j,k,b,g=h,c*c%D,b*c*c%D,g*c%D
		return g
	def A3(f):
		H=[f[0],f[2],f[4],f[6],1];U=(E-1)//2
		while L:
			J=I([Q0(D),Q0(1,D)],U,H,D);J[0]=(J[0]-1)%D;M=k(J,H,D)
			if A(M)==3:
				N=list(H);S=[0]*3
				for F in C(2,-1,-1):
					T=N[F+2]%D;S[F]=T
					for O in C(3):N[F+O]=(N[F+O]-T*M[O])%D
				break
		Q=[]
		for R in(M,S):
			B=e(R[0]);G=e((2*B-R[1])%D)
			if G is K:B=-B%D;G=e((2*B-R[1])%D)
			Q.append([B,G,1]);Q.append([B,-G%D,1])
		return Q
	X=L;m=n=o=0;p=[]
	for d in T:
		H=[0]*9
		for q in(0,2,4,6,8):H[q]=N(M._y[q],d,E)
		A4=O(H[8],-1,E);H=[A*A4%E for A in H];Z=[A%D for A in H];R=I([0,1],D,Z,D);R=(R+[0])[:B(2,A(R))];R[1]=(R[1]-1)%D;X&=A(k(R,Z,D))==1;A5=[A*Z[A]%D for A in C(1,9)];K=[]
		for F in A3(Z):r=S(H,F,E);assert U(A%D==0 for A in r);A6=[A//D for A in r];s=S(W(W(A6,[F[1],2],D),I(S(A5,F,D),E-2,F,D),D),F,D);K.append([(F[B]+D*(s[B]if B<A(s)else 0))%E for B in C(3)])
		f=[1]
		for F in K:f=W(f,F,E)
		X&=A(K)==4 and f==H;m+=A(K);p.append((H,K))
	A7,A8=p[0];V=[Q0(1,1<<40),Q0(1,1<<40)];a=[Q0(1,1<<40),Q0(1,1<<40)];h=I(V,E-1,A7,E);X&=h[0]%D==1 and U(A%D==0 for A in h[1:])
	for F in A8:b=I(V,E-1,F,E);i=I(a,E-1,F,E);j=I(S(W(V,a,E),F,E),E-1,F,E);o+=b!=S(h,F,E);t=[(b[0]-1)//D,(b[1]if A(b)>1 else 0)//D];u=[(i[0]-1)//D,(i[1]if A(i)>1 else 0)//D];v=[(j[0]-1)//D,(j[1]if A(j)>1 else 0)//D];n+=(t[0]+u[0])%D!=v[0]or(t[1]+u[1])%D!=v[1]
	Q=((M._g+1)*N(M._l,T[0],E)+2)%E;G=M._0([Q%D,0,1],D)[0];J=(G-(G*G+Q)*O(2*G%D,-1,D))%E;w=(V[0]+V[1]*J)%E;x=(a[0]+a[1]*J)%E;y=O(w,D-1,E);z=O(x,D-1,E);A9=O(w*x%E,D-1,E);c&=y%D==1 and z%D==1 and((y-1)//D+(z-1)//D)%D==(A9-1)//D;return Y(ok=bool(A2 and c and X and l==12 and m==24 and o==0 and n==0),eps_f_bits=(E-1).bit_length(),eps_g_bits=(D-1).bit_length())
def Ex():
	import model_bn254_v6 as _m;A3,A9,Aj,B,C,E,F,G,H,I,Ij,Iu,J,Jg,K,Kj,LG,O,T,U,W,_0,_Q,_R,_U,_f,_g,_l,_q,_v,_y,i,a0,q,a1=(getattr(_m,_k)for _k in('A3','A9','Aj','B','C','E','F','G','H','I','Ij','Iu','J','Jg','K','Kj','LG','O','T','U','W','_0','_Q','_R','_U','_f','_g','_l','_q','_v','_y','i','load_data','q','random'));Q0=a1.Random;AA=I(_q,12,_U)==1 and I(_q,6,_U)!=1 and I(_q,4,_U)!=1;N=[0,1,0,0,0,0];AB=I(3,-1,_q);AC=[A*AB%_q for A in Ij];AD=_Q(N,_q,_q);f=_Q(AD,_q,_q);g=_Q(f,_q,_q);h=_Q(g,_q,_q);AE=_Q(_Q(h,_q,_q),_q,_q);AF=AE==N and f!=N and g!=N;AG=h==AC;j=[O(A,3)for A in Ij];R=[[O(1)]+[O(0)]*5,j]
	for _ in C(4):R.append(Kj(R[-1],j))
	AH=[H(_l[A]*R[A][B]for A in C(6))for B in C(6)];AI=AH==[O(A)for A in _l];k=[-A%_q for A in Jg];AJ=_Q(k,(_q-1)//2,_q);S,P=AJ,[1,0,0,0,0,0];l=m=G
	for n in C(10):
		P=_R(P,S,_q)
		if n==5:l=P[:]
		if n==9:m=P[:]
		S=_Q(S,_q,_q)
	o=[_q-1,0,0,0,0,0];AK=l==o;AL=AG and m==o;A=I(_q,10,_U);AM=36*_g**3+18*_g**2+6*_g+2;AN=A==AM and(A*A-A+1)%_U==0 and(I(A,3,_U)+1)%_U==0;AO=LG(k,_q);V=[0]*6;X=[1,0,0,0,0,0]
	for Y in(0,2,4,6,8):AP=_R([A%_q for A in _y[Y]],X,_q);V=[(A+B)%_q for(A,B)in zip(V,AP)];X=_R(X,AO,_q)
	AQ=q(A==0 for A in V);AR,AS,AT=U(Iu(_l)),U(Iu(_y[8])),U(Iu(_y[0]));AU=i(_f,_U);p=_0(_f,_U);r,s=[],[]
	for t in p:
		AV=H(_l[A]*I(t,A,_U)for A in C(6))%_U;r.append(i([1,0,((_g+1)*AV+2)%_U],_U));u=[0]*9
		for(Y,AW)in _y.items():u[Y]=H(AW[A]*I(t,A,_U)for A in C(6))%_U
		s.append(i(u,_U))
	AX=AU==[1,1,1,1,1,1]and B(p)==6 and T.gcd(U(Iu(Jg)),_U)==1 and q(A==[1,1]for A in r)and q(A==[2,2,2,2]for A in s);Z=a0()[Aj];v=Z['SMAT']
	def w(G):return E(U(H(v[D][A]*G[D][E]*v[E][B]for D in C(6)for E in C(6))-G[A][B])for A in C(6)for B in C(6))
	AY,AZ=w(Z[A9]),w(Z['GB']);Aa=T.gcd(_U,I(_q,6,_U)-1)==1;x=[(17*A+3)%_q for A in C(6)];y=[(29*A+11)%_q for A in C(6)];a=[(7*A+5)%_q for A in C(6)];z=LG(x,_q);Ab=_R(y,z,_q);Ac=_R(Ab,a,_q);A0=_R(a,z,_q);Ad=_R(A0,x,_q)==a and _R(A0,y,_q)==Ac
	def Ae(n):
		B,D=n-1,0
		while B%2==0:B//=2;D+=1
		for E in(2,325,9375,28178,450775,9780504,1795265022):
			if E%n==0:continue
			A=I(E,B,n)
			if A in(1,n-1):continue
			for F in C(D-1):
				A=A*A%n
				if A==n-1:break
			else:return K
		return J
	b=1
	for Af in _v:b*=Af
	def Ag(p):
		B=(1<<64)-1;O=I(1<<64,2,p);L=-I(p,-1,1<<64)&B;D=Q0(p&4294967295);M=[(p-1,p-1),(p-2,p-2),(2*p-1,2*p-1),(p-1,2*p-1),(0,p-1),(1,p-2)]+[(D.randrange(2*p),D.randrange(2*p))for A in C(32)]
		for(E,F)in M:
			G=E*F;N=(G&B)*L&B;H=G+N*p
			if H>=1<<128:return K
			A=H>>64
			if A>=2*p:return K
			if A>=p:A-=p
			if A!=E*F*I(1<<64,-1,p)%p:return K
		return J
	Ah=q(Ag(A)for A in _v)
	def Ai(p):
		I=(1<<64)-1;F=Q0((p^21930)&4294967295)
		for N in C(64):
			B=F.randrange(p);D=F.randrange(p);E=F.randrange(p);L=(E<<64)//p;M=D*L>>64;A=D*E-M*p&I
			if A>=2*p:return K
			if A>=p:A-=p
			G=B+A
			if G>=p:G-=p
			H=B-A
			if H<0:H+=p
			if G!=(B+D*E)%p or H!=(B-D*E)%p:return K
		return J
	A1=q(Ai(A)for A in _v);M,D,L=_v;A2=I(M,-1,D);A4=I(M*D%L,-1,L);c=Q0(20261120);d=J
	for _ in C(32):
		Q=c.randrange(b);A5,Ak,Al=Q%M,Q%D,Q%L;Am=(Ak-A5)%D*A2%D;A6=A5+Am*M;An=(Al-A6%L)%L*A4%L;Ao=A6+An*M*D
		if Ao!=Q:d=K
	def e(a3,a6,p,inv=K):
		T=a6;f=B(a3);A=2*p;A4=(1<<64)-1;J=I(T,-1,p)if inv else T
		def N(b,w,d):
			c=b*d>>64;a=b*w-c*p&A4
			if a>=A:return-1
			return a
		l=f;t=[]
		if l%3==0:t.append(3);l//=3
		while l%4==0:t.append(4);l//=4
		if l==2:t.append(2);l//=2
		G=[0]*f
		for U in C(f):
			V=U;L=0
			for k in A3(t):L=L*k+V%k;V//=k
			G[L]=a3[U]%p
		W=I(J,f//4,p);a4=(W<<64)//p;u=I(J,f//3,p)if f%3==0 else 1;v=(u<<64)//p;M=u*u%p;w=(M<<64)//p;m=1
		for k in t:
			d=m;m*=k;O=I(J,f//m,p);a=1;n=[]
			if k==4:
				for X in C(d):h=a*a%p;H=h*a%p;n.append((a,(a<<64)//p,h,(h<<64)//p,H,(H<<64)//p));a=a*O%p
				for c in C(0,f,m):
					for b in C(d):
						a,x,h,P,H,a5=n[b];o=G[c+b];i=N(G[c+b+d],a,x);j=N(G[c+b+2*d],h,P);Q=N(G[c+b+3*d],H,a5)
						if i<0 or j<0 or Q<0:return
						q=o+j;q=q-A if q>=A else q;r=o+A-j;r=r-A if r>=A else r;s=i+Q;s=s-A if s>=A else s;R=N(i+A-Q,W,a4)
						if R<0:return
						K=q+s;K=K-A if K>=A else K;g=q+A-s;g=g-A if g>=A else g;e=r+R;e=e-A if e>=A else e;y=r+A-R;y=y-A if y>=A else y;G[c+b],G[c+b+d],G[c+b+2*d],G[c+b+3*d]=K,e,g,y
			elif k==2:
				for X in C(d):n.append((a,(a<<64)//p));a=a*O%p
				for c in C(0,f,m):
					for b in C(d):
						a,x=n[b];Y=G[c+b];S=N(G[c+b+d],a,x)
						if S<0:return
						K=Y+S;K=K-A if K>=A else K;e=Y+A-S;e=e-A if e>=A else e;G[c+b],G[c+b+d]=K,e
			else:
				for X in C(d):h=a*a%p;n.append((a,(a<<64)//p,h,(h<<64)//p));a=a*O%p
				for c in C(0,f,m):
					for b in C(d):
						a,x,h,P=n[b];o=G[c+b];i=N(G[c+b+d],a,x);j=N(G[c+b+2*d],h,P)
						if i<0 or j<0:return
						z=i+j;z=z-A if z>=A else z;K=o+z;K=K-A if K>=A else K;Z=N(i,u,v);a0=N(j,M,w);a1=N(i,M,w);a2=N(j,u,v)
						if F(Z,a0,a1,a2)<0:return
						D=Z+a0;D=D-A if D>=A else D;e=o+D;e=e-A if e>=A else e;E=a1+a2;E=E-A if E>=A else E;g=o+E;g=g-A if g>=A else g;G[c+b],G[c+b+d],G[c+b+2*d]=K,e,g
		if inv:A7=I(f,-1,p);return[A*A7%p for A in G]
		return[A%p for A in G]
	def A7(s):
		A=s;g=[c.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);h=[c.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);i=[0]*A
		for a in C(A//2):
			for j in C(A//2):i[a+j]+=g[a]*h[j]
		b=[]
		for B in _v:
			d=2
			while I(d,(B-1)//2,B)==1 or(B-1)%3==0 and I(d,(B-1)//3,B)==1:d+=1
			f=I(d,(B-1)//A,B);S=e(g,f,B,K);T=e(h,f,B,K)
			if S is G or T is G:return K
			n=[S[A]*T[A]%B for A in C(A)];k=e(n,f,B,J)
			if k is G:return K
			b.append(k)
		for a in C(A):
			l,o,p=b[0][a],b[1][a],b[2][a];q=(o-l)%D*A2%D;m=l+q*M;r=(p-m%L)%L*A4%L
			if m+r*M*D!=i[a]:return K
		return J
	def _fl():
		P=998244353;M=32;r=Q0(20261226);py=[1]+[r.randrange(P)for _ in C(M-1)]
		def nt(a,iv=K):
			n=B(a);a=list(a);j=0
			for i in C(1,n):
				b=n>>1
				while j&b:j^=b;b>>=1
				j^=b
				if i<j:a[i],a[j]=a[j],a[i]
			l=2
			while l<=n:
				w=I(3,(P-1)//l,P);w=I(w,P-2,P)if iv else w;h=l>>1
				for i in C(0,n,l):
					u=1
					for k in C(h):x,y=a[i+k],a[i+k+h]*u%P;a[i+k]=(x+y)%P;a[i+k+h]=(x-y)%P;u=u*w%P
				l<<=1
			if iv:v=I(n,P-2,P);a=[x*v%P for x in a]
			return a
		F2=nt(py+[0]*M);FM=F2[::2];ok=FM==nt(py);g=[1];w=1
		while w<M:
			w2=2*w;Fg=nt(g+[0]*(w2-w))
			if w2==M:pg=nt([FM[i]*Fg[i]%P for i in C(M)],J);Fh=nt([(-x)%P for x in pg[w:]]+[0]*w);g=g+nt([Fh[i]*Fg[i]%P for i in C(M)],J)[:w]
			else:Fp=nt(py[:w2]+[0]*w2);Fg2=nt(g+[0]*(2*w2-w));pg=nt([Fp[i]*Fg2[i]%P for i in C(2*w2)],J)[:w2];Ft=nt([(2-pg[0])%P]+[(-x)%P for x in pg[1:]]+[0]*w2);g=nt([Fg2[i]*Ft[i]%P for i in C(2*w2)],J)[:w2]
			w=w2
		return ok and[H(py[i]*g[k-i]for i in C(k+1))%P for k in C(M)]==[1]+[0]*(M-1)
	A8=A7(16)and A7(32);fl_ok=_fl();Ap=B(_v)==3 and q(5*A<1<<63 and(A-1)%(1<<53)==0 and Ae(A)for A in _v)and b>(1<<52)*((1<<64)-1)**2 and Ah and A1 and d and A8 and fl_ok;Aq=AA and AF and AK and AL and AI and AN and AQ and AX and Aa and Ad and Ap and AR==216 and AS==1 and AT==729 and AY<1e-10 and AZ<1e-10;return W(ok=Aq,ntt3_shoup_butterfly_ok=A1,ntt3_garner_crt_ok=d,ntt3_r4_r3_shoup_conv_ok=A8,fl_ntt_reuse_ok=fl_ok)
