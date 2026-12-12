import functools,json,math,operator as _OP,re;from fractions import Fraction as F;from pathlib import Path;_SP=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));_CM_MOD=None;_HI_LIM=3*(1<<49);_HI_BITS=((56,((1<<56)-1)**2),(48,((1<<48)-1)**2));_HI_NP=None
def _get_cm():
 global _CM_MOD
 if _CM_MOD is None:import cm_models as _C;_CM_MOD=_C
 return _CM_MOD
def _best_1d_ntt3(req,lim=3*(1<<49)):
 k2=max(2,(req-1).bit_length());n2=1<<k2;b=None
 if k2<=49 and n2<=lim:b=(n2,k2,False)
 k3=max(1,((req+2)//3-1).bit_length());n3=3*(1<<k3)
 if k3<=49 and n3<=lim and(b is None or n3<b[0]):b=(n3,k3,True)
 return b
_NTT3_1D_TBL={}
def _ntt3_1d_exact_k(N):
 v=_NTT3_1D_TBL.get(N)
 if v is None:CM=_get_cm();v=(CM.ntt3_F(N),CM.ntt3_F_rt_cached(N),N);_NTT3_1D_TBL[N]=v
 return v
@functools.lru_cache(maxsize=16384)
def _ntt3_2d_56b_opt_hi(m64):
 global _HI_NP
 if _HI_NP is None:_HI_NP=_get_cm().NTT3_PROD
 NP=_HI_NP;l=_HI_LIM;f=(1e30,1e30,0)
 for g,b in _HI_BITS:
  if f[0]<1e29:break
  mb=(m64*64+g-1)//g
  if mb*b>=NP:continue
  if mb<=l:
   k2=(mb-1).bit_length()
   if k2<2:k2=2
   n2=1<<k2;b0=(n2,k2,False)if(k2<=49 and n2<=l)else None;q3=(mb+2)//3;k3=(q3-1).bit_length()
   if k3<1:k3=1
   n3=3*(1<<k3)
   if k3<=49 and n3<=l and(b0 is None or n3<b0[0]):b0=(n3,k3,True)
   if b0 and b0[0]*b<NP:
    N,kn,r3=b0;r=float(N)*(27.50*kn+(16.0 if(kn&1)else 0.0)+(86.0 if r3 else 0.0)+(96.0 if N>(1<<26)else 0.0)+168.0);p=float(N)*(27.90*kn+(20.0 if(kn&1)else 0.0)+(90.0 if r3 else 0.0)+(96.0 if N>(1<<26)else 0.0)+288.0)
    return(r,p,N,(N*g)>>6)
  Lb=(mb+1)>>1;a=(Lb-1).bit_length()
  if a<4:a=4
  i=a//2-2
  if i<2:i=2
  j=a//2+3
  if j>49:j=49
  k=1<<a
  for k1 in range(i,j):
   h=k1+1
   if h>49:continue
   lm=(((Lb-1)>>k1)+1)<<k1
   if lm<k:k=lm
   N1=1<<h;q=((Lb+(1<<k1)-1)>>k1)<<1;k2=(q-1).bit_length()
   if k2<2:k2=2
   n2=1<<k2;b2=(n2,k2,False)if(k2<=49 and n2<=l)else None;q3=(q+2)//3;k3=(q3-1).bit_length()
   if k3<1:k3=1
   n3=3*(1<<k3)
   if k3<=49 and n3<=l and(b2 is None or n3<b2[0]):b2=(n3,k3,True)
   if not b2:continue
   N2,m,n=b2
   if(N1*N2)*b>=NP:continue
   p=27.50*h+(16.0 if(h&1)else 0.0)+(96.0 if N1>(1<<26)else 0.0);s=27.50*m+(16.0 if(m&1)else 0.0)+(86.0 if n else 0.0)+(96.0 if N2>(1<<26)else 0.0);o=float(N1*N2)*(p+s+200.0);d=27.90*h+(20.0 if(h&1)else 0.0)+(96.0 if N1>(1<<26)else 0.0);e=27.90*m+(20.0 if(m&1)else 0.0)+(90.0 if n else 0.0)+(96.0 if N2>(1<<26)else 0.0);c=float(N1*N2)*(d+e+336.0)
   if o<f[0]:f=(o,c,N1*N2,(min(k<<1,(NP-1)//b)*g)>>6)
 assert f[0]<1e29;return f
@functools.lru_cache(maxsize=512)
def _ntt3_2d_56b_opt_lo(m64):
 CM=_get_cm();return CM.ntt3_F(m64),CM.ntt3_F_rt_cached(m64),CM.ntt3_mtot_1d(m64)
def _ntt3_2d_56b_opt_i(m64):
 if m64<=256:return _ntt3_2d_56b_opt_lo(m64)
 if m64<=(1<<49):
  k=(m64-1).bit_length();n3=3*(1<<(k-2));N=n3 if n3>=m64 else (1<<k);v=_NTT3_1D_TBL.get(N);return v if v is not None else _ntt3_1d_exact_k(N)
 return _ntt3_2d_56b_opt_hi(m64)[:3]
def _ntt3_2d_56b_opt(M_prod_64):return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))
def ntt3_2d_56b_F(M_prod_64):
 return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))[0]
def ntt3_2d_56b_mtot(M_prod_64):
 return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))[2]
@functools.lru_cache(maxsize=8192)
def _gbatch_body(sl,L,l_top):
 G=L+4;PT=RT=a=0.0;h=sl;p=_ntt3_2d_56b_opt_i;u=_ntt3_2d_56b_opt_hi;x=L-l_top;t=_NTT3_1D_TBL.get;d=1<<49
 for j in range(1,L+1):
  nj=h<<1;w=1<<(L-j);n=(j>x)
  if 256<nj<=d-G-2:
   k=(nj-1).bit_length();n3=3<<(k-2);N=n3 if n3>=nj else (1<<k);v=t(N)
   if v is None:v=_ntt3_1d_exact_k(N)
   g,e,m=v;f=32.0*m if n else 0.0;PT+=w*(g+f+4.0*h)
   if nj+G+2<=N:
    l=e+f;i=(5.0/3.0)*(g+f)
    if l<i:RT+=w*(l+4.0*(h+G));a+=w*48.0*m
    else:RT+=w*(i+4.0*(h+G))
    h=nj;continue
  elif nj>d:
   g,e,m,mh=u(nj);f=32.0*m if n else 0.0;PT+=w*(g+f+4.0*h)
   if nj+G+2<=mh:
    l=e+f;i=(5.0/3.0)*(g+f)
    if l<i:RT+=w*(l+4.0*(h+G));a+=w*48.0*m
    else:RT+=w*(i+4.0*(h+G))
    h=nj;continue
  else:g,_,m=p(nj);f=32.0*m if n else 0.0;PT+=w*(g+f+4.0*h)
  b,c,o=p(nj+G+2);q=32.0*o if n else 0.0;l=c+q+(b-g if b>g else 0.0);s,_,r=p(nj+G);i=(5.0/3.0)*(s+(32.0*r if n else 0.0))
  if l<i:
   RT+=w*(l+4.0*(h+G));a+=w*48.0*o
  else:RT+=w*(i+4.0*(h+G))
  h=nj
 return PT,RT,a
@functools.lru_cache(None)
def gbatch_ntt3_2d_info(pbits,leaf=9,c_leaf=32768.0,l_top=0):
 CM=_get_cm();SP=math.ceil(pbits/64.0);e=(1e30,1,1,0.0);gb=_gbatch_body;g=_ntt3_2d_56b_opt_i;mt=CM.micro_tree_ntt3
 for kg in range(1,65):
  sl=kg*leaf;L=max(1,math.ceil(math.log2((SP+1)/sl)));G=L+4;PT,RT,d=gb(sl,L,l_top);nL=sl<<L;c,_,b=g(2*((SP if SP>nL else nL)+G));a=32.0*b if l_top>0 else 0.0;f=(PT+RT+3.0*(c+a))/(kg*(1<<L))+mt(kg,leaf)/kg+c_leaf
  if f<e[0]:e=(f,kg,L,d)
 return e
def gbatch_ntt3_2d(pbits,leaf=9,c_leaf=32768.0,l_top=0):
 return gbatch_ntt3_2d_info(pbits,leaf,c_leaf,l_top)[0]
def _verify_binary_split_prime_tree_live():
 import cm_models as CM;ps=CM.primes_upto(256)
 def build(arr):
  if len(arr)==1:return(arr[0],None,None)
  mid=len(arr)//2;L,R=build(arr[:mid]),build(arr[mid:]);return(L[0]*R[0],L,R)
 d=build(ps);f=d[0]
 def split(S,node,out):
  if S==1:return
  a,left,b=node
  if left is None:
   e=0
   while S%a==0:
    S//=a;e+=1
   assert S==1 and e>=1;out[a]=e;return
  g_l=math.gcd(S,left[0]%S);S_l,S_r=g_l,S//g_l
  while(g2:=math.gcd(S_l,S_r))>1:
   S_l*=g2;S_r//=g2
  assert S_l*S_r==S and math.gcd(S_l,S_r)==1;split(S_l,left,out);split(S_r,b,out)
 for N,b,a in((2**4*17**3*31**2*97*251*1009*10007,{2:4,17:3,31:2,97:1,251:1},1009*10007),(3**5*19**4*131**2*241*65537,{3:5,19:4,131:2,241:1},65537),(1009*65537,{},1009*65537),):
  S0=math.gcd(N,f%N);c=N//S0
  while(g2:=math.gcd(S0,c))>1:
   S0*=g2;c//=g2
  assert S0*c==N and math.gcd(c,f)==1 and c==a;g={};split(S0,d,g);assert g==b;h=c
  for p,e in g.items():h*=p**e
  assert h==N
 return True
def band_split_2d_ntt3_cost(p_f=48.0,p_g=None,n_rels_upper=2.0**63.790,kh_f=0.057,kh_g=0.0725):
 import cm_models as CM;assert _verify_binary_split_prime_tree_live()
 l=6542.0*(6.0*(10.0+12.0)+48.0);b=10.0*CM.MONT5*((12.0/5.0)**2);f=1.01*(2.0**48.0)/CM.LN2;N=math.ceil(math.log2(1.25506*(2.0**48.0)/(48.0*CM.LN2)));E=math.ceil(f/64.0)
 if p_g is None:
  i=1.01*(2.0**p_f)/CM.LN2;k=i;Hf=Hg=math.ceil(math.log2(1.25506*(2.0**p_f)/(p_f*CM.LN2)));S=gbatch_ntt3_2d(i,leaf=10,c_leaf=32768.0);R=gbatch_ntt3_2d(k,leaf=12,c_leaf=32768.0);a=S+R+14.0*b
  for h in range(Hf):D=max(1024.0,i/(2.0**(h+1)));a+=40.0*(gbatch_ntt3_2d(D,leaf=10,c_leaf=32768.0)+7.0*b)
  for h in range(Hg):D=max(1024.0,k/(2.0**(h+1)));a+=48.0*(gbatch_ntt3_2d(D,leaf=12,c_leaf=32768.0)+7.0*b)
  I=math.ceil(i/64.0);H=math.ceil(k/64.0);e=(math.ceil(math.log2(I))*ntt3_2d_56b_F(I)+100.0*I)+(math.ceil(math.log2(H))*ntt3_2d_56b_F(H)+100.0*H);c=(Hf+1)*4.0*math.ceil(math.log2(I))*ntt3_2d_56b_F(I)+(Hg+1)*4.0*math.ceil(math.log2(H))*ntt3_2d_56b_F(H);q=((Hf+1)*I+(Hg+1)*H)*8.0;assert q<2.0**64;m=l+a+(1<<24);g=n_rels_upper*m+c+e;return m,math.log2(g/20000.0),q
 C,x,t,A=gbatch_ntt3_2d_info(f,leaf=12,c_leaf=32768.0);B,w,s,z=gbatch_ntt3_2d_info(f,leaf=12,c_leaf=32768.0);a=C+B+15.0*b
 for h in range(N):D=max(1024.0,f/(2.0**(h+1)));a+=40.0*(gbatch_ntt3_2d(D,leaf=12,c_leaf=32768.0)+7.0*b)+48.0*(gbatch_ntt3_2d(D,leaf=12,c_leaf=32768.0)+7.0*b)
 p=2.0*max((t+1.0)*(12.0*x*(1<<t))*8.0,(s+1.0)*(12.0*w*(1<<s))*8.0);u=(N+1)*E*8.0+max(A,z)+p+72.0*ntt3_2d_56b_mtot(2*E)+768.0*(2.0**49);e=math.ceil(math.log2(E))*ntt3_2d_56b_F(E)+100.0*E;c=(N+1)*8.0*math.ceil(math.log2(E))*ntt3_2d_56b_F(E);d=u
 for M,L,J,P in((p_f,kh_f,12,15.0),(p_g,kh_g,12,16.0)):
  n=CM.pbits_split(M,L);G=1<<max(0,int(math.log2(max(1.0,n/(2.0**59.0)))))
  while True:
   o=n/float(G);j=math.ceil(o/64.0);K=max(1,math.ceil(math.log2(max(2.0,1.25506*L*(2.0**M)/(M*CM.LN2*G)))));Q,O,T,v=gbatch_ntt3_2d_info(o,leaf=J,c_leaf=32768.0);y=2.0*(T+1.0)*(J*O*(1<<T))*8.0;r=(K+1)*j*8.0+v+y+72.0*ntt3_2d_56b_mtot(2*j)+768.0*(2.0**49)
   if r<14.0*(2.0**60):break
   G*=2
  d=max(d,r);a+=G*(Q+7.0*b)
  for h in range(K):D=max(1024.0,o/(2.0**(h+1)));a+=P*(gbatch_ntt3_2d(D,leaf=J,c_leaf=32768.0)+7.0*b)
  e+=G*(math.ceil(math.log2(j))*ntt3_2d_56b_F(j)+100.0*j);c+=G*(K+1)*4.0*math.ceil(math.log2(j))*ntt3_2d_56b_F(j)
 assert d<2.0**64;m=l+a+(1<<24);g=n_rels_upper*m+c+e;return m,math.log2(g/20000.0),d
