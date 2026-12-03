import math as m,random as rn
from fractions import Fraction as Fr
from pathlib import Path
M64=(1<<64)-1;NTT3_55_PRIMES=(116*(1<<55)+1,69*(1<<55)+1,57*(1<<55)+1)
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
	sg=_ps(kp);p1,p2,p3=NTT3_55_PRIMES;pok=all(M._isp(p)and(p-1)%(1<<55)==0 and 4*p<(1<<64)for p in NTT3_55_PRIMES)and p1*p2*p3>(1<<183)
	cr4,cpw,cc3=[sum(1 for l in sg[k]if not l.endswith(':'))for k in('r4_harvey4p_x8','ntt_pwise_mont_u','ntt3_crt_garner_u')]
	bfr=9.*cr4/64.;lin=3.*cpw/4.+cc3+6.;rg=rn.Random(seed);be=pe=ce=0;sh=lambda w,p:(w<<64)//p
	for p in NTT3_55_PRIMES:
		g=_pr(p);J=pow(g,(p-1)//4,p);w1=pow(g,(p-1)//16,p);w2=w1*w1%p;w3=w2*w1%p
		for md in(0,1,2):
			vs=[[4*p-1]*8 for _ in range(4)]if md==0 else[[0,4*p-1,2*p,2*p-1,p,3*p-1,1,4*p-2]for _ in range(4)]if md==1 else[[rg.randrange(4*p)for _ in range(8)]for _ in range(4)]
			mm={0x1000*(k+1)+8*i:vs[k][i]for k in range(4)for i in range(8)}
			_,mm,st=_em(sg['r4_harvey4p_x8'],{0:0x1000,1:0x2000,2:0x3000,3:0x4000,24:0x1040,9:w1,10:sh(w1,p),11:w2,12:sh(w2,p),13:w3,14:sh(w3,p),19:p,20:2*p,22:J,23:sh(J,p)},mm);assert st==cr4
			for i in range(8):
				a,b,c,d=[vs[k][i]for k in range(4)];o=[mm[0x1000*(k+1)+8*i]for k in range(4)]
				u0=(a+c*w2)%p;u1=(a-c*w2)%p;v0=(b*w1+d*w3)%p;v1=(b*w1-d*w3)*J%p
				if any(x>=4*p for x in o)or[x%p for x in o]!=[(u0+v0)%p,(u1+v1)%p,(u0-v0)%p,(u1-v1)%p]:be+=1
		n0=(-pow(p,-1,1<<64))&M64;Ri=pow(1<<64,-1,p);aa=[4*p-1,0,2*p,3*p-1]+[rg.randrange(4*p)for _ in range(4)];bb=[4*p-1,p,4*p-2,1]+[rg.randrange(4*p)for _ in range(4)]
		mm={0x1000+8*i:aa[i]for i in range(8)};mm.update({0x2000+8*i:bb[i]for i in range(8)})
		_,mm,_=_em(sg['ntt_pwise_mont_u'],{0:0x1000,1:0x2000,2:0x3000,19:p,20:2*p,21:n0,24:0x1040},mm)
		for i in range(8):
			if mm[0x3000+8*i]>=p or mm[0x3000+8*i]!=(aa[i]*bb[i]*Ri)%p:pe+=1
	i12,i13,i23=pow(p1,-1,p2),pow(p1,-1,p3),pow(p2,-1,p3);p12=p1*p2
	for N in(16,32):
		sc=[(pow(1<<64,1,p)*pow(N,-1,p))%p for p in NTT3_55_PRIMES];Ris=[pow(1<<64,-1,p)for p in NTT3_55_PRIMES]
		for tr in range(4):
			L=N//2;A=[M64]*L if tr==0 else[0]*L if tr==1 else[rg.getrandbits(64)for _ in range(L)];B=[M64]*L if tr<2 else[rg.getrandbits(64)for _ in range(L)];mm={}
			for ix,p in enumerate(NTT3_55_PRIMES):
				cv=[sum(A[j]*B[i-j]for j in range(max(0,i-L+1),min(i+1,L)))%p for i in range(N)]
				for i in range(N):mm[0x1000*(ix+1)+8*i]=(cv[i]*N*Ris[ix]%p)+rg.randrange(3)*p
			mm.update({0x5000:sc[0],0x5008:sh(sc[0],p1),0x5010:sc[1],0x5018:sh(sc[1],p2),0x5020:sc[2],0x5028:sh(sc[2],p3),0x5030:p12&M64,0x5038:p12>>64})
			Ro,mm,_=_em(sg['ntt3_crt_garner_u'],{0:0x1000,1:0x2000,2:0x3000,3:0x4000,12:0,13:0,14:0x5000,17:0x1000+8*N,19:p1,20:p2,21:p3,22:i12,23:sh(i12,p2),25:i13,26:sh(i13,p3),27:i23,28:sh(i23,p3)},mm)
			if sum(mm[0x4000+8*i]<<(64*i)for i in range(N))+(Ro[12]<<(64*N))+(Ro[13]<<(64*(N+1)))!=sum(A[i]<<(64*i)for i in range(L))*sum(B[i]<<(64*i)for i in range(L)):ce+=1
	return dict(ok=pok and be==0 and pe==0 and ce==0 and bfr<=39.7 and lin<=150.,primes_ok=pok,prod_log2=round(m.log2(p1*p2*p3),4),r4_harvey4p_x8_insns=cr4,bf_rate=round(bfr,5),bf_cap=39.7,pwise_u_insns=cpw,crt3_u_insns=cc3,lin_rate=round(lin,2),lin_cap=150.,bf_errs=be,pw_errs=pe,conv_errs=ce)
