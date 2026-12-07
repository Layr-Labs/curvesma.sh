x=min
w=int
V=max
D6='inv64_odd'
D7='x16_bfi_copy'
AI=enumerate
z=float
u=bytearray
AN=sorted
t=bytes
k=len
A5=list
Q=w
R=abs
D8='kernels_v32.s'
_p='//@seg '
M='//@end'
_n='adcs'
AM='adc'
Ai='xzr'
_k='mul'
A9='b.lo'
AK='ldp'
AW='stp'
D9='t4_geom'
AX='.rept '
AA='sieve_sf'
AB='large_geo'
_c=M
C6='str'
Bb='delta_b1_apply_tail'
Bc='delta_b1_copy_tail'
AY='tbz'
AZ='staddb'
Aa='lsr'
Ab=AK
Bd='bstep'
Be='sv_sf_sum_350'
Bf='sv_rg_sum_350'
Ac='b.hs'
Ad='add'
BL='cmp'
Ae='ldr'
At='get_rg_bin'
Au='get_sf_bin'
Av='lg'
Aw='p_min'
AO='init8_u8'
AP=D7
AQ='delta_b1_apply'
AR='delta_b1_copy'
Af='ret'
Ag='sub'
v='x16_nobfi_pos'
AF='scan8_u8'
y=' '
j=':'
import operator as A0,itertools as A2
Aj='emit8_step3'
Ak='emit8_step2'
Al='emit8_step1'
AC='wheel_skip2_stub'
AD='wheel_disp4'
DA='c_tail_z6'
DB='hensel_div8_inner'
DC='hensel_div8_outer'
DD='reg_bingcd8_u_even'
DE='reg_bingcd8_v_odd_lt'
DF='reg_bingcd8_v_odd_ge'
DG='reg_bingcd8_v_odd_chk'
DH='reg_bingcd8_io'
DI='srt_odd_norm8_shift'
DJ='srt_odd_norm8_mid'
DK='srt_odd_norm8_find'
Bg='cios8_csel_init'
Bh='cios8_csub_loop'
Bi='cios8_csub_init'
Bj='cios8_outer_post'
Bk='cios8_inner_red'
Bl='cios8_outer_mid'
Bm='cios8_inner_mul'
Bn='cios8_outer_pre'
Bo='cios8_setup'
A3='//@seg'
DL='get_rg'
DM='get_sf_s0'
AG='sv_sf_ref_350'
AH='sv_rg_ref_350'
FK=_p
l='ex_g_bits'
e='trunc_g_bits'
d='ex_f_bits'
Y='trunc_f_bits'
s='small'
r='sieve_geo'
Am='emit8_last'
Bp='reg_bingcd8_done_v'
Bq='reg_bingcd8_done_u'
Br='reg_bingcd8_v_even'
Bs='reg_bingcd8_u_odd_lt'
Bt='reg_bingcd8_u_odd_ge'
Bu=D6
Bv='cios8_csel_loop'
An=A9
B0='x0'
AE='.endr'
AS='x16_nobfi_bnd2'
AT='x16_nobfi_bnd1_lo'
AU='x16_nobfi_bnd1_hi'
o=ValueError
h=zip
c=AN
AV='reg_bingcd8_u_odd_chk'
Ax='//'
A6='ok'
Ao='x22'
Ay=_c
A7=v
DN=A5
AL=all
X=tuple
A1=any
n=x
g=dict
f=AI
b=True
a=1.
Z=z
Ah=','
T=False
P=.0
N=sum
K=pow
I=None
H=V
G=round
F=Q
D=k
C=range
import math as m,random as Az,re,stor_bound as A_
from fractions import Fraction as B
from math import log,log2 as U,exp as p,sqrt as B1,ceil as S,floor as J
from pathlib import Path
W=m.log(2.)
q=U(3.)
E=(1<<64)-1
O=.325
A=29.5
L=2.48
AJ=8e1
i={}
def get_ret2d_u8(M,pmin=24,B=61.5,odd=2,scale=O,bstep=a,dstep=.5,sl_step=.25,max_bits=488):
	y=max_bits;q=odd;K=sl_step;d=pmin;Q=dstep;O=scale;A=bstep;t=d,B,q,O,A,Q,K,y
	if t in i:return i[t]
	j=y;u,AI=-4e1,4e1;D=S(j/A);U=F(G(u/Q));v=F(G(AI/Q));E=v-U+1;z=.04;Y=M.Retention(B,B,prime_min=1<<d,explicit_bits=14,step=A,max_bits=j,tilt=z,odd=q);L=M.Retention(Z(j),B,prime_min=1<<d,explicit_bits=14,step=A,max_bits=j+1,tilt=.005,odd=q)
	def A1(tilt_v,is_sf):
		A7=tilt_v;u=is_sf;j=[g()for A in C(D+1)];k=P;AR=F(J(O*d+.5));AS=F(S(O*B+.5))+1;A8=c(set([Z(d),Z(B)]+[(A-.5)/O for A in C(AR,AS+1)if d<(A-.5)/O<B]))
		for(q,w)in h(A8[:-1],A8[1:]):
			A9=F(J(O*.5*(q+w)+.5));AA=H(4,F(S((w-q)/.05)));x=(w-q)/AA
			for AT in C(AA):
				r=q+(AT+.5)*x;V=G(r/A)
				if V>D:continue
				AB=V*A-A9/O;y=S(AB/Q)if u else J(AB/Q);AC=p(A7*V*A)*x/r;k+=AC;AD=j[V];AD[y]=AD.get(y,P)+AC
				for M in C(2,5):
					AE=M*V
					if AE>D:break
					l=p(M*A7*V*A-(M-1)*W*r)*x/(M*r)
					if l<=1e-25:break
					s=j[AE]
					if u:AF=-a if M%2==0 else a;k+=AF*l;AG=H(U,n(v,M*y));s[AG]=s.get(AG,P)+AF*l
					else:
						k+=l
						for z in C(1,M+1):AU=m.comb(M,z)*(a if z%2==1 else-a);AH=H(U,n(v,J((M*V*A-z*A9/O)/Q)));s[AH]=s.get(AH,P)+AU*l
		AI=[(A,H(R(A*B)for B in j[A].values()),X((C,A*B,R(A*B))for(C,B)in j[A].items()))for A in C(1,D+1)if j[A]];o=[[P]*E for A in C(D+1)];o[0][-U]=p(-k);AJ=[(-U,-U)]+[(E,-1)]*D;A1=[P]*(D+1);A1[0]=o[0][-U];AV,AK,AL,t,A3=A0.add,A0.mul,A2.repeat,map,R
		for Y in C(AI[0][0],D+1):
			T=o[Y];AW=a/Y;K=E;L=-1;AM=1e-17*Y
			for(AN,AX,AY)in AI:
				if AN>Y:break
				A4=Y-AN;AO=A1[A4]
				if AO*AX<AM:continue
				A5=o[A4];b,e=AJ[A4]
				if b>e:continue
				for(I,A6,AZ)in AY:
					if AO*AZ<AM:continue
					f=b if b+I>=0 else-I;i=e if e+I<E else E-1-I
					if f<=i:
						T[f+I:i+1+I]=t(AV,T[f+I:i+1+I],t(AK,A5[f:i+1],AL(A6)))
						if f+I<K:K=f+I
						if i+I>L:L=i+I
					if not u and b+I<0:
						AP=N(A5[b:n(e+1,-I)])
						if AP:
							T[0]+=A6*AP;K=0
							if 0>L:L=0
					if e+I>=E:
						AQ=N(A5[H(b,E-I):e+1])
						if AQ:
							T[E-1]+=A6*AQ
							if E-1<K:K=E-1
							L=E-1
			if K<=L:
				T[K:L+1]=t(AK,T[K:L+1],AL(AW));A1[Y]=H(t(A3,T[K:L+1]))
				while K<=L and A3(T[K])<1e-26:K+=1
				while L>=K and A3(T[L])<1e-26:L-=1
				AJ[Y]=K,L
		return o,k
	A3,AJ=A1(z,b);A4,AQ=A1(.005,T);AK=p(AJ-Y.normalizers[r]);AL=Y.co(s);A5=L.co(s);AM=L.co(AB);A6=[P]*(D+1);k=D
	while k>0 and A5[k]<1e-22:k-=1
	for(A7,V)in f(AM):
		if V>1e-22:
			for A8 in C(n(D-A7,k)+1):A6[A7+A8]+=V*A5[A8]
	A9=[[P]*E for A in C(D+1)];AC=[[P]*E for A in C(D+1)]
	for l in C(D+1):
		e=P
		for(w,V)in f(A3[l]):e+=V;A9[l][w]=e
		e=P
		for(w,V)in f(A4[l]):e+=V;AC[l][w]=e
	x=.5/O+.016+.5*A;AN=Y.denominator;AD=L.denominator;AE={};AF={};AG={};o={}
	def AO(n_int,sl_c):
		O=n_int;D=F(J(sl_c/K))
		if D<0:return P
		R=O,D;B=AE.get(R)
		if B is not I:return B
		L=G(O/A);T=D*K-x;X=n(L,S((T-u)/A)+1);V=P
		for M in C(H(0,X+1)):
			W=AL[M]
			if W>1e-22:
				N=J((T-M*A)/Q)-U
				if N>=0:V+=W*A9[L-M][N if N<E else E-1]
		B=H(P,n(a,V*AK/AN[L]));AE[R]=B;return B
	def AP(n_int,sl_c):
		R=n_int;V=F(S(sl_c/K));D=R,V;W=AF.get(D)
		if W is not I:return W,AG[D]
		B=G(R/A)
		if B not in o:o[B]=L.two(B,B,0,I,T)/AD[B]
		X=V*K+x;b=n(B,S((X-u)/A)+1);Y=P
		for N in C(H(0,b+1)):
			Z=A6[N]
			if Z>1e-22:
				O=J((X-N*A)/Q)-U
				if O>=0:Y+=Z*AC[B-N][O if O<E else E-1]
		M=Y/AD[B];a=o[B]if o[B]<M else M;AF[D]=M;AG[D]=a;return M,a
	AH=g(get_rg=AO,get_sf_s0=AP,ret_1d_rg=Y,ret_1d_sf=L,scale=O,bstep=A,dstep=Q,sl_step=K,m_margin=x,sv_rg_sum_350=N(A3[n(D,G(350/A))]),sv_rg_ref_350=Y.co(AA)[n(D,G(350/A))],sv_sf_sum_350=N(A4[n(D,G(350/A))]),sv_sf_ref_350=L.co(r)[n(D,G(350/A))]);i[t]=AH;return AH
