_q0=bytearray
W59_MANIFEST={'tag':'v7000-honest-9dslab','boot_n_gates':9,'boot_tau1':1287.5,'lf':68.0,'lg':68.25,'exc':0.00291,'ra_phys':295.24,'i4':83.48,'nc27':1.08e-9,'z9_lo':39.5,'z9_hi':50.5,'z9_ns':11,'z9_l':2.25192,'z9_n':2.53289,'z9_v':4.31802,'z9_hl':5.25296,'z9_hn':5.96748,'z9_hv':8.30403,'w27_lo':3.11037,'w27_hi':4.61359,'fy':3.62901,'h9':5.59957,'gb':5.32756,'hd':7.75239,'c415':4.44367,'c410':4.4276,'c39':4.36699,'wit_sha16':'8d7548e7f3b3b32f','w29_sha16':'ec5718856097f57d','clat_sha16':'8210bcec771c6ea5','w27_sha16':'2f830816399a88e7','rb_sha64':'8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3','boot_sha64':'8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa','score_node_s':'63.894'};W57_MANIFEST=W55_MANIFEST=W53_MANIFEST=W59_MANIFEST
W51_MANIFEST=W49_MANIFEST=W53_MANIFEST;be=W53_MANIFEST['tag'];bg=W51_MANIFEST['clat_sha16'];bj=W51_MANIFEST['w29_sha16']
a0=1.05;a2=4096;a6=8192;a8=.175;a9=3072.;b9='leaf64_di';ba='smulh x16,';bb='leaf64_lo';bc='w58_ntt_'
b4=tuple;b5=bool;b6=range;b7=enumerate;X=0xdead0000;ag=0x1000;ai=0x2000;aj=0x4000;ak=0x1200;aD=0x1e000;aF=2000000;aJ=3.745;aK=0x3800;aL=0x3e000;aM='CDQ32K(50M,B=2,G6,U12)';aN='w48_hnf_lll12_ls64_asm';aO='_w11_4step_tr8x8_fast';aQ='_w20_srt_leaf_198_asm';aR='_w20_srt_leaf_383_asm';aS='w52_pw_mul_shoup_fan4';aT='_w10_4ary_oprun_dit2';aU='_w10_4ary_zpad_dif2';aV='little';aW='w52_ntt_';aX='.Lw48_div128_rnd:';aY='ascii';aZ='score_numerator';b0='_w15_r3_dit_x8';b1='t4_geom';b2='<8Q';b3='pool_quad'
_h=round;_a='machine_total_log2';_d='list_node_log2';_e='emitter_log2';_f='f_node_log2';v=zip;n=pow;l=dict;A2=all;AD=any;T=abs;R=int;U=True;N=False;G=None;E=sum;C=len;A=b6;c=b7;import stor_bound as AL,random,re;from pathlib import Path;import model_bn254_v6 as M;AW=(1<<64)-1
bh=random.Random
b8=re.search
def JF():
	W=M.load_data()[b3]
	if M.Ik is G:M._b([1,0,0,0,0,0],[0,1,0,0,0,0])
	K=M.Ik
	def D(u,v):return[E(u[B]*v[C]*K[B][C][D]for B in A(6)for C in A(6))for D in A(6)]
	def F(v):return[[E(v[A]*K[A][B][C]for A in A(6))for C in A(6)]for B in A(6)]
	def L(d):
		B=[A[:]for A in d];I=1;E=0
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
def KA(d):e=Path(d)/'kernels_w11_dmr.s';g=e.read_text(encoding=aY);a=AL.main(w27_slab8d=False);b=b8(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',g,re.S);c=b5(b and('LD64'in b.group(1)or'ld64b'in b.group(1))and'staddb'in b.group(1)and not b8(r'\b[xw]18\b',b.group(1)));f=b5(a['ok']and a[_e]<64. and a[_d]<64. and a[_f]<64. and a[_a]<100. and c);return l(ok=f,emitter_log2=_h(a[_e],4),list_node_log2=_h(a[_d],4),f_node_log2=_h(a[_f],4),machine_total_log2=_h(a[_a],4),drain_asm_ok=c)
def w52_cof_emu(_S,u,C,_j,_k,_w,_x,_z,_A,gb,_y,_B,_e=G,_h=G,_i=G,_p=G,_C=G,_D=G,_m158=G):
	F=bh(20261226);f=AW;c0=X;I=AL._e(_S[:_S.index('\n.purgem z\n')]);P5,L5=AL._c([a.replace(r'\()','')for a in I if a.endswith(':')or not a.startswith('.')]);h=U;sf='_ls64_asm'
	for s in(aO,b0,aU,aT,aS):_H=I.index(s+sf+':');bd=I[_H:I.index('ret',_H)+1];h&=(not AD(a.startswith('smulh ')for a in bd)and AD(a.startswith('umulh ')for a in bd))
	m=_q0(0x40000);g=lambda o:R.from_bytes(m[o:o+8],aV);w=lambda a,b:m.__setitem__(slice(a,a+8),(b&f).to_bytes(8,aV))
	def rn(g,e,h=0x3f000):
		a=AL.Em(P5,m,ps=4,r0=c0)
		for d,b in c(e):a.x[d]=b&f
		a.x[30],a.x[31]=c0,h;return a.run(pc=L5[g+sf],mx=aF)
	ct=lambda a,q:(a%q)-q if(a%q)>q//2 else a%q;wb=lambda a,q:(2*(a<<64)+q)//(2*q);Q=lambda q:next(z for z in A(2,200)if n(z,(q-1)//2,q)!=1 and n(z,(q-1)//3,q)!=1);s6=lambda a:a-(1<<64)if a>=(1<<63)else a;R_=F.randrange;K=A(8);p,B2,B4,B6,B8,BA,BC,BE,H,_g,_Q=ag,ai,aj,0x6000,0x8000,0xA000,0xC000,0xE000,0x10000,0x14000,0x18000
	def _r8(vc,d,q_):
		x=[a%q_ for a in vc]
		for i,b in((0,4),(1,5),(2,6),(3,7)):c=(x[b]*d[0])%q_;x[i],x[b]=(-(x[i]+c))%q_,(x[i]-c)%q_
		for i,b,e in((4,6,d[1]),(5,7,d[1]),(0,2,d[2]),(1,3,d[2])):c=(x[b]*e)%q_;x[i],x[b]=(c-x[i])%q_,(x[i]+c)%q_
		for(i,b),e in v(((6,7),(4,5),(2,3),(0,1)),d[3:]):c=(x[b]*e)%q_;x[i],x[b]=(-(x[i]+c))%q_,(x[i]-c)%q_
		return[x[7-a]for a in K]
	def _wt(b,d,e):
		for i,a in c(d[3:]+d[:3]):w(b+16*i,a);w(b+8+16*i,wb(a,e))
	for s,q,b_,W,N,P in(('r8_di',u[13],3.6,0,_j[0],_j[1]),('r8_di_out',u[13],3.6,1,_j[0]+.35,_j[1]+.35),('r8_hi',C[0],2.85,0,_k[0],_k[1]),('r8_hi_out',C[0],2.85,1,_k[0]+.35,_k[1]+.35)):
		z=Q(q);ws=[ct(n(z,(q-1)//8*a,q),q)for a in A(1,8)];B=wb(1,q);d={};bq=R(b_*q);_wt(p,ws,q)
		for nt in(1,3):
			vs=[[R((-1)**((ri+a)&1)*b_*q)for a in K]if ti==0 and ri<4 else[R_(-bq,bq+1)for _ in K]for ti in A(nt)for ri in K]
			for ti in A(nt):
				for ri in K:
					for ci in K:w(B2+ti*512+ri*64+ci*8,vs[ti*8+ri][ci])
			d[nt]=rn(aW+s,(B6,B2,nt,q,B,p),0xf000)
			for ti in A(nt):
				for ri in K:
					_2=_r8(vs[ti*8+ri],ws,q)
					for l in K:rv=g(B6+ti*512+l*64+ri*8);h&=((rv if W else s6(rv))%q==_2[l])and(not W or rv<7*q)
		k=(d[3]-d[1])/2.;h&=(k/192.*a0<=N and(k+60.)/192.*a0<=P)
	if _e is not G:
		for _pf,s,q,b_,W,N,P in(((aW,'r64_lo',u[9],3.825,0,_e[0],_e[1]),(aW,'r64_lo_out',u[9],3.825,1,_e[0]+a8,_e[1]+a8),(aW,'r64_di',u[13],aJ,0,_h[0],_h[1]),(aW,'r64_di_out',u[13],aJ,1,_h[0]+a8,_h[1]+a8),(aW,'r64_hi',C[0],2.74,0,_i[0],_i[1]),(aW,'r64_hi_out',C[0],2.74,1,_i[0]+a8,_i[1]+a8))+(tuple(t for _uq in(u[10],u[11],u[12])for t in(('w55_ntt_','r64_mid158',_uq,aJ,0,_m158[0],_m158[1]),('w55_ntt_','r64_mid158_out',_uq,aJ,1,_m158[0]+a8,_m158[1]+a8)))if _m158 is not G else())):
			z=Q(q);aa=[ct(n(z,(q-1)//8*a,q),q)for a in A(1,8)];a4=[[ct(n(z,((q-1)//64*(a*(ci+1)))%(q-1),q),q)for a in A(1,8)]for ci in K];B=wb(1,q);d={};bq=R(b_*q);_wt(p,aa,q)
			for ci in K:_wt(ak+ci*128,a4[ci],q)
			for nb in(1,2):
				nt=nb*8;tl=[[[bq if ti==0 and ri<2 else -bq if ti==0 and ri<4 else R((-1)**((ri+a)&1)*b_*q)for a in K]if ti==0 and ri<6 else[R_(-bq,bq+1)for _ in K]for ri in K]for ti in A(nt)]
				for ti in A(nt):
					for ri in K:
						for ci in K:w(B2+ti*512+ri*64+ci*8,tl[ti][ri][ci])
				d[nb]=rn(_pf+s,(B8,B2,nb,q,B,p,ak),aD)
				for ti in A(nt):
					ro=[_r8(tl[ti][a],aa,q)for a in K]
					for k0 in K:
						_1=_r8([ro[a][k0]for a in K],a4[k0],q)
						for k1 in K:rv=g(B8+ti*512+k0*64+k1*8);h&=((rv if W else s6(rv))%q==_1[7-k1])and(not W or rv<7*q)
			k=d[2]-d[1];h&=(k/a9*a0<=N and(k+900.)/a9*a0<=P)
		for _pf,s,q,b_ in(((aW,'r64_lo',u[9],3.825),(aW,'r64_di',u[13],aJ),(aW,'r64_hi',C[0],2.74))+(tuple(('w55_ntt_','r64_mid158',_uq,aJ)for _uq in(u[10],u[11],u[12]))if _m158 is not G else())):
			B=wb(1,q);bq=R(b_*q)
			for _ in A(4):
				aa=[ct(R_(2,q-2),q)for _ in A(7)];a4=[[ct(R_(2,q-2),q)for _ in A(7)]for _ in K];_wt(p,aa,q);tl=[[R_(-bq,bq+1)for _ in K]for _ in K]
				for ci in K:_wt(ak+ci*128,a4[ci],q);[w(B2+a*64+ci*8,tl[a][ci])for a in K]
				rn(_pf+s,(B8,B2,1,q,B,p,ak),aD);ro=[_r8(tl[a],aa,q)for a in K];h&=A2(v_ not in(-1,0,1)for v_ in aa+[x for a in a4 for x in a])and A2(s6(g(B8+k0*64+k1*8))%q==_r8([ro[a][k0]for a in K],a4[k0],q)[7-k1]for k0 in K for k1 in K)
	if _p is not G:
		def _l8(vc,e,q_):
			b=[a%q_ for a in vc]
			for i,c in((0,4),(1,5),(2,6),(3,7),(4,6),(5,7)):b[i],b[c]=(b[i]-b[c])%q_,(b[i]+b[c])%q_
			for i,c in((0,2),(1,3)):d=b[c]*e[0]%q_;b[i],b[c]=(d-b[i])%q_,(b[i]+d)%q_
			b[6],b[7]=(b[6]-b[7])%q_,(b[6]+b[7])%q_
			for(i,c),f in v(((4,5),(2,3),(0,1)),e):d=b[c]*f%q_;b[i],b[c]=(d-b[i])%q_,(b[i]+d)%q_
			return b
		ah=(0,4,2,6,1,5,3,7);ar=(1,1,1,-1,1,-1,-1,1);ap=(2,6,0,4,3,7,1,5);at=(-1,1,1,-1,1,-1,-1,1)
		for s,q,b_,ao,N,P in((bb,u[12],1.8,aJ,_p[0],_p[1]),(b9,u[13],1.8,aJ,_C[0],_C[1]),('leaf64_hi',C[0],1.9,2.74,_D[0],_D[1])):
			af=n(Q(q),(q-1)//64,q);w8=n(af,8,q);an=(ct(n(w8,2,q),q),ct(w8,q),ct(n(w8,3,q),q));B=wb(1,q);bq=R(b_*q);d={};a4=[]
			for i,v_ in c(an):w(p+16*i,v_);w(p+8+16*i,wb(v_,q))
			for mi,k0 in c(ah):al=n(af,k0,q);_K=[ct(a,q)for a in(n(al,4,q),n(al,2,q)*n(w8,2,q)%q,n(al,2,q),al*w8%q,al*n(w8,3,q)%q,al,al*n(w8,2,q)%q)];a4.append(_K);_wt(ak+mi*128,_K,q)
			for nb,_P in((1,aD),(2,0x1e010),(1,0x1e020),(1,0x1e030)):
				nt=nb*8;aq=[R(.99*q),R(.99*q),0,0,0,0,0,0];tl=[[[bq-1 if ti==0 and ri<2 else 0 if ti==0 and ri<4 else(bq-1 if((ri+a)&1)==0 else 0)for a in K]if ti==0 and ri<6 else[R(1.499*q)if(((0x46 if(0x5e>>ri)&1 else 0x11)>>a)&1)else R(.499*q)for a in K]if ti==1 else(aq if ri in(0,2,4,6)else[0]*8)if ti==2 else[R_(0,bq)for _ in K]for ri in K]for ti in A(nt)]
				for ti in A(nt):
					for ri in K:[w(B2+ti*512+ri*64+a*8,tl[ti][ri][a])for a in K]
				e_=AL.Em(P5,m,ps=4,r0=c0);cn=[(a,(0xCAFE<<48)|a)for a in A(19,30)]
				for r,v_ in cn:e_.x[r]=v_
				for _4,v_ in c((B8,B2,nb,q,B,p,ak)):e_.x[_4]=v_&f
				e_.x[30],e_.x[31]=c0,_P;d.setdefault(nb,e_.run(pc=L5[bc+s+sf],mx=aF));h&=(e_.x[31]==_P and A2(e_.x[a]==b for a,b in cn))
				for ti in A(nt):
					ro=[_l8(tl[ti][a],an,q)for a in K];h&=A2((rv:=s6(g(B8+ti*512+mi*64+k1*8)))%q==_r8([ro[a][7-mi]for a in K],a4[mi],q)[7-k1]and T(rv)<=ao*q for mi in K for k1 in K)
					if ti==0 and nb==1:h&=A2(s6(g(B8+mi*64+k1*8))%q==(ar[mi]*at[k1]*E(tl[0][b][a]*n(af,((b+8*a)*(8*ap[k1]+ah[mi]))%64,q)for b in K for a in K))%q for mi in K for k1 in K)
			if s in(bb,b9):
				from fractions import Fraction as F_
				a5=[z.replace(r'\()','')for z in I if z.endswith(':')or not z.startswith('.')];_F=a5.index(bc+s+sf+':');s1=a5.index('ret',_F);s2=a5.index('add x27,x30,#64',_F);_q=[i for i in A(s2,s1)if a5[i]=='ld64b x0,[x27]'];h&=(len(_q)==64)
				dc=F_(1)-F_(B*q,1<<64);ew=F_(q,2<<64);L=lambda a,b:(a[0]+b[0],a[1]+b[1]);y=lambda a,b:(a[0]-b[1],a[1]-b[0]);ab=lambda a:max(T(a[0]),T(a[1]));_o=lambda a:(min(F_(0),a[0]*dc,a[1]*dc),F_(1)+max(F_(0),a[0]*dc,a[1]*dc));_r=lambda b:(-ab(b)*ew,F_(1)+ab(b)*ew);x=[(F_(0),F_(9,5))]*8
				for i,j in((0,4),(1,5),(2,6),(3,7),(4,6),(5,7)):x[i],x[j]=y(x[i],x[j]),L(x[i],x[j])
				for i,j in((0,2),(1,3)):r=_r(x[j]);x[i],x[j]=y(r,x[i]),L(x[i],r)
				x[6],x[7]=_o(x[6]),_o(x[7]);x[6],x[7]=y(x[6],x[7]),L(x[6],x[7])
				for i,j in((4,5),(2,3),(0,1)):r=_r(x[j]);x[i],x[j]=y(r,x[i]),L(x[i],r)
				for mi in K:
					_c=a5[_q[mi*8]+2:a5.index('st64b x0,[x29]',_q[mi*8]+2)];y_=[x[7-mi]]*8;O=ab(x[7-mi]);i=0
					while i<len(_c):
						ln=_c[i];S=_c[i+1]if i+1<len(_c)else'';_l=ln.split(',')
						if ln[:10]==ba and S[:5]=='msub 'and S.endswith(',x16,x19,'+_l[1]):r=R(_l[1][1:]);y_[r]=_o(y_[r]);i+=2
						elif ln[:10]==ba and i+3<len(_c)and S[:9]in('madd x17,','msub x17,'):M,a1=R(_l[1][1:]),R(S.split(',')[3][1:]);r=_r(y_[M]);y_[a1],y_[M]=(y(r,y_[a1]),L(y_[a1],r))if S[1]=='a'else(y((-y_[a1][1],-y_[a1][0]),r),y(y_[a1],r));i+=4
						elif ln[:4]in('sub ','add ')and S.endswith(',lsl #1'):_,a1,M=[R(t[1:])for t in ln[4:].split(',')];V=L(y_[a1],y_[M]);y_[a1],y_[M]=((-V[1],-V[0]),y(y_[a1],y_[M]))if ln[0]=='s'else(y(y_[M],y_[a1]),V);i+=2
						elif ln[:4]=='add 'and(',x19,lsl #'in ln or ln.endswith(',x19')):_v=R(_l[0][5:]);_I=F_(1<<R(ln.split('#')[1]))if'#'in ln else F_(1);y_[_v]=L(y_[_v],(_I,_I));i+=1
						else:h=N;break
						O=max(O,max(ab(a)for a in y_))
					_E=max(ab(a)for a in y_);h&=(O<F_(1<<63,q)and(_E<=F_(26,10)if mi==0 else _E<=F_(365,100)and O<=F_(65 if s==b9 else 75,10)))
			k=d[2]-d[1];h&=(k/a9*a0<=N and(k+900.)/a9*a0<=P)
	for s,q,b_,N,P in(('leaf8_di',u[13],1.8,_w[0]-.35,_w[1]-.35),('leaf8_hi',C[0],1.9,_x[0]-.35,_x[1]-.35)):
		z=Q(q);w8=n(z,(q-1)//8,q);ws=(ct(n(w8,2,q),q),ct(w8,q),ct(n(w8,3,q),q));d={};bq=R(b_*q)
		for i,v_ in c(ws):w(p+16*i,v_);w(p+8+16*i,wb(v_,q))
		w(p+48,wb(1,q))
		for nb in(1,9):
			vs=[[bq-1]*8 if bi==0 else[R_(0,bq)for _ in K]for bi in A(nb)]
			for bi in A(nb):
				for l in K:w(B2+bi*64+l*8,vs[bi][l])
			d[nb]=rn(aW+s,(B2,nb,q,p),0xf000)
			for bi in A(nb):
				x=[a%q for a in vs[bi]]
				for i,j in((0,4),(1,5),(2,6),(3,7),(4,6),(5,7)):x[i],x[j]=(x[i]-x[j])%q,(x[i]+x[j])%q
				for i,j in((0,2),(1,3)):t=(x[j]*ws[0])%q;x[i],x[j]=(t-x[i])%q,(x[i]+t)%q
				x[6],x[7]=(x[6]-x[7])%q,(x[6]+x[7])%q
				for(i,j),v_ in v(((4,5),(2,3),(0,1)),ws):t=(x[j]*v_)%q;x[i],x[j]=(t-x[i])%q,(x[i]+t)%q
				h&=A2(s6(g(B2+bi*64+a*8))%q==x[a]for a in K)
		k=(d[9]-d[1])/8.;h&=(k/24.*a0<=N and(k+6.)/24.*a0<=P)
	for q,_0 in((u[13],6.62),(C[0],6.85)):
		qu=(1<<64)//q;d={};a3=R(_0*q)
		for nt in(1,3):
			AA=[[R_(0,a3)for _ in A(8*nt)]for _ in K];AA[0][0]=a3-1;WW=[[R_(1,q)for _ in K]for _ in A(8*nt)]
			for ri in K:
				for ci in A(8*nt):w(B2+(ri*8*nt+ci)*8,AA[ri][ci]);w(H+(ci*8+ri)*8,WW[ci][ri]);w(_g+(ci*8+ri)*8,(WW[ci][ri]<<64)//q)
			d[nt]=rn(aO,(B8,B2,64*nt,64,q,H,_g,nt));h&=A2((gv:=g(B8+a*64+b*8))%q==(AA[b][a]*WW[a][b])%q and gv<2*q for a in A(8*nt)for b in K)
		k=(d[3]-d[1])/2.;h&=(k/64.*a0<=gb[0]and(k+111.)/64.*a0<=gb[1]);d={}
		for nb in(8,16):
			AA=[R_(0,a3)for _ in A(8*nb)];AA[0]=a3-1;ws=[R_(1,q)for _ in A(nb)]
			for i,v_ in c(AA):w(B2+8*i,v_)
			for i,v_ in c(ws):w(H+16*i,v_);w(H+8+16*i,(v_<<64)//q)
			d[nb]=rn(aS,(B2,B8,BA,BC,BE,nb,q,H));h&=A2((gv:=g((B8,BA,BC,BE)[a&3]+(a>>2)*64+8*b))%q==(AA[a*8+b]*ws[a])%q and gv<2*q for a in A(nb)for b in K)
		k=(d[16]-d[8])/2.;h&=(k/32.*a0<=_y[0]and(k+30.)/32.*a0<=_y[1]);z=Q(q);Z=n(z,(q-1)//3,q);D=n(Z,2,q);_f=(q+1)//2;_t,_u=R_(1,q),R_(1,q)
		for i,v_ in c(((_t*_f)%q,(_u*_f)%q,(Z-D)%q)):w(p+16*i,v_);w(p+8+16*i,(v_<<64)//q)
		w(p+48,qu);d={};wh=((_t*_f)%q,(_u*_f)%q);_V=(Z-D)%q;wd=[(x<<64)//q for x in wh];_R=(_V<<64)//q;iw=[n(x,-1,q)for x in wh];_Z=max((((a<<64)//qu)-1 for a in A(1,10)if((a<<64)//qu)-1<a3),key=lambda x:x-((x*qu)>>64)*q);O=lambda t,j:min(((t%q)*iw[j]%q+a*q for a in A(7)if(t%q)*iw[j]%q+a*q<a3),key=lambda x:T(x*wh[j]-((x*wd[j])>>64)*q-t));_d=[]
		for _3,_T,_U in((2.95,1,100),(2.05,2,-100)):_W=((((R(_3*q)*_R)>>64)<<64)//_R)-1;_G=((_T<<64)//qu)+_U;V=(_G+_W-2*q)//2;_d.append((O(V,0),O(_G-V,1)))
		for nb in(1,3):
			Y=nb*64;J,_a,_b=[[R_(0,a3)for _ in A(8*nb)]for _ in A(3)];J[0]=_a[0]=_b[0]=a3-1;J[1],_a[1],_b[1]=_Z,_d[0][0],_d[0][1];J[2],_a[2],_b[2]=0,_d[1][0],_d[1][1]
			for l in A(8*nb):w(B2+8*l,J[l]);w(B2+Y+8*l,_a[l]);w(B2+2*Y+8*l,_b[l])
			d[nb]=rn(b0,(B2,nb,Y,q,p))
			for l in A(8*nb):_L,_M,_N=g(B2+8*l),g(B2+Y+8*l),g(B2+2*Y+8*l);_n,_s=(_a[l]*_t)%q,(_b[l]*_u)%q;h&=(_L<6*q and _M<6*q and _N<6*q and _L%q==(J[l]+_n+_s)%q and{_M%q,_N%q}=={(J[l]+Z*_n+D*_s)%q,(J[l]+D*_n+Z*_s)%q})
		k=(d[3]-d[1])/2.;h&=(k/8.*a0<=_B[0]and(k+24.)/8.*a0<=_B[1]);d={};_m={}
		for nb in(1,5):
			XX=[R_(0,R(1.9*q))for _ in A(8*nb)];XX[0]=R(1.9*q)-1;W1,W2,W3=[[R_(1,q)for _ in A(8*nb)]for _ in A(3)]
			for i in A(8*nb):
				w(BA+8*i,XX[i])
				for _J,WW in((H,W1),(_g,W2),(_Q,W3)):w(_J+16*i,WW[i]);w(_J+8+16*i,(WW[i]<<64)//q)
			w(aL,_g);w(0x3e008,_Q);d[nb]=rn(aU,(B2,B4,B6,B8,BA,nb,q,H),aL);h&=A2(g(B2+8*i)==XX[i]and A2(g(b+8*i)%q==(XX[i]*a[i])%q for b,a in((B4,W1),(B6,W2),(B8,W3)))for i in A(8*nb));B0,ac,ae,B3=[[R_(0,a3)for _ in A(8*nb)]for _ in A(4)];B0[0]=ac[0]=ae[0]=B3[0]=a3-1
			for i in A(8*nb):
				for _X,_Y in((B4,B0),(B6,ac),(B8,ae),(BA,B3)):w(_X+8*i,_Y[i])
			w(0x3e010,qu);_m[nb]=rn(aT,(B2,B4,B6,B8,BA,nb,q,H),aL);h&=A2(g(B2+8*i)%q==(B0[i]+ac[i]*W1[i]+ae[i]*W2[i]+B3[i]*W3[i])%q for i in A(8*nb))
		k=(d[5]-d[1])/4.;_O=(_m[5]-_m[1])/4.;h&=(k/32.*a0<=_z[0]and(k+27.)/32.*a0<=_z[1]and _O/32.*a0<=_A[0]and(_O+24.)/32.*a0<=_A[1])
	return b5(h)
def w52_b15_unfold_emu(SB,P7,L7,F,C_,G8,c0):
	R=F.randrange
	def _uz(z,m,x,o=0):
		s=U;L=0.;I=0;P=((0,0),(0,a2),(0,a6))if o==0 else((0,0),(1,0),(2,a2),(3,a6))if o==1 else((0,0),(1,a2),(2,a6),(3,a6))
		for f,i,w,M in((1009,2048,0.,313),(1009,2048,0.,419),(1009,2048,0.,617),(1009,2048,0.,733),(101,73,.2,0),(257,131,.1,0)):
			cb=_q0(0x60000);t,l,B,O,n,e=0x600,0x700,0x800,ag,0x28000,0x40000;y=12288 if x else a2;u=M if M else R(1,f//2+1);p=R(1,25);q=0;r=[O+k*aj for k in A(m)];C=[[[]for _ in A(f)]for _ in A(m)]
			for b in A(m):
				for j in A(f):
					if w>0 and F.random()<w:
						J=F.choice((1,2,8,11));E=[e+R(a2)for _ in A(J)];S=q
						for d in E:cb[n+8*q:n+8*q+8]=C_(d);q+=1
						cb[r[b]+8*j:r[b]+8*j+8]=C_((S<<16)|J);C[b][j]=E
			h=_q0(y);a=SB.Em(P7,cb,ps=4,r0=c0)
			if m==1:a.x[4]=r[0]
			else:
				for b,d in c(r):cb[B+8*b:B+8*b+8]=C_(d)
				a.x[4]=B
			if not x:
				D=R(f);g=D
				for _ in A(i):
					for b in A(m):
						for d in C[b][g]:h[d-e]=(h[d-e]+p)&255
					g=(g+u)%f
				a.x[0],a.x[1],a.x[2],a.x[3],a.x[5],a.x[6],a.x[30],a.x[31]=D,u,f,i,n,p,c0,0x5fff0;K=a.run(pc=L7[z],mx=aF);s&=(a.x[0]==g and cb[e:e+y]==h)
			else:
				cb[l:l+8]=C_(a2);cb[l+8:l+16]=C_(a6);G=[R(f)for _ in A(3)];g=list(G)
				for k,j in c(G):cb[t+8*k:t+8*k+8]=C_(j)
				N=(0,1,2)if o==0 else(0,0,1,2)if o==1 else(0,1,2,2)
				for _ in A(i):
					for(b,H),Q in v(P,N):
						for d in C[b][g[Q]]:h[d-e+H]=(h[d-e+H]+p)&255
					g=[(a+u)%f for a in g]
				a.x[0],a.x[1],a.x[2],a.x[3],a.x[5],a.x[6],a.x[7],a.x[30],a.x[31]=t,u,f,i,n,l,p,c0,0x5fff0;K=a.run(pc=L7[z],mx=aF);s&=([G8(cb,t+8*k)for k in A(3)]==g and cb[e:e+y]==h)
			if w==0.:L+=K/((6. if x else 2.)*i)*a0;I+=1
		return s,L/I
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
			m=_q0(1048576);o=65536;e=[0]*256;z=[0];f=[]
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
			for t in(1,2):n=_q0(m);a=S.Em(M,n,ps=4,r0=X);a.x[0],a.x[1],a.x[2],a.x[3],a.x[30],a.x[31]=262144,t,65536,3,X,61440;c+=[a.run(pc=H[s])]
			w&=(list(n[393216:393472])==e and c[1]-c[0]-4==_V._t8c(y,p))
	return w
def w56_srt_dl_emu(P4,L4,_a,_rn,Y,T,Z,aa,q):
	r=aa.load_data
	import math as m,v20_lat_b2 as V
	F=bh(20261227);S=F.randrange;f=AW;ok=U;B=aV
	def np(x):
		x|=1
		while not aa.LE(x):x+=2
		return x
	def ck(W,c,j,lb,o,l):
		nonlocal ok;g=0
		for i in A(4):
			e,h=np(S(1<<c,1<<(c+1))),np(S(1<<c,1<<(c+1)));a=e*h*(7 if(W==4 and i==0)else 5 if W==4 else(S(1<<36,1<<38)|1))
			while a.bit_length()>j or a%2==0:a=e*h*(3 if W==4 else(S(1<<34,1<<36)|1))
			b=S(1,a)
			if i%2==0:b=b//e*e
			p=(-n(a&f,-1,1<<64))&f;r=b*n(2,64*W,a)%a;d={}
			for k in A(W):d[a2+8*k]=(a>>(64*k))&f;d[a6+8*k]=(r>>(64*k))&f
			q,s=_rn(P4,d,L4[lb],(12288,a2,a6,p));ok&=(E(d.get(12288+8*k,0)<<(64*k)for k in A(W))==m.gcd(n(b,o,a),a));g=max(g,q)
		ok&=(g*a0<=l)
	ck(4,96,202,aQ,4,Y);ck(6,170,383,aR,64,T);C=q._e(_a);Q=next(i for i,l in c(C)if l==aX);h,g=q._c([l.replace(r'\()','')for l in C[Q:]if l.endswith(':')or not l.startswith('.')]);I=aa._a(r()[b1])[0];p=0x501df670e34888029;e=next(s for s in V.Y(p)if(-((aa._g+1)*V._N(aa._l,s,p)+2)%p)and V.Ic(n(-((aa._g+1)*V._N(aa._l,s,p)+2)%p,-1,p),p)>0);O=V.Ic(n(-((aa._g+1)*V._N(aa._l,e,p)+2)%p,-1,p),p);L=n(3,-1,p);D=[1]
	for u in A(5):D.append(D[-1]*e%p)
	t=[E(aa._w[j][i]*D[i]for i in A(6))*L%p for j in A(6)];t+=[(-O*x)%p for x in t];J=n(t[0],-1,p);M=p>>1;_b=[p]+[((-t[j]*J)%p)-(p if((-t[j]*J)%p)>M else 0)for j in A(1,12)];w=bytearray(b'\x5a'*0x20000);b=[[1764*I[i][j]if i<6 and j<6 else(1000*I[i-6][j-6]if i>=6 and j>=6 else 0)for j in A(12)]for i in A(12)]
	for i in A(12):
		for j in A(12):w[ai+(i*12+j)*8:ai+(i*12+j)*8+8]=(((b[i][j]+512)>>10)&f).to_bytes(8,B);w[0x2480+(i*12+j)*8:0x2480+(i*12+j)*8+8]=(b[i][j]&f).to_bytes(8,B)
	for i in A(12):v=_b[i]&((1<<128)-1);w[aK+16*i:0x3808+16*i]=(v&f).to_bytes(8,B);w[0x3808+16*i:0x3810+16*i]=(v>>64).to_bytes(8,B)
	a=q.Em(h,w,ps=4,r0=X);z=[(a,(0xCAFE<<48)|a)for a in A(19,30)]
	for _d,_e in z:a.x[_d]=_e
	a.x[0],a.x[1],a.x[2],a.x[3],a.x[4],a.x[30],a.x[31]=ag,ai,aj,0,aK,X,aD;_c=a.run(pc=g[aN],mx=5000000);ok&=(a.x[31]==aD and A2(a.x[b]==c for b,c in z));P=lambda o:(v-(1<<64)if(v:=R.from_bytes(w[o:o+8],B))>=(1<<63)else v);H=[[P(ag+i*128+j*8)for j in A(12)]for i in A(12)];K=R(round(1764*V.RA_PHYS**2*aa._a(r()[b1])[5]));u,y,N=V.dR(H,b,12);G=[y[i+1]/y[i]for i in A(12)];import desc_w2 as _D;Og=_q0(0x1000);_ti=0;p8=lambda z,o,x:z.__setitem__(slice(o,o+8),(x&f).to_bytes(8,B))
	for i in A(12):p8(Og,i*104,1024);p8(Og,1152+i*104,1<<20)
	_I=[[1 if i==j else 0 for j in A(12)]for i in A(12)]
	for _bs,_cp in zip((48,54,58),_D.W59_LN_DF_CAPS):
		_io=0
		for _ in A(6):
			_p=np(S(1<<(_bs-1),1<<_bs));_bf=_q0(b'\x5a'*0x20000);_bf[ai:0x3000]=Og;p8(_bf,aK,_p);p8(_bf,0x3808,0);_V=[1]
			for i in A(1,12):_r=S(-(_p>>1),(_p>>1)+1);_V.append((-_r)%_p);_s=_r&((1<<128)-1);p8(_bf,aK+16*i,_s);p8(_bf,0x3808+16*i,_s>>64)
			_e=q.Em(h,_bf,ps=4,r0=X);_e.x[0],_e.x[1],_e.x[2],_e.x[3],_e.x[4],_e.x[30],_e.x[31]=ag,ai,aj,0,aK,X,aD;_io+=_e.run(pc=g[aN],mx=5000000)
			_B=[[R.from_bytes(_bf[ag+(r*16+c)*8:ag+(r*16+c+1)*8],B,signed=True)for c in A(12)]for r in A(12)]
			_,_y,_N=V.dR(_B,_I,12);_G=[_y[i+1]/_y[i]for i in A(12)]
			ok&=A2(E(_B[r][c]*_V[c]for c in A(12))%_p==0 for r in A(12))and _y[12]==_p*_p and A2(_v>0 for _v in _y)and A2(abs(_N[i][j]/_y[j+1])<=.501 for i in A(12)for j in A(i))and A2(_G[k]+E((_N[k][j]/_y[j+1])**2*_G[j]for j in A(x,k))>=(255./256.-1e-9)*_G[x]for k in A(1,12)for x in A(k))
		_ti+=_io;ok&=_io/6.*a0+12e3<=_cp*1.06
	ok&=_ti/18.*a0+12e3<=E(_D.W59_LN_DF_CAPS)/3.
	return b5(ok and a.x[0]==187 and A2(G[k]+E((N[k][j]/y[j+1])**2*G[j]for j in A(x,k))>=(255./256.)*G[x]for k in A(1,12)for x in A(k))and A2(E(rw[j]*t[j]for j in A(12))%p==0 for rw in H)and E(1 for i in A(12)if y[i+1]>=K*y[i])==0 and _c*a0<=Z and'.L8d_lp:'in C and y[1]<1764*p)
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
def w47_lll_em(W,ae,aP,n,k,x):
	F=n._e(W);Y=next(i for i,a in c(F)if a==aX);L,m=n._c([a.replace(r'\()','')for a in F[Y:]if a.endswith(':')or not a.startswith('.')]);J=m[aN];K=m['w48_dq_p6_copy_ls64_asm']
	def _p64(Z,o,v):Z[o:o+8]=(v&AW).to_bytes(8,aV)
	def _u64(Z,o):v=R.from_bytes(Z[o:o+8],aV);return v-(1<<64)if v>=(1<<63)else v
	def _mkG(Z,wb):
		a=_q0(ag);b=[[Z*ae[i][j]if i<6 and j<6 else(wb*ae[i-6][j-6]if i>=6 and j>=6 else 0)for j in A(12)]for i in A(12)]
		for i in A(12):
			for j in A(12):c=(Z*ae[i][j]+512)>>10 if i<6 and j<6 else((wb*ae[i-6][j-6]+512)>>10 if i>=6 and j>=6 else 0);_p64(a,(i*12+j)*8,c);_p64(a,1152+(i*12+j)*8,b[i][j])
		return a,b
	D,f=_mkG(1764,1000);q,h=_mkG(3528,1000);_d,h=_mkG(1764,2000)
	def _run(col0=G,Bin=G,gb=D,sk=0,x4v=0,swk=G):
		bf=_q0(0x20000);bf[ai:0x3000]=gb
		if swk is not G:bf[aj:0x7000]=swk
		if sk:
			for i in A(12):
				for j in A(12):_p64(bf,ag+i*128+j*8,Bin[i][j])
		else:
			for i in A(12):d=col0[i]&((1<<128)-1);_p64(bf,aK+i*16,d&AW);_p64(bf,0x3808+i*16,d>>64)
		a=n.Em(L,bf,ps=4,r0=X);cn_=[(a,(0xCAFE<<48)|a)for a in A(19,30)]
		for e,f in cn_:a.x[e]=f
		a.x[0],a.x[1],a.x[2],a.x[3],a.x[4],a.x[30],a.x[31]=ag,ai,aj,sk,(aK if not sk else x4v),X,aD;c=a.run(pc=J,mx=5000000);b=[[_u64(bf,ag+i*128+j*8)for j in A(12)]for i in A(12)];return c,b,bytes(bf[aj:0x7000]),(a.x[31]==aD and A2(a.x[b]==c for b,c in cn_))
	def _cp(c,d):b=_q0(0x10000);a=n.Em(L,b,ps=4,r0=X);a.x[0],a.x[1],a.x[2],a.x[3],a.x[4],a.x[5],a.x[30],a.x[31]=ag,ai,c,d,aj,0x6000,X,0xf000;return a.run(pc=K)
	a=2*_cp(0,36)+2*_cp(0,0)+7*_cp(1,40)+4000
	def _det(Z):
		a=[a[:]for a in Z];e=1;h=1
		for b in A(12):
			if a[b][b]==0:
				for g in A(b+1,12):
					if a[g][b]!=0:a[b],a[g]=a[g],a[b];e=-e;break
				else:return 0
			f=a[b][b]
			for c in A(b+1,12):
				for d in A(b+1,12):a[c][d]=(a[c][d]*f-a[c][b]*a[b][d])//h
			h=f
		return e*a[11][11]
	e=U;p=0.;d=0.
	for b,V,col0 in k:
		B,H,l,r=_run(col0=col0,gb=D,sk=0);N,_a,h,s=_run(Bin=H,gb=q,sk=3,swk=l);O,g,h,t=_run(Bin=_a,gb=D,sk=1);P,_b,h,u=_run(Bin=H,gb=_d,sk=4,swk=l);Q,z,h,w=_run(Bin=_b,gb=D,sk=1);bf=[a[:]for a in H];bf[1]=[bf[0][a]+bf[1][a]for a in A(12)];bf.insert(0,bf.pop(1));S,_c,h,y=_run(Bin=bf,gb=D,sk=2,x4v=1,swk=l);e&=(r and s and t and u and w and y)
		for I in(H,_c,g,z):h,M,h=x.dR(I,f,12);e&=A2(E(row[a]*V[a]for a in A(12))%b==0 for row in I)and T(_det(I))==b and E(1 for a in A(12)if M[a+1]>=aP*M[a])==0
		p+=B/C(k);d+=(N+O+P+Q+7*S+a)/C(k)
	return e,p,d


def w56_docs_sync(b,U,c,A):
    import json,math
    tag='v7000-honest-9dslab';claim=f"{float(U['claim']):.9f}"
    docs={n:(b/n).read_text(encoding='ascii') for n in ('proof.md','STORAGE.md','KERNELS.md')};proof=docs['proof.md'];storage=docs['STORAGE.md'];kernels=docs['KERNELS.md'];sub=json.loads((b/'submission.json').read_text(encoding='ascii'));statement=sub['claims'][0]['statement'];alltext='\n'.join(docs.values())+statement+sub.get('title','')
    ascii_ok=all(x<128 for n in ('proof.md','STORAGE.md','KERNELS.md','declared.json','submission.json') for x in (b/n).read_bytes()) and all(x<128 for p in b.glob('*.py') for x in p.read_bytes())
    scope=('arbitrary nonidentity' in proof and 'Q=O -> x=0' in proof and 'z=1 -> null' in proof and '12 coefficients' in proof and 'malformed' in proof)
    proof_tokens=('H-SC','H-FP','H3','H5-FB','SB.HL=350','NC37=1.08e-9','9D-Slab' if False else 'Nine-dimensional slab','Three-dimensional box','2x +-r','16 subshells','527 orbits','3,118','204','box3d_lookup_asm','slab9d_inner_asm','w5170','Nr=16','#5360','115/115','65/130','130/130','surp_raw','FIX-U','thm_a1_tele','JB4096','Buthe','187*3*2^51+1','1287.5','C*F<1e2','plain_dickman_rho','cz_minus_gamma','no_ls64_scalar','no_lse_scalar','conservative_lat_b2_plus10','conservative_srt_030_cap','fb_corr_2x')
    storage_tokens=('63.8936625291573','63.91888217422493','63.54927518385888','63.284142504744665','62.80736842916264','98.03358478248748','66.50515269101506','Ra = 295.24','8d7548e7f3b3b32f')
    kernel_tokens=('opt2_cone3_exact_asm','box3d_lookup_asm','slab9d_inner_asm','w5170_desc_direct_hit8' if False else 'w5170_la_row_tail_z6_ls64_asm','w30_polx_7d_get_stub_ptr','_w29_o4_fastpush_asm','17/(2*k3*k4*k5)','35/(2*16)','2,948','176')
    rows_ok=all(f'{k}={float(v):.9f}' in proof for k,v in U['rows'].items());score=sub['claims'][0]['score'];num=int(score['numerator']);den=int(score['denominator']);fraction_ok=den>0 and math.gcd(num,den)==1 and num*10**9==int(U['score_numerator'])*den
    clean=tag in alltext and claim in proof and claim in alltext and 'NC27' not in alltext and 'v6900' not in alltext and 'v6902' not in alltext and proof.count('sb >= 6')==1
    return bool(ascii_ok and scope and clean and rows_ok and fraction_ok and all(x in proof for x in proof_tokens) and all(x in storage for x in storage_tokens) and all(x in kernels for x in kernel_tokens) and 'CDQ32K(50M,B=2,G6,U12)' in statement)
