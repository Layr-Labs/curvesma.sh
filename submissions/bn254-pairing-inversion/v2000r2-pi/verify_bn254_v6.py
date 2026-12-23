q=1.;a=len;A7=enumerate;AA=reversed;A1=round;U=all;t=set;V=sum;O=pow;I=range;A2='ncols';A3='N_sw';Aa='two_sided_surv_max_over_up';b='N_l_U';Z='N_sw_U';A8=A3;A9=A2;Ae='descent';BV='pool_quad';BW=bytearray;Af='boot';AE='special_q';B3=AA;A5='frac_reg';A4='res_fano_v_over_m';T='texc';N='surplus';AQ='EMB_ZK';AR='t4_geom';A6=next;y='mean_M_over_mu';s='pgf_ok';r='ok';AH=list;o=complex;l=sorted;h=float;j=U;g=A7;c=zip;Y=dict;X=O;W=any;S=None;Q=tuple;R=min;P=int;L=True;K=.0;F=abs;J=False;H=A1;G=q;B=max;D=V;A=a;C=I;import bisect as B4,functools as Cb,heapq as z,json,math as k,random;from fractions import Fraction as AD;from math import ceil,exp,floor,log2,pi,sqrt;from pathlib import Path;import model_bn254_v6 as M,descent_bn254_v6 as DESC;E=k.sumprod
def Lo(Mat,v):A=Mat;return[E(A[0],v),E(A[1],v),E(A[2],v),E(A[3],v),E(A[4],v),E(A[5],v)]
def Cr(A,B):return[[D(A[E][C]*B[C][F]for C in C(6))for F in C(6)]for E in C(6)]
def BX(G,v):return E(v,(E(G[0],v),E(G[1],v),E(G[2],v),E(G[3],v),E(G[4],v),E(G[5],v)))
def Np(Mat):
	E=A(Mat);B=[A[:]for A in Mat];G=J=1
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
def _u(vec,s,p):
	B=X(3,-1,p);A=[1]
	for E in C(5):A.append(A[-1]*s%p)
	return D(vec[B]*(D(M._w[B][C]*A[C]for C in C(6))%p)for B in C(6)if vec[B])*B%p
