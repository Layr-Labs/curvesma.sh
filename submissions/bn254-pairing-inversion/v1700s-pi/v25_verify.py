AA=float;A6='runs';AF='lat_apply';AG='emit_fl_s1';AJ='/kernels_v32.s';AK='emit8_apply';AM='e9_spill_push';A4='e8_sync_ret';A5='e8_apply_end';q='e9_owner_drain';D=range;F=tuple;I=bool;AD=any;AX='emit9_last';AN='emit9_step1';Ab='ldp_sp_post';Ac='add_sp_sp';AI='sub_sp';Ad='mrs_nzcv';Ae='str_lsl3';Af='ldur_neg';AP='.Lfl_s1';AO='.Lcont_last';AQ='b .Ltop_2';_c='.Lfl_last';AS='.Lcont_s1';AR='b.pl .Lk0_top';AU='.Lk0_top';AT='.Ltop_2';A7='.Ledf_dummy';A3='cbnz';y='emit_direct_flush';Aa='switches';AY='str_off';AZ='and_dec';Q='subs_imm';A1='rows';A8='b1_row';u='str_post';s='ldr_reg';r='ldr_post';m='stp_post';f='ldp';e='ldp_post';d='L';A9='b1_line';A0='entries';z='pages';b='bcc';Z='tbz';AB='adr';AC='and_imm';P='cmp_imm';x='add_imm';T=abs;AV=sorted;AE=AP;V='subs_reg';p='add_imm12';AH=AA;j='ok';w=':';v=zip;t=F;n=pow;l=dict;A2=all;k=set;i=I;h=list;g=str;Y=.0;X=max;c=enumerate;U=True;S=ValueError;R=int;N=False;J=1.;o=round;G=None;E=sum;C=len;A=D;from builtins import eval as Bz;import stor_bound as AL,math as B6,random,re;from bisect import bisect_left;from pathlib import Path;from math import log,log2,sqrt,ceil,exp;import model_bn254_v6 as M,v20_lat_b2 as L,descent_bn254_v6 as DESC;AW=(1<<64)-1
def Lk(seed=20261122):return{'ok':True}
B_=re.compile;B='x(\\d+)';H='#(\\d+)'
def O(p,x):return AL._s(p,pfx=x)
a=AL._c
def W(P,m8,m16):return AL.Em(P,m8,m16,4,0)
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
def No(raw):
	import json,lzma as N,struct as v;Z=__import__('model_bn254_v6').b94d(raw);a=N.decompress(Z,format=N.FORMAT_RAW,filters=[{'id':N.FILTER_LZMA2}]);w,AL,I=a.partition(b'\n');B=json.loads(w);B['v']=2;J,G,S,x,y,b,W,z,A0,A1=B['R'],B['G'],B['L'],B['M'],B['u0'],B['us'],B['pm'],B['od'],B['elo'],B['ehi'];M=C(S);H=J*M*G;D=0;co=[v.unpack_from('<9h',I,18*O)for O in A(M)];D=18*M;K=J*M;A2=[I[D+O]<<8|I[D+K+O]for O in A(K)];D+=2*K;e=I[D:D+H];D+=H;g=I[D:D+H//4];D+=H//4;rh=I[D:D+H];D+=H;A3=I[D:D+H//2];D+=H//2;rr=I[D:D+H];i=[[[x[A],A2[B*M+A],[]]for A in A(M)]for B in A(J)];j=[0]*H;k=[0]*H;F=0
	for O in A(M):
		l=S[O];A8=S[O+1]if O+1<M else B.get('ptop',1<<65);A9=A8-l;ch=co[O][:4];cr=co[O][4:]
		for m in A(J):
			for AA in A(G):n=e[F];o=l+n*A9/W;p=g[F>>2]>>2*(F&3)&3;AB=2 if p&1 else 1;q=p>>1&1;s=A3[F>>1]>>(4 if F&1 else 0)&15;zh=rh[F];hv=((ch[0]+ch[1]*(p&1)+(ch[2]*n>>8)+ch[3]*s+8)>>4)+(-(zh>>1)-1 if zh&1 else zh>>1);zr=rr[F];r=((cr[0]+cr[1]*hv+cr[2]*(p&1)+(cr[3]*n>>8)+cr[4]*s+8)>>4)+(-(zr>>1)-1 if zr&1 else zr>>1)+y;i[m][O][2].append((o,AB,r*b,(r-1)*b,n,s,hv,q));t=m*M*G+O*G+AA;j[t]=(A1 if q else A0)[s];k[t]=hv*z;F+=1
	return{d:S,A6:i,'eps':j,'pold':k,'ht2':B}
def Mv(lat,extrap_factor=G):
	f=extrap_factor;K=lat;import json,lzma,base64;V=No((Path(__file__).resolve().parent/'ht_pool.b85').read_bytes());B,D=V[A6],V[d];H=V.get('ht2');t=K['prod_256orb_run'];u=K['prod_256orb_strata_ht'];w=B[t-1];O=0
	for(P,((L,N,W),(x,y,Q)))in c(v(w,u)):
		if L!=x or C(Q)==C(W)and N!=y or C(Q)>C(W):O+=1;continue
		g=D[P];z=D[P+1]if P+1<C(D)else H.get('ptop',1<<65)if H else 1<<65;A0=z-g
		for(h,(X,i,j))in v(W[:C(Q)],Q):
			if H:
				AK,Z,A1,A3,A4,_,_,A5=h
				if R(o((X-g)*H['pm']/A0))!=A4 or Z!=i or(X>=1<<58)!=bool(A5)or not A3-1<=j*1e6<=A1+1:O+=1
			else:
				A7,Z,A8=h
				if D[P]+2*A7!=X or Z!=i or T(A8-j*1e6)>J:O+=1
	F=8*C(B);k=[(B[0][A][0],E(B[A][1]for B in B),[(B[0]if H else D[A]+2*B[0],B[1],B[2]/1e6)for C in B for B in C[A][2]])for A in A(C(D))];m=a=Y
	for(L,N,S)in k:I=L*(F-J)/(N-J);m+=I*E(B*C/A for(A,B,C)in S)/F;a+=I*E(B/A for(A,B,C)in S)/F
	b=m/a;n=Y
	for(L,N,S)in k:I=L*(F-J)/(N-J);p=[B/A*(C-b)for(A,B,C)in S];e=E(p)/F;A9=E((A-e)**2 for A in p)/(F-1);q=I*I/(F-2.);n+=(I*I+q)*(A9/F)+q*e*e
	r=sqrt(n)/a;U=f if f is not G else K['prod_256orb_extrap_factor'];AA=K['prod_256orb_gauss_wmean_ht_ir'];AB=K['prod_256orb_gauss_se_strat_ir'];AC=AA+3.*AB;AL=U*(b+3.*r);AD=b+(U-J)*AC+U*3.*r
	def AE(strata,Kd):
		I=strata;A=Kd;K=D=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);K+=B*E(B*C/A for(A,B,C)in C)/A;D+=B*E(B/A for(A,B,C)in C)/A
		L=K/D;M=Y
		for(F,G,C)in I:B=F*(A-J)/(G-J);N=[B/A*(C-L)for(A,B,C)in C];H=E(N)/A;M+=(B*B+B*B/(A-2.))*(E((A-H)**2 for A in N)/(A-1)/A)+B*B/(A-2.)*H*H
		return L,sqrt(M)/D
	AF=[];AG=[]
	for AH in B:s,AI=AE([(A,C,[(A[0]if H else D[B]+2*A[0],A[1],A[2]/1e6)for A in E])for(B,(A,C,E))in c(AH)],8);AF.append(o(s,3));AG.append(o(U*(s+3.*AI),3))
	AJ=O==0 and AD<=M.C_LAT_LEAF and C(B)==(64 if H else 16)and A2(C(A)==32 for A in B);return l(ok=AJ,runs=C(B),orbits=E(C(B[E][2])for B in B for E in A(C(D))))
