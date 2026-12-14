_C=True;_B=1.;_A=False;U='ctrl_max_over';V='ctrl_runs_over_0024';T='zero_or_dup';S='missing';R='exact_levels';L='max_over';Q='exact_nodes';P=tuple;G=set;I=max;D=len;C=_B;E=sum;A=range;import math as H,random,json,sys,time;from fractions import Fraction as F;W,j,M=1<<32,1<<38,(1<<64)-1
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
			if M==0 and I==j and B[k+1]==T*B[k]and(not G or L-1>=(1 if k==0 else 0)):
				F[k]=L-1
				if k:J(k-1,0,G and L-1==0)
				else:Y.append(P(F))
			for(D,c)in((L,M),(L+1,B[k+1]-M)):
				if G and D<(1 if k==0 else 0):continue
				d=j*c*c
				if d<=b:
					F[k]=D
					if k:J(k-1,(b-d)//a,G and D==0)
					else:Y.append(P(F))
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
	J(C-1,j,_C);return Y,Z,B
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
	for d in A(runs):e=o[d%D(o)];F=P.randrange(1<<23,1<<25);M=[I(1,H.isqrt(int(A*F)))for A in e];W=[[M[B]if A==B else P.randint(-(M[A]//2),M[A]//2)if A<B else 0 for A in A(12)]for B in A(12)];K=[[E(W[B][A]*W[C][A]for A in A(12))for C in A(12)]for B in A(12)];N=G(O(A)for A in b(K,F)if any(A));J,f,X=k(K,F,_C);Y=G(J);g=H.sumprod;Z=lambda x:E(x[A]*g(K[A],x)for A in A(12));B['runs']+=1;B['ref_points']+=D(N);B[Q]+=f[Q];B[R]+=E(X[A+1]>=F*X[A]for A in A(3,12));B[S]+=D(N-G(O(A)for A in Y));B['extra']+=D(G(O(A)for A in Y)-N);B[T]+=E(not any(A)for A in J)+D(J)-D(G(O(A)for A in J));B[L]=I(B[L],I((Z(A)/F-1 for A in J),default=-C));h,i,i=k(K,F,_A);a=I((Z(A)/F-1 for A in h),default=-C);B[V]+=a>.0024;B[U]=I(B[U],a)
	B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[V]>0;B['seconds']=round(time.time()-c,3);return B
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
def verify_cells_theta(desc_data,rmax=117):import descent_bn254_v6 as A;return A.verify_cells_theta(desc_data,rmax)
def verify_desc_fp_kernels(seed=20261210):
	Br='d_body_4';Bq='sp,\\s*#(\\d+)';Bp='.Ld_e9_1';Bo='.Ldt_11';Bn='d_top_11';BD='d_body_3';BC='.Lde_4';BB='.Ldk0_skip';BA='d_k0_skip';Av='.Ldt_4';Au='.Ldk0_back';At='d_k0_back';As='d_k0_body';AR='.Lde_3';AQ='d_body_2';AP='d_top_2';t='.Ldt_3';m='.Lde_2';l='.Ld_done';R='.Ldt_2';Q='.Ldk0_top';import re,pt_verify as B,v20_lat_b2 as Bs;from collections import Counter as Bt;from pathlib import Path;BE=Path(__file__).resolve().parent;Aw=(BE/'kernels_desc.s').read_text();BF=not re.search('\\b[xw]18\\b',Aw)and not re.search('\\b[vqdsb]\\d+\\b',Aw);C=B.AU(Aw,ext=(),sink=0,lazy=(),dl=());J=Bt(A for A in C.sg if A);BG=E(1 for(A,B)in zip(C.sg,C.txt)if not A and B.strip()!='ret');BH=Bs.count_kernel_segments(str(BE/'kernels_v32.s'));BI,BJ=BH['emit9_step1'],BH['emit9_last'];u={A:next(B for(B,D)in enumerate(C.sg)if D==f"d_body_{A}"and C.txt[B].strip().startswith('b.lo'))-C.sg.index(f"d_body_{A}")+1 for A in A(2,12)};Ax=[J[As]-(BI-BJ)+J[At],J[AP]+J[AQ]]+[J[f"d_top_{A}"]+J[f"d_body_{A}"]for A in A(3,12)]+[J[Bn]+J['d_body_11']];Ay=[1+J[BA]+J[At],J[AP]+u[2]]+[J[f"d_top_{A}"]+u[A]for A in A(3,12)]+[J[Bn]+u[11]];z=_C
	for(A0,Bu)in zip(C.sg,C.txt):
		if not A0:continue
		i=Bu.strip().replace(',',' ').split();AS=i[0];v=G()
		if AS=='ld64b':BK=int(i[1][1:]);v=G(A(BK,BK+8))
		elif AS=='ldp':v={int(i[1][1:]),int(i[2][1:])}
		elif AS not in('str','stp','cmp','tbnz','tbz','br','ret')and not AS.startswith('b')and D(i)>1 and i[1][0]in'xw'and i[1][1:].isdigit():v={int(i[1][1:])}
		if A0 in(As,BA,At):
			if v&{1,12,13,14,15,16,17,22,26,27,28,29,30}:z=_A
		elif A0 in(AP,AQ):
			if v&{1,12,13,14,15,16,17,26,27,28,29,30}:z=_A
		elif v&{16,26,27,28,29}:z=_A
	K=lambda v:v-(1<<64)if v>=1<<63 else v;F,W,j=1<<20,2<<20,3<<20;B.MEM.reg=[];B.MEM.pg={};B.MEM.add(F,F+131072);B.MEM.add(W,W+65536);B.MEM.add(j,j+4096);H=random.Random(seed);S=AT=AU=AV=AW=AX=AY=AZ=Aa=Ab=Ac=Ad=Ae=0
	for _ in A(20):
		L=H.randint(-20,20);Az=(L<<32)+H.randint(-5000,5000);A1,A2,BL=100,H.randint(1,1<<28),1<<37;Af,A3,A4,A5,Ag=H.randint(-100<<32,100<<32),H.randint(-2<<32,2<<32),1<<28,H.randint(-2<<32,2<<32),H.randint(-100<<32,100<<32);A6,A7,A8,A9,AA,n,AB,b=(1<<32)-101,100,20000+(937<<32),3<<32,H.randint(1,1<<28),H.randint(1<<20,1<<26),1<<32,5<<28;c,AC=(1<<32)-101,100;AD=AC-c&M;w,Y,Ah,Ai,AE,AF,AG,AH=[H.getrandbits(48)for A in A(8)];AI=H.randint(-2<<32,2<<32);AJ=2*n
		for(P,U)in enumerate((A1,A2,BL,Af,A3,A4,A5,Ag)):B.MEM.wr(F+128+8*P,8,U&M)
		for(P,U)in enumerate((A6,A7,A8,A9,AA,n,AB,b)):B.MEM.wr(F+192+8*P,8,U&M)
		for(P,U)in enumerate((w,Y,Ah,Ai,AE,AF,c,AD)):B.MEM.wr(F+256+8*P,8,U&M)
		AK=I(0,abs(Az-(L<<32))-A1)>>13;AL=BL-(AK*AK*A2>>64);Bv=AL*A4>>64;A_=3<<32;B.MEM.wr(W+8*Bv,8,A_);d=K(Af-A3*L&M);B0=K(Ag-A5*L&M);V=d+A6-A_>>32;B1=d+A7+A_>>32;x=B1-V;B2=(x*A8+A9&M)>>32;AM=abs(d-(V<<32))>>13;o=AL+B2-(AM*AM*AA>>64);p=(AB-2*(d-(V<<32)))*n>>32;y=K(B0-AI*V&M);Aj=Ah+L*AE+V*w&M;Ak=Ai+L*AF+V*Y&M;BM=o*b>>64;B3=2<<32;B.MEM.wr(W+8*BM,8,B3);q=y+c-B3>>32;B4=y+AC+B3>>32;AN=B4-q;B.MEM.wr(j+8*AN,8,B.CODEB+4*C.lab[l])
		for P in A(D(B.R)):B.R[P]=0
		B.R[2],B.R[12],B.R[13],B.R[14],B.R[15],B.R[16],B.R[17],B.R[22],B.R[26],B.R[27],B.R[28],B.R[29],B.R[30],B.R[32]=Az&M,F+192,Y,F+256,j,W,F+128,L&M,AG,AH,AJ&M,AI&M,b&M,F;C.clear();A0=C.run(m,stops=(Q,R));AT=I(AT,E(C.hits));S+=(A0!=Q)+(K(B.R[19])!=o)+(K(B.R[20])!=p)+(K(B.R[21])!=y+c)+(K(B.R[22])!=L)+(B.R[11]!=AD)+(B.R[23]!=x)+(B.R[24]!=Aj)+(B.R[25]!=Ak)+(B.R[4]!=w)+(B.R[13]!=Y);C.clear();Bw=C.run(Q,stops=(l,BB));AU=I(AU,E(C.hits));S+=(Bw!=l)+(B.R[0]!=AN)+(B.R[2]!=Aj+q*AG&M)+(B.R[5]!=Ak+q*AH&M)+(K(B.R[19])!=o-p)+(K(B.R[20])!=p+AJ)+(B.R[23]!=x-1)+(K(B.R[22])!=L);B.MEM.wr(W+8*BM,8,0);B.R[11],B.R[19],B.R[20],B.R[21],B.R[23]=AD,o&M,p&M,(1<<31)+c&M,2;C.clear();Bx=C.run(Q,stops=(Au,R));Ad=I(Ad,E(C.hits)+1);S+=(Bx!=Au)+(B.R[23]!=1);B.R[19],B.R[23]=-1&M,2;C.clear();B5=C.run(Q,stops=(Au,R));Ac=I(Ac,E(C.hits)+1);S+=(B5!=Au)+(B.R[23]!=1);B.R[23]=0;C.clear();By=C.run(BB,stops=(Q,R));AV=I(AV,E(C.hits));S+=By!=R;B.MEM.wr(F+128+16,8,0);B.R[22],B.R[2]=L&M,L+10000<<32&M;C.clear();Bz=C.run(m,stops=(Q,R));AZ=I(AZ,E(C.hits));S+=Bz!=R;B.MEM.wr(F+320,8,L+1&M);B.MEM.wr(F+328,8,Az&M);B.R[22]=L&M;C.clear();B_=C.run(R,stops=(m,t));AW=I(AW,E(C.hits));S+=(B_!=m)+(K(B.R[22])!=L+1);B.R[22]=L+1&M;C.clear();S+=C.run(R,stops=(m,t))!=t
	for _ in A(16):
		B6=[H.randint(-40,40)for A in A(12)];e=B6[4];B7=(e<<32)+H.randint(-1000,1000);BN,BO,BP=100,H.randint(1,1<<24),1<<37;BQ,BR=H.randint(-200<<32,200<<32),H.randint(-4<<32,4<<32);BS,BT,Al=1<<28,100,(1<<32)-101;BU,BV,Am,An=H.getrandbits(48),H.getrandbits(48),H.getrandbits(44),H.getrandbits(44);BW,BX,BY=[[H.randint(-(1<<35),1<<35)for A in A(8)]for B in A(3)];B.MEM.wr(F,8,0)
		for Z in A(5,12):B.MEM.wr(F+64+8*(Z-4),8,B6[Z]&M)
		a,T=F+832,F+512
		for(Z,r)in enumerate((BN,BO,BP,BQ,BR,BS,BT,Al)):B.MEM.wr(a+8*Z,8,r&M)
		B.MEM.wr(a+80,8,BU&M);B.MEM.wr(a+88,8,BV&M);B.MEM.wr(a+128,8,Am&M);B.MEM.wr(a+136,8,An&M)
		for(Z,r)in enumerate(BW):B.MEM.wr(a+192+8*Z,8,r&M)
		BZ,Ba,Bb,Bc,Bd=100,H.randint(1,1<<24),H.randint(-(1<<35),1<<35),H.randint(-(1<<35),1<<35),H.randint(-(1<<35),1<<35);B.MEM.wr(T,8,BZ);B.MEM.wr(T+8,8,Ba);B.MEM.wr(T+32,8,Bb&M);B.MEM.wr(T+56,8,Bc&M);B.MEM.wr(T+64,8,Bd&M);B.MEM.wr(T+72,8,2<<28);B.MEM.wr(T+112,8,BT&M);B.MEM.wr(T+120,8,Al&M);B.MEM.wr(T+128,8,Am&M);B.MEM.wr(T+136,8,An&M)
		for(Z,r)in enumerate(BX):B.MEM.wr(T+192+8*Z,8,r&M)
		for(Z,r)in enumerate(BY):B.MEM.wr(T+256+8*Z,8,r&M)
		A1,A2,A3,A4,A5=100,H.randint(1,1<<24),H.randint(-2<<32,2<<32),3<<28,H.randint(-2<<32,2<<32);A6,A7,A8,A9,AA,n,AB,b=(1<<32)-101,100,20000+(937<<32),3<<32,H.randint(1,1<<24),H.randint(1<<20,1<<24),1<<32,5<<28;c,AC=(1<<32)-101,100;AD=AC-c&M;w,Y,AE,AF,AG,AH=[H.getrandbits(44)for A in A(6)];AI=H.randint(-2<<32,2<<32);AJ=2*n;B.MEM.wr(F+32,8,Y&M);B.MEM.wr(F+40,8,b&M);B.MEM.wr(F+48,8,j&M)
		for(P,U)in enumerate((A1,A2,0,0,A3,A4,A5,0)):B.MEM.wr(F+128+8*P,8,U&M)
		for(P,U)in enumerate((A6,A7,A8,A9,AA,n,AB,b)):B.MEM.wr(F+192+8*P,8,U&M)
		for(P,U)in enumerate((w,Y,0,0,AE,AF,c,AD)):B.MEM.wr(F+256+8*P,8,U&M)
		Be=I(0,abs(B7-(e<<32))-BN)>>13;Bf=BP-(Be*Be*BO>>64);Ao=2<<32;B.MEM.wr(W+8*(Bf*BS>>64),8,Ao);C0=BQ-BR*e&M;Bg=K(C0);f=Bg+Al-Ao>>32;C1,C2,C3=[-E(B[A]*B6[4+A]for A in A(8))&M for B in(BW,BX,BY)];Bh=I(0,abs(Bg-(f<<32))-BZ)>>13;Bi=Bf-(Bh*Bh*Ba>>64);B.MEM.wr(W+8*(Bi*(2<<28)>>64),8,Ao);Bj=K(C1-Bb*f&M);L=Bj+Al-Ao>>32;Af=K(C2-Bc*f&M);Ag=K(C3-Bd*f&M);Ah=BU+e*Am+f*Am&M;Ai=BV+e*An+f*An&M;AK=I(0,abs(Bj-(L<<32))-A1)>>13;AL=Bi-(AK*AK*A2>>64);B.MEM.wr(W+8*(AL*A4>>64),8,3<<32);d=K(Af-A3*L&M);B0=K(Ag-A5*L&M);V=d+A6-(3<<32)>>32;B1=d+A7+(3<<32)>>32;x=B1-V;B2=(x*A8+A9&M)>>32;AM=abs(d-(V<<32))>>13;o=AL+B2-(AM*AM*AA>>64);p=(AB-2*(d-(V<<32)))*n>>32;y=K(B0-AI*V&M);Aj=Ah+L*AE+V*w&M;Ak=Ai+L*AF+V*Y&M;B.MEM.wr(W+8*(o*b>>64),8,2<<32);q=y+c-(2<<32)>>32;B4=y+AC+(2<<32)>>32;AN=B4-q;B.MEM.wr(j+8*AN,8,B.CODEB+4*C.lab[l])
		for P in A(31):B.R[P]=0xdeadbeef00000000|P
		B.R[31]=0;B.R[0],B.R[2],B.R[16],B.R[26],B.R[27],B.R[28],B.R[29],B.R[30],B.R[32]=e&M,B7&M,W,AG,AH,AJ&M,AI&M,a,F;C.clear();C4=C.run(BC,stops=(l,Av,t,R,BB));Ae=I(Ae,E(C.hits));S+=(C4!=l)+(B.R[0]!=AN)+(B.R[1]!=8)+(B.R[2]!=Aj+q*AG&M)+(B.R[5]!=Ak+q*AH&M)+(B.R[12]!=F+192)+(B.R[13]!=Y)+(B.R[14]!=F+256)+(B.R[15]!=j)+(B.R[17]!=F+128)+(B.R[30]!=b)+(K(B.R[19])!=o-p)+(K(B.R[20])!=p+AJ)+(K(B.R[22])!=L)+(B.R[23]!=x-1);B.R[0],B.R[2],B.R[16],B.R[30],B.R[32]=e&M,B7&M,W,a,F;C.clear();B5=C.run(BC,stops=(AR,Av));AX=I(AX,E(C.hits));S+=(B5!=AR)+(K(B.R[0])!=f);C.clear();C5=C.run(AR,stops=(m,t));AY=I(AY,E(C.hits));S+=(C5!=m)+(B.R[13]!=Y)+(B.R[15]!=j)+(B.R[30]!=b);B.MEM.wr(a+16,8,0);B.R[0],B.R[2],B.R[30]=e&M,e+10000<<32&M,a;C.clear();C6=C.run(BC,stops=(AR,Av));Ab=I(Ab,E(C.hits));S+=C6!=Av;B.MEM.wr(T+16,8,0);B.R[0],B.R[2],B.R[30]=f&M,f+10000<<32&M,T;C.clear();C7=C.run(AR,stops=(m,t));Aa=I(Aa,E(C.hits));S+=C7!=t
	Ap=_C;B8={A:0xcafebabe00000000|A for A in(19,20,21,22,23,24,25,30)}
	for(Aq,U)in B8.items():B.R[Aq]=U
	B.MEM.wr(F,8,0);B.MEM.wr(F+2624,8,100);B.MEM.wr(F+2624+8,8,1<<20);B.MEM.wr(F+2624+16,8,0);B.R[0],B.R[2],B.R[32]=0,10000<<32,F;C.clear();C8=C.run('.Ld_pro',stops=(Bo,'.Lde_10','.Ldx_11'));Ap&=C8==Bo and B.R[30]==F+2624
	for Aq in B8:B.R[Aq]=0x1111111100000000|Aq
	C.clear();C9=C.run('.Ld_epi',stops=(l,));Ap&=C9==l and all(B.R[A]==C for(A,C)in B8.items());AO=_C;O,g,N,X,s,k=4<<20,5<<20,6<<20,(6<<20)+65536,(6<<20)+131072,7<<20;B.MEM.add(O,O+4096);B.MEM.add(g,g+4096);B.MEM.add(N,N+262144);B.MEM.add(k,k+4096)
	for B9 in(0,3,127,231):
		for h in A(B9+1):B.MEM.wr(O+8*h,8,N+64+8*h);B.MEM.wr(g+8*h,8,2882338816|h);B.MEM.wr(N+64+8*h,8,0)
		B.R[1],B.R[2],B.R[5],B.R[26],B.R[27],B.R[32]=8,O,g,8,8,F;B.F[0]=0;C.clear();CA=C.run(f".Ld_e9_{B9}",stops=(Q,R));AO&=CA==Q and all(B.MEM.rd(N+64+8*A,8)==2882338816|A for A in A(B9+1))
	B.R[1],B.R[2],B.R[5],B.R[26],B.R[27],B.R[32]=8,O,g,8,8,F;B.F[0]=1;C.clear();AO&=C.run('.Ld_e9_0',stops=(Q,R))==R;B.MEM.wr(N,8,O);B.MEM.wr(N+8,8,0);B.MEM.wr(N+16,8,0);B.MEM.wr(X,8,0);B.MEM.wr(s,8,0);B.MEM.wr(O,8,N+32768-16);B.MEM.wr(F+416,8,X);B.MEM.wr(F+480,8,66);B.MEM.wr(F+488,8,k);B.MEM.wr(k,8,0);B.MEM.wr(k+8,8,0)
	for h in A(6):B.MEM.wr(g+8*h,8,4276944896|h);B.MEM.wr(X+64+8*h,8,0)
	B.R[1],B.R[2],B.R[5],B.R[26],B.R[27],B.R[32]=8,O,g,0,8,F;B.F[0]=0;C.clear();CB=C.run('.Ld_e9_5',stops=(Q,R));Ar=CB==Q and B.MEM.rd(N+32752,8)==4276944896 and B.MEM.rd(N+32760,8)==4276944897 and B.MEM.rd(N+32768,8)==4276944898 and B.MEM.rd(N+8,8)==4089 and B.MEM.rd(N+16,8)==66 and B.MEM.rd(k,8)==N and B.MEM.rd(F+488,8)==k+8 and B.MEM.rd(X,8)==O and B.MEM.rd(F+416,8)==s and B.MEM.rd(X+64,8)==4276944899 and B.MEM.rd(X+72,8)==4276944900 and B.MEM.rd(X+80,8)==4276944901 and B.MEM.rd(O,8)==X+88;B.MEM.wr(O,8,X+32768);B.MEM.wr(s+64,8,0);B.R[1],B.R[2],B.R[5],B.R[26],B.R[27],B.R[32]=8,O,g,0,8,F;B.F[0]=0;C.clear();Ar&=C.run(Bp,stops=(Q,R))==Q and B.MEM.rd(X+32768,8)==4276944896 and B.MEM.rd(X+8,8)==4089 and B.MEM.rd(k+8,8)==X and B.MEM.rd(s,8)==O and B.MEM.rd(F+416,8)==s+65536 and B.MEM.rd(s+64,8)==4276944897 and B.MEM.rd(O,8)==s+72;B.MEM.wr(N,8,0);B.MEM.wr(O,8,N+32768);B.MEM.wr(N+64,8,0);B.R[1],B.R[2],B.R[5],B.R[26],B.R[27],B.R[32]=8,O,g,0,8,F;B.F[0]=0;C.clear();Ar&=C.run(Bp,stops=(Q,R))==Q and B.MEM.rd(N+32768,8)==4276944896 and B.MEM.rd(N+64,8)==4276944897 and B.MEM.rd(O,8)==N+72;AO&=Ar;Bk=[int(C)for(A,B)in zip(C.sg,C.txt)if A in(BD,AQ,AP)for C in re.findall(Bq,B)];Bl=[int(C)for(A,B)in zip(C.sg,C.txt)if A=='d_e9_fl'for C in re.findall(Bq,B)];Bm=bool(Bk and Bl and all(A<416 or A>=512 for A in Bk)and all(416<=A<512 for A in Bl));Dx=_verify_desc_exact_dispatch(C,B,seed);return dict(ok=bool(BF and z and BG==0 and S==0 and Ap and AO and Bm and Dx['ok']and BI==6 and BJ==4 and AT<=J[AQ]and AU<=J[As]and AV<=J[BA]+J[At]and AW<=J[AP]and AX<=J[Br]and AY<=J[BD]and AZ<=u[2]and Aa<=u[3]and Ab<=u[4]and Ac<=Ay[0]and Ad<=Ax[0]and Ae<=J[Br]+J[BD]+J[AQ]+J[As]and Ax==[19,47,51,74,53,51,49,47,45,43,41,41]and Ay==[8,14,20,19,19,19,19,19,19,19,19,19]),no_x18_no_simd=BF,untagged_non_ret=BG,pinned_regs_ok=z,callee_save_pro_epi_ok=Ap,d_e9_chain_256_ok=AO,d_e9_live_flush_resume_ok=Ar,stack_disjoint_from_flush_416_ok=Bm,d_exact_nonzero_mask_ok=Dx['ok'],d_exact_audit=Dx,errs=S,df_fp_cl=Ax,df_fpr_cl=Ay,d_body_ir=[AX,AY,AT,AW,AU,AV],d_rej_ir=[Ab,Aa,AZ,Ac,Ad],chain_4to0_ir=Ae)
def _verify_desc_exact_dispatch(AU,PV,seed=20261210):
	import model_bn254_v6 as _M,descent_bn254_v6 as _D,v20_lat_b2 as _V;Z=(1,3,7,13,23,37,59,89,131,191,271,379);e={3:512,**{l:832+256*(l-4)for l in A(4,12)}};wr,rd=PV.MEM.wr,PV.MEM.rd
	def wm(bs,vs):
		for ix,vl in enumerate(vs):wr(bs+8*ix,8,vl&M)
	def run_one(Gm,Tv):
		Cv,yv=K(Gm);a2=[[(yv[a][l]<<32)//Cv[l+1]if a>l else 0 for l in A(12)]for a in A(12)];Xa=[min(M,(Cv[l+1]<<64)//(Cv[l]*Tv))for l in A(12)];ma=[((Cv[l]*Tv<<38)+Cv[l+1]-1)//Cv[l+1]for l in A(12)];Ib=[0]*12
		for l in A(11,-1,-1):Ib[l]=H.isqrt((Cv[l]*Tv+Cv[l+1]-1)//Cv[l+1])+1+E((Ib[a]+1)//2 for a in A(l+1,12))
		na=[E(Ib[a]for a in A(l+1,12))+1 for l in A(12)];a1=(Cv[2]<<38)//(Cv[1]*Tv);Za=[Cv[l+1]>=Tv*Cv[l]for l in A(12)];J=E((1<<l)for l in A(12)if Za[l]);F=J|(8 if(J&7)else 0);U=I(64,*(0 if Za[l]else((j*ma[l])>>64)+2 for l in A(12)));lb=((U*8+65535)//65536)*65536;F0=1<<20;LB=2<<20;XC=LB+lb+(1<<20);JT,AT,BT,EP,SP,LG=[XC+(k<<20)for k in A(1,7)];PV.MEM.reg=[];PV.MEM.pg={}
		for lo,sz in((F0,65536),(LB,lb),(XC,16384),(JT,4096),(AT,65536),(BT,65536),(EP,262144),(SP,1048576),(LG,16384)):PV.MEM.add(lo,lo+sz)
		for q0 in A(U):wr(LB+8*q0,8,h(q0+1)&M)
		for c0 in A(256):wr(JT+8*c0,8,PV.CODEB+4*AU.lab[f'.Ld_e9_{c0}'])
		wr(AT,8,EP+64);wr(EP,8,AT);wr(F0+416,8,SP);wr(F0+480,8,99);wr(F0+488,8,LG);bm=BT+32768
		for ix in A(-4096,4096):wr(bm+8*ix,8,(ix&0xffffffff)|(0x5a5a0000<<32))
		wm(F0,(F,XC,J,0));wm(F0+64,[0]*8)
		for l in A(3,12):
			fr=F0+e[l];wm(fr,(na[l],Xa[l],j if l==11 else 0,0,a2[l][l-1]))
			if l>=4:wm(fr+40,(0,W,-1)if(F>>(l-1))&1 else(ma[l-1],na[l-1],W-1-na[l-1]))
			else:wm(fr+40,(0,0,a2[3][1],a2[3][0],ma[2]));wm(fr+112,(na[2],W-1-na[2]))
			wm(fr+80,(AT if l==11 else 0,bm if l==11 else 0));wm(fr+128,(0,8*Z[l]))
			if l>=5:wm(fr+176,[a2[a][l-2]for a in A(l,12)])
			elif l==4:wm(fr+192,[a2[a][2]for a in A(4,12)])
			else:wm(fr+192,[a2[a][1]for a in A(4,12)]);wm(fr+256,[a2[a][0]for a in A(4,12)])
		wm(F0+32,(8*Z[1],ma[0],JT));wm(F0+128,(na[2],Xa[2],0,0,a2[2][1],ma[1],a2[2][0],0));wm(F0+192,(W-1-na[1],na[1],2*na[1]*a1+(937<<32),2*na[1]*a1+(3<<32),Xa[1],a1,W,ma[0]));a0=(W-1-na[0])&M;wm(F0+256,(0,8*Z[1],0,0,0,8*Z[2],a0,na[0]-a0))
		for l in A(12):
			bs=XC+512*l;a8=Cv[l+1];b3=I(0,a8.bit_length()-36);A0=Tv*Cv[l]*Cv[l+1];a6=I(0,A0.bit_length()-42);wm(bs,(a8,a8>>64,b3,a8>>b3,A0,A0>>64,A0>>128,A0>>192,a6,A0>>a6,int(Cv[l+1]==Tv*Cv[l]),e.get(l,0),e.get(l-1,0),PV.CODEB+4*AU.lab[f'.Ldr_{l}']if l>=3 else 0,PV.CODEB+4*AU.lab[f'.Lde_{l-1}']if l>=4 else 0,PV.CODEB+4*(AU.lab['.Ld_epi']if l==11 else AU.lab[f'.Ldt_{l+1}'])if l>=3 else 0))
			for a in A(12):vl=yv[a][l];wm(bs+128+16*a,(vl,vl>>64))
			wm(bs+320,[ma[l],na[l],Xa[l],0,8*Z[l]]+[a2[a][l]for a in A(12)]+[AT,bm])
		wm(F0+3008,[0]*104)
		for rr in A(32):PV.R[rr]=0
		if not Za[11]:a9=h(((j*ma[11])>>64)+1);wm(F0+2720,((na[11]+a9)>>32,0))
		PV.R[16],PV.R[27],PV.R[28],PV.R[29],PV.R[32]=LB,(8*Z[0])&M,(2*a1)&M,a2[1][0]&M,F0;a4={rr:0xcafebabe00000000|rr for rr in(19,20,21,22,23,24,25,30)}
		for rr,vl in a4.items():PV.R[rr]=vl
		AU.clear();st=AU.run('.Ld_pro',stops=('.Ld_done',),mx=2000000);v=st=='.Ld_done' and all(PV.R[rr]==vl for rr,vl in a4.items());Q=[];nf=(rd(F0+488,8)-LG)//8
		def dec(vl):vl&=0xffffffff;return vl-W if vl>=(W>>1)else vl
		for fi in A(nf):pg=rd(LG+8*fi,8);Q.extend(dec(rd(pg+64+8*ix,8))for ix in A(rd(pg+8,8)))
		ep=rd(AT,8);a5=ep&~0xffff;Q.extend(dec(rd(a5+64+8*ix,8))for ix in A((ep-a5-64)//8));L=E(ht for sg,ht in zip(AU.sg,AU.hits)if sg in('d_exact','d_exact_tramp'));P=AU.hits[AU.lab['.Lx_eval']];T=G(O(x)for x in b(Gm,Tv)if any(x));R=[E(x[ix]*Z[ix]for ix in A(12))for x in T];ss=G(Q);V=E(1 for s in R if s not in ss);return v,V,D(T),D(Q),nf,P,L/P if P else .0,J
	G6=[[int(i==j)for j in A(6)]for i in A(6)];CJ=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8);Ah=_M.load_witnesses();BO=_M.load_data();BP=_M.build_exact_int_geom(BO['t4_geom'])[0]
	def bqv(q,s,r):
		i3=pow(3,-1,q);pw=[1]
		for _ in A(5):pw.append(pw[-1]*s%q)
		cc=[E(_M.ZK_NUM[i][t]*pw[t]for t in A(6))*i3%q for i in A(6)];return cc+[-r*x%q for x in cc]
	_,cm,cn,co=Ah['special_q'][0];q0=_M.b62d(cm);b0=bqv(q0,_M.b62d(cn),_M.b62d(co));a3=pow(b0[0],-1,q0);Y=q0>>1;Bq=_D.bareiss_lll_12d([[q0 if t==0 else 0 for t in A(12)]]+[[-b0[i]*a3%q0-(q0 if-b0[i]*a3%q0>Y else 0)if t==0 else int(t==i)for t in A(12)]for i in A(1,12)],BP,1,1,_A,11,40,((9,10),));rg=random.Random(20261214);z=d=y=0;u=.0;g=_C
	for _ in A(5):
		while _C:
			p=rg.randrange(1<<58,1<<59)|1
			if not _M._isp(p):continue
			rs=_V.Y(p)
			if rs:
				s=rs[0];w=_V._eval_poly(_M.W_COEFFS,s,p);f=-((_M.U_BN254+1)*w+2)%p
				if f:
					r0=_V._sqrt_mod(pow(f,-1,p),p)
					if r0>0:break
		Hv=bqv(p,s,r0);Ev=[E(Bq[i][t]*Hv[t]for t in A(12))%p for i in A(12)];pv=next(i for i in A(12)if Ev[i]);b4=pow(Ev[pv],-1,p);b2=p>>1;sb=[[p if t==pv else 0 for t in A(12)]if i==pv else[(-Ev[i]*b4%p-(p if-Ev[i]*b4%p>b2 else 0))if t==pv else int(t==i)for t in A(12)]for i in A(12)]
		if pv:sb[0],sb[pv]=sb[pv],sb[0]
		Br=_D.bareiss_lll_12d(sb,G6,1,1,_A,9,32,CJ[1:]);Gm=[[E(Br[i][t]*Br[c][t]for t in A(12))for c in A(12)]for i in A(12)];X,ms,rp,ah,nf,en,a7,tm=run_one(Gm,625);g&=X;d+=ms;y+=en;u=I(u,a7);z+=1
	b1=random.Random(7);S=k=N=C=n=0;B=.0
	for di in A(5):
		ep=o[di%D(o)];Tv=b1.randrange(256,700);Ms=[I(1,H.isqrt(int(a*Tv)))for a in ep];Wm=[[Ms[b]if a==b else b1.randint(-(Ms[a]//2),Ms[a]//2)if a<b else 0 for a in A(12)]for b in A(12)];Gm=[[E(Wm[b][a]*Wm[c][a]for a in A(12))for c in A(12)]for b in A(12)];X,ms,rp,ah,nf,en,a7,tm=run_one(Gm,Tv);g&=X and ah==2*rp+1;k+=ms;N+=en;C+=nf;n+=rp;B=I(B,a7);S+=1
	m=round(I(u,B),1);ok=bool(g and d==0 and k==0 and y>=50 and N>=50 and C>=1 and m<=1960.);return dict(ok=ok,p59_r25_lattices=z,p59_r25_exact_nodes=y,p59_r25_ref_misses=d,mixed_fp_exact_lattices=S,mixed_exact_nodes=N,mixed_ref_points=n,mixed_ref_misses=k,mixed_live_flushes=C,max_ir_per_exact_node=m,budget_ir_per_exact_node=1960)
def verify_descent_b2_fp_dfs(M,DESC,seed=20261210,which='core'):
	CD='deg8_campaign';CC='haldane_exact_m_over_p_ratio';AL=seed;A6=which;U='f';Q=DESC;N=.0;L='g';J=None;CE=time.time();import v20_lat_b2 as X,fd_bounds as CF;B,S,A7,D6,d,o,BM,Ag=round,H.sumprod,H.sqrt,H.log,H.ceil,X._eval_poly,X._sqrt_mod,X.Y;BN=random.Random(AL);BO=M.load_data();Ah=M.load_witnesses();AM={int(A):B for(A,B)in BO['descent']['cells'].items()};BP=M.build_exact_int_geom(BO['t4_geom'])[0];CG=[[int(B==A)for A in A(6)]for B in A(6)];AN=verify_desc_fp_kernels(AL);AO,CH,CI,F=AN['df_fp_cl'],AN['df_fpr_cl'],X.AE,Q.SIEVE_HIT;CJ=(9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8);q,AP,CK=13e6,8.3,(1<<64)-1;CL=[H.pi**(A/2.)/H.gamma(A/2.+_B)for A in A(13)];AQ=lambda B:Q.bareiss_lll_12d(B,CG,1,1,_A,9,32,CJ[1:])
	def BQ(q,s,r):
		D=pow(3,-1,q);B=[1]
		for F in A(5):B.append(B[-1]*s%q)
		C=[E(M.ZK_NUM[C][A]*B[A]for A in A(6))*D%q for C in A(6)];return C+[-r*A%q for A in C]
	def A8(q,s,r):B=BQ(q,s,r);D=pow(B[0],-1,q);E=q>>1;C=[[q if A==0 else 0 for A in A(12)]]+[[-B[C]*D%q-(q if-B[C]*D%q>E else 0)if A==0 else int(A==C)for A in A(12)]for C in A(1,12)];return Q.bareiss_lll_12d(C,BP,1,1,_A,11,40,((9,10),))
	BR,BS,Ai=[],[],[]
	for(A9,CM,CN,CO)in Ah['special_q']:
		Aj=M.b62d(CM)
		if Aj.bit_length()>175:continue
		Ai.append(Aj.bit_length());(BR if A9==U else BS).append(A8(Aj,M.b62d(CN),M.b62d(CO)))
	Y=[B for A in zip(BR,BS)for B in A];p=0;AA,BT=M.W_COEFFS,M.F_REC_COEFFS
	def BU(q,s,r,sd,uv=M.U_BN254):
		if o(M.H_COEFFS,s,q):return _A
		if sd==L:return(((uv+1)*o(AA,s,q)+2)*r*r+1)%q==0
		return E(o(BT[A],s,q)*pow(r,A,q)for A in(0,2,4,6,8))%q==0
	def CP(pl,p):
		A=M._ppowmod([0,1],p,pl,p)
		if D(A)<2:A+=[0]*(2-D(A))
		A[1]=(A[1]-1)%p;B=M._pgcd(A,pl,p);return M._roots_mod(B,p)if D(B)>1 else[]
	def CQ(p,sd,uv=M.U_BN254):
		E=[];C={}
		for D in Ag(p):
			A=o(AA,D,p)
			if A not in C:
				if sd==L:F=-((uv+1)*A+2)%p;B=BM(pow(F,-1,p),p)if F else 0;C[A]=(B,)if B>0 else()
				else:C[A]=P(A for B in CP([o(BT[A],D,p)for A in(0,2,4,6,8)],p)for A in(BM(B,p),)if A>0)
			for B in C[A]:E+=(D,B),(D,p-B)
		return E
	def AR(nb,sd,Gh,hi_cap=J,uv=M.U_BN254,N1=J):
		F=hi_cap;nonlocal p;G=1<<nb-1;B=F if F is not J else 1<<nb;O=(B-G+1)//2;C=[];H=0;K=I(Gh,N1 or Gh)
		while D(C)<K:
			H+=1;A=BN.randrange(G,B)|1
			if A>=B or not M._isp(A):continue
			E=CQ(A,sd,uv)
			if E:
				L,N=BN.choice(E)
				if not BU(A,L,N,sd,uv):p+=1
				C.append((A,D(E),L,N))
		return O,H,K,C[:Gh]
	def r(nb,sd,uv=M.U_BN254):B,B,B,A=AR(nb,sd,1,J,uv);return A[0][0],A[0][2],A[0][3],A[0][1]
	def AS(Bq,p,s_,rp):
		H=BQ(p,s_,rp);E=[S(Bq[A],H)%p for A in A(12)];B=next((A for A in A(12)if E[A]),-1)
		if B<0:return J,J
		I=pow(E[B],-1,p);K=p>>1;C=[]
		for F in A(12):
			D=[0]*12
			if F==B:D[B]=p
			else:D[F]=1;G=-E[F]*I%p;D[B]=G-p if G>K else G
			C.append(D)
		if B:C[0],C[B]=C[B],C[0]
		return C,H
	def BV(Bd,R,p):B=[.5*CL[A]*R**A*A7(Bd[12-A])/p for A in A(13)];return AP*(AM[R]/p)+AO[11]+E(AO[A]*(B[11-A]+2.*B[10-A])for A in A(10))+AO[10]*(B[1]+2.)
	Ak=[CI[64-A<<11:65-A<<11]for A in A(65)];Al=[Ak[0][0]]
	for e in A(1,17):
		BW=Ak[e]
		if e<11:Al.extend(BW[A<<11-e]for A in A(1<<e-1,1<<e))
		else:Al.extend(BW[A>>e-11]for A in A(1<<e-1,1<<e))
	def BX(Br,R,co=_A):
		M=[[S(Br[B],Br[A])for A in A(12)]for B in A(12)];N=R*R;C,y=K(M);F=[[(y[A][B]<<32)//C[B+1]for A in A(B+1,12)]for B in A(12)];AH=[[0]*(A+1)+F[A]for A in A(12)];O,Q,V,r=F[0][0],F[0][1],F[0][2],F[0][3:];b,c,s=F[1][0],F[1][1],F[1][2:];d,t=F[2][0],F[2][1:];AQ=[0]*4+r;AR=[0]*4+s;AS=[0]*4+t;e=[min(CK,(C[A+1]<<64)//(C[A]*N))for A in A(12)];f=[((C[A]*N<<38)+C[A+1]-1)//C[A+1]for A in A(12)];G=[0]*12
		for B in A(11,-1,-1):G[B]=H.isqrt((C[B]*N+C[B+1]-1)//C[B+1])+1+E((G[A]+1)//2 for A in A(B+1,12))
		X=[E(G[A]for A in A(B+1,12))+1 for B in A(12)];Y=(C[2]<<38)//(C[1]*N);n=2*Y;Z=[C[A+1]>=N*C[A]for A in A(12)];z,AT,AU,o,m,g,A0,A1,AV,AW,A2,u,v,w=f[0],f[1],f[2],X[0],X[1],X[2],X[3],e[1],e[2],e[3],Z[0],Z[1],Z[2],Z[3];A3,AX,AY=W-1-o,W-1-m,W-1-g;D,T,U=[0]*12,[0]*12,[0]*12;h=J=I=a=0;i=[];k=1<<40;A4=k-1;L=int.bit_length;p=Ak;q=Al;AI=not(w or v or u or A2 or co)
		def AJ(rm,az,Kc,H0,O0):
			nonlocal I,a;E=-S(AS,D)-d*H0;P=-S(AR,D)-c*H0;R=-S(AQ,D)-V*H0;A2=A5=A6=A7=A8=i=A9=0;j=A;l=p;r=q
			for AA in j(H0,O0+1):
				F=(AA<<32)-Kc;F=-F if F<0 else F;AB=(F-A0 if F>A0 else 0)>>13;AC=AB*AB*AW>>64
				if AC>rm:A5+=1;E-=d;P-=c;R-=V;continue
				s=rm-AC;A2+=1;t=(s*AU>>64)+1
				if t<1 or t>=k:I+=1;E-=d;P-=c;R-=V;continue
				J=t-1;AD=r[J]if J<65536 else l[L(J)][J>>L(J)-11];AE=az and AA==0;X=0 if AE else E+AY-AD>>32;AF=E+g+AD>>32
				if X<=AF:
					B=P-b*X;Z=R-Q*X
					for AG in j(X,AF+1):
						G=(AG<<32)-E;G=-G if G<0 else G;AH=(G-g if G>g else 0)>>13;AI=AH*AH*AV>>64
						if AI>s:A7+=1;B-=b;Z-=Q;continue
						AJ=s-AI;A6+=1;u=(AJ*AT>>64)+1
						if u<1 or u>=k:I+=1;B-=b;Z-=Q;continue
						K=u-1;AK=r[K]if K<65536 else l[L(K)][K>>L(K)-11];AL=AE and AG==0;C=0 if AL else B+AX-AK>>32;v=B+m+AK>>32
						if C<=v:
							e=v-C+1
							if e>937:I+=1
							H=(C<<32)-B;H=-H if H<0 else H;f=AJ+(2*e*m*Y>>32)+2+937*(v-C)+1-((H>>13)*(H>>13)*A1>>64);M=((2*C+1)*W-2*B)*Y>>32;AM=Z-O*C;w=AM+o;x=AM+A3
							for AN in j(e):
								if f>=0:
									A8+=1;N=f*z>>64
									if N<65536:y=r[N]
									elif N>=A4:I+=1;f-=M;M+=n;w-=O;x-=O;continue
									else:AO=L(N);y=l[AO][N>>AO-11]
									h=(w+y>>32)-(1 if AL and C+AN==0 else x-y>>32)+1
									if h>0:
										A9+=h
										if h>128:a+=h-1>>7
								else:
									if M>=0:i+=e-AN;break
									i+=1
								f-=M;M+=n;w-=O;x-=O
						B-=b;Z-=Q
				E-=d;P-=c;R-=V
			T[2]+=A2;U[2]+=A5;T[1]+=A6;U[1]+=A7;T[0]+=A8;U[0]+=i;return A9
		def l(lv,rm,az):
			Q=rm;K=az;B=lv;nonlocal h,J,I,a;T[B]+=1;R=-S(AH[B],D)if B<11 else 0
			if Z[B]:
				h+=1;AK=E(y[A][B]*D[A]for A in A(B+1,12));A0=N*C[B]*C[B+1];A5=Q*A0;c,r=divmod(-AK,C[B+1]);A6=int(B==0)
				def A7(dv,nr):
					nonlocal J;D[B]=dv
					if B:l(B-1,nr,K and dv==0)
					else:
						J+=1
						if co:i.append(P(D))
				if r==0 and Q==j and C[B+1]==N*C[B]and(not K or c-1>=A6):A7(c-1,0)
				for(A8,d)in((c,r),(c+1,C[B+1]-r)):
					if(not K or A8>=A6)and j*d*d<=A5:A7(A8,(A5-j*d*d)//A0)
				D[B]=0;return
			s=(Q*f[B]>>64)+1
			if s<1 or s>=k:I+=1;return
			g=s-1
			if g<65536:t=q[g]
			else:A9=L(g);t=p[A9][g>>A9-11]
			b=X[B];G=int(B==0)if K else R-b-t+W-1>>32;M=R+b+t>>32
			if G>M:return
			if B==3 and AI:J+=AJ(Q,K,R,G,M)
			elif B==0:
				J+=M-G+1
				if co:
					for H in A(G,M+1):D[0]=H;i.append(P(D))
			elif B==1:
				AA=M-G+1
				if AA>937:I+=1
				AB=abs((G<<32)-R)>>13;m=Q+(2*AA*b*Y>>32)+2+937*(M-G)+1-(AB*AB*A1>>64);AC=((2*G+1)*W-2*R)*Y>>32;u=-S(F[0][1:],D[2:])-O*G
				for H in A(G,M+1):
					if m>=0:
						if A2:D[1]=H;l(0,m,K and H==0)
						else:
							T[0]+=1;V=m*z>>64
							if V>=A4:I+=1
							else:
								AD=q[V]if V<65536 else p[L(V)][V>>L(V)-11];v=1 if K and H==0 else u+A3-AD>>32;w=u+o+AD>>32
								if v<=w:
									x=w-v+1;J+=x
									if x>128:a+=x-1>>7
									if co:
										D[1]=H
										for AL in A(v,w+1):D[0]=AL;i.append(P(D))
					else:U[0]+=1
					m-=AC;AC+=n;u-=O
			else:
				AM=e[B]
				for H in A(G,M+1):
					AE=abs((H<<32)-R);AF=(AE-b if AE>b else 0)>>13;AG=AF*AF*AM>>64
					if AG<=Q:D[B]=H;l(B-1,Q-AG,K and H==0)
					else:U[B-1]+=1
			D[B]=0
		l(11,j,_C);return E(AO[A]*T[A]+CH[A]*U[A]for A in A(12))+1960*h+18*a+AP*J,J,h,I,i,M,C
	def s(Bq,R,p,s_,rp,mp):C=AQ(AS(Bq,p,s_,rp)[0]);A,D,E,F,G,G,H=BX(C,R);B=AM[R]/p;return I(N,A-q)/B,A,D,B,E,F,A/BV(H,R,p),mp
	def AB(Bq,R,nb,sd,uv=M.U_BN254):A,B,C,D=r(nb,sd,uv);return s(Bq,R,A,B,C,D)
	def BY(st_):
		B=st_;Q=E(B*C*(E(A)/D(A))for(B,C,F,A,F)in B);G=E(B*C*(E(A)/D(A))for(B,C,F,F,A)in B);C=Q/G;H=N
		for(I,J,K,L,R)in B:A=D(L);M=[A-C*B for(A,B)in zip(L,R)];F=E(M)/A;O=E((A-F)**2 for A in M)/(A-1)if A>1 else N;H+=I*I*(J*J*(O/A)+F*F*K+K*(O/A))
		P=A7(H)/G;return C,P,d((C+3.*P)*1e2)/1e2
	def BZ(st,bi=0,pool=J):
		j=Y if pool is J else pool;k,C,Q,O,R,S,l,m,T,n,V,W=[],[],[],[],9.,N,0,0,N,{},N,N
		for(X,Z,A2)in st:
			A,o,p,r,t,u=[],[],N,N,[],[]
			for a in(U,L):
				P=I(1,A2//2);A3,b,c,A4=AR(Z,a,P,J,M.U_BN254,(10 if a==L else 4)if P>=2 else P);H=(c-_B)/(b-_B)if c>1 else _B/b;A5=H*(_B-H)/I(1,b-2)if c>1 else H*H;v,w=[],[]
				for(A6,F,A8,A9)in A4:e,x,AA,f,AB,AC,y,_=s(j[bi%D(j)],X,A6,A8,A9,F);bi+=1;A.append(e);C.append(e);p+=AA;r+=f;l+=AC;m+=AB;o.append(y);T=I(T,y);v.append(F*I(N,x-q));w.append(F*f);t.append(F*I(N,x-q));u.append(F*f);Q.append(F*e);O.append(F)
				if P>=2:n[X,Z,a]=A3,H,A5,v,w
			K=E(A)/D(A);V=I(V,K);z=E(t)/E(u)
			if D(A)>=4:W=I(W,z);G=A7(E((A-K)**2 for A in A)/(D(A)-1)/D(A))if D(A)>1 else N;g=p/r;R=min(R,g);S=I(S,g);k.append(dict(R=X,b=Z,n=D(A),h_over_eh=B(g,4),mean=B(K,2),mp_mean=B(z,2),se=B(G,2),ub2_95=d((K+2.*G)*1e2)/1e2,ub3=d((K+3.*G)*1e2)/1e2,max=B(I(A),2),act_over_vol_max=B(I(o),3)))
		h=E(C)/D(C);G=A7(E((A-h)**2 for A in C)/(D(C)-1)/D(C));A0=E(Q)/E(O);A1=[A-A0*B for(A,B)in zip(Q,O)];i=D(A1);AD=A7(E(A*A for A in A1)/(i*(i-1)))/(E(O)/i);return k,C,h,G,d((h+3.*G)*1e2)/1e2,V,W,A0,AD,R,S,l,m,T,n,bi
	AT=10304370+q<=Q.PAIR_SETUP;Am=8.285<=AP;An=D(Y)==20 and I(Ai)<=175 and AN['ok'];Ba=lambda ok,er,ex,pk,mu,s2,u3,mr,mw,pw,sw,av,mn,mx,rg_,**A:dict(ok=ok,which=A6,seed=AL,sieve_hit_budget=F,dfs_fixed_ir=int(q),pair_setup_budget=int(Q.PAIR_SETUP),sq_count=D(Y),sq_max_bits=I(Ai),ideal_root_errs=p,u40_or_m_errs=er,exact_nodes_total=ex,peak_lattices=D(pk),peak_pooled_mean=B(mu,2),peak_pooled_se=B(s2,2),peak_pooled_ub3=u3,peak_mp_ratio=B(pw,2),peak_mp_se=B(sw,2),max_regime_mean=B(mr,2),max_regime_mp_mean=B(mw,2),max_act_over_vol=B(av,3),hit_density_min_max=[B(mn,4),B(mx,4)],regimes=rg_,seconds=B(time.time()-CE,3),**A)
	def Bb(bi,hi_,lm=J,dn=0,pool=J):
		O=dn;Z=Y if pool is J else pool;p=((35,59),(45,59),(58,59),(68,59),(80,59),(95,59),(117,59))if O else((35,59),(45,59),(58,59),(68,59),(80,59),(95,59),(117,59),(68,54));r={(A,B):CF.desc_b1_6d6d_cost(A,53.1 if B==54 else 59.,AM[A],F,Q.SCAN,Q.ZERO,Q.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,Q.DA)[1]for(A,B)in p};A1=min(r.values())+1;c={}
		for d in A(A1,hi_):
			s=2 if O else 4 if 51<=d<=54 else 2
			for C in(U,L):
				P,T,e,f=AR(d,C,s,J,M.U_BN254,10 if C==L else I(s,4));E=(e-_B)/(T-_B);R=E*(_B-E)/I(1,T-2);G=[]
				for(V,g,h,i)in f:j=Z[bi%D(Z)];bi+=1;W=AQ(AS(j,V,h,i)[0]);k,_=K([[S(W[B],W[A])for A in A(12)]for B in A(12)]);G.append((V,g,k))
				c[d,C]=P,E,R,G
		if not O:
			A2=int(2.**53.1)
			for C in(U,L):
				P,T,e,f=AR(54,C,4,A2,M.U_BN254,10 if C==L else 4);E=(e-_B)/(T-_B);R=E*(_B-E)/I(1,T-2);G=[]
				for(V,g,h,i)in f:j=Z[bi%D(Z)];bi+=1;W=AQ(AS(j,V,h,i)[0]);k,_=K([[S(W[B],W[A])for A in A(12)]for B in A(12)]);G.append((V,g,k))
				c['53.1',C]=P,E,R,G
		l=[];m=n=N
		for(H,X)in p:
			a=r[H,X];t=I(A for A in A(a+1,hi_)if H/2.**((A-.5)/12.)>=3.65)if O else 53 if X==54 else X;A3=list(A(a+1,t+1))+(['53.1']if not O and X==54 else[]);u,v=[],[]
			for b in A3:
				for C in(U,L):
					P,E,R,G=c[b,C];w=[B*I(N,BV(C,H,A)-q)for(A,B,C)in G];x=[B*(AM[H]/A)for(A,B,C)in G];u.append((P,E,R,w,x))
					if not O:v.append(lm[H,b,C]if lm and isinstance(b,int)and(H,b,C)in lm else(P,E,R,w,x))
			y,z,o=BY(u);m=I(m,o)
			if O:l.append(dict(R=H,p1=a,b_hi=t,dense_ht_mean=B(y,2),dense_ht_se=B(z,2),dense_ht_ub3=o))
			else:A4,A5,A0=BY(v);n=I(n,A0);l.append(dict(R=H,J=53.1 if X==54 else 59.,p1=a,ht_geom_mean=B(y,2),ht_geom_se=B(z,2),ht_geom_ub3=o,ht_hybrid_mean=B(A4,2),ht_hybrid_se=B(A5,2),ht_hybrid_ub3=A0))
		return m,n,l
	if A6 in('peak','hi','dense'):
		CR=((35,41,2),(35,42,4),(45,46,4),(58,50,2),(58,51,4))if A6=='peak' else((68,53,4),(68,54,2),(80,56,4),(117,59,4))if A6=='hi' else((45,44,2),(68,51,4));AU,Ao,Bc,Bd,t,u,v,w,x,y,z,T,Z,A0,C,AC=BZ(CR);CS=d((Bc+2.*Bd)*1e2)/1e2;CT=d((w+2.*x)*1e2)/1e2;i=d((w+3.*x)*1e2)/1e2;Ap={}
		if A6=='dense':
			for AD in AU:AD['rho']=B(AD['R']/2.**((AD['b']-.5)/12.),2)
			Be,C,CU=Bb(AC,59,J,1);Ap=dict(ht_estimator=CC,peak_pooled_ub2_95=CS,peak_mp_ub2_95=CT,peak_mp_ub3=i,max_dense_ht_ub3=Be,dense_ht_by_R=CU);AV=bool(AT and Am and An and p==0 and T==0 and u<=F and v<=F and t<=F and i<=F and Be<=F and A0<.9 and .99<=y and z<=1.01)
		else:Ap=dict(peak_mp_ub3=i);AV=bool(AT and Am and An and p==0 and T==0 and u<=F and v<=F and t<=F and i<=F and A0<.9 and .99<=y and z<=1.01)
		return Ba(AV,T,Z,Ao,Bc,Bd,t,u,v,w,x,A0,y,z,AU,**Ap)
	Aq=Ar=Bf=Bg=As=AW=0;AX=-_B;Bh=lambda v:next((A>0 for A in v if A),_C)
	def CV(b6):
		if not any(b6):return 0
		A=Bh(b6);B=b6 if A else P(-A for A in b6);return 1+E((B+117)*236**A for(A,B)in enumerate(B))<<1|(0 if A else 1)
	def Bi(u):
		A,D=P(u[:6]),P(u[6:]);B=CV(D)
		if not any(A):return A,B>>1 if B>=2 else 0
		if Bh(A):return A,0 if B<2 else B
		C=B^1;return P(-A for A in A),0 if C<2 else C
	for(A1,(a,AE))in enumerate(((4,26),(5,18),(6,22),(7,24),(8,27))):
		AY=Y[A1];f,k,l,C=r(AE,U if A1%2==0 else L);CW,CX=AS(AY,f,k,l);Bj=AQ(CW);C,D7,g,c,Bk,CY,C=BX(Bj,a,_C);Bg+=c;AW+=g;Bl=G(O(A)for A in b(CY,a*a)if any(A));CZ=G(O(A)for A in Bk);Aq+=D(Bl-CZ);Bf+=D(Bl)
		for m in Bk:
			AF=[E(m[A]*Bj[A][B]for A in A(12))for B in A(12)];Ca=[E(AF[A]*AY[A][B]for A in A(12))for B in A(12)]
			if S(Ca,CX)%f:Ar+=1
			if Bi(AF)!=Bi([-A for A in AF]):As+=1
			AX=I(AX,S(AF,AF)/(a*a)-_B)
	AU,Ao,Cb,Cc,t,u,v,w,x,y,z,T,Z,A0,Cd,AC=BZ(((35,43,4),(58,52,4),(80,57,4)),0,Y);T+=Bg;Z+=AW;Bm=[];AZ=N;At=0
	for(a,AE,Au)in((25,59,4),(35,59,4),(35,46,2),(58,54,2),(80,59,2)):
		Bn,Av,Aw=[],0,N
		for Ce in A(Au):m,AG,C,C,g,c,C,C=AB(Y[AC%D(Y)],a,AE,U if Ce%2==0 else L);AC+=1;Bn.append(m);T+=c;Av+=g;Z+=g;Aw=I(Aw,AG)
		Bo=E(Bn)/Au;AZ=I(AZ,Bo)
		if AE==59 and a<=35:At+=Av
		Bm.append(dict(R=a,b=AE,n=Au,exact_nodes=Av,max_tot_ir=int(Aw),mean=B(Bo,2)))
	import boot_dp as Aa;Ax=Aa.ctx(5);A2,Ab,c,Cf,Cg,Ch,Ay=16.,47.5,91,13,96,2,74.;Ac=(Ab-A2)/Cg;Ci=A2+Ch*Ac;Bp=A2+c*Ac;Cj=[(A2+Q.BOOT_KM1*Ac,B(Q.BOOT_TAU15/136e1*Ay,2)),(A2+Q.BOOT_KM*Ac,B(Q.BOOT_TAU2/136e1*Ay,2))];Ck=M._primes_upto(1<<14);Cl=random.Random(20261211+AL%997);A3=[]
	for C in A(800):
		n=Aa.lattice_e(Ax,Cl.randrange(1,Ax['r']))[0]
		if I(abs(A)for A in n[:6]).bit_length()>=128 or I(abs(A)for A in n[6:]).bit_length()>=160:continue
		Bq=Aa.ng(Ax,n)
		if not Bq or not M.is_ideal_primitive_oh(n[:6],n[6:]):continue
		AH,h=Bq,[]
		for AI in Ck:
			if AI*AI>AH:break
			while AH%AI==0:h.append(AI);AH//=AI
		Cm,AD=Aa._fs(AH,int(2.**Ab))if AH>1 else(_C,[])
		if not Cm:continue
		h+=AD
		if any(A>2.**Ab for A in h)or H.prod(A for A in h if A>2.**Ci)>2.**Ay or any(H.prod(A for A in h if A>2.**B)>2.**A for(B,A)in Cj)or E(1 for A in h if 2.**A2<A<=2.**Bp)>Cf or E(1 for A in h if 2.**Bp<A<=2.**Ab)>1:continue
		for V in sorted(G(h),reverse=_C):
			if V.bit_length()<22:continue
			for Ad in Ag(V):
				Br,Bs=X.DY(n[:6],Ad,V),X.DY(n[6:],Ad,V)
				if Br and Bs:
					Az=Br*pow(Bs,-1,V)%V
					if((6*o(AA,Ad,V)+2)*Az*Az+1)%V==0:A3.append((V.bit_length(),A8(V,Ad,Az)));break
			if D(A3)>=2:break
		if D(A3)>=2:break
	A_,B0,Bt,Bu,B1,B2,Bv,Bw=[],[],[],[],[],[],[],[]
	for(A1,(Cn,AY))in enumerate(A3):A9=U if A1%2==0 else L;f,k,l,AJ=r(51,A9,5);m,AG,C,C,g,c,C,C=s(AY,58,f,k,l,AJ);A_.append(m);Bt.append(AG);T+=c;Z+=g;B3,B4,B5,C=r(Cn,L,5);B6,B7,C,C,B8,B9,C,C=s(A8(B3,B4,B5),58,f,k,l,AJ);B0.append(B6);Bu.append(B7);T+=B9;Z+=B8
	from fractions import Fraction as BA;A4=Ah[CD]['tower'];Bx=A4['u_t'];Co,By,Cp,Cq,Cr=A4['lb'],A4['nA'],A4['nB'],A4['kA'],A4['kB'];Bz,B_,Ae,C0=1<<Co,1<<By,1<<Cp,1<<2*By;C1=[BA(A,3)for A in M.SIGMA_NUM];BB=[[BA(1)]+[BA(0)]*5,C1]
	for C in A(4):BB.append(M._pmul_h_q(BB[-1],C1))
	C2=P(P(int(3*BB[A][B])for A in A(6))for B in A(6));R=M._mh_int
	def C3(p_):B=P(S(A,p_)for A in C2);E=P(S(A,B)for A in C2);C=R(R(p_,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def Cs(pa,pb):B=P(A//3 for A in R(pa,pa));C=P(A//3 for A in R(pb,pb));D=R(AA,B);return B,C,C3(P((Bx+1)*D[A]+2*B[A]+C[A]for A in A(6)))//729
	def Ct(a2,b2):B=P(A//3 for A in R(a2,a2));C=P(A//3 for A in R(b2,b2));D=P(A//3 for A in R(a2,b2));I=P(A//3 for A in R(B,B));E=P(A//3 for A in R(C,C));F=P(A//3 for A in R(B,D));G=P(A//3 for A in R(B,C));H=P(A//3 for A in R(D,C));J=P(I[A]+8*F[A]+30*G[A]-4*H[A]-5*E[A]for A in A(6));K=P(5*F[A]+6*G[A]-7*H[A]-2*E[A]for A in A(6));L=R(AA,K);return C3(P(J[A]+L[A]for A in A(6)))//729
	def BC(xs):
		B=list(xs)
		while D(B)>1:B=[B[A]*B[A+1]if A+1<D(B)else B[A]for A in A(0,D(B),2)]
		return B[0]if B else 1
	BD=M._primes_upto(B_);Cu=BC([A for A in BD if A<=Bz]);Cv=BC([A for A in BD if Bz<A<=8192]);Cw=BC([A for A in BD if 8192<A<=B_])
	def C4(n_):
		A=n_;B=H.gcd(A,Cu)
		while B>1:A//=B;B=H.gcd(A,B)
		if A==1:return _C
		G=0
		for J in(Cv,Cw):
			B=J
			while A>1:
				B=H.gcd(A,B)
				if B==1:break
				A//=B;C=[B]
				while C:
					F=C.pop()
					if F<1<<20 or M._isp(F):
						G+=1
						if G>Cq:return _A
					else:E=M._brent(F);C.append(E);C.append(F//E)
		if A==1:return _C
		if A<C0:return A<=Ae
		if A>Ae*Ae or M._isp(A):return _A
		C=[A];I=0
		while C:
			D=C.pop()
			if D==1:continue
			if D<C0 or M._isp(D):
				if D>Ae:return _A
				I+=1
				if I>Cr:return _A
				continue
			E=M._brent(D)
			if E==D:return _A
			C.append(E);C.append(D//E)
		return _C
	Cx=[((A,1),)for A in A(12)]+[((B,1),(C,D))for B in A(12)for C in A(B+1,12)for D in(1,-1)]+[((B,1),(C,E),(D,F))for B in A(12)for C in A(B+1,12)for D in A(C+1,12)for E in(1,-1)for F in(1,-1)]
	def C5(side_,q_,s_,r_):
		V=side_;F=q_;U=[X.DY([int(A==B)for A in A(6)],s_,F)for B in A(6)];W=pow(U[0],-1,F);G=[[0]*12 for A in A(12)];G[0][0]=F
		for B in A(1,6):G[B][B]=1;G[B][0]=-U[B]*W%F
		for B in A(6):G[6+B][6+B]=1;G[6+B][0]=r_*U[B]*W%F
		Q.bareiss_lll_12d(G,BP,1,1,_A);R=[([E(B[A]*M.ZK_NUM[A][C]for A in A(6))for C in A(6)],[E(B[6+A]*M.ZK_NUM[A][C]for A in A(6))for C in A(6)])for B in G];I=[A[0]for A in R]+[[-A for A in A[0]]for A in R];J=[A[1]for A in R]+[[-A for A in A[1]]for A in R]
		for C in Cx:
			if D(C)==1:H=C[0][0];S=P(I[H]);T=P(J[H])
			elif D(C)==2:H=C[0][0];K=C[1][0]+(0 if C[1][1]==1 else 12);S=P(I[H][A]+I[K][A]for A in A(6));T=P(J[H][A]+J[K][A]for A in A(6))
			else:H=C[0][0];K=C[1][0]+(0 if C[1][1]==1 else 12);Y=C[2][0]+(0 if C[2][1]==1 else 12);S=P(I[H][A]+I[K][A]+I[Y][A]for A in A(6));T=P(J[H][A]+J[K][A]+J[Y][A]for A in A(6))
			if not any(S)or not any(T):continue
			a,b,L=Cs(S,T)
			if V==0:
				if L%F!=0:continue
				L//=F
			if L<=0 or not C4(L):continue
			N=Ct(a,b)
			if V==1:
				if N%F!=0:continue
				N//=F
			if N<=0 or not C4(N):continue
			O=[0]*12
			for(Z,c)in C:
				for B in A(12):O[B]+=G[Z][B]if c==1 else-G[Z][B]
			if not M.is_ideal_primitive_oh(O[:6],O[6:]):continue
			return O[:6],O[6:],N,L
	def C6(cs_,cq_,av_,bv_):
		A=cq_
		for B in Ag(A):
			E,D=X.DY(av_,B,A),X.DY(bv_,B,A)
			if D==0:continue
			C=E*pow(D,-1,A)%A
			if C==0:continue
			if BU(A,B,C,L if cs_==0 else U,Bx):return B,C
	Af=[];A5=_C
	for Cy in Ah[CD]['live_d2']:
		Cz,BE,BF,C,C7,C8,C=Cy;AB=C5(*Cz)
		if AB is J:A5=_A;continue
		AK=C6(BE,BF,AB[0],AB[1])
		if AK is J:A5=_A;continue
		Af.append((BE,BF,AK[0],AK[1]));BG=C5(BE,BF,AK[0],AK[1])
		if BG is J:A5=_A;continue
		BH=C6(C7,C8,BG[0],BG[1])
		if BH is J:A5=_A;continue
		Af.append((C7,C8,BH[0],BH[1]))
	for(A1,(C_,C9,D0,D1))in enumerate(Af):D2=L if C_==0 else U;A9=U if A1%2==0 else L;f,k,l,AJ=r(51,A9,5);m,AG,C,C,g,c,C,C=s(A8(C9,D0,D1),58,f,k,l,AJ);B1.append(m);Bv.append(AG);T+=c;Z+=g;B3,B4,B5,C=r(C9.bit_length(),D2,5);B6,B7,C,C,B8,B9,C,C=s(A8(B3,B4,B5),58,f,k,l,AJ);B2.append(B6);Bw.append(B7);T+=B9;Z+=B8
	BI=E(A_)/I(1,D(A_));BJ=E(B0)/I(1,D(B0));D3=E(Bt)/I(_B,E(Bu));BK=E(B1)/I(1,D(B1));BL=E(B2)/I(1,D(B2));D4=E(Bv)/I(_B,E(Bw));CA,CB,D5=Bb(AC,60,Cd,0,Y);i=d((w+3.*x)*1e2)/1e2;AV=bool(Aq==0 and Ar==0 and As==0 and p==0 and T==0 and A5 and AX<=.0024 and AW>0 and At>0 and AT and Am and An and u<=F and v<=F and t<=F and i<=F and A0<.9 and CA<=F and CB<=F and AZ<=1e1 and D(A3)==2 and 0<BI<=F and 0<BJ<=F and 0<BK<=F and 0<BL<=F and .99<=y and z<=1.01);return Ba(AV,T,Z,Ao,Cb,Cc,t,u,v,w,x,A0,y,z,AU,lll_stages=11,lll_delta='7/8',pair_setup_wc_ir=10304370,pair_setup_ok=AT,ht_estimator=CC,peak_mp_ub3=i,desc_fp_kernels=AN,d2_root_recon_exact_ok=A5,leaf_ir=AP,leaf_emit9_drain_neg_ir=8.285,small_ball_ref_pts=Bf,small_ball_exact_nodes=AW,exact_nodes_59b=At,missed_true_hits=Aq,pullback_equiv_errs=Ar,antipodal_canon_errs=As,small_ball_max_over=B(AX,6),max_ht_geom_ub3=CA,max_ht_hybrid_ub3=CB,max_sparse_mean=B(AZ,2),u5_post_sel_regime=[58,51],u5_post_sel_boot_bits=[A[0]for A in A3],u5_post_sel_boot_mean=B(BI,2),u5_post_sel_boot_ctrl_mean=B(BJ,2),u5_post_sel_boot_exc_over_ctrl=B(BI/I(1e-09,BJ),3),u5_post_sel_boot_tot_over_ctrl=B(D3,3),u5_post_sel_d2_primes=[A[1]for A in Af],u5_post_sel_d2_mean=B(BK,2),u5_post_sel_d2_ctrl_mean=B(BL,2),u5_post_sel_d2_exc_over_ctrl=B(BK/I(1e-09,BL),3),u5_post_sel_d2_tot_over_ctrl=B(D4,3),ht_band2_by_R=D5,sparse_regimes=Bm)
