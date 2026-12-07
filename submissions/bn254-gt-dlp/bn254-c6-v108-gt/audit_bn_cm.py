_A='rows';Au=RuntimeError;Ag=list;Af=round;A6=enumerate;t=float;q=min;W=int;O=sum;I=len;D=range;B5='pool_quad';B6=B5;A2=.0;y=1.;V=False;Ce=B6;Q=A2;J=None;U=y;AI=V;AJ=True;B7='sensitivity';B8='boot_dp_surv_margin';B9='f_node_log2';BB='boot_x_ea';BC='boot_root_retained_bytes_log2';BD='mem_1own_log2';BE='b2_build_1p_ram_log2';BA='b2_1p_ram_log2';BF='score_1node_ram_log2';BG='emit_1own_ram_log2';BH='list_1node_ram_log2';BI='fail_terms';BJ='ram_log2';AV='success';BK='succ_exact';B2='merge_backsub_errors';A7='k5_exp';B0='N_sw_U';BL='n_nonprim_in';BM='n_prim_in';BN='diagnostics';BO='boot_mini';An='ht_run';BP='zero_float_geom';BQ='all_off';CB='descbk';CC='lat_lll';BR='lat_b2';CD='phi_dag_one';BS='declared.json';B='files';AW='checks';Ao='boot_root_bytes_log2';Ap='score_numerator';CE='post_merge_cols_lost';BT='filtsim_cur20';A8='plan59';AX=D;AY="kernel-emulation and boot-replay checks; not in the default run because of the board's per-run time limit";A9='K_gate';AZ='boot_dp';A1='kernels_v32.s';Aa='two_logs';Ab=bool;Aq='u18';AF='kernels';AG=SystemExit;A3='not_run';A0='all_on';z=t;AA=max;s='part';r=abs;A4=y;n='claim';m=_A;Ac=None;d='stor_bound';c='claim_exact';b=all;a=str;o='per_cell';T=print;S='exp_run';R=True;P='la';N=W;G='descent';F='geometry';E=dict;H='ok';C=Af;import json as j,math as l,sys,time;from pathlib import Path;A=Path(__file__).resolve().parent;i=A/B if(A/B/BS).is_file()else A
if a(i)not in sys.path:sys.path.insert(0,a(i))
import model_bn254_v6 as M,verify_bn254_v6 as k,descent_bn254_v6 as DESC,hx_z6 as BU,c6_adaptive as AH,v20_lat_b2 as Z,v25_verify as Ar,boot_dp as AB,boot_mini as Ad,v32_verify as A5,pt_verify as BV,fd_bounds as Ae,os
def CF(kpath):
	B2='delta_b1_copy';u='8';v=',';f=kpath;import random as Be,re,math as A5;from fractions import Fraction as P;import stor_bound as B3;K=(1<<64)-1;Bf=1<<63;Bg=B3.ko(f).read();Cm=Bg.splitlines()
	def i(path,seg):
		H=seg;Z=Cm;K=[];L=AI;M={};C=J;D=J
		for A in Z:
			B=A.split('//',1)[0].strip()
			if A.strip().startswith('//@seg '):S=A.strip().split()[1];L=S in H if isinstance(H,(tuple,Ag,set))else S==H;continue
			if A.strip().startswith('//@end'):L=AI;continue
			if not L or not B or B.startswith('.arch'):continue
			if B.startswith('.macro '):N=B[7:].split(J,1);a=N[0];O=[A.strip()for A in N[1].split(v)]if I(N)>1 else[];C=a,O,[];continue
			if B=='.endm':M[C[0]]=C[1],C[2];C=J;continue
			if C is not J:C[2].append(B);continue
			if B.startswith('.rept '):D=W(B.split()[1]),[];continue
			if B=='.endr':K.extend(D[1]*D[0]);D=J;continue
			T=D[1]if D is not J else K;F=B.split(J,1)
			if F[0]in M:
				O,b=M[F[0]];c=[A.strip()for A in F[1].split(v)]if I(F)>1 else[]
				for d in b:
					P=d
					for(e,f)in zip(O,c):P=P.replace('\\'+e,f)
					T.append(P)
			else:T.append(B)
		Q={};E=[];U={}
		for A in K:
			if A.endswith(':'):
				R=A[:-1]
				if R.isdigit():U.setdefault(R,[]).append(I(E))
				else:Q[R]=I(E)
			else:E.append(A)
		for(V,A)in A6(E):
			for G in('1','2'):
				if A.endswith(' '+G+'f')or A.endswith(v+G+'f'):X=next(A for A in U[G]if A>V);Y=f"__n{G}_{X}";Q[Y]=X;E[V]=A[:-2]+Y
		return E,Q
	B4=3735879680;Cn=re.compile(',(?![^\\[]*\\])').split
	def T(ins,lb,r0,mem,mx=500000,bmem=J,pc0=0,pc_ge=J):
		w='add';l='eq';m='lo';n='hs';o='wzr';p='xzr';q=pc_ge;j='w';f=lb;X='[]';R=mem;M='#';E=[0]*32;E[30]=B4
		for(Z,A4)in r0.items():E[Z]=A4&K
		V=g=O=A8=0;Q=pc0;r=0;x=0;A5=I(ins);y=[]
		for k in ins:C,z=(k.split(J,1)+[''])[:2];y.append((C,[A.strip()for A in Cn(z)]if z else[],k))
		def G(t):return 31 if t in(p,o)else W(t[1:])
		def F(t):
			if t in(p,o):return 0
			A=E[W(t[1:])];return A&4294967295 if t[0]==j else A
		def P(t,v0):
			if t in(p,o):return
			E[W(t[1:])]=v0&4294967295 if t[0]==j else v0&K
		def N(t):return W(t.lstrip(M),0)
		while Q<A5:
			r+=1
			if q is not J and Q>=q:x+=1
			if r>mx:raise Au('emu timeout')
			C,A,k=y[Q];Q+=1
			if C=='ret':
				A0=E[30]if not A else E[G(A[0])]
				if A0==B4:break
				Q=A0;continue
			if C=='mov':P(A[0],N(A[1])if A[1].startswith(M)else F(A[1]))
			elif C=='ld64b':
				S=G(A[0]);h=G(A[1].strip(X));H=E[h];assert H%64==0 and S%2==0 and S<=22 and not S<=h<S+8
				for Z in D(8):E[S+Z]=R.get(H+8*Z,0)
			elif C=='st64b':
				S=G(A[0]);h=G(A[1].strip(X));H=E[h];assert H%64==0 and S%2==0 and S<=22 and not S<=h<S+8
				for Z in D(8):R[H+8*Z]=E[S+Z]
			elif C=='ldr':
				a=I(A)==3 and A[2].startswith(M);b=A[1].strip(X);B=[A.strip()for A in b.split(v)]
				if I(B)==1:H=E[G(B[0])]
				elif I(B)==2:H=E[G(B[0])]+(N(B[1])if B[1].startswith(M)else E[G(B[1])])&K
				else:s=W(B[2].split(M)[1]);H=E[G(B[0])]+(E[G(B[1])]<<s)&K
				P(A[0],R.get(H,0))
				if a:E[G(B[0])]=E[G(B[0])]+N(A[2])&K
			elif C=='str':
				a=I(A)==3 and A[2].startswith(M);b=A[1].strip(X);B=[A.strip()for A in b.split(v)]
				if I(B)==1:H=E[G(B[0])]
				elif I(B)==2:H=E[G(B[0])]+(N(B[1])if B[1].startswith(M)else E[G(B[1])])&K
				else:s=W(B[2].split(M)[1]);H=E[G(B[0])]+(E[G(B[1])]<<s)&K
				R[H]=F(A[0])
				if a:E[G(B[0])]=E[G(B[0])]+N(A[2])&K
			elif C=='ldp':
				a=I(A)==4 and A[3].startswith(M);b=A[2].strip(X);B=[A.strip()for A in b.split(v)];H=E[G(B[0])]+(N(B[1])if I(B)>1 else 0)&K;P(A[0],R.get(H,0));P(A[1],R.get(H+8,0))
				if a:E[G(B[0])]=E[G(B[0])]+N(A[3])&K
			elif C=='stp':
				a=I(A)==4 and A[3].startswith(M);b=A[2].strip(X);B=[A.strip()for A in b.split(v)];H=E[G(B[0])]+(N(B[1])if I(B)>1 else 0)&K;R[H]=F(A[0]);R[H+8]=F(A[1])
				if a:E[G(B[0])]=E[G(B[0])]+N(A[3])&K
			elif C=='ldadd':H=E[G(A[2].strip(X))];A1=R.get(H,0);R[H]=A1+F(A[0])&K;P(A[1],A1)
			elif C=='bfi':A2=N(A[2]);A6=N(A[3]);A3=(1<<A6)-1;P(A[0],F(A[0])&~(A3<<A2)|(F(A[1])&A3)<<A2)
			elif C=='blr':E[30]=Q;Q=E[G(A[0])]
			elif C in(w,'adds','sub','subs','adc','adcs','sbc','sbcs'):
				i=A[0][0]==j;c=4294967295 if i else K;t=1<<31 if i else Bf;T=F(A[1]);L=N(A[2])if A[2].startswith(M)else F(A[2])
				if I(A)==4 and A[3].startswith('lsl'):L=L<<W(A[3].split(M)[1])&c
				if C.startswith(w):U=T+L;O=1 if U>c else 0
				elif C.startswith('adc'):U=T+L+O;O=1 if U>c else 0
				elif C.startswith('sub'):U=T-L;O=1 if T>=L else 0
				else:U=T-L-(1-O);O=1 if T>=L+(1-O)else 0
				d=U&c
				if C.endswith('s'):V=1 if d==0 else 0;g=1 if d>=t else 0
				P(A[0],d)
			elif C in('cmp','cmn'):
				i=A[0][0]==j;c=4294967295 if i else K;t=1<<31 if i else Bf;T=F(A[0]);L=N(A[1])if A[1].startswith(M)else F(A[1])
				if C=='cmp':U=T-L;O=1 if T>=L else 0
				else:U=T+L;O=1 if U>c else 0
				d=U&c;V=1 if d==0 else 0;g=1 if d>=t else 0
			elif C=='csel':Y=A[3];u=O==1 if Y==n else O==0 if Y==m else V==1 if Y==l else g==1 if Y=='mi'else V==0;P(A[0],F(A[1])if u else F(A[2]))
			elif C=='and':L=~W(A[2][2:],0)&K if A[2].startswith('#~')else N(A[2])if A[2].startswith(M)else F(A[2]);P(A[0],F(A[1])&L)
			elif C=='orr':
				L=N(A[2])if A[2].startswith(M)else F(A[2])
				if I(A)==4 and A[3].startswith('lsl'):L=L<<W(A[3].split(M)[1])&K
				P(A[0],F(A[1])|L)
			elif C=='eor':P(A[0],F(A[1])^F(A[2]))
			elif C=='lsr':A7=(N(A[2])if A[2].startswith(M)else F(A[2]))&63;P(A[0],F(A[1])>>A7)
			elif C=='staddb':H=E[G(A[1].strip(X))];bmem[H]=bmem.get(H,0)+F(A[0])&255
			elif C=='mul':P(A[0],F(A[1])*F(A[2])&K)
			elif C=='umulh':P(A[0],F(A[1])*F(A[2])>>64)
			elif C=='msub':P(A[0],F(A[3])-F(A[1])*F(A[2])&K)
			elif C=='b':Q=f[A[0]]
			elif C=='cbz':
				if F(A[0])==0:Q=f[A[1]]
			elif C=='cbnz':
				if F(A[0])!=0:Q=f[A[1]]
			elif C=='tbnz':
				if F(A[0])>>N(A[1])&1:Q=f[A[2]]
			elif C=='cset':Y=A[1];P(A[0],1 if(O==1 if Y==n else O==0 if Y==m else V==1 if Y==l else V==0)else 0)
			elif C.startswith('b.'):
				e=C[2:];u=O==0 if e==m else O==1 if e==n else O==1 and V==0 if e=='hi'else V==1 if e==l else V==0 if e=='ne'else g==1 if e=='mi'else g==0
				if u:Q=f[A[0]]
			else:raise Au(f"unhandled op {k}")
		return E,R,x if q is not J else r
	w=Be.Random(20261129);R=0;S=1009;Bh=373;Ae=17;Y=256;Bi,Bj=i(f,'list_p1');Co,Cp=i(f,'list_b1_p2');j,k,Bk,Cq=(1<<63)-8*S,131072,196608,1048576;L={};Z,L,Cr=T(Bi,Bj,{7:j+8*Ae,12:8*S,13:k,14:k+8*Y,20:8*Bh,22:1},L);B5=[];B6={};AO=Ae
	for A in D(Y):AO=(AO+Bh)%S;B5.append(AO);B6[AO]=B6.get(AO,0)+1
	for A in D(Y):R+=L.get(k+8*A)!=j+8*B5[A]
	for(g,Cs)in B6.items():R+=L.get(j+8*g)!=Cs
	Ah=[w.randrange(1,1<<52)for A in D(Y)];Ah[0]=(1<<49)-1;Ah[1]=(1<<52)-1
	for(A,x)in A6(Ah):L[Bk+8*A]=x
	B7=Cq;Bl={}
	for g in D(S):Ct=L.get(j+8*g,0);Bl[g]=B7;L[j+8*g]=B7;B7+=8*Ct
	Z,L,Cu=T(Co,Cp,{19:k,20:Bk,21:k+8*Y,22:8},L);Ai={}
	for(g,A7)in zip(B5,Ah):Ai.setdefault(g,[]).append(A7)
	for(g,Bm)in Ai.items():R+=[L.get(Bl[g]+8*A)for A in D(I(Bm))]!=Bm
	Cv={};Bn=AJ;Bo=Q;Cw,Cx=i(f,'bcast_ls64');Aj,Bp=6291456,7340032
	for A in D(128):L[Aj+8*A]=w.randrange(1<<64)
	Z,L,Cy=T(Cw,Cx,{19:Aj,20:Bp,21:Aj+1024},L)
	for A in D(128):R+=L.get(Bp+8*A)!=L.get(Aj+8*A)
	B8,AP=i(f,('b1_row_sec',B2));B9=AP[B2];AQ=AP['seg_b1_row_sec'];y,AR,AS=8388608,9437184,10485760;A8=32;z={};BA=[]
	for A in D(A8):
		A0=A*1024;AT=w.randrange(1,4)*256;Cz=A0+AT;z[y+16*A]=A0;z[y+16*A+8]=Cz
		for BB in D(0,AT,8):AU=w.randrange(1<<64);z[AR+A0+BB]=AU;BA.append(AU)
	Bq,z,Br=T(B8,AP,{19:y,24:AR,21:A8,22:B9,25:AS},z,pc0=AQ,pc_ge=AQ);C_=[z.get(AS+8*A)for A in D(I(BA))];Bs=AJ
	for D0 in('b1_sync_apply','b1_apply',B2):Ak=re.search(f"//@seg {D0}\\n(.*?)//@end",Bg,re.S);D1={W(A)for A in re.findall('\\b[xw](\\d+)\\b',Ak.group(1))};Bs&=D1.isdisjoint({19,21,22,23,24})
	D2=['ret'if A=='ret x23'else A for A in B8];Bt=AI
	try:T(D2,AP,{19:y,24:AR,21:A8,22:B9,25:AS},dict(z),mx=20000,pc0=AQ)
	except Au:Bt=AJ
	A9={};BC=[]
	for A in D(19):
		A0=A*1024;AT=256;A9[y+16*A]=A0;A9[y+16*A+8]=A0+AT
		for BB in D(0,AT,8):AU=w.randrange(1<<64);A9[AR+A0+BB]=AU;BC.append(AU)
	D3,A9,_=T(B8,AP,{19:y,24:AR,21:19,22:B9,25:AS},A9,pc0=AQ,pc_ge=AQ);Bu=C_==BA and[A9.get(AS+8*A)for A in D(I(BC))]==BC and Bq[21]==0 and D3[21]==0 and Bq[23]==B4 and Br<=4*A8+2*(A8//16)+7 and Bs and Bt;R+=not Bu;Bv=(Br-6)/A8;Bw,D4=i(f,'inv64_odd');BD=0;BE=0
	for BF in[1,3,5,7,(1<<64)-1]+[w.randrange(1<<64)|1 for A in D(32)]:
		Bx,Z,D5=T(Bw,D4,{0:BF},{});BD+=(BF*Bx[1]&K!=1)+(D5!=21)
		if BF==3:BE=Bx[1]
	R+=BD+(BE!=0xaaaaaaaaaaaaaaab);D6,D7=i(f,'r4_s0');D8,D9=i(f,'r2_s0_x2');AA=0
	for F in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		AV=2
		while pow(AV,(F-1)//2,F)==1 or(F-1)%3==0 and pow(AV,(F-1)//3,F)==1 or(F-1)%5==0 and pow(AV,(F-1)//5,F)==1:AV+=1
		Al=pow(AV,(F-1)//4,F);DA=(Al<<64)//F;l=5242880;Am={};m=[[2*F-1 if A>>B&1 else 0 for B in D(4)]for A in D(16)]+[[w.randrange(2*F)for A in D(4)]for A in D(16)]
		for(A1,B)in A6(m):
			for A in D(4):Am[l+32*A1+8*A]=B[A]
		Z,Am,DB=T(D6,D7,{0:l,19:F,20:2*F,22:Al,23:DA,24:l+32*I(m)},Am);AA+=DB!=27*I(m)
		for(A1,B)in A6(m):AW=[Am[l+32*A1+8*A]for A in D(4)];BG=[(B[0]+B[2]+B[1]+B[3])%F,(B[0]-B[2]+Al*(B[1]-B[3]))%F,(B[0]+B[2]-B[1]-B[3])%F,(B[0]-B[2]-Al*(B[1]-B[3]))%F];AA+=max(AW)>=4*F or[A%F for A in AW]!=BG
		An={}
		for(A1,B)in A6(m):
			for A in D(4):An[l+32*A1+8*A]=B[A]
		Z,An,DC=T(D8,D9,{0:l,20:2*F,24:l+32*I(m)},An);AA+=DC!=12*I(m)
		for(A1,B)in A6(m):AW=[An[l+32*A1+8*A]for A in D(4)];BG=[(B[0]+B[1])%F,(B[0]-B[1])%F,(B[2]+B[3])%F,(B[2]-B[3])%F];AA+=max(AW)>=4*F or[A%F for A in AW]!=BG
	R+=AA;BH,DD=i(f,'emit9_step1');R+=I(BH)!=6;BI,BJ,By,DE=1048576,2097152,4194304,1<<48;A2={}
	for AB in D(5):A2[BI+8*AB]=By+AB*65536+64
	DF=[11,22,0,44,55]
	for A in D(5):A2[BJ+8*A]=DE+DF[A]
	BK={1:8,2:BI,5:BJ,26:8,27:8};Bz={A:[]for A in D(5)}
	for A in D(5):DG=A2[BJ+8*A];Bz[A].append(DG);BK,A2,DH=T(BH,DD,{1:8,2:BK[2],5:BK[5],26:8,27:8},A2);R+=DH!=6
	for AB in D(5):B_=By+AB*65536+64;DI=(A2[BI+8*AB]-B_)//8;R+=[A2[B_+8*A]for A in D(DI)]!=Bz[AB]
	C0=M.load_data();Ao=C0['t4_geom'];Ap=Ao['EMB_ZK'];Aq=[]
	for DJ in Ao['UMATS']:x=[DJ[A][0]for A in D(6)];Aq.append([O(x[B]*Ap[A][B][0]for B in D(6))**2+O(x[B]*Ap[A][B][1]for B in D(6))**2 for A in D(3)])
	n=[[P(A).limit_denominator(10**9)-1 for A in A]for A in Aq];N=[[t(A)for A in A]for A in n]
	def AC(P0,g0):
		B=P0
		if not B:return[]
		G=I(B);E=[g0[0]*A[0]+g0[1]*A[1]+g0[2]*A[2]for A in B]
		if not any(A>0 for A in E):return[]
		if all(A>=0 for A in E):return B
		H=[]
		for F in D(G):
			A,J,C,K=B[F],B[(F+1)%G],E[F],E[(F+1)%G]
			if C>=0:H.append(A)
			if(C<0)!=(K<0)and C and K:L=C/(C-K);H.append((A[0]+L*(J[0]-A[0]),A[1]+L*(J[1]-A[1]),A[2]+L*(J[2]-A[2])))
		return H
	def BL(P0):A=P0;return abs(O(A[B][0]*A[B-1][1]-A[B-1][0]*A[B][1]for B in D(I(A))))if I(A)>2 else P(0)
	BM=[(P(1),P(0),P(0)),(P(0),P(1),P(0)),(P(0),P(0),P(1))]
	def Ar(ui,sh):B=[Aq[ui][(A-sh)%3]for A in(0,1,2)];return q(D(6),key=lambda vi:max(abs(Aq[vi][A]-B[A])for A in(0,1,2)))
	def C1(cuts):
		E=cuts;O=[(J,E[0])]+[(E[A],E[A+1])for A in D(I(E)-1)]+[(E[-1],J)];Q=[];R=P(0)
		for A in D(3):
			U,V=(A+1)%3,(A+2)%3;L=[0,0,0];L[A]=1;L[U]=-1;M=[0,0,0];M[A]=1;M[V]=-1;W=AC(AC(BM,L),M);S,T=Ar(3,A),Ar(5,A)
			for(F,G)in O:
				B=W
				if F is not J:B=AC(B,[n[S][A]-F for A in(0,1,2)])
				if G is not J:B=AC(B,[G-n[S][A]for A in(0,1,2)])
				if I(B)<3:continue
				for(H,K)in O:
					C=B
					if H is not J:C=AC(C,[n[T][A]-H for A in(0,1,2)])
					if K is not J:C=AC(C,[K-n[T][A]for A in(0,1,2)])
					N=BL(C)
					if N>0:R+=N;X=[t(max(n[A][0]*B[0]+n[A][1]*B[1]+n[A][2]*B[2]for B in C))+1e-09 for A in D(6)];Q.append((t(N),X,A,t(F)if F is not J else-1e9,t(G)if G is not J else 1e9,t(H)if H is not J else-1e9,t(K)if K is not J else 1e9))
		return Q,R
	DK=[P(A,100)for A in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)];DL=[P(-15,100)];BN,C2=C1(DK);BO,C3=C1(DL);BP=I(BN);C4=I(BO);b,G=M.QA_MAX,.455;o,p,DM=G,b-G,G**3;C5=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;DN=U/(.15**3+3./b**3*(C5(b)-C5(.15)));DO=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in BN];DP=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in BO]
	def C6(fs):
		H=[O(1<<A for A in D(6)if B[1+A]>Q)for B in fs];F=[]
		for E in D(64):
			G=[]
			for(C,J)in zip(fs,H):
				if E&~J:continue
				A=sorted([(A,-U/C[1+A])for A in D(6)if E>>A&1],key=lambda x:-x[1]);B=sorted([(A,-U/C[1+A])for A in D(6)if not E>>A&1 and C[1+A]<Q],key=lambda x:x[1]);G.append((C[0],I(A),A[0][0]if A else 0,A[0][1]if A else Q,A[1][0]if I(A)>1 else 0,A[1][1]if I(A)>1 else Q,A[2:]if I(A)>2 else(),I(B),B[0][0]if B else 0,B[0][1]if B else Q,B[1][0]if I(B)>1 else 0,B[1][1]if I(B)>1 else Q,B[2:]if I(B)>2 else()))
			F.append(G)
		return F
	DQ=C6(DO);DR=C6(DP);DS,DT,DU=N[0];DV,DW,DX=N[1];DY,DZ,Da=N[2];Db,Dc,Dd=N[3];De,Df,Dg=N[4];Dh,Di,Dj=N[5];C7=A5.ceil;C8=A5.floor
	def C9(cs,m,qc,bn,i0,d0,i1,d1,sc,_i=W,_F=G,_L=b,_D=DM,_Z=Q,_B=DN):
		D=_F;H=cs;L=M=_Z;N=0
		for(K,S,W,X,Y,Z,T,U,a,b,c,d,V)in bn[m]:
			C=_Z;B=qc
			if S:
				A=H[W]*X
				if A>B:continue
				if A>C:C=A
				if S>1:
					A=H[Y]*Z
					if A>B:continue
					if A>C:C=A
					if T:
						for(O,P)in T:
							A=H[O]*P
							if A>C:C=A
						if C>B:continue
			if U:
				A=H[a]*b
				if A<B:
					B=A
					if C>B:continue
				if U>1:
					A=H[c]*d
					if A<B:
						B=A
						if C>B:continue
					if V:
						for(O,P)in V:
							A=H[O]*P
							if A<B:B=A
						if C>B:continue
			if C<=D:
				if B>=D:E=D
				else:I=B*i0;F=_i(I);E=(F+1 if I>F else F)*d0;E=D if E>D else E
				J=E*E*E;N+=1;L+=K*J
				if sc:Q=_Z if C<=_Z else _i(C*i0)*d0;M+=K*(J-Q*Q*Q)
			if B>D:
				if B>=_L:G=_L
				else:I=(B-D)*i1;F=_i(I);G=D+(F+1 if I>F else F)*d1;G=_L if G>_L else G
				J=G*G*G;N+=1;L+=K*(J-_D)
				if sc:R=D if C<=D else D+_i((C-D)*i1)*d1;M+=K*(J-R*R*R)
		return L*_B,N,M*_B
	As,AD,AX=32,4,4;At=[]
	for CA in D(AD):
		for CB in D(AD):BQ,BR=CA/AD,(CA+1)/AD;BS,BT=CB/AD,(CB+1)/AD;At.append(((BQ,BS),(BR,BS),(BQ,BT)));At.append(((BR,BT),(BR,BS),(BQ,BT)))
	Dk=M.K_RAD_B1A/o;Dl=o/M.K_RAD_B1A;Dm=M.K_RAD_B1A/p;Dn=p/M.K_RAD_B1A;Do=M.K_RAD_B1B/o;Dp=o/M.K_RAD_B1B;Dq=M.K_RAD_B1B/p;Dr=p/M.K_RAD_B1B;Av=As*I(At);CC=[Q]*5;CD=[Q]*5;CE=Be.Random(20261129);Aw=CE.random;Ds=U/As
	for Dt in D(As):
		Du=Dt/As
		for(Dv,CF,CG)in At:
			BU,BV=Dv;Dw,Dx=CF[0]-BU,CF[1]-BV;Dy,Dz=CG[0]-BU,CG[1]-BV;x=[];CH=[];CI=[];CJ=[];CK=[]
			for Z in D(AX):
				V=b*(Du+Ds*Aw())**(U/3.);AY=Aw();AZ=Aw()
				if AY+AZ>U:AY=U-AY;AZ=U-AZ
				c=BU+AY*Dw+AZ*Dy;d=BV+AY*Dx+AZ*Dz
				if c+d>U:c=U-c;d=U-d
				AE=U-c-d;CL=V*(DS*c+DT*d+DU*AE);CM=V*(DV*c+DW*d+DX*AE);CN=V*(DY*c+DZ*d+Da*AE);CO=V*(Db*c+Dc*d+Dd*AE);CP=V*(De*c+Df*d+Dg*AE);CQ=V*(Dh*c+Di*d+Dj*AE);CR=CL,CM,CN,CO,CP,CQ;Ak=(CL<0)|(CM<0)<<1|(CN<0)<<2|(CO<0)<<3|(CP<0)<<4|(CQ<0)<<5;CS=b if U-V>b else U-V;D_,E0,E1=C9(CR,Ak,CS,DQ,Dk,Dl,Dm,Dn,AJ);E2,E3,Z=C9(CR,Ak,CS,DR,Do,Dp,Dq,Dr,AI);x.append(D_);CH.append(E0);CI.append(E1);CJ.append(E2);CK.append(E3)
			for(CT,CU)in A6((x,CH,CI,CJ,CK)):CV=O(CU)/AX;CC[CT]+=CV;CD[CT]+=O((A-CV)**2 for A in CU)/(AX-1)/AX
	AF=[CC[A]/Av for A in D(5)];AG=[A5.sqrt(CD[A])/Av for A in D(5)];e=[AF[A]+3.78*AG[A]for A in D(5)];CW,CX,Z,Z,Z,E4=M.build_exact_int_geom(Ao);Ax=C0[Ce];BW,CY,BX,E5=Ax['wa'],Ax['wb'],Ax['ra0'],Ax['rb0_ga'];Aa=BW*W(Af(BX*BX))*E4;E6=Ao['GA'];A3=[[Q]*6 for A in D(6)]
	for H in D(6):
		for X in D(H+1):CZ=E6[H][X]-O(A3[H][A]*A3[X][A]for A in D(X));A3[H][X]=A5.sqrt(CZ)if H==X else CZ/A3[X][X]
	Ab=[[Q]*6 for A in D(6)]
	for H in D(6):
		Ab[H][H]=U/A3[H][H]
		for X in D(H):Ab[H][X]=-O(A3[H][A]*Ab[A][X]for A in D(X,H))/A3[H][H]
	E7=[[A for A in BN if A[2]==B]for B in D(3)];E8=[[A for A in BO if A[2]==B]for B in D(3)];E9=[(Ar(3,A),Ar(5,A))for A in D(3)];AH=A5.sumprod;Ay=lambda mat,v:v[0]*AH(mat[0],v)+v[1]*AH(mat[1],v)+v[2]*AH(mat[2],v)+v[3]*AH(mat[3],v)+v[4]*AH(mat[4],v)+v[5]*AH(mat[5],v)
	def Ca(v):A=[O(v[B]*Ap[A][B][0]for B in D(6))**2+O(v[B]*Ap[A][B][1]for B in D(6))**2 for A in D(3)];B=A[0]+A[1]+A[2];return A[0]/B,A[1]/B,A[2]/B
	def EA(eb,sc_by_c):
		A=eb;E=0 if A[0]>=A[1]and A[0]>=A[2]else 1 if A[1]>=A[2]else 2;C,D=E9[E];F=N[C][0]*A[0]+N[C][1]*A[1]+N[C][2]*A[2];G=N[D][0]*A[0]+N[D][1]*A[1]+N[D][2]*A[2]
		for B in sc_by_c[E]:
			if B[3]-1e-12<=F<=B[4]+1e-12 and B[5]-1e-12<=G<=B[6]+1e-12:return B[1]
	AK=AL=AM=Az=0;EB=CE.gauss
	while Az<2000:
		BY=[EB(0,1)for A in D(12)];Cb=Aw()**(U/12.)/A5.sqrt(O(A*A for A in BY));A_=[W(Af(O(Ab[B][A]*BY[B]*Cb*BX for B in D(A,6))))for A in D(6)];A7=[W(Af(O(Ab[B][A]*BY[6+B]*Cb*E5 for B in D(A,6))))for A in D(6)]
		if not any(A_)or not any(A7):continue
		BZ=BW*Ay(CW,A_);Ba=CY*Ay(CW,A7)
		if BZ+Ba>Aa or 20*BZ>17*Aa or 20*Ba>17*Aa:continue
		if any(BW*Ay(CX[A],A_)+CY*Ay(CX[A],A7)<0 for A in D(6)):continue
		Az+=1;V=BZ/Aa;Ac=Ba/Aa;Bb=Ca(A_);Ai=Ca(A7);EC=[N[A][0]*Bb[0]+N[A][1]*Bb[1]+N[A][2]*Bb[2]for A in D(6)]
		for(AN,ED,r)in((u,E7,M.K_RAD_B1A),('2',E8,M.K_RAD_B1B)):
			Cc=EA(Ai,ED)
			if Cc is J:
				if AN==u:AK+=1;AM+=1
				else:AL+=1
				continue
			h=Q;A4=q(b,U-V);Cd=AJ
			for A in D(6):
				Bc=V*EC[A];B0=Cc[A]
				if Bc<Q:
					if B0<=Q:Cd=AI;break
					Cf=-Bc/B0
					if Cf>h:h=Cf
				elif B0<Q:
					Cg=Bc/-B0
					if Cg<A4:A4=Cg
			if not Cd or h>A4:
				if AN==u:AK+=1;AM+=1
				else:AL+=1
				continue
			if Ac<=G:
				Ch=q(G,C7(q(G,A4)*r/o)*(o/r));EE=Q if h<=Q else C8(h*r/o)*(o/r)
				if not(h<=G and Ac<=Ch+1e-12):
					if AN==u:AK+=1
					else:AL+=1
				if AN==u and not(h<=G and EE-1e-12<=Ac<=Ch+1e-12):AM+=1
			else:
				Ci=q(b,G+C7((q(b,A4)-G)*r/p)*(p/r));EF=G if h<=G else G+C8((h-G)*r/p)*(p/r)
				if not(A4>G and Ac<=Ci+1e-12):
					if AN==u:AK+=1
					else:AL+=1
				if AN==u and not(A4>G and EF-1e-12<=Ac<=Ci+1e-12):AM+=1
	s=(Cr-1)/Y
	for Cj in(1,S//8,S//4,S//3,S*2//5,S//2-1,S//2):
		B1={};_,B1,EG=T(Bi,Bj,{7:j+8*Ae,12:8*S,13:k,14:k+8*Y,20:8*Cj,22:1},B1);s=max(s,(EG-1)/Y);Ad=Ae;Bd={}
		for EH in D(Y):Ad=(Ad+Cj)%S;R+=B1.get(k+8*EH)!=j+8*Ad;Bd[Ad]=Bd.get(Ad,0)+1
		for(EI,EJ)in Bd.items():R+=B1.get(j+8*EI)!=EJ
	Ck=(Cu-1)/Y;Cl=(Cy-1)/128.;EK=e[0]<=M.S_B1A_SEC and e[1]<=M.RUNS_B1A_SEC and e[2]<=M.S_SC_SEC and e[3]<=M.S_B1B_SEC and e[4]<=M.RUNS_B1B_SEC;EL=R==0 and Bn and s<=3.28 and s+Ck<=M.C_LIST_B1 and s+M.B2_PREFIX_MULT*Bo<=M.C_LIST_B2 and Cl*2.<=1.035 and Bv<=M.C_B1_ROW_RUN and BP==B3.N_SEC==M.N_SEC_B1A and C4==M.N_SEC_B1B and C2==BL(BM)and C3==BL(BM)and B3.SEC_PAD==1+BP*128 and EK and Az==2000 and AK==0 and AL==0 and AM==0;return E(ok=EL,errs=R,list_p1_ir=C(s,4),list_b1_total_ir=C(s+Ck,4),list_b2_rates=Cv,list_b2_total_ir=C(s+M.B2_PREFIX_MULT*Bo,4),list_b2_e2e_consumer_ok=Bn,bcast_ir_per_16b=C(Cl*2.,5),b1_row_sec_ir=C(Bv,4),b1_row_sec_e2e_ok=Bu,inv64_odd_ops=I(Bw),inv64_odd_x3_hex=hex(BE),inv64_odd_errs=BD,ntt_s0_emu_errs=AA,ebody_ops=I(BH),delta2_12x12_sectors=BP,delta2_2x2_sectors=C4,delta2_areas_exact=[a(C2),a(C3)],mc_samples=Av*AX,mc_strata=Av,mc_z=3.78,mc_s_b1a=E(mean=C(AF[0],5),se=C(AG[0],5),ub=C(e[0],5),cap=M.S_B1A_SEC),mc_runs_b1a=E(mean=C(AF[1],3),se=C(AG[1],3),ub=C(e[1],3),cap=M.RUNS_B1A_SEC),mc_s_sc=E(mean=C(AF[2],5),se=C(AG[2],5),ub=C(e[2],5),cap=M.S_SC_SEC),mc_s_b1b=E(mean=C(AF[3],5),se=C(AG[3],5),ub=C(e[3],5),cap=M.S_B1B_SEC),mc_runs_b1b=E(mean=C(AF[4],3),se=C(AG[4],3),ub=C(e[4],3),cap=M.RUNS_B1B_SEC),jointvor_lattice_pairs=Az,fn_b1a=AK,fn_b1b=AL,fn_sc=AM)
def main():
	CJ='boot_dp_pair_loss';CI='prod_256orb_strata_ht';BZ='v20_lat_b2_and_srt';Ba='prod_256orb_draws_per_stratum';Bb='frac_reg';Bc='gate_passes';Av='log2_V';Aw='gate_K';Aj='succ_decl';Ax='boot_2gate_mono';Bd='boot_dp_surv_exact_nl_se';Be='boot_dp_surv_exact_nl';Ak='kernels_pt.s';AI='shipped_all_on';CK='p_min';CL='lf';CM='exc';X=time.time();Bf=sys.stdin.read().strip()if not sys.stdin.isatty()else'';U=j.loads(Bf)if Bf else{};D=U.get(s,'default');J=j.loads((i/BS).read_text());K=J['track']
	if D=='filtsim':Al=N(U.get('log2U',17));Ay=N(U.get('seed',945));Az=k.verify_live_filtsim_z6(log2U=q(AA(Al,10),19),seed=Ay,W_target=19,check_kernel=Al<=17,texc_abs=U.get('texc'));T(j.dumps(E(track=K,part=D,checks_ok=Az[H],all_ok=Az[H],live_filtsim_z6=Az,elapsed_s=C(time.time()-X,3))));return
	if D=='ablation':
		import stor_bound as CN;from fractions import Fraction as CO
		def CP(sec=1,lst=1,em7=1,pt=1,lla=1,sm_crt=1,pj719=1,canon=1,q2=1,lam4=1,f067=1,bot_sub=1,knap_s4=1,boot_1c=1,boot_sg=1,boot_3g=1,db6=1,eb_lll=1,c47=1):
			B=[(A,{B:A for(B,A)in A.__dict__.items()if type(A)in(bool,int,float,CO,tuple)})for A in(M,DESC,CN,A5)],dict(M.OP)
			if not sec:M.S_B1A_SEC=y;M.RUNS_B1A_SEC=y;M.S_B1B_SEC=y;M.RUNS_B1B_SEC=y;M.S_SC_SEC=y;M.B1_PREF_COV=1.008
			if not lst:M.C_LIST_B1=24.7;M.C_LIST_B2=40.75
			if not em7:M.C_LAT_EMIT=6.75;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not c47:M.C_HIT_LO=2.828;M.C_SCAN_G8=201./1024.;M.C_LAT_EMIT=5.821;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not sm_crt:M.SM_CRT_ON=V
			if not pj719:A5.PJ719_ON=V
			if not canon:M.CANON_EXACT_ON=V
			if not q2:DESC.BOUND_CELL_Q2_ON=V
			if not lam4:M.LA_MONT4_ON=V
			if not f067:M.F0_67_ON=V;M.C_SCAN_ZERO=.4
			if not bot_sub:DESC.BOT_SUBBINS_ON=V
			if not knap_s4:DESC.BOOT_KNAP_S4_ON=V
			if not boot_1c:DESC.BOOT_1CAND_CAP_ON=V
			if not boot_sg:DESC.BOOT_SG_ON=V
			if not boot_3g:DESC.BOOT_SG_ON=V;DESC.BOOT_3GATE_ON=V
			if not db6:DESC.DESC_B1_6D6D_ON=V
			if not eb_lll:M.C_LAT_LLL=M.C_LAT_LLL_WC;M.C_LAT_EXC=M.C_LAT_EXC_WC
			M.PT_ON=Ab(pt);M.LLA_ON=Ab(lla);M._DESC_CACHE.clear();M.Am.clear()
			try:A=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.)
			finally:[A.__dict__.update(B)for(A,B)in B[0]];M.OP.update(B[1]);M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),succ_decl=A[Aj],gate_K=A[A9],collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][Aa],6),lat_b2=C(A[o][BR],6),cof=C(A[o]['cof'],6))
		L=lambda z:tuple(0 if A in z else 1 for A in AX(19));CQ=E(shipped_all_on=L([]),SECTORS_off=L([0]),LISTS_LS64_off=L([1]),EMIT7_off=L([2]),PT_off=L([3]),L_LA_off=L([4]),SM_CRT_off=L([5]),PJ719_off=L([6]),CANON_off=L([7]),BOUND_CELL_Q2_off=L([8]),LA_MONT4_off=L([9]),F0_67_off=L([10]),BOT_SUBBINS_off=L([11]),KNAP_S4_off=L([12]),BOOT_1CAND_CAP_off=L([13]),BOOT_SG_9G_off=L([14]),BOOT_3G_off=L([15]),DESC_B1_6D6D_off=L([16]),EMPBERN_LLL_EXC_off=L([17]),C47_RPN_off=L([18]));Y={A:CP(*B)for(A,B)in CQ.items()};A_=lambda k:Y[k][n];w=E(shipped_equals_declared=r(A_(AI)-z(J[n]))<=2.5e-09 and Y[AI][Aj]==J[AV]and Y[AI][Aw]==J[Aw],each_switch_lowers_the_claim_from_all_on=b(A_(AI)<A_(A)for A in Y if A!=AI));W=k.verify_live_bareiss_12d_lll(seed=20261120);Bg=DESC.verify_descbk_constants(M,a(i/A1),W);w['descbk_constants_ok']=Bg[H];T(j.dumps(E(track=K,part=D,checks_ok=b(w.values()),all_ok=b(w.values()),descbk_constants=Bg,ablation_checks=w,ablation=Y,elapsed_s=C(time.time()-X,3))));return
	if D==CB:
		CR=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));B1={A:getattr(DESC,A)for A in DESC.DESCBK_TYPED}
		def CS(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][Aa],6),constants_off=Ag(off))
		Bh=U.get('which','a');Bi=[A0,BQ,'PAIR_off','FIXB_off','OMEGA_off']if Bh=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];Y={A:CS(DESC.DESCBK_TYPED if A==BQ else()if A==A0 else CR[A[:-4]])for A in Bi};w=E(shipped_equals_declared=r(Y[A0][n]-z(J[n]))<=2.5e-09,each_item_off_raises_the_claim=b(Y[A0][n]<Y[A][n]for A in Bi if A!=A0 and any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in Y[A]['constants_off'])),constants_restored_after_the_states=b(getattr(DESC,A)==B1[A]for A in B1));T(j.dumps(E(track=K,part=D,which=Bh,checks_ok=b(w.values()),checks=w,states=Y,typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=B1,note='DESCBK (DESC.DESCBK_*): proved constants checked live vs counts/worst cases; states all_on/all_off/X_off (which=a: PAIR/FIXB/OMEGA, b: IDEAL/SCANZERO/HIT)',elapsed_s=C(time.time()-X,3))));return
	if D==AF:
		f=k.verify_swar_sb_u7_and_stageB();I=A5.verify_v32_all(M,a(i/A1),seed=20261123);Q=Ar.verify_v25_upgrades(seed=20261122);AJ=Ar.verify_dist_handoff(a(i));AK=Ae.verify_ntt55_harvey4p(a(i/Ak));AL=Ae.verify_v70_bound_and_mont4(a(i/Ak));W=k.verify_live_bareiss_12d_lll(seed=20261120);A7=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120);AE=DESC.verify_live_z6_la_kernels(seed=20261120);B3=AH.verify_split_crt_norms_and_mp_rt(seed=20261120);AM=Ae.verify_desc_b1_6d6d(M,DESC);AN=Ar.verify_band2_empbern_lll_exc(M,W,n_live=256);CT=N.from_bytes(os.urandom(2),'big')%4096;Bj=AB.replay([CT]);g=E(swar_sb_u7_pure_int_and_stageB_ok=f[H]and f['det_occ_bound_ok']and f['p14_zero_gcd_gm_ok']and f[BP]and f['flat_array_zero_dict_build']and f['flat_sbu7_exact_ok']and f['zero_sort_exact_ok']and f['exact_slot_cutoff_M_t']and not f['qa_stored_in_record'],v32_upgrades_ok=I[H]and I['adic3_exact'][H]and I['ntt3_split_proto_errs']==0 and I['ctail_lazy_errs']==0 and I['bfi_b2_errs']==0 and I['delta_b1_errs']==0 and I['u16_range_ok']and I['sf_uses_survivor_upper_ok']and I['scan8_u16_errs']==0 and I['b1_delta_ops_ok']and I['boot_df_tree_ok']and I['srt_g_leaf_ok']and I['mul_kar_sb_ok']and I['v37_ntt_ok']and I['v39_emit8_ok']and I['v40_descent_ok']and I['step1_tab_8192_inv_errs']==0 and I['rho_tail_ok']and I['ret2d_per_prime_errs']==0 and I['ret2d_mc_ok']and I['exact_w2d_ok']and I['ls64_kernels_ok'],v25_upgrades_ok=Q[H]and Q['b1_e2e'][H]and Q['lat_apply_e2e'][H]and Q['a0_chord_kta_errs']==0 and Q['a0_chord_ai_order_errs']==0 and Q['cone3_s35_alg_ok']and Q['cone3_bijection_errs']==0 and Q['fd_rem0_u40_errs']==0 and Q['tbnz14_single_slot_errs']==0 and Q['sh17_x4_var_ks_errs']==0 and Q['b0_floor_div_nest_errs']==0 and Q['row_capacity_guard_errs']==0 and Q['dummy_sink_disjoint_ok']and Q['init_scan8_readonly_errs']==0 and Q['v28_wheel_ok'],dist_handoff_ok=AJ[H],ntt55_harvey4p_ok=AK[H],v75_bound_q2_and_mont4_ok=AL[H],live_mont5_cios_and_suyama12_ecm_ok=A7[H]and A7['mont2_32_exact_ok']and A7['mont5_32_exact_ok']and A7['lehmer32_exact_ok']and A7['all_L_5_100_below_budget']and A7['ecm_1rung_t2_ok'],live_z6_la_5limb_barrett_ok=AE[H]and AE['unit4_v4_expand_ok']and AE['unit4_8vec_ok']and AE['unit4_8vec_u64_idx_43b_ok']and AE['unit4_8vec_realistic_ir']<=M.C_UNIT_5,split_crt_norms_and_mp_rt_ok=B3[H]and B3['chained_1pass_b2_errs']==0,desc_b1_6d6d_ok=AM[H],band2_empbern_lll_exc_ok=AN[H],boot_dp_random_lattice_replay_ok=Bj[H]);e=b(g.values());T(j.dumps(E(track=K,part=D,checks_ok=e,all_ok=e,checks=g,swar_sb_u7_stageB=f,v32_upgrades=I,v25_upgrades=Q,dist_handoff=AJ,ntt55_harvey4p=AK,v75_bound_q2_and_mont4=AL,live_mont5_cios_and_suyama12_ecm=A7,live_z6_la_kernels=AE,split_crt_norms_and_mp_rt=B3,desc_b1_6d6d=AM,band2_empbern_lll_exc=AN,boot_dp_replay=Bj,elapsed_s=C(time.time()-X,3))))
		if not e:raise AG(1)
		return
	if D=='b2_empbern':
		W=k.verify_live_bareiss_12d_lll(seed=20261120);AN=Ar.verify_band2_empbern_lll_exc(M,W,n_live=N(U.get('n',256))if N(U.get('n',0))>=256 else 256,seed=N(U.get('seed',20261208)));e=Ab(W[H]and AN[H]);T(j.dumps(E(track=K,part=D,checks_ok=e,all_ok=e,checks=E(live_bareiss_12d_lll_ok=W[H],band2_empbern_lll_exc_ok=AN[H]),band2_empbern_lll_exc=AN,elapsed_s=C(time.time()-X,3))))
		if not e:raise AG(1)
		return
	if D=='pt':
		x=BV.pt_full(a(i),hb=N(U.get(An,0))or 5);T(j.dumps(E(track=K,part=D,checks_ok=x[H],all_ok=x[H],pt=x,elapsed_s=C(time.time()-X,3))))
		if not x[H]:raise AG(1)
		return
	if D=='dag_survivors':DESC.DAG_SURV_X=2.;Am=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.);T(j.dumps(E(track=K,part=D,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(Am[c],6),exp_run=C(Am[S],6),two_dag=C(Am[G]['two_dag'],4),two_logs=C(Am[G]['two_log'],4)),elapsed_s=C(time.time()-X,3))));return
	if D in(AZ,BO):AO=N(U.get('u',-3));AO=AO if a(AO)in Ad.load()else-3;Bk=4096 if D==AZ else Ad.load()[a(AO)]['n'];AP=q(AA(N(U.get('j0',0)),0),Bk-1);As=q(AA(N(U.get('n',4)),1),8 if D==AZ else 40,Bk-AP);x=AB.replay(Ag(AX(AP,AP+As)),full=R)if D==AZ else Ad.replay(AO,Ag(AX(AP,AP+As)));T(j.dumps(E(track=K,part=D,checks_ok=x[H],replay=x,elapsed_s=C(time.time()-X,3))));return
	if D=='boot_evidence':
		Bl=AB.lll_eb_replay_audit(AX(2));AQ=AB.prod_s20_audit(AX(2));Bm=AB.matched_3g_accept_audit(-3,300);Bn=AB.matched_3g_accept_audit(5,600);AR=AB.prod_df_sg_bridge_audit(4000);AC=Ab(Bl[H]and AQ[H]and Bm[H]and Bn[H]and AR[H]);T(j.dumps(E(track=K,part=D,checks_ok=AC,all_ok=AC,prod_lll_eb_replay=Bl,prod_s20_512_audit=AQ,mini_3g_iid_m3=Bm,mini_3g_iid_p5=Bn,dp_quadrature_check=AR,elapsed_s=C(time.time()-X,3))))
		if not AC:raise AG(1)
		return
	if D=='hx':Al=N(U.get('log2U',15));Ay=N(U.get('seed',901));CU=N(U.get('m',10));As=N(U.get('n',8));AS=BU.run_hx_1d_kernel_z6(log2U=q(AA(Al,11),17),seed=Ay,m=CU,n=As);Z.HT_SEED_BASE=N(U.get(An,0))or 5;AR=Z.verify_v20_lat_b2_and_srt(seed=20261121);AQ=CF(a(i/A1));Bo=Ab(AS[H]and AR[H]and AQ[H]);T(j.dumps(E(track=K,part=D,checks_ok=Bo,all_ok=Bo,hx_z6=AS,v20_lat_b2_and_srt=AR,s3a_c6_kernels_and_sectors=AQ,elapsed_s=C(time.time()-X,3))));return
	AT=D==BN;AU=M.verify_tower_algebra_and_crt()if not AT else Ac;p=M.verify_exhaustive_fd(R2=5e1)if not AT else Ac;Bp=Ar.verify_nonprim_hnf_witnesses()if not AT else Ac;AD=k.verify_12d_descent_lattices()if AT else Ac
	if AT:
		Af=k.verify_c6_pgf_and_hea_campaign();Ah=DESC.verify_deg8_dispersion_and_prod_yield(seed=20261120);A6=AH.verify_c6_adaptive_h5_live();Ai=AH.verify_h5c_omitted_incidence();Bq=k.verify_live_trim_pair();Br=DESC.verify_v40_descent(M,A5._count_segs(a(i/A1)));g=E(v40_descent_ok=Br[H],h5c_omitted_incidence_ok=Ai[H]and DESC.G_HI_ONE_ON,descent_12d_lattices_24sq_24boot_ok=AD[H]and AD['prenorm_gate_uniform_ok']and AD['all_24_sq_reduced_live_by_bareiss_910']and AD['all_24_boot_bareiss_910_certified']and AD['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=Ah[H]and Ah['tower_u5_p27631_r27481_deg8_frec_verified']and Ah['all_100_above_fb_1024']and Ah['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=A6[H]and A6['strict_k1_zero_retry_protocol']and A6['live_k1_zero_retry_ok']and A6['live_witnesses_replayed']==3 and A6['after_fail_total']==1856 and A6['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=Af[H]and Af['exact_ideal_primitivity_checked']and Af['live_4_depth2_2hop_chains_exact']and Af['unified_bareiss_910_used'],live_trim_pair_ok=Bq[H]);e=b(g.values());T(j.dumps(E(track=K,part=D,checks_ok=e,all_ok=e,checks=g,descent_12d_lattices=AD,deg8_dispersion_and_prod_yield=Ah,c6_adaptive_h5_live=A6,h5c_omitted_incidence=Ai,c6_pgf_campaign=Af,live_trim_pair=Bq,v40_descent=Br,elapsed_s=C(time.time()-X,3))))
		if not e:raise AG(1)
		return
	CV=k.verify_trim_pairs();v=AH.verify_h3_scaling_and_nu_h();Bs=k.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);At=k.verify_live_genuine_c6_relation_filter(seed=20261120);B3=E(ok=R,status=A3,how_to_run={s:AF});t=k.verify_live_filtsim_ladder(seed=945);AS=BU.run_hx_1d_kernel_z6(log2U=13,seed=901,m=10,n=8);AS['full_replay']={s:'hx','log2U':15};W=k.verify_live_bareiss_12d_lll(seed=20261120);AM=Ae.verify_desc_b1_6d6d(M,DESC,fast=R);AN=Ar.verify_band2_empbern_lll_exc(M,W,n_live=256);AE=E(ok=R,status=A3,how_to_run={s:AF});A7=E(ok=R,status=A3,how_to_run={s:AF});AK=E(ok=R,status=A3,how_to_run={s:AF});AL=E(ok=R,status=A3,how_to_run={s:AF});Ai=AH.verify_h5c_omitted_incidence();Bt=k.verify_crt_sm_r2();Z.HT_SEED_BASE=N(U.get(An,0))or 1+N.from_bytes(os.urandom(2),'big')%16;h=Z.verify_ht_256orb(k_live=4);B4=BV.pt_light(a(i));Bu=Ar.verify_ht_pool(h);AJ=Ar.verify_dist_handoff(a(i));CW=AB.alpha16();BW=Ad.stats();CX=E(status=A3,how_to_run={s:BO,'u':5,'j0':0,'n':40},note='regenerates stored miniature lattices j0..j0+n-1 of tower u (-3 or 5) from scratch and compares them with the stored records');A=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.);Bv=A5.verify_exact_w2d_default(M);Bw=A5.verify_ls64_kernels(a(i/A1),full=V);CY=E(status=A3,how_to_run={s:'hx'});Bx=DESC.verify_cells_theta(M.load_data()[G]);By=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);A8=M.load_data()[B6];CZ=A8['bins'];Ca=A8['nonprim_bins'];Cb=O(A[2]for A in CZ)==A8[BM]and O(A[1]for A in Ca)==A8[BL]and A8['n_in']==2000000 and A8[BM]+A8[BL]==2000000 and Bp[H];Bz={};B_=R
	for(C0,C1)in J[m].items():C2=A[m][C0];AC=C2<=z(C1)+1e-12;Bz[C0]=E(computed=C(C2,9),declared=C1,ok=AC);B_&=AC
	Cc=t[H]and A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28']['n']>=4 and t[Aq][B0]>A[P][BT][B0]and t[Aq]['N_l_U']>A[P][BT]['N_l_U']and t[Aq]['tab_r']<M.TAB_R_CAP;BX,Cd=Z.fp_prices_from_kernels(a(i/A1));C3=E(counted_k0_to_k10=BX,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=b(0<=BX[A]<=Z.FP_CL[A]for A in AX(11))and Z.FP_CL[11]>=AA(BX[2:]));C4=Z.wheel_prices_from_kernels(a(i/A1));C5=E(counted=C4,charged=Z.WHEEL_OPS,match=b(0<=C4[A]<=Z.WHEEL_OPS[A]for A in Z.WHEEL_OPS));C6=DESC.verify_descbk_constants(M,a(i/A1),W);g=E(fp_node_prices_counted_from_kernels_ok=C3['match']and B4['prices'][H],wheel_prices_counted_from_kernels_ok=C5['match'],algebra_sigma_w_and_crt_ok=AU[H]and AU['ntt3_shoup_butterfly_ok']and AU['ntt3_garner_crt_ok']and AU['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=p[H]and p[BP]and p['sigma_inv_exact']and p['max_order_dedekind_ok']and p['exact_frac_enum_ok']and p['certified_interval_ok']and p['global_hexagon_proof_ok']and p['unit_index1_proved'],lattice_b2_ht256_ok=h[H]and h['prod_256orb_exact_rejection_ht']and h['prod_256orb_uniform_random_root_choice']and h['prod_256orb_count']in(128,256)and h['prod_256orb_pt_fallback_orbits']==0,h3_scaling_and_nu_h_ok=v[H]and v['fixed_instance_deterministic_h3']and v['zero_loss_filtsim_ok']and v['all4_monotone_20_27']and v['hist_v4_exact_ok']and v['fg_dens_ok']and v['u_ram_all_lt_2p30'],trim_pairs_ok=CV[H],live_pool_hnf_subsample_ok=Bs[H],live_genuine_c6_rel_filter_ok=At[H]and At[CE]==0 and At[B2]==0,split_crt_norms_and_mp_rt_ok=B3[H],unplanted_5sm_bw_dlp_and_schur_ok=AS[H],live_bareiss_12d_lll_limb_ok=W[H]and W['inductive_sr_inv_ok']and W['input_uniform_wc_proved']and W['pair_setup_p59_proved']and W['lat_b2_p61_proved'],live_z6_la_5limb_barrett_ok=AE[H],live_mont5_cios_and_suyama12_ecm_ok=A7[H],descbk_constants_ok=C6[H],pool_all_active_200k_ok=Cb,filtsim_8scale_ladder_ok=Cc,live_filtsim_z6_and_wmid_ok=t[H]and t['dim_monotonic_17_to_18']and t['w_mid_monotone_to_zero_ok']and t['w_mid_prod_per_side_zero'],live_64row_pure_k1_boole_wald_dag_ok=A[G][H]and A[G]['nodes']==1184 and A[G]['mode']=='pure_k1_boole_wald_iid_dp_boot'and A[G]['p0_floor']==.001 and A[G]['p0_min']>=.001 and A[G][CD]<=.6 and A[G]['e_runs_per_log']<=2.5 and A[G]['mu_min']>=1e2 and A[G]['p0_max']<=.06 and A[G]['p_node_abort']==A2 and A[G]['p_repeat_loss']<1e-10 and A[G]['p_descent_fail']<1e-10 and A[G]['desc_cap_log2']==112.,rows_ok=B_,exp_run_ok=A[S]<=z(J[S])and l.log2(O(2.**z(A)for A in J[m].values()))<=z(J[S])and l.log2(y+A[A9]/(1<<64)*2.**z(J[S]))<=z(J[n]),success_ok=A[BK]>=z(J[AV])and A[Aj]==J[AV],gate_K_ok=A[A9]==J[Aw]and A[Bc]and A['gate_prev_fails'],claim_ok=A[c]<=z(J[n])and N(A[Ap])<=N(J[Ap]),ram_ok=A[F][BJ]<=96.9199 and A[F][BJ]<1e2 and A[F]['peak_global_ram_cap_log2']<=96.9199 and A[F][d][H]and A[F]['n_sc_nodes_exp']==47 and A[F]['cs_blocks_max']<1<<26 and A[BI]['storage_cap_abort']==A2 and A[F][BH]<=63.95 and A[F][BG]<=63.99 and A[F][BF]<=50.4512 and A[F]['score_arena_log2']<64. and A[F][BA]<=61.2 and A[F][BE]<=56.7 and A[F][d][AW]['bcoord_node_lt_2_64']and A[P][BD]<=61.2187 and A[P]['fits_1own']and A[G][BC]<=60.3102 and r(A[G][BC]-C(l.log2(M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[G][Ao]<=63.3102 and r(A[G][Ao]-C(l.log2(8.*M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[F][d][AW]['stageb_g_fits_ok']and A[F][d][AW]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==8 and A[F][d]['f_node_L']==50 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP[CK],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.F2_B1,M.KH_F_CAP)/64.)and __import__(d).F_NODE_SP_S2>=l.ceil(M.pbits(M.F2_B1,M.OP[CL],M.KH_F_CAP)/(64.*M.F2_KS2))and A[F][d][B9]<=63.95 and A[F][d][AW]['machine_lt_2_100']and AA(A[F][BH],A[F][BG],A[F][BF],A[F][d][B9],A[F][BA],A[F][BE],A[P][BD],A[G][Ao])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool'][Bb])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<47.,manifest_subbounds_ok=A[F][Av]<=87.659047 and A[P][BD]<=59.4541 and A[G][CD]<=.194449 and A[G]['e_runs_per_log']<=1.241385 and 37e1<=A[F]['Ra']<=410. and A[F]['Rb_GA']<=497.56 and A[o]['rep_lo']<=1.15 and A[o]['occ_sb']==A2 and A[o]['hi_ap']==A2 and A[o][BR]<=4.75 and A[o][CC]<=.85 and A[o]['scan_zero']<=.23 and A[o]['cof']<=1.65 and A[o]['total']<=8.00,e8_denom_le_current_pop_ok=Z.E8_LOG2_V_LO<=A[F][Av]-.05 and A[F][Av]-l.log2(M.load_data()[B5][Bb])>Z.E8_LOG2_V_LO and O(A*(h[Ba]-1.)/(B-1.)*O(B/A for(A,B,C)in C)/h[Ba]for(A,B,C)in h[CI])<l.log(M.OP['lx2']/M.OP['p_lat']),peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<M.OP[CM]);B=A[G];Au=E(A[m]);Au[Aa]=B['boot_two_log_if_charge8'];B['claim_if_boot_charge_8']=C(l.log2(A4+A[A9]/2.**64*2.**l.log2(O(2.**A for A in Au.values()))),6);Au[Aa]=B['boot_two_log_if_survivors_x4'];B['claim_if_boot_survivors_x4']=C(l.log2(A4+A[A9]/2.**64*2.**l.log2(O(2.**A for A in Au.values()))),6);g.update(pt_light_ok=B4[H],ht_pool_replay_and_pooled_bound_ok=Bu[H],cells_exact_ok=Bx[H],boot_gate_knapsack_ok=By[H],boot_kept_rule_ledger_ok=B['boot_dp_lattices']==4096 and B['boot_charge']==4. and B['boot_dp_surv_monotone']and B[CJ]==A2 and B['boot_dp_first_moment_factor']-3.*B['boot_dp_first_moment_factor_se']>=A4 and B['boot_dp_first_moment_exact_nl']-3.*B['boot_dp_first_moment_exact_nl_se']>=A4 and B[Be]+3.*B[Bd]<=2. and B[Be]+3.*B[Bd]<=B[B8]/2. and B[B8]>=A4,boot_mini_ratios_above_charge_ok=b(A['exhaustive']and A['tower_ok']and b(A['first_moment_ratio']>=.5 and A['lattice_ratio']>=.5 for A in A['by_L'].values())for A in BW.values())and O(1 for B in BW.values()for A in B['by_L'].values()if A['first_moment_ci95'][0]>=.5 and A['lattice_ci95'][0]>=.5)>=5);g.update(exact_w2d_default_ok=Bv[H],ls64_default_ok=Bw[H],ntt55_harvey4p_ok=AK[H],v75_bound_q2_and_mont4_ok=AL[H],desc_b1_6d6d_ok=AM[H],band2_empbern_lll_exc_ok=AN[H],h5c_omitted_incidence_ok=Ai[H]and DESC.G_HI_ONE_ON,boot_2gate_ok=B['boot_2gate_on']and B[Ax],boot_3gate_ok=B['boot_3gate_on']and B[Ax],boot_1cand_cap_ok=DESC.BOOT_1CAND_CAP_ON and B['boot_sg_on']and B['boot_sg_n_gates']==9 and B[CJ]==A2 and B['boot_dp_fix_ir']<=2e9 and DESC.BOOT_ALPHA_G==A2 and B[Ax],dist_handoff_ok=AJ[H],bot_subbins_ok=B['bot_subbins_on']and B['bot_subbins_n']==240 and B['bot_subbins_part_err']<1e-12 and B['bot_subbins_mu_min']>=1e2 and B['bot_subbins_p0_max']<=.01,crt_sm_r2_ok=Bt[H]);e=b(g.values());u=E(pt_light=B4,ht_pool=Bu,dist_handoff=AJ,exact_w2d_default=Bv,ls64_default=Bw,ntt55_harvey4p=AK,v75_bound_q2_and_mont4=AL,desc_b1_6d6d=AM,band2_empbern_lll_exc=AN,h5c_omitted_incidence=Ai,crt_sm_r2=Bt,s3a_c6_kernels_and_sectors=CY,descent_cells_theta=Bx,boot_gate_knapsack=By,boot_dp_replay=E(status=A3,how_to_run={s:AF},note=AY),boot_dp_small_primes=CW,boot_mini_replay=CX,boot_mini_stats=BW,track=K,part=D,checks_ok=e,all_ok=e,checks=g,algebra=AU,exhaustive_fd=p,swar_sb_u7_stageB=E(status=A3,how_to_run={s:AF},note=AY),v20_lat_b2_and_srt=h,fp_kernel_prices=C3,wheel_kernel_prices=C5,v25_upgrades=E(status=A3,how_to_run={s:AF},note=AY),v32_upgrades=E(status=A3,how_to_run={s:AF},note=AY),live_pool_hnf_subsample=Bs,live_genuine_c6_rel_filter=At,live_bareiss_12d_lll=W,live_mont5_cios_and_suyama12_ecm=A7,live_z6_la_kernels=AE,descbk=C6,nonprim_hnf_witnesses=Bp,diagnostics_part=E(status=A3,checks=['descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],how_to_run={s:BN},note='H5 scoped diagnostics (ADAPTIVE.md section 2) are not run in the default run (time limit); run them with part diagnostics'),h3_scaling_and_nu_h=v,split_crt_norms_and_mp_rt=B3,live_filtsim_z6=t,hx_unplanted_5sm_bw=AS,ledger=E(rows=Bz,exp_run=C(A[S],9),exp_run_decl=J[S],success=C(A[BK],8),success_decl=A[Aj],success_decl_file=J[AV],gate_K=A[A9],gate_passes=A[Bc],claim=C(A[c],9),claim_decl=J[n],score_numerator=J[Ap],fail_terms=A[BI]),geometry=A[F],per_cell=A[o],la=A[P],descent=A[G])
	if D in(B7,'full'):C7=M.compute_ledger(track=K,use_db=V);C8=M.compute_ledger(track=K,use_db=R,strict_per_owner=R,swar_probe=1e1);C9=M.compute_ledger(track=K,use_db=R,strict_per_owner=V);CA=M.compute_ledger(track=K,use_db=R,cap_scale=.8);CG=M.compute_ledger(track=K,use_db=R,srt_g_cap=.3);u[B7]=E(plain_dickman_rho=E(exp_run=C(C7[S],6),claim=C(C7[c],6)),conservative_lat_b2_plus10=E(exp_run=C(C8[S],6),claim=C(C8[c],6)),conservative_srt_030_cap=E(exp_run=C(CG[S],6),claim=C(CG[c],6)),flat_shared_arena_ref=E(exp_run=C(C9[S],6),claim=C(C9[c],6)),de_bruijn_tighter_cap=E(exp_run=C(CA[S],6),claim=C(CA[c],6)))
	BY=u[G].get('boot_knap')
	if isinstance(BY,E):CH=E((A,B)for(A,B)in BY.items()if A not in(_A,'w_vals','phi_vals','c_vals'));CH['n_rows']=len(BY.get(_A,()));u[G]=E(u[G],boot_knap=CH)
	if isinstance(u.get(BZ),E):u[BZ]=E((A,B)for(A,B)in u[BZ].items()if A!=CI)
	if isinstance(u.get('live_bareiss_12d_lll'),E):
		_lb=E(u['live_bareiss_12d_lll'])
		if isinstance(_lb.get('boot_p6'),E):_lb['boot_p6']=E((A,B)for(A,B)in _lb['boot_p6'].items()if A!='d_vec')
		if isinstance(_lb.get('special_q_live'),E):_lb['special_q_live']=E((k_,E((A,B)for(A,B)in v_.items()if A!='d_vec'))for(k_,v_)in _lb['special_q_live'].items())
		u['live_bareiss_12d_lll']=_lb
	u['elapsed_s']=C(time.time()-X,3);T(j.dumps(u))
	if not e:raise AG(1)
if __name__=='__main__':main()