A4={}
def get_ret2d_exact_w(M,pmin=24,B=61.5,odd=2,scale=O,bstep=.5,max_bits=488):
	u=max_bits;i=odd;U=pmin;K=scale;A=bstep;j=U,B,i,K,A,u
	if j in A4:return A4[j]
	V=u;D=S(V/A);E=S(H(F(J(K*(U+A*.01)+.5))/(U+A*.01)for A in C(F((B-U)*100)+1))*(V+2))+2;Y=M.Retention(B,B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=V,tilt=.04,odd=i);O=M.Retention(Z(V),B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=V+1,tilt=.005,odd=i)
	def v(tv,sf):
		Y=[{}for A in C(D+1)];f=P;AD=c(set([Z(U),Z(B)]+[(A-.5)/K for A in C(F(J(K*U+.5)),F(S(K*B+.5))+2)if U<(A-.5)/K<B]))
		for(t,z)in h(AD[:-1],AD[1:]):
			u=F(J(K*.5*(t+z)+.5));AE=H(4,F(S((z-t)/.05)));A1=(z-t)/AE
			for AM in C(AE):
				v=t+(AM+.5)*A1;b=G(v/A)
				if b>D:continue
				AF=p(tv*b*A)*A1/v;f+=AF;Y[b][u]=Y[b].get(u,P)+AF
				for T in C(2,5):
					g=T*b
					if g>D:break
					i=p(T*tv*b*A-(T-1)*W*v)*A1/(T*v)
					if i<=1e-25:break
					if sf:AG=-a if T%2==0 else a;f+=AG*i;j=n(E,T*u);Y[g][j]=Y[g].get(j,P)+AG*i
					else:
						f+=i
						for A3 in C(1,T+1):j=n(E,A3*u);Y[g][j]=Y[g].get(j,P)+m.comb(T,A3)*(a if A3%2==1 else-a)*i
		AH={}
		for A4 in C(1,D+1):
			for(L,O)in Y[A4].items():
				if O!=P:AH.setdefault(L,[]).append((A4,A4*O))
		A5=[]
		for(L,O)in c(AH.items()):
			O.sort();l=0;AI=k(O)
			while l<AI:
				Q=l
				while Q+1<AI and O[Q+1][0]-O[Q][0]<=2:Q+=1
				o,V=O[l][0],O[Q][0];d=[P]*(V-o+1)
				for(AN,AO)in O[l:Q+1]:d[V-AN]=AO
				A5.append((L,o,V,d,H(R(A)for A in d)));l=Q+1
		A6=[[P]*(E+1)for A in C(D+1)];w=[[P]*(D+1)for A in C(E+1)];A7=p(-f);A6[0][0]=A7;w[0][0]=A7;A8=[E+1]*(D+1);A9=[-1]*(D+1);AA=[P]*(D+1);A8[0]=0;A9[0]=0;AA[0]=A7;AP,AQ,AJ,AB,AK=A0.mul,A2.repeat,map,R,m.sumprod;AR=n(A[1]for A in A5)
		for M in C(AR,D+1):
			X=A6[M];AS=a/M;I,N=E+1,-1;AT=1e-17*M
			for(L,o,V,d,AU)in A5:
				if o>M:continue
				q=M-V if M>=V else 0;r=M-o+1
				if H(AA[q:r])*AU<AT:continue
				e=n(A8[q:r]);s=H(A9[q:r])
				if e>s:continue
				AL=d if M>=V else d[V-M:];x=s if s+L<=E else E-L
				if e<=x:
					for y in C(e,x+1):X[y+L]+=AK(AL,w[y][q:r])
					if e+L<I:I=e+L
					if x+L>N:N=x+L
				if s+L>E:
					AC=P
					for y in C(H(e,E+1-L),s+1):AC+=AK(AL,w[y][q:r])
					if AC:X[E]+=AC;I=n(I,E);N=E
			if I<=N:
				X[I:N+1]=AJ(AP,X[I:N+1],AQ(AS));AA[M]=H(AJ(AB,X[I:N+1]))
				for Q in C(I,N+1):w[Q][M]=X[Q]
				while I<=N and AB(X[I])<1e-26:I+=1
				while N>=I and AB(X[N])<1e-26:N-=1
				A8[M]=I;A9[M]=N
		return A6,f
	w,AL=v(.04,b);x,AX=v(.005,T);y=p(AL-Y.normalizers[r]);AM=Y.co(s);z=O.co(s);AN=O.co(AB);A1=[P]*(D+1);d=D
	while d>0 and z[d]<1e-22:d-=1
	for(A3,A6)in f(AN):
		if A6>1e-22:
			for A7 in C(n(D-A3,d)+1):A1[A3+A7]+=A6*z[A7]
	A8=A2.accumulate;AO=[A5(A8(A[::-1]))[::-1]+[P]for A in w];AP=[A5(A8(A[::-1]))[::-1]+[P]for A in x];A9,l=Y.denominator,O.denominator;AC=[[I]*(D+1)for A in C(E+1)];AD,AE,Q={},{},{};L,X,AF,AQ=G((V-4)/A),G(10/A),G(20/A),.02+.5*A;o=m.sumprod;AG=[A5(A)for A in h(*AO)];AR=[A5(A)for A in h(*AP)];AH=[A if A>1e-22 else P for A in AM[:D+1]][::-1];AS=[A if A>1e-22 else P for A in A1[:D+1]][::-1];AI={};AJ=1./A
	def AT(ki,th):
		B=ki
		if th<=0:return a
		if th>E:return P
		C=AC[th];A=C[B]
		if A is not I:return A
		A=o(AH[D-B:],AG[th][:B+1])*y/A9[B];A=P if A<P else a if A>a else A;C[B]=A;return A
	def q(ki,th):
		B=th;A=ki
		if B<=0:
			if A not in Q:Q[A]=O.two(A,A,0,I,T)/l[A]
			return a,Q[A]
		if B>E:return P,P
		F=AD.get((A,B))
		if F is not I:return F,AE[A,B]
		if A not in Q:Q[A]=O.two(A,A,0,I,T)/l[A]
		C=o(AS[D-A:],AR[B][:A+1])/l[A];G=Q[A]if Q[A]<C else C;AD[A,B]=C;AE[A,B]=G;return C,G
	def t(T0,sl,hw,eb=.02):
		A=sl;G=T0,A,hw,eb;B=AI.get(G)
		if B is not I:return B
		D,E=T0-hw-eb,T0+hw+eb;C,H=F(J(K*(D-A)+.5)),F(J(K*(E-A)+.5));B=((D,E,C),)if C==H else((D,A+(C+.5)/K,C),(A+(C+.5)/K,E,H));AI[G]=B;return B
	def AU(T0,sl,L0,hw=.25,eb=.02):
		O=eb+.5*A;N=a
		for(R,T,M)in t(T0,sl,hw,eb):
			if M<=0:continue
			if M>E:return P
			G=F(J((R-O-L0)*AJ));H=F(S((T+O-L0)*AJ))
			if G<X:G=X
			elif G>L:G=L
			if H<X:H=X
			elif H>L:H=L
			Q=AC[M]
			for K in C(G,H+1):
				B=Q[K]
				if B is I:B=o(AH[D-K:],AG[M][:K+1])*y/A9[K];B=P if B<P else a if B>a else B;Q[K]=B
				if B<N:N=B
		return N
	def AV(T0,sl,L0,hw=.25,eb=.02):
		E=eb+.5*A;B=D=P
		for(G,I,K)in t(T0,sl,hw,eb):
			for M in C(n(L,H(X,F(J((G-E-L0)/A)))),n(L,H(X,F(S((I+E-L0)/A))))+1):N,O=q(M,K);B=H(B,N);D=H(D,O)
		return B,D
	def AW(E0,sl,hw=.25,eb=.02):B=eb+.5*A;D=F(J(K*(E0-hw-eb-(sl+a))+.5));return H(q(A,D)[0]for A in C(n(L,H(AF,F(J((E0-hw-B)/A)))),n(L,H(AF,F(S((E0+hw+B+a)/A))))+1))
	e=n(D,G(350/A));AK=g(get_rg_wt=AT,get_sf_wt=q,get_rg_bin=AU,get_sf_bin=AV,get_sf_nonprim=AW,segs=t,ret_1d_rg=Y,ret_1d_sf=O,scale=K,bstep=A,W_MAX=E,pad=AQ,sv_rg_sum_350=N(w[e]),sv_rg_ref_350=Y.co(AA)[e],sv_sf_sum_350=N(x[e]),sv_sf_ref_350=O.co(r)[e]);A4[j]=AK;return AK
