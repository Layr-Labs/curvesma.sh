a7=range;a8=enumerate;V='_w11_4step_tr8x8_fast';X='w52_pw_mul_shoup_fan4';a3='_w10_4ary_oprun_dit2';a4='_w10_4ary_zpad_dif2';a5='_w15_r3_dit_x8';a6='w52_ntt_'
_h=round;_a='machine_total_log2';_d='list_node_log2';_e='emitter_log2';_f='f_node_log2';v=zip;n=pow;l=dict;A2=all;AD=any;T=abs;R=int;U=True;N=False;G=None;E=sum;C=len;A=a7;c=a8;import stor_bound as AL,random,re;from pathlib import Path;import model_bn254_v6 as M;AW=(1<<64)-1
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
def KA(d):e=Path(d)/'kernels_w11_dmr.s';g=e.read_text(encoding='ascii');a=AL.main(w27_slab8d=U);b=re.search(r'w15_e8_owner_drain(.*?)(?:\.size|SYM_END)\s+w15_e8_owner_drain',g,re.S);c=bool(b and('LD64'in b.group(1)or'ld64b'in b.group(1))and'staddb'in b.group(1)and not re.search(r'\b[xw]18\b',b.group(1)));f=bool(a['ok']and a[_e]<64. and a[_d]<64. and a[_f]<64. and a[_a]<100. and c);return l(ok=f,emitter_log2=_h(a[_e],4),list_node_log2=_h(a[_d],4),f_node_log2=_h(a[_f],4),machine_total_log2=_h(a[_a],4),drain_asm_ok=c)
def w52_cof_emu(cq,H,Q14,u_di,u_hi,g3_di,g3_hi,g9,ga,gb,g5,gc,u64_lo=G,u64_di=G,u64_hi=G):
	F=random.Random(20261226);f=AW;c0=0xdead0000;I=AL._e(cq[:cq.index('\n.purgem z\n')]);P5,L5=AL._c([l_.replace(r'\()','')for l_ in I if l_.endswith(':')or not l_.startswith('.')]);k=U;sf='_ls64_asm'
	for C in(V,a5,a4,a3,X):
		st=I.index(C+sf+':');bd=I[st:I.index('ret',st)+1];k&=(not AD(l_.startswith('smulh ')for l_ in bd)and AD(l_.startswith('umulh ')for l_ in bd))
	m=bytearray(0x40000);g=lambda o:R.from_bytes(m[o:o+8],'little');w=lambda a,v_:m.__setitem__(slice(a,a+8),(v_&f).to_bytes(8,'little'))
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
		z=Q(q);ws=[ct(n(z,(q-1)//8*k_,q),q)for k_ in A(1,8)];Y=wb(1,q);d={};bq=R(b_*q);_wt(l,ws,q)
		for nt in(1,3):
			vs=[[R((-1)**((ri+ci)&1)*b_*q)for ci in K]if ti==0 and ri<4 else[R_(-bq,bq+1)for _ in K]for ti in A(nt)for ri in K]
			for ti in A(nt):
				for ri in K:
					for ci in K:w(B2+ti*512+ri*64+ci*8,vs[ti*8+ri][ci])
			d[nt]=rn(a6+C,(B6,B2,nt,q,Y,l),0xf000)
			for ti in A(nt):
				for ri in K:
					ex=_r8(vs[ti*8+ri],ws,q)
					for ki in K:B=g(B6+ti*512+ki*64+ri*8);k&=((B if J else s6(B))%q==ex[ki])and(not J or B<7*q)
		h=(d[3]-d[1])/2.;k&=(h/192.*1.05<=p and(h+60.)/192.*1.05<=r)
	if u64_lo is not G:
		for C,q,b_,J,p,r in(('r64_lo',H[9],3.825,0,u64_lo[0],u64_lo[1]),('r64_lo_out',H[9],3.825,1,u64_lo[0]+.175,u64_lo[1]+.175),('r64_di',H[13],3.745,0,u64_di[0],u64_di[1]),('r64_di_out',H[13],3.745,1,u64_di[0]+.175,u64_di[1]+.175),('r64_hi',Q14[0],2.74,0,u64_hi[0],u64_hi[1]),('r64_hi_out',Q14[0],2.74,1,u64_hi[0]+.175,u64_hi[1]+.175)):
			z=Q(q);wr_=[ct(n(z,(q-1)//8*k_,q),q)for k_ in A(1,8)];O=[[ct(n(z,((q-1)//64*(k_*(ci+1)))%(q-1),q),q)for k_ in A(1,8)]for ci in K];Y=wb(1,q);d={};bq=R(b_*q);_wt(l,wr_,q)
			for ci in K:_wt(0x1200+ci*128,O[ci],q)
			for nb in(1,2):
				nt=nb*8;tl=[[[bq if ti==0 and ri<2 else -bq if ti==0 and ri<4 else R((-1)**((ri+ci)&1)*b_*q)for ci in K]if ti==0 and ri<6 else[R_(-bq,bq+1)for _ in K]for ri in K]for ti in A(nt)]
				for ti in A(nt):
					for ri in K:
						for ci in K:w(B2+ti*512+ri*64+ci*8,tl[ti][ri][ci])
				d[nb]=rn(a6+C,(B8,B2,nb,q,Y,l,0x1200),0x1e000)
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
			d[nb]=rn(a6+C,(B2,nb,q,l),0xf000)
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
			d[nt]=rn(V,(B8,B2,64*nt,64,q,u,P,nt))
			k&=A2((gv:=g(B8+ci*64+ri*8))%q==(AA[ri][ci]*WW[ci][ri])%q and gv<2*q for ci in A(8*nt)for ri in K)
		h=(d[3]-d[1])/2.;k&=(h/64.*1.05<=gb[0]and(h+111.)/64.*1.05<=gb[1]);d={}
		for nb in(4,8):
			AA=[R_(0,bxq)for _ in A(8*nb)];AA[0]=bxq-1;ws=[R_(1,q)for _ in A(nb)]
			for i,v_ in c(AA):w(B2+8*i,v_)
			for i,v_ in c(ws):w(u+16*i,v_);w(u+8+16*i,(v_<<64)//q)
			d[nb]=rn(X,(B2,B8,BA,BC,BE,nb,q,u))
			k&=A2((gv:=g((B8,BA,BC,BE)[bi&3]+(bi>>2)*64+8*ki))%q==(AA[bi*8+ki]*ws[bi])%q and gv<2*q for bi in A(nb)for ki in K)
		h=d[8]-d[4];k&=(h/32.*1.05<=g5[0]and(h+30.)/32.*1.05<=g5[1]);z=Q(q);S=n(z,(q-1)//3,q);D=n(S,2,q);L=(q+1)//2;w1,w2=R_(1,q),R_(1,q)
		for i,v_ in c(((w1*L)%q,(w2*L)%q,(S-D)%q)):w(l+16*i,v_);w(l+8+16*i,(v_<<64)//q)
		w(l+48,qu);d={}
		for nb in(1,3):
			N=nb*64;E,T,W=[[R_(0,bxq)for _ in A(8*nb)]for _ in A(3)];E[0]=T[0]=W[0]=bxq-1
			for ki in A(8*nb):w(B2+8*ki,E[ki]);w(B2+N+8*ki,T[ki]);w(B2+2*N+8*ki,W[ki])
			d[nb]=rn(a5,(B2,nb,N,q,l))
			for ki in A(8*nb):y0,y1,y2=g(B2+8*ki),g(B2+N+8*ki),g(B2+2*N+8*ki);Z,t2=(T[ki]*w1)%q,(W[ki]*w2)%q;k&=(y0%q==(E[ki]+Z+t2)%q and{y1%q,y2%q}=={(E[ki]+S*Z+D*t2)%q,(E[ki]+D*Z+S*t2)%q})
		h=(d[3]-d[1])/2.;k&=(h/8.*1.05<=gc[0]and(h+24.)/8.*1.05<=gc[1]);d={};y={}
		for nb in(1,5):
			XX=[R_(0,R(1.9*q))for _ in A(8*nb)];XX[0]=R(1.9*q)-1;W1,W2,W3=[[R_(1,q)for _ in A(8*nb)]for _ in A(3)]
			for i in A(8*nb):
				w(BA+8*i,XX[i])
				for tp,WW in((u,W1),(P,W2),(X8,W3)):w(tp+16*i,WW[i]);w(tp+8+16*i,(WW[i]<<64)//q)
			w(0x3e000,P);w(0x3e008,X8);d[nb]=rn(a4,(B2,B4,B6,B8,BA,nb,q,u),0x3e000)
			k&=A2(g(B2+8*i)==XX[i]and A2(g(yp+8*i)%q==(XX[i]*WW[i])%q for yp,WW in((B4,W1),(B6,W2),(B8,W3)))for i in A(8*nb))
			B0,B1_,B2_,B3=[[R_(0,bxq)for _ in A(8*nb)]for _ in A(4)];B0[0]=B1_[0]=B2_[0]=B3[0]=bxq-1
			for i in A(8*nb):
				for xp,BB in((B4,B0),(B6,B1_),(B8,B2_),(BA,B3)):w(xp+8*i,BB[i])
			w(0x3e010,qu);y[nb]=rn(a3,(B2,B4,B6,B8,BA,nb,q,u),0x3e000)
			k&=A2(g(B2+8*i)%q==(B0[i]+B1_[i]*W1[i]+B2_[i]*W2[i]+B3[i]*W3[i])%q for i in A(8*nb))
		h=(d[5]-d[1])/4.;M=(y[5]-y[1])/4.;k&=(h/32.*1.05<=g9[0]and(h+27.)/32.*1.05<=g9[1]and M/32.*1.05<=ga[0]and(M+24.)/32.*1.05<=ga[1])
	return bool(k)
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
	l='w52_b15_unfold_';Q,C=_uz(l+'z12_1span_dir_asm',1,0);P,D=_uz(l+'z12_2span_dir_asm',2,0);E,G=_uz(l+'z3_all1_dir_asm',1,1,0);I,M=_uz(l+'z3_r0_2s_dir_asm',4,1,1);L,n=_uz(l+'z3_r2_2s_dir_asm',4,1,2);return bool(Q and P and E and I and L),.8*C+.2*D,.4*G+.3*M+.3*n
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
	M,H=S._c(_ex(j[next(i for i,l in a8(j)if l=='_w43_slab_t8_ls64_asm:'):]));w=True;b=st.pack_into;h=(0,)*8
	for p,u in a8(('ls64','nols64','v80')):
		s=f'_w43_slab_t8_{u}_asm'
		for be in(1,3,7,8,9,14,15,16,17,23,128,135,136,137,143,271):
			m=bytearray(1048576);o=65536;e=[0]*256;ix=[0];f=[]
			def _n():v=(ix[0]*37+13)&255;e[v]=(e[v]+3)&255;ix[0]+=1;return v
			for _ in(0,1):
				f+=[(o-65536)>>6]
				if be<=7:b('<8Q',m,o,H[f'.L_{s}_t{be}e']<<2,*[_n()for _ in a7(be)],*h[:7-be]);o+=64
				else:
					q,r=divmod(be,8);k=(q-1)//16;g=q-16*k
					for _ in a7(k):
						b('<8Q',m,o,H[f'.L_{s}_c16h']<<2,*h[:7]);o+=64
						for _ in a7(16):b('<8Q',m,o,*[_n()for _ in a7(8)]);o+=64
					b('<8Q',m,o,H[f'.L_{s}_r{r}_c{g}'if r else f'.L_{s}_c{g}']<<2,*[_n()for _ in a7(r)],*h[:7-r]);o+=64
					for _ in a7(g):b('<8Q',m,o,*[_n()for _ in a7(8)]);o+=64
			b('<QQQQ',m,262144,f[0],393216,f[1],393216);c=[]
			for t in(1,2):n=bytearray(m);a=S.Em(M,n,ps=4,r0=0xdead0000);a.x[0],a.x[1],a.x[2],a.x[3],a.x[30],a.x[31]=262144,t,65536,3,0xdead0000,61440;c+=[a.run(pc=H[s])]
			w&=(list(n[393216:393472])==e and c[1]-c[0]-5==_V._t8c(be,p))
	return w
