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
	H=Fr(1<<128)*Fr(1764)**6*Fr(1000)**6*U(G6)**2;I=Fr(1764)*Fr(44000,100)**2*196608-1;F=[]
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
def verify_boot_gate_knapsack_2g(desc,dd,bkm,bt2,b2on,kfn,afn):
	j=desc['boot_knap'];Aa=j['params'];V=[tuple(x)for x in j['rows']];AJ,Ab,n,_=dd['boot'];Ac,r=dd['ea'];AK=dd['plan59'];l=float(min(a[0]for a in AK));AL=(AJ-l)/96;s,i,e=l+Ac*AL,l+Ab*AL,float(AJ)
	AM=Aa==dict(LB=l,x_ea=s,nA=i,nB=e,kA=n,tau=r,b_mid=None,tau2=None)and desc['lb']==l and not b2on;AN=V==sorted((a[0],a[1])for a in AK if a[2]=='f')and V[0][0]==l and all(V[k][1]==V[k+1][0]for k in R_(L_(V)-1))and V[-1][1]>=e
	tm=lambda vs,lm:MX_([v for(lo,_),v in zip(V,vs)if lo<lm-1e-9]+[0.]);z=lambda vs:n*tm(vs,i)+tm(vs,e);A0,A1,AO=j['w_vals'],j['phi_vals'],j['c_vals']
	AP=all(abs(desc[k1]-z(vs)-desc.get(kb,0.))<=1e-12*MX_(1.,desc[k1])for k1,vs,kb in(('w_dag_one_wc',A0,'bbw'),('phi_dag_one_wc',A1,'bbp'),('c_det_one_wc',AO,'bbc')))
	def chk(rs,cf,vs,vl,xe,na,nb_,k,ta,fl):
		C=floor if fl else float;H=[rs[ix]for ix in cf['A']];B=rs[cf['B']]if cf['B']is not None else None
		return L_(H)<=k and all(lo<na for lo,_ in H)and(B is None or(B[1]>na and B[0]<nb_))and S_(0 if lo<xe else C(lo)for lo,_ in H)+(C(MX_(B[0],na))if B else 0)<=C(ta)and S_(Fr(vs[ix])for ix in cf['A'])+(Fr(vs[cf['B']])if B else 0)==vl
	def br(rs,vs,xe,na,nb_,k,ta,fl):
		H=[Fr(v)for v in vs];dn=1
		for h in H:dn=dn*h.denominator//gcd(dn,h.denominator)
		J=[I_(h*dn)for h in H];C=floor if fl else float;Q=[(0 if lo<xe else C(lo),vl)for(lo,_),vl in zip(rs,J)if lo<na];R=[(C(MX_(lo,na)),vl)for(lo,hi),vl in zip(rs,J)if hi>na and lo<nb_]+[(0,0)]
		ta=C(ta);bs=0
		for kk in R_(k+1):
			for cb in itertools.combinations_with_replacement(Q,kk):
				l1=S_(x[0]for x in cb)
				if l1<=ta:
					mv=S_(x[1]for x in cb)
					for u1,ov in R:
						if l1+u1<=ta and mv+ov>bs:bs=mv+ov
		return Fr(bs,dn)
	A4=A5=A6=True;AQ={}
	for nm,u,ae,vw,bb_ in(('w',A0,desc['w_dag_one'],desc['w_dag_one_wc'],desc.get('bbw',0.)),('phi',A1,desc['phi_dag_one'],desc['phi_dag_one_wc'],desc.get('bbp',0.)),('c_det',AO,desc['c_det_one'],desc['c_det_one_wc'],desc.get('bbc',0.))):
		W,f=kfn(V,u,l,s,i,e,n,r);A4&=abs(ae-((min(afn(W),vw-bb_)if j['on']else vw-bb_)+bb_))<=1e-12*MX_(1.,abs(ae));A5&=chk(V,f,u,W,s,i,e,n,r,True);A6&=W<=Fr(n)*Fr(tm(u,i))+Fr(tm(u,e))
		AQ[nm]=dict(bound=float(W),worst_row=vw,ratio=float(W)/vw,A_rows=[V[k]for k in sorted(f['A'])],B_row=V[f['B']]if f['B']is not None else None)
	A7=[k for k in R_(L_(V))if V[k][0]>=120];AT=[V[k]for k in A7];p=[(5*k,5*k+5)for k in R_(7)];AU=[4.,20.,7.,30.,100.,3.,40.];AV=[(AT,[A0[k]for k in A7],122.,i,e,4,500),(AT,[A1[k]for k in A7],122.,i,e,4,430),(p,[4.,1.,7.,2.,9.,3.,6.],3.,18.,30.,3,41),(p,[4.,1.,7.,50.,9.,3.,6.],3.,18.,30.,3,41),(p,AU,5.,20.,30.,3,41),(p,AU,5.,20.,30.,3,33),(p,[0.25]*7,3.,18.,30.,3,41)]
	A8=A9=AA=True
	for Y,b,d,L,T,Z,g in AV:W,f=kfn(Y,b,Y[0][0],d,L,T,Z,g);A8&=W==br(Y,b,d,L,T,Z,g,True);A9&=chk(Y,f,b,W,d,L,T,Z,g,True);AA&=W<kfn(Y,b,Y[0][0],d,L,T,Z,Z*L+T)[0]or b[0]==0.25
	q=48;st=[20261126]
	def rh(nv):st[0]=(st[0]*0x5851F42D4C957F2D+0x14057B7EF767814F)&((1<<64)-1);return(st[0]>>33)%nv
	def pk(bd,a0,z0,q0):
		cd=[av for av in bd if a0<=av<=z0]
		if cd and rh(2):return cd[rh(L_(cd))]
		B0=ceil(a0*q0);return(B0+rh(MX_(1,floor(z0*q0)-B0+1)))/q0
	w=True;AF=AG=AH=0
	for _ in R_(q):
		AX=[1+rh(4)for _ in R_(5+rh(4))];AI=[0]
		for x in AX:AI.append(AI[-1]+x)
		o=[x/2. for x in AI];Y=[(o[k],o[k+1])for k in R_(L_(AX))];AY=o[-1];T=pk(o,AY/2.+0.5,AY,2);L=pk(o,0.5,T-0.5,2);d=pk(o,0.,L,4);Z=1+rh(3);g=(1+rh(I_(Z*L+T)))/2.
		b=[(rh(9)if rh(5)else 0)/4. for _ in Y];W,f=kfn(Y,b,0.,d,L,T,Z,g);w&=W==br(Y,b,d,L,T,Z,g,True)and W>=br(Y,b,d,L,T,Z,g,False)and chk(Y,f,b,W,d,L,T,Z,g,True);AF+=W<kfn(Y,b,0.,d,L,T,Z,Z*L+T)[0];AG+=f['B']is not None;AH+=any(x%1!=0 for x in(d,L,T,g))
	w&=AF>=q//3 and AG>=q//4 and AH>=q//4
	return dict(ok=bool(AM and AN and AP and A4 and A5 and A6 and A8 and A9 and AA and w),params_from_stored_data_ok=AM,rows_tile_ok=AN,worst_row_rederived_ok=AP,dp_reproduces_exported_ok=A4,argmax_certificate_ok=A5,bound_le_worst_row_exact_ok=A6,equals_exhaustive_enumeration_ok=A8,reduced_argmax_certificates_ok=A9,reduced_budgets_bind_ok=AA,random_instances_ok=w,random_instances=q,random_budget_binding=AF,random_with_B_child=AG,random_fractional_edges=AH,reduced_instances=L_(AV),knap_on=j['on'],knap_2gate=False,gate_binds=desc['w_dag_one']<desc['w_dag_one_wc']and desc['phi_dag_one']<desc['phi_dag_one_wc'],bounds=AQ,tau=r,tau2=None,b_mid=None,kA=n,x_ea=s,nA=i,nB=e)
