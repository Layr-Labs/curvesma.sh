"""Stage-4 v7: 2-tier K=32 NB-1 optional-stopping backtracking & per-node Js<=59 cutoff."""
import base64 as _b64,zlib as _zl
from bisect import bisect_left as _bl
from fractions import Fraction as F
from functools import lru_cache as _lc
from math import ceil as _ce,factorial as _fa,floor as _fl,log as _lg,log1p as _l1,log2 as _l2

STEP=.5
_PB='c-p0w;fkX$6opHF%)H3#Zg-e1MM4PCl~P2c>|@LW?IW*E%<Xqgw00H_5<jokG@jJ+X7=ApIzZ}@h0Ok&ooasA{kxeo-DqzTDEb+B(1*F{y>$9v?*q}VG??+I;|86eA{<pgv(qS}$J=FtWI(xebZN}f75N~SjzU)C+%#x{#?vMFq#}H%Myu7Z)mq}~I%~B!j=ChVhJLu9Y&>;ldgDj!kR|`zJ!2*rqv{Pv^nmnVYHrPR7oC%v)0CW<+j3^n3ayI%G}=Y<CoPoM(~xn{LcYXDFR_0c+&EoAy|SFWTi0j&=I44xj|rUdNTQUZ?7qwemUvs@A_pyTn>3C+BrtMUl3ytBn<e#4I_7<vbakejb8Tm*^4oc1TjGu8&6B)c<?WMd()+Td_vo=oGcL>f6!*{bnNLI}T{8OZSa7akUN2LnKb_|8k#E_@XFN8cd&L{YKFvZOpH0s%+_*lUVxM)+eZ(EH)Zef6_nZ6sNAp~n>UxKz&F;7HCOi5xdH(6;2D92-4u&+Eo1~+D%2-_0yHijsI|L&2v7ib!j^o!*_EPW8_3n)s*g}lN;LO7ZBwOZT$+z!14>P+m05i}s4>Kw-4<FtAo6ep$;%=Jdjax!+^IUPy1L31gZUY?UbOO15optc=h?Gnh@*S_8%EL9j<IDpLgv`VI&N6t+xYs;pKV}%_L+0TNICF0#T@ZN(F_ZKV^YDx}nh!zD!{cdR@1pn{BN>92hld0smppu}cOsRU@l9bKCTAZ0jc+J@!g}Uma^~S#e-SzJ@Qh0yK8Kxqj?aY^+r&pP0H48`hcDyLPh!3$r#~OocjF%meAopN<ue}NCi}}v?{yz?=HZ;j=sV+*hXoEg11SF>4=avvmGk(H=r`ptXo>S%!1ZJv=x~X7Rf;>!)%rsn*9YGhwf<0_)kkgQvYy<(%)?wyzwlm~CwaTd`M!j=;1OPR9_Bi;UKY96yic&pc)!Z~=Q({s&V0-DXCCJI<n`hQc|^|Txx=IRIPJF~-C{F-#XKV)aLFzER?=PW&*ss5*82?0ocoCD=@vLsXkPD2`$GEAw|Spywmt)HVg6(vK9~Pv{;RwJ{G;>m74Mhx;rxrgx5%&f-^k|^%MNKT^vUp5*nP*aqhG`LB~+e1_ghqP@OM|GL6nTEq!Uza(-95-UowsAdHF|bf@JVzwLvn-PyYcjG``{'
_PC=None
def load_plan_v7():
	global _PC
	if _PC is None:
		r=_zl.decompress(_b64.b85decode(_PB));assert len(r)==6078;o=0
		def _rd(n,bt=0):
			nonlocal o;u=[]
			for _ in range(n):a,b,c=r[o],r[o+1],r[o+2];o+=3;u.append((a,(b+400)/10. if bt else float(b),c))
			return tuple(u)
		_PC=dict(int_cfg=_rd(944),root_cfg=_rd(944),bot_int_f=_rd(46,1),bot_int_g=_rd(46,1),bot_root_g=_rd(46,1))
	return _PC

