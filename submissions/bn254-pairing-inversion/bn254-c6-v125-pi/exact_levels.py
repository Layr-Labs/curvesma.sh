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
SQ_CH=((7,(0,1,1,5,1),'g','9rafp8b0Ogd9x','1rugYhDNwC5AW','3fcWIRrgw9Un7'),(8,(5,11,-1),'g','ndCMQkMEQ81','imK0PVUQtg8','fyUDQpzFUIH'),(14,(0,2,1),'f','4MlUrxK1aoef','PlBKcC0u4WT','4sFO7BKndGxW'))
BT_CH=((45,'g','VGSJOAa2ob','4iLyTDYvrU','RQSn6QqO8z'),(1194,'g','whsWx0gAA45TH','3oddD6G4B6HXG','r27A7pFQdIDCK'))
def verify_desc_fp_kernels(seed=20261210):
	import re,pt_verify as PT,v20_lat_b2 as V2;from collections import Counter as Ct;from pathlib import Path;dr=Path(__file__).resolve().parent;tx=(dr/'kernels_desc.s').read_text();ix=not re.search(r'\b[xw]18\b',tx)and not re.search(r'\b[vqdsb]\d+\b',tx);au=PT.AU(tx,ext=(),sink=0,lazy=(),dl=());sg=Ct(x for x in au.sg if x);ut=E(1 for s_,ln in zip(au.sg,au.txt)if not s_ and ln.strip()!='ret');v3=V2.count_kernel_segments(str(dr/'kernels_v32.s'));e9s,e9l=v3['emit9_step1'],v3['emit9_last'];rj={k:next(i for i,s in enumerate(au.sg)if s==f'd_body_{k}'and au.txt[i].strip().startswith('b.lo'))-au.sg.index(f'd_body_{k}')+1 for k in A(2,12)};fp=[sg['d_k0_body']-(e9s-e9l)+sg['d_k0_back'],sg['d_top_2']+sg['d_body_2']]+[sg[f'd_top_{k}']+sg[f'd_body_{k}']for k in A(3,12)]+[sg['d_top_11']+sg['d_body_11']];fpr=[1+sg['d_k0_skip']+sg['d_k0_back'],sg['d_top_2']+rj[2]]+[sg[f'd_top_{k}']+rj[k]for k in A(3,12)]+[sg['d_top_11']+rj[11]];po=True
	for s_,ln in zip(au.sg,au.txt):
		if not s_:continue
		tk=ln.strip().replace(',',' ').split();op=tk[0];wr=G()
		if op=='ld64b':r0=int(tk[1][1:]);wr=G(A(r0,r0+8))
		elif op=='ldp':wr={int(tk[1][1:]),int(tk[2][1:])}
		elif op not in('str','stp','cmp','tbnz','tbz','br','ret')and not op.startswith('b')and D(tk)>1 and tk[1][0]in'xw'and tk[1][1:].isdigit():wr={int(tk[1][1:])}
		if s_ in('d_k0_body','d_k0_skip','d_k0_back'):
			if wr&{1,12,13,14,15,16,17,22,26,27,28,29,30}:po=False
		elif s_ in('d_top_2','d_body_2'):
			if wr&{1,12,13,14,15,16,17,26,27,28,29,30}:po=False
		elif wr&{16,26,27,28,29}:po=False
	s64=lambda v:v-(1<<64)if v>=1<<63 else v;SP,LT,JT=1<<20,2<<20,3<<20;PT.MEM.reg=[];PT.MEM.pg={};PT.MEM.add(SP,SP+131072);PT.MEM.add(LT,LT+65536);PT.MEM.add(JT,JT+4096);g=random.Random(seed);er=mb2=mk0=msk=mt2=mb4=mb3=rb2=rb3=rb4=rk0=remp=mch=0
	for _ in A(20):
		D2=g.randint(-20,20);Kc=(D2<<32)+g.randint(-5000,5000);N2,X2,r2=100,g.randint(1,1<<28),1<<37;k1b,l12,m1,l02,j0b=g.randint(-100<<32,100<<32),g.randint(-2<<32,2<<32),1<<28,g.randint(-2<<32,2<<32),g.randint(-100<<32,100<<32);NW1,N1,cl_,co_,X1,Sv,Wc,m0=(1<<32)-101,100,20000+(937<<32),3<<32,g.randint(1,1<<28),g.randint(1<<20,1<<26),1<<32,5<<28;NW0,N0=(1<<32)-101,100;dN0=(N0-NW0)&M;a1,b1,a2,b2,as2,bs2,a0,b0=[g.getrandbits(48)for _ in A(8)];l01=g.randint(-2<<32,2<<32);tS=2*Sv
		for i,v in enumerate((N2,X2,r2,k1b,l12,m1,l02,j0b)):PT.MEM.wr(SP+320+8*i,8,v&M)
		for i,v in enumerate((NW1,N1,cl_,co_,X1,Sv,Wc,m0)):PT.MEM.wr(SP+384+8*i,8,v&M)
		for i,v in enumerate((a1,b1,a2,b2,as2,bs2,NW0,dN0)):PT.MEM.wr(SP+448+8*i,8,v&M)
		g2=I(0,abs(Kc-(D2<<32))-N2)>>13;r1=r2-(g2*g2*X2>>64);q1=r1*m1>>64;e1=3<<32;PT.MEM.wr(LT+8*q1,8,e1);k1=s64((k1b-l12*D2)&M);j0_=s64((j0b-l02*D2)&M);H1=(k1+NW1-e1)>>32;O1=(k1+N1+e1)>>32;c1=O1-H1;pd=((c1*cl_+co_)&M)>>32;R1=abs(k1-(H1<<32))>>13;Ue=r1+pd-(R1*R1*X1>>64);fe=((Wc-2*(k1-(H1<<32)))*Sv)>>32;j0e=s64((j0_-l01*H1)&M);ae=(a2+D2*as2+H1*a1)&M;be=(b2+D2*bs2+H1*b1)&M;q0=Ue*m0>>64;e0=2<<32;PT.MEM.wr(LT+8*q0,8,e0);H2=(j0e+NW0-e0)>>32;O2=(j0e+N0+e0)>>32;c0=O2-H2;PT.MEM.wr(JT+8*c0,8,PT.CODEB+4*au.lab['.Ld_done'])
		for i in A(D(PT.R)):PT.R[i]=0
		PT.R[2],PT.R[12],PT.R[13],PT.R[14],PT.R[15],PT.R[16],PT.R[17],PT.R[22],PT.R[26],PT.R[27],PT.R[28],PT.R[29],PT.R[30],PT.R[32]=Kc&M,SP+384,b1,SP+448,JT,LT,SP+320,D2&M,a0,b0,tS&M,l01&M,m0&M,SP
		au.clear();s_=au.run('.Lde_2',stops=('.Ldk0_top','.Ldt_2'));mb2=I(mb2,E(au.hits));er+=(s_!='.Ldk0_top')+(s64(PT.R[19])!=Ue)+(s64(PT.R[20])!=fe)+(s64(PT.R[21])!=j0e+NW0)+(s64(PT.R[22])!=D2)+(PT.R[11]!=dN0)+(PT.R[23]!=c1)+(PT.R[24]!=ae)+(PT.R[25]!=be)+(PT.R[4]!=a1)+(PT.R[13]!=b1)
		au.clear();s2=au.run('.Ldk0_top',stops=('.Ld_done','.Ldk0_skip'));mk0=I(mk0,E(au.hits));er+=(s2!='.Ld_done')+(PT.R[0]!=c0)+(PT.R[2]!=((ae+H2*a0)&M))+(PT.R[5]!=((be+H2*b0)&M))+(s64(PT.R[19])!=Ue-fe)+(s64(PT.R[20])!=fe+tS)+(PT.R[23]!=c1-1)+(s64(PT.R[22])!=D2)
		PT.MEM.wr(LT+8*q0,8,0);PT.R[11],PT.R[19],PT.R[20],PT.R[21],PT.R[23]=dN0,Ue&M,fe&M,((1<<31)+NW0)&M,2;au.clear();se_=au.run('.Ldk0_top',stops=('.Ldk0_back','.Ldt_2'));remp=I(remp,E(au.hits)+1);er+=(se_!='.Ldk0_back')+(PT.R[23]!=1)
		PT.R[19],PT.R[23]=(-1)&M,2;au.clear();s4=au.run('.Ldk0_top',stops=('.Ldk0_back','.Ldt_2'));rk0=I(rk0,E(au.hits)+1);er+=(s4!='.Ldk0_back')+(PT.R[23]!=1);PT.R[23]=0;au.clear();s5=au.run('.Ldk0_skip',stops=('.Ldk0_top','.Ldt_2'));msk=I(msk,E(au.hits));er+=s5!='.Ldt_2';PT.MEM.wr(SP+320+16,8,0);PT.R[22],PT.R[2]=D2&M,((D2+10000)<<32)&M;au.clear();sr2=au.run('.Lde_2',stops=('.Ldk0_top','.Ldt_2'));rb2=I(rb2,E(au.hits));er+=sr2!='.Ldt_2';PT.MEM.wr(SP+304,8,(D2+1)&M);PT.MEM.wr(SP+312,8,Kc&M);PT.R[22]=D2&M;au.clear();s6=au.run('.Ldt_2',stops=('.Lde_2','.Ldt_3'));mt2=I(mt2,E(au.hits));er+=(s6!='.Lde_2')+(s64(PT.R[22])!=D2+1);PT.R[22]=(D2+1)&M;au.clear();er+=au.run('.Ldt_2',stops=('.Lde_2','.Ldt_3'))!='.Ldt_3'
	for _ in A(16):
		At=[g.randint(-40,40)for _ in A(12)];A4=At[4];Bc=(A4<<32)+g.randint(-1000,1000);Bd,Be,Bf=100,g.randint(1,1<<24),1<<37;Bg,Bh=g.randint(-200<<32,200<<32),g.randint(-4<<32,4<<32);Bi,Bj,Bk=1<<28,100,(1<<32)-101;Bl,Bm,Bn,Bo=g.getrandbits(48),g.getrandbits(48),g.getrandbits(44),g.getrandbits(44);Bp,Bq,Br=[[g.randint(-(1<<35),1<<35)for _ in A(8)]for _ in A(3)];PT.MEM.wr(SP,8,0)
		for t_ in A(5,12):PT.MEM.wr(SP+64+8*(t_-4),8,At[t_]&M)
		s,c=SP+832,SP+512
		for t_,u in enumerate((Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk)):PT.MEM.wr(s+8*t_,8,u&M)
		PT.MEM.wr(s+80,8,Bl&M);PT.MEM.wr(s+88,8,Bm&M);PT.MEM.wr(s+128,8,Bn&M);PT.MEM.wr(s+136,8,Bo&M)
		for t_,u in enumerate(Bp):PT.MEM.wr(s+192+8*t_,8,u&M)
		Bv,Bw,Bx,By,Bz=100,g.randint(1,1<<24),g.randint(-(1<<35),1<<35),g.randint(-(1<<35),1<<35),g.randint(-(1<<35),1<<35);PT.MEM.wr(c,8,Bv);PT.MEM.wr(c+8,8,Bw);PT.MEM.wr(c+32,8,Bx&M);PT.MEM.wr(c+56,8,By&M);PT.MEM.wr(c+64,8,Bz&M);PT.MEM.wr(c+72,8,2<<28);PT.MEM.wr(c+112,8,Bj&M);PT.MEM.wr(c+120,8,Bk&M);PT.MEM.wr(c+128,8,Bn&M);PT.MEM.wr(c+136,8,Bo&M)
		for t_,u in enumerate(Bq):PT.MEM.wr(c+192+8*t_,8,u&M)
		for t_,u in enumerate(Br):PT.MEM.wr(c+256+8*t_,8,u&M)
		N2,X2,l12,m1,l02=100,g.randint(1,1<<24),g.randint(-2<<32,2<<32),3<<28,g.randint(-2<<32,2<<32);NW1,N1,cl_,co_,X1,Sv,Wc,m0=(1<<32)-101,100,20000+(937<<32),3<<32,g.randint(1,1<<24),g.randint(1<<20,1<<24),1<<32,5<<28;NW0,N0=(1<<32)-101,100;dN0=(N0-NW0)&M;a1,b1,as2,bs2,a0,b0=[g.getrandbits(44)for _ in A(6)];l01=g.randint(-2<<32,2<<32);tS=2*Sv
		PT.MEM.wr(SP+32,8,b1&M);PT.MEM.wr(SP+40,8,m0&M);PT.MEM.wr(SP+48,8,JT&M)
		for i,v in enumerate((N2,X2,0,0,l12,m1,l02,0)):PT.MEM.wr(SP+320+8*i,8,v&M)
		for i,v in enumerate((NW1,N1,cl_,co_,X1,Sv,Wc,m0)):PT.MEM.wr(SP+384+8*i,8,v&M)
		for i,v in enumerate((a1,b1,0,0,as2,bs2,NW0,dN0)):PT.MEM.wr(SP+448+8*i,8,v&M)
		B_=I(0,abs(Bc-(A4<<32))-Bd)>>13;Au=Bf-(B_*B_*Be>>64);Av=2<<32;PT.MEM.wr(LT+8*(Au*Bi>>64),8,Av);Ax=(Bg-Bh*A4)&M;Ay=s64(Ax);A5=(Ay+Bk-Av)>>32;C1,C2,C3=[-E(B[a]*At[4+a]for a in A(8))&M for B in(Bp,Bq,Br)];C4=I(0,abs(Ay-(A5<<32))-Bv)>>13;Cl=Au-(C4*C4*Bw>>64);PT.MEM.wr(LT+8*(Cl*(2<<28)>>64),8,Av);K2=s64((C1-Bx*A5)&M);D2=(K2+Bk-Av)>>32;k1b=s64((C2-By*A5)&M);j0b=s64((C3-Bz*A5)&M);a2=(Bl+A4*Bn+A5*Bn)&M;b2=(Bm+A4*Bo+A5*Bo)&M;g2=I(0,abs(K2-(D2<<32))-N2)>>13;r1=Cl-(g2*g2*X2>>64);PT.MEM.wr(LT+8*(r1*m1>>64),8,3<<32);k1=s64((k1b-l12*D2)&M);j0_=s64((j0b-l02*D2)&M);H1=(k1+NW1-(3<<32))>>32;O1=(k1+N1+(3<<32))>>32;c1=O1-H1;pd=((c1*cl_+co_)&M)>>32;R1=abs(k1-(H1<<32))>>13;Ue=r1+pd-(R1*R1*X1>>64);fe=((Wc-2*(k1-(H1<<32)))*Sv)>>32;j0e=s64((j0_-l01*H1)&M);ae=(a2+D2*as2+H1*a1)&M;be=(b2+D2*bs2+H1*b1)&M;PT.MEM.wr(LT+8*(Ue*m0>>64),8,2<<32);H2=(j0e+NW0-(2<<32))>>32;O2=(j0e+N0+(2<<32))>>32;c0=O2-H2;PT.MEM.wr(JT+8*c0,8,PT.CODEB+4*au.lab['.Ld_done'])
		for i in A(31):PT.R[i]=0xdeadbeef00000000|i
		PT.R[31]=0
		PT.R[0],PT.R[2],PT.R[16],PT.R[26],PT.R[27],PT.R[28],PT.R[29],PT.R[30],PT.R[32]=A4&M,Bc&M,LT,a0,b0,tS&M,l01&M,s,SP
		au.clear();sch=au.run('.Lde_4',stops=('.Ld_done','.Ldt_4','.Ldt_3','.Ldt_2','.Ldk0_skip'));mch=I(mch,E(au.hits));er+=(sch!='.Ld_done')+(PT.R[0]!=c0)+(PT.R[1]!=8)+(PT.R[2]!=((ae+H2*a0)&M))+(PT.R[5]!=((be+H2*b0)&M))+(PT.R[12]!=SP+384)+(PT.R[13]!=b1)+(PT.R[14]!=SP+448)+(PT.R[15]!=JT)+(PT.R[17]!=SP+320)+(PT.R[30]!=m0)+(s64(PT.R[19])!=Ue-fe)+(s64(PT.R[20])!=fe+tS)+(s64(PT.R[22])!=D2)+(PT.R[23]!=c1-1)
		PT.R[0],PT.R[2],PT.R[16],PT.R[30],PT.R[32]=A4&M,Bc&M,LT,s,SP;au.clear();s4=au.run('.Lde_4',stops=('.Lde_3','.Ldt_4'));mb4=I(mb4,E(au.hits));er+=(s4!='.Lde_3')+(s64(PT.R[0])!=A5);au.clear();s3=au.run('.Lde_3',stops=('.Lde_2','.Ldt_3'));mb3=I(mb3,E(au.hits));er+=(s3!='.Lde_2')+(PT.R[13]!=b1)+(PT.R[15]!=JT)+(PT.R[30]!=m0)
		PT.MEM.wr(s+16,8,0);PT.R[0],PT.R[2],PT.R[30]=A4&M,((A4+10000)<<32)&M,s;au.clear();sr4=au.run('.Lde_4',stops=('.Lde_3','.Ldt_4'));rb4=I(rb4,E(au.hits));er+=sr4!='.Ldt_4';PT.MEM.wr(c+16,8,0);PT.R[0],PT.R[2],PT.R[30]=A5&M,((A5+10000)<<32)&M,c;au.clear();sr3=au.run('.Lde_3',stops=('.Lde_2','.Ldt_3'));rb3=I(rb3,E(au.hits));er+=sr3!='.Ldt_3'
	return dict(ok=bool(ix and po and ut==0 and er==0 and e9s==6 and e9l==4 and mb2<=sg['d_body_2']and mk0<=sg['d_k0_body']and msk<=sg['d_k0_skip']+sg['d_k0_back']and mt2<=sg['d_top_2']and mb4<=sg['d_body_4']and mb3<=sg['d_body_3']and rb2<=rj[2]and rb3<=rj[3]and rb4<=rj[4]and rk0<=fpr[0]and remp<=fp[0]and mch<=sg['d_body_4']+sg['d_body_3']+sg['d_body_2']+sg['d_k0_body']and fp==[19,47,51,74,53,51,49,47,45,43,41,41]and fpr==[8,14,20,19,19,19,19,19,19,19,19,19]),no_x18_no_simd=ix,untagged_non_ret=ut,pinned_regs_ok=po,errs=er,df_fp_cl=fp,df_fpr_cl=fpr,d_body_ir=[mb4,mb3,mb2,mt2,mk0,msk],d_rej_ir=[rb4,rb3,rb2,rk0,remp],chain_4to0_ir=mch)
