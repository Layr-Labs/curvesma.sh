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
C=Fr(753729000)*Fr(71,100)**11
TMAX=R(2.**46.33)+2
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
P=Fr(71,100)
I=9000
def U(M):
	M=[[Fr(b)for b in a]for a in M];D=Fr(1)
	for B in A(N(M)):
		D*=M[B][B]
		for C in A(B+1,N(M)):E=M[C][B]/M[B][B];M[C]=[j-E*k for(j,k)in zip(M[C],M[B])]
	return D
def e():
	H=Fr(1<<128)*Fr(1764)**6*Fr(1000)**6*U(G6)**2;I=Fr(1764)*Fr(48800,100)**2*196608-1;L0=Fr(753729000);F=[]
	for E in A(12):
		G=Fr(1)
		for j in A(E):G*=(P**j)*L0
		for J in A(E,12):G*=D((P**J)*L0,P**(J-E)*I)
		F.append(B.log2(G/H))
	return F
def _dp_ell(B_st,G0,R2,pad,gb=1024):
	dp=[1]+[0]*gb
	for G in A(G0,12):
		wG=P**(G-B_st);sh=[];k=0
		while True:
			u=D(Fr(0),Fr(k,2)-pad);fr=(u*u*wG)/R2
			if fr>1:break
			sh.append(R(fr*gb));k+=1
		nd=[0]*(gb+1)
		for s in sh:
			if s==0:
				for i in A(gb+1):nd[i]+=dp[i]
			else:
				for i in A(gb+1-s):nd[i+s]+=dp[i]
		dp=nd
	return E(dp)
def exact_nodes_bound(UB,eta_max,lem):
	C=1+UB[K]+Fr(12,1<<38);R2=UB['sL']**2*(C+C/(1<<38)+Fr(11,4096));pd=eta_max+Fr(1,1<<31)
	return E(_dp_ell(B,B+1,R2,pd,2048)for B in A(12)if lem[B]<=0)
def f(UB,eta_max,lem):
	C=1+UB[K]+Fr(12,1<<38);R2=UB['sL']**2*(C+C/(1<<38)+Fr(11,4096));pd=eta_max+Fr(1,1<<31)
	return E(_dp_ell(B,G+1,R2,pd,1024)for B in A(12)if lem[B]<=0 for G in A(B+1,12))
W=99
X=R(2.**27.30)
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

import math as m,random as rn
from fractions import Fraction as Fr
from pathlib import Path
M64=(1<<64)-1;NTT3_55_PRIMES=(116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1);NTT3_56_PRIMES=(87*(1<<56)+1,58*(1<<56)+1,27*(1<<56)+1)
E6_LO=(173221,733621,890041,1193404,1935612,2780144);E6_HI=tuple(x+1 for x in E6_LO)
def verify_g6_sylvester_eigs(Y):
	def nc(z):
		A=[[Fr(Y[i][j])-(Fr(z)if i==j else 0)for j in range(6)]for i in range(6)];n=0
		for i in range(6):
			p=A[i][i]
			if p==0:return -1
			if p<0:n+=1
			for r in range(i+1,6):
				f=A[r][i]/p
				for c in range(i,6):A[r][c]-=f*A[i][c]
		return n
	return all(0<=nc(E6_LO[i])<=i and nc(E6_HI[i])>=i+1 for i in range(6)),list(E6_LO),list(E6_HI)
