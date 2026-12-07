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
V=False
Ce=B6
Q=A2
J=None
U=y
AI=V
AJ=True
B7='sensitivity'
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
B0='N_sw_U'
BL='n_nonprim_in'
BM='n_prim_in'
BN='diagnostics'
BO='boot_mini'
An='ht_run'
BP='zero_float_geom'
BQ='all_off'
CB='descbk'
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
Aq='u18'
AF='kernels'
AG=SystemExit
A3='not_run'
A0='all_on'
z=t
AA=max
s='part'
r=abs
A4=y
n='claim'
m='rows'
Ac=None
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
import model_bn254_v6 as M,verify_bn254_v6 as k,descent_bn254_v6 as DESC,hx_z6 as BU,c6_adaptive as AH,v20_lat_b2 as Z,v25_verify as Ar,boot_dp as AB,v32_verify as A5,pt_verify as BV,fd_bounds as Ae,exact_levels as EL,os
def CF(kpath):
	Av='delta_b1_copy';o='8';p=',';d=kpath;import random as BV,re,math as z;from fractions import Fraction as P;import stor_bound as Aw;K=(1<<64)-1;BW=1<<63;BX=Aw.ko(d).read();Cf=BX.splitlines()
	def h(path,seg):
		H=seg;Z=Cf;K=[];L=AI;M={};C=J;D=J
		for A in Z:
			B=A.split('//',1)[0].strip()
			if A.strip().startswith('//@seg '):S=A.strip().split()[1];L=S in H if isinstance(H,(tuple,Ag,set))else S==H;continue
			if A.strip().startswith('//@end'):L=AI;continue
			if not L or not B or B.startswith('.arch'):continue
			if B.startswith('.macro '):N=B[7:].split(J,1);a=N[0];O=[A.strip()for A in N[1].split(p)]if I(N)>1 else[];C=a,O,[];continue
			if B=='.endm':M[C[0]]=C[1],C[2];C=J;continue
			if C is not J:C[2].append(B);continue
			if B.startswith('.rept '):D=W(B.split()[1]),[];continue
			if B=='.endr':K.extend(D[1]*D[0]);D=J;continue
			T=D[1]if D is not J else K;F=B.split(J,1)
			if F[0]in M:
				O,b=M[F[0]];c=[A.strip()for A in F[1].split(p)]if I(F)>1 else[]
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
				if A.endswith(' '+G+'f')or A.endswith(p+G+'f'):X=next(A for A in U[G]if A>V);Y=f"__n{G}_{X}";Q[Y]=X;E[V]=A[:-2]+Y
		return E,Q
	AV=3735879680;Cg=re.compile(',(?![^\\[]*\\])').split
	def V(ins,lb,r0,mem,mx=500000,bmem=J,pc0=0,pc_ge=J):
		w='add';l='eq';m='lo';n='hs';o='wzr';q='xzr';r=pc_ge;i='w';e=lb;X='[]';R=mem;M='#';E=[0]*32;E[30]=AV
		for(Z,A4)in r0.items():E[Z]=A4&K
		V=j=O=A8=0;Q=pc0;s=0;x=0;A5=I(ins);y=[]
		for k in ins:C,z=(k.split(J,1)+[''])[:2];y.append((C,[A.strip()for A in Cg(z)]if z else[],k))
		def G(t):return 31 if t in(q,o)else W(t[1:])
		def F(t):
			if t in(q,o):return 0
			A=E[W(t[1:])];return A&4294967295 if t[0]==i else A
		def P(t,v0):
			if t in(q,o):return
			E[W(t[1:])]=v0&4294967295 if t[0]==i else v0&K
		def N(t):return W(t.lstrip(M),0)
		while Q<A5:
			s+=1
			if r is not J and Q>=r:x+=1
			if s>mx:raise Au('emu timeout')
			C,A,k=y[Q];Q+=1
			if C=='ret':
				A0=E[30]if not A else E[G(A[0])]
				if A0==AV:break
				Q=A0;continue
			if C=='mov':P(A[0],N(A[1])if A[1].startswith(M)else F(A[1]))
			elif C=='ld64b':
				S=G(A[0]);f=G(A[1].strip(X));H=E[f];assert H%64==0 and S%2==0 and S<=22 and not S<=f<S+8
				for Z in D(8):E[S+Z]=R.get(H+8*Z,0)
			elif C=='st64b':
				S=G(A[0]);f=G(A[1].strip(X));H=E[f];assert H%64==0 and S%2==0 and S<=22 and not S<=f<S+8
				for Z in D(8):R[H+8*Z]=E[S+Z]
			elif C=='ldr':
				a=I(A)==3 and A[2].startswith(M);b=A[1].strip(X);B=[A.strip()for A in b.split(p)]
				if I(B)==1:H=E[G(B[0])]
				elif I(B)==2:H=E[G(B[0])]+(N(B[1])if B[1].startswith(M)else E[G(B[1])])&K
				else:t=W(B[2].split(M)[1]);H=E[G(B[0])]+(E[G(B[1])]<<t)&K
				P(A[0],R.get(H,0))
				if a:E[G(B[0])]=E[G(B[0])]+N(A[2])&K
			elif C=='str':
				a=I(A)==3 and A[2].startswith(M);b=A[1].strip(X);B=[A.strip()for A in b.split(p)]
				if I(B)==1:H=E[G(B[0])]
				elif I(B)==2:H=E[G(B[0])]+(N(B[1])if B[1].startswith(M)else E[G(B[1])])&K
				else:t=W(B[2].split(M)[1]);H=E[G(B[0])]+(E[G(B[1])]<<t)&K
				R[H]=F(A[0])
				if a:E[G(B[0])]=E[G(B[0])]+N(A[2])&K
			elif C=='ldp':
				a=I(A)==4 and A[3].startswith(M);b=A[2].strip(X);B=[A.strip()for A in b.split(p)];H=E[G(B[0])]+(N(B[1])if I(B)>1 else 0)&K;P(A[0],R.get(H,0));P(A[1],R.get(H+8,0))
				if a:E[G(B[0])]=E[G(B[0])]+N(A[3])&K
			elif C=='stp':
				a=I(A)==4 and A[3].startswith(M);b=A[2].strip(X);B=[A.strip()for A in b.split(p)];H=E[G(B[0])]+(N(B[1])if I(B)>1 else 0)&K;R[H]=F(A[0]);R[H+8]=F(A[1])
				if a:E[G(B[0])]=E[G(B[0])]+N(A[3])&K
			elif C=='ldadd':H=E[G(A[2].strip(X))];A1=R.get(H,0);R[H]=A1+F(A[0])&K;P(A[1],A1)
			elif C=='bfi':A2=N(A[2]);A6=N(A[3]);A3=(1<<A6)-1;P(A[0],F(A[0])&~(A3<<A2)|(F(A[1])&A3)<<A2)
			elif C=='blr':E[30]=Q;Q=E[G(A[0])]
			elif C in(w,'adds','sub','subs','adc','adcs','sbc','sbcs'):
				g=A[0][0]==i;c=4294967295 if g else K;u=1<<31 if g else BW;T=F(A[1]);L=N(A[2])if A[2].startswith(M)else F(A[2])
				if I(A)==4 and A[3].startswith('lsl'):L=L<<W(A[3].split(M)[1])&c
				if C.startswith(w):U=T+L;O=1 if U>c else 0
				elif C.startswith('adc'):U=T+L+O;O=1 if U>c else 0
				elif C.startswith('sub'):U=T-L;O=1 if T>=L else 0
				else:U=T-L-(1-O);O=1 if T>=L+(1-O)else 0
				d=U&c
				if C.endswith('s'):V=1 if d==0 else 0;j=1 if d>=u else 0
				P(A[0],d)
			elif C in('cmp','cmn'):
				g=A[0][0]==i;c=4294967295 if g else K;u=1<<31 if g else BW;T=F(A[0]);L=N(A[1])if A[1].startswith(M)else F(A[1])
				if C=='cmp':U=T-L;O=1 if T>=L else 0
				else:U=T+L;O=1 if U>c else 0
				d=U&c;V=1 if d==0 else 0;j=1 if d>=u else 0
			elif C=='csel':Y=A[3];v=O==1 if Y==n else O==0 if Y==m else V==1 if Y==l else j==1 if Y=='mi'else V==0;P(A[0],F(A[1])if v else F(A[2]))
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
			elif C=='b':Q=e[A[0]]
			elif C=='cbz':
				if F(A[0])==0:Q=e[A[1]]
			elif C=='cbnz':
				if F(A[0])!=0:Q=e[A[1]]
			elif C=='tbnz':
				if F(A[0])>>N(A[1])&1:Q=e[A[2]]
			elif C=='cset':Y=A[1];P(A[0],1 if(O==1 if Y==n else O==0 if Y==m else V==1 if Y==l else V==0)else 0)
			elif C.startswith('b.'):
				h=C[2:];v=O==0 if h==m else O==1 if h==n else O==1 and V==0 if h=='hi'else V==1 if h==l else V==0 if h=='ne'else j==1 if h=='mi'else j==0
				if v:Q=e[A[0]]
			else:raise Au(f"unhandled op {k}")
		return E,R,x if r is not J else s
	A0=BV.Random(20261129);R=0;A1=1009;BY=373;Ax=17;e=256;BZ,Ba=h(d,'list_p1');Ch,Ci=h(d,'list_b1_p2');A2,r,Bb,Cj=(1<<63)-8*A1,131072,196608,1048576;L={};X,L,Ck=V(BZ,Ba,{7:A2+8*Ax,12:8*A1,13:r,14:r+8*e,20:8*BY,22:1},L);Ay=[];Az={};AK=Ax
	for A in D(e):AK=(AK+BY)%A1;Ay.append(AK);Az[AK]=Az.get(AK,0)+1
	for A in D(e):R+=L.get(r+8*A)!=A2+8*Ay[A]
	for(f,Cl)in Az.items():R+=L.get(A2+8*f)!=Cl
	AW=[A0.randrange(1,1<<52)for A in D(e)];AW[0]=(1<<49)-1;AW[1]=(1<<52)-1
	for(A,s)in A6(AW):L[Bb+8*A]=s
	A_=Cj;Bc={}
	for f in D(A1):Cm=L.get(A2+8*f,0);Bc[f]=A_;L[A2+8*f]=A_;A_+=8*Cm
	X,L,Cn=V(Ch,Ci,{19:r,20:Bb,21:r+8*e,22:8},L);AX={}
	for(f,A3)in zip(Ay,AW):AX.setdefault(f,[]).append(A3)
	for(f,Bd)in AX.items():R+=[L.get(Bc[f]+8*A)for A in D(I(Bd))]!=Bd
	Co={};Be=AJ;Bf=Q;Cp,Cq=h(d,'bcast_ls64');AY,Bg=6291456,7340032
	for A in D(128):L[AY+8*A]=A0.randrange(1<<64)
	X,L,Cr=V(Cp,Cq,{19:AY,20:Bg,21:AY+1024},L)
	for A in D(128):R+=L.get(Bg+8*A)!=L.get(AY+8*A)
	Bh,AL=h(d,('b1_row_sec',Av));Bi=AL[Av];B0=AL['seg_b1_row_sec'];AZ,B1,B2=8388608,9437184,10485760;AM=32;u={};B3=[]
	for A in D(AM):
		B4=A*1024;Bj=A0.randrange(1,4)*256;Cs=B4+Bj;u[AZ+16*A]=B4;u[AZ+16*A+8]=Cs
		for Ct in D(0,Bj,8):Bk=A0.randrange(1<<64);u[B1+B4+Ct]=Bk;B3.append(Bk)
	Aa,u,Bl=V(Bh,AL,{19:AZ,24:B1,21:AM,22:Bi,25:B2},u,pc0=B0,pc_ge=B0);Cu=[u.get(B2+8*A)for A in D(I(B3))];Bm=AJ
	for Cv in('b1_sync_apply','b1_apply',Av):Ab=re.search(f"//@seg {Cv}\\n(.*?)//@end",BX,re.S);Cw={W(A)for A in re.findall('\\b[xw](\\d+)\\b',Ab.group(1))};Bm&=Cw.isdisjoint({19,21,22,23,24})
	Cx=['ret'if A=='ret x23'else A for A in Bh];Bn=AI
	try:V(Cx,AL,{19:AZ,24:B1,21:AM,22:Bi,25:B2},dict(u),mx=20000,pc0=B0)
	except Au:Bn=AJ
	u2={};B3o=[]
	for A in D(19):
		B4=A*1024;Bj=256;u2[AZ+16*A]=B4;u2[AZ+16*A+8]=B4+Bj
		for Ct in D(0,Bj,8):Bk=A0.randrange(1<<64);u2[B1+B4+Ct]=Bk;B3o.append(Bk)
	Aa2,u2,_=V(Bh,AL,{19:AZ,24:B1,21:19,22:Bi,25:B2},u2,pc0=B0,pc_ge=B0);Bo=Cu==B3 and [u2.get(B2+8*A)for A in D(I(B3o))]==B3o and Aa[21]==0 and Aa2[21]==0 and Aa[23]==AV and Bl<=4*AM+2*(AM//16)+7 and Bm and Bn;R+=not Bo;Bp=(Bl-6)/AM;Bq,Cy=h(d,'inv64_odd');B5=0;B6=0
	for B7 in[1,3,5,7,(1<<64)-1]+[A0.randrange(1<<64)|1 for A in D(32)]:
		Br,X,Cz=V(Bq,Cy,{0:B7},{});B5+=(B7*Br[1]&K!=1)+(Cz!=21)
		if B7==3:B6=Br[1]
	R+=B5+(B6!=0xaaaaaaaaaaaaaaab);C_,D0=h(d,'r4_s0');D1,D2=h(d,'r2_s0_x2');A4=0
	for F in M.NTT3_PRIMES+M.NTT2_52_PRIMES:
		AN=2
		while pow(AN,(F-1)//2,F)==1 or(F-1)%3==0 and pow(AN,(F-1)//3,F)==1 or(F-1)%5==0 and pow(AN,(F-1)//5,F)==1:AN+=1
		Ac=pow(AN,(F-1)//4,F);D3=(Ac<<64)//F;i=5242880;Ad={};j=[[2*F-1 if A>>B&1 else 0 for B in D(4)]for A in D(16)]+[[A0.randrange(2*F)for A in D(4)]for A in D(16)]
		for(v,B)in A6(j):
			for A in D(4):Ad[i+32*v+8*A]=B[A]
		X,Ad,D4=V(C_,D0,{0:i,19:F,20:2*F,22:Ac,23:D3,24:i+32*I(j)},Ad);A4+=D4!=27*I(j)
		for(v,B)in A6(j):AO=[Ad[i+32*v+8*A]for A in D(4)];B8=[(B[0]+B[2]+B[1]+B[3])%F,(B[0]-B[2]+Ac*(B[1]-B[3]))%F,(B[0]+B[2]-B[1]-B[3])%F,(B[0]-B[2]-Ac*(B[1]-B[3]))%F];A4+=max(AO)>=4*F or[A%F for A in AO]!=B8
		Ae={}
		for(v,B)in A6(j):
			for A in D(4):Ae[i+32*v+8*A]=B[A]
		X,Ae,D5=V(D1,D2,{0:i,20:2*F,24:i+32*I(j)},Ae);A4+=D5!=12*I(j)
		for(v,B)in A6(j):AO=[Ae[i+32*v+8*A]for A in D(4)];B8=[(B[0]+B[1])%F,(B[0]-B[1])%F,(B[2]+B[3])%F,(B[2]-B[3])%F];A4+=max(AO)>=4*F or[A%F for A in AO]!=B8
	R+=A4;B9,D6=h(d,'emit9_step1');R+=I(B9)!=6;BA,BB,Bs,D7=1048576,2097152,4194304,1<<48;w={}
	for A5 in D(5):w[BA+8*A5]=Bs+A5*65536+64
	D8=[11,22,0,44,55]
	for A in D(5):w[BB+8*A]=D7+D8[A]
	BC={1:8,2:BA,5:BB,26:8,27:8};Bt={A:[]for A in D(5)}
	for A in D(5):D9=w[BB+8*A];Bt[A].append(D9);BC,w,DA=V(B9,D6,{1:8,2:BC[2],5:BC[5],26:8,27:8},w);R+=DA!=6
	for A5 in D(5):Bu=Bs+A5*65536+64;DB=(w[BA+8*A5]-Bu)//8;R+=[w[Bu+8*A]for A in D(DB)]!=Bt[A5]
	Bv=M.load_data();Ah=Bv['t4_geom'];Ai=Ah['EMB_ZK'];Aj=[]
	for DC in Ah['UMATS']:s=[DC[A][0]for A in D(6)];Aj.append([O(s[B]*Ai[A][B][0]for B in D(6))**2+O(s[B]*Ai[A][B][1]for B in D(6))**2 for A in D(3)])
	k=[[P(A).limit_denominator(10**9)-1 for A in A]for A in Aj];N=[[t(A)for A in A]for A in k]
	def A7(P0,g0):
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
	def BD(P0):A=P0;return abs(O(A[B][0]*A[B-1][1]-A[B-1][0]*A[B][1]for B in D(I(A))))if I(A)>2 else P(0)
	BE=[(P(1),P(0),P(0)),(P(0),P(1),P(0)),(P(0),P(0),P(1))]
	def Ak(ui,sh):B=[Aj[ui][(A-sh)%3]for A in(0,1,2)];return q(D(6),key=lambda vi:max(abs(Aj[vi][A]-B[A])for A in(0,1,2)))
	def Bw(cuts):
		E=cuts;O=[(J,E[0])]+[(E[A],E[A+1])for A in D(I(E)-1)]+[(E[-1],J)];Q=[];R=P(0)
		for A in D(3):
			U,V=(A+1)%3,(A+2)%3;L=[0,0,0];L[A]=1;L[U]=-1;M=[0,0,0];M[A]=1;M[V]=-1;W=A7(A7(BE,L),M);S,T=Ak(3,A),Ak(5,A)
			for(F,G)in O:
				B=W
				if F is not J:B=A7(B,[k[S][A]-F for A in(0,1,2)])
				if G is not J:B=A7(B,[G-k[S][A]for A in(0,1,2)])
				if I(B)<3:continue
				for(H,K)in O:
					C=B
					if H is not J:C=A7(C,[k[T][A]-H for A in(0,1,2)])
					if K is not J:C=A7(C,[K-k[T][A]for A in(0,1,2)])
					N=BD(C)
					if N>0:R+=N;X=[t(max(k[A][0]*B[0]+k[A][1]*B[1]+k[A][2]*B[2]for B in C))+1e-09 for A in D(6)];Q.append((t(N),X,A,t(F)if F is not J else-1e9,t(G)if G is not J else 1e9,t(H)if H is not J else-1e9,t(K)if K is not J else 1e9))
		return Q,R
	DD=[P(A,100)for A in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)];DE=[P(-15,100)];BF,Bx=Bw(DD);BG,By=Bw(DE);BH=I(BF);Bz=I(BG);Y,G=M.QA_MAX,.455;l,m,DF=G,Y-G,G**3;B_=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;DG=U/(.15**3+3./Y**3*(B_(Y)-B_(.15)));DH=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in BF];DI=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in BG]
	def C0(fs):
		H=[O(1<<A for A in D(6)if B[1+A]>Q)for B in fs];F=[]
		for E in D(64):
			G=[]
			for(C,J)in zip(fs,H):
				if E&~J:continue
				A=sorted([(A,-U/C[1+A])for A in D(6)if E>>A&1],key=lambda x:-x[1]);B=sorted([(A,-U/C[1+A])for A in D(6)if not E>>A&1 and C[1+A]<Q],key=lambda x:x[1]);G.append((C[0],I(A),A[0][0]if A else 0,A[0][1]if A else Q,A[1][0]if I(A)>1 else 0,A[1][1]if I(A)>1 else Q,A[2:]if I(A)>2 else(),I(B),B[0][0]if B else 0,B[0][1]if B else Q,B[1][0]if I(B)>1 else 0,B[1][1]if I(B)>1 else Q,B[2:]if I(B)>2 else()))
			F.append(G)
		return F
	DJ=C0(DH);DK=C0(DI);DL,DM,DN=N[0];DO,DP,DQ=N[1];DR,DS,DT=N[2];DU,DV,DW=N[3];DX,DY,DZ=N[4];Da,Db,Dc=N[5];C1=z.ceil;C2=z.floor
	def C3(cs,m,qc,bn,i0,d0,i1,d1,sc,_i=W,_F=G,_L=Y,_D=DF,_Z=Q,_B=DG):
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
	Al,A8,AP=32,4,4;Am=[]
	for C4 in D(A8):
		for C5 in D(A8):BI,BJ=C4/A8,(C4+1)/A8;BK,BL=C5/A8,(C5+1)/A8;Am.append(((BI,BK),(BJ,BK),(BI,BL)));Am.append(((BJ,BL),(BJ,BK),(BI,BL)))
	Dd=M.K_RAD_B1A/l;De=l/M.K_RAD_B1A;Df=M.K_RAD_B1A/m;Dg=m/M.K_RAD_B1A;Dh=M.K_RAD_B1B/l;Di=l/M.K_RAD_B1B;Dj=M.K_RAD_B1B/m;Dk=m/M.K_RAD_B1B;An=Al*I(Am);C6=[Q]*5;C7=[Q]*5;C8=BV.Random(20261129);Ao=C8.random;Dl=U/Al
	for Dm in D(Al):
		Dn=Dm/Al
		for(Do,C9,CA)in Am:
			BM,BN=Do;Dp,Dq=C9[0]-BM,C9[1]-BN;Dr,Ds=CA[0]-BM,CA[1]-BN;s=[];CB=[];CC=[];CD=[];CE=[]
			for X in D(AP):
				S=Y*(Dn+Dl*Ao())**(U/3.);AQ=Ao();AR=Ao()
				if AQ+AR>U:AQ=U-AQ;AR=U-AR
				Z=BM+AQ*Dp+AR*Dr;b=BN+AQ*Dq+AR*Ds
				if Z+b>U:Z=U-Z;b=U-b
				A9=U-Z-b;CF=S*(DL*Z+DM*b+DN*A9);CG=S*(DO*Z+DP*b+DQ*A9);CH=S*(DR*Z+DS*b+DT*A9);CI=S*(DU*Z+DV*b+DW*A9);CJ=S*(DX*Z+DY*b+DZ*A9);CK=S*(Da*Z+Db*b+Dc*A9);CL=CF,CG,CH,CI,CJ,CK;Ab=(CF<0)|(CG<0)<<1|(CH<0)<<2|(CI<0)<<3|(CJ<0)<<4|(CK<0)<<5;CM=Y if U-S>Y else U-S;Dt,Du,Dv=C3(CL,Ab,CM,DJ,Dd,De,Df,Dg,AJ);Dw,Dx,X=C3(CL,Ab,CM,DK,Dh,Di,Dj,Dk,AI);s.append(Dt);CB.append(Du);CC.append(Dv);CD.append(Dw);CE.append(Dx)
			for(CN,CO)in A6((s,CB,CC,CD,CE)):CP=O(CO)/AP;C6[CN]+=CP;C7[CN]+=O((A-CP)**2 for A in CO)/(AP-1)/AP
	AA=[C6[A]/An for A in D(5)];AB=[z.sqrt(C7[A])/An for A in D(5)];c=[AA[A]+3.78*AB[A]for A in D(5)];CQ,CR,X,X,X,Dy=M.build_exact_int_geom(Ah);Ap=Bv[Ce];BO,CS,BP,Dz=Ap['wa'],Ap['wb'],Ap['ra0'],Ap['rb0_ga'];AS=BO*W(Af(BP*BP))*Dy;D_=Ah['GA'];x=[[Q]*6 for A in D(6)]
	for H in D(6):
		for T in D(H+1):CT=D_[H][T]-O(x[H][A]*x[T][A]for A in D(T));x[H][T]=z.sqrt(CT)if H==T else CT/x[T][T]
	AT=[[Q]*6 for A in D(6)]
	for H in D(6):
		AT[H][H]=U/x[H][H]
		for T in D(H):AT[H][T]=-O(x[H][A]*AT[A][T]for A in D(T,H))/x[H][H]
	E0=[[A for A in BF if A[2]==B]for B in D(3)];E1=[[A for A in BG if A[2]==B]for B in D(3)];E2=[(Ak(3,A),Ak(5,A))for A in D(3)];AC=z.sumprod;Aq=lambda mat,v:v[0]*AC(mat[0],v)+v[1]*AC(mat[1],v)+v[2]*AC(mat[2],v)+v[3]*AC(mat[3],v)+v[4]*AC(mat[4],v)+v[5]*AC(mat[5],v)
	def CU(v):A=[O(v[B]*Ai[A][B][0]for B in D(6))**2+O(v[B]*Ai[A][B][1]for B in D(6))**2 for A in D(3)];B=A[0]+A[1]+A[2];return A[0]/B,A[1]/B,A[2]/B
	def E3(eb,sc_by_c):
		A=eb;E=0 if A[0]>=A[1]and A[0]>=A[2]else 1 if A[1]>=A[2]else 2;C,D=E2[E];F=N[C][0]*A[0]+N[C][1]*A[1]+N[C][2]*A[2];G=N[D][0]*A[0]+N[D][1]*A[1]+N[D][2]*A[2]
		for B in sc_by_c[E]:
			if B[3]-1e-12<=F<=B[4]+1e-12 and B[5]-1e-12<=G<=B[6]+1e-12:return B[1]
	AD=AE=AF=Ar=0;E4=C8.gauss
	while Ar<2000:
		BQ=[E4(0,1)for A in D(12)];CV=Ao()**(U/12.)/z.sqrt(O(A*A for A in BQ));As=[W(Af(O(AT[B][A]*BQ[B]*CV*BP for B in D(A,6))))for A in D(6)];A3=[W(Af(O(AT[B][A]*BQ[6+B]*CV*Dz for B in D(A,6))))for A in D(6)]
		if not any(As)or not any(A3):continue
		BR=BO*Aq(CQ,As);BS=CS*Aq(CQ,A3)
		if BR+BS>AS or 20*BR>17*AS or 20*BS>17*AS:continue
		if any(BO*Aq(CR[A],As)+CS*Aq(CR[A],A3)<0 for A in D(6)):continue
		Ar+=1;S=BR/AS;AU=BS/AS;BT=CU(As);AX=CU(A3);E5=[N[A][0]*BT[0]+N[A][1]*BT[1]+N[A][2]*BT[2]for A in D(6)]
		for(AG,E6,n)in((o,E0,M.K_RAD_B1A),('2',E1,M.K_RAD_B1B)):
			CW=E3(AX,E6)
			if CW is J:
				if AG==o:AD+=1;AF+=1
				else:AE+=1
				continue
			g=Q;y=q(Y,U-S);CX=AJ
			for A in D(6):
				BU=S*E5[A];At=CW[A]
				if BU<Q:
					if At<=Q:CX=AI;break
					CY=-BU/At
					if CY>g:g=CY
				elif At<Q:
					CZ=BU/-At
					if CZ<y:y=CZ
			if not CX or g>y:
				if AG==o:AD+=1;AF+=1
				else:AE+=1
				continue
			if AU<=G:
				Ca=q(G,C1(q(G,y)*n/l)*(l/n));E7=Q if g<=Q else C2(g*n/l)*(l/n)
				if not(g<=G and AU<=Ca+1e-12):
					if AG==o:AD+=1
					else:AE+=1
				if AG==o and not(g<=G and E7-1e-12<=AU<=Ca+1e-12):AF+=1
			else:
				Cb=q(Y,G+C1((q(Y,y)-G)*n/m)*(m/n));E8=G if g<=G else G+C2((g-G)*n/m)*(m/n)
				if not(y>G and AU<=Cb+1e-12):
					if AG==o:AD+=1
					else:AE+=1
				if AG==o and not(y>G and E8-1e-12<=AU<=Cb+1e-12):AF+=1
	AH=(Ck-1)/e
	for _s in(1,A1//8,A1//4,A1//3,A1*2//5,A1//2-1,A1//2):
		_L={};_,_L,_c=V(BZ,Ba,{7:A2+8*Ax,12:8*A1,13:r,14:r+8*e,20:8*_s,22:1},_L);AH=max(AH,(_c-1)/e);_k=Ax;_h={}
		for _i in D(e):_k=(_k+_s)%A1;R+=_L.get(r+8*_i)!=A2+8*_k;_h[_k]=_h.get(_k,0)+1
		for _f,_v in _h.items():R+=_L.get(A2+8*_f)!=_v
	Cc=(Cn-1)/e;Cd=(Cr-1)/128.;EA=c[0]<=M.S_B1A_SEC and c[1]<=M.RUNS_B1A_SEC and c[2]<=M.S_SC_SEC and c[3]<=M.S_B1B_SEC and c[4]<=M.RUNS_B1B_SEC;EB=R==0 and Be and AH<=3.28 and AH+Cc<=M.C_LIST_B1 and AH+M.B2_PREFIX_MULT*Bf<=M.C_LIST_B2 and Cd*2.<=1.035 and Bp<=M.C_B1_ROW_RUN and BH==Aw.N_SEC==M.N_SEC_B1A and Bz==M.N_SEC_B1B and Bx==BD(BE)and By==BD(BE)and Aw.SEC_PAD==1+BH*128 and EA and Ar==2000 and AD==0 and AE==0 and AF==0;return E(ok=EB,errs=R,list_p1_ir=C(AH,4),list_b1_total_ir=C(AH+Cc,4),list_b2_rates=Co,list_b2_total_ir=C(AH+M.B2_PREFIX_MULT*Bf,4),list_b2_e2e_consumer_ok=Be,bcast_ir_per_16b=C(Cd*2.,5),b1_row_sec_ir=C(Bp,4),b1_row_sec_e2e_ok=Bo,inv64_odd_ops=I(Bq),inv64_odd_x3_hex=hex(B6),inv64_odd_errs=B5,ntt_s0_emu_errs=A4,ebody_ops=I(B9),delta2_12x12_sectors=BH,delta2_2x2_sectors=Bz,delta2_areas_exact=[a(Bx),a(By)],mc_samples=An*AP,mc_strata=An,mc_z=3.78,mc_s_b1a=E(mean=C(AA[0],5),se=C(AB[0],5),ub=C(c[0],5),cap=M.S_B1A_SEC),mc_runs_b1a=E(mean=C(AA[1],3),se=C(AB[1],3),ub=C(c[1],3),cap=M.RUNS_B1A_SEC),mc_s_sc=E(mean=C(AA[2],5),se=C(AB[2],5),ub=C(c[2],5),cap=M.S_SC_SEC),mc_s_b1b=E(mean=C(AA[3],5),se=C(AB[3],5),ub=C(c[3],5),cap=M.S_B1B_SEC),mc_runs_b1b=E(mean=C(AA[4],3),se=C(AB[4],3),ub=C(c[4],3),cap=M.RUNS_B1B_SEC),jointvor_lattice_pairs=Ar,fn_b1a=AD,fn_b1b=AE,fn_sc=AF)
def main():
	BW='prod_256orb_draws_per_stratum';BX='frac_reg';BY='gate_passes';As='log2_V';At='gate_K';Af='succ_decl';BZ='boot_2gate_mono';Ba='boot_dp_surv_exact_nl_se';Bb='boot_dp_surv_exact_nl';Ah='kernels_pt.s';AI='shipped_all_on';AJ='p_min';AC='lf';U='exc';X=time.time();Bc=sys.stdin.read().strip()if not sys.stdin.isatty()else'';W=j.loads(Bc)if Bc else{};D=W.get(s,'default');K=j.loads((i/BS).read_text());L=K['track']
	if D=='filtsim':Ai=N(W.get('log2U',17));Au=N(W.get('seed',945));Av=k.verify_live_filtsim_z6(log2U=q(AA(Ai,10),19),seed=Au,W_target=19,check_kernel=Ai<=17,texc_abs=W.get('texc'));BvFS=k.verify_full_spectrum_h3(seeds=(Au,Au+1,Au+2));T(j.dumps(E(track=L,part=D,checks_ok=Av[H]and BvFS[H],all_ok=Av[H]and BvFS[H],live_filtsim_z6=Av,full_spectrum_h3=BvFS,elapsed_s=C(time.time()-X,3))));return
	if D=='ablation':
		CU=M.load_data()[G];import stor_bound as B;from fractions import Fraction as Aw
		def CG(sec=1,lst=1,em7=1,pt=1,lla=1,c47=1,v50=1,v51=1,v52=1,v53=1,v54=1,v55=1,v61=1,v62=1,v63=1,sm_crt=1,v65=1,v66=1,ct544=1,v68=1,v69=1,pj719=1,canon=1,v70=1,q2=1,lam4=1,f067=1,exc394=1,bot_sub=1,ls64_l2=1,ls64_pr=1,pt_geo26=1,em8_448=1,lll_ms=1,knap_s4=1,boot_siv=1,band_d1=1,multi_lb=1):
			F='p_lat';G='p_mid';I='lx2';J='lg';H='slack';D='p_cut';K=[(m,{k:v for k,v in m.__dict__.items()if type(v)in(bool,int,float,Aw,tuple)})for m in(M,DESC,B,A5)],dict(M.OP)
			if not sec:M.S_B1A_SEC=y;M.RUNS_B1A_SEC=y;M.S_B1B_SEC=y;M.RUNS_B1B_SEC=y;M.S_SC_SEC=y;M.B1_PREF_COV=1.008
			if not lst:M.C_LIST_B1=24.7;M.C_LIST_B2=40.75
			if not em7:M.C_LAT_EMIT=6.75;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not c47:M.C_HIT_LO=2.828;M.C_SCAN_G8=201./1024.;M.C_LAT_EMIT=5.821;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			if not v50:M.C_LIST_B1=9.02;M.C_B1C_ROW=57.;M.C_HIT_LO=1.83;M.C_LAT_APPLY=1.331;M.C_LAT_EMIT=5.681;M.C_LAT_LEAF=7.012;M.PT_FB_EXC=.025;M.OP[D]=4e1;B.Y=1<<30
			if not v51:M.C_LAT_EMIT=4.629;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY;M.PT_FB_EXC=.028;M.OP[D]=4e1;B.Y=1<<30
			if not q2:DESC.BOUND_CELL_Q2_ON=V
			if not lam4:M.LA_MONT4_ON=V
			if not f067:M.F0_67_ON=V;M.C_SCAN_ZERO=.4
			if not exc394:M.OP[U]=.041;M.OP[D]=37.;M.C_LAT_EMIT=5.038;M.C_LAT_LEAF=6.298;M.PT_FB_EXC=.049;M.PT_BUILD_IR=2.**30.52;B.R_A_MAX=Aw(415,1)
			if not v70:M.OP[AC]=64.;M.OP[J]=64.;M.OP[I]=64.;M.OP[U]=.075;M.OP[AJ]=20;M.OP[G]=42.;M.OP[F]=42.;M.TEXC_REL=6e-06;M.NU_SW_CAP=8e-06;M.NU_L_CAP=8e-06;M.C_LAT_EMIT=4.726;M.C_LAT_LEAF=5.986;M.PT_FB_EXC=.048;M.PT_BUILD_IR=2.**30.57;M.C_LAT_LLL=2.**30.66
			if not pj719:A5.PJ719_ON=V
			if not canon:M.CANON_EXACT_ON=V
			if not v69:M.OP[U]=.105;M.TEXC_REL=1e-05;M.NU_SW_CAP=1.25e-05;M.NU_L_CAP=1.25e-05;M.NC27=1e-06;M.C_LAT_EMIT=4.602;M.C_LAT_LEAF=5.862;M.PT_FB_EXC=.054;M.PT_BUILD_IR=2.**30.64
			if not v68:M.OP[U]=.125;M.C_LAT_EMIT=4.524;M.C_LAT_LEAF=5.784;M.PT_FB_EXC=.057;M.PT_BUILD_IR=2.**30.84
			if not ct544:DESC.CT_CUT=55.;DESC.BOT_R=69;DESC.G_HI_ONE_ON=V;DESC.BOT_SUBBINS_ON=V
			if not v66:M.OP[U]=.15;M.OP[D]=38.;M.OP[G]=43.;M.OP[F]=43.;M.P_B1_SPLIT=34.;M.C_LAT_EMIT=4.474;M.C_LAT_LEAF=5.734;M.PT_FB_EXC=.048;M.PT_BUILD_IR=2.**30.84;DESC.CT_CUT=55.;DESC.BOT_R=69;DESC.BOT_SUBBINS_ON=V
			if not v65:M.OP[U]=.175;M.C_LAT_EMIT=4.37;M.C_LAT_LEAF=5.63;M.PT_FB_EXC=.044
			if not sm_crt:M.SM_CRT_ON=V
			if not v63:M.OP[U]=.23;M.C_LAT_EMIT=4.284;M.C_LAT_LEAF=5.544;M.PT_FB_EXC=.049;M.SM_CRT_ON=V
			if not v62:M.OP[U]=.25;M.W_ROW=22.5;M.NU_SW_CAP=7.2e-05;M.NU_L_CAP=7.2e-05;M.TEXC_REL=5.5e-05;M.K5_CAP=8.1;M.NC27=7e-06;M.K5_LLA=2.85;M.C_LAT_LLL=2.**30.66;M.C_LAT_EXC=2.**31.68;DESC.SIEVE_HIT=10.6;DESC.PAIR_SETUP=65888196.;DESC.FIX_LLL=402e9
			if not v61:M.OP[AC]=62.1;M.OP[J]=61.5;M.OP[I]=61.5;M.OP[U]=.508;M.OP[AJ]=24;M.OP[D]=38.9;M.OP[G]=44.;M.OP[F]=44.;M.OP[H]=111.5;M.W_ROW=100.5;M.NC27=1.5e-05;M.K5_LLA=1.65;M.K5_CAP=8.;M.TEXC_REL=.000115;M.NU_SW_CAP=.00016;M.NU_L_CAP=.00016;M.C_LAT_EMIT=3.845;M.C_LAT_LEAF=5.105;M.PT_FB_EXC=.039;M.PT_BUILD_IR=2.**31.23;M.C_LAT_LLL=2.**32.82;M.C_LAT_EXC=2.**31.83;B.Y=1<<29;B.R_A_MAX=Aw(553,1);B.EPS_OR_MAX=Aw(35,10000);B.E8_INNER_SHELLS=33;B.B=13;B.E=50;B.STAGEB_G_SP=64388;B.F_NODE_SP=8913729388276375
			if not v55:M.OP[AC]=61.5;M.OP[U]=.56;M.OP[H]=111.;M.OP[D]=39.;M.C_LAT_EMIT=3.9;M.C_LAT_LEAF=5.16;M.PT_FB_EXC=.031;M.NC27=4e-05;M.C_SRT_G_LEAF=45225.;M.C_LAT_LLL=2.**34.5;M.PT_BUILD_IR=2.**31.6;M.C_LIST_B1=6.78;M.P_B1_SPLIT=35.;M.K5_LLA=1.25
			if not v54:M.OP[U]=.64;M.C_LAT_EMIT=3.92;M.C_LAT_LEAF=5.18;M.NC27=6.3e-05;M.PT_FB_EXC=.036;M.C_SRT_G_LEAF=45225.;M.C_UNIT_5=6.71;M.K5_CAP=8.7;M.KH_G_CAP=.17;M.TEXC_REL=.000145
			if not v53:M.OP[U]=.72;M.C_LAT_EMIT=3.997;M.C_LAT_LEAF=5.257;M.NC27=6.1e-05;M.PT_FB_EXC=.03
			if not v52:M.C_HIT_LO=1.81;M.C_B1_ROW=49.;M.C_B1C_ROW=33.;M.C_LAT_EMIT=4.37;M.C_LAT_APPLY=1.272;M.C_LAT_LEAF=5.642;M.OP[H]=112.6;B.Y=1<<30
			if not bot_sub:DESC.BOT_SUBBINS_ON=V
			if not ls64_pr:M.C_LAT_EMIT=4.978;M.C_LAT_LEAF=6.238;M.PT_FB_EXC=.065
			if not ls64_l2:M.C_LAT_EMIT=5.058;M.C_LAT_LEAF=6.318;M.PT_FB_EXC=.064
			if not pt_geo26:M.C_LAT_EMIT=4.838;M.C_LAT_LEAF=6.098;M.PT_BUILD_IR=2.**29.39;M.PT_FB_EXC=.067;M.SC_GUARD_DELTA=.005;B.EPS_OR_MAX=Aw(50,10000);B.DELTA=Aw(50,10000)
			if not em8_448:M.C_LAT_EMIT=4.872;M.C_LAT_LEAF=6.132;M.PT_FB_EXC=.056;M.P_B1_SPLIT=32.
			if not lll_ms:M.C_LAT_LLL=2.**28.13;M.C_LAT_EXC=2.**27.3;M.PT_BUILD_IR=2.**27.25;DESC.PAIR_SETUP=118e5
			if not knap_s4:DESC.BOOT_KNAP_S4_ON=V
			if not boot_siv:DESC.BOOT_SIEVED_ON=V
			if not band_d1:DESC.DESCBK_BANDED_ON=V
			if not multi_lb:DESC.MULTI_LB_ON=V
			M.PT_ON=Ab(pt);M.LLA_ON=Ab(lla);M._DESC_CACHE.clear();M.Am.clear()
			try:A=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.)
			finally:[m.__dict__.update(d)for m,d in K[0]];M.OP.update(K[1]);M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),succ_decl=A[Af],gate_K=A[A9],collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][Aa],6),lat_b2=C(A[o][BR],6),cof=C(A[o]['cof'],6))
		_m=lambda z:tuple(0 if i in z else 1 for i in AX(38));CH=E(shipped_all_on=_m([]),v75_all_off=_m([24, 25, 26, 27]),LA_MONT4_off=_m([25]),F0_67_off=_m([26]),v75_exc394_off=_m([27]),v73_all_off=_m([23, 24, 25, 26, 27]),PJ719_off=_m([21]),CANON_off=_m([22]),v69_exc_off=_m([20, 23]),v69_all_off=_m([20, 21, 22, 23]),CT544_off=_m([18, 19, 20, 23]),v68_all_off=_m([17, 18, 19, 20, 21, 22, 23]),v65_off=_m([16, 17, 18, 19, 20, 21, 22, 23]),SM_CRT_off=_m([15]),v63_off=_m([14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v62_off=_m([13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v61_off=_m([12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v55_off=_m([11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v54_off=_m([10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v53_off=_m([9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v52_off=_m([8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v51_off=_m([7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]),v50_off=_m([6]),C47_RPN_off=_m([5]),SECTORS_off=_m([0]),LISTS_LS64_off=_m([1]),EMIT7_off=_m([2]),PT_off=_m([3]),L_LA_off=_m([4]),BOT_SUBBINS_off=_m([28]),LS64_L2_HAND_off=_m([29]),LS64_PAIR_ROW_off=_m([30]),PT_GEO26_off=_m([31]),EMIT8_448K_off=_m([32]),LLL_MS_off=_m([33]),KNAP_S4_off=_m([34]),BOOT_SIEVED_off=_m([35]),BAND_D1_off=_m([36]),MULTI_LB_off=_m([37]));Y={A:CG(*B)for(A,B)in CH.items()};Ax=lambda k:Y[k][n];w=E(shipped_equals_declared=r(Ax(AI)-z(K[n]))<=2.5e-09 and Y[AI][Af]==K[AV]and Y[AI][At]==K[At],each_switch_lowers_the_claim_from_all_on=b(Ax(AI)<Ax(A)for A in Y if A!=AI));p=k.verify_live_bareiss_12d_lll(seed=20261120);Bd=DESC.verify_descbk_constants(M,a(i/A1),p);w['descbk_constants_ok']=Bd[H];T(j.dumps(E(track=L,part=D,checks_ok=b(w.values()),all_ok=b(w.values()),descbk_constants=Bd,ablation_checks=w,ablation=Y,elapsed_s=C(time.time()-X,3))));return
	if D==CB:
		CI=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Ay={A:getattr(DESC,A)for A in DESC.DESCBK_TYPED}
		def CJ(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),exp_run_exact=A[S],two_logs=C(A[m][Aa],6),constants_off=Ag(off))
		Be=W.get('which','a');Bf=[A0,BQ,'PAIR_off','FIXB_off','OMEGA_off']if Be=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];Y={A:CJ(DESC.DESCBK_TYPED if A==BQ else()if A==A0 else CI[A[:-4]])for A in Bf};w=E(shipped_equals_declared=r(Y[A0][n]-z(K[n]))<=2.5e-09,each_item_off_raises_the_claim=b(Y[A0]['exp_run_exact']<Y[A]['exp_run_exact']for A in Bf if A!=A0 and any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in Y[A]['constants_off'])),constants_restored_after_the_states=b(getattr(DESC,A)==Ay[A]for A in Ay));T(j.dumps(E(track=L,part=D,which=Be,checks_ok=b(w.values()),checks=w,states=Y,typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=Ay,note='DESCBK (DESC.DESCBK_*): proved constants checked live vs counts/worst cases; states all_on/all_off/X_off (which=a: PAIR/FIXB/OMEGA, b: IDEAL/SCANZERO/HIT)',elapsed_s=C(time.time()-X,3))));return
	if D==AF:
		f=k.verify_swar_sb_u7_and_stageB();I=A5.verify_v32_all(M,a(i/A1),seed=20261123);Q=Ar.verify_v25_upgrades(seed=20261122);DH_=Ar.verify_dist_handoff(a(i));AK=Ae.verify_ntt55_harvey4p(a(i/Ah));AL=Ae.verify_v70_bound_and_mont4(a(i/Ah));CK=N.from_bytes(os.urandom(2),'big')%4096;Bg=AB.replay([CK]);g=E(swar_sb_u7_pure_int_and_stageB_ok=f[H]and f['det_occ_bound_ok']and f['p14_zero_gcd_gm_ok']and f[BP]and f['flat_array_zero_dict_build']and f['flat_sbu7_exact_ok']and f['zero_sort_exact_ok']and f['exact_slot_cutoff_M_t']and not f['qa_stored_in_record'],v32_upgrades_ok=I[H]and I['adic3_exact'][H]and I['ntt3_split_proto_errs']==0 and I['ctail_lazy_errs']==0 and I['bfi_b2_errs']==0 and I['delta_b1_errs']==0 and I['u16_range_ok']and I['sf_uses_survivor_upper_ok']and I['scan8_u16_errs']==0 and I['b1_delta_ops_ok']and I['boot_df_tree_ok']and I['srt_g_leaf_ok']and I['mul_kar_sb_ok']and I['v37_ntt_ok']and I['v39_emit8_ok']and I['v40_descent_ok']and I['step1_tab_8192_inv_errs']==0 and I['rho_tail_ok']and I['ret2d_per_prime_errs']==0 and I['ret2d_mc_ok']and I['exact_w2d_ok']and I['ls64_kernels_ok'],v25_upgrades_ok=Q[H]and Q['b1_e2e'][H]and Q['lat_apply_e2e'][H]and Q['a0_chord_kta_errs']==0 and Q['a0_chord_ai_order_errs']==0 and Q['cone3_s35_alg_ok']and Q['cone3_bijection_errs']==0 and Q['fd_rem0_u40_errs']==0 and Q['tbnz14_single_slot_errs']==0 and Q['sh17_x4_var_ks_errs']==0 and Q['b0_floor_div_nest_errs']==0 and Q['row_capacity_guard_errs']==0 and Q['dummy_sink_disjoint_ok']and Q['init_scan8_readonly_errs']==0 and Q['v28_wheel_ok'],dist_handoff_ok=DH_[H],ntt55_harvey4p_ok=AK[H],v75_bound_q2_and_mont4_ok=AL[H],boot_dp_random_lattice_replay_ok=Bg[H]);e=b(g.values());T(j.dumps(E(track=L,part=D,checks_ok=e,all_ok=e,checks=g,swar_sb_u7_stageB=f,v32_upgrades=I,v25_upgrades=Q,dist_handoff=DH_,ntt55_harvey4p=AK,v75_bound_q2_and_mont4=AL,boot_dp_replay=Bg,elapsed_s=C(time.time()-X,3))))
		if not e:raise AG(1)
		return
	if D=='pt':
		x=BV.pt_full(a(i),hb=N(W.get(An,0))or 5);T(j.dumps(E(track=L,part=D,checks_ok=x[H],all_ok=x[H],pt=x,elapsed_s=C(time.time()-X,3))))
		if not x[H]:raise AG(1)
		return
	if D=='dag_survivors':DESC.DAG_SURV_X=2.;Aj=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.);T(j.dumps(E(track=L,part=D,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(Aj[c],6),exp_run=C(Aj[S],6),two_dag=C(Aj[G]['two_dag'],4),two_logs=C(Aj[G]['two_log'],4)),elapsed_s=C(time.time()-X,3))));return
	if D in(AZ,BO):AN=q(AA(N(W.get('j0',0)),0),4095);Ak=q(AA(N(W.get('n',4)),1),8 if D==AZ else 40);x=AB.replay(Ag(AX(AN,AN+Ak)),full=R)if D==AZ else AB.mini_u5_sieved_boot_h5_audit(n_lats=Ak);T(j.dumps(E(track=L,part=D,checks_ok=x[H],replay=x,elapsed_s=C(time.time()-X,3))));return
	if D=='boot_evidence':
		Bi=AB.prod_amgm_tr4_gate_audit(n_lats=28,pts_per_lat=16);Bj=AB.mini_u5_sieved_boot_h5_audit(n_lats=30);Bk=EL.verify_band_d1(M,DESC,mode='full');A_=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.);Bl=DESC.verify_boot_gate_knapsack(A_[G],M.load_data()[G]);AO=Ab(Bi[H]and Bj[H]and Bk[H]and Bl[H]and A_[G]['boot_mono_ok']);T(j.dumps(E(track=L,part=D,checks_ok=AO,all_ok=AO,prod_amgm_tr4_gate=Bi,mini_u5_sieved_boot_h5=Bj,band_d1_boot_incidence=Bk,knap_1gate_exact=Bl,boot_mono_ok=A_[G]['boot_mono_ok'],elapsed_s=C(time.time()-X,3))))
		if not AO:raise AG(1)
		return
	if D=='hx':Ai=N(W.get('log2U',15));Au=N(W.get('seed',901));CL=N(W.get('m',10));Ak=N(W.get('n',8));AP=BU.run_hx_1d_kernel_z6(log2U=q(AA(Ai,11),17),seed=Au,m=CL,n=Ak);Z.HT_SEED_BASE=N(W.get(An,0))or 5;Bl=Z.verify_v20_lat_b2_and_srt(seed=20261121);Bm=CF(a(i/A1));Bn=Ab(AP[H]and Bl[H]and Bm[H]);T(j.dumps(E(track=L,part=D,checks_ok=Bn,all_ok=Bn,hx_z6=AP,v20_lat_b2_and_srt=Bl,s3a_c6_kernels_and_sectors=Bm,elapsed_s=C(time.time()-X,3))));return
	AQ=D==BN;AR=M.verify_tower_algebra_and_crt()if not AQ else Ac;t=M.verify_exhaustive_fd(R2=5e1)if not AQ else Ac;Bo=Ar.verify_nonprim_hnf_witnesses()if not AQ else Ac;AD=k.verify_12d_descent_lattices()if AQ else Ac
	if AQ:
		AS=k.verify_c6_pgf_and_hea_campaign();AT=DESC.verify_deg8_dispersion_and_prod_yield(seed=20261120);A6=AH.verify_c6_adaptive_h5_live();AU=AH.verify_h5c_omitted_incidence();Bp=k.verify_live_trim_pair();Bq=DESC.verify_v40_descent(M,A5._count_segs(a(i/A1)));g=E(v40_descent_ok=Bq[H],h5c_omitted_incidence_ok=AU[H]and DESC.G_HI_ONE_ON,descent_12d_lattices_24sq_24boot_ok=AD[H]and AD['prenorm_gate_uniform_ok']and AD['all_24_sq_reduced_live_by_bareiss_910']and AD['all_24_boot_bareiss_910_certified']and AD['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=AT[H]and AT['tower_u5_p27631_r27481_deg8_frec_verified']and AT['all_100_above_fb_1024']and AT['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=A6[H]and A6['strict_k1_zero_retry_protocol']and A6['live_k1_zero_retry_ok']and A6['live_witnesses_replayed']==3 and A6['after_fail_total']==1856 and A6['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=AS[H]and AS['exact_ideal_primitivity_checked']and AS['live_4_depth2_2hop_chains_exact']and AS['unified_bareiss_910_used'],live_trim_pair_ok=Bp[H]);e=b(g.values());T(j.dumps(E(track=L,part=D,checks_ok=e,all_ok=e,checks=g,descent_12d_lattices=AD,deg8_dispersion_and_prod_yield=AT,c6_adaptive_h5_live=A6,h5c_omitted_incidence=AU,c6_pgf_campaign=AS,live_trim_pair=Bp,v40_descent=Bq,elapsed_s=C(time.time()-X,3))))
		if not e:raise AG(1)
		return
	CM=k.verify_trim_pairs();v=AH.verify_h3_scaling_and_nu_h();Br=k.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121);Al=k.verify_live_genuine_c6_relation_filter(seed=20261120);Az=AH.verify_split_crt_norms_and_mp_rt(seed=20261120);u=k.verify_live_filtsim_ladder(seed=945);BvFS=k.verify_full_spectrum_h3(seeds=(945,));AP=BU.run_hx_1d_kernel_z6(log2U=15,seed=901,m=10,n=8);p=k.verify_live_bareiss_12d_lll(seed=20261120);AE=DESC.verify_live_z6_la_kernels(seed=20261120);A7=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120);AK=Ae.verify_ntt55_harvey4p(a(i/Ah));AL=Ae.verify_v70_bound_and_mont4(a(i/Ah));AU=AH.verify_h5c_omitted_incidence();Bs=k.verify_crt_sm_r2();Bv10=EL.verify_band_d1(M,DESC);Z.HT_SEED_BASE=N(W.get(An,0))or 1+N.from_bytes(os.urandom(2),'big')%16;h=Z.verify_ht_256orb(k_live=4);A_=BV.pt_light(a(i));Bt=Ar.verify_ht_pool(h);DH_=Ar.verify_dist_handoff(a(i));CN=AB.prod_amgm_tr4_gate_audit(n_lats=1,pts_per_lat=16);CO=E(status=A3,how_to_run={s:'boot_evidence'},note='full 32-lattice dual tr(G_B^4) AM-GM + 2x2 smin gate + 40-lattice miniature u=5 L_boot H5 dispersion audit');A=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.);Bu=A5.verify_exact_w2d_default(M);Bv=A5.verify_ls64_kernels(a(i/A1),full=V);CP=E(status=A3,how_to_run={s:'hx'});Bw=DESC.verify_cells_theta(M.load_data()[G]);Bx=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);A8=M.load_data()[B6];CQ=A8['bins'];CR=A8['nonprim_bins'];CS=O(A[2]for A in CQ)==A8[BM]and O(A[1]for A in CR)==A8[BL]and A8['n_in']==2000000 and A8[BM]+A8[BL]==2000000 and Bo[H];By={};Bz=R
	for(B_,C0)in K[m].items():C1=A[m][B_];AO=C1<=z(C0)+1e-12;By[B_]=E(computed=C(C1,9),declared=C0,ok=AO);Bz&=AO
	CT=u[H]and A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28']['n']>=4 and u[Aq][B0]>A[P][BT][B0]and u[Aq]['N_l_U']>A[P][BT]['N_l_U']and u[Aq]['tab_r']<M.TAB_R_CAP;B3,CV=Z.fp_prices_from_kernels(a(i/A1));C2=E(counted_k0_to_k10=B3,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=b(0<=B3[A]<=Z.FP_CL[A]for A in AX(11))and Z.FP_CL[11]>=AA(B3[2:]));C3=Z.wheel_prices_from_kernels(a(i/A1));C4=E(counted=C3,charged=Z.WHEEL_OPS,match=b(0<=C3[A]<=Z.WHEEL_OPS[A]for A in Z.WHEEL_OPS));C5=DESC.verify_descbk_constants(M,a(i/A1),p);g=E(fp_node_prices_counted_from_kernels_ok=C2['match']and A_['prices'][H],wheel_prices_counted_from_kernels_ok=C4['match'],algebra_sigma_w_and_crt_ok=AR[H]and AR['ntt3_shoup_butterfly_ok']and AR['ntt3_garner_crt_ok']and AR['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=t[H]and t[BP]and t['sigma_inv_exact']and t['max_order_dedekind_ok']and t['exact_frac_enum_ok']and t['certified_interval_ok']and t['global_hexagon_proof_ok']and t['unit_index1_proved'],lattice_b2_ht256_ok=h[H]and h['prod_256orb_exact_rejection_ht']and h['prod_256orb_uniform_random_root_choice']and h['prod_256orb_count']in(128,256)and h['prod_256orb_pt_fallback_orbits']==0,h3_scaling_and_nu_h_ok=v[H]and v['fixed_instance_deterministic_h3']and v['zero_loss_filtsim_ok']and v['all4_monotone_20_27']and v['hist_v4_exact_ok']and v['fg_dens_ok']and v['u_ram_all_lt_2p30'],trim_pairs_ok=CM[H],live_pool_hnf_subsample_ok=Br[H],live_genuine_c6_rel_filter_ok=Al[H]and Al[CE]==0 and Al[B2]==0,split_crt_norms_and_mp_rt_ok=Az[H]and Az['chained_1pass_b2_errs']==0,unplanted_5sm_bw_dlp_and_schur_ok=AP[H],live_bareiss_12d_lll_limb_ok=p[H]and p['inductive_sr_inv_ok']and p['input_uniform_wc_proved']and p['pair_setup_p59_proved']and p['pair_setup_p63_proved']and p['lat_b2_p61_proved'],live_z6_la_5limb_barrett_ok=AE[H]and AE['unit4_v4_expand_ok']and AE['unit4_8vec_ok']and AE['unit4_8vec_u64_idx_43b_ok']and AE['unit4_8vec_realistic_ir']<=M.C_UNIT_5,live_mont5_cios_and_suyama12_ecm_ok=A7[H]and A7['mont2_32_exact_ok']and A7['mont5_32_exact_ok']and A7['lehmer32_exact_ok']and A7['all_L_5_100_below_budget']and A7['ecm_1rung_t2_ok'],descbk_constants_ok=C5[H],pool_all_active_200k_ok=CS,filtsim_8scale_ladder_ok=CT,live_filtsim_z6_and_wmid_ok=u[H]and u['dim_monotonic_17_to_18']and u['w_mid_monotone_to_zero_ok']and u['w_mid_prod_per_side_zero'],live_64row_pure_k1_boole_wald_dag_ok=A[G][H]and A[G]['nodes']==504 and A[G]['mode']=='pure_k1_boole_wald_sieved_band_d1_boot'and A[G]['multi_lb_on']and A[G]['boot_lb']==62.5 and A[G]['p0_floor']==.001 and A[G]['p0_min']>=.001 and A[G][CD]<=.6 and A[G]['e_runs_per_log']<=2.5 and A[G]['mu_min']>=5e2 and A[G]['p0_max']<=.005 and A[G]['p_node_abort']==A2 and A[G]['p_repeat_loss']==A2 and A[G]['p_descent_fail']==A2 and A[G]['desc_cap_log2']==112.,rows_ok=Bz,exp_run_ok=A[S]<=z(K[S])and l.log2(O(2.**z(A)for A in K[m].values()))<=z(K[S])and l.log2(y+A[A9]/(1<<64)*2.**z(K[S]))<=z(K[n]),success_ok=A[BK]>=z(K[AV])and A[Af]==K[AV],gate_K_ok=A[A9]==K[At]and A[BY]and A['gate_prev_fails'],claim_ok=A[c]<=z(K[n])and N(A[Ap])<=N(K[Ap]),ram_ok=A[F][BJ]<=96.9199 and A[F][BJ]<1e2 and A[F]['peak_global_ram_cap_log2']<=96.9199 and A[F][d][H]and A[F]['n_sc_nodes_exp']==47 and A[F]['cs_blocks_max']<1<<26 and A[BI]['storage_cap_abort']==A2 and A[F][BH]<=63.9191 and A[F][BG]<=63.995 and A[F][BF]<=50.4512 and A[F]['score_arena_log2']<64. and A[F][BA]<=61.2 and A[F][BE]<=56.7 and A[F][d][AW]['bcoord_node_lt_2_64']and A[P][BD]<=61.2187 and A[P]['fits_1own']and A[G][BC]<=60.3102 and r(A[G][BC]-C(l.log2(M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[G][Ao]<=63.3102 and r(A[G][Ao]-C(l.log2(8.*M.pbits(0,A[G][BB],A4)/8.),4))<.0001 and A[F][d][AW]['stageb_g_fits_ok']and A[F][d][AW]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==8 and A[F][d]['f_node_L']==51 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP[AJ],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.OP[AC],M.KH_F_CAP)/64.)and A[F][d][B9]<=63.9278 and A[F][d][AW]['machine_lt_2_100']and AA(A[F][BH],A[F][BG],A[F][BF],A[F][d][B9],A[F][BA],A[F][BE],A[P][BD],A[G][Ao])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool'][BX])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<47.,manifest_subbounds_ok=A[F][As]<=92.6 and 385.<=A[F]['Ra']<=415. and A[F]['Rb_GA']<=67e1 and A[o]['rep_lo']<=1.15 and A[o]['occ_sb']==A2 and A[o]['hi_ap']==A2 and A[o][BR]<=4.25 and A[o][CC]<=.85 and A[o]['scan_zero']<=.23 and A[o]['cof']<=.78 and A[o]['total']<=7.05,e8_denom_le_current_pop_ok=Z.E8_LOG2_V_LO<=A[F][As]-.05 and A[F][As]-l.log2(M.load_data()[B5][BX])>Z.E8_LOG2_V_LO and O(A*(h[BW]-1.)/(B-1.)*O(B/A for(A,B,C)in C)/h[BW]for(A,B,C)in h['prod_256orb_strata_ht'])<l.log(M.OP['lx2']/M.OP['p_lat']),peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<M.OP[U]);J=A[G];g.update(pt_light_ok=A_[H],ht_pool_replay_and_pooled_bound_ok=Bt[H],cells_exact_ok=Bw[H],boot_gate_knapsack_ok=Bx[H],sieved_boot_amgm_tr4_gate_ok=CN[H],sieved_boot_ledger_and_mono_ok=J['boot_sieved_on']and J['boot_mono_ok']and J['boot_R']==84 and J['boot_lb']==62.5 and J['boot_L_top']==156 and J['boot_T']==1000 and J['boot_m_const']==1730. and J['boot_m0']==1680 and J['boot_smin_2x2_gate']==141.01 and J['boot_p_gate_lb']==.01 and J['boot_n10_exc_frac']<.002 and J['boot_mono_intervals']==127 and J['boot_gate_lll_mult']==100. and J['boot_band_d1_ram_log2']<62. and DESC.BOOT_ALPHA_G==A2 and J['boot_bp_g']<.01 and J['boot_e_balls']<1e2 and Bx['n_gates']==1);g.update(exact_w2d_default_ok=Bu[H],ls64_default_ok=Bv[H],ntt55_harvey4p_ok=AK[H],v75_bound_q2_and_mont4_ok=AL[H],h5c_omitted_incidence_ok=AU[H]and DESC.G_HI_ONE_ON,dist_handoff_ok=DH_[H],bot_subbins_ok=J['bot_subbins_on']and J['bot_subbins_n']==92 and J['bot_subbins_part_err']<1e-12 and J['bot_subbins_mu_min']>=5e2 and J['bot_subbins_p0_max']<=.005,crt_sm_r2_ok=Bs[H],band_d1_ok=Bv10[H]and Bv10['sq_g_norm_div_errs']==0 and Bv10['boot_g_norm_div_errs']==0,desc_fp_emu_ok=Bv10['desc_fp_emu'][H]and Bv10['desc_fp_emu']['bases_disjoint']and Bv10['desc_fp_emu']['zero_miss_ok']and Bv10['desc_fp_emu']['norm_div_g_errs']==0 and Bv10['desc_fp_emu']['norm_div_f_errs']==0 and Bv10['desc_fp_emu']['wrong_sign_neg_ctrl_detected']and Bv10['desc_fp_emu']['h_fp_d1_ok']and Bv10['desc_fp_emu']['h_fp_d2_ok'],full_spectrum_h3_zero_ao_ok=BvFS[H]);e=b(g.values());B4=E(pt_light=A_,ht_pool=Bt,dist_handoff=DH_,exact_w2d_default=Bu,ls64_default=Bv,ntt55_harvey4p=AK,v75_bound_q2_and_mont4=AL,h5c_omitted_incidence=AU,crt_sm_r2=Bs,band_d1=Bv10,full_spectrum_h3=E(ok=BvFS[H],ao_zero=BvFS['ao_zero'],peel_diff=BvFS['peel_full_1_635_diff'],mid_r1_ge2_U=BvFS['mid_4874_5080_r1_ge2_U'],mid_r1_gt20_U=BvFS['mid_4874_5080_r1_gt20_U'],dense_sw_U=BvFS['dense_gt20_all_1_635_sw_U'],n_runs=len(BvFS['live_zero_ao_runs']),max_N_sw_U=AA(a_['N_sw_U']for a_ in BvFS['live_zero_ao_runs']),max_c_live_U=AA(a_['c_live_U']for a_ in BvFS['live_zero_ao_runs']),min_mid_elim=q(a_['mid_4874_5080_elim']for a_ in BvFS['live_zero_ao_runs']),tot_errs=O(a_['cols_lost_rp']+a_['cols_lost_mg']+a_['rp_bs_errs']+a_['mg_bs_errs']+a_['ker_errs']for a_ in BvFS['live_zero_ao_runs'])),s3a_c6_kernels_and_sectors=CP,descent_cells_theta=Bw,boot_gate_knapsack=Bx,sieved_boot_amgm_tr4_gate=CN,boot_evidence_part=CO,track=L,part=D,checks_ok=e,all_ok=e,checks=g,algebra=AR,exhaustive_fd=t,swar_sb_u7_stageB=E(status=A3,how_to_run={s:AF},note=AY),v20_lat_b2_and_srt=h,fp_kernel_prices=C2,wheel_kernel_prices=C4,v25_upgrades=E(status=A3,how_to_run={s:AF},note=AY),v32_upgrades=E(status=A3,how_to_run={s:AF},note=AY),live_pool_hnf_subsample=Br,live_genuine_c6_rel_filter=Al,live_bareiss_12d_lll=p,live_mont5_cios_and_suyama12_ecm=A7,live_z6_la_kernels=AE,descbk=C5,nonprim_hnf_witnesses=Bo,diagnostics_part=E(status=A3,checks=['descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],how_to_run={s:BN},note='H5 scoped diagnostics (ADAPTIVE.md section 2) are not run in the default run (time limit); run them with part diagnostics'),h3_scaling_and_nu_h=v,split_crt_norms_and_mp_rt=Az,live_filtsim_z6=u,hx_unplanted_5sm_bw=AP,ledger=E(rows=By,exp_run=C(A[S],9),exp_run_decl=K[S],success=C(A[BK],8),success_decl=A[Af],success_decl_file=K[AV],gate_K=A[A9],gate_passes=A[BY],claim=C(A[c],9),claim_decl=K[n],score_numerator=K[Ap],fail_terms=A[BI]),geometry=A[F],per_cell=A[o],la=A[P],descent=A[G])
	if D in(B7,'full'):
		C6=M.compute_ledger(track=L,use_db=V);C7=M.compute_ledger(track=L,use_db=R,strict_per_owner=R,swar_probe=1e1);C8=M.compute_ledger(track=L,use_db=R,strict_per_owner=V);C9=M.compute_ledger(track=L,use_db=R,cap_scale=.8);CA=M.compute_ledger(track=L,use_db=R,srt_g_cap=.3);_pg0=DESC.BOOT_P_GATE_LB
		try:DESC.BOOT_P_GATE_LB=1e-6;CB_=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.)
		finally:DESC.BOOT_P_GATE_LB=_pg0
		_gk0=EL.FP_DESC_GK_UB
		try:EL.FP_DESC_GK_UB=(1.,)+tuple(1.25*x for x in _gk0[1:]);EL._FP_H2_C.clear();EL._BC_C.clear();M._DESC_CACHE.clear();CC_=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.)
		finally:EL.FP_DESC_GK_UB=_gk0;EL._FP_H2_C.clear();EL._BC_C.clear();M._DESC_CACHE.clear()
		_ha0=DESC.BOOT_H5_ALPHA
		try:DESC.BOOT_H5_ALPHA=.25;M._DESC_CACHE.clear();CD_=M.compute_ledger(track=L,use_db=R,c_tail_z6=364.)
		finally:DESC.BOOT_H5_ALPHA=_ha0;M._DESC_CACHE.clear()
		B4[B7]=E(plain_dickman_rho=E(exp_run=C(C6[S],6),claim=C(C6[c],6)),conservative_lat_b2_plus10=E(exp_run=C(C7[S],6),claim=C(C7[c],6)),conservative_srt_030_cap=E(exp_run=C(CA[S],6),claim=C(CA[c],6)),flat_shared_arena_ref=E(exp_run=C(C8[S],6),claim=C(C8[c],6)),de_bruijn_tighter_cap=E(exp_run=C(C9[S],6),claim=C(C9[c],6)),h_gate_1e6=E(exp_run=C(CB_[S],6),claim=C(CB_[c],6),boot_gate_lll_mult=CB_[G]['boot_gate_lll_mult']),desc_fp_gk_x125=E(exp_run=C(CC_[S],6),claim=C(CC_[c],6)),boot_h5_alpha025=E(exp_run=C(CD_[S],6),claim=C(CD_[c],6),boot_e_balls=C(CD_[G]['boot_e_balls'],4)))
	_bk=B4[G].get('boot_knap')
	if isinstance(_bk,E):_bk_s=E((k_,v_)for k_,v_ in _bk.items()if k_ not in('rows','w_vals','phi_vals','c_vals'));_bk_s['n_rows']=len(_bk.get('rows',()));B4[G]=E(B4[G],boot_knap=_bk_s)
	B4['elapsed_s']=C(time.time()-X,3);T(j.dumps(B4))
	if not e:raise AG(1)
if __name__=='__main__':main()