a8=18000;aa=1e-11;ai=1e-14
ar=bool;ad=1e-12;ae=13689;af=1e-10;ah=1e-09;ak='68.00';am='68.25';ap='0.99999999999';aq='0.94'
_c=range;_d=sorted;_e=round;_b='little';_K='ok';_J='inc_k64_2pass_prefix_bucket';_I='descent';_G='kernels_v32.s';_F='.L';_E='B';_D=False;_C=1.;_B=.0;_A=True;A4=tuple;k=_C;j=list;W=all;V=dict;U=enumerate;J=pow;O=_B;T='r2_0_max_log2';R=int;A2='eps';M='WR';K='D1';N=len;L=min;D=None;G=_e;F=float;E=sum;H=max;A=_c;import math as B,random,sys,time;from operator import mul as DK;from fractions import Fraction as Fr
aj=B.isqrt;ba=B.floor
if __name__=='__main__':import os as _o;sys.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
import stor_bound as A5;o=1<<32;q=1<<38;I=(1<<64)-1;C=Fr(753729000)*Fr(11,16)**11;A6=R(2.**46.33)+2;A7=Fr(15,16)-Fr(1,4);t=C/A6;AG=[0]*512+[B.ceil(B.sqrt(A+1)*2.**52.5)+(1<<31)for A in A(512,2048)]
def _9(q,p=60):q=Fr(q);A=q.numerator<<2*p;C=-(-A//q.denominator);return Fr(aj(C)+1,1<<p)
def J5(q,p=60):q=Fr(q);return Fr(aj((q.numerator<<2*p)//q.denominator),1<<p)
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
def DD(r,s,h,j=1):c=s;a=r;b=a+h+j;e=H(0,L(a,b-c));k=a-e;i=e*c+k*(2*b-e-a+1)//2;f=c-h;d=H(0,a-1);g=H(0,L(d,a-f));l=d-g;m=g*f+l*(2*a-g-d+1)//2;o=7*e;n=7*(3*a+H(0,b-c));p=7*(3*a+H(0,a-f));q=5*(b//2)+5+(b&1)+1+16*a+6*i+14*a+o+2+15*a+6*i+14*a+n+41+12*H(0,b-a)+6*H(0,b-c)+(8*a+10 if j else 4*a+7 if h>0 else 6)+2+7*a+12*d+6*m+14*d+p+6;return 13+2*q+6*(a//2)+7+2*(a&1)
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
	def AZ(l,j,s):
		g=s;d=[[A for A in l[0]if A[0]<=g]]
		if not j:
			for h in A(1,C+1):d.append([A for A in l[h]if A[0]<=g])
			return d
		t=j[-1][0];u=j[0][0];v=[(A,B)for(A,B,C)in j]
		for h in A(1,C+1):
			i=d[h-1];b=l[h]
			if not i:d.append([A for A in b if A[0]<=g]);continue
			B=i[-1][0]+t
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
				if m<u:continue
				for(n,w)in v:
					if n>m:break
					o=k+n;p=a+w
					if p>f[o]:f[o]=p
			q=[];r=-1;x=q.append
			for(c,a)in U(f,e):
				if a>r:r=a;x((c,a))
			d.append(q)
		return d
	def A6(n,h,t):
		f=t;d=[[A for A in n[0]if A[0]<=f]]
		if not h:
			for i in A(1,C+1):d.append([A for A in n[i]if A[0]<=f])
			return d
		u=h[-1][0];v=h[0][0]
		for i in A(1,C+1):
			l=d[i-1];g=n[i]
			if not l:d.append([A for A in g if A[0]<=f]);continue
			b=l[-1][0]+u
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
				if o<v:continue
				for(p,w,x)in h:
					if p>o:break
					m=a+p;q=c+w
					if q>e[m]:e[m]=q;j[m]=k,x
			r=[];s=-1;y=r.append
			for(a,c)in U(e):
				if c>s:s=c;y((a,c,j[a]))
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
	H=L(H,I-C);E=L(E,I-G);v=0
	if H-G<E-C:a,b=b,a;G,H,C,E=C,E,G,H;v=1
	i=H-G+1;e=E-C+1;S=G+C
	if i>=(48 if fl else 16)and e>=(48 if fl else 16):
		assert not fl or L(i,e)<8192;w=int if fl else _e;n=ar(i>=700 and e>=700 and L(i,e)<8192);u=(id(b),C,E,fl,n)if not v else(id(a),G,H,fl,n);c=aE.get(u);x=b if not v else a
		if c is D or c[0]is not x:
			g=b[C:E+1]if not v else a[G:H+1];j=max(g)
			if j>O and min(g)>=O:
				d=25-B.frexp(j)[1];f=B.ldexp(k,d)
				if n:c=(x,d,_DD(('%019d'*N(g))%A4(map(w,map(f.__mul__,g)))))
				else:c=(x,d,int.from_bytes(_arr('Q',map(w,map(f.__mul__,g))),_b))
			else:c=(x,0,0)
			if N(aE)>256:aE.clear()
			aE[u]=c
		h=a[G:H+1]if not v else b[C:E+1];l=max(h)
		if c[2]and l>O and min(h)>=O:
			_,d,o=c;m=25-B.frexp(l)[1];q=B.ldexp(k,m);r=L(I+1-S,i+e-1);s=B.ldexp(k-2.**-50 if fl else k,-m-d)
			if n:
				X=i+e-1;y=X*19;sp=str(_DX.multiply(_DD(('%019d'*N(h))%A4(map(w,map(q.__mul__,h)))),o))
				if N(sp)<y:sp='0'*(y-N(sp))+sp
				elif N(sp)>y:sp=sp[-y:]
				if hi is not D:
					Y=lo if lo>S else S;Z=hi if hi<S+r else S+r
					if Y>=Z:return[O]*(hi-lo)
					return([O]*(Y-lo)if Y>lo else[])+[int(sp[a:a+19])*s for a in A((Y-S)*19,(Z-S)*19,19)]+([O]*(hi-Z)if hi>Z else[])
				M=[O]*(I+1);M[S:S+r]=[int(sp[a:a+19])*s for a in A(0,r*19,19)];return M
			p=int.from_bytes(_arr('Q',map(w,map(q.__mul__,h))),_b)*o;z=memoryview(p.to_bytes((i+e)*8,_b)).cast('Q')
			if hi is not D:
				Y=lo if lo>S else S;Z=hi if hi<S+r else S+r
				if Y>=Z:return[O]*(hi-lo)
				return([O]*(Y-lo)if Y>lo else[])+list(map(s.__mul__,z[Y-S:Z-S]))+([O]*(hi-Z)if hi>Z else[])
			M=[O]*(I+1);M[S:S+r]=map(s.__mul__,z[:r]);return M
	M=[O]*(I+1);R=b[C:E+1][::-1];W=e;V=L(I+1,G+E);T=L(I+1,H+C+1);U=B.sumprod
	for F in A(S,V):J=H if H<F-C else F-C;M[F]=U(a[G:J+1],R[E-(F-G):E-(F-J)+1])
	if V<T:M[V:T]=[U(a[K:K+W],R)for K in A(V-E,T-E)]
	for F in A(S if S>T else T,I+1):K=G if G>F-E else F-E;J=H if H<F-C else F-C;M[F]=U(a[K:J+1],R[E-(F-K):E-(F-J)+1])
	if hi is not D:
		if lo>=I+1:return[O]*(hi-lo)
		return M[lo:L(hi,I+1)]+([O]*(hi-(I+1))if hi>I+1 else[])
	return M
def Nb(b,n,l,kA,w,m,x,h,i=D):
	z=ba;e=h;s=kA;J=w;H=(n-b)/J;R=[B.log1p(H/(b+A*H))for A in A(J)];f=[R[A]if A<m else O for A in A(J)];g=[R[A]if A>=l else O for A in A(J)];q=[m]+[A[0]for A in e]+[l];t=[x]+[A[1]for A in e];r=N(t)
	import operator as _op_
	def K(d,e,g):
		a=d.setdefault(e,[]);b=N(g)
		if N(a)<b:a.extend([O]*(b-N(a)))
		a[:b]=map(_op_.add,a[:b],g)
	X,Y,j=q[r-1],q[r],t[r-1];Z=[R[A]if X<=A<Y else O for A in A(J)];o={}
	for D in(0,1):
		E=z((j+ah-D*b)/H-D)
		if E<0:continue
		C=[k]if D==0 else g[:E+1]
		if C and any(C):K(o,(D,D),C)
		for G in A(1,s+1):
			c=D+G;E=z((j+ah-c*b)/H-c)
			if E<0:break
			C=[A/G for A in Q(C,Z,E+1)]
			if not C or not any(C):break
			K(o,(c,D),C)
	for u in A(r-2,-1,-1):
		X,Y,j=q[u],q[u+1],t[u];Z=[R[A]if X<=A<Y else O for A in A(J)];v={}
		for((a,D),p)in o.items():
			E=z((j+ah-a*b)/H-a)
			if E<0:continue
			C=p[:E+1]
			if C and any(C):K(v,(a,D),C)
			for G in A(1,s+D-a+1):
				c=a+G;E=z((j+ah-c*b)/H-c)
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
				G=R(ba(F*D+K*d))&~7
				if G<=e:E[G]=E.get(G,O)+I
	return j(E.items())
def AL(p):import stor_bound as A;return A._s(p)
def A1(i,r,m):import stor_bound as A;return A._r(i,r,m,ps=4,r0=None,mx=500000)[:3]
def JH(a2,a0,a1):
	import desc_w2 as AA;AQ='phi_dag_one';AR='w_dag_one';r='c_det_one_wc';s=a0;t='phi_dag_one_wc';u='w_dag_one_wc';I=a2;from itertools import combinations_with_replacement as Af;c=I['boot_knap'];AS=c['params'];S=[A4(A)for A in c['rows']];AB,AT,d,_=AA.I5(s['boot']);AU,h=AA.IU(s['ea']);AV=s['plan59'];T=6e1;v=(AB-T)/96.;i=T+AU*v;Z=T+AT*v;U=F(AB);AW=AS==V(LB=T,x_ea=i,nA=Z,nB=U,kA=d,tau=h)and I['lb']==T;AX=S==_d((A[0],A[1])for A in AV if A[2]=='g'and A[0]>=T)and S[0][0]==T and W(S[A][1]==S[A+1][0]for A in A(N(S)-1))and S[-1][1]>=U;k=lambda vs,lm:H([B for((A,C),B)in zip(S,vs)if A<lm-ah]+[_B]);w=lambda a:d*k(a,Z)+k(a,U);x,y,AC=c['w_vals'],c['phi_vals'],c['c_vals'];AY=abs(I[u]-w(x)-I.get('bbw',_B))<=ad*H(_C,I[u])and abs(I[t]-w(y)-I.get('bbp',_B))<=ad*H(_C,I[t])and abs(I[r]-w(AC)-I.get('bbc',_B))<=ad*H(_C,I[r])
	def g(m,r,q,f,p,g,h,e,i,d,o=(),sc=2):
		b=g;c=r;a=(lambda z:B.floor(sc*z))if d else F;j=[m[A]for A in c['A']];A=m[c[_E]]if c[_E]is not D else D;l=N(j)<=e and W(A<b for(A,B)in j)and(A is D or A[1]>b and A[0]<h)and E(0 if A<p else a(A)for(A,B)in j)+(a(H(A[0],b))if A else 0)<=a(i)
		for(k,n)in o:l&=E(0 if A<k else a(A)for(A,B)in j)+(0 if not A or H(A[0],b)<k else a(H(A[0],b)))<=a(n)
		return l and E(Fr(q[A])for A in c['A'])+(Fr(q[c[_E]])if A else 0)==f
	def a(l,t,r,o,p,k,q,n,gs=()):
		M=o;T=[Fr(A)for A in t];I=1
		for h in T:I=I*h.denominator//B.gcd(I,h.denominator)
		i=[R(A*I)for A in T];O=(lambda z:B.floor(2*z))if n else F;X=lambda a,b:0 if a<b else O(a);P=[r]+[A for(A,B)in gs];Q=[O(q)]+[O(A)for(B,A)in gs];C=N(P);g={}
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
	for(AZ,l,AH,A0,A1)in(('w',x,I[AR],I[u],I.get('bbw',_B)),('phi',y,I[AQ],I[t],I.get('bbp',_B)),('c_det',AC,I['c_det_one'],I[r],I.get('bbc',_B))):AI=c.get('sc',2);G,b=_t(S,l,T,i,Z,U,d,h,z,sc=AI);A2=F(G);Aa=B.nextafter(A2,B.inf)if Fr(A2)<G else A2;AD&=abs(AH-((L(Aa,A0-A1)if c['on']else A0-A1)+A1))<=ad*H(_C,abs(AH));AE&=g(S,b,l,G,i,Z,U,d,h,_A,z,AI);AF&=G<=Fr(d)*Fr(k(l,Z))+Fr(k(l,U));AG[AZ]=V(bound=F(G),ratio=F(G)/A0)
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
	o&=AL>=n//3 and AM>=n//4 and AN>=n//4;return V(ok=ar(AW and AX and AY and AD and AE and AF and A5 and A6 and AK and o),bounds=AG,tau=h,kA=d,x_ea=i,nA=Z,nB=U,n_gates=1+N(z))
DB={};aF={};DC={}
def KU(mx=ae):
	A=mx
	if A<ae:F,G,H=KU(ae);return F[:A+1],G[:A+1],H[:A+1]
	if A in DB:return DB[A]
	import math as N;B=32;C=(1<<B*(A+1))-1;D=1
	for O in _c(1,N.isqrt(A)+1):D+=2<<B*O*O
	from itertools import accumulate as _a;E=D*D&C;I=E*D&C;P=I*E&C;X=I*I&C;b=(A+1)*4;m=lambda y:memoryview(y.to_bytes(b,_b)).cast('I');F=list(m(X));G=list(_a(F));H=list(_a(m(P)));DB[A]=F,G,H;return DB[A]
def _kdc(A=ae):
	if A in DC:return DC[A]
	import math as N;B=32;C=(1<<B*(A+1))-1;D=1
	for O in _c(1,N.isqrt(A)+1):D+=2<<B*O*O
	from itertools import accumulate as _a;E=D*D&C;I=E*D&C;W=E*E&C;P=I*E&C;b=(A+1)*4;m=lambda y:memoryview(y.to_bytes(b,_b)).cast('I');q=N.isqrt(A)+1;DC[A]=[[y[M*M]for M in _c(q)]for Y in(1,D,E,I,W,P)for y in(list(_a(m(Y))),)];return DC[A]
def DF(full=_D):
	Q,R,G=KU();I=ae;K=G[3364]==3455925421 and G[I]==115410536595 and G[0]==1 and G[1]==11 and G[2]==51
	if not full:return V(ok=ar(K),mode='anchors')
	D=[[0]*(I+1)for A in A(7)];D[0][0]=1
	for C in A(I+1):D[1][C]=(1 if C==0 else 2)if aj(C)**2==C else 0
	for J in A(2,7):
		M,S=D[J-1],D[J]
		for C in A(I+1):S[C]=M[C]+2*E(M[C-A*A]for A in A(1,aj(C)+1))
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
	return V(ok=ar(K),mode='independent-convolution-and-brute-force')
def DG():
	Y,a,M=KU();U=_kdc(ae);O=_A;I=W=P=X=0;J=Q=1
	for C in A(2,118):
		D=C*C;F=_d({R(G(D*(A+1)/64))for A in A(64)})
		if F[-1]!=D:F.append(D)
		B=2*E(M[A]for A in F)+2*M[D];H=2*(N(F)+1)*E(U[A][C]for A in A(6));S=2*(N(F)+1);T=16*(D+1)+64;K=32*S+24*(H-S)+48*(H-B)+80*B+T+DH;L=448*B;O&=B>0 and H>=B and 12+7*D+4*C<=T and K<=L
		if K*J>I*L:I,J,W=K,L,C
		if H*Q>P*B:P,Q,X=H,B,C
	return V(ok=ar(O),lhs=I,rhs=J)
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
	return dict(ok=ar(V and Y and n[_K]and o[_K]and p[_K]and L<=8e1 and N<1<<27),mode=_J)
def aGs(n):
	if n<2:return bytearray()
	s=bytearray(b'\x01')*((n-1)//2);b=N(s)
	for i in A(3,R(n**.5)+1,2):
		if s[i//2-1]:a=(i*i)//2-1;s[a::i]=bytearray((b-a+i-1)//i)
	return s
def aG(n):
	if n<2:return[]
	return[2]+[2*i+3 for i,v in U(aGs(n))if v]
def _siv(g,q,_c):
	import itertools as _it,operator as _op,bisect as _bs;from decimal import Decimal as D,localcontext as LC,ROUND_FLOOR as RF,ROUND_CEILING as RC
	def _r(b,c):
		with LC()as a:a.prec=50;a.rounding=b;return c()
	z=D('1e-44');_d=_r(RC,lambda:D(2).ln()+z);n=_r(RF,lambda:D(2).ln()-z);k=B.log;i=ba;J=aj(g);_e=D(ap);s=aa*q;_f=k(2);st=[]
	for _g in _c:M=D(str(_g));_i=M*n;yh=M*_d;I=1./F(yh);st.append(([0.]*(R(B.ceil(k(H(2,g))/F(_i)*q))+4),yh,I,q*I))
	d=2
	while d<=g:
		G=k(d)
		for r,C,I,C in st:r[H(1,R(i((G*I-aa)*q)))]+=_f*I/d
		d*=2
	a0=aG(J)[1:]if J>=3 else[]
	for p in a0:
		X=k(p);d=p
		while d<=g:
			G=k(d)
			for r,C,I,C in st:r[H(1,R(i((G*I-aa)*q)))]+=X*I/d
			d*=p
	c=H(J+1,3)
	if c%2==0:c+=1
	if c<=g:
		Y=_bs.bisect_left;_h=_op.truediv;Z=B.exp;y=131072;V=bytes(y);Q=0;v=bytearray(b'\x01')*1155
		for p in(3,5,7,11):v[(p-1)>>1::p]=V[:(1155-((p-1)>>1)+p-1)//p]
		v=bytes(v)*((y+2310)//1155);W=[p for p in a0 if p>11]
		while c<=g:
			u=L(g,c+2*y-2);O=(u-c)//2+1;T=((c-1)>>1)%1155;S=bytearray(v[T:T+O])
			for p in W:
				h=p*p
				if h>u:break
				if h<c:
					P=c%p;h=c if P==0 else c+(p-P)
					if h%2==0:h+=p
				if h<=u:K=(h-c)>>1;S[K::p]=V[:(O-K+p-1)//p]
			m=j(_it.compress(A(c,u+1,2),S));f=N(m)
			if f:
				l=j(map(k,m));U=j(map(_h,l,m))
				for r,yh,I,t in st:
					_b=R(l[0]*t-s);_a=R(l[-1]*t-s);o=0
					for w in A(_b,_a+1):
						e=Y(m,Z((w+1+s)/t),o,f)
						while e<f and R(l[e]*t-s)<=w:e+=1
						while e>o and R(l[e-1]*t-s)>w:e-=1
						if e>o:r[w]+=E(U[o:e])*I
						o=e
					Q+=1
					if Q%15==1:p=m[f>>1];assert D(repr(U[f>>1]*I))*_e<=_r(RF,lambda:(D(p).ln()-z)/(D(p)*yh))
			c=u+2
	return A4((x[0],)for x in st)
def _u12_s(d,p,e,Km=256,Bb=32):
	j=156.;f=[0.]+[B.log(k)for k in A(1,Km+2)];h=[0.]*(2*e+1);i=1./e;x=j/(d**4)
	for m in A(e+1,2*e+1,Bb):
		t=L(2*e,m+Bb-1);n=(m-1)*i*d;q=t*i*p;u=n-p;a=1 if u<=0. else L(Km,H(1,R(B.exp(L(20.,u))*(1.-ad))));G=0.
		if a>1:
			r=n-f[a];K=q-f[a];g=1./K;F=g*(1.+g*(1.+g*(2.+g*(6.+g*(24.+g*(120.+720.*g))))))-af;v=j/(r**4);I=w=0.
			for k in A(1,a):l=n-f[k];b=1./l;y=b*(1.+b*(1.+b*(2.+b*(6.+b*(24.+b*(120.+b*(720.+5040.*b/(1.-16.*b))))))))+af;D=j/(l**4);I+=y/k;w+=(D/l+af+v*(y-1./(q-f[k])))/k
			G=I-(a-1)*F/a+w+(a-1)*(v/r+af)/a
		z=f[a]
		for c in A(m,t+1):
			o=c*i*p-z;E=G
			if o>d:C=B.log(o/d);s=H(d,(c-1)*i*d-z);J=j/(s**4);E+=C+J/s+x/d+x*(C+1./d-1./o)
			h[c]=H(0.,(1.-E-ad)*(1.-ad))
	for c in A(e+2,2*e+1):
		if h[c]>h[c-1]:h[c]=h[c-1]
	return h
def thm_a1_tele(lg,a4=7.15,M=a8,az=50000000,aw=D,nb=6,Bb=2,cb=aq,u12=_D):
	import operator as _op;from decimal import Decimal as D_,localcontext as LC,ROUND_FLOOR as RF,ROUND_CEILING as RC;O=D_(1);_A=D_(str(lg));h=O/D_(M);i=R(G(a4*M));_6=B.exp;z=D_('1e-44')
	def _r(b,c):
		with LC()as a:a.prec=50;a.rounding=b;return c()
	def fd(x):
		v=F(x)
		while D_(v)>x:v=B.nextafter(v,-B.inf)
		return v
	def fu(x):
		v=F(x)
		while D_(v)<x:v=B.nextafter(v,B.inf)
		return v
	ll=_r(RF,lambda:D_(2).ln()-z);yl=_A*ll;aK=_r(RC,lambda:D_(2).ln()+z);yh=_A*aK;l9=_r(RF,lambda:D_(10**19).ln()-z);assert _r(RF,lambda:h<ll/yh);_z=2.**F(_A);Pc=L(az,R(_z))
	if Pc%2==1 and Pc<R(_z):Pc+=1
	a6=D_(ap);a5=aw[0]if isinstance(aw,A4)else _siv(Pc,M,(lg,))[0][0];_k=[(m,fd(D_(repr(w))*a6))for m,w in U(a5)if w>0.];aI,_H=_k[0][0],_k[-1][0];wb={}
	for m,w in _k:au=m//Bb;wb[au]=wb.get(au,0.)+w
	ae=[];kc=aI//Bb;_I=_H//Bb
	while kc<=_I:
		S=L(_I,kc*2-1,kc+4095);sp=S-kc+1;ys=[wb.get(kc+r,0.)for r in A(sp)]
		if H(ys)>0.:_e=[(r*Bb,w)for r,w in U(ys,kc)if w>0.];ae.append((kc,S,sp,ys,_e if N(_e)<=32 else D))
		kc=S+1
	assert ae and H(x[2]for x in ae)<8192;a5=_k=D;I=1.-1e-13;o=1.+1e-13;_u=1./M;_m=F(yl);_T=F(yh);c=_H+16;d=[0.]*(c+i+1);g=[0.]*(i+1);T=[0.]*(M+1);P=Bb+1
	for j_ in A(1,M+1):
		_s=_6(j_*_u*_m)*(1.-ad)
		if _s>=1.:fi=R(_s);T[j_]=H(1.-1./_s,fi/(fi+1.))*(1.-ad)
	for j_ in A(0,M+1,H(1,M//64)):
		tl=_r(RF,lambda:(D_(j_)*h*yl).exp()-z)
		if tl>=O:fi=R(tl);assert T[j_]<=fd(_r(RF,lambda:H(O-O/tl,D_(fi)/D_(fi+1))))
	j=[0.]*(i+1);j[0]=1.;j[1:M+1]=T[:M];t=[]
	if Pc<R(_z):
		V=_r(RC,lambda:R((((D_(Pc).ln()+z)/yl)*D_(M)).to_integral_value(rounding=RC)));m9=L(M,_r(RF,lambda:R(((l9/yh)*D_(M)).to_integral_value(rounding=RF))))
		if V<m9:
			aJ=m9-V;_f=[V]
			for aA in A(1,nb):
				_q=R(aJ/(2.**(nb-aA)))
				if _q>0 and V+_q>_f[-1]and V+_q<m9:_f.append(V+_q)
			_f.append(m9)
			for ma,mb in zip(_f,_f[1:]):
				if ma>=mb:continue
				tl=_r(RF,lambda:(D_(ma)*h*yl).exp()-z);assert tl>=D_(1423)and _r(RC,lambda:D_(mb)*h*yh)<=l9;Y=_r(RC,lambda:D_(cb)/_r(RF,lambda:tl.sqrt()));t.append((ma,mb,H(0.,fd(O-Y)),fu(Y/yl)))
		if m9<M:Y=_r(RC,lambda:D_('151.3')/_r(RF,lambda:(D_(m9)*h*yl)**4));t.append((m9,M,H(0.,fd(O-Y)),fu(Y/yl)))
	U_=fd(O/D_(M));p=_j=0.;q=[0.]*(2*M+P+8)if not u12 else D
	for j_ in A(1,M+1):
		v=0. if j_<=P else T[j_-P];av=c+j_;d[av]=v;p+=v;g[j_]=p
		if q is not D:_j+=abs(v-d[av-1]);q[j_]=_j
	_h=2*M+1 if u12 else M+1
	if u12:
		assert _m>=40.;ay=_u12_s(_m,_T,M)
		for a in A(M+1,2*M+1):v=ay[a];j[a]=v;aj=v if a-P>=M else L(T[a-P],v);d[c+a]=aj;p+=aj;g[a]=p
		del ay
	_5=R(G(.25*M));_l=fd(_r(RF,lambda:(O-_r(RC,lambda:(-(D_('0.25')*yl)).exp()+z))/yh));_B=M+P+2+(t[-1][1]if t else 0);_E=H(aa,(i+16)*2**-51);n=[0.]*(i+2);_x=[_h]*N(ae);_o=_h;_F=_op.add;y=1.-_E;_a=_u*o;ak=_l*I;f=j[_h-1];X=[(b,d,e*U_*(1.-ai),a*o*(1.+ai),c-b,c-d)for b,d,e,a in t];_n=(t[0][3]*o*(1.+ai),c-t[0][0])if t else(0.,0);_b=(t[-1][3]*o*(1.+ai),c-t[-1][1])if t else(0.,0);ax=(N(X)==7)
	if ax:(_P,bg,aO,aN,a9,ba),(_Q,bh,aP,_Z,_8,bb),(_S,bi,aQ,_0,_9,bc),(_U,bj,aR,_1,ab,bd),(_V,bk,aS,_2,ac,be),(_W,bl,aT,_3,af,bf),(_X,_Y,aU,_4,_N,_O)=X;aC,aD,aE,aF,aG,aH,aL=aN-_Z,_Z-_0,_0-_1,_1-_2,_2-_3,_3-_4,_4+_b[0]
	a=_h
	while a<=i:
		if a==_o:
			for _K,(kc,S,sp,ys,_e)in U(ae):
				if _x[_K]==a:
					s=L(kc*Bb,i+1-a)
					if _e is not D:
						for aB,a7 in _e:_d=c+a-aB;n[a:a+s]=map(_F,n[a:a+s],map(a7.__mul__,d[_d:_d+s]))
					elif Bb==1:
						_g=Q(d[c+a-S:c+a-S+s+sp-1],ys,fl=1,lo=sp-1,hi=sp-1+s)
						if _g:n[a:a+s]=map(_F,n[a:a+s],_g)
					else:
						for r in A(Bb):
							_C=(r-c-a)%Bb
							if _C<s:
								_c=a+_C;_i=(s-_C+Bb-1)//Bb;_d=c+_c-S*Bb;_g=Q(d[_d:_d+(_i+sp-1)*Bb:Bb],ys,fl=1,lo=sp-1,hi=sp-1+_i)
								if _g:n[_c:_c+_i*Bb:Bb]=map(_F,n[_c:_c+_i*Bb:Bb],_g)
					_x[_K]=a+kc*Bb
			_o=L(_x)
		if a>=_B and ax:
			e=_o if _o<=i else i+1;u=a*_a;_J=u-_l;_v=a;_7=c+a
			for a2,al,am,an,ao,ar,at,a3,aV,d2,aW,aX,aY,aZ,a0,aM in zip(g[a-_P:e-_P],g[a-_Q:e-_Q],g[a-_S:e-_S],g[a-_U:e-_U],g[a-_V:e-_V],g[a-_W:e-_W],g[a-_X:e-_X],g[a-_Y:e-_Y],d[a+_8:e+_8],d[a+_9:e+_9],d[a+ab:e+ab],d[a+ac:e+ac],d[a+af:e+af],d[a+_N:e+_N],d[a+_O:e+_O],n[a:e]):l=aO*(a2*y-al)+aP*(al*y-am)+aQ*(am*y-an)+aR*(an*y-ao)+aS*(ao*y-ar)+aT*(ar*y-at)+aU*(at*y-a3)-(aC*aV+aD*d2+aE*aW+aF*aX+aG*aY+aH*aZ+aL*a0);C=(aM+(l if l>0. else 0.))*I;J=C/_J;K=(J if J<=f else(C+ak*f)/u)*I;v=K if K<=f else f;j[_v]=f=v;d[_7]=v;p+=v;g[_v]=p;_v+=1;_7+=1;u+=_a;_J+=_a
			a=e;continue
		_R=n[a];l=0.
		if a>=_B:
			if X:
				W=_n[0]*d[a+_n[1]]+_b[0]*d[a+_b[1]]
				for ma,mb,_G,_p,ag,ah in X:
					Z=g[a-ma]*y-g[a-mb]
					if Z>0.:l+=_G*Z
					W+=_p*(d[a+ah]-d[a+ag])
				l-=W
				if l<0.:l=0.
			C=(_R+l)*I;u=a*_a;J=C/(u-_l);K=(J if J<=f else(C+ak*f)/u)*I;v=K if K<=f else f;j[a]=f=v;d[c+a]=v;p+=v;g[a]=p
		else:
			if X:
				W=_n[0]*d[a+_n[1]]+_b[0]*d[a+_b[1]]
				for ma,mb,_G,_p,ag,ah in X:
					Z=g[a-ma]*y-g[a-mb]
					if Z>0.:l+=_G*Z
					if q is not D:W+=_p*((q[a-ma]-q[a-mb])*(1.+_E)+q[a-ma]*_E)
					else:W+=_p*E(abs(d[c+k]-d[c+k-1])for k in A(a-mb+1,a-ma+1))
				l-=W
				if l<0.:l=0.
			C=(_R+l)*I;_y=a-1
			if _y>=_5:_w=_y-_5;a1=_l
			else:_w=1;a1=H(0.,((1.-_6(-_y*_u*_m)*(1.+ad))/_T)*(1.-ad))
			_M=L(j[_w],j[a-1])if _w<=M else j[a-1];u=a*_a;J=C/(u-a1);K=(J if J<=_M else(C+a1*_M*I)/u)*I;j[a]=f=K if K<=j[a-1]else j[a-1];v=j[a]if a-P>=M else L(T[a-P],j[a]);d[c+a]=v;p+=v;g[a]=p
			if q is not D and a<_B:_j+=abs(v-d[c+a-1]);q[a]=_j
		a+=1
	_t=(_h+i)//2;_L=E(wb[k]*d[c+_t-k*Bb]for k in wb);assert n[_t]<=_L*(1.+ad)and n[_t]>=_L*(1.-1e-5);del d,g,n,q,T;return _arr('d',map((1.-ad).__mul__,j))
def thm_a1_lb(lg,d=7.15,a=a8,b=20000000,c=D,nb=4,Bb=2):return thm_a1_tele(lg,d,a,b,c,nb,Bb,'1.95',_D)
Fo={};HF=0;Ho=8000;_Hck=D;_PW=D;_P0=20000000;_BB=2;_NB=4;W29_TA1_13K_ON=_A;W52_CDQ_TELE_ON=_A;W52_U12_SEED_ON=_A;_z0=50000000;_z1=6;_z2=32000
def IQ(a):
	"""Disabled external-interval compatibility predicate; no certificate is claimed."""
	return D
def II(a):
	"""Disabled external-interval compatibility predicate; no certificate is claimed."""
	return D
def Hb(M=a8):
	"""Return zero because theorem-A1 telescoping is disabled in this build."""
	return D
def HU(a):
	"""Compatibility no-op for the disabled theorem-A1 telescoping path."""
def HK(u,c,M=D):
	global HF,Ho,_Hck,_PW;import model_bn254_v6 as _M_;q=f"{_M_.OP['lf']:.2f}";r=f"{_M_.OP['lg']:.2f}";h=ar(W52_CDQ_TELE_ON and W29_TA1_13K_ON);e=ar(h and W52_U12_SEED_ON);b=(_z2 if h else(a8 if W29_TA1_13K_ON else 4000))if M is D else M;n=(b,h,e,q,r)
	if _Hck!=n:Fo.clear();_Hck=n;Ho=b
	if u<=1.:return 1.-2.**(-u*c)
	if not Fo:
		if _PW is not D and h and e and b==_z2 and q==ak and r==am:
			f,g=_PW;_PW=D;l,o=f.communicate();m,p=g.communicate()
			if f.returncode or g.returncode or N(l)!=(R(G(6.05*b))+1)*8 or N(m)!=(R(G(7.25*b))+1)*8:sys.stderr.buffer.write(o+p);raise SystemExit(f.returncode or g.returncode or 1)
			j=_arr('d');j.frombytes(l);k=_arr('d');k.frombytes(m);Fo[0]=j;Fo[1]=k
		if not Fo:
			if h:d,i=_siv(_z0,b,(q,r));Fo[0]=thm_a1_tele(q,6.05,b,_z0,d,nb=_z1,Bb=_BB,cb=aq,u12=e);Fo[1]=thm_a1_tele(r,7.25,b,_z0,i,nb=_z1,Bb=_BB,cb=aq,u12=e)
			else:d,i=_siv(_P0,b,(q,r));Fo[0]=thm_a1_lb(q,6.05,b,_P0,d,nb=_NB,Bb=_BB);Fo[1]=thm_a1_lb(r,7.25,b,_P0,i,nb=_NB,Bb=_BB)
		HF=N(Fo[1])
	a=R(u*b)+1;v=Fo[0 if abs(c-F(q))<abs(c-F(r))else 1];return v[a]if a<N(v)else 1e-300
if __name__=='__main__' and N(sys.argv)==2 and sys.argv[1]in('0','1'):_k=R(sys.argv[1]);_lg=(ak,am)[_k];_um=(6.05,7.25)[_k];_d=_siv(_z0,_z2,(_lg,))[0];sys.stdout.buffer.write(_arr('d',thm_a1_tele(_lg,_um,_z2,_z0,_d,nb=_z1,Bb=_BB,cb=aq,u12=_A)).tobytes())
if __name__=='__main__' and N(sys.argv)==3 and sys.argv[1]=='both':_dd=_siv(_z0,_z2,(ak,am));sys.stdout.buffer.write(_arr('d',thm_a1_tele(ak,6.05,_z2,_z0,_dd[0],nb=_z1,Bb=_BB,cb=aq,u12=_A)).tobytes());open(sys.argv[2],'wb').write(_arr('d',thm_a1_tele(am,7.25,_z2,_z0,_dd[1],nb=_z1,Bb=_BB,cb=aq,u12=_A)).tobytes())

_O2C={}
def OPT2_CONE(asm=False):
	if asm in _O2C:return _O2C[asm]
	_r= _OPT2_CONE_impl(asm);_O2C[asm]=_r;return _r
def _OPT2_CONE_impl(asm=False):
	import math
	from fractions import Fraction
	import stor_bound as SB
	G,S=SB.G,SB.S
	def sig(v):return tuple(sum(S[i][j]*v[j]for j in range(6))for i in range(6))
	def neg(v):return tuple(-x for x in v)
	def qform(v):return sum(G[i][i]*v[i]*v[i]+sum(2*G[i][j]*v[i]*v[j]for j in range(i+1,6))for i in range(6))
	L=[[Fraction(1 if i==j else 0)for j in range(6)]for i in range(6)];D=[Fraction(0)]*6
	for i in range(6):
		s=Fraction(G[i][i])-sum(L[i][k]*L[i][k]*D[k]for k in range(i));D[i]=s
		for j in range(i+1,6):L[j][i]=(Fraction(G[j][i])-sum(L[j][k]*L[i][k]*D[k]for k in range(i)))/s
	pts=[];cur=[0]*6;limit=8000000
	def enum(i,rem):
		if i<0:
			if any(cur):pts.append(tuple(cur))
			return
		shift=float(sum(L[j][i]*cur[j]for j in range(i+1,6)));rad=math.sqrt(rem/float(D[i]))
		for val in range(math.ceil(-shift-rad),math.floor(-shift+rad)+1):
			d=val+shift;r2=rem-float(D[i])*d*d
			if r2>=-1e-9:cur[i]=val;enum(i-1,max(0.,r2))
	enum(5,float(limit));pts=[v for v in pts if qform(v)<=limit];pt_set=set(pts);seen=set();orbits=[]
	for v in pts:
		if v in seen:continue
		v1=sig(v);v2=sig(v1);orb={v,v1,v2,neg(v),neg(v1),neg(v2)}
		assert orb.issubset(pt_set);seen.update(orb);orbits.append(orb)
	def canonical(a):
		d0,d1,d2=a[3],-a[4],a[5];s=d0+d1+d2
		if s!=0 and not(d0==d1==d2):return s>0 and(d0,d1,d2)>(d1,d2,d0)and(d0,d1,d2)>(d2,d0,d1)
		v1=sig(a);v2=sig(v1);return a==max((a,v1,v2,neg(a),neg(v1),neg(v2)))
	misses=dupes=0
	for orb in orbits:
		n=sum(canonical(v)for v in orb);misses+=n==0;dupes+=n>1
	asm_errors=0;asm_max_ir=0
	if asm:
		from pathlib import Path
		lines=SB._e((Path(__file__).resolve().parent/'kernels_w27.s').read_text(encoding='ascii'));m,k=SB._c([line.replace(r'\()','')for line in lines if line.endswith(':')or not line.startswith('.')])
		for v in pts:
			buf=bytearray(0x10000)
			for i,x in enumerate(v):buf[0x1000+8*i:0x1008+8*i]=(x&((1<<64)-1)).to_bytes(8,'little')
			e=SB.Em(m,buf,ps=4,r0=0xdead0000);e.x[0]=0x1000;e.x[30]=0xdead0000;e.x[31]=0x8000;ir=e.run(pc=k['opt2_cone3_exact_asm'],mx=1000);v1=sig(v);v2=sig(v1);expected=int(v==max((v,v1,v2,neg(v),neg(v1),neg(v2))));asm_errors+=e.x[0]!=expected;asm_max_ir=max(asm_max_ir,ir)
	return{'ok':misses==0 and dupes==0 and len(pts)==len(seen) and asm_errors==0,'points':len(pts),'orbits':len(orbits),'misses':misses,'duplicates':dupes,'asm_errors':asm_errors,'asm_max_ir':asm_max_ir}



def V7000_WITNESSES():
    import math
    import model_bn254_v6 as M
    import pt_pop as PP
    import v20_lat_b2 as V20
    dat=M.load_data();_O=dat['t4_geom'];X,b2,_,_,_,d2=M._a(_O);a1_R2=int(round(1764*V20.RA_PHYS**2*d2));e7=math.log2(a1_R2)
    bz=[math.pi**(k/2.)/math.gamma(k/2.+1.) for k in range(13)];G2=[[0]*12 for _ in range(12)]
    for R in range(6):
        for W in range(6):G2[R][W]=1764*X[R][W];G2[6+R][6+W]=1000*X[R][W]
    WP=V20.ap();aJ=V20.am();_f=V20.FS(str(__import__('pathlib').Path(__file__).resolve().parent/'kernels_w11_dmr.s'));_9=(V20.aj(PP.Ib,False),V20.aj(PP.Ib,True));aN=PP.IM;_E=PP.FD
    def dgs(B,G,st=None,start=0,_sp=math.sumprod):
        n=len(B)
        if st is None:v=[None]*n;gv=[None]*n;u=[[0.]*n for _ in range(n)];r=[0.]*n;start=0
        else:v,gv,u,r=st
        for k in range(start,n):
            ox=list(map(float,B[k]));q=[0.]*n;u[k]=q
            for j in range(k):
                if r[j]>0:
                    z=_sp(ox,gv[j])/r[j];q[j]=z;w=v[j];ox=[_a-z*_b for _a,_b in zip(ox,w)]
            v[k]=ox;tv=[_sp(Gi,ox) for Gi in G];gv[k]=tv;r[k]=_sp(ox,tv)
        return u,r,(v,gv,u,r)
    def lll(B,G,lk=0):
        n=len(B);b=[r[:] for r in B];u,r,st=dgs(b,G);k=max(1,lk);it=0
        while k<n and it<64:
            for j in range(k-1,-1,-1):
                q=round(u[k][j])
                if q:
                    _bk=b[k];_bj=b[j]
                    for i2 in range(len(_bk)):_bk[i2]-=q*_bj[i2]
                    for y in range(j):u[k][y]-=q*u[j][y]
                    u[k][j]-=q
            c=r[k]+sum(u[k][j]**2*r[j] for j in range(lk,k));p=-1
            for x in range(lk,k):
                if c<(255./256.)*r[x]:p=x;break
                c-=u[k][j]**2*r[x]
            if p>=0:b.insert(p,b.pop(k));u,r,st=dgs(b,G,st,p);k=max(lk+1,p);it+=1
            else:k+=1
        for k in range(max(1,lk),n):
            for j in range(k-1,-1,-1):
                q=round(u[k][j])
                if q:
                    _bk=b[k];_bj=b[j]
                    for i2 in range(len(_bk)):_bk[i2]-=q*_bj[i2]
                    for y in range(j):u[k][y]-=q*u[j][y]
        return b
    def core(p_val,_V,a0,dm):
        s_inv=pow(3,-1,p_val);Bp=[1]
        for _ in range(5):Bp.append(Bp[-1]*_V%p_val)
        Gv=[sum(M._w[i][k]*Bp[k] for k in range(6))*s_inv%p_val for i in range(6)];c=Gv+[-a0*x%p_val for x in Gv];g9=(0,1,2,3,4,5,9,10,11);bf=(6,7,8);inv0=pow(c[0],-1,p_val);sym=lambda z:z-p_val if z>p_val//2 else z;H9=[[G2[i][k] for k in g9] for i in g9]
        B9=[[p_val]+[0]*8]+[[sym(-c[x]*inv0%p_val)]+[int(k==q) for k in range(1,9)] for q,x in enumerate(g9[1:],1)];B9=lll(V20.dR(B9,H9)[0],H9);B12=[]
        for row in B9:
            out=[0]*12
            for q,x in enumerate(g9):out[x]=row[q]
            B12.append(out)
        for x in bf:
            out=[0]*12;out[0]=sym(-c[x]*inv0%p_val);out[x]=1;B12.append(out)
        B12,dp,cw=V20.dR(lll(V20.dR(B12,G2,dm)[0],G2,dm),G2,12);q=[(bz[12-k]/bz[12])*2.**(.5*(math.log2(dp[k])-k*e7)) for k in range(1,12)]
        return B12,dp,cw,q
    qbits_all=[(5,5,5,5,8),(5,5,5,5,8),(5,4,4,4,4,8),(4,4,4,4,4,8),(4,4,4,4,4,8),(4,4,4,4,4,7),(4,4,4,4,4,7),(4,4,4,4,3,7),(4,4,3,3,3,3,6),(4,3,3,3,3,3,6),(4,3,3,3,3,3,6),(4,3,3,3,3,2,6),(3,3,3,3,3,2,6),(3,3,3,3,2,2,6)];costs=[];gram=[];ns=4
    for i,qbits in enumerate(qbits_all):
        lo=39.5+i;dm=4 if i<2 else 5 if i<8 else 6;_P=int(2.**lo)|1;_B=int(2.**(lo+1.))|1;au=(_B-_P)//2+1;total=0.;gn=0.
        for g in range(ns):
            _,p,_,a0,_,_,_=V20.dP(20261225,int(lo*2)+100,g,_P,au,X,lll=False);B,dp,cw,q=core(p,V20.dP._z1,a0,dm);_,_,ml,_,aP,_,_=V20._ssk(B,dp,cw,92000+int(lo)*100+g,24,a1_R2,WP,aJ,qbits,dm);U=sum(q[dm:11]);V=sum(q[dm+1:11]);total+=PP.K3L*q[dm-1]+27.3*q[dm]+1.0005*(PP.HX*U+PP.HR*V)+5.32*ml+1.05*aP;gn+=sum(dp)
        costs.append(round(total/ns,3));gram.append(gn/ns)
    bounds=[(39.,41.),(41.,41.5)]+[(41.5+s*(26.25/24),41.5+(s+1)*(26.25/24)) for s in range(24)]+[(67.75,68.25)];eb=[];ebgram=[];g9=(0,1,2,3,4,5,9,10,11);bf=(6,7,8)
    for Z in range(13,20):
        lo,hi=bounds[Z];_P=int(2.**lo)|1;_B=int(2.**hi);_B-=(_B&1)==0;au=(_B-_P)//2+1;aw=.5*(lo+hi);o=next(i for i,aH in enumerate(aN) if aw<=aH);best_total=0.;gn=0.
        for g in range(ns):
            _,p,_,a0,_,_,C=V20.dP(20261223,Z+2,g,_P,au,X,lll=False);_V=V20.dP._z1;y=math.log2(p);s_inv=pow(3,-1,p);Bp=[1]
            for _ in range(5):Bp.append(Bp[-1]*_V%p)
            Gv=[sum(M._w[i][k]*Bp[k] for k in range(6))*s_inv%p for i in range(6)];c=Gv+[-a0*x%p for x in Gv];inv0=pow(c[0],-1,p);sym=lambda z:z-p if z>p//2 else z;state=C.getstate();aK=float(_f['dr_lo']) if y<=53. else float(_f['dr_hi']);best=99.;bestg=0.
            for sa,sb in ((1,1),(2,1),(1,2),(3,1)):
                H9=[[G2[i][k]*(sa if i<6 and k<6 else sb if i>=6 and k>=6 else 1) for k in g9] for i in g9];B9=[[p]+[0]*8]+[[sym(-c[x]*inv0%p)]+[int(k==q) for k in range(1,9)] for q,x in enumerate(g9[1:],1)];B9=lll(V20.dR(B9,H9)[0],H9);B12=[]
                for row in B9:
                    out=[0]*12
                    for q,x in enumerate(g9):out[x]=row[q]
                    B12.append(out)
                for x in bf:
                    out=[0]*12;out[0]=sym(-c[x]*inv0%p);out[x]=1;B12.append(out)
                for lk in (1,2):
                    L,dp,cw=V20.dR(lll(V20.dR(B12,G2,lk)[0],G2,lk),G2,12)
                    if any(L[a][b]!=0 for a in range(lk) for b in bf):continue
                    C.setstate(state);ev=V20._ev1(L,dp,cw,lk,a1_R2,e7,bz,WP,aJ,X,b2,(X,)+tuple(b2),PP.I6(X),tuple(PP.I6(a) for a in b2),PP.KJ(_O)[0],PP.KJ(_O)[1],_f,_9,_E[o],_E[o],64,C,PP.HT,PP.M5,PP.Gl,PP.KV,PP.HX,PP.HR,PP.H4,1.0005,27.2423,28.5,aK,PP.dG,0.,0)
                    if ev is not None and ev[0][0]<best:best=ev[0][0];bestg=sum(dp)
            best_total+=best;gn+=bestg
        eb.append(round(best_total/ns,3));ebgram.append(gn/ns)
    ok=len(costs)==14 and len(eb)==7 and all(math.isfinite(x) and x>0 for x in costs+eb) and all(math.isfinite(x) and x>0 for x in gram+ebgram)
    return {'ok':ok,'slab_costs':costs,'slab_gram_norms':gram,'eb_costs':eb,'eb_gram_norms':ebgram,'slab_shells':14,'eb_bins':7,'samples_per_case':ns}


_V7A=[None]
def V7000_ASM():
    if _V7A[0] is not None:return _V7A[0]
    _r=_V7000_ASM_impl();_V7A[0]=_r;return _r
def _V7000_ASM_impl():
    from pathlib import Path
    import stor_bound as SB
    lines=SB._e((Path(__file__).resolve().parent/'kernels_w27.s').read_text(encoding='ascii'));program,labels=SB._c([line.replace(r'\()','')for line in lines if line.endswith(':')or not line.startswith('.')]);mask=(1<<64)-1
    def run(sym,regs,buf):
        e=SB.Em(program,buf,ps=4,r0=0xdead0000)
        for k,v in regs.items():e.x[k]=v&mask
        e.x[30]=0xdead0000;e.x[31]=0x8000;ir=e.run(pc=labels[sym],mx=1000);return e.x,ir
    be=0;bc=0;bmax=0;table=[((i*19)%23)-11 for i in range(32)]
    for idx in range(-2,20):
        for radius in range(-1,7):
            buf=bytearray(0x10000)
            for i,v in enumerate(table):buf[0x1000+8*i:0x1008+8*i]=(v&mask).to_bytes(8,'little')
            valid=radius>=0 and 0<=idx<=15 and 0<=idx-radius and idx+radius<=15;expected=(table[idx-radius]+table[idx+radius])&mask if valid else 0;regs,ir=run('box3d_lookup_asm',{0:0x1000,1:idx,2:radius,3:0,4:15},buf);be+=regs[0]!=expected or regs[1]!=int(valid);bmax=max(bmax,ir);bc+=1
    se=0;sc=0;smax=0;data=bytes((i*37+11)&255 for i in range(1024))
    for q in range(8):
        for sub in range(16):
            for row,width,bs in ((0,4,(0,1,3,4,7,15,16)),(3,1,(0,1,2,15,16)),(7,2,(0,1,2,3,15,16)),(3,8,(0,7,8,15,16))):
                for b in bs:
                    buf=bytearray(0x10000);buf[0x2000:0x2400]=data;valid=True;strip=sub+b//width
                    if b>=16 or strip>=16:valid=False;expected=0
                    else:
                        off=b%width;addr=(q*8+row)*16+b;expected=data[addr]
                        if off==0 and strip>0 and b>0:expected+=data[addr-1]
                        elif off==width-1 and strip<15 and b+1<16:expected+=data[addr+1]
                    regs,ir=run('slab9d_inner_asm',{0:0x2000,1:row,2:b,3:16,4:width,5:q,6:sub},buf);se+=regs[0]!=expected or regs[1]!=int(valid);smax=max(smax,ir);sc+=1
    for q,sub,row,width in ((8,0,0,4),(0,16,0,4),(0,0,8,4),(0,0,0,0)):
        buf=bytearray(0x10000);buf[0x2000:0x2400]=data;regs,ir=run('slab9d_inner_asm',{0:0x2000,1:row,2:0,3:16,4:width,5:q,6:sub},buf);se+=regs[0]!=0 or regs[1]!=0;smax=max(smax,ir);sc+=1
    return {'ok':be==se==0 and bmax in(17,18) and smax in(35,36),'box_cases':bc,'box_errors':be,'box_max_ir':bmax,'slab_cases':sc,'slab_errors':se,'slab_max_ir':smax}
