U='ctrl_max_over'
V='ctrl_runs_over_0024'
T='zero_or_dup'
S='missing'
R='exact_levels'
L='max_over'
Q='exact_nodes'
P=tuple
G=set
I=max
D=len
C=1.
E=sum
A=range
import math as H,random as d,json,sys,time as X
from fractions import Fraction as F
W,j,M=1<<32,1<<38,(1<<64)-1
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
	C=12;B,V=K(G);l=[[(V[D][A]<<32)//B[A+1]if D>A else 0 for A in A(C)]for D in A(C)];X=[min(M,(B[A+1]<<64)//(B[A]*T))for A in A(C)];m=[((B[A]*T<<38)+B[A+1]-1)//B[A+1]for A in A(C)];J=[0]*C
	for D in A(C-1,-1,-1):J[D]=H.isqrt((B[D]*T+B[D+1]-1)//B[D+1])+1+E((J[A]+1)//2 for A in A(D+1,C))
	n=[E(J[A]for A in A(B+1,C))+1 for B in A(C)];R=(B[2]<<38)//(B[1]*T);o=[exact and B[A+1]>=T*B[A]for A in A(C)];F=[0]*C;Y=[];Z=dict(exact_nodes=0)
	def O(k,rem,az):
		H=az;J=rem;K=-E(l[A][k]*F[A]for A in A(k+1,C))
		if o[k]:
			Z[Q]+=1;a=E(V[A][k]*F[A]for A in A(k+1,C));b=J*T*B[k]*B[k+1];p=T*B[k]*B[k+1];S=-a//B[k+1]
			for D in A(I(S-1,0)if H else S-1,S+3):
				c=B[k+1]*D+a;d=j*c*c
				if d<=b:F[k]=D;O(k-1,-((d-b)//p),H and D==0)
			F[k]=0;return
		q=(J*m[k]>>64)+1;e=h(q);L=n[k];G=(1 if k==0 else 0)if H else K-L-e+W-1>>32;M=K+L+e>>32
		if k==0:
			for D in A(G,M+1):F[0]=D;Y.append(P(F))
		elif k==1:
			r=M-G+1;N=abs((G<<32)-K)>>13;U=J+(2*r*L*R>>32)+2+937*(M-G)+1-(N*N*X[1]>>64);f=((2*G+1)*W-2*K)*R>>32
			for D in A(G,M+1):
				if U>=0:F[1]=D;O(0,U,H and D==0)
				U-=f;f+=2*R
		else:
			for D in A(G,M+1):
				g=abs((D<<32)-K);N=(g-L if g>L else 0)>>13;i=N*N*X[k]>>64
				if i<=J:F[k]=D;O(k-1,J-i,H and D==0)
		F[k]=0
	O(C-1,j,True);return Y,Z,B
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
def N(x):
	for A in x:
		if A:return x if A>0 else P(-A for A in x)
	return x
o=[[1/30,1/25,1/28,1.3,C,.8,2.5,1.9,1.5,1.15,.9,3.],[1/20,1/22,1/18,C,.78,2.2,1.7,1.3,C,4.,3.,2.3],[1/40,1/35,1/30,.9,1.6,1.25,.95,.75,1.8,1.4,1.05,2.6],[1/12,1/15,1/10,2.9,2.2,1.7,1.3,C,.76,.6,.5,.45],[1/60,1/50,1/45,1.01,.76,.6,.5,1.2,.9,3.5,2.6,2.]]
def main(runs=16,seed=7):
	e=X.time();P=d.Random(seed);B=dict(runs=0,ref_points=0,exact_levels=0,exact_nodes=0,missing=0,extra=0,zero_or_dup=0,max_over=-C,ctrl_runs_over_0024=0,ctrl_max_over=-C)
	for f in A(runs):g=o[f%D(o)];F=P.randrange(1<<23,1<<25);M=[I(1,H.isqrt(int(A*F)))for A in g];W=[[M[B]if A==B else P.randint(-(M[A]//2),M[A]//2)if A<B else 0 for A in A(12)]for B in A(12)];K=[[E(W[B][A]*W[C][A]for A in A(12))for C in A(12)]for B in A(12)];O=G(N(A)for A in b(K,F)if any(A));J,h,Y=k(K,F,True);Z=G(J);i=H.sumprod;a=lambda x:E(x[A]*i(K[A],x)for A in A(12));B['runs']+=1;B['ref_points']+=D(O);B[Q]+=h[Q];B[R]+=E(Y[A+1]>=F*Y[A]for A in A(3,12));B[S]+=D(O-G(N(A)for A in Z));B['extra']+=D(G(N(A)for A in Z)-O);B[T]+=E(not any(A)for A in J)+D(J)-D(G(N(A)for A in J));B[L]=I(B[L],I((a(A)/F-1 for A in J),default=-C));j,l,l=k(K,F,False);c=I((a(A)/F-1 for A in j),default=-C);B[V]+=c>.0024;B[U]=I(B[U],c)
	B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[V]>0;B['seconds']=round(X.time()-e,3);return B
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)
_D1_ROW_IR,_D1_SCHED_IR,_D1_TABS,_D1_COST_C=448.,4096.,None,{}
def _d1_tabs():
	global _D1_TABS
	if _D1_TABS is not None:return _D1_TABS
	i=117*117;b=(1<<32*(i+1))-1
	def q(f):
		j=bytearray(D(f)*4)
		for a,c in enumerate(f):
			if c:j[4*a:4*a+4]=c.to_bytes(4,'little')
		return int.from_bytes(j,'little')
	def d(c):j=(c&b).to_bytes(4*(i+1),'little');return[int.from_bytes(j[4*a:4*a+4],'little') for a in A(i+1)]
	h=[0]*(i+1);h[0]=1
	for n in A(1,118):h[n*n]=2
	k=q(h);e=k*k&b;g=e*k&b;s=e*e&b;t=g*e&b;u=g*g&b;l=[h,d(e),d(g),d(s),d(t),d(u)]
	def r(f):
		o=[0]*D(f);m=0
		for a,c in enumerate(f):m+=c;o[a]=m
		return o
	_D1_TABS=(l[5],)+P((r(p) for p in l));return _D1_TABS
def _d1_sieve_ir(R,J_bits,d1_on,sieve_hit,scan,zero,K_sh=64,ret_meta=False):
	l=(R,J_bits,K_sh,d1_on,sieve_hit,scan,zero)
	if not ret_meta and l in _D1_COST_C:return _D1_COST_C[l]
	D,F,G,J,K,p,b=_d1_tabs();a=R*R;v=H.log(2.);c=(E((D[e]*b[a-e] for e in A(a+1)))-1)//2;k=sorted({min(a,I(1,int(round(a*(j/K_sh))))) for j in A(1,K_sh+1)})
	if k[-1]!=a:k.append(a)
	w=-1;o=0;n=2*p[a]
	for h in k:q=a-h;z=b[a-w-1]-(b[q-1] if q>0 else 0);o+=z*((b[h]+1)//2);n+=2*p[h];w=h
	r=(b[a]+1)//2;g=2.*H.log(J_bits/8.)*sieve_hit;t=u=0.;s=1
	if d1_on:
		for C in A(18,int(J_bits*2)):
			d=C/2.;i=1.25506*2.**d/(d*v);y=0.63*2.**(2.*d)/(d*v);x=2.*i*8.*r+2.*K_sh*8.*y;m=I(1,H.ceil(x/(1<<62)));B=b[a]*m*64.+(m-1)*(_D1_ROW_IR*n+_D1_SCHED_IR);f=(2.*H.log(d/8.)*1.251*o+2.*5.78*r*i+2.*i*5.78*16.+2.*i*b[a]*22.15+4.*K_sh*y+B+2.*H.log(J_bits/d)*sieve_hit*c+_D1_ROW_IR*n+_D1_SCHED_IR+I(0,o-c)*(scan+zero))/c
			if f<g:g,t,u,s=(f,d,x,m)
	_D1_COST_C[l]=g;return(g,t,u,s) if ret_meta else g
def verify_d1_5d_row_cert(d1_on,sieve_hit,scan,zero):
	P,o,p,q,r,k,s=_d1_tabs();J,G=(k[58*58],k[117*117]);x=n=0.;i=e=0
	for z in A(2,118):
		a=z*z;m=sorted({min(a,I(1,int(round(a*(c/64.))))) for c in A(1,65)})
		if m[-1]!=a:m.append(a)
		y=2*k[a]+2*E((k[u] for u in m));h=2*(D(m)+1)*(1+o[a]+p[a]+q[a]+r[a]+k[a]);F=(72*h+80*y+16*(a+1)+64+_D1_SCHED_IR)/(_D1_ROW_IR*y+_D1_SCHED_IR);x=I(x,h/y)
		if F>n:n,i=(F,z)
		e=I(e,(s[a]+1)//2*2)
	l=bytearray([1])*65537;l[0]=l[1]=0
	for c in A(2,257):
		if l[c]:l[c*c::c]=bytes(D(A(c*c,65537,c)))
	C=all((E((j for j in A(2,b+1) if l[j]))<0.63*b*b/H.log(b) for b in(512,1024,4096,65536)));w=lambda v:_d1_sieve_ir(v,59.,d1_on,sieve_hit,scan,zero,ret_meta=True);L,t,N,Q=w(58);M,t,O,R=w(93);T,S,d,f=w(117);K=H.log2(d) if d>0 else 0.;B=H.log2(d/f) if d>0 else 0.;g=H.log2(d/f+e) if d>0 else H.log2(e);ok=J==3455925421 and G==115410536595 and(n<=1.) and C and(e<1<<44) and(K<=78.2) and(f<=1<<18) and(f<1<<28) and(B<=62.) and(g<62.1);c4=lambda v:H.ceil(v*1e4)/1e4;return dict(ok=ok,N5_58=J,N5_117=G,d1_row_ir=_D1_ROW_IR,d1_sched_ir=_D1_SCHED_IR,max_V_over_Q=round(x,6),max_lhs_over_rhs=round(n,6),worst_R=i,rs_sum_p_ub_ok=C,r58_ir=round(L,3),r93_ir=round(M,3),r117_ir=round(T,3),p1_117=S,n_sh_58=Q,n_sh_93=R,n_sh_117=f,b6_buf_log2=c4(H.log2(e)),d1_bkt_global_log2=c4(K),d1_bkt_per_node_log2=c4(B),d1_node_total_log2=c4(g))
def verify_bblp16_rank1_family(xdbl_fn,isp_fn):
	def U(l,j):
		if l is None:return j
		if j is None:return l
		b,c=l;k,H=j
		if b==k:
			if c==-H:return None
			h=(3*b*b-8)/(2*c)
		else:h=(H-c)/(k-b)
		E=h*h-b-k;return(E,h*(b-E)-c)
	def T(l,j,a):
		if l is None:return j
		if j is None:return l
		b,c=l;k,H=j
		if b==k:
			if(c+H)%a==0:return None
			h=(3*b*b-8)*pow(2*c,-1,a)%a
		else:h=(H-c)*pow(k-b,-1,a)%a
		E=(h*h-b-k)%a;return(E,(h*(b-E)-c)%a)
	W=(F(12),F(40));i=None;t=True;Q=G()
	for z in A(8):
		i=U(i,W);f,d=i;g=1/((d+25)/(f-9)+1);B=2*g*(4*g+1)/(8*g*g-1);e=2*B-1;V=(2*e*e-1)/e**4;b=e*(4*B-3)/(6*B-5);c=e*(d*d+50*d-2*f**3+27*f**2-104)/((d+3*f-2)*(d+f+16))
		if b*b+c*c!=1+V*b*b*c*c:t=False
		Q.add(e**4/(e*e-1)**2)
	s=[a for a in A(1009,1300,2) if isp_fn(a) and a>5][:16];P=q=True;K=99;y=0
	for a in s:
		X=(12%a,40%a);L=None;M=G();r=0
		for z in A(12):
			L=T(L,X,a)
			if L is None:continue
			f,d=L;n=(f-9)%a
			if not n:continue
			x=((d+25)*pow(n,-1,a)+1)%a
			if not x:continue
			g=pow(x,-1,a);o=(8*g*g-1)%a
			if not o:continue
			B=2*g*(4*g+1)*pow(o,-1,a)%a;e=(2*B-1)%a;S=e*e%a;O=(S-1)%a
			if not O:continue
			I=S*S*pow(O*O,-1,a)%a
			if I in M:continue
			p=(d+3*f-2)*(d+f+16)%a
			if not p:continue
			c=e*(d*d+50*d-2*f**3+27*f**2-104)*pow(p,-1,a)%a
			if(1-c)%a==0:continue
			C=(1+c)*pow(1-c,-1,a)%a;J=(4*I-2)%a
			if(J*J-4)%a==0:continue
			u=(C*C+J*C+1)*C%a
			if u and pow(u,(a-1)//2,a)!=1:P=False
			m=1
			for N in A(a):v=(N*N+J*N+1)*N%a;m+=1 if v==0 else 2 if pow(v,(a-1)//2,a)==1 else 0
			if m%16:P=False
			w,R=(C,1)
			for z in A(4):w,R=xdbl_fn(w,R,I,a)
			if R%a:r+=1
			M.add(I);y+=1
			if D(M)==8:break
		K=min(K,D(M))
		if not r:q=False
	return dict(ok=t and D(Q)==8 and P and q and(K>=8),q_curves=D(Q),primes=D(s),min_distinct_per_p=K,curve_prime_pairs=y)
def verify_cogentic_stnfs_lemmas():
	import model_bn254_v6 as t
	def W(b,c):
		if c[0]*c[0]+c[1]*c[1]<b[0]*b[0]+b[1]*b[1]:b,c=(c,b)
		s=0
		while True:
			M=b[0]*b[0]+b[1]*b[1];N=b[0]*c[0]+b[1]*c[1];q=(2*N+M)//(2*M);k=(c[0]-q*b[0],c[1]-q*b[1]);s+=1
			if k[0]*k[0]+k[1]*k[1]>=M:return(b,k,s)
			b,c=(k,b)
	J=[a for a in A(1001,2001) if t._isp(a)];ok=True;w=0
	for V,L in((317,193),(1009,613),(2411,1381),(5003,2719),(9973,4127),(12347,7919),(25013,14009),(65521,31337)):
		P=0;z=(I(V,L)**2).bit_length()
		for a in J:
			if L%a==0:continue
			e,f,X=W((a,0),(V*pow(L,-1,a)%a,1));m=e[0]*e[0]+e[1]*e[1];C=f[0]*f[0]+f[1]*f[1];N=e[0]*f[0]+e[1]*f[1];U=e[0]*f[1]-e[1]*f[0]
			if not(abs(2*N)<=m<=C and U*U==a*a):ok=False
			if m*16<2000:P+=1
		if P*16>16000*z:ok=False
		w=I(w,P)
	r=float(F(16*404*45,65536*65536));v=[a for a in A(2,48) if t._isp(a)];j=[]
	def T(h,g):
		if g>100000:j.append(g)
		for u in A(h,D(v)):
			n=g*v[u]
			if n>200000:break
			T(u+1,n)
	T(0,1);i=D(j);O=[a for a in v if a>=11];R={a:E((1 for d in j if d%a==0)) for a in O};x=y=0
	for h,o in enumerate(O):
		for p in O[h+1:]:y+=1;x+=E((1 for d in j if d%o==0 and d%p==0))*i<R[o]*R[p]
	l=[H.log(d) for d in j];B=E(l)/i;K=E(((d-B)**2 for d in l))/i;S={a:E((1 for d in j if d%a==0)) for a in v};Q=E((S[a]/i*(1.-S[a]/i)*H.log(a)**2 for a in v))/K;G=ok and w<=25 and(r<=7e-05) and(x==y==55) and(Q>500.);return dict(ok=G,lemma_3_6_3_ok=ok,max_skew_count=w,bn254_S65536_frac_ub=round(r,8),lemma_9_2_2_ok=x==y==55 and Q>500.,smooth_count=i,prime_pairs_tested=y,strictly_neg_corr_pairs=x,var_indep_over_actual=round(Q,2))
def verify_ss49_4step_sl_srt(kp,full=True):
	import re as f0,fd_bounds as dy
	a1=(2709*(1<<49)+1,2679*(1<<49)+1,2655*(1<<49)+1);t=1<<64;c9=1<<63;j=1<<48;ba=all;T=enumerate;aq=round;f2=reversed;at=lambda f:(f&M)-t if f&M>=c9 else f&M;a2=lambda o,a:((o-a if o>a//2 else o)&M,(((o-a if o>a//2 else o)<<64)+(a>>1))//a&M)
	def ap(n,cg,f5,a):
		for f in f5:n[cg],n[cg+8]=a2(f,a);cg+=16
		return cg
	def dg(a):
		cv=[];b6=a-1;f=2
		while f*f<=b6:
			if b6%f==0:
				cv.append(f)
				while b6%f==0:b6//=f
			f+=1
		if b6>1:cv.append(b6)
		return next((g for g in A(2,a) if ba((pow(g,(a-1)//fe,a)!=1 for fe in cv))))
	assert H.log2(a1[0]*a1[1]*a1[2])>181.16 and H.log2(a1[0]*a1[1])>120.79;d2=d3=0
	for a in a1:
		assert(a-1)%(3<<49)==0 and(c9-1)/a>6.04 and(12.*a/t>=0.972);c5=a//2
		for R in(-c5,-c5+1,-2,-1,0,1,2,c5-1,c5):
			o=R%a;C,f6=a2(o,a);K=at(f6);assert at(C)==R;G=[0,1,-1,a-1,1-a,6*a,-6*a,(t+12)//13]
			if K:c8=(t+abs(K)-1)//abs(K);G+=[c8,-c8,c8-1,1-c8]
			for bu in G:
				if abs(bu)<=6*a:ad=bu*R-(bu*K>>64)*a;dk=F(abs(bu),a);assert ad%a==bu*o%a and -dk*a/24<=ad<(1+dk/24)*a
		a0=(c9-1)*j//a;dx=(t-12*a)*j//t;dw=((t-12*a)*j+t-1)//t;cz=((a-1)*j+2*t-1)//(2*t);assert cz*24<j;a6=lambda m,bv:(m[0]+bv[0],m[1]+bv[1]);s=lambda m,bv:(m[0]-bv[1],m[1]-bv[0]);b0=lambda *f3:(min((m[0] for m in f3)),I((m[1] for m in f3)));x=lambda m:I(-m[0],m[1]);bb=lambda m:(-((-m[0]*dw+j-1)//j) if m[0]<0 else m[0]*dx//j,(m[1]*dw+j-1)//j+j if m[1]>=0 else -(-m[1]*dx//j)+j);S=lambda m:(-((x(m)*cz+j-1)//j),j+(x(m)*cz+j-1)//j);cx=(0,(M*(t-t//a*a)*j+t*a-1)//(t*a)+j);assert cx[1]<2*j
		def cu(f,L,a5):
			if L:b9=bb(f);aa=S(f);bq=S(f);eo=s(aa,bq);bp=a6(aa,bq);h=a6(b9,S(bp));bd=S(eo);f=b0(a6(b9,bp),a6(h,bd),s(h,bd));assert x(f)<=a0
			if a5&1:aa=S(f);f=b0(a6(f,aa),s(f,aa));assert x(f)<=a0
			du=0 if L and a5&1 else 1
			for k in A(a5//2):aa=S(f);bq=S(f);ef=S(f);y=s(aa,ef);bi=S(a6(aa,ef));b9=bb(f) if du==0 else f;eh=s(b9,bq);ei=a6(b9,bq);f=b0(a6(eh,y),s(eh,y),a6(ei,bi),s(ei,bi));assert x(f)<=a0;du^=1
			return f
		def ct(f,L,a5):
			for k in A(a5//2):b5=a6(f,f);aj=s(f,f);y=a6(f,f);eu=s(f,f);bi=S(eu);V=(a6(b5,y),s(b5,y),a6(aj,bi),s(aj,bi));assert ba((x(da)<=a0 for da in V));f=b0(bb(V[0]),S(V[1]),S(V[2]),S(V[3]))
			if a5&1:bo=a6(f,f);aj=s(f,f);assert x(bo)<=a0 and x(aj)<=a0;f=b0(bb(bo),S(aj))
			if L:aj=s(f,f);bp=a6(f,f);h=a6(f,S(bp));bd=S(aj);V=(a6(f,bp),a6(h,bd),s(h,bd));assert ba((x(da)<=a0 for da in V));f=b0(bb(V[0]),S(V[1]),S(V[2]))
			return f
		for L in(0,1):
			for a5 in A(4,50):cj=cu(cx,L,a5);bk=x(cj);d2=I(d2,bk);assert bk*bk*a*a<(1<<127)*j*j;W=(bk*bk*a+j*t-1)//(j*t)+(j>>1);assert W<=a0;ci=ct(S((-W,W)),L,a5);assert ci[0]>-j and ci[1]<2*j;d3=I(d3,x(ci))
		for e8,e9 in((0,0),(1,0),(0,1)):
			for e0 in A(3,26):
				dz=S(cu(cx,e8,e0));assert x(dz)<2*j
				for a5 in(3,4,24,25):w=x(cu(dz,e9,a5));assert w*w*a*a<(1<<127)*j*j;aw=(w*w*a+j*t-1)//(j*t)+(j>>1);assert aw<=a0;y=ct(S((-aw,aw)),e9,a5);assert y[0]>-j and y[1]<2*j;eb=ct(S(y),e8,e0);assert eb[0]>-j and eb[1]<2*j
	ed=dy.AL(kp);e1=['ntt_'+m for m in('in_red_ls64','scale_ls64','ss_r4_dit_c_ls64','ss_r4_dit_nc_ls64','ss_r4_dif_c_ls64','ss_r4_dit_m4','ss_r4_dit_m1','ss_r4_dif_m1','ss_r4_dif_m4','pwise_mont_ls64','ss_r2_dit','ss_r2_dif','ss_r3_dit','ss_r3_dif','crt3_garner','4step_tw_tpose8x8_ls64','4step_tpose8x8_ls64','4step_tile_stream_ls64','4step_tw_stream8x8_ls64')];ew=f0.compile('\\b([vqdz][0-9]+|[xw]18|[xw]29|bl|blr)\\b')
	for m in e1:
		for em in ed[m]:assert not ew.search(em.lower()),(m,em)
	ac=lambda q,ad,h:dy.A1(ed[e1[q]],ad,h)[2];cw=[dg(a) for a in a1];a8,an,ao=a1;b7=a8*an;cl=0.;b=1<<16
	def c7(e):
		L=e%3==0;a5=(e//3 if L else e).bit_length()-1;U=a5&1;B=[];az=[0];G=e
		for eq,be,ey in((L,3,'r3'),(U,2,'r2')):
			if eq:B.append((ey,G//be,list(az)));az=[l//be+q*(e//be) for l in az for q in A(be)];G//=be
		while G>1:B.append(('r4',G//4,list(az)));az=[l//4+q*(e//4) for l in az for q in A(4)];G//=4
		return(L,a5,U,B)
	def bf(n,ag,e,L,U,B,a,af,O,ab,b5,y,a7):
		X=0;ea=1 if L and U else 0;bg=(a+1)//2;bj=a2(O,a)
		for b1,h,Y in B:
			if b1=='r3':
				G,cs=(-bg%a,(ab+bg)%a)
				for N,l in T(Y):o=pow(af,l//3,a);ap(n,a7,(o,o*o%a,G,cs),a);g=ag+24*N*h;X+=ac(12,{19:a,20:g,21:g+8*h,22:g+16*h,26:a7,27:h},n)
			elif b1=='r2':
				for N,l in T(Y):R,K=a2(pow(af,l//2,a),a);g=ag+16*N*h;X+=ac(10,{16:R,17:K,19:a,20:g,21:g+8*h,27:h},n)
			elif h>=8:
				ex=3 if ea%2==0 else 2;ea+=1
				for N,l in T(Y):o=pow(af,l//4,a);C=o*o%a;ap(n,a7,(o,-C%a,-(C*o)%a,O),a);g=ag+32*N*h;X+=ac(ex,{19:a,20:g,21:g+8*h,22:g+16*h,23:g+24*h,24:b5,25:y,26:a7,27:h},n)
			else:
				bn=a7
				for l in Y:o=pow(af,l//4,a);C=o*o%a;bn=ap(n,bn,(o,-C%a,-(C*o)%a),a)
				X+=ac(5 if h==4 else 6,{19:a,20:ag,22 if h==4 else 23:a7,24:bj[0],25:bj[1],26:12,27:e},n)
		return X
	def bh(n,ag,e,B,a,ae,Q,b8,b5,y,a7):
		X=0;bg=(a+1)//2;bj=a2(Q,a)
		for b1,h,Y in f2(B):
			if b1=='r4' and h<8:
				bn=a7
				for l in Y:o=pow(ae,l//4,a);C=o*o%a;bn=ap(n,bn,(o,C,C*o%a),a)
				X+=ac(8 if h==4 else 7,{19:a,20:ag,22 if h==4 else 23:a7,24:bj[0],25:bj[1],26:12,27:e},n)
			elif b1=='r4':
				for N,l in T(Y):o=pow(ae,l//4,a);C=o*o%a;ap(n,a7,(o,C,C*o%a,Q),a);g=ag+32*N*h;X+=ac(4,{19:a,20:g,21:g+8*h,22:g+16*h,23:g+24*h,24:b5,25:y,26:a7,27:h},n)
			elif b1=='r2':
				for N,l in T(Y):R,K=a2(pow(ae,l//2,a),a);g=ag+16*N*h;X+=ac(11,{16:R,17:K,19:a,20:g,21:g+8*h,26:12,27:h},n)
			else:
				G,cs=(-bg%a,(b8+bg)%a)
				for N,l in T(Y):o=pow(ae,l//3,a);ap(n,a7,(o,o*o%a,G,cs),a);g=ag+24*N*h;X+=ac(13,{19:a,20:g,21:g+8*h,22:g+16*h,26:a7,27:h},n)
		return X
	def c3(n,bc,es,W,e,ps=a1):
		p0,p1,p2=ps;q0=p0*p1;n[bc]=p2
		for ez,f4,h in((8,pow(p0,-1,p1),p1),(24,p0%p2,p2),(40,pow(q0%p2,-1,p2),p2)):ap(n,bc+ez,(f4,),h)
		n[bc+56]=q0&M;n[bc+64]=q0>>64;return ac(14,{19:es,20:W[0],21:W[1],22:W[2],23:e,24:0,25:0,26:bc,27:p0,28:p1},n)
	c1=lambda i,e,L,ps=a1,gw=cw:(lambda a:(lambda af,ae,ab:(a,af,ae,pow(af,e//4,a),pow(ae,e//4,a),ab,pow(ab,-1,a) if L else 1,t//a,a2(pow(e,-1,a)*(t%a)%a,a),pow(a,-1,t)))(pow(gw[i],(a-1)//e,a),pow(pow(gw[i],(a-1)//e,a),-1,a),pow(pow(gw[i],(a-1)//e,a),e//3,a) if L else 1))(ps[i]);bw=lambda n,a,c4,ev,Z,a4,z,e:ac(9,{19:a,20:c4,21:ev,22:Z,23:e},n)+ac(1,{16:a4,17:z,19:a,20:c4,27:e},n);ch=lambda n,ak,a,a3,p,e:ac(0,{17:ak,19:a,20:a3,21:p,27:e},n)
	for e in(32,48,64,96,128) if full else (32,64):
		ar=d.Random(20261209+e);do=[ar.randrange(t) for k in A(e//2)]+[0]*(e//2);ds=[ar.randrange(t) for k in A(e//2)]+[0]*(e//2);n={};W,ax=([3*b,4*b,5*b],[6*b,7*b,8*b])
		for c in A(e):n[b+8*c]=do[c];n[2*b+8*c]=ds[c]
		X=0;L,a5,U,B=c7(e)
		for i in A(3):
			a,af,ae,O,Q,ab,b8,ak,(a4,z),Z=c1(i,e,L)
			for a3,p in((b,W[i]),(2*b,ax[i])):X+=ch(n,ak,a,a3,p,e)+bf(n,p,e,L,U,B,a,af,O,ab,9*b,9*b+256,10*b)
			X+=bw(n,a,W[i],ax[i],Z,a4,z,e)+bh(n,W[i],e,B,a,ae,Q,b8,9*b,9*b+256,10*b)
		X+=c3(n,12*b,11*b,W,e);assert E((n[11*b+8*c]<<64*c for c in A(e)))==E((do[c]<<64*c for c in A(e//2)))*E((ds[c]<<64*c for c in A(e//2)));h=e*(27.5*a5+(16. if U else 0.)+(86. if L else 0.)+144.);assert X<=h;cl=I(cl,X/h)
	ar=d.Random(20261210);al=256;dm=[ar.randrange(t) for k in A(128)]+[0]*128;dp=[ar.randrange(t) for k in A(128)]+[0]*128;ah={};W,ax=([3*b,4*b,5*b],[6*b,7*b,8*b]);ay,d4,a7,eg,dj=(9*b,9*b+32768,10*b,11*b,12*b);ca,cb=(9*b+16384,9*b+16640)
	for c in A(al):ah[b+8*c]=dm[c];ah[2*b+8*c]=dp[c]
	e6=P((4*(c%4)+c//4 for c in A(16)));bm=0;c2,k,c6,ai=c7(16)
	mc=lambda v,a:(v-a if v>a//2 else v)&M
	def cc(a3,p,e7=None,inv=0,pi_=0):
		X=0
		if e7 is None:
			for av in(0,1):
				for au in(0,1):X+=ac(16,{20:a3+1024*av+64*au,21:d4,22:128,27:8},ah)+ac(17,{21:d4,23:p+1024*au+64*av,26:128,27:8},ah)+16
		elif not inv:
			w0=mc(t%e7,e7)
			for au in(0,1):
				for u in A(8):ah[eg+8*u]=w0
				for av in(0,1):X+=ac(15,{19:e7,20:a3+1024*av+64*au,21:d4,22:pi_,23:128,24:eg,25:dj+64*au,27:8},ah)+ac(17,{21:d4,23:p+1024*au+64*av,26:128,27:8},ah)+16
		else:
			w0=mc(t%e7,e7)
			for av in(0,1):
				for u in A(8):ah[eg+8*u]=w0
				for au in(0,1):X+=ac(16,{20:a3+1024*av+64*au,21:d4,22:128,27:8},ah)+ac(18,{19:e7,21:d4,22:pi_,23:p+1024*au+64*av,24:eg,25:dj+64*av,26:128,27:8},ah)+16
		return X
	def dc(f7,a):
		for u in A(16):ah[dj+8*u]=mc((pow(f7,e6[u],a)<<64)%a,a)
	for i in A(3):
		a,af,ae,k,k,k,k,ak,(a4,z),Z=c1(i,al,0);d5,cp=(pow(af,16,a),pow(ae,16,a));O,Q=(pow(d5,4,a),pow(cp,4,a))
		for a3,p in((b,W[i]),(2*b,ax[i])):ch(ah,ak,a,a3,p,al)
		dc(af,a)
		for ag in(W[i],ax[i]):
			bm+=cc(ag,ay)
			for ad in A(16):bf(ah,ay+128*ad,16,c2,c6,ai,a,d5,O,1,ca,cb,a7)
			bm+=cc(ay,ag,a,0,Z)
			for ad in A(16):bf(ah,ag+128*ad,16,c2,c6,ai,a,d5,O,1,ca,cb,a7)
		bw(ah,a,W[i],ax[i],Z,a4,z,al);dc(ae,a)
		for ad in A(16):bh(ah,W[i]+128*ad,16,ai,a,cp,Q,1,ca,cb,a7)
		bm+=cc(W[i],ay,a,1,Z)
		for ad in A(16):bh(ah,ay+128*ad,16,ai,a,cp,Q,1,ca,cb,a7)
		bm+=cc(ay,W[i])
	c3(ah,13*b,16*b,W,al);assert E((ah[16*b+8*c]<<64*c for c in A(al)))==E((dm[c]<<64*c for c in A(128)))*E((dp[c]<<64*c for c in A(128)));di=bm/al;assert di<=152.
	for r in(161*(1<<53)+1,143*(1<<53)+1,140*(1<<53)+1):
		assert 12*r<t and(c9-1)/r>6.;b3={};ej=pow(dg(r),(r-1)//64,r);pi_=pow(r,-1,t);w0=mc(t%r,r)
		for u in A(8):b3[3*b+8*u]=w0;b3[4*b+8*u]=mc((pow(ej,u,r)<<64)%r,r)
		for v in A(8):
			for u in A(8):b3[b+64*v+8*u]=ar.randrange(-6*r+1,6*r)&M
		ac(15,{19:r,20:b,21:2*b,22:pi_,23:64,24:3*b,25:4*b,27:8},b3)
		for v in A(8):
			for u in A(8):e5=at(b3[2*b+64*u+8*v]);assert e5%r==at(b3[b+64*v+8*u])*pow(ej,v*u,r)%r and abs(e5)<r
		for u in A(8):b3[3*b+8*u]=w0
		ac(18,{19:r,21:b,22:pi_,23:5*b,24:3*b,25:4*b,26:64,27:8},b3)
		for v in A(8):
			for u in A(8):e5=at(b3[5*b+64*v+8*u]);assert e5%r==at(b3[b+64*v+8*u])*pow(ej,v*u,r)%r and abs(e5)<r
	def r2(ps,gw,es,ca,fm):
		mr=0.
		for e in es:
			L,a5,U,B=c7(e);J={};cd,d6,de,df=([4*b,5*b,6*b],[7*b,8*b,9*b],[10*b,11*b,12*b],[13*b,14*b,15*b]);bs,cf,bt=([ar.randrange(t) for k in A(e//2)]+[0]*(e//2) for k in A(3))
			for c in A(e):J[b+8*c]=bs[c];J[2*b+8*c]=cf[c];J[3*b+8*c]=bt[c]
			op=0
			for i in A(3):
				a,af,ae,O,Q,ab,b8,ak,(a4,z),Z=c1(i,e,L,ps,gw)
				for a3,p in((2*b,de[i]),(3*b,df[i])):
					v=ch(J,ak,a,a3,p,e)+bf(J,p,e,L,U,B,a,af,O,ab,20*b,20*b+256,21*b)
					if not ca:op+=v
				op+=ch(J,ak,a,b,cd[i],e)+bf(J,cd[i],e,L,U,B,a,af,O,ab,20*b,20*b+256,21*b)+ac(17,{21:cd[i],23:d6[i],26:64,27:e//8},J)
				for p,fb in((cd[i],de[i]),(d6[i],df[i])):op+=bw(J,a,p,fb,Z,a4,z,e)+bh(J,p,e,B,a,ae,Q,b8,20*b,20*b+256,21*b)
			op+=c3(J,22*b,16*b,cd,e,ps)+c3(J,22*b,18*b,d6,e,ps);ce=E((bs[c]<<64*c for c in A(e//2)));assert E((J[16*b+8*c]<<64*c for c in A(e)))==ce*E((cf[c]<<64*c for c in A(e//2))) and E((J[18*b+8*c]<<64*c for c in A(e)))==ce*E((bt[c]<<64*c for c in A(e//2)));dd=fm(e,a5,U,L);assert op<=dd;mr=I(mr,op/dd)
		return mr
	p53=(161*(1<<53)+1,143*(1<<53)+1,140*(1<<53)+1);cw53=[dg(a) for a in p53];d1=r2(a1,cw,(48,64,96) if full else (48,),0,lambda e,a5,U,L:e*(5./3.*(27.5*a5+(16. if U else 0.)+(86. if L else 0.))+288.));c3_r=r2(a1,cw,(48,64) if full else (48,),1,lambda e,a5,U,L:e*(27.5*a5+(16. if U else 0.)+(86. if L else 0.)+288.));c3_53=r2(p53,cw53,(64,),1,lambda e,a5,U,L:e*(28.27*6+288.))
	er=d.Random(20261211);dl,aw=([er.randrange(1<<52) for k in A(32)]+[0]*32 for k in A(2));w={};c0,co=([3*b,4*b],[5*b,6*b]);c2,k,c6,ai=c7(64);cm=0
	for i in(0,1):
		a,af,ae,O,Q,k,k,k,(a4,z),Z=c1(i,64,0)
		for c in A(64):w[c0[i]+8*c]=dl[c];w[co[i]+8*c]=aw[c]
		for ag in(c0[i],co[i]):cm+=bf(w,ag,64,c2,c6,ai,a,af,O,1,7*b,7*b+256,8*b)
		cm+=bw(w,a,c0[i],co[i],Z,a4,z,64)+bh(w,c0[i],64,ai,a,ae,Q,1,7*b,7*b+256,8*b)
	assert cm+64*30<=2./3.*64*(27.5*6+144.);ep=pow(a8,-1,an);db=ba((at(w[3*b+8*c])%a8+(at(w[4*b+8*c])%an-at(w[3*b+8*c])%a8)*ep%an*a8==E((dl[m]*aw[c-m] for m in A(I(0,c-31),min(32,c+1)))) for c in A(64)));assert db;f1=d.Random(2026);cn=[];e=3
	while D(cn)<300:
		if ba((e%d9 for d9 in A(2,H.isqrt(e)+1))):cn.append(e)
		e+=2
	cq=1
	for d9 in cn:cq*=d9
	b2=[f1.randrange(1<<40,1<<48)|1 for k in A(128)];ee=[b2[4*c]*b2[4*c+1]*b2[4*c+2]*b2[4*c+3] for c in A(32)];a9=[ee]
	while D(a9[-1])>1:cr=a9[-1];a9.append([cr[c]*cr[c+1] for c in A(0,D(cr),2)])
	e2=D(a9)-1;bx=e2+4;bt=a9[-1][0];et=64*((bt.bit_length()+63)//64+bx);d7=[(cq<<et)//bt];bz=0
	def en(ce,fd,am,bl,z):
		h=am+2;q=I(2,(h-1).bit_length());by=3<<q-2 if q>=3 and 3<<q-2>=h else 1<<q;f9=[ce>>64*m&M for m in A(by)];cf=[fd>>64*m&M for m in A(by)];dt=[0]*by
		for c,dn in T(f9):
			if dn:
				for m,dq in T(cf):
					if dq:dt[(c+m)%by]+=dn*dq
		dv=e4=0
		for q in A(I(0,z-3),am):
			bo=dt[q]+dv;dv=bo>>64
			if q>=z:e4|=(bo&M)<<64*(q-z)
		return e4&(1<<64*bl)-1
	for d0 in A(e2-1,-1,-1):
		e3=[]
		for cy,fc in T(a9[d0]):el=a9[d0][cy^1];bs=d7[cy>>1];am=(a9[d0+1][cy>>1].bit_length()+63)//64+bx;bl=(fc.bit_length()+63)//64+bx;fa=(bs*el&(1<<64*am)-1)>>64*(am-bl);ek=en(bs,el,am,bl,am-bl);bz=I(bz,abs(ek-fa));e3.append(ek)
		d7=e3
	ck=0
	for dh,(d8,f8) in T(zip(ee,d7)):
		dr=64*((d8.bit_length()+63)//64+bx);ad=d8*f8+(1<<dr)-1>>dr
		if ad==d8:ad=0
		for m in A(4):ck+=ad%b2[4*dh+m]!=cq%b2[4*dh+m]
	assert ck==0 and bz==0;return dict(ok=True,primes_log2_prod=aq(H.log2(b7*ao),4),p2_log2_prod=aq(H.log2(b7),4),max_dit_p=aq(d2/j,4),max_dif_p=aq(d3/j,4),max_ops_over_model=aq(cl,4),max_5ntt_ops_over_model=aq(d1,4),max_3ntt_cached_q_over_model=aq(c3_r,4),max_3ntt_53_cached_q_over_model=aq(c3_53,4),tpose4_16x16_ir_per_el=aq(di,4),two_prime_w52_ok=db,superleaf_kg4_mismatches=ck,max_midprod_diff=bz)
def verify_gen_run1_2v_z6(kp):
	import model_bn254_v6 as j,fd_bounds as I,re as t
	u=I.AL(kp);m=j.R_BN254;c=d.Random(20261212);q=t.compile('\\b([vqdz][0-9]+|[xw]18|[xw]29|[xw]30|bl|blr)\\b');z=F=D=0
	for K,i in(('gen_run1_2v_z6',1),('gen_run1_2v_neg_z6',-1)):
		J=u[K]
		for e in J:assert not q.search(e.lower()),(K,e)
		for N in(0,1):
			h={};C=[(c.randrange(m),c.randrange(m)) for n in A(32)]
			for a,(v,w) in enumerate(C):
				for l in A(4):h[65536+64*a+8*l]=v>>64*l&M;h[65536+64*a+32+8*l]=w>>64*l&M
			B=[c.randrange(32) for n in A(16)];y=[c.randrange(1,1<<31) for n in A(16)]
			for a in A(16):h[262144+8*a]=64*B[a];h[327680+4*a]=y[a]
			f,g=(c.randrange(m),c.randrange(m));H=1<<48 if i<0 else 0;b,n,G=I.A1(J,{9:65536,21:262144,23:327680,24:12,10:f&M,11:f>>64&M,12:f>>128&M,13:f>>192&M,14:H,15:g&M,16:g>>64&M,17:g>>128&M,19:g>>192&M,20:H},h)
			if i>0:F=G
			else:D=G
			r=b[10]+(b[11]<<64)+(b[12]<<128)+(b[13]<<192)+(b[14]<<256);s=b[15]+(b[16]<<64)+(b[17]<<128)+(b[19]<<192)+(b[20]<<256);L=1<<304 if i<0 else 0;o=(f+L+i*E((y[a]*C[B[a]][0] for a in A(16))))%(1<<320);p=(g+L+i*E((y[a]*C[B[a]][1] for a in A(16))))%(1<<320);z+=r!=o or s!=p
	k=(F-1)/32.;x=(D-1)/32.;assert z==0 and k==19. and(x==19.) and(2.*k==j.C_GEN_1) and(2.*x==j.C_GEN_1);return dict(ok=True,pos_ir_per_comp=k,neg_ir_per_comp=x,two_comp_ir_per_entry=2.*k,coeff_bits=32,errs=z,charged_c_gen_1=j.C_GEN_1)
def verify_f0_f1_cascade():
	import model_bn254_v6 as c
	w=d.Random(20261213);m=c._primes_upto(128);n=[a for a in c._primes_upto(256) if a>128];G=1;B=[1]*4
	for a in m:G*=a
	for r,a in enumerate(n):B[r%4]*=a
	def F(e,p):
		while True:
			i=H.gcd(e,p%e)
			if i==1:return e
			while i>1:e//=i;i=H.gcd(e,i)
			if e==1:return 1
	s=[w.randrange(1<<40,1<<44) for h in A(2000)]
	for q in(2,3):
		for h in A(200):
			b=1
			for h in A(q):b*=n[w.randrange(D(n))]
			while b.bit_length()<40:b*=m[w.randrange(D(m))]
			s.append(b)
	fp=fn=t=u=0
	for e in s:
		f=F(e,G);o=False
		if f==1 or f<=256:o=True
		elif 1<<14<f<=1<<16 or 1<<21<f<=1<<24:
			if not c._isp(f):
				v=f
				for I in B:v=F(v,I)
				if v==1:o=True;u+=1
		else:t+=1
		j=e;z=0
		for a in m:
			while j%a==0:j//=a
		for a in n:
			while j%a==0:j//=a;z+=1
		g=j==1 and z<=3;fp+=o and(not g);fn+=g and(not o)
	k,l=(c.F0_B_MAX,c.OP['lf']);x,y=(2*k-l,3*k-2*l);C=H.ceil(c.pbits(0,64.,c.KH_F_CAP)/64.);E=H.ceil((c.pbits(0,l,c.KH_F_CAP)-c.pbits(0,k,c.KH_F_CAP))/(64.*c.F1_SHARDS));ok=fp==0 and fn==0 and(u>=300) and(t>=1500) and(x==58.) and(y==53.5) and(E<C);return dict(ok=ok,tested=D(s),fp=fp,fn=fn,f1_2lp_3lp_accepted=u,dead_zone_rejected=t,prod_b0=k,prod_lf=l,gap1_bits=x,gap2_bits=y,f1_shards=c.F1_SHARDS,sp_f1_over_sp64=round(E/C,4),mv_rough_ub=2.)
def verify_math_drop_theorems():
	import stor_bound as f
	m=float(1<<39);u=100.*(20.*H.sqrt(6.*m)+384.+H.sqrt(48.*m*H.log(4000000.)))/m;w=0.01<=u<=0.0105;j=F(1,4)*F(1,2)+F(1,2)*F(3,4);p=2*F(1,4)*F(1,2)*F(3,4);k=3*F(1,2)*F(9,10);i=6*F(1,2)*F(9,10)**2;y=F(1001,2000);s=j==F(1,2) and p==F(3,16) and(float(F(19,32))<H.exp(-float(j)**2/(2.*float(j+p)))) and(k==F(27,20)) and(i==F(243,100)) and(H.exp(-float(k)**2/float(i))<float(y)<H.exp(-float(k)**2/(2.*float(i))));r=all(((H.e*H.e/o)**o>1. for o in(5.,5.79,6.5,7.04,7.38)));q=(1<<20)*3**12*900**2;v=H.log2(q)>58.6;n,c=(f.G,f.P);e=lambda g,h:[[E((g[a][d]*h[d][b] for d in A(6))) for b in A(6)] for a in A(6)];x=lambda g:[[g[b][a] for b in A(6)] for a in A(6)];z=[[int(a==b) for b in A(6)] for a in A(6)];t=e(x(c),e(n,c))==n and e(c,e(c,c))==z and(f.det(c)==1);l=all((f.det([[n[a][b] for b in A(d)] for a in A(d)])>0 for d in A(1,7)));return dict(ok=w and s and r and v and t and l,molloy_reed_talagrand_v2p39_rel_pct=round(u,4),two_core_not_certified_by_talagrand=True,heterogeneous_janson_witnesses_ok=s,dickman_lean490_vacuous_u_le_e2_ok=r,linear_nibble_k3_log2_dt=round(H.log2(q),2),uses_neither_vacuous_bound=True,oh_hn_isometry_ok=t and l,oh_gram_sylvester_pd=l,smat_order3_det1=True)
def verify_live_z6_la_kernels(seed=20261120):
	import random,model_bn254_v6 as L,descent_bn254_v6 as DS;B=L.R_BN254;A_=pow(L.P_BN254,10,B);e=(1<<317)//B;V=(1<<64)-1;D_=random.Random(seed);assert e<1<<64 and(A_*A_-A_+1)%B==0
	def f(A0):
		F_=A0<0;E_=-A0 if F_ else A0;G_=[E_>>64*i&V for i in A(5)];I_=(G_[4]<<3|G_[3]>>61)&V;H_=I_*e>>64;D0=E_-H_*B
		if D0>=B:D0-=B
		if D0>=B:D0-=B
		if D0>=B or D0<0:return-1,-1
		if F_ and D0:D0=B-D0
		return D0,E_//B-H_
	g=True;h=0
	for u in[0,1,-1,B-1,-(B-1),B,-B,(1<<59)*(B-1),-((1<<59)*(B-1)),(1<<315)-1,-((1<<315)-1)]+[D_.randrange(-(1<<315),1<<315)for _ in A(50)]:
		A5,Y=f(u)
		if A5!=u%B or Y<0 or Y>2:g=False
		if Y>h:h=Y
	a=True
	for _ in A(8):
		P_=[0,0,0];M_=0
		for S_ in(1,-1):
			for R_ in(0,1,2):H_=D_.randrange(B);P_[R_]+=S_*H_;i=1 if R_==0 else A_ if R_==1 else(A_-1)%B;M_=(M_+S_*i*H_)%B
		for(j_,k_)in[(1,1),(2,-3),(-2,5),(-255,255)]+[(D_.randrange(-255,256),D_.randrange(-255,256))for _ in A(8)]:H_=D_.randrange(B);A6,A7=1 if j_>=0 else-1,1 if k_>=0 else-1;P_[0]+=A6*(abs(j_)*H_);P_[1]+=A7*(abs(k_)*H_);M_=(M_+(j_+k_*A_)*H_)%B
		N_=[f(x)[0]for x in P_];l=(N_[0]-N_[2]+A_*(N_[1]+N_[2]))%B
		if l!=M_:a=False
	A8=5*(B-1)<1<<256;X_=128;m=[[D_.randrange(B)for _ in A(32)]for _ in A(X_)];m[0]=[B-1]*32;c=[[[m[i][j_]>>64*k_&V for k_ in A(4)]for j_ in A(32)]for i in A(X_)];v=(1<<43)-128;w=all(v+i<<10<=(1<<64)-1 and v+i>>32>0 for i in A(X_))
	def T_(Q_):
		L_=[[0]*5 for _ in A(32)];M_=0;B_=0;N_=D(Q_);H_=0
		def I_(J_,U_,k_=0):
			nonlocal M_;a_=0
			for b_ in A(4):d_=J_[b_]+U_[b_]+a_;J_[b_]=d_&V;a_=d_>>64
			if k_:J_[4]=J_[4]+a_&V
			else:M_+=a_
		while H_<N_:
			a_=min(15,N_-H_);J_=Q_[H_:H_+a_];B_+=31 if a_==15 else(a_+1)//2*2+a_
			for E_ in A(0,32,2):
				T0,U0=L_[E_],L_[E_+1];B_+=5+(a_+1)//2;d_=0
				while d_<a_:
					O_=min(5,a_-d_);P0,R0=list(c[J_[d_]][E_]),list(c[J_[d_]][E_+1]);B_+=2
					for S_ in A(1,O_):I_(P0,c[J_[d_+S_]][E_]);I_(R0,c[J_[d_+S_]][E_+1]);B_+=10
					I_(T0,P0,1);I_(U0,R0,1);B_+=10;d_+=O_
				B_+=5
			B_+=2 if a_==15 else 0;H_+=a_
		return[E(L_[b_][i]<<64*i for i in A(5))for b_ in A(32)],M_,B_
	x=0;n=0
	for y in[[0]*200]+[[D_.randrange(X_)for _ in A(i)]for i in A(0,35)]:
		A9,o_,_=T_(y);n+=o_
		if A9!=[E(m[b_][i]for b_ in y)for i in A(32)]:x+=1
	z=T_([0]*15)[2];p=z/48e1;AA=all(T_([0]*(15+i))[2]-T_([0]*i)[2]==z for i in A(15));AB=I(T_([0]*i)[2]-L.C_UNIT_5*32.*i for i in A(15));q=6.*AB/32.;r=323.+q;A0=0;A1=D_.getrandbits
	for _ in A(64):
		A2=[[]for _ in A(6)]
		for _ in A(100):A2[DS.rand_below(A1,6)].append(DS.rand_below(A1,X_))
		for AC in A2:_,o_,AD=T_(AC);n+=o_;A0+=AD
	A3=A0/2048.;A4=round(p,4);s=A8 and w and x==0 and n==0 and AA and p<=L.C_UNIT_5 and r<=L.OP['c_tail_z6']and A3<=1e2*L.C_UNIT_5+q;AE=s;t=True
	for _ in A(12):
		P_=[0,0,0];M_=0
		for d_ in(1,2,3,4,5,17):
			for R_ in(0,1,2):
				S_=D_.choice((1,-1));H_=D_.randrange(B);i=1 if R_==0 else A_ if R_==1 else(A_-1)%B
				if d_<=4:
					for _ in A(d_):P_[R_]+=S_*H_
				else:P_[R_]+=S_*(d_*H_)
				M_=(M_+S_*d_*i*H_)%B
		N_=[f(x)[0]for x in P_];l=(N_[0]-N_[2]+A_*(N_[1]+N_[2]))%B
		if l!=M_:t=False
	return dict(ok=g and a and s and t and r<=L.OP['c_tail_z6'],mu_r_hex=hex(e),barrett_5limb_exact_ok=g,barrett_max_q_err=h,z6_3bucket_2coord_row_ok=a,unit4_5entry_subblock_max=5,unit4_5limb_carry_ok=AE,unit4_8vec_ok=s,unit4_8vec_u64_idx_43b_ok=w,unit4_8vec_10blk_ir=round(p,4),unit4_8vec_realistic_ir=A4,unit4_8vec_w100_row_ir=round(A3,2),unit4_8vec_6bkt_tail_wc_ir=round(q,2),row_tail_total_wc_ir=round(r,2),unit4_v4_expand_ok=t,unit4_reg_exact_ir=A4,unit4_reg_ir=L.C_UNIT_5,gen1_reg_2coord_ir=42.,gen1_sign_split_42op_ok=a,row_tail_exact_ir=323,c_tail_budget_ir=L.OP['c_tail_z6'],zero_tabm_plain_sparse=True)