def node_combine_k(Wb,mu,pr,Wc,cc,AE,AF,Kb,C5):
	nh=int(AE//48.)+int(AF//48.)+2;er=(Kb-1)*nh*nh*(2.**-48)if Kb>1 else 0.;pe=min(1.,pr+er);s=1.-pe
	if mu<=0. or s<=0.:return 1.,Wb+Wc,1.+cc,er,1.
	mt=.5*mu
	if Kb<=1:return min(1.,max(C5,1./(1.+mt))+pr),Wb+Wc,1.+cc,0.,1.
	rf=(mt/(1.+mt))*pe;phi=min(1.,C5+(1.-C5)*(1.+s*mt*(rf**Kb))/(1.+s*mt));et=(1.-pe**Kb)/s
	return phi,Wb+et*Wc,1.+et*cc,er,et

def _m3(b,cv,J=59.,cm=96):
	Ts=1./1024.;L=len(b)
	@_lc(None)
	def D8(Js,n,iA,kG,mm,om,md,st=STEP):
		xA=J+iA*(n-J)/cm if n>J else J;nb=max(0,int(round((n-Js)/st)));ng=max(0,int(round((J-Js)/st)))
		nl=max(ng,int(_fl((xA-Js)/st+1e-12)));nh=max(ng,int(_ce((xA-Js)/st-1e-12)));ae,bs=(nl,nh)if md=='lo'else(nh,nl);m1=max(1,nb)
		Kg=[_l1(st/(Js+a*st))if a<ng else 0. for a in range(m1)];Ka=[_l1(st/(Js+a*st))if ng<=a<ae else 0. for a in range(m1)];Kb=[_l1(st/(Js+a*st))if bs<=a<nb else 0. for a in range(m1)]
		EG=[[1.]];EA=[[1.]]
		for k in range(1,kG+1):EG.append([x/k for x in cv(EG[-1],Kg)])
		for k in range(1,mm+1):EA.append([x/k for x in cv(EA[-1],Ka)])
		o=[]
		for g in range(kG+1):
			for a in range(mm+1):
				p=EG[g]if a==0 else(EA[a]if g==0 else cv(EG[g],EA[a]));o.append((g+a,p))
				if om:o.append((g+a+1,cv(p,Kb)))
		return tuple((X,tuple((q,v)for q,v in enumerate(p)if v>0.))for X,p in o)
	@_lc(None)
	def Ay(m,Js,n,iA,kG,kA,kB,al,st=STEP):
		m=_ce(m)
		if n<=Js:u=(m+al)/Js;ix=_ce(u/Ts);return 1. if u<=1. else(b[ix]if ix<L else 0.)
		rs=0.;iv=1./(Js*Ts);sj=st*iv
		for X,qvs in D8(Js,n,iA,kG,kA,kB,'lo',st):
			ql=_fl((m-X*(Js+st))/st)
			if ql<0:continue
			F_=(m-X*Js+al)*iv
			for q,v in qvs:
				if q>ql:break
				z=F_-q*sj
				if z<=0.:rs+=v
				elif(ix:=_ce(z))<L:rs+=v*b[ix]
		return min(1.,rs)
	@_lc(None)
	def El(m,Js,n,iA,kG,kA,kB,al,st=STEP):
		m=_fl(m)
		if n<=Js:u=(m+al)/Js;ix=_fl(u/Ts);return 1. if u<=1. else(b[ix]if ix+1<L else 1./_fa(_fl(u)))
		rs=0.;iv=1./(Js*Ts);sj=st*iv
		for X,qvs in D8(Js,n,iA,kG,kA,kB,'hi',st):
			R_=m-X*Js
			if R_<0:continue
			ql=int(R_/st);F_=(R_-X*st+al)*iv
			for q,v in qvs:
				if q>ql:break
				z=F_-q*sj
				if z<=1024.:rs+=v
				else:ix=int(z);rs+=v*(b[ix]if ix+1<L else 1./_fa(int(z*Ts)))
		return min(1.,rs)
	return D8,Ay,El

def eval_dag_v7(D,M,BS,Ee,U,C7,D5,b,J,cm,DF,AZ,AG,A3,C6,te,L6,QB,QL,D9,DC,CT,lc,Ab,BQ,AA,A8,AI,Ao,Eo,Bo,A2,ro,AU,Aa,Ax,AM):
	Kb=int(D.BACKTRACK_K);uj=bool(D.PER_NODE_JS_ON);pl=load_plan_v7();D8,_ay,_el=_m3(b,D._conv,J,cm)
	Ay=lambda m,Js,n,iA,kG,kA,kB,al:Ao(m,J,n,iA,kA,kB,cm,al)if Js>=J and kG==0 else _ay(m,Js,n,iA,kG,kA,kB,al)
	El=lambda m,Js,n,iA,kG,kA,kB,al:Eo(m,J,n,iA,kA,kB,cm,al)if Js>=J and kG==0 else _el(m,Js,n,iA,kG,kA,kB,al)
	@_lc(None)
	def BP3(sd,m,Js,n,iA,kG,kA,kB,al,sl):
		if Js>=J and kG==0:return Bo(sd,m,n,iA,kA,kB,al,sl,J)
		d_=_fl((sl-1.-m/128.)*4);F_,H_,I_,_=C7[sd];c_=lambda xg:El(max(m-xg,1.),Js,n,iA,kG,kA,kB,al)if m-xg>1. else 1.
		dn=Ay(m,Js,n,iA,kG,kA,kB,al)*F_;return(sum(H_[max(0,d_-328):])*c_(128.)+sum(vv*c_(64.*aa)for aa,vv in enumerate(I_,2)))/dn if dn>0. else 1.
	_b1=lambda R,Js:BS.desc_b1_6d6d_cost(R,Js,U[R],D.SIEVE_HIT,D.SCAN,D.ZERO,D.BOUND_CELL_Q2_ON,24.,M.C_LIST_B1,M.C_B1C_ROW,M.C_HIT_LO,D.DA)[0]if D.DESC_B1_6D6D_ON else 2.*_lg(Js/8.)*D.SIEVE_HIT+D.SCAN+D.ZERO+(.21875+148./(.7087*R)if D.BOUND_CELL_Q2_ON else 24.)
	def _eb(sd,sp):
		o=[];isf=sd=='f'
		for dk,dl,R,Jc,kc in sp:
			ad,bt=dk/10.,dl/10.;Js=Jc if uj else CT;kG=kc if uj else 0;DM=_l2(U[R]);BU=(bt+DM)/12.;DN=(ad+DM)/12.;CI=kG*CT+A3;CJ=_ce(kG*CT);Az=CD=DO=0.
			for(CE,Es,Et),(Eu,Ev)in zip(QB,QL):
				F0=DF*BU+Es-(ad if isf else 0.);F1=12.*BU+L6+Et-(0. if isf else ad)
				Az+=CE*(Ao(F0,CT,CT,0,0,0,cm,AZ)*Ao(F1,CT,CT,0,0,0,cm,AG)if Js>=CT else Ao(F0,Js,CT,cm,kG,0,cm,AZ)*Ao(F1,Js,CT,cm,kG,0,cm,AG))
				DP=DF*DN+Eu-(bt if isf else 0.);DQ=12.*DN+L6+Ev-(0. if isf else bt)
				CD+=D.DAG_SURV_X*CE*A2(DP,Js,CI)*A2(DQ,Js,CI);DO+=D.DAG_SURV_X*CE*A2(DP,Js,CJ)*A2(DQ,Js,CJ)
			Ae=DF*BU+D9-(ad if isf else 0.);Af=12.*BU+L6+DC-(0. if isf else ad)
			AC=U[R]*Az*C6*(1.-(1.-te)*((Ae+Af)/20.+2*kG))*max(0.,1.-ro(_ce(4.*Ae/J),BQ,0.,300,lc)-ro(_ce(4.*Af/J),AA,A8,300,lc))
			DR=AU(Js,Ae,te);DS=AU(Js,Af,te);DT=D.NORMS+D.TDIV+DR+DS+2.*(Aa(Js,CT if kG else Js,CI,te)+kG*D.PRIME)+D.IDEAL;DU=U[R]*_b1(R,Js)+2.*(2.**D.DA(Js))*D.PAIR_SETUP
			if U[R]*DT<DU+U[R]*(CD+Az)*DT:hw='ecm';AC*=Ab;BV=U[R]
			else:hw='sieve';AC*=(max(0.,1.-Bo('f',_ce(Ae),CT,0,0,0,AZ,A3,CT)-Bo('g',_ce(Af),CT,0,0,0,AG,A3,CT))if Js>=CT else max(0.,1.-Bo('f',_ce(Ae),CT,cm,kG,0,AZ,A3,Js)-Bo('g',_ce(Af),CT,cm,kG,0,AG,A3,Js)))*Ab;BV=U[R]*(CD+Az)
			DV=D.NORMS+D.TDIV+Ax(Js,Ae,BV)+Ax(Js,Af,BV)+D.IDEAL;DW=2.*D.BL*(_ce(max(Ae,Af)/64.)*5.+10.)+2.*(Aa(Js,CT if kG else Js,CJ,te)+kG*D.PRIME)+DR+DS
			DX=min(U[R],U[R]*(DO+Az));DY=(D.BK+U[R]*DV+DX*DW if hw=='ecm'else D.BK+DU+BV*DV+DX*DW)+(1<<40)
			o.append((dk,dl,R,max(D.C5,(1.+D.BJ*AC/D.AY)**(-D.AY))if AC>0. else 1.,DY,AC,Js,kG,hw))
		return o
	if D.BOT_SUBBINS_ON:
		_mk=lambda a:[(lc+i,lc+i+1,*x)for i,x in enumerate(a)]
		bf=_eb('f',_mk(pl['bot_int_f']if Kb>1 else[(r,CT,0)for r in BS.BOT_R_F]))
		bg=_eb('g',_mk(pl['bot_int_g']if Kb>1 else[(r,CT,0)for r in BS.BOT_R_G]))
		bgr=_eb('g',_mk(pl['bot_root_g']if Kb>1 else[(r,CT,0)for r in BS.BOT_R_G]))
	else:
		sp=[(lc,590,D.BOT_R,CT,0)];bf=_eb('f',sp);bg=_eb('g',sp);bgr=bg
	bi={'f':bf,'g':bg};br={'f':bf,'g':bgr}
	def CG(tb,u4,um,bs,sd):
		Fw=Gp=Hc=0.
		for rw in tb[sd]:c_=ro(u4,um,bs,rw[0],rw[1]);Fw+=c_*rw[4];Gp+=c_*rw[3];Hc+=c_
		return Fw,Gp,Hc
	def _e1(lo,hi,sd,ni,iA,m,o,R,Js,kG):
		i=float(ni);Dc=_l2(U[R]);BZ=(hi+Dc)/12.;Dd=(lo+Dc)/12.;x_=J+iA*(i-J)/cm if i>J else J;isf=sd=='f'
		CI=kG*J+m*x_+o*i+A3;CJ=_ce(kG*J+m*(F(int(J))+(F(iA*(ni-int(J)),cm)if i>J else 0))+o*ni);A4=CK=De=0.
		for(CL,Ex,Ey),(Ez,E_)in zip(QB,QL):
			A4+=CL*Ay(DF*BZ+Ex-(lo if isf else 0.),Js,i,iA,kG,m,o,AZ)*Ay(12.*BZ+L6+Ey-(0. if isf else lo),Js,i,iA,kG,m,o,AG)
			Df=DF*Dd+Ez-(hi if isf else 0.);Dg=12.*Dd+L6+E_-(0. if isf else hi)
			CK+=D.DAG_SURV_X*CL*A2(Df,Js,CI)*A2(Dg,Js,CI);De+=D.DAG_SURV_X*CL*A2(Df,Js,CJ)*A2(Dg,Js,CJ)
		AE=DF*BZ+D9-(lo if isf else 0.);AF=12.*BZ+L6+DC-(0. if isf else lo)
		B1=U[R]*A4*C6*(1.-(1.-te)*((AE+AF)/20.+2.*(kG+m+o)))*max(0.,1.-ro(_ce(4.*AE/J),BQ,0.,300,lc)-ro(_ce(4.*AF/J),AA,A8,300,lc))
		Dh=AU(Js,AE,te);Di=AU(Js,AF,te);Dj=D.NORMS+D.TDIV+Dh+Di+2.*(Aa(Js,max(J if kG>0 else Js,x_),CI,te)+(kG+m+o)*D.PRIME)+D.IDEAL
		Dk=U[R]*_b1(R,Js)+2.*(2.**D.DA(Js))*D.PAIR_SETUP
		if U[R]*Dj<Dk+U[R]*(CK+A4)*Dj:hw='ecm';B1*=Ab;Ba=U[R]
		else:hw='sieve';B1*=max(0.,1.-BP3('f',_ce(AE),Js,i,iA,kG,m,o,AZ,A3)-BP3('g',_ce(AF),Js,i,iA,kG,m,o,AG,A3))*Ab;Ba=U[R]*(CK+A4)
		Dl=D.NORMS+D.TDIV+Ax(Js,AE,Ba)+Ax(Js,AF,Ba)+D.IDEAL
		Dm=2.*D.BL*(_ce(max(AE,AF)/64.)*5.+10.)+2.*(Aa(Js,max(J if kG>0 else Js,x_),CJ,te)+(kG+m+o)*D.PRIME)+Dh+Di
		Dn=min(U[R],U[R]*(De+A4));return B1,(D.BK+U[R]*Dl+Dn*Dm if hw=='ecm'else D.BK+Dk+Ba*Dl+Dn*Dm)+(1<<40),AE,AF,x_,hw
	BX={'f':[],'g':[]};DZ={'f':[],'g':[]};Da={'f':[],'g':[]};Db={'f':[],'g':[]}
	ch=lambda arr,xs,lm:(arr[a-1]if(a:=_bl(xs,lm-1e-9))else 0.)
	me=mt_=ip=rp=0.;im=rm=1e99;iR=rR=0;C8,DD,DE,Ac={},{},{},{}
	def _st(ix,lo,hi,sd,ni,iA,m,o,Ro,cfg):
		R,Jc,kc=cfg[ix]if Kb>1 else(Ro,cfg[ix][1],cfg[ix][2]);Js=Jc if uj else J;kG=kc if uj else 0
		mu,Wb,AE,AF,x_,hw=_e1(lo,hi,sd,ni,iA,m,o,R,Js,kG)
		F4,F5,F6=CG(bi,_ce(4.*AE/J),BQ,0.,'f');F7,F8,F9=CG(bi,_ce(4.*AF/J),AA,A8,'g');nf=float(ni)
		s_=lambda A:m*(ch(A['f'],BX['f'],x_)+ch(A['g'],BX['g'],x_))+o*(ch(A['f'],BX['f'],nf)+ch(A['g'],BX['g'],nf))
		phi,Ws,cs,er,et=node_combine_k(Wb,mu,s_(Da)+F5+F8,s_(DZ)+F4+F7,s_(Db)+F6+F9,AE,AF,Kb,D.C5)
		return R,Js,kG,mu,phi,Ws,cs,er,et,hw
	for ix,(lo,hi,sd,ni,iA,m,o,Ro,_)in enumerate(Ee):
		assert ni<=lo and(ni<lo or(m==0 and o==0))
		R,Js,kG,mu,phi,Ws,cs,er,et,hw=_st(ix,lo,hi,sd,ni,iA,m,o,Ro,pl['int_cfg'])
		if lo<175.:
			me=max(me,er);mt_=max(mt_,et);im=min(im,mu);ip=max(ip,phi)
			if hw=='sieve':iR=max(iR,R)
		CN,Bf,Bg,Bh=BX[sd],DZ[sd],Da[sd],Db[sd];assert not CN or lo>=CN[-1];CN.append(lo)
		Bf.append(Ws if not Bf or Ws>Bf[-1]else Bf[-1]);Bg.append(phi if not Bg or phi>Bg[-1]else Bg[-1]);Bh.append(cs if not Bh or cs>Bh[-1]else Bh[-1])
	for ix,(lo,hi,sd,ni,iA,m,o,Ro,_)in enumerate(Ee):
		R,Js,kG,mu,phi,Ws,cs,er,et,hw=_st(ix,lo,hi,sd,ni,iA,m,o,Ro,pl['root_cfg'])
		if lo<175.:me=max(me,er);mt_=max(mt_,et)
		p0=max(D.C5,(1.+D.BJ*mu/D.AY)**(-D.AY))if mu>0. else 1.
		if sd=='g'and lo<175.:
			rm=min(rm,mu);rp=max(rp,phi)
			if hw=='sieve':rR=max(rR,R)
		Be=(lo,hi);C8[Be,sd]=Ws;DD[Be,sd]=phi;DE[Be,sd]=cs;Ac[Be,sd]=dict(how=hw,R=R,Js=Js,kG=kG,mu=mu,p0=p0,phi_dag=phi,c_det=cs,W_log2=_l2(Ws/AI))
	bm=1e99;bp=0.
	for sd,bl in(('f',bf),('g',bgr)):
		for dk,dl,R,p0,Wb,mu,Js,kG,hw in bl:bm=min(bm,mu);bp=max(bp,p0);Ac[(dk/10.,dl/10.),sd]=dict(how=hw,R=R,Js=Js,kG=kG,mu=mu,p0=p0,phi_dag=p0,c_det=1.,W_log2=_l2(Wb/AI))
	D3,D4,C2=CG(br,_ce(4.*AM/J),AA,A8,'g');BXr,DZr,Dar,Dbr={'f':[],'g':[]},{'f':[],'g':[]},{'f':[],'g':[]},{'f':[],'g':[]}
	for lo,hi,sd,*_ in Ee:
		Be=(lo,hi);BXr[sd].append(lo);w_,p_,c_=C8[Be,sd],DD[Be,sd],DE[Be,sd]
		DZr[sd].append(w_ if not DZr[sd]or w_>DZr[sd][-1]else DZr[sd][-1]);Dar[sd].append(p_ if not Dar[sd]or p_>Dar[sd][-1]else Dar[sd][-1]);Dbr[sd].append(c_ if not Dbr[sd]or c_>Dbr[sd][-1]else Dbr[sd][-1])
	D8.cache_clear();_ay.cache_clear();_el.cache_clear();BP3.cache_clear()
	return dict(C8=C8,DD=DD,DE=DE,Ac=Ac,D3=D3,D4=D4,C2=C2,Ag=lambda s,l:ch(DZr[s],BXr[s],l),Ah=lambda s,l:ch(Dar[s],BXr[s],l),Ai=lambda s,l:ch(Dbr[s],BXr[s],l),bot_n=len(bf)+len(bgr),bot_mu_min=bm,bot_p0_max=bp,bot_mu_f=min(x[5]for x in bf),bot_mu_g=min(x[5]for x in bgr),bot_p0_f=max(x[3]for x in bf),bot_p0_g=max(x[3]for x in bgr),int_mu_min=im,int_phi_max=ip,root_mu_min=rm,root_phi_max=rp,int_R_max=iR,root_R_max=rR,max_node_eps_rep=me,max_node_et=mt_)

def verify_v7_math(M,D):
	mpe=mee=0.;mn=True;C5=D.C5
	for mu in(3.,12.5,80.,600.):
		mt=.5*mu;q=mt/(1.+mt)
		for pr in(.01,.12,.35,.60):
			pv=1.
			for K in(1,2,4,8,16,32):
				pf,Wf,_,er,ef=node_combine_k(0.,mu,pr,1.,0.,400.,500.,K,C5);pe=min(1.,pr+er);se=1.-pe
				pd=min(1.,C5+(1.-C5)*((1.-q)+sum((1.-q)*(q**j)*(pe**j)for j in range(1,K))+(q**K)*(pe**K)))
				edf=sum(pe**(j-1)for j in range(1,K+1));enb=sum((q**j)*(pe**(j-1))for j in range(1,K+1))
				if K>1:
					mpe=max(mpe,abs(pf-pd));mee=max(mee,abs(ef-edf),abs(Wf-edf))
					if pf>pv+1e-10 or ef<enb-1e-12 or ef>1./se+1e-12:mn=False
				pv=pf
	_,Ay,El=_m3(M.rho_tab_1024(),D._conv,59.,96);oo=True
	for Js,n,iA,kG,kA,kB,m in((52.,72,48,2,1,0,380),(54.,96,60,2,2,1,440),(56.,120,72,2,2,1,490)):
		a5,a25=Ay(m,Js,n,iA,kG,kA,kB,D.ALPHA_G,.5),Ay(m,Js,n,iA,kG,kA,kB,D.ALPHA_G,.25);e25,e5=El(m,Js,n,iA,kG,kA,kB,D.ALPHA_G,.25),El(m,Js,n,iA,kG,kA,kB,D.ALPHA_G,.5)
		if not(0.<a5<=a25+1e-12 and a25<=e25+1e-12 and e25<=e5+1e-12):oo=False
	pl=load_plan_v7();vj={50.,52.,54.,54.4,56.,59.}
	pok=len(pl['int_cfg'])==944 and len(pl['root_cfg'])==944 and all(6<=r<=104 and js in vj and kg in(0,2)for r,js,kg in pl['int_cfg']+pl['root_cfg'])and all(24<=r<=104 and js in vj and kg in(0,2)for r,js,kg in pl['bot_int_f']+pl['bot_int_g']+pl['bot_root_g'])
	return dict(ok=mpe<1e-14 and mee<1e-13 and mn and oo and pok,backtrack_K=int(D.BACKTRACK_K),per_node_js_on=bool(D.PER_NODE_JS_ON),step_bits=STEP,max_phi_sum_err=round(mpe,16),max_et_sum_err=round(mee,16),nb1_mono_ok=mn,outward_step05_vs_025_ok=oo,plan_bounds_ok=pok)