def exact_pmf_ccdf(qr,nb,sb,sf,lb=None,kmax=4,w_min=0):
 st=qr.step;n=round(nb/st);C=qr._get_C(sf);W=len(C)-1
 if n<0 or n>qr.length:return[0.0]*(W+1),[0.0]*(W+2)
 g=qr.length if qr.length<2048 else 2048
 if sf:
  rb=(math.floor(math.ceil(nb)/qr._lmin)+1)*0.0625;b=9**9 if sb is None else math.floor((sb-rb-0.125)/st)
  if b<0:return[0.0]*(W+1),[0.0]*(W+2)
  q=n if n<g else g;c=g if b>=q else b;m,i,o=qr._m_conv(c,None,True);e=qr.sel_norm/qr.denominator[n]
 else:
  q=n if n<g else g
  if sb is None:
   c=g;v=None
  else:
   c=math.floor((sb+0.25)/st)
   if c<0:return[0.0]*(W+1),[0.0]*(W+2)
   if c>g:c=g
   v=(kmax,lb,(qr.cap(nb)+2)/16.0+0.25)
  m,i,o=qr._m_conv(c,v,False);e=1.0/qr.denominator[n]
 qi=qr.q_i;D=qr._dmax;l=2*D+1;a=getattr(qr,"_C_rev_cache",None)
 if a is None:
  a={};qr._C_rev_cache=a
 f=a.get(sf)
 if f is None:
  f=[]
  for wv in range(W+1):
   y=C[wv];j0=next((j for j,x in enumerate(y)if x!=0.0),l);j1=l-1-next((j for j,x in enumerate(reversed(y))if x!=0.0),l);u=wv*qi-D;f.append((y[j0:j1+1][::-1],u+j1,u+j0)if j0<=j1 else None)
  a[sf]=f
 d=q if q<o else o;p=[0.0]*(W+1);k=(n-d-D)//qi
 if k<w_min:k=w_min
 h=(n-i+D)//qi+1
 if h>W:h=W
 sp=_SP
 for wv in range(k,h+1):
  w=f[wv]
  if w is None:continue
  s,s1,s0=w;b0=n-s1;b1=n-s0;k0=b0 if b0>=i else i;k1=b1 if b1<=d else d
  if k0<=k1:
   if k0==b0 and k1==b1:p[wv]=sp(m[k0:k1+1],s)*e
   else:o0=k0-b0;p[wv]=sp(m[k0:k1+1],s[o0:o0+(k1-k0+1)])*e
 t=[0.0]*(W+2);r=0.0
 for wv in range(h,w_min-1,-1):
  r+=p[wv];t[wv]=0.0 if r<0.0 else (1.0 if r>1.0 else r)
 return p,t
