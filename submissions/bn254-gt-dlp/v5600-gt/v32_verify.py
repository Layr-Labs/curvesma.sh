from math import floor as an,ceil as ao;am=enumerate
_C='desc_scan8_u8';AD=am;A5=float;A4=bytearray;At=sorted;t=bytes;k=len;AM=list;Q=int;V=abs;AF='//@end';A6='b.lo';DZ='t4_geom';AG='sieve_sf';AN='large_geo';_c=AF;C7='delta_b1_apply_tail';C8='delta_b1_copy_tail';CD='bstep';CE='sv_sf_sum_350';CF='sv_rg_sum_350';BN='get_rg_bin';BO='get_sf_bin';BP='lg';BQ='p_min';Ag='init8_u8';Ah='x16_bfi_copy';Ai='delta_b1_apply';Aj='delta_b1_copy';A3='x16_nobfi_pos';AU='scan8_u8';y=' ';j=':';import operator as A8,itertools as A9;AR='emit8_step3';AS='emit8_step2';AT='emit8_step1';AO='wheel_skip2_stub';AP='wheel_disp4';AA='//@seg';AV='sv_sf_ref_350';AW='sv_rg_ref_350';l='ex_g_bits';e='trunc_g_bits';d='ex_f_bits';Y='trunc_f_bits';s='small';r='sieve_geo';AX='.endr';o=ValueError;h=zip;c=At;AH='//';AI='ok';AJ=_c;AK=A3;AL=all;X=tuple;A1=any;n=min;g=dict;f=AD;b=True;a=1.;Z=A5;U=',';T=False;P=.0;J=sum;K=pow;I=None;H=max;G=round;F=Q;D=k;C=range;import math as A2,random,re,stor_bound as A7;from fractions import Fraction as Fr;from math import log,log2,exp,sqrt,ceil,floor;from pathlib import Path;W=A2.log(2.);q=log2(3.);E=(1<<64)-1;O=.325;A=29.5;L=2.48;AQ=8e1;i={};AB={}
def Ih(M,pmin=24,B=61.5,odd=2,scale=O,bstep=.5,max_bits=488):
	m=max_bits;d=odd;Q=pmin;N=scale;A=bstep;e=Q,B,d,N,A,m
	if e in AB:return AB[e]
	R=m;D=ao(R/A);E=ao(H(F(an(N*(Q+A*.01)+.5))/(Q+A*.01)for A in C(F((B-Q)*100)+1))*(R+2))+2;U=M.Retention(B,B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R,tilt=.04,odd=d);L=M.Retention(Z(R),B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R+1,tilt=.005,odd=d)
	def o(tv,sf):
		U=[{}for A in C(D+1)];g=P;AB=c(set([Z(Q),Z(B)]+[(A-.5)/N for A in C(F(an(N*Q+.5)),F(ao(N*B+.5))+2)if Q<(A-.5)/N<B]))
		for(s,v)in h(AB[:-1],AB[1:]):
			t=F(an(N*.5*(s+v)+.5));AC=H(4,F(ao((v-s)/.05)));w=(v-s)/AC
			for AJ in C(AC):
				u=s+(AJ+.5)*w;d=G(u/A)
				if d>D:continue
				AD=exp(tv*d*A)*w/u;g+=AD;U[d][t]=U[d].get(t,P)+AD
				for S in C(2,5):
					i=S*d
					if i>D:break
					j=exp(S*tv*d*A-(S-1)*W*u)*w/(S*u)
					if j<=1e-25:break
					if sf:AE=-a if S%2==0 else a;g+=AE*j;l=n(E,S*t);U[i][l]=U[i].get(l,P)+AE*j
					else:
						g+=j
						for x in C(1,S+1):l=n(E,x*t);U[i][l]=U[i].get(l,P)+A2.comb(S,x)*(a if x%2==1 else-a)*j
		AF={}
		for y in C(1,D+1):
			for(I,M)in U[y].items():
				if M!=P:AF.setdefault(I,[]).append((y,y*M))
		z=[]
		for(I,M)in c(AF.items()):
			M.sort();m=0;AG=k(M)
			while m<AG:
				O=m
				while O+1<AG and M[O+1][0]-M[O][0]<=2:O+=1
				o,T=M[m][0],M[O][0];e=[P]*(T-o+1)
				for(AK,AL)in M[m:O+1]:e[T-AK]=AL
				z.append((I,o,T,e,H(V(A)for A in e)));m=O+1
		z.sort(key=lambda x:x[1]);A0=[[P]*(E+1)for A in C(D+1)];p=[[P]*(D+1)for A in C(E+1)];A1=exp(-g);A0[0][0]=A1;p[0][0]=A1;A3=[E+1]*(D+1);A4=[-1]*(D+1);A5=[P]*(D+1);A3[0]=0;A4[0]=0;A5[0]=A1;AM,AN,AH,A6=A8.mul,A9.repeat,map,V;AI=A2.sumprod;AO=n(A[1]for A in z)
		for K in C(AO,D+1):
			R=A0[K];AP=a/K;J,L=E+1,-1;AQ=1e-17*K
			for(I,o,T,e,AR)in z:
				if o>K:break
				X=K-T if K>=T else 0;f=K-o+1
				if H(A5[X:f])*AR<AQ:continue
				Y=n(A3[X:f]);q=H(A4[X:f])
				if Y>q:continue
				A7=e if K>=T else e[T-K:];r=q if q+I<=E else E-I
				if Y<=r:
					if f-X==1:
						AS=A7[0]
						for b in C(Y,r+1):R[b+I]+=AS*p[b][X]
					elif f-X==2:
						a2,a3=A7;X1=X+1
						for b in C(Y,r+1):pb=p[b];R[b+I]+=a2*pb[X]+a3*pb[X1]
					elif f-X==3:
						a2,a3,a6=A7;X1=X+1;X2=X+2
						for b in C(Y,r+1):pb=p[b];R[b+I]+=a2*pb[X]+a3*pb[X1]+a6*pb[X2]
					elif f-X==4:
						a2,a3,a6,a8=A7;X1=X+1;X2=X+2;X3=X+3
						for b in C(Y,r+1):pb=p[b];R[b+I]+=a2*pb[X]+a3*pb[X1]+a6*pb[X2]+a8*pb[X3]
					elif f-X==5:
						a2,a3,a6,a8,a9=A7;X1=X+1;X2=X+2;X3=X+3;X4=X+4
						for b in C(Y,r+1):pb=p[b];R[b+I]+=a2*pb[X]+a3*pb[X1]+a6*pb[X2]+a8*pb[X3]+a9*pb[X4]
					else:
						for b in C(Y,r+1):R[b+I]+=AI(A7,p[b][X:f])
					if Y+I<J:J=Y+I
					if r+I>L:L=r+I
				if q+I>E:
					AA=P
					for b in C(H(Y,E+1-I),q+1):AA+=AI(A7,p[b][X:f])
					if AA:R[E]+=AA;J=n(J,E);L=E
			if J<=L:
				R[J:L+1]=AH(AM,R[J:L+1],AN(AP));A5[K]=H(AH(A6,R[J:L+1]))
				for O in C(J,L+1):p[O][K]=R[O]
				while J<=L and A6(R[J])<1e-26:J+=1
				while L>=J and A6(R[L])<1e-26:L-=1
				A3[K]=J;A4[K]=L
		del p;return A0,g
	p,AF=o(.04,b);Y=n(D,G(350/A));a0=J(p[Y]);A6=[[P]*(D+1)for _ in C(E+2)]
	for a4 in C(D+1):
		rw=p[a4];a7=P
		for a5 in C(E,-1,-1):a7+=rw[a5];A6[a5][a4]=a7
	del p;q,AT=o(.005,T);a1=J(q[Y]);AO=[[P]*(D+1)for _ in C(E+2)]
	for a4 in C(D+1):
		rw=q[a4];a7=P
		for a5 in C(E,-1,-1):a7+=rw[a5];AO[a5][a4]=a7
	del q;t=exp(AF-U.normalizers[r]);AH=U.co(s);u=L.co(s);AI=L.co(AN);v=[P]*(D+1);X=D
	while X>0 and u[X]<1e-22:X-=1
	for(w,x)in f(AI):
		if x>1e-22:
			for y in C(n(D-w,X)+1):v[w+y]+=x*u[y]
	A0,i=U.denominator,L.denominator;A1=[{}for _ in C(E+1)];P1=[{}for _ in C(E+1)];A3=[{}for _ in C(E+1)];O=[I]*(D+1);K,S,A5,AL=G((R-4)/A),G(10/A),G(20/A),.02+.5*A;j=A2.sumprod;A7=[A if A>1e-22 else P for A in AH[:D+1]][::-1];AP=[A if A>1e-22 else P for A in v[:D+1]][::-1];AC=1./A;z7=0
	while z7<=D and A7[z7]==P:z7+=1
	zp=0
	while zp<=D and AP[zp]==P:zp+=1
	def AD(g,h):
		c=h;b=g
		if c<=0:
			k=O[b]
			if k is I:k=O[b]=L.two(b,b,0,I,T)/i[b]
			return a,k
		if c>E:return P,P
		e=A3[c].get(b)
		if e is not I:return e
		k=O[b]
		if k is I:k=O[b]=L.two(b,b,0,I,T)/i[b]
		sp=D-b
		if sp<zp:d=j(AP[zp:],AO[c][zp-sp:b+1])/i[b]
		else:d=j(AP[sp:],AO[c][:b+1])/i[b]
		r=d,k if k<d else d;A3[c][b]=r;return r
	def l(f,j,g,eb=.02):d,e=f-g-eb,f+g+eb;c,i=F(an(N*(d-j)+.5)),F(an(N*(e-j)+.5));return((d,e,c),)if c==i else((d,j+(c+.5)/N,c),(j+(c+.5)/N,e,i))
	def AQ(o,p,k,hw=.25,eb=.02):return AQr(o,p,(k,),hw,eb)[0]
	def AR(k,m,d,hw=.25,eb=.02):q_,g_=ARr(k,m,(d,),hw,eb);return q_[0],g_[0]
	def AS(c,b,hw=.25,eb=.02):d=eb+.5*A;e=F(an(N*(c-hw-eb-(b+a))+.5));return H(AD(A,e)[0]for A in C(n(K,H(A5,F(an((c-hw-d)/A)))),n(K,H(A5,F(ao((c+hw+d+a)/A))))+1))
	def AQr(o,p,ks,hw=.25,eb=.02):
		h=eb+.5*A;d0,e0=o-hw-eb,o+hw+eb;c0,i0=F(an(N*(d0-p)+.5)),F(an(N*(e0-p)+.5));nk=k(ks);out=[a]*nk
		for m,q,f in(((d0,e0,c0),)if c0==i0 else((d0,p+(c0+.5)/N,c0),(p+(c0+.5)/N,e0,i0))):
			if f<=0:continue
			if f>E:return[P]*nk
			i_=A1[f];p1_=P1[f];a6_=A6[f];m0,q0=(m-h)*AC,(q+h)*AC;fl,cl=an,ao;pk=-1;pv=a
			for ix,kv in am(ks):
				c=fl(m0-kv*AC);c=S if c<S else(K if c>K else c);d=cl(q0-kv*AC);d=S if d<S else(K if d>K else d);k_=c<<12|d
				if k_==pk:v_=pv
				else:
					v_=i_.get(k_)
					if v_ is I:
						v_=a
						for e in C(c,d+1):
							b=p1_.get(e)
							if b is I:sp=D-e;b=(j(A7[z7:],a6_[z7-sp:e+1])if sp<z7 else j(A7[sp:],a6_[:e+1]))*t/A0[e];b=P if b<P else a if b>a else b;p1_[e]=b
							if b<v_:v_=b
						i_[k_]=v_
					pk=k_;pv=v_
				if v_<out[ix]:out[ix]=v_
		return out
	R1=[{}for _ in C(E+1)]
	def ARr(k_,m,ks,hw=.25,eb=.02):
		c=eb+.5*A;d0,e0=k_-hw-eb,k_+hw+eb;c0,i0=F(an(N*(d0-m)+.5)),F(an(N*(e0-m)+.5));nk=k(ks);oq=[P]*nk;og=[P]*nk;fl,cl=an,ao
		for v,w,h in(((d0,e0,c0),)if c0==i0 else((d0,m+(c0+.5)/N,c0),(m+(c0+.5)/N,e0,i0))):
			v0,w0=(v-c)*AC,(w+c)*AC
			if h<=0:
				pk=-1;pg=P
				for ix,kv in am(ks):
					o=fl(v0-kv*AC);o=S if o<S else(K if o>K else o);p=cl(w0-kv*AC);p=S if p<S else(K if p>K else p);k_=o<<12|p;oq[ix]=a
					if k_==pk:g=pg
					else:
						g=P
						for b in C(o,p+1):
							e=O[b]
							if e is I:e=O[b]=L.two(b,b,0,I,T)/i[b]
							if e>g:g=e
						pk=k_;pg=g
					if g>og[ix]:og[ix]=g
			elif h<=E:
				t_,s,rc=A3[h],AO[h],R1[h];pk=-1;pq=pg=P
				for ix,kv in am(ks):
					o=fl(v0-kv*AC);o=S if o<S else(K if o>K else o);p=cl(w0-kv*AC);p=S if p<S else(K if p>K else p);k_=o<<12|p
					if k_==pk:q_,g=pq,pg
					else:
						rv=rc.get(k_)
						if rv is I:
							q_=g=P
							for b in C(o,p+1):
								v_=t_.get(b)
								if v_ is I:
									e=O[b]
									if e is I:e=O[b]=L.two(b,b,0,I,T)/i[b]
									sp=D-b;f=(j(AP[zp:],s[zp-sp:b+1])if sp<zp else j(AP[sp:],s[:b+1]))/i[b];r=e if e<f else f;t_[b]=(f,r)
								else:f,r=v_
								if f>q_:q_=f
								if r>g:g=r
							rv=rc[k_]=(q_,g)
						else:q_,g=rv
						pk=k_;pq,pg=q_,g
					if q_>oq[ix]:oq[ix]=q_
					if g>og[ix]:og[ix]=g
		return oq,og
	AE=g(get_rg_bin=AQ,get_rg_row=AQr,get_sf_bin=AR,get_sf_row=ARr,get_sf_nonprim=AS,segs=l,ret_1d_sf=L,bstep=A,W_MAX=E,pad=AL,sv_rg_sum_350=a0,sv_rg_ref_350=U.co(AG)[Y],sv_sf_sum_350=a1,sv_sf_ref_350=L.co(r)[Y]);AB[e]=AE;return AE
