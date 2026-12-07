_Z='sq162_g';_Y='sq213_f';_X='t4_geom';_W='special_q';_V='descent';_U='default';_T='plan59';_S=True;_R='f';_Q=False;_P=1.;_O=None;_N='g';_M=_V;_L=_W;_K=_X;_J=_T;_I=_U;_H=_Y;_G=_Z;_F=_R;_E=_S;_D=_Q;_C=_P;_B=_N;_A=_O;U='ctrl_max_over';V='ctrl_runs_over_0024';T='zero_or_dup';S='missing';R='exact_levels';L='max_over';Q='exact_nodes';P=tuple;G=set;I=max;D=len;C=_C;E=sum;A=range;import math as H,random,json,sys,time;from fractions import Fraction as F;W,j,M=1<<32,1<<38,(1<<64)-1
def h(r2):
	B=r2-1
	if B==0:return H.isqrt(1<<52)+1
	A=64-B.bit_length();C=B<<A>>53;D=(C+1<<53-A)-1 if A<=53 else C>>A-53;return H.isqrt(D+1<<52)+1
def K(G):
	E=D(G);F=[1]+[0]*E;H=[[0]*E for A in A(E)]
	for B in A(E):
		for C in A(B+1):
			I=G[B][C]
			for J in A(C):I=(F[J+1]*I-H[B][J]*H[C][J])//F[J]
			if C<B:H[B][C]=I
			else:F[B+1]=I
	return F,H
