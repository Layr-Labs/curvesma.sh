import functools,json,math,re;from fractions import Fraction as F;from pathlib import Path;_SP=math.sumprod;_CM_MOD=None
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
@functools.lru_cache(maxsize=512)
def _ntt3_1d_exact_k(N):
 CM=_get_cm();return CM.ntt3_F(N),CM.ntt3_F_rt_cached(N),N
@functools.lru_cache(maxsize=1024)
def _ntt3_2d_56b_opt_hi(m64):
 CM=_get_cm();NP=CM.NTT3_PROD;LIM=3*(1<<49);best=(1e30,1e30,0)
 for bits,lim_p in((56,((1<<56)-1)**2),(48,((1<<48)-1)**2)):
  mb=(m64*64+bits-1)//bits
  if mb*lim_p>=NP:continue
  if mb<=LIM:
   b0=_best_1d_ntt3(mb,LIM)
   if b0 and b0[0]*lim_p<NP:
    N,kn,r3=b0;c_s=float(N)*(27.50*kn+(16.0 if(kn&1)else 0.0)+(86.0 if r3 else 0.0)+(96.0 if N>(1<<26)else 0.0)+168.0);c_r=float(N)*(27.90*kn+(20.0 if(kn&1)else 0.0)+(90.0 if r3 else 0.0)+(96.0 if N>(1<<26)else 0.0)+288.0)
    if c_s<best[0]:best=(c_s,c_r,N)
  Lb=(mb+1)>>1;k_tot=max(4,(Lb-1).bit_length())
  for k1 in range(max(2,k_tot//2-2),min(49,k_tot//2+3)):
   k1n=k1+1
   if k1n>49:continue
   N1=1<<k1n;K2=(Lb+(1<<k1)-1)>>k1;b2=_best_1d_ntt3(K2<<1,LIM)
   if not b2:continue
   N2,k2n,r3_2=b2
   if(N1*N2)*lim_p>=NP:continue
   c_r=27.50*k1n+(16.0 if(k1n&1)else 0.0)+(96.0 if N1>(1<<26)else 0.0);c_c=27.50*k2n+(16.0 if(k2n&1)else 0.0)+(86.0 if r3_2 else 0.0)+(96.0 if N2>(1<<26)else 0.0);cost=float(N1*N2)*(c_r+c_c+200.0);cr_rt=27.90*k1n+(20.0 if(k1n&1)else 0.0)+(96.0 if N1>(1<<26)else 0.0);cc_rt=27.90*k2n+(20.0 if(k2n&1)else 0.0)+(90.0 if r3_2 else 0.0)+(96.0 if N2>(1<<26)else 0.0);cost_rt=float(N1*N2)*(cr_rt+cc_rt+336.0)
   if cost<best[0]:best=(cost,cost_rt,N1*N2)
 assert best[0]<1e29;return best
def _ntt3_2d_56b_opt_i(m64):
 if m64<=256:
  CM=_get_cm();return CM.ntt3_F(m64),CM.ntt3_F_rt_cached(m64),CM.ntt3_mtot_1d(m64)
 if m64<=(1<<49):
  k=(m64-1).bit_length();n3=3*(1<<(k-2));return _ntt3_1d_exact_k(n3 if n3>=m64 else(1<<k))
 return _ntt3_2d_56b_opt_hi(m64)
def _ntt3_2d_56b_opt(M_prod_64):return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))
def ntt3_2d_56b_F(M_prod_64):
 return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))[0]
def ntt3_2d_56b_mtot(M_prod_64):
 return _ntt3_2d_56b_opt_i(math.ceil(max(M_prod_64,1.0)))[2]
@functools.lru_cache(None)
def gbatch_ntt3_2d_info(pbits,leaf=9,c_leaf=32768.0,l_top=0):
 CM=_get_cm();SP=math.ceil(pbits/64.0);best=(1e30,1,1,0.0)
 for kg in range(1,65):
  sl=kg*leaf;L=max(1,math.ceil(math.log2((SP+1)/sl)));G=L+4;n=lambda j:sl*(1<<j);PT=RT=mem_c=0.0
  for j in range(1,L+1):
   nj1=n(j-1);nj=n(j);pt_r=2*nj1;rt_r=nj+G+2;c_pt,_,m_pt=_ntt3_2d_56b_opt_i(pt_r);x_pt=32.0*m_pt if j>L-l_top else 0.0;PT+=(1<<(L-j))*(c_pt+x_pt+4.0*nj1);c_rt_s,c_rt_c,m_rt=_ntt3_2d_56b_opt_i(rt_r);x_rt=32.0*m_rt if j>L-l_top else 0.0;cr_c=c_rt_c+x_rt+max(0.0,c_rt_s-c_pt);c_un,_,m_un=_ntt3_2d_56b_opt_i(nj+G);cr_u=(5.0/3.0)*(c_un+(32.0*m_un if j>L-l_top else 0.0))
   if cr_c<cr_u:
    RT+=(1<<(L-j))*(cr_c+4.0*(nj1+G));mem_c+=(1<<(L-j))*2.0*3.0*m_rt*8.0
   else:RT+=(1<<(L-j))*(cr_u+4.0*(nj1+G))
  c_root,_,m_root=_ntt3_2d_56b_opt_i(2*(max(SP,n(L))+G));x_root=32.0*m_root if l_top>0 else 0.0;tot=(PT+RT+3.0*(c_root+x_root))/(kg*(1<<L))+CM.micro_tree_ntt3(kg,leaf)/kg+c_leaf
  if tot<best[0]:best=(tot,kg,L,mem_c)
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
  prod_v,left,right=node
  if left is None:
   e=0
   while S%prod_v==0:
    S//=prod_v;e+=1
   assert S==1 and e>=1;out[prod_v]=e;return
  g_l=math.gcd(S,left[0]%S);S_l,S_r=g_l,S//g_l
  while(g2:=math.gcd(S_l,S_r))>1:
   S_l*=g2;S_r//=g2
  assert S_l*S_r==S and math.gcd(S_l,S_r)==1;split(S_l,left,out);split(S_r,right,out)
 for N,exp_f,exp_r in((2**4*17**3*31**2*97*251*1009*10007,{2:4,17:3,31:2,97:1,251:1},1009*10007),(3**5*19**4*131**2*241*65537,{3:5,19:4,131:2,241:1},65537),(1009*65537,{},1009*65537),):
  S0=math.gcd(N,P_hi%N);rem=N//S0
  while(g2:=math.gcd(S0,rem))>1:
   S0*=g2;rem//=g2
  assert S0*rem==N and math.gcd(rem,P_hi)==1 and rem==exp_r;got={};split(S0,tree,got);assert got==exp_f;chk=rem
  for p,e in got.items():chk*=p**e
  assert chk==N
 return True
def band_split_2d_ntt3_cost(p_f=48.0,p_g=None,n_rels_upper=2.0**63.790,kh_f=0.057,kh_g=0.0725):
 import cm_models as CM;assert _verify_binary_split_prime_tree_live()
 c_tdiv16=6542.0*(6.0*(10.0+12.0)+48.0);c_gcd_768=10.0*CM.MONT5*((12.0/5.0)**2);pbits_48=1.01*(2.0**48.0)/CM.LN2;H48=math.ceil(math.log2(1.25506*(2.0**48.0)/(48.0*CM.LN2)));sp48=math.ceil(pbits_48/64.0)
 if p_g is None:
  pbits_f=1.01*(2.0**p_f)/CM.LN2;pbits_g=pbits_f;Hf=Hg=math.ceil(math.log2(1.25506*(2.0**p_f)/(p_f*CM.LN2)));c_f0=gbatch_ntt3_2d(pbits_f,leaf=10,c_leaf=32768.0);c_g0=gbatch_ntt3_2d(pbits_g,leaf=12,c_leaf=32768.0);c_tree_per_rel=c_f0+c_g0+14.0*c_gcd_768
  for h in range(Hf):pb_h=max(1024.0,pbits_f/(2.0**(h+1)));c_tree_per_rel+=40.0*(gbatch_ntt3_2d(pb_h,leaf=10,c_leaf=32768.0)+7.0*c_gcd_768)
  for h in range(Hg):pb_h=max(1024.0,pbits_g/(2.0**(h+1)));c_tree_per_rel+=48.0*(gbatch_ntt3_2d(pb_h,leaf=12,c_leaf=32768.0)+7.0*c_gcd_768)
  spf=math.ceil(pbits_f/64.0);spg=math.ceil(pbits_g/64.0);c_build_t=(math.ceil(math.log2(spf))*ntt3_2d_56b_F(spf)+100.0*spf)+(math.ceil(math.log2(spg))*ntt3_2d_56b_F(spg)+100.0*spg);c_partial_run=(Hf+1)*4.0*math.ceil(math.log2(spf))*ntt3_2d_56b_F(spf)+(Hg+1)*4.0*math.ceil(math.log2(spg))*ntt3_2d_56b_F(spg);mem_b=((Hf+1)*spf+(Hg+1)*spg)*8.0;assert mem_b<2.0**64;c_rel=c_tdiv16+c_tree_per_rel+(1<<24);c_tot_run=n_rels_upper*c_rel+c_partial_run+c_build_t;return c_rel,math.log2(c_tot_run/20000.0),mem_b
 c_f48,kg_f48,L_f48,m_f48=gbatch_ntt3_2d_info(pbits_48,leaf=12,c_leaf=32768.0);c_g48,kg_g48,L_g48,m_g48=gbatch_ntt3_2d_info(pbits_48,leaf=12,c_leaf=32768.0);c_tree_per_rel=c_f48+c_g48+15.0*c_gcd_768
 for h in range(H48):pb_h=max(1024.0,pbits_48/(2.0**(h+1)));c_tree_per_rel+=40.0*(gbatch_ntt3_2d(pb_h,leaf=12,c_leaf=32768.0)+7.0*c_gcd_768)+48.0*(gbatch_ntt3_2d(pb_h,leaf=12,c_leaf=32768.0)+7.0*c_gcd_768)
 cand_48=2.0*max((L_f48+1.0)*(12.0*kg_f48*(1<<L_f48))*8.0,(L_g48+1.0)*(12.0*kg_g48*(1<<L_g48))*8.0);mem_48=(H48+1)*sp48*8.0+max(m_f48,m_g48)+cand_48+72.0*ntt3_2d_56b_mtot(2*sp48)+768.0*(2.0**49);c_build_t=math.ceil(math.log2(sp48))*ntt3_2d_56b_F(sp48)+100.0*sp48;c_partial_run=(H48+1)*8.0*math.ceil(math.log2(sp48))*ntt3_2d_56b_F(sp48);mem_max_own=mem_48
 for p_s,kh_s,lf_s,k_hi in((p_f,kh_f,12,15.0),(p_g,kh_g,12,16.0)):
  pb_tot=CM.pbits_split(p_s,kh_s);n_sh=1<<max(0,int(math.log2(max(1.0,pb_tot/(2.0**59.0)))))
  while True:
   pb_sh=pb_tot/float(n_sh);sp_sh=math.ceil(pb_sh/64.0);H_sh=max(1,math.ceil(math.log2(max(2.0,1.25506*kh_s*(2.0**p_s)/(p_s*CM.LN2*n_sh)))));c_s0,kg_s,L_s,m_1d_s=gbatch_ntt3_2d_info(pb_sh,leaf=lf_s,c_leaf=32768.0);cand_s=2.0*(L_s+1.0)*(lf_s*kg_s*(1<<L_s))*8.0;m_own=(H_sh+1)*sp_sh*8.0+m_1d_s+cand_s+72.0*ntt3_2d_56b_mtot(2*sp_sh)+768.0*(2.0**49)
   if m_own<14.0*(2.0**60):break
   n_sh*=2
  mem_max_own=max(mem_max_own,m_own);c_tree_per_rel+=n_sh*(c_s0+7.0*c_gcd_768)
  for h in range(H_sh):pb_h=max(1024.0,pb_sh/(2.0**(h+1)));c_tree_per_rel+=k_hi*(gbatch_ntt3_2d(pb_h,leaf=lf_s,c_leaf=32768.0)+7.0*c_gcd_768)
  c_build_t+=n_sh*(math.ceil(math.log2(sp_sh))*ntt3_2d_56b_F(sp_sh)+100.0*sp_sh);c_partial_run+=n_sh*(H_sh+1)*4.0*math.ceil(math.log2(sp_sh))*ntt3_2d_56b_F(sp_sh)
 assert mem_max_own<2.0**64;c_rel=c_tdiv16+c_tree_per_rel+(1<<24);c_tot_run=n_rels_upper*c_rel+c_partial_run+c_build_t;return c_rel,math.log2(c_tot_run/20000.0),mem_max_own
