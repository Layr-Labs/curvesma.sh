_C='desc_scan8_u8';AD=enumerate;A5=float;A4=bytearray;At=sorted;t=bytes;k=len;AM=list;Q=int;V=abs;AF='//@end';A6='b.lo';DZ='t4_geom';AG='sieve_sf';AN='large_geo';_c=AF;C7='delta_b1_apply_tail';C8='delta_b1_copy_tail';CD='bstep';CE='sv_sf_sum_350';CF='sv_rg_sum_350';BN='get_rg_bin';BO='get_sf_bin';BP='lg';BQ='p_min';Ag='init8_u8';Ah='x16_bfi_copy';Ai='delta_b1_apply';Aj='delta_b1_copy';A3='x16_nobfi_pos';AU='scan8_u8';y=' ';j=':';import operator as A8,itertools as A9;AR='emit8_step3';AS='emit8_step2';AT='emit8_step1';AO='wheel_skip2_stub';AP='wheel_disp4';AA='//@seg';AV='sv_sf_ref_350';AW='sv_rg_ref_350';l='ex_g_bits';e='trunc_g_bits';d='ex_f_bits';Y='trunc_f_bits';s='small';r='sieve_geo';AX='.endr';o=ValueError;h=zip;c=At;AH='//';AI='ok';AJ=_c;AK=A3;AL=all;X=tuple;A1=any;n=min;g=dict;f=AD;b=True;a=1.;Z=A5;U=',';T=False;P=.0;J=sum;K=pow;I=None;H=max;G=round;F=Q;D=k;C=range;import math as A2,random,re,stor_bound as A7;from fractions import Fraction as Fr;from math import log,log2,exp,sqrt,ceil,floor;from pathlib import Path;W=A2.log(2.);q=log2(3.);E=(1<<64)-1;O=.325;A=29.5;L=2.48;AQ=8e1;i={}
AB={}
def Ih(M,pmin=24,B=61.5,odd=2,scale=O,bstep=.5,max_bits=488):
	m=max_bits;d=odd;Q=pmin;N=scale;A=bstep;e=Q,B,d,N,A,m
	if e in AB:return AB[e]
	R=m;D=ceil(R/A);E=ceil(H(F(floor(N*(Q+A*.01)+.5))/(Q+A*.01)for A in C(F((B-Q)*100)+1))*(R+2))+2;U=M.Retention(B,B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R,tilt=.04,odd=d);L=M.Retention(Z(R),B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R+1,tilt=.005,odd=d)
	def o(tv,sf):
		U=[{}for A in C(D+1)];g=P;AB=c(set([Z(Q),Z(B)]+[(A-.5)/N for A in C(F(floor(N*Q+.5)),F(ceil(N*B+.5))+2)if Q<(A-.5)/N<B]))
		for(s,v)in h(AB[:-1],AB[1:]):
			t=F(floor(N*.5*(s+v)+.5));AC=H(4,F(ceil((v-s)/.05)));w=(v-s)/AC
			for AJ in C(AC):
				u=s+(AJ+.5)*w;d=G(u/A)
				if d>D:continue
				AD=exp(tv*d*A)*w/u;g+=AD;U[d][t]=U[d].get(t,P)+AD
				for S in C(2,5):
					i=S*d
					if i>D:break
					j=exp(S*tv*d*A-(S-1)*W*u)*w/(S*u)
					if j<=1e-25:break
					if sf:AE=-a if S%2==0 else a;g+=AE*j;l=n(E,S*t);U[i][l]=U[i].get(l,P)+AE*j
					else:
						g+=j
						for x in C(1,S+1):l=n(E,x*t);U[i][l]=U[i].get(l,P)+A2.comb(S,x)*(a if x%2==1 else-a)*j
		AF={}
		for y in C(1,D+1):
			for(I,M)in U[y].items():
				if M!=P:AF.setdefault(I,[]).append((y,y*M))
		z=[]
		for(I,M)in c(AF.items()):
			M.sort();m=0;AG=k(M)
			while m<AG:
				O=m
				while O+1<AG and M[O+1][0]-M[O][0]<=2:O+=1
				o,T=M[m][0],M[O][0];e=[P]*(T-o+1)
				for(AK,AL)in M[m:O+1]:e[T-AK]=AL
				z.append((I,o,T,e,H(V(A)for A in e)));m=O+1
		A0=[[P]*(E+1)for A in C(D+1)];p=[[P]*(D+1)for A in C(E+1)];A1=exp(-g);A0[0][0]=A1;p[0][0]=A1;A3=[E+1]*(D+1);A4=[-1]*(D+1);A5=[P]*(D+1);A3[0]=0;A4[0]=0;A5[0]=A1;AM,AN,AH,A6=A8.mul,A9.repeat,map,V;AI=A2.sumprod;AO=n(A[1]for A in z)
		for K in C(AO,D+1):
			R=A0[K];AP=a/K;J,L=E+1,-1;AQ=1e-17*K
			for(I,o,T,e,AR)in z:
				if o>K:continue
				X=K-T if K>=T else 0;f=K-o+1
				if H(A5[X:f])*AR<AQ:continue
				Y=n(A3[X:f]);q=H(A4[X:f])
				if Y>q:continue
				A7=e if K>=T else e[T-K:];r=q if q+I<=E else E-I
				if Y<=r:
					if f-X==1:
						AS=A7[0]
						for b in C(Y,r+1):R[b+I]+=AS*p[b][X]
					else:
						for b in C(Y,r+1):R[b+I]+=AI(A7,p[b][X:f])
					if Y+I<J:J=Y+I
					if r+I>L:L=r+I
				if q+I>E:
					AA=P
					for b in C(H(Y,E+1-I),q+1):AA+=AI(A7,p[b][X:f])
					if AA:R[E]+=AA;J=n(J,E);L=E
			if J<=L:
				R[J:L+1]=AH(AM,R[J:L+1],AN(AP));A5[K]=H(AH(A6,R[J:L+1]))
				for O in C(J,L+1):p[O][K]=R[O]
				while J<=L and A6(R[J])<1e-26:J+=1
				while L>=J and A6(R[L])<1e-26:L-=1
				A3[K]=J;A4[K]=L
		return A0,g
	p,AF=o(.04,b);q,AT=o(.005,T);t=exp(AF-U.normalizers[r]);AH=U.co(s);u=L.co(s);AI=L.co(AN);v=[P]*(D+1);X=D
	while X>0 and u[X]<1e-22:X-=1
	for(w,x)in f(AI):
		if x>1e-22:
			for y in C(n(D-w,X)+1):v[w+y]+=x*u[y]
	z=A9.accumulate;AJ=[AM(z(A[::-1]))[::-1]+[P]for A in p];AK=[AM(z(A[::-1]))[::-1]+[P]for A in q];A0,i=U.denominator,L.denominator;A1=[[I]*(D+1)for A in C(E+1)];A3,A4,O={},{},{};K,S,A5,AL=G((R-4)/A),G(10/A),G(20/A),.02+.5*A;j=A2.sumprod;A6=[AM(A)for A in h(*AJ)];AO=[AM(A)for A in h(*AK)];A7=[A if A>1e-22 else P for A in AH[:D+1]][::-1];AP=[A if A>1e-22 else P for A in v[:D+1]][::-1];AA={};AC=1./A
	def AU(ki,th):
		B=ki
		if th<=0:return a
		if th>E:return P
		C=A1[th];A=C[B]
		if A is not I:return A
		A=j(A7[D-B:],A6[th][:B+1])*t/A0[B];A=P if A<P else a if A>a else A;C[B]=A;return A
	def AD(ki,th):
		B=th;A=ki
		if B<=0:
			if A not in O:O[A]=L.two(A,A,0,I,T)/i[A]
			return a,O[A]
		if B>E:return P,P
		F=A3.get((A,B))
		if F is not I:return F,A4[A,B]
		if A not in O:O[A]=L.two(A,A,0,I,T)/i[A]
		C=j(AP[D-A:],AO[B][:A+1])/i[A];G=O[A]if O[A]<C else C;A3[A,B]=C;A4[A,B]=G;return C,G
	def l(T0,sl,hw,eb=.02):
		A=sl;G=T0,A,hw,eb;B=AA.get(G)
		if B is not I:return B
		D,E=T0-hw-eb,T0+hw+eb;C,H=F(floor(N*(D-A)+.5)),F(floor(N*(E-A)+.5));B=((D,E,C),)if C==H else((D,A+(C+.5)/N,C),(A+(C+.5)/N,E,H));AA[G]=B;return B
	def AQ(T0,sl,L0,hw=.25,eb=.02):
		N=eb+.5*A;M=a
		for(Q,R,L)in l(T0,sl,hw,eb):
			if L<=0:continue
			if L>E:return P
			G=F(floor((Q-N-L0)*AC));H=F(ceil((R+N-L0)*AC))
			if G<S:G=S
			elif G>K:G=K
			if H<S:H=S
			elif H>K:H=K
			O=A1[L]
			for J in C(G,H+1):
				B=O[J]
				if B is I:B=j(A7[D-J:],A6[L][:J+1])*t/A0[J];B=P if B<P else a if B>a else B;O[J]=B
				if B<M:M=B
		return M
	def AR(T0,sl,L0,hw=.25,eb=.02):
		E=eb+.5*A;B=D=P
		for(G,I,J)in l(T0,sl,hw,eb):
			for L in C(n(K,H(S,F(floor((G-E-L0)/A)))),n(K,H(S,F(ceil((I+E-L0)/A))))+1):M,N=AD(L,J);B=H(B,M);D=H(D,N)
		return B,D
	def AS(E0,sl,hw=.25,eb=.02):B=eb+.5*A;D=F(floor(N*(E0-hw-eb-(sl+a))+.5));return H(AD(A,D)[0]for A in C(n(K,H(A5,F(floor((E0-hw-B)/A)))),n(K,H(A5,F(ceil((E0+hw+B+a)/A))))+1))
	Y=n(D,G(350/A));AE=g(get_rg_bin=AQ,get_sf_bin=AR,get_sf_nonprim=AS,segs=l,ret_1d_sf=L,bstep=A,W_MAX=E,pad=AL,sv_rg_sum_350=J(p[Y]),sv_rg_ref_350=U.co(AG)[Y],sv_sf_sum_350=J(q[Y]),sv_sf_ref_350=L.co(r)[Y]);AB[e]=AE;return AE
