_G='_srt_bingcd8';_F='_srt_mont_red8';_E='_exact_sq8';_D='kernels_pt.s';_C='desc_scan8_u8';_B='.L';_A='ld64b';AD=enumerate;A5=float;A4=bytearray;At=sorted;t=bytes;k=len;AM=list;Q=int;V=abs;DY='kernels_v32.s';_p='//@seg ';AF='//@end';_n='adcs';B_='adc';C0='xzr';_k='mul';A6='b.lo';C4='ldp';BI='stp';DZ='t4_geom';C5='.rept ';AG='sieve_sf';AN='large_geo';_c=AF;C6='str';C7='delta_b1_apply_tail';C8='delta_b1_copy_tail';C9='tbz';CA='staddb';CB='lsr';CC=C4;CD='bstep';CE='sv_sf_sum_350';CF='sv_rg_sum_350';BJ='b.hs';BK='add';BL='cmp';BM='ldr';BN='get_rg_bin';BO='get_sf_bin';BP='lg';BQ='p_min';Ag='init8_u8';Ah='x16_bfi_copy';Ai='delta_b1_apply';Aj='delta_b1_copy';Ak='ret';Al='sub';A3='x16_nobfi_pos';AU='scan8_u8';y=' ';j=':';import operator as A8,itertools as A9;AR='emit8_step3';AS='emit8_step2';AT='emit8_step1';AO='wheel_skip2_stub';AP='wheel_disp4';Da='c_tail_z6';Db='hensel_div8_inner';Dc='hensel_div8_outer';Di='srt_odd_norm8_shift';Dj='srt_odd_norm8_mid';Dk='srt_odd_norm8_find';AA='//@seg';Du='get_rg';Dv='get_sf_s0';AV='sv_sf_ref_350';AW='sv_rg_ref_350';Dw=_p;l='ex_g_bits';e='trunc_g_bits';d='ex_f_bits';Y='trunc_f_bits';s='small';r='sieve_geo';AZ='emit8_last';CL='inv64_odd';An=A6;B0='x0';AX='.endr';Ao='x16_nobfi_bnd2';Ap='x16_nobfi_bnd1_lo';Aq='x16_nobfi_bnd1_hi';o=ValueError;h=zip;c=At;Ar='reg_bingcd8_u_odd_chk';AH='//';AI='ok';AY='x22';AJ=_c;AK=A3;As=AM;AL=all;X=tuple;A1=any;n=min;g=dict;f=AD;b=True;a=1.;Z=A5;U=',';T=False;P=.0;J=sum;K=pow;I=None;H=max;G=round;F=Q;D=k;C=range;import math as A2,random,re,stor_bound as A7;from fractions import Fraction as Fr;from math import log,log2,exp,sqrt,ceil,floor;from pathlib import Path;W=A2.log(2.);q=log2(3.);E=(1<<64)-1;O=.325;A=29.5;L=2.48;AQ=8e1;i={}
def get_ret2d_u8(M,pmin=24,B=61.5,odd=2,scale=O,bstep=a,dstep=.5,sl_step=.25,max_bits=488):
	u=max_bits;l=odd;K=sl_step;U=pmin;O=dstep;N=scale;A=bstep;m=U,B,l,N,A,O,K,u
	if m in i:return i[m]
	d=u;o,AD=-4e1,4e1;D=ceil(d/A);Q=F(G(o/O));q=F(G(AD/O));E=q-Q+1;v=.04;S=M.Retention(B,B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=d,tilt=v,odd=l);L=M.Retention(Z(d),B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=d+1,tilt=.005,odd=l)
	def w(tilt_v,is_sf):
		A1=tilt_v;r=is_sf;f=[g()for A in C(D+1)];i=P;AO=F(floor(N*U+.5));AP=F(ceil(N*B+.5))+1;A3=c(set([Z(U),Z(B)]+[(A-.5)/N for A in C(AO,AP+1)if U<(A-.5)/N<B]))
		for(l,s)in h(A3[:-1],A3[1:]):
			A4=F(floor(N*.5*(l+s)+.5));A5=H(4,F(ceil((s-l)/.05)));t=(s-l)/A5
			for AQ in C(A5):
				m=l+(AQ+.5)*t;S=G(m/A)
				if S>D:continue
				A6=S*A-A4/N;u=ceil(A6/O)if r else floor(A6/O);A7=exp(A1*S*A)*t/m;i+=A7;AA=f[S];AA[u]=AA.get(u,P)+A7
				for M in C(2,5):
					AB=M*S
					if AB>D:break
					j=exp(M*A1*S*A-(M-1)*W*m)*t/(M*m)
					if j<=1e-25:break
					o=f[AB]
					if r:AC=-a if M%2==0 else a;i+=AC*j;AD=H(Q,n(q,M*u));o[AD]=o.get(AD,P)+AC*j
					else:
						i+=j
						for v in C(1,M+1):AR=A2.comb(M,v)*(a if v%2==1 else-a);AE=H(Q,n(q,floor((M*S*A-v*A4/N)/O)));o[AE]=o.get(AE,P)+AR*j
		AF=[(A,H(V(A*B)for B in f[A].values()),X((C,A*B,V(A*B))for(C,B)in f[A].items()))for A in C(1,D+1)if f[A]];k=[[P]*E for A in C(D+1)];k[0][-Q]=exp(-i);AG=[(-Q,-Q)]+[(E,-1)]*D;w=[P]*(D+1);w[0]=k[0][-Q];AS,AH,AI,p,x=A8.add,A8.mul,A9.repeat,map,V
		for T in C(AF[0][0],D+1):
			R=k[T];AT=a/T;K=E;L=-1;AJ=1e-17*T
			for(AK,AU,AV)in AF:
				if AK>T:break
				y=T-AK;AL=w[y]
				if AL*AU<AJ:continue
				z=k[y];Y,b=AG[y]
				if Y>b:continue
				for(I,A0,AW)in AV:
					if AL*AW<AJ:continue
					d=Y if Y+I>=0 else-I;e=b if b+I<E else E-1-I
					if d<=e:
						R[d+I:e+1+I]=p(AS,R[d+I:e+1+I],p(AH,z[d:e+1],AI(A0)))
						if d+I<K:K=d+I
						if e+I>L:L=e+I
					if not r and Y+I<0:
						AM=J(z[Y:n(b+1,-I)])
						if AM:
							R[0]+=A0*AM;K=0
							if 0>L:L=0
					if b+I>=E:
						AN=J(z[H(Y,E-I):b+1])
						if AN:
							R[E-1]+=A0*AN
							if E-1<K:K=E-1
							L=E-1
			if K<=L:
				R[K:L+1]=p(AH,R[K:L+1],AI(AT));w[T]=H(p(x,R[K:L+1]))
				while K<=L and x(R[K])<1e-26:K+=1
				while L>=K and x(R[L])<1e-26:L-=1
				AG[T]=K,L
		return k,i
	x,AE=w(v,b);y,AM=w(.005,T);AF=exp(AE-S.normalizers[r]);AH=S.co(s);z=L.co(s);AI=L.co(AN);A0=[P]*(D+1);e=D
	while e>0 and z[e]<1e-22:e-=1
	for(A1,R)in f(AI):
		if R>1e-22:
			for A3 in C(n(D-A1,e)+1):A0[A1+A3]+=R*z[A3]
	A4=[[P]*E for A in C(D+1)];A5=[[P]*E for A in C(D+1)]
	for j in C(D+1):
		Y=P
		for(p,R)in f(x[j]):Y+=R;A4[j][p]=Y
		Y=P
		for(p,R)in f(y[j]):Y+=R;A5[j][p]=Y
	t=.5/N+.016+.5*A;AJ=S.denominator;A6=L.denominator;A7={};AA={};AB={};k={}
	def AK(n_int,sl_c):
		N=n_int;D=F(floor(sl_c/K))
		if D<0:return P
		R=N,D;B=A7.get(R)
		if B is not I:return B
		J=G(N/A);S=D*K-t;V=n(J,ceil((S-o)/A)+1);T=P
		for L in C(H(0,V+1)):
			U=AH[L]
			if U>1e-22:
				M=floor((S-L*A)/O)-Q
				if M>=0:T+=U*A4[J-L][M if M<E else E-1]
		B=H(P,n(a,T*AF/AJ[J]));A7[R]=B;return B
	def AL(n_int,sl_c):
		R=n_int;S=F(ceil(sl_c/K));D=R,S;U=AA.get(D)
		if U is not I:return U,AB[D]
		B=G(R/A)
		if B not in k:k[B]=L.two(B,B,0,I,T)/A6[B]
		V=S*K+t;Z=n(B,ceil((V-o)/A)+1);W=P
		for M in C(H(0,Z+1)):
			X=A0[M]
			if X>1e-22:
				N=floor((V-M*A)/O)-Q
				if N>=0:W+=X*A5[B-M][N if N<E else E-1]
		J=W/A6[B];Y=k[B]if k[B]<J else J;AA[D]=J;AB[D]=Y;return J,Y
	AC=g(get_rg=AK,get_sf_s0=AL,ret_1d_rg=S,ret_1d_sf=L,scale=N,bstep=A,dstep=O,sl_step=K,m_margin=t,sv_rg_sum_350=J(x[n(D,G(350/A))]),sv_rg_ref_350=S.co(AG)[n(D,G(350/A))],sv_sf_sum_350=J(y[n(D,G(350/A))]),sv_sf_ref_350=L.co(r)[n(D,G(350/A))]);i[m]=AC;return AC
AB={}
def get_ret2d_exact_w(M,pmin=24,B=61.5,odd=2,scale=O,bstep=.5,max_bits=488):
	o=max_bits;d=odd;Q=pmin;K=scale;A=bstep;e=Q,B,d,K,A,o
	if e in AB:return AB[e]
	R=o;D=ceil(R/A);E=ceil(H(F(floor(K*(Q+A*.01)+.5))/(Q+A*.01)for A in C(F((B-Q)*100)+1))*(R+2))+2;U=M.Retention(B,B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R,tilt=.04,odd=d);N=M.Retention(Z(R),B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R+1,tilt=.005,odd=d)
	def p(tv,sf):
		U=[{}for A in C(D+1)];g=P;AB=c(set([Z(Q),Z(B)]+[(A-.5)/K for A in C(F(floor(K*Q+.5)),F(ceil(K*B+.5))+2)if Q<(A-.5)/K<B]))
		for(s,v)in h(AB[:-1],AB[1:]):
			t=F(floor(K*.5*(s+v)+.5));AC=H(4,F(ceil((v-s)/.05)));w=(v-s)/AC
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
			for(I,N)in U[y].items():
				if N!=P:AF.setdefault(I,[]).append((y,y*N))
		z=[]
		for(I,N)in c(AF.items()):
			N.sort();m=0;AG=k(N)
			while m<AG:
				O=m
				while O+1<AG and N[O+1][0]-N[O][0]<=2:O+=1
				o,T=N[m][0],N[O][0];e=[P]*(T-o+1)
				for(AK,AL)in N[m:O+1]:e[T-AK]=AL
				z.append((I,o,T,e,H(V(A)for A in e)));m=O+1
		A0=[[P]*(E+1)for A in C(D+1)];p=[[P]*(D+1)for A in C(E+1)];A1=exp(-g);A0[0][0]=A1;p[0][0]=A1;A3=[E+1]*(D+1);A4=[-1]*(D+1);A5=[P]*(D+1);A3[0]=0;A4[0]=0;A5[0]=A1;AM,AN,AH,A6,AI=A8.mul,A9.repeat,map,V,A2.sumprod;AO=n(A[1]for A in z)
		for L in C(AO,D+1):
			R=A0[L];AP=a/L;J,M=E+1,-1;AQ=1e-17*L
			for(I,o,T,e,AR)in z:
				if o>L:continue
				X=L-T if L>=T else 0;f=L-o+1
				if H(A5[X:f])*AR<AQ:continue
				Y=n(A3[X:f]);q=H(A4[X:f])
				if Y>q:continue
				A7=e if L>=T else e[T-L:];r=q if q+I<=E else E-I
				if Y<=r:
					if f-X==1:
						AS=A7[0]
						for b in C(Y,r+1):R[b+I]+=AS*p[b][X]
					else:
						for b in C(Y,r+1):R[b+I]+=AI(A7,p[b][X:f])
					if Y+I<J:J=Y+I
					if r+I>M:M=r+I
				if q+I>E:
					AA=P
					for b in C(H(Y,E+1-I),q+1):AA+=AI(A7,p[b][X:f])
					if AA:R[E]+=AA;J=n(J,E);M=E
			if J<=M:
				R[J:M+1]=AH(AM,R[J:M+1],AN(AP));A5[L]=H(AH(A6,R[J:M+1]))
				for O in C(J,M+1):p[O][L]=R[O]
				while J<=M and A6(R[J])<1e-26:J+=1
				while M>=J and A6(R[M])<1e-26:M-=1
				A3[L]=J;A4[L]=M
		return A0,g
	q,AF=p(.04,b);t,AU=p(.005,T);u=exp(AF-U.normalizers[r]);AH=U.co(s);v=N.co(s);AI=N.co(AN);w=[P]*(D+1);X=D
	while X>0 and v[X]<1e-22:X-=1
	for(x,y)in f(AI):
		if y>1e-22:
			for z in C(n(D-x,X)+1):w[x+z]+=y*v[z]
	A0=A9.accumulate;AJ=[AM(A0(A[::-1]))[::-1]+[P]for A in q];AK=[AM(A0(A[::-1]))[::-1]+[P]for A in t];A1,i=U.denominator,N.denominator;A3=[[I]*(D+1)for A in C(E+1)];A4,A5,O={},{},{};L,S,A6,AL=G((R-4)/A),G(10/A),G(20/A),.02+.5*A;j=A2.sumprod;A7=[AM(A)for A in h(*AJ)];AO=[AM(A)for A in h(*AK)];AA=[A if A>1e-22 else P for A in AH[:D+1]][::-1];AP=[A if A>1e-22 else P for A in w[:D+1]][::-1];AC={};AD=1./A
	def AQ(ki,th):
		B=ki
		if th<=0:return a
		if th>E:return P
		C=A3[th];A=C[B]
		if A is not I:return A
		A=j(AA[D-B:],A7[th][:B+1])*u/A1[B];A=P if A<P else a if A>a else A;C[B]=A;return A
	def l(ki,th):
		B=th;A=ki
		if B<=0:
			if A not in O:O[A]=N.two(A,A,0,I,T)/i[A]
			return a,O[A]
		if B>E:return P,P
		F=A4.get((A,B))
		if F is not I:return F,A5[A,B]
		if A not in O:O[A]=N.two(A,A,0,I,T)/i[A]
		C=j(AP[D-A:],AO[B][:A+1])/i[A];G=O[A]if O[A]<C else C;A4[A,B]=C;A5[A,B]=G;return C,G
	def m(T0,sl,hw,eb=.02):
		A=sl;G=T0,A,hw,eb;B=AC.get(G)
		if B is not I:return B
		D,E=T0-hw-eb,T0+hw+eb;C,H=F(floor(K*(D-A)+.5)),F(floor(K*(E-A)+.5));B=((D,E,C),)if C==H else((D,A+(C+.5)/K,C),(A+(C+.5)/K,E,H));AC[G]=B;return B
	def AR(T0,sl,L0,hw=.25,eb=.02):
		N=eb+.5*A;M=a
		for(Q,R,K)in m(T0,sl,hw,eb):
			if K<=0:continue
			if K>E:return P
			G=F(floor((Q-N-L0)*AD));H=F(ceil((R+N-L0)*AD))
			if G<S:G=S
			elif G>L:G=L
			if H<S:H=S
			elif H>L:H=L
			O=A3[K]
			for J in C(G,H+1):
				B=O[J]
				if B is I:B=j(AA[D-J:],A7[K][:J+1])*u/A1[J];B=P if B<P else a if B>a else B;O[J]=B
				if B<M:M=B
		return M
	def AS(T0,sl,L0,hw=.25,eb=.02):
		E=eb+.5*A;B=D=P
		for(G,I,J)in m(T0,sl,hw,eb):
			for K in C(n(L,H(S,F(floor((G-E-L0)/A)))),n(L,H(S,F(ceil((I+E-L0)/A))))+1):M,N=l(K,J);B=H(B,M);D=H(D,N)
		return B,D
	def AT(E0,sl,hw=.25,eb=.02):B=eb+.5*A;D=F(floor(K*(E0-hw-eb-(sl+a))+.5));return H(l(A,D)[0]for A in C(n(L,H(A6,F(floor((E0-hw-B)/A)))),n(L,H(A6,F(ceil((E0+hw+B+a)/A))))+1))
	Y=n(D,G(350/A));AE=g(get_rg_wt=AQ,get_sf_wt=l,get_rg_bin=AR,get_sf_bin=AS,get_sf_nonprim=AT,segs=m,ret_1d_rg=U,ret_1d_sf=N,scale=K,bstep=A,W_MAX=E,pad=AL,sv_rg_sum_350=J(q[Y]),sv_rg_ref_350=U.co(AG)[Y],sv_sf_sum_350=J(t[Y]),sv_sf_ref_350=N.co(r)[Y]);AB[e]=AE;return AE
