aq=2048;ar=1e-22;at=32768
from math import floor as ao,ceil as ap;an=enumerate;am=0x8080808080808080
_C='desc_scan8_u8';AD=an;A5=float;A4=bytearray;At=sorted;t=bytes;k=len;AM=list;Q=int;V=abs;AF='//@end';A6='b.lo';DZ='t4_geom';AG='sieve_sf';AN='large_geo';_c=AF;C7='delta_b1_apply_tail';C8='delta_b1_copy_tail';CD='bstep';CE='sv_sf_sum_350';CF='sv_rg_sum_350';BN='get_rg_bin';BO='get_sf_bin';BP='lg';BQ='p_min';Ag='init8_u8';Ah='x16_bfi_copy';Ai='delta_b1_apply';Aj='delta_b1_copy';A3='x16_nobfi_pos';AU='scan8_u8';y=' ';j=':';import operator as A8,itertools as A9;AR='emit8_step3';AS='emit8_step2';AT='emit8_step1';AO='wheel_skip2_stub';AP='wheel_disp4';AA='//@seg';AV='sv_sf_ref_350';AW='sv_rg_ref_350';l='ex_g_bits';e='trunc_g_bits';d='ex_f_bits';Y='trunc_f_bits';s='small';r='sieve_geo';AX='.endr';o=ValueError;h=zip;c=At;AH='//';AI='ok';AJ=_c;AK=A3;AL=all;X=tuple;A1=any;n=min;g=dict;f=AD;b=True;a=1.;Z=A5;U=',';T=False;P=.0;J=sum;K=pow;I=None;H=max;G=round;F=Q;D=k;C=range;import math as A2,random,re,stor_bound as A7;from fractions import Fraction as Fr;from math import log,log2,exp,sqrt,ceil,floor;from pathlib import Path;W=A2.log(2.);q=log2(3.);E=(1<<64)-1;O=.325;A=29.5;L=2.48;AQ=8e1;i={};AB={}
def Ih(M,pmin=24,B=61.5,odd=2,scale=O,bstep=.5,max_bits=488):
	m=max_bits;d=odd;Q=pmin;N=scale;A=bstep;e=Q,B,d,N,A,m
	if e in AB:return AB[e]
	R=m;D=ap(R/A);E=ap(H(F(ao(N*(Q+A*.01)+.5))/(Q+A*.01)for A in C(F((B-Q)*100)+1))*(R+2))+2;U=M.Retention(B,B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R,tilt=.04,odd=d);L=M.Retention(Z(R),B,prime_min=1<<Q,explicit_bits=14,step=A,max_bits=R+1,tilt=.005,odd=d)
	def o(_y,sf):
		y=[{}for A in C(D+1)];S=P;_q=c(set([Z(Q),Z(B)]+[(A-.5)/N for A in C(F(ao(N*Q+.5)),F(ap(N*B+.5))+2)if Q<(A-.5)/N<B]))
		for(_b,_n)in h(_q[:-1],_q[1:]):
			_c=F(ao(N*.5*(_b+_n)+.5));_r=H(4,F(ap((_n-_b)/.05)));_o=(_n-_b)/_r
			for _z in C(_r):
				_d=_b+(_z+.5)*_o;M=G(_d/A)
				if M>D:continue
				_s=exp(_y*M*A)*_o/_d;S+=_s;y[M][_c]=y[M].get(_c,P)+_s
				for u in C(2,5):
					i=u*M
					if i>D:break
					T=exp(u*_y*M*A-(u-1)*W*_d)*_o/(u*_d)
					if T<=1e-25:break
					if sf:_t=-a if u%2==0 else a;S+=_t*T;U=n(E,u*_c);y[i][U]=y[i].get(U,P)+_t*T
					else:
						S+=T
						for x in C(1,u+1):U=n(E,x*_c);y[i][U]=y[i].get(U,P)+A2.comb(u,x)*(a if x%2==1 else-a)*T
		_u={}
		for _p in C(1,D+1):
			for(I,q)in y[_p].items():
				if q!=P:_u.setdefault(I,[]).append((_p,_p*q))
		z=[]
		for(I,q)in c(_u.items()):
			q.sort();X=0;_v=k(q)
			while X<_v:
				r=X
				while r+1<_v and q[r+1][0]-q[r][0]<=2:r+=1
				Y,v=q[X][0],q[r][0];e=[P]*(v-Y+1)
				for(_A,_B)in q[X:r+1]:e[v-_A]=_B
				z.append((I,Y,v,e,H(V(A)for A in e)));X=r+1
		z.sort(key=lambda x:x[1]);_e=[[P]*(E+1)for A in C(D+1)];s=[[P]*(D+1)for A in C(E+1)];_f=exp(-S);_e[0][0]=_f;s[0][0]=_f;_g=[E+1]*(D+1);_h=[-1]*(D+1);_i=[P]*(D+1);_g[0]=0;_h[0]=0;_i[0]=_f;_C,_D,_w,_j=A8.mul,A9.repeat,map,V;_x=A2.sumprod;_E=n(A[1]for A in z)
		_mx=H;_mn=n
		for l in C(_E,D+1):
			o=_e[l];_F=a/l;j,m=E+1,-1;_G=1e-17*l
			for(I,Y,v,e,_H)in z:
				if Y>l:break
				d=l-v if l>=v else 0;f=l-Y+1
				if _mx(_i[d:f])*_H<_G:continue
				p=_mn(_g[d:f]);_a=_mx(_h[d:f])
				if p>_a:continue
				w=e if l>=v else e[v-l:];t=_a if _a+I<=E else E-I
				if p<=t:
					if f-d==1:
						_I=w[0]
						for b in C(p,t+1):o[b+I]+=_I*s[b][d]
					elif f-d==2:
						K,L=w;J=d+1
						for b in C(p,t+1):g=s[b];o[b+I]+=K*g[d]+L*g[J]
					elif f-d==3:
						K,L,R=w;J=d+1;O=d+2
						for b in C(p,t+1):g=s[b];o[b+I]+=K*g[d]+L*g[J]+R*g[O]
					elif f-d==4:
						K,L,R,_m=w;J=d+1;O=d+2;_l=d+3
						for b in C(p,t+1):g=s[b];o[b+I]+=K*g[d]+L*g[J]+R*g[O]+_m*g[_l]
					elif f-d==5:
						K,L,R,_m,_K=w;J=d+1;O=d+2;_l=d+3;_J=d+4
						for b in C(p,t+1):g=s[b];o[b+I]+=K*g[d]+L*g[J]+R*g[O]+_m*g[_l]+_K*g[_J]
					else:
						for b in C(p,t+1):o[b+I]+=_x(w,s[b][d:f])
					if p+I<j:j=p+I
					if t+I>m:m=t+I
				if _a+I>E:
					_k=P
					for b in C(H(p,E+1-I),_a+1):_k+=_x(w,s[b][d:f])
					if _k:o[E]+=_k;j=n(j,E);m=E
			if j<=m:
				o[j:m+1]=_w(_C,o[j:m+1],_D(_F));_i[l]=H(_w(_j,o[j:m+1]))
				for r in C(j,m+1):s[r][l]=o[r]
				while j<=m and _j(o[j])<1e-26:j+=1
				while m>=j and _j(o[m])<1e-26:m-=1
				_g[l]=j;_h[l]=m
		del s;return _e,S
	p,AF=o(.04,b);Y=n(D,G(350/A));a0=J(p[Y]);A6=[[P]*(D+1)for _ in C(E+2)]
	for a4 in C(D+1):
		rw=p[a4];a7=P
		for a5 in C(E,-1,-1):a7+=rw[a5];A6[a5][a4]=a7
	del p;q,AT=o(.005,T);a1=J(q[Y]);AO=[[P]*(D+1)for _ in C(E+2)]
	for a4 in C(D+1):
		rw=q[a4];a7=P
		for a5 in C(E,-1,-1):a7+=rw[a5];AO[a5][a4]=a7
	del q;t=exp(AF-U.normalizers[r]);AH=U.co(s);u=L.co(s);AI=L.co(AN);v=[P]*(D+1);X=D
	while X>0 and u[X]<ar:X-=1
	for(w,x)in f(AI):
		if x>ar:
			for y in C(n(D-w,X)+1):v[w+y]+=x*u[y]
	A0,i=U.denominator,L.denominator;A1=[{}for _ in C(E+1)];P1=[{}for _ in C(E+1)];A3=[{}for _ in C(E+1)];O=[I]*(D+1);K,S,A5,AL=G((R-4)/A),G(10/A),G(20/A),.02+.5*A;j=A2.sumprod;A7=[A if A>ar else P for A in AH[:D+1]][::-1];AP=[A if A>ar else P for A in v[:D+1]][::-1];AC=1./A;z7=0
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
		f=D-b
		if f<zp:d=j(AP[zp:],AO[c][zp-f:b+1])/i[b]
		else:d=j(AP[f:],AO[c][:b+1])/i[b]
		r=d,k if k<d else d;A3[c][b]=r;return r
	def l(f,b,g,e=.02):c,d=f-g-e,f+g+e;a,i=F(ao(N*(c-b)+.5)),F(ao(N*(d-b)+.5));return((c,d,a),)if a==i else((c,b+(a+.5)/N,a),(b+(a+.5)/N,d,i))
	def AQ(d,p,c,b=.25,a=.02):return AQr(d,p,(c,),b,a)[0]
	def AR(f,m,d,e=.25,c=.02):b,a=ARr(f,m,(d,),e,c);return b[0],a[0]
	def AS(c,b,hw=.25,f=.02):d=f+.5*A;e=F(ao(N*(c-hw-f-(b+a))+.5));return H(AD(A,e)[0]for A in C(n(K,H(A5,F(ao((c-hw-d)/A)))),n(K,H(A5,F(ap((c+hw+d+a)/A))))+1))
	def AQr(B,p,y,x=.25,l=.02):
		w=l+.5*A;m,o=B-x-l,B+x+l;n,H=F(ao(N*(m-p)+.5)),F(ao(N*(o-p)+.5));s=k(y);i=[a]*s
		for T,U,f in(((m,o,n),)if n==H else((m,p+(n+.5)/N,n),(p+(n+.5)/N,o,H))):
			if f<=0:continue
			if f>E:return[P]*s
			J=A1[f];G=P1[f];z=A6[f];Q,R=(T-w)*AC,(U+w)*AC;O,M=ao,ap;u=-1;v=a
			for L,r in an(y):
				d=O(Q-r*AC);d=S if d<S else(K if d>K else d);e=M(R-r*AC);e=S if e<S else(K if e>K else e);h=d<<12|e
				if h==u:c=v
				else:
					c=J.get(h)
					if c is I:
						c=a
						for g in C(d,e+1):
							b=G.get(g)
							if b is I:q=D-g;b=(j(A7[z7:],z[z7-q:g+1])if q<z7 else j(A7[q:],z[:g+1]))*t/A0[g];b=P if b<P else a if b>a else b;G[g]=b
							if b<c:c=b
						J[h]=c
					u=h;v=c
				if c<i[L]:i[L]=c
		return i
	R1=[{}for _ in C(E+1)]
	def ARr(g,m,B,_a=.25,z=.02):
		Z=z+.5*A;G,w=g-_a-z,g+_a+z;n,M=F(ao(N*(G-m)+.5)),F(ao(N*(w-m)+.5));Q=k(B);v=[P]*Q;r=[P]*Q;J,H=ao,ap
		for _c,_d,p in(((G,w,n),)if n==M else((G,m+(n+.5)/N,n),(m+(n+.5)/N,w,M))):
			W,Y=(_c-Z)*AC,(_d+Z)*AC
			if p<=0:
				t=-1;s=P
				for l,q in an(B):
					d=J(W-q*AC);d=S if d<S else(K if d>K else d);e=H(Y-q*AC);e=S if e<S else(K if e>K else e);g=d<<12|e;v[l]=a
					if g==t:c=s
					else:
						c=P
						for b in C(d,e+1):
							h=O[b]
							if h is I:h=O[b]=L.two(b,b,0,I,T)/i[b]
							if h>c:c=h
						t=g;s=c
					if c>r[l]:r[l]=c
			elif p<=E:
				V,_b,U=A3[p],AO[p],R1[p];t=-1;R=s=P
				for l,q in an(B):
					d=J(W-q*AC);d=S if d<S else(K if d>K else d);e=H(Y-q*AC);e=S if e<S else(K if e>K else e);g=d<<12|e
					if g==t:o,c=R,s
					else:
						x=U.get(g)
						if x is I:
							o=c=P
							for b in C(d,e+1):
								X=V.get(b)
								if X is I:
									h=O[b]
									if h is I:h=O[b]=L.two(b,b,0,I,T)/i[b]
									y=D-b;f=(j(AP[zp:],_b[zp-y:b+1])if y<zp else j(AP[y:],_b[:b+1]))/i[b];u=h if h<f else f;V[b]=(f,u)
								else:f,u=X
								if f>o:o=f
								if u>c:c=u
							x=U[g]=(o,c)
						else:o,c=x
						t=g;R,s=o,c
					if o>v[l]:v[l]=o
					if c>r[l]:r[l]=c
		return v,r
	AE=g(get_rg_bin=AQ,get_rg_row=AQr,get_sf_bin=AR,get_sf_row=ARr,get_sf_nonprim=AS,segs=l,ret_1d_sf=L,bstep=A,W_MAX=E,pad=AL,sv_rg_sum_350=a0,sv_rg_ref_350=U.co(AG)[Y],sv_sf_sum_350=a1,sv_sf_ref_350=L.co(r)[Y]);AB[e]=AE;return AE
