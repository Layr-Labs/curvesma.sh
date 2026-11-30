_F='pool_quad'
_E=True
_D=False
_C=1.
_B=None
_A=.0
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
o=_C
n='claim'
m='rows'
j=_B
d='stor_bound'
c='claim_exact'
b=all
a=str
U='per_cell'
T=print
S='exp_run'
R=_E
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
import model_bn254_v6 as M,verify_bn254_v6 as V,descent_bn254_v6 as DESC,hx_z6 as An,c6_adaptive as AZ,v20_lat_b2 as Z,v25_verify as Aa,boot_dp as A5,boot_mini as AJ,v32_verify as Bn,pt_verify as Ao,os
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
			elif C=='csel':Y=A[3];l=L==1 if Y==p else L==0 if Y==q else S==1 if Y==r else S==0;M(A[0],E(A[1])if l else E(A[2]))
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
	q=BK.Random(20261129);N=0;AJ=1009;BN=373;BO=17;h=128;CY,CZ=Z(V,'list_p1');Ca,Cb=Z(V,'list_b1_p2');r,A6,BP,Cc=65536,131072,196608,1048576;I={};R,I,Cd=W(CY,CZ,{7:r+8*BO,12:8*AJ,13:A6,14:A6+8*h,20:8*BN,21:r+8*AJ,22:1},I);Ai=[];Aj={};A7=BO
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
	for Co in('b1_copy','b1_flush',BJ):AP=re.search(f"//@seg {Co}\\n(.*?)//@end",BM,re.S);Cp={int(A)for A in re.findall('\\b[xw](\\d+)\\b',AP.group(1))};Ba&=Cp.isdisjoint({19,21,22,23,24})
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
	N+=t;Au,C_=Z(V,'emit9_step1');N+=len(Au)!=7;Av,AT,Bg,Bh,Aw,Bi,Ax=1048576,2097152,2162688,2228224,3145728,4194304,1<<48;O={}
	for u in range(8):O[Aw+8*u]=Bi+u*65536+64
	Bj=[(1,AT),(2,AT),(3,AT),(1,AT),(0,AT)]
	for(A,(Ay,Az))in enumerate(Bj):O[Av+8*A]=Aw+8*Ay
	A_=[11,22,0,44,55]
	for A in range(5):O[AT+8*A]=Ax+A_[A]
	B0={1:8,2:Av,5:AT,26:8,27:8};Bk={A:[]for A in range(8)}
	for A in range(5):Ay,Az=Bj[A];D0=O[Az+8*A];Bk[Ay].append(D0);B0,O,D1=W(Au,C_,{1:8,2:B0[2],5:B0[5],26:8,27:8},O);N+=D1!=7
	for u in range(8):Bl=Bi+u*65536+64;D2=(O[Aw+8*u]-Bl)//8;N+=[O[Bl+8*A]for A in range(D2)]!=Bk[u]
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
	D4=[K(A,100)for A in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)];D5=[K(-15,100)];B3,Bo=Bn(D4);B4,Bp=Bn(D5);B5=len(B3);Bq=len(B4);L,F=M.QA_MAX,.455;e,f,D6=F,L-F,F**3;Br=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;Bs=_C/(.15**3+3./L**3*(Br(L)-Br(.15)));D7=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B3];D8=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B4]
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
				J=D*D*D;O+=1;M+=K*J
				if sc:R=_Z if B<=_Z else _i(B*i0)*d0;N+=K*(J-R*R*R)
			if C>_F:
				if C>=_L:G=_L
				else:I=(C-_F)*i1;E=_i(I);G=_F+(E+1 if I>E else E)*d1;G=_L if G>_L else G
				J=G*G*G;O+=1;M+=K*(J-_D)
				if sc:S=_F if B<=_F else _F+_i((B-_F)*i1)*d1;N+=K*(J-S*S*S)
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
				if not(Y<=F and AH<=CS+1e-12):
					if A4==o:A1+=1
					else:A2+=1
				if A4==o and not(Y<=F and Dy-1e-12<=AH<=CS+1e-12):A3+=1
			else:
				CT=min(L,F+Bu((min(L,m)-F)*g/f)*(f/g));Dz=F if Y<=F else F+Bv((Y-F)*g/f)*(f/g)
				if not(m>F and AH<=CT+1e-12):
					if A4==o:A1+=1
					else:A2+=1
				if A4==o and not(m>F and Dz-1e-12<=AH<=CT+1e-12):A3+=1
	A5=(Cd-1)/h;CU=(Cg-1)/h;CV=(Ck-1)/128.;D_=U[0]<=M.S_B1A_SEC and U[1]<=M.RUNS_B1A_SEC and U[2]<=M.S_SC_SEC and U[3]<=M.S_B1B_SEC and U[4]<=M.RUNS_B1B_SEC;E0=N==0 and BS and A5<=5.3126 and A5+CU<=M.C_LIST_B1 and A5+M.B2_PREFIX_MULT*BT<=M.C_LIST_B2 and CV*2.<=1.035 and Bd<=M.C_B1_ROW_RUN and B5==Ah.N_SEC==M.N_SEC_B1A and Bq==M.N_SEC_B1B and Bo==B1(B2)and Bp==B1(B2)and Ah.SEC_PAD==1+B5*128 and D_ and Ae==2000 and A1==0 and A2==0 and A3==0;return E(ok=E0,errs=N,list_p1_ir=C(A5,4),list_b1_total_ir=C(A5+CU,4),list_b2_rates=Ch,list_b2_total_ir=C(A5+M.B2_PREFIX_MULT*BT,4),list_b2_e2e_consumer_ok=BS,bcast_ir_per_16b=C(CV*2.,5),b1_row_sec_ir=C(Bd,4),b1_row_sec_e2e_ok=Bc,inv64_odd_ops=len(Be),inv64_odd_x3_hex=hex(Ar),inv64_odd_errs=Aq,ntt_s0_emu_errs=t,ebody_ops=len(Au),delta2_12x12_sectors=B5,delta2_2x2_sectors=Bq,delta2_areas_exact=[a(Bo),a(Bp)],mc_samples=Aa*AC,mc_strata=Aa,mc_z=3.78,mc_s_b1a=E(mean=C(y[0],5),se=C(z[0],5),ub=C(U[0],5),cap=M.S_B1A_SEC),mc_runs_b1a=E(mean=C(y[1],3),se=C(z[1],3),ub=C(U[1],3),cap=M.RUNS_B1A_SEC),mc_s_sc=E(mean=C(y[2],5),se=C(z[2],5),ub=C(U[2],5),cap=M.S_SC_SEC),mc_s_b1b=E(mean=C(y[3],5),se=C(z[3],5),ub=C(U[3],5),cap=M.S_B1B_SEC),mc_runs_b1b=E(mean=C(y[4],3),se=C(z[4],3),ub=C(U[4],3),cap=M.RUNS_B1B_SEC),jointvor_lattice_pairs=Ae,fn_b1a=A1,fn_b1b=A2,fn_sc=A3)
