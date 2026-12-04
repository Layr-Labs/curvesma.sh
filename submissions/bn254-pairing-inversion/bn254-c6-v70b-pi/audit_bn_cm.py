_F='pool_quad';_A=.0;_B=None;_C=1.;_D=False;_E=True
BH='sensitivity'
BG='boot_dp_surv_margin'
BF='f_node_log2'
BE='boot_x_ea'
BD='boot_root_retained_bytes_log2'
BC='mem_1own_log2'
BB='b2_build_1p_ram_log2'
BA='b2_1p_ram_log2'
B9='score_1node_ram_log2'
B8='emit_1own_ram_log2'
B7='list_1node_ram_log2'
B6='fail_terms'
B5='ram_log2'
B4='success'
B3='succ_exact'
B2='merge_backsub_errors'
B1='k5_exp'
B0='N_sw_U'
A_='n_nonprim_in'
Az='n_prim_in'
Ay='diagnostics'
Ax='boot_mini'
Aw='ht_run'
Av='zero_float_geom'
Au='all_off'
At='descbk'
As='lat_lll'
Ar='lat_b2'
Aq='phi_dag_one'
Ap='declared.json'
B='files'
Ah='checks'
Ag='boot_root_bytes_log2'
Af='score_numerator'
Ae='post_merge_cols_lost'
Ad='filtsim_cur20'
Ac='plan59'
Ab=range
AP="kernel-emulation and boot-replay checks; not in the default run because of the board's per-run time limit"
AO='K_gate'
AN='boot_dp'
AM='kernels_v32.s'
AL='two_logs'
AK=bool
A8='u13'
A7='kernels'
A6=SystemExit
A1='not_run'
A0='all_on'
z=float
y=max
s='part'
r=abs
o=1.
n='claim'
m='rows'
j=None
d='stor_bound'
c='claim_exact'
b=all
a=str
U='per_cell'
T=print
S='exp_run'
R=True
P='la'
N=int
G='descent'
F='geometry'
E=dict
D='ok'
C=round
import json,math as l,sys,time
from pathlib import Path
A=Path(__file__).resolve().parent
i=A/B if(A/B/Ap).is_file()else A
if a(i)not in sys.path:sys.path.insert(0,a(i))
import model_bn254_v6 as M,verify_bn254_v6 as V,descent_bn254_v6 as DESC,hx_z6 as An,c6_adaptive as AZ,v20_lat_b2 as Z,v25_verify as Aa,boot_dp as A5,boot_mini as AJ,v32_verify as Bn,pt_verify as Ao,fd_bounds as FD,os

