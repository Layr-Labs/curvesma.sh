q='g';o='f';A1=enumerate;t=abs;j=pow;O=range;J=sum;V=round;D=len;a=None;A5='MONT5_ROUND';BM=reversed;w='ret';v=':';r=',';AE=all;AD=next;AF=any;y=t;u=sorted;k=float;n=list;l=zip;h=dict;X=A1;W=set;U=min;T=True;R=False;Q=tuple;P=1.;N=a;L=max;I=V;F=.0;H=int;E=j;B=J;C=D;A=O;import base64,json,lzma,math as G,stor_bound as A6;from pathlib import Path;from fractions import Fraction as A2
def Au():
	L,G,C=6e1,P,.1;J=.5*L/G;B=lambda t:(P+J*(P-t))**-G
	for M in A(81):H=M/1e2;assert .1*H+.9*H**100<=B(H)+1e-12
	assert .1>B(C)+.05;D=B(F)+C
	for E in A(2,65):K=U(.8,(E-1)*(P+P/J)/(E-1+G));D=U(D,U(P,B(K)/K**(E-1))+C**E)
	assert D>=.1-1e-12;return h(pgf_psi_invalid=I(B(C),5),tr_bound=I(D,5),tr_valid=T)
def JR():
	import model_bn254_v6 as D,verify_bn254_v6 as s,descent_bn254_v6 as Av;Aw=Au();J=D.load_data()['adaptive_h5'];Ax,p,Ay,q=J['names'],J['cal_tbl'],J['after_by_set'],J['first_stats']
	def r(si,cs,cb):
		D=f"{si}:{cs}:{cb}"
		if D in p:A,B,C=p[D];return B/A,C/A
		A=B=C=0
		for(E,(F,G,I))in p.items():
			L,J,K=map(H,E.split(v))
			if J==cs and K==cb:A+=F;B+=G;C+=I
		return B/A,C/A
	Az={};AM=AN=AO=AP=t=A_=B0=B1=0
	for(d,B2)in X(Ax):
		e=Ay[d];B3=C(e);AQ=B(A[1]for A in e);B4=B(A[3]for A in e);B5=B(A[4]for A in e);w=x=z=A0=F
		for(S,B6,B7,S,S,B8,AR)in e:AS=[B8]+([AR]if AR else[]);w+=B6;x+=B(r(d,A>>5,A&31)[0]for A in AS);z+=B7;A0+=B(r(d,A>>5,A&31)[1]for A in AS)
		AT,AU=w/x,z/A0;assert AT<.9 and .9<AU<1.1;Az[B2]=h(roots=q[d][2],after_fail=AQ,oe_fail=I(AT,3),oe_work=I(AU,3));t+=B3;A_+=AQ;AM+=w;AN+=x;AO+=z;AP+=A0;B0+=B4;B1+=B5
	A1,AV=AM/AN,AO/AP;assert t==1856 and A1<.85 and .95<AV<1.05;j=J['conc_rows'];assert C(j)==10 and L(A[5]for A in j)<15. and L(A[6]for A in j)<3.;Z,K,f,AW=H(J['u_t']),H(J['p_t']),H(J['lx_b']),H(J['ns_max']);AX=1<<f;a,b=D._w,D._l;AY=[-4-A if B==0 else-A for(B,A)in X(b)];B9=D._Q([0,1,0,0,0,0],K,K);AZ=D._Q(B9,K,K);Aa=D._Q(AZ,K,K);BA=D._Q(Aa,K**3,K);BB=[Z*A%K for A in b];V=BB;A3=[1,0,0,0,0,0]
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
	def A8(xs):
		B=xs;B=n(B)
		while C(B)>1:B=[B[A]*B[A+1]if A+1<C(B)else B[A]for A in A(0,C(B),2)]
		return B[0]
	BF,BG,BH=A8(A7),A8(g),A8([A for A in Ai if A>AW and A not in A6]);A9=[];V=[0]*6
	def Ak(idx,rem):
		B=idx
		if B==6:
			if AF(V):A9.append(Q(V))
			return
		D=G.isqrt(rem)
		for C in A(-D,D+1):V[B]=C;Ak(B+1,rem-C*C)
	Ak(0,H(J['ball_r2']));assert C(A9)==H(J['ball_pts'])==484;BI=[Q((B,A)for(B,A)in X(A)if A)for A in A9]
	def Al(n,c0,c1,sd):
		B=n;F=BD if sd==0 else BE;H=Ag if sd==0 else Ah;I=G.gcd(B,BF)
		if I>1:
			for A in A7:
				if I%A==0:
					while B%A==0:B//=A
					C=Aj[A]
					if C>=0:
						D=(c0+c1*C)%A==0;E=(c0+c1*(A-C))%A==0
						if not D and not E or D and(A,0)not in F or E and(A,1)not in F:return
					elif(A,0)not in F:return
		J=G.gcd(B,BG)
		if J>1:
			for A in g:
				if J%A==0:
					while B%A==0:B//=A
					C,K=P(A)[0],P(A)[1];D=(c0+c1*C)%A==0;E=(c0+c1*K)%A==0
					if not D and not E or D and(A,0)not in H or E and(A,1)not in H:return
		if G.gcd(n,BH)>1:return
		return B
	def Am(cof,nw,km):
		K=cof
		if K==1:return[]
		if km<=0 or K.bit_length()>nw*km:return
		O=1<<nw;I=[];L=[K]
		while L:
			B=L.pop()
			if B==1:continue
			if Ae(B):
				if B>O or B<=AX or P(B)is N:return
				if B not in I:
					if C(I)>=km:return
					I.append(B)
			else:
				J=N
				for H in A(1,32):
					E=D=2;F=1
					while F==1:
						M=1;Q,R=E,D
						for S in A(16):E=(E*E+H)%B;D=(D*D+H)%B;D=(D*D+H)%B;M=M*(E-D)%B
						F=G.gcd(M,B)
						if F==B:
							E,D,F=Q,R,1
							while F==1:E=(E*E+H)%B;D=(D*D+H)%B;D=(D*D+H)%B;F=G.gcd(y(E-D),B)
					if 1<F<B:J=F;break
				if J is N:return
				L.extend((J,B//J))
		return I
	l={}
	def AA(sd,q,oi,nw,km):
		J=sd;L=J,q,oi,nw,km
		if L in l:return l[L]
		Ae,Af,AH,AI,AJ=P(q);AK=AH[oi];AL=AI[oi]if J==0 else AJ[oi];t=[s._u([1 if A==B else 0 for A in A(6)],AK,q)for B in A(6)];A5=E(t[0],-1,q);I=[[0]*12 for A in A(12)];I[0][0]=q
		for H in A(1,6):I[H][H]=1;I[H][0]=-t[H]*A5%q
		for H in A(6):I[6+H][6+H]=1;I[6+H][0]=AL*t[H]*A5%q
		Av._d(I,BC,1,1,R);A6=Q(B(I[0][A]*a[A][C]for A in A(6))for C in A(6));A7=Q(B(I[0][6+A]*a[A][C]for A in A(6))for C in A(6));u=A8=N
		for A9 in A(1,12):
			AA=Q(B(I[A9][A]*a[A][C]for A in A(6))for C in A(6));AB=Q(B(I[A9][6+A]*a[A][C]for A in A(6))for C in A(6))
			if M(A6,AB)!=M(A7,AA):u,A8=AA,AB;break
		if u is N:l[L]=[];return[]
		AM=[Q(A//3 for A in M(a[A],u))for A in A(6)];AN=[Q(A//3 for A in M(a[A],A8))for A in A(6)];v=[]
		for AO in BI:
			O,S,U,V,W,X=A6;Y,c,d,e,f,g=A7
			for(H,G)in AO:
				D,F=AM[H],AN[H]
				if G==1:O+=D[0];S+=D[1];U+=D[2];V+=D[3];W+=D[4];X+=D[5];Y+=F[0];c+=F[1];d+=F[2];e+=F[3];f+=F[4];g+=F[5]
				elif G==-1:O-=D[0];S-=D[1];U-=D[2];V-=D[3];W-=D[4];X-=D[5];Y-=F[0];c-=F[1];d-=F[2];e-=F[3];f-=F[4];g-=F[5]
				else:O+=G*D[0];S+=G*D[1];U+=G*D[2];V+=G*D[3];W+=G*D[4];X+=G*D[5];Y+=G*F[0];c+=G*F[1];d+=G*F[2];e+=G*F[3];f+=G*F[4];g+=G*F[5]
			w=O,S,U,V,W,X;x=Y,c,d,e,f,g
			if not AF(w)or not AF(x):continue
			h=Q(A//3 for A in M(w,w));i=Q(A//3 for A in M(x,x))
			if J==0:y=M(AY,i);j,m,n=k(Q(h[A]+y[A]for A in A(6)))
			else:z=M(b,h);j,m,n=k(Q(Z*z[A]-i[A]for A in A(6)))
			if n%q!=0 or n==0:continue
			AC=Al(n//q,j,m,J);o=Am(AC,nw,km)if AC is not N else N
			if o is N:continue
			if J==0:z=M(b,h);p,r,A0=k(Q(Z*z[A]-i[A]for A in A(6)))
			else:y=M(AY,i);p,r,A0=k(Q(h[A]+y[A]for A in A(6)))
			AD=Al(A0,p,r,1-J)if A0 else N;A1=Am(AD,nw,km-C(o))if AD is not N else N
			if A1 is N:continue
			(AP,AQ,AR),(AS,AT,AU)=((o,j,m),(A1,p,r))if J==0 else((A1,p,r),(o,j,m));A2=[];K=T
			for(AE,AV,AW,AX)in((0,AP,AQ,AR),(1,AS,AT,AU)):
				for A3 in AV:
					AZ,Aa,_,Ab,Ac=P(A3);AG=0
					for(A4,Ad)in((0,AZ),(1,Aa)):
						if(AW+AX*Ad)%A3==0:
							if(Ab[A4]if AE==0 else Ac[A4])<=0 or C(A2)>=km:K=R;break
							A2.append((AE,A3,A4));AG+=1
					if not K or AG==0:K=R;break
				if not K:break
			if K:v.append(A2);break
		l[L]=v;return v
	def An(sd,q,oi,nw,km,dsh,rec=R):
		G=AA(sd,q,oi,nw,km);A=1
		if not G:return R,A,([],0,0)
		B=G[0]
		if not B:return T,A,([[0,0,0,0,0]]if rec else[],0,0)
		D=T;E=0;F=0;I=0
		for(N,J,O)in B:
			F+=1;P=J.bit_length();K=L(f,P-dsh);Q=0 if K==f else 1;M,S,(X,U,V)=An(N,J,O,K,Q,dsh,R);E+=S;F+=U;I+=(0 if M else 1)+V
			if not M:D=R;break
		A+=E;W=[[0,H(not D),E,C(B),0]]if rec else[];return D,A,(W,F,I)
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
	def Ar(sd,q,oi,nw,km,dsh):
		M=AA(sd,q,oi,nw,km);A=1
		if not M:return R,R,A,0,0,0,F
		N=M[0]
		if not N:return T,T,A,0,0,0,F
		B=T;C=0;D=0;E=0;G=0;H=F
		for(I,J,O)in N:
			D+=1;P=J.bit_length();K=L(f,P-dsh);Q=0 if K==f else 1;H+=r(0,I,P)[0];U=AA(I,J,O,K,Q)
			if not U:C+=1;G+=1;E+=1;B=R;break
			S,a,V,W,X,Y,Z=Ar(I,J,O,K,Q,dsh);C+=V;D+=W;E+=(0 if S else 1)+X;G+=Y;H+=Z
			if not S:B=R;break
		A+=C;return B,T,A,D,E,G,H
	for(AC,AE,AG)in Y:
		Ap,BN,BS,BO,BP,BQ,BR=Ar(AC,AE,AG,16,2,1)
		if Ap:AJ+=1
		if BN:AI+=1
		Aq+=BO;BM+=BP;AK+=BQ;AL+=BR
	As=AK/L(AL,1e-12);At=AI==AJ+AK and AI>=25 and AJ>=18 and Aq>=15 and As<=.85;return h(ok=AB==3 and At and Ab and Aw['tr_valid'],strict_k1_zero_retry_protocol=T,live_k1_zero_retry_ok=At,k1_17b_roots=C(Y),k1_17b_exp_p0_sum=I(AL,3),k1_17b_direct_slot_oe_p0=I(As,4),roots_total=B(A[2]for A in q),first_attempts_total=B(A[0]for A in q),after_fail_total=t,pooled_oe_fail=I(A1,4),boole_union_attempt_oe=I(A1,4),pooled_oe_work=I(AV,4),conc_bins_checked=C(j),live_witnesses_replayed=AB)
def JQ():
	import model_bn254_v6 as D;N=D.load_data()['filtsim_raw'];a3="W137"if abs(D.OP["W"]-13.7)<.05 else f"W{int(round(D.OP['W']))}";O=f"m184_z6_{D.OP['lf']:.2f}_{D.OP['lg']:.2f}_e{D.OP['exc']:.5f}_{a3}_";K=[A for A in(25,26,27,28,29,30,31,32,33)if f"{O}{A}"in N];S=[];f=[];r=[];A9=[];s=T;t=T;u=a2=10**9
	for An in K:
		Z=N[f"{O}{An}"];g=C(Z);S.append(B(A[1]for A in Z)/g);f.append(B(A[2]for A in Z)/g);i=[]
		for J in Z:
			if C(J)>=12:
				AA,AB,AC,AD,AG,AH=J[6],J[7],J[8],J[9],J[10],J[11]
				if y(AA+(AB+AC+AD+AG)/AH-P)>=.0005:s=R
				v,w=D.C_M4_TG,D.C_SCALE_TG;i.append(AA*D.C_UNIT_5+(AB*2.*D.C_UNIT_5+AC*3.*D.C_UNIT_5+AD*v+AG*w)/AH)
				if C(J)>=14 and(J[12]!=0 or J[13]!=0):t=R
				if C(J)>=15:
					u=U(u,J[14])
					if An>=26:a2=U(a2,J[14])
			elif C(J)==8:i.append(J[7])
			else:i.append(J[6]*D.C_UNIT_5+(P-J[6])*D.C_SCALE_TG)
		r.append(B(i)/g);A9.append(B(A[4]for A in Z)/g)
	AI=AE(B[D]>B[D+1]for B in(S,f)for D in A(C(K)-1));j=[G.log(A)for A in K[:6]];x=[G.log(A)for A in S[:6]];z,AJ=B(j)/C(j),B(x)/C(x);a=-B((A-z)*(B-AJ)for(A,B)in l(j,x))/B((A-z)**2 for A in j);A0=G.exp(AJ+a*z);AK=L(y(A0/B**a-A)/A for(B,A)in l(K[:6],S[:6]));AL=A0/D.KG(D.OP['lf'],D.OP['lg'])**a;A1=D.KG(D.OP['lf'],D.OP['lg']);V=C(K);M=[B(A[14]for A in N[f"{O}{A}"])/C(N[f"{O}{A}"])/2.**A for A in K];v=[B(B[1]*2.**A-B[14]for B in N[f"{O}{A}"])/C(N[f"{O}{A}"])/G.floor(D.TEXC_REL*2.**A)for A in K];A2=D.NC27;A3=[G.log(A)for A in M]if U(M)>0 else[F]*V;W=B(K)/V;m=B(A3)/V;Ao=G.exp(m+B((A-W)*(B-m)for(A,B)in l(K,A3))/B((A-W)**2 for A in K)*(A1-W));A4=[G.log(A)for A in K];A5=B(A4)/V;AM=-B((A-A5)*(B-m)for(A,B)in l(A4,A3))/B((A-A5)**2 for A in A4);Ap=G.exp(m+AM*A5)/A1**AM;AN=[P/A for A in M];AO=B(AN)/V;w=B((A-W)*(B-AO)for(A,B)in l(K,AN))/B((A-W)**2 for A in K);AP=AO+w*(A1-W);Aq=P/AP if AP>0 else P;A6=h(ncols_over_U=[I(A,8)for A in M],surplus_over_texc=[I(A,4)for A in v],max_ratio=I(L(M[A+1]/M[A]for A in A(V-1)),4),cap=A2,cap_over_max_pred=I(A2/L(Ap,Ao,Aq),3),cap_over_c28=I(A2/M[-1],3));Ar=U(M)>0 and A6['max_ratio']<P and M[-1]<=D.NC27 and A6['cap_over_c28']>=1.15 and A6['cap_over_max_pred']>=P;As=U(A[14]for A in N[f"{O}33"])if f"{O}33"in N else 0;AQ=D._j(16384);A7=n=b=0;AR=AS=AT=0;c=o=AU=AV=AW=F;At=[D._y[A]for A in(0,2,4,6,8)]
	for H in AQ:
		if H in(2,3,19):continue
		b+=1;Q=G.log2(H);c+=Q;p=D._Q([0,1,0,0,0,0],H,H);p[1]=(p[1]-1)%H
		if not AF(p):n+=1;o+=Q;A8=D._f
		else:
			A8=D.K6(p,D._f,H);q=C(A8)-1
			if q==3:A7+=1;o+=Q
			elif q==6:n+=1;o+=Q
			elif q!=0:raise AssertionError(f"d={q} p={H}")
			else:continue
		d=e=R
		for J in D._0(A8,H):
			Au=B(D._l[A]*E(J,A,H)for A in A(6))%H;AX=-((D._g+1)%H*Au+2)%H
			if not e and(AX==0 or E(AX,(H-1)//2,H)==1):e=T
			if not d:
				X=[B(C[A]*E(J,A,H)for A in A(6))%H for C in At];AY=[X[0],0,X[1],0,X[2],0,X[3],0,X[4]];Y=D.JU([0,1],H,AY,H)
				if C(Y)<2:Y+=[0]*(2-C(Y))
				Y[1]=(Y[1]-1)%H
				if C(D.K6(Y,AY,H))>1 or X[0]==0:d=T
			if d and e:break
		if d:AR+=1;AU+=Q
		if e:AS+=1;AV+=Q
		if d or e:AT+=1;AW+=Q
	AZ=3,13,29,983,11003,405928799;Aa=1
	for Av in AZ:Aa*=Av
	Ab=Aa==D._g and AE(D.LE(A)and A<1<<30 for A in AZ);Aw=A7+2*n;Ac=Aw/(C(AQ)/3.);Ad=(A7+n)/k(b);Ae=o/c;Af=AR/k(b);Ag=AU/c;Ah=AS/k(b);Ai=AV/c;Aj=AT/k(b);Ak=AW/c;Al=Af<=D.Jd and Ag<=D.Jd and Ah<=D.JV and Ai<=D.JV and Aj<=D.M2 and Ak<=D.M2;Am=1.15;a0=L(A[3]for A in N[f"{O}33"])if f"{O}33"in N else 99.;a1=D._PP.W24_C4 if getattr(D,'W24_UBOWL_6625_W137_ON',R)else 15.;Ax=K==[25,26,27,28,29,30,31,32,33]and(u>=3 if D.OP['W']<=13.05 else(u>=2 and a2>=3))and As>=35 and AI and s and t and a>1.4 and AK<.15 and AL<D.Kn/4. and D.Kn/S[-1]>=Am and D.MK/f[-1]>=Am and r[-1]<D.MC and A9[-1]<D.Kk and a0<a1 and .97<=Ac<=1.03 and Ad<=D.KL and Ae<=D.KL and Al and Ab and Ar;return h(ok=Ax,fixed_instance_deterministic_h3=T,zero_loss_filtsim_ok=t,all4_monotone_20_27=AI,hist_v4_exact_ok=s,inv_log_A=I(A0,3),inv_log_beta=I(a,3),max_rel_fit_err=I(AK,4),pred_nsw_prod=I(AL,6),cap_over_top_scale=I(D.Kn/S[-1],3),nu_l_cap_over_top_scale=I(D.MK/f[-1],3),k5_v8_top_scale=I(r[-1],4),w_max_top=I(a0,4),w_cap=a1,nu_h_upto_2p14=I(Ac,4),kh_split_frac_2p14=I(Ad,4),kh_log_wt_frac_2p14=I(Ae,4),f_rec_split_2p14=I(Af,4),f_rec_log_2p14=I(Ag,4),g_rec_split_2p14=I(Ah,4),g_rec_log_2p14=I(Ai,4),fg_split_2p14=I(Aj,4),fg_log_2p14=I(Ak,4),fg_dens_ok=Al,u_ram_all_lt_2p30=Ab)
def Jm(seed=20261120):
	import random;from fractions import Fraction as Cn;import model_bn254_v6 as J;C6=143,495,663,1701,3023,3551,4485,4557,5055;Ar=[(1<<62)-A for A in C6];Aa=[]
	for D in Ar:
		Ab=J._0(J._f,D)
		if C(Ab)!=6:return h(ok=R,err='not_split')
		C7=E(3,-1,D);A1=[[B(J._w[F][A]*E(C,A,D)for A in A(6))*C7%D for F in A(6)]for C in Ab];AJ=[((J._g+1)*B(J._l[A]*E(C,A,D)for A in A(6))+2)%D for C in Ab];Ac=[[B(J._y[F][A]*E(C,A,D)for A in A(6))%D for F in(0,2,4,6,8)]for C in Ab];Aa.append((D,A1,AJ,Ac))
	BV=J._w;e=J.LH
	def BW(pv,sc3):
		D=pv;K=[D]
		for Q in A(5):E=D[5];D=-3*E,D[0]+4*E,D[1],D[2]-2*E,D[3]-E,D[4]+2*E;K.append(D)
		B=[[K[A][B]for A in A(6)]for B in A(6)];L=1;G=1
		for C in A(6):
			F=AD((A for A in A(C,6)if B[A][C]!=0),N)
			if F is N:return 0
			if F!=C:B[C],B[F]=B[F],B[C];G=-G
			M=B[C][C]
			for I in A(C+1,6):
				P=B[I][C]
				for J in A(C+1,6):B[I][J]=(M*B[I][J]-P*B[C][J])//L
			L=M
		O=G*B[5][5];assert O%sc3==0;return y(H(O//sc3))
	C8=J._l;C9=J._y;Z=random.Random(seed);BX=0;BY=BZ=0;CA=3**12;CB=3**48
	Q0=Z.randrange;Q1=Z.randint
	for _ in A(20):
		Ad=[Q1(-400,400)for A in A(6)];Ae=[Q1(-500,500)for A in A(6)];AK=[];Ba=[]
		for(D,A1,AJ,Ac)in Aa:
			A2=As=1
			for V in A(6):AL=B(Ad[A]*A1[V][A]for A in A(6))%D;q=B(Ae[A]*A1[V][A]for A in A(6))%D;o=AL*AL%D;r=q*q%D;A2=A2*(AJ[V]*o+r)%D;s=o*o%D;t=r*r%D;AM=o*r%D;AN=Ac[V];As=As*(AN[0]*t*t+AN[1]*AM*t+AN[2]*s*t+AN[3]*s*AM+AN[4]*s*s)%D
			AK.append(A2);Ba.append(As)
		def At(rs,cnt):
			A=0;B=1
			for((C,*G),D)in l(Aa[:cnt],rs[:cnt]):F=(D-A)%C*E(B%C,-1,C)%C;A+=F*B;B*=C
			return y(A-B if A>B//2 else A)
		CC=At(AK,9);CD=At(Ba,9);Bb=[B(Ad[A]*BV[A][C]for A in A(6))for C in A(6)];Bc=[B(Ae[A]*BV[A][C]for A in A(6))for C in A(6)];o=e(Bb,Bb);r=e(Bc,Bc);CE=e(C8,o);CF=[(J._g+1)*CE[A]+2*o[A]+r[A]for A in A(6)];s=e(o,o);t=e(r,r);AM=e(o,r);CG=e(t,t),e(AM,t),e(s,t),e(s,AM),e(s,s);Au=[0]*6
		for(Af,CH)in X((0,2,4,6,8)):CI=e(C9[CH],CG[Af]);Au=[Au[A]+CI[A]for A in A(6)]
		Bd=BW(CF,CA);Be=BW(Au,CB)
		if CC!=Bd or CD!=Be:BX+=1
		BY=L(BY,Bd.bit_length());BZ=L(BZ,Be.bit_length())
	a=1<<64;Av=0;Bf=0
	def Aw(R_int,P_int,m,N):
		G=[R_int>>64*A&a-1 for A in A(N)];H=[P_int>>64*A&a-1 for A in A(m)];C=[0]*N
		for D in A(N):
			E=G[D]
			if E:
				for F in A(m):C[(D+F)%N]+=E*H[F]
		B=0
		for I in A(N-1,m-1,-1):B=(B<<64)+C[I]
		return B&(1<<64*(N-m))-1
	for A3 in(2,4,8):
		CJ=8;Ag=2*A3+CJ;Bg=a**(Ag-1)+(a**A3-1)//(a+1);Bh=a+1;CK=Bg*Bh//a**A3%a**(Ag-A3);CL=Aw(Bg,Bh,A3,Ag)
		if not 0<=(CK-CL)%a**(Ag-A3)<A3*a:Av+=1
	AO=4;AB=2;Ah=AO+4;CM=1<<64*(AB+Ah)-1
	for Bi in(0,1):
		AC=[a**AB-1-Q0(1<<20)if Bi else Q0(a,a**AB)for A in A(1<<AO)];Bj=a**40-1-Q0(1<<30)if Bi else Q0(1,a**40);AP=[AC[:]]
		for _ in A(AO):Ax=AP[-1];AP.append([Ax[2*A]*Ax[2*A+1]for A in A(C(Ax)//2)])
		Bk=AP[-1][0];CN=AB*(1<<AO);Ay=[Bj%Bk*a**(CN+Ah)//Bk]
		for V in A(AO,0,-1):
			Az=AB*(1<<V-1);Bl=2*Az+Ah;A4=[]
			for(Af,Ai)in X(Ay):A4.append(Aw(Ai,AP[V-1][2*Af+1],Az,Bl));A4.append(Aw(Ai,AP[V-1][2*Af],Az,Bl))
			Ay=A4
		for(Ai,A_)in l(Ay,AC):
			if(Ai*A_+CM>>64*(AB+Ah))%A_==Bj%A_:Bf+=1
			else:Av+=1
	CO=I(B(G.log2(A)for A in Ar),3);A5=J._f;AE=J._l;CP=J._g;CQ=[J._y[A]for A in(0,2,4,6,8)];B0=B1=F
	for D in J._j(500):
		if D<5 or D==19:continue
		CR=[A for A in A(D)if((((((A5[6]*A+A5[5])*A+A5[4])*A+A5[3])*A+A5[2])*A+A5[1])*A+A5[0])%D==0];Aj=B2=0
		for p in CR:
			AG=[(((((A[5]*p+A[4])*p+A[3])*p+A[2])*p+A[1])*p+A[0])%D for A in CQ]
			for x in A(D):
				if((((AG[4]*x+AG[3])*x+AG[2])*x+AG[1])*x+AG[0])%D==0:
					if x==0:Aj+=1
					elif E(x,(D-1)//2,D)==1:Aj+=2
			if AG[4]==0:Aj+=1
			Bm=-((CP+1)*(((((AE[5]*p+AE[4])*p+AE[3])*p+AE[2])*p+AE[1])*p+AE[0])+2)%D
			if Bm==0:B2+=1
			elif E(Bm,(D-1)//2,D)==1:B2+=2
		B0+=(P/(D-1)-Aj*D/k(D*D-1))*G.log2(D);B1+=(P/(D-1)-B2*D/k(D*D-1))*G.log2(D)
	CS=[0 if A%3 else A+1 for A in A(64)];B3=0;Bn=0
	for(z,Bo)in X(CS):
		CT=1 if Bo>=1 else 0;B3=B3<<1|CT
		if Bo>0:Bn|=1<<63-z
	Bp=0;B4=0;c=47;B5=(1<<c)-1;B6=[(Q0(1,500),Q1(12,25))for A in A(8)];B7=B(A for(B,A)in B6)
	for f in(8,16,32,64,128,256,512,1024):
		K=2003;Bq=Q0(1,K);Ak=(K+f-1)//f;CU=f-1<<c;B8=[0]*B7;Br=[0]*Ak;u=0
		for(B9,BA)in B6:
			d=B9%K
			for _ in A(BA):
				B8[u]=d;Br[d//f]+=1;u+=1;d+=Bq
				if d>=K:d-=K
		AQ=[0]*(Ak+1)
		for AH in A(Ak):AQ[AH+1]=AQ[AH]+Br[AH]
		Bs=AQ[:Ak];Bt=[0]*B7;AR=0;CV=f-1<<c
		for z in A(B7):
			d=B8[z];AH=d//f;AR=AR&~CV|(d&f-1)<<c;Bt[Bs[AH]]=AR;Bs[AH]+=1;AR+=1
			if AR&B5!=z+1:B4+=1
		BB=[]
		for(B9,BA)in B6:
			for x in A(BA):BB.append((B9+x*Bq)%K)
		if B8!=BB:B4+=1
		for A6 in(20,390):
			for M in(0,f-3,K-15,Q0(K)):
				for BC in(1,-1):
					Bu=W()
					for(z,d)in X(BB):
						V=(d-M)*BC%K
						if V<A6:Bu.add((V,z))
					v=W();A7=[]
					if BC==1:
						if M+A6<=K:A7.append((0,M,M+A6))
						else:A7.append((0,M,K));A7.append((K-M,0,M+A6-K))
					elif M+1>=A6:A7.append((0,M-A6+1,M+1))
					else:A7.append((0,0,M+1));A7.append((M+1,K-(A6-M-1),K))
					for(AS,S,T)in A7:
						A8=S//f;A9=(T-1)//f
						for Q in A(A8,A9+1):
							g=Q*f;A0=g+f;Bv=g>=S and A0<=T
							for Y in Bt[AQ[Q]:AQ[Q+1]]:
								if BC==1:
									i=Y;Al=i>>c;w=i&B5
									if Bv:v.add((AS+(g-S)+Al,w))
									elif A8!=A9 and Q==A8:
										if i>=S-g<<c:v.add((AS+(g-S)+Al,w))
									elif A8!=A9 and Q==A9:
										if i<T-g<<c:v.add((AS+(g-S)+Al,w))
									else:
										BD=L(S,g)-g<<c;BE=U(T,A0)-L(S,g)<<c
										if 0<=i-BD<BE:v.add((AS+(g-S)+Al,w))
								else:
									AT=Y^CU;CW=AT>>c;w=AT&B5;Am=AS+(T-A0)+CW
									if Bv:v.add((Am,w))
									elif A8!=A9 and Q==A9:
										if AT>=A0-T<<c:v.add((Am,w))
									elif A8!=A9 and Q==A8:
										if AT<A0-S<<c:v.add((Am,w))
									else:
										BD=A0-U(T,A0)<<c;BE=U(T,A0)-L(S,g)<<c
										if 0<=AT-BD<BE:v.add((Am,w))
					if v!=Bu:Bp+=1
	BF=0;CX=0;An=(1<<47)-1;Bw=(1<<64)-1
	for Ao in(6,7,8,9):
		O=1<<Ao;BG=O-1;CY=BG<<47
		for K in(O*3+17,O*5+3):
			CZ=(K+O-1)//O;Ap=180;Bx=[0]+[Q0(K)for A in A(Ap)];BH=[0]*CZ;A4=[0]*(Ap+1)
			for u in A(1,Ap+1):d=Bx[u];Q=d>>Ao;Y=(d&BG)<<47|u;A4[u]=BH[Q];BH[Q]=Y
			for m in(19,O//2+5,O+11,U(K-1,2*O+37)):
				if m>=K:continue
				for BI in(1,-1):
					for M in(0,O-3,K-1,K-m//2):
						CX+=1;By=W()
						for u in A(1,Ap+1):
							V=(Bx[u]-M)*BI%K
							if V<m:By.add((V,u))
						BJ=W()
						if BI==1:Bz=[(M,M+m-1,0)]if M+m<=K else[(M,K-1,0),(0,M+m-1-K,K-M)]
						else:Bz=[(M-m+1,M,m-1)]if M>=m-1 else[(0,M,M),(K-(m-1-M),K-1,m-1)]
						for(AA,AU,B_)in Bz:
							AV=AA>>Ao;AW=AU>>Ao
							for Q in A(AV,AW+1):
								Y=BH[Q]
								if Y==0:continue
								if BI==1:
									q=B_+(Q*O-AA)
									if AV==AW:S=AA-Q*O;T=AU-Q*O+1;b=3
									elif Q==AV:S=AA-Q*O;T=O;b=1
									elif Q==AW:S=0;T=AU-Q*O+1;b=2
									else:S=0;T=O;b=0
									AX=S<<47;BK=T<<47;AC=T-S<<47
									while Y:
										if b==0 or b==1 and Y>=AX or b==2 and Y<BK or b==3 and Y-AX&Bw<AC:BJ.add((q+(Y>>47),Y&An))
										Y=A4[Y&An]
								else:
									q=B_+AA-(Q*O+BG)
									if AV==AW:S=O-(AU-Q*O+1);T=O-(AA-Q*O);b=3
									elif Q==AV:S=0;T=O-(AA-Q*O);b=2
									elif Q==AW:S=O-(AU-Q*O+1);T=O;b=1
									else:S=0;T=O;b=0
									AX=S<<47;BK=T<<47;AC=T-S<<47
									while Y:
										i=Y^CY
										if b==0 or b==1 and i>=AX or b==2 and i<BK or b==3 and i-AX&Bw<AC:BJ.add((q+(i>>47),i&An))
										Y=A4[i&An]
						if BJ!=By:BF+=1
	BL=J._j(16383)[1:];BM=[A for A in J._j((1<<17)-1)if A>=16384]if J.Ix is N else J.Ix;BN={}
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
	Cb=[(G.prod(BL[A:A+128]),BL[A:A+128])for A in A(0,C(BL),128)];Cc=[(G.prod(BM[A:A+256]),BM[A:A+256])for A in A(0,C(BM),256)];AY=[]
	for _ in A(200):
		Ad=[Q1(-2**15,2**15)for A in A(6)];Ae=[Q1(-2**17,2**17)for A in A(6)];AK=[]
		for(D,A1,AJ,Ac)in Aa:
			A2=1
			for V in A(6):AL=B(Ad[A]*A1[V][A]for A in A(6))%D;q=B(Ae[A]*A1[V][A]for A in A(6))%D;A2=A2*(AJ[V]*AL*AL-q*q)%D
			AK.append(A2)
		j=At(AK,9)
		if j==0:continue
		j>>=(j&-j).bit_length()-1;AZ=0
		for(BO,BP)in Cb:
			if G.gcd(j,BO)>1:
				for D in BP:
					if j%D==0:
						while j%D==0:j//=D;AZ+=1
						AZ+=1
		for(BO,BP)in Cc:
			if G.gcd(j,BO)>1:
				for D in BP:
					if j%D==0 and Ca(D):
						while j%D==0:j//=D;AZ+=1
						AZ+=1
		AY.append(AZ)
	C0=B(AY)/C(AY);Co=L(AY);C1=0;Cd=0x8000800080008000;Cp=65535;BQ=J.Ia;BR=Z.getrandbits
	for Ce in A(48):
		AI=[[BQ(BR,32768)for A in A(128)]for B in A(8)]
		if Ce%3==0:AI[Q0(8)][Q0(128)]|=32768
		BS=[32768-(3000+BQ(BR,600))for A in A(128)];C2=[A+48 for A in BS];C3=[BQ(BR,9)==0 for A in A(8)];Cf=lambda r,i:r[4*i]|r[4*i+1]<<16|r[4*i+2]<<32|r[4*i+3]<<48;C4=0;BT=0
		for BU in AI:
			for z in A(32):C4|=Cf(BU,z)
		BT+=385;C5=W()
		if C4&Cd:
			for(Aq,BU)in X(AI):
				for(Cg,Ch)in X(BU):
					if Ch&32768:C5.add((Aq,Cg))
		Ci={(B,C)for B in A(8)for C in A(128)if AI[B][C]>=32768}
		for Aq in A(8):AI[Aq]=n(C2 if C3[Aq]else BS)
		BT+=164
		if C5!=Ci or BT!=549 or AF(AI[A]!=(C2 if C3[A]else BS)for A in A(8)):C1+=1
	Cj=3.<B0<5. and 1.5<B1<3. and B3==Bn and Bp==0 and B4==0 and BF==0 and C1==0 and C0<=16.;Ck=8122;Cl=16654;Cm=BX==0 and Av==0 and Bf==32 and Cj and CO>557. and Ck<=J.L3 and Cl<=J.MM;return h(ok=Cm,split_primes_9=C(Ar),murphy_af_unram_500=I(B0,4),murphy_ag_unram_500=I(B1,4),chained_1pass_b2_errs=BF,strip_att_n=C(AY),strip_att_mean=I(C0,3))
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
	def Ba(u,v,c,md):return(u[0]*v[0]+c*u[1]*v[1])%md,(u[0]*v[1]+u[1]*v[0])%md
	def CG(u,e,c,md):
		B=1,0;A=u
		while e>0:
			if e&1:B=Ba(B,A,c,md)
			A=Ba(A,A,c,md);e>>=1
		return B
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
	def C1(rmap):
		B=0;C=F
		for D in rmap.values():
			for(E,G)in D.values():B+=1;A=Cp(E,G);C+=A*e.C_UNIT_5 if A<=3 else e.C_M4_TG if A==4 else e.C_SCALE_TG
		return C/L(1,B)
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
def LR(u_max=45.,m=512):
	Q0=G.fsum
	B=G.nextafter;K=H(ceil(u_max*m))+2;b=B(P/m,G.inf);c=B(P/m,F);O=[P]*(m+1);R=[P]*(m+1);J=32;V=[];T=[];d=[F]*(K+1);W=[F]*(K+1)
	def e(bi):
		H=bi*J;C=D=F
		for E in A(H+J-1,H-1,-1):C=B(C+O[E],G.inf);D=B(D+R[E],F);d[E]=C;W[E]=D
		V.append(C);T.append(D)
	for n in A(m//J):e(n)
	U=O[m];S=R[m]
	for D in A(m+1,K+1):
		if D<=2*m:f=P-log(D/m);I=B(B(f,G.inf),G.inf);E=L(F,B(B(f,F),F))
		else:
			M=D//J;N=(D-m)//J
			if D==M*J:g=Q0(V[N:M]);h=Q0(T[N+1:M])+W[D-m+1]
			else:g=U+d[D-m]+Q0(V[N+1:M]);i=D-m+1;h=S+Q0(T[N+1:M])if i==(N+1)*J else S+W[i]+Q0(T[N+1:M])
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
@A4.lru_cache(N)
def MH(m_bits,B,T,mesh=512,hi=False):
	Z=m_bits
	if T<F:return F if hi else(F,F)
	if Z<=T:return P if hi else(P,P)
	V=Z/B;g=T/B;h=L(45.,ceil(V)+2.);A,a,i,b,j,W,c,d,k=LR(h,mesh);I=H(floor(V*A));R=U(V,g);J=C(b);X=b[I];K=G.nextafter
	if hi:
		if R<=P:return U(P,X)
		M=H(ceil(R*A));D=I-1 if I-1<M else M;E=F
		if D>A:E+=G.sumprod(d[J-I+A:J-I+D],W[A:D])
		if M>(D if D>A else A):E+=G.fsum(W[L(A,D):M])
		E=K(E,G.inf,steps=8);return U(P,K(X+K(a*E,G.inf),G.inf))
	N=H(ceil(V*A));e=j[N]if N<J else F
	if R<=P:return U(P,e),U(P,X)
	M=H(ceil(R*A));Y=H(floor(R*A));f=G.sumprod;D=I-1 if I-1<M else M;E=F
	if D>A:E+=f(d[J-I+A:J-I+D],W[A:D])
	if M>(D if D>A else A):E+=G.fsum(W[L(A,D):M])
	O=A if N-A<J else N-J+1;Q=N if N<Y else Y;S=F
	if Q>O:S+=f(k[J-1-N+O:J-1-N+Q],c[O:Q])
	if Y>(Q if Q>O else O):S+=G.fsum(c[L(O,Q):Y])
	E=K(E,G.inf,steps=8);S=K(S,F,steps=8);return U(P,L(F,K(e+K(i*L(F,S),F),F))),U(P,K(X+K(a*E,G.inf),G.inf))
def Oh(m_bits,B,T,mesh=512):return MH(m_bits,B,T,mesh,True)
def Ly(D,M,segs):
	Bh='add';B=segs;import re as Bi;AQ=B.get('desc_zero16',-1);AR=B.get('desc_scan8_u8',-1);Bj=B.get('desc_sieve_hit8',-1);B0=B.get('mont5_cios_prologue',-1);B1=B.get('mont5_cios_round',-1);B2=B.get('mont5_cios_epilogue',-1);Bk=B.get('mont2_cios',-1);B3=B.get('bingcd_gen_loop',-1);Bl=B.get('modinv_gen_loop',-1);Bm=B0+5*B1+B2;Bn=B.get('cios_gen_mul_inner',-1);Bo=B.get('cios_gen_red_inner',-1);A1=D.Og;A2=25.;O=3*A1+5*A2;W=2*A1+3*A2;Q=5e1;g=M._q-2;AS=(4+(g.bit_length()-1)+(g.bit_count()-1))*A1+2*A2;AT=254*(3*O+4*W+10*Q)+254*(12*O+4*W+10*Q)+AS+3*O+W;AU=8*O+15*Q;A3=3*AU+O+30*Q;B4=12*O+3*W+15*Q+AS;B5=4*AU+O+B4+10*Q;AV=M._q**4-M._q**2+1;i=AV//M._U;B6=i.bit_length()-1+(i.bit_count()-1);AW=65*(2*A3+6*O+6*W+20*Q)+67*(A3+12*O+4*W+20*Q)+((B6+4)*A3+B5+2e5);B7=g.bit_length()==254 and g.bit_count()==110 and AV%M._U==0 and i.bit_length()==761 and i.bit_count()==389 and AT<=5422256. and AT<=M.KP and AW<=40297005. and AW<=2e4*2.**11;B8=AQ==34 and AR==43 and AQ/1024.<=D.ZERO and AR/256.<=D.SCAN and B7;A4=(1<<64)-1;V=random.Random(20261143);Bp=B3;A5=M.load_data()['descent'];B9=A5['plan59'];BA={H(A):B for(A,B)in A5['cells'].items()};BB=L(A[1]for A in D.Mr);BC=L(A[2]for A in D.Mr);A6=A7=Z=A8=F
	Q0=V.randrange
	for(AX,AY,AZ,j,j,j,j,BD,j)in B9:Aa=log2(BA[BD]);Ab=(AY+Aa)/12.;A6=L(A6,D.DF*Ab+BB-(AX if AZ==o else F));A7=L(A7,12.*Ab+D.L7+BC-(AX if AZ==q else F));Z=L(Z,k(AY));A8=L(A8,Aa)
	A9=L(ceil(A6),ceil(A7),ceil(A5['boot_dp']['ng_hi']));Ac=L(A9,2560);m=ceil(Ac/6e1)+1;BE=m/8.*(M.L3+M.MM)+6e1*m*m;BF=309*(ceil(Ac/64.)*5+10);Ad=D.mul_L(L(4,ceil(Z/64.)));BG=m>=44 and BE<D.Of and BF<D.TDIV and 64.*Z*Ad<D.OA and 6.*Z*45.*Ad<D.IDEAL and A8<=82.;Ae=T;Af=P
	for BH in A(400,1900,100):
		BI,AA=MH(BH,59.,5e2,512)
		if not(F<=BI<=AA<=P and AA<=Af+1e-15):Ae=R
		Af=AA
	Ag=Q0(1<<592,1<<593)|1;Ah=Q0(1<<591,1<<592)|1;J=Ag*Ah
	def S(A,B):
		D=[0]*(C(A)+C(B)-1)
		for(F,E)in X(A):
			if E:
				for(G,H)in X(B):D[F+G]+=E*H
		return[A%J for A in D]
	def AB(arr,w,p,inv=R):
		B=C(arr);P=E(w,-1,p)if inv else w;Q=B.bit_length()-1;D=[arr[H(f"{A:0{Q}b}"[::-1],2)]%p for A in A(B)];G=1
		while G<B:
			J=G;G<<=1;R=E(P,B//G,p);F=1;L=[]
			for T in A(J):L.append((F,(F<<64)//p));F=F*R%p
			for K in A(0,B,G):
				for I in A(J):F,S=L[I];M=D[K+I];N=D[K+I+J];O=(N*F-(N*S>>64)*p&A4)%p;D[K+I]=(M+O)%p;D[K+I+J]=(M-O)%p
		return[A*E(B,-1,p)%p for A in D]if inv else D
	Ai=[Q0(J)for A in A(16)];Aj=[Q0(J)for A in A(16)];a=ceil((2*J.bit_length()+5)/64.);AC=32*a;AD=1<<ceil(log2(AC));p,b,c=M._v
	def Ak(P):
		B=[0]*AD
		for(D,E)in X(P):
			C=E%J;F=D*a
			for G in A(a):B[F+G]=C&A4;C>>=64
		return B
	BJ,BK=Ak(Ai),Ak(Aj);BL=E(p,-1,b);BM=E(p*b%c,-1,c);r=[]
	for K in M._v:
		s=2
		while E(s,(K-1)//2,K)==1 or E(s,(K-1)//3,K)==1:s+=1
		AF=E(s,(K-1)//AD,K);BN,BO=AB(BJ,AF,K),AB(BK,AF,K);r.append(AB([BN[A]*BO[A]%K for A in A(AD)],AF,K,T))
	Al=[0]*AC;AG=0
	for t in A(AC):Am,BP,BQ=r[0][t],r[1][t],r[2][t];An=Am+(BP-Am)%b*BL%b*p;Ao=An+(BQ-An%c)%c*BM%c*p*b+AG;Al[t]=Ao&A4;AG=Ao>>64
	Ap=[]
	for BR in A(31):
		AH=0
		for BS in A(a-1,-1,-1):AH=AH<<64|Al[BR*a+BS]
		Ap.append(AH%J)
	BT=AG==0 and Ap==S(Ai,Aj)
	def Aq():
		while T:
			A=Q0(1,J)
			if G.gcd(A,J)==1:return A
	BU=[Q0(1,J)for A in A(32)];BV=[Aq()for A in A(32)];BW=[Q0(1,J)for A in A(32)];BX=[Aq()for A in A(32)];u=BV+BX;v=[u[0]];d=0
	for AI in u[1:]:v.append(v[-1]*AI%J);d+=1
	w=E(v[-1],-1,J);x=[0]*64
	for AJ in A(63,0,-1):x[AJ]=w*v[AJ-1]%J;w=w*u[AJ]%J;d+=2
	x[0]=w;Ar=[A*B%J for(A,B)in l(BU,x[:32])];As=[A*B%J for(A,B)in l(BW,x[32:])];d+=64;AK=[1];Y=n(u);Y[3]=Y[3]*Ag%J;Y[47]=Y[47]*Ah%J;e=[Y[0]]
	for AI in Y[1:]:e.append(e[-1]*AI%J)
	y,AL,At=0,63,0
	while y<AL:
		AM=(y+AL)//2;At+=1
		if G.gcd(e[AM],J)>1:AL=AM
		else:y=AM+1
	BY=G.gcd(e[-1],J)==J and At<=6 and 1<G.gcd(e[y],J)<J
	for BZ in Ar:AK=S(AK,[-BZ%J,1])
	def AN(pts):
		A=pts
		if C(A)==1:return[-A[0]%J,1],N,N,1
		B=C(A)//2;D=AN(A[:B]);E=AN(A[B:]);return S(D[0],E[0]),D,E,C(A)
	Au=AN(As);Av=Au[0];Ba=[(AK[A]-Av[A])%J for A in A(32)];Bb=Av[::-1];z=[1];AO=1
	while AO<32:A0=U(2*AO,32);Aw=S(Bb[:A0],z)[:A0];Ax=[-A%J for A in Aw];Ax[0]=(2-Aw[0])%J;z=S(z,Ax)[:A0];AO=A0
	Bc=S(Ba[::-1],z)[:32]
	def AP(Mc,nd):
		D,A,B,C=nd
		if A is N:return[Mc[0]%J]
		return AP(S(Mc,B[0][::-1])[B[3]:C],A)+AP(S(Mc,A[0][::-1])[A[3]:C],B)
	Bd=BY and d==253 and d<=256 and AE(B==G.prod((A-B)%J for B in Ar)%J for(A,B)in l(As,AP(Bc,Au)));f=L(D.LJ(A,A,A)[3]for A in D.NL);Ay=ceil(L(A9,1225)/64.);Be=ceil((2*L(A9,1225)+20)/64.);Az=1<<ceil(log2(2*(f+1)*Be));A_=6*Az*8+4*f*Ay*8*4+4*f*Ay*8;Bf=f==46080 and AE(D.LJ(C,E,A)[3]<=f for(B,C,E,A,B)in D.Ks.values()if A>0);Bg=B8 and BG and Ae and BT and Bd and Bf and Az<1<<54 and A_<1<<30;return h(ok=Bg,ecm_ram_mib=I(A_/(1<<20),2))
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
	def AG(s,c2,c0):
		B=[]
		for A in H:
			if A==2:B+=[(s,2,A)for(A,B)in((1,c2+c0),(0,c0),(-1,c2))if B%2==0]
			elif c2%A==0:B.append((s,A,-1))
			else:
				C=-c0*j(c2,-1,A)%A
				if C==0:B.append((s,A,0))
				elif j(C,(A-1)//2,A)==1:D=AF(C,A);B+=[(s,A,D),(s,A,(A-D)%A)]
		return B
	p=AG(o,1,5);r=AG(q,3,7);N={A for A in p if A not in W};P={A for A in r if A not in W};X=[B for B in p if B[1]>=A];Y=[B for B in r if B[1]>=A];AX=J(A in N for A in X)/D(X);AY=J(A in P for A in Y)/D(Y);Z=[B for B in p if B[1]<A];b=[B for B in r if B[1]<A]
	def AZ(u0,u1,v0,v1):
		A=v1;B=v0;C=u1;D=u0
		while 1:
			E=D*D+C*C;F=B*B+A*A
			if F<E:D,C,B,A=B,A,D,C;E,F=F,E
			G=V((D*B+C*A)/E)
			if not G:return D,C,B,A
			B-=G*D;A-=G*C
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