def main():
	Bk='boot_dp_surv_exact_nl_se';Bj='boot_dp_surv_exact_nl';Bi='boot_charge';AY='shipped_all_on';W=time.time();Ac=sys.stdin.read().strip()if not sys.stdin.isatty()else'';O=json.loads(Ac)if Ac else{};H=O.get(s,'default');Q=json.loads((i/Ap).read_text());J=Q['track']
	if H=='filtsim':
		AS=N(O.get('seed',20261120))
		if'log2U'not in O:g=V.verify_live_filtsim_ladder(seed=AS);BL=V.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);AI=V.verify_live_genuine_c6_relation_filter(seed=AS);p=AZ.verify_h3_scaling_and_nu_h();AV=AZ.verify_split_crt_norms_and_mp_rt(seed=AS);BM=V.verify_live_trim_pair(seed=AS);okf=g[D]and g['u12'][Ae]==0 and g['u12'][B2]==0 and g[A8][Ae]==0 and BL[D]and AI[D]and AI[Ae]==0 and AI[B2]==0 and p[D]and p['fixed_instance_deterministic_h3']and p['zero_loss_filtsim_ok']and p['all4_monotone_20_27']and p['hist_v4_exact_ok']and p['fg_dens_ok']and p['u_ram_all_lt_2p30']and AV[D]and AV['chained_1pass_b2_errs']==0 and BM[D];T(json.dumps(E(track=J,part=H,checks_ok=okf,all_ok=okf,live_filtsim_z6=g,live_pool_hnf_subsample=BL,live_genuine_c6_rel_filter=AI,h3_scaling_and_nu_h=p,split_crt_norms_and_mp_rt=AV,live_trim_pair=BM,elapsed_s=C(time.time()-W,3))));return
		AF=N(O['log2U']);Ai=V.verify_live_filtsim_z6(log2U=min(y(AF,10),17),seed=AS,W_target=100,check_kernel=AF<=13,texc_abs=O.get('texc'));T(json.dumps(E(track=J,part=H,checks_ok=Ai[D],live_filtsim_z6=Ai,elapsed_s=C(time.time()-W,3))));return
	if H=='ablation':
		Bz=M.load_data()[G]
		def Bl(sec=1,lst=1,em7=1,pt=1,lla=1,c47=1,v49=1,v50=1):
			B=M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON,M.C_HIT_LO,M.C_B1C_ROW,M.C_SCAN_G8,M.NC27,M.PT_FB_EXC
			if not sec:M.S_B1A_SEC=_C;M.RUNS_B1A_SEC=_C;M.S_B1B_SEC=_C;M.RUNS_B1B_SEC=_C;M.S_SC_SEC=_C;M.B1_PREF_COV=1.008
			if not lst:M.C_LIST_B1=24.7;M.C_LIST_B2=40.75
			if not em7:M.C_LAT_EMIT=6.75;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not c47:M.C_HIT_LO=2.828;M.C_SCAN_G8=201./1024.;M.C_LAT_EMIT=5.821;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not v49:M.C_LIST_B1=9.02;M.C_B1C_ROW=57.;M.C_HIT_LO=1.83;M.C_LAT_APPLY=1.331;M.C_LAT_EMIT=5.681;M.C_LAT_LEAF=7.012;M.NC27=6.1e-05;DESC.BA=2.;DESC.D2=2.
			if not v50:M.C_LAT_EMIT=5.693;M.C_LAT_APPLY=1.29;M.C_LAT_LEAF=6.983;M.PT_FB_EXC=.025
			M.PT_ON=AK(pt);M.LLA_ON=AK(lla);M._DESC_CACHE.clear();M.Am.clear()
			try:A=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.)
			finally:M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON,M.C_HIT_LO,M.C_B1C_ROW,M.C_SCAN_G8,M.NC27,M.PT_FB_EXC=B;M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][AL],6),lat_b2=C(A[U][Ar],6),cof=C(A[U]['cof'],6))
		Bm=E(shipped_all_on=(1,1,1,1,1,1,1,1),V50_stack_off=(1,1,1,1,1,1,1,0),V49_stack_off=(1,1,1,1,1,1,0,1),C47_RPN_off=(1,1,1,1,1,0,1,1),SECTORS_off=(0,1,1,1,1,1,1,1),LISTS_LS64_off=(1,0,1,1,1,1,1,1),EMIT7_off=(1,1,0,1,1,1,1,1),PT_off=(1,1,1,0,1,1,1,1),L_LA_off=(1,1,1,1,0,1,1,1));h={A:Bl(*B)for(A,B)in Bm.items()};AT=lambda k:h[k][n];A2=E(shipped_equals_declared=r(AT(AY)-z(Q[n]))<=1.5e-09,each_switch_lowers_the_claim_from_all_on=b(AT(AY)<AT(A)for A in h if A!=AY));T(json.dumps(E(track=J,part=H,checks_ok=b(A2.values()),ablation_checks=A2,ablation=h,elapsed_s=C(time.time()-W,3))));return
	if H==At:
		Bo=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));AU={A:getattr(DESC,A)for A in DESC.DESCBK_TYPED}
		def Bp(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][AL],6),constants_off=list(off))
		Aj=O.get('which','a');Ak=[A0,Au,'PAIR_off','FIXB_off','OMEGA_off']if Aj=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];h={A:Bp(DESC.DESCBK_TYPED if A==Au else()if A==A0 else Bo[A[:-4]])for A in Ak};A2=E(shipped_equals_declared=r(h[A0][n]-z(Q[n]))<=1.5e-09,each_item_off_raises_the_claim=b(h[A0][n]<h[A][n]for A in Ak if A!=A0 and any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in h[A]['constants_off'])),constants_restored_after_the_states=b(getattr(DESC,A)==AU[A]for A in AU));t=V.verify_live_bareiss_12d_lll(seed=20261120);Bc=DESC.verify_descbk_constants(M,a(i/AM),t);AC=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120);w=DESC.verify_live_z6_la_kernels(seed=20261120);A2.update(descbk_constants_ok=Bc[D],live_bareiss_12d_lll_limb_ok=t[D]and t['inductive_sr_inv_ok']and t['input_uniform_wc_proved']and t['pair_setup_p59_proved']and t['lat_b2_p61_proved'],live_mont5_cios_and_suyama12_ecm_ok=AC[D]and AC['ecm_1rung_t2_ok']and AC['ecm_1rung_w_le_b1']and AC['ecm_1rung_min_iv_ratio']>=o,live_z6_la_5limb_barrett_ok=w[D]and w['unit4_v4_expand_ok']and w['unit4_8vec_ok']and w['unit4_8vec_u64_idx_43b_ok']and w['unit4_8vec_realistic_ir']<=M.C_UNIT_5);T(json.dumps(E(track=J,part=H,which=Aj,checks_ok=b(A2.values()),checks=A2,descbk_constants=Bc,live_bareiss_12d_lll=t,live_mont5_cios_and_suyama12_ecm=AC,live_z6_la_kernels=w,states=h,typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=AU,note='DESCBK layer (DESC.DESCBK_*): PAIR_SETUP, FIX_LLL, OMEGA_BITS (three of its seven constants) are the values the package proves, the others keep their typed values; descbk_constants_ok checks each against the count or worst case the package computes. States: all_on, all_off (all typed), X_off. Variants (input which): a = all_on, all_off, PAIR_off, FIXB_off, OMEGA_off; b = all_on, IDEAL_off, SCANZERO_off, HIT_off',elapsed_s=C(time.time()-W,3))));return
	if H==A7:
		Y=V.verify_swar_sb_u7_and_stageB();I=Bn.verify_v32_all(M,a(i/AM),seed=20261123);L=Aa.verify_v25_upgrades(seed=20261122);Bq=N.from_bytes(os.urandom(2),'big')%1024;Al=A5.replay([Bq]);e=E(swar_sb_u7_pure_int_and_stageB_ok=Y[D]and Y['det_occ_bound_ok']and Y['p14_zero_gcd_gm_ok']and Y[Av]and Y['flat_array_zero_dict_build']and Y['flat_sbu7_exact_ok']and Y['zero_sort_exact_ok']and Y['exact_slot_cutoff_M_t']and not Y['qa_stored_in_record'],v32_upgrades_ok=I[D]and I['adic3_exact'][D]and I['ntt3_split_proto_errs']==0 and I['ctail_lazy_errs']==0 and I['bfi_b2_errs']==0 and I['delta_b1_errs']==0 and I['u16_range_ok']and I['sf_uses_survivor_upper_ok']and I['scan8_u16_errs']==0 and I['b1_delta_ops_ok']and I['boot_df_tree_ok']and I['srt_g_leaf_ok']and I['mul_kar_sb_ok']and I['v37_ntt_ok']and I['v39_emit8_ok']and I['v40_descent_ok']and I['step1_tab_8192_inv_errs']==0 and I['rho_tail_ok']and I['ret2d_per_prime_errs']==0 and I['ret2d_mc_ok']and I['exact_w2d_ok']and I['ls64_kernels_ok'],v25_upgrades_ok=L[D]and L['b1_e2e'][D]and L['lat_apply_e2e'][D]and L['a0_chord_kta_errs']==0 and L['a0_chord_ai_order_errs']==0 and L['cone3_s35_alg_ok']and L['cone3_bijection_errs']==0 and L['fd_rem0_u40_errs']==0 and L['tbnz14_single_slot_errs']==0 and L['sh17_x4_var_ks_errs']==0 and L['b0_floor_div_nest_errs']==0 and L['row_capacity_guard_errs']==0 and L['dummy_sink_disjoint_ok']and L['init_scan8_readonly_errs']==0 and L['v28_wheel_ok'],boot_dp_random_lattice_replay_ok=Al[D]);X=b(e.values());T(json.dumps(E(track=J,part=H,checks_ok=X,all_ok=X,checks=e,swar_sb_u7_stageB=Y,v32_upgrades=I,v25_upgrades=L,boot_dp_replay=Al,elapsed_s=C(time.time()-W,3))))
		if not X:raise A6(1)
		return
	if H=='pt':
		q=Ao.pt_full(a(i),hb=N(O.get(Aw,0))or 5);T(json.dumps(E(track=J,part=H,checks_ok=q[D],all_ok=q[D],pt=q,elapsed_s=C(time.time()-W,3))))
		if not q[D]:raise A6(1)
		return
	if H=='dag_survivors':DESC.DAG_SURV_X=2.;AG=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.);T(json.dumps(E(track=J,part=H,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(AG[c],6),exp_run=C(AG[S],6),two_dag=C(AG[G]['two_dag'],4),two_logs=C(AG[G]['two_log'],4)),elapsed_s=C(time.time()-W,3))));return
	if H in(AN,Ax):A3=N(O.get('u',-3));A3=A3 if a(A3)in AJ.load()else-3;Am=256 if H==AN else AJ.load()[a(A3)]['n'];A4=min(y(N(O.get('j0',0)),0),Am-1);AH=min(y(N(O.get('n',4)),1),8 if H==AN else 40,Am-A4);q=A5.replay(list(Ab(A4,A4+AH)),full=R)if H==AN else AJ.replay(A3,list(Ab(A4,A4+AH)));T(json.dumps(E(track=J,part=H,checks_ok=q[D],replay=q,elapsed_s=C(time.time()-W,3))));return
	if H=='boot_evidence':
		BI=A5.rough_med_audit(Ab(2),1<<20);BJ=A5.joint_ea_mini_audit(-3,80);_HP4=A5.verify_heb1_prod_certs(1,True);_HL=A5.verify_heb1_ladder_certs();_H13=A5.verify_h5_u13_trees50();_H5U=A5.verify_h5_u5_monic_certs();A9=AK(BI[D]and BJ[D]and _HP4[D]and _HL[D]and _H13[D]and _H5U[D]);T(json.dumps(E(track=J,part=H,checks_ok=A9,prod_rough_16_20=BI,mini_joint_ea_m3=BJ,heb1_prod_1024=_HP4,heb1_5scale_ladder=_HL,h5_u13_trees50=_H13,h5_u5_monic_fano=_H5U,elapsed_s=C(time.time()-W,3))))
		if not A9:raise A6(1)
		return
	if H=='hx':AF=N(O.get('log2U',12));AS=N(O.get('seed',1));Br=N(O.get('m',10));AH=N(O.get('n',8));AA=An.run_hx_1d_kernel_z6(log2U=min(y(AF,11),13),seed=AS,m=Br,n=AH);Z.HT_SEED_BASE=N(O.get(Aw,0))or 5;B=Z.verify_v20_lat_b2_and_srt(seed=20261121);BR=verify_s3a_c6_and_sectors(a(i/AM));okh=AA[D]and B[D]and BR[D];T(json.dumps(E(track=J,part=H,checks_ok=okh,all_ok=okh,hx_z6=AA,v20_lat_b2_and_srt=B,s3a_c6_kernels_and_sectors=BR,elapsed_s=C(time.time()-W,3))));return
	f=H==Ay;AB=M.verify_tower_algebra_and_crt()if not f else j;k=M.verify_exhaustive_fd(R2=5e1)if not f else j;BK=Aa.verify_nonprim_hnf_witnesses()if not f else j;x=V.verify_12d_descent_lattices()if f else j
	if f:
		AD=V.verify_c6_pgf_and_hea_campaign();AS=N(O.get('seed',20261120));AE=DESC.verify_deg8_dispersion_and_prod_yield(seed=AS);u=AZ.verify_c6_adaptive_h5_live(seed=AS);JE3=A5.joint_ea_mini_audit(-3,30,seed=AS);RM4=A5.rough_med_audit(seed=AS,n_lat=2);e=E(joint_ea_u3_ok=JE3[D]and JE3['use_vs_mod']>=.2,prod_rough_16_20_ok=RM4[D],descent_12d_lattices_24sq_24boot_ok=x[D]and x['prenorm_gate_uniform_ok']and x['all_24_sq_reduced_live_by_bareiss_910']and x['all_24_boot_bareiss_910_certified']and x['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=AE[D]and AE['tower_u5_p27631_r27481_deg8_frec_verified']and AE['all_100_above_fb_1024']and AE['live_6_deg8_ideals_and_2hop_d2_exact']and AE['live_depth3_reservoir_ok'],c6_adaptive_h5_live_ok=u[D]and u['strict_k1_zero_retry_protocol']and u['reservoir_unit_test_ok']and u['live_k1_zero_retry_ok']and u['live_witnesses_replayed']==3 and u['after_fail_total']==1856 and u['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=AD[D]and AD['exact_ideal_primitivity_checked']and AD['live_4_depth2_2hop_chains_exact']and AD['unified_bareiss_910_used']);X=b(e.values());T(json.dumps(E(track=J,part=H,checks_ok=X,all_ok=X,checks=e,descent_12d_lattices=x,deg8_dispersion_and_prod_yield=AE,c6_adaptive_h5_live=u,c6_pgf_campaign=AD,joint_ea_u3=JE3,prod_rough_16_20=RM4,elapsed_s=C(time.time()-W,3))))
		if not X:raise A6(1)
		return
	Bs=V.verify_trim_pairs();Z.HT_SEED_BASE=N(O.get(Aw,0))or 1+N.from_bytes(os.urandom(2),'big')%16;B=Z.verify_ht_256orb();BN=Aa.verify_ht_pool(B);Bt=A5.alpha16();BO=AJ.stats();Bu=E(status=A1,how_to_run={s:Ax,'u':5,'j0':0,'n':40},note='regenerates stored miniature lattices j0..j0+n-1 of tower u (-3 or 5) from scratch and compares them with the stored records');A=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.);BP=Bn.verify_exact_w2d_default(M);BQ=Bn.verify_ls64_kernels(a(i/AM),full=_D);BR=E(status=A1,how_to_run={s:'hx'});BS=DESC.verify_cells_theta(M.load_data()[G]);BT=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);_PTL=Ao.pt_light(a(i));_H3S=AZ.verify_h3_scaling_and_nu_h();v=M.load_data()[_F];Bv=v['bins'];Bw=v['nonprim_bins'];Bx=sum(A[2]for A in Bv)==v[Az]and sum(A[1]for A in Bw)==v[A_]and v['n_in']==2000000 and v[Az]+v[A_]==2000000 and BK[D];BU={};BV=R
	for(BW,BX)in Q[m].items():BY=A[m][BW];A9=BY<=z(BX)+1e-12;BU[BW]=E(computed=C(BY,6),declared=BX,ok=A9);BV&=A9
	By=A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28']['n']>=4;AX,B_=Z.fp_prices_from_kernels(a(i/AM));BZ=E(counted_k0_to_k10=AX,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=AX==Z.FP_CL[:11]and Z.FP_CL[11]>=y(AX[2:]));Ba=Z.wheel_prices_from_kernels(a(i/AM));Bb=E(counted=Ba,charged=Z.WHEEL_OPS,match=Ba==Z.WHEEL_OPS);e=E(fp_node_prices_counted_from_kernels_ok=BZ['match'],wheel_prices_counted_from_kernels_ok=Bb['match'],algebra_sigma_w_and_crt_ok=AB[D]and AB['ntt3_shoup_butterfly_ok']and AB['ntt3_garner_crt_ok']and AB['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=k[D]and k[Av]and k['sigma_inv_exact']and k['max_order_dedekind_ok']and k['exact_frac_enum_ok']and k['certified_interval_ok']and k['global_hexagon_proof_ok']and k['unit_index1_proved'],prod_256orb_ht_replay_ok=B[D]and B['prod_256orb_count']==256 and B['prod_256orb_pt_fallback_orbits']==0,trim_pairs_ok=Bs[D],pool_all_active_200k_ok=Bx,filtsim_8scale_ladder_ok=By,live_62row_pure_k1_boole_wald_dag_ok=A[G][D]and A[G]['nodes']==62 and A[G]['mode']=='pure_k1_boole_finite32_empbern_dp_boot'and A[G]['t_max_runs']==48 and A[G]['boot_dp_emp_bern']and A[G]['boot_dp_S_clipped']==0 and A[G]['boot_dp_E_clipped']==0 and A[G]['p0_floor']==.001 and A[G][Aq]<=.5 and A[G]['e_runs_per_log']<=2.5 and A[G]['mu_min']>=995. and A[G]['p0_max']<=.0021 and A[G]['p_node_abort']==_A and A[G]['p_repeat_loss']==_A and A[G]['p_boot_tree']<=.6 and A[G]['p_descent_fail']<=1e-10 and A[G]['desc_cap_log2']==112.,rows_ok=BV,exp_run_ok=A[S]<=z(Q[S]),success_ok=A[B3]>=z(Q[B4]),gate_K_ok=A[AO]==Q['gate_K']and A['gate_passes']and A['gate_prev_fails'],claim_ok=A[c]<=z(Q[n])and N(A[Af])<=N(Q[Af]),ram_ok=A[F][B5]<=99. and A[F][B5]<1e2 and A[F]['peak_global_ram_cap_log2']<=99. and A[F][d][Ah]['max_rec_addr_lt_2_52']and A[F][d][Ah]['a_tab_8b_and_1plane_btab_ok'] and A[F][d][D]and A[F]['n_sc_nodes_exp']==47 and A[F]['cs_blocks_max']<1<<26 and A[B6]['storage_cap_abort']==_A and A[F][B7]<=63.85 and A[F][B8]<64. and A[F][B9]<=52.25 and A[F]['score_arena_log2']<64. and A[F][BA]<=61.2 and A[F][BB]<=56.3 and A[F][d][Ah]['bcoord_node_lt_2_64']and A[P][BC]<=63.42 and A[P]['fits_1own']and A[G][BD]<=60.47 and r(A[G][BD]-C(l.log2(M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[G][Ag]<=63.47 and r(A[G][Ag]-C(l.log2(8.*M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[F][d][Ah]['stageb_g_fits_ok']and A[F][d][Ah]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==13 and A[F][d]['f_node_L']==50 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP['p_min'],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.OP['lf'],M.KH_F_CAP)/64.)and A[F][d][BF]<=62.8 and A[F][d][Ah]['machine_lt_2_100']and y(A[F][B7],A[F][B8],A[F][B9],A[F][d][BF],A[F][BA],A[F][BB],A[P][BC],A[G][Ag])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool']['frac_reg'])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<47.,manifest_subbounds_ok=A[F]['log2_V']<=94.8905 and 568.8<=A[F]['Ra']<=568.9 and A[F]['Rb_GA']<=755.6 and A[U]['rep_lo']<=1.18 and A[U]['occ_sb']==_A and A[U]['hi_ap']==_A and A[U][Ar]<=3.05 and A[U][As]<=.0225 and A[U]['scan_zero']<=.23 and A[U]['cof']<=.47 and A[U]['total']<=4.92,peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<.72);K=A[G];AQ=E(A[m]);AQ[AL]=K['boot_two_log_if_charge4'];K['claim_if_boot_charge_4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AQ.values()))),6);AQ[AL]=K['boot_two_log_if_survivors_x4'];K['claim_if_boot_survivors_x4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AQ.values()))),6);e.update(ht_pool_replay_and_pooled_bound_ok=BN[D],cells_exact_ok=BS[D],boot_gate_knapsack_ok=BT[D],boot_kept_rule_ledger_ok=K['boot_dp_lattices']==1024 and K[Bi]==4. and K['boot_alpha_g']==_A and K['boot_dp_surv_monotone']and K['boot_dp_pair_loss']<.001 and K['boot_dp_first_moment_factor']-3.*K['boot_dp_first_moment_factor_se']>=o and K['boot_dp_first_moment_exact_nl']-3.*K['boot_dp_first_moment_exact_nl_se']>=o and K[Bj]+3.*K[Bk]<=2. and K[Bj]+3.*K[Bk]<=K[BG]/2. and K[BG]>=o,boot_mini_ratios_above_charge_ok=b(A['exhaustive']and A['tower_ok']and b(A['first_moment_ci95'][0]>=.25 and A['lattice_ci95'][0]>=.25 for A in A['by_L'].values())for A in BO.values()));_PHI=K['phi_dag_one'];_CADM=l.floor(.6/_PHI*1e2)/1e2;_QDER=o-_CADM*_PHI;_H5B=E(phi_tree_unrounded=_PHI,c_det_one=K['c_det_one'],c_adm=_CADM,c_adm_times_phi_tree=_CADM*_PHI,phi_tree_cap=K['phi_tree_cap'],q_tree_derived=_QDER,q_tree_priced=o-K['phi_tree_cap'],claim_exact=A[c],ok=_CADM*_PHI<=K['phi_tree_cap']and _QDER>=.4 and _CADM>=3.24);_HP=A5.verify_heb1_prod_certs(16);_HL=A5.verify_heb1_ladder_certs();_H13=A5.verify_h5_u13_trees50();_H5U=A5.verify_h5_u5_monic_certs();e.update(h5_boole_derivation_ok=_H5B[D],heb1_prod_1024_certs_ok=_HP[D],heb1_5scale_ladder_ok=_HL[D],h5_u13_trees50_ok=_H13[D],h5_u5_monic_fano_ok=_H5U[D],exact_w2d_default_ok=BP[D],ls64_default_ok=BQ[D],pt_light_ok=_PTL[D],h3_scaling_and_nu_h_ok=_H3S[D]and _H3S['fixed_instance_deterministic_h3']and _H3S['zero_loss_filtsim_ok']and _H3S['all4_monotone_20_27']and _H3S['hist_v4_exact_ok']and _H3S['fg_dens_ok']and _H3S['u_ram_all_lt_2p30']);X=b(e.values());AR=E(h5_boole_derivation=_H5B,heb1_prod_1024=_HP,heb1_5scale_ladder=_HL,h5_u13_trees50=_H13,h5_u5_monic_fano=_H5U,pt_light=_PTL,joint_ea_u3_base=E(status=A1,how_to_run={s:'boot_evidence'},note='80-lattice joint_ea runs in part boot_evidence and 30-lattice fresh-seed in part diagnostics; default runs 1,031,742-norm heb1_5scale_ladder incl. 800 u=-3 lattices'),ht_pool=BN,exact_w2d_default=BP,ls64_default=BQ,s3a_c6_kernels_and_sectors=BR,descent_cells_theta=BS,boot_gate_knapsack=BT,boot_dp_replay=E(status=A1,how_to_run={s:A7},note=AP),boot_dp_small_primes=Bt,boot_mini_replay=Bu,boot_mini_stats=BO,track=J,part=H,checks_ok=X,all_ok=X,checks=e,algebra=AB,exhaustive_fd=k,swar_sb_u7_stageB=E(status=A1,how_to_run={s:A7},note=AP),v20_lat_b2_and_srt=B,fp_kernel_prices=BZ,wheel_kernel_prices=Bb,v25_upgrades=E(status=A1,how_to_run={s:A7},note=AP),v32_upgrades=E(status=A1,how_to_run={s:A7},note=AP),live_pool_hnf_subsample=E(status=A1,how_to_run={s:'filtsim'}),live_genuine_c6_rel_filter=E(status=A1,how_to_run={s:'filtsim'}),live_bareiss_12d_lll=E(status=A1,how_to_run={s:At}),live_mont5_cios_and_suyama12_ecm=E(status=A1,how_to_run={s:At}),live_z6_la_kernels=E(status=A1,how_to_run={s:At}),nonprim_hnf_witnesses=BK,diagnostics_part=E(status=A1,checks=['descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok'],how_to_run={s:Ay},note='H5 scoped diagnostics (ADAPTIVE.md section 2) are not run in the default run (time limit); run them with part diagnostics'),h3_scaling_and_nu_h=_H3S,split_crt_norms_and_mp_rt=E(status=A1,how_to_run={s:'filtsim'}),live_filtsim_z6=E(status=A1,how_to_run={s:'filtsim'}),hx_unplanted_5sm_bw=E(status=A1,how_to_run={s:'hx'}),ledger=E(rows=BU,exp_run=C(A[S],9),exp_run_decl=Q[S],success=C(A[B3],8),success_decl=Q[B4],gate_K=A[AO],claim=C(A[c],9),claim_decl=Q[n],score_numerator=Q[Af],fail_terms=A[B6]),geometry=A[F],per_cell=A[U],la=A[P],descent=A[G]);AR[At]=E(status=A1,how_to_run={s:At})
	if H in(BH,'full'):Bd=M.compute_ledger(track=J,use_db=_D);Be=M.compute_ledger(track=J,use_db=R,strict_per_owner=R,swar_probe=1e1);Bf=M.compute_ledger(track=J,use_db=R,strict_per_owner=_D);Bg=M.compute_ledger(track=J,use_db=R,cap_scale=.8);Bh=M.compute_ledger(track=J,use_db=R,srt_g_cap=.3);AR[BH]=E(plain_dickman_rho=E(exp_run=C(Bd[S],6),claim=C(Bd[c],6)),conservative_lat_b2_plus10=E(exp_run=C(Be[S],6),claim=C(Be[c],6)),conservative_srt_030_cap=E(exp_run=C(Bh[S],6),claim=C(Bh[c],6)),flat_shared_arena_ref=E(exp_run=C(Bf[S],6),claim=C(Bf[c],6)),de_bruijn_tighter_cap=E(exp_run=C(Bg[S],6),claim=C(Bg[c],6)))
	AR['elapsed_s']=C(time.time()-W,3);T(json.dumps(AR))
	if not X:raise A6(1)
if __name__=='__main__':main()