def verify_exact_w2d_default(M):K='segs';B=M.OP['slack'];L=478.;E=F(J(O*(L-B)+.5));Q=128-E;d=H(F(J(O*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));T=F(S(128.+O*B+.5+(d-O)*L+.02));A=get_ret2d_exact_w(M,pmin=M.OP[Aw],B=M.OP[Av],odd=2,scale=O,bstep=.25);U=R(A[Bf]-A[AH])/H(A[AH],1e-30);V=R(A[Be]-A[AG])/H(A[AG],1e-30);W,e=A[Au](468.25,B,P);X=A[At](468.25,B,P);Y=N(1 for A in C(4501)if not(6<=F(J(O*(19.+A*.01)+.5))<=22 and R(F(J(O*(19.+A*.01)+.5))-O*(19.+A*.01))<=.5+1e-12));I=c({A[1]for A in M.load_data()['pool_quad']['bins']if A[2]});Z=N(1 for C in I if D(A[K](C,B,.25,.016))==2);b=AL(1<=D(A[K](C,B,.25,.016))<=2 for C in I)and Z>=18;return g(ok=E<=128 and Q>=0 and T<=255 and U<.0005 and V<.0005 and Y==0 and .9<X<a and e<=W and b,slack=B,bstep=A[Bd],W_max=A['W_MAX'],pad_bits=G(A['pad'],4),u8_thr_max=E,u8_init_min=Q,u8_max_val=T,rg_marg_err=G(U,8),sf_marg_err=G(V,8),wp_errs=Y,rg_468=G(X,6),sf_468=G(W,10),jump_bins_split=Z,n_ng_bins=D(I),cm1_eps_b_segs_ok=b)
Ap=I
PJ719_ON=True
A8={}
def get_exact_23_classes():
	V=bool(PJ719_ON)
	if V in A8:return A8[V]
	u=6;M={(0,0):B(1,2)};v=B(1,2)
	for R in C(1,u):w=B(1,3**R);M[2,R]=w;v-=w
	M[2,u]=v;assert N(M.values())==1
	def S(x,y):
		A={}
		for((D,E),F)in x.items():
			for((G,H),I)in y.items():C=D+G,E+H;A[C]=A.get(C,B(0))+F*I
		return A
	x=S(S(S(M,M),M),{(0,0):B(27,28),(6,0):B(1,28)});assert N(x.values())==1;e={}
	for((G,H),A)in x.items():R=n(G,12),n(H,12);e[R]=e.get(R,B(0))+A
	A3=(B(7,9),0,0),(B(1,9),6,0),(B(7,72),0,6),(B(1,72),0,9);h=Z(B(2,3))+Z(B(45,14))*q;i=Z(B(17,24))+Z(B(9,4))*q;W={}
	for(A4,K,L)in A3:
		for((G,H),A5)in e.items():W[K,L,G,H]=W.get((K,L,G,H),B(0))+A4*A5
	I=[];j=P;Y=P;a=P;k=B(0)
	if V:
		b,d=U(7.),U(19.)
		def y(q0,rf,rg,fd,km):
			A=q0;D={(0,0):B(A+1-rf-rg,A+1)};F=B(rf,A+1);G=B(rg,A+1)
			for E in C(1,km):H=B(rf,A+1)*B(A-1,A**E);I=B(rg,A+1)*B(A-1,A**E);D[E*fd,0]=H;D[0,E*fd]=I;F-=H;G-=I
			D[km*fd,0]=F;D[0,km*fd]=G;assert N(D.values())==1;return D
		def l(dd,zk):
			A={};D=B(0)
			for(E,C)in dd.items():
				if E==zk or Z(C)<1e-05:D+=C
				else:A[E]=C
			A[zk]=D;return A
		m=y(49,4,2,2,3);A6=l(S(S(m,m),m),(0,0));A7=l(y(19,4,2,1,4),(0,0));A9=l(W,(0,0,0,0));h+=Z(B(49,100))*b+Z(B(19,90))*d;i+=Z(B(49,200))*b+Z(B(19,180))*d;o={}
		for((p,r),s)in A6.items():
			for((AA,AB),AC)in A7.items():
				z=s*AC
				if z:T=p*b+AA*d,r*b+AB*d;o[T]=o.get(T,B(0))+z
		t={}
		for((K,L,G,H),AD)in A9.items():
			for((p,r),s)in o.items():A=AD*s;k+=A;T=(P,P)if Z(A)<1e-06 else(F(J((K+G*q+p)*64.))/64.,F(J((L+H*q+r)*64.))/64.);t[T]=t.get(T,B(0))+A
		for((O,Q),A)in c(t.items()):
			E=Z(A)
			if O==0 and Q==0:j+=E
			else:Y+=E*O;a+=E*Q;I.append((E,O,Q))
	else:
		for((K,L,G,H),A)in c(W.items()):
			k+=A;E=Z(A)
			if K==0 and L==0 and G==0 and H==0 or E<1e-05:j+=E
			else:O=K+G*q;Q=L+H*q;Y+=E*O;a+=E*Q;I.append((E,O,Q))
	I.insert(0,(j,P,P));A0=c({A[1]for A in I});A1=c({A[2]for A in I});AE={B:A for(A,B)in f(A0)};AF={B:A for(A,B)in f(A1)};AG=X((A,AE[B],AF[C])for(A,B,C)in I);assert k==1 and Y<=h+1e-12 and a<=i+1e-12;A2=g(classes=X(I),u_vf=X(A0),u_vg=X(A1),sparse_fg=AG,ex_f_bits=h,ex_g_bits=i,trunc_f_bits=Y,trunc_g_bits=a,n_classes=D(I));A8[V]=A2;return A2
def FL(M,seed=20261123):import verify_bn254_v6 as A;return A._et_verify(M,get_exact_23_classes(),seed)
def split_ntt3_parts(M,R,lf,lg):
	C=Z(1<<46);V=S(R/C);E={};J=P;F=P
	for(X,K,D,L,N)in(('f',M.KH_F_CAP,lf,448,7),('g',M.KH_G_CAP,lg,512,8)):Y=M.pbits(0,D,K);A=S(Y/64.);a=1.25506*2.**(.5*D)/(.5*D*W)+K*1.25506*2.**D/(D*W);O=S(U(a));G=L//24;B=(N+G)*C;b=S(U(B));c=3.*(M.ntt3_F(A)+M.ntt3_F(B));d=b*(M.ntt3_F(B)+M.mul2_F(B)+16.*B);e=G*C*(2.*(2.*L*(12.*N+16.))+2e4);f=G*C*1e2;g=O*(M.ntt3_F(A)+16.*A);h=R*6e5;i=R*35.*2.**19;Q=V*O*(c+d+e+f)+g+h+i;E[X]=Q;J+=Q;I=H(2,S(U(A)));j=Z(1<<I);T=3.*Z(1<<I-2);k=T if I>=3 and T>=A else j;F=H(F,28.*k+24.*A+32.*B+8.*C)
	E['total_ir']=J;E['ram_log2']=U(F);return E
def b1_delta_save_per_cell(M,raw_mult,p_min=24.,p_hi=A):
	B=p_min;J=[m.comb(3,A)*(2./9.)**A*(2./3.)**(3-A)/(512./729.)for A in C(4)];E=P;H=F(G((p_hi-B)*4));A=(p_hi-B)/H
	for K in C(H):
		D=B+(K+.5)*A;O=2.**(D+.5*A);Q=N(J[A]*p(-2.**32*(2./3.)**A/O)for A in C(4));I=L+AJ*Q
		if I<M.C_HIT_LO:E+=(M.C_HIT_LO-I)*log((D+.5*A)/(D-.5*A))
	return M._WKF*M.B1_PREF_COV*raw_mult*E
def _count_segs(Ad):
	J=re.compile('^\\s+[a-z][a-z0-9.]*\\b');E={};C=I;B=1
	for H in A_.ko(Ad):
		G=H.strip()
		if G.startswith(A3):C=G.split()[1];E.setdefault(C,0);B=1;continue
		if G.startswith(Ay):C=I;B=1;continue
		A=H.split(Ax,1)[0].rstrip()
		if C is I or not A.strip()or A.endswith(j):continue
		if A.strip().startswith('.rept'):B=F(A.strip().split()[1]);continue
		if A.strip().startswith('.irp'):B=D(A.strip().split(',')[1:]);continue
		if A.strip().startswith(AE):B=1;continue
		if A.strip().startswith('.'):continue
		if J.match(A):E[C]+=B
	return E
def verify_v32_all(M,kernels_path,seed=20261123):
	DO='x16_bfi_copy_page';DP='bf_errs';H2=D8;B0=seed;AW=kernels_path;B=Az.Random(B0);DQ=FL(M,seed=B0);DR=M._primes_upto(200)
	def Bw(arr):
		A=arr
		if D(A)==1:return A[0],I,I
		B=D(A)//2;C,E=Bw(A[:B]),Bw(A[B:]);return C[0]*E[0],C,E
	FO=Bw(DR);Bx=[]
	for c in C(64):
		B2=1
		for c in C(B.randint(3,9)):B2*=B.choice(DR)
		Bx.append(B2)
	def By(node,frags):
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
			C=m.gcd(A,Q%A)
			if C==1:L.append((B,A))
			elif C==A:K.append((B,A))
			else:
				O=C;D=A//C
				while b:
					M=m.gcd(D,C)
					if M==1:break
					O*=M;D//=M
				K.append((B,O))
				if D>1:L.append((B,D))
		return By(G,K)+By(P,L)
	FP=By(FO,DN(f(Bx)));DS={}
	for(v,w,Bz)in FP:DS.setdefault(v,[]).append((w,Bz))
	B_=0
	for(v,B2)in f(Bx):
		DT=1
		for(w,Bz)in DS[v]:DT*=w**Bz
		if DT!=B2:B_+=1
	Q=M.R_BN254;DU=K(M.P_BN254,10,Q);FQ=(1<<317)//Q;FR=DU*(1<<256)%Q;FS=-K(Q,-1,1<<64)&E
	def FT(a,b):
		A=0
		for B in C(4):D=a>>64*B&E;A+=D*b;F=A*FS&E;A=A+F*Q>>64
		if A>=Q:A-=Q
		return A
	def DV(A):
		D=A<0;C=-A if D else A;F=(C>>256<<3|C>>192>>61)&E;G=F*FQ>>64;B=C-G*Q
		if B>=Q:B-=Q
		if B>=Q:B-=Q
		assert 0<=B<Q;return Q-B if D and B else B
	C0=0
	for c in C(200):
		DW=B.randrange(-(1<<313),1<<313);DX=B.randrange(-(1<<313),1<<313);B3=B.randrange(-(1<<313),1<<313);FU=(DV(DW-B3)+FT(DV(DX+B3),FR))%Q;FV=(DW-B3+DU*(DX+B3))%Q
		if FU!=FV:C0+=1
	DY=323;import stor_bound as L;H3=L.main();H4=L.SB(L.QA_MAX);H5=F(L.cnt_b_up(L.QB_MAX+L.DELTA))+1;AX=L.K_STRIDES;C1=L.F;FW=L.dn(C1(314159265,100000000)**3/6);FX=L.dn(1/L.sqrt_up(L.det(L.G)));FY=L.sqrt_dn(L.QB_MAX*L.G_SC*C1(L.W_A,L.s)*C1(55100,100)**2)-L.E6.h;FZ=F(FW*FY**6*FX/2)-1;Fa=N(n(a,(1<<A)/Z(FZ))for A in AX);C2={};AY=I;Fb=A7,AU,AT,AS;DZ={A+B for A in Fb for B in('_pre','','_tail')}
	for Da in A_.ko(AW):
		C3=Da.strip()
		if C3.startswith(FK):AY=C3.split()[1];C2[AY]=[];continue
		if C3.startswith(Ay):AY=I;continue
		if AY in DZ:
			Db=Da.split(Ax,1)[0].strip()
			if Db:C2[AY].append(Db)
	import fd_bounds as AZ;A8=AZ.AL(AW)
	def l(sn,ents,bp,wa,r24=0,r25=0,r26=0):
		A=ents;I=A8.get(sn+'_pre',[])+A8.get(sn,[])+A8.get(sn+'_tail',[]);F={}
		if sn==A7:B=D(A)>>3<<3;J=A[:B];E=A[B:];G={8*A:J[A]for A in C(B)}|{(1<<20)+8*A:E[A]for A in C(D(E))};H={10:bp,19:wa&255,22:0,23:B*8,24:1<<20,25:(1<<20)+8*D(E)}
		else:G={8*B:A[B]for B in C(D(A))};H={10:bp,19:wa&255,22:0,23:8*D(A),24:r24,25:r25,26:r26}
		K,K,L=AZ.A1(I,H,G,bm=F);return F,L
	Fc=AL('#48'not in'\n'.join(C2.get(A,[]))for A in DZ);h=0 if Fc and AX==(49,52)and M.C_LIST_B1>=5.77 else 1;C4=0
	for W in AX:
		X=1<<W
		for o in(4,8):
			for C5 in(1,-1):
				p=(1<<63)+(1<<60)if W==52 and o==8 and C5==-1 else B.randrange(1<<40,(1<<63)-o*X-16);A9=[]
				for c in C(16):Dc=B.randrange(o);V=B.randrange(1,X);d=Dc if C5>0 else o-1-Dc;A9.append((d,V,d<<W|V))
				Dd=o==8 and C5==1
				if Dd:A9[0],A9[1],A9[2],A9[3]=(1,1,1<<W|1),(0,X-1,X-1),(1,0,X),(7,X-1,7<<W|X-1)
				Aa,Ab=(0,1)if Dd else(B.randrange(o),B.randrange(o));x=B.randrange(o);Ac=B.randrange(x,o);B4=[A[2]for A in A9];(Fd,H6),(Fe,H7),(Ff,H8),(Fg,H9)=l(A7,B4,p,13),l(AU,B4,p,13,r25=(Aa+1<<W)-1),l(AT,B4,p,13,r25=Ab<<W),l(AS,B4,p,13,r24=W,r25=x,r26=Ac-x);C6,C7,C8,C9={},{},{},{}
				for(d,V,De)in A9:
					C4+=1;Y=p+d*X+V
					if De>=1<<55 or p+De!=Y or Y>=1<<64:h+=1
					C6[Y]=C6.get(Y,0)+13&255
					if d<=Aa:C7[Y]=C7.get(Y,0)+13&255
					if d>=Ab:C8[Y]=C8.get(Y,0)+13&255
					if x<=d<=Ac:C9[Y]=C9.get(Y,0)+13&255
				if Fd!=C6 or Fe!=C7 or Ff!=C8 or Fg!=C9:h+=1
	for W in AX:
		X=1<<W;p=1<<50;Aa,Ab,x,Ac=3,2,1,5
		for AA in(0,1,7,8,15,16,17,19,31,33,64,71):
			Df=[(B.randrange(8),B.randrange(1,X))for A in C(AA)];Fh=[A<<W|B for(A,B)in Df]
			for(B5,B6,CA,CB,Fi)in((A7,{},lambda j:b,146./64.,16.5),(AU,g(r25=(Aa+1<<W)-1),lambda j:j<=Aa,74./16.,11.55),(AT,g(r25=Ab<<W),lambda j:j>=Ab,74./16.,11.55),(AS,g(r24=W,r25=x,r26=Ac-x),lambda j:x<=j<=Ac,106./16.,11.55)):
				Fj,Fk=l(B5,Fh,p,13,**B6);CC={}
				for(d,V)in Df:
					if CA(d):Y=p+d*X+V;CC[Y]=CC.get(Y,0)+13&255
				if Fj!=CC or Fk>CB*AA+Fi:h+=1
	Fl=A8[DO]+A8[D7]
	def B7(B6,s0,r,DE=64):A=g(B6);B,A,C=AZ.A1(Fl,{11:r,15:s0,25:DE,8:16384},A);return{A:B for(A,B)in A.items()if A<16384},B,C
	for k in(0,1,2,3,7,8,15,16,63,64,65,127,128,129,255,256,1968):
		y=1<<40;z={y+8*A:3405643776+A for A in C(k)};Fm,B8,Dg=B7(z,y,k);Dh=k>>3<<3
		if AN(Fm.values())!=AN(z.values())or B8[25]>B8[8]or B8[25]!=64+8*Dh or B8[8]!=16384-8*(k-Dh)or Dg>k*(34./64.)+18.5+1e-09:h+=1
		if k==1968 and(Dg+59.)/1968.>.585:h+=1
	y=1<<40;Di=2005;z={y+8*A:3405643776+A for A in C(Di)};Fn,B9,c=B7(z,y,1968)
	if B9[15]&63 or B9[15]!=y+15744 or B9[8]!=16384:h+=1
	Fo,BA,c=B7(z,B9[15],Di-1968)
	if AN(A5(Fn.values())+A5(Fo.values()))!=AN(z.values())or BA[25]>BA[8]or BA[25]!=320 or BA[8]!=16344:h+=1
	for AA in(0,1,7,8,15,19,37,71):
		Ad=41;X=1<<Ad;CD=1<<50;Dj,Dk,CE,Dl=3,2,1,5;Dm=[(B.randrange(8),B.randrange(1,X))for A in C(AA)];Fp=[A<<Ad|B for(A,B)in Dm];z={y+8*A:Fp[A]for A in C(AA)};Dn,Do,c=B7(z,y,AA);Fq=[Dn[A]for A in C(64,Do[25],8)];Fr=[Dn[A]for A in C(Do[8],16384,8)]
		for(B5,B6,CA,CB)in((AU,g(r25=(Dj+1<<Ad)-1),lambda j:j<=Dj,74./16.),(AT,g(r25=Dk<<Ad),lambda j:j>=Dk,74./16.),(AS,g(r24=Ad,r25=CE,r26=Dl-CE),lambda j:CE<=j<=Dl,106./16.)):
			Fs,Ft=l(B5,Fq,CD,13,**B6);Fu,Fv=l(B5,Fr,CD,13,**B6);CF=g(Fs)
			for(Dp,Fw)in Fu.items():CF[Dp]=CF.get(Dp,0)+Fw&255
			CG={}
			for(Dq,Fx)in Dm:
				if CA(Dq):Dr=CD+Dq*X+Fx;CG[Dr]=CG.get(Dr,0)+13&255
			if CF!=CG or Ft+Fv>CB*AA+23.1:h+=1
	Ds=[(B.randrange(8),B.randrange(1,1<<41))for A in C(33)];Dt=[A<<41|B for(A,B)in Ds];Fy,Fz=l(A7,Dt[:19],1<<50,13);F_,G0=l(A7,Dt[19:],1<<50,13);CH=g(Fy)
	for(Ae,G1)in F_.items():CH[Ae]=CH.get(Ae,0)+G1&255
	CI={}
	for(d,V)in Ds:Ae=(1<<50)+(d<<41)+V;CI[Ae]=CI.get(Ae,0)+13&255
	if CH!=CI or Fz+G0>33*(146./64.)+33.:h+=1
	CJ=0;BB=[10,250,(1<<32)+500,(1<<32)+900,(1<<33)+1200,(1<<33)+1205,(1<<33)+1299,(1<<33)+1400,(1<<33)+1555];BC=[];CK=BB[0];BD=[0];CL=BB[0]
	for V in BB[1:]:
		Du=V-CL
		if Du>=1<<32:BC.append((CK,BD));CK=V;BD=[0];CL=V
		else:BD.append(Du);CL=V
	BC.append((CK,BD));CM=1<<50;CN=17;Af={};CO={}
	for V in BB:CO[CM+V]=CO.get(CM+V,0)+CN&255
	for(G2,Ag)in BC:
		A0=CM+G2
		for BE in C(0,D(Ag),2):
			Dv=Ag[BE]|(Ag[BE+1]<<32 if BE+1<D(Ag)else 0);A0=A0+(Dv&4294967295)&E;Af[A0]=Af.get(A0,0)+CN&255
			if BE+1<D(Ag):A0=A0+(Dv>>32)&E;Af[A0]=Af.get(A0,0)+CN&255
	if Af!=CO or D(BC)!=3:CJ+=1
	Dw=M.load_data()[D9];Dx=Dw['GA'][0][0]/3.;G3=n(R(Z(M.U_BN254+1)*complex(A,B)+2.)for(A,B)in Dw['EMB_W']);Dy=572.**2*M.QA_MAX/Dx;G4=782.76**2*M.QB_MAX/Dx;G5=a/(Dy*Dy);Dz=G4/(G3*G5);D_=H(6.*U(a+Dz),-6.*U(a-Dz));q=M.OP['slack'];E0=478.;CP=F(J(O*(E0-q)+.5));E1=128-CP;G6=H(F(J(O*(24.+A*.01)+.5))/(24.+A*.01)for A in C(3701));E2=F(S(128.+O*q+.5+(G6-O)*E0+.02));e=get_ret2d_u8(M,pmin=M.OP[Aw],B=M.OP[Av],odd=2);E3=R(e[Bf]-e[AH])/H(e[AH],1e-30);E4=R(e[Be]-e[AG])/H(e[AG],1e-30);E5,G7=e[DM](468,q);G8=e[DL](468,q);G9=e['ret_1d_sf'].survivor_upper(468.,q,ex=P);BF,BG=e[Bd],e['dstep'];BH=0
	for E6 in[24.51]+[24.+A*.01 for A in C(3701)]:
		CQ=F(J(O*E6+.5));CR=G(E6/BF);E7=CR*BF-CQ/O
		if CR*BF-S(E7/BG)*BG>CQ/O+1e-12:BH+=1
		if CR*BF-J(E7/BG)*BG<CQ/O-1e-12:BH+=1
	E8=M.rho(33.5);E9=M.rho(4e1);EA=1e-60<E8<1e-55 and 1e-75<E9<1e-70 and D(M.rho_tab_1024())>=41984;EB=get_ret2d_u8(M,pmin=14,B=3e1,odd=2,max_bits=60);GA=M._primes_upto(600);EC=M._isp;GB=M._brent;Ah={}
	def ED(n_v):
		C=n_v
		if C in Ah:return Ah[C]
		B=C;A={}
		for D in GA:
			if D*D>B:break
			if B%D==0:
				G=0
				while B%D==0:B//=D;G+=1
				A[D]=G
		if B==1:Ah[C]=A;return A
		if EC(B):A[B]=1;Ah[C]=A;return A
		F=[B]
		while F:
			E=F.pop()
			if E==1:continue
			if EC(E):A[E]=A.get(E,0)+1
			else:H=GB(E);F.append(H);F.append(E//H)
		Ah[C]=A;return A
	CS=600;AI=22.;BI=EE=EF=0;GC=F(2.**49.5);GD=1<<50;GE=Az.Random(B0^23100)
	for c in C(CS):
		while b:
			CT=GE.randrange(GC,GD)
			if CT%6 in(1,5):break
		EG=ED(CT);GF=N(F(J(O*U(A)+.5))for A in EG if 1<<14<=A<1<<30);GG=F(J(O*(U(CT)-AI)+.5));EH=GF>=GG
		if EH:EF+=1
		if AL(A<1<<30 for A in EG):
			BI+=1
			if EH:EE+=1
	BJ=EE/H(1,BI);HA=B1(BJ*(a-BJ)/H(1,BI));BK=EF/Z(CS);HB=B1(BK*(a-BK)/Z(CS));EI=EB[DL](50,AI);EJ,c=EB[DM](49,AI);EK=BI>=200 and BJ>=EI and BK<=EJ;i=get_ret2d_exact_w(M,pmin=M.OP[Aw],B=M.OP[Av],odd=2,scale=O,bstep=.5);EL=get_ret2d_exact_w(M,pmin=M.OP[Aw],B=M.OP[Av],odd=2,scale=O,bstep=1.);EM=R(i[Bf]-i[AH])/H(i[AH],1e-30);EN=R(i[Be]-i[AG])/H(i[AG],1e-30);CU,GH=i[Au](468.25,q,P);CV=i[At](468.25,q,P);CW,c=EL[Au](468.25,q,P);EO=EL[At](468.25,q,P);CX=0
	for GI in C(4501):
		EP=19.+GI*.01;EQ=F(J(O*EP+.5))
		if not(6<=EQ<=22 and R(EQ-O*EP)<=.5+1e-12):CX+=1
	ER=get_ret2d_exact_w(M,pmin=14,B=3e1,odd=2,scale=O,bstep=.5,max_bits=60);GJ=Az.Random(B0^23100);CY=0;CZ=Ca=Cb=Cc=P
	for GK in C(8):
		BL=46.+.5*GK;GL=BL+.5;GM,GN=F(2.**BL),F(2.**GL);ES=ER[At](BL+.25,AI,P);ET,c=ER[Au](BL+.25,AI,P);Cd=150;Ce=EU=EV=0
		for c in C(Cd):
			while b:
				Cf=GJ.randrange(GM,GN)
				if Cf%6 in(1,5):break
			EW=ED(Cf);GO=N(F(J(O*U(A)+.5))for A in EW if 1<<14<=A<1<<30);GP=F(J(O*(U(Cf)-AI)+.5));EX=GO>=GP
			if EX:EV+=1
			if AL(A<1<<30 for A in EW):
				Ce+=1
				if EX:EU+=1
		BM=EU/H(1,Ce);GQ=B1(BM*(a-BM)/H(1,Ce));BN=EV/Z(Cd);GR=B1(BN*(a-BN)/Z(Cd));CZ+=BM;Ca+=ES;Cb+=BN;Cc+=ET
		if BM+2.5*GQ>=ES and BN-2.5*GR<=ET:CY+=1
	EY=R(CV-EO)<.002 and R(CU-CW)/H(CW,1e-30)<.03;EZ=EM<.0005 and EN<.0005 and CX==0 and .9<CV<a and GH<=CU and EY and CY==8 and CZ/8.>=Ca/8. and Cb/8.<=Cc/8.;BO=0;Cg=0;Ea=[(A*7+13)%729<<3|A*3+5&7 for A in C(729)for B in C(8)]
	for BP in C(729):
		GS=Ea[BP<<3]
		for GT in C(8):
			if Ea[BP<<3|GT]!=GS:Cg+=1
	Eb={}
	for Ai in C(8):
		for BQ in(-4194304,-4194303,-2100000,-1000001,-3,-2,-1,0,1,2,3,1234567,2100000,4194303):
			GU=BQ&4294967295;BP=(Ai*89+R(BQ))%729;GV=BP<<3|Ai;Ch=GU&~(7<<23)|(GV&7)<<23;GW=Ch-(1<<32)if Ch&1<<31 else Ch;v=(1<<26)+GW;GX=(Ai|Ai<<3)>>BQ%3&7
			if not 0<=v<1<<27:BO+=1;continue
			Ci=v-(1<<26);Cj=Ci>>23&7;Ec=Ci&8388607;Ed=Ec-(1<<23)if Ci<0 else Ec;Ee=(Cj|Cj<<3)>>Ed%3&7
			if Cj!=Ai or Ed!=BQ or Ee!=GX or v in Eb:BO+=1
			Eb[v]=Ee
	Ef=E3<.001 and E4<.001 and E5>=G9 and .9<G8<a and G7<=E5 and BH==0 and EK and EA;Eg=D_<=.02 and CP<=128 and E1>=0 and E2<=255 and Ef and BO==0 and Cg==0;Ck=0;k=128;GY=[128-B.randint(90,127)for A in C(k)];Aj=[GY[:]for A in C(8)];Eh=set()
	for r in C(8):
		for BR in C(k):
			if B.random()<.03:Aj[r][BR]=Aj[r][BR]+B.randint(100,130)&255
			if Aj[r][BR]&128:Eh.add((r,BR))
	Ei=set()
	for Cl in C(0,k,8):
		Ej=0
		for r in C(8):
			Ek=0
			for Ak in C(8):Ek|=Aj[r][Cl+Ak]<<8*Ak
			Ej|=Ek
		if Ej&0x8080808080808080:
			for r in C(8):
				for Ak in C(8):
					if Aj[r][Cl+Ak]&128:Ei.add((r,Cl+Ak))
	if Ei!=Eh:Ck+=1
	A=_count_segs(AW);Al=66./128.+109.5/1968.;El=A.get(AR)==19 and A.get(Bc)==16 and A.get(AQ)==139 and A.get(Bb)==8 and A.get(DO)==7 and A.get(AP)==78 and 66./128.+74./1968.<=.585 and M.C_SB_ENTER_X4>=64. and A.get(A7)==290 and A.get(AU)==74 and A.get(AT)==74 and A.get(AS)==106 and 29e1/128.+Al<=M.C_B2_INT_X4 and 74./16.+Al<=M.C_B2_BND1_HIT and 42./16.+Al<=M.C_B2_BND1_MISS and 106./16.+Al<=M.C_B2_BND_HIT and 74./16.+Al<=M.C_B2_BND_MISS and A.get(AO)==131 and A.get(AF)==645 and 773./4096.<=M.C_SCAN_G8 and A.get('init1_u8')==19 and A.get('scan1_u8')==85 and 101./512.<=M.C_SCAN_ZERO;GZ=M.pbits(0,62.9375,a);Cm=S(GZ/64.);Cn=8*Cm
	def Ga(m_v):A=H(2,S(U(m_v)));B=1<<A;C=3*(1<<A-2)if A>=3 else B;return C if A>=3 and C>=m_v else B
	def Co(m_v,m_base=1<<53):
		B=m_base;A=m_v
		if A<=B:return 2*(8*Ga(A))+2*(8*A)
		C=(A+1)//2;return H(Co(C,B),16*(C+2)+Co(C+2,B))
	Am=0
	for Em in C(61):
		Gb=N(S(Cm/(1<<A))for A in C(1,Em+1));En=H(1,S(Cm/(1<<Em)));Eo=8*Gb+8*(2*En)+Co(En)
		if Eo>Am:Am=Eo
	s,t,A2=M.NTT3_PRIMES;Ep=(1<<53)//2*(E*E)<s*t*A2;Gc=K(s,-1,t);Gd=K(s*t%A2,-1,A2);Eq={}
	for Cp in M.NTT3_PRIMES:
		Cq=3
		while K(Cq,(Cp-1)//2,Cp)==1:Cq+=1
		Eq[Cp]=Cq
	def u(A_v,N_v,p_v,inv_f=T):
		O=inv_f;E=N_v;A=p_v;L=K(Eq[A],(A-1)//E,A)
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
	An=[0];BS=[0]
	def Ao(nb):
		An[0]+=nb
		if An[0]>BS[0]:BS[0]=An[0]
	def Cr(nb):An[0]-=nb
	def Ge(A_v,B_v,m_o):
		I=B_v;J=A_v;B=m_o;A=1<<H(2,S(U(H(1,B))));Ao(16*A);D=u(J,A,s);F=u(I,A,s);P=u([D[A]*F[A]%s for A in C(A)],A,s,b)[:B];Ao(8*B);D=u(J,A,t);F=u(I,A,t);Q=u([D[A]*F[A]%t for A in C(A)],A,t,b)[:B];Ao(8*B);D=u(J,A,A2);F=u(I,A,A2);R=u([D[A]*F[A]%A2 for A in C(A)],A,A2,b)[:B];K=[0]*B;L=0
		for G in C(B):M=P[G];T=(Q[G]-M)*Gc%t;N=M+s*T;V=(R[G]-N)*Gd%A2;O=N+s*t*V+L;K[G]=O&E;L=O>>64
		Cr(16*B+16*A);return K
	def BT(A_v,B_v,m_o,m_base=8):
		V=B_v;W=A_v;O=m_base;I=m_o
		if I<=O:return Ge(W,V,I)
		e=(I+1)//2;B=(e+1)//2;P,Q=W[:B],W[B:];R,S=V[:B],V[B:];Z=BT(P,R,2*B,O);a=BT(Q,S,H(1,I-2*B),O);K=H(D(P),D(Q))+1;L=H(D(R),D(S))+1;M=K+L;Ao(8*(K+L+M));b=[0]*K;F=0
		for A in C(K):G=(P[A]if A<D(P)else 0)+(Q[A]if A<D(Q)else 0)+F;b[A]=G&E;F=G>>64
		c=[0]*L;F=0
		for A in C(L):G=(R[A]if A<D(R)else 0)+(S[A]if A<D(S)else 0)+F;c[A]=G&E;F=G>>64
		T=BT(b,c,M,O)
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
		Cr(8*(K+L+M));return J
	Er=[B.randrange(1<<64)for A in C(32)];Es=[B.randrange(1<<64)for A in C(32)];Ao(1024);Gf=BT(Er,Es,64,m_base=8);Cr(1024)
	def Cs(L_v):
		A=0
		for B in C(D(L_v)-1,-1,-1):A=A<<64|L_v[B]
		return A
	Gg=Cs(Gf)==Cs(Er)*Cs(Es)and An[0]==0 and BS[0]<4096;Ct=M._primes_upto(8200)[:1024];assert D(Ct)==1024;A3=DN(Ct);Cu=N(A.bit_length()for A in A3)
	while D(A3)>1:A3=[A3[A]*A3[A+1]for A in C(0,D(A3),2)];Cu+=N(A.bit_length()for A in A3)
	Et=A3[0];BU=Et.bit_length();AJ=0;Ap=0
	def Cv(arr):
		A=arr;nonlocal AJ,Ap
		if D(A)==1:return A[0]
		B=D(A)//2;C=Cv(A[:B]);E=C.bit_length();AJ+=E
		if AJ>Ap:Ap=AJ
		F=Cv(A[B:]);AJ-=E;return C*F
	Gh=Cv(Ct);Gi=Am/Cn;Eu=Gh==Et and AJ==0 and Ap<1.02*BU and Ep and Gg and Am<5.*Cn and 8*Cn<1<<64 and Cu>9.*BU
	def BV(x):return x&E
	def Gj(a,b):A=(a&E)*(b&E);return A&E,A>>64&E
	def AB(x,n):x&=(1<<64*n)-1;return[x>>64*A&E for A in C(n)]
	def BW(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]&E
		return A
	def Gk(A):
		B=0
		while B<8 and A[B]==0:B+=1
		G=A[B];F=(G&-G).bit_length()-1;H=[0]*8
		for D in C(8):
			if D+B<8:I=A[D+B]>>F;J=A[D+B+1]<<64-F&E if F>0 and D+B+1<8 else 0;H[D]=I|J
		return H
	def Cw(a):A,B,B=AZ.A1(A8[D6],{0:a&E},{});assert BV(a*A[1])==1;return A[1]
	Ev=A.get(Bo,0)+8*(A.get(Bn,0)+A.get(Bm,0)+A.get(Bl,0)+A.get(Bk,0)+A.get(Bj,0))+A.get(Bi,0)+A.get(Bh,0)+A.get(Bg,0)+A.get(Bv,0)+20;Ew=[]
	for Gl in(Bo,Bn,Bm,Bl,Bk,Bj,Bi,Bh,Bg,Bv):Ew.extend(A8[Gl])
	def Ex(A,B,N,n0inv):D={4096+8*B:A[B]for B in C(8)}|{8192+8*A:B[A]for A in C(8)}|{12288+8*A:N[A]for A in C(8)};G,D,F=AZ.A1(Ew,{0:4096,1:8192,2:12288,3:n0inv&E,17:16384},D);assert F<=Ev;return[D.get(16384+8*A,0)for A in C(8)]
	def BX(A,B):
		F=[0]*8;D=0
		for E in C(8):
			G=A[E]-B[E]-D
			if G<0:F[E]=G+(1<<64);D=1
			else:F[E]=G;D=0
		return F,D
	def AK(X):return[X[A]>>1|(X[A+1]&1)<<63 for A in C(7)]+[X[7]>>1]
	def Ey(U_in,V_in):
		A=U_in[:];B=V_in[:]
		if not A1(A!=0 for A in B):return A,0
		C=0;E=0
		while b:
			C+=1
			if C>1024:return I,C
			if E==0:
				if B[0]&1==0:
					B=AK(B)
					if not A1(A!=0 for A in B):return I,C
				else:
					D,F=BX(B,A)
					if not F:
						B=AK(D)
						if not A1(A!=0 for A in B):return A,C
					else:
						D,G=BX(A,B)
						if G:return I,C
						A=AK(D)
						if not A1(A!=0 for A in A):return I,C
						E=1
			elif A[0]&1==0:
				A=AK(A)
				if not A1(A!=0 for A in A):return I,C
			else:
				D,F=BX(A,B)
				if not F:
					A=AK(D)
					if not A1(A!=0 for A in A):return B,C
				else:
					D,G=BX(B,A)
					if G:return I,C
					B=AK(D)
					if not A1(A!=0 for A in B):return I,C
					E=0
	def Gm(N_odd_L,g_L):
		L=Cw(g_L[0]);B=N_odd_L[:];I=[0]*8
		for A in C(8):
			J=BV(B[A]*L);I[A]=J;K=0;F=0
			for D in C(8-A):
				M,N=Gj(J,g_L[D]);G=M+K;K=N+(G>>64);G&=E;H=B[A+D]-G-F
				if H<0:B[A+D]=H+(1<<64);F=1
				else:B[A+D]=H;F=0
			if B[A]!=0:return
		return I
	AC=0;AM=0;Ez=M._primes_upto(64);E_=1
	for w in Ez:E_*=w
	Aq,AD=1,1
	while Aq+AD<1<<512:Aq,AD=AD,Aq+AD
	A4,Gn=(AD,Aq)if AD&1 else(Aq,AD);Go=[1<<480,1<<511,3**302,2**199*3**120*5**40*1000000007,(1<<479)-1,(1<<512)-2,A4,A4*2 if A4*2<1<<512 else A4-1]+[B.randrange(1<<470,1<<512)for A in C(56)]
	for F0 in Go:
		Ar=Gk(AB(F0,8));Cx=BW(Ar)
		if Cx&1!=1:AC+=1;continue
		Gp=E_%Cx
		if Cx==1:F1=1
		else:
			Gq=BV(-Cw(Ar[0]));BY=AB(Gp,8)
			for c in C(9):BY=Ex(BY,BY,Ar,Gq)
			F2,Cy=Ey(Ar,BY)
			if Cy>AM:AM=Cy
			if F2 is I or Cy>1024:AC+=1;continue
			F3=Gm(Ar,F2)
			if F3 is I:AC+=1;continue
			F1=BW(F3)
		Cz=F0
		for w in Ez:
			while Cz%w==0:Cz//=w
		if F1!=Cz:AC+=1
	for(F4,F5)in((A4,0),(A4,A4),(A4,Gn),((1<<512)-1,(1<<512)-3),((1<<511)+1,1),(((1<<255)-19)*((1<<255)-31),((1<<255)-19)*((1<<255)-101))):
		F6,C_=Ey(AB(F4,8),AB(F5,8))
		if C_>AM:AM=C_
		if F6 is I or C_>1024 or BW(F6)!=m.gcd(F4,F5):AC+=1
	Gr=DK,DJ,DI,Bu,Bo,Bn,Bm,Bl,Bk,Bj,Bi,Bh,Bg,Bv,DH,AV,Bt,Bs,Br,DG,DF,DE,DD,Bq,Bp,DC,DB;Gs=AL(A.get(B,0)>0 for B in Gr)and(A.get(AV)==A.get(DG)==1 and A.get(Bt)==A.get(DF)==26 and A.get(Bs)==A.get(DE)==17 and A.get(Br)==A.get(DD)==9 and A.get(Bq)==A.get(Bp)==4);Gt=8*A.get(DK,0)+A.get(DJ,0)+8*A.get(DI,0)+10;Gu=A.get(Bu,0)+2+9*Ev
	for(D0,F7,F8)in(((1<<512)-1,(1<<512)-2,(1<<512)-2),((1<<512)-3,(1<<512)-4,(1<<512)-4),((1<<511)+1,1<<511,1<<511)):
		F9=AB(D0,8);Gv=BV(-Cw(F9[0]));Gw=BW(Ex(AB(F7,8),AB(F8,8),F9,Gv))
		if Gw!=F7*F8*K(1<<512,-1,D0)%D0:AC+=1
	FA=H(A.get(AV,0)+A.get(Bt,0),A.get(AV,0)+9+A.get(Bs,0),A.get(AV,0)+A.get(Br,0));Gx=A.get(DH,0)+1024*FA+H(A.get(Bq,0),A.get(Bp,0))+1;Gy=A.get(Bu,0)+8*A.get(DC,0)+36*A.get(DB,0)+20;FB=Gt+Gu+Gx+Gy;FC=Gs and AC==0 and AM<=1024 and FB<=M.C_SRT_G_LEAF
	def D1(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]
		return A
	def Gz(A,B):
		K,H=D(A),D(B);F=[0]*(K+H)
		for G in C(K):
			M=A[G];I=0
			for J in C(H):L=M*B[J]+F[G+J]+I;F[G+J]=L&E;I=L>>64
			F[G+H]=I
		return F
	def FD(A,B):
		I=H(D(A),D(B));F=[0]*(I+1);J=0
		for G in C(I):K=(A[G]if G<D(A)else 0)+(B[G]if G<D(B)else 0)+J;F[G]=K&E;J=K>>64
		F[I]=J
		while D(F)>1 and F[-1]==0:F.pop()
		return F
	def As(A,B):
		E=[0]*D(A);G=0
		for F in C(D(A)):
			H=A[F]-(B[F]if F<D(B)else 0)-G
			if H<0:E[F]=H+(1<<64);G=1
			else:E[F]=H;G=0
		assert G==0
		while D(E)>1 and E[-1]==0:E.pop()
		return E
	def FE(A,B):
		E,F=D(A),D(B)
		while E>0 and A[E-1]==0:E-=1
		while F>0 and B[F-1]==0:F-=1
		if E!=F:return 1 if E>F else-1
		for G in C(E-1,-1,-1):
			if A[G]!=B[G]:return 1 if A[G]>B[G]else-1
		return 0
	def BZ(A,B):
		Q=H(D(A),D(B))
		if Q<=16:return Gz(A,B)
		F=Q//2;G,I=A[:F],A[F:];J,K=B[:F],B[F:];R=BZ(G,J);S=BZ(I,K);T=FE(I,G);U=FE(K,J);V=As(I,G)if T>=0 else As(G,I);W=As(K,J)if U>=0 else As(J,K);assert D(V)<=H(D(G),D(I))and D(W)<=H(D(J),D(K));X=BZ(V,W);Y=FD(R,S);a=As(Y,X)if T*U>=0 else FD(Y,X);C=[0]*(D(A)+D(B))
		for(N,Z)in((0,R),(F,a),(2*F,S)):
			L=0
			for(P,b)in f(Z):
				if N+P<D(C):M=C[N+P]+b+L;C[N+P]=M&E;L=M>>64
			O=N+D(Z)
			while L and O<D(C):M=C[O]+L;C[O]=M&E;L=M>>64;O+=1
		return C
	D2=0
	for D3 in C(200):
		Ba=(4,8,12,16,20,24,32,48,64)[D3%9];FF=[E]*Ba if D3<9 else[B.randrange(1<<64)for A in C(Ba)];FG=[E]*Ba if D3<9 else[B.randrange(1<<64)for A in C(Ba)];G_=D1(BZ(FF,FG));H0=D1(FF)*D1(FG)
		if G_!=H0:D2+=1
	D4=A.get('mul4_sb',-1);FH=D2==0 and D4==105 and D4<=F(M._kar_sb(4));j=FM(M,A,B);FI=j[A6];AE=FN(M,AW);FJ=AE[A6];D5=verify_ls64_kernels(AW,full=b);H1=DQ[A6]and B_==0 and C0==0 and DY<=M.OP[DA]and h==0 and C4==128 and CJ==0 and Eg and EZ and Ck==0 and El and Eu and FC and FH and FI and FJ and D5[A6];return g(ok=H1,ls64_kernels_ok=D5[A6],ls64_kernels=D5,adic3_exact=DQ,ntt3_split_proto_errs=B_,ctail_lazy_errs=C0,ctail_lazy_ops=DY,ctail_budget=M.OP[DA],bfi_b2_errs=h,bfi_b2_cases=C4,b2_prefix_mult=G(Fa,4),b2_active_ks=AX,delta_b1_errs=CJ,ng_diff_ub_bits=G(D_,6),u8_scale=O,u8_thr_max=CP,u8_init_min=E1,u8_max_val=E2,ret2d_m_margin_bits=G(e['m_margin'],6),ret2d_rg_marg_err=G(E3,8),ret2d_sf_marg_err=G(E4,8),ret2d_per_prime_errs=BH,ret2d_mc_ok=EK,ret2d_mc_emp_rg=G(BJ,4),ret2d_mc_mod_rg=G(EI,4),ret2d_mc_emp_sf=G(BK,4),ret2d_mc_mod_sf=G(EJ,4),exact_w2d_ok=EZ,exact_w2d_bstep=i[Bd],exact_w2d_W_max=i['W_MAX'],exact_w2d_pad_bits=G(i['pad'],4),exact_w2d_rg_marg_err=G(EM,8),exact_w2d_sf_marg_err=G(EN,8),exact_w2d_wp_errs=CX,exact_w2d_bstep_sens_ok=EY,exact_w2d_rg468_b05=G(CV,6),exact_w2d_rg468_b10=G(EO,6),exact_w2d_sf468_b05=G(CU,10),exact_w2d_sf468_b10=G(CW,10),exact_w2d_mc_bins_ok=CY,exact_w2d_mc_emp_rg_mean=G(CZ/8.,4),exact_w2d_mc_mod_rg_mean=G(Ca/8.,4),exact_w2d_mc_emp_sf_mean=G(Cb/8.,4),exact_w2d_mc_mod_sf_mean=G(Cc/8.,4),rho_tail_ok=EA,rho_335=f"{E8:.6e}",rho_400=f"{E9:.6e}",rot_tab_2s_errs=BO,step1_tab_8192_inv_errs=Cg,sf_uses_survivor_upper_ok=Ef,u16_range_ok=Eg,scan8_u16_errs=Ck,b1_delta_ops_ok=El,boot_df_tree_ok=Eu,boot_df_stack_ratio=G(Ap/BU,4),boot_df_peak_ratio=G(Gi,4),boot_df_prod_peak_log2=G(U(Am),4),boot_kar_ntt3_live_peak_ratio=G(BS[0]/512,4),ntt3_crt_no_ovf=Ep,boot_full_tree_ratio=G(Cu/BU,2),srt_g_leaf_ok=FC,srt_g_leaf_9sq_wc_ops=F(FB),srt_g_leaf_budget=M.C_SRT_G_LEAF,bingcd8_max_iters=AM,bingcd8_iter_wc_ops=FA,mul_kar_sb_ok=FH,mul_kar_sb_errs=D2,mul4_sb_ops=D4,v37_ntt_ok=FI,v37_r4_inner=j['r4_in'],v37_r4_hoist_x2=j['r4_ho'],v37_r3=j['r3'],v37_r5=j['r5'],v37_r4_blend=j['c_bl'],v37_r3_lin=j['c_r3'],v37_r5_lin=j['c_r5'],v37_bf_errs=j[DP],v37_conv_errs=j[DP]if 0 else j['conv_errs'],v39_emit8_ok=FJ,v39_emit9_only_ok=AE['emit9_only_ok'],v39_b_init_weierstrass_bits=AE['b_init_weierstrass_bits'],v39_b_init_naive_bits=AE['b_init_naive_bits'],v39_emit8_b1cpu_errs=AE['cpu_errs'],v39_max_rows_per_Cs=AE['max_rows'],v39_skew_e0_ok=AE['skew_e0_ok'],v40_descent_ok=b,v40_descent=g(status='not_run',how_to_run={'part':'diagnostics'}))
def FM(M,segs,rng):
	AG='r2_s0_inv_ls64';AH='r2_s0_fwd_ls64';AJ='r4_s0_signed_x4';AK='ntt3_crt_garner';AM='ntt2_crt_garner';y='ntt_pwise_mont';p=segs;J=rng;H=(1<<64)-1;q=lambda k:p.get(k,-1);AN=q('r4_4clamp_inner_tw');z,A0,Ai,A2=[q('r4_4clamp_hoist_tw_x'+A)for A in('2','4','8','16')];Aj,Ak,Al,A3=[q('r4_noclamp_hoist_tw_x'+A)for A in('2','4','8','16')];A4,A5,A6,Am,AO,AP,m,n,An,Ao=[q(A)for A in(AJ,AH,AG,'r4_s0','r4_s0_x2','r2_s0_x2','r3_shoup_signed','r5_shoup_signed','r3_shoup_bfly','r5_shoup_bfly')];A7,A8=9.*A2/128.,9.*A3/128.;Ap=.5*(A7+A8);Aq=9.*A4/32.;Ar=(18.*A5/16.+9.*A6/16.)/3.;As=lambda B:(Aq+sum(A8 if A&1 else A7 for A in C(1,B//2)))/(B//2)if B%2==0 else(Ar+sum(2.*(A7 if A&1 else A8)for A in C(B//2)))/B;At=V(9.*AO/16.,(9.*AP/4.+2.*(9.*z/16.))/3.,9.*A0/32.);AQ=V([Ap]+[As(A)for A in C(5,54)])
	def AR(n):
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
	def Au(p):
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
	def f(x,ri,p):return x-(x*ri>>64)*p
	def B(x,w,p):
		w%=p
		if w>p//2:w-=p
		A=(w*(1<<64)+p//2)//p;return x*w-(x*A>>64)*p
	def A9(a,ws,J,p,cl=b):K=((1<<64)+p//2)//p;A=f(a[0],K,p)if cl else a[0];C=B(a[1],ws[0],p);D=B(a[2],-ws[1],p);E=B(a[3],-ws[2],p);F,G=A-D,A+D;H,I=C-E,B(C+E,J,p);return F+H,G+I,F-H,G-I
	def AS(a,ws,c1,c2v,p):H=((1<<64)+p//2)//p;A=f(a[0],H,p);C=B(a[1],ws[0],p);D=B(a[2],ws[1],p);E=C+D;I=B(E,c1,p);F=B(C-D,c2v,p);G=A+I;return A+E,G+F,G-F
	def AT(w3,p):A=(p+1)//2;return(p-A)%p,(w3-w3*w3%p)*A%p
	def AU(w5,p):A=w5;C=A*A%p;D=C*A%p;F=D*A%p;B=(p+1)//2;G=B*B%p;I=-G%p;J=(A+F-C-D)*G%p;H=(A-F)*B%p;E=(C-D)*B%p;return I,J,E,(H-E)%p,-(H+E)%p
	def AV(a,ws,cs,p):D=cs;R=((1<<64)+p//2)//p;E=f(a[0],R,p);A=[B(a[A+1],ws[A],p)for A in C(4)];F,G=A[0]+A[3],A[1]+A[2];H,I=A[0]-A[3],A[1]-A[2];J=F+G;K=E+B(J,D[0],p);L=B(F-G,D[1],p);M,N=K+L,K-L;O=B(H+I,D[2],p);P,Q=O+B(H,D[3],p),O+B(I,D[4],p);return E+J,M+P,N+Q,N-Q,M-P
	O,L=M.NTT2_52_PRIMES;Av=AL(AR(A)and(A-1)%(1<<53)==0 and 62*A<10*(1<<63)for A in M.NTT3_PRIMES)and AL(AR(A)and(A-1)%(15*(1<<40))==0 and 62*A<10*(1<<63)for A in M.NTT2_52_PRIMES)and O*L>(1<<18)*((1<<50)-1)**2*3;r={A:Au(A)for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES};c=0
	for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		AA=r[A];o=K(AA,(A-1)//4,A);s=((1<<64)+A//2)//A
		for U in C(256):
			E=w(5.8*A);Q=[E if U>>A&1 else-E for A in C(4)]if U<16 else[J.randrange(-E,E)for A in C(4)];W=[J.randrange(A)for B in C(3)];P=A9(Q,W,o,A,b);F=[Q[0]%A]+[Q[B+1]*W[B]%A for B in C(3)];AB=lambda z:[(z[0]+z[2]+z[1]+z[3])%A,(z[0]-z[2]+o*(z[1]-z[3]))%A,(z[0]+z[2]-z[1]-z[3])%A,(z[0]-z[2]-o*(z[1]-z[3]))%A]
			if x(P)<-3.*A or V(P)>3.6*A or[B%A for B in P]!=AB(F):c+=1
			AW=A9(P,W,o,A,T);Aw=[P[0]%A]+[P[B+1]*W[B]%A for B in C(3)]
			if V(R(A)for A in AW)>=6.1*A or[B%A for B in AW]!=AB(Aw):c+=1
			d=[4*A if U>>B&1 else-4*A for B in C(4)]if U<16 else[J.randrange(-4*A,4*A)for B in C(4)];AX,AY,AZ,Aa=f(d[0],s,A),f(d[1],s,A),d[2]+(d[2]*-s>>64)*A,d[3]+(d[3]*-s>>64)*A;Z=AX+AZ,AX-AZ,AY+Aa,B(AY-Aa,o,A);AC=Z[0]+Z[2],Z[1]+Z[3],Z[0]-Z[2],Z[1]-Z[3]
			if x(AC)<-3.*A or V(AC)>3.6*A or[B%A for B in AC]!=AB(d):c+=1
		if(A-1)%3==0:
			e=K(AA,(A-1)//3,A);Ax=AT(e,A)
			for U in C(128):
				E=w(5.8*A);Q=[E if U>>A&1 else-E for A in C(3)]if U<8 else[J.randrange(-E,E)for A in C(3)];W=[J.randrange(A)for B in C(2)];P=AS(Q,W,*Ax,A);F=[Q[0]%A]+[Q[B+1]*W[B]%A for B in C(2)]
				if V(R(A)for A in P)>=5.8*A or[B%A for B in P]!=[(F[0]+F[1]+F[2])%A,(F[0]+e*F[1]+e*e*F[2])%A,(F[0]+e*e*F[1]+e*F[2])%A]:c+=1
		if(A-1)%5==0:
			Ab=K(AA,(A-1)//5,A);Ay=AU(Ab,A)
			for U in C(128):
				E=w(5.8*A);Q=[E if U>>A&1 else-E for A in C(5)]if U<32 else[J.randrange(-E,E)for A in C(5)];W=[J.randrange(A)for B in C(4)];P=AV(Q,W,Ay,A);F=[Q[0]%A]+[Q[B+1]*W[B]%A for B in C(4)]
				if V(R(A)for A in P)>=5.8*A or[B%A for B in P]!=[N(F[B]*K(Ab,D*B,A)for B in C(5))%A for D in C(5)]:c+=1
	def Y(a,p,inv=T):
		E=D(a);A=K(r[p],(p-1)//E,p)
		if inv:A=K(A,p-2,p)
		def N(v,ws,dp=0):
			E=D(v)
			if E==1:return[v[0]]
			A=5 if E%5==0 else 3 if E%3==0 else 4 if E%4==0 else 2;L=E//A;T=[N(v[B::A],K(ws,A,p),dp+1)for B in C(A)];O=[0]*E;F=1;M=K(ws,L,p);U=AT(M,p)if A==3 else I;V=AU(M,p)if A==5 else I
			for P in C(L):
				G=[F]
				for W in C(A-2):G.append(G[-1]*F%p)
				H=[T[A][P]for A in C(A)]
				if A==5:J=AV(H,G,V,p)
				elif A==3:J=AS(H,G,*U,p)
				elif A==4:J=A9(H,G,M,p,dp%2==0)
				else:Q,R=f(H[0],((1<<64)+p//2)//p,p),B(H[1],F,p);J=Q+R,Q-R
				for S in C(A):O[P+S*L]=J[S]
				F=F*ws%p
			return O
		F=N([A%p for A in a],A)
		if inv:G=K(E,p-2,p);return[A*G%p for A in F]
		return[A%p for A in F]
	t=0;Az=K(O,L-2,L);X=1<<50
	for S in(12,20,24,30,48,60):
		a=S//2
		for Ac in(0,1):
			i=([X-1]*a if Ac==0 else[J.randrange(X)for A in C(a)])+[0]*(S-a);j=([X-1]*a if Ac==0 else[J.randrange(X)for A in C(a)])+[0]*(S-a);Ad=Y([A*B%O for(A,B)in h(Y(i,O),Y(j,O))],O,b);A_=Y([A*B%L for(A,B)in h(Y(i,L),Y(j,L))],L,b);AD=AE=0
			for u in C(S):Ae=Ad[u]+O*((A_[u]-Ad[u])*Az%L)+AE;AD|=(Ae&X-1)<<50*u;AE=Ae>>50
			AD|=AE<<50*S
			if AD!=N(i[A]<<50*A for A in C(a))*N(j[A]<<50*A for A in C(a)):t+=1
	for A in M.NTT3_PRIMES:
		for S in(16,32):
			i,j=[J.randrange(A)for B in C(S)],[J.randrange(A)for B in C(S)];B0=Y([B*C%A for(B,C)in h(Y(i,A),Y(j,A))],A,b)
			if B0!=[N(i[A]*j[(B-A)%S]for A in C(S))%A for B in C(S)]:t+=1
	def B1(kp):
		import fd_bounds as o;A0=o.AL(kp)
		def P(v):v&=H;return v-(1<<64)if v>=1<<63 else v
		def U(sn,rg,mm):A,C,B=o.A1(A0[sn],rg,mm);return B,A
		def I(vl,pr):B=pr;A=vl%B;A=A-B if A>B//2 else A;return A&H,(A*(1<<64)+B//2)//B&H
		W=0
		for B in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
			A1=K(B,-1,1<<64)&H;A2=K(1<<64,-1,B);Q=w(5.8*B);p=[-Q,-4*B,-B-1,-B,-1,0,1,B-1,B,4*B,Q,J.randrange(-Q,Q)];f=p+[J.randrange(-Q,Q)for A in C(20)];q=p[::-1]+[J.randrange(-Q,Q)for A in C(20)];E=k(f);D={}
			for A in C(E):D[8*A]=f[A]&H;D[4096+8*A]=q[A]&H
			U(y,{0:0,1:4096,2:8192,3:8*E,28:B,29:A1},D)
			for A in C(E):
				s=P(D[8192+8*A])
				if s%B!=f[A]*q[A]*A2%B or abs(s)>=4*B:W+=1
			g=((1<<64)+B//2)//B;h=K(r[B],(B-1)//4,B);A3,A4=I(h,B);F=[J.randrange(-4*B,4*B)for A in C(16)];D={8*A:F[A]&H for A in C(16)};U(AJ,{0:0,28:128,19:B,29:g,30:-g&H,2:A3,3:A4},D)
			for A in C(0,16,4):
				i=[P(D[8*(A+B)])for B in C(4)]
				if x(i)<-3.*B or V(i)>3.6*B or[A%B for A in i]!=[(F[A]+F[A+2]+F[A+1]+F[A+3])%B,(F[A]-F[A+2]+h*(F[A+1]-F[A+3]))%B,(F[A]+F[A+2]-F[A+1]-F[A+3])%B,(F[A]-F[A+2]-h*(F[A+1]-F[A+3]))%B]:W+=1
			a=[J.randrange(-2*B,2*B)for A in C(8)];D={8*A:a[A]&H for A in C(8)};U(AH,{0:0,28:64},D)
			for A in C(0,8,2):
				if P(D[8*A])!=a[A]+a[A+1]or P(D[8*(A+1)])!=a[A]-a[A+1]:W+=1
			D={8*A:F[A]&H for A in C(8)};U(AG,{0:0,16:64,19:B,20:g},D)
			for A in C(0,8,2):
				if P(D[8*A])%B!=(F[A]+F[A+1])%B or P(D[8*(A+1)])%B!=(F[A]-F[A+1])%B or V(abs(P(D[8*A])),abs(P(D[8*(A+1)])))>=2.6*B:W+=1
		def j(vc,pr,iv=T):A=pr;D=k(vc);B=K(r[A],(A-1)//D,A);B=K(B,A-2,A)if iv else B;return[N(vc[C]*K(B,E*C,A)for C in C(D))%A+J.randint(-4,4)*A for E in C(D)]
		def t(ps,f,g,D):
			B=[]
			for A in ps:F,G=j(f,A),j(g,A);E={8*A:F[A]&H for A in C(D)}|{4096+8*A:G[A]&H for A in C(D)};U(y,{0:0,1:4096,2:8192,3:8*D,28:A,29:K(A,-1,1<<64)&H},E);B.append(j([P(E[8192+8*A])for A in C(D)],A,b))
			return B
		A5,A6=I(K(O,-1,L),L)
		for E in(16,32):
			G=E//2
			for c in(0,1):
				d=([X-1]*G if c==0 else[J.randrange(X)for A in C(G)])+[0]*(E-G);e=([X-1]*G if c==0 else[J.randrange(X)for A in C(G)])+[0]*(E-G);Z=t((O,L),d,e,E);l,m=I((1<<64)*K(E,-1,O),O);F,n=I((1<<64)*K(E,-1,L),L);D={}
				for A in C(E):D[8*A]=Z[0][A]&H;D[4096+8*A]=Z[1][A]&H
				_,u=U(AM,{0:0,1:4096,2:8192,24:8*E,19:O,20:L,21:l,22:m,23:F,25:n,26:A5,27:A6,28:X-1,11:0,12:0},D)
				if N(D[8192+8*A]<<50*A for A in C(E))+(u[11]+(u[12]<<64)<<50*E)!=N(d[A]<<50*A for A in C(G))*N(e[A]<<50*A for A in C(G)):W+=1
		Y,R,S=M.NTT3_PRIMES;A7,A8=I(K(Y,-1,R),R);A9,AA=I(K(Y,-1,S),S);AB,AC=I(K(R,-1,S),S);v=Y*R
		for E in(16,32):
			G=E//2
			for c in(0,1):
				d=([H]*G if c==0 else[J.randrange(1<<64)for A in C(G)])+[0]*(E-G);e=([H]*G if c==0 else[J.randrange(1<<64)for A in C(G)])+[0]*(E-G);Z=t((Y,R,S),d,e,E);l,m=I((1<<64)*K(E,-1,Y),Y);F,n=I((1<<64)*K(E,-1,R),R);AD,AE=I((1<<64)*K(E,-1,S),S);D={}
				for A in C(E):D[8*A]=Z[0][A]&H;D[4096+8*A]=Z[1][A]&H;D[8192+8*A]=Z[2][A]&H
				for(AF,AL)in AI((l,m,F,n,AD,AE)):D[16384+8*AF]=AL&H
				_,z=U(AK,{0:0,1:4096,2:8192,3:12288,17:8*E,14:16384,19:Y,20:R,21:S,22:A7,23:A8,25:A9,26:AA,27:AB,28:AC,29:v&H,30:v>>64,12:0,13:0},D)
				if N(D[12288+8*A]<<64*A for A in C(E))+(z[12]+(z[13]<<64)<<64*E)!=N(d[A]<<64*A for A in C(G))*N(e[A]<<64*A for A in C(G)):W+=1
		return W
	AF,Af,Ag=p.get(y,-1),p.get(AM,-1),p.get(AK,-1);v=3.*AF/8.+Ag+12.;l=2.*AF/8.+Af/2.+4.;Ah=B1(Path(__file__).resolve().parent/D8);B2=AN==35 and z==54 and A0==106 and Ai==210 and A2==418 and Aj==50 and Ak==98 and Al==194 and A3==386 and A4==84 and A5==13 and A6==29 and Am==27 and AO==52 and AP==12 and m==30 and n==67 and An==36 and Ao==93 and At<=29.85 and AQ<=28.27 and AF==48 and Af==63 and Ag==61 and v<=91. and l<=48. and l+6.*m/3.<=108. and l+6.*n/5.<=129. and v+9.*m/3.<=181. and v+9.*n/5.<=212. and Ah==0 and Av and c==0 and t==0;return g(ok=B2,r4_in=AN,r4_ho=z,r4_ho_x4=A0,r4_ho_x16=A2,r4_nc_x16=A3,r4_s0_s=A4,r2_s0_f=A5,r2_s0_i=A6,r3=m,r5=n,c_bl=G(AQ,5),c_le3=G(v,2),c_le2=G(l,2),lin_emu_errs=Ah,c_r3=G(l+6.*m/3.,2),c_r5=G(l+6.*n/5.,2),bf_errs=c,conv_errs=t)
def FN(M,kernels_path):
	P='checks';Q='emit9_step1';S='max_rows_per_Cs';J='emit9_last';import stor_bound as A,v20_lat_b2 as U,v25_verify as r;from fractions import Fraction as V;X=M.verify_exhaustive_fd(R2=5e1);i=V(3,100000);B=A.main();Y=U.EMIT8_P_MIN==1<<41 and U.EMIT8_P_MAX==1<<64 and B[S]==1 and B['skew_stride_bytes']==262144 and B['epoch_buf_bytes']==524288 and B[P]['dummy_arena_ok']and A.N_SC==1+A.Ha_EXACT;Z=M.load_data()[D9];a=Z['GA'][0][0]/3.;k=x(R((M.U_BN254+1)*complex(A,B)+2)for(A,B)in Z['EMB_W']);c=1.00003*z(A.R_A_MAX)**2*z(A.QA_MAX+A.DELTA)/a;l=1.00003*756.**2*z(A.QB_MAX+A.DELTA)/a;m=4./(c*c);H=l/(k*m);d=2.*(-log(1.-H)/W);K=6.*(-log(1.-H)/W);e=H<.0004 and d<.0012 and K<.0035 and K<.004;C={};E=I;L=[];N=T
	for f in A_.ko(kernels_path):
		O=f.strip()
		if O.startswith(A3):E=O.split()[1];N=T;continue
		if O.startswith(Ay):
			if E==J:N=b
			E=I;continue
		F=f.split(Ax,1)[0].strip()
		if not F or F.endswith(j)or F.startswith('.'):continue
		if N and D(L)<2:L.append(F)
		if E in(AD,AC,Q,'emit9_step2','emit9_step3',J):C.setdefault(E,[]).append(F)
	n=L==['b.pl .Lk0_top','b .Ltop_2'];s=C.get(AD,[]);o=C.get(AC,[]);p=C.get(Q,[]);h=0 if D(p)==6 and D(C.get(J,[]))==4 and n and D(o)==2 else 1;q=X[A6]and V(str(X['eps_G_hi']))<i and B[A6]and Y and e and h==0;return g(ok=q,emit9_only_ok=Y,b_init_weierstrass_bits=G(d,6),b_init_naive_bits=G(K,6),b_init_rmax=G(H,8),b_init_pad_ok=e,cpu_errs=h,max_rows=B[S],skew_e0_ok=B[P]['emitter_lt_2_64'])
def verify_ls64_kernels(kernels_path,full=T):
	w='desc_zero16';n='desc_scan8_u8';x='b1_apply';p='emit8_apply';z='lat_apply';c='little';AA=z,p,x,AR,Bc,AQ,Bb,AP,v,AO,AF,w,n;d={};e=I;k=I;AB=0;q=[];AC=I;AD=[];A2=T;A4=0
	for AG in A_.ko(kernels_path):
		A0=AG.strip()
		if A0=='.arch armv8.7-a+ls64':A2=b;continue
		if A0.startswith(A3):e=A0.split()[1];d.setdefault(e,[]);continue
		if A0.startswith(Ay):e=I;continue
		if e not in AA:continue
		U=AG.split(Ax,1)[0].strip()
		if not U:continue
		if U.startswith(AX):k='r';AB=F(U.split()[1]);q=[];continue
		if U.startswith('.irp '):k='i';AH=U[5:].split(',');AC=AH[0].strip();AD=[A.strip()for A in AH[1:]];q=[];continue
		if U==AE:
			if k=='r':d[e].extend(q*AB)
			elif k=='i':
				for AU in AD:d[e].extend(A.replace('\\'+AC,AU)for A in q)
			k=I;continue
		(q if k else d[e]).append(U)
	for AV in AA:
		for U in d.get(AV,[]):
			if not U.endswith(j)and(U.split()[0]in('bl','blr')or A1(A in U for A in('x18','w18',' v0',' v1',' q0',' d0',' z0'))):A4+=1
	AI={B:([[A for A in A.replace('[',y).replace(']',y).replace(Ah,y).split()if A]if not A.endswith(j)else I for A in A],{A[B][:-1]:B for B in C(D(A))if A[B].endswith(j)})for(B,A)in d.items()}
	def O(sn,rg,mb,so=I,pc0=0):
		f='b.hi';e='ld64b';P=mb;V=d[sn];g,W=AI[sn];B=[0]*32;X=D(V);G=lambda t:F(t[1:]);Q=lambda g,q=8:F.from_bytes(P[g:g+q],c)
		def R(g,v,q=8):P[g:g+q]=(v&(1<<8*q)-1).to_bytes(q,c)
		for(L,h)in rg.items():B[L]=h&E
		O=S=T;M=pc0;Y=0
		while M<X:
			if so and V[M]==so:break
			A=g[M];M+=1
			if A is I:continue
			Y+=1;H=A[0]
			if H in(e,'st64b'):
				N,K=G(A[1]),G(A[2]);J=B[K]
				if J&63 or N&1 or N>22 or K in C(N,N+8):raise o('bad '+H)
				for L in C(8):
					if H==e:B[N+L]=Q(J+8*L)
					else:R(J+8*L,B[N+L])
			elif H==AZ:J=B[G(A[2])];P[J]=P[J]+(B[G(A[1])]&255)&255
			elif H in(Ab,AW)and D(A)==5:
				K=G(A[3]);J=B[K]
				if H==Ab:B[G(A[1])]=Q(J);B[G(A[2])]=Q(J+8)
				else:R(J,B[G(A[1])]);R(J+8,B[G(A[2])])
				B[K]=J+G(A[4])&E
			elif H in(Ae,C6)and D(A)==4:
				Z=4 if A[1][0]=='w'else 8;K=G(A[2]);J=B[K]
				if H==Ae:B[G(A[1])]=Q(J,Z)
				else:R(J,B[G(A[1])],Z)
				B[K]=J+G(A[3])&E
			elif H==Ad:B[G(A[1])]=B[G(A[2])]+(G(A[3])if A[3].startswith('#')else B[G(A[3])]&4294967295 if D(A)==5 and A[4]=='uxtw'else B[G(A[3])]>>G(A[5])if D(A)==6 and A[4]==Aa else B[G(A[3])])&E
			elif H==Ag:B[G(A[1])]=B[G(A[2])]-B[G(A[3])]&E
			elif H=='orr':B[G(A[1])]=B[G(A[2])]|B[G(A[3])]
			elif H=='tst':O=B[G(A[1])]&B[G(A[2])]==0
			elif H==BL:a,b=B[G(A[1])],B[G(A[2])];O=a==b;S=a>=b
			elif H==AY:
				if not B[G(A[1])]>>G(A[2])&1:M=W[A[3][:-1]if A[3].endswith('f')else A[3]]
			elif H in(A9,Ac,f,'b.ne'):
				if not S if H==A9 else S if H==Ac else S and not O if H==f else not O:M=W.get(A[1],X)
			elif H==Af:break
			else:raise o(U)
		return Y,B,O
	l=Az.Random(20261128);A=u(131072);J={};N=0;P=1024;H,r,X=4096,16384,17;A[H:H+2048]=t(l.getrandbits(8)for A in C(2048));R=u(A[H:H+2048])
	for S in C(P):Y=l.randrange(2048);A[r+8*S:r+8*S+8]=(H+Y).to_bytes(8,c);R[Y]=R[Y]+X&255
	M,L,L=O(z,{19:r,12:r+8*P,20:r+8*P,21:X},A,'cmp x19, x20');N+=A[H:H+2048]!=R;J[z]=G(M/P,6);h=2048;K,Q=16384,40960;A5=[]
	for S in C(h):Y=l.randrange(2048);A[K+8*S:K+8*S+8]=(H+Y).to_bytes(8,c);A5.append(H+Y)
	R=u(A[H:H+2048])
	for s in A5:R[s-H]=R[s-H]+X&255
	M,L,L=O(p,{19:K,12:K+8*h,20:K+8*h,21:X},A,'sub x14, x20, x19',pc0=AI[p][1]['e8_apply']);N+=A[H:H+2048]!=R;J[p]=G(M/h,6)
	for s in A5:R[s-H]=R[s-H]+X&255
	M,L,L=O(x,{15:K,12:K+8*h,16:K+8*h,29:X},A,'sub x10, x16, x15');N+=A[H:H+2048]!=R;J[x]=G(M/h,6);i=65536
	for V in(23,31,P+7):
		m=V>>4<<4;Ai=V-m;AK=[l.randint(1,7)for A in C(V)]
		for(S,A6)in f(AK):A[K+4*S:K+4*S+4]=A6.to_bytes(4,c)
		A[Q:Q+4*V]=t(4*V);AL=4-(m>>4&3)&3;Aj,AM,L=O(AR,{15:K,16:K+4*m,25:Q},A,pc0=1+AL*4);Ak,L,L=O(Bc,{15:AM[15],9:K+4*V,25:AM[25]},A)
		if V==P+7:J[AR]=G((Aj-1)/m,6)
		N+=A[Q:Q+4*V]!=A[K:K+4*V];A[i:i+32768]=t(l.getrandbits(8)for A in C(32768));A7=u(A[i:i+32768]);A8=0
		for A6 in AK:A8+=A6;A7[A8]=A7[A8]+X&255
		Al,AN,L=O(AQ,{19:Q,20:Q+4*m,22:i,21:X},A,pc0=1+AL*34);Am,L,L=O(Bb,{19:AN[19],9:Q+4*V,22:AN[22],21:X},A)
		if V==P+7:J[AQ]=G((Al-1)/m,6)
		N+=A[i:i+32768]!=A7
		if V<=31:N+=Ak+Am-Ai*(18./64.+138./64.)>AJ-16.
	for S in C(P):A[K+8*S:K+8*S+8]=l.randrange(2048).to_bytes(8,c)
	M,L,L=O(AP,{15:K,16:K+8*P,25:Q},A,'tbz x11, #2, .Lcp_s2');N+=A[Q:Q+8*P]!=A[K:K+8*P];J[AP]=G(M/P,6);R=u(A[H:H+2048])
	for S in C(P):Y=F.from_bytes(A[Q+8*S:Q+8*S+8],c);R[Y]=R[Y]+X&255
	M,L,L=O(v,{22:Q,23:Q+8*P,10:H,19:X},A);N+=A[H:H+2048]!=R;J[v]=G(M/P,6);Z=8192 if full else 4096;B=8192;AS=37;An=AS*72340172838076673;Ao={20:B,28:B+Z,**{A:An for A in C(8)}};M,L,L=O(AO,Ao,A);N+=A[B:B+Z]!=t([AS])*Z;J[AO]=G((M-1)/Z,6);AT={20:B,28:B+Z,19:0x8080808080808080};M,Ap,Aq=O(AF,AT,A);N+=Ap[20]!=B+Z or not Aq;J[AF]=G((M-1)/Z,6)
	for a in(0,63,64,127,511,4095,4096,Z-1)if full else(0,64,2047,4095):Ar=A[B+a];A[B+a]=128;L,As,At=O(AF,AT,A);N+=At or As[20]!=B+(a//4096+1)*4096;A[B+a]=Ar
	W=1024;A[B:B+W]=t([55])*W;M,Au,L=O(w,{0:B,1:B+W,**{A:0 for A in C(2,10)}},A);N+=A[B:B+W]!=t(W)or Au[0]!=B+W;J[w]=G(M/W,6);M,Av,Aw=O(n,{0:B,1:B+W,19:0x8080808080808080},A);N+=Av[0]!=B+W or not Aw;J[n]=G(M/W,6)
	for a in(0,1,7,8,63,64,511,W-1):A[B+a]=128;L,B0,B1=O(n,{0:B,1:B+W,19:0x8080808080808080},A);N+=B1 or B0[0]!=B+(a//512+1)*512;A[B+a]=0
	return g(ok=A2 and A4==0 and N==0 and J[z]<=1.251954 and J[p]<=1.251 and J[x]<=1.251 and J[AR]<=.281251 and J[AQ]<=2.156251 and J[AP]<=.531251 and J[v]<=2.281251 and J[AO]+J[AF]<=773./4096.+1e-06 and J[w]<=34./1024.+1e-06 and J[n]<=83./512.+1e-06,arch_ls64=A2,isa_violations=A4,errs=N,align_64b_enforced=b,overlap_checked=b,rates=J)