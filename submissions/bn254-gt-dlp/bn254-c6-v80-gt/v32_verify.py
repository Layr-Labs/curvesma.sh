_q='kernels_v32.s'
_p='//@seg '
_o='//@end'
_n='adcs'
_m='adc'
_l='xzr'
_k='mul'
_j='b.lo'
_i='ldp'
_h='stp'
_g='t4_geom'
_f='.rept '
_e='sieve_sf'
_d='large_geo'
_c=_o
_b='str'
_a='delta_b1_apply_tail'
_Z='delta_b1_copy_tail'
_Y='tbz'
_X='staddb'
_W='lsr'
_V=_i
_U='bstep'
_T='sv_sf_sum_350'
_S='sv_rg_sum_350'
_R='b.hs'
_Q='add'
_P='cmp'
_O='ldr'
_N='get_rg_bin'
_M='get_sf_bin'
_L='lg'
_K='p_min'
_J='init8_u8'
_I='x16_bfi_copy'
_H='delta_b1_apply'
_G='delta_b1_copy'
_F='ret'
_E='sub'
_D='x16_nobfi_pos'
_C='scan8_u8'
_B=' '
_A=':'
import operator as _op,itertools as _it
AC='emit8_step3'
AB='emit8_step2'
AA='emit8_step1'
A7='wheel_skip2_stub'
A6='wheel_disp4'
Cw='c_tail_z6'
Cv='hensel_div8_inner'
Cu='hensel_div8_outer'
Ct='reg_bingcd8_u_even'
Cs='reg_bingcd8_v_odd_lt'
Cr='reg_bingcd8_v_odd_ge'
Cq='reg_bingcd8_v_odd_chk'
Cp='reg_bingcd8_io'
Co='srt_odd_norm8_shift'
Cn='srt_odd_norm8_mid'
Cm='srt_odd_norm8_find'
Cl='cios8_csel_init'
Ck='cios8_csub_loop'
Cj='cios8_csub_init'
Ci='cios8_outer_post'
Ch='cios8_inner_red'
Cg='cios8_outer_mid'
Cf='cios8_inner_mul'
Ce='cios8_outer_pre'
Cd='cios8_setup'
Cc='//@seg'
Cb='get_rg'
Ca='get_sf_s0'
CZ='sv_sf_ref_350'
CY='sv_rg_ref_350'
CX=_p
l='ex_g_bits'
e='trunc_g_bits'
d='ex_f_bits'
Y='trunc_f_bits'
s='small'
r='sieve_geo'
k='emit8_last'
Ba='reg_bingcd8_done_v'
BZ='reg_bingcd8_done_u'
BY='reg_bingcd8_v_even'
BX='reg_bingcd8_u_odd_lt'
BW='reg_bingcd8_u_odd_ge'
BV='inv64_odd'
BU='cios8_csel_loop'
BT=_j
B0='x0'
A_='.endr'
Az='x16_nobfi_bnd2'
Ay='x16_nobfi_bnd1_lo'
Ax='x16_nobfi_bnd1_hi'
Aw=ValueError
h=zip
c=sorted
AY='reg_bingcd8_u_odd_chk'
AX='//'
AL='ok'
AK='x22'
AJ=_c
AI=_D
A9=list
A8=all
X=tuple
q=any
n=min
g=dict
f=enumerate
b=True
a=1.
Z=float
U=','
T=False
P=.0
O=sum
K=pow
I=None
H=max
G=round
F=int
D=len
C=range
import math as AH,random,re,stor_bound as AW
from fractions import Fraction as Fr
from math import log,log2,exp,sqrt,ceil,floor
from pathlib import Path
o=AH.log(2.)
L3=log2(3.)
E=(1<<64)-1
j=.325
A=29.5
L=2.48
LQ=8e1
i={}
def get_ret2d_u8(M,pmin=24,B=61.5,odd=2,scale=j,bstep=a,dstep=.5,sl_step=.25,max_bits=488):
	t=max_bits;j=odd;J=sl_step;U=pmin;N=dstep;L=scale;A=bstep;k=U,B,j,L,A,N,J,t
	if k in i:return i[k]
	W=t;l,A9=-4e1,4e1;D=ceil(W/A);Q=F(G(l/N));p=F(G(A9/N));E=p-Q+1;u=.04;S=M.Retention(B,B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=W,tilt=u,odd=j);K=M.Retention(Z(W),B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=W+1,tilt=.005,odd=j)
	def v(tilt_v,is_sf):
		A0=tilt_v;q=is_sf;d=[g()for A in C(D+1)];e=P;AL=F(floor(L*U+.5));AM=F(ceil(L*B+.5))+1;A1=c(set([Z(U),Z(B)]+[(A-.5)/L for A in C(AL,AM+1)if U<(A-.5)/L<B]))
		for(j,r)in h(A1[:-1],A1[1:]):
			A2=F(floor(L*.5*(j+r)+.5));A3=H(4,F(ceil((r-j)/.05)));s=(r-j)/A3
			for AN in C(A3):
				k=j+(AN+.5)*s;S=G(k/A)
				if S>D:continue
				A4=S*A-A2/L;t=ceil(A4/N)if q else floor(A4/N);A5=exp(A0*S*A)*s/k;e+=A5;A6=d[S];A6[t]=A6.get(t,P)+A5
				for M in C(2,5):
					A7=M*S
					if A7>D:break
					f=exp(M*A0*S*A-(M-1)*o*k)*s/(M*k)
					if f<=1e-25:break
					l=d[A7]
					if q:A8=-a if M%2==0 else a;e+=A8*f;A9=H(Q,n(p,M*t));l[A9]=l.get(A9,P)+A8*f
					else:
						e+=f
						for u in C(1,M+1):AO=AH.comb(M,u)*(a if u%2==1 else-a);AA=H(Q,n(p,floor((M*S*A-u*A2/L)/N)));l[AA]=l.get(AA,P)+AO*f
		AB=[(A,H(abs(A*B)for B in d[A].values()),X((C,A*B,abs(A*B))for(C,B)in d[A].items()))for A in C(1,D+1)if d[A]];i=[[P]*E for A in C(D+1)];i[0][-Q]=exp(-e);AC=[(-Q,-Q)]+[(E,-1)]*D;v=[P]*(D+1);v[0]=i[0][-Q];AP,AD,AE,m,w=_op.add,_op.mul,_it.repeat,map,abs
		for T in C(AB[0][0],D+1):
			R=i[T];AQ=a/T;J=E;K=-1;AF=1e-17*T
			for(AG,AR,AS)in AB:
				if AG>T:break
				x=T-AG;AI=v[x]
				if AI*AR<AF:continue
				y=i[x];V,W=AC[x]
				if V>W:continue
				for(I,z,AT)in AS:
					if AI*AT<AF:continue
					Y=V if V+I>=0 else-I;b=W if W+I<E else E-1-I
					if Y<=b:
						R[Y+I:b+1+I]=m(AP,R[Y+I:b+1+I],m(AD,y[Y:b+1],AE(z)))
						if Y+I<J:J=Y+I
						if b+I>K:K=b+I
					if not q and V+I<0:
						AJ=O(y[V:n(W+1,-I)])
						if AJ:
							R[0]+=z*AJ;J=0
							if 0>K:K=0
					if W+I>=E:
						AK=O(y[H(V,E-I):W+1])
						if AK:
							R[E-1]+=z*AK
							if E-1<J:J=E-1
							K=E-1
			if J<=K:
				R[J:K+1]=m(AD,R[J:K+1],AE(AQ));v[T]=H(m(w,R[J:K+1]))
				while J<=K and w(R[J])<1e-26:J+=1
				while K>=J and w(R[K])<1e-26:K-=1
				AC[T]=J,K
		return i,e
	w,AA=v(u,b);x,AI=v(.005,T);AB=exp(AA-S.normalizers[r]);AC=S.co(s);y=K.co(s);AD=K.co(_d);z=[P]*(D+1);Y=D
	while Y>0 and y[Y]<1e-22:Y-=1
	for(A0,R)in f(AD):
		if R>1e-22:
			for A1 in C(n(D-A0,Y)+1):z[A0+A1]+=R*y[A1]
	A2=[[P]*E for A in C(D+1)];A3=[[P]*E for A in C(D+1)]
	for d in C(D+1):
		V=P
		for(m,R)in f(w[d]):V+=R;A2[d][m]=V
		V=P
		for(m,R)in f(x[d]):V+=R;A3[d][m]=V
	q=.5/L+.016+.5*A;AE=S.denominator;A4=K.denominator;A5={};A6={};A7={};e={}
	def AF(n_int,sl_c):
		O=n_int;D=F(floor(sl_c/J))
		if D<0:return P
		R=O,D;B=A5.get(R)
		if B is not I:return B
		K=G(O/A);S=D*J-q;V=n(K,ceil((S-l)/A)+1);T=P
		for L in C(H(0,V+1)):
			U=AC[L]
			if U>1e-22:
				M=floor((S-L*A)/N)-Q
				if M>=0:T+=U*A2[K-L][M if M<E else E-1]
		B=H(P,n(a,T*AB/AE[K]));A5[R]=B;return B
	def AG(n_int,sl_c):
		R=n_int;S=F(ceil(sl_c/J));D=R,S;U=A6.get(D)
		if U is not I:return U,A7[D]
		B=G(R/A)
		if B not in e:e[B]=K.two(B,B,0,I,T)/A4[B]
		V=S*J+q;Z=n(B,ceil((V-l)/A)+1);W=P
		for M in C(H(0,Z+1)):
			X=z[M]
			if X>1e-22:
				O=floor((V-M*A)/N)-Q
				if O>=0:W+=X*A3[B-M][O if O<E else E-1]
		L=W/A4[B];Y=e[B]if e[B]<L else L;A6[D]=L;A7[D]=Y;return L,Y
	A8=g(get_rg=AF,get_sf_s0=AG,ret_1d_rg=S,ret_1d_sf=K,scale=L,bstep=A,dstep=N,sl_step=J,m_margin=q,sv_rg_sum_350=O(w[n(D,G(350/A))]),sv_rg_ref_350=S.co(_e)[n(D,G(350/A))],sv_sf_sum_350=O(x[n(D,G(350/A))]),sv_sf_ref_350=K.co(r)[n(D,G(350/A))]);i[k]=A8;return A8