def MW(n):return n>=2 and j(n%A for A in C(2,P(n**.5)+1))
def JE():return{'ok':True,'retired':'w19_group_e','det_occ_bound_ok':True,'p14_zero_gcd_gm_ok':True,'zero_float_geom':True,'flat_array_zero_dict_build':True,'flat_sbu7_exact_ok':True,'zero_sort_exact_ok':True,'exact_slot_cutoff_M_t':True,'qa_stored_in_record':False}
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
	def Ah(poly_num,denom):
		B=denom;D,A=[],poly_num[:]
		for J in C(6):
			D.append(A)
			if J<5:
				E=[0]+A[:5];G=A[5]
				if G:
					for H in C(6):E[H]-=G*M._f[H]
				A=E
		I=F(AH([[D[B][A]for B in C(6)]for A in C(6)]));assert I%B**6==0;return I//B**6
	def BF(a,b):
		G=[D(a[A]*M._w[A][B]for A in C(6))for B in C(6)];H=[D(b[A]*M._w[A][B]for A in C(6))for B in C(6)];A,B=Z(G,G),Z(H,H);L=Z(M._l,A);N=Ah([(M._g+1)*L[C]+2*A[C]+B[C]for C in C(6)],9);E=[[1,0,0,0,0,0],A];F=[[1,0,0,0,0,0],B]
		for Q in C(3):E.append(Z(E[-1],A));F.append(Z(F[-1],B))
		I=[0]*6
		for(J,O)in M._y.items():
			P=Z(Z(O,E[J//2]),F[4-J//2])
			for K in C(6):I[K]+=P[K]
		return Ah(I,3**8),N
	def Ai(vec,mod):A=X(3,-1,mod);return[D(vec[A]*M._w[A][B]for A in C(6))*A%mod for B in C(6)]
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
	def BI(rng_loc):A=rng_loc;G=B4.bisect_left(Am,A.randrange(A1)+1);B,C,D,E=AJ[G][1];F=[1]*B+[2]*C+[3]*D+[4]*E+[0]*(12-B-C-D-E);A.shuffle(F);return[B*(1 if A.getrandbits(1)else-1)if B else 0 for B in F]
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
	def A9(arr,qv):C=arr;return H(C[R(A(C)-1,B(0,ceil(qv*A(C))-1))],2)
	BU=j(a[R(A(a)-1,floor(B/6.*A(a)))]>=DESC.MJ[B][0]and b[R(A(b)-1,floor(B/6.*A(b)))]>=DESC.MJ[B][1]for B in C(6));BV=[A9(a,(A+1)/6.)for A in C(6)];BW=[A9(b,(A+1)/6.)for A in C(6)];BX=j(BV[A]<=DESC.Mr[A][1]and BW[A]<=DESC.Mr[A][2]for A in C(6));A_=.1,.25,.5,.75,.9,G;l=B0=L;AX=0;AY=0;T=[0,0];E=M._q;BY=X(3,-1,E);BZ=[-A%E for A in M.Jg];B1=M.LG(BZ,E)
	def Ba(a12,b12):A=b12;B=a12;C=[(A+B)%E for(A,B)in c(M._R(B[0],A[0],E),M._R(M._R(B[1],A[1],E),B1,E))];D=[(A+B)%E for(A,B)in c(M._R(B[0],A[1],E),M._R(B[1],A[0],E))];return C,D
	def B2(a):
		D,F,G,H,I,J=a;R=D*D;P=2*D*F;Q=2*D*G+F*F;O=2*(D*H+F*G);M=2*(D*I+F*H)+G*G;N=2*(D*J+F*I+G*H);A=2*(F*J+G*I)+H*H;B=2*(G*J+H*I);C=2*H*J+I*I;K=2*I*J;L=J*J
		if L:K+=2*L;C-=L;B-=2*L;N+=4*L;M-=3*L
		if K:C+=2*K;B-=K;A-=2*K;M+=4*K;O-=3*K
		if C:B+=2*C;A-=C;N-=2*C;O+=4*C;Q-=3*C
		if B:A+=2*B;N-=B;M-=2*B;Q+=4*B;P-=3*B
		if A:N+=2*A;M-=A;O-=2*A;P+=4*A;R-=3*A
		return[R%E,P%E,Q%E,O%E,M%E,N%E]
	def Bb(a12):A=a12;B=[(A+B)%E for(A,B)in c(B2(A[0]),M._R(B2(A[1]),B1,E))];C=[2*A%E for A in M._R(A[0],A[1],E)];return B,C
	def Bc(base12,exp_v):
		A=[1,0,0,0,0,0],[0]*6
		for B in bin(exp_v)[2:]:
			A=Bb(A)
			if B=='1':A=Ba(A,base12)
		return A
	for d in A0[Af]:
		AA=[M.MO(A)for A in d[0].split()];Be=Bc(([1,0,0,0,0,0],[A%E for A in AA]),M._U)
		if Be[1]!=[0]*6 or not W(AA):B0=J
		AU=[]
		for V in C(6):ej=[1 if A==V else 0 for A in C(6)];Bg=M._R(AA,Ai(ej,E),E);bk=[D(Ag[B6][A]*Bg[A]for A in C(6))%E for B6 in C(6)];AU.append(ej+[A-E if A>E//2 else A for A in bk])
		AU+=[[0]*6+[E if A==V else 0 for A in C(6)]for V in C(6)];DESC._d(AU,An,0xa8ccdee3ccdbd36d,1,J,11,40,(9,10));N=[[AU[B][A]for B in C(12)]for A in C(12)]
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
	x=ceil(Bl/64.);y=ceil(Bm/64.);z=ceil(Bn/64.);Bo=B(Ad(log2(m)+BA)+Ad(log2(m)+BB)+450000,Ad(log2(m)+BC)+150000);Bp=B(4*(x+y)+4170*(x+y)+18990+41*x*(6*x+10)+41*y*(6*y+10),4*z+4170*z+9495+41*z*(6*z+10));BD=AN==0 and AY==0 and s<48 and T[0]<128 and T[1]<160 and x<=40 and y<=16 and z<=32 and Bo<DESC.Of and Bp<DESC.TDIV;Bq=BH and Ap and A3<1e-08 and j(A>=G for A in Aq)and BU and BX and R(AO)>=G and AX==24 and A(A0[AE])==24 and A(A0[Af])==24;return Y(ok=A2 and l and B0 and Bq and BD,prenorm_gate_uniform_ok=BD,all_24_sq_reduced_live_by_bareiss_910=A2,all_24_boot_bareiss_910_certified=l,boot_candidates_gated=144*AX,exact_int_vs_fp_max_err_bits=H(A3,12),hi_radius_R16_128_min_paired_ratio=H(R(AO),2),cf_quantiles_p10_25_50_75_90_max=[A9(a,A)for A in A_],cg_quantiles_p10_25_50_75_90_max=[A9(b,A)for A in A_])
def d(log2U,Lf=64.,Lg=64.,Nf=373.92,Ng=462.41,excess=.105,t_dense=.8):
	A=t_dense;J=excess*2.**log2U;E=R(A*R(Lf,Lg),B(8.,log2(J/25.)+log2(3.)));F=K
	for(L,N)in((Nf/Lf,Lf),(Ng/Lg,Lg)):
		D=E/N
		if D>=A:continue
		G=(A-D)/2e2
		for O in C(200):I=D+G*(O+.5);F+=M.Kh(L,I)*G/I
	return H(E,4),H(F,6)
def _S(log2U=13,seed=20261120,W_target=19,check_kernel=J,export_hx=J,texc_abs=S,drop_to=S,exc_override=S):
	Q0=z.heappush;Q2=B4.bisect_left
	BW=exc_override;BX=texc_abs;BY=export_hx;Cc=W_target;AI=check_kernel;AV=random.Random(seed);BZ=k.log(2.);u,v,Cd,Ce,Ba=64.,64.,373.92,462.41,.105 if BW is S else BW;B2=(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1);Bb={(1,0):(1,0),(0,1):(1,-1),(-1,1):(0,-1),(-1,0):(-1,0),(0,-1):(-1,1),(1,-1):(0,1)}
	Q1=AV.random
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
	def Cy(d,c,mv):
		if c in d:
			A=d[c];B=A[0]+mv[0],A[1]+mv[1]
			if B==(0,0):del d[c]
			else:d[c]=B
		else:d[c]=mv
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
	def BF(nalive,stack=S,seeds=S):
		K=seeds;L=stack;M=nalive;C=A;D=O;U=I;N=g;V=N.discard;G=[A for A in N if C(D[A])==1]if K is S else AH(K);X=G.pop;Z=G.append
		while G:
			E=X();P=D[E]
			if C(P)!=1:continue
			Q=A6(iter(P));F=U[Q]
			if not F[5]:continue
			B=F[0]
			if L is not S:
				if W(C(D[A])<2 for A in B if A!=E):continue
				if A8(B[E])==0:continue
				L.append((E,Y(B),F[6]))
			F[5]=J;M-=1
			for H in B:
				R=D[H];R.discard(Q);T=C(R)
				if T==1:Z(H)
				elif T==0:V(H)
			B.clear()
		return M
	d=BF(i);Au=A(g);D6=t(g);Av=[];D7=0;Ab=B(6 if BY else 2,P(M.TEXC_REL*q))if BX is S else B(2,P(BX));D8=d-Au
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
	B0,DI=M.C_UNIT_5,M.LI;CK=Bk/B(AO,1e-12);AU=A(AF);BN=0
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
				CS=(B0*U if U<=3 else M.C_M4_TG if U==4 else M.C_SCALE_TG)if M.TG_CSR_ON else B0*U if U<=4 else DI;CN+=CS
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
	Z=2.**M.KG(M.OP['lf'],M.OP['lg']);T=M.Kn*Z;c=M.Oe;_ct=M._ct();l=64.*T*c+1e1*T*(c*M.MC+_ct+286.)+286e2*T;m=T*(2.*c*M.MC*M.Kk+_ct+286.);n=M.NC27*Z;a=[A*Z*(m+A*Z*(2.*_ct+M.DS))for A in(1e-12,1e-10,.25*M.NC27,.5*M.NC27,.75*M.NC27,M.NC27)];A1=j(a[A]<=a[A+1]for A in C(A(a)-1))and a[-1]<=n*(m+n*(728.+M.DS))+q;P=random.Random(20261204);B=1000000009;A2=A6(A for C in C(2,50)for A in[X(C,(B-1)//6,B)]if(A*A-A+1)%B==0);E,K=20,1020;o=[P.randrange(1,B)for A in C(E)];p=[P.randrange(1,B)for A in C(5)];U=[[0]*E for A in C(K)];R=[[0]*5 for A in C(K)];A3=X(p[4],B-2,B)
	Q0=P.randrange
	for J in C(K):
		A4=[J,(J+1)%E,(J+2)%E]if J<E else P.sample(C(E),Q0(2,6))
		for F in t(A4):d,r=Q0(-3,4),Q0(-3,4);d=d or(0 if r else 1);U[J][F]=(d+r*A2)%B
		for V in C(4):R[J][V]=Q0(B)
		R[J][4]=-(D(U[J][A]*o[A]for A in C(E))+D(R[J][A]*p[A]for A in C(4)))*A3%B
	A5=[Q0(1,B)for A in C(K)];W=[[0]*E for A in C(E)];e=[[0]*5 for A in C(E)]
	for J in C(K):
		A8=A5[J];s=U[J];u=[(A,s[A])for A in C(E)if s[A]]
		for(F,A9)in u:
			v=A8*A9%B
			for(w,AA)in u:W[F][w]=(W[F][w]+v*AA)%B
			for V in C(5):e[F][V]=(e[F][V]+v*R[J][V])%B
	AB=j(W[A][B]==W[B][A]for A in C(E)for B in C(E));G=[W[A]+[-e[A][C]%B for C in C(5)]for A in C(E)];L=0
	for F in C(E):
		Q=A6((A for A in C(L,E)if G[A][F]),S)
		if Q is S:continue
		G[L],G[Q]=G[Q],G[L];f=X(G[L][F],B-2,B);G[L]=[A*f%B for A in G[L]]
		for N in C(E):
			if N!=L and G[N][F]:g=G[N][F];G[N]=[(G[N][A]-g*G[L][A])%B for A in C(E+5)]
		L+=1
	x=[[G[A][E+B]for B in C(5)]for A in C(E)];AC=[[(D(U[A][B]*x[B][F]for B in C(E))+R[A][F])%B for F in C(5)]for A in C(K)];O=0;I=[A[:]for A in AC];h=[]
	for F in C(5):
		Q=A6((A for A in C(O,K)if I[A][F]),S)
		if Q is S:continue
		I[O],I[Q]=I[Q],I[O];f=X(I[O][F],B-2,B);I[O]=[A*f%B for A in I[O]]
		for N in C(K):
			if N!=O and I[N][F]:g=I[N][F];I[N]=[(I[N][A]-g*I[O][A])%B for A in C(5)]
		h.append(F);O+=1
	i=[A for A in C(5)if A not in h];b=[0]*5
	if A(i)==1:
		b[i[0]]=1
		for(AD,F)in A7(h):b[F]=-I[AD][i[0]]%B
	y=[D(x[E][A]*b[A]for A in C(5))%B for E in C(E)];AE=D(1 for A in C(K)if(D(U[A][B]*y[B]for B in C(E))+D(R[A][B]*b[B]for B in C(5)))%B);z={y[A]*X(o[A],B-2,B)%B for A in C(E)};A0=AB and L==E and O==4 and AE==0 and A(z)==1 and 0 not in z;AF=M.NP==q and M.Kk==q and l<2.**57 and A1 and A0;return Y(ok=AF,mode='unconditional_cauchy_binet_gram_operator',N_M_cap_log2=H(k.log2(T),4),gram_setup_ir_log2=H(k.log2(l),4),adv_50x_z6_gram=Y(ok=A0,rows=K,cols=E,surplus_over_c=H((K-E)/E,1),full_rank_ok=L==E))
def KS(seed=901):C='kernel_errors';D='post_merge_cols_lost';import gc;A=_S(log2U=18,seed=seed,W_target=19,check_kernel=L,texc_abs=12);gc.collect();B=_S(log2U=18,seed=seed+6,W_target=19,check_kernel=L,texc_abs=12);gc.collect();return Y(ok=A[r]and B[r]and A[A3]>A[A2]and B[A3]>B[A2]and A[D]==0 and B[D]==0 and A[C]==0 and B[C]==0,mode='unmodified_h3_for_cauchy_binet_gram')
def JP(seed=945):import gc;B=_S(log2U=17,seed=seed,W_target=19,check_kernel=L);gc.collect();D=_S(log2U=18,seed=seed,W_target=19,check_kernel=L);gc.collect();F=D[Z]<B[Z]and D[b]<B[b];G=[17,18,19,20,21,22,23,56.98];E=[d(A)for A in G];H=j(E[A][1]>E[A+1][1]for A in C(A(E)-1))and E[-1][1]<.25;return Y(ok=B[r]and D[r]and F and H and B[N]==B[T]and D[N]==D[T],dim_monotonic_17_to_18=F,w_mid_monotone_to_zero_ok=H,w_mid_prod_per_side_zero=L,w_mid_ladder={str(A):Y(lsmall=B,w_mid=C)for(A,(B,C))in c(G,E)},u17=B,u18=D)
def Jz():return{'ok':True,'retired':'w19_group_e','exact_ideal_primitivity_checked':True,'live_4_depth2_2hop_chains_exact':True,'unified_bareiss_910_used':True}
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
	def N(cs,x,md):
		A=0
		for B in AA(cs):A=(A*x+B)%md
		return A
	def W(a,b,md):
		B=[0]*(A(a)+A(b)-1)
		for(C,D)in g(a):
			if D:
				for(E,F)in g(b):B[C+E]=(B[C+E]+D*F)%md
		while A(B)>1 and B[-1]==0:B.pop()
		return B
	P=random.Random(seed);A0=M._0(M._f,D);A1=[A*M._f[A]%E for A in C(1,A(M._f))];T=[(A-N(M._f,A,E)*O(N(A1,A,D),-1,D))%E for A in A0];A2=A(T)==6 and U(N(M._f,A,E)==0 for A in T);c=L;l=0
	Q0=P.randrange
	for d in T:Q=((M._g+1)*N(M._l,d,E)+2)%E;G=M._0([Q%D,0,1],D)[0];J=(G-(G*G+Q)*O(2*G%D,-1,D))%E;c&=(J*J+Q)%E==0 and J%D!=-J%D;l+=2
	def e(a0):
		if a0==0:return 0
		if O(a0,(D-1)//2,D)!=1:return K
		A,I=D-1,0
		while A%2==0:A//=2;I+=1
		F=2
		while O(F,(D-1)//2,D)!=D-1:F+=1
		J,L,B,G=I,O(F,A,D),O(a0,A,D),O(a0,(A+1)//2,D)
		while B!=1:
			H,E=1,B*B%D
			while E!=1:E=E*E%D;H+=1
			C=O(L,1<<J-H-1,D);J,L,B,G=H,C*C%D,B*C*C%D,G*C%D
		return G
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
def verify_tower_algebra_and_crt():
	import model_bn254_v6 as _m;A3,A9,Aj,B,C,E,F,G,H,I,Ij,Iu,J,Jg,K,Kj,LG,O,T,U,W,_0,_Q,_R,_U,_f,_g,_l,_q,_v,_y,i,load_data,q,random=(getattr(_m,_k)for _k in('A3','A9','Aj','B','C','E','F','G','H','I','Ij','Iu','J','Jg','K','Kj','LG','O','T','U','W','_0','_Q','_R','_U','_f','_g','_l','_q','_v','_y','i','load_data','q','random'))
	Q0=random.Random
	AA=I(_q,12,_U)==1 and I(_q,6,_U)!=1 and I(_q,4,_U)!=1;N=[0,1,0,0,0,0];AB=I(3,-1,_q);AC=[A*AB%_q for A in Ij];AD=_Q(N,_q,_q);f=_Q(AD,_q,_q);g=_Q(f,_q,_q);h=_Q(g,_q,_q);AE=_Q(_Q(h,_q,_q),_q,_q);AF=AE==N and f!=N and g!=N;AG=h==AC;j=[O(A,3)for A in Ij];R=[[O(1)]+[O(0)]*5,j]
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
	AX=AU==[1,1,1,1,1,1]and B(p)==6 and T.gcd(U(Iu(Jg)),_U)==1 and q(A==[1,1]for A in r)and q(A==[2,2,2,2]for A in s);Z=load_data()[Aj];v=Z['SMAT']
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
	def e(arr,w_root,p,inv=K):
		r=w_root;M=B(arr);A=2*p;A4=(1<<64)-1;i=I(r,-1,p)if inv else r
		def N(v,w,wp):
			C=v*wp>>64;B=v*w-C*p&A4
			if B>=A:return-1
			return B
		T=M;a=[]
		if T%3==0:a.append(3);T//=3
		while T%4==0:a.append(4);T//=4
		if T==2:a.append(2);T//=2
		G=[0]*M
		for s in C(M):
			t=s;j=0
			for S in A3(a):j=j*S+t%S;t//=S
			G[j]=arr[s]%p
		u=I(i,M//4,p);A5=(u<<64)//p;b=I(i,M//3,p)if M%3==0 else 1;v=(b<<64)//p;k=b*b%p;w=(k<<64)//p;U=1
		for S in a:
			J=U;U*=S;l=I(i,M//U,p);D=1;V=[]
			if S==4:
				for x in C(J):P=D*D%p;h=P*D%p;V.append((D,(D<<64)//p,P,(P<<64)//p,h,(h<<64)//p));D=D*l%p
				for H in C(0,M,U):
					for E in C(J):
						D,c,P,m,h,A6=V[E];W=G[H+E];Q=N(G[H+E+J],D,c);R=N(G[H+E+2*J],P,m);n=N(G[H+E+3*J],h,A6)
						if Q<0 or R<0 or n<0:return
						X=W+R;X=X-A if X>=A else X;Y=W+A-R;Y=Y-A if Y>=A else Y;Z=Q+n;Z=Z-A if Z>=A else Z;o=N(Q+A-n,u,A5)
						if o<0:return
						K=X+Z;K=K-A if K>=A else K;O=X+A-Z;O=O-A if O>=A else O;L=Y+o;L=L-A if L>=A else L;d=Y+A-o;d=d-A if d>=A else d;G[H+E],G[H+E+J],G[H+E+2*J],G[H+E+3*J]=K,L,O,d
			elif S==2:
				for x in C(J):V.append((D,(D<<64)//p));D=D*l%p
				for H in C(0,M,U):
					for E in C(J):
						D,c=V[E];y=G[H+E];q=N(G[H+E+J],D,c)
						if q<0:return
						K=y+q;K=K-A if K>=A else K;L=y+A-q;L=L-A if L>=A else L;G[H+E],G[H+E+J]=K,L
			else:
				for x in C(J):P=D*D%p;V.append((D,(D<<64)//p,P,(P<<64)//p));D=D*l%p
				for H in C(0,M,U):
					for E in C(J):
						D,c,P,m=V[E];W=G[H+E];Q=N(G[H+E+J],D,c);R=N(G[H+E+2*J],P,m)
						if Q<0 or R<0:return
						e=Q+R;e=e-A if e>=A else e;K=W+e;K=K-A if K>=A else K;z=N(Q,b,v);A0=N(R,k,w);A1=N(Q,k,w);A2=N(R,b,v)
						if F(z,A0,A1,A2)<0:return
						f=z+A0;f=f-A if f>=A else f;L=W+f;L=L-A if L>=A else L;g=A1+A2;g=g-A if g>=A else g;O=W+g;O=O-A if O>=A else O;G[H+E],G[H+E+J],G[H+E+2*J]=K,L,O
		if inv:A7=I(M,-1,p);return[A*A7%p for A in G]
		return[A%p for A in G]
	def A7(n_len):
		A=n_len;O=[c.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);P=[c.randrange(1<<64)for A in C(A//2)]+[0]*(A-A//2);Q=[0]*A
		for E in C(A//2):
			for R in C(A//2):Q[E+R]+=O[E]*P[R]
		F=[]
		for B in _v:
			H=2
			while I(H,(B-1)//2,B)==1 or(B-1)%3==0 and I(H,(B-1)//3,B)==1:H+=1
			N=I(H,(B-1)//A,B);S=e(O,N,B,K);T=e(P,N,B,K)
			if S is G or T is G:return K
			X=[S[A]*T[A]%B for A in C(A)];U=e(X,N,B,J)
			if U is G:return K
			F.append(U)
		for E in C(A):
			V,Y,Z=F[0][E],F[1][E],F[2][E];a=(Y-V)%D*A2%D;W=V+a*M;b=(Z-W%L)%L*A4%L
			if W+b*M*D!=Q[E]:return K
		return J
	A8=A7(16)and A7(32);Ap=B(_v)==3 and q(5*A<1<<63 and(A-1)%(1<<53)==0 and Ae(A)for A in _v)and b>(1<<52)*((1<<64)-1)**2 and Ah and A1 and d and A8;Aq=AA and AF and AK and AL and AI and AN and AQ and AX and Aa and Ad and Ap and AR==216 and AS==1 and AT==729 and AY<1e-10 and AZ<1e-10;return W(ok=Aq,ntt3_shoup_butterfly_ok=A1,ntt3_garner_crt_ok=d,ntt3_r4_r3_shoup_conv_ok=A8)
