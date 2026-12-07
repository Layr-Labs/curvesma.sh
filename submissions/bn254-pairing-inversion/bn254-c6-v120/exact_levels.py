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
def verify_desc_fp_emu(kpath,Mm,DC,n_gk=15):
	t0=time.time();import re,stor_bound as _SB,v20_lat_b2 as _V20;M64=(1<<64)-1;S63=1<<63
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
	# 1. Emulate desc_fp_leaf4 + desc_fp_apply8 end-to-end on real R=85 & R=103 4D-owner/8D-payload strides!
	cL,lL=ld('desc_fp_leaf4');cA,lA=ld('desc_fp_apply8');cLn,lLn=ld('desc_fp_line');cN,lN=ld('desc_fp_node')
	errs=0;rng=random.Random(20261208);atab_b=1<<40;buf_b=1<<44;sc_b=1<<48
	for R_t,n_h in((85,32),(103,40)):
		S=2*R_t+1;di=3;dp=1+S+2*S*S;mem={};bmem={};exp_sc={};logp=17
		for o in A(n_h+4):mem[atab_b+8*o*di]=buf_b+65536*o
		_,mem,icL=emu(cL,lL,{1:8,2:atab_b,5:100,6:n_h,26:8*di,27:dp},mem)
		# Verify exact leaf4 rate (22 insns / 4 leaves = 5.50 Ir/leaf + 5 setup/ret!)
		errs+=int(icL>5.5*n_h+8)
		# Gather 8 hits from distinct owners into a contiguous 64B-aligned drain buffer and run desc_fp_apply8!
		dbuf=1<<46;k_d=0
		for o in A(n_h):
			p0=buf_b+65536*o;errs+=int(mem[atab_b+8*o*di]!=p0+8);v_=mem[p0];errs+=int(v_!=100+o*dp)
			if o<32:mem[dbuf+8*o]=v_;exp_sc[sc_b+v_]=(exp_sc.get(sc_b+v_,0)+logp)&255
		_,mem,icA=emu(cA,lA,{15:dbuf,12:dbuf+256,24:sc_b,29:logp},mem,bmem)
		errs+=int(icA!=20*(32//8)+1)+int(bmem!=exp_sc)
	# 2. Build REAL (L_boot(z_e), P) and (L_q, P) congruence lattices for genuine split BN254 primes P!
	I6=[[1 if i==j else 0 for j in A(6)]for i in A(6)];sp34=((9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4))
	evp=lambda cs,x,p:E(cc*pow(x,i,p)for i,cc in enumerate(cs))%p;sp_=H.sumprod
	def real_split_p(nb,st_off):
		pp=(1<<nb)+1+2*st_off
		while True:
			if(pp&7)in(1,3)and Mm._isp(pp):
				gp=Mm._ppow_h([0,1,0,0,0,0],pp,pp);gp[1]=(gp[1]-1)%pp
				gc=Mm.H_COEFFS if not any(gp)else Mm._pgcd(gp,Mm.H_COEFFS,pp)
				if D(gc)>1:
					for xh in Mm._roots_mod(gc,pp):
						Qp=(-((Mm.U_BN254+1)%pp*evp(Mm.W_COEFFS,xh,pp)+2))%pp
						if Qp and pow(Qp,(pp-1)//2,pp)==1:
							ry=_V20._sqrt_mod(Qp,pp)
							if ry>0:return pp,xh,ry
			pp+=2
	def cong_lat(Bsrc,pp,xh,ry):
		i3=pow(3,-1,pp);xp=[pow(xh,i,pp)for i in A(6)];zv=[E(Mm.ZK_NUM[i][j]*xp[j]for j in A(6))*i3%pp for i in A(6)]
		c12=[(ry*sp_(zv,rw[:6])-sp_(zv,rw[6:]))%pp for rw in Bsrc]
		iv=pow(c12[0],-1,pp)
		return[[pp if j==0 else 0 for j in A(12)]]+[[-c12[i]*iv%pp-(pp if(-c12[i]*iv%pp)>pp//2 else 0)if j==0 else(1 if j==i else 0)for j in A(12)]for i in A(1,12)]
	import boot_dp as _BD
	B_boot=DC._SQ_BASIS_CACHE['boot0']if'boot0'in DC._SQ_BASIS_CACHE else _BD.get_live_boot_lattices(1)[0]
	B_sq=DC._SQ_BASIS_CACHE.get('sq162_g',B_boot)
	lut_b=1<<50;lmem={lut_b+8*i:v for i,v in enumerate(_V20.AE)if v}
	p_t,xh_t,ry_t=real_split_p(30,0);Bt=cong_lat(B_boot,p_t,xh_t,ry_t)
	Bt,dlt,Rmt=DC.bareiss_lll_12d(Bt,I6,1,1,False,9,32,sp34[1:],True)
	R_e=16;R2=R_e*R_e;AR=1<<38;A8=1<<32
	G3=[min(M64,(dlt[k+1]<<64)//(dlt[k]*R2))for k in A(12)]
	G4=[((dlt[k]*R2<<38)+dlt[k+1]-1)//dlt[k+1]for k in A(12)]
	CH=[0]*12
	for k in A(11,-1,-1):CH[k]=H.isqrt((dlt[k]*R2+dlt[k+1]-1)//dlt[k+1])+1+E((CH[j]+1)//2 for j in A(k+1,12))
	eps=[E(CH[j]for j in A(k+1,12))+1 for k in A(12)]
	mu=[[((Rmt[j][k]<<32)//dlt[k+1])if j>k else 0 for k in A(12)]for j in A(12)]
	# Test 33 live node & 3 line calls through the ARM64 emulator!
	mx_n_ic=0;mx_l_ic=0
	for k in A(1,12):
		for v_ in(-1,0,1):
			c_k=rng.randrange(-(1<<33),1<<33);rm_=rng.randrange(1,AR)
			Xr,_,icN=emu(cN,lN,{19:v_&M64,21:c_k&M64,22:rm_,23:G3[k],24:eps[k],25:G4[k-1],28:lut_b},lmem)
			mx_n_ic=I(mx_n_ic,icN)
			d_=abs((v_<<32)-c_k);gd=max(0,d_-eps[k])>>13;q_=(gd*gd*G3[k])>>64
			if q_>rm_:errs+=int(Xr[0]!=M64)
			else:errs+=int(Xr[0]!=rm_-q_)+int(Xr[1]!=_V20.Al(((rm_-q_)*G4[k-1]>>64)+1))
	S_e=2*R_e+1;M4h=(S_e**4-1)//2
	for c0,r0,a0,da in((0,1<<33,M4h+50,3),(1<<32,1<<33,M4h-50,-3),(0,1<<34,M4h,5)):
		Xr,_,icLn=emu(cLn,lLn,{9:c0&M64,7:r0,26:eps[0],27:(1<<32)-1,10:a0,11:da&M64,12:M4h},{})
		mx_l_ic=I(mx_l_ic,icLn);lo=(c0-eps[0]-r0+(1<<32)-1)>>32;hi=(c0+eps[0]+r0)>>32
		errs+=int(Xr[0]!=(lo&M64))+int(Xr[1]!=(hi&M64))+int(Xr[2]!=max(0,hi-lo+1))
	# 3. Exact 12D FP tree enumeration on REAL Bareiss 3/4-reduced (L_boot(z_e), P) congruence lattice verifying obs_ir/model_ir <= 1.00!
	gs=[dlt[k+1]/dlt[k]for k in A(12)];muf=[[Rmt[j][k]/dlt[k+1]if j>k else 0. for k in A(12)]for j in A(12)]
	nds=[0]*12;lvs=0;xv=[0]*12
	def fp_rec(k,rem,az):
		nonlocal lvs;nds[k]+=1;c_=-E(muf[j][k]*xv[j]for j in A(k+1,12));rd=H.sqrt(I(0.,rem/gs[k]))
		lo=H.ceil(c_-rd-1e-12);hi=H.floor(c_+rd+1e-12)
		if az:lo=I(lo,1 if k==0 else 0)
		if k==0:
			if hi>=lo:lvs+=hi-lo+1
			return
		for v in A(lo,hi+1):
			nr=rem-gs[k]*(v-c_)**2
			if nr>=-1e-9:xv[k]=v;fp_rec(k-1,I(0.,nr),az and v==0)
	fp_rec(11,float(R2),True)
	obs_ov=E(FP_DESC_NODES[k]*nds[k]for k in A(12))/I(1,lvs)
	mod_ov=E(FP_DESC_NODES[k-1]*(_VS12[12-k]/_VS12[12])*H.sqrt(dlt[k])/(R_e**k)for k in A(1,12))+FP_DESC_NODES[11]/I(1,lvs)
	obs_rat=obs_ov/mod_ov
	# 4. Live g_k certification across n_gk REAL (L_boot(z_e), P) & (L_q, P) congruence lattices for genuine BN254 split primes P in [2^35..2^59]!
	gks=[[]for _ in A(12)];bs_=(35,41,47,53,59);n_real=0
	for ix in A(n_gk):
		nb=bs_[ix%D(bs_)];pp,xh,ry=real_split_p(nb,ix*37);Bsrc=B_boot if ix%2==0 else B_sq
		Bl=cong_lat(Bsrc,pp,xh,ry);n_real+=1
		_,dl_,_=DC.bareiss_lll_12d(Bl,I6,1,1,False,9,32,sp34[1:],True)
		for k in A(1,12):gks[k].append(H.sqrt(dl_[k])/(pp**(k/12.)))
	gk_m=[1.]+[E(gks[k])/n_gk for k in A(1,12)]
	gk_ub=[1.]+[gk_m[k]+4.*H.sqrt(E((x-gk_m[k])**2 for x in gks[k])/I(1,n_gk-1)/n_gk)for k in A(1,12)]
	gk_ok=all(gk_ub[k]<=FP_DESC_GK_UB[k]for k in A(1,12))
	# 5. Explicit 4D-owner / 8D-payload RAM audit for R=85 & R=103!
	ram_ok=all(((2*R+1)**4//2+1)<(1<<36)and H.log2(8*((2*R+1)**4//2+1))<34. and H.log2(32768*((2*R+1)**4//2+1))<46. and H.log2((2*R+1)**8)<62. and H.log2(((2*R+1)**4//2+1)*(2*R+1)**8)<92. for R in(85,103))
	ok=errs==0 and mx_n_ic<=18 and mx_l_ic<=24 and 5.5+.25+2.5<=DC.SIEVE_HIT and obs_rat<=1.01 and lvs>=50000 and gk_ok and ram_ok
	return dict(ok=ok,errs=errs,real_lq_lboot_congruence_lattices=n_real,leaf4_ir=5.5,apply8_ir=2.5,flush_ir=.25,total_leaf_ir=8.25,sieve_hit_budget=DC.SIEVE_HIT,desc_fp_node_max_ic=mx_n_ic,desc_fp_line_max_ic=mx_l_ic,fp_tree_leaves=lvs,fp_tree_obs_over_mod=round(obs_rat,4),n_gk_lattices=n_gk,gk_4se_ok=gk_ok,gk_max_ratio=round(I(gk_ub[k]/FP_DESC_GK_UB[k]for k in A(1,12)),4),ram_4d8d_ok=ram_ok,ram_R103_total_log2=round(H.log2((207**4//2+1)*207**8),4),ram_R103_owner_log2=round(H.log2(207**8),4),elapsed_s=round(time.time()-t0,3))
def verify_cells_theta(dd,rmax=117):
	_,T,_,N=theta_5_6(rmax);sp=H.sumprod;O={r:(sp(T[:r*r+1],N[r*r::-1])-1)//2 for r in A(2,rmax+1)};H_={int(k):v for k,v in dd['cells'].items()};E_=sorted(r for r in H_ if 2<=r<=rmax);V_=all(H_[r]==O[r]for r in E_);I_=sorted({r[7]for r in dd['plan59']});X_=all(type(r)is int and r in H_ and 2<=r<=rmax for r in I_);Y_=dict(H_);Y_[E_[D(E_)//2]]+=1;Z_=not all(Y_[r]==O[r]for r in E_);b_=all(N[r*r]<=H.pi**3/6.*(r+H.sqrt(6.)/2.)**6 for r in A(2,rmax+1));return dict(ok=V_ and X_ and Z_ and b_ and D(E_)>=D(I_),na6_gauss_ub_ok=b_,keys_checked=D(E_),rmax=rmax,largest_key_checked=E_[-1],all_keys_exact=V_,plan_rows=D(dd['plan59']),plan_radii=D(I_),plan_radius_min=I_[0],plan_radius_max=I_[-1],plan_radii_all_checked_keys=X_,control_off_by_one_detected=Z_,unchecked_keys_above_rmax=[r for r in sorted(H_)if r>rmax],cells4=H_[4],cells4_theta=O[4])
def verify_band_d1(Mm,DC,kpath=None,n_gk=30):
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
		for sq in sqs:
			_,Fv,AV,Av=sq[0],Mm.b62d(sq[1]),Mm.b62d(sq[2]),Mm.b62d(sq[3]);BV=pow(3,-1,Fv);AX=[pow(AV,i,Fv)for i in A(6)];Aw=[E(Mm.ZK_NUM[i][j]*AX[j]for j in A(6))*BV%Fv for i in A(6)];Uv=Aw+[-Av*x%Fv for x in Aw];Ax=pow(Uv[0],-1,Fv);AY=[[Fv if j==0 else 0 for j in A(12)]]+[[-Uv[i]*Ax%Fv-(Fv if-Uv[i]*Ax%Fv>Fv//2 else 0)if j==0 else 1 if j==i else 0 for j in A(12)]for i in A(1,12)];DC.bareiss_lll_12d(AY,Ar,1,1,False,11,40,(9,10));sq_bs.append(AY)
	for AY in sq_bs:
		for p,ry,zv in ids:
			c12=[(sp(zv,rw[:6])-ry*sp(zv,rw[6:]))%p for rw in AY];ca,cb=c12[:6],c12[6:];ha=[0]*p;hb=[0]*p
			for v in av6:ha[sp(ca,v)%p]+=1
			for v in bv6:hb[sp(cb,v)%p]+=1
			rts.append(E(ha[r]*hb[(-r)%p]for r in A(p))/(D(av6)*D(bv6)/p))
	mr=E(rts)/D(rts);mo=D(rts)==20 and abs(mr-1.)<.01 and min(rts)>.97 and max(rts)<1.03;import boot_dp as _BD;brts=[]
	_b_list=[DC._SQ_BASIS_CACHE['boot0']]if'boot0'in DC._SQ_BASIS_CACHE else _BD.get_live_boot_lattices(1)
	for _Bb in _b_list:
		for p,ry,zv in ids:
			c12=[(ry*sp(zv,rw[:6])-sp(zv,rw[6:]))%p for rw in _Bb];ca,cb=c12[:6],c12[6:];ha=[0]*p;hb=[0]*p
			for v in av6:ha[sp(ca,v)%p]+=1
			for v in bv6:hb[sp(cb,v)%p]+=1
			brts.append(E(ha[r]*hb[(-r)%p]for r in A(p))/(D(av6)*D(bv6)/p))
	from pathlib import Path as _P
	kp=str(_P(__file__).resolve().parent/'kernels_v32.s')if kpath is None else kpath
	fp_e=verify_desc_fp_emu(kp,Mm,DC,n_gk=n_gk)
	bmr=E(brts)/D(brts);bmo=D(brts)==10 and abs(bmr-1.)<.01 and min(brts)>.97 and max(brts)<1.03;b85=banded_cell_ir(DC.BOOT_R,59.,1,DC.SIEVE_HIT,DC.SCAN,DC.ZERO,U[DC.BOOT_R],Mm.C_LIST_B1,Mm.C_B1C_ROW,Mm.C_LAT_APPLY);ms=E(1./p for p in Mm._primes_upto(65536)if p>256);mto=ms<=H.log(16./8.)+.02;return dict(ok=io and co and po and ro and mo and bmo and mto and fp_e['ok']and b103[0]<32. and b85[9]<62.,theta_6d6d_exact=io,radial_cov_exact=co,prefix_slice_exact=po,band_d1_ram_ok=ro and b85[9]<62.,mertens_16_8=round(ms,5),mertens_ok=mto,sq_incidence_pairs=D(rts),incidence_mean_ratio=round(mr,5),incidence_min_ratio=round(min(rts),5),incidence_max_ratio=round(max(rts),5),incidence_ok=mo,boot_incidence_pairs=D(brts),boot_incidence_mean_ratio=round(bmr,5),boot_incidence_ok=bmo,desc_fp_emu=fp_e,bot_R72_ir=round(b72[0],4),dag_R103_ir=round(b103[0],4),boot_R85_ir=round(b85[0],4),ram_boot_R85_1p_log2=round(b85[9],4),dag_R103_cfg=[b103[1],b103[2],round(b103[3],6)],ram_R103_1p_log2=round(b103[9],4),elapsed_s=round(time.time()-t0,3))
if __name__=='__main__':B=main();print(json.dumps(B));sys.exit(0 if B['ok']else 1)