def Kq(M):G='segs';B=M.OP['slack'];I=478.;K=F(ao(O*(I-B)+.5));L=128-K;N=H(F(ao(O*(19.+A*.01)+.5))/(19.+A*.01)for A in C(4501));Q=F(ap(128.+O*B+.5+(N-O)*I+.02));A=Ih(M,pmin=M.OP[BQ],B=M.OP[BP],odd=2,scale=O,bstep=.25);R=V(A[CF]-A[AW])/H(A[AW],1e-30);S=V(A[CE]-A[AV])/H(A[AV],1e-30);T,U=A[BO](468.25,B,P);W=A[BN](468.25,B,P);X=J(1 for A in C(4501)if not(6<=F(ao(O*(19.+A*.01)+.5))<=22 and V(F(ao(O*(19.+A*.01)+.5))-O*(19.+A*.01))<=.5+1e-12));E=c({A[1]for A in M.load_data()['pool_quad']['bins']if A[2]});Y=J(1 for C in E if D(A[G](C,B,.25,.016))==2);Z=AL(1<=D(A[G](C,B,.25,.016))<=2 for C in E)and Y>=18;return g(ok=K<=128 and L>=0 and Q<=255 and R<.0005 and S<.0005 and X==0 and.9<W<a and U<=T and Z,slack=B,bstep=A[CD],n_ng_bins=D(E))
Aa=I;a0=True;W29_JB96_ON=True;W52_JB4096_ON=True;AC={}
def JB():
	V=bool(a0);o=bool(V and W29_JB96_ON);p=bool(o and W52_JB4096_ON);W=(V,o,p)
	if W in AC:return AC[W]
	_c=12 if p else(10 if o else 6);_b=32 if p else(24 if o else 12);s={(0,0):Fr(1,2)};_d=Fr(1,2)
	for w in C(1,_c):_e=Fr(1,3**w);s[2,w]=_e;_d-=_e
	s[2,_c]=_d;assert J(s.values())==1
	def Q(x,y):
		A={}
		for((C,D),E)in x.items():
			for((F,G),H)in y.items():B=C+F,D+G;A[B]=A.get(B,Fr(0))+E*H
		return A
	_f=Q(Q(Q(s,s),s),{(0,0):Fr(27,28),(6,0):Fr(1,28)});assert J(_f.values())==1;a={}
	for((E,G),A)in _f.items():w=n(E,_b),n(G,_b);a[w]=a.get(w,Fr(0))+A
	_i=(Fr(7,9),0,0),(Fr(1,9),6,0),(Fr(7,72),0,6),(Fr(1,72),0,9);b=Z(Fr(2,3))+Z(Fr(45,14))*q;d=Z(Fr(17,24))+Z(Fr(9,4))*q;M={}
	for(_j,I,K)in _i:
		for((E,G),_k)in a.items():M[I,K,E,G]=M.get((I,K,E,G),Fr(0))+_j*_k
	H=[];e=P;N=P;O=P;h=Fr(0)
	if V:
		R,S=log2(7.),log2(19.);ci=1e-09 if p else(1e-08 if o else 1e-05);T=4096. if p else(1024. if o else 64.)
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
		j=v(49,4,2,2,7 if p else(5 if o else 3));_l=i(Q(Q(j,j),j),(0,0));_m=i(v(19,4,2,1,8 if p else(6 if o else 4)),(0,0));A5=i(M,(0,0,0,0));b+=Z(Fr(49,100))*R+Z(Fr(19,90))*S;d+=Z(Fr(49,200))*R+Z(Fr(19,180))*S;k={}
		for((l,m),_w)in _l.items():
			for((_n,_o),A8)in _m.items():
				_g=_w*A8
				if _g:z=l*R+_n*S,m*R+_o*S;k[z]=k.get(z,Fr(0))+_g
		import math as _mt;L={};Y=0;_a=0;D1=_mt.lcm(*(x.denominator for x in A5.values()));D2=_mt.lcm(*(x.denominator for x in k.values()));U=D1*D2;_s=10000000000 if p else(1000000000 if o else 1000000)
		_r=[(I,K,E,G,x.numerator*(D1//x.denominator))for(I,K,E,G),x in A5.items()];_t=[(l,m,x.numerator*(D2//x.denominator))for(l,m),x in k.items()]
		for(I,K,E,G,_u)in _r:
			a1=I+E*q;_q=K+G*q
			for(l,m,_v)in _t:
				r=_u*_v;_a+=r
				if r*_s<U:Y+=r
				else:z=(F(ao((a1+l)*T))/T,F(ao((_q+m)*T))/T);L[z]=L.get(z,0)+r
		if Y:L[P,P]=L.get((P,P),0)+Y
		h=Fr(_a,U)
		for((t,u),r)in c(L.items()):
			B=r/U
			if t==0 and u==0:e+=B
			else:N+=B*t;O+=B*u;H.append((B,t,u))
	else:
		for((I,K,E,G),A)in c(M.items()):
			h+=A;B=Z(A)
			if I==0 and K==0 and E==0 and G==0 or B<1e-05:e+=B
			else:t=I+E*q;u=K+G*q;N+=B*t;O+=B*u;H.append((B,t,u))
	H.insert(0,(e,P,P));x=c({A[1]for A in H});y=c({A[2]for A in H});AA={B:A for(A,B)in f(x)};AB={B:A for(A,B)in f(y)};_p=X((A,AA[B],AB[C])for(A,B,C)in H);assert h==1 and N<=b+1e-12 and O<=d+1e-12;_h=g(classes=X(H),u_vf=X(x),u_vg=X(y),sparse_fg=_p,ex_f_bits=b,ex_g_bits=d,trunc_f_bits=N,trunc_g_bits=O,n_classes=D(H));AC[W]=_h;return _h
def KB(a,h,i=24.,d=A):
	b=i;K=[A2.comb(3,A)*(2./9.)**A*(2./3.)**(3-A)/(512./729.)for A in C(4)];c=P;e=F(G((d-b)*4));A=(d-b)/e
	for f in C(e):
		D=b+(f+.5)*A;O=2.**(D+.5*A);g=J(K[A]*exp(-2.**32*(2./3.)**A/O)for A in C(4));I=L+AQ*g
		if I<a.Il:c+=(a.Il-I)*log((D+.5*A)/(D-.5*A))
	return a.Hh*a.Jr*h*c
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
		b,h=v[a];c={A for(A,B)in an([A for A in n[a]if not A.endswith(':')])if B==so}if so else();A=A7.Em(b,e,ps=4,r0=None);B={}
		for(d,g)in f.items():A.x[d]=g&E
		A.run(pc0,c,tally=B);return sum(B.values()),A.x[:32],bool(A.Z)
	a=random.Random(20261128);A=A4(131072);H={};e=0;h=1024;D,K,m=4096,16384,17;A[D:D+aq]=t(a.getrandbits(8)for A in C(aq));k=A4(A[D:D+aq]);W=a.randrange
	for l in C(h):o=W(aq);A[K+8*l:K+8*l+8]=(D+o).to_bytes(8,J);k[o]=k[o]+m&255
	d,c,c=N(P,{19:K,12:K+8*h,20:K+8*h,21:m},A,'cmp x19, x20');e+=A[D:D+aq]!=k;H[P]=G(d/h,6);r=8192;b,i=16384,40960;Q=[]
	for l in C(r):o=W(aq);A[b+8*l:b+8*l+8]=(D+o).to_bytes(8,J);Q.append(D+o)
	k=A4(A[D:D+aq])
	for L in Q:k[L-D]=k[L-D]+m&255
	d,c,c=N(z,{19:b,12:b+8*r,20:b+8*r,21:m},A,'sub x14, x20, x19',pc0=v[z][1]['e8_apply']);e+=A[D:D+aq]!=k;H[z]=G(d/r,6)
	for L in Q:k[L-D]=k[L-D]+m&255
	d,c,c=N(O,{15:b,12:b+8*r,16:b+8*r,29:m},A,'sub x10, x16, x15');e+=A[D:D+aq]!=k;H[O]=G(d/r,6);w=65536
	for S in(23,31,h+7):
		x=S>>4<<4;a5=S-x;X=[a.randint(1,7)for A in C(S)]
		for(l,R)in f(X):A[b+4*l:b+4*l+4]=R.to_bytes(4,J)
		A[i:i+4*S]=t(4*S);Y=4-(x>>4&3)&3;a6,Z,c=N(Aj,{15:b,16:b+4*x,25:i},A,pc0=Y*4);a7,c,c=N(C8,{15:Z[15],9:b+4*S,25:Z[25]},A)
		if S==h+7:H[Aj]=G((a6-1)/x,6)
		e+=A[i:i+4*S]!=A[b:b+4*S];A[w:w+at]=t(a.getrandbits(8)for A in C(at));U=A4(A[w:w+at]);V=0
		for R in X:V+=R;U[V]=U[V]+m&255
		a8,a0,c=N(Ai,{19:i,20:i+4*x,22:w,21:m},A,pc0=Y*34);a9,c,c=N(C7,{19:a0[19],9:i+4*S,22:a0[22],21:m},A)
		if S==h+7:H[Ai]=G((a8-1)/x,6)
		e+=A[w:w+at]!=U
		if S<=31:e+=a7+a9-a5*(18./64.+138./64.)>AQ-16.
	for l in C(h):A[b+8*l:b+8*l+8]=W(aq).to_bytes(8,J)
	d,c,c=N(Ah,{15:b,16:b+8*h,25:i},A,'tbz x11, #2, .Lcp_s2');e+=A[i:i+8*h]!=A[b:b+8*h];H[Ah]=G(d/h,6);k=A4(A[D:D+aq])
	for l in C(h):o=F.from_bytes(A[i+8*l:i+8*l+8],J);k[o]=k[o]+m&255
	d,c,c=N(A3,{22:i,23:i+8*h,10:D,19:m},A);e+=A[D:D+aq]!=k;H[A3]=G(d/h,6);p=8192 if full else 4096;B=8192;a1=37;AD=a1*72340172838076673;aa={20:B,28:B+p,**{A:AD for A in C(8)}};d,c,c=N(Ag,aa,A);e+=A[B:B+p]!=t([a1])*p;H[Ag]=G((d-1)/p,6);a2={20:B,28:B+p,19:am};d,ab,ac=N(AU,a2,A);e+=ab[20]!=B+p or not ac;H[AU]=G((d-1)/p,6)
	for q in(0,63,64,127,511,4095,4096,p-1)if full else(0,64,2047,4095):ad=A[B+q];A[B+q]=128;c,ae,af=N(AU,a2,A);e+=af or ae[20]!=B+(q//4096+1)*4096;A[B+q]=ad
	T=1024;A[B:B+T]=t([55])*T;d,ag,c=N(M,{0:B,1:B+T,**{A:0 for A in C(2,10)}},A);e+=A[B:B+T]!=t(T)or ag[0]!=B+T;H[M]=G(d/T,6);d,ah,ai=N(y,{0:B,1:B+T,19:am},A);e+=ah[0]!=B+T or not ai;H[y]=G(d/T,6)
	for q in(0,1,7,8,63,64,511,T-1):A[B+q]=128;c,aj,ak=N(y,{0:B,1:B+T,19:am},A);e+=ak or aj[0]!=B+(q//256+1)*256;A[B+q]=0
	return g(ok=a3 and a4==0 and e==0 and H[P]<=1.251954 and H[z]<=1.251 and H[O]<=1.2503 and H[Aj]<=.281251 and H[Ai]<=2.156251 and H[Ah]<=.531251 and H[A3]<=2.281251 and H[Ag]+H[AU]<=773./4096.+1e-06 and H[M]<=34./1024.+1e-06 and H[y]<=43./256.+1e-06,errs=e)
