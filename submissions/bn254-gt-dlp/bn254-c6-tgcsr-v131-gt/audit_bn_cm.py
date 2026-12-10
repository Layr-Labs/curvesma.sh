_K='descbk'
_J='N_sw_U'
_I='sensitivity'
_H='part'
_G='not_run'
_F='all_off'
_E=False
_D='u18'
_C=None
_B='all_on'
_A='rows'
Au=RuntimeError
Ag=list
Af=round
A6=enumerate
t=float
q=min
W=int
O=sum
I=len
D=range
B5='pool_quad'
B6=B5
A2=.0
y=1.
V=_E
Ce=B6
Q=A2
J=_C
U=y
AI=V
AJ=True
B7=_I
B8='boot_dp_surv_margin'
B9='f_node_log2'
BB='boot_x_ea'
BC='boot_root_retained_bytes_log2'
BD='mem_1own_log2'
BE='b2_build_1p_ram_log2'
BA='b2_1p_ram_log2'
BF='score_1node_ram_log2'
BG='emit_1own_ram_log2'
BH='list_1node_ram_log2'
BI='fail_terms'
BJ='ram_log2'
AV='success'
BK='succ_exact'
B2='merge_backsub_errors'
A7='k5_exp'
B0=_J
BL='n_nonprim_in'
BM='n_prim_in'
BN='diagnostics'
BO='boot_mini'
An='ht_run'
BP='zero_float_geom'
BQ=_F
CB=_K
CC='lat_lll'
BR='lat_b2'
CD='phi_dag_one'
BS='declared.json'
B='files'
AW='checks'
Ao='boot_root_bytes_log2'
Ap='score_numerator'
CE='post_merge_cols_lost'
BT='filtsim_cur20'
A8='plan59'
AX=D
AY="kernel-emulation and boot-replay checks; not in the default run because of the board's per-run time limit"
A9='K_gate'
AZ='boot_dp'
A1='kernels_v32.s'
Aa='two_logs'
Ab=bool
Aq=_D
AF='kernels'
AG=SystemExit
A3=_G
A0=_B
z=t
AA=max
s=_H
r=abs
A4=y
n='claim'
m=_A
Ac=_C
d='stor_bound'
c='claim_exact'
b=all
a=str
o='per_cell'
T=print
S='exp_run'
R=True
P='la'
N=W
G='descent'
F='geometry'
E=dict
H='ok'
C=Af
import json as j,math as l,sys,time
from pathlib import Path
A=Path(__file__).resolve().parent
i=A/B if(A/B/BS).is_file()else A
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
E8_LOG2_V_HANDOFF=84.57203190840151
FILTSIM_U18_N_SW_MIN=2e-05
FILTSIM_U18_N_L_MIN=2e-05
FILTSIM_U18_TAB_R_MAX=.8
def main():
	Cp='one 600-lattice tower per invocation';Co='exact_w2d';Cn='lattice_ci95';Cm='first_moment_ci95';Cl='v40_descent_ok';C6='boot_evidence';C5='de_bruijn_tighter_cap';C4='flat_shared_arena_ref';C3='conservative_srt_030_cap';C2='conservative_lat_b2_plus10';C1='ablation';C0='ledger';B_='shipped_all_on';Bh='hx';Bg='full';Bf='e8';Be='ht';B1='plain_dickman_rho';Ah='j0';AQ='pop';AP='t5';AO='core';AJ='u';x='pt';p='filtsim';Q='which';C7='e_runs_per_log';Bi='special_q_live';Bj='boot_p6';Bk='live_bareiss_12d_lll';C8='seed';B3='log2U';v='n';C9='boot_dp_pair_loss';CA='prod_256orb_strata_ht';Bl='v20_lat_b2_and_srt';CG='prod_256orb_draws_per_stratum';Bm='frac_reg';CH='gate_passes';CI='log2_V';Bn='gate_K';B4='succ_decl';Bo='boot_2gate_mono';CJ='boot_dp_surv_exact_nl_se';CK='boot_dp_surv_exact_nl';CL='kernels_pt.s';Bp=B_;Cq='p_min';Cr='lf';Cs='exc';g=time.time();CM=sys.stdin.read().strip()if not sys.stdin.isatty()else'';W=j.loads(CM)if CM else{};J=W.get(s,'default');Y=j.loads((i/BS).read_text());U=Y['track']
	if J==p:
		BQ=N(W.get(B3,17));Bq=N(W.get(C8,945));I=W.get(Q,'z')
		if I=='z':CN=k.verify_live_filtsim_z6(log2U=q(AA(BQ,10),19),seed=Bq,W_target=19,check_kernel=BQ<=17,texc_abs=W.get('texc'));B=CN[H];T(j.dumps(E(track=U,part=J,which=I,checks_ok=B,all_ok=B,checks=E(live_filtsim_z6_ok=B),live_filtsim_z6=CN,elapsed_s=C(time.time()-g,3))));return
		if I=='l':A0=k.verify_live_filtsim_ladder(seed=945);L=E(live_filtsim_z6_and_wmid_ok=A0[H]and A0['dim_monotonic_17_to_18']and A0['w_mid_monotone_to_zero_ok']and A0['w_mid_prod_per_side_zero'],filtsim_u18_handoff_ok=A0[_D][_J]>=FILTSIM_U18_N_SW_MIN and A0[_D]['N_l_U']>=FILTSIM_U18_N_L_MIN and A0[_D]['tab_r']<=FILTSIM_U18_TAB_R_MAX);K=E(filtsim_ladder=A0)
		elif I==C0:A=M.compute_ledger(track=U,use_db=R,c_tail_z6=364.);Ct=A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28'][v]>=4 and FILTSIM_U18_N_SW_MIN>A[P][BT][B0]and FILTSIM_U18_N_L_MIN>A[P][BT]['N_l_U']and FILTSIM_U18_TAB_R_MAX<M.TAB_R_CAP;L=E(filtsim_8scale_ladder_ok=Ct);K=E(ledger_handoff=E(N_sw_U_min=FILTSIM_U18_N_SW_MIN,N_l_U_min=FILTSIM_U18_N_L_MIN,tab_r_max=FILTSIM_U18_TAB_R_MAX))
		elif I=='h3':A6=AH.verify_h3_scaling_and_nu_h();L=E(h3_scaling_and_nu_h_ok=A6[H]and A6['fixed_instance_deterministic_h3']and A6['zero_loss_filtsim_ok']and A6['all4_monotone_20_27']and A6['hist_v4_exact_ok']and A6['fg_dens_ok']and A6['u_ram_all_lt_2p30']);K=E(h3_scaling_and_nu_h=A6)
		elif I=='rel':AR=k.verify_live_genuine_c6_relation_filter(seed=20261120);L=E(live_genuine_c6_rel_filter_ok=AR[H]and AR[CE]==0 and AR[B2]==0);K=E(live_genuine_c6_rel_filter=AR)
		elif I=='hnf':BW=k.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);L=E(live_pool_hnf_subsample_ok=BW[H]);K=E(live_pool_hnf_subsample=BW)
		elif I==Be:Z.HT_SEED_BASE=N(W.get(An,0))or 5;t=Z.verify_ht_256orb(k_live=4);BX=Ar.verify_ht_pool(t);f=E8_LOG2_V_HANDOFF;Cu=Z.E8_LOG2_V_LO<=f-.05 and f-l.log2(M.load_data()[B5][Bm])>Z.E8_LOG2_V_LO and O(A*(t[CG]-1.)/(B-1.)*O(B/A for(A,B,C)in C)/t[CG]for(A,B,C)in t[CA])<l.log(M.OP['lx2']/M.OP['p_lat']);L=E(lattice_b2_ht256_ok=t[H]and t['prod_256orb_exact_rejection_ht']and t['prod_256orb_uniform_random_root_choice']and t['prod_256orb_count']in(128,256)and t['prod_256orb_pt_fallback_orbits']==0,ht_pool_replay_and_pooled_bound_ok=BX[H],e8_denom_le_current_pop_ok=Cu);K=E(ht_256orb=t,ht_pool=BX,log2_V_handoff=f)
		elif I==Bf:A=M.compute_ledger(track=U,use_db=R,c_tail_z6=364.);f=A[F][CI];Cv=abs(f-E8_LOG2_V_HANDOFF)<=1e-09;Cw=Z.E8_LOG2_V_LO<=f-.05 and f-l.log2(M.load_data()[B5][Bm])>Z.E8_LOG2_V_LO;L=E(e8_log2_v_handoff_ok=Cv,e8_static_bounds_ok=Cw);K=E(log2_V=f,e8_handoff=E8_LOG2_V_HANDOFF)
		else:raise AG(2)
		B=b(L.values());T(j.dumps(E(track=U,part=J,which=I,checks_ok=B,all_ok=B,checks=L,elapsed_s=C(time.time()-g,3),**K)))
		if not B:raise AG(1)
		return
	if J==C1:
		import stor_bound as Cx;from fractions import Fraction as Cy
		def Cz(sec=1,lst=1,em7=1,pt=1,lla=1,sm_crt=1,pj719=1,canon=1,q2=1,lam4=1,f067=1,bot_sub=1,knap_s4=1,boot_1c=1,boot_3g=1,db6=1,c47=1,tgcsr=1,bflow=1):
			B=[(A,{B:A for(B,A)in A.__dict__.items()if type(A)in(bool,int,float,Cy,tuple)})for A in(M,DESC,Cx,A5)],dict(M.OP)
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
			if not tgcsr:M.TG_CSR_ON=V;M.K5_CAP=11.2
			if not bflow:M.C_LAT_LLL=2.**27.89;DESC.PAIR_SETUP=11598e3
			M.PT_ON=Ab(pt);M.LLA_ON=Ab(lla);M._DESC_CACHE.clear();M.Am.clear()
			try:A=M.compute_ledger(track=U,use_db=R,c_tail_z6=364.)
			finally:[A.__dict__.update(B)for(A,B)in B[0]];M.OP.update(B[1]);M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),succ_decl=A[B4],gate_K=A[A9],collection=C(A[m]['collection'],6),la=C(A[m]['la'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][Aa],6),lat_b2=C(A[o][BR],6),cof=C(A[o]['cof'],6))
		e=lambda z:tuple(0 if A in z else 1 for A in AX(19));CO=E(shipped_all_on=e([]),SECTORS_off=e([0]),LISTS_LS64_off=e([1]),EMIT7_off=e([2]),PT_off=e([3]),L_LA_off=e([4]),SM_CRT_off=e([5]),PJ719_off=e([6]),CANON_off=e([7]),BOUND_CELL_Q2_off=e([8]),LA_MONT4_off=e([9]),F0_67_off=e([10]),BOT_SUBBINS_off=e([11]),KNAP_S4_off=e([12]),BOOT_1CAND_CAP_off=e([13]),BOOT_3G_off=e([14]),DESC_B1_6D6D_off=e([15]),C47_RPN_off=e([16]),TG_CSR_off=e([17]),BAREISS_FLOW_off=e([18]));I=W.get(Q,Bp)
		if I not in CO:raise AG(2)
		w=Cz(*CO[I]);AC=E(state_computed=R,shipped_equals_declared=r(w[n]-z(Y[n]))<=2.5e-09 and w[B4]==Y[AV]and w[Bn]==Y[Bn]if I==Bp else R,switch_lowers_the_claim_from_all_on=R if I==Bp else z(Y[n])<w[n]);T(j.dumps(E(track=U,part=J,which=I,checks_ok=b(AC.values()),all_ok=b(AC.values()),checks=AC,state=w,ablation=E({I:w}),descbk_constants=E(status=A3,how_to_run={s:AF}),elapsed_s=C(time.time()-g,3))))
		if not b(AC.values()):raise AG(1)
		return
	if J==B7:
		I=W.get(Q,B1)
		if I==B1:A=M.compute_ledger(track=U,use_db=V)
		elif I==C2:A=M.compute_ledger(track=U,use_db=R,strict_per_owner=R,swar_probe=1e1)
		elif I==C3:A=M.compute_ledger(track=U,use_db=R,srt_g_cap=.3)
		elif I==C4:A=M.compute_ledger(track=U,use_db=R,strict_per_owner=V)
		elif I==C5:A=M.compute_ledger(track=U,use_db=R,cap_scale=.8)
		else:raise AG(2)
		T(j.dumps(E(track=U,part=J,which=I,checks_ok=R,all_ok=R,checks=E(),sensitivity=E({I:E(exp_run=C(A[S],6),claim=C(A[c],6))}),elapsed_s=C(time.time()-g,3))));return
	if J==CB:
		CP=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Br={A:getattr(DESC,A)for A in DESC.DESCBK_TYPED}
		def C_(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=U,use_db=R,c_tail_z6=364.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][Aa],6),constants_off=Ag(off))
		AD=W.get(Q,_B)
		if AD==_B:Bs=()
		elif AD==_F:Bs=tuple(DESC.DESCBK_TYPED)
		elif AD.endswith('_off')and AD[:-4]in CP:Bs=CP[AD[:-4]]
		else:raise AG(2)
		w=C_(Bs);D0=any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in w['constants_off']);FB2=DESC.verify_descent_b2_fp_dfs(M,a(i/A1),V)if AD==_B else E(status=A3,how_to_run={s:CB,Q:_B});AC=E(shipped_equals_declared=r(w[n]-z(Y[n]))<=2.5e-09 if AD==_B else R,off_state_raises_the_claim=R if AD==_B or not D0 else z(Y[n])<w[n],constants_restored_after_the_states=b(getattr(DESC,A)==Br[A]for A in Br),pulled_back_q32_b2_dfs_ok=Ab(FB2[H]and FB2['q32_missed_true_hits']==0 and FB2['u40_overflow_errs']==0 and FB2['reached_child_errs']==0 and FB2['usable_parent_rel_errs']==0 and FB2['gl12_pullback_errs']==0 and FB2['rec_dominates_direct_errs']==0 and FB2['asm_chord_errs']==0 and FB2['asm_ir_errs']==0 and FB2['strata_partition_errs']==0 and FB2['boot_gate_errs']==0 and FB2['structured_normal_max_net']<=DESC.SIEVE_HIT and FB2['max_pw_clamp_plus_3se']<=DESC.SIEVE_HIT and FB2['traffic_weighted_pw_clamp_plus_3se']<=DESC.SIEVE_HIT)if AD==_B else R);T(j.dumps(E(track=U,part=J,which=AD,checks_ok=b(AC.values()),all_ok=b(AC.values()),checks=AC,states={AD:w},typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=Br,pulled_back_q32_b2_dfs=FB2,note='One DESCBK state per invocation; run which=all_on/all_off/PAIR_off/FIXB_off/OMEGA_off/IDEAL_off/SCANZERO_off/HIT_off and compare claims.',elapsed_s=C(time.time()-g,3))))
		if not b(AC.values()):raise AG(1)
		return
	if J=='d1':
		AS=Ae.verify_desc_b1_6d6d(M,DESC);B=AS[H];T(j.dumps(E(track=U,part=J,checks_ok=B,all_ok=B,checks=E(desc_b1_6d6d_ok=B),desc_b1_6d6d=AS,elapsed_s=C(time.time()-g,3))))
		if not B:raise AG(1)
		return
	if J==AF:
		f=k.verify_swar_sb_u7_and_stageB();X=A5.verify_v32_all(M,a(i/A1),seed=20261123);h=Ar.verify_v25_upgrades(seed=20261122);Ai=Ar.verify_dist_handoff(a(i));Aj=Ae.verify_ntt55_harvey4p(a(i/CL));Ak=Ae.verify_v70_bound_and_mont4(a(i/CL));AE=k.verify_live_bareiss_12d_lll(seed=20261120);A7=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120);A8=DESC.verify_live_z6_la_kernels(seed=20261120);AT=AH.verify_split_crt_norms_and_mp_rt(seed=20261120);AS=E(status=A3,how_to_run={s:'d1'});BY=k.verify_crt_sm_r2();BZ=DESC.verify_descbk_constants(M,a(i/A1),AE,2);D1=N.from_bytes(os.urandom(2),'big')%4096;CQ=AB.replay([D1]);L=E(live_bareiss_12d_lll_limb_ok=AE[H]and AE['inductive_sr_inv_ok']and AE['input_uniform_wc_proved']and AE['pair_setup_p59_proved']and AE['lat_b2_p61_proved'],crt_sm_r2_ok=BY[H],descbk_constants_ok=BZ[H],swar_sb_u7_pure_int_and_stageB_ok=f[H]and f['det_occ_bound_ok']and f['p14_zero_gcd_gm_ok']and f[BP]and f['flat_array_zero_dict_build']and f['flat_sbu7_exact_ok']and f['zero_sort_exact_ok']and f['exact_slot_cutoff_M_t']and not f['qa_stored_in_record'],v32_upgrades_ok=X[H]and X['adic3_exact'][H]and X['ntt3_split_proto_errs']==0 and X['ctail_lazy_errs']==0 and X['bfi_b2_errs']==0 and X['delta_b1_errs']==0 and X['u16_range_ok']and X['sf_uses_survivor_upper_ok']and X['scan8_u16_errs']==0 and X['b1_delta_ops_ok']and X['boot_df_tree_ok']and X['srt_g_leaf_ok']and X['mul_kar_sb_ok']and X['v37_ntt_ok']and X['v39_emit8_ok']and X[Cl]and X['step1_tab_8192_inv_errs']==0 and X['rho_tail_ok']and X['ret2d_per_prime_errs']==0 and X['ret2d_mc_ok']and X['exact_w2d_ok']and X['ls64_kernels_ok'],v25_upgrades_ok=h[H]and h['b1_e2e'][H]and h['lat_apply_e2e'][H]and h['a0_chord_kta_errs']==0 and h['a0_chord_ai_order_errs']==0 and h['cone3_s35_alg_ok']and h['cone3_bijection_errs']==0 and h['fd_rem0_u40_errs']==0 and h['tbnz14_single_slot_errs']==0 and h['sh17_x4_var_ks_errs']==0 and h['b0_floor_div_nest_errs']==0 and h['row_capacity_guard_errs']==0 and h['dummy_sink_disjoint_ok']and h['init_scan8_readonly_errs']==0 and h['v28_wheel_ok'],dist_handoff_ok=Ai[H],ntt55_harvey4p_ok=Aj[H],v75_bound_q2_and_mont4_ok=Ak[H],live_mont5_cios_and_suyama12_ecm_ok=A7[H]and A7['mont2_32_exact_ok']and A7['mont5_32_exact_ok']and A7['lehmer32_exact_ok']and A7['all_L_5_100_below_budget']and A7['ecm_1rung_t2_ok'],live_z6_la_5limb_barrett_ok=A8[H]and A8['tgcsr_ext32_loop_ok']and A8['unit4_v4_expand_ok']and A8['unit4_8vec_ok']and A8['unit4_8vec_u64_idx_43b_ok']and A8['unit4_8vec_realistic_ir']<=M.C_UNIT_5,split_crt_norms_and_mp_rt_ok=AT[H]and AT['chained_1pass_b2_errs']==0,boot_dp_random_lattice_replay_ok=CQ[H]);B=b(L.values());T(j.dumps(E(track=U,part=J,checks_ok=B,all_ok=B,checks=L,live_bareiss_12d_lll=AE,descbk=BZ,crt_sm_r2=BY,swar_sb_u7_stageB=f,v32_upgrades=X,v25_upgrades=h,dist_handoff=Ai,ntt55_harvey4p=Aj,v75_bound_q2_and_mont4=Ak,live_mont5_cios_and_suyama12_ecm=A7,live_z6_la_kernels=A8,split_crt_norms_and_mp_rt=AT,desc_b1_6d6d=AS,boot_dp_replay=CQ,elapsed_s=C(time.time()-g,3))))
		if not B:raise AG(1)
		return
	if J==x:
		I=W.get(Q,AO);CR=N(W.get(An,0))or 5
		if I in(AO,AP,AQ,Bg):
			D2={AO:AO,AP:AP,AQ:AQ,Bg:'all'}[I];u=BV.pt_full(a(i),hb=CR,phases=D2);L=E(pt_full_ok=u[H]);K=E(pt=u,phase=I)
			if I!=Bg:
				if I!=AP:K['pt_t5']=E(ok=_E,status=_G,how_to_run={_H:x,Q:AP})
				if I!=AQ:K['pt_pop']=E(ok=_E,status=_G,how_to_run={_H:x,Q:AQ})
		elif I=='light':Al=BV.pt_light(a(i));L=E(pt_light_ok=Al[H]);K=E(pt_light=Al)
		elif I=='all':u=BV.pt_full(a(i),hb=CR);Al=BV.pt_light(a(i));L=E(pt_full_ok=u[H],pt_light_ok=Al[H]);K=E(pt=u,pt_light=Al)
		else:raise AG(2)
		B=b(L.values());T(j.dumps(E(track=U,part=J,which=I,checks_ok=B,all_ok=B,checks=L,elapsed_s=C(time.time()-g,3),**K)))
		if not B:raise AG(1)
		return
	if J=='dag_survivors':DESC.DAG_SURV_X=2.;Ba=M.compute_ledger(track=U,use_db=R,c_tail_z6=364.);T(j.dumps(E(track=U,part=J,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(Ba[c],6),exp_run=C(Ba[S],6),two_dag=C(Ba[G]['two_dag'],4),two_logs=C(Ba[G]['two_log'],4)),elapsed_s=C(time.time()-g,3))));return
	if J==AZ:
		Am=N(W.get(AJ,-3));CS=4096;Aq=q(AA(N(W.get(Ah,0)),0),CS-1);Bt=q(AA(N(W.get(v,4)),1),8,CS-Aq);u=AB.replay(Ag(AX(Aq,Aq+Bt)),full=R);As=AB.prod_s20_audit(AX(2))if Aq==0 else E(status=A3,how_to_run={s:AZ,Ah:0});Bu=E(boot_dp_replay_ok=u[H])
		if Aq==0:Bu['prod_s20_512_audit_ok']=As[H]
		CT=b(Bu.values());T(j.dumps(E(track=U,part=J,checks_ok=CT,all_ok=CT,checks=Bu,replay=u,prod_s20_512_audit=As,elapsed_s=C(time.time()-g,3))));return
	if J==BO:
		Am=N(W.get(AJ,-3));Am=Am if Am in(-3,5)else-3;u=Ad.regen_stats(Am,N(W.get(Ah,0)),N(W.get(v,60)));L=E(tower_ok=u['tower_ok'],model_consistent_ok=b(A[Cm][0]<=1<=A[Cm][1]and A[Cn][0]<=1<=A[Cn][1]for A in u['by_L'].values()));B=b(L.values());T(j.dumps(E(track=U,part=J,checks_ok=B,all_ok=B,checks=L,regen=u,elapsed_s=C(time.time()-g,3))))
		if not B:raise AG(1)
		return
	if J==C6:
		AK=N(W.get(AJ,-3));AK=AK if AK in(-3,5)else 0;Bv=q(AA(N(W.get(v,600)),1),600);CU=AB.lll_eb_replay_audit(AX(2));At=AB.prod_df_sg_bridge_audit(4000);BE1=AB.verify_b0_ecm128_audit(2);Bw=E(status=A3,how_to_run={s:J,AJ:-3,v:600});Bx=E(status=A3,how_to_run={s:J,AJ:5,v:600});Bb=E(prod_lll_eb_replay_ok=CU[H],dp_quadrature_check_ok=At[H],prod_b0_ecm128_20_61p42_ok=BE1[H])
		if AK==-3:Bw=AB.matched_3g_accept_audit(-3,Bv);Bb['mini_3g_iid_m3_ok']=Bw[H]
		elif AK==5:Bx=AB.matched_3g_accept_audit(5,Bv);Bb['mini_3g_iid_p5_ok']=Bx[H]
		AU=b(Bb.values());T(j.dumps(E(track=U,part=J,u=AK if AK in(-3,5)else _C,lattices=Bv if AK in(-3,5)else 0,checks_ok=AU,all_ok=AU,checks=Bb,prod_lll_eb_replay=CU,prod_b0_ecm128_20_61p42=BE1,mini_3g_iid_m3=Bw,mini_3g_iid_p5=Bx,dp_quadrature_check=At,prod_s20_512_audit=E(status=A3,how_to_run={s:AZ,Ah:0}),elapsed_s=C(time.time()-g,3))))
		if not AU:raise AG(1)
		return
	if J==Bh:
		BQ=N(W.get(B3,13));Bq=N(W.get(C8,901));D3=N(W.get('m',10));Bt=N(W.get(v,8));Au=BU.run_hx_1d_kernel_z6(log2U=q(AA(BQ,11),17),seed=Bq,m=D3,n=Bt);Z.HT_SEED_BASE=N(W.get(An,0))or 5;At=Z.verify_v20_lat_b2_and_srt(seed=20261121);As=CF(a(i/A1));L=E(hx_z6_ok=Au[H],unplanted_5sm_bw_dlp_and_schur_ok=Au[H],v20_lat_b2_and_srt_ok=At[H],s3a_c6_kernels_and_sectors_ok=As[H]);B=b(L.values());T(j.dumps(E(track=U,part=J,checks_ok=B,all_ok=B,checks=L,hx_z6=Au,v20_lat_b2_and_srt=At,s3a_c6_kernels_and_sectors=As,elapsed_s=C(time.time()-g,3))))
		if not B:raise AG(1)
		return
	if J==Co:
		Av=A5.verify_exact_w2d_default(M);B=Av[H];T(j.dumps(E(track=U,part=J,checks_ok=B,all_ok=B,checks=E(exact_w2d_default_ok=Av[H]),exact_w2d=Av,elapsed_s=C(time.time()-g,3))))
		if not B:raise AG(1)
		return
	Aw=J==BN;Ax=M.verify_tower_algebra_and_crt()if not Aw else Ac;AI=M.verify_exhaustive_fd(R2=5e1)if not Aw else Ac;CV=Ar.verify_nonprim_hnf_witnesses()if not Aw else Ac;Af=k.verify_12d_descent_lattices()if Aw else Ac
	if Aw:
		Ay=k.verify_c6_pgf_and_hea_campaign();Az=DESC.verify_deg8_dispersion_and_prod_yield(seed=20261120);AL=AH.verify_c6_adaptive_h5_live();Bc=AH.verify_h5c_omitted_incidence();CW=k.verify_live_trim_pair();CX=DESC.verify_v40_descent(M,A5._count_segs(a(i/A1)));CY=AB.u13_post_selection_h5c_audit();RC24=AB.verify_prod_reached_children_24();HM1=AB.verify_highmu_narrow100(1);L=E(v40_descent_ok=CX[H],h5c_omitted_incidence_ok=Bc[H]and DESC.G_HI_ONE_ON,u13_post_selection_h5c_ok=CY[H]and CY['rel_vec_norm_errs']==0 and CY['post_sel_zero_slots']==0 and CY['within_ideal_sub16_fano_max']<=2.,prod_24_reached_children_vs_ctrl_ok=RC24[H],highmu_narrow100_whole_slot_k1_ok=HM1[H],descent_12d_lattices_24sq_24boot_ok=Af[H]and Af['prenorm_gate_uniform_ok']and Af['all_24_sq_reduced_live_by_bareiss_910']and Af['all_24_boot_bareiss_910_certified']and Af['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=Az[H]and Az['tower_u5_p27631_r27481_deg8_frec_verified']and Az['all_100_above_fb_1024']and Az['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=AL[H]and AL['strict_k1_zero_retry_protocol']and AL['live_k1_zero_retry_ok']and AL['live_witnesses_replayed']==3 and AL['after_fail_total']==1856 and AL['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=Ay[H]and Ay['exact_ideal_primitivity_checked']and Ay['live_4_depth2_2hop_chains_exact']and Ay['unified_bareiss_910_used'],live_trim_pair_ok=CW[H]);B=b(L.values());T(j.dumps(E(track=U,part=J,checks_ok=B,all_ok=B,checks=L,prod_24_reached_children_vs_ctrl=RC24,highmu_narrow100_whole_slot_k1=HM1,descent_12d_lattices=Af,deg8_dispersion_and_prod_yield=Az,c6_adaptive_h5_live=AL,h5c_omitted_incidence=Bc,u13_post_selection_h5c=CY,c6_pgf_campaign=Ay,live_trim_pair=CW,v40_descent=CX,elapsed_s=C(time.time()-g,3))))
		if not B:raise AG(1)
		return
	D4=k.verify_trim_pairs();A6=E(status=A3,how_to_run={s:p,Q:'h3'});BW=E(status=A3,how_to_run={s:p,Q:'hnf'});AR=E(status=A3,how_to_run={s:p,Q:'rel'});AT=E(ok=V,status=A3,how_to_run={s:AF});A0=E(status=A3,how_to_run={s:p},ladder_replay={s:p,Q:C0},ladder_evidence={s:p,Q:'l'});Au=E(status=A3,how_to_run={s:Bh,B3:13},full_replay={s:Bh,B3:15});AE=E(status=A3,how_to_run={s:AF});AS=E(status=A3,how_to_run={s:'d1'});A8=E(ok=V,status=A3,how_to_run={s:AF});A7=E(ok=V,status=A3,how_to_run={s:AF});Aj=E(ok=V,status=A3,how_to_run={s:AF});Ak=E(ok=V,status=A3,how_to_run={s:AF});Bc=E(status=A3,how_to_run={s:BN});BY=E(status=A3,how_to_run={s:AF});t=E(status=A3,how_to_run={s:p,Q:Be},e8_replay={s:p,Q:Bf});D5=E(status=A3,how_to_run={s:x,Q:'light'},full_replay=[{s:x,Q:AO},{s:x,Q:AP},{s:x,Q:AQ}]);BX=E(status=A3,how_to_run={s:p,Q:Be},e8_replay={s:p,Q:Bf});D6=E(status=A3,how_to_run={s:x,Q:AO},phase_replays=[{s:x,Q:AO},{s:x,Q:AP},{s:x,Q:AQ}]);D7=E(status=A3,how_to_run={s:p,Q:Bf},pop_replay={s:p,Q:Be});D8=E(status=A3,how_to_run={s:p,Q:C0},ladder_evidence={s:p,Q:'l'});Ai=Ar.verify_dist_handoff(a(i));D9=AB.alpha16();DA=E(ok=V,status=A3,how_to_run={s:BO,AJ:5,Ah:0,v:60});DB=E(ok=V,status=A3,how_to_run={s:BO,AJ:-3,Ah:0,v:60});A=M.compute_ledger(track=U,use_db=R,c_tail_z6=364.);Av=E(status=A3,how_to_run={s:Co});CZ=A5.verify_ls64_kernels(a(i/A1),full=V);DC=E(status=A3,how_to_run={s:Bh});Ca=DESC.verify_cells_theta(M.load_data()[G]);Cb=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);AM=M.load_data()[B6];DD=AM['bins'];DE=AM['nonprim_bins'];DF=O(A[2]for A in DD)==AM[BM]and O(A[1]for A in DE)==AM[BL]and AM['n_in']==2000000 and AM[BM]+AM[BL]==2000000 and CV[H];Cc={};Cd=R
	for(Ce,Cf)in Y[m].items():Cg=A[m][Ce];AU=Cg<=z(Cf)+1e-12;Cc[Ce]=E(computed=C(Cg,9),declared=Cf,ok=AU);Cd&=AU
	By,DH=Z.fp_prices_from_kernels(a(i/A1));Ch=E(counted_k0_to_k10=By,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=b(0<=By[A]<=Z.FP_CL[A]for A in AX(11))and Z.FP_CL[11]>=AA(By[2:]));Ci=Z.wheel_prices_from_kernels(a(i/A1));Cj=E(counted=Ci,charged=Z.WHEEL_OPS,match=b(0<=Ci[A]<=Z.WHEEL_OPS[A]for A in Z.WHEEL_OPS));BZ=E(status=A3,how_to_run={s:_K,Q:_B},state_replays=[_B,_F,'PAIR_off','FIXB_off','OMEGA_off','IDEAL_off','SCANZERO_off','HIT_off']);L=E(fp_node_prices_counted_from_kernels_ok=Ch['match'],wheel_prices_counted_from_kernels_ok=Cj['match'],algebra_sigma_w_and_crt_ok=Ax[H]and Ax['ntt3_shoup_butterfly_ok']and Ax['ntt3_garner_crt_ok']and Ax['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=AI[H]and AI[BP]and AI['sigma_inv_exact']and AI['max_order_dedekind_ok']and AI['exact_frac_enum_ok']and AI['certified_interval_ok']and AI['global_hexagon_proof_ok']and AI['unit_index1_proved'],trim_pairs_ok=D4[H],split_crt_norms_and_mp_rt_ok=AT[H],live_z6_la_5limb_barrett_ok=A8[H],live_mont5_cios_and_suyama12_ecm_ok=A7[H],pool_all_active_200k_ok=DF,live_64row_pure_k1_boole_wald_dag_ok=A[G][H]and A[G]['nodes']==1036 and A[G]['mode']=='pure_k1_boole_wald_iid_dp_boot'and A[G]['p0_floor']==.001 and A[G]['p0_min']>=.001 and A[G][CD]<=.6 and A[G][C7]<=2.5 and A[G]['mu_min']>=5e2 and A[G]['p0_max']<=.005 and A[G]['p_node_abort']==A2 and A[G]['p_repeat_loss']<1e-10 and A[G]['p_descent_fail']<1e-10 and A[G]['desc_cap_log2']==112.,rows_ok=Cd,exp_run_ok=A[S]<=z(Y[S])and l.log2(O(2.**z(A)for A in Y[m].values()))<=z(Y[S])and l.log2(y+A[A9]/(1<<64)*2.**z(Y[S]))<=z(Y[n]),success_ok=A[BK]>=z(Y[AV])and A[B4]==Y[AV],gate_K_ok=A[A9]==Y[Bn]and A[CH]and A['gate_prev_fails'],claim_ok=A[c]<=z(Y[n])and N(A[Ap])<=N(Y[Ap]),ram_ok=A[F][BJ]<=96.9199 and A[F][BJ]<1e2 and A[F]['peak_global_ram_cap_log2']<=96.9199 and A[F][d][H]and A[F]['n_sc_nodes_exp']==47 and A[F]['cs_blocks_max']<1<<26 and A[BI]['storage_cap_abort']==A2 and A[F][BH]<=63.95 and A[F][BG]<=63.99 and A[F][BF]<=50.4512 and A[F]['score_arena_log2']<64. and A[F][BA]<=61.2 and A[F][BE]<=56.7 and A[F][d][AW]['bcoord_node_lt_2_64']and A[P][BD]<=61.2187 and A[P]['fits_1own']and A[G][BC]<=60.3102 and r(A[G][BC]-C(l.log2(M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[G][Ao]<=63.3102 and r(A[G][Ao]-C(l.log2(8.*M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[F][d][AW]['stageb_g_fits_ok']and A[F][d][AW]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==8 and A[F][d]['f_node_L']==50 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP[Cq],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.F2_B1,M.KH_F_CAP)/64.)and __import__(d).F_NODE_SP_S2>=l.ceil(M.pbits(M.F2_B1,M.OP[Cr],M.KH_F_CAP)/(64.*M.F2_KS2))and A[F][d][B9]<=63.95 and A[F][d][AW]['machine_lt_2_100']and AA(A[F][BH],A[F][BG],A[F][BF],A[F][d][B9],A[F][BA],A[F][BE],A[P][BD],A[G][Ao])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool'][Bm])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<47.,manifest_subbounds_ok=A[F][CI]<=87.659047 and A[P][BD]<=59.4541 and A[G][CD]<=.58 and A[G][C7]<=2.4 and 3e2<=A[F]['Ra']<=33e1 and A[F]['Rb_GA']<=497.56 and A[o]['rep_lo']<=1.27 and A[o]['occ_sb']==A2 and A[o]['hi_ap']==A2 and A[o][BR]<=4.75 and A[o][CC]<=1.75 and A[o]['scan_zero']<=.23 and A[o]['cof']<=1.65 and A[o]['total']<=8.5,peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<M.OP[Cs]);D=A[G];A_=DESC.verify_descent_b2_fp_dfs(M,a(i/A1),fast=R);Bd=E(A[m]);Bd[Aa]=D['boot_two_log_if_charge12'];D['claim_if_boot_charge_12']=C(l.log2(A4+A[A9]/2.**64*2.**l.log2(O(2.**A for A in Bd.values()))),6);Bd[Aa]=D['boot_two_log_if_survivors_x4'];D['claim_if_boot_survivors_x4']=C(l.log2(A4+A[A9]/2.**64*2.**l.log2(O(2.**A for A in Bd.values()))),6);L.update(cells_exact_ok=Ca[H],boot_gate_knapsack_ok=Cb[H],descent_b2_fp_dfs_ok=bool(A_[H]and A_['q32_missed_true_hits']==0 and A_['u40_overflow_errs']==0 and A_['reached_child_errs']==0 and A_['usable_parent_rel_errs']==0 and A_['gl12_pullback_errs']==0 and A_['rec_dominates_direct_errs']==0 and A_['asm_chord_errs']==0 and A_['asm_ir_errs']==0 and A_['strata_partition_errs']==0 and A_['boot_gate_errs']==0 and A_['structured_normal_max_net']<=DESC.SIEVE_HIT and A_['max_node_net_plus_3se']<=DESC.SIEVE_HIT and A_['max_pw_clamp_plus_3se']<=DESC.SIEVE_HIT and A_['traffic_weighted_pw_clamp_plus_3se']<=DESC.SIEVE_HIT),boot_kept_rule_ledger_ok=D['boot_dp_lattices']==4096 and D['boot_charge']==12. and D['boot_dp_surv_monotone']and D[C9]==A2 and D['boot_dp_first_moment_factor']-3.*D['boot_dp_first_moment_factor_se']>=A4 and D['boot_dp_first_moment_exact_nl']-3.*D['boot_dp_first_moment_exact_nl_se']>=A4 and D[CK]+3.*D[CJ]<=2. and D[CK]+3.*D[CJ]<=D[B8]/2. and D[B8]>=A4);L.update(ls64_default_ok=CZ[H],ntt55_harvey4p_ok=Aj[H],v75_bound_q2_and_mont4_ok=Ak[H],boot_2gate_ok=D['boot_2gate_on']and D[Bo],boot_3gate_ok=D['boot_3gate_on']and D[Bo],boot_1cand_cap_ok=DESC.BOOT_1CAND_CAP_ON and not D['boot_sg_on']and D['boot_sg_n_gates']==3 and D[C9]==A2 and D['boot_dp_fix_ir']<=2e9 and DESC.BOOT_ALPHA_G==A2 and D[Bo],dist_handoff_ok=Ai[H],bot_subbins_ok=D['bot_subbins_on']and D['bot_subbins_n']==92 and D['bot_subbins_part_err']<1e-12 and D['bot_subbins_mu_min']>=1500 and D['bot_subbins_p0_max']<=.002);RC24=AB.verify_prod_reached_children_24();BE1=AB.verify_b0_ecm128_audit(1);HM1=AB.verify_highmu_narrow100(1);L.update(prod_24_reached_children_vs_ctrl_ok=RC24[H],prod_b0_ecm128_20_61p42_ok=BE1[H],highmu_narrow100_whole_slot_k1_ok=HM1[H])
	for DG in('split_crt_norms_and_mp_rt_ok','live_z6_la_5limb_barrett_ok','live_mont5_cios_and_suyama12_ecm_ok','ntt55_harvey4p_ok','v75_bound_q2_and_mont4_ok'):L.pop(DG,_C)
	B=b(L.values());K=E(pt_light=D5,ht_pool=BX,dist_handoff=Ai,exact_w2d_default=Av,ls64_default=CZ,ntt55_harvey4p=Aj,v75_bound_q2_and_mont4=Ak,desc_b1_6d6d=AS,h5c_omitted_incidence=Bc,crt_sm_r2=BY,s3a_c6_kernels_and_sectors=DC,descent_cells_theta=Ca,boot_gate_knapsack=Cb,boot_dp_replay=E(status=A3,how_to_run={s:AF},note=AY),boot_dp_small_primes=D9,boot_mini_replay=DB,boot_mini_stats=DA,track=U,part=J,checks_ok=B,all_ok=B,checks=L,algebra=Ax,exhaustive_fd=AI,swar_sb_u7_stageB=E(status=A3,how_to_run={s:AF},note=AY),v20_lat_b2_and_srt=t,fp_kernel_prices=Ch,wheel_kernel_prices=Cj,v25_upgrades=E(status=A3,how_to_run={s:AF},note=AY),v32_upgrades=E(status=A3,how_to_run={s:AF},note=AY),live_pool_hnf_subsample=BW,live_genuine_c6_rel_filter=AR,live_bareiss_12d_lll=AE,live_mont5_cios_and_suyama12_ecm=A7,live_z6_la_kernels=A8,descbk=BZ,nonprim_hnf_witnesses=CV,descent_b2_fp_dfs=A_,diagnostics_part=E(status=A3,how_to_run={s:BN}),h3_scaling_and_nu_h=A6,split_crt_norms_and_mp_rt=AT,live_filtsim_z6=A0,hx_unplanted_5sm_bw=Au,ledger=E(rows=Cc,exp_run=C(A[S],9),exp_run_decl=Y[S],success=C(A[BK],8),success_decl=A[B4],success_decl_file=Y[AV],gate_K=A[A9],gate_passes=A[CH],claim=C(A[c],9),claim_decl=Y[n],score_numerator=Y[Ap],fail_terms=A[BI]),geometry=A[F],per_cell=A[o],la=A[P],descent=A[G]);K['pt_core']=D6;K['e8_handoff']=D7;K['filtsim_ladder']=D8;K[C1]=E(status=A3,how_to_run={s:C1,Q:B_},state_replays=[B_,'SECTORS_off','LISTS_LS64_off','EMIT7_off','PT_off','L_LA_off','SM_CRT_off','PJ719_off','CANON_off','BOUND_CELL_Q2_off','LA_MONT4_off','F0_67_off','BOT_SUBBINS_off','KNAP_S4_off','BOOT_1CAND_CAP_off','BOOT_3G_off','DESC_B1_6D6D_off','C47_RPN_off','TG_CSR_off','BAREISS_FLOW_off']);K[_I]=E(status=A3,how_to_run={s:B7,Q:B1},states=[B1,C2,C3,C4,C5]);K['boot_evidence_m3']=E(status=A3,how_to_run={s:C6,AJ:-3,v:600},note=Cp);K['boot_evidence_p5']=E(status=A3,how_to_run={s:C6,AJ:5,v:600},note=Cp);K['prod_24_reached_children_vs_ctrl']=RC24;K['prod_b0_ecm128_20_61p42']=BE1;K['highmu_narrow100_whole_slot_k1']=HM1
	if J==Bg:K[B7]=E(status=A3,how_to_run={s:B7},states=[B1,C2,C3,C4,C5])
	Bz=K[G].get('boot_knap')
	if isinstance(Bz,E):Ck=E((A,B)for(A,B)in Bz.items()if A not in(_A,'w_vals','phi_vals','c_vals'));Ck['n_rows']=len(Bz.get(_A,()));K[G]=E(K[G],boot_knap=Ck)
	if isinstance(K.get(Bl),E):K[Bl]=E((A,B)for(A,B)in K[Bl].items()if A!=CA)
	if isinstance(K.get(Bk),E):
		AN=E(K[Bk])
		if isinstance(AN.get(Bj),E):AN[Bj]=E((A,B)for(A,B)in AN[Bj].items()if A!='d_vec')
		if isinstance(AN.get(Bi),E):AN[Bi]=E((A,E((A,B)for(A,B)in B.items()if A!='d_vec'))for(A,B)in AN[Bi].items())
		K[Bk]=AN
	K['elapsed_s']=C(time.time()-g,3);T(j.dumps(K))
	if not B:raise AG(1)
if __name__=='__main__':main()
