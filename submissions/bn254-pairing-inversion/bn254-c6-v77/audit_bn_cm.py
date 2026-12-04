_J='pool_quad'
_I=.0
_H=1.
_G=False
_F=_J
_A=_I
_B=None
_C=_H
_D=_G
_E=True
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
A8='u18'
A7='kernels'
A6=SystemExit
A1='not_run'
A0='all_on'
z=float
y=max
s='part'
r=abs
o=_H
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
import model_bn254_v6 as M,verify_bn254_v6 as V,descent_bn254_v6 as DESC,hx_z6 as An,c6_adaptive as AZ,v20_lat_b2 as Z,v25_verify as Aa,boot_dp as A5,boot_mini as AJ,v32_verify as Bn,pt_verify as Ao,fd_bounds as V61,os
def verify_s3a_c6_and_sectors(kpath):
	Ag='delta_b1_copy';h='8';i=',';V=kpath;import random as BG,re,math as q;from fractions import Fraction as K;import stor_bound as Ah;H=(1<<64)-1;BH=1<<63;BI=Ah.ko(V).read();CP=BI.splitlines()
	def Z(path,seg):
		H=seg;W=CP;I=[];J=_D;K={};C=_B;D=_B
		for A in W:
			B=A.split('//',1)[0].strip()
			if A.strip().startswith('//@seg '):Q=A.strip().split()[1];J=Q in H if isinstance(H,(tuple,list,set))else Q==H;continue
			if A.strip().startswith('//@end'):J=_D;continue
			if not J or not B or B.startswith('.arch'):continue
			if B.startswith('.macro '):L=B[7:].split(_B,1);X=L[0];M=[A.strip()for A in L[1].split(i)]if len(L)>1 else[];C=X,M,[];continue
			if B=='.endm':K[C[0]]=C[1],C[2];C=_B;continue
			if C is not _B:C[2].append(B);continue
			if B.startswith('.rept '):D=int(B.split()[1]),[];continue
			if B=='.endr':I.extend(D[1]*D[0]);D=_B;continue
			R=D[1]if D is not _B else I;F=B.split(_B,1)
			if F[0]in K:
				M,Y=K[F[0]];Z=[A.strip()for A in F[1].split(i)]if len(F)>1 else[]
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
				if A.endswith(' '+G+'f')or A.endswith(i+G+'f'):U=next(A for A in S[G]if A>T);V=f"__n{G}_{U}";O[V]=U;E[T]=A[:-2]+V
		return E,O
	AJ=3735879680;CQ=re.compile(',(?![^\\[]*\\])').split
	def P(ins,lb,r0,mem,mx=500000,bmem=_B,pc0=0,pc_ge=_B):
		s='add';h='eq';j='lo';k='hs';l='wzr';m='xzr';n=pc_ge;e='w';a=lb;T='[]';O=mem;J='#';D=[0]*32;D[30]=AJ
		for(V,A0)in r0.items():D[V]=A0&H
		S=f=L=A4=0;N=pc0;o=0;t=0;A1=len(ins);u=[]
		for g in ins:C,v=(g.split(_B,1)+[''])[:2];u.append((C,[A.strip()for A in CQ(v)]if v else[],g))
		def F(t):return 31 if t in(m,l)else int(t[1:])
		def E(t):
			if t in(m,l):return 0
			A=D[int(t[1:])];return A&4294967295 if t[0]==e else A
		def M(t,v0):
			if t in(m,l):return
			D[int(t[1:])]=v0&4294967295 if t[0]==e else v0&H
		def K(t):return int(t.lstrip(J),0)
		while N<A1:
			o+=1
			if n is not _B and N>=n:t+=1
			if o>mx:raise RuntimeError('emu timeout')
			C,A,g=u[N];N+=1
			if C=='ret':
				w=D[30]if not A else D[F(A[0])]
				if w==AJ:break
				N=w;continue
			if C=='mov':M(A[0],K(A[1])if A[1].startswith(J)else E(A[1]))
			elif C=='ld64b':
				P=F(A[0]);b=F(A[1].strip(T));G=D[b];assert G%64==0 and P%2==0 and P<=22 and not P<=b<P+8
				for V in range(8):D[P+V]=O.get(G+8*V,0)
			elif C=='st64b':
				P=F(A[0]);b=F(A[1].strip(T));G=D[b];assert G%64==0 and P%2==0 and P<=22 and not P<=b<P+8
				for V in range(8):O[G+8*V]=D[P+V]
			elif C=='ldr':
				W=len(A)==3 and A[2].startswith(J);X=A[1].strip(T);B=[A.strip()for A in X.split(i)]
				if len(B)==1:G=D[F(B[0])]
				elif len(B)==2:G=D[F(B[0])]+(K(B[1])if B[1].startswith(J)else D[F(B[1])])&H
				else:p=int(B[2].split(J)[1]);G=D[F(B[0])]+(D[F(B[1])]<<p)&H
				M(A[0],O.get(G,0))
				if W:D[F(B[0])]=D[F(B[0])]+K(A[2])&H
			elif C=='str':
				W=len(A)==3 and A[2].startswith(J);X=A[1].strip(T);B=[A.strip()for A in X.split(i)]
				if len(B)==1:G=D[F(B[0])]
				elif len(B)==2:G=D[F(B[0])]+(K(B[1])if B[1].startswith(J)else D[F(B[1])])&H
				else:p=int(B[2].split(J)[1]);G=D[F(B[0])]+(D[F(B[1])]<<p)&H
				O[G]=E(A[0])
				if W:D[F(B[0])]=D[F(B[0])]+K(A[2])&H
			elif C=='ldp':
				W=len(A)==4 and A[3].startswith(J);X=A[2].strip(T);B=[A.strip()for A in X.split(i)];G=D[F(B[0])]+(K(B[1])if len(B)>1 else 0)&H;M(A[0],O.get(G,0));M(A[1],O.get(G+8,0))
				if W:D[F(B[0])]=D[F(B[0])]+K(A[3])&H
			elif C=='stp':
				W=len(A)==4 and A[3].startswith(J);X=A[2].strip(T);B=[A.strip()for A in X.split(i)];G=D[F(B[0])]+(K(B[1])if len(B)>1 else 0)&H;O[G]=E(A[0]);O[G+8]=E(A[1])
				if W:D[F(B[0])]=D[F(B[0])]+K(A[3])&H
			elif C=='ldadd':G=D[F(A[2].strip(T))];x=O.get(G,0);O[G]=x+E(A[0])&H;M(A[1],x)
			elif C=='bfi':y=K(A[2]);A2=K(A[3]);z=(1<<A2)-1;M(A[0],E(A[0])&~(z<<y)|(E(A[1])&z)<<y)
			elif C=='blr':D[30]=N;N=D[F(A[0])]
			elif C in(s,'adds','sub','subs','adc','adcs','sbc','sbcs'):
				c=A[0][0]==e;Y=4294967295 if c else H;q=1<<31 if c else BH;Q=E(A[1]);I=K(A[2])if A[2].startswith(J)else E(A[2])
				if len(A)==4 and A[3].startswith('lsl'):I=I<<int(A[3].split(J)[1])&Y
				if C.startswith(s):R=Q+I;L=1 if R>Y else 0
				elif C.startswith('adc'):R=Q+I+L;L=1 if R>Y else 0
				elif C.startswith('sub'):R=Q-I;L=1 if Q>=I else 0
				else:R=Q-I-(1-L);L=1 if Q>=I+(1-L)else 0
				Z=R&Y
				if C.endswith('s'):S=1 if Z==0 else 0;f=1 if Z>=q else 0
				M(A[0],Z)
			elif C in('cmp','cmn'):
				c=A[0][0]==e;Y=4294967295 if c else H;q=1<<31 if c else BH;Q=E(A[0]);I=K(A[1])if A[1].startswith(J)else E(A[1])
				if C=='cmp':R=Q-I;L=1 if Q>=I else 0
				else:R=Q+I;L=1 if R>Y else 0
				Z=R&Y;S=1 if Z==0 else 0;f=1 if Z>=q else 0
			elif C=='csel':U=A[3];r=L==1 if U==k else L==0 if U==j else S==1 if U==h else f==1 if U=='mi'else S==0;M(A[0],E(A[1])if r else E(A[2]))
			elif C=='and':I=~int(A[2][2:],0)&H if A[2].startswith('#~')else K(A[2])if A[2].startswith(J)else E(A[2]);M(A[0],E(A[1])&I)
			elif C=='orr':
				I=K(A[2])if A[2].startswith(J)else E(A[2])
				if len(A)==4 and A[3].startswith('lsl'):I=I<<int(A[3].split(J)[1])&H
				M(A[0],E(A[1])|I)
			elif C=='eor':M(A[0],E(A[1])^E(A[2]))
			elif C=='lsr':A3=(K(A[2])if A[2].startswith(J)else E(A[2]))&63;M(A[0],E(A[1])>>A3)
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
				if E(A[0])>>K(A[1])&1:N=a[A[2]]
			elif C=='cset':U=A[1];M(A[0],1 if(L==1 if U==k else L==0 if U==j else S==1 if U==h else S==0)else 0)
			elif C.startswith('b.'):
				d=C[2:];r=L==0 if d==j else L==1 if d==k else L==1 and S==0 if d=='hi'else S==1 if d==h else S==0 if d=='ne'else f==0
				if r:N=a[A[0]]
			else:raise RuntimeError(f"unhandled op {g}")
		return D,O,t if n is not _B else o
	r=BG.Random(20261129);L=0;s=1009;BJ=373;Ai=17;W=128;BK,BL=Z(V,'list_p1');CR,CS=Z(V,'list_b1_p2');t,j,BM,CT=(1<<63)-8*s,131072,196608,1048576;I={};Q,I,CU=P(BK,BL,{7:t+8*Ai,12:8*s,13:j,14:j+8*W,20:8*BJ,22:1},I);Aj=[];Ak={};A8=Ai
	for A in range(W):A8=(A8+BJ)%s;Aj.append(A8);Ak[A8]=Ak.get(A8,0)+1
	for A in range(W):L+=I.get(j+8*A)!=t+8*Aj[A]
	for(X,CV)in Ak.items():L+=I.get(t+8*X)!=CV
	AK=[r.randrange(1,1<<52)for A in range(W)];AK[0]=(1<<49)-1;AK[1]=(1<<52)-1
	for(A,k)in enumerate(AK):I[BM+8*A]=k
	Al=CT;BN={}
	for X in range(s):CW=I.get(t+8*X,0);BN[X]=Al;I[t+8*X]=Al;Al+=8*CW
	Q,I,CX=P(CR,CS,{19:j,20:BM,21:j+8*W,22:8},I);AL={}
	for(X,u)in zip(Aj,AK):AL.setdefault(X,[]).append(u)
	for(X,BO)in AL.items():L+=[I.get(BN[X]+8*A)for A in range(len(BO))]!=BO
	CY={};BP=_E;BQ=_A;CZ,Ca=Z(V,'bcast_ls64');AM,BR=6291456,7340032
	for A in range(128):I[AM+8*A]=r.randrange(1<<64)
	Q,I,Cb=P(CZ,Ca,{19:AM,20:BR,21:AM+1024},I)
	for A in range(128):L+=I.get(BR+8*A)!=I.get(AM+8*A)
	BS,A9=Z(V,('b1_row_sec',Ag));BT=A9[Ag];Am=A9['seg_b1_row_sec'];AN,An,Ao=8388608,9437184,10485760;AA=16;l={};Ap=[]
	for A in range(AA):
		Aq=A*1024;BU=r.randrange(1,4)*256;Cc=Aq+BU;l[AN+16*A]=Aq;l[AN+16*A+8]=Cc
		for Cd in range(0,BU,8):BV=r.randrange(1<<64);l[An+Aq+Cd]=BV;Ap.append(BV)
	AO,l,BW=P(BS,A9,{19:AN,24:An,21:AA,22:BT,25:Ao},l,pc0=Am,pc_ge=Am);Ce=[l.get(Ao+8*A)for A in range(len(Ap))];BX=_E
	for Cf in('b1_sync_apply','b1_apply',Ag):AP=re.search(f"//@seg {Cf}\\n(.*?)//@end",BI,re.S);Cg={int(A)for A in re.findall('\\b[xw](\\d+)\\b',AP.group(1))};BX&=Cg.isdisjoint({19,21,22,23,24})
	Ch=['ret'if A=='ret x23'else A for A in BS];BY=_D
	try:P(Ch,A9,{19:AN,24:An,21:AA,22:BT,25:Ao},dict(l),mx=20000,pc0=Am)
	except RuntimeError:BY=_E
	BZ=Ce==Ap and AO[21]==0 and AO[30]==A9['.Lbrs']+4 and AO[30]!=AJ and AO[23]==AJ and BW==6*AA+2 and BX and BY;L+=not BZ;Ba=(BW-2)/AA;Bb,Ci=Z(V,'inv64_odd');Ar=0;As=0
	for At in[1,3,5,7,(1<<64)-1]+[r.randrange(1<<64)|1 for A in range(32)]:
		Bc,Q,Cj=P(Bb,Ci,{0:At},{});Ar+=(At*Bc[1]&H!=1)+(Cj!=21)
		if At==3:As=Bc[1]
	L+=Ar+(As!=0xaaaaaaaaaaaaaaab);Ck,Cl=Z(V,'r4_s0');Cm,Cn=Z(V,'r2_s0_x2');v=0
	for D in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		AB=2
		while pow(AB,(D-1)//2,D)==1 or(D-1)%3==0 and pow(AB,(D-1)//3,D)==1 or(D-1)%5==0 and pow(AB,(D-1)//5,D)==1:AB+=1
		AQ=pow(AB,(D-1)//4,D);Co=(AQ<<64)//D;b=5242880;AR={};c=[[2*D-1 if A>>B&1 else 0 for B in range(4)]for A in range(16)]+[[r.randrange(2*D)for A in range(4)]for A in range(16)]
		for(m,B)in enumerate(c):
			for A in range(4):AR[b+32*m+8*A]=B[A]
		Q,AR,Cp=P(Ck,Cl,{0:b,19:D,20:2*D,22:AQ,23:Co,24:b+32*len(c)},AR);v+=Cp!=27*len(c)
		for(m,B)in enumerate(c):AC=[AR[b+32*m+8*A]for A in range(4)];Au=[(B[0]+B[2]+B[1]+B[3])%D,(B[0]-B[2]+AQ*(B[1]-B[3]))%D,(B[0]+B[2]-B[1]-B[3])%D,(B[0]-B[2]-AQ*(B[1]-B[3]))%D];v+=max(AC)>=4*D or[A%D for A in AC]!=Au
		AS={}
		for(m,B)in enumerate(c):
			for A in range(4):AS[b+32*m+8*A]=B[A]
		Q,AS,Cq=P(Cm,Cn,{0:b,20:2*D,24:b+32*len(c)},AS);v+=Cq!=12*len(c)
		for(m,B)in enumerate(c):AC=[AS[b+32*m+8*A]for A in range(4)];Au=[(B[0]+B[1])%D,(B[0]-B[1])%D,(B[2]+B[3])%D,(B[2]-B[3])%D];v+=max(AC)>=4*D or[A%D for A in AC]!=Au
	L+=v;Av,Cr=Z(V,'emit9_step1');L+=len(Av)!=6;Aw,Ax,Bd,Cs=1048576,2097152,4194304,1<<48;n={}
	for w in range(5):n[Aw+8*w]=Bd+w*65536+64
	Ct=[11,22,0,44,55]
	for A in range(5):n[Ax+8*A]=Cs+Ct[A]
	Ay={1:8,2:Aw,5:Ax,26:8,27:8};Be={A:[]for A in range(5)}
	for A in range(5):Cu=n[Ax+8*A];Be[A].append(Cu);Ay,n,Cv=P(Av,Cr,{1:8,2:Ay[2],5:Ay[5],26:8,27:8},n);L+=Cv!=6
	for w in range(5):Bf=Bd+w*65536+64;Cw=(n[Aw+8*w]-Bf)//8;L+=[n[Bf+8*A]for A in range(Cw)]!=Be[w]
	Bg=M.load_data();AT=Bg['t4_geom'];AU=AT['EMB_ZK'];AV=[]
	for Cx in AT['UMATS']:k=[Cx[A][0]for A in range(6)];AV.append([sum(k[B]*AU[A][B][0]for B in range(6))**2+sum(k[B]*AU[A][B][1]for B in range(6))**2 for A in range(3)])
	d=[[K(A).limit_denominator(10**9)-1 for A in A]for A in AV];J=[[float(A)for A in A]for A in d]
	def x(P0,g0):
		B=P0
		if not B:return[]
		F=len(B);D=[g0[0]*A[0]+g0[1]*A[1]+g0[2]*A[2]for A in B]
		if not any(A>0 for A in D):return[]
		if all(A>=0 for A in D):return B
		G=[]
		for E in range(F):
			A,H,C,I=B[E],B[(E+1)%F],D[E],D[(E+1)%F]
			if C>=0:G.append(A)
			if(C<0)!=(I<0)and C and I:J=C/(C-I);G.append((A[0]+J*(H[0]-A[0]),A[1]+J*(H[1]-A[1]),A[2]+J*(H[2]-A[2])))
		return G
	def Az(P0):A=P0;return abs(sum(A[B][0]*A[B-1][1]-A[B-1][0]*A[B][1]for B in range(len(A))))if len(A)>2 else K(0)
	A_=[(K(1),K(0),K(0)),(K(0),K(1),K(0)),(K(0),K(0),K(1))]
	def AW(ui,sh):B=[AV[ui][(A-sh)%3]for A in(0,1,2)];return min(range(6),key=lambda vi:max(abs(AV[vi][A]-B[A])for A in(0,1,2)))
	def Bh(cuts):
		D=cuts;M=[(_B,D[0])]+[(D[A],D[A+1])for A in range(len(D)-1)]+[(D[-1],_B)];N=[];O=K(0)
		for A in range(3):
			R,S=(A+1)%3,(A+2)%3;I=[0,0,0];I[A]=1;I[R]=-1;J=[0,0,0];J[A]=1;J[S]=-1;T=x(x(A_,I),J);P,Q=AW(3,A),AW(5,A)
			for(E,F)in M:
				B=T
				if E is not _B:B=x(B,[d[P][A]-E for A in(0,1,2)])
				if F is not _B:B=x(B,[F-d[P][A]for A in(0,1,2)])
				if len(B)<3:continue
				for(G,H)in M:
					C=B
					if G is not _B:C=x(C,[d[Q][A]-G for A in(0,1,2)])
					if H is not _B:C=x(C,[H-d[Q][A]for A in(0,1,2)])
					L=Az(C)
					if L>0:O+=L;U=[float(max(d[A][0]*B[0]+d[A][1]*B[1]+d[A][2]*B[2]for B in C))+1e-09 for A in range(6)];N.append((float(L),U,A,float(E)if E is not _B else-1e9,float(F)if F is not _B else 1e9,float(G)if G is not _B else-1e9,float(H)if H is not _B else 1e9))
		return N,O
	Cy=[K(A,100)for A in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)];Cz=[K(-15,100)];B0,Bi=Bh(Cy);B1,Bj=Bh(Cz);B2=len(B0);Bk=len(B1);R,F=M.QA_MAX,.455;e,f,C_=F,R-F,F**3;Bl=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;D0=_C/(.15**3+3./R**3*(Bl(R)-Bl(.15)));D1=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B0];D2=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B1]
	def Bm(fs):
		G=[sum(1<<A for A in range(6)if B[1+A]>_A)for B in fs];E=[]
		for D in range(64):
			F=[]
			for(C,H)in zip(fs,G):
				if D&~H:continue
				A=sorted([(A,-_C/C[1+A])for A in range(6)if D>>A&1],key=lambda x:-x[1]);B=sorted([(A,-_C/C[1+A])for A in range(6)if not D>>A&1 and C[1+A]<_A],key=lambda x:x[1]);F.append((C[0],len(A),A[0][0]if A else 0,A[0][1]if A else _A,A[1][0]if len(A)>1 else 0,A[1][1]if len(A)>1 else _A,A[2:]if len(A)>2 else(),len(B),B[0][0]if B else 0,B[0][1]if B else _A,B[1][0]if len(B)>1 else 0,B[1][1]if len(B)>1 else _A,B[2:]if len(B)>2 else()))
			E.append(F)
		return E
	D3=Bm(D1);D4=Bm(D2);D5,D6,D7=J[0];D8,D9,DA=J[1];DB,DC,DD=J[2];DE,DF,DG=J[3];DH,DI,DJ=J[4];DK,DL,DM=J[5];Bn=q.ceil;Bo=q.floor
	def Bp(cs,m,qc,bn,i0,d0,i1,d1,sc,_i=int,_F=F,_L=R,_D=C_,_Z=_A,_B=D0):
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
	AX,y,AD=32,4,4;AY=[]
	for Bq in range(y):
		for Br in range(y):B3,B4=Bq/y,(Bq+1)/y;B5,B6=Br/y,(Br+1)/y;AY.append(((B3,B5),(B4,B5),(B3,B6)));AY.append(((B4,B6),(B4,B5),(B3,B6)))
	DN=M.K_RAD_B1A/e;DO=e/M.K_RAD_B1A;DP=M.K_RAD_B1A/f;DQ=f/M.K_RAD_B1A;DR=M.K_RAD_B1B/e;DS=e/M.K_RAD_B1B;DT=M.K_RAD_B1B/f;DU=f/M.K_RAD_B1B;AZ=AX*len(AY);Bs=[_A]*5;Bt=[_A]*5;Bu=BG.Random(20261129);Aa=Bu.random;DV=_C/AX
	for DW in range(AX):
		DX=DW/AX
		for(DY,Bv,Bw)in AY:
			B7,B8=DY;DZ,Da=Bv[0]-B7,Bv[1]-B8;Db,Dc=Bw[0]-B7,Bw[1]-B8;k=[];Bx=[];By=[];Bz=[];B_=[]
			for Q in range(AD):
				N=R*(DX+DV*Aa())**(_C/3.);AE=Aa();AF=Aa()
				if AE+AF>_C:AE=_C-AE;AF=_C-AF
				S=B7+AE*DZ+AF*Db;T=B8+AE*Da+AF*Dc
				if S+T>_C:S=_C-S;T=_C-T
				z=_C-S-T;C0=N*(D5*S+D6*T+D7*z);C1=N*(D8*S+D9*T+DA*z);C2=N*(DB*S+DC*T+DD*z);C3=N*(DE*S+DF*T+DG*z);C4=N*(DH*S+DI*T+DJ*z);C5=N*(DK*S+DL*T+DM*z);C6=C0,C1,C2,C3,C4,C5;AP=(C0<0)|(C1<0)<<1|(C2<0)<<2|(C3<0)<<3|(C4<0)<<4|(C5<0)<<5;C7=R if _C-N>R else _C-N;Dd,De,Df=Bp(C6,AP,C7,D3,DN,DO,DP,DQ,_E);Dg,Dh,Q=Bp(C6,AP,C7,D4,DR,DS,DT,DU,_D);k.append(Dd);Bx.append(De);By.append(Df);Bz.append(Dg);B_.append(Dh)
			for(C8,C9)in enumerate((k,Bx,By,Bz,B_)):CA=sum(C9)/AD;Bs[C8]+=CA;Bt[C8]+=sum((A-CA)**2 for A in C9)/(AD-1)/AD
	A0=[Bs[A]/AZ for A in range(5)];A1=[q.sqrt(Bt[A])/AZ for A in range(5)];U=[A0[A]+3.78*A1[A]for A in range(5)];CB,CC,Q,Q,Q,Di=M.build_exact_int_geom(AT);Ab=Bg[_F];B9,CD,BA,Dj=Ab['wa'],Ab['wb'],Ab['ra0'],Ab['rb0_ga'];AG=B9*int(round(BA*BA))*Di;Dk=AT['GA'];o=[[_A]*6 for A in range(6)]
	for G in range(6):
		for O in range(G+1):CE=Dk[G][O]-sum(o[G][A]*o[O][A]for A in range(O));o[G][O]=q.sqrt(CE)if G==O else CE/o[O][O]
	AH=[[_A]*6 for A in range(6)]
	for G in range(6):
		AH[G][G]=_C/o[G][G]
		for O in range(G):AH[G][O]=-sum(o[G][A]*AH[A][O]for A in range(O,G))/o[G][G]
	Dl=[[A for A in B0 if A[2]==B]for B in range(3)];Dm=[[A for A in B1 if A[2]==B]for B in range(3)];Dn=[(AW(3,A),AW(5,A))for A in range(3)];A2=q.sumprod;Ac=lambda mat,v:v[0]*A2(mat[0],v)+v[1]*A2(mat[1],v)+v[2]*A2(mat[2],v)+v[3]*A2(mat[3],v)+v[4]*A2(mat[4],v)+v[5]*A2(mat[5],v)
	def CF(v):A=[sum(v[B]*AU[A][B][0]for B in range(6))**2+sum(v[B]*AU[A][B][1]for B in range(6))**2 for A in range(3)];B=A[0]+A[1]+A[2];return A[0]/B,A[1]/B,A[2]/B
	def Do(eb,sc_by_c):
		A=eb;E=0 if A[0]>=A[1]and A[0]>=A[2]else 1 if A[1]>=A[2]else 2;C,D=Dn[E];F=J[C][0]*A[0]+J[C][1]*A[1]+J[C][2]*A[2];G=J[D][0]*A[0]+J[D][1]*A[1]+J[D][2]*A[2]
		for B in sc_by_c[E]:
			if B[3]-1e-12<=F<=B[4]+1e-12 and B[5]-1e-12<=G<=B[6]+1e-12:return B[1]
	A3=A4=A5=Ad=0;Dp=Bu.gauss
	while Ad<2000:
		BB=[Dp(0,1)for A in range(12)];CG=Aa()**(_C/12.)/q.sqrt(sum(A*A for A in BB));Ae=[int(round(sum(AH[B][A]*BB[B]*CG*BA for B in range(A,6))))for A in range(6)];u=[int(round(sum(AH[B][A]*BB[6+B]*CG*Dj for B in range(A,6))))for A in range(6)]
		if not any(Ae)or not any(u):continue
		BC=B9*Ac(CB,Ae);BD=CD*Ac(CB,u)
		if BC+BD>AG or 20*BC>17*AG or 20*BD>17*AG:continue
		if any(B9*Ac(CC[A],Ae)+CD*Ac(CC[A],u)<0 for A in range(6)):continue
		Ad+=1;N=BC/AG;AI=BD/AG;BE=CF(Ae);AL=CF(u);Dq=[J[A][0]*BE[0]+J[A][1]*BE[1]+J[A][2]*BE[2]for A in range(6)]
		for(A6,Dr,g)in((h,Dl,M.K_RAD_B1A),('2',Dm,M.K_RAD_B1B)):
			CH=Do(AL,Dr)
			if CH is _B:
				if A6==h:A3+=1;A5+=1
				else:A4+=1
				continue
			Y=_A;p=min(R,_C-N);CI=_E
			for A in range(6):
				BF=N*Dq[A];Af=CH[A]
				if BF<_A:
					if Af<=_A:CI=_D;break
					CJ=-BF/Af
					if CJ>Y:Y=CJ
				elif Af<_A:
					CK=BF/-Af
					if CK<p:p=CK
			if not CI or Y>p:
				if A6==h:A3+=1;A5+=1
				else:A4+=1
				continue
			if AI<=F:
				CL=min(F,Bn(min(F,p)*g/e)*(e/g));Ds=_A if Y<=_A else Bo(Y*g/e)*(e/g)
				if not(Y<=F and AI<=CL+1e-12):
					if A6==h:A3+=1
					else:A4+=1
				if A6==h and not(Y<=F and Ds-1e-12<=AI<=CL+1e-12):A5+=1
			else:
				CM=min(R,F+Bn((min(R,p)-F)*g/f)*(f/g));Dt=F if Y<=F else F+Bo((Y-F)*g/f)*(f/g)
				if not(p>F and AI<=CM+1e-12):
					if A6==h:A3+=1
					else:A4+=1
				if A6==h and not(p>F and Dt-1e-12<=AI<=CM+1e-12):A5+=1
	_,_,Du=P(BK,BL,{7:t+8*Ai,12:8*s,13:j,14:j+8*W,20:8*(s//2),22:1},{});A7=max((CU-1)/W,(Du-1)/W);CN=(CX-1)/W;CO=(Cb-1)/128.;Dv=U[0]<=M.S_B1A_SEC and U[1]<=M.RUNS_B1A_SEC and U[2]<=M.S_SC_SEC and U[3]<=M.S_B1B_SEC and U[4]<=M.RUNS_B1B_SEC;Dw=L==0 and BP and A7<=3.82 and A7+CN<=M.C_LIST_B1 and A7+M.B2_PREFIX_MULT*BQ<=M.C_LIST_B2 and CO*2.<=1.035 and Ba<=M.C_B1_ROW_RUN and B2==Ah.N_SEC==M.N_SEC_B1A and Bk==M.N_SEC_B1B and Bi==Az(A_)and Bj==Az(A_)and Ah.SEC_PAD==1+B2*128 and Dv and Ad==2000 and A3==0 and A4==0 and A5==0;return E(ok=Dw,errs=L,list_p1_ir=C(A7,4),list_b1_total_ir=C(A7+CN,4),list_b2_rates=CY,list_b2_total_ir=C(A7+M.B2_PREFIX_MULT*BQ,4),list_b2_e2e_consumer_ok=BP,bcast_ir_per_16b=C(CO*2.,5),b1_row_sec_ir=C(Ba,4),b1_row_sec_e2e_ok=BZ,inv64_odd_ops=len(Bb),inv64_odd_x3_hex=hex(As),inv64_odd_errs=Ar,ntt_s0_emu_errs=v,ebody_ops=len(Av),delta2_12x12_sectors=B2,delta2_2x2_sectors=Bk,delta2_areas_exact=[a(Bi),a(Bj)],mc_samples=AZ*AD,mc_strata=AZ,mc_z=3.78,mc_s_b1a=E(mean=C(A0[0],5),se=C(A1[0],5),ub=C(U[0],5),cap=M.S_B1A_SEC),mc_runs_b1a=E(mean=C(A0[1],3),se=C(A1[1],3),ub=C(U[1],3),cap=M.RUNS_B1A_SEC),mc_s_sc=E(mean=C(A0[2],5),se=C(A1[2],5),ub=C(U[2],5),cap=M.S_SC_SEC),mc_s_b1b=E(mean=C(A0[3],5),se=C(A1[3],5),ub=C(U[3],5),cap=M.S_B1B_SEC),mc_runs_b1b=E(mean=C(A0[4],3),se=C(A1[4],3),ub=C(U[4],3),cap=M.RUNS_B1B_SEC),jointvor_lattice_pairs=Ad,fn_b1a=A3,fn_b1b=A4,fn_sc=A5)
def main():
	Bx='boot_2gate_mono';Bw='boot_dp_surv_exact_nl_se';Bv='boot_dp_surv_exact_nl';Bu='kernels_pt.s';Am='shipped_all_on';AV='p_min';AI='lf';f='exc';W=time.time();B1=sys.stdin.read().strip()if not sys.stdin.isatty()else'';Q=json.loads(B1)if B1 else{};H=Q.get(s,'default');L=json.loads((i/Ap).read_text());K=L['track']
	if H=='filtsim':AQ=N(Q.get('log2U',17));AW=N(Q.get('seed',945));AX=V.verify_live_filtsim_z6(log2U=min(y(AQ,10),19),seed=AW,W_target=19,check_kernel=AQ<=17,texc_abs=Q.get('texc'));T(json.dumps(E(track=K,part=H,checks_ok=AX[D],all_ok=AX[D],live_filtsim_z6=AX,elapsed_s=C(time.time()-W,3))));return
	if H=='ablation':
		CB=M.load_data()[G];import stor_bound as B;from fractions import Fraction as BI
		def By(sec=1,lst=1,em7=1,pt=1,lla=1,c47=1,v50=1,v51=1,v52=1,v53=1,v54=1,v55=1,v61=1,v62=1,v63=1,sm_crt=1,v65=1,boot3g=1,v66=1,ct544=1,v68=1,v69=1,pj719=1,canon=1,v70=1,q2=1,lam4=1,f067=1,exc394=1,lslab=1):
			J='p_lat';I='p_mid';H='lx2';G='lg';F='slack';D='p_cut';L=M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON,M.C_HIT_LO,M.C_SCAN_G8,M.C_B1_ROW,M.C_B1C_ROW,M.PT_FB_EXC,M.OP[D],M.OP[F],DESC.BOOT_2GATE_ON,B.Y,M.OP[f],M.NC27,M.C_SRT_G_LEAF,M.C_UNIT_5,M.K5_CAP,M.KH_G_CAP,M.TEXC_REL,M.OP[AI],M.P_B1_SPLIT,M.K5_LLA,M.C_LAT_LLL,M.PT_BUILD_IR,M.OP[G],M.OP[H],M.OP[AV],M.OP[I],M.OP[J],M.W_ROW,M.C_LAT_EXC,M.NU_SW_CAP,M.NU_L_CAP,B.R_A_MAX,B.EPS_OR_MAX,B.E8_INNER_SHELLS,B.B,B.E,B.STAGEB_G_SP,B.F_NODE_SP,DESC.SIEVE_HIT,DESC.PAIR_SETUP,DESC.FIX_LLL,M.SM_CRT_ON,DESC.BOOT_TAU2,DESC.BOOT_KM,DESC.BOOT_3GATE_ON,DESC.BOOT_KM1,DESC.BOOT_TAU15,DESC.CT_CUT,DESC.BOT_R,M.CANON_EXACT_ON,Bn.PJ719_ON,DESC.BOUND_CELL_Q2_ON,DESC.G_HI_ONE_ON,M.LA_MONT4_ON,M.F0_67_ON,M.C_SCAN_ZERO
			if not sec:M.S_B1A_SEC=_H;M.RUNS_B1A_SEC=_H;M.S_B1B_SEC=_H;M.RUNS_B1B_SEC=_H;M.S_SC_SEC=_H;M.B1_PREF_COV=1.008
			if not lst:M.C_LIST_B1=24.7;M.C_LIST_B2=40.75
			if not em7:M.C_LAT_EMIT=6.75;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not c47:M.C_HIT_LO=2.828;M.C_SCAN_G8=201./1024.;M.C_LAT_EMIT=5.821;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not v50:M.C_LIST_B1=9.02;M.C_B1C_ROW=57.;M.C_HIT_LO=1.83;M.C_LAT_APPLY=1.331;M.C_LAT_EMIT=5.681;M.C_LAT_LEAF=7.012;M.PT_FB_EXC=.025;M.OP[D]=4e1;B.Y=1<<30
			if not v51:M.C_LAT_EMIT=4.629;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY;M.PT_FB_EXC=.028;M.OP[D]=4e1;B.Y=1<<30
			if not q2:DESC.BOUND_CELL_Q2_ON=_G
			if not lam4:M.LA_MONT4_ON=_G
			if not f067:M.F0_67_ON=_G;M.C_SCAN_ZERO=.4
			if not exc394:M.OP[f]=.041;M.OP[D]=37.;M.C_LAT_EMIT=5.038;M.C_LAT_LEAF=6.298;M.PT_FB_EXC=.049;M.PT_BUILD_IR=2.**30.52;B.R_A_MAX=BI(415,1)
			if not lslab:DESC.SIEVE_HIT=10.26
			if not v70:M.OP[AI]=64.;M.OP[G]=64.;M.OP[H]=64.;M.OP[f]=.075;M.OP[AV]=20;M.OP[I]=42.;M.OP[J]=42.;M.TEXC_REL=6e-06;M.NU_SW_CAP=8e-06;M.NU_L_CAP=8e-06;M.C_LAT_EMIT=4.726;M.C_LAT_LEAF=5.986;M.PT_FB_EXC=.048;M.PT_BUILD_IR=2.**30.57;M.C_LAT_LLL=2.**30.66
			if not pj719:Bn.PJ719_ON=_G
			if not canon:M.CANON_EXACT_ON=_G
			if not v69:M.OP[f]=.105;M.TEXC_REL=1e-05;M.NU_SW_CAP=1.25e-05;M.NU_L_CAP=1.25e-05;M.NC27=1e-06;M.C_LAT_EMIT=4.602;M.C_LAT_LEAF=5.862;M.PT_FB_EXC=.054;M.PT_BUILD_IR=2.**30.64
			if not v68:M.OP[f]=.125;M.C_LAT_EMIT=4.524;M.C_LAT_LEAF=5.784;M.PT_FB_EXC=.057;M.PT_BUILD_IR=2.**30.84
			if not ct544:DESC.CT_CUT=55.;DESC.BOT_R=69;DESC.G_HI_ONE_ON=_G
			if not v66:M.OP[f]=.15;M.OP[D]=38.;M.OP[I]=43.;M.OP[J]=43.;M.P_B1_SPLIT=34.;M.C_LAT_EMIT=4.474;M.C_LAT_LEAF=5.734;M.PT_FB_EXC=.048;M.PT_BUILD_IR=2.**30.84;DESC.CT_CUT=55.;DESC.BOT_R=69
			if not boot3g:DESC.BOOT_3GATE_ON=_G;DESC.BOOT_KM=60;DESC.BOOT_TAU2=74e1
			if not v65:M.OP[f]=.175;M.C_LAT_EMIT=4.37;M.C_LAT_LEAF=5.63;M.PT_FB_EXC=.044;DESC.BOOT_3GATE_ON=_G;DESC.BOOT_KM=60;DESC.BOOT_TAU2=74e1
			if not sm_crt:M.SM_CRT_ON=_G
			if not v63:M.OP[f]=.23;M.C_LAT_EMIT=4.284;M.C_LAT_LEAF=5.544;M.PT_FB_EXC=.049;M.SM_CRT_ON=_G;DESC.BOOT_3GATE_ON=_G;DESC.BOOT_KM=60;DESC.BOOT_TAU2=84e1
			if not v62:M.OP[f]=.25;M.W_ROW=22.5;M.NU_SW_CAP=7.2e-05;M.NU_L_CAP=7.2e-05;M.TEXC_REL=5.5e-05;M.K5_CAP=8.1;M.NC27=7e-06;M.K5_LLA=2.85;M.C_LAT_LLL=2.**30.66;M.C_LAT_EXC=2.**31.68;DESC.SIEVE_HIT=10.6;DESC.PAIR_SETUP=65888196.;DESC.FIX_LLL=402e9
			if not v61:M.OP[AI]=62.1;M.OP[G]=61.5;M.OP[H]=61.5;M.OP[f]=.508;M.OP[AV]=24;M.OP[D]=38.9;M.OP[I]=44.;M.OP[J]=44.;M.OP[F]=111.5;M.W_ROW=100.5;M.NC27=1.5e-05;M.K5_LLA=1.65;M.K5_CAP=8.;M.TEXC_REL=.000115;M.NU_SW_CAP=.00016;M.NU_L_CAP=.00016;M.C_LAT_EMIT=3.845;M.C_LAT_LEAF=5.105;M.PT_FB_EXC=.039;M.PT_BUILD_IR=2.**31.23;M.C_LAT_LLL=2.**32.82;M.C_LAT_EXC=2.**31.83;B.Y=1<<29;B.R_A_MAX=BI(553,1);B.EPS_OR_MAX=BI(35,10000);B.E8_INNER_SHELLS=33;B.B=13;B.E=50;B.STAGEB_G_SP=64388;B.F_NODE_SP=8913729388276375
			if not v55:M.OP[AI]=61.5;M.OP[f]=.56;M.OP[F]=111.;M.OP[D]=39.;M.C_LAT_EMIT=3.9;M.C_LAT_LEAF=5.16;M.PT_FB_EXC=.031;M.NC27=4e-05;M.C_SRT_G_LEAF=45225.;M.C_LAT_LLL=2.**34.5;M.PT_BUILD_IR=2.**31.6;M.C_LIST_B1=6.78;M.P_B1_SPLIT=35.;M.K5_LLA=1.25
			if not v54:M.OP[f]=.64;M.C_LAT_EMIT=3.92;M.C_LAT_LEAF=5.18;M.NC27=6.3e-05;M.PT_FB_EXC=.036;M.C_SRT_G_LEAF=45225.;M.C_UNIT_5=6.71;M.K5_CAP=8.7;M.KH_G_CAP=.17;M.TEXC_REL=.000145
			if not v53:M.OP[f]=.72;M.C_LAT_EMIT=3.997;M.C_LAT_LEAF=5.257;M.NC27=6.1e-05;M.PT_FB_EXC=.03
			if not v52:M.C_HIT_LO=1.81;M.C_B1_ROW=49.;M.C_B1C_ROW=33.;M.C_LAT_EMIT=4.37;M.C_LAT_APPLY=1.272;M.C_LAT_LEAF=5.642;M.OP[F]=112.6;DESC.BOOT_2GATE_ON=_G;B.Y=1<<30
			M.PT_ON=AK(pt);M.LLA_ON=AK(lla);M._DESC_CACHE.clear();M.Am.clear()
			try:A=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.)
			finally:M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON,M.C_HIT_LO,M.C_SCAN_G8,M.C_B1_ROW,M.C_B1C_ROW,M.PT_FB_EXC,M.OP[D],M.OP[F],DESC.BOOT_2GATE_ON,B.Y,M.OP[f],M.NC27,M.C_SRT_G_LEAF,M.C_UNIT_5,M.K5_CAP,M.KH_G_CAP,M.TEXC_REL,M.OP[AI],M.P_B1_SPLIT,M.K5_LLA,M.C_LAT_LLL,M.PT_BUILD_IR,M.OP[G],M.OP[H],M.OP[AV],M.OP[I],M.OP[J],M.W_ROW,M.C_LAT_EXC,M.NU_SW_CAP,M.NU_L_CAP,B.R_A_MAX,B.EPS_OR_MAX,B.E8_INNER_SHELLS,B.B,B.E,B.STAGEB_G_SP,B.F_NODE_SP,DESC.SIEVE_HIT,DESC.PAIR_SETUP,DESC.FIX_LLL,M.SM_CRT_ON,DESC.BOOT_TAU2,DESC.BOOT_KM,DESC.BOOT_3GATE_ON,DESC.BOOT_KM1,DESC.BOOT_TAU15,DESC.CT_CUT,DESC.BOT_R,M.CANON_EXACT_ON,Bn.PJ719_ON,DESC.BOUND_CELL_Q2_ON,DESC.G_HI_ONE_ON,M.LA_MONT4_ON,M.F0_67_ON,M.C_SCAN_ZERO=L;M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),succ_decl=A['succ_decl'],gate_K=A[AO],collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][AL],6),lat_b2=C(A[U][Ar],6),cof=C(A[U]['cof'],6))
		Bz=E(shipped_all_on=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),LOCAL_SLAB_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0),v75_all_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0),BOUND_CELL_Q2_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1),LA_MONT4_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1),F0_67_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1),v75_exc394_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1),v73_all_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0),PJ719_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1),CANON_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1),v69_exc_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1),v69_all_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,1,1,1,1,1),CT544_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,0,1,1,1,1,1),v68_all_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,1,1,1,1,1),BOOT_3G_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1),v65_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,1,1,1,1,1),SM_CRT_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1),v63_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v62_off=(1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v61_off=(1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v55_off=(1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v54_off=(1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v53_off=(1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v52_off=(1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v51_off=(1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1),v50_off=(1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),C47_RPN_off=(1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),SECTORS_off=(0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),LISTS_LS64_off=(1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),EMIT7_off=(1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),PT_off=(1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1),L_LA_off=(1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1));g={A:By(*B)for(A,B)in Bz.items()};AY=lambda k:g[k][n];t=E(shipped_equals_declared=r(AY(Am)-z(L[n]))<=2.5e-09 and g[Am]['succ_decl']==L[B4]and g[Am]['gate_K']==L['gate_K'],each_switch_lowers_the_claim_from_all_on=b(AY(Am)<AY(A)for A in g if A!=Am));h=V.verify_live_bareiss_12d_lll(seed=20261120);BJ=DESC.verify_descbk_constants(M,a(i/AM),h);t['descbk_constants_ok']=BJ[D];T(json.dumps(E(track=K,part=H,checks_ok=b(t.values()),all_ok=b(t.values()),descbk_constants=BJ,ablation_checks=t,ablation=g,elapsed_s=C(time.time()-W,3))));return
	if H==At:
		B_=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Ac={A:getattr(DESC,A)for A in DESC.DESCBK_TYPED}
		def C0(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][AL],6),constants_off=list(off))
		BK=Q.get('which','a');BL=[A0,Au,'PAIR_off','FIXB_off','OMEGA_off']if BK=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];g={A:C0(DESC.DESCBK_TYPED if A==Au else()if A==A0 else B_[A[:-4]])for A in BL};t=E(shipped_equals_declared=r(g[A0][n]-z(L[n]))<=2.5e-09,each_item_off_raises_the_claim=b(g[A0][n]<g[A][n]for A in BL if A!=A0 and any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in g[A]['constants_off'])),constants_restored_after_the_states=b(getattr(DESC,A)==Ac[A]for A in Ac));T(json.dumps(E(track=K,part=H,which=BK,checks_ok=b(t.values()),checks=t,states=g,typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=Ac,note='DESCBK layer (DESC.DESCBK_*): PAIR_SETUP, FIX_LLL, OMEGA_BITS (three of its seven constants) are the values the package proves, the others keep their typed values; descbk_constants_ok checks each against the count or worst case the package computes. States: all_on, all_off (all typed), X_off. Variants (input which): a = all_on, all_off, PAIR_off, FIXB_off, OMEGA_off; b = all_on, IDEAL_off, SCANZERO_off, HIT_off',elapsed_s=C(time.time()-W,3))));return
	if H==A7:
		Y=V.verify_swar_sb_u7_and_stageB();I=Bn.verify_v32_all(M,a(i/AM),seed=20261123);O=Aa.verify_v25_upgrades(seed=20261122);A9=V61.verify_ntt55_harvey4p(a(i/Bu));V75BM=V61.verify_v70_bound_and_mont4(a(i/Bu));V77LS=V61.verify_v77_local_slab_sieve(a(i/Bu));C1=N.from_bytes(os.urandom(2),'big')%256;BM=A5.replay([C1]);e=E(swar_sb_u7_pure_int_and_stageB_ok=Y[D]and Y['det_occ_bound_ok']and Y['p14_zero_gcd_gm_ok']and Y[Av]and Y['flat_array_zero_dict_build']and Y['flat_sbu7_exact_ok']and Y['zero_sort_exact_ok']and Y['exact_slot_cutoff_M_t']and not Y['qa_stored_in_record'],v32_upgrades_ok=I[D]and I['adic3_exact'][D]and I['ntt3_split_proto_errs']==0 and I['ctail_lazy_errs']==0 and I['bfi_b2_errs']==0 and I['delta_b1_errs']==0 and I['u16_range_ok']and I['sf_uses_survivor_upper_ok']and I['scan8_u16_errs']==0 and I['b1_delta_ops_ok']and I['boot_df_tree_ok']and I['srt_g_leaf_ok']and I['mul_kar_sb_ok']and I['v37_ntt_ok']and I['v39_emit8_ok']and I['v40_descent_ok']and I['step1_tab_8192_inv_errs']==0 and I['rho_tail_ok']and I['ret2d_per_prime_errs']==0 and I['ret2d_mc_ok']and I['exact_w2d_ok']and I['ls64_kernels_ok'],v25_upgrades_ok=O[D]and O['b1_e2e'][D]and O['lat_apply_e2e'][D]and O['a0_chord_kta_errs']==0 and O['a0_chord_ai_order_errs']==0 and O['cone3_s35_alg_ok']and O['cone3_bijection_errs']==0 and O['fd_rem0_u40_errs']==0 and O['tbnz14_single_slot_errs']==0 and O['sh17_x4_var_ks_errs']==0 and O['b0_floor_div_nest_errs']==0 and O['row_capacity_guard_errs']==0 and O['dummy_sink_disjoint_ok']and O['init_scan8_readonly_errs']==0 and O['v28_wheel_ok'],ntt55_harvey4p_ok=A9[D],v75_bound_q2_and_mont4_ok=V75BM[D],v77_local_slab_sieve_ok=V77LS[D],boot_dp_random_lattice_replay_ok=BM[D]);X=b(e.values());T(json.dumps(E(track=K,part=H,checks_ok=X,all_ok=X,checks=e,swar_sb_u7_stageB=Y,v32_upgrades=I,v25_upgrades=O,ntt55_harvey4p=A9,v75_bound_q2_and_mont4=V75BM,v77_local_slab_sieve=V77LS,boot_dp_replay=BM,elapsed_s=C(time.time()-W,3))))
		if not X:raise A6(1)
		return
	if H=='pt':
		u=Ao.pt_full(a(i),hb=N(Q.get(Aw,0))or 5);T(json.dumps(E(track=K,part=H,checks_ok=u[D],all_ok=u[D],pt=u,elapsed_s=C(time.time()-W,3))))
		if not u[D]:raise A6(1)
		return
	if H=='dag_survivors':DESC.DAG_SURV_X=2.;AR=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.);T(json.dumps(E(track=K,part=H,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(AR[c],6),exp_run=C(AR[S],6),two_dag=C(AR[G]['two_dag'],4),two_logs=C(AR[G]['two_log'],4)),elapsed_s=C(time.time()-W,3))));return
	if H in(AN,Ax):AA=N(Q.get('u',-3));AA=AA if a(AA)in AJ.load()else-3;BN=256 if H==AN else AJ.load()[a(AA)]['n'];AB=min(y(N(Q.get('j0',0)),0),BN-1);AS=min(y(N(Q.get('n',4)),1),8 if H==AN else 40,BN-AB);u=A5.replay(list(Ab(AB,AB+AS)),full=R)if H==AN else AJ.replay(AA,list(Ab(AB,AB+AS)));T(json.dumps(E(track=K,part=H,checks_ok=u[D],replay=u,elapsed_s=C(time.time()-W,3))));return
	if H=='boot_evidence':
		BO=A5.rough_med_audit(Ab(4),1<<20);BP=A5.joint_ea_mini_audit(-3,40);BQ=A5.joint_ea_mini_audit(5,20);AC=AK(BO[D]and BP[D]and BQ[D]);T(json.dumps(E(track=K,part=H,checks_ok=AC,prod_rough_16_20=BO,mini_joint_ea_m3=BP,mini_joint_ea_p5=BQ,elapsed_s=C(time.time()-W,3))))
		if not AC:raise A6(1)
		return
	if H=='hx':AQ=N(Q.get('log2U',15));AW=N(Q.get('seed',901));C2=N(Q.get('m',10));AS=N(Q.get('n',8));AD=An.run_hx_1d_kernel_z6(log2U=min(y(AQ,11),17),seed=AW,m=C2,n=AS);Z.HT_SEED_BASE=N(Q.get(Aw,0))or 5;BR=Z.verify_v20_lat_b2_and_srt(seed=20261121);BS=verify_s3a_c6_and_sectors(a(i/AM));BT=AK(AD[D]and BR[D]and BS[D]);T(json.dumps(E(track=K,part=H,checks_ok=BT,all_ok=BT,hx_z6=AD,v20_lat_b2_and_srt=BR,s3a_c6_kernels_and_sectors=BS,elapsed_s=C(time.time()-W,3))));return
	AE=H==Ay;AF=M.verify_tower_algebra_and_crt()if not AE else j;k=M.verify_exhaustive_fd(R2=5e1)if not AE else j;BU=Aa.verify_nonprim_hnf_witnesses()if not AE else j;A3=V.verify_12d_descent_lattices()if AE else j
	if AE:
		AG=V.verify_c6_pgf_and_hea_campaign();AH=DESC.verify_deg8_dispersion_and_prod_yield(seed=20261120);v=AZ.verify_c6_adaptive_h5_live();H5C=AZ.verify_h5c_omitted_incidence();BV=V.verify_live_trim_pair();BW=DESC.verify_v40_descent(M,Bn._count_segs(a(i/AM)));e=E(v40_descent_ok=BW[D],h5c_omitted_incidence_ok=H5C[D]and DESC.G_HI_ONE_ON,descent_12d_lattices_24sq_24boot_ok=A3[D]and A3['prenorm_gate_uniform_ok']and A3['all_24_sq_reduced_live_by_bareiss_910']and A3['all_24_boot_bareiss_910_certified']and A3['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=AH[D]and AH['tower_u5_p27631_r27481_deg8_frec_verified']and AH['all_100_above_fb_1024']and AH['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=v[D]and v['strict_k1_zero_retry_protocol']and v['live_k1_zero_retry_ok']and v['live_witnesses_replayed']==3 and v['after_fail_total']==1856 and v['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=AG[D]and AG['exact_ideal_primitivity_checked']and AG['live_4_depth2_2hop_chains_exact']and AG['unified_bareiss_910_used'],live_trim_pair_ok=BV[D]);X=b(e.values());T(json.dumps(E(track=K,part=H,checks_ok=X,all_ok=X,checks=e,descent_12d_lattices=A3,deg8_dispersion_and_prod_yield=AH,c6_adaptive_h5_live=v,h5c_omitted_incidence=H5C,c6_pgf_campaign=AG,live_trim_pair=BV,v40_descent=BW,elapsed_s=C(time.time()-W,3))))
		if not X:raise A6(1)
		return
	C3=V.verify_trim_pairs();q=AZ.verify_h3_scaling_and_nu_h();BX=V.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);AT=V.verify_live_genuine_c6_relation_filter(seed=20261120);Ai=AZ.verify_split_crt_norms_and_mp_rt(seed=20261120);p=V.verify_live_filtsim_ladder(seed=945);AD=An.run_hx_1d_kernel_z6(log2U=15,seed=901,m=10,n=8);h=V.verify_live_bareiss_12d_lll(seed=20261120);A4=DESC.verify_live_z6_la_kernels(seed=20261120);w=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120);A9=V61.verify_ntt55_harvey4p(a(i/Bu));V75BM=V61.verify_v70_bound_and_mont4(a(i/Bu));V77LS=V61.verify_v77_local_slab_sieve(a(i/Bu));H5C=AZ.verify_h5c_omitted_incidence();BY=V.verify_crt_sm_r2();Z.HT_SEED_BASE=N(Q.get(Aw,0))or 1+N.from_bytes(os.urandom(2),'big')%16;x=Z.verify_ht_256orb(k_live=4);Aj=Ao.pt_light(a(i));BZ=Aa.verify_ht_pool(x);C4=A5.alpha16();Ba=AJ.stats();C5=E(status=A1,how_to_run={s:Ax,'u':5,'j0':0,'n':40},note='regenerates stored miniature lattices j0..j0+n-1 of tower u (-3 or 5) from scratch and compares them with the stored records');A=M.compute_ledger(track=K,use_db=R,c_tail_z6=364.);Bb=Bn.verify_exact_w2d_default(M);Bc=Bn.verify_ls64_kernels(a(i/AM),full=_G);C6=E(status=A1,how_to_run={s:'hx'});Bd=DESC.verify_cells_theta(M.load_data()[G]);Be=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);A2=M.load_data()[_J];C7=A2['bins'];C8=A2['nonprim_bins'];C9=sum(A[2]for A in C7)==A2[Az]and sum(A[1]for A in C8)==A2[A_]and A2['n_in']==2000000 and A2[Az]+A2[A_]==2000000 and BU[D];Bf={};Bg=R
	for(Bh,Bi)in L[m].items():Bj=A[m][Bh];AC=Bj<=z(Bi)+1e-12;Bf[Bh]=E(computed=C(Bj,9),declared=Bi,ok=AC);Bg&=AC
	CA=p[D]and A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28']['n']>=4 and p[A8][B0]>A[P][Ad][B0]and p[A8]['N_l_U']>A[P][Ad]['N_l_U']and p[A8]['tab_r']<M.TAB_R_CAP;Ak,CC=Z.fp_prices_from_kernels(a(i/AM));Bk=E(counted_k0_to_k10=Ak,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=b(0<=Ak[A]<=Z.FP_CL[A]for A in Ab(11))and Z.FP_CL[11]>=y(Ak[2:]));Bl=Z.wheel_prices_from_kernels(a(i/AM));Bm=E(counted=Bl,charged=Z.WHEEL_OPS,match=b(0<=Bl[A]<=Z.WHEEL_OPS[A]for A in Z.WHEEL_OPS));Bo=DESC.verify_descbk_constants(M,a(i/AM),h);e=E(fp_node_prices_counted_from_kernels_ok=Bk['match']and Aj['prices'][D],wheel_prices_counted_from_kernels_ok=Bm['match'],algebra_sigma_w_and_crt_ok=AF[D]and AF['ntt3_shoup_butterfly_ok']and AF['ntt3_garner_crt_ok']and AF['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=k[D]and k[Av]and k['sigma_inv_exact']and k['max_order_dedekind_ok']and k['exact_frac_enum_ok']and k['certified_interval_ok']and k['global_hexagon_proof_ok']and k['unit_index1_proved'],lattice_b2_ht256_ok=x[D]and x['prod_256orb_exact_rejection_ht']and x['prod_256orb_uniform_random_root_choice']and x['prod_256orb_count']in(128,256)and x['prod_256orb_pt_fallback_orbits']==0,h3_scaling_and_nu_h_ok=q[D]and q['fixed_instance_deterministic_h3']and q['zero_loss_filtsim_ok']and q['all4_monotone_20_27']and q['hist_v4_exact_ok']and q['fg_dens_ok']and q['u_ram_all_lt_2p30'],trim_pairs_ok=C3[D],live_pool_hnf_subsample_ok=BX[D],live_genuine_c6_rel_filter_ok=AT[D]and AT[Ae]==0 and AT[B2]==0,split_crt_norms_and_mp_rt_ok=Ai[D]and Ai['chained_1pass_b2_errs']==0,unplanted_5sm_bw_dlp_and_schur_ok=AD[D],live_bareiss_12d_lll_limb_ok=h[D]and h['inductive_sr_inv_ok']and h['input_uniform_wc_proved']and h['pair_setup_p59_proved']and h['lat_b2_p61_proved'],live_z6_la_5limb_barrett_ok=A4[D]and A4['unit4_v4_expand_ok']and A4['unit4_8vec_ok']and A4['unit4_8vec_u64_idx_43b_ok']and A4['unit4_8vec_realistic_ir']<=M.C_UNIT_5,live_mont5_cios_and_suyama12_ecm_ok=w[D]and w['mont2_32_exact_ok']and w['mont5_32_exact_ok']and w['lehmer32_exact_ok']and w['all_L_5_100_below_budget']and w['ecm_1rung_t2_ok'],descbk_constants_ok=Bo[D],pool_all_active_200k_ok=C9,filtsim_8scale_ladder_ok=CA,live_filtsim_z6_and_wmid_ok=p[D]and p['dim_monotonic_17_to_18']and p['w_mid_monotone_to_zero_ok']and p['w_mid_prod_per_side_zero'],live_64row_pure_k1_boole_wald_dag_ok=A[G][D]and A[G]['nodes']==250 and A[G]['mode']=='pure_k1_boole_wald_iid_dp_boot'and A[G]['p0_floor']==.001 and A[G]['p0_min']>=.001 and A[G][Aq]<=.6 and A[G]['e_runs_per_log']<=2.5 and A[G]['mu_min']>=5e2 and A[G]['p0_max']<=.005 and A[G]['p_node_abort']==_I and A[G]['p_repeat_loss']==_I and A[G]['p_descent_fail']==_I and A[G]['desc_cap_log2']==112.,rows_ok=Bg,exp_run_ok=A[S]<=z(L[S])and l.log2(sum(2.**z(A)for A in L[m].values()))<=z(L[S])and l.log2(_H+A[AO]/(1<<64)*2.**z(L[S]))<=z(L[n]),success_ok=A[B3]>=z(L[B4])and A['succ_decl']==L[B4],gate_K_ok=A[AO]==L['gate_K']and A['gate_passes']and A['gate_prev_fails'],claim_ok=A[c]<=z(L[n])and N(A[Af])<=N(L[Af]),ram_ok=A[F][B5]<=96.9199 and A[F][B5]<1e2 and A[F]['peak_global_ram_cap_log2']<=96.9199 and A[F][d][D]and A[F]['n_sc_nodes_exp']==47 and A[F]['cs_blocks_max']<1<<26 and A[B6]['storage_cap_abort']==_I and A[F][B7]<=63.9191 and A[F][B8]<=63.8242 and A[F][B9]<=50.4512 and A[F]['score_arena_log2']<64. and A[F][BA]<=61.2 and A[F][BB]<=56.7 and A[F][d][Ah]['bcoord_node_lt_2_64']and A[P][BC]<=61.2187 and A[P]['fits_1own']and A[G][BD]<=60.3102 and r(A[G][BD]-C(l.log2(M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[G][Ag]<=63.3102 and r(A[G][Ag]-C(l.log2(8.*M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[F][d][Ah]['stageb_g_fits_ok']and A[F][d][Ah]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==8 and A[F][d]['f_node_L']==51 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP[AV],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.OP[AI],M.KH_F_CAP)/64.)and A[F][d][BF]<=63.9278 and A[F][d][Ah]['machine_lt_2_100']and y(A[F][B7],A[F][B8],A[F][B9],A[F][d][BF],A[F][BA],A[F][BB],A[P][BC],A[G][Ag])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool']['frac_reg'])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<47.,manifest_subbounds_ok=A[F]['log2_V']<=92.6 and 385.<=A[F]['Ra']<=415. and A[F]['Rb_GA']<=67e1 and A[U]['rep_lo']<=1.15 and A[U]['occ_sb']==_I and A[U]['hi_ap']==_I and A[U][Ar]<=4.25 and A[U][As]<=.85 and A[U]['scan_zero']<=.23 and A[U]['cof']<=.78 and A[U]['total']<=7.05,e8_denom_le_current_pop_ok=Z.E8_LOG2_V_LO<=A[F]['log2_V']-.05 and A[F]['log2_V']-l.log2(M.load_data()['pool_quad']['frac_reg'])>Z.E8_LOG2_V_LO and sum(R*(x['prod_256orb_draws_per_stratum']-1.)/(S-1.)*sum(Y/pv for(pv,Y,_)in T)/x['prod_256orb_draws_per_stratum']for(R,S,T)in x['prod_256orb_strata_ht'])<l.log(M.OP['lx2']/M.OP['p_lat']),peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<M.OP[f]);J=A[G];AU=E(A[m]);AU[AL]=J['boot_two_log_if_charge4'];J['claim_if_boot_charge_4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AU.values()))),6);AU[AL]=J['boot_two_log_if_survivors_x4'];J['claim_if_boot_survivors_x4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AU.values()))),6);e.update(pt_light_ok=Aj[D],ht_pool_replay_and_pooled_bound_ok=BZ[D],cells_exact_ok=Bd[D],boot_gate_knapsack_ok=Be[D],boot_kept_rule_ledger_ok=J['boot_dp_lattices']==256 and J['boot_charge']==2. and J['boot_dp_surv_monotone']and J['boot_dp_pair_loss']<.001 and J['boot_dp_first_moment_factor']-3.*J['boot_dp_first_moment_factor_se']>=o and J['boot_dp_first_moment_exact_nl']-3.*J['boot_dp_first_moment_exact_nl_se']>=o and J[Bv]+3.*J[Bw]<=2. and J[Bv]+3.*J[Bw]<=J[BG]/2. and J[BG]>=o,boot_mini_ratios_above_charge_ok=b(A['exhaustive']and A['tower_ok']and b(A['first_moment_ci95'][0]>=.5 and A['lattice_ci95'][0]>=.5 for A in A['by_L'].values())for A in Ba.values()));e.update(exact_w2d_default_ok=Bb[D],ls64_default_ok=Bc[D],ntt55_harvey4p_ok=A9[D],v75_bound_q2_and_mont4_ok=V75BM[D],v77_local_slab_sieve_ok=V77LS[D],h5c_omitted_incidence_ok=H5C[D]and DESC.G_HI_ONE_ON,boot_2gate_ok=J['boot_2gate_on']and J[Bx],boot_3gate_ok=J['boot_3gate_on']and J[Bx],crt_sm_r2_ok=BY[D]);X=b(e.values());Al=E(pt_light=Aj,ht_pool=BZ,exact_w2d_default=Bb,ls64_default=Bc,ntt55_harvey4p=A9,v75_bound_q2_and_mont4=V75BM,v77_local_slab_sieve=V77LS,h5c_omitted_incidence=H5C,crt_sm_r2=BY,s3a_c6_kernels_and_sectors=C6,descent_cells_theta=Bd,boot_gate_knapsack=Be,boot_dp_replay=E(status=A1,how_to_run={s:A7},note=AP),boot_dp_small_primes=C4,boot_mini_replay=C5,boot_mini_stats=Ba,track=K,part=H,checks_ok=X,all_ok=X,checks=e,algebra=AF,exhaustive_fd=k,swar_sb_u7_stageB=E(status=A1,how_to_run={s:A7},note=AP),v20_lat_b2_and_srt=x,fp_kernel_prices=Bk,wheel_kernel_prices=Bm,v25_upgrades=E(status=A1,how_to_run={s:A7},note=AP),v32_upgrades=E(status=A1,how_to_run={s:A7},note=AP),live_pool_hnf_subsample=BX,live_genuine_c6_rel_filter=AT,live_bareiss_12d_lll=h,live_mont5_cios_and_suyama12_ecm=w,live_z6_la_kernels=A4,descbk=Bo,nonprim_hnf_witnesses=BU,diagnostics_part=E(status=A1,checks=['descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],how_to_run={s:Ay},note='H5 scoped diagnostics (ADAPTIVE.md section 2) are not run in the default run (time limit); run them with part diagnostics'),h3_scaling_and_nu_h=q,split_crt_norms_and_mp_rt=Ai,live_filtsim_z6=p,hx_unplanted_5sm_bw=AD,ledger=E(rows=Bf,exp_run=C(A[S],9),exp_run_decl=L[S],success=C(A[B3],8),success_decl=A['succ_decl'],success_decl_file=L[B4],gate_K=A[AO],gate_passes=A['gate_passes'],claim=C(A[c],9),claim_decl=L[n],score_numerator=L[Af],fail_terms=A[B6]),geometry=A[F],per_cell=A[U],la=A[P],descent=A[G])
	if H in(BH,'full'):Bp=M.compute_ledger(track=K,use_db=_G);Bq=M.compute_ledger(track=K,use_db=R,strict_per_owner=R,swar_probe=1e1);Br=M.compute_ledger(track=K,use_db=R,strict_per_owner=_G);Bs=M.compute_ledger(track=K,use_db=R,cap_scale=.8);Bt=M.compute_ledger(track=K,use_db=R,srt_g_cap=.3);Al[BH]=E(plain_dickman_rho=E(exp_run=C(Bp[S],6),claim=C(Bp[c],6)),conservative_lat_b2_plus10=E(exp_run=C(Bq[S],6),claim=C(Bq[c],6)),conservative_srt_030_cap=E(exp_run=C(Bt[S],6),claim=C(Bt[c],6)),flat_shared_arena_ref=E(exp_run=C(Br[S],6),claim=C(Br[c],6)),de_bruijn_tighter_cap=E(exp_run=C(Bs[S],6),claim=C(Bs[c],6)))
	Al['elapsed_s']=C(time.time()-W,3);T(json.dumps(Al))
	if not X:raise A6(1)
if __name__=='__main__':main()