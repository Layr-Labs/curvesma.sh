import base64,itertools,json,lzma,math
from math import log2
from pathlib import Path
import model_bn254_v6 as M,descent_bn254_v6 as DESC,boot_dp as L
LS=(24,)
_P24=[None];_LOAD=[None]
def _pchunks():
	if _P24[0] is None:
		C=1<<max(LS);F=bytearray(b'\x01')*(C+1);F[:2]=b'\x00\x00'
		for a in range(2,int(C**.5)+1):
			if F[a]:F[a*a::a]=b'\x00'*((C-a*a)//a+1)
		J=list(itertools.compress(range(C+1),F));K=[]
		for h in range(0,len(J),256):
			pr=1
			for q in J[h:h+256]:pr*=q
			K.append((pr,J[h:h+256]))
		_P24[0]=K
	return _P24[0]
def tower_ok(u):
	p=36*u**4+36*u**3+24*u**2+6*u+1;pmul=M._pmul_h
	if p<5 or any(p%a==0 for a in range(2,int(p**.5)+1)):return False
	def pw(a,e):
		res=[1,0,0,0,0,0]
		for bit in bin(e)[2:]:
			res=pmul(res,res,p)
			if bit=='1':res=pmul(res,a,p)
		return res
	F=[0,1,0,0,0,0]
	for _ in range(3):
		F=pw(F,p);K=[(F[b]-(1 if b==1 else 0))%p for b in range(6)];A,D=[c%p for c in M.H_COEFFS],K
		while any(D):
			while D and D[-1]==0:D=D[:-1]
			if not D:break
			while len(A)>=len(D)and any(A):
				fac=A[-1]*pow(D[-1],-1,p)%p;sh=len(A)-len(D)
				A=[(A[h]-fac*D[h-sh])%p if h>=sh else A[h]for h in range(len(A))]
				while A and A[-1]==0:A=A[:-1]
			A,D=D,A
		if len(A)>1:return False
	return pw([-((u+1)*g+(2 if f==0 else 0))%p for f,g in enumerate(M.W_COEFFS)],(p**6-1)//2)==[p-1,0,0,0,0,0]
def record(j,u,sizes=None,ret_bad=False):
	c=L.ctx(u);B=L.lattice_e(c,j+1);seen=set();F=[]
	for v in L.cands(B):
		if max(abs(a)for a in v).bit_length()>=48:continue
		N=L.ng(c,v)
		if N==0 or N in seen:continue
		seen.add(N)
		ok,_,_=L.is_deg1_ok_and_s16(v,N)
		if ok:F.append(N)
	if sizes is not None:sizes+=[log2(x)for x in F]
	T=1
	for N in F:T*=N
	facs=[]
	for pr,ch in _pchunks():
		g=math.gcd(T,pr)
		if g>1:facs+=[q for q in ch if g%q==0]
	lpf=[];la=[];s16_sum=0.
	for N in F:
		rem=N;mx=1;bh=False
		for q in facs:
			if rem%q==0:
				mx=q;eq=0
				while rem%q==0:
					rem//=q;eq+=1
					if q<65536:s16_sum+=log2(q)
				if q>65536 and eq>=2:bh=True
		lpf.append(mx if rem==1 and not bh else None)
		if ret_bad:la.append((mx,bh)if rem==1 else None)
	Z=[];Ba=[]
	for a in LS:
		bs=[M.rho((log2(k)+DESC.ALPHA_F_BOOT)/a)for k in F]
		O=sum(1 for x in lpf if x is not None and x<(1<<a));P_=sum(bs);C_=(P_*P_-sum(x*x for x in bs))/2.
		Z.append([O,O*(O-1)//2,round(100*log2(P_))if P_>0 else-10**9,round(100*log2(C_))if C_>0 else-10**9])
		if ret_bad:Ba.append((sum(1 for x in la if x and x[0]<(1<<a)),sum(1 for x in la if x and x[0]<(1<<a)and x[1])))
	res=Z+[[len(F),round(10*s16_sum)]]
	return(res,Ba)if ret_bad else res
def _reconstruct(T):
	n=T['n'];m=len(LS);D=[[[0,0,0,0]for _ in range(m)]+[[0,0]]for _ in range(n)]
	for c in range(m):
		for idx,val in T['M%d'%c]:D[idx][c][0]=val
		for idx,val in T['C%d'%c]:D[idx][c][1]=val
	for i in range(n):
		e2=T['e2'][i];D[i][m-1][2]=e2
		for c in range(m-1):D[i][c][2]=e2+T['d%d'%c][i]
		for c in range(m):D[i][c][3]=T['g%d'%c][i]+2*D[i][c][2]
		D[i][m]=[T['K'][i],T['s'][i]]
	return dict(p=T['p'],r=T['r'],n=n,rec=D)
def _unpack(raw):
	hdr_b,_,blob=lzma.decompress(base64.b85decode(raw)).partition(b'\n')
	E=json.loads(hdr_b);pos=0
	for D in E.values():
		nf=D.pop('_n');p2=D.pop('_p2',0)
		for key,mn,nb in D.pop('_c'):
			if p2 and nb==2:
				hi=blob[pos:pos+nf];lo=blob[pos+nf:pos+2*nf];D[key]=[((hi[i]<<8)|lo[i])+mn for i in range(nf)];pos+=2*nf
			else:
				D[key]=[int.from_bytes(blob[pos+b:pos+b+nb],'little')+mn for b in range(0,nf*nb,nb)];pos+=nf*nb
		if 'sr' in D:D['s']=[sr+133*K for sr,K in zip(D.pop('sr'),D['K'])]
	return E
def load():
	if _LOAD[0] is None:
		A={}
		for fn in sorted(Path(__file__).resolve().parent.glob('boot_mini*.b85')):
			for k,v in _unpack(fn.read_bytes()).items():
				if k in A:
					for kk,vv in v.items():
						if isinstance(vv,list):A[k][kk]+=vv
				else:A[k]=v
		_LOAD[0]={k:_reconstruct(v)for k,v in A.items()}
	return _LOAD[0]
def replay(u,js):
	F=load()[str(u)];B=[];mism=[];sa=sb=0
	for b in js:
		r,ba=record(b,u,sizes=B,ret_bad=True)
		if r!=F['rec'][b]:mism.append(b)
		sa+=ba[0][0];sb+=ba[0][1]
	return dict(u=u,replayed=list(js),mismatches=mism,unfiltered_smooth_all=sa,unfiltered_smooth_bad_hi=sb,kept_norm_bits_min_mean_max=[round(min(B),2),round(sum(B)/len(B),2),round(max(B),2)],ok=not mism)
def _pois_ci(k):
	if k>300:return k-1.96*math.sqrt(k),k+1.96*math.sqrt(k)
	def cdf(n,m):
		t=s=math.exp(-m)
		for i in range(1,n+1):t*=m/i;s+=t
		return s
	def bisect(fn,lo,hi):
		for _ in range(80):
			mid=(lo+hi)/2.
			if fn(mid):hi=mid
			else:lo=mid
		return(lo+hi)/2.
	return(0. if k==0 else bisect(lambda m:1.-cdf(k-1,m)>=.025,0.,3.*k+50.),bisect(lambda m:cdf(k,m)<=.025,0.,3.*k+50.))
def _ci95(k,num,den,nl):
	B=sum(den);D=sum(num)/B;lo,hi=_pois_ci(k)
	se=math.sqrt(sum((a-D*b)**2 for a,b in zip(num,den))/(nl-1)/nl)/(B/nl)
	return[round(min(lo/B,D-1.96*se),4),round(max(hi/B,D+1.96*se),4)]
def stats():
	out={};e_unif=sum(log2(q)/(q-1)for q in M._primes_upto(1<<16))
	for u_str,item in sorted(load().items(),key=lambda t:int(t[0])):
		B=item['rec'];H=len(B);by_L={}
		for ci,g in enumerate(LS):
			L_=[h[ci][0]for h in B];N_=[i[ci][1]for i in B];O_=[1 if j[ci][0]>0 else 0 for j in B]
			S_=[2.**(k[ci][2]/1e2)for k in B];T_=[2.**(l[ci][3]/1e2)if l[ci][3]>-10**8 else 0. for l in B]
			bonf=[m-n for m,n in zip(S_,T_)];sS,sT,sB=sum(S_),sum(T_),sum(bonf)
			by_L[str(g)]=dict(kept_smooth=sum(L_),model_sum=round(sS,2),first_moment_ratio=round(sum(L_)/sS,4),first_moment_ci95=_ci95(sum(L_),L_,S_,H),lattices_hit=sum(O_),bonferroni_indep=round(sB,2),lattice_ratio=round(sum(O_)/sB,4),lattice_ci95=_ci95(sum(O_),O_,bonf,H),pairs=sum(N_),pairs_model=round(sT,2),kappa_hat=round(sum(N_)/sT,4)if sT>0 else None,kappa_ci95=_ci95(sum(N_),N_,T_,H)if sT>0 else None)
		kept=sum(a[1][0]for a in B);mean_s16=sum(a[1][1]for a in B)/10./kept
		out[u_str]=dict(lattices=H,classes_of_e=(item['r']-1)//2,exhaustive=H==(item['r']-1)//2,tower_ok=tower_ok(int(u_str)),p=item['p'],kept=kept,mean_s16=round(mean_s16,4),alpha_emp=round(e_unif-mean_s16,4),by_L=by_L)
	return out
