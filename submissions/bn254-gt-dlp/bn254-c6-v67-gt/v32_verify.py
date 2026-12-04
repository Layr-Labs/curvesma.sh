_g='t4_geom'
_f='.rept '
_e='sieve_sf'
_d='large_geo'
_c='//@end'
_b='str'
_a='delta_b1_apply_tail'
_Z='delta_b1_copy_tail'
_Y='tbz'
_X='staddb'
_W='lsr'
_V='ldp'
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
CX='//@seg '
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
BT='b.lo'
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
	j=odd;E=sl_step;U=pmin;N=dstep;L=scale;A=bstep;k=U,B,j,L,A,N,E,max_bits
	if k in i:return i[k]
	W=max_bits;l,A8=-4e1,4e1;J=ceil(W/A);Q=F(G(l/N));m=F(G(A8/N));D=m-Q+1;t=.04;S=M.Retention(B,B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=W,tilt=t,odd=j);K=M.Retention(Z(W),B,prime_min=1<<U,explicit_bits=14,step=A,max_bits=W+1,tilt=.005,odd=j)
	def u(tilt_v,is_sf):
		x=tilt_v;p=is_sf;f=[g()for A in C(J+1)];d=P;AC=F(floor(L*U+.5));AD=F(ceil(L*B+.5))+1;y=c(set([Z(U),Z(B)]+[(A-.5)/L for A in C(AC,AD+1)if U<(A-.5)/L<B]))
		for(i,q)in h(y[:-1],y[1:]):
			z=F(floor(L*.5*(i+q)+.5));A0=H(4,F(ceil((q-i)/.05)));r=(q-i)/A0
			for AE in C(A0):
				j=i+(AE+.5)*r;R=G(j/A)
				if R>J:continue
				A1=R*A-z/L;s=ceil(A1/N)if p else floor(A1/N);A2=exp(x*R*A)*r/j;d+=A2;A3=f[R];A3[s]=A3.get(s,P)+A2
				for M in C(2,5):
					A4=M*R
					if A4>J:break
					e=exp(M*x*R*A-(M-1)*o*j)*r/(M*j)
					if e<=1e-25:break
					k=f[A4]
					if p:A5=-a if M%2==0 else a;d+=A5*e;A6=H(Q,n(m,M*s));k[A6]=k.get(A6,P)+A5*e
					else:
						d+=e
						for t in C(1,M+1):AF=AH.comb(M,t)*(a if t%2==1 else-a);A7=H(Q,n(m,floor((M*R*A-t*z/L)/N)));k[A7]=k.get(A7,P)+AF*e
		A8=[(A,H(abs(A*C)for C in f[A].values()),X((B,A*C,abs(A*C))for(B,C)in f[A].items()))for A in C(1,J+1)if f[A]];l=[[P]*D for A in C(J+1)];l[0][-Q]=exp(-d);A9=[(-Q,-Q)]+[(D,-1)]*J;_mx=[P]*(J+1);_mx[0]=l[0][-Q];_ad,_ml,_rp,_mp,_ab=_op.add,_op.mul,_it.repeat,map,abs
		for T in C(A8[0][0],J+1):
			S=l[T];AG=a/T;I=D;K=-1;_t3=1e-17*T
			for(u,_mb,AI)in A8:
				if u>T:break
				_tu=T-u;_b0=_mx[_tu]
				if _b0*_mb<_t3:continue
				v=l[_tu];V,W=A9[_tu]
				if V>W:continue
				for(E,w,_b1)in AI:
					if _b0*_b1<_t3:continue
					Y=V if V+E>=0 else-E;b=W if W+E<D else D-1-E
					if Y<=b:
						S[Y+E:b+1+E]=_mp(_ad,S[Y+E:b+1+E],_mp(_ml,v[Y:b+1],_rp(w)))
						if Y+E<I:I=Y+E
						if b+E>K:K=b+E
					if not p and V+E<0:
						AA=O(v[V:n(W+1,-E)])
						if AA:
							S[0]+=w*AA;I=0
							if 0>K:K=0
					if W+E>=D:
						AB=O(v[H(V,D-E):W+1])
						if AB:
							S[D-1]+=w*AB
							if D-1<I:I=D-1
							K=D-1
			if I<=K:
				S[I:K+1]=_mp(_ml,S[I:K+1],_rp(AG));_mx[T]=H(_mp(_ab,S[I:K+1]))
				while I<=K and _ab(S[I])<1e-26:I+=1
				while K>=I and _ab(S[K])<1e-26:K-=1
				A9[T]=I,K
		return l,d
	v,A9=u(t,b);w,AG=u(.005,T);AA=exp(A9-S.normalizers[r]);AB=S.co(s);x=K.co(s);AC=K.co(_d);y=[P]*(J+1);Y=J
	while Y>0 and x[Y]<1e-22:Y-=1
	for(z,R)in f(AC):
		if R>1e-22:
			for A0 in C(n(J-z,Y)+1):y[z+A0]+=R*x[A0]
	A1=[[P]*D for A in C(J+1)];A2=[[P]*D for A in C(J+1)]
	for d in C(J+1):
		V=P
		for(p,R)in f(v[d]):V+=R;A1[d][p]=V
		V=P
		for(p,R)in f(w[d]):V+=R;A2[d][p]=V
	q=.5/L+.016+.5*A;AD=S.denominator;A3=K.denominator;A4={};A5={};A6={};e={}
	def AE(n_int,sl_c):
		O=n_int;J=F(floor(sl_c/E))
		if J<0:return P
		R=O,J;B=A4.get(R)
		if B is not I:return B
		K=G(O/A);S=J*E-q;V=n(K,ceil((S-l)/A)+1);T=P
		for L in C(H(0,V+1)):
			U=AB[L]
			if U>1e-22:
				M=floor((S-L*A)/N)-Q
				if M>=0:T+=U*A1[K-L][M if M<D else D-1]
		B=H(P,n(a,T*AA/AD[K]));A4[R]=B;return B
	def AF(n_int,sl_c):
		R=n_int;S=F(ceil(sl_c/E));J=R,S;U=A5.get(J)
		if U is not I:return U,A6[J]
		B=G(R/A)
		if B not in e:e[B]=K.two(B,B,0,I,T)/A3[B]
		V=S*E+q;Z=n(B,ceil((V-l)/A)+1);W=P
		for M in C(H(0,Z+1)):
			X=y[M]
			if X>1e-22:
				O=floor((V-M*A)/N)-Q
				if O>=0:W+=X*A2[B-M][O if O<D else D-1]
		L=W/A3[B];Y=e[B]if e[B]<L else L;A5[J]=L;A6[J]=Y;return L,Y
	A7=g(get_rg=AE,get_sf_s0=AF,ret_1d_rg=S,ret_1d_sf=K,scale=L,bstep=A,dstep=N,sl_step=E,m_margin=q,sv_rg_sum_350=O(v[n(J,G(350/A))]),sv_rg_ref_350=S.co(_e)[n(J,G(350/A))],sv_sf_sum_350=O(w[n(J,G(350/A))]),sv_sf_ref_350=K.co(r)[n(J,G(350/A))]);i[k]=A7;return A7
_EW_CACHE={}
def get_ret2d_exact_w(M,pmin=24,B=61.5,odd=2,scale=j,bstep=.5,max_bits=488):
	p=max_bits;i=odd;N=pmin;J=scale;A=bstep;j=N,B,i,J,A,p
	if j in _EW_CACHE:return _EW_CACHE[j]
	Q=p;E=ceil(Q/A);D=ceil(H(F(floor(J*(N+A*.01)+.5))/(N+A*.01)for A in C(F((B-N)*100)+1))*(Q+2))+2;S=M.Retention(B,B,prime_min=1<<N,explicit_bits=14,step=A,max_bits=Q,tilt=.04,odd=i);K=M.Retention(Z(Q),B,prime_min=1<<N,explicit_bits=14,step=A,max_bits=Q+1,tilt=.005,odd=i)
	def q(tv,sf):
		M=[{}for A in C(E+1)];W=P;q=c(set([Z(N),Z(B)]+[(A-.5)/J for A in C(F(floor(J*N+.5)),F(ceil(J*B+.5))+2)if N<(A-.5)/J<B]))
		for(R,k)in h(q[:-1],q[1:]):
			g=F(floor(J*.5*(R+k)+.5));r=H(4,F(ceil((k-R)/.05)));l=(k-R)/r
			for A0 in C(r):
				i=R+(A0+.5)*l;T=G(i/A)
				if T>E:continue
				s=exp(tv*T*A)*l/i;W+=s;M[T][g]=M[T].get(g,P)+s
				for Q in C(2,5):
					Y=Q*T
					if Y>E:break
					b=exp(Q*tv*T*A-(Q-1)*o*i)*l/(Q*i)
					if b<=1e-25:break
					if sf:t=-a if Q%2==0 else a;W+=t*b;d=n(D,Q*g);M[Y][d]=M[Y].get(d,P)+t*b
					else:
						W+=b
						for m in C(1,Q+1):d=n(D,m*g);M[Y][d]=M[Y].get(d,P)+AH.comb(Q,m)*(a if m%2==1 else-a)*b
		u=[(A,H(abs(A*C)for C in M[A].values()),X((B,A*C,abs(A*C))for(B,C)in M[A].items()))for A in C(1,E+1)if M[A]];j=[[P]*(D+1)for A in C(E+1)];j[0][0]=exp(-W);v=[(0,0)]+[(D+1,-1)]*E;A4=[P]*(E+1);A4[0]=j[0][0];A5,A6,A7,A8,A9=_op.add,_op.mul,_it.repeat,map,abs
		for U in C(u[0][0],E+1):
			V=j[U];A1=a/U;I,K=D+1,-1;A3=1e-17*U
			for(p,_mb,A2)in u:
				if p>U:break
				_up=U-p;B0=A4[_up]
				if B0*_mb<A3:continue
				S,e=v[_up]
				if S>e:continue
				w=j[_up]
				for(L,x,B1)in A2:
					if B0*B1<A3:continue
					f=e if e+L<=D else D-L
					if S<=f:
						y=S+L;R=f+1+L;V[y:R]=A8(A5,V[y:R],A8(A6,w[S:f+1],A7(x)))
						if y<I:I=y
						if f+L>K:K=f+L
					if e+L>D:
						z=O(w[H(S,D+1-L):e+1])
						if z:V[D]+=x*z;I=n(I,D);K=D
			if I<=K:
				V[I:K+1]=A8(A6,V[I:K+1],A7(A1));A4[U]=H(A8(A9,V[I:K+1]))
				while I<=K and A9(V[I])<1e-26:I+=1
				while K>=I and A9(V[K])<1e-26:K-=1
				v[U]=I,K
		return j,W
	t,A8=q(.04,b);u,AI=q(.005,T);A9=exp(A8-S.normalizers[r]);AA=S.co(s);v=K.co(s);AB=K.co(_d);w=[P]*(E+1);W=E
	while W>0 and v[W]<1e-22:W-=1
	for(x,y)in f(AB):
		if y>1e-22:
			for z in C(n(E-x,W)+1):w[x+z]+=y*v[z]
	_ac=_it.accumulate;A0=[list(_ac(r[::-1]))[::-1]+[P]for r in t];A1=[list(_ac(r[::-1]))[::-1]+[P]for r in u]
	AC,k=S.denominator,K.denominator;A2,A3,A4,L={},{},{},{};R,d,A5,AD=G((Q-4)/A),G(10/A),G(20/A),.02+.5*A;AJ=AH.sumprod;AK=[list(c)for c in h(*A0)];AL=[list(c)for c in h(*A1)];AM=[x if x>1e-22 else P for x in AA[:E+1]][::-1];AN=[x if x>1e-22 else P for x in w[:E+1]][::-1]
	def A6(ki,th):
		B=th;A=ki
		if B<=0:return a
		if B>D:return P
		Y=A2.get((A,B))
		if Y is not I:return Y
		Y=H(P,n(a,AJ(AM[E-A:],AK[B][:A+1])*A9/AC[A]));A2[A,B]=Y;return Y
	def l(ki,th):
		B=th;A=ki
		if B<=0:
			if A not in L:L[A]=K.two(A,A,0,I,T)/k[A]
			return a,L[A]
		if B>D:return P,P
		F=A3.get((A,B))
		if F is not I:return F,A4[A,B]
		if A not in L:L[A]=K.two(A,A,0,I,T)/k[A]
		Y=AJ(AN[E-A:],AL[B][:A+1])/k[A];M=L[A]if L[A]<Y else Y;A3[A,B]=Y;A4[A,B]=M;return Y,M
	def m(T0,sl,hw,eb=.02):
		B,C=T0-hw-eb,T0+hw+eb;A,D=F(floor(J*(B-sl)+.5)),F(floor(J*(C-sl)+.5))
		if A==D:return(B,C,A),
		E=sl+(A+.5)/J;return(B,E,A),(E,C,D)
	def AE(T0,sl,L0,hw=.25,eb=.02):
		D=eb+.5*A;B=a
		for(E,G,I)in m(T0,sl,hw,eb):
			for J in C(n(R,H(d,F(floor((E-D-L0)/A)))),n(R,H(d,F(ceil((G+D-L0)/A))))+1):B=n(B,A6(J,I))
		return B
	def AF(T0,sl,L0,hw=.25,eb=.02):
		E=eb+.5*A;B=D=P
		for(G,I,J)in m(T0,sl,hw,eb):
			for K in C(n(R,H(d,F(floor((G-E-L0)/A)))),n(R,H(d,F(ceil((I+E-L0)/A))))+1):L,M=l(K,J);B=H(B,L);D=H(D,M)
		return B,D
	def AG(E0,sl,hw=.25,eb=.02):B=eb+.5*A;D=F(floor(J*(E0-hw-eb-(sl+a))+.5));return H(l(A,D)[0]for A in C(n(R,H(A5,F(floor((E0-hw-B)/A)))),n(R,H(A5,F(ceil((E0+hw+B+a)/A))))+1))
	_s2c={}
	def _mk2s(p1=14,Kr=82.):
		k2=(p1,Kr)
		if k2 in _s2c:return _s2c[k2]
		S1=M.Retention(B,B,prime_min=1<<p1,explicit_bits=14,step=A,max_bits=Q,tilt=.04,odd=i);K1=M.Retention(Z(Q),B,prime_min=1<<p1,explicit_bits=14,step=A,max_bits=Q+1,tilt=.005,odd=i);R2r=M.Retention(Z(N),Z(N),prime_min=1<<p1,explicit_bits=14,step=A,max_bits=Q,tilt=.04,odd=i);R2s=M.Retention(Z(N),Z(N),prime_min=1<<p1,explicit_bits=14,step=A,max_bits=Q+1,tilt=.005,odd=i)
		s1r,s2r=S1.co(s),R2r.co(r);s1s,s2s=K1.co(s),R2s.co(r);rm=[P]*(E+1);Ws=E
		while Ws>0 and s2s[Ws]<1e-25:Ws-=1
		for xi,yv in f(AB):
			if yv>1e-25:
				for zi in C(n(E-xi,Ws)+1):rm[xi+zi]+=yv*s2s[zi]
		at=[(U,[(w,t[U][w],F(floor((Kr-1.5+w/J-U*A)/A)))for w in C(D+1)if t[U][w]>1e-26 and F(floor((Kr-1.5+w/J-U*A)/A))>=0])for U in C(E+1)];at=[x for x in at if x[1]]
		au=[(U,[(w,u[U][w],F(ceil((Kr+2.0+w/J-U*A)/A)))for w in C(D+1)if abs(u[U][w])>1e-26 and F(ceil((Kr+2.0+w/J-U*A)/A))>=0])for U in C(E+1)];au=[x for x in au if x[1]];pc={};cr={};cs={}
		def gp(dd):
			if dd not in pc:
				rr=[P]*(dd+1);rs=[P]*(dd+1);a1=a2=P
				for ri in C(dd+1):a1+=s2r[ri]*s1r[dd-ri];rr[ri]=a1;a2+=rm[ri]*s1s[dd-ri];rs[ri]=a2
				pc[dd]=rr,rs
			return pc[dd]
		def rg2w(ki,th):
			if th<=0:return a
			if th>D:return P
			if ki not in cr:
				bt=[P]*(D+1)
				for U,ls in at:
					if U>ki:break
					dd=ki-U;rr,_=gp(dd)
					for w,tv,mr in ls:bt[w]+=tv*rr[dd if mr>=dd else mr]
				ac=P;sv=A9/AC[ki];ar=[P]*(D+1)
				for w in C(D,-1,-1):ac+=bt[w];ar[w]=H(P,n(a,ac*sv))
				cr[ki]=ar
			return cr[ki][th]
		def sf2w(ki,th):
			if th<=0:return a,a,l(ki,th)[1]
			if th>D:return P,P,P
			s1v,smv=l(ki,th)
			if ki not in cs:
				bt=[P]*(D+1)
				for U,ls in au:
					if U>ki:break
					dd=ki-U;_,rs=gp(dd)
					for w,uv,ms in ls:bt[w]+=uv*rs[dd if ms>=dd else ms]
				ac=P;iv=a/k[ki];ar=[P]*(D+1)
				for w in C(D,-1,-1):ac+=bt[w];ar[w]=H(P,ac*iv)
				cs[ki]=ar
			return s1v,n(s1v,cs[ki][th]),smv
		def rg2b(T0,sl,L0,hw=.25,eb=.02):
			Dp=eb+.5*A;bv=a
			for E0,G0,th in m(T0,sl,hw,eb):
				for ki in C(n(R,H(d,F(floor((E0-Dp-L0)/A)))),n(R,H(d,F(ceil((G0+Dp-L0)/A))))+1):bv=n(bv,rg2w(ki,th))
			return bv
		def sf2b(T0,sl,L0,hw=.25,eb=.02):
			Dp=eb+.5*A;b1=b2=bs=P
			for E0,G0,th in m(T0,sl,hw,eb):
				for ki in C(n(R,H(d,F(floor((E0-Dp-L0)/A)))),n(R,H(d,F(ceil((G0+Dp-L0)/A))))+1):v1,v2,vs=sf2w(ki,th);b1=H(b1,v1);b2=H(b2,v2);bs=H(bs,vs)
			return b1,b2,bs
		_s2c[k2]=g(get_rg_wt=rg2w,get_sf_wt=sf2w,get_rg_bin=rg2b,get_sf_bin=sf2b);return _s2c[k2]
	e=n(E,G(350/A));A7=g(get_rg_wt=A6,get_sf_wt=l,get_rg_bin=AE,get_sf_bin=AF,get_sf_nonprim=AG,get_2stage=_mk2s,segs=m,ret_1d_rg=S,ret_1d_sf=K,scale=J,bstep=A,W_MAX=D,pad=AD,sv_rg_sum_350=O(t[e]),sv_rg_ref_350=S.co(_e)[e],sv_sf_sum_350=O(u[e]),sv_sf_ref_350=K.co(r)[e]);_EW_CACHE[j]=A7;return A7
