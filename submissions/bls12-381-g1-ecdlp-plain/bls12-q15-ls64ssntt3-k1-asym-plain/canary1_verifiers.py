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
 NP=_HI_NP;LIM=_HI_LIM;best=(1e30,1e30,0)
 for bits,b in _HI_BITS:
  if best[0]<1e29:break
  mb=(m64*64+bits-1)//bits
  if mb*b>=NP:continue
  if mb<=LIM:
   k2=(mb-1).bit_length()
   if k2<2:k2=2
   n2=1<<k2;b0=(n2,k2,False)if(k2<=49 and n2<=LIM)else None;q3=(mb+2)//3;k3=(q3-1).bit_length()
   if k3<1:k3=1
   n3=3*(1<<k3)
   if k3<=49 and n3<=LIM and(b0 is None or n3<b0[0]):b0=(n3,k3,True)
   if b0 and b0[0]*b<NP:
    N,kn,r3=b0;c_s=float(N)*(27.50*kn+(16.0 if(kn&1)else 0.0)+(86.0 if r3 else 0.0)+(96.0 if N>(1<<26)else 0.0)+168.0);c_r=float(N)*(27.90*kn+(20.0 if(kn&1)else 0.0)+(90.0 if r3 else 0.0)+(96.0 if N>(1<<26)else 0.0)+288.0)
    return(c_s,c_r,N)
  Lb=(mb+1)>>1;a=(Lb-1).bit_length()
  if a<4:a=4
  k_lo=a//2-2
  if k_lo<2:k_lo=2
  k_hi=a//2+3
  if k_hi>49:k_hi=49
  for k1 in range(k_lo,k_hi):
   k1n=k1+1
   if k1n>49:continue
   N1=1<<k1n;req=((Lb+(1<<k1)-1)>>k1)<<1;k2=(req-1).bit_length()
   if k2<2:k2=2
   n2=1<<k2;b2=(n2,k2,False)if(k2<=49 and n2<=LIM)else None;q3=(req+2)//3;k3=(q3-1).bit_length()
   if k3<1:k3=1
   n3=3*(1<<k3)
   if k3<=49 and n3<=LIM and(b2 is None or n3<b2[0]):b2=(n3,k3,True)
   if not b2:continue
   N2,k2n,r3_2=b2
   if(N1*N2)*b>=NP:continue
   c_r=27.50*k1n+(16.0 if(k1n&1)else 0.0)+(96.0 if N1>(1<<26)else 0.0);c_c=27.50*k2n+(16.0 if(k2n&1)else 0.0)+(86.0 if r3_2 else 0.0)+(96.0 if N2>(1<<26)else 0.0);cost=float(N1*N2)*(c_r+c_c+200.0);d=27.90*k1n+(20.0 if(k1n&1)else 0.0)+(96.0 if N1>(1<<26)else 0.0);e=27.90*k2n+(20.0 if(k2n&1)else 0.0)+(90.0 if r3_2 else 0.0)+(96.0 if N2>(1<<26)else 0.0);c=float(N1*N2)*(d+e+336.0)
   if cost<best[0]:best=(cost,c,N1*N2)
 assert best[0]<1e29;return best
@functools.lru_cache(maxsize=512)
def _ntt3_2d_56b_opt_lo(m64):
 CM=_get_cm();return CM.ntt3_F(m64),CM.ntt3_F_rt_cached(m64),CM.ntt3_mtot_1d(m64)
def _ntt3_2d_56b_opt_i(m64):
 if m64<=256:return _ntt3_2d_56b_opt_lo(m64)
 if m64<=(1<<49):
  k=(m64-1).bit_length();n3=3*(1<<(k-2));N=n3 if n3>=m64 else (1<<k);v=_NTT3_1D_TBL.get(N);return v if v is not None else _ntt3_1d_exact_k(N)
 return _ntt3_2d_56b_opt_hi(m64)
def _ntt3_2d_56b_opt(M_prod_64):return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))
def ntt3_2d_56b_F(M_prod_64):
 return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))[0]
def ntt3_2d_56b_mtot(M_prod_64):
 return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))[2]
@functools.lru_cache(maxsize=8192)
def _gbatch_body(sl,L,l_top):
 G=L+4;PT=RT=a=0.0;nj1=sl;opt=_ntt3_2d_56b_opt_i;cut=L-l_top;tbl=_NTT3_1D_TBL.get;d=1<<49
 for j in range(1,L+1):
  nj=nj1<<1;w=1<<(L-j);top=(j>cut)
  if 256<nj<=d-G-2:
   k=(nj-1).bit_length();n3=3<<(k-2);N=n3 if n3>=nj else (1<<k);v=tbl(N)
   if v is None:v=_ntt3_1d_exact_k(N)
   c_pt,e,m_pt=v;x_pt=32.0*m_pt if top else 0.0;PT+=w*(c_pt+x_pt+4.0*nj1)
   if nj+G+2<=N:
    cr_c=e+x_pt;cr_u=(5.0/3.0)*(c_pt+x_pt)
    if cr_c<cr_u:RT+=w*(cr_c+4.0*(nj1+G));a+=w*48.0*m_pt
    else:RT+=w*(cr_u+4.0*(nj1+G))
    nj1=nj;continue
  else:c_pt,_,m_pt=opt(nj);x_pt=32.0*m_pt if top else 0.0;PT+=w*(c_pt+x_pt+4.0*nj1)
  b,c,m_rt=opt(nj+G+2);x_rt=32.0*m_rt if top else 0.0;cr_c=c+x_rt+(b-c_pt if b>c_pt else 0.0);c_un,_,m_un=opt(nj+G);cr_u=(5.0/3.0)*(c_un+(32.0*m_un if top else 0.0))
  if cr_c<cr_u:
   RT+=w*(cr_c+4.0*(nj1+G));a+=w*48.0*m_rt
  else:RT+=w*(cr_u+4.0*(nj1+G))
  nj1=nj
 return PT,RT,a
@functools.lru_cache(None)
def gbatch_ntt3_2d_info(pbits,leaf=9,c_leaf=32768.0,l_top=0):
 CM=_get_cm();SP=math.ceil(pbits/64.0);best=(1e30,1,1,0.0);gb=_gbatch_body;opt=_ntt3_2d_56b_opt_i;mt=CM.micro_tree_ntt3
 for kg in range(1,65):
  sl=kg*leaf;L=max(1,math.ceil(math.log2((SP+1)/sl)));G=L+4;PT,RT,d=gb(sl,L,l_top);nL=sl<<L;c,_,b=opt(2*((SP if SP>nL else nL)+G));a=32.0*b if l_top>0 else 0.0;tot=(PT+RT+3.0*(c+a))/(kg*(1<<L))+mt(kg,leaf)/kg+c_leaf
  if tot<best[0]:best=(tot,kg,L,d)
 return best
def gbatch_ntt3_2d(pbits,leaf=9,c_leaf=32768.0,l_top=0):
 return gbatch_ntt3_2d_info(pbits,leaf,c_leaf,l_top)[0]
def _verify_binary_split_prime_tree_live():
 import cm_models as CM;ps=CM.primes_upto(256)
 def build(arr):
  if len(arr)==1:return(arr[0],None,None)
  mid=len(arr)//2;L,R=build(arr[:mid]),build(arr[mid:]);return(L[0]*R[0],L,R)
 tree=build(ps);P_hi=tree[0]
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
  S0=math.gcd(N,P_hi%N);rem=N//S0
  while(g2:=math.gcd(S0,rem))>1:
   S0*=g2;rem//=g2
  assert S0*rem==N and math.gcd(rem,P_hi)==1 and rem==a;got={};split(S0,tree,got);assert got==b;chk=rem
  for p,e in got.items():chk*=p**e
  assert chk==N
 return True
