_H2='b2f80328778514c20953b65799396a95182179d82e305d66b746513cfbc4d31d';_H3=__import__
dP=all;dJ='w21_b15_build_batch_';dM='W46C_C1_68_ON';dN='_asm';dO='_off'
eR=1.05;eT='u3_nolse'
eQ=enumerate;dF=1e-12;dG=20261120;dH=131072;dI=1e-09;dK=20261129;dL=2.5e-09;e9='kernels_w11_boot_ecm.s';ea='kernels_w11_cof_b15.s';ed='kernels_v32.s';eh='W54_W30_HONEST_ON';ei='kernels_w11_dmr.s';ej='W5170_LA_LS64_ON';en='kernels_w11_s4.s';eq='crt14_node_log2';er='W5170_LLL12_ON';ev='kernels_desc.s';ey='kernels_w23.s';ez='kernels_w27.s';eD='kernels_pt.s';eF='w29_pkt7d_ok';eG='hashlib';eH='/\\*.*?\\*/';eN='grand_miss';eO='u3_nols64';eP='u18';_w=lambda p,s:[p+x for x in s.split()];_V59=_w('W59_','LLL12_LN_OPT LA_OPT COF_CRT9_D5 SPLIT_CUT');_V57=_w('W57_','LLL12_OPT');_W55=_w('W55_','COF_R64_MID158 FB_ROOTS_OPT LAT_DEEP255 LAT_NEYMAN');_W53=_w('W53_','CRT_LS64 PACK_LS64 COF_NTT BOOT_G9');_W51=_w('W51_','LA_Z6 DL3_PRO PT16_FD CAP_SLACK SLAB_KNAP CLAT_OPT');_W49=_w('W49_','C1_E291 SLAB_505 PT16_BIN25 CLAT_B14');_W44=_w('W44_','LA_Z6 PT16 LLL12_PASS4 SRT_LEAF CLAT_EB32 MR_CRT UNFOLD COF_NTT');_W41=_w('W41_','LA_Z6 PT16 LLL12_PASS3 SRT_LEAF SLAB_29B CLAT_EB25 MR_STRIP');_W59=_w('W59_','LLL12_PASS2 COF_NTT SLAB_9SH_485');_W58=_w('W58_','LLL12_OPT NTT_LEAF64 SLAB_M8_6D26B CLAT_B1315_S8');_W57=_w('W57_','SLAB_T8_THREADED SLAB_S8DL CLAT_OPT PT16_LA NTT_T7');_W56=_w('W56_','DEEPLLL_CLAT PT16_N7 SLAB_R64 SRT_LEAF LA_Z6');_W54=_w('W54_','W43_T8 ELL4D_2S HM27_SYNC NC147')
dy='w23_spot_ok';dz='gate_passes';dA='denominator';dB='W27_CLAT_LO';dC='W27_CLAT_HI';dD='c_tail_z6';dE='ram_log2';du='submission.json';dv='gate_prev_fails';dw='cz_minus_gamma';dx='W15_B15_APP_C3';d0=bool;dl=dw;Fs=ei;H7=eD;HE='ascii';_U='prered_lll_w18 svp_score_w18';_V='f_node_log2';_4='no_ls64_scalar';_9='no_lse_scalar';Ag='ok';AF=len;A4=sum;Ax=float;S=eQ;R=round;Ay=tuple;Ab=isinstance;A5=pow;H=range;B_='inductive_sr_inv_ok';BN='t4_geom';k=ed;C0='descbk';C1='N_sw_U';C2='sensitivity';BO=ev;BP='part';BQ='not_run';BR='all_off';Az=eP;Ac=False;Q=True;AJ='all_on';AH=None;BS='rows';CX=RuntimeError;C4=list;AW=R;x=S;y=Ax;t=min;P=int;b=A4;E=AF;C=H;BT='pool_quad';C3=BT;AS=.0;AB=1.;G=Ac;CY=C3;L=AS;J=AH;N=AB;Ao=G;AG=Q;A_=C2;C7='boot_dp_surv_margin';C5=_V;C6='boot_x_ea';C8='boot_root_retained_bytes_log2';BU='mem_1own_log2';C9='b2_build_1p_ram_log2';CA='b2_1p_ram_log2';CB='score_1node_ram_log2';CC='emit_1own_ram_log2';CD='list_1node_ram_log2';CE='fail_terms';CF=dE;B1='success';CG='succ_exact';DI='merge_backsub_errors';h='k5_exp';DJ=C1;CH='n_nonprim_in';CI='n_prim_in';BV='diagnostics';CJ='boot_mini';BW='ht_run';CK='zero_float_geom';m=BR;DK=C0;DL='lat_lll';CL='lat_b2';CM='phi_dag_one';CN='declared.json';Y='files';B3='checks';BX='boot_root_bytes_log2';BY='score_numerator';DM='post_merge_cols_lost';CO='filtsim_cur20';n='plan59';A0=C;AV='K_gate';BZ='boot_dp';AI=k;B4='two_logs';I=d0;r=Az;z='kernels';c=SystemExit;A1=BQ;s=AJ;p=y;AK=max;d=BP;Ad=abs;AM=AB;u='claim';AC=BS;B0=AH;o='stor_bound';AU='claim_exact';f=dP;Z=str;v='per_cell';i=print;A2='exp_run';W=Q;q='la';X=P;O='descent';M='geometry';B=dict;D=Ag;F=AW;import json as e,math as l,sys,time as g;from pathlib import Path;V=Path(__file__).resolve().parent;a=V/Y if(V/Y/CN).is_file()else V
if Z(a)not in sys.path:sys.path.insert(0,Z(a))
import fd_bounds as B6,os
def _load():
	global A,w,K,j,B5,T,Ae,AD,Af,B2,_z7,_z6;import model_bn254_v6 as A,verify_bn254_v6 as w,descent_bn254_v6 as K,desc_w2 as j,c6_adaptive as B5,v20_lat_b2 as T,v25_verify as Ae,boot_dp as AD,v32_verify as Af,pt_verify as B2;_z7=A.load_data;_z6=A.compute_ledger
