import base64
from bisect import bisect_left
from fractions import Fraction
import json
import math
import lzma
SIGMA_B2_SQ=1.0;SH_FALLBACK_MULT=4.0;_SCHED_RAW=json.loads(lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;CfRBh+P0Zh=@ltJAHG@J=hMF#(IT+1^5VXq<u3;cU4!=;|q$kr1+j8HZw_4Q~~EEKp%JCSnI@?Lor!URjl;=Vb!>=T9h*YcK@c4JLfdI{Q<{EK#?Va1uIP9tY?aZ_kB{1rGNP1LbAR^<v>ZT5AJV2B5ErdnI;A7to=bfw~KSj2p9Y`9b<xsy4x~R$csS%2QN~M3Z&zhdqe$vtdfFl!oFszWh=I>Zzl%$aboTs)@Bcyt$)qG!;5cB`j?nLrBwn21ri<WJ+I&@drQ9v`zce*fAGzQihV{;nr#b=0yJ8j{D3bSs~TF(gxX{Sd=*YOz%MK9V^)9h5Wm>ha7h_3#!2RH7PLVMD<oF>@g+SKz6A_+rl)Oy_d$u<>M?PQh%DfW9=$`km22ZrMDG-*O-w2c<#<^+bcgYuU{b*XV<5%Y!!zRzso;t>c-7GwOG(&0H@HKj3c!x2=AOl^S<<yLU$h=VrSg>%A6E4mY{ZVKV~HEOU##p9(6x52w2LLUL1>dcf^TskOb<e~2H~?<g2j5q7pp<2DNYgIn~&=F1Devqn*`TODLR~qb0!{f#1fP6)>PJfhqebzd>FEls_httVW0Bc6c?UV4`t`%QICv22FP#yuo(>lfUMp5!yR~(tRn)|Lu_WfjE^iR-4TLD!rMD2773gNZ9?}(JG*s_#S6M!(MOkO+;o)~PANQ3*#6V5Ce`z!+uK_3Zx`%l%n&Ak6Tu4lk`M84^q3E*)#2bCu>l*zwjU{UsCoV?6CJSSnIWq?KA<VJ(hj<YQxsL%GEac9);uib2;1c1l-$kHgTne7cwGGf^A+DeV3S&t;niYP6XSd>1ZeO_YAkb<dlINK2lja*aC`~7-Vj^G3iZn{(iEr(IspL)-mf4GF`$OXS$@{A@Fa>ny4}8J1%<skU|twp|7?FrprL9qIn+TUBHV|*U^(+De>CV%bXD{tlP$mm=mua~-1+g}6~x`nJVBK&7b`Ra)^bMQY>|OK?vL>j@}|cYCdP0<5RlCl6h}_Q?1)XPFEnqzM-F)oAzz}|fPL#kk3Egzxdd8N?i2sv+H~`$i!qCruoXTOGSH4?_Ut2TN3g5g^Mp1?=mT@l=EAVy{P{+Ksn2I<e#niw7)cY05Up(LzT7BP!sUNQq5TksFx$?2d=4$hK8lCEB)n)!gR-v)sN_9Zm4NVY0~HO4fp$qc-S_7qepa+V4oN@`z>;<HTCR6vXX)uQRJ_k3MHrVq;Ixp{s8CwoSJTlP+7LwCP^~<$aL{$afbw;q!LmN-8MQYVUO@}|`qF8eA_0*X^5Xf|wt=RQ(W^sXdT8A<2>`bj9Y2h~+;9EH`a8t5U*FkhZwQYCrGU(aA3GKJMwZJCmeiYRd)*B-oIk&oQfXXMp69=}^Qp~7?u}MokGSL6Q9p^t4S9%x2Vf;5M2=LOw|*CsGkmF^qPo^%5uNzfu3F@k#_Lor8d7L*c0o~wGrAzWwv!&G4Zv3G9RfOsS;7QI6vj>bdqRX`4Y#M%P2J*|93zJ0&Zf+&(e<oC7Y%8Zj+u~o>#LJkFWS3EY<HJ#aS(R~ufQ^}`)Z<Imm|=g`GR)r%B0R>0>8{eaRi6Rcmb(&Wc8|UP>_tMNay{X8}-qpD2?^FJ#?FQ&;=ClXqK-#TS;+^XW`|(3^a+QBNAL^oe-w{W@K$6y1koASzxs`Sca$`s;OZotX@v7Hmh&3(Vs2!2z<|atNkCgUuftRi{MqiR*Ee65fFV4a%!Z0yJVyf%#~2E{Qy?Q!;-G$t!hJ`iq!BR?7tB<jK}5oL~t}D`*zedEL5VxyaoV<$wf0LybLj-wH@EN?&|mBo$dX%vxNDtd%fZ$6Mf}yr?D&iI>0?uyA)1(AgyLP<;24A4v_2c9hP2nat`!!lBPM&7^@VuTy3`7FkHM->bN$7lrgBV7Le#57xwf&zZm|~1$4&z#rzzYQbg~M-${R$gLEkemfCYl%Di$4lo;0VIT;|PJd?yh@f4Cvl7AC^HajJ3um@kB@M}R<4Q#s67*QTC*cTaWCbiYd@R)HJSdajog2-q0zI$Qxapr(qe=L^5_z>hq#x`5KC;}dMo2pGxWM0Vn2gzA?ePk>O-wgh*I)6o^$$#Whim7@Bkx&ZKpB9V00=&oU-IHQe84V-~9?wcLnOB|mgv7*!lCB4pcaGChOr04jq5jw5n&<CSvhC`2u|Gw&vQ%VfV3ZB{_&-&@`55?I{zg?vbNmBQJaPo8Ab*!U78n5v82X0d?8gfuknhm1`;t!VFYz<%C%r@1ti36x8-1Z<(6liy!*(HBOIbjlu8VFK31>mxC#=Ga)-(lkO>l_cWP$<E;z))$0eb|mCH2FTdSuCgb0QM7kHBF;*h&t{t8B@NHg?qkn{9e50w`3vjks^-XOWmck9h3ciVWG>%^${45m{JDBs2qq86n$oBMFhbK~tgmjR#dV`7H0Qc}`Ze(^1?C$;|1pIleziy;tSlqXs|#i%!4_jP9qg00E>A)bs%WchqRXvBYQl0ssI200dcD')));BOT_SCHED={'f':tuple((tuple(((int(r),bool(s))for r,s in n))for n in _SCHED_RAW['bot']['f'])),'g':tuple((tuple(((int(r),bool(s))for r,s in n))for n in _SCHED_RAW['bot']['g']))};PLAN_SCHED=tuple((tuple(((int(r),bool(s))for r,s in n))for n in _SCHED_RAW['plan']))
def det_fano_cap(mu,u_tot):
	m=max(0.0,float(mu));return min(u_tot,max(1,math.ceil(m+max(4000.0,2000.0*math.sqrt(2.0*m)))))
def cantelli_fano2_prob(mu,cap,u_tot):
	if cap>=u_tot or mu<=0.0:
		return 0.0
	d=cap-mu;return 2.0*mu/(2.0*mu+d*d)
def eval_single_rung(rv,use_sieve,is_fallback,s_lo,s_hi,side,A_,B0,m,o,jb,ctx):
	a,H,BS,U=(ctx['DESC'],ctx['AD'],ctx['BS'],ctx['U']);R,C,S,En,t=(ctx['Ay'],ctx['A2'],ctx['BP'],ctx['En'],ctx['r']);T,Aa,D=(ctx['AU'],ctx['Aa'],ctx['Ax']);J,k,BQ,AA,v,V=(ctx['J'],ctx['l'],ctx['BQ'],ctx['AA'],ctx['bskip'],ctx['Ab']);D9,w=(ctx['D9'],ctx['DC']);b=U[rv];K=math.log2(b);A=(s_hi+K)/12.0;L=(s_lo+K)/12.0;q=float(A_);Y=(q-jb)/a.c if q>jb else 0.0;M=jb+B0*Y if q>jb else jb;N=m*M+o*q+a.A3
	if m==0 and o==0:
		E=0
	else:
		E=math.ceil(m*(Fraction(int(jb))+(Fraction(B0*(A_-int(jb)),a.c)if q>jb else 0))+o*A_)
	B=O=P=0.0
	for(I,ex,ey),(ez,e_)in zip(a.QBINS,a.QBINS_LO):
		f0=a.DF*A+ex-(s_lo if side=='f' else 0.0);f1=12.0*A+a.LOG2U6+ey-(s_lo if side=='g' else 0.0);B+=I*R(f0,jb,q,B0,m,o,a.c,a.AZ)*R(f1,jb,q,B0,m,o,a.c,a.ALPHA_G);W=a.DF*L+ez-(s_hi if side=='f' else 0.0);X=12.0*L+a.LOG2U6+e_-(s_hi if side=='g' else 0.0);O+=a.DAG_SURV_X*I*C(W,jb,N)*C(X,jb,N);P+=a.DAG_SURV_X*I*C(W,jb,E)*C(X,jb,E)
	n=a.DF*A+D9-(s_lo if side=='f' else 0.0);p=12.0*A+a.LOG2U6+w-(s_lo if side=='g' else 0.0);Z=1.0-(1.0-a.t)*((n+p)/20.0+2.0*(m+o));f3=t(math.ceil(4.0*n/J),BQ,0.0,300,k)+t(math.ceil(4.0*p/J),AA,v,300,k);i=b*B*a.C6*Z*max(0.0,1.0-f3);dh=T(jb,n,a.t);di=T(jb,p,a.t);fa=2.0*a.BL*(math.ceil(max(n,p)/64.0)*5.0+10.0);Q=fa+2.0*(Aa(jb,M,E,a.t)+(m+o)*a.PRIME)+dh+di;e=min(b,b*(P+B));f=det_fano_cap(e,b)if is_fallback else e;r=cantelli_fano2_prob(e,f,b)if is_fallback else 0.0
	if not use_sieve:
		x=a.NORMS+a.TDIV+D(jb,n,b)+D(jb,p,b)+a.IDEAL;F=a.BK+b*x+f*Q+2.0**40;G=i*V;return(F,G,r,'ecm',n,p)
	d=a.SIEVE_HIT;g=d*SH_FALLBACK_MULT if is_fallback else d;s=g-d;y=SIGMA_B2_SQ/(SIGMA_B2_SQ+s*s)if is_fallback else 0.0
	if a.DESC_B1_6D6D_ON:
		l=BS.desc_b1_6d6d_cost(rv,jb,b,g,a.SCAN,a.ZERO,a.BOUND_CELL_Q2_ON,a.Cy,H.C_LIST_B1,H.C_B1C_ROW,H.C_HIT_LO,a.DA)[0]
	else:
		l=2.0*math.log(jb/8.0)*g+a.SCAN+a.ZERO+(0.21875+148.0/(0.7087*rv)if a.BOUND_CELL_Q2_ON else a.Cy)
	dk=b*l+2.0*2.0**a.DA(jb)*a.PAIR_SETUP;h=min(b,b*(O+B));c=det_fano_cap(h,b)if is_fallback else h;z=cantelli_fano2_prob(h,c,b)+y if is_fallback else 0.0;u=a.NORMS+a.TDIV+D(jb,n,c)+D(jb,p,c)+a.IDEAL;F=a.BK+dk+c*u+f*Q+2.0**40
	if abs(jb-J)<1e-09:
		j=En(n,p,q,B0,m,o,a.A3)
	else:
		j=max(0.0,1.0-S('f',math.ceil(n),jb,0,0,0,a.AZ,a.A3,jb)-S('g',math.ceil(p),jb,0,0,0,a.ALPHA_G,a.A3,jb))*V
	G=i*j;return(F,G,r+z,'sieve',n,p)
def eval_telescoping_rungs(rungs,s_lo,s_hi,side,A_,B0,m,o,jb,ctx):
	a=ctx['DESC'];c=len(rungs)
	if c==1:
		s,t=rungs[0];z,u,_,l,v,w=eval_single_rung(s,t,False,s_lo,s_hi,side,A_,B0,m,o,jb,ctx);x=max(a.C5,(1.0+a.BJ*u/a.AY)**(-a.AY))if u>0.0 else 1.0;return(z,x,u,s,l,v,w)
	y,r,_,_,_,_=eval_single_rung(rungs[0][0],rungs[0][1],False,s_lo,s_hi,side,A_,B0,m,o,jb,ctx);b=max(a.C5,(1.0+a.BJ*r/a.AY)**(-a.AY))if r>0.0 else 1.0;e=y;g=h=i=j=0.0;k,f=(rungs[-1][0],'sieve')
	for q in range(1,c):
		s,t=rungs[q];A,n,p,l,v,w=eval_single_rung(s,t,True,s_lo,s_hi,side,A_,B0,m,o,jb,ctx);e+=b*A;d=max(a.C5,(1.0+a.BJ*n/a.AY)**(-a.AY))if n>0.0 else 1.0;b=min(1.0,d+p)
		if q==c-1:
			g,h,k,f,i,j=(n,b,s,l,v,w)
	return(e,h,g,k,f,i,j)
def run_telescoping_dag(ctx):
	h,Ee,O,J,i=(ctx['DESC'],ctx['Ee'],ctx['O'],ctx['J'],ctx['l']);BQ,AA,l,u=(ctx['BQ'],ctx['AA'],ctx['bskip'],ctx['r']);n={'f':[],'g':[]};Q,R,S,T,U,V,W=({},{},{},{},{},{},{});G={};H,I=(1e+99,0.0)
	for a in('f','g'):
		for v,b in enumerate(BOT_SCHED[a]):
			B,C=(i+v,i+v+1);ad,bt=(B/10.0,C/10.0);dy,F,P,E,cf,_,_=eval_telescoping_rungs(b,ad,bt,a,O,0,0,0,O,ctx);n[a].append((B,C,E,F,dy,P));H=min(H,P);I=max(I,F);G[(ad,bt),a]=dict(how=cf,R=E,rungs=len(b),mu=P,p0=F,phi_dag=F,c_det=1.0,W_log2=math.log2(dy/h.AI))
		Q[a]=T[a]=n[a][-1][3];R[a]=U[a]=n[a][-1][4];S[a]=V[a]=min((x[5]for x in n[a]));W[a]=1.0
	def cg_fn(u4,um,bs,sd):
		X=Y=Z=0.0
		for B,C,_,K,L,_ in n[sd]:
			M=u(u4,um,bs,B,C);X+=M*L;Y+=M*K;Z+=M
		return(X,Y,Z)
	c,p,q,r=({'f':[],'g':[]},{'f':[],'g':[]},{'f':[],'g':[]},{'f':[],'g':[]});C8,DD,DE=({},{},{})
	g=lambda arr,xs,lim:arr[bisect_left(xs,lim-1e-09)-1]if bisect_left(xs,lim-1e-09)else 0.0
	for j,(s,BY,a,D,B0,m,o,_,_)in enumerate(Ee):
		assert D<=s and(D<s or(m==0 and o==0));b=PLAN_SCHED[j];fb,do,b1,E,cm,ae,af=eval_telescoping_rungs(b,s,BY,a,D,B0,m,o,J,ctx);k=float(D);ew=(k-J)/h.c if k>J else 0.0;t=J+B0*ew if k>J else J;f4,f5,f6=cg_fn(math.ceil(4.0*ae/J),BQ,0.0,'f');f7,f8,f9=cg_fn(math.ceil(4.0*af/J),AA,l,'g');fc=m*(g(q['f'],c['f'],t)+g(q['g'],c['g'],t))+o*(g(q['f'],c['f'],k)+g(q['g'],c['g'],k))+f5+f8;w=do+fc;y=fb+m*(g(p['f'],c['f'],t)+g(p['g'],c['g'],t))+o*(g(p['f'],c['f'],k)+g(p['g'],c['g'],k))+f4+f7;z=1.0+m*(g(r['f'],c['f'],t)+g(r['g'],c['g'],t))+o*(g(r['f'],c['f'],k)+g(r['g'],c['g'],k))+f6+f9;A=(s,BY);C8[A,a]=y;DD[A,a]=w;DE[A,a]=z;G[A,a]=dict(how=cm,R=E,rungs=len(b),mu=b1,p0=do,phi_dag=w,c_det=z,W_log2=math.log2(y/h.AI));N,d,e,f=(c[a],p[a],q[a],r[a]);assert not N or s>=N[-1];N.append(s);d.append(y if not d or y>d[-1]else d[-1]);e.append(w if not e or w>e[-1]else e[-1]);f.append(z if not f or z>f[-1]else f[-1])
	return dict(AB=n,CA=H,CB=I,DG=Q,DH=R,Eq=S,BR=T,DI=U,C9=V,DJ=W,CG=cg_fn,BX=c,DZ=p,Da=q,Db=r,C8=C8,DD=DD,DE=DE,Ac=G)
def extend_ecm_targets(M_set,A0,B4,B2,B3,ct_cut,bot_on):
	from math import ceil,log2
	f=48.0;g=6.0*log2(4965661367192848881)
	for c,(s,k,a,_,_,_,_,_,_)in enumerate(A0['plan59']):
		for e,_ in PLAN_SCHED[c]:
			h=(k+log2(B4[e]))/12.0;M_set.add((59.0,ceil(f*h+B2-(s if a=='f' else 0.0))));M_set.add((59.0,ceil(12.0*h+g+B3-(s if a=='g' else 0.0))))
	if bot_on:
		b=int(round(10.0*ct_cut))
		for a in('f','g'):
			for c,d in enumerate(BOT_SCHED[a]):
				i,l=((b+c)/10.0,(b+c+1)/10.0)
				for e,_ in d:
					j=(l+log2(B4[e]))/12.0;M_set.add((ct_cut,ceil(f*j+B2-(i if a=='f' else 0.0))));M_set.add((ct_cut,ceil(12.0*j+g+B3-(i if a=='g' else 0.0))))
def verify_cells_theta(desc_data,rmax=117):
	B=rmax;A=B*B;J=[0]*(A+1);F=0
	while F*F<=A:
		J[F*F]+=1 if F==0 else 2;F+=1
	R=[i for i,v in enumerate(J)if v];K=[0]*(A+1)
	for G in R:
		for g in R:
			if G+g>A:
				break
			K[G+g]+=J[G]*J[g]
	def S_mul(a,b):
		f=lambda arr:int.from_bytes(b''.join((x.to_bytes(5,'little')for x in arr)),'little')
		h=(f(a)*f(b)&(1<<40*(A+1))-1).to_bytes(5*(A+1),'little');return[int.from_bytes(h[5*i:5*i+5],'little')for i in range(A+1)]
	T=S_mul(S_mul(K,K),K);N=[0]*(A+1);u=0
	for G in range(A+1):
		u+=T[G];N[G]=u
	O={r:(math.sumprod(T[:r*r+1],N[r*r::-1])-1)//2 for r in range(2,B+1)};H={int(k):v for k,v in desc_data['cells'].items()};E=sorted((k for k in H if 2<=k<=B));V=all((H[k]==O[k]for k in E));c={l for e in list(PLAN_SCHED)+list(BOT_SCHED['f'])+list(BOT_SCHED['g'])for l,_ in e};I=sorted({j[7]for j in desc_data['plan59']}|c);X=all((type(k)is int and k in H and(2<=k<=B)for k in I));Y=dict(H);Y[E[len(E)//2]]+=1;Z=not all((Y[k]==O[k]for k in E));d=all((N[r*r]<=math.pi**3/6.0*(r+math.sqrt(6.0)/2.0)**6 for r in range(2,B+1)));return dict(ok=V and X and Z and d and(len(E)>=len(I)),na6_gauss_ub_ok=d,keys_checked=len(E),rmax=B,largest_key_checked=E[-1],all_keys_exact=V,plan_rows=len(desc_data['plan59']),plan_radii=len(I),plan_radius_min=I[0],plan_radius_max=I[-1],plan_radii_all_checked_keys=X,control_off_by_one_detected=Z,unchecked_keys_above_rmax=[k for k in sorted(H)if k>B],cells4=H[4],cells4_theta=O[4])
def verify_telescoping_schedule(M_mod,DESC_mod):
	import random,v20_lat_b2 as V2,exact_levels as EL
	I=M_mod.load_data();N=I['descent']['plan59'];E={int(k):v for k,v in I['descent']['cells'].items()};y=len(PLAN_SCHED)==len(N)==944 and len(BOT_SCHED['f'])==46 and(len(BOT_SCHED['g'])==46);h=True;m=True;A=0
	for B in list(PLAN_SCHED)+list(BOT_SCHED['f'])+list(BOT_SCHED['g']):
		A=max(A,len(B))
		if not 1<=len(B)<=4:
			h=False
		G=1
		for O,sv in B:
			if O<=G or O>104 or O not in E:
				h=False
			if sv and O<35:
				m=False
			G=O
	wt=M_mod.load_witnesses();G6=M_mod.build_exact_int_geom(I['t4_geom'])[0];I6=[[int(i==j)for j in range(6)]for i in range(6)];A4=((9,32),(5,16),(3,8),(7,16),(1,2),(19,32),(11,16),(3,4),(4,5),(27,32),(7,8),(9,10),(23,25));S=V2.FP_CL;VD=[math.pi**(d/2.0)/math.gamma(d/2.0+1.0)for d in range(13)];T=random.Random(20261218)
	def hv(q,s,r):
		i3=pow(3,-1,q);u=[1]
		for _ in range(5):
			u.append(u[-1]*s%q)
		z=[sum((M_mod.ZK_NUM[b][a]*u[a]for a in range(6)))*i3%q for b in range(6)];return z+[-r*a%q for a in z]
	l=[]
	for _,qs,ss,rs in wt['special_q']:
		F=M_mod.b62d(qs)
		if F.bit_length()<=175:
			U=hv(F,M_mod.b62d(ss),M_mod.b62d(rs));i0=pow(U[0],-1,F);hq=F>>1;Bm=[[F if x==0 else 0 for x in range(12)]]+[[-U[i]*i0%F-(F if-U[i]*i0%F>hq else 0)if x==0 else int(x==i)for x in range(12)]for i in range(1,12)];l.append((F,DESC_mod.bareiss_lll_12d(Bm,G6,1,1,False,11,40,((9,10),))))
	def _rt(pl,p):
		L=M_mod._ppowmod([0,1],p,pl,p)
		if len(L)<2:
			L+=[0]*(2-len(L))
		L[1]=(L[1]-1)%p;Y=M_mod._pgcd(L,pl,p);return M_mod._roots_mod(Y,p)if len(Y)>1 else[]
	def _ir_first(p,sd):
		ev,sm=(V2._eval_poly,V2._sqrt_mod)
		for s in V2.Y(p):
			if sd=='g':
				S0=-((M_mod.U_BN254+1)*ev(M_mod.W_COEFFS,s,p)+2)%p
				if S0:
					P=sm(pow(S0,-1,p),p)
					if P>0:
						return(s,P)
			else:
				for tv in _rt([ev(M_mod.F_REC_COEFFS[d],s,p)for d in(0,2,4,6,8)],p):
					P=sm(tv,p)
					if P>0:
						return(s,P)
		return None
	import fd_bounds as FD
	C=68;D=E[C];_,Z,_,_,_=FD.desc_b1_6d6d_cost(C,59.0,D,DESC_mod.SIEVE_HIT,DESC_mod.SCAN,DESC_mod.ZERO,DESC_mod.BOUND_CELL_Q2_ON,24.0,M_mod.C_LIST_B1,M_mod.C_B1C_ROW,M_mod.C_HIT_LO,DESC_mod.DA);Wt=math.log(59.0/Z);g=[];f=0
	for K in range(Z+1,60):
		J='f' if K%2==0 else 'g'
		while True:
			p=T.randrange(1<<K-1,1<<K)|1
			if not M_mod._isp(p):
				continue
			sr=_ir_first(p,J)
			if sr is not None:
				Q,X=sr
				if V2._eval_poly(M_mod.H_COEFFS,Q,p)!=0:
					f+=1
				g.append((K,math.log(K/(K-1.0))/Wt,p,hv(p,Q,X)));break
	e=[];n=f==0
	for F,Bq in l:
		gs=0.0
		for _,wb,p,hp in g:
			if math.gcd(F,p)!=1:
				n=False;continue
			V=[math.sumprod(Bq[x],hp)%p for x in range(12)];H=next((x for x in range(12)if V[x]),-1)
			if H<0:
				n=False;continue
			ip=pow(V[H],-1,p);h2=p>>1;M=[]
			for x in range(12):
				R=[0]*12
				if x==H:
					R[H]=p
				else:
					R[x]=1;v=-V[x]*ip%p;R[H]=v-p if v>h2 else v
				M.append(R)
			if H:
				M[0],M[H]=(M[H],M[0])
			Br=DESC_mod.bareiss_lll_12d(M,I6,1,1,False,9,32,A4[1:]);Bd,_=EL.K([[math.sumprod(Br[i],Br[x])for x in range(12)]for i in range(12)]);W=[0.5*VD[d]*C**d*math.sqrt(Bd[12-d])/p for d in range(13)];gv=9.0+(S[11]+sum((S[c]*(W[11-c]+2.0*W[10-c])for c in range(10)))+S[10]*(W[1]+2.0))/(D/p);gs+=wb*max(0.0,gv-10500000.0/(D/p))
		e.append(gs)
	o=sum(e)/len(e);t=sum(((x-o)**2 for x in e))/(len(e)-1);w=max(e);ok=y and h and m and n and(len(l)==20)and(w<=DESC_mod.SIEVE_HIT)and(t<=SIGMA_B2_SQ);return dict(ok=ok,nodes_total=len(PLAN_SCHED)+len(BOT_SCHED['f'])+len(BOT_SCHED['g']),max_rungs=A,strict_nested_radii_ok=h,all_sieve_rungs_ge_35_ok=m,sq_bases_checked=len(l),mertens_bins_checked=len(g),ideal_root_errs=f,gl12_pullback_invertible_ok=n,inter_basis_mean_ir=round(o,4),inter_basis_max_ir=round(w,4),inter_basis_var=round(t,6),sigma_b2_sq_cap=SIGMA_B2_SQ,sh_fallback_mult=SH_FALLBACK_MULT)