def verify_exact_w2d_default(M):W='segs';B=M.OP['slack'];J=478.;E=F(floor(j*(J-B)+.5));K=128-E;X=H(F(floor(j*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));L=F(ceil(128.+j*B+.5+(X-j)*J+.02));A=get_ret2d_exact_w(M,pmin=M.OP[_K],B=M.OP[_L],odd=2,scale=j,bstep=.5);N=abs(A[_S]-A[CY])/H(A[CY],1e-30);Q=abs(A[_T]-A[CZ])/H(A[CZ],1e-30);R,Y=A[_M](468.25,B,P);S=A[_N](468.25,B,P);T=O(1 for A in C(4501)if not(6<=F(floor(j*(19.+A*.01)+.5))<=21 and abs(F(floor(j*(19.+A*.01)+.5))-j*(19.+A*.01))<=.5+1e-12));I=c({A[1]for A in M.load_data()['pool_quad']['bins']if A[2]});U=O(1 for C in I if D(A[W](C,B,.25,.016))==2);V=A8(1<=D(A[W](C,B,.25,.016))<=2 for C in I)and U>=18;return g(ok=E<=128 and K>=0 and L<=255 and N<.0005 and Q<.0005 and T==0 and .9<S<a and Y<=R and V,slack=B,bstep=A[_U],W_max=A['W_MAX'],pad_bits=G(A['pad'],4),u8_thr_max=E,u8_init_min=K,u8_max_val=L,rg_marg_err=G(N,8),sf_marg_err=G(Q,8),wp_errs=T,rg_468=G(S,6),sf_468=G(R,10),jump_bins_split=U,n_ng_bins=D(I),cm1_eps_b_segs_ok=V)
J=I
def get_exact_23_classes():
	global J
	if J is not I:return J
	R=6;B={(0,0):Fr(1,2)};S=Fr(1,2)
	for E in C(1,R):T=Fr(1,3**E);B[2,E]=T;S-=T
	B[2,R]=S;assert O(B.values())==1
	def L(d1,d2):
		A={}
		for((C,D),E)in d1.items():
			for((F,G),H)in d2.items():B=C+F,D+G;A[B]=A.get(B,Fr(0))+E*H
		return A
	k=L(L(B,B),B);l={(0,0):Fr(27,28),(6,0):Fr(1,28)};U=L(k,l);assert O(U.values())==1;M={}
	for((G,H),K)in U.items():E=n(G,12),n(H,12);M[E]=M.get(E,Fr(0))+K
	m=(Fr(7,9),0,0),(Fr(1,9),6,0),(Fr(7,72),0,6),(Fr(1,72),0,9);d71={(0,0):Fr(44,50),(2,0):Fr(4,50)*Fr(48,49),(4,0):Fr(4,50)*Fr(1,49),(0,2):Fr(2,50)*Fr(48,49),(0,4):Fr(2,50)*Fr(1,49)};d7=L(L(d71,d71),d71);d19={(0,0):Fr(14,20),(1,0):Fr(4,20)*Fr(18,19),(2,0):Fr(4,20)*Fr(1,19),(0,1):Fr(2,20)*Fr(18,19),(0,2):Fr(2,20)*Fr(1,19)};L7,L19=log2(7),log2(19);o,p=Fr(2,3),Fr(17,24);q,r=Fr(45,14),Fr(9,4);V=Z(o)+Z(q)*L3+Z(Fr(49,100))*L7+Z(Fr(19,90))*L19;W=Z(p)+Z(r)*L3+Z(Fr(49,200))*L7+Z(Fr(19,180))*L19;C0={}
	for(s,b,d)in m:
		for((G,H),t)in M.items():
			K=s*t;e0=b+G*L3;h0=d+H*L3
			if K<Fr(1,100000):C0[P,P]=C0.get((P,P),P)+Z(K);continue
			for((g7,h7),t7)in d7.items():
				K7=Z(K*t7)
				if K7<1e-6:C0[P,P]=C0.get((P,P),P)+K7;continue
				for((g9,h9),t9)in d19.items():
					F=K7*Z(t9)
					if F<1e-6 or(e0==P and h0==P and g7==0 and h7==0 and g9==0 and h9==0):C0[P,P]=C0.get((P,P),P)+F
					else:k_=(floor((e0+g7*L7+g9*L19)*4.)/4.,floor((h0+h7*L7+h9*L19)*4.)/4.);C0[k_]=C0.get(k_,P)+F
	A=[(F,e,h)for((e,h),F)in c(C0.items())];N=O(F*e for(F,e,_)in A);Q=O(F*h for(F,_,h)in A);i=c({A[1]for A in A});j=c({A[2]for A in A});u={B:A for(A,B)in f(i)};v={B:A for(A,B)in f(j)};w=X((A,u[B],v[C])for(A,B,C)in A);assert abs(O(F for(F,_,_)in A)-1.)<1e-12;assert N<=V+1e-12 and Q<=W+1e-12;J=g(classes=X(A),u_vf=X(i),u_vg=X(j),sparse_fg=w,ex_f_bits=V,ex_g_bits=W,trunc_f_bits=N,trunc_g_bits=Q,n_classes=D(A));return J
def ET(M,seed=20261123):
	E=get_exact_23_classes();L=(1,473,344,58,71,434),(1,642,473,17,681,58),(1,344,642,434,199,17)
	if M._OHM_CACHE is I:M.is_ideal_primitive_oh([1,0,0,0,0,0],[0,1,0,0,0,0])
	n=M._OHM_CACHE;R=0
	for F in L:
		for N in C(6):
			for Z in C(6):
				o=F[N]*F[Z]%729;p=O(n[N][Z][A]*F[A]for A in C(6))%729
				if o!=p:R+=1
	a=D({X(A%3 for A in A)for A in L})==3;from fractions import Fraction as S;r=[[S(A,3)for A in A]for A in M.ZK_NUM];A=[r[A][:]+[S(1 if A==B else 0)for B in C(6)]for A in C(6)]
	for B in C(6):
		b=next(C for C in C(B,6)if A[C][B]!=0);A[B],A[b]=A[b],A[B];s=A[B][B];A[B]=[A/s for A in A[B]]
		for P in C(6):
			if P!=B and A[P][B]:t=A[P][B];A[P]=[A[P][C]-t*A[B][C]for C in C(12)]
	u=[A[6:]for A in A]
	def c(poly):A=[O(S(poly[A])*u[A][B]for A in C(6))for B in C(6)];assert A8(A.denominator==1 for A in A);return[A.numerator for A in A]
	v={A:c(M.F_REC_COEFFS[A])for A in(8,6,4,2,0)};w=c(M.G_LEAD_COEFFS);x=[1,0,0,0,0,0];T=0
	for F in L:
		y=[O(v[B][A]*F[A]for A in C(6))%729 for B in(8,6,4,2,0)];z=[O(w[A]*F[A]for A in C(6))%729,O(x[A]*F[A]for A in C(6))%729]
		if y!=[1,374,615,650,286]or z!=[68,1]:T+=1
	f=random.Random(seed);h=lambda x:6 if x%729==0 else next(A for A in C(6)if x//3**A%3!=0);Q=0;U=0
	while U<1500:
		A0=[f.randrange(729)for A in C(6)];A1=[f.randrange(729)for A in C(6)];i=[O(A0[A]*B[A]for A in C(6))%729 for B in L];j=[O(A1[A]*B[A]for A in C(6))%729 for B in L]
		if q(i[A]%3==0 and j[A]%3==0 for A in C(3)):continue
		U+=1
		for N in C(3):
			V,W=i[N],j[N];H,J=V*V%729,W*W%729;A2=(K(H,4,729)+374*K(H,3,729)*J+615*H*H*J*J+650*H*K(J,3,729)+286*K(J,4,729))%729;A3=(68*H+J)%729;k,m=h(A2),h(A3)
			if V%3==0 or W%3==0:
				if k!=0 or m!=0:Q+=1
			elif k!=2 or m<1:Q+=1
	A4=R==0 and a and T==0 and Q==0 and E[Y]<=E[d]+1e-12 and E[e]<=E[l]+1e-12;return g(ok=A4,hom_errs=R,distinct_3_primes_ok=a,coeff_mod729_errs=T,law_errs=Q,tested=U,n_classes=E['n_classes'],ex_f_bits=G(E[d],5),ex_g_bits=G(E[l],5),trunc_f_bits=G(E[Y],5),trunc_g_bits=G(E[e],5))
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
	Gb=re.compile('^\\s+[a-z][a-z0-9.]*\\b');A={};z=I;AV=1
	for Em in AW.ko(Ad):
		D2=Em.strip()
		if D2.startswith(Cc):z=D2.split()[1];A.setdefault(z,0);AV=1;continue
		if D2.startswith(AJ):z=I;AV=1;continue
		A0=Em.split(AX,1)[0].rstrip()
		if z is I or not A0.strip()or A0.endswith(_A):continue
		if A0.strip().startswith('.rept'):AV=F(A0.strip().split()[1]);continue
		if A0.strip().startswith('.irp'):AV=D(A0.strip().split(',')[1:]);continue
		if A0.strip().startswith(A_):AV=1;continue
		if A0.strip().startswith('.'):continue
		if Gb.match(A0):A[z]+=AV
	return A
def verify_v32_all(M,kernels_path,seed=20261123):
	FQ='bf_errs';FP='kernels_v32.s';B6=seed;Ad=kernels_path;J=random.Random(B6);DQ=ET(M,seed=B6);DR=M._primes_upto(200)
	def Bn(arr):
		A=arr
		if D(A)==1:return A[0],I,I
		B=D(A)//2;C,E=Bn(A[:B]),Bn(A[B:]);return C[0]*E[0],C,E
	FR=Bn(DR);Bo=[]
	for h in C(64):
		B7=1
		for h in C(J.randint(3,9)):B7*=J.choice(DR)
		Bo.append(B7)
	def Bp(node,frags):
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
		return Bp(G,K)+Bp(P,L)
	FS=Bp(FR,A9(f(Bo)));DS={}
	for(A4,A5,Bq)in FS:DS.setdefault(A4,[]).append((A5,Bq))
	Br=0
	for(A4,B7)in f(Bo):
		DT=1
		for(A5,Bq)in DS[A4]:DT*=A5**Bq
		if DT!=B7:Br+=1
	X=M.R_BN254;DU=K(M.P_BN254,10,X);FT=(1<<317)//X;FU=DU*(1<<256)%X;FV=-K(X,-1,1<<64)&E
	def FW(a,b):
		A=0
		for B in C(4):D=a>>64*B&E;A+=D*b;F=A*FV&E;A=A+F*X>>64
		if A>=X:A-=X
		return A
	def DV(A):
		D=A<0;C=-A if D else A;F=(C>>256<<3|C>>192>>61)&E;G=F*FT>>64;B=C-G*X
		if B>=X:B-=X
		if B>=X:B-=X
		assert 0<=B<X;return X-B if D and B else B
	Bs=0
	for h in C(200):
		DW=J.randrange(-(1<<313),1<<313);DX=J.randrange(-(1<<313),1<<313);B8=J.randrange(-(1<<313),1<<313);FX=(DV(DW-B8)+FW(DV(DX+B8),FU))%X;FY=(DW-B8+DU*(DX+B8))%X
		if FX!=FY:Bs+=1
	DY=323;import stor_bound as R;H6=R.main();H7=R.SB(R.QA_MAX);H8=F(R.cnt_b_up(R.QB_MAX+R.DELTA))+1;Ae=R.K_STRIDES;Bt=R.F;FZ=R.dn(Bt(314159265,100000000)**3/6);Fa=R.dn(1/R.sqrt_up(R.det(R.G)));Fb=R.sqrt_dn(R.QB_MAX*R.G_SC*Bt(R.W_A,R.s)*Bt(56880,100)**2)-R.E6.h;Fc=F(FZ*Fb**6*Fa/2)-1;Fd=O(n(a,(1<<A)/Z(Fc))for A in Ae);AS={};Af=I;Fe=AI,Ax,Ay,Az;DZ={A+B for A in Fe for B in('_pre','','_tail')}
	for Da in AW.ko(Ad):
		Bu=Da.strip()
		if Bu.startswith(CX):Af=Bu.split()[1];AS[Af]=[];continue
		if Bu.startswith(AJ):Af=I;continue
		if Af in DZ:
			s=Da.split(AX,1)[0].strip()
			if s:AS[Af].append(s)
	def u(sn,ents,bp,wa,r24=0,r25=0,r26=0):
		m='lsl';l='#16';f='x';c='x1';Q='x24';O=ents;L=AS.get(sn+'_pre',[])+AS.get(sn,[])+AS.get(sn+'_tail',[]);J,K=[],0
		while K<D(L):
			if L[K].startswith(_f):
				n=F(L[K].split()[1]);K+=1;g=[]
				while K<D(L)and L[K]!=A_:g.append(L[K]);K+=1
				J.extend(g*n)
			elif L[K]!=A_:J.append(L[K])
			K+=1
		if sn==AI:
			d=D(O)>>3<<3;o=O[:d];Z=O[d:];B={f"x{A}":0 for A in C(32)};B.update(x10=bp,x19=wa&255,x22=0,x23=d*8,x24=0,x25=D(Z)*8);e={J[A][:-1]:A for A in C(D(J))if J[A].endswith(_A)};M=a=T;P={};H=R=0
			while H<D(J):
				N=J[H]
				if N.endswith(_A):H+=1;continue
				R+=1;A=[A for A in N.replace('[',_B).replace(']',_B).replace(U,_B).split()if A];G=A[0]
				if G=='ld64b':
					p=F(A[2][1:]);h=B[A[2]];S=F(A[1][1:])
					if h&63 or S&1 or S>22 or p in C(S,S+8):raise Aw('unaligned or overlapping ld64b')
					for i in C(8):B[f"x{S+i}"]=o[h//8+i]
				elif G==_V and A[1:5]==[B0,c,Q,l]:B[B0],B[c]=Z[B[Q]//8],Z[B[Q]//8+1];B[Q]+=16
				elif G==_O and A[1:4]==[B0,Q,'#8']:B[B0]=Z[B[Q]//8];B[Q]+=8
				elif G==_P and D(A)==3:V,W=B[A[1]],B[A[2]];M=V>=W;a=V==W
				elif G==_W:B[A[1]]=B[A[2]]>>F(A[3][1:])
				elif G=='and':B[A[1]]=B[A[2]]&F(A[3][1:])
				elif G=='adr':B[A[1]]=e[A[2]]*4
				elif G=='br':H=B[A[1]]//4;continue
				elif G==_E:X=B[A[3]]<<F(A[5][1:])if D(A)==6 and A[4]==m else B[A[3]];B[A[1]]=B[A[2]]-X&E
				elif G==_Q:X=F(A[3][1:])if A[3].startswith('#')else B[A[3]];B[A[1]]=B[A[2]]+X&E
				elif G==_X:Y=B[A[2]];P[Y]=P.get(Y,0)+(B[f+A[1][1:]]&255)&255
				elif G==_Y:
					if not B[A[1]]>>F(A[2][1:])&1:H=e[A[3][:-1]if A[3].endswith('f')else A[3]];continue
				elif G in(BT,_R):
					if not M if G==BT else M:H=e[A[1][:-1]if A[1].endswith('f')else A[1]];continue
				elif G==_F:break
				else:raise Aw(N)
				H+=1
			return P,R
		B={f"x{A}":0 for A in C(32)};B.update(x10=bp,x19=wa&255,x22=0,x23=D(O)*8,x24=r24,x25=r25,x26=r26);M=a=T;P={};H=R=0;I=lambda s:B[f+s[1:]]&(4294967295 if s[0]=='w'else E)
		def b(s,v):B[f+s[1:]]=v&(4294967295 if s[0]=='w'else E)
		def j(tg):return next(A for A in(C(H+1,D(J))if tg.endswith('f')else C(D(J)))if J[A]==(tg[:-1]if tg.endswith('f')else tg)+_A)
		while H<D(J):
			N=J[H]
			if N.endswith(_A):H+=1;continue
			R+=1;A=[A for A in N.replace('[',_B).replace(']',_B).replace(U,_B).split()if A];G=A[0]
			if G==_V and A[1:5]==[B0,c,AK,l]:k=B[AK]//8;B[B0],B[c]=O[k],O[k+1];B[AK]+=16
			elif G==_O and A[1:4]==[B0,AK,'#8']:B[B0]=O[B[AK]//8];B[AK]+=8
			elif G==_P and D(A)==3:V,W=I(A[1]),I(A[2]);M=V>=W;a=V==W
			elif G==_W and D(A)==4:
				q=F(A[3][1:])if A[3].startswith('#')else I(A[3])&63
				if A[3]=='#48':raise Aw(N)
				b(A[1],I(A[2])>>q)
			elif G=='bic'and D(A)==4:b(A[1],I(A[2])&~F(A[3][1:]))
			elif G==_E:b(A[1],I(A[2])-I(A[3]))
			elif G==_Q:X=I(A[3])<<F(A[5][1:])if D(A)==6 and A[4]==m else I(A[3]);b(A[1],I(A[2])+X)
			elif G==_X:Y=I(A[2]);P[Y]=P.get(Y,0)+(I(A[1])&255)&255
			elif G==_Y:
				if I(A[1])>>F(A[2][1:])&1==0:H=j(A[3]);continue
			elif G in(BT,'b.hi',_R):
				if not M if G==BT else M if G==_R else M and not a:H=j(A[1]);continue
			elif G==_F:break
			else:raise Aw(N)
			H+=1
		return P,R
	Ff=A8('#48'not in'\n'.join(AS.get(A,[]))for A in DZ);o=0 if Ff and Ae==(49,52)and M.C_LIST_B1>=6.78 else 1;Bv=0
	for d in Ae:
		e=1<<d
		for v in(4,8):
			for Bw in(1,-1):
				w=(1<<63)+(1<<60)if d==52 and v==8 and Bw==-1 else J.randrange(1<<40,(1<<63)-v*e-16);AG=[]
				for h in C(16):Db=J.randrange(v);Y=J.randrange(1,e);l=Db if Bw>0 else v-1-Db;AG.append((l,Y,l<<d|Y))
				Dc=v==8 and Bw==1
				if Dc:AG[0],AG[1],AG[2],AG[3]=(1,1,1<<d|1),(0,e-1,e-1),(1,0,e),(7,e-1,7<<d|e-1)
				Ag,Ah=(0,1)if Dc else(J.randrange(v),J.randrange(v));A6=J.randrange(v);Ai=J.randrange(A6,v);B9=[A[2]for A in AG];(i,H9),(Fg,HA),(Fh,HB),(Fi,HC)=u(AI,B9,w,13),u(Ax,B9,w,13,r25=(Ag+1<<d)-1),u(Ay,B9,w,13,r25=Ah<<d),u(Az,B9,w,13,r24=d,r25=A6,r26=Ai-A6);Bx,By,Bz,B_={},{},{},{}
				for(l,Y,Dd)in AG:
					Bv+=1;k=w+l*e+Y
					if Dd>=1<<55 or w+Dd!=k or k>=1<<64:o+=1
					Bx[k]=Bx.get(k,0)+13&255
					if l<=Ag:By[k]=By.get(k,0)+13&255
					if l>=Ah:Bz[k]=Bz.get(k,0)+13&255
					if A6<=l<=Ai:B_[k]=B_.get(k,0)+13&255
				if i!=Bx or Fg!=By or Fh!=Bz or Fi!=B_:o+=1
	for d in Ae:
		e=1<<d;w=1<<50;Ag,Ah,A6,Ai=3,2,1,5
		for AM in(0,1,7,8,15,16,17,19,31,33,64,71):
			De=[(J.randrange(8),J.randrange(1,e))for A in C(AM)];Fj=[A<<d|B for(A,B)in De]
			for(BA,BB,C0,C1,Fk)in((AI,{},lambda j:b,146./64.,16.5),(Ax,g(r25=(Ag+1<<d)-1),lambda j:j<=Ag,74./16.,11.55),(Ay,g(r25=Ah<<d),lambda j:j>=Ah,74./16.,11.55),(Az,g(r24=d,r25=A6,r26=Ai-A6),lambda j:A6<=j<=Ai,106./16.,11.55)):
				Fl,Fm=u(BA,Fj,w,13,**BB);C2={}
				for(l,Y)in De:
					if C0(l):k=w+l*e+Y;C2[k]=C2.get(k,0)+13&255
				if Fl!=C2 or Fm>C1*AM+Fk:o+=1
	Aj=[];Ak={};C3=T;Al=I
	for s in AW.ko(Ad):
		N=s.strip()
		if N in('//@seg x16_bfi_copy_page','//@seg x16_bfi_copy'):C3=b;continue
		if N==AJ:C3=T;continue
		if not C3 or not N or N.startswith(AX):continue
		if N.startswith('.rept'):Fn=F(N.split()[1]);Al=[];continue
		if N.startswith(A_):
			for h in C(Fn):Aj.extend(Al)
			Al=I;continue
		if N.endswith(_A):Ak[N[:-1]]=D(Aj);continue
		if Al is not I:Al.append(N)
		else:Aj.append(N)
	def BC(B6,s0,r,DE=64):
		G={};A={11:r,15:s0,25:DE,8:16384};E=I=0;J=T
		while E<D(Aj):
			B=Aj[E];I+=1;E+=1
			if B.startswith('cbz x11,'):
				if A[11]==0:E=Ak[B.split(U)[1].strip()]
			elif B=='lsr x12, x11, #3':A[12]=A[11]>>3
			elif B=='add x16, x15, x12, lsl #6':A[16]=A[15]+(A[12]<<6)
			elif B=='and x13, x12, #15':A[13]=A[12]&15
			elif B=='adr x14, copy_end':A[14]=Ak['copy_end']*4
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
				if J:E=Ak[B.split()[1]]
			elif B.startswith('tbz x11, #'):
				K=F(B.split('#')[1].split(',')[0])
				if not A[11]>>K&1:E=Ak[B.split(U)[2].strip()]
			elif B=='ldp x0, x1, [x15], #16':A[0]=B6[A[15]];A[1]=B6[A[15]+8];A[15]+=16
			elif B=='stp x0, x1, [x8, #-16]!':A[8]-=16;G[A[8]]=A[0];G[A[8]+8]=A[1]
			elif B=='ldr x0, [x15], #8':A[0]=B6[A[15]];A[15]+=8
			elif B=='str x0, [x8, #-8]!':A[8]-=8;G[A[8]]=A[0]
			elif B==_F:break
			else:raise Aw(B)
		return G,A,I
	for t in(0,1,2,3,7,8,15,16,63,64,65,127,128,129,255,256,1968):
		A7=1<<40;AA={A7+8*A:3405643776+A for A in C(t)};Fo,BD,Df=BC(AA,A7,t);Dg=t>>3<<3
		if sorted(Fo.values())!=sorted(AA.values())or BD[25]>BD[8]or BD[25]!=64+8*Dg or BD[8]!=16384-8*(t-Dg)or Df>t*(34./64.)+18.5+1e-09:o+=1
		if t==1968 and(Df+59.)/1968.>.585:o+=1
	A7=1<<40;Dh=2005;AA={A7+8*A:3405643776+A for A in C(Dh)};Fp,BE,h=BC(AA,A7,1968)
	if BE[15]&63 or BE[15]!=A7+15744 or BE[8]!=16384:o+=1
	Fq,BF,h=BC(AA,BE[15],Dh-1968)
	if sorted(list(Fp.values())+list(Fq.values()))!=sorted(AA.values())or BF[25]>BF[8]or BF[25]!=320 or BF[8]!=16344:o+=1
	for AM in(0,1,7,8,15,19,37,71):
		Am=41;e=1<<Am;C4=1<<50;Di,Dj,C5,Dk=3,2,1,5;Dl=[(J.randrange(8),J.randrange(1,e))for A in C(AM)];Fr=[A<<Am|B for(A,B)in Dl];AA={A7+8*A:Fr[A]for A in C(AM)};Dm,Dn,h=BC(AA,A7,AM);Fs=[Dm[A]for A in C(64,Dn[25],8)];Ft=[Dm[A]for A in C(Dn[8],16384,8)]
		for(BA,BB,C0,C1)in((Ax,g(r25=(Di+1<<Am)-1),lambda j:j<=Di,74./16.),(Ay,g(r25=Dj<<Am),lambda j:j>=Dj,74./16.),(Az,g(r24=Am,r25=C5,r26=Dk-C5),lambda j:C5<=j<=Dk,106./16.)):
			Fu,Fv=u(BA,Fs,C4,13,**BB);Fw,Fx=u(BA,Ft,C4,13,**BB);C6=g(Fu)
			for(Do,Fy)in Fw.items():C6[Do]=C6.get(Do,0)+Fy&255
			C7={}
			for(Dp,Fz)in Dl:
				if C0(Dp):Dq=C4+Dp*e+Fz;C7[Dq]=C7.get(Dq,0)+13&255
			if C6!=C7 or Fv+Fx>C1*AM+23.1:o+=1
	Dr=[(J.randrange(8),J.randrange(1,1<<41))for A in C(33)];Ds=[A<<41|B for(A,B)in Dr];F_,G0=u(AI,Ds[:19],1<<50,13);G1,G2=u(AI,Ds[19:],1<<50,13);C8=g(F_)
	for(An,G3)in G1.items():C8[An]=C8.get(An,0)+G3&255
	C9={}
	for(l,Y)in Dr:An=(1<<50)+(l<<41)+Y;C9[An]=C9.get(An,0)+13&255
	if C8!=C9 or G0+G2>33*(146./64.)+33.:o+=1
	CA=0;BG=[10,250,(1<<32)+500,(1<<32)+900,(1<<33)+1200,(1<<33)+1205,(1<<33)+1299,(1<<33)+1400,(1<<33)+1555];BH=[];CB=BG[0];BI=[0];CC=BG[0]
	for Y in BG[1:]:
		L=Y-CC
		if L>=1<<32:BH.append((CB,BI));CB=Y;BI=[0];CC=Y
		else:BI.append(L);CC=Y
	BH.append((CB,BI));CD=1<<50;CE=17;Ao={};CF={}
	for Y in BG:CF[CD+Y]=CF.get(CD+Y,0)+CE&255
	for(G4,Ap)in BH:
		AB=CD+G4
		for BJ in C(0,D(Ap),2):
			Dt=Ap[BJ]|(Ap[BJ+1]<<32 if BJ+1<D(Ap)else 0);AB=AB+(Dt&4294967295)&E;Ao[AB]=Ao.get(AB,0)+CE&255
			if BJ+1<D(Ap):AB=AB+(Dt>>32)&E;Ao[AB]=Ao.get(AB,0)+CE&255
	if Ao!=CF or D(BH)!=3:CA+=1
	Du=M.load_data()[_g];Dv=Du['GA'][0][0]/3.;G5=n(abs(Z(M.U_BN254+1)*complex(A,B)+2.)for(A,B)in Du['EMB_W']);Dw=572.**2*M.QA_MAX/Dv;G6=782.76**2*M.QB_MAX/Dv;G7=a/(Dw*Dw);Dx=G6/(G5*G7);Dy=H(6.*log2(a+Dx),-6.*log2(a-Dx));x=M.OP['slack'];Dz=478.;CG=F(floor(j*(Dz-x)+.5));D_=128-CG;G8=H(F(floor(j*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));E0=F(ceil(128.+j*x+.5+(G8-j)*Dz+.02));m=get_ret2d_u8(M,pmin=M.OP[_K],B=M.OP[_L],odd=2);E1=abs(m[_S]-m[CY])/H(m[CY],1e-30);E2=abs(m[_T]-m[CZ])/H(m[CZ],1e-30);E3,G9=m[Ca](468,x);GA=m[Cb](468,x);GB=m['ret_1d_sf'].survivor_upper(468.,x,ex=P);BK,BL=m[_U],m['dstep'];BM=0
	for E4 in[24.51]+[24.+A*.01 for A in C(3701)]:
		CH=F(floor(j*E4+.5));CI=G(E4/BK);E5=CI*BK-CH/j
		if CI*BK-ceil(E5/BL)*BL>CH/j+1e-12:BM+=1
		if CI*BK-floor(E5/BL)*BL<CH/j-1e-12:BM+=1
	E6=M.rho(33.5);E7=M.rho(4e1);E8=1e-60<E6<1e-55 and 1e-75<E7<1e-70 and D(M.rho_tab_1024())>=41984;E9=get_ret2d_u8(M,pmin=14,B=3e1,odd=2,max_bits=60);GC=M._primes_upto(600);EA=M._isp;GD=M._brent;_fc={}
	def EB(n_v):
		if n_v in _fc:return _fc[n_v]
		A=n_v;B={}
		for C in GC:
			if C*C>A:break
			if A%C==0:
				F=0
				while A%C==0:A//=C;F+=1
				B[C]=F
		if A==1:_fc[n_v]=B;return B
		if EA(A):B[A]=1;_fc[n_v]=B;return B
		E=[A]
		while E:
			D=E.pop()
			if D==1:continue
			if EA(D):B[D]=B.get(D,0)+1
			else:G=GD(D);E.append(G);E.append(D//G)
		_fc[n_v]=B;return B
	CJ=600;AT=22.;BN=EC=ED=0;GE=F(2.**49.5);GF=1<<50;GG=random.Random(B6^23100)
	for h in C(CJ):
		while b:
			CK=GG.randrange(GE,GF)
			if CK%6 in(1,5):break
		EE=EB(CK);GH=O(F(floor(j*log2(A)+.5))for A in EE if 1<<14<=A<1<<30);GI=F(floor(j*(log2(CK)-AT)+.5));EF=GH>=GI
		if EF:ED+=1
		if A8(A<1<<30 for A in EE):
			BN+=1
			if EF:EC+=1
	BO=EC/H(1,BN);HD=sqrt(BO*(a-BO)/H(1,BN));BP=ED/Z(CJ);HE=sqrt(BP*(a-BP)/Z(CJ));EG=E9[Cb](50,AT);EH,h=E9[Ca](49,AT);EI=BN>=200 and BO>=EG and BP<=EH;p=get_ret2d_exact_w(M,pmin=M.OP[_K],B=M.OP[_L],odd=2,scale=j,bstep=.5);EJ=get_ret2d_exact_w(M,pmin=M.OP[_K],B=M.OP[_L],odd=2,scale=j,bstep=1.);EK=abs(p[_S]-p[CY])/H(p[CY],1e-30);EL=abs(p[_T]-p[CZ])/H(p[CZ],1e-30);CL,GJ=p[_M](468.25,x,P);CM=p[_N](468.25,x,P);CN,h=EJ[_M](468.25,x,P);EM=EJ[_N](468.25,x,P);CO=0
	for GK in C(4501):
		EN=19.+GK*.01;EO=F(floor(j*EN+.5))
		if not(6<=EO<=21 and abs(EO-j*EN)<=.5+1e-12):CO+=1
	EP=get_ret2d_exact_w(M,pmin=14,B=3e1,odd=2,scale=j,bstep=.5,max_bits=60);GL=random.Random(B6^23100);CP=0;CQ=CR=CS=CT=P
	for GM in C(8):
		BQ=46.+.5*GM;GN=BQ+.5;GO,GP=F(2.**BQ),F(2.**GN);EQ=EP[_N](BQ+.25,AT,P);ER,h=EP[_M](BQ+.25,AT,P);CU=150;CV=ES=EW=0
		for h in C(CU):
			while b:
				CW=GL.randrange(GO,GP)
				if CW%6 in(1,5):break
			EX=EB(CW);GQ=O(F(floor(j*log2(A)+.5))for A in EX if 1<<14<=A<1<<30);GR=F(floor(j*(log2(CW)-AT)+.5));EY=GQ>=GR
			if EY:EW+=1
			if A8(A<1<<30 for A in EX):
				CV+=1
				if EY:ES+=1
		BR=ES/H(1,CV);GS=sqrt(BR*(a-BR)/H(1,CV));BS=EW/Z(CU);GT=sqrt(BS*(a-BS)/Z(CU));CQ+=BR;CR+=EQ;CS+=BS;CT+=ER
		if BR+2.5*GS>=EQ and BS-2.5*GT<=ER:CP+=1
	EZ=abs(CM-EM)<.002 and abs(CL-CN)/H(CN,1e-30)<.02;Ea=EK<.0005 and EL<.0005 and CO==0 and .9<CM<a and GJ<=CL and EZ and CP==8 and CQ/8.>=CR/8. and CS/8.<=CT/8.;Bb=0;Cx=0;Eb=[(A*7+13)%729<<3|A*3+5&7 for A in C(729)for B in C(8)]
	for Bc in C(729):
		GU=Eb[Bc<<3]
		for GV in C(8):
			if Eb[Bc<<3|GV]!=GU:Cx+=1
	Ec={}
	for Aq in C(8):
		for Bd in(-4194304,-4194303,-2100000,-1000001,-3,-2,-1,0,1,2,3,1234567,2100000,4194303):
			GW=Bd&4294967295;Bc=(Aq*89+abs(Bd))%729;GX=Bc<<3|Aq;Cy=GW&~(7<<23)|(GX&7)<<23;GY=Cy-(1<<32)if Cy&1<<31 else Cy;A4=(1<<26)+GY;GZ=(Aq|Aq<<3)>>Bd%3&7
			if not 0<=A4<1<<27:Bb+=1;continue
			Cz=A4-(1<<26);C_=Cz>>23&7;Ed=Cz&8388607;Ee=Ed-(1<<23)if Cz<0 else Ed;Ef=(C_|C_<<3)>>Ee%3&7
			if C_!=Aq or Ee!=Bd or Ef!=GZ or A4 in Ec:Bb+=1
			Ec[A4]=Ef
	Eg=E1<.001 and E2<.001 and E3>=GB and .9<GA<a and G9<=E3 and BM==0 and EI and E8;Eh=Dy<=.02 and CG<=128 and D_>=0 and E0<=255 and Eg and Bb==0 and Cx==0;D0=0;t=128;Ga=[128-J.randint(90,127)for A in C(t)];Ar=[Ga[:]for A in C(8)];Ei=set()
	for y in C(8):
		for AU in C(t):
			if J.random()<.03:Ar[y][AU]=Ar[y][AU]+J.randint(100,130)&255
			if Ar[y][AU]&128:Ei.add((y,AU))
	Ej=set()
	for D1 in C(0,t,8):
		Ek=0
		for y in C(8):
			El=0
			for As in C(8):El|=Ar[y][D1+As]<<8*As
			Ek|=El
		if Ek&0x8080808080808080:
			for y in C(8):
				for As in C(8):
					if Ar[y][D1+As]&128:Ej.add((y,D1+As))
	if Ej!=Ei:D0+=1
	A=_count_segs(Ad)
	At=66./128.+109.5/1968.;En=A.get(_G)==19 and A.get(_Z)==16 and A.get(_H)==139 and A.get(_a)==8 and A.get('x16_bfi_copy_page')==7 and A.get(_I)==78 and 66./128.+74./1968.<=.585 and M.C_SB_ENTER_X4>=64. and A.get(AI)==290 and A.get(Ax)==74 and A.get(Ay)==74 and A.get(Az)==106 and 29e1/128.+At<=M.C_B2_INT_X4 and 74./16.+At<=M.C_B2_BND1_HIT and 42./16.+At<=M.C_B2_BND1_MISS and 106./16.+At<=M.C_B2_BND_HIT and 74./16.+At<=M.C_B2_BND_MISS and A.get(_J)==131 and A.get(_C)==645 and 773./4096.<=M.C_SCAN_G8 and .375<=M.C_SCAN_ZERO;Gc=M.pbits(0,62.9375,a);D3=ceil(Gc/64.);D4=8*D3
	def Gd(m_v):A=H(2,ceil(log2(m_v)));B=1<<A;C=3*(1<<A-2)if A>=3 else B;return C if A>=3 and C>=m_v else B
	def D5(m_v,m_base=1<<55):
		B=m_base;A=m_v
		if A<=B:return 2*(8*Gd(A))+2*(8*A)
		C=(A+1)//2;return H(D5(C,B),16*(C+2)+D5(C+2,B))
	Au=0
	for Eo in C(61):
		Ge=O(ceil(D3/(1<<A))for A in C(1,Eo+1));Ep=H(1,ceil(D3/(1<<Eo)));Eq=8*Ge+8*(2*Ep)+D5(Ep)
		if Eq>Au:Au=Eq
	A1,A2,AC=M.NTT3_PRIMES;Er=(1<<55)//2*(E*E)<A1*A2*AC;Gf=K(A1,-1,A2);Gg=K(A1*A2%AC,-1,AC);Es={}
	for D6 in M.NTT3_PRIMES:
		D7=3
		while K(D7,(D6-1)//2,D6)==1:D7+=1
		Es[D6]=D7
	def A3(A_v,N_v,p_v,inv_f=T):
		O=inv_f;E=N_v;A=p_v;L=K(Es[A],(A-1)//E,A)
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
	Av=[0];Be=[0]
	def B1(nb):
		Av[0]+=nb
		if Av[0]>Be[0]:Be[0]=Av[0]
	def D8(nb):Av[0]-=nb
	def Gh(A_v,B_v,m_o):
		I=B_v;J=A_v;B=m_o;A=1<<H(2,ceil(log2(H(1,B))));B1(16*A);D=A3(J,A,A1);F=A3(I,A,A1);P=A3([D[A]*F[A]%A1 for A in C(A)],A,A1,b)[:B];B1(8*B);D=A3(J,A,A2);F=A3(I,A,A2);Q=A3([D[A]*F[A]%A2 for A in C(A)],A,A2,b)[:B];B1(8*B);D=A3(J,A,AC);F=A3(I,A,AC);R=A3([D[A]*F[A]%AC for A in C(A)],A,AC,b)[:B];K=[0]*B;L=0
		for G in C(B):M=P[G];S=(Q[G]-M)*Gf%A2;N=M+A1*S;T=(R[G]-N)*Gg%AC;O=N+A1*A2*T+L;K[G]=O&E;L=O>>64
		D8(16*B+16*A);return K
	def Bf(A_v,B_v,m_o,m_base=8):
		V=B_v;W=A_v;O=m_base;I=m_o
		if I<=O:return Gh(W,V,I)
		e=(I+1)//2;B=(e+1)//2;P,Q=W[:B],W[B:];R,S=V[:B],V[B:];Z=Bf(P,R,2*B,O);a=Bf(Q,S,H(1,I-2*B),O);K=H(D(P),D(Q))+1;L=H(D(R),D(S))+1;M=K+L;B1(8*(K+L+M));b=[0]*K;F=0
		for A in C(K):G=(P[A]if A<D(P)else 0)+(Q[A]if A<D(Q)else 0)+F;b[A]=G&E;F=G>>64
		c=[0]*L;F=0
		for A in C(L):G=(R[A]if A<D(R)else 0)+(S[A]if A<D(S)else 0)+F;c[A]=G&E;F=G>>64
		T=Bf(b,c,M,O)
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
		D8(8*(K+L+M));return J
	Et=[J.randrange(1<<64)for A in C(32)];Eu=[J.randrange(1<<64)for A in C(32)];B1(1024);Gi=Bf(Et,Eu,64,m_base=8);D8(1024)
	def D9(L_v):
		A=0
		for B in C(D(L_v)-1,-1,-1):A=A<<64|L_v[B]
		return A
	Gj=D9(Gi)==D9(Et)*D9(Eu)and Av[0]==0 and Be[0]<4096;DA=M._primes_upto(8200)[:1024];assert D(DA)==1024;AD=A9(DA);DB=O(A.bit_length()for A in AD)
	while D(AD)>1:AD=[AD[A]*AD[A+1]for A in C(0,D(AD),2)];DB+=O(A.bit_length()for A in AD)
	Ev=AD[0];Bg=Ev.bit_length();AZ=0;B2=0
	def DC(arr):
		A=arr;nonlocal AZ,B2
		if D(A)==1:return A[0]
		B=D(A)//2;C=DC(A[:B]);E=C.bit_length();AZ+=E
		if AZ>B2:B2=AZ
		F=DC(A[B:]);AZ-=E;return C*F
	Gk=DC(DA);Gl=Au/D4;Ew=Gk==Ev and AZ==0 and B2<1.02*Bg and Er and Gj and Au<5.*D4 and 8*D4<1<<64 and DB>9.*Bg
	def Aa(x):return x&E
	def Gm(a,b):A=(a&E)*(b&E);return A&E,A>>64&E
	def AN(x,n):x&=(1<<64*n)-1;return[x>>64*A&E for A in C(n)]
	def Bh(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]&E
		return A
	def Gn(A):
		B=0
		while B<8 and A[B]==0:B+=1
		G=A[B];F=(G&-G).bit_length()-1;H=[0]*8
		for D in C(8):
			if D+B<8:I=A[D+B]>>F;J=A[D+B+1]<<64-F&E if F>0 and D+B+1<8 else 0;H[D]=I|J
		return H
	Ex=[];Ey=T
	for s in AW.ko(Path(__file__).with_name(FP)).read().splitlines():
		N=s.split('//',1)[0].strip()
		if s.strip()=='//@seg inv64_odd':Ey=b;continue
		if Ey:
			if s.strip()==_c:break
			if N and not N.endswith(_A):Ex.append(N)
	def DD(a):
		A=[a&E,0,0,0]
		for C in Ex:
			if C==_F:break
			D,G=C.split(I,1);B=[A.strip()for A in G.split(',')]
			if D=='mov':A[F(B[0][1:])]=F(B[1][1:])
			elif D=='mul':A[F(B[0][1:])]=Aa(A[F(B[1][1:])]*A[F(B[2][1:])])
			elif D==_E:A[F(B[0][1:])]=Aa(A[F(B[1][1:])]-A[F(B[2][1:])])
			else:raise RuntimeError(C)
		assert Aa(a*A[1])==1;return A[1]
	Ez=A.get(Cd,0)+8*(A.get(Ce,0)+8*A.get(Cf,0)+A.get(Cg,0)+7*A.get(Ch,0)+A.get(Ci,0))+A.get(Cj,0)+8*A.get(Ck,0)+A.get(Cl,0)+8*A.get(BU,0)+20;DE=[];Bi={};E_=T
	for s in AW.ko(Path(__file__).with_name(FP)).read().splitlines():
		N=s.strip()
		if N=='//@seg cios8_setup':E_=b;continue
		if E_:
			if N.startswith(CX)or N.startswith(AJ)or not N or N.startswith(AX):
				if N==AJ and Bi.get(BU)is not I:break
				continue
			if N.endswith(_A):Bi[N[:-1]]=D(DE)
			else:S,W=N.split(I,1);DE.append((S,W))
	def B(k):return 32 if k=='xzr'else F(k[1:])
	V=[]
	for(S,W)in DE:
		if S=='stp':Q,c,DF=W.split(U,2);i=[A.strip()for A in DF.strip()[1:-1].split(U)];V.append((0,B(Q.strip()),B(c.strip()),B(i[0]),F(i[1][1:])//8 if D(i)>1 else 0))
		elif S in(_O,_b):
			L,DF=W.split(U,1);i=[A.strip()for A in DF.strip()[1:-1].split(U)];DG=S==_b
			if D(i)==1:V.append((1 if DG else 2,B(L.strip()),B(i[0]),0,0))
			elif i[1].startswith('#'):V.append((1 if DG else 2,B(L.strip()),B(i[0]),F(i[1][1:])//8,0))
			else:V.append((3 if DG else 4,B(L.strip()),B(i[0]),B(i[1]),0))
		elif S=='mov':L,AO=[A.strip()for A in W.split(U)];V.append((5,B(L),F(AO[1:]),0,0))
		elif S=='mul':L,Q,c=[A.strip()for A in W.split(U)];V.append((6,B(L),B(Q),B(c),0))
		elif S=='umulh':L,Q,c=[A.strip()for A in W.split(U)];V.append((7,B(L),B(Q),B(c),0))
		elif S=='adds':L,Q,c=[A.strip()for A in W.split(U)];V.append((8,B(L),B(Q),B(c),0))
		elif S=='adc':L,Q,c=[A.strip()for A in W.split(U)];V.append((9,B(L),B(Q),B(c),0))
		elif S==_Q:L,Q,AO=[A.strip()for A in W.split(U)];V.append((10,B(L),B(Q),F(AO[1:]),0))
		elif S==_E:L,Q,AO=[A.strip()for A in W.split(U)];V.append((11,B(L),B(Q),F(AO[1:]),0))
		elif S=='subs':L,Q,c=[A.strip()for A in W.split(U)];V.append((12,B(L),B(Q),B(c),0))
		elif S=='sbcs':L,Q,c=[A.strip()for A in W.split(U)];V.append((13,B(L),B(Q),B(c),0))
		elif S==_P:Q,AO=[A.strip()for A in W.split(U)];V.append((14,B(Q),F(AO[1:]),0,0))
		elif S==BT:V.append((15,Bi[W.strip()],0,0,0))
		elif S=='cbnz':Q,Go=[A.strip()for A in W.split(U)];V.append((16,B(Q),Bi[Go],0,0))
		elif S=='csel':L,Q,c,AU=[A.strip()for A in W.split(U)];assert AU=='hs';V.append((17,B(L),B(Q),B(c),0))
		else:raise Aw(S)
	def F0(A,B,N,n0inv):
		L={0:A9(A),1:A9(B),2:A9(N),4:[0]*10,17:[0]*8};C=[0]*33;C[0]=0;C[1]=1;C[2]=2;C[3]=n0inv&E;C[4]=4;C[7]=3735928559;C[8]=99;C[17]=17;K=0;M=0;Q=0;U=D(V)
		while M<U:
			G,F,H,I,R=V[M];M+=1;Q+=1
			if G==0:J=L[I];J[R]=C[F];J[R+1]=C[H]
			elif G==1:J=L[H];assert 0<=I<D(J);J[I]=C[F]
			elif G==2:J=L[H];assert 0<=I<D(J);C[F]=J[I]if F<32 else 0
			elif G==3:J=L[H];O=C[I];assert 0<=O<D(J);J[O]=C[F]
			elif G==4:J=L[H];O=C[I];assert 0<=O<D(J);C[F]=J[O]if F<32 else 0
			elif G==5:C[F]=H
			elif G==6:C[F]=C[H]*C[I]&E
			elif G==7:C[F]=C[H]*C[I]>>64&E
			elif G==8:P=C[H]+C[I];K=1 if P>E else 0;C[F]=P&E if F<32 else 0
			elif G==9:C[F]=C[H]+C[I]+K&E if F<32 else 0
			elif G==10:C[F]=C[H]+I&E
			elif G==11:C[F]=C[H]-I&E
			elif G==12:S,T=C[H],C[I];K=1 if S>=T else 0;C[F]=S-T&E if F<32 else 0
			elif G==13:P=C[H]+(C[I]^E)+K;K=1 if P>E else 0;C[F]=P&E if F<32 else 0
			elif G==14:K=1 if C[F]>=H else 0
			elif G==15:
				if K==0:M=F
			elif G==16:
				if C[F]!=0:M=H
			elif G==17:C[F]=C[H]if K else C[I]
		assert Q<=Ez;return L[17]
	def Bj(A,B):
		F=[0]*8;D=0
		for E in C(8):
			G=A[E]-B[E]-D
			if G<0:F[E]=G+(1<<64);D=1
			else:F[E]=G;D=0
		return F,D
	def Ab(X):return[X[A]>>1|(X[A+1]&1)<<63 for A in C(7)]+[X[7]>>1]
	def F1(U_in,V_in):
		A=U_in[:];B=V_in[:]
		if not q(A!=0 for A in B):return A,0
		C=0;E=0
		while b:
			C+=1
			if C>1024:return I,C
			if E==0:
				if B[0]&1==0:
					B=Ab(B)
					if not q(A!=0 for A in B):return I,C
				else:
					D,F=Bj(B,A)
					if not F:
						B=Ab(D)
						if not q(A!=0 for A in B):return A,C
					else:
						D,G=Bj(A,B)
						if G:return I,C
						A=Ab(D)
						if not q(A!=0 for A in A):return I,C
						E=1
			elif A[0]&1==0:
				A=Ab(A)
				if not q(A!=0 for A in A):return I,C
			else:
				D,F=Bj(A,B)
				if not F:
					A=Ab(D)
					if not q(A!=0 for A in A):return B,C
				else:
					D,G=Bj(B,A)
					if G:return I,C
					B=Ab(D)
					if not q(A!=0 for A in B):return I,C
					E=0
	def Gp(N_odd_L,g_L):
		L=DD(g_L[0]);B=N_odd_L[:];I=[0]*8
		for A in C(8):
			J=Aa(B[A]*L);I[A]=J;K=0;F=0
			for D in C(8-A):
				M,N=Gm(J,g_L[D]);G=M+K;K=N+(G>>64);G&=E;H=B[A+D]-G-F
				if H<0:B[A+D]=H+(1<<64);F=1
				else:B[A+D]=H;F=0
			if B[A]!=0:return
		return I
	AP=0;Ac=0;F2=M._primes_upto(64);F3=1
	for A5 in F2:F3*=A5
	B3,AQ=1,1
	while B3+AQ<1<<512:B3,AQ=AQ,B3+AQ
	AE,Gq=(AQ,B3)if AQ&1 else(B3,AQ);Gr=[1<<480,1<<511,3**302,2**199*3**120*5**40*1000000007,(1<<479)-1,(1<<512)-2,AE,AE*2 if AE*2<1<<512 else AE-1]+[J.randrange(1<<470,1<<512)for A in C(56)]
	for F4 in Gr:
		B4=Gn(AN(F4,8));DH=Bh(B4)
		if DH&1!=1:AP+=1;continue
		Gs=F3%DH
		if DH==1:F5=1
		else:
			Gt=Aa(-DD(B4[0]));Bk=AN(Gs,8)
			for h in C(9):Bk=F0(Bk,Bk,B4,Gt)
			F6,DI=F1(B4,Bk)
			if DI>Ac:Ac=DI
			if F6 is I or DI>1024:AP+=1;continue
			F7=Gp(B4,F6)
			if F7 is I:AP+=1;continue
			F5=Bh(F7)
		z=F4
		for A5 in F2:
			while z%A5==0:z//=A5
		if F5!=z:AP+=1
	for(F8,F9)in((AE,0),(AE,AE),(AE,Gq),((1<<512)-1,(1<<512)-3),((1<<511)+1,1),(((1<<255)-19)*((1<<255)-31),((1<<255)-19)*((1<<255)-101))):
		FA,DJ=F1(AN(F8,8),AN(F9,8))
		if DJ>Ac:Ac=DJ
		if FA is I or DJ>1024 or Bh(FA)!=AH.gcd(F8,F9):AP+=1
	Gu=Cm,Cn,Co,BV,Cd,Ce,Cf,Cg,Ch,Ci,Cj,Ck,Cl,BU,Cp,AY,BW,BX,BY,Cq,Cr,Cs,Ct,BZ,Ba,Cu,Cv;Gv=A8(A.get(B,0)>0 for B in Gu)and(A.get(AY)==A.get(Cq)==1 and A.get(BW)==A.get(Cr)==26 and A.get(BX)==A.get(Cs)==17 and A.get(BY)==A.get(Ct)==9 and A.get(BZ)==A.get(Ba)==4);Gw=8*A.get(Cm,0)+A.get(Cn,0)+8*A.get(Co,0)+10;Gx=A.get(BV,0)+2+9*Ez
	for(DK,FB,FC)in(((1<<512)-1,(1<<512)-2,(1<<512)-2),((1<<512)-3,(1<<512)-4,(1<<512)-4),((1<<511)+1,1<<511,1<<511)):
		FD=AN(DK,8);Gy=Aa(-DD(FD[0]));Gz=Bh(F0(AN(FB,8),AN(FC,8),FD,Gy))
		if Gz!=FB*FC*K(1<<512,-1,DK)%DK:AP+=1
	FE=H(A.get(AY,0)+A.get(BW,0),A.get(AY,0)+9+A.get(BX,0),A.get(AY,0)+A.get(BY,0));G_=A.get(Cp,0)+1024*FE+H(A.get(BZ,0),A.get(Ba,0))+1;H0=A.get(BV,0)+8*A.get(Cu,0)+36*A.get(Cv,0)+20;FF=Gw+Gx+G_+H0;FG=Gv and AP==0 and Ac<=1024 and FF<=M.C_SRT_G_LEAF
	def DL(L):
		A=0
		for B in C(D(L)-1,-1,-1):A=A<<64|L[B]
		return A
	def H1(A,B):
		K,H=D(A),D(B);F=[0]*(K+H)
		for G in C(K):
			M=A[G];I=0
			for J in C(H):L=M*B[J]+F[G+J]+I;F[G+J]=L&E;I=L>>64
			F[G+H]=I
		return F
	def FH(A,B):
		I=H(D(A),D(B));F=[0]*(I+1);J=0
		for G in C(I):K=(A[G]if G<D(A)else 0)+(B[G]if G<D(B)else 0)+J;F[G]=K&E;J=K>>64
		F[I]=J
		while D(F)>1 and F[-1]==0:F.pop()
		return F
	def B5(A,B):
		E=[0]*D(A);G=0
		for F in C(D(A)):
			H=A[F]-(B[F]if F<D(B)else 0)-G
			if H<0:E[F]=H+(1<<64);G=1
			else:E[F]=H;G=0
		assert G==0
		while D(E)>1 and E[-1]==0:E.pop()
		return E
	def FI(A,B):
		E,F=D(A),D(B)
		while E>0 and A[E-1]==0:E-=1
		while F>0 and B[F-1]==0:F-=1
		if E!=F:return 1 if E>F else-1
		for G in C(E-1,-1,-1):
			if A[G]!=B[G]:return 1 if A[G]>B[G]else-1
		return 0
	def Bl(A,B):
		Q=H(D(A),D(B))
		if Q<=16:return H1(A,B)
		F=Q//2;G,I=A[:F],A[F:];J,K=B[:F],B[F:];R=Bl(G,J);S=Bl(I,K);T=FI(I,G);U=FI(K,J);V=B5(I,G)if T>=0 else B5(G,I);W=B5(K,J)if U>=0 else B5(J,K);assert D(V)<=H(D(G),D(I))and D(W)<=H(D(J),D(K));X=Bl(V,W);Y=FH(R,S);a=B5(Y,X)if T*U>=0 else FH(Y,X);C=[0]*(D(A)+D(B))
		for(N,Z)in((0,R),(F,a),(2*F,S)):
			L=0
			for(P,b)in f(Z):
				if N+P<D(C):M=C[N+P]+b+L;C[N+P]=M&E;L=M>>64
			O=N+D(Z)
			while L and O<D(C):M=C[O]+L;C[O]=M&E;L=M>>64;O+=1
		return C
	DM=0
	for DN in C(200):
		Bm=(4,8,12,16,20,24,32,48,64)[DN%9];FJ=[E]*Bm if DN<9 else[J.randrange(1<<64)for A in C(Bm)];FK=[E]*Bm if DN<9 else[J.randrange(1<<64)for A in C(Bm)];H2=DL(Bl(FJ,FK));H3=DL(FJ)*DL(FK)
		if H2!=H3:DM+=1
	DO=A.get('mul4_sb',-1);FL=DM==0 and DO==105 and DO<=F(M._kar_sb(4));r=EU(M,A,J,Ad);FM=r[AL];AR=EV(M,Ad);FN=AR[AL];DP=verify_ls64_kernels(Ad,full=b);H5=DQ[AL]and Br==0 and Bs==0 and DY<=M.OP[Cw]and o==0 and Bv==128 and CA==0 and Eh and Ea and D0==0 and En and Ew and FG and FL and FM and FN and DP[AL];return g(ok=H5,ls64_kernels_ok=DP[AL],ls64_kernels=DP,adic3_exact=DQ,ntt3_split_proto_errs=Br,ctail_lazy_errs=Bs,ctail_lazy_ops=DY,ctail_budget=M.OP[Cw],bfi_b2_errs=o,bfi_b2_cases=Bv,b2_prefix_mult=G(Fd,4),b2_active_ks=Ae,delta_b1_errs=CA,ng_diff_ub_bits=G(Dy,6),u8_scale=j,u8_thr_max=CG,u8_init_min=D_,u8_max_val=E0,ret2d_m_margin_bits=G(m['m_margin'],6),ret2d_rg_marg_err=G(E1,8),ret2d_sf_marg_err=G(E2,8),ret2d_per_prime_errs=BM,ret2d_mc_ok=EI,ret2d_mc_emp_rg=G(BO,4),ret2d_mc_mod_rg=G(EG,4),ret2d_mc_emp_sf=G(BP,4),ret2d_mc_mod_sf=G(EH,4),exact_w2d_ok=Ea,exact_w2d_bstep=p[_U],exact_w2d_W_max=p['W_MAX'],exact_w2d_pad_bits=G(p['pad'],4),exact_w2d_rg_marg_err=G(EK,8),exact_w2d_sf_marg_err=G(EL,8),exact_w2d_wp_errs=CO,exact_w2d_bstep_sens_ok=EZ,exact_w2d_rg468_b05=G(CM,6),exact_w2d_rg468_b10=G(EM,6),exact_w2d_sf468_b05=G(CL,10),exact_w2d_sf468_b10=G(CN,10),exact_w2d_mc_bins_ok=CP,exact_w2d_mc_emp_rg_mean=G(CQ/8.,4),exact_w2d_mc_mod_rg_mean=G(CR/8.,4),exact_w2d_mc_emp_sf_mean=G(CS/8.,4),exact_w2d_mc_mod_sf_mean=G(CT/8.,4),rho_tail_ok=E8,rho_335=f"{E6:.6e}",rho_400=f"{E7:.6e}",rot_tab_2s_errs=Bb,step1_tab_8192_inv_errs=Cx,sf_uses_survivor_upper_ok=Eg,u16_range_ok=Eh,scan8_u16_errs=D0,b1_delta_ops_ok=En,boot_df_tree_ok=Ew,boot_df_stack_ratio=G(B2/Bg,4),boot_df_peak_ratio=G(Gl,4),boot_df_prod_peak_log2=G(log2(Au),4),boot_kar_ntt3_live_peak_ratio=G(Be[0]/512,4),ntt3_crt_no_ovf=Er,boot_full_tree_ratio=G(DB/Bg,2),srt_g_leaf_ok=FG,srt_g_leaf_9sq_wc_ops=F(FF),srt_g_leaf_budget=M.C_SRT_G_LEAF,bingcd8_max_iters=Ac,bingcd8_iter_wc_ops=FE,mul_kar_sb_ok=FL,mul_kar_sb_errs=DM,mul4_sb_ops=DO,v37_ntt_ok=FM,v37_r4_inner=r['r4_in'],v37_r4_hoist_x2=r['r4_ho'],v37_r4_signed_x2=r['r4_s2'],v37_r4_signed_blend=r['c_s2'],v37_r4_signed_errs=r['s2_errs'],v37_r3=r['r3'],v37_r5=r['r5'],v37_r4_blend=r['c_bl'],v37_r3_lin=r['c_r3'],v37_r5_lin=r['c_r5'],v37_bf_errs=r[FQ],v37_conv_errs=r[FQ]if 0 else r['conv_errs'],v39_emit8_ok=FN,v39_emit9_only_ok=AR['emit9_only_ok'],v39_b_init_weierstrass_bits=AR['b_init_weierstrass_bits'],v39_b_init_naive_bits=AR['b_init_naive_bits'],v39_emit8_b1cpu_errs=AR['cpu_errs'],v39_max_rows_per_Cs=AR['max_rows'],v39_skew_e0_ok=AR['skew_e0_ok'],v40_descent_ok=b,v40_descent=g(status='not_run',how_to_run={'part':'diagnostics'}))
def EU(M,segs,rng,kernels_path=I):
	e=segs;J=rng;AI=(1<<64)-1;v,m,n,o=e.get('r4_4clamp_inner_tw',-1),e.get('r4_4clamp_hoist_tw_x2',-1),e.get('r4_s0',-1),e.get('r2_s0_x2',-1);ms=e.get('r4_signed_x2',-1);p,r=e.get('r3_shoup_bfly',-1),e.get('r5_shoup_bfly',-1);w=max(9.*n/8.,9.*o/4.,9.*m/16.);ws2=max(9.*n/8.,9.*o/4.,9.*ms/16.);x,y=9.*p/3.+22e1,9.*r/5.+22e1
	def z(n):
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
	def AJ(p):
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
	def L(v,w,wp,p):return v*w-(v*wp>>64)*p&AI
	def F(x,p2):return x-p2 if x>=p2 else x
	def A0(a,ws,J,Jp,p):B=ws;A=2*p;C=F(a[0],A);D=L(a[1],B[0],(B[0]<<64)//p,p);E=L(a[2],B[1],(B[1]<<64)//p,p);G=L(a[3],B[2],(B[2]<<64)//p,p);H,I=F(C+E,A),F(C+A-E,A);K,M=F(D+G,A),L(D+A-G,J,Jp,p);return H+K,I+M,H+A-K,I+A-M
	def A1(a,ws,c1,c1p,c2v,c2p,p):A=2*p;B=F(a[0],A);C=L(a[1],ws[0],(ws[0]<<64)//p,p);D=L(a[2],ws[1],(ws[1]<<64)//p,p);E=F(C+D,A);I=L(E,c1,c1p,p);G=L(C+A-D,c2v,c2p,p);H=F(B+I,A);return B+E,H+G,H+A-G
	def A2(w3,p):A=(p+1)//2;B=(p-A)%p;C=(w3-w3*w3%p)*A%p;return B,(B<<64)//p,C,(C<<64)//p
	def A3(w5,p):A=w5;C=A*A%p;D=C*A%p;F=D*A%p;B=(p+1)//2;G=B*B%p;I=-G%p;J=(A+F-C-D)*G%p;H=(A-F)*B%p;E=(C-D)*B%p;K,L,M=E,(H-E)%p,-(H+E)%p;return X((A,(A<<64)//p)for A in(I,J,K,L,M))
	def A4(a,ws,cs,p):A=2*p;(S,T),(U,V),(W,X),(Y,Z),(b,c)=cs;D=F(a[0],A);B=[L(a[A+1],ws[A],(ws[A]<<64)//p,p)for A in C(4)];E,G=F(B[0]+B[3],A),F(B[1]+B[2],A);H,I=F(B[0]+A-B[3],A),F(B[1]+A-B[2],A);J=F(E+G,A);K=F(D+L(J,S,T,p),A);M=L(E+A-G,U,V,p);N,O=F(K+M,A),F(K+A-M,A);P=L(H+I,W,X,p);Q,R=F(P+L(H,Y,Z,p),A),F(P+L(I,b,c,p),A);return D+J,N+Q,O+R,O+A-R,N+A-Q
	Z,U=M.NTT2_52_PRIMES;AK=A8(z(A)and(A-1)%(3*(1<<55))==0 and 4*A<1<<64 for A in M.NTT3_PRIMES)and A8(z(A)and(A-1)%(15*(1<<40))==0 and 4*A<1<<64 for A in M.NTT2_52_PRIMES)and Z*U>(1<<18)*((1<<52)-1)**2*3;A5={A:AJ(A)for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES};a=0
	for A in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		N,s=4*A,A5[A];c=K(s,(A-1)//4,A);A6=(c<<64)//A
		for R in C(516):
			P=[N-1 if R>>A&1 else 0 for A in C(4)]if R<16 else[J.randrange(N)for A in C(4)];V=[J.randrange(A)for B in C(3)];W=A0(P,V,c,A6,A);E=[P[0]%A]+[P[B+1]*V[B]%A for B in C(3)]
			if H(W)>=N or[B%A for B in W]!=[(E[0]+E[2]+E[1]+E[3])%A,(E[0]-E[2]+c*(E[1]-E[3]))%A,(E[0]+E[2]-E[1]-E[3])%A,(E[0]-E[2]-c*(E[1]-E[3]))%A]:a+=1
			B=[2*A-1 if R>>B&1 else 0 for B in C(4)]if R<16 else[J.randrange(2*A)for B in C(4)];A7,A9,AA,AB=F(B[0]+B[2],2*A),F(B[0]+2*A-B[2],2*A),F(B[1]+B[3],2*A),L(B[1]+2*A-B[3],c,A6,A);AC=A7+AA,A9+AB,A7+2*A-AA,A9+2*A-AB
			if H(AC)>=N or[B%A for B in AC]!=[(B[0]+B[2]+B[1]+B[3])%A,(B[0]-B[2]+c*(B[1]-B[3]))%A,(B[0]+B[2]-B[1]-B[3])%A,(B[0]-B[2]-c*(B[1]-B[3]))%A]:a+=1
			AD=B[0]+B[1],B[0]+2*A-B[1],B[2]+B[3],B[2]+2*A-B[3]
			if H(AD)>=N or[B%A for B in AD]!=[(B[0]+B[1])%A,(B[0]-B[1])%A,(B[2]+B[3])%A,(B[2]-B[3])%A]:a+=1
		d=K(s,(A-1)//3,A);AL=A2(d,A)
		for R in C(258):
			P=[N-1 if R>>A&1 else 0 for A in C(3)]if R<8 else[J.randrange(N)for A in C(3)];V=[J.randrange(A)for B in C(2)];W=A1(P,V,*AL,A);E=[P[0]%A]+[P[B+1]*V[B]%A for B in C(2)]
			if H(W)>=N or[B%A for B in W]!=[(E[0]+E[1]+E[2])%A,(E[0]+d*E[1]+d*d*E[2])%A,(E[0]+d*d*E[1]+d*E[2])%A]:a+=1
		if(A-1)%5==0:
			AE=K(s,(A-1)//5,A);AM=A3(AE,A)
			for R in C(282):
				P=[N-1 if R>>A&1 else 0 for A in C(5)]if R<32 else[J.randrange(N)for A in C(5)];V=[J.randrange(A)for B in C(4)];W=A4(P,V,AM,A);E=[P[0]%A]+[P[B+1]*V[B]%A for B in C(4)]
				if H(W)>=N or[B%A for B in W]!=[O(E[B]*K(AE,D*B,A)for B in C(5))%A for D in C(5)]:a+=1
	def S(a,p,inv=T):
		B=D(a);A=K(A5[p],(p-1)//B,p)
		if inv:A=K(A,p-2,p)
		def O(v,ws):
			B=D(v)
			if B==1:return[v[0]]
			A=5 if B%5==0 else 3 if B%3==0 else 4 if B%4==0 else 2;N=B//A;U=[O(v[B::A],K(ws,A,p))for B in C(A)];P=[0]*B;E=1;J=K(ws,N,p);V=A2(J,p)if A==3 else I;W=A3(J,p)if A==5 else I;X=(J<<64)//p if A==4 else 0
			for Q in C(N):
				G=[E]
				for Y in C(A-2):G.append(G[-1]*E%p)
				H=[U[A][Q]for A in C(A)]
				if A==5:M=A4(H,G,W,p)
				elif A==3:M=A1(H,G,*V,p)
				elif A==4:M=A0(H,G,J,X,p)
				else:R,S=F(H[0],2*p),L(H[1],E,(E<<64)//p,p);M=R+S,R+2*p-S
				for T in C(A):P[Q+T*N]=M[T]
				E=E*ws%p
			return P
		E=O([A%p for A in a],A)
		if inv:G=K(B,p-2,p);return[A*G%p for A in E]
		return[A%p for A in E]
	k=0;AN=K(Z,U-2,U);j=1<<52
	for Q in(12,20,24,30,48,60):
		Y=Q//2
		for AF in(0,1):
			f=([j-1]*Y if AF==0 else[J.randrange(j)for A in C(Y)])+[0]*(Q-Y);i=([j-1]*Y if AF==0 else[J.randrange(j)for A in C(Y)])+[0]*(Q-Y);AG=S([A*B%Z for(A,B)in h(S(f,Z),S(i,Z))],Z,b);AO=S([A*B%U for(A,B)in h(S(f,U),S(i,U))],U,b);t=u=0
			for l in C(Q):AH=AG[l]+Z*((AO[l]-AG[l])*AN%U)+u;t|=(AH&j-1)<<52*l;u=AH>>52
			t|=u<<52*Q
			if t!=O(f[A]<<52*A for A in C(Y))*O(i[A]<<52*A for A in C(Y)):k+=1
	for A in M.NTT3_PRIMES:
		for Q in(12,24):
			f,i=[J.randrange(A)for B in C(Q)],[J.randrange(A)for B in C(Q)];AP=S([B*C%A for(B,C)in h(S(f,A),S(i,A))],A,b)
			if AP!=[O(f[A]*i[(B-A)%Q]for A in C(Q))%A for B in C(Q)]:k+=1
	# Live AArch64 emulation of parsed seg_r4_signed_x2 (56 insns, 0 x18) on all NTT3_PRIMES (3*p < 2^63)
	_s2e=0;_s2ins=[];_in=T
	if kernels_path is not I:
		for _ln in AW.ko(kernels_path):
			_st=_ln.strip()
			if _st.startswith('//@seg r4_signed_x2'):_in=b;continue
			if _in and _st.startswith('//@end'):break
			if _in:
				_c=_st.split('//',1)[0].strip()
				if _c and not _c.endswith(':')and not _c.startswith('.'):_s2ins.append(_c)
	_s2ok=D(_s2ins)==56 and A8('x18'not in _i for _i in _s2ins)and A8(3*A<(1<<63)for A in M.NTT3_PRIMES)
	def _s64(v):v&=AI;return v-(1<<64)if v>=(1<<63)else v
	def _mkb(v,p):nv=v<<64;return(nv+p//2)//p if nv>=0 else-((-nv+p//2)//p)
	def _cen(v,p):v%=p;return v-p if v>p//2 else v
	def _rg(s):return int(s.strip().lstrip('x'))
	def _emu_s2(mem,regs):
		pc=0;ops=0
		while pc<D(_s2ins):
			op,_,arg=_s2ins[pc].partition(' ');a_=arg.replace(' ','').split(',');ops+=1
			if op=='ldp':
				r1,r2,b_= _rg(a_[0]),_rg(a_[1]),_rg(a_[2].strip('[]'));ad=regs[b_];regs[r1]=mem[ad];regs[r2]=mem[ad+8]
			elif op=='stp':
				r1,r2,b_= _rg(a_[0]),_rg(a_[1]),_rg(a_[2].strip('[]'));inc=int(a_[3].lstrip('#'));ad=regs[b_];mem[ad]=regs[r1]&AI;mem[ad+8]=regs[r2]&AI;regs[b_]=(ad+inc)&AI
			elif op=='smulh':regs[_rg(a_[0])]=((_s64(regs[_rg(a_[1])])*_s64(regs[_rg(a_[2])]))>>64)&AI
			elif op=='mul':regs[_rg(a_[0])]=(regs[_rg(a_[1])]*regs[_rg(a_[2])])&AI
			elif op=='msub':regs[_rg(a_[0])]=(regs[_rg(a_[3])]-regs[_rg(a_[1])]*regs[_rg(a_[2])])&AI
			elif op=='add':regs[_rg(a_[0])]=(regs[_rg(a_[1])]+regs[_rg(a_[2])])&AI
			elif op=='sub':regs[_rg(a_[0])]=(regs[_rg(a_[1])]-regs[_rg(a_[2])])&AI
			elif op=='cmp':_fl=regs[_rg(a_[0])]<regs[_rg(a_[1])]
			elif op=='b.lo':
				if _fl:pc=0;continue
			else:raise ValueError(op)
			pc+=1
		return ops
	if _s2ok:
		for A in M.NTT3_PRIMES:
			_pi=_mkb(1,A);_jr=K(A5[A],(A-1)//4,A);_jc=_cen(_jr,A);_jb=_mkb(_jc,A)
			for R in C(128):
				_w=[_cen(J.randrange(A),A)for _ in C(3)];_wb=[_mkb(v,A)for v in _w]
				_xs=[[(-1 if(R>>i)&1 else 1)*(3*A-1-J.randrange(999))if R<16 else J.randint(-3*A+1,3*A-1)for i in C(4)]for _ in C(2)]
				_mm={}
				for i in C(4):_mm[0x1000+i*0x100]=_xs[0][i]&AI;_mm[0x1000+i*0x100+8]=_xs[1][i]&AI
				_rg0=[0]*32;_rg0[0],_rg0[1],_rg0[2],_rg0[3],_rg0[24]=0x1000,0x1100,0x1200,0x1300,0x1010
				_rg0[9],_rg0[10],_rg0[11],_rg0[12],_rg0[13],_rg0[14]=_w[0]&AI,_wb[0]&AI,_w[1]&AI,_wb[1]&AI,_w[2]&AI,_wb[2]&AI
				_rg0[19],_rg0[20],_rg0[21],_rg0[22],_rg0[23]=A,(2*A)&AI,_pi&AI,_jc&AI,_jb&AI
				_op=_emu_s2(_mm,_rg0)
				if _op!=56:_s2e+=1
				for bi in C(2):
					_ys=[_s64(_mm[0x1000+i*0x100+8*bi])for i in C(4)]
					_e=[_xs[bi][0]%A]+[_xs[bi][i+1]*_w[i]%A for i in C(3)]
					_exp=[(_e[0]+_e[2]+_e[1]+_e[3])%A,(_e[0]-_e[2]+_jr*(_e[1]-_e[3]))%A,(_e[0]+_e[2]-_e[1]-_e[3])%A,(_e[0]-_e[2]-_jr*(_e[1]-_e[3]))%A]
					if any(abs(v)>=3*A for v in _ys)or[v%A for v in _ys]!=_exp:_s2e+=1
			# Full signed 16-pt & 64-pt radix-4 convolution check mod A
			for Q in(16,64):
				def _sntt(arr,inv=T):
					N_=D(arr);w0=K(A5[A],(A-1)//N_,A)
					if inv:w0=K(w0,A-2,A)
					def _rec(vv,ww):
						M_=D(vv)
						if M_==1:return[_cen(vv[0],A)]
						N4=M_//4;U_=[_rec(vv[i::4],K(ww,4,A))for i in C(4)];out=[0]*M_;E_=1;_jq=_cen(K(ww,N4,A),A);_jqb=_mkb(_jq,A)
						for q_ in C(N4):
							w1=_cen(E_,A);w2=_cen(E_*E_%A,A);w3=_cen(E_*E_*E_%A,A)
							x0,x1,x2,x3=U_[0][q_],U_[1][q_],U_[2][q_],U_[3][q_]
							x0_=x0-((x0*_pi)>>64)*A;t1=x1*w1-((x1*_mkb(w1,A))>>64)*A;t2=x2*w2-((x2*_mkb(w2,A))>>64)*A;t3=x3*w3-((x3*_mkb(w3,A))>>64)*A
							u0,u2,u1,v3=x0_+t2,x0_-t2,t1+t3,t1-t3;u3=v3*_jq-((v3*_jqb)>>64)*A
							ys=(u0-2*A+u1,u2+u3,u0-u1,u2-u3)
							if any(abs(v)>=3*A for v in ys):return[None]*M_
							for i in C(4):out[q_+i*N4]=ys[i]
							E_=E_*ww%A
						return out
					rr=_rec(arr,w0)
					if inv:iv=K(N_,A-2,A);return[v*iv%A for v in rr]
					return[v%A for v in rr]
				_f,_g=[J.randrange(A)for _ in C(Q)],[J.randrange(A)for _ in C(Q)]
				_got=_sntt([x*y%A for x,y in h(_sntt(_f),_sntt(_g))],b)
				if _got!=[O(_f[i]*_g[(j_-i)%Q]for i in C(Q))%A for j_ in C(Q)]:k+=1
	AQ=v==45 and m==74 and ms==56 and n==27 and o==12 and p==36 and r==93 and w<=42. and ws2<=M.NTT3_R4_IR and x<=364. and y<=42e1 and AK and _s2ok and _s2e==0 and a==0 and k==0;return g(ok=AQ,r4_in=v,r4_ho=m,r4_s2=ms,c_s2=G(ws2,4),s2_errs=_s2e,r4_s0=n,r2_s0=o,r3=p,r5=r,c_bl=G(w,4),c_r3=G(x,2),c_r5=G(y,2),bf_errs=a,conv_errs=k)
def EV(M,kernels_path):
	c='emit9_step1';a='max_rows_per_Cs';O='emit9_last';import stor_bound as A,v20_lat_b2 as d,v25_verify as n;from fractions import Fraction as P;Q=M.verify_exhaustive_fd(R2=5e1);e=P(3,100000);B=A.main();R=d.EMIT8_P_MIN==int(2.**43.5) and d.EMIT8_P_MAX==int(2.**60.5) and B[a]==1 and B['skew_stride_bytes']==65536 and B['epoch_buf_bytes']==65536 and B['checks']['dummy_arena_ok'] and A.N_SC==1+A.Ha_EXACT;S=M.load_data()[_g];U=S['GA'][0][0]/3.;f=min(abs((M.U_BN254+1)*complex(A,B)+2)for(A,B)in S['EMB_W']);V=1.00003*float(A.R_A_MAX)**2*float(A.QA_MAX+A.DELTA)/U;h=1.00003*756.**2*float(A.QB_MAX+A.DELTA)/U;i=4./(V*V);H=h/(f*i);W=2.*(-log(1.-H)/o);J=6.*(-log(1.-H)/o);X=H<.0004 and W<.0012 and J<.0035 and J<.004;C={};E=I;K=[];L=T
	for Y in AW.ko(kernels_path):
		N=Y.strip()
		if N.startswith(Cc):E=N.split()[1];L=T;continue
		if N.startswith(AJ):
			if E==O:L=b
			E=I;continue
		F=Y.split(AX,1)[0].strip()
		if not F or F.endswith(_A)or F.startswith('.'):continue
		if L and D(K)<2:K.append(F)
		if E in(A6,A7,c,'emit9_step2','emit9_step3',O):C.setdefault(E,[]).append(F)
	j=K==['b.pl .Lk0_top','b .Ltop_2'];p=C.get(A6,[]);k=C.get(A7,[]);l=C.get(c,[]);Z=0 if D(l)==6 and D(C.get(O,[]))==4 and j and D(k)==2 else 1;m=Q[AL]and P(str(Q['eps_G_hi']))<e and B[AL]and R and X and Z==0;return g(ok=m,emit9_only_ok=R,b_init_weierstrass_bits=G(W,6),b_init_naive_bits=G(J,6),b_init_rmax=G(H,8),b_init_pad_ok=X,cpu_errs=Z,max_rows=B[a],skew_e0_ok=B['checks']['emitter_lt_2_64'])
def verify_ls64_kernels(kernels_path,full=T):
	u='b1_apply';s='emit8_apply';r='lat_apply';N='little';A0=r,s,u,_G,_Z,_H,_a,_I,_D,_J,_C;d={};e=I;i=I;A1=0;l=[];A2=I;A3=[];v=T;w=0
	for A4 in AW.ko(kernels_path):
		n=A4.strip()
		if n=='.arch armv8.7-a+ls64':v=b;continue
		if n.startswith(Cc):e=n.split()[1];d.setdefault(e,[]);continue
		if n.startswith(AJ):e=I;continue
		if e not in A0:continue
		S=A4.split(AX,1)[0].strip()
		if not S:continue
		if S.startswith(_f):i='r';A1=F(S.split()[1]);l=[];continue
		if S.startswith('.irp '):i='i';A5=S[5:].split(',');A2=A5[0].strip();A3=[A.strip()for A in A5[1:]];l=[];continue
		if S==A_:
			if i=='r':d[e].extend(l*A1)
			elif i=='i':
				for AD in A3:d[e].extend(A.replace('\\'+A2,AD)for A in l)
			i=I;continue
		(l if i else d[e]).append(S)
	for AE in A0:
		for S in d.get(AE,[]):
			if not S.endswith(_A)and(S.split()[0]in('bl','blr')or q(A in S for A in('x18','w18',' v0',' v1',' q0',' d0',' z0'))):w+=1
	AF={B:([[A for A in A.replace('[',_B).replace(']',_B).replace(U,_B).split()if A]if not A.endswith(_A)else I for A in A],{A[B][:-1]:B for B in C(D(A))if A[B].endswith(_A)})for(B,A)in d.items()}
	def Q(sn,rg,mb,so=I,pc0=0):
		K=mb;V=d[sn];Z,P=AF[sn];B=[0]*32;a=D(V)
		for(L,b)in rg.items():B[L]=b&E
		Q=U=T;M=pc0;W=0
		while M<a:
			if so and V[M]==so:break
			A=Z[M];M+=1
			if A is I:continue
			W+=1;H=A[0]
			if H=='ld64b':
				J,O=F(A[1][1:]),F(A[2][1:]);G=B[O]
				if G&63 or J&1 or J>22 or O in C(J,J+8):raise Aw('bad ld64b')
				for L in C(8):B[J+L]=F.from_bytes(K[G+8*L:G+8*L+8],N)
			elif H=='st64b':
				J,O=F(A[1][1:]),F(A[2][1:]);G=B[O]
				if G&63 or J&1 or J>22 or O in C(J,J+8):raise Aw('bad st64b')
				for L in C(8):K[G+8*L:G+8*L+8]=B[J+L].to_bytes(8,N)
			elif H==_X:G=B[F(A[2][1:])];K[G]=K[G]+(B[F(A[1][1:])]&255)&255
			elif H==_V and D(A)==5:G=B[F(A[3][1:])];B[F(A[1][1:])]=F.from_bytes(K[G:G+8],N);B[F(A[2][1:])]=F.from_bytes(K[G+8:G+16],N);B[F(A[3][1:])]=G+F(A[4][1:])&E
			elif H=='stp'and D(A)==5:G=B[F(A[3][1:])];K[G:G+8]=B[F(A[1][1:])].to_bytes(8,N);K[G+8:G+16]=B[F(A[2][1:])].to_bytes(8,N);B[F(A[3][1:])]=G+F(A[4][1:])&E
			elif H==_O and D(A)==4:R=4 if A[1][0]=='w'else 8;G=B[F(A[2][1:])];B[F(A[1][1:])]=F.from_bytes(K[G:G+R],N);B[F(A[2][1:])]=G+F(A[3][1:])&E
			elif H==_b and D(A)==4:R=4 if A[1][0]=='w'else 8;G=B[F(A[2][1:])];K[G:G+R]=(B[F(A[1][1:])]&(1<<8*R)-1).to_bytes(R,N);B[F(A[2][1:])]=G+F(A[3][1:])&E
			elif H==_Q:c,O=F(A[1][1:]),F(A[2][1:]);B[c]=B[O]+(F(A[3][1:])if A[3].startswith('#')else B[F(A[3][1:])]&4294967295 if D(A)==5 and A[4]=='uxtw'else B[F(A[3][1:])]>>F(A[5][1:])if D(A)==6 and A[4]==_W else B[F(A[3][1:])])&E
			elif H==_E:B[F(A[1][1:])]=B[F(A[2][1:])]-B[F(A[3][1:])]&E
			elif H=='orr':B[F(A[1][1:])]=B[F(A[2][1:])]|B[F(A[3][1:])]
			elif H=='tst':Q=B[F(A[1][1:])]&B[F(A[2][1:])]==0
			elif H==_P:X,Y=B[F(A[1][1:])],B[F(A[2][1:])];Q=X==Y;U=X>=Y
			elif H==_Y:
				if not B[F(A[1][1:])]>>F(A[2][1:])&1:M=P[A[3][:-1]if A[3].endswith('f')else A[3]]
			elif H=='b.lo':
				if not U:M=P[A[1]]
			elif H==_R:
				if U:M=P[A[1]]
			elif H=='b.hi':
				if U and not Q:M=P[A[1]]
			elif H=='b.ne':
				if not Q:M=P[A[1]]
			elif H==_F:break
			else:raise Aw(S)
		return W,B,Q
	j=random.Random(20261128);A=bytearray(131072);H={};O=0;M=1024;J,m,Z=4096,16384,17;A[J:J+2048]=bytes(j.getrandbits(8)for A in C(2048));W=bytearray(A[J:J+2048])
	for P in C(M):a=j.randrange(2048);A[m+8*P:m+8*P+8]=(J+a).to_bytes(8,N);W[a]=W[a]+Z&255
	R,K,K=Q(r,{19:m,12:m+8*M,20:m+8*M,21:Z},A,'cmp x19, x20');O+=A[J:J+2048]!=W;H[r]=G(R/M,6);X=2048;L,B=16384,40960;o=[]
	for P in C(X):a=j.randrange(2048);A[L+8*P:L+8*P+8]=(J+a).to_bytes(8,N);o.append(J+a)
	W=bytearray(A[J:J+2048])
	for A6 in o:W[A6-J]=W[A6-J]+Z&255
	R,K,K=Q(s,{19:L,12:L+8*X,20:L+8*X,21:Z},A,'sub x14, x20, x19',pc0=AF[s][1]['e8_apply']);O+=A[J:J+2048]!=W;H[s]=G(R/X,6)
	for A6 in o:W[A6-J]=W[A6-J]+Z&255
	R,K,K=Q(u,{15:L,12:L+8*X,16:L+8*X,29:Z},A,'sub x10, x16, x15');O+=A[J:J+2048]!=W;H[u]=G(R/X,6);h=65536
	for V in(23,31,M+7):
		k=V>>4<<4;AH=V-k;A7=[j.randint(1,7)for A in C(V)]
		for(P,x)in f(A7):A[L+4*P:L+4*P+4]=x.to_bytes(4,N)
		A[B:B+4*V]=bytes(4*V);A8=4-(k>>4&3)&3;AI,A9,K=Q(_G,{15:L,16:L+4*k,25:B},A,pc0=1+A8*4);AK,K,K=Q(_Z,{15:A9[15],9:L+4*V,25:A9[25]},A)
		if V==M+7:H[_G]=G((AI-1)/k,6)
		O+=A[B:B+4*V]!=A[L:L+4*V];A[h:h+32768]=bytes(j.getrandbits(8)for A in C(32768));y=bytearray(A[h:h+32768]);z=0
		for x in A7:z+=x;y[z]=y[z]+Z&255
		AL,AA,K=Q(_H,{19:B,20:B+4*k,22:h,21:Z},A,pc0=1+A8*34);AM,K,K=Q(_a,{19:AA[19],9:B+4*V,22:AA[22],21:Z},A)
		if V==M+7:H[_H]=G((AL-1)/k,6)
		O+=A[h:h+32768]!=y
		if V<=31:O+=AK+AM-AH*(18./64.+138./64.)>LQ-16.
	for P in C(M):A[L+8*P:L+8*P+8]=j.randrange(2048).to_bytes(8,N)
	R,K,K=Q(_I,{15:L,16:L+8*M,25:B},A,'tbz x11, #2, .Lcp_s2');O+=A[B:B+8*M]!=A[L:L+8*M];H[_I]=G(R/M,6);W=bytearray(A[J:J+2048])
	for P in C(M):a=F.from_bytes(A[B+8*P:B+8*P+8],N);W[a]=W[a]+Z&255
	R,K,K=Q(_D,{22:B,23:B+8*M,10:J,19:Z},A);O+=A[J:J+2048]!=W;H[_D]=G(R/M,6);c=8192 if full else 4096;Y=8192;AB=37;AN=AB*72340172838076673;AO={20:Y,28:Y+c,**{A:AN for A in C(8)}};R,K,K=Q(_J,AO,A);O+=A[Y:Y+c]!=bytes([AB])*c;H[_J]=G((R-1)/c,6);AC={20:Y,28:Y+c,19:0x8080808080808080};R,AP,AQ=Q(_C,AC,A);O+=AP[20]!=Y+c or not AQ;H[_C]=G((R-1)/c,6)
	for p in(0,63,64,127,511,4095,4096,c-1)if full else(0,64,2047,4095):AR=A[Y+p];A[Y+p]=128;K,AS,AT=Q(_C,AC,A);O+=AT or AS[20]!=Y+(p//4096+1)*4096;A[Y+p]=AR
	import v25_verify as _V25;v54k=_V25.verify_v54_kernels(kernels_path,full=full)
	return g(ok=v and w==0 and O==0 and H[r]<=1.251954 and H[s]<=1.251 and H[u]<=1.251 and H[_G]<=.281251 and H[_H]<=2.156251 and H[_I]<=.531251 and H[_D]<=2.281251 and H[_J]+H[_C]<=773./4096.+1e-06 and v54k['ok'],arch_ls64=v,isa_violations=w,errs=O,align_64b_enforced=b,overlap_checked=b,rates=H,v54_kernels=v54k)
