_m=round
_e='machine_total_log2';_h='list_node_log2';_i='emitter_log2';_k='f_node_log2'
AA=float;A6='runs';AF='lat_apply';AG='emit_fl_s1';AJ='/kernels_v32.s';AK='emit8_apply';AM='e9_spill_push';A4='e8_sync_ret';A5='e8_apply_end';q='e9_owner_drain';D=range;F=tuple;I=bool;AD=any;AX='emit9_last';AN='emit9_step1';Ab='ldp_sp_post';Ac='add_sp_sp';AI='sub_sp';Ad='mrs_nzcv';Ae='str_lsl3';Af='ldur_neg';AP='.Lfl_s1';AO='.Lcont_last';AQ='b .Ltop_2';_c='.Lfl_last';AS='.Lcont_s1';AR='b.pl .Lk0_top';AU='.Lk0_top';AT='.Ltop_2';A7='.Ledf_dummy';A3='cbnz';y='emit_direct_flush';Aa='switches';AY='str_off';AZ='and_dec';Q='subs_imm';A1='rows';A8='b1_row';u='str_post';s='ldr_reg';r='ldr_post';m='stp_post';f='ldp';e='ldp_post';d='L';A9='b1_line';A0='entries';z='pages';b='bcc';Z='tbz';AB='adr';AC='and_imm';P='cmp_imm';x='add_imm';T=abs;AV=sorted;AE=AP;V='subs_reg';p='add_imm12';AH=AA;j='ok';w=':';v=zip;t=F;n=pow;l=dict;A2=all;k=set;i=I;h=list;g=str;Y=.0;X=max;c=enumerate;U=True;S=ValueError;R=int;N=False;J=1.;o=_m;G=None;E=sum;C=len;A=D;from builtins import eval as Bz;import stor_bound as AL,math as B6,random,re;from bisect import bisect_left;from pathlib import Path;from math import log,log2,sqrt,ceil,exp;import model_bn254_v6 as M,v20_lat_b2 as L,descent_bn254_v6 as DESC;AW=(1<<64)-1
B_=re.compile;B='x(\\d+)';H='#(\\d+)'
def O(p,x):return AL._s(p,pfx=x)
def C0(a):return O(a,'b1_')
a=AL._c
def W(P,m8,a):return AL.Em(P,m8,a,4,0)
def JF():
	W=M.load_data()['pool_quad']
	if M.Ik is G:M._b([1,0,0,0,0,0],[0,1,0,0,0,0])
	K=M.Ik
	def D(u,v):return[E(u[B]*v[C]*K[B][C][D]for B in A(6)for C in A(6))for D in A(6)]
	def F(v):return[[E(v[A]*K[A][B][C]for A in A(6))for C in A(6)]for B in A(6)]
	def L(rows):
		B=[A[:]for A in rows];I=1;E=0
		for F in A(6):
			while U:
				G=[A for A in A(E,C(B))if B[A][F]!=0]
				if C(G)==1:
					D=G[0]
					if D!=E:B[E],B[D]=B[D],B[E]
					if B[E][F]<0:B[E]=[-A for A in B[E]]
					I*=B[E][F];E+=1;break
				D=min(G,key=lambda i:T(B[i][F]))
				if B[D][F]<0:B[D]=[-A for A in B[D]]
				K=B[D][F];L=B[D]
				for H in G:
					if H==D:continue
					M=B[H][F]//K;N=B[H]
					for J in A(F,6):N[J]-=M*L[J]
		return I
	N=[-1,-1,-1,-1,1,-1];assert[E(N[A]*M._w[A][B]for A in A(6))//3 for B in A(6)]==M._l;O=U;X=[]
	for(Y,H,I)in W['nonprim_witnesses']:
		B=L(F(H)+F(I));P=D(H,H);Z=D(I,I);a=D(N,P);Q=T(L(F([Z[A]+(M._g+1)*a[A]+2*P[A]for A in A(6)])));R=Q%(B*B)==0;b=Q//(B*B)if R else 0;S=0;J=b
		while J>0 and J&1==0:S+=1;J>>=1
		V=B==Y and R and S in(0,3,6);O&=V;X.append(l(N_I=B,ok=V))
	return l(ok=O)
def _by(d):
	p=Path(d)/'kernels_w11_dmr.s';txt=p.read_text(encoding='ascii');sb=AL.main(w10_e8=True,w10_cof=True,w11_dmr=True,w13_polx=True,w14_hires=True,w14_wrap=True,w15_2z=True,w17_16t=True,w17_sz4d=True,w18_g10=True,w19_g14=True,w19_polx2b=True,w20_pp3i=True);m=re.search(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',txt,re.S);drain_ok=bool(m and('LD64'in m.group(1)or'ld64b'in m.group(1))and'staddb'in m.group(1)and not re.search(r'\b[xw]18\b',m.group(1)));ok=bool(sb['ok']and sb[_i]<64. and sb[_h]<64. and sb[_k]<64. and sb[_e]<100. and drain_ok);return dict(ok=ok,emitter_log2=_m(sb[_i],4),list_node_log2=_m(sb[_h],4),f_node_log2=_m(sb[_k],4),machine_total_log2=_m(sb[_e],4),drain_asm_ok=drain_ok)
def _JA(_g,R2=5e1):
	A2,A9,AJ,Aj,B,C,E,F,G,H,I,Ik,J,K,M,N,U,V,W,_a,_b,_f,_w,ceil,load_data,p,q,z=tuple(_g[k]for k in'A2,A9,AJ,Aj,B,C,E,F,G,H,I,Ik,J,K,M,N,U,V,W,_a,_b,_f,_w,ceil,load_data,p,q,z'.split(','));A5=load_data()[Aj];A6,Be,Ad,Bf,Bg,AF=_a(A5)
	def Ae(M):return p(p(M[A])for A in C(6))
	from math import sumprod as A0;Af,A_=Ae(Bf),Ae(Bg);B0=p(Ae(A)for A in Ad)
	def A7(m,v):return A0(m[0],v),A0(m[1],v),A0(m[2],v),A0(m[3],v),A0(m[4],v),A0(m[5],v)
	def B1(Mat,v):
		D=0
		for A in C(6):
			B=v[A]
			if B:
				D+=Mat[A][A]*B*B
				for E in C(A+1,6):
					if v[E]:D+=2*Mat[A][E]*B*v[E]
		return D
	B2=V(N(R2*AF));from fractions import Fraction as AG;from math import isqrt,lcm as B3;A8=[AG(0)]*6;o=[[AG(1 if A==B else 0)for B in C(6)]for A in C(6)]
	for P in C(6):
		f=AG(A6[P][P])-H(o[P][A]*o[P][A]*A8[A]for A in C(P));assert f>0;A8[P]=f
		for r in C(P+1,6):o[r][P]=(AG(A6[r][P])-H(o[r][A]*o[P][A]*A8[A]for A in C(P)))/f
	AH=[B3(*(o[B][A].denominator for B in C(A+1,6)))if A<5 else 1 for A in C(6)];Bh=[[V(o[B][A]*AH[A])for B in C(6)]for A in C(6)];B4=B3(*(A8[A].denominator*AH[A]**2 for A in C(6)));Bi=[V(A8[A]*(B4//AH[A]**2))for A in C(6)];AI,AK=[],[0]*6
	def B5(i,r):
		A=AH[i];D=Bi[i];B=H(Bh[i][A]*AK[A]for A in C(i+1,6));E=isqrt(r//D)
		for F in C((-B-E+A-1)//A,(-B+E)//A+1):
			AK[i]=F
			if i:B5(i-1,r-D*(F*A+B)**2)
			elif any(AK):AI.append(p(AK))
	B5(5,B2*B4)
	def Bj(p):
		if(-p[0],-p[1],-p[2],-p[3],-p[4],-p[5])<p:return K
		for E in C(6):
			F=B1(Be[E],p)
			if F<0:return K
			if F==0:
				D=A7(B0[E],p)
				for A in(D,A7(Af,D),A7(A_,D)):
					G=-A[0],-A[1],-A[2],-A[3],-A[4],-A[5]
					if(G if G<A else A)<p:return K
		for I in(Af,A_):
			B=A7(I,p);H=-B[0],-B[1],-B[2],-B[3],-B[4],-B[5]
			if(H if H<B else B)<p:return K
		return J
	Bk=set(AI);Ag=set();AL=[]
	for AM in AI:
		if AM in Ag:continue
		Ah=[AM];Ai={AM};Ag.add(AM)
		while Ah:
			Bl=Ah.pop()
			for Bm in B0+(Af,):
				X=A7(Bm,Bl)
				for AA in(X,(-X[0],-X[1],-X[2],-X[3],-X[4],-X[5])):
					if AA in Bk and AA not in Ai:Ai.add(AA);Ag.add(AA);Ah.append(AA)
		AL.append(Ai)
	B6=B7=B8=0
	for Bn in AL:
		P=H(1 for A in Bn if Bj(A))
		if P==1:B6+=1
		elif P==0:B7+=1
		else:B8+=P-1
	B9=E(U(A6[A][B]/M(AF)-A5[A9][A][B])for A in C(6)for B in C(6))
	def BA(a,b):
		B=[0]*11
		for D in C(6):
			for A in C(6):B[D+A]+=a[D]*b[A]
		for E in C(10,5,-1):
			F=B[E]
			for A in C(6):B[E-6+A]-=F*_f[A]
		return B[:6]
	def Bo(p):
		B,A=[],list(p)
		for G in C(6):
			B.append(A)
			if G<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*_f[F]
				A=D
		return H(B[A][A]for A in C(6))
	if Ik is G:_b([1,0,0,0,0,0],[0,1,0,0,0,0])
	Bp=_g['Ik'];Bq=q(BA(_w[A],_w[B])==[3*H(Bp[A][B][C]*_w[C][D]for C in C(6))for D in C(6)]for A in C(6)for B in C(6));Br=[[1,0,1,-1,-3,-3],[0,1,-1,0,-1,-1],[0,0,-1,1,1,3],[0,0,-1,-1,0,2],[0,0,1,0,1,-1],[0,0,0,1,1,2]];Bs=[[H(Br[A][B]*_w[A][D]for A in C(6))for D in C(6)]for B in C(6)]==[[3 if A==B else 0 for B in C(6)]for A in C(6)];Bt=AJ([[Bo(BA(_w[A],_w[B]))//9 for B in C(6)]for A in C(6)])
	def s(a,p):
		A=[A%p for A in a]
		while B(A)>1 and A[-1]==0:A.pop()
		return A
	def AN(a,b):
		A=[0]*(B(a)+B(b)-1)
		for(C,D)in A2(a):
			for(E,F)in A2(b):A[C+E]+=D*F
		return A
	def Ak(a,b,p):
		a,b=s(a,p),s(b,p)
		while b!=[0]:
			A=a[:];D=I(b[-1],-1,p)
			while B(A)>=B(b)and A!=[0]:
				G=A[-1]*D%p;F=B(A)-B(b)
				for E in C(B(b)):A[F+E]=(A[F+E]-G*b[E])%p
				A=s(A,p)
			a,b=b,A
		D=I(a[-1],-1,p);return[A*D%p for A in a]
	Al=[1,0,1,1];BB=AN(Al,Al);Bu=s(BB,2)==s(_f,2)and Ak(Al,[(_f[A]-BB[A])//2 for A in C(7)],2)==[1];AO=[14,6,18,1];AP=[6,1];BC=AN(AN(AP,AP),AN(AP,AO));Bv=s(BC,19)==s(_f,19)and Ak(AO,[A*AO[A]for A in C(1,4)],19)==[1]and H(AO[A]*I(13,A,19)for A in C(4))%19!=0 and Ak(AP,[(_f[A]-BC[A])//19 for A in C(7)],19)==[1];Am=Bq and Bs and Bt==-2**9*19**2 and Bu and Bv;from decimal import Decimal as D,Context as BD,ROUND_FLOOR as Bw,ROUND_CEILING as BE;i,g=BD(prec=55,rounding=Bw),BD(prec=55,rounding=BE);j,c,Y,Bx,Q,T,AQ,BF=i.add,g.add,i.subtract,g.subtract,i.multiply,g.multiply,i.divide,g.divide;A=lambda x:(D(x),D(x));R=lambda a,b:(j(a[0],b[0]),c(a[1],b[1]));Z=lambda a,b:(Y(a[0],b[1]),Bx(a[1],b[0]));O=lambda a,b:(F(Q(A,B)for A in a for B in b),E(T(A,B)for A in a for B in b));b=lambda a:(D(0),E(T(a[0],a[0]),T(a[1],a[1])))if a[0]<=0<=a[1]else(Q(a[0],a[0]),T(a[1],a[1]))if a[0]>0 else(Q(a[1].copy_negate(),a[1].copy_negate()),T(a[0].copy_negate(),a[0].copy_negate()))
	def h(a,b):assert b[0]>0 or b[1]<0;return F(AQ(A,B)for A in a for B in b),E(BF(A,B)for A in a for B in b)
	def AR(a):
		A,B=i.sqrt(a[0]),g.sqrt(a[1])
		while T(A,A)>a[0]:A=i.next_minus(A)
		while Q(B,B)<a[1]:B=g.next_plus(B)
		return A,B
	AB=D('1e-40');By,Bz=Y(D(1),AB),c(D(1),AB);BG=lambda a:(Y(i.ln(a[0]),AB),c(g.ln(a[1]),AB));BH=lambda a:(Q(i.exp(a[0]),By),T(g.exp(a[1]),Bz));BI=lambda a,b:(R(a[0],b[0]),R(a[1],b[1]));An=lambda a,b:(Z(O(a[0],b[0]),O(a[1],b[1])),R(O(a[0],b[1]),O(a[1],b[0])));BJ=[D(A)for A in _f];BK=[D(A*_f[A])for A in C(1,7)];k=D('1e-40');t=[];BL=J
	for S in C(3):
		d,e=D(str(A5[z][S][1][0])),D(str(A5[z][S][1][1]))
		for _ in C(7):
			AC,l=BJ[6],D(0);u,v=BK[5],D(0)
			for L in C(5,-1,-1):AC,l=j(Y(Q(AC,d),Q(l,e)),BJ[L]),j(Q(AC,e),Q(l,d))
			for L in C(4,-1,-1):u,v=j(Y(Q(u,d),Q(v,e)),BK[L]),j(Q(u,e),Q(v,d))
			BM=j(Q(u,u),Q(v,v));d=Y(d,AQ(j(Q(AC,u),Q(l,v)),BM));e=Y(e,AQ(Y(Q(l,u),Q(AC,v)),BM))
		AS=(d,d),(e,e);a=[(A(0),A(0))]*7;a[0]=A(_f[6]),A(0)
		for A1 in C(5,-1,-1):
			for L in C(6,0,-1):a[L]=BI(An(a[L],AS),a[L-1])
			a[0]=BI(An(a[0],AS),(A(_f[A1]),A(0)))
		Ao=AR(R(b(a[0][0]),b(a[0][1])))[1];Ap=T(k,k)
		for L in C(2,7):Ao=c(Ao,T(AR(R(b(a[L][0]),b(a[L][1])))[1],Ap));Ap=T(Ap,k)
		if not Ao<Q(AR(R(b(a[1][0]),b(a[1][1])))[0],k):BL=K
		t.append(((Y(d,k),c(d,k)),(Y(e,k),c(e,k))))
	B_=q(A[1][0]>D('0.05')for A in t)and q(E(Y(t[A][0][0],t[B][0][0]).copy_abs(),Y(t[A][1][0],t[B][1][0]).copy_abs())>D('0.05')for A in C(3)for B in C(A+1,3));w=[]
	for AS in t:
		AT=[(A(1),A(0))]
		for _ in C(5):AT.append(An(AT[-1],AS))
		m=[]
		for L in C(6):
			x,y=A(0),A(0)
			for A1 in C(6):
				if _w[L][A1]:AD=A(_w[L][A1]);x=R(x,O(AD,AT[A1][0]));y=R(y,O(AD,AT[A1][1]))
			m.append((h(x,A(3)),h(y,A(3))))
		w.append(m)
	BN=h(A(str(A5[A9][0][0])),A(3));AU=[]
	for n in C(6):
		m=[]
		for S in C(6):
			Aq=A(0)
			for L in C(3):Aq=R(Aq,R(O(w[L][n][0],w[L][S][0]),O(w[L][n][1],w[L][S][1])))
			m.append(O(BN,Aq))
		AU.append(m)
	BO=A('0.88');AV=[[A(1 if B==C else 0)for C in C(6)]for B in C(6)];Ar=[A(0)]*6;BP=J
	for P in C(6):
		f=Z(AU[P][P],BO)
		for L in C(P):f=Z(f,O(b(AV[P][L]),Ar[L]))
		if f[0]<=0:BP=K;break
		Ar[P]=f
		for r in C(P+1,6):
			As=AU[r][P]
			for L in C(P):As=Z(As,O(O(AV[r][L],AV[P][L]),Ar[L]))
			AV[r][P]=h(As,f)
	At=A(0)
	for n in C(6):
		for S in C(6):At=R(At,b(Z(h(A(A6[n][S]),A(AF)),AU[n][S])))
	AW=h(AR(At),BO)[1];AE=A('1e-4');A3=[]
	for l in C(6):
		m=[]
		for S in C(3):
			x,y=A(0),A(0)
			for L in C(6):
				if Ad[l][L][0]:AD=A(Ad[l][L][0]);x=R(x,O(AD,w[S][L][0]));y=R(y,O(AD,w[S][L][1]))
			m.append(R(b(x),b(y)))
		A3.append(m)
	def BQ(m):return R(Z(O(m[0][0],Z(O(m[1][1],m[2][2]),O(m[1][2],m[2][1]))),O(m[0][1],Z(O(m[1][0],m[2][2]),O(m[1][2],m[2][0])))),O(m[0][2],Z(O(m[1][0],m[2][1]),O(m[1][1],m[2][0]))))
	AX=[]
	for n in C(6):
		for S in C(n+1,6):
			BR=[[Z(A3[n][B],A(1))for B in C(3)],[Z(A3[S][B],A(1))for B in C(3)],[A(1)]*3];Au=BQ(BR)
			if Au[0]<=D('1e-20')and Au[1]>=D('-1e-20'):continue
			X=[]
			for Av in C(3):AY=[A[:]for A in BR];AY[0][Av]=AY[1][Av]=AE[1].copy_negate(),AE[0].copy_negate();AY[2][Av]=A(1);X.append(h(BQ(AY),Au))
			if q(A[0]>0 for A in X):
				BS=J
				for C0 in C(6):
					Aw=A(0)
					for L in C(3):Aw=R(Aw,O(X[L],Z(A3[C0][L],A(1))))
					if Aw[1]<Y(AE[0].copy_negate(),D('1e-20')):BS=K;break
				if BS:AX.append(X)
	BT=F(F(A[0]for A in A)for A in AX);BU=BF(c(D(1),AE[1]),BT);C1=c(g.ln(BU),AB);AZ=[BG(A)for A in A3[0]];A4=[BG(A)for A in A3[2]];BV=Z(O(AZ[0],A4[1]),O(AZ[1],A4[0]));C2=E(A.copy_abs()for A in h(A4[1],BV));C3=E(A.copy_abs()for A in h(A4[0],BV));Aa=V(ceil(M(T(T(c(C2,C3),D(2)),C1))))+2;C4={(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)};BW=0;Ax=D('1e9')
	for BX in C(-Aa,Aa+1):
		for BY in C(-Aa,Aa+1):
			if(BX,BY)in C4:continue
			BZ=[BH(R(O(A(BX),AZ[B]),O(A(BY),A4[B])))for B in C(3)]
			if E(A[0]for A in BZ)>=BU:continue
			BW+=1
			for X in AX:
				Ab=A(0)
				for S in C(3):Ab=R(Ab,O(X[S],Z(BZ[S],A(1))))
				if Ab[0]<Ax:Ax=Ab[0]
	Ay=D(0)
	for Ba in(D('-0.5'),D('0.5')):
		for Bb in(D('-0.5'),D('0.5')):
			Ac=A(0)
			for S in C(3):Ac=R(Ac,BH(R(O((Ba,Ba),AZ[S]),O((Bb,Bb),A4[S]))))
			if Ac[1]>Ay:Ay=Ac[1]
	C5=T(T(BN[1],Ay),D('1.01'));Az=BL and B_ and BP and B(AX)==6 and AW<D('3.0e-5')and Q(AQ(Y(D(1),AW),c(D(1),AW)),j(D(1),AE[0]))>D('1.00004')and BT>D('0.09')and BW==3 and Ax>D('0.40');Bc=V(T(C5,D(AF)).to_integral_value(rounding=BE))
	def C6(vec):
		I=[H(vec[A]*_w[A][B]for A in C(6))for B in C(6)];B,A=[],I[:]
		for J in C(6):
			B.append(A)
			if J<5:
				D=[0]+A[:5];E=A[5]
				if E:
					for F in C(6):D[F]-=E*_f[F]
				A=D
		G=U(AJ([[B[C][A]for C in C(6)]for A in C(6)]));assert G%729==0;return G//729
	C7=[A for A in AI if B1(A6,A)<=Bc];C8=[A for A in C7 if C6(A)==1];Bd=Am and Bc<B2 and set(C8)=={(1,0,0,0,0,0),(-1,0,0,0,0,0)};return W(ok=B6==B(AL)and B7==0 and B8==0 and B(AL)==382 and B9<1e-05 and Am and Az and Bd,zero_float_geom=J,sigma_inv_exact=J,max_order_dedekind_ok=Am,exact_frac_enum_ok=J,certified_interval_ok=Az,G_sym_rel_err=M(f"{B9:.2e}"),unit_index1_proved=Bd,global_hexagon_proof_ok=Az,eps_G_hi=N(M(AW),8),R2=R2)

def _Is(_g,seed=20261120):
	A,A1,AH,AU,AY,AZ,Ad,Ag,As,B,C,D,E,F,G,H,I,J,K,KN,L7,L8,M,Mr,Nz,O,P,Q,R,S,U,W,X,Y,_d,a,ceil,d,h,log1p,log2,u=tuple(_g[k]for k in'A,A1,AH,AU,AY,AZ,Ad,Ag,As,B,C,D,E,F,G,H,I,J,K,KN,L7,L8,M,Mr,Nz,O,P,Q,R,S,U,W,X,Y,_d,a,ceil,d,h,log1p,log2,u'.split(','));import json;from pathlib import Path;import model_bn254_v6 as L,verify_bn254_v6 as AJ;A3=L.load_data();B2=A3[Ag];B3=L._a(B2)[0];AK=L._w;t=L._l;A4,B4=AJ._u,AJ._2;AL=L.It();o=AL['deg8_campaign'];b=o['tower'];V,N,AM,B5,AN,B6,B7,B8=b['u_t'],b['p_t'],b['r_t'],b['lb'],b['nA'],b['nB'],b['kA'],b['kB'];i,AO,v,AP=1<<B5,1<<AN,1<<B6,1<<2*AN;p=L.LE;B9=L._Q([0,1,0,0,0,0],N,N);AQ=L._Q(B9,N,N);AR=L._Q(AQ,N,N);BA=L._Q(AR,N**3,N);q=[-((V+1)*B+(2 if A==0 else 0))%N for(A,B)in d(t)];A5=q;A6=[1,0,0,0,0,0]
	for w in C(6):A6=L._R(A6,A5,N);A5=L._Q(A5,N,N)
	x=L._R(q,q,N);BB=L._R(x,q,N);BC=L._R(x,x,N);BD,BE,BF,BG,BH=[L._y[A]for A in(8,6,4,2,0)];A7=[A%N for A in BD]
	for(BI,BJ)in((BE,q),(BF,x),(BG,BB),(BH,BC)):BK=L._R([A%N for A in BI],BJ,N);A7=[(A+B)%N for(A,B)in X(A7,BK)]
	AS=p(N)and p(AM)and N==36*V**4+36*V**3+24*V**2+6*V+1 and AM==36*V**4+36*V**3+18*V**2+6*V+1 and BA==[0,1,0,0,0,0]and AQ!=[0,1,0,0,0,0]and AR!=[0,1,0,0,0,0]and U(A6[0],(N-1)//2,N)==N-1 and A7==[0]*6;AT=[F(A,3)for A in L.Ij];A8=[[F(1)]+[F(0)]*5,AT]
	for w in C(4):A8.append(L.Kj(A8[-1],AT))
	AV=M(M(P(3*A8[B][A])for B in C(6))for A in C(6));T=L.LH;AW=S.sumprod
	def AX(p):B=M(AW(A,p)for A in AV);E=M(AW(A,B)for A in AV);C=T(T(p,B),E);A=-C[2]//27;D=C[0]//27-2*A;return D*D+2*A*A
	def BL(pa,pb):A=M(A//3 for A in T(pa,pa));D=M(A//3 for A in T(pb,pb));E=T(t,A);return A,D,AX(M((V+1)*E[B]+2*A[B]+D[B]for B in C(6)))//729
	def BM(pa2,pb2):D=pb2;E=pa2;A=M(A//3 for A in T(E,E));B=M(A//3 for A in T(D,D));F=M(A//3 for A in T(E,D));K=M(A//3 for A in T(A,A));G=M(A//3 for A in T(B,B));H=M(A//3 for A in T(A,F));I=M(A//3 for A in T(A,B));J=M(A//3 for A in T(F,B));L=M(K[A]+8*H[A]+30*I[A]-4*J[A]-5*G[A]for A in C(6));N=M(5*H[A]+6*I[A]-7*J[A]-2*G[A]for A in C(6));O=T(t,N);return AX(M(L[A]+O[A]for A in C(6)))//729
	def A9(xs):
		A=xs
		while D(A)>1:A=[A[B]*A[B+1]if B+1<D(A)else A[B]for B in C(0,D(A),2)]
		return A[0]if A else 1
	AA=L._j(AO);BN=A9([A for A in AA if A<=i]);BO,BP=A9([A for A in AA if i<A<=8192]),A9([A for A in AA if 8192<A<=AO])
	def Aa(n):return L.MR(n)
	def Ab(n):
		A=S.gcd(n,BN)
		while A>1:n//=A;A=S.gcd(n,A)
		if n==1:return O
		F=0
		for H in(BO,BP):
			A=H
			while n>1:
				A=S.gcd(n,A)
				if A==1:break
				n//=A;B=[A]
				while B:
					E=B.pop()
					if E<1<<20 or p(E):
						F+=1
						if F>B7:return J
					else:D=Aa(E);B.append(D);B.append(E//D)
		if n==1:return O
		if n<AP:return n<=v
		if n>v*v or p(n):return J
		B=[n];G=0
		while B:
			C=B.pop()
			if C==1:continue
			if C<AP or p(C):
				if C>v:return J
				G+=1
				if G>B8:return J
				continue
			D=Aa(C)
			if D==C:return J
			B.append(D);B.append(C//D)
		return O
	BQ=[((A,1),)for A in C(12)]+[((A,1),(B,D))for A in C(12)for B in C(A+1,12)for D in(1,-1)]+[((A,1),(B,E),(D,F))for A in C(12)for B in C(A+1,12)for D in C(B+1,12)for E in(1,-1)for F in(1,-1)]
	def y(side,q,s,rho,first=J):
		b=first;c=[A4([1 if B==A else 0 for B in C(6)],s,q)for A in C(6)];g=U(c[0],-1,q);N=[[0]*12 for A in C(12)];N[0][0]=q
		for K in C(1,6):N[K][K]=1;N[K][0]=-c[K]*g%q
		for K in C(6):N[6+K][6+K]=1;N[6+K][0]=rho*c[K]*g%q
		_d(N,B3,1,1,J);Y=[([G(A[B]*AK[B][D]for B in C(6))for D in C(6)],[G(A[6+B]*AK[B][D]for B in C(6))for D in C(6)])for A in N];S=[A[0]for A in Y]+[[-A for A in A[0]]for A in Y];T=[A[1]for A in Y]+[[-A for A in A[1]]for A in Y];d=0;h=set();e=H
		for I in BQ:
			if len(I)==1:O=I[0][0];Z=M(S[O]);a=M(T[O])
			elif len(I)==2:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);A,B,E,F=S[O],S[X],T[O],T[X];Z=A[0]+B[0],A[1]+B[1],A[2]+B[2],A[3]+B[3],A[4]+B[4],A[5]+B[5];a=E[0]+F[0],E[1]+F[1],E[2]+F[2],E[3]+F[3],E[4]+F[4],E[5]+F[5]
			else:O=I[0][0];X=I[1][0]+(0 if I[1][1]==1 else 12);i=I[2][0]+(0 if I[2][1]==1 else 12);A,B,V,E,F,W=S[O],S[X],S[i],T[O],T[X],T[i];Z=A[0]+B[0]+V[0],A[1]+B[1]+V[1],A[2]+B[2]+V[2],A[3]+B[3]+V[3],A[4]+B[4]+V[4],A[5]+B[5]+V[5];a=E[0]+F[0]+W[0],E[1]+F[1]+W[1],E[2]+F[2]+W[2],E[3]+F[3]+W[3],E[4]+F[4]+W[4],E[5]+F[5]+W[5]
			if not any(Z)or not any(a):continue
			k,l,P=BL(Z,a)
			if side==0:
				if P%q!=0:continue
				P//=q
			if P<=0 or not Ab(P):continue
			Q=BM(k,l)
			if side==1:
				if Q%q!=0:continue
				Q//=q
			if Q<=0 or(Q,P)in h or not Ab(Q):continue
			R=[0]*12
			for(m,n)in I:
				j=N[m]
				for f in C(12):R[f]+=j[f]if n==1 else-j[f]
			if not L._b(R[:6],R[6:]):continue
			if b==1:return R[:6],R[6:],Q,P
			if e is H:e=R[:6],R[6:],Q,P
			h.add((Q,P));d+=1
		return H if b==1 else(d,e)if b==2 else d
	def Ac(cside,cq,av,bv):
		I=cside;A=cq;C=L.JU([0,1],A,L._f,A)
		if D(C)<2:C+=[0]*(2-D(C))
		C[1]=(C[1]-1)%A
		for E in L._0(L.K6(C,L._f,A),A):
			K,J=A4(av,E,A),A4(bv,E,A)
			if J==0:continue
			B=K*U(J,-1,A)%A
			if B==0:continue
			F=B4(t,E,A)
			if I==0 and(((V+1)*F+2)*B*B+1)%A==0:return 0,A,E,B
			if I==1:
				G=B*B%A;H=G*G%A;M=H*G%A;N=H*H%A
				if(N+(8+5*F)*M+(30+6*F)*H+(-4-7*F)*G+(-5-2*F))%A==0:return 1,A,E,B
	e=O
	for(BR,Ae,BS,BT,BU)in o['live_ctrl']:
		if Ae<=i or y(BR,Ae,BS,BT,J)!=BU:e=J
	for(Af,Ah,AB,BV,Ai,AC,BW)in o['live_d2']:
		r=y(*Af,first=1)
		if r is H or not i<AC<AB<Af[1]or(r[2]if Ah==1 else r[3])%AB!=0:e=J;continue
		Aj=Ac(Ah,AB,r[0],r[1])
		if Aj is H:e=J;continue
		BX,s=y(*Aj,first=2)
		if BX!=BV or s is H or(s[2]if Ai==1 else s[3])%AC!=0:e=J;continue
		Ak=Ac(Ai,AC,s[0],s[1])
		if Ak is H or y(*Ak,first=0)!=BW:e=J
	Z=[[P(A)for A in A.split()]for A in o['compact_100'].split(';')];Al=W(A[1]>i for A in Z)
	def j(rs):A=[A[3]for A in rs];F=D(A);C=G(A)/F;H=G((A-C)**2 for A in A)/(F-1);J=E(B,(H-C)/E(C*C,1e-12));return Q(n=F,min=K(A),max=E(A),mean=I(C,2),fano_v_over_m=I(H/C,3),n_zero=G(1 for A in A if A==0))
	BY,BZ,Am=j([A for A in Z if A[0]==1 and A[2]==0]),j([A for A in Z if A[0]==1 and A[2]==1]),j([A for A in Z if A[0]==1]);Ba,Bb,An=j([A for A in Z if A[0]==0 and A[2]==0]),j([A for A in Z if A[0]==0 and A[2]==1]),j([A for A in Z if A[0]==0]);AD=L._aW();Ao=D(AD);Bc=A3[A1][AH];Ap={P(A):B for(A,B)in A3[A1][As].items()};Bd=log2(Ap[4]);AE={}
	def k(m,nA,nB,kA,kB,al):
		if nB<=59.:
			J=(m+al)/59.
			if J<=A:return A
			L=ceil(J*1024.);return AD[L]if L<Ao else B
		G=nA,nB,kA,kB
		if G not in AE:
			D=(nB-59.)/24.;M=P(I(24.*(nA-59.)/(nB-59.)));R=[log1p(D/(59.+A*D))if A<M else B for A in C(24)];S=[log1p(D/(59.+A*D))if A>=M else B for A in C(24)];F=[[A]]
			for E in C(1,kA+1):F.append([A/E for A in Nz(F[-1],R)])
			AE[G]=D,[(A+B,[(B,A)for(B,A)in d(F[A]if B==0 else Nz(F[A],S))if A])for A in C(kA+1)for B in C(kB+1)]
		D,T=AE[G];N=B;O=1024./59.;U=D*O
		for(E,V)in T:
			W=(m-E*59.-E*D)/D if D>0 else 1e9;X=(m-E*59.+al)*O
			for(Q,Y)in V:
				if Q<=W:H=ceil(X-Q*U);N+=Y*(A if H<=0 else AD[H]if H<Ao else B)
		return K(A,N)
	c=[];f=[]
	for(Aq,Be,w,w)in AL[Ad]:
		Ar=L.MO(Be);AF=log2(Ar);z=KN.get((Aq,Ar));At=next((A for A in Bc if A[2]==Aq and A[0]<=AF<=A[1]),H)
		if At is H or not z:continue
		Au,Bf,A0,g,Bg,l,m,Bh,w=At;n=59.+Bg*(g-59.)/96.;Av=log2(Ap[Bh]);Aw=(Av-Bd)/12.;Ax=(Bf+Av)/12.;Ay=G(A*k(48*Ax+B-(Au if A0==Y else 0),n,g,l,m,AZ)*k(12*Ax+L7+C-(Au if A0==R else 0),n,g,l,m,L8)for(A,B,C)in Mr);Az=A_=B
		for(Bi,Bj)in z:B0=Bi+48.*Aw-(AF if A0==Y else B);B1=Bj+12.*Aw-(AF if A0==R else B);Az+=k(B0,n,g,l,m,AZ)*k(B1,n,g,l,m,L8);A_+=k(B0,n,g,l,m,L.Mi)*k(B1,n,g,l,m,L.Mg)
		c.append(Az/(D(z)*Ay));f.append(A_/(D(z)*Ay))
	AG=G(c)/D(c);Bk=G((A-AG)**2 for A in c)/E(1,D(c)-1);Bn=Bk/(AG*AG);AI=G(f)/D(f);Bl=G((A-AI)**2 for A in f)/E(1,D(f)-1);Bo=Bl/(AI*AI);Bp=a(c);Bq=a(f);Br=G(A/(A+.5*(Am[h]if B[0]==1 else An[h]))for B in Z);Bm=AS and e and Al and D(Z)==100 and Am[AU]==0 and An[AU]==0 and E(BY[u],BZ[u],Ba[u],Bb[u])<=1.5 and D(c)==24 and K(c)>=1.5 and K(f)>=1.5;A2=o.get('surv_100',[]);Bs=[A2[A]for(A,B)in d(Z)if B[2]==0]if A2 else[];Bt=[A2[A]for(A,B)in d(Z)if B[2]==1]if A2 else[];return Q(ok=Bm,tower_u5_p27631_r27481_deg8_frec_verified=AS,all_100_above_fb_1024=Al,live_6_deg8_ideals_and_2hop_d2_exact=e,nb_r=AY,b_fb=i)
