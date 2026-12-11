O=False
g=True
f=set
e=any
Aq=range
V=int
S=max
A1=enumerate
t=abs
o=pow
j=Aq
G=sum
J=round
D=len
q=None
BS='MONT5_ROUND'
BM=reversed
w='ret'
v=':'
r=','
AE=all
AD=next
A5=e
y=t
u=sorted
k=float
n=list
l=zip
h=dict
X=A1
W=f
U=min
T=g
R=O
Q=tuple
P=1.
N=q
L=S
K=J
I=.0
H=V
E=o
B=G
C=D
A=j
import base64,json,lzma,math as F,stor_bound as Ce
from pathlib import Path
from fractions import Fraction as x
def B2():
	L,F,C=6e1,P,.1;H=.5*L/F;B=lambda t:(P+H*(P-t))**-F
	for M in A(81):G=M/1e2;assert .1*G+.9*G**100<=B(G)+1e-12
	assert .1>B(C)+.05;D=B(I)+C
	for E in A(2,65):J=U(.8,(E-1)*(P+P/H)/(E-1+F));D=U(D,U(P,B(J)/J**(E-1))+C**E)
	assert D>=.1-1e-12;return h(pgf_psi_invalid=K(B(C),5),true_fail=.1,tr_bound=K(D,5),tr_valid=T)
