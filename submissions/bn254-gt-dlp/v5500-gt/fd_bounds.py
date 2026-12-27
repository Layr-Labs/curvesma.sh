ad='67.50';ae='67.75';af='0.99999999999'
_c=range;_d=sorted;_e=round;_b='little';_K='ok';_J='inc_k64_2pass_prefix_bucket';_I='descent';_G='kernels_v32.s';_F='.L';_E='B';_D=False;_C=1.;_B=.0;_A=True;A4=tuple;k=_C;j=list;W=all;V=dict;U=enumerate;J=pow;O=_B;T='r2_0_max_log2';R=int;A2='eps';M='WR';K='D1';N=len;L=min;D=None;G=_e;F=float;E=sum;H=max;A=_c;import math as B,random,sys,time;from operator import mul as DK;from fractions import Fraction as Fr
if __name__=='__main__':import os as _o;sys.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
import stor_bound as A5;o=1<<32;q=1<<38;I=(1<<64)-1;C=Fr(753729000)*Fr(11,16)**11;A6=R(2.**46.33)+2;A7=Fr(15,16)-Fr(1,4);t=C/A6;AG=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
def _9(q,p=60):q=Fr(q);A=q.numerator<<2*p;C=-(-A//q.denominator);return Fr(B.isqrt(C)+1,1<<p)
def J5(q,p=60):q=Fr(q);return Fr(B.isqrt((q.numerator<<2*p)//q.denominator),1<<p)
def d(n,l=A7,k=t,m=400):
	Y=l;Z=m;J=k;K=_9(n);F=[D]*12
	for G in A(0,11):
		a={A:_9(Fr(1)/Y**(A-G))for A in A(G+1,12)};M={}
		for H in A(11,G,-1):M[H]=a[H]+Fr(3,2)+E((M[A]+1)/2 for A in A(H+1,12))
		U={}
		for H in A(11,G,-1):d=E(M[A]for A in A(H+1,12))+1;U[H]=E(U[A]for A in A(H+1,12))/2+d/o+K*(a[H]+Fr(1,64)+Fr(1,1<<20))
		e=E(M.values())+1;f=E(U.values());F[G]=(e+f)/o
	F[11]=Fr(1,o);W={}
	for G in A(2,12):X=1+(1<<19)*F[G];W[G]=((1<<20)*X*(1+Fr(1,1<<37))+2*X*X+2)/q
	b=E(W.values());C=K*_9(1+Fr(1,4096)+Fr(1,1<<38))+F[1]
	def O(b):A=_9(Fr(1)/b);B=Fr(1)/b;D=(2*C*A+1)**2+937*(2*C*A)+1+(1+Fr(1,1<<26))*C*C*B+2*C*A+4+(1<<20)*C;return D/q+F[1]*(6*C+2+F[1])
	def g(c,d):a=(1+c)*(1+Fr(1,q))+d/4096;return b+(K*_9(a)+F[0])**2-1
	I=[];i=J5(J5(J5(Fr(1)/J)));h=Fr(1)+Fr(1,Z//8 if Z>=16 else 2);P=J
	while P<1:I.append(P);P=P*h
	I.append(Fr(1));Q=D
	for R in A(N(I)-1):
		c=g(O(I[R]),L(Fr(1),I[R+1]/Y))
		if Q is D or c>Q[0]:Q=c,I[R],I[R+1]
	S={};S['R1K1_max_log2']=B.log2((1<<39)*(2*C+1)*o*F[1]+(1<<33));S[T]=B.log2((1+O(J))*(Fr(4096)/J+Fr(1,1<<26))+1);S['dr1_max_log2']=B.log2(q*(2*C+2)+q);return V(sL=K,z=F,e=W,D1=b,W=C,Fb=O,eps=Q[0],F_lo=O(J),npts=N(I),WR=S)
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]];P=Fr(11,16);y=1960
def DD(r,q,h,sb=1):c=q;a=r;b=a+h+sb;e=H(0,L(a,b-c));j=a-e;i=e*c+j*(2*b-e-a+1)//2;f=c-h;d=H(0,a-1);g=H(0,L(d,a-f));k=d-g;l=g*f+k*(2*a-g-d+1)//2;m=7*e;n=7*(3*a+H(0,b-c));o=7*(3*a+H(0,a-f));p=5*(b//2)+5+(b&1)+1+16*a+6*i+14*a+m+2+15*a+6*i+14*a+n+41+12*H(0,b-a)+6*H(0,b-c)+(8*a+10 if sb else 4*a+7 if h>0 else 6)+2+7*a+12*d+6*l+14*d+o+6;return 13+2*p+6*(a//2)+7+2*(a&1)
def Nl(b,a):return H(DD(b,a,A,1)for A in _c(a))
def AC(a,e,R2,pad,d=1024):
	B=d;D=[1]+[0]*B
	for M in A(e,12):
		N=P**(M-a);I=[];J=0
		while _A:
			K=H(Fr(0),Fr(J,2)-pad);L=K*K*N/R2
			if L>1:break
			I.append(R(L*B));J+=1
		F=[0]*(B+1)
		for G in I:
			if G==0:
				for C in A(B+1):F[C]+=D[C]
			else:
				for C in A(B+1-G):F[C+G]+=D[C]
		D=F
	return E(D)
def AI(e,a,d):B=1+e[K]+Fr(12,1<<38);C=e['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=a+Fr(1,1<<31);return E(AC(A,A+1,C,D,2048)for A in A(12)if d[A]<=0)
def f(e,a,d):B=1+e[K]+Fr(12,1<<38);C=e['sL']**2*(B+B/(1<<38)+Fr(11,4096));D=a+Fr(1,1<<31);return E(AC(B,E+1,C,D,1024)for B in A(12)if d[B]<=0 for E in A(B+1,12))
AD=99;X=R(2.**25.79)
def g(a):
	D=_9(1+a);F=[_9(Fr(1)/A7**A)for A in A(12)];B=[Fr(0)]*12
	for C in A(11,-1,-1):B[C]=D+Fr(1,2)+E(Fr(1,2)*B[A]*F[A-C]for A in A(C+1,12))
	G=Fr(1)/J5(t);return[B[A]*G for A in A(12)]
def h(a):
	G=a;D=6;B=[[Fr(G6[B][A])for A in A(D)]+[Fr(R(B==A))for A in A(D)]for B in A(D)]
	for C in A(D):
		L=next(A for A in A(C,D)if B[A][C]!=0);B[C],B[L]=B[L],B[C];T=B[C][C];B[C]=[A/T for A in B[C]]
		for F in A(D):
			if F!=C and B[F][C]:U=B[F][C];B[F]=[B[F][A]-U*B[C][A]for A in A(2*D)]
	M=H(B[A][D+A]for A in A(D));V=_9((1+G)*Fr(A6,1000)*M);W=_9(1+G);N=[_9(Fr(1)/A7**A)for A in A(12)];I=[Fr(0)]*12
	for J in A(11,-1,-1):I[J]=W+Fr(1,2)+E(Fr(1,2)*I[A]*N[A-J]for A in A(J+1,12))
	K=Fr(1)+G
	for O in A(1,12):
		P=Fr(0)
		for X in A(O):Q=E(Fr(1,2)*I[A]*N[A-X]for A in A(O,12));P+=Q*Q
		S=1+G+P
		if S>K:K=S
	Y=(_9(K)+_9(Fr(5,4)))*_9(Fr(A6,1000)*M);return V,Y
def i():
	C=D;L=_9(Fr(1)/t)+Fr(3,2);F={}
	for H in A(11,1,-1):F[H]=L+E((F[A]+1)/2 for A in A(H+1,12))
	I=(E(F.values())+1)/o
	for B in A(1,65):
		for J in(Fr(4),Fr(1<<38)):
			for G in(Fr(0),I):
				K=J*G*(B-1)-2*B*G+1+Fr((3*B+1)*(B-1),4)
				if C is D or K<C[0]:C=K,J,G,B
	return C+(I,)
A3=0;from pathlib import Path;A8=116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1;A9=87*(1<<56)+1,58*(1<<56)+1,27*(1<<56)+1;AA=173221,733621,890041,1193404,1935612,2780144;AF=A4(A+1 for A in AA)
def Kp(Y):
	def B(z):
		C=[[Fr(Y[B][A])-(Fr(z)if B==A else 0)for A in A(6)]for B in A(6)];E=0
		for B in A(6):
			D=C[B][B]
			if D==0:return-1
			if D<0:E+=1
			for F in A(B+1,6):
				H=C[F][B]/D
				for G in A(B,6):C[F][G]-=H*C[B][G]
		return E
	return W(0<=B(AA[A])<=A and B(AF[A])>=A+1 for A in A(6)),j(AA),j(AF)
AB={};NV=A4(ord(A)for A in':::;;;;<<<<===>>>>>>>???@@@AAAAAABBBCCCDDDDDDE');NU=A4(ord(A)for A in':;;;;;<<<<===>>>>>????@@@AAAABBBBBCCCCCDDEEEEE')
def _t(rows,a1,LB,x_ea,nA,nB,kA,tau1,a0=(),sc=2):
	q=a1;i=sc;a=nA;P=rows;C=kA;A1=A4((F(A),F(B))for(A,B)in a0);A2=A4(P),A4(q),LB,x_ea,a,nB,C,tau1,A1,i
	if A2 in AB:AX,AE=AB[A2];return AX,V(A=j(AE['A']),B=AE[_E])
	A3=N(P);b=[x_ea]+[A for(A,B)in A1];G=[B.floor(i*tau1)]+[B.floor(i*A)for(C,A)in A1];c=N(b);assert A3 and P[0][0]==LB and LB<=b[0]<=a<nB and W(b[A]<=b[A+1]and G[A]>=G[A+1]for A in A(c-1))and b[-1]<=a and W(P[A][1]==P[A+1][0]for A in A(A3-1))and P[-1][1]>=nB and N(q)==A3 and W(A>=0 for A in q);AF=[F(A).as_integer_ratio()for A in q];AG=H(A.bit_length()-1 for(B,A)in AF);d=[A<<AG-B.bit_length()+1 for(A,B)in AF];r=[{}for A in A(c)]
	for(O,(S,AH))in U(P):
		if S<a:
			k=0 if S<x_ea else B.floor(i*S);s=0
			for Q in A(1,c):
				if S>=b[Q]:s=Q
			if k not in r[s]or d[O]>r[s][k][0]:r[s][k]=d[O],O
	e=[]
	for AY in r:
		AI=[];AJ=-1
		for(k,(A5,O))in _d(AY.items()):
			if A5>AJ:AJ=A5;AI.append((k,A5,O))
		e.append(AI)
	def AZ(l,j,cap):
		g=cap;d=[[A for A in l[0]if A[0]<=g]]
		if not j:
			for h in A(1,C+1):d.append([A for A in l[h]if A[0]<=g])
			return d
		s=j[-1][0];t=j[0][0];u=[(A,B)for(A,B,C)in j];uk=[A for(A,B)in u];from bisect import bisect_right as _br
		for h in A(1,C+1):
			i=d[h-1];b=l[h]
			if not i:d.append([A for A in b if A[0]<=g]);continue
			B=i[-1][0]+s
			if b and b[-1][0]>B:B=b[-1][0]
			if B>g:B=g
			e=i[0][0]
			if b and b[0][0]<e:e=b[0][0]
			if e>B:d.append([]);continue
			f=[-1]*(B-e+1)
			for(c,a)in b:
				if c>B:break
				f[c-e]=a
			for(c,a)in i:
				if c>B:break
				k=c-e
				if a>f[k]:f[k]=a
				m=B-c
				if m<t:continue
				for(n,v)in(u if m>=s else u[:_br(uk,m)]):
					o=k+n;p=a+v
					if p>f[o]:f[o]=p
			q=[];r=-1;w=q.append
			for(c,a)in U(f,e):
				if a>r:r=a;w((c,a))
			d.append(q)
		return d
	def A6(n,h,cap):
		f=cap;d=[[A for A in n[0]if A[0]<=f]]
		if not h:
			for i in A(1,C+1):d.append([A for A in n[i]if A[0]<=f])
			return d
		t=h[-1][0];u=h[0][0];hk=[x[0]for x in h];from bisect import bisect_right as _br
		for i in A(1,C+1):
			l=d[i-1];g=n[i]
			if not l:d.append([A for A in g if A[0]<=f]);continue
			b=l[-1][0]+t
			if g and g[-1][0]>b:b=g[-1][0]
			if b>f:b=f
			e=[-1]*(b+1);j=[D]*(b+1)
			for(a,c,k)in g:
				if a>b:break
				e[a]=c;j[a]=k
			for(a,c,k)in l:
				if a>b:break
				if c>e[a]:e[a]=c;j[a]=k
				o=b-a
				if o<u:continue
				for(p,v,w)in(h if o>=t else h[:_br(hk,o)]):
					m=a+p;q=c+v
					if q>e[m]:e[m]=q;j[m]=k,w
			r=[];s=-1;x=r.append
			for(a,c)in U(e):
				if c>s:s=c;x((a,c,j[a]))
			d.append(r)
		return d
	A7=[[(0,0,D)]]+[[]for A in A(C)];Aa=[[(0,0)]]+[[]for A in A(C)];Ab=A6(A7,e[0],G[0]);t=[];AK=[]
	for u in Ab:
		f=[-1]*(G[0]+1);v=[D]*(G[0]+1);AL=-1;AM=D;l=0;Ac=N(u)
		for L in A(G[0]+1):
			if l<Ac and u[l][0]==L:AL=u[l][1];AM=u[l][2];l+=1
			f[L]=AL;v[L]=AM
		t.append(f);AK.append(v)
	w={0:(0,D)}
	for(O,(S,AH))in U(P):
		if AH>a and S<nB:
			J=B.floor(i*H(S,a))
			if J<=G[-1]and(J not in w or d[O]>w[J][0]):w[J]=d[O],O
	AN=[];AO=-1
	for(J,(T,A8))in _d(w.items()):
		if T>AO:AO=T;AN.append((J,(T,A8)))
	def x(i,wb,g):
		a=G[0]-wb
		if a<0:return-1
		b=-1
		for d in A(C+1):
			h=t[C-d]
			for(e,f)in i[d]:
				if e>a:break
				c=h[a-e]
				if c>=0 and f+g+c>b:b=f+g+c
		return b
	def A9(wb):
		B=Aa
		for C in A(c-1,0,-1):
			E=G[C]-wb
			if E<0:return D
			B=AZ(B,e[C],E)
		return B
	K=-1;X=0;g=0;m=D;AA=D;AP=-1;M=[(A,B,C)for(A,(B,C))in AN if A>0]
	if M:
		y,AC,Ad=M[-1];AP=y;z=A7;AQ=_A
		for Q in A(c-1,0,-1):
			AR=G[Q]-y
			if AR<0:AQ=_D;break
			z=A6(z,e[Q],AR)
		if AQ:
			AA=z;Y=G[0]-y
			if Y>=0:
				I=-1
				for h in A(C+1):
					f=t[C-h]
					for(L,n,_)in z[h]:
						if L>Y:break
						Z=f[Y-L]
						if Z>=0 and n+AC+Z>I:I=n+AC+Z
				if I>K:K,X,g,m=I,y,AC,Ad
		if N(M)>1:
			A0=A9(M[0][0])
			if A0 is not D:
				I=x(A0,M[0][0],M[0][1])
				if I>K:K,X,g,m=I,M[0][0],M[0][1],M[0][2]
				for(J,T,A8)in M[1:-1]:
					if x(A0,J,T)<=K:continue
					R=A9(J)
					if R is D:break
					A0=R;I=x(R,J,T)
					if I>K:K,X,g,m=I,J,T,A8
	Ae=H((A[-1][1]for A in e if A),default=0)
	if C*Ae>K:
		AS=A9(0)
		if AS is not D:
			I=x(AS,0,0)
			if I>K:K,X,g,m=I,0,0,D
	if X==AP and AA is not D:R=AA
	else:
		R=A7
		for Q in A(c-1,0,-1):R=A6(R,e[Q],G[Q]-X)
	Y=G[0]-X;o=-1;AT=AU=p=D
	for h in A(C+1):
		f=t[C-h];v=AK[C-h]
		for(L,n,Af)in R[h]:
			if L>Y:break
			Z=f[Y-L]
			if Z>=0 and n+g+Z>o:o=n+g+Z;AT=v[Y-L];AU=Af;p=m
	assert o==K
	def AV(a):
		A=[]
		while a is not D:A.append(a[1]);a=a[0]
		A.reverse();return A
	AD=AV(AT)+AV(AU);assert E(d[A]for A in AD)+(d[p]if p is not D else 0)==o;AW=Fr(o,1<<AG),V(A=AD,B=p);AB[A2]=AW;return AW[0],V(A=j(AD),B=p)
from array import array as _arr;import decimal as _dc;_DX=_dc.Context(prec=400000,Emin=-999999,Emax=999999);_DD=_dc.Decimal;aE={}
def Q(a,b,t=D,fl=0,lo=0,hi=D):
	P,Q=N(a),N(b);G=0
	while G<P and not a[G]:G+=1
	if G==P:return[]
	H=P-1
	while not a[H]:H-=1
	C=0
	while C<Q and not b[C]:C+=1
	if C==Q:return[]
	E=Q-1
	while not b[E]:E-=1
	I=H+E
	if t is not D:
		if t<=0:return[]
		if t-1<I:I=t-1
	if G+C>I:return[]
	H=L(H,I-C);E=L(E,I-G);u=0
	if H-G<E-C:a,b=b,a;G,H,C,E=C,E,G,H;u=1
	i=H-G+1;e=E-C+1;S=G+C
	if e>=700 and i>=700:
		assert not fl or L(i,e)<8192;w=int if fl else _e;n=(id(b),C,E,fl,1)if not u else(id(a),G,H,fl,1);c=aE.get(n);v=b if not u else a
		if c is D or c[0]is not v:
			g=b[C:E+1]if not u else a[G:H+1];j=max(g)
			if j>O and min(g)>=O:d=25-B.frexp(j)[1];f=B.ldexp(k,d);c=(v,d,_DD(('%019d'*e)%A4(map(w,map(f.__mul__,g)))))
			else:c=(v,0,D)
			if N(aE)>64:aE.clear()
			aE[n]=c
		h=a[G:H+1]if not u else b[C:E+1];l=max(h)
		if c[2]is not D and l>O and min(h)>=O:
			_,d,o=c;m=25-B.frexp(l)[1];q=B.ldexp(k,m);ps=str(_DX.multiply(_DD(('%019d'*i)%A4(map(w,map(q.__mul__,h)))),o));z=i+e-1;x=z*19
			if N(ps)<x:ps='0'*(x-N(ps))+ps
			elif N(ps)>x:ps=ps[-x:]
			r=L(I+1-S,z);s=B.ldexp(k-2.**-50 if fl else k,-m-d)
			if hi is not D:s0=lo if lo>S else S;s1=hi if hi<S+r else S+r;return([O]*(hi-lo))if s0>=s1 else(([O]*(s0-lo)if s0>lo else[])+[int(ps[j_:j_+19])*s for j_ in A((s0-S)*19,(s1-S)*19,19)]+([O]*(hi-s1)if hi>s1 else[]))
			M=[O]*(I+1);sb=ps[:r*19];M[S:S+r]=[int(sb[j_:j_+19])*s for j_ in A(0,N(sb),19)];return M
	if i>=(48 if fl else 16)and e>=(48 if fl else 16):
		assert not fl or L(i,e)<8192;w=int if fl else _e;n=(id(b),C,E,fl)if not u else(id(a),G,H,fl);c=aE.get(n);v=b if not u else a
		if c is D or c[0]is not v:
			g=b[C:E+1]if not u else a[G:H+1];j=max(g)
			if j>O and min(g)>=O:d=25-B.frexp(j)[1];f=B.ldexp(k,d);c=(v,d,int.from_bytes(_arr('Q',map(w,map(f.__mul__,g))),_b))
			else:c=(v,0,0)
			if N(aE)>64:aE.clear()
			aE[n]=c
		h=a[G:H+1]if not u else b[C:E+1];l=max(h)
		if c[2]and l>O and min(h)>=O:
			_,d,o=c;m=25-B.frexp(l)[1];q=B.ldexp(k,m);p=int.from_bytes(_arr('Q',map(w,map(q.__mul__,h))),_b)*o;r=L(I+1-S,i+e-1);s=B.ldexp(k-2.**-50 if fl else k,-m-d);y=memoryview(p.to_bytes((i+e)*8,_b)).cast('Q')
			if hi is not D:
				s0=lo if lo>S else S;s1=hi if hi<S+r else S+r
				if s0>=s1:return[O]*(hi-lo)
				return([O]*(s0-lo)if s0>lo else[])+list(map(s.__mul__,y[s0-S:s1-S]))+([O]*(hi-s1)if hi>s1 else[])
			M=[O]*(I+1);M[S:S+r]=map(s.__mul__,y[:r]);return M
	M=[O]*(I+1);R=b[C:E+1][::-1];W=e;V=L(I+1,G+E);T=L(I+1,H+C+1);U=B.sumprod
	for F in A(S,V):J=H if H<F-C else F-C;M[F]=U(a[G:J+1],R[E-(F-G):E-(F-J)+1])
	if V<T:M[V:T]=[U(a[K:K+W],R)for K in A(V-E,T-E)]
	for F in A(S if S>T else T,I+1):K=G if G>F-E else F-E;J=H if H<F-C else F-C;M[F]=U(a[K:J+1],R[E-(F-K):E-(F-J)+1])
	if hi is not D:
		if lo>=I+1:return[O]*(hi-lo)
		return M[lo:L(hi,I+1)]+([O]*(hi-(I+1))if hi>I+1 else[])
	return M
def Nb(b,n,l,kA,w,m,x,h,i=D):
	e=h;s=kA;J=w;H=(n-b)/J;R=[B.log1p(H/(b+A*H))for A in A(J)];f=[R[A]if A<m else O for A in A(J)];g=[R[A]if A>=l else O for A in A(J)];q=[m]+[A[0]for A in e]+[l];t=[x]+[A[1]for A in e];r=N(t)
	import operator as _op_
	def K(d,e,g):
		a=d.setdefault(e,[]);ng=N(g)
		if N(a)<ng:a.extend([O]*(ng-N(a)))
		a[:ng]=map(_op_.add,a[:ng],g)
	X,Y,j=q[r-1],q[r],t[r-1];Z=[R[A]if X<=A<Y else O for A in A(J)];o={}
	for D in(0,1):
		E=B.floor((j+1e-09-D*b)/H-D)
		if E<0:continue
		C=[k]if D==0 else g[:E+1]
		if C and any(C):K(o,(D,D),C)
		for G in A(1,s+1):
			c=D+G;E=B.floor((j+1e-09-c*b)/H-c)
			if E<0:break
			C=[A/G for A in Q(C,Z,E+1)]
			if not C or not any(C):break
			K(o,(c,D),C)
	for u in A(r-2,-1,-1):
		X,Y,j=q[u],q[u+1],t[u];Z=[R[A]if X<=A<Y else O for A in A(J)];v={}
		for((a,D),p)in o.items():
			E=B.floor((j+1e-09-a*b)/H-a)
			if E<0:continue
			C=p[:E+1]
			if C and any(C):K(v,(a,D),C)
			for G in A(1,s+D-a+1):
				c=a+G;E=B.floor((j+1e-09-c*b)/H-c)
				if E<0:break
				C=[A/G for A in Q(C,Z,E+1)]
				if not C or not any(C):break
				K(v,(c,D),C)
		o=v
	d={};y=any(f)
	for((a,D),p)in o.items():
		if any(p):
			K(d,a,p)
			if y:
				C=p
				for G in A(1,s+D-a+1):
					C=[A/G for A in Q(C,f)]
					if not C or not any(C):break
					K(d,a+G,C)
	return d,H
def Oj(a,d,c,h,i,e,g,f):
	D=a;E={0:k};J=[B.log1p(d/(D+A*d))*1.0001 if h<=A<i else O for A in A(c)];C=[k];s=sum(J)
	for F in A(1,R(e//g)+2):
		H=R((e-F*D)/d)+1
		if H<=0:break
		C=[A/F for A in Q(C,J,H+1)]
		if not C or(max(C)<=1e-18 and s<=F):break
		for(K,I)in U(C):
			if I>1e-18:
				G=R(B.floor(F*D+K*d))&~7
				if G<=e:E[G]=E.get(G,O)+I
	return j(E.items())
def AL(p):import stor_bound as A;return A._s(p)
def A1(i,r,m):import stor_bound as A;return A._r(i,r,m,ps=4,r0=None,mx=500000)[:3]
def JH(a2,a0,a1):
	import desc_w2 as AA;AQ='phi_dag_one';AR='w_dag_one';r='c_det_one_wc';s=a0;t='phi_dag_one_wc';u='w_dag_one_wc';I=a2;from itertools import combinations_with_replacement as Af;c=I['boot_knap'];AS=c['params'];S=[A4(A)for A in c['rows']];AB,AT,d,_=AA.I5(s['boot']);AU,h=AA.IU(s['ea']);AV=s['plan59'];T=6e1;v=(AB-T)/96.;i=T+AU*v;Z=T+AT*v;U=F(AB);AW=AS==V(LB=T,x_ea=i,nA=Z,nB=U,kA=d,tau=h)and I['lb']==T;AX=S==_d((A[0],A[1])for A in AV if A[2]=='g'and A[0]>=T)and S[0][0]==T and W(S[A][1]==S[A+1][0]for A in A(N(S)-1))and S[-1][1]>=U;k=lambda vs,lm:H([B for((A,C),B)in zip(S,vs)if A<lm-1e-09]+[_B]);w=lambda vs:d*k(vs,Z)+k(vs,U);x,y,AC=c['w_vals'],c['phi_vals'],c['c_vals'];AY=abs(I[u]-w(x)-I.get('bbw',_B))<=1e-12*H(_C,I[u])and abs(I[t]-w(y)-I.get('bbp',_B))<=1e-12*H(_C,I[t])and abs(I[r]-w(AC)-I.get('bbc',_B))<=1e-12*H(_C,I[r])
	def g(m,o,q,f,p,g,h,e,i,d,gs=(),sc=2):
		b=g;c=o;a=(lambda z:B.floor(sc*z))if d else F;j=[m[A]for A in c['A']];A=m[c[_E]]if c[_E]is not D else D;l=N(j)<=e and W(A<b for(A,B)in j)and(A is D or A[1]>b and A[0]<h)and E(0 if A<p else a(A)for(A,B)in j)+(a(H(A[0],b))if A else 0)<=a(i)
		for(k,n)in gs:l&=E(0 if A<k else a(A)for(A,B)in j)+(0 if not A or H(A[0],b)<k else a(H(A[0],b)))<=a(n)
		return l and E(Fr(q[A])for A in c['A'])+(Fr(q[c[_E]])if A else 0)==f
	def a(l,t,r,o,p,k,q,n,gs=()):
		M=o;T=[Fr(A)for A in t];I=1
		for h in T:I=I*h.denominator//B.gcd(I,h.denominator)
		i=[R(A*I)for A in T];O=(lambda z:B.floor(2*z))if n else F;X=lambda a,lo:0 if a<lo else O(a);P=[r]+[A for(A,B)in gs];Q=[O(q)]+[O(A)for(B,A)in gs];C=N(P);g={}
		for((J,s),e)in zip(l,i):
			if J<M:
				D=A4(X(J,A)for A in P)
				if D not in g or e>g[D]:g[D]=e
		S=_d(g.items());G={}
		for((J,m),e)in zip(l,i):
			if m>M and J<p:
				D=A4(X(H(J,M),A)for A in P)
				if D not in G or e>G[D]:G[D]=e
		G[A4([0]*C)]=H(G.get(A4([0]*C),0),0);Y=j(G.items());E=0;Z=N(S)
		if C==1:
			a=Q[0];f=[(A[0],B)for(A,B)in S];b=[(A[0],B)for(A,B)in Y];b.sort()
			def c(m,j,d,e):
				nonlocal E
				for(k,g)in b:
					if d+k>a:break
					if e+g>E:E=e+g
				if j==0:return
				for h in A(m,Z):
					i,l=f[h]
					if d+i>a:break
					c(h,j-1,d+i,e+l)
			c(0,k,0,0)
		else:
			def d(g,e,sm,a):
				nonlocal E
				for(G,b)in Y:
					if a+b>E and W(sm[A]+G[A]<=Q[A]for A in A(C)):E=a+b
				if e==0:return
				for c in A(g,Z):
					H,f=S[c];F=[sm[A]+H[A]for A in A(C)]
					if W(F[A]<=Q[A]for A in A(C)):d(c,e-1,F,a+f)
			d(0,k,[0]*C,0)
		return Fr(E,I)
	z=a1(T,v);AD=AE=AF=_A;AG={}
	for(AZ,l,AH,A0,A1)in(('w',x,I[AR],I[u],I.get('bbw',_B)),('phi',y,I[AQ],I[t],I.get('bbp',_B)),('c_det',AC,I['c_det_one'],I[r],I.get('bbc',_B))):AI=c.get('sc',2);G,b=_t(S,l,T,i,Z,U,d,h,z,sc=AI);A2=F(G);Aa=B.nextafter(A2,B.inf)if Fr(A2)<G else A2;AD&=abs(AH-((L(Aa,A0-A1)if c['on']else A0-A1)+A1))<=1e-12*H(_C,abs(AH));AE&=g(S,b,l,G,i,Z,U,d,h,_A,z,AI);AF&=G<=Fr(d)*Fr(k(l,Z))+Fr(k(l,U));AG[AZ]=V(bound=F(G),ratio=F(G)/A0)
	A3=[A for A in A(N(S))if S[A][0]>=160];AJ=[S[A]for A in A3];X=[(5*A,5*A+5)for A in A(7)];e=[4.,2e1,7.,3e1,1e2,3.,4e1];Ab=[(AJ,[x[A]for A in A3],160.5,Z,U,4,660),(AJ,[y[A]for A in A3],160.5,Z,U,4,580),(X,[4.,_C,7.,2.,9.,3.,6.],3.,18.,3e1,3,41),(X,[4.,_C,7.,5e1,9.,3.,6.],3.,18.,3e1,3,41),(X,e,5.,2e1,3e1,3,41),(X,e,5.,2e1,3e1,3,33),(X,[.25]*7,3.,18.,3e1,3,41)];A5=A6=AK=_A
	for(M,P,K,C,J,O,Q)in Ab:G,b=_t(M,P,M[0][0],K,C,J,O,Q);A5&=G==a(M,P,K,C,J,O,Q,_A)and G>=a(M,P,K,C,J,O,Q,_D);A6&=g(M,b,P,G,K,C,J,O,Q,_A);AK&=G<_t(M,P,M[0][0],K,C,J,O,O*C+J)[0]or P[0]==.25
	for m in(((1e1,33.),(15.,25.)),((12.,35.),(18.,22.)),((15.,2e1),),((7.,38.),(1e1,33.),(13.,28.),(16.,22.),(19.,18.))):G,b=_t(X,e,_B,5.,2e1,3e1,3,41,m);A5&=G==a(X,e,5.,2e1,3e1,3,41,_A,m)and G>=a(X,e,5.,2e1,3e1,3,41,_D,m);A6&=g(X,b,e,G,5.,2e1,3e1,3,41,_A,m)
	n=48;A7=[20261126]
	def Y(n):A7[0]=A7[0]*0x5851f42d4c957f2d+0x14057b7ef767814f&(1<<64)-1;return(A7[0]>>33)%n
	def A8(d,b,c,q):
		A=[A for A in d if b<=A<=c]
		if A and Y(2):return A[Y(N(A))]
		a=B.ceil(b*q);return(a+Y(B.floor(c*q)-a+1))/q
	o=_A;AL=AM=AN=0
	for Ac in A(n):
		AO=[1+Y(4)for A in A(5+Y(4))];A9=[0]
		for Ad in AO:A9.append(A9[-1]+Ad)
		f=[A/2. for A in A9];M=[(f[A],f[A+1])for A in A(N(AO))];AP=f[-1];J=A8(f,AP/2.+.5,AP,2);C=A8(f,.5,J-.5,2);K=A8(f,_B,C,4);O=1+Y(3);Q=(1+Y(R(O*C+J)))/2.;P=[(Y(9)if Y(5)else 0)/4. for A in M];G,b=_t(M,P,_B,K,C,J,O,Q);o&=G==a(M,P,K,C,J,O,Q,_A)and G>=a(M,P,K,C,J,O,Q,_D)and g(M,b,P,G,K,C,J,O,Q,_A);AL+=G<_t(M,P,_B,K,C,J,O,O*C+J)[0];AM+=b[_E]is not D;AN+=any(A%1!=0 for A in(K,C,J,Q))
		if Ac<16 and C-K>=2.:p=A4((K+(A+1)*(C-K)/5.,Q*(_C-.12*(A+1)))for A in A(4));q,Ae=_t(M,P,_B,K,C,J,O,Q,p);o&=q==a(M,P,K,C,J,O,Q,_A,p)and q>=a(M,P,K,C,J,O,Q,_D,p)and g(M,Ae,P,q,K,C,J,O,Q,_A,p)and q<=G
	o&=AL>=n//3 and AM>=n//4 and AN>=n//4;return V(ok=bool(AW and AX and AY and AD and AE and AF and A5 and A6 and AK and o),bounds=AG,tau=h,kA=d,x_ea=i,nA=Z,nB=U,n_gates=1+N(z))
DB={};aF={};DC={}
def KU(mx=13689):
	A=mx
	if A<13689:F,G,H=KU(13689);return F[:A+1],G[:A+1],H[:A+1]
	if A in DB:return DB[A]
	import math as N;B=32;C=(1<<B*(A+1))-1;D=1
	for O in _c(1,N.isqrt(A)+1):D+=2<<B*O*O
	from itertools import accumulate as _a;E=D*D&C;I=E*D&C;P=I*E&C;X=I*I&C;b=(A+1)*4;m=lambda y:memoryview(y.to_bytes(b,_b)).cast('I');F=list(m(X));G=list(_a(F));H=list(_a(m(P)));DB[A]=F,G,H;return DB[A]
def _kdc(A=13689):
	if A in DC:return DC[A]
	import math as N;B=32;C=(1<<B*(A+1))-1;D=1
	for O in _c(1,N.isqrt(A)+1):D+=2<<B*O*O
	from itertools import accumulate as _a;E=D*D&C;I=E*D&C;W=E*E&C;P=I*E&C;b=(A+1)*4;m=lambda y:memoryview(y.to_bytes(b,_b)).cast('I');q=N.isqrt(A)+1;DC[A]=[[y[M*M]for M in _c(q)]for Y in(1,D,E,I,W,P)for y in(list(_a(m(Y))),)];return DC[A]
def DF(full=_D):
	Q,R,G=KU();I=13689;K=G[3364]==3455925421 and G[I]==115410536595 and G[0]==1 and G[1]==11 and G[2]==51
	if not full:return V(ok=bool(K),mode='anchors')
	D=[[0]*(I+1)for A in A(7)];D[0][0]=1
	for C in A(I+1):D[1][C]=(1 if C==0 else 2)if B.isqrt(C)**2==C else 0
	for J in A(2,7):
		M,S=D[J-1],D[J]
		for C in A(I+1):S[C]=M[C]+2*E(M[C-A*A]for A in A(1,B.isqrt(C)+1))
	L=[]
	for J in A(7):
		N=0;O=[]
		for C in A(I+1):N+=D[J][C];O.append(N)
		L.append(O)
	for C in A(I+1):K&=Q[C]==D[6][C]and R[C]==L[6][C]and G[C]==L[5][C]
	for F in A(118):
		for J in A(6):K&=_kdc(I)[J][F]==L[J][F*F]
	T,U=H(D[5]),H(D[6]);K&=T<1<<32 and U<1<<32;from itertools import product as W;P=[0]*17
	for X in W(A(-4,5),repeat=5):
		C=E(A*A for A in X)
		if C<=16:P[C]+=1
	for F in A(5):K&=E(P[:F*F+1])==G[F*F]
	return V(ok=bool(K),mode='independent-convolution-and-brute-force')
def DG():
	Y,a,M=KU();U=_kdc(13689);O=_A;I=W=P=X=0;J=Q=1
	for C in A(2,118):
		D=C*C;F=_d({R(G(D*(A+1)/64))for A in A(64)})
		if F[-1]!=D:F.append(D)
		B=2*E(M[A]for A in F)+2*M[D];H=2*(N(F)+1)*E(U[A][C]for A in A(6));S=2*(N(F)+1);T=16*(D+1)+64;K=32*S+24*(H-S)+48*(H-B)+80*B+T+DH;L=448*B;O&=B>0 and H>=B and 12+7*D+4*C<=T and K<=L
		if K*J>I*L:I,J,W=K,L,C
		if H*Q>P*B:P,Q,X=H,B,C
	return V(ok=bool(O),lhs=I,rhs=J)
_0=448;DH=4096
def DJ():return V(ok=_A,mode='d1_enum_w4_superseded')
def Js(e,d,a,b,sc,f,k,n,m,l,i,h,K=64):
	import math as C,model_bn254_v6 as X;G=48 if getattr(X,'_bb',False)else _0;H=e,d,b,sc,f,k,m,l,i,K,G
	if H in aF:return aF[H]
	Y,O,I=KU();A=e*e;P=.21875+148./(.7087*e)if k else n;Z=2.*C.log(d/8.)*b+sc+f+P;D=_d({int(_e(A*(B+1)/K))for B in _c(K)})
	if D[-1]!=A:D.append(A)
	Q=-1;R=S=0
	for E in D:R+=sum(Y[A]for A in _c(A-E,A-Q))*O[E];S+=2*I[E];Q=E
	J=.5*R/a;L=O[A];T=.5*L+_C;F=Z,8,_C,_B,0
	for B in _c(12,40):
		if B>=d:break
		U=2.*2.**h(B);V=2.52*2.**(2*B)/(2.*B*C.log(2.));M=8.*L*U+16.*V
		if M>2.**90:continue
		N=max(1,C.ceil(M/2.**58))
		if N>1<<27:continue
		W=(2.*C.log(B/8.)+.01)*(J*i*1.004)+2.*C.log(d/B)*b+J*(sc+f)+P+(U*(2.*m*L+G*(S+I[A])+(l+16.)*T+G*I[A])+16.*(len(D)+1)*V+128.*N*T)/a
		if W<F[0]:F=W,B,J,C.log2(M),N
	aF[H]=F;return F
def Ll(M,D_,a0=_D):
	I=a0;import math as k;D=D_;U={int(A):B for(A,B)in M.load_data()[_I]['cells'].items()};l,m,A1=KU();n=DF(full=not I);o=DG();p=dict(ok=True,mode='deferred-full-only')if I else DJ();V=_A;L=_B;N=0;q={}
	for B in(2,10,35,58,67,80,103,117)if I else _c(2,118):
		A=B*B;V&=(sum(l[B]*m[A-B]for B in _c(A+1))-1)//2==U[B];r,s,t,W,u=Js(B,59.,U[B],D.SIEVE_HIT,D.SCAN,D.ZERO,D.BOUND_CELL_Q2_ON,24.,M.Gr,M.Jf,M.Il,D.DA);L=max(L,W);N=max(N,u)
		if B in(35,58,67,80,103,117):q[str(B)]=dict(cost=_e(r,3),p1=s,ov=_e(t,4),stor_log2=_e(W,2))
	def v(e):
		B=[]
		def C(i,b,d):
			if i==6:B.append((e-b,tuple(d)));return
			c=k.isqrt(b)
			for a in _c(-c,c+1):C(i+1,b-a*a,d+[a])
		C(0,e,[]);return B
	X=lambda v:next((A>0 for A in v if A),_D);Y=_A;w=0;Z=(0,)*6
	for(a,x)in()if I else((2,(4,)),(3,(4,8))):
		A=a*a;O=v(A);b=[(A,B)for(A,B)in O if A>0 and X(B)];c=[A for(B,A)in O if B>0 and X(A)]
		for(E,d)in((257,(1,3,5,7,11,13,17,19,23,29,31,37)),(263,(0,0,0,0,0,0,2,5,7,11,13,17)),(509,(11,22,33,44,55,66,77,88,99,111,123,135))):
			e,P=d[:6],d[6:];Q={(Z,A)for A in c if sum(A*B for(A,B)in zip(P,A))%E==0};J=_d((B,A,sum(A*B for(A,B)in zip(P,A))%E)for(B,A)in O)
			for(K,F)in b:
				y=-sum(A*B for(A,B)in zip(e,F))%E
				for(G,H,R)in J:
					if G>A-K:break
					if R==y:Q.add((F,H))
			for f in x:
				S=_d({int(_e(A*(B+1)/f))for B in _c(f)})
				if S[-1]!=A:S.append(A)
				g={(Z,A)for A in c if sum(A*B for(A,B)in zip(P,A))%E==0};h=0;i=-1;j={};C=0;z=len(J)
				for T in S:
					while C<z and J[C][0]<=T:G,H,R=J[C];j.setdefault(R,[]).append((C,G,H));C+=1
					for(K,F)in b:
						if A-T<=K<=A-i-1:
							for(A0,G,H)in j.get(-sum(A*B for(A,B)in zip(e,F))%E,()):
								h+=A0>=C
								if K+G<=A:g.add((F,H))
					i=T
				Y&=Q==g and h==0;w+=len(Q)
	return dict(ok=bool(V and Y and n[_K]and o[_K]and p[_K]and L<=8e1 and N<1<<27),mode=_J)
def aGs(n):
	if n<2:return bytearray()
	s=bytearray(b'\x01')*((n-1)//2);b=N(s)
	for i in A(3,R(n**.5)+1,2):
		if s[i//2-1]:a=(i*i)//2-1;s[a::i]=bytearray((b-a+i-1)//i)
	return s
def aG(n):
	if n<2:return[]
	return[2]+[2*i+3 for i,v in U(aGs(n))if v]
def _siv(Pc,M,lgs):
	import itertools as _it,operator as _op,bisect as _bs;from decimal import Decimal as D,localcontext as LC,ROUND_FLOOR as RF,ROUND_CEILING as RC
	def _r(b,fn):
		with LC()as a:a.prec=50;a.rounding=b;return fn()
	z=D('1e-44');m=_r(RC,lambda:D(2).ln()+z);n=_r(RF,lambda:D(2).ln()-z);c=B.log;i=B.floor;o=B.isqrt(Pc);q=D(af);r=1e-11*M;s=c(2);st=[]
	for t in lgs:
		S=D(str(t));u=S*n;yh=S*m;I=1./F(yh);st.append(([0.]*(R(B.ceil(c(H(2,Pc))/F(u)*M))+4),yh,I,M*I))
	g=2
	while g<=Pc:
		h=c(g)
		for e,_,I,_ in st:e[H(1,R(i((h*I-1e-11)*M)))]+=s*I/g
		g*=2
	sp_=aG(o)[1:]if o>=3 else[]
	for p in sp_:
		Y=c(p);g=p
		while g<=Pc:
			h=c(g)
			for e,_,I,_ in st:e[H(1,R(i((h*I-1e-11)*M)))]+=Y*I/g
			g*=p
	d=H(o+1,3)
	if d%2==0:d+=1
	if d<=Pc:
		bl=_bs.bisect_left;td=_op.truediv;ex=B.exp;O=131072;z0=bytes(O);V=0;K=bytearray(b'\x01')*1155
		for p in(3,5,7,11):K[(p-1)>>1::p]=z0[:(1155-((p-1)>>1)+p-1)//p]
		K=bytes(K)*((O+2310)//1155);P=[p for p in sp_ if p>11]
		while d<=Pc:
			y=L(Pc,d+2*O-2);T=(y-d)//2+1;X=((d-1)>>1)%1155;W=bytearray(K[X:X+T])
			for p in P:
				v=p*p
				if v>y:break
				if v<d:
					U=d%p;v=d if U==0 else d+(p-U)
					if v%2==0:v+=p
				if v<=y:Q=(v-d)>>1;W[Q::p]=z0[:(T-Q+p-1)//p]
			G=j(_it.compress(A(d,y+1,2),W));f=N(G)
			if f:
				C=j(map(c,G));Z=j(map(td,C,G))
				for e,yh,I,w in st:
					kl=R(C[0]*w-r);kh=R(C[-1]*w-r);J=0
					for k in A(kl,kh+1):
						l=bl(G,ex((k+1+r)/w),J,f)
						while l<f and R(C[l]*w-r)<=k:l+=1
						while l>J and R(C[l-1]*w-r)>k:l-=1
						if l>J:e[k]+=E(Z[J:l])*I
						J=l
					V+=1
					if V%15==1:p=G[f>>1];assert D(repr(Z[f>>1]*I))*q<=_r(RF,lambda:(D(p).ln()-z)/(D(p)*yh))
			d=y+2
	return A4((x[0],)for x in st)
def _h_b(lnz):
	a=1./lnz;s=0.;b=a
	for m in A(7):s+=b;b*=(m+1)*a
	return s-1e-10,s+b/(1.-16.*a)+1e-10
def _u12_s(yl,yh,M,Km=256,Bb=32):
	f=156.;d=[0.]+[B.log(k)for k in A(1,Km+2)];o=[0.]*(2*M+1);g=1./M;r=f/(yl**4)
	for h in A(M+1,2*M+1,Bb):
		m=L(2*M,h+Bb-1);l=(h-1)*g*yl;y=m*g*yh;n=l-yh;K=1 if n<=0. else L(Km,H(1,R(B.exp(L(20.,n))*(1.-1e-12))));w=0.
		if K>1:
			c=l-d[K];i=y-d[K];D=_h_b(i)[0];p=f/(c**4);x=q=0.
			for k in A(1,K):b=l-d[k];s=_h_b(b)[1];z=f/(b**4);x+=s/k;q+=(z/b+1e-10+p*(s-1./(y-d[k])))/k
			w=x-(K-1)*D/K+q+(K-1)*(p/c+1e-10)/K
		t=d[K]
		for a in A(h,m+1):
			j=a*g*yh-t;v=w
			if j>yl:u=B.log(j/yl);e=H(yl,(a-1)*g*yl-t);C=f/(e**4);v+=u+C/e+r/yl+r*(u+1./yl-1./j)
			o[a]=H(0.,(1.-v-1e-12)*(1.-1e-12))
	for a in A(M+2,2*M+1):
		if o[a]>o[a-1]:o[a]=o[a-1]
	return o
def thm_a1_tele(lg,um=7.15,M=18000,P0=50000000,pr=D,nb=6,Bb=2,cb='0.94',u12=_D):
	import operator as _op;from decimal import Decimal as D_,localcontext as LC,ROUND_FLOOR as RF,ROUND_CEILING as RC;O=D_(1);a4=D_(str(lg));h=O/D_(M);i=R(G(um*M));ac=B.exp;z=D_('1e-44')
	def _r(b,fn):
		with LC()as a:a.prec=50;a.rounding=b;return fn()
	def fd(x):
		v=F(x)
		while D_(v)>x:v=B.nextafter(v,-B.inf)
		return v
	def fu(x):
		v=F(x)
		while D_(v)<x:v=B.nextafter(v,B.inf)
		return v
	ll=_r(RF,lambda:D_(2).ln()-z);yl=a4*ll;at=_r(RC,lambda:D_(2).ln()+z);yh=a4*at;l9=_r(RF,lambda:D_(10**19).ln()-z);assert _r(RF,lambda:h<ll/yh);a3=2.**F(a4);Pc=L(P0,R(a3))
	if Pc%2==1 and Pc<R(a3):Pc+=1
	a6=D_(af);a5=pr[0]if isinstance(pr,A4)else _siv(Pc,M,(lg,))[0][0];a0=[(m,fd(D_(repr(w))*a6))for m,w in U(a5)if w>0.];an,P=a0[0][0],a0[-1][0];wb={}
	for m,w in a0:kb=m//Bb;wb[kb]=wb.get(kb,0.)+w
	cb_=[];kc=an//Bb;Pb=P//Bb
	while kc<=Pb:
		W=L(Pb,kc*2-1,kc+4095);sp=W-kc+1;ys=[wb.get(kc+r,0.)for r in A(sp)]
		if H(ys)>0.:
			nz=[(r*Bb,w)for r,w in U(ys,kc)if w>0.]
			cb_.append((kc,W,sp,ys,nz if N(nz)<=32 else D))
		kc=W+1
	assert cb_ and H(x[2]for x in cb_)<8192;a5=a0=D;C=1.-1e-13;o=1.+1e-13;W_=1./M;al=F(yl);aH=F(yh);c=P+16;d=[0.]*(c+i+1);g=[0.]*(i+1);X=[0.]*(M+1);V=Bb+1
	for j_ in A(1,M+1):
		V_=ac(j_*W_*al)*(1.-1e-12)
		if V_>=1.:fi=R(V_);X[j_]=H(1.-1./V_,fi/(fi+1.))*(1.-1e-12)
	for j_ in A(0,M+1,H(1,M//64)):
		tl=_r(RF,lambda:(D_(j_)*h*yl).exp()-z)
		if tl>=O:fi=R(tl);assert X[j_]<=fd(_r(RF,lambda:H(O-O/tl,D_(fi)/D_(fi+1))))
	j=[0.]*(i+1);j[0]=1.;j[1:M+1]=X[:M];t=[]
	if Pc<R(a3):
		Y=_r(RC,lambda:R((((D_(Pc).ln()+z)/yl)*D_(M)).to_integral_value(rounding=RC)));m9=L(M,_r(RF,lambda:R(((l9/yh)*D_(M)).to_integral_value(rounding=RF))))
		if Y<m9:
			ao=m9-Y;ps=[Y]
			for a9 in A(1,nb):
				u=R(ao/(2.**(nb-a9)))
				if u>0 and Y+u>ps[-1]and Y+u<m9:ps.append(Y+u)
			ps.append(m9)
			for ma,mb in zip(ps,ps[1:]):
				if ma>=mb:continue
				tl=_r(RF,lambda:(D_(ma)*h*yl).exp()-z);assert tl>=D_(1423)and _r(RC,lambda:D_(mb)*h*yh)<=l9;A_=_r(RC,lambda:D_(cb)/_r(RF,lambda:tl.sqrt()));t.append((ma,mb,H(0.,fd(O-A_)),fu(A_/yl)))
		if m9<M:A_=_r(RC,lambda:D_('151.3')/_r(RF,lambda:(D_(m9)*h*yl)**4));t.append((m9,M,H(0.,fd(O-A_)),fu(A_/yl)))
	U_=fd(O/D_(M));S=T_=0.;y=[0.]*(2*M+V+8)if not u12 else D
	for j_ in A(1,M+1):
		v=0. if j_<=V else X[j_-V];p=c+j_;d[p]=v;S+=v;g[j_]=S
		if y is not D:T_+=abs(v-d[p-1]);y[j_]=T_
	sa=2*M+1 if u12 else M+1
	if u12:
		assert al>=40.;us=_u12_s(al,aH,M)
		for a in A(M+1,2*M+1):v=us[a];j[a]=v;dv=v if a-V>=M else L(X[a-V],v);d[c+a]=dv;S+=dv;g[a]=S
		del us
	ab=R(G(.25*M));aF=fd(_r(RF,lambda:(O-_r(RC,lambda:(-(D_('0.25')*yl)).exp()+z))/yh));ag=M+V+2+(t[-1][1]if t else 0);gd=H(1e-11,(i+16)*2**-51);n=[0.]*(i+2);_x=[sa]*N(cb_);nx=sa;l=_op.add;s=1.-gd;Wo=W_*o;fq=aF*C;f=j[sa-1];j1=[(ma,mb,om*U_*(1.-1e-14),el*o*(1.+1e-14),c-ma,c-mb)for ma,mb,om,el in t];e0=(t[0][3]*o*(1.+1e-14),c-t[0][0])if t else(0.,0);eN=(t[-1][3]*o*(1.+1e-14),c-t[-1][1])if t else(0.,0);u7=(N(j1)==7)
	if u7:(av,mb0,aV,aU,cm0,cn0),(aw,mb1,aW,aG,ah,cn1),(ax,mb2,aX,aI,ak,cn2),(ay,mb3,aY,aJ,am,cn3),(az,mb4,aZ,aK,ap,cn4),(aA,mb5,b0,aL,aq,cn5),(aB,aC,b1,aM,ar,au)=j1;aN,aO,aP,aQ,aR,aS,aT=aU-aG,aG-aI,aI-aJ,aJ-aK,aK-aL,aL-aM,aM+eN[0]
	a=sa
	while a<=i:
		if a==nx:
			for _i,(kc,W,sp,ys,nz)in U(cb_):
				if _x[_i]==a:
					q=L(kc*Bb,i+1-a)
					if nz is not D:
						for aD,w_ in nz:j0=c+a-aD;n[a:a+q]=map(l,n[a:a+q],map(w_.__mul__,d[j0:j0+q]))
					elif Bb==1:
						pv=Q(d[c+a-W:c+a-W+q+sp-1],ys,fl=1,lo=sp-1,hi=sp-1+q)
						if pv:n[a:a+q]=map(l,n[a:a+q],pv)
					else:
						for r in A(Bb):
							fo=(r-c-a)%Bb
							if fo<q:
								f0=a+fo;Sb=(q-fo+Bb-1)//Bb;j0=c+f0-W*Bb;pv=Q(d[j0:j0+(Sb+sp-1)*Bb:Bb],ys,fl=1,lo=sp-1,hi=sp-1+Sb)
								if pv:n[f0:f0+Sb*Bb:Bb]=map(l,n[f0:f0+Sb*Bb:Bb],pv)
					_x[_i]=a+kc*Bb
			nx=L(_x)
		if u7 and a>=ag:
			e=nx if nx<=i+1 else i+1
			for a_,aE,g0,g1,g2,g3,g4,g5,g6,g7,d1,d2,d3,d4,d5,d6,d7 in zip(A(a,e),n[a:e],g[a-av:e-av],g[a-aw:e-aw],g[a-ax:e-ax],g[a-ay:e-ay],g[a-az:e-az],g[a-aA:e-aA],g[a-aB:e-aB],g[a-aC:e-aC],d[a+ah:e+ah],d[a+ak:e+ak],d[a+am:e+am],d[a+ap:e+ap],d[a+aq:e+aq],d[a+ar:e+ar],d[a+au:e+au]):
				Z=aV*(g0*s-g1)+aW*(g1*s-g2)+aX*(g2*s-g3)+aY*(g3*s-g4)+aZ*(g4*s-g5)+b0*(g5*s-g6)+b1*(g6*s-g7)-(aN*d1+aO*d2+aP*d3+aQ*d4+aR*d5+aS*d6+aT*d7)
				I=(aE+Z if Z>0. else aE)*C;K=a_*Wo;J=I/(K-aF);T=(J if J<=f else(I+fq*f)/K)*C;v=T if T<=f else f;j[a_]=f=v;d[c+a_]=v;S+=v;g[a_]=S
			a=e;continue
		aE=n[a];Z=0.
		if a>=ag:
			if j1:
				er=e0[0]*d[a+e0[1]]+eN[0]*d[a+eN[1]]
				for ma,mb,z_,p_,cm,cn in j1:
					Ev=g[a-ma]*s-g[a-mb]
					if Ev>0.:Z+=z_*Ev
					er+=p_*(d[a+cn]-d[a+cm])
				Z-=er
				if Z<0.:Z=0.
			I=(aE+Z)*C;K=a*Wo;J=I/(K-aF);T=(J if J<=f else(I+fq*f)/K)*C;v=T if T<=f else f;j[a]=f=v;d[c+a]=v;S+=v;g[a]=S
		else:
			if j1:
				er=e0[0]*d[a+e0[1]]+eN[0]*d[a+eN[1]]
				for ma,mb,z_,p_,cm,cn in j1:
					Ev=g[a-ma]*s-g[a-mb]
					if Ev>0.:Z+=z_*Ev
					if y is not D:er+=p_*((y[a-ma]-y[a-mb])*(1.+gd)+y[a-ma]*gd)
					else:er+=p_*E(abs(d[c+k]-d[c+k-1])for k in A(a-mb+1,a-ma+1))
				Z-=er
				if Z<0.:Z=0.
			I=(aE+Z)*C;a2=a-1
			if a2>=ab:X_=a2-ab;a1=aF
			else:X_=1;a1=H(0.,((1.-ac(-a2*W_*al)*(1.+1e-12))/aH)*(1.-1e-12))
			a7=L(j[X_],j[a-1])if X_<=M else j[a-1];K=a*Wo;J=I/(K-a1);T=(J if J<=a7 else(I+a1*a7*C)/K)*C;j[a]=f=T if T<=j[a-1]else j[a-1];v=j[a]if a-V>=M else L(X[a-V],j[a]);d[c+a]=v;S+=v;g[a]=S
			if y is not D and a<ag:T_+=abs(v-d[c+a-1]);y[a]=T_
		a+=1
	_t=(sa+i)//2;_q=E(wb[k]*d[c+_t-k*Bb]for k in wb);assert n[_t]<=_q*(1.+1e-12)and n[_t]>=_q*(1.-1e-5)
	del d,g,n,y,X;return _arr('d',map((1.-1e-12).__mul__,j))
def thm_a1_lb(lg,um=7.15,M=18000,P0=20000000,pr=D,nb=4,Bb=2):return thm_a1_tele(lg,um,M,P0,pr,nb,Bb,'1.95',_D)
Fo={};HF=0;Ho=8000;_Hck=D;_PW=D;_P0=20000000;_BB=2;_NB=4;W29_TA1_13K_ON=_A;W52_CDQ_TELE_ON=_A;W52_U12_SEED_ON=_A;_P0_52=50000000;_NB_52=6;_M_52=32000
def IQ(fn):return D
def II(a):return D
def Hb(M=18000):return D
def HU(a):pass
def HK(u,c,M=D):
	global HF,Ho,_Hck,_PW;h=bool(W52_CDQ_TELE_ON and W29_TA1_13K_ON);e=bool(h and W52_U12_SEED_ON);b=(_M_52 if h else(18000 if W29_TA1_13K_ON else 4000))if M is D else M;n=(b,h,e)
	if _Hck!=n:Fo.clear();_Hck=n;Ho=b
	if u<=1.:return 1.-2.**(-u*c)
	if not Fo:
		if _PW is not D and h and e and b==_M_52:
			f,g=_PW;_PW=D;l,o=f.communicate();m,p=g.communicate()
			if f.returncode or g.returncode or N(l)!=(R(G(6.05*b))+1)*8 or N(m)!=(R(G(7.25*b))+1)*8:
				sys.stderr.buffer.write(o+p);raise SystemExit(f.returncode or g.returncode or 1)
			j=_arr('d');j.frombytes(l);k=_arr('d');k.frombytes(m);Fo[0]=j;Fo[1]=k
		if not Fo:
			if h:d,i=_siv(_P0_52,b,(ad,ae));Fo[0]=thm_a1_tele(ad,6.05,b,_P0_52,d,nb=_NB_52,Bb=_BB,cb='0.94',u12=e);Fo[1]=thm_a1_tele(ae,7.25,b,_P0_52,i,nb=_NB_52,Bb=_BB,cb='0.94',u12=e)
			else:d,i=_siv(_P0,b,(ad,ae));Fo[0]=thm_a1_lb(ad,6.05,b,_P0,d,nb=_NB,Bb=_BB);Fo[1]=thm_a1_lb(ae,7.25,b,_P0,i,nb=_NB,Bb=_BB)
		HF=N(Fo[1])
	a=R(u*b)+1;v=Fo[0 if c<67.6 else 1];return v[a]if a<N(v)else 1e-300
if __name__=='__main__' and N(sys.argv)==2 and sys.argv[1]in('0','1'):
	_k=R(sys.argv[1]);_lg=(ad,ae)[_k];_um=(6.05,7.25)[_k];_d=_siv(_P0_52,_M_52,(_lg,))[0]
	sys.stdout.buffer.write(_arr('d',thm_a1_tele(_lg,_um,_M_52,_P0_52,_d,nb=_NB_52,Bb=_BB,cb='0.94',u12=_A)).tobytes())
