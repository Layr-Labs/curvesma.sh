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
_T56_C={};_BC_C={}
FP_DESC_LEAF=8.25
FP_DESC_NODES=(32,28,30,32,34,36,38,40,42,44,46,48)
FP_DESC_GK_UB=(1.,1.35,1.65,2.00,2.30,2.45,2.55,2.45,2.15,1.85,1.55,1.35)
FP_DESC_ENV=1.05
_VS12=[H.pi**(k/2.)/H.gamma(k/2.+1.)for k in A(13)]
_FP_H2_C={};_FP_AK_C={}
def fp_desc_h2_ir(R,P1,J,ns,sh):
	ky=(R,P1,J,ns,sh)
	if ky in _FP_H2_C:return _FP_H2_C[ky]
	ak_k=(P1,J,FP_DESC_GK_UB)
	if ak_k not in _FP_AK_C:
		ns_=64;db=(J-P1)/ns_;lg=H.log;V=_VS12;fc=FP_DESC_NODES;gk=FP_DESC_GK_UB
		ls=[lg((P1+(i+1)*db)/(P1+i*db))for i in A(ns_)];bhs=[P1+(i+1)*db for i in A(ns_)]
		_FP_AK_C[ak_k]=(E(ls)+.002,[fc[k-1]*(V[12-k]/V[12])*gk[k]*(E(2.**(k*bh/12.)*lv for bh,lv in zip(bhs,ls))+.002*(2.**(k*J/12.)))for k in A(1,12)])
	l_sum,aks=_FP_AK_C[ak_k];ir=1./R;rp=ir;ov=0.
	for ak in aks:ov+=ak*rp;rp*=ir
	res=ns*(sh*l_sum+FP_DESC_ENV*ov);_FP_H2_C[ky]=res;return res
def theta_5_6(rmax=117):
	if rmax in _T56_C:return _T56_C[rmax]
	m=rmax*rmax;t1=[0]*(m+1);k=0
	while k*k<=m:t1[k*k]+=1 if k==0 else 2;k+=1
	import struct as _st
	def cv(a,b):n=D(a);ip=int.from_bytes(_st.pack(f'<{n}Q',*a),'little');iq=int.from_bytes(_st.pack(f'<{n}Q',*b),'little');cb=((ip*iq)&((1<<(64*n))-1)).to_bytes(8*n,'little');return list(_st.unpack(f'<{n}Q',cb))
	t2=cv(t1,t1);t4=cv(t2,t2);t5=cv(t4,t1);t6=cv(t4,t2);p5=[0]*(m+1);p6=[0]*(m+1);s5=s6=0
	for i in A(m+1):s5+=t5[i];s6+=t6[i];p5[i]=s5;p6[i]=s6
	_T56_C[rmax]=(t5,t6,p5,p6);return _T56_C[rmax]
