a0=1.05;a2=4096;a6=8192;a8=.175;a9=3072.;b9='leaf64_di';ba='smulh x16,';bb='leaf64_lo';bc='w58_ntt_'
b4=tuple;b5=bool;b6=range;b7=enumerate;X=0xdead0000;ag=0x1000;ai=0x2000;aj=0x4000;ak=0x1200;aD=0x1e000;aF=2000000;aJ=3.745;aK=0x3800;aL=0x3e000;aM='CDQ32K(50M,B=1,G6,U12)';aN='w48_hnf_lll12_ls64_asm';aO='_w11_4step_tr8x8_fast';aQ='_w20_srt_leaf_198_asm';aR='_w20_srt_leaf_383_asm';aS='w52_pw_mul_shoup_fan4';aT='_w10_4ary_oprun_dit2';aU='_w10_4ary_zpad_dif2';aV='little';aW='w52_ntt_';aX='.Lw48_div128_rnd:';aY='ascii';aZ='score_numerator';b0='_w15_r3_dit_x8';b1='t4_geom';b2='<8Q';b3='pool_quad'
_h=round;_a='machine_total_log2';_d='list_node_log2';_e='emitter_log2';_f='f_node_log2';v=zip;n=pow;l=dict;A2=all;AD=any;T=abs;R=int;U=True;N=False;G=None;E=sum;C=len;A=b6;c=b7;import stor_bound as AL,random,re;from pathlib import Path;import model_bn254_v6 as M;AW=(1<<64)-1
bh=random.Random
b8=re.search
def JF():
	W=M.load_data()[b3]
	if M.Ik is G:M._b([1,0,0,0,0,0],[0,1,0,0,0,0])
	K=M.Ik
	def D(u,v):return[E(u[B]*v[C]*K[B][C][D]for B in A(6)for C in A(6))for D in A(6)]
	def F(v):return[[E(v[A]*K[A][B][C]for A in A(6))for C in A(6)]for B in A(6)]
	def L(rows):
		B=[A[:]for A in rows];I=1;E=0
		for F in A(6):
			while U:
				G=[A for A in A(E,C(B))if B[A][F]!=0]
				if C(G)==1:
					D=G[0]
					if D!=E:B[E],B[D]=B[D],B[E]
					if B[E][F]<0:B[E]=[-A for A in B[E]]
					I*=B[E][F];E+=1;break
				D=min(G,key=lambda i:T(B[i][F]))
				if B[D][F]<0:B[D]=[-A for A in B[D]]
				K=B[D][F];L=B[D]
				for H in G:
					if H==D:continue
					M=B[H][F]//K;N=B[H]
					for J in A(F,6):N[J]-=M*L[J]
		return I
	N=[-1,-1,-1,-1,1,-1];assert[E(N[A]*M._w[A][B]for A in A(6))//3 for B in A(6)]==M._l;O=U
	for(Y,H,I)in W['nonprim_witnesses']:
		B=L(F(H)+F(I));P=D(H,H);Z=D(I,I);a=D(N,P);Q=T(L(F([Z[A]+(M._g+1)*a[A]+2*P[A]for A in A(6)])));c=Q%(B*B)==0;b=Q//(B*B)if c else 0;S=0;J=b
		while J>0 and J&1==0:S+=1;J>>=1
		O&=(B==Y and c and S in(0,3,6))
	return l(ok=O)
def KA(d):e=Path(d)/'kernels_w11_dmr.s';g=e.read_text(encoding=aY);a=AL.main(w27_slab8d=U);b=b8(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',g,re.S);c=b5(b and('LD64'in b.group(1)or'ld64b'in b.group(1))and'staddb'in b.group(1)and not b8(r'\b[xw]18\b',b.group(1)));f=b5(a['ok']and a[_e]<64. and a[_d]<64. and a[_f]<64. and a[_a]<100. and c);return l(ok=f,emitter_log2=_h(a[_e],4),list_node_log2=_h(a[_d],4),f_node_log2=_h(a[_f],4),machine_total_log2=_h(a[_a],4),drain_asm_ok=c)
def w52_cof_emu(cq,H,Q14,u_di,u_hi,g3_di,g3_hi,g9,ga,gb,g5,gc,u64_lo=G,u64_di=G,u64_hi=G,l6_lo=G,l6_di=G,l6_hi=G):
	F=bh(20261226);f=AW;c0=X;I=AL._e(cq[:cq.index('\n.purgem z\n')]);P5,L5=AL._c([l_.replace(r'\()','')for l_ in I if l_.endswith(':')or not l_.startswith('.')]);k=U;sf='_ls64_asm'
	for u in(aO,b0,aU,aT,aS):
		st=I.index(u+sf+':');bd=I[st:I.index('ret',st)+1];k&=(not AD(l_.startswith('smulh ')for l_ in bd)and AD(l_.startswith('umulh ')for l_ in bd))
	m=bytearray(0x40000);g=lambda o:R.from_bytes(m[o:o+8],aV);w=lambda a,v_:m.__setitem__(slice(a,a+8),(v_&f).to_bytes(8,aV))
	def rn(s,rg,sp=0x3f000):
		e=AL.Em(P5,m,ps=4,r0=c0)
		for a,b in c(rg):e.x[a]=b&f
		e.x[30],e.x[31]=c0,sp;return e.run(pc=L5[s+sf],mx=aF)
	ct=lambda v_,q:(v_%q)-q if(v_%q)>q//2 else v_%q;wb=lambda v_,q:(2*(v_<<64)+q)//(2*q);N=lambda q:next(z for z in A(2,200)if n(z,(q-1)//2,q)!=1 and n(z,(q-1)//3,q)!=1);s6=lambda v_:v_-(1<<64)if v_>=(1<<63)else v_;R_=F.randrange;K=A(8);l,B2,B4,B6,B8,BA,BC,BE,y,S,X8=ag,ai,aj,0x6000,0x8000,0xA000,0xC000,0xE000,0x10000,0x14000,0x18000
	def _r8(vc,ws_,q_):
		x=[v_%q_ for v_ in vc]
		for i,j in((0,4),(1,5),(2,6),(3,7)):t=(x[j]*ws_[0])%q_;x[i],x[j]=(-(x[i]+t))%q_,(x[i]-t)%q_
		for i,j,v_ in((4,6,ws_[1]),(5,7,ws_[1]),(0,2,ws_[2]),(1,3,ws_[2])):t=(x[j]*v_)%q_;x[i],x[j]=(t-x[i])%q_,(x[i]+t)%q_
		for(i,j),v_ in v(((6,7),(4,5),(2,3),(0,1)),ws_[3:]):t=(x[j]*v_)%q_;x[i],x[j]=(-(x[i]+t))%q_,(x[i]-t)%q_
		return[x[7-k_]for k_ in K]
	def _wt(b,ws_,q_):
		for i,a in c(ws_[3:]+ws_[:3]):w(b+16*i,a);w(b+8+16*i,wb(a,q_))
	for u,q,b_,L,p,r in(('r8_di',H[13],3.6,0,u_di[0],u_di[1]),('r8_di_out',H[13],3.6,1,u_di[0]+.35,u_di[1]+.35),('r8_hi',Q14[0],2.85,0,u_hi[0],u_hi[1]),('r8_hi_out',Q14[0],2.85,1,u_hi[0]+.35,u_hi[1]+.35)):
		z=N(q);ws=[ct(n(z,(q-1)//8*k_,q),q)for k_ in A(1,8)];C=wb(1,q);d={};bq=R(b_*q);_wt(l,ws,q)
		for nt in(1,3):
			vs=[[R((-1)**((ri+ci)&1)*b_*q)for ci in K]if ti==0 and ri<4 else[R_(-bq,bq+1)for _ in K]for ti in A(nt)for ri in K]
			for ti in A(nt):
				for ri in K:
					for ci in K:w(B2+ti*512+ri*64+ci*8,vs[ti*8+ri][ci])
			d[nt]=rn(aW+u,(B6,B2,nt,q,C,l),0xf000)
			for ti in A(nt):
				for ri in K:
					ex=_r8(vs[ti*8+ri],ws,q)
					for ki in K:rv=g(B6+ti*512+ki*64+ri*8);k&=((rv if L else s6(rv))%q==ex[ki])and(not L or rv<7*q)
		h=(d[3]-d[1])/2.;k&=(h/192.*a0<=p and(h+60.)/192.*a0<=r)
	if u64_lo is not G:
		for u,q,b_,L,p,r in(('r64_lo',H[9],3.825,0,u64_lo[0],u64_lo[1]),('r64_lo_out',H[9],3.825,1,u64_lo[0]+a8,u64_lo[1]+a8),('r64_di',H[13],aJ,0,u64_di[0],u64_di[1]),('r64_di_out',H[13],aJ,1,u64_di[0]+a8,u64_di[1]+a8),('r64_hi',Q14[0],2.74,0,u64_hi[0],u64_hi[1]),('r64_hi_out',Q14[0],2.74,1,u64_hi[0]+a8,u64_hi[1]+a8)):
			z=N(q);aa=[ct(n(z,(q-1)//8*k_,q),q)for k_ in A(1,8)];a4=[[ct(n(z,((q-1)//64*(k_*(ci+1)))%(q-1),q),q)for k_ in A(1,8)]for ci in K];C=wb(1,q);d={};bq=R(b_*q);_wt(l,aa,q)
			for ci in K:_wt(ak+ci*128,a4[ci],q)
			for nb in(1,2):
				nt=nb*8;tl=[[[bq if ti==0 and ri<2 else -bq if ti==0 and ri<4 else R((-1)**((ri+ci)&1)*b_*q)for ci in K]if ti==0 and ri<6 else[R_(-bq,bq+1)for _ in K]for ri in K]for ti in A(nt)]
				for ti in A(nt):
					for ri in K:
						for ci in K:w(B2+ti*512+ri*64+ci*8,tl[ti][ri][ci])
				d[nb]=rn(aW+u,(B8,B2,nb,q,C,l,ak),aD)
				for ti in A(nt):
					ro=[_r8(tl[ti][ri],aa,q)for ri in K]
					for k0 in K:
						ec=_r8([ro[ri][k0]for ri in K],a4[k0],q)
						for k1 in K:rv=g(B8+ti*512+k0*64+k1*8);k&=((rv if L else s6(rv))%q==ec[7-k1])and(not L or rv<7*q)
			h=d[2]-d[1];k&=(h/a9*a0<=p and(h+900.)/a9*a0<=r)
		for u,q,b_ in(('r64_lo',H[9],3.825),('r64_di',H[13],aJ),('r64_hi',Q14[0],2.74)):
			C=wb(1,q);bq=R(b_*q)
			for _ in A(4):
				aa=[ct(R_(2,q-2),q)for _ in A(7)];a4=[[ct(R_(2,q-2),q)for _ in A(7)]for _ in K];_wt(l,aa,q);tl=[[R_(-bq,bq+1)for _ in K]for _ in K]
				for ci in K:_wt(ak+ci*128,a4[ci],q);[w(B2+ri*64+ci*8,tl[ri][ci])for ri in K]
				rn(aW+u,(B8,B2,1,q,C,l,ak),aD);ro=[_r8(tl[ri],aa,q)for ri in K]
				k&=A2(v_ not in(-1,0,1)for v_ in aa+[x for r_ in a4 for x in r_])and A2(s6(g(B8+k0*64+k1*8))%q==_r8([ro[ri][k0]for ri in K],a4[k0],q)[7-k1]for k0 in K for k1 in K)
	if l6_lo is not G:
		def _l8(vc,ws_,q_):
			x=[v_%q_ for v_ in vc]
			for i,j in((0,4),(1,5),(2,6),(3,7),(4,6),(5,7)):x[i],x[j]=(x[i]-x[j])%q_,(x[i]+x[j])%q_
			for i,j in((0,2),(1,3)):t=x[j]*ws_[0]%q_;x[i],x[j]=(t-x[i])%q_,(x[i]+t)%q_
			x[6],x[7]=(x[6]-x[7])%q_,(x[6]+x[7])%q_
			for(i,j),v_ in v(((4,5),(2,3),(0,1)),ws_):t=x[j]*v_%q_;x[i],x[j]=(t-x[i])%q_,(x[i]+t)%q_
			return x
		ah=(0,4,2,6,1,5,3,7);ar=(1,1,1,-1,1,-1,-1,1);ap=(2,6,0,4,3,7,1,5);at=(-1,1,1,-1,1,-1,-1,1)
		for u,q,b_,ao,p,r in((bb,H[12],1.8,aJ,l6_lo[0],l6_lo[1]),(b9,H[13],1.8,aJ,l6_di[0],l6_di[1]),('leaf64_hi',Q14[0],1.9,2.74,l6_hi[0],l6_hi[1])):
			af=n(N(q),(q-1)//64,q);w8=n(af,8,q);an=(ct(n(w8,2,q),q),ct(w8,q),ct(n(w8,3,q),q));C=wb(1,q);bq=R(b_*q);d={};a4=[]
			for i,v_ in c(an):w(l+16*i,v_);w(l+8+16*i,wb(v_,q))
			for mi,k0 in c(ah):al=n(af,k0,q);ww=[ct(v_,q)for v_ in(n(al,4,q),n(al,2,q)*n(w8,2,q)%q,n(al,2,q),al*w8%q,al*n(w8,3,q)%q,al,al*n(w8,2,q)%q)];a4.append(ww);_wt(ak+mi*128,ww,q)
			for nb,Q in((1,aD),(2,0x1e010),(1,0x1e020),(1,0x1e030)):
				nt=nb*8;aq=[R(.99*q),R(.99*q),0,0,0,0,0,0];tl=[[[bq-1 if ti==0 and ri<2 else 0 if ti==0 and ri<4 else(bq-1 if((ri+ci)&1)==0 else 0)for ci in K]if ti==0 and ri<6 else[R(1.499*q)if(((0x46 if(0x5e>>ri)&1 else 0x11)>>ci)&1)else R(.499*q)for ci in K]if ti==1 else(aq if ri in(0,2,4,6)else[0]*8)if ti==2 else[R_(0,bq)for _ in K]for ri in K]for ti in A(nt)]
				for ti in A(nt):
					for ri in K:[w(B2+ti*512+ri*64+ci*8,tl[ti][ri][ci])for ci in K]
				e_=AL.Em(P5,m,ps=4,r0=c0);cn=[(r_,(0xCAFE<<48)|r_)for r_ in A(19,30)]
				for r_,v_ in cn:e_.x[r_]=v_
				for k_,v_ in c((B8,B2,nb,q,C,l,ak)):e_.x[k_]=v_&f
				e_.x[30],e_.x[31]=c0,Q;d.setdefault(nb,e_.run(pc=L5[bc+u+sf],mx=aF));k&=(e_.x[31]==Q and A2(e_.x[r_]==v_ for r_,v_ in cn))
				for ti in A(nt):
					ro=[_l8(tl[ti][ri],an,q)for ri in K];k&=A2((rv:=s6(g(B8+ti*512+mi*64+k1*8)))%q==_r8([ro[ri][7-mi]for ri in K],a4[mi],q)[7-k1]and T(rv)<=ao*q for mi in K for k1 in K)
					if ti==0 and nb==1:k&=A2(s6(g(B8+mi*64+k1*8))%q==(ar[mi]*at[k1]*E(tl[0][ri][ci]*n(af,((ri+8*ci)*(8*ap[k1]+ah[mi]))%64,q)for ri in K for ci in K))%q for mi in K for k1 in K)
			if u in(bb,b9):
				from fractions import Fraction as F_
				a5=[z.replace(r'\()','')for z in I if z.endswith(':')or not z.startswith('.')];s0=a5.index(bc+u+sf+':');s1=a5.index('ret',s0);s2=a5.index('add x27,x30,#64',s0);lp=[i for i in A(s2,s1)if a5[i]=='ld64b x0,[x27]'];k&=(len(lp)==64)
				dc=F_(1)-F_(C*q,1<<64);ew=F_(q,2<<64);ad=lambda a,b:(a[0]+b[0],a[1]+b[1]);sb=lambda a,b:(a[0]-b[1],a[1]-b[0]);ab=lambda a:max(T(a[0]),T(a[1]));a7=lambda a:(min(F_(0),a[0]*dc,a[1]*dc),F_(1)+max(F_(0),a[0]*dc,a[1]*dc));rm=lambda b:(-ab(b)*ew,F_(1)+ab(b)*ew);x=[(F_(0),F_(9,5))]*8
				for i,j in((0,4),(1,5),(2,6),(3,7),(4,6),(5,7)):x[i],x[j]=sb(x[i],x[j]),ad(x[i],x[j])
				for i,j in((0,2),(1,3)):r_=rm(x[j]);x[i],x[j]=sb(r_,x[i]),ad(x[i],r_)
				x[6],x[7]=a7(x[6]),a7(x[7]);x[6],x[7]=sb(x[6],x[7]),ad(x[6],x[7])
				for i,j in((4,5),(2,3),(0,1)):r_=rm(x[j]);x[i],x[j]=sb(r_,x[i]),ad(x[i],r_)
				for mi in K:
					bk=a5[lp[mi*8]+2:a5.index('st64b x0,[x29]',lp[mi*8]+2)];y_=[x[7-mi]]*8;pk=ab(x[7-mi]);i=0
					while i<len(bk):
						ln=bk[i];nx=bk[i+1]if i+1<len(bk)else'';sp=ln.split(',')
						if ln[:10]==ba and nx[:5]=='msub 'and nx.endswith(',x16,x19,'+sp[1]):r_=R(sp[1][1:]);y_[r_]=a7(y_[r_]);i+=2
						elif ln[:10]==ba and i+3<len(bk)and nx[:9]in('madd x17,','msub x17,'):b1,a1=R(sp[1][1:]),R(nx.split(',')[3][1:]);r_=rm(y_[b1]);y_[a1],y_[b1]=(sb(r_,y_[a1]),ad(y_[a1],r_))if nx[1]=='a'else(sb((-y_[a1][1],-y_[a1][0]),r_),sb(y_[a1],r_));i+=4
						elif ln[:4]in('sub ','add ')and nx.endswith(',lsl #1'):_,a1,b1=[R(t[1:])for t in ln[4:].split(',')];u_=ad(y_[a1],y_[b1]);y_[a1],y_[b1]=((-u_[1],-u_[0]),sb(y_[a1],y_[b1]))if ln[0]=='s'else(sb(y_[b1],y_[a1]),u_);i+=2
						elif ln[:4]=='add 'and(',x19,lsl #'in ln or ln.endswith(',x19')):d1=R(sp[0][5:]);sv=F_(1<<R(ln.split('#')[1]))if'#'in ln else F_(1);y_[d1]=ad(y_[d1],(sv,sv));i+=1
						else:k=N;break
						pk=max(pk,max(ab(z_)for z_ in y_))
					op=max(ab(z_)for z_ in y_);k&=(pk<F_(1<<63,q)and(op<=F_(26,10)if mi==0 else op<=F_(365,100)and pk<=F_(65 if u==b9 else 75,10)))
			h=d[2]-d[1];k&=(h/a9*a0<=p and(h+900.)/a9*a0<=r)
	for u,q,b_,p,r in(('leaf8_di',H[13],1.8,g3_di[0]-.35,g3_di[1]-.35),('leaf8_hi',Q14[0],1.9,g3_hi[0]-.35,g3_hi[1]-.35)):
		z=N(q);w8=n(z,(q-1)//8,q);ws=(ct(n(w8,2,q),q),ct(w8,q),ct(n(w8,3,q),q));d={};bq=R(b_*q)
		for i,v_ in c(ws):w(l+16*i,v_);w(l+8+16*i,wb(v_,q))
		w(l+48,wb(1,q))
		for nb in(1,9):
			vs=[[bq-1]*8 if bi==0 else[R_(0,bq)for _ in K]for bi in A(nb)]
			for bi in A(nb):
				for ki in K:w(B2+bi*64+ki*8,vs[bi][ki])
			d[nb]=rn(aW+u,(B2,nb,q,l),0xf000)
			for bi in A(nb):
				x=[v_%q for v_ in vs[bi]]
				for i,j in((0,4),(1,5),(2,6),(3,7),(4,6),(5,7)):x[i],x[j]=(x[i]-x[j])%q,(x[i]+x[j])%q
				for i,j in((0,2),(1,3)):t=(x[j]*ws[0])%q;x[i],x[j]=(t-x[i])%q,(x[i]+t)%q
				x[6],x[7]=(x[6]-x[7])%q,(x[6]+x[7])%q
				for(i,j),v_ in v(((4,5),(2,3),(0,1)),ws):t=(x[j]*v_)%q;x[i],x[j]=(t-x[i])%q,(x[i]+t)%q
				k&=A2(s6(g(B2+bi*64+ki*8))%q==x[ki]for ki in K)
		h=(d[9]-d[1])/8.;k&=(h/24.*a0<=p and(h+6.)/24.*a0<=r)
	for q,bx in((H[13],6.62),(Q14[0],6.85)):
		qu=(1<<64)//q;d={};a3=R(bx*q)
		for nt in(1,3):
			AA=[[R_(0,a3)for _ in A(8*nt)]for _ in K];AA[0][0]=a3-1;WW=[[R_(1,q)for _ in K]for _ in A(8*nt)]
			for ri in K:
				for ci in A(8*nt):w(B2+(ri*8*nt+ci)*8,AA[ri][ci]);w(y+(ci*8+ri)*8,WW[ci][ri]);w(S+(ci*8+ri)*8,(WW[ci][ri]<<64)//q)
			d[nt]=rn(aO,(B8,B2,64*nt,64,q,y,S,nt))
			k&=A2((gv:=g(B8+ci*64+ri*8))%q==(AA[ri][ci]*WW[ci][ri])%q and gv<2*q for ci in A(8*nt)for ri in K)
		h=(d[3]-d[1])/2.;k&=(h/64.*a0<=gb[0]and(h+111.)/64.*a0<=gb[1]);d={}
		for nb in(4,8):
			AA=[R_(0,a3)for _ in A(8*nb)];AA[0]=a3-1;ws=[R_(1,q)for _ in A(nb)]
			for i,v_ in c(AA):w(B2+8*i,v_)
			for i,v_ in c(ws):w(y+16*i,v_);w(y+8+16*i,(v_<<64)//q)
			d[nb]=rn(aS,(B2,B8,BA,BC,BE,nb,q,y))
			k&=A2((gv:=g((B8,BA,BC,BE)[bi&3]+(bi>>2)*64+8*ki))%q==(AA[bi*8+ki]*ws[bi])%q and gv<2*q for bi in A(nb)for ki in K)
		h=d[8]-d[4];k&=(h/32.*a0<=g5[0]and(h+30.)/32.*a0<=g5[1]);z=N(q);V=n(z,(q-1)//3,q);D=n(V,2,q);M=(q+1)//2;w1,w2=R_(1,q),R_(1,q)
		for i,v_ in c(((w1*M)%q,(w2*M)%q,(V-D)%q)):w(l+16*i,v_);w(l+8+16*i,(v_<<64)//q)
		w(l+48,qu);d={}
		wh=((w1*M)%q,(w2*M)%q);vd=(V-D)%q;wd=[(x<<64)//q for x in wh];am=(vd<<64)//q;iw=[n(x,-1,q)for x in wh]
		J0=max((((m_<<64)//qu)-1 for m_ in A(1,10)if((m_<<64)//qu)-1<a3),key=lambda x:x-((x*qu)>>64)*q)
		pk=lambda t,j:min(((t%q)*iw[j]%q+m_*q for m_ in A(7)if(t%q)*iw[j]%q+m_*q<a3),key=lambda x:T(x*wh[j]-((x*wd[j])>>64)*q-t))
		cr=[]
		for f_,s_,sg in((2.95,1,100),(2.05,2,-100)):x_=((((R(f_*q)*am)>>64)<<64)//am)-1;ss=((s_<<64)//qu)+sg;u_=(ss+x_-2*q)//2;cr.append((pk(u_,0),pk(ss-u_,1)))
		for nb in(1,3):
			P=nb*64;J,W,Y=[[R_(0,a3)for _ in A(8*nb)]for _ in A(3)];J[0]=W[0]=Y[0]=a3-1;J[1],W[1],Y[1]=J0,cr[0][0],cr[0][1];J[2],W[2],Y[2]=0,cr[1][0],cr[1][1]
			for ki in A(8*nb):w(B2+8*ki,J[ki]);w(B2+P+8*ki,W[ki]);w(B2+2*P+8*ki,Y[ki])
			d[nb]=rn(b0,(B2,nb,P,q,l))
			for ki in A(8*nb):y0,y1,y2=g(B2+8*ki),g(B2+P+8*ki),g(B2+2*P+8*ki);Z,t2=(W[ki]*w1)%q,(Y[ki]*w2)%q;k&=(y0<6*q and y1<6*q and y2<6*q and y0%q==(J[ki]+Z+t2)%q and{y1%q,y2%q}=={(J[ki]+V*Z+D*t2)%q,(J[ki]+D*Z+V*t2)%q})
		h=(d[3]-d[1])/2.;k&=(h/8.*a0<=gc[0]and(h+24.)/8.*a0<=gc[1]);d={};B={}
		for nb in(1,5):
			XX=[R_(0,R(1.9*q))for _ in A(8*nb)];XX[0]=R(1.9*q)-1;W1,W2,W3=[[R_(1,q)for _ in A(8*nb)]for _ in A(3)]
			for i in A(8*nb):
				w(BA+8*i,XX[i])
				for tp,WW in((y,W1),(S,W2),(X8,W3)):w(tp+16*i,WW[i]);w(tp+8+16*i,(WW[i]<<64)//q)
			w(aL,S);w(0x3e008,X8);d[nb]=rn(aU,(B2,B4,B6,B8,BA,nb,q,y),aL)
			k&=A2(g(B2+8*i)==XX[i]and A2(g(yp+8*i)%q==(XX[i]*WW[i])%q for yp,WW in((B4,W1),(B6,W2),(B8,W3)))for i in A(8*nb))
			B0,ac,ae,B3=[[R_(0,a3)for _ in A(8*nb)]for _ in A(4)];B0[0]=ac[0]=ae[0]=B3[0]=a3-1
			for i in A(8*nb):
				for xp,BB in((B4,B0),(B6,ac),(B8,ae),(BA,B3)):w(xp+8*i,BB[i])
			w(0x3e010,qu);B[nb]=rn(aT,(B2,B4,B6,B8,BA,nb,q,y),aL)
			k&=A2(g(B2+8*i)%q==(B0[i]+ac[i]*W1[i]+ae[i]*W2[i]+B3[i]*W3[i])%q for i in A(8*nb))
		h=(d[5]-d[1])/4.;O=(B[5]-B[1])/4.;k&=(h/32.*a0<=g9[0]and(h+27.)/32.*a0<=g9[1]and O/32.*a0<=ga[0]and(O+24.)/32.*a0<=ga[1])
	return b5(k)
def w52_b15_unfold_emu(SB,P7,L7,F,C_,G8,c0):
	R=F.randrange
	def _uz(z,m,q,md=0):
		C=U;L=0.;I=0;N=((0,0),(0,a2),(0,a6))if md==0 else((0,0),(1,0),(2,a2),(3,a6))if md==1 else((0,0),(1,a2),(2,a6),(3,a6))
		for f,i,o,M in((1009,2048,0.,313),(1009,2048,0.,419),(1009,2048,0.,617),(1009,2048,0.,733),(101,73,.2,0),(257,131,.1,0)):
			cb=bytearray(0x60000);t,l,x,O,n,e=0x600,0x700,0x800,ag,0x28000,0x40000;w=12288 if q else a2;u=M if M else R(1,f//2+1);p=R(1,25);r=0;s=[O+k*aj for k in A(m)];y=[[[]for _ in A(f)]for _ in A(m)]
			for b in A(m):
				for j in A(f):
					if o>0 and F.random()<o:
						J=F.choice((1,2,8,11));B=[e+R(a2)for _ in A(J)];Q=r
						for d in B:cb[n+8*r:n+8*r+8]=C_(d);r+=1
						cb[s[b]+8*j:s[b]+8*j+8]=C_((Q<<16)|J);y[b][j]=B
			h=bytearray(w);a=SB.Em(P7,cb,ps=4,r0=c0)
			if m==1:a.x[4]=s[0]
			else:
				for b,d in c(s):cb[x+8*b:x+8*b+8]=C_(d)
				a.x[4]=x
			if not q:
				D=R(f);g=D
				for _ in A(i):
					for b in A(m):
						for d in y[b][g]:h[d-e]=(h[d-e]+p)&255
					g=(g+u)%f
				a.x[0],a.x[1],a.x[2],a.x[3],a.x[5],a.x[6],a.x[30],a.x[31]=D,u,f,i,n,p,c0,0x5fff0;H=a.run(pc=L7[z],mx=aF);C&=(a.x[0]==g and cb[e:e+w]==h)
			else:
				cb[l:l+8]=C_(a2);cb[l+8:l+16]=C_(a6);E=[R(f)for _ in A(3)];g=list(E)
				for k,j in c(E):cb[t+8*k:t+8*k+8]=C_(j)
				K=(0,1,2)if md==0 else(0,0,1,2)if md==1 else(0,1,2,2)
				for _ in A(i):
					for(b,G),P in v(N,K):
						for d in y[b][g[P]]:h[d-e+G]=(h[d-e+G]+p)&255
					g=[(vv+u)%f for vv in g]
				a.x[0],a.x[1],a.x[2],a.x[3],a.x[5],a.x[6],a.x[7],a.x[30],a.x[31]=t,u,f,i,n,l,p,c0,0x5fff0;H=a.run(pc=L7[z],mx=aF);C&=([G8(cb,t+8*k)for k in A(3)]==g and cb[e:e+w]==h)
			if o==0.:L+=H/((6. if q else 2.)*i)*a0;I+=1
		return C,L/I
	l='w52_b15_unfold_';Q,C=_uz(l+'z12_1span_dir_asm',1,0);P,D=_uz(l+'z12_2span_dir_asm',2,0);E,G=_uz(l+'z3_all1_dir_asm',1,1,0);I,M=_uz(l+'z3_r0_2s_dir_asm',4,1,1);L,n=_uz(l+'z3_r2_2s_dir_asm',4,1,2);return b5(Q and P and E and I and L),.8*C+.2*D,.4*G+.3*M+.3*n
def w43_t8_emu(j,S):
	import struct as st,v20_lat_b2 as _V
	def _ex(s):
		o=[];i=0
		while i<len(s):
			l=s[i].replace(r'\()','')
			if l[:5]=='.irp ':
				v,w=l[5:].split(',',1);d=1;k=i+1
				while d:d+=(s[k][:5]=='.irp ')-(s[k]=='.endr');k+=1
				for q_ in w.split(','):o+=_ex([x.replace('\\'+v,q_)for x in s[i+1:k-1]])
				i=k
			elif l[:4]=='.if ':
				k=i+1
				while s[k]!='.endif':k+=1
				a,b=l[4:].split('!=')
				if a!=b:o+=_ex(s[i+1:k])
				i=k+1
			else:
				if l[-1]==':'or l[0]!='.':o+=[l]
				i+=1
		return o
	M,H=S._c(_ex(j[next(i for i,l in b7(j)if l=='_w43_slab_t8_ls64_asm:'):]));w=True;b=st.pack_into;h=(0,)*8
	for p,u in b7(('ls64','nols64','v80')):
		s=f'_w43_slab_t8_{u}_asm'
		for y in(1,3,7,8,9,14,15,16,17,23,128,135,136,137,143,271):
			m=bytearray(1048576);o=65536;e=[0]*256;z=[0];f=[]
			def _n():v=(z[0]*37+13)&255;e[v]=(e[v]+3)&255;z[0]+=1;return v
			for _ in(0,1):
				f+=[o]
				if y<=7:b(b2,m,o,H[f'.L_{s}_t{y}e']<<2,*[_n()for _ in b6(y)],*h[:7-y]);o+=64
				else:
					q,r=divmod(y,8);k=(q-1)//16;g=q-16*k
					for _ in b6(k):
						b(b2,m,o,H[f'.L_{s}_c16h']<<2,*h[:7]);o+=64
						for _ in b6(16):b(b2,m,o,*[_n()for _ in b6(8)]);o+=64
					b(b2,m,o,H[f'.L_{s}_r{r}_c{g}'if r else f'.L_{s}_c{g}']<<2,*[_n()for _ in b6(r)],*h[:7-r]);o+=64
					for _ in b6(g):b(b2,m,o,*[_n()for _ in b6(8)]);o+=64
			b('<QQQQ',m,262144,f[0],393216,f[1],393216);c=[]
			for t in(1,2):n=bytearray(m);a=S.Em(M,n,ps=4,r0=X);a.x[0],a.x[1],a.x[2],a.x[3],a.x[30],a.x[31]=262144,t,65536,3,X,61440;c+=[a.run(pc=H[s])]
			w&=(list(n[393216:393472])==e and c[1]-c[0]-4==_V._t8c(y,p))
	return w
def w56_srt_dl_emu(P4,L4,cq,_rn,H1,H0,KZ,aa,SB):
	T=aa.load_data
	import math as m,v20_lat_b2 as V
	F=bh(20261227);S=F.randrange;f=AW;ok=U;B=aV
	def np(x):
		x|=1
		while not aa.LE(x):x+=2
		return x
	def ck(k_,bs,ml,lb,ex,cp):
		nonlocal ok;c=0
		for i in A(4):
			a,e=np(S(1<<bs,1<<(bs+1))),np(S(1<<bs,1<<(bs+1)));u=a*e*(7 if(k_==4 and i==0)else 5 if k_==4 else(S(1<<36,1<<38)|1))
			while u.bit_length()>ml or u%2==0:u=a*e*(3 if k_==4 else(S(1<<34,1<<36)|1))
			b=S(1,u)
			if i%2==0:b=b//a*a
			g=(-n(u&f,-1,1<<64))&f;j=b*n(2,64*k_,u)%u;d={}
			for k in A(k_):d[a2+8*k]=(u>>(64*k))&f;d[a6+8*k]=(j>>(64*k))&f
			h,_=_rn(P4,d,L4[lb],(12288,a2,a6,g));ok&=(E(d.get(12288+8*k,0)<<(64*k)for k in A(k_))==m.gcd(n(b,ex,u),u));c=max(c,h)
		ok&=(c*a0<=cp)
	ck(4,96,202,aQ,4,H1);ck(6,170,383,aR,64,H0)
	C=SB._e(cq);Q=next(i for i,l in c(C)if l==aX);h,g=SB._c([l.replace(r'\()','')for l in C[Q:]if l.endswith(':')or not l.startswith('.')])
	I=aa._a(T()[b1])[0];p=0x501df670e34888029;e=next(s for s in V.Y(p)if(-((aa._g+1)*V._N(aa._l,s,p)+2)%p)and V.Ic(n(-((aa._g+1)*V._N(aa._l,s,p)+2)%p,-1,p),p)>0);O=V.Ic(n(-((aa._g+1)*V._N(aa._l,e,p)+2)%p,-1,p),p);L=n(3,-1,p);D=[1]
	for _ in A(5):D.append(D[-1]*e%p)
	t=[E(aa._w[j][i]*D[i]for i in A(6))*L%p for j in A(6)];t+=[(-O*x)%p for x in t];J=n(t[0],-1,p);M=p>>1;q=[p]+[((-t[j]*J)%p)-(p if((-t[j]*J)%p)>M else 0)for j in A(1,12)]
	w=bytearray(0x20000);b=[[1764*I[i][j]if i<6 and j<6 else(1000*I[i-6][j-6]if i>=6 and j>=6 else 0)for j in A(12)]for i in A(12)]
	for i in A(12):
		for j in A(12):w[ai+(i*12+j)*8:ai+(i*12+j)*8+8]=(((b[i][j]+512)>>10)&f).to_bytes(8,B);w[0x2480+(i*12+j)*8:0x2480+(i*12+j)*8+8]=(b[i][j]&f).to_bytes(8,B)
	for i in A(12):v=q[i]&((1<<128)-1);w[aK+16*i:0x3808+16*i]=(v&f).to_bytes(8,B);w[0x3808+16*i:0x3810+16*i]=(v>>64).to_bytes(8,B)
	a=SB.Em(h,w,ps=4,r0=X);z=[(r_,(0xCAFE<<48)|r_)for r_ in A(19,30)]
	for r_,v_ in z:a.x[r_]=v_
	a.x[0],a.x[1],a.x[2],a.x[3],a.x[4],a.x[30],a.x[31]=ag,ai,aj,0,aK,X,aD;r=a.run(pc=g[aN],mx=5000000);ok&=(a.x[31]==aD and A2(a.x[r_]==v_ for r_,v_ in z))
	P=lambda o:(v-(1<<64)if(v:=R.from_bytes(w[o:o+8],B))>=(1<<63)else v);H=[[P(ag+i*128+j*8)for j in A(12)]for i in A(12)]
	K=R(round(1764*float(SB.HL)**2*aa._a(T()[b1])[5]));_,y,N=V.dR(H,b,12);G=[y[i+1]/y[i]for i in A(12)];return b5(ok and a.x[0]==265 and A2(G[k]+E((N[k][j]/y[j+1])**2*G[j]for j in A(x,k))>=(127./128.)*G[x]for k in A(1,12)for x in A(k))and A2(E(rw[j]*t[j]for j in A(12))%p==0 for rw in H)and E(1 for i in A(12)if y[i+1]>=K*y[i])==0 and r*a0<=1.15*KZ and'.L8d_lp:'in C and y[1]<1764*p)
def w56_docs_sync(b,U,ra,A):
	w=A.load_data
	import hashlib as _hs,json as _js,math as _m
	s=f"{float(U['claim']):.9f}";a=(b/'proof.md').read_text(encoding=aY);f=(b/'STORAGE.md').read_text(encoding=aY);g=(b/'KERNELS.md').read_text(encoding=aY);r=_js.loads((b/'submission.json').read_text(encoding=aY));u=r['claims'][0];n=r['experiments'][0];o=u['score'];i=R(o.get('numerator',0));h=R(o.get('denominator',0));m=w()['w29_slab'];j=w()['w23_clat']
	l=_hs.sha256((b/'boot_dp.b85').read_bytes()).hexdigest()=='8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa'
	c=A2(A2(bt<128 for bt in(b/p).read_bytes())for p in('proof.md','STORAGE.md','KERNELS.md','declared.json','submission.json'))and A2(A2(bt<128 for bt in p.read_bytes())for p in b.glob('*.py'))
	q=b5(c and A.OP['lf']==67.5 and A.OP['lg']==67.75 and A.OP['exc']==0.00336 and A._PP.W21_NC27==1.47e-9 and r.get('version')==1 and A2(x in r.get('title','')for x in('bn254-v6100',s))and A2(x in u.get('statement','')for x in(U['track'],'bn254-v6100',aM,'0.00336','1.47e-9',s))and aM in n.get('purpose','')and h>0 and _m.gcd(i,h)==1 and i*10**9==U[aZ]*h)
	e=b5(b8(r'Ra\s*=\s*303\.5',a)and len(re.findall(r'sb\s*>=\s*6',a))>=2 and not b8(r'sb\s*>=\s*[0-5]\b',a)and'FIX-U'in a and A2(x in a for x in('8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3','b43491507eb8f445','9c8a944bbd53f35e','0630014473524d52','a90093eb8e9e2644','8cca9ae063529eb6','477156520','63.9925','62.8074','187*3*2^51+1','thm_a1_tele',aM,'JB4096','Buthe','C_3 x {-I}','1290.0','C*F<1e2','plain_dickman','no_ls64_scalar','no_lse_scalar'))and A2(x in f for x in('63.9925','62.8074','60.8661'))and A2(f'{k}={float(v):.9f}'in a for k,v in U['rows'].items()))
	d=A2(t in g for t in('_w29_o4_fastpush_asm','w30_polx_7d_get_stub_ptr','_w42_slab_npk1_off_ls64_asm','_w43_slab_t8_ls64_asm','v5050_dl3_s4_ls64','w5220_h3_chord_setup_ls64_asm','w32_crt14_p51_priv52_u384_ls64_asm','w32_b15_unfold_full8_ls64_asm','_w32_crt10_priv47_u256_ls64_asm','_w32_pack_priv40_u256_g10_ls64_asm',aN,'w49_pt16_fused_ls64_asm','w52_ntt_r64_lo_ls64_asm','w58_ntt_leaf64_lo_ls64_asm','w52_b15_unfold_z12_1span_dir_asm','w5170_la_unit4_ls64_asm','w5170_la_row_tail_z6_ls64_asm',aQ,aR,'_w20_srt_leaf_472_asm'))
	return b5(q and m['sha_ok']and m['sha16']=='9c8a944bbd53f35e'and j['sha_ok']and j['sha16']=='0630014473524d52'and l and s in a and str(U[aZ])in a and(f'Ra={ra:.2f}'if ra is not G else'Ra=')in a and(f'Ra = {ra:.2f}'if ra is not G else'Ra = ')in f and e and d)
def w56_fv(PP,ac,a3,a4,a1,seed):
	import math as _m;S=ac.load_data();I=S[b1];v=S[b3];aC,az,_,_,_,aB=ac._a(I);h,t=PP.KJ(I);ar=bh(seed);e=A(6);l=_m.sumprod;b=ar.random;a=ar.gauss;c_=_m.log;f=_m.sqrt;C_=PP.Kv;P=PP.I6(aC);N_=b4(PP.I6(m)for m in az);Z=PP.MD;p=0.
	for _ in A(300):
		an=Z(b4(a(0,1)for _ in e));aE=l(an,P)
		for k in e:
			ap=l(an,N_[k])/aE
			if ap>t[k]+1e-6:p=max(p,ap-t[k])
	G=H=0;X=PP.dB(h);assert A2(C_(b4(h[k][s]*.69 for k in e),.31,h,t,0.,X)for s in(0,1,2));u0=(69./85.)**3;q=1.-u0;Zi=1.-2.*(.15**4)*(10.*.85*.85+4.*.85+1.);af=20.*(.85**3)*q/Zi;d,F,c=32,8,16;W=d*d*F;w=va=n=vv=0.;d8=PP.d8
	for ig in A(F):
		for ix in A(d):
			for iy in A(d):
				sa=r=sv=O=0.
				for _ in A(c):
					g=.85*((u0+q*((ig+b())/F))**(1./3.));x=(ix+b())/d;y=(iy+b())/d
					if x+y>1.:x,y=1.-x,1.-y
					gv=(g*x,g*y,g*(1.-x-y));aw=b4(l(h[k],gv)for k in e);Y=1.-g
					if not C_(aw,Y,h,t,d8,X):
						sa+=q;r+=q*q;N=af*((1.-g)**3);sv+=N;O+=N*N
						if G<200:
							G+=1;aI=Y+d8
							for _ in A(25):
								xs=[-c_(1.-b())for _ in A(4)];L_=aI/E(xs);xs=[z*L_ for z in xs[:3]]
								if A2(aw[k]+l(h[k],xs)>=-d8 for k in e):H+=1
				L=sa/c;M=sv/c;w+=L;va+=(r/c-L*L)/(c-1);n+=M;vv+=(O/c-M*M)/(c-1)
	w/=W;at=f(va)/W;ah=_h(w-4.*at,5);n/=W;au=f(vv)/W;av=_h(n-4.*au,5);aH=I['GA'];s=[[0.]*6 for _ in e]
	for i in e:
		for j in A(i+1):ad=aH[i][j]-E(s[i][u]*s[j][u]for u in A(j));s[i][j]=f(ad)if i==j else ad/s[j][j]
	D=[[0.]*6 for _ in e]
	for i in e:
		D[i][i]=1./s[i][i]
		for j in A(i):D[i][j]=-E(s[i][u]*D[u][j]for u in A(j,i))/s[i][i]
	a5=b4(b4(D[j][i]for j in A(i,6))for i in e);H_,ax,C,aG=v['wa'],v['wb'],v['ra0'],v['rb0_ga'];Q=H_*_h(C*C)*aB;K=J=0;o=1./Q;T=17*Q
	while K<a1:
		bs=[a(0,1)for _ in A(12)];aq=(b()**(1./12.))/f(l(bs,bs));ay,aA=aq*C,aq*aG;U=b4(_h(l(a5[i],bs[i:6])*ay)for i in e);V=b4(_h(l(a5[i],bs[6+i:])*aA)for i in e)
		if not AD(U)or not AD(V):continue
		al=Z(U);B=H_*l(al,P)
		if 20*B>T:continue
		am=Z(V);ao=ax*l(am,P)
		if B+ao>Q or 20*ao>T:continue
		ae=[H_*l(al,N_[k])for k in e]
		if not A2(ae[k]+ax*l(am,N_[k])>=0 for k in e):continue
		K+=1;g=B*o
		if g>.69 and not C_(b4(ae[k]*o for k in e),1.-g,h,t,d8,X):J+=1
	R=b5(PP.W22_DEAD_A_FRAC<=ah and PP.W22_DEAD_VOL_FRAC<=av);return dict(ok=b5(R and J==0 and H==0 and p<1e-6),bounds_ok=R,f_dead_a=_h(w,5),f_dead_a_se=_h(at,5),f_dead_a_lo=ah,f_dead_a_cap=PP.W22_DEAD_A_FRAC,f_dead_vol=_h(n,5),f_dead_vol_se=_h(au,5),f_dead_vol_lo=av,f_dead_vol_cap=PP.W22_DEAD_VOL_FRAC,live_pairs_checked=K,live_fn=J,primal_mc_checked=G,primal_mc_fail=H,eig_err=_h(p,9))
def w47_lll_em(src,ae,aP,n,primes_data,T_):
	F=n._e(src);Y=next(i for i,l_ in c(F)if l_==aX);L,t=n._c([l_.replace(r'\()','')for l_ in F[Y:]if l_.endswith(':')or not l_.startswith('.')]);J=t[aN];K=t['w48_dq_p6_copy_ls64_asm']
	def _p64(bf,o,v):bf[o:o+8]=(v&AW).to_bytes(8,aV)
	def _u64(bf,o):v=R.from_bytes(bf[o:o+8],aV);return v-(1<<64)if v>=(1<<63)else v
	def _mkG(wa,wb):
		a=bytearray(ag);b=[[wa*ae[i][j]if i<6 and j<6 else(wb*ae[i-6][j-6]if i>=6 and j>=6 else 0)for j in A(12)]for i in A(12)]
		for i in A(12):
			for j in A(12):c=(wa*ae[i][j]+512)>>10 if i<6 and j<6 else((wb*ae[i-6][j-6]+512)>>10 if i>=6 and j>=6 else 0);_p64(a,(i*12+j)*8,c);_p64(a,1152+(i*12+j)*8,b[i][j])
		return a,b
	D,f=_mkG(1764,1000);B,_=_mkG(3528,1000);z,_=_mkG(1764,2000)
	def _run(col0=G,Bin=G,gb=D,sk=0,x4v=0,swk=G):
		bf=bytearray(0x20000);bf[ai:0x3000]=gb
		if swk is not G:bf[aj:0x7000]=swk
		if sk:
			for i in A(12):
				for j in A(12):_p64(bf,ag+i*128+j*8,Bin[i][j])
		else:
			for i in A(12):v=col0[i]&((1<<128)-1);_p64(bf,aK+i*16,v&AW);_p64(bf,0x3808+i*16,v>>64)
		a=n.Em(L,bf,ps=4,r0=X);cn_=[(r_,(0xCAFE<<48)|r_)for r_ in A(19,30)]
		for r_,v_ in cn_:a.x[r_]=v_
		a.x[0],a.x[1],a.x[2],a.x[3],a.x[4],a.x[30],a.x[31]=ag,ai,aj,sk,(aK if not sk else x4v),X,aD
		c=a.run(pc=J,mx=5000000);b=[[_u64(bf,ag+i*128+j*8)for j in A(12)]for i in A(12)];return c,b,bytes(bf[aj:0x7000]),(a.x[31]==aD and A2(a.x[r_]==v_ for r_,v_ in cn_))
	def _cp(p6f,wkl):b=bytearray(0x10000);a=n.Em(L,b,ps=4,r0=X);a.x[0],a.x[1],a.x[2],a.x[3],a.x[4],a.x[5],a.x[30],a.x[31]=ag,ai,p6f,wkl,aj,0x6000,X,0xf000;return a.run(pc=K)
	a=2*_cp(0,36)+2*_cp(0,0)+7*_cp(1,40)+4000
	def _det(mat):
		a=[r_[:]for r_ in mat];e=1;g=1
		for b in A(12):
			if a[b][b]==0:
				for r_ in A(b+1,12):
					if a[r_][b]!=0:a[b],a[r_]=a[r_],a[b];e=-e;break
				else:return 0
			f=a[b][b]
			for c in A(b+1,12):
				for d in A(b+1,12):a[c][d]=(a[c][d]*f-a[c][b]*a[b][d])//g
			g=f
		return e*a[11][11]
	e=U;u=0.;d=0.
	for b,V,col0 in primes_data:
		k,H,s,N=_run(col0=col0,gb=D,sk=0);l,w,_,O=_run(Bin=H,gb=B,sk=3,swk=s);m,g,_,P=_run(Bin=w,gb=D,sk=1);p,x,_,Q=_run(Bin=H,gb=z,sk=4,swk=s);q,h,_,S=_run(Bin=x,gb=D,sk=1);bf=[r_[:]for r_ in H];bf[1]=[bf[0][q_]+bf[1][q_]for q_ in A(12)];bf.insert(0,bf.pop(1));r,y,_,W=_run(Bin=bf,gb=D,sk=2,x4v=1,swk=s);e&=(N and O and P and Q and S and W)
		for I in(H,y,g,h):_,M,_=T_.dR(I,f,12);e&=A2(E(row[c_]*V[c_]for c_ in A(12))%b==0 for row in I)and T(_det(I))==b and E(1 for i_ in A(12)if M[i_+1]>=aP*M[i_])==0
		u+=k/C(primes_data);d+=(l+m+p+q+7*r+a)/C(primes_data)
	return e,u,d
