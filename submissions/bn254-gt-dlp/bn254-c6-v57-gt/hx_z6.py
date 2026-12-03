import json,math,random,sys
from pathlib import Path
_B=Path(__file__).resolve().parent;_F=_B/'files' if(_B/'files').is_dir()else _B
for _D in(str(_F),str(_B)):
	if _D not in sys.path:sys.path.insert(0,_D)
import verify_bn254_v6 as V
R,L,S,E,P,D_=range,len,sum,enumerate,pow,dict
Q_MOD=1000033;CHI_Q=next(a for b in R(2,50)for a in[P(b,(Q_MOD-1)//6,Q_MOD)]if(a*a-a+1)%Q_MOD==0)
_z6=lambda v,c=CHI_Q,q=Q_MOD:(v[0]+v[1]*c)%q
_dp=lambda a,b,q:S(x*y for x,y in zip(a,b))%q
def rref_kernel(rows,nc,q):
	A=[r[:]for r in rows];m=L(A);pv=[];rk=0
	for c in R(nc):
		p=next((r for r in R(rk,m)if A[r][c]),None)
		if p is None:continue
		A[rk],A[p]=A[p],A[rk];iv=P(A[rk][c],q-2,q);pr=[x*iv%q for x in A[rk]];A[rk]=pr
		for r in R(m):
			if r!=rk and A[r][c]:
				f=A[r][c];w=A[r]
				for j in R(c,nc):
					if pr[j]:w[j]=(w[j]-f*pr[j])%q
		pv.append(c);rk+=1
		if rk==m:break
	ps=set(pv);K=[]
	for fc in(c for c in R(nc)if c not in ps):
		v=[0]*nc;v[fc]=1
		for i,pc in E(pv):
			if A[i][fc]:v[pc]=-A[i][fc]%q
		K.append(v)
	return rk,K
mat_rank=lambda rows,q:0 if not rows else rref_kernel(rows,L(rows[0]),q)[0]
def run_normal_precond_bw(Ar,Nc,sm,q,mb,nb,rng,raw_only=False):
	Rr=L(Ar);D=Nc+sm;assert all(L(r)==D for r in Ar)
	if raw_only:assert Rr==D;Ap=[r[:]for r in Ar]
	else:
		l1=[rng.randrange(1,q)for _ in R(Rr)];l2=[rng.randrange(1,q)for _ in R(D)]
		LA=[[l1[r]*Ar[r][c]%q for c in R(D)]for r in R(Rr)];Ap=[[0]*D for _ in R(D)]
		for i in R(D):
			u=l2[i];wi=Ap[i]
			for r in R(Rr):
				a=Ar[r][i]
				if a:
					f=u*a%q;lr=LA[r]
					for j in R(D):
						if lr[j]:wi[j]=(wi[j]+f*lr[j])%q
	rG=mat_rank([Ap[i][:Nc]for i in R(Nc)],q);rA=mat_rank(Ap,q);mB=lambda v:[_dp(Ap[i][:Nc],v,q)for i in R(D)]
	d=(Nc+nb-sm-1)//(nb-sm)+1;e=(Nc+mb-1)//mb+2;Z=[[rng.randrange(q)for _ in R(Nc)]for _ in R(nb-sm)]
	Y=[[Ap[i][Nc+s]for i in R(D)]for s in R(sm)]+[mB(z)for z in Z];sq=[Y]
	for _ in R(d+e-1):sq.append([mB(v)for v in sq[-1]])
	rC=mat_rank(list(sq[0][sm:])+[v for k in R(1,d+1)for v in sq[k]],q)
	X=[[rng.randrange(q)for _ in R(Nc)]+[int(i<sm and j==i)for j in R(sm)]for i in R(mb)];Oe=[];cu=[r[:]for r in X]
	for _ in R(e):Oe.extend(cu);cu=[[S(r[t]*Ap[t][j]for t in R(D))%q if j<Nc else 0 for j in R(D)]for r in cu]
	rO=mat_rank([[S(r[t]*Ap[t][j]for t in R(D))%q for j in R(D)]for r in Oe],q)
	Ak=[[[_dp(X[i],sq[k][j],q)for j in R(nb)]for i in R(mb)]for k in R(d+e)]
	Lm=d+e;K=nb+mb;Vp=[[[int(r==c)]for r in R(K)]for c in R(K)];Rs=[[[0]*Lm for _ in R(mb)]for _ in R(K)]
	for k in R(Lm):
		for i in R(mb):
			for j in R(nb):Rs[j][i][k]=Ak[k][i][j]%q
	for i in R(mb):Rs[nb+i][i][0]=(-1)%q
	sd=[0]*nb+[1]*mb
	for k in R(Lm):
		for i in R(mb):
			nz=[c for c in R(K)if Rs[c][i][k]]
			if not nz:continue
			pv=min(nz,key=lambda c:(sd[c],c));iv=P(Rs[pv][i][k],-1,q)
			for c in nz:
				if c==pv:continue
				fc=Rs[c][i][k]*iv%q
				for r in R(mb):
					rc,rp=Rs[c][r],Rs[pv][r]
					for t in R(k,Lm):
						if rp[t]:rc[t]=(rc[t]-fc*rp[t])%q
				for r in R(K):
					vc,vp=Vp[c][r],Vp[pv][r]
					if L(vc)<L(vp):vc.extend([0]*(L(vp)-L(vc)))
					for t,w in E(vp):
						if w:vc[t]=(vc[t]-fc*w)%q
			for r in R(mb):Rs[pv][r]=[0]+Rs[pv][r][:-1]
			for r in R(K):Vp[pv][r]=[0]+Vp[pv][r]
			sd[pv]+=1
	rz=all(Rs[c][i][k]==0 for c in R(K)for i in R(mb)for k in R(Lm));rc=[c for c in R(K)if sd[c]<=d];sn=0;ah=True;kv=cd=None
	for c in rc:
		dg=sd[c]
		if not any(Vp[c][s][dg]if dg<L(Vp[c][s])else 0 for s in R(sm)):continue
		sn+=1;f=[[Vp[c][j][dg-t]if dg-t<L(Vp[c][j])else 0 for j in R(nb)]for t in R(dg+1)]
		for k0 in R(e):
			for i in R(mb):
				if S(Ak[k0+t][i][j]*f[t][j]for t in R(dg+1)for j in R(nb))%q:ah=False
		if kv is None:
			v=[0]*D
			for t in R(dg,0,-1):
				yf=[S(Y[j][r]*f[t][j]for j in R(nb))%q for r in R(D)]
				v=yf if t==dg else[(a+b)%q for a,b in zip(mB(v),yf)]
			e0=f[0][sm:];ca=[(v[r]+S(Z[j][r]*e0[j]for j in R(nb-sm)))%q for r in R(Nc)]+f[0][:sm]
			if all(_dp(Ar[r],ca,q)==0 for r in R(Rr)):kv=ca;cd=dg
	return D_(R_rows=Rr,N_col=Nc,D=D,m_blk=mb,n_blk=nb,d=d,e=e,L=Lm,rk_G0=rG,rk_Ap=rA,rank_Cd=rC,rank_OeA=rO,sigma_basis_residual_zero=rz,sigma_basis_retained_cols=L(rc),sigma_basis_sm_nonzero_cols=sn,sigma_basis_chosen_deg=cd,sigma_basis_all_hf_zero=ah,recovered=kv is not None,ker_vec=kv)
def unplanted_two_sided_5sm_bw_check(seed=1,m_blk=10,n_blk=8):
	p,r,mr=1187,593,534;r2=r*r;fp,gp,sm=[3,1,-7,0,1],[-1,-6,-2,1],5
	def pe(cs,x,m):
		a=0
		for c in reversed(cs):a=(a*x+c)%m
		return a
	assert pe(fp,mr,p)==0 and pe(gp,mr,p)==0
	def pm(a,b,mp,m):
		dg=L(mp)-1;o=[0]*(L(a)+L(b)-1)
		for i,ai in E(a):
			if ai:
				for j,bj in E(b):o[i+j]=(o[i+j]+ai*bj)%m
		for k in R(L(o)-1,dg-1,-1):
			ck=o[k]
			if ck:
				for j in R(dg):o[k-dg+j]=(o[k-dg+j]-ck*mp[j])%m
		return o[:dg]
	def pp(bs,ex,mp,m):
		dg=L(mp)-1;rs=[1]+[0]*(dg-1);cu=[x%m for x in bs]+[0]*(dg-L(bs))
		while ex:
			if ex&1:rs=pm(rs,cu,mp,m)
			ex>>=1
			if ex:cu=pm(cu,cu,mp,m)
		return rs
	ur=lambda cs,q:all(pe(cs,x,q)or S(i*cs[i]*P(x,i-1,q)for i in R(1,L(cs)))%q for x in R(q))
	ef,eg=r*r-1,r-1
	def sv(a,b,mp,ep):v=pp([a%r2,-b%r2],ep,mp,r2);v[0]=(v[0]-1)%r2;assert all(x%r==0 for x in v);return[(x//r)%r for x in v]
	B=229;pr=[x for x in R(2,B+1)if all(x%d for d in R(2,int(x**.5)+1))];ff,fg={},{}
	for q in pr:
		for fp0,fd in((fp,ff),(gp,fg)):
			if ur(fp0,q):
				for t in R(q):
					if pe(fp0,t,q)==0:fd[q,t]=L(fd)
	pf,pg=sorted({q for q,_ in ff}),sorted({q for q,_ in fg})
	def fs(val,pl):
		n=abs(val)
		if not n:return None
		fc={}
		for q in pl:
			if n%q==0:
				e=0
				while n%q==0:n//=q;e+=1
				fc[q]=e
				if n==1:return fc
		return fc if n==1 else None
	sl=[]
	for q,rt in fg:
		wt=int(round(math.log2(q)*4));sl.append((q,rt,wt));qq,rr=q*q,rt
		while qq<=128:rr=(rr-pe(gp,rr,qq)*P(S(i*gp[i]*P(rr,i-1,q)for i in R(1,L(gp)))%q,-1,q))%qq;sl.append((qq,rr,wt));qq*=q
	rl=[]
	for b in R(1,500):
		a0,a1=-int(3.2*b)-10,int(4.2*b)+10;sp=a1-a0+1;bf=bytearray(sp)
		for q,rt,wt in sl:
			for i in R((b*rt-a0)%q,sp,q):nv=bf[i]+wt;bf[i]=nv if nv<255 else 255
		th=0 if b<=20 else max(0,int(12.*math.log2(b))-20)
		for i in R(sp):
			if bf[i]<th:continue
			a=a0+i
			if not a or math.gcd(abs(a),b)!=1 or(a-b*mr)%p==0:continue
			gg=fs(a**3-2*a*a*b-6*a*b*b-b**3,pg)
			if gg is None:continue
			gf=fs(a**4-7*a*a*b*b+a*b**3+3*b**4,pf)
			if gf is not None:rl.append((a,b,{ff[q,a*P(b,-1,q)%q]:e for q,e in gf.items()},{fg[q,a*P(b,-1,q)%q]:e for q,e in gg.items()}))
	nf=L(ff);al=list(R(L(rl)))
	while True:
		dg={}
		for ix in al:
			for c in rl[ix][2]:dg[c]=dg.get(c,0)+1
			for c in rl[ix][3]:dg[nf+c]=dg.get(nf+c,0)+1
		nx=[i for i in al if all(dg[c]>=2 for c in rl[i][2])and all(dg[nf+c]>=2 for c in rl[i][3])]
		if L(nx)==L(al):break
		al=nx
	cs=sorted({c for i in al for c in rl[i][2]}|{nf+c for i in al for c in rl[i][3]});cm={c:i for i,c in E(cs)}
	N=L(cs);D=N+sm;Rr=L(al);rng=random.Random(2026+seed)
	Wf=[[rng.randrange(r)for _ in R(4)]for _ in R(3)];Wg=[[rng.randrange(r)for _ in R(3)]for _ in R(2)]
	Mr=[[0]*N for _ in R(Rr)];Sr=[[0]*sm for _ in R(Rr)]
	for ri,ix in E(al):
		a,b,df,dg=rl[ix]
		for c,e in df.items():Mr[ri][cm[c]]=e%r
		for c,e in dg.items():Mr[ri][cm[nf+c]]=(-e)%r
		sf,sg=sv(a,b,fp,ef),sv(a,b,gp,eg)
		for s in R(3):Sr[ri][s]=_dp(Wf[s],sf,r)
		for s in R(2):Sr[ri][3+s]=_dp(Wg[s],sg,r)
	rM,_=rref_kernel(Mr,N,r);Ar=[Mr[i]+Sr[i]for i in R(Rr)];rA,k5=rref_kernel(Ar,D,r)
	_,k4=rref_kernel([Mr[i]+Sr[i][:sm-1]for i in R(Rr)],D-1,r);bw=run_normal_precond_bw(Ar,N,sm,r,m_blk,n_blk,rng);kv=bw.pop('ker_vec')
	do=False;rt=[];dc={};ck=0
	if kv is not None:
		wl=kv[:N];gg=next(x for x in R(2,p)if P(x,r,p)==1);dt={P(gg,k,p):k for k in R(r)};i2=P(2,-1,r);rs=set()
		def re(ri):a,b,df,_=rl[ri];sf=sv(a,b,fp,ef);return(S(e*wl[cm[c]]for c,e in df.items())+S(kv[N+s]*_dp(Wf[s],sf,r)for s in R(3)))%r
		for ix in al:
			a,b,_,_=rl[ix];tl=dt[P((a-b*mr)%p,2,p)]*i2%r
			if tl:ck+=1;rs.add(re(ix)*P(tl,-1,r)%r)
		rt=sorted(rs);r0,r1=al[0],al[1];ge,ze=P((rl[r0][0]-rl[r0][1]*mr)%p,2,p),P((rl[r1][0]-rl[r1][1]*mr)%p,2,p)
		xr=re(r1)*P(re(r0),-1,r)%r;do=L(rs)==1 and 0 not in rs and P(ge,xr,p)==ze;dc=D_(g=ge,z=ze,recovered_x=xr,g_pow_x_eq_z=P(ge,xr,p)==ze)
	ok=Rr>D and rM==N and rA==D-1 and L(k5)==1 and L(k4)==0 and bw['rk_G0']==N and bw['rk_Ap']==D-1 and bw['rank_Cd']==N and bw['rank_OeA']==D-1 and bw['sigma_basis_residual_zero']and bw['sigma_basis_all_hf_zero']and bw['sigma_basis_sm_nonzero_cols']>=1 and kv is not None and do
	return D_(ok=ok,planted=False,rectangular_untrimmed=True,p=p,r=r,m_root=mr,s_sm=sm,B=B,raw_rels=L(rl),purged_rels=Rr,N=N,D=D,rank_M=rM,rank_A=rA,ker_dim_5sm=L(k5),neg_ctrl_4sm_ker_dim=L(k4),bw=bw,dlp_checked_rels=ck,dlp_all_purged_ratios=rt,dlp_live_check=dc)
def adversarial_derogatory_precond_check(seed=1):
	q,N,sm=1000033,20,5;D=N+sm;Rr=D+6;rng=random.Random(777+seed);Ms=[[0]*N for _ in R(D)]
	for i in R(N-2):Ms[i][i]=1
	Ms[N][N-2]=Ms[N+1][N-1]=1;wt=[rng.randrange(1,q)for _ in R(N)];ct=[rng.randrange(1,q)for _ in R(sm)]
	Ss=[[rng.randrange(1,q)for _ in R(sm-1)]+[0]for _ in R(D)];ic=P(ct[-1],-1,q)
	for i in R(D):Ss[i][sm-1]=(-(_dp(Ms[i],wt,q)+_dp(Ss[i][:sm-1],ct[:sm-1],q))*ic)%q
	As=[Ms[i]+Ss[i]for i in R(D)];rb=run_normal_precond_bw(As,N,sm,q,6,8,random.Random(100+seed),raw_only=True);rb.pop('ker_vec')
	Ar=As+[[S(cs[i]*As[i][j]for i in R(D))%q for j in R(D)]for cs in[[rng.randrange(q)for _ in R(D)]for _ in R(Rr-D)]]
	pb=run_normal_precond_bw(Ar,N,sm,q,6,8,random.Random(200+seed),raw_only=False);kv=pb.pop('ker_vec');ro=False
	if kv is not None and kv[-1]:lm=kv[-1]*P(ct[-1],-1,q)%q;ft=wt+ct;ro=all(kv[j]==lm*ft[j]%q for j in R(D))
	rf=rb['rk_G0']<N and(rb['rank_Cd']<N or rb['rank_OeA']<D-1)
	ok=rb['rk_G0']==N-2 and rf and pb['rk_G0']==N and pb['rk_Ap']==D-1 and pb['rank_Cd']==N and pb['rank_OeA']==D-1 and pb['sigma_basis_residual_zero']and pb['sigma_basis_all_hf_zero']and pb['recovered']and ro
	return D_(ok=ok,raw_fails_as_expected=rf,raw_bw=rb,precond_normal_bw=pb,exact_kernel_match=ro)
def z6_schur_operator_check(log2U=12,seed=1):
	q,ch=Q_MOD,CHI_Q;assert(ch*ch-ch+1)%q==0 and(P(ch,3,q)+1)%q==0
	Q=V.verify_live_filtsim_z6(log2U=max(log2U,13),seed=seed,W_target=50,check_kernel=False,export_hx=True,texc_abs=12,exc=0.55);N=Q['hx_export']
	ro,lc,lr=N['rec_order'],N['live_col_set'],N['live_rows_full'];rm={c:i for i,c in E(ro)};lm={c:i for i,c in E(lc)};nr,nl,nw=L(ro),L(lc),L(lr);pv=[]
	for ix,(cl,pl,rs)in E(N['recorded_pivots']):
		assert rm[cl]==ix;a,b=[],[]
		for cc,vv in rs:
			e=_z6(vv)
			if e:
				if cc in rm:assert rm[cc]<ix;a.append((rm[cc],e))
				else:b.append((lm[cc],e))
		pv.append(((-P(_z6(pl),-1,q))%q,a,b))
	lt=[([(rm[cc],_z6(vv))for cc,vv in rw if _z6(vv)and cc in rm],[(lm[cc],_z6(vv))for cc,vv in rw if _z6(vv)and cc not in rm])for rw in lr]
	def op(xl):
		y=[0]*nr
		for i,(ni,a,b)in E(pv):y[i]=ni*((S(v*y[j]for j,v in a)+S(v*xl[j]for j,v in b))%q)%q
		return[(S(v*y[j]for j,v in a)+S(v*xl[j]for j,v in b))%q for a,b in lt]
	def opT(uv):
		o=[0]*nl;wy=[0]*nr
		for r,(a,b)in E(lt):
			u=uv[r]
			if u:
				for j,v in a:wy[j]=(wy[j]+u*v)%q
				for j,v in b:o[j]=(o[j]+u*v)%q
		for i in R(nr-1,-1,-1):
			w=wy[i]
			if w:
				ni,a,b=pv[i];sc=w*ni%q
				for j,v in a:wy[j]=(wy[j]+sc*v)%q
				for j,v in b:o[j]=(o[j]+sc*v)%q
		return o
	cM=[op([int(k==j)for k in R(nl)])for j in R(nl)];rng=random.Random(seed*7919+31)
	xv=[rng.randrange(q)for _ in R(nl)];uv=[rng.randrange(q)for _ in R(nw)]
	oo=op(xv)==[S(cM[j][r]*xv[j]for j in R(nl))%q for r in R(nw)];ot=opT(uv)==[_dp(cM[j],uv,q)for j in R(nl)]
	Md=[[cM[j][r]for j in R(nl)]for r in R(nw)];rM,kM=rref_kernel(Md,nl,q)
	dp={next(j for j in R(nl-1,-1,-1)if v[j])for v in kM};pc=[j for j in R(nl)if j not in dp];assert L(pc)==rM
	Mf=[[Md[r][j]for j in pc]for r in R(nw)];sr=so=False
	if rM>=6 and nw>=rM+5:
		sr=True;wt=[rng.randrange(1,q)for _ in R(rM)];ct=[rng.randrange(1,q)for _ in R(5)];ic=P(ct[-1],-1,q);Ar=[]
		for r in R(nw):sr0=[rng.randrange(q)for _ in R(4)];sr0.append((-(_dp(Mf[r],wt,q)+_dp(sr0,ct[:4],q))*ic)%q);Ar.append(Mf[r]+sr0)
		sb=run_normal_precond_bw(Ar,rM,5,q,8,8,rng);kv=sb.pop('ker_vec')
		so=bool(sb['rk_G0']==rM and sb['rk_Ap']==rM+4 and sb['rank_Cd']==rM and sb['rank_OeA']==rM+4 and sb['recovered']and kv is not None)
	return D_(ok=oo and ot and sr and so,Q=q,chi=ch,filt_N_sw=Q['N_sw'],filt_N_l=Q['N_l'],filt_N_rec=nr,schur_rows=nw,schur_cols=nl,schur_rank=rM,l_rec_strict_lower_tri=True,prod_eq_schur=oo,prod_T_eq_schur_T=ot,schur_normal_bw_ran=sr,schur_normal_bw_ok=so)
def run_hx_1d_kernel_z6(log2U=12,seed=1,m=10,n=8,s_sm=5):
	a=unplanted_two_sided_5sm_bw_check(seed=seed,m_blk=m,n_blk=n);b=adversarial_derogatory_precond_check(seed=seed);c=z6_schur_operator_check(log2U=log2U,seed=seed);ok=bool(a['ok']and b['ok']and c['ok'])
	return D_(checks_ok=ok,ok=ok,source='unconditional_normal_precond_bw_F1187_dlp_adversarial_derogatory_and_z6_schur_transpose',unplanted_5sm_bw=a,adversarial_derogatory_ctrl=b,z6_schur_op=c)
if __name__=='__main__':
	res=run_hx_1d_kernel_z6();print(json.dumps(res,separators=(',',':')))
	if not res['checks_ok']:raise SystemExit(1)