def k(G,T,exact):
	C=12;B,V=K(G);l=[[(V[D][A]<<32)//B[A+1]if D>A else 0 for A in A(C)]for D in A(C)];X=[min(M,(B[A+1]<<64)//(B[A]*T))for A in A(C)];m=[((B[A]*T<<38)+B[A+1]-1)//B[A+1]for A in A(C)];I=[0]*C
	for D in A(C-1,-1,-1):I[D]=H.isqrt((B[D]*T+B[D+1]-1)//B[D+1])+1+E((I[A]+1)//2 for A in A(D+1,C))
	n=[E(I[A]for A in A(B+1,C))+1 for B in A(C)];S=(B[2]<<38)//(B[1]*T);o=[exact and B[A+1]>=T*B[A]for A in A(C)];F=[0]*C;Y=[];Z=dict(exact_nodes=0)
	def J(k,rem,az):
		G=az;I=rem;K=-E(l[A][k]*F[A]for A in A(k+1,C))
		if o[k]:
			Z[Q]+=1;p=E(V[A][k]*F[A]for A in A(k+1,C));a=T*B[k]*B[k+1];b=I*a;L,M=divmod(-p,B[k+1])
			if M==0 and I==j and B[k+1]==T*B[k]and(not G or L-1>=0):F[k]=L-1;J(k-1,0,G and L-1==0)
			for(D,c)in((L,M),(L+1,B[k+1]-M)):
				if G and D<0:continue
				d=j*c*c
				if d<=b:F[k]=D;J(k-1,(b-d)//a,G and D==0)
			F[k]=0;return
		q=(I*m[k]>>64)+1;e=h(q);N=n[k];H=(1 if k==0 else 0)if G else K-N-e+W-1>>32;O=K+N+e>>32
		if k==0:
			for D in A(H,O+1):F[0]=D;Y.append(P(F))
		elif k==1:
			M=O-H+1;R=abs((H<<32)-K)>>13;U=I+(2*M*N*S>>32)+2+937*(O-H)+1-(R*R*X[1]>>64);f=((2*H+1)*W-2*K)*S>>32
			for D in A(H,O+1):
				if U>=0:F[1]=D;J(0,U,G and D==0)
				U-=f;f+=2*S
		else:
			for D in A(H,O+1):
				g=abs((D<<32)-K);R=(g-N if g>N else 0)>>13;i=R*R*X[k]>>64
				if i<=I:F[k]=D;J(k-1,I-i,G and D==0)
		F[k]=0
	J(C-1,j,_E);return Y,Z,B
def b(G,T):
	B=12;C,E=K(G);R=[F(C[A+1],C[A])for A in A(B)];S=[[F(E[D][A],C[A+1])for A in A(B)]for D in A(B)];I=[];D=[0]*B;M=[C[A+1]for A in A(B)];N=[[E[A][C]for A in A(B)]for C in A(B)];J=H.lcm(*(C[A]*C[A+1]for A in A(B)));O=[J//(C[A]*C[A+1])for A in A(B)];Q=H.isqrt
	def L(k,rem):
		C=M[k];F=O[k];E=0;K=N[k]
		for G in A(k+1,B):E+=K[G]*D[G]
		H=Q(rem//F)
		for J in A((-E-H+C-1)//C,(-E+H)//C+1):
			D[k]=J
			if k:L(k-1,rem-F*(J*C+E)**2)
			else:I.append(P(D))
		D[k]=0
	L(B-1,T*J);return I
def O(x):
	for A in x:
		if A:return x if A>0 else P(-A for A in x)
	return x
o=[[1/30,1/25,1/28,1.3,C,.8,2.5,1.9,1.5,1.15,.9,3.],[1/20,1/22,1/18,C,.78,2.2,1.7,1.3,C,4.,3.,2.3],[1/40,1/35,1/30,.9,1.6,1.25,.95,.75,1.8,1.4,1.05,2.6],[1/12,1/15,1/10,2.9,2.2,1.7,1.3,C,.76,.6,.5,.45],[1/60,1/50,1/45,1.01,.76,.6,.5,1.2,.9,3.5,2.6,2.]]
def main(runs=16,seed=7):
	c=time.time();P=random.Random(seed);B=dict(runs=0,ref_points=0,exact_levels=0,exact_nodes=0,missing=0,extra=0,zero_or_dup=0,max_over=-C,ctrl_runs_over_0024=0,ctrl_max_over=-C)
	for d in A(runs):e=o[d%D(o)];F=P.randrange(1<<23,1<<25);M=[I(1,H.isqrt(int(A*F)))for A in e];W=[[M[B]if A==B else P.randint(-(M[A]//2),M[A]//2)if A<B else 0 for A in A(12)]for B in A(12)];K=[[E(W[B][A]*W[C][A]for A in A(12))for C in A(12)]for B in A(12)];N=G(O(A)for A in b(K,F)if any(A));J,f,X=k(K,F,_E);Y=G(J);g=H.sumprod;Z=lambda x:E(x[A]*g(K[A],x)for A in A(12));B['runs']+=1;B['ref_points']+=D(N);B[Q]+=f[Q];B[R]+=E(X[A+1]>=F*X[A]for A in A(3,12));B[S]+=D(N-G(O(A)for A in Y));B['extra']+=D(G(O(A)for A in Y)-N);B[T]+=E(not any(A)for A in J)+D(J)-D(G(O(A)for A in J));B[L]=I(B[L],I((Z(A)/F-1 for A in J),default=-C));h,i,i=k(K,F,_D);a=I((Z(A)/F-1 for A in h),default=-C);B[V]+=a>.0024;B[U]=I(B[U],a)
	B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[V]>0;B['seconds']=round(time.time()-c,3);return B
_T56_C={};_BC_C={};FP_DESC_LEAF=8.25;FP_DESC_NODES=32,28,30,32,34,36,38,40,42,44,46,48;FP_DESC_GK_UB=_C,1.35,1.65,2.,2.3,2.45,2.55,2.45,2.15,1.85,1.55,1.35;FP_DESC_ENV=1.05;_VS12=[H.pi**(A/2.)/H.gamma(A/2.+_C)for A in A(13)];_FP_H2_C={};_FP_AK_C={}
def fp_desc_h2_ir(R,P1,J,ns,sh):
	B=P1;C=R,B,J,ns,sh
	if C in _FP_H2_C:return _FP_H2_C[C]
	D=B,J,FP_DESC_GK_UB
	if D not in _FP_AK_C:F=64;G=(J-B)/F;P=H.log;I=_VS12;Q=FP_DESC_NODES;S=FP_DESC_GK_UB;K=[P((B+(A+1)*G)/(B+A*G))for A in A(F)];T=[B+(A+1)*G for A in A(F)];_FP_AK_C[D]=E(K)+.002,[Q[A-1]*(I[12-A]/I[12])*S[A]*(E(2.**(A*B/12.)*C for(B,C)in zip(T,K))+.002*2.**(A*J/12.))for A in A(1,12)]
	U,V=_FP_AK_C[D];L=_C/R;M=L;N=.0
	for W in V:N+=W*M;M*=L
	O=ns*(sh*U+FP_DESC_ENV*N);_FP_H2_C[C]=O;return O
def theta_5_6(rmax=117):
	B=rmax
	if B in _T56_C:return _T56_C[B]
	E=B*B;F=[0]*(E+1);C=0
	while C*C<=E:F[C*C]+=1 if C==0 else 2;C+=1
	import struct as I
	def G(a,b):B='little';A=D(a);C=int.from_bytes(I.pack(f"<{A}Q",*a),B);E=int.from_bytes(I.pack(f"<{A}Q",*b),B);F=(C*E&(1<<64*A)-1).to_bytes(8*A,B);return list(I.unpack(f"<{A}Q",F))
	J=G(F,F);K=G(J,J);L=G(K,F);M=G(K,J);N=[0]*(E+1);O=[0]*(E+1);P=Q=0
	for H in A(E+1):P+=L[H];Q+=M[H];N[H]=P;O[H]=Q
	_T56_C[B]=L,M,N,O;return _T56_C[B]
def banded_cell_ir(R,J,ns,sh,sc,zr,UR,cl,cb,ca):
	D=ns;M=R,J,D,sh,sc,zr,UR,cl,cb,ca
	if M in _BC_C:return _BC_C[M]
	d,d,N,F=theta_5_6(I(117,R));Q=R*R;O=F[Q];G=_A;S=H.log
	for B in(16,24,32,48,64):
		C=[A*Q//B for A in A(B+1)];T=[(F[C[1]]-1)//2+1]+[(F[C[A+1]]-F[C[A]])//2 for A in A(1,B)];P=E(T[A]*F[C[B-A]]for A in A(B))/UR;e=E(T);U=N[C[1]]+E(N[C[A+1]]+N[C[A]]for A in A(1,B));f=(U+1)//2+B
		for K in A(22,38):
			L=2.**K;V=8.*O+8.*(B+1)*L
			if V>2.**62/16.:continue
			W=1.26*L/S(L);X=D*W*(cl*O+54.*U+4.*B*L)/UR;Y=D*W*(27.*f+cb*e)/UR;Z=P*D*(S(K/8.)+.02)*ca;a=fp_desc_h2_ir(R,float(K),float(J),D,sh);b=P*(sc+zr);c=X+Y+Z+a+b
			if G is _A or c<G[0]:G=c,B,K,P,X,Y,Z,a,b,H.log2(V),H.log2(O)
	_BC_C[M]=G;return G
def _sq_bases(Mm,DC,n_per_side):
	F=n_per_side;C=Mm;O=C.load_data();P=C.build_exact_int_geom(O[_X])[0];K=C.load_witnesses()[_W];Q=[A for A in K if A[0]==_N][:F]+[A for A in K if A[0]==_R][:F];G=[]
	for(L,H)in enumerate(Q):
		D=_Z if L==0 else _Y if L==F else _O
		if D and D in DC._SQ_BASIS_CACHE:G.append(DC._SQ_BASIS_CACHE[D]);continue
		B,R,S=C.b62d(H[1]),C.b62d(H[2]),C.b62d(H[3]);T=pow(3,-1,B);U=[pow(R,A,B)for A in A(6)];M=[E(C.ZK_NUM[D][A]*U[A]for A in A(6))*T%B for D in A(6)];I=M+[-S*A%B for A in M];N=pow(I[0],-1,B);J=[[B if A==0 else 0 for A in A(12)]]+[[-I[C]*N%B-(B if-I[C]*N%B>B//2 else 0)if A==0 else 1 if A==C else 0 for A in A(12)]for C in A(1,12)];DC.bareiss_lll_12d(J,P,1,1,_Q,11,40,(9,10));G.append(J)
		if D:DC._SQ_BASIS_CACHE[D]=J
	return G
def verify_desc_fp_emu(kpath,Mm,DC,mode=_U,sqs=_O):
	T=DC;J=sqs;B=Mm;BG=time.time();import re,stor_bound as BH,v20_lat_b2 as Q,boot_dp as z;F=(1<<64)-1;BI=1<<63;U=mode=='full';BJ=BH.ko(kpath).read().splitlines()
	def g(seg):
		E=[];F=_Q;B=_O
		for C in BJ:
			A=C.split('//',1)[0].strip()
			if C.strip().startswith('//@seg '):F=C.strip().split()[1]==seg;continue
			if C.strip().startswith('//@end'):F=_Q;continue
			if not F or not A or A.startswith('.global'):continue
			if A.startswith('.rept '):B=int(A.split()[1]),[];continue
			if A=='.endr':E.extend(B[1]*B[0]);B=_O;continue
			(B[1]if B is not _O else E).append(A)
		H={};G=[]
		for A in E:
			if A.endswith(':'):H[A[:-1]]=D(G)
			else:G.append(A)
		return G,H
	BK=re.compile(',(?![^\\[]*\\])').split
	def h(cd,lb,r0,mem,bmem=_O):
		b='a';a='wzr';Z='xzr';W='[]';U='#';Q=mem;J=[0]*32;N=R=V=S=O=Y=0;f=D(cd)
		for(g,H)in r0.items():J[g]=H&F
		T=lambda t:31 if t in(Z,a)else int(t[1:]);C=lambda t:0 if t in(Z,a)else J[int(t[1:])]&4294967295 if t[0]=='w'else J[int(t[1:])];I=lambda t,v:_O if t in(Z,a)else J.__setitem__(int(t[1:]),v&(4294967295 if t[0]=='w'else F));M=lambda t:int(t.lstrip(U),0);h=[(B,[A.strip()for A in BK(A)]if A else[])for(B,A)in((A.split(_O,1)+[''])[:2]for A in cd)]
		while O<f:
			Y+=1;assert Y<=50000;E,B=h[O];O+=1
			if E=='ret':break
			elif E=='mov':I(B[0],M(B[1])if B[1].startswith(U)else C(B[1]))
			elif E=='ld64b':
				K=T(B[0]);L=J[T(B[1].strip(W))];assert L%64==0
				for c in A(8):J[K+c]=Q.get(L+8*c,0)
			elif E=='ldadd':L=J[T(B[2].strip(W))];d=Q.get(L,0);Q[L]=d+C(B[0])&F;I(B[1],d)
			elif E=='staddb':L=J[T(B[1].strip(W))];bmem[L]=bmem.get(L,0)+C(B[0])&255
			elif E=='str':Q[J[T(B[1].strip(W))]]=C(B[0])
			elif E=='ldr':X=[A.strip()for A in B[1].strip(W).split(',')];L=J[T(X[0])]+(C(X[1])<<M(X[2].split()[1])if D(X)==3 else 0);I(B[0],Q.get(L&F,0))
			elif E in('add','adds','sub','subs'):
				G=C(B[1]);H=M(B[2])if B[2].startswith(U)else C(B[2]);e=G+H if E[0]==b else G-H;K=e&F
				if E[-1]=='s':R=int(K==0);N=K>>63;V=int(e>F)if E[0]==b else int(G>=H);S=((~(G^H)if E[0]==b else G^H)&(G^K))>>63&1
				I(B[0],K)
			elif E=='cmp':G=C(B[0]);H=M(B[1])if B[1].startswith(U)else C(B[1]);K=G-H&F;R=int(K==0);N=K>>63;V=int(G>=H);S=((G^H)&(G^K))>>63&1
			elif E=='cneg':H=C(B[1]);I(B[0],-H&F if N and B[2]=='mi'else H)
			elif E=='csel':I(B[0],C(B[1])if V==0 and B[3]=='lo'else C(B[2]))
			elif E=='lsl':I(B[0],C(B[1])<<(M(B[2])if B[2].startswith(U)else C(B[2])&63)&F)
			elif E=='lsr':I(B[0],C(B[1])>>(M(B[2])if B[2].startswith(U)else C(B[2])&63))
			elif E=='asr':G=C(B[1]);I(B[0],(G-(1<<64)if G>=BI else G)>>M(B[2])&F)
			elif E=='orr':I(B[0],C(B[1])|C(B[2])<<(M(B[3].split()[1])if D(B)==4 else 0))
			elif E=='clz':G=C(B[1]);I(B[0],64 if G==0 else 64-G.bit_length())
			elif E=='mul':I(B[0],C(B[1])*C(B[2])&F)
			elif E=='umulh':I(B[0],C(B[1])*C(B[2])>>64)
			elif E=='madd':I(B[0],C(B[3])+C(B[1])*C(B[2])&F)
			elif E=='tbnz':
				if C(B[0])>>M(B[1])&1:O=lb[B[2]]
			elif E=='cbz':
				if C(B[0])==0:O=lb[B[1]]
			elif E=='b':O=lb[B[0]]
			elif E.startswith('b.'):
				P=E[2:];i=V==0 if P=='lo'else V==1 if P=='hs'else R==1 if P=='eq'else R==0 if P=='ne'else N!=S if P=='lt'else N==S if P=='ge'else R==0 and N==S if P=='gt'else R==1 or N!=S
				if i:O=lb[B[0]]
			else:raise RuntimeError(E)
		return J,Q,Y
	BL,BM=g('desc_fp_leaf4');BN,BO=g('desc_fp_apply8');BP,BQ=g('desc_fp_line');BR,BS=g('desc_fp_node');M=0;A0=random.Random(20261207);A1=1<<40;Ab=1<<44;A2=1<<48
	for(BT,i)in((85,32),(103,40)):
		A3=2*BT+1;A4=3;Ac=1+A3+2*A3*A3;K={A1+8*A*A4:Ab+65536*A for A in A(i+4)};Ad={};A5={};Ae=17;C,K,BU=h(BL,BM,{1:8,2:A1,5:100,6:i,26:8*A4,27:Ac},K);M+=int(BU>5.5*i+8);A6=1<<46
		for V in A(i):
			W=Ab+65536*V;M+=int(K[A1+8*V*A4]!=W+8)+int(K[W]!=100+V*Ac)
			if V<32:K[A6+8*V]=K[W];A5[A2+K[W]]=A5.get(A2+K[W],0)+Ae&255
		C,K,BV=h(BN,BO,{15:A6,12:A6+256,24:A2,29:Ae},K,Ad);M+=int(BV!=81)+int(Ad!=A5)
	BW=B.load_data();Af=[[int(B==A)for A in A(6)]for B in A(6)];Ag=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4)
	if J is _O:J=_sq_bases(B,T,2 if U else 1)
	BX=D(J)>=(4 if U else 2);BY=lambda cs,x,p:E(B*pow(x,A,p)for(A,B)in enumerate(cs))%p;N=H.sumprod
	def X(nb,sd):
		P,R=1<<nb-1,(1<<nb)-1
		while _S:
			A=A0.randrange(P,R)|1
			if A&7 in(1,3)and B._isp(A):
				F=B._ppow_h([0,1,0,0,0,0],A,A);F[1]=(F[1]-1)%A;K=B.H_COEFFS if not any(F)else B._pgcd(F,B.H_COEFFS,A)
				if D(K)>1:
					for G in sorted(B._roots_mod(K,A)):
						C=BY(B.W_COEFFS,G,A)
						if sd==_N:
							H=-((B.U_BN254+1)%A*C+2)%A
							if H and pow(H,(A-1)//2,A)==1:
								L=Q._sqrt_mod(H,A)
								if L>0:return A,G,L
						else:
							M=[(-5-2*C)%A,(-4-7*C)%A,(30+6*C)%A,(8+5*C)%A,1];E=B._ppowmod([0,1],A,M,A);E+=[0]*I(0,2-D(E));E[1]=(E[1]-1)%A;N=B._pgcd(E,M,A)
							if D(N)>1:
								for J in sorted(B._roots_mod(N,A)):
									if J and pow(J,(A-1)//2,A)==1:
										O=Q._sqrt_mod(J,A)
										if O>0:return A,G,O
	def BZ(ab):I,R,C,S=B.ZK_NUM,B.W_COEFFS,B._mh_int,B._norm_Kh_exact;J=[E(ab[A]*I[A][B]for A in A(6))for B in A(6)];K=[E(ab[6+A]*I[A][B]for A in A(6))for B in A(6)];G=[A//3 for A in C(J,J)];H=[A//3 for A in C(K,K)];D=[A//3 for A in C(G,G)];F=[A//3 for A in C(H,H)];L=[A//3 for A in C(G,H)];T=[A//3 for A in C(D,D)];M=[A//3 for A in C(F,F)];N=[A//3 for A in C(D,L)];O=[A//3 for A in C(D,F)];P=[A//3 for A in C(L,F)];U=[T[A]+8*N[A]+30*O[A]-4*P[A]-5*M[A]for A in A(6)];V=C(R,[5*N[A]+6*O[A]-7*P[A]-2*M[A]for A in A(6)]);Q=abs(S([U[A]+V[A]for A in A(6)]));assert Q%729==0;return Q//729
	def Y(Bs,sd,pp,xh,rt):C=pp;I=pow(3,-1,C);J=[pow(xh,A,C)for A in A(6)];D=[E(B.ZK_NUM[D][A]*J[A]for A in A(6))*I%C for D in A(6)];F=[(rt*N(D,A[:6])-N(D,A[6:]))%C for A in Bs]if sd==_N else[(N(D,A[:6])-rt*N(D,A[6:]))%C for A in Bs];G=next(A for A in A(12)if F[A]);H=pow(F[G],-1,C);return[[C if A==G else 0 for A in A(12)]]+[[-F[B]*H%C-(C if-F[B]*H%C>C//2 else 0)if A==G else int(A==B)for A in A(12)]for B in A(12)if B!=G]
	A7=1<<38;Ba=1<<32;Ah=1<<50;Bb={Ah+8*B:A for(B,A)in enumerate(Q.AE)if A}
	def Ai(Bl,R,collect=_Q):
		M=collect;O,B,a=T.bareiss_lll_12d(Bl,Af,1,1,_Q,9,32,Ag[1:],_S);G=R*R;S=[min(F,(B[A+1]<<64)//(B[A]*G))for A in A(12)];J=[((B[A]*G<<38)+B[A+1]-1)//B[A+1]for A in A(12)];K=[0]*12
		for D in A(11,-1,-1):K[D]=H.isqrt((B[D]*G+B[D+1]-1)//B[D+1])+1+E((K[A]+1)//2 for A in A(D+1,12))
		U=[E(K[A]for A in A(B+1,12))+1 for B in A(12)];V=[[(a[A][C]<<32)//B[C+1]for A in A(C+1,12)]for C in A(12)];W=[0]*12;X=[0]*12;L=0;C=[0]*12;Y=set()if M else _O
		def Z(k,rm,rk,az):
			nonlocal L;W[k]+=1;H=-N(V[k],C[k+1:])if k<11 else 0;F=U[k];B=H-F-rk+Ba-1>>32;G=H+F+rk>>32
			if az:B=I(B,1 if k==0 else 0)
			if G<B:return
			if k==0:
				L+=G-B+1
				if M:
					for D in A(B,G+1):C[0]=D;Y.add(P(E(C[A]*O[A][B]for A in A(12))for B in A(12)))
					C[0]=0
				return
			b,c=S[k],J[k-1]
			for D in A(B,G+1):
				K=abs((D<<32)-H);R=K-F>>13 if K>F else 0;T=R*R*b>>64
				if T<=rm:a=rm-T;C[k]=D;Z(k-1,a,Q.Al((a*c>>64)+1),az and D==0)
				else:X[k]+=1
			C[k]=0
		Z(11,A7,Q.Al((A7*J[11]>>64)+1),_S);return O,B,S,J,U,V,W,X,L,Y
	Bc,Bd,Be=X(27,_N);A8=12 if U else 8;A9,Bz,Aj,Ak,Z,C,C,C,C,Bf=Ai(Y(J[0],_N,Bc,Bd,Be),A8,_S);Al=z.ctx();AA=AB=AC=AD=0;j=_Q
	for Am in(36,59,63)if U else(36,63):
		L,An,Ao=X(Am,_N)
		for Ap in J[:2]:
			for AE in Y(Ap,_N,L,An,Ao)[:4]:AA+=1;AB+=int(z.ng(Al,[E(AE[A]*Ap[A][B]for A in A(12))for B in A(12)])%L!=0)
		if not j:Bg=pow(3,-1,L);Bh=[pow(An,A,L)for A in A(6)];Aq=[E(B.ZK_NUM[C][A]*Bh[A]for A in A(6))*Bg%L for C in A(6)];AF=[(N(Aq,A[:6])-Ao*N(Aq,A[6:]))%L for A in J[0]];AG=next(A for A in A(12)if AF[A]);Ar=(AG+1)%12;AH=[0]*12;AH[AG]=-AF[Ar]*pow(AF[AG],-1,L)%L;AH[Ar]=1;j=z.ng(Al,[E(AH[A]*J[0][A][B]for A in A(12))for B in A(12)])%L!=0
		As,Bi,Bj=X(Am,_R)
		for AE in Y(J[1],_R,As,Bi,Bj)[:4]:AC+=1;AD+=int(BZ([E(AE[A]*J[1][A][B]for A in A(12))for B in A(12)])%As!=0)
	Bk=[[N(A9[B],A9[A])for A in A(12)]for B in A(12)];At=lambda v:v if next((A for A in v if A!=0),0)>0 else P(-A for A in v);AI={At(P(E(B[A]*A9[A][C]for A in A(12))for C in A(12)))for B in b(Bk,A8*A8)if any(B)};Au=AI.issubset({At(A)for A in Bf})and D(AI)>0;k=l=m=0
	for G in A(1,12):
		for Av in(-1,0,1):
			Aw=A0.randrange(-(1<<33),1<<33);n=A0.randrange(1,A7);O,C,Ax=h(BR,BS,{19:Av&F,21:Aw&F,22:n,23:Aj[G],24:Z[G],25:Ak[G-1],28:Ah},Bb);k=I(k,Ax);Ay=I(0,abs((Av<<32)-Aw)-Z[G])>>13;AJ=Ay*Ay*Aj[G]>>64
			if AJ>n:l=I(l,Ax);M+=int(O[0]!=F)
			else:M+=int(O[0]!=n-AJ)+int(O[1]!=Q.Al(((n-AJ)*Ak[G-1]>>64)+1))
	o=(25**4-1)//2
	for(AK,AL,Bl,Bm)in((0,1<<33,o+50,3),(1<<32,1<<33,o-50,-3),(0,1<<34,o,5)):O,C,Bn=h(BP,BQ,{9:AK&F,7:AL,26:Z[0],27:(1<<32)-1,10:Bl,11:Bm&F,12:o},{});m=I(m,Bn);Az=AK-Z[0]-AL+(1<<32)-1>>32;A_=AK+Z[0]+AL>>32;M+=int(O[0]!=Az&F)+int(O[1]!=A_&F)+int(O[2]!=I(0,A_-Az+1))
	a=36,40,44,48,52,56,59,63;B0=8;AM=72;AN=B1=AO=p=q=.0;B2=[];R={A:[]for A in A(1,12)}
	for(r,c)in enumerate(a):
		Bo=36. if r==0 else .5*(a[r-1]+c);Bp=63. if r==D(a)-1 else .5*(c+a[r+1]);s=H.log(Bp/Bo);S=[];AP=[];AQ={A:[]for A in A(1,12)}
		for t in A(B0):
			d=_N if t&1==0 else _R;e,AR,AS=X(c,d);C,u,C=T.bareiss_lll_12d(Y(J[t%D(J)],d,e,AR,AS),Af,1,1,_Q,9,32,Ag[1:],_S);v=e**(_P/12.)
			for G in A(1,12):B3=H.sqrt(u[G])/(v**G*FP_DESC_GK_UB[G]);AQ[G].append(B3);R[G].append(B3)
			S.append(E(FP_DESC_NODES[A-1]*(_VS12[12-A]/_VS12[12])*H.sqrt(u[A])/AM**A for A in A(1,12)));AP.append(FP_DESC_ENV*E(FP_DESC_NODES[A-1]*(_VS12[12-A]/_VS12[12])*FP_DESC_GK_UB[A]*(v/AM)**A for A in A(1,12)))
		for G in A(1,12):q=I(q,E(AQ[G])/D(AQ[G]))
		w=E(S)/D(S);Bq=E((A-w)**2 for A in S)/I(1,D(S)-1)/D(S);AT=E(AP)/D(AP);p=I(p,w/AT);B2.append(round(w/AT,4));AN+=s*w;B1+=s*s*Bq;AO+=s*AT
	Br=AN/AO;B4=(AN+4.*H.sqrt(B1))/AO;B5=[round((Bs:=E(R[A])/D(R[A]))+4.*H.sqrt(E((A-Bs)**2 for A in R[A])/I(1,D(R[A])-1)/D(R[A])),4)for A in A(1,12)];B6=I(B5);AU=B4<=_P and p<=_P and B6<=_P and q<=_P;Bt=dict(n_lattices=B0*D(a),R_ref=AM,weighted_obs_over_mod=round(Br,4),weighted_4se_over_mod=round(B4,4),max_bin_ov_ratio=round(p,4),bin_ov_ratios=B2,per_k_4se_ratios=B5,max_k_4se_ratio=B6,max_kb_mean_ratio=round(q,4),ok=AU);import fd_bounds as B7;B8=all(44<=A[7]<=103 for A in BW[_V][_T])and all(44<=A<=103 for A in B7.BOT_R_F+B7.BOT_R_G);Bu=((_N,103,63,2),(_N,84,62,2),(_N,72,62,2),(_R,72,62,2),(_N,50,54,2),(_R,44,52,2))if U else((_N,103,63,1),(_N,84,62,1),(_N,72,62,1),(_R,72,62,1),(_N,50,54,1),(_R,44,52,1));AV=[];AW=[];f=[];AX=AY=AZ=B9=0;BA=[]
	for(d,x,c,Bv)in Bu:
		BA.append(x)
		for t in A(Bv):e,AR,AS=X(c,d);C,u,C,C,C,C,Aa,BB,y,C=Ai(Y(J[t%D(J)],d,e,AR,AS),x,_Q);B9+=1;AX+=y;AY+=E(Aa);AZ+=E(BB);Bw=E(FP_DESC_NODES[A]*Aa[A]for A in A(12))/I(1,y);BC=E(FP_DESC_NODES[A]*(Aa[A]+BB[A])for A in A(12))/I(1,y);BD=E(FP_DESC_NODES[A-1]*(_VS12[12-A]/_VS12[12])*H.sqrt(u[A])/x**A for A in A(1,12))+FP_DESC_NODES[11]/I(1,y);v=e**(_P/12.);Bx=FP_DESC_ENV*E(FP_DESC_NODES[A-1]*(_VS12[12-A]/_VS12[12])*FP_DESC_GK_UB[A]*(v/x)**A for A in A(1,12));AV.append(Bw/BD);AW.append(BC/BD);f.append((BC+FP_DESC_LEAF)/(Bx+FP_DESC_LEAF))
	BE=B8 and I(AV)<=FP_DESC_ENV and I(AW)<=FP_DESC_ENV and E(f)/D(f)<=_P and AX>=20000;BF=all((2*A+1)**4//2+1<1<<36 and H.log2(8*((2*A+1)**4//2+1))<34. and H.log2(32768*((2*A+1)**4//2+1))<46. and H.log2((2*A+1)**8)<62. and H.log2(((2*A+1)**4//2+1)*(2*A+1)**8)<92. for A in(72,103));By=M==0 and BX and Au and AB==0 and AD==0 and AA>=16 and AC>=8 and j and k<=18 and l<=12 and m<=24 and 8.25<=T.SIEVE_HIT and AU and BE and BF;return dict(ok=By,mode=mode,errs=M,n_sq_bases=D(J),zero_miss_ok=Au,zero_miss_ref_pts=D(AI),norm_div_g_checked=AA,norm_div_g_errs=AB,norm_div_f_checked=AC,norm_div_f_errs=AD,wrong_sign_neg_ctrl_detected=j,leaf4_ir=5.5,apply8_ir=2.5,flush_ir=.25,total_leaf_ir=8.25,sieve_hit_budget=T.SIEVE_HIT,desc_fp_node_max_ic=k,desc_fp_node_rej_max_ic=l,desc_fp_line_max_ic=m,all_prod_radii_in_44_103=B8,h_fp_d1_ok=AU,h_fp_d1_sq=Bt,h_fp_d2_ok=BE,int_fp_radii_tested=sorted(set(BA)),int_fp_trees=B9,int_fp_total_leaves=AX,int_fp_total_nodes=AY,int_fp_total_rej_q_gt_rm=AZ,int_fp_rej_frac=round(AZ/I(1,AY),6),int_fp_obs_ov_over_dl_max=round(I(AV),4),int_fp_obs_ov_with_rej_over_dl_max=round(I(AW),4),int_fp_tot_over_ub_sq_mean=round(E(f)/D(f),4),ram_4d8d_ok=BF,ram_R103_total_log2=round(H.log2((207**4//2+1)*207**8),4),ram_R103_owner_log2=round(H.log2(207**8),4),elapsed_s=round(time.time()-BG,3))
def verify_cells_theta(dd,rmax=117):B=rmax;O,P,O,I=theta_5_6(B);Q=H.sumprod;G={A:(Q(P[:A*A+1],I[A*A::-1])-1)//2 for A in A(2,B+1)};E={int(A):B for(A,B)in dd['cells'].items()};C=sorted(A for A in E if 2<=A<=B);J=all(E[A]==G[A]for A in C);F=sorted({A[7]for A in dd[_T]});K=all(type(A)is int and A in E and 2<=A<=B for A in F);L=dict(E);L[C[D(C)//2]]+=1;M=not all(L[A]==G[A]for A in C);N=all(I[A*A]<=H.pi**3/6.*(A+H.sqrt(6.)/2.)**6 for A in A(2,B+1));return dict(ok=J and K and M and N and D(C)>=D(F),na6_gauss_ub_ok=N,keys_checked=D(C),rmax=B,largest_key_checked=C[-1],all_keys_exact=J,plan_rows=D(dd[_T]),plan_radii=D(F),plan_radius_min=F[0],plan_radius_max=F[-1],plan_radii_all_checked_keys=K,control_off_by_one_detected=M,unchecked_keys_above_rmax=[A for A in sorted(E)if A>B],cells4=E[4],cells4_theta=G[4])
def verify_band_d1(Mm,DC,kpath=_O,mode=_U):
	a=kpath;G=DC;C=Mm;x=time.time();y=C.load_data();M={int(A):B for(A,B)in y[_V]['cells'].items()};z,A0,z,J=theta_5_6(117);b=all(E(A0[A]//2*J[B*B-A]for A in A(1,B*B+1))+(J[B*B]-1)//2==M[B]for B in(20,35,58,67,80,90,103));c=all(B*B-(0 if D==0 else D*B*B//C+1)<=(C-D)*B*B//C for B in(20,35,58,72,90,103)for C in(16,24,32,48,64)for D in A(C));d=all(E([(J[B*B//C]-1)//2+1]+[(J[(A+1)*B*B//C]-J[A*B*B//C])//2 for A in A(1,C)])==(J[B*B]+1)//2 for B in(20,58,72,103)for C in(16,24,32,48,64));N=banded_cell_ir(72,54.4,2,G.SIEVE_HIT,G.SCAN,G.ZERO,M[72],C.C_LIST_B1,C.C_B1C_ROW,C.C_LAT_APPLY);I=banded_cell_ir(103,59.,2,G.SIEVE_HIT,G.SCAN,G.ZERO,M[103],C.C_LIST_B1,C.C_B1C_ROW,C.C_LAT_APPLY);e=N[9]<62. and N[10]<64. and I[9]<62. and I[10]<64.;K=A(-3,4);O=[(A,B,C,D,E,F)for A in K for B in K for C in K if(A1:=A*A+B*B+C*C)<=9 for D in K for E in K for F in K if A1+D*D+E*E+F*F<=9];f=[A for A in O if A>=(0,0,0,0,0,0)and any(A)];g=lambda cs,x,p:E(B*pow(x,A,p)for(A,B)in enumerate(cs))%p;P=[]
	for B in C._primes_upto(700):
		if B<=256:continue
		h=[A for A in A(B)if g(C.H_COEFFS,A,B)==0]
		if not h:continue
		i=h[0];j=-((C.U_BN254+1)*g(C.W_COEFFS,i,B)+2)%B
		if pow(j,(B-1)//2,B)==1:
			Q=next(A for A in A(1,B)if A*A%B==j);A2=pow(3,-1,B);A3=[pow(i,A,B)for A in A(6)];P.append((B,Q,[E(C.ZK_NUM[D][A]*A3[A]for A in A(6))*A2%B for D in A(6)]))
			if D(P)>=10:break
	k=_sq_bases(C,G,1);F=[];l=H.sumprod;R=0;import boot_dp as m;A4=m.ctx()
	for n in k:
		for(A5,(B,Q,o))in enumerate(P):
			L=[(Q*l(o,A[:6])-l(o,A[6:]))%B for A in n];A6,A7,A8,A9,AA,AB,AC,AD,AE,AF,AG,AH=L;p=[0]*B;q=[0]*B
			for(S,T,U,V,W,X)in f:p[(A6*S+A7*T+A8*U+A9*V+AA*W+AB*X)%B]+=1
			for(S,T,U,V,W,X)in O:q[(AC*S+AD*T+AE*U+AF*V+AG*W+AH*X)%B]+=1
			F.append(E(p[A]*q[-A%B]for A in A(B))/(D(f)*D(O)/B))
			if A5<2:Y=next(A for A in A(12)if L[A]);r=(Y+1)%12;Z=[0]*12;Z[Y]=-L[r]*pow(L[Y],-1,B)%B;Z[r]=1;R+=int(m.ng(A4,[E(Z[A]*n[A][B]for A in A(12))for B in A(12)])%B!=0)
	s=E(F)/D(F);t=D(F)==20 and abs(s-_P)<.01 and min(F)>.97 and max(F)<1.03 and R==0;from pathlib import Path as AI;u=verify_desc_fp_emu(str(AI(__file__).resolve().parent/'kernels_v32.s')if a is _O else a,C,G,mode=mode,sqs=k if mode==_U else _O);v=E(_P/A for A in C._primes_upto(65536)if A>256);w=v<=H.log(16./8.)+.02;return dict(ok=b and c and d and e and t and w and u['ok']and I[0]<32.,theta_6d6d_exact=b,radial_cov_exact=c,prefix_slice_exact=d,band_d1_ram_ok=e,mertens_16_8=round(v,5),mertens_ok=w,sq_incidence_pairs=D(F),sq_g_norm_div_errs=R,incidence_mean_ratio=round(s,5),incidence_min_ratio=round(min(F),5),incidence_max_ratio=round(max(F),5),incidence_ok=t,desc_fp_emu=u,bot_R72_ir=round(N[0],4),dag_R103_ir=round(I[0],4),dag_R103_cfg=[I[1],I[2],round(I[3],6)],ram_R103_1p_log2=round(I[9],4),elapsed_s=round(time.time()-x,3))
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)