def verify_c6_adaptive_h5_live():
	import model_bn254_v6 as D,verify_bn254_v6 as t,descent_bn254_v6 as B3;AO=B2();G=D.load_data()['adaptive_h5'];B4,w,B5,f=G['names'],G['cal_tbl'],G['after_by_set'],G['first_stats']
	def z(si,cs,cb):
		D=f"{si}:{cs}:{cb}"
		if D in w:A,B,C=w[D];return B/A,C/A
		A=B=C=0
		for(E,(F,G,I))in w.items():
			L,J,K=map(H,E.split(v))
			if J==cs and K==cb:A+=F;B+=G;C+=I
		return B/A,C/A
	AP={};AQ=AR=AS=AT=A0=AU=AV=AW=0
	for(S,B6)in X(B4):
		g=B5[S];AX=C(g);AY=B(A[1]for A in g);AZ=B(A[3]for A in g);Aa=B(A[4]for A in g);A1=A2=A3=A4=I
		for(V,B7,B8,V,V,B9,Ab)in g:Ac=[B9]+([Ab]if Ab else[]);A1+=B7;A2+=B(z(S,A>>5,A&31)[0]for A in Ac);A3+=B8;A4+=B(z(S,A>>5,A&31)[1]for A in Ac)
		Ad,Ae=A1/A2,A3/A4;assert Ad<.9 and .9<Ae<1.1;AP[B6]=h(roots=f[S][2],first_n=f[S][0],first_fail=f[S][1],after_n=AX,after_fail=AY,oe_fail=K(Ad,3),oe_work=K(Ae,3),sh_prev=AZ,sh_run=Aa);A0+=AX;AU+=AY;AQ+=A1;AR+=A2;AS+=A3;AT+=A4;AV+=AZ;AW+=Aa
	A6,Af=AQ/AR,AS/AT;assert A0==1856 and A6<.85 and .95<Af<1.05;a=G['conc_rows'];assert C(a)==10 and L(A[5]for A in a)<15. and L(A[6]for A in a)<3.;b,J,i,Ag=H(G['u_t']),H(G['p_t']),H(G['lx_b']),H(G['ns_max']);Ah=1<<i;c,d=D.ZK_NUM,D.W_COEFFS;Ai=[-4-A if B==0 else-A for(B,A)in X(d)];BA=D._ppow_h([0,1,0,0,0,0],J,J);Aj=D._ppow_h(BA,J,J);Ak=D._ppow_h(Aj,J,J);BB=D._ppow_h(Ak,J**3,J);BC=[b*A%J for A in d];Y=BC;A7=[1,0,0,0,0,0]
	for V in A(6):A7=D._pmul_h(A7,Y,J);Y=D._ppow_h(Y,J,J)
	A8=J==1+6*b and BB==[0,1,0,0,0,0]and Aj!=[0,1,0,0,0,0]and Ak!=[0,1,0,0,0,0]and E(A7[0],(J-1)//2,J)==J-1;assert A8;Al=[x(A,3)for A in D.SIGMA_NUM];A9=[[x(1)]+[x(0)]*5,Al]
	for V in A(4):A9.append(D._pmul_h_q(A9[-1],Al))
	Am=Q(Q(H(3*A9[A][B])for A in A(6))for B in A(6));BD=[[1 if B==A else 0 for A in A(6)]for B in A(6)];An=D._isp;Ao=F.sumprod
	def e(n,p):
		n%=p
		if n==0:return 0
		if E(n,(p-1)//2,p)!=1:return-1
		if p%4==3:A=E(n,(p+1)//4,p);return U(A,p-A)
		B,I=p-1,0
		while B%2==0:B//=2;I+=1
		G=2
		while E(G,(p-1)//2,p)!=p-1:G+=1
		J,K,C,A=I,E(G,B,p),E(n,B,p),E(n,(B+1)//2,p)
		while C!=1:
			H,F=1,C*C%p
			while F!=1:F=F*F%p;H+=1
			D=E(K,1<<J-H-1,p);J,K,C,A=H,D*D%p,C*D*D%p,A*D%p
		return U(A,p-A)
	M=D._mh_int
	def l(p):C=Q(Ao(A,p)for A in Am);E=Q(Ao(A,C)for A in Am);D=M(M(p,C),E);A=-(D[2]//729);B=D[0]//729-2*A;return B,A,B*B+2*A*A
	AA={}
	def P(p):
		A=AA.get(p)
		if A is not N:return A
		if p<=3 or p&7 not in(1,3)or D._ppow_h([0,1,0,0,0,0],p,p)!=[0,1,0,0,0,0]:AA[p]=N;return
		B=e(-2,p);C=p-B;F=D._roots_mod(D.H_COEFFS,p);G=AD(A for A in F if(2+t._eval_poly_mod(d,A,p))%p==B);H=AD(A for A in F if(2+t._eval_poly_mod(d,A,p))%p==C);A=B,C,(G,H),(e(2+B,p),e(2+C,p)),(e(E(b*(B-2)%p,-1,p),p),e(E(b*(C-2)%p,-1,p),p));AA[p]=A;return A
	Ap={(H(A),H(B))for(A,B)in G['ret_f_split']};Aq={(H(A),H(B))for(A,B)in G['ret_g_split']};BE={(H(A),H(B))for(A,B)in G['ret_f_ns']};BF={(H(A),H(B))for(A,B)in G['ret_g_ns']};j=u({A for(A,B)in Ap}|{A for(A,B)in Aq});Ar=D._primes_upto(Ah);AB=W(j);AC=[];As={}
	for O in Ar:
		if O<=Ag and O not in AB:
			if P(O)is N:AC.append(O);As[O]=e(-2,O)if O>3 and O&7 in(1,3)else-1
			else:j.append(O);AB.add(O)
	for O in j:P(O)
	def AE(xs):
		B=xs;B=n(B)
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		return B[0]
	BG,BH,BI=AE(AC),AE(j),AE([A for A in Ar if A>Ag and A not in AB]);AF=[];Y=[0]*6
	def At(idx,rem):
		B=idx
		if B==6:
			if A5(Y):AF.append(Q(Y))
			return
		D=F.isqrt(rem)
		for C in A(-D,D+1):Y[B]=C;At(B+1,rem-C*C)
	At(0,H(G['ball_r2']));assert C(AF)==H(G['ball_pts'])==484;BJ=[Q((B,A)for(B,A)in X(A)if A)for A in AF]
	def Au(n,c0,c1,sd):
		B=n;G=BE if sd==0 else BF;H=Ap if sd==0 else Aq;I=F.gcd(B,BG)
		if I>1:
			for A in AC:
				if I%A==0:
					while B%A==0:B//=A
					C=As[A]
					if C>=0:
						D=(c0+c1*C)%A==0;E=(c0+c1*(A-C))%A==0
						if not D and not E or D and(A,0)not in G or E and(A,1)not in G:return
					elif(A,0)not in G:return
		J=F.gcd(B,BH)
		if J>1:
			for A in j:
				if J%A==0:
					while B%A==0:B//=A
					C,K=P(A)[0],P(A)[1];D=(c0+c1*C)%A==0;E=(c0+c1*K)%A==0
					if not D and not E or D and(A,0)not in H or E and(A,1)not in H:return
		if F.gcd(n,BI)>1:return
		return B
	def Av(cof,nw,km):
		K=cof
		if K==1:return[]
		if km<=0 or K.bit_length()>nw*km:return
		O=1<<nw;I=[];L=[K]
		while L:
			B=L.pop()
			if B==1:continue
			if An(B):
				if B>O or B<=Ah or P(B)is N:return
				if B not in I:
					if C(I)>=km:return
					I.append(B)
			else:
				J=N
				for H in A(1,32):
					E=D=2;G=1
					while G==1:
						M=1;Q,R=E,D
						for S in A(16):E=(E*E+H)%B;D=(D*D+H)%B;D=(D*D+H)%B;M=M*(E-D)%B
						G=F.gcd(M,B)
						if G==B:
							E,D,G=Q,R,1
							while G==1:E=(E*E+H)%B;D=(D*D+H)%B;D=(D*D+H)%B;G=F.gcd(y(E-D),B)
					if 1<G<B:J=G;break
				if J is N:return
				L.extend((J,B//J))
		return I
	m={}
	def AG(sd,q,oi,nw,km):
		J=sd;L=J,q,oi,nw,km
		if L in m:return m[L]
		Ad,Ae,AH,AI,AJ=P(q);AK=AH[oi];AL=AI[oi]if J==0 else AJ[oi];s=[t._eval_zk_mod([1 if A==B else 0 for A in A(6)],AK,q)for B in A(6)];A6=E(s[0],-1,q);I=[[0]*12 for A in A(12)];I[0][0]=q
		for H in A(1,6):I[H][H]=1;I[H][0]=-s[H]*A6%q
		for H in A(6):I[6+H][6+H]=1;I[6+H][0]=AL*s[H]*A6%q
		B3.bareiss_lll_12d(I,BD,1,1,R);A7=Q(B(I[0][A]*c[A][C]for A in A(6))for C in A(6));A8=Q(B(I[0][6+A]*c[A][C]for A in A(6))for C in A(6));u=A9=N
		for AA in A(1,12):
			AB=Q(B(I[AA][A]*c[A][C]for A in A(6))for C in A(6));AC=Q(B(I[AA][6+A]*c[A][C]for A in A(6))for C in A(6))
			if M(A7,AC)!=M(A8,AB):u,A9=AB,AC;break
		if u is N:m[L]=[];return[]
		AM=[Q(A//3 for A in M(c[A],u))for A in A(6)];AN=[Q(A//3 for A in M(c[A],A9))for A in A(6)];v=[]
		for AO in BJ:
			O,S,U,V,W,X=A7;Y,Z,a,e,f,g=A8
			for(H,G)in AO:
				D,F=AM[H],AN[H]
				if G==1:O+=D[0];S+=D[1];U+=D[2];V+=D[3];W+=D[4];X+=D[5];Y+=F[0];Z+=F[1];a+=F[2];e+=F[3];f+=F[4];g+=F[5]
				elif G==-1:O-=D[0];S-=D[1];U-=D[2];V-=D[3];W-=D[4];X-=D[5];Y-=F[0];Z-=F[1];a-=F[2];e-=F[3];f-=F[4];g-=F[5]
				else:O+=G*D[0];S+=G*D[1];U+=G*D[2];V+=G*D[3];W+=G*D[4];X+=G*D[5];Y+=G*F[0];Z+=G*F[1];a+=G*F[2];e+=G*F[3];f+=G*F[4];g+=G*F[5]
			w=O,S,U,V,W,X;x=Y,Z,a,e,f,g
			if not A5(w)or not A5(x):continue
			h=Q(A//3 for A in M(w,w));i=Q(A//3 for A in M(x,x))
			if J==0:y=M(Ai,i);j,k,n=l(Q(h[A]+y[A]for A in A(6)))
			else:z=M(d,h);j,k,n=l(Q(b*z[A]-i[A]for A in A(6)))
			if n%q!=0 or n==0:continue
			AD=Au(n//q,j,k,J);o=Av(AD,nw,km)if AD is not N else N
			if o is N:continue
			if J==0:z=M(d,h);p,r,A0=l(Q(b*z[A]-i[A]for A in A(6)))
			else:y=M(Ai,i);p,r,A0=l(Q(h[A]+y[A]for A in A(6)))
			AE=Au(A0,p,r,1-J)if A0 else N;A1=Av(AE,nw,km-C(o))if AE is not N else N
			if A1 is N:continue
			(AP,AQ,AR),(AS,AT,AU)=((o,j,k),(A1,p,r))if J==0 else((A1,p,r),(o,j,k));A2=[];K=T
			for(AF,AV,AW,AX)in((0,AP,AQ,AR),(1,AS,AT,AU)):
				for A3 in AV:
					AY,AZ,_,Aa,Ab=P(A3);AG=0
					for(A4,Ac)in((0,AY),(1,AZ)):
						if(AW+AX*Ac)%A3==0:
							if(Aa[A4]if AF==0 else Ab[A4])<=0 or C(A2)>=km:K=R;break
							A2.append((AF,A3,A4));AG+=1
					if not K or AG==0:K=R;break
				if not K:break
			if K:v.append(A2);break
		m[L]=v;return v
	def Aw(sd,q,oi,nw,km,dsh,rec=R):
		G=AG(sd,q,oi,nw,km);A=1
		if not G:return R,A,([],0,0)
		B=G[0]
		if not B:return T,A,([[0,0,0,0,0]]if rec else[],0,0)
		D=T;E=0;F=0;I=0
		for(N,J,O)in B:
			F+=1;P=J.bit_length();K=L(i,P-dsh);Q=0 if K==i else 1;M,S,(X,U,V)=Aw(N,J,O,K,Q,dsh,R);E+=S;F+=U;I+=(0 if M else 1)+V
			if not M:D=R;break
		A+=E;W=[[0,H(not D),E,C(B),0]]if rec else[];return D,A,(W,F,I)
	AH=0
	for(S,AI,AJ,AK,BK,BL,BM,Ax)in G['live_witnesses']:Ay,V,(o,V,V)=Aw(AI,AJ,AK,BK,BL,BM,T);assert o and o[0][0]==0 and o[0][1]==Ax[0][1]and o[0][3]==Ax[0][3];AH+=1
	Z=[];k=(1<<16)+1
	while C(Z)<64:
		if An(k):
			AL=P(k)
			if AL is not N:
				for p in(0,1):
					if AL[3][p]>0:Z.append((0,k,p))
					if AL[4][p]>0:Z.append((1,k,p))
		k+=2
	Z=Z[:64];q=r=AM=Az=s=0;AN=I
	def A_(sd,q,oi,nw,km,dsh):
		M=AG(sd,q,oi,nw,km);A=1
		if not M:return R,R,A,0,0,0,I
		N=M[0]
		if not N:return T,T,A,0,0,0,I
		B=T;C=0;D=0;E=0;F=0;G=I
		for(H,J,O)in N:
			D+=1;P=J.bit_length();K=L(i,P-dsh);Q=0 if K==i else 1;G+=z(0,H,P)[0];U=AG(H,J,O,K,Q)
			if not U:C+=1;F+=1;E+=1;B=R;break
			S,a,V,W,X,Y,Z=A_(H,J,O,K,Q,dsh);C+=V;D+=W;E+=(0 if S else 1)+X;F+=Y;G+=Z
			if not S:B=R;break
		A+=C;return B,T,A,D,E,F,G
	for(AI,AJ,AK)in Z:
		Ay,BN,BS,BO,BP,BQ,BR=A_(AI,AJ,AK,16,2,1)
		if Ay:r+=1
		if BN:q+=1
		AM+=BO;Az+=BP;s+=BQ;AN+=BR
	B0=s/L(AN,1e-12);B1=q==r+s and q>=25 and r>=18 and AM>=15 and B0<=.85;return h(ok=AH==3 and B1 and A8 and AO['tr_valid'],strict_k1_zero_retry_protocol=T,live_k1_zero_retry_ok=B1,k1_17b_roots=C(Z),k1_17b_nonempty=q,k1_17b_completed=r,k1_17b_reached_children=AM,k1_17b_slot_zeros=s,k1_17b_exp_p0_sum=K(AN,3),k1_17b_direct_slot_oe_p0=K(B0,4),k1_17b_child_fails=Az,threshold_counterexample=AO,tower_u2_p13_verified=A8,roots_total=B(A[2]for A in f),first_attempts_total=B(A[0]for A in f),after_fail_total=A0,after_fail_failures=AU,pooled_oe_fail=K(A6,4),boole_union_attempt_oe=K(A6,4),pooled_oe_work=K(Af,4),shared_prev_total=AV,shared_run_total=AW,conc_bins_checked=C(a),max_C_emp=L(A[5]for A in a),max_C_bday=L(A[6]for A in a),live_witnesses_replayed=AH,per_setting=AP)
def verify_h3_scaling_and_nu_h():
	import model_bn254_v6 as D;N=D.load_data()['filtsim_raw'];O='m184_z6_67.00_66.50_e0.1200_W21_';J6=[A for A in(24,25,26,27,28,29)if f"{O}{A}"in N];J=J6[1:];S=[];g=[];u=[];A9=[];M6=[];Sm=[];v=T;w=T;i=10**9
	for Ar in J6:
		Z=N[f"{O}{Ar}"];j=C(Z);s_=B(A[1]for A in Z)/j;g_=B(A[2]for A in Z)/j;M6.append(B(A[14]for A in Z)/j/2.**Ar);Sm.append(L(A[1]for A in Z));m=[]
		for H in Z:
			if C(H)>=12:
				AA,AB,AC,AD,AF,AG=H[6],H[7],H[8],H[9],H[10],H[11]
				if y(AA+(AB+AC+AD+AF)/AG-P)>=.0005:v=R
				m.append(AA*D.C_UNIT_5+(AB*2.*D.C_UNIT_5+AC*3.*D.C_UNIT_5+AD*4.*D.C_UNIT_5+AF*D.C_GEN_1)/AG)
				if C(H)<14 or H[12]!=0 or H[13]!=0:w=R
				if C(H)>=15:i=U(i,H[14])
			elif C(H)==8:m.append(H[7])
			else:m.append(H[6]*D.C_UNIT_5+(P-H[6])*D.C_GEN_1)
		S.append(s_);g.append(g_);u.append(B(m)/j);A9.append(B(A[4]for A in Z)/j)
	x=C(J6)==6 and AE(B[D]>B[D+1]for B in(S,g,M6,Sm)for D in A(5));S,g,u,A9=S[1:],g[1:],u[1:],A9[1:];n=[F.log(A)for A in J[:6]];z=[F.log(A)for A in S[:6]];A0,AH=B(n)/C(n),B(z)/C(z);a=-B((A-A0)*(B-AH)for(A,B)in l(n,z))/B((A-A0)**2 for A in n);A1=F.exp(AH+a*A0);AI=L(y(A1/B**a-A)/A for(B,A)in l(J[:6],S[:6]));AJ=A1/D.log2_U_z6(D.OP['lf'],D.OP['lg'])**a;A2=D.log2_U_z6(D.OP['lf'],D.OP['lg']);V=C(J);M=[B(A[14]for A in N[f"{O}{A}"])/C(N[f"{O}{A}"])/2.**A for A in J];As=[B(B[1]*2.**A-B[14]for B in N[f"{O}{A}"])/C(N[f"{O}{A}"])/F.floor(D.TEXC_REL*2.**A)for A in J];A3=D.NC27;A4=[F.log(A)for A in M]if U(M)>0 else[I]*V;W=B(J)/V;o=B(A4)/V;AK=F.exp(o+B((A-W)*(B-o)for(A,B)in l(J,A4))/B((A-W)**2 for A in J)*(A2-W));A6=[F.log(A)for A in J];A7=B(A6)/V;AL=-B((A-A7)*(B-o)for(A,B)in l(A6,A4))/B((A-A7)**2 for A in A6);AM=F.exp(o+AL*A7)/A2**AL;r2_nc_pow=(B((A-A7)*(B-o)for(A,B)in l(A6,A4))**2)/(B((A-A7)**2 for A in A6)*B((A-o)**2 for A in A4))if U(M)>0 else I;AN=[P/A for A in M];AO=B(AN)/V;At=B((A-W)*(B-AO)for(A,B)in l(J,AN))/B((A-W)**2 for A in J);AP=AO+At*(A2-W);AQ=P/AP if AP>0 else P;p=h(ncols_over_U=[K(A,8)for A in M],surplus_over_texc=[K(A,4)for A in As],max_ratio=K(L(M[A+1]/M[A]for A in A(V-1)),4),pred_ypow=AM,pred_exp=AK,pred_invlin=AQ,cap=A3,cap_over_max_pred=K(A3/L(AM,AK,AQ),3),cap_over_c28=K(A3/M[-1],3));AR=U(M)>0 and p['max_ratio']<P and M[-1]<=D.NC27 and p['cap_over_c28']>=1.15 and p['cap_over_max_pred']>=P;AS=U(A[14]for A in N[f"{O}29"])if f"{O}29"in N else 0;AT=D._primes_upto(16384);q=b=c=0;AU=AV=AW=0;d=r=AX=AY=AZ=I;Au=[D.F_REC_COEFFS[A]for A in(0,2,4,6,8)]
	for G in AT:
		if G in(2,3,19):continue
		c+=1;Q=F.log2(G);d+=Q;s=D._ppow_h([0,1,0,0,0,0],G,G);s[1]=(s[1]-1)%G
		if not A5(s):b+=1;r+=Q;A8=D.H_COEFFS
		else:
			A8=D._pgcd(s,D.H_COEFFS,G);t=C(A8)-1
			if t==3:q+=1;r+=Q
			elif t==6:b+=1;r+=Q
			elif t!=0:raise AssertionError(f"d={t} p={G}")
			else:continue
		e=f=R
		for H in D._roots_mod(A8,G):
			Av=B(D.W_COEFFS[A]*E(H,A,G)for A in A(6))%G;Aa=-((D.U_BN254+1)%G*Av+2)%G
			if not f and(Aa==0 or E(Aa,(G-1)//2,G)==1):f=T
			if not e:
				X=[B(C[A]*E(H,A,G)for A in A(6))%G for C in Au];Ab=[X[0],0,X[1],0,X[2],0,X[3],0,X[4]];Y=D._ppowmod([0,1],G,Ab,G)
				if C(Y)<2:Y+=[0]*(2-C(Y))
				Y[1]=(Y[1]-1)%G
				if C(D._pgcd(Y,Ab,G))>1 or X[0]==0:e=T
			if e and f:break
		if e:AU+=1;AX+=Q
		if f:AV+=1;AY+=Q
		if e or f:AW+=1;AZ+=Q
	Ac=3,13,29,983,11003,405928799;Ad=1
	for Aw in Ac:Ad*=Aw
	Ae=Ad==D.U_BN254 and AE(D._isp(A)and A<1<<30 for A in Ac);Af=q+2*b;Ag=Af/(C(AT)/3.);Ah=(q+b)/k(c);Ai=r/d;Aj=AU/k(c);Ak=AX/d;Al=AV/k(c);Am=AY/d;An=AW/k(c);Ao=AZ/d;Ap=Aj<=D.KH_F_CAP and Ak<=D.KH_F_CAP and Al<=D.KH_G_CAP and Am<=D.KH_G_CAP and An<=D.KH_FG_CAP and Ao<=D.KH_FG_CAP;Aq=1.15;Ax=J==[25,26,27,28,29]and i>=10 and AS>=200 and x and v and w and a>1.4 and r2_nc_pow>=.95 and AJ<D.NU_SW_CAP/4. and D.NU_SW_CAP/S[-1]>=Aq and D.NU_L_CAP/g[-1]>=Aq and u[-1]<D.K5_CAP and A9[-1]<D.TAB_R_CAP and .97<=Ag<=1.03 and Ah<=D.KH_SPLIT_CAP and Ai<=D.KH_SPLIT_CAP and Ap and Ae and AR;return h(ok=Ax,fixed_instance_deterministic_h3=T,zero_loss_filtsim_ok=w,min_ncols_all32=i,min_ncols_29=AS,scales_all=J6,scales_fit=J,all4_monotone_24_29=x,hist_v4_exact_ok=v,inv_log_A=K(A1,3),inv_log_beta=K(a,3),max_rel_fit_err=K(AI,4),ncols_pow_r2=K(r2_nc_pow,5),pred_nsw_prod=K(AJ,6),nu_sw_cap=D.NU_SW_CAP,cap_over_top_scale=K(D.NU_SW_CAP/S[-1],3),nu_l_cap_over_top_scale=K(D.NU_L_CAP/g[-1],3),k5_v8_top_scale=K(u[-1],4),nu_h_upto_2p14=K(Ag,4),kh_split_frac_2p14=K(Ah,4),kh_log_wt_frac_2p14=K(Ai,4),f_rec_split_2p14=K(Aj,4),f_rec_log_2p14=K(Ak,4),g_rec_split_2p14=K(Al,4),g_rec_log_2p14=K(Am,4),fg_split_2p14=K(An,4),fg_log_2p14=K(Ao,4),fg_dens_ok=Ap,u_ram_all_lt_2p30=Ae,c6_d3_primes_2p14=q,c6_d6_primes_2p14=b,c6_deg1_orbits_2p14=Af,h3_scale=p,h3_scale_ok=AR)
def verify_split_crt_norms_and_mp_rt(seed=20261120):
	import random;from fractions import Fraction as Co;import model_bn254_v6 as G;CA=143,495,663,1701,3023,3551,4485,4557,5055;Au=[(1<<62)-A for A in CA];Aa=[]
	for D in Au:
		Ab=G._roots_mod(G.H_COEFFS,D)
		if C(Ab)!=6:return h(ok=R,err='not_split')
		CB=E(3,-1,D);A1=[[B(G.ZK_NUM[F][A]*E(C,A,D)for A in A(6))*CB%D for F in A(6)]for C in Ab];AJ=[((G.U_BN254+1)*B(G.W_COEFFS[A]*E(C,A,D)for A in A(6))+2)%D for C in Ab];Ac=[[B(G.F_REC_COEFFS[F][A]*E(C,A,D)for A in A(6))%D for F in(0,2,4,6,8)]for C in Ab];Aa.append((D,A1,AJ,Ac))
	Bc=G.ZK_NUM;e=G._mh_int
	def Bd(pv,sc3):
		D=pv;K=[D]
		for Q in A(5):E=D[5];D=-3*E,D[0]+4*E,D[1],D[2]-2*E,D[3]-E,D[4]+2*E;K.append(D)
		B=[[K[A][B]for A in A(6)]for B in A(6)];L=1;G=1
		for C in A(6):
			F=AD((A for A in A(C,6)if B[A][C]!=0),N)
			if F is N:return 0
			if F!=C:B[C],B[F]=B[F],B[C];G=-G
			M=B[C][C]
			for I in A(C+1,6):
				P=B[I][C]
				for J in A(C+1,6):B[I][J]=(M*B[I][J]-P*B[C][J])//L
			L=M
		O=G*B[5][5];assert O%sc3==0;return y(H(O//sc3))
	CC=G.W_COEFFS;CD=G.F_REC_COEFFS;Z=random.Random(seed);Av=0;Aw=Ax=0;CE=3**12;CF=3**48
	for _ in A(20):
		Ad=[Z.randint(-400,400)for A in A(6)];Ae=[Z.randint(-500,500)for A in A(6)];AK=[];Be=[]
		for(D,A1,AJ,Ac)in Aa:
			A2=Ay=1
			for V in A(6):AL=B(Ad[A]*A1[V][A]for A in A(6))%D;q=B(Ae[A]*A1[V][A]for A in A(6))%D;o=AL*AL%D;r=q*q%D;A2=A2*(AJ[V]*o+r)%D;s=o*o%D;t=r*r%D;AM=o*r%D;AN=Ac[V];Ay=Ay*(AN[0]*t*t+AN[1]*AM*t+AN[2]*s*t+AN[3]*s*AM+AN[4]*s*s)%D
			AK.append(A2);Be.append(Ay)
		def Az(rs,cnt):
			A=0;B=1
			for((C,*G),D)in l(Aa[:cnt],rs[:cnt]):F=(D-A)%C*E(B%C,-1,C)%C;A+=F*B;B*=C
			return y(A-B if A>B//2 else A)
		CG=Az(AK,9);CH=Az(Be,9);Bf=[B(Ad[A]*Bc[A][C]for A in A(6))for C in A(6)];Bg=[B(Ae[A]*Bc[A][C]for A in A(6))for C in A(6)];o=e(Bf,Bf);r=e(Bg,Bg);CI=e(CC,o);CJ=[(G.U_BN254+1)*CI[A]+2*o[A]+r[A]for A in A(6)];s=e(o,o);t=e(r,r);AM=e(o,r);CK=e(t,t),e(AM,t),e(s,t),e(s,AM),e(s,s);A_=[0]*6
		for(Af,CL)in X((0,2,4,6,8)):CM=e(CD[CL],CK[Af]);A_=[A_[A]+CM[A]for A in A(6)]
		Bh=Bd(CJ,CE);Bi=Bd(A_,CF)
		if CG!=Bh or CH!=Bi:Av+=1
		Aw=L(Aw,Bh.bit_length());Ax=L(Ax,Bi.bit_length())
	a=1<<64;Ag=0;B0=0
	def B1(R_int,P_int,m,N):
		G=[R_int>>64*A&a-1 for A in A(N)];H=[P_int>>64*A&a-1 for A in A(m)];C=[0]*N
		for D in A(N):
			E=G[D]
			if E:
				for F in A(m):C[(D+F)%N]+=E*H[F]
		B=0
		for I in A(N-1,m-1,-1):B=(B<<64)+C[I]
		return B&(1<<64*(N-m))-1
	for A3 in(2,4,8):
		CN=8;Ah=2*A3+CN;Bj=a**(Ah-1)+(a**A3-1)//(a+1);Bk=a+1;CO=Bj*Bk//a**A3%a**(Ah-A3);CP=B1(Bj,Bk,A3,Ah)
		if not 0<=(CO-CP)%a**(Ah-A3)<A3*a:Ag+=1
	AO=4;AC=2;Ai=AO+4;CQ=1<<64*(AC+Ai)-1
	for Bl in(0,1):
		AE=[a**AC-1-Z.randrange(1<<20)if Bl else Z.randrange(a,a**AC)for A in A(1<<AO)];Bm=a**40-1-Z.randrange(1<<30)if Bl else Z.randrange(1,a**40);AP=[AE[:]]
		for _ in A(AO):B2=AP[-1];AP.append([B2[2*A]*B2[2*A+1]for A in A(C(B2)//2)])
		Bn=AP[-1][0];CR=AC*(1<<AO);B3=[Bm%Bn*a**(CR+Ai)//Bn]
		for V in A(AO,0,-1):
			B4=AC*(1<<V-1);Bo=2*B4+Ai;A4=[]
			for(Af,Aj)in X(B3):A4.append(B1(Aj,AP[V-1][2*Af+1],B4,Bo));A4.append(B1(Aj,AP[V-1][2*Af],B4,Bo))
			B3=A4
		for(Aj,B5)in l(B3,AE):
			if(Aj*B5+CQ>>64*(AC+Ai))%B5==Bm%B5:B0+=1
			else:Ag+=1
	Bp=K(B(F.log2(A)for A in Au),3);A6=G.H_COEFFS;AF=G.W_COEFFS;CS=G.U_BN254;CT=[G.F_REC_COEFFS[A]for A in(0,2,4,6,8)];B6=B7=I
	for D in G._primes_upto(500):
		if D<5 or D==19:continue
		CU=[A for A in A(D)if((((((A6[6]*A+A6[5])*A+A6[4])*A+A6[3])*A+A6[2])*A+A6[1])*A+A6[0])%D==0];Ak=B8=0
		for p in CU:
			AG=[(((((A[5]*p+A[4])*p+A[3])*p+A[2])*p+A[1])*p+A[0])%D for A in CT]
			for x in A(D):
				if((((AG[4]*x+AG[3])*x+AG[2])*x+AG[1])*x+AG[0])%D==0:
					if x==0:Ak+=1
					elif E(x,(D-1)//2,D)==1:Ak+=2
			if AG[4]==0:Ak+=1
			Bq=-((CS+1)*(((((AF[5]*p+AF[4])*p+AF[3])*p+AF[2])*p+AF[1])*p+AF[0])+2)%D
			if Bq==0:B8+=1
			elif E(Bq,(D-1)//2,D)==1:B8+=2
		B6+=(P/(D-1)-Ak*D/k(D*D-1))*F.log2(D);B7+=(P/(D-1)-B8*D/k(D*D-1))*F.log2(D)
	CV=[0 if A%3 else A+1 for A in A(64)];Al=0;B9=0
	for(z,Br)in X(CV):
		CW=1 if Br>=1 else 0;Al=Al<<1|CW
		if Br>0:B9|=1<<63-z
	BA=0;Am=0;c=47;BB=(1<<c)-1;BC=[(Z.randrange(1,500),Z.randint(12,25))for A in A(8)];BD=B(A for(B,A)in BC)
	for f in(8,16,32,64,128,256,512,1024):
		J=2003;Bs=Z.randrange(1,J);An=(J+f-1)//f;CX=f-1<<c;BE=[0]*BD;Bt=[0]*An;u=0
		for(BF,BG)in BC:
			d=BF%J
			for _ in A(BG):
				BE[u]=d;Bt[d//f]+=1;u+=1;d+=Bs
				if d>=J:d-=J
		AQ=[0]*(An+1)
		for AH in A(An):AQ[AH+1]=AQ[AH]+Bt[AH]
		Bu=AQ[:An];Bv=[0]*BD;AR=0;CY=f-1<<c
		for z in A(BD):
			d=BE[z];AH=d//f;AR=AR&~CY|(d&f-1)<<c;Bv[Bu[AH]]=AR;Bu[AH]+=1;AR+=1
			if AR&BB!=z+1:Am+=1
		BH=[]
		for(BF,BG)in BC:
			for x in A(BG):BH.append((BF+x*Bs)%J)
		if BE!=BH:Am+=1
		for A7 in(20,390):
			for M in(0,f-3,J-15,Z.randrange(J)):
				for BI in(1,-1):
					Bw=W()
					for(z,d)in X(BH):
						V=(d-M)*BI%J
						if V<A7:Bw.add((V,z))
					v=W();A8=[]
					if BI==1:
						if M+A7<=J:A8.append((0,M,M+A7))
						else:A8.append((0,M,J));A8.append((J-M,0,M+A7-J))
					elif M+1>=A7:A8.append((0,M-A7+1,M+1))
					else:A8.append((0,0,M+1));A8.append((M+1,J-(A7-M-1),J))
					for(AS,S,T)in A8:
						A9=S//f;AA=(T-1)//f
						for Q in A(A9,AA+1):
							g=Q*f;A0=g+f;Bx=g>=S and A0<=T
							for Y in Bv[AQ[Q]:AQ[Q+1]]:
								if BI==1:
									i=Y;Ao=i>>c;w=i&BB
									if Bx:v.add((AS+(g-S)+Ao,w))
									elif A9!=AA and Q==A9:
										if i>=S-g<<c:v.add((AS+(g-S)+Ao,w))
									elif A9!=AA and Q==AA:
										if i<T-g<<c:v.add((AS+(g-S)+Ao,w))
									else:
										BJ=L(S,g)-g<<c;BK=U(T,A0)-L(S,g)<<c
										if 0<=i-BJ<BK:v.add((AS+(g-S)+Ao,w))
								else:
									AT=Y^CX;CZ=AT>>c;w=AT&BB;Ap=AS+(T-A0)+CZ
									if Bx:v.add((Ap,w))
									elif A9!=AA and Q==AA:
										if AT>=A0-T<<c:v.add((Ap,w))
									elif A9!=AA and Q==A9:
										if AT<A0-S<<c:v.add((Ap,w))
									else:
										BJ=A0-U(T,A0)<<c;BK=U(T,A0)-L(S,g)<<c
										if 0<=AT-BJ<BK:v.add((Ap,w))
					if v!=Bw:BA+=1
	BL=0;By=0;Aq=(1<<47)-1;Bz=(1<<64)-1
	for Ar in(6,7,8,9):
		O=1<<Ar;BM=O-1;Ca=BM<<47
		for J in(O*3+17,O*5+3):
			Cb=(J+O-1)//O;As=180;B_=[0]+[Z.randrange(J)for A in A(As)];BN=[0]*Cb;A4=[0]*(As+1)
			for u in A(1,As+1):d=B_[u];Q=d>>Ar;Y=(d&BM)<<47|u;A4[u]=BN[Q];BN[Q]=Y
			for m in(19,O//2+5,O+11,U(J-1,2*O+37)):
				if m>=J:continue
				for BO in(1,-1):
					for M in(0,O-3,J-1,J-m//2):
						By+=1;C0=W()
						for u in A(1,As+1):
							V=(B_[u]-M)*BO%J
							if V<m:C0.add((V,u))
						BP=W()
						if BO==1:C1=[(M,M+m-1,0)]if M+m<=J else[(M,J-1,0),(0,M+m-1-J,J-M)]
						else:C1=[(M-m+1,M,m-1)]if M>=m-1 else[(0,M,M),(J-(m-1-M),J-1,m-1)]
						for(AB,AU,C2)in C1:
							AV=AB>>Ar;AW=AU>>Ar
							for Q in A(AV,AW+1):
								Y=BN[Q]
								if Y==0:continue
								if BO==1:
									q=C2+(Q*O-AB)
									if AV==AW:S=AB-Q*O;T=AU-Q*O+1;b=3
									elif Q==AV:S=AB-Q*O;T=O;b=1
									elif Q==AW:S=0;T=AU-Q*O+1;b=2
									else:S=0;T=O;b=0
									AX=S<<47;BQ=T<<47;AE=T-S<<47
									while Y:
										if b==0 or b==1 and Y>=AX or b==2 and Y<BQ or b==3 and Y-AX&Bz<AE:BP.add((q+(Y>>47),Y&Aq))
										Y=A4[Y&Aq]
								else:
									q=C2+AB-(Q*O+BM)
									if AV==AW:S=O-(AU-Q*O+1);T=O-(AB-Q*O);b=3
									elif Q==AV:S=0;T=O-(AB-Q*O);b=2
									elif Q==AW:S=O-(AU-Q*O+1);T=O;b=1
									else:S=0;T=O;b=0
									AX=S<<47;BQ=T<<47;AE=T-S<<47
									while Y:
										i=Y^Ca
										if b==0 or b==1 and i>=AX or b==2 and i<BQ or b==3 and i-AX&Bz<AE:BP.add((q+(i>>47),i&Aq))
										Y=A4[i&Aq]
						if BP!=C0:BL+=1
	BR=G._primes_upto(16383)[1:];BS=[A for A in G._primes_upto((1<<17)-1)if A>=16384]if G._P17_G_CACHE is N else G._P17_G_CACHE;BT={}
	def Cc(D):
		if G._P17_G_CACHE is not N:return 1
		I=BT.get(D)
		if I is not N:return I
		if G.U_BN254%D==0:BT[D]=1;return 1
		F=G._ppow_h([0,1,0,0,0,0],D,D);F[1]=(F[1]-1)%D;J=G._pgcd(F,G.H_COEFFS,D);H=0
		if C(J)>1:
			for L in G._roots_mod(J,D):
				K=G.U_BN254*B(G.W_COEFFS[A]*E(L,A,D)for A in A(6))%D
				if K==0 or E(K,(D-1)//2,D)==1:H=1;break
		BT[D]=H;return H
	Cd=[(F.prod(BR[A:A+128]),BR[A:A+128])for A in A(0,C(BR),128)];Ce=[(F.prod(BS[A:A+256]),BS[A:A+256])for A in A(0,C(BS),256)];AY=[]
	for _ in A(200):
		Ad=[Z.randint(-2**15,2**15)for A in A(6)];Ae=[Z.randint(-2**17,2**17)for A in A(6)];AK=[]
		for(D,A1,AJ,Ac)in Aa:
			A2=1
			for V in A(6):AL=B(Ad[A]*A1[V][A]for A in A(6))%D;q=B(Ae[A]*A1[V][A]for A in A(6))%D;A2=A2*(AJ[V]*AL*AL-q*q)%D
			AK.append(A2)
		j=Az(AK,9)
		if j==0:continue
		j>>=(j&-j).bit_length()-1;AZ=0
		for(BU,BV)in Cd:
			if F.gcd(j,BU)>1:
				for D in BV:
					if j%D==0:
						while j%D==0:j//=D;AZ+=1
						AZ+=1
		for(BU,BV)in Ce:
			if F.gcd(j,BU)>1:
				for D in BV:
					if j%D==0 and Cc(D):
						while j%D==0:j//=D;AZ+=1
						AZ+=1
		AY.append(AZ)
	C3=B(AY)/C(AY);Cf=L(AY);BW=0;Cg=0x8000800080008000;Cp=65535;BX=G.rand_below;BY=Z.getrandbits
	for Ch in A(48):
		AI=[[BX(BY,32768)for A in A(128)]for B in A(8)]
		if Ch%3==0:AI[Z.randrange(8)][Z.randrange(128)]|=32768
		BZ=[32768-(3000+BX(BY,600))for A in A(128)];C4=[A+48 for A in BZ];C5=[BX(BY,9)==0 for A in A(8)];Ci=lambda r,i:r[4*i]|r[4*i+1]<<16|r[4*i+2]<<32|r[4*i+3]<<48;C6=0;Ba=0
		for Bb in AI:
			for z in A(32):C6|=Ci(Bb,z)
		Ba+=385;C7=W()
		if C6&Cg:
			for(At,Bb)in X(AI):
				for(Cj,Ck)in X(Bb):
					if Ck&32768:C7.add((At,Cj))
		Cl={(B,C)for B in A(8)for C in A(128)if AI[B][C]>=32768}
		for At in A(8):AI[At]=n(C4 if C5[At]else BZ)
		Ba+=164
		if C7!=Cl or Ba!=549 or A5(AI[A]!=(C4 if C5[A]else BZ)for A in A(8)):BW+=1
	Cm=3.<B6<5. and 1.5<B7<3. and Al==B9 and BA==0 and Am==0 and BL==0 and BW==0 and C3<=16.;C8=8122;C9=16654;Cn=Av==0 and Ag==0 and B0==32 and Cm and Bp>557. and C8<=G.C_NORM_G and C9<=G.C_NORM_F;return h(ok=Cn,split_primes_9=C(Au),prod_bits_9=Bp,crt_norm_samples=20,crt_norm_errs=Av,max_nf_bits=Ax,max_ng_bits=Aw,op_ng_wc=C8,op_nf_wc=C9,cyclic_mp_rt_errs=Ag,srt_5trans_leaves_exact=B0,murphy_af_unram_500=K(B6,4),murphy_ag_unram_500=K(B7,4),subs_adc_occbm_ok=Al==B9,flat_b2_subband_errs=BA,lex_tmp_kta_errs=Am,chained_1pass_b2_tests=By,chained_1pass_b2_errs=BL,scan8_blocks=48,scan8_errs=BW,scan8_ops_per_1024=549,strip_att_n=C(AY),strip_att_mean=K(C3,3),strip_att_max=Cf)
def verify_live_genuine_c6_relation_filter(seed=20261120):
	import random as BN,model_bn254_v6 as g,verify_bn254_v6 as Ao;Az,G=13,28393;AZ=E(Az,10,G);i=G*G;assert g._isp(G)and G==Az**4-Az**2+1 and(AZ*AZ-AZ+1)%G==0;Aa=g.H_COEFFS;BO=[A*Aa[A]for A in A(1,7)];o,AO=Ao._eval_poly_mod,Ao._eval_zk_mod;AP=[[[0]*6 for A in A(6)]for B in A(6)]
	for AF in A(6):AP[0][AF][AF]=1
	BP=0
	for a in A(1,6):
		AP[a][0]=AP[0][a]
		for AF in A(a,6):AP[a][AF]=AP[AF][a]=g._OH_U[BP];BP+=1
	A_=F.sumprod;BQ=[[[AP[A][B][C]for A in A(6)]for C in A(6)]for B in A(6)]
	def Ap(u,v):B=[[A_(u,BQ[B][A])for A in A(6)]for B in A(6)];return[A_(v,[B[A][C]for A in A(6)])for C in A(6)]
	def BR(v):return y(Ao._det_int([[A_(v,BQ[B][A])for A in A(6)]for B in A(6)]))
	CD=[-1,-1,-1,-1,1,-1];CE=[2*A for A in CD];CF=[3,-1,-1,-1,1,-1];BS=(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1);Aq={};Ar={};B0=W();Ab={}
	def BT(k):
		if k not in Ab:Ab[k]=C(Ab)
		return Ab[k]
	for D in A(5,601):
		if not Ao._is_prime(D)or D in(13,19):continue
		e=[A for A in A(D)if o(Aa,A,D)==0]
		if C(e)in(3,6):
			BU=E(3,-1,D);BV=W();Aq[D]=u(e)
			for f in u(e):
				if f in BV:continue
				p=o(g.SIGMA_NUM,f,D)*BU%D;z=o(g.SIGMA_NUM,p,D)*BU%D
				if C({f,p,z})!=3:continue
				BV.update((f,p,z));BW=o(g.W_COEFFS,f,D);B1=2*BW%D
				if B1 and E(B1,(D-1)//2,D)==1:
					CG=E(B1,-1,D);Z=AD(A for A in A(1,D)if A*A%D==CG);AQ=BT(('tau6',0,D,f,Z))
					for(Ac,(AR,B2))in X(((f,Z),(z,D-Z),(p,Z),(f,D-Z),(z,Z),(p,D-Z))):Ar[0,D,AR,B2]=AQ,Ac
				B3=(BW+4)%D
				if B3 and E(B3,(D-1)//2,D)==1:
					Z=AD(A for A in A(1,D)if A*A%D==B3);AQ=BT(('tau6',1,D,f,Z))
					for(Ac,(AR,B2))in X(((f,Z),(z,D-Z),(p,Z),(f,D-Z),(z,Z),(p,D-Z))):Ar[1,D,AR,B2]=AQ,Ac
		elif C(e)==0:
			if g._ppow_h([0,1,0,0,0,0],D**3,D)==[0,1,0,0,0,0]:B0.add(D)
	BX=u(n(Aq.keys())+n(B0));CH=W(BX)
	def BY(n):
		while n%2==0:n//=2
		while n%3==0:n//=3
		B={}
		for A in BX:
			if A*A>n:break
			if n%A==0:
				C=0
				while n%A==0:n//=A;C+=1
				B[A]=C
		if n>1:
			if n in CH:B[n]=B.get(n,0)+1
			else:return
		return B
	CI=g._roots_mod(Aa,G);BZ=E(3,-1,G)
	def CJ(s):return(s-o(Aa,s,i)*E(o(BO,s,i),-1,i))%i
	Ba=[];Bb=W()
	for f in CI:
		if f in Bb:continue
		p=o(g.SIGMA_NUM,f,G)*BZ%G;z=o(g.SIGMA_NUM,p,G)*BZ%G;Bb.update((f,p,z));Ba.append([CJ(A)for A in(f,p,z)])
	def Bc(u,v,c,md):return(u[0]*v[0]+c*u[1]*v[1])%md,(u[0]*v[1]+u[1]*v[0])%md
	def CK(u,e,c,md):
		B=1,0;A=u
		while e>0:
			if e&1:B=Bc(B,A,c,md)
			A=Bc(A,A,c,md);e>>=1
		return B
	As=[]
	for Ad in Ba:
		Bd=o(g.W_COEFFS,Ad[0],i);Be=E(2*Bd%i,-1,i);Bf=(Bd+4)%i;CL=G-1 if E(Be%G,(G-1)//2,G)==1 else i-1;CM=G-1 if E(Bf%G,(G-1)//2,G)==1 else i-1
		if not As:As.append((Ad,Be,CL))
		As.append((Ad,Bf,CM))
	AG=[]
	for a in A(6):
		b=[0]*6;b[a]=1;AG.append(Q(b))
		for AF in A(a+1,6):
			for CN in(1,-1):b=[0]*6;b[a]=1;b[AF]=CN;AG.append(Q(b))
	CO=BN.Random(seed)
	for _ in A(300):
		b=Q(CO.choice((-1,0,0,0,1))for A in A(6))
		if A5(b):AG.append(b)
	AG=n(h.fromkeys(AG));Y=[];B4=[];Bg=W();Bh=0;CP=E(AZ,2,G)
	for AS in AG:
		A6=Ap(AS,AS);CQ=Ap(CE,A6)
		for AT in AG:
			if AS==AT:continue
			v=Ap(AT,AT);Bi=BR([CQ[A]-v[A]for A in A(6)])
			if Bi<=1:continue
			Bj=BY(Bi)
			if Bj is N:continue
			CR=Ap(CF,v);Bk=BR([A6[A]-CR[A]for A in A(6)])
			if Bk<=1:continue
			Bl=BY(Bk)
			if Bl is N:continue
			AH={};Ae=T;Bm=0
			for(At,CS)in((0,Bj),(1,Bl)):
				Bn=1 if At==0 else-1
				for(D,AU)in CS.items():
					if D in B0:continue
					Bo=0
					for Af in Aq[D]:
						Bp=AO(AS,Af,D);Bq=AO(AT,Af,D)
						if Bq==0:
							if Bp==0:Ae=R;break
							continue
						Z=Bp*E(Bq,-1,D)%D
						if(At,D,Af,Z)in Ar:
							b=1
							if AU>1:
								m=D**AU;AI=Af;AV=Z
								for _ in A(AU):AI=(AI-o(Aa,AI,m)*E(o(BO,AI,m),-1,m))%m
								Br=o(g.W_COEFFS,AI,m);CT=E(2*Br%m,-1,m)if At==0 else(Br+4)%m
								for _ in A(AU):AV=(AV-(AV*AV-CT)*E(2*AV,-1,m))%m
								Bs=(AO(AS,AI,m)-AO(AT,AI,m)*AV)%m;b=0
								while b<AU and Bs%D==0:b+=1;Bs//=D
							AQ,Ac=Ar[At,D,Af,Z];CU,CV=BS[Ac];CW,CX=AH.get(AQ,(0,0));AH[AQ]=CW+Bn*b*CU,CX+Bn*b*CV;Bo+=b;Bm+=b
					if not Ae:break
					if C(Aq[D])==6 and Bo!=AU:Ae=R;break
				if not Ae:break
			if not Ae:continue
			AH={B:A for(B,A)in AH.items()if A!=(0,0)}
			if C(AH)>=2:
				Bt=Q(u(AH.items()))
				if Bt not in Bg:
					Bg.add(Bt);Y.append(AH);Bh+=Bm;Bu=[]
					for(Ad,CY,CZ)in As:
						AW=0;Ag=1
						for AR in Ad:Ca=CK((AO(AS,AR,i),-AO(AT,AR,i)%i),CZ,CY,i);AW=(AW+Ag*(Ca[1]//G))%G;Ag=Ag*CP%G
						Bu.append(AW)
					B4.append(Bu)
			if C(Y)>=160:break
		if C(Y)>=160:break
	A7=lambda a,b:(a+b*AZ)%G;Ah=u({B for A in Y for B in A});Cb={B:A for(A,B)in X(Ah)};AJ=C(Ah);Au=AJ+3;c=[]
	for(q,Cc)in l(Y,B4):
		B5=[0]*Au
		for(J,Cd)in q.items():B5[Cb[J]]=A7(*Cd)
		for(Ce,Cf)in X(Cc):B5[AJ+Ce]=Cf
		c.append(B5)
	A0=0;B6=[]
	for Ai in A(Au):
		B7=AD((A for A in A(A0,C(c))if c[A][Ai]!=0),N)
		if B7 is N:continue
		c[A0],c[B7]=c[B7],c[A0];Cg=E(c[A0][Ai],-1,G);c[A0]=[A*Cg%G for A in c[A0]]
		for a in A(C(c)):
			if a!=A0 and c[a][Ai]:Ch=c[a][Ai];c[a]=[(A-Ch*B)%G for(A,B)in l(c[a],c[A0])]
		B6.append(Ai);A0+=1
	Bv=[A for A in A(Au)if A not in B6];B8=C(Bv);Av=[0]*Au
	if B8==1:
		Bw=Bv[0];Av[Bw]=1
		for(a,Ci)in X(B6):Av[Ci]=-c[a][Bw]%G
	AX={Ah[A]:Av[A]for A in A(AJ)};Cj=Av[AJ:];AY={C:-B(B4[C][A]*Cj[A]for A in A(3))%G for C in A(C(Y))};Bx=B(1 for(A,C)in X(Y)if B(A7(*B)*AX[A]for(A,B)in C.items())%G!=AY[A]);B9=C(Y);j={}
	for(O,q)in X(Y):
		for J in q:j.setdefault(J,W()).add(O)
	A1=W(A(B9));AK=[A for(A,B)in j.items()if C(B)==1]
	while AK:
		J=AK.pop();e=[A for A in j.get(J,())if A in A1]
		if C(e)==1:
			O=e[0];A1.remove(O)
			for M in Y[O]:
				j[M].discard(O)
				if C(j[M])==1:AK.append(M)
	Aw={A for(A,B)in j.items()if C(B)>=2};BA=[];Ck=U(C(A1),H(1.2*C(Aw))+4)
	for O in u(A1,key=lambda i:C(Y[i]),reverse=T):
		if C(A1)<=Ck:break
		if AE(C(j[A])>=2 for A in Y[O]):
			A1.remove(O)
			for J in Y[O]:j[J].discard(O)
			BB=[A for A in Y[O]if C(j[A])==1]
			while BB:
				J=BB.pop()
				if C(j[J])==1:
					S=AD(iter(j[J]))
					if AE(C(j[A])>=2 for A in Y[S]if A!=J):
						A1.remove(S);BA.append((J,S,h(Y[S])))
						for M in Y[S]:
							j[M].discard(S)
							if C(j[M])==1:BB.append(M)
	BC={B for A in A1 for B in Y[A]};By={A for(A,B,B)in BA};Bz=C(Aw-(BC|By));BD={A:AX[A]for A in BC};Ax=0
	for(J,O,B_)in BM(BA):
		Ay=A7(*B_[J])
		if Ay==0:Ax+=1;continue
		BE=B(A7(*B)*BD[A]for(A,B)in B_.items()if A!=J)%G;BD[J]=(AY[O]-BE)*E(Ay,-1,G)%G
		if BD[J]!=AX[J]:Ax+=1
	V={A:h(Y[A])for A in A1};A2={}
	for(O,q)in V.items():
		for J in q:A2.setdefault(J,W()).add(O)
	Cl=W(BC);BF=[];C0=0;BG=0
	for J in u(n(A2.keys()),key=lambda cc:C(A2[cc])):
		e=n(A2.get(J,()))
		if C(e)!=2:continue
		d,S=e
		if d not in V or S not in V:continue
		A3,r=V[d][J]
		if A3*A3+A3*r+r*r!=1:continue
		Aj,AL=A3+r,-r;A6,v=V[S][J];A8,s=Aj*A6-AL*v,Aj*v+AL*A6+AL*v;BH={}
		for(M,(A9,t))in V[d].items():
			if M==J:continue
			Ak,Al=A8*A9-s*t,A8*t+s*A9+s*t;AA,AB=V[S].get(M,(0,0));w,x=AA-Ak,AB-Al
			if(AA,AB)==(0,0):BH[M]=1
			elif(w,x)==(0,0):BH[M]=-1
		if A5(C(A2.get(A,()))-1+BH.get(A,0)<=0 for A in V[d]if A!=J):continue
		BF.append((J,h(V[d]),AY[d]))
		for(M,(A9,t))in V[d].items():
			Ak,Al=A8*A9-s*t,A8*t+s*A9+s*t;AA,AB=V[S].get(M,(0,0));w,x=AA-Ak,AB-Al
			if w==0 and x==0:V[S].pop(M,N);A2[M].discard(S)
			else:V[S][M]=w,x;A2.setdefault(M,W()).add(S)
		Cm=B(A7(B,C)*AX[A]for(A,(B,C))in V[S].items())%G;C1=(AY[S]-A7(A8,s)*AY[d])%G
		if Cm!=C1:BG+=1
		AY[S]=C1;V.pop(d);C0+=1
		for M in n(A2):A2[M].discard(d)
	BI={B for A in V.values()for B in A};C2=C(Cl-(BI|{A for(A,B,B)in BF}));BJ={A:AX[A]for A in BI};BK=0
	for(Am,C3,Cn)in BM(BF):
		Ay=A7(*C3[Am]);BE=B(A7(*B)*BJ[A]for(A,B)in C3.items()if A!=Am)%G;BJ[Am]=(Cn-BE)*E(Ay,-1,G)%G
		if BJ[Am]!=AX[Am]:BK+=1
	C4=B(C(A)for A in V.values());Co=B(1 for C in V.values()for(A,B)in C.values()if A*A+A*B+B*B==1)
	def Cp(a,b):return U(y(a+A)+y(b-A)+y(A)for A in(0,-a,b))
	def C5(rmap):
		A=0;B=I
		for D in rmap.values():
			for(E,F)in D.values():A+=1;C=Cp(E,F);B+=C*g.C_UNIT_5 if C<=4 else g.C_GEN_1
		return B/L(1,A)
	C6=C5(V);Cq={B:A for(A,B)in Ab.items()};C7=[P/Cq[A][2]for A in Ah];Cr=B(C7);C8=[];AW=I
	for Ag in C7:AW+=Ag/Cr;C8.append(AW)
	import bisect;C9=[];CA=[];CB=[]
	for Cs in A(4):
		CC=BN.Random(seed+100+Cs);A4=[]
		for q in Y:
			An={}
			for _ in A(C(q)):
				BL=Ah[U(AJ-1,bisect.bisect_left(C8,CC.random()))];Ct,Cu=BS[CC.randrange(6)];AA,AB=An.get(BL,(0,0));w,x=AA+Ct,AB+Cu
				if w==0 and x==0:An.pop(BL,N)
				else:An[BL]=w,x
			if C(An)>=2:A4.append(An)
		AC={};AM=W(A(C(A4)))
		for(O,q)in X(A4):
			for J in q:AC.setdefault(J,W()).add(O)
		AK=[A for(A,B)in AC.items()if C(B)==1]
		while AK:
			J=AK.pop();e=[A for A in AC.get(J,())if A in AM]
			if C(e)==1:
				O=e[0];AM.remove(O)
				for M in A4[O]:
					AC[M].discard(O)
					if C(AC[M])==1:AK.append(M)
		Cv={A for(A,B)in AC.items()if C(B)>=2};Cw=U(C(AM),H(1.2*C(Cv))+4)
		for O in u(AM,key=lambda i:C(A4[i]),reverse=T):
			if C(AM)<=Cw:break
			if AE(C(AC[A])>=2 for A in A4[O]):
				AM.remove(O)
				for J in A4[O]:AC[J].discard(O)
		k={A:h(A4[A])for A in AM};AN={}
		for(O,q)in k.items():
			for J in q:AN.setdefault(J,W()).add(O)
		for J in u(n(AN.keys()),key=lambda cc:C(AN[cc])):
			e=n(AN.get(J,()))
			if C(e)!=2:continue
			d,S=e
			if d not in k or S not in k:continue
			A3,r=k[d][J]
			if A3*A3+A3*r+r*r!=1:continue
			Aj,AL=A3+r,-r;A6,v=k[S][J];A8,s=Aj*A6-AL*v,Aj*v+AL*A6+AL*v
			for(M,(A9,t))in k[d].items():
				Ak,Al=A8*A9-s*t,A8*t+s*A9+s*t;AA,AB=k[S].get(M,(0,0));w,x=AA-Ak,AB-Al
				if w==0 and x==0:k[S].pop(M,N);AN[M].discard(S)
				else:k[S][M]=w,x;AN.setdefault(M,W()).add(S)
			k.pop(d)
			for M in A4[d]:AN.get(M,W()).discard(d)
		Cx=B(C(A)for A in k.values());Cy=B(1 for C in k.values()for(A,B)in C.values()if A*A+A*B+B*B==1);C9.append(C(k));CA.append(Cy/L(1,Cx));CB.append(C5(k))
	Cz=B(C9)/4.;C_=B(CA)/4.;D0=B(CB)/4.;D1=B9>=150 and AJ>=25 and B8==1 and Bx==0 and Bz==0 and C2==0 and Ax==0 and BK==0 and BG==0 and C(V)>=C(BI)and C6<=g.K5_CAP;return h(ok=D1,synthetic_incidences=R,zero_nonsplit_inert_aggregation=T,unplanted_f13p12_r28393_chi_kernel=T,unplanted_nullity=B8,unplanted_rel_errs=Bx,genuine_c6_rels=B9,pure_tau6_orbit_cols=AJ,sm_chi_cols=3,post_peel_cols=C(Aw),active_tau6_orbits=C(Aw),tau6_unit_hits=Bh,repurged_cols=C(By),post_peel_cols_lost=Bz,post_merge_cols_lost=C2,repurge_backsub_errors=Ax,merge_backsub_errors=BK,z6_unit_merges=C0,final_rows=C(V),final_avg_w=K(C4/L(1,C(V)),2),unit_entry_frac=K(Co/L(1,C4),4),gen_k5_v4=K(C6,4),syn_matched_final_rows=K(Cz,2),syn_matched_unit_frac=K(C_,4),syn_matched_k5_v4=K(D0,4),kernel_errors=BG)
import functools as M,math as F,random
from math import ceil as Z,floor as a,log,log2 as Ap
@M.lru_cache(N)
def psurv_iv_tab(u_max=45.,m=512):
	B=F.nextafter;K=H(Z(u_max*m))+2;c=B(P/m,F.inf);d=B(P/m,I);O=[P]*(m+1);R=[P]*(m+1);J=32;V=[];T=[];e=[I]*(K+1);W=[I]*(K+1)
	def f(bi):
		G=bi*J;C=D=I
		for E in A(G+J-1,G-1,-1):C=B(C+O[E],F.inf);D=B(D+R[E],I);e[E]=C;W[E]=D
		V.append(C);T.append(D)
	for o in A(m//J):f(o)
	U=O[m];S=R[m]
	for D in A(m+1,K+1):
		if D<=2*m:g=P-log(D/m);G=B(B(g,F.inf),F.inf);E=L(I,B(B(g,I),I))
		else:
			M=D//J;N=(D-m)//J
			if D==M*J:h=F.fsum(V[N:M]);i=F.fsum(T[N+1:M])+W[D-m+1]
			else:h=U+e[D-m]+F.fsum(V[N+1:M]);j=D-m+1;i=S+F.fsum(T[N+1:M])if j==(N+1)*J else S+W[j]+F.fsum(T[N+1:M])
			G=h/D;E=i/(D-1);G=B(G,F.inf,steps=16);E=B(E,I,steps=16);E=L(I,E)
		O.append(G);R.append(E)
		if(D+1)%J==0:f((D+1)//J-1);U=S=I
		else:U=B(U+G,F.inf);S=B(S+E,I)
	l=[I]*K;n=[I]*K;X=[P]*(K+1);Y=[P]*(K+1)
	for C in A(m,K):
		G=m/k(C)if C<2*m else X[C+1-m]*m/k(C);E=m/k(C+1)if C<2*m else Y[C-m]*m/k(C+1)
		for p in A(4):G=B(G,F.inf);E=B(E,I)
		l[C]=G;n[C]=L(I,E);a=X[C]+c*G;b=Y[C]+d*E
		for p in A(4):a=B(a,F.inf);b=B(b,I)
		X[C+1]=a;Y[C+1]=b
	return m,c,d,Q(O),Q(R),Q(l),Q(n),Q(O[::-1]),Q(R[::-1])
@M.lru_cache(4096)
def psurv_iv(m_bits,B,T,mesh=512,hi=O):
	b=m_bits
	if T<I:return I if hi else(I,I)
	if b<=T:return P if hi else(P,P)
	V=b/B;i=T/B;j=L(45.,Z(V)+2.);A,c,k,d,l,W,e,f,m=psurv_iv_tab(j,mesh);G=H(a(V*A));R=U(V,i);J=C(d);X=d[G];K=F.nextafter
	if hi:
		if R<=P:return U(P,X)
		M=H(Z(R*A));D=G-1 if G-1<M else M;E=I
		if D>A:E+=F.sumprod(f[J-G+A:J-G+D],W[A:D])
		if M>(D if D>A else A):E+=F.fsum(W[L(A,D):M])
		E=K(E,F.inf,steps=8);return U(P,K(X+K(c*E,F.inf),F.inf))
	N=H(Z(V*A));g=l[N]if N<J else I
	if R<=P:return U(P,g),U(P,X)
	M=H(Z(R*A));Y=H(a(R*A));h=F.sumprod;D=G-1 if G-1<M else M;E=I
	if D>A:E+=h(f[J-G+A:J-G+D],W[A:D])
	if M>(D if D>A else A):E+=F.fsum(W[L(A,D):M])
	O=A if N-A<J else N-J+1;Q=N if N<Y else Y;S=I
	if Q>O:S+=h(m[J-1-N+O:J-1-N+Q],e[O:Q])
	if Y>(Q if Q>O else O):S+=F.fsum(e[L(O,Q):Y])
	E=K(E,F.inf,steps=8);S=K(S,I,steps=8);return U(P,L(I,K(g+K(k*L(I,S),I),I))),U(P,K(X+K(c*E,F.inf),F.inf))
def psurv512(m_bits,B,T,mesh=512):return psurv_iv(m_bits,B,T,mesh,g)
def verify_v43_descent(D,M,segs):
	Ar='add';c=segs;import re as t;BT=c.get('desc_zero16',-1);BU=c.get('desc_scan8_u8',-1);BV=c.get('desc_sieve_hit8',-1);BW=c.get('mont5_cios_prologue',-1);BX=c.get('mont5_cios_round',-1);BY=c.get('mont5_cios_epilogue',-1);BZ=c.get('mont2_cios',-1);Ba=c.get('bingcd_gen_loop',-1);Bb=c.get('modinv_gen_loop',-1);As=BW+5*BX+BY;Cf=c.get('cios_gen_mul_inner',-1);Cg=c.get('cios_gen_red_inner',-1);At=D.MONT5;Au=25.;e=3*At+5*Au;z=2*At+3*Au;i=5e1;AQ=M.P_BN254-2;Bc=(4+(AQ.bit_length()-1)+(AQ.bit_count()-1))*At+2*Au;Bd=254*(3*e+4*z+10*i)+254*(12*e+4*z+10*i)+Bc+3*e+z;Be=8*e+15*i;Av=3*Be+e+30*i;Ch=12*e+3*z+15*i+Bc;Ci=4*Be+e+Ch+10*i;Bf=M.P_BN254**4-M.P_BN254**2+1;AR=Bf//M.R_BN254;Cj=AR.bit_length()-1+(AR.bit_count()-1);Bg=65*(2*Av+6*e+6*z+20*i)+67*(Av+12*e+4*z+20*i)+((Cj+4)*Av+Ci+2e5);Ck=AQ.bit_length()==254 and AQ.bit_count()==110 and Bf%M.R_BN254==0 and AR.bit_length()==761 and AR.bit_count()==389 and Bd<=5422256. and Bd<=M.G2_OUTPUT_BOUND and Bg<=40297005. and Bg<=2e4*2.**11;Aw=BT==34 and BU==83 and BV==34 and BW==18 and BX==48 and BY==21 and As==279 and As+7<=D.MONT5 and BZ==47 and Ba==49 and Bb==91 and Cf>0 and Cg>0 and BT/1024.<=D.ZERO and BU/512.<=D.SCAN and BV/8.+M.C_LAT_APPLY<=D.SIEVE_HIT and Ck;Cl=Path(__file__).resolve().parent/'kernels_v32.s';Cm=Ce.ko(Cl).read().splitlines();Ax=[];Ay=R;AS=[];Az=[];AT=[];A_=[];AU=[];AV=[];Bh={};Bi={};Bj={};Bk={};W=N;AW=0;B0=[]
	for Cn in Cm:
		J=Cn.split('//',1)[0].strip()
		if not J:continue
		if J.startswith('.macro MONT5_ROUND'):Ay=T;continue
		if Ay:
			if J.startswith('.endm'):Ay=R
			else:Ax.append(J)
			continue
		if J=='seg_mont5_cios:':W='m5';continue
		if J=='seg_mont2_cios:':W='m2';continue
		if J=='seg_bingcd_gen:':W='bg';continue
		if J=='seg_cios_gen:':W='cg';continue
		if J=='seg_modinv_gen:':W='mi';continue
		if J=='seg_desc_sieve_hit8:':W='sh';continue
		if W=='m5':
			if J.startswith('.rept '):AW=H(J.split()[1]);B0=[];continue
			if J=='.endr':
				for A0 in A(AW):
					for Bl in B0:AS.extend(Ax if Bl==BS else[Bl])
				AW=0;continue
			if AW:B0.append(J);continue
			if J.endswith(v)or J.startswith('.'):continue
			AS.extend(Ax if J==BS else[J])
			if J==w:W=N
		elif W=='m2':
			if J.endswith(v)or J.startswith('.'):continue
			Az.append(J)
			if J==w:W=N
		elif W=='bg':
			if J.endswith(v):Bh[J[:-1]]=C(AT);continue
			if J.startswith('.'):continue
			AT.append(J)
			if J==w:W=N
		elif W=='cg':
			if J.endswith(v):Bi[J[:-1]]=C(A_);continue
			if J.startswith('.'):continue
			A_.append(J)
			if J==w:W=N
		elif W=='mi':
			if J.endswith(v):Bj[J[:-1]]=C(AU);continue
			if J.startswith('.'):continue
			AU.append(J)
			if J==w:W=N
		elif W=='sh':
			if J.endswith(v):Bk[J[:-1]]=C(AV);continue
			if J.startswith('.'):continue
			AV.append(J)
			if J==w:W=N
	G=(1<<64)-1
	def Q(s):s=s.strip().rstrip(r);return 32 if s=='xzr'else 31 if s=='sp'else H(s[1:])
	B1={};Co={'mul':26,'umulh':27,'orr':28,Ar:29,'sub':30,'adds':31,'adcs':32,'adc':33,'subs':34,'sbcs':35,'csel':36};Bm={'b':1,'b.ne':2,'b.lo':3,'b.hs':4,'b.pl':5};Bn={Ar:13,'sub':14,'lsr':15,'lsl':16,'subs':17}
	def Cp(prog,labels):
		R='ld64b';S='str';I='stp';T='tbz';U='cbz';G='#';J=labels;K=id(prog)
		if K in B1:return B1[K]
		C=[]
		for V in prog:
			B,a,D=V.partition(' ');D=D.strip()
			if B==w:C.append((0,0,0,0,0))
			elif B in Bm:C.append((Bm[B],J[D],0,0,0))
			elif B in(U,'cbnz'):L,M=D.split(r);C.append((6 if B==U else 7,Q(L),J[M.strip()],0,0))
			elif B in(T,'tbnz'):L,X,M=D.split(r);C.append((8 if B==T else 9,Q(L),H(X.strip().lstrip(G)),J[M.strip()],0))
			elif B=='cmp':F,E=D.split(r);E=E.strip();C.append((41,Q(F),H(E.lstrip(G)),0,0)if E.startswith(G)else(10,Q(F),Q(E),0,0))
			elif B=='mov':F,E=D.split(r);O=E.strip();C.append((11,Q(F),H(O.lstrip(G)),0,0)if O.startswith(G)else(12,Q(F),Q(O),0,0))
			elif B=='ldadd':A=t.match('(\\w+),\\s*(\\w+),\\s*\\[(\\w+)\\]$',D);C.append((37,Q(A.group(1)),Q(A.group(2)),Q(A.group(3)),0))
			elif B in(R,'st64b'):A=t.match('(\\w+),\\s*\\[(\\w+)\\]$',D);C.append((39 if B==R else 40,Q(A.group(1)),Q(A.group(2)),0,0))
			elif B==Ar and'lsl'in D:A=t.match('(\\w+),\\s*(\\w+),\\s*(\\w+),\\s*lsl\\s*#(\\d+)$',D);C.append((38,Q(A.group(1)),Q(A.group(2)),Q(A.group(3)),H(A.group(4))))
			elif B in Bn and G in D:F,E,Y=D.split(r);C.append((Bn[B],Q(F),Q(E),H(Y.strip().lstrip(G)),0))
			elif B in(I,'ldp'):
				A=t.match('(\\w+),\\s*(\\w+),\\s*\\[(\\w+)(?:,\\s*#(\\d+))?\\](?:,\\s*#(\\d+))?$',D)
				if A.group(5):C.append((42 if B==I else 43,Q(A.group(1)),Q(A.group(2)),Q(A.group(3)),H(A.group(5))))
				else:C.append((18 if B==I else 19,Q(A.group(1)),Q(A.group(2)),Q(A.group(3)),H(A.group(4)or 0)))
			elif B in(S,'ldr'):
				P=20 if B==S else 23;A=t.match('(\\w+),\\s*\\[(\\w+),\\s*(\\w+)(?:,\\s*lsl\\s*#(\\d+))?\\]$',D)
				if A:C.append((P,Q(A.group(1)),Q(A.group(2)),Q(A.group(3)),H(A.group(4)or 0)))
				else:
					A=t.match('(\\w+),\\s*\\[(\\w+)\\],\\s*#(\\d+)$',D)
					if A:C.append((P+1,Q(A.group(1)),Q(A.group(2)),H(A.group(3)),0))
					else:A=t.match('(\\w+),\\s*\\[(\\w+)(?:,\\s*#(\\d+))?\\]$',D);C.append((P+2,Q(A.group(1)),Q(A.group(2)),H(A.group(3)or 0),0))
			else:
				F,E,Z=[A.strip()for A in D.split(r)[:3]];W=Co.get(B)
				if W is N:raise ValueError(f"unsupported op: {V}")
				C.append((W,Q(F),Q(E),Q(Z),0))
		B1[K]=C;return C
	def A1(prog,x_init,mem,labels=N,max_ops=2000000):
		J=mem;S=Cp(prog,labels or{});A=n(x_init)+[0];K=M=N=L=Q=0
		while Q<max_ops:
			C,B,D,E,O=S[L];L+=1;Q+=1
			if C>=20:
				if C>=29:
					if C==31:F=A[D]+A[E];K=F>>64;M=H(F&G==0);N=F>>63&1;A[B]=F&G;A[32]=0
					elif C==32:F=A[D]+A[E]+K;K=F>>64;M=H(F&G==0);N=F>>63&1;A[B]=F&G;A[32]=0
					elif C==34:F=A[D]+(A[E]^G)+1;K=F>>64;M=H(F&G==0);N=F>>63&1;A[B]=F&G;A[32]=0
					elif C==35:F=A[D]+(A[E]^G)+K;K=F>>64;M=H(F&G==0);N=F>>63&1;A[B]=F&G;A[32]=0
					elif C==33:A[B]=A[D]+A[E]+K&G;A[32]=0
					elif C==29:A[B]=A[D]+A[E]&G;A[32]=0
					elif C==30:A[B]=A[D]-A[E]&G;A[32]=0
					elif C==36:A[B]=A[D]if K==1 else A[E];A[32]=0
					elif C==37:R=J[A[E]];J[A[E]]=R+A[B]&G;A[D]=R;A[32]=0
					elif C==38:A[B]=A[D]+(A[E]<<O)&G;A[32]=0
					elif C==39:
						I=A[D];assert I&63==0 and B&1==0 and B<=22 and not B<=D<B+8
						for P in Aq(8):A[B+P]=J[I+8*P]
					elif C==40:
						I=A[D];assert I&63==0 and B&1==0 and B<=22 and not B<=D<B+8
						for P in Aq(8):J[I+8*P]=A[B+P]
					elif C==41:F=A[B]+(D^G)+1;K=F>>64;M=H(F&G==0);N=F>>63&1
					elif C==42:I=A[E];J[I]=A[B];J[I+8]=A[D];A[E]=I+O&G
					elif C==43:I=A[E];A[B]=J[I];A[D]=J[I+8];A[E]=I+O&G;A[32]=0
				elif C==26:A[B]=A[D]*A[E]&G;A[32]=0
				elif C==27:A[B]=A[D]*A[E]>>64&G;A[32]=0
				elif C==25:A[B]=J[A[D]+E];A[32]=0
				elif C==22:J[A[D]+E]=A[B]
				elif C==23:A[B]=J[A[D]+(A[E]<<O)];A[32]=0
				elif C==20:J[A[D]+(A[E]<<O)]=A[B]
				elif C==24:I=A[D];A[B]=J[I];A[D]=I+E&G;A[32]=0
				elif C==21:I=A[D];J[I]=A[B];A[D]=I+E&G;A[32]=0
				elif C==28:A[B]=A[D]|A[E];A[32]=0
			elif C>=10:
				if C==12:A[B]=A[D];A[32]=0
				elif C==13:A[B]=A[D]+E&G;A[32]=0
				elif C==14:A[B]=A[D]-E&G;A[32]=0
				elif C==15:A[B]=A[D]>>E&G;A[32]=0
				elif C==16:A[B]=A[D]<<E&G;A[32]=0
				elif C==17:F=A[D]+(E^G)+1;K=F>>64;M=H(F&G==0);N=F>>63&1;A[B]=F&G;A[32]=0
				elif C==10:F=A[B]+(A[D]^G)+1;K=F>>64;M=H(F&G==0);N=F>>63&1
				elif C==11:A[B]=D&G;A[32]=0
				elif C==18:I=A[E]+O;J[I]=A[B];J[I+8]=A[D]
				elif C==19:I=A[E]+O;A[B]=J[I];A[D]=J[I+8];A[32]=0
			elif C==0:return A[:32],Q
			elif C==1:L=B
			elif C==2:
				if not M:L=B
			elif C==3:
				if not K:L=B
			elif C==4:
				if K:L=B
			elif C==5:
				if not N:L=B
			elif C==6:
				if A[B]==0:L=D
			elif C==7:
				if A[B]!=0:L=D
			elif C==8:
				if not A[B]>>D&1:L=E
			elif C==9:
				if A[B]>>D&1:L=E
		raise RuntimeError('max_ops exceeded')
	V=random.Random(20261143);Bo=C(AS)==279;Bp=C(Az)==47;Bq=C(AT)==49;Br=C(AU)==Bb;Bs=T
	for a in A(32):
		O=V.getrandbits(318)|1<<318|1;Cq=-E(O,-1,1<<64)&G;Bt=O-1 if a==0 else V.randrange(O);AX=O-1 if a==0 else V.randrange(O);A6={};A7,A8,A9,Bu,Bv=4096,8192,12288,16384,32768
		for S in A(5):A6[A7+8*S]=Bt>>64*S&G;A6[A8+8*S]=AX>>64*S&G;A6[Bu+8*S]=O>>64*S&G
		f=[0]*32;f[5],f[6],f[7],f[8],f[9],f[31]=A7,A8,Cq,A9,Bu,Bv
		for Bw in A(19,28):f[Bw]=0xdeadbeef0000+Bw
		Bx,Cr=A1(AS,f,A6);Cs=B(A6[A9+8*A]<<64*A for A in A(5))
		if Cr!=279 or Cs!=Bt*AX*E(1<<320,-1,O)%O or Bx[31]!=Bv or A5(Bx[A]!=f[A]for A in A(19,28)):Bo=R
		g=(1<<128)-1 if a==0 else(1<<127)+1 if a==1 else V.getrandbits(126)|1<<126|1;Ct=-E(g,-1,1<<64)&G;B2=g-1 if a==0 else V.randrange(g);B3=g-1 if a==0 else V.randrange(g);j=[0]*32;j[0],j[1],j[2],j[3],j[4],j[5],j[6]=B2&G,B2>>64&G,B3&G,B3>>64&G,g&G,g>>64&G,Ct;By,Cu=A1(Az,j,{})
		if Cu!=47 or By[0]|By[1]<<64!=B2*B3*E(1<<128,-1,g)%g:Bp=R
	for Y in(2,5,6,8,12,20):
		m=64*Y;Cv=H(D.lehmer_gcd_ir(m))
		for a in A(3):
			u=V.getrandbits(m)|1;AY=0 if a==0 else u if a==1 else V.getrandbits(m)
			if a==2:
				AZ=V.getrandbits(U(60,m//2))|1;u=u//AZ*AZ;AY=AY//AZ*AZ
				if u&1==0:u|=1
			A2={};AA,AB=4096,12288
			for S in A(Y):A2[AA+8*S]=u>>64*S&G;A2[AB+8*S]=AY>>64*S&G
			Aa=[0]*32;Aa[0],Aa[1],Aa[2]=AA,AB,Y;Cw,Cx=A1(AT,Aa,A2,Bh);Cy=B(A2[Cw[0]+8*A]<<64*A for A in A(Y))
			if Cy!=F.gcd(u,AY)or Cx>Cv:Bq=R
	for Y in(6,7,8,9,12,15,16,20):
		B4=64*Y;Cz=H(D.mul_L(Y))
		for a in A(4):
			o=V.getrandbits(B4-2)|1<<B4-2|1;C_=-E(o,-1,1<<64)&G;Bz=o-1 if a==0 else V.randrange(o);B_=o-1 if a==0 else V.randrange(o);AC={};A7,A8,AD,D0,A9=4096,12288,20480,28672,36864
			for S in A(Y):AC[A7+8*S]=Bz>>64*S&G;AC[A8+8*S]=B_>>64*S&G;AC[AD+8*S]=o>>64*S&G
			p=[0]*32;p[0],p[1],p[2],p[3],p[4],p[5],p[6]=A7,A8,AD,D0,Y,C_,A9;A0,D1=A1(A_,p,AC,Bi);B5=B(AC[A9+8*A]<<64*A for A in A(Y))
			if B5!=Bz*B_*E(1<<B4,-1,o)%o or D1>Cz:Bs=R
	for Y in(2,5,6,8,12,20):
		m=64*Y;D2=H(D.modinv_ir(m))
		for a in(0,2)if Y==20 else(0,1,2):
			b=V.getrandbits(m-1)|1<<m-1|1;x=V.randrange(1,b)if a<2 else V.randrange(1,b//3)*3%b or 3
			if a==2 and b%3!=0:b=b//3*3;b=b if b&1 else b+3
			if x>=b:x%=b
			if x==0:x=1
			q={};AA,AB,C0,C1,AD=4096,12288,20480,28672,36864
			for S in A(Y):q[AA+8*S]=b>>64*S&G;q[AB+8*S]=x>>64*S&G;q[C0+8*S]=0;q[C1+8*S]=1 if S==0 else 0;q[AD+8*S]=b>>64*S&G
			y=[0]*32;y[0],y[1],y[2],y[3],y[4],y[5]=AA,AB,Y,C0,C1,AD;C2,D3=A1(AU,y,q,Bj);B5=B(q[C2[0]+8*A]<<64*A for A in A(Y));D4=B(q[C2[3]+8*A]<<64*A for A in A(Y));C3=F.gcd(x,b)
			if B5!=C3 or D3>D2 or C3==1 and D4*x%b!=1:Br=R
	C4=C(AV)==35;AF,B6,AG,D5=1<<20,2<<20,24,8
	for AH in A(-1,8):
		A3={};C5=[3735879680+17*A+V.randrange(1<<20)for A in A(8)];Ab=[262144+A*32768|(16384 if A==AH else 0)for A in A(8)]
		for Ac in A(8):A3[AF+Ac*AG]=Ab[Ac];A3[B6+Ac*D5]=C5[Ac]
		AI=[0]*32;AI[1],AI[2],AI[5],AI[26]=8,AF,B6,AG;C6,C7=A1(AV,AI,A3,Bk);C8=8 if AH<0 else AH+1;C4&=(C7==35 and C6[2]==AF+8*AG and C6[5]==B6+64 if AH<0 else C7==4*AH+5)and all(A3[AF+A*AG]==Ab[A]+8 and A3[Ab[A]]==C5[A]for A in A(C8))and all(A3[AF+A*AG]==Ab[A]for A in A(C8,8))
	Aw=Aw and Bo and Bp and Bq and Br and Bs and C4;D6=Ba;B7=M.load_data()['descent'];D7=B7['plan59'];D8={H(A):B for(A,B)in B7['cells'].items()};D9=L(A[1]for A in D.QBINS);DA=L(A[2]for A in D.QBINS);B8=B9=AJ=BA=I
	for(C9,CA,CB,A0,A0,A0,A0,DB,A0)in D7:CC=Ap(D8[DB]);CD=(CA+CC)/12.;B8=L(B8,D.DF*CD+D9-(C9 if CB=='f'else I));B9=L(B9,12.*CD+D.LOG2U6+DA-(C9 if CB=='g'else I));AJ=L(AJ,k(CA));BA=L(BA,CC)
	BB=L(Z(B8),Z(B9),Z(B7['boot_dp']['ng_hi']));CE=L(BB,2560);Ad=Z(CE/6e1)+1;DC=Ad/8.*(M.C_NORM_G+M.C_NORM_F)+6e1*Ad*Ad;DD=309*(Z(CE/64.)*5+10);CF=D.mul_L(L(4,Z(AJ/64.)));DE=Ad>=44 and DC<D.NORMS and DD<D.TDIV and 64.*AJ*CF<D.PRIME and 6.*AJ*45.*CF<D.IDEAL and BA<=82.;BC=T;CG=P
	for A2 in A(400,1900,100):
		DF,BD=psurv_iv(A2,59.,5e2,512)
		if not(I<=DF<=BD<=P and BD<=CG+1e-15):BC=R
		CG=BD
	CH=V.randrange(1<<592,1<<593)|1;CI=V.randrange(1<<591,1<<592)|1;O=CH*CI
	def s(A,B):
		D=[0]*(C(A)+C(B)-1)
		for(F,E)in X(A):
			if E:
				for(G,H)in X(B):D[F+G]+=E*H
		return[A%O for A in D]
	def BE(arr,w,p,inv=R):
		B=C(arr);Q=E(w,-1,p)if inv else w;R=B.bit_length()-1;D=[arr[H(f"{A:0{R}b}"[::-1],2)]%p for A in A(B)];I=1
		while I<B:
			K=I;I<<=1;S=E(Q,B//I,p);F=1;M=[]
			for U in A(K):M.append((F,(F<<64)//p));F=F*S%p
			for L in A(0,B,I):
				for J in A(K):F,T=M[J];N=D[L+J];O=D[L+J+K];P=(O*F-(O*T>>64)*p&G)%p;D[L+J]=(N+P)%p;D[L+J+K]=(N-P)%p
		return[A*E(B,-1,p)%p for A in D]if inv else D
	CJ=[V.randrange(O)for A in A(16)];CK=[V.randrange(O)for A in A(16)];AK=Z((2*O.bit_length()+5)/64.);BF=32*AK;BG=1<<Z(Ap(BF));Ae,AL,AM=M.NTT3_PRIMES
	def CL(P):
		B=[0]*BG
		for(D,E)in X(P):
			C=E%O;F=D*AK
			for H in A(AK):B[F+H]=C&G;C>>=64
		return B
	DG,DH=CL(CJ),CL(CK);DI=E(Ae,-1,AL);DJ=E(Ae*AL%AM,-1,AM);Af=[]
	for d in M.NTT3_PRIMES:
		Ag=2
		while E(Ag,(d-1)//2,d)==1 or E(Ag,(d-1)//3,d)==1:Ag+=1
		BH=E(Ag,(d-1)//BG,d);DK,DL=BE(DG,BH,d),BE(DH,BH,d);Af.append(BE([DK[A]*DL[A]%d for A in A(BG)],BH,d,T))
	CM=[0]*BF;BI=0
	for Ah in A(BF):CN,DM,DN=Af[0][Ah],Af[1][Ah],Af[2][Ah];CO=CN+(DM-CN)%AL*DI%AL*Ae;CP=CO+(DN-CO%AM)%AM*DJ%AM*Ae*AL+BI;CM[Ah]=CP&G;BI=CP>>64
	CQ=[]
	for DO in A(31):
		BJ=0
		for DP in A(AK-1,-1,-1):BJ=BJ<<64|CM[DO*AK+DP]
		CQ.append(BJ%O)
	CR=BI==0 and CQ==s(CJ,CK)
	def CS():
		while T:
			A=V.randrange(1,O)
			if F.gcd(A,O)==1:return A
	DQ=[V.randrange(1,O)for A in A(32)];DR=[CS()for A in A(32)];DS=[V.randrange(1,O)for A in A(32)];DT=[CS()for A in A(32)];Ai=DR+DT;Aj=[Ai[0]];AN=0
	for BK in Ai[1:]:Aj.append(Aj[-1]*BK%O);AN+=1
	Ak=E(Aj[-1],-1,O);Al=[0]*64
	for BL in A(63,0,-1):Al[BL]=Ak*Aj[BL-1]%O;Ak=Ak*Ai[BL]%O;AN+=2
	Al[0]=Ak;CT=[A*B%O for(A,B)in l(DQ,Al[:32])];CU=[A*B%O for(A,B)in l(DS,Al[32:])];AN+=64;BM=[1];A4=n(Ai);A4[3]=A4[3]*CH%O;A4[47]=A4[47]*CI%O;AO=[A4[0]]
	for BK in A4[1:]:AO.append(AO[-1]*BK%O)
	Am,BN,CV=0,63,0
	while Am<BN:
		BO=(Am+BN)//2;CV+=1
		if F.gcd(AO[BO],O)>1:BN=BO
		else:Am=BO+1
	DU=F.gcd(AO[-1],O)==O and CV<=6 and 1<F.gcd(AO[Am],O)<O
	for AX in CT:BM=s(BM,[-AX%O,1])
	def BP(pts):
		A=pts
		if C(A)==1:return[-A[0]%O,1],N,N,1
		B=C(A)//2;D=BP(A[:B]);E=BP(A[B:]);return s(D[0],E[0]),D,E,C(A)
	CW=BP(CU);CX=CW[0];DV=[(BM[A]-CX[A])%O for A in A(32)];DW=CX[::-1];An=[1];BQ=1
	while BQ<32:Ao=U(2*BQ,32);CY=s(DW[:Ao],An)[:Ao];CZ=[-A%O for A in CY];CZ[0]=(2-CY[0])%O;An=s(An,CZ)[:Ao];BQ=Ao
	DX=s(DV[::-1],An)[:32]
	def BR(Mc,nd):
		D,A,B,C=nd
		if A is N:return[Mc[0]%O]
		return BR(s(Mc,B[0][::-1])[B[3]:C],A)+BR(s(Mc,A[0][::-1])[A[3]:C],B)
	Ca=DU and AN==253 and AN<=256 and AE(B==F.prod((A-B)%O for B in CT)%O for(A,B)in l(CU,BR(DX,CW)));AP=L(D._stage_ops(A,A,A)[3]for A in D.WHEELS);Cb=Z(L(BB,1225)/64.);DY=Z((2*L(BB,1225)+20)/64.);Cc=1<<Z(Ap(2*(AP+1)*DY));Cd=6*Cc*8+4*AP*Cb*8*4+4*AP*Cb*8;DZ=AP==46080 and AE(D._stage_ops(C,E,A)[3]<=AP for(B,C,E,A,B)in D._ECM_BEST_C.values()if A>0);Da=Aw and DE and BC and CR and Ca and DZ and Cc<1<<54 and Cd<1<<30;return h(ok=Da,cios5=As,mont2=BZ,bingcd_gen=D6,psurv_iv_ok=BC,kron_ntt3_ok=CR,bls_mpe_ok=Ca,ecm_ram_mib=K(Cd/(1<<20),2))
def verify_h5c_omitted_incidence():
	import model_bn254_v6 as x,verify_bn254_v6 as v6,v20_lat_b2 as l2;J6=j(6);ek=lambda m:P if m<=I else L(.005,U(P,2./(m*m)));LG=F.log;SQ=F.sqrt;GC=F.gcd;SP=F.sumprod
	def ps(B):
		c=[1]*(B+1);c[0]=c[1]=0
		for a in j(2,V(B**.5)+1):
			if c[a]:c[a*a:B+1:a]=[0]*D(c[a*a:B+1:a])
		return[a for(a,b)in A1(c)if b]
	y0=53.3/59.;AL=V(J(y0*590));im=lambda u,a=AL:G(x.rho(u-(b/1e1+.1)/59.)/x.rho(u)*LG((b/1e1+.1)/(b/1e1))for b in j(a,590));km=[]
	for B in(128,256):
		L0=ps(B);AM=[a>=B**y0 for a in L0]
		for a in(16,18,20):
			R0=1<<a;st=[(0,1,0)];m=z=0
			while st:
				a0,a1,a2=st.pop()
				if a1>R0>>1:m+=1;z+=a2
				for M in j(a0,D(L0)):
					a3=a1*L0[M]
					if a3>R0:break
					st.append((M,a3,a2+AM[M]))
			a4=z/m;a5=im(LG(R0)/LG(B));km.append(h(N=R0,B=B,n_smooth=m,obs=J(a4,5),pred_g1=J(a5,5),ratio=J(a4/a5,4)))
	B0,C0=1009,512;L0=ps(B0);AO=f(L0)
	def tf(v):
		v=t(v);c=[]
		for a in L0:
			if a*a>v:break
			while v%a==0:c.append(a);v//=a
		if v>1:
			if v<=B0 and v in AO:c.append(v)
			else:return
		return c
	U0=lambda s,a,b,fs:{(s,p,-1 if b%p==0 else a*o(b,-1,p)%p)for p in fs};sr=lambda a,p:o(a,(p+1)//4,p)if p%4==3 else AD(z for z in j(1,p)if(z*z-a)%p==0)
	def ab(s,c2_,c0_):
		c=[]
		for a in L0:
			if a==2:c+=[(s,2,z)for(z,w0)in((1,c2_+c0_),(0,c0_),(-1,c2_))if w0%2==0]
			elif c2_%a==0:c.append((s,a,-1))
			else:
				d=-c0_*o(c2_,-1,a)%a
				if d==0:c.append((s,a,0))
				elif o(d,(a-1)//2,a)==1:d0=sr(d,a);c+=[(s,a,d0),(s,a,(a-d0)%a)]
		return c
	def gr(a,b,c,d):
		while 1:
			e0,f0=a*a+b*b,c*c+d*d
			if f0<e0:a,b,c,d=c,d,a,b;e0=f0
			k0=J((a*c+b*d)/e0)
			if not k0:return a,b,c,d
			c-=k0*a;d-=k0*b
	AC,AD0=ab('f',1,5),ab('g',3,7);AT=[a for a in ps(15000)if a>B0 and o(-5%a,(a-1)//2,a)==1][:500];AE0=V(J(LG(C0)/LG(B0)*590));rt=x.rho_tab_1024();rl=D(rt)-1;lB=LG(B0);t5=[(a/1e1+.1)/59. for a in j(1,AE0)];l5=[LG((a/1e1+.1)/(a/1e1))for a in j(1,AE0)];bp=[B0**a for a in t5];rf=lambda u:P if u<=P else(rt[V(u*1024.)]+(u*1024.-V(u*1024.))*(rt[V(u*1024.)+1]-rt[V(u*1024.)])if V(u*1024.)<rl else x.rho(u));DS=[]
	for b in AT:
		u0,u1,v0,v1=gr(b,0,sr(-5%b,b),1);p0=0
		for P0 in j(1,30):
			if p0:break
			for m0 in j(-P0,P0+1):
				for m1 in j(-P0,P0+1):
					if S(t(m0),t(m1))!=P0:continue
					e0,a=m0*u0+m1*v0,m0*u1+m1*v1
					if a<=0 or GC(t(e0),a)!=1:continue
					r0=(e0*e0+5*a*a)//b;c0=tf(r0)if r0>0 else q;g0=3*e0*e0+7*a*a;d0=tf(g0)if c0 is not q else q
					if d0 is q:continue
					uf,ug=LG(S(2,r0))/lB,LG(S(2,g0))/lB;DS.append(([(p,('f',p,-1 if a%p==0 else e0*o(a,-1,p)%p))for p in c0],[(p,('g',p,-1 if a%p==0 else e0*o(a,-1,p)%p))for p in d0],im(uf,AE0),im(ug,AE0),[rf(uf-z)/rf(uf)*w0 for(z,w0)in l(t5,l5)],[rf(ug-z)/rf(ug)*w0 for(z,w0)in l(t5,l5)]));p0=1;break
				if p0:break
	def RM(am,bm):
		N0,nf,ng=[],[],[]
		for a in j(1,am+1):
			for b in j(-bm,bm+1):
				if GC(t(b),a)!=1:continue
				r0=b*b+5*a*a;c0=tf(r0)
				if c0 is q:continue
				g0=3*b*b+7*a*a;d0=tf(g0)
				if d0 is q:continue
				N0.append(U0('f',b,a,c0)|U0('g',b,a,d0));nf.append(r0);ng.append(g0)
		H0=n(j(D(N0)))
		while 1:
			dc={}
			for a in H0:
				for b in N0[a]:dc[b]=dc.get(b,0)+1
			s0={a for(a,b)in dc.items()if b<=1};H1=[a for a in H0 if not N0[a]&s0]
			if not s0 or D(H1)==D(H0):break
			H0=H1
		A9=f().union(*(N0[a]for a in H0));hm=P-D(H0)/D(N0);uf=G(LG(a)/lB for a in nf)/D(N0);ug=G(LG(a)/lB for a in ng)/D(N0);W0={a for a in AC if a not in A9};X0={a for a in AD0 if a not in A9};Y0,Z0=[a for a in AC if a[1]>=C0],[a for a in AD0 if a[1]>=C0];Yl,Zl=[a for a in AC if a[1]<C0],[a for a in AD0 if a[1]<C0];AQ,AR=G(a in W0 for a in Y0)/D(Y0),G(a in X0 for a in Z0)/D(Z0);gf=[ek(D(N0)/b*rf(uf-z)/rf(uf)*(P-hm))for(z,b)in l(t5,bp)];gg=[ek(D(N0)/b*rf(ug-z)/rf(ug)*(P-hm))for(z,b)in l(t5,bp)];a,al,AF,AG,AH,AL0=[],[],[],[],[],[]
		for(cf,cg,aj,ak,wf,wg)in DS:AF.append(G(p>=C0 for(p,_)in cf)+G(p>=C0 for(p,_)in cg));a.append(G(p>=C0 and d in W0 for(p,d)in cf)+G(p>=C0 and d in X0 for(p,d)in cg));al.append(G(p<C0 and d in W0 for(p,d)in cf)+G(p<C0 and d in X0 for(p,d)in cg));AG.append(aj+ak);AH.append(AQ*aj+AR*ak);AL0.append(SP(wf,gf)+SP(wg,gg))
		I0=D(a);ms=lambda v:(G(v)/I0,SQ(G((z-G(v)/I0)**2 for z in v)/(I0*(I0-1))));K0,s0=ms(a);Kl,sl=ms(al);Kt,st=ms([z+w0 for(z,w0)in l(a,al)]);u0,Q0,v0,pl=G(AF)/I0,G(AG)/I0,G(AH)/I0,G(AL0)/I0;pt=pl+Q0;ok=D(H0)<D(N0)and I0==500 and K0>0 and K0+3*s0<=Q0 and u0<Q0 and K0+3*s0<=v0 and Kl+3*sl<=pl and Kt+3*st<=pt;return ok,h(box=[am,bm],preproc_rels=D(N0),peeled_rels=D(H0),purged_rows=D(N0)-D(H0),peel_h=J(hm,4),skipped_below_cutoff=0,omit_lo_f=f"{G(z in W0 for z in Yl)}/{D(Yl)}",omit_lo_g=f"{G(z in X0 for z in Zl)}/{D(Zl)}",omit_hi_f=f"{G(z in W0 for z in Y0)}/{D(Y0)}",omit_hi_g=f"{G(z in X0 for z in Z0)}/{D(Z0)}",q_tested=I0,obs_omit_lo_mean=J(Kl,4),obs_omit_lo_3se_ub=J(Kl+3*sl,4),pred_ek_lo=J(pl,4),obs_omit_mean=J(K0,4),obs_omit_3se_ub=J(K0+3*s0,4),obs_all_mean=J(u0,4),pred_peel=J(v0,4),pred_g1=J(Q0,4),obs_omit_tot_mean=J(Kt,4),obs_omit_tot_3se_ub=J(Kt+3*st,4),pred_ek_tot=J(pt,4),ratio_lo_to_ek=J(Kl/pl,4),ratio_omit_to_g1=J(K0/Q0,4),ratio_all_to_g1=J(u0/Q0,4),ratio_omit_to_peel=J(K0/v0,4),ratio_tot_to_pred=J(Kt/pt,4))
	ap=[[[0]*6 for _ in J6]for _ in J6];b0=0
	for a in J6:ap[0][a][a]=1
	for a in j(1,6):
		ap[a][0]=ap[0][a]
		for b in j(a,6):ap[a][b]=ap[b][a]=x._OH_U[b0];b0+=1
	bq=[[[ap[i0][j0][k0]for i0 in J6]for k0 in J6]for j0 in J6];om=lambda u,v:[SP(v,[m[i0][k0]for i0 in J6])for m in([[SP(u,bq[j0][k0])for k0 in J6]for j0 in J6],)for k0 in J6];on=lambda v:t(v6._det_int([[SP(v,bq[j0][k0])for k0 in J6]for j0 in J6]));w2,w4=[-2,-2,-2,-2,2,-2],[3,-1,-1,-1,1,-1];ep,ez=v6._eval_poly_mod,v6._eval_zk_mod;SL=60000;sf=n(j(SL+1))
	for a in j(2,V(SL**.5)+1):
		if sf[a]==a:sf[a*a:SL+1:a]=[a]*D(j(a*a,SL+1,a))
	sp=[a for a in j(5,1000)if sf[a]==a]
	def ff(v,B):
		while v&1==0:v>>=1
		while v%3==0:v//=3
		fc={}
		if v>SL:
			for p in sp:
				if p*p>v or v<=SL:break
				if v%p==0:
					c=0
					while v%p==0:v//=p;c+=1
					fc[p]=c
		if v<=SL:
			while v>1:
				p=sf[v]
				if p>B:return q
				c=0
				while v%p==0:v//=p;c+=1
				fc[p]=fc.get(p,0)+c
			return fc
		if v<=B and x._isp(v):fc[v]=1;return fc
		return q
	pi={}
	def gp(p):
		if p in pi:return pi[p]
		if p==19:pi[p]=q;return q
		xp=x._ppow_h([0,1,0,0,0,0],p,p);xp[1]=(xp[1]-1)%p;gl=x._pgcd(xp,x.H_COEFFS,p)
		if D(gl)-1 not in(3,6):pi[p]=('ns',D(gl)-1);return pi[p]
		rs=u(x._roots_mod(gl,p));i3=o(3,-1,p);sn=f();om0={};zb={}
		for r0 in rs:
			pw=[1];r_=1
			for _ in j(5):r_=r_*r0%p;pw.append(r_)
			zb[r0]=Q(SP(x.ZK_NUM[k],pw)*i3%p for k in J6)
		for r0 in rs:
			if r0 in sn:continue
			r1=ep(x.SIGMA_NUM,r0,p)*i3%p;r2=ep(x.SIGMA_NUM,r1,p)*i3%p
			if D({r0,r1,r2})!=3:continue
			sn.update((r0,r1,r2));wf=ep(x.W_COEFFS,r0,p)
			for(sd,bb)in((0,2*wf%p),(1,(wf+4)%p)):
				if bb and o(bb,(p-1)//2,p)==1:
					z=l2._sqrt_mod(o(bb,-1,p)if sd==0 else bb,p)
					if z>0:
						z=U(z,p-z);ok=(sd,p,r0,z)
						for(r_,z_)in((r0,z),(r2,p-z),(r1,z),(r0,p-z),(r2,z),(r1,p-z)):om0[sd,r_,z_]=ok
		pi[p]=('sp',rs,om0,zb);return pi[p]
	def xc(a,b,f0,f1):
		cs=f()
		for(sd,fd)in((0,f0),(1,f1)):
			for p in fd:
				inf=gp(p)
				if inf is q or inf[0]!='sp':continue
				om0,zb=inf[2],inf[3]
				for r0 in inf[1]:
					zv=zb[r0];va,vb=SP(a,zv)%p,SP(b,zv)%p
					if vb==0:
						if va==0:return q
						continue
					ob=om0.get((sd,r0,va*o(vb,-1,p)%p))
					if ob is not q:cs.add(ob)
		return cs
	rg=random.Random(20261208);pl=[];se=f()
	for _ in j(3000):
		v=Q(rg.choice((-2,-1,-1,0,0,0,0,1,1,2))for _ in J6)
		if not e(v):continue
		if AD(z for z in v if z)<0:v=Q(-z for z in v)
		if v in se:continue
		se.add(v);nv=on(v)
		if 3<=nv<=800:pl.append((nv,v))
	pl.sort();e0=[v for(_,v)in pl[:135]];s2=[om(v,v)for v in e0];w20=[om(w2,v)for v in s2];w40=[om(w4,v)for v in s2];Bc=1500000;bc=400;lb=LG(Bc);pool=[];sr0=f()
	for a in j(D(e0)):
		a0,a2,wa=e0[a],s2[a],w20[a]
		for b in j(a+1,D(e0)):
			b0_,b2,wb=e0[b],s2[b],w40[b];nf=on([wa[k]-b2[k]for k in J6])
			if nf<=1:continue
			f0=ff(nf,Bc)
			if f0 is q:continue
			ng=on([a2[k]-wb[k]for k in J6])
			if ng<=1:continue
			f1=ff(ng,Bc)
			if f1 is q:continue
			cs=xc(a0,b0_,f0,f1)
			if cs is not q and D(cs)>=2:
				fs=frozenset(cs)
				if fs not in sr0:sr0.add(fs);pool.append((fs,nf,ng))
	pr=[(0,)*6]
	for a in j(1,6):
		for s0 in(1,-1):v=[0]*6;v[a]=s0;pr.append(Q(v))
	for a in j(1,6):
		for b in j(a+1,6):
			for s1 in(1,-1):
				for s2_ in(1,-1):v=[0]*6;v[a]=s1;v[b]=s2_;pr.append(Q(v))
	sq=[];pc=503
	while D(sq)<90 and pc<20000:
		if x._isp(pc):
			inf=gp(pc)
			if inf and inf[0]=='sp':
				for((sd,rx,z),ob)in inf[2].items():
					if sd==0:sq.append((pc,rx,z,ob));break
		pc+=2
	dsc=[]
	for(q0,r0,z0,ob)in sq:
		if D(dsc)>=64:break
		u0,u1,v0,v1=gr(q0,0,z0,1);dt=u0*v1-u1*v0;pq=[ez(v,r0,q0)for v in pr];ht=0
		for ia in j(D(pr)):
			if ht:break
			ar,vr=pr[ia],pq[ia]
			for ib in j(D(pr)):
				br,vb=pr[ib],pq[ib];rh=(z0*vb-vr)%q0;k1,k2=J(rh*v1/dt),J(-rh*u1/dt);a0,b0=rh-k1*u0-k2*v0,-k1*u1-k2*v1
				if t(a0)>60 or t(b0)>60 or(a0==0 and ia==0)or(b0==0 and ib==0):continue
				av,bv=(a0,)+ar[1:],(b0,)+br[1:]
				if av==bv:continue
				a2,b2=om(av,av),om(bv,bv);nf0=on([om(w2,a2)[k]-b2[k]for k in J6])
				if nf0==0 or nf0%q0:continue
				nf=nf0//q0
				if nf<=1:continue
				f0=ff(nf,Bc)
				if f0 is q:continue
				ng=on([a2[k]-om(w4,b2)[k]for k in J6])
				if ng<=1:continue
				f1=ff(ng,Bc)
				if f1 is q:continue
				rc=xc(av,bv,f0,f1)
				if rc is q:continue
				dsc.append((ob,rc));ht=1;break
	lo0=[ob for p in j(5,bc)if x._isp(p)for inf in(gp(p),)if inf and inf[0]=='sp'for ob in u(f(inf[2].values()))]
	def c6m(ms0,sd0):
		r1=random.Random(sd0);T0=24;phs=[];om0=0;ek0=I;ol,oh,ah,pa=[],[],[],[];dg_={c:[]for c in lo0}
		for _ in j(T0):
			sub=r1.sample(pool,ms0);rl=[z[0]for z in sub];dg={};cr={}
			for(ix,r0)in A1(rl):
				for c in r0:dg[c]=dg.get(c,0)+1;cr.setdefault(c,[]).append(ix)
			al=[1]*ms0;qq=[c for(c,d)in dg.items()if d==1];na=ms0
			while qq:
				c=qq.pop()
				if dg[c]!=1:continue
				r0=AD((z for z in cr[c]if al[z]),-1)
				if r0<0:continue
				al[r0]=0;na-=1
				for oc in rl[r0]:
					dg[oc]-=1
					if dg[oc]==1:qq.append(oc)
			ph=P-na/ms0;phs.append(ph);cc={c for(c,d)in dg.items()if d>=2};uf=G(LG(z[1])for z in sub)/(ms0*lb);ug=G(LG(z[2])for z in sub)/(ms0*lb);la=lambda sd,p:6.*ms0/p*x.kappa_rho(uf if sd==0 else ug,LG(p)/lb)*(P-ph)
			for c in lo0:d0=dg.get(c,0)if c in cc else 0;dg_[c].append(d0);om0+=0 if d0 else 1;ek0+=ek(la(c[0],c[1]))
			for(ob,rc)in dsc:
				if ob in cc:continue
				lc=[c for c in rc if c[1]<bc];hc=[c for c in rc if c[1]>=bc];ol.append(G(1 for c in lc if c not in cc));oh.append(G(1 for c in hc if c not in cc));ah.append(D(hc));pa.append(G(ek(la(c[0],c[1]))for c in lc))
		fn=D(ol);mph=G(phs)/T0;eo=om0/(T0*D(lo0));ep0=ek0/(T0*D(lo0));ms=lambda v:(G(v)/fn,SQ(G((z-G(v)/fn)**2 for z in v)/(fn*(fn-1))));mo,se0=ms(ol);mt,st0=ms([a+b for(a,b)in l(ol,oh)]);mpa,mah,moh=G(pa)/fn,G(ah)/fn,G(oh)/fn;pf=[G((z-G(ds)/T0)**2 for z in ds)/((T0-1)*(G(ds)/T0))for ds in dg_.values()if G(ds)>0];ok=D(dsc)==64 and fn>=400 and mph>.88 and eo<=ep0 and mo+3.*se0<=mpa and moh<=mah and mt+3.*st0<=mpa+mah;return ok,h(B=Bc,B_cut=bc,pool_rels=D(pool),sub_rels=ms0,trials=T0,mean_peel_h=J(mph,5),all_lo_orbs_tested=D(lo0),all_lo_emp_omit=J(eo,4),all_lo_ek_pred=J(ep0,4),per_ideal_fano_mean=J(G(pf)/D(pf),4),adaptive_desc_n=fn,skipped_below_cutoff=0,obs_lo_mean=J(mo,4),obs_lo_3se_ub=J(mo+3.*se0,4),pred_ek_lo=J(mpa,4),obs_hi_mean=J(moh,4),all_hi_g1=J(mah,4),obs_tot_3se_ub=J(mt+3.*st0,4),pred_tot_ek=J(mpa+mah,4))
	ok1,m1=RM(22,44);ok2,m2=RM(15,30);ok3,m3=c6m(740,20261209);ok4,m4=c6m(465,20261210);ps0=m3['mean_peel_h']<.996012<m4['mean_peel_h'];dom_ok=AE((P+v)*F.exp(-v)<=L(.005,U(P,2./(v*v)))+1e-15 for v in(.01,.1,.5,1.,1.5,2.,2.5,2.6,3.,5.,10.,50.,200.));Aa=AE(z['ratio']<P for z in km)and ok1 and ok2 and ok3 and ok4 and ps0 and dom_ok;return h(ok=Aa,g_hi_one_enforced=g,zero_below_cutoff_skips=g,synthetic_h5c_used=O,ek_molloy_cooper_2core_used=g,floored_2overlam2_dominates_ek=dom_ok,c6_6orb_multitrial_ok=ok3 and ok4 and ps0,peel_straddles_prod=ps0,exact_smooth_6regimes=km,mini_real_peel=m1,mini_heavy_peel=m2,c6_6orb_mt_lo=m3,c6_6orb_mt_hi=m4)
from exact_levels import verify_cogentic_stnfs_lemmas