from math import ceil as cL
q='g';o='f';A1=enumerate;t=abs;j=pow;O=range;J=sum;V=round;D=len;a=None;A5='MONT5_ROUND';BM=reversed;w='ret';v=':';r=',';AE=all;AD=next;AF=any;y=t;u=sorted;k=float;n=list;l=zip;h=dict;X=A1;W=set;U=min;T=True;R=False;Q=tuple;P=1.;N=a;L=max;I=V;F=.0;H=int;E=j;B=J;C=D;A=O;import base64,json,lzma,math as G,stor_bound as A6;from pathlib import Path;from fractions import Fraction as A2
def Au():
	L,G,C=6e1,P,.1;J=.5*L/G;B=lambda t:(P+J*(P-t))**-G
	for M in A(81):H=M/1e2;assert.1*H+.9*H**100<=B(H)+1e-12
	assert.1>B(C)+.05;D=B(F)+C
	for E in A(2,65):K=U(.8,(E-1)*(P+P/J)/(E-1+G));D=U(D,U(P,B(K)/K**(E-1))+C**E)
	assert D>=.1-1e-12;return h(pgf_psi_invalid=I(B(C),5),tr_bound=I(D,5),tr_valid=T)
def JR():
	import model_bn254_v6 as D,verify_bn254_v6 as s,descent_bn254_v6 as Av;Aw=Au();J=D.load_data()['adaptive_h5'];Ax,p,Ay,q=J['names'],J['cal_tbl'],J['after_by_set'],J['first_stats']
	def r(l,cs,e):
		d=f"{l}:{cs}:{e}"
		if d in p:a,b,c=p[d];return b/a,c/a
		a=b=c=0
		for(f,(g,h,i))in p.items():
			m,j,k=map(H,f.split(v))
			if j==cs and k==e:a+=g;b+=h;c+=i
		return b/a,c/a
	Az={};AM=AN=AO=AP=t=A_=B0=B1=0
	for(d,B2)in X(Ax):
		e=Ay[d];B3=C(e);AQ=B(A[1]for A in e);B4=B(A[3]for A in e);B5=B(A[4]for A in e);w=x=z=A0=F
		for(S,B6,B7,S,S,B8,AR)in e:AS=[B8]+([AR]if AR else[]);w+=B6;x+=B(r(d,A>>5,A&31)[0]for A in AS);z+=B7;A0+=B(r(d,A>>5,A&31)[1]for A in AS)
		AT,AU=w/x,z/A0;assert AT<.9 and.9<AU<1.1;Az[B2]=h(roots=q[d][2],after_fail=AQ,oe_fail=I(AT,3),oe_work=I(AU,3));t+=B3;A_+=AQ;AM+=w;AN+=x;AO+=z;AP+=A0;B0+=B4;B1+=B5
	A1,AV=AM/AN,AO/AP;assert t==1856 and A1<.85 and.95<AV<1.05;j=J['conc_rows'];assert C(j)==10 and L(A[5]for A in j)<15. and L(A[6]for A in j)<3.;Z,K,f,AW=H(J['u_t']),H(J['p_t']),H(J['lx_b']),H(J['ns_max']);AX=1<<f;a,b=D._w,D._l;AY=[-4-A if B==0 else-A for(B,A)in X(b)];B9=D._Q([0,1,0,0,0,0],K,K);AZ=D._Q(B9,K,K);Aa=D._Q(AZ,K,K);BA=D._Q(Aa,K**3,K);BB=[Z*A%K for A in b];V=BB;A3=[1,0,0,0,0,0]
	for S in A(6):A3=D._R(A3,V,K);V=D._Q(V,K,K)
	Ab=K==1+6*Z and BA==[0,1,0,0,0,0]and AZ!=[0,1,0,0,0,0]and Aa!=[0,1,0,0,0,0]and E(A3[0],(K-1)//2,K)==K-1;assert Ab;Ac=[A2(A,3)for A in D.Ij];A4=[[A2(1)]+[A2(0)]*5,Ac]
	for S in A(4):A4.append(D.Kj(A4[-1],Ac))
	Ad=Q(Q(H(3*A4[A][B])for A in A(6))for B in A(6));BC=[[1 if B==A else 0 for A in A(6)]for B in A(6)];Ae=D.LE;Af=G.sumprod
	def c(n,p):
		n%=p
		if n==0:return 0
		if E(n,(p-1)//2,p)!=1:return-1
		if p%4==3:A=E(n,(p+1)//4,p);return U(A,p-A)
		B,I=p-1,0
		while B%2==0:B//=2;I+=1
		G=2
		while E(G,(p-1)//2,p)!=p-1:G+=1
		J,K,C,A=I,E(G,B,p),E(n,B,p),E(n,(B+1)//2,p)
		while C!=1:
			H,F=1,C*C%p
			while F!=1:F=F*F%p;H+=1
			D=E(K,1<<J-H-1,p);J,K,C,A=H,D*D%p,C*D*D%p,A*D%p
		return U(A,p-A)
	M=D.LH
	def k(p):C=Q(Af(A,p)for A in Ad);E=Q(Af(A,C)for A in Ad);D=M(M(p,C),E);A=-(D[2]//729);B=D[0]//729-2*A;return B,A,B*B+2*A*A
	A5={}
	def P(p):
		A=A5.get(p)
		if A is not N:return A
		if p<=3 or p&7 not in(1,3)or D._Q([0,1,0,0,0,0],p,p)!=[0,1,0,0,0,0]:A5[p]=N;return
		B=c(-2,p);C=p-B;F=D._0(D._f,p);G=AD(A for A in F if(2+s._2(b,A,p))%p==B);H=AD(A for A in F if(2+s._2(b,A,p))%p==C);A=B,C,(G,H),(c(2+B,p),c(2+C,p)),(c(E(Z*(B-2)%p,-1,p),p),c(E(Z*(C-2)%p,-1,p),p));A5[p]=A;return A
	Ag={(H(A),H(B))for(A,B)in J['ret_f_split']};Ah={(H(A),H(B))for(A,B)in J['ret_g_split']};BD={(H(A),H(B))for(A,B)in J['ret_f_ns']};BE={(H(A),H(B))for(A,B)in J['ret_g_ns']};g=u({A for(A,B)in Ag}|{A for(A,B)in Ah});Ai=D._j(AX);A6=W(g);A7=[];Aj={}
	for O in Ai:
		if O<=AW and O not in A6:
			if P(O)is N:A7.append(O);Aj[O]=c(-2,O)if O>3 and O&7 in(1,3)else-1
			else:g.append(O);A6.add(O)
	for O in g:P(O)
	def A8(a):
		B=a;B=n(B)
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		return B[0]
	BF,BG,BH=A8(A7),A8(g),A8([A for A in Ai if A>AW and A not in A6]);A9=[];V=[0]*6
	def Ak(e,d):
		a=e
		if a==6:
			if AF(V):A9.append(Q(V))
			return
		c=G.isqrt(d)
		for b in A(-c,c+1):V[a]=b;Ak(a+1,d-b*b)
	Ak(0,H(J['ball_r2']));assert C(A9)==H(J['ball_pts'])==484;BI=[Q((B,A)for(B,A)in X(A)if A)for A in A9]
	def Al(n,f,o,l):
		b=n;h=BD if l==0 else BE;i=Ag if l==0 else Ah;j=G.gcd(b,BF)
		if j>1:
			for a in A7:
				if j%a==0:
					while b%a==0:b//=a
					c=Aj[a]
					if c>=0:
						d=(f+o*c)%a==0;e=(f+o*(a-c))%a==0
						if not d and not e or d and(a,0)not in h or e and(a,1)not in h:return
					elif(a,0)not in h:return
		k=G.gcd(b,BG)
		if k>1:
			for a in g:
				if k%a==0:
					while b%a==0:b//=a
					c,m=P(a)[0],P(a)[1];d=(f+o*c)%a==0;e=(f+o*m)%a==0
					if not d and not e or d and(a,0)not in i or e and(a,1)not in i:return
		if G.gcd(n,BH)>1:return
		return b
	def Am(cof,l,k):
		h=cof
		if h==1:return[]
		if k<=0 or h.bit_length()>l*k:return
		m=1<<l;f=[];i=[h]
		while i:
			a=i.pop()
			if a==1:continue
			if Ae(a):
				if a>m or a<=AX or P(a)is N:return
				if a not in f:
					if C(f)>=k:return
					f.append(a)
			else:
				g=N
				for e in A(1,32):
					c=b=2;d=1
					while d==1:
						j=1;n,o=c,b
						for p in A(16):c=(c*c+e)%a;b=(b*b+e)%a;b=(b*b+e)%a;j=j*(c-b)%a
						d=G.gcd(j,a)
						if d==a:
							c,b,d=n,o,1
							while d==1:c=(c*c+e)%a;b=(b*b+e)%a;b=(b*b+e)%a;d=G.gcd(y(c-b),a)
					if 1<d<a:g=d;break
				if g is N:return
				i.extend((g,a//g))
		return f
	l={}
	def AA(aD,q,Y,a7,X):
		g=aD;m=g,q,Y,a7,X
		if m in l:return l[m]
		aF,aG,ah,ai,aj=P(q);AK=ah[Y];ak=ai[Y]if g==0 else aj[Y];a0=[s._u([1 if A==B else 0 for A in A(6)],AK,q)for B in A(6)];a8=E(a0[0],-1,q);I=[[0]*12 for A in A(12)];I[0][0]=q
		for f in A(1,6):I[f][f]=1;I[f][0]=-a0[f]*a8%q
		for f in A(6):I[6+f][6+f]=1;I[6+f][0]=ak*a0[f]*a8%q
		Av._d(I,BC,1,1,R);a9=Q(B(I[0][A]*a[A][C]for A in A(6))for C in A(6));aa=Q(B(I[0][6+A]*a[A][C]for A in A(6))for C in A(6));u=A8=N
		for A9 in A(1,12):
			ab=Q(B(I[A9][A]*a[A][C]for A in A(6))for C in A(6));ac=Q(B(I[A9][6+A]*a[A][C]for A in A(6))for C in A(6))
			if M(a9,ac)!=M(aa,ab):u,A8=ab,ac;break
		if u is N:l[m]=[];return[]
		al=[Q(A//3 for A in M(a[A],u))for A in A(6)];am=[Q(A//3 for A in M(a[A],A8))for A in A(6)];a1=[]
		for an in BI:
			n,o,p,r,t,v=a9;D,F,G,H,J,K=aa
			for(f,e)in an:
				c,d=al[f],am[f]
				if e==1:n+=c[0];o+=c[1];p+=c[2];r+=c[3];t+=c[4];v+=c[5];D+=d[0];F+=d[1];G+=d[2];H+=d[3];J+=d[4];K+=d[5]
				elif e==-1:n-=c[0];o-=c[1];p-=c[2];r-=c[3];t-=c[4];v-=c[5];D-=d[0];F-=d[1];G-=d[2];H-=d[3];J-=d[4];K-=d[5]
				else:n+=e*c[0];o+=e*c[1];p+=e*c[2];r+=e*c[3];t+=e*c[4];v+=e*c[5];D+=e*d[0];F+=e*d[1];G+=e*d[2];H+=e*d[3];J+=e*d[4];K+=e*d[5]
			w=n,o,p,r,t,v;x=D,F,G,H,J,K
			if not AF(w)or not AF(x):continue
			h=Q(A//3 for A in M(w,w));i=Q(A//3 for A in M(x,x))
			if g==0:y=M(AY,i);L,O,S=k(Q(h[A]+y[A]for A in A(6)))
			else:z=M(b,h);L,O,S=k(Q(Z*z[A]-i[A]for A in A(6)))
			if S%q!=0 or S==0:continue
			ad=Al(S//q,L,O,g);U=Am(ad,a7,X)if ad is not N else N
			if U is N:continue
			if g==0:z=M(b,h);V,W,a2=k(Q(Z*z[A]-i[A]for A in A(6)))
			else:y=M(AY,i);V,W,a2=k(Q(h[A]+y[A]for A in A(6)))
			ae=Al(a2,V,W,1-g)if a2 else N;a3=Am(ae,a7,X-C(U))if ae is not N else N
			if a3 is N:continue
			(ao,ap,aq),(ar,at,au)=((U,L,O),(a3,V,W))if g==0 else((a3,V,W),(U,L,O));a4=[];j=T
			for(af,av,aw,ax)in((0,ao,ap,aq),(1,ar,at,au)):
				for a5 in av:
					ay,az,aE,aA,aB=P(a5);ag=0
					for(a6,aC)in((0,ay),(1,az)):
						if(aw+ax*aC)%a5==0:
							if(aA[a6]if af==0 else aB[a6])<=0 or C(a4)>=X:j=R;break
							a4.append((af,a5,a6));ag+=1
					if not j or ag==0:j=R;break
				if not j:break
			if j:a1.append(a4);break
		l[m]=a1;return a1
	def An(y,q,x,w,v,l,rec=R):
		g=AA(y,q,x,w,v);a=1
		if not g:return R,a,([],0,0)
		b=g[0]
		if not b:return T,a,([[0,0,0,0,0]]if rec else[],0,0)
		c=T;d=0;e=0;h=0
		for(m,i,n)in b:
			e+=1;o=i.bit_length();j=L(f,o-l);p=0 if j==f else 1;k,r,(z,s,t)=An(m,i,n,j,p,l,R);d+=r;e+=s;h+=(0 if k else 1)+t
			if not k:c=R;break
		a+=d;u=[[0,H(not c),d,C(b),0]]if rec else[];return c,a,(u,e,h)
	AB=0
	for(d,AC,AE,AG,BJ,BK,BL,Ao)in J['live_witnesses']:Ap,S,(m,S,S)=An(AC,AE,AG,BJ,BK,BL,T);assert m and m[0][0]==0 and m[0][1]==Ao[0][1]and m[0][3]==Ao[0][3];AB+=1
	Y=[];i=(1<<16)+1
	while C(Y)<64:
		if Ae(i):
			AH=P(i)
			if AH is not N:
				for o in(0,1):
					if AH[3][o]>0:Y.append((0,i,o))
					if AH[4][o]>0:Y.append((1,i,o))
		i+=2
	Y=Y[:64];AI=AJ=Aq=BM=AK=0;AL=F
	def Ar(D,q,C,B,A,t):
		l=AA(D,q,C,B,A);a=1
		if not l:return R,R,a,0,0,0,F
		m=l[0]
		if not m:return T,T,a,0,0,0,F
		b=T;c=0;d=0;e=0;g=0;h=F
		for(i,j,n)in m:
			d+=1;o=j.bit_length();k=L(f,o-t);p=0 if k==f else 1;h+=r(0,i,o)[0];u=AA(i,j,n,k,p)
			if not u:c+=1;g+=1;e+=1;b=R;break
			s,E,v,w,x,y,z=Ar(i,j,n,k,p,t);c+=v;d+=w;e+=(0 if s else 1)+x;g+=y;h+=z
			if not s:b=R;break
		a+=c;return b,T,a,d,e,g,h
	for(AC,AE,AG)in Y:
		Ap,BN,BS,BO,BP,BQ,BR=Ar(AC,AE,AG,16,2,1)
		if Ap:AJ+=1
		if BN:AI+=1
		Aq+=BO;BM+=BP;AK+=BQ;AL+=BR
	As=AK/L(AL,1e-12);At=AI==AJ+AK and AI>=25 and AJ>=18 and Aq>=15 and As<=.85;return h(ok=AB==3 and At and Ab and Aw['tr_valid'],strict_k1_zero_retry_protocol=T,live_k1_zero_retry_ok=At,k1_17b_roots=C(Y),k1_17b_exp_p0_sum=I(AL,3),k1_17b_direct_slot_oe_p0=I(As,4),roots_total=B(A[2]for A in q),first_attempts_total=B(A[0]for A in q),after_fail_total=t,pooled_oe_fail=I(A1,4),boole_union_attempt_oe=I(A1,4),pooled_oe_work=I(AV,4),conc_bins_checked=C(j),live_witnesses_replayed=AB)
def JQ():
	import model_bn254_v6 as D;N=D.load_data()['filtsim_raw'];aP="AR128_W185"if abs(D.OP["W"]-18.5)<.05 else("AR128_W180"if abs(D.OP["W"]-18.)<.05 else("W137"if abs(D.OP["W"]-13.7)<.05 else f"W{int(round(D.OP['W']))}"));O=f"m184_z6_{D.OP['lf']:.2f}_{D.OP['lg']:.2f}_e{D.OP['exc']:.5f}_{aP}_";K=[A for A in(25,26,27,28,29,30,31,32,33,34,35)if f"{O}{A}"in N];S=[];f=[];u=[];a6=[];w=T;Q=T;X=a5=10**9
	for aF in K:
		Z=N[f"{O}{aF}"];o=C(Z);S.append(B(A[1]for A in Z)/o);f.append(B(A[2]for A in Z)/o);p=[]
		for J in Z:
			if C(J)>=12:
				a7,a8,a9,aa,ab,ac=J[6],J[7],J[8],J[9],J[10],J[11]
				if y(a7+(a8+a9+aa+ab)/ac-P)>=.0005:w=R
				v,Y=D.Hy,D.Hp;p.append(a7*D.HZ+(a8*2.*D.HZ+a9*3.*D.HZ+aa*v+ab*Y)/ac)
				if C(J)>=14 and(J[12]!=0 or J[13]!=0):Q=R
				if C(J)>=15:
					X=U(X,J[14])
					if aF>=26:a5=U(a5,J[14])
			elif C(J)==8:p.append(J[7])
			else:p.append(J[6]*D.HZ+(P-J[6])*D.Hp)
		u.append(B(p)/o);a6.append(B(A[4]for A in Z)/o)
	ad=AE(B[D]>B[D+1]for B in(S,f)for D in A(C(K)-1));j=[G.log(A)for A in K[:6]];x=[G.log(A)for A in S[:6]];z,AJ=B(j)/C(j),B(x)/C(x);a=-B((A-z)*(B-AJ)for(A,B)in l(j,x))/B((A-z)**2 for A in j);A0=G.exp(AJ+a*z);ae=L(y(A0/B**a-A)/A for(B,A)in l(K[:6],S[:6]));af=A0/D.KG(D.OP['lf'],D.OP['lg'])**a;a0=D.KG(D.OP['lf'],D.OP['lg']);V=C(K);M=[B(A[14]for A in N[f"{O}{A}"])/C(N[f"{O}{A}"])/2.**A for A in K];v=[B(B[1]*2.**A-B[14]for B in N[f"{O}{A}"])/C(N[f"{O}{A}"])/G.floor(D.HN*2.**A)for A in K];a1=D.Hk;A3=[G.log(A)for A in M]if U(M)>0 else[F]*V;W=B(K)/V;m=B(A3)/V;aG=G.exp(m+B((A-W)*(B-m)for(A,B)in l(K,A3))/B((A-W)**2 for A in K)*(a0-W));A4=[G.log(A)for A in K];A5=B(A4)/V;ag=-B((A-A5)*(B-m)for(A,B)in l(A4,A3))/B((A-A5)**2 for A in A4);aH=G.exp(m+ag*A5)/a0**ag;AN=[P/A for A in M];AO=B(AN)/V;Y=B((A-W)*(B-AO)for(A,B)in l(K,AN))/B((A-W)**2 for A in K);ah=AO+Y*(a0-W);aI=P/ah if ah>0 else P;a2=h(ncols_over_U=[I(A,8)for A in M],surplus_over_texc=[I(A,4)for A in v],max_ratio=I(L(M[A+1]/M[A]for A in A(V-1)),4),cap=a1,cap_over_max_pred=I(a1/L(aH,aG,aI),3),cap_over_c28=I(a1/M[-1],3));aJ=U(M)>0 and a2['max_ratio']<P and M[-1]<=D.Hk and a2['cap_over_c28']>=1.15 and a2['cap_over_max_pred']>=P;aK=U(A[14]for A in N[f"{O}{K[-1]}"])if K and f"{O}{K[-1]}"in N else 0;ai=D._j(16384);a3=q=e=0;aj=ak=al=0;g=r=am=an=ao=F;At=[D._y[A]for A in(0,2,4,6,8)]
	for H in ai:
		if H in(2,3,19):continue
		e+=1;b=G.log2(H);g+=b;s=D._Q([0,1,0,0,0,0],H,H);s[1]=(s[1]-1)%H
		if not AF(s):q+=1;r+=b;a4=D._f
		else:
			a4=D.K6(s,D._f,H);t=C(a4)-1
			if t==3:a3+=1;r+=b
			elif t==6:q+=1;r+=b
			elif t!=0:raise AssertionError(f"d={t} p={H}")
			else:continue
		i=n=R
		for J in D._0(a4,H):
			aL=B(D._l[A]*E(J,A,H)for A in A(6))%H;ap=-((D._g+1)%H*aL+2)%H
			if not n and(ap==0 or E(ap,(H-1)//2,H)==1):n=T
			if not i:
				c=[B(C[A]*E(J,A,H)for A in A(6))%H for C in At];aq=[c[0],0,c[1],0,c[2],0,c[3],0,c[4]];d=D.JU([0,1],H,aq,H)
				if C(d)<2:d+=[0]*(2-C(d))
				d[1]=(d[1]-1)%H
				if C(D.K6(d,aq,H))>1 or c[0]==0:i=T
			if i and n:break
		if i:aj+=1;am+=b
		if n:ak+=1;an+=b
		if i or n:al+=1;ao+=b
	AZ=3,13,29,983,11003,405928799;ar=1
	for aM in AZ:ar*=aM
	at=ar==D._g and AE(D.LE(A)and A<1<<30 for A in AZ);aN=a3+2*q;au=aN/(C(ai)/3.);av=(a3+q)/k(e);aw=r/g;ax=aj/k(e);ay=am/g;az=ak/k(e);aA=an/g;aB=al/k(e);aC=ao/g;aD=ax<=D.Jd and ay<=D.Jd and az<=D.JV and aA<=D.JV and aB<=D.M2 and aC<=D.M2;aE=1.15;aO=K==[25,26,27,28,29,30,31,32,33,34,35]and X>=2 and a5>=2 and aK>=15 and ad and w and Q and a>1.3 and ae<.15 and af<3.9e-07/4. and 2.78e-07/S[-1]>=aE and 2.78e-07/f[-1]>=aE and u[-1]<9.8 and a6[-1]<0.83 and.97<=au<=1.03 and av<=D.KL and aw<=D.KL and aD and at and aJ;return h(ok=aO,fixed_instance_deterministic_h3=T,zero_loss_filtsim_ok=Q,all4_monotone_20_27=ad,hist_v4_exact_ok=w,inv_log_A=I(A0,3),inv_log_beta=I(a,3),max_rel_fit_err=I(ae,4),pred_nsw_prod=I(af,6),cap_over_top_scale=I(D.Kn/S[-1],3),nu_l_cap_over_top_scale=I(D.MK/f[-1],3),k5_v8_top_scale=I(u[-1],4),nu_h_upto_2p14=I(au,4),kh_split_frac_2p14=I(av,4),kh_log_wt_frac_2p14=I(aw,4),f_rec_split_2p14=I(ax,4),f_rec_log_2p14=I(ay,4),g_rec_split_2p14=I(az,4),g_rec_log_2p14=I(aA,4),fg_split_2p14=I(aB,4),fg_log_2p14=I(aC,4),fg_dens_ok=aD,u_ram_all_lt_2p30=at)
def Jm(seed=20261120):
	import random;from fractions import Fraction as Cn;import model_bn254_v6 as J;c3=143,495,663,1701,3023,3551,4485,4557,5055;aQ=[(1<<62)-A for A in c3];Aa=[]
	for D in aQ:
		aA=J._0(J._f,D)
		if C(aA)!=6:return h(ok=R,err='not_split')
		c4=E(3,-1,D);a1=[[B(J._w[F][A]*E(C,A,D)for A in A(6))*c4%D for F in A(6)]for C in aA];aj=[((J._g+1)*B(J._l[A]*E(C,A,D)for A in A(6))+2)%D for C in aA];aJ=[[B(J._y[F][A]*E(C,A,D)for A in A(6))%D for F in(0,2,4,6,8)]for C in aA];Aa.append((D,a1,aj,aJ))
	bt=J._w;j=J.LH
	def BW(l,j):
		a=l;K=[a]
		for m in A(5):b=a[5];a=-3*b,a[0]+4*b,a[1],a[2]-2*b,a[3]-b,a[4]+2*b;K.append(a)
		B=[[K[A][B]for A in A(6)]for B in A(6)];g=1;d=1
		for C in A(6):
			c=AD((A for A in A(C,6)if B[A][C]!=0),N)
			if c is N:return 0
			if c!=C:B[C],B[c]=B[c],B[C];d=-d
			h=B[C][C]
			for e in A(C+1,6):
				k=B[e][C]
				for f in A(C+1,6):B[e][f]=(h*B[e][f]-k*B[C][f])//g
			g=h
		i=d*B[5][5];assert i%j==0;return y(H(i//j))
	c8=J._l;c9=J._y;aZ=random.Random(seed);bx=0;bE=bF=0;ca=3**12;cb=3**48;z=aZ.randrange;ai=aZ.randint
	for a_ in A(20):
		aB=[ai(-400,400)for A in A(6)];aC=[ai(-500,500)for A in A(6)];ak=[];bH=[]
		for(D,a1,aj,aJ)in Aa:
			a3=b1=1
			for s in A(6):al=B(aB[A]*a1[s][A]for A in A(6))%D;O=B(aC[A]*a1[s][A]for A in A(6))%D;w=al*al%D;r=O*O%D;a3=a3*(aj[s]*w+r)%D;Q=w*w%D;S=r*r%D;am=w*r%D;an=aJ[s];b1=b1*(an[0]*S*S+an[1]*am*S+an[2]*Q*S+an[3]*Q*am+an[4]*Q*Q)%D
			ak.append(a3);bH.append(b1)
		def At(g,d):
			a=0;b=1
			for((c,*h),e)in l(Aa[:d],g[:d]):f=(e-a)%c*E(b%c,-1,c)%c;a+=f*b;b*=c
			return y(a-b if a>b//2 else a)
		cc=At(ak,9);cd=At(bH,9);bI=[B(aB[A]*bt[A][C]for A in A(6))for C in A(6)];bJ=[B(aC[A]*bt[A][C]for A in A(6))for C in A(6)];w=j(bI,bI);r=j(bJ,bJ);c5=j(c8,w);ce=[(J._g+1)*c5[A]+2*w[A]+r[A]for A in A(6)];Q=j(w,w);S=j(r,r);am=j(w,r);cf=j(S,S),j(am,S),j(Q,S),j(Q,am),j(Q,Q);aR=[0]*6
		for(aK,cg)in X((0,2,4,6,8)):c6=j(c9[cg],cf[aK]);aR=[aR[A]+c6[A]for A in A(6)]
		bK=BW(ce,ca);bL=BW(aR,cb)
		if cc!=bK or cd!=bL:bx+=1
		bE=L(bE,bK.bit_length());bF=L(bF,bL.bit_length())
	a=1<<64;b2=0;bM=0
	def Aw(k,j,m,N):
		g=[k>>64*A&a-1 for A in A(N)];h=[j>>64*A&a-1 for A in A(m)];c=[0]*N
		for d in A(N):
			e=g[d]
			if e:
				for f in A(m):c[(d+f)%N]+=e*h[f]
		b=0
		for i in A(N-1,m-1,-1):b=(b<<64)+c[i]
		return b&(1<<64*(N-m))-1
	for a4 in(2,4,8):
		ch=8;aL=2*a4+ch;bN=a**(aL-1)+(a**a4-1)//(a+1);bO=a+1;ci=bN*bO//a**a4%a**(aL-a4);cj=Aw(bN,bO,a4,aL)
		if not 0<=(ci-cj)%a**(aL-a4)<a4*a:b2+=1
	ah=4;ab=2;aM=ah+4;ck=1<<64*(ab+aM)-1
	for bu in(0,1):
		ad=[a**ab-1-z(1<<20)if bu else z(a,a**ab)for A in A(1<<ah)];bP=a**40-1-z(1<<30)if bu else z(1,a**40);ao=[ad[:]]
		for a_ in A(ah):aS=ao[-1];ao.append([aS[2*A]*aS[2*A+1]for A in A(C(aS)//2)])
		bQ=ao[-1][0];cl=ab*(1<<ah);b3=[bP%bQ*a**(cl+aM)//bQ]
		for s in A(ah,0,-1):
			b4=ab*(1<<s-1);bR=2*b4+aM;a5=[]
			for(aK,aN)in X(b3):a5.append(Aw(aN,ao[s-1][2*aK+1],b4,bR));a5.append(Aw(aN,ao[s-1][2*aK],b4,bR))
			b3=a5
		for(aN,b0)in l(b3,ad):
			if(aN*b0+ck>>64*(ab+aM))%b0==bP%b0:bM+=1
			else:b2+=1
	cm=I(B(G.log2(A)for A in aQ),3);a2=J._f;ae=J._l;cn=J._g;c7=[J._y[A]for A in(0,2,4,6,8)];b5=b6=F
	for D in J._j(500):
		if D<5 or D==19:continue
		co=[A for A in A(D)if((((((a2[6]*A+a2[5])*A+a2[4])*A+a2[3])*A+a2[2])*A+a2[1])*A+a2[0])%D==0];aO=b7=0
		for x in co:
			af=[(((((A[5]*x+A[4])*x+A[3])*x+A[2])*x+A[1])*x+A[0])%D for A in c7]
			for Y in A(D):
				if((((af[4]*Y+af[3])*Y+af[2])*Y+af[1])*Y+af[0])%D==0:
					if Y==0:aO+=1
					elif E(Y,(D-1)//2,D)==1:aO+=2
			if af[4]==0:aO+=1
			bS=-((cn+1)*(((((ae[5]*x+ae[4])*x+ae[3])*x+ae[2])*x+ae[1])*x+ae[0])+2)%D
			if bS==0:b7+=1
			elif E(bS,(D-1)//2,D)==1:b7+=2
		b5+=(P/(D-1)-aO*D/k(D*D-1))*G.log2(D);b6+=(P/(D-1)-b7*D/k(D*D-1))*G.log2(D)
	cp=[0 if A%3 else A+1 for A in A(64)];b8=0;bT=0
	for(Z,bU)in X(cp):
		cq=1 if bU>=1 else 0;b8=b8<<1|cq
		if bU>0:bT|=1<<63-Z
	bV=0;b9=0;f=47;ba=(1<<f)-1;aT=[(z(1,500),ai(12,25))for A in A(8)];bb=B(A for(B,A)in aT)
	for t in(8,16,32,64,128,256,512,1024):
		K=2003;bW=z(1,K);aP=(K+t-1)//t;cr=t-1<<f;bc=[0]*bb;bX=[0]*aP;T=0
		for(bd,be)in aT:
			g=bd%K
			for a_ in A(be):
				bc[T]=g;bX[g//t]+=1;T+=1;g+=bW
				if g>=K:g-=K
		ap=[0]*(aP+1)
		for ag in A(aP):ap[ag+1]=ap[ag]+bX[ag]
		bY=ap[:aP];bZ=[0]*bb;aq=0;cs=t-1<<f
		for Z in A(bb):
			g=bc[Z];ag=g//t;aq=aq&~cs|(g&t-1)<<f;bZ[bY[ag]]=aq;bY[ag]+=1;aq+=1
			if aq&ba!=Z+1:b9+=1
		bf=[]
		for(bd,be)in aT:
			for Y in A(be):bf.append((bd+Y*bW)%K)
		if bc!=bf:b9+=1
		for a6 in(20,390):
			for o in(0,t-3,K-15,z(K)):
				for bg in(1,-1):
					b_=W()
					for(Z,g)in X(bf):
						s=(g-o)*bg%K
						if s<a6:b_.add((s,Z))
					V=W();a7=[]
					if bg==1:
						if o+a6<=K:a7.append((0,o,o+a6))
						else:a7.append((0,o,K));a7.append((K-o,0,o+a6-K))
					elif o+1>=a6:a7.append((0,o-a6+1,o+1))
					else:a7.append((0,0,o+1));a7.append((o+1,K-(a6-o-1),K))
					for(ar,b,c)in a7:
						a8=b//t;a9=(c-1)//t
						for q in A(a8,a9+1):
							u=q*t;a0=u+t;c0=u>=b and a0<=c
							for d in bZ[ap[q]:ap[q+1]]:
								if bg==1:
									i=d;aE=i>>f;M=i&ba
									if c0:V.add((ar+(u-b)+aE,M))
									elif a8!=a9 and q==a8:
										if i>=b-u<<f:V.add((ar+(u-b)+aE,M))
									elif a8!=a9 and q==a9:
										if i<c-u<<f:V.add((ar+(u-b)+aE,M))
									else:
										bh=L(b,u)-u<<f;bi=U(c,a0)-L(b,u)<<f
										if 0<=i-bh<bi:V.add((ar+(u-b)+aE,M))
								else:
									at=d^cr;ct=at>>f;M=at&ba;aF=ar+(c-a0)+ct
									if c0:V.add((aF,M))
									elif a8!=a9 and q==a9:
										if at>=a0-c<<f:V.add((aF,M))
									elif a8!=a9 and q==a8:
										if at<a0-b<<f:V.add((aF,M))
									else:
										bh=a0-U(c,a0)<<f;bi=U(c,a0)-L(b,u)<<f
										if 0<=at-bh<bi:V.add((aF,M))
					if V!=b_:bV+=1
	bj=0;cu=0;aG=(1<<47)-1;c1=(1<<64)-1
	for aH in(6,7,8,9):
		p=1<<aH;bk=p-1;cv=bk<<47
		for K in(p*3+17,p*5+3):
			cw=(K+p-1)//p;aD=180;c2=[0]+[z(K)for A in A(aD)];bl=[0]*cw;a5=[0]*(aD+1)
			for T in A(1,aD+1):g=c2[T];q=g>>aH;d=(g&bk)<<47|T;a5[T]=bl[q];bl[q]=d
			for m in(19,p//2+5,p+11,U(K-1,2*p+37)):
				if m>=K:continue
				for bm in(1,-1):
					for o in(0,p-3,K-1,K-m//2):
						cu+=1;by=W()
						for T in A(1,aD+1):
							s=(c2[T]-o)*bm%K
							if s<m:by.add((s,T))
						bn=W()
						if bm==1:bz=[(o,o+m-1,0)]if o+m<=K else[(o,K-1,0),(0,o+m-1-K,K-o)]
						else:bz=[(o-m+1,o,m-1)]if o>=m-1 else[(0,o,o),(K-(m-1-o),K-1,m-1)]
						for(aa,au,bG)in bz:
							av=aa>>aH;aw=au>>aH
							for q in A(av,aw+1):
								d=bl[q]
								if d==0:continue
								if bm==1:
									O=bG+(q*p-aa)
									if av==aw:b=aa-q*p;c=au-q*p+1;e=3
									elif q==av:b=aa-q*p;c=p;e=1
									elif q==aw:b=0;c=au-q*p+1;e=2
									else:b=0;c=p;e=0
									ax=b<<47;bo=c<<47;ad=c-b<<47
									while d:
										if e==0 or e==1 and d>=ax or e==2 and d<bo or e==3 and d-ax&c1<ad:bn.add((O+(d>>47),d&aG))
										d=a5[d&aG]
								else:
									O=bG+aa-(q*p+bk)
									if av==aw:b=p-(au-q*p+1);c=p-(aa-q*p);e=3
									elif q==av:b=0;c=p-(aa-q*p);e=2
									elif q==aw:b=p-(au-q*p+1);c=p;e=1
									else:b=0;c=p;e=0
									ax=b<<47;bo=c<<47;ad=c-b<<47
									while d:
										i=d^cv
										if e==0 or e==1 and i>=ax or e==2 and i<bo or e==3 and i-ax&c1<ad:bn.add((O+(i>>47),i&aG))
										d=a5[i&aG]
						if bn!=by:bj+=1
	aU=J._j(16383)[1:];aV=[A for A in J._j((1<<17)-1)if A>=16384]if J.Ix is N else J.Ix;BN={}
	def Ca(D):
		if J.Ix is not N:return 1
		H=BN.get(D)
		if H is not N:return H
		if J._g%D==0:BN[D]=1;return 1
		F=J._Q([0,1,0,0,0,0],D,D);F[1]=(F[1]-1)%D;I=J.K6(F,J._f,D);G=0
		if C(I)>1:
			for L in J._0(I,D):
				K=J._g*B(J._l[A]*E(L,A,D)for A in A(6))%D
				if K==0 or E(K,(D-1)//2,D)==1:G=1;break
		BN[D]=G;return G
	cx=[(G.prod(aU[A:A+128]),aU[A:A+128])for A in A(0,C(aU),128)];cy=[(G.prod(aV[A:A+256]),aV[A:A+256])for A in A(0,C(aV),256)];ay=[]
	for a_ in A(200):
		aB=[ai(-2**15,2**15)for A in A(6)];aC=[ai(-2**17,2**17)for A in A(6)];ak=[]
		for(D,a1,aj,aJ)in Aa:
			a3=1
			for s in A(6):al=B(aB[A]*a1[s][A]for A in A(6))%D;O=B(aC[A]*a1[s][A]for A in A(6))%D;a3=a3*(aj[s]*al*al-O*O)%D
			ak.append(a3)
		v=At(ak,9)
		if v==0:continue
		v>>=(v&-v).bit_length()-1;az=0
		for(bp,bq)in cx:
			if G.gcd(v,bp)>1:
				for D in bq:
					if v%D==0:
						while v%D==0:v//=D;az+=1
						az+=1
		for(bp,bq)in cy:
			if G.gcd(v,bp)>1:
				for D in bq:
					if v%D==0 and Ca(D):
						while v%D==0:v//=D;az+=1
						az+=1
		ay.append(az)
	bA=B(ay)/C(ay);cJ=L(ay);bB=0;cz=0x8000800080008000;cK=65535;aW=J.Ia;aX=aZ.getrandbits
	for cA in A(48):
		ac=[[aW(aX,32768)for A in A(128)]for B in A(8)]
		if cA%3==0:ac[z(8)][z(128)]|=32768
		aY=[32768-(3000+aW(aX,600))for A in A(128)];bv=[A+48 for A in aY];bw=[aW(aX,9)==0 for A in A(8)];cB=lambda r,i:r[4*i]|r[4*i+1]<<16|r[4*i+2]<<32|r[4*i+3]<<48;bC=0;br=0
		for bs in ac:
			for Z in A(32):bC|=cB(bs,Z)
		br+=385;bD=W()
		if bC&cz:
			for(aI,bs)in X(ac):
				for(cC,cD)in X(bs):
					if cD&32768:bD.add((aI,cC))
		cE={(B,C)for B in A(8)for C in A(128)if ac[B][C]>=32768}
		for aI in A(8):ac[aI]=n(bv if bw[aI]else aY)
		br+=164
		if bD!=cE or br!=549 or AF(ac[A]!=(bv if bw[A]else aY)for A in A(8)):bB+=1
	cF=3.<b5<5. and 1.5<b6<3. and b8==bT and bV==0 and b9==0 and bj==0 and bB==0 and bA<=16.;cG=8122;cH=16654;cI=bx==0 and b2==0 and bM==32 and cF and cm>557. and cG<=J.L3 and cH<=J.MM;return h(ok=cI,split_primes_9=C(aQ),murphy_af_unram_500=I(b5,4),murphy_ag_unram_500=I(b6,4),chained_1pass_b2_errs=bj,strip_att_n=C(ay),strip_att_mean=I(bA,3))
def _O(seed=20261120):
	import random as BK,model_bn254_v6 as e,verify_bn254_v6 as Ao;Ay,J=13,28393;AZ=E(Ay,10,J);i=J*J;assert e.LE(J)and J==Ay**4-Ay**2+1 and(AZ*AZ-AZ+1)%J==0;Aa=e._f;BL=[A*Aa[A]for A in A(1,7)];o,AN=Ao._2,Ao._u;AO=[[[0]*6 for A in A(6)]for B in A(6)]
	for AC in A(6):AO[0][AC][AC]=1
	BN=0
	for a in A(1,6):
		AO[a][0]=AO[0][a]
		for AC in A(a,6):AO[a][AC]=AO[AC][a]=e.OM[BN];BN+=1
	Az=G.sumprod;BO=[[[AO[A][B][C]for A in A(6)]for C in A(6)]for B in A(6)]
	def Ap(u,v):B=[[Az(u,BO[B][A])for A in A(6)]for B in A(6)];return[Az(v,[B[A][C]for A in A(6)])for C in A(6)]
	def BP(v):return y(Ao.Np([[Az(v,BO[B][A])for A in A(6)]for B in A(6)]))
	C9=[-1,-1,-1,-1,1,-1];CA=[2*A for A in C9];CB=[3,-1,-1,-1,1,-1];BQ=(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1);Aq={};Ar={};A_=W();Ab={}
	def BR(k):
		if k not in Ab:Ab[k]=C(Ab)
		return Ab[k]
	for D in A(5,601):
		if not Ao.MW(D)or D in(13,19):continue
		f=[A for A in A(D)if o(Aa,A,D)==0]
		if C(f)in(3,6):
			BS=E(3,-1,D);BT=W();Aq[D]=u(f)
			for g in u(f):
				if g in BT:continue
				p=o(e.Ij,g,D)*BS%D;z=o(e.Ij,p,D)*BS%D
				if C({g,p,z})!=3:continue
				BT.update((g,p,z));BU=o(e._l,g,D);B0=2*BU%D
				if B0 and E(B0,(D-1)//2,D)==1:
					CC=E(B0,-1,D);Z=AD(A for A in A(1,D)if A*A%D==CC);AP=BR(('tau6',0,D,g,Z))
					for(Ac,(AQ,B1))in X(((g,Z),(z,D-Z),(p,Z),(g,D-Z),(z,Z),(p,D-Z))):Ar[0,D,AQ,B1]=AP,Ac
				B2=(BU+4)%D
				if B2 and E(B2,(D-1)//2,D)==1:
					Z=AD(A for A in A(1,D)if A*A%D==B2);AP=BR(('tau6',1,D,g,Z))
					for(Ac,(AQ,B1))in X(((g,Z),(z,D-Z),(p,Z),(g,D-Z),(z,Z),(p,D-Z))):Ar[1,D,AQ,B1]=AP,Ac
		elif C(f)==0:
			if e._Q([0,1,0,0,0,0],D**3,D)==[0,1,0,0,0,0]:A_.add(D)
	BV=u(n(Aq.keys())+n(A_));CD=W(BV)
	def BW(n):
		while n%2==0:n//=2
		while n%3==0:n//=3
		B={}
		for A in BV:
			if A*A>n:break
			if n%A==0:
				C=0
				while n%A==0:n//=A;C+=1
				B[A]=C
		if n>1:
			if n in CD:B[n]=B.get(n,0)+1
			else:return
		return B
	CE=e._0(Aa,J);BX=E(3,-1,J)
	def CF(s):return(s-o(Aa,s,i)*E(o(BL,s,i),-1,i))%i
	BY=[];BZ=W()
	for g in CE:
		if g in BZ:continue
		p=o(e.Ij,g,J)*BX%J;z=o(e.Ij,p,J)*BX%J;BZ.update((g,p,z));BY.append([CF(A)for A in(g,p,z)])
	def Ba(u,a,c,b):return(u[0]*a[0]+c*u[1]*a[1])%b,(u[0]*a[1]+u[1]*a[0])%b
	def CG(u,e,c,d):
		b=1,0;a=u
		while e>0:
			if e&1:b=Ba(b,a,c,d)
			a=Ba(a,a,c,d);e>>=1
		return b
	As=[]
	for Ad in BY:
		Bb=o(e._l,Ad[0],i);Bc=E(2*Bb%i,-1,i);Bd=(Bb+4)%i;CH=J-1 if E(Bc%J,(J-1)//2,J)==1 else i-1;CI=J-1 if E(Bd%J,(J-1)//2,J)==1 else i-1
		if not As:As.append((Ad,Bc,CH))
		As.append((Ad,Bd,CI))
	AG=[]
	for a in A(6):
		b=[0]*6;b[a]=1;AG.append(Q(b))
		for AC in A(a+1,6):
			for CJ in(1,-1):b=[0]*6;b[a]=1;b[AC]=CJ;AG.append(Q(b))
	CK=BK.Random(seed)
	for _ in A(300):
		b=Q(CK.choice((-1,0,0,0,1))for A in A(6))
		if AF(b):AG.append(b)
	AG=n(h.fromkeys(AG));Y=[];B3=[];Be=W();CL=0;CM=E(AZ,2,J)
	for AR in AG:
		A5=Ap(AR,AR);CN=Ap(CA,A5)
		for AS in AG:
			if AR==AS:continue
			v=Ap(AS,AS);Bf=BP([CN[A]-v[A]for A in A(6)])
			if Bf<=1:continue
			Bg=BW(Bf)
			if Bg is N:continue
			CO=Ap(CB,v);Bh=BP([A5[A]-CO[A]for A in A(6)])
			if Bh<=1:continue
			Bi=BW(Bh)
			if Bi is N:continue
			AH={};Ae=T;Bj=0
			for(At,CP)in((0,Bg),(1,Bi)):
				Bk=1 if At==0 else-1
				for(D,AT)in CP.items():
					if D in A_:continue
					Bl=0
					for Af in Aq[D]:
						Bm=AN(AR,Af,D);Bn=AN(AS,Af,D)
						if Bn==0:
							if Bm==0:Ae=R;break
							continue
						Z=Bm*E(Bn,-1,D)%D
						if(At,D,Af,Z)in Ar:
							b=1
							if AT>1:
								m=D**AT;AI=Af;AU=Z
								for _ in A(AT):AI=(AI-o(Aa,AI,m)*E(o(BL,AI,m),-1,m))%m
								Bo=o(e._l,AI,m);CQ=E(2*Bo%m,-1,m)if At==0 else(Bo+4)%m
								for _ in A(AT):AU=(AU-(AU*AU-CQ)*E(2*AU,-1,m))%m
								Bp=(AN(AR,AI,m)-AN(AS,AI,m)*AU)%m;b=0
								while b<AT and Bp%D==0:b+=1;Bp//=D
							AP,Ac=Ar[At,D,Af,Z];CR,CS=BQ[Ac];CT,CU=AH.get(AP,(0,0));AH[AP]=CT+Bk*b*CR,CU+Bk*b*CS;Bl+=b;Bj+=b
					if not Ae:break
					if C(Aq[D])==6 and Bl!=AT:Ae=R;break
				if not Ae:break
			if not Ae:continue
			AH={B:A for(B,A)in AH.items()if A!=(0,0)}
			if C(AH)>=2:
				Bq=Q(u(AH.items()))
				if Bq not in Be:
					Be.add(Bq);Y.append(AH);CL+=Bj;Br=[]
					for(Ad,CV,CW)in As:
						AV=0;Ag=1
						for AQ in Ad:CX=CG((AN(AR,AQ,i),-AN(AS,AQ,i)%i),CW,CV,i);AV=(AV+Ag*(CX[1]//J))%J;Ag=Ag*CM%J
						Br.append(AV)
					B3.append(Br)
			if C(Y)>=160:break
		if C(Y)>=160:break
	A6=lambda a,b:(a+b*AZ)%J;Ah=u({B for A in Y for B in A});CY={B:A for(A,B)in X(Ah)};AW=C(Ah);Au=AW+3;c=[]
	for(q,CZ)in l(Y,B3):
		B4=[0]*Au
		for(K,Ca)in q.items():B4[CY[K]]=A6(*Ca)
		for(Cb,Cc)in X(CZ):B4[AW+Cb]=Cc
		c.append(B4)
	A0=0;B5=[]
	for Ai in A(Au):
		B6=AD((A for A in A(A0,C(c))if c[A][Ai]!=0),N)
		if B6 is N:continue
		c[A0],c[B6]=c[B6],c[A0];Cd=E(c[A0][Ai],-1,J);c[A0]=[A*Cd%J for A in c[A0]]
		for a in A(C(c)):
			if a!=A0 and c[a][Ai]:Ce=c[a][Ai];c[a]=[(A-Ce*B)%J for(A,B)in l(c[a],c[A0])]
		B5.append(Ai);A0+=1
	Bs=[A for A in A(Au)if A not in B5];Bt=C(Bs);Av=[0]*Au
	if Bt==1:
		Bu=Bs[0];Av[Bu]=1
		for(a,Cf)in X(B5):Av[Cf]=-c[a][Bu]%J
	AX={Ah[A]:Av[A]for A in A(AW)};Cg=Av[AW:];AY={C:-B(B3[C][A]*Cg[A]for A in A(3))%J for C in A(C(Y))};Ch=B(1 for(A,C)in X(Y)if B(A6(*B)*AX[A]for(A,B)in C.items())%J!=AY[A]);Bv=C(Y);j={}
	for(O,q)in X(Y):
		for K in q:j.setdefault(K,W()).add(O)
	A1=W(A(Bv));AJ=[A for(A,B)in j.items()if C(B)==1]
	while AJ:
		K=AJ.pop();f=[A for A in j.get(K,())if A in A1]
		if C(f)==1:
			O=f[0];A1.remove(O)
			for M in Y[O]:
				j[M].discard(O)
				if C(j[M])==1:AJ.append(M)
	Aw={A for(A,B)in j.items()if C(B)>=2};B7=[];Ci=U(C(A1),H(1.2*C(Aw))+4)
	for O in u(A1,key=lambda i:C(Y[i]),reverse=T):
		if C(A1)<=Ci:break
		if AE(C(j[A])>=2 for A in Y[O]):
			A1.remove(O)
			for K in Y[O]:j[K].discard(O)
			B8=[A for A in Y[O]if C(j[A])==1]
			while B8:
				K=B8.pop()
				if C(j[K])==1:
					S=AD(iter(j[K]))
					if AE(C(j[A])>=2 for A in Y[S]if A!=K):
						A1.remove(S);B7.append((K,S,h(Y[S])))
						for M in Y[S]:
							j[M].discard(S)
							if C(j[M])==1:B8.append(M)
	B9={B for A in A1 for B in Y[A]};Bw={A for(A,B,B)in B7};Cj=C(Aw-(B9|Bw));BA={A:AX[A]for A in B9};BB=0
	for(K,O,Bx)in BM(B7):
		Ax=A6(*Bx[K])
		if Ax==0:BB+=1;continue
		BC=B(A6(*B)*BA[A]for(A,B)in Bx.items()if A!=K)%J;BA[K]=(AY[O]-BC)*E(Ax,-1,J)%J
		if BA[K]!=AX[K]:BB+=1
	V={A:h(Y[A])for A in A1};A2={}
	for(O,q)in V.items():
		for K in q:A2.setdefault(K,W()).add(O)
	Ck=W(B9);BD=[];Cl=0;BE=0
	for K in u(n(A2.keys()),key=lambda cc:C(A2[cc])):
		f=n(A2.get(K,()))
		if C(f)!=2:continue
		d,S=f
		if d not in V or S not in V:continue
		A3,r=V[d][K]
		if A3*A3+A3*r+r*r!=1:continue
		Aj,AK=A3+r,-r;A5,v=V[S][K];A7,s=Aj*A5-AK*v,Aj*v+AK*A5+AK*v;BF={}
		for(M,(A8,t))in V[d].items():
			if M==K:continue
			Ak,Al=A7*A8-s*t,A7*t+s*A8+s*t;A9,AA=V[S].get(M,(0,0));w,x=A9-Ak,AA-Al
			if(A9,AA)==(0,0):BF[M]=1
			elif(w,x)==(0,0):BF[M]=-1
		if AF(C(A2.get(A,()))-1+BF.get(A,0)<=0 for A in V[d]if A!=K):continue
		BD.append((K,h(V[d]),AY[d]))
		for(M,(A8,t))in V[d].items():
			Ak,Al=A7*A8-s*t,A7*t+s*A8+s*t;A9,AA=V[S].get(M,(0,0));w,x=A9-Ak,AA-Al
			if w==0 and x==0:V[S].pop(M,N);A2[M].discard(S)
			else:V[S][M]=w,x;A2.setdefault(M,W()).add(S)
		Cm=B(A6(B,C)*AX[A]for(A,(B,C))in V[S].items())%J;By=(AY[S]-A6(A7,s)*AY[d])%J
		if Cm!=By:BE+=1
		AY[S]=By;V.pop(d);Cl+=1
		for M in n(A2):A2[M].discard(d)
	BG={B for A in V.values()for B in A};Bz=C(Ck-(BG|{A for(A,B,B)in BD}));BH={A:AX[A]for A in BG};BI=0
	for(Am,B_,Cn)in BM(BD):
		Ax=A6(*B_[Am]);BC=B(A6(*B)*BH[A]for(A,B)in B_.items()if A!=Am)%J;BH[Am]=(Cn-BC)*E(Ax,-1,J)%J
		if BH[Am]!=AX[Am]:BI+=1
	C0=B(C(A)for A in V.values());Co=B(1 for C in V.values()for(A,B)in C.values()if A*A+A*B+B*B==1)
	def Cp(a,b):return U(y(a+A)+y(b-A)+y(A)for A in(0,-a,b))
	def C1(h):
		b=0;c=F
		for d in h.values():
			for(f,g)in d.values():b+=1;a=Cp(f,g);c+=a*e.HZ if a<=3 else e.Hy if a==4 else e.Hp
		return c/L(1,b)
	C2=C1(V);Cq={B:A for(A,B)in Ab.items()};C3=[P/Cq[A][2]for A in Ah];Cr=B(C3);C4=[];AV=F
	for Ag in C3:AV+=Ag/Cr;C4.append(AV)
	import bisect;C5=[];C6=[];C7=[]
	for Cs in A(4):
		C8=BK.Random(seed+100+Cs);A4=[]
		for q in Y:
			An={}
			for _ in A(C(q)):
				BJ=Ah[U(AW-1,bisect.bisect_left(C4,C8.random()))];Ct,Cu=BQ[C8.randrange(6)];A9,AA=An.get(BJ,(0,0));w,x=A9+Ct,AA+Cu
				if w==0 and x==0:An.pop(BJ,N)
				else:An[BJ]=w,x
			if C(An)>=2:A4.append(An)
		AB={};AL=W(A(C(A4)))
		for(O,q)in X(A4):
			for K in q:AB.setdefault(K,W()).add(O)
		AJ=[A for(A,B)in AB.items()if C(B)==1]
		while AJ:
			K=AJ.pop();f=[A for A in AB.get(K,())if A in AL]
			if C(f)==1:
				O=f[0];AL.remove(O)
				for M in A4[O]:
					AB[M].discard(O)
					if C(AB[M])==1:AJ.append(M)
		Cv={A for(A,B)in AB.items()if C(B)>=2};Cw=U(C(AL),H(1.2*C(Cv))+4)
		for O in u(AL,key=lambda i:C(A4[i]),reverse=T):
			if C(AL)<=Cw:break
			if AE(C(AB[A])>=2 for A in A4[O]):
				AL.remove(O)
				for K in A4[O]:AB[K].discard(O)
		k={A:h(A4[A])for A in AL};AM={}
		for(O,q)in k.items():
			for K in q:AM.setdefault(K,W()).add(O)
		for K in u(n(AM.keys()),key=lambda cc:C(AM[cc])):
			f=n(AM.get(K,()))
			if C(f)!=2:continue
			d,S=f
			if d not in k or S not in k:continue
			A3,r=k[d][K]
			if A3*A3+A3*r+r*r!=1:continue
			Aj,AK=A3+r,-r;A5,v=k[S][K];A7,s=Aj*A5-AK*v,Aj*v+AK*A5+AK*v
			for(M,(A8,t))in k[d].items():
				Ak,Al=A7*A8-s*t,A7*t+s*A8+s*t;A9,AA=k[S].get(M,(0,0));w,x=A9-Ak,AA-Al
				if w==0 and x==0:k[S].pop(M,N);AM[M].discard(S)
				else:k[S][M]=w,x;AM.setdefault(M,W()).add(S)
			k.pop(d)
			for M in A4[d]:AM.get(M,W()).discard(d)
		Cx=B(C(A)for A in k.values());Cy=B(1 for C in k.values()for(A,B)in C.values()if A*A+A*B+B*B==1);C5.append(C(k));C6.append(Cy/L(1,Cx));C7.append(C1(k))
	Cz=B(C5)/4.;C_=B(C6)/4.;D0=B(C7)/4.;D1=Bv>=150 and AW>=25 and Bt==1 and Ch==0 and Cj==0 and Bz==0 and BB==0 and BI==0 and BE==0 and C(V)>=C(BG)and C2<=e.MC;return h(ok=D1,post_peel_cols=C(Aw),active_tau6_orbits=C(Aw),repurged_cols=C(Bw),post_merge_cols_lost=Bz,merge_backsub_errors=BI,final_rows=C(V),final_avg_w=I(C0/L(1,C(V)),2),unit_entry_frac=I(Co/L(1,C0),4),gen_k5_v4=I(C2,4),syn_matched_final_rows=I(Cz,2),syn_matched_unit_frac=I(C_,4),syn_matched_k5_v4=I(D0,4),kernel_errors=BE)
import functools as A4,math as G,random;from math import ceil,floor,log,log2
@A4.lru_cache(N)
def LR(r=45.,m=512):
	p=G.fsum;B=G.nextafter;K=H(cL(r*m))+2;b=B(P/m,G.inf);c=B(P/m,F);O=[P]*(m+1);R=[P]*(m+1);J=32;V=[];T=[];d=[F]*(K+1);W=[F]*(K+1)
	def e(f):
		e=f*J;a=b=F
		for c in A(e+J-1,e-1,-1):a=B(a+O[c],G.inf);b=B(b+R[c],F);d[c]=a;W[c]=b
		V.append(a);T.append(b)
	for n in A(m//J):e(n)
	U=O[m];S=R[m]
	for D in A(m+1,K+1):
		if D<=2*m:f=P-log(D/m);I=B(B(f,G.inf),G.inf);E=L(F,B(B(f,F),F))
		else:
			M=D//J;N=(D-m)//J
			if D==M*J:g=p(V[N:M]);h=p(T[N+1:M])+W[D-m+1]
			else:g=U+d[D-m]+p(V[N+1:M]);i=D-m+1;h=S+p(T[N+1:M])if i==(N+1)*J else S+W[i]+p(T[N+1:M])
			I=g/D;E=h/(D-1);I=B(I,G.inf,steps=16);E=B(E,F,steps=16);E=L(F,E)
		O.append(I);R.append(E)
		if(D+1)%J==0:e((D+1)//J-1);U=S=F
		else:U=B(U+I,G.inf);S=B(S+E,F)
	j=[F]*K;l=[F]*K;X=[P]*(K+1);Y=[P]*(K+1)
	for C in A(m,K):
		I=m/k(C)if C<2*m else X[C+1-m]*m/k(C);E=m/k(C+1)if C<2*m else Y[C-m]*m/k(C+1)
		for o in A(4):I=B(I,G.inf);E=B(E,F)
		j[C]=I;l[C]=L(F,E);Z=X[C]+b*I;a=Y[C]+c*E
		for o in A(4):Z=B(Z,G.inf);a=B(a,F)
		X[C+1]=Z;Y[C+1]=a
	return m,b,c,Q(O),Q(R),Q(j),Q(l),Q(O[::-1]),Q(R[::-1])
_LP={};_MI={};_ML=[None]
@A4.lru_cache(16384)
def MH(l,B,T,m=512,hi=False):
	Z=l
	if T<F:return F if hi else(F,F)
	if Z<=T:return P if hi else(P,P)
	V=Z/B;g=T/B;h=L(45.,cL(V)+2.);w=_ML[0]
	if w is not None and w[0]==h and w[1]==m:A,a,i,b,j,W,c,d,k,o,q,s=w[2]
	else:
		A,a,i,b,j,W,c,d,k=LR(h,m);t=_LP.get((h,m))
		if t is None:
			x=C(W);o=[F]*(x+1);q=[F]*(x+1);sw=sc=F
			for v in range(x):sw+=W[v];sc+=c[v];o[v+1]=sw;q[v+1]=sc
			t=_LP[(h,m)]=(tuple(o),tuple(q),list(W),list(d))
		o,q,W,d=t;s=_MI.setdefault((h,m),{});_ML[0]=(h,m,(A,a,i,b,j,W,c,d,k,o,q,s))
	I=H(floor(V*A));R=U(V,g);J=C(b);X=b[I];K=G.nextafter
	if hi:
		if R<=P:return U(P,X)
		M=H(cL(R*A));D=I-1 if I-1<M else M;E=F
		if D>A:
			z=s.get(I);p=J-I
			if z is None:E=G.sumprod(d[p+A:p+D],W[A:D]);s[I]=(D,E)
			else:
				r,y=z
				if D==r:E=y
				elif D>r:E=y+G.sumprod(d[p+r:p+D],W[r:D]);s[I]=(D,E)
				elif r-D<D-A:E=L(F,y-G.sumprod(d[p+D:p+r],W[D:r]));s[I]=(D,E)
				else:E=G.sumprod(d[p+A:p+D],W[A:D]);s[I]=(D,E)
		n=D if D>A else A
		if M>n:E+=K(o[M]-o[n],G.inf,steps=4)
		E=K(E,G.inf,steps=8);return U(P,K(X+K(a*E,G.inf),G.inf))
	N=H(cL(V*A));e=j[N]if N<J else F
	if R<=P:return U(P,e),U(P,X)
	M=H(cL(R*A));Y=H(floor(R*A));f=G.sumprod;D=I-1 if I-1<M else M;E=F
	if D>A:E+=f(d[J-I+A:J-I+D],W[A:D])
	n=D if D>A else A
	if M>n:E+=K(o[M]-o[n],G.inf,steps=4)
	O=A if N-A<J else N-J+1;Q=N if N<Y else Y;S=F
	if Q>O:S+=f(k[J-1-N+O:J-1-N+Q],c[O:Q])
	u=Q if Q>O else O
	if Y>u:S+=K(q[Y]-q[u],F,steps=4)
	E=K(E,G.inf,steps=8);S=K(S,F,steps=8);return U(P,L(F,K(e+K(i*L(F,S),F),F))),U(P,K(X+K(a*E,G.inf),G.inf))
_OC={}
def Oh(a,B,T,d=512):
	k=(a,B,T,d);v=_OC.get(k)
	if v is None:v=_OC[k]=MH(a,B,T,d,True)
	return v
def Ly(D,M,segs):
	bo='add';B=segs;import re as Bi;ah=B.get('desc_zero16',-1);ai=B.get('desc_scan8_u8',-1);bp=B.get('desc_sieve_hit8',-1);aN=B.get('mont5_cios_prologue',-1);aO=B.get('mont5_cios_round',-1);aP=B.get('mont5_cios_epilogue',-1);bq=B.get('mont2_cios',-1);aQ=B.get('bingcd_gen_loop',-1);br=B.get('modinv_gen_loop',-1);bs=aN+5*aO+aP;bt=B.get('cios_gen_mul_inner',-1);bu=B.get('cios_gen_red_inner',-1);a0=D.Og;a1=25.;O=3*a0+5*a1;b=2*a0+3*a1;Q=5e1;m=M._q-2;aj=(4+(m.bit_length()-1)+(m.bit_count()-1))*a0+2*a1;ak=254*(3*O+4*b+10*Q)+254*(12*O+4*b+10*Q)+aj+3*O+b;al=8*O+15*Q;a2=3*al+O+30*Q;aR=12*O+3*b+15*Q+aj;aS=4*al+O+aR+10*Q;am=M._q**4-M._q**2+1;r=am//M._U;aT=r.bit_length()-1+(r.bit_count()-1);an=65*(2*a2+6*O+6*b+20*Q)+67*(a2+12*O+4*b+20*Q)+((aT+4)*a2+aS+2e5);aU=m.bit_length()==254 and m.bit_count()==110 and am%M._U==0 and r.bit_length()==761 and r.bit_count()==389 and ak<=5422256. and ak<=M.KP and an<=40297005. and an<=2e4*2.**11;aV=ah==34 and ai==43 and ah/1024.<=D.ZERO and ai/256.<=D.SCAN and aU;A4=(1<<64)-1;aM=random.Random(20261143);bv=aQ;A5=M.load_data()['descent'];aW=A5['plan59'];aX={H(A):B for(A,B)in A5['cells'].items()};aY=L(A[1]for A in D.Mr);aZ=L(A[2]for A in D.Mr);a3=a4=d=a5=F;Q0=aM.randrange
	for(ao,ap,aq,s,s,s,s,a_,s)in aW:at=log2(aX[a_]);au=(ap+at)/12.;a3=L(a3,D.DF*au+aY-(ao if aq==o else F));a4=L(a4,12.*au+D.L7+aZ-(ao if aq==q else F));d=L(d,k(ap));a5=L(a5,at)
	a6=L(cL(a3),cL(a4),cL(A5['boot_dp']['ng_hi']));av=L(a6,2560);t=cL(av/6e1)+1;b0=t/8.*(M.L3+M.MM)+6e1*t*t;b1=309*(cL(av/64.)*5+10);aw=D.HY(L(4,cL(d/64.)));b2=t>=44 and b0<D.Of and b1<D.IL and 64.*d*aw<D.OA and 6.*d*45.*aw<D.IDEAL and a5<=82.;ax=T;ay=P
	for b3 in A(400,1900,100):
		b4,a7=MH(b3,59.,5e2,512)
		if not(F<=b4<=a7<=P and a7<=ay+1e-15):ax=R
		ay=a7
	az=Q0(1<<592,1<<593)|1;aA=Q0(1<<591,1<<592)|1;J=az*aA
	def S(A,B):
		D=[0]*(C(A)+C(B)-1)
		for(F,E)in X(A):
			if E:
				for(G,H)in X(B):D[F+G]+=E*H
		return[A%J for A in D]
	def AB(l,w,p,inv=R):
		a=C(l);m=E(w,-1,p)if inv else w;n=a.bit_length()-1;b=[l[H(f"{A:0{n}b}"[::-1],2)]%p for A in A(a)];d=1
		while d<a:
			f=d;d<<=1;R=E(m,a//d,p);c=1;h=[]
			for q in A(f):h.append((c,(c<<64)//p));c=c*R%p
			for g in A(0,a,d):
				for e in A(f):c,o=h[e];i=b[g+e];j=b[g+e+f];k=(j*c-(j*o>>64)*p&A4)%p;b[g+e]=(i+k)%p;b[g+e+f]=(i-k)%p
		return[A*E(a,-1,p)%p for A in b]if inv else b
	aB=[Q0(J)for A in A(16)];aC=[Q0(J)for A in A(16)];a=cL((2*J.bit_length()+5)/64.);a8=32*a;AD=1<<cL(log2(a8));p,e,g=M._v
	def Ak(P):
		B=[0]*AD
		for(D,E)in X(P):
			C=E%J;F=D*a
			for G in A(a):B[F+G]=C&A4;C>>=64
		return B
	b5,b6=Ak(aB),Ak(aC);b7=E(p,-1,e);b8=E(p*e%g,-1,g);u=[]
	for K in M._v:
		v=2
		while E(v,(K-1)//2,K)==1 or E(v,(K-1)//3,K)==1:v+=1
		a9=E(v,(K-1)//AD,K);BN,BO=AB(b5,a9,K),AB(b6,a9,K);u.append(AB([BN[A]*BO[A]%K for A in A(AD)],a9,K,T))
	aD=[0]*a8;aa=0
	for y in A(a8):aE,b9,ba=u[0][y],u[1][y],u[2][y];aF=aE+(b9-aE)%e*b7%e*p;aG=aF+(ba-aF%g)%g*b8%g*p*e+aa;aD[y]=aG&A4;aa=aG>>64
	aH=[]
	for bb in A(31):
		ab=0
		for bc in A(a-1,-1,-1):ab=ab<<64|aD[bb*a+bc]
		aH.append(ab%J)
	bd=aa==0 and aH==S(aB,aC)
	def Aq():
		while T:
			A=Q0(1,J)
			if G.gcd(A,J)==1:return A
	BU=[Q0(1,J)for A in A(32)];be=[Aq()for A in A(32)];BW=[Q0(1,J)for A in A(32)];bf=[Aq()for A in A(32)];z=be+bf;V=[z[0]];i=0
	for ac in z[1:]:V.append(V[-1]*ac%J);i+=1
	w=E(V[-1],-1,J);x=[0]*64
	for ad in A(63,0,-1):x[ad]=w*V[ad-1]%J;w=w*z[ad]%J;i+=2
	x[0]=w;Ar=[A*B%J for(A,B)in l(BU,x[:32])];As=[A*B%J for(A,B)in l(BW,x[32:])];i+=64;AK=[1];c=n(z);c[3]=c[3]*az%J;c[47]=c[47]*aA%J;j=[c[0]]
	for ac in c[1:]:j.append(j[-1]*ac%J)
	W,ae,aI=0,63,0
	while W<ae:
		af=(W+ae)//2;aI+=1
		if G.gcd(j[af],J)>1:ae=af
		else:W=af+1
	bg=G.gcd(j[-1],J)==J and aI<=6 and 1<G.gcd(j[W],J)<J
	for bh in Ar:AK=S(AK,[-bh%J,1])
	def AN(e):
		a=e
		if C(a)==1:return[-a[0]%J,1],N,N,1
		b=C(a)//2;c=AN(a[:b]);d=AN(a[b:]);return S(c[0],d[0]),c,d,C(a)
	Au=AN(As);Av=Au[0];bi=[(AK[A]-Av[A])%J for A in A(32)];bj=Av[::-1];Y=[1];ag=1
	while ag<32:Z=U(2*ag,32);Aw=S(bj[:Z],Y)[:Z];aJ=[-A%J for A in Aw];aJ[0]=(2-Aw[0])%J;Y=S(Y,aJ)[:Z];ag=Z
	Bc=S(bi[::-1],Y)[:32]
	def AP(c,f):
		e,a,b,d=f
		if a is N:return[c[0]%J]
		return AP(S(c,b[0][::-1])[b[3]:d],a)+AP(S(c,a[0][::-1])[a[3]:d],b)
	bk=bg and i==253 and i<=256 and AE(B==G.prod((A-B)%J for B in Ar)%J for(A,B)in l(As,AP(Bc,Au)));f=L(D.LJ(A,A,A)[3]for A in D.NL);aK=cL(L(a6,1225)/64.);bl=cL((2*L(a6,1225)+20)/64.);aL=1<<cL(log2(2*(f+1)*bl));ar=6*aL*8+4*f*aK*8*4+4*f*aK*8;bm=f==46080 and AE(D.LJ(C,E,A)[3]<=f for(B,C,E,A,B)in D.Ks.values()if A>0);bn=aV and b2 and ax and bd and bk and bm and aL<1<<54 and ar<1<<30;return h(ok=bn,ecm_ram_mib=I(ar/(1<<20),2))
def JG():
	A0='pred_g1';import model_bn254_v6 as A2
	def h(B):
		C=[1]*(B+1);C[0]=C[1]=0
		for A in O(2,int(B**.5)+1):
			if C[A]:C[A*A:B+1:A]=[0]*D(C[A*A:B+1:A])
		return[A for(A,B)in A1(C)if B]
	A3=54.4/59.;AR=int(V(A3*590));i=lambda u,a_=AR:J(A2.rho(u-(A/1e1+.1)/59.)/A2.rho(u)*G.log((A/1e1+.1)/(A/1e1))for A in O(a_,590));A4=[]
	for C in(128,256):
		H=h(C);AS=[A>=C**A3 for A in H]
		for AT in(16,18,20):
			S=1<<AT;k=[(0,1,0)];l=A5=0
			while k:
				Q,A6,A7=k.pop()
				if A6>S>>1:l+=1;A5+=A7
				for I in O(Q,D(H)):
					A8=A6*H[I]
					if A8>S:break
					k.append((I,A8,A7+AS[I]))
			A9=A5/l;AA=i(G.log(S)/G.log(C));A4.append({'N':S,'B':C,'n_smooth':l,'obs':V(A9,5),A0:V(AA,5),'ratio':V(A9/AA,4)})
	C,A=1009,540;H=h(C);AU=set(H)
	def T(n):
		n=t(n);B=[]
		for A in H:
			if A*A>n:break
			while n%A==0:B.append(A);n//=A
		if n>1:
			if n<=C and n in AU:B.append(n)
			else:return
		return B
	U=lambda s,a,b,fs:{(s,A,-1 if b%A==0 else a*j(b,-1,A)%A)for A in fs};K=[U(o,B,A,C)|U(q,B,A,D)for A in O(1,23)for B in O(-44,45)if G.gcd(t(B),A)==1 for C in(T(B*B+5*A*A),)if C is not a for D in(T(3*B*B+7*A*A),)if D is not a];L=list(O(D(K)))
	while 1:
		m={}
		for AV in L:
			for AB in K[AV]:m[AB]=m.get(AB,0)+1
		AC={A for(A,B)in m.items()if B<=1};AD=[A for A in L if not K[A]&AC]
		if not AC or D(AD)==D(L):break
		L=AD
	W=set().union(*(K[A]for A in L));M=set(W);n=1
	while n:
		n=0
		for AW in K:
			AE=AW-M
			if D(AE)==1:M.update(AE);n=1
	AF=lambda a,p:j(a,(p+1)//4,p)if p%4==3 else next(A for A in O(1,p)if(A*A-a)%p==0)
	def AG(s,a,c):
		B=[]
		for A in H:
			if A==2:B+=[(s,2,A)for(A,B)in((1,a+c),(0,c),(-1,a))if B%2==0]
			elif a%A==0:B.append((s,A,-1))
			else:
				b=-c*j(a,-1,A)%A
				if b==0:B.append((s,A,0))
				elif j(b,(A-1)//2,A)==1:d=AF(b,A);B+=[(s,A,d),(s,A,(A-d)%A)]
		return B
	p=AG(o,1,5);r=AG(q,3,7);N={A for A in p if A not in W};P={A for A in r if A not in W};X=[B for B in p if B[1]>=A];Y=[B for B in r if B[1]>=A];AX=J(A in N for A in X)/D(X);AY=J(A in P for A in Y)/D(Y);Z=[B for B in p if B[1]<A];b=[B for B in r if B[1]<A]
	def AZ(h,i,j,k):
		a=k;b=j;c=i;d=h
		while 1:
			e=d*d+c*c;f=b*b+a*a
			if f<e:d,c,b,a=b,a,d,c;e,f=f,e
			g=V((d*b+c*a)/e)
			if not g:return d,c,b,a
			b-=g*d;a-=g*c
	Aa=[A for A in h(15000)if A>C and j(-5%A,(A-1)//2,A)==1][:500];AH=int(V(G.log(A)/G.log(C)*590));c=[];AI=[];AJ=[];AK=[];s=u=Ab=0
	for d in Aa:
		Ac,Ad,Ae,Af=AZ(d,0,AF(-5%d,d),1);v=0;AL=0
		for R in O(1,30):
			if v:break
			for Q in O(-R,R+1):
				for I in O(-R,R+1):
					if max(t(Q),t(I))!=R:continue
					E=Q*Ac+I*Ae;B=Q*Ad+I*Af
					if B<=0 or G.gcd(t(E),B)!=1:continue
					w=(E*E+5*B*B)//d;e=T(w)if w>0 else a;AM=3*E*E+7*B*B;f=T(AM)if e is not a else a
					if f is a:continue
					x=U(o,E,B,e);y=U(q,E,B,f)
					if not AL:AL=1;Ag=J(B[1]<A and B in N for B in x)+J(B[1]<A and B in P for B in y);AN=J(B[1]<A and B not in M for B in x|y);s+=Ag==0;u+=AN==0;Ab+=AN
					if any(B[1]<A and B in N for B in x)or any(B[1]<A and B in P for B in y):continue
					AI.append(J(B>=A for B in e)+J(B>=A for B in f));c.append(J(C>=A and(o,C,-1 if B%C==0 else E*j(B,-1,C)%C)in N for C in e)+J(C>=A and(q,C,-1 if B%C==0 else E*j(B,-1,C)%C)in P for C in f));AO=i(G.log(max(2,w))/G.log(C),AH);AP=i(G.log(max(2,AM))/G.log(C),AH);AJ.append(AO+AP);AK.append(AX*AO+AY*AP);v=1;break
				if v:break
	F=D(c);g=J(c)/F;AQ=G.sqrt(J((A-g)**2 for A in c)/(F*(F-1)));Ah=J(AI)/F;z=J(AJ)/F;Ai=J(AK)/F;Aj=all(A['ratio']<1. for A in A4)and D(L)<D(K)and D(M)>D(W)and s>=470 and u==500 and F==500 and g>0 and g+3*AQ<=z and Ah<z and g+3*AQ<=Ai;return{'ok':Aj,'mini_real_peel':{'omit_lo_core_f':f"{J(A in N for A in Z)}/{D(Z)}",'omit_lo_core_g':f"{J(A in P for A in b)}/{D(b)}",'omit_lo_backsub_f':f"{J(A not in M for A in Z)}/{D(Z)}",'omit_lo_backsub_g':f"{J(A not in M for A in b)}/{D(b)}",'unfilt_lo_core_accept':f"{s}/{F}",'unfilt_lo_backsub_accept':f"{u}/{F}",'omit_hi_f':f"{J(A in N for A in X)}/{D(X)}",'omit_hi_g':f"{J(A in P for A in Y)}/{D(Y)}",A0:V(z,4)}}