def exact_pmf_ccdf(qr,nb,sb,sf,lb=None,kmax=4):
 st=qr.step;n=round(nb/st);C=qr._get_C(sf);W=len(C)-1
 if n<0 or n>qr.length:return[0.0]*(W+1),[0.0]*(W+2)
 D_m=qr.length if qr.length<2048 else 2048
 if sf:
  rb=(math.floor(math.ceil(nb)/qr._lmin)+1)*0.0625;b=9**9 if sb is None else math.floor((sb-rb-0.125)/st)
  if b<0:return[0.0]*(W+1),[0.0]*(W+2)
  lim=n if n<D_m else D_m;lim_b=D_m if b>=lim else b;m,m_lo,m_hi=qr._m_conv(lim_b,None,True);scale=qr.sel_norm/qr.denominator[n]
 else:
  lim=n if n<D_m else D_m
  if sb is None:
   lim_b=D_m;win=None
  else:
   lim_b=math.floor((sb+0.25)/st)
   if lim_b<0:return[0.0]*(W+1),[0.0]*(W+2)
   if lim_b>D_m:lim_b=D_m
   win=(kmax,lb,(qr.cap(nb)+2)/16.0+0.25)
  m,m_lo,m_hi=qr._m_conv(lim_b,win,False);scale=1.0/qr.denominator[n]
 qi=qr.q_i;D=qr._dmax;span=2*D+1;cache_rev=getattr(qr,"_C_rev_cache",None)
 if cache_rev is None:
  cache_rev={};qr._C_rev_cache=cache_rev
 crev=cache_rev.get(sf)
 if crev is None:
  crev=[]
  for wv in range(W+1):
   row=C[wv];j0=next((j for j,x in enumerate(row)if x!=0.0),span);j1=span-1-next((j for j,x in enumerate(reversed(row))if x!=0.0),span);crev.append((row[j0:j1+1][::-1],j0,j1)if j0<=j1 else None)
  cache_rev[sf]=crev
 k_max_m=lim if lim<m_hi else m_hi;pmf=[0.0]*(W+1);w_lo=(n-k_max_m-D)//qi
 if w_lo<0:w_lo=0
 w_hi=(n-m_lo+D)//qi+1
 if w_hi>W:w_hi=W
 sp=_SP
 for wv in range(w_lo,w_hi+1):
  ent=crev[wv]
  if ent is None:continue
  rrev,j0,j1=ent;nbj=n-(wv*qi-D);b0=nbj-j1;b1=nbj-j0;k0=b0 if b0>=m_lo else m_lo;k1=b1 if b1<=k_max_m else k_max_m
  if k0<=k1:
   if k0==b0 and k1==b1:pmf[wv]=sp(m[k0:k1+1],rrev)*scale
   else:
    o0=k0-b0;pmf[wv]=sp(m[k0:k1+1],rrev[o0:o0+(k1-k0+1)])*scale
 ccdf=[0.0]*(W+2);acc=0.0
 for wv in range(w_hi,-1,-1):
  acc+=pmf[wv];ccdf[wv]=0.0 if acc<0.0 else(1.0 if acc>1.0 else acc)
 return pmf,ccdf