def boot_gate_knapsack(rows,vals,LB,x_ea,nA,nB,kA,tau1,b_mid=None,tau2=None):
	W=len(rows);g2=b_mid is not None and tau2 is not None;bm=b_mid if g2 else nB;L1=m.floor(tau1);L2=m.floor(tau2)if g2 else 0
	assert W and rows[0][0]==LB and LB<=x_ea<=(bm if g2 else nA)<=nA<nB and all(rows[i][1]==rows[i+1][0]for i in range(W-1))and rows[-1][1]>=nB and len(vals)==W and all(v>=0 for v in vals)
	rt=[float(v).as_integer_ratio()for v in vals];eb=max(d.bit_length()-1 for _,d in rt);R=[n<<(eb-d.bit_length()+1)for n,d in rt];bw={}
	for i,(lo,hi)in enumerate(rows):
		if lo<nA:
			w1=0 if lo<x_ea else m.floor(lo);w2=m.floor(lo)if g2 and lo>=bm else 0
			if(w1,w2)not in bw or R[i]>bw[(w1,w2)][0]:bw[(w1,w2)]=(R[i],i)
	it=sorted((w1,w2,r,i)for(w1,w2),(r,i)in bw.items());ly=[{(0,0):0}]
	for _ in range(kA):
		pr=ly[-1];nd=dict(pr)
		for(u1,u2),v in pr.items():
			for w1,w2,r,_ in it:
				n1,n2=u1+w1,u2+w2
				if n1<=L1 and n2<=L2 and v+r>nd.get((n1,n2),-1):nd[(n1,n2)]=v+r
		b2={}
		for(u1,u2),v in nd.items():b2.setdefault(u2,[]).append((u1,v))
		np={}
		for u2,ls in b2.items():
			ls.sort();mx=-1
			for u1,v in ls:
				if v>mx:mx=v;np[(u1,u2)]=v
		ly.append(np)
	tp=ly[kA];bs=-1;st=(0,0);bB=None
	for s,v in tp.items():
		if v>bs:bs=v;st=s;bB=None
	for i,(lo,hi)in enumerate(rows):
		if hi>nA and lo<nB:
			w1=m.floor(max(lo,nA));w2=m.floor(max(lo,bm))if g2 and max(lo,nA)>=bm else 0
			for(u1,u2),v in tp.items():
				if u1+w1<=L1 and u2+w2<=L2 and v+R[i]>bs:bs=v+R[i];st=(u1,u2);bB=i
	c1,c2=st;cv=bs-(R[bB]if bB is not None else 0);cA=[]
	for k in range(kA,0,-1):
		pr=ly[k-1]
		if pr.get((c1,c2))==cv:continue
		for w1,w2,r,i in it:
			p1,p2=c1-w1,c2-w2
			if p1>=0 and p2>=0 and pr.get((p1,p2))==cv-r:cA.append(i);c1,c2=p1,p2;cv-=r;break
	assert sum(R[i]for i in cA)+(R[bB]if bB is not None else 0)==bs;return Fr(bs,1<<eb),dict(A=cA,B=bB)
def _ps(pt):
	sg={};cu=None;rp=0;bf=[]
	for rw in Path(pt).read_text(encoding='ascii').splitlines():
		s=rw.strip()
		if s.startswith('//@seg '):cu=s.split()[1];sg.setdefault(cu,[]);continue
		if s.startswith('//@end'):cu=None;continue
		if cu is None:continue
		s=s.split('//',1)[0].strip()
		if not s:continue
		if s.startswith('.rept '):rp=int(s.split()[1]);bf=[];continue
		if s=='.endr':sg[cu].extend(bf*rp);rp=0;continue
		(bf if rp else sg[cu]).append(s)
	return sg
def _em(ins,rg,mm):
	lb={ln[:-1]:i for i,ln in enumerate(ins)if ln.endswith(':')};cd=[None if ln.endswith(':')else[t for t in ln.replace('[',' ').replace(']',' ').replace(',',' ').split()if t]for ln in ins];R=[0]*32
	for k,v in rg.items():R[k]=v&M64
	g=lambda t:0 if t=='xzr'else R[int(t[1:])]
	def p(t,v):
		if t!='xzr':R[int(t[1:])]=v&M64
	Cf=False;pc=st=0;nn=len(cd)
	while pc<nn:
		a=cd[pc];pc+=1
		if a is None:continue
		st+=1;op=a[0]
		if op=='ldr':ad=g(a[2]);p(a[1],mm[ad]);p(a[2],ad+int(a[3][1:]))
		elif op=='ldp':
			if len(a)==5 and'],'in ins[pc-1]:ad=g(a[3]);p(a[1],mm[ad]);p(a[2],mm[ad+8]);p(a[3],ad+int(a[4][1:]))
			else:ad=g(a[3])+(int(a[4][1:])if len(a)==5 else 0);p(a[1],mm[ad]);p(a[2],mm[ad+8])
		elif op=='stp':ad=g(a[3]);mm[ad]=g(a[1]);mm[ad+8]=g(a[2]);p(a[3],ad+int(a[4][1:]))
		elif op=='str':ad=g(a[2]);mm[ad]=g(a[1]);p(a[2],ad+int(a[3][1:]))
		elif op=='add':p(a[1],g(a[2])+g(a[3]))
		elif op=='sub':p(a[1],g(a[2])-g(a[3]))
		elif op in('adds','adcs'):u=g(a[2])+g(a[3])+(1 if op=='adcs'and Cf else 0);p(a[1],u);Cf=u>=(1<<64)
		elif op=='adc':p(a[1],g(a[2])+g(a[3])+(1 if Cf else 0))
		elif op=='subs':x,y=g(a[2]),g(a[3]);p(a[1],x-y);Cf=x>=y
		elif op=='cmp':x=g(a[1]);y=int(a[2][1:])if a[2].startswith('#')else g(a[2]);Cf=x>=y
		elif op=='csel':assert a[4]=='hs';p(a[1],g(a[2])if Cf else g(a[3]))
		elif op=='mul':p(a[1],g(a[2])*g(a[3]))
		elif op=='umulh':p(a[1],(g(a[2])*g(a[3]))>>64)
		elif op=='msub':p(a[1],g(a[4])-g(a[2])*g(a[3]))
		elif op=='b.lo':
			if not Cf:pc=lb[a[1]]
		else:raise ValueError(op)
	return R,mm,st
