_N,_r=None,round
F='files'
AA=dict
A9=list
A8=sorted
w=int
l=True
k=False
e=all
W=_N
U=enumerate
H=pow
G=sum
C=len
A=range
import json,math as AM,random,sys
from pathlib import Path
B=Path(__file__).resolve().parent
J=B/F if(B/F).is_dir()else B
for D in(str(J),str(B)):
	if D not in sys.path:sys.path.insert(0,D)
import verify_bn254_v6 as V
I=1000033
S=next(A for B in A(2,50)for A in[H(B,(I-1)//6,I)]if(A*A-A+1)%I==0)
def O(v,chi=S,q=I):return(v[0]+v[1]*chi)%q
def v(rows,ncols,q):
	F=ncols;B=[a[:]for a in rows];J=C(B);K=[];D=0
	for E in A(F):
		L=next((A for A in A(D,J)if B[A][E]),W)
		if L is W:continue
		B[D],B[L]=B[L],B[D];S=H(B[D][E],q-2,q);M=[c*S%q for c in B[D]];B[D]=M
		for G in A(J):
			if G!=D and B[G][E]:
				T=B[G][E];P=B[G]
				for I in A(E,F):
					if M[I]:P[I]=(P[I]-T*M[I])%q
		K.append(E);D+=1
		if D==J:break
	V=set(K);X=[b for b in A(F)if b not in V];Q=[]
	for N in X:
		O=[0]*F;O[N]=1
		for(R,Y)in U(K):
			if B[R][N]:O[Y]=-B[R][N]%q
		Q.append(O)
	return D,Q
def Ac(rows,q):
	A=rows
	if not A:return 0
	return v(A,C(A[0]),q)[0]
def unplanted_two_sided_5sm_bw_check(seed=1,m_blk=10,n_blk=8):
	L=m_blk;J=n_blk;O,B,h=1187,593,534;AB=B*B;m=[3,1,-7,0,1];x=[-1,-6,-2,1];R=5
	def n(c,x,mod):
		A=0
		for B in reversed(c):A=(A*x+B)%mod
		return A
	assert n(m,h,O)==0 and n(x,h,O)==0
	def Ad(a,b,mod_p,q):
		G=mod_p;E=C(G)-1;B=[0]*(C(a)+C(b)-1)
		for(H,I)in U(a):
			if I:
				for(D,K)in U(b):B[H+D]=(B[H+D]+I*K)%q
		for F in A(C(B)-1,E-1,-1):
			J=B[F]
			if J:
				for D in A(E):B[F-E+D]=(B[F-E+D]-J*G[D])%q
		return B[:E]
	def BK(base,exp,mod_p,q):
		D=mod_p;F=C(D)-1;E=[1]+[0]*(F-1);A=[aX%q for aX in base]+[0]*(F-C(base));B=exp
		while B:
			if B&1:E=Ad(E,A,D,q)
			B>>=1
			if B:A=Ad(A,A,D,q)
		return E
	def Ae(c,q):
		for B in A(q):
			if n(c,B,q)==0:
				if G(A*c[A]*H(B,A-1,q)for A in A(1,C(c)))%q==0:return k
		return l
	AN,BL=B*B-1,B-1
	def AC(a,b,poly_lo,eps):A=BK([a%AB,-b%AB],eps,poly_lo,AB);A[0]=(A[0]-1)%AB;assert e(A%B==0 for A in A);return[aY//B%B for aY in A]
	Af=229;BM=[aa for aa in A(2,Af+1)if e(aa%A for A in A(2,w(aa**.5)+1))];y,z={},{}
	for V in BM:
		if Ae(m,V):
			for i in A(V):
				if n(m,i,V)==0:y[V,i]=C(y)
		if Ae(x,V):
			for i in A(V):
				if n(x,i,V)==0:z[V,i]=C(z)
	BN=A8({ap for(ap,aq)in y});BO=A8({ar for(ar,at)in z})
	def Ag(val,plist):
		A=abs(val)
		if A==0:return
		C={}
		for B in plist:
			if A%B==0:
				D=0
				while A%B==0:A//=B;D+=1
				C[B]=D
				if A==1:return C
		return C if A==1 else W
	def BP(fb_d,poly_lo):
		F=poly_lo;I=[]
		for(B,J)in fb_d:
			K=w(_r(AM.log2(B)*4));I.append((B,J,K));D,E=B*B,J
			while D<=128:L=n(F,E,D);M=G(A*F[A]*H(E,A-1,B)for A in A(1,C(F)))%B;E=(E-L*H(M,-1,B))%D;I.append((D,E,K));D*=B
		return I
	BQ=BP(z,x);K=[]
	for D in A(1,500):
		AO,BR=-w(3.2*D)-10,w(4.2*D)+10;AP=BR-AO+1;A0=bytearray(AP)
		for(V,i,BS)in BQ:
			BT=(D*i-AO)%V
			for S in A(BT,AP,V):Ah=A0[S]+BS;A0[S]=Ah if Ah<255 else 255
		BU=0 if D<=20 else max(0,w(12.*AM.log2(D))-20)
		for S in A(AP):
			if A0[S]<BU:continue
			F=AO+S
			if F==0 or AM.gcd(abs(F),D)!=1 or(F-D*h)%O==0:continue
			Ai=Ag(F*F*F-2*F*F*D-6*F*D*D-D*D*D,BO)
			if Ai is W:continue
			Aj=Ag(F**4-7*F*F*D*D+F*D**3+3*D**4,BN)
			if Aj is W:continue
			A1={y[aI,F*H(D,-1,aI)%aI]:aJ for(aI,aJ)in Aj.items()};AD={z[aK,F*H(D,-1,aK)%aK]:aL for(aK,aL)in Ai.items()};K.append((F,D,A1,AD))
	o=C(y);Q=A9(A(C(K)))
	while l:
		p={}
		for P in Q:
			for M in K[P][2]:p[M]=p.get(M,0)+1
			for M in K[P][3]:p[o+M]=p.get(o+M,0)+1
		Ak=[au for au in Q if e(p[A]>=2 for A in K[au][2])and e(p[o+A]>=2 for A in K[au][3])]
		if C(Ak)==C(Q):break
		Q=Ak
	Al=A8({aN for aM in Q for aN in K[aM][2]}|{o+aP for aO in Q for aP in K[aO][3]});q={ac:ab for(ab,ac)in U(Al)};I=C(Al);E=I+R;AQ=[0]*I;AE=[]
	for P in Q:
		Am=[q[aQ]for aQ in K[P][2]]+[q[o+aR]for aR in K[P][3]];AE.append(Am)
		for T in Am:AQ[T]+=1
	AF=A9(A(C(Q)))
	while C(AF)>E:
		An=[av for av in AF if e(AQ[A]>=2 for A in AE[av])]
		if not An:break
		Ao=max(An,key=lambda i:(C(AE[i]),i));AF.remove(Ao)
		for T in AE[Ao]:AQ[T]-=1
	Ap=[Q[ad]for ad in AF];assert C(Ap)==E;A2=random.Random(2026+seed);AR=[[A2.randrange(B)for aw in A(4)]for ae in A(3)];BV=[[A2.randrange(B)for ax in A(3)]for af in A(2)];r=[[0]*I for ag in A(E)];A3=[[0]*E for ah in A(R)]
	for(N,P)in U(Ap):
		F,D,A1,AD=K[P]
		for(M,a)in A1.items():r[N][q[M]]=a%B
		for(M,a)in AD.items():r[N][q[o+M]]=-a%B
		AS=AC(F,D,m,AN);A0=AC(F,D,x,BL)
		for X in A(3):A3[X][N]=G(AR[X][A]*AS[A]for A in A(4))%B
		for X in A(2):A3[3+X][N]=G(BV[X][A]*A0[A]for A in A(3))%B
	Aq,_=v(r,I,B);AG=[r[ai]+[A3[aS][ai]for aS in A(R)]for ai in A(E)];AH,Ar=v(AG,E,B);BW=[r[aj]+[A3[aT][aj]for aT in A(R-1)]for aj in A(E)];_,As=v(BW,E-1,B)
	def At(x_live):return[G(r[aZ][A]*x_live[A]for A in A(I))%B for aZ in A(E)]
	BX=lambda x:At(x[:I]);Y=-(-E//J)+1+-(-E//(128*J));a=-(-E//L)+1+-(-E//(128*L));Au=[[A2.randrange(B)for ay in A(I)]for ak in A(J-R)];BY=[A3[az]for az in A(R)]+[At(aA)for aA in Au];s=[BY]
	for _ in A(Y+a-1):s.append([BX(aU)for aU in s[-1]])
	BZ=A9(s[0][R:])+[aC for aB in A(1,Y+1)for aC in s[aB]];Av=Ac(BZ,B)
	def Aw(onepad):
		D=A9(A(I));A2.shuffle(D);C=[[]for a0 in A(L)]
		for(G,H)in U(D):C[G%L].append(H)
		for F in A(R):C[0 if onepad else F%L].append(I+F)
		return[[A2.randrange(1,B)if a2 in set(a1)else 0 for a2 in A(E)]for a1 in C]
	Ax=Aw(k);Ba=Aw(l)
	def Ay(X):
		D=[];C=[a3[:]for a3 in X]
		for F in A(a):D.extend(C);C=[[G(a4[A]*AG[A][a6]for A in A(E))%B if a6<I else 0 for a6 in A(E)]for a4 in C]
		return Ac([[G(a5[A]*AG[A][a7]for A in A(E))%B for a7 in A(E)]for a5 in D],B)
	Az=Ay(Ax);A_=Ay(Ba);B0=[[[G(Ax[aD][A]*s[al][aV][A]for A in A(E))%B for aV in A(J)]for aD in A(L)]for al in A(Y+a)];AI=[]
	for N in A(a):
		for Bb in A(L):
			f=[]
			for Z in A(Y+1):f.extend(B0[N+Z][Bb])
			AI.append(f)
	Bc,_=v(AI,(Y+1)*J,B);t=Y+a;c=J+L;j=[[[1 if aE==am else 0]for aE in A(c)]for am in A(c)];b=[[[0]*t for aF in A(L)]for an in A(c)]
	for M in A(t):
		for N in A(L):
			for Z in A(J):b[Z][N][M]=B0[M][N][Z]%B
	for N in A(L):b[J+N][N][0]=-1%B
	AJ=[0]*J+[1]*L
	for M in A(t):
		for N in A(L):
			AT=[aW for aW in A(c)if b[aW][N][M]]
			if not AT:continue
			d=min(AT,key=lambda c:(AJ[c],c));Bd=H(b[d][N][M],-1,B)
			for T in AT:
				if T==d:continue
				B1=b[T][N][M]*Bd%B
				for P in A(L):
					B2,B3=b[T][P],b[d][P]
					for AK in A(M,t):
						if B3[AK]:B2[AK]=(B2[AK]-B1*B3[AK])%B
				for f in A(c):
					A4,AU=j[T][f],j[d][f]
					if C(A4)<C(AU):A4.extend([0]*(C(AU)-C(A4)))
					for(B4,B5)in U(AU):
						if B5:A4[B4]=(A4[B4]-B1*B5)%B
			for P in A(L):b[d][P]=[0]+b[d][P][:-1]
			for f in A(c):j[d][f]=[0]+j[d][f]
			AJ[d]+=1
	B6=e(b[B][C][D]==0 for B in A(c)for C in A(L)for D in A(t));B7=[ao for ao in A(c)if AJ[ao]<=Y];AV=0;AW=l;g=W;B8=W
	for T in B7:
		A5=AJ[T];Be=[j[T][aG][A5]if A5<C(j[T][aG])else 0 for aG in A(R)]
		if not any(Be):continue
		AV+=1;u=[0]*((Y+1)*J)
		for Z in A(A5+1):
			B9=A5-Z
			for BA in A(J):BB=j[T][BA];u[Z*J+BA]=BB[B9]if B9<C(BB)else 0
		if not e(G(D[A]*u[A]for A in A(C(u)))%B==0 for D in AI):AW=k
		if g is W:
			Bf=u[:R];A6=[0]*I
			for X in A(J-R):
				A7=u[R+X]
				if A7:
					Bg=Au[X]
					for S in A(I):A6[S]=(A6[S]+A7*Bg[S])%B
			for Z in A(1,Y+1):
				Bh=u[Z*J:(Z+1)*J];Bi=s[Z-1]
				for X in A(J):
					A7=Bh[X]
					if A7:
						Bj=Bi[X]
						for S in A(I):A6[S]=(A6[S]+A7*Bj[S])%B
			BC=A6+Bf
			if e(G(AG[C][A]*BC[A]for A in A(E))%B==0 for C in A(E)):g=BC;B8=A5
	BD=k;BE=[];BF={};BG=0
	if g is not W:
		BH=g[:I];Bk=next(A for A in A(2,O)if H(A,B,O)==1);Bl={H(Bk,aH,O):aH for aH in A(B)};Bm=H(2,-1,B);AL=set()
		for P in Q:
			F,D,A1,AD=K[P];Bn=H((F-D*h)%O,2,O);BI=Bl[Bn]*Bm%B
			if BI==0:continue
			BG+=1;AS=AC(F,D,m,AN);Bo=(G(B*BH[q[A]]for(A,B)in A1.items())+G(g[I+B]*G(AR[B][A]*AS[A]for A in A(4))for B in A(3)))%B;AL.add(Bo*H(BI,-1,B)%B)
		BE=A8(AL)
		def BJ(ri):C,D,E,H=K[ri];F=AC(C,D,m,AN);return(G(B*BH[q[A]]for(A,B)in E.items())+G(g[I+B]*G(AR[B][A]*F[A]for A in A(4))for B in A(3)))%B
		AX,AY=Q[0],Q[1];AZ=H((K[AX][0]-K[AX][1]*h)%O,2,O);Aa=H((K[AY][0]-K[AY][1]*h)%O,2,O);Ab=BJ(AY)*H(BJ(AX),-1,B)%B;BD=C(AL)==1 and 0 not in AL and H(AZ,Ab,O)==Aa;BF=AA(g=AZ,z=Aa,recovered_x=Ab,g_pow_x_eq_z=H(AZ,Ab,O)==Aa)
	Bp=Aq==I and AH==E-1 and C(Ar)==1 and C(As)==0 and Av==I and Az==AH and A_<AH and B6 and AW and AV>=1 and g is not W and BD;return AA(ok=Bp,planted=k,p=O,r=B,m_root=h,s_sm=R,B=Af,raw_rels=C(K),purged_rels=C(Q),held_out_rels=C(Q)-E,N=I,D=E,m_blk=L,n_blk=J,d=Y,e=a,rank_M=Aq,rank_A=AH,ker_dim_5sm=C(Ar),neg_ctrl_4sm_ker_dim=C(As),rank_Cd=Av,rank_OeA=Az,control_one_block=A_,hankel_shape=[C(AI),(Y+1)*J],hankel_rank=Bc,sigma_basis_order=t,sigma_basis_dim=c,sigma_basis_residual_zero=B6,sigma_basis_retained_cols=C(B7),sigma_basis_sm_nonzero_cols=AV,sigma_basis_chosen_deg=B8,sigma_basis_all_hf_zero=AW,hankel_recovered=g is not W,dlp_checked_rels=BG,dlp_all_purged_ratios=BE,dlp_live_check=BF)
def z6_schur_operator_check(log2U=13,seed=1):
	B,J=I,S;assert(J*J-J+1)%B==0 and(H(J,3,B)+1)%B==0;P=V.verify_live_filtsim_z6(log2U=max(log2U,15),seed=seed,W_target=10,check_kernel=k,export_hx=l,texc_abs=40,exc=.45);N=P['hx_export'];T=N['rec_order'];F={p:o for(o,p)in U(T)};W=N['live_col_set'];X={r:q for(q,r)in U(W)};Y,K=C(T),C(W);assert K>=10 and Y>=10;Z=N['live_rows_full'][:K+5];g=C(Z);a=[]
	for(b,(h,i,Q))in U(N['recorded_pivots']):
		assert F[h]==b;j=-H(O(i),-1,B)%B;L,M=[],[]
		for(D,R)in Q:
			E=O(R)
			if not E:continue
			if D in F:assert F[D]<b;L.append((F[D],E))
			else:M.append((X[D],E))
		a.append((j,L,M))
	c=[]
	for Q in Z:
		L,M=[],[]
		for(D,R)in Q:
			E=O(R)
			if not E:continue
			if D in F:L.append((F[D],E))
			else:M.append((X[D],E))
		c.append((L,M))
	def d(x_live):
		C=x_live;A=[0]*Y
		for(D,(E,F,H))in U(a):
			I=0
			for(b_,c_)in F:
				v_=A[b_]
				if v_:I+=c_*v_
			for(b_,c_)in H:
				v_=C[b_]
				if v_:I+=c_*v_
			if I:A[D]=E*(I%B)%B
		out=[]
		for(y,z)in c:
			I=0
			for(b_,c_)in y:
				v_=A[b_]
				if v_:I+=c_*v_
			for(b_,c_)in z:
				v_=C[b_]
				if v_:I+=c_*v_
			out.append(I%B)
		return out
	m=[d([1 if x==s else 0 for x in A(K)])for s in A(K)];n=random.Random(seed*7919+31);e=[n.randrange(B)for t in A(K)];f=d(e)==[G(m[A][u]*e[A]for A in A(K))%B for u in A(g)];return AA(ok=f,Q=B,chi=J,filt_N_sw=P['N_sw'],filt_N_l=P['N_l'],filt_N_rec=Y,l_rec_strict_lower_tri=l,prod_eq_schur=f)
def _pm_horner_extract(Gn,Xd,Z,dd,ed,q,rng):
	import math as _m;sp=_m.sumprod
	D=C(Gn);m=C(Xd);n=C(Z[0]);t=dd+ed;c=n+m
	def _mm(A_,B_):Bt=[[B_[k][j]for k in A(D)]for j in A(C(B_[0]))];return[[sp(r_,c_)%q for c_ in Bt]for r_ in A_]
	cur=_mm(Gn,Z);S_seq=[]
	for _ in A(t):S_seq.append(_mm(Xd,cur));cur=_mm(Gn,cur)
	jm=[[[1 if a_==b_ else 0]for a_ in A(c)]for b_ in A(c)];rs=[[[0]*t for _ in A(m)]for _ in A(c)]
	for l_ in A(t):
		for r_ in A(m):
			for col in A(n):rs[col][r_][l_]=S_seq[l_][r_][col]%q
	for r_ in A(m):rs[n+r_][r_][0]=(-1)%q
	sd=[0]*n+[1]*m
	for l_ in A(t):
		for r_ in A(m):
			nz=[w for w in A(c)if rs[w][r_][l_]]
			if not nz:continue
			pv=min(nz,key=lambda w:(sd[w],w));ip=H(rs[pv][r_][l_],-1,q)
			for w in nz:
				if w==pv:continue
				fc=rs[w][r_][l_]*ip%q
				for p_ in A(m):
					rw,rp=rs[w][p_],rs[pv][p_]
					for kk in A(l_,t):
						if rp[kk]:rw[kk]=(rw[kk]-fc*rp[kk])%q
				for f_ in A(c):
					jw,jp=jm[w][f_],jm[pv][f_]
					if C(jw)<C(jp):jw.extend([0]*(C(jp)-C(jw)))
					for (kk,vv)in U(jp):
						if vv:jw[kk]=(jw[kk]-fc*vv)%q
			for p_ in A(m):rs[pv][p_]=[0]+rs[pv][p_][:-1]
			for f_ in A(c):jm[pv][f_]=[0]+jm[pv][f_]
			sd[pv]+=1
	rz=e(rs[w][r_][l_]==0 for w in A(c)for r_ in A(m)for l_ in A(t));cd=[]
	for w in A(c):
		dl=sd[w]
		if dl<=dd:cd.append((w,dl,[jm[w][col][dl]if dl<C(jm[w][col])else 0 for col in A(n)],[[jm[w][col][dl-u]if 0<=dl-u<C(jm[w][col])else 0 for col in A(n)]for u in A(dl+1)]))
	pr=[];pc=[];sl=[]
	for it in cd:
		vc=it[2][:]
		for r0,c0 in zip(pr,pc):
			if vc[c0]:
				fc=vc[c0]
				for k_ in A(c0,n):vc[k_]=(vc[k_]-fc*r0[k_])%q
		c1=next((k_ for k_ in A(n)if vc[k_]),W)
		if c1 is not W:
			iv=H(vc[c1],-1,q);pr.append([x*iv%q for x in vc]);pc.append(c1);sl.append(it)
			if C(sl)==n:break
	if C(sl)<n:return AA(res_zero=rz,f0_rank=C(sl),v=W,nonzero=k)
	rv=[rng.randrange(q)for _ in A(n)];cu=[[0]*n for _ in A(dd+1)]
	for (r1,(_,dl,_,fp))in zip(rv,sl):
		for u in A(dl+1):
			for col in A(n):cu[u][col]=(cu[u][col]+r1*fp[u][col])%q
	hv=[0]*D
	for u in A(dd,-1,-1):hv=[(sp(Gn[i],hv)+sp(Z[i],cu[u]))%q for i in A(D)]
	return AA(res_zero=rz,f0_rank=C(sl),v=hv,nonzero=any(hv))
def preconditioned_fallback_check(seed=1,N=24,m_blk=16,n_blk=4):
	q=I;R=5;rng=random.Random(20261204+seed);sc=[]
	for N_ in(16,20,24):
		D=N_+R;Rm=D+7;M=[[0]*N_ for _ in A(Rm)]
		for i in A(N_-R):M[i][i]=7
		for i in A(R):M[N_+i][N_-R+i]=1
		for i in A(D,Rm):
			for j in A(N_):M[i][j]=rng.randrange(q)if rng.randrange(4)==0 else 0
		wt=[rng.randrange(1,q)for _ in A(N_)];ct=[rng.randrange(1,q)for _ in A(R)];vt=wt+ct;Mw=[G(M[i][j]*wt[j]for j in A(N_))%q for i in A(Rm)];S=[[rng.randrange(1,q)for _ in A(R)]for _ in A(Rm)];ic0=H(ct[0],-1,q)
		for i in A(Rm):S[i][0]=(-Mw[i]-G(S[i][k]*ct[k]for k in A(1,R)))*ic0%q
		AG=[M[i]+S[i]for i in A(Rm)];rM,_=v(M,N_,q);rA,kA=v(AG,D,q);dl=[rng.randrange(1,q)for _ in A(Rm)];dr=[rng.randrange(1,q)for _ in A(D)]
		Gs=[[G(AG[k][i]*dl[k]*AG[k][j]for k in A(Rm))%q for j in A(D)]for i in A(D)];Gn=[[dr[i]*Gs[i][j]%q for j in A(D)]for i in A(D)]
		rGs,_=v(Gs,D,q);rGn,_=v(Gn,D,q);rGn2,_=v([[G(Gn[i][k]*Gn[k][j]for k in A(D))%q for j in A(D)]for i in A(D)],D,q)
		_,kT=v([[Gn[j][i]for j in A(D)]for i in A(D)],D,q);u0=kT[0];u0v=G(u0[i]*vt[i]for i in A(D))%q;ke=e(G(Gn[i][j]*vt[j]for j in A(D))%q==0 for i in A(D))
		dd=-(-(D-1)//n_blk);ed=-(-(D-1)//m_blk);Z=[[rng.randrange(1,q)for _ in A(n_blk)]for _ in A(D)];ke2=any(G(u0[i]*Z[i][c]for i in A(D))%q for c in A(n_blk))
		cu=[[G(Gn[i][j]*Z[j][c]for j in A(D))%q for c in A(n_blk)]for i in A(D)];cc=[]
		for _ in A(dd):
			for c in A(n_blk):cc.append([cu[i][c]for i in A(D)])
			cu=[[G(Gn[i][k]*cu[k][c]for k in A(D))%q for c in A(n_blk)]for i in A(D)]
		rc=Ac(cc,q);Xd=[[rng.randrange(1,q)for _ in A(D)]for _ in A(m_blk)];rs=[];cu=[r_[:]for r_ in Xd]
		for _ in A(ed):
			for r_ in cu:rs.append([G(r_[k]*Gn[k][j]for k in A(D))%q for j in A(D)])
			cu=[[G(r_[k]*Gn[k][j]for k in A(D))%q for j in A(D)]for r_ in cu]
		rf=Ac(rs,q);ex=_pm_horner_extract(Gn,Xd,Z,dd,ed,q,rng);hv=ex['v']
		po=bool(ex['res_zero']and ex['f0_rank']==n_blk and ex['nonzero']and e(G(AG[i][j]*hv[j]for j in A(D))%q==0 for i in A(Rm))and e(G(Gn[i][j]*hv[j]for j in A(D))%q==0 for i in A(D))and any(hv[N_:])and e((hv[i]*vt[0]-vt[i]*hv[0])%q==0 for i in A(D)))
		sc.append(AA(N=N_,R_rows=Rm,D=D,rank_M=rM,rank_A=rA,rank_Gsym=rGs,rank_G=rGn,rank_G2=rGn2,u0_vt_nz=u0v!=0,ker_excited=ke2,ctrl_rank=rc,obs_rank=rf,ker_eq=ke,pm_res_zero=ex['res_zero'],f0_rank=ex['f0_rank'],pm_horner_ok=po,ok=rM==N_ and rA==D-1 and C(kA)==1 and rGs==D-1 and rGn==D-1 and rGn2==D-1 and u0v!=0 and ke2 and rc==D-1 and rf==D-1 and ke and po))
	G9=[[i+1 if i==j and i<8 else 0 for j in A(9)]for i in A(9)];X9=[[1 if i==j else 0 for j in A(9)]for i in A(8)];Zb=[[1 if i in(2*c,2*c+1)else 0 for c in A(4)]for i in A(9)];Zg=[r_[:]for r_ in Zb];Zg[8][0]=1
	eb=_pm_horner_extract(G9,X9,Zb,2,1,q,rng);eg=_pm_horner_extract(G9,X9,Zg,2,1,q,rng);d9=bool(eb['res_zero']and eb['f0_rank']==4 and not eb['nonzero']and eg['res_zero']and eg['f0_rank']==4 and eg['nonzero']and eg['v'][8]!=0 and e(eg['v'][i]==0 for i in A(8)))
	ok_=e(x['ok']for x in sc)and d9;return AA(ok=ok_,normal_eq_cauchy_binet_ok=ok_,zero_post_merge_row_deletion=l,dense_xz_zero_hx=l,kernel_bijection_ok=e(x['ker_eq']for x in sc),pm_horner_e2e_ok=e(x['pm_horner_ok']for x in sc)and d9,d9_ker_excitation_ctrl_ok=d9,scales=sc)
def run_hx_1d_kernel_z6(log2U=13,seed=1,m=10,n=8,s_sm=5):A=unplanted_two_sided_5sm_bw_check(seed=seed,m_blk=m,n_blk=n);B=z6_schur_operator_check(log2U=log2U,seed=seed);P_=preconditioned_fallback_check(seed=seed);C=bool(A['ok']and B['ok']and P_['ok']);return AA(checks_ok=C,ok=C,source='unplanted_2sided_5sm_bw_F1187_dlp_plus_z6_schur_plus_normal_eq_cauchy_binet',unplanted_5sm_bw=A,z6_schur_op=B,preconditioned_fallback=P_)
def verify_h5c_omitted_incidence():
	import math as _m,model_bn254_v6 as M,descent_bn254_v6 as D_,v20_lat_b2 as _V
	rho,j0,R=M.rho,54.4/59.,A;_c5=lambda uv,c4=False:(lambda u:G((rho(u-(e+1)/590.)/rho(u))*_m.log((e+1)/e)for e in R(544,590)))(_m.ceil(4.*uv)/4. if c4 else uv)
	ex=[];eok=l
	for Bs in(128,256):
		ps=M._primes_upto(Bs);hp=[p for p in ps if p>Bs**j0];mm={};lp=C(ps)
		def _psi(nv,ix):
			if nv<=0:return 0
			if ix==0 or nv==1:return 1
			if ps[ix-1]>nv:
				lo,hi=0,ix
				while lo<hi:
					md=(lo+hi)>>1
					if ps[md]<=nv:lo=md+1
					else:hi=md
				return _psi(nv,lo)
			k=(nv,ix)
			if k not in mm:mm[k]=_psi(nv,ix-1)+_psi(nv//ps[ix-1],ix)
			return mm[k]
		rs=[]
		for eN in(16,18,20):
			Nv=1<<eN;N2=Nv>>1;tot=_psi(Nv,lp)-_psi(N2,lp);inc=0
			for p in hp:
				pk=p
				while pk<=Nv:inc+=_psi(Nv//pk,lp)-_psi(N2//pk,lp);pk*=p
			u=eN/_m.log2(Bs);ob=inc/tot;pg=_c5(u);rt=ob/pg;rs.append(rt);ex.append(AA(B=Bs,N_bits=eN,u=_r(u,3),smooth_n=tot,obs=_r(ob,5),pred_g1=_r(pg,5),ratio=_r(rt,4)))
		eok&=e(r<1. for r in rs)and rs[0]>rs[1]>rs[2]
	def _rq(c2,p):
		if p==2:return[r for r in(0,1)if(r*r+r+c2)%2==0]
		ds=(1-4*c2)%p
		if ds==0:return[(-pow(2,-1,p))%p]
		sv=_V._sqrt_mod(ds,p)
		if sv<0:return[]
		iv=(p+1)>>1;r1=(-1+sv)*iv%p;r2=(-1-sv)*iv%p;return[r1,r2]if r1!=r2 else[r1]
	def _g2(u,v):
		while l:
			if u[0]*u[0]+u[1]*u[1]>v[0]*v[0]+v[1]*v[1]:u,v=v,u
			mu=int(_r((u[0]*v[0]+u[1]*v[1])/(u[0]*u[0]+u[1]*u[1])))
			if mu==0:return u,v
			v=(v[0]-mu*u[0],v[1]-mu*u[1])
	Bp=600;blo=Bp**j0;psp=M._primes_upto(Bp);Mm=200000;spf=list(R(Mm+1))
	for i in R(2,_m.isqrt(Mm)+1):
		if spf[i]==i:
			for j in R(i*i,Mm+1,i):
				if spf[j]==j:spf[j]=i
	def _fb(nv):
		o=[]
		if nv>Mm:
			for p in psp:
				if p*p>nv:break
				if nv%p==0:
					while nv%p==0:o.append(p);nv//=p
					if nv<=Mm:break
			if nv>Mm:return
		while nv>1:
			p=spf[nv]
			if p>Bp:return
			o.append(p);nv//=p
		return o
	afh={(0,p,r)for p in psp if p>blo for r in _rq(3,p)};agh={(1,p,r)for p in psp if p>blo for r in _rq(5,p)};alo={(s_,p,r)for s_,c2 in((0,3),(1,5))for p in psp if p<=blo for r in _rq(c2,p)};rels=[]
	for b in R(1,19):
		for a in R(-42,43):
			if _m.gcd(a,b)!=1:continue
			ff=_fb(a*a+a*b+3*b*b)
			if ff is _N:continue
			fg=_fb(a*a+a*b+5*b*b)
			if fg is _N:continue
			rels.append({(s_,p,a*pow(b,-1,p)%p if b%p else-1)for s_,fl in((0,ff),(1,fg))for p in fl})
	dg={};aj={}
	for ix,cs in enumerate(rels):
		for c in cs:dg[c]=dg.get(c,0)+1;aj.setdefault(c,[]).append(ix)
	alv=[l]*C(rels);qs=[c for c,d in dg.items()if d==1]
	while qs:
		c=qs.pop()
		if dg.get(c,0)!=1:continue
		for rx in aj[c]:
			if alv[rx]:
				alv[rx]=k
				for c2 in rels[rx]:
					dg[c2]-=1
					if dg[c2]==1:qs.append(c2)
	kp={c for c,d in dg.items()if d>=2};omf=afh-kp;omg=agh-kp;omlo=alo-kp;sql=[];cq=2001;nfq=ngq=0
	while C(sql)<200:
		if M._isp(cq):
			if nfq<100 and(rs:=_rq(3,cq)):sql.append((0,cq,rs[0]));nfq+=1
			elif nfq==100 and ngq<100 and(rs:=_rq(5,cq)):sql.append((1,cq,rs[0]));ngq+=1
		cq+=2
	oml=[];all_=[];mrad=0;uvs=[]
	for sd,q,r in sql:
		u,v=_g2((q,0),(r,1));uvs.append((sd,q,u,v));fd=_N
		for rd in R(1,20):
			for i in R(-rd,rd+1):
				for j in R(-rd,rd+1):
					if max(abs(i),abs(j))!=rd or _m.gcd(i,j)!=1:continue
					a,b=i*u[0]+j*v[0],i*u[1]+j*v[1]
					if b<=0:a,b=-a,-b
					if b==0 or _m.gcd(a,b)!=1:continue
					nf,ng=a*a+a*b+3*b*b,a*a+a*b+5*b*b
					if sd==0:nf//=q
					else:ng//=q
					ff=_fb(nf)
					if ff is _N:continue
					fg=_fb(ng)
					if fg is _N:continue
					bd=k;nom=nal=0
					for s2,fl,om in((0,ff,omf),(1,fg,omg)):
						for p in fl:
							id_=(s2,p,a*pow(b,-1,p)%p if b%p else-1)
							if p<=blo:
								if id_ in omlo:bd=l;break
							else:nal+=1;nom+=id_ in om
						if bd:break
					if not bd:fd=(nom,nal,rd);break
				if fd is not _N:break
			if fd is not _N:break
		if fd is _N:return AA(ok=k,error='sq_no_rel')
		oml.append(fd[0]);all_.append(fd[1]);mrad=max(mrad,fd[2])
	nd=C(oml);ob=G(oml)/nd;se=_m.sqrt(G((x-ob)**2 for x in oml)/(nd-1)/nd);ub=ob+3.*se;oa=G(all_)/nd;pf=pg=0.;lgB=_m.log2(Bp)
	for sd,q,u,v in uvs:
		cs=[(si*mrad*u[0]+sj*mrad*v[0],si*mrad*u[1]+sj*mrad*v[1])for si in(-1,1)for sj in(-1,1)]
		nfm=max(x*x+x*y+3*y*y for x,y in cs);ngm=max(x*x+x*y+5*y*y for x,y in cs)
		if sd==0:nfm//=q
		else:ngm//=q
		pf+=_c5(_m.log2(max(2,nfm))/lgB,l);pg+=_c5(_m.log2(max(2,ngm))/lgB,l)
	pf/=nd;pg/=nd;pg1=pf+pg;pp=pf*(C(omf)/C(afh))+pg*(C(omg)/C(agh));rm=C(rels)-G(alv);gh=bool(getattr(D_,'G_HI_ONE_ON',k))
	sok=nd==200 and rm>0 and C(omf)>0 and C(omg)>0 and ub<=pp<pg1 and oa<pg1
	return AA(ok=eok and sok and gh,g_hi_one_on=gh,exhaustive_6_ok=eok,exhaustive_max_ratio=_r(max(r['ratio']for r in ex),4),exhaustive_regimes=ex,peel_200sq_ok=sok,peel_rels_in=C(rels),peel_rels_alive=G(alv),peel_rows_removed=rm,peel_dedup_canonical_b_gt_0=l,peel_f_hi_omitted=f"{C(omf)}/{C(afh)}",peel_g_hi_omitted=f"{C(omg)}/{C(agh)}",peel_n_descents=nd,peel_max_rad=mrad,obs_omit=_r(ob,4),obs_omit_3se_ub=_r(ub,4),pred_peel=_r(pp,4),pred_g1=_r(pg1,4),obs_omit_over_g1=_r(ob/pg1,4),obs_all=_r(oa,4),obs_all_over_g1=_r(oa/pg1,4))
if __name__=='__main__':
	E=run_hx_1d_kernel_z6();print(json.dumps(E,separators=(',',':')))
	if not E['checks_ok']:raise SystemExit(1)