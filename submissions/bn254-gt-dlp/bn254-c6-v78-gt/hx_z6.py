F='files'
AA=dict
A9=list
A8=sorted
w=int
l=True
k=False
e=all
W=None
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
	F=ncols;B=[A[:]for A in rows];J=C(B);K=[];D=0
	for E in A(F):
		L=next((A for A in A(D,J)if B[A][E]),W)
		if L is W:continue
		B[D],B[L]=B[L],B[D];S=H(B[D][E],q-2,q);M=[A*S%q for A in B[D]];B[D]=M
		for G in A(J):
			if G!=D and B[G][E]:
				T=B[G][E];P=B[G]
				for I in A(E,F):
					if M[I]:P[I]=(P[I]-T*M[I])%q
		K.append(E);D+=1
		if D==J:break
	V=set(K);X=[A for A in A(F)if A not in V];Q=[]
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
	L=m_blk;J=n_blk;O,B,g=1187,593,534;AF=B*B;o=[3,1,-7,0,1];y=[-1,-6,-2,1];E=5
	def p(c,x,mod):
		A=0
		for B in reversed(c):A=(A*x+B)%mod
		return A
	assert p(o,g,O)==0 and p(y,g,O)==0
	def Ah(a,b,mod_p,q):
		G=mod_p;E=C(G)-1;B=[0]*(C(a)+C(b)-1)
		for(H,I)in U(a):
			if I:
				for(D,K)in U(b):B[H+D]=(B[H+D]+I*K)%q
		for F in A(C(B)-1,E-1,-1):
			J=B[F]
			if J:
				for D in A(E):B[F-E+D]=(B[F-E+D]-J*G[D])%q
		return B[:E]
	def BU(base,exp,mod_p,q):
		D=mod_p;F=C(D)-1;E=[1]+[0]*(F-1);A=[A%q for A in base]+[0]*(F-C(base));B=exp
		while B:
			if B&1:E=Ah(E,A,D,q)
			B>>=1
			if B:A=Ah(A,A,D,q)
		return E
	def Ai(c,q):
		for B in A(q):
			if p(c,B,q)==0:
				if G(A*c[A]*H(B,A-1,q)for A in A(1,C(c)))%q==0:return k
		return l
	AP,BV=B*B-1,B-1
	def AG(a,b,poly_lo,eps):A=BU([a%AF,-b%AF],eps,poly_lo,AF);A[0]=(A[0]-1)%AF;assert e(A%B==0 for A in A);return[A//B%B for A in A]
	Aj=229;BW=[B for B in A(2,Aj+1)if e(B%A for A in A(2,w(B**.5)+1))];z,A0={},{}
	for S in BW:
		if Ai(o,S):
			for h in A(S):
				if p(o,h,S)==0:z[S,h]=C(z)
		if Ai(y,S):
			for h in A(S):
				if p(y,h,S)==0:A0[S,h]=C(A0)
	BX=A8({A for(A,B)in z});BY=A8({A for(A,B)in A0})
	def Ak(val,plist):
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
	def BZ(fb_d,poly_lo):
		F=poly_lo;I=[]
		for(B,J)in fb_d:
			K=w(round(AM.log2(B)*4));I.append((B,J,K));D,E=B*B,J
			while D<=128:L=p(F,E,D);M=G(A*F[A]*H(E,A-1,B)for A in A(1,C(F)))%B;E=(E-L*H(M,-1,B))%D;I.append((D,E,K));D*=B
		return I
	Ba=BZ(A0,y);M=[]
	for F in A(1,500):
		AQ,Bb=-w(3.2*F)-10,w(4.2*F)+10;AR=Bb-AQ+1;A1=bytearray(AR)
		for(S,h,Bc)in Ba:
			Bd=(F*h-AQ)%S
			for A2 in A(Bd,AR,S):Al=A1[A2]+Bc;A1[A2]=Al if Al<255 else 255
		Be=0 if F<=20 else max(0,w(12.*AM.log2(F))-20)
		for A2 in A(AR):
			if A1[A2]<Be:continue
			I=AQ+A2
			if I==0 or AM.gcd(abs(I),F)!=1 or(I-F*g)%O==0:continue
			Am=Ak(I*I*I-2*I*I*F-6*I*F*F-F*F*F,BY)
			if Am is W:continue
			An=Ak(I**4-7*I*I*F*F+I*F**3+3*F**4,BX)
			if An is W:continue
			A3={z[A,I*H(F,-1,A)%A]:B for(A,B)in An.items()};AH={A0[A,I*H(F,-1,A)%A]:B for(A,B)in Am.items()};M.append((I,F,A3,AH))
	A4=C(z);T=A9(A(C(M)))
	while l:
		q={}
		for Q in T:
			for K in M[Q][2]:q[K]=q.get(K,0)+1
			for K in M[Q][3]:q[A4+K]=q.get(A4+K,0)+1
		Ao=[A for A in T if e(q[A]>=2 for A in M[A][2])and e(q[A4+A]>=2 for A in M[A][3])]
		if C(Ao)==C(T):break
		T=Ao
	Ap=A8({B for A in T for B in M[A][2]}|{A4+B for A in T for B in M[A][3]});AI={B:A for(A,B)in U(Ap)};D=C(Ap);P=C(T);r=random.Random(2026+seed);AS=[[r.randrange(B)for A in A(4)]for C in A(3)];Bf=[[r.randrange(B)for A in A(3)]for C in A(2)];i=[[0]*D for A in A(P)];s=[[0]*P for A in A(E)]
	for(N,Q)in U(T):
		I,F,A3,AH=M[Q]
		for(K,Z)in A3.items():i[N][AI[K]]=Z%B
		for(K,Z)in AH.items():i[N][AI[A4+K]]=-Z%B
		AT=AG(I,F,o,AP);A1=AG(I,F,y,BV)
		for V in A(3):s[V][N]=G(AS[V][A]*AT[A]for A in A(4))%B
		for V in A(2):s[3+V][N]=G(Bf[V][A]*A1[A]for A in A(3))%B
	Aq,_=v(i,D,B);Ar=[i[B]+[s[A][B]for A in A(E)]for B in A(P)];As,At=v(Ar,D+E,B);Bg=[i[B]+[s[A][B]for A in A(E-1)]for B in A(P)];_,Au=v(Bg,D+E-1,B);Av=[r.randrange(1,B)for A in A(P)]
	_sp=AM.sumprod;_iT=[[i[r_][c_]for r_ in A(P)]for c_ in A(D)]
	def Aw(xv):return[_sp(row,xv)%B for row in i]
	def Ax(wv):return[_sp(col,wv)%B for col in _iT]
	def AU(xv):C=Aw(xv);return Ax([Av[A]*C[A]%B for A in A(P)])
	AV=[[0]*D for A in A(D)]
	for Ay in A(D):
		Bh=AU([1 if A==Ay else 0 for A in A(D)])
		for d in A(D):AV[d][Ay]=Bh[d]
	_AVT=[[AV[r_][c_]for r_ in A(D)]for c_ in A(D)]
	Az=Ac(AV,B);Bi=[Ax([Av[A]*s[C][A]%B for A in A(P)])for C in A(E)];X=-(-D//J)+1+-(-D//(128*J));Z=-(-D//L)+1+-(-D//(128*L));A_=[[r.randrange(B)for A in A(D)]for C in A(J-E)];Bj=Bi+[AU(A)for A in A_];t=[Bj]
	for _ in A(X+Z-1):t.append([AU(A)for A in t[-1]])
	Bk=A9(t[0][E:])+[B for A in A(1,X+1)for B in t[A]];B0=Ac(Bk,B);B1=A9(A(D));r.shuffle(B1);B2=[[]for A in A(L)]
	for(d,Bl)in U(B1):B2[d%L].append(Bl)
	B3=[[r.randrange(1,B)if A in set(C)else 0 for A in A(D)]for C in B2];B4=[];AW=[A[:]for A in B3]
	for _ in A(Z):B4.extend(AW);AW=[[_sp(C,col)%B for col in _AVT]for C in AW]
	B5=Ac(B4,B);B6=[[[_sp(B3[E],t[C][F])%B for F in A(J)]for E in A(L)]for C in A(X+Z)];AJ=[]
	for N in A(Z):
		for Bm in A(L):
			f=[]
			for Y in A(X+1):f.extend(B6[N+Y][Bm])
			AJ.append(f)
	Bn,_=v(AJ,(X+1)*J,B);u=X+Z;b=J+L;j=[[[1 if A==B else 0]for A in A(b)]for B in A(b)];a=[[[0]*u for A in A(L)]for B in A(b)]
	for K in A(u):
		for N in A(L):
			for Y in A(J):a[Y][N][K]=B6[K][N][Y]%B
	for N in A(L):a[J+N][N][0]=-1%B
	A5=[0]*J+[1]*L
	for K in A(u):
		for N in A(L):
			AX=[A for A in A(b)if a[A][N][K]]
			if not AX:continue
			c=min(AX,key=lambda c:(A5[c],c));Bo=H(a[c][N][K],-1,B)
			for R in AX:
				if R==c:continue
				B7=a[R][N][K]*Bo%B
				for Q in A(L):
					B8,B9=a[R][Q],a[c][Q]
					for AK in A(K,u):
						if B9[AK]:B8[AK]=(B8[AK]-B7*B9[AK])%B
				for f in A(b):
					A6,AY=j[R][f],j[c][f]
					if C(A6)<C(AY):A6.extend([0]*(C(AY)-C(A6)))
					for(BA,BB)in U(AY):
						if BB:A6[BA]=(A6[BA]-B7*BB)%B
			for Q in A(L):a[c][Q]=[0]+a[c][Q][:-1]
			for f in A(b):j[c][f]=[0]+j[c][f]
			A5[c]+=1
	BC=e(a[B][C][D]==0 for B in A(b)for C in A(L)for D in A(u));BD=[A for A in A(b)if A5[A]<=X];A7=[];x=[];AZ=l
	for R in BD:
		AB=A5[R];BE=[j[R][A][AB]if AB<C(j[R][A])else 0 for A in A(E)]
		if Ac(A7+[BE],B)>C(A7):
			A7.append(BE);x.append(R)
			if C(x)==E:break
	Aa=[];m=W;AL=0
	if C(x)==E:
		for(AN,R)in U(x):
			AB=A5[R];AC=[0]*((X+1)*J)
			for Y in A(AB+1):
				BF=AB-Y
				for BG in A(J):BH=j[R][BG];AC[Y*J+BG]=BH[BF]if BF<C(BH)else 0
			if not e(G(D[A]*AC[A]for A in A(C(AC)))%B==0 for D in AJ):AZ=k
			AD=[0]*D
			for V in A(J-E):
				AE=AC[E+V]
				if AE:
					Bp=A_[V]
					for n in A(D):AD[n]=(AD[n]+AE*Bp[n])%B
			for Y in A(1,X+1):
				Bq=AC[Y*J:(Y+1)*J];Br=t[Y-1]
				for V in A(J):
					AE=Bq[V]
					if AE:
						Bs=Br[V]
						for n in A(D):AD[n]=(AD[n]+AE*Bs[n])%B
			Aa.append(AD)
		BI=[[0]*E for A in A(P)]
		for AN in A(E):
			Bt=Aw(Aa[AN])
			for d in A(P):BI[d][AN]=(Bt[d]+G(s[A][d]*A7[AN][A]for A in A(E)))%B
		AL,BJ=v(BI,E,B)
		if AL==E-1 and C(BJ)==1:
			BK=BJ[0];BL=[G(Aa[A][C]*BK[A]for A in A(E))%B for C in A(D)];BM=[G(A7[A][C]*BK[A]for A in A(E))%B for C in A(E)]
			if e(G(Ar[C][A]*(BL[A]if A<D else BM[A-D])for A in A(D+E))%B==0 for C in A(P)):m=BL+BM
	BN=k;BO=[];BP={};BQ=0
	if m is not W:
		BR=m[:D];Bu=next(A for A in A(2,O)if H(A,B,O)==1);Bv={H(Bu,A,O):A for A in A(B)};Bw=H(2,-1,B);AO=set()
		for Q in T:
			I,F,A3,AH=M[Q];Bx=H((I-F*g)%O,2,O);BS=Bv[Bx]*Bw%B
			if BS==0:continue
			BQ+=1;AT=AG(I,F,o,AP);By=(G(B*BR[AI[A]]for(A,B)in A3.items())+G(m[D+B]*G(AS[B][A]*AT[A]for A in A(4))for B in A(3)))%B;AO.add(By*H(BS,-1,B)%B)
		BO=A8(AO)
		def BT(ri):C,E,F,I=M[ri];H=AG(C,E,o,AP);return(G(B*BR[AI[A]]for(A,B)in F.items())+G(m[D+B]*G(AS[B][A]*H[A]for A in A(4))for B in A(3)))%B
		Ab,Ad=T[0],T[1];Ae=H((M[Ab][0]-M[Ab][1]*g)%O,2,O);Af=H((M[Ad][0]-M[Ad][1]*g)%O,2,O);Ag=BT(Ad)*H(BT(Ab),-1,B)%B;BN=C(AO)==1 and 0 not in AO and H(Ae,Ag,O)==Af;BP=AA(g=Ae,z=Af,recovered_x=Ag,g_pow_x_eq_z=H(Ae,Ag,O)==Af)
	Bz=Aq==D and As==D+E-1 and Az==D and C(At)==1 and C(Au)==0 and B0==D and B5==D and BC and AZ and C(x)==E and AL==E-1 and m is not W and BN;return AA(ok=Bz,planted=k,mode='cauchy_binet_gram_bw',dropped_rows=0,p=O,r=B,m_root=g,s_sm=E,B=Aj,raw_rels=C(M),purged_rels=P,N=D,m_blk=L,n_blk=J,d=X,e=Z,rank_M=Aq,rank_A_rect=As,rank_M_gram=Az,ker_dim_5sm=C(At),neg_ctrl_4sm_ker_dim=C(Au),rank_Cd=B0,rank_Oe=B5,hankel_shape=[C(AJ),(X+1)*J],hankel_rank=Bn,sigma_basis_order=u,sigma_basis_dim=b,sigma_basis_residual_zero=BC,sigma_basis_retained_cols=C(BD),sigma_basis_indep_sm_cols=C(x),sigma_basis_all_hf_zero=AZ,rank_R_residual=AL,hankel_recovered=m is not W,dlp_checked_rels=BQ,dlp_all_purged_ratios=BO,dlp_live_check=BP)
def z6_schur_operator_check(log2U=15,seed=901):
	B,L=I,S;assert(L*L-L+1)%B==0 and(H(L,3,B)+1)%B==0;T=V.verify_live_filtsim_z6(log2U=log2U,seed=seed,W_target=20,check_kernel=k,export_hx=l,texc_abs=40,exc_override=.36);P=T['hx_export'];d=P['rec_order'];K={B:A for(A,B)in U(d)};f=P['live_col_set'];g={B:A for(A,B)in U(f)};Q,D=C(d),C(f);h=P['live_rows_full'];E=C(h);W=[]
	for(i,(t,u,X))in U(P['recorded_pivots']):
		assert K[t]==i;v=-H(O(u),-1,B)%B;M,N=[],[]
		for(F,Y)in X:
			J=O(Y)
			if not J:continue
			if F in K:assert K[F]<i;M.append((K[F],J))
			else:N.append((g[F],J))
		W.append((v,M,N))
	Z=[]
	for X in h:
		M,N=[],[]
		for(F,Y)in X:
			J=O(Y)
			if not J:continue
			if F in K:M.append((K[F],J))
			else:N.append((g[F],J))
		Z.append((M,N))
	def j(xl):
		A=[0]*Q
		for(C,(D,E,F))in U(W):A[C]=D*((G(C*A[B]for(B,C)in E)+G(B*xl[A]for(A,B)in F))%B)%B
		return[(G(C*A[B]for(B,C)in C)+G(B*xl[A]for(A,B)in D))%B for(C,D)in Z]
	def m(wl):
		F=[0]*Q;G=[0]*D
		for(K,(L,M))in U(Z):
			H=wl[K]
			for(C,E)in L:F[C]=(F[C]+H*E)%B
			for(C,E)in M:G[C]=(G[C]+H*E)%B
		for I in A(Q-1,-1,-1):
			N,O,P=W[I];J=F[I]*N%B
			for(C,E)in O:F[C]=(F[C]+J*E)%B
			for(C,E)in P:G[C]=(G[C]+J*E)%B
		return G
	R=[j([1 if A==B else 0 for A in A(D)])for B in A(D)];a=random.Random(seed*7919+31);n=[a.randrange(B)for A in A(D)];o=[a.randrange(B)for A in A(E)];p=j(n)==[G(R[A][C]*n[A]for A in A(D))%B for C in A(E)];q=m(o)==[G(R[C][A]*o[A]for A in A(E))%B for C in A(D)];w=[a.randrange(1,B)for A in A(E)];b=[m([w[A]*R[C][A]%B for A in A(E)])for C in A(D)];r=e(b[B][C]==b[C][B]for B in A(D)for C in A(D));x=[[R[A][B]for A in A(D)]for B in A(E)];s=Ac(x,B);c=Ac(b,B);y=p and q and r and E>D>0 and s==D and c==D;return AA(ok=y,Q=B,chi=L,filt_N_sw=T['N_sw'],filt_N_l=T['N_l'],filt_N_rec=Q,l_rec_strict_lower_tri=l,prod_eq_schur=p,adj_eq_schur_T=q,gram_symmetric=r,live_cols=D,live_rows=E,rank_M_prod=s,rank_M_gram=c,cauchy_binet_full_rank_ok=c==D)
def run_hx_1d_kernel_z6(log2U=15,seed=901,m=10,n=8,s_sm=5):A=unplanted_two_sided_5sm_bw_check(seed=seed,m_blk=m,n_blk=n);B=z6_schur_operator_check(log2U=log2U,seed=seed);C=bool(A['ok']and B['ok']);return AA(checks_ok=C,ok=C,source='unplanted_2sided_5sm_cauchy_binet_gram_bw_F1187_dlp_plus_z6_schur_adj',unplanted_5sm_bw=A,z6_schur_op=B)
if __name__=='__main__':
	E=run_hx_1d_kernel_z6();print(json.dumps(E,separators=(',',':')))
	if not E['checks_ok']:raise SystemExit(1)