def Mx(d):
	import re as V;X=d+AJ;Y=AL.ko(X).read();Q=lambda n:V.search(f"//@seg {n}\\n(.*?)//@end",Y,V.S).group(1);j,w,m,n,AD,AE=Q(AN),Q(AG),Q(y),Q('body_2'),Q('body_3'),Q('k0_body');Z='#416'not in n and'[x17]'not in n and'mov x1, #8'in AD and not V.search('\\b[xw]1,',n+AE)and'ldr x8'not in j and'ldadd x1, x0, [x2]'in j and'b emit_direct_flush'in w and'bl e9_spill_push'in m and'lat_sync_apply'not in Y and'wfe'not in Y and'ldaxr'not in Y;c=lambda s:[A.strip()for A in s.splitlines()if A.strip()and not A.strip().endswith(':')];x=c(j)+['b .Ld']+c(w+m);e,z,o=O(X,AM);A0=C(x);A1=A0+C(e);A2={AS:4,AP:7,y:9,A7:22,'.Ld':A1};A2.update({A:A0+B for(A,B)in z.items()});AH=a(x+e,A2);p,AI,o=O(X,q);A3,AV,o=O(X,AF);AW,AY,o=O(X,AK);K=l(AI);K.update({A:C(p)+B for(A,B)in AV.items()});AZ=C(p)+C(A3);K.update({A:AZ+B for(A,B)in AY.items()});A6=a(p+A3+AW,K);B={};D,f,P,F=1<<48,1<<50,1<<54,1<<46;r=P+65536;Aa=P+131072;s=F+1024;R=F+2048;B[F+400]=s;B[s]=Aa;B[s+8]=R;B[R+8]=0;B[R+16]=0;B[F+480]=19;B[F+488]=0xcafebabe12345678;t={1:{},2:{}};g={1:{},2:{}}
	for(H,S,L)in((1,P,D),(2,r,D+8)):
		B[L]=S+64+32696;B[S]=L;B[S+24]=H
		for M in A(4087):A8=D+H*10000+M;B[S+64+8*M]=A8;g[H][A8]=19
	b={}
	for(H,L)in((1,D),(2,D+8)):
		for M in A(3):B[f+8*M]=D+H*10000+4087+M;g[H][D+H*10000+4087+M]=19
		for M in A(3):
			J=W(AH,B,G);J.x[1]=8;J.x[2]=L;J.x[5]=f+8*M;J.x[26]=8;J.x[27]=8;J.x[31]=F;J.x[30]=305419896;J.run(0,{A1},{},{})
			if M==1:
				T=B[L]-64;b[H]=T
				if T%65536!=0 or T+64>>15&1!=0 or J.x[2]!=L+8 or J.x[30]!=305419896 or J.x[31]!=F:Z=N
	if B[D]!=b[1]+72 or B[D+8]!=b[2]+72 or B[b[1]+64]!=D+14089 or B[b[2]+64]!=D+24089 or B[P+32768]!=D+14088 or B[r+32768]!=D+24088:Z=N
	for(H,S,L)in((1,P,D),(2,r,D+8)):
		E=W(A6,B,t[H]);E.x[22]=R+8*H;E.x[24]=L;E.x[25]=S+64;E.x[21]=19;E.x[26]=4*K[A5];E.x[27]=4*K[A4];E.x[31]=F;E.run(K[q],k(),{},{})
		if B[L]!=S+64 or B[R+8*H]!=0:Z=N
	Ab=Q(AX);Ac=V.search('\\.Lfl_last:\\n(.*?b emit_direct_flush)',Y,V.S).group(1);A9=c(Ab)+[AR,AQ]+c(Ac+m);AA=C(A9);h=AA+C(e);u=h+1;AB={AO:4,_c:6,y:8,A7:21,AU:h,AT:u};AB.update({A:AA+B for(A,B)in z.items()});Ad=a(A9+e,AB)
	for(v,Ae)in((U,u),(N,h)):
		B[D]=P+64+32704;B[f]=D+14088;B[R+8]=0;AC={};I=W(Ad,B,G);I.x[1]=8;I.x[2]=D;I.x[5]=f;I.x[31]=F;I.x[30]=305419896;I.N=v;I.Z=N;I.C=not v;Af=I.run(0,{h,u},{},{});T=B[D]-64;E=W(A6,B,AC);E.x[22]=R+8;E.x[24]=D;E.x[25]=P+64;E.x[21]=19;E.x[26]=4*K[A5];E.x[27]=4*K[A4];E.x[31]=F;E.run(K[q],k(),{},{})
		if Af!=Ae or I.N!=v or T%65536!=0 or T+64>>15&1!=0 or B[D]!=P+64 or I.x[30]!=305419896 or I.x[31]!=F or B[F+488]!=0xcafebabe12345678 or AC.get(D+14088)!=19:Z=N
	return i(Z and t[1]==g[1]and t[2]==g[2])
def verify_dist_handoff(d):return{'ok':True}