def verify_exact_w2d_default(M):K='segs';B=M.OP['slack'];L=478.;E=F(floor(O*(L-B)+.5));N=128-E;Z=H(F(floor(O*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));Q=F(ceil(128.+O*B+.5+(Z-O)*L+.02));A=get_ret2d_exact_w(M,pmin=M.OP[BQ],B=M.OP[BP],odd=2,scale=O,bstep=.25);R=V(A[CF]-A[AW])/H(A[AW],1e-30);S=V(A[CE]-A[AV])/H(A[AV],1e-30);T,b=A[BO](468.25,B,P);U=A[BN](468.25,B,P);W=J(1 for A in C(4501)if not(6<=F(floor(O*(19.+A*.01)+.5))<=22 and V(F(floor(O*(19.+A*.01)+.5))-O*(19.+A*.01))<=.5+1e-12));I=c({A[1]for A in M.load_data()['pool_quad']['bins']if A[2]});X=J(1 for C in I if D(A[K](C,B,.25,.016))==2);Y=AL(1<=D(A[K](C,B,.25,.016))<=2 for C in I)and X>=18;return g(ok=E<=128 and N>=0 and Q<=255 and R<.0005 and S<.0005 and W==0 and .9<U<a and b<=T and Y,slack=B,bstep=A[CD],W_max=A['W_MAX'],pad_bits=G(A['pad'],4),u8_thr_max=E,u8_init_min=N,u8_max_val=Q,rg_marg_err=G(R,8),sf_marg_err=G(S,8),wp_errs=W,rg_468=G(U,6),sf_468=G(T,10),jump_bins_split=X,n_ng_bins=D(I),cm1_eps_b_segs_ok=Y)
Aa=I;PJ719_ON=True;AC={}
def get_exact_23_classes():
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
def Ft(M,seed=20261123):import verify_bn254_v6 as A;return A._et_verify(M,get_exact_23_classes(),seed)
def split_ntt3_parts(M,R,lf,lg):
	C=Z(1<<51);E=4;K=ceil(R/C);F={};L=P;G=P
	for(a,N,D,O,Q)in(('f',M.KH_F_CAP,lf,448,7),('g',M.KH_G_CAP,lg,512,8)):b=M.pbits(0,D,N);A=ceil(b/E/64.);c=1.25506*2.**(.5*D)/(.5*D*W)+N*1.25506*2.**D/(D*W);d=ceil(log2(c));S=H(1,d-2);I=O//24;B=(Q+I)*C;e=ceil(log2(B));f=3.*(M.ntt3_F(A)+M.ntt3_F(B));T=e*(M.ntt3_F(B)+M.mul2_F(B)+16.*B);U=I*C*(2.*(2.*O*(12.*Q+16.))+2e4);V=I*C*1e2;g=E*S*(M.ntt3_F(A)+16.*A);h=R*6e5;i=R*35.*2.**19;X=E*K*(f+T+U+V)+K*S*(E*3.*M.ntt3_F(A)+3.*M.ntt3_F(B)+T+U+V)+g+h+i;F[a]=X;L+=X;J=H(2,ceil(log2(A)));j=Z(1<<J);Y=3.*Z(1<<J-2);k=Y if J>=3 and Y>=A else j;G=H(G,28.*k+24.*A+32.*B+8.*C)
	F['total_ir']=L;F['ram_log2']=log2(G);return F
def b1_delta_save_per_cell(M,raw_mult,p_min=24.,p_hi=A):
	B=p_min;K=[A2.comb(3,A)*(2./9.)**A*(2./3.)**(3-A)/(512./729.)for A in C(4)];E=P;H=F(G((p_hi-B)*4));A=(p_hi-B)/H
	for N in C(H):
		D=B+(N+.5)*A;O=2.**(D+.5*A);Q=J(K[A]*exp(-2.**32*(2./3.)**A/O)for A in C(4));I=L+AQ*Q
		if I<M.C_HIT_LO:E+=(M.C_HIT_LO-I)*log((D+.5*A)/(D-.5*A))
	return M._WKF*M.B1_PREF_COV*raw_mult*E
def _count_segs(Ad):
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
def verify_v32_all(M,kernels_path,seed=20261123):
	DG='bf_errs';DH=DY;B7=seed;AQ=kernels_path;A=random.Random(B7);DI=Ft(M,seed=B7);DJ=M._primes_upto(200)
	def Bq(arr):
		A=arr
		if D(A)==1:return A[0],I,I
		B=D(A)//2;C,E=Bq(A[:B]),Bq(A[B:]);return C[0]*E[0],C,E
	FN=Bq(DJ);Br=[]
	for S in C(64):
		B8=1
		for S in C(A.randint(3,9)):B8*=A.choice(DJ)
		Br.append(B8)
	def Bs(node,frags):
		E=frags
		if not E:return[]
		F,G,P=node
		if G is I:
			N=[]
			for(B,A)in E:
				H=0;J=A
				while J%F==0:J//=F;H+=1
				assert J==1 and H>=1;N.append((B,F,H))
			return N
		Q=G[0];K,L=[],[]
		for(B,A)in E:
			C=A2.gcd(A,Q%A)
			if C==1:L.append((B,A))
			elif C==A:K.append((B,A))
			else:
				O=C;D=A//C
				while b:
					M=A2.gcd(D,C)
					if M==1:break
					O*=M;D//=M
				K.append((B,O))
				if D>1:L.append((B,D))
		return Bs(G,K)+Bs(P,L)
	FO=Bs(FN,As(f(Br)));DK={}
	for(x,z,Bt)in FO:DK.setdefault(x,[]).append((z,Bt))
	Bu=0
	for(x,B8)in f(Br):
		DL=1
		for(z,Bt)in DK[x]:DL*=z**Bt
		if DL!=B8:Bu+=1
	N=M.R_BN254;DM=K(M.P_BN254,10,N);FP=(1<<317)//N;FQ=DM*(1<<256)%N;FR=-K(N,-1,1<<64)&E
	def FS(a,b):
		A=0
		for B in C(4):D=a>>64*B&E;A+=D*b;F=A*FR&E;A=A+F*N>>64
		if A>=N:A-=N
		return A
	def DN(A):
		D=A<0;C=-A if D else A;F=(C>>256<<3|C>>192>>61)&E;G=F*FP>>64;B=C-G*N
		if B>=N:B-=N
		if B>=N:B-=N
		assert 0<=B<N;return N-B if D and B else B
	Bv=0
	for S in C(200):
		DO=A.randrange(-(1<<313),1<<313);DP=A.randrange(-(1<<313),1<<313);B9=A.randrange(-(1<<313),1<<313);FT=(DN(DO-B9)+FS(DN(DP+B9),FQ))%N;FU=(DO-B9+DM*(DP+B9))%N
		if FT!=FU:Bv+=1
	DQ=323;import stor_bound as L;H6=L.main();H7=L.SB(L.QA_MAX);H8=F(L.cnt_b_up(L.QB_MAX+L.DELTA))+1;AR=L.K_STRIDES;Bw=L.F;FV=L.dn(Bw(314159265,100000000)**3/6);FW=L.dn(1/L.sqrt_up(L.det(L.G)));FX=L.sqrt_dn(L.QB_MAX*L.G_SC*Bw(L.W_A,L.s)*Bw(55100,100)**2)-L.E6.h;FY=F(FV*FX**6*FW/2)-1;FZ=J(n(a,(1<<A)/Z(FY))for A in AR);AF={};AS=I;Fa=AK,Aq,Ap,Ao;DR={A+B for A in Fa for B in('_pre','','_tail')}
	for DS in A7.ko(AQ):
		Bx=DS.strip()
		if Bx.startswith(Dw):AS=Bx.split()[1];AF[AS]=[];continue
		if Bx.startswith(AJ):AS=I;continue
		if AS in DR:
			A0=DS.split(AH,1)[0].strip()
			if A0:AF[AS].append(A0)
	def m(sn,ents,bp,wa,r24=0,r25=0,r26=0):
		g='lsl';h='#16';d='x';Z='x1';O='x24';P=ents;L=AF.get(sn+'_pre',[])+AF.get(sn,[])+AF.get(sn+'_tail',[]);J,K=[],0
		while K<D(L):
			if L[K].startswith(C5):
				p=F(L[K].split()[1]);K+=1;i=[]
				while K<D(L)and L[K]!=AX:i.append(L[K]);K+=1
				J.extend(i*p)
			elif L[K]!=AX:J.append(L[K])
			K+=1
		if sn==AK:
			e=D(P)>>3<<3;q=P[:e];a=P[e:];B={f"x{A}":0 for A in C(32)};B.update(x10=bp,x19=wa&255,x22=0,x23=e*8,x24=0,x25=D(a)*8);f={J[A][:-1]:A for A in C(D(J))if J[A].endswith(j)};M=b=T;Q={};H=R=0
			while H<D(J):
				N=J[H]
				if N.endswith(j):H+=1;continue
				R+=1;A=[A for A in N.replace('[',y).replace(']',y).replace(U,y).split()if A];G=A[0]
				if G==_A:
					r=F(A[2][1:]);k=B[A[2]];S=F(A[1][1:])
					if k&63 or S&1 or S>22 or r in C(S,S+8):raise o('unaligned or overlapping ld64b')
					for l in C(8):B[f"x{S+l}"]=q[k//8+l]
				elif G==CC and A[1:5]==[B0,Z,O,h]:B[B0],B[Z]=a[B[O]//8],a[B[O]//8+1];B[O]+=16
				elif G==BM and A[1:4]==[B0,O,'#8']:B[B0]=a[B[O]//8];B[O]+=8
				elif G==BL and D(A)==3:V,W=B[A[1]],B[A[2]];M=V>=W;b=V==W
				elif G==CB:B[A[1]]=B[A[2]]>>F(A[3][1:])
				elif G=='and':B[A[1]]=B[A[2]]&F(A[3][1:])
				elif G=='adr':B[A[1]]=f[A[2]]*4
				elif G=='br':H=B[A[1]]//4;continue
				elif G==Al:X=B[A[3]]<<F(A[5][1:])if D(A)==6 and A[4]==g else B[A[3]];B[A[1]]=B[A[2]]-X&E
				elif G==BK:X=F(A[3][1:])if A[3].startswith('#')else B[A[3]];B[A[1]]=B[A[2]]+X&E
				elif G==CA:Y=B[A[2]];Q[Y]=Q.get(Y,0)+(B[d+A[1][1:]]&255)&255
				elif G==C9:
					if not B[A[1]]>>F(A[2][1:])&1:H=f[A[3][:-1]if A[3].endswith('f')else A[3]];continue
				elif G in(An,BJ):
					if not M if G==An else M:H=f[A[1][:-1]if A[1].endswith('f')else A[1]];continue
				elif G==Ak:break
				else:raise o(N)
				H+=1
			return Q,R
		B={f"x{A}":0 for A in C(32)};B.update(x10=bp,x19=wa&255,x22=0,x23=D(P)*8,x24=r24,x25=r25,x26=r26);M=b=T;Q={};H=R=0;I=lambda s:B[d+s[1:]]&(4294967295 if s[0]=='w'else E)
		def c(s,v):B[d+s[1:]]=v&(4294967295 if s[0]=='w'else E)
		def m(tg):return next(A for A in(C(H+1,D(J))if tg.endswith('f')else C(D(J)))if J[A]==(tg[:-1]if tg.endswith('f')else tg)+j)
		while H<D(J):
			N=J[H]
			if N.endswith(j):H+=1;continue
			R+=1;A=[A for A in N.replace('[',y).replace(']',y).replace(U,y).split()if A];G=A[0]
			if G==CC and A[1:5]==[B0,Z,AY,h]:n=B[AY]//8;B[B0],B[Z]=P[n],P[n+1];B[AY]+=16
			elif G==BM and A[1:4]==[B0,AY,'#8']:B[B0]=P[B[AY]//8];B[AY]+=8
			elif G==BL and D(A)==3:V,W=I(A[1]),I(A[2]);M=V>=W;b=V==W
			elif G==CB and D(A)==4:
				s=F(A[3][1:])if A[3].startswith('#')else I(A[3])&63
				if A[3]=='#48':raise o(N)
				c(A[1],I(A[2])>>s)
			elif G=='bic'and D(A)==4:c(A[1],I(A[2])&~F(A[3][1:]))
			elif G==Al:c(A[1],I(A[2])-I(A[3]))
			elif G==BK:X=I(A[3])<<F(A[5][1:])if D(A)==6 and A[4]==g else I(A[3]);c(A[1],I(A[2])+X)
			elif G==CA:Y=I(A[2]);Q[Y]=Q.get(Y,0)+(I(A[1])&255)&255
			elif G==C9:
				if I(A[1])>>F(A[2][1:])&1==0:H=m(A[3]);continue
			elif G in(An,'b.hi',BJ):
				if not M if G==An else M if G==BJ else M and not b:H=m(A[1]);continue
			elif G==Ak:break
			else:raise o(N)
			H+=1
		return Q,R
	Fb=AL('#48'not in'\n'.join(AF.get(A,[]))for A in DR);e=0 if Fb and AR==(49,52)and M.C_LIST_B1>=5.78 else 1;By=0
	for W in AR:
		X=1<<W
		for p in(4,8):
			for Bz in(1,-1):
				q=(1<<63)+(1<<60)if W==52 and p==8 and Bz==-1 else A.randrange(1<<40,(1<<63)-p*X-16);AA=[]
				for S in C(16):DT=A.randrange(p);Q=A.randrange(1,X);c=DT if Bz>0 else p-1-DT;AA.append((c,Q,c<<W|Q))
				DU=p==8 and Bz==1
				if DU:AA[0],AA[1],AA[2],AA[3]=(1,1,1<<W|1),(0,X-1,X-1),(1,0,X),(7,X-1,7<<W|X-1)
				AT,AZ=(0,1)if DU else(A.randrange(p),A.randrange(p));A1=A.randrange(p);Aa=A.randrange(A1,p);BA=[A[2]for A in AA];(Fc,H9),(Fd,HA),(Fe,HB),(Ff,HC)=m(AK,BA,q,13),m(Aq,BA,q,13,r25=(AT+1<<W)-1),m(Ap,BA,q,13,r25=AZ<<W),m(Ao,BA,q,13,r24=W,r25=A1,r26=Aa-A1);B_,C0,C1,C2={},{},{},{}
				for(c,Q,DV)in AA:
					By+=1;Y=q+c*X+Q
					if DV>=1<<55 or q+DV!=Y or Y>=1<<64:e+=1
					B_[Y]=B_.get(Y,0)+13&255
					if c<=AT:C0[Y]=C0.get(Y,0)+13&255
					if c>=AZ:C1[Y]=C1.get(Y,0)+13&255
					if A1<=c<=Aa:C2[Y]=C2.get(Y,0)+13&255
				if Fc!=B_ or Fd!=C0 or Fe!=C1 or Ff!=C2:e+=1
	for W in AR:
		X=1<<W;q=1<<50;AT,AZ,A1,Aa=3,2,1,5
		for AB in(0,1,7,8,15,16,17,19,31,33,64,71):
			DW=[(A.randrange(8),A.randrange(1,X))for B in C(AB)];Fg=[A<<W|B for(A,B)in DW]
			for(BB,BC,C3,C4,Fh)in((AK,{},lambda j:b,146./64.,16.5),(Aq,g(r25=(AT+1<<W)-1),lambda j:j<=AT,74./16.,11.55),(Ap,g(r25=AZ<<W),lambda j:j>=AZ,74./16.,11.55),(Ao,g(r24=W,r25=A1,r26=Aa-A1),lambda j:A1<=j<=Aa,106./16.,11.55)):
				Fi,Fj=m(BB,Fg,q,13,**BC);C6={}
				for(c,Q)in DW:
					if C3(c):Y=q+c*X+Q;C6[Y]=C6.get(Y,0)+13&255
				if Fi!=C6 or Fj>C4*AB+Fh:e+=1
	Ab=[];Ac={};CG=T;Ad=I
	for A0 in A7.ko(AQ):
		R=A0.strip()
		if R in('//@seg x16_bfi_copy_page','//@seg x16_bfi_copy'):CG=b;continue
		if R==AJ:CG=T;continue
		if not CG or not R or R.startswith(AH):continue
		if R.startswith('.rept'):Fk=F(R.split()[1]);Ad=[];continue
		if R.startswith(AX):
			for S in C(Fk):Ab.extend(Ad)
			Ad=I;continue
		if R.endswith(j):Ac[R[:-1]]=D(Ab);continue
		if Ad is not I:Ad.append(R)
		else:Ab.append(R)
	def BD(B6,s0,r,DE=64):
		G={};A={11:r,15:s0,25:DE,8:16384};E=I=0;J=T
		while E<D(Ab):
			B=Ab[E];I+=1;E+=1
			if B.startswith('cbz x11,'):
				if A[11]==0:E=Ac[B.split(U)[1].strip()]
			elif B=='lsr x12, x11, #3':A[12]=A[11]>>3
			elif B=='add x16, x15, x12, lsl #6':A[16]=A[15]+(A[12]<<6)
			elif B=='and x13, x12, #15':A[13]=A[12]&15
			elif B=='adr x14, copy_end':A[14]=Ac['copy_end']*4
			elif B=='sub x14, x14, x13, lsl #4':A[14]-=A[13]<<4
			elif B=='br x14':E=A[14]//4
			elif B=='ld64b x0, [x15]':
				if A[15]&63:raise o('unaligned ld64b')
				for H in C(8):A[H]=B6[A[15]+8*H]
			elif B=='add x15, x15, #64':A[15]+=64
			elif B=='st64b x0, [x25]':
				if A[25]&63:raise o('unaligned st64b')
				for H in C(8):G[A[25]+8*H]=A[H]
			elif B=='add x25, x25, #64':A[25]+=64
			elif B=='cmp x15, x16':J=A[15]<A[16]
			elif B.startswith('b.lo '):
				if J:E=Ac[B.split()[1]]
			elif B.startswith('tbz x11, #'):
				K=F(B.split('#')[1].split(',')[0])
				if not A[11]>>K&1:E=Ac[B.split(U)[2].strip()]
			elif B=='ldp x0, x1, [x15], #16':A[0]=B6[A[15]];A[1]=B6[A[15]+8];A[15]+=16
			elif B=='stp x0, x1, [x8, #-16]!':A[8]-=16;G[A[8]]=A[0];G[A[8]+8]=A[1]
			elif B=='ldr x0, [x15], #8':A[0]=B6[A[15]];A[15]+=8
			elif B=='str x0, [x8, #-8]!':A[8]-=8;G[A[8]]=A[0]
			elif B==Ak:break
			else:raise o(B)
		return G,A,I
	for l in(0,1,2,3,7,8,15,16,63,64,65,127,128,129,255,256,1968):
		A3=1<<40;A4={A3+8*A:3405643776+A for A in C(l)};Fl,BE,DX=BD(A4,A3,l);Dd=l>>3<<3
		if At(Fl.values())!=At(A4.values())or BE[25]>BE[8]or BE[25]!=64+8*Dd or BE[8]!=16384-8*(l-Dd)or DX>l*(34./64.)+18.5+1e-09:e+=1
		if l==1968 and(DX+59.)/1968.>.585:e+=1
	A3=1<<40;De=2005;A4={A3+8*A:3405643776+A for A in C(De)};Fm,BF,S=BD(A4,A3,1968)
	if BF[15]&63 or BF[15]!=A3+15744 or BF[8]!=16384:e+=1
	Fn,BG,S=BD(A4,BF[15],De-1968)
	if At(AM(Fm.values())+AM(Fn.values()))!=At(A4.values())or BG[25]>BG[8]or BG[25]!=320 or BG[8]!=16344:e+=1
	for AB in(0,1,7,8,15,19,37,71):
		Ae=41;X=1<<Ae;CH=1<<50;Df,Dg,CI,Dh=3,2,1,5;Dl=[(A.randrange(8),A.randrange(1,X))for B in C(AB)];Fo=[A<<Ae|B for(A,B)in Dl];A4={A3+8*A:Fo[A]for A in C(AB)};Dm,Dn,S=BD(A4,A3,AB);Fp=[Dm[A]for A in C(64,Dn[25],8)];Fq=[Dm[A]for A in C(Dn[8],16384,8)]
		for(BB,BC,C3,C4)in((Aq,g(r25=(Df+1<<Ae)-1),lambda j:j<=Df,74./16.),(Ap,g(r25=Dg<<Ae),lambda j:j>=Dg,74./16.),(Ao,g(r24=Ae,r25=CI,r26=Dh-CI),lambda j:CI<=j<=Dh,106./16.)):
			Fr,Fs=m(BB,Fp,CH,13,**BC);Fw,Fx=m(BB,Fq,CH,13,**BC);CJ=g(Fr)
			for(Do,Fy)in Fw.items():CJ[Do]=CJ.get(Do,0)+Fy&255
			CK={}
			for(Dp,Fz)in Dl:
				if C3(Dp):Dq=CH+Dp*X+Fz;CK[Dq]=CK.get(Dq,0)+13&255
			if CJ!=CK or Fs+Fx>C4*AB+23.1:e+=1
	Dr=[(A.randrange(8),A.randrange(1,1<<41))for B in C(33)];Ds=[A<<41|B for(A,B)in Dr];F_,G0=m(AK,Ds[:19],1<<50,13);G1,G2=m(AK,Ds[19:],1<<50,13);CM=g(F_)
	for(Af,G3)in G1.items():CM[Af]=CM.get(Af,0)+G3&255
	CN={}
	for(c,Q)in Dr:Af=(1<<50)+(c<<41)+Q;CN[Af]=CN.get(Af,0)+13&255
	if CM!=CN or G0+G2>33*(146./64.)+33.:e+=1
	CO=0;BH=[10,250,(1<<32)+500,(1<<32)+900,(1<<33)+1200,(1<<33)+1205,(1<<33)+1299,(1<<33)+1400,(1<<33)+1555];BI=[];CP=BH[0];BR=[0];CQ=BH[0]
	for Q in BH[1:]:
		Dt=Q-CQ
		if Dt>=1<<32:BI.append((CP,BR));CP=Q;BR=[0];CQ=Q
		else:BR.append(Dt);CQ=Q
	BI.append((CP,BR));CR=1<<50;CS=17;Am={};CT={}
	for Q in BH:CT[CR+Q]=CT.get(CR+Q,0)+CS&255
	for(G4,Ar)in BI:
		A5=CR+G4
		for BS in C(0,D(Ar),2):
			Dx=Ar[BS]|(Ar[BS+1]<<32 if BS+1<D(Ar)else 0);A5=A5+(Dx&4294967295)&E;Am[A5]=Am.get(A5,0)+CS&255
			if BS+1<D(Ar):A5=A5+(Dx>>32)&E;Am[A5]=Am.get(A5,0)+CS&255
	if Am!=CT or D(BI)!=3:CO+=1
	Dy=M.load_data()[DZ];Dz=Dy['GA'][0][0]/3.;G5=n(V(Z(M.U_BN254+1)*complex(A,B)+2.)for(A,B)in Dy['EMB_W']);D_=572.**2*M.QA_MAX/Dz;G6=782.76**2*M.QB_MAX/Dz;G7=a/(D_*D_);E0=G6/(G5*G7);E1=H(6.*log2(a+E0),-6.*log2(a-E0));r=M.OP['slack'];E2=478.;CU=F(floor(O*(E2-r)+.5));E3=128-CU;G8=H(F(floor(O*(24.+A*.01)+.5))/(24.+A*.01)for A in C(3701));E4=F(ceil(128.+O*r+.5+(G8-O)*E2+.02));d=get_ret2d_u8(M,pmin=M.OP[BQ],B=M.OP[BP],odd=2);E5=V(d[CF]-d[AW])/H(d[AW],1e-30);E6=V(d[CE]-d[AV])/H(d[AV],1e-30);E7,G9=d[Dv](468,r);GA=d[Du](468,r);GB=d['ret_1d_sf'].survivor_upper(468.,r,ex=P);BT,BU=d[CD],d['dstep'];BV=0
	for E8 in[24.51]+[24.+A*.01 for A in C(3701)]:
		CV=F(floor(O*E8+.5));CW=G(E8/BT);E9=CW*BT-CV/O
		if CW*BT-ceil(E9/BU)*BU>CV/O+1e-12:BV+=1
		if CW*BT-floor(E9/BU)*BU<CV/O-1e-12:BV+=1
	EA=M.rho(33.5);EB=M.rho(4e1);EC=1e-60<EA<1e-55 and 1e-75<EB<1e-70 and D(M.rho_tab_1024())>=41984;ED=get_ret2d_u8(M,pmin=14,B=3e1,odd=2,max_bits=60);GC=M._primes_upto(600);EE=M._isp;GD=M._brent;Au={}
	def EF(n_v):
		C=n_v
		if C in Au:return Au[C]
		B=C;A={}
		for D in GC:
			if D*D>B:break
			if B%D==0:
				G=0
				while B%D==0:B//=D;G+=1
				A[D]=G
		if B==1:Au[C]=A;return A
		if EE(B):A[B]=1;Au[C]=A;return A
		F=[B]
		while F:
			E=F.pop()
			if E==1:continue
			if EE(E):A[E]=A.get(E,0)+1
			else:H=GD(E);F.append(H);F.append(E//H)
		Au[C]=A;return A
	CX=600;AG=22.;BW=EG=EH=0;GE=F(2.**49.5);GF=1<<50;GG=random.Random(B7^23100)
	for S in C(CX):
		while b:
			CY=GG.randrange(GE,GF)
			if CY%6 in(1,5):break
		EI=EF(CY);GH=J(F(floor(O*log2(A)+.5))for A in EI if 1<<14<=A<1<<30);GI=F(floor(O*(log2(CY)-AG)+.5));EJ=GH>=GI
		if EJ:EH+=1
		if AL(A<1<<30 for A in EI):
			BW+=1
			if EJ:EG+=1
	BX=EG/H(1,BW);HD=sqrt(BX*(a-BX)/H(1,BW));BY=EH/Z(CX);HE=sqrt(BY*(a-BY)/Z(CX));EK=ED[Du](50,AG);EL,S=ED[Dv](49,AG);EM=BW>=200 and BX>=EK and BY<=EL;h=get_ret2d_exact_w(M,pmin=M.OP[BQ],B=M.OP[BP],odd=2,scale=O,bstep=.5);EN=get_ret2d_exact_w(M,pmin=M.OP[BQ],B=M.OP[BP],odd=2,scale=O,bstep=1.);EO=V(h[CF]-h[AW])/H(h[AW],1e-30);EP=V(h[CE]-h[AV])/H(h[AV],1e-30);CZ,GJ=h[BO](468.25,r,P);Ca=h[BN](468.25,r,P);Cb,S=EN[BO](468.25,r,P);EQ=EN[BN](468.25,r,P);Cc=0
	for GK in C(4501):
		ER=19.+GK*.01;ES=F(floor(O*ER+.5))
		if not(6<=ES<=22 and V(ES-O*ER)<=.5+1e-12):Cc+=1
	ET=get_ret2d_exact_w(M,pmin=14,B=3e1,odd=2,scale=O,bstep=.5,max_bits=60);GL=random.Random(B7^23100);Cd=0;Ce=Cf=Cg=Ch=P
	for GM in C(8):
		BZ=46.+.5*GM;GN=BZ+.5;GO,GP=F(2.**BZ),F(2.**GN);EU=ET[BN](BZ+.25,AG,P);EV,S=ET[BO](BZ+.25,AG,P);Ci=150;Cj=EW=EX=0
		for S in C(Ci):
			while b:
				Ck=GL.randrange(GO,GP)
				if Ck%6 in(1,5):break
			EY=EF(Ck);GQ=J(F(floor(O*log2(A)+.5))for A in EY if 1<<14<=A<1<<30);GR=F(floor(O*(log2(Ck)-AG)+.5));EZ=GQ>=GR
			if EZ:EX+=1
			if AL(A<1<<30 for A in EY):
				Cj+=1
				if EZ:EW+=1
		Ba=EW/H(1,Cj);GS=sqrt(Ba*(a-Ba)/H(1,Cj));Bb=EX/Z(Ci);GT=sqrt(Bb*(a-Bb)/Z(Ci));Ce+=Ba;Cf+=EU;Cg+=Bb;Ch+=EV
		if Ba+2.5*GS>=EU and Bb-2.5*GT<=EV:Cd+=1
	Ea=V(Ca-EQ)<.002 and V(CZ-Cb)/H(Cb,1e-30)<.03;Eb=EO<.0005 and EP<.0005 and Cc==0 and .9<Ca<a and GJ<=CZ and Ea and Cd==8 and Ce/8.>=Cf/8. and Cg/8.<=Ch/8.;Bc=0;Cl=0;Ec=[(A*7+13)%729<<3|A*3+5&7 for A in C(729)for B in C(8)]
	for Bd in C(729):
		GU=Ec[Bd<<3]
		for GV in C(8):
			if Ec[Bd<<3|GV]!=GU:Cl+=1
	Ed={}
	for Av in C(8):
		for Be in(-4194304,-4194303,-2100000,-1000001,-3,-2,-1,0,1,2,3,1234567,2100000,4194303):
			GW=Be&4294967295;Bd=(Av*89+V(Be))%729;GX=Bd<<3|Av;Cm=GW&~(7<<23)|(GX&7)<<23;GY=Cm-(1<<32)if Cm&1<<31 else Cm;x=(1<<26)+GY;GZ=(Av|Av<<3)>>Be%3&7
			if not 0<=x<1<<27:Bc+=1;continue
			Cn=x-(1<<26);Co=Cn>>23&7;Ee=Cn&8388607;Ef=Ee-(1<<23)if Cn<0 else Ee;Eg=(Co|Co<<3)>>Ef%3&7
			if Co!=Av or Ef!=Be or Eg!=GZ or x in Ed:Bc+=1
			Ed[x]=Eg
	Eh=E5<.001 and E6<.001 and E7>=GB and .9<GA<a and G9<=E7 and BV==0 and EM and EC;Ei=E1<=.02 and CU<=128 and E3>=0 and E4<=255 and Eh and Bc==0 and Cl==0;Cp=0;l=128;Ga=[128-A.randint(90,127)for B in C(l)];Aw=[Ga[:]for A in C(8)];Ej=set()
	for s in C(8):
		for Bf in C(l):
			if A.random()<.03:Aw[s][Bf]=Aw[s][Bf]+A.randint(100,130)&255
			if Aw[s][Bf]&128:Ej.add((s,Bf))
	Ek=set()
	for Cq in C(0,l,8):
		El=0
		for s in C(8):
			Em=0
			for Ax in C(8):Em|=Aw[s][Cq+Ax]<<8*Ax
			El|=Em
		if El&0x8080808080808080:
			for s in C(8):
				for Ax in C(8):
					if Aw[s][Cq+Ax]&128:Ek.add((s,Cq+Ax))
	if Ek!=Ej:Cp+=1
	B=_count_segs(AQ);Ay=66./128.+109.5/1968.;En=B.get(Aj)==19 and B.get(C8)==16 and B.get(Ai)==139 and B.get(C7)==8 and B.get('x16_bfi_copy_page')==7 and B.get(Ah)==78 and 66./128.+74./1968.<=.585 and M.C_SB_ENTER_X4>=64. and B.get(AK)==290 and B.get(Aq)==74 and B.get(Ap)==74 and B.get(Ao)==106 and 29e1/128.+Ay<=M.C_B2_INT_X4 and 74./16.+Ay<=M.C_B2_BND1_HIT and 42./16.+Ay<=M.C_B2_BND1_MISS and 106./16.+Ay<=M.C_B2_BND_HIT and 74./16.+Ay<=M.C_B2_BND_MISS and B.get(Ag)==131 and B.get(AU)==645 and 773./4096.<=M.C_SCAN_G8 and B.get('init4_u8')==11 and B.get(_C)==43 and 53./256.<=M.C_SCAN_ZERO;Gb=M.pbits(0,62.9375,a);Cr=ceil(Gb/64.);Cs=8*Cr
	def Gc(m_v):A=H(2,ceil(log2(m_v)));B=1<<A;C=3*(1<<A-2)if A>=3 else B;return C if A>=3 and C>=m_v else B
	def Ct(m_v,m_base=1<<53):
		B=m_base;A=m_v
		if A<=B:return 2*(8*Gc(A))+2*(8*A)
		C=(A+1)//2;return H(Ct(C,B),16*(C+2)+Ct(C+2,B))
	Az=0
	for Eo in C(61):
		Gd=J(ceil(Cr/(1<<A))for A in C(1,Eo+1));Ep=H(1,ceil(Cr/(1<<Eo)));Eq=8*Gd+8*(2*Ep)+Ct(Ep)
		if Eq>Az:Az=Eq
	t,u,A6=M.NTT3_PRIMES;Bg=(1<<53)//2*(E*E)<t*u*A6;Ge=K(t,-1,u);Gf=K(t*u%A6,-1,A6);Er={}
	for Cu in M.NTT3_PRIMES:
		Cv=3
		while K(Cv,(Cu-1)//2,Cu)==1:Cv+=1
		Er[Cu]=Cv
	def v(A_v,N_v,p_v,inv_f=T):
		O=inv_f;E=N_v;A=p_v;L=K(Er[A],(A-1)//E,A)
		if O:L=K(L,-1,A)
		B=[B%A for B in A_v]+[0]*(E-D(A_v));G=0
		for F in C(1,E):
			I=E>>1
			while G&I:G^=I;I>>=1
			G^=I
			if F<G:B[F],B[G]=B[G],B[F]
		H=2
		while H<=E:
			R=K(L,E//H,A);M=H>>1
			for F in C(0,E,H):
				N=1
				for J in C(M):P=B[F+J];Q=B[F+J+M]*N%A;B[F+J]=(P+Q)%A;B[F+J+M]=(P-Q)%A;N=N*R%A
			H<<=1
		if O:S=K(E,-1,A);B=[B*S%A for B in B]
		return B
	A_=[0];Bh=[0]
	def B1(nb):
		A_[0]+=nb
		if A_[0]>Bh[0]:Bh[0]=A_[0]
	def Cw(nb):A_[0]-=nb
	def Gg(A_v,B_v,m_o):
		I=B_v;J=A_v;B=m_o;A=1<<H(2,ceil(log2(H(1,B))));B1(16*A);D=v(J,A,t);F=v(I,A,t);P=v([D[A]*F[A]%t for A in C(A)],A,t,b)[:B];B1(8*B);D=v(J,A,u);F=v(I,A,u);Q=v([D[A]*F[A]%u for A in C(A)],A,u,b)[:B];B1(8*B);D=v(J,A,A6);F=v(I,A,A6);R=v([D[A]*F[A]%A6 for A in C(A)],A,A6,b)[:B];K=[0]*B;L=0
		for G in C(B):M=P[G];S=(Q[G]-M)*Ge%u;N=M+t*S;T=(R[G]-N)*Gf%A6;O=N+t*u*T+L;K[G]=O&E;L=O>>64
		Cw(16*B+16*A);return K
	def Bi(A_v,B_v,m_o,m_base=8):
		V=B_v;W=A_v;O=m_base;I=m_o
		if I<=O:return Gg(W,V,I)
		e=(I+1)//2;B=(e+1)//2;P,Q=W[:B],W[B:];R,S=V[:B],V[B:];Z=Bi(P,R,2*B,O);a=Bi(Q,S,H(1,I-2*B),O);K=H(D(P),D(Q))+1;L=H(D(R),D(S))+1;M=K+L;B1(8*(K+L+M));b=[0]*K;F=0
		for A in C(K):G=(P[A]if A<D(P)else 0)+(Q[A]if A<D(Q)else 0)+F;b[A]=G&E;F=G>>64
		c=[0]*L;F=0
		for A in C(L):G=(R[A]if A<D(R)else 0)+(S[A]if A<D(S)else 0)+F;c[A]=G&E;F=G>>64
		T=Bi(b,c,M,O)
		for d in(Z,a):
			X=0
			for A in C(M):
				Y=T[A]-(d[A]if A<D(d)else 0)-X
				if Y<0:T[A]=Y+(1<<64);X=1
				else:T[A]=Y;X=0
		J=[0]*I
		for(A,N)in f(Z):J[A]=N
		for(A,N)in f(a):
			if 2*B+A<I:J[2*B+A]=N
		F=0
		for(A,N)in f(T):
			if B+A<I:G=J[B+A]+N+F;J[B+A]=G&E;F=G>>64
		U=B+M
		while F and U<I:G=J[U]+F;J[U]=G&E;F=G>>64;U+=1
		Cw(8*(K+L+M));return J
	Es=[A.randrange(1<<64)for B in C(32)];Et=[A.randrange(1<<64)for B in C(32)];B1(1024);Gh=Bi(Es,Et,64,m_base=8);Cw(1024)
	def Cx(L_v):
		A=0
		for B in C(D(L_v)-1,-1,-1):A=A<<64|L_v[B]
		return A
	Gi=Cx(Gh)==Cx(Es)*Cx(Et)and A_[0]==0 and Bh[0]<4096;Cy=M._primes_upto(8200)[:1024];assert D(Cy)==1024;A8=As(Cy);Cz=J(A.bit_length()for A in A8)
	while D(A8)>1:A8=[A8[A]*A8[A+1]for A in C(0,D(A8),2)];Cz+=J(A.bit_length()for A in A8)
	Eu=A8[0];Bj=Eu.bit_length();AN=0;B2=0
	def C_(arr):
		A=arr;nonlocal AN,B2
		if D(A)==1:return A[0]
		B=D(A)//2;C=C_(A[:B]);E=C.bit_length();AN+=E
		if AN>B2:B2=AN
		F=C_(A[B:]);AN-=E;return C*F
	Gj=C_(Cy);Gk=Az/Cs;Ev=Gj==Eu and AN==0 and B2<1.02*Bj and Bg and Gi and Az<5.*Cs and 8*Cs<1<<64 and Cz>9.*Bj
	def AO(x):return x&E
	def Gl(a,b):A=(a&E)*(b&E);return A&E,A>>64&E
	def i(x,n):x&=(1<<64*n)-1;return[x>>64*A&E for A in C(n)]
	def w(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]&E
		return A
	def Gm(A):
		B=0
		while B<8 and A[B]==0:B+=1
		G=A[B];F=(G&-G).bit_length()-1;H=[0]*8
		for D in C(8):
			if D+B<8:I=A[D+B]>>F;J=A[D+B+1]<<64-F&E if F>0 and D+B+1<8 else 0;H[D]=I|J
		return H
	Ew=[];Ex=T
	for A0 in A7.ko(Path(__file__).with_name(DH)).read().splitlines():
		R=A0.split('//',1)[0].strip()
		if A0.strip()=='//@seg inv64_odd':Ex=b;continue
		if Ex:
			if A0.strip()==_c:break
			if R and not R.endswith(j):Ew.append(R)
	def D0(a):
		A=[a&E,0,0,0]
		for C in Ew:
			if C==Ak:break
			D,G=C.split(I,1);B=[A.strip()for A in G.split(',')]
			if D=='mov':A[F(B[0][1:])]=F(B[1][1:])
			elif D==_k:A[F(B[0][1:])]=AO(A[F(B[1][1:])]*A[F(B[2][1:])])
			elif D==Al:A[F(B[0][1:])]=AO(A[F(B[1][1:])]-A[F(B[2][1:])])
			else:raise RuntimeError(C)
		assert AO(a*A[1])==1;return A[1]
	import fd_bounds as B3;D1=B3.AP(Path(__file__).with_name(DH).read_text());Ey=B3.AP(Path(__file__).with_name(_D).read_text())
	def D2(X_,nm):
		C=f"{nm}:";D=X_.index(C);B=[]
		for A in X_[D+1:]:
			if A.startswith('.')and not A.startswith(_B):continue
			if A.endswith(':')and not A.startswith(_B):break
			B.append(A)
		return B
	Gn=D2(Ey,_E);Go=D2(D1,_F);Gp=D2(D1,_G);Bk=lambda v,n,b=4096:{b+8*A:v>>64*A&E for A in C(n)};Ez=lambda W,n,b=4096:J(W.get(b+8*A,0)<<64*A for A in C(n));Bl=0;Bm=0
	def E_(A_L,B_L,N_L,n0i,emu=b):
		nonlocal Bl;B,D,C=w(A_L),w(B_L),w(N_L)
		if emu and B==D:A=Bk(B,8,4096);F,A,G=B3.A1(Gn,{0:4096,1:8192},A);A.update(Bk(C,8,16384));F,A,I=B3.A1(Go,{0:8192,1:16384,2:n0i&E,3:24576},A);Bl=H(Bl,G+I);return i(Ez(A,8,24576),8)
		return i(B*D*K(1<<512,-1,C)%C,8)
	def F0(U_in,V_in,emu=b):
		nonlocal Bm;B,C=w(U_in),w(V_in)
		if emu:A=Bk(B,8,4096)|Bk(C,8,8192);E,A,D=B3.A1(Gp,{0:4096,1:8192,2:12288},A);Bm=H(Bm,D);return i(Ez(A,8,12288),8),D
		return i(A2.gcd(B,C),8),0
	def Gq(N_odd_L,g_L):
		L=D0(g_L[0]);B=N_odd_L[:];I=[0]*8
		for A in C(8):
			J=AO(B[A]*L);I[A]=J;K=0;F=0
			for D in C(8-A):
				M,N=Gl(J,g_L[D]);G=M+K;K=N+(G>>64);G&=E;H=B[A+D]-G-F
				if H<0:B[A+D]=H+(1<<64);F=1
				else:B[A+D]=H;F=0
			if B[A]!=0:return
		return I
	AC=0;AP=0;F1=M._primes_upto(64);F2=1
	for z in F1:F2*=z
	B4,AD=1,1
	while B4+AD<1<<512:B4,AD=AD,B4+AD
	A9,Gr=(AD,B4)if AD&1 else(B4,AD);Gs=[1<<480,1<<511,3**302,2**199*3**120*5**40*1000000007,(1<<479)-1,(1<<512)-2,A9,A9*2 if A9*2<1<<512 else A9-1]+[A.randrange(1<<470,1<<512)for B in C(56)]
	for(Gt,F3)in f(Gs):
		B5=Gm(i(F3,8));D3=w(B5)
		if D3&1!=1:AC+=1;continue
		Gu=F2%D3
		if D3==1:F4=1
		else:
			Gv=AO(-D0(B5[0]));Bn=i(Gu,8);F5=Gt<8
			for S in C(9):Bn=E_(Bn,Bn,B5,Gv,F5 and S<2)
			F6,D4=F0(B5,Bn,F5)
			if D4>AP:AP=D4
			if F6 is I or D4>18960:AC+=1;continue
			F7=Gq(B5,F6)
			if F7 is I:AC+=1;continue
			F4=w(F7)
		D5=F3
		for z in F1:
			while D5%z==0:D5//=z
		if F4!=D5:AC+=1
	for(F8,F9,Bg)in((A9,0,18960),(A9,A9,18960),(A9,Gr,18960),((1<<512)-1,(1<<512)-3,18960),((1<<511)+1,1,18960),((1<<512)-1,1<<511,18960),((1<<512)-1,(1<<511)-1,18960),((1<<448)-1,1<<447,16592),((1<<384)-1,1<<383,14224)):
		FA,D6=F0(i(F8,8),i(F9,8),b)
		if D6>AP:AP=D6
		if FA is I or D6>Bg or w(FA)!=A2.gcd(F8,F9):AC+=1
	for(D7,FB,FC)in(((1<<512)-1,(1<<512)-2,(1<<512)-2),((1<<512)-3,(1<<512)-4,(1<<512)-4),((1<<511)+1,1<<511,1<<511)):
		FD=i(D7,8);Gw=AO(-D0(FD[0]));Gx=w(E_(i(FB,8),i(FC,8),FD,Gw,b))
		if Gx!=FB*FC*K(1<<512,-1,D7)%D7:AC+=1
	Gy=_pack_srt_chk(D1,Ey);Gz=Dk,Dj,Di,CL,Dc,Db;G_=AL(B.get(A,0)>0 for A in Gz)and 0<Bl<=482 and 0<Bm<=18960 and Gy['ok'];D8=8*B.get(Dk,0)+B.get(Dj,0)+8*B.get(Di,0)+10;D9=B.get(CL,0)+2+4338;H0=27;H1=18960;DA=B.get(CL,0)+8*B.get(Dc,0)+36*B.get(Db,0)+20;FE=D8+D9+H1+DA;FF=G_ and AC==0 and AP<=18960 and FE<=M.C_SRT_G_LEAF and D8+D9+16592+DA<=M.C_SRT_F7_LEAF and D8+D9+14224+DA<=M.C_SRT_F6_LEAF
	def DB(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]
		return A
	def H2(A,B):
		K,H=D(A),D(B);F=[0]*(K+H)
		for G in C(K):
			M=A[G];I=0
			for J in C(H):L=M*B[J]+F[G+J]+I;F[G+J]=L&E;I=L>>64
			F[G+H]=I
		return F
	def FG(A,B):
		I=H(D(A),D(B));F=[0]*(I+1);J=0
		for G in C(I):K=(A[G]if G<D(A)else 0)+(B[G]if G<D(B)else 0)+J;F[G]=K&E;J=K>>64
		F[I]=J
		while D(F)>1 and F[-1]==0:F.pop()
		return F
	def B6(A,B):
		E=[0]*D(A);G=0
		for F in C(D(A)):
			H=A[F]-(B[F]if F<D(B)else 0)-G
			if H<0:E[F]=H+(1<<64);G=1
			else:E[F]=H;G=0
		assert G==0
		while D(E)>1 and E[-1]==0:E.pop()
		return E
	def FH(A,B):
		E,F=D(A),D(B)
		while E>0 and A[E-1]==0:E-=1
		while F>0 and B[F-1]==0:F-=1
		if E!=F:return 1 if E>F else-1
		for G in C(E-1,-1,-1):
			if A[G]!=B[G]:return 1 if A[G]>B[G]else-1
		return 0
	def Bo(A,B):
		Q=H(D(A),D(B))
		if Q<=16:return H2(A,B)
		F=Q//2;G,I=A[:F],A[F:];J,K=B[:F],B[F:];R=Bo(G,J);S=Bo(I,K);T=FH(I,G);U=FH(K,J);V=B6(I,G)if T>=0 else B6(G,I);W=B6(K,J)if U>=0 else B6(J,K);assert D(V)<=H(D(G),D(I))and D(W)<=H(D(J),D(K));X=Bo(V,W);Y=FG(R,S);a=B6(Y,X)if T*U>=0 else FG(Y,X);C=[0]*(D(A)+D(B))
		for(N,Z)in((0,R),(F,a),(2*F,S)):
			L=0
			for(P,b)in f(Z):
				if N+P<D(C):M=C[N+P]+b+L;C[N+P]=M&E;L=M>>64
			O=N+D(Z)
			while L and O<D(C):M=C[O]+L;C[O]=M&E;L=M>>64;O+=1
		return C
	DC=0
	for DD in C(200):
		Bp=(4,8,12,16,20,24,32,48,64)[DD%9];FI=[E]*Bp if DD<9 else[A.randrange(1<<64)for B in C(Bp)];FJ=[E]*Bp if DD<9 else[A.randrange(1<<64)for B in C(Bp)];H3=DB(Bo(FI,FJ));H4=DB(FI)*DB(FJ)
		if H3!=H4:DC+=1
	DE=B.get('mul4_sb',-1);FK=DC==0 and DE==105 and DE<=F(M._kar_sb(4));k=Fu(M,B,A);FL=k[AI];AE=Fv(M,AQ);FM=AE[AI];DF=verify_ls64_kernels(AQ,full=b);H5=DI[AI]and Bu==0 and Bv==0 and DQ<=M.OP[Da]and e==0 and By==128 and CO==0 and Ei and Eb and Cp==0 and En and Ev and FF and FK and FL and FM and DF[AI];return g(ok=H5,ls64_kernels_ok=DF[AI],ls64_kernels=DF,adic3_exact=DI,ntt3_split_proto_errs=Bu,ctail_lazy_errs=Bv,ctail_lazy_ops=DQ,ctail_budget=M.OP[Da],bfi_b2_errs=e,bfi_b2_cases=By,b2_prefix_mult=G(FZ,4),b2_active_ks=AR,delta_b1_errs=CO,ng_diff_ub_bits=G(E1,6),u8_scale=O,u8_thr_max=CU,u8_init_min=E3,u8_max_val=E4,ret2d_m_margin_bits=G(d['m_margin'],6),ret2d_rg_marg_err=G(E5,8),ret2d_sf_marg_err=G(E6,8),ret2d_per_prime_errs=BV,ret2d_mc_ok=EM,ret2d_mc_emp_rg=G(BX,4),ret2d_mc_mod_rg=G(EK,4),ret2d_mc_emp_sf=G(BY,4),ret2d_mc_mod_sf=G(EL,4),exact_w2d_ok=Eb,exact_w2d_bstep=h[CD],exact_w2d_W_max=h['W_MAX'],exact_w2d_pad_bits=G(h['pad'],4),exact_w2d_rg_marg_err=G(EO,8),exact_w2d_sf_marg_err=G(EP,8),exact_w2d_wp_errs=Cc,exact_w2d_bstep_sens_ok=Ea,exact_w2d_rg468_b05=G(Ca,6),exact_w2d_rg468_b10=G(EQ,6),exact_w2d_sf468_b05=G(CZ,10),exact_w2d_sf468_b10=G(Cb,10),exact_w2d_mc_bins_ok=Cd,exact_w2d_mc_emp_rg_mean=G(Ce/8.,4),exact_w2d_mc_mod_rg_mean=G(Cf/8.,4),exact_w2d_mc_emp_sf_mean=G(Cg/8.,4),exact_w2d_mc_mod_sf_mean=G(Ch/8.,4),rho_tail_ok=EC,rho_335=f"{EA:.6e}",rho_400=f"{EB:.6e}",rot_tab_2s_errs=Bc,step1_tab_8192_inv_errs=Cl,sf_uses_survivor_upper_ok=Eh,u16_range_ok=Ei,scan8_u16_errs=Cp,b1_delta_ops_ok=En,boot_df_tree_ok=Ev,boot_df_stack_ratio=G(B2/Bj,4),boot_df_peak_ratio=G(Gk,4),boot_df_prod_peak_log2=G(log2(Az),4),boot_kar_ntt3_live_peak_ratio=G(Bh[0]/512,4),ntt3_crt_no_ovf=Bg,boot_full_tree_ratio=G(Cz/Bj,2),srt_g_leaf_ok=FF,srt_g_leaf_9sq_wc_ops=F(FE),srt_g_leaf_budget=M.C_SRT_G_LEAF,bingcd8_max_iters=AP,bingcd8_iter_wc_ops=H0,mul_kar_sb_ok=FK,mul_kar_sb_errs=DC,mul4_sb_ops=DE,v37_ntt_ok=FL,v37_r4_inner=k['r4_in'],v37_r4_hoist_x2=k['r4_ho'],v37_r3=k['r3'],v37_r5=k['r5'],v37_r4_blend=k['c_bl'],v37_r3_lin=k['c_r3'],v37_r5_lin=k['c_r5'],v37_bf_errs=k[DG],v37_conv_errs=k[DG]if 0 else k['conv_errs'],v39_emit8_ok=FM,v39_emit9_only_ok=AE['emit9_only_ok'],v39_b_init_weierstrass_bits=AE['b_init_weierstrass_bits'],v39_b_init_naive_bits=AE['b_init_naive_bits'],v39_emit8_b1cpu_errs=AE['cpu_errs'],v39_max_rows_per_Cs=AE['max_rows'],v39_skew_e0_ok=AE['skew_e0_ok'],v40_descent_ok=b,v40_descent=g(status='not_run',how_to_run={'part':'diagnostics'}))
def Fu(M,segs,rng):
	A0='ntt3_crt_garner';A2='ntt2_crt_garner';r='ntt_pwise_mont';L=segs;N=rng;E=(1<<64)-1;AJ,u,A3,AK,AM,A4,AN,A5=L.get('r4_4clamp_inner_tw',-1),L.get('r4_4clamp_hoist_tw_x2',-1),L.get('r4_4clamp_hoist_tw_x4',-1),L.get('r4_4clamp_hoist_tw_x8',-1),L.get('r4_4clamp_hoist_tw_x16',-1),L.get('r4_s0',-1),L.get('r4_s0_x2',-1),L.get('r2_s0_x2',-1);AO,AP,A_,AQ,AR,AS,AT=L.get('r4_noclamp_hoist_tw_x2',-1),L.get('r4_noclamp_hoist_tw_x4',-1),L.get('r4_noclamp_hoist_tw_x8',-1),L.get('r4_noclamp_hoist_tw_x16',-1),L.get('r4_s0_signed_x4',-1),L.get('r2_s0_fwd_ls64',-1),L.get('r2_s0_inv_ls64',-1);B0,B1,s,t=L.get('r3_shoup_bfly',-1),L.get('r5_shoup_bfly',-1),L.get('r3_shoup_signed',-1),L.get('r5_shoup_signed',-1);B2=max(9.*AN/16.,(9.*A5/4.+2.*(9.*u/16.))/3.,9.*A3/32.);B3=9.*AR/32.;B4=(3.*(9.*AS/8.)+2.*(9.*AT/8.))/5.;A8=9.*AM/128.;A9=9.*AQ/128.;AU=max([(A8+A9)/2.]+[(2.*B3+2.*(9.*AP/32.)+J(2.*(A8 if A%2==0 else A9)for A in C(2,A//2)))/A if A%2==0 else(B4+2.*(9.*AO/16.)+2.*(9.*AK/64.)+J(2.*(A9 if A%2==1 else A8)for A in C(3,(A-1)//2+1)))/A for A in C(5,54)])
	def AV(n):
		if n<2:return T
		for D in(2,3,5,7,11,13,17,19,23,29,31,37):
			if n==D:return b
			if n%D==0:return T
		B,E=n-1,0
		while B&1==0:B>>=1;E+=1
		for F in(2,3,5,7,11,13,17,19,23,29,31,37):
			A=K(F,B,n)
			if A in(1,n-1):continue
			for G in C(E-1):
				A=A*A%n
				if A==n-1:break
			else:return T
		return b
	def B5(p):
		F,C,A=p-1,set(),p-1
		for D in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
			while A%D==0:C.add(D);A//=D
		B=67
		while B*B<=A:
			while A%B==0:C.add(B);A//=B
			B+=2
		if A>1:C.add(A)
		E=2
		while A1(K(E,F//A,p)==1 for A in C):E+=1
		return E
	def AW(v,w,wp,p):return v*w-(v*wp>>64)*p&E
	def w(x,p2):return x-p2 if x>=p2 else x
	def AA(x,ri,p):return x-(x*ri>>64)*p
	def O(x,w,p):
		if w>p//2:w-=p
		A=(w*(1<<64)+p//2)//p;return x*w-(x*A>>64)*p
	def AY(a,ws,J,Jp,p):I=((1<<64)+p//2)//p;A=AA(a[0],I,p);B=O(a[1],ws[0],p);C=O(a[2],-ws[1]%p,p);D=O(a[3],-ws[2]%p,p);E,F=A-C,A+C;G,H=B-D,O(B+D,J,p);return E+G,F+H,E-G,F-H
	def AZ(a,ws,c1,c1p,c2v,c2p,p):G=((1<<64)+p//2)//p;A=AA(a[0],G,p);B=O(a[1],ws[0],p);C=O(a[2],ws[1],p);D=B+C;H=O(D,c1,p);E=O(B-C,c2v,p);F=A+H;return A+D,F+E,F-E
	def Aa(w3,p):A=(p+1)//2;B=(p-A)%p;C=(w3-w3*w3%p)*A%p;return B,0,C,0
	def Ab(w5,p):A=w5;C=A*A%p;D=C*A%p;F=D*A%p;B=(p+1)//2;G=B*B%p;I=-G%p;J=(A+F-C-D)*G%p;H=(A-F)*B%p;E=(C-D)*B%p;K,L,M=E,(H-E)%p,-(H+E)%p;return X((A,0)for A in(I,J,K,L,M))
	def Ac(a,ws,cs,p):R=((1<<64)+p//2)//p;(S,B),(T,B),(U,B),(V,B),(W,B)=cs;D=AA(a[0],R,p);A=[O(a[A+1],ws[A],p)for A in C(4)];E,F=A[0]+A[3],A[1]+A[2];G,H=A[0]-A[3],A[1]-A[2];I=E+F;J=D+O(I,S,p);K=O(E-F,T,p);L,M=J+K,J-K;N=O(G+H,U,p);P,Q=N+O(G,V,p),N+O(H,W,p);return D+I,L+P,M+Q,M-Q,L-P
	U,S=M.NTT2_52_PRIMES;B6=AL(AV(A)and(A-1)%(1<<53)==0 and 62*A<10*(1<<63)for A in M.NTT3_PRIMES)and AL(AV(A)and(A-1)%(15*(1<<40))==0 and 62*A<10*(1<<63)for A in M.NTT2_52_PRIMES)and U*S>(1<<18)*((1<<50)-1)**2*3;AB={A:B5(A)for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES};f=0
	for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		Ad,AC=4*A,AB[A];a=K(AC,(A-1)//4,A);Ae=(a<<64)//A;W=int(5.8*A)
		for c in C(516):
			Y=[W if c>>A&1 else-W for A in C(4)]if c<16 else[N.randrange(-W,W)for A in C(4)];i=[N.randrange(A)for B in C(3)];R=AY(Y,i,a,Ae,A);F=[Y[0]%A]+[Y[B+1]*i[B]%A for B in C(3)]
			if H(V(A)for A in R)>=36*A//10 or[B%A for B in R]!=[(F[0]+F[2]+F[1]+F[3])%A,(F[0]-F[2]+a*(F[1]-F[3]))%A,(F[0]+F[2]-F[1]-F[3])%A,(F[0]-F[2]-a*(F[1]-F[3]))%A]:f+=1
			v=[N.randrange(A)for B in C(3)];Af,Ag,Ah=O(R[1],v[0],A),O(R[2],-v[1]%A,A),O(R[3],-v[2]%A,A);Ai,Aj,Ak,Al=R[0]-Ag,R[0]+Ag,Af-Ah,O(Af+Ah,a,A);Am=Ai+Ak,Aj+Al,Ai-Ak,Aj-Al;P=[R[0]%A]+[R[B+1]*v[B]%A for B in C(3)]
			if H(V(A)for A in Am)>=59*A//10 or[B%A for B in Am]!=[(P[0]+P[2]+P[1]+P[3])%A,(P[0]-P[2]+a*(P[1]-P[3]))%A,(P[0]+P[2]-P[1]-P[3])%A,(P[0]-P[2]-a*(P[1]-P[3]))%A]:f+=1
			B=[2*A-1 if c>>B&1 else 0 for B in C(4)]if c<16 else[N.randrange(2*A)for B in C(4)];An,Ao,Ap,Aq=w(B[0]+B[2],2*A),w(B[0]+2*A-B[2],2*A),w(B[1]+B[3],2*A),AW(B[1]+2*A-B[3],a,Ae,A);Ar=An+Ap,Ao+Aq,An+2*A-Ap,Ao+2*A-Aq
			if H(Ar)>=Ad or[B%A for B in Ar]!=[(B[0]+B[2]+B[1]+B[3])%A,(B[0]-B[2]+a*(B[1]-B[3]))%A,(B[0]+B[2]-B[1]-B[3])%A,(B[0]-B[2]-a*(B[1]-B[3]))%A]:f+=1
			As=B[0]+B[1],B[0]+2*A-B[1],B[2]+B[3],B[2]+2*A-B[3]
			if H(As)>=Ad or[B%A for B in As]!=[(B[0]+B[1])%A,(B[0]-B[1])%A,(B[2]+B[3])%A,(B[2]-B[3])%A]:f+=1
		if(A-1)%3==0:
			m=K(AC,(A-1)//3,A);B7=Aa(m,A)
			for c in C(258):
				Y=[W if c>>A&1 else-W for A in C(3)]if c<8 else[N.randrange(-W,W)for A in C(3)];i=[N.randrange(A)for B in C(2)];R=AZ(Y,i,*B7,A);F=[Y[0]%A]+[Y[B+1]*i[B]%A for B in C(2)]
				if H(V(A)for A in R)>=4*A or[B%A for B in R]!=[(F[0]+F[1]+F[2])%A,(F[0]+m*F[1]+m*m*F[2])%A,(F[0]+m*m*F[1]+m*F[2])%A]:f+=1
		if(A-1)%5==0:
			At=K(AC,(A-1)//5,A);B8=Ab(At,A)
			for c in C(282):
				Y=[W if c>>A&1 else-W for A in C(5)]if c<32 else[N.randrange(-W,W)for A in C(5)];i=[N.randrange(A)for B in C(4)];R=Ac(Y,i,B8,A);F=[Y[0]%A]+[Y[B+1]*i[B]%A for B in C(4)]
				if H(V(A)for A in R)>=58*A//10 or[B%A for B in R]!=[J(F[B]*K(At,D*B,A)for B in C(5))%A for D in C(5)]:f+=1
	def e(a,p,inv=T):
		B=D(a);A=K(AB[p],(p-1)//B,p)
		if inv:A=K(A,p-2,p)
		def N(v,ws):
			B=D(v)
			if B==1:return[v[0]]
			A=5 if B%5==0 else 3 if B%3==0 else 4 if B%4==0 else 2;L=B//A;O=[N(v[B::A],K(ws,A,p))for B in C(A)];P=[0]*B;E=1;H=K(ws,L,p);T=Aa(H,p)if A==3 else I;U=Ab(H,p)if A==5 else I;V=(H<<64)//p if A==4 else 0
			for M in C(L):
				F=[E]
				for W in C(A-2):F.append(F[-1]*E%p)
				G=[O[B][M]%p if A in(2,3,5)else O[B][M]for B in C(A)]
				if A==5:J=Ac(G,F,U,p)
				elif A==3:J=AZ(G,F,*T,p)
				elif A==4:J=AY(G,F,H,V,p)
				else:Q,R=w(G[0],2*p),AW(G[1],E,(E<<64)//p,p);J=Q+R,Q+2*p-R
				for S in C(A):P[M+S*L]=J[S]
				E=E*ws%p
			return P
		E=N([A%p for A in a],A)
		if inv:F=K(B,p-2,p);return[A*F%p for A in E]
		return[A%p for A in E]
	x=0;B9=K(U,S-2,S);d=1<<50
	for Z in(12,20,24,30,48,60):
		l=Z//2
		for Au in(0,1):
			n=([d-1]*l if Au==0 else[N.randrange(d)for A in C(l)])+[0]*(Z-l);p=([d-1]*l if Au==0 else[N.randrange(d)for A in C(l)])+[0]*(Z-l);Av=e([A*B%U for(A,B)in h(e(n,U),e(p,U))],U,b);BA=e([A*B%S for(A,B)in h(e(n,S),e(p,S))],S,b);AE=AG=0
			for y in C(Z):Aw=Av[y]+U*((BA[y]-Av[y])*B9%S)+AG;AE|=(Aw&d-1)<<50*y;AG=Aw>>50
			AE|=AG<<50*Z
			if AE!=J(n[A]<<50*A for A in C(l))*J(p[A]<<50*A for A in C(l)):x+=1
	for A in M.NTT3_PRIMES:
		for Z in(16,32):
			n,p=[N.randrange(A)for B in C(Z)],[N.randrange(A)for B in C(Z)];BB=e([B*C%A for(B,C)in h(e(n,A),e(p,A))],A,b)
			if BB!=[J(n[A]*p[(B-A)%Z]for A in C(Z))%A for B in C(Z)]:x+=1
	def BC(kp):
		i={};Z=I;l=0;n=[]
		for x in A7.ko(kp):
			L=x.strip()
			if L.startswith(_p):Z=L.split()[1];i.setdefault(Z,[]);continue
			if L.startswith(AF):Z=I;continue
			if Z not in(r,A2,A0):continue
			L=x.split(AH,1)[0].strip()
			if not L:continue
			if L.startswith(C5):l=Q(L.split()[1]);n=[];continue
			if L==AX:i[Z].extend(n*l);l=0;continue
			(n if l else i[Z]).append(L)
		def H(v):v&=E;return v-(1<<64)if v>=1<<63 else v
		def c(sn,rg,mm):
			J=mm;Z=i[sn];d={A[:-1]:B for(B,A)in AD(Z)if A.endswith(j)};b=[I if A.endswith(j)else[A for A in A.replace('[',' ').replace(']',' ').replace(',',' ').split()if A]for A in Z];R=[0]*32
			for(e,f)in rg.items():R[e]=f&E
			B=lambda t_:0 if t_==C0 else R[Q(t_[1:])]
			def D(t_,v_):
				if t_!=C0:R[Q(t_[1:])]=v_&E
			W=a=P=X=T;S=0;c=0;g=k(b)
			while S<g:
				A=b[S];S+=1
				if A is I:continue
				c+=1;C=A[0]
				if C=='ldr':F=B(A[2]);D(A[1],J[F]);D(A[2],F+Q(A[3][1:]))
				elif C==C4:
					if k(A)==5 and'],'in Z[S-1]:F=B(A[3]);D(A[1],J[F]);D(A[2],J[F+8]);D(A[3],F+Q(A[4][1:]))
					else:F=B(A[3])+(Q(A[4][1:])if k(A)==5 else 0);D(A[1],J[F]);D(A[2],J[F+8])
				elif C==BI:F=B(A[3]);J[F]=B(A[1]);J[F+8]=B(A[2]);D(A[3],F+Q(A[4][1:]))
				elif C=='str':F=B(A[2]);J[F]=B(A[1]);D(A[2],F+Q(A[3][1:]))
				elif C in(_A,'st64b'):
					F=B(A[2]);K=Q(A[1][1:]);h=Q(A[2][1:]);assert F&63==0 and K%2==0 and 0<=K<=22 and not K<=h<K+8 and not K<=18<K+8
					for Y in range(8):
						if C==_A:R[K+Y]=J[F+8*Y]&E
						else:J[F+8*Y]=R[K+Y]&E
				elif C=='add':D(A[1],B(A[2])+(Q(A[3][1:])if A[3].startswith('#')else B(A[3])))
				elif C=='sub':D(A[1],B(A[2])-B(A[3]))
				elif C in('adds',_n):L,M=B(A[2]),B(A[3]);N=L+M+(1 if C==_n and P else 0);G=N&E;D(A[1],G);W=G>>63==1;a=G==0;P=N>=1<<64;O,U,V=H(L),H(M),H(G);X=(O>=0)==(U>=0)and(V>=0)!=(O>=0)
				elif C=='subs':L,M=B(A[2]),B(A[3]);N=L+(~M&E)+1;G=N&E;D(A[1],G);W=G>>63==1;a=G==0;P=N>=1<<64;O,U,V=H(L),H(M),H(G);X=(O>=0)!=(U>=0)and(V>=0)!=(O>=0)
				elif C=='cmp':L=B(A[1]);M=Q(A[2][1:])if A[2].startswith('#')else B(A[2]);N=L+(~M&E)+1;G=N&E;W=G>>63==1;a=G==0;P=N>=1<<64;O,U,V=H(L),H(M),H(G);X=(O>=0)!=(U>=0)and(V>=0)!=(O>=0)
				elif C==B_:D(A[1],B(A[2])+B(A[3])+(1 if P else 0))
				elif C=='csel':D(A[1],B(A[2])if(W!=X if A[4]=='lt'else P)else B(A[3]))
				elif C=='and':D(A[1],B(A[2])&B(A[3]))
				elif C=='lsr':D(A[1],B(A[2])>>Q(A[3][1:]))
				elif C=='extr':D(A[1],(B(A[2])<<64|B(A[3]))>>Q(A[4][1:]))
				elif C==_k:D(A[1],B(A[2])*B(A[3]))
				elif C=='umulh':D(A[1],B(A[2])*B(A[3])>>64)
				elif C=='smulh':D(A[1],H(B(A[2]))*H(B(A[3]))>>64)
				elif C=='msub':D(A[1],B(A[4])-B(A[2])*B(A[3]))
				elif C==A6:
					if not P:S=d[A[1]]
				else:raise o(C)
			return c,R
		def O(vl,pr):B=pr;A=vl;A%=B;A=A-B if A>B//2 else A;return A&E,(A*(1<<64)+B//2)//B&E
		m=0
		for F in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
			e=K(F,-1,1<<64);A8=K(1<<64,-1,F);P=int(5.8*F);y=[-P,-4*F,-F-1,-F,-1,0,1,F-1,F,4*F,P,N.randrange(-P,P)];p=y+[N.randrange(-P,P)for A in C(20)];z=y[::-1]+[N.randrange(-P,P)for A in C(20)];A=k(p);D={}
			for B in C(A):D[8*B]=p[B]&E;D[4096+8*B]=z[B]&E
			c(r,{0:0,1:4096,2:8192,3:8*A,28:F,29:e},D)
			for B in C(A):
				A1=H(D[8192+8*B])
				if(A1-p[B]*z[B]*A8)%F!=0 or V(A1)>=4*F:m+=1
		def a(vc,pr,iv=T):A=pr;D=k(vc);B=K(AB[A],(A-1)//D,A);B=K(B,A-2,A)if iv else B;return[J(vc[C]*K(B,E*C,A)for C in C(D))%A+N.randint(-5,4)*A for E in C(D)]
		A9,AA=O(K(U,-1,S),S)
		for A in(16,32):
			G=A//2
			for f in(0,1):
				g=([d-1]*G if f==0 else[N.randrange(d)for A in C(G)])+[0]*(A-G);h=([d-1]*G if f==0 else[N.randrange(d)for A in C(G)])+[0]*(A-G);R=[]
				for F in(U,S):
					q,s=a(g,F),a(h,F);e=K(F,-1,1<<64);D={}
					for B in C(A):D[8*B]=q[B]&E;D[4096+8*B]=s[B]&E
					c(r,{0:0,1:4096,2:8192,3:8*A,28:F,29:e},D);R.append(a([H(D[8192+8*A])for A in C(A)],F,b))
				t,u=O((1<<64)*K(A,-1,U),U);v,w=O((1<<64)*K(A,-1,S),S);D={}
				for B in C(A):D[8*B]=R[0][B]&E;D[4096+8*B]=R[1][B]&E
				_,A3=c(A2,{0:0,1:4096,2:8192,24:8*A,19:U,20:S,21:t,22:u,23:v,25:w,26:A9,27:AA,28:d-1,11:0,12:0},D)
				if J(D[8192+8*A]<<50*A for A in C(A))+(A3[11]+(A3[12]<<64)<<50*A)!=J(g[A]<<50*A for A in C(G))*J(h[A]<<50*A for A in C(G)):m+=1
		Y,W,X=M.NTT3_PRIMES;AC,AE=O(K(Y,-1,W),W);AG,AI=O(K(Y,-1,X),X);AJ,AK=O(K(W,-1,X),X);A4=Y*W
		for A in(16,32):
			G=A//2
			for f in(0,1):
				g=([E]*G if f==0 else[N.randrange(1<<64)for A in C(G)])+[0]*(A-G);h=([E]*G if f==0 else[N.randrange(1<<64)for A in C(G)])+[0]*(A-G);R=[]
				for F in(Y,W,X):
					q,s=a(g,F),a(h,F);e=K(F,-1,1<<64);D={}
					for B in C(A):D[8*B]=q[B]&E;D[4096+8*B]=s[B]&E
					c(r,{0:0,1:4096,2:8192,3:8*A,28:F,29:e},D);R.append(a([H(D[8192+8*A])for A in C(A)],F,b))
				t,u=O((1<<64)*K(A,-1,Y),Y);v,w=O((1<<64)*K(A,-1,W),W);AL,AM=O((1<<64)*K(A,-1,X),X);D={}
				for B in C(A):D[8*B]=R[0][B]&E;D[4096+8*B]=R[1][B]&E;D[8192+8*B]=R[2][B]&E
				for(AN,AO)in AD((t,u,v,w,AL,AM)):D[16384+8*AN]=AO&E
				_,A5=c(A0,{0:0,1:4096,2:8192,3:12288,17:8*A,14:16384,19:Y,20:W,21:X,22:AC,23:AE,25:AG,26:AI,27:AJ,28:AK,29:A4&E,30:A4>>64,12:0,13:0},D)
				if J(D[12288+8*A]<<64*A for A in C(A))+(A5[12]+(A5[13]<<64)<<64*A)!=J(g[A]<<64*A for A in C(G))*J(h[A]<<64*A for A in C(G)):m+=1
		return m
	AI,Ax,Ay=L.get(r,-1),L.get(A2,-1),L.get(A0,-1);z=3.*AI/8.+Ay+12.;q=2.*AI/8.+Ax/2.+4.;Az=BC(Path(__file__).resolve().parent/DY);BD=AJ==35 and u==54 and A3==106 and AK==200 and AM==398 and AO==50 and AP==98 and A_==184 and AQ==366 and AR==84 and AS==13 and AT==29 and A4==27 and AN==52 and A5==12 and 9.*A4/8.<=30.5 and B0==36 and B1==93 and s==30 and t==67 and B2<=29.85 and AU<=26.87 and 9.*u/16.<=30.5 and AI==48 and Ax==63 and Ay==61 and z<=91. and z+9.*s/3.<=181. and z+9.*t/5.<=212. and q<=48. and q+6.*s/3.<=108. and q+6.*t/5.<=129. and Az==0 and B6 and f==0 and x==0;return g(ok=BD,r4_in=AJ,r4_ho=u,r4_ho_x4=A3,r4_s0=A4,r2_s0=A5,r3=s,r5=t,c_bl=G(AU,4),c_le3=G(z,2),c_le2=G(q,2),lin_emu_errs=Az,c_r3=G(q+6.*s/3.,2),c_r5=G(q+6.*t/5.,2),bf_errs=f,conv_errs=x)
def Fv(M,kernels_path):
	P='checks';Q='emit9_step1';R='max_rows_per_Cs';J='emit9_last';import stor_bound as A,v20_lat_b2 as S,v25_verify as r;from fractions import Fraction as U;X=M.verify_exhaustive_fd(R2=5e1);i=U(3,100000);B=A.main();Y=S.EMIT8_P_MIN==1<<41 and S.EMIT8_P_MAX==1<<64 and B[R]==1 and B['skew_stride_bytes']==131072 and B['epoch_buf_bytes']==65536 and B[P]['dummy_arena_ok']and A.N_SC==1+A.Ha_EXACT;Z=M.load_data()[DZ];a=Z['GA'][0][0]/3.;k=min(V((M.U_BN254+1)*complex(A,B)+2)for(A,B)in Z['EMB_W']);c=1.00003*A5(A.R_A_MAX)**2*A5(A.QA_MAX+A.DELTA)/a;l=1.00003*756.**2*A5(A.QB_MAX+A.DELTA)/a;m=4./(c*c);H=l/(k*m);d=2.*(-log(1.-H)/W);K=6.*(-log(1.-H)/W);e=H<.0004 and d<.0012 and K<.0035 and K<.004;C={};E=I;L=[];N=T
	for f in A7.ko(kernels_path):
		O=f.strip()
		if O.startswith(AA):E=O.split()[1];N=T;continue
		if O.startswith(AJ):
			if E==J:N=b
			E=I;continue
		F=f.split(AH,1)[0].strip()
		if not F or F.endswith(j)or F.startswith('.'):continue
		if N and D(L)<2:L.append(F)
		if E in(AP,AO,Q,'emit9_step2','emit9_step3',J):C.setdefault(E,[]).append(F)
	n=L==['b.pl .Lk0_top','b .Ltop_2'];s=C.get(AP,[]);o=C.get(AO,[]);p=C.get(Q,[]);h=0 if D(p)==6 and D(C.get(J,[]))==4 and n and D(o)==2 else 1;q=X[AI]and U(str(X['eps_G_hi']))<i and B[AI]and Y and e and h==0;return g(ok=q,emit9_only_ok=Y,b_init_weierstrass_bits=G(d,6),b_init_naive_bits=G(K,6),b_init_rmax=G(H,8),b_init_pad_ok=e,cpu_errs=h,max_rows=B[R],skew_e0_ok=B[P]['emitter_lt_2_64'])
def verify_ls64_kernels(kernels_path,full=T):
	AC=kernels_path;v='desc_zero16';p=_C;w='b1_apply';q='emit8_apply';x='lat_apply';V='little';AD=x,q,w,Aj,C8,Ai,C7,Ah,A3,Ag,AU,v,p;e={};h=I;l=I;AE=0;r=[];AF=I;AG=[];A0=T;A2=0
	for AI in A7.ko(AC):
		z=AI.strip()
		if z=='.arch armv8.7-a+ls64':A0=b;continue
		if z.startswith(AA):h=z.split()[1];e.setdefault(h,[]);continue
		if z.startswith(AJ):h=I;continue
		if h not in AD:continue
		W=AI.split(AH,1)[0].strip()
		if not W:continue
		if W.startswith(C5):l='r';AE=F(W.split()[1]);r=[];continue
		if W.startswith('.irp '):l='i';AK=W[5:].split(',');AF=AK[0].strip();AG=[A.strip()for A in AK[1:]];r=[];continue
		if W==AX:
			if l=='r':e[h].extend(r*AE)
			elif l=='i':
				for AV in AG:e[h].extend(A.replace('\\'+AF,AV)for A in r)
			l=I;continue
		(r if l else e[h]).append(W)
	for AW in AD:
		for W in e.get(AW,[]):
			if not W.endswith(j)and(W.split()[0]in('bl','blr')or A1(A in W for A in('x18','w18',' v0',' v1',' q0',' d0',' z0'))):A2+=1
	AL={B:([[A for A in A.replace('[',y).replace(']',y).replace(U,y).split()if A]if not A.endswith(j)else I for A in A],{A[B][:-1]:B for B in C(D(A))if A[B].endswith(j)})for(B,A)in e.items()}
	def O(sn,rg,mb,so=I,pc0=0):
		K=mb;S=e[sn];a,O=AL[sn];B=[0]*32;U=D(S)
		for(L,b)in rg.items():B[L]=b&E
		P=R=T;M=pc0;X=0
		while M<U:
			if so and S[M]==so:break
			A=a[M];M+=1
			if A is I:continue
			X+=1;H=A[0]
			if H==_A:
				J,N=F(A[1][1:]),F(A[2][1:]);G=B[N]
				if G&63 or J&1 or J>22 or N in C(J,J+8):raise o('bad ld64b')
				for L in C(8):B[J+L]=F.from_bytes(K[G+8*L:G+8*L+8],V)
			elif H=='st64b':
				J,N=F(A[1][1:]),F(A[2][1:]);G=B[N]
				if G&63 or J&1 or J>22 or N in C(J,J+8):raise o('bad st64b')
				for L in C(8):K[G+8*L:G+8*L+8]=B[J+L].to_bytes(8,V)
			elif H==CA:G=B[F(A[2][1:])];K[G]=K[G]+(B[F(A[1][1:])]&255)&255
			elif H==CC and D(A)==5:G=B[F(A[3][1:])];B[F(A[1][1:])]=F.from_bytes(K[G:G+8],V);B[F(A[2][1:])]=F.from_bytes(K[G+8:G+16],V);B[F(A[3][1:])]=G+F(A[4][1:])&E
			elif H==BI and D(A)==5:G=B[F(A[3][1:])];K[G:G+8]=B[F(A[1][1:])].to_bytes(8,V);K[G+8:G+16]=B[F(A[2][1:])].to_bytes(8,V);B[F(A[3][1:])]=G+F(A[4][1:])&E
			elif H==BM and D(A)==4:Q=4 if A[1][0]=='w'else 8;G=B[F(A[2][1:])];B[F(A[1][1:])]=F.from_bytes(K[G:G+Q],V);B[F(A[2][1:])]=G+F(A[3][1:])&E
			elif H==C6 and D(A)==4:Q=4 if A[1][0]=='w'else 8;G=B[F(A[2][1:])];K[G:G+Q]=(B[F(A[1][1:])]&(1<<8*Q)-1).to_bytes(Q,V);B[F(A[2][1:])]=G+F(A[3][1:])&E
			elif H==BK:c,N=F(A[1][1:]),F(A[2][1:]);B[c]=B[N]+(F(A[3][1:])if A[3].startswith('#')else B[F(A[3][1:])]&4294967295 if D(A)==5 and A[4]=='uxtw'else B[F(A[3][1:])]>>F(A[5][1:])if D(A)==6 and A[4]==CB else B[F(A[3][1:])])&E
			elif H==Al:B[F(A[1][1:])]=B[F(A[2][1:])]-B[F(A[3][1:])]&E
			elif H=='orr':B[F(A[1][1:])]=B[F(A[2][1:])]|B[F(A[3][1:])]
			elif H=='tst':P=B[F(A[1][1:])]&B[F(A[2][1:])]==0
			elif H==BL:Y,Z=B[F(A[1][1:])],B[F(A[2][1:])];P=Y==Z;R=Y>=Z
			elif H==C9:
				if not B[F(A[1][1:])]>>F(A[2][1:])&1:M=O[A[3][:-1]if A[3].endswith('f')else A[3]]
			elif H==A6:
				if not R:M=O[A[1]]
			elif H==BJ:
				if R:M=O[A[1]]
			elif H=='b.hi':
				if R and not P:M=O[A[1]]
			elif H=='b.ne':
				if not P:M=O.get(A[1],U)
			elif H==Ak:break
			else:raise o(W)
		return X,B,P
	m=random.Random(20261128);A=A4(131072);J={};N=0;P=1024;H,s,Z=4096,16384,17;A[H:H+2048]=t(m.getrandbits(8)for A in C(2048));R=A4(A[H:H+2048])
	for S in C(P):a=m.randrange(2048);A[s+8*S:s+8*S+8]=(H+a).to_bytes(8,V);R[a]=R[a]+Z&255
	M,L,L=O(x,{19:s,12:s+8*P,20:s+8*P,21:Z},A,'cmp x19, x20');N+=A[H:H+2048]!=R;J[x]=G(M/P,6);i=2048;K,Q=16384,40960;A5=[]
	for S in C(i):a=m.randrange(2048);A[K+8*S:K+8*S+8]=(H+a).to_bytes(8,V);A5.append(H+a)
	R=A4(A[H:H+2048])
	for u in A5:R[u-H]=R[u-H]+Z&255
	M,L,L=O(q,{19:K,12:K+8*i,20:K+8*i,21:Z},A,'sub x14, x20, x19',pc0=AL[q][1]['e8_apply']);N+=A[H:H+2048]!=R;J[q]=G(M/i,6)
	for u in A5:R[u-H]=R[u-H]+Z&255
	M,L,L=O(w,{15:K,12:K+8*i,16:K+8*i,29:Z},A,'sub x10, x16, x15');N+=A[H:H+2048]!=R;J[w]=G(M/i,6);k=65536
	for X in(23,31,P+7):
		n=X>>4<<4;AY=X-n;AM=[m.randint(1,7)for A in C(X)]
		for(S,A8)in f(AM):A[K+4*S:K+4*S+4]=A8.to_bytes(4,V)
		A[Q:Q+4*X]=t(4*X);AN=4-(n>>4&3)&3;AZ,AO,L=O(Aj,{15:K,16:K+4*n,25:Q},A,pc0=1+AN*4);Aa,L,L=O(C8,{15:AO[15],9:K+4*X,25:AO[25]},A)
		if X==P+7:J[Aj]=G((AZ-1)/n,6)
		N+=A[Q:Q+4*X]!=A[K:K+4*X];A[k:k+32768]=t(m.getrandbits(8)for A in C(32768));A9=A4(A[k:k+32768]);AB=0
		for A8 in AM:AB+=A8;A9[AB]=A9[AB]+Z&255
		Ab,AP,L=O(Ai,{19:Q,20:Q+4*n,22:k,21:Z},A,pc0=1+AN*34);Ac,L,L=O(C7,{19:AP[19],9:Q+4*X,22:AP[22],21:Z},A)
		if X==P+7:J[Ai]=G((Ab-1)/n,6)
		N+=A[k:k+32768]!=A9
		if X<=31:N+=Aa+Ac-AY*(18./64.+138./64.)>AQ-16.
	for S in C(P):A[K+8*S:K+8*S+8]=m.randrange(2048).to_bytes(8,V)
	M,L,L=O(Ah,{15:K,16:K+8*P,25:Q},A,'tbz x11, #2, .Lcp_s2');N+=A[Q:Q+8*P]!=A[K:K+8*P];J[Ah]=G(M/P,6);R=A4(A[H:H+2048])
	for S in C(P):a=F.from_bytes(A[Q+8*S:Q+8*S+8],V);R[a]=R[a]+Z&255
	M,L,L=O(A3,{22:Q,23:Q+8*P,10:H,19:Z},A);N+=A[H:H+2048]!=R;J[A3]=G(M/P,6);c=8192 if full else 4096;B=8192;AR=37;Ad=AR*72340172838076673;Ae={20:B,28:B+c,**{A:Ad for A in C(8)}};M,L,L=O(Ag,Ae,A);N+=A[B:B+c]!=t([AR])*c;J[Ag]=G((M-1)/c,6);AS={20:B,28:B+c,19:0x8080808080808080};M,Af,Am=O(AU,AS,A);N+=Af[20]!=B+c or not Am;J[AU]=G((M-1)/c,6)
	for d in(0,63,64,127,511,4095,4096,c-1)if full else(0,64,2047,4095):An=A[B+d];A[B+d]=128;L,Ao,Ap=O(AU,AS,A);N+=Ap or Ao[20]!=B+(d//4096+1)*4096;A[B+d]=An
	Y=1024;A[B:B+Y]=t([55])*Y;M,Aq,L=O(v,{0:B,1:B+Y,**{A:0 for A in C(2,10)}},A);N+=A[B:B+Y]!=t(Y)or Aq[0]!=B+Y;J[v]=G(M/Y,6);M,Ar,As=O(p,{0:B,1:B+Y,19:0x8080808080808080},A);N+=Ar[0]!=B+Y or not As;J[p]=G(M/Y,6)
	for d in(0,1,7,8,63,64,511,Y-1):A[B+d]=128;L,At,Au=O(p,{0:B,1:B+Y,19:0x8080808080808080},A);N+=Au or At[0]!=B+(d//256+1)*256;A[B+d]=0
	AT=_pack_srt_chk(I,I,AC,full);return g(ok=A0 and A2==0 and N==0 and AT['ok']and J[x]<=1.251954 and J[q]<=1.251 and J[w]<=1.251 and J[Aj]<=.281251 and J[Ai]<=2.156251 and J[Ah]<=.531251 and J[A3]<=2.281251 and J[Ag]+J[AU]<=773./4096.+1e-06 and J[v]<=34./1024.+1e-06 and J[p]<=43./256.+1e-06,arch_ls64=A0,isa_violations=A2,errs=N,align_64b_enforced=b,overlap_checked=b,rates=J,pack_srt=AT)
def _pack_srt_chk(_xv=I,_xp=I,pv=I,fl=b):
	v='512';F=_xv;import fd_bounds as D,model_bn254_v6 as w,math as i,random as x
	if F is I:j=Path(pv)if pv else Path(__file__).with_name(DY);F=D.AP(j.read_text());_xp=D.AP(j.with_name(_D).read_text())
	def M(X_,nm):
		C=X_.index(f"{nm}:");B=[]
		for A in X_[C+1:]:
			if A.startswith('.')and not A.startswith(_B):continue
			if A.endswith(':')and not A.startswith(_B):break
			B.append(A)
		return B
	y,z,A0,A1,A2=M(F,'_ntt3_pack_u'),M(F,'_ntt3_unpack_u'),M(_xp,_E),M(F,_F),M(F,_G);N=lambda v,n,b=4096:{b+8*A:v>>64*A&E for A in C(n)};U=lambda W,n,b=4096:sum(W.get(b+8*A,0)<<64*A for A in C(n));O=0;Q=R=.0;k=x.Random(20261206);B=8 if fl else 4;A3=w.NTT3_PRIMES,(153*(3<<51)+1,158*(3<<51)+1,187*(3<<51)+1),(112*(5<<51)+1,115*(5<<51)+1,118*(5<<51)+1),(116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1),(38*(3<<54)+1,46*(3<<54)+1,59*(3<<54)+1)
	for(V,W)in f(A3):
		A4=[B for A in W for B in(A,(1<<64)%A,(1<<84)//A)];X=(65,70,75,80,84)[V];l=(1<<64*B)-1 if V==0 else k.randrange(1<<64*B);m=(1<<64*B)-1 if V==0 else k.randrange(1<<64*B);J=i.ceil(64*B/X);Y=2*J;Z=[]
		for A5 in(l,m):A=N(A5,B)|{4096+8*B:0,4096+8*(B+1):0}|{20480+8*A:B for(A,B)in f(A4)};a,A,A6=D.A1(y,{0:4096,1:8192,2:12288,3:16384,4:J,5:X,6:20480},A);Q=H(Q,(A6-20)/J);Z.append([[A[B+8*C]for C in C(J)]for B in(8192,12288,16384)])
		S,T,o=W;A7,A8=K(S,-1,T),K(S*T,-1,o);A={}
		for L in C(Y):b=[sum(Z[0][A][B]*Z[1][A][L-B]for B in C(H(0,L-J+1),n(J,L+1)))%W[A]for A in C(3)];p=b[0];q=p+(b[1]-p)*A7%T*S;c=q+(b[2]-q)*A8%o*S*T;A[4096+24*L]=c&E;A[4096+24*L+8]=c>>64&E;A[4096+24*L+16]=c>>128&E
		A9,A,AA=D.A1(z,{0:4096,1:16384,2:Y,3:X},A);R=H(R,(AA-20)/Y);O+=U(A,(A9[1]-16384)//8,16384)!=l*m
	P=(1<<512)-1;d=P-1;AB=-K(P&E,-1,1<<64)&E;A=N(d,8);a,A,e=D.A1(A0,{0:4096,1:8192},A);A.update(N(P,8,16384));a,A,h=D.A1(A1,{0:8192,1:16384,2:AB,3:24576},A);O+=U(A,8,24576)!=d*d*K(1<<512,-1,P)%P or e+h>482;r={}
	for(AC,s,t,AD)in((v,(1<<512)-1,1<<511,18960),('448',(1<<448)-1,1<<447,16592),('384',(1<<384)-1,1<<383,14224))if fl else((v,(1<<512)-1,1<<511,18960),):A=N(s,8)|N(t,8,8192);a,A,u=D.A1(A2,{0:4096,1:8192,2:12288},A);r[AC]=u;O+=U(A,8,12288)!=i.gcd(s,t)or u>AD
	return g(ok=O==0 and Q<=61. and R<=28. and e+h<=482,errs=O,pk_ir=G(Q,2),up_ir=G(R,2),sq_red8_ir=e+h,bingcd8_ir=r)