def verify_s3a_c6_and_sectors(kpath):
	BJ='delta_b1_copy';o='8';n=',';V=kpath;import random as BK,re,math as p;from fractions import Fraction as K;import stor_bound as Ah;H=(1<<64)-1;BL=1<<63;BM=Ah.ko(V).read();CW=BM.splitlines()
	def Z(path,seg):
		H=seg;W=CW;I=[];J=_D;K={};C=_B;D=_B
		for A in W:
			B=A.split('//',1)[0].strip()
			if A.strip().startswith('//@seg '):Q=A.strip().split()[1];J=Q in H if isinstance(H,(tuple,list,set))else Q==H;continue
			if A.strip().startswith('//@end'):J=_D;continue
			if not J or not B or B.startswith('.arch'):continue
			if B.startswith('.macro '):L=B[7:].split(_B,1);X=L[0];M=[A.strip()for A in L[1].split(n)]if len(L)>1 else[];C=X,M,[];continue
			if B=='.endm':K[C[0]]=C[1],C[2];C=_B;continue
			if C is not _B:C[2].append(B);continue
			if B.startswith('.rept '):D=int(B.split()[1]),[];continue
			if B=='.endr':I.extend(D[1]*D[0]);D=_B;continue
			R=D[1]if D is not _B else I;F=B.split(_B,1)
			if F[0]in K:
				M,Y=K[F[0]];Z=[A.strip()for A in F[1].split(n)]if len(F)>1 else[]
				for a in Y:
					N=a
					for(b,c)in zip(M,Z):N=N.replace('\\'+b,c)
					R.append(N)
			else:R.append(B)
		O={};E=[];S={}
		for A in I:
			if A.endswith(':'):
				P=A[:-1]
				if P.isdigit():S.setdefault(P,[]).append(len(E))
				else:O[P]=len(E)
			else:E.append(A)
		for(T,A)in enumerate(E):
			for G in('1','2'):
				if A.endswith(' '+G+'f')or A.endswith(n+G+'f'):U=next(A for A in S[G]if A>T);V=f"__n{G}_{U}";O[V]=U;E[T]=A[:-2]+V
		return E,O
	AI=3735879680;CX=re.compile(',(?![^\\[]*\\])').split
	def W(ins,lb,r0,mem,mx=500000,bmem=_B,pc0=0,pc_ge=_B):
		z='add';r='eq';q='lo';p='hs';o='wzr';m='xzr';g=pc_ge;f='w';a=lb;T='[]';O=mem;K='#';D=[0]*32;D[30]=AI
		for(U,A0)in r0.items():D[U]=A0&H
		S=h=L=A4=0;N=pc0;i=0;s=0;A1=len(ins);t=[]
		for e in ins:C,u=(e.split(_B,1)+[''])[:2];t.append((C,[A.strip()for A in CX(u)]if u else[],e))
		def F(t):return 31 if t in(m,o)else int(t[1:])
		def E(t):
			if t in(m,o):return 0
			A=D[int(t[1:])];return A&4294967295 if t[0]==f else A
		def M(t,v0):
			if t in(m,o):return
			D[int(t[1:])]=v0&4294967295 if t[0]==f else v0&H
		def J(t):return int(t.lstrip(K),0)
		while N<A1:
			i+=1
			if g is not _B and N>=g:s+=1
			if i>mx:raise RuntimeError('emu timeout')
			C,A,e=t[N];N+=1
			if C=='ret':
				v=D[30]if not A else D[F(A[0])]
				if v==AI:break
				N=v;continue
			if C=='mov':M(A[0],J(A[1])if A[1].startswith(K)else E(A[1]))
			elif C=='ld64b':
				P=F(A[0]);b=F(A[1].strip(T));G=D[b];assert G%64==0 and P%2==0 and P<=22 and not P<=b<P+8
				for U in range(8):D[P+U]=O.get(G+8*U,0)
			elif C=='st64b':
				P=F(A[0]);b=F(A[1].strip(T));G=D[b];assert G%64==0 and P%2==0 and P<=22 and not P<=b<P+8
				for U in range(8):O[G+8*U]=D[P+U]
			elif C=='ldr':
				V=len(A)==3 and A[2].startswith(K);W=A[1].strip(T);B=[A.strip()for A in W.split(n)]
				if len(B)==1:G=D[F(B[0])]
				elif len(B)==2:G=D[F(B[0])]+(J(B[1])if B[1].startswith(K)else D[F(B[1])])&H
				else:j=int(B[2].split(K)[1]);G=D[F(B[0])]+(D[F(B[1])]<<j)&H
				M(A[0],O.get(G,0))
				if V:D[F(B[0])]=D[F(B[0])]+J(A[2])&H
			elif C=='str':
				V=len(A)==3 and A[2].startswith(K);W=A[1].strip(T);B=[A.strip()for A in W.split(n)]
				if len(B)==1:G=D[F(B[0])]
				elif len(B)==2:G=D[F(B[0])]+(J(B[1])if B[1].startswith(K)else D[F(B[1])])&H
				else:j=int(B[2].split(K)[1]);G=D[F(B[0])]+(D[F(B[1])]<<j)&H
				O[G]=E(A[0])
				if V:D[F(B[0])]=D[F(B[0])]+J(A[2])&H
			elif C=='ldp':
				V=len(A)==4 and A[3].startswith(K);W=A[2].strip(T);B=[A.strip()for A in W.split(n)];G=D[F(B[0])]+(J(B[1])if len(B)>1 else 0)&H;M(A[0],O.get(G,0));M(A[1],O.get(G+8,0))
				if V:D[F(B[0])]=D[F(B[0])]+J(A[3])&H
			elif C=='stp':
				V=len(A)==4 and A[3].startswith(K);W=A[2].strip(T);B=[A.strip()for A in W.split(n)];G=D[F(B[0])]+(J(B[1])if len(B)>1 else 0)&H;O[G]=E(A[0]);O[G+8]=E(A[1])
				if V:D[F(B[0])]=D[F(B[0])]+J(A[3])&H
			elif C=='ldadd':G=D[F(A[2].strip(T))];w=O.get(G,0);O[G]=w+E(A[0])&H;M(A[1],w)
			elif C=='bfi':x=J(A[2]);A2=J(A[3]);y=(1<<A2)-1;M(A[0],E(A[0])&~(y<<x)|(E(A[1])&y)<<x)
			elif C=='blr':D[30]=N;N=D[F(A[0])]
			elif C in(z,'adds','sub','subs','adc','adcs','sbc','sbcs'):
				c=A[0][0]==f;X=4294967295 if c else H;k=1<<31 if c else BL;Q=E(A[1]);I=J(A[2])if A[2].startswith(K)else E(A[2])
				if len(A)==4 and A[3].startswith('lsl'):I=I<<int(A[3].split(K)[1])&X
				if C.startswith(z):R=Q+I;L=1 if R>X else 0
				elif C.startswith('adc'):R=Q+I+L;L=1 if R>X else 0
				elif C.startswith('sub'):R=Q-I;L=1 if Q>=I else 0
				else:R=Q-I-(1-L);L=1 if Q>=I+(1-L)else 0
				Z=R&X
				if C.endswith('s'):S=1 if Z==0 else 0;h=1 if Z>=k else 0
				M(A[0],Z)
			elif C in('cmp','cmn'):
				c=A[0][0]==f;X=4294967295 if c else H;k=1<<31 if c else BL;Q=E(A[0]);I=J(A[1])if A[1].startswith(K)else E(A[1])
				if C=='cmp':R=Q-I;L=1 if Q>=I else 0
				else:R=Q+I;L=1 if R>X else 0
				Z=R&X;S=1 if Z==0 else 0;h=1 if Z>=k else 0
			elif C=='csel':Y=A[3];l=L==1 if Y==p else L==0 if Y==q else S==1 if Y==r else h==1 if Y=='mi'else S==0;M(A[0],E(A[1])if l else E(A[2]))
			elif C=='and':I=~int(A[2][2:],0)&H if A[2].startswith('#~')else J(A[2])if A[2].startswith(K)else E(A[2]);M(A[0],E(A[1])&I)
			elif C=='orr':
				I=J(A[2])if A[2].startswith(K)else E(A[2])
				if len(A)==4 and A[3].startswith('lsl'):I=I<<int(A[3].split(K)[1])&H
				M(A[0],E(A[1])|I)
			elif C=='eor':M(A[0],E(A[1])^E(A[2]))
			elif C=='lsr':A3=(J(A[2])if A[2].startswith(K)else E(A[2]))&63;M(A[0],E(A[1])>>A3)
			elif C=='staddb':G=D[F(A[1].strip(T))];bmem[G]=bmem.get(G,0)+E(A[0])&255
			elif C=='mul':M(A[0],E(A[1])*E(A[2])&H)
			elif C=='umulh':M(A[0],E(A[1])*E(A[2])>>64)
			elif C=='msub':M(A[0],E(A[3])-E(A[1])*E(A[2])&H)
			elif C=='b':N=a[A[0]]
			elif C=='cbz':
				if E(A[0])==0:N=a[A[1]]
			elif C=='cbnz':
				if E(A[0])!=0:N=a[A[1]]
			elif C=='tbnz':
				if E(A[0])>>J(A[1])&1:N=a[A[2]]
			elif C=='cset':Y=A[1];M(A[0],1 if(L==1 if Y==p else L==0 if Y==q else S==1 if Y==r else S==0)else 0)
			elif C.startswith('b.'):
				d=C[2:];l=L==0 if d==q else L==1 if d==p else L==1 and S==0 if d=='hi'else S==1 if d==r else S==0 if d=='ne'else h==0
				if l:N=a[A[0]]
			else:raise RuntimeError(f"unhandled op {e}")
		return D,O,s if g is not _B else i
	q=BK.Random(20261129);N=0;AJ=1009;BN=373;BO=17;h=128;CY,CZ=Z(V,'list_p1');Ca,Cb=Z(V,'list_b1_p2');r,A6,BP,Cc=(1<<63)-8*AJ,131072,196608,1048576;I={};R,I,Cd=W(CY,CZ,{7:r+8*BO,12:8*AJ,13:A6,14:A6+8*h,20:8*BN,22:1},I);Ai=[];Aj={};A7=BO
	for A in range(h):A7=(A7+BN)%AJ;Ai.append(A7);Aj[A7]=Aj.get(A7,0)+1
	for A in range(h):N+=I.get(A6+8*A)!=r+8*Ai[A]
	for(X,Ce)in Aj.items():N+=I.get(r+8*X)!=Ce
	AK=[q.randrange(1,1<<52)for A in range(h)];AK[0]=(1<<49)-1;AK[1]=(1<<52)-1
	for(A,i)in enumerate(AK):I[BP+8*A]=i
	Ak=Cc;BQ={}
	for X in range(AJ):Cf=I.get(r+8*X,0);BQ[X]=Ak;I[r+8*X]=Ak;Ak+=8*Cf
	R,I,Cg=W(Ca,Cb,{19:A6,20:BP,21:A6+8*h,22:8},I);AL={}
	for(X,s)in zip(Ai,AK):AL.setdefault(X,[]).append(s)
	for(X,BR)in AL.items():N+=[I.get(BQ[X]+8*A)for A in range(len(BR))]!=BR
	Ch={};BS=_E;BT=_A;Ci,Cj=Z(V,'bcast_ls64');AM,BU=6291456,7340032
	for A in range(128):I[AM+8*A]=q.randrange(1<<64)
	R,I,Ck=W(Ci,Cj,{19:AM,20:BU,21:AM+1024},I)
	for A in range(128):N+=I.get(BU+8*A)!=I.get(AM+8*A)
	BV,A8=Z(V,('b1_row_sec',BJ));BW=A8[BJ];Al=A8['seg_b1_row_sec'];AN,Am,An=8388608,9437184,10485760;A9=16;j={};Ao=[]
	for A in range(A9):
		Ap=A*1024;BX=q.randrange(1,4)*256;Cl=Ap+BX;j[AN+16*A]=Ap;j[AN+16*A+8]=Cl
		for Cm in range(0,BX,8):BY=q.randrange(1<<64);j[Am+Ap+Cm]=BY;Ao.append(BY)
	AO,j,BZ=W(BV,A8,{19:AN,24:Am,21:A9,22:BW,25:An},j,pc0=Al,pc_ge=Al);Cn=[j.get(An+8*A)for A in range(len(Ao))];Ba=_E
	for Co in('b1_sync_apply','b1_apply',BJ):AP=re.search(f"//@seg {Co}\\n(.*?)//@end",BM,re.S);Cp={int(A)for A in re.findall('\\b[xw](\\d+)\\b',AP.group(1))};Ba&=Cp.isdisjoint({19,21,22,23,24})
	Cq=['ret'if A=='ret x23'else A for A in BV];Bb=_D
	try:W(Cq,A8,{19:AN,24:Am,21:A9,22:BW,25:An},dict(j),mx=20000,pc0=Al)
	except RuntimeError:Bb=_E
	Bc=Cn==Ao and AO[21]==0 and AO[30]==A8['.Lbrs']+4 and AO[30]!=AI and AO[23]==AI and BZ==6*A9+2 and Ba and Bb;N+=not Bc;Bd=(BZ-2)/A9;Be,Cr=Z(V,'inv64_odd');Aq=0;Ar=0
	for As in[1,3,5,7,(1<<64)-1]+[q.randrange(1<<64)|1 for A in range(32)]:
		Bf,R,Cs=W(Be,Cr,{0:As},{});Aq+=(As*Bf[1]&H!=1)+(Cs!=21)
		if As==3:Ar=Bf[1]
	N+=Aq+(Ar!=0xaaaaaaaaaaaaaaab);Ct,Cu=Z(V,'r4_s0');Cv,Cw=Z(V,'r2_s0_x2');t=0
	for D in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		AA=2
		while pow(AA,(D-1)//2,D)==1 or(D-1)%3==0 and pow(AA,(D-1)//3,D)==1 or(D-1)%5==0 and pow(AA,(D-1)//5,D)==1:AA+=1
		AQ=pow(AA,(D-1)//4,D);Cx=(AQ<<64)//D;b=5242880;AR={};c=[[2*D-1 if A>>B&1 else 0 for B in range(4)]for A in range(16)]+[[q.randrange(2*D)for A in range(4)]for A in range(16)]
		for(k,B)in enumerate(c):
			for A in range(4):AR[b+32*k+8*A]=B[A]
		R,AR,Cy=W(Ct,Cu,{0:b,19:D,20:2*D,22:AQ,23:Cx,24:b+32*len(c)},AR);t+=Cy!=27*len(c)
		for(k,B)in enumerate(c):AB=[AR[b+32*k+8*A]for A in range(4)];At=[(B[0]+B[2]+B[1]+B[3])%D,(B[0]-B[2]+AQ*(B[1]-B[3]))%D,(B[0]+B[2]-B[1]-B[3])%D,(B[0]-B[2]-AQ*(B[1]-B[3]))%D];t+=max(AB)>=4*D or[A%D for A in AB]!=At
		AS={}
		for(k,B)in enumerate(c):
			for A in range(4):AS[b+32*k+8*A]=B[A]
		R,AS,Cz=W(Cv,Cw,{0:b,20:2*D,24:b+32*len(c)},AS);t+=Cz!=12*len(c)
		for(k,B)in enumerate(c):AB=[AS[b+32*k+8*A]for A in range(4)];At=[(B[0]+B[1])%D,(B[0]-B[1])%D,(B[2]+B[3])%D,(B[2]-B[3])%D];t+=max(AB)>=4*D or[A%D for A in AB]!=At
	N+=t;Au,C_=Z(V,'emit9_step1');N+=len(Au)!=6;Av,AT,Bi,Ax=1048576,2097152,4194304,1<<48;O={}
	for u in range(5):O[Av+8*u]=Bi+u*65536+64
	A_=[11,22,0,44,55]
	for A in range(5):O[AT+8*A]=Ax+A_[A]
	B0={1:8,2:Av,5:AT,26:8,27:8};Bk={A:[]for A in range(5)}
	for A in range(5):D0=O[AT+8*A];Bk[A].append(D0);B0,O,D1=W(Au,C_,{1:8,2:B0[2],5:B0[5],26:8,27:8},O);N+=D1!=6
	for u in range(5):Bl=Bi+u*65536+64;D2=(O[Av+8*u]-Bl)//8;N+=[O[Bl+8*A]for A in range(D2)]!=Bk[u]
	Bm=M.load_data();AU=Bm['t4_geom'];AV=AU['EMB_ZK'];AW=[]
	for D3 in AU['UMATS']:i=[D3[A][0]for A in range(6)];AW.append([sum(i[B]*AV[A][B][0]for B in range(6))**2+sum(i[B]*AV[A][B][1]for B in range(6))**2 for A in range(3)])
	d=[[K(A).limit_denominator(10**9)-1 for A in A]for A in AW];J=[[float(A)for A in A]for A in d]
	def v(P0,g0):
		if not P0:return[]
		E=len(P0);H=[g0[0]*A[0]+g0[1]*A[1]+g0[2]*A[2]for A in P0]
		if not any(A>0 for A in H):return[]
		if all(A>=0 for A in H):return P0
		D=[]
		for B in range(E):
			A,F,C,I=P0[B],P0[(B+1)%E],H[B],H[(B+1)%E]
			if C>=0:D.append(A)
			if(C<0)!=(I<0)and C and I:G=C/(C-I);D.append((A[0]+G*(F[0]-A[0]),A[1]+G*(F[1]-A[1]),A[2]+G*(F[2]-A[2])))
		return D
	def B1(P0):A=P0;return abs(sum(A[B][0]*A[B-1][1]-A[B-1][0]*A[B][1]for B in range(len(A))))if len(A)>2 else K(0)
	B2=[(K(1),K(0),K(0)),(K(0),K(1),K(0)),(K(0),K(0),K(1))]
	def AX(ui,sh):B=[AW[ui][(A-sh)%3]for A in(0,1,2)];return min(range(6),key=lambda vi:max(abs(AW[vi][A]-B[A])for A in(0,1,2)))
	def Bn(cuts):
		D=cuts;M=[(_B,D[0])]+[(D[A],D[A+1])for A in range(len(D)-1)]+[(D[-1],_B)];N=[];O=K(0)
		for A in range(3):
			R,S=(A+1)%3,(A+2)%3;I=[0,0,0];I[A]=1;I[R]=-1;J=[0,0,0];J[A]=1;J[S]=-1;T=v(v(B2,I),J);P,Q=AX(3,A),AX(5,A)
			for(E,F)in M:
				B=T
				if E is not _B:B=v(B,[d[P][A]-E for A in(0,1,2)])
				if F is not _B:B=v(B,[F-d[P][A]for A in(0,1,2)])
				if len(B)<3:continue
				for(G,H)in M:
					C=B
					if G is not _B:C=v(C,[d[Q][A]-G for A in(0,1,2)])
					if H is not _B:C=v(C,[H-d[Q][A]for A in(0,1,2)])
					L=B1(C)
					if L>0:O+=L;U=[float(max(d[A][0]*B[0]+d[A][1]*B[1]+d[A][2]*B[2]for B in C))+1e-09 for A in range(6)];N.append((float(L),U,A,float(E)if E is not _B else-1e9,float(F)if F is not _B else 1e9,float(G)if G is not _B else-1e9,float(H)if H is not _B else 1e9))
		return N,O
	D4=[K(A,100)for A in(-60,-52,-44,-37,-30,-23,-16,-9,-2,6,15,25,37,52,70)];D5=[K(A,100)for A in(-42,-18,12)];B3,Bo=Bn(D4);B4,Bp=Bn(D5);B5=len(B3);Bq=len(B4);L,F=M.QA_MAX,.455;e,f,D6=F,L-F,F**3;Br=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;Bs=_C/(.15**3+3./L**3*(Br(L)-Br(.15)));D7=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B3];D8=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B4]
	def Bt(fs):
		G=[sum(1<<A for A in range(6)if B[1+A]>_A)for B in fs];E=[]
		for D in range(64):
			F=[]
			for(C,H)in zip(fs,G):
				if D&~H:continue
				A=sorted([(A,-_C/C[1+A])for A in range(6)if D>>A&1],key=lambda x:-x[1]);B=sorted([(A,-_C/C[1+A])for A in range(6)if not D>>A&1 and C[1+A]<_A],key=lambda x:x[1]);F.append((C[0],len(A),A[0][0]if A else 0,A[0][1]if A else _A,A[1][0]if len(A)>1 else 0,A[1][1]if len(A)>1 else _A,A[2:]if len(A)>2 else(),len(B),B[0][0]if B else 0,B[0][1]if B else _A,B[1][0]if len(B)>1 else 0,B[1][1]if len(B)>1 else _A,B[2:]if len(B)>2 else()))
			E.append(F)
		return E
	D9=Bt(D7);DA=Bt(D8);DB,DC,DD=J[0];DE,DF,DG=J[1];DH,DI,DJ=J[2];DK,DL,DM=J[3];DN,DO,DP=J[4];DQ,DR,DS=J[5];Bu=p.ceil;Bv=p.floor
	def Bw(cs,m,qc,bn,i0,d0,i1,d1,sc,_i=int,_F=F,_L=L,_D=D6,_Z=_A,_B=Bs):
		H=cs;M=N=_Z;O=0
		for(K,T,X,Y,Z,a,U,V,b,c,d,e,W)in bn[m]:
			B=_Z;C=qc
			if T:
				A=H[X]*Y
				if A>C:continue
				if A>B:B=A
				if T>1:
					A=H[Z]*a
					if A>C:continue
					if A>B:B=A
					if U:
						for(P,Q)in U:
							A=H[P]*Q
							if A>B:B=A
						if B>C:continue
			if V:
				A=H[b]*c
				if A<C:
					C=A
					if B>C:continue
				if V>1:
					A=H[d]*e
					if A<C:
						C=A
						if B>C:continue
					if W:
						for(P,Q)in W:
							A=H[P]*Q
							if A<C:C=A
						if B>C:continue
			if B<=_F:
				if C>=_F:D=_F
				else:I=C*i0;E=_i(I);D=(E+1 if I>E else E)*d0;D=_F if D>_F else D
				R=_Z if B<=_Z else _i(B*i0)*d0;J=D*D*D-R*R*R;O+=1;M+=K*J
				if sc:N+=K*J
			if C>_F:
				if C>=_L:G=_L
				else:I=(C-_F)*i1;E=_i(I);G=_F+(E+1 if I>E else E)*d1;G=_L if G>_L else G
				S=_F if B<=_F else _F+_i((B-_F)*i1)*d1;J=G*G*G-S*S*S;O+=1;M+=K*J
				if sc:N+=K*J
		return M*_B,O,N*_B
	AY,w,AC=32,4,4;AZ=[]
	for Bx in range(w):
		for By in range(w):B6,B7=Bx/w,(Bx+1)/w;B8,B9=By/w,(By+1)/w;AZ.append(((B6,B8),(B7,B8),(B6,B9)));AZ.append(((B7,B9),(B7,B8),(B6,B9)))
	DT=M.K_RAD_B1A/e;DU=e/M.K_RAD_B1A;DV=M.K_RAD_B1A/f;DW=f/M.K_RAD_B1A;DX=M.K_RAD_B1B/e;DY=e/M.K_RAD_B1B;DZ=M.K_RAD_B1B/f;Da=f/M.K_RAD_B1B;Aa=AY*len(AZ);Bz=[_A]*5;B_=[_A]*5;C0=BK.Random(20261129);Ab=C0.random;Db=_C/AY
	for Dc in range(AY):
		Dd=Dc/AY
		for(De,C1,C2)in AZ:
			BA,BB=De;Df,Dg=C1[0]-BA,C1[1]-BB;Dh,Di=C2[0]-BA,C2[1]-BB;i=[];C3=[];C4=[];C5=[];C6=[]
			for R in range(AC):
				P=L*(Dd+Db*Ab())**(_C/3.);AD=Ab();AE=Ab()
				if AD+AE>_C:AD=_C-AD;AE=_C-AE
				S=BA+AD*Df+AE*Dh;T=BB+AD*Dg+AE*Di
				if S+T>_C:S=_C-S;T=_C-T
				x=_C-S-T;C7=P*(DB*S+DC*T+DD*x);C8=P*(DE*S+DF*T+DG*x);C9=P*(DH*S+DI*T+DJ*x);CA=P*(DK*S+DL*T+DM*x);CB=P*(DN*S+DO*T+DP*x);CC=P*(DQ*S+DR*T+DS*x);CD=C7,C8,C9,CA,CB,CC;AP=(C7<0)|(C8<0)<<1|(C9<0)<<2|(CA<0)<<3|(CB<0)<<4|(CC<0)<<5;CE=L if _C-P>L else _C-P;Dj,Dk,Dl=Bw(CD,AP,CE,D9,DT,DU,DV,DW,_E);Dm,Dn,R=Bw(CD,AP,CE,DA,DX,DY,DZ,Da,_D);i.append(Dj);C3.append(Dk);C4.append(Dl);C5.append(Dm);C6.append(Dn)
			for(CF,CG)in enumerate((i,C3,C4,C5,C6)):CH=sum(CG)/AC;Bz[CF]+=CH;B_[CF]+=sum((A-CH)**2 for A in CG)/(AC-1)/AC
	y=[Bz[A]/Aa for A in range(5)];z=[p.sqrt(B_[A])/Aa for A in range(5)];U=[y[A]+3.78*z[A]for A in range(5)];CI,CJ,R,R,R,Do=M.build_exact_int_geom(AU);Ac=Bm[_F];BC,CK,BD,Dp=Ac['wa'],Ac['wb'],Ac['ra0'],Ac['rb0_ga'];AF=BC*int(round(BD*BD))*Do;Dq=AU['GA'];l=[[_A]*6 for A in range(6)]
	for G in range(6):
		for Q in range(G+1):CL=Dq[G][Q]-sum(l[G][A]*l[Q][A]for A in range(Q));l[G][Q]=p.sqrt(CL)if G==Q else CL/l[Q][Q]
	AG=[[_A]*6 for A in range(6)]
	for G in range(6):
		AG[G][G]=_C/l[G][G]
		for Q in range(G):AG[G][Q]=-sum(l[G][A]*AG[A][Q]for A in range(Q,G))/l[G][G]
	Dr=[[A for A in B3 if A[2]==B]for B in range(3)];Ds=[[A for A in B4 if A[2]==B]for B in range(3)];Dt=[(AX(3,A),AX(5,A))for A in range(3)];A0=p.sumprod;Ad=lambda mat,v:v[0]*A0(mat[0],v)+v[1]*A0(mat[1],v)+v[2]*A0(mat[2],v)+v[3]*A0(mat[3],v)+v[4]*A0(mat[4],v)+v[5]*A0(mat[5],v)
	def CM(v):A=[sum(v[B]*AV[A][B][0]for B in range(6))**2+sum(v[B]*AV[A][B][1]for B in range(6))**2 for A in range(3)];B=A[0]+A[1]+A[2];return A[0]/B,A[1]/B,A[2]/B
	def Du(eb,sc_by_c):
		A=eb;E=0 if A[0]>=A[1]and A[0]>=A[2]else 1 if A[1]>=A[2]else 2;C,D=Dt[E];F=J[C][0]*A[0]+J[C][1]*A[1]+J[C][2]*A[2];G=J[D][0]*A[0]+J[D][1]*A[1]+J[D][2]*A[2]
		for B in sc_by_c[E]:
			if B[3]-1e-12<=F<=B[4]+1e-12 and B[5]-1e-12<=G<=B[6]+1e-12:return B[1]
	A1=A2=A3=Ae=0;Dv=C0.gauss
	while Ae<2000:
		BE=[Dv(0,1)for A in range(12)];CN=Ab()**(_C/12.)/p.sqrt(sum(A*A for A in BE));Af=[int(round(sum(AG[B][A]*BE[B]*CN*BD for B in range(A,6))))for A in range(6)];s=[int(round(sum(AG[B][A]*BE[6+B]*CN*Dp for B in range(A,6))))for A in range(6)]
		if not any(Af)or not any(s):continue
		BF=BC*Ad(CI,Af);BG=CK*Ad(CI,s)
		if BF+BG>AF or 20*BF>17*AF or 20*BG>17*AF:continue
		if any(BC*Ad(CJ[A],Af)+CK*Ad(CJ[A],s)<0 for A in range(6)):continue
		Ae+=1;P=BF/AF;AH=BG/AF;BH=CM(Af);AL=CM(s);Dw=[J[A][0]*BH[0]+J[A][1]*BH[1]+J[A][2]*BH[2]for A in range(6)]
		for(A4,Dx,g)in((o,Dr,M.K_RAD_B1A),('2',Ds,M.K_RAD_B1B)):
			CO=Du(AL,Dx)
			if CO is _B:
				if A4==o:A1+=1;A3+=1
				else:A2+=1
				continue
			Y=_A;m=min(L,_C-P);CP=_E
			for A in range(6):
				BI=P*Dw[A];Ag=CO[A]
				if BI<_A:
					if Ag<=_A:CP=_D;break
					CQ=-BI/Ag
					if CQ>Y:Y=CQ
				elif Ag<_A:
					CR=BI/-Ag
					if CR<m:m=CR
			if not CP or Y>m:
				if A4==o:A1+=1;A3+=1
				else:A2+=1
				continue
			if AH<=F:
				CS=min(F,Bu(min(F,m)*g/e)*(e/g));Dy=_A if Y<=_A else Bv(Y*g/e)*(e/g)
				if not(Y<=F and Dy-1e-12<=AH<=CS+1e-12):
					if A4==o:A1+=1;A3+=1
					else:A2+=1
			else:
				CT=min(L,F+Bu((min(L,m)-F)*g/f)*(f/g));Dz=F if Y<=F else F+Bv((Y-F)*g/f)*(f/g)
				if not(m>F and Dz-1e-12<=AH<=CT+1e-12):
					if A4==o:A1+=1;A3+=1
					else:A2+=1
	A5=(Cd-1)/h;CU=(Cg-1)/h;CV=(Ck-1)/128.;D_=U[0]<=M.S_B1A_SEC and U[1]<=M.RUNS_B1A_SEC and U[2]<=M.S_SC_SEC and U[3]<=M.S_B1B_SEC and U[4]<=M.RUNS_B1B_SEC;E0=N==0 and BS and A5<=4.266 and A5+CU<=M.C_LIST_B1 and A5+M.B2_PREFIX_MULT*BT<=M.C_LIST_B2 and CV*2.<=1.035 and Bd<=M.C_B1_ROW_RUN and B5==Ah.N_SEC==M.N_SEC_B1A and Bq==M.N_SEC_B1B and Bo==B1(B2)and Bp==B1(B2)and Ah.SEC_PAD==1+B5*128 and D_ and Ae==2000 and A1==0 and A2==0 and A3==0;return E(ok=E0,errs=N,list_p1_ir=C(A5,4),list_b1_total_ir=C(A5+CU,4),list_b2_rates=Ch,list_b2_total_ir=C(A5+M.B2_PREFIX_MULT*BT,4),list_b2_e2e_consumer_ok=BS,bcast_ir_per_16b=C(CV*2.,5),b1_row_sec_ir=C(Bd,4),b1_row_sec_e2e_ok=Bc,inv64_odd_ops=len(Be),inv64_odd_x3_hex=hex(Ar),inv64_odd_errs=Aq,ntt_s0_emu_errs=t,ebody_ops=len(Au),delta2_12x12_sectors=B5,delta2_2x2_sectors=Bq,delta2_areas_exact=[a(Bo),a(Bp)],mc_samples=Aa*AC,mc_strata=Aa,mc_z=3.78,mc_s_b1a=E(mean=C(y[0],5),se=C(z[0],5),ub=C(U[0],5),cap=M.S_B1A_SEC),mc_runs_b1a=E(mean=C(y[1],3),se=C(z[1],3),ub=C(U[1],3),cap=M.RUNS_B1A_SEC),mc_s_sc=E(mean=C(y[2],5),se=C(z[2],5),ub=C(U[2],5),cap=M.S_SC_SEC),mc_s_b1b=E(mean=C(y[3],5),se=C(z[3],5),ub=C(U[3],5),cap=M.S_B1B_SEC),mc_runs_b1b=E(mean=C(y[4],3),se=C(z[4],3),ub=C(U[4],3),cap=M.RUNS_B1B_SEC),jointvor_lattice_pairs=Ae,fn_b1a=A1,fn_b1b=A2,fn_sc=A3)