def verify_descent_b2_fp_dfs(M,DESC,seed=20261210,which='core'):
	t0=time.time();import v20_lat_b2 as V2,fd_bounds as FD;rn,sp,sq,lg,cl,ev,sm,Y=round,H.sumprod,H.sqrt,H.log,H.ceil,V2._eval_poly,V2._sqrt_mod,V2.Y;g=random.Random(seed);dat=M.load_data();wt=M.load_witnesses();ce={int(a):v for a,v in dat['descent']['cells'].items()};G6=M.build_exact_int_geom(dat['t4_geom'])[0];I6=[[int(i==x)for x in A(6)]for i in A(6)];kd=verify_desc_fp_kernels(seed);FP,FPr,AE,SH=kd['df_fp_cl'],kd['df_fpr_cl'],V2.AE,DESC.SIEVE_HIT;A4=((9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8));DF,LF,M6=1.3e7,8.3,(1<<64)-1;VD=[H.pi**(d/2.)/H.gamma(d/2.+1.)for d in A(13)];rl=lambda B:DESC.bareiss_lll_12d(B,I6,1,1,False,9,32,A4[1:])
	def hv(q,s,r):
		i3=pow(3,-1,q);u=[1]
		for _ in A(5):u.append(u[-1]*s%q)
		z=[E(M.ZK_NUM[b][a]*u[a]for a in A(6))*i3%q for b in A(6)];return z+[(-r*a)%q for a in z]
	def sqr(q,s,r):
		h_=hv(q,s,r);i0=pow(h_[0],-1,q);hq=q>>1;Bm=[[q if x==0 else 0 for x in A(12)]]+[[((-h_[i]*i0%q)-(q if(-h_[i]*i0%q)>hq else 0))if x==0 else int(x==i)for x in A(12)]for i in A(1,12)]
		return DESC.bareiss_lll_12d(Bm,G6,1,1,False,11,40,((9,10),))
	sraw,sf,sg,sb=[],[],[],[]
	for sd,qs,ss,rs in wt['special_q']:
		qi=M.b62d(qs)
		if qi.bit_length()>175:continue
		Bq=sqr(qi,M.b62d(ss),M.b62d(rs));sraw.append((sd,qi,M.b62d(ss),M.b62d(rs),Bq));sb.append(qi.bit_length());(sf if sd=='f'else sg).append(Bq)
	ie=0;WC,FC=M.W_COEFFS,M.F_REC_COEFFS
	def _chk_rt(q,s,r,sd,uv=M.U_BN254):
		if ev(M.H_COEFFS,s,q):return False
		if sd=='g':return(((uv+1)*ev(WC,s,q)+2)*r*r+1)%q==0
		return E(ev(FC[d],s,q)*pow(r,d,q)for d in(0,2,4,6,8))%q==0
	rce=0;sc_b=[]
	for pi_,cb,csd,qs,ss,rs in SQ_CH:
		_,qp,sp_,rp_,Bp_=sraw[pi_];qc,sc_,rc=M.b62d(qs),M.b62d(ss),M.b62d(rs)
		v=[Bp_[cb[0]][k]+cb[2]*Bp_[cb[1]][k]for k in A(12)]if D(cb)==3 else[Bp_[cb[0]][k]+cb[2]*Bp_[cb[1]][k]+cb[4]*Bp_[cb[3]][k]for k in A(12)]
		if not(M._isp(qc)and 59<=qc.bit_length()<qp.bit_length()<=175 and M.is_ideal_primitive_oh(v[:6],v[6:])and _chk_rt(qc,sc_,rc,csd)and sp(hv(qp,sp_,rp_),v)%qp==0 and sp(hv(qc,sc_,rc),v)%qc==0):rce+=1
		sc_b.append((qc.bit_length(),csd,sqr(qc,sc_,rc)))
	import boot_dp as BD;bte=0;bt_b=[];c_p=BD.ctx(M.U_BN254)
	for bj,csd,qs,ss,rs in BT_CH:
		v=BD.lattice_e(c_p,random.Random(20261123+bj).randrange(1,c_p['r']))[0];qc,sc_,rc=M.b62d(qs),M.b62d(ss),M.b62d(rs)
		if not(M._isp(qc)and 59<=qc.bit_length()<=175 and M.is_ideal_primitive_oh(v[:6],v[6:])and _chk_rt(qc,sc_,rc,csd)and sp(hv(qc,sc_,rc),v)%qc==0):bte+=1
		bt_b.append((qc.bit_length(),csd,sqr(qc,sc_,rc)))
	sa=[sf[0],sc_b[0][2],bt_b[0][2],sg[0],sc_b[1][2],bt_b[1][2],sc_b[2][2]]+[x for pr in zip(sf[1:],sg[1:])for x in pr]
	def _rt(pl,p):
		xp=M._ppowmod([0,1],p,pl,p)
		if D(xp)<2:xp+=[0]*(2-D(xp))
		xp[1]=(xp[1]-1)%p;gp=M._pgcd(xp,pl,p);return M._roots_mod(gp,p)if D(gp)>1 else[]
	def ir(p,sd,uv=M.U_BN254):
		cs=[];wc={}
		for s in Y(p):
			w=ev(WC,s,p)
			if w not in wc:
				if sd=='g':
					S=-((uv+1)*w+2)%p
					r0=sm(pow(S,-1,p),p)if S else 0
					wc[w]=(r0,)if r0>0 else()
				else:
					wc[w]=P(r0 for tv in _rt([ev(FC[d],s,p)for d in(0,2,4,6,8)],p)for r0 in(sm(tv,p),)if r0>0)
			for r0 in wc[w]:cs+=((s,r0),(s,p-r0))
		return cs
	def nx_ht(nb,sd,Gh,hi_cap=None,uv=M.U_BN254,N1=None):
		nonlocal ie;lo=1<<(nb-1);hi=hi_cap if hi_cap is not None else 1<<nb;Mo=((hi-lo)+1)//2;ht_=[];nt=0;T_=I(Gh,N1 or Gh)
		while D(ht_)<T_:
			nt+=1;p=g.randrange(lo,hi)|1
			if p>=hi or not M._isp(p):continue
			cs=ir(p,sd,uv)
			if cs:
				s,rv=g.choice(cs)
				if not _chk_rt(p,s,rv,sd,uv):ie+=1
				ht_.append((p,D(cs),s,rv))
		return Mo,nt,T_,ht_[:Gh]
	def nx(nb,sd,uv=M.U_BN254):_,_,_,h_=nx_ht(nb,sd,1,None,uv);return h_[0][0],h_[0][2],h_[0][3],h_[0][1]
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
	def gv_raw(Bd,R,p):Nd=[.5*VD[d]*(R**d)*sq(Bd[12-d])/p for d in A(13)];return LF*(ce[R]/p)+FP[11]+E(FP[c]*(Nd[11-c]+2.*Nd[10-c])for c in A(10))+FP[10]*(Nd[1]+2.)
	AEs_g=[AE[(64-b_)<<11:(65-b_)<<11]for b_ in A(65)];AF_g=[AEs_g[0][0]]
	for _b in A(1,17):
		_rw=AEs_g[_b]
		if _b<11:AF_g.extend(_rw[_q<<(11-_b)]for _q in A(1<<(_b-1),1<<_b))
		else:AF_g.extend(_rw[_q>>(_b-11)]for _q in A(1<<(_b-1),1<<_b))
	def df(Br,R,co=False):
		Gm=[[sp(Br[i],Br[x])for x in A(12)]for i in A(12)];T=R*R;Bd,Vm=K(Gm);lt=[[(Vm[a][c]<<32)//Bd[c+1]for a in A(c+1,12)]for c in A(12)];ltf=[[0]*(c+1)+lt[c]for c in A(12)];l01,l02,l03,l0h,l0h3=lt[0][0],lt[0][1],lt[0][2],lt[0][2:],lt[0][3:];l12,l13,l1h,l1h3=lt[1][0],lt[1][1],lt[1][1:],lt[1][2:];l23,l2h3=lt[2][0],lt[2][1:];l0f3=[0]*4+l0h3;l1f3=[0]*4+l1h3;l2f3=[0]*4+l2h3;Xm=[min(M6,(Bd[a+1]<<64)//(Bd[a]*T))for a in A(12)];mm=[((Bd[a]*T<<38)+Bd[a+1]-1)//Bd[a+1]for a in A(12)];Ib=[0]*12
		for d in A(11,-1,-1):Ib[d]=H.isqrt((Bd[d]*T+Bd[d+1]-1)//Bd[d+1])+1+E((Ib[a]+1)//2 for a in A(d+1,12))
		nn=[E(Ib[a]for a in A(c+1,12))+1 for c in A(12)];Sv=(Bd[2]<<38)//(Bd[1]*T);tS=2*Sv;oo=[Bd[a+1]>=T*Bd[a]for a in A(12)];m0,m1,m2,N0,N1,N2,N3,X1,X2,X3,o0,o1,o2,o3=mm[0],mm[1],mm[2],nn[0],nn[1],nn[2],nn[3],Xm[1],Xm[2],Xm[3],oo[0],oo[1],oo[2],oo[3];NW,NW1,NW2=W-1-N0,W-1-N1,W-1-N2;Fv,BY,Cb=[0]*12,[0]*12,[0]*12;ex=ht=er=ck=0;pt=[];u4=1<<40;u4m=u4-1;bl_=int.bit_length;AEs=AEs_g;AF=AF_g;nf3=not(o3 or o2 or o1 or o0 or co)
		def _f3(rm,az,Kc,H0,O0):
			nonlocal er,ck;Kc2b=-sp(l2f3,Fv)-l23*H0;k13=-sp(l1f3,Fv)-l13*H0;j03=-sp(l0f3,Fv)-l03*H0;by2=cb2=by1=cb1=by0=cb0=hl=0;_r=A;_A=AEs;_F=AF
			for D3 in _r(H0,O0+1):
				g3=(D3<<32)-Kc;g3=-g3 if g3<0 else g3;R3=(g3-N3 if g3>N3 else 0)>>13;i3=R3*R3*X3>>64
				if i3>rm:cb2+=1;Kc2b-=l23;k13-=l13;j03-=l03;continue
				r2=rm-i3;by2+=1;q2=(r2*m2>>64)+1
				if q2<1 or q2>=u4:er+=1;Kc2b-=l23;k13-=l13;j03-=l03;continue
				a2=q2-1;e2=_F[a2]if a2<65536 else _A[bl_(a2)][a2>>(bl_(a2)-11)];az2=az and D3==0;H2=0 if az2 else(Kc2b+NW2-e2)>>32;O2=(Kc2b+N2+e2)>>32
				if H2<=O2:
					k1b=k13-l12*H2;j0b=j03-l02*H2
					for Dv in _r(H2,O2+1):
						gd=(Dv<<32)-Kc2b;gd=-gd if gd<0 else gd;Rd=(gd-N2 if gd>N2 else 0)>>13;id_=Rd*Rd*X2>>64
						if id_>r2:cb1+=1;k1b-=l12;j0b-=l02;continue
						r1=r2-id_;by1+=1;q1=(r1*m1>>64)+1
						if q1<1 or q1>=u4:er+=1;k1b-=l12;j0b-=l02;continue
						a1=q1-1;e1=_F[a1]if a1<65536 else _A[bl_(a1)][a1>>(bl_(a1)-11)];az1=az2 and Dv==0;H1=0 if az1 else(k1b+NW1-e1)>>32;O1=(k1b+N1+e1)>>32
						if H1<=O1:
							Ml=O1-H1+1
							if Ml>937:er+=1
							Rf=(H1<<32)-k1b;Rf=-Rf if Rf<0 else Rf;U_=r1+(2*Ml*N1*Sv>>32)+2+937*(O1-H1)+1-((Rf>>13)*(Rf>>13)*X1>>64);fc=((2*H1+1)*W-2*k1b)*Sv>>32;j0=j0b-l01*H1
							if not az1:
								jp=j0+N0;jm=j0+NW
								for ki_ in _r(Ml):
									if U_>=0:
										by0+=1;q0=U_*m0>>64
										if q0<65536:e0=_F[q0]
										elif q0>=u4m:er+=1;U_-=fc;fc+=tS;jp-=l01;jm-=l01;continue
										else:b0=bl_(q0);e0=_A[b0][q0>>(b0-11)]
										dh=((jp+e0)>>32)-((jm-e0)>>32)+1
										if dh>0:
											hl+=dh
											if dh>128:ck+=(dh-1)>>7
									else:
										if fc>=0:cb0+=Ml-ki_;break
										cb0+=1
									U_-=fc;fc+=tS;jp-=l01;jm-=l01
							else:
								for ki_ in _r(Ml):
									if U_>=0:
										by0+=1;q0=U_*m0>>64
										if q0<65536:e0=_F[q0]
										elif q0>=u4m:er+=1;U_-=fc;fc+=tS;j0-=l01;continue
										else:b0=bl_(q0);e0=_A[b0][q0>>(b0-11)]
										dh=((j0+N0+e0)>>32)-(1 if H1+ki_==0 else(j0+NW-e0)>>32)+1
										if dh>0:
											hl+=dh
											if dh>128:ck+=(dh-1)>>7
									else:
										if fc>=0:cb0+=Ml-ki_;break
										cb0+=1
									U_-=fc;fc+=tS;j0-=l01
						k1b-=l12;j0b-=l02
				Kc2b-=l23;k13-=l13;j03-=l03
			BY[2]+=by2;Cb[2]+=cb2;BY[1]+=by1;Cb[1]+=cb1;BY[0]+=by0;Cb[0]+=cb0;return hl
		def J(lv,rm,az):
			nonlocal ex,ht,er,ck;BY[lv]+=1;Kc=-sp(ltf[lv],Fv)if lv<11 else 0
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
			al=qr-1
			if al<65536:e_=AF[al]
			else:b_=bl_(al);e_=AEs[b_][al>>(b_-11)]
			Nk=nn[lv];H0=int(lv==0)if az else(Kc-Nk-e_+W-1)>>32;O0=(Kc+Nk+e_)>>32
			if H0>O0:return
			if lv==3 and nf3:ht+=_f3(rm,az,Kc,H0,O0)
			elif lv==0:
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
								e0=AF[q0]if q0<65536 else AEs[bl_(q0)][q0>>(bl_(q0)-11)];H1=1 if az and Dv==0 else(j0+NW-e0)>>32;O1=(j0+N0+e0)>>32
								if H1<=O1:
									dh=O1-H1+1;ht+=dh
									if dh>128:ck+=(dh-1)>>7
									if co:
										Fv[1]=Dv
										for D0 in A(H1,O1+1):Fv[0]=D0;pt.append(P(Fv))
					else:Cb[0]+=1
					U_-=fc;fc+=tS;j0-=l01
			elif lv==2 and not o1 and not o0 and not co:
				f3=Fv[3:];k1b=-sp(l1h,f3)-l12*H0;j0b=-sp(l0h,f3)-l02*H0;by1=cb1=by0=cb0=hl=0;_r=A;_A=AEs;_F=AF
				for Dv in _r(H0,O0+1):
					gd=(Dv<<32)-Kc
					if gd<0:gd=-gd
					Rd=(gd-Nk if gd>Nk else 0)>>13;id_=Rd*Rd*X2>>64
					if id_<=rm:
						r1=rm-id_;by1+=1;q1=(r1*m1>>64)+1
						if q1<1 or q1>=u4:er+=1
						else:
							a1=q1-1;e1=_F[a1]if a1<65536 else _A[bl_(a1)][a1>>(bl_(a1)-11)];az1=az and Dv==0;H1=0 if az1 else(k1b+NW1-e1)>>32;O1=(k1b+N1+e1)>>32
							if H1<=O1:
								Ml=O1-H1+1
								if Ml>937:er+=1
								Rf=(H1<<32)-k1b
								if Rf<0:Rf=-Rf
								U_=r1+(2*Ml*N1*Sv>>32)+2+937*(O1-H1)+1-((Rf>>13)*(Rf>>13)*X1>>64);fc=((2*H1+1)*W-2*k1b)*Sv>>32;j0=j0b-l01*H1
								for ki_ in _r(Ml):
									if U_>=0:
										by0+=1;q0=U_*m0>>64
										if q0<65536:e0=_F[q0]
										elif q0>=u4m:er+=1;U_-=fc;fc+=tS;j0-=l01;continue
										else:b0=bl_(q0);e0=_A[b0][q0>>(b0-11)]
										dh=((j0+N0+e0)>>32)-(1 if az1 and H1+ki_==0 else(j0+NW-e0)>>32)+1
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
	def r1p(Bq,R,p,s_,rp,mp):Br=rl(pb(Bq,p,s_,rp)[0]);to,h0,en,e_,_,_,Bd=df(Br,R);e0=ce[R]/p;return I(0.,to-DF)/e0,to,h0,e0,en,e_,to/gv_raw(Bd,R,p),mp
	def r1(Bq,R,nb,sd,uv=M.U_BN254):p,s_,rp,mp=nx(nb,sd,uv);return r1p(Bq,R,p,s_,rp,mp)
	def _ht_ratio(st_):
		nt=E(Mo*hh*(E(nm)/D(nm))for Mo,hh,_,nm,_ in st_);dt=E(Mo*hh*(E(dn)/D(dn))for Mo,hh,_,_,dn in st_);ch=nt/dt;vl=0.
		for Mo,hh,vh,nm,dn in st_:
			G_=D(nm);zs=[a-ch*b for a,b in zip(nm,dn)];zb=E(zs)/G_;sz2=E((z-zb)**2 for z in zs)/(G_-1)if G_>1 else 0.;vl+=(Mo*Mo)*(hh*hh*(sz2/G_)+zb*zb*vh+vh*(sz2/G_))
		se=sq(vl)/dt;return ch,se,cl((ch+3.*se)*100.)/100.
	def es(st,bi=0,pool=None):
		pl=sa if pool is None else pool;rg_,pk,wn,wd,mn,mx,er,ex,av,lm,mm_,mw_=[],[],[],[],9.,0.,0,0,0.,{},0.,0.
		for R,nb,nl in st:
			vs,ao,hs,eh,swn,swd=[],[],0.,0.,[],[]
			for sd in('f','g'):
				Gh=I(1,nl//2);Mo,nt,T_,hts=nx_ht(nb,sd,Gh,None,M.U_BN254,(10 if sd=='g'else 4)if Gh>=2 else Gh);hh=(T_-1.)/(nt-1.)if T_>1 else 1./nt;vh=hh*(1.-hh)/I(1,nt-2)if T_>1 else hh*hh;nm_,dn_=[],[]
				for p,mp,s_,rp in hts:
					v,to,h0,e0,en,e_,a_,_=r1p(pl[bi%D(pl)],R,p,s_,rp,mp);bi+=1;vs.append(v);pk.append(v);hs+=h0;eh+=e0;er+=e_;ex+=en;ao.append(a_);av=I(av,a_);nm_.append(mp*I(0.,to-DF));dn_.append(mp*e0);swn.append(mp*I(0.,to-DF));swd.append(mp*e0);wn.append(mp*v);wd.append(mp)
				if Gh>=2:lm[(R,nb,sd)]=(Mo,hh,vh,nm_,dn_)
			m=E(vs)/D(vs);mm_=I(mm_,m);mw=E(swn)/E(swd)
			if D(vs)>=4:mw_=I(mw_,mw);s2=sq(E((x-m)**2 for x in vs)/(D(vs)-1)/D(vs))if D(vs)>1 else 0.;hd=hs/eh;mn=min(mn,hd);mx=I(mx,hd);rg_.append(dict(R=R,b=nb,n=D(vs),h_over_eh=rn(hd,4),mean=rn(m,2),mp_mean=rn(mw,2),se=rn(s2,2),ub2_95=cl((m+2.*s2)*100.)/100.,ub3=cl((m+3.*s2)*100.)/100.,max=rn(I(vs),2),act_over_vol_max=rn(I(ao),3)))
		mu=E(pk)/D(pk);s2=sq(E((x-mu)**2 for x in pk)/(D(pk)-1)/D(pk));pw=E(wn)/E(wd);zs=[a-pw*b for a,b in zip(wn,wd)];n_=D(zs);sw=sq(E(z*z for z in zs)/(n_*(n_-1)))/(E(wd)/n_);return rg_,pk,mu,s2,cl((mu+3.*s2)*100.)/100.,mm_,mw_,pw,sw,mn,mx,er,ex,av,lm,bi
	po=10304370+DF<=DESC.PAIR_SETUP;lo=8.272<=LF;so=D(sf)+D(sg)==20 and I(sb)<=175 and rce==0 and D(sc_b)==3 and bte==0 and D(bt_b)==2 and kd['ok'];mk=lambda ok,er,ex,pk,mu,s2,u3,mr,mw,pw,sw,av,mn,mx,rg_,**kw:dict(ok=ok,which=which,seed=seed,sieve_hit_budget=SH,dfs_fixed_ir=int(DF),pair_setup_budget=int(DESC.PAIR_SETUP),sq_count=D(sf)+D(sg),sq_max_bits=I(sb),reached_sq_children_254b=D(sc_b),reached_sq_child_errs=rce,reached_sq_child_bits=[x[0]for x in sc_b],boot_b0_children_254b=D(bt_b),boot_b0_child_errs=bte,boot_b0_child_bits=[x[0]for x in bt_b],ht_base_pool_count=D(sa),ideal_root_errs=ie,u40_or_m_errs=er,exact_nodes_total=ex,peak_lattices=D(pk),peak_pooled_mean=rn(mu,2),peak_pooled_se=rn(s2,2),peak_pooled_ub3=u3,peak_mp_ratio=rn(pw,2),peak_mp_se=rn(sw,2),max_regime_mean=rn(mr,2),max_regime_mp_mean=rn(mw,2),max_act_over_vol=rn(av,3),hit_density_min_max=[rn(mn,4),rn(mx,4)],regimes=rg_,seconds=rn(time.time()-t0,3),**kw)
	def mtr(bi,hi_,lm=None,dn=0,pool=None):
		pl=sa if pool is None else pool;rjs=((35,59),(45,59),(58,59),(68,59),(80,59),(95,59),(104,59))if dn else((35,59),(45,59),(58,59),(68,59),(80,59),(95,59),(104,59),(68,54));p1m={(R,Jb):FD.desc_b1_6d6d_cost(R,54.4 if Jb==54 else 59.,ce[R],SH,DESC.SCAN,DESC.ZERO,DESC.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,DESC.DA)[1]for R,Jb in rjs};lo_=min(p1m.values())+1;bp={}
		for nb in A(lo_,hi_):
			Gh=2 if dn else 4 if 51<=nb<=54 else 2
			for sd in('f','g'):
				Mo,nt,T_,hts=nx_ht(nb,sd,Gh,None,M.U_BN254,10 if sd=='g'else I(Gh,4));hh=(T_-1.)/(nt-1.);vh=hh*(1.-hh)/I(1,nt-2);rw=[]
				for p,mp,s_,rp in hts:Bq=pl[bi%D(pl)];bi+=1;Br=rl(pb(Bq,p,s_,rp)[0]);Bd,_=K([[sp(Br[i],Br[x])for x in A(12)]for i in A(12)]);rw.append((p,mp,Bd))
				bp[(nb,sd)]=(Mo,hh,vh,rw)
		if not dn:
			h5=int(2.**54.4)
			for sd in('f','g'):
				Mo,nt,T_,hts=nx_ht(55,sd,4,h5,M.U_BN254,10 if sd=='g'else 4);hh=(T_-1.)/(nt-1.);vh=hh*(1.-hh)/I(1,nt-2);rw=[]
				for p,mp,s_,rp in hts:Bq=pl[bi%D(pl)];bi+=1;Br=rl(pb(Bq,p,s_,rp)[0]);Bd,_=K([[sp(Br[i],Br[x])for x in A(12)]for i in A(12)]);rw.append((p,mp,Bd))
				bp[('54.4',sd)]=(Mo,hh,vh,rw)
		rs=[];gm_=hm_=0.
		for R,Jb in rjs:
			p1=p1m[(R,Jb)];bh=I(nb for nb in A(p1+1,hi_)if R/2.**((nb-.5)/12.)>=3.65)if dn else Jb;ks=list(A(p1+1,bh+1))+(['54.4']if(not dn and Jb==54)else[]);gst,hst=[],[]
			for kb in ks:
				for sd in('f','g'):
					Mo,hh,vh,rw=bp[(kb,sd)];nm=[mp*I(0.,gv_raw(Bd,R,p)-DF)for p,mp,Bd in rw];dn_=[mp*(ce[R]/p)for p,mp,_ in rw];gst.append((Mo,hh,vh,nm,dn_))
					if not dn:hst.append(lm[(R,kb,sd)]if(lm and isinstance(kb,int)and(R,kb,sd)in lm)else(Mo,hh,vh,nm,dn_))
			gm,gs,gu=_ht_ratio(gst);gm_=I(gm_,gu)
			if dn:rs.append(dict(R=R,p1=p1,b_hi=bh,dense_ht_mean=rn(gm,2),dense_ht_se=rn(gs,2),dense_ht_ub3=gu))
			else:hm,hs_,hu=_ht_ratio(hst);hm_=I(hm_,hu);rs.append(dict(R=R,J=54.4 if Jb==54 else 59.,p1=p1,ht_geom_mean=rn(gm,2),ht_geom_se=rn(gs,2),ht_geom_ub3=gu,ht_hybrid_mean=rn(hm,2),ht_hybrid_se=rn(hs_,2),ht_hybrid_ub3=hu))
		return gm_,hm_,rs
	if which in('peak','hi','dense'):
		st=((35,41,2),(35,42,4),(45,46,4),(58,50,2),(58,51,4))if which=='peak'else((68,53,4),(68,54,2),(80,56,4),(104,59,4))if which=='hi'else((45,44,2),(68,51,4));rg_,pk,mu,s2,u3,mr,mw,pw,sw,mn,mx,er,ex,av,_,bi=es(st);u2=cl((mu+2.*s2)*100.)/100.;w2=cl((pw+2.*sw)*100.)/100.;w3=cl((pw+3.*sw)*100.)/100.;kw={}
		if which=='dense':
			for r_ in rg_:r_['rho']=rn(r_['R']/2.**((r_['b']-.5)/12.),2)
			dm_,_,dr_=mtr(bi,59,None,1);kw=dict(ht_estimator='haldane_exact_m_over_p_ratio',peak_pooled_ub2_95=u2,peak_mp_ub2_95=w2,peak_mp_ub3=w3,max_dense_ht_ub3=dm_,dense_ht_by_R=dr_);ok=bool(po and lo and so and ie==0 and er==0 and mr<=SH and mw<=SH and u3<=SH and w3<=SH and dm_<=SH and av<.9 and .99<=mn and mx<=1.01)
		else:kw=dict(peak_mp_ub3=w3);ok=bool(po and lo and so and ie==0 and er==0 and mr<=SH and mw<=SH and u3<=SH and w3<=SH and av<.9 and .99<=mn and mx<=1.01)
		return mk(ok,er,ex,pk,mu,s2,u3,mr,mw,pw,sw,av,mn,mx,rg_,**kw)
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
		Bq=sa[i];p,s_,rp,_=nx(nb,'f'if i%2==0 else'g');Bp,hp=pb(Bq,p,s_,rp);Br=rl(Bp);_,h0,en,e_,pt,Gm,_=df(Br,R,True);se_+=e_;bx+=en;rf=G(O(v)for v in b(Gm,R*R)if any(v));gt=G(O(v)for v in pt);ms+=D(rf-gt);rf_+=D(rf)
		for v in pt:
			uv=[E(v[a]*Br[a][c]for a in A(12))for c in A(12)];ab=[E(uv[a]*Bq[a][c]for a in A(12))for c in A(12)]
			if sp(ab,hp)%p:pe_+=1
			if ed(uv)!=ed([-x for x in uv]):ae_+=1
			om=I(om,sp(uv,uv)/(R*R)-1.)
	rg_,pk,mp,sp_,u3,mr,mw,pw,sw,mn,mx,er,ex,av,lm,bi=es(((35,43,4),(58,52,4),(80,57,4)),0,sa);er+=se_;ex+=bx;sr=[];sm_=0.;e59=0
	for R,nb,nl in((25,59,4),(35,59,4),(35,46,2),(58,54,2),(80,59,2)):
		vs,xr,mi=[],0,0.
		for ki in A(nl):v,to,_,_,en,e_,_,_=r1(sa[bi%D(sa)],R,nb,'f'if ki%2==0 else'g');bi+=1;vs.append(v);er+=e_;xr+=en;ex+=en;mi=I(mi,to)
		m=E(vs)/nl;sm_=I(sm_,m)
		if nb==59 and R<=35:e59+=xr
		sr.append(dict(R=R,b=nb,n=nl,exact_nodes=xr,max_tot_ir=int(mi),mean=rn(m,2)))
	rv254,rt254,rct254,bv254,bt254,bct254=[],[],[],[],[],[]
	for i,(qb,csd,Bq)in enumerate(sc_b):p,s_,rp,mp_=nx(53,'f'if i%2==0 else'g');v,to,_,_,en,e_,_,_=r1p(Bq,58,p,s_,rp,mp_);rv254.append(v);rt254.append(to);er+=e_;ex+=en;qc,sc_,rc,_=nx(qb,csd);_,tc,_,_,e2,e3,_,_=r1p(sqr(qc,sc_,rc),58,p,s_,rp,mp_);rct254.append(tc);er+=e3;ex+=e2
	for i,(qb,csd,Bq)in enumerate(bt_b):p,s_,rp,mp_=nx(53,'f'if i%2==0 else'g');v,to,_,_,en,e_,_,_=r1p(Bq,58,p,s_,rp,mp_);bv254.append(v);bt254.append(to);er+=e_;ex+=en;qc,sc_,rc,_=nx(qb,csd);_,tc,_,_,e2,e3,_,_=r1p(sqr(qc,sc_,rc),58,p,s_,rp,mp_);bct254.append(tc);er+=e3;ex+=e2
	rm254,rtr254,bm254,btr254=E(rv254)/D(rv254),E(rt254)/E(rct254),E(bv254)/D(bv254),E(bt254)/E(bct254)
	c5=BD.ctx(5);H_,N_,e_,V_,f_,g_,P_=16.,47.5,91,13,96,2,74.;h_=(N_-H_)/f_;xe=H_+g_*h_;nA=H_+e_*h_;gt_=[(H_+DESC.BOOT_KM1*h_,rn(DESC.BOOT_TAU15/1320.*P_,2)),(H_+DESC.BOOT_KM*h_,rn(DESC.BOOT_TAU2/1320.*P_,2))];s14=M._primes_upto(1<<14);rb=random.Random(20261211+(seed%997));bc=[]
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
			if D(bc)>=2:break
		if D(bc)>=2:break
	bv,bt_,ct_,dv,dt_,dct_=[],[],[],[],[],[]
	for i,(qb,Bq)in enumerate(bc):
		sd='f'if i%2==0 else'g';p,s_,rp,mp_=nx(53,sd,5);v,to,_,_,en,e_,_,_=r1p(Bq,58,p,s_,rp,mp_);bv.append(v);bt_.append(to);er+=e_;ex+=en;qc,sc,rc,_=nx(qb,'g',5);_,tc,_,_,e2,e3,_,_=r1p(sqr(qc,sc,rc),58,p,s_,rp,mp_);ct_.append(tc);er+=e3;ex+=e2
	dq=[(rw[k],rw[k+1])for rw in wt['deg8_campaign']['live_d2']for k in(1,4)]
	for i,(cd,cq)in enumerate(dq):
		csd='g'if cd==0 else'f';fd=ir(cq,csd,5)[0];sd='f'if i%2==0 else'g';p,s_,rp,mp_=nx(53,sd,5);v,to,_,_,en,e_,_,_=r1p(sqr(cq,fd[0],fd[1]),58,p,s_,rp,mp_);dv.append(v);dt_.append(to);er+=e_;ex+=en;qc,sc,rc,_=nx(cq.bit_length(),csd,5);_,tc,_,_,e2,e3,_,_=r1p(sqr(qc,sc,rc),58,p,s_,rp,mp_);dct_.append(tc);er+=e3;ex+=e2
	bm=E(bv)/I(1,D(bv));btr5=E(bt_)/I(1.,E(ct_));dm=E(dv)/I(1,D(dv));dtr5=E(dt_)/I(1.,E(dct_));gm_,hm_,mr_=mtr(bi,60,lm,0,sa);w3=cl((pw+3.*sw)*100.)/100.
	ok=bool(ms==0 and pe_==0 and ae_==0 and ie==0 and er==0 and om<=.0024 and bx>0 and e59>0 and po and lo and so and mr<=SH and mw<=SH and u3<=SH and w3<=SH and av<.9 and gm_<=SH and hm_<=SH and sm_<=10. and rm254<=SH and bm254<=SH and D(bc)==2 and bm<=SH and dm<=SH and .99<=mn and mx<=1.01)
	return mk(ok,er,ex,pk,mp,sp_,u3,mr,mw,pw,sw,av,mn,mx,rg_,lll_stages=11,lll_delta='7/8',pair_setup_wc_ir=10304370,pair_setup_ok=po,ht_estimator='haldane_exact_m_over_p_ratio',peak_mp_ub3=w3,desc_fp_kernels=kd,leaf_ir=LF,leaf_emit9_drain_neg_ir=8.272,small_ball_ref_pts=rf_,small_ball_exact_nodes=bx,exact_nodes_59b=e59,missed_true_hits=ms,pullback_equiv_errs=pe_,antipodal_canon_errs=ae_,small_ball_max_over=rn(om,6),max_ht_geom_ub3=gm_,max_ht_hybrid_ub3=hm_,max_sparse_mean=rn(sm_,2),reached_sq_254b_mean=rn(rm254,2),reached_sq_254b_tot_over_ctrl=rn(rtr254,3),boot_b0_254b_mean=rn(bm254,2),boot_b0_254b_tot_over_ctrl=rn(btr254,3),u5_post_sel_boot_bits=[x[0]for x in bc],u5_post_sel_boot_mean=rn(bm,2),u5_post_sel_boot_tot_over_ctrl=rn(btr5,3),u5_post_sel_d2_primes=[x[1]for x in dq],u5_post_sel_d2_mean=rn(dm,2),u5_post_sel_d2_tot_over_ctrl=rn(dtr5,3),ht_band2_by_R=mr_,sparse_regimes=sr)
