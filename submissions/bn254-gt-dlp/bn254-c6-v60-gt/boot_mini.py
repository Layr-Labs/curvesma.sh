import base64 as _b85,itertools as _it,json,lzma,math as _M
from math import log2
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC,boot_dp as L
LS_PAIRS=((20,82),(22,84));LS=(20,22);_P22=[None];_CACHE=[None]
def _blocks22():
	if _P22[0]is None:
		C=1<<max(LS);F=bytearray(b'\x01')*(C+1);F[:2]=b'\x00\x00'
		for a in range(2,int(C**.5)+1):
			if F[a]:F[a*a::a]=b'\x00'*((C-a*a)//a+1)
		J=list(_it.compress(range(C+1),F));K=[]
		for h in range(0,len(J),256):
			bl=J[h:h+256];pr=1
			for a in bl:pr*=a
			K.append((pr,bl))
		_P22[0]=K
	return _P22[0]
def p_1lp(m,Lb,L1):
	al=DESC.ALPHA_BOOT;res=M.rho((m+al)/Lb);hi=min(L1,m)
	if hi>Lb:
		dx=(hi-Lb)/64.
		for k in range(64):x=Lb+(k+.5)*dx;res+=M.rho((m+al-x)/Lb)*dx/x
	return min(1.,res)
def tower_ok(u):
	C=36*u**4+36*u**3+24*u**2+6*u+1;H=M._pmul_h
	if C<5 or any(C%a==0 for a in range(2,int(C**.5)+1)):return False
	def pw(a,e):
		res=[1,0,0,0,0,0]
		for b in bin(e)[2:]:
			res=H(res,res,C)
			if b=='1':res=H(res,a,C)
		return res
	F=[0,1,0,0,0,0]
	for _ in range(3):
		F=pw(F,C);K=[(F[b]-(1 if b==1 else 0))%C for b in range(6)];A,D=[c%C for c in M.H_COEFFS],K
		while any(D):
			while D and D[-1]==0:D=D[:-1]
			if not D:break
			while len(A)>=len(D)and any(A):
				N=A[-1]*pow(D[-1],-1,C)%C;J=len(A)-len(D);A=[(A[h]-N*D[h-J])%C if h>=J else A[h]for h in range(len(A))]
				while A and A[-1]==0:A=A[:-1]
			A,D=D,A
		if len(A)>1:return False
	return pw([-((u+1)*g+(2 if f==0 else 0))%C for(f,g)in enumerate(M.W_COEFFS)],(C**6-1)//2)==[C-1,0,0,0,0,0]
def record(j,u,sizes=None):
	c=L.ctx(u);_,_,kept=L.admissible_cands(c,L.lattice_e(c,j+1));F=[x[3]for x in kept]
	if sizes is not None:sizes+=[log2(x)for x in F]
	T=1
	for B in F:T*=B
	U=[]
	for(pr,bl)in _blocks22():
		V=_M.gcd(T,pr)
		if V>1:U+=[q for q in bl if V%q==0]
	X=0.;hits=[0,0]
	for B in F:
		rem=[B,B]
		for q in U:
			if B%q==0:
				while rem[1]%q==0:
					rem[1]//=q
					if q<1<<16:X+=log2(q)
					if q<=1<<20:rem[0]//=q
		for(idx,(_,L1))in enumerate(LS_PAIRS):
			rm=rem[idx]
			if rm==1 or rm<1<<L1 and M._isp(rm):hits[idx]+=1
	Z=[]
	for(idx,(Lb,L1))in enumerate(LS_PAIRS):
		b=[p_1lp(log2(k),Lb,L1)for k in F];O=hits[idx];P=sum(b);cc=(P*P-sum(x*x for x in b))/2.
		p20=round(round(100*log2(P))/5)if P>0 else-10**9;q20=round(round(100*log2(cc))/5)if cc>0 else-10**9
		Z.append([O,O*(O-1)//2,p20,q20])
	return Z+[[len(F),round(round(10*X)/10)]]
def _decode_tbl(T):
	G=T['n'];F=len(LS_PAIRS);D=[[[0,0,0,0]for _ in range(F)]+[[0,0]]for _ in range(G)]
	for C in range(F):
		for(a,h)in T['M%d'%C]:D[a][C][0]=h;D[a][C][1]=h*(h-1)//2
	for a in range(G):I=T['e1'][a];D[a][1][2]=I;D[a][0][2]=I+T['d0'][a];D[a][0][3]=T['g0'][a]+2*D[a][0][2];D[a][1][3]=T['g1'][a]+2*D[a][1][2];K=T['K'][a];D[a][2]=[K,T['sd'][a]+8*K]
	return{'p':T['p'],'r':T['r'],'n':G,'rec':D}
def _unpack(raw):
	H,_,I=lzma.decompress(_b85.b85decode(raw)).partition(b'\n');E=json.loads(H);C=0
	for D in E.values():
		F=D.pop('_n')
		for(J,K,A)in D.pop('_c'):
			if A==1:D[J]=[I[C+i]+K for i in range(F)];C+=F
			elif A<0:s=-A;lo=I[C:C+F];hi=I[C+F:C+2*F];C+=2*F;D[J]=[((z>>1)if not(z&1)else-(z>>1)-1)+K for z in(lo[i]|(hi[i]<<s)for i in range(F))]
			else:
				arr=[0]*F
				for b in range(A):
					sh=8*b;sl=I[C:C+F];C+=F
					for i in range(F):arr[i]|=sl[i]<<sh
				D[J]=[v+K for v in arr]
	for D in E.values():
		for(mi,ln)in enumerate(D.pop('_m')):
			p=0;ar=[]
			for _ in range(ln):
				d=I[C];C+=1
				if d==255:d=int.from_bytes(I[C:C+2],'little');C+=2
				p+=d;ar.append([p,I[C]]);C+=1
			D['M%d'%mi]=ar
	return E
def load():
	if _CACHE[0]is None:
		A={}
		for G in sorted(Path(__file__).resolve().parent.glob('boot_mini*.b85')):
			for(B,C)in _unpack(G.read_bytes()).items():
				if B in A:
					for(H,E)in C.items():
						if isinstance(E,list):A[B][H]+=E
				else:A[B]=C
		_CACHE[0]={b:_decode_tbl(c)for(b,c)in A.items()}
	return _CACHE[0]
def replay(u,js):
	F=load()[str(u)];B=[];D=[b for b in js if record(b,u,sizes=B)!=F['rec'][b]]
	return{'u':u,'replayed':list(js),'mismatches':D,'kept_norm_bits_min_mean_max':[round(min(B),2),round(sum(B)/len(B),2),round(max(B),2)],'ok':not D}
def _pois_ci(k):
	if k>300:return k-1.96*_M.sqrt(k),k+1.96*_M.sqrt(k)
	def cdf(n,m):
		a=c=_M.exp(-m)
		for d in range(1,n+1):a*=m/d;c+=a
		return c
	def bis(f,lo,hi):
		for _ in range(80):
			m=(lo+hi)/2.
			if f(m):hi=m
			else:lo=m
		return(lo+hi)/2.
	D=0. if k==0 else bis(lambda m:1.-cdf(k-1,m)>=.025,0.,3.*k+50.);return D,bis(lambda m:cdf(k,m)<=.025,0.,3.*k+50.)
def _ratio_ci(k,num,den,nl):
	B=sum(den);D=sum(num)/B;F,G=_pois_ci(k);E=_M.sqrt(sum((a-D*b)**2 for(a,b)in zip(num,den))/(nl-1)/nl)/(B/nl)
	return[round(min(F/B,D-1.96*E),4),round(max(G/B,D+1.96*E),4)]
def stats():
	X={};f=sum(log2(a)/(a-1)for a in M._primes_upto(1<<16))
	for(Y,I)in sorted(load().items(),key=lambda t:int(t[0])):
		B=I['rec'];H=len(B);Z={}
		for(F,(Lb,L1))in enumerate(LS_PAIRS):
			Ln=[h[F][0]for h in B];Nn=[i[F][1]for i in B];On=[1 if j[F][0]>0 else 0 for j in B]
			Sn=[2.**(k[F][2]/20.)for k in B];Tn=[2.**(l[F][3]/20.)if l[F][3]>-10**8 else 0. for l in B]
			an=[m-n for(m,n)in zip(Sn,Tn)];b_s,P_s,c_s=sum(Sn),sum(Tn),sum(an)
			Z['%d_%d'%(Lb,L1)]={'kept_smooth':sum(Ln),'model_sum':round(b_s,2),'first_moment_ratio':round(sum(Ln)/b_s,4),'first_moment_ci95':_ratio_ci(sum(Ln),Ln,Sn,H),'lattices_hit':sum(On),'bonferroni_indep':round(c_s,2),'lattice_ratio':round(sum(On)/c_s,4),'lattice_ci95':_ratio_ci(sum(On),On,an,H),'pairs':sum(Nn),'pairs_model':round(P_s,2),'kappa_hat':round(sum(Nn)/P_s,4)if P_s>0 else None,'kappa_ci95':_ratio_ci(sum(Nn),Nn,Tn,H)if P_s>0 else None}
		d=sum(a[2][0]for a in B);e=sum(a[2][1]for a in B)/d
		X[Y]={'lattices':H,'classes_of_e':(I['r']-1)//2,'exhaustive':H==(I['r']-1)//2,'tower_ok':tower_ok(int(Y)),'p':I['p'],'kept':d,'mean_s16':round(e,4),'alpha_emp':round(f-e,4),'by_L':Z}
	return X
