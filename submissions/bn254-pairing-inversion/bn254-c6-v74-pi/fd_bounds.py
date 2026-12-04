T='r2_0_max_log2'
R=int
O='eps'
M='WR'
K='D1'
N=len
L=min
J=None
G=round
F=float
E=sum
D=max
A=range
import math as B,random,sys,time
from fractions import Fraction as Fr
import stor_bound as Q
Q32=1<<32
Q38=1<<38
V=(1<<64)-1
C=Fr(753729000)*Fr(13,20)**11
TMAX=R(2.**46.803)+2
KAPPA=Fr(24,25)-Fr(1,4)
H=C/TMAX
LUT=[0]*512+[B.ceil(B.sqrt(o+1)*2.**52.5)+(1<<31)for o in A(512,2048)]
def sqrt_up(q,p=60):q=Fr(q);A=q.numerator<<2*p;C=-(-A//q.denominator);return Fr(B.isqrt(C)+1,1<<p)
def sqrt_dn(q,p=60):q=Fr(q);return Fr(B.isqrt((q.numerator<<2*p)//q.denominator),1<<p)
def c():
	F=0;Gn=0;Gd=1;K=0
	for B in A(0,63,2):
		H,M=D(1,1<<D(0,62-B)),L(1<<40,1<<64-B)
		if B==62:H=1
		if H>=M:continue
		for C in A(512,2048):
			Q=-(-(C<<53)>>B)if B<=53 else-(-(C<<53)//(1<<B));R=-(-(C+1<<53)//(1<<B))-1;I,J=D(Q,H),L(R,M-1)
			if I>J:continue
			for N in(I,J):
				O=64-N.bit_length()&~1
				if O!=B or N<<O>>53!=C:F+=1
			K+=1;E=LUT[C]>>(B>>1);e2=E*E;d2=I<<52
			if e2<=J<<52:F+=1
			if e2*Gd>Gn*d2:Gn,Gd=e2,d2
	return F,Fr(Gn,Gd),K
def d(LAM,kappa=KAPPA,beta_lo=H,grid=400):
	Y=kappa;U=grid;I=beta_lo;M=sqrt_up(LAM);D=[J]*12
	for G in A(0,11):
		Z={k:sqrt_up(Fr(1)/Y**(k-G))for k in A(G+1,12)};O={}
		for H in A(11,G,-1):O[H]=Z[H]+Fr(3,2)+E((O[A]+1)/2 for A in A(H+1,12))
		V={}
		for H in A(11,G,-1):d=E(O[A]for A in A(H+1,12))+1;V[H]=E(V[A]for A in A(H+1,12))/2+d/Q32+M*(Z[H]+Fr(1,64)+Fr(1,1<<20))
		e=E(O.values())+1;f=E(V.values());D[G]=(e+f)/Q32
	D[11]=Fr(1,Q32);W={}
	for G in A(2,12):X=1+(1<<19)*D[G];W[G]=((1<<20)*X*(1+Fr(1,1<<37))+2*X*X+2)/Q38
	a=E(W.values());C=M*sqrt_up(1+Fr(1,4096)+Fr(1,1<<38))+D[1]
	def P(b):A=sqrt_up(Fr(1)/b);B=Fr(1)/b;E=(2*C*A+1)**2+937*(2*C*A)+1+(1+Fr(1,1<<26))*C*C*B+2*C*A+4+(1<<20)*C;return E/Q38+D[1]*(6*C+2+D[1])
	def b(Fv,b0):A=(1+Fv)*(1+Fr(1,Q38))+b0/4096;return a+(M*sqrt_up(A)+D[0])**2-1
	F=[I*(Fr(1)/I)**Fr(j,U)if False else J for j in A(0)];F=[];h=sqrt_dn(sqrt_dn(sqrt_dn(Fr(1)/I)));g=Fr(1)+Fr(1,U//8 if U>=16 else 2);Q=I
	while Q<1:F.append(Q);Q=Q*g
	F.append(Fr(1));K=J
	for R in A(N(F)-1):
		c=b(P(F[R]),L(Fr(1),F[R+1]/Y))
		if K is J or c>K[0]:K=c,F[R],F[R+1]
	S={};S['R1K1_max_log2']=B.log2((1<<39)*(2*C+1)*Q32*D[1]+(1<<33));S[T]=B.log2((1+P(I))*(Fr(4096)/I+Fr(1,1<<26))+1);S['dr1_max_log2']=B.log2(Q38*(2*C+2)+Q38);return dict(sL=M,z=D,e=W,D1=a,W=C,Fb=P,eps_at=b,eps=K[0],eps_where=K[1:],F_lo=P(I),npts=N(F),WR=S)
G6=[[753729,251243,251243,251244,251242,251244],[251243,1163069,-455913,-455913,517661,517662],[251243,-455913,1163069,189495,189494,-455913],[251244,-455913,189495,1542060,127747,-394165],[251242,517661,189494,127747,1542058,455914],[251244,517662,-455913,-394165,455914,1542060]]
P=KAPPA
I=9<<10
def U(M):
	M=[[Fr(b)for b in a]for a in M];D=Fr(1)
	for B in A(N(M)):
		D*=M[B][B]
		for C in A(B+1,N(M)):E=M[C][B]/M[B][B];M[C]=[j-E*k for(j,k)in zip(M[C],M[B])]
	return D
def e():
	_lo=(173221,733621,890041,1193404,1935612,2780144);_pt=(173220,500000,800000,1000000,1500000,2300000,3000000)
	_cp=lambda x:U([[x-G6[a][b]if a==b else-G6[a][b]for b in A(6)]for a in A(6)])
	_sv=[_cp(x)for x in _pt];assert all(_sv[a]*_sv[a+1]<0 for a in A(6))and all(_cp(_lo[a])*_sv[a]>0 for a in A(6))
	_e12=sorted([1000*x for x in _lo]+[1764*x for x in _lo])
	H=Fr(1<<128)*Fr(1764)**6*Fr(1000)**6*U(G6)**2;I=Fr(1764)*Fr(44800,100)**2*196608-1;F=[]
	for E in A(12):
		G=Fr(1)
		for K_ in A(E):G*=Fr(_e12[K_])
		for J in A(E,12):G*=D(C,P**(J-E)*I)
		F.append(B.log2(G/H))
	return F
def _edp(C,B_,eta_max,g_start=None,gb=2048):
	M_=int(-(-C*gb//1));eps=2*eta_max+Fr(1,1<<19);dp={0:1}
	for G_ in A((B_+1 if g_start is None else g_start),12):
		w=Fr(P)**(G_-B_)-Fr(1,1<<64);cs=[(0,1)]
		for k in A(1,256):
			dj=Fr(k,2)-eps
			cost=0 if dj<=0 else int((w*dj*dj*gb)//1)
			if cost>M_:break
			cs.append((cost,1))
		ndp={}
		for s,cnt in dp.items():
			for co,m_ in cs:
				ns=s+co
				if ns<=M_:ndp[ns]=ndp.get(ns,0)+cnt*m_
		dp=ndp
	return E(dp.values())
def exact_nodes_bound(UB,eta_max,lem):
	C=1+UB[K]+Fr(12,1<<38)
	return E(_edp(C,B_,eta_max)for B_ in A(12)if lem[B_]<=0)
def f(UB,eta_max,lem):
	C=1+UB[K]+Fr(12,1<<38)
	return E(_edp(C,B_,eta_max,G_+1)for B_ in A(12)if lem[B_]<=0 for G_ in A(B_+1,12))
W=99
X=R(2.**27.31)
def direct_q12_lut_certificate():
	D=(Fr(1)+Fr(1,1<<26))**2;E=0
	for F in(0,1,2,3,7,15,63,1024,(1<<20)-1,(1<<36)-1,(1<<37)-1):
		C=F+1;A=B.isqrt(C<<52)+1
		if A*A<=C<<52 or Fr(A*A,C<<52)>D:E+=1
	return E,D
def g(eps_or):
	D=sqrt_up(1+eps_or);F=[sqrt_up(Fr(1)/KAPPA**a)for a in A(12)];B=[Fr(0)]*12
	for C in A(11,-1,-1):B[C]=D+Fr(1,2)+E(Fr(1,2)*B[A]*F[A-C]for A in A(C+1,12))
	G=Fr(1)/sqrt_dn(H);return[B[b]*G for b in A(12)]
def h(eps_or):
	H=eps_or;F=6;B=[[Fr(G6[a][k])for k in A(F)]+[Fr(R(a==l))for l in A(F)]for a in A(F)]
	for C in A(F):
		L=next(A for A in A(C,F)if B[A][C]!=0);B[C],B[L]=B[L],B[C];T=B[C][C];B[C]=[j/T for j in B[C]]
		for G in A(F):
			if G!=C and B[G][C]:U=B[G][C];B[G]=[B[G][m]-U*B[C][m]for m in A(2*F)]
	M=D(B[A][F+A]for A in A(F));V=sqrt_up((1+H)*Fr(TMAX,1000)*M);W=sqrt_up(1+H);N=[sqrt_up(Fr(1)/KAPPA**b)for b in A(12)];I=[Fr(0)]*12
	for J in A(11,-1,-1):I[J]=W+Fr(1,2)+E(Fr(1,2)*I[A]*N[A-J]for A in A(J+1,12))
	K=Fr(1)+H
	for O in A(1,12):
		P=Fr(0)
		for X in A(O):Q=E(Fr(1,2)*I[A]*N[A-X]for A in A(O,12));P+=Q*Q
		S=1+H+P
		if S>K:K=S
	Y=(sqrt_up(K)+sqrt_up(Fr(5,4)))*sqrt_up(Fr(TMAX,1000)*M);return V,Y
def exact_node_ops():A=lambda a,b:4*a*b+2*(a+b);B=lambda n:A(1,n)+9*n+10;C=8*(A(8,1)+27)+B(9);D=A(1,8)+27+A(9,9)+57+57+10;E=57+B(16)+100;return C+A(1,16)+4*D+3*E+20
def i():
	C=J;M=sqrt_up(Fr(1)/H)+Fr(3,2);D={}
	for G in A(11,1,-1):D[G]=M+E((D[A]+1)/2 for A in A(G+1,12))
	I=(E(D.values())+1)/Q32
	for B in A(1,65):
		for K in(Fr(4),Fr(1<<38)):
			for F in(Fr(0),I):
				L=K*F*(B-1)-2*B*F+1+Fr((3*B+1)*(B-1),4)
				if C is J or L<C[0]:C=L,K,F,B
	return C+(I,)
_MC=0
def main():
	global _MC
	if _MC:return _MC
	j=time.time();Y,k,l=c();Z,a=direct_q12_lut_certificate();C=d(a);N=i();R=B.log2((1+C[K])*(Fr(4096)/H+Fr(1,1<<26))+1);C[M]['r2_k1_max_log2']=R;S=g(D(C[O],Q.EPS_OR_MAX));m=D(B.log2(A)for A in S);P=dict(lut7_buckets=l,lut7_outward_errs=Y,lut7_lambda=F(k),lut_direct_q12_errs=Z,lut_direct_q12_lambda=F(a),lut_direct_q12_in_bounds_ok=C[M][T]<37. and R<37.,uncond_xmax_max_log2=G(m,3),uncond_xmax_lt_2p22=D(S)<1<<22,beta_lo_log2=B.log2(H),z_max_log2=B.log2(D(C['z'][:11])),delta1_levels_11_to_2=F(C[K]),F_beta_lo=F(C['F_lo']),eps_or_bound=F(C[O]),word_widths=C[M],pad1_min_slack=F(N[0]));E=e();J=exact_nodes_bound(C,N[4],E);U=f(C,N[4],E);b=exact_node_ops();n,V=h(D(C[O],Q.EPS_OR_MAX));P.update(lemma_e_log2_margin_k0_k3=[G(o,3)for o in E[:4]],exact_levels_possible=[p for p in A(12)if E[p]<=0],exact_nodes_per_orbit_max=J,exact_nodes_log2=G(B.log2(J),3),exact_node_ops=b,exact_node_price_charged=I,exact_per_orbit_ir_log2=G(B.log2(J*I),3),fp_nodes_above_exact_max=U,exact_level_work_ir=J*I+U*W,exact_level_allowance_ir=X,swar21_leaf_coord_ub=G(F(n),2),swar21_max_coord_ub=G(F(V),2),swar21_zero_overflow_ok=V<1<<20);P['ok']=Y==0 and Z==0 and C[M][T]<37. and R<37. and D(S)<1<<22 and C[O]<=Q.EPS_OR_MAX and N[0]>0 and L(E[:3])>0 and 2*b<=I and J*I+U*W<=X and V<1<<20;P['seconds']=G(time.time()-j,3);_MC=P;return P
def exact_levels_main(runs=16, seed=7):
	V,U,T,S,R,L,Q='ctrl_max_over','ctrl_runs_over_0024','zero_or_dup','missing','exact_levels','max_over','exact_nodes'
	P,G,I,H,C,E,A=tuple,set,max,len,1.,sum,range;import math as D,random,time
	Q32,Q38,M=1<<32,1<<38,(1<<64)-1
	def h(r2):
		B=r2-1
		if B==0:return D.isqrt(1<<52)+1
		A=64-B.bit_length();C=B<<A>>53;E=(C+1<<53-A)-1 if A<=53 else C>>A-53;return D.isqrt(E+1<<52)+1
	def K(G):
		D=H(G);E=[1]+[0]*D;F=[[0]*D for a in A(D)]
		for B in A(D):
			for C in A(B+1):
				I=G[B][C]
				for J in A(C):I=(E[J+1]*I-F[B][J]*F[C][J])//E[J]
				if C<B:F[B][C]=I
				else:E[B+1]=I
		return E,F
	def tree(G,T,exact):
		C=12;B,V=K(G);i=[[(V[q][v]<<32)//B[v+1]if q>v else 0 for v in A(C)]for q in A(C)];W=[min(M,(B[r+1]<<64)//(B[r]*T))for r in A(C)];j=[((B[s]*T<<38)+B[s+1]-1)//B[s+1]for s in A(C)];J=[0]*C
		for H in A(C-1,-1,-1):J[H]=D.isqrt((B[H]*T+B[H+1]-1)//B[H+1])+1+E((J[A]+1)//2 for A in A(H+1,C))
		l=[E(J[A]for A in A(t+1,C))+1 for t in A(C)];R=(B[2]<<38)//(B[1]*T);m=[exact and B[u+1]>=T*B[u]for u in A(C)];F=[0]*C;X=[];Y=dict(exact_nodes=0)
		def O(k,rem,az):
			J=az;H=rem;K=-E(i[A][k]*F[A]for A in A(k+1,C))
			if m[k]:
				Y[Q]+=1;Z=E(V[A][k]*F[A]for A in A(k+1,C));a=H*T*B[k]*B[k+1];n=T*B[k]*B[k+1];S=-Z//B[k+1]
				for D in A(I(S-1,0)if J else S-1,S+3):
					b=B[k+1]*D+Z;c=Q38*b*b
					if c<=a:F[k]=D;O(k-1,-((c-a)//n),J and D==0)
				F[k]=0;return
			o=(H*j[k]>>64)+1;d=h(o);L=l[k];G=(1 if k==0 else 0)if J else K-L-d+Q32-1>>32;M=K+L+d>>32
			if k==0:
				for D in A(G,M+1):F[0]=D;X.append(P(F))
			elif k==1:
				p=M-G+1;N=abs((G<<32)-K)>>13;U=H+(2*p*L*R>>32)+2+937*(M-G)+1-(N*N*W[1]>>64);e=((2*G+1)*Q32-2*K)*R>>32
				for D in A(G,M+1):
					if U>=0:F[1]=D;O(0,U,J and D==0)
					U-=e;e+=2*R
			else:
				for D in A(G,M+1):
					f=abs((D<<32)-K);N=(f-L if f>L else 0)>>13;g=N*N*W[k]>>64
					if g<=H:F[k]=D;O(k-1,H-g,J and D==0)
			F[k]=0
		O(C-1,Q38,True);return X,Y,B
	def b(G,T):
		B=12;H,M=K(G);J=[];C=[0]*B;_d=[H[a+1]for a in A(B)];_m=[[M[c][a]for c in A(B)]for a in A(B)];_lm=D.lcm(*(H[a]*H[a+1]for a in A(B)));_ji=[_lm//(H[a]*H[a+1])for a in A(B)];_iq=D.isqrt
		def L(k,rem):
			dk=_d[k];jk=_ji[k];bn=0;rw=_m[k]
			for a in A(k+1,B):bn+=rw[a]*C[a]
			q=_iq(rem//jk)
			for K in A((-bn-q+dk-1)//dk,(-bn+q)//dk+1):
				C[k]=K
				if k:L(k-1,rem-jk*(K*dk+bn)**2)
				else:J.append(P(C))
			C[k]=0
		L(B-1,T*_lm);return J
	def canon(x):
		for A in x:
			if A:return x if A>0 else P(-A for A in x)
		return x
	O=[[1/30,1/25,1/28,1.3,C,.8,2.5,1.9,1.5,1.15,.9,3.],[1/20,1/22,1/18,C,.78,2.2,1.7,1.3,C,4.,3.,2.3],[1/40,1/35,1/30,.9,1.6,1.25,.95,.75,1.8,1.4,1.05,2.6],[1/12,1/15,1/10,2.9,2.2,1.7,1.3,C,.76,.6,.5,.45],[1/60,1/50,1/45,1.01,.76,.6,.5,1.2,.9,3.5,2.6,2.]]
	def main(runs=16,seed=7):
		c=time.time();P=random.Random(seed);B=dict(runs=0,ref_points=0,exact_levels=0,exact_nodes=0,missing=0,extra=0,zero_or_dup=0,max_over=-C,ctrl_runs_over_0024=0,ctrl_max_over=-C)
		for d in A(runs):e=O[d%H(O)];F=P.randrange(1<<23,1<<25);M=[I(1,D.isqrt(int(i*F)))for i in e];W=[[M[j]if l==j else P.randint(-(M[l]//2),M[l]//2)if l<j else 0 for l in A(12)]for j in A(12)];K=[[E(W[k][A]*W[m][A]for A in A(12))for m in A(12)]for k in A(12)];N=G(canon(A)for A in b(K,F)if any(A));J,f,X=tree(K,F,True);Y=G(J);_sp=D.sumprod;Z=lambda x:E(x[B]*_sp(K[B],x)for B in A(12));B['runs']+=1;B['ref_points']+=H(N);B[Q]+=f[Q];B[R]+=E(X[A+1]>=F*X[A]for A in A(3,12));B[S]+=H(N-G(canon(A)for A in Y));B['extra']+=H(G(canon(A)for A in Y)-N);B[T]+=E(not any(A)for A in J)+H(J)-H(G(canon(A)for A in J));B[L]=I(B[L],I((Z(A)/F-1 for A in J),default=-C));g,h,h=tree(K,F,False);a=I((Z(A)/F-1 for A in g),default=-C);B[U]+=a>.0024;B[V]=I(B[V],a)
		B['ok']=B[S]==0 and B[T]==0 and B[L]<=.0024 and B[R]>0 and B[U]>0;B['seconds']=round(time.time()-c,3);return B
	return main(runs=runs, seed=seed)
import itertools,re
from math import ceil,floor,gcd
from pathlib import Path
import stor_bound as SB
I_,R_,E_,S_,L_,MX_=int,range,enumerate,sum,len,max
def _lsg(ps):
	sg={}
	for pth,wn in ps:
		for w in wn:sg.setdefault(w,[])
		c,rn,rb=None,0,[]
		for raw in SB.ko(pth):
			s=raw.strip()
			if s.startswith('//@seg '):nm=s.split()[1];c=nm if nm in wn else None;continue
			if s.startswith('//@end'):c=None;continue
			if c is None:continue
			cd=raw.split('//',1)[0].strip()
			if not cd:continue
			if cd.startswith('.rept '):rn,rb=I_(cd.split()[1]),[];continue
			if cd=='.endr':sg[c].extend(rb*rn);rn=0;continue
			(rb if rn else sg[c]).append(cd)
	return sg
def verify_v58_ntt(M,k58,pr,rng):
	rr_=rng.randrange;M64=(1<<64)-1
	wn=('r4_lazy8p_hoist_x4','r4_lazy7p_hoist_x4','r4_lazy_s0','r3_lazy_bfly','r4_lazy_q1','r2_lazy_bfly')
	ws=('r4_4clamp_hoist_tw_x2','r4_4clamp_inner_tw','r4_s0','r2_s0_x2','r3_shoup_bfly')
	sg=_lsg(((k58,wn),(str(Path(k58).with_name('kernels_v32.s')),ws)))
	cnt=lambda k:S_(1 for ln in sg[k]if not ln.endswith(':'))
	l8,l7,ls0,lr3,lq1,lr2=(cnt(k)for k in wn);c3=(9.*l7/32.+18.*l8/32.)/3.;cr3=3.*lr3+220.
	p7=7*M.NTT3_PRIMES[0]<(1<<64)and all(8*p<(1<<64)for p in M.NTT3_PRIMES[1:])
	iv=S_(1 for ls in sg.values()for ln in ls if not ln.endswith(':')and any(x in ln for x in('x18','w18',' v0',' q0',' d0',' z0')))
	_s64=lambda v:v-(1<<64)if v>>63 else v
	def _rn(nm,rg,mm):
		_r=lambda s:I_(s[1:]);ls=sg[nm];tk=[[t for t in ln.replace('[',' ').replace(']',' ').replace(',',' ').split()if t]if not ln.endswith(':')else None for ln in ls];lb={ln[:-1]:i for i,ln in E_(ls)if ln.endswith(':')};B=[0]*32
		for k,v in rg.items():B[k]=v&M64
		C_=True;pc=ops=0
		while pc<L_(ls):
			A=tk[pc];pc+=1
			if A is None:continue
			ops+=1;op=A[0]
			if op in('ldr','str'):
				g=B[_r(A[2])];i4=L_(A)==4 and A[3].startswith('#');ad=g if(not i4 or'],'in ls[pc-1])else(g+_r(A[3]))&M64
				if op=='ldr':B[_r(A[1])]=mm[ad]
				else:mm[ad]=B[_r(A[1])]
				if i4 and'],'in ls[pc-1]:B[_r(A[2])]=(g+_r(A[3]))&M64
			elif op in('ldp','stp'):
				g=B[_r(A[3])];i5=L_(A)==5 and A[4].startswith('#');ad=g if(not i5 or'],'in ls[pc-1])else g+_r(A[4])
				if op=='ldp':B[_r(A[1])]=mm[ad];B[_r(A[2])]=mm[ad+8]
				else:mm[ad]=B[_r(A[1])];mm[ad+8]=B[_r(A[2])]
				if i5 and'],'in ls[pc-1]:B[_r(A[3])]=(g+_r(A[4]))&M64
			elif op=='add':B[_r(A[1])]=(B[_r(A[2])]+B[_r(A[3])])&M64
			elif op=='sub':B[_r(A[1])]=(B[_r(A[2])]-B[_r(A[3])])&M64
			elif op=='subs':x,y=B[_r(A[2])],B[_r(A[3])];B[_r(A[1])]=(x-y)&M64;C_=x>=y
			elif op=='csel':B[_r(A[1])]=B[_r(A[2])]if C_ else B[_r(A[3])]
			elif op=='mul':B[_r(A[1])]=(B[_r(A[2])]*B[_r(A[3])])&M64
			elif op=='umulh':B[_r(A[1])]=(B[_r(A[2])]*B[_r(A[3])])>>64
			elif op=='smulh':B[_r(A[1])]=(_s64(B[_r(A[2])])*_s64(B[_r(A[3])])>>64)&M64
			elif op=='msub':B[_r(A[1])]=(B[_r(A[4])]-B[_r(A[2])]*B[_r(A[3])])&M64
			elif op=='cmp':C_=B[_r(A[1])]>=B[_r(A[2])]
			elif op=='b.lo':
				if not C_:pc=lb[A[1]]
			else:raise ValueError(op)
		return B,ops
	er=ec=0;_s=lambda w,p:(w<<64)//p;_r4=lambda r,J,p:[(r[0]+r[2]+r[1]+r[3])%p,(r[0]-r[2]+J*(r[1]-r[3]))%p,(r[0]+r[2]-r[1]-r[3])%p,(r[0]-r[2]-J*(r[1]-r[3]))%p]
	for pi,pv in E_(M.NTT3_PRIMES):
		i7=pi==0;lm=(7 if i7 else 8)*pv;mu=_s(1,pv);J=pow(pr[pv],(pv-1)//4,pv);Jp=_s(J,pv);s4=wn[1]if i7 else wn[0]
		for tr in R_(8):
			tw=[rr_(pv)for _ in R_(3)];mm={};ip=[]
			for j in R_(4):
				rw=[lm-1 if(tr<2 and((tr*4+j)>>b&1))else 0 if tr<2 else rr_(lm)for b in R_(4)];ip.append(rw)
				for b in R_(4):mm[4096*(b+1)+8*j]=rw[b]
			_rn(s4,{0:4096,1:8192,2:12288,3:16384,9:tw[0],10:_s(tw[0],pv),11:tw[1],12:_s(tw[1],pv),13:tw[2],14:_s(tw[2],pv),19:pv,20:2*pv,21:4*pv,22:J,23:Jp,24:0x1020,30:mu},mm)
			for j in R_(4):ot=[mm[4096*(b+1)+8*j]for b in R_(4)];er+=MX_(ot)>=lm or[x%pv for x in ot]!=_r4([ip[j][0]%pv]+[ip[j][b+1]*tw[b]%pv for b in R_(3)],J,pv);ec+=1
		for md,nm,rl,ol,st in((4,wn[4],lm,7*pv,32),(2,wn[5],lm,3*pv,8),(4,wn[2],pv if i7 else 2*pv,lm,32),(3,wn[3],lm,lm,8)):
			mm={};ip,wt=[],[]
			for j in R_(8):
				rw=[rl-1 if j==0 else 0 if j==1 else rr_(rl)for _ in R_(md)];ip.append(rw)
				if nm in(wn[4],wn[2]):
					for b in R_(md):mm[4096+32*j+8*b]=rw[b]
				else:
					for b in R_(md):mm[4096*(b+1)+8*j]=rw[b]
				if nm!=wn[2]:
					tw=[rr_(pv)for _ in R_(md-1)];wt.append(tw)
					bs=20480 if nm==wn[3]else 16384
					for b in R_(md-1):mm[bs+16*(md-1)*j+16*b]=tw[b];mm[bs+16*(md-1)*j+16*b+8]=_s(tw[b],pv)
			if nm==wn[4]:_rn(nm,{0:4096,1:16384,19:pv,20:2*pv,21:4*pv,22:J,23:Jp,24:4352,30:mu},mm)
			elif nm==wn[5]:_rn(nm,{0:4096,1:8192,2:16384,19:pv,20:2*pv,24:4160,30:mu},mm)
			elif nm==wn[2]:_rn(nm,{0:4096,19:pv,20:2*pv,21:4*pv,22:J,23:Jp,24:0x1100},mm)
			else:
				w3=pow(pr[pv],(pv-1)//3,pv);i2=(pv+1)//2;c1=((w3+w3*w3)*i2)%pv;c2v=((w3-w3*w3)*i2)%pv
				_rn(nm,{0:4096,1:8192,2:12288,3:20480,19:pv,20:2*pv,21:c1,22:_s(c1,pv),23:c2v,24:0x1040,25:_s(c2v,pv),30:mu},mm)
			for j in R_(8):
				ot=[mm[4096+32*j+8*b]for b in R_(md)]if nm in(wn[4],wn[2])else[mm[4096*(b+1)+8*j]for b in R_(md)]
				rf=[ip[j][0]%pv]+[ip[j][b+1]*(1 if nm==wn[2]else wt[j][b])%pv for b in R_(md-1)]
				ex=_r4(rf,J,pv)if md==4 else[(rf[0]+rf[1])%pv,(rf[0]-rf[1])%pv]if md==2 else[(rf[0]+rf[1]+rf[2])%pv,(rf[0]+w3*rf[1]+w3*w3*rf[2])%pv,(rf[0]+w3*w3*rf[1]+w3*rf[2])%pv]
				er+=MX_(ot)>=ol or[x%pv for x in ot]!=ex;ec+=1
	def _rv4(b,d):
		r=0
		for _ in R_(d):r=r*4+(b&3);b>>=2
		return r
	def _ct4(ar,pv,i7,inv=False):
		N=L_(ar);k=(N.bit_length()-1)//2;wN=pow(pr[pv],(pv-1)//N,pv)
		if inv:wN=pow(wN,pv-2,pv)
		J=pow(wN,N//4,pv);Jp=_s(J,pv);mu=_s(1,pv);lm=(7 if i7 else 8)*pv;s4=wn[1]if i7 else wn[0];mm={8*i:ar[i]%pv for i in R_(N)};ops=0
		for t in R_(k):
			q=4**(k-1-t)
			if q>=4:
				for b in R_(4**t):
					zb=pow(wN,_rv4(b,t)*q,pv)if t else 1;w1,w2,w3=zb,zb*zb%pv,zb*zb%pv*zb%pv;bs=4*b*q
					_,o=_rn(s4,{0:8*bs,1:8*(bs+q),2:8*(bs+2*q),3:8*(bs+3*q),9:w1,10:_s(w1,pv),11:w2,12:_s(w2,pv),13:w3,14:_s(w3,pv),19:pv,20:2*pv,21:4*pv,22:J,23:Jp,24:8*(bs+q),30:mu},mm);ops+=o
			else:
				for b in R_(4**t):
					zb=pow(wN,_rv4(b,t),pv)if t else 1;w1,w2,w3=zb,zb*zb%pv,zb*zb%pv*zb%pv
					for bi,wv in((0,w1),(1,w2),(2,w3)):mm[16384+48*b+16*bi]=wv;mm[16384+48*b+16*bi+8]=_s(wv,pv)
				_,o=_rn(wn[4],{0:0,1:16384,19:pv,20:2*pv,21:4*pv,22:J,23:Jp,24:8*N,30:mu},mm);ops+=o
			if any(mm[8*i]>=lm for i in R_(N)):return None,ops
		return[mm[8*_rv4(i,k)]%pv for i in R_(N)],ops
	def _ctm(ar,m,pv,i7,inv=False):
		N=L_(ar);L=N//m;wN=pow(pr[pv],(pv-1)//N,pv)
		if inv:wN=pow(wN,pv-2,pv)
		mu=_s(1,pv);sb=[(_ct4(ar[r::m],pv,i7,inv)if(L.bit_length()-1)%2==0 else _ctm(ar[r::m],2,pv,i7,inv))for r in R_(m)]
		if any(s[0]is None for s in sb):return None,0
		ops=S_(o for _,o in sb);mm={4096*(r+1)+8*j:sb[r][0][j]for r in R_(m)for j in R_(L)}
		if m==2:
			for j in R_(L):w1=pow(wN,j,pv);mm[20480+16*j]=w1;mm[20480+16*j+8]=_s(w1,pv)
			_,o=_rn(wn[5],{0:4096,1:8192,2:20480,19:pv,20:2*pv,24:4096+8*L,30:mu},mm);ops+=o
		else:
			w3=pow(wN,L,pv);i2=(pv+1)//2;c1=((w3+w3*w3)*i2)%pv;c2v=((w3-w3*w3)*i2)%pv
			for j in R_(L):w1=pow(wN,j,pv);w2=w1*w1%pv;mm[20480+32*j]=w1;mm[20480+32*j+8]=_s(w1,pv);mm[20480+32*j+16]=w2;mm[20480+32*j+24]=_s(w2,pv)
			_,o=_rn(wn[3],{0:4096,1:8192,2:12288,3:20480,19:pv,20:2*pv,21:c1,22:_s(c1,pv),23:c2v,24:4096+8*L,25:_s(c2v,pv),30:mu},mm);ops+=o
		return[mm[4096*(r+1)+8*j]%pv for r in R_(m)for j in R_(L)],ops
	def _cv(N,m,pv,fn):
		a=[rr_(pv)for _ in R_(N)];b=[rr_(pv)for _ in R_(N)]
		fa,o1=fn(a,False);fb,o2=fn(b,False);iN=pow(N,pv-2,pv);fc,o3=fn([fa[i]*fb[i]%pv*iN%pv for i in R_(N)],True)if(fa and fb)else(None,0)
		return fc==[S_(a[j]*b[(i-j)%N]for j in R_(N))%pv for i in R_(N)],o1+o2+o3
	ck=True;os_={k:0 for k in('64_3','32_3','48_3','24_3')}
	for pi,pv in E_(M.NTT3_PRIMES):
		i7=pi==0
		for N,m in((64,1),(32,2),(48,3),(24,3)):
			ok_,op_=_cv(N,m,pv,(lambda v,iv,i7=i7:_ct4(v,pv,i7,iv))if m==1 else(lambda v,iv,m=m,i7=i7:_ctm(v,m,pv,i7,iv)));ck&=ok_;os_[f'{N}_3']+=op_
	sb=all(os_[k]+108*N<=a*N*r+b*N for k,N,r,a,b in(('64_3',64,6,35.1,220),('32_3',32,5,35.1,220),('48_3',48,4,35.1,320),('24_3',24,3,35.1,320)))
	_sc=lambda w,p:(w%p)-p if 2*(w%p)>p else w%p
	_sr=lambda w,p:((w<<64)+(p>>1))//p if w>=0 else-(((-w<<64)+(p>>1))//p)
	_pr=lambda pv:next(g_ for g_ in R_(2,100)if pow(g_,(pv-1)//2,pv)!=1 and all(pow(g_,(pv-1)//q_,pv)!=1 for q_ in(3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,233,2663)if(pv-1)%q_==0))
	def _sct4(ar,pv,gp,inv=False):
		N=L_(ar);k=(N.bit_length()-1)//2;wN=pow(gp,(pv-1)//N,pv)
		if inv:wN=pow(wN,pv-2,pv)
		J=pow(wN,N//4,pv);Jc=_sc(J,pv);Jp=_sr(Jc,pv);mu=_sr(1,pv);mm={8*i:ar[i]%pv for i in R_(N)};ops=0
		for t in R_(k):
			q=4**(k-1-t)
			for b in R_(4**t):
				zb=pow(wN,_rv4(b,t)*q,pv)if t else 1;w1,w2,w3=_sc(zb,pv),_sc(zb*zb%pv,pv),_sc(zb*zb%pv*zb%pv,pv);bs=4*b*q
				if q>=2:_,o=_rn(ws[0],{0:8*bs,1:8*(bs+q),2:8*(bs+2*q),3:8*(bs+3*q),9:w1,10:_sr(w1,pv),11:w2,12:_sr(w2,pv),13:w3,14:_sr(w3,pv),19:pv,20:mu,22:Jc,23:Jp,24:8*(bs+q)},mm)
				else:
					for bi,wv in((0,w1),(1,w2),(2,w3)):mm[16384+16*bi]=wv&M64;mm[16384+16*bi+8]=_sr(wv,pv)&M64
					_,o=_rn(ws[1],{0:8*bs,1:8*(bs+1),2:8*(bs+2),3:8*(bs+3),4:16384,19:pv,20:mu,22:Jc,23:Jp,24:8*(bs+1)},mm)
				ops+=o
			if any(abs(_s64(mm[8*i]))>=5*pv for i in R_(N)):return None,ops
		return[_s64(mm[8*_rv4(i,k)])%pv for i in R_(N)],ops+5*N
	def _sct3(ar,pv,gp,inv=False):
		N=L_(ar);L=N//3;wN=pow(gp,(pv-1)//N,pv)
		if inv:wN=pow(wN,pv-2,pv)
		sb=[_sct4(ar[r::3],pv,gp,inv)for r in R_(3)]
		if any(s[0]is None for s in sb):return None,0
		ops=S_(o for _,o in sb);mm={4096*(r+1)+8*j:sb[r][0][j]for r in R_(3)for j in R_(L)};w3=pow(wN,L,pv);i2=(pv+1)//2;c1=((w3+w3*w3)*i2)%pv;c2v=((w3-w3*w3)*i2)%pv
		for j in R_(L):w1=pow(wN,j,pv);w2=w1*w1%pv;mm[20480+32*j]=w1;mm[20480+32*j+8]=_s(w1,pv);mm[20480+32*j+16]=w2;mm[20480+32*j+24]=_s(w2,pv)
		_,o=_rn(ws[4],{0:4096,1:8192,2:12288,3:20480,19:pv,20:2*pv,21:c1,22:_s(c1,pv),23:c2v,24:4096+8*L,25:_s(c2v,pv)},mm)
		return[mm[4096*(r+1)+8*j]%pv for r in R_(3)for j in R_(L)],ops+o
	sk=True;so={64:0,48:0};sc=0
	for pv in tuple(M.NTT3_PRIMES_S53)+tuple(M.NTT2_52_PRIMES):
		gp=_pr(pv);is3=pv in M.NTT3_PRIMES_S53;J=pow(gp,(pv-1)//4,pv);Jc=_sc(J,pv);Jp=_sr(Jc,pv);mu=_sr(1,pv);w1,w2,w3=_sc(rr_(pv),pv),_sc(rr_(pv),pv),_sc(rr_(pv),pv)
		for _ in R_(8):
			ip=[[(-4*pv if j==0 else 4*pv if j==1 else rr_(-4*pv,4*pv+1))for j in R_(2)]for _ in R_(4)];mm={16*b+8*j:ip[b][j]&M64 for b in R_(4)for j in R_(2)}
			_rn(ws[0],{0:0,1:16,2:32,3:48,9:w1,10:_sr(w1,pv),11:w2,12:_sr(w2,pv),13:w3,14:_sr(w3,pv),19:pv,20:mu,22:Jc,23:Jp,24:16},mm)
			for j in R_(2):ot=[_s64(mm[16*b+8*j])for b in R_(4)];sk&=MX_(abs(x)for x in ot)<5*pv and[x%pv for x in ot]==_r4((ip[0][j]%pv,ip[1][j]*w1%pv,ip[2][j]*w2%pv,ip[3][j]*w3%pv),J,pv);sc+=1
		for N,m in(((64,1),)if is3 else((64,1),(48,3))):
			ok_,op_=_cv(N,m,pv,(lambda v,iv:_sct4(v,pv,gp,iv))if m==1 else(lambda v,iv:_sct3(v,pv,gp,iv)));sk&=ok_
			if is3 and N==64:so[64]+=op_
			if not is3 and N==48:so[48]+=op_
	sk&=so[64]+108*64<=30.5*64*6+220*64 and so[48]+72*48<=2./3.*(30.5*48*4+364*48)and M.A2((1<<53)+1)>M.A2(1<<53)and M.A2((1<<55)+1)>M.A2(1<<55)
	ok=p7 and iv==0 and er==0 and ck and sb and sk and ec>=192 and(l8,l7,ls0,lr3,lq1,lr2)==(122,130,21,32,37,17)and c3<=35.1 and cr3<=320.
	return dict(ok=ok,l8=l8,l7=l7,ls0=ls0,lr3=lr3,lq1=lq1,lr2=lr2,c_ntt3=round(c3,4),c_r3=round(cr3,2),errs=er,conv_ok=ck,sb_ok=sb,s53_asm_ok=sk,s53_cases=sc,s53_handoff_ops=5,cases=ec,isa_violations=iv)
def boot_df_2g(base,n,iA,kA,mesh,kx_i,tau_i,km_i,tau2_i,cv):return _boot_df_kg(base,n,iA,kA,mesh,(kx_i,km_i,iA),(tau_i,tau2_i),cv)
def _boot_df_kg(base,n,iA,kA,mesh,cuts,taus,cv):
	K=(n-base)/mesh;P=[B.log1p(K/(base+j*K))for j in A(mesh)];W=[P[j]if j<cuts[0]else 0. for j in A(mesh)];Y=[P[j]if j>=iA else 0. for j in A(mesh)];m=N(taus);Xs=[[P[j]if cuts[s]<=j<cuts[s+1]else 0. for j in A(mesh)]for s in A(m)];Q=[[1.]];Ls=[[[1.]]for _ in A(m)]
	for T in A(1,kA+1):
		Q.append([v/T for v in cv(Q[-1],W)])
		for s in A(m):r=floor((taus[s]+1e-9-T*base)/K-T)+1;Ls[s].append([v/T for v in cv(Ls[s][-1],Xs[s])[:D(0,r)]])
	def _add(d,k,v):
		bk=d.setdefault(k,[])
		if N(bk)<N(v):bk.extend([0.]*(N(v)-N(bk)))
		for x,y in E_(v):bk[x]+=y
	cur={}
	for f in A(kA+2):
		R=floor((taus[-1]+1e-9-f*base)/K-f)
		if R<0:continue
		if f<=kA and Ls[-1][f]:_add(cur,(f,0),Ls[-1][f][:R+1])
		if f>=1 and Ls[-1][f-1]:_add(cur,(f,1),cv(Ls[-1][f-1],Y)[:R+1])
	for s in A(m-2,-1,-1):
		nxt={}
		for f in A(kA+1):
			if not Ls[s][f]:continue
			for(Ft,hy),Gt in cur.items():
				F_=f+Ft
				if F_>kA+hy:continue
				R=floor((taus[s]+1e-9-F_*base)/K-F_)
				if R>=0:_add(nxt,(F_,hy),cv(Ls[s][f],Gt)[:R+1])
		cur=nxt
	U={}
	for(F_,hy),Gg in cur.items():
		if any(Gg):
			for M_ in A(kA-F_+hy+1):_add(U,M_+F_,cv(Q[M_],Gg))
	return U,K
def boot_df_3g(base,n,iA,kA,mesh,kx_i,tau_i,km_i,tau2_i,km2_i,tau3_i,cv):return _boot_df_kg(base,n,iA,kA,mesh,(kx_i,km_i,km2_i,iA),(tau_i,tau2_i,tau3_i),cv)
def boot_df_4g(base,n,iA,kA,mesh,kx_i,tau_i,km_i,tau2_i,km2_i,tau3_i,km3_i,tau4_i,cv):return _boot_df_kg(base,n,iA,kA,mesh,(kx_i,km_i,km2_i,km3_i,iA),(tau_i,tau2_i,tau3_i,tau4_i),cv)
def boot_gate_knapsack_2g(rows,vals,LB,x_ea,nA,nB,kA,tau,b_mid=None,tau2=None,b_mid2=None,tau3=None,b_mid3=None,tau4=None):
	W=L_(rows);assert W and rows[0][0]==LB and LB<=x_ea<=nA<nB and all(rows[i][1]==rows[i+1][0]for i in R_(W-1))and rows[-1][1]>=nB and L_(vals)==W and all(v>=0 for v in vals)
	c=[float(v).as_integer_ratio()for v in vals];e=MX_(d.bit_length()-1 for _,d in c);R=[n<<(e-d.bit_length()+1)for n,d in c];L1=floor(tau);g2=b_mid is not None and bool(tau2);g3=g2 and b_mid2 is not None and bool(tau3);g4=g3 and b_mid3 is not None and bool(tau4);L2=min(L1,floor(tau2))if g2 else 0;L3=min(L2,floor(tau3))if g3 else 0;L4=min(L3,floor(tau4))if g4 else 0;bm=min(nA,b_mid)if g2 else nA;bm2=min(nA,b_mid2)if g3 else nA;bm3=min(nA,b_mid3)if g4 else nA
	def _p(it):
		Y,f=[],-1
		for wt,nv,ix in sorted(it):
			if-nv>f:Y.append((wt,-nv,ix));f=-nv
		return Y
	def _dp(Y,Lm):
		K=[[0]*(Lm+1)]
		for _ in R_(kA):
			g=K[-1];Z=g[:]
			for wt,vl,_ in Y:
				if wt<=Lm:Z[wt:]=[a if a>b+vl else b+vl for a,b in zip(Z[wt:],g)]
			K.append(Z)
		return K
	Y1=_p((0 if lo<x_ea else floor(lo),-R[i],i)for i,(lo,_)in E_(rows)if lo<bm);K1=_dp(Y1,L1)
	Y2=_p((floor(lo),-R[i],i)for i,(lo,_)in E_(rows)if bm<=lo<bm2)if g2 else[];K2=_dp(Y2,L2)if g2 else[[0]]
	Y3=_p((floor(lo),-R[i],i)for i,(lo,_)in E_(rows)if bm2<=lo<bm3)if g3 else[];K3=_dp(Y3,L3)if g3 else[[0]]
	Y4=_p((floor(lo),-R[i],i)for i,(lo,_)in E_(rows)if bm3<=lo<nA)if g4 else[];K4=_dp(Y4,L4)if g4 else[[0]]
	def _sv(wB,ri,bi):
		l1,l2,l3,l4=L1-wB,(L2-wB if g2 else 0),(L3-wB if g3 else 0),(L4-wB if g4 else 0)
		if l1<0 or l2<0 or l3<0 or l4<0:return(-1,0,0,0,0,0,0,bi)
		J2=[[(0,K2[k][0])]+[(w,K2[k][w])for w in R_(1,l2+1)if K2[k][w]>K2[k][w-1]]for k in R_(kA+1)]if g2 else[[(0,0)]]
		J3=[[(0,K3[k][0])]+[(w,K3[k][w])for w in R_(1,l3+1)if K3[k][w]>K3[k][w-1]]for k in R_(kA+1)]if g3 else[[(0,0)]]
		J4=[[(0,K4[k][0])]+[(w,K4[k][w])for w in R_(1,l4+1)if K4[k][w]>K4[k][w-1]]for k in R_(kA+1)]if g4 else[[(0,0)]]
		bs=(-1,0,0,0,0,0,0,bi)
		for k4 in(R_(kA+1)if g4 else(0,)):
			for k3 in(R_(kA-k4+1)if g3 else(0,)):
				for k2 in(R_(kA-k4-k3+1)if g2 else(0,)):
					r1=K1[kA-k4-k3-k2]
					for w4,v4 in J4[k4]:
						rm3=l3-w4;rm2_0=l2-w4;ro_0=l1-w4
						for w3,v3 in J3[k3]:
							if w3>rm3:break
							rm2=rm2_0-w3;ro=ro_0-w3;v34=v4+v3
							for w2,v2 in J2[k2]:
								if w2>rm2:break
								v=v34+v2+r1[ro-w2]+ri
								if v>bs[0]:bs=(v,k2,k3,k4,w2,w3,w4,bi)
		return bs
	bs=_sv(0,0,None)
	for i,(lo,hi)in E_(rows):
		if hi>nA and lo<nB:
			cd=_sv(floor(MX_(lo,nA)),R[i],i)
			if cd[0]>bs[0]:bs=cd
	S,bk2,bk3,bk4,bw2,bw3,bw4,M_=bs;wB=floor(MX_(rows[M_][0],nA))if M_ is not None else 0;T1,T2,T3,T4,b=L1-wB-bw2-bw3-bw4,bw2,bw3,bw4,[]
	for K_,Y_,kk,Tt in((K1,Y1,kA-bk2-bk3-bk4,T1),(K2,Y2,bk2,T2),(K3,Y3,bk3,T3),(K4,Y4,bk4,T4)):
		for k in R_(kk,0,-1):
			for wt,vl,ix in Y_:
				if wt<=Tt and K_[k-1][Tt-wt]+vl==K_[k][Tt]:b.append(ix);Tt-=wt;break
	assert S_(R[i]for i in b)+(R[M_]if M_ is not None else 0)==S;return Fr(S,1<<e),dict(A=b,B=M_)
def verify_boot_gate_knapsack_2g(desc,dd,bkm,bt2,b2on,kfn,afn,bkm2=0,bt3=0.,bkm3=0,bt4=0.):
	j=desc['boot_knap'];Aa=j['params'];V=[tuple(x)for x in j['rows']];AJ,Ab,n,_=dd['boot'];Ac,r=dd['ea'];AK=dd['plan59'];l=float(min(a[0]for a in AK));AL=(AJ-l)/96;s,i,e=l+Ac*AL,l+Ab*AL,float(AJ);bm=l+bkm*AL if b2on else None;t2=bt2 if b2on else None;b3on=bool(b2on and bkm2 and bt3);bm2=l+bkm2*AL if b3on else None;t3=bt3 if b3on else None;b4on=bool(b3on and bkm3 and bt4);bm3=l+bkm3*AL if b4on else None;t4=bt4 if b4on else None
	AM=Aa==dict(LB=l,x_ea=s,nA=i,nB=e,kA=n,tau=r,b_mid=bm,tau2=t2,b_mid2=bm2,tau3=t3,b_mid3=bm3,tau4=t4)and desc['lb']==l and bool(b2on)==bool(desc.get('boot_2gate_on'))
	AN=V==sorted((a[0],a[1])for a in AK if a[2]=='f')and V[0][0]==l and all(V[k][1]==V[k+1][0]for k in R_(L_(V)-1))and V[-1][1]>=e
	tm=lambda vs,lm:MX_([v for(lo,_),v in zip(V,vs)if lo<lm-1e-9]+[0.]);z=lambda vs:n*tm(vs,i)+tm(vs,e);A0,A1,AO=j['w_vals'],j['phi_vals'],j['c_vals']
	AP=all(abs(desc[k1]-z(vs)-desc.get(kb,0.))<=1e-12*MX_(1.,desc[k1])for k1,vs,kb in(('w_dag_one_wc',A0,'bbw'),('phi_dag_one_wc',A1,'bbp'),('c_det_one_wc',AO,'bbc')))
	def chk(rs,cf,vs,vl,xe,na,nb_,k,ta,fl,bmid=None,ta2=None,bmid2=None,ta3=None,bmid3=None,ta4=None):
		C=floor if fl else float;H=[rs[ix]for ix in cf['A']];B=rs[cf['B']]if cf['B']is not None else None;wb=C(MX_(B[0],na))if B else 0
		ok1=L_(H)<=k and all(lo<na for lo,_ in H)and(B is None or(B[1]>na and B[0]<nb_))and S_(0 if lo<xe else C(lo)for lo,_ in H)+wb<=C(ta)and S_(Fr(vs[ix])for ix in cf['A'])+(Fr(vs[cf['B']])if B else 0)==vl
		if bmid is not None and ta2:ok1&=S_(0 if lo<bmid else C(lo)for lo,_ in H)+wb<=C(ta2)
		if bmid2 is not None and ta3:ok1&=S_(0 if lo<bmid2 else C(lo)for lo,_ in H)+wb<=C(ta3)
		if bmid3 is not None and ta4:ok1&=S_(0 if lo<bmid3 else C(lo)for lo,_ in H)+wb<=C(ta4)
		return ok1
	def br(rs,vs,xe,na,nb_,k,ta,fl,bmid=None,ta2=None,bmid2=None,ta3=None,bmid3=None,ta4=None):
		H=[Fr(v)for v in vs];dn=1
		for h in H:dn=dn*h.denominator//gcd(dn,h.denominator)
		J=[I_(h*dn)for h in H];C=floor if fl else float;t2c=C(ta2)if(bmid is not None and ta2)else None;t3c=C(ta3)if(t2c is not None and bmid2 is not None and ta3)else None;t4c=C(ta4)if(t3c is not None and bmid3 is not None and ta4)else None
		Q=[(0 if lo<xe else C(lo),0 if(t2c is None or lo<bmid)else C(lo),0 if(t3c is None or lo<bmid2)else C(lo),0 if(t4c is None or lo<bmid3)else C(lo),vl)for(lo,_),vl in zip(rs,J)if lo<na];R=[(C(MX_(lo,na)),C(MX_(lo,na))if t2c is not None else 0,C(MX_(lo,na))if t3c is not None else 0,C(MX_(lo,na))if t4c is not None else 0,vl)for(lo,hi),vl in zip(rs,J)if hi>na and lo<nb_]+[(0,0,0,0,0)];ta=C(ta);bs=0
		for kk in R_(k+1):
			for cb in itertools.combinations_with_replacement(Q,kk):
				l1=S_(x[0]for x in cb);l2=S_(x[1]for x in cb);l3=S_(x[2]for x in cb);l4=S_(x[3]for x in cb)
				if l1<=ta and(t2c is None or l2<=t2c)and(t3c is None or l3<=t3c)and(t4c is None or l4<=t4c):
					mv=S_(x[4]for x in cb)
					for u1,u2,u3,u4,ov in R:
						if l1+u1<=ta and(t2c is None or l2+u2<=t2c)and(t3c is None or l3+u3<=t3c)and(t4c is None or l4+u4<=t4c)and mv+ov>bs:bs=mv+ov
		return Fr(bs,dn)
	A4=A5=A6=True;AQ={}
	for nm,u,ae,vw,bb_ in(('w',A0,desc['w_dag_one'],desc['w_dag_one_wc'],desc.get('bbw',0.)),('phi',A1,desc['phi_dag_one'],desc['phi_dag_one_wc'],desc.get('bbp',0.)),('c_det',AO,desc['c_det_one'],desc['c_det_one_wc'],desc.get('bbc',0.))):
		W,f=kfn(V,u,l,s,i,e,n,r,bm,t2,bm2,t3,bm3,t4);W3,_=kfn(V,u,l,s,i,e,n,r,bm,t2,bm2,t3);W2,_=kfn(V,u,l,s,i,e,n,r,bm,t2);W1,_=kfn(V,u,l,s,i,e,n,r);A4&=abs(ae-((min(afn(W),vw-bb_)if j['on']else vw-bb_)+bb_))<=1e-12*MX_(1.,abs(ae));A5&=chk(V,f,u,W,s,i,e,n,r,True,bm,t2,bm2,t3,bm3,t4);A6&=W<=W3<=W2<=W1 and W<=Fr(n)*Fr(tm(u,i))+Fr(tm(u,e));AQ[nm]=dict(bound=float(W),bound_3g=float(W3),bound_2g=float(W2),bound_1g=float(W1),worst_row=vw,ratio=float(W)/vw,A_rows=[V[k]for k in sorted(f['A'])],B_row=V[f['B']]if f['B']is not None else None)
	A7=[k for k in R_(L_(V))if V[k][0]>=120];AT=[V[k]for k in A7];p=[(5*k,5*k+5)for k in R_(7)];AU=[4.,20.,7.,30.,100.,3.,40.];AV=[(AT,[A0[k]for k in A7],122.,i,e,4,500,bm,320.,bm2,240.,bm3,160.),(AT,[A1[k]for k in A7],122.,i,e,4,430,bm,280.,bm2,210.,bm3,150.),(p,[4.,1.,7.,2.,9.,3.,6.],3.,18.,30.,3,41,8.,30.,12.,22.,15.,15.),(p,[4.,1.,7.,50.,9.,3.,6.],3.,18.,30.,3,41,8.,30.,12.,22.,15.,15.),(p,AU,5.,20.,30.,3,41,10.,28.,14.,20.,None,None),(p,AU,5.,20.,30.,3,33,None,None,None,None,None,None),(p,[0.25]*7,3.,18.,30.,3,41,8.,30.,12.,22.,15.,15.)];A8=A9=AA=True
	for Y,b,d,L,T,Z,g,bm_,t2_,bm2_,t3_,bm3_,t4_ in AV:W,f=kfn(Y,b,Y[0][0],d,L,T,Z,g,bm_,t2_,bm2_,t3_,bm3_,t4_);A8&=W==br(Y,b,d,L,T,Z,g,True,bm_,t2_,bm2_,t3_,bm3_,t4_);A9&=chk(Y,f,b,W,d,L,T,Z,g,True,bm_,t2_,bm2_,t3_,bm3_,t4_);AA&=W<kfn(Y,b,Y[0][0],d,L,T,Z,Z*L+T)[0]or b[0]==0.25
	q=48;st=[20261126]
	def rh(nv):st[0]=(st[0]*0x5851F42D4C957F2D+0x14057B7EF767814F)&((1<<64)-1);return(st[0]>>33)%nv
	def pk(bd,a0,z0,q0):
		cd=[av for av in bd if a0<=av<=z0]
		return cd[rh(L_(cd))]if(cd and rh(2))else(ceil(a0*q0)+rh(MX_(1,floor(z0*q0)-ceil(a0*q0)+1)))/q0
	w=True;AF=AG=AH=0
	for ix in R_(q):
		AX=[1+rh(4)for _ in R_(5+rh(4))];AI=[0]
		for x in AX:AI.append(AI[-1]+x)
		o=[x/2. for x in AI];Y=[(o[k],o[k+1])for k in R_(L_(AX))];AY=o[-1];T=pk(o,AY/2.+0.5,AY,2);L=pk(o,0.5,T-0.5,2);d=pk(o,0.,L,4);Z=1+rh(3);g=(1+rh(I_(Z*L+T)))/2.;bm_=pk(o,d,L,4)if ix%4!=3 else None;t2_=(I_(2*L)+rh(MX_(1,I_(2*(g-L))+1)))/2. if(bm_ is not None and g>=L and rh(2))else((1+rh(MX_(1,I_(2*g))))/2. if bm_ is not None else None);bm2_=pk(o,bm_,L,4)if(ix%4 in(0,1)and bm_ is not None and bm_<L)else None;t3_=(I_(2*L)+rh(MX_(1,I_(2*(t2_-L))+1)))/2. if(bm2_ is not None and t2_>=L and rh(2))else((1+rh(MX_(1,I_(2*t2_))))/2. if bm2_ is not None else None);bm3_=pk(o,bm2_,L,4)if(ix%4==0 and bm2_ is not None and bm2_<L)else None;t4_=(I_(2*L)+rh(MX_(1,I_(2*(t3_-L))+1)))/2. if(bm3_ is not None and t3_>=L and rh(2))else((1+rh(MX_(1,I_(2*t3_))))/2. if bm3_ is not None else None);b=[(rh(9)if rh(5)else 0)/4. for _ in Y];W,f=kfn(Y,b,0.,d,L,T,Z,g,bm_,t2_,bm2_,t3_,bm3_,t4_);w&=W==br(Y,b,d,L,T,Z,g,True,bm_,t2_,bm2_,t3_,bm3_,t4_)and W>=br(Y,b,d,L,T,Z,g,False,bm_,t2_,bm2_,t3_,bm3_,t4_)and chk(Y,f,b,W,d,L,T,Z,g,True,bm_,t2_,bm2_,t3_,bm3_,t4_);AF+=W<kfn(Y,b,0.,d,L,T,Z,Z*L+T)[0];AG+=f['B']is not None;AH+=any(x%1!=0 for x in(d,L,T,g))
	w&=AF>=q//3 and AG>=q//4 and AH>=q//4
	return dict(ok=bool(AM and AN and AP and A4 and A5 and A6 and A8 and A9 and AA and w),params_from_stored_data_ok=AM,rows_tile_ok=AN,worst_row_rederived_ok=AP,dp_reproduces_exported_ok=A4,argmax_certificate_ok=A5,bound_le_worst_row_exact_ok=A6,equals_exhaustive_enumeration_ok=A8,reduced_argmax_certificates_ok=A9,reduced_budgets_bind_ok=AA,random_instances_ok=w,random_instances=q,random_budget_binding=AF,random_with_B_child=AG,random_fractional_edges=AH,reduced_instances=L_(AV),knap_on=j['on'],knap_2gate=bool(b2on),knap_3gate=b3on,knap_4gate=b4on,gate_binds=desc['w_dag_one']<desc['w_dag_one_wc']and desc['phi_dag_one']<desc['phi_dag_one_wc'],bounds=AQ,tau=r,tau2=t2,b_mid=bm,tau3=t3,b_mid2=bm2,tau4=t4,b_mid3=bm3,kA=n,x_ea=s,nA=i,nB=e)
def verify_v70_la_and_bound_kernels(k58,M,DESC):
	M64=(1<<64)-1;wn=('desc_bound_q2_line8','mont4_cios','s_sw_dot5_lazy','s_sw_t_acc5_row','cx_muladd_u64');mc,sg,cm,cs={},{},None,None
	def _ex(lns):
		o,i=[],0
		while i<L_(lns):
			s=lns[i]
			if s.startswith('.rept '):
				n=I_(s.split()[1]);i+=1;b=[]
				while lns[i]!='.endr':b.append(lns[i]);i+=1
				o.extend(_ex(b)*n);i+=1;continue
			if s.startswith('.if '):
				cd=I_(s.split()[1])!=0;i+=1;tb,eb,dp,ie=[],[],0,False
				while i<L_(lns):
					t=lns[i]
					if t.startswith('.if '):dp+=1
					elif t=='.endif':
						if dp==0:break
						dp-=1
					elif t=='.else'and dp==0:ie=True;i+=1;continue
					(eb if ie else tb).append(t);i+=1
				o.extend(_ex(tb if cd else eb));i+=1;continue
			tk=s.split(None,1);nm=tk[0]
			if nm in mc:
				ps,bd=mc[nm];ag=[a.strip()for a in tk[1].split(',')]if L_(tk)>1 else[];sb=[]
				for bl in bd:
					for p,a in zip(ps,ag):bl=bl.replace('\\'+p,a)
					sb.append(bl)
				o.extend(_ex(sb));i+=1;continue
			o.append(s);i+=1
		return o
	for raw in SB.ko(k58):
		s=raw.strip()
		if s.startswith('//@seg '):nm=s.split()[1];cs=nm if nm in wn else None;sg.setdefault(nm,[])if cs else None;continue
		if s.startswith('//@end'):cs=None;continue
		cd=raw.split('//',1)[0].strip()
		if not cd or cd.startswith(('.arch','.text','.align','.globl')):continue
		if cd.startswith('.macro '):p=cd[7:].split(None,1);cm=(p[0],[a.strip()for a in p[1].split(',')]if L_(p)>1 else[],[]);continue
		if cd=='.endm':mc[cm[0]]=(cm[1],cm[2]);cm=None;continue
		if cm is not None:cm[2].append(cd);continue
		if cs is not None:sg[cs].append(cd)
	sg={k:_ex(v)for k,v in sg.items()};iv=S_(1 for ls in sg.values()for ln in ls if not ln.endswith(':')and any(x in ln for x in('x18','w18',' v0',' q0',' d0',' z0')));_pc={}
	for _k,_ls in sg.items():
		_in,_lb=[],{}
		for ln in _ls:
			if ln.endswith(':'):_lb[ln[:-1]]=L_(_in)
			else:tk=ln.split(None,1);_in.append((tk[0],[a.strip()for a in re.split(r',(?![^\[]*\])',tk[1])]if L_(tk)>1 else[],ln))
		_pc[_k]=(_in,_lb)
	def _rn(nm,rg,mm):
		ins,lb=_pc[nm];R=[0]*32;R[31]=1<<28
		for k,v in rg.items():R[k]=v&M64
		for k in R_(19,30):R[k]=0xA5A5000000000000|k
		s0,c0,Z,C,pc,ops=R[31],R[19:30],0,0,0,0;rx=lambda t:31 if t in('xzr','wzr','sp')else I_(t[1:]);gv=lambda t:0 if t in('xzr','wzr')else R[rx(t)]
		def sv(t,v):
			if t not in('xzr','wzr'):R[rx(t)]=v&M64
		while pc<L_(ins):
			op,ag,ln=ins[pc];pc+=1;ops+=1
			if op=='ret':break
			elif op=='mov':sv(ag[0],I_(ag[1][1:])if ag[1].startswith('#')else gv(ag[1]))
			elif op in('add','adds','sub','subs','adc','adcs','sbcs'):
				a=gv(ag[1]);b=I_(ag[2][1:])if ag[2].startswith('#')else gv(ag[2])
				if op in('add','adds'):r=a+b;c_=(r>>64)&1
				elif op in('sub','subs'):r=(a-b)&M64;c_=1 if a>=b else 0
				elif op in('adc','adcs'):r=a+b+C;c_=(r>>64)&1
				else:r=a+((~b)&M64)+C;c_=(r>>64)&1
				r&=M64;sv(ag[0],r)
				if op in('adds','subs','adcs','sbcs'):Z=1 if r==0 else 0;C=c_
			elif op=='cmp':a=gv(ag[0]);b=I_(ag[1][1:])if ag[1].startswith('#')else gv(ag[1]);Z=1 if a==b else 0;C=1 if a>=b else 0
			elif op=='csel':sv(ag[0],gv(ag[1])if C else gv(ag[2]))
			elif op=='mul':sv(ag[0],(gv(ag[1])*gv(ag[2]))&M64)
			elif op=='umulh':sv(ag[0],(gv(ag[1])*gv(ag[2]))>>64)
			elif op=='lsr':sv(ag[0],gv(ag[1])>>(I_(ag[2][1:])if ag[2].startswith('#')else(gv(ag[2])&63)))
			elif op=='and':sv(ag[0],gv(ag[1])&(I_(ag[2][1:])if ag[2].startswith('#')else gv(ag[2])))
			elif op=='cbz':
				if gv(ag[0])==0:pc=lb[ag[1]]
			elif op=='staddb':ad=gv(ag[1][1:-1]);mm[ad]=(mm.get(ad,0)+(gv(ag[0])&255))&255
			elif op in('ldr','str','strb'):
				m=ag[1]
				if L_(ag)==3:br=m[1:-1];ad=gv(br);sv(br,ad+I_(ag[2][1:]))
				else:ps=[x.strip()for x in m[1:-1].split(',')];br=ps[0];ad=gv(br)+(I_(ps[1][1:])if L_(ps)>1 else 0)
				if op=='ldr':sv(ag[0],mm.get(ad,0))
				elif op=='strb':mm[ad]=gv(ag[0])&255
				else:mm[ad]=gv(ag[0])
			elif op in('ldp','stp'):
				m=ag[2];post=L_(ag)==4;pre=m.endswith('!');ps=[x.strip()for x in m.rstrip('!')[1:-1].split(',')];br=ps[0];off=I_(ps[1][1:])if L_(ps)>1 else 0;ad=gv(br)+(0 if post else off)
				if pre:sv(br,ad)
				if op=='ldp':sv(ag[0],mm.get(ad,0));sv(ag[1],mm.get(ad+8,0))
				else:mm[ad]=gv(ag[0]);mm[ad+8]=gv(ag[1])
				if post:sv(br,gv(br)+I_(ag[3][1:]))
			elif op in('b.lo','b.hs','b.eq','b.ne'):
				if((C==0)if op=='b.lo'else(C==1)if op=='b.hs'else(Z==1)if op=='b.eq'else(Z==0)):pc=lb[ag[0]]
			else:raise ValueError(ln)
		assert R[31]==s0 and R[19:30]==c0;return R,mm,ops
	import math as _m0,random as _r0
	rg=_r0.Random(20261204);Rr=M.R_BN254;r0=(-pow(Rr,-1,1<<64))&M64;iR=pow(1<<256,-1,Rr)
	gl=lambda v:[(v>>(64*i))&M64 for i in R_(4)];fl=lambda ls:S_(ls[i]<<(64*i)for i in R_(L_(ls)))
	wm=lambda mm,ba,ls:[mm.__setitem__(ba+8*i,v&M64)for i,v in E_(ls)];rm=lambda mm,ba,n:[mm.get(ba+8*i,0)for i in R_(n)]
	er=m4_o=d5_o=t5_o=cx_o=0;ln_ok=True;ln_mx=0.
	for nc in(1,2,3,4,5,6,7,8,9,15,16,17,19,31,32,52,64,83,128):
		A,B,C_,x0=rg.randint(1,1000),rg.randint(-20000,20000),rg.randint(1<<30,1<<40),rg.randint(-64,64);T=A*(x0+nc//2)**2+B*(x0+nc//2)+C_+rg.randint(0,50000)
		_,mm,op=_rn('desc_bound_q2_line8',{0:A,1:B&M64,2:C_&M64,3:x0&M64,4:T,5:4096,6:nc},{})
		ln_ok&=(op+4<=4.5*nc+30.0);ln_mx=MX_(ln_mx,(op+4-4.5*nc))
		for bi in R_(nc//8):
			by=mm[4096+bi]
			for k in R_(8):er+=((by>>(7-k))&1)!=(1 if A*(x0+8*bi+k)**2+B*(x0+8*bi+k)+C_<=T else 0)
		rem=nc%8
		if rem:
			by=mm[4096+nc//8]
			for k in R_(rem):er+=((by>>(rem-1-k))&1)!=(1 if A*(x0+(nc-rem)+k)**2+B*(x0+(nc-rem)+k)+C_<=T else 0)
	for(A,B,C_,x0,nc)in((1,0,117*117,-117,128),(1<<45,0,1<<62,-117,128),(1<<45,1<<53,1<<62,-117,128)):
		T=A*(x0+nc//2)**2+B*(x0+nc//2)+C_;_,mm,op=_rn('desc_bound_q2_line8',{0:A,1:B&M64,2:C_&M64,3:x0&M64,4:T,5:4096,6:nc},{});ln_ok&=(op+4<=4.5*nc+30.0);ln_mx=MX_(ln_mx,(op+4-4.5*nc))
		for bi in R_(nc//8):
			by=mm[4096+bi]
			for k in R_(8):er+=((by>>(7-k))&1)!=(1 if A*(x0+8*bi+k)**2+B*(x0+8*bi+k)+C_<=T else 0)
	rmax=117;Aa=rmax*rmax;J=[0]*(Aa+1);fv=0
	while fv*fv<=Aa:J[fv*fv]+=1 if fv==0 else 2;fv+=1
	nz=[i for i,v in E_(J)if v];t2=[0]*(Aa+1)
	for a in nz:
		for b in nz:
			if a+b>Aa:break
			t2[a+b]+=J[a]*J[b]
	def _pm(p,q):
		b1=I_.from_bytes(b''.join(x.to_bytes(6,'little')for x in p),'little');b2=I_.from_bytes(b''.join(x.to_bytes(6,'little')for x in q),'little')
		out=((b1*b2)&((1<<(48*(Aa+1)))-1)).to_bytes(6*(Aa+1),'little');return[I_.from_bytes(out[6*i:6*i+6],'little')for i in R_(Aa+1)]
	t4=_pm(t2,t2);t5=_pm(t4,J);t6=_pm(t4,t2);p6=[0]*(Aa+1);ps_=0
	for i in R_(Aa+1):ps_+=t6[i];p6[i]=ps_
	prs=sorted({r[7]for r in M.load_data()['descent']['plan59']}|{73,74});ch_ok=True;min_rat=9e9
	for R_r in prs:
		R2=R_r*R_r;n11=_m0.sumprod(t5[:R2+1],p6[R2::-1]);n12=_m0.sumprod(t6[:R2+1],p6[R2::-1]);rat=n12/(n11*R_r);min_rat=min(min_rat,rat);ch_ok&=rat>=.7 and 4.5+30.*n11/n12<=DESC.bound_cell_ir(R_r)
	for i in R_(32):
		a=Rr-1 if i==0 else 0 if i==1 else rg.randrange(Rr);b=Rr-1 if i==0 else rg.randrange(Rr);mm={};wm(mm,256,gl(a));wm(mm,512,gl(b));wm(mm,768,gl(Rr))
		_,mm,op=_rn('mont4_cios',{0:256,1:512,2:768,3:r0,4:1024},mm);m4_o=MX_(m4_o,op);er+=fl(rm(mm,1024,4))!=(a*b*iR)%Rr
	for i in R_(16):
		ss=[Rr-1 if i==0 else rg.randrange(Rr)for _ in R_(5)];vv=[Rr-1 if i==0 else rg.randrange(Rr)for _ in R_(5)];mm={};wm(mm,768,gl(Rr))
		for k in R_(5):wm(mm,4096+32*k,gl(ss[k]));wm(mm,8192+32*k,gl(vv[k]))
		_,mm,op=_rn('s_sw_dot5_lazy',{0:4096,1:8192,2:768,3:r0,4:12288},mm);d5_o=MX_(d5_o,op);er+=fl(rm(mm,12288,4))!=(S_(a*b for a,b in zip(ss,vv))*iR)%Rr
	mm,acc={},[0]*5
	for i in R_(16):
		ss=[Rr-1 if i==0 else rg.randrange(Rr)for _ in R_(5)];w=Rr-1 if i==0 else rg.randrange(Rr);wm(mm,256,gl(w))
		for k in R_(5):wm(mm,4096+32*k,gl(ss[k]));acc[k]+=ss[k]*w
		_,mm,op=_rn('s_sw_t_acc5_row',{0:4096,1:256,2:8192},mm);t5_o=MX_(t5_o,op)
	for k in R_(5):er+=fl(rm(mm,8192+80*k,9))!=acc[k]
	n_=16;xs=[M64 if i==0 else rg.randrange(1<<64)for i in R_(n_)];vs=[Rr-1 if i==0 else rg.randrange(Rr)for i in R_(n_)];mm={};wm(mm,4096,xs)
	for i in R_(n_):wm(mm,8192+32*i,gl(vs[i]))
	_,mm,op=_rn('cx_muladd_u64',{0:4096,1:8192,2:n_,3:16384},mm);cx_o=(op-8)/n_;er+=fl(rm(mm,16384,6))!=S_(a*b for a,b in zip(xs,vs))
	ov=5*Rr<(1<<256)and(1<<40)*(Rr-1)**2<(1<<576)and(1<<38)*M64*(Rr-1)<(1<<384)and(1<<54)*M64*M64<M.NTT3_PRIMES[0]*M.NTT3_PRIMES[1]*M.NTT3_PRIMES[2]and(2*117*117<(1<<63))and((1<<45)*117*117+(1<<53)*117+(1<<62)<(1<<63))and((1<<62)>(1<<53)*117)
	ok=iv==0 and er==0 and ov and ln_ok and ch_ok and m4_o<=M.LA_MONT4_IR and d5_o+m4_o+t5_o<=M.LA_DENSE_ROW_IR and cx_o<=M.LA_CX_IR
	return dict(ok=ok,isa_violations=iv,errs=er,overflow_proofs_ok=ov,line8_bound_ok=ln_ok,line8_max_chord_overhead=round(ln_mx,2),chord_ratio_theta11_ok=ch_ok,min_chord_over_R=round(min_rat,4),bound_r9_ir=round(DESC.bound_cell_ir(9),3),bound_r73_ir=round(DESC.bound_cell_ir(73),3),bound_r117_ir=round(DESC.bound_cell_ir(117),3),mont4_ir=m4_o,s_sw_dot5_ir=d5_o,s_sw_t_acc5_ir=t5_o,dense_row_total_ir=d5_o+m4_o+t5_o,dense_row_budget=M.LA_DENSE_ROW_IR,cx_ir_per_entry=round(cx_o,2),cx_budget=M.LA_CX_IR)
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)
