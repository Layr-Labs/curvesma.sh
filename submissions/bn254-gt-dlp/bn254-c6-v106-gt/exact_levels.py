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
import math as H,random,json,sys,time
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
			Z[Q]+=1;a=E(V[A][k]*F[A]for A in A(k+1,C));p=T*B[k]*B[k+1];b=J*p;S,r=divmod(-a,B[k+1])
			if r==0 and J==j and B[k+1]==T*B[k]and(not H or S-1>=0):F[k]=S-1;O(k-1,0,H and S-1==0)
			for D,c in((S,r),(S+1,B[k+1]-r)):
				if H and D<0:continue
				d=j*c*c
				if d<=b:F[k]=D;O(k-1,(b-d)//p,H and D==0)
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
def verify_cells_theta(desc_data,rmax=117):
	L=desc_data;B=rmax;from math import sumprod as c,pi as e,sqrt;A=B*B;J=[0]*(A+1);F=0
	while F*F<=A:J[F*F]+=1 if F==0 else 2;F+=1
	R=[A for(A,B)in enumerate(J)if B];K=[0]*(A+1)
	for G in R:
		for M in R:
			if G+M>A:break
			K[G+M]+=J[G]*J[M]
	def S(a,b):B=lambda a:int.from_bytes(b''.join(A.to_bytes(5,'little')for A in a),'little');D=(B(a)*B(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),'little');return[int.from_bytes(D[5*A:5*A+5],'little')for A in range(A+1)]
	T=S(S(K,K),K);N=[0]*(A+1);U=0
	for G in range(A+1):U+=T[G];N[G]=U
	O={A:(c(T[:A*A+1],N[A*A::-1])-1)//2 for A in range(2,B+1)};H={int(A):B for(A,B)in L['cells'].items()};E=sorted(A for A in H if 2<=A<=B);V=all(H[A]==O[A]for A in E);I=sorted({A[7]for A in L['plan59']});X=all(type(A)is int and A in H and 2<=A<=B for A in I);Y=dict(H);Y[E[len(E)//2]]+=1;Z=not all(Y[A]==O[A]for A in E);b=all(N[A*A]<=e**3/6.*(A+sqrt(6.)/2.)**6 for A in range(2,B+1));return dict(ok=V and X and Z and b and len(E)>=len(I),na6_gauss_ub_ok=b,keys_checked=len(E),rmax=B,largest_key_checked=E[-1],all_keys_exact=V,plan_rows=len(L['plan59']),plan_radii=len(I),plan_radius_min=I[0],plan_radius_max=I[-1],plan_radii_all_checked_keys=X,control_off_by_one_detected=Z,unchecked_keys_above_rmax=[A for A in sorted(H)if A>B],cells4=H[4],cells4_theta=O[4])