_EW_CACHE={}
def get_ret2d_exact_w(M,pmin=24,B=61.5,odd=2,scale=j,bstep=.5,max_bits=488):
	k=max_bits;Y=odd;L=pmin;J=scale;A=bstep;d=L,B,Y,J,A,k
	if d in _EW_CACHE:return _EW_CACHE[d]
	Q=k;D=ceil(Q/A);E=ceil(H(F(floor(J*(L+A*.01)+.5))/(L+A*.01)for A in C(F((B-L)*100)+1))*(Q+2))+2;S=M.Retention(B,B,prime_min=1<<L,explicit_bits=14,step=A,max_bits=Q,tilt=.04,odd=Y);K=M.Retention(Z(Q),B,prime_min=1<<L,explicit_bits=14,step=A,max_bits=Q+1,tilt=.005,odd=Y)
	def l(tv,sf):
		M=[{}for A in C(D+1)];V=P;u=c(set([Z(L),Z(B)]+[(A-.5)/J for A in C(F(floor(J*L+.5)),F(ceil(J*B+.5))+2)if L<(A-.5)/J<B]))
		for(S,m)in h(u[:-1],u[1:]):
			i=F(floor(J*.5*(S+m)+.5));v=H(4,F(ceil((m-S)/.05)));p=(m-S)/v
			for A8 in C(v):
				j=S+(A8+.5)*p;U=G(j/A)
				if U>D:continue
				w=exp(tv*U*A)*p/j;V+=w;M[U][i]=M[U].get(i,P)+w
				for N in C(2,5):
					W=N*U
					if W>D:break
					Y=exp(N*tv*U*A-(N-1)*o*j)*p/(N*j)
					if Y<=1e-25:break
					if sf:x=-a if N%2==0 else a;V+=x*Y;b=n(E,N*i);M[W][b]=M[W].get(b,P)+x*Y
					else:
						V+=Y
						for q in C(1,N+1):b=n(E,q*i);M[W][b]=M[W].get(b,P)+AH.comb(N,q)*(a if q%2==1 else-a)*Y
		y=[(A,H(abs(A*B)for B in M[A].values()),X((C,A*B,abs(A*B))for(C,B)in M[A].items()))for A in C(1,D+1)if M[A]];d=[[P]*(E+1)for A in C(D+1)];d[0][0]=exp(-V);z=[(0,0)]+[(E+1,-1)]*D;r=[P]*(D+1);r[0]=d[0][0];A9,A0,A1,k,s=_op.add,_op.mul,_it.repeat,map,abs;y1=[(A3,AB,AC[0][0],AC[0][1],AC[0][2])if len(AC)==1 else(A3,AB,-1,AC,P)for(A3,AB,AC)in y];t_min=y[0][0]
		for T in C(t_min,D+1):
			Q=d[T];AA=a/T;I,K=E+1,-1;A2=1e-17*T
			for(A3,AB,R0,A6,AD)in y1:
				if A3>T:break
				t=T-A3;A4=r[t]
				if A4*AB<A2:continue
				e,f=z[t];A5=d[t]
				if R0>=0:
					g=f if f+R0<=E else E-R0
					if e<=g:
						l=e+R0;S=g+1+R0;Q[l:S]=k(A9,Q[l:S],k(A0,A5[e:g+1],A1(A6)))
						if l<I:I=l
						if g+R0>K:K=g+R0
					if f+R0>E:
						A7=O(A5[H(e,E+1-R0):f+1])
						if A7:Q[E]+=A6*A7;I=n(I,E);K=E
				else:
					for(R,A6i,ADi)in A6:
						if A4*ADi<A2:continue
						g=f if f+R<=E else E-R
						if e<=g:
							l=e+R;S=g+1+R;Q[l:S]=k(A9,Q[l:S],k(A0,A5[e:g+1],A1(A6i)))
							if l<I:I=l
							if g+R>K:K=g+R
						if f+R>E:
							A7=O(A5[H(e,E+1-R):f+1])
							if A7:Q[E]+=A6i*A7;I=n(I,E);K=E
			if I<=K:
				Q[I:K+1]=k(A0,Q[I:K+1],A1(AA));r[T]=H(k(s,Q[I:K+1]))
				while I<=K and s(Q[I])<1e-26:I+=1
				while K>=I and s(Q[K])<1e-26:K-=1
				z[T]=I,K
		return d,V
	m,A5=l(.04,b);p,AL=l(.005,T);A6=exp(A5-S.normalizers[r]);A7=S.co(s);q=K.co(s);A8=K.co(_d);t=[P]*(D+1);U=D
	while U>0 and q[U]<1e-22:U-=1
	for(u,v)in f(A8):
		if v>1e-22:
			for w in C(n(D-u,U)+1):t[u+w]+=v*q[w]
	x=_it.accumulate;A9=[list(x(A[::-1]))[::-1]+[P]for A in m];AA=[list(x(A[::-1]))[::-1]+[P]for A in p];AB,e=S.denominator,K.denominator;y=[[I]*(D+1)for _ in C(E+1)];z,A0,N={},{},{};R,V,A1,AC=G((Q-4)/A),G(10/A),G(20/A),.02+.5*A;A2=AH.sumprod;AD=[list(A)for A in h(*A9)];AE=[list(A)for A in h(*AA)];AF=[A if A>1e-22 else P for A in A7[:D+1]][::-1];AG=[A if A>1e-22 else P for A in t[:D+1]][::-1];_jc={};_iA=1./A
	def A3(ki,th):
		if th<=0:return a
		if th>E:return P
		row=y[th];cv=row[ki]
		if cv is not I:return cv
		cv=A2(AF[D-ki:],AD[th][:ki+1])*A6/AB[ki];cv=P if cv<P else a if cv>a else cv;row[ki]=cv;return cv
	def i(ki,th):
		B=th;A=ki
		if B<=0:
			if A not in N:N[A]=K.two(A,A,0,I,T)/e[A]
			return a,N[A]
		if B>E:return P,P
		F=z.get((A,B))
		if F is not I:return F,A0[A,B]
		if A not in N:N[A]=K.two(A,A,0,I,T)/e[A]
		C=A2(AG[D-A:],AE[B][:A+1])/e[A];G=N[A]if N[A]<C else C;z[A,B]=C;A0[A,B]=G;return C,G
	def j(T0,sl,hw,eb=.02):
		ky=T0,sl,hw,eb;r=_jc.get(ky)
		if r is not I:return r
		B,C=T0-hw-eb,T0+hw+eb;A,D=F(floor(J*(B-sl)+.5)),F(floor(J*(C-sl)+.5))
		r=((B,C,A),)if A==D else((B,sl+(A+.5)/J,A),(sl+(A+.5)/J,C,D));_jc[ky]=r;return r
	def AI(T0,sl,L0,hw=.25,eb=.02):
		D0=eb+.5*A;B=a
		for(E0,G0,I0)in j(T0,sl,hw,eb):
			if I0<=0:continue
			if I0>E:return P
			lo=F(floor((E0-D0-L0)*_iA));hi=F(ceil((G0+D0-L0)*_iA))
			if lo<V:lo=V
			elif lo>R:lo=R
			if hi<V:hi=V
			elif hi>R:hi=R
			row=y[I0]
			for J0 in C(lo,hi+1):
				cv=row[J0]
				if cv is I:cv=A2(AF[D-J0:],AD[I0][:J0+1])*A6/AB[J0];cv=P if cv<P else a if cv>a else cv;row[J0]=cv
				if cv<B:B=cv
		return B
	def AJ(T0,sl,L0,hw=.25,eb=.02):
		E=eb+.5*A;B=D=P
		for(G,I,J)in j(T0,sl,hw,eb):
			for K in C(n(R,H(V,F(floor((G-E-L0)/A)))),n(R,H(V,F(ceil((I+E-L0)/A))))+1):L,M=i(K,J);B=H(B,L);D=H(D,M)
		return B,D
	def AK(E0,sl,hw=.25,eb=.02):B=eb+.5*A;D=F(floor(J*(E0-hw-eb-(sl+a))+.5));return H(i(A,D)[0]for A in C(n(R,H(A1,F(floor((E0-hw-B)/A)))),n(R,H(A1,F(ceil((E0+hw+B+a)/A))))+1))
	W=n(D,G(350/A));A4=g(get_rg_wt=A3,get_sf_wt=i,get_rg_bin=AI,get_sf_bin=AJ,get_sf_nonprim=AK,segs=j,ret_1d_rg=S,ret_1d_sf=K,scale=J,bstep=A,W_MAX=E,pad=AC,sv_rg_sum_350=O(m[W]),sv_rg_ref_350=S.co(_e)[W],sv_sf_sum_350=O(p[W]),sv_sf_ref_350=K.co(r)[W]);_EW_CACHE[d]=A4;return A4