def DQ(dd):
	ax='delta_b1_copy';l='8';de=',';m=dd;import random as BO,re,math as v;from fractions import Fraction as M;import stor_bound as AE;bQ=(1<<64)-1;df=1<<63;aU=AE.ko(m).read();dg=aU.splitlines();BQ=3735879680;w=AE._l
	def Y(a,lb,r0,b,mx=500000,c=J,pc0=0,pc_ge=J):return AE._r(a,r0,b,lb,c,1,BQ,pc0,mx,pc_ge)[:3]
	bP=BO.Random(dK);O=0;Q=1009;aV=373;aj=17;T=256;aW,aX=w(m,'list_p1');bR,bT=w(m,'list_b1_p2');d,e,aY,bU=(1<<63)-8*Q,dH,196608,1048576;I={};f,I,bV=Y(aW,aX,{7:d+8*aj,12:8*Q,13:e,14:e+8*T,20:8*aV,22:1},I);ay=[];az={};a7=aj;Q0=bP.randrange
	for D in C(T):a7=(a7+aV)%Q;ay.append(a7);az[a7]=az.get(a7,0)+1
	for D in C(T):O+=I.get(e+8*D)!=d+8*ay[D]
	for(a,bW)in az.items():O+=I.get(d+8*a)!=bW
	ak=[Q0(1,1<<52)for A in C(T)];ak[0]=(1<<49)-1;ak[1]=(1<<52)-1
	for(D,n)in x(ak):I[aY+8*D]=n
	aA=bU;BV={}
	for a in C(Q):bX=I.get(d+8*a,0);BV[a]=aA;I[d+8*a]=aA;aA+=8*bX
	f,I,bY=Y(bR,bT,{19:e,20:aY,21:e+8*T,22:8},I);al={}
	for(a,A0)in zip(ay,ak):al.setdefault(a,[]).append(A0)
	for(a,BW)in al.items():O+=[I.get(BV[a]+8*A)for A in C(E(BW))]!=BW
	bZ={};aZ=AG;a_=L;b_,c0=w(m,'bcast_ls64');am,b0=6291456,7340032
	for D in C(128):I[am+8*D]=Q0(1<<64)
	f,I,c1=Y(b_,c0,{19:am,20:b0,21:am+1024},I)
	for D in C(128):O+=I.get(b0+8*D)!=I.get(am+8*D)
	At,a8=w(m,('b1_row_sec',ax));aB=a8[ax];a9=a8['seg_b1_row_sec'];o,aa,AK=8388608,9437184,10485760;z=32;p={};Av=[]
	for D in C(z):
		q=D*1024;ab=Q0(1,4)*256;c2=q+ab;p[o+16*D]=q;p[o+16*D+8]=c2
		for aC in C(0,ab,8):ac=Q0(1<<64);p[aa+q+aC]=ac;Av.append(ac)
	b2,p,b3=Y(At,a8,{19:o,24:aa,21:z,22:aB,25:AK},p,pc0=a9,pc_ge=a9);c3=[p.get(AK+8*A)for A in C(E(Av))];b4=AG
	for c4 in('b1_apply',ax):AZ=re.search(f"//@seg {c4}\\n(.*?)//@end",aU,re.S);c5={P(A)for A in re.findall('\\b[xw](\\d+)\\b',AZ.group(1))};b4&=c5.isdisjoint({19,21,22,23,24})
	c6=['ret'if A=='ret x23'else A for A in At];b5=Ao
	try:Y(c6,a8,{19:o,24:aa,21:z,22:aB,25:AK},dict(p),mx=20000,pc0=a9)
	except CX:b5=AG
	A2={};Ax=[]
	for D in C(19):
		q=D*1024;ab=256;A2[o+16*D]=q;A2[o+16*D+8]=q+ab
		for aC in C(0,ab,8):ac=Q0(1<<64);A2[aa+q+aC]=ac;Ax.append(ac)
	c7,A2,bO=Y(At,a8,{19:o,24:aa,21:19,22:aB,25:AK},A2,pc0=a9,pc_ge=a9);b6=c3==Av and[A2.get(AK+8*A)for A in C(E(Ax))]==Ax and b2[21]==0 and c7[21]==0 and b2[23]==BQ and b3<=4*z+2*(z//16)+7 and b4 and b5;O+=not b6;b7=(b3-6)/z;b8,c8=w(m,'inv64_odd');aD=0;aE=0
	for aw in[1,3,5,7,(1<<64)-1]+[Q0(1<<64)|1 for A in C(32)]:
		b9,f,c9=Y(b8,c8,{0:aw},{});aD+=(aw*b9[1]&bQ!=1)+(c9!=21)
		if aw==3:aE=b9[1]
	O+=aD+(aE!=0xaaaaaaaaaaaaaaab);aF,ca=w(m,'emit9_step1');O+=E(aF)!=6;aG,aH,bb,cb=1048576,2097152,4194304,1<<48;r={}
	for a0 in C(5):r[aG+8*a0]=bb+a0*65536+64
	cc=[11,22,0,44,55]
	for D in C(5):r[aH+8*D]=cb+cc[D]
	aI={1:8,2:aG,5:aH,26:8,27:8};bc={A:[]for A in C(5)}
	for D in C(5):cd=r[aH+8*D];bc[D].append(cd);aI,r,ce=Y(aF,ca,{1:8,2:aI[2],5:aI[5],26:8,27:8},r);O+=ce!=6
	for a0 in C(5):Bl=bb+a0*65536+64;Cx=(r[aG+8*a0]-Bl)//8;O+=[r[Bl+8*A]for A in C(Cx)]!=bc[a0]
	bd=_z7();an=bd[BN];Ab=an['EMB_ZK'];Ac=[]
	for Cy in an['UMATS']:n=[Cy[A][0]for A in C(6)];Ac.append([b(n[B]*Ab[A][B][0]for B in C(6))**2+b(n[B]*Ab[A][B][1]for B in C(6))**2 for A in C(3)])
	g=[[M(A).limit_denominator(10**9)-1 for A in A]for A in Ac];K=[[y(A)for A in A]for A in g]
	def A4(h,i):
		B=h
		if not B:return[]
		c=E(B);F=[i[0]*A[0]+i[1]*A[1]+i[2]*A[2]for A in B]
		if not any(A>0 for A in F):return[]
		if dP(A>=0 for A in F):return B
		d=[]
		for b in C(c):
			A,e,a,f=B[b],B[(b+1)%c],F[b],F[(b+1)%c]
			if a>=0:d.append(A)
			if(a<0)!=(f<0)and a and f:g=a/(a-f);d.append((A[0]+g*(e[0]-A[0]),A[1]+g*(e[1]-A[1]),A[2]+g*(e[2]-A[2])))
		return d
	def B4(a):A=a;return abs(b(A[B][0]*A[B-1][1]-A[B-1][0]*A[B][1]for B in C(E(A))))if E(A)>2 else M(0)
	B5=[(M(1),M(0),M(0)),(M(0),M(1),M(0)),(M(0),M(0),M(1))]
	def Ad(a,b):B=[Ac[a][(A-b)%3]for A in(0,1,2)];return t(C(6),key=lambda vi:max(abs(Ac[vi][A]-B[A])for A in(0,1,2)))
	def Bn(l):
		F=l;d=[(J,F[0])]+[(F[A],F[A+1])for A in C(E(F)-1)]+[(F[-1],J)];e=[];f=M(0)
		for A in C(3):
			h,i=(A+1)%3,(A+2)%3;a=[0,0,0];a[A]=1;a[h]=-1;b=[0,0,0];b[A]=1;b[i]=-1;j=A4(A4(B5,a),b);S,T=Ad(3,A),Ad(5,A)
			for(G,H)in d:
				B=j
				if G is not J:B=A4(B,[g[S][A]-G for A in(0,1,2)])
				if H is not J:B=A4(B,[H-g[S][A]for A in(0,1,2)])
				if E(B)<3:continue
				for(I,K)in d:
					D=B
					if I is not J:D=A4(D,[g[T][A]-I for A in(0,1,2)])
					if K is not J:D=A4(D,[K-g[T][A]for A in(0,1,2)])
					c=B4(D)
					if c>0:f+=c;k=[y(max(g[A][0]*B[0]+g[A][1]*B[1]+g[A][2]*B[2]for B in D))+dI for A in C(6)];e.append((y(c),k,A,y(G)if G is not J else-1e9,y(H)if H is not J else 1e9,y(I)if I is not J else-1e9,y(K)if K is not J else 1e9))
		return e,f
	cf=[M(A,100)for A in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)];bS=[M(-15,100)];B6,be=Bn(cf);B7,bf=Bn(bS);aJ=E(B6);bg=E(B7);U,G=A.Jc,.455;h,i,D0=G,U-G,G**3;bh=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.;D1=N/(.15**3+3./U**3*(bh(U)-bh(.15)));cg=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B6];ch=[(A[0],A[1][0],A[1][1],A[1][2],A[1][3],A[1][4],A[1][5])for A in B7]
	def Bs(f):
		g=[b(1<<A for A in C(6)if B[1+A]>L)for B in f];d=[]
		for c in C(64):
			e=[]
			for(a,h)in zip(f,g):
				if c&~h:continue
				A=sorted([(A,-N/a[1+A])for A in C(6)if c>>A&1],key=lambda x:-x[1]);B=sorted([(A,-N/a[1+A])for A in C(6)if not c>>A&1 and a[1+A]<L],key=lambda x:x[1]);e.append((a[0],E(A),A[0][0]if A else 0,A[0][1]if A else L,A[1][0]if E(A)>1 else 0,A[1][1]if E(A)>1 else L,A[2:]if E(A)>2 else(),E(B),B[0][0]if B else 0,B[0][1]if B else L,B[1][0]if E(B)>1 else 0,B[1][1]if E(B)>1 else L,B[2:]if E(B)>2 else()))
			d.append(e)
		return d
	ci=Bs(cg);cj=Bs(ch);ck,cl,cm=K[0];cn,co,cp=K[1];cq,cr,ct=K[2];cu,cv,cw=K[3];cx,cy,cz=K[4];cA,cB,cC=K[5];bi=v.ceil;bj=v.floor
	def Bv(I,m,F,H,u,z,A,t,sc,l=P,K=G,j=U,J=D0,k=L,v=D1):
		d=K;g=I;L=p=k;q=0
		for(o,w,M,N,O,Q,x,U,B,C,E,D,y)in H[m]:
			c=k;b=F
			if w:
				a=g[M]*N
				if a>b:continue
				if a>c:c=a
				if w>1:
					a=g[O]*Q
					if a>b:continue
					if a>c:c=a
					if x:
						for(n,P)in x:
							a=g[n]*P
							if a>c:c=a
						if c>b:continue
			if U:
				a=g[B]*C
				if a<b:
					b=a
					if c>b:continue
				if U>1:
					a=g[E]*D
					if a<b:
						b=a
						if c>b:continue
					if y:
						for(n,P)in y:
							a=g[n]*P
							if a<b:b=a
						if c>b:continue
			if c<=d:
				if b>=d:e=d
				else:h=b*u;f=l(h);e=(f+1 if h>f else f)*z;e=d if e>d else e
				i=e*e*e;q+=1;L+=o*i
				if sc:r=k if c<=k else l(c*u)*z;p+=o*(i-r*r*r)
			if b>d:
				if b>=j:G=j
				else:h=(b-d)*A;f=l(h);G=d+(f+1 if h>f else f)*t;G=j if G>j else G
				i=G*G*G;q+=1;L+=o*(i-J)
				if sc:s=d if c<=d else d+l((c-d)*A)*t;p+=o*(i-s*s*s)
		return L*v,q,p*v
	ao,a1,ad=32,4,4;ap=[]
	for bk in C(a1):
		for bl in C(a1):aK,aL=bk/a1,(bk+1)/a1;aM,aN=bl/a1,(bl+1)/a1;ap.append(((aK,aM),(aL,aM),(aK,aN)));ap.append(((aL,aN),(aL,aM),(aK,aN)))
	cD=A.Jx/h;cE=h/A.Jx;cF=A.Jx/i;cG=i/A.Jx;cH=A.Jw/h;cI=h/A.Jw;cJ=A.Jw/i;cK=i/A.Jw;Ag=ao*E(ap);By=[L]*5;Bz=[L]*5;b1=BO.Random(dK);aq=b1.random;cL=N/ao
	for cM in C(ao):
		cN=cM/ao
		for(cO,bm,bo)in ap:
			aO,aP=cO;cQ,cR=bm[0]-aO,bm[1]-aP;cS,cT=bo[0]-aO,bo[1]-aP;n=[];bp=[];bq=[];br=[];bs=[]
			for f in C(ad):
				R=U*(cN+cL*aq())**(N/3.);ae=aq();af=aq()
				if ae+af>N:ae=N-ae;af=N-af
				V=aO+ae*cQ+af*cS;W=aP+ae*cR+af*cT
				if V+W>N:V=N-V;W=N-W
				a2=N-V-W;bt=R*(ck*V+cl*W+cm*a2);bu=R*(cn*V+co*W+cp*a2);bv=R*(cq*V+cr*W+ct*a2);bw=R*(cu*V+cv*W+cw*a2);bx=R*(cx*V+cy*W+cz*a2);by=R*(cA*V+cB*W+cC*a2);bz=bt,bu,bv,bw,bx,by;AZ=(bt<0)|(bu<0)<<1|(bv<0)<<2|(bw<0)<<3|(bx<0)<<4|(by<0)<<5;bA=U if N-R>U else N-R;cU,cV,cW=Bv(bz,AZ,bA,ci,cD,cE,cF,cG,AG);cX,cY,f=Bv(bz,AZ,bA,cj,cH,cI,cJ,cK,Ao);n.append(cU);bp.append(cV);bq.append(cW);br.append(cX);bs.append(cY)
			for(bB,CF)in x((n,bp,bq,br,bs)):CG=b(CF)/ad;By[bB]+=CG;Bz[bB]+=b((A-CG)**2 for A in CF)/(ad-1)/ad
	A7=[By[A]/Ag for A in C(5)];A8=[v.sqrt(Bz[A])/Ag for A in C(5)];X=[A7[A]+3.78*A8[A]for A in C(5)];bC,CI,f,f,f,cZ=A._a(an);ar=bd[CY];BF,CJ,BG,Dk=ar['wa'],ar['wb'],ar['ra0'],ar['rb0_ga'];ag=BF*P(AW(BG*BG))*cZ;c_=an['GA'];s=[[L]*6 for A in C(6)]
	for H in C(6):
		for S in C(H+1):bD=c_[H][S]-b(s[H][A]*s[S][A]for A in C(S));s[H][S]=v.sqrt(bD)if H==S else bD/s[S][S]
	AR=[[L]*6 for A in C(6)]
	for H in C(6):
		AR[H][H]=N/s[H][H]
		for S in C(H):AR[H][S]=-b(s[H][A]*AR[A][S]for A in C(S,H))/s[H][H]
	d2=[[A for A in B6 if A[2]==B]for B in C(3)];d3=[[A for A in B7 if A[2]==B]for B in C(3)];Do=[(Ad(3,A),Ad(5,A))for A in C(3)];A9=v.sumprod;Aj=lambda a,v:v[0]*A9(a[0],v)+v[1]*A9(a[1],v)+v[2]*A9(a[2],v)+v[3]*A9(a[3],v)+v[4]*A9(a[4],v)+v[5]*A9(a[5],v)
	def CL(v):A=[b(v[B]*Ab[A][B][0]for B in C(6))**2+b(v[B]*Ab[A][B][1]for B in C(6))**2 for A in C(3)];B=A[0]+A[1]+A[2];return A[0]/B,A[1]/B,A[2]/B
	def Dp(h,i):
		a=h;e=0 if a[0]>=a[1]and a[0]>=a[2]else 1 if a[1]>=a[2]else 2;c,d=Do[e];f=K[c][0]*a[0]+K[c][1]*a[1]+K[c][2]*a[2];g=K[d][0]*a[0]+K[d][1]*a[1]+K[d][2]*a[2]
		for b in i[e]:
			if b[3]-dF<=f<=b[4]+dF and b[5]-dF<=g<=b[6]+dF:return b[1]
	a3=a4=a5=at=0;Dq=b1.gauss
	while at<2000:
		BH=[Dq(0,1)for A in C(12)];CM=aq()**(N/12.)/v.sqrt(b(A*A for A in BH));Al=[P(AW(b(AR[B][A]*BH[B]*CM*BG for B in C(A,6))))for A in C(6)];A0=[P(AW(b(AR[B][A]*BH[6+B]*CM*Dk for B in C(A,6))))for A in C(6)]
		if not any(Al)or not any(A0):continue
		aQ=BF*Aj(bC,Al);aR=CJ*Aj(bC,A0)
		if aQ+aR>ag or 20*aQ>17*ag or 20*aR>17*ag:continue
		if any(BF*Aj(CI[A],Al)+CJ*Aj(CI[A],A0)<0 for A in C(6)):continue
		at+=1;R=aQ/ag;ah=aR/ag;BK=CL(Al);al=CL(A0);d4=[K[A][0]*BK[0]+K[A][1]*BK[1]+K[A][2]*BK[2]for A in C(6)]
		for(a6,d5,j)in((l,d2,A.Jx),('2',d3,A.Jw)):
			bE=Dp(al,d5)
			if bE is J:
				if a6==l:a3+=1;a5+=1
				else:a4+=1
				continue
			c=L;u=t(U,N-R);bF=AG
			for D in C(6):
				aS=R*d4[D];au=bE[D]
				if aS<L:
					if au<=L:bF=Ao;break
					bG=-aS/au
					if bG>c:c=bG
				elif au<L:
					bH=aS/-au
					if bH<u:u=bH
			if not bF or c>u:
				if a6==l:a3+=1;a5+=1
				else:a4+=1
				continue
			if ah<=G:
				bI=t(G,bi(t(G,u)*j/h)*(h/j));d6=L if c<=L else bj(c*j/h)*(h/j)
				if not(c<=G and ah<=bI+dF):
					if a6==l:a3+=1
					else:a4+=1
				if a6==l and not(c<=G and d6-dF<=ah<=bI+dF):a5+=1
			else:
				bJ=t(U,G+bi((t(U,u)-G)*j/i)*(i/j));d7=G if c<=G else G+bj((c-G)*j/i)*(i/j)
				if not(u>G and ah<=bJ+dF):
					if a6==l:a3+=1
					else:a4+=1
				if a6==l and not(u>G and d7-dF<=ah<=bJ+dF):a5+=1
	k=(bV-1)/T
	for bK in(1,Q//8,Q//4,Q//3,Q*2//5,Q//2-1,Q//2):
		av={};bO,av,d8=Y(aW,aX,{7:d+8*aj,12:8*Q,13:e,14:e+8*T,20:8*bK,22:1},av);k=max(k,(d8-1)/T);ai=aj;aT={}
		for d9 in C(T):ai=(ai+bK)%Q;O+=av.get(e+8*d9)!=d+8*ai;aT[ai]=aT.get(ai,0)+1
		for(da,db)in aT.items():O+=av.get(d+8*da)!=db
	bL=(bY-1)/T;bM=(c1-1)/128.;dc=X[0]<=A.KH and X[1]<=A.JY and X[2]<=A.L1 and X[3]<=A.Ls and X[4]<=A.JX;bN=A._PP.Hc(Bn);dh=AG
	for _t in A._PP.W32_B15_ANG_TIERS:
		dx=Bn(A._PP.cl[_t[2]][0])[0];dy=BO.Random(dK);dj=dy.random;dB=[L]*3;dC=[L]*3
		for cM in C(ao):
			cN=cM/ao
			for(cO,bm,bo)in ap:
				aO,aP=cO;cQ,cR=bm[0]-aO,bm[1]-aP;cS,cT=bo[0]-aO,bo[1]-aP;du=[];dv=[];dw=[]
				for _ in C(ad):
					R=U*(cN+cL*dj())**(N/3.);ae=dj();af=dj()
					if ae+af>N:ae=N-ae;af=N-af
					V=aO+ae*cQ+af*cS;W=aP+ae*cR+af*cT
					if V+W>N:V=N-V;W=N-W
					a2=N-V-W;bz=[R*(K[u][0]*V+K[u][1]*W+K[u][2]*a2)for u in C(6)];bA=U if N-R>U else N-R;dm=L;dn=dt=0
					for do in C(0,E(dx),8):
						dq=dr=0
						for dk in dx[do:do+8]:
							d1,cs,ds=L,bA,AG
							for u in C(6):
								d0=dk[1][u]
								if bz[u]<L:
									if d0<=L:ds=Ao;break
									bn=-bz[u]/d0
									if bn>d1:d1=bn
								elif d0<L:
									bn=bz[u]/(-d0)
									if bn<cs:cs=bn
							if not ds or d1>cs:continue
							if d1<=G:dq+=1;dm+=dk[0]*(t(G,bA)**3)*D1
							if cs>G:dr+=1;dm+=dk[0]*(bA**3-G**3)*D1
						for di in(dq,dr):
							if di==8:dn+=8
							elif di>0:dt+=di
					du.append(dm);dv.append(dn);dw.append(dt)
				for dp,dz in x((du,dv,dw)):dA=b(dz)/ad;dB[dp]+=dA;dC[dp]+=b((a-dA)**2 for a in dz)/(ad-1)/ad
		dl=[dB[u]/Ag+3.78*v.sqrt(dC[u])/Ag for u in C(3)];dh&=dl[0]<=_t[4]and dl[1]<=_t[5]and dl[2]<=_t[6]
	cP=O==0 and aZ and k<=3.28 and k+bL<=A.Gr and k+A.J6*a_<=A.Ma and bM*2.<=1.035 and b7<=A.J1 and aJ==AE.OO==A.Km and bg==A.Kl and be==B4(B5)and bf==B4(B5)and AE.NT==1+aJ*128 and dc and at==2000 and a3==0 and a4==0 and a5==0 and bN and dh;return B(ok=cP,w19_b1_7grids_ok=bN,errs=O,list_p1_ir=F(k,4),list_b1_total_ir=F(k+bL,4),list_b2_rates=bZ,list_b2_total_ir=F(k+A.J6*a_,4),list_b2_e2e_consumer_ok=aZ,bcast_ir_per_16b=F(bM*2.,5),b1_row_sec_ir=F(b7,4),b1_row_sec_e2e_ok=b6,inv64_odd_ops=E(b8),inv64_odd_x3_hex=hex(aE),inv64_odd_errs=aD,ebody_ops=E(aF),delta2_12x12_sectors=aJ,delta2_2x2_sectors=bg,delta2_areas_exact=[Z(be),Z(bf)],mc_samples=Ag*ad,mc_strata=Ag,mc_z=3.78,mc_s_b1a=B(mean=F(A7[0],5),se=F(A8[0],5),ub=F(X[0],5),cap=A.KH),mc_runs_b1a=B(mean=F(A7[1],3),se=F(A8[1],3),ub=F(X[1],3),cap=A.JY),mc_s_sc=B(mean=F(A7[2],5),se=F(A8[2],5),ub=F(X[2],5),cap=A.L1),mc_s_b1b=B(mean=F(A7[3],5),se=F(A8[3],5),ub=F(X[3],5),cap=A.Ls),mc_runs_b1b=B(mean=F(A7[4],3),se=F(A8[4],3),ub=F(X[4],3),cap=A.JX),jointvor_lattice_pairs=at,fn_b1a=a3,fn_b1b=a4,fn_sc=a5)
Ba=83.53665457078563;Bb=2e-05;Bc=2e-05;Bd=.8
def _s_sha_ok(d):
	import base64,hashlib,re;b=base64.b64decode('D/2R+bj8i0Hxh8e4HWKDLRmq0hoWewd6LHRZRcMFBVu7M/CPT1o38q0S+TjC7xNRD+PXbQ0aSuZ5QVXKT6MGhuJxhNjvZzs8JI/ju0ChWi3haxe9RXHqO3CilKUkU6UlTaWRz+2TFfBigoACq/aFQ5Yy9/yGS/xVvQ7EE5gjv9luZE9cTQQI8bAzd685GlCXni5Gfz+wS98q/oCIsbSymH5jZJEnyhyrAieqnRb48Eu2+Dh3+8SuPucKQpIiKL1ROKNyS2DyA9BpW5MXAPVVAtC+qpWsH0dAS7bUAbCl4J86jiVLBYH9zozLqFsdq/ZCdHYXl9qis0yc404eqPADSjE8XmeecjAPkeDMDUZgL3oahBJMkuFD48o7Lj6fmS2g')
	for i,n in S([ev, eD, ed, e9, ea, ei, en, ey, ez]):
		t=re.sub(eH,'',(d/n).read_text(encoding=HE),flags=re.S)
		if hashlib.sha256('\n'.join(z.split('//',1)[0].strip()for z in t.splitlines()if z.split('//',1)[0].strip()).encode(HE)).digest()!=b[32*i:32*i+32]:return G
	return Q
def _z0(d,b,a,n,c):return Ae.w47_lll_em(d,b,a,n,c,T)
def DR(aa,ag):
	Z=en;c='\n';d='ascii';D=aa;import re,random,stor_bound as n,desc_w2 as AW;a2=(D/BO).read_text(encoding=d);u=(D/e9).read_text(encoding=d);t=(D/Fs).read_text(encoding=d);E=(D/ea).read_text(encoding=d);X=(D/Z).read_text(encoding=d);f=(D/k).read_text(encoding=d);L=(D/H7).read_text(encoding=d);r=(D/ey).read_text(encoding=d)+c+(D/ez).read_text(encoding=d);_f=c.join(re.sub(eH,'',A).split('//',1)[0]for A in(a2+c+u+c+t+c+E+c+X+c+f+c+L+c+r).splitlines());_h=re.search('\\b[xw]18\\b',_f)is AH;a1=re.search('\\b[vqdsbh]\\d+\\b',_f)is AH;a=lambda x,g,k,q='':dP(g+A+q in x for A in k.split());m='_ls64_asm';_w=a(a2,'','e8_drain_sweep32_w4 d1_enum_w4')and a(f,'','s2_wf_upper_step w18_b1_row_sec_2sided_reg')and a(a2,'w5170_','la_unit4 la_tgcsr_ext32 la_row_tail_z6 sm_mont8 fb_roots_p68 desc_direct_hit8 desc_norm_td',m)and a(L,dJ,'fwd rev','_ls64')and a(L,'','w21_pt_build_rem3_fill w30_pt16_cell_1pass w30_pt16_walk_pack w49_pt16_fused',m)and a(t,'w20_','get_pp3_t3_ptr get_pp3_t4_ptr get_pp3_pat_ptr get_pp3_sp_ptr polx_init_p2_ring s2_upper_level_loop_pb_batch')and a(t,'_w20_','srt_leaf_198 srt_leaf_383 srt_leaf_472 gcd4_lehmer gcd6_lehmer gcd8_lehmer strip2',dN)and a(u,'boot_',_U)and a(u,'ecm_','sqr_tri4 redc_step4 redc_step6 mod_add_w18 mod_sub_w18',dN)and a(u,'ecm_','mont_mul mont_sqr edwards_dbl edwards_madd batch_inv_prefix batch_inv_finish s2_diff_prod','_w15')and a(u,'ecm_s2_','mod_primes explicit_crt_modN diff_prod_ckpt','_w16')and a(X,'','w15_s4_q2_ellipse_scan w20_s4_l2loop_pp3_batch_2z16 w20_s4_wheel_init_p2 w20_s4_get_pp3_ptr')and a(X,'w18_s4_','upper_loop_v7_batch owner_drain b1_apply_ls64 b1_apply_mb8_ls64 b1_build_mb8_row_ls64')and a(E+f,'_w10_','4ary_oprun_dit2',m)and a(E,'w52_ntt_','r8_di r8_hi r64_lo r64_lo_out r64_di r64_di_out r64_hi r64_hi_out leaf8_di leaf8_hi',m)and a(E,'w58_ntt_leaf64_','lo di hi',m)and a(E,'','w52_pw_mul_shoup_fan4 _w11_4step_tr8x8_fast _w15_r3_dit_x8 w48_hnf_lll12 w48_dq_p6_copy',m)and a(E,'w14_','wrap_fold_eac wrap_sub_eac cond_sub_mod',dN)and a(r,'w52_b15_unfold_','z12_1span z12_2span z3_all1 z3_r0_2s z3_r2_2s','_dir_asm')and a(r,'_w32_','crt9_priv47_u256 crt10_priv47_u256 pack_priv45_u128_g5 pack_priv45_u192_g8 pack_priv40_u256_g10',m)and a(r,'','w27_scanzero_12x8 w25_b15_snap_2par _w26_b15_apply_c3_fused w32_b15_unfold_full8 w32_crt14_p51_priv52_u384 w25_pack14_p51_priv47_u384 w27_norm_f w27_norm_g_split',m)and a(r,'','w27_scanzero_64l_nols64_asm w32_b15_unfold_8tab_dir_asm w30_polx_7d_get_stub_ptr v4300_k3_s4_ .Lqj')and a(t,'','b15_c3_build_b0row_ls64 w15_e8_owner_drain w22_dl3_fast_w9 _w42_slab_npk1_off_ls64_asm _w42_o4_inline_push_asm');ah=AW.IS(str(D/Z))[Ag];_T=dP(1<<a<<b==1<<38 and f'W22_DL3_FAST w22_dl3_fast_{c},'in t for(a,b,c)in((11,27,'666_11'),(11,27,'655_11'),(11,27,'555_11'),(11,27,'554_11'),(11,27,'544_11'),(11,27,'444_11'),(10,28,'444_10'),(10,28,'443_10'),(10,28,'433_10'),(10,28,'333_10'),(9,29,'333_9'),(8,30,'332_8'),(8,30,'322_8'),(5,33,'8k')))and(1<<30)*1032<=n.A8 and ah;_W=AF(A.IG)==8 and dP(A.LE(B)and(B-1)%(3*(1<<51))==0 and(1<<63)/B>=4.05 for B in A.IG)and A.MT[8]>1<<484;x=AF(A.IV)==8 and dP(A.LE(B)and(B-1)%(3*(1<<51))==0 and(1<<63)/B>=8.64 for B in A.IV)and A.K5[8]>1<<474;_X=A.IB==37. and A.KX==39. and A.K0==41. and A.M_<=2.72 and A.My<=2.;s=A.Mw;_1=s[0]*s[1]*s[2];_x=AF(s)==3 and dP(A.LE(B)and(B-1)%(1<<54)==0 and(1<<63)/B>=4.03 for B in s)and _1>(1<<54)*((1<<64)-1)**2;_Y=int(ag['univ_lat_b2_p61_ir_int']);P=l.log(4./dI);_Z=1373720.91+l.sqrt(2.*76439.67**2*P/16384)+7.*_Y*P/49149.;_0=7.*Ax(A.MG)*P/1572861.;y,i,i,i,i,_2=A._a(_z7()[BN]);aP=int(R(1764*T.RA_PHYS**2*_2));_y=(13,50),(3,8),(1,2),(11,20),(3,5),(13,20),(7,10),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25),(15,16);_z=1<<40|1;U=int(2.**65.5);U-=1 if U%2==0 else 0;_3=(U-_z)//2+1;_e=Q;av=0.;_R=[]
	for(_4,_5,_6)in((0,0x2bfdd3aa749a3067b,1482910.4),(1,0x13839c6fa17b9c27b,1514069.5),(2,0xbdec6ad3e619d6c3,1273175.62),(3,0x237536ffe18445173,1374047.07)):
		F=random.Random(2091122200+_4)
		while Q:
			b=_z+2*A.Ia(F.getrandbits,_3)
			if b&7 not in(1,3)or not A.LE(b):continue
			J=A._Q([0,1,0,0,0,0],b,b);J[1]=(J[1]-1)%b;_A=A._f if not any(J)else A.K6(J,A._f,b)
			if AF(_A)<=1:continue
			_7=A._0(_A,b);I=[]
			for M in _7:
				_B=-((A._g+1)%b*T._N(A._l,M,b)+2)%b
				if _B and(o:=T.Ic(A5(_B,-1,b),b))>0:I.append((M,o))
			if not I or AF(I)//3==1 and F.randrange(2):continue
			M,o=F.choice(I);o=o if F.randrange(2)==0 else b-o;break
		aQ=A5(3,-1,b);g=[1]
		for i in H(5):g.append(g[-1]*M%b)
		a3=[A4(A._w[D][B]*g[B]for B in H(6))*aQ%b for D in H(6)];V=a3+[-o*A%b for A in a3];a4=A5(V[0],-1,b);_R.append((b,V,[b]+[-V[A]*a4%b-(b if-V[A]*a4%b>b//2 else 0)for A in H(1,12)]));aj=[[b if A==0 else 0 for A in H(12)]]+[[-V[A]*a4%b-(b if-V[A]*a4%b>b//2 else 0)if B==0 else 1 if B==A else 0 for B in H(12)]for A in H(1,12)];i,N=K._d([a[:]for a in aj],y,1764,1000,Q,13,50,_y[1:],Ac);au,a5,i=K._d([a[:]for a in aj],y,1764,1000,Ac,13,50,_y[1:],Q);_e&=b==_5 and abs(2.**N['measured_limb_ir_log2']-_6)<1. and N['monotone_d_ok']and N[B_]and N['exact_div_errors']==0 and A4(1 for A in H(12)if a5[A+1]>=aP*a5[A])==0
	_d=[];ar=random.Random(20269977)
	for by in(0x37c3a05d09b,0x6a17d3f9031f8c049,0x501df670e34888029,0x4d2bf8704dd81c041,0x32d7bfb3bb2e4c011,0xbadc5ff4fd4db8003,0x6ac5c2f500cd20013,0x7aee509df5a27401b,0x4424f5bb08f6dc011):
		_S=next(a for a in T.Y(by)if(-((A._g+1)*T._N(A._l,a,by)+2)%by)and T.Ic(A5(-((A._g+1)*T._N(A._l,a,by)+2)%by,-1,by),by)>0);bE=T.Ic(A5(-((A._g+1)*T._N(A._l,_S,by)+2)%by,-1,by),by);bC=A5(3,-1,by);bA=[1]
		for _g in H(5):bA.append(bA[-1]*_S%by)
		bz=[A4(A._w[c_][a]*bA[a]for a in H(6))*bC%by for c_ in H(6)];bz=bz+[(-bE*a)%by for a in bz];bB=A5(bz[0],-1,by);bD=by>>1;_d.append((by,bz,[by]+[((-bz[a]*bB)%by)-(by if((-bz[a]*bB)%by)>bD else 0)for a in H(1,12)]))
	am,al,ak=_z0(E,y,aP,n,_R);ap,_g,_g=_z0(E,y,aP,n,_d[:1]);bo,ao,an=_z0(E,y,aP,n,_d[1:]);_c=d0(am and ap and bo and al*eR<=A.KZ and ak*eR<=.4578*A.KZ and ao*eR<=A.KZ and an*eR<=.4578*A.KZ);_C=_Z<=A.Ku and _0<=A.KC and _e and _c;Y=0;h=5;z=h+4
	for AG in(202,383,472):
		C=lambda j_,bl=AG:(bl*(1<<j_)+63)//64;a6=[(1<<AG)-1-A%3 for A in H(1<<h)];w=[a6]
		for q in H(1,h+1):j=w[-1];w.append([j[2*A]*j[2*A+1]for A in H(AF(j)//2)])
		a7=w[h][0]-1;W=[(a7<<64*(C(h)+z))//w[h][0]]
		for q in H(h,0,-1):
			a8=C(q)+z;_H=C(q-1)+z;a9=C(q-1);O=2*a9+z+1;_8=a8-_H;_I=[]
			for(_J,aR)in S(W):
				for aS in(w[q-1][2*_J+1],w[q-1][2*_J]):
					_9=[aR>>64*A&(1<<64)-1 for A in H(a8)];ac=[aS>>64*A&(1<<64)-1 for A in H(a9)];_K=[0]*O
					for(p,ad)in S(_9):
						for(ae,af)in S(ac):_K[(p+ae)%O]+=ad*af
					_L=0;_M=[0]*O
					for p in H(O):_N=_K[p]+_L;_M[p]=_N&(1<<64)-1;_L=_N>>64
					_O=0
					for p in H(_H):_O|=_M[_8+p]<<64*p
					_I.append(_O)
			W=_I
		ab=C(0)+z;Y+=A4(1 for(A,B)in zip(a6,W)if B*A+(1<<64*ab-1)>>64*ab!=a7%A)
	_a=AW.I5((185,707/8,13,0))[0];_E=d0(_a<=192 and 6*_a*45*K.HY((_a+63)//64)<55e5 and 939e3<2e6 and 48*(1<<48)*248+(1<<57)<(1<<64));G=n.main(w27_slab8d=G,w29_ell4d=G);ai=d0(n.q==n.A4==65536 and 8184*8+64<=n.A4 and 2.**16.1>=67657.6);at=1<<51;_s=d0(A.MN and A._ap and A._PP.HQ>=.197 and a(r,'w27_scanzero_','12x8_ls64_asm 64l_nols64_asm'));_D=d0(A.MZ and A._a7 and A._ah and A._PP.HB>=3.27 and A._PP.HH>=3.21 and A._PP.W20_B15_SNAP>=4.92 and A._PP.W21_B15_BLD>=1.5173 and a(L,dJ,'fwd_ls64 rev_ls64')and a(r,'','w25_b15_snap_2par_ls64_asm w32_b15_unfold_full8_ls64_asm w32_b15_unfold_8tab_dir_asm w48_b15_unfold_hi_ls64_asm'));_q=d0(A._aR and a(u,'boot_',_U));_v=d0(K.Hq and AF(K.I0)==6 and dP(K.ID[j]<=K.I0[j]<=K.I1[j]for j in H(18,24))and a(u,'ecm_mod_','add_w18_asm sub_w18_asm'));_u=d0(A.N5 and A.Ip==27.75 and AF(A.IK)==4 and a(f,'w18_b1_row_sec_2sided','_reg'));_t=d0(A.W19_COF_G14_ON and AF(A.Hu)==14 and dP(A.LE(a)and a<(1<<60)and(a-1)%(3*(1<<50))==0 for a in A.Hu)and A._PP.W22_G14_CRT>=707. and A.IT>=25.1 and G[_V]<64. and a(r,'','w32_crt14_p51_priv52_u384_ls64_asm w25_pack14_p51_priv47_u384_ls64_asm'));_n=d0(A.MI and A.Kc>=(1.8e6 if A.W5170_SM_FAST_ON else 8e6) and a(a2,'','w5170_sm_mont8_ls64_asm'));_l=d0(A.Mx and n.Kz(A,2.**52.5,A.OP['lf'],A.OP['lg'],w13_minor=Q,w19_split=Q)[dE]<64.);_k=d0(A.IJ and A.IH>=(143.1 if A._PP.W59_LA_OPT_ON else 145.7 if A.W5170_LA_LS64_ON else 292.) and A.OP[dD]==A.IH and a(a2,'','w5170_la_row_tail_z6_ls64_asm'));_o=d0(A.NN and l.log2(l.ceil(A.K4(0.,A.OP['lf'],A.Jd)/64.)*8)<62. and l.log2(l.ceil(A.K4(0.,A.OP['lg'],A.JV)/64.)*8)<64.);_p=d0(A.NG and A.MB>=(12.40 if A._PP.W55_FB_ROOTS_OPT_ON else 12.60 if A.W5170_FB_FAST_ON else 14.25) and a(a2,'','w5170_fb_roots_p68_ls64_asm'));e=_H3('v20_lat_b2').FS(aa/Fs);_j=A._PP.Fv(A);_P=A._PP.Fx(aa/H7);_i=A._PP.Fi(aa/Fs);_G=A._PP.F_(A);_F=A._PP.FJ(aa/Fs);_m=d0(A.W27_S4_CY_GBATCH_ON and A.W27_SLAB8D_ON and _G[Ag]and _F[Ag]and dn(A,n)and A._as and A._a8 and A._a2 and A._ab and A._ad and A.W22_DEAD_A_JV_ON and A._ao and A._an and A.W22_CRT14_PRIV_ON and A._a5 and e['ok']and e['t8_ok']and e['pt_rem3_ok']and e['b15u_ok']and e['s4_20_ok']and e['crt14_ok']and e['we1_ok']and _j[Ag]and _P[Ag]and _i[Ag]and dk(A,n)and A._PP.HP>=1932. and A._PP.HO>=2969. and A._PP.H1>=1255. and A._PP.H0>=3955. and A._PP.H2>=5705. and G[Ag]and G['emitter_log2']<64. and G[_V]<64. and e['max_cells_unmir']*1032<=n.A8);_r=d0(AF((bq:=(bs:=n._e((aa/ed).read_text(encoding=HE)))[(bu:=next(i for i,a in S(bs)if a=='seg_desc_sieve_hit8:'))+1:next(i for i in H(bu+1,AF(bs))if bs[i].endswith(':')or bs[i].startswith('//@end'))]))==26 and bq[0]=='ld64b x8,[x5]'and bq[1]=='add x5,x5,#64'and dP(bq[2+3*j:5+3*j]==[f'add x3,x2,x{8+j},lsr #17','ldadd x1,x0,[x3]',f'str x{8+j},[x0]']for j in H(8))and _kdh_em(bq,n)and AW._aj>=(1.25*eR if AW.W5170_HIT8_ON else AF(bq)/8.*eR+1.26+.02)and AW._aq and AW._ai and AW._aj>=(1.32 if AW.W5170_HIT8_ON else 4.6925) and _z7()['rb_ub']['sha_ok']and (v:=n.Gd())['ok']and v['slab_B']==dH and v['hit_B']==8 and v['flush_mu']==2048 and v['r_max']>=48 and v['node_log2']<64. and v['log2_p_ovf']<=-50. and AW.KO(str(aa/Z))[Ag]and AF(AW.W20_CA)==936 and AF(AW.W20_CB)==468 and max(a[9]for a in AW.W20_CA)<=80 and max(a[9]for a in AW.W20_CB)<=80 and _H3(eG).sha256(repr((AW.W20_CA,AW.W20_CB)).encode()).hexdigest()==_H2);_Q=_s_sha_ok(aa);_b=A._PP.Fl(aa,A);aq=AD.verify_w5170_kernels(aa,full=Q);return B(ok=d0(_Q and aq[Ag] and _h and a1 and _w and _x and _C and Y==0 and _T and _W and x and _X and _E and _c and ai and _s and _D and _q and _v and _u and _t and _n and _l and _k and _o and _p and _m and _r and _b[Ag]and _b[eF]),stripped_asm_sha256_ok=_Q,w23_kernels=_b,w27_s4_cy_gbatch=_G,w27_slab8d_emu=_F,w20_b2_pp3i_ok=_m,w22_dead_a_jv=_j,w22_crt14_emu=_P,w22_dl3_emu=_i,w20_s4_opt_ok=_r,w20_dmr_asm=e,w19_b1_multitier_ok=_u,w19_cof_g14_ok=_t,w19_sm_fast_ok=_n,w19_split_fast_ok=_l,w19_la_tail_ok=_k,w19_gtree_fb_ok=_o,w19_fb_artin_ok=_p,w18_boot_lll_ok=_q,w18_s4_ecm_ok=_v,w18_b15_fold_ok=_D,w17_sz_4d_ok=_s,s2_lll_ok=_c,boot_ok=_E,no_x18=_h,no_simd=a1,syms_ok=_w,ntt54_ok=_x,heb3_ok=_C,w8_bitexact_aa_errs=Y)
def dk(A,n):P=A._PP;b=(P.Ig,)+P.IM+(68.25,);a=lambda c0_,k_:tuple(round((1<<(c[0]+c[1]+c[2]-1))*(c0_*(2.**(.215*(66.5-.5*(b[i]+b[i+1]))))+k_*(1<<(c[3]+1))),-2)for i,c in eQ(P.FD));return d0(len(P.W22_PT16_IR)==16 and P.W44_PT16_C0>=1.2644e3 and P.W44_PT16_K>=1.05 and P.W44_PT16_IR_C0>=24.50 and dP(x>=y for x,y in zip(P.W22_PT16_IR,a(P.W44_PT16_C0,P.W44_PT16_K)))and len(P.FQ)==16 and dP(x>=y for x,y in zip(P.FQ,a(1.47e3,1.69)))and P.GJ>=4e14 and P.GQ>=144.*P.Fz and n.HI==P.H8==3324170471168)
def dn(A,n):from fractions import Fraction as _Fr;P=A._PP;M_=Ae.W53_MANIFEST;a=Path(P.__file__).read_text(encoding=HE);return d0(dP(getattr(P,z)for z in['W29_ELL4D_ON_P','W28_B2_ON','W26_CRT_ON','W29_PKT7D_ON',eh,'W55_PT16_N6B_ON',dM,'W46C_PHYS_RA_ON']+[x+'_ON'for x in _W54+_W56+_W57+_W58+_W59+_W41+_W44+_W49+_W51+_W53+_W55+_V57+_V59])and j.W53_BOOT_G9_ON and M_['boot_n_gates']==9 and M_['boot_tau1']==1287.5 and dP((P.d4[7]>=144.64,P.d4[9]>=228.76,A.HZ>=5.355,A.Hy>=13.289,P.dn>=447.9,P.d3[192]>=5.283,P.d3[256]>=9.45,P.dl>=14.5125,P.W52_GB[0]>=4.766,P.W52_G5[0]>=3.839,P.W52_GA[0]>=3.8227,P.W55_U64_MID158[0]>=2.4506))and dP(getattr(A,z)for z in'W27_S4_CY_GBATCH_ON W27_SLAB8D_ON W29_ELL4D_ON'.split())and dP(getattr(j,z)for z in'W58_LLL12_OPT_ON W59_LLL12_PASS2_ON W41_LLL12_PASS3_ON W44_LLL12_PASS4_ON W57_LLL12_OPT_ON W59_LLL12_LN_OPT_ON W5170_RB_UB_ON'.split())and len(j.W59_DF_CAPS)==len(j.W41_DF_CAPS)==len(j.W44_DF_CAPS)==len(j.W57_DF_CAPS)==len(j.W59_LN_DF_CAPS)==3 and dP(a>=b for a,b in zip(j.W57_DF_CAPS,(97500,104000,118000)))and dP(a>=b for a,b in zip(j.W59_LN_DF_CAPS,(92800,98400,103200))) and not P.W32_COF612_ON and B6.W52_CDQ_TELE_ON and Af.W52_JB4096_ON and T.RA_PHYS<=M_['ra_phys']and M_['ra_phys']<float(n.HL)-40.0 and T.RA_PHYS<float(n.HL)-40.0 and T.I4==M_['i4']and A.IB<=P.N0<=P.HC and A.OP['p_mid']==A.OP['p_lat']==39.0 and P.HC==39.5 and P.H6==44.5 and P._Z9_LO==M_['z9_lo']and P._Z9_HI==M_['z9_hi']and P.HG<=61.692 and P.K3L>=20.2827 and P.K3N>=23.6217 and len(P._Z9_Q)==M_['z9_ns']and P._Z9_L>=M_['z9_l']and P._Z9_N>=M_['z9_n']and P._Z9_V>=M_['z9_v']and P._Z9_HL>=M_['z9_hl']and P._Z9_HN>=M_['z9_hn']and P._Z9_HV>=M_['z9_hv']and P.W27_CLAT_LO>=M_['w27_lo']and P.W27_CLAT_HI>=M_['w27_hi']and P.Fy>=M_['fy']and P.H9>=M_['h9']and P.Gb>=M_['gb']and P.HD>=M_['hd']and P.W25_CLAT_415>=M_['c415']and P.W25_CLAT_410>=M_['c410']and P.W25_CLAT_39>=M_['c39']and P.HT>=20.2828 and P.Gl>=23.6218 and P.HT_W9>=21.0368 and P.Gl_W9>=24.1868 and P.M5>=17.63 and P.KV>=19.73 and P.dj>=11700. and P.dk>=29200. and P.W24_SZ_LT>=.1826 and P.W21_NC27>=M_['nc27']and P.W21_B15_BLD>=1.5173 and P.HA>=2.36 and P.dp>=1.7045 and P.dm>=1.6830 and P.W32_U_F8>=.7162 and P.W32_U_8T>=1.1765 and len(P.W32_B15_ANG_TIERS)==3 and P.W32_B15_ANG_TIERS[0][0]==27.75 and P.W32_B15_ANG_TIERS[-1][1]<=A.IB and dP(b[4]>=a[0]and b[5]>=a[1]and b[6]>=a[2]for b,a in zip(P.W32_B15_ANG_TIERS,((.7783,147.8,40.1),(.8157,35.5,8.3),(.8725,4.4,7.7)))) and A.KZ>=115000. and sum(P.HM)==27 and P.Gc>=1*(1<<sum(P.HM))*320.+64*5e5 and P.FL>=1*(1<<sum(P.HM))*400.+64*5e5 and P.Fu>=225. and '*80.'in a and '*42.'in a and '(4. if W49_CLAT_B14_ON else 2.)'in a and '(4. if W51_CLAT_OPT_ON else 2.)'in a and '*1.'in a and _z7()['w27_slab8d']['sha16']==M_['w27_sha16'] and eh in a and n.W29_RA_SLAB==_Fr(607,2)and n.W27_RA_SLAB==_Fr(310,1)and n.FO>=sum((1<<sum(q[1]))*2056 for q in P._Z9_Q[:M_['z9_ns']])and n.FO<=n.A8 and _H3(eG).sha256(repr(j.W5170_RB_UB).encode()).hexdigest()==M_['rb_sha64'])
def _kdh_em(k,n):
	g,_=n._c(k);b=0x20000;a='little';c=int.from_bytes;d=0xdead0000
	def _r(m):e=n.Em(g,m,ps=4,r0=d);e.x[1]=8;e.x[2]=0x1000;e.x[5]=0x800;e.x[30]=d;e.run(pc=0);return e
	for o in(0,64,0x1fff8):
		m=bytearray(0x140000);f=[(j<<20)|o for j in H(8)]
		for j in H(8):m[0x1000+8*j:0x1008+8*j]=(b+j*dH).to_bytes(8,a);m[0x800+8*j:0x808+8*j]=f[j].to_bytes(8,a)
		if _r(m).x[5]!=0x840 or any(c(m[b+j*dH:b+j*dH+8],a)!=f[j]or c(m[0x1000+8*j:0x1008+8*j],a)!=b+j*dH+8 for j in H(8)):return G
	m=bytearray(0x4000)
	for j in H(8):m[0x800+8*j:0x808+8*j]=((j<<20)|(1<<17)).to_bytes(8,a)
	return _r(m).x[3]==0x1039
def do(b,a,c=None):return Ae.w56_docs_sync(b,a,c,A)
def dm(c):return[a()for a in c]
def main():
	Q0=g.time;Q1=e.dumps;_a=l.log2;bb='exact_w2d';CQ='boot_evidence';CR='lattice_ci95';CS='first_moment_ci95';cm='v40_descent_ok';bc='desc_b2';bo='fb_corr_2x';bd='de_bruijn_tighter_cap';be='flat_shared_arena_ref';bf='conservative_srt_030_cap';bg='conservative_lat_b2_plus10';ae='ablation';a9='ledger';_7='shipped_all_on';ad='hx';_V='full';_W='plain_dickman_rho';a2='e8';a3='ht';_U='j0';_H='pop';_I='t5';_J='pt';AP=dD;x='core';_f='filtsim';_b='which';bi='e_runs_per_log';Bh='special_q_live';Bi='boot_p6';ag='live_bareiss_12d_lll';_Y='seed';ba='log2U';_m='n';bj='boot_dp_pair_loss';Cc='prod_256orb_strata_ht';Bl='v20_lat_b2_and_srt';cn='prod_256orb_draws_per_stratum';a_='frac_reg';bk=dz;_S='log2_V';bE='gate_K';_Z='succ_decl';ah='boot_2gate_mono';bl='boot_dp_surv_exact_nl_se';bm='boot_dp_surv_exact_nl';co=H7;_5=_7;bF='p_min';bG='lf';bH='exc';h=Q0();ax=sys.stdin.read().strip()if not sys.stdin.isatty()else'';bx=e.loads(ax)if ax else{};d2=bx.get;I=d2(d,'default');_load()if I!='_z9'and I!='default'else AH;U=e.loads((a/CN).read_text());P=U['track'];af=Z(a/AI);Hd=a/Fs
	def _CL():return _z6(track=P,use_db=W,c_tail_z6=A.OP[AP])
	def _X(a,b=W,**d):
		i(Q1(B(track=P,part=I,checks_ok=a,all_ok=a,elapsed_s=F(Q0()-h,3),**d)))
		if b and not a:raise c(1)
	if I==_f:
		_0=X(d2(ba,17));ai=X(d2(_Y,945));k=d2(_b,'z')
		if k=='z':ap=w._S(log2U=t(AK(_0,10),19),seed=ai,W_target=19,check_kernel=_0<=17,texc_abs=d2('texc'));_X(ap[D],G,which=k,checks=B(live_filtsim_z6_ok=ap[D]),live_filtsim_z6=ap);return
		if k=='l':_g=w.JP(seed=945);r=B(live_filtsim_z6_and_wmid_ok=_g[D]and _g['dim_monotonic_17_to_18']and _g['w_mid_monotone_to_zero_ok']and _g['w_mid_prod_per_side_zero'],filtsim_u18_handoff_ok=_g[eP][C1]>=Bb and _g[eP]['N_l_U']>=Bc and _g[eP]['tab_r']<=Bd);J=B(filtsim_ladder=_g)
		elif k==a9:C=_CL();bI=C[q]['ladder_all4_monotonic']and C[q]['all_runs_28_below_4caps']and C[q]['filtsim_cur28'][_m]>=4 and Bb>C[q][CO][DJ]and Bc>C[q][CO]['N_l_U']and Bd<A.Kk;r=B(filtsim_8scale_ladder_ok=bI);J=B(ledger_handoff=B(N_sw_U_min=Bb,N_l_U_min=Bc,tab_r_max=Bd))
		elif k=='h3':_h=B5.JQ();r=B(h3_scaling_and_nu_h_ok=_h[D]and _h['fixed_instance_deterministic_h3']and _h['zero_loss_filtsim_ok']and _h['all4_monotone_20_27']and _h['hist_v4_exact_ok']and _h['fg_dens_ok']and _h['u_ram_all_lt_2p30']);J=B(h3_scaling_and_nu_h=_h)
		elif k=='rel':_T=w._O(seed=dG);r=B(live_genuine_c6_rel_filter_ok=_T[D]and _T[DM]==0 and _T[DI]==0);J=B(live_genuine_c6_rel_filter=_T)
		elif k=='hnf':a5=w.Jl(n_tot=1000,seed=20261121);r=B(live_pool_hnf_subsample_ok=a5[D]);J=B(live_pool_hnf_subsample=a5)
		elif k==a3:aY=B6.V7000_ASM();L=Ba;bJ=T.I4<=L-.05 and L-_a(_z7()[BT][a_])>T.I4;r=B(w20_b2_live_clat_ok=aY[D],e8_denom_le_current_pop_ok=bJ);J=B(w20_b2_live=aY,log2_V_handoff=L)
		elif k==a2:C=_CL();L=C[M][_S];bK=abs(L-Ba)<=dI;bQ=T.I4<=L-.05 and L-_a(_z7()[BT][a_])>T.I4;r=B(e8_log2_v_handoff_ok=bK,e8_static_bounds_ok=bQ);J=B(log2_V=L,e8_handoff=Ba)
		else:raise c(2)
		_X(f(r.values()),which=k,checks=r,**J);return
	_x=lambda w:tuple(x+dO for x in w);y1,y2,y3,y4=_x(_V59);y5='ALL_W59_OFF';(v2,)=_x(_V57);v3='ALL_W57_OFF';w1,w2,w3,w4=_x(_W55);w5='ALL_W55_OFF';q0,q1,q2,q3=_x(_W53);q4='ALL_W53_OFF';cj,bw,aw,ck,u4,cl=_x(_W51);u6='ALL_W51_OFF';ch,bv,av,ci=_x(_W49);h4='ALL_W49_OFF';ca,cb,bu,cc,cd,ce,cf,cg=_x(_W44);g8='ALL_W44_OFF';Q='W46C_C1_68_off';ga='ALL_W46C_OFF';bt=_x(_V59)+(y5,)+_x(_V57)+(v3,)+_x(_W55)+(w5,)+_x(_W53)+(q4,)+_x(_W51)+(u6,)+_x(_W49)+(h4,)+_x(_W44)+(g8,Q,ga)
	if I==ae:
		k=d2(_b,_5);m=A._PP;b5=(_5,)+bt
		if k not in b5:raise c(2)
		bz=(47.5,49.15625,51.34375,53.53125,55.71875,56.8125,57.90625,59.,60.09375,61.1875,62.28125,63.375,64.46875,65.5625,66.65625);by=((6,6,6,11),(6,6,6,11),(6,5,5,11),(5,5,5,11),(5,5,4,11),(5,4,4,11),(4,4,4,10),(4,4,4,10),(4,4,3,8),(4,4,3,8),(4,3,3,8),(3,3,3,8),(3,3,3,8),(3,3,3,8),(3,3,2,7),(3,2,2,7));bA=((4,(5,5,5,4,8)),)*2+((5,(5,4,4,4,4,8)),)*2+((5,(4,4,4,4,4,8)),)+((5,(4,4,4,4,4,7)),)*3+((6,(4,4,3,3,3,3,6)),)*2;bB=((6,6,6,11),(6,5,5,11),(5,5,5,11),(5,5,4,11),(5,4,4,11),(4,4,4,10),(4,4,4,10),(4,4,3,8),(4,4,3,8),(4,3,3,8),(3,3,3,8),(3,3,3,8),(3,3,3,8),(3,3,2,7),(3,3,2,7),(3,2,2,7));bC=((4,(5,5,5,4,8)),)*2+((5,(5,4,4,4,4,8)),)+((5,(4,4,4,4,4,8)),)*2+((5,(4,4,4,4,4,7)),)*3+((6,(4,4,3,3,3,3,6)),)*2+((6,(4,3,3,3,3,3,6)),);tg=[(m,x+'_ON',(x+dO,y5,v3,w5,q4,u6,h4,g8,ga))for x in _V59]+[(j,'W59_LLL12_LN_OPT_ON',(y1,y5,v3,w5,q4,u6,h4,g8,ga))]+[(m,x+'_ON',(x+dO,v3,w5,q4,u6,h4,g8,ga))for x in _V57]+[(j,'W57_LLL12_OPT_ON',(v2,v3,w5,q4,u6,h4,g8,ga))]+[(m,x+'_ON',(x+dO,w5,q4,u6,h4,g8,ga))for x in _W55]+[(m,x+'_ON',(x+dO,q4,u6,h4,ga))for x in _W53]+[(j,'W53_BOOT_G9_ON',(q3,q4,u6,h4,ga))]+[(m,x+'_ON',(x+dO,u6,h4,ga))for x in _W51]+[(m,x+'_ON',(x+dO,h4,ga))for x in _W49]+[(m,x+'_ON',(x+dO,g8,ga))for x in _W44]+[(j,'W44_LLL12_PASS4_ON',(bu,g8,ga)),(m,dM,(Q,ga))];b4=[(b,a,getattr(b,a))for b,a,_ in tg]+[(m,a,dict(getattr(m,a)))for a in('W58_DI_L6','W52_DI_U64','W52_W32_U64','d4','d5','d3')]+[(c,a,getattr(c,a))for c,b in((m,'IM FD _Z9_HI _Z9_Q W22_PT16_IR W44_PT16_C0 W44_PT16_IR_C0 W24_SZ_LT HT K3L W52_U_HI W52_U64_HI W58_L6_LO W58_L6_DI W58_L6_HI W52_GA W52_GB W52_G5 dn ds dl dr da d9 dj dk H1 H0 H2 dp dm W32_U_F8 W32_U_8T W27_CLAT_HI _Z9_HL _Z9_HN _Z9_HV _Z9_L W25_CLAT_415 W25_CLAT_410 W25_CLAT_39 W21_NC27'),(A,'KZ HZ Hy IH Hk MB'))for a in b.split()];bD=dict(A.OP);aR=(25,45,55,62,68,73,103,127,132,139,145,153,158,187);b8=lambda fn,z:{**{a:fn(m._IV[:a])for a in A0(4,11)},14:fn(aR),0:z}
		def _sc(*v):m._Z9_HL,m.W27_CLAT_HI,m.W25_CLAT_415,m.W25_CLAT_410,m.W25_CLAT_39=v
		def _cl():
			for a in(Af.AB,Af.AC,A.fF,A.Hw,A.A1,A.AC,A.AH,A.b_,A.fG,A.fH,A.fM,A.AN,A.Ad,A.Am,A.Im,m.d0,m.cZ,j.T,K.Ks,K.Av,K.AA,K._Cg):a.clear()
			if hasattr(K,'a4'):K.a4.clear()
		try:
			for _s,_r,b6 in tg:
				if k in b6:setattr(_s,_r,G)
			if k in(y1,y5):A.KZ=118000.
			if k in(y2,y5,v3,w5,q4,u6,h4,g8,Q,ga):A.HZ=5.45;A.Hy=15.10;A.IH=A.OP[dD]=145.7
			if k in(y3,y5,v3,w5,q4,u6,h4,g8,Q,ga):m.d4[9]=241.55;m.da=2410.;m.d9=2262.
			if k in(v2,v3,w5,q4,u6,h4,g8,Q,ga):A.KZ=129600.
			if k in(w1,w5,q4,u6,h4,g8,Q,ga):m.W52_DI_U64=b8(m._u6,m.W52_U64_DI);m.W52_W32_U64={a:m._u6(m._z3[:a])for a in A0(9,15)}
			if k in(w2,w5,q4,u6,h4,g8,Q,ga):A.MB=12.60
			if k==w3:m._Z9_HL+=.01020;m._Z9_L+=.00760
			elif k==w4:m._Z9_HL+=.01912;m._Z9_L+=.00798
			elif k in(w5,q4,u6,h4,g8,Q,ga):m._Z9_L=2.26707;m._Z9_N=2.58721;m._Z9_V=4.46578;_sc(5.27078,4.62194,4.45266,4.4358,4.37625)
			if k in(q0,q4,u6,h4,Q,ga):m.d4[7]=157.6;m.d4[9]=242.7;m.dn=450.2;m.ds=569.9
			if k in(q1,q4,u6,h4,Q,ga):m.d3[192]=5.52;m.d3[256]=9.88;m.dl=15.08;m.dr=18.23
			if k in(q2,q4,u6,h4,Q,ga):m.W52_GA=(3.856,4.643);m.W52_GB=(5.021,6.842);m.W52_G5=(3.872,4.857)
			if k in(q4,u6,h4,Q,ga):m.da=2449.;m.d9=2301.
			if k in(cj,u6,h4,Q,ga):A.IH=A.OP[dD]=159.
			if k in(bw,u6,h4,Q,ga):m.HT=m.K3L=20.4718
			if k in(aw,u6,h4,Q,ga):m.FD=bB
			if k in(u6,h4,Q,ga):m.W44_PT16_C0=1.254e3;m.W44_PT16_IR_C0=24.30
			if k in(ck,u6,h4,Q,ga):m.W24_SZ_LT=.1838;A.KZ=130000.;m.W32_U_F8,m.W32_U_8T,m.dp,m.dm=.7180,1.1780,1.7060,1.6850
			if k in(u4,u6):m._Z9_Q=bC;m._Z9_L=2.26443
			if k==bw:m._Z9_HL+=.00608;m._Z9_L+=.00200
			elif k==aw:m._Z9_HL+=.00402
			elif k==cl:m._Z9_HL+=.01042
			elif k==u6:_sc(5.29130,4.63634,4.46482,4.44768,4.38708)
			if k in(ch,h4,Q,ga):A.OP['exc']=.00293;m.W21_NC27=A.Hk=1.49e-9
			if k in(bv,h4,Q,ga):m._Z9_HI=48.5;m._Z9_Q=bA;m._Z9_L=2.08345 if k in(h4,Q,ga)else 2.08731
			if k in(av,h4,Q,ga):m.IM=bz;m.FD=by
			cQ=(m.Ig,)+m.IM+(67.75 if k in(Q,ga)else 68.25,);br=lambda a_,b_,fd_=m.FD:tuple(round((1<<(c[0]+c[1]+c[2]-1))*(a_*(2.**(.215*(66.5-.5*(cQ[i]+cQ[i+1]))))+b_*(1<<(c[3]+1))),-2)for i,c in eQ(fd_))
			if k in(aw,u6,av,h4,Q,ga):m.W22_PT16_IR=br(m.W44_PT16_C0,m.W44_PT16_K)
			if k==bv:m._Z9_HL=5.07920
			elif k==av:m._Z9_HL+=.01672
			elif k==ci:m._Z9_HL+=.00610
			elif k==h4:_sc(5.09375,4.64239,4.47012,4.45287,4.39150)
			if k in(Q,ga):A.OP.update(lf=67.5,lg=67.75,lx2=67.75,exc=.00336);m.W21_NC27=A.Hk=1.47e-9;m._Z9_L=2.07715;_sc(5.00715,4.5600,4.3950,4.3800,4.3300)
			if k in(ca,g8,ga):A.IH=A.OP[dD]=165.
			if k in(cb,g8,ga):m.W22_PT16_IR=br(1.372e3,1.10)
			if k in(bu,g8,ga):A.KZ=136500.
			if k in(cc,g8,ga):m.H1,m.H0,m.H2=1340.,4120.,6000.
			if k in(cd,g8,ga):
				if k in(Q,ga):_sc(5.00785,4.5607,4.3957,4.3807,4.3307)
				else:_sc(5.29200,4.63704,4.46552,4.44838,4.38778)
			if k in(ce,g8,ga):m.dj,m.dk=15200.,35200.;m.d4={5:105.1,6:131.4,7:159.7,8:194.4,9:242.7,10:275.2};m.d5={5:132.4,6:162.9,7:193.3,8:232.2}
			if k in(cf,g8,ga):m.W32_U_F8,m.W32_U_8T,m.dp,m.dm=.8200,1.2450,1.7450,1.7250
			if k in(cg,g8,ga):m.W52_U_HI,m.W52_U64_HI,m.W58_L6_LO,m.W58_L6_DI,m.W58_L6_HI=(2.885,3.213),(2.824,3.131),(2.182,2.489),(2.198,2.506),(2.616,2.924);m.W58_DI_L6=b8(m._l6,m.W58_L6_DI)
			_cl();C=_CL()
		finally:
			for _s,_r,_D in b4:setattr(_s,_r,_D)
			A.OP.clear();A.OP.update(bD);_cl()
		y=B(claim=F(C[AU],9),exp_run=F(C[A2],9),succ_decl=C[_Z],gate_K=C[AV],collection=F(C[AC]['collection'],6),lists=F(C[AC]['lists'],6),two_logs=F(C[AC][B4],6),lat_b2=F(C[v][CL],6),cof=F(C[v]['cof'],6));_G=B(state_computed=W,shipped_equals_declared=Ad(y[u]-p(U[u]))<=dL if k==_5 else W,off_state_raises_claim=W if k==_5 else y[u]>p(U[u])-dI);_X(f(_G.values()),which=k,checks=_G,state=y,ablation={k:y});return
	if I==A_:
		k=d2(_b,_W)
		if k==_W:C=_z6(track=P,use_db=G)
		elif k==dl:C=_z6(track=P,use_db=W,use_thm_a1=G)
		elif k==bg:C=_z6(track=P,use_db=W,strict_per_owner=W,swar_probe=1e1)
		elif k==bf:C=_z6(track=P,use_db=W,srt_g_cap=.3)
		elif k==be:C=_z6(track=P,use_db=W,strict_per_owner=G)
		elif k==bd:C=_z6(track=P,use_db=W,cap_scale=.8)
		elif k==bo:
			j.I7=2.;A.Im.clear()
			try:C=_CL()
			finally:j.I7=1.;A.Im.clear()
		elif k in(_4,_9):
			m=A._PP;_u=k==_4;st=([(m,'W22_PT16_IR',m.FQ),(m,'W21_B15_BLD',m.GH),(m,'W20_B15_SNAP',m.W20_B15_SNAP*1.18),(m,'W22_G14_CRT',m.FI),(m,'W23_NOLS64_MODE',W),(A,dx,2.005),(A,'KZ',200e3),(A,ej,G),(j,er,G)]if _u else[(m,'W22_CLAT_415',7.21459),(m,'W23_CLAT_415',7.21459),(m,'W25_CLAT_415',7.21459),(m,dB,5.32756),(m,dC,7.41701),(m,'_Z9_L',4.31802),(m,'_Z9_HL',8.30403),(A,'Il',A.Il+2.),(A,dx,A.W15_B15_APP_C3+2.),(j,'_aj',j._aj+2.),(j,'W5170_LSE_PEN',2.)]);b7=[(b,a,getattr(b,a))for b,a,_ in st]
			try:
				for _s,_r,_D in st:setattr(_s,_r,_D)
				A.Im.clear();C=_CL()
			finally:
				for _s,_r,_D in b7:setattr(_s,_r,_D)
				A.Im.clear()
		else:raise c(2)
		_X(W,G,which=k,checks=B(),sensitivity=B({k:B(exp_run=F(C[A2],6),claim=F(C[AU],6))}));return
	if I==DK:
		ay=B(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Br={A:getattr(K,A)for A in K.Iy}
		def Db(b):
			c=K.Mb(Ay(b));A.Im.clear()
			try:a=_CL()
			finally:K.Mb(c);A.Im.clear()
			return B(claim=F(a[AU],9),exp_run=F(a[A2],9),two_logs=F(a[AC][B4],6),constants_off=C4(b))
		_c=d2(_b,AJ)
		if _c==AJ:aj=()
		elif _c==BR:aj=Ay(K.Iy)
		elif _c.endswith(dO)and _c[:-4]in ay:aj=ay[_c[:-4]]
		else:raise c(2)
		y=Db(aj);bR=any(K._X[A]!=K.Iy[A]for A in y['constants_off']);_G=B(shipped_equals_declared=Ad(y[u]-p(U[u]))<=dL if _c==AJ else W,off_state_raises_the_claim=W if _c==AJ or not bR else p(U[u])<y[u],constants_restored_after_the_states=f(getattr(K,A)==Br[A]for A in Br));_X(f(_G.values()),which=_c,checks=_G,states={_c:y},typed_values=K.Iy,layer_values=K._X,constants_in_force=Br,note=Ag);return
	if I=='d1':aa=B6.Ll(A,K);_X(aa[D],checks=B(desc_b1_6d6d_ok=aa[D]),desc_b1_6d6d=aa);return
	if I=='desc_pt':aq=j.LO(seed=X(d2(_Y,20261220)));_X(aq[D],checks=B(desc_pt_s4_ok=aq[D]),desc_pt_s4=aq);return
	if I==bc:
		import exact_levels as Dd;k=d2(_b,x)
		if k not in(x,'peak','hi','dense'):raise c(2)
		ar=Dd.Kr(A,K,seed=X(d2(_Y,20261210)),which=k);_X(ar[D],which=k,checks=B(descent_b2_fp_dfs_ok=ar[D]),descent_b2_fp_dfs=ar);return
	if I==z:L=w.JE();_K=Ae.KA(Z(a));_C=Af.JJ(af,full=W);_i=w._7(seed=dG);_l=K.Iz(seed=dG);_v=K.J9(seed=dG);ab=B5.Jm(seed=dG);a7=w.LV();_1=K.Kx(A,af,_i);az=j.Kw(Z(a/BO));aA=DR(a,_i);aB=_H3(o).Gu(A);bS=X.from_bytes(os.urandom(2),'big')%4096;aC=AD.replay([bS]);N=B6.V7000_ASM();r=B(live_bareiss_12d_lll_limb_ok=_i[D]and _i[B_]and _i['input_uniform_wc_proved']and _i['pair_setup_p59_proved']and _i['lat_b2_p61_proved'],w4_stack_and_heb3_ok=aA[D],w20_b2_live_clat_ok=N[D],ls64_default_ok=_C[D],w6_fb_and_split_ok=aB[D],crt_sm_r2_ok=a7[D],descbk_constants_ok=_1[D],desc_w2_kernels_emu_ok=az[D],swar_sb_u7_pure_int_and_stageB_ok=L[D]and L['det_occ_bound_ok']and L['p14_zero_gcd_gm_ok']and L[CK]and L['flat_array_zero_dict_build']and L['flat_sbu7_exact_ok']and L['zero_sort_exact_ok']and L['exact_slot_cutoff_M_t']and not L['qa_stored_in_record'],dist_handoff_ok=_K[D],live_mont5_cios_and_suyama12_ecm_ok=_l[D]and _l['mont2_32_exact_ok']and _l['mont5_32_exact_ok']and _l['lehmer32_exact_ok']and _l['all_L_5_100_below_budget']and _l['ecm_1rung_t2_ok'],live_z6_la_5limb_barrett_ok=_v[D]and _v['unit4_v4_expand_ok']and _v['unit4_8vec_ok']and _v['unit4_8vec_u64_idx_43b_ok']and _v['unit4_8vec_realistic_ir']<=(5.87 if A.W5170_LA_LS64_ON else A.HZ),split_crt_norms_and_mp_rt_ok=ab[D]and ab['chained_1pass_b2_errs']==0,boot_dp_random_lattice_replay_ok=aC[D]);_X(f(r.values()),checks=r,w20_b2_live=N,ls64_default=_C,live_bareiss_12d_lll=_i,w4_stack=aA,w6_fb_and_split=aB,descbk=_1,desc_w2_kernels_emu=az,crt_sm_r2=a7,swar_sb_u7_stageB=L,dist_handoff=_K,live_mont5_cios_and_suyama12_ecm=_l,live_z6_la_kernels=_v,split_crt_norms_and_mp_rt=ab,boot_dp_replay=aC);return
	if I==_J:
		k=d2(_b,x);aD=X(d2(BW,0))or 20261223
		if k in(x,_I,_H,_V):
			bT={x:x,_I:_I,_H:_H,_V:'all'}[k];s=B2.NR(Z(a),hb=aD,phases=bT);r=B(pt_full_ok=s[D]);J=B(pt=s,phase=k)
			if k!=_V:
				if k!=_I:J['pt_t5']=B(ok=AH,status=BQ,how_to_run={BP:_J,_b:_I})
				if k!=_H:J['pt_pop']=B(ok=AH,status=BQ,how_to_run={BP:_J,_b:_H})
		elif k=='light':_L=B2.pt_light(Z(a));r=B(pt_light_ok=_L[D]);J=B(pt_light=_L)
		elif k=='all':s=B2.NR(Z(a),hb=aD);_L=B2.pt_light(Z(a));r=B(pt_full_ok=s[D],pt_light_ok=_L[D]);J=B(pt=s,pt_light=_L)
		else:raise c(2)
		_X(f(r.values()),which=k,checks=r,**J);return
	if I=='dag_survivors':
		K._1=2.;_F=_CL();_e=d0(_F[AU]>p(U[u]));i(Q1(B(track=P,part=I,checks_ok=_e,all_ok=_e,dag_survivor_envelope_x2=B(claim=F(_F[AU],6),exp_run=F(_F[A2],6),two_dag=F(_F[O]['two_dag'],4),two_logs=F(_F[O]['two_log'],4)),elapsed_s=F(Q0()-h,3))))
		if not _e:raise c(1)
		return
	if I==BZ:
		_e=X(d2('u',-3));aE=4096;_M=t(AK(X(d2(_U,0)),0),aE-1);ak=t(AK(X(d2(_m,4)),1),8,aE-_M);s=AD.replay(C4(A0(_M,_M+ak)),full=W);_N=AD.Mz(A0(2))if _M==0 else B(status=A1,how_to_run={d:BZ,_U:0});al=B(boot_dp_replay_ok=s[D])
		if _M==0:al['prod_s20_512_audit_ok']=_N[D]
		_X(f(al.values()),G,checks=al,replay=s,prod_s20_512_audit=_N);return
	if I==CJ:_e=X(d2('u',-3));_e=_e if _e in(-3,5)else-3;s=AD.Ni(_e,X(d2(_U,0)),X(d2(_m,60)));r=B(tower_ok=s['tower_ok'],model_consistent_ok=f(A[CS][0]<=1<=A[CS][1]and A[CR][0]<=1<=A[CR][1]for A in s['by_L'].values()));_X(f(r.values()),checks=r,regen=s);return
	if I==CQ:
		_j=X(d2('u',-3));_j=_j if _j in(-3,5)else 0;am=t(AK(X(d2(_m,600)),1),600);aF=AD.JL(A0(2));_O=AD.Ky(4000);an=B(status=A1,how_to_run={d:I,'u':-3,_m:600});ao=B(status=A1,how_to_run={d:I,'u':5,_m:600});_2=B(prod_lll_eb_replay_ok=aF[D],dp_quadrature_check_ok=_O[D])
		if _j==-3:an=AD.Jk(-3,am);_2['mini_3g_iid_m3_ok']=an[D]
		elif _j==5:ao=AD.Jk(5,am);_2['mini_3g_iid_p5_ok']=ao[D]
		_X(f(_2.values()),u=_j if _j in(-3,5)else AH,lattices=am if _j in(-3,5)else 0,checks=_2,prod_lll_eb_replay=aF,mini_3g_iid_m3=an,mini_3g_iid_p5=ao,dp_quadrature_check=_O,prod_s20_512_audit=B(status=A1,how_to_run={d:BZ,_U:0}));return
	if I==ad:_0=X(d2(ba,13));ai=X(d2(_Y,901));bU=X(d2('m',10));ak=X(d2(_m,8));ac=_H3('exact_levels').JK(log2U=t(AK(_0,11),17),seed=ai,m=bU,n=ak);T.J0=X(d2(BW,0))or 5;_O=B6.V7000_ASM();_N=DQ(af);r=B(hx_z6_ok=ac[D],unplanted_5sm_bw_dlp_and_schur_ok=ac[D],v20_lat_b2_and_srt_ok=_O[D],s3a_c6_kernels_and_sectors_ok=_N[D]);_X(f(r.values()),checks=r,hx_z6=ac,v20_lat_b2_and_srt=_O,s3a_c6_kernels_and_sectors=_N);return
	if I==bb:_P=Af.Kq(A);_X(_P[D],checks=B(exact_w2d_default_ok=_P[D]),exact_w2d=_P);return
	a0=I==BV;_w=w.JN()if a0 else B0
	if a0:_R=w.Jz();_B=K.Is(seed=dG);_n=B5.JR();a8=B5.JG();bh=w.KS();aH=K.LA(A,Af.Md(af));aI=j.N8();r=B(v40_descent_ok=aH[D],h5c_omitted_incidence_ok=a8[D]and K.IR,h5fb_disjoint_halfball_ok=aI[D],descent_12d_lattices_24sq_24boot_ok=_w[D]and _w['prenorm_gate_uniform_ok']and _w['all_24_sq_reduced_live_by_bareiss_910']and _w['all_24_boot_bareiss_910_certified']and _w['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=_B[D]and _B['tower_u5_p27631_r27481_deg8_frec_verified']and _B['all_100_above_fb_1024']and _B['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=_n[D]and _n['strict_k1_zero_retry_protocol']and _n['live_k1_zero_retry_ok']and _n['live_witnesses_replayed']==3 and _n['after_fail_total']==1856 and _n['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=_R[D]and _R['exact_ideal_primitivity_checked']and _R['live_4_depth2_2hop_chains_exact']and _R['unified_bareiss_910_used'],live_trim_pair_ok=bh[D]);_X(f(r.values()),checks=r,descent_12d_lattices=_w,deg8_dispersion_and_prod_yield=_B,c6_adaptive_h5_live=_n,h5c_omitted_incidence=a8,h5fb_disjoint_halfball=aI,c6_pgf_campaign=_R,live_trim_pair=bh,v40_descent=aH);return
	def _rw1():c=w.LN();_z7();d=Ae.KA(Z(a));e=B6.V7000_ASM();f=A._PP.F_(A);T.dT.clear();g=B6.V7000_ASM();T.dT.clear();h=B6.V7000_ASM();T.ab.clear();T.dQ.clear();i=A._PP.Fv(A);A._PP.cX.clear();j=A._PP.Fx(a/H7);k=A._PP.Fi(Hd);l=A._PP.Fl(a,A);A._PP.Hv.clear();b=AD.OD();AD.S[0]=AH;return[c,d,e,f,g,h,i,j,k,l,b,A.Ex(),A.JA(R2=5e1),Ae.JF(),Af.JJ(af,full=G),AD.verify_w5170_kernels(a,full=G),K.Jh(_z7()[O])]
	if I=='_z9':i(Q1(B6.V7000_WITNESSES()));return
	if I=='_w1':i(Q1(_rw1()));return
	if I=='_wz':_wz=_rw1();import gc as _gcw;_gcw.collect();i(Q1([_wz,B6.V7000_WITNESSES()]));return
	R=lambda p,x=AH,**A:B(status=A1,how_to_run=B({d:p},**A),**x or{});Aw=lambda p,**A:B(ok=AH,status=A1,how_to_run=B({d:p},**A));_A=Aw(z);_P=R(bb);a6=R(_f,which=a3);bW=R(_J,which='light');bX=R(_J,which=x);bY=R(_f,which=a2);bZ=R(_f,which=a9);aJ=lambda u:Aw(CJ,u=u,j0=0,n=60);_d=_H3(o);b1=aJ(5);b2=aJ(-3);bL=_p=_q=_6=_9w=AH
	def _cls_p(c):
		for a in c:
			if a:
				if a.poll()is AH:a.kill();a.wait()
				for b in(a.stdin,a.stdout,a.stderr):
					if b:b.close()
	_zp=AH
	if I=='default':
		import subprocess as _sp;_t=_sp.PIPE;at=[sys.executable,'-I','-X','pycache_prefix=/tmp/_bn7pyc'];bs=Z(a/'fd_bounds.py')
		class _LF:
			def __init__(s,p,f):s._p,s._f,s.returncode=p,f,AH;s.stdin=s.stdout=s.stderr=AH
			def communicate(s):
				s.returncode=s._p.wait()
				try:return(open(s._f,'rb').read(),b'')
				except OSError:return(b'',b'')
			poll=lambda s:s._p.poll();kill=lambda s:s._p.kill();wait=lambda s:s._p.wait()
		_p=_q=AH
		_load()
	try:
		_z7();C=_CL()
	finally:
		B6._PW=AH;_parent_error=sys.exc_info()[0]is not AH
		if I=='default'and not _parent_error:
			import gc as _gc2;_gc2.collect()
			try:
				import ctypes as _ct;_ct.CDLL('libc.so.6').malloc_trim(0)
			except Exception:pass
			try:_6=_rw1();import gc as _gc9;_gc9.collect();_9w=B6.V7000_WITNESSES()
			except Exception:
				if not _parent_error:raise c(1)
				sys.stderr.buffer.write(b'secondary _wz failure during parent exception\n')
		_cls_p((bL,_p,_q,_zp))
	bV,_K,_E,bq,V,N,bp,bn,b_,S,b0,_Q,a1,aG,_C,bM,aK=_6 if _6 else _rw1()
	for au in(_d._ec,_d.Ad,B6.Fo,B6.aE,B6.DB,B6.DC,Af.AB,Af.AC,A.A1,A.fG,A.Im,A.Am,A.b_,A.fF,A._PP.cZ,K.Ks,K.Av,K.AA,K.Au,K.AE,K.An,K.Ar,K.cL,K.cK,K.cJ,K.Ap,K._Cg,K._BD,K.Al,B5._LP,B5._MI,A.AC,A.AH,j.T):au.clear()
	for au in(K.BD,K.Aq,K.AP,B5.MH):au.cache_clear()
	B5._ML[0]=AH;aL=K.Kb(C[O],_z7()[O]);B6.DB.clear();B6.DC.clear();B6.AB.clear();B6.aF.clear();_o=_z7()[C3];Dq=_o['bins'];Dr=_o['nonprim_bins'];b3=b(A[2]for A in Dq)==_o[CI]and b(A[1]for A in Dr)==_o[CH]and _o['n_in']==4096000000 and _o[CI]+_o[CH]==4096000000 and aG[D];aM={};aN=W
	for(aO,aP)in U[AC].items():aQ=C[AC][aO];aZ=aQ<=p(aP)+dF;aM[aO]=B(computed=F(aQ,9),declared=aP,ok=aZ);aN&=aZ
	E=C[M];H=C[O];h3d=B5.JQ();_k=C[v];_y=C[q];Y=E[o];By,cp=T.Jn(af);aS=B(counted_k0_to_k10=By,charged_FP_CL=T.Mt,root_k11_charged=T.Mt[11],match=f(0<=By[A]<=T.Mt[A]for A in A0(11))and T.Mt[11]>=AK(By[2:]));aT=j._8(Z(a/BO));DD=T.J7(af);aU=B(counted=DD,charged=T.Je,match=f(0<=DD[A]<=T.Je[A]for A in T.Je));_1=B(status=A1,how_to_run={d:C0,_b:AJ});r=B(fp_node_prices_counted_from_kernels_ok=aS['match'],desc_w2_kernel_prices_ok=aT[D],wheel_prices_counted_from_kernels_ok=aU['match'],algebra_sigma_w_and_crt_ok=_Q[D]and _Q['ntt3_shoup_butterfly_ok']and _Q['ntt3_garner_crt_ok']and _Q['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=a1[D]and a1[CK]and a1['sigma_inv_exact']and a1['max_order_dedekind_ok']and a1['exact_frac_enum_ok']and a1['certified_interval_ok']and a1['global_hexagon_proof_ok']and a1['unit_index1_proved'],trim_pairs_ok=bV[D],pool_all_active_200k_ok=b3,live_64row_pure_k1_boole_wald_dag_ok=H[D]and H['nodes']==(1026 if j.IA else 1030)and H['mode']in('pure_k1_boole_wald_iid_dp_boot','boot_fb_h5fb_k1_boole_wald_iid_dp_boot')and H['p0_floor']==.001 and H['p0_min']>=.001 and H[CM]<=.6 and H[bi]<=2.5 and H['mu_min']>=(40. if j.I3 else 5e2)and H['p0_max']<=(.05 if j.I3 else.005)and H['p_node_abort']==AS and H['p_repeat_loss']<1e-10 and H['p_descent_fail']<1e-10 and H['desc_cap_log2']==112.,rows_ok=aN,exp_run_ok=C[A2]<=p(U[A2])and _a(b(2.**p(A)for A in U[AC].values()))<=p(U[A2])and _a(AB+C[AV]/(1<<64)*2.**p(U[A2]))<=p(U[u]),success_ok=C[CG]>=p(U[B1])and C[_Z]==U[B1],gate_K_ok=C[AV]==U[bE]and C[bk]and C[dv],claim_ok=C[AU]<=p(U[u])and X(C[BY])<=X(U[BY])and(lambda _sf:(not _sf.exists())or(lambda a:X(a[dA])>0 and X(a['numerator'])*10**9==X(U[BY])*X(a[dA]))(e.loads(_sf.read_text(encoding=HE))['claims'][0]['score']))(a/du),ram_ok=E[CF]<=(98.1 if A.W11_DMR_B9FUSE_ON else 96.9199)and E[CF]<1e2 and E['peak_global_ram_cap_log2']<=(98.1 if A.W11_DMR_B9FUSE_ON else 96.9199)and Y[D]and E['n_sc_nodes_exp']==47 and E['cs_blocks_max']<1<<26 and C[CE]['storage_cap_abort']<=(2.**-500 if A.W10_EMIT8_CHERNOFF_ON else AS)and E[CD]<=63.95 and E[CC]<=63.99 and E[CB]<=(64. if A.W27_SLAB8D_ON else 54.6 if A.W11_DMR_B9FUSE_ON else 50.4512)and E['score_arena_log2']<64. and E[CA]<=61.2 and E[C9]<=56.7 and Y[B3]['bcoord_node_lt_2_64']and _y[BU]<=61.2187 and _y['fits_1own']and H[C8]<=60.3102 and Ad(H[C8]-F(_a(A.K4(0,H[C6],AM)/8.),4))<.0001 and H[BX]<=63.3102 and Ad(H[BX]-F(_a(8.*A.K4(0,H[C6],AM)/8.),4))<.0001 and Y[B3]['stageb_g_fits_ok']and Y[B3]['f_node_lt_2_64']and Y[B3]['crt14_node_lt_2_64']and Y[eq]<64. and Y['stageb_g_L']==8 and Y['f_node_L']==50 and _d.Lb>=l.ceil(A.K4(0,A.OP[bF],A.JV)/64.)and _d.L9>=l.ceil(A.K4(0,A._PP.HG if A._a5 else A.IF,A.Jd)/64.)and _d.KM>=l.ceil(A.K4(A._PP.HG if A._a5 else A.IF,A.OP[bG],A.Jd)/(64.*A.I_))and Y[C5]<=63.95 and Y[B3]['machine_lt_2_100']and AK(E[CD],E[CC],E[CB],Y[C5],Y[eq],E[CA],E[C9],_y[BU],H[BX])<64.,geo_consistency_ok=Ad(C['pool']['frac_reg_analytic']-C['pool'][a_])<.005 and E['max_sb']<=8 and E['sup_nf_bits']<448. and E['sup_ng_bits']<=512. and E['log2_Na_shell']<47. and Ad(E[_S]-Ba)<=1e-9 and T.I4<=E[_S]-.05 and E[_S]-_a(_z7()[C3][a_])>T.I4 and _H3(eG).sha256(repr((j.W20_CA,j.W20_CB)).encode()).hexdigest()==_H2,manifest_subbounds_ok=E[_S]<=87.659047 and _y[BU]<=59.4541 and H[CM]<=.529 and H[bi]<=2.12 and 295.<=E['Ra']<=41e1 and E['Rb_GA']<=497.56 and _k['rep_lo']<=1.15 and _k['occ_sb']==AS and _k['hi_ap']==AS and _k[CL]<=4.92 and _k[DL]<=1.15 and _k['scan_zero']<=(.35 if A.W11_DMR_B9FUSE_ON else.23)and _k['cof']<=1.65 and _k['total']<=8.5,peel_ok=not _y['peel']['stalls']and _y['peel']['exc_crit']<A.OP[bH]);n=H;BM=B(C[AC]);BM[B4]=n['boot_two_log_if_charge8'];n['claim_if_boot_charge_8']=F(_a(AM+C[AV]/2.**64*2.**_a(b(2.**A for A in BM.values()))),6);BM[B4]=n['boot_two_log_if_survivors_x4'];n['claim_if_boot_survivors_x4']=F(_a(AM+C[AV]/2.**64*2.**_a(b(2.**A for A in BM.values()))),6);r.update(m2_default_ncols_ok=h3d[D]and h3d['cap_predicate_ok'],v7000_witnesses_ok=d0(_9w and _9w['ok']and _9w['slab_costs']==_z7()['v7000_9d']['slab_costs']and _9w['eb_costs']==_z7()['v7000_9d']['eb_costs']and f(A>0 for A in _9w['slab_gram_norms']+_9w['eb_gram_norms'])),cells_exact_ok=aK[D],boot_gate_knapsack_ok=aL[D],boot_kept_rule_ledger_ok=n['boot_dp_lattices']==4096 and n['boot_charge']==4. and n['boot_dp_surv_monotone']and n[bj]<=.001 and n['boot_dp_first_moment_factor']-3.*n['boot_dp_first_moment_factor_se']>=AM and n['boot_dp_first_moment_exact_nl']-3.*n['boot_dp_first_moment_exact_nl_se']>=AM and n[bm]+3.*n[bl]<=2. and n[bm]+3.*n[bl]<=n[C7]/2. and n[C7]>=AM);r.update(v7000_9d_ok=(lambda _o,_c,_a:_a['ok']and _a['box_errors']==_a['slab_errors']==0 and _a['box_max_ir']in(17,18) and _a['slab_max_ir']in(35,36) and _c['ok']and _c['asm_errors']==0 and _c['asm_max_ir']in(204,205) and _c['points']==3118 and _c['orbits']==527 and _c['misses']==_c['duplicates']==0 and _o['ok']and _o['subshells']==16 and _o['max_node_log2']<64.0 and _o['box3d_worst_ir']==17 and _o['slab9d_worst_ir']==35 and _o['cone_worst_ir']==204 and not _o['wg25']and A._PP.W21_NC27==1.08e-9)(C['geometry']['slab9d'],B6.OPT2_CONE(asm=True),B6.V7000_ASM()),ls64_default_ok=_C[D],boot_2gate_ok=n['boot_2gate_on']and n[ah],boot_3gate_ok=n['boot_3gate_on']and n[ah],boot_1cand_cap_ok=not n['boot_sg_on']and n['boot_sg_n_gates']==(9 if j.W53_BOOT_G9_ON else 6) and n[bj]<=.001 and n['boot_dp_fix_ir']<=22e8 and K.Id==AS and n[ah],dist_handoff_ok=_K[D],w20_b2_live_clat_ok=N[D],w22_dead_a_jv_ok=bp[D],w22_crt14_emu_ok=bn[D],w22_dl3_emu_ok=b_[D],w22_floors_ok=dk(A,_d),w23_kernels_ok=S[D],w25_kernels_ok=d0(S[D]and S['w25_k2_ok']and S['w25_k3_ok']and S['w25_k4_ok']and S['w25_ax1a_ok']and S['w25_dl3_ok']and S['w25_up14_ok']and S['w25_pkt_ok']and S['w26_crt_pack_ok']and S[eF]),w27_s4_cy_gbatch_ok=bq[D],w27_slab8d_live_ok=_E[D],w27_slab8d_emu_ok=_E[D]and _E['box_errors']==_E['slab_errors']==0,v7000_parallel_kernel_ok=V[D]and V['box_errors']==V['slab_errors']==0,w27_ra_slab_ok=d0(295.0<=E['Ra']<p(_d.W29_RA_SLAB)<=p(_d.W27_RA_SLAB)and T.RA_PHYS<=E['Ra']),w27_floors_ok=dn(A,_d),docs_sync_ok=do(a,U,E['Ra']),stripped_asm_sha256_ok=_s_sha_ok(a),v7000_spot_ok=N[D],fix_u_gate_ok=d0(C[AV]*999998>390000*(1<<64)and(C[AV]-1)*999998<390000*(1<<64)and C[CG]>=p(C[_Z])and C[dz]and C[dv]),kdh_aj_ok=d0(j._aj>=(1.25*eR if j.W5170_HIT8_ON else 26/8*eR+1.28)and j._aj>=(1.32 if j.W5170_HIT8_ON else 4.6925)),w5170_kernels_ok=bM[D],bot_subbins_ok=n['bot_subbins_on']and n['bot_subbins_n']==(90 if j.IA else 94)and n['bot_subbins_part_err']<dF and n['bot_subbins_mu_min']>=(700 if j.I3 else 1500)and n['bot_subbins_p0_max']<=(.003 if j.I3 else.002));_3=R(z);aV=[_W,dl,bg,bf,be,bd,bo,_4,_9];aW=lambda u:R(CQ,u=u,n=600);_8=f(r.values());J=B(pt_light=bW,ht_pool=a6,dist_handoff=_K,exact_w2d_default=_P,ls64_default=_C,ntt55_harvey4p=_A,v75_bound_q2_and_mont4=_A,desc_b1_6d6d=R('d1'),h5c_omitted_incidence=R(BV),crt_sm_r2=R(z),s3a_c6_kernels_and_sectors=R(ad),descent_cells_theta=aK,boot_gate_knapsack=aL,boot_dp_replay=_3,boot_dp_small_primes=b0,boot_mini_replay=b2,boot_mini_stats=b1,track=P,part=I,checks_ok=_8,all_ok=_8,checks=r,algebra=_Q,exhaustive_fd=a1,swar_sb_u7_stageB=_3,v20_lat_b2_and_srt=a6,fp_kernel_prices=aS,desc_w2_kernel_prices=aT,wheel_kernel_prices=aU,v25_upgrades=_3,v32_upgrades=_3,live_pool_hnf_subsample=R(_f,which='hnf'),live_genuine_c6_rel_filter=R(_f,which='rel'),live_bareiss_12d_lll=R(z),live_mont5_cios_and_suyama12_ecm=_A,live_z6_la_kernels=_A,descbk=_1,nonprim_hnf_witnesses=aG,diagnostics_part=R(BV),h3_scaling_and_nu_h=R(_f,which='h3'),split_crt_norms_and_mp_rt=_A,live_filtsim_z6=R(_f),hx_unplanted_5sm_bw=R(ad),ledger=B(rows=aM,exp_run=F(C[A2],9),exp_run_decl=U[A2],success=F(C[CG],8),success_decl=C[_Z],success_decl_file=U[B1],gate_K=C[AV],gate_passes=C[bk],claim=F(C[AU],9),claim_decl=U[u],score_numerator=U[BY],fail_terms=C[CE]),geometry=C[M],per_cell=C[v],la=C[q],descent=C[O]);J['pt_core']=bX;J['e8_handoff']=bY;N=B(N,full_286_replay=B(part='filtsim',which='ht'));J['v7000_witnesses']=_9w;J['w20_b2_live']=N;J['w22_dead_a_jv']=bp;J['w22_crt14_emu']=bn;J['w22_dl3_emu']=b_;J['w23_kernels']=S;J['w27_s4_cy_gbatch']=bq;J['w27_slab8d_live']=_E;J['w29_ell4d_live']=V;J['filtsim_ladder']=bZ;J['descent_b2_fp_dfs']=R(bc,B(modes=[x,'peak','hi','dense']),which=x);J[ae]=R(ae,B(state_replays=[_7]+list(bt)),which=_7);J[C2]=R(A_,B(states=aV),which=_W);J['boot_evidence_m3']=aW(-3);J['boot_evidence_p5']=aW(5)
	if I==_V:J[A_]=R(A_,B(states=aV))
	Bz=J[O].get('boot_knap')
	if Ab(Bz,B):aX=B((A,B)for(A,B)in Bz.items()if A not in(BS,'w_vals','phi_vals','c_vals'));aX['n_rows']=AF(Bz.get(BS,()));J[O]=B(J[O],boot_knap=aX)
	if Ab(J.get(Bl),B):J[Bl]=B((A,B)for(A,B)in J[Bl].items()if A!=Cc)
	if Ab(J.get(ag),B):
		AT=B(J[ag])
		if Ab(AT.get(Bi),B):AT[Bi]=B((A,B)for(A,B)in AT[Bi].items()if A!='d_vec')
		if Ab(AT.get(Bh),B):AT[Bh]=B((A,B((A,B)for(A,B)in C.items()if A!='d_vec'))for(A,C)in AT[Bh].items())
		J[ag]=AT
	J['elapsed_s']=F(Q0()-h,3);i(Q1(J))
	if not _8:raise c(1)
if __name__=='__main__':main()