def exact_ccdf_2stage_full(qr,nb,sb,lb,kmax,c_p1_l,c_mr_l,c_p2_l):
 st=qr.step;n=round(nb/st);C=qr._get_C(False);W=len(C)-1
 if n<0 or n>qr.length:return[0.0]*(W+2)
 D_m=qr.length if qr.length<2048 else 2048;lim=n if n<D_m else D_m;lim_b=min(D_m,math.floor((sb+0.25)/st));win=(kmax,lb,(qr.cap(nb)+2)/16.0+0.25);sm=qr.co("small");lg=qr.co("large_geo");w1=qr.weights["large_geo"];e0=math.exp(-qr.normalizers["large_geo"]);w0,w1b,w2=win;ck_lg=("lg_f_pair",lim_b,win);pair=qr._qc.get(ck_lg)
 if pair is None:
  lg_all=[];lg_m2=[]
  for l in range(0,lim_b+1):
   v=lg[l]
   if v and(l*st<=w2 or any(qr.X*k-w2<=l*st<=w1b*k+w2 for k in range(1,w0+1))):
    lg_all.append(v)
    if l==0:lg_m2.append(0.0)
    else:
     lf_w=max(2,min(8,math.ceil((l*st+1.0)/64.0)));g2=max(0.0,v-e0*w1[l])if any(qr.X*k-w2<=l*st<=w1b*k+w2 for k in range(2,w0+1))else 0.0;c_m=c_mr_l[lf_w]*(2.0 if g2==0.0 else 1.0);lg_m2.append(v*c_m+g2*c_p2_l[lf_w])
   else:lg_all.append(0.0);lg_m2.append(0.0)
  while len(lg_all)>1 and lg_all[-1]==0.0:lg_all.pop()
  while len(lg_m2)>1 and lg_m2[-1]==0.0:lg_m2.pop()
  pair=(lg_all,lg_m2);qr._qc[ck_lg]=pair
 lg_all,lg_m2=pair;sp0=_SP;ck_sp=("lg_spans",lim_b,win);lg_sp_info=qr._qc.get(ck_sp)
 if lg_sp_info is None:
  lg_spans=[];ii=1;L1=len(lg_all)
  while ii<L1:
   while ii<L1 and lg_all[ii]==0.0:ii+=1
   if ii>=L1:break
   i0=ii
   while ii<L1 and lg_all[ii]!=0.0:ii+=1
   lg_spans.append((i0,ii-1,lg_all[i0:ii][::-1],ii-i0))
  lg_nz=tuple((l,lg_all[l])for l in range(len(lg_all))if lg_all[l]!=0.0);lg_sp_info=(lg_spans,lg_nz);qr._qc[ck_sp]=lg_sp_info
 lg_spans,lg_nz=lg_sp_info
 sm_cp1=[sm[k]*c_p1_l[max(2,min(12,math.ceil((max(64.0,nb-k*st)+1.0)/64.0)))]for k in range(lim+1)];ck_inc=("2s_inc",lim_b,win);inc_st=qr._qc.get(ck_inc);l0=lg_all[0]
 if inc_st is not None and inc_st[0]==lim and inc_st[3]<32:
  _,prev_sm,prev_mc,icnt=inc_st;diffs=[(k,sm_cp1[k]-prev_sm[k])for k in range(lim+1)if sm_cp1[k]!=prev_sm[k]]
  if len(diffs)<=32:
   mc=list(prev_mc)
   for k,dv in diffs:
    lim_k=lim-k
    for l,lv in lg_nz:
     if l>lim_k:break
     mc[k+l]+=dv*lv
   qr._qc[ck_inc]=(lim,sm_cp1,mc,icnt+1)
  else:inc_st=None
 else:inc_st=None
 if inc_st is None:
  mc=[0.0]*(lim+1)
  if l0:
   for s_i in range(lim+1):mc[s_i]=l0*sm_cp1[s_i]
  for i0,i1,seg_r,Ls in lg_spans:
   if i0>lim:break
   for s_i in range(i0,lim+1):
    hi_i=s_i if s_i<i1 else i1
    if hi_i==i1:mc[s_i]+=sp0(seg_r,sm_cp1[s_i-i1:s_i-i0+1])
    else:mc[s_i]+=sp0(seg_r[Ls-1-(hi_i-i0):Ls],sm_cp1[s_i-hi_i:s_i-i0+1])
  qr._qc[ck_inc]=(lim,sm_cp1,mc,0)
 ck_c2=("conv_m2",lim_b,win);m2=qr._qc.get(ck_c2)
 if m2 is None:
  m2=[0.0]*(D_m+1);L2=len(lg_m2);l_min2=next((i for i in range(1,L2)if lg_m2[i]),L2)
  if l_min2<L2:
   lg_rev2=lg_m2[l_min2:][::-1];Lt2=len(lg_rev2)
   for s_i in range(l_min2,D_m+1):hi_i=s_i if s_i<L2-1 else L2-1;m2[s_i]=sp0(lg_rev2[Lt2-1-(hi_i-l_min2):Lt2],sm[s_i-hi_i:s_i-l_min2+1])
  qr._qc[ck_c2]=m2
 m=[mc[s_i]+m2[s_i]for s_i in range(lim+1)]
 ml=len(m)-1;m_lo=next((i for i,x in enumerate(m)if x!=0.0),ml+1);m_hi=ml-next((i for i,x in enumerate(reversed(m))if x!=0.0),ml+1);scale=1.0/qr.denominator[n];qi=qr.q_i;D=qr._dmax;crev=qr._C_rev_cache[False];k_max_m=lim if lim<m_hi else m_hi;pmf=[0.0]*(W+1);w_lo=max(0,(n-k_max_m-D)//qi);w_hi=min(W,(n-m_lo+D)//qi+1)
 for wv in range(w_lo,w_hi+1):
  ent=crev[wv]
  if ent is None:continue
  rrev,j0,j1=ent;nbj=n-(wv*qi-D);b0=nbj-j1;b1=nbj-j0;k0=b0 if b0>=m_lo else m_lo;k1=b1 if b1<=k_max_m else k_max_m
  if k0<=k1:
   if k0==b0 and k1==b1:pmf[wv]=sp0(m[k0:k1+1],rrev)*scale
   else:o0=k0-b0;pmf[wv]=sp0(m[k0:k1+1],rrev[o0:o0+(k1-k0+1)])*scale
 ccdf=[0.0]*(W+2);acc=0.0
 for wv in range(w_hi,-1,-1):acc+=pmf[wv];ccdf[wv]=0.0 if acc<0.0 else acc
 return ccdf
def eval_cold_np_2d_collection(pool,op,det,ret_f,cst_f,ret_g_sh,cst_g_sh,p_f,p_g_shells,c_fbatch,c_g_extra,stage_b_sp_fn,f2s_cfg=None,):
 import cm_models as CM;lf,lg=op["lf"],op["lg"];alpha_f,alpha_g_ge3,kap2_g=op["alpha_f"],op["alpha_g_ge3"],op["kap2_g"];q_g=float(det["b1_q_g"]);q_f=float(det["b1_q_f"]);assert abs(q_g-q_f)<1e-12;sbf,sbg=float(det["sbf"]),float(det["sbg"]);_has_dj=(pool.get("hist_enc")=="cls_tgu_dj_v2");delta_jw=int(det["delta_jw"]);assert _has_dj or delta_jw>=1;_slg=float(det["sl_g_tgt"]);_tlo=int(det["tg_u8_min"]);_thi=int(det["tg_u8_max"]);_kh_g,_kh_f=float(det.get("kh_g",0.08)),float(det.get("kh_f",0.08));_pmg_c=float(round(ret_g_sh[0]._lmin));_rmg=max(round(b/q_g)/b for b in[_pmg_c+i/16.0 for i in range(int(round((72.0-_pmg_c)*16.0))+1)]);hs=float(pool.get("hist_step",0.25));hh=0.5*hs;v_shares=list(pool["v_shares"]);hist_shells=pool["hist_shells"];assert abs(p_g_shells[0]-p_g_shells[1])<1e-12;p_g=float(p_g_shells[0]);ret_g,cst_g=ret_g_sh[0],cst_g_sh[0];_,_chk_rf=exact_pmf_ccdf(ret_f,540.25,sbf,True);assert max(abs(_chk_rf[w]-ret_f.at_u8(540.25,w,sbf))for w in range(len(_chk_rf)-1))<1e-11;_,_chk_cg=exact_pmf_ccdf(cst_g,664.0,sbg,False,lg,int(sbg//p_g));assert max(abs(_chk_cg[w]-cst_g.survivor_upper_u8(664.0,w,sbg,lg,int(sbg//p_g)))for w in range(len(_chk_cg)-1))<1e-11
 uniq_bf=sorted({r[0]for k in range(2)for r in hist_shells[k]});uniq_bgo=sorted({r[1]for k in range(2)for r in hist_shells[k]});all_bf_pts=sorted({x for bf in uniq_bf for x in(bf,bf+hs)});all_bgo_pts=sorted({x for bgo in uniq_bgo for x in(bgo,bgo+hs)});wc_bf_pts=sorted({x for k in range(2)for r in hist_shells[k]if r[3]>0.0 for x in(r[0],r[0]+hs)});wc_bgo_pts=sorted({x for k in range(2)for r in hist_shells[k]if r[3]>0.0 for x in(r[1],r[1]+hs)});_cfa_pt={x:exact_pmf_ccdf(cst_f,x,None,False)[1]for x in all_bf_pts};_cf_pt={x:exact_pmf_ccdf(cst_f,x,sbf,False,lf,int(sbf//p_f))[1]for x in all_bf_pts};_cf2_pt={x:exact_ccdf_2stage_full(cst_f,x,sbf,lf,int(sbf//p_f),f2s_cfg[0],f2s_cfg[1],f2s_cfg[2])for x in all_bf_pts}if f2s_cfg is not None else None;_rf_pt={x:exact_pmf_ccdf(ret_f,x,sbf,True)[1]for x in wc_bf_pts};_cga_pt={x:exact_pmf_ccdf(cst_g,x,None,False)[1]for x in all_bgo_pts};_cg_pt={x:exact_pmf_ccdf(cst_g,x,sbg,False,lg,int(sbg//p_g))[1]for x in all_bgo_pts};_rg_pt={x:exact_pmf_ccdf(ret_g,x,sbg,True)[1]for x in wc_bgo_pts};W_F=len(_cfa_pt[all_bf_pts[0]])-2;W_G=len(_cga_pt[all_bgo_pts[0]])-2;_wf_off=W_F+1;_z_f=[0.0]*(W_F+W_G+4);f_tab={}
 for bf in uniq_bf:
  sfa=[min(1.0,1.25*(a if a>b else b))for a,b in zip(_cfa_pt[bf],_cfa_pt[bf+hs])];cs=[min(1.0,1.25*(a if a>b else b))for a,b in zip(_cf_pt[bf],_cf_pt[bf+hs])];c2r=([1.25*(a if a>b else b)for a,b in zip(_cf2_pt[bf],_cf2_pt[bf+hs])][::-1]+[1.25*max(_cf2_pt[bf][0],_cf2_pt[bf+hs][0])]*(W_G+2))if _cf2_pt is not None else None
  if bf in _rf_pt and(bf+hs)in _rf_pt:
   crm=[0.5*(a+b)for a,b in zip(_rf_pt[bf],_rf_pt[bf+hs])];crh=_rf_pt[bf+hs];crm_r=crm[::-1]+[crm[0]]*(W_G+2);crh_r=crh[::-1]+[crh[0]]*(W_G+2)
  else:crm_r=crh_r=_z_f
  qf=min(1.0,2.0*CM.rho_exact((bf+alpha_f)/lf));ef_c=bf+hh+alpha_f;ef_h=bf+hs+alpha_f;f_tab[bf]=(crm_r,crh_r,cs[::-1]+[cs[0]]*(W_G+2),sfa[::-1]+[sfa[0]]*(W_G+2),c2r,qf,CM.rho_db(ef_c/lf,ef_c),CM.rho_db(ef_h/lf,ef_h),)
 def _nz_span(arr):
  lo=0;n=len(arr)
  while lo<n and arr[lo]==0.0:lo+=1
  if lo>=n:return(n,-1,arr,[])
  hi=n-1
  while hi>lo and arr[hi]==0.0:hi-=1
  return(lo,hi,arr,arr[lo:hi+1])
 _z_g=(W_G+1,-1,[],[]);g_tab={}
 for bgo in uniq_bgo:
  cca=[min(1.0,a if a>b else b)for a,b in zip(_cga_pt[bgo],_cga_pt[bgo+hs])];cs=[min(1.0,a if a>b else b)for a,b in zip(_cg_pt[bgo],_cg_pt[bgo+hs])];pa=_nz_span([max(0.0,cca[w]-cca[w+1])for w in range(W_G+1)]);pb=_nz_span([max(0.0,cs[w]-cs[w+1])for w in range(W_G+1)])
  if bgo in _rg_pt and(bgo+hs)in _rg_pt:
   crm=[0.5*(a+b)for a,b in zip(_rg_pt[bgo],_rg_pt[bgo+hs])];crh=_rg_pt[bgo+hs];prm=_nz_span([max(0.0,crm[w]-crm[w+1])for w in range(W_G+1)]);prh=_nz_span([max(0.0,crh[w]-crh[w+1])for w in range(W_G+1)])
  else:prm=prh=_z_g
  eg_c=bgo+hh+alpha_g_ge3+1.0+kap2_g;eg_h=bgo+hs+alpha_g_ge3+1.0+kap2_g;g_tab[bgo]=(prm,prh,pa,pb,cca,cs,CM.rho_db(eg_c/lg,eg_c),CM.rho_db(eg_h/lg,eg_h))
 _tgf=lambda x:max(_tlo,min(_thi,max(int(round((x-_slg)/q_g)),128+math.floor(x*_rmg)-248)));_tg_ok=set();_csb_g_c={};_csb_f_c={};ysum_mid=ysum_rethi=ysum_strict_hi=c_cof_live=sga_mean=sga_all_m1=max_cca=f_prim_tot=var_sh_tot=0.0;_nf_cond_num=_ng_cond_num=_w_cond_den=0.0;max_bg_seen=0.0;_w_pairs={};_ret_pair_cache={};_cof_pair_cache={};sp=_SP;_ret_get=_ret_pair_cache.get;_cof_get=_cof_pair_cache.get;_tg_in=_tg_ok.__contains__;_tg_add=_tg_ok.add;_csbg_get=_csb_g_c.get;_csbf_get=_csb_f_c.get
 for k in range(2):
  vk=v_shares[k];ym_k=yr_k=ysh_k=ysh2_k=cc_k=sga_k=sga_m1_k=wk_k=fp_k=0.0
  for _row in hist_shells[k]:
   if _has_dj:bf,bgo,bgm,wc,wk,_tgu,_dj=_row
   else:bf,bgo,bgm,wc,wk,_tgu=_row;_dj=delta_jw
   if bgm>max_bg_seen:max_bg_seen=bgm
   _tk=(bgo,_tgu)
   if not _tg_in(_tk):
    assert _tlo<=_tgu<=_thi and _tgu>=_tgf(bgo)and(128-_tgu)+math.floor((bgo+hs)*_rmg)<=249<=255;_tg_add(_tk)
   tjw=_tgu+_dj;_pk4=(bf,bgo,_tgu,_dj);crm_r,crh_r,cs_r,sfa_r,c2r,qf,rf_c0,rf_h0=f_tab[bf];prm,prh,pa,pb,cca,cs_g,rg_c0,rg_h0=g_tab[bgo];_bidx=_wf_off-tjw;a0_base=_tgu if _tgu>=(tjw-W_F)else(tjw-W_F)
   if wc>0.0:
    fp_k+=wc;_rv=_ret_get(_pk4)
    if _rv is None:
     mlo,mhi,marr,mnz=prm;a0=a0_base if a0_base>mlo else mlo;ret_m=sp(mnz if a0==mlo else marr[a0:mhi+1],crm_r[_bidx+a0:_bidx+mhi+1])if a0<=mhi else 0.0;hlo,hhi,harr,hnz=prh;a0=a0_base if a0_base>hlo else hlo;ret_h=sp(hnz if a0==hlo else harr[a0:hhi+1],crh_r[_bidx+a0:_bidx+hhi+1])if a0<=hhi else 0.0;_rv=(ret_m,ret_h);_ret_pair_cache[_pk4]=_rv
    else:ret_m,ret_h=_rv
    p_sm=rf_c0*rg_c0;p_sm_hi=rf_h0*rg_h0;ym_k+=wc*p_sm*ret_m;yr_k+=wc*p_sm*ret_h;_ysh=p_sm_hi*ret_h;ysh_k+=wc*_ysh;ysh2_k+=wc*_ysh*_ysh
    if ret_h>0.0:
     _wsh=vk*wc*_ysh;_nf_cond_num+=_wsh*(bf+hh);_ng_cond_num+=_wsh*(bgo+hh);_w_cond_den+=_wsh;_ck=(int(bf),int(bgo),_tgu,_dj);_w_pairs[_ck]=_w_pairs.get(_ck,0.0)+_wsh
   if wk>0.0:
    _cv=_cof_get(_pk4)
    if _cv is None:
     alo,ahi,aarr,anz=pa;a0=a0_base if a0_base>alo else alo;peg=sp(anz if a0==alo else aarr[a0:ahi+1],sfa_r[_bidx+a0:_bidx+ahi+1])if a0<=ahi else 0.0;blo,bhi,barr,bnz=pb;a0=a0_base if a0_base>blo else blo
     if a0<=bhi:
      _bs=bnz if a0==blo else barr[a0:bhi+1];pef=sp(_bs,sfa_r[_bidx+a0:_bidx+bhi+1]);pfb=sp(_bs,cs_r[_bidx+a0:_bidx+bhi+1]);cf2_v=sp(_bs,c2r[_bidx+a0:_bidx+bhi+1])if c2r is not None else(pfb*c_fbatch)
     else:pef=pfb=cf2_v=0.0
     _cv=(peg,pef,pfb,cf2_v);_cof_pair_cache[_pk4]=_cv
    else:peg,pef,pfb,cf2_v=_cv
    csb_g=_csbg_get(bgm)
    if csb_g is None:
     csb_g=stage_b_sp_fn(float(bgm),_kh_g);_csb_g_c[bgm]=csb_g
    csb_f=_csbf_get(bf)
    if csb_f is None:
     csb_f=stage_b_sp_fn(float(bf+hs),_kh_f);_csb_f_c[bf]=csb_f
    p_both=pfb if pfb<(cs_g[_tgu]*qf)else(cs_g[_tgu]*qf);c_fb=cf2_v+p_both*c_g_extra;cc_k+=wk*(peg*(6500.0+csb_g)+pef*(20000.0+csb_f)+c_fb);_cca_v=cca[_tgu]
    if _cca_v>max_cca:max_cca=_cca_v
    sga_k+=wk*_cca_v;sga_m1_k+=wk*cca[_tgu-1 if _tgu>0 else 0];wk_k+=wk
  assert abs(wk_k-1.0)<1e-9;ysum_mid+=vk*ym_k;ysum_rethi+=vk*yr_k;ysum_strict_hi+=vk*ysh_k;c_cof_live+=vk*cc_k;sga_mean+=vk*sga_k;sga_all_m1+=vk*sga_m1_k;f_prim_tot+=vk*fp_k;var_sh_tot+=(vk*vk)*max(0.0,ysh2_k-ysh_k*ysh_k)/float(pool["n_draws_shell"])
 _ret_pair_cache.clear();_cof_pair_cache.clear();f_tab.clear();g_tab.clear();_cfa_pt.clear();_cf_pt.clear();_cga_pt.clear();_cg_pt.clear()
 if _cf2_pt is not None:_cf2_pt.clear()
 cst_f._qc.clear();cst_g._qc.clear()
 _sd_f_c={};_sd_g_c={}
 def ret_2d_single_draw(l2f,l2go,tgu,_shk,dj_v=None):
  tjw=tgu+(delta_jw if dj_v is None else dj_v);bf_q=round(l2f*4.0)*0.25;bgo_q=round(l2go*4.0)*0.25;cf_r=_sd_f_c.get(bf_q)
  if cf_r is None:
   cf=exact_pmf_ccdf(ret_f,bf_q,sbf,True)[1];cf_r=cf[::-1]+[cf[0]]*(W_G+2);_sd_f_c[bf_q]=cf_r
  pg=_sd_g_c.get(bgo_q)
  if pg is None:
   cg=exact_pmf_ccdf(ret_g,bgo_q,sbg,True)[1];pg=[max(0.0,cg[w]-cg[w+1])for w in range(W_G+1)];_sd_g_c[bgo_q]=pg
  a0=tgu if tgu>=(tjw-W_F)else(tjw-W_F)
  if a0>W_G:return 0.0
  _bidx=_wf_off-tjw;return _SP(pg[a0:],cf_r[_bidx+a0:_bidx+W_G+1])
 _rf0_c={};_pg0_c={}
 def _get_rf0(x):
  v=_rf0_c.get(x)
  if v is None:
   c=_rf_pt.get(x)
   if c is None:c=exact_pmf_ccdf(ret_f,x,sbf,True)[1]
   v=c[::-1]+[c[0]]*(W_G+2);_rf0_c[x]=v
  return v
 def _get_pg0(x):
  v=_pg0_c.get(x)
  if v is None:
   c=_rg_pt.get(x)
   if c is None:c=exact_pmf_ccdf(ret_g,x,sbg,True)[1]
   v=_nz_span([max(0.0,c[w]-c[w+1])for w in range(W_G+1)]);_pg0_c[x]=v
  return v
 _w_den_f={};_w_den_g={};_acc_f={};_acc_g={};_rf0_db={};_rg0_db={};_g_grp={}
 for(bf1,bgo1,tgu,dj),wv in _w_pairs.items():
  bf_v=float(bf1);bgo_v=float(bgo1);tjw=tgu+dj;_bidx=_wf_off-tjw;a0=tgu if tgu>=(tjw-W_F)else(tjw-W_F)
  if a0>W_G:continue
  rf0_r=_get_rf0(bf_v+hs);pg0=_get_pg0(bgo_v+hs);plo,phi,parr,pnz=pg0;aa=a0 if a0>plo else plo;r0=_SP(pnz if aa==plo else parr[aa:phi+1],rf0_r[_bidx+aa:_bidx+phi+1])if aa<=phi else 0.0
  if r0>1e-12:
   rf0=_rf0_db.get(bf_v)
   if rf0 is None:ef=bf_v+hs+alpha_f;rf0=CM.rho_db(ef/lf,ef);_rf0_db[bf_v]=rf0
   rg0=_rg0_db.get(bgo_v)
   if rg0 is None:eg=bgo_v+hs+alpha_g_ge3+1.0+kap2_g;rg0=CM.rho_db(eg/lg,eg);_rg0_db[bgo_v]=rg0
   ir0=1.0/r0;wf=wv/rf0;wg=wv/rg0;_w_den_f[bf_v]=_w_den_f.get(bf_v,0.0)+wf;_w_den_g[bgo_v]=_w_den_g.get(bgo_v,0.0)+wg
   if aa<=phi:
    vf=_acc_f.get(bf_v)
    if vf is None:vf=[0.0]*(W_F+2);_acc_f[bf_v]=vf
    scf=wf*ir0
    for w in range(aa,phi+1):
     ji=tjw-w if w<=tjw else 0;vf[ji]+=scf*parr[w]
   gk=(bgo_v,bf_v,tjw);gd=_g_grp.get(gk)
   if gd is None:gd={};_g_grp[gk]=gd
   gd[a0]=gd.get(a0,0.0)+wg*ir0
 for(bgo_v,bf_v,tjw),gd in _g_grp.items():
  vg=_acc_g.get(bgo_v)
  if vg is None:vg=[0.0]*(W_G+1);_acc_g[bgo_v]=vg
  rf0_r=_get_rf0(bf_v+hs);_bidx=_wf_off-tjw;ks=sorted(gd);acc_s=0.0;nk=len(ks)
  for idx_k,a0 in enumerate(ks):
   acc_s+=gd[a0];hi_w=ks[idx_k+1]if idx_k+1<nk else(W_G+1)
   for w in range(a0,hi_w):vg[w]+=acc_s*rf0_r[_bidx+w]
 _g_grp.clear();_rf_pt.clear();_rg_pt.clear();_rf0_c.clear();_pg0_c.clear();_w_pairs.clear()
 def _cond_ret_mult(side_s,b_val):
  num=den=0.0
  if side_s=="f":
   for bf_v,wd in _w_den_f.items():
    eb=bf_v+hs+alpha_f-b_val;r_eb=CM.rho_db(eb/lf,max(1.0,eb));den+=wd*r_eb
    if sbf>b_val and bf_v+hs>b_val and bf_v in _acc_f:
     cf_b=exact_pmf_ccdf(ret_f,bf_v+hs-b_val,sbf-b_val,True)[1];num+=r_eb*_SP(_acc_f[bf_v],cf_b)
  else:
   for bgo_v,wd in _w_den_g.items():
    eb=bgo_v+hs+alpha_g_ge3+1.0+kap2_g-b_val;r_eb=CM.rho_db(eb/lg,max(1.0,eb));den+=wd*r_eb
    if sbg>b_val and bgo_v+hs>b_val and bgo_v in _acc_g:
     cg_b=exact_pmf_ccdf(ret_g,bgo_v+hs-b_val,sbg-b_val,True)[1];pg_arr=[max(0.0,cg_b[w]-cg_b[w+1])for w in range(W_G+1)];num+=r_eb*_SP(_acc_g[bgo_v],pg_arr)
  return num/den if den>0.0 else 0.0
 ret_mult_f_min=min(_cond_ret_mult("f",b)for b in(p_f+0.02,65.0,68.0,70.0));ret_mult_g_min=min(_cond_ret_mult("g",b)for b in(p_g+0.02,62.4,65.0,68.0,70.0));return dict(ysum_mid=ysum_mid,ysum_rethi=ysum_rethi,ysum_strict_hi=ysum_strict_hi,c_cof_live=c_cof_live,sga_mean=sga_mean,sga_all_m1=sga_all_m1,max_cca=max_cca,f_prim_tot=f_prim_tot,var_sh_tot=var_sh_tot,max_bg_seen=max_bg_seen,nf_cond_mean=_nf_cond_num/_w_cond_den,ng_cond_mean=_ng_cond_num/_w_cond_den,ret_mult_f_min=ret_mult_f_min,ret_mult_g_min=ret_mult_g_min,ret_2d_single_draw=ret_2d_single_draw,)
def verify_cold_np_3chord_live(tg_u8,delta_jw,adp,is_cnp=True,tf_u8=45):
 import random;assert(not is_cnp)or delta_jw>0;NC=3*128;ch_sh=(0,2,-1)if adp else(0,0,0);tg_ch=[[tuple(tg_u8[c]+(((r%5)-2+sh)if adp else 0)for c in range(3))for r in range(16)]for sh in ch_sh];bg_ch=[[tuple(128-t for t in row)for row in ch]for ch in tg_ch];n_seq=(16,11,16);S_b1=[0]*NC;S_b2=[[bg_ch[0][r][i//128]for i in range(NC)]if r<n_seq[0]else[0]*NC for r in range(24)];rng=random.Random(20261125);n_ghit_tot=0;n_pass_tot=0
 for ci,n_act in enumerate(n_seq):
  n_nxt=n_seq[(ci+1)%3];tg_cols,bg_cols,bg_nxt=tg_ch[ci],bg_ch[ci],bg_ch[(ci+1)%3];ovh_end=min(24,n_act+7);mg_sb=[[0]*(NC//64)for _ in range(n_act)];gv_sb=[[[]for _ in range(3)]for _ in range(n_act)];g1=[[rng.randrange(0,55)for _ in range(NC)]for _ in range(n_act)];g2=[[rng.randrange(0,35)for _ in range(NC)]for _ in range(ovh_end)];f1=[[rng.randrange(0,90)for _ in range(NC)]for _ in range(n_act)];f2=[[rng.randrange(0,40)for _ in range(NC)]for _ in range(ovh_end)]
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
       if is_cnp:gv_sb[r][c].append(v-bg_cols[r][c])
     mg_sb[r][blk]=mb_w
  for r in range(n_act,ovh_end):S_b2[r]=[0]*NC
  assert all(v==0 for v in S_b1)and all(v==0 for row in S_b2[:ovh_end]for v in row)
  for r in range(ovh_end):
   for i in range(NC):S_b2[r][i]+=f2[r][i]
  for r in range(n_act):
   for i in range(NC):S_b1[i]+=f1[r][i]
   got_r=[]
   for c in range(3):
    xb_nxt=bg_nxt[r][c]if r<n_nxt else 0;x_mg_idx=2*c;x0_reg,x1_reg=mg_sb[r][x_mg_idx],mg_sb[r][x_mg_idx+1];x_mg_idx+=2;x0_reg=x0_reg|x1_reg
    if x0_reg!=0:
     x0_reg,x1_reg=mg_sb[r][x_mg_idx-2],mg_sb[r][x_mg_idx-1];gp=0
     for sub,ww in((0,x0_reg),(64,x1_reg)):
      while ww:
       jj=ww.bit_length()-1;ww^=1<<jj;idx=128*c+sub+jj;sf_u=S_b1[idx]+S_b2[r][idx]
       if is_cnp:
        sg_u=gv_sb[r][c][gp];gp+=1;n_ghit_tot+=1
        if sf_u+sg_u>=tg_cols[r][c]+delta_jw:got_r.append(idx);n_pass_tot+=1
       elif sf_u>=tf_u8:got_r.append(idx)
     if is_cnp:assert gp==len(gv_sb[r][c])
    for jj in range(128):S_b1[128*c+jj]=0;S_b2[r][128*c+jj]=xb_nxt
   if is_cnp:exp_r=[i for i in range(NC)if(g1[r][i]+g2[r][i]>=tg_cols[r][i//128])and(f1[r][i]+f2[r][i]+g1[r][i]+g2[r][i]>=tg_cols[r][i//128]+delta_jw)]
   else:exp_r=[i for i in range(NC)if(g1[r][i]+g2[r][i]>=tg_cols[r][i//128])and(f1[r][i]+f2[r][i]>=tf_u8)]
   assert sorted(got_r)==exp_r
  for r in range(n_act,n_nxt):S_b2[r]=[bg_nxt[r][i//128]for i in range(NC)]
  for r in range(max(n_act,n_nxt),ovh_end):S_b2[r]=[0]*NC
  assert all(v==0 for v in S_b1)and all(S_b2[r][i]==bg_nxt[r][i//128]for r in range(n_nxt)for i in range(NC))and all(v==0 for r in range(max(n_act,n_nxt),ovh_end)for v in S_b2[r])
 assert(not is_cnp)or(0<n_pass_tot<n_ghit_tot)
 for w0_e,w1_e in((0,1),(1,0),(1<<63,1),(0,1<<63)):
  mg_e=[w0_e,w1_e];t_g0=tg_u8[0];t_jw=t_g0+delta_jw;gv_e=[];sf_e=[0]*128;exp_e=[]
  for sub,ww in((0,w0_e),(64,w1_e)):
   for jj in range(63,-1,-1):
    if(ww>>jj)&1:
     idx=sub+jj;sg_v=t_g0+5;sf_e[idx]=delta_jw if(idx&1)==0 else max(0,delta_jw-10);gv_e.append(sg_v)
     if(sf_e[idx]+sg_v>=t_jw)if is_cnp else(sf_e[idx]>=tf_u8):exp_e.append(idx)
  x_mg_p=0;x0_r,x1_r=mg_e[x_mg_p],mg_e[x_mg_p+1];x_mg_p+=2;x0_r=x0_r|x1_r
  if w0_e==0 and w1_e!=0:assert x0_r==w1_e and x0_r!=w0_e
  assert x0_r!=0;x0_r,x1_r=mg_e[x_mg_p-2],mg_e[x_mg_p-1];assert x0_r==w0_e and x1_r==w1_e and x_mg_p==2;gp_e=0;got_e=[]
  for sub,ww in((0,x0_r),(64,x1_r)):
   while ww:
    jj=ww.bit_length()-1;ww^=1<<jj;idx=sub+jj
    if is_cnp:
     sg_v=gv_e[gp_e];gp_e+=1
     if sf_e[idx]+sg_v>=t_jw:got_e.append(idx)
    elif sf_e[idx]>=tf_u8:got_e.append(idx)
  assert gp_e==len(gv_e)and sorted(got_e)==sorted(exp_e)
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
  return(31,t[0]=="w")if t in("xzr","wzr")else(int(t[1:]),t[0]=="w")
 def _am(s):
  m=re.match(r"^\[([^,\]]+)(?:,\s*([^\]]+))?\](?:,\s*(#-?\S+))?$",s.strip());b,o,p=_r(m.group(1))[0],(m.group(2).strip()if m.group(2)else None),(int(m.group(3).lstrip("#"),0)if m.group(3)else 0);return(b,0,None,p)if o is None else((b,int(o.lstrip("#"),0),None,p)if o.startswith("#")else(b,0,_r(o)[0],p))
 def _op2(s):return(True,int(s.lstrip("#"),0))if s.startswith("#")else(False,_r(s))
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
  return prog
 prog_g=_comp(("rev_scan_zero_wrap","rev_scan_g_u8_fused_512","rev_scan_g_cold_128"));prog_f=_comp(("rev_scan_f_u8_512","rev_scan_f_cold_512"));p64,u64=struct.pack_into,struct.unpack_from;ls64_ops=[0]
 def _run(prog,x,mem):
  pc=ic=Z=C=0;nprog=len(prog)
  while pc<nprog:
   ins=prog[pc];op=ins[0];pc+=1;ic+=1
   if op=="ret":break
   if op=="ld64b":
    r1,(b,o,_,_)=ins[1:3];ea=x[b]+o;assert(ea&63)==0 and(r1&1)==0 and 0<=r1<=22 and not(r1<=b<r1+8);x[r1:r1+8]=u64("<8Q",mem,ea);ls64_ops[0]+=1
   elif op=="st64b":
    r1,(b,o,_,_)=ins[1:3];ea=x[b]+o;assert(ea&63)==0 and(r1&1)==0 and 0<=r1<=22 and not(r1<=b<r1+8);p64("<8Q",mem,ea,*x[r1:r1+8]);ls64_ops[0]+=1
   elif op=="ldp":
    r1,r2,(b,o,_,p)=ins[1:4];v1,v2=u64("<QQ",mem,x[b]+o)
    if r1!=31:x[r1]=v1
    if r2!=31:x[r2]=v2
    if p:x[b]=(x[b]+p)&M64
   elif op=="stp":
    r1,r2,(b,o,_,p)=ins[1:4];p64("<QQ",mem,x[b]+o,0 if r1==31 else x[r1],0 if r2==31 else x[r2])
    if p:x[b]=(x[b]+p)&M64
   elif op in("ldr","str","ldrb","strb"):
    r1,(b,o,ro,p)=ins[1],ins[2];ea=x[b]+o+(x[ro]if ro is not None else 0)
    if op=="ldr":
     if r1!=31:x[r1]=u64("<Q",mem,ea)[0]
    elif op=="str":p64("<Q",mem,ea,0 if r1==31 else x[r1])
    elif op=="ldrb":
     if r1!=31:x[r1]=mem[ea]
    else:mem[ea]=(0 if r1==31 else x[r1])&0xFF
    if p:x[b]=(x[b]+p)&M64
   elif op in("add","adds","sub","subs","and","orr","bic","lsl","lsr"):
    (d,dw),(n,nw),cv=ins[1:4];a=0 if n==31 else((x[n]&M32)if nw else x[n])
    if cv[0]:b=cv[1]
    else:rn,rw=cv[1];b=0 if rn==31 else((x[rn]&M32)if rw else x[rn])
    if op=="add":r=a+b
    elif op=="adds":t=a+b;r=t&(M32 if dw else M64);Z=1 if r==0 else 0;C=1 if t>(M32 if dw else M64)else 0
    elif op=="sub":r=a-b
    elif op=="subs":r=(a-b)&(M32 if dw else M64);Z=1 if r==0 else 0;C=1 if a>=b else 0
    elif op=="and":r=a&b
    elif op=="orr":r=a|b
    elif op=="bic":r=a&(~b)
    elif op=="lsl":r=a<<(b&(31 if dw else 63))
    else:r=a>>(b&(31 if dw else 63))
    if d!=31:x[d]=(r&M32)if dw else(r&M64)
   elif op=="cmp":
    (n,nw),cv=ins[1],ins[2];a=0 if n==31 else((x[n]&M32)if nw else x[n]);b=cv[1]if cv[0]else(0 if cv[1][0]==31 else((x[cv[1][0]]&M32)if cv[1][1]else x[cv[1][0]]));Z=1 if a==b else 0;C=1 if a>=b else 0
   elif op=="tst":
    (n,nw),cv=ins[1],ins[2];a=0 if n==31 else((x[n]&M32)if nw else x[n]);b=cv[1]if cv[0]else(0 if cv[1][0]==31 else((x[cv[1][0]]&M32)if cv[1][1]else x[cv[1][0]]));Z=1 if(a&b)==0 else 0
   elif op=="mov":
    (d,dw),cv=ins[1],ins[2];v=cv[1]if cv[0]else(0 if cv[1][0]==31 else((x[cv[1][0]]&M32)if cv[1][1]else x[cv[1][0]]))
    if d!=31:x[d]=(v&M32)if dw else(v&M64)
   elif op=="clz":
    (d,dw),cv=ins[1],ins[2];v=cv[1]if cv[0]else(0 if cv[1][0]==31 else((x[cv[1][0]]&M32)if cv[1][1]else x[cv[1][0]]));w=32 if dw else 64
    if d!=31:x[d]=w if v==0 else w-v.bit_length()
   elif op=="b" or(op=="b.eq" and Z)or(op=="b.ne" and not Z)or(op=="b.lo" and not C)or(op=="b.hs" and C):pc=ins[1]
   elif op=="cbz" or op=="cbnz":
    n,nw=ins[1];v=0 if n==31 else((x[n]&M32)if nw else x[n])
    if(v==0)if op=="cbz" else(v!=0):pc=ins[2]
   elif op=="tbz" or op=="tbnz":
    n,nw=ins[1];v=0 if n==31 else((x[n]&M32)if nw else x[n])
    if(((v>>ins[2])&1)==0)if op=="tbz" else(((v>>ins[2])&1)==1):pc=ins[3]
  return ic
 def _eg(b1,b2,bg):
  n=len(b1);mem=bytearray(0x4000);mem[0x400:0x400+n]=b1;mem[0x800:0x800+n]=b2;p64("<QQ",mem,0x1800,0x1000,bg);x=[0]*31;x[12]=n;x[16]=0x400;x[17]=0x800;x[19]=0xC00;x[28]=0xDEADBEEF;x[29]=0x1800;ic=_run(prog_g,x,mem);gl=u64("<Q",mem,0x1800)[0]-0x1000;return ic,list(u64(f"<{n//64}Q",mem,0xC00)),bytes(mem[0x1000:0x1000+gl]),bytes(mem[0x400:0x400+n]),bytes(mem[0x800:0x800+n])
 def _ef(f1,f2,mg,gv,bg_nxt,tjw,col_base=0):
  n=len(f1);mem=bytearray(0x6000);mem[0x400:0x400+n]=f1;mem[0x800:0x800+n]=f2;p64(f"<{len(mg)}Q",mem,0xC00,*mg);mem[0x1000:0x1000+len(gv)]=gv;p64("<QQQQ",mem,0x1800,(0x400-col_base)&M64,0x1000,0x2000,tjw);bv=int.from_bytes(bytes([bg_nxt]*8),"little");x=[0]*31
  for j in range(8,16):x[j]=bv
  x[16]=0x400;x[17]=0x800;x[19]=0xC00;x[28]=n;x[29]=0x1800;ic=_run(prog_f,x,mem);gu=u64("<Q",mem,0x1808)[0]-0x1000;no=(u64("<Q",mem,0x1810)[0]-0x2000)//8;assert x[13]==bv and x[14]==bv and x[15]==bv;return ic,list(u64(f"<{no}Q",mem,0x2000)),gu,bytes(mem[0x400:0x400+n]),bytes(mem[0x800:0x800+n])
 ic_g_empty,mg_e,gv_e,_,_=_eg(b"",b"",40);assert ic_g_empty==2 and mg_e==[]and gv_e==b"";ic_g0,mg0,gv0,b1o,b2o=_eg(bytes(512),bytes(512),40);assert ic_g0==192 and mg0==[0]*8 and gv0==b"" and b1o==bytes(512)and b2o==bytes(512);ic_f0,o0,gu0,f1o,f2o=_ef(bytes(512),bytes(512),[0]*8,b"",0x17,150);assert ic_f0==45 and o0==[]and gu0==0 and f1o==bytes(512)and f2o==bytes([0x17]*512);max_g_exc=max_f_exc=-10**9;n_cases=0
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
 for _ in range(32):
  bg=rng.randint(13,98);tjw=(128-bg)+55;inf=rng.randrange(128);b1=bytearray(512);b2=bytearray(512);f1=bytearray(512);f2=bytearray(512)
  for i in range(512):g1=bg+rng.randrange(70);b1[i],b2[i]=g1,min(255-g1,rng.randrange(50));f1[i],f2[i]=rng.randrange(90),rng.randrange(60)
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
  _nn=_ns3[(_ci+1)%3];_ov=min(6,_na+3);_g1=[[rng.randrange(60)for _ in range(512)]for _ in range(_na)];_g2=[[rng.randrange(50)for _ in range(512)]for _ in range(_ov)];_f1=[[rng.randrange(55)for _ in range(512)]for _ in range(_na)];_f2=[[rng.randrange(45)for _ in range(512)]for _ in range(_ov)];_mgs=[];_gvs=[]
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
 def run_a64(lines,regs,mem,rmap,max_steps=50000):
  lbs={};ins=[]
  for l in lines:
   if l.endswith(":"):lbs[l[:-1]]=len(ins)
   else:ins.append(l)
  R=dict(regs);C=0;Z=0;pc=0;st=0;rn=lambda t:"xzr" if t in("xzr","wzr")else rmap.get(t,t);gv=lambda t:0 if rn(t)=="xzr" else R[rn(t)]
  def sv(t,v):
   k=rn(t)
   if k!="xzr":R[k]=v&M64
  def addr(s):
   s=s.strip()[1:-1];ps=[x.strip()for x in s.split(",")];b=gv(ps[0])
   if len(ps)==1:return b
   if ps[1].startswith("#"):return(b+int(ps[1][1:],0))&M64
   o=gv(ps[1])
   if len(ps)==3:o=(o<<int(ps[2].split("#")[1],0))&M64
   return(b+o)&M64
  while 0<=pc<len(ins):
   st+=1;assert st<=max_steps;l=ins[pc];pc+=1;op,rest=l.split(None,1)if " " in l else(l,"")
   if op in("b.hs","b.ne"):
    if(op=="b.hs" and C==1)or(op=="b.ne" and Z==0):pc=lbs[rest.strip()]
    continue
   if op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*(\[[^\]]+\])(?:,\s*#(-?\d+))?$",rest);assert m;a=addr(m.group(3))
    if op=="ldp":sv(m.group(1),mem[a]);sv(m.group(2),mem[a+8])
    else:mem[a]=gv(m.group(1));mem[a+8]=gv(m.group(2))
    if m.group(4):breg=m.group(3)[1:-1].split(",")[0].strip();sv(breg,gv(breg)+int(m.group(4)))
    continue
   if op in("ld64b","st64b"):
    m=re.match(r"(\w+),\s*(\[[^\]]+\])$",rest);assert m;a=addr(m.group(2));assert a%64==0;r0=int(rmap.get(m.group(1),m.group(1))[1:])
    for _j in range(8):
     if op=="ld64b":sv(f"x{r0+_j}",mem[a+8*_j])
     else:mem[a+8*_j]=gv(f"x{r0+_j}")
    continue
   if op=="mov":ps=[x.strip()for x in rest.split(",")];sv(ps[0],gv(ps[1]));continue
   if op in("ldr","str","stadd"):
    m=re.match(r"(\w+),\s*(\[[^\]]+\])(?:,\s*#(-?\d+))?$",rest);assert m;a=addr(m.group(2))
    if op=="ldr":sv(m.group(1),mem[a])
    elif op=="str":mem[a]=gv(m.group(1))
    else:mem[a]=(mem.get(a,0)+gv(m.group(1)))&M64
    if m.group(3):breg=m.group(2)[1:-1].split(",")[0].strip();sv(breg,gv(breg)+int(m.group(3)))
    continue
   ps=[x.strip()for x in rest.split(",")]
   if op in("add","adds","adcs","adc"):
    a=gv(ps[1]);b=(int(ps[2][1:],0)if ps[2].startswith("#")else gv(ps[2]))
    if len(ps)==4:b=(b<<int(ps[3].split("#")[1],0))&M64
    ci=C if op in("adcs","adc")else 0;t=a+b+ci;sv(ps[0],t)
    if op in("adds","adcs"):C=1 if t>M64 else 0;Z=1 if(t&M64)==0 else 0
   elif op in("subs","sbcs","sbc"):
    a=gv(ps[1]);b=(int(ps[2][1:],0)if ps[2].startswith("#")else gv(ps[2]));ci=C if op in("sbcs","sbc")else 1;t=a+(b^M64)+ci;sv(ps[0],t)
    if op in("subs","sbcs"):C=1 if t>M64 else 0;Z=1 if(t&M64)==0 else 0
   elif op=="csel":sv(ps[0],gv(ps[1])if((ps[3]=="hs" and C==1)or(ps[3]=="ne" and Z==0))else gv(ps[2]))
   elif op=="sub":sv(ps[0],gv(ps[1])-gv(ps[2]))
   elif op=="ubfx":sv(ps[0],(gv(ps[1])>>int(ps[2][1:],0))&((1<<int(ps[3][1:],0))-1))
   elif op=="tst":Z=1 if(gv(ps[0])&int(ps[1][1:],0))==0 else 0
   elif op=="tbnz":
    if(gv(ps[0])>>int(ps[1][1:],0))&1:pc=lbs[ps[2]]
   elif op=="bic":sv(ps[0],gv(ps[1])&(~int(ps[2][1:],0)&M64))
   elif op=="lsl":sv(ps[0],gv(ps[1])<<int(ps[2][1:],0))
   elif op=="orr":
    b=gv(ps[2])
    if len(ps)==4:sh=ps[3].split();nsh=int(sh[1][1:],0);b=((b<<nsh)&M64)if sh[0]=="lsl" else(b>>nsh)
    sv(ps[0],gv(ps[1])|b)
   elif op=="mul":sv(ps[0],gv(ps[1])*gv(ps[2]))
   elif op=="umulh":sv(ps[0],(gv(ps[1])*gv(ps[2]))>>64)
   else:raise AssertionError(f"Unhandled op: {l}")
  return R,mem
 blks={nm:ex_blk(nm)for nm in("rev_b2_build_subchord_hdr","rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8","rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8","rev_build_prefix_u64_8x","rev_b2_memset_ff_u64","unit_run_4vec4_z12","unit_run_4vec4_neg_z12","row_fold6_a3_z12","row_fold6_a2_z12","row_fold6_a1_z12","row_fold6_a0_z12","row_fold6_store_z12","row_horner_u_mul_z12","row_red5_mid_z12","row_red5_pos_z12")}
 for nm,eo in(("rev_b2_build_hist_w1_stadd",44),("rev_b2_build_scatter_w1_u8",44),("rev_b2_build_hist_u8_stadd",52),("rev_b2_build_scatter_r1_u8",52),("rev_build_prefix_u64_8x",90),("rev_b2_memset_ff_u64",18),("unit_run_4vec4_z12",102),("unit_run_4vec4_neg_z12",102),("row_fold6_a3_z12",19),("row_fold6_a2_z12",19),("row_fold6_a1_z12",19),("row_fold6_a0_z12",19),("row_fold6_store_z12",2),("row_horner_u_mul_z12",17),("row_red5_mid_z12",30),("row_red5_pos_z12",40)):
  assert len([l for l in blks[nm]if not l.endswith(":")])==eo
 for wb,hn,sn in((1,"rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8"),(8,"rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8")):
  pm=97 if wb==1 else 251;nb=pm if wb==1 else(pm+7)//8;nbp=((nb+63)//64)*64;ds=37;pms=pm-ds;k0=13;ni=16;PBASE,KBASE,FBASE=0x10000,0x20000,0x40000;mem={}
  for i in range(nbp+2):mem[PBASE+8*i]=0xdeadbeef
  Rm,_=run_a64(blks["rev_b2_memset_ff_u64"],{**{f"x{j}":0 for j in range(8)},"x19":PBASE,"x20":8*nbp},mem,{"x_slot":"x19","x_cnt":"x20"});assert Rm["x20"]==0 and all(mem[PBASE+8*i]==0 for i in range(nbp));SBASE,TBASE=0x8000,0x9000;mem[SBASE]=(1<<20)|(ni<<10)|5;mem[TBASE+40]=k0;rm_hdr={"x_sc":"x19","x_tab0":"x20","x_k":"x21","x_kbase":"x22","x_p":"x23","x_cnt":"x24","x_d":"x25","x_d4":"x26","x_d2":"x27","x_pms":"x28","x_pms4":"x16","x_pms2":"x17"};rm_h={"x_d":"x25","x_pms":"x28","x_kbuf":"x12","x_hist":"x13","x_eight":"x14","x_cnt":"x24"};R,_=run_a64(blks["rev_b2_build_subchord_hdr"]+["mov x7, x21","subs x24, x24, #8"]+blks[hn],{"x19":SBASE,"x20":TBASE,"x22":0,"x23":pm,"x26":ds,"x27":1,"x16":pms,"x17":pm-1,"x12":KBASE,"x13":PBASE,"x14":8},mem,{**rm_hdr,**rm_h});assert R["x12"]==KBASE+8*ni and R["x7"]<pm and R["x25"]==ds and R["x28"]==pms;rm_p={"x_pos":"x20","x_cnt":"x22"};Rp,_=run_a64(blks["rev_build_prefix_u64_8x"],{"x20":PBASE,"x8":FBASE,"x22":nbp},mem,rm_p);assert Rp["x8"]==FBASE+8*ni and Rp["x22"]==0;off0={i:mem[PBASE+8*i]for i in range(nb)};om0=(2<<55)|100;rm_s={"x_kbuf":"x19","x_pos":"x20","x_om":"x21","x_cnt":"x22"};R2,_=run_a64(blks[sn],{"x19":KBASE,"x20":PBASE,"x21":om0,"x22":ni},mem,rm_s);assert R2["x21"]==om0+ni and R2["x22"]==0 and mem[PBASE+8*(nb-1)]==FBASE+8*ni;kref=k0
  for i in range(ni):
   kref=(kref-pms)if kref>=pms else(kref+ds);assert mem[KBASE+8*i]==kref;bi=kref if wb==1 else(kref>>3);rc=((kref&63)<<58)|(om0+i);assert(rc>>57)&1==0 and rc in[mem[a]for a in range(off0[bi],mem[PBASE+8*bi],8)]
 rng_u=random.Random(20261202);XBASE,CBASE=0x50000,0x60000;umem={};vecs=[]
 for ci in range(32):
  v0,v1=rng_u.randrange(r_bls),rng_u.randrange(r_bls);vecs.append((v0,v1))
  for j in range(4):umem[XBASE+ci*512+8*j]=(v0>>(64*j))&M64;umem[XBASE+ci*512+32+8*j]=(v1>>(64*j))&M64
 cols=[rng_u.randrange(32)for _ in range(16)]
 for idx,ci in enumerate(cols):umem[CBASE+8*idx]=ci*512
 for neg,bnm in((False,"unit_run_4vec4_z12"),(True,"unit_run_4vec4_neg_z12")):
  a0=rng_u.randint(-(1<<270),1<<270);a1=rng_u.randint(-(1<<270),1<<270);st0={"x19":CBASE,"x20":len(cols)-8,"x21":XBASE}
  for j in range(5):st0[f"x{8+j}"]=(a0>>(64*j))&M64;st0[f"x{13+j}"]=(a1>>(64*j))&M64
  Ru,_=run_a64(blks[bnm],st0,umem,{});g0=sum(Ru[f"x{8+j}"]<<(64*j)for j in range(5));g1=sum(Ru[f"x{13+j}"]<<(64*j)for j in range(5))
  if g0>=(1<<319):g0-=(1<<320)
  if g1>=(1<<319):g1-=(1<<320)
  e0=a0+(-1 if neg else 1)*sum(vecs[c][0]for c in cols);e1=a1+(-1 if neg else 1)*sum(vecs[c][1]for c in cols);assert g0==e0 and g1==e1
 secs={s:[l for l in blks[f"row_fold6_{s}_z12"]if not l.endswith(":")]for s in("a3","a2","a1","a0","store")}
 seq=secs["a3"]+blks["row_red5_mid_z12"]+secs["a2"]+blks["row_horner_u_mul_z12"]+blks["row_red5_mid_z12"]+secs["a1"]+blks["row_horner_u_mul_z12"]+blks["row_red5_pos_z12"]+secs["a0"]+blks["row_horner_u_mul_z12"]+blks["row_red5_pos_z12"]+secs["store"];assert len(seq)==269;mu=((1<<319)//r_bls)-(1<<64);BI=(1<<23)*r_bls;rl=[(r_bls>>(64*j))&M64 for j in range(4)];bl=[(BI>>(64*j))&M64 for j in range(5)];assert(r_bls-1)*u_abs+2*BI<0.7430*(1<<319)and(float(1<<255)/r_bls)+0.7430+1.0<3.0;wm=4096*255*(r_bls-1);rng=random.Random(20261129);cs=[[0]*6,[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1],[-1]*6,[r_bls-1]*6,[-(r_bls-1)]*6,[wm]*6,[-wm]*6,[wm,-wm,wm,-wm,wm,-wm],[-wm,wm,-wm,wm,-wm,wm],[wm,0,0,0,-wm,0],[0,wm,0,0,0,-wm]];cs+=[[rng.randint(-wm,wm)for _ in range(6)]for _ in range(56)];rm_c={"x_b":"x20","x_r":"x21","x_mu":"x26","x_u":"x27","x_out":"x28"};z_prod=(-u_abs)%r_bls
 for B in cs:
  mem={};BBASE,RBASE,OBASE=0x1000,0x2000,0x3000
  for k in range(6):
   for j in range(5):mem[BBASE+40*k+8*j]=(B[k]>>(64*j))&M64
  for j in range(4):mem[RBASE+8*j]=rl[j]
  for j in range(5):mem[RBASE+32+8*j]=bl[j]
  R0={"x20":BBASE,"x21":RBASE,"x22":rl[0],"x23":rl[1],"x24":rl[2],"x25":rl[3],"x26":mu,"x27":u_abs,"x28":OBASE};_,mem=run_a64(seq,R0,mem,rm_c);got=sum(mem[OBASE+8*j]<<(64*j)for j in range(4));ref=sum(B[k]*pow(z_prod,k,r_bls)for k in range(6))%r_bls;assert got==ref
 return dict(dense_build_a64_emu_ok=True,horner_269op_a64_emu_cases=70,chi_eq_u_bls_exact=True,ok=True)
def verify_b1a_ls64_live(kt,lk_cap,cap=1<<24):
 import random,struct;M64=(1<<64)-1;POISON=0xDEADBEEFDEADBEEF;bl={}
 for b in re.findall(r"```asm\n(.*?)```",kt,flags=re.S):
  ls=[l.strip()for l in b.splitlines()if l.strip()];m=re.match(r"^;\s*kernel:\s*(\S+)\s+",ls[0]);bl[m.group(1)]=[l for l in ls[1:]if not l.startswith(";")]
 rm_h={"x_off":23,"x_p":19,"x_end":24,"x_cnt":25};rm={"x_rem":27,"x_cap":17,"x_chk":16,"x_src":19,"x_dst":20,"x_p":20,"x_rxb":28,"x_cnt":25,"w_lp":26}
 def Rh(t,hdr):
  t=t.strip().lower();mp=rm_h if hdr else rm;return mp[t]if t in mp else int(t[1:])
 def A(s,hdr):
  m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s.strip());return Rh(m.group(1),hdr),int(m.group(2)or 0)
 code,lb=[],{}
 for nm in("rev_b1_bkt_hdr_cnt","rev_b1a_chunk_head","rev_b1_stream_pre128","rev_b1_stream_u128","rev_b1_stream_bin64","rev_b1a_chunk_mid","rev_b1a_apply_pre128","rev_b1a_apply_f_u128","rev_b1a_apply_f_bin64","rev_b1a_chunk_tail"):
  hdr=(nm=="rev_b1_bkt_hdr_cnt")
  for l in bl[nm]:
   if l.endswith(":"):lb[l[:-1]]=len(code)
   else:code.append((l,hdr))
 assert lb[".Lb1_empty"]==len(code);P=[]
 for ins,hdr in code:
  op,r=(ins.split(None,1)+[""])[:2];a=[x.strip()for x in re.split(r",(?![^\[]*\])",r)];P.append((op,a,hdr))
 def run(g,mem,sl):
  pc=n=n64=0;C=Z=0
  while pc<len(P):
   op,a,hdr=P[pc];pc+=1;n+=1
   if op=="dmb":pass
   elif op=="mov":g[Rh(a[0],hdr)]=g[Rh(a[1],hdr)]
   elif op=="cmp":x,y=g[Rh(a[0],hdr)],g[Rh(a[1],hdr)];C=x>=y;Z=x==y
   elif op=="csel":g[Rh(a[0],hdr)]=g[Rh(a[1],hdr)]if(C and not Z)else g[Rh(a[2],hdr)]
   elif op=="and":x=g[Rh(a[1],hdr)];y=(int(a[2][1:])&M64)if a[2].startswith("#")else g[Rh(a[2],hdr)];g[Rh(a[0],hdr)]=x&y
   elif op=="sub":x=g[Rh(a[1],hdr)];y=int(a[2][1:])if a[2].startswith("#")else g[Rh(a[2],hdr)];g[Rh(a[0],hdr)]=(x-y)&M64
   elif op in("subs","adds"):
    x=g[Rh(a[1],hdr)];y=int(a[2][1:])if a[2].startswith("#")else g[Rh(a[2],hdr)];v=(x-y)&M64 if op=="subs" else(x+y)&M64;C=(x>=y)if op=="subs" else(x+y>M64);g[Rh(a[0],hdr)]=v;Z=v==0
   elif op=="add":
    if len(a)==4 and a[3].lower().startswith("lsl #"):g[Rh(a[0],hdr)]=(g[Rh(a[1],hdr)]+(g[Rh(a[2],hdr)]<<int(a[3].split("#")[1])))&M64
    else:g[Rh(a[0],hdr)]=(g[Rh(a[1],hdr)]+int(a[2][1:]))&M64
   elif op in("b.lo","b.hs","b.eq","b.ne"):
    t={"b.lo":not C,"b.hs":C,"b.eq":Z,"b.ne":not Z}[op]
    if t:pc=lb[a[0]]
   elif op=="tbz":
    if not(g[Rh(a[0],hdr)]>>int(a[1][1:]))&1:pc=lb[a[2]]
   elif op in("ld64b","st64b"):
    b,_=A(a[1],hdr);assert g[b]%64==0;n64+=1;r0=Rh(a[0],hdr)
    if op=="ld64b":
     v=struct.unpack_from("<8Q",mem,g[b]);assert all(w!=POISON for w in v)
     for j in range(8):g[r0+j]=v[j]
    else:struct.pack_into("<8Q",mem,g[b],*[g[r0+j]for j in range(8)])
   elif op in("ldp","stp"):
    s2=",".join(a[2:]).strip();r1,r2=Rh(a[0],hdr),Rh(a[1],hdr);mp=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]!$",s2)
    if mp:
     b=Rh(mp.group(1),hdr);g[b]+=int(mp.group(2))
     if op=="ldp":g[r1],g[r2]=struct.unpack_from("<2Q",mem,g[b])
     else:struct.pack_into("<2Q",mem,g[b],g[r1],g[r2])
    else:
     b,po=A(s2,hdr)
     if op=="ldp":
      w1,w2=struct.unpack_from("<2Q",mem,g[b])
      if not hdr:assert w1!=POISON and w2!=POISON
      g[r1],g[r2]=w1,w2
     else:struct.pack_into("<2Q",mem,g[b],g[r1],g[r2])
     g[b]+=po
   elif op in("ldr","str"):
    s1=",".join(a[1:]).strip();r1=Rh(a[0],hdr);mo=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]$",s1)
    if mo:
     b=Rh(mo.group(1),hdr);ad=g[b]+int(mo.group(2))
     if op=="ldr":w1=struct.unpack_from("<Q",mem,ad)[0];assert w1!=POISON;g[r1]=w1
     else:struct.pack_into("<Q",mem,ad,g[r1])
    else:
     b,po=A(s1,hdr)
     if op=="ldr":w1=struct.unpack_from("<Q",mem,g[b])[0];assert w1!=POISON;g[r1]=w1
     else:struct.pack_into("<Q",mem,g[b],g[r1])
     g[b]+=po
   elif op=="staddb":b,_=A(a[1],hdr);assert g[b]<len(sl);sl[g[b]]=(sl[g[b]]+(g[Rh(a[0],hdr)]&255))&255
   else:raise AssertionError(ins)
  return n,n64
 rng=random.Random(20261201);mx=-1e9;t64=0;poison_pad_words=0;cases=[(k,cap)for k in range(256)]+[(k,1024)for k in(128,129,192,255,256,300)]+[(k,2048)for k in(256,257,384,385)];off_base=1024;l1a_base=4096;tot_pad=sum(((8*kl+63)&-64)for kl,_ in cases);rxb=((l1a_base+tot_pad+127)&-64);mem=bytearray(rxb+max(cap if cap<65536 else 4096,4096)+64)
 for a in range(l1a_base,l1a_base+tot_pad,8):struct.pack_into("<Q",mem,a,POISON)
 cur=l1a_base;bkt_pts=[]
 for k,(kl,_)in enumerate(cases):
  len_k=8*kl;padded_k=(len_k+63)&-64;pad_k=padded_k-len_k;assert cur%64==0 and 0<=pad_k<=56 and pad_k%8==0;struct.pack_into("<Q",mem,off_base+8*k,cur|pad_k);pts=[rng.randrange(512)for _ in range(kl)];bkt_pts.append(pts)
  for i,p in enumerate(pts):struct.pack_into("<Q",mem,cur+8*i,p)
  poison_pad_words+=pad_k//8;cur+=padded_k
 struct.pack_into("<Q",mem,off_base+8*len(cases),cur);assert cur==l1a_base+tot_pad and poison_pad_words>0
 for k,(kl,cp)in enumerate(cases):
  sl=bytearray(512);rf=bytearray(512)
  for p in bkt_pts[k]:rf[p]=(rf[p]+13)&255
  g=[0]*32;g[0]=k;g[23]=off_base;g[26]=13;g[28]=rxb;g[17]=cp;n,n64=run(g,mem,sl);t64+=n64;start_k=struct.unpack_from("<Q",mem,off_base+8*k)[0]&-64;assert sl==rf and g[19]==start_k+8*kl and g[27]==0 and n64==3*sum(min(8*kl-o,cp)//64 for o in range(0,8*kl,cp))
  if cp==cap:mx=max(mx,n-1.78125*kl)
  else:assert n<=1.78125*kl+mx+28*(-(-8*kl//cp)-1)
 lk=6.0+mx;assert lk<=lk_cap;rm2={"x_rx":15,"x_fcnt":14,"w_lp":28,"sp":31}
 def R2(t):
  t=t.strip().lower();return rm2[t]if t in rm2 else int(t[1:])
 code2,lb2=[],{}
 for nm in("rev_b2_rx_drain_pre128","rev_b2_rx_drain_u128","rev_b2_rx_drain_bin64"):
  for l in bl[nm]:
   if l.endswith(":"):lb2[l[:-1]]=len(code2)
   else:code2.append(l)
 P2=[]
 for ins in code2:
  op,r=(ins.split(None,1)+[""])[:2];a=[x.strip()for x in re.split(r",(?![^\[]*\])",r)];P2.append((op,a))
 b2_64=0
 for kl in range(256):
  tx=4096;sp0=32768;mem=bytearray(sp0+64);pts=[rng.randrange(512)for _ in range(kl)];sl=bytearray(512);rf=bytearray(512)
  for i,p in enumerate(pts):struct.pack_into("<Q",mem,tx+8*i,p);rf[p]=(rf[p]+19)&255
  g=[0]*32;g[15]=tx;g[14]=8*kl;g[28]=19;g[31]=sp0;g[1]=0x1111;g[2]=0x2222;g[3]=0x3333;pc=n2=0;C=Z=0
  while pc<len(P2):
   op,a=P2[pc];pc+=1;n2+=1
   if op in("subs","adds"):
    x=g[R2(a[1])];y=int(a[2][1:])if a[2].startswith("#")else g[R2(a[2])];v=(x-y)&M64 if op=="subs" else(x+y)&M64;C=(x>=y)if op=="subs" else(x+y>M64);g[R2(a[0])]=v;Z=v==0
   elif op=="add":g[R2(a[0])]=(g[R2(a[1])]+int(a[2][1:]))&M64
   elif op in("b.lo","b.hs","b.eq"):
    if{"b.lo":not C,"b.hs":C,"b.eq":Z}[op]:pc=lb2[a[0]]
   elif op=="tbz":
    if not(g[R2(a[0])]>>int(a[1][1:]))&1:pc=lb2[a[2]]
   elif op=="cbnz":
    if g[R2(a[0])]:pc=lb2[a[1]]
   elif op=="ld64b":
    m=re.match(r"^\[([^,\]]+)\]$",a[1]);b=R2(m.group(1));assert g[b]%64==0;b2_64+=1;v=struct.unpack_from("<8Q",mem,g[b])
    for j in range(8):g[R2(a[0])+j]=v[j]
   elif op in("ldp","stp"):
    s2=",".join(a[2:]).strip();r1,r2=R2(a[0]),R2(a[1]);mp=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]!$",s2)
    if mp:
     b=R2(mp.group(1));g[b]+=int(mp.group(2))
     if op=="ldp":g[r1],g[r2]=struct.unpack_from("<2Q",mem,g[b])
     else:struct.pack_into("<2Q",mem,g[b],g[r1],g[r2])
    else:
     m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s2);b=R2(m.group(1));po=int(m.group(2)or 0)
     if op=="ldp":g[r1],g[r2]=struct.unpack_from("<2Q",mem,g[b])
     else:struct.pack_into("<2Q",mem,g[b],g[r1],g[r2])
     g[b]+=po
   elif op in("ldr","str"):
    s1=",".join(a[1:]).strip();r1=R2(a[0]);mo=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]$",s1)
    if mo:
     b=R2(mo.group(1));ad=g[b]+int(mo.group(2))
     if op=="ldr":g[r1]=struct.unpack_from("<Q",mem,ad)[0]
     else:struct.pack_into("<Q",mem,ad,g[r1])
    else:
     m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s1);b=R2(m.group(1));po=int(m.group(2)or 0)
     if op=="ldr":g[r1]=struct.unpack_from("<Q",mem,g[b])[0]
     else:struct.pack_into("<Q",mem,g[b],g[r1])
     g[b]+=po
   elif op=="staddb":m=re.match(r"^\[([^,\]]+)\]$",a[1]);b=R2(m.group(1));sl[g[b]]=(sl[g[b]]+(g[R2(a[0])]&255))&255
   else:raise AssertionError(f"b2 drain op: {op} {a}")
  assert sl==rf and g[15]==tx+8*kl and g[31]==sp0 and(g[1],g[2],g[3])==(0x1111,0x2222,0x3333)
 return dict(b1a_cases=266,b1a_long_lk_live=round(lk,4),ld64b_ops=t64,p64_poison_pad_words=poison_pad_words,p64_hdr_e2e_ok=True,b2_rx_cases=256,b2_rx_ld64b_ops=b2_64,unaligned=0)
def slab_map_disjoint():
 iv=[(c<<58,(c<<58)+(1<<57))for c in range(64)]+[((c<<58)+(1<<57),(c+1)<<58)for c in range(9)]+[((9<<58)+(1<<57),(9<<58)+(1<<57)+(1<<24))];iv.sort();assert len(iv)==74 and all(a%64==0 and 0<=a<b<=1<<64 for a,b in iv)and all(iv[i][1]<=iv[i+1][0]for i in range(len(iv)-1));return True
def check_doc_code_sync(root,led,op,cl,dres=None,p2_live=None,pool=None):
 root=Path(root);names=("proof.md","STORAGE.md","RANK-BRIDGE.md","ADAPTIVE.md","DESCENT.md","KERNELS.md","KERNELS_LA.md","KERNELS_NTT.md","submission.json");docs={nm:(root/nm).read_text()for nm in names};proof,storage,rbridge,adaptive,descent,kernels,kla,kntt,sub_txt=[docs[nm]for nm in names];sc=json.loads(sub_txt)["claims"][0]["score"];assert F(int(sc["numerator"]),int(sc["denominator"]))==F(led["claim_p"]);assert led["claim_p"]in proof and led["claim_p"]in sub_txt;assert led["exp_run_claim"]in proof and led["exp_run_claim"]in sub_txt;assert str(led["K_gate"])in proof and str(led["K_gate"])in sub_txt;assert led["p_floor"]in proof and led["p_floor"]in sub_txt;assert led.get("track_claim")==led["claim_p"];assert led.get("p_cold_target","0.39")in proof and led.get("p_cold_target","0.39")in sub_txt;assert f"{op['lf']:.2f}" in proof and f"{op['lg']:.2f}" in proof;assert f"{cl['c_cof_2d_upper_live']:.5f}" in proof and f"{cl['c_cof_2d_upper_live']:.5f}" in kla and f"{cl['c_cof_2d_upper_live']:.5f}" in sub_txt
 assert "[77.00]" in proof and "[77.00]" in kla and "[77.00]" in sub_txt;assert f"{cl['band_u']:.4f}" in proof and f"{cl['band_mem_eib']:.3f} EiB" in proof and f"{cl['band_mem_eib']:.3f} EiB" in storage;assert f"{cl['la_u']:.4f}" in proof;assert f"{cl['slab_owner_eib']:.3f}" in storage and f"{cl['slab_owner_eib']:.3f}" in kernels;assert f"{cl['pt_own_frac']:.4f}" in storage and "524,288" in storage and "524,288" in proof;assert f"{cl['L_max_shells'][0]:.2f}" in kernels and f"{cl['L_max_shells'][0]:.2f}" in proof;assert f"{cl['ret_mult_f_min']:.5f}" in proof and f"{cl['ret_mult_g_min']:.5f}" in proof and f"{cl['log2_rels_2se_live']:.6f}" in proof;assert f"{cl['ret_mult_f_min']:.5f}" in descent and f"{cl['ret_mult_g_min']:.5f}" in descent and f"{cl['log2_rels_2se_live']:.6f}" in descent;assert f"{op['lf']:.2f}" in descent and f"{op['lg']:.2f}" in descent;assert "5.591 EiB" in storage and "5.591 EiB" in proof and "5.591 EiB" in kla
 if pool is not None:assert f"{pool['se_y_bits']:.5f}" in proof
 assert "ld64b x0, [x16]" in kernels and "st64b x0, [x16]" in kernels and "ld64b x0, [x20]" in kntt and "st64b x0, [x10]" in kntt and "ntt_unpack56_ls64" in kntt and "ntt_crt3_garner56" in kntt and "ntt_repack56_ls64" in kntt and "ntt_unpack48_ls64" in kntt and "ntt_crt3_garner48" in kntt and "ntt_repack48_ls64" in kntt and "LD64B" in proof and "ST64B" in proof;assert "0.5311" in kernels and "0.5311" in proof and f"{cl['ipc_tot']:.4f}" in proof and f"{cl['ipc_tot']:.4f}" in sub_txt and f"{cl['ipc_sieve']:.4f}" in proof;assert f"{cl['m1a_bld_eib']:.3f} EiB" in storage and f"{cl['m2_rot_bld_eib']:.3f} EiB" in storage and f"{cl['m2_rot_bld_eib']:.3f} EiB" in kernels and f"{cl['m2_rot_bld_eib']:.3f} EiB" in proof and f"{cl['m2_w8_bld_eib']:.3f} EiB" in storage and f"{cl['max_1own_bld_eib']:.3f} EiB" in storage;assert "0.000002502" in proof and "0.000003910" in proof and "0.869368" in proof and "8.0956" in proof and "8.0956" in kla;assert "0.00000550" in proof and "0.00000880" in proof and "texc = 6" in proof and "t_mid_lo = 0.70" in proof and "K_cap = 2.20" in proof and "BIN = 1" in proof and "0.032" in descent
 if p2_live is not None:
  g=p2_live["l1_geom_live"];assert g["rounding_cell_exact_cover_ok"]is True;assert f"{g['E_q_exact_256']:.6f}" in proof and f"{g['R_cov_shells'][0]:.2f}" in proof
 if dres is not None:
  phi_s=f"{dres['phi_tree']:.6f}";assert phi_s in adaptive and phi_s in descent and phi_s in proof and phi_s in sub_txt;mf_s,mg_s=f"{dres['descent_miss_f_min_ratio']:.4f}x",f"{dres['descent_miss_min_ratio']:.4f}x";assert mf_s in proof and mf_s in descent and mg_s in proof and mg_s in descent;hc_s=f"{dres['hea_surv_analytic']['min_side_cushion']:.3f}";assert hc_s in proof and hc_s in descent and hc_s in adaptive and f"max_R_used = {dres['max_R_used']}" in proof
 assert "32,768" in proof and "0.6792x" in proof and "0.6792x" in rbridge and "177/177" in proof and "177/177" in rbridge;assert "strict_dec_q15_100" in proof and "strict_dec_q15_100" in adaptive and "strict_dec_q15_100" in descent and "strict_dec_q15_100" in sub_txt;assert "268,436,191" in proof and "268,436,191" in adaptive and "268,436,191" in descent and "Cantelli" in adaptive and "Cantelli" in proof and "Cantelli" in descent and "Cantelli" in sub_txt and "H5-Var" in adaptive and "H5-Var" in proof and "F_max = 3.0" in adaptive and "104" in proof and "104" in kernels
 stale_all=("107.961664","104.639735","105.997323","105.575676","105.575675","102.4206","101.9659","0.92736","4.9167","3.4868","<= 8.80","H2_ALLOW = 1.005","0.5025","7.6062","82.7436","15.90","253.70","c_row_chi = 430.0","<= 1.785","<= 2.820","<= 3.957","<= 49.0","= 8.95","c_lbkt = 1.70","0.3432","5.491 EiB","91 raw-opcode","79 ASM blocks","1.6875 = c_lbkt",
 "107.878549","104.556620","105.914208","105.468867","101.960351","102.631266","99.5297","93.5208","82.2375","0.59497","0.5020","0.50199","367.76","BOUND_CELL = 4,400","BOUND_CELL=4400","SIEVE_HIT = 1,400","SIEVE_HIT=1400","1277.92","0.445822","0.0015626","c_det_one = 440","BOOT16 = (230, 277, 13, 2)","0.0000460","0.0001050","8.767","11.003","15.86","253.66","8.730 EiB","6.014 EiB","0.3759","7198549318337727767","p_floor = 0.9994","p_floor=0.9994","107.806578","104.484650","105.842281","7198333238692780015","Heterogeneous Janson","Negative Binomial","NB_ALPHA = 0.5","NB_ALPHA=0.5","P0_FLOOR = 0.001","P0_FLOOR=0.001","alpha_NB","Gemi"+"ni 4","Anti"+"gravity","highmu_narrow100","4-rung","U=1024..16384",
 "107.694244","104.372316","105.730481","105.384796","105.384795","4.3147","0.4806","0.48057","0.09375 EiB","57.882","9.101 EiB","0.5688","94 raw-opcode","94 ASM blocks","94 blocks","94/94","preserved ASM blocks below","17.87","0.0017962","1.837127",
 "107.695453","104.373525","105.731690","105.386333","102.3774","100.286717","102.047943","99.5947","82.2094","92.6977","7195669322611247380","0.46396","0.4852","4.3193","5.152 EiB","0.0000260","0.0000620","0.455672","1667.15","0.0017963","1.837128","c_det_one = 503","BOOT16 = (235, 291, 12, 2)","74.40","74.76","7.209 EiB","9.359 EiB","116.016","391.25","97/97","97 raw-opcode","97 blocks","c_thin = 0.18","LX = 68.25","ecm_split_expected",
 "106.738602","103.416674","104.775099","104.317597","100.382582","100.585926","0.96445","0.5395","5.6923","4.531 EiB","13.974 EiB","0.35156 EiB","131,072-Owner","c_thin = 0.088","LX = 68.75","76.25","0.00000740","0.00001325","7.8790","7.5836","8.092","nonunit_ub = 0.136","10.5520","100 raw-opcode","97 ASM blocks","12.299 EiB","89.9856","276,956.84","985.89","2/48 = 0.0417","0.060, 0.075","p0_max <= 0.001870","p0_max<=0.001870")
 for fn,txt in docs.items():
  for tok in stale_all:assert tok not in txt,f"stale token {tok!r} in {fn}"
  assert re.search(r"\brbit\b",txt,re.I)is None
 for tok in("2e59ff13","3ca137d5","d854875f","a48dde93","52664038","de46f228","a1d2e1bc","8ed5840d","b47f3530","e9a21f56","a120f898","byte-identical","baseline","prior version"):
  assert tok not in sub_txt.lower()
 return dict(docs_checked=len(docs),stale_tokens_checked=len(stale_all),sync_ok=True)
