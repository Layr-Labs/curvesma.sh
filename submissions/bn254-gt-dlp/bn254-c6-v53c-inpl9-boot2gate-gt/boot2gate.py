"""2-gate boot ECM survivor evaluator (moved verbatim from descent_bn254_v6.py; used by its boot DP).
T = 1/1024 is the descent log-norm grid step; V = functools (lru_cache), as in descent_bn254_v6.py."""
import functools as V
from math import floor,ceil,log,factorial
T=1./1024.
_B2G_NZ_CACHE={}
def _build_boot_2gate_eval(lb,x_ea,b_mid,n_a,k_a,n_b,tau1,tau2,alpha_g,rho_tab):
	key=(lb,x_ea,b_mid,n_a,k_a,n_b,tau1,tau2);nz=_B2G_NZ_CACHE.get(key)
	if nz is None:
		def _s(a0,b0):
			o=[];x0=float(a0)
			while x0<b0-1e-9:nx=min(float(b0),floor(x0*2.)*.5+.5);o.append((int(floor(x0*2.)),int(ceil(nx*2.)),log(nx/x0)));x0=nx
			return o
		s0,s1,s2,sb=_s(lb,x_ea),_s(x_ea,b_mid),_s(b_mid,n_a),_s(n_a,n_b)
		m0,m1,m2=k_a*int(ceil(x_ea*2.))+1,int(tau1*2)+1,int(tau2*2)+1
		def _d(bs,km,lm,uh):
			dp=[[0.]*lm for _ in range(km+1)];dp[0][0]=1.
			for k in range(1,km+1):
				pr,cu=dp[k-1],dp[k]
				for lo2,hi2,w0 in bs:
					st=hi2 if uh else lo2
					for i0 in range(lm-st):
						if pr[i0]:cu[i0+st]+=w0*pr[i0]
			return dp
		k2m=min(k_a,int(tau2//b_mid));d0,d1,d2=_d(s0,k_a,m0,0),_d(s1,k_a,m1,1),_d(s2,k2m,m2,1)
		fcs=[float(factorial(k)) for k in range(k_a+1)]
		z1=[[(i0,d1[k][i0]/fcs[k]) for i0 in range(m1) if d1[k][i0]>0.] for k in range(k_a+1)]
		z20=[[(i0,d2[k][i0]/fcs[k]) for i0 in range(m2) if d2[k][i0]>0.] for k in range(k2m+1)]
		z21=[]
		for k2 in range(k2m+1):
			ar=[0.]*m2;fk=fcs[k2]
			for _,h2,w0 in sb:
				for i0 in range(m2-h2):
					if d2[k2][i0]:ar[i0+h2]+=(d2[k2][i0]/fk)*w0
			z21.append([(i0,ar[i0]) for i0 in range(m2) if ar[i0]>0.])
		d12=[[0.]*m1 for _ in range(k_a+1)]
		for k2 in range(k2m+1):
			for k1 in range(k_a-k2+1):
				ar=d12[k1+k2];c0=k1+k2
				for z2,cc in ((z20[k2],c0),(z21[k2],c0+1)):
					for i2,v2 in z2:
						lm=m1-i2
						for i1,v1 in z1[k1]:
							if i1<lm:ar[max(0,i1+i2-cc)]+=v1*v2
		p0=[[0.]*m0 for _ in range(k_a+1)]
		for k0 in range(k_a+1):
			fk=fcs[k0]
			for i0 in range(m0):p0[k0][i0]=(p0[k0-1][i0] if k0 else 0.)+d0[k0][i0]/fk
		tt=[0.]*(m0+m1)
		for k12 in range(k_a+1):
			q0=[(i0,p0[k_a-k12][i0]) for i0 in range(m0) if p0[k_a-k12][i0]>0.]
			q12=[(i0,d12[k12][i0]) for i0 in range(m1) if d12[k12][i0]>0.]
			for i0,v0 in q0:
				for i12,v12 in q12:tt[i0+i12]+=v0*v12
		nz=[(i0,tt[i0]) for i0 in range(m0+m1) if tt[i0]>0.];_B2G_NZ_CACHE[key]=nz
	ib=1./(lb*T);nr=len(rho_tab)
	@V.lru_cache(None)
	def _ev(mv):
		bm=mv+alpha_g;ac=0.
		for i0,cf in nz:
			rm=bm-.5*i0
			if rm<=lb:ac+=cf
			else:
				ix=ceil(rm*ib)
				if ix<nr:ac+=cf*rho_tab[ix]
		return ac
	return _ev