def Kq(M):G='segs';B=M.OP['slack'];I=478.;K=F(an(O*(I-B)+.5));L=128-K;N=H(F(an(O*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));Q=F(ao(128.+O*B+.5+(N-O)*I+.02));A=Ih(M,pmin=M.OP[BQ],B=M.OP[BP],odd=2,scale=O,bstep=.25);R=V(A[CF]-A[AW])/H(A[AW],1e-30);S=V(A[CE]-A[AV])/H(A[AV],1e-30);T,U=A[BO](468.25,B,P);W=A[BN](468.25,B,P);X=J(1 for A in C(4501)if not(6<=F(an(O*(19.+A*.01)+.5))<=22 and V(F(an(O*(19.+A*.01)+.5))-O*(19.+A*.01))<=.5+1e-12));E=c({A[1]for A in M.load_data()['pool_quad']['bins']if A[2]});Y=J(1 for C in E if D(A[G](C,B,.25,.016))==2);Z=AL(1<=D(A[G](C,B,.25,.016))<=2 for C in E)and Y>=18;return g(ok=K<=128 and L>=0 and Q<=255 and R<.0005 and S<.0005 and X==0 and.9<W<a and U<=T and Z,slack=B,bstep=A[CD],n_ng_bins=D(E))
Aa=I;a0=True;W29_JB96_ON=True;W52_JB4096_ON=True;AC={}
def JB():
	S=bool(a0);J9=bool(S and W29_JB96_ON);J5=bool(J9 and W52_JB4096_ON);ck=(S,J9,J5)
	if ck in AC:return AC[ck]
	r=12 if J5 else(10 if J9 else 6);mc=32 if J5 else(24 if J9 else 12);L={(0,0):Fr(1,2)};s=Fr(1,2)
	for O in C(1,r):t=Fr(1,3**O);L[2,O]=t;s-=t
	L[2,r]=s;assert J(L.values())==1
	def Q(x,y):
		A={}
		for((C,D),E)in x.items():
			for((F,G),H)in y.items():B=C+F,D+G;A[B]=A.get(B,Fr(0))+E*H
		return A
	u=Q(Q(Q(L,L),L),{(0,0):Fr(27,28),(6,0):Fr(1,28)});assert J(u.values())==1;a={}
	for((E,G),A)in u.items():O=n(E,mc),n(G,mc);a[O]=a.get(O,Fr(0))+A
	A0=(Fr(7,9),0,0),(Fr(1,9),6,0),(Fr(7,72),0,6),(Fr(1,72),0,9);b=Z(Fr(2,3))+Z(Fr(45,14))*q;d=Z(Fr(17,24))+Z(Fr(9,4))*q;T={}
	for(A1,I,K)in A0:
		for((E,G),A2)in a.items():T[I,K,E,G]=T.get((I,K,E,G),Fr(0))+A1*A2
	H=[];e=P;U=P;V=P;h=Fr(0)
	if S:
		W,Y=log2(7.),log2(19.);ci=1e-09 if J5 else(1e-08 if J9 else 1e-05);gs=4096. if J5 else(1024. if J9 else 64.)
		def v(l,f,g,d,e):
			a=l;b={(0,0):Fr(a+1-f-g,a+1)};h=Fr(f,a+1);i=Fr(g,a+1)
			for c in C(1,e):j=Fr(f,a+1)*Fr(a-1,a**c);k=Fr(g,a+1)*Fr(a-1,a**c);b[c*d,0]=j;b[0,c*d]=k;h-=j;i-=k
			b[e*d,0]=h;b[0,e*d]=i;assert J(b.values())==1;return b
		def i(f,e):
			a={};c=Fr(0)
			for(d,b)in f.items():
				if d==e or Z(b)<ci:c+=b
				else:a[d]=b
			a[e]=c;return a
		j=v(49,4,2,2,7 if J5 else(5 if J9 else 3));A3=i(Q(Q(j,j),j),(0,0));A4=i(v(19,4,2,1,8 if J5 else(6 if J9 else 4)),(0,0));A5=i(T,(0,0,0,0));b+=Z(Fr(49,100))*W+Z(Fr(19,90))*Y;d+=Z(Fr(49,200))*W+Z(Fr(19,180))*Y;k={}
		for((l,m),o)in A3.items():
			for((A6,A7),A8)in A4.items():
				w=o*A8
				if w:R=l*W+A6*Y,m*W+A7*Y;k[R]=k.get(R,Fr(0))+w
		import math as _mt;p={};p0=0;hi=0;D1=_mt.lcm(*(x.denominator for x in A5.values()));D2=_mt.lcm(*(x.denominator for x in k.values()));DD=D1*D2;ct=10000000000 if J5 else(1000000000 if J9 else 1000000)
		a3=[(I,K,E,G,x.numerator*(D1//x.denominator))for(I,K,E,G),x in A5.items()]
		ki=[(l,m,x.numerator*(D2//x.denominator))for(l,m),x in k.items()]
		for(I,K,E,G,n1)in a3:
			a1=I+E*q;a2=K+G*q
			for(l,m,n2)in ki:
				Ai=n1*n2;hi+=Ai
				if Ai*ct<DD:p0+=Ai
				else:R=(F(an((a1+l)*gs))/gs,F(an((a2+m)*gs))/gs);p[R]=p.get(R,0)+Ai
		if p0:p[P,P]=p.get((P,P),0)+p0
		h=Fr(hi,DD)
		for((M,N),Ai)in c(p.items()):
			B=Ai/DD
			if M==0 and N==0:e+=B
			else:U+=B*M;V+=B*N;H.append((B,M,N))
	else:
		for((I,K,E,G),A)in c(T.items()):
			h+=A;B=Z(A)
			if I==0 and K==0 and E==0 and G==0 or B<1e-05:e+=B
			else:M=I+E*q;N=K+G*q;U+=B*M;V+=B*N;H.append((B,M,N))
	H.insert(0,(e,P,P));x=c({A[1]for A in H});y=c({A[2]for A in H});AA={B:A for(A,B)in f(x)};AB={B:A for(A,B)in f(y)};AD=X((A,AA[B],AB[C])for(A,B,C)in H);assert h==1 and U<=b+1e-12 and V<=d+1e-12;z=g(classes=X(H),u_vf=X(x),u_vg=X(y),sparse_fg=AD,ex_f_bits=b,ex_g_bits=d,trunc_f_bits=U,trunc_g_bits=V,n_classes=D(H));AC[ck]=z;return z
def KB(M,a,p_min=24.,d=A):
	B=p_min;K=[A2.comb(3,A)*(2./9.)**A*(2./3.)**(3-A)/(512./729.)for A in C(4)];E=P;H=F(G((d-B)*4));A=(d-B)/H
	for N in C(H):
		D=B+(N+.5)*A;O=2.**(D+.5*A);Q=J(K[A]*exp(-2.**32*(2./3.)**A/O)for A in C(4));I=L+AQ*Q
		if I<M.Il:E+=(M.Il-I)*log((D+.5*A)/(D-.5*A))
	return M.Hh*M.Jr*a*E
def Md(a):
	J=lambda s:re.match('^\\s+[a-z][a-z0-9.]*\\b',s);E={};C=I;B=1
	for H in A7.ko(a):
		G=H.strip()
		if G.startswith(AA):C=G.split()[1];E.setdefault(C,0);B=1;continue
		if G.startswith(AJ):C=I;B=1;continue
		A=H.split(AH,1)[0].rstrip()
		if C is I or not A.strip()or A.endswith(j):continue
		if A.strip().startswith('.rept'):B=F(A.strip().split()[1]);continue
		if A.strip().startswith('.irp'):B=D(A.strip().split(',')[1:]);continue
		if A.strip().startswith(AX):B=1;continue
		if A.strip().startswith('.'):continue
		if J(A):E[C]+=B
	return E
def JJ(al,full=T):
	s=al;M='desc_zero16';y=_C;O='b1_apply';z='emit8_apply';P='lat_apply';J='little';u=P,z,O,Aj,C8,Ai,C7,Ah,A3,Ag,AU,M,y;a3='.arch armv8.7-a+ls64'in A7.ko(s).read();n={A:B for(A,B)in A7._s(s).items()if A in u};a4=sum(1 for B in u for A in n.get(B,[])if not A.endswith(j)and(A.split()[0]in('bl','blr')or A1(B in A for B in('x18','w18',' v0',' v1',' q0',' d0',' z0'))));v={A:A7._c(B)for(A,B)in n.items()}
	def N(a,f,e,so=I,pc0=0):
		b,h=v[a];c={A for(A,B)in am([A for A in n[a]if not A.endswith(':')])if B==so}if so else();A=A7.Em(b,e,ps=4,r0=None);B={}
		for(d,g)in f.items():A.x[d]=g&E
		A.run(pc0,c,tally=B);return sum(B.values()),A.x[:32],bool(A.Z)
	a=random.Random(20261128);A=A4(131072);H={};e=0;h=1024;D,K,m=4096,16384,17;A[D:D+2048]=t(a.getrandbits(8)for A in C(2048));k=A4(A[D:D+2048]);W=a.randrange
	for l in C(h):o=W(2048);A[K+8*l:K+8*l+8]=(D+o).to_bytes(8,J);k[o]=k[o]+m&255
	d,c,c=N(P,{19:K,12:K+8*h,20:K+8*h,21:m},A,'cmp x19, x20');e+=A[D:D+2048]!=k;H[P]=G(d/h,6);r=8192;b,i=16384,40960;Q=[]
	for l in C(r):o=W(2048);A[b+8*l:b+8*l+8]=(D+o).to_bytes(8,J);Q.append(D+o)
	k=A4(A[D:D+2048])
	for L in Q:k[L-D]=k[L-D]+m&255
	d,c,c=N(z,{19:b,12:b+8*r,20:b+8*r,21:m},A,'sub x14, x20, x19',pc0=v[z][1]['e8_apply']);e+=A[D:D+2048]!=k;H[z]=G(d/r,6)
	for L in Q:k[L-D]=k[L-D]+m&255
	d,c,c=N(O,{15:b,12:b+8*r,16:b+8*r,29:m},A,'sub x10, x16, x15');e+=A[D:D+2048]!=k;H[O]=G(d/r,6);w=65536
	for S in(23,31,h+7):
		x=S>>4<<4;a5=S-x;X=[a.randint(1,7)for A in C(S)]
		for(l,R)in f(X):A[b+4*l:b+4*l+4]=R.to_bytes(4,J)
		A[i:i+4*S]=t(4*S);Y=4-(x>>4&3)&3;a6,Z,c=N(Aj,{15:b,16:b+4*x,25:i},A,pc0=Y*4);a7,c,c=N(C8,{15:Z[15],9:b+4*S,25:Z[25]},A)
		if S==h+7:H[Aj]=G((a6-1)/x,6)
		e+=A[i:i+4*S]!=A[b:b+4*S];A[w:w+32768]=t(a.getrandbits(8)for A in C(32768));U=A4(A[w:w+32768]);V=0
		for R in X:V+=R;U[V]=U[V]+m&255
		a8,a0,c=N(Ai,{19:i,20:i+4*x,22:w,21:m},A,pc0=Y*34);a9,c,c=N(C7,{19:a0[19],9:i+4*S,22:a0[22],21:m},A)
		if S==h+7:H[Ai]=G((a8-1)/x,6)
		e+=A[w:w+32768]!=U
		if S<=31:e+=a7+a9-a5*(18./64.+138./64.)>AQ-16.
	for l in C(h):A[b+8*l:b+8*l+8]=W(2048).to_bytes(8,J)
	d,c,c=N(Ah,{15:b,16:b+8*h,25:i},A,'tbz x11, #2, .Lcp_s2');e+=A[i:i+8*h]!=A[b:b+8*h];H[Ah]=G(d/h,6);k=A4(A[D:D+2048])
	for l in C(h):o=F.from_bytes(A[i+8*l:i+8*l+8],J);k[o]=k[o]+m&255
	d,c,c=N(A3,{22:i,23:i+8*h,10:D,19:m},A);e+=A[D:D+2048]!=k;H[A3]=G(d/h,6);p=8192 if full else 4096;B=8192;a1=37;AD=a1*72340172838076673;aa={20:B,28:B+p,**{A:AD for A in C(8)}};d,c,c=N(Ag,aa,A);e+=A[B:B+p]!=t([a1])*p;H[Ag]=G((d-1)/p,6);a2={20:B,28:B+p,19:0x8080808080808080};d,ab,ac=N(AU,a2,A);e+=ab[20]!=B+p or not ac;H[AU]=G((d-1)/p,6)
	for q in(0,63,64,127,511,4095,4096,p-1)if full else(0,64,2047,4095):ad=A[B+q];A[B+q]=128;c,ae,af=N(AU,a2,A);e+=af or ae[20]!=B+(q//4096+1)*4096;A[B+q]=ad
	T=1024;A[B:B+T]=t([55])*T;d,ag,c=N(M,{0:B,1:B+T,**{A:0 for A in C(2,10)}},A);e+=A[B:B+T]!=t(T)or ag[0]!=B+T;H[M]=G(d/T,6);d,ah,ai=N(y,{0:B,1:B+T,19:0x8080808080808080},A);e+=ah[0]!=B+T or not ai;H[y]=G(d/T,6)
	for q in(0,1,7,8,63,64,511,T-1):A[B+q]=128;c,aj,ak=N(y,{0:B,1:B+T,19:0x8080808080808080},A);e+=ak or aj[0]!=B+(q//256+1)*256;A[B+q]=0
	return g(ok=a3 and a4==0 and e==0 and H[P]<=1.251954 and H[z]<=1.251 and H[O]<=1.2503 and H[Aj]<=.281251 and H[Ai]<=2.156251 and H[Ah]<=.531251 and H[A3]<=2.281251 and H[Ag]+H[AU]<=773./4096.+1e-06 and H[M]<=34./1024.+1e-06 and H[y]<=43./256.+1e-06,errs=e)