def main():
	W=time.time();BI=sys.stdin.read().strip()if not sys.stdin.isatty()else'';O=json.loads(BI)if BI else{};H=O.get(s,'default');Q=json.loads((i/Ap).read_text());J=Q['track']
	if H=='filtsim':AQ=N(O.get('log2U',15));Ai=N(O.get('seed',20261120));BJ=V.verify_live_filtsim_z6(log2U=min(y(AQ,10),20),seed=Ai,W_target=M.OP['W'],check_kernel=AQ<=13,texc_abs=O.get('texc'),exc=O.get('exc',.415 if AQ<=17 else M.OP['exc']));T(json.dumps(E(track=J,part=H,checks_ok=BJ[D],all_ok=BJ[D],live_filtsim_z6=BJ,elapsed_s=C(time.time()-W,3))));return
	if H=='ablation':
		AR=M.load_data()[G]
		import stor_bound as _SB
		def Bo(sec=1,lst=1,em7=1,pt=1,lla=1,c47=1,v50=1,v51=1,v52=1,v53=1,v54=1,v55=1,v58=1,v59=1,v60=1,v61=1,v70=1):
			B=M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B1C,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON,M.C_HIT_LO,M.C_SCAN_G8,M.C_B1_ROW,M.C_B1C_ROW,M.PT_FB_EXC,M.OP['p_cut'],M.OP['slack'],DESC.BOOT_2GATE_ON,_SB.Y,M.OP['exc'],M.NC27,M.ALPHA_G_RAW,M.SRT_2STAGE_ON,M.SCAN_OV,M.C_UNIT_5,M.K5_CAP,M.K5_LLA,M.OP['lf'],M.OP['lg'],M.OP['lx2'],M.OP['p_lat'],M.OP['p_mid'],M.OP['W'],M.W_ROW,M.TEXC_REL,M.C_LAT_LLL,M.OP['p_min'],M.SRT_G_KREJ,M.C_SRT_G_LEAF,M.C_LAT_EXC,M.PT_BUILD_IR,DESC.SIEVE_HIT,DESC.SCAN,DESC.ZERO,DESC.IDEAL,DESC.FIX_LLL,DESC.BOUND_LINE8_ON,M.LA_MONT4_IR,M.LA_DENSE_ROW_IR,M.LA_CX_IR,M.C_SCAN_ZERO
			if not sec:M.S_B1A_SEC=1.;M.RUNS_B1A_SEC=1.;M.S_B1B_SEC=1.;M.RUNS_B1B_SEC=1.;M.S_SC_SEC=1.;M.B1_PREF_COV=1.008
			if not lst:M.C_LIST_B1=24.7;M.C_LIST_B1C=24.7;M.C_LIST_B2=40.75
			if not em7:M.C_LAT_EMIT=6.75;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not c47:M.C_HIT_LO=2.828;M.C_SCAN_G8=201./1024.;M.C_LAT_EMIT=5.821;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not v50:M.C_LIST_B1=9.02;M.C_LIST_B1C=9.02;M.C_B1C_ROW=57.;M.C_HIT_LO=1.83;M.C_LAT_APPLY=1.331;M.C_LAT_EMIT=5.681;M.C_LAT_LEAF=7.012;M.PT_FB_EXC=.025;M.OP['p_cut']=40.;_SB.Y=1<<30
			if not v51:M.C_LAT_EMIT=4.629;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY;M.PT_FB_EXC=.028;M.OP['p_cut']=40.;_SB.Y=1<<30
			if not v54:M.ALPHA_G_RAW=-.946;M.SRT_2STAGE_ON=False;M.SCAN_OV=1.05;M.C_LIST_B1C=6.79;M.C_UNIT_5=6.71;M.K5_CAP=8.7;M.K5_LLA=1.25;M.NC27=6.3e-05;M.S_B1A_SEC=.738;M.S_B1B_SEC=.890;M.S_SC_SEC=.718
			if not v53:M.OP['exc']=.72;M.C_LAT_EMIT=3.997;M.C_LAT_LEAF=5.257;M.NC27=6.1e-05;M.PT_FB_EXC=.030
			if not v52:M.C_HIT_LO=1.81;M.C_B1_ROW=49.;M.C_B1C_ROW=33.;M.C_LAT_EMIT=4.370;M.C_LAT_APPLY=1.272;M.C_LAT_LEAF=5.642;M.OP['slack']=112.6;DESC.BOOT_2GATE_ON=False;_SB.Y=1<<30
			if not v55:M.OP['lf']=62.;M.OP['lg']=62.;M.OP['lx2']=62.;M.OP['exc']=.58;M.OP['W']=100;M.W_ROW=100.5;M.TEXC_REL=.000145;M.NC27=1.5e-05;M.K5_CAP=7.8;M.C_LAT_EMIT=4.000;M.C_LAT_LEAF=5.260;M.C_LAT_LLL=2.**32.89
			if not v58:M.OP['p_min']=24;M.OP['slack']=111.;M.SRT_G_KREJ=83.;M.OP['p_lat']=44.5;M.OP['p_mid']=44.5;M.OP['p_cut']=38.;M.C_SRT_G_LEAF=45225.;M.C_LAT_EMIT=4.295;M.C_LAT_LEAF=5.555;M.PT_FB_EXC=.040;M.C_LAT_LLL=2.**33.20;M.C_LAT_EXC=2.**31.2;M.PT_BUILD_IR=2.**31.6;DESC.SIEVE_HIT=20.;DESC.SCAN=2.;DESC.ZERO=.25;DESC.IDEAL=float(1<<26)
			if not v59:M.OP['exc']=.395;M.OP['W']=50;M.W_ROW=50.5;M.TEXC_REL=.000140;M.NC27=6.2e-06;M.K5_CAP=7.95;M.C_LAT_EMIT=4.245;M.C_LAT_LEAF=5.505;M.PT_FB_EXC=.045
			if not v60:M.OP['lf']=64.0;M.OP['exc']=.283;M.OP['W']=19;M.TEXC_REL=4.8e-05;M.NC27=7.0e-06;M.K5_CAP=7.75;M.C_LAT_EMIT=4.367;M.C_LAT_LEAF=5.624;M.PT_FB_EXC=.066;DESC.FIX_LLL=960960331872.
			if not v61:M.OP['lf']=63.75;M.OP['exc']=.268;M.OP['W']=19;M.TEXC_REL=4.8e-05;M.NC27=7.7e-06;M.K5_CAP=7.75;M.C_LAT_EMIT=4.423;M.C_LAT_LEAF=5.680;M.PT_FB_EXC=.077
			if not v70:DESC.BOOT_2GATE_ON=False;DESC.BOUND_LINE8_ON=False;DESC.SIEVE_HIT=5.6;M.LA_MONT4_IR=320.;M.LA_DENSE_ROW_IR=11.*320.;M.LA_CX_IR=48.;M.C_LIST_B1C=2.50;M.SCAN_OV=1.05;M.C_SCAN_ZERO=.4;M.C_LAT_EMIT=4.503;M.C_LAT_LEAF=5.760;M.PT_FB_EXC=.040
			M.PT_ON=AK(pt);_cd=not(v52 and v54 and v58 and v60 and v61 and v70);_ce=not(v55 and v58)
			if _cd:_dc=dict(M._DESC_CACHE);_ac=dict(M.Am);M._DESC_CACHE.clear();M.Am.clear()
			if _ce:_ek=set(Bn._EW_CACHE)
			try:A=M.compute_ledger(track=J,use_db=R,c_tail_z6=480.)
			finally:
				M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B1C,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON,M.C_HIT_LO,M.C_SCAN_G8,M.C_B1_ROW,M.C_B1C_ROW,M.PT_FB_EXC,M.OP['p_cut'],M.OP['slack'],DESC.BOOT_2GATE_ON,_SB.Y,M.OP['exc'],M.NC27,M.ALPHA_G_RAW,M.SRT_2STAGE_ON,M.SCAN_OV,M.C_UNIT_5,M.K5_CAP,M.K5_LLA,M.OP['lf'],M.OP['lg'],M.OP['lx2'],M.OP['p_lat'],M.OP['p_mid'],M.OP['W'],M.W_ROW,M.TEXC_REL,M.C_LAT_LLL,M.OP['p_min'],M.SRT_G_KREJ,M.C_SRT_G_LEAF,M.C_LAT_EXC,M.PT_BUILD_IR,DESC.SIEVE_HIT,DESC.SCAN,DESC.ZERO,DESC.IDEAL,DESC.FIX_LLL,DESC.BOUND_LINE8_ON,M.LA_MONT4_IR,M.LA_DENSE_ROW_IR,M.LA_CX_IR,M.C_SCAN_ZERO=B
				if _cd:M._DESC_CACHE.clear();M._DESC_CACHE.update(_dc);M.Am.clear();M.Am.update(_ac)
				if _ce:
					for _k in list(Bn._EW_CACHE):
						if _k not in _ek:Bn._EW_CACHE.pop(_k,None)
					__import__('gc').collect()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][AL],6),lat_b2=C(A[U][Ar],6),cof=C(A[U]['cof'],6))
		Bp=E(shipped_all_on=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),v70_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0),v61_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1),v60_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1),v59_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1),v58_off=(1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1),v55_off=(1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1),v54_off=(1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1),v53_off=(1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1),v52_off=(1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1),v51_off=(1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1),v50_off=(1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1),C47_RPN_off=(1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1),SECTORS_off=(0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),LISTS_LS64_off=(1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),EMIT7_off=(1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1),PT_off=(1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1))
		X={aa:Bo(*ab)for(aa,ab)in Bp.items()};t=lambda k:X[k][n];p=E(shipped_equals_declared=r(t('shipped_all_on')-z(Q[n]))<=2.5e-09,each_switch_lowers_the_claim_from_all_on=b(t('shipped_all_on')<t(A)for A in X if A!='shipped_all_on'))
		_v12=V.verify_live_bareiss_12d_lll(seed=20261120);_dbk=DESC.verify_descbk_constants(M,a(i/AM),_v12);p['descbk_constants_ok']=_dbk[D];T(json.dumps(E(track=J,part=H,checks_ok=b(p.values()),all_ok=b(p.values()),descbk_constants=_dbk,ablation_checks=p,ablation=X,elapsed_s=C(time.time()-W,3))));return
	if H==At:
		Bq=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Aj={ab:getattr(DESC,ab)for ab in DESC.DESCBK_TYPED}
		def Br(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=J,use_db=R,c_tail_z6=480.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][AL],6),constants_off=list(off))
		A9=O.get('which','a');AT=[A0,Au,'PAIR_off','FIXB_off','OMEGA_off']if A9=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];X={ac:Br(DESC.DESCBK_TYPED if ac==Au else()if ac==A0 else Bq[ac[:-4]])for ac in AT};p=E(shipped_equals_declared=r(X[A0][n]-z(Q[n]))<=2.5e-09,each_item_off_raises_the_claim=b(X[A0][n]<X[A][n]for A in AT if A!=A0 and any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in X[A]['constants_off'])),constants_restored_after_the_states=b(getattr(DESC,A)==Aj[A]for A in Aj));T(json.dumps(E(track=J,part=H,which=A9,checks_ok=b(p.values()),checks=p,states=X,typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=Aj,note='DESCBK layer (DESC.DESCBK_*): all six switch groups (HIT, SCANZERO, IDEAL, PAIR_SETUP, FIX_LLL, OMEGA_BITS; all seven constants) use the values the package proves; descbk_constants_ok checks each against the count or worst case the package computes. States: all_on, all_off (all typed), X_off. Variants (input which): a = all_on, all_off, PAIR_off, FIXB_off, OMEGA_off; b = all_on, IDEAL_off, SCANZERO_off, HIT_off',elapsed_s=C(time.time()-W,3))));return
	if H==A7:
		e=V.verify_swar_sb_u7_and_stageB();I=Bn.verify_v32_all(M,a(i/AM),seed=20261123);K=Aa.verify_v25_upgrades(seed=20261122);V70=FD.verify_v70_la_and_bound_kernels(a(i/'kernels_v58.s'),M,DESC);Bs=N.from_bytes(os.urandom(2),'big')%256;BO=A5.replay([Bs]);f=E(swar_sb_u7_pure_int_and_stageB_ok=e[D]and e['det_occ_bound_ok']and e['p14_zero_gcd_gm_ok']and e[Av]and e['flat_array_zero_dict_build']and e['flat_sbu7_exact_ok']and e['zero_sort_exact_ok']and e['exact_slot_cutoff_M_t']and not e['qa_stored_in_record'],v32_upgrades_ok=I[D]and I['adic3_exact'][D]and I['ntt3_split_proto_errs']==0 and I['ctail_lazy_errs']==0 and I['bfi_b2_errs']==0 and I['delta_b1_errs']==0 and I['u16_range_ok']and I['sf_uses_survivor_upper_ok']and I['scan8_u16_errs']==0 and I['b1_delta_ops_ok']and I['boot_df_tree_ok']and I['srt_g_leaf_ok']and I['mul_kar_sb_ok']and I['v37_ntt_ok']and I['v39_emit8_ok']and I['v40_descent_ok']and I['step1_tab_8192_inv_errs']==0 and I['rho_tail_ok']and I['ret2d_per_prime_errs']==0 and I['ret2d_mc_ok']and I['exact_w2d_ok']and I['ls64_kernels_ok'],v25_upgrades_ok=K[D]and K['b1_e2e'][D]and K['lat_apply_e2e'][D]and K['a0_chord_kta_errs']==0 and K['a0_chord_ai_order_errs']==0 and K['cone3_s35_alg_ok']and K['cone3_bijection_errs']==0 and K['fd_rem0_u40_errs']==0 and K['tbnz14_single_slot_errs']==0 and K['sh17_x4_var_ks_errs']==0 and K['b0_floor_div_nest_errs']==0 and K['row_capacity_guard_errs']==0 and K['dummy_sink_disjoint_ok']and K['init_scan8_readonly_errs']==0 and K['v28_wheel_ok'],v70_la_and_bound_kernels_ok=V70[D],boot_dp_random_lattice_replay_ok=BO[D]);Y=b(f.values());T(json.dumps(E(track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,swar_sb_u7_stageB=e,v32_upgrades=I,v25_upgrades=K,v70_la_and_bound_kernels=V70,boot_dp_replay=BO,elapsed_s=C(time.time()-W,3))))
		if not Y:raise A6(1)
		return
	if H=='pt':
		u=Ao.pt_full(a(i),hb=N(O.get(Aw,0))or 5);T(json.dumps(E(track=J,part=H,checks_ok=u[D],all_ok=u[D],pt=u,elapsed_s=C(time.time()-W,3))))
		if not u[D]:raise A6(1)
		return
	if H=='dag_survivors':DESC.DAG_SURV_X=2.;AU=M.compute_ledger(track=J,use_db=R,c_tail_z6=480.);T(json.dumps(E(track=J,part=H,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(AU[c],6),exp_run=C(AU[S],6),two_dag=C(AU[G]['two_dag'],4),two_logs=C(AU[G]['two_log'],4)),elapsed_s=C(time.time()-W,3))));return
	if H in(AN,Ax):AB=N(O.get('u',-3));AB=AB if a(AB)in AJ.load()else-3;BP=256 if H==AN else AJ.load()[a(AB)]['n'];AC=min(y(N(O.get('j0',0)),0),BP-1);AV=min(y(N(O.get('n',1 if H==AN else 4)),1),4 if H==AN else 40,BP-AC);u=A5.replay(list(Ab(AC,AC+AV)),full=R)if H==AN else AJ.replay(AB,list(Ab(AC,AC+AV)));T(json.dumps(E(track=J,part=H,checks_ok=u[D],replay=u,elapsed_s=C(time.time()-W,3))));return
	if H=='boot_evidence':
		A9=O.get('which','a')
		if A9=='b':
			BQ=A5.rough_med_audit([0],1<<20);T(json.dumps(E(track=J,part=H,which=A9,checks_ok=BQ[D],prod_rough_16_20=BQ,elapsed_s=C(time.time()-W,3))))
			if not BQ[D]:raise A6(1)
			return
		BR=A5.joint_ea_mini_audit(-3,5);BR5=A5.joint_ea_mini_audit(5,5);_so=BR['surv_obs']+BR5['surv_obs'];_sm=BR['surv_mod']+BR5['surv_mod'];_eo=BR['ea_obs']+BR5['ea_obs'];_em=BR['ea_mod']+BR5['ea_mod'];AD=AK(BR[D]and BR5[D]and _so/_sm<=2. and _eo/_em>=.5);T(json.dumps(E(track=J,part=H,which=A9,checks_ok=AD,mini_joint_ea_m3=BR,mini_joint_ea_p5=BR5,pooled=E(surv_obs=_so,surv_mod=C(_sm,2),surv_ratio=C(_so/_sm,4),ea_obs=_eo,ea_mod=C(_em,2),ea_ratio=C(_eo/_em,4),bad_hi_16=BR['bad_hi_16']+BR5['bad_hi_16']),elapsed_s=C(time.time()-W,3))))
		if not AD:raise A6(1)
		return
	if H=='hx':AQ=N(O.get('log2U',13));Ai=N(O.get('seed',1));Bt=N(O.get('m',10));AV=N(O.get('n',8));AE=An.run_hx_1d_kernel_z6(log2U=min(y(AQ,11),13),seed=Ai,m=Bt,n=AV);Z.HT_SEED_BASE=N(O.get(Aw,0))or 5;_v20=Z.verify_v20_lat_b2_and_srt(seed=20261121);_s3a=verify_s3a_c6_and_sectors(a(i/AM));_okh=AK(AE[D]and _v20[D]and _s3a[D]);T(json.dumps(E(track=J,part=H,checks_ok=_okh,all_ok=_okh,hx_z6=AE,v20_lat_b2_and_srt=_v20,s3a_c6_kernels_and_sectors=_s3a,elapsed_s=C(time.time()-W,3))));return
	g=H==Ay;AF=M.verify_tower_algebra_and_crt()if not g else j;k=M.verify_exhaustive_fd(R2=5e1)if not g else j;BS=Aa.verify_nonprim_hnf_witnesses()if not g else j;A4=V.verify_12d_descent_lattices()if g else j
	if g:
		AH=V.verify_c6_pgf_and_hea_campaign();AI=DESC.verify_deg8_dispersion_and_prod_yield(seed=20261120);w=AZ.verify_c6_adaptive_h5_live();BU=V.verify_live_trim_pair();_v40=DESC.verify_v40_descent(M,Bn._count_segs(a(i/AM)));f=E(v40_descent_ok=_v40[D],descent_12d_lattices_24sq_24boot_ok=A4[D]and A4['prenorm_gate_uniform_ok']and A4['all_24_sq_reduced_live_by_bareiss_910']and A4['all_24_boot_bareiss_910_certified']and A4['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=AI[D]and AI['tower_u5_p27631_r27481_deg8_frec_verified']and AI['all_100_above_fb_1024']and AI['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=w[D]and w['strict_k1_zero_retry_protocol']and w['live_k1_zero_retry_ok']and w['live_witnesses_replayed']==3 and w['after_fail_total']==1856 and w['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=AH[D]and AH['exact_ideal_primitivity_checked']and AH['live_4_depth2_2hop_chains_exact']and AH['unified_bareiss_910_used'],live_trim_pair_ok=BU[D]);Y=b(f.values());T(json.dumps(E(track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,descent_12d_lattices=A4,deg8_dispersion_and_prod_yield=AI,c6_adaptive_h5_live=w,c6_pgf_campaign=AH,live_trim_pair=BU,v40_descent=_v40,elapsed_s=C(time.time()-W,3))))
		if not Y:raise A6(1)
		return
	Bu=V.verify_trim_pairs();q=AZ.verify_h3_scaling_and_nu_h();BT=V.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);AW=V.verify_live_genuine_c6_relation_filter(seed=20261120);Ak=AZ.verify_split_crt_norms_and_mp_rt(seed=20261120);_fl=V.verify_live_filtsim_ladder(seed=20261120);AE=An.run_hx_1d_kernel_z6(log2U=11,seed=1,m=10,n=8);_v12=V.verify_live_bareiss_12d_lll(seed=20261120);_z6=DESC.verify_live_z6_la_kernels(seed=20261120);_m5=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120);Z.HT_SEED_BASE=N(O.get(Aw,0))or 1+N.from_bytes(os.urandom(2),'big')%16;B=Z.verify_ht_256orb(k_live=4);Al=Ao.pt_light(a(i));BV=Aa.verify_ht_pool(B);Bv=A5.alpha16();BW=AJ.stats();Bw=E(status=A1,how_to_run={s:Ax,'u':5,'j0':0,'n':40},note='regenerates stored miniature lattices j0..j0+n-1 of tower u (-3 or 5) from scratch and compares them with the stored records');A=M.compute_ledger(track=J,use_db=R,c_tail_z6=480.);EwDef=Bn.verify_exact_w2d_default(M);LsDef=Bn.verify_ls64_kernels(a(i/AM),full=False);V70Def=FD.verify_v70_la_and_bound_kernels(a(i/'kernels_v58.s'),M,DESC);S3aRes=E(status=A1,how_to_run={s:'hx'});BX=DESC.verify_cells_theta(M.load_data()[G]);BY=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);x=M.load_data()['pool_quad'];Bx=x['bins'];By=x['nonprim_bins'];Bz=sum(A[2]for A in Bx)==x[Az]and sum(A[1]for A in By)==x[A_]and x['n_in']==2000000 and x[Az]+x[A_]==2000000 and BS[D];BZ={};Ba=R
	for(Bb,Bc)in Q[m].items():Bd=A[m][Bb];AD=Bd<=z(Bc)+1e-12;BZ[Bb]=E(computed=C(Bd,9),declared=Bc,ok=AD);Ba&=AD
	live_z6_ok=_z6['barrett_5limb_exact_ok']and _z6['z6_3bucket_2coord_row_ok']and _z6['unit4_v4_expand_ok']and _z6['unit4_8vec_u64_idx_43b_ok']and _z6['gen1_sign_split_42op_ok']and LsDef['v54_kernels'][D]and LsDef['v54_kernels']['z6_spmv_ls64_ir']<=M.C_UNIT_5 and LsDef['v54_kernels']['z6_spmv_row_tail_wc_ir']<=M.OP['c_tail_z6'];_z6.update(ok=live_z6_ok,z6_spmv_ls64_ok=LsDef['v54_kernels'][D],z6_spmv_ls64_ir=LsDef['v54_kernels']['z6_spmv_ls64_ir'],z6_spmv_ls64_row_tail_wc_ir=LsDef['v54_kernels']['z6_spmv_row_tail_wc_ir'],c_tail_budget_ir=M.OP['c_tail_z6']);B_=_fl[D]and A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28']['n']>=4 and _fl[A8][B0]>A[P][Ad][B0]and _fl[A8]['N_l_U']>A[P][Ad]['N_l_U']and _fl['u14'][B1]<_fl[A8][B1]and A[P]['filtsim_cur28']['k5_exp_max']<M.K5_CAP and _fl[A8]['tab_r']<M.TAB_R_CAP;Am,C0=Z.fp_prices_from_kernels(a(i/AM));Be=E(counted_k0_to_k10=Am,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=b(0<=Am[k]<=Z.FP_CL[k]for k in Ab(11))and Z.FP_CL[11]>=y(Am[2:]));Bf=Z.wheel_prices_from_kernels(a(i/AM));Bg=E(counted=Bf,charged=Z.WHEEL_OPS,match=b(0<=Bf[k]<=Z.WHEEL_OPS[k]for k in Z.WHEEL_OPS));_db=DESC.verify_descbk_constants(M,a(i/AM),_v12);f=E(fp_node_prices_counted_from_kernels_ok=Be['match']and Al['prices'][D],wheel_prices_counted_from_kernels_ok=Bg['match'],algebra_sigma_w_and_crt_ok=AF[D]and AF['ntt3_shoup_butterfly_ok']and AF['ntt3_garner_crt_ok']and AF['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=k[D]and k[Av]and k['sigma_inv_exact']and k['max_order_dedekind_ok']and k['exact_frac_enum_ok']and k['certified_interval_ok']and k['global_hexagon_proof_ok']and k['unit_index1_proved'],lattice_b2_ht256_ok=B[D]and B['prod_256orb_exact_rejection_ht']and B['prod_256orb_uniform_random_root_choice']and B['prod_256orb_count']in(128,256) and B['prod_256orb_pt_fallback_orbits']==0,h3_scaling_and_nu_h_ok=q[D]and q['fixed_instance_deterministic_h3']and q['zero_loss_filtsim_ok']and q['all4_monotone_20_27']and q['hist_v4_exact_ok']and q['fg_dens_ok']and q['u_ram_all_lt_2p30'],trim_pairs_ok=Bu[D]and Bu['hi_scale_exc0120_ok'],live_pool_hnf_subsample_ok=BT[D],live_genuine_c6_rel_filter_ok=AW[D]and AW[Ae]==0 and AW[B2]==0,split_crt_norms_and_mp_rt_ok=Ak[D]and Ak['chained_1pass_b2_errs']==0,unplanted_5sm_bw_dlp_and_schur_ok=AE[D]and AE['preconditioned_fallback'][D],live_bareiss_12d_lll_limb_ok=_v12[D]and _v12['inductive_sr_inv_ok']and _v12['input_uniform_wc_proved']and _v12['pair_setup_p59_proved']and _v12['lat_b2_p61_proved']and _v12['lat_b2_p64_proved'],live_z6_la_5limb_barrett_ok=live_z6_ok,live_mont5_cios_and_suyama12_ecm_ok=_m5[D]and _m5['mont2_32_exact_ok']and _m5['mont5_32_exact_ok']and _m5['lehmer32_exact_ok']and _m5['all_L_5_100_below_budget']and _m5['ecm_1rung_t2_ok'],descbk_constants_ok=_db[D],pool_all_active_200k_ok=Bz,filtsim_9scale_ladder_ok=B_,live_filtsim_z6_and_wmid_ok=_fl[D]and _fl['dim_monotonic_12_to_13']and _fl['w_mid_monotone_to_zero_ok']and _fl['w_mid_prod_per_side_zero'],live_64row_pure_k1_boole_wald_dag_ok=A[G][D]and A[G]['nodes']==64 and A[G]['mode']=='pure_k1_boole_wald_iid_dp_boot'and A[G]['p0_floor']==.001 and A[G][Aq]<=.56 and A[G]['e_runs_per_log']<=2.5 and A[G]['mu_min']>=2000 and A[G]['p0_max']<=.001 and A[G]['p_node_abort']==.0 and A[G]['p_repeat_loss']==.0 and A[G]['p_descent_fail']==.0 and A[G]['desc_cap_log2']==112.,rows_ok=Ba,exp_run_ok=A[S]<=z(Q[S])and l.log2(sum(2.**z(v)for v in Q[m].values()))<=z(Q[S])and l.log2(1.+(A[AO]/(1<<64))*(2.**z(Q[S])))<=z(Q[n]),success_ok=A[B3]>=z(Q[B4]),gate_K_ok=A[AO]==Q['gate_K']and A['gate_passes']and A['gate_prev_fails'],claim_ok=A[c]<=z(Q[n])and N(A[Af])<=N(Q[Af]),ram_ok=A[F][B5]<=98.00 and A[F][B5]<1e2 and A[F]['peak_global_ram_cap_log2']<=98.00 and A[F][d][D]and A[F]['n_sc_nodes_exp']==47 and A[F]['cs_blocks_max']<1<<26 and A[B6]['storage_cap_abort']==.0 and A[F][B7]<=63.95 and A[F][B8]<64. and A[F][B9]<=52.25 and A[F]['score_arena_log2']<64. and A[F][BA]<=61.20 and A[F][BB]<=56.30 and A[F][d][Ah]['bcoord_node_lt_2_64'] and A[P][BC]<=63.42 and A[P]['fits_1own']and A[G][BD]<=60.47 and r(A[G][BD]-C(l.log2(M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[G][Ag]<=63.47 and r(A[G][Ag]-C(l.log2(8.*M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[F][d][Ah]['stageb_g_fits_ok']and A[F][d][Ah]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==8 and A[F][d]['f_node_L']==51 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP['p_min'],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.OP['lf'],M.KH_F_CAP)/64.)and A[F][d][BF]<=63.95 and A[F][d][Ah]['machine_lt_2_100']and y(A[F][B7],A[F][B8],A[F][B9],A[F][d][BF],A[F][BA],A[F][BB],A[P][BC],A[G][Ag])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool']['frac_reg'])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<47.,manifest_subbounds_ok=A[F]['log2_V']<=90.9000 and 448.0<=A[F]['Ra']<=452.0 and A[F]['Rb_GA']<=605.0 and A[U]['rep_lo']<=1.250 and A[U]['occ_sb']==0. and A[U]['hi_ap']==0. and A[U][Ar]<=3.350 and A[U][As]<=.1950 and A[U]['scan_zero']<=.230 and A[U]['cof']<=.600 and A[U]['total']<=5.600,peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<M.OP['exc']);L=A[G];AX=E(A[m]);AX[AL]=L['boot_two_log_if_charge4'];L['claim_if_boot_charge_4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AX.values()))),6);AX[AL]=L['boot_two_log_if_survivors_x4'];L['claim_if_boot_survivors_x4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AX.values()))),6);f.update(pt_light_ok=Al[D],ht_pool_replay_and_pooled_bound_ok=BV[D],cells_exact_ok=BX[D],boot_gate_knapsack_ok=BY[D],boot_kept_rule_ledger_ok=L['boot_dp_lattices']==256 and L['boot_charge']==2. and L['boot_dp_surv_monotone']and L['boot_dp_pair_loss']<.001 and L['boot_dp_first_moment_factor']-3.*L['boot_dp_first_moment_factor_se']>=o and L['boot_dp_first_moment_exact_nl']-3.*L['boot_dp_first_moment_exact_nl_se']>=o and L['boot_dp_surv_exact_nl']+3.*L['boot_dp_surv_exact_nl_se']<=2. and L['boot_dp_surv_exact_nl']+3.*L['boot_dp_surv_exact_nl_se']<=L[BG]/2. and L[BG]>=o,boot_mini_ratios_above_charge_ok=b(A['exhaustive']and A['tower_ok']and b(A['first_moment_ci95'][0]>=.5 and A['lattice_ci95'][0]>=.5 for A in A['by_L'].values())for A in BW.values()));f.update(exact_w2d_default_ok=EwDef[D],ls64_default_ok=LsDef[D],v70_la_and_bound_kernels_ok=V70Def[D],boot_2gate_and_rouche_ok=L['boot_2gate_on']and L['boot_2gate_mono']and _v12['boot_48d_wc']['rouche_h_ok']and _v12['boot_48d_wc']['rouche_f_ok']and _v12['boot_48d_wc']['sylvester_48_exact_ok']and _v12['boot_48d_wc']['amgm_crt_exact_ok']);Y=b(f.values());AY=E(pt_light=Al,ht_pool=BV,exact_w2d_default=EwDef,ls64_default=LsDef,v70_la_and_bound_kernels=V70Def,s3a_c6_kernels_and_sectors=S3aRes,descent_cells_theta=BX,boot_gate_knapsack=BY,boot_dp_replay=E(status=A1,how_to_run={s:A7},note=AP),boot_dp_small_primes=Bv,boot_mini_replay=Bw,boot_mini_stats=BW,track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,algebra=AF,exhaustive_fd=k,swar_sb_u7_stageB=E(status=A1,how_to_run={s:A7},note=AP),v20_lat_b2_and_srt=B,fp_kernel_prices=Be,wheel_kernel_prices=Bg,v25_upgrades=E(status=A1,how_to_run={s:A7},note=AP),v32_upgrades=E(status=A1,how_to_run={s:A7},note=AP),live_pool_hnf_subsample=BT,live_genuine_c6_rel_filter=AW,live_bareiss_12d_lll=_v12,live_mont5_cios_and_suyama12_ecm=_m5,live_z6_la_kernels=_z6,descbk=_db,nonprim_hnf_witnesses=BS,diagnostics_part=E(status=A1,checks=['descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],how_to_run={s:Ay},note='H5 scoped diagnostics (ADAPTIVE.md section 2) are not run in the default run (time limit); run them with part diagnostics'),h3_scaling_and_nu_h=q,split_crt_norms_and_mp_rt=Ak,live_filtsim_z6=_fl,hx_unplanted_5sm_bw=AE,ledger=E(rows=BZ,exp_run=C(A[S],9),exp_run_decl=Q[S],success=C(A[B3],8),success_decl=Q[B4],gate_K=A[AO],claim=C(A[c],9),claim_decl=Q[n],score_numerator=Q[Af],fail_terms=A[B6]),geometry=A[F],per_cell=A[U],la=A[P],descent=A[G])
	if H in(BH,'full'):Bi=M.compute_ledger(track=J,use_db=False);Bj=M.compute_ledger(track=J,use_db=R,strict_per_owner=R,swar_probe=1e1);Bk=M.compute_ledger(track=J,use_db=R,strict_per_owner=False);Bl=M.compute_ledger(track=J,use_db=R,cap_scale=.8);Bm=M.compute_ledger(track=J,use_db=R,srt_g_cap=.3);AY[BH]=E(plain_dickman_rho=E(exp_run=C(Bi[S],6),claim=C(Bi[c],6)),conservative_lat_b2_plus10=E(exp_run=C(Bj[S],6),claim=C(Bj[c],6)),conservative_srt_030_cap=E(exp_run=C(Bm[S],6),claim=C(Bm[c],6)),flat_shared_arena_ref=E(exp_run=C(Bk[S],6),claim=C(Bk[c],6)),de_bruijn_tighter_cap=E(exp_run=C(Bl[S],6),claim=C(Bl[c],6)))
	AY['elapsed_s']=C(time.time()-W,3);T(json.dumps(AY))
	if not Y:raise A6(1)
if __name__=='__main__':main()
