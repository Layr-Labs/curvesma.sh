F='files'
AD=dict
AQ=list
AE=sorted
w=int
l=True
y=False
e=all
j=None
Q=enumerate
I=pow
G=sum
C=len
A=range
import json,math as AF,random as Ai,sys
from pathlib import Path
B=Path(__file__).resolve().parent
H=B/F if(B/F).is_dir()else B
for D in(str(H),str(B)):
	if D not in sys.path:sys.path.insert(0,D)
import verify_bn254_v6 as s
K=1000033
S=next(A for B in A(2,50)for A in[I(B,(K-1)//6,K)]if(A*A-A+1)%K==0)
def T(v,chi=S,q=K):return(v[0]+v[1]*chi)%q
def v(rows,ncols,q):
	F=ncols;B=[A[:]for A in rows];J=C(B);K=[];D=0
	for E in A(F):
		L=next((A for A in A(D,J)if B[A][E]),j)
		if L is j:continue
		B[D],B[L]=B[L],B[D];T=I(B[D][E],q-2,q);M=[A*T%q for A in B[D]];B[D]=M
		for G in A(J):
			if G!=D and B[G][E]:
				U=B[G][E];P=B[G]
				for H in A(E,F):
					if M[H]:P[H]=(P[H]-U*M[H])%q
		K.append(E);D+=1
		if D==J:break
	V=set(K);W=[A for A in A(F)if A not in V];R=[]
	for N in W:
		O=[0]*F;O[N]=1
		for(S,X)in Q(K):
			if B[S][N]:O[X]=-B[S][N]%q
		R.append(O)
	return D,R
def o(rows,q):
	A=rows
	if not A:return 0
	return v(A,C(A[0]),q)[0]
def J(seed=1,m_blk=10,n_blk=8):
	L=m_blk;J=n_blk;O,B,f=1187,593,534;AG=B*B;n=[3,1,-7,0,1];z=[-1,-6,-2,1];E=5
	def p(c,x,mod):
		A=0
		for B in reversed(c):A=(A*x+B)%mod
		return A
	assert p(n,f,O)==0 and p(z,f,O)==0
	def Aj(a,b,mod_p,q):
		G=mod_p;E=C(G)-1;B=[0]*(C(a)+C(b)-1)
		for(H,I)in Q(a):
			if I:
				for(D,K)in Q(b):B[H+D]=(B[H+D]+I*K)%q
		for F in A(C(B)-1,E-1,-1):
			J=B[F]
			if J:
				for D in A(E):B[F-E+D]=(B[F-E+D]-J*G[D])%q
		return B[:E]
	def BW(base,exp,mod_p,q):
		D=mod_p;F=C(D)-1;E=[1]+[0]*(F-1);A=[A%q for A in base]+[0]*(F-C(base));B=exp
		while B:
			if B&1:E=Aj(E,A,D,q)
			B>>=1
			if B:A=Aj(A,A,D,q)
		return E
	def Ak(c,q):
		for B in A(q):
			if p(c,B,q)==0:
				if G(A*c[A]*I(B,A-1,q)for A in A(1,C(c)))%q==0:return y
		return l
	AR,BX=B*B-1,B-1
	def AH(a,b,poly_lo,eps):A=BW([a%AG,-b%AG],eps,poly_lo,AG);A[0]=(A[0]-1)%AG;assert e(A%B==0 for A in A);return[A//B%B for A in A]
	Al=229;BY=[B for B in A(2,Al+1)if e(B%A for A in A(2,w(B**.5)+1))];A0,A1={},{}
	for T in BY:
		if Ak(n,T):
			for g in A(T):
				if p(n,g,T)==0:A0[T,g]=C(A0)
		if Ak(z,T):
			for g in A(T):
				if p(z,g,T)==0:A1[T,g]=C(A1)
	BZ=AE({A for(A,B)in A0});Ba=AE({A for(A,B)in A1})
	def Am(val,plist):
		A=abs(val)
		if A==0:return
		C={}
		for B in plist:
			if A%B==0:
				D=0
				while A%B==0:A//=B;D+=1
				C[B]=D
				if A==1:return C
		return C if A==1 else j
	def Bb(fb_d,poly_lo):
		F=poly_lo;H=[]
		for(B,J)in fb_d:
			K=w(round(AF.log2(B)*4));H.append((B,J,K));D,E=B*B,J
			while D<=128:L=p(F,E,D);M=G(A*F[A]*I(E,A-1,B)for A in A(1,C(F)))%B;E=(E-L*I(M,-1,B))%D;H.append((D,E,K));D*=B
		return H
	Bc=Bb(A1,z);M=[]
	for F in A(1,500):
		AS,Bd=-w(3.2*F)-10,w(4.2*F)+10;AT=Bd-AS+1;A2=bytearray(AT)
		for(T,g,Be)in Bc:
			Bf=(F*g-AS)%T
			for A3 in A(Bf,AT,T):An=A2[A3]+Be;A2[A3]=An if An<255 else 255
		Bg=0 if F<=20 else max(0,w(12.*AF.log2(F))-20)
		for A3 in A(AT):
			if A2[A3]<Bg:continue
			H=AS+A3
			if H==0 or AF.gcd(abs(H),F)!=1 or(H-F*f)%O==0:continue
			Ao=Am(H*H*H-2*H*H*F-6*H*F*F-F*F*F,Ba)
			if Ao is j:continue
			Ap=Am(H**4-7*H*H*F*F+H*F**3+3*F**4,BZ)
			if Ap is j:continue
			A4={A0[A,H*I(F,-1,A)%A]:B for(A,B)in Ap.items()};AI={A1[A,H*I(F,-1,A)%A]:B for(A,B)in Ao.items()};M.append((H,F,A4,AI))
	A5=C(A0);U=AQ(A(C(M)))
	while l:
		q={}
		for P in U:
			for K in M[P][2]:q[K]=q.get(K,0)+1
			for K in M[P][3]:q[A5+K]=q.get(A5+K,0)+1
		Aq=[A for A in U if e(q[A]>=2 for A in M[A][2])and e(q[A5+A]>=2 for A in M[A][3])]
		if C(Aq)==C(U):break
		U=Aq
	Ar=AE({B for A in U for B in M[A][2]}|{A5+B for A in U for B in M[A][3]});AJ={B:A for(A,B)in Q(Ar)};D=C(Ar);R=C(U);r=Ai.Random(2026+seed);AU=[[r.randrange(B)for A in A(4)]for C in A(3)];Bh=[[r.randrange(B)for A in A(3)]for C in A(2)];h=[[0]*D for A in A(R)];s=[[0]*R for A in A(E)]
	for(N,P)in Q(U):
		H,F,A4,AI=M[P]
		for(K,Y)in A4.items():h[N][AJ[K]]=Y%B
		for(K,Y)in AI.items():h[N][AJ[A5+K]]=-Y%B
		AV=AH(H,F,n,AR);A2=AH(H,F,z,BX)
		for V in A(3):s[V][N]=G(AU[V][A]*AV[A]for A in A(4))%B
		for V in A(2):s[3+V][N]=G(Bh[V][A]*A2[A]for A in A(3))%B
	As,_=v(h,D,B);At=[h[B]+[s[A][B]for A in A(E)]for B in A(R)];Au,Av=v(At,D+E,B);Bi=[h[B]+[s[A][B]for A in A(E-1)]for B in A(R)];_,Aw=v(Bi,D+E-1,B);Ax=[r.randrange(1,B)for A in A(R)];AK=AF.sumprod;Bj=[[h[A][B]for A in A(R)]for B in A(D)]
	def Ay(xv):return[AK(A,xv)%B for A in h]
	def Az(wv):return[AK(A,wv)%B for A in Bj]
	def AW(xv):C=Ay(xv);return Az([Ax[A]*C[A]%B for A in A(R)])
	AX=[[0]*D for A in A(D)]
	for A_ in A(D):
		Bk=AW([1 if A==A_ else 0 for A in A(D)])
		for c in A(D):AX[c][A_]=Bk[c]
	Bl=[[AX[A][B]for A in A(D)]for B in A(D)];B0=o(AX,B);Bm=[Az([Ax[A]*s[C][A]%B for A in A(R)])for C in A(E)];W=-(-D//J)+1+-(-D//(128*J));Y=-(-D//L)+1+-(-D//(128*L));B1=[[r.randrange(B)for A in A(D)]for C in A(J-E)];Bn=Bm+[AW(A)for A in B1];t=[Bn]
	for _ in A(W+Y-1):t.append([AW(A)for A in t[-1]])
	Bo=AQ(t[0][E:])+[B for A in A(1,W+1)for B in t[A]];B2=o(Bo,B);B3=AQ(A(D));r.shuffle(B3);B4=[[]for A in A(L)]
	for(c,Bp)in Q(B3):B4[c%L].append(Bp)
	B5=[[r.randrange(1,B)if A in set(C)else 0 for A in A(D)]for C in B4];B6=[];AY=[A[:]for A in B5]
	for _ in A(Y):B6.extend(AY);AY=[[AK(A,C)%B for C in Bl]for A in AY]
	B7=o(B6,B);B8=[[[AK(B5[D],t[C][A])%B for A in A(J)]for D in A(L)]for C in A(W+Y)];AL=[]
	for N in A(Y):
		for Bq in A(L):
			d=[]
			for X in A(W+1):d.extend(B8[N+X][Bq])
			AL.append(d)
	Br,_=v(AL,(W+1)*J,B);u=W+Y;a=J+L;i=[[[1 if A==B else 0]for A in A(a)]for B in A(a)];Z=[[[0]*u for A in A(L)]for B in A(a)]
	for K in A(u):
		for N in A(L):
			for X in A(J):Z[X][N][K]=B8[K][N][X]%B
	for N in A(L):Z[J+N][N][0]=-1%B
	A6=[0]*J+[1]*L
	for K in A(u):
		for N in A(L):
			AZ=[A for A in A(a)if Z[A][N][K]]
			if not AZ:continue
			b=min(AZ,key=lambda c:(A6[c],c));Bs=I(Z[b][N][K],-1,B)
			for S in AZ:
				if S==b:continue
				B9=Z[S][N][K]*Bs%B
				for P in A(L):
					BA,BB=Z[S][P],Z[b][P]
					for AM in A(K,u):
						if BB[AM]:BA[AM]=(BA[AM]-B9*BB[AM])%B
				for d in A(a):
					A7,Aa=i[S][d],i[b][d]
					if C(A7)<C(Aa):A7.extend([0]*(C(Aa)-C(A7)))
					for(BC,BD)in Q(Aa):
						if BD:A7[BC]=(A7[BC]-B9*BD)%B
			for P in A(L):Z[b][P]=[0]+Z[b][P][:-1]
			for d in A(a):i[b][d]=[0]+i[b][d]
			A6[b]+=1
	BE=e(Z[B][C][D]==0 for B in A(a)for C in A(L)for D in A(u));BF=[A for A in A(a)if A6[A]<=W];A8=[];x=[];Ab=l
	for S in BF:
		A9=A6[S];BG=[i[S][A][A9]if A9<C(i[S][A])else 0 for A in A(E)]
		if o(A8+[BG],B)>C(A8):
			A8.append(BG);x.append(S)
			if C(x)==E:break
	Ac=[];k=j;AN=0
	if C(x)==E:
		for(AO,S)in Q(x):
			A9=A6[S];AA=[0]*((W+1)*J)
			for X in A(A9+1):
				BH=A9-X
				for BI in A(J):BJ=i[S][BI];AA[X*J+BI]=BJ[BH]if BH<C(BJ)else 0
			if not e(G(D[A]*AA[A]for A in A(C(AA)))%B==0 for D in AL):Ab=y
			AB=[0]*D
			for V in A(J-E):
				AC=AA[E+V]
				if AC:
					Bt=B1[V]
					for m in A(D):AB[m]=(AB[m]+AC*Bt[m])%B
			for X in A(1,W+1):
				Bu=AA[X*J:(X+1)*J];Bv=t[X-1]
				for V in A(J):
					AC=Bu[V]
					if AC:
						Bw=Bv[V]
						for m in A(D):AB[m]=(AB[m]+AC*Bw[m])%B
			Ac.append(AB)
		BK=[[0]*E for A in A(R)]
		for AO in A(E):
			Bx=Ay(Ac[AO])
			for c in A(R):BK[c][AO]=(Bx[c]+G(s[A][c]*A8[AO][A]for A in A(E)))%B
		AN,BL=v(BK,E,B)
		if AN==E-1 and C(BL)==1:
			BM=BL[0];BN=[G(Ac[A][C]*BM[A]for A in A(E))%B for C in A(D)];BO=[G(A8[A][C]*BM[A]for A in A(E))%B for C in A(E)]
			if e(G(At[C][A]*(BN[A]if A<D else BO[A-D])for A in A(D+E))%B==0 for C in A(R)):k=BN+BO
	BP=y;BQ=[];BR={};BS=0
	if k is not j:
		BT=k[:D];By=next(A for A in A(2,O)if I(A,B,O)==1);Bz={I(By,A,O):A for A in A(B)};B_=I(2,-1,B);AP=set()
		for P in U:
			H,F,A4,AI=M[P];C0=I((H-F*f)%O,2,O);BU=Bz[C0]*B_%B
			if BU==0:continue
			BS+=1;AV=AH(H,F,n,AR);C1=(G(B*BT[AJ[A]]for(A,B)in A4.items())+G(k[D+B]*G(AU[B][A]*AV[A]for A in A(4))for B in A(3)))%B;AP.add(C1*I(BU,-1,B)%B)
		BQ=AE(AP)
		def BV(ri):C,E,F,I=M[ri];H=AH(C,E,n,AR);return(G(B*BT[AJ[A]]for(A,B)in F.items())+G(k[D+B]*G(AU[B][A]*H[A]for A in A(4))for B in A(3)))%B
		Ad,Ae=U[0],U[1];Af=I((M[Ad][0]-M[Ad][1]*f)%O,2,O);Ag=I((M[Ae][0]-M[Ae][1]*f)%O,2,O);Ah=BV(Ae)*I(BV(Ad),-1,B)%B;BP=C(AP)==1 and 0 not in AP and I(Af,Ah,O)==Ag;BR=AD(g=Af,z=Ag,recovered_x=Ah,g_pow_x_eq_z=I(Af,Ah,O)==Ag)
	C2=As==D and Au==D+E-1 and B0==D and C(Av)==1 and C(Aw)==0 and B2==D and B7==D and BE and Ab and C(x)==E and AN==E-1 and k is not j and BP;return AD(ok=C2,planted=y,mode='cauchy_binet_gram_bw',dropped_rows=0,p=O,r=B,m_root=f,s_sm=E,B=Al,raw_rels=C(M),purged_rels=R,N=D,m_blk=L,n_blk=J,d=W,e=Y,rank_M=As,rank_A_rect=Au,rank_M_gram=B0,ker_dim_5sm=C(Av),neg_ctrl_4sm_ker_dim=C(Aw),rank_Cd=B2,rank_Oe=B7,hankel_shape=[C(AL),(W+1)*J],hankel_rank=Br,sigma_basis_order=u,sigma_basis_dim=a,sigma_basis_residual_zero=BE,sigma_basis_retained_cols=C(BF),sigma_basis_indep_sm_cols=C(x),sigma_basis_all_hf_zero=Ab,rank_R_residual=AN,hankel_recovered=k is not j,dlp_checked_rels=BS,dlp_all_purged_ratios=BQ,dlp_live_check=BR)
def L(log2U=15,seed=901):
	B,L=K,S;assert(L*L-L+1)%B==0 and(I(L,3,B)+1)%B==0;U=s.verify_live_filtsim_z6(log2U=log2U,seed=seed,W_target=20,check_kernel=y,export_hx=l,texc_abs=40,exc_override=.42);O=U['hx_export'];c=O['rec_order'];J={B:A for(A,B)in Q(c)};d=O['live_col_set'];f={B:A for(A,B)in Q(d)};P,D=C(c),C(d);g=O['live_rows_full'];E=C(g);V=[]
	for(h,(t,u,W))in Q(O['recorded_pivots']):
		assert J[t]==h;v=-I(T(u),-1,B)%B;M,N=[],[]
		for(F,X)in W:
			H=T(X)
			if not H:continue
			if F in J:assert J[F]<h;M.append((J[F],H))
			else:N.append((f[F],H))
		V.append((v,M,N))
	Y=[]
	for W in g:
		M,N=[],[]
		for(F,X)in W:
			H=T(X)
			if not H:continue
			if F in J:M.append((J[F],H))
			else:N.append((f[F],H))
		Y.append((M,N))
	def i(xl):
		A=[0]*P
		for(C,(D,E,F))in Q(V):A[C]=D*((G(C*A[B]for(B,C)in E)+G(B*xl[A]for(A,B)in F))%B)%B
		return[(G(C*A[B]for(B,C)in C)+G(B*xl[A]for(A,B)in D))%B for(C,D)in Y]
	def j(wl):
		F=[0]*P;G=[0]*D
		for(K,(L,M))in Q(Y):
			H=wl[K]
			for(C,E)in L:F[C]=(F[C]+H*E)%B
			for(C,E)in M:G[C]=(G[C]+H*E)%B
		for I in A(P-1,-1,-1):
			N,O,R=V[I];J=F[I]*N%B
			for(C,E)in O:F[C]=(F[C]+J*E)%B
			for(C,E)in R:G[C]=(G[C]+J*E)%B
		return G
	R=[i([1 if A==B else 0 for A in A(D)])for B in A(D)];Z=Ai.Random(seed*7919+31);k=[Z.randrange(B)for A in A(D)];m=[Z.randrange(B)for A in A(E)];n=i(k)==[G(R[A][C]*k[A]for A in A(D))%B for C in A(E)];p=j(m)==[G(R[C][A]*m[A]for A in A(E))%B for C in A(D)];w=[Z.randrange(1,B)for A in A(E)];a=[j([w[A]*R[C][A]%B for A in A(E)])for C in A(D)];q=e(a[B][C]==a[C][B]for B in A(D)for C in A(D));x=[[R[A][B]for A in A(D)]for B in A(E)];r=o(x,B);b=o(a,B);z=n and p and q and E>D>0 and r==D and b==D;return AD(ok=z,Q=B,chi=L,filt_N_sw=U['N_sw'],filt_N_l=U['N_l'],filt_N_rec=P,l_rec_strict_lower_tri=l,prod_eq_schur=n,adj_eq_schur_T=p,gram_symmetric=q,live_cols=D,live_rows=E,rank_M_prod=r,rank_M_gram=b,cauchy_binet_full_rank_ok=b==D)
def run_hx_1d_kernel_z6(log2U=15,seed=901,m=10,n=8,s_sm=5):A=J(seed=seed,m_blk=m,n_blk=n);B=L(log2U=log2U,seed=seed);C=bool(A['ok']and B['ok']);return AD(checks_ok=C,ok=C,source='unplanted_2sided_5sm_cauchy_binet_gram_bw_F1187_dlp_plus_z6_schur_adj',unplanted_5sm_bw=A,z6_schur_op=B)
if __name__=='__main__':
	E=run_hx_1d_kernel_z6();print(json.dumps(E,separators=(',',':')))
	if not E['checks_ok']:raise SystemExit(1)