def _pr(p):
	ph=p-1;fc=[2];t=ph;d=3
	while t%2==0:t//=2
	while d*d<=t:
		if t%d==0:
			fc.append(d)
			while t%d==0:t//=d
		d+=2
	if t>1:fc.append(t)
	return next(g for g in range(2,100)if all(pow(g,ph//q,p)!=1 for q in fc))
def verify_ntt55_harvey4p(kp,seed=20261203):
	import model_bn254_v6 as M
	sg=_ps(kp);p1,p2,p3=NTT3_55_PRIMES;p6a,p6b,p6c=NTT3_56_PRIMES;sh=lambda w,p:(w<<64)//p
	pok=all(M._isp(p)and(p-1)%(1<<55)==0 and 4*p<(1<<64)for p in NTT3_55_PRIMES)and p1*p2*p3>(1<<183)
	p6ok=all(M._isp(p)and(p-1)%(1<<56)==0 and 2*p<(1<<64)for p in NTT3_56_PRIMES)and 4*p6b<(1<<64)and 4*p6c<(1<<64)and p6a*p6b*p6c>(1<<184)
	cr4,cr1,cpw,cc3,cc6=[sum(1 for l in sg[k]if not l.endswith(':'))for k in('r4_harvey4p_x8','r4_harvey1p_x8','ntt_pwise_mont_u','ntt3_crt_garner_u','ntt3_crt_garner_u56')]
	bfr=9.*cr4/64.;bfr56=(2.*bfr+9.*cr1/64.)/3.;lin=3.*cpw/4.+cc3+6.;lin56=3.*cpw/4.+cc6+6.;rg=rn.Random(seed)
	def _chk(prs,is56):
		be=pe=ce=0;q1,q2,q3=prs
		for ix,p in enumerate(prs):
			g=_pr(p);J=pow(g,(p-1)//4,p);w1=pow(g,(p-1)//16,p);w2=w1*w1%p;w3=w2*w1%p;is1=is56 and ix==0;lim=p if is1 else 4*p
			for md in(0,1,2):
				vs=[[lim-1]*8 for _ in range(4)]if md==0 else([[0,lim-1,p-1,p//2,1,lim-2,p-2,lim//2]if is56 else[0,4*p-1,2*p,2*p-1,p,3*p-1,1,4*p-2]for _ in range(4)])if md==1 else[[rg.randrange(lim)for _ in range(8)]for _ in range(4)]
				mm={0x1000*(k+1)+8*i:vs[k][i]for k in range(4)for i in range(8)}
				_,mm,st=_em(sg['r4_harvey1p_x8'if is1 else'r4_harvey4p_x8'],{0:0x1000,1:0x2000,2:0x3000,3:0x4000,24:0x1040,9:w1,10:sh(w1,p),11:w2,12:sh(w2,p),13:w3,14:sh(w3,p),19:p,20:2*p,22:J,23:sh(J,p)},mm);assert st==(cr1 if is1 else cr4)
				for i in range(8):
					a,b,c,d=[vs[k][i]for k in range(4)];o=[mm[0x1000*(k+1)+8*i]for k in range(4)]
					u0=(a+c*w2)%p;u1=(a-c*w2)%p;v0=(b*w1+d*w3)%p;v1=(b*w1-d*w3)*J%p
					if any(x>=lim for x in o)or[x%p for x in o]!=[(u0+v0)%p,(u1+v1)%p,(u0-v0)%p,(u1-v1)%p]:be+=1
			n0=(-pow(p,-1,1<<64))&M64;Ri=pow(1<<64,-1,p)
			aa=([lim-1,0,p-1,1]if is56 else[4*p-1,0,2*p,3*p-1])+[rg.randrange(lim)for _ in range(4)]
			bb=([lim-1,p-1,lim-2,1]if is56 else[4*p-1,p,4*p-2,1])+[rg.randrange(lim)for _ in range(4)]
			mm={0x1000+8*i:aa[i]for i in range(8)};mm.update({0x2000+8*i:bb[i]for i in range(8)})
			_,mm,_=_em(sg['ntt_pwise_mont_u'],{0:0x1000,1:0x2000,2:0x3000,19:p,20:2*p,21:n0,24:0x1040},mm)
			for i in range(8):
				if mm[0x3000+8*i]>=p or mm[0x3000+8*i]!=(aa[i]*bb[i]*Ri)%p:pe+=1
		i12,i13,i23=pow(q1,-1,q2),pow(q1,-1,q3),pow(q2,-1,q3);q12=q1*q2
		for N in(16,32):
			sc=[(pow(1<<64,1,p)*pow(N,-1,p))%p for p in prs];Ris=[pow(1<<64,-1,p)for p in prs]
			for tr in range(4):
				L=N//2;A=[M64]*L if tr==0 else[0]*L if tr==1 else[rg.getrandbits(64)for _ in range(L)];B=[M64]*L if tr<2 else[rg.getrandbits(64)for _ in range(L)];mm={}
				for ix,p in enumerate(prs):
					cv=[sum(A[j]*B[i-j]for j in range(max(0,i-L+1),min(i+1,L)))%p for i in range(N)]
					for i in range(N):mm[0x1000*(ix+1)+8*i]=(cv[i]*N*Ris[ix]%p)+(0 if is56 and ix==0 else rg.randrange(3)*p)
				mm.update({0x5000:sc[0],0x5008:sh(sc[0],q1),0x5010:sc[1],0x5018:sh(sc[1],q2),0x5020:sc[2],0x5028:sh(sc[2],q3),0x5030:q12&M64,0x5038:q12>>64})
				Ro,mm,_=_em(sg['ntt3_crt_garner_u56'if is56 else'ntt3_crt_garner_u'],{0:0x1000,1:0x2000,2:0x3000,3:0x4000,12:0,13:0,14:0x5000,17:0x1000+8*N,19:q1,20:q2,21:q3,22:i12,23:sh(i12,q2),25:i13,26:sh(i13,q3),27:i23,28:sh(i23,q3)},mm)
				if sum(mm[0x4000+8*i]<<(64*i)for i in range(N))+(Ro[12]<<(64*N))+(Ro[13]<<(64*(N+1)))!=sum(A[i]<<(64*i)for i in range(L))*sum(B[i]<<(64*i)for i in range(L)):ce+=1
		return be,pe,ce
	be,pe,ce=_chk(NTT3_55_PRIMES,False);b6e,p6e,c6e=_chk(NTT3_56_PRIMES,True)
	return dict(ok=pok and p6ok and be==0 and pe==0 and ce==0 and b6e==0 and p6e==0 and c6e==0 and bfr<=39.7 and bfr56<=44.2 and lin<=150. and lin56<=150.,primes_ok=pok,primes56_ok=p6ok,prod_log2=round(m.log2(p1*p2*p3),4),prod56_log2=round(m.log2(p6a*p6b*p6c),4),r4_harvey4p_x8_insns=cr4,r4_harvey1p_x8_insns=cr1,bf_rate=round(bfr,5),bf_cap=39.7,bf56_rate=round(bfr56,5),bf56_cap=44.2,pwise_u_insns=cpw,crt3_u_insns=cc3,crt3_u56_insns=cc6,lin_rate=round(lin,2),lin56_rate=round(lin56,2),lin_cap=150.,bf_errs=be,pw_errs=pe,conv_errs=ce,bf56_errs=b6e,pw56_errs=p6e,conv56_errs=c6e)

if __name__=='__main__':import json;S=main();print(json.dumps(S,default=str));sys.exit(0 if S['ok']else 1)