def exact_ccdf_2stage_full(qr,nb,sb,lb,kmax,c_p1_l,c_mr_l,c_p2_l):
 st=qr.step;n=round(nb/st);C=qr._get_C(False);W=len(C)-1
 if n<0 or n>qr.length:return[0.0]*(W+2)
 J=qr.length if qr.length<2048 else 2048;aj=n if n<J else J;h=min(J,math.floor((sb+0.25)/st));M=(kmax,lb,(qr.cap(nb)+2)/16.0+0.25);sm=qr.co("small");lg=qr.co("large_geo");w1=qr.weights["large_geo"];e0=math.exp(-qr.normalizers["large_geo"]);w0,ak,w2=M;B=("lg_f_pair",h,M);K=qr._qc.get(B)
 if K is None:
  a=[];d=[]
  for l in range(0,h+1):
   v=lg[l]
   if v and(l*st<=w2 or any(qr.X*k-w2<=l*st<=ak*k+w2 for k in range(1,w0+1))):
    a.append(v)
    if l==0:d.append(0.0)
    else:
     U=max(2,min(8,math.ceil((l*st+1.0)/64.0)));g2=max(0.0,v-e0*w1[l])if any(qr.X*k-w2<=l*st<=ak*k+w2 for k in range(2,w0+1))else 0.0;ai=c_mr_l[U]*(2.0 if g2==0.0 else 1.0);d.append(v*ai+g2*c_p2_l[U])
   else:a.append(0.0);d.append(0.0)
  while len(a)>1 and a[-1]==0.0:a.pop()
  while len(d)>1 and d[-1]==0.0:d.pop()
  K=(a,d);qr._qc[B]=K
 a,d=K;L=_SP;A=("lg_spans",h,M);c=qr._qc.get(A)
 if c is None:
  b=[];ii=1;L1=len(a)
  while ii<L1:
   while ii<L1 and a[ii]==0.0:ii+=1
   if ii>=L1:break
   i0=ii
   while ii<L1 and a[ii]!=0.0:ii+=1
   b.append((i0,ii-1,a[i0:ii][::-1],ii-i0,a[i0:ii]))
  c=b;qr._qc[A]=c
 b=c;o=("2s_inc",h,M);e=qr._qc.get(o);l0=a[0];G=(abs(st-0.25)<1e-12 and abs(nb-n*0.25)<1e-12)
 if e is not None and e[3]<256 and G:
  j,f,u,ac=e
  if n>=j and n-j<=16:
   p=[]
   for w in range(2,12):
    c0=j-256*w+4;c1=n-256*w+4;T=c0 if c0>0 else 0;V=c1 if c1<=f else f+1
    if T<V:
     cw=c_p1_l[w+1]-c_p1_l[w]
     for k in range(T,V):
      if sm[k]!=0.0:p.append((k,sm[k]*cw))
   for k in range(f+1,aj+1):
    if sm[k]!=0.0:
     ae=n-k;wk=2 if ae<=508 else (((ae+3)>>8)+1)
     if wk>12:wk=12
     p.append((k,sm[k]*c_p1_l[wk]))
   if len(p)<=160:
    mc=list(u);ag=_OP.add
    for k,dv in p:
     if l0:mc[k]+=dv*l0
     t=J-k
     for i0,i1,_,_,ab in b:
      if i0>t:break
      I=i1 if i1<=t else t;P=k+i0;Q=k+I+1;mc[P:Q]=list(map(ag,mc[P:Q],map(dv.__mul__,ab if I==i1 else ab[:I-i0+1])))
    qr._qc[o]=(n,aj,mc,ac+1)
   else:e=None
  else:e=None
 else:e=None
 if e is None:
  r=[sm[k]*c_p1_l[max(2,min(12,math.ceil((max(64.0,nb-k*st)+1.0)/64.0)))]for k in range(aj+1)];q=r+[0.0]*(J-aj);mc=[0.0]*(J+1)
  if l0:
   for H in range(aj+1):mc[H]=l0*r[H]
  for i0,i1,y,Ls,_ in b:
   if i0>J:break
   for H in range(i0,J+1):
    I=H if H<i1 else i1
    if I==i1:mc[H]+=L(y,q[H-i1:H-i0+1])
    else:mc[H]+=L(y[Ls-1-(I-i0):Ls],q[H-I:H-i0+1])
  if G:qr._qc[o]=(n,aj,mc,0)
 E=("conv_m2",h,M);m2=qr._qc.get(E)
 if m2 is None:
  m2=[0.0]*(J+1);L2=len(d)
  for i0,i1,_,_,_ in b:
   if i0>=L2 or i0>J:break
   j1=i1 if i1<L2 else L2-1;s=d[i0:j1+1][::-1];ah=j1-i0+1
   for H in range(i0,J+1):
    I=H if H<j1 else j1
    if I==j1:m2[H]+=L(s,sm[H-j1:H-i0+1])
    else:m2[H]+=L(s[ah-1-(I-i0):ah],sm[H-I:H-i0+1])
  qr._qc[E]=m2
 m=list(map(_OP.add,mc[:aj+1],m2[:aj+1]))
 ml=len(m)-1;N=next((i for i,x in enumerate(m)if x!=0.0),ml+1);S=ml-next((i for i,x in enumerate(reversed(m))if x!=0.0),ml+1);z=1.0/qr.denominator[n];qi=qr.q_i;D=qr._dmax;af=qr._C_rev_cache[False];g=aj if aj<S else S;Y=[0.0]*(W+1);aa=max(0,(n-g-D)//qi);O=min(W,(n-N+D)//qi+1)
 for wv in range(aa,O+1):
  ad=af[wv]
  if ad is None:continue
  R,s1,s0=ad;b0=n-s1;b1=n-s0;k0=b0 if b0>=N else N;k1=b1 if b1<=g else g
  if k0<=k1:
   if k0==b0 and k1==b1:Y[wv]=L(m[k0:k1+1],R)*z
   else:o0=k0-b0;Y[wv]=L(m[k0:k1+1],R[o0:o0+(k1-k0+1)])*z
 X=[0.0]*(W+2);Z=0.0
 for wv in range(O,-1,-1):Z+=Y[wv];X[wv]=0.0 if Z<0.0 else Z
 return X
def eval_cold_np_2d_collection(pool,op,det,ret_f,cst_f,ret_g_sh,cst_g_sh,p_f,p_g_shells,c_fbatch,c_g_extra,stage_b_sp_fn,f2s_cfg=None,):
 import cm_models as CM;lf,lg=op["lf"],op["lg"];alpha_f,alpha_g_ge3,kap2_g=op["alpha_f"],op["alpha_g_ge3"],op["kap2_g"];q_g=float(det["b1_q_g"]);b7=float(det["b1_q_f"]);assert abs(q_g-b7)<1e-12;sbf,sbg=float(det["sbf"]),float(det["sbg"]);am=(pool.get("hist_enc")=="cls_tgu_dj_v2");delta_jw=int(det["delta_jw"]);assert am or delta_jw>=1;_slg=float(det["sl_g_tgt"]);_tlo=int(det["tg_u8_min"]);_thi=int(det["tg_u8_max"]);aQ,aR=float(det.get("kh_g",0.08)),float(det.get("kh_f",0.08));cd=float(round(ret_g_sh[0]._lmin));_rmg=max(round(b/q_g)/b for b in[cd+i/16.0 for i in range(int(round((72.0-cd)*16.0))+1)]);hs=float(pool.get("hist_step",0.25));hh=0.5*hs;aq=list(pool["v_shares"]);d=pool["hist_shells"];assert abs(p_g_shells[0]-p_g_shells[1])<1e-12;cj=float(p_g_shells[0]);ret_g,ca=ret_g_sh[0],cst_g_sh[0];_,cb=exact_pmf_ccdf(ret_f,540.25,sbf,True);assert max(abs(cb[w]-ret_f.at_u8(540.25,w,sbf))for w in range(len(cb)-1))<1e-11;_,cc=exact_pmf_ccdf(ca,664.0,sbg,False,lg,int(sbg//cj));assert max(abs(cc[w]-ca.survivor_upper_u8(664.0,w,sbg,lg,int(sbg//cj)))for w in range(len(cc)-1))<1e-11
 ah=sorted({r[0]for k in range(2)for r in d[k]});V=sorted({r[1]for k in range(2)for r in d[k]});g=sorted({x for bf in ah for x in(bf,bf+hs)});m=sorted({x for bgo in V for x in(bgo,bgo+hs)});an=sorted({x for k in range(2)for r in d[k]if r[3]>0.0 for x in(r[0],r[0]+hs)});ab=sorted({x for k in range(2)for r in d[k]if r[3]>0.0 for x in(r[1],r[1]+hs)});B={x:exact_pmf_ccdf(cst_f,x,None,False)[1]for x in g};ae={x:exact_pmf_ccdf(cst_f,x,sbf,False,lf,int(sbf//p_f))[1]for x in g};h={x:exact_ccdf_2stage_full(cst_f,x,sbf,lf,int(sbf//p_f),f2s_cfg[0],f2s_cfg[1],f2s_cfg[2])for x in g}if f2s_cfg is not None else None;_rf_pt={x:exact_pmf_ccdf(ret_f,x,sbf,True)[1]for x in an};A={x:exact_pmf_ccdf(ca,x,None,False,w_min=_tlo-1)[1]for x in m};ad={x:exact_pmf_ccdf(ca,x,sbg,False,lg,int(sbg//cj),w_min=_tlo-1)[1]for x in m};_rg_pt={x:exact_pmf_ccdf(ret_g,x,sbg,True,w_min=_tlo-1)[1]for x in ab};W_F=len(B[g[0]])-2;W_G=len(A[m[0]])-2;_wf_off=W_F+1;b3=[0.0]*(W_F+W_G+4);au={}
 for bf in ah:
  bU=[min(1.0,1.25*(a if a>b else b))for a,b in zip(B[bf],B[bf+hs])];cs=[min(1.0,1.25*(a if a>b else b))for a,b in zip(ae[bf],ae[bf+hs])];ck=([1.25*(a if a>b else b)for a,b in zip(h[bf],h[bf+hs])][::-1]+[1.25*max(h[bf][0],h[bf+hs][0])]*(W_G+2))if h is not None else None
  if bf in _rf_pt and(bf+hs)in _rf_pt:
   ch=[0.5*(a+b)for a,b in zip(_rf_pt[bf],_rf_pt[bf+hs])];ci=_rf_pt[bf+hs];N=ch[::-1]+[ch[0]]*(W_G+2);O=ci[::-1]+[ci[0]]*(W_G+2)
  else:N=O=b3
  ax=stage_b_sp_fn(float(bf+hs),aR);aF=20000.0+ax;P=bU[::-1]+[bU[0]]*(W_G+2);av=cs[::-1]+[cs[0]]*(W_G+2);K=[aF*a+b for a,b in zip(P,ck)]if ck is not None else [aF*a+c_fbatch*b for a,b in zip(P,av)];qf=min(1.0,2.0*CM.rho_exact((bf+alpha_f)/lf));bG=bf+hh+alpha_f;bF=bf+hs+alpha_f;au[bf]=(N,O,av,P,K,qf,CM.rho_db(bG/lf,bG),CM.rho_db(bF/lf,bF),N[-1],O[-1],av[-1],P[-1],K[-1])
 def _nz_span(arr):
  lo=0;n=len(arr)
  while lo<n and arr[lo]==0.0:lo+=1
  if lo>=n:return(n,-1,arr,[],[0.0]*(n+1))
  hi=n-1
  while hi>lo and arr[hi]==0.0:hi-=1
  suf=[0.0]*(n+1);ac=0.0
  for i in range(hi,lo-1,-1):ac+=arr[i];suf[i]=ac
  for i in range(lo):suf[i]=ac
  return(lo,hi,arr,arr[lo:hi+1],suf)
 b2=(W_G+1,-1,[],[],[0.0]*(W_G+2));at={}
 for bgo in V:
  ce=[min(1.0,a if a>b else b)for a,b in zip(A[bgo],A[bgo+hs])];cs=[min(1.0,a if a>b else b)for a,b in zip(ad[bgo],ad[bgo+hs])];pa=_nz_span([max(0.0,ce[w]-ce[w+1])for w in range(W_G+1)]);pb=_nz_span([max(0.0,cs[w]-cs[w+1])for w in range(W_G+1)])
  if bgo in _rg_pt and(bgo+hs)in _rg_pt:
   ch=[0.5*(a+b)for a,b in zip(_rg_pt[bgo],_rg_pt[bgo+hs])];ci=_rg_pt[bgo+hs];bk=_nz_span([max(0.0,ch[w]-ch[w+1])for w in range(W_G+1)]);bl=_nz_span([max(0.0,ci[w]-ci[w+1])for w in range(W_G+1)])
  else:bk=bl=b2
  bE=bgo+hh+alpha_g_ge3+1.0+kap2_g;bD=bgo+hs+alpha_g_ge3+1.0+kap2_g;at[bgo]=(bk,bl,pa,pb,ce,cs,CM.rho_db(bE/lg,bE),CM.rho_db(bD/lg,bD))
 b5=lambda x:max(_tlo,min(_thi,max(int(round((x-_slg)/q_g)),128+math.floor(x*_rmg)-248)));aw=set();Z={};U=C=j=L=W=G=Q=J=D=0.0;t=s=o=0.0;l=0.0;q={};p={};sp=_SP;aB=p.get;aJ=aw.__contains__;az=aw.add;ao=Z.get;ay=q.get
 for k in range(2):
  vk=aq[k];bs=br=ag=ap=bK=aD=X=bt=bC=0.0
  for bO in d[k]:
   if am:bf,bgo,a7,wc,wk,aV,bq=bO
   else:bf,bgo,a7,wc,wk,aV=bO;bq=delta_jw
   if a7>l:l=a7
   bP=(bf,bgo,aV,bq);a8=aB(bP)
   if a8 is None:
    b4=(bgo,aV)
    if not aJ(b4):assert _tlo<=aV<=_thi and aV>=b5(bgo)and(128-aV)+math.floor((bgo+hs)*_rmg)<=249<=255;az(b4)
    a8=[None,None];p[bP]=a8
   bc,bd=a8
   if(wc>0.0 and bc is None)or(wk>0.0 and bd is None):
    tjw=aV+bq;aS=_wf_off-tjw;f=aV if aV>=(tjw-W_F)else (tjw-W_F);N,O,bH,aE,K,qf,aN,aM,bI,bJ,bY,bu,aG=au[bf];bk,bl,pa,pb,ce,bX,aL,aK=at[bgo];bh=tjw-1
    if wc>0.0 and bc is None:
     bV,bm,bz,_,by=bk;a0=f if f>bV else bV
     if a0<=bm:
      if a0>=tjw:ai=bI*by[a0]
      elif bh<bm:ai=sp(bz[a0:tjw],N[aS+a0:_wf_off])+bI*by[tjw]
      else:ai=sp(bz[a0:bm+1],N[aS+a0:aS+bm+1])
     else:ai=0.0
     bW,bo,bB,_,bA=bl;a0=f if f>bW else bW
     if a0<=bo:
      if a0>=tjw:M=bJ*bA[a0]
      elif bh<bo:M=sp(bB[a0:tjw],O[aS+a0:_wf_off])+bJ*bA[tjw]
      else:M=sp(bB[a0:bo+1],O[aS+a0:aS+bo+1])
     else:M=0.0
     bx=aN*aL;aX=aM*aK*M;bc=(bx*ai,bx*M,aX,aX*aX,M>0.0,(int(bf),int(bgo),aV,bq));a8[0]=bc
    if wk>0.0 and bd is None:
     b1,bp,bN,_,bM=pa;a0=f if f>b1 else b1
     if a0<=bp:
      if a0>=tjw:a6=bu*bM[a0]
      elif bh<bp:a6=sp(bN[a0:tjw],aE[aS+a0:_wf_off])+bu*bM[tjw]
      else:a6=sp(bN[a0:bp+1],aE[aS+a0:aS+bp+1])
     else:a6=0.0
     bZ,bb,bL,_,ba=pb;a0=f if f>bZ else bZ;be=bX[aV]*qf
     if a0<=bb:
      if a0>=tjw:y=aG*ba[a0];a9=(bY*ba[a0])if be>0.0 else 0.0
      elif bh<bb:bg=bL[a0:tjw];aH=ba[tjw];y=sp(bg,K[aS+a0:_wf_off])+aG*aH;a9=(sp(bg,bH[aS+a0:_wf_off])+bY*aH)if be>0.0 else 0.0
      else:bg=bL[a0:bb+1];y=sp(bg,K[aS+a0:aS+bb+1]);a9=sp(bg,bH[aS+a0:aS+bb+1])if be>0.0 else 0.0
     else:y=a9=0.0
     aI=a9 if a9<be else be;bd=(a6,y+aI*c_g_extra,ce[aV],ce[aV-1 if aV>0 else 0]);a8[1]=bd
   if wc>0.0:
    bC+=wc;bT,bS,aX,aP,aA,b6=bc;bs+=wc*bT;br+=wc*bS;ag+=wc*aX;ap+=wc*aP
    if aA:
     a4=vk*wc*aX;t+=a4*(bf+hh);s+=a4*(bgo+hh);o+=a4;q[b6]=ay(b6,0.0)+a4
   if wk>0.0:
    a6,aO,af,aC=bd;aj=ao(a7)
    if aj is None:aj=stage_b_sp_fn(float(a7),aQ);Z[a7]=aj
    bK+=wk*(a6*(6500.0+aj)+aO)
    if af>Q:Q=af
    aD+=wk*af;X+=wk*aC;bt+=wk
  assert abs(bt-1.0)<1e-9;U+=vk*bs;C+=vk*br;j+=vk*ag;L+=vk*bK;W+=vk*aD;G+=vk*X;J+=vk*bC;D+=(vk*vk)*max(0.0,ap-ag*ag)/float(pool["n_draws_shell"])
 p.clear();au.clear();at.clear();B.clear();ae.clear();A.clear();ad.clear()
 if h is not None:h.clear()
 cst_f._c.clear();cst_f._qc.clear();cst_f._C_geo=None;ca._c.clear();ca._qc.clear();ca._C_geo=None
 _sd_f_c={};_sd_g_c={}
 def ret_2d_single_draw(l2f,l2go,tgu,_shk,dj_v=None):
  tjw=tgu+(delta_jw if dj_v is None else dj_v);bf_q=round(l2f*4.0)*0.25;a=round(l2go*4.0)*0.25;cf_r=_sd_f_c.get(bf_q)
  if cf_r is None:
   cf=exact_pmf_ccdf(ret_f,bf_q,sbf,True)[1];cf_r=cf[::-1]+[cf[0]]*(W_G+2);_sd_f_c[bf_q]=cf_r
  pg=_sd_g_c.get(a)
  if pg is None:
   cg=exact_pmf_ccdf(ret_g,a,sbg,True)[1];pg=[max(0.0,cg[w]-cg[w+1])for w in range(W_G+1)];_sd_g_c[a]=pg
  a0=tgu if tgu>=(tjw-W_F)else (tjw-W_F)
  if a0>W_G:return 0.0
  b=_wf_off-tjw;return _SP(pg[a0:],cf_r[b+a0:b+W_G+1])
 _rf0_c={};_rf0_b={};_pg0_c={}
 def _get_rf0(x):
  v=_rf0_c.get(x)
  if v is None:
   c=_rf_pt.get(x)
   if c is None:c=exact_pmf_ccdf(ret_f,x,sbf,True)[1]
   c0=c[0];lf_=next((i for i,xv in enumerate(c)if xv<c0),len(c));hf_=len(c)-1-next((i for i,xv in enumerate(reversed(c))if xv>0.0),len(c));v=c[::-1]+[c0]*(W_G+2);_rf0_c[x]=v;_rf0_b[x]=(lf_,hf_)
  return v
 def _get_pg0(x):
  v=_pg0_c.get(x)
  if v is None:
   c=_rg_pt.get(x)
   if c is None:c=exact_pmf_ccdf(ret_g,x,sbg,True,w_min=_tlo-1)[1]
   pa0=[max(0.0,c[w]-c[w+1])for w in range(W_G+1)];lo,hi,arr,nz,suf=_nz_span(pa0);pf=[0.0]*(W_G+2);ac=0.0
   for wi,pv in enumerate(arr):ac+=pv;pf[wi+1]=ac
   v=(lo,hi,arr,nz,arr[::-1],pf,suf);_pg0_c[x]=v
  return v
 _w_den_f={};_w_den_g={};_acc_f={};_acc_g={};al={};ak={};R={};S={};a5=_OP.add
 for (b9,b0,tgu,dj),wv in q.items():
  bf_v=float(b9);aT=float(b0);tjw=tgu+dj;aS=_wf_off-tjw;a0=tgu if tgu>=(tjw-W_F)else (tjw-W_F)
  if a0>W_G:continue
  u=_get_rf0(bf_v+hs);bQ,aZ,bw,b8,_,_,bv=_get_pg0(aT+hs);aa=a0 if a0>bQ else bQ
  if aa<=aZ:
   if aa>=tjw:r0=u[-1]*bv[aa]
   elif tjw-1<aZ:r0=_SP(bw[aa:tjw],u[aS+aa:_wf_off])+u[-1]*bv[tjw]
   else:r0=_SP(b8 if aa==bQ else bw[aa:aZ+1],u[aS+aa:aS+aZ+1])
  else:r0=0.0
  if r0>1e-12:
   bj=al.get(bf_v)
   if bj is None:ef=bf_v+hs+alpha_f;bj=CM.rho_db(ef/lf,ef);al[bf_v]=bj
   bi=ak.get(aT)
   if bi is None:eg=aT+hs+alpha_g_ge3+1.0+kap2_g;bi=CM.rho_db(eg/lg,eg);ak[aT]=bi
   bn=1.0/r0;wf=wv/bj;wg=wv/bi;_w_den_f[bf_v]=_w_den_f.get(bf_v,0.0)+wf;_w_den_g[aT]=_w_den_g.get(aT,0.0)+wg
   if aa<=aZ:
    fk=(bf_v,aT,tjw);fd=S.get(fk)
    if fd is None:S[fk]={aa:wf*bn}
    else:fd[aa]=fd.get(aa,0.0)+wf*bn
   gk=(aT,bf_v,tjw);gd=R.get(gk)
   if gd is None:R[gk]={a0:wg*bn}
   else:gd[a0]=gd.get(a0,0.0)+wg*bn
 z=W_G+1
 for (bf_v,aT,tjw),fd in S.items():
  vf=_acc_f.get(bf_v)
  if vf is None:vf=[0.0]*(W_F+2);_acc_f[bf_v]=vf
  _,aZ,_,_,ar,pf,_=_get_pg0(aT+hs)
  if len(fd)==1:
   aa,e=next(iter(fd.items()));aU=aZ+1
   if aa<=tjw:
    aW=aU if aU<=tjw+1 else (tjw+1);a1=tjw-aW+1;a2=tjw-aa+1;vf[a1:a2]=map(a5,vf[a1:a2],map(e.__mul__,ar[z-aW:z-aa]))
    if aU>aW:vf[0]+=e*(pf[aU]-pf[aW])
   else:vf[0]+=e*(pf[aU]-pf[aa])
  else:
   ks=sorted(fd);e=0.0;nk=len(ks)
   for Y,aa in enumerate(ks):
    e+=fd[aa];aU=ks[Y+1]if Y+1<nk else (aZ+1)
    if aa<=tjw:
     aW=aU if aU<=tjw+1 else (tjw+1);a1=tjw-aW+1;a2=tjw-aa+1;vf[a1:a2]=map(a5,vf[a1:a2],map(e.__mul__,ar[z-aW:z-aa]))
     if aU>aW:vf[0]+=e*(pf[aU]-pf[aW])
    else:vf[0]+=e*(pf[aU]-pf[aa])
 T={}
 for (aT,bf_v,tjw),gd in R.items():
  vg=_acc_g.get(aT)
  if vg is None:vg=[0.0]*(W_G+1);_acc_g[aT]=vg;T[aT]=[0.0]*(W_G+2)
  vd=T[aT];u=_get_rf0(bf_v+hs);lf_,hf_=_rf0_b[bf_v+hs];bR=u[-1];aS=_wf_off-tjw;tl=tjw-lf_+1;E=tl if tl<W_G+1 else W_G+1;a3=tjw-hf_
  if len(gd)==1:
   a0,e=next(iter(gd.items()));aY=a0 if a0>a3 else a3
   if aY<E:vg[aY:E]=map(a5,vg[aY:E],map(e.__mul__,u[aS+aY:aS+E]))
   t0=a0 if a0>tl else tl
   if t0<=W_G:vd[t0]+=e*bR
  else:
   ks=sorted(gd);e=0.0;nk=len(ks)
   for Y,a0 in enumerate(ks):
    e+=gd[a0];aU=ks[Y+1]if Y+1<nk else (W_G+1);aY=a0 if a0>a3 else a3;he=aU if aU<E else E
    if aY<he:vg[aY:he]=map(a5,vg[aY:he],map(e.__mul__,u[aS+aY:aS+he]))
    t0=a0 if a0>tl else tl
    if t0<aU:vd[t0]+=e*bR;vd[aU]-=e*bR
 for aT,vd in T.items():
  vg=_acc_g[aT];ac=0.0
  for wi in range(W_G+1):
   ac+=vd[wi]
   if ac:vg[wi]+=ac
 S.clear();R.clear();_rf_pt.clear();_rg_pt.clear();_rf0_c.clear();_rf0_b.clear();_pg0_c.clear();q.clear()
 _af_nz={k:next((i for i,x in enumerate(v)if x!=0.0),len(v))for k,v in _acc_f.items()};_ag_nz={k:next((i for i,x in enumerate(v)if x!=0.0),len(v))for k,v in _acc_g.items()}
 def _cond_ret_mult(side_s,b_val):
  num=den=0.0
  if side_s=="f":
   for bf_v,wd in _w_den_f.items():
    eb=bf_v+hs+alpha_f-b_val;r_eb=CM.rho_db(eb/lf,max(1.0,eb));den+=wd*r_eb
    if sbf>b_val and bf_v+hs>b_val and bf_v in _acc_f:
     wm=_af_nz[bf_v];cf_b=exact_pmf_ccdf(ret_f,bf_v+hs-b_val,sbf-b_val,True,w_min=wm)[1];num+=r_eb*_SP(_acc_f[bf_v][wm:],cf_b[wm:])
  else:
   for a,wd in _w_den_g.items():
    eb=a+hs+alpha_g_ge3+1.0+kap2_g-b_val;r_eb=CM.rho_db(eb/lg,max(1.0,eb));den+=wd*r_eb
    if sbg>b_val and a+hs>b_val and a in _acc_g:
     wm=_ag_nz[a];cg_b=exact_pmf_ccdf(ret_g,a+hs-b_val,sbg-b_val,True,w_min=wm)[1];num+=r_eb*_SP(_acc_g[a][wm:W_G+1],[max(0.0,cg_b[w]-cg_b[w+1])for w in range(wm,W_G+1)])
  return num/den if den>0.0 else 0.0
 I=min(_cond_ret_mult("f",b)for b in(p_f+0.02,65.0,68.0,70.0));H=min(_cond_ret_mult("g",b)for b in(cj+0.02,62.4,65.0,68.0,70.0));return dict(ysum_mid=U,ysum_rethi=C,ysum_strict_hi=j,c_cof_live=L,sga_mean=W,sga_all_m1=G,max_cca=Q,f_prim_tot=J,var_sh_tot=D,max_bg_seen=l,nf_cond_mean=t/o,ng_cond_mean=s/o,ret_mult_f_min=I,ret_mult_g_min=H,ret_2d_single_draw=ret_2d_single_draw,)
def verify_cold_np_3chord_live(tg_u8,delta_jw,adp,is_cnp=True,tf_u8=45):
 import random;assert(not is_cnp)or delta_jw>0;NC=3*128;w=(0,2,-1)if adp else (0,0,0);p=[[tuple(tg_u8[c]+(((r%5)-2+sh)if adp else 0)for c in range(3))for r in range(16)]for sh in w];o=[[tuple(128-t for t in row)for row in ch]for ch in p];l=(16,11,16);S=[0]*NC;R=[[o[0][r][i//128]for i in range(NC)]if r<l[0]else [0]*NC for r in range(24)];O=random.Random(20261125);h=0;g=0
 for ci,Q in enumerate(l):
  T=l[(ci+1)%3];e,W,V=p[ci],o[ci],o[(ci+1)%3];P=min(24,Q+7);j=[[0]*(NC//64)for _ in range(Q)];m=[[[]for _ in range(3)]for _ in range(Q)];X=O.randbytes;g1=[[(b*55)>>8 for b in X(NC)]for _ in range(Q)];g2=[[(b*35)>>8 for b in X(NC)]for _ in range(P)];f1=[[(b*90)>>8 for b in X(NC)]for _ in range(Q)];f2=[[(b*40)>>8 for b in X(NC)]for _ in range(P)]
  assert all(v==0 for v in S)and all(R[r][i]==W[r][i//128]for r in range(Q)for i in range(NC))
  for r in range(P):
   for i in range(NC):R[r][i]=(R[r][i]+g2[r][i])&255
  for r in range(Q):
   for i in range(NC):S[i]+=g1[r][i]
   for c in range(3):
    for B in range(2):
     N=2*c+B;L=0
     for jj in range(63,-1,-1):
      idx=64*N+jj;v=S[idx]+R[r][idx];assert v<=255;S[idx]=0;R[r][idx]=0
      if v&0x80:
       L|=1<<jj
       if is_cnp:m[r][c].append(v-W[r][c])
     j[r][N]=L
  for r in range(Q,P):R[r]=[0]*NC
  assert all(v==0 for v in S)and all(v==0 for row in R[:P]for v in row)
  for r in range(P):
   for i in range(NC):R[r][i]+=f2[r][i]
  for r in range(Q):
   for i in range(NC):S[i]+=f1[r][i]
   n=[]
   for c in range(3):
    u=V[r][c]if r<T else 0;a=2*c;f,k=j[r][a],j[r][a+1];a+=2;f=f|k
    if f!=0:
     f,k=j[r][a-2],j[r][a-1];gp=0
     for B,ww in((0,f),(64,k)):
      while ww:
       jj=ww.bit_length()-1;ww^=1<<jj;idx=128*c+B+jj;K=S[idx]+R[r][idx]
       if is_cnp:
        M=m[r][c][gp];gp+=1;h+=1
        if K+M>=e[r][c]+delta_jw:n.append(idx);g+=1
       elif K>=tf_u8:n.append(idx)
     if is_cnp:assert gp==len(m[r][c])
    for jj in range(128):S[128*c+jj]=0;R[r][128*c+jj]=u
   if is_cnp:q=[i for i in range(NC)if(g1[r][i]+g2[r][i]>=e[r][i//128])and(f1[r][i]+f2[r][i]+g1[r][i]+g2[r][i]>=e[r][i//128]+delta_jw)]
   else:q=[i for i in range(NC)if(g1[r][i]+g2[r][i]>=e[r][i//128])and(f1[r][i]+f2[r][i]>=tf_u8)]
   assert sorted(n)==q
  for r in range(Q,T):R[r]=[V[r][i//128]for i in range(NC)]
  for r in range(max(Q,T),P):R[r]=[0]*NC
  assert all(v==0 for v in S)and all(R[r][i]==V[r][i//128]for r in range(T)for i in range(NC))and all(v==0 for r in range(max(Q,T),P)for v in R[r])
 assert(not is_cnp)or(0<g<h)
 for y,z in((0,1),(1,0),(1<<63,1),(0,1<<63)):
  E=[y,z];J=tg_u8[0];I=J+delta_jw;G=[];A=[0]*128;s=[]
  for B,ww in((0,y),(64,z)):
   for jj in range(63,-1,-1):
    if(ww>>jj)&1:
     idx=B+jj;D=J+5;A[idx]=delta_jw if(idx&1)==0 else max(0,delta_jw-10);G.append(D)
     if(A[idx]+D>=I)if is_cnp else (A[idx]>=tf_u8):s.append(idx)
  d=0;x,C=E[d],E[d+1];d+=2;x=x|C
  if y==0 and z!=0:assert x==z and x!=y
  assert x!=0;x,C=E[d-2],E[d-1];assert x==y and C==z and d==2;H=0;U=[]
  for B,ww in((0,x),(64,C)):
   while ww:
    jj=ww.bit_length()-1;ww^=1<<jj;idx=B+jj
    if is_cnp:
     D=G[H];H+=1
     if A[idx]+D>=I:U.append(idx)
    elif A[idx]>=tf_u8:U.append(idx)
  assert H==len(G)and sorted(U)==sorted(s)
  if y==0:assert all(idx>=64 for idx in U)
 return True
def verify_scan_asm_live(kernels_text):
 import random,struct;M64,M32=(1<<64)-1,(1<<32)-1;blks={}
 for blk in re.findall(r"```asm\n(.*?)```",kernels_text,flags=re.S):
  ls=[l.strip()for l in blk.splitlines()if l.strip()]
  if(m:=re.match(r"^;\s*kernel:\s*(\S+)\s+",ls[0])):blks[m.group(1)]=ls[1:]
 def _r(t):
  t=t.strip().lower()
  if t=="sp":return(29,False)
  if t=="x_b2":return(22,False)
  if t=="x_cnt":return(26,False)
  return(31,t[0]=="w")if t in("xzr","wzr")else (int(t[1:]),t[0]=="w")
 def _am(s):
  m=re.match(r"^\[([^,\]]+)(?:,\s*([^\]]+))?\](?:,\s*(#-?\S+))?$",s.strip());b,o,p=_r(m.group(1))[0],(m.group(2).strip()if m.group(2)else None),(int(m.group(3).lstrip("#"),0)if m.group(3)else 0);return(b,0,None,p)if o is None else ((b,int(o.lstrip("#"),0),None,p)if o.startswith("#")else (b,0,_r(o)[0],p))
 def _op2(s):return(True,int(s.lstrip("#"),0))if s.startswith("#")else (False,_r(s))
 def _comp(names):
  code,lbls,prog=[],{},[]
  for nm in names:
   for l in blks[nm]:
    if l.startswith(";"):continue
    if l.endswith(":"):lbls[l[:-1]]=len(code)
    else:code.append(l)
  for ins in code:
   sp=ins.split(None,1);op,rest=sp[0].lower(),(sp[1]if len(sp)>1 else "")
   if op=="ret":prog.append(("ret",))
   elif op in("b","b.eq","b.ne","b.lo","b.hs"):prog.append((op,lbls[rest.strip()]))
   elif op in("cbz","cbnz"):a,t=[x.strip()for x in rest.split(",",1)];prog.append((op,_r(a),lbls[t]))
   elif op in("tbz","tbnz"):a,b,t=[x.strip()for x in rest.split(",",2)];prog.append((op,_r(a),int(b.lstrip("#"),0),lbls[t]))
   elif op in("ldp","stp"):a,b,am=[x.strip()for x in rest.split(",",2)];prog.append((op,_r(a)[0],_r(b)[0],_am(am)))
   elif op in("ld64b","st64b"):a,am=[x.strip()for x in rest.split(",",1)];prog.append((op,_r(a)[0],_am(am)))
   elif op in("ldr","str","ldrb","strb"):a,am=[x.strip()for x in rest.split(",",1)];prog.append((op,_r(a)[0],_am(am)))
   elif op in("mov","clz","tst","cmp"):a,b=[x.strip()for x in rest.split(",",1)];prog.append((op,_r(a),_op2(b)))
   elif op in("add","adds","sub","subs","and","orr","bic","lsl","lsr"):a,b,c=[x.strip()for x in rest.split(",",2)];prog.append((op,_r(a),_r(b),_op2(c)))
   else:raise ValueError(ins)
  return _jit_scan(prog)
 def _jit_scan(prog):
  nprog=len(prog);cuts={0,nprog}
  for i,ins in enumerate(prog):
   op=ins[0]
   if op=="ret":cuts.add(i+1)
   elif op in("b","b.eq","b.ne","b.lo","b.hs"):cuts.add(ins[1]);cuts.add(i+1)
   elif op in("cbz","cbnz"):cuts.add(ins[2]);cuts.add(i+1)
   elif op in("tbz","tbnz"):cuts.add(ins[3]);cuts.add(i+1)
  cs=sorted(cuts);src=["def _f(x,mem,ls64_ops,u64,p64):"," "+", ".join(f"r{j}"for j in range(31))+"=x;pc=ic=Z=C=0;M64=0xFFFFFFFFFFFFFFFF;M32=0xFFFFFFFF"," while pc<"+str(nprog)+":"]
  rv=lambda r,w:"0"if r==31 else (f"(r{r}&M32)"if w else f"r{r}")
  ov=lambda cv:str(cv[1])if cv[0]else rv(cv[1][0],cv[1][1])
  for bi in range(len(cs)-1):
   b0,b1=cs[bi],cs[bi+1];src.append(f"  {'if' if bi==0 else 'elif'} pc=={b0}:");ended=False
   for i in range(b0,b1):
    ins=prog[i];op=ins[0]
    if op=="ret":src.append(f"   ic+={i-b0+1};break");ended=True
    elif op=="ld64b":
     r1,(b,o,_,_)=ins[1:3];assert(r1&1)==0 and 0<=r1<=22 and not(r1<=b<r1+8);src.append(f"   ea=r{b}+{o};assert(ea&63)==0;{','.join(f'r{r1+j}'for j in range(8))}=u64('<8Q',mem,ea);ls64_ops[0]+=1")
    elif op=="st64b":
     r1,(b,o,_,_)=ins[1:3];assert(r1&1)==0 and 0<=r1<=22 and not(r1<=b<r1+8);src.append(f"   ea=r{b}+{o};assert(ea&63)==0;p64('<8Q',mem,ea,{','.join(f'r{r1+j}'for j in range(8))});ls64_ops[0]+=1")
    elif op=="ldp":
     r1,r2,(b,o,_,p)=ins[1:4];src.append(f"   v1,v2=u64('<QQ',mem,r{b}+{o})")
     if r1!=31:src.append(f"   r{r1}=v1")
     if r2!=31:src.append(f"   r{r2}=v2")
     if p:src.append(f"   r{b}=(r{b}+{p})&M64")
    elif op=="stp":
     r1,r2,(b,o,_,p)=ins[1:4];src.append(f"   p64('<QQ',mem,r{b}+{o},{rv(r1,False)},{rv(r2,False)})")
     if p:src.append(f"   r{b}=(r{b}+{p})&M64")
    elif op in("ldr","str","ldrb","strb"):
     r1,(b,o,ro,p)=ins[1],ins[2];ea=f"r{b}+{o}"+(f"+r{ro}"if ro is not None else "")
     if op=="ldr"and r1!=31:src.append(f"   r{r1}=u64('<Q',mem,{ea})[0]")
     elif op=="str":src.append(f"   p64('<Q',mem,{ea},{rv(r1,False)})")
     elif op=="ldrb"and r1!=31:src.append(f"   r{r1}=mem[{ea}]")
     elif op=="strb":src.append(f"   mem[{ea}]={rv(r1,False)}&255")
     if p:src.append(f"   r{b}=(r{b}+{p})&M64")
    elif op in("add","adds","sub","subs","and","orr","bic","lsl","lsr"):
     (d,dw),(n,nw),cv=ins[1:4];a=rv(n,nw);b=ov(cv);mk="M32"if dw else "M64";sm=31 if dw else 63
     if op=="add":ex=f"({a}+{b})&{mk}"
     elif op=="adds":src.append(f"   t={a}+{b};rv_=t&{mk};Z=1 if rv_==0 else 0;C=1 if t>{mk} else 0");ex="rv_"
     elif op=="sub":ex=f"({a}-{b})&{mk}"
     elif op=="subs":src.append(f"   a_={a};b_={b};rv_=(a_-b_)&{mk};Z=1 if rv_==0 else 0;C=1 if a_>=b_ else 0");ex="rv_"
     elif op=="and":ex=f"({a}&{b})&{mk}"
     elif op=="orr":ex=f"({a}|{b})&{mk}"
     elif op=="bic":ex=f"({a}&(~{b}))&{mk}"
     elif op=="lsl":ex=f"({a}<<({b}&{sm}))&{mk}"
     else:ex=f"({a}>>({b}&{sm}))&{mk}"
     if d!=31:src.append(f"   r{d}={ex}")
    elif op=="cmp":(n,nw),cv=ins[1],ins[2];src.append(f"   a_={rv(n,nw)};b_={ov(cv)};Z=1 if a_==b_ else 0;C=1 if a_>=b_ else 0")
    elif op=="tst":(n,nw),cv=ins[1],ins[2];src.append(f"   Z=1 if({rv(n,nw)}&{ov(cv)})==0 else 0")
    elif op=="mov":
     (d,dw),cv=ins[1],ins[2]
     if d!=31:src.append(f"   r{d}=({ov(cv)})&{'M32'if dw else'M64'}")
    elif op=="clz":
     (d,dw),cv=ins[1],ins[2];w=32 if dw else 64
     if d!=31:src.append(f"   v_={ov(cv)};r{d}={w} if v_==0 else {w}-v_.bit_length()")
    elif op in("b","b.eq","b.ne","b.lo","b.hs"):
     src.append(f"   ic+={i-b0+1}");cond={"b":"True","b.eq":"Z","b.ne":"not Z","b.lo":"not C","b.hs":"C"}[op];src.append(f"   pc={ins[1]} if {cond} else {b1}");ended=True
    elif op in("cbz","cbnz"):
     n,nw=ins[1];src.append(f"   ic+={i-b0+1};pc={ins[2]} if {rv(n,nw)}{'==0'if op=='cbz'else'!=0'} else {b1}");ended=True
    elif op in("tbz","tbnz"):
     n,nw=ins[1];src.append(f"   ic+={i-b0+1};pc={ins[3]} if(({rv(n,nw)}>>{ins[2]})&1)=={0 if op=='tbz'else 1} else {b1}");ended=True
   if not ended:src.append(f"   ic+={b1-b0};pc={b1}")
  src.append(" x[:]=[r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30];return ic")
  ns={};exec("\n".join(src),ns);return ns["_f"]
 prog_g=_comp(("rev_scan_zero_wrap","rev_scan_g_u8_fused_512","rev_scan_g_cold_128"));prog_f=_comp(("rev_scan_f_u8_512","rev_scan_f_cold_512"));p64,u64=struct.pack_into,struct.unpack_from;ls64_ops=[0]
 def _run(prog,x,mem):return prog(x,mem,ls64_ops,u64,p64)
 def _eg(b1,b2,bg):
  n=len(b1);mem=bytearray(0x4000);mem[0x400:0x400+n]=b1;mem[0x800:0x800+n]=b2;p64("<QQ",mem,0x1800,0x1000,bg);x=[0]*31;x[12]=n;x[16]=0x400;x[17]=0x800;x[19]=0xC00;x[28]=0xDEADBEEF;x[29]=0x1800;ic=_run(prog_g,x,mem);gl=u64("<Q",mem,0x1800)[0]-0x1000;return ic,list(u64(f"<{n//64}Q",mem,0xC00)),bytes(mem[0x1000:0x1000+gl]),bytes(mem[0x400:0x400+n]),bytes(mem[0x800:0x800+n])
 def _ef(f1,f2,mg,gv,bg_nxt,tjw,col_base=0):
  n=len(f1);mem=bytearray(0x6000);mem[0x400:0x400+n]=f1;mem[0x800:0x800+n]=f2;p64(f"<{len(mg)}Q",mem,0xC00,*mg);mem[0x1000:0x1000+len(gv)]=gv;p64("<QQQQ",mem,0x1800,(0x400-col_base)&M64,0x1000,0x2000,tjw);bv=int.from_bytes(bytes([bg_nxt]*8),"little");x=[0]*31
  for j in range(8,16):x[j]=bv
  x[16]=0x400;x[17]=0x800;x[19]=0xC00;x[28]=n;x[29]=0x1800;ic=_run(prog_f,x,mem);gu=u64("<Q",mem,0x1808)[0]-0x1000;no=(u64("<Q",mem,0x1810)[0]-0x2000)//8;assert x[13]==bv and x[14]==bv and x[15]==bv;return ic,list(u64(f"<{no}Q",mem,0x2000)),gu,bytes(mem[0x400:0x400+n]),bytes(mem[0x800:0x800+n])
 ic_g_empty,mg_e,gv_e,_,_=_eg(b"",b"",40);assert ic_g_empty==2 and mg_e==[]and gv_e==b"";ic_g0,mg0,gv0,b1o,b2o=_eg(bytes(512),bytes(512),40);assert ic_g0==192 and mg0==[0]*8 and gv0==b""and b1o==bytes(512)and b2o==bytes(512);ic_f0,o0,gu0,f1o,f2o=_ef(bytes(512),bytes(512),[0]*8,b"",0x17,150);assert ic_f0==45 and o0==[]and gu0==0 and f1o==bytes(512)and f2o==bytes([0x17]*512);max_g_exc=max_f_exc=-10**9;n_cases=0
 for pos in range(512):
  b1=bytearray(512);b1[pos]=0x80+(pos&63);ic,mg,gv,_,_=_eg(b1,bytes(512),35);assert len(gv)==1 and gv[0]==((0x80+(pos&63))-35)and mg[pos//64]==(1<<(pos&63));max_g_exc=max(max_g_exc,(ic-ic_g0)-(30+16));n_cases+=1
 for q in range(8):
  b1=bytearray(512);b1[q*64]=0x90;b1[q*64+63]=0x92;ic,mg,gv,_,_=_eg(b1,bytes(512),35);assert len(gv)==2 and gv==bytes([0x92-35,0x90-35]);max_g_exc=max(max_g_exc,(ic-ic_g0)-(30+32));n_cases+=1
 ic,mg,gv,_,_=_eg(bytes([0x95]*512),bytes(512),35);assert len(gv)==512 and mg==[M64]*8;max_g_exc=max(max_g_exc,(ic-ic_g0)-(8*30+16*512));n_cases+=1
 for pos in range(512):
  mg=[0]*8;mg[pos//64]=1<<(pos&63);ic,oids,gu,_,_=_ef(bytes([100]*512),bytes([50]*512),mg,bytes([50]),0x12,160,col_base=0x5000);assert oids==[0x5000+pos]and gu==1;max_f_exc=max(max_f_exc,(ic-ic_f0)-(54+17));n_cases+=1
 for w0,w1 in((0,1),(1,0),(1<<63,1),(0,1<<63)):
  mg=[w0,w1]+[0]*6;nh=w0.bit_count()+w1.bit_count();ic,oids,gu,_,_=_ef(bytes([90]*512),bytes([40]*512),mg,bytes([50]*nh),0x12,160);exp=[i for i in range(63,-1,-1)if(w0>>i)&1]+[64+i for i in range(63,-1,-1)if(w1>>i)&1];assert oids==exp and gu==nh;max_f_exc=max(max_f_exc,(ic-ic_f0)-(54+17*nh));n_cases+=1
 ic,oids,gu,_,_=_ef(bytes([100]*512),bytes([50]*512),[M64]*8,bytes([50]*512),0x12,160);assert len(oids)==512 and gu==512;max_f_exc=max(max_f_exc,(ic-ic_f0)-(54+17*512));n_cases+=1;rng=random.Random(20261128)
 _rb=rng.randbytes
 for _ in range(32):
  bg=rng.randint(13,98);tjw=(128-bg)+55;inf=rng.getrandbits(7);r1,r2,r3,r4=_rb(512),_rb(512),_rb(512),_rb(512);b1=bytearray(bg+((x*70)>>8)for x in r1);b2=bytearray(min(255-b1[i],(r2[i]*50)>>8)for i in range(512));f1=bytearray((x*90)>>8 for x in r3);f2=bytearray((x*60)>>8 for x in r4)
  icg,mg,gv,b1r,b2r=_eg(b1,b2,bg);icf,oids,gu,f1r,f2r=_ef(f1,f2,mg,gv,inf,tjw);assert b1r==bytes(512)and b2r==bytes(512)and f1r==bytes(512)and f2r==bytes([inf]*512)and gu==len(gv);emg=[0]*8;egv=[];eo=[];ngb=0
  for q in range(8):
   hm=0
   for j in range(63,-1,-1):
    idx=q*64+j;sg=b1[idx]+b2[idx]
    if sg>=128:hm|=1<<j;egv.append(sg-bg)
   emg[q]=hm;ngb+=int(hm!=0)
  gp=0;nfb=int(any(emg))
  for q in range(8):
   ww=emg[q]
   for j in range(63,-1,-1):
    if(ww>>j)&1:
     idx=q*64+j;sgv=egv[gp];gp+=1
     if f1[idx]+f2[idx]+sgv>=tjw:eo.append(idx)
  assert mg==emg and list(gv)==egv and oids==eo;max_g_exc=max(max_g_exc,(icg-ic_g0)-(30*ngb+16*len(egv)));max_f_exc=max(max_f_exc,(icf-ic_f0)-(54*nfb+17*len(egv)));n_cases+=1
 prog_pad=_comp(("rev_pad_zero_u8_128",))
 def _epad(val,n=512):
  mem=bytearray(0x1000);bv=int.from_bytes(bytes([val]*8),"little");x=[0]*31
  for j in range(8,16):x[j]=bv
  x[22]=0x400;x[26]=n;_run(prog_pad,x,mem);return bytes(mem[0x400:0x400+n])
 _ns3=(3,1,3);_bg3=[[30,35,40],[45,50,55],[32,38,44]];_sb1=bytearray(512);_sb2=[bytearray(_epad(_bg3[0][r]))if r<_ns3[0]else bytearray(512)for r in range(6)]
 for _ci,_na in enumerate(_ns3):
  _nn=_ns3[(_ci+1)%3];_ov=min(6,_na+3);_g1=[[(x*60)>>8 for x in _rb(512)]for _ in range(_na)];_g2=[[(x*50)>>8 for x in _rb(512)]for _ in range(_ov)];_f1=[[(x*55)>>8 for x in _rb(512)]for _ in range(_na)];_f2=[[(x*45)>>8 for x in _rb(512)]for _ in range(_ov)];_mgs=[];_gvs=[]
  for r in range(_ov):
   for i in range(512):_sb2[r][i]=(_sb2[r][i]+_g2[r][i])&255
  for r in range(_na):
   for i in range(512):_sb1[i]=_g1[r][i]
   _,_mg,_gv,_b1r,_b2r=_eg(_sb1,_sb2[r],_bg3[_ci][r]);_sb1=bytearray(_b1r);_sb2[r]=bytearray(_b2r);_mgs.append(_mg);_gvs.append(_gv)
  for r in range(_na,_ov):_sb2[r]=bytearray(_epad(0))
  assert _sb1==bytes(512)and all(_sb2[r]==bytes(512)for r in range(_ov))
  for r in range(_ov):
   for i in range(512):_sb2[r][i]+=_f2[r][i]
  for r in range(_na):
   for i in range(512):_sb1[i]=_f1[r][i]
   _bn=_bg3[(_ci+1)%3][r]if r<_nn else 0;_,_oids,_gu,_f1r,_f2r=_ef(_sb1,_sb2[r],_mgs[r],_gvs[r],_bn,(128-_bg3[_ci][r])+55);_sb1=bytearray(_f1r);_sb2[r]=bytearray(_f2r);_ex=[i for i in range(512)if(_g1[r][i]+_g2[r][i]>=128-_bg3[_ci][r])and(_f1[r][i]+_f2[r][i]+_g1[r][i]+_g2[r][i]>=(128-_bg3[_ci][r])+55)];assert sorted(_oids)==_ex and _gu==len(_gvs[r])
  for r in range(_na,_nn):_sb2[r]=bytearray(_epad(_bg3[(_ci+1)%3][r]))
  for r in range(max(_na,_nn),_ov):_sb2[r]=bytearray(_epad(0))
  assert _sb1==bytes(512)and all(_sb2[r]==bytes([_bg3[(_ci+1)%3][r]]*512)for r in range(_nn))and all(_sb2[r]==bytes(512)for r in range(max(_na,_nn),_ov))
 n_cases+=3;assert max_g_exc<=0 and max_f_exc<=0 and ls64_ops[0]>10000;return dict(scan_asm_live_cases=n_cases,var_chord_3ch_asm_ok=True,g_empty_ops=ic_g_empty,ls64_ops_verified=ls64_ops[0],g_hot_ops=ic_g0-4,f_hot_ops=ic_f0-1,max_g_cold_exc=max_g_exc,max_f_cold_exc=max_f_exc,ok=True)
def verify_w1_asm_live(kernels_text,r_bls,u_abs):
 import random;M64=(1<<64)-1
 def ex_blk(nm):
  m=re.search(rf"; kernel: {re.escape(nm)} [^\n]*\n(.*?)```",kernels_text,re.S);assert m;return[l.strip()for l in m.group(1).splitlines()if l.strip()and not l.strip().startswith(";")]
 def _w1_comp(lines,rmap):
  lbs={};raw=[]
  for l in lines:
   if l.endswith(":"):lbs[l[:-1]]=len(raw)
   else:raw.append(l)
  def _rn(t):
   t=t.strip()
   if t in("xzr","wzr"):return 32
   k=rmap.get(t,t)
   return 32 if k=="xzr"else int(k[1:])
  def _ad(s):
   ps=[x.strip()for x in s.strip()[1:-1].split(",")];b=_rn(ps[0])
   if len(ps)==1:return(0,b,0,0)
   if ps[1].startswith("#"):return(1,b,int(ps[1][1:],0),0)
   return(2,b,_rn(ps[1]),int(ps[2].split("#")[1],0)if len(ps)==3 else 0)
  P=[]
  for l in raw:
   op,rest=l.split(None,1)if" "in l else (l,"")
   if op in("b.hs","b.ne"):P.append((0 if op=="b.hs"else 1,lbs.get(rest.strip(),len(raw))))
   elif op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*(\[[^\]]+\])(?:,\s*#(-?\d+))?$",rest);assert m;ad=_ad(m.group(3));pi=int(m.group(4))if m.group(4)else 0;br=_rn(m.group(3)[1:-1].split(",")[0])if pi else 0;P.append((2 if op=="ldp"else 3,_rn(m.group(1)),_rn(m.group(2)),ad,br,pi))
   elif op in("ld64b","st64b"):
    m=re.match(r"(\w+),\s*(\[[^\]]+\])$",rest);assert m;P.append((4 if op=="ld64b"else 5,_rn(m.group(1)),_ad(m.group(2))))
   elif op=="mov":ps=[x.strip()for x in rest.split(",")];P.append((6,_rn(ps[0]),_rn(ps[1])))
   elif op in("ldr","str","stadd"):
    m=re.match(r"(\w+),\s*(\[[^\]]+\])(?:,\s*#(-?\d+))?$",rest);assert m;ad=_ad(m.group(2));pi=int(m.group(3))if m.group(3)else 0;br=_rn(m.group(2)[1:-1].split(",")[0])if pi else 0;P.append((7 if op=="ldr"else (8 if op=="str"else 9),_rn(m.group(1)),ad,br,pi))
   else:
    ps=[x.strip()for x in rest.split(",")]
    if op in("add","adds","adcs","adc"):
     is_i=ps[2].startswith("#");sh=int(ps[3].split("#")[1],0)if len(ps)==4 else 0;P.append((10 if op=="add"else (11 if op=="adds"else (12 if op=="adcs"else 13)),_rn(ps[0]),_rn(ps[1]),is_i,int(ps[2][1:],0)if is_i else _rn(ps[2]),sh))
    elif op in("subs","sbcs","sbc"):
     is_i=ps[2].startswith("#");P.append((14 if op=="subs"else (15 if op=="sbcs"else 16),_rn(ps[0]),_rn(ps[1]),is_i,int(ps[2][1:],0)if is_i else _rn(ps[2])))
    elif op=="csel":P.append((17,_rn(ps[0]),_rn(ps[1]),_rn(ps[2]),0 if ps[3]=="hs"else 1))
    elif op=="sub":P.append((18,_rn(ps[0]),_rn(ps[1]),_rn(ps[2])))
    elif op=="ubfx":P.append((19,_rn(ps[0]),_rn(ps[1]),int(ps[2][1:],0),(1<<int(ps[3][1:],0))-1))
    elif op=="tst":P.append((20,_rn(ps[0]),int(ps[1][1:],0)))
    elif op=="tbnz":P.append((21,_rn(ps[0]),int(ps[1][1:],0),lbs.get(ps[2],len(raw))))
    elif op=="bic":P.append((22,_rn(ps[0]),_rn(ps[1]),(~int(ps[2][1:],0))&M64))
    elif op=="lsl":P.append((23,_rn(ps[0]),_rn(ps[1]),int(ps[2][1:],0)))
    elif op=="orr":
     if len(ps)==4:sh=ps[3].split();nsh=int(sh[1][1:],0);P.append((24,_rn(ps[0]),_rn(ps[1]),_rn(ps[2]),nsh if sh[0]=="lsl"else -nsh))
     else:P.append((24,_rn(ps[0]),_rn(ps[1]),_rn(ps[2]),0))
    elif op=="mul":P.append((25,_rn(ps[0]),_rn(ps[1]),_rn(ps[2])))
    elif op=="umulh":P.append((26,_rn(ps[0]),_rn(ps[1]),_rn(ps[2])))
    else:raise AssertionError(f"Unhandled op: {l}")
  return tuple(P)
 _w1_cache={}
 def run_a64(lines,regs,mem,rmap,max_steps=50000):
  ck=(tuple(lines),tuple(sorted(rmap.items())));P=_w1_cache.get(ck)
  if P is None:P=_w1_comp(lines,rmap);_w1_cache[ck]=P
  R=[0]*33;m64=M64
  for k,v in regs.items():R[int(k[1:])]=v&m64
  C=0;Z=0;pc=0;st=0;np=len(P);_ea=lambda z:R[z[1]]if z[0]==0 else((R[z[1]]+z[2])&m64 if z[0]==1 else(R[z[1]]+((R[z[2]]<<z[3])&m64))&m64)
  while pc<np:
   st+=1
   if st>max_steps:raise AssertionError(st)
   t=P[pc];pc+=1;op=t[0]
   if op==11:
    b=t[4]if t[3]else R[t[4]]
    if t[5]:b=(b<<t[5])&m64
    v=R[t[2]]+b
    if t[1]<32:R[t[1]]=v&m64
    C=1 if v>m64 else 0;Z=1 if(v&m64)==0 else 0
   elif op==12:
    b=t[4]if t[3]else R[t[4]]
    if t[5]:b=(b<<t[5])&m64
    v=R[t[2]]+b+C
    if t[1]<32:R[t[1]]=v&m64
    C=1 if v>m64 else 0;Z=1 if(v&m64)==0 else 0
   elif op==13:
    b=t[4]if t[3]else R[t[4]]
    if t[5]:b=(b<<t[5])&m64
    if t[1]<32:R[t[1]]=(R[t[2]]+b+C)&m64
   elif op==10:
    b=t[4]if t[3]else R[t[4]]
    if t[5]:b=(b<<t[5])&m64
    if t[1]<32:R[t[1]]=(R[t[2]]+b)&m64
   elif op==25:
    if t[1]<32:R[t[1]]=(R[t[2]]*R[t[3]])&m64
   elif op==26:
    if t[1]<32:R[t[1]]=((R[t[2]]*R[t[3]])>>64)&m64
   elif op==14:
    b=t[4]if t[3]else R[t[4]];v=R[t[2]]+(b^m64)+1
    if t[1]<32:R[t[1]]=v&m64
    C=1 if v>m64 else 0;Z=1 if(v&m64)==0 else 0
   elif op==15:
    b=t[4]if t[3]else R[t[4]];v=R[t[2]]+(b^m64)+C
    if t[1]<32:R[t[1]]=v&m64
    C=1 if v>m64 else 0;Z=1 if(v&m64)==0 else 0
   elif op==16:
    b=t[4]if t[3]else R[t[4]]
    if t[1]<32:R[t[1]]=(R[t[2]]+(b^m64)+C)&m64
   elif op==17:
    if t[1]<32:R[t[1]]=R[t[2]]if((C==1)if t[4]==0 else (Z==0))else R[t[3]]
   elif op==2:
    a=_ea(t[3])
    if t[1]<32:R[t[1]]=mem[a]
    if t[2]<32:R[t[2]]=mem[a+8]
    if t[5]:R[t[4]]=(R[t[4]]+t[5])&m64
   elif op==3:
    a=_ea(t[3]);mem[a]=R[t[1]];mem[a+8]=R[t[2]]
    if t[5]:R[t[4]]=(R[t[4]]+t[5])&m64
   elif op==7:
    a=_ea(t[2])
    if t[1]<32:R[t[1]]=mem[a]
    if t[4]:R[t[3]]=(R[t[3]]+t[4])&m64
   elif op==8:
    a=_ea(t[2]);mem[a]=R[t[1]]
    if t[4]:R[t[3]]=(R[t[3]]+t[4])&m64
   elif op==9:
    a=_ea(t[2]);mem[a]=(mem.get(a,0)+R[t[1]])&m64
    if t[4]:R[t[3]]=(R[t[3]]+t[4])&m64
   elif op==4:
    a=_ea(t[2]);assert(a&63)==0;r0=t[1]
    for _j in range(8):R[r0+_j]=mem[a+8*_j]
   elif op==5:
    a=_ea(t[2]);assert(a&63)==0;r0=t[1]
    for _j in range(8):mem[a+8*_j]=R[r0+_j]
   elif op==6:
    if t[1]<32:R[t[1]]=R[t[2]]
   elif op==0:
    if C==1:pc=t[1]
   elif op==1:
    if Z==0:pc=t[1]
   elif op==18:
    if t[1]<32:R[t[1]]=(R[t[2]]-R[t[3]])&m64
   elif op==19:
    if t[1]<32:R[t[1]]=(R[t[2]]>>t[3])&t[4]
   elif op==20:Z=1 if(R[t[1]]&t[2])==0 else 0
   elif op==21:
    if(R[t[1]]>>t[2])&1:pc=t[3]
   elif op==22:
    if t[1]<32:R[t[1]]=R[t[2]]&t[3]
   elif op==23:
    if t[1]<32:R[t[1]]=(R[t[2]]<<t[3])&m64
   elif op==24:
    b=R[t[3]];sh=t[4]
    if sh>0:b=(b<<sh)&m64
    elif sh<0:b=b>>(-sh)
    if t[1]<32:R[t[1]]=(R[t[2]]|b)&m64
  return{f"x{i}":R[i]for i in range(32)},mem
 S={nm:ex_blk(nm)for nm in("rev_b2_build_subchord_hdr","rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8","rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8","rev_build_prefix_u64_8x","rev_b2_memset_ff_u64","unit_run_4vec4_z12","unit_run_4vec4_neg_z12","row_fold6_a3_z12","row_fold6_a2_z12","row_fold6_a1_z12","row_fold6_a0_z12","row_fold6_store_z12","row_horner_u_mul_z12","row_red5_mid_z12","row_red5_pos_z12")}
 for nm,eo in(("rev_b2_build_hist_w1_stadd",44),("rev_b2_build_scatter_w1_u8",44),("rev_b2_build_hist_u8_stadd",52),("rev_b2_build_scatter_r1_u8",52),("rev_build_prefix_u64_8x",90),("rev_b2_memset_ff_u64",18),("unit_run_4vec4_z12",102),("unit_run_4vec4_neg_z12",102),("row_fold6_a3_z12",19),("row_fold6_a2_z12",19),("row_fold6_a1_z12",19),("row_fold6_a0_z12",19),("row_fold6_store_z12",2),("row_horner_u_mul_z12",17),("row_red5_mid_z12",30),("row_red5_pos_z12",40)):
  assert len([l for l in S[nm]if not l.endswith(":")])==eo
 for wb,hn,sn in((1,"rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8"),(8,"rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8")):
  pm=97 if wb==1 else 251;nb=pm if wb==1 else (pm+7)//8;Y=((nb+63)//64)*64;ds=37;A=pm-ds;k0=13;ni=16;T,e,h=0x10000,0x20000,0x40000;mem={}
  for i in range(Y+2):mem[T+8*i]=0xdeadbeef
  Rm,_=run_a64(S["rev_b2_memset_ff_u64"],{**{f"x{j}":0 for j in range(8)},"x19":T,"x20":8*Y},mem,{"x_slot":"x19","x_cnt":"x20"});assert Rm["x20"]==0 and all(mem[T+8*i]==0 for i in range(Y));o,n=0x8000,0x9000;mem[o]=(1<<20)|(ni<<10)|5;mem[n+40]=k0;r={"x_sc":"x19","x_tab0":"x20","x_k":"x21","x_kbase":"x22","x_p":"x23","x_cnt":"x24","x_d":"x25","x_d4":"x26","x_d2":"x27","x_pms":"x28","x_pms4":"x16","x_pms2":"x17"};J={"x_d":"x25","x_pms":"x28","x_kbuf":"x12","x_hist":"x13","x_eight":"x14","x_cnt":"x24"};R,_=run_a64(S["rev_b2_build_subchord_hdr"]+["mov x7, x21","subs x24, x24, #8"]+S[hn],{"x19":o,"x20":n,"x22":0,"x23":pm,"x26":ds,"x27":1,"x16":A,"x17":pm-1,"x12":e,"x13":T,"x14":8},mem,{**r,**J});assert R["x12"]==e+8*ni and R["x7"]<pm and R["x25"]==ds and R["x28"]==A;I={"x_pos":"x20","x_cnt":"x22"};Rp,_=run_a64(S["rev_build_prefix_u64_8x"],{"x20":T,"x8":h,"x22":Y},mem,I);assert Rp["x8"]==h+8*ni and Rp["x22"]==0;aa={i:mem[T+8*i]for i in range(nb)};E=(2<<55)|100;H={"x_kbuf":"x19","x_pos":"x20","x_om":"x21","x_cnt":"x22"};R2,_=run_a64(S[sn],{"x19":e,"x20":T,"x21":E,"x22":ni},mem,H);assert R2["x21"]==E+ni and R2["x22"]==0 and mem[T+8*(nb-1)]==h+8*ni;u=k0
  for i in range(ni):
   u=(u-A)if u>=A else (u+ds);assert mem[e+8*i]==u;bi=u if wb==1 else (u>>3);rc=((u&63)<<58)|(E+i);assert(rc>>57)&1==0 and rc in[mem[a]for a in range(aa[bi],mem[T+8*bi],8)]
 d=random.Random(20261202);f,p=0x50000,0x60000;y={};V=[]
 for ci in range(32):
  v0,v1=d.randrange(r_bls),d.randrange(r_bls);V.append((v0,v1))
  for j in range(4):y[f+ci*512+8*j]=(v0>>(64*j))&M64;y[f+ci*512+32+8*j]=(v1>>(64*j))&M64
 U=[d.randrange(32)for _ in range(16)]
 for N,ci in enumerate(U):y[p+8*N]=ci*512
 for L,Q in((False,"unit_run_4vec4_z12"),(True,"unit_run_4vec4_neg_z12")):
  a0=d.randint(-(1<<270),1<<270);a1=d.randint(-(1<<270),1<<270);D={"x19":p,"x20":len(U)-8,"x21":f}
  for j in range(5):D[f"x{8+j}"]=(a0>>(64*j))&M64;D[f"x{13+j}"]=(a1>>(64*j))&M64
  Ru,_=run_a64(S[Q],D,y,{});g0=sum(Ru[f"x{8+j}"]<<(64*j)for j in range(5));g1=sum(Ru[f"x{13+j}"]<<(64*j)for j in range(5))
  if g0>=(1<<319):g0-=(1<<320)
  if g1>=(1<<319):g1-=(1<<320)
  e0=a0+(-1 if L else 1)*sum(V[c][0]for c in U);e1=a1+(-1 if L else 1)*sum(V[c][1]for c in U);assert g0==e0 and g1==e1
 w={s:[l for l in S[f"row_fold6_{s}_z12"]if not l.endswith(":")]for s in("a3","a2","a1","a0","store")}
 G=w["a3"]+S["row_red5_mid_z12"]+w["a2"]+S["row_horner_u_mul_z12"]+S["row_red5_mid_z12"]+w["a1"]+S["row_horner_u_mul_z12"]+S["row_red5_pos_z12"]+w["a0"]+S["row_horner_u_mul_z12"]+S["row_red5_pos_z12"]+w["store"];assert len(G)==269;mu=((1<<319)//r_bls)-(1<<64);BI=(1<<23)*r_bls;rl=[(r_bls>>(64*j))&M64 for j in range(4)];bl=[(BI>>(64*j))&M64 for j in range(5)];assert(r_bls-1)*u_abs+2*BI<0.7430*(1<<319)and(float(1<<255)/r_bls)+0.7430+1.0<3.0;wm=4096*255*(r_bls-1);ab=random.Random(20261129);cs=[[0]*6,[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1],[-1]*6,[r_bls-1]*6,[-(r_bls-1)]*6,[wm]*6,[-wm]*6,[wm,-wm,wm,-wm,wm,-wm],[-wm,wm,-wm,wm,-wm,wm],[wm,0,0,0,-wm,0],[0,wm,0,0,0,-wm]];cs+=[[ab.randint(-wm,wm)for _ in range(6)]for _ in range(56)];K={"x_b":"x20","x_r":"x21","x_mu":"x26","x_u":"x27","x_out":"x28"};X=(-u_abs)%r_bls
 for B in cs:
  mem={};q,g,W=0x1000,0x2000,0x3000
  for k in range(6):
   for j in range(5):mem[q+40*k+8*j]=(B[k]>>(64*j))&M64
  for j in range(4):mem[g+8*j]=rl[j]
  for j in range(5):mem[g+32+8*j]=bl[j]
  R0={"x20":q,"x21":g,"x22":rl[0],"x23":rl[1],"x24":rl[2],"x25":rl[3],"x26":mu,"x27":u_abs,"x28":W};_,mem=run_a64(G,R0,mem,K);O=sum(mem[W+8*j]<<(64*j)for j in range(4));M=sum(B[k]*pow(X,k,r_bls)for k in range(6))%r_bls;assert O==M
 return dict(dense_build_a64_emu_ok=True,horner_269op_a64_emu_cases=70,chi_eq_u_bls_exact=True,ok=True)
from ls64_ntt_verifiers import verify_b1a_ls64_live
def slab_map_disjoint():
 iv=[(c<<58,(c<<58)+(1<<57))for c in range(64)]+[((c<<58)+(1<<57),(c+1)<<58)for c in range(9)]+[((9<<58)+(1<<57),(9<<58)+(1<<57)+(1<<24))];iv.sort();assert len(iv)==74 and all(a%64==0 and 0<=a<b<=1<<64 for a,b in iv)and all(iv[i][1]<=iv[i+1][0]for i in range(len(iv)-1));return True
def check_doc_code_sync(root,led,op,cl,dres=None,p2_live=None,pool=None):
 root=Path(root);e=("proof.md","STORAGE.md","RANK-BRIDGE.md","ADAPTIVE.md","DESCENT.md","KERNELS.md","KERNELS_LA.md","KERNELS_NTT.md","submission.json");x={nm:(root/nm).read_text()for nm in e};r,a,w,v,s,b,h,f,u=[x[nm]for nm in e];sc=json.loads(u)["claims"][0]["score"];assert F(int(sc["numerator"]),int(sc["denominator"]))==F(led["claim_p"]);assert led["claim_p"]in r and led["claim_p"]in u;assert led["exp_run_claim"]in r and led["exp_run_claim"]in u;assert str(led["K_gate"])in r and str(led["K_gate"])in u;assert led["p_floor"]in r and led["p_floor"]in u;assert led.get("track_claim")==led["claim_p"];assert led.get("p_cold_target","0.39")in r and led.get("p_cold_target","0.39")in u;assert f"{op['lf']:.2f}"in r and f"{op['lg']:.2f}"in r;assert f"{cl['c_cof_2d_upper_live']:.5f}"in r and f"{cl['c_cof_2d_upper_live']:.5f}"in h and f"{cl['c_cof_2d_upper_live']:.5f}"in u
 assert"[77.00]"in r and"[77.00]"in h and"[77.00]"in u;assert f"{cl['band_u']:.4f}"in r and f"{cl['band_mem_eib']:.3f} EiB"in r and f"{cl['band_mem_eib']:.3f} EiB"in a;assert f"{cl['la_u']:.4f}"in r;assert f"{cl['slab_owner_eib']:.3f}"in a and f"{cl['slab_owner_eib']:.3f}"in b;assert f"{cl['pt_own_frac']:.4f}"in a and"524,288"in a and"524,288"in r;assert f"{cl['L_max_shells'][0]:.2f}"in b and f"{cl['L_max_shells'][0]:.2f}"in r;assert f"{cl['ret_mult_f_min']:.5f}"in r and f"{cl['ret_mult_g_min']:.5f}"in r and f"{cl['log2_rels_2se_live']:.6f}"in r;assert f"{cl['ret_mult_f_min']:.5f}"in s and f"{cl['ret_mult_g_min']:.5f}"in s and f"{cl['log2_rels_2se_live']:.6f}"in s;assert f"{op['lf']:.2f}"in s and f"{op['lg']:.2f}"in s;assert"5.592 EiB"in a and"5.592 EiB"in r and"5.592 EiB"in h
 if pool is not None:assert f"{pool['se_y_bits']:.5f}"in r
 assert"ld64b x0, [x16]"in b and"st64b x0, [x16]"in b and"ld64b x0, [x20]"in f and"st64b x0, [x10]"in f and"ntt_unpack56_ls64"in f and"ntt_crt3_garner56"in f and"ntt_repack56_ls64"in f and"ntt_unpack48_ls64"in f and"ntt_crt3_garner48"in f and"ntt_repack48_ls64"in f and"LD64B"in r and"ST64B"in r;assert"0.5311"in b and"0.5311"in r and f"{cl['ipc_tot']:.4f}"in r and f"{cl['ipc_tot']:.4f}"in u and f"{cl['ipc_sieve']:.4f}"in r;assert f"{cl['m1a_bld_eib']:.3f} EiB"in a and f"{cl['m2_rot_bld_eib']:.3f} EiB"in a and f"{cl['m2_rot_bld_eib']:.3f} EiB"in b and f"{cl['m2_rot_bld_eib']:.3f} EiB"in r and f"{cl['m2_w8_bld_eib']:.3f} EiB"in a and f"{cl['max_1own_bld_eib']:.3f} EiB"in a;assert"0.000001284"in r and"0.000001650"in r and"0.827885"in r and"8.6474"in r and"8.6474"in h and"11.2013"in r and"11.2013"in h and"9.22"in r and"9.22"in h and"15.88"in r and"15.88"in h and"7.824 EiB"in a and"0.592 EiB"in a and"0.592 EiB"in h and"83.4371"in r and"83.4371"in h and"83.4371"in u and"905,269,600"in r and"MONT8 = 900"in r and"20/20"in r and"10/10"in r;assert"0.00000550"in r and"0.00000880"in r and"1.397e-7"in r and"1.397e-7"in w and"texc = 6"in r and"t_mid_lo = 0.70"in r and"K_cap = 2.20"in r and"BIN = 5"in r and"0.032"in s
 if p2_live is not None:
  g=p2_live["l1_geom_live"];assert g["rounding_cell_exact_cover_ok"]is True;assert f"{g['E_q_exact_256']:.6f}"in r and f"{g['R_cov_shells'][0]:.2f}"in r
 if dres is not None:
  d=f"{dres['phi_tree']:.6f}";i=f"{dres['e_boot_runs_phi_ub']:.6f}";k=str(dres["ecm_1rung_targets"]);n=f"{dres['ecm_1rung_intervals']:,}";assert d in v and d in s and d in r and d in u and i in v and i in s and i in r and i in u and k in r and k in s and n in r and n in s;m,l=f"{dres['descent_miss_f_min_ratio']:.4f}x",f"{dres['descent_miss_min_ratio']:.4f}x";assert m in r and m in s and l in r and l in s;j=f"{dres['hea_surv_analytic']['min_side_cushion']:.3f}";q=f"{dres['e_boot_runs_exact']:.8f}";p=f"{dres['c_det_one_exact']:.2f}";assert j in r and j in s and j in v and f"max_R_used = {dres['max_R_used']}"in r and q in r and p in v and p in s
 assert all(t in r and t in w for t in("4.2825x","5.3324x","4.7182x","0.4298x","0.4962x","0.2128x","0.8054x","0.0602x","0.0006x","0.0038x","177/177","774/774","353/353","43/43","57/57","41/41","0.82224","8.8927"))and all(t in v for t in("8.007x","2.96x","0.01487","0.02952","0.01258","1.1034","1.2082","1.0574","1.2012","239.01","0.00028","0.1894"));assert all(t in r and t in v and t in s for t in("E_16(R_gram)","deg-(24, 24)","CANTELLI_F0 = 2.5","CANTELLI_KEX = 0.009","K_BACKTRACK = 2","C_CORR = 2.0","MU_MIN = 1100.0","1129.48","0.011109","0.466062","0.119107","c_det_one = 1308","99.965652","0.4824","0.6109","0.9022","1.0687","1.1068","1.2129","0.004981","0.004271","0.003738","612.52","0.00087","0.2147","0.1470","0.4055","0.4279","0.00652","0.00864","2^{-48}","2^{-53.43}","0.00614","300/300","UDUP_NODE = 0.55","MODEA_B7700_7800_LX6925_CE032_E16_NTT3_CANTELLI_F25_K9E3_KBT2_CCORR20_MU1100","exploratory-v1"))and all(t in u for t in("E_16(R_gram)","1129.48","0.011109","99.965652","0.4824","0.6109","0.9022","1.0687","1.1068","1.2129","0.004271","0.003738","612.52","0.00087","0.2147","0.4055","353/353","0.00864","2^-53.43","1308","300/300","0.8054x"))and"E_16(R_gram)"in h and"E16_COUNT_LO = 0.95"in v and"E16_COUNT_LO = 0.95"in s and"104"in r and"104"in b
 import base64 as _b64,lzma as _lz;c=("-arch arm64",)+tuple(json.loads(_lz.decompress(_b64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1`t$*<AoFh=KzDP|gHyxf0p^4I9>Fp=2N2pH>xRkfUEYtjBw;<9ZsMNnn9cm^~VZjbMH|C{Jt*d^#@za-wlK!72Mg04}zeu<n!Z<%IN7Q{oeLwq=(2JWr()=)KxU1S7D?`8nuPU$05n)wF}^l@_6|rv*6csdPq<)avr<#R(4!sqrB6*WZ;kw0Th;&CC8Fc+7FoCi!ROoQ6hhNiPHm-AKEZv9v!l=u4=M{uA?zFE2x}0CmoV(4er8PTC3~j;`62e5rZ*I4*E~G{lR&r~j*r_`-AL>&8BR&{W6)sU4ISHVZ51GTr;f$frx1CG$XJ+{w&%?edlle95Ff1o<W?uMR-IjGGe;OtrM?u)nAI-<%CFws=pShQB0&QBWn@7u_=lZt{w4uCxpC#{$>1{AhHD7J*7(Rd3}yJmFfP=~|yP`cYY8M@c5j<I?)t&VsA<-tb^(eBV1|Vf6fkiEgsH6U;#Z!If>g=epkRjwY7pV@T1c#kX9)5yOGSkO{bEfszNyH0Go2H0H+b?(Y1X%RMLsEhRruD~A*&q(9S6@?#^Zvt!1XU&^<#sGDfr#{vlzx}8f{JFg(YX{6)Ho8a<%Njmsr2)G->>27{Iq@LWg;ijS06(@6`CPo_);AT8oE7w-c-hm2!M3s4C(85aKWMTf3zx6?pIWC@UmLldSq))v?Is0$MOPK}ChVg=^-wga)Kqb6^?<VnZ14OogW8#`!cmbBv_JNiu7Nn6!)>Hw#w#^ZP2F_L~%$8x@I!OlrS27GAg%z)}vQuIJp(alu%jFTj=y}Z(1^O6BZ~TCp$R$!vW362An3ZyXvC%<Y&SZ<?V7-#PAKa@fhQk~azKTHL&v3ERnBKo6ug8;FFFZ*Obn%mikl{$dJpLnzN;s#wP2Y38!J4|0ViArVq1B3+>jOk7ZEz{!)M~=nJ^>n16&T>`FJHLIQFsF+zYTd@SwFJYbf6_t)YPDlh-2^fgf_U4kr@%@(5$m8<FT)Ey@p0}aC~;buE}?)yEr_0Bl$`Sq~)1i+Dz2d`LRn7l)@;2k-TFUf|h2*M${c5vV^i>Qv_WpCgut(lXiPn8!)IAy+F}kAJ6kftf-6B6b$3JIv6KQ5MNWe-hEvHX^^twNV2z+*y-~Kzse<%RYHFjaHKYv4aYbOj+2sxc{bYd>O|M=U-W{cFFO^c9=OPjmyQe{8ImMXG$#?rm=HCdaNG=uf=)lHxV}G+dpFt~2Oi^)E{*vJTt(3p2EZF^p73&x#5+_Ahs~5x&l$^(<b7&j87Nc#8HP!~WqWKH!@TLCtV~BoG3P(FM;m=BnhAcdMv0xTu|r$gBf92OOw=!pg0wtrwnFsGi7|}FDuhJ-21zDPQJ$-Q&9yS_QC6|Il0ZCsNmLho1fe-0sNi@>CA@@UCbeEMlLXRiM&l$s9weJ26p55W2Xd+~(`8+4sBo}~9X{4@&gyW3xC7sK3RUgeUH<QeXC%Zy9~P3ZCO$hbExbSkCS8_oG0X~<p(SC_?ukh{AV4uu<{HI;Hu|;<@ES7)@*|}_Kh2g*W0@lkh3G%<NJHWZoy^KNrL0-ZlE+x*Rx$A<S0_sg&03$D@{&0&W~IdRi?uQN)6X9cux^lP_cdB#)#f!pI0FDInaB2aYT}B{g~la|{&r&!*;AesX|VlocGL3w<KaLf(BbehgH0uIPKGFTJl=!_z5tR%2y)9MP-baFf)3wG*f)CoRaiXEGM4SBowi{aOYu|4+icU@E(VfeypB0zp|vR%zwyqd!YEeiGn_@1s-%8K5iQ(?;xj-m)Z~@*uI1>CR55ip)ETJK25N<V%+0X0gvhT7Yz{NcvEYZnp)rjtG0PCZJwjdVxKhwLfnIRKjrW~|ec#W5KIp-MG;y0AAsO4C%fI#B+!jmV(JD1Az0M7-SKg8mP9Yi_BUc~HIClgHik^x7(j|7eeRqntnlvWrACtlTSNRMDOr0o`YAo$muzByrs!CYs4nXRK;w|ta;*kmcd3OC-39nJ8akZv_TI*IF!T(<3%^lr?$J}_hzW4}rqoqasniD*O@#i?+n4n+>bCh|On*z2HS4FFfYQFTFqY3F>rvgx1ELj1Veyl0FZ-S%T1*Tl4bUe1*`sn3LpPyhkZTXTnvh<uGoQ5IHEa?MbLC)J%v^V@ZV7sX}_mV;Um~uROT2xl6)OS^nF}1yWK*J4Px!^o*o95btVnesBe|;N3GJgt)<$9E!rD9(EI4uis5{XNOw>j17y0p;;);xQ`8Tw|Z*eYdPSpfH@lua}Q@AV+yYX>&3eYPuZkCK>E+>^=O+d8|6GWgZhZ7*{6Y`j$v-R%fKg(WA}VdHg2)_4kXq?#uNS;YO$_g%I)FIel=N}X(GW4WrRqU#U+3E(jgJ@q{;!ppSX%@q2%;(VbP_(1}fdH#R1ZGuRoTf4*ebq{YGM{H8ONW#UQ4n<s2w3B*?qq^+-e`zG+;ce*@8VieJ05Z5ZZnAn9qbIjJ5djvXySzTS4N&MoGF*1cT1=}cTsIn9Or8kpb87y4@HS(I_FNYfTCL-9#Nkca`69`Q>zgi^v}KK<t8e^{E6jampl^?!jy~`ZD`WRDZzaC)pMqgMoI;`zz9V}a2;A)W*4Znj6>eHil1*qa#xZ02rKrmA*)Oi9JD?E!X{v*o^(iVt3B>C}f|P{-gx84$Y>qW4zHtxIh{%A&Sy$&9^B(~cg#qooqAi?UWDFRanVRfdb(GH1><n@f>CjdA5MhSM0vcBC91}ME^-!?A7d&>6G|uu8+RYTaj&3o0CL{2u{z1`M0hvcO$At&FS<>N|R$})IzE>VNZzZ#`J>9QROKlL{#$R><<ASn0R>D96Zrkdpi$xNGe8@Lfa_v=?@_M%caWyaOeVc3jp=e+QQlU#TVJ-d~J)y!*t|xvMDFpjIufgE}00000@-UxBj?66d00H$8mM;JR;9anAvBYQl0ssI200dcD")).decode()))
 for fn,o in x.items():
  for tok in c:assert tok not in o,f"stale token {tok!r} in {fn}"
  assert re.search(r"\brbit\b",o,re.I)is None
 for tok in("2e59ff13","3ca137d5","d854875f","a48dde93","52664038","de46f228","a1d2e1bc","8ed5840d","b47f3530","e9a21f56","a120f898","byte-identical","baseline","prior version"):
  assert tok not in u.lower()
 return dict(docs_checked=len(x),stale_tokens_checked=len(c),sync_ok=True)