def banded_cell_ir(R,J,ns,sh,sc,zr,UR,cl,cb,ca):
	ky=(R,J,ns,sh,sc,zr,UR,cl,cb,ca)
	if ky in _BC_C:return _BC_C[ky]
	_,_,p5,p6=theta_5_6(I(117,R));R2=R*R;Eb=p6[R2];bs=None;lg=H.log
	for K in(16,24,32,48,64):
		S=[(m*R2)//K for m in A(K+1)];Az=[(p6[S[1]]-1)//2+1]+[(p6[S[j+1]]-p6[S[j]])//2 for j in A(1,K)];ak=E(Az[j]*p6[S[K-j]]for j in A(K))/UR;rc=E(Az);br=p5[S[1]]+E(p5[S[m+1]]+p5[S[m]]for m in A(1,K));ar=(br+1)//2+K
		for P1 in A(22,38):
			x1=2.**P1;m1=8.*Eb+8.*(K+1)*x1
			if m1>(2.**62)/16.:continue
			pi=1.26*x1/lg(x1);c1=ns*pi*(cl*Eb+54.*br+4.*K*x1)/UR;c2=ns*pi*(27.*ar+cb*rc)/UR;h1=ak*ns*(lg(P1/8.)+.02)*ca;h2=fp_desc_h2_ir(R,float(P1),float(J),ns,sh);ci=ak*(sc+zr);tt=c1+c2+h1+h2+ci
			if bs is None or tt<bs[0]:bs=(tt,K,P1,ak,c1,c2,h1,h2,ci,H.log2(m1),H.log2(Eb))
	_BC_C[ky]=bs;return bs
def verify_desc_fp_emu(kpath,Mm,DC,mode='default',boots=None,sqs=None):
	t0=time.time();import re,stor_bound as _SB,v20_lat_b2 as _V20,boot_dp as _BD;M64=(1<<64)-1;S63=1<<63;full=(mode=='full')
	txt=_SB.ko(kpath).read();ls=txt.splitlines()
	def ld(seg):
		ins=[];on=False;rep=None
		for ln in ls:
			st=ln.split('//',1)[0].strip()
			if ln.strip().startswith('//@seg '):on=ln.strip().split()[1]==seg;continue
			if ln.strip().startswith('//@end'):on=False;continue
			if not on or not st or st.startswith('.global'):continue
			if st.startswith('.rept '):rep=(int(st.split()[1]),[]);continue
			if st=='.endr':ins.extend(rep[1]*rep[0]);rep=None;continue
			(rep[1]if rep is not None else ins).append(st)
		lb={};cd=[]
		for st in ins:
			if st.endswith(':'):lb[st[:-1]]=D(cd)
			else:cd.append(st)
		return cd,lb
	splt=re.compile(r',(?![^\[]*\])').split
	def emu(cd,lb,r0,mem,bmem=None,mx=50000):
		X=[0]*32;N=Z=C_=V=0;pc=0;ic=0;n=D(cd)
		for k,v in r0.items():X[k]=v&M64
		g=lambda t:31 if t in('xzr','wzr')else int(t[1:])
		gv=lambda t:0 if t in('xzr','wzr')else(X[int(t[1:])]&0xffffffff if t[0]=='w'else X[int(t[1:])])
		sv=lambda t,v:None if t in('xzr','wzr')else X.__setitem__(int(t[1:]),v&(0xffffffff if t[0]=='w'else M64))
		imm=lambda t:int(t.lstrip('#'),0)
		ps=[(k.split(None,1)+[''])[:2]for k in cd]
		ps=[(op,[a.strip()for a in splt(ar)]if ar else[])for op,ar in ps]
		while pc<n:
			ic+=1
			if ic>mx:raise RuntimeError('desc_fp emu timeout')
			op,a=ps[pc];pc+=1
			if op=='ret':break
			elif op=='mov':sv(a[0],imm(a[1])if a[1].startswith('#')else gv(a[1]))
			elif op=='ld64b':
				r=g(a[0]);b=X[g(a[1].strip('[]'))];assert b%64==0
				for j in A(8):X[r+j]=mem.get(b+8*j,0)
			elif op=='ldadd':b=X[g(a[2].strip('[]'))];ov=mem.get(b,0);mem[b]=(ov+gv(a[0]))&M64;sv(a[1],ov)
			elif op=='staddb':b=X[g(a[1].strip('[]'))];bmem[b]=(bmem.get(b,0)+gv(a[0]))&255
			elif op=='str':b=X[g(a[1].strip('[]'))];mem[b]=gv(a[0])
			elif op=='ldr':
				sp=[x.strip()for x in a[1].strip('[]').split(',')];b=X[g(sp[0])]
				if D(sp)==3:b=(b+(gv(sp[1])<<imm(sp[2].split()[1])))&M64
				sv(a[0],mem.get(b,0))
			elif op in('add','adds','sub','subs'):
				u=gv(a[1]);v=imm(a[2])if a[2].startswith('#')else gv(a[2])
				if op.startswith('add'):sm=u+v;r=sm&M64;co=1 if sm>M64 else 0;ov=((~(u^v)&(u^r))>>63)&1
				else:sm=u-v;r=sm&M64;co=1 if u>=v else 0;ov=(((u^v)&(u^r))>>63)&1
				if op.endswith('s'):Z=int(r==0);N=r>>63;C_=co;V=ov
				sv(a[0],r)
			elif op=='cmp':
				u=gv(a[0]);v=imm(a[1])if a[1].startswith('#')else gv(a[1]);r=(u-v)&M64;Z=int(r==0);N=r>>63;C_=int(u>=v);V=(((u^v)&(u^r))>>63)&1
			elif op=='cneg':
				v=gv(a[1]);c=N==1 if a[2]=='mi'else False;sv(a[0],(-v)&M64 if c else v)
			elif op=='csel':
				c=C_==0 if a[3]=='lo'else False;sv(a[0],gv(a[1])if c else gv(a[2]))
			elif op=='lsl':sv(a[0],(gv(a[1])<<(imm(a[2])if a[2].startswith('#')else gv(a[2])&63))&M64)
			elif op=='lsr':sv(a[0],gv(a[1])>>(imm(a[2])if a[2].startswith('#')else gv(a[2])&63))
			elif op=='asr':
				u=gv(a[1]);su=u-(1<<64)if u>=S63 else u;sv(a[0],(su>>imm(a[2]))&M64)
			elif op=='orr':
				v=gv(a[2])<<(imm(a[3].split()[1])if D(a)==4 else 0);sv(a[0],gv(a[1])|v)
			elif op=='clz':u=gv(a[1]);sv(a[0],64 if u==0 else 64-u.bit_length())
			elif op=='mul':sv(a[0],(gv(a[1])*gv(a[2]))&M64)
			elif op=='umulh':sv(a[0],(gv(a[1])*gv(a[2]))>>64)
			elif op=='madd':sv(a[0],(gv(a[3])+gv(a[1])*gv(a[2]))&M64)
			elif op=='tbnz':
				if(gv(a[0])>>imm(a[1]))&1:pc=lb[a[2]]
			elif op=='cbz':
				if gv(a[0])==0:pc=lb[a[1]]
			elif op=='b':pc=lb[a[0]]
			elif op.startswith('b.'):
				cc=a[0];k_=op[2:]
				tk=C_==0 if k_=='lo'else C_==1 if k_=='hs'else Z==1 if k_=='eq'else Z==0 if k_=='ne'else N!=V if k_=='lt'else N==V if k_=='ge'else(Z==0 and N==V)if k_=='gt'else(Z==1 or N!=V)
				if tk:pc=lb[cc]
			else:raise RuntimeError(f'unhandled desc_fp op {op}')
		return X,mem,ic
	# 1. Live ARM64 emulation of desc_fp_leaf4 + desc_fp_apply8 on R=85 & R=103 4D-owner/8D-payload strides!
	cL,lL=ld('desc_fp_leaf4');cA,lA=ld('desc_fp_apply8');cLn,lLn=ld('desc_fp_line');cN,lN=ld('desc_fp_node')
	errs=0;rng=random.Random(20261207);atab_b=1<<40;buf_b=1<<44;sc_b=1<<48
	for R_t,n_h in((85,32),(103,40)):
		S=2*R_t+1;di=3;dp=1+S+2*S*S;mem={};bmem={};exp_sc={};logp=17
		for o in A(n_h+4):mem[atab_b+8*o*di]=buf_b+65536*o
		_,mem,icL=emu(cL,lL,{1:8,2:atab_b,5:100,6:n_h,26:8*di,27:dp},mem)
		errs+=int(icL>5.5*n_h+8)
		dbuf=1<<46
		for o in A(n_h):
			p0=buf_b+65536*o;errs+=int(mem[atab_b+8*o*di]!=p0+8);v_=mem[p0];errs+=int(v_!=100+o*dp)
			if o<32:mem[dbuf+8*o]=v_;exp_sc[sc_b+v_]=(exp_sc.get(sc_b+v_,0)+logp)&255
		_,mem,icA=emu(cA,lA,{15:dbuf,12:dbuf+256,24:sc_b,29:logp},mem,bmem)
		errs+=int(icA!=20*(32//8)+1)+int(bmem!=exp_sc)
	# 2. Construct DISJOINT real L_boot(z_e) AND special-q L_q bases (zero cache-fallback to B_boot!).
	dd=Mm.load_data();U={int(k):v for k,v in dd['descent']['cells'].items()}
	I6=[[1 if i==j else 0 for j in A(6)]for i in A(6)];sp34=((9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4))
	if boots is None:
		nb_src=4 if full else 1
		boots=[DC._SQ_BASIS_CACHE['boot0']]if nb_src==1 and'boot0'in DC._SQ_BASIS_CACHE else _BD.get_live_boot_lattices(nb_src)
	if sqs is None:
		Ar=Mm.build_exact_int_geom(dd['t4_geom'])[0];ws=Mm.load_witnesses()['special_q']
		nsq_e=2 if full else 1;raw_sq=[s for s in ws if s[0]=='g'][:nsq_e]+[s for s in ws if s[0]=='f'][:nsq_e];sqs=[]
		for ix_,sq in enumerate(raw_sq):
			ck_='sq162_g'if ix_==0 else('sq213_f'if ix_==nsq_e else None)
			if ck_ and ck_ in DC._SQ_BASIS_CACHE:sqs.append(DC._SQ_BASIS_CACHE[ck_]);continue
			_,Fv,AV,Av=sq[0],Mm.b62d(sq[1]),Mm.b62d(sq[2]),Mm.b62d(sq[3]);BV=pow(3,-1,Fv);AX=[pow(AV,i,Fv)for i in A(6)];Aw=[E(Mm.ZK_NUM[i][j]*AX[j]for j in A(6))*BV%Fv for i in A(6)];Uv=Aw+[-Av*x%Fv for x in Aw];Ax=pow(Uv[0],-1,Fv);AY=[[Fv if j==0 else 0 for j in A(12)]]+[[-Uv[i]*Ax%Fv-(Fv if-Uv[i]*Ax%Fv>Fv//2 else 0)if j==0 else 1 if j==i else 0 for j in A(12)]for i in A(1,12)];DC.bareiss_lll_12d(AY,Ar,1,1,False,11,40,(9,10));sqs.append(AY)
			if ck_:DC._SQ_BASIS_CACHE[ck_]=AY
	disj_ok=D(boots)>=(4 if full else 1)and D(sqs)>=(4 if full else 2)and all(bq!=bb for bq in sqs for bb in boots)
	evp=lambda cs,x,p:E(cc*pow(x,i,p)for i,cc in enumerate(cs))%p;sp_=H.sumprod
	def rand_split_p(nb):
		lo=1<<(nb-1);hi=(1<<nb)-1
		while True:
			pp=rng.randrange(lo,hi)|1
			if(pp&7)in(1,3)and Mm._isp(pp):
				gp=Mm._ppow_h([0,1,0,0,0,0],pp,pp);gp[1]=(gp[1]-1)%pp
				gc=Mm.H_COEFFS if not any(gp)else Mm._pgcd(gp,Mm.H_COEFFS,pp)
				if D(gc)>1:
					for xh in Mm._roots_mod(gc,pp):
						Qp=(-((Mm.U_BN254+1)%pp*evp(Mm.W_COEFFS,xh,pp)+2))%pp
						if Qp and pow(Qp,(pp-1)//2,pp)==1:
							ry=_V20._sqrt_mod(Qp,pp)
							if ry>0:return pp,xh,ry
	def rand_split_p_f(nb):
		lo=1<<(nb-1);hi=(1<<nb)-1
		while True:
			pp=rng.randrange(lo,hi)|1
			if(pp&7)in(1,3)and Mm._isp(pp):
				gp=Mm._ppow_h([0,1,0,0,0,0],pp,pp);gp[1]=(gp[1]-1)%pp
				gc=Mm.H_COEFFS if not any(gp)else Mm._pgcd(gp,Mm.H_COEFFS,pp)
				if D(gc)>1:
					for xh in Mm._roots_mod(gc,pp):
						w=evp(Mm.W_COEFFS,xh,pp);qpoly=[(-5-2*w)%pp,(-4-7*w)%pp,(30+6*w)%pp,(8+5*w)%pp,1]
						xp_q=Mm._ppowmod([0,1],pp,qpoly,pp)
						if D(xp_q)<2:xp_q+=[0]*(2-D(xp_q))
						xp_q[1]=(xp_q[1]-1)%pp;gq=Mm._pgcd(xp_q,qpoly,pp)
						if D(gq)>1:
							for tv in Mm._roots_mod(gq,pp):
								if tv and pow(tv,(pp-1)//2,pp)==1:
									rf=_V20._sqrt_mod(tv,pp)
									if rf>0:return pp,xh,rf
	def nf_exact(ab):
		zk,wc,mh=Mm.ZK_NUM,Mm.W_COEFFS,Mm._mh_int
		pa=[E(ab[a]*zk[a][k]for a in A(6))for k in A(6)];pb=[E(ab[6+a]*zk[a][k]for a in A(6))for k in A(6)]
		pa2=[x//3 for x in mh(pa,pa)];pb2=[x//3 for x in mh(pb,pb)]
		A_=[x//3 for x in mh(pa2,pa2)];B_=[x//3 for x in mh(pb2,pb2)];F_=[x//3 for x in mh(pa2,pb2)]
		K_=[x//3 for x in mh(A_,A_)];G_=[x//3 for x in mh(B_,B_)];H_=[x//3 for x in mh(A_,F_)];I_=[x//3 for x in mh(A_,B_)];J_=[x//3 for x in mh(F_,B_)]
		L_=[K_[i]+8*H_[i]+30*I_[i]-4*J_[i]-5*G_[i]for i in A(6)];N_=[5*H_[i]+6*I_[i]-7*J_[i]-2*G_[i]for i in A(6)];O_=mh(wc,N_)
		val=abs(Mm._norm_Kh_exact([L_[i]+O_[i]for i in A(6)]));assert val%729==0;return val//729
	def cong_lat(Bsrc,side,pp,xh,rt):
		i3=pow(3,-1,pp);xp=[pow(xh,i,pp)for i in A(6)];zv=[E(Mm.ZK_NUM[i][j]*xp[j]for j in A(6))*i3%pp for i in A(6)]
		# g-side: A*a^2 + b^2 == 0 (mod pp) with rt^2 == -A => rt*a - b == 0 (BOTH L_boot and L_q!).
		# f-side: F_rec(a, b) == 0 (mod pp) with F_rec(rt, 1) == 0 => a - rt*b == 0.
		c12=[(rt*sp_(zv,rw[:6])-sp_(zv,rw[6:]))%pp for rw in Bsrc]if side=='g'else[(sp_(zv,rw[:6])-rt*sp_(zv,rw[6:]))%pp for rw in Bsrc]
		k0=next(i for i in A(12)if c12[i]);iv=pow(c12[k0],-1,pp)
		return[[pp if j==k0 else 0 for j in A(12)]]+[[-c12[i]*iv%pp-(pp if(-c12[i]*iv%pp)>pp//2 else 0)if j==k0 else(1 if j==i else 0)for j in A(12)]for i in A(12)if i!=k0]
	AR=1<<38;A8=1<<32;lut_b=1<<50;lmem={lut_b+8*i:v for i,v in enumerate(_V20.AE)if v}
	# Exact-integer Q32/Q38 FP tree matching desc_fp_node + desc_fp_line BIT-FOR-BIT (zero floating point!),
	# explicitly counting BOTH entered nodes nds[k] AND rejected q_ > rm candidate iterations rej[k]!
	def exact_int_fp(Bl,R,collect=False):
		Bt,dl,Rm=DC.bareiss_lll_12d(Bl,I6,1,1,False,9,32,sp34[1:],True);R2=R*R
		G3=[min(M64,(dl[k+1]<<64)//(dl[k]*R2))for k in A(12)]
		G4=[((dl[k]*R2<<38)+dl[k+1]-1)//dl[k+1]for k in A(12)]
		CH=[0]*12
		for k in A(11,-1,-1):CH[k]=H.isqrt((dl[k]*R2+dl[k+1]-1)//dl[k+1])+1+E((CH[j]+1)//2 for j in A(k+1,12))
		eps=[E(CH[j]for j in A(k+1,12))+1 for k in A(12)]
		mu_t=[[((Rm[j][k]<<32)//dl[k+1])for j in A(k+1,12)]for k in A(12)]
		nds=[0]*12;rej=[0]*12;lvs=0;xv=[0]*12;pts=set()if collect else None
		r11=_V20.Al(((AR*G4[11])>>64)+1);_Al=_V20.Al
		def rec(k,rm,rad,az):
			nonlocal lvs;nds[k]+=1;ck=-sp_(mu_t[k],xv[k+1:])if k<11 else 0
			lo=(ck-eps[k]-rad+A8-1)>>32;hi=(ck+eps[k]+rad)>>32
			if az:lo=I(lo,1 if k==0 else 0)
			if k==0:
				if hi>=lo:
					lvs+=hi-lo+1
					if collect:
						for v0 in A(lo,hi+1):
							xv[0]=v0;cc=tuple(E(xv[j]*Bt[j][m_]for j in A(12))for m_ in A(12))
							if E(x_*x_ for x_ in cc)<=R2:pts.add(cc)
				return
			g3k=G3[k];ek=eps[k];g4m=G4[k-1]
			for v in A(lo,hi+1):
				d_=abs((v<<32)-ck);gd=(d_-ek)>>13 if d_>ek else 0;q_=(gd*gd*g3k)>>64
				if q_<=rm:nrm=rm-q_;nrad=_Al(((nrm*g4m)>>64)+1);xv[k]=v;rec(k-1,nrm,nrad,az and v==0)
				else:rej[k]+=1
		rec(11,AR,r11,True)
		return Bt,dl,Rm,G3,G4,eps,nds,rej,lvs,pts
	# 2b. Live ARM64 emulation of desc_fp_node (33 calls, tracking BOTH accepted & rejected q_>rm ic) & desc_fp_line (3 calls) + exact zero-miss sphere containment + EXACT algebraic N_g/N_f divisibility check!
	c_ctx=_BD.ctx();nd_g_err=nd_f_err=nd_g_chk=nd_f_chk=0;neg_ctrl_ok=True
	p_z,xh_z,ry_z=rand_split_p(27);Bz=cong_lat(boots[0],'g',p_z,xh_z,ry_z);R_chk=12 if full else 8
	Btz,dlz,_,G3z,G4z,epsz,_,_,_,pts_q32=exact_int_fp(Bz,R_chk,collect=True)
	for cc in list(pts_q32)[:8]:
		ab=[E(cc[m_]*boots[0][m_][k_]for m_ in A(12))for k_ in A(12)]
		nd_g_chk+=1;nd_g_err+=int(_BD.ng(c_ctx,ab)%p_z!=0)
	# Direct algebraic divisibility on L_q (BOTH g-side N_g % P == 0 AND f-side N_f % P == 0) + negative control!
	for nb_d in((36,59,63)if full else(36,63)):
		pg_,xhg,ryg=rand_split_p(nb_d);Blg=cong_lat(sqs[0],'g',pg_,xhg,ryg)
		for row in Blg[:4]:
			ab=[E(row[m_]*sqs[0][m_][k_]for m_ in A(12))for k_ in A(12)]
			nd_g_chk+=1;nd_g_err+=int(_BD.ng(c_ctx,ab)%pg_!=0)
		# Negative control: wrong sign a - ry*b == 0 on L_q MUST fail N_g % P == 0!
		Bl_bad=cong_lat(sqs[0],'f',pg_,xhg,ryg)
		ab_bad=[E(Bl_bad[1][m_]*sqs[0][m_][k_]for m_ in A(12))for k_ in A(12)]
		neg_ctrl_ok&=(_BD.ng(c_ctx,ab_bad)%pg_!=0)
		pf_,xhf,rff=rand_split_p_f(nb_d);Blf=cong_lat(sqs[1],'f',pf_,xhf,rff)
		for row in Blf[:4]:
			ab=[E(row[m_]*sqs[1][m_][k_]for m_ in A(12))for k_ in A(12)]
			nd_f_chk+=1;nd_f_err+=int(nf_exact(ab)%pf_!=0)
	# Exact rational reference via exact Gram matrix of Btz (exact_levels.b): zero missed points!
	Gz=[[sp_(Btz[i],Btz[j])for j in A(12)]for i in A(12)]
	ref_pts=set(tuple(E(xv[j]*Btz[j][m_]for j in A(12))for m_ in A(12))for xv in b(Gz,R_chk*R_chk)if any(xv))
	can=lambda v:v if next((x for x in v if x!=0),0)>0 else tuple(-x for x in v)
	ref_can={can(v)for v in ref_pts};q32_can={can(v)for v in pts_q32};zero_miss_ok=ref_can.issubset(q32_can)and D(ref_can)>0
	mx_n_ic=0;mx_rej_ic=0;mx_l_ic=0
	for k in A(1,12):
		for v_ in(-1,0,1):
			c_k=rng.randrange(-(1<<33),1<<33);rm_=rng.randrange(1,AR)
			Xr,_,icN=emu(cN,lN,{19:v_&M64,21:c_k&M64,22:rm_,23:G3z[k],24:epsz[k],25:G4z[k-1],28:lut_b},lmem)
			mx_n_ic=I(mx_n_ic,icN);d_=abs((v_<<32)-c_k);gd=max(0,d_-epsz[k])>>13;q_=(gd*gd*G3z[k])>>64
			if q_>rm_:mx_rej_ic=I(mx_rej_ic,icN);errs+=int(Xr[0]!=M64)
			else:errs+=int(Xr[0]!=rm_-q_)+int(Xr[1]!=_V20.Al(((rm_-q_)*G4z[k-1]>>64)+1))
	S_e=25;M4h=(S_e**4-1)//2
	for c0,r0,a0,da in((0,1<<33,M4h+50,3),(1<<32,1<<33,M4h-50,-3),(0,1<<34,M4h,5)):
		Xr,_,icLn=emu(cLn,lLn,{9:c0&M64,7:r0,26:epsz[0],27:(1<<32)-1,10:a0,11:da&M64,12:M4h},{})
		mx_l_ic=I(mx_l_ic,icLn);lo=(c0-epsz[0]-r0+(1<<32)-1)>>32;hi=(c0+epsz[0]+r0)>>32
		errs+=int(Xr[0]!=(lo&M64))+int(Xr[1]!=(hi&M64))+int(Xr[2]!=max(0,hi-lo+1))
	# 3. H-FP-D1: Bin-by-bin AND exact 2^(k*b/12) cost-weighted Mertens audit across ALL 8 bins [36..63] on disjoint L_boot (g-side) AND L_q (g-side + f-side)!
	bins=(36,40,44,48,52,56,59,63);npb=8 if full else 5;h1_res={}
	for fam,bsrcs,R_ref in(('boot',boots,DC.BOOT_R),('sq',sqs,72)):
		tw_o=tw_v=tw_m=0.;mx_bo=0.;bin_ov=[]
		for bi,nb in enumerate(bins):
			blo=36. if bi==0 else .5*(bins[bi-1]+nb);bhi=63. if bi==D(bins)-1 else .5*(nb+bins[bi+1]);mw=H.log(bhi/blo)
			ovs=[];mds=[]
			for si in A(npb):
				sd_='g'if fam=='boot'or(si&1)==0 else'f'
				pp,xh,rt=rand_split_p(nb)if sd_=='g'else rand_split_p_f(nb)
				Bl=cong_lat(bsrcs[si%D(bsrcs)],sd_,pp,xh,rt)
				_,dl_,_=DC.bareiss_lll_12d(Bl,I6,1,1,False,9,32,sp34[1:],True);p12=pp**(1./12.)
				ovs.append(E(FP_DESC_NODES[k-1]*(_VS12[12-k]/_VS12[12])*H.sqrt(dl_[k])/(R_ref**k)for k in A(1,12)))
				mds.append(FP_DESC_ENV*E(FP_DESC_NODES[k-1]*(_VS12[12-k]/_VS12[12])*FP_DESC_GK_UB[k]*((p12/R_ref)**k)for k in A(1,12)))
			mo_=E(ovs)/D(ovs);vo_=E((x-mo_)**2 for x in ovs)/I(1,D(ovs)-1)/D(ovs);mm_=E(mds)/D(mds)
			mx_bo=I(mx_bo,mo_/mm_);bin_ov.append(round(mo_/mm_,4));tw_o+=mw*mo_;tw_v+=mw*mw*vo_;tw_m+=mw*mm_
		w_rat=tw_o/tw_m;w_4se=(tw_o+4.*H.sqrt(tw_v))/tw_m
		h1_res[fam]=dict(n_lattices=npb*D(bins),R_ref=R_ref,weighted_obs_over_mod=round(w_rat,4),weighted_4se_over_mod=round(w_4se,4),max_bin_ov_ratio=round(mx_bo,4),bin_ov_ratios=bin_ov,ok=w_4se<=1.0 and mx_bo<=1.0)
	h1_ok=h1_res['boot']['ok']and h1_res['sq']['ok']
	# 4. H-FP-D2: Exact-integer Q32/Q38 multi-lattice production-scale FP trees (ZERO floating point!) covering the FULL production radius range [44, 103] across BOTH L_boot (g) & L_q (g + f), charging FULL FP_DESC_NODES[k] for EVERY rejected q_ > rm candidate!
	import fd_bounds as _FD
	Rb_=DC.BOOT_R
	all_rads_covered=all(44<=r[7]<=103 for r in dd['descent']['plan59'])and all(44<=r<=103 for r in _FD.BOT_R_F+_FD.BOT_R_G)and 44<=Rb_<=103
	cfgs=(('boot','g',Rb_,63,2),('boot','g',Rb_,62,2),('boot','g',44,52,2),('sq','g',103,63,1),('sq','g',72,62,2),('sq','f',72,62,2),('sq','f',44,52,1),('sq','g',50,54,1))if full else(('boot','g',Rb_,62,1),('sq','g',103,63,1),('sq','g',44,52,1),('sq','f',72,62,1))
	rdl_all=[];rdl_rej_all=[];rub_b=[];rub_s=[];tot_lvs=0;tot_nds=0;tot_rej=0;n_trees=0;rads_tested=[]
	for fam,sd_,Rt,nb,ns_t in cfgs:
		bsrcs=boots if fam=='boot'else sqs;rads_tested.append(Rt)
		for si in A(ns_t):
			pp,xh,rt=rand_split_p(nb)if sd_=='g'else rand_split_p_f(nb)
			Bl=cong_lat(bsrcs[si%D(bsrcs)],sd_,pp,xh,rt)
			_,dl_, _,_,_,_,nds_,rej_,lvs_,_=exact_int_fp(Bl,Rt,False);n_trees+=1;tot_lvs+=lvs_;tot_nds+=E(nds_);tot_rej+=E(rej_)
			obs_ov=E(FP_DESC_NODES[k]*nds_[k]for k in A(12))/I(1,lvs_)
			obs_ov_rej=E(FP_DESC_NODES[k]*(nds_[k]+rej_[k])for k in A(12))/I(1,lvs_)
			dl_ov=E(FP_DESC_NODES[k-1]*(_VS12[12-k]/_VS12[12])*H.sqrt(dl_[k])/(Rt**k)for k in A(1,12))+FP_DESC_NODES[11]/I(1,lvs_)
			p12=pp**(1./12.);ub_ov=FP_DESC_ENV*E(FP_DESC_NODES[k-1]*(_VS12[12-k]/_VS12[12])*FP_DESC_GK_UB[k]*((p12/Rt)**k)for k in A(1,12))
			rdl_all.append(obs_ov/dl_ov);rdl_rej_all.append(obs_ov_rej/dl_ov);rtot=(obs_ov_rej+FP_DESC_LEAF)/(ub_ov+FP_DESC_LEAF)
			(rub_b if fam=='boot'else rub_s).append(rtot)
	h2_ok=all_rads_covered and I(rdl_all)<=FP_DESC_ENV and I(rdl_rej_all)<=FP_DESC_ENV and E(rub_b)/D(rub_b)<=1.0 and E(rub_s)/D(rub_s)<=1.0 and tot_lvs>=20000
	# 5. Explicit 4D-owner / 8D-payload RAM audit for R=84 & R=103 (0 PT tables)!
	ram_ok=all(((2*R+1)**4//2+1)<(1<<36)and H.log2(8*((2*R+1)**4//2+1))<34. and H.log2(32768*((2*R+1)**4//2+1))<46. and H.log2((2*R+1)**8)<62. and H.log2(((2*R+1)**4//2+1)*(2*R+1)**8)<92. for R in(Rb_,103))
	ok=errs==0 and disj_ok and zero_miss_ok and nd_g_err==0 and nd_f_err==0 and nd_g_chk>=16 and nd_f_chk>=8 and neg_ctrl_ok and mx_n_ic<=18 and mx_rej_ic<=12 and mx_l_ic<=24 and 5.5+.25+2.5<=DC.SIEVE_HIT and h1_ok and h2_ok and ram_ok
	return dict(ok=ok,mode=mode,errs=errs,n_boot_bases=D(boots),n_sq_bases=D(sqs),bases_disjoint=disj_ok,zero_miss_ok=zero_miss_ok,zero_miss_ref_pts=D(ref_can),norm_div_g_checked=nd_g_chk,norm_div_g_errs=nd_g_err,norm_div_f_checked=nd_f_chk,norm_div_f_errs=nd_f_err,wrong_sign_neg_ctrl_detected=neg_ctrl_ok,leaf4_ir=5.5,apply8_ir=2.5,flush_ir=.25,total_leaf_ir=8.25,sieve_hit_budget=DC.SIEVE_HIT,desc_fp_node_max_ic=mx_n_ic,desc_fp_node_rej_max_ic=mx_rej_ic,desc_fp_line_max_ic=mx_l_ic,all_prod_radii_in_44_103=all_rads_covered,h_fp_d1_ok=h1_ok,h_fp_d1_boot=h1_res['boot'],h_fp_d1_sq=h1_res['sq'],h_fp_d2_ok=h2_ok,int_fp_radii_tested=sorted(set(rads_tested)),int_fp_trees=n_trees,int_fp_total_leaves=tot_lvs,int_fp_total_nodes=tot_nds,int_fp_total_rej_q_gt_rm=tot_rej,int_fp_rej_frac=round(tot_rej/I(1,tot_nds),6),int_fp_obs_ov_over_dl_max=round(I(rdl_all),4),int_fp_obs_ov_with_rej_over_dl_max=round(I(rdl_rej_all),4),int_fp_tot_over_ub_boot_mean=round(E(rub_b)/D(rub_b),4),int_fp_tot_over_ub_sq_mean=round(E(rub_s)/D(rub_s),4),ram_4d8d_ok=ram_ok,ram_R103_total_log2=round(H.log2((207**4//2+1)*207**8),4),ram_R103_owner_log2=round(H.log2(207**8),4),elapsed_s=round(time.time()-t0,3))
def verify_cells_theta(dd,rmax=117):
	_,T,_,N=theta_5_6(rmax);sp=H.sumprod;O={r:(sp(T[:r*r+1],N[r*r::-1])-1)//2 for r in A(2,rmax+1)};H_={int(k):v for k,v in dd['cells'].items()};E_=sorted(r for r in H_ if 2<=r<=rmax);V_=all(H_[r]==O[r]for r in E_);I_=sorted({r[7]for r in dd['plan59']});X_=all(type(r)is int and r in H_ and 2<=r<=rmax for r in I_);Y_=dict(H_);Y_[E_[D(E_)//2]]+=1;Z_=not all(Y_[r]==O[r]for r in E_);b_=all(N[r*r]<=H.pi**3/6.*(r+H.sqrt(6.)/2.)**6 for r in A(2,rmax+1));return dict(ok=V_ and X_ and Z_ and b_ and D(E_)>=D(I_),na6_gauss_ub_ok=b_,keys_checked=D(E_),rmax=rmax,largest_key_checked=E_[-1],all_keys_exact=V_,plan_rows=D(dd['plan59']),plan_radii=D(I_),plan_radius_min=I_[0],plan_radius_max=I_[-1],plan_radii_all_checked_keys=X_,control_off_by_one_detected=Z_,unchecked_keys_above_rmax=[r for r in sorted(H_)if r>rmax],cells4=H_[4],cells4_theta=O[4])
def verify_band_d1(Mm,DC,kpath=None,mode='default'):
	t0=time.time();dd=Mm.load_data();U={int(k):v for k,v in dd['descent']['cells'].items()};_,t6,_,p6=theta_5_6(117);io=all(E((t6[s]//2)*p6[R*R-s]for s in A(1,R*R+1))+(p6[R*R]-1)//2==U[R]for R in(20,35,58,67,80,90,103));co=all(R*R-(0 if j==0 else(j*R*R)//K+1)<=((K-j)*R*R)//K for R in(20,35,58,72,90,103)for K in(16,24,32,48,64)for j in A(K));po=all(E([(p6[(R*R)//K]-1)//2+1]+[(p6[((j+1)*R*R)//K]-p6[(j*R*R)//K])//2 for j in A(1,K)])==(p6[R*R]+1)//2 for R in(20,58,72,103)for K in(16,24,32,48,64));b72=banded_cell_ir(72,54.4,2,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[72],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);b103=banded_cell_ir(103,59.,2,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[103],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);ro=b72[9]<62. and b72[10]<64. and b103[9]<62. and b103[10]<64.;r_=A(-3,4);bv6=[(a,b,c,d,e,f)for a in r_ for b in r_ for c in r_ if(s2:=a*a+b*b+c*c)<=9 for d in r_ for e in r_ for f in r_ if s2+d*d+e*e+f*f<=9];av6=[v for v in bv6 if v>=(0,0,0,0,0,0)and any(v)];ev=lambda cs,x,p:E(c*pow(x,i,p)for i,c in enumerate(cs))%p;ids=[]
	for p in Mm._primes_upto(700):
		if p<=256:continue
		hr=[x for x in A(p)if ev(Mm.H_COEFFS,x,p)==0]
		if not hr:continue
		xh=hr[0];Qp=(-((Mm.U_BN254+1)*ev(Mm.W_COEFFS,xh,p)+2))%p
		if pow(Qp,(p-1)//2,p)==1:
			ry=next(y for y in A(1,p)if y*y%p==Qp);i3=pow(3,-1,p);xp=[pow(xh,i,p)for i in A(6)];zv=[E(Mm.ZK_NUM[i][j]*xp[j]for j in A(6))*i3%p for i in A(6)]
			ids.append((p,ry,zv))
			if D(ids)>=10:break
	Ar=Mm.build_exact_int_geom(dd['t4_geom'])[0];ws=Mm.load_witnesses()['special_q'];sqs=[s for s in ws if s[0]=='g'][:1]+[s for s in ws if s[0]=='f'][:1];rts=[];sp=H.sumprod
	sq_bs=[DC._SQ_BASIS_CACHE['sq162_g'],DC._SQ_BASIS_CACHE['sq213_f']]if'sq162_g'in DC._SQ_BASIS_CACHE and'sq213_f'in DC._SQ_BASIS_CACHE else None
	if sq_bs is None:
		sq_bs=[]
		for ix_,sq in enumerate(sqs):
			_,Fv,AV,Av=sq[0],Mm.b62d(sq[1]),Mm.b62d(sq[2]),Mm.b62d(sq[3]);BV=pow(3,-1,Fv);AX=[pow(AV,i,Fv)for i in A(6)];Aw=[E(Mm.ZK_NUM[i][j]*AX[j]for j in A(6))*BV%Fv for i in A(6)];Uv=Aw+[-Av*x%Fv for x in Aw];Ax=pow(Uv[0],-1,Fv);AY=[[Fv if j==0 else 0 for j in A(12)]]+[[-Uv[i]*Ax%Fv-(Fv if-Uv[i]*Ax%Fv>Fv//2 else 0)if j==0 else 1 if j==i else 0 for j in A(12)]for i in A(1,12)];DC.bareiss_lll_12d(AY,Ar,1,1,False,11,40,(9,10));sq_bs.append(AY)
		DC._SQ_BASIS_CACHE['sq162_g']=sq_bs[0];DC._SQ_BASIS_CACHE['sq213_f']=sq_bs[1]
	sq_div_err=0;boot_div_err=0;import boot_dp as _BD;_ctx=_BD.ctx()
	for AY in sq_bs:
		for ix_p,(p,ry,zv)in enumerate(ids):
			# Exact g-norm congruence: A*a^2 + b^2 == 0 (mod p) with ry^2 == -A => ry*a - b == 0!
			c12=[(ry*sp(zv,rw[:6])-sp(zv,rw[6:]))%p for rw in AY];a0,a1,a2,a3,a4,a5,b0,b1,b2,b3,b4,b5=c12;ha=[0]*p;hb=[0]*p
			for v0,v1,v2,v3,v4,v5 in av6:ha[(a0*v0+a1*v1+a2*v2+a3*v3+a4*v4+a5*v5)%p]+=1
			for v0,v1,v2,v3,v4,v5 in bv6:hb[(b0*v0+b1*v1+b2*v2+b3*v3+b4*v4+b5*v5)%p]+=1
			rts.append(E(ha[r]*hb[(-r)%p]for r in A(p))/(D(av6)*D(bv6)/p))
			if ix_p<2:
				k0=next(i for i in A(12)if c12[i]);k1=(k0+1)%12;iv_=pow(c12[k0],-1,p);r1=[0]*12;r1[k0]=-c12[k1]*iv_%p;r1[k1]=1;ab_=[E(r1[m_]*AY[m_][k_]for m_ in A(12))for k_ in A(12)];sq_div_err+=int(_BD.ng(_ctx,ab_)%p!=0)
	mr=E(rts)/D(rts);mo=D(rts)==20 and abs(mr-1.)<.01 and min(rts)>.97 and max(rts)<1.03 and sq_div_err==0;brts=[]
	_b_list=[DC._SQ_BASIS_CACHE['boot0']]if'boot0'in DC._SQ_BASIS_CACHE else _BD.get_live_boot_lattices(1)
	if'boot0'not in DC._SQ_BASIS_CACHE:DC._SQ_BASIS_CACHE['boot0']=_b_list[0]
	for _Bb in _b_list:
		for ix_p,(p,ry,zv)in enumerate(ids):
			c12=[(ry*sp(zv,rw[:6])-sp(zv,rw[6:]))%p for rw in _Bb];a0,a1,a2,a3,a4,a5,b0,b1,b2,b3,b4,b5=c12;ha=[0]*p;hb=[0]*p
			for v0,v1,v2,v3,v4,v5 in av6:ha[(a0*v0+a1*v1+a2*v2+a3*v3+a4*v4+a5*v5)%p]+=1
			for v0,v1,v2,v3,v4,v5 in bv6:hb[(b0*v0+b1*v1+b2*v2+b3*v3+b4*v4+b5*v5)%p]+=1
			brts.append(E(ha[r]*hb[(-r)%p]for r in A(p))/(D(av6)*D(bv6)/p))
			if ix_p<2:
				k0=next(i for i in A(12)if c12[i]);k1=(k0+1)%12;iv_=pow(c12[k0],-1,p);r1=[0]*12;r1[k0]=-c12[k1]*iv_%p;r1[k1]=1;ab_=[E(r1[m_]*_Bb[m_][k_]for m_ in A(12))for k_ in A(12)];boot_div_err+=int(_BD.ng(_ctx,ab_)%p!=0)
	from pathlib import Path as _P
	kp=str(_P(__file__).resolve().parent/'kernels_v32.s')if kpath is None else kpath
	fp_e=verify_desc_fp_emu(kp,Mm,DC,mode=mode,boots=_b_list if mode=='default'else None,sqs=sq_bs if mode=='default'else None)
	bmr=E(brts)/D(brts);bmo=D(brts)==10 and abs(bmr-1.)<.01 and min(brts)>.97 and max(brts)<1.03 and boot_div_err==0;b85=banded_cell_ir(DC.BOOT_R,DC.BOOT_LB,1,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[DC.BOOT_R],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);ms=E(1./p for p in Mm._primes_upto(65536)if p>256);mto=ms<=H.log(16./8.)+.02;return dict(ok=io and co and po and ro and mo and bmo and mto and fp_e['ok']and b103[0]<32. and b85[9]<62.,theta_6d6d_exact=io,radial_cov_exact=co,prefix_slice_exact=po,band_d1_ram_ok=ro and b85[9]<62.,mertens_16_8=round(ms,5),mertens_ok=mto,sq_incidence_pairs=D(rts),sq_g_norm_div_errs=sq_div_err,incidence_mean_ratio=round(mr,5),incidence_min_ratio=round(min(rts),5),incidence_max_ratio=round(max(rts),5),incidence_ok=mo,boot_incidence_pairs=D(brts),boot_g_norm_div_errs=boot_div_err,boot_incidence_mean_ratio=round(bmr,5),boot_incidence_ok=bmo,desc_fp_emu=fp_e,bot_R72_ir=round(b72[0],4),dag_R103_ir=round(b103[0],4),boot_R_ir=round(b85[0],4),ram_boot_R_1p_log2=round(b85[9],4),dag_R103_cfg=[b103[1],b103[2],round(b103[3],6)],ram_R103_1p_log2=round(b103[9],4),elapsed_s=round(time.time()-t0,3))
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)