def verify_v70_mont4_and_bound(k58_path,r_mod):
	import re;M64=(1<<64)-1;R0I=(-pow(r_mod,-1,1<<64))&M64;R2I=pow(1<<256,-1,r_mod);RS=0xDEADBEEFCAFEBABE
	mc={};ri=[];si={};cs=cm=None;rk=[]
	def ex(ps,bd,ag):
		o=[];c=[]
		for l in bd:
			for p,a in zip(ps,ag):l=l.replace('\\'+p,a)
			s=l.strip()
			if s.startswith('.if '):c.append(all(c)and int(s[4:],0)!=0);continue
			if s=='.else':v=c.pop();c.append(all(c)and not v);continue
			if s=='.endif':c.pop();continue
			if not all(c)or not s:continue
			t=s.split(None,1)
			if t[0]in mc:o.extend(ex(*mc[t[0]],[a.strip()for a in t[1].split(',')]if len(t)>1 else[]))
			else:o.append(s)
		return o
	def em(s):
		if rk:rk[-1][1].append(s)
		else:
			ri.append(s)
			if cs and not s.endswith(':'):si.setdefault(cs,[]).append(s)
	for rw in open(k58_path,encoding='ascii'):
		s=rw.strip()
		if s.startswith('//@seg '):cs=s.split()[1];continue
		if s.startswith('//@end'):cs=None;continue
		c=rw.split('//',1)[0].strip()
		if not c or c.startswith(('.arch','.text','.align','.globl')):continue
		if c.startswith('.macro '):p=c[7:].split(None,1);cm=(p[0],[a.strip()for a in p[1].split(',')]if len(p)>1 else[],[]);continue
		if c=='.endm':mc[cm[0]]=(cm[1],cm[2]);cm=None;continue
		if cm:cm[2].append(c);continue
		if c.startswith('.rept '):rk.append((int(c.split()[1]),[]));continue
		if c=='.endr':
			n,bd=rk.pop()
			for _ in range(n):
				for b in bd:
					t=b.split(None,1)
					for x in(ex(*mc[t[0]],[a.strip()for a in t[1].split(',')]if len(t)>1 else[])if t[0]in mc else[b]):em(x)
			continue
		t=c.split(None,1)
		for x in(ex(*mc[t[0]],[a.strip()for a in t[1].split(',')]if len(t)>1 else[])if t[0]in mc else[c]):em(x)
	ins=[];lb={}
	for x in ri:
		if x.endswith(':'):lb[x[:-1]]=len(ins)
		else:ins.append(x)
	ts=('desc_bound_q2_bitmask64','mont4_cios','s_sw_dot5_lazy','s_sw_t_acc5_row','cx_muladd_u64')
	isa=all(not re.search(r'\b[xw]18\b',x)and not(x.split()[0][0]in'fvqdz'or x.startswith('dc '))for k in ts for x in si.get(k,[]))
	rg=lambda s:32 if s=='xzr'else 31 if s=='sp'else int(s[1:])
	def rn(en,r0,mm):
		R=[0]*33;SP=0x7FFF00000000;R[31]=SP;R[30]=RS;sn={k:0xA5A5000000000000|k for k in range(19,30)}
		for k,v in sn.items():R[k]=v
		for k,v in r0.items():R[k]=v&M64
		M=dict(mm);pc=lb[en];st=Cf=Zf=0
		while True:
			s=ins[pc];pc+=1;st+=1;assert st<50000;op,_,rt=s.partition(' ');rt=rt.strip()
			if op=='ret':break
			if op=='b'or(op=='b.ne'and not Zf)or(op=='b.lo'and not Cf)or(op=='b.hs'and Cf):pc=lb[rt];continue
			if op.startswith('b.'):continue
			if op in('stp','ldp','str','ldr'):
				is2=op[2]=='p';p=rt.split(',',2 if is2 else 1);r1=rg(p[0].strip());r2=rg(p[1].strip())if is2 else 0;am=p[-1].strip();pr=am.endswith(']!');po='],'in am
				if pr or po:rb,im=(am[1:-2].split(',')if pr else am.split('],'));rb=rg(rb.strip().lstrip('['));of=int(im.strip()[1:],0)
				else:u=am[1:-1].split(',');rb=rg(u[0].strip());of=int(u[1].strip()[1:],0)if len(u)>1 else 0
				if pr:R[rb]=(R[rb]+of)&M64
				ad=R[rb]if(pr or po)else(R[rb]+of)&M64
				if op[0]=='s':
					M[ad]=R[r1]
					if is2:M[ad+8]=R[r2]
				else:
					R[r1]=M.get(ad,0)
					if is2:R[r2]=M.get(ad+8,0)
				if po:R[rb]=(R[rb]+of)&M64
			elif op=='cmp':a,b=rt.split(',');s=R[rg(a.strip())]+((~(int(b.strip()[1:],0)if b.strip()[0]=='#'else R[rg(b.strip())]))&M64)+1;Cf=int(s>M64);Zf=int((s&M64)==0)
			elif op=='mov':a,b=rt.split(',');b=b.strip();R[rg(a.strip())]=(int(b[1:],0)if b[0]=='#'else R[rg(b)])&M64
			elif op=='csel':d,a,b,cd=[x.strip()for x in rt.split(',')];R[rg(d)]=R[rg(a)]if(Cf if cd=='hs'else not Cf)else R[rg(b)]
			else:
				d,a,b=[x.strip()for x in rt.split(',')];rd=rg(d);va=R[rg(a)];vb=int(b[1:],0)if b[0]=='#'else R[rg(b)]
				if op=='mul':vl=(va*vb)&M64
				elif op=='umulh':vl=(va*vb)>>64
				elif op=='add':vl=(va+vb)&M64
				elif op=='sub':vl=(va-vb)&M64
				elif op in('adds','adcs','adc'):s=va+vb+(0 if op=='adds'else Cf);vl=s&M64;Cf=int(s>M64)if op!='adc'else Cf;Zf=int(vl==0)if op!='adc'else Zf
				elif op in('subs','sbcs'):s=va+((~vb)&M64)+(1 if op=='subs'else Cf);vl=s&M64;Cf=int(s>M64);Zf=int(vl==0)
				else:raise ValueError(s)
				if rd!=32:R[rd]=vl
			R[32]=0
		return R,M,st,R[31]==SP and R[30]==RS and all(R[k]==v for k,v in sn.items())
	t4=lambda x:[(x>>(64*i))&M64 for i in range(4)];fN=lambda M,b,n:sum(M.get(b+8*i,0)<<(64*i)for i in range(n))
	rng=random.Random(20261204);rm={0x3000+8*i:v for i,v in enumerate(t4(r_mod))}
	bo=True;bi=0.
	for A_,B_,C_,T_ in((1,-150,5625,5700),(3,-200,10000,12000),(-1,120,100,3000),(1,0,0,1000)):
		_,M1,s1,co=rn('_desc_bound_q2_bitmask64',{0:C_,1:A_+B_,2:2*A_,3:T_,4:0x4000,5:0x4010},{});bo&=co
		for w in(0,1):
			e=0
			for k in range(64):x=64*w+k;q=A_*x*x+B_*x+C_;e=(e<<1)|int(0<=q<=T_)
			bo&=M1.get(0x4000+8*w,0)==e
		bi=max(bi,(s1-2)/128.)
	m4=True;m4i=0
	for a,b in[(0,0),(1,1),(r_mod-1,r_mod-1),(r_mod-1,1)]+[(rng.randrange(r_mod),rng.randrange(r_mod))for _ in range(16)]:
		mm={**rm,**{0x1000+8*i:v for i,v in enumerate(t4(a))},**{0x2000+8*i:v for i,v in enumerate(t4(b))}}
		_,Mo,s2,co=rn('_seg_mont4_cios',{0:0x1000,1:0x2000,2:0x3000,3:R0I,4:0x4000},mm);m4&=co and fN(Mo,0x4000,4)==(a*b*R2I)%r_mod;m4i=max(m4i,s2)
	d5=True;d5i=0
	for av,bv in[([r_mod-1]*5,[r_mod-1]*5),([0]*5,[r_mod-1]*5)]+[([rng.randrange(r_mod)for _ in range(5)],[rng.randrange(r_mod)for _ in range(5)])for _ in range(12)]:
		mm=dict(rm)
		for k in range(5):
			for i,v in enumerate(t4(av[k])):mm[0x1000+32*k+8*i]=v
			for i,v in enumerate(t4(bv[k])):mm[0x2000+32*k+8*i]=v
		_,Mo,s3,co=rn('_seg_s_sw_dot5_lazy',{0:0x1000,1:0x2000,2:0x3000,3:R0I,4:0x4000},mm);d5&=co and fN(Mo,0x4000,4)==(sum(x*y for x,y in zip(av,bv))*R2I)%r_mod;d5i=max(d5i,s3)
	am={0x5000+80*k+8*i:0 for k in range(5)for i in range(10)};ae=[0]*5;t5=True;t5i=0
	for r_ in range(8):
		sv=[r_mod-1 if r_==0 else rng.randrange(r_mod)for _ in range(5)];wv=r_mod-1 if r_==0 else rng.randrange(r_mod);mm={**am,**{0x2000+8*i:v for i,v in enumerate(t4(wv))}}
		for k in range(5):
			for i,v in enumerate(t4(sv[k])):mm[0x1000+32*k+8*i]=v
			ae[k]+=sv[k]*wv
		_,Mo,s4,co=rn('_seg_s_sw_t_acc5_row',{0:0x1000,1:0x2000,2:0x5000},mm);t5&=co;t5i=max(t5i,s4);am={a:Mo[a]for a in am}
	t5&=all(fN(am,0x5000+80*k,9)==ae[k]for k in range(5))
	mm={0x6000+8*i:0 for i in range(6)};ec=0
	for k in range(32):
		xv=M64 if k<2 else rng.randrange(1<<64);vv=r_mod-1 if k<2 else rng.randrange(r_mod);mm[0x1000+8*k]=xv;ec+=xv*vv
		for i,v in enumerate(t4(vv)):mm[0x2000+32*k+8*i]=v
	_,Mo,s5,co=rn('_seg_cx_muladd_u64',{0:0x1000,1:0x2000,2:32,3:0x6000},mm);cxi=(s5-9)/32.;cxo=co and fN(Mo,0x6000,6)==ec
	ov=5*r_mod<(1<<256)and(1<<40)*(r_mod-1)**2<(1<<576)and(1<<38)*(1<<64)*(r_mod-1)<(1<<384)
	ok=bool(isa and bo and m4 and d5 and t5 and cxo and ov and bi<=4.10 and m4i<=176 and d5i<=564 and t5i<=548 and d5i+m4i+t5i<=1280 and cxi<=25.0)
	return dict(ok=ok,isa_clean_ok=isa,overflow_bounds_ok=ov,bound_q2_ok=bo,bound_q2_ir=round(bi,4),mont4_ok=m4,mont4_ir=m4i,s_sw_dot5_ok=d5,s_sw_dot5_ir=d5i,s_sw_t_acc5_ok=t5,s_sw_t_acc5_ir=t5i,la_dense_row_ir=d5i+m4i+t5i,cx_ok=cxo,cx_ir=round(cxi,3))
if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)