def band_split_2d_ntt3_cost(p_f=48.0,p_g=None,n_rels_upper=2.0**63.790,kh_f=0.057,kh_g=0.0725):
 import cm_models as CM;assert _verify_binary_split_prime_tree_live()
 l=6542.0*(6.0*(10.0+12.0)+48.0);b=10.0*CM.MONT5*((12.0/5.0)**2);f=1.01*(2.0**48.0)/CM.LN2;H48=math.ceil(math.log2(1.25506*(2.0**48.0)/(48.0*CM.LN2)));sp48=math.ceil(f/64.0)
 if p_g is None:
  i=1.01*(2.0**p_f)/CM.LN2;k=i;Hf=Hg=math.ceil(math.log2(1.25506*(2.0**p_f)/(p_f*CM.LN2)));c_f0=gbatch_ntt3_2d(i,leaf=10,c_leaf=32768.0);c_g0=gbatch_ntt3_2d(k,leaf=12,c_leaf=32768.0);a=c_f0+c_g0+14.0*b
  for h in range(Hf):pb_h=max(1024.0,i/(2.0**(h+1)));a+=40.0*(gbatch_ntt3_2d(pb_h,leaf=10,c_leaf=32768.0)+7.0*b)
  for h in range(Hg):pb_h=max(1024.0,k/(2.0**(h+1)));a+=48.0*(gbatch_ntt3_2d(pb_h,leaf=12,c_leaf=32768.0)+7.0*b)
  spf=math.ceil(i/64.0);spg=math.ceil(k/64.0);e=(math.ceil(math.log2(spf))*ntt3_2d_56b_F(spf)+100.0*spf)+(math.ceil(math.log2(spg))*ntt3_2d_56b_F(spg)+100.0*spg);c=(Hf+1)*4.0*math.ceil(math.log2(spf))*ntt3_2d_56b_F(spf)+(Hg+1)*4.0*math.ceil(math.log2(spg))*ntt3_2d_56b_F(spg);q=((Hf+1)*spf+(Hg+1)*spg)*8.0;assert q<2.0**64;m=l+a+(1<<24);g=n_rels_upper*m+c+e;return m,math.log2(g/20000.0),q
 C,x,t,A=gbatch_ntt3_2d_info(f,leaf=12,c_leaf=32768.0);B,w,s,z=gbatch_ntt3_2d_info(f,leaf=12,c_leaf=32768.0);a=C+B+15.0*b
 for h in range(H48):pb_h=max(1024.0,f/(2.0**(h+1)));a+=40.0*(gbatch_ntt3_2d(pb_h,leaf=12,c_leaf=32768.0)+7.0*b)+48.0*(gbatch_ntt3_2d(pb_h,leaf=12,c_leaf=32768.0)+7.0*b)
 p=2.0*max((t+1.0)*(12.0*x*(1<<t))*8.0,(s+1.0)*(12.0*w*(1<<s))*8.0);u=(H48+1)*sp48*8.0+max(A,z)+p+72.0*ntt3_2d_56b_mtot(2*sp48)+768.0*(2.0**49);e=math.ceil(math.log2(sp48))*ntt3_2d_56b_F(sp48)+100.0*sp48;c=(H48+1)*8.0*math.ceil(math.log2(sp48))*ntt3_2d_56b_F(sp48);d=u
 for p_s,kh_s,lf_s,k_hi in((p_f,kh_f,12,15.0),(p_g,kh_g,12,16.0)):
  n=CM.pbits_split(p_s,kh_s);n_sh=1<<max(0,int(math.log2(max(1.0,n/(2.0**59.0)))))
  while True:
   o=n/float(n_sh);j=math.ceil(o/64.0);H_sh=max(1,math.ceil(math.log2(max(2.0,1.25506*kh_s*(2.0**p_s)/(p_s*CM.LN2*n_sh)))));c_s0,kg_s,L_s,v=gbatch_ntt3_2d_info(o,leaf=lf_s,c_leaf=32768.0);y=2.0*(L_s+1.0)*(lf_s*kg_s*(1<<L_s))*8.0;r=(H_sh+1)*j*8.0+v+y+72.0*ntt3_2d_56b_mtot(2*j)+768.0*(2.0**49)
   if r<14.0*(2.0**60):break
   n_sh*=2
  d=max(d,r);a+=n_sh*(c_s0+7.0*b)
  for h in range(H_sh):pb_h=max(1024.0,o/(2.0**(h+1)));a+=k_hi*(gbatch_ntt3_2d(pb_h,leaf=lf_s,c_leaf=32768.0)+7.0*b)
  e+=n_sh*(math.ceil(math.log2(j))*ntt3_2d_56b_F(j)+100.0*j);c+=n_sh*(H_sh+1)*4.0*math.ceil(math.log2(j))*ntt3_2d_56b_F(j)
 assert d<2.0**64;m=l+a+(1<<24);g=n_rels_upper*m+c+e;return m,math.log2(g/20000.0),d
def exact_pmf_ccdf(qr,nb,sb,sf,lb=None,kmax=4,w_min=0):
 st=qr.step;n=round(nb/st);C=qr._get_C(sf);W=len(C)-1
 if n<0 or n>qr.length:return[0.0]*(W+1),[0.0]*(W+2)
 D_m=qr.length if qr.length<2048 else 2048
 if sf:
  rb=(math.floor(math.ceil(nb)/qr._lmin)+1)*0.0625;b=9**9 if sb is None else math.floor((sb-rb-0.125)/st)
  if b<0:return[0.0]*(W+1),[0.0]*(W+2)
  lim=n if n<D_m else D_m;c=D_m if b>=lim else b;m,m_lo,m_hi=qr._m_conv(c,None,True);e=qr.sel_norm/qr.denominator[n]
 else:
  lim=n if n<D_m else D_m
  if sb is None:
   c=D_m;win=None
  else:
   c=math.floor((sb+0.25)/st)
   if c<0:return[0.0]*(W+1),[0.0]*(W+2)
   if c>D_m:c=D_m
   win=(kmax,lb,(qr.cap(nb)+2)/16.0+0.25)
  m,m_lo,m_hi=qr._m_conv(c,win,False);e=1.0/qr.denominator[n]
 qi=qr.q_i;D=qr._dmax;span=2*D+1;a=getattr(qr,"_C_rev_cache",None)
 if a is None:
  a={};qr._C_rev_cache=a
 crev=a.get(sf)
 if crev is None:
  crev=[]
  for wv in range(W+1):
   row=C[wv];j0=next((j for j,x in enumerate(row)if x!=0.0),span);j1=span-1-next((j for j,x in enumerate(reversed(row))if x!=0.0),span);crev.append((row[j0:j1+1][::-1],j0,j1)if j0<=j1 else None)
  a[sf]=crev
 d=lim if lim<m_hi else m_hi;pmf=[0.0]*(W+1);w_lo=(n-d-D)//qi
 if w_lo<w_min:w_lo=w_min
 w_hi=(n-m_lo+D)//qi+1
 if w_hi>W:w_hi=W
 sp=_SP
 for wv in range(w_lo,w_hi+1):
  ent=crev[wv]
  if ent is None:continue
  rrev,j0,j1=ent;nbj=n-(wv*qi-D);b0=nbj-j1;b1=nbj-j0;k0=b0 if b0>=m_lo else m_lo;k1=b1 if b1<=d else d
  if k0<=k1:
   if k0==b0 and k1==b1:pmf[wv]=sp(m[k0:k1+1],rrev)*e
   else:
    o0=k0-b0;pmf[wv]=sp(m[k0:k1+1],rrev[o0:o0+(k1-k0+1)])*e
 ccdf=[0.0]*(W+2);acc=0.0
 for wv in range(w_hi,w_min-1,-1):
  acc+=pmf[wv];ccdf[wv]=0.0 if acc<0.0 else (1.0 if acc>1.0 else acc)
 return pmf,ccdf
