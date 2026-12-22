o='t3p';O='t2';A5='NF3';q='overall_b';AM='rows_slow';AH='rows_fast';AI='pair_init';AN='accounting';AO='bound_ok';AL='glue_executed';AQ='fallback';AR='nodes_with_N_lt_E';AT='kernel_gate';AP='caught';AV='build_mean';AW='excess_mean';AS='pt_mb_build';AX='pt_m3x_build';AU='pt_wheel_static';Aa='CHK_K1';Ab='pt_e3_build';Ac='pt_p2_build';AY='pt_rec_build';AZ='pt_orbit_build';Ad='.Lpp_rt';Ae='old_price_mismatch';AE='cert_ops';A1='cert';A6='EBITS';A3='ret';A7='global_init';AA='pt_tb_build';AD='empty_init';AF='orbit_check';A8='pt_build_dir';A9='pt_bms_build';AG='row_ok';AB='row_check';AC='excess_ok';AJ='isqrt';A0='cmp';z=isinstance;AK=sorted;w='entry_m2';v='entry';u='PBITS';k='build_dir';s='gate_fail';r='NF';y='stress';p='div';A2='mul';n='neg';m='_x';l='p_lat';t=all;A4=int;h='entry_m0';g='entry_m1';d='shift';f='bands';e='overall';c=abs;b=min;a='entry_go';W='bound';S=enumerate;T=zip;R='add';V='pin_regs';L='ok';K=1.;U='orbit_build';Q=None;J=bool;A=.0;G=max;F=range;E=sum;D=len;C=dict;B=round;import random,lzma,base64;from math import isqrt,log,log2,exp,sqrt,erfc,ceil;import v20_lat_b2 as I,pt_verify as P;Z=3.78
def Af(st,dr):return Ag(st,[[(A*B,A)for(A,B)in A]for A in dr])
def Ag(st,dr):
	I=G=A;J=[]
	for((P,Q),F)in T(st,dr):B=D(F);C=P*(B-K)/(Q-K);J.append(C);I+=C*E(A for(A,B)in F)/B;G+=C*E(A for(B,A)in F)/B
	if G<=0:return A,A
	L=I/G;M=A
	for(C,F)in T(J,dr):B=D(F);N=[A-L*B for(A,B)in F];H=E(N)/B;O=C*C/(B-2.);M+=(C*C+O)*(E((A-H)**2 for A in N)/(B-1)/B)+O*H*H
	return L,sqrt(M)/G