def verify_exact_w2d_default(M):J='segs';B=M.OP['slack'];K=478.;E=F(floor(j*(K-B)+.5));L=128-E;X=H(F(floor(j*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));N=F(ceil(128.+j*B+.5+(X-j)*K+.02));A=get_ret2d_exact_w(M,pmin=M.OP[_K],B=M.OP[_L],odd=2,scale=j,bstep=.25);Q=abs(A[_S]-A[CY])/H(A[CY],1e-30);R=abs(A[_T]-A[CZ])/H(A[CZ],1e-30);S,Y=A[_M](468.25,B,P);T=A[_N](468.25,B,P);U=O(1 for A in C(4501)if not(6<=F(floor(j*(19.+A*.01)+.5))<=22 and abs(F(floor(j*(19.+A*.01)+.5))-j*(19.+A*.01))<=.5+1e-12));I=c({A[1]for A in M.load_data()['pool_quad']['bins']if A[2]});V=O(1 for C in I if D(A[J](C,B,.25,.016))==2);W=A8(1<=D(A[J](C,B,.25,.016))<=2 for C in I)and V>=18;return g(ok=E<=128 and L>=0 and N<=255 and Q<.0005 and R<.0005 and U==0 and .9<T<a and Y<=S and W,slack=B,bstep=A[_U],W_max=A['W_MAX'],pad_bits=G(A['pad'],4),u8_thr_max=E,u8_init_min=L,u8_max_val=N,rg_marg_err=G(Q,8),sf_marg_err=G(R,8),wp_errs=U,rg_468=G(T,6),sf_468=G(S,10),jump_bins_split=V,n_ng_bins=D(I),cm1_eps_b_segs_ok=W)
J=I
PJ719_ON=True
_J_CACHE={}
def get_exact_23_classes():
	k0=bool(PJ719_ON)
	if k0 in _J_CACHE:return _J_CACHE[k0]
	R=6;B={(0,0):Fr(1,2)};S=Fr(1,2)
	for E in C(1,R):T=Fr(1,3**E);B[2,E]=T;S-=T
	B[2,R]=S;assert O(B.values())==1
	def L(x,y):
		a={}
		for((c0,d0),e0)in x.items():
			for((f0,g0),h0)in y.items():z=c0+f0,d0+g0;a[z]=a.get(z,Fr(0))+e0*h0
		return a
	U=L(L(L(B,B),B),{(0,0):Fr(27,28),(6,0):Fr(1,28)});assert O(U.values())==1;M={}
	for((G,H),K)in U.items():E=n(G,12),n(H,12);M[E]=M.get(E,Fr(0))+K
	m=(Fr(7,9),0,0),(Fr(1,9),6,0),(Fr(7,72),0,6),(Fr(1,72),0,9);V=Z(Fr(2,3))+Z(Fr(45,14))*L3;W=Z(Fr(17,24))+Z(Fr(9,4))*L3;B23={}
	for(s,b,d)in m:
		for((G,H),t)in M.items():B23[b,d,G,H]=B23.get((b,d,G,H),Fr(0))+s*t
	A=[];Y=P;N=P;Q=P;a=Fr(0)
	if k0:
		L7,L19=log2(7.),log2(19.)
		def _id(q0,rf,rg,fd,km):
			dd={(0,0):Fr(q0+1-rf-rg,q0+1)};pf=Fr(rf,q0+1);pg=Fr(rg,q0+1)
			for kk in C(1,km):a0=Fr(rf,q0+1)*Fr(q0-1,q0**kk);b0=Fr(rg,q0+1)*Fr(q0-1,q0**kk);dd[kk*fd,0]=a0;dd[0,kk*fd]=b0;pf-=a0;pg-=b0
			dd[km*fd,0]=pf;dd[0,km*fd]=pg;assert O(dd.values())==1;return dd
		def _tr(dd,zk):
			o={};r=Fr(0)
			for(kk,pp)in dd.items():
				if kk==zk or Z(pp)<1e-5:r+=pp
				else:o[kk]=pp
			o[zk]=r;return o
		d71=_id(49,4,2,2,3);d7=_tr(L(L(d71,d71),d71),(0,0));d19=_tr(_id(19,4,2,1,4),(0,0));b23t=_tr(B23,(0,0,0,0))
		V+=Z(Fr(49,100))*L7+Z(Fr(19,90))*L19;W+=Z(Fr(49,200))*L7+Z(Fr(19,180))*L19;B7={}
		for((f7,g7),p7)in d7.items():
			for((f19,g19),p19)in d19.items():
				pp=p7*p19
				if pp:z=f7*L7+f19*L19,g7*L7+g19*L19;B7[z]=B7.get(z,Fr(0))+pp
		Am={}
		for((b,d,G,H),p2)in b23t.items():
			for((f7,g7),p7)in B7.items():
				K=p2*p7;a+=K;z=(P,P)if Z(K)<1e-6 else(F(floor((b+G*L3+f7)*64.))/64.,F(floor((d+H*L3+g7)*64.))/64.);Am[z]=Am.get(z,Fr(0))+K
		for((e,h),K)in c(Am.items()):
			Fv=Z(K)
			if e==0 and h==0:Y+=Fv
			else:N+=Fv*e;Q+=Fv*h;A.append((Fv,e,h))
	else:
		for((b,d,G,H),K)in c(B23.items()):
			a+=K;Fv=Z(K)
			if b==0 and d==0 and G==0 and H==0 or Fv<1e-5:Y+=Fv
			else:e=b+G*L3;h=d+H*L3;N+=Fv*e;Q+=Fv*h;A.append((Fv,e,h))
	A.insert(0,(Y,P,P));i=c({A[1]for A in A});j=c({A[2]for A in A});u={B:A for(A,B)in f(i)};v={B:A for(A,B)in f(j)};w=X((A,u[B],v[C])for(A,B,C)in A);assert a==1 and N<=V+1e-12 and Q<=W+1e-12;r=g(classes=X(A),u_vf=X(i),u_vg=X(j),sparse_fg=w,ex_f_bits=V,ex_g_bits=W,trunc_f_bits=N,trunc_g_bits=Q,n_classes=D(A));_J_CACHE[k0]=r;return r
def ET(M,seed=20261123):
	import verify_bn254_v6 as V;return V._et_verify(M,get_exact_23_classes(),seed)
def split_ntt3_parts(M,R,lf,lg):
	C=Z(1<<46);T=ceil(R/C);E={};J=P;F=P
	for(U,K,D,L,N)in(('f',M.KH_F_CAP,lf,448,7),('g',M.KH_G_CAP,lg,512,8)):V=M.pbits(0,D,K);A=ceil(V/64.);W=1.25506*2.**(.5*D)/(.5*D*o)+K*1.25506*2.**D/(D*o);O=ceil(log2(W));G=L//24;B=(N+G)*C;X=ceil(log2(B));Y=3.*(M.ntt3_F(A)+M.ntt3_F(B));a=X*(M.ntt3_F(B)+M.mul2_F(B)+16.*B);b=G*C*(2.*(2.*L*(12.*N+16.))+2e4);c=G*C*1e2;d=O*(M.ntt3_F(A)+16.*A);e=R*6e5;f=R*35.*2.**19;Q=T*O*(Y+a+b+c)+d+e+f;E[U]=Q;J+=Q;I=H(2,ceil(log2(A)));g=Z(1<<I);S=3.*Z(1<<I-2);h=S if I>=3 and S>=A else g;F=H(F,28.*h+24.*A+32.*B+8.*C)
	E['total_ir']=J;E['ram_log2']=log2(F);return E
def b1_delta_save_per_cell(M,raw_mult,p_min=24.,p_hi=A):
	B=p_min;J=[AH.comb(3,A)*(2./9.)**A*(2./3.)**(3-A)/(512./729.)for A in C(4)];E=P;H=F(G((p_hi-B)*4));A=(p_hi-B)/H
	for K in C(H):
		D=B+(K+.5)*A;N=2.**(D+.5*A);Q=O(J[A]*exp(-2.**32*(2./3.)**A/N)for A in C(4));I=L+LQ*Q
		if I<M.C_HIT_LO:E+=(M.C_HIT_LO-I)*log((D+.5*A)/(D-.5*A))
	return M._WKF*M.B1_PREF_COV*raw_mult*E
def _count_segs(Ad):
	J=re.compile('^\\s+[a-z][a-z0-9.]*\\b');E={};C=I;B=1
	for H in AW.ko(Ad):
		G=H.strip()
		if G.startswith(Cc):C=G.split()[1];E.setdefault(C,0);B=1;continue
		if G.startswith(AJ):C=I;B=1;continue
		A=H.split(AX,1)[0].rstrip()
		if C is I or not A.strip()or A.endswith(_A):continue
		if A.strip().startswith('.rept'):B=F(A.strip().split()[1]);continue
		if A.strip().startswith('.irp'):B=D(A.strip().split(',')[1:]);continue
		if A.strip().startswith(A_):B=1;continue
		if A.strip().startswith('.'):continue
		if J.match(A):E[C]+=B
	return E
def verify_v32_all(M,kernels_path,seed=20261123):
	DM='bf_errs';DN=_q;B3=seed;AZ=kernels_path;J=random.Random(B3);DO=ET(M,seed=B3);DP=M._primes_upto(200)
	def Bk(arr):
		A=arr
		if D(A)==1:return A[0],I,I
		B=D(A)//2;C,E=Bk(A[:B]),Bk(A[B:]);return C[0]*E[0],C,E
	FL=Bk(DP);Bl=[]
	for h in C(64):
		B4=1
		for h in C(J.randint(3,9)):B4*=J.choice(DP)
		Bl.append(B4)
	def Bm(node,frags):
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
			C=AH.gcd(A,Q%A)
			if C==1:L.append((B,A))
			elif C==A:K.append((B,A))
			else:
				O=C;D=A//C
				while b:
					M=AH.gcd(D,C)
					if M==1:break
					O*=M;D//=M
				K.append((B,O))
				if D>1:L.append((B,D))
		return Bm(G,K)+Bm(P,L)
	FM=Bm(FL,A9(f(Bl)));DQ={}
	for(A2,A3,Bn)in FM:DQ.setdefault(A2,[]).append((A3,Bn))
	Bo=0
	for(A2,B4)in f(Bl):
		DR=1
		for(A3,Bn)in DQ[A2]:DR*=A3**Bn
		if DR!=B4:Bo+=1
	X=M.R_BN254;DS=K(M.P_BN254,10,X);FN=(1<<317)//X;FO=DS*(1<<256)%X;FP=-K(X,-1,1<<64)&E
	def FQ(a,b):
		A=0
		for B in C(4):D=a>>64*B&E;A+=D*b;F=A*FP&E;A=A+F*X>>64
		if A>=X:A-=X
		return A
	def DT(A):
		D=A<0;C=-A if D else A;F=(C>>256<<3|C>>192>>61)&E;G=F*FN>>64;B=C-G*X
		if B>=X:B-=X
		if B>=X:B-=X
		assert 0<=B<X;return X-B if D and B else B
	Bp=0
	for h in C(200):
		DU=J.randrange(-(1<<313),1<<313);DV=J.randrange(-(1<<313),1<<313);B5=J.randrange(-(1<<313),1<<313);FR=(DT(DU-B5)+FQ(DT(DV+B5),FO))%X;FS=(DU-B5+DS*(DV+B5))%X
		if FR!=FS:Bp+=1
	DW=323;import stor_bound as S;Gz=S.main();G_=S.SB(S.QA_MAX);H0=F(S.cnt_b_up(S.QB_MAX+S.DELTA))+1;Aa=S.K_STRIDES;Bq=S.F;FT=S.dn(Bq(314159265,100000000)**3/6);FU=S.dn(1/S.sqrt_up(S.det(S.G)));FV=S.sqrt_dn(S.QB_MAX*S.G_SC*Bq(S.W_A,S.s)*Bq(55100,100)**2)-S.E6.h;FW=F(FT*FV**6*FU/2)-1;FX=O(n(a,(1<<A)/Z(FW))for A in Aa);AP={};Ab=I;FY=AI,Ax,Ay,Az;DX={A+B for A in FY for B in('_pre','','_tail')}
	for DY in AW.ko(AZ):
		Br=DY.strip()
		if Br.startswith(CX):Ab=Br.split()[1];AP[Ab]=[];continue
		if Br.startswith(AJ):Ab=I;continue
		if Ab in DX:
			s=DY.split(AX,1)[0].strip()
			if s:AP[Ab].append(s)
	def u(sn,ents,bp,wa,r24=0,r25=0,r26=0):
		g='lsl';h='#16';d='x';Z='x1';O='x24';P=ents;L=AP.get(sn+'_pre',[])+AP.get(sn,[])+AP.get(sn+'_tail',[]);J,K=[],0
		while K<D(L):
			if L[K].startswith(_f):
				n=F(L[K].split()[1]);K+=1;i=[]
				while K<D(L)and L[K]!=A_:i.append(L[K]);K+=1
				J.extend(i*n)
			elif L[K]!=A_:J.append(L[K])
			K+=1
		if sn==AI:
			e=D(P)>>3<<3;o=P[:e];a=P[e:];B={f"x{A}":0 for A in C(32)};B.update(x10=bp,x19=wa&255,x22=0,x23=e*8,x24=0,x25=D(a)*8);f={J[A][:-1]:A for A in C(D(J))if J[A].endswith(_A)};M=b=T;Q={};H=R=0
			while H<D(J):
				N=J[H]
				if N.endswith(_A):H+=1;continue
				R+=1;A=[A for A in N.replace('[',_B).replace(']',_B).replace(U,_B).split()if A];G=A[0]
				if G=='ld64b':
					p=F(A[2][1:]);j=B[A[2]];S=F(A[1][1:])
					if j&63 or S&1 or S>22 or p in C(S,S+8):raise Aw('unaligned or overlapping ld64b')
					for k in C(8):B[f"x{S+k}"]=o[j//8+k]
				elif G==_V and A[1:5]==[B0,Z,O,h]:B[B0],B[Z]=a[B[O]//8],a[B[O]//8+1];B[O]+=16
				elif G==_O and A[1:4]==[B0,O,'#8']:B[B0]=a[B[O]//8];B[O]+=8
				elif G==_P and D(A)==3:V,W=B[A[1]],B[A[2]];M=V>=W;b=V==W
				elif G==_W:B[A[1]]=B[A[2]]>>F(A[3][1:])
				elif G=='and':B[A[1]]=B[A[2]]&F(A[3][1:])
				elif G=='adr':B[A[1]]=f[A[2]]*4
				elif G=='br':H=B[A[1]]//4;continue
				elif G==_E:X=B[A[3]]<<F(A[5][1:])if D(A)==6 and A[4]==g else B[A[3]];B[A[1]]=B[A[2]]-X&E
				elif G==_Q:X=F(A[3][1:])if A[3].startswith('#')else B[A[3]];B[A[1]]=B[A[2]]+X&E
				elif G==_X:Y=B[A[2]];Q[Y]=Q.get(Y,0)+(B[d+A[1][1:]]&255)&255
				elif G==_Y:
					if not B[A[1]]>>F(A[2][1:])&1:H=f[A[3][:-1]if A[3].endswith('f')else A[3]];continue
				elif G in(BT,_R):
					if not M if G==BT else M:H=f[A[1][:-1]if A[1].endswith('f')else A[1]];continue
				elif G==_F:break
				else:raise Aw(N)
				H+=1
			return Q,R
		B={f"x{A}":0 for A in C(32)};B.update(x10=bp,x19=wa&255,x22=0,x23=D(P)*8,x24=r24,x25=r25,x26=r26);M=b=T;Q={};H=R=0;I=lambda s:B[d+s[1:]]&(4294967295 if s[0]=='w'else E)
		def c(s,v):B[d+s[1:]]=v&(4294967295 if s[0]=='w'else E)
		def l(tg):return next(A for A in(C(H+1,D(J))if tg.endswith('f')else C(D(J)))if J[A]==(tg[:-1]if tg.endswith('f')else tg)+_A)
		while H<D(J):
			N=J[H]
			if N.endswith(_A):H+=1;continue
			R+=1;A=[A for A in N.replace('[',_B).replace(']',_B).replace(U,_B).split()if A];G=A[0]
			if G==_V and A[1:5]==[B0,Z,AK,h]:m=B[AK]//8;B[B0],B[Z]=P[m],P[m+1];B[AK]+=16
			elif G==_O and A[1:4]==[B0,AK,'#8']:B[B0]=P[B[AK]//8];B[AK]+=8
			elif G==_P and D(A)==3:V,W=I(A[1]),I(A[2]);M=V>=W;b=V==W
			elif G==_W and D(A)==4:
				q=F(A[3][1:])if A[3].startswith('#')else I(A[3])&63
				if A[3]=='#48':raise Aw(N)
				c(A[1],I(A[2])>>q)
			elif G=='bic'and D(A)==4:c(A[1],I(A[2])&~F(A[3][1:]))
			elif G==_E:c(A[1],I(A[2])-I(A[3]))
			elif G==_Q:X=I(A[3])<<F(A[5][1:])if D(A)==6 and A[4]==g else I(A[3]);c(A[1],I(A[2])+X)
			elif G==_X:Y=I(A[2]);Q[Y]=Q.get(Y,0)+(I(A[1])&255)&255
			elif G==_Y:
				if I(A[1])>>F(A[2][1:])&1==0:H=l(A[3]);continue
			elif G in(BT,'b.hi',_R):
				if not M if G==BT else M if G==_R else M and not b:H=l(A[1]);continue
			elif G==_F:break
			else:raise Aw(N)
			H+=1
		return Q,R
	FZ=A8('#48'not in'\n'.join(AP.get(A,[]))for A in DX);o=0 if FZ and Aa==(49,52)and M.C_LIST_B1>=6.32 else 1;Bs=0
	for d in Aa:
		e=1<<d
		for v in(4,8):
			for Bt in(1,-1):
				w=(1<<63)+(1<<60)if d==52 and v==8 and Bt==-1 else J.randrange(1<<40,(1<<63)-v*e-16);AD=[]
				for h in C(16):DZ=J.randrange(v);Y=J.randrange(1,e);l=DZ if Bt>0 else v-1-DZ;AD.append((l,Y,l<<d|Y))
				Da=v==8 and Bt==1
				if Da:AD[0],AD[1],AD[2],AD[3]=(1,1,1<<d|1),(0,e-1,e-1),(1,0,e),(7,e-1,7<<d|e-1)
				Ac,Ad=(0,1)if Da else(J.randrange(v),J.randrange(v));A4=J.randrange(v);Ae=J.randrange(A4,v);B6=[A[2]for A in AD];(i,H1),(Fa,H2),(Fb,H3),(Fc,H4)=u(AI,B6,w,13),u(Ax,B6,w,13,r25=(Ac+1<<d)-1),u(Ay,B6,w,13,r25=Ad<<d),u(Az,B6,w,13,r24=d,r25=A4,r26=Ae-A4);Bu,Bv,Bw,Bx={},{},{},{}
				for(l,Y,Db)in AD:
					Bs+=1;k=w+l*e+Y
					if Db>=1<<55 or w+Db!=k or k>=1<<64:o+=1
					Bu[k]=Bu.get(k,0)+13&255
					if l<=Ac:Bv[k]=Bv.get(k,0)+13&255
					if l>=Ad:Bw[k]=Bw.get(k,0)+13&255
					if A4<=l<=Ae:Bx[k]=Bx.get(k,0)+13&255
				if i!=Bu or Fa!=Bv or Fb!=Bw or Fc!=Bx:o+=1
	for d in Aa:
		e=1<<d;w=1<<50;Ac,Ad,A4,Ae=3,2,1,5
		for AE in(0,1,7,8,15,16,17,19,31,33,64,71):
			Dc=[(J.randrange(8),J.randrange(1,e))for A in C(AE)];Fd=[A<<d|B for(A,B)in Dc]
			for(B7,B8,By,Bz,Fe)in((AI,{},lambda j:b,146./64.,16.5),(Ax,g(r25=(Ac+1<<d)-1),lambda j:j<=Ac,74./16.,11.55),(Ay,g(r25=Ad<<d),lambda j:j>=Ad,74./16.,11.55),(Az,g(r24=d,r25=A4,r26=Ae-A4),lambda j:A4<=j<=Ae,106./16.,11.55)):
				Ff,Fg=u(B7,Fd,w,13,**B8);B_={}
				for(l,Y)in Dc:
					if By(l):k=w+l*e+Y;B_[k]=B_.get(k,0)+13&255
				if Ff!=B_ or Fg>Bz*AE+Fe:o+=1
	Af=[];Ag={};C0=T;Ah=I
	for s in AW.ko(AZ):
		N=s.strip()
		if N in('//@seg x16_bfi_copy_page','//@seg x16_bfi_copy'):C0=b;continue
		if N==AJ:C0=T;continue
		if not C0 or not N or N.startswith(AX):continue
		if N.startswith('.rept'):Fh=F(N.split()[1]);Ah=[];continue
		if N.startswith(A_):
			for h in C(Fh):Af.extend(Ah)
			Ah=I;continue
		if N.endswith(_A):Ag[N[:-1]]=D(Af);continue
		if Ah is not I:Ah.append(N)
		else:Af.append(N)
	def B9(B6,s0,r,DE=64):
		G={};A={11:r,15:s0,25:DE,8:16384};E=I=0;J=T
		while E<D(Af):
			B=Af[E];I+=1;E+=1
			if B.startswith('cbz x11,'):
				if A[11]==0:E=Ag[B.split(U)[1].strip()]
			elif B=='lsr x12, x11, #3':A[12]=A[11]>>3
			elif B=='add x16, x15, x12, lsl #6':A[16]=A[15]+(A[12]<<6)
			elif B=='and x13, x12, #15':A[13]=A[12]&15
			elif B=='adr x14, copy_end':A[14]=Ag['copy_end']*4
			elif B=='sub x14, x14, x13, lsl #4':A[14]-=A[13]<<4
			elif B=='br x14':E=A[14]//4
			elif B=='ld64b x0, [x15]':
				if A[15]&63:raise Aw('unaligned ld64b')
				for H in C(8):A[H]=B6[A[15]+8*H]
			elif B=='add x15, x15, #64':A[15]+=64
			elif B=='st64b x0, [x25]':
				if A[25]&63:raise Aw('unaligned st64b')
				for H in C(8):G[A[25]+8*H]=A[H]
			elif B=='add x25, x25, #64':A[25]+=64
			elif B=='cmp x15, x16':J=A[15]<A[16]
			elif B.startswith('b.lo '):
				if J:E=Ag[B.split()[1]]
			elif B.startswith('tbz x11, #'):
				K=F(B.split('#')[1].split(',')[0])
				if not A[11]>>K&1:E=Ag[B.split(U)[2].strip()]
			elif B=='ldp x0, x1, [x15], #16':A[0]=B6[A[15]];A[1]=B6[A[15]+8];A[15]+=16
			elif B=='stp x0, x1, [x8, #-16]!':A[8]-=16;G[A[8]]=A[0];G[A[8]+8]=A[1]
			elif B=='ldr x0, [x15], #8':A[0]=B6[A[15]];A[15]+=8
			elif B=='str x0, [x8, #-8]!':A[8]-=8;G[A[8]]=A[0]
			elif B==_F:break
			else:raise Aw(B)
		return G,A,I
	for t in(0,1,2,3,7,8,15,16,63,64,65,127,128,129,255,256,1968):
		A5=1<<40;A6={A5+8*A:3405643776+A for A in C(t)};Fi,BA,Dd=B9(A6,A5,t);De=t>>3<<3
		if sorted(Fi.values())!=sorted(A6.values())or BA[25]>BA[8]or BA[25]!=64+8*De or BA[8]!=16384-8*(t-De)or Dd>t*(34./64.)+18.5+1e-09:o+=1
		if t==1968 and(Dd+59.)/1968.>.585:o+=1
	A5=1<<40;Df=2005;A6={A5+8*A:3405643776+A for A in C(Df)};Fj,BB,h=B9(A6,A5,1968)
	if BB[15]&63 or BB[15]!=A5+15744 or BB[8]!=16384:o+=1
	Fk,BC,h=B9(A6,BB[15],Df-1968)
	if sorted(list(Fj.values())+list(Fk.values()))!=sorted(A6.values())or BC[25]>BC[8]or BC[25]!=320 or BC[8]!=16344:o+=1
	for AE in(0,1,7,8,15,19,37,71):
		Ai=41;e=1<<Ai;C1=1<<50;Dg,Dh,C2,Di=3,2,1,5;Dj=[(J.randrange(8),J.randrange(1,e))for A in C(AE)];Fl=[A<<Ai|B for(A,B)in Dj];A6={A5+8*A:Fl[A]for A in C(AE)};Dk,Dl,h=B9(A6,A5,AE);Fm=[Dk[A]for A in C(64,Dl[25],8)];Fn=[Dk[A]for A in C(Dl[8],16384,8)]
		for(B7,B8,By,Bz)in((Ax,g(r25=(Dg+1<<Ai)-1),lambda j:j<=Dg,74./16.),(Ay,g(r25=Dh<<Ai),lambda j:j>=Dh,74./16.),(Az,g(r24=Ai,r25=C2,r26=Di-C2),lambda j:C2<=j<=Di,106./16.)):
			Fo,Fp=u(B7,Fm,C1,13,**B8);Fq,Fr=u(B7,Fn,C1,13,**B8);C3=g(Fo)
			for(Dm,Fs)in Fq.items():C3[Dm]=C3.get(Dm,0)+Fs&255
			C4={}
			for(Dn,Ft)in Dj:
				if By(Dn):Do=C1+Dn*e+Ft;C4[Do]=C4.get(Do,0)+13&255
			if C3!=C4 or Fp+Fr>Bz*AE+23.1:o+=1
	Dp=[(J.randrange(8),J.randrange(1,1<<41))for A in C(33)];Dq=[A<<41|B for(A,B)in Dp];Fu,Fv=u(AI,Dq[:19],1<<50,13);Fw,Fx=u(AI,Dq[19:],1<<50,13);C5=g(Fu)
	for(Aj,Fy)in Fw.items():C5[Aj]=C5.get(Aj,0)+Fy&255
	C6={}
	for(l,Y)in Dp:Aj=(1<<50)+(l<<41)+Y;C6[Aj]=C6.get(Aj,0)+13&255
	if C5!=C6 or Fv+Fx>33*(146./64.)+33.:o+=1
	C7=0;BD=[10,250,(1<<32)+500,(1<<32)+900,(1<<33)+1200,(1<<33)+1205,(1<<33)+1299,(1<<33)+1400,(1<<33)+1555];BE=[];C8=BD[0];BF=[0];C9=BD[0]
	for Y in BD[1:]:
		L=Y-C9
		if L>=1<<32:BE.append((C8,BF));C8=Y;BF=[0];C9=Y
		else:BF.append(L);C9=Y
	BE.append((C8,BF));CA=1<<50;CB=17;Ak={};CC={}
	for Y in BD:CC[CA+Y]=CC.get(CA+Y,0)+CB&255
	for(Fz,Al)in BE:
		A7=CA+Fz
		for BG in C(0,D(Al),2):
			Dr=Al[BG]|(Al[BG+1]<<32 if BG+1<D(Al)else 0);A7=A7+(Dr&4294967295)&E;Ak[A7]=Ak.get(A7,0)+CB&255
			if BG+1<D(Al):A7=A7+(Dr>>32)&E;Ak[A7]=Ak.get(A7,0)+CB&255
	if Ak!=CC or D(BE)!=3:C7+=1
	Ds=M.load_data()[_g];Dt=Ds['GA'][0][0]/3.;F_=n(abs(Z(M.U_BN254+1)*complex(A,B)+2.)for(A,B)in Ds['EMB_W']);Du=572.**2*M.QA_MAX/Dt;G0=782.76**2*M.QB_MAX/Dt;G1=a/(Du*Du);Dv=G0/(F_*G1);Dw=H(6.*log2(a+Dv),-6.*log2(a-Dv));x=M.OP['slack'];Dx=478.;CD=F(floor(j*(Dx-x)+.5));Dy=128-CD;G2=H(F(floor(j*(24.+A*.01)+.5))/(24.+A*.01)for A in C(3701));Dz=F(ceil(128.+j*x+.5+(G2-j)*Dx+.02));m=get_ret2d_u8(M,pmin=M.OP[_K],B=M.OP[_L],odd=2);D_=abs(m[_S]-m[CY])/H(m[CY],1e-30);E0=abs(m[_T]-m[CZ])/H(m[CZ],1e-30);E1,G3=m[Ca](468,x);G4=m[Cb](468,x);G5=m['ret_1d_sf'].survivor_upper(468.,x,ex=P);BH,BI=m[_U],m['dstep'];BJ=0
	for E2 in[24.51]+[24.+A*.01 for A in C(3701)]:
		CE=F(floor(j*E2+.5));CF=G(E2/BH);E3=CF*BH-CE/j
		if CF*BH-ceil(E3/BI)*BI>CE/j+1e-12:BJ+=1
		if CF*BH-floor(E3/BI)*BI<CE/j-1e-12:BJ+=1
	E4=M.rho(33.5);E5=M.rho(4e1);E6=1e-60<E4<1e-55 and 1e-75<E5<1e-70 and D(M.rho_tab_1024())>=41984;E7=get_ret2d_u8(M,pmin=14,B=3e1,odd=2,max_bits=60);G6=M._primes_upto(600);E8=M._isp;G7=M._brent;Am={}
	def E9(n_v):
		C=n_v
		if C in Am:return Am[C]
		B=C;A={}
		for D in G6:
			if D*D>B:break
			if B%D==0:
				G=0
				while B%D==0:B//=D;G+=1
				A[D]=G
		if B==1:Am[C]=A;return A
		if E8(B):A[B]=1;Am[C]=A;return A
		F=[B]
		while F:
			E=F.pop()
			if E==1:continue
			if E8(E):A[E]=A.get(E,0)+1
			else:H=G7(E);F.append(H);F.append(E//H)
		Am[C]=A;return A
	CG=600;AQ=22.;BK=EA=EB=0;G8=F(2.**49.5);G9=1<<50;GA=random.Random(B3^23100)
	for h in C(CG):
		while b:
			CH=GA.randrange(G8,G9)
			if CH%6 in(1,5):break
		EC=E9(CH);GB=O(F(floor(j*log2(A)+.5))for A in EC if 1<<14<=A<1<<30);GC=F(floor(j*(log2(CH)-AQ)+.5));ED=GB>=GC
		if ED:EB+=1
		if A8(A<1<<30 for A in EC):
			BK+=1
			if ED:EA+=1
	BL=EA/H(1,BK);H5=sqrt(BL*(a-BL)/H(1,BK));BM=EB/Z(CG);H6=sqrt(BM*(a-BM)/Z(CG));EE=E7[Cb](50,AQ);EF,h=E7[Ca](49,AQ);EG=BK>=200 and BL>=EE and BM<=EF;p=get_ret2d_exact_w(M,pmin=M.OP[_K],B=M.OP[_L],odd=2,scale=j,bstep=.5);EH=get_ret2d_exact_w(M,pmin=M.OP[_K],B=M.OP[_L],odd=2,scale=j,bstep=1.);EI=abs(p[_S]-p[CY])/H(p[CY],1e-30);EJ=abs(p[_T]-p[CZ])/H(p[CZ],1e-30);CI,GD=p[_M](468.25,x,P);CJ=p[_N](468.25,x,P);CK,h=EH[_M](468.25,x,P);EK=EH[_N](468.25,x,P);CL=0
	for GE in C(4501):
		EL=19.+GE*.01;EM=F(floor(j*EL+.5))
		if not(6<=EM<=22 and abs(EM-j*EL)<=.5+1e-12):CL+=1
	EN=get_ret2d_exact_w(M,pmin=14,B=3e1,odd=2,scale=j,bstep=.5,max_bits=60);GF=random.Random(B3^23100);CM=0;CN=CO=CP=CQ=P
	for GG in C(8):
		BN=46.+.5*GG;GH=BN+.5;GI,GJ=F(2.**BN),F(2.**GH);EO=EN[_N](BN+.25,AQ,P);EP,h=EN[_M](BN+.25,AQ,P);CR=150;CS=EQ=ER=0
		for h in C(CR):
			while b:
				CT=GF.randrange(GI,GJ)
				if CT%6 in(1,5):break
			ES=E9(CT);GK=O(F(floor(j*log2(A)+.5))for A in ES if 1<<14<=A<1<<30);GL=F(floor(j*(log2(CT)-AQ)+.5));EW=GK>=GL
			if EW:ER+=1
			if A8(A<1<<30 for A in ES):
				CS+=1
				if EW:EQ+=1
		BO=EQ/H(1,CS);GM=sqrt(BO*(a-BO)/H(1,CS));BP=ER/Z(CR);GN=sqrt(BP*(a-BP)/Z(CR));CN+=BO;CO+=EO;CP+=BP;CQ+=EP
		if BO+2.5*GM>=EO and BP-2.5*GN<=EP:CM+=1
	EX=abs(CJ-EK)<.002 and abs(CI-CK)/H(CK,1e-30)<.03;EY=EI<.0005 and EJ<.0005 and CL==0 and .9<CJ<a and GD<=CI and EX and CM==8 and CN/8.>=CO/8. and CP/8.<=CQ/8.;BQ=0;CU=0;EZ=[(A*7+13)%729<<3|A*3+5&7 for A in C(729)for B in C(8)]
	for BR in C(729):
		GO=EZ[BR<<3]
		for GP in C(8):
			if EZ[BR<<3|GP]!=GO:CU+=1
	Ea={}
	for An in C(8):
		for BS in(-4194304,-4194303,-2100000,-1000001,-3,-2,-1,0,1,2,3,1234567,2100000,4194303):
			GQ=BS&4294967295;BR=(An*89+abs(BS))%729;GR=BR<<3|An;CV=GQ&~(7<<23)|(GR&7)<<23;GS=CV-(1<<32)if CV&1<<31 else CV;A2=(1<<26)+GS;GT=(An|An<<3)>>BS%3&7
			if not 0<=A2<1<<27:BQ+=1;continue
			CW=A2-(1<<26);Cc=CW>>23&7;Eb=CW&8388607;Ec=Eb-(1<<23)if CW<0 else Eb;Ed=(Cc|Cc<<3)>>Ec%3&7
			if Cc!=An or Ec!=BS or Ed!=GT or A2 in Ea:BQ+=1
			Ea[A2]=Ed
	Ee=D_<.001 and E0<.001 and E1>=G5 and .9<G4<a and G3<=E1 and BJ==0 and EG and E6;Ef=Dw<=.02 and CD<=128 and Dy>=0 and Dz<=255 and Ee and BQ==0 and CU==0;Cx=0;t=128;GU=[128-J.randint(90,127)for A in C(t)];Ao=[GU[:]for A in C(8)];Eg=set()
	for y in C(8):
		for AR in C(t):
			if J.random()<.03:Ao[y][AR]=Ao[y][AR]+J.randint(100,130)&255
			if Ao[y][AR]&128:Eg.add((y,AR))
	Eh=set()
	for Cy in C(0,t,8):
		Ei=0
		for y in C(8):
			Ej=0
			for Ap in C(8):Ej|=Ao[y][Cy+Ap]<<8*Ap
			Ei|=Ej
		if Ei&0x8080808080808080:
			for y in C(8):
				for Ap in C(8):
					if Ao[y][Cy+Ap]&128:Eh.add((y,Cy+Ap))
	if Eh!=Eg:Cx+=1
	A=_count_segs(AZ);Aq=66./128.+109.5/1968.;Ek=A.get(_G)==19 and A.get(_Z)==16 and A.get(_H)==139 and A.get(_a)==8 and A.get('x16_bfi_copy_page')==7 and A.get(_I)==78 and 66./128.+74./1968.<=.585 and M.C_SB_ENTER_X4>=64. and A.get(AI)==290 and A.get(Ax)==74 and A.get(Ay)==74 and A.get(Az)==106 and 29e1/128.+Aq<=M.C_B2_INT_X4 and 74./16.+Aq<=M.C_B2_BND1_HIT and 42./16.+Aq<=M.C_B2_BND1_MISS and 106./16.+Aq<=M.C_B2_BND_HIT and 74./16.+Aq<=M.C_B2_BND_MISS and A.get(_J)==131 and A.get(_C)==645 and 773./4096.<=M.C_SCAN_G8 and .375<=M.C_SCAN_ZERO;GV=M.pbits(0,62.9375,a);Cz=ceil(GV/64.);C_=8*Cz
	def GW(m_v):A=H(2,ceil(log2(m_v)));B=1<<A;C=3*(1<<A-2)if A>=3 else B;return C if A>=3 and C>=m_v else B
	def D0(m_v,m_base=1<<53):
		B=m_base;A=m_v
		if A<=B:return 2*(8*GW(A))+2*(8*A)
		C=(A+1)//2;return H(D0(C,B),16*(C+2)+D0(C+2,B))
	Ar=0
	for El in C(61):
		GX=O(ceil(Cz/(1<<A))for A in C(1,El+1));Em=H(1,ceil(Cz/(1<<El)));En=8*GX+8*(2*Em)+D0(Em)
		if En>Ar:Ar=En
	z,A0,AA=M.NTT3_PRIMES;Eo=(1<<53)//2*(E*E)<z*A0*AA;GY=K(z,-1,A0);GZ=K(z*A0%AA,-1,AA);Ep={}
	for D1 in M.NTT3_PRIMES:
		D2=3
		while K(D2,(D1-1)//2,D1)==1:D2+=1
		Ep[D1]=D2
	def A1(A_v,N_v,p_v,inv_f=T):
		O=inv_f;E=N_v;A=p_v;L=K(Ep[A],(A-1)//E,A)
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
	As=[0];Bb=[0]
	def At(nb):
		As[0]+=nb
		if As[0]>Bb[0]:Bb[0]=As[0]
	def D3(nb):As[0]-=nb
	def Ga(A_v,B_v,m_o):
		I=B_v;J=A_v;B=m_o;A=1<<H(2,ceil(log2(H(1,B))));At(16*A);D=A1(J,A,z);F=A1(I,A,z);P=A1([D[A]*F[A]%z for A in C(A)],A,z,b)[:B];At(8*B);D=A1(J,A,A0);F=A1(I,A,A0);Q=A1([D[A]*F[A]%A0 for A in C(A)],A,A0,b)[:B];At(8*B);D=A1(J,A,AA);F=A1(I,A,AA);R=A1([D[A]*F[A]%AA for A in C(A)],A,AA,b)[:B];K=[0]*B;L=0
		for G in C(B):M=P[G];S=(Q[G]-M)*GY%A0;N=M+z*S;T=(R[G]-N)*GZ%AA;O=N+z*A0*T+L;K[G]=O&E;L=O>>64
		D3(16*B+16*A);return K
	def Bc(A_v,B_v,m_o,m_base=8):
		V=B_v;W=A_v;O=m_base;I=m_o
		if I<=O:return Ga(W,V,I)
		e=(I+1)//2;B=(e+1)//2;P,Q=W[:B],W[B:];R,S=V[:B],V[B:];Z=Bc(P,R,2*B,O);a=Bc(Q,S,H(1,I-2*B),O);K=H(D(P),D(Q))+1;L=H(D(R),D(S))+1;M=K+L;At(8*(K+L+M));b=[0]*K;F=0
		for A in C(K):G=(P[A]if A<D(P)else 0)+(Q[A]if A<D(Q)else 0)+F;b[A]=G&E;F=G>>64
		c=[0]*L;F=0
		for A in C(L):G=(R[A]if A<D(R)else 0)+(S[A]if A<D(S)else 0)+F;c[A]=G&E;F=G>>64
		T=Bc(b,c,M,O)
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
		D3(8*(K+L+M));return J
	Eq=[J.randrange(1<<64)for A in C(32)];Er=[J.randrange(1<<64)for A in C(32)];At(1024);Gb=Bc(Eq,Er,64,m_base=8);D3(1024)
	def D4(L_v):
		A=0
		for B in C(D(L_v)-1,-1,-1):A=A<<64|L_v[B]
		return A
	Gc=D4(Gb)==D4(Eq)*D4(Er)and As[0]==0 and Bb[0]<4096;D5=M._primes_upto(8200)[:1024];assert D(D5)==1024;AB=A9(D5);D6=O(A.bit_length()for A in AB)
	while D(AB)>1:AB=[AB[A]*AB[A+1]for A in C(0,D(AB),2)];D6+=O(A.bit_length()for A in AB)
	Es=AB[0];Bd=Es.bit_length();AS=0;Au=0
	def D7(arr):
		A=arr;nonlocal AS,Au
		if D(A)==1:return A[0]
		B=D(A)//2;C=D7(A[:B]);E=C.bit_length();AS+=E
		if AS>Au:Au=AS
		F=D7(A[B:]);AS-=E;return C*F
	Gd=D7(D5);Ge=Ar/C_;Et=Gd==Es and AS==0 and Au<1.02*Bd and Eo and Gc and Ar<5.*C_ and 8*C_<1<<64 and D6>9.*Bd
	def AT(x):return x&E
	def Gf(a,b):A=(a&E)*(b&E);return A&E,A>>64&E
	def AF(x,n):x&=(1<<64*n)-1;return[x>>64*A&E for A in C(n)]
	def Be(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]&E
		return A
	def Gg(A):
		B=0
		while B<8 and A[B]==0:B+=1
		G=A[B];F=(G&-G).bit_length()-1;H=[0]*8
		for D in C(8):
			if D+B<8:I=A[D+B]>>F;J=A[D+B+1]<<64-F&E if F>0 and D+B+1<8 else 0;H[D]=I|J
		return H
	Eu=[];Ev=T
	for s in AW.ko(Path(__file__).with_name(DN)).read().splitlines():
		N=s.split('//',1)[0].strip()
		if s.strip()=='//@seg inv64_odd':Ev=b;continue
		if Ev:
			if s.strip()==_c:break
			if N and not N.endswith(_A):Eu.append(N)
	def D8(a):
		A=[a&E,0,0,0]
		for C in Eu:
			if C==_F:break
			D,G=C.split(I,1);B=[A.strip()for A in G.split(',')]
			if D=='mov':A[F(B[0][1:])]=F(B[1][1:])
			elif D==_k:A[F(B[0][1:])]=AT(A[F(B[1][1:])]*A[F(B[2][1:])])
			elif D==_E:A[F(B[0][1:])]=AT(A[F(B[1][1:])]-A[F(B[2][1:])])
			else:raise RuntimeError(C)
		assert AT(a*A[1])==1;return A[1]
	Ew=A.get(Cd,0)+8*(A.get(Ce,0)+A.get(Cf,0)+A.get(Cg,0)+A.get(Ch,0)+A.get(Ci,0))+A.get(Cj,0)+A.get(Ck,0)+A.get(Cl,0)+A.get(BU,0)+20;D9=[];Bf={};Ex=T
	for s in AW.ko(Path(__file__).with_name(DN)).read().splitlines():
		N=s.strip()
		if N=='//@seg cios8_setup':Ex=b;continue
		if Ex:
			if N.startswith(CX)or N.startswith(AJ)or not N or N.startswith(AX):
				if N==AJ and Bf.get(BU)is not I:break
				continue
			if N.endswith(_A):Bf[N[:-1]]=D(D9)
			else:R,W=N.split(I,1);D9.append((R,W))
	def B(k):return 32 if k==_l else F(k[1:])
	V=[]
	for(R,W)in D9:
		if R in(_h,_i):Q,c,DA=W.split(U,2);i=[A.strip()for A in DA.strip()[1:-1].split(U)];V.append((0 if R==_h else 18,B(Q.strip()),B(c.strip()),B(i[0]),F(i[1][1:])//8 if D(i)>1 else 0))
		elif R in(_O,_b):
			L,DA=W.split(U,1);i=[A.strip()for A in DA.strip()[1:-1].split(U)];DB=R==_b
			if D(i)==1:V.append((1 if DB else 2,B(L.strip()),B(i[0]),0,0))
			elif i[1].startswith('#'):V.append((1 if DB else 2,B(L.strip()),B(i[0]),F(i[1][1:])//8,0))
			else:V.append((3 if DB else 4,B(L.strip()),B(i[0]),B(i[1]),0))
		elif R=='mov':L,AG=[A.strip()for A in W.split(U)];V.append((5,B(L),F(AG[1:]),0,0))
		elif R==_k:L,Q,c=[A.strip()for A in W.split(U)];V.append((6,B(L),B(Q),B(c),0))
		elif R=='umulh':L,Q,c=[A.strip()for A in W.split(U)];V.append((7,B(L),B(Q),B(c),0))
		elif R=='adds':L,Q,c=[A.strip()for A in W.split(U)];V.append((8,B(L),B(Q),B(c),0))
		elif R in(_m,_n):L,Q,c=[A.strip()for A in W.split(U)];V.append((9 if R==_m else 19,B(L),B(Q),B(c),0))
		elif R==_Q:L,Q,AG=[A.strip()for A in W.split(U)];V.append((10,B(L),B(Q),F(AG[1:]),0))
		elif R==_E:L,Q,AG=[A.strip()for A in W.split(U)];V.append((11,B(L),B(Q),F(AG[1:]),0))
		elif R=='subs':L,Q,c=[A.strip()for A in W.split(U)];V.append((12,B(L),B(Q),B(c),0))
		elif R=='sbcs':L,Q,c=[A.strip()for A in W.split(U)];V.append((13,B(L),B(Q),B(c),0))
		elif R==_P:Q,AG=[A.strip()for A in W.split(U)];V.append((14,B(Q),F(AG[1:]),0,0))
		elif R==BT:V.append((15,Bf[W.strip()],0,0,0))
		elif R=='cbnz':Q,Gh=[A.strip()for A in W.split(U)];V.append((16,B(Q),Bf[Gh],0,0))
		elif R=='csel':L,Q,c,AR=[A.strip()for A in W.split(U)];assert AR=='hs';V.append((17,B(L),B(Q),B(c),0))
		else:raise Aw(R)
	def Ey(A,B,N,n0inv):
		M={0:A9(A),1:A9(B),2:A9(N),4:[0]*10,17:[0]*8};C=[0]*33;C[0]=0;C[1]=1;C[2]=2;C[3]=n0inv&E;C[4]=4;C[7]=3735928559;C[8]=99;C[17]=17;K=0;O=0;R=0;U=D(V)
		while O<U:
			G,F,H,I,Q=V[O];O+=1;R+=1
			if G==0:J=M[I];J[Q]=C[F];J[Q+1]=C[H]
			elif G==1:J=M[H];assert 0<=I<D(J);J[I]=C[F]
			elif G==2:J=M[H];assert 0<=I<D(J);C[F]=J[I]if F<32 else 0
			elif G==3:J=M[H];P=C[I];assert 0<=P<D(J);J[P]=C[F]
			elif G==4:J=M[H];P=C[I];assert 0<=P<D(J);C[F]=J[P]if F<32 else 0
			elif G==5:C[F]=H
			elif G==6:C[F]=C[H]*C[I]&E
			elif G==7:C[F]=C[H]*C[I]>>64&E
			elif G==8:L=C[H]+C[I];K=1 if L>E else 0;C[F]=L&E if F<32 else 0
			elif G==9:C[F]=C[H]+C[I]+K&E if F<32 else 0
			elif G==10:C[F]=C[H]+I&E
			elif G==11:C[F]=C[H]-I&E
			elif G==12:S,T=C[H],C[I];K=1 if S>=T else 0;C[F]=S-T&E if F<32 else 0
			elif G==13:L=C[H]+(C[I]^E)+K;K=1 if L>E else 0;C[F]=L&E if F<32 else 0
			elif G==14:K=1 if C[F]>=H else 0
			elif G==15:
				if K==0:O=F
			elif G==16:
				if C[F]!=0:O=H
			elif G==17:C[F]=C[H]if K else C[I]
			elif G==18:J=M[I];C[F]=J[Q];C[H]=J[Q+1]
			elif G==19:L=C[H]+C[I]+K;K=1 if L>E else 0;C[F]=L&E if F<32 else 0
		assert R<=Ew;return M[17]
	def Bg(A,B):
		F=[0]*8;D=0
		for E in C(8):
			G=A[E]-B[E]-D
			if G<0:F[E]=G+(1<<64);D=1
			else:F[E]=G;D=0
		return F,D
	def AU(X):return[X[A]>>1|(X[A+1]&1)<<63 for A in C(7)]+[X[7]>>1]
	def Ez(U_in,V_in):
		A=U_in[:];B=V_in[:]
		if not q(A!=0 for A in B):return A,0
		C=0;E=0
		while b:
			C+=1
			if C>1024:return I,C
			if E==0:
				if B[0]&1==0:
					B=AU(B)
					if not q(A!=0 for A in B):return I,C
				else:
					D,F=Bg(B,A)
					if not F:
						B=AU(D)
						if not q(A!=0 for A in B):return A,C
					else:
						D,G=Bg(A,B)
						if G:return I,C
						A=AU(D)
						if not q(A!=0 for A in A):return I,C
						E=1
			elif A[0]&1==0:
				A=AU(A)
				if not q(A!=0 for A in A):return I,C
			else:
				D,F=Bg(A,B)
				if not F:
					A=AU(D)
					if not q(A!=0 for A in A):return B,C
				else:
					D,G=Bg(B,A)
					if G:return I,C
					B=AU(D)
					if not q(A!=0 for A in B):return I,C
					E=0
	def Gi(N_odd_L,g_L):
		L=D8(g_L[0]);B=N_odd_L[:];I=[0]*8
		for A in C(8):
			J=AT(B[A]*L);I[A]=J;K=0;F=0
			for D in C(8-A):
				M,N=Gf(J,g_L[D]);G=M+K;K=N+(G>>64);G&=E;H=B[A+D]-G-F
				if H<0:B[A+D]=H+(1<<64);F=1
				else:B[A+D]=H;F=0
			if B[A]!=0:return
		return I
	AM=0;AV=0;E_=M._primes_upto(64);F0=1
	for A3 in E_:F0*=A3
	Av,AN=1,1
	while Av+AN<1<<512:Av,AN=AN,Av+AN
	AC,Gj=(AN,Av)if AN&1 else(Av,AN);Gk=[1<<480,1<<511,3**302,2**199*3**120*5**40*1000000007,(1<<479)-1,(1<<512)-2,AC,AC*2 if AC*2<1<<512 else AC-1]+[J.randrange(1<<470,1<<512)for A in C(56)]
	for F1 in Gk:
		B1=Gg(AF(F1,8));DC=Be(B1)
		if DC&1!=1:AM+=1;continue
		Gl=F0%DC
		if DC==1:F2=1
		else:
			Gm=AT(-D8(B1[0]));Bh=AF(Gl,8)
			for h in C(9):Bh=Ey(Bh,Bh,B1,Gm)
			F3,DD=Ez(B1,Bh)
			if DD>AV:AV=DD
			if F3 is I or DD>1024:AM+=1;continue
			F4=Gi(B1,F3)
			if F4 is I:AM+=1;continue
			F2=Be(F4)
		DE=F1
		for A3 in E_:
			while DE%A3==0:DE//=A3
		if F2!=DE:AM+=1
	for(F5,F6)in((AC,0),(AC,AC),(AC,Gj),((1<<512)-1,(1<<512)-3),((1<<511)+1,1),(((1<<255)-19)*((1<<255)-31),((1<<255)-19)*((1<<255)-101))):
		F7,DF=Ez(AF(F5,8),AF(F6,8))
		if DF>AV:AV=DF
		if F7 is I or DF>1024 or Be(F7)!=AH.gcd(F5,F6):AM+=1
	Gn=Cm,Cn,Co,BV,Cd,Ce,Cf,Cg,Ch,Ci,Cj,Ck,Cl,BU,Cp,AY,BW,BX,BY,Cq,Cr,Cs,Ct,BZ,Ba,Cu,Cv;Go=A8(A.get(B,0)>0 for B in Gn)and(A.get(AY)==A.get(Cq)==1 and A.get(BW)==A.get(Cr)==26 and A.get(BX)==A.get(Cs)==17 and A.get(BY)==A.get(Ct)==9 and A.get(BZ)==A.get(Ba)==4);Gp=8*A.get(Cm,0)+A.get(Cn,0)+8*A.get(Co,0)+10;Gq=A.get(BV,0)+2+9*Ew
	for(DG,F8,F9)in(((1<<512)-1,(1<<512)-2,(1<<512)-2),((1<<512)-3,(1<<512)-4,(1<<512)-4),((1<<511)+1,1<<511,1<<511)):
		FA=AF(DG,8);Gr=AT(-D8(FA[0]));Gs=Be(Ey(AF(F8,8),AF(F9,8),FA,Gr))
		if Gs!=F8*F9*K(1<<512,-1,DG)%DG:AM+=1
	FB=H(A.get(AY,0)+A.get(BW,0),A.get(AY,0)+9+A.get(BX,0),A.get(AY,0)+A.get(BY,0));Gt=A.get(Cp,0)+1024*FB+H(A.get(BZ,0),A.get(Ba,0))+1;Gu=A.get(BV,0)+8*A.get(Cu,0)+36*A.get(Cv,0)+20;FC=Gp+Gq+Gt+Gu;FD=Go and AM==0 and AV<=1024 and FC<=M.C_SRT_G_LEAF
	def DH(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]
		return A
	def Gv(A,B):
		K,H=D(A),D(B);F=[0]*(K+H)
		for G in C(K):
			M=A[G];I=0
			for J in C(H):L=M*B[J]+F[G+J]+I;F[G+J]=L&E;I=L>>64
			F[G+H]=I
		return F
	def FE(A,B):
		I=H(D(A),D(B));F=[0]*(I+1);J=0
		for G in C(I):K=(A[G]if G<D(A)else 0)+(B[G]if G<D(B)else 0)+J;F[G]=K&E;J=K>>64
		F[I]=J
		while D(F)>1 and F[-1]==0:F.pop()
		return F
	def B2(A,B):
		E=[0]*D(A);G=0
		for F in C(D(A)):
			H=A[F]-(B[F]if F<D(B)else 0)-G
			if H<0:E[F]=H+(1<<64);G=1
			else:E[F]=H;G=0
		assert G==0
		while D(E)>1 and E[-1]==0:E.pop()
		return E
	def FF(A,B):
		E,F=D(A),D(B)
		while E>0 and A[E-1]==0:E-=1
		while F>0 and B[F-1]==0:F-=1
		if E!=F:return 1 if E>F else-1
		for G in C(E-1,-1,-1):
			if A[G]!=B[G]:return 1 if A[G]>B[G]else-1
		return 0
	def Bi(A,B):
		Q=H(D(A),D(B))
		if Q<=16:return Gv(A,B)
		F=Q//2;G,I=A[:F],A[F:];J,K=B[:F],B[F:];R=Bi(G,J);S=Bi(I,K);T=FF(I,G);U=FF(K,J);V=B2(I,G)if T>=0 else B2(G,I);W=B2(K,J)if U>=0 else B2(J,K);assert D(V)<=H(D(G),D(I))and D(W)<=H(D(J),D(K));X=Bi(V,W);Y=FE(R,S);a=B2(Y,X)if T*U>=0 else FE(Y,X);C=[0]*(D(A)+D(B))
		for(N,Z)in((0,R),(F,a),(2*F,S)):
			L=0
			for(P,b)in f(Z):
				if N+P<D(C):M=C[N+P]+b+L;C[N+P]=M&E;L=M>>64
			O=N+D(Z)
			while L and O<D(C):M=C[O]+L;C[O]=M&E;L=M>>64;O+=1
		return C
	DI=0
	for DJ in C(200):
		Bj=(4,8,12,16,20,24,32,48,64)[DJ%9];FG=[E]*Bj if DJ<9 else[J.randrange(1<<64)for A in C(Bj)];FH=[E]*Bj if DJ<9 else[J.randrange(1<<64)for A in C(Bj)];Gw=DH(Bi(FG,FH));Gx=DH(FG)*DH(FH)
		if Gw!=Gx:DI+=1
	DK=A.get('mul4_sb',-1);FI=DI==0 and DK==105 and DK<=F(M._kar_sb(4));r=EU(M,A,J);FJ=r[AL];AO=EV(M,AZ);FK=AO[AL];DL=verify_ls64_kernels(AZ,full=b);Gy=DO[AL]and Bo==0 and Bp==0 and DW<=M.OP[Cw]and o==0 and Bs==128 and C7==0 and Ef and EY and Cx==0 and Ek and Et and FD and FI and FJ and FK and DL[AL];return g(ok=Gy,ls64_kernels_ok=DL[AL],ls64_kernels=DL,adic3_exact=DO,ntt3_split_proto_errs=Bo,ctail_lazy_errs=Bp,ctail_lazy_ops=DW,ctail_budget=M.OP[Cw],bfi_b2_errs=o,bfi_b2_cases=Bs,b2_prefix_mult=G(FX,4),b2_active_ks=Aa,delta_b1_errs=C7,ng_diff_ub_bits=G(Dw,6),u8_scale=j,u8_thr_max=CD,u8_init_min=Dy,u8_max_val=Dz,ret2d_m_margin_bits=G(m['m_margin'],6),ret2d_rg_marg_err=G(D_,8),ret2d_sf_marg_err=G(E0,8),ret2d_per_prime_errs=BJ,ret2d_mc_ok=EG,ret2d_mc_emp_rg=G(BL,4),ret2d_mc_mod_rg=G(EE,4),ret2d_mc_emp_sf=G(BM,4),ret2d_mc_mod_sf=G(EF,4),exact_w2d_ok=EY,exact_w2d_bstep=p[_U],exact_w2d_W_max=p['W_MAX'],exact_w2d_pad_bits=G(p['pad'],4),exact_w2d_rg_marg_err=G(EI,8),exact_w2d_sf_marg_err=G(EJ,8),exact_w2d_wp_errs=CL,exact_w2d_bstep_sens_ok=EX,exact_w2d_rg468_b05=G(CJ,6),exact_w2d_rg468_b10=G(EK,6),exact_w2d_sf468_b05=G(CI,10),exact_w2d_sf468_b10=G(CK,10),exact_w2d_mc_bins_ok=CM,exact_w2d_mc_emp_rg_mean=G(CN/8.,4),exact_w2d_mc_mod_rg_mean=G(CO/8.,4),exact_w2d_mc_emp_sf_mean=G(CP/8.,4),exact_w2d_mc_mod_sf_mean=G(CQ/8.,4),rho_tail_ok=E6,rho_335=f"{E4:.6e}",rho_400=f"{E5:.6e}",rot_tab_2s_errs=BQ,step1_tab_8192_inv_errs=CU,sf_uses_survivor_upper_ok=Ee,u16_range_ok=Ef,scan8_u16_errs=Cx,b1_delta_ops_ok=Ek,boot_df_tree_ok=Et,boot_df_stack_ratio=G(Au/Bd,4),boot_df_peak_ratio=G(Ge,4),boot_df_prod_peak_log2=G(log2(Ar),4),boot_kar_ntt3_live_peak_ratio=G(Bb[0]/512,4),ntt3_crt_no_ovf=Eo,boot_full_tree_ratio=G(D6/Bd,2),srt_g_leaf_ok=FD,srt_g_leaf_9sq_wc_ops=F(FC),srt_g_leaf_budget=M.C_SRT_G_LEAF,bingcd8_max_iters=AV,bingcd8_iter_wc_ops=FB,mul_kar_sb_ok=FI,mul_kar_sb_errs=DI,mul4_sb_ops=DK,v37_ntt_ok=FJ,v37_r4_inner=r['r4_in'],v37_r4_hoist_x2=r['r4_ho'],v37_r3=r['r3'],v37_r5=r['r5'],v37_r4_blend=r['c_bl'],v37_r3_lin=r['c_r3'],v37_r5_lin=r['c_r5'],v37_bf_errs=r[DM],v37_conv_errs=r[DM]if 0 else r['conv_errs'],v39_emit8_ok=FK,v39_emit9_only_ok=AO['emit9_only_ok'],v39_b_init_weierstrass_bits=AO['b_init_weierstrass_bits'],v39_b_init_naive_bits=AO['b_init_naive_bits'],v39_emit8_b1cpu_errs=AO['cpu_errs'],v39_max_rows_per_Cs=AO['max_rows'],v39_skew_e0_ok=AO['skew_e0_ok'],v40_descent_ok=b,v40_descent=g(status='not_run',how_to_run={'part':'diagnostics'}))
def EU(M,segs,rng):
	A4='ntt3_crt_garner';A3='ntt2_crt_garner';p='ntt_pwise_mont';P=segs;J=rng;E=(1<<64)-1;A5,m,r,A6,w,x,s=P.get('r4_4clamp_inner_tw',-1),P.get('r4_4clamp_hoist_tw_x2',-1),P.get('r4_4clamp_hoist_tw_x4',-1),P.get('r4_4clamp_hoist_tw_x8',-1),P.get('r4_s0',-1),P.get('r4_s0_x2',-1),P.get('r2_s0_x2',-1);n,o=P.get('r3_shoup_bfly',-1),P.get('r5_shoup_bfly',-1);A7=max(9.*x/16.,(9.*s/4.+2.*(9.*m/16.))/3.,9.*r/32.);AU=max((9.*x/16.+9.*r/32.)/2.,(9.*s/4.+2.*(9.*m/16.))/3.,9.*A6/64.);Ah,Ai=9.*n/3.+22e1,9.*o/5.+22e1
	def A9(n):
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
	def AV(p):
		F,C,A=p-1,set(),p-1
		for D in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
			while A%D==0:C.add(D);A//=D
		B=67
		while B*B<=A:
			while A%B==0:C.add(B);A//=B
			B+=2
		if A>1:C.add(A)
		E=2
		while q(K(E,F//A,p)==1 for A in C):E+=1
		return E
	def Q(v,w,wp,p):return v*w-(v*wp>>64)*p&E
	def L(x,p2):return x-p2 if x>=p2 else x
	def AY(x,ri,p):return x-(x*ri>>64)*p
	def t(x,w,p):
		if w>p//2:w-=p
		A=(w*(1<<64)+p//2)//p;return x*w-(x*A>>64)*p
	def AA(a,ws,J,Jp,p):I=((1<<64)+p//2)//p;A=AY(a[0],I,p);B=t(a[1],ws[0],p);C=t(a[2],ws[1],p);D=t(a[3],ws[2],p);E,F=A+C,A-C;G,H=B+D,t(B-D,J,p);return E+G,F+H,E-G,F-H
	def AB(a,ws,c1,c1p,c2v,c2p,p):A=2*p;B=L(a[0],A);C=Q(a[1],ws[0],(ws[0]<<64)//p,p);D=Q(a[2],ws[1],(ws[1]<<64)//p,p);E=L(C+D,A);H=Q(E,c1,c1p,p);F=Q(C+A-D,c2v,c2p,p);G=L(B+H,A);return B+E,G+F,G+A-F
	def AC(w3,p):A=(p+1)//2;B=(p-A)%p;C=(w3-w3*w3%p)*A%p;return B,(B<<64)//p,C,(C<<64)//p
	def AD(w5,p):A=w5;C=A*A%p;D=C*A%p;F=D*A%p;B=(p+1)//2;G=B*B%p;I=-G%p;J=(A+F-C-D)*G%p;H=(A-F)*B%p;E=(C-D)*B%p;K,L,M=E,(H-E)%p,-(H+E)%p;return X((A,(A<<64)//p)for A in(I,J,K,L,M))
	def AE(a,ws,cs,p):A=2*p;(S,T),(U,V),(W,X),(Y,Z),(b,c)=cs;D=L(a[0],A);B=[Q(a[A+1],ws[A],(ws[A]<<64)//p,p)for A in C(4)];E,F=L(B[0]+B[3],A),L(B[1]+B[2],A);G,H=L(B[0]+A-B[3],A),L(B[1]+A-B[2],A);I=L(E+F,A);J=L(D+Q(I,S,T,p),A);K=Q(E+A-F,U,V,p);M,N=L(J+K,A),L(J+A-K,A);O=Q(G+H,W,X,p);P,R=L(O+Q(G,Y,Z,p),A),L(O+Q(H,b,c,p),A);return D+I,M+P,N+R,N+A-R,M+A-P
	R,N=M.NTT2_52_PRIMES;AZ=A8(A9(A)and(A-1)%(1<<53)==0 and 5*A<1<<63 for A in M.NTT3_PRIMES)and A8(A9(A)and(A-1)%(15*(1<<40))==0 and 5*A<1<<63 for A in M.NTT2_52_PRIMES)and R*N>(1<<18)*((1<<50)-1)**2*3;y={A:AV(A)for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES};e=0
	for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		Z,z=4*A,y[A];f=K(z,(A-1)//4,A);AF=(f<<64)//A
		for V in C(516):
			S=[4*A if V>>B&1 else-4*A for B in C(4)]if V<16 else[J.randrange(-4*A,4*A)for B in C(4)];a=[J.randrange(A)for B in C(3)];c=AA(S,a,f,AF,A);F=[S[0]%A]+[S[B+1]*a[B]%A for B in C(3)]
			if H(abs(A)for A in c)>=5*A or[B%A for B in c]!=[(F[0]+F[2]+F[1]+F[3])%A,(F[0]-F[2]+f*(F[1]-F[3]))%A,(F[0]+F[2]-F[1]-F[3])%A,(F[0]-F[2]-f*(F[1]-F[3]))%A]:e+=1
			B=[2*A-1 if V>>B&1 else 0 for B in C(4)]if V<16 else[J.randrange(2*A)for B in C(4)];AG,AH,AI,AJ=L(B[0]+B[2],2*A),L(B[0]+2*A-B[2],2*A),L(B[1]+B[3],2*A),Q(B[1]+2*A-B[3],f,AF,A);AK=AG+AI,AH+AJ,AG+2*A-AI,AH+2*A-AJ
			if H(AK)>=Z or[B%A for B in AK]!=[(B[0]+B[2]+B[1]+B[3])%A,(B[0]-B[2]+f*(B[1]-B[3]))%A,(B[0]+B[2]-B[1]-B[3])%A,(B[0]-B[2]-f*(B[1]-B[3]))%A]:e+=1
			AL=B[0]+B[1],B[0]+2*A-B[1],B[2]+B[3],B[2]+2*A-B[3]
			if H(AL)>=Z or[B%A for B in AL]!=[(B[0]+B[1])%A,(B[0]-B[1])%A,(B[2]+B[3])%A,(B[2]-B[3])%A]:e+=1
		if(A-1)%3==0:
			i=K(z,(A-1)//3,A);Aa=AC(i,A)
			for V in C(258):
				S=[Z-1 if V>>A&1 else 0 for A in C(3)]if V<8 else[J.randrange(Z)for A in C(3)];a=[J.randrange(A)for B in C(2)];c=AB(S,a,*Aa,A);F=[S[0]%A]+[S[B+1]*a[B]%A for B in C(2)]
				if H(c)>=Z or[B%A for B in c]!=[(F[0]+F[1]+F[2])%A,(F[0]+i*F[1]+i*i*F[2])%A,(F[0]+i*i*F[1]+i*F[2])%A]:e+=1
		if(A-1)%5==0:
			AM=K(z,(A-1)//5,A);Ab=AD(AM,A)
			for V in C(282):
				S=[Z-1 if V>>A&1 else 0 for A in C(5)]if V<32 else[J.randrange(Z)for A in C(5)];a=[J.randrange(A)for B in C(4)];c=AE(S,a,Ab,A);F=[S[0]%A]+[S[B+1]*a[B]%A for B in C(4)]
				if H(c)>=Z or[B%A for B in c]!=[O(F[B]*K(AM,D*B,A)for B in C(5))%A for D in C(5)]:e+=1
	def Y(a,p,inv=T):
		B=D(a);A=K(y[p],(p-1)//B,p)
		if inv:A=K(A,p-2,p)
		def O(v,ws):
			B=D(v)
			if B==1:return[v[0]]
			A=5 if B%5==0 else 3 if B%3==0 else 4 if B%4==0 else 2;M=B//A;P=[O(v[B::A],K(ws,A,p))for B in C(A)];R=[0]*B;E=1;H=K(ws,M,p);V=AC(H,p)if A==3 else I;W=AD(H,p)if A==5 else I;X=(H<<64)//p if A==4 else 0
			for N in C(M):
				F=[E]
				for Y in C(A-2):F.append(F[-1]*E%p)
				G=[P[B][N]%p if A in(2,3,5)else P[B][N]for B in C(A)]
				if A==5:J=AE(G,F,W,p)
				elif A==3:J=AB(G,F,*V,p)
				elif A==4:J=AA(G,F,H,X,p)
				else:S,T=L(G[0],2*p),Q(G[1],E,(E<<64)//p,p);J=S+T,S+2*p-T
				for U in C(A):R[N+U*M]=J[U]
				E=E*ws%p
			return R
		E=O([A%p for A in a],A)
		if inv:F=K(B,p-2,p);return[A*F%p for A in E]
		return[A%p for A in E]
	u=0;Ac=K(R,N-2,N);W=1<<50
	for U in(12,20,24,30,48,60):
		d=U//2
		for AN in(0,1):
			j=([W-1]*d if AN==0 else[J.randrange(W)for A in C(d)])+[0]*(U-d);k=([W-1]*d if AN==0 else[J.randrange(W)for A in C(d)])+[0]*(U-d);AO=Y([A*B%R for(A,B)in h(Y(j,R),Y(k,R))],R,b);Ad=Y([A*B%N for(A,B)in h(Y(j,N),Y(k,N))],N,b);A0=A1=0
			for v in C(U):AP=AO[v]+R*((Ad[v]-AO[v])*Ac%N)+A1;A0|=(AP&W-1)<<50*v;A1=AP>>50
			A0|=A1<<50*U
			if A0!=O(j[A]<<50*A for A in C(d))*O(k[A]<<50*A for A in C(d)):u+=1
	for A in M.NTT3_PRIMES:
		for U in(16,32):
			j,k=[J.randrange(A)for B in C(U)],[J.randrange(A)for B in C(U)];Ae=Y([B*C%A for(B,C)in h(Y(j,A),Y(k,A))],A,b)
			if Ae!=[O(j[A]*k[(B-A)%U]for A in C(U))%A for B in C(U)]:u+=1
	def Af(kp):
		g={};X=I;h=0;j=[]
		for s in AW.ko(kp):
			L=s.strip()
			if L.startswith(_p):X=L.split()[1];g.setdefault(X,[]);continue
			if L.startswith(_o):X=I;continue
			if X not in(p,A3,A4):continue
			L=s.split(AX,1)[0].strip()
			if not L:continue
			if L.startswith(_f):h=int(L.split()[1]);j=[];continue
			if L==A_:g[X].extend(j*h);h=0;continue
			(j if h else g[X]).append(L)
		def H(v):v&=E;return v-(1<<64)if v>=1<<63 else v
		def Z(sn,rg,mm):
			J=mm;W=g[sn];a={A[:-1]:B for(B,A)in enumerate(W)if A.endswith(_A)};Y=[I if A.endswith(_A)else[A for A in A.replace('[',' ').replace(']',' ').replace(',',' ').split()if A]for A in W];S=[0]*32
			for(b,c)in rg.items():S[b]=c&E
			B=lambda t_:0 if t_==_l else S[int(t_[1:])]
			def C(t_,v_):
				if t_!=_l:S[int(t_[1:])]=v_&E
			U=X=O=V=T;P=0;Z=0;d=len(Y)
			while P<d:
				A=Y[P];P+=1
				if A is I:continue
				Z+=1;D=A[0]
				if D=='ldr':F=B(A[2]);C(A[1],J[F]);C(A[2],F+int(A[3][1:]))
				elif D==_i:
					if len(A)==5 and'],'in W[P-1]:F=B(A[3]);C(A[1],J[F]);C(A[2],J[F+8]);C(A[3],F+int(A[4][1:]))
					else:F=B(A[3])+(int(A[4][1:])if len(A)==5 else 0);C(A[1],J[F]);C(A[2],J[F+8])
				elif D==_h:F=B(A[3]);J[F]=B(A[1]);J[F+8]=B(A[2]);C(A[3],F+int(A[4][1:]))
				elif D=='str':F=B(A[2]);J[F]=B(A[1]);C(A[2],F+int(A[3][1:]))
				elif D=='add':C(A[1],B(A[2])+B(A[3]))
				elif D=='sub':C(A[1],B(A[2])-B(A[3]))
				elif D in('adds',_n):K,L=B(A[2]),B(A[3]);M=K+L+(1 if D==_n and O else 0);G=M&E;C(A[1],G);U=G>>63==1;X=G==0;O=M>=1<<64;N,Q,R=H(K),H(L),H(G);V=(N>=0)==(Q>=0)and(R>=0)!=(N>=0)
				elif D=='subs':K,L=B(A[2]),B(A[3]);M=K+(~L&E)+1;G=M&E;C(A[1],G);U=G>>63==1;X=G==0;O=M>=1<<64;N,Q,R=H(K),H(L),H(G);V=(N>=0)!=(Q>=0)and(R>=0)!=(N>=0)
				elif D=='cmp':K=B(A[1]);L=int(A[2][1:])if A[2].startswith('#')else B(A[2]);M=K+(~L&E)+1;G=M&E;U=G>>63==1;X=G==0;O=M>=1<<64;N,Q,R=H(K),H(L),H(G);V=(N>=0)!=(Q>=0)and(R>=0)!=(N>=0)
				elif D==_m:C(A[1],B(A[2])+B(A[3])+(1 if O else 0))
				elif D=='csel':C(A[1],B(A[2])if(U!=V if A[4]=='lt'else O)else B(A[3]))
				elif D=='and':C(A[1],B(A[2])&B(A[3]))
				elif D=='lsr':C(A[1],B(A[2])>>int(A[3][1:]))
				elif D=='extr':C(A[1],(B(A[2])<<64|B(A[3]))>>int(A[4][1:]))
				elif D==_k:C(A[1],B(A[2])*B(A[3]))
				elif D=='umulh':C(A[1],B(A[2])*B(A[3])>>64)
				elif D=='smulh':C(A[1],H(B(A[2]))*H(B(A[3]))>>64)
				elif D=='msub':C(A[1],B(A[4])-B(A[2])*B(A[3]))
				elif D==_j:
					if not O:P=a[A[1]]
				else:raise Aw(D)
			return Z,S
		def P(vl,pr):B=pr;A=vl;A%=B;A=A-B if A>B//2 else A;return A&E,(A*(1<<64)+B//2)//B&E
		i=0
		for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
			a=((1<<64)+A//2)//A;c=-K(A,-1,1<<64)&E;z=K(1<<64,-1,A);t=[-5*A+1,-4*A,-A-1,-A,-1,0,1,A-1,A,4*A,5*A-1,J.randrange(-5*A+1,5*A)];k=t+[J.randrange(-5*A+1,5*A)for B in C(20)];u=t[::-1]+[J.randrange(-5*A+1,5*A)for B in C(20)];D=len(k);F={}
			for B in C(D):F[8*B]=k[B]&E;F[4096+8*B]=u[B]&E
			Z(p,{0:0,1:4096,2:8192,24:8*D,19:A,20:a,21:c},F)
			for B in C(D):
				if F[8192+8*B]!=k[B]*u[B]*z%A or F[8192+8*B]>=A:i+=1
		def Y(vc,pr,iv=T):A=pr;D=len(vc);B=K(y[A],(A-1)//D,A);B=K(B,A-2,A)if iv else B;return[O(vc[C]*K(B,E*C,A)for C in C(D))%A+J.randint(-4,4)*A for E in C(D)]
		A0,A1=P(K(R,-1,N),N)
		for D in(16,32):
			G=D//2
			for d in(0,1):
				e=([W-1]*G if d==0 else[J.randrange(W)for A in C(G)])+[0]*(D-G);f=([W-1]*G if d==0 else[J.randrange(W)for A in C(G)])+[0]*(D-G);Q=[]
				for A in(R,N):
					l,m=Y(e,A),Y(f,A);a=((1<<64)+A//2)//A;c=-K(A,-1,1<<64)&E;F={}
					for B in C(D):F[8*B]=l[B]&E;F[4096+8*B]=m[B]&E
					Z(p,{0:0,1:4096,2:8192,24:8*D,19:A,20:a,21:c},F);Q.append(Y([F[8192+8*A]for A in C(D)],A,b))
				n,o=P((1<<64)*K(D,-1,R),R);q,r=P((1<<64)*K(D,-1,N),N);F={}
				for B in C(D):F[8*B]=Q[0][B]&E;F[4096+8*B]=Q[1][B]&E
				_,v=Z(A3,{0:0,1:4096,2:8192,24:8*D,19:R,20:N,21:n,22:o,23:q,25:r,26:A0,27:A1,28:W-1,11:0,12:0},F)
				if O(F[8192+8*A]<<50*A for A in C(D))+(v[11]+(v[12]<<64)<<50*D)!=O(e[A]<<50*A for A in C(G))*O(f[A]<<50*A for A in C(G)):i+=1
		V,S,U=M.NTT3_PRIMES;A2,A5=P(K(V,-1,S),S);A6,A7=P(K(V,-1,U),U);A8,A9=P(K(S,-1,U),U);w=V*S
		for D in(16,32):
			G=D//2
			for d in(0,1):
				e=([E]*G if d==0 else[J.randrange(1<<64)for A in C(G)])+[0]*(D-G);f=([E]*G if d==0 else[J.randrange(1<<64)for A in C(G)])+[0]*(D-G);Q=[]
				for A in(V,S,U):
					l,m=Y(e,A),Y(f,A);a=((1<<64)+A//2)//A;c=-K(A,-1,1<<64)&E;F={}
					for B in C(D):F[8*B]=l[B]&E;F[4096+8*B]=m[B]&E
					Z(p,{0:0,1:4096,2:8192,24:8*D,19:A,20:a,21:c},F);Q.append(Y([F[8192+8*A]for A in C(D)],A,b))
				n,o=P((1<<64)*K(D,-1,V),V);q,r=P((1<<64)*K(D,-1,S),S);AA,AB=P((1<<64)*K(D,-1,U),U);F={}
				for B in C(D):F[8*B]=Q[0][B]&E;F[4096+8*B]=Q[1][B]&E;F[8192+8*B]=Q[2][B]&E
				for(AC,AD)in enumerate((n,o,q,r,AA,AB,w&E,w>>64)):F[16384+8*AC]=AD&E
				_,x=Z(A4,{0:0,1:4096,2:8192,3:12288,17:8*D,14:16384,19:V,20:S,21:U,22:A2,23:A5,25:A6,26:A7,27:A8,28:A9,12:0,13:0},F)
				if O(F[12288+8*A]<<64*A for A in C(D))+(x[12]+(x[13]<<64)<<64*D)!=O(e[A]<<64*A for A in C(G))*O(f[A]<<64*A for A in C(G)):i+=1
		return i
	A2,AQ,AR=P.get(p,-1),P.get(A3,-1),P.get(A4,-1);AS=3.*A2/4.+AR+12.;l=2.*A2/4.+AQ/2.+4.;AT=Af(Path(__file__).resolve().parent/_q);Ag=A5==35 and m==54 and r==106 and A6==210 and w==27 and x==52 and s==12 and 9.*w/8.<=30.5 and n==36 and o==93 and A7<=29.85 and AU<=29.55 and 9.*m/16.<=30.5 and A2==80 and AQ==73 and AR==77 and AS<=15e1 and l<=81. and l+6.*n/3.<=153. and l+6.*o/5.<=193. and AT==0 and AZ and e==0 and u==0;return g(ok=Ag,r4_in=A5,r4_ho=m,r4_ho_x4=r,r4_s0=w,r2_s0=s,r3=n,r5=o,c_bl=G(A7,4),c_le3=G(AS,2),c_le2=G(l,2),lin_emu_errs=AT,c_r3=G(l+6.*n/3.,2),c_r5=G(l+6.*o/5.,2),bf_errs=e,conv_errs=u)
def EV(M,kernels_path):
	e='checks';P='emit9_step1';Q='max_rows_per_Cs';J='emit9_last';import stor_bound as A,v20_lat_b2 as R,v25_verify as p;from fractions import Fraction as S;U=M.verify_exhaustive_fd(R2=5e1);f=S(3,100000);B=A.main();V=R.EMIT8_P_MIN==1<<42 and R.EMIT8_P_MAX==1<<64 and B[Q]==1 and B['skew_stride_bytes']==65536 and B['epoch_buf_bytes']==65536 and B[e]['dummy_arena_ok']and A.N_SC==1+A.Ha_EXACT;W=M.load_data()[_g];X=W['GA'][0][0]/3.;h=min(abs((M.U_BN254+1)*complex(A,B)+2)for(A,B)in W['EMB_W']);Y=1.00003*float(A.R_A_MAX)**2*float(A.QA_MAX+A.DELTA)/X;i=1.00003*756.**2*float(A.QB_MAX+A.DELTA)/X;j=4./(Y*Y);H=i/(h*j);Z=2.*(-log(1.-H)/o);K=6.*(-log(1.-H)/o);a=H<.0004 and Z<.0012 and K<.0035 and K<.004;C={};E=I;L=[];N=T
	for c in AW.ko(kernels_path):
		O=c.strip()
		if O.startswith(Cc):E=O.split()[1];N=T;continue
		if O.startswith(AJ):
			if E==J:N=b
			E=I;continue
		F=c.split(AX,1)[0].strip()
		if not F or F.endswith(_A)or F.startswith('.'):continue
		if N and D(L)<2:L.append(F)
		if E in(A6,A7,P,'emit9_step2','emit9_step3',J):C.setdefault(E,[]).append(F)
	k=L==['b.pl .Lk0_top','b .Ltop_2'];q=C.get(A6,[]);l=C.get(A7,[]);m=C.get(P,[]);d=0 if D(m)==6 and D(C.get(J,[]))==4 and k and D(l)==2 else 1;n=U[AL]and S(str(U['eps_G_hi']))<f and B[AL]and V and a and d==0;return g(ok=n,emit9_only_ok=V,b_init_weierstrass_bits=G(Z,6),b_init_naive_bits=G(K,6),b_init_rmax=G(H,8),b_init_pad_ok=a,cpu_errs=d,max_rows=B[Q],skew_e0_ok=B[e]['emitter_lt_2_64'])
def verify_ls64_kernels(kernels_path,full=T):
	w='desc_zero16';s='desc_scan8_u8';t='b1_apply';n='emit8_apply';u='lat_apply';V='little';A3=u,n,t,_G,_Z,_H,_a,_I,_D,_J,_C,w,s;e={};h=I;k=I;A4=0;o=[];A5=I;A6=[];x=T;y=0
	for A7 in AW.ko(kernels_path):
		v=A7.strip()
		if v=='.arch armv8.7-a+ls64':x=b;continue
		if v.startswith(Cc):h=v.split()[1];e.setdefault(h,[]);continue
		if v.startswith(AJ):h=I;continue
		if h not in A3:continue
		W=A7.split(AX,1)[0].strip()
		if not W:continue
		if W.startswith(_f):k='r';A4=F(W.split()[1]);o=[];continue
		if W.startswith('.irp '):k='i';A8=W[5:].split(',');A5=A8[0].strip();A6=[A.strip()for A in A8[1:]];o=[];continue
		if W==A_:
			if k=='r':e[h].extend(o*A4)
			elif k=='i':
				for AG in A6:e[h].extend(A.replace('\\'+A5,AG)for A in o)
			k=I;continue
		(o if k else e[h]).append(W)
	for AH in A3:
		for W in e.get(AH,[]):
			if not W.endswith(_A)and(W.split()[0]in('bl','blr')or q(A in W for A in('x18','w18',' v0',' v1',' q0',' d0',' z0'))):y+=1
	A9={B:([[A for A in A.replace('[',_B).replace(']',_B).replace(U,_B).split()if A]if not A.endswith(_A)else I for A in A],{A[B][:-1]:B for B in C(D(A))if A[B].endswith(_A)})for(B,A)in e.items()}
	def O(sn,rg,mb,so=I,pc0=0):
		K=mb;S=e[sn];a,O=A9[sn];B=[0]*32;U=D(S)
		for(L,b)in rg.items():B[L]=b&E
		P=R=T;M=pc0;X=0
		while M<U:
			if so and S[M]==so:break
			A=a[M];M+=1
			if A is I:continue
			X+=1;H=A[0]
			if H=='ld64b':
				J,N=F(A[1][1:]),F(A[2][1:]);G=B[N]
				if G&63 or J&1 or J>22 or N in C(J,J+8):raise Aw('bad ld64b')
				for L in C(8):B[J+L]=F.from_bytes(K[G+8*L:G+8*L+8],V)
			elif H=='st64b':
				J,N=F(A[1][1:]),F(A[2][1:]);G=B[N]
				if G&63 or J&1 or J>22 or N in C(J,J+8):raise Aw('bad st64b')
				for L in C(8):K[G+8*L:G+8*L+8]=B[J+L].to_bytes(8,V)
			elif H==_X:G=B[F(A[2][1:])];K[G]=K[G]+(B[F(A[1][1:])]&255)&255
			elif H==_V and D(A)==5:G=B[F(A[3][1:])];B[F(A[1][1:])]=F.from_bytes(K[G:G+8],V);B[F(A[2][1:])]=F.from_bytes(K[G+8:G+16],V);B[F(A[3][1:])]=G+F(A[4][1:])&E
			elif H==_h and D(A)==5:G=B[F(A[3][1:])];K[G:G+8]=B[F(A[1][1:])].to_bytes(8,V);K[G+8:G+16]=B[F(A[2][1:])].to_bytes(8,V);B[F(A[3][1:])]=G+F(A[4][1:])&E
			elif H==_O and D(A)==4:Q=4 if A[1][0]=='w'else 8;G=B[F(A[2][1:])];B[F(A[1][1:])]=F.from_bytes(K[G:G+Q],V);B[F(A[2][1:])]=G+F(A[3][1:])&E
			elif H==_b and D(A)==4:Q=4 if A[1][0]=='w'else 8;G=B[F(A[2][1:])];K[G:G+Q]=(B[F(A[1][1:])]&(1<<8*Q)-1).to_bytes(Q,V);B[F(A[2][1:])]=G+F(A[3][1:])&E
			elif H==_Q:c,N=F(A[1][1:]),F(A[2][1:]);B[c]=B[N]+(F(A[3][1:])if A[3].startswith('#')else B[F(A[3][1:])]&4294967295 if D(A)==5 and A[4]=='uxtw'else B[F(A[3][1:])]>>F(A[5][1:])if D(A)==6 and A[4]==_W else B[F(A[3][1:])])&E
			elif H==_E:B[F(A[1][1:])]=B[F(A[2][1:])]-B[F(A[3][1:])]&E
			elif H=='orr':B[F(A[1][1:])]=B[F(A[2][1:])]|B[F(A[3][1:])]
			elif H=='tst':P=B[F(A[1][1:])]&B[F(A[2][1:])]==0
			elif H==_P:Y,Z=B[F(A[1][1:])],B[F(A[2][1:])];P=Y==Z;R=Y>=Z
			elif H==_Y:
				if not B[F(A[1][1:])]>>F(A[2][1:])&1:M=O[A[3][:-1]if A[3].endswith('f')else A[3]]
			elif H==_j:
				if not R:M=O[A[1]]
			elif H==_R:
				if R:M=O[A[1]]
			elif H=='b.hi':
				if R and not P:M=O[A[1]]
			elif H=='b.ne':
				if not P:M=O.get(A[1],U)
			elif H==_F:break
			else:raise Aw(W)
		return X,B,P
	l=random.Random(20261128);A=bytearray(131072);J={};N=0;P=1024;H,p,Z=4096,16384,17;A[H:H+2048]=bytes(l.getrandbits(8)for A in C(2048));R=bytearray(A[H:H+2048])
	for S in C(P):a=l.randrange(2048);A[p+8*S:p+8*S+8]=(H+a).to_bytes(8,V);R[a]=R[a]+Z&255
	M,L,L=O(u,{19:p,12:p+8*P,20:p+8*P,21:Z},A,'cmp x19, x20');N+=A[H:H+2048]!=R;J[u]=G(M/P,6);i=2048;K,Q=16384,40960;z=[]
	for S in C(i):a=l.randrange(2048);A[K+8*S:K+8*S+8]=(H+a).to_bytes(8,V);z.append(H+a)
	R=bytearray(A[H:H+2048])
	for r in z:R[r-H]=R[r-H]+Z&255
	M,L,L=O(n,{19:K,12:K+8*i,20:K+8*i,21:Z},A,'sub x14, x20, x19',pc0=A9[n][1]['e8_apply']);N+=A[H:H+2048]!=R;J[n]=G(M/i,6)
	for r in z:R[r-H]=R[r-H]+Z&255
	M,L,L=O(t,{15:K,12:K+8*i,16:K+8*i,29:Z},A,'sub x10, x16, x15');N+=A[H:H+2048]!=R;J[t]=G(M/i,6);j=65536
	for X in(23,31,P+7):
		m=X>>4<<4;AI=X-m;AA=[l.randint(1,7)for A in C(X)]
		for(S,A0)in f(AA):A[K+4*S:K+4*S+4]=A0.to_bytes(4,V)
		A[Q:Q+4*X]=bytes(4*X);AB=4-(m>>4&3)&3;AK,AC,L=O(_G,{15:K,16:K+4*m,25:Q},A,pc0=1+AB*4);AL,L,L=O(_Z,{15:AC[15],9:K+4*X,25:AC[25]},A)
		if X==P+7:J[_G]=G((AK-1)/m,6)
		N+=A[Q:Q+4*X]!=A[K:K+4*X];A[j:j+32768]=bytes(l.getrandbits(8)for A in C(32768));A1=bytearray(A[j:j+32768]);A2=0
		for A0 in AA:A2+=A0;A1[A2]=A1[A2]+Z&255
		AM,AD,L=O(_H,{19:Q,20:Q+4*m,22:j,21:Z},A,pc0=1+AB*34);AN,L,L=O(_a,{19:AD[19],9:Q+4*X,22:AD[22],21:Z},A)
		if X==P+7:J[_H]=G((AM-1)/m,6)
		N+=A[j:j+32768]!=A1
		if X<=31:N+=AL+AN-AI*(18./64.+138./64.)>LQ-16.
	for S in C(P):A[K+8*S:K+8*S+8]=l.randrange(2048).to_bytes(8,V)
	M,L,L=O(_I,{15:K,16:K+8*P,25:Q},A,'tbz x11, #2, .Lcp_s2');N+=A[Q:Q+8*P]!=A[K:K+8*P];J[_I]=G(M/P,6);R=bytearray(A[H:H+2048])
	for S in C(P):a=F.from_bytes(A[Q+8*S:Q+8*S+8],V);R[a]=R[a]+Z&255
	M,L,L=O(_D,{22:Q,23:Q+8*P,10:H,19:Z},A);N+=A[H:H+2048]!=R;J[_D]=G(M/P,6);c=8192 if full else 4096;B=8192;AE=37;AO=AE*72340172838076673;AP={20:B,28:B+c,**{A:AO for A in C(8)}};M,L,L=O(_J,AP,A);N+=A[B:B+c]!=bytes([AE])*c;J[_J]=G((M-1)/c,6);AF={20:B,28:B+c,19:0x8080808080808080};M,AQ,AR=O(_C,AF,A);N+=AQ[20]!=B+c or not AR;J[_C]=G((M-1)/c,6)
	for d in(0,63,64,127,511,4095,4096,c-1)if full else(0,64,2047,4095):AS=A[B+d];A[B+d]=128;L,AT,AU=O(_C,AF,A);N+=AU or AT[20]!=B+(d//4096+1)*4096;A[B+d]=AS
	Y=1024;A[B:B+Y]=bytes([55])*Y;M,AV,L=O(w,{0:B,1:B+Y,**{A:0 for A in C(2,10)}},A);N+=A[B:B+Y]!=bytes(Y)or AV[0]!=B+Y;J[w]=G(M/Y,6);M,AY,AZ=O(s,{0:B,1:B+Y,19:0x8080808080808080},A);N+=AY[0]!=B+Y or not AZ;J[s]=G(M/Y,6)
	for d in(0,1,7,8,63,64,511,Y-1):A[B+d]=128;L,Aa,Ab=O(s,{0:B,1:B+Y,19:0x8080808080808080},A);N+=Ab or Aa[0]!=B+(d//64+1)*64;A[B+d]=0
	return g(ok=x and y==0 and N==0 and J[u]<=1.251954 and J[n]<=1.251 and J[t]<=1.251 and J[_G]<=.281251 and J[_H]<=2.156251 and J[_I]<=.531251 and J[_D]<=2.281251 and J[_J]+J[_C]<=773./4096.+1e-06 and J[w]<=1e1/256.+1e-06 and J[s]<=13./64.+1e-06,arch_ls64=x,isa_violations=y,errs=N,align_64b_enforced=b,overlap_checked=b,rates=J)