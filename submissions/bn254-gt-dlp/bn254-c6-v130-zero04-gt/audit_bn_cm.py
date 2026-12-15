_K='descbk';_J='N_sw_U';_I='sensitivity';_H='part';_G='not_run';_F='all_off';_E=False;_D='u18';_C=None;_B='all_on';_A='rows';Au=RuntimeError;Ag=list;Af=round;A6=enumerate;t=float;q=min;W=int;O=sum;I=len;D=range;B5='pool_quad';B6=B5;A2=.0;y=1.;V=_E;Ce=B6;Q=A2;J=_C;U=y;AI=V;AJ=True;B7=_I;B8='boot_dp_surv_margin';B9='f_node_log2';BB='boot_x_ea';BC='boot_root_retained_bytes_log2';BD='mem_1own_log2';BE='b2_build_1p_ram_log2';BA='b2_1p_ram_log2';BF='score_1node_ram_log2';BG='emit_1own_ram_log2';BH='list_1node_ram_log2';BI='fail_terms';BJ='ram_log2';AV='success';BK='succ_exact';B2='merge_backsub_errors';A7='k5_exp';B0=_J;BL='n_nonprim_in';BM='n_prim_in';BN='diagnostics';BO='boot_mini';An='ht_run';BP='zero_float_geom';BQ=_F;CB=_K;CC='lat_lll';BR='lat_b2';CD='phi_dag_one';BS='declared.json';B='files';AW='checks';Ao='boot_root_bytes_log2';Ap='score_numerator';CE='post_merge_cols_lost';BT='filtsim_cur20';A8='plan59';AX=D;AY="replay check outside default";A9='K_gate';AZ='boot_dp';A1='kernels_v32.s';Aa='two_logs';Ab=bool;Aq=_D;AF='kernels';AG=SystemExit;A3=_G;A0=_B;z=t;AA=max;s=_H;r=abs;A4=y;n='claim';m=_A;Ac=_C;d='stor_bound';c='claim_exact';b=all;a=str;o='per_cell';T=print;S='exp_run';R=True;P='la';N=W;G='descent';F='geometry';E=dict;H='ok';C=Af;import json as j,math as l,sys,time;from pathlib import Path;A=Path(__file__).resolve().parent;i=A/B if(A/B/BS).is_file()else A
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
E8_LOG2_V_HANDOFF=94.8731767013342;FILTSIM_U18_N_SW_MIN=2e-05;FILTSIM_U18_N_L_MIN=2e-05;FILTSIM_U18_TAB_R_MAX=.8
def main():
	DE='exact_w2d';DD='boot_evidence';DC='lattice_ci95';DB='first_moment_ci95';DA='v40_descent_ok';D9='desc_b2';D8='se_bits';D7='margin';D6='log2_U';D5='zero04_075lam';D4='de_bruijn_tighter_cap';D3='flat_shared_arena_ref';D2='conservative_srt_030_cap';D1='conservative_lat_b2_plus10';D0='KNAP_S4_off';C_='PJ719_off';CL='ng_rel';CK='nf_rel';CJ='ablation';CI='ledger';CH='shipped_all_on';Bn='hx';Bm='full';Bl='two_log';Bk='plain_dickman_rho';Bj='e8';Bi='ht';BW='j0';BQ='peel';AS='pop';AR='t5';AQ='pt';x='core';t='filtsim';h='which';Bo='e_runs_per_log';Bp='special_q_live';Bq='boot_p6';Br='live_bareiss_12d_lll';Bs='seed';Bt='log2U';AK='n';CM='boot_dp_pair_loss';CN='prod_256orb_strata_ht';Bu='v20_lat_b2_and_srt';CO='prod_256orb_draws_per_stratum';Bv='frac_reg';CP='gate_passes';CQ='log2_V';Bw='gate_K';BX='succ_decl';Bx='boot_2gate_mono';CR='boot_dp_surv_exact_nl_se';CS='boot_dp_surv_exact_nl';CT='kernels_pt.s';By=CH;DF='p_min';Bz='lf';B_='exc';f=time.time();CU=sys.stdin.read().strip()if not sys.stdin.isatty()else'';U=j.loads(CU)if CU else{};I=U.get(s,'default');X=j.loads((i/BS).read_text());Q=X['track']
	if I==t:
		BY=N(U.get(Bt,17));C0=N(U.get(Bs,945));D=U.get(h,'z')
		if D=='z':CV=k.verify_live_filtsim_z6(log2U=q(AA(BY,10),19),seed=C0,W_target=19,check_kernel=BY<=17,texc_abs=U.get('texc'));B=CV[H];T(j.dumps(E(track=Q,part=I,which=D,checks_ok=B,all_ok=B,checks=E(live_filtsim_z6_ok=B),live_filtsim_z6=CV,elapsed_s=C(time.time()-f,3))));return
		if D=='l':A0=k.verify_live_filtsim_ladder(seed=945);L=E(live_filtsim_z6_and_wmid_ok=A0[H]and A0['dim_monotonic_17_to_18']and A0['w_mid_monotone_to_zero_ok']and A0['w_mid_prod_per_side_zero'],filtsim_u18_handoff_ok=A0[_D][_J]>=FILTSIM_U18_N_SW_MIN and A0[_D]['N_l_U']>=FILTSIM_U18_N_L_MIN and A0[_D]['tab_r']<=FILTSIM_U18_TAB_R_MAX);J=E(filtsim_ladder=A0)
		elif D==CI:A=M.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);DG=A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28'][AK]>=4 and FILTSIM_U18_N_SW_MIN>A[P][BT][B0]and FILTSIM_U18_N_L_MIN>A[P][BT]['N_l_U']and FILTSIM_U18_TAB_R_MAX<M.TAB_R_CAP;L=E(filtsim_8scale_ladder_ok=DG);J=E(ledger_handoff=E(N_sw_U_min=FILTSIM_U18_N_SW_MIN,N_l_U_min=FILTSIM_U18_N_L_MIN,tab_r_max=FILTSIM_U18_TAB_R_MAX))
		elif D=='h3':A6=AH.verify_h3_scaling_and_nu_h();L=E(h3_scaling_and_nu_h_ok=A6[H]and A6['fixed_instance_deterministic_h3']and A6['zero_loss_filtsim_ok']and A6['all4_monotone_20_27']and A6['hist_v4_exact_ok']and A6['fg_dens_ok']and A6['u_ram_all_lt_2p30']);J=E(h3_scaling_and_nu_h=A6)
		elif D=='rel':AT=k.verify_live_genuine_c6_relation_filter(seed=20261120);L=E(live_genuine_c6_rel_filter_ok=AT[H]and AT[CE]==0 and AT[B2]==0);J=E(live_genuine_c6_rel_filter=AT)
		elif D=='hnf':BZ=k.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);L=E(live_pool_hnf_subsample_ok=BZ[H]);J=E(live_pool_hnf_subsample=BZ)
		elif D==Bi:Z.HT_SEED_BASE=N(U.get(An,0))or 5;u=Z.verify_ht_256orb(k_live=4);Ba=Ar.verify_ht_pool(u);e=E8_LOG2_V_HANDOFF;DH=Z.E8_LOG2_V_LO<=e-.05 and e-l.log2(M.load_data()[B5][Bv])>Z.E8_LOG2_V_LO and O(A*(u[CO]-1.)/(B-1.)*O(B/A for(A,B,C)in C)/u[CO]for(A,B,C)in u[CN])<l.log(M.OP['lx2']/M.OP['p_lat']);L=E(lattice_b2_ht256_ok=u[H]and u['prod_256orb_exact_rejection_ht']and u['prod_256orb_uniform_random_root_choice']and u['prod_256orb_count']in(128,256)and u['prod_256orb_pt_fallback_orbits']==0,ht_pool_replay_and_pooled_bound_ok=Ba[H],e8_denom_le_current_pop_ok=DH);J=E(ht_256orb=u,ht_pool=Ba,log2_V_handoff=e)
		elif D==Bj:A=M.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);e=A[F][CQ];DI=abs(e-E8_LOG2_V_HANDOFF)<=1e-09;DJ=Z.E8_LOG2_V_LO<=e-.05 and e-l.log2(M.load_data()[B5][Bv])>Z.E8_LOG2_V_LO;L=E(e8_log2_v_handoff_ok=DI,e8_static_bounds_ok=DJ);J=E(log2_V=e,e8_handoff=E8_LOG2_V_HANDOFF)
		else:raise AG(2)
		B=b(L.values());T(j.dumps(E(track=Q,part=I,which=D,checks_ok=B,all_ok=B,checks=L,elapsed_s=C(time.time()-f,3),**J)))
		if not B:raise AG(1)
		return
	if I==CJ:
		import stor_bound as DK;from fractions import Fraction as DL
		def DM(sec=1,lst=1,em7=1,pt=1,lla=1,sm_crt=1,pj719=1,canon=1,q2=1,lam4=1,f067=1,bot_sub=1,knap_s4=1,boot_1c=1,boot_3g=1,db6=1,c47=1):
			B=[(A,{B:A for(B,A)in A.__dict__.items()if type(A)in(bool,int,float,DL,tuple)})for A in(M,DESC,DK,A5)],dict(M.OP)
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
			if not boot_3g:DESC.BOOT_3GATE_ON=V
			if not db6:DESC.DESC_B1_6D6D_ON=V
			M.PT_ON=Ab(pt);M.LLA_ON=Ab(lla);M._DESC_CACHE.clear();M.Am.clear()
			try:A=M.compute_ledger(track=Q,use_db=R,c_tail_z6=364.)
			finally:[A.__dict__.update(B)for(A,B)in B[0]];M.OP.update(B[1]);M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),succ_decl=A[BX],gate_K=A[A9],collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][Aa],6),lat_b2=C(A[o][BR],6),cof=C(A[o]['cof'],6))
		g=lambda z:tuple(0 if A in z else 1 for A in AX(17));CW=E(shipped_all_on=g([]),SECTORS_off=g([0]),LISTS_LS64_off=g([1]),EMIT7_off=g([2]),PT_off=g([3]),L_LA_off=g([4]),SM_CRT_off=g([5]),PJ719_off=g([6]),CANON_off=g([7]),BOUND_CELL_Q2_off=g([8]),LA_MONT4_off=g([9]),F0_67_off=g([10]),BOT_SUBBINS_off=g([11]),KNAP_S4_off=g([12]),BOOT_1CAND_CAP_off=g([13]),BOOT_3G_off=g([14]),DESC_B1_6D6D_off=g([15]),C47_RPN_off=g([16]));D=U.get(h,By)
		if D not in CW:raise AG(2)
		v=DM(*CW[D]);A8=E(state_computed=R,shipped_equals_declared=r(v[n]-z(X[n]))<=2.5e-09 and v[BX]==X[AV]and v[Bw]==X[Bw]if D==By else R,switch_lowers_the_claim_from_all_on=R if D in(By,C_)else v[n]>=z(X[n])-2.5e-09 if D==D0 else z(X[n])<v[n]);T(j.dumps(E(track=Q,part=I,which=D,checks_ok=b(A8.values()),all_ok=b(A8.values()),checks=A8,state=v,ablation=E({D:v}),descbk_constants=E(status=A3,how_to_run={s:AF}),elapsed_s=C(time.time()-f,3))))
		if not b(A8.values()):raise AG(1)
		return
	if I==B7:
		D=U.get(h,Bk)
		if D==Bk:A=M.compute_ledger(track=Q,use_db=V)
		elif D==D1:A=M.compute_ledger(track=Q,use_db=R,strict_per_owner=R,swar_probe=1e1)
		elif D==D2:A=M.compute_ledger(track=Q,use_db=R,srt_g_cap=.3)
		elif D==D3:A=M.compute_ledger(track=Q,use_db=R,strict_per_owner=V)
		elif D==D4:A=M.compute_ledger(track=Q,use_db=R,cap_scale=.8)
		elif D==D5:import zero04_verify as Az;A=M.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);Bb=A[F]['log2_rels_1_lo'];B3=Az.verify_stage35_complete_table(M,DESC,log2_rels_1=Bb,log2_rels_2=A[F]['log2_rels_2_lo'],peel_h=A[P][BQ]['h'],nf_rel=A[F][CK],ng_rel=A[F][CL]);AC=DESC.evaluate_descent(M.load_data()[G],M.rho,M.B9,M.AA,M.pbits,log2_rels=Bb,peel_h=A[P][BQ]['h'],nf_main=A[F][CK],ng_main=A[F][CL],lf_main=M.OP[Bz],lg_main=M.OP['lg'],lam_scale=.75);AM=E(A[m]);AM[Aa]=AC[Bl];CX=l.log2(O(2.**A for A in AM.values()));DN=l.log2(A4+A[A9]/2.**64*2.**CX);C2=AC[CD]<=.45 and r(AC[CD]-A[G][CD])<=1e-12 and B3['liveness_union_ub_blk_c6_w1_075x']<=1e-6 and B3['liveness_union_ub_blk_c8_w1']<=1e-6 and B3['liveness_union_ub_blk_c6_w2']<=1e-6;T(j.dumps(E(track=Q,part=I,which=D,checks_ok=C2,all_ok=C2,checks=E(zero04_075lam_converges_ok=C2),sensitivity=E(zero04_075lam=E(exp_run=C(CX,6),claim=C(DN,6),two_logs=C(AC[Bl],6),phi_dag_one=C(AC[CD],5),e_runs_per_log=C(AC[Bo],4),descent_invariant_under_075lam=r(AC[CD]-A[G][CD])<=1e-12,stage35_liveness_075x_blk_c6_w1_ub=B3['liveness_union_ub_blk_c6_w1_075x'],stage35_liveness_blk_c8_w1_ub=B3['liveness_union_ub_blk_c8_w1'],stage35_liveness_blk_c6_w2_ub=B3['liveness_union_ub_blk_c6_w2'])),elapsed_s=C(time.time()-f,3))));return
		else:raise AG(2)
		T(j.dumps(E(track=Q,part=I,which=D,checks_ok=R,all_ok=R,checks=E(),sensitivity=E({D:E(exp_run=C(A[S],6),claim=C(A[c],6))}),elapsed_s=C(time.time()-f,3))));return
	if I==CB:
		CY=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));C3={A:getattr(DESC,A)for A in DESC.DESCBK_TYPED}
		def DO(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=Q,use_db=R,c_tail_z6=364.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][Aa],6),constants_off=Ag(off))
		AD=U.get(h,_B)
		if AD==_B:C4=()
		elif AD==_F:C4=tuple(DESC.DESCBK_TYPED)
		elif AD.endswith('_off')and AD[:-4]in CY:C4=CY[AD[:-4]]
		else:raise AG(2)
		v=DO(C4);DP=any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in v['constants_off']);A8=E(shipped_equals_declared=r(v[n]-z(X[n]))<=2.5e-09 if AD==_B else R,off_state_raises_the_claim=R if AD==_B or not DP else z(X[n])<v[n],constants_restored_after_the_states=b(getattr(DESC,A)==C3[A]for A in C3));T(j.dumps(E(track=Q,part=I,which=AD,checks_ok=b(A8.values()),all_ok=b(A8.values()),checks=A8,states={AD:v},typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=C3,note='1 DESCBK state/run',elapsed_s=C(time.time()-f,3))))
		if not b(A8.values()):raise AG(1)
		return
	if I=='d1':
		AU=Ae.verify_desc_b1_6d6d(M,DESC);B=AU[H];T(j.dumps(E(track=Q,part=I,checks_ok=B,all_ok=B,checks=E(desc_b1_6d6d_ok=B),desc_b1_6d6d=AU,elapsed_s=C(time.time()-f,3))))
		if not B:raise AG(1)
		return
	if I==D9:
		import exact_levels as DQ;D=U.get(h,x)
		if D not in(x,'peak','hi','dense'):raise AG(2)
		CZ=DQ.verify_descent_b2_fp_dfs(M,DESC,seed=N(U.get(Bs,20261210)),which=D);B=CZ[H];T(j.dumps(E(track=Q,part=I,which=D,checks_ok=B,all_ok=B,checks=E(descent_b2_fp_dfs_ok=B),descent_b2_fp_dfs=CZ,elapsed_s=C(time.time()-f,3))))
		if not B:raise AG(1)
		return
	if I==AF:
		import exact_levels as DR;Ca=DR.verify_desc_fp_kernels(seed=20261210);e=k.verify_swar_sb_u7_and_stageB();Y=A5.verify_v32_all(M,a(i/A1),seed=20261123);p=Ar.verify_v25_upgrades(seed=20261122);Aj=Ar.verify_dist_handoff(a(i));Ak=Ae.verify_ntt55_harvey4p(a(i/CT));Al=Ae.verify_v70_bound_and_mont4(a(i/CT));AE=k.verify_live_bareiss_12d_lll(seed=20261120);A7=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120);AI=DESC.verify_live_z6_la_kernels(seed=20261120);Af=AH.verify_split_crt_norms_and_mp_rt(seed=20261120);AU=E(status=A3,how_to_run={s:'d1'});Bc=k.verify_crt_sm_r2();Bd=DESC.verify_descbk_constants(M,a(i/A1),AE);DS=N.from_bytes(os.urandom(2),'big')%4096;Cb=AB.replay([DS]);L=E(desc_fp_kernels_ok=Ca[H]and Ca['d_exact_nonzero_mask_ok']and Ca['d_exact_audit'][H],live_bareiss_12d_lll_limb_ok=AE[H]and AE['inductive_sr_inv_ok']and AE['input_uniform_wc_proved']and AE['pair_setup_p59_proved']and AE['lat_b2_p61_proved'],crt_sm_r2_ok=Bc[H],descbk_constants_ok=Bd[H],swar_sb_u7_pure_int_and_stageB_ok=e[H]and e['det_occ_bound_ok']and e['p14_zero_gcd_gm_ok']and e[BP]and e['flat_array_zero_dict_build']and e['flat_sbu7_exact_ok']and e['zero_sort_exact_ok']and e['exact_slot_cutoff_M_t']and not e['qa_stored_in_record'],v32_upgrades_ok=Y[H]and Y['adic3_exact'][H]and Y['ntt3_split_proto_errs']==0 and Y['ctail_lazy_errs']==0 and Y['bfi_b2_errs']==0 and Y['delta_b1_errs']==0 and Y['u16_range_ok']and Y['sf_uses_survivor_upper_ok']and Y['scan8_u16_errs']==0 and Y['b1_delta_ops_ok']and Y['boot_df_tree_ok']and Y['srt_g_leaf_ok']and Y['mul_kar_sb_ok']and Y['v37_ntt_ok']and Y['v39_emit8_ok']and Y[DA]and Y['step1_tab_8192_inv_errs']==0 and Y['rho_tail_ok']and Y['ret2d_per_prime_errs']==0 and Y['ret2d_mc_ok']and Y['exact_w2d_ok']and Y['ls64_kernels_ok'],v25_upgrades_ok=p[H]and p['b1_e2e'][H]and p['lat_apply_e2e'][H]and p['a0_chord_kta_errs']==0 and p['a0_chord_ai_order_errs']==0 and p['cone3_s35_alg_ok']and p['cone3_bijection_errs']==0 and p['fd_rem0_u40_errs']==0 and p['tbnz14_single_slot_errs']==0 and p['sh17_x4_var_ks_errs']==0 and p['b0_floor_div_nest_errs']==0 and p['row_capacity_guard_errs']==0 and p['dummy_sink_disjoint_ok']and p['init_scan8_readonly_errs']==0 and p['v28_wheel_ok'],dist_handoff_ok=Aj[H],ntt55_harvey4p_ok=Ak[H],v75_bound_q2_and_mont4_ok=Al[H],live_mont5_cios_and_suyama12_ecm_ok=A7[H]and A7['mont2_32_exact_ok']and A7['mont5_32_exact_ok']and A7['lehmer32_exact_ok']and A7['all_L_5_100_below_budget']and A7['ecm_1rung_t2_ok'],live_z6_la_5limb_barrett_ok=AI[H]and AI['unit4_v4_expand_ok']and AI['unit4_8vec_ok']and AI['unit4_8vec_u64_idx_43b_ok']and AI['unit4_8vec_realistic_ir']<=M.C_UNIT_5,split_crt_norms_and_mp_rt_ok=Af[H]and Af['chained_1pass_b2_errs']==0,boot_dp_random_lattice_replay_ok=Cb[H]);B=b(L.values());T(j.dumps(E(track=Q,part=I,checks_ok=B,all_ok=B,checks=L,desc_fp_kernels=Ca,live_bareiss_12d_lll=AE,descbk=Bd,crt_sm_r2=Bc,swar_sb_u7_stageB=e,v32_upgrades=Y,v25_upgrades=p,dist_handoff=Aj,ntt55_harvey4p=Ak,v75_bound_q2_and_mont4=Al,live_mont5_cios_and_suyama12_ecm=A7,live_z6_la_kernels=AI,split_crt_norms_and_mp_rt=Af,desc_b1_6d6d=AU,boot_dp_replay=Cb,elapsed_s=C(time.time()-f,3))))
		if not B:raise AG(1)
		return
	if I==AQ:
		D=U.get(h,x);Cc=N(U.get(An,0))or 5
		if D in(x,AR,AS,Bm):
			DT={x:x,AR:AR,AS:AS,Bm:'all'}[D];w=BV.pt_full(a(i),hb=Cc,phases=DT);L=E(pt_full_ok=w[H]);J=E(pt=w,phase=D)
			if D!=Bm:
				if D!=AR:J['pt_t5']=E(ok=_E,status=_G,how_to_run={_H:AQ,h:AR})
				if D!=AS:J['pt_pop']=E(ok=_E,status=_G,how_to_run={_H:AQ,h:AS})
		elif D=='light':Am=BV.pt_light(a(i));L=E(pt_light_ok=Am[H]);J=E(pt_light=Am)
		elif D=='all':w=BV.pt_full(a(i),hb=Cc);Am=BV.pt_light(a(i));L=E(pt_full_ok=w[H],pt_light_ok=Am[H]);J=E(pt=w,pt_light=Am)
		else:raise AG(2)
		B=b(L.values());T(j.dumps(E(track=Q,part=I,which=D,checks_ok=B,all_ok=B,checks=L,elapsed_s=C(time.time()-f,3),**J)))
		if not B:raise AG(1)
		return
	if I=='dag_survivors':DESC.DAG_SURV_X=2.;Be=M.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);T(j.dumps(E(track=Q,part=I,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(Be[c],6),exp_run=C(Be[S],6),two_dag=C(Be[G]['two_dag'],4),two_logs=C(Be[G][Bl],4)),elapsed_s=C(time.time()-f,3))));return
	if I==AZ:
		Aq=N(U.get('u',-3));Cd=4096;As=q(AA(N(U.get(BW,0)),0),Cd-1);C5=q(AA(N(U.get(AK,4)),1),8,Cd-As);w=AB.replay(Ag(AX(As,As+C5)),full=R);At=AB.prod_s20_audit(AX(2))if As==0 else E(status=A3,how_to_run={s:AZ,BW:0});C6=E(boot_dp_replay_ok=w[H])
		if As==0:C6['prod_s20_512_audit_ok']=At[H]
		Ce=b(C6.values());T(j.dumps(E(track=Q,part=I,checks_ok=Ce,all_ok=Ce,checks=C6,replay=w,prod_s20_512_audit=At,elapsed_s=C(time.time()-f,3))));return
	if I==BO:
		Aq=N(U.get('u',-3));Aq=Aq if Aq in(-3,5)else-3;w=Ad.regen_stats(Aq,N(U.get(BW,0)),N(U.get(AK,60)));L=E(tower_ok=w['tower_ok'],model_consistent_ok=b(A[DB][0]<=1<=A[DB][1]and A[DC][0]<=1<=A[DC][1]for A in w['by_L'].values()));B=b(L.values());T(j.dumps(E(track=Q,part=I,checks_ok=B,all_ok=B,checks=L,regen=w,elapsed_s=C(time.time()-f,3))))
		if not B:raise AG(1)
		return
	if I==DD:
		AL=N(U.get('u',-3));AL=AL if AL in(-3,5)else 0;C7=q(AA(N(U.get(AK,600)),1),600);Cf=AB.lll_eb_replay_audit(AX(2));Au=AB.prod_df_sg_bridge_audit(4000);C8=E(status=A3,how_to_run={s:I,'u':-3,AK:600});C9=E(status=A3,how_to_run={s:I,'u':5,AK:600});Bf=E(prod_lll_eb_replay_ok=Cf[H],dp_quadrature_check_ok=Au[H])
		if AL==-3:C8=AB.matched_3g_accept_audit(-3,C7);Bf['mini_3g_iid_m3_ok']=C8[H]
		elif AL==5:C9=AB.matched_3g_accept_audit(5,C7);Bf['mini_3g_iid_p5_ok']=C9[H]
		Ah=b(Bf.values());T(j.dumps(E(track=Q,part=I,u=AL if AL in(-3,5)else _C,lattices=C7 if AL in(-3,5)else 0,checks_ok=Ah,all_ok=Ah,checks=Bf,prod_lll_eb_replay=Cf,mini_3g_iid_m3=C8,mini_3g_iid_p5=C9,dp_quadrature_check=Au,prod_s20_512_audit=E(status=A3,how_to_run={s:AZ,BW:0}),elapsed_s=C(time.time()-f,3))))
		if not Ah:raise AG(1)
		return
	if I==Bn:
		BY=N(U.get(Bt,13));C0=N(U.get(Bs,901));DU=N(U.get('m',10));C5=N(U.get(AK,8));Av=BU.run_hx_1d_kernel_z6(log2U=q(AA(BY,11),17),seed=C0,m=DU,n=C5);Z.HT_SEED_BASE=N(U.get(An,0))or 5;Au=Z.verify_v20_lat_b2_and_srt(seed=20261121);At=CF(a(i/A1));L=E(hx_z6_ok=Av[H],unplanted_5sm_bw_dlp_and_schur_ok=Av[H],v20_lat_b2_and_srt_ok=Au[H],s3a_c6_kernels_and_sectors_ok=At[H]);B=b(L.values());T(j.dumps(E(track=Q,part=I,checks_ok=B,all_ok=B,checks=L,hx_z6=Av,v20_lat_b2_and_srt=Au,s3a_c6_kernels_and_sectors=At,elapsed_s=C(time.time()-f,3))))
		if not B:raise AG(1)
		return
	if I==DE:
		Aw=A5.verify_exact_w2d_default(M);B=Aw[H];T(j.dumps(E(track=Q,part=I,checks_ok=B,all_ok=B,checks=E(exact_w2d_default_ok=Aw[H]),exact_w2d=Aw,elapsed_s=C(time.time()-f,3))))
		if not B:raise AG(1)
		return
	Ax=I==BN;Ay=M.verify_tower_algebra_and_crt()if not Ax else Ac;AJ=M.verify_exhaustive_fd(R2=5e1)if not Ax else Ac;Cg=Ar.verify_nonprim_hnf_witnesses()if not Ax else Ac;Ai=k.verify_12d_descent_lattices()if Ax else Ac
	if Ax:
		import zero04_verify as Az;A_=k.verify_c6_pgf_and_hea_campaign();B1=DESC.verify_deg8_dispersion_and_prod_yield(seed=20261120);AN=AH.verify_c6_adaptive_h5_live();Bg=AH.verify_h5c_omitted_incidence();Ch=k.verify_live_trim_pair();Ci=DESC.verify_v40_descent(M,A5._count_segs(a(i/A1)));B3=Az.verify_stage35_complete_table(M,DESC);Cm_ad=Az.verify_ancestor_child_dispersion();Cl_tr=Az.verify_prod_bn254_child_transfer();Cj=Az.verify_b0_only_boot_transfer();Ck=Az.verify_live_suyama_ecm_hsep();L=E(v40_descent_ok=Ci[H],h5c_omitted_incidence_ok=Bg[H]and DESC.G_HI_ONE_ON,stage35_complete_table_ok=B3[H],ancestor_child_dispersion_ok=Cm_ad[H],prod_bn254_child_transfer_ok=Cl_tr[H],b0_only_boot_transfer_ok=Cj[H],live_suyama_ecm_hsep_ok=Ck[H],descent_12d_lattices_24sq_24boot_ok=Ai[H]and Ai['prenorm_gate_uniform_ok']and Ai['all_24_sq_reduced_live_by_bareiss_910']and Ai['all_24_boot_bareiss_910_certified']and Ai['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=B1[H]and B1['tower_u5_p27631_r27481_deg8_frec_verified']and B1['all_100_above_fb_1024']and B1['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=AN[H]and AN['legacy_k1_baseline_replay_ok']and AN['live_k1_zero_retry_ok']and AN['live_witnesses_replayed']==3 and AN['after_fail_total']==1856 and AN['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=A_[H]and A_['exact_ideal_primitivity_checked']and A_['live_4_depth2_2hop_chains_exact']and A_['unified_bareiss_910_used'],live_trim_pair_ok=Ch[H]);B=b(L.values());T(j.dumps(E(track=Q,part=I,checks_ok=B,all_ok=B,checks=L,stage35_complete_table=B3,ancestor_child_dispersion=Cm_ad,prod_bn254_child_transfer=Cl_tr,b0_only_boot_transfer=Cj,live_suyama_ecm_hsep=Ck,descent_12d_lattices=Ai,deg8_dispersion_and_prod_yield=B1,c6_adaptive_h5_live=AN,h5c_omitted_incidence=Bg,c6_pgf_campaign=A_,live_trim_pair=Ch,v40_descent=Ci,elapsed_s=C(time.time()-f,3))))
		if not B:raise AG(1)
		return
	W=lambda p,x=_C,**A:E(status=A3,how_to_run=E({s:p},**A),**x or{});B4=lambda p,**A:E(ok=V,status=A3,how_to_run=E({s:p},**A));DV=k.verify_trim_pairs();A6=W(t,which='h3');BZ=W(t,which='hnf');AT=W(t,which='rel');Af=B4(AF);A0=W(t,E(ladder_replay={s:t,h:CI},ladder_evidence={s:t,h:'l'}));Av=W(Bn,E(full_replay={s:Bn,Bt:15}),log2U=13);AE=W(AF);AU=W('d1');AI=B4(AF);A7=B4(AF);Ak=B4(AF);Al=B4(AF);Bg=W(BN);Bc=W(AF);u=W(t,E(e8_replay={s:t,h:Bj}),which=Bi);DW=W(AQ,E(full_replay=[{s:AQ,h:A}for A in(x,AR,AS)]),which='light');Ba=W(t,E(e8_replay={s:t,h:Bj}),which=Bi);DX=W(AQ,E(phase_replays=[{s:AQ,h:A}for A in(x,AR,AS)]),which=x);DY=W(t,E(pop_replay={s:t,h:Bi}),which=Bj);DZ=W(t,E(ladder_evidence={s:t,h:'l'}),which=CI);Cl=lambda u:E(ok=V,status=A3,how_to_run={s:BO,'u':u,BW:0,AK:60},note=f"freshly regenerates 60 u={u:+d} miniature lattices from scratch and computes their first-moment/lattice ratios; no stored miniature records are shipped");Aj=Ar.verify_dist_handoff(a(i));Da=AB.alpha16();Db=Cl(5);Dc=Cl(-3);A=M.compute_ledger(track=Q,use_db=R,c_tail_z6=364.);Aw=W(DE);Cm=A5.verify_ls64_kernels(a(i/A1),full=V);Dd=W(Bn);Cn=DESC.verify_cells_theta(M.load_data()[G]);Co=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);AO=M.load_data()[B6];De=AO['bins'];Df=AO['nonprim_bins'];Dg=O(A[2]for A in De)==AO[BM]and O(A[1]for A in Df)==AO[BL]and AO['n_in']==2000000 and AO[BM]+AO[BL]==2000000 and Cg[H];Cp={};Cq=R
	for(Cr,Cs)in X[m].items():Ct=A[m][Cr];Ah=Ct<=z(Cs)+1e-12;Cp[Cr]=E(computed=C(Ct,9),declared=Cs,ok=Ah);Cq&=Ah
	CA,Di=Z.fp_prices_from_kernels(a(i/A1));Cu=E(counted_k0_to_k10=CA,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=b(0<=CA[A]<=Z.FP_CL[A]for A in AX(11))and Z.FP_CL[11]>=AA(CA[2:]));Cv=Z.wheel_prices_from_kernels(a(i/A1));Cw=E(counted=Cv,charged=Z.WHEEL_OPS,match=b(0<=Cv[A]<=Z.WHEEL_OPS[A]for A in Z.WHEEL_OPS));Bd=E(status=A3,how_to_run={s:_K,h:_B},state_replays=[_B,_F,'PAIR_off','FIXB_off','OMEGA_off','IDEAL_off','SCANZERO_off','HIT_off']);L=E(fp_node_prices_counted_from_kernels_ok=Cu['match'],wheel_prices_counted_from_kernels_ok=Cw['match'],algebra_sigma_w_and_crt_ok=Ay[H]and Ay['ntt3_shoup_butterfly_ok']and Ay['ntt3_garner_crt_ok']and Ay['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=AJ[H]and AJ[BP]and AJ['sigma_inv_exact']and AJ['max_order_dedekind_ok']and AJ['exact_frac_enum_ok']and AJ['certified_interval_ok']and AJ['global_hexagon_proof_ok']and AJ['unit_index1_proved'],trim_pairs_ok=DV[H],split_crt_norms_and_mp_rt_ok=Af[H],live_z6_la_5limb_barrett_ok=AI[H],live_mont5_cios_and_suyama12_ecm_ok=A7[H],pool_all_active_200k_ok=Dg,live_h4fb_qqprime_boole_wald_dag_ok=A[G][H]and A[G]['nodes']==1104 and A[G]['mode']=='randomized_qqprime_fallback_boole_wald_iid_dp_boot'and A[G].get('p0_law')=='qqprime_iid_cantelli_ltp'and A[G]['p0_floor']==.05 and A[G]['fb_k']==7 and A[G]['fb_c_var']==32. and A[G][CD]<=.45 and A[G][Bo]<=1.7 and A[G]['mu_min']>=500 and A[G]['mu_fb_min']>=40 and A[G]['p0_max']<=.001 and A[G]['p_node_abort']==A2 and A[G]['p_repeat_loss']<1e-10 and A[G]['p_descent_fail']<1e-10 and A[G]['desc_cap_log2']==112.,rows_ok=Cq,exp_run_ok=A[S]<=z(X[S])and l.log2(O(2.**z(A)for A in X[m].values()))<=z(X[S])and l.log2(y+A[A9]/(1<<64)*2.**z(X[S]))<=z(X[n]),success_ok=A[BK]>=z(X[AV])and A[BX]==X[AV],gate_K_ok=A[A9]==X[Bw]and A[CP]and A['gate_prev_fails'],claim_ok=A[c]<=z(X[n])and N(A[Ap])<=N(X[Ap]),ram_ok=A[F][BJ]<=99. and A[F][BJ]<1e2 and A[F]['peak_global_ram_cap_log2']<=99. and A[F][d][H]and A[F]['n_sc_nodes_exp']==48 and A[F]['cs_blocks_max']<1<<26 and A[BI]['storage_cap_abort']==A2 and A[F][BH]<=63.95 and A[F][BG]<=63.99 and A[F][BF]<=52. and A[F]['score_arena_log2']<64. and A[F][BA]<=63. and A[F][BE]<=59. and A[F][d][AW]['bcoord_node_lt_2_64']and A[P][BD]<=63. and A[P]['fits_1own']and A[G][BC]<=60.3102 and r(A[G][BC]-C(l.log2(M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[G][Ao]<=63.3102 and r(A[G][Ao]-C(l.log2(8.*M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[F][d][AW]['stageb_g_fits_ok']and A[F][d][AW]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==8 and A[F][d]['f_node_L']==50 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP[DF],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.F2_B1,M.KH_F_CAP)/64.)and __import__(d).F_NODE_SP_S2>=l.ceil(M.pbits(M.F2_B1,M.OP[Bz],M.KH_F_CAP)/(64.*M.F2_KS2))and A[F][d][B9]<=63.95 and A[F][d][AW]['machine_lt_2_100']and AA(A[F][BH],A[F][BG],A[F][BF],A[F][d][B9],A[F][BA],A[F][BE],A[P][BD],A[G][Ao])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool'][Bv])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<48.,manifest_subbounds_ok=A[F][CQ]<=95. and A[P][BD]<=63. and A[G][CD]<=.45 and A[G][Bo]<=1.7 and 3e2<=A[F]['Ra']<=570. and A[F]['Rb_GA']<=760. and A[o]['rep_lo']<=1.15 and A[o]['occ_sb']==A2 and A[o]['hi_ap']==A2 and A[o][BR]<=6. and A[o][CC]<=3.5 and A[o]['scan_zero']<=.23 and A[o]['cof']<=4.5 and A[o]['total']<=15.,peel_ok=not A[P][BQ]['stalls']and A[P][BQ]['exc_crit']<M.OP[B_]);K=A[G];AM=E(A[m]);AM[Aa]=K['boot_two_log_if_charge8'];K['claim_if_boot_charge_128']=C(l.log2(A4+A[A9]/2.**64*2.**l.log2(O(2.**A for A in AM.values()))),6);AM[Aa]=K['boot_two_log_if_survivors_x4'];K['claim_if_boot_survivors_x4']=C(l.log2(A4+A[A9]/2.**64*2.**l.log2(O(2.**A for A in AM.values()))),6);import zero04_verify as Az;Bb=A[F]['log2_rels_1_lo'];B3=Az.verify_stage35_complete_table(M,DESC,log2_rels_1=Bb,log2_rels_2=A[F]['log2_rels_2_lo'],peel_h=A[P][BQ]['h'],nf_rel=A[F][CK],ng_rel=A[F][CL]);AC=DESC.evaluate_descent(M.load_data()[G],M.rho,M.B9,M.AA,M.pbits,log2_rels=Bb,peel_h=A[P][BQ]['h'],nf_main=A[F][CK],ng_main=A[F][CL],lf_main=M.OP[Bz],lg_main=M.OP['lg'],lam_scale=.75);K['phi_dag_one_075lam']=C(AC[CD],5);K['two_log_075lam']=C(AC[Bl],6);L.update(cells_exact_ok=Cn[H],boot_gate_knapsack_ok=Co[H],boot_kept_rule_ledger_ok=K['boot_dp_lattices']==4096 and K['boot_charge']==64. and K['boot_dp_surv_monotone']and K[CM]==A2 and K['boot_dp_first_moment_factor']-3.*K['boot_dp_first_moment_factor_se']>=A4 and K['boot_dp_first_moment_exact_nl']-3.*K['boot_dp_first_moment_exact_nl_se']>=A4 and K[CS]+3.*K[CR]<=2. and K[CS]+3.*K[CR]<=K[B8]/2. and K[B8]>=A4);L.update(ls64_default_ok=Cm[H],ntt55_harvey4p_ok=Ak[H],v75_bound_q2_and_mont4_ok=Al[H],boot_2gate_ok=K['boot_2gate_on']and K[Bx],boot_3gate_ok=K['boot_3gate_on']and K[Bx],boot_1cand_cap_ok=DESC.BOOT_1CAND_CAP_ON and not K['boot_sg_on']and K['boot_sg_n_gates']==3 and K[CM]==A2 and K['boot_dp_fix_ir']<=2e9 and DESC.BOOT_ALPHA_G==A2 and K[Bx],dist_handoff_ok=Aj[H],bot_subbins_ok=K['bot_subbins_on']and K['bot_subbins_n']==160 and K['bot_subbins_part_err']<1e-12 and K['bot_subbins_mu_min']>=500 and K['bot_subbins_mu_fb_min']>=100 and K['bot_subbins_p0_max']<=1e-4,stage35_complete_table_ok=B3[H],zero04_075lam_ok=AC[CD]<=.45 and r(AC[CD]-K[CD])<=1e-12 and B3['liveness_union_ub_blk_c6_w1_075x']<=1e-6 and B3['liveness_union_ub_blk_c8_w1']<=1e-6 and B3['liveness_union_ub_blk_c6_w2']<=1e-6)
	for Dh in('split_crt_norms_and_mp_rt_ok','live_z6_la_5limb_barrett_ok','live_mont5_cios_and_suyama12_ecm_ok','ntt55_harvey4p_ok','v75_bound_q2_and_mont4_ok'):L.pop(Dh,_C)
	Bh=W(AF,E(note=AY));Cx=[Bk,D1,D2,D3,D4,D5];Cy=lambda u:W(DD,E(note='600-lat tower/run'),u=u,n=600);B=b(L.values());J=E(stage35_complete_table=B3,pt_light=DW,ht_pool=Ba,dist_handoff=Aj,exact_w2d_default=Aw,ls64_default=Cm,ntt55_harvey4p=Ak,v75_bound_q2_and_mont4=Al,desc_b1_6d6d=AU,h5c_omitted_incidence=Bg,crt_sm_r2=Bc,s3a_c6_kernels_and_sectors=Dd,descent_cells_theta=Cn,boot_gate_knapsack=Co,boot_dp_replay=Bh,boot_dp_small_primes=Da,boot_mini_replay=Dc,boot_mini_stats=Db,track=Q,part=I,checks_ok=B,all_ok=B,checks=L,algebra=Ay,exhaustive_fd=AJ,swar_sb_u7_stageB=Bh,v20_lat_b2_and_srt=u,fp_kernel_prices=Cu,wheel_kernel_prices=Cw,v25_upgrades=Bh,v32_upgrades=Bh,live_pool_hnf_subsample=BZ,live_genuine_c6_rel_filter=AT,live_bareiss_12d_lll=AE,live_mont5_cios_and_suyama12_ecm=A7,live_z6_la_kernels=AI,descbk=Bd,nonprim_hnf_witnesses=Cg,diagnostics_part=W(BN,E(checks=[DA,'h5c_omitted_incidence_ok','stage35_complete_table_ok','ancestor_child_dispersion_ok','prod_bn254_child_transfer_ok','b0_only_boot_transfer_ok','live_suyama_ecm_hsep_ok','descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],note='run part=diagnostics')),h3_scaling_and_nu_h=A6,split_crt_norms_and_mp_rt=Af,live_filtsim_z6=A0,hx_unplanted_5sm_bw=Av,ledger=E(rows=Cp,exp_run=C(A[S],9),exp_run_decl=X[S],success=C(A[BK],8),success_decl=A[BX],success_decl_file=X[AV],gate_K=A[A9],gate_passes=A[CP],claim=C(A[c],9),claim_decl=X[n],score_numerator=X[Ap],fail_terms=A[BI]),geometry=A[F],per_cell=A[o],la=A[P],descent=A[G]);J['pt_core']=DX;J['e8_handoff']=DY;J['filtsim_ladder']=DZ;J['descent_b2_fp_dfs']=W(D9,E(modes=[x,'peak','hi','dense']),which=x);J[CJ]=W(CJ,E(state_replays=[CH,'SECTORS_off','LISTS_LS64_off','EMIT7_off','PT_off','L_LA_off','SM_CRT_off',C_,'CANON_off','BOUND_CELL_Q2_off','LA_MONT4_off','F0_67_off','BOT_SUBBINS_off',D0,'BOOT_1CAND_CAP_off','BOOT_3G_off','DESC_B1_6D6D_off','C47_RPN_off']),which=CH);J[_I]=W(B7,E(states=Cx),which=Bk);J['boot_evidence_m3']=Cy(-3);J['boot_evidence_p5']=Cy(5)
	if I==Bm:J[B7]=W(B7,E(states=Cx))
	CG=J[G].get('boot_knap')
	if isinstance(CG,E):Cz=E((A,B)for(A,B)in CG.items()if A not in(_A,'w_vals','phi_vals','c_vals'));Cz['n_rows']=len(CG.get(_A,()));J[G]=E(J[G],boot_knap=Cz)
	if isinstance(J.get(Bu),E):J[Bu]=E((A,B)for(A,B)in J[Bu].items()if A!=CN)
	if isinstance(J.get(Br),E):
		AP=E(J[Br])
		if isinstance(AP.get(Bq),E):AP[Bq]=E((A,B)for(A,B)in AP[Bq].items()if A!='d_vec')
		if isinstance(AP.get(Bp),E):AP[Bp]=E((A,E((A,B)for(A,B)in B.items()if A!='d_vec'))for(A,B)in AP[Bp].items())
		J[Br]=AP
	J['elapsed_s']=C(time.time()-f,3);T(j.dumps(J))
	if not B:raise AG(1)
if __name__=='__main__':main()