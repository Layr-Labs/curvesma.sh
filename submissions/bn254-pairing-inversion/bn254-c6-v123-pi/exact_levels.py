U='ctrl_max_over';V='ctrl_runs_over_0024';T='zero_or_dup';S='missing';R='exact_levels';L='max_over';Q='exact_nodes';P=tuple;G=set;I=max;D=len;C=1.;E=sum;A=range;import math as H,random,json,sys,time;from fractions import Fraction as F;W,j,M=1<<32,1<<38,(1<<64)-1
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
	J(C-1,j,True);return Y,Z,B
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
	for d in A(runs):e=o[d%D(o)];F=P.randrange(1<<23,1<<25);M=[I(1,H.isqrt(int(A*F)))for A in e];W=[[M[B]if A==B else P.randint(-(M[A]//2),M[A]//2)if A<B else 0 for A in A(12)]for B in A(12)];K=[[E(W[B][A]*W[C][A]for A in A(12))for C in A(12)]for B in A(12)];N=G(O(A)for A in b(K,F)if any(A));J,f,X=k(K,F,True);Y=G(J);g=H.sumprod;Z=lambda x:E(x[A]*g(K[A],x)for A in A(12));B['runs']+=1;B['ref_points']+=D(N);B[Q]+=f[Q];B[R]+=E(X[A+1]>=F*X[A]for A in A(3,12));B[S]+=D(N-G(O(A)for A in Y));B['extra']+=D(G(O(A)for A in Y)-N);B[T]+=E(not any(A)for A in J)+D(J)-D(G(O(A)for A in J));B[L]=I(B[L],I((Z(A)/F-1 for A in J),default=-C));h,i,i=k(K,F,False);a=I((Z(A)/F-1 for A in h),default=-C);B[V]+=a>.0024;B[U]=I(B[U],a)
	B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[V]>0;B['seconds']=round(time.time()-c,3);return B
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
def verify_cells_theta(desc_data,rmax=117):import descent_bn254_v6 as D;return D.verify_cells_theta(desc_data,rmax)
def verify_desc_fp_kernels(seed=20261210):
	import re,pt_verify as PT,v20_lat_b2 as V2;from collections import Counter as Ct;from pathlib import Path;dr=Path(__file__).resolve().parent;tx=(dr/'kernels_desc.s').read_text();ix=not re.search(r'\b[xw]18\b',tx)and not re.search(r'\b[vqdsb]\d+\b',tx);au=PT.AU(tx,ext=(),sink=0,lazy=(),dl=());sg=Ct(x for x in au.sg if x);v3=V2.count_kernel_segments(str(dr/'kernels_v32.s'));e9s,e9l=v3['emit9_step1'],v3['emit9_last'];rj={k:next(i for i,s in enumerate(au.sg)if s==f'd_body_{k}'and au.txt[i].strip().startswith('b.lo'))-au.sg.index(f'd_body_{k}')+1 for k in A(2,12)};fp=[sg['d_k0_body']-(e9s-e9l)+sg['d_k0_back'],sg['d_top_2']+sg['d_body_2']+sg['d_k1_exit']]+[sg[f'd_top_{k}']+sg[f'd_body_{k}']for k in A(3,12)]+[sg['d_top_11']+sg['d_body_11']];fpr=[1+sg['d_k0_skip']+sg['d_k0_back'],sg['d_top_2']+rj[2]]+[sg[f'd_top_{k}']+rj[k]for k in A(3,12)]+[sg['d_top_11']+rj[11]];po=True
	for s_,ln in zip(au.sg,au.txt):
		if not s_:continue
		tk=ln.strip().replace(',',' ').split();op=tk[0];wr=G()
		if op=='ld64b':r0=int(tk[1][1:]);wr=G(A(r0,r0+8))
		elif op=='ldp':wr={int(tk[1][1:]),int(tk[2][1:])}
		elif op not in('str','stp','cmp','tbnz','tbz','br','ret')and not op.startswith('b')and D(tk)>1 and tk[1][0]in'xw'and tk[1][1:].isdigit():wr={int(tk[1][1:])}
		if s_ in('d_top_2','d_body_2','d_k0_body','d_k0_skip','d_k0_back','d_k1_exit'):
			if wr&{1,12,13,14,15,16,17,26,27,28,29,30}:po=False
		elif wr&{16,26,27,28,29}:po=False
	s64=lambda v:v-(1<<64)if v>=1<<63 else v;SP,LT,JT=1<<20,2<<20,3<<20;PT.MEM.reg=[];PT.MEM.pg={};PT.MEM.add(SP,SP+131072);PT.MEM.add(LT,LT+65536);PT.MEM.add(JT,JT+4096);g=random.Random(seed);er=mb2=mk0=msk=mt2=mb4=mb3=rb2=rb3=rb4=rk0=remp=mch=0
	for _ in A(16):
		D2=g.randint(-20,20);Kc=(D2<<32)+g.randint(-5000,5000);N2,X2,r2=100,g.randint(1,1<<28),1<<37;k1b,l12,m1,l02,j0b=g.randint(-100<<32,100<<32),g.randint(-2<<32,2<<32),1<<28,g.randint(-2<<32,2<<32),g.randint(-100<<32,100<<32);NW1,N1,cl_,co_,X1,Sv,Wc,m0=(1<<32)-101,100,20000+(937<<32),3<<32,g.randint(1,1<<28),g.randint(1<<20,1<<26),1<<32,5<<28;NW0,N0=(1<<32)-101,100;a1,b1,a2,b2,as2,bs2,a0,b0=[g.getrandbits(48)for _ in A(8)];l01=g.randint(-2<<32,2<<32);tS=2*Sv
		for i,v in enumerate((N2,X2,r2,k1b,l12,m1,l02,j0b)):PT.MEM.wr(SP+320+8*i,8,v&M)
		for i,v in enumerate((NW1,N1,cl_,co_,X1,Sv,Wc,m0)):PT.MEM.wr(SP+384+8*i,8,v&M)
		for i,v in enumerate((a1,b1,a2,b2,as2,bs2,NW0,N0)):PT.MEM.wr(SP+448+8*i,8,v&M)
		g2=I(0,abs(Kc-(D2<<32))-N2)>>13;r1=r2-(g2*g2*X2>>64);q1=r1*m1>>64;e1=3<<32;PT.MEM.wr(LT+8*q1,8,e1);k1=s64((k1b-l12*D2)&M);j0_=s64((j0b-l02*D2)&M);H1=(k1+NW1-e1)>>32;O1=(k1+N1+e1)>>32;c1=O1-H1;pd=((c1*cl_+co_)&M)>>32;R1=abs(k1-(H1<<32))>>13;Ue=r1+pd-(R1*R1*X1>>64);fe=((Wc-2*(k1-(H1<<32)))*Sv)>>32;j0e=s64((j0_-l01*H1)&M);ae=(a2+D2*as2+H1*a1)&M;be=(b2+D2*bs2+H1*b1)&M;q0=Ue*m0>>64;e0=2<<32;PT.MEM.wr(LT+8*q0,8,e0);H2=(j0e+NW0-e0)>>32;O2=(j0e+N0+e0)>>32;c0=O2-H2;PT.MEM.wr(JT+8*c0,8,PT.CODEB+4*au.lab['.Ld_done'])
		for i in A(D(PT.R)):PT.R[i]=0
		PT.R[0],PT.R[2],PT.R[12],PT.R[13],PT.R[14],PT.R[15],PT.R[16],PT.R[17],PT.R[26],PT.R[27],PT.R[28],PT.R[29],PT.R[30],PT.R[32]=D2&M,Kc&M,SP+384,b1,SP+448,JT,LT,SP+320,a0,b0,tS&M,l01&M,m0&M,SP
		au.clear();s_=au.run('.Lde_2',stops=('.Ldk0_top','.Ldt_2'));mb2=I(mb2,E(au.hits));er+=(s_!='.Ldk0_top')+(s64(PT.R[19])!=Ue)+(s64(PT.R[20])!=fe)+(s64(PT.R[21])!=j0e+NW0)+(s64(PT.R[22])!=j0e+N0)+(PT.R[23]!=c1)+(PT.R[24]!=ae)+(PT.R[25]!=be)+(PT.R[4]!=a1)+(PT.R[13]!=b1)
		au.clear();s2=au.run('.Ldk0_top',stops=('.Ld_done','.Ldk0_skip'));mk0=I(mk0,E(au.hits));er+=(s2!='.Ld_done')+(PT.R[0]!=c0)+(PT.R[2]!=((ae+H2*a0)&M))+(PT.R[5]!=((be+H2*b0)&M))+(s64(PT.R[19])!=Ue-fe)+(s64(PT.R[20])!=fe+tS)+(PT.R[23]!=c1-1)
		PT.MEM.wr(LT+8*q0,8,0);PT.R[19],PT.R[20],PT.R[21],PT.R[22],PT.R[23]=Ue&M,fe&M,((1<<31)+NW0)&M,((1<<31)+N0)&M,2;au.clear();se_=au.run('.Ldk0_top',stops=('.Ldk0_back','.Ldt_2'));remp=I(remp,E(au.hits)+1);er+=(se_!='.Ldk0_back')+(PT.R[23]!=1)
		PT.R[19],PT.R[23]=(-1)&M,2;au.clear();s4=au.run('.Ldk0_top',stops=('.Ldk0_back','.Ldt_2'));rk0=I(rk0,E(au.hits)+1);er+=(s4!='.Ldk0_back')+(PT.R[23]!=1);PT.R[23]=0;au.clear();s5=au.run('.Ldk0_skip',stops=('.Ldk0_top','.Ldt_2'));msk=I(msk,E(au.hits));er+=s5!='.Ldt_2';PT.MEM.wr(SP+320+16,8,0);PT.R[0],PT.R[2]=D2&M,((D2+10000)<<32)&M;au.clear();sr2=au.run('.Lde_2',stops=('.Ldk0_top','.Ldt_2'));rb2=I(rb2,E(au.hits));er+=sr2!='.Ldt_2';PT.MEM.wr(SP+304,8,(D2+1)&M);PT.MEM.wr(SP+312,8,Kc&M);PT.MEM.wr(SP+16,8,D2&M);au.clear();s6=au.run('.Ldt_2',stops=('.Lde_2','.Ldt_3'));mt2=I(mt2,E(au.hits));er+=(s6!='.Lde_2')+(s64(PT.R[0])!=D2+1);PT.MEM.wr(SP+16,8,(D2+1)&M);au.clear();er+=au.run('.Ldt_2',stops=('.Lde_2','.Ldt_3'))!='.Ldt_3'
	for _ in A(10):
		At=[g.randint(-40,40)for _ in A(12)];A4=At[4];Bc=(A4<<32)+g.randint(-1000,1000);Bd,Be,Bf=100,g.randint(1,1<<24),1<<37;Bg,Bh=g.randint(-200<<32,200<<32),g.randint(-4<<32,4<<32);Bi,Bj,Bk=1<<28,100,(1<<32)-101;Bl,Bm,Bn,Bo=g.getrandbits(48),g.getrandbits(48),g.getrandbits(44),g.getrandbits(44);Bp,Bq,Br=[[g.randint(-(1<<35),1<<35)for _ in A(8)]for _ in A(3)];PT.MEM.wr(SP,8,0)
		for t_ in A(5,12):PT.MEM.wr(SP+64+8*(t_-4),8,At[t_]&M)
		s,c=SP+832,SP+512
		for t_,u in enumerate((Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk)):PT.MEM.wr(s+8*t_,8,u&M)
		PT.MEM.wr(s+80,8,Bl&M);PT.MEM.wr(s+88,8,Bm&M);PT.MEM.wr(s+128,8,Bn&M);PT.MEM.wr(s+136,8,Bo&M)
		for t_,u in enumerate(Bp):PT.MEM.wr(s+192+8*t_,8,u&M)
		Bv,Bw,Bx,By,Bz=100,g.randint(1,1<<24),g.randint(-(1<<35),1<<35),g.randint(-(1<<35),1<<35),g.randint(-(1<<35),1<<35);PT.MEM.wr(c,8,Bv);PT.MEM.wr(c+8,8,Bw);PT.MEM.wr(c+32,8,Bx&M);PT.MEM.wr(c+56,8,By&M);PT.MEM.wr(c+64,8,Bz&M);PT.MEM.wr(c+72,8,2<<28);PT.MEM.wr(c+112,8,Bj&M);PT.MEM.wr(c+120,8,Bk&M);PT.MEM.wr(c+128,8,Bn&M);PT.MEM.wr(c+136,8,Bo&M)
		for t_,u in enumerate(Bq):PT.MEM.wr(c+192+8*t_,8,u&M)
		for t_,u in enumerate(Br):PT.MEM.wr(c+256+8*t_,8,u&M)
		N2,X2,l12,m1,l02=100,g.randint(1,1<<24),g.randint(-2<<32,2<<32),3<<28,g.randint(-2<<32,2<<32);NW1,N1,cl_,co_,X1,Sv,Wc,m0=(1<<32)-101,100,20000+(937<<32),3<<32,g.randint(1,1<<24),g.randint(1<<20,1<<24),1<<32,5<<28;NW0,N0=(1<<32)-101,100;a1,b1,as2,bs2,a0,b0=[g.getrandbits(44)for _ in A(6)];l01=g.randint(-2<<32,2<<32);tS=2*Sv
		PT.MEM.wr(SP+32,8,b1&M);PT.MEM.wr(SP+40,8,m0&M);PT.MEM.wr(SP+48,8,JT&M)
		for i,v in enumerate((N2,X2,0,0,l12,m1,l02,0)):PT.MEM.wr(SP+320+8*i,8,v&M)
		for i,v in enumerate((NW1,N1,cl_,co_,X1,Sv,Wc,m0)):PT.MEM.wr(SP+384+8*i,8,v&M)
		for i,v in enumerate((a1,b1,0,0,as2,bs2,NW0,N0)):PT.MEM.wr(SP+448+8*i,8,v&M)
		B_=I(0,abs(Bc-(A4<<32))-Bd)>>13;Au=Bf-(B_*B_*Be>>64);Av=2<<32;PT.MEM.wr(LT+8*(Au*Bi>>64),8,Av);Ax=(Bg-Bh*A4)&M;Ay=s64(Ax);A5=(Ay+Bk-Av)>>32;C1,C2,C3=[-E(B[a]*At[4+a]for a in A(8))&M for B in(Bp,Bq,Br)];C4=I(0,abs(Ay-(A5<<32))-Bv)>>13;Cl=Au-(C4*C4*Bw>>64);PT.MEM.wr(LT+8*(Cl*(2<<28)>>64),8,Av);K2=s64((C1-Bx*A5)&M);D2=(K2+Bk-Av)>>32;k1b=s64((C2-By*A5)&M);j0b=s64((C3-Bz*A5)&M);a2=(Bl+A4*Bn+A5*Bn)&M;b2=(Bm+A4*Bo+A5*Bo)&M;g2=I(0,abs(K2-(D2<<32))-N2)>>13;r1=Cl-(g2*g2*X2>>64);PT.MEM.wr(LT+8*(r1*m1>>64),8,3<<32);k1=s64((k1b-l12*D2)&M);j0_=s64((j0b-l02*D2)&M);H1=(k1+NW1-(3<<32))>>32;O1=(k1+N1+(3<<32))>>32;c1=O1-H1;pd=((c1*cl_+co_)&M)>>32;R1=abs(k1-(H1<<32))>>13;Ue=r1+pd-(R1*R1*X1>>64);fe=((Wc-2*(k1-(H1<<32)))*Sv)>>32;j0e=s64((j0_-l01*H1)&M);ae=(a2+D2*as2+H1*a1)&M;be=(b2+D2*bs2+H1*b1)&M;PT.MEM.wr(LT+8*(Ue*m0>>64),8,2<<32);H2=(j0e+NW0-(2<<32))>>32;O2=(j0e+N0+(2<<32))>>32;c0=O2-H2;PT.MEM.wr(JT+8*c0,8,PT.CODEB+4*au.lab['.Ld_done'])
		for i in A(31):PT.R[i]=0xdeadbeef00000000|i
		PT.R[31]=0
		PT.R[0],PT.R[2],PT.R[16],PT.R[26],PT.R[27],PT.R[28],PT.R[29],PT.R[30],PT.R[32]=A4&M,Bc&M,LT,a0,b0,tS&M,l01&M,s,SP
		au.clear();sch=au.run('.Lde_4',stops=('.Ld_done','.Ldt_4','.Ldt_3','.Ldt_2','.Ldk0_skip'));mch=I(mch,E(au.hits));er+=(sch!='.Ld_done')+(PT.R[0]!=c0)+(PT.R[1]!=8)+(PT.R[2]!=((ae+H2*a0)&M))+(PT.R[5]!=((be+H2*b0)&M))+(PT.R[12]!=SP+384)+(PT.R[13]!=b1)+(PT.R[14]!=SP+448)+(PT.R[15]!=JT)+(PT.R[17]!=SP+320)+(PT.R[30]!=m0)+(s64(PT.R[19])!=Ue-fe)+(s64(PT.R[20])!=fe+tS)+(PT.R[23]!=c1-1)
		PT.R[0],PT.R[2],PT.R[16],PT.R[30],PT.R[32]=A4&M,Bc&M,LT,s,SP;au.clear();s4=au.run('.Lde_4',stops=('.Lde_3','.Ldt_4'));mb4=I(mb4,E(au.hits));er+=(s4!='.Lde_3')+(s64(PT.R[0])!=A5);au.clear();s3=au.run('.Lde_3',stops=('.Lde_2','.Ldt_3'));mb3=I(mb3,E(au.hits));er+=(s3!='.Lde_2')+(PT.R[13]!=b1)+(PT.R[15]!=JT)+(PT.R[30]!=m0)
		PT.MEM.wr(s+16,8,0);PT.R[0],PT.R[2],PT.R[30]=A4&M,((A4+10000)<<32)&M,s;au.clear();sr4=au.run('.Lde_4',stops=('.Lde_3','.Ldt_4'));rb4=I(rb4,E(au.hits));er+=sr4!='.Ldt_4';PT.MEM.wr(c+16,8,0);PT.R[0],PT.R[2],PT.R[30]=A5&M,((A5+10000)<<32)&M,c;au.clear();sr3=au.run('.Lde_3',stops=('.Lde_2','.Ldt_3'));rb3=I(rb3,E(au.hits));er+=sr3!='.Ldt_3'
	return dict(ok=bool(ix and po and er==0 and e9s==6 and e9l==4 and mb2<=sg['d_body_2']and mk0<=sg['d_k0_body']and msk<=sg['d_k0_skip']+sg['d_k0_back']+sg['d_k1_exit']and mt2<=sg['d_top_2']and mb4<=sg['d_body_4']and mb3<=sg['d_body_3']and rb2<=rj[2]and rb3<=rj[3]and rb4<=rj[4]and rk0<=fpr[0]and remp<=fp[0]and mch<=sg['d_body_4']+sg['d_body_3']+sg['d_body_2']+sg['d_k0_body']and fp==[19,52,50,74,53,51,49,47,45,43,41,41]and fpr==[9,16,19,19,19,19,19,19,19,19,19,19]),no_x18_no_simd=ix,pinned_regs_ok=po,errs=er,df_fp_cl=fp,df_fpr_cl=fpr,d_body_ir=[mb4,mb3,mb2,mt2,mk0,msk],d_rej_ir=[rb4,rb3,rb2,rk0,remp],chain_4to0_ir=mch)
def verify_descent_b2_fp_dfs(M,DESC,seed=20261210,which='core'):
	t0=time.time();import v20_lat_b2 as V2,fd_bounds as FD;rn,sp,sq,lg,cl,ev,sm,Y=round,H.sumprod,H.sqrt,H.log,H.ceil,V2._eval_poly,V2._sqrt_mod,V2.Y;g=random.Random(seed);dat=M.load_data();wt=M.load_witnesses();ce={int(a):v for a,v in dat['descent']['cells'].items()};G6=M.build_exact_int_geom(dat['t4_geom'])[0];I6=[[int(i==x)for x in A(6)]for i in A(6)];kd=verify_desc_fp_kernels(seed);FP,FPr,AE,SH=kd['df_fp_cl'],kd['df_fpr_cl'],V2.AE,DESC.SIEVE_HIT;A4=((9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8));DF,LF,M6=1.3e7,8.3,(1<<64)-1;VD=[H.pi**(d/2.)/H.gamma(d/2.+1.)for d in A(13)];rl=lambda B:DESC.bareiss_lll_12d(B,I6,1,1,False,9,32,A4[1:])
	def hv(q,s,r):
		i3=pow(3,-1,q);u=[1]
		for _ in A(5):u.append(u[-1]*s%q)
		z=[E(M.ZK_NUM[b][a]*u[a]for a in A(6))*i3%q for b in A(6)];return z+[(-r*a)%q for a in z]
	def sqr(q,s,r):
		h_=hv(q,s,r);i0=pow(h_[0],-1,q);hq=q>>1;Bm=[[q if x==0 else 0 for x in A(12)]]+[[((-h_[i]*i0%q)-(q if(-h_[i]*i0%q)>hq else 0))if x==0 else int(x==i)for x in A(12)]for i in A(1,12)]
		return DESC.bareiss_lll_12d(Bm,G6,1,1,False,11,40,((9,10),))
	sf,sg,sb=[],[],[]
	for sd,qs,ss,rs in wt['special_q']:
		qi=M.b62d(qs)
		if qi.bit_length()>175:continue
		sb.append(qi.bit_length());(sf if sd=='f'else sg).append(sqr(qi,M.b62d(ss),M.b62d(rs)))
	sa=[x for pr in zip(sf,sg)for x in pr];ie=0;WC,FC=M.W_COEFFS,M.F_REC_COEFFS
	def _rt(pl,p):
		xp=M._ppowmod([0,1],p,pl,p)
		if D(xp)<2:xp+=[0]*(2-D(xp))
		xp[1]=(xp[1]-1)%p;gp=M._pgcd(xp,pl,p);return M._roots_mod(gp,p)if D(gp)>1 else[]
	def ir(p,sd,uv=M.U_BN254):
		cs=[]
		for s in Y(p):
			if sd=='g':
				S=-((uv+1)*ev(WC,s,p)+2)%p
				if S:
					r0=sm(pow(S,-1,p),p)
					if r0>0:cs+=((s,r0),(s,p-r0))
			else:
				for tv in _rt([ev(FC[d],s,p)for d in(0,2,4,6,8)],p):
					r0=sm(tv,p)
					if r0>0:cs+=((s,r0),(s,p-r0))
		return cs
	def nx(nb,sd,uv=M.U_BN254):
		nonlocal ie
		while 1:
			p=g.randrange(1<<(nb-1),1<<nb)|1
			if not M._isp(p):continue
			cs=ir(p,sd,uv)
			if cs:
				s,rv=g.choice(cs)
				if ev(M.H_COEFFS,s,p):ie+=1
				if sd=='g':
					if(((uv+1)*ev(WC,s,p)+2)*rv*rv+1)%p:ie+=1
				elif E(ev(FC[d],s,p)*pow(rv,d,p)for d in(0,2,4,6,8))%p:ie+=1
				return p,s,rv
	def pb(Bq,p,s_,rp):
		hp=hv(p,s_,rp);cc=[sp(Bq[x],hp)%p for x in A(12)];pv=next((x for x in A(12)if cc[x]),-1)
		if pv<0:return None,None
		ip=pow(cc[pv],-1,p);h2=p>>1;Bp=[]
		for x in A(12):
			rw=[0]*12
			if x==pv:rw[pv]=p
			else:rw[x]=1;v=(-cc[x]*ip)%p;rw[pv]=v-p if v>h2 else v
			Bp.append(rw)
		if pv:Bp[0],Bp[pv]=Bp[pv],Bp[0]
		return Bp,hp
	def gv(Bd,R,p):Nd=[.5*VD[d]*(R**d)*sq(Bd[12-d])/p for d in A(13)];return LF+(FP[11]+E(FP[c]*(Nd[11-c]+2.*Nd[10-c])for c in A(10))+FP[10]*(Nd[1]+2.))/(ce[R]/p)
	def df(Br,R,co=False):
		Gm=[[sp(Br[i],Br[x])for x in A(12)]for i in A(12)];T=R*R;Bd,Vm=K(Gm);lt=[[(Vm[a][c]<<32)//Bd[c+1]for a in A(c+1,12)]for c in A(12)];l01,l02,l0h,l12,l1h=lt[0][0],lt[0][1],lt[0][2:],lt[1][0],lt[1][1:];Xm=[min(M6,(Bd[a+1]<<64)//(Bd[a]*T))for a in A(12)];mm=[((Bd[a]*T<<38)+Bd[a+1]-1)//Bd[a+1]for a in A(12)];Ib=[0]*12
		for d in A(11,-1,-1):Ib[d]=H.isqrt((Bd[d]*T+Bd[d+1]-1)//Bd[d+1])+1+E((Ib[a]+1)//2 for a in A(d+1,12))
		nn=[E(Ib[a]for a in A(c+1,12))+1 for c in A(12)];Sv=(Bd[2]<<38)//(Bd[1]*T);tS=2*Sv;oo=[Bd[a+1]>=T*Bd[a]for a in A(12)];m0,m1,N0,N1,X1,X2,o0,o1=mm[0],mm[1],nn[0],nn[1],Xm[1],Xm[2],oo[0],oo[1];NW,NW1=W-1-N0,W-1-N1;Fv,BY,Cb=[0]*12,[0]*12,[0]*12;ex=ht=er=ck=0;pt=[];u4=1<<40;u4m=u4-1;bl_=int.bit_length;AE_=AE;AEs=[AE_[(64-b)<<11:(65-b)<<11]for b in A(65)]
		def J(lv,rm,az):
			nonlocal ex,ht,er,ck;BY[lv]+=1;Kc=-sp(lt[lv],Fv[lv+1:])if lv<11 else 0
			if oo[lv]:
				ex+=1;pe=E(Vm[a][lv]*Fv[a]for a in A(lv+1,12));ae=T*Bd[lv]*Bd[lv+1];be=rm*ae;Le,Me=divmod(-pe,Bd[lv+1]);m_1=int(lv==0)
				def em(dv,nr):
					nonlocal ht;Fv[lv]=dv
					if lv:J(lv-1,nr,az and dv==0)
					else:
						ht+=1
						if co:pt.append(P(Fv))
				if Me==0 and rm==j and Bd[lv+1]==T*Bd[lv]and(not az or Le-1>=m_1):em(Le-1,0)
				for De,cx in((Le,Me),(Le+1,Bd[lv+1]-Me)):
					if(not az or De>=m_1)and j*cx*cx<=be:em(De,(be-j*cx*cx)//ae)
				Fv[lv]=0;return
			qr=(rm*mm[lv]>>64)+1
			if qr<1 or qr>=u4:er+=1;return
			al=qr-1;b_=bl_(al);e_=AEs[b_][al>>(b_-11)if b_>=11 else al<<(11-b_)if b_ else 0];Nk=nn[lv];H0=int(lv==0)if az else(Kc-Nk-e_+W-1)>>32;O0=(Kc+Nk+e_)>>32
			if H0>O0:return
			if lv==0:
				ht+=O0-H0+1
				if co:
					for Dv in A(H0,O0+1):Fv[0]=Dv;pt.append(P(Fv))
			elif lv==1:
				Ml=O0-H0+1
				if Ml>937:er+=1
				Rf=abs((H0<<32)-Kc)>>13;U_=rm+(2*Ml*Nk*Sv>>32)+2+937*(O0-H0)+1-(Rf*Rf*X1>>64);fc=((2*H0+1)*W-2*Kc)*Sv>>32;j0=-sp(lt[0][1:],Fv[2:])-l01*H0
				for Dv in A(H0,O0+1):
					if U_>=0:
						if o0:Fv[1]=Dv;J(0,U_,az and Dv==0)
						else:
							BY[0]+=1;q0=U_*m0>>64
							if q0>=u4m:er+=1
							else:
								b0=bl_(q0);e0=AEs[b0][q0>>(b0-11)if b0>=11 else q0<<(11-b0)if b0 else 0];H1=1 if az and Dv==0 else(j0+NW-e0)>>32;O1=(j0+N0+e0)>>32
								if H1<=O1:
									dh=O1-H1+1;ht+=dh
									if dh>128:ck+=(dh-1)>>7
									if co:
										Fv[1]=Dv
										for D0 in A(H1,O1+1):Fv[0]=D0;pt.append(P(Fv))
					else:Cb[0]+=1
					U_-=fc;fc+=tS;j0-=l01
			elif lv==2 and not o1 and not o0 and not co:
				f3=Fv[3:];k1b=-sp(l1h,f3)-l12*H0;j0b=-sp(l0h,f3)-l02*H0;by1=cb1=by0=cb0=hl=0;_r=A;_A=AEs
				for Dv in _r(H0,O0+1):
					gd=(Dv<<32)-Kc
					if gd<0:gd=-gd
					Rd=(gd-Nk if gd>Nk else 0)>>13;id_=Rd*Rd*X2>>64
					if id_<=rm:
						r1=rm-id_;by1+=1;q1=(r1*m1>>64)+1
						if q1<1 or q1>=u4:er+=1
						else:
							a1=q1-1;b1=bl_(a1);e1=_A[b1][a1>>(b1-11)if b1>=11 else a1<<(11-b1)if b1 else 0];az1=az and Dv==0;H1=0 if az1 else(k1b+NW1-e1)>>32;O1=(k1b+N1+e1)>>32
							if H1<=O1:
								Ml=O1-H1+1
								if Ml>937:er+=1
								Rf=(H1<<32)-k1b
								if Rf<0:Rf=-Rf
								U_=r1+(2*Ml*N1*Sv>>32)+2+937*(O1-H1)+1-((Rf>>13)*(Rf>>13)*X1>>64);fc=((2*H1+1)*W-2*k1b)*Sv>>32;j0=j0b-l01*H1
								for ki_ in _r(Ml):
									if U_>=0:
										by0+=1;q0=U_*m0>>64
										if q0>=u4m:er+=1
										else:
											b0=bl_(q0);e0=_A[b0][q0>>(b0-11)if b0>=11 else q0<<(11-b0)if b0 else 0];dh=((j0+N0+e0)>>32)-(1 if az1 and H1+ki_==0 else(j0+NW-e0)>>32)+1
											if dh>0:
												hl+=dh
												if dh>128:ck+=(dh-1)>>7
									else:
										if fc>=0:cb0+=Ml-ki_;break
										cb0+=1
									U_-=fc;fc+=tS;j0-=l01
					else:cb1+=1
					k1b-=l12;j0b-=l02
				BY[1]+=by1;Cb[1]+=cb1;BY[0]+=by0;Cb[0]+=cb0;ht+=hl
			else:
				Xk=Xm[lv]
				for Dv in A(H0,O0+1):
					gd=abs((Dv<<32)-Kc);Rd=(gd-Nk if gd>Nk else 0)>>13;id_=Rd*Rd*Xk>>64
					if id_<=rm:Fv[lv]=Dv;J(lv-1,rm-id_,az and Dv==0)
					else:Cb[lv-1]+=1
			Fv[lv]=0
		J(11,j,True);return E(FP[c]*BY[c]+FPr[c]*Cb[c]for c in A(12))+1960*ex+18*ck+LF*ht,ht,ex,er,pt,Gm,Bd
	def r1(Bq,R,nb,sd,uv=M.U_BN254):p,s_,rp=nx(nb,sd,uv);Br=rl(pb(Bq,p,s_,rp)[0]);to,h0,en,e_,_,_,Bd=df(Br,R);e0=ce[R]/p;return I(0.,to-DF)/e0,to,h0,e0,en,e_,(to/e0)/gv(Bd,R,p)
	def es(st,bi=0):
		rg_,pk,mn,mx,er,ex,av,lm,mm_=[],[],9.,0.,0,0,0.,{},0.
		for R,nb,nl in st:
			vs,ao,hs,eh=[],[],0.,0.
			for ki in A(nl):v,_,h0,e0,en,e_,a_=r1(sa[bi%D(sa)],R,nb,'f'if ki%2==0 else'g');bi+=1;vs.append(v);pk.append(v);hs+=h0;eh+=e0;er+=e_;ex+=en;ao.append(a_);av=I(av,a_)
			m=E(vs)/nl;mm_=I(mm_,m);s2=sq(E((x-m)**2 for x in vs)/(nl-1)/nl)if nl>1 else 0.;hd=hs/eh;mn=min(mn,hd);mx=I(mx,hd);lm[(R,nb)]=(m,s2*s2);rg_.append(dict(R=R,b=nb,n=nl,h_over_eh=rn(hd,4),mean=rn(m,2),se=rn(s2,2),ub2_95=cl((m+2.*s2)*100.)/100.,ub3=cl((m+3.*s2)*100.)/100.,max=rn(I(vs),2),act_over_vol_max=rn(I(ao),3)))
		mu=E(pk)/D(pk);s2=sq(E((x-mu)**2 for x in pk)/(D(pk)-1)/D(pk));return rg_,pk,mu,s2,cl((mu+3.*s2)*100.)/100.,mm_,mn,mx,er,ex,av,lm,bi
	po=10304370+DF<=DESC.PAIR_SETUP;lo=8.272<=LF;so=D(sa)==20 and I(sb)<=175 and kd['ok'];mk=lambda ok,er,ex,pk,mu,s2,u3,mr,av,mn,mx,rg_,**kw:dict(ok=ok,which=which,seed=seed,sieve_hit_budget=SH,dfs_fixed_ir=int(DF),pair_setup_budget=int(DESC.PAIR_SETUP),sq_count=D(sa),sq_max_bits=I(sb),ideal_root_errs=ie,u40_or_m_errs=er,exact_nodes_total=ex,peak_lattices=D(pk),peak_pooled_mean=rn(mu,2),peak_pooled_se=rn(s2,2),peak_pooled_ub3=u3,max_regime_mean=rn(mr,2),max_act_over_vol=rn(av,3),hit_density_min_max=[rn(mn,4),rn(mx,4)],regimes=rg_,seconds=rn(time.time()-t0,3),**kw)
	def mtr(bi,hi_,lm=None,dn=0):
		bp={}
		for nb in A(25,hi_):
			bp[nb]=[]
			for ki in A(2):Bq=sa[bi%D(sa)];bi+=1;p,s_,rp=nx(nb,'f'if ki%2==0 else'g');Br=rl(pb(Bq,p,s_,rp)[0]);Bd,_=K([[sp(Br[i],Br[x])for x in A(12)]for i in A(12)]);bp[nb].append((p,Bd))
		rs=[];gm_=hm_=0.
		for R,Jb in(((35,59),(45,59),(58,59),(68,59),(80,59),(95,59),(104,59))if dn else((35,59),(45,59),(58,59),(68,59),(80,59),(95,59),(104,59),(68,54))):
			_,p1,_,_,_=FD.desc_b1_6d6d_cost(R,54.4 if Jb==54 else 59.,ce[R],SH,DESC.SCAN,DESC.ZERO,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA);bh=I(nb for nb in A(p1+1,hi_)if R/2.**((nb-.5)/12.)>=3.65)if dn else Jb;Wt=lg(bh/p1);gs=gv_=hs_=hv_=0.
			for nb in A(p1+1,bh+1):
				wb=lg(nb/(nb-1.))/Wt;vs=[I(0.,gv(Bd,R,p)-DF/(ce[R]/p))for p,Bd in bp[nb]];mg=E(vs)/2.;vg=E((x-mg)**2 for x in vs)/2.;gs+=wb*mg;gv_+=wb*wb*vg
				if not dn:mh,vh=lm.get((R,nb),(mg,vg));hs_+=wb*mh;hv_+=wb*wb*vh
			gu=cl((gs+3.*sq(gv_))*100.)/100.;gm_=I(gm_,gu)
			if dn:rs.append(dict(R=R,p1=p1,b_hi=bh,dense_geom_mean=rn(gs,2),dense_geom_ub3=gu))
			else:hu=cl((hs_+3.*sq(hv_))*100.)/100.;hm_=I(hm_,hu);rs.append(dict(R=R,J=54.4 if Jb==54 else 59.,p1=p1,geom_mean=rn(gs,2),geom_ub3=gu,hybrid_mean=rn(hs_,2),hybrid_ub3=hu))
		return gm_,hm_,rs
	if which in('peak','hi','dense'):
		st=((35,41,2),(35,42,4),(45,46,4),(58,50,2),(58,51,4))if which=='peak'else((68,53,4),(68,54,2),(80,56,4),(104,59,4))if which=='hi'else((45,44,2),(68,51,3));rg_,pk,mu,s2,u3,mr,mn,mx,er,ex,av,_,bi=es(st);u2=cl((mu+2.*s2)*100.)/100.;kw={}
		if which=='dense':
			for r_ in rg_:r_['rho']=rn(r_['R']/2.**((r_['b']-.5)/12.),2)
			dm_,_,dr_=mtr(bi,58,None,1);kw=dict(peak_pooled_ub2_95=u2,max_dense_geom_ub3=dm_,dense_mertens_by_R=dr_);ok=bool(po and lo and so and ie==0 and er==0 and mr<=SH and u2<=SH and dm_<=SH and av<.9 and .99<=mn and mx<=1.01)
		else:ok=bool(po and lo and so and ie==0 and er==0 and mr<=SH and u3<=SH and av<.9 and .99<=mn and mx<=1.01)
		return mk(ok,er,ex,pk,mu,s2,u3,mr,av,mn,mx,rg_,**kw)
	ms=pe_=rf_=se_=ae_=bx=0;om=-1.;gp=lambda v:next((x>0 for x in v if x),True)
	def bo(b6):
		if not any(b6):return 0
		p=gp(b6);c=b6 if p else P(-x for x in b6);return((1+E((x+104)*(210**i)for i,x in enumerate(c)))<<1)|(0 if p else 1)
	def ed(u):
		ua,ub=P(u[:6]),P(u[6:]);ob=bo(ub)
		if not any(ua):return(ua,ob>>1 if ob>=2 else 0)
		if gp(ua):return(ua,0 if ob<2 else ob)
		o2=ob^1;return(P(-x for x in ua),0 if o2<2 else o2)
	for i,(R,nb)in enumerate(((4,26),(5,18),(6,22),(7,24),(8,27))):
		Bq=sa[i];p,s_,rp=nx(nb,'f'if i%2==0 else'g');Bp,hp=pb(Bq,p,s_,rp);Br=rl(Bp);_,h0,en,e_,pt,Gm,_=df(Br,R,True);se_+=e_;bx+=en;rf=G(O(v)for v in b(Gm,R*R)if any(v));gt=G(O(v)for v in pt);ms+=D(rf-gt);rf_+=D(rf)
		for v in pt:
			uv=[E(v[a]*Br[a][c]for a in A(12))for c in A(12)];ab=[E(uv[a]*Bq[a][c]for a in A(12))for c in A(12)]
			if sp(ab,hp)%p:pe_+=1
			if ed(uv)!=ed([-x for x in uv]):ae_+=1
			om=I(om,sp(uv,uv)/(R*R)-1.)
	rg_,pk,mp,sp_,u3,mr,mn,mx,er,ex,av,lm,bi=es(((35,43,4),(58,52,4),(80,57,4)));er+=se_;ex+=bx;sr=[];sm_=0.;e59=0
	for R,nb,nl in((25,59,4),(35,59,6),(35,46,2),(58,54,2),(80,59,2)):
		vs,xr,mi=[],0,0.
		for ki in A(nl):v,to,_,_,en,e_,_=r1(sa[bi%D(sa)],R,nb,'f'if ki%2==0 else'g');bi+=1;vs.append(v);er+=e_;xr+=en;ex+=en;mi=I(mi,to)
		m=E(vs)/nl;s2=sq(E((x-m)**2 for x in vs)/(nl-1)/nl)if nl>1 else 0.;sm_=I(sm_,m)
		if nb==59 and R<=35:e59+=xr
		if R>=35:lm[(R,nb)]=(m,s2*s2)
		sr.append(dict(R=R,b=nb,n=nl,exact_nodes=xr,max_tot_ir=int(mi),mean=rn(m,2)))
	import boot_dp as BD;c5=BD.ctx(5);H_,N_,e_,V_,f_,g_,P_=16.,47.5,91,13,96,2,74.;h_=(N_-H_)/f_;xe=H_+g_*h_;nA=H_+e_*h_;gt_=[(H_+DESC.BOOT_KM1*h_,rn(DESC.BOOT_TAU15/1320.*P_,2)),(H_+DESC.BOOT_KM*h_,rn(DESC.BOOT_TAU2/1320.*P_,2))];s14=M._primes_upto(1<<14);rb=random.Random(20261211+(seed%997));bc=[]
	for _ in A(800):
		B0=BD.lattice_e(c5,rb.randrange(1,c5['r']))[0]
		if I(abs(x)for x in B0[:6]).bit_length()>=128 or I(abs(x)for x in B0[6:]).bit_length()>=160:continue
		Ng=BD.ng(c5,B0)
		if not Ng or not M.is_ideal_primitive_oh(B0[:6],B0[6:]):continue
		rm,fc=Ng,[]
		for z_ in s14:
			if z_*z_>rm:break
			while rm%z_==0:fc.append(z_);rm//=z_
		of,r_=BD._fs(rm,int(2.**N_))if rm>1 else(True,[])
		if not of:continue
		fc+=r_
		if any(x>2.**N_ for x in fc)or H.prod(x for x in fc if x>2.**xe)>2.**P_ or any(H.prod(x for x in fc if x>2.**a)>2.**b_ for a,b_ in gt_)or E(1 for x in fc if 2.**H_<x<=2.**nA)>V_ or E(1 for x in fc if 2.**nA<x<=2.**N_)>1:continue
		for q in sorted(G(fc),reverse=True):
			if q.bit_length()<22:continue
			for s in Y(q):
				a0,b0=V2.DY(B0[:6],s,q),V2.DY(B0[6:],s,q)
				if a0 and b0:
					rr=a0*pow(b0,-1,q)%q
					if((6*ev(WC,s,q)+2)*rr*rr+1)%q==0:bc.append((q.bit_length(),sqr(q,s,rr)));break
			if D(bc)>=4:break
		if D(bc)>=4:break
	bv,cv,dv=[],[],[]
	for i,(qb,Bq)in enumerate(bc):
		sd='f'if i%2==0 else'g';v,_,_,_,en,e_,_=r1(Bq,58,52,sd,5);bv.append(v);er+=e_;ex+=en;qc,sc,rc=nx(qb,'g',5);v2,_,_,_,e2,e3,_=r1(sqr(qc,sc,rc),58,52,sd,5);cv.append(v2);er+=e3;ex+=e2
	dq=[(rw[k],rw[k+1])for rw in wt['deg8_campaign']['live_d2']for k in(1,4)]
	for i,(cd,cq)in enumerate(dq):fd=ir(cq,'g'if cd==0 else'f',5)[0];v,_,_,_,en,e_,_=r1(sqr(cq,fd[0],fd[1]),58,52,'f'if i%2==0 else'g',5);dv.append(v);er+=e_;ex+=en
	bm=E(bv)/I(1,D(bv));cm=E(cv)/I(1,D(cv));dm=E(dv)/I(1,D(dv));gm_,hm_,mr_=mtr(bi,60,lm,0)
	ok=bool(ms==0 and pe_==0 and ae_==0 and ie==0 and er==0 and om<=.0024 and bx>0 and e59>0 and po and lo and so and mr<=SH and u3<=SH and av<.9 and gm_<=SH and hm_<=SH and sm_<=10. and D(bc)==4 and bm<=SH and dm<=SH and .99<=mn and mx<=1.01)
	return mk(ok,er,ex,pk,mp,sp_,u3,mr,av,mn,mx,rg_,lll_stages=11,lll_delta='7/8',pair_setup_wc_ir=10304370,pair_setup_ok=po,desc_fp_kernels=kd,leaf_ir=LF,leaf_emit9_drain_neg_ir=8.272,small_ball_ref_pts=rf_,small_ball_exact_nodes=bx,exact_nodes_59b=e59,missed_true_hits=ms,pullback_equiv_errs=pe_,antipodal_canon_errs=ae_,small_ball_max_over=rn(om,6),max_mertens_geom_ub3=gm_,max_mertens_hybrid_ub3=hm_,max_sparse_mean=rn(sm_,2),u5_post_sel_boot_bits=[x[0]for x in bc],u5_post_sel_boot_mean=rn(bm,2),u5_post_sel_ctrl_mean=rn(cm,2),u5_post_sel_boot_over_ctrl=rn(bm/I(1e-9,cm),3),u5_post_sel_d2_primes=[x[1]for x in dq],u5_post_sel_d2_mean=rn(dm,2),mertens_band2_by_R=mr_,sparse_regimes=sr)