def N(p):return A4((log2(p)-I.M.OP[l])//1.5)
def Ao(O,rg):
	D=[0]*12;G=1<<38;J=A
	for H in F(11,2,-1):
		B=P.OL(O,D,H,G)
		if not B:return
		I=[(A+K)**((H-3)/2.)for(B,A)in B];L=E(I);N=rg.random()*L;M=A;C=0
		for(C,Q)in S(I):
			M+=Q
			if N<M:break
		J+=log(I[C]/L);D[H]=B[C][0];G=B[C][1]
	return P.KJ(O,D,G),J
def Ap(O,x):
	C,A,Z=O['d'],O['lam'],O['T'];D,G,B=C[1],C[2],C[3];H=(P.Fr(Z)-E(P.Fr((C[B+1]*x[B]+E(A[C][B]*x[C]for C in F(B+1,12)))**2,C[B]*C[B+1])for B in F(3,12)))*(D*G*B)//1
	if H<0:return 0,0,0
	H=A4(H);I=E(A[B][2]*x[B]for B in F(3,12));M=isqrt(H//D);N=Q=R=0
	for J in F(-((I+M)//B),(M-I)//B+1):
		K=H-(B*J+I)**2*D
		if K<0:continue
		L=A[2][1]*J+E(A[B][1]*x[B]for B in F(3,12));S=isqrt(K//B);T=0
		for U in F(-((L+S)//G),(S-L)//G+1):
			V=K-(G*U+L)**2*B
			if V<0:continue
			W=A[1][0]*U+A[2][0]*J+E(A[B][0]*x[B]for B in F(3,12));X=isqrt(V//(G*B));Y=(X-W)//D+1+(W+X)//D
			if Y>0:N+=Y;Q+=1;T=1
		R+=T
	return N,Q,R
def Ar(O,nd,kv):
	A=P.JT(O,nd);B=C=0
	for(H,I,J,K,F)in A:C+=G(1,D(P.Ke(F,kv)));B+=E(B-A+1 for(C,A,B)in F)
	return D(A),C,B
def As(o,n,seed,kv):
	D=P.Lp(o,0);L=random.Random(seed);B=[A]*6;G=H=0
	for T in F(n):
		I=Ao(D,L)
		if I is Q:continue
		J,M=I;E,N,O=Ap(D,J['x']);R,S,K=Ar(D,J,kv);C=exp(-M)/n;G+=1;H+=K<E;B[0]+=C*S;B[1]+=C*N;B[2]+=C*R;B[3]+=C*O;B[4]+=C*(K-E);B[5]+=C*E
	return B,G,H
x=('rows','PT_ROWS',K),('cands','PT_CANDS',K),('extra','PT_EXTRA',A)
def Aq(st,orbs,hb,kv,n=6):
	V='B';W='A';s=[(A,B)for(A,B,C)in st];K=[];a=c=0;t=I.M.C_LAT_APPLY;u=P.PT_SPLIT
	for(d,g)in S(orbs):L,M=divmod(d,I.Oz);O,X=st[L][2][M][0],st[L][2][M][1];assert O==g[0];Q,v,w=As(g,n,hb*10007+d*31+1,kv);a+=v;c+=w;K.append((N(O),O>=u,Q,(X,X,X*((8.+I.LQ if O>=I.EMIT8_P_MIN else 9.015)+t))))
	G=C(nodes=a,nodes_with_N_lt_E=c,z=Z,bands={},overall={},overall_b={},zero_total_draws=E(1 for(B,C,A,B)in K if b(A[1],A[3],A[5])<=0));y=AK({A for(A,B,C,B)in K})
	for(R,(J,A1,A2))in S(x):
		for H in(W,V)+tuple(y):
			h=[];i=0
			for L in F(D(st)):
				j=[]
				for M in F(I.Oz):z,k,Q,o=K[L*I.Oz+M];A0,p=Q[2*R],Q[2*R+1];r=not k if H==W else k if H==V else z==H;j.append((o[R]*A0,o[R]*p)if r else(A,A));i+=r and p>0
				h.append(j)
			T,U=Ag(s,h);Y=C(n=i,mean=B(T,5),se=B(U,5),bound=B(T+Z*U,5))
			if H==W:G[e][J]=Y;G[e][J][m]=T,U
			elif H==V:G[q][J]=Y;G[q][J][m]=T,U
			else:G[f].setdefault(B(I.M.OP[l]+1.5*H,1),{})[J]=Y
	return G
def Ah(pop,H=Q,Hb=Q):
	H=H or I.HT_NEW;Hb=Hb or I.Nw;A={};F={}
	for(D,E,Q)in x:M,N=pop[e][D][m];G=M+Z*N;A[D]=C(declared=H[E],bound=B(G,5),ok=J(H[E]>=G));O,P=pop[q][D][m];K=O+Z*P;F[D]=C(declared=Hb[E],bound=B(K,5),ok=J(Hb[E]>=K))
	A['tier_b']=F;return t(A[B][L]and F[B][L]for(B,C,D)in x),A
At=1.25
def Ai(v):return G(1,c(v).bit_length()+63>>6)
def j(op,x,y):
	A,B=Ai(x),Ai(y)
	if op in(R,n,A0,d):return 4*G(A,B)+(3 if op==n else 2)
	if op==A2:return 8*A*B+4*(A+B)+4
	if op==p:return 6*A+8 if B==1 else(A-B+1)*(12*B+14)+4*(A+B)+8 if A>=B else 6
	C=(A+1)//2;return 4*C+8+(ceil(log2(64*C))+1)*(j(p,x,1<<64*C-1)+j(R,x,x)+j(d,x,0)+j(A0,x,x))
class H:
	__slots__='v',;T={}
	def __init__(A,v):A.v=v
def M(op,f):
	A=op
	def B(a,b,rev=0):
		B=a.v if z(a,H)else a;C=b.v if z(b,H)else b
		if rev:B,C=C,B
		if not(A==R and(type(b)is A4 and b==0 or type(a)is A4 and a==0)):H.T[A]=H.T.get(A,0)+j(A,B,C if A!=d else 0)
		return f(B,C)
	return B
def X(op,f,res):A=M(op,f);return lambda a,b:res(A(a,b))
Y=lambda r:H(r);H.__add__=X(R,lambda x,y:x+y,Y);H.__radd__=lambda a,b:H(M(R,lambda x,y:x+y)(a,b,1))if 0 else H(M(R,lambda x,y:y+x)(a,b));H.__sub__=X(R,lambda x,y:x-y,Y);H.__rsub__=lambda a,b:H(M(R,lambda x,y:y-x)(a,b));H.__mul__=X(A2,lambda x,y:x*y,Y);H.__rmul__=lambda a,b:H(M(A2,lambda x,y:y*x)(a,b));H.__floordiv__=X(p,lambda x,y:x//y,Y);H.__rfloordiv__=lambda a,b:H(M(p,lambda x,y:y//x)(a,b));H.__lshift__=X(d,lambda x,y:x<<y,Y);H.__rshift__=X(d,lambda x,y:x>>y,Y);H.__pow__=lambda a,e:H(M(A2,lambda x,y:x*x)(a,a));H.__neg__=lambda a:H(M(n,lambda x,y:-x)(a,a));H.__abs__=lambda a:H(M(n,lambda x,y:c(x))(a,a))
for(Au,Am)in(('lt',lambda x,y:x<y),('le',lambda x,y:x<=y),('gt',lambda x,y:x>y),('ge',lambda x,y:x>=y)):setattr(H,'__%s__'%Au,M(A0,Am))
def Av(a):H.T[AJ]=H.T.get(AJ,0)+j(AJ,a.v,0);return H(isqrt(a.v))
def Aw(d,lam,T,geo=Q):H.T={};D=1<<64;F=P.K8([H(A)for A in d],[[H(A)for A in A]for A in lam],H(T),gate=D,geo=geo,isq=Av);G,(A,K),I=F;B=C(H.T);return ceil(E(B.values())*At),B,(J(G),A.v if z(A,H)else A,{A:J(B)for(A,B)in I.items()})
def Ax(o,chk):A=P.Lp(o,0);return J(A['GX'][1]<=chk and A['EK'][1]>=1<<39 and A['EK'][2]>=1<<39 and A['GW'][0]<1<<63)
def Aj(cert,orbs,chk):return[(J(A)and Ax(C,chk),B)for((A,B),C)in T(cert,orbs)]
Ay=100,115,120,125,127,130,140,150;Ak=120;B0=650
def Az():return None,None
def A_(neff):return-log(.5*erfc(Z/sqrt(2.)))/neff
def B1(n):A=n+K;return A*(K-K/(9.*A)+Z/(3.*sqrt(A)))**3
def Al(d,live=Q,full=1):
	import v25_verify as A9;b=A9.No(open(d+'/ht_pool.b85','rb').read());o,U,L=b['L'],b['runs'],b.get('ht2');w,x=(b['eps'],b['pold'])if L else Az();z=D(U);A0=D(o);A1=[(U[0][A][0],E(B[A][1]for B in U))for A in F(A0)];q=P.PT_SPLIT;O=[[(A[0]if L else o[B]+2*A[0],A[1],w[256*C+8*B+D],x[256*C+8*B+D],(A[3]if L else A[2])/1e6,A[7]if L else o[B]+2*A[0]>=q)for C in F(z)for(D,A)in S(U[C][B][2])]for B in F(A0)];p=[];r=P.Ju
	for((V,AA),A2)in T(A1,O):A3=D(A2);AD=V*(A3-K)/(AA-K);p+=[AD*B/A/A3 for(A,B,C,D,E,F)in A2]
	AE=E(p)**2/E(A*A for A in p);g=P.KW[P.Ot];H=C(draws=E(D(A)for A in O),gates={},bands={},z=Z)
	def R(val,dom=Q,valx=Q):return Af(A1,[[(F/B if dom is Q or dom(B,C)else A,valx(B,C,D,G,E)if valx else val(B,C,D,E))for(B,F,C,D,G,E)in B]for B in O])
	AF=P.KW[P.Ot];V=I.M;AS=V.C_LAT_LEAF;h=lambda tb,g:r if tb else g
	for k in Ay if full else(AF,):A4=E(B>h(C,k)for A in O for(D,E,B,F,G,C)in A);m,s=R(lambda p,e,o,tb,g=k:K if e>h(tb,g)else A);e=A_(AE)if A4==0 else m+Z*s;i,n=R(Q,Q,lambda p,e,o,u,tb,g=k:G(o/8.-u,A)if e>h(tb,g)else A);H['gates'][B(k*.01,3)]=C(events=A4,weighted_fraction=B(m,5),se=B(s,5),bound=B(e,5),excess_mean=B(i,5),excess_se=B(n,5))
	AT=H['gates'][B(g*.01,3)]
	for e in AK({N(C)for B in O for(C,A,A,A,A,A)in B})if full else[N(2.**(I.M.OP['lx2']-1e-09))]:t=[A for B in O for A in B if N(A[0])==e];m,s=R(lambda p,e,o,tb:K if e>h(tb,g)else A,lambda p,e,b=e:N(p)==b);H[f][B(I.M.OP[l]+1.5*e,1)]=C(draws=D(t),events=E(A[2]>h(A[5],g)for A in t),eps_max_pct=B(G(A[2]for A in t)*.01,4),weighted_fraction=B(m,5))
	AH=N(2.**G(H[f]));AU,AV=R(lambda p,e,o,tb:o/8.,lambda p,e:N(p)>=AH);AW,AI=R(lambda p,e,o,tb:o/8.);H['old_price']=C(all_se=B(AI,4),max_orbit=B(G(B[3]for A in O for B in A)/8.,3));X=lambda tb:B0 if tb else Ak;AJ=[C/8. for A in O for(E,F,B,C,G,D)in A if B>X(D)];AX=[C for A in O for(E,F,B,G,C,D)in A if B>X(D)];j=D(AJ);AL,AM=R(lambda p,e,o,tb:K if e>X(tb)else A);AY,AZ=R(lambda p,e,o,tb:o/8.,lambda p,e:e>X(p>=q));i,n=R(Q,Q,lambda p,e,o,u,tb:G(o/8.-u,A)if e>X(tb)else A);Aa,Ab=R(Q,lambda p,e:e>X(p>=q),lambda p,e,o,u,tb:u);AN=B1(j)/j if j else A;H[y]=C(gate_pct=B(Ak*.01,3),gate_b_pct=B(B0*.01,3),events=j,weighted_fraction=B(AL,5),se=B(AM,5),excess_mean=B(i,5),excess_se=B(n,5),bound=B(G(i+Z*n,i*AN),5));H['declared']=C(PT_FB_EXC=V.PT_FB_EXC,gate_pct=B(g*.01,2),gate_b_pct=B(r*.01,2));H[AC]=J(j>=5 and H[y][W]<=V.PT_FB_EXC);H['PT_FB_EXC_over_bound']=B(V.PT_FB_EXC/G(H[y][W],1e-12),2);H['statement']='F_S = weighted mean (%d draws) of (P_old-x)+ 1[e>stress_tier] bounding 2-tier (%.2f%%/%.2f%%) fallback excess; bound=max(est+3.78SE, est*Poisson_UB); %d-run stat'%(H['draws'],g*.01,r*.01,z)
	if live:
		Y,u,A5=live;v=0;M=D(u)//32;A6=L['od']if L else 1
		for(a,(AO,AP))in S(u):
			AQ=256*(Y-1)+8*(a//M)+a%M;A7=65535 if not AO else-(-AP*10000>>64)
			if L:
				A8=L['ehi']if U[Y-1][a//M][2][a%M][7]else L['elo'];AR=next((A for(A,B)in S(A8)if A7<=B),D(A8)-1)
				if AR!=U[Y-1][a//M][2][a%M][5]:v+=1
			elif A7!=w[AQ]:v+=1
		H[AB]=C(hb=Y,orbits=D(u))
		if A5:H[AB][Ae]=E((ceil(8*B-1e-09)+A6-1)//A6!=U[Y-1][A//M][2][A%M][6]if L else c(ceil(8*B-1e-09)-x[256*(Y-1)+8*(A//M)+A%M])>1 for(A,B)in S(A5))
		H[AG]=J(v==0 and not H[AB].get(Ae))
	return H
def i(A,start,stubs,x0=0,x1=0):
	E=stubs;B=P.R
	for I in F(D(B)):B[I]=0
	B[28]=P.Oa;B[30]=P.Mq;B[32]=P.STKB+4096;B[0]=x0;B[1]=x1;G=[];H=start;A.clear()
	while 1:
		C=A.run(H,stops=tuple(E))
		if C not in E:break
		G.append((C,B[0],B[1]));A.lab[Ad]=B[30]-P.NC>>2;H=Ad
	J=A.counts();A.use();return C,G,J
def B3(O,A,fl=8):
	K=A.sym;M=1<<K[r];B={};P.JI(O,A,fl);H,E,G=i(A,AZ,(A9,AY,Ac,Ab,A8));B[U]=C(end=H,calls=[A[0]for A in E],order_ok=[A[0]for A in E]==[A9,AY,Ac,Ab,A8],orbit_build=G.get(U),orbit_check=G.get(AF),empty_init=G.get(AD),x0=P.R[0]);P.JI(O,A,fl);P.MEM.wr(P.Oa+K['O_K1'],8,K[Aa]+1);H,E,Q=i(A,AZ,(A9,));B[s]=C(end=H,calls=D(E),orbit_build=Q.get(U),code=P.R[0]);I=[]
	for N in(1,2):P.JI(O,A,fl,bins=(5,5+N));H,E,G=i(A,A8,('pt_pair',));I.append((N,G.get(k),[(A[1],A[2])for A in E]==[(5+A,B)for A in F(N)for B in F(M)]))
	B[k]=C(points=[(A,B)for(A,B,C)in I],args_ok=t(A[2]for A in I),affine=I[1][1]-I[0][1]==8+8*M and I[0][1]==15+8*M);P.MEM.reg=[];P.MEM.add(P.GCA-4096,P.GCA+4096);P.MEM.add(P.STKB,P.STKB+8192);H,E,G=i(A,'pt_global_init',(AU,AX,AS,AA),x0=P.GCA);B[A7]=C(end=H,calls=[(A[0],A[2])for A in E],count=G.get(A7));B[L]=J(B[U]['order_ok']and B[U][U]==14 and B[U][AF]==20 and B[U][AD]==21+3*(K['S_BPL']//16)and B[U]['end']==A3 and B[U]['x0']==0 and B[s]['calls']==0 and B[s]['code']==1 and B[s][U]==7 and B[k]['args_ok']and B[k]['affine']and[A[0]for A in E]==[AU,AX,AS,AA,AA]and[A[2]for A in E][-2:]==[0,1]and B[A7]['count']==17);return B
def An(O,A,SEG):B=SEG;C=A.sym;F=(1<<C[u])-1;I=E(P.JW(O,A,0,F).values());J=D(P.MP(O,0,F));H=P.L6(O,0,1<<C[A6]);K=G(0,1-H[0])if H else 0;return 16+5*K+B[V]+2*(B[a]+B[V]+I+14+17*J)+B[g]+B[h]
def B4(O,A,rg,npairs=16,nbins=16):
	G=A.sym;S,T,U,I=G[r],G[u],G[A5],G[A6];L=[E(P.JW(O,A,rg.randrange(1<<S),rg.randrange(1<<T)).values())for B in F(npairs)];M=rg.randrange(1<<U);H=[]
	for V in[rg.randrange(1<<I)for A in F(nbins)]:
		B=P.L6(O,M,V);N=D(B[1])if B else 0
		if not N:H.append(8)
		else:Q,J=divmod(N,8);H.append(18+(1 if Q else 0)+10*Q+(4 if J&4 else 0)+(3 if J&2 else 0)+(5 if J&1 else 1))
	B=P.L6(O,M,1<<I);C=D(B[1])if B else 0;K=max(0,min(0,B[0]+C-1)-B[0]+1)if B and B[0]<=0 else 0;R=C-K;W=63+28*K+(9 if K<121 else 2)+28*R+(9 if R<120 else 2)+29*(C+1)+5*C+13+(19+9*C if C else 6);return E(L)/D(L),W+(1<<I)*E(H)/D(H)
DESC=1024
def B5(st,orbs,A,hb,consts,ops,SEG,gok,npairs=24,nbins=16,A_b=Q):
	n='e3_call';o='dir_driver';p='descriptor_fill';q=consts;AL=nbins;AM=npairs;f=orbs;K=ops;i=A.sym;s,t,AN=i[r],i[u],i[A5];x=1<<s+t;y=1<<AN;z=1<<t;H=I.M;R=C(q);R[p]=DESC;R[o]=7+z*(8+8*(1<<s));R[n]=7;A0=E(R.values());AO=random.Random(hb*7919+1);M=C(entry=[],pairs=[],e3=[]);W=P.PT_SPLIT;A2=A_b or A;j=A2.sym;A3,A4,AP=j[r],j[u],j[A5];AQ=1<<A3+A4;AR=1<<AP;AS=1<<A4;X=C(q);X[p]=DESC;X[o]=7+AS*(8+8*(1<<A3));X[n]=7;AT=E(X.values());Y=[]
	for A6 in f:A7=P.Lp(A6,0);d=A6[0]>=W;A8=A2 if d else A;AU,AV=B4(A7,A8,AO,AM,AL);A9=An(A7,A8,SEG);AA=(AQ if d else x)*AU;AB=(AR if d else y)*AV;M[v].append(A9);M['pairs'].append(AA);M['e3'].append(AB);Y.append((AT if d else A0)+A9+AA+AB)
	AW=[(A,B)for(A,B,C)in st]
	def e(v_,pred=Q):return Af(AW,[[(st[A][2][B][1]if pred is Q or pred(st[A][2][B][0])else .0,v_[A*I.Oz+B])for B in F(I.Oz)]for A in F(D(st))])
	O,k=e(Y,lambda pv:pv<W);AC,AD=e(Y,lambda pv:pv>=W);AE={}
	for AF in AK({N(A[0])for A in f}):T=[Y[A]for(A,B)in S(f)if N(B[0])==AF];AE[B(I.M.OP[l]+1.5*AF,1)]=C(n=D(T),mean=B(E(T)/D(T)),log2=B(log2(E(T)/D(T)),2))
	AG={A:C(instr=B)for(A,B)in R.items()};AH={}
	for(AI,AX)in M.items():AJ,AY=e(AX,lambda pv:pv<W);AH[AI]=AJ;AG[AI]=C(weighted_mean=B(AJ),se=B(AY))
	m,AZ=e(K);AG[A1]=C(weighted_mean=B(m),se=B(AZ),max=G(K));Aa=A0+E(AH.values());Ab=E(not A for A in gok);U=C(pairs=x,cells=y,bins=z,build_mean=B(O),build_se=B(k),build_bound=B(O+Z*k),build_b_bound=B(AC+Z*AD),bands=AE,declared_log2=B(log2(H.PT_BUILD_IR),3),declared_b_log2=B(log2(H._z),3));U[L]=J(O+Z*k<=H.PT_BUILD_IR and AC+Z*AD<=H._z and c(Aa-O)<=1e-06*O and Ab==0);U[A1]=C(max=G(K),mean=B(E(K)/D(K),1),weighted_mean=B(m),declared_PT_CERT_IR=H.PT_CERT_IR,ok=J(G(K)<=H.PT_CERT_IR));U['entry_glue']=C(min=B(b(M[v])),max=B(G(M[v])),segments={A:SEG[A]for A in(a,g,h,w,V)});U['per_orbit']=C(expected=B(m+O),charged=B(H.PT_CERT_IR+H.PT_BUILD_IR));return U
def B6(pop,fb,acct):
	G=acct;B=[];L=C(I.HT_NEW)
	for(M,H,N)in x:
		O,P=pop[e][M][m];Q=O+Z*P
		for(R,J)in(('just below the derived bound',Q-.0001),('removed',N)):K=C(L);K[H]=J;B.append(C(name='declared %s lowered to %.5f (%s)'%(H,J,R),caught=not Ah(pop,K)[0]))
	F=fb[y];B.append(C(name='PT_FB_EXC removed (0)',caught=not F[W]<=A));B.append(C(name='PT_FB_EXC lowered to 0.0161 (below the derived bound)',caught=not F[W]<=.0161));B.append(C(name='PT_FB_EXC lowered to the estimate without margin %.4f'%F[AW],caught=not F[W]<=F[AW]));B.append(C(name='PT_BUILD_IR lowered to half of the derived mean',caught=not G[AV]+Z*G['build_se']<=G[AV]/2));B.append(C(name='PT_CERT_IR lowered to 4096 (the former declared value)',caught=not G[A1]['max']<=4096));return C(mutants=B,n=D(B),n_caught=E(A[AP]for A in B),all_caught=t(A[AP]for A in B))
def OC(d,st,orbs,hb,A,kv,wheel,SEG,As,n=6,A_b=Q):
	c='p';g=A_b;X=SEG;O=orbs;import time as H;K=H.time();R={};F=C(hb=hb,orbits=D(O),z=Z);k=A.sym[Aa];l=Aj(P.CERT,O,k);o=[A for(A,B)in l];F[AT]=C(CHK_K1=k,host_cert_ok_but_gate_fails=E(1 for((A,C),B)in T(P.CERT,o)if A and not B));Y=[];p=0;h={}
	for(a,(b,u))in T(O,P.CERT):
		v,w,(x,y,A5)=Aw(a[2],a[3],a[4],geo=P.k_B if a[0]>=P.PT_SPLIT else P.k);Y.append(v);p+=x!=J(b)or y!=u
		for(r,z)in w.items():h[r]=h.get(r,0)+z
	R[AE]=H.time()-K;K=H.time();F[AE]=C(per_op_mean={A:B(C/D(Y))for(A,C)in h.items()},declared_PT_CERT_IR=I.M.PT_CERT_IR,ok=J(p==0 and G(Y)<=I.M.PT_CERT_IR));M=Aq(st,O,hb,kv,n);R['pop']=H.time()-K;K=H.time();b,A0=Ah(M);F['population']=C(nodes_per_orbit=n,nodes=M['nodes'],nodes_with_N_lt_E=M[AR],zero_total_draws=M['zero_total_draws'],overall={A:{A:B for(A,B)in B.items()if A!=m}for(A,B)in M[e].items()},overall_b={A:{A:B for(A,B)in B.items()if A!=m}for(A,B)in M[q].items()},bands=M[f],declared=A0,ok=b);F[AQ]=i=Al(d,(hb,l,Q));R[AQ]=H.time()-K;K=H.time();A1=P.Lp(O[D(O)//2]);F['drivers']=j=B3(A1,A);S=P.Lp(O[-1]);A2=P.AU(P._ps(d),ext=(P.AS,P.AB),sink=1,over=P.k_B)if S[c]>=P.PT_SPLIT else As;A3=g if g and S[c]>=P.PT_SPLIT else A;F['entries']=N=B8(S,A2);N[W]=An(S,A3,X);N[AL]=E(A['glue']for A in N['slices']);N[AO]=J(N[AL]<=N[W]);N['orbit_log2p']=B(log2(S[c]),2);R['drivers_entries']=H.time()-K;K=H.time();A4=C(orbit_check=j[U][AF],empty_init=j[U][AD],wheel_tables=E(wheel.get(A,0)for A in('ladd','bms_build','rec_build','p2_build')),frame_init=X['frame_init'],pin_regs=X[V]);F[AN]=s=B5(st,O,A,hb,A4,Y,X,o,A_b=g);R[AN]=H.time()-K;F['not_executed_in_package']=['pt_global_init full size (charged PT_GLOBAL_IR; driver+sampled rows checked)','unsampled pairs/E3 cells (closed forms, 0 dev)','b pt_handoff3 splice (in PRICE_HAND)','ORB fill (DESC)','nop (PT_TEST)'];t=B6(M,i,s);F['mutants']=t;F['seconds']={A:B(C,3)for(A,C)in R.items()};F[L]=J(F[AE][L]and b and i[AC]and i.get(AG,1)and j[L]and N[L]and N[AO]and s[L]and t['all_caught']and M[AR]==0 and F[AT]['host_cert_ok_but_gate_fails']==0);return F
def Oi(d,chk):
	B=Aj(P.CERT,I.MS,chk);E=list(I.NN)
	if D(B)not in(128,256)or D(E)!=D(B):return C(ok=False,error='no replayed run')
	A=Al(d,(I.J0,B,E),0);A[L]=J(A[AC]and A[AG]);return A
def B7(O,A,m,fl=8):
	W=A.sym;A0=P.Mo(A);X=W[r];I=(1<<W[u])-1;B=P.R;Y=P.MEM;P.Ou(O,A,fl);P.JI(O,A,fl,add=1)
	if m!=2:Y.reg.insert(0,(P.DIRB+8*(I<<X),P.DIRB+8*(I+1<<X),Q))
	P.EM.clear();A.clear()
	def Z(lab,x0=0):
		for C in F(D(B)):B[C]=0
		B[28]=P.Oa;B[30]=P.Mq;B[32]=P.SPB;B[0]=x0;return A.run(lab,mx=4*10**6)
	j=Z('pt_empty_init');k=Z('pt_frame_init');Y.wr(P.PTB,8,P.EBB);K=A.counts()
	for l in F(D(B)):B[l]=0
	B[30]=P.Mq;B[32]=P.SPB;B[0]=P.Oa
	try:M=A.run('pt_entry_m%d'%m,mx=4*10**6);b=''
	except P.Fault as n:M='fault';b=str(n)
	N=A.counts();R={};o=a,g,h,w,V,AI,'gen_neg','gn_to_gp','gen_pos','pair_post','bp_scan','pair_arr_init','pair_arr','pair_inc_init','pair_inc_bp','pair_empty',AH,AM,'rows_post'
	for c in P.EM:R[c]=R.get(c,0)+1
	p=P.KJ(O,[0]*12,1<<38);q=[0]*12;G=[]
	if m==2:
		for(d,A1,s,t,v)in P.JT(O,p):
			if d>=1:G+=[(d,t+A,s+D)for(A,B,C)in v for D in F(B,C+1)]
	else:
		for(S,x,e)in P.K7(O,0,0,I):
			if m==1 and S>=1:G+=[(0,S,A)for A in F(x,e+1)]
			if m==0 and S==0:G+=[(0,0,A)for A in F(1,e+1)]
	H={}
	for T in G:
		U=P.Oc(O,q,T[0],T[1],T[2])
		if U:H[U]=H.get(U,0)+1
	y=P.KE(O,[0]*12);z={A for A in y if(A[0]>=1 if m==2 else A[0]==0 and(A[1]>=1 if m==1 else A[1]==0 and A[2]>=1))};f=[A for A in z if A not in set(G)];i=C(m=m,end=M,fault=b,glue=E(N.get(A,0)-K.get(A,0)for A in o),leaves=D(P.EM),records=E(H.values()),ball_missing=D(f),seg={A:N.get(A,0)-K.get(A,0)for A in(a,g,h,w,V,AI,AH,AM)if N.get(A,0)-K.get(A,0)});A.use();i[L]=J(j==A3 and k==A3 and M=='pt_l3_next'and R==H and not f and D(G)>0);return i
def B8(O,A,fl=8):D=[B7(O,A,B,fl)for B in(2,1,0)];E=P.L6(O,0,1<<A.sym[A6]);F=G(0,1-E[0])if E else 0;B=lambda m,k:D[[2,1,0].index(m)]['seg'].get(k,0);H=t(A[L]for A in D)and B(2,w)==16+5*F and B(1,a)==10 and B(0,a)==10 and B(1,V)==6 and B(0,V)==6 and B(2,V)==6 and 0<B(1,g)<=23 and 0<B(0,h)<=27;return C(slices=D,sk=F,ok=J(H))
OS=('L2:ubfx f1',O,' ubfx x2, x21, #CW, #NF\n',' ubfx x2, x21, #(CW+1), #NF\n'),('ho:msub->madd',O,' msub x21, x10, x3, x7\n',' madd x21, x10, x3, x7\n'),('L2:C1 sign',O,' sub x21, x21, x0\n sub x22, x22, x2\n',' add x21, x21, x0\n sub x22, x22, x2\n'),('L2:c0 MU21',O,' sub x22, x22, x2\n',' sub x22, x22, x0\n'),('L2:base reg',O,' madd x24, x24, x26, x20\n',' madd x24, x24, x26, x23\n'),('L2:dir f1+1',O,' bfi x19, x2, #DIRF1SH, #NF\n',' bfi x19, x2, #(DIRF1SH+1), #NF\n'),('L2:t0 asr31',O,' asr x24, x24, #32\n',' asr x24, x24, #31\n'),('ho:U3 off',O,' ldrh w12, [sp, #(FR_U3-FR_MU)]\n',' mov x12, xzr\n'),('tails swap',O,' .if \\ell == 0\n ROWDISP_ODD\n',' .if \\ell == 1\n ROWDISP_ODD\n'),('last->row',O,' b .Lp_top2\n .else\n ROWDISP_EVEN\n .endif\n .endm\n .macro LBLT',' b .Lp_row\n .endif\n .endm\n .macro LBLT'),('ADV9:3*DB0','t2_long',' add x5, x5, x14\n',' add x5, x5, x13\n'),('famof 4/5',O,' .byte 0, 4, 2, 6, 1, 5, 3, 255\n',' .byte 0, 4, 2, 6, 5, 1, 3, 255\n'),('CHAFAM 1->2',O,' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 1, %_n\n',' .elseif \\fam == 1\n .if _n <= NTWA\n LREFT \\f, \\ell, 2, %_n\n'),('E9 spill 32K','t2f','add x0, x13, #16, lsl #12','add x0, x13, #8, lsl #12'),('b:LUT+1',o,' umulh x4, x3, x22\n ldr x4, [x24, x4, lsl #3]\n',' umulh x4, x3, x22\n add x4, x4, #1\n ldr x4, [x24, x4, lsl #3]\n',2),('b:BL-1',o,' sub x5, x27, x2\n sub x5, x5, #1\n mov x3, #CELLW',' sub x5, x27, x2\n mov x3, #CELLW'),('b:key+1',o,' sub x4, x4, #(KKEY-1)\n str x4, [x8]\n',' sub x4, x4, #KKEY\n str x4, [x8]\n'),('b:empty LAST',o,' mov x0, #(KKEY*(NULLSLOT+LASTADD))\n',' mov x0, #(KKEY*NULLSLOT)\n'),('b:E3 PB+1','t3e',' lsr x2, x2, #PB\n cmp x2, x25\n',' lsr x2, x2, #(PB+1)\n cmp x2, x25\n'),('b:block c=1','t3w',' lsl x2, x23, #6\n add x2, x2, x24, lsl #3\n add x2, x2, x22\n',' lsl x2, x23, #6\n add x2, x2, x22, lsl #3\n add x2, x2, x24\n'),('b:P2 swap','t3w',' csel x7, x8, x9, eq\n',' csel x7, x9, x8, eq\n'),('b:rec flav','t3w9',' ldr x15, [x3, x2, lsl #3]\n',' ldr x15, [x3]\n'),('g:EK2 inv','gate',' mov x0, #5\n b.lo .Lck_ret\n',' mov x0, #5\n b.hs .Lck_ret\n'),('row:key reg',O,'.Lp_row:\n ld64b x0, [x19]\n add x2, x2, x24\n add x5, x5, x25\n ldr x0, [x9, x0, lsl #3]\n','.Lp_row:\n ld64b x0, [x19]\n add x2, x2, x24\n add x5, x5, x25\n ldr x0, [x9, x3, lsl #3]\n'),('g:M3X 728','t3g1',' add x5, x5, #729\n cmp x5, #2187\n',' add x5, x5, #728\n cmp x5, #2187\n'),('g:MB+8','t3g2',' add x6, x6, #24\n sub x8, x6, #72\n',' add x6, x6, #8\n sub x8, x6, #72\n'),('g:tb r=2','t3t2',' csel x10, x8, x10, eq\n',' csel x10, x7, x10, eq\n'),('g:K1+64','gate',' mov x2, #CHK_K1\n',' mov x2, #(CHK_K1+64)\n'),('ho+1','t6',' ldr x13, [sp, #FR_E3]\n',' nop\n ldr x13, [sp, #FR_E3]\n'),('cand+1','t6',' ldr w19, [x8], #4\n tbnz w19, #31, .Lp_exit',' nop\n ldr w19, [x8], #4\n tbnz w19, #31, .Lp_exit')