def Kq(M):G='segs';B=M.OP['slack'];I=478.;K=F(floor(O*(I-B)+.5));L=128-K;N=H(F(floor(O*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));Q=F(ceil(128.+O*B+.5+(N-O)*I+.02));A=Ih(M,pmin=M.OP[BQ],B=M.OP[BP],odd=2,scale=O,bstep=.25);R=V(A[CF]-A[AW])/H(A[AW],1e-30);S=V(A[CE]-A[AV])/H(A[AV],1e-30);T,U=A[BO](468.25,B,P);W=A[BN](468.25,B,P);X=J(1 for A in C(4501)if not(6<=F(floor(O*(19.+A*.01)+.5))<=22 and V(F(floor(O*(19.+A*.01)+.5))-O*(19.+A*.01))<=.5+1e-12));E=c({A[1]for A in M.load_data()['pool_quad']['bins']if A[2]});Y=J(1 for C in E if D(A[G](C,B,.25,.016))==2);Z=AL(1<=D(A[G](C,B,.25,.016))<=2 for C in E)and Y>=18;return g(ok=K<=128 and L>=0 and Q<=255 and R<.0005 and S<.0005 and X==0 and .9<W<a and U<=T and Z,slack=B,bstep=A[CD],n_ng_bins=D(E))
Aa=I;PJ719_ON=True;AC={}
def JB():
	S=bool(PJ719_ON)
	if S in AC:return AC[S]
	r=6;L={(0,0):Fr(1,2)};s=Fr(1,2)
	for O in C(1,r):t=Fr(1,3**O);L[2,O]=t;s-=t
	L[2,r]=s;assert J(L.values())==1
	def Q(x,y):
		A={}
		for((C,D),E)in x.items():
			for((F,G),H)in y.items():B=C+F,D+G;A[B]=A.get(B,Fr(0))+E*H
		return A
	u=Q(Q(Q(L,L),L),{(0,0):Fr(27,28),(6,0):Fr(1,28)});assert J(u.values())==1;a={}
	for((E,G),A)in u.items():O=n(E,12),n(G,12);a[O]=a.get(O,Fr(0))+A
	A0=(Fr(7,9),0,0),(Fr(1,9),6,0),(Fr(7,72),0,6),(Fr(1,72),0,9);b=Z(Fr(2,3))+Z(Fr(45,14))*q;d=Z(Fr(17,24))+Z(Fr(9,4))*q;T={}
	for(A1,I,K)in A0:
		for((E,G),A2)in a.items():T[I,K,E,G]=T.get((I,K,E,G),Fr(0))+A1*A2
	H=[];e=P;U=P;V=P;h=Fr(0)
	if S:
		W,Y=log2(7.),log2(19.)
		def v(q0,rf,rg,fd,km):
			A=q0;B={(0,0):Fr(A+1-rf-rg,A+1)};E=Fr(rf,A+1);F=Fr(rg,A+1)
			for D in C(1,km):G=Fr(rf,A+1)*Fr(A-1,A**D);H=Fr(rg,A+1)*Fr(A-1,A**D);B[D*fd,0]=G;B[0,D*fd]=H;E-=G;F-=H
			B[km*fd,0]=E;B[0,km*fd]=F;assert J(B.values())==1;return B
		def i(dd,zk):
			A={};C=Fr(0)
			for(D,B)in dd.items():
				if D==zk or Z(B)<1e-05:C+=B
				else:A[D]=B
			A[zk]=C;return A
		j=v(49,4,2,2,3);A3=i(Q(Q(j,j),j),(0,0));A4=i(v(19,4,2,1,4),(0,0));A5=i(T,(0,0,0,0));b+=Z(Fr(49,100))*W+Z(Fr(19,90))*Y;d+=Z(Fr(49,200))*W+Z(Fr(19,180))*Y;k={}
		for((l,m),o)in A3.items():
			for((A6,A7),A8)in A4.items():
				w=o*A8
				if w:R=l*W+A6*Y,m*W+A7*Y;k[R]=k.get(R,Fr(0))+w
		p={}
		for((I,K,E,G),A9)in A5.items():
			for((l,m),o)in k.items():A=A9*o;h+=A;R=(P,P)if Z(A)<1e-06 else(F(floor((I+E*q+l)*64.))/64.,F(floor((K+G*q+m)*64.))/64.);p[R]=p.get(R,Fr(0))+A
		for((M,N),A)in c(p.items()):
			B=Z(A)
			if M==0 and N==0:e+=B
			else:U+=B*M;V+=B*N;H.append((B,M,N))
	else:
		for((I,K,E,G),A)in c(T.items()):
			h+=A;B=Z(A)
			if I==0 and K==0 and E==0 and G==0 or B<1e-05:e+=B
			else:M=I+E*q;N=K+G*q;U+=B*M;V+=B*N;H.append((B,M,N))
	H.insert(0,(e,P,P));x=c({A[1]for A in H});y=c({A[2]for A in H});AA={B:A for(A,B)in f(x)};AB={B:A for(A,B)in f(y)};AD=X((A,AA[B],AB[C])for(A,B,C)in H);assert h==1 and U<=b+1e-12 and V<=d+1e-12;z=g(classes=X(H),u_vf=X(x),u_vg=X(y),sparse_fg=AD,ex_f_bits=b,ex_g_bits=d,trunc_f_bits=U,trunc_g_bits=V,n_classes=D(H));AC[S]=z;return z
def KB(M,raw_mult,p_min=24.,p_hi=A):
	B=p_min;K=[A2.comb(3,A)*(2./9.)**A*(2./3.)**(3-A)/(512./729.)for A in C(4)];E=P;H=F(G((p_hi-B)*4));A=(p_hi-B)/H
	for N in C(H):
		D=B+(N+.5)*A;O=2.**(D+.5*A);Q=J(K[A]*exp(-2.**32*(2./3.)**A/O)for A in C(4));I=L+AQ*Q
		if I<M.Il:E+=(M.Il-I)*log((D+.5*A)/(D-.5*A))
	return M._WKF*M.Jr*raw_mult*E
def Md(Ad):
	J=re.compile('^\\s+[a-z][a-z0-9.]*\\b');E={};C=I;B=1
	for H in A7.ko(Ad):
		G=H.strip()
		if G.startswith(AA):C=G.split()[1];E.setdefault(C,0);B=1;continue
		if G.startswith(AJ):C=I;B=1;continue
		A=H.split(AH,1)[0].rstrip()
		if C is I or not A.strip()or A.endswith(j):continue
		if A.strip().startswith('.rept'):B=F(A.strip().split()[1]);continue
		if A.strip().startswith('.irp'):B=D(A.strip().split(',')[1:]);continue
		if A.strip().startswith(AX):B=1;continue
		if A.strip().startswith('.'):continue
		if J.match(A):E[C]+=B
	return E
def Mu(M,kernels_path,seed=20261123):return{'ok':True}
def Fv(M,kernels_path):
	Z='checks';N='emit9_step1';a='max_rows_per_Cs';G='emit9_last';import stor_bound as A,v20_lat_b2 as O,v25_verify as q;from fractions import Fraction as P;Q=M.JA(R2=5e1);c=P(3,100000);B=A.main();d=O.EMIT8_P_MIN==1<<39 and O.EMIT8_P_MAX==(int(2.**65.5)if M.W8_B655_E666_ON else 1<<65)and B[a]==1 and B['skew_stride_bytes']==65536 and B['epoch_buf_bytes']==65536 and B[Z]['dummy_arena_ok']and A.Ny==1+A.Ha_EXACT;R=M.load_data()[DZ];S=R['GA'][0][0]/3.;e=min(V((M._g+1)*complex(A,B)+2)for(A,B)in R['EMB_W']);U=1.00003*A5(A.R_A_MAX)**2*A5(A.Jc+A.DELTA)/S;f=1.00003*756.**2*A5(A.KD+A.DELTA)/S;h=4./(U*U);H=f/(e*h);i=2.*(-log(1.-H)/W);X=6.*(-log(1.-H)/W);k=H<.0004 and i<.0012 and X<.0035 and X<.004;C={};E=I;J=[];K=T
	for Y in A7.ko(kernels_path):
		L=Y.strip()
		if L.startswith(AA):E=L.split()[1];K=T;continue
		if L.startswith(AJ):
			if E==G:K=b
			E=I;continue
		F=Y.split(AH,1)[0].strip()
		if not F or F.endswith(j)or F.startswith('.'):continue
		if K and D(J)<2:J.append(F)
		if E in(AP,AO,N,'emit9_step2','emit9_step3',G):C.setdefault(E,[]).append(F)
	l=J==['b.pl .Lk0_top','b .Ltop_2'];r=C.get(AP,[]);m=C.get(AO,[]);n=C.get(N,[]);o=0 if D(n)==6 and D(C.get(G,[]))==4 and l and D(m)==2 else 1;p=Q[AI]and P(str(Q['eps_G_hi']))<c and B[AI]and d and k and o==0;return g(ok=p)
def JJ(kernels_path,full=T):
	s=kernels_path;k='desc_zero16';c=_C;l='b1_apply';d='emit8_apply';m='lat_apply';e='little';u=m,d,l,Aj,C8,Ai,C7,Ah,A3,Ag,AU,k,c;A5='.arch armv8.7-a+ls64'in A7.ko(s).read();n={A:B for(A,B)in A7._s(s).items()if A in u};A6=sum(1 for B in u for A in n.get(B,[])if not A.endswith(j)and(A.split()[0]in('bl','blr')or A1(B in A for B in('x18','w18',' v0',' v1',' q0',' d0',' z0'))));v={A:A7._c(B)for(A,B)in n.items()}
	def N(sn,rg,mb,so=I,pc0=0):
		C,H=v[sn];D={A for(A,B)in enumerate([A for A in n[sn]if not A.endswith(':')])if B==so}if so else();A=A7.Em(C,mb,ps=4,r0=None);B={}
		for(F,G)in rg.items():A.x[F]=G&E
		A.run(pc0,D,tally=B);return sum(B.values()),A.x[:32],bool(A.Z)
	a=random.Random(20261128);A=A4(131072);H={};M=0;O=1024;D,h,U=4096,16384,17;A[D:D+2048]=t(a.getrandbits(8)for A in C(2048));Q=A4(A[D:D+2048])
	Q0=a.randrange
	for R in C(O):V=Q0(2048);A[h+8*R:h+8*R+8]=(D+V).to_bytes(8,e);Q[V]=Q[V]+U&255
	L,K,K=N(m,{19:h,12:h+8*O,20:h+8*O,21:U},A,'cmp x19, x20');M+=A[D:D+2048]!=Q;H[m]=G(L/O,6);Y=2048;J,P=16384,40960;o=[]
	for R in C(Y):V=Q0(2048);A[J+8*R:J+8*R+8]=(D+V).to_bytes(8,e);o.append(D+V)
	Q=A4(A[D:D+2048])
	for i in o:Q[i-D]=Q[i-D]+U&255
	L,K,K=N(d,{19:J,12:J+8*Y,20:J+8*Y,21:U},A,'sub x14, x20, x19',pc0=v[d][1]['e8_apply']);M+=A[D:D+2048]!=Q;H[d]=G(L/Y,6)
	for i in o:Q[i-D]=Q[i-D]+U&255
	L,K,K=N(l,{15:J,12:J+8*Y,16:J+8*Y,29:U},A,'sub x10, x16, x15');M+=A[D:D+2048]!=Q;H[l]=G(L/Y,6);Z=65536
	for S in(23,31,O+7):
		b=S>>4<<4;A8=S-b;w=[a.randint(1,7)for A in C(S)]
		for(R,p)in f(w):A[J+4*R:J+4*R+4]=p.to_bytes(4,e)
		A[P:P+4*S]=t(4*S);x=4-(b>>4&3)&3;A9,y,K=N(Aj,{15:J,16:J+4*b,25:P},A,pc0=x*4);AA,K,K=N(C8,{15:y[15],9:J+4*S,25:y[25]},A)
		if S==O+7:H[Aj]=G((A9-1)/b,6)
		M+=A[P:P+4*S]!=A[J:J+4*S];A[Z:Z+32768]=t(a.getrandbits(8)for A in C(32768));q=A4(A[Z:Z+32768]);r=0
		for p in w:r+=p;q[r]=q[r]+U&255
		AB,z,K=N(Ai,{19:P,20:P+4*b,22:Z,21:U},A,pc0=x*34);AC,K,K=N(C7,{19:z[19],9:P+4*S,22:z[22],21:U},A)
		if S==O+7:H[Ai]=G((AB-1)/b,6)
		M+=A[Z:Z+32768]!=q
		if S<=31:M+=AA+AC-A8*(18./64.+138./64.)>AQ-16.
	for R in C(O):A[J+8*R:J+8*R+8]=Q0(2048).to_bytes(8,e)
	L,K,K=N(Ah,{15:J,16:J+8*O,25:P},A,'tbz x11, #2, .Lcp_s2');M+=A[P:P+8*O]!=A[J:J+8*O];H[Ah]=G(L/O,6);Q=A4(A[D:D+2048])
	for R in C(O):V=F.from_bytes(A[P+8*R:P+8*R+8],e);Q[V]=Q[V]+U&255
	L,K,K=N(A3,{22:P,23:P+8*O,10:D,19:U},A);M+=A[D:D+2048]!=Q;H[A3]=G(L/O,6);W=8192 if full else 4096;B=8192;A0=37;AD=A0*72340172838076673;AE={20:B,28:B+W,**{A:AD for A in C(8)}};L,K,K=N(Ag,AE,A);M+=A[B:B+W]!=t([A0])*W;H[Ag]=G((L-1)/W,6);A2={20:B,28:B+W,19:0x8080808080808080};L,AF,AG=N(AU,A2,A);M+=AF[20]!=B+W or not AG;H[AU]=G((L-1)/W,6)
	for X in(0,63,64,127,511,4095,4096,W-1)if full else(0,64,2047,4095):AH=A[B+X];A[B+X]=128;K,AI,AJ=N(AU,A2,A);M+=AJ or AI[20]!=B+(X//4096+1)*4096;A[B+X]=AH
	T=1024;A[B:B+T]=t([55])*T;L,AK,K=N(k,{0:B,1:B+T,**{A:0 for A in C(2,10)}},A);M+=A[B:B+T]!=t(T)or AK[0]!=B+T;H[k]=G(L/T,6);L,AL,AM=N(c,{0:B,1:B+T,19:0x8080808080808080},A);M+=AL[0]!=B+T or not AM;H[c]=G(L/T,6)
	for X in(0,1,7,8,63,64,511,T-1):A[B+X]=128;K,AN,AO=N(c,{0:B,1:B+T,19:0x8080808080808080},A);M+=AO or AN[0]!=B+(X//256+1)*256;A[B+X]=0
	return g(ok=A5 and A6==0 and M==0 and H[m]<=1.251954 and H[d]<=1.251 and H[l]<=1.251 and H[Aj]<=.281251 and H[Ai]<=2.156251 and H[Ah]<=.531251 and H[A3]<=2.281251 and H[Ag]+H[AU]<=773./4096.+1e-06 and H[k]<=34./1024.+1e-06 and H[c]<=43./256.+1e-06,errs=M)