def exact_ccdf_2stage_full(qr,nb,sb,lb,kmax,c_p1_l,c_mr_l,c_p2_l):
 st=qr.step;n=round(nb/st);C=qr._get_C(False);W=len(C)-1
 if n<0 or n>qr.length:return[0.0]*(W+2)
 D_m=qr.length if qr.length<2048 else 2048;lim=n if n<D_m else D_m;h=min(D_m,math.floor((sb+0.25)/st));win=(kmax,lb,(qr.cap(nb)+2)/16.0+0.25);sm=qr.co("small");lg=qr.co("large_geo");w1=qr.weights["large_geo"];e0=math.exp(-qr.normalizers["large_geo"]);w0,w1b,w2=win;B=("lg_f_pair",h,win);pair=qr._qc.get(B)
 if pair is None:
  a=[];d=[]
  for l in range(0,h+1):
   v=lg[l]
   if v and(l*st<=w2 or any(qr.X*k-w2<=l*st<=w1b*k+w2 for k in range(1,w0+1))):
    a.append(v)
    if l==0:d.append(0.0)
    else:
     lf_w=max(2,min(8,math.ceil((l*st+1.0)/64.0)));g2=max(0.0,v-e0*w1[l])if any(qr.X*k-w2<=l*st<=w1b*k+w2 for k in range(2,w0+1))else 0.0;c_m=c_mr_l[lf_w]*(2.0 if g2==0.0 else 1.0);d.append(v*c_m+g2*c_p2_l[lf_w])
   else:a.append(0.0);d.append(0.0)
  while len(a)>1 and a[-1]==0.0:a.pop()
  while len(d)>1 and d[-1]==0.0:d.pop()
  pair=(a,d);qr._qc[B]=pair
 a,d=pair;sp0=_SP;A=("lg_spans",h,win);c=qr._qc.get(A)
 if c is None:
  b=[];ii=1;L1=len(a)
  while ii<L1:
   while ii<L1 and a[ii]==0.0:ii+=1
   if ii>=L1:break
   i0=ii
   while ii<L1 and a[ii]!=0.0:ii+=1
   b.append((i0,ii-1,a[i0:ii][::-1],ii-i0,a[i0:ii]))
  c=b;qr._qc[A]=c
 b=c;o=("2s_inc",h,win);e=qr._qc.get(o);l0=a[0];G=(abs(st-0.25)<1e-12 and abs(nb-n*0.25)<1e-12)
 if e is not None and e[3]<256 and G:
  j,f,u,icnt=e
  if n>=j and n-j<=16:
   p=[]
   for w in range(2,12):
    c0=j-256*w+4;c1=n-256*w+4;lo_k=c0 if c0>0 else 0;hi_k=c1 if c1<=f else f+1
    if lo_k<hi_k:
     cw=c_p1_l[w+1]-c_p1_l[w]
     for k in range(lo_k,hi_k):
      if sm[k]!=0.0:p.append((k,sm[k]*cw))
   for k in range(f+1,lim+1):
    if sm[k]!=0.0:
     d_k=n-k;wk=2 if d_k<=508 else (((d_k+3)>>8)+1)
     if wk>12:wk=12
     p.append((k,sm[k]*c_p1_l[wk]))
   if len(p)<=160:
    mc=list(u);_add=_OP.add
    for k,dv in p:
     if l0:mc[k]+=dv*l0
     t=D_m-k
     for i0,i1,_,_,seg in b:
      if i0>t:break
      hi_i=i1 if i1<=t else t;s_lo=k+i0;s_hi=k+hi_i+1;mc[s_lo:s_hi]=list(map(_add,mc[s_lo:s_hi],map(dv.__mul__,seg if hi_i==i1 else seg[:hi_i-i0+1])))
    qr._qc[o]=(n,lim,mc,icnt+1)
   else:e=None
  else:e=None
 else:e=None
 if e is None:
  r=[sm[k]*c_p1_l[max(2,min(12,math.ceil((max(64.0,nb-k*st)+1.0)/64.0)))]for k in range(lim+1)];q=r+[0.0]*(D_m-lim);mc=[0.0]*(D_m+1)
  if l0:
   for s_i in range(lim+1):mc[s_i]=l0*r[s_i]
  for i0,i1,y,Ls,_ in b:
   if i0>D_m:break
   for s_i in range(i0,D_m+1):
    hi_i=s_i if s_i<i1 else i1
    if hi_i==i1:mc[s_i]+=sp0(y,q[s_i-i1:s_i-i0+1])
    else:mc[s_i]+=sp0(y[Ls-1-(hi_i-i0):Ls],q[s_i-hi_i:s_i-i0+1])
  if G:qr._qc[o]=(n,lim,mc,0)
 E=("conv_m2",h,win);m2=qr._qc.get(E)
 if m2 is None:
  m2=[0.0]*(D_m+1);L2=len(d)
  for i0,i1,_,_,_ in b:
   if i0>=L2 or i0>D_m:break
   j1=i1 if i1<L2 else L2-1;s=d[i0:j1+1][::-1];Ls2=j1-i0+1
   for s_i in range(i0,D_m+1):
    hi_i=s_i if s_i<j1 else j1
    if hi_i==j1:m2[s_i]+=sp0(s,sm[s_i-j1:s_i-i0+1])
    else:m2[s_i]+=sp0(s[Ls2-1-(hi_i-i0):Ls2],sm[s_i-hi_i:s_i-i0+1])
  qr._qc[E]=m2
 m=list(map(_OP.add,mc[:lim+1],m2[:lim+1]))
 ml=len(m)-1;m_lo=next((i for i,x in enumerate(m)if x!=0.0),ml+1);m_hi=ml-next((i for i,x in enumerate(reversed(m))if x!=0.0),ml+1);z=1.0/qr.denominator[n];qi=qr.q_i;D=qr._dmax;crev=qr._C_rev_cache[False];g=lim if lim<m_hi else m_hi;pmf=[0.0]*(W+1);w_lo=max(0,(n-g-D)//qi);w_hi=min(W,(n-m_lo+D)//qi+1)
 for wv in range(w_lo,w_hi+1):
  ent=crev[wv]
  if ent is None:continue
  rrev,j0,j1=ent;nbj=n-(wv*qi-D);b0=nbj-j1;b1=nbj-j0;k0=b0 if b0>=m_lo else m_lo;k1=b1 if b1<=g else g
  if k0<=k1:
   if k0==b0 and k1==b1:pmf[wv]=sp0(m[k0:k1+1],rrev)*z
   else:o0=k0-b0;pmf[wv]=sp0(m[k0:k1+1],rrev[o0:o0+(k1-k0+1)])*z
 ccdf=[0.0]*(W+2);acc=0.0
 for wv in range(w_hi,-1,-1):acc+=pmf[wv];ccdf[wv]=0.0 if acc<0.0 else acc
 return ccdf
def eval_cold_np_2d_collection(pool,op,det,ret_f,cst_f,ret_g_sh,cst_g_sh,p_f,p_g_shells,c_fbatch,c_g_extra,stage_b_sp_fn,f2s_cfg=None,):
 import cm_models as CM;lf,lg=op["lf"],op["lg"];alpha_f,alpha_g_ge3,kap2_g=op["alpha_f"],op["alpha_g_ge3"],op["kap2_g"];q_g=float(det["b1_q_g"]);q_f=float(det["b1_q_f"]);assert abs(q_g-q_f)<1e-12;sbf,sbg=float(det["sbf"]),float(det["sbg"]);am=(pool.get("hist_enc")=="cls_tgu_dj_v2");delta_jw=int(det["delta_jw"]);assert am or delta_jw>=1;_slg=float(det["sl_g_tgt"]);_tlo=int(det["tg_u8_min"]);_thi=int(det["tg_u8_max"]);aQ,aR=float(det.get("kh_g",0.08)),float(det.get("kh_f",0.08));_pmg_c=float(round(ret_g_sh[0]._lmin));_rmg=max(round(b/q_g)/b for b in[_pmg_c+i/16.0 for i in range(int(round((72.0-_pmg_c)*16.0))+1)]);hs=float(pool.get("hist_step",0.25));hh=0.5*hs;aq=list(pool["v_shares"]);d=pool["hist_shells"];assert abs(p_g_shells[0]-p_g_shells[1])<1e-12;p_g=float(p_g_shells[0]);ret_g,cst_g=ret_g_sh[0],cst_g_sh[0];_,_chk_rf=exact_pmf_ccdf(ret_f,540.25,sbf,True);assert max(abs(_chk_rf[w]-ret_f.at_u8(540.25,w,sbf))for w in range(len(_chk_rf)-1))<1e-11;_,_chk_cg=exact_pmf_ccdf(cst_g,664.0,sbg,False,lg,int(sbg//p_g));assert max(abs(_chk_cg[w]-cst_g.survivor_upper_u8(664.0,w,sbg,lg,int(sbg//p_g)))for w in range(len(_chk_cg)-1))<1e-11
 ah=sorted({r[0]for k in range(2)for r in d[k]});V=sorted({r[1]for k in range(2)for r in d[k]});g=sorted({x for bf in ah for x in(bf,bf+hs)});m=sorted({x for bgo in V for x in(bgo,bgo+hs)});an=sorted({x for k in range(2)for r in d[k]if r[3]>0.0 for x in(r[0],r[0]+hs)});ab=sorted({x for k in range(2)for r in d[k]if r[3]>0.0 for x in(r[1],r[1]+hs)});B={x:exact_pmf_ccdf(cst_f,x,None,False)[1]for x in g};ae={x:exact_pmf_ccdf(cst_f,x,sbf,False,lf,int(sbf//p_f))[1]for x in g};h={x:exact_ccdf_2stage_full(cst_f,x,sbf,lf,int(sbf//p_f),f2s_cfg[0],f2s_cfg[1],f2s_cfg[2])for x in g}if f2s_cfg is not None else None;_rf_pt={x:exact_pmf_ccdf(ret_f,x,sbf,True)[1]for x in an};A={x:exact_pmf_ccdf(cst_g,x,None,False,w_min=_tlo-1)[1]for x in m};ad={x:exact_pmf_ccdf(cst_g,x,sbg,False,lg,int(sbg//p_g),w_min=_tlo-1)[1]for x in m};_rg_pt={x:exact_pmf_ccdf(ret_g,x,sbg,True,w_min=_tlo-1)[1]for x in ab};W_F=len(B[g[0]])-2;W_G=len(A[m[0]])-2;_wf_off=W_F+1;_z_f=[0.0]*(W_F+W_G+4);au={}
 for bf in ah:
  sfa=[min(1.0,1.25*(a if a>b else b))for a,b in zip(B[bf],B[bf+hs])];cs=[min(1.0,1.25*(a if a>b else b))for a,b in zip(ae[bf],ae[bf+hs])];c2r=([1.25*(a if a>b else b)for a,b in zip(h[bf],h[bf+hs])][::-1]+[1.25*max(h[bf][0],h[bf+hs][0])]*(W_G+2))if h is not None else None
  if bf in _rf_pt and(bf+hs)in _rf_pt:
   crm=[0.5*(a+b)for a,b in zip(_rf_pt[bf],_rf_pt[bf+hs])];crh=_rf_pt[bf+hs];N=crm[::-1]+[crm[0]]*(W_G+2);O=crh[::-1]+[crh[0]]*(W_G+2)
  else:N=O=_z_f
  ax=stage_b_sp_fn(float(bf+hs),aR);aF=20000.0+ax;P=sfa[::-1]+[sfa[0]]*(W_G+2);av=cs[::-1]+[cs[0]]*(W_G+2);K=[aF*a+b for a,b in zip(P,c2r)]if c2r is not None else [aF*a+c_fbatch*b for a,b in zip(P,av)];qf=min(1.0,2.0*CM.rho_exact((bf+alpha_f)/lf));ef_c=bf+hh+alpha_f;ef_h=bf+hs+alpha_f;au[bf]=(N,O,av,P,K,qf,CM.rho_db(ef_c/lf,ef_c),CM.rho_db(ef_h/lf,ef_h),N[-1],O[-1],av[-1],P[-1],K[-1])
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
 _z_g=(W_G+1,-1,[],[],[0.0]*(W_G+2));at={}
 for bgo in V:
  cca=[min(1.0,a if a>b else b)for a,b in zip(A[bgo],A[bgo+hs])];cs=[min(1.0,a if a>b else b)for a,b in zip(ad[bgo],ad[bgo+hs])];pa=_nz_span([max(0.0,cca[w]-cca[w+1])for w in range(W_G+1)]);pb=_nz_span([max(0.0,cs[w]-cs[w+1])for w in range(W_G+1)])
  if bgo in _rg_pt and(bgo+hs)in _rg_pt:
   crm=[0.5*(a+b)for a,b in zip(_rg_pt[bgo],_rg_pt[bgo+hs])];crh=_rg_pt[bgo+hs];prm=_nz_span([max(0.0,crm[w]-crm[w+1])for w in range(W_G+1)]);prh=_nz_span([max(0.0,crh[w]-crh[w+1])for w in range(W_G+1)])
  else:prm=prh=_z_g
  eg_c=bgo+hh+alpha_g_ge3+1.0+kap2_g;eg_h=bgo+hs+alpha_g_ge3+1.0+kap2_g;at[bgo]=(prm,prh,pa,pb,cca,cs,CM.rho_db(eg_c/lg,eg_c),CM.rho_db(eg_h/lg,eg_h))
 _tgf=lambda x:max(_tlo,min(_thi,max(int(round((x-_slg)/q_g)),128+math.floor(x*_rmg)-248)));aw=set();Z={};U=C=j=L=W=G=Q=J=D=0.0;t=s=o=0.0;l=0.0;q={};p={};sp=_SP;aB=p.get;aJ=aw.__contains__;az=aw.add;ao=Z.get;ay=q.get
 for k in range(2):
  vk=aq[k];ym_k=yr_k=ag=ap=cc_k=aD=X=wk_k=fp_k=0.0
  for _row in d[k]:
   if am:bf,bgo,bgm,wc,wk,_tgu,_dj=_row
   else:bf,bgo,bgm,wc,wk,_tgu=_row;_dj=delta_jw
   if bgm>l:l=bgm
   _pk4=(bf,bgo,_tgu,_dj);_pv=aB(_pk4)
   if _pv is None:
    _tk=(bgo,_tgu)
    if not aJ(_tk):assert _tlo<=_tgu<=_thi and _tgu>=_tgf(bgo)and(128-_tgu)+math.floor((bgo+hs)*_rmg)<=249<=255;az(_tk)
    _pv=[None,None];p[_pk4]=_pv
   _rv,_cv=_pv
   if(wc>0.0 and _rv is None)or(wk>0.0 and _cv is None):
    tjw=_tgu+_dj;_bidx=_wf_off-tjw;f=_tgu if _tgu>=(tjw-W_F)else (tjw-W_F);N,O,cs_r,aE,K,qf,aN,aM,crm0,crh0,cs0,sfa0,aG=au[bf];prm,prh,pa,pb,cca,cs_g,aL,aK=at[bgo];tm1=tjw-1
    if wc>0.0 and _rv is None:
     mlo,mhi,marr,_,msuf=prm;a0=f if f>mlo else mlo
     if a0<=mhi:
      if a0>=tjw:ai=crm0*msuf[a0]
      elif tm1<mhi:ai=sp(marr[a0:tjw],N[_bidx+a0:_wf_off])+crm0*msuf[tjw]
      else:ai=sp(marr[a0:mhi+1],N[_bidx+a0:_bidx+mhi+1])
     else:ai=0.0
     hlo,hhi,harr,_,hsuf=prh;a0=f if f>hlo else hlo
     if a0<=hhi:
      if a0>=tjw:M=crh0*hsuf[a0]
      elif tm1<hhi:M=sp(harr[a0:tjw],O[_bidx+a0:_wf_off])+crh0*hsuf[tjw]
      else:M=sp(harr[a0:hhi+1],O[_bidx+a0:_bidx+hhi+1])
     else:M=0.0
     p_sm=aN*aL;_ysh=aM*aK*M;_rv=(p_sm*ai,p_sm*M,_ysh,_ysh*_ysh,M>0.0,(int(bf),int(bgo),_tgu,_dj));_pv[0]=_rv
    if wk>0.0 and _cv is None:
     alo,ahi,aarr,_,asuf=pa;a0=f if f>alo else alo
     if a0<=ahi:
      if a0>=tjw:peg=sfa0*asuf[a0]
      elif tm1<ahi:peg=sp(aarr[a0:tjw],aE[_bidx+a0:_wf_off])+sfa0*asuf[tjw]
      else:peg=sp(aarr[a0:ahi+1],aE[_bidx+a0:_bidx+ahi+1])
     else:peg=0.0
     blo,bhi,barr,_,bsuf=pb;a0=f if f>blo else blo;_cq=cs_g[_tgu]*qf
     if a0<=bhi:
      if a0>=tjw:y=aG*bsuf[a0];pfb=(cs0*bsuf[a0])if _cq>0.0 else 0.0
      elif tm1<bhi:_bs=barr[a0:tjw];aH=bsuf[tjw];y=sp(_bs,K[_bidx+a0:_wf_off])+aG*aH;pfb=(sp(_bs,cs_r[_bidx+a0:_wf_off])+cs0*aH)if _cq>0.0 else 0.0
      else:_bs=barr[a0:bhi+1];y=sp(_bs,K[_bidx+a0:_bidx+bhi+1]);pfb=sp(_bs,cs_r[_bidx+a0:_bidx+bhi+1])if _cq>0.0 else 0.0
     else:y=pfb=0.0
     aI=pfb if pfb<_cq else _cq;_cv=(peg,y+aI*c_g_extra,cca[_tgu],cca[_tgu-1 if _tgu>0 else 0]);_pv[1]=_cv
   if wc>0.0:
    fp_k+=wc;ym_v,yr_v,_ysh,aP,aA,_ck=_rv;ym_k+=wc*ym_v;yr_k+=wc*yr_v;ag+=wc*_ysh;ap+=wc*aP
    if aA:
     _wsh=vk*wc*_ysh;t+=_wsh*(bf+hh);s+=_wsh*(bgo+hh);o+=_wsh;q[_ck]=ay(_ck,0.0)+_wsh
   if wk>0.0:
    peg,aO,af,aC=_cv;aj=ao(bgm)
    if aj is None:aj=stage_b_sp_fn(float(bgm),aQ);Z[bgm]=aj
    cc_k+=wk*(peg*(6500.0+aj)+aO)
    if af>Q:Q=af
    aD+=wk*af;X+=wk*aC;wk_k+=wk
  assert abs(wk_k-1.0)<1e-9;U+=vk*ym_k;C+=vk*yr_k;j+=vk*ag;L+=vk*cc_k;W+=vk*aD;G+=vk*X;J+=vk*fp_k;D+=(vk*vk)*max(0.0,ap-ag*ag)/float(pool["n_draws_shell"])
 p.clear();au.clear();at.clear();B.clear();ae.clear();A.clear();ad.clear()
 if h is not None:h.clear()
 cst_f._c.clear();cst_f._qc.clear();cst_f._C_geo=None;cst_g._c.clear();cst_g._qc.clear();cst_g._C_geo=None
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
 _rf0_c={};_rf0_p={};_pg0_c={}
 def _get_rf0(x):
  v=_rf0_c.get(x)
  if v is None:
   c=_rf_pt.get(x)
   if c is None:c=exact_pmf_ccdf(ret_f,x,sbf,True)[1]
   v=c[::-1]+[c[0]]*(W_G+2);_rf0_c[x]=v;_rf0_p[x]=[c[0]]*(W_G+2)+c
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
 _w_den_f={};_w_den_g={};_acc_f={};_acc_g={};al={};ak={};R={};S={};_add=_OP.add
 for (bf1,bgo1,tgu,dj),wv in q.items():
  bf_v=float(bf1);bgo_v=float(bgo1);tjw=tgu+dj;_bidx=_wf_off-tjw;a0=tgu if tgu>=(tjw-W_F)else (tjw-W_F)
  if a0>W_G:continue
  u=_get_rf0(bf_v+hs);plo,phi,parr,pnz,_,_,psuf=_get_pg0(bgo_v+hs);aa=a0 if a0>plo else plo
  if aa<=phi:
   if aa>=tjw:r0=u[-1]*psuf[aa]
   elif tjw-1<phi:r0=_SP(parr[aa:tjw],u[_bidx+aa:_wf_off])+u[-1]*psuf[tjw]
   else:r0=_SP(pnz if aa==plo else parr[aa:phi+1],u[_bidx+aa:_bidx+phi+1])
  else:r0=0.0
  if r0>1e-12:
   rf0=al.get(bf_v)
   if rf0 is None:ef=bf_v+hs+alpha_f;rf0=CM.rho_db(ef/lf,ef);al[bf_v]=rf0
   rg0=ak.get(bgo_v)
   if rg0 is None:eg=bgo_v+hs+alpha_g_ge3+1.0+kap2_g;rg0=CM.rho_db(eg/lg,eg);ak[bgo_v]=rg0
   ir0=1.0/r0;wf=wv/rf0;wg=wv/rg0;_w_den_f[bf_v]=_w_den_f.get(bf_v,0.0)+wf;_w_den_g[bgo_v]=_w_den_g.get(bgo_v,0.0)+wg
   if aa<=phi:
    fk=(bf_v,bgo_v,tjw);fd=S.get(fk)
    if fd is None:S[fk]={aa:wf*ir0}
    else:fd[aa]=fd.get(aa,0.0)+wf*ir0
   gk=(bgo_v,bf_v,tjw);gd=R.get(gk)
   if gd is None:R[gk]={a0:wg*ir0}
   else:gd[a0]=gd.get(a0,0.0)+wg*ir0
 z=W_G+1
 for (bf_v,bgo_v,tjw),fd in S.items():
  vf=_acc_f.get(bf_v)
  if vf is None:vf=[0.0]*(W_F+2);_acc_f[bf_v]=vf
  _,phi,_,_,ar,pf,_=_get_pg0(bgo_v+hs)
  if len(fd)==1:
   aa,e=next(iter(fd.items()));hi_w=phi+1
   if aa<=tjw:
    h_le=hi_w if hi_w<=tjw+1 else (tjw+1);j_lo=tjw-h_le+1;j_hi=tjw-aa+1;vf[j_lo:j_hi]=map(_add,vf[j_lo:j_hi],map(e.__mul__,ar[z-h_le:z-aa]))
    if hi_w>h_le:vf[0]+=e*(pf[hi_w]-pf[h_le])
   else:vf[0]+=e*(pf[hi_w]-pf[aa])
  else:
   ks=sorted(fd);e=0.0;nk=len(ks)
   for Y,aa in enumerate(ks):
    e+=fd[aa];hi_w=ks[Y+1]if Y+1<nk else (phi+1)
    if aa<=tjw:
     h_le=hi_w if hi_w<=tjw+1 else (tjw+1);j_lo=tjw-h_le+1;j_hi=tjw-aa+1;vf[j_lo:j_hi]=map(_add,vf[j_lo:j_hi],map(e.__mul__,ar[z-h_le:z-aa]))
     if hi_w>h_le:vf[0]+=e*(pf[hi_w]-pf[h_le])
    else:vf[0]+=e*(pf[hi_w]-pf[aa])
 T={}
 for (bgo_v,bf_v,tjw),gd in R.items():
  vg=_acc_g.get(bgo_v)
  if vg is None:vg=[0.0]*(W_G+1);_acc_g[bgo_v]=vg;T[bgo_v]=[0.0]*(W_G+2)
  vd=T[bgo_v];u=_get_rf0(bf_v+hs);cf0=u[-1];_bidx=_wf_off-tjw;E=tjw if tjw<W_G+1 else W_G+1
  if len(gd)==1:
   a0,e=next(iter(gd.items()))
   if a0<E:vg[a0:E]=map(_add,vg[a0:E],map(e.__mul__,u[_bidx+a0:_bidx+E]))
   t0=a0 if a0>tjw else tjw
   if t0<=W_G:vd[t0]+=e*cf0
  else:
   ks=sorted(gd);e=0.0;nk=len(ks)
   for Y,a0 in enumerate(ks):
    e+=gd[a0];hi_w=ks[Y+1]if Y+1<nk else (W_G+1)
    if a0<E:
     he=hi_w if hi_w<E else E
     vg[a0:he]=map(_add,vg[a0:he],map(e.__mul__,u[_bidx+a0:_bidx+he]))
    t0=a0 if a0>tjw else tjw
    if t0<hi_w:vd[t0]+=e*cf0;vd[hi_w]-=e*cf0
 for bgo_v,vd in T.items():
  vg=_acc_g[bgo_v];ac=0.0
  for wi in range(W_G+1):
   ac+=vd[wi]
   if ac:vg[wi]+=ac
 S.clear();R.clear();_rf_pt.clear();_rg_pt.clear();_rf0_c.clear();_rf0_p.clear();_pg0_c.clear();q.clear()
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
 I=min(_cond_ret_mult("f",b)for b in(p_f+0.02,65.0,68.0,70.0));H=min(_cond_ret_mult("g",b)for b in(p_g+0.02,62.4,65.0,68.0,70.0));return dict(ysum_mid=U,ysum_rethi=C,ysum_strict_hi=j,c_cof_live=L,sga_mean=W,sga_all_m1=G,max_cca=Q,f_prim_tot=J,var_sh_tot=D,max_bg_seen=l,nf_cond_mean=t/o,ng_cond_mean=s/o,ret_mult_f_min=I,ret_mult_g_min=H,ret_2d_single_draw=ret_2d_single_draw,)
def verify_cold_np_3chord_live(tg_u8,delta_jw,adp,is_cnp=True,tf_u8=45):
 import random;assert(not is_cnp)or delta_jw>0;NC=3*128;w=(0,2,-1)if adp else (0,0,0);p=[[tuple(tg_u8[c]+(((r%5)-2+sh)if adp else 0)for c in range(3))for r in range(16)]for sh in w];o=[[tuple(128-t for t in row)for row in ch]for ch in p];l=(16,11,16);S_b1=[0]*NC;S_b2=[[o[0][r][i//128]for i in range(NC)]if r<l[0]else [0]*NC for r in range(24)];rng=random.Random(20261125);h=0;g=0
 for ci,n_act in enumerate(l):
  n_nxt=l[(ci+1)%3];e,bg_cols,bg_nxt=p[ci],o[ci],o[(ci+1)%3];ovh_end=min(24,n_act+7);j=[[0]*(NC//64)for _ in range(n_act)];m=[[[]for _ in range(3)]for _ in range(n_act)];_rb=rng.randbytes;g1=[[(b*55)>>8 for b in _rb(NC)]for _ in range(n_act)];g2=[[(b*35)>>8 for b in _rb(NC)]for _ in range(ovh_end)];f1=[[(b*90)>>8 for b in _rb(NC)]for _ in range(n_act)];f2=[[(b*40)>>8 for b in _rb(NC)]for _ in range(ovh_end)]
  assert all(v==0 for v in S_b1)and all(S_b2[r][i]==bg_cols[r][i//128]for r in range(n_act)for i in range(NC))
  for r in range(ovh_end):
   for i in range(NC):S_b2[r][i]=(S_b2[r][i]+g2[r][i])&255
  for r in range(n_act):
   for i in range(NC):S_b1[i]+=g1[r][i]
   for c in range(3):
    for sub in range(2):
     blk=2*c+sub;mb_w=0
     for jj in range(63,-1,-1):
      idx=64*blk+jj;v=S_b1[idx]+S_b2[r][idx];assert v<=255;S_b1[idx]=0;S_b2[r][idx]=0
      if v&0x80:
       mb_w|=1<<jj
       if is_cnp:m[r][c].append(v-bg_cols[r][c])
     j[r][blk]=mb_w
  for r in range(n_act,ovh_end):S_b2[r]=[0]*NC
  assert all(v==0 for v in S_b1)and all(v==0 for row in S_b2[:ovh_end]for v in row)
  for r in range(ovh_end):
   for i in range(NC):S_b2[r][i]+=f2[r][i]
  for r in range(n_act):
   for i in range(NC):S_b1[i]+=f1[r][i]
   n=[]
   for c in range(3):
    u=bg_nxt[r][c]if r<n_nxt else 0;a=2*c;f,k=j[r][a],j[r][a+1];a+=2;f=f|k
    if f!=0:
     f,k=j[r][a-2],j[r][a-1];gp=0
     for sub,ww in((0,f),(64,k)):
      while ww:
       jj=ww.bit_length()-1;ww^=1<<jj;idx=128*c+sub+jj;sf_u=S_b1[idx]+S_b2[r][idx]
       if is_cnp:
        sg_u=m[r][c][gp];gp+=1;h+=1
        if sf_u+sg_u>=e[r][c]+delta_jw:n.append(idx);g+=1
       elif sf_u>=tf_u8:n.append(idx)
     if is_cnp:assert gp==len(m[r][c])
    for jj in range(128):S_b1[128*c+jj]=0;S_b2[r][128*c+jj]=u
   if is_cnp:q=[i for i in range(NC)if(g1[r][i]+g2[r][i]>=e[r][i//128])and(f1[r][i]+f2[r][i]+g1[r][i]+g2[r][i]>=e[r][i//128]+delta_jw)]
   else:q=[i for i in range(NC)if(g1[r][i]+g2[r][i]>=e[r][i//128])and(f1[r][i]+f2[r][i]>=tf_u8)]
   assert sorted(n)==q
  for r in range(n_act,n_nxt):S_b2[r]=[bg_nxt[r][i//128]for i in range(NC)]
  for r in range(max(n_act,n_nxt),ovh_end):S_b2[r]=[0]*NC
  assert all(v==0 for v in S_b1)and all(S_b2[r][i]==bg_nxt[r][i//128]for r in range(n_nxt)for i in range(NC))and all(v==0 for r in range(max(n_act,n_nxt),ovh_end)for v in S_b2[r])
 assert(not is_cnp)or(0<g<h)
 for w0_e,w1_e in((0,1),(1,0),(1<<63,1),(0,1<<63)):
  mg_e=[w0_e,w1_e];t_g0=tg_u8[0];t_jw=t_g0+delta_jw;gv_e=[];sf_e=[0]*128;s=[]
  for sub,ww in((0,w0_e),(64,w1_e)):
   for jj in range(63,-1,-1):
    if(ww>>jj)&1:
     idx=sub+jj;sg_v=t_g0+5;sf_e[idx]=delta_jw if(idx&1)==0 else max(0,delta_jw-10);gv_e.append(sg_v)
     if(sf_e[idx]+sg_v>=t_jw)if is_cnp else (sf_e[idx]>=tf_u8):s.append(idx)
  d=0;x0_r,x1_r=mg_e[d],mg_e[d+1];d+=2;x0_r=x0_r|x1_r
  if w0_e==0 and w1_e!=0:assert x0_r==w1_e and x0_r!=w0_e
  assert x0_r!=0;x0_r,x1_r=mg_e[d-2],mg_e[d-1];assert x0_r==w0_e and x1_r==w1_e and d==2;gp_e=0;got_e=[]
  for sub,ww in((0,x0_r),(64,x1_r)):
   while ww:
    jj=ww.bit_length()-1;ww^=1<<jj;idx=sub+jj
    if is_cnp:
     sg_v=gv_e[gp_e];gp_e+=1
     if sf_e[idx]+sg_v>=t_jw:got_e.append(idx)
    elif sf_e[idx]>=tf_u8:got_e.append(idx)
  assert gp_e==len(gv_e)and sorted(got_e)==sorted(s)
  if w0_e==0:assert all(idx>=64 for idx in got_e)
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
  C=0;Z=0;pc=0;st=0;np=len(P)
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
    ak,ab,ao,as_=t[3];a=R[ab]if ak==0 else ((R[ab]+ao)&m64 if ak==1 else (R[ab]+((R[ao]<<as_)&m64))&m64)
    if t[1]<32:R[t[1]]=mem[a]
    if t[2]<32:R[t[2]]=mem[a+8]
    if t[5]:R[t[4]]=(R[t[4]]+t[5])&m64
   elif op==3:
    ak,ab,ao,as_=t[3];a=R[ab]if ak==0 else ((R[ab]+ao)&m64 if ak==1 else (R[ab]+((R[ao]<<as_)&m64))&m64);mem[a]=R[t[1]];mem[a+8]=R[t[2]]
    if t[5]:R[t[4]]=(R[t[4]]+t[5])&m64
   elif op==7:
    ak,ab,ao,as_=t[2];a=R[ab]if ak==0 else ((R[ab]+ao)&m64 if ak==1 else (R[ab]+((R[ao]<<as_)&m64))&m64)
    if t[1]<32:R[t[1]]=mem[a]
    if t[4]:R[t[3]]=(R[t[3]]+t[4])&m64
   elif op==8:
    ak,ab,ao,as_=t[2];a=R[ab]if ak==0 else ((R[ab]+ao)&m64 if ak==1 else (R[ab]+((R[ao]<<as_)&m64))&m64);mem[a]=R[t[1]]
    if t[4]:R[t[3]]=(R[t[3]]+t[4])&m64
   elif op==9:
    ak,ab,ao,as_=t[2];a=R[ab]if ak==0 else ((R[ab]+ao)&m64 if ak==1 else (R[ab]+((R[ao]<<as_)&m64))&m64);mem[a]=(mem.get(a,0)+R[t[1]])&m64
    if t[4]:R[t[3]]=(R[t[3]]+t[4])&m64
   elif op==4:
    ak,ab,ao,as_=t[2];a=R[ab]if ak==0 else ((R[ab]+ao)&m64 if ak==1 else (R[ab]+((R[ao]<<as_)&m64))&m64);assert(a&63)==0;r0=t[1]
    for _j in range(8):R[r0+_j]=mem[a+8*_j]
   elif op==5:
    ak,ab,ao,as_=t[2];a=R[ab]if ak==0 else ((R[ab]+ao)&m64 if ak==1 else (R[ab]+((R[ao]<<as_)&m64))&m64);assert(a&63)==0;r0=t[1]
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
 blks={nm:ex_blk(nm)for nm in("rev_b2_build_subchord_hdr","rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8","rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8","rev_build_prefix_u64_8x","rev_b2_memset_ff_u64","unit_run_4vec4_z12","unit_run_4vec4_neg_z12","row_fold6_a3_z12","row_fold6_a2_z12","row_fold6_a1_z12","row_fold6_a0_z12","row_fold6_store_z12","row_horner_u_mul_z12","row_red5_mid_z12","row_red5_pos_z12")}
 for nm,eo in(("rev_b2_build_hist_w1_stadd",44),("rev_b2_build_scatter_w1_u8",44),("rev_b2_build_hist_u8_stadd",52),("rev_b2_build_scatter_r1_u8",52),("rev_build_prefix_u64_8x",90),("rev_b2_memset_ff_u64",18),("unit_run_4vec4_z12",102),("unit_run_4vec4_neg_z12",102),("row_fold6_a3_z12",19),("row_fold6_a2_z12",19),("row_fold6_a1_z12",19),("row_fold6_a0_z12",19),("row_fold6_store_z12",2),("row_horner_u_mul_z12",17),("row_red5_mid_z12",30),("row_red5_pos_z12",40)):
  assert len([l for l in blks[nm]if not l.endswith(":")])==eo
 for wb,hn,sn in((1,"rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8"),(8,"rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8")):
  pm=97 if wb==1 else 251;nb=pm if wb==1 else (pm+7)//8;nbp=((nb+63)//64)*64;ds=37;pms=pm-ds;k0=13;ni=16;PBASE,e,h=0x10000,0x20000,0x40000;mem={}
  for i in range(nbp+2):mem[PBASE+8*i]=0xdeadbeef
  Rm,_=run_a64(blks["rev_b2_memset_ff_u64"],{**{f"x{j}":0 for j in range(8)},"x19":PBASE,"x20":8*nbp},mem,{"x_slot":"x19","x_cnt":"x20"});assert Rm["x20"]==0 and all(mem[PBASE+8*i]==0 for i in range(nbp));o,n=0x8000,0x9000;mem[o]=(1<<20)|(ni<<10)|5;mem[n+40]=k0;r={"x_sc":"x19","x_tab0":"x20","x_k":"x21","x_kbase":"x22","x_p":"x23","x_cnt":"x24","x_d":"x25","x_d4":"x26","x_d2":"x27","x_pms":"x28","x_pms4":"x16","x_pms2":"x17"};rm_h={"x_d":"x25","x_pms":"x28","x_kbuf":"x12","x_hist":"x13","x_eight":"x14","x_cnt":"x24"};R,_=run_a64(blks["rev_b2_build_subchord_hdr"]+["mov x7, x21","subs x24, x24, #8"]+blks[hn],{"x19":o,"x20":n,"x22":0,"x23":pm,"x26":ds,"x27":1,"x16":pms,"x17":pm-1,"x12":e,"x13":PBASE,"x14":8},mem,{**r,**rm_h});assert R["x12"]==e+8*ni and R["x7"]<pm and R["x25"]==ds and R["x28"]==pms;rm_p={"x_pos":"x20","x_cnt":"x22"};Rp,_=run_a64(blks["rev_build_prefix_u64_8x"],{"x20":PBASE,"x8":h,"x22":nbp},mem,rm_p);assert Rp["x8"]==h+8*ni and Rp["x22"]==0;off0={i:mem[PBASE+8*i]for i in range(nb)};om0=(2<<55)|100;rm_s={"x_kbuf":"x19","x_pos":"x20","x_om":"x21","x_cnt":"x22"};R2,_=run_a64(blks[sn],{"x19":e,"x20":PBASE,"x21":om0,"x22":ni},mem,rm_s);assert R2["x21"]==om0+ni and R2["x22"]==0 and mem[PBASE+8*(nb-1)]==h+8*ni;kref=k0
  for i in range(ni):
   kref=(kref-pms)if kref>=pms else (kref+ds);assert mem[e+8*i]==kref;bi=kref if wb==1 else (kref>>3);rc=((kref&63)<<58)|(om0+i);assert(rc>>57)&1==0 and rc in[mem[a]for a in range(off0[bi],mem[PBASE+8*bi],8)]
 d=random.Random(20261202);f,p=0x50000,0x60000;umem={};vecs=[]
 for ci in range(32):
  v0,v1=d.randrange(r_bls),d.randrange(r_bls);vecs.append((v0,v1))
  for j in range(4):umem[f+ci*512+8*j]=(v0>>(64*j))&M64;umem[f+ci*512+32+8*j]=(v1>>(64*j))&M64
 cols=[d.randrange(32)for _ in range(16)]
 for idx,ci in enumerate(cols):umem[p+8*idx]=ci*512
 for neg,bnm in((False,"unit_run_4vec4_z12"),(True,"unit_run_4vec4_neg_z12")):
  a0=d.randint(-(1<<270),1<<270);a1=d.randint(-(1<<270),1<<270);st0={"x19":p,"x20":len(cols)-8,"x21":f}
  for j in range(5):st0[f"x{8+j}"]=(a0>>(64*j))&M64;st0[f"x{13+j}"]=(a1>>(64*j))&M64
  Ru,_=run_a64(blks[bnm],st0,umem,{});g0=sum(Ru[f"x{8+j}"]<<(64*j)for j in range(5));g1=sum(Ru[f"x{13+j}"]<<(64*j)for j in range(5))
  if g0>=(1<<319):g0-=(1<<320)
  if g1>=(1<<319):g1-=(1<<320)
  e0=a0+(-1 if neg else 1)*sum(vecs[c][0]for c in cols);e1=a1+(-1 if neg else 1)*sum(vecs[c][1]for c in cols);assert g0==e0 and g1==e1
 secs={s:[l for l in blks[f"row_fold6_{s}_z12"]if not l.endswith(":")]for s in("a3","a2","a1","a0","store")}
 seq=secs["a3"]+blks["row_red5_mid_z12"]+secs["a2"]+blks["row_horner_u_mul_z12"]+blks["row_red5_mid_z12"]+secs["a1"]+blks["row_horner_u_mul_z12"]+blks["row_red5_pos_z12"]+secs["a0"]+blks["row_horner_u_mul_z12"]+blks["row_red5_pos_z12"]+secs["store"];assert len(seq)==269;mu=((1<<319)//r_bls)-(1<<64);BI=(1<<23)*r_bls;rl=[(r_bls>>(64*j))&M64 for j in range(4)];bl=[(BI>>(64*j))&M64 for j in range(5)];assert(r_bls-1)*u_abs+2*BI<0.7430*(1<<319)and(float(1<<255)/r_bls)+0.7430+1.0<3.0;wm=4096*255*(r_bls-1);rng=random.Random(20261129);cs=[[0]*6,[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1],[-1]*6,[r_bls-1]*6,[-(r_bls-1)]*6,[wm]*6,[-wm]*6,[wm,-wm,wm,-wm,wm,-wm],[-wm,wm,-wm,wm,-wm,wm],[wm,0,0,0,-wm,0],[0,wm,0,0,0,-wm]];cs+=[[rng.randint(-wm,wm)for _ in range(6)]for _ in range(56)];rm_c={"x_b":"x20","x_r":"x21","x_mu":"x26","x_u":"x27","x_out":"x28"};z_prod=(-u_abs)%r_bls
 for B in cs:
  mem={};q,g,OBASE=0x1000,0x2000,0x3000
  for k in range(6):
   for j in range(5):mem[q+40*k+8*j]=(B[k]>>(64*j))&M64
  for j in range(4):mem[g+8*j]=rl[j]
  for j in range(5):mem[g+32+8*j]=bl[j]
  R0={"x20":q,"x21":g,"x22":rl[0],"x23":rl[1],"x24":rl[2],"x25":rl[3],"x26":mu,"x27":u_abs,"x28":OBASE};_,mem=run_a64(seq,R0,mem,rm_c);got=sum(mem[OBASE+8*j]<<(64*j)for j in range(4));ref=sum(B[k]*pow(z_prod,k,r_bls)for k in range(6))%r_bls;assert got==ref
 return dict(dense_build_a64_emu_ok=True,horner_269op_a64_emu_cases=70,chi_eq_u_bls_exact=True,ok=True)
from ls64_ntt_verifiers import verify_b1a_ls64_live
def slab_map_disjoint():
 iv=[(c<<58,(c<<58)+(1<<57))for c in range(64)]+[((c<<58)+(1<<57),(c+1)<<58)for c in range(9)]+[((9<<58)+(1<<57),(9<<58)+(1<<57)+(1<<24))];iv.sort();assert len(iv)==74 and all(a%64==0 and 0<=a<b<=1<<64 for a,b in iv)and all(iv[i][1]<=iv[i+1][0]for i in range(len(iv)-1));return True
def check_doc_code_sync(root,led,op,cl,dres=None,p2_live=None,pool=None):
 root=Path(root);e=("proof.md","STORAGE.md","RANK-BRIDGE.md","ADAPTIVE.md","DESCENT.md","KERNELS.md","KERNELS_LA.md","KERNELS_NTT.md","submission.json");docs={nm:(root/nm).read_text()for nm in e};proof,a,rbridge,adaptive,descent,b,kla,kntt,sub_txt=[docs[nm]for nm in e];sc=json.loads(sub_txt)["claims"][0]["score"];assert F(int(sc["numerator"]),int(sc["denominator"]))==F(led["claim_p"]);assert led["claim_p"]in proof and led["claim_p"]in sub_txt;assert led["exp_run_claim"]in proof and led["exp_run_claim"]in sub_txt;assert str(led["K_gate"])in proof and str(led["K_gate"])in sub_txt;assert led["p_floor"]in proof and led["p_floor"]in sub_txt;assert led.get("track_claim")==led["claim_p"];assert led.get("p_cold_target","0.39")in proof and led.get("p_cold_target","0.39")in sub_txt;assert f"{op['lf']:.2f}"in proof and f"{op['lg']:.2f}"in proof;assert f"{cl['c_cof_2d_upper_live']:.5f}"in proof and f"{cl['c_cof_2d_upper_live']:.5f}"in kla and f"{cl['c_cof_2d_upper_live']:.5f}"in sub_txt
 assert"[77.00]"in proof and"[77.00]"in kla and"[77.00]"in sub_txt;assert f"{cl['band_u']:.4f}"in proof and f"{cl['band_mem_eib']:.3f} EiB"in proof and f"{cl['band_mem_eib']:.3f} EiB"in a;assert f"{cl['la_u']:.4f}"in proof;assert f"{cl['slab_owner_eib']:.3f}"in a and f"{cl['slab_owner_eib']:.3f}"in b;assert f"{cl['pt_own_frac']:.4f}"in a and"524,288"in a and"524,288"in proof;assert f"{cl['L_max_shells'][0]:.2f}"in b and f"{cl['L_max_shells'][0]:.2f}"in proof;assert f"{cl['ret_mult_f_min']:.5f}"in proof and f"{cl['ret_mult_g_min']:.5f}"in proof and f"{cl['log2_rels_2se_live']:.6f}"in proof;assert f"{cl['ret_mult_f_min']:.5f}"in descent and f"{cl['ret_mult_g_min']:.5f}"in descent and f"{cl['log2_rels_2se_live']:.6f}"in descent;assert f"{op['lf']:.2f}"in descent and f"{op['lg']:.2f}"in descent;assert"5.592 EiB"in a and"5.592 EiB"in proof and"5.592 EiB"in kla
 if pool is not None:assert f"{pool['se_y_bits']:.5f}"in proof
 assert"ld64b x0, [x16]"in b and"st64b x0, [x16]"in b and"ld64b x0, [x20]"in kntt and"st64b x0, [x10]"in kntt and"ntt_unpack56_ls64"in kntt and"ntt_crt3_garner56"in kntt and"ntt_repack56_ls64"in kntt and"ntt_unpack48_ls64"in kntt and"ntt_crt3_garner48"in kntt and"ntt_repack48_ls64"in kntt and"LD64B"in proof and"ST64B"in proof;assert"0.5311"in b and"0.5311"in proof and f"{cl['ipc_tot']:.4f}"in proof and f"{cl['ipc_tot']:.4f}"in sub_txt and f"{cl['ipc_sieve']:.4f}"in proof;assert f"{cl['m1a_bld_eib']:.3f} EiB"in a and f"{cl['m2_rot_bld_eib']:.3f} EiB"in a and f"{cl['m2_rot_bld_eib']:.3f} EiB"in b and f"{cl['m2_rot_bld_eib']:.3f} EiB"in proof and f"{cl['m2_w8_bld_eib']:.3f} EiB"in a and f"{cl['max_1own_bld_eib']:.3f} EiB"in a;assert"0.000001284"in proof and"0.000001650"in proof and"0.827885"in proof and"8.6474"in proof and"8.6474"in kla and"11.2013"in proof and"11.2013"in kla and"9.22"in proof and"9.22"in kla and"15.88"in proof and"15.88"in kla and"7.824 EiB"in a and"0.592 EiB"in a and"0.592 EiB"in kla and"83.4371"in proof and"83.4371"in kla and"83.4371"in sub_txt and"905,269,600"in proof and"MONT8 = 900"in proof and"20/20"in proof and"10/10"in proof;assert"0.00000550"in proof and"0.00000880"in proof and"1.397e-7"in proof and"1.397e-7"in rbridge and"texc = 6"in proof and"t_mid_lo = 0.70"in proof and"K_cap = 2.20"in proof and"BIN = 5"in proof and"0.032"in descent
 if p2_live is not None:
  g=p2_live["l1_geom_live"];assert g["rounding_cell_exact_cover_ok"]is True;assert f"{g['E_q_exact_256']:.6f}"in proof and f"{g['R_cov_shells'][0]:.2f}"in proof
 if dres is not None:
  d=f"{dres['phi_tree']:.6f}";eb_s=f"{dres['e_boot_runs_phi_ub']:.6f}";tg_s=str(dres["ecm_1rung_targets"]);iv_s=f"{dres['ecm_1rung_intervals']:,}";assert d in adaptive and d in descent and d in proof and d in sub_txt and eb_s in adaptive and eb_s in descent and eb_s in proof and eb_s in sub_txt and tg_s in proof and tg_s in descent and iv_s in proof and iv_s in descent;mf_s,mg_s=f"{dres['descent_miss_f_min_ratio']:.4f}x",f"{dres['descent_miss_min_ratio']:.4f}x";assert mf_s in proof and mf_s in descent and mg_s in proof and mg_s in descent;hc_s=f"{dres['hea_surv_analytic']['min_side_cushion']:.3f}";eb8=f"{dres['e_boot_runs_exact']:.8f}";cd2=f"{dres['c_det_one_exact']:.2f}";assert hc_s in proof and hc_s in descent and hc_s in adaptive and f"max_R_used = {dres['max_R_used']}"in proof and eb8 in proof and cd2 in adaptive and cd2 in descent
 assert all(t in proof and t in rbridge for t in("4.2825x","5.3324x","4.7182x","0.4298x","0.4962x","0.2128x","0.8054x","0.0602x","0.0006x","0.0038x","177/177","774/774","0.82224","8.8927"))and all(t in adaptive for t in("8.007x","2.96x","0.01487","0.02952","0.01258","1.1949","1.3131","1.1432","1.3050"));assert all(t in proof and t in adaptive and t in descent for t in("E_16(R_gram)","deg-(24, 24)","CANTELLI_F0 = 2.5","CANTELLI_KEX = 0.009","K_BACKTRACK = 2","C_CORR = 2.0","MU_MIN = 1100.0","1129.48","0.011109","0.466062","0.119107","c_det_one = 1308","99.965652","0.4824","0.6249","0.9778","1.2120","1.1682","1.2892","0.007462","0.005974","0.00652","0.00864","2^{-48}","2^{-53.43}","0.00614","300/300","UDUP_NODE = 0.55","MODEA_B7700_7800_LX6925_CE032_E16_NTT3_CANTELLI_F25_K9E3_KBT2_CCORR20_MU1100","exploratory-v1"))and all(t in sub_txt for t in("E_16(R_gram)","1129.48","0.011109","99.965652","0.4824","0.6249","0.9778","1.2120","1.1682","1.2892","0.005974","0.00864","2^-53.43","1308","300/300","0.8054x"))and"E_16(R_gram)"in kla and"E16_COUNT_LO = 0.95"in adaptive and"E16_COUNT_LO = 0.95"in descent and"104"in proof and"104"in b
 import base64 as _b64,lzma as _lz;c=("-arch arm64",)+tuple(json.loads(_lz.decompress(_b64.b85decode("{Wp48S^xk9=GL@E0stWa761SMbT8$j;1<mYj9maNh=KzDP|gHyxf0p^4I9>Fp=2N2pH>xRkfUEYtjBw;<9ZsMNnn9cm^~VZjbMH|C{Jt*d^#@za-wlK!72Mg04}zeu<n!Z<%IN7Q{oeLwq=(2JWr()=)KxU1S7D?`8nuPU$05n)wF}^l@_6|rv*6csdPq<)avr<#R(4!sqrB6*WZ;kw0Th;&CC8Fc+7FoCi!ROoQ6hhNiPHm-AKEZv9v!l=u4=M{uA?zFE2x}0CmoV(4er8PTC3~j;`62e5rZ*I4*E~G{lR&r~j*r_`-AL>&8BR&{W6)sU4ISHVZ51GTr;f$frx1CG$XJ+{w&%?edlle95Ff1o<W?uMR-IjGGe;OtrM?u)nAI-<%CFws=pShQB0&QBWn@7u_=lZt{w4uCxpC#{$>1{AhHD7J*7(Rd3}yJmFfP=~|yP`cYY8M@c5j<I?)t&VsA<-tb^(eBV1|Vf6fkiEgsH6U;#Z!If>g=epkRjwY7pV@T1c#kX9)5yOGSkO{bEfszNyH0Go2H0H+b?(Y1X%RMLsEhRruD~A*&q(9S6@?#^Zvt!1XU&^<#sGDfr#{vlzx}8f{JFg(YX{6)Ho8a<%Njmsr2)G->>27{Iq@LWg;ijS06(@6`CPo_);AT8oE7w-c-hm2!M3s4C(85aKWMTf3zx6?pIWC@UmLldSq))v?Is0$MOPK}ChVg=^-wga)Kqb6^?<VnZ14OogW8#`!cmbBv_JNiu7Nn6!)>Hw#w#^ZP2F_L~%$8x@I!OlrS27GAg%z)}vQuIJp(alu%jFTj=y}Z(1^O6BZ~TCp$R$!vW362An3ZyXvC%<Y&SZ<?V7-#PAKa@fhQk~azKTHL&v3ERnBKo6ug8;FFFZ*Obn%mikl{$dJpLnzN;s#wP2Y38!J4|0ViArVq1B3+>jOk7ZEz{!)M~=nJ^>n16&T>`FJHLIQFsF+zYTd@SwFJYbf6_t)YPDlh-2^fgf_U4kr@%@(5$m8<FT)Ey@p0}aC~;buE}?)yEr_0Bl$`Sq~)1i+Dz2d`LRn7l)@;2k-TFUf|h2*M${c5vV^i>Qv_WpCgut(lXiPn8!)IAy+F}kAJ6kftf-6B6b$3JIv6KQ5MNWe-hEvHX^^twNV2z+*y-~Kzse<%RYHFjaHKYv4aYbOj+2sxc{bYd>O|M=U-W{cFFO^c9=OPjmyQe{8ImMXG$#?rm=HCdaNG=uf=)lHxV}G+dpFt~2Oi^)E{*vJTt(3p2EZF^p73&x#5+_Ahs~5x&l$^(<b7&j87Nc#8HP!~WqWKH!@TLCtV~BoG3P(FM;m=BnhAcdMv0xTu|r$gBf92OOw=!pg0wtrwnFsGi7|}FDuhJ-21zDPQJ$-Q&9yS_QC6|Il0ZCsNmLho1fe-0sNi@>CA@@UCbeEMlLXRiM&l$s9weJ26p55W2Xd+~(`8+4sBo}~9X{4@&gyW3xC7sK3RUgeUH<QeXC%Zy9~P3ZCO$hbExbSkCS8_oG0X~<p(SC_?ukh{AV4uu<{HI;Hu|;<@ES7)@*|}_Kh2g*W0@lkh3G%<NJHWZoy^KNrL0-ZlE+x*Rx$A<S0_sg&03$D@{&0&W~IdRi?uQN)6X9cux^lP_cdB#)#f!pI0FDInaB2aYT}B{g~la|{&r&!*;AesX|VlocGL3w<KaLf(BbehgH0uIPKGFTJl=!_z5tR%2y)9MP-baFf)3wG*f)CoRaiXEGM4Lfb*Q-CQML7!bG$OLLO2aUm{A-)HUOb}Wb6v^D*BXdSdFErk~&I<JjoGlYXlgxlgEU_QWEm5BE?KEp_MRd6Z1W!t}+4SVINyW>bp(4+cDh55S#DLK8@;LZ<D&kxjR$-B(elc&L{0TZ7I{P0IAWOtvL&T{A8rwrwX<n*&GsYcxOr*E~lI}F^<_P2#X*M+mJLP7)W10a}@2Hb9coqWc?>cd<MG-+<0%?@7LmecBGv*zz4Q>I>W7`KK5i|&y4jEw)=T1_tWJ4Lf|aGgTvB-bUYl~R1Lnz$d(_A?O<Oa8m_>&@|g0l&>UY>?(}ZRzeg>UGDGKZJpfeuaie8$`N(&6aqo{^nN@|832z`&?)t}D09(3dVhz>7geWa>Wn5FnQlNRigco@xoLX{q&A4Ea;2+VF*Y@8O(87XYFgkfOC>?@0_Op^D719y=2HfQ%tnb<d_w!EK`<=Nj)t*Faqa%}9{9d1w8Q|h8JQj@Yn`h-3$fR#CExnOx*)%U~cvLPu{Ba{iXv=0~AEph}23Ti#Vv>OKsM_<(Cwv_od8_$%e)+5=spYVlWrEcyQD!dFd4_jE|6)HNpFMNGS#Tzli1h+Xju$KOfEupvn8KXmZl5kzE>u_--k@v1hv!|TWRudLck=P&ucR0GNR?d_b7YzMvjrJ6tW8jq?dYry{6smY#NBCG5J)(V&Tx%ZBz_7mc#ZMGB|PCsIgHNMMi@^XCvs+p$3vbaM4L$5^@@^8phuA@gDI%aT~NPVO;~xdnIsh4>}yg1+zjx%zbY%rIlE*RTa}4?w-%RY8v%)yntp`mhf0%dQQd#uF5z9yS_lkMC1q1Vn_1K7xpIU>J>ct|E10wvLipt`-G?mvRL;kTUa0A5O-cPuG@UP56Osp_D~^XMWv7KJ$|@LOuv5QY=`O8XkLHwlJ#e4HrQD>>YS>@QGW(!31PM{cen8LaJVD8)6Q_(MJ-Z7&7J=u<keQ8U%p^Gi4ramq8N~N|V1r(2eA}$R(B&IN{{~>#(<SuZ!D@!d@z9(jqPirqg{9gN;gw-uIb$zoeK`HX0SWyy1i<lOWYXvvKS(P<KyHJ3PA32WGBt~JNsyUD00F2G&Mg1{>b0HCvBYQl0ssI200dcD")).decode()))
 for fn,txt in docs.items():
  for tok in c:assert tok not in txt,f"stale token {tok!r} in {fn}"
  assert re.search(r"\brbit\b",txt,re.I)is None
 for tok in("2e59ff13","3ca137d5","d854875f","a48dde93","52664038","de46f228","a1d2e1bc","8ed5840d","b47f3530","e9a21f56","a120f898","byte-identical","baseline","prior version"):
  assert tok not in sub_txt.lower()
 return dict(docs_checked=len(docs),stale_tokens_checked=len(c),sync_ok=True)
