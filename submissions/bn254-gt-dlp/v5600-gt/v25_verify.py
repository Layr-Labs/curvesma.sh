aR=tuple;aS=bool;aT=range;aU=enumerate;X='CDQ32K(50M,B=2,G6,U12)';ag='w48_hnf_lll12_ls64_asm';ai='_w11_4step_tr8x8_fast';aj='_w20_srt_leaf_198_asm';ak='_w20_srt_leaf_383_asm';aD='w52_pw_mul_shoup_fan4';aF='_w10_4ary_oprun_dit2';aJ='_w10_4ary_zpad_dif2';aK='ascii';aL='score_numerator';aM='_w15_r3_dit_x8';aN='w52_ntt_';aO='t4_geom';aQ='little'
_h=round;_a='machine_total_log2';_d='list_node_log2';_e='emitter_log2';_f='f_node_log2';v=zip;n=pow;l=dict;A2=all;AD=any;T=abs;R=int;U=True;N=False;G=None;E=sum;C=len;A=aT;c=aU;import stor_bound as AL,random,re;from pathlib import Path;import model_bn254_v6 as M;AW=(1<<64)-1
def JF():
	W=M.load_data()['pool_quad']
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
def KA(d):e=Path(d)/'kernels_w11_dmr.s';g=e.read_text(encoding=aK);a=AL.main(w27_slab8d=U);b=re.search(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',g,re.S);c=aS(b and('LD64'in b.group(1)or'ld64b'in b.group(1))and'staddb'in b.group(1)and not re.search(r'\b[xw]18\b',b.group(1)));f=aS(a['ok']and a[_e]<64. and a[_d]<64. and a[_f]<64. and a[_a]<100. and c);return l(ok=f,emitter_log2=_h(a[_e],4),list_node_log2=_h(a[_d],4),f_node_log2=_h(a[_f],4),machine_total_log2=_h(a[_a],4),drain_asm_ok=c)
def w52_cof_emu(cq,H,Q14,u_di,u_hi,g3_di,g3_hi,g9,ga,gb,g5,gc,u64_lo=G,u64_di=G,u64_hi=G):
	F=random.Random(20261226);f=AW;c0=0xdead0000;I=AL._e(cq[:cq.index('\n.purgem z\n')]);P5,L5=AL._c([l_.replace(r'\()','')for l_ in I if l_.endswith(':')or not l_.startswith('.')]);k=U;sf='_ls64_asm'
	for C in(ai,aM,aJ,aF,aD):
		st=I.index(C+sf+':');bd=I[st:I.index('ret',st)+1];k&=(not AD(l_.startswith('smulh ')for l_ in bd)and AD(l_.startswith('umulh ')for l_ in bd))
	m=bytearray(0x40000);g=lambda o:R.from_bytes(m[o:o+8],aQ);w=lambda a,v_:m.__setitem__(slice(a,a+8),(v_&f).to_bytes(8,aQ))
	def rn(s,rg,sp=0x3f000):
		e=AL.Em(P5,m,ps=4,r0=c0)
		for k_,v_ in c(rg):e.x[k_]=v_&f
		e.x[30],e.x[31]=c0,sp;return e.run(pc=L5[s+sf],mx=2000000)
	ct=lambda v_,q:(v_%q)-q if(v_%q)>q//2 else v_%q;wb=lambda v_,q:(2*(v_<<64)+q)//(2*q);Q=lambda q:next(z for z in A(2,200)if n(z,(q-1)//2,q)!=1 and n(z,(q-1)//3,q)!=1);s6=lambda v_:v_-(1<<64)if v_>=(1<<63)else v_;R_=F.randrange;K=A(8);l,B2,B4,B6,B8,BA,BC,BE,u,P,X8=0x1000,0x2000,0x4000,0x6000,0x8000,0xA000,0xC000,0xE000,0x10000,0x14000,0x18000
	def _r8(vc,ws_,q_):
		x=[v_%q_ for v_ in vc]
		for i,j in((0,4),(1,5),(2,6),(3,7)):t=(x[j]*ws_[0])%q_;x[i],x[j]=(-(x[i]+t))%q_,(x[i]-t)%q_
		for i,j,v_ in((4,6,ws_[1]),(5,7,ws_[1]),(0,2,ws_[2]),(1,3,ws_[2])):t=(x[j]*v_)%q_;x[i],x[j]=(t-x[i])%q_,(x[i]+t)%q_
		for(i,j),v_ in v(((6,7),(4,5),(2,3),(0,1)),ws_[3:]):t=(x[j]*v_)%q_;x[i],x[j]=(-(x[i]+t))%q_,(x[i]-t)%q_
		return[x[7-k_]for k_ in K]
	def _wt(b,ws_,q_):
		for i,v_ in c(ws_[3:]+ws_[:3]):w(b+16*i,v_);w(b+8+16*i,wb(v_,q_))
	for C,q,b_,J,p,r in(('r8_di',H[13],3.6,0,u_di[0],u_di[1]),('r8_di_out',H[13],3.6,1,u_di[0]+.35,u_di[1]+.35),('r8_hi',Q14[0],2.85,0,u_hi[0],u_hi[1]),('r8_hi_out',Q14[0],2.85,1,u_hi[0]+.35,u_hi[1]+.35)):
		z=Q(q);ws=[ct(n(z,(q-1)//8*k_,q),q)for k_ in A(1,8)];W=wb(1,q);d={};bq=R(b_*q);_wt(l,ws,q)
		for nt in(1,3):
			vs=[[R((-1)**((ri+ci)&1)*b_*q)for ci in K]if ti==0 and ri<4 else[R_(-bq,bq+1)for _ in K]for ti in A(nt)for ri in K]
			for ti in A(nt):
				for ri in K:
					for ci in K:w(B2+ti*512+ri*64+ci*8,vs[ti*8+ri][ci])
			d[nt]=rn(aN+C,(B6,B2,nt,q,W,l),0xf000)
			for ti in A(nt):
				for ri in K:
					ex=_r8(vs[ti*8+ri],ws,q)
					for ki in K:B=g(B6+ti*512+ki*64+ri*8);k&=((B if J else s6(B))%q==ex[ki])and(not J or B<7*q)
		h=(d[3]-d[1])/2.;k&=(h/192.*1.05<=p and(h+60.)/192.*1.05<=r)
	if u64_lo is not G:
		for C,q,b_,J,p,r in(('r64_lo',H[9],3.825,0,u64_lo[0],u64_lo[1]),('r64_lo_out',H[9],3.825,1,u64_lo[0]+.175,u64_lo[1]+.175),('r64_di',H[13],3.745,0,u64_di[0],u64_di[1]),('r64_di_out',H[13],3.745,1,u64_di[0]+.175,u64_di[1]+.175),('r64_hi',Q14[0],2.74,0,u64_hi[0],u64_hi[1]),('r64_hi_out',Q14[0],2.74,1,u64_hi[0]+.175,u64_hi[1]+.175)):
			z=Q(q);wr_=[ct(n(z,(q-1)//8*k_,q),q)for k_ in A(1,8)];O=[[ct(n(z,((q-1)//64*(k_*(ci+1)))%(q-1),q),q)for k_ in A(1,8)]for ci in K];W=wb(1,q);d={};bq=R(b_*q);_wt(l,wr_,q)
			for ci in K:_wt(0x1200+ci*128,O[ci],q)
			for nb in(1,2):
				nt=nb*8;tl=[[[bq if ti==0 and ri<2 else -bq if ti==0 and ri<4 else R((-1)**((ri+ci)&1)*b_*q)for ci in K]if ti==0 and ri<6 else[R_(-bq,bq+1)for _ in K]for ri in K]for ti in A(nt)]
				for ti in A(nt):
					for ri in K:
						for ci in K:w(B2+ti*512+ri*64+ci*8,tl[ti][ri][ci])
				d[nb]=rn(aN+C,(B8,B2,nb,q,W,l,0x1200),0x1e000)
				for ti in A(nt):
					ro=[_r8(tl[ti][ri],wr_,q)for ri in K]
					for k0 in K:
						ec=_r8([ro[ri][k0]for ri in K],O[k0],q)
						for k1 in K:B=g(B8+ti*512+k0*64+k1*8);k&=((B if J else s6(B))%q==ec[7-k1])and(not J or B<7*q)
			h=d[2]-d[1];k&=(h/3072.*1.05<=p and(h+900.)/3072.*1.05<=r)
	for C,q,b_,p,r in(('leaf8_di',H[13],1.8,g3_di[0]-.35,g3_di[1]-.35),('leaf8_hi',Q14[0],1.9,g3_hi[0]-.35,g3_hi[1]-.35)):
		z=Q(q);w8=n(z,(q-1)//8,q);ws=(ct(n(w8,2,q),q),ct(w8,q),ct(n(w8,3,q),q));d={};bq=R(b_*q)
		for i,v_ in c(ws):w(l+16*i,v_);w(l+8+16*i,wb(v_,q))
		w(l+48,wb(1,q))
		for nb in(1,9):
			vs=[[bq-1]*8 if bi==0 else[R_(0,bq)for _ in K]for bi in A(nb)]
			for bi in A(nb):
				for ki in K:w(B2+bi*64+ki*8,vs[bi][ki])
			d[nb]=rn(aN+C,(B2,nb,q,l),0xf000)
			for bi in A(nb):
				x=[v_%q for v_ in vs[bi]]
				for i,j in((0,4),(1,5),(2,6),(3,7),(4,6),(5,7)):x[i],x[j]=(x[i]-x[j])%q,(x[i]+x[j])%q
				for i,j in((0,2),(1,3)):t=(x[j]*ws[0])%q;x[i],x[j]=(t-x[i])%q,(x[i]+t)%q
				x[6],x[7]=(x[6]-x[7])%q,(x[6]+x[7])%q
				for(i,j),v_ in v(((4,5),(2,3),(0,1)),ws):t=(x[j]*v_)%q;x[i],x[j]=(t-x[i])%q,(x[i]+t)%q
				k&=A2(s6(g(B2+bi*64+ki*8))%q==x[ki]for ki in K)
		h=(d[9]-d[1])/8.;k&=(h/24.*1.05<=p and(h+6.)/24.*1.05<=r)
	for q,bx in((H[13],6.62),(Q14[0],6.85)):
		qu=(1<<64)//q;d={};bxq=R(bx*q)
		for nt in(1,3):
			AA=[[R_(0,bxq)for _ in A(8*nt)]for _ in K];AA[0][0]=bxq-1;WW=[[R_(1,q)for _ in K]for _ in A(8*nt)]
			for ri in K:
				for ci in A(8*nt):w(B2+(ri*8*nt+ci)*8,AA[ri][ci]);w(u+(ci*8+ri)*8,WW[ci][ri]);w(P+(ci*8+ri)*8,(WW[ci][ri]<<64)//q)
			d[nt]=rn(ai,(B8,B2,64*nt,64,q,u,P,nt))
			k&=A2((gv:=g(B8+ci*64+ri*8))%q==(AA[ri][ci]*WW[ci][ri])%q and gv<2*q for ci in A(8*nt)for ri in K)
		h=(d[3]-d[1])/2.;k&=(h/64.*1.05<=gb[0]and(h+111.)/64.*1.05<=gb[1]);d={}
		for nb in(4,8):
			AA=[R_(0,bxq)for _ in A(8*nb)];AA[0]=bxq-1;ws=[R_(1,q)for _ in A(nb)]
			for i,v_ in c(AA):w(B2+8*i,v_)
			for i,v_ in c(ws):w(u+16*i,v_);w(u+8+16*i,(v_<<64)//q)
			d[nb]=rn(aD,(B2,B8,BA,BC,BE,nb,q,u))
			k&=A2((gv:=g((B8,BA,BC,BE)[bi&3]+(bi>>2)*64+8*ki))%q==(AA[bi*8+ki]*ws[bi])%q and gv<2*q for bi in A(nb)for ki in K)
		h=d[8]-d[4];k&=(h/32.*1.05<=g5[0]and(h+30.)/32.*1.05<=g5[1]);z=Q(q);S=n(z,(q-1)//3,q);D=n(S,2,q);L=(q+1)//2;w1,w2=R_(1,q),R_(1,q)
		for i,v_ in c(((w1*L)%q,(w2*L)%q,(S-D)%q)):w(l+16*i,v_);w(l+8+16*i,(v_<<64)//q)
		w(l+48,qu);d={}
		for nb in(1,3):
			N=nb*64;E,T,V=[[R_(0,bxq)for _ in A(8*nb)]for _ in A(3)];E[0]=T[0]=V[0]=bxq-1
			for ki in A(8*nb):w(B2+8*ki,E[ki]);w(B2+N+8*ki,T[ki]);w(B2+2*N+8*ki,V[ki])
			d[nb]=rn(aM,(B2,nb,N,q,l))
			for ki in A(8*nb):y0,y1,y2=g(B2+8*ki),g(B2+N+8*ki),g(B2+2*N+8*ki);Y,Z=(T[ki]*w1)%q,(V[ki]*w2)%q;k&=(y0%q==(E[ki]+Y+Z)%q and{y1%q,y2%q}=={(E[ki]+S*Y+D*Z)%q,(E[ki]+D*Y+S*Z)%q})
		h=(d[3]-d[1])/2.;k&=(h/8.*1.05<=gc[0]and(h+24.)/8.*1.05<=gc[1]);d={};y={}
		for nb in(1,5):
			XX=[R_(0,R(1.9*q))for _ in A(8*nb)];XX[0]=R(1.9*q)-1;W1,W2,W3=[[R_(1,q)for _ in A(8*nb)]for _ in A(3)]
			for i in A(8*nb):
				w(BA+8*i,XX[i])
				for tp,WW in((u,W1),(P,W2),(X8,W3)):w(tp+16*i,WW[i]);w(tp+8+16*i,(WW[i]<<64)//q)
			w(0x3e000,P);w(0x3e008,X8);d[nb]=rn(aJ,(B2,B4,B6,B8,BA,nb,q,u),0x3e000)
			k&=A2(g(B2+8*i)==XX[i]and A2(g(yp+8*i)%q==(XX[i]*WW[i])%q for yp,WW in((B4,W1),(B6,W2),(B8,W3)))for i in A(8*nb))
			B0,B1_,B2_,B3=[[R_(0,bxq)for _ in A(8*nb)]for _ in A(4)];B0[0]=B1_[0]=B2_[0]=B3[0]=bxq-1
			for i in A(8*nb):
				for xp,BB in((B4,B0),(B6,B1_),(B8,B2_),(BA,B3)):w(xp+8*i,BB[i])
			w(0x3e010,qu);y[nb]=rn(aF,(B2,B4,B6,B8,BA,nb,q,u),0x3e000)
			k&=A2(g(B2+8*i)%q==(B0[i]+B1_[i]*W1[i]+B2_[i]*W2[i]+B3[i]*W3[i])%q for i in A(8*nb))
		h=(d[5]-d[1])/4.;M=(y[5]-y[1])/4.;k&=(h/32.*1.05<=g9[0]and(h+27.)/32.*1.05<=g9[1]and M/32.*1.05<=ga[0]and(M+24.)/32.*1.05<=ga[1])
	return aS(k)
def w52_b15_unfold_emu(SB,P7,L7,F,C_,G8,c0):
	def _uz(z,m,q,md=0):
		ok=U;dt=0.;dc=0;N=((0,0),(0,4096),(0,8192))if md==0 else((0,0),(1,0),(2,4096),(3,8192))if md==1 else((0,0),(1,4096),(2,8192),(3,8192))
		for f,i,o,st in((1009,2048,0.,313),(1009,2048,0.,419),(1009,2048,0.,617),(1009,2048,0.,733),(101,73,.2,0),(257,131,.1,0)):
			cb=bytearray(0x60000);t,l_,x,O,n_,e=0x600,0x700,0x800,0x1000,0x28000,0x40000;w=12288 if q else 4096;u=st if st else F.randrange(1,f//2+1);p=F.randrange(1,25);r=0;s=[O+k*0x4000 for k in A(m)];y=[[[]for _ in A(f)]for _ in A(m)]
			for b in A(m):
				for j in A(f):
					if o>0 and F.random()<o:
						J=F.choice((1,2,8,11));B=[e+F.randrange(4096)for _ in A(J)];M_=r
						for d in B:cb[n_+8*r:n_+8*r+8]=C_(d);r+=1
						cb[s[b]+8*j:s[b]+8*j+8]=C_((M_<<16)|J);y[b][j]=B
			h=bytearray(w);a=SB.Em(P7,cb,ps=4,r0=c0)
			if m==1:a.x[4]=s[0]
			else:
				for b,d in c(s):cb[x+8*b:x+8*b+8]=C_(d)
				a.x[4]=x
			if not q:
				E_=F.randrange(f);g=E_
				for _ in A(i):
					for b in A(m):
						for d in y[b][g]:h[d-e]=(h[d-e]+p)&255
					g=(g+u)%f
				a.x[0],a.x[1],a.x[2],a.x[3],a.x[5],a.x[6],a.x[30],a.x[31]=E_,u,f,i,n_,p,c0,0x5fff0;H=a.run(pc=L7[z],mx=2000000);ok&=(a.x[0]==g and cb[e:e+w]==h)
			else:
				cb[l_:l_+8]=C_(4096);cb[l_+8:l_+16]=C_(8192);G_=[F.randrange(f)for _ in A(3)];g=list(G_)
				for k,j in c(G_):cb[t+8*k:t+8*k+8]=C_(j)
				K=(0,1,2)if md==0 else(0,0,1,2)if md==1 else(0,1,2,2)
				for _ in A(i):
					for(b,I_),L_ in v(N,K):
						for d in y[b][g[L_]]:h[d-e+I_]=(h[d-e+I_]+p)&255
					g=[(vv+u)%f for vv in g]
				a.x[0],a.x[1],a.x[2],a.x[3],a.x[5],a.x[6],a.x[7],a.x[30],a.x[31]=t,u,f,i,n_,l_,p,c0,0x5fff0;H=a.run(pc=L7[z],mx=2000000);ok&=([G8(cb,t+8*k)for k in A(3)]==g and cb[e:e+w]==h)
			if o==0.:dt+=H/((6. if q else 2.)*i)*1.05;dc+=1
		return ok,dt/dc
	l='w52_b15_unfold_';Q,C=_uz(l+'z12_1span_dir_asm',1,0);P,D=_uz(l+'z12_2span_dir_asm',2,0);E,G=_uz(l+'z3_all1_dir_asm',1,1,0);I,M=_uz(l+'z3_r0_2s_dir_asm',4,1,1);L,n=_uz(l+'z3_r2_2s_dir_asm',4,1,2);return aS(Q and P and E and I and L),.8*C+.2*D,.4*G+.3*M+.3*n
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
				a_,b_=l[4:].split('!=')
				if a_!=b_:o+=_ex(s[i+1:k])
				i=k+1
			else:
				if l[-1]==':'or l[0]!='.':o+=[l]
				i+=1
		return o
	M,H=S._c(_ex(j[next(i for i,l in aU(j)if l=='_w43_slab_t8_ls64_asm:'):]));w=True;b=st.pack_into;h=(0,)*8
	for p,u in aU(('ls64','nols64','v80')):
		s=f'_w43_slab_t8_{u}_asm'
		for be in(1,3,7,8,9,14,15,16,17,23,128,135,136,137,143,271):
			m=bytearray(1048576);o=65536;e=[0]*256;ix=[0];f=[]
			def _n():v=(ix[0]*37+13)&255;e[v]=(e[v]+3)&255;ix[0]+=1;return v
			for _ in(0,1):
				f+=[(o-65536)>>6]
				if be<=7:b('<8Q',m,o,H[f'.L_{s}_t{be}e']<<2,*[_n()for _ in aT(be)],*h[:7-be]);o+=64
				else:
					q,r=divmod(be,8);k=(q-1)//16;g=q-16*k
					for _ in aT(k):
						b('<8Q',m,o,H[f'.L_{s}_c16h']<<2,*h[:7]);o+=64
						for _ in aT(16):b('<8Q',m,o,*[_n()for _ in aT(8)]);o+=64
					b('<8Q',m,o,H[f'.L_{s}_r{r}_c{g}'if r else f'.L_{s}_c{g}']<<2,*[_n()for _ in aT(r)],*h[:7-r]);o+=64
					for _ in aT(g):b('<8Q',m,o,*[_n()for _ in aT(8)]);o+=64
			b('<QQQQ',m,262144,f[0],393216,f[1],393216);c=[]
			for t in(1,2):n=bytearray(m);a=S.Em(M,n,ps=4,r0=0xdead0000);a.x[0],a.x[1],a.x[2],a.x[3],a.x[30],a.x[31]=262144,t,65536,3,0xdead0000,61440;c+=[a.run(pc=H[s])]
			w&=(list(n[393216:393472])==e and c[1]-c[0]-5==_V._t8c(be,p))
	return w
def w56_srt_dl_emu(P4,L4,cq,_rn,H1,H0,KZ,aa,SB):
	import math as m,v20_lat_b2 as V
	F=random.Random(20261227);f=AW;ok=U;le=aQ
	def np(x):
		x|=1
		while not aa.LE(x):x+=2
		return x
	def ck(k_,bs,ml,lb,ex,cp):
		nonlocal ok;mx=0
		for i in A(4):
			p1,p2=np(F.randrange(1<<bs,1<<(bs+1))),np(F.randrange(1<<bs,1<<(bs+1)));u=p1*p2*(7 if(k_==4 and i==0)else 5 if k_==4 else(F.randrange(1<<36,1<<38)|1))
			while u.bit_length()>ml or u%2==0:u=p1*p2*(3 if k_==4 else(F.randrange(1<<34,1<<36)|1))
			rv=F.randrange(1,u)
			if i%2==0:rv=rv//p1*p1
			ni=(-n(u&f,-1,1<<64))&f;rm=rv*n(2,64*k_,u)%u;d={}
			for k in A(k_):d[4096+8*k]=(u>>(64*k))&f;d[8192+8*k]=(rm>>(64*k))&f
			op,_=_rn(P4,d,L4[lb],(12288,4096,8192,ni));ok&=(E(d.get(12288+8*k,0)<<(64*k)for k in A(k_))==m.gcd(n(rv,ex,u),u));mx=max(mx,op)
		ok&=(mx*1.05<=cp)
	ck(4,96,202,aj,4,H1);ck(6,170,383,ak,64,H0)
	cs=SB._e(cq);st=next(i for i,l in c(cs)if l=='.Lw48_div128_rnd:');h,g=SB._c([l.replace(r'\()','')for l in cs[st:]if l.endswith(':')or not l.startswith('.')])
	ae=aa._a(aa.load_data()[aO])[0];p=0x501df670e34888029;e=next(s for s in V.Y(p)if(-((aa._g+1)*V._N(aa._l,s,p)+2)%p)and V.Ic(n(-((aa._g+1)*V._N(aa._l,s,p)+2)%p,-1,p),p)>0);r0=V.Ic(n(-((aa._g+1)*V._N(aa._l,e,p)+2)%p,-1,p),p);d3=n(3,-1,p);pw=[1]
	for _ in A(5):pw.append(pw[-1]*e%p)
	Vq=[E(aa._w[j][i]*pw[i]for i in A(6))*d3%p for j in A(6)];Vq+=[(-r0*x)%p for x in Vq];iv=n(Vq[0],-1,p);hb=p>>1;q=[p]+[((-Vq[j]*iv)%p)-(p if((-Vq[j]*iv)%p)>hb else 0)for j in A(1,12)]
	bf=bytearray(0x20000);b=[[1764*ae[i][j]if i<6 and j<6 else(1000*ae[i-6][j-6]if i>=6 and j>=6 else 0)for j in A(12)]for i in A(12)]
	for i in A(12):
		for j in A(12):bf[0x2000+(i*12+j)*8:0x2000+(i*12+j)*8+8]=(((b[i][j]+512)>>10)&f).to_bytes(8,le);bf[0x2480+(i*12+j)*8:0x2480+(i*12+j)*8+8]=(b[i][j]&f).to_bytes(8,le)
	for i in A(12):v=q[i]&((1<<128)-1);bf[0x3800+16*i:0x3808+16*i]=(v&f).to_bytes(8,le);bf[0x3808+16*i:0x3810+16*i]=(v>>64).to_bytes(8,le)
	a=SB.Em(h,bf,ps=4,r0=0xdead0000);a.x[0],a.x[1],a.x[2],a.x[3],a.x[4],a.x[30],a.x[31]=0x1000,0x2000,0x4000,0,0x3800,0xdead0000,0x1e000;r=a.run(pc=g[ag],mx=5000000)
	s6=lambda o:(v-(1<<64)if(v:=R.from_bytes(bf[o:o+8],le))>=(1<<63)else v);Bo=[[s6(0x1000+i*128+j*8)for j in A(12)]for i in A(12)]
	aP=R(round(1764*float(SB.HL)**2*aa._a(aa.load_data()[aO])[5]));_,dv,lm=V.dR(Bo,b,12);rg=[dv[i+1]/dv[i]for i in A(12)];return aS(ok and a.x[0]==265 and A2(rg[k]+E((lm[k][j]/dv[j+1])**2*rg[j]for j in A(x,k))>=(127./128.)*rg[x]for k in A(1,12)for x in A(k))and A2(E(rw[j]*Vq[j]for j in A(12))%p==0 for rw in Bo)and E(1 for i in A(12)if dv[i+1]>=aP*dv[i])==0 and r*1.05<=1.15*KZ and'.L8d_lp:'in cs and dv[1]<1764*p)
def w56_docs_sync(b,U,ra,A):
	import hashlib as _hs,json as _js,math as _m
	c_=f"{float(U['claim']):.9f}";a=(b/'proof.md').read_text(encoding=aK);f=(b/'STORAGE.md').read_text(encoding=aK);g=(b/'KERNELS.md').read_text(encoding=aK);sb=_js.loads((b/'submission.json').read_text(encoding=aK));cl=sb['claims'][0];n=sb['experiments'][0];o=cl['score'];i=R(o.get('numerator',0));h=R(o.get('denominator',0));m=A.load_data()['w29_slab'];j=A.load_data()['w23_clat']
	l=_hs.sha256((b/'boot_dp.b85').read_bytes()).hexdigest()=='8cca9ae063529eb6cb8ba9209066fdea89a5b06f76e753e1b4cf700370f654aa'
	c=A2(A2(bt<128 for bt in(b/p).read_bytes())for p in('proof.md','STORAGE.md','KERNELS.md','declared.json','submission.json'))and A2(A2(bt<128 for bt in p.read_bytes())for p in b.glob('*.py'))
	q=aS(c and A.OP['lf']==67.5 and A.OP['lg']==67.75 and A.OP['exc']==0.00336 and A._PP.W21_NC27==1.47e-9 and sb.get('version')==1 and A2(x in sb.get('title','')for x in('bn254-v5600',c_))and A2(x in cl.get('statement','')for x in(U['track'],'bn254-v5600',X,'0.00336','1.47e-9',c_))and X in n.get('purpose','')and h>0 and _m.gcd(i,h)==1 and i*10**9==U[aL]*h)
	e=aS(re.search(r'Ra\s*=\s*303\.5',a)and len(re.findall(r'sb\s*>=\s*6',a))>=2 and not re.search(r'sb\s*>=\s*[0-5]\b',a)and'FIX-U'in a and A2(x in a for x in('8fc5c9f48ef4ee9f5db956807f4b219e037268b7d2437e0e7d893b9f7b1bede3','b43491507eb8f445','51f7e274128f7f2b','88893ee586315c91','8cca9ae063529eb6','477156520','63.9925','62.8074','187*3*2^51+1','thm_a1_tele',X,'JB4096','Buthe','C_3 x {-I}','1290.0','C*F<1e2','plain_dickman','no_ls64_scalar','no_lse_scalar'))and A2(x in f for x in('63.9925','62.8074','60.8661'))and A2(f'{k}={float(v):.9f}'in a for k,v in U['rows'].items()))
	d=A2(t in g for t in('_w29_o4_fastpush_asm','w30_polx_7d_get_stub_ptr','_w42_slab_npk1_off_ls64_asm','_w43_slab_t8_ls64_asm','v5050_dl3_s4_ls64','w5220_h3_chord_setup_ls64_asm','w32_crt14_p51_priv52_u384_ls64_asm','w32_b15_unfold_full8_ls64_asm','_w32_crt10_priv47_u256_ls64_asm','_w32_pack_priv40_u256_g10_ls64_asm',ag,'w49_pt16_fused_ls64_asm','w52_ntt_r64_lo_ls64_asm','w52_b15_unfold_z12_1span_dir_asm','w5170_la_unit4_ls64_asm','w5170_la_row_tail_z6_ls64_asm',aj,ak,'_w20_srt_leaf_472_asm'))
	return aS(q and m['sha_ok']and m['sha16']=='51f7e274128f7f2b'and j['sha_ok']and j['sha16']=='88893ee586315c91'and l and c_ in a and str(U[aL])in a and(f'Ra={ra:.2f}'if ra is not G else'Ra=')in a and(f'Ra = {ra:.2f}'if ra is not G else'Ra = ')in f and e and d)
def w56_fv(PP,ac,a3,a4,a1,seed):
	import math as _m;S=ac.load_data();I=S[aO];v=S['pool_quad'];aC,az,_,_,_,aB=ac._a(I);h,t=PP.KJ(I);ar=random.Random(seed);e=A(6);l=_m.sumprod;b=ar.random;a=ar.gauss;c_=_m.log;f=_m.sqrt;C_=PP.Kv;P=PP.I6(aC);N_=aR(PP.I6(m)for m in az);Z=PP.MD;p=0.
	for _ in A(300):
		an=Z(aR(a(0,1)for _ in e));aE=l(an,P)
		for k in e:
			ap=l(an,N_[k])/aE
			if ap>t[k]+1e-6:p=max(p,ap-t[k])
	G=H=0;db_=PP.dB(h);assert A2(C_(aR(h[k][s]*.69 for k in e),.31,h,t,0.,db_)for s in(0,1,2));u0=(69./85.)**3;q=1.-u0;Zi=1.-2.*(.15**4)*(10.*.85*.85+4.*.85+1.);af=20.*(.85**3)*q/Zi;d,F,c=32,8,16;W=d*d*F;w=va=n=vv=0.;d8=PP.d8
	for ig in A(F):
		for ix in A(d):
			for iy in A(d):
				sa=r=sv=O=0.
				for _ in A(c):
					g=.85*((u0+q*((ig+b())/F))**(1./3.));x=(ix+b())/d;y=(iy+b())/d
					if x+y>1.:x,y=1.-x,1.-y
					gv=(g*x,g*y,g*(1.-x-y));aw=aR(l(h[k],gv)for k in e);Y=1.-g
					if not C_(aw,Y,h,t,d8,db_):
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
	a5=aR(aR(D[j][i]for j in A(i,6))for i in e);H_,ax,C,aG=v['wa'],v['wb'],v['ra0'],v['rb0_ga'];Q=H_*_h(C*C)*aB;K=J=0;o=1./Q;T=17*Q
	while K<a1:
		bs=[a(0,1)for _ in A(12)];aq=(b()**(1./12.))/f(l(bs,bs));ay,aA=aq*C,aq*aG;U=aR(_h(l(a5[i],bs[i:6])*ay)for i in e);V=aR(_h(l(a5[i],bs[6+i:])*aA)for i in e)
		if not AD(U)or not AD(V):continue
		al=Z(U);B=H_*l(al,P)
		if 20*B>T:continue
		am=Z(V);ao=ax*l(am,P)
		if B+ao>Q or 20*ao>T:continue
		ae=[H_*l(al,N_[k])for k in e]
		if not A2(ae[k]+ax*l(am,N_[k])>=0 for k in e):continue
		K+=1;g=B*o
		if g>.69 and not C_(aR(ae[k]*o for k in e),1.-g,h,t,d8,db_):J+=1
	R=aS(PP.W22_DEAD_A_FRAC<=ah and PP.W22_DEAD_VOL_FRAC<=av);return dict(ok=aS(R and J==0 and H==0 and p<1e-6),bounds_ok=R,f_dead_a=_h(w,5),f_dead_a_se=_h(at,5),f_dead_a_lo=ah,f_dead_a_cap=PP.W22_DEAD_A_FRAC,f_dead_vol=_h(n,5),f_dead_vol_se=_h(au,5),f_dead_vol_lo=av,f_dead_vol_cap=PP.W22_DEAD_VOL_FRAC,live_pairs_checked=K,live_fn=J,primal_mc_checked=G,primal_mc_fail=H,eig_err=_h(p,9))
