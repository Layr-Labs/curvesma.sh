import json
import math
import re
from fractions import Fraction as F
from pathlib import Path
_SP=math.sumprod
def _ntt3_2d_56b_opt(M_prod_64):
 import cm_models as CM
 m64=math.ceil(max(M_prod_64,1.0))
 if m64<=(1<<52):
  k=max(2,(m64-1).bit_length())
  mtot=(3*(1<<(k-2))) if (k>=3 and 3*(1<<(k-2))>=m64) else(1<<k)
  return CM.ntt3_F(m64),mtot
 m56=math.ceil(m64*64.0/56.0)
 assert m56*((1<<56)-1)**2<CM.NTT3_PROD, "56b NTT3 dynamic range overflow!"
 L56=math.ceil(m56/2.0)
 best,best_mtot=1e30,0
 k_tot=max(4,(L56-1).bit_length())
 for k1 in range(max(2,k_tot//2-2),min(50,k_tot//2+3)):
  K1=1<<k1
  K2=math.ceil(L56/K1)
  def best_1d(req):
   k=max(2,(req-1).bit_length())
   cands=[(1<<k,k,False)]
   if k>=3 and 3*(1<<(k-2))>=req:
    cands.append((3*(1<<(k-2)),k-2,True))
   return min(cands,key=lambda x:x[0])
  N1,k1n,r3_1=best_1d(2*K1)
  N2,k2n,r3_2=best_1d(2*K2)
  assert N1<=3*(1<<52) and N2<=3*(1<<52)
  assert (N1*N2)*((1<<56)-1)**2<CM.NTT3_PROD
  c_r=37.50*k1n+(26.0 if (k1n&1) else 0.0)+(144.0 if r3_1 else 0.0)
  c_c=37.50*k2n+(26.0 if (k2n&1) else 0.0)+(144.0 if r3_2 else 0.0)
  cost=float(N1*N2)*(c_r+c_c+100.0+1024.0+40.0)
  if cost<best:
   best,best_mtot=cost,N1*N2
 return best,best_mtot
def ntt3_2d_56b_F(M_prod_64):
 return _ntt3_2d_56b_opt(M_prod_64)[0]
def ntt3_2d_56b_mtot(M_prod_64):
 return _ntt3_2d_56b_opt(M_prod_64)[1]
def gbatch_ntt3_2d(pbits,leaf=9,c_leaf=32768.0):
 SP=math.ceil(pbits/64.0)
 L=max(1,math.ceil(math.log2((SP+1)/leaf)))
 G=L+4
 n=lambda j:leaf*(1<<j)
 PT=sum((1<<(L-j))*(ntt3_2d_56b_F(2*n(j-1))+4.0*n(j-1)) for j in range(1,L+1))
 RT=sum((1<<(L-j))*((5.0/3.0)*ntt3_2d_56b_F(n(j)+G)+4.0*(n(j-1)+G)) for j in range(1,L+1))
 return (PT+RT+3.0*ntt3_2d_56b_F(2*(max(SP,n(L))+G)))/(1<<L)+c_leaf
def _verify_binary_split_prime_tree_live():
 import cm_models as CM
 ps=CM.primes_upto(256)
 def build(arr):
  if len(arr)==1:
   return (arr[0],None,None)
  mid=len(arr)//2
  L,R=build(arr[:mid]),build(arr[mid:])
  return (L[0]*R[0],L,R)
 tree=build(ps)
 P_hi=tree[0]
 def split(S,node,out):
  if S==1:
   return
  prod_v,left,right=node
  if left is None:
   e=0
   while S%prod_v==0:
    S//=prod_v
    e+=1
   assert S==1 and e>=1
   out[prod_v]=e
   return
  g_l=math.gcd(S,left[0]%S)
  S_l,S_r=g_l,S//g_l
  while (g2 := math.gcd(S_l,S_r))>1:
   S_l*=g2
   S_r//=g2
  assert S_l*S_r==S and math.gcd(S_l,S_r)==1
  split(S_l,left,out)
  split(S_r,right,out)
 for N,exp_f,exp_r in (
 (2**4*17**3*31**2*97*251*1009*10007,{2:4,17:3,31:2,97:1,251:1},1009*10007),
 (3**5*19**4*131**2*241*65537,{3:5,19:4,131:2,241:1},65537),
 (1009*65537,{},1009*65537),
 ):
  S0=math.gcd(N,P_hi%N)
  rem=N//S0
  while (g2 := math.gcd(S0,rem))>1:
   S0*=g2
   rem//=g2
  assert S0*rem==N and math.gcd(rem,P_hi)==1 and rem==exp_r
  got={}
  split(S0,tree,got)
  assert got==exp_f
  chk=rem
  for p,e in got.items():
   chk*=p**e
  assert chk==N
 return True
def band_split_2d_ntt3_cost(p_hi=48.0,n_rels_upper=2.0**63.790):
 import cm_models as CM
 assert _verify_binary_split_prime_tree_live()
 pbits=1.01*(2.0**p_hi)/CM.LN2
 H=math.ceil(math.log2(1.25506*(2.0**p_hi)/(p_hi*CM.LN2)))
 c_tdiv16=6542.0*(6.0*(10.0+12.0)+48.0)
 c_gcd_768=10.0*CM.MONT5*((12.0/5.0)**2)
 c_f0=gbatch_ntt3_2d(pbits,leaf=10,c_leaf=32768.0)
 c_g0=gbatch_ntt3_2d(pbits,leaf=12,c_leaf=32768.0)
 c_tree_per_rel=c_f0+c_g0+14.0*c_gcd_768
 for h in range(H):
  pb_h=max(1024.0,pbits/(2.0**(h+1)))
  cf_h=gbatch_ntt3_2d(pb_h,leaf=10,c_leaf=32768.0)
  cg_h=gbatch_ntt3_2d(pb_h,leaf=12,c_leaf=32768.0)
  c_tree_per_rel+=40.0*(cf_h+7.0*c_gcd_768)+48.0*(cg_h+7.0*c_gcd_768)
 sp48=math.ceil(pbits/64.0)
 c_build_t48=math.ceil(math.log2(sp48))*ntt3_2d_56b_F(sp48)+100.0*sp48
 c_partial_run=(H+1)*4.0*math.ceil(math.log2(sp48))*ntt3_2d_56b_F(sp48)
 assert (H+1)*sp48*8.0<(1<<54)
 c_rel=c_tdiv16+c_tree_per_rel+(1<<24)
 c_tot_run=n_rels_upper*c_rel+c_partial_run+c_build_t48
 return c_rel,math.log2(c_tot_run/20000.0)
def exact_pmf_ccdf(qr,nb,sb,sf,lb=None,kmax=4):
 st=qr.step
 n=round(nb/st)
 C=qr._get_C(sf)
 W=len(C)-1
 if n<0 or n>qr.length:
  return[0.0]*(W+1),[0.0]*(W+2)
 D_m=qr.length if qr.length<2048 else 2048
 if sf:
  rb=(math.floor(math.ceil(nb)/qr._lmin)+1)*0.0625
  b=9**9 if sb is None else math.floor((sb-rb-0.125)/st)
  if b<0:
   return[0.0]*(W+1),[0.0]*(W+2)
  lim=n if n<D_m else D_m
  lim_b=D_m if b>=lim else b
  m,m_lo,m_hi=qr._m_conv(lim_b,None,True)
  scale=qr.sel_norm/qr.denominator[n]
 else:
  lim=n if n<D_m else D_m
  if sb is None:
   lim_b=D_m
   win=None
  else:
   lim_b=math.floor((sb+0.25)/st)
   if lim_b<0:
    return[0.0]*(W+1),[0.0]*(W+2)
   if lim_b>D_m:
    lim_b=D_m
   win=(kmax,lb,(qr.cap(nb)+2)/16.0+0.25)
  m,m_lo,m_hi=qr._m_conv(lim_b,win,False)
  scale=1.0/qr.denominator[n]
 qi=qr.q_i
 D=qr._dmax
 span=2*D+1
 cache_rev=getattr(qr, "_C_rev_cache",None)
 if cache_rev is None:
  cache_rev={}
  qr._C_rev_cache=cache_rev
 crev=cache_rev.get(sf)
 if crev is None:
  crev=[]
  for wv in range(W+1):
   row=C[wv]
   j0=next((j for j,x in enumerate(row) if x!=0.0),span)
   j1=span-1-next((j for j,x in enumerate(reversed(row)) if x!=0.0),span)
   crev.append((row[j0:j1+1][::-1],j0,j1) if j0<=j1 else None)
  cache_rev[sf]=crev
 k_max_m=lim if lim<m_hi else m_hi
 pmf=[0.0]*(W+1)
 w_lo=(n-k_max_m-D)//qi
 if w_lo<0:
  w_lo=0
 w_hi=(n-m_lo+D)//qi+1
 if w_hi>W:
  w_hi=W
 sp=_SP
 for wv in range(w_lo,w_hi+1):
  ent=crev[wv]
  if ent is None:
   continue
  rrev,j0,j1=ent
  nbj=n-(wv*qi-D)
  k0=nbj-j1
  k1=nbj-j0
  if k0<m_lo:
   k0=m_lo
  if k1>k_max_m:
   k1=k_max_m
  if k0<=k1:
   o0=k0-(nbj-j1)
   pmf[wv]=sp(m[k0:k1+1],rrev[o0:o0+(k1-k0+1)])*scale
 ccdf=[0.0]*(W+2)
 acc=0.0
 for wv in range(w_hi,-1,-1):
  acc+=pmf[wv]
  ccdf[wv]=0.0 if acc<0.0 else(1.0 if acc>1.0 else acc)
 return pmf,ccdf
def eval_cold_np_2d_collection(
pool,op,det,ret_f,cst_f,ret_g_sh,cst_g_sh,p_f,p_g_shells,
c_fbatch,c_g_extra,stage_b_sp_fn,
):
 import cm_models as CM
 lf,lg=op["lf"],op["lg"]
 alpha_f,alpha_g_ge3,kap2_g=op["alpha_f"],op["alpha_g_ge3"],op["kap2_g"]
 q_g=float(det["b1_q_g"])
 q_f=float(det["b1_q_f"])
 assert abs(q_g-q_f)<1e-12, "Unweighted 2D-NP sum S_f + S_g requires q_f == q_g!"
 sbf,sbg=float(det["sbf"]),float(det["sbg"])
 delta_jw=int(det["delta_jw"])
 assert delta_jw>=1, "delta_jw must be positive!"
 _slg=float(det["sl_g_tgt"])
 _tlo=int(det["tg_u8_min"])
 _thi=int(det["tg_u8_max"])
 _kh_g,_kh_f=float(det.get("kh_g",0.08)),float(det.get("kh_f",0.08))
 _rmg=max(round(b/q_g)/b for b in[33.0+i/16.0 for i in range(625)])
 hs=float(pool.get("hist_step",0.25))
 hh=0.5*hs
 v_shares=list(pool["v_shares"])
 hist_shells=pool["hist_shells"]
 assert abs(p_g_shells[0]-p_g_shells[1])<1e-12, "Inactive Direct-1 uses shared p_g across shells!"
 p_g=float(p_g_shells[0])
 ret_g,cst_g=ret_g_sh[0],cst_g_sh[0]
 _,_chk_rf=exact_pmf_ccdf(ret_f,540.25,sbf,True)
 assert max(abs(_chk_rf[w]-ret_f.at_u8(540.25,w,sbf)) for w in range(len(_chk_rf)-1))<1e-11
 _,_chk_cg=exact_pmf_ccdf(cst_g,664.0,sbg,False,lg,int(sbg//p_g))
 assert max(abs(_chk_cg[w]-cst_g.survivor_upper_u8(664.0,w,sbg,lg,int(sbg//p_g))) for w in range(len(_chk_cg)-1))<1e-11
 uniq_bf=sorted({r[0] for k in range(2) for r in hist_shells[k]})
 uniq_bgo=sorted({r[1] for k in range(2) for r in hist_shells[k]})
 all_bf_pts=sorted({x for bf in uniq_bf for x in (bf,bf+hs)})
 all_bgo_pts=sorted({x for bgo in uniq_bgo for x in (bgo,bgo+hs)})
 wc_bf_pts=sorted({x for k in range(2) for r in hist_shells[k] if r[3]>0.0 for x in (r[0],r[0]+hs)})
 wc_bgo_pts=sorted({x for k in range(2) for r in hist_shells[k] if r[3]>0.0 for x in (r[1],r[1]+hs)})
 _cfa_pt={x:exact_pmf_ccdf(cst_f,x,None,False)[1] for x in all_bf_pts}
 _cf_pt={x:exact_pmf_ccdf(cst_f,x,sbf,False,lf,int(sbf//p_f))[1] for x in all_bf_pts}
 _rf_pt={x:exact_pmf_ccdf(ret_f,x,sbf,True)[1] for x in wc_bf_pts}
 _cga_pt={x:exact_pmf_ccdf(cst_g,x,None,False)[1] for x in all_bgo_pts}
 _cg_pt={x:exact_pmf_ccdf(cst_g,x,sbg,False,lg,int(sbg//p_g))[1] for x in all_bgo_pts}
 _rg_pt={x:exact_pmf_ccdf(ret_g,x,sbg,True)[1] for x in wc_bgo_pts}
 W_F=len(_cfa_pt[all_bf_pts[0]])-2
 W_G=len(_cga_pt[all_bgo_pts[0]])-2
 _wf_off=W_F+1
 _z_f=[0.0]*(W_F+W_G+4)
 f_tab={}
 for bf in uniq_bf:
  sfa=[min(1.0,1.25*(a if a>b else b)) for a,b in zip(_cfa_pt[bf],_cfa_pt[bf+hs])]
  cs=[min(1.0,1.25*(a if a>b else b)) for a,b in zip(_cf_pt[bf],_cf_pt[bf+hs])]
  if bf in _rf_pt and (bf+hs) in _rf_pt:
   crm=[0.5*(a+b) for a,b in zip(_rf_pt[bf],_rf_pt[bf+hs])]
   crh=_rf_pt[bf+hs]
   crm_r=crm[::-1]+[crm[0]]*(W_G+2)
   crh_r=crh[::-1]+[crh[0]]*(W_G+2)
  else:
   crm_r=crh_r=_z_f
  qf=min(1.0,2.0*CM.rho_exact((bf+alpha_f)/lf))
  ef_c=bf+hh+alpha_f;ef_h=bf+hs+alpha_f
  f_tab[bf]=(
  crm_r,crh_r,
  cs[::-1]+[cs[0]]*(W_G+2),
  sfa[::-1]+[sfa[0]]*(W_G+2),
  qf,CM.rho_db(ef_c/lf,ef_c),CM.rho_db(ef_h/lf,ef_h),
  )
 def _nz_span(arr):
  lo=0;n=len(arr)
  while lo<n and arr[lo]==0.0:
   lo+=1
  if lo>=n:
   return (n,-1,arr)
  hi=n-1
  while hi>lo and arr[hi]==0.0:
   hi-=1
  return (lo,hi,arr)
 _z_g=(W_G+1,-1,[])
 g_tab={}
 for bgo in uniq_bgo:
  cca=[min(1.0,a if a>b else b) for a,b in zip(_cga_pt[bgo],_cga_pt[bgo+hs])]
  cs=[min(1.0,a if a>b else b) for a,b in zip(_cg_pt[bgo],_cg_pt[bgo+hs])]
  pa=_nz_span([max(0.0,cca[w]-cca[w+1]) for w in range(W_G+1)])
  pb=_nz_span([max(0.0,cs[w]-cs[w+1]) for w in range(W_G+1)])
  if bgo in _rg_pt and (bgo+hs) in _rg_pt:
   crm=[0.5*(a+b) for a,b in zip(_rg_pt[bgo],_rg_pt[bgo+hs])]
   crh=_rg_pt[bgo+hs]
   prm=_nz_span([max(0.0,crm[w]-crm[w+1]) for w in range(W_G+1)])
   prh=_nz_span([max(0.0,crh[w]-crh[w+1]) for w in range(W_G+1)])
  else:
   prm=prh=_z_g
  eg_c=bgo+hh+alpha_g_ge3+1.0+kap2_g;eg_h=bgo+hs+alpha_g_ge3+1.0+kap2_g
  g_tab[bgo]=(prm,prh,pa,pb,cca,cs,CM.rho_db(eg_c/lg,eg_c),CM.rho_db(eg_h/lg,eg_h))
 _tgf=lambda x:max(_tlo,min(_thi,max(int(round((x-_slg)/q_g)),128+math.floor(x*_rmg)-255)))
 _tg_ok=set()
 _csb_g_c={};_csb_f_c={}
 ysum_mid=ysum_rethi=ysum_strict_hi=c_cof_live=sga_mean=max_cca=f_prim_tot=var_sh_tot=0.0
 _nf_cond_num=_ng_cond_num=_w_cond_den=0.0
 max_bg_seen=0.0
 _w_pairs={}
 _ret_pair_cache={};_cof_pair_cache={}
 sp=_SP
 _ret_get=_ret_pair_cache.get;_cof_get=_cof_pair_cache.get
 _tg_in=_tg_ok.__contains__;_tg_add=_tg_ok.add
 _csbg_get=_csb_g_c.get;_csbf_get=_csb_f_c.get
 for k in range(2):
  vk=v_shares[k]
  ym_k=yr_k=ysh_k=ysh2_k=cc_k=sga_k=wk_k=fp_k=0.0
  for _row in hist_shells[k]:
   bf,bgo,bgm,wc,wk,_tgu=_row
   if bgm>max_bg_seen:
    max_bg_seen=bgm
   _tk=(bgo,_tgu)
   if not _tg_in(_tk):
    assert _tlo<=_tgu<=_thi and _tgu>=_tgf(bgo) and (128-_tgu)+math.floor((bgo+hs)*_rmg)<=248<=255
    _tg_add(_tk)
   tjw=_tgu+delta_jw
   _pk3=(bf,bgo,_tgu)
   crm_r,crh_r,cs_r,sfa_r,qf,rf_c0,rf_h0=f_tab[bf]
   prm,prh,pa,pb,cca,cs_g,rg_c0,rg_h0=g_tab[bgo]
   _bidx=_wf_off-tjw
   a0_base=_tgu if _tgu>=(tjw-W_F) else(tjw-W_F)
   if wc>0.0:
    fp_k+=wc
    _rv=_ret_get(_pk3)
    if _rv is None:
     mlo,mhi,marr=prm
     a0=a0_base if a0_base>mlo else mlo
     ret_m=sp(marr[a0:mhi+1],crm_r[_bidx+a0:_bidx+mhi+1]) if a0<=mhi else 0.0
     hlo,hhi,harr=prh
     a0=a0_base if a0_base>hlo else hlo
     ret_h=sp(harr[a0:hhi+1],crh_r[_bidx+a0:_bidx+hhi+1]) if a0<=hhi else 0.0
     _rv=(ret_m,ret_h)
     _ret_pair_cache[_pk3]=_rv
    else:
     ret_m,ret_h=_rv
    p_sm=rf_c0*rg_c0;p_sm_hi=rf_h0*rg_h0
    ym_k+=wc*p_sm*ret_m
    yr_k+=wc*p_sm*ret_h
    _ysh=p_sm_hi*ret_h
    ysh_k+=wc*_ysh
    ysh2_k+=wc*_ysh*_ysh
    if ret_h>0.0:
     _wsh=vk*wc*_ysh
     _nf_cond_num+=_wsh*(bf+hh)
     _ng_cond_num+=_wsh*(bgo+hh)
     _w_cond_den+=_wsh
     _ck=(int(bf),int(bgo),_tgu)
     _w_pairs[_ck]=_w_pairs.get(_ck,0.0)+_wsh
   if wk>0.0:
    _cv=_cof_get(_pk3)
    if _cv is None:
     alo,ahi,aarr=pa
     a0=a0_base if a0_base>alo else alo
     peg=sp(aarr[a0:ahi+1],sfa_r[_bidx+a0:_bidx+ahi+1]) if a0<=ahi else 0.0
     blo,bhi,barr=pb
     a0=a0_base if a0_base>blo else blo
     if a0<=bhi:
      _bs=barr[a0:bhi+1]
      pef=sp(_bs,sfa_r[_bidx+a0:_bidx+bhi+1])
      pfb=sp(_bs,cs_r[_bidx+a0:_bidx+bhi+1])
     else:
      pef=pfb=0.0
     _cv=(peg,pef,pfb)
     _cof_pair_cache[_pk3]=_cv
    else:
     peg,pef,pfb=_cv
    csb_g=_csbg_get(bgm)
    if csb_g is None:
     csb_g=stage_b_sp_fn(float(bgm),_kh_g)
     _csb_g_c[bgm]=csb_g
    csb_f=_csbf_get(bf)
    if csb_f is None:
     csb_f=stage_b_sp_fn(float(bf+hs),_kh_f)
     _csb_f_c[bf]=csb_f
    p_both=pfb if pfb<(cs_g[_tgu]*qf) else(cs_g[_tgu]*qf)
    c_fb=pfb*c_fbatch+p_both*c_g_extra
    cc_k+=wk*(peg*(6500.0+csb_g)+pef*(20000.0+csb_f)+c_fb)
    _cca_v=cca[_tgu]
    if _cca_v>max_cca:
     max_cca=_cca_v
    sga_k+=wk*_cca_v
    wk_k+=wk
  assert abs(wk_k-1.0)<1e-9
  ysum_mid+=vk*ym_k;ysum_rethi+=vk*yr_k;ysum_strict_hi+=vk*ysh_k
  c_cof_live+=vk*cc_k;sga_mean+=vk*sga_k;f_prim_tot+=vk*fp_k
  var_sh_tot+=(vk*vk)*max(0.0,ysh2_k-ysh_k*ysh_k)/float(pool["n_draws_shell"])
 _sd_f_c={};_sd_g_c={}
 def ret_2d_single_draw(l2f,l2go,tgu,_shk):
  tjw=tgu+delta_jw
  bf_q=round(l2f*4.0)*0.25
  bgo_q=round(l2go*4.0)*0.25
  cf_r=_sd_f_c.get(bf_q)
  if cf_r is None:
   cf=exact_pmf_ccdf(ret_f,bf_q,sbf,True)[1]
   cf_r=cf[::-1]+[cf[0]]*(W_G+2)
   _sd_f_c[bf_q]=cf_r
  pg=_sd_g_c.get(bgo_q)
  if pg is None:
   cg=exact_pmf_ccdf(ret_g,bgo_q,sbg,True)[1]
   pg=[max(0.0,cg[w]-cg[w+1]) for w in range(W_G+1)]
   _sd_g_c[bgo_q]=pg
  a0=tgu if tgu>=(tjw-W_F) else(tjw-W_F)
  if a0>W_G:
   return 0.0
  _bidx=_wf_off-tjw
  return _SP(pg[a0:],cf_r[_bidx+a0:_bidx+W_G+1])
 _rf0_c={};_pg0_c={}
 def _get_rf0(x):
  v=_rf0_c.get(x)
  if v is None:
   c=_rf_pt.get(x)
   if c is None:
    c=exact_pmf_ccdf(ret_f,x,sbf,True)[1]
   v=c[::-1]+[c[0]]*(W_G+2)
   _rf0_c[x]=v
  return v
 def _get_pg0(x):
  v=_pg0_c.get(x)
  if v is None:
   c=_rg_pt.get(x)
   if c is None:
    c=exact_pmf_ccdf(ret_g,x,sbg,True)[1]
   v=[max(0.0,c[w]-c[w+1]) for w in range(W_G+1)]
   _pg0_c[x]=v
  return v
 _cp_list=[]
 for (bf1,bgo1,tgu),wv in _w_pairs.items():
  bf_v=float(bf1);bgo_v=float(bgo1)
  tjw=tgu+delta_jw;_bidx=_wf_off-tjw
  a0=tgu if tgu>=(tjw-W_F) else(tjw-W_F)
  if a0>W_G:
   continue
  rf0_r=_get_rf0(bf_v+hs);pg0=_get_pg0(bgo_v+hs)
  r0=_SP(pg0[a0:],rf0_r[_bidx+a0:_bidx+W_G+1])
  if r0>1e-12:
   ef=bf_v+hs+alpha_f;eg=bgo_v+hs+alpha_g_ge3+1.0+kap2_g
   _cp_list.append((bf_v,bgo_v,tgu,tjw,_bidx,a0,wv,ef,eg,CM.rho_db(ef/lf,ef),CM.rho_db(eg/lg,eg),1.0/r0,rf0_r,pg0))
 _fc_b={};_gc_b={}
 def _cond_ret_mult(side_s,b_val):
  num=den=0.0
  for bf_v,bgo_v,tgu,tjw,_bidx,a0,wv,ef,eg,rf0,rg0,ir0,rf0_r,pg0 in _cp_list:
   if side_s== "f":
    eb=ef-b_val
    ww=(wv/rf0)*CM.rho_db(eb/lf,max(1.0,eb))
    den+=ww
    if sbf>b_val and bf_v+hs>b_val:
     kf=(bf_v,b_val)
     cf_br=_fc_b.get(kf)
     if cf_br is None:
      cf_b=exact_pmf_ccdf(ret_f,bf_v+hs-b_val,sbf-b_val,True)[1]
      cf_br=cf_b[::-1]+[cf_b[0]]*(W_G+2)
      _fc_b[kf]=cf_br
     num+=ww*(_SP(pg0[a0:],cf_br[_bidx+a0:_bidx+W_G+1])*ir0)
   else:
    eb=eg-b_val
    ww=(wv/rg0)*CM.rho_db(eb/lg,max(1.0,eb))
    den+=ww
    if sbg>b_val and bgo_v+hs>b_val:
     kg=(bgo_v,b_val)
     pg_b=_gc_b.get(kg)
     if pg_b is None:
      cg_b=exact_pmf_ccdf(ret_g,bgo_v+hs-b_val,sbg-b_val,True)[1]
      pg_b=[max(0.0,cg_b[w]-cg_b[w+1]) for w in range(W_G+1)]
      _gc_b[kg]=pg_b
     num+=ww*(_SP(pg_b[a0:],rf0_r[_bidx+a0:_bidx+W_G+1])*ir0)
  return num/den if den>0.0 else 0.0
 ret_mult_f_min=min(_cond_ret_mult("f",b) for b in (p_f+0.02,65.0,68.0,70.0))
 ret_mult_g_min=min(_cond_ret_mult("g",b) for b in (p_g+0.02,62.4,65.0,68.0,70.0))
 return dict(
 ysum_mid=ysum_mid,ysum_rethi=ysum_rethi,ysum_strict_hi=ysum_strict_hi,
 c_cof_live=c_cof_live,sga_mean=sga_mean,max_cca=max_cca,f_prim_tot=f_prim_tot,
 var_sh_tot=var_sh_tot,max_bg_seen=max_bg_seen,
 nf_cond_mean=_nf_cond_num/_w_cond_den,ng_cond_mean=_ng_cond_num/_w_cond_den,
 ret_mult_f_min=ret_mult_f_min,ret_mult_g_min=ret_mult_g_min,
 ret_2d_single_draw=ret_2d_single_draw,
 )
def verify_cold_np_3chord_live(tg_u8,delta_jw,adp,is_cnp=True,tf_u8=45):
 import random
 NC=3*128
 ch_sh=(0,2,-1) if adp else(0,0,0)
 tg_ch=[[tuple(tg_u8[c]+(((r%5)-2+sh) if adp else 0) for c in range(3)) for r in range(16)] for sh in ch_sh]
 bg_ch=[[tuple(128-t for t in row) for row in ch] for ch in tg_ch]
 S_b1=[bg_ch[0][0][i//128] for i in range(NC)]
 S_b2=[[0]*NC for _ in range(32)]
 rng=random.Random(20261125)
 for ci,n_act in enumerate((16,11,16)):
  tg_cols,bg_cols,bg_nxt_ch=tg_ch[ci],bg_ch[ci],bg_ch[(ci+1)%3][0]
  r_last=n_act-1
  mg_sb=[[0]*(NC//64) for _ in range(n_act)]
  gv_sb=[[[] for _ in range(3)] for _ in range(n_act)]
  g1=[[rng.randrange(0,55) for _ in range(NC)] for _ in range(n_act)]
  g2=[[rng.randrange(0,35) for _ in range(NC)] for _ in range(16)]
  f1=[[rng.randrange(0,35) for _ in range(NC)] for _ in range(n_act)]
  f2=[[rng.randrange(0,20) for _ in range(NC)] for _ in range(16)]
  for r in range(16):
   for i in range(NC):
    S_b2[r][i]+=g2[r][i]
  for r in range(n_act):
   for i in range(NC):
    S_b1[i]+=g1[r][i]
   for c in range(3):
    xb_nxt=0 if r==r_last else bg_cols[r+1][c]
    for sub in range(2):
     blk=2*c+sub;mb_w=0
     for jj in range(63,-1,-1):
      idx=64*blk+jj;v=S_b1[idx]+S_b2[r][idx];assert v<=255
      S_b1[idx]=xb_nxt;S_b2[r][idx]=0
      if v&0x80:
       mb_w|=1<<jj
       if is_cnp:
        gv_sb[r][c].append(v-bg_cols[r][c])
     mg_sb[r][blk]=mb_w
  for r in range(n_act,16):
   S_b2[r]=[0]*NC
  assert all(v==0 for v in S_b1) and all(v==0 for row in S_b2[:16] for v in row)
  for r in range(16):
   for i in range(NC):
    S_b2[r][i]+=f2[r][i]
  for r in range(n_act):
   for i in range(NC):
    S_b1[i]+=f1[r][i]
   got_r=[]
   for c in range(3):
    xf_nxt=bg_nxt_ch[c] if r==r_last else 0
    x_mg_idx=2*c
    x0_reg,x1_reg=mg_sb[r][x_mg_idx],mg_sb[r][x_mg_idx+1]
    x_mg_idx+=2
    x0_reg=x0_reg|x1_reg
    if x0_reg!=0:
     x0_reg,x1_reg=mg_sb[r][x_mg_idx-2],mg_sb[r][x_mg_idx-1]
     gp=0
     for sub,ww in ((0,x0_reg),(64,x1_reg)):
      while ww:
       jj=ww.bit_length()-1
       ww^=1<<jj
       idx=128*c+sub+jj
       sf_u=S_b1[idx]+S_b2[r][idx]
       if is_cnp:
        sg_u=gv_sb[r][c][gp];gp+=1
        if sf_u+sg_u>=tg_cols[r][c]+delta_jw:
         got_r.append(idx)
       elif sf_u>=tf_u8:
        got_r.append(idx)
     if is_cnp:
      assert gp==len(gv_sb[r][c])
    for jj in range(128):
     S_b1[128*c+jj]=xf_nxt;S_b2[r][128*c+jj]=0
   if is_cnp:
    exp_r=[i for i in range(NC) if (g1[r][i]+g2[r][i]>=tg_cols[r][i//128]) and (f1[r][i]+f2[r][i]+g1[r][i]+g2[r][i]>=tg_cols[r][i//128]+delta_jw)]
   else:
    exp_r=[i for i in range(NC) if (g1[r][i]+g2[r][i]>=tg_cols[r][i//128]) and (f1[r][i]+f2[r][i]>=tf_u8)]
   assert sorted(got_r)==exp_r
  for r in range(n_act,16):
   S_b2[r]=[0]*NC
  assert all(S_b1[i]==bg_nxt_ch[i//128] for i in range(NC)) and all(v==0 for row in S_b2[:16] for v in row)
 for w0_e,w1_e in ((0,1),(1,0),(1<<63,1),(0,1<<63)):
  mg_e=[w0_e,w1_e]
  t_g0=tg_u8[0];t_jw=t_g0+delta_jw
  gv_e=[];sf_e=[0]*128;exp_e=[]
  for sub,ww in ((0,w0_e),(64,w1_e)):
   for jj in range(63,-1,-1):
    if (ww>>jj)&1:
     idx=sub+jj
     sg_v=t_g0+5
     sf_e[idx]=delta_jw if (idx&1)==0 else max(0,delta_jw-10)
     gv_e.append(sg_v)
     if (sf_e[idx]+sg_v>=t_jw) if is_cnp else(sf_e[idx]>=tf_u8):
      exp_e.append(idx)
  x_mg_p=0
  x0_r,x1_r=mg_e[x_mg_p],mg_e[x_mg_p+1];x_mg_p+=2
  x0_r=x0_r|x1_r
  if w0_e==0 and w1_e!=0:
   assert x0_r==w1_e and x0_r!=w0_e
  assert x0_r!=0
  x0_r,x1_r=mg_e[x_mg_p-2],mg_e[x_mg_p-1]
  assert x0_r==w0_e and x1_r==w1_e and x_mg_p==2
  gp_e=0;got_e=[]
  for sub,ww in ((0,x0_r),(64,x1_r)):
   while ww:
    jj=ww.bit_length()-1;ww^=1<<jj;idx=sub+jj
    if is_cnp:
     sg_v=gv_e[gp_e];gp_e+=1
     if sf_e[idx]+sg_v>=t_jw:
      got_e.append(idx)
    elif sf_e[idx]>=tf_u8:
     got_e.append(idx)
  assert gp_e==len(gv_e) and sorted(got_e)==sorted(exp_e)
  if w0_e==0:
   assert all(idx>=64 for idx in got_e)
 return True
def verify_scan_asm_live(kernels_text):
 import random,struct
 M64,M32=(1<<64)-1,(1<<32)-1
 blks={}
 for blk in re.findall(r"```asm\n(.*?)```",kernels_text,flags=re.S):
  ls=[l.strip() for l in blk.splitlines() if l.strip()]
  if (m := re.match(r"^;\s*kernel:\s*(\S+)\s+",ls[0])):blks[m.group(1)]=ls[1:]
 def _r(t):
  t=t.strip().lower()
  if t== "sp":return (29,False)
  return (31,t[0]== "w") if t in ("xzr", "wzr") else(int(t[1:]),t[0]== "w")
 def _am(s):
  m=re.match(r"^\[([^,\]]+)(?:,\s*([^\]]+))?\](?:,\s*(#-?\S+))?$",s.strip())
  b,o,p=_r(m.group(1))[0],(m.group(2).strip() if m.group(2) else None),(int(m.group(3).lstrip("#"),0) if m.group(3) else 0)
  return (b,0,None,p) if o is None else((b,int(o.lstrip("#"),0),None,p) if o.startswith("#") else(b,0,_r(o)[0],p))
 def _op2(s):return (True,int(s.lstrip("#"),0)) if s.startswith("#") else(False,_r(s))
 def _comp(names):
  code,lbls,prog=[],{},[]
  for nm in names:
   for l in blks[nm]:
    if l.startswith(";"):continue
    if l.endswith(":"):lbls[l[:-1]]=len(code)
    else:code.append(l)
  for ins in code:
   sp=ins.split(None,1);op,rest=sp[0].lower(),(sp[1] if len(sp)>1 else "")
   if op== "ret":prog.append(("ret",))
   elif op in ("b", "b.eq", "b.ne", "b.lo", "b.hs"):prog.append((op,lbls[rest.strip()]))
   elif op in ("cbz", "cbnz"):a,t=[x.strip() for x in rest.split(",",1)];prog.append((op,_r(a),lbls[t]))
   elif op in ("tbz", "tbnz"):a,b,t=[x.strip() for x in rest.split(",",2)];prog.append((op,_r(a),int(b.lstrip("#"),0),lbls[t]))
   elif op in ("ldp", "stp"):a,b,am=[x.strip() for x in rest.split(",",2)];prog.append((op,_r(a)[0],_r(b)[0],_am(am)))
   elif op in ("ld64b", "st64b"):a,am=[x.strip() for x in rest.split(",",1)];prog.append((op,_r(a)[0],_am(am)))
   elif op in ("ldr", "str", "ldrb", "strb"):a,am=[x.strip() for x in rest.split(",",1)];prog.append((op,_r(a)[0],_am(am)))
   elif op in ("mov", "clz", "tst", "cmp"):a,b=[x.strip() for x in rest.split(",",1)];prog.append((op,_r(a),_op2(b)))
   elif op in ("add", "adds", "sub", "subs", "and", "orr", "bic", "lsl", "lsr"):a,b,c=[x.strip() for x in rest.split(",",2)];prog.append((op,_r(a),_r(b),_op2(c)))
   else:raise ValueError(ins)
  return prog
 prog_g=_comp(("rev_scan_zero_wrap", "rev_scan_g_u8_fused_256", "rev_scan_g_cold_128"))
 prog_f=_comp(("rev_scan_f_u8_512", "rev_scan_f_cold_128"))
 p64,u64=struct.pack_into,struct.unpack_from
 ls64_ops=[0]
 def _run(prog,x,mem):
  pc=ic=Z=C=0
  rr=lambda ri,iw:0 if ri==31 else((x[ri]&M32) if iw else(x[ri]&M64))
  gv=lambda op2:op2[1] if op2[0] else rr(op2[1][0],op2[1][1])
  def wr(ri,iw,v):
   if ri!=31:x[ri]=(v&M32) if iw else(v&M64)
  while pc<len(prog):
   ins=prog[pc];op=ins[0];pc+=1;ic+=1
   if op== "ret":break
   if op== "ld64b":
    r1,(b,o,_,_)=ins[1:3];ea=x[b]+o
    assert (ea&63)==0 and (r1&1)==0 and 0<=r1<=22 and not (r1<=b<r1+8)
    vs=u64("<8Q",mem,ea)
    for j in range(8):x[r1+j]=vs[j]
    ls64_ops[0]+=1
   elif op== "st64b":
    r1,(b,o,_,_)=ins[1:3];ea=x[b]+o
    assert (ea&63)==0 and (r1&1)==0 and 0<=r1<=22 and not (r1<=b<r1+8)
    p64("<8Q",mem,ea,*(x[r1+j] for j in range(8)))
    ls64_ops[0]+=1
   elif op== "ldp":
    r1,r2,(b,o,_,p)=ins[1:4];v1,v2=u64("<QQ",mem,x[b]+o)
    if r1!=31:x[r1]=v1
    if r2!=31:x[r2]=v2
    if p:x[b]=(x[b]+p)&M64
   elif op== "stp":
    r1,r2,(b,o,_,p)=ins[1:4];p64("<QQ",mem,x[b]+o,0 if r1==31 else x[r1],0 if r2==31 else x[r2])
    if p:x[b]=(x[b]+p)&M64
   elif op in ("ldr", "str", "ldrb", "strb"):
    r1,(b,o,ro,p)=ins[1],ins[2];ea=x[b]+o+(x[ro] if ro is not None else 0)
    if op== "ldr" and r1!=31:x[r1]=u64("<Q",mem,ea)[0]
    elif op== "str":p64("<Q",mem,ea,0 if r1==31 else x[r1])
    elif op== "ldrb" and r1!=31:x[r1]=mem[ea]
    elif op== "strb":mem[ea]=(0 if r1==31 else x[r1])&0xFF
    if p:x[b]=(x[b]+p)&M64
   elif op in ("add", "adds", "sub", "subs", "and", "orr", "bic", "lsl", "lsr"):
    (d,dw),(n,nw),cv=ins[1:4];a,b=rr(n,nw),gv(cv)
    if op== "add":wr(d,dw,a+b)
    elif op== "adds":t=a+b;r=t&(M32 if dw else M64);Z=int(r==0);C=int(t>(M32 if dw else M64));wr(d,dw,r)
    elif op== "sub":wr(d,dw,a-b)
    elif op== "subs":r=(a-b)&(M32 if dw else M64);Z=int(r==0);C=int(a>=b);wr(d,dw,r)
    elif op== "and":wr(d,dw,a&b)
    elif op== "orr":wr(d,dw,a|b)
    elif op== "bic":wr(d,dw,a&(~b))
    elif op== "lsl":wr(d,dw,a<<(b&(31 if dw else 63)))
    else:wr(d,dw,a>>(b&(31 if dw else 63)))
   elif op== "cmp":a,b=rr(*ins[1]),gv(ins[2]);Z=int(a==b);C=int(a>=b)
   elif op== "tst":Z=int((rr(*ins[1])&gv(ins[2]))==0)
   elif op== "mov":wr(*ins[1],gv(ins[2]))
   elif op== "clz":v=gv(ins[2]);w=32 if ins[1][1] else 64;wr(*ins[1],w if v==0 else w-v.bit_length())
   elif op== "b" or (op== "b.eq" and Z) or (op== "b.ne" and not Z) or (op== "b.lo" and not C) or (op== "b.hs" and C):pc=ins[1]
   elif (op== "cbz" and rr(*ins[1])==0) or (op== "cbnz" and rr(*ins[1])!=0):pc=ins[2]
   elif (op== "tbz" and ((rr(*ins[1])>>ins[2])&1)==0) or (op== "tbnz" and ((rr(*ins[1])>>ins[2])&1)==1):pc=ins[3]
  return ic
 def _eg(st,bg,nxt):
  n=len(st);mem=bytearray(0x4000);mem[0x400:0x400+n]=st;p64("<QQ",mem,0x1800,0x1000,bg)
  bn=int.from_bytes(bytes([nxt]*8), "little")
  x=[0]*31;x[12]=n;x[16]=0x400;x[19]=0xC00;x[28]=0xDEADBEEF;x[29]=0x1800
  for j in range(20,28):x[j]=bn
  ic=_run(prog_g,x,mem);gl=u64("<Q",mem,0x1800)[0]-0x1000
  return ic,list(u64(f"<{n//64}Q",mem,0xC00)),bytes(mem[0x1000:0x1000+gl]),bytes(mem[0x400:0x400+n])
 def _ef(ft,mg,gv,inf,tjw,col_base=0):
  n=len(ft);mem=bytearray(0x6000);mem[0x400:0x400+n]=ft;p64(f"<{len(mg)}Q",mem,0xC00,*mg);mem[0x1000:0x1000+len(gv)]=gv
  bv=int.from_bytes(bytes([inf]*8), "little")
  x=[0]*31
  for j in range(8):x[j]=bv
  x[20]=(0x400-col_base)&M64;x[21]=0x400;x[23]=0xC00;x[24]=0x1000;x[25]=0x2000;x[26]=n;x[27]=tjw;x[28]=1<<63
  ic=_run(prog_f,x,mem);no=(x[25]-0x2000)//8
  return ic,list(u64(f"<{no}Q",mem,0x2000)),x[24]-0x1000,bytes(mem[0x400:0x400+n])
 ic_g_empty,mg_e,gv_e,_=_eg(b"",40,0x23)
 assert ic_g_empty==2 and mg_e==[] and gv_e== b""
 ic_g0,mg0,gv0,b1o=_eg(bytes(256),40,0x23)
 assert ic_g0==58 and mg0==[0]*4 and gv0== b"" and b1o==bytes([0x23]*256)
 ic_f0,o0,gu0,f1o=_ef(bytes(512),[0]*8, b"",0x17,150)
 assert ic_f0==31 and o0==[] and gu0==0 and f1o==bytes([0x17]*512)
 max_g_exc=max_f_exc=-10**9;n_cases=0
 for pos in range(256):
  b1=bytearray(256);b1[pos]=0x80+(pos&63);ic,mg,gv,_=_eg(b1,35,0x00)
  assert len(gv)==1 and gv[0]==((0x80+(pos&63))-35) and mg[pos//64]==(1<<(pos&63))
  max_g_exc=max(max_g_exc,(ic-ic_g0)-(23+16));n_cases+=1
 for q in range(4):
  b1=bytearray(256);b1[q*64]=0x90;b1[q*64+63]=0x92
  ic,mg,gv,_=_eg(b1,35,0x00);assert len(gv)==2 and gv==bytes([0x92-35,0x90-35])
  max_g_exc=max(max_g_exc,(ic-ic_g0)-(23+32));n_cases+=1
 ic,mg,gv,_=_eg(bytes([0x95]*256),35,0x00)
 assert len(gv)==256 and mg==[M64]*4;max_g_exc=max(max_g_exc,(ic-ic_g0)-(4*23+16*256));n_cases+=1
 for pos in range(512):
  mg=[0]*8;mg[pos//64]=1<<(pos&63);ic,oids,gu,_=_ef(bytes([150]*512),mg,bytes([50]),0x12,160,col_base=0x5000)
  assert oids==[0x5000+pos] and gu==1;max_f_exc=max(max_f_exc,(ic-ic_f0)-(6+13));n_cases+=1
 for w0,w1 in ((0,1),(1,0),(1<<63,1),(0,1<<63)):
  mg=[w0,w1]+[0]*6;nh=w0.bit_count()+w1.bit_count()
  ic,oids,gu,_=_ef(bytes([130]*512),mg,bytes([50]*nh),0x12,160)
  exp=[i for i in range(63,-1,-1) if (w0>>i)&1]+[64+i for i in range(63,-1,-1) if (w1>>i)&1]
  assert oids==exp and gu==nh;max_f_exc=max(max_f_exc,(ic-ic_f0)-(6+13*nh));n_cases+=1
 ic,oids,gu,_=_ef(bytes([150]*512),[M64]*8,bytes([50]*512),0x12,160)
 assert len(oids)==512 and gu==512;max_f_exc=max(max_f_exc,(ic-ic_f0)-(4*6+13*512));n_cases+=1
 rng=random.Random(20261128)
 for _ in range(32):
  bg=rng.randint(13,98);tjw=(128-bg)+55;inf=rng.randrange(128)
  st=bytearray(512);ft=bytearray(512)
  for i in range(512):
   st[i]=min(255,bg+rng.randrange(120));ft[i]=rng.randrange(150)
  icg,mg,gv,str_o=_eg(st,bg,0);icf,oids,gu,ftr_o=_ef(ft,mg,gv,inf,tjw)
  assert str_o==bytes(512) and ftr_o==bytes([inf]*512) and gu==len(gv)
  emg=[0]*8;egv=[];eo=[];ngb=nfb=0
  for q in range(8):
   hm=0
   for j in range(63,-1,-1):
    idx=q*64+j;sg=st[idx]
    if sg>=128:hm|=1<<j;egv.append(sg-bg)
   emg[q]=hm;ngb+=int(hm!=0)
  gp=0
  for b128 in range(4):
   w0,w1=emg[2*b128],emg[2*b128+1]
   if w0|w1:nfb+=1
   for off,ww in ((0,w0),(64,w1)):
    for j in range(63,-1,-1):
     if (ww>>j)&1:
      idx=b128*128+off+j;sgv=egv[gp];gp+=1
      if ft[idx]+sgv>=tjw:eo.append(idx)
  assert mg==emg and list(gv)==egv and oids==eo
  max_g_exc=max(max_g_exc,(icg-(2*(ic_g0-4)+4))-(23*ngb+16*len(egv)))
  max_f_exc=max(max_f_exc,(icf-ic_f0)-(6*nfb+13*len(egv)));n_cases+=1
 assert max_g_exc<=0 and max_f_exc<=0 and ls64_ops[0]>5000
 return dict(scan_asm_live_cases=n_cases,g_empty_ops=ic_g_empty,ls64_ops_verified=ls64_ops[0],g_hot_ops=ic_g0-4,f_hot_ops=ic_f0-1,max_g_cold_exc=max_g_exc,max_f_cold_exc=max_f_exc,ok=True)
def verify_w1_asm_live(kernels_text,r_bls,u_abs):
 import random;M64=(1<<64)-1
 def ex_blk(nm):
  m=re.search(rf"; kernel: {re.escape(nm)} [^\n]*\n(.*?)```",kernels_text,re.S);assert m,nm
  return[l.strip() for l in m.group(1).splitlines() if l.strip() and not l.strip().startswith(";")]
 def run_a64(lines,regs,mem,rmap,max_steps=50000):
  lbs={};ins=[]
  for l in lines:
   if l.endswith(":"):lbs[l[:-1]]=len(ins)
   else:ins.append(l)
  R=dict(regs);C=0;Z=0;pc=0;st=0
  rn=lambda t:"xzr" if t in ("xzr","wzr") else rmap.get(t,t)
  gv=lambda t:0 if rn(t)=="xzr" else R[rn(t)]
  def sv(t,v):
   k=rn(t)
   if k!="xzr":R[k]=v&M64
  def addr(s):
   s=s.strip()[1:-1];ps=[x.strip() for x in s.split(",")]
   b=gv(ps[0])
   if len(ps)==1:return b
   if ps[1].startswith("#"):return (b+int(ps[1][1:],0))&M64
   o=gv(ps[1])
   if len(ps)==3:o=(o<<int(ps[2].split("#")[1],0))&M64
   return (b+o)&M64
  while 0<=pc<len(ins):
   st+=1;assert st<=max_steps;l=ins[pc];pc+=1
   op,rest=l.split(None,1) if " " in l else(l,"")
   if op in ("b.hs","b.ne"):
    if (op=="b.hs" and C==1) or (op=="b.ne" and Z==0):pc=lbs[rest.strip()]
    continue
   if op in ("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*(\[[^\]]+\])(?:,\s*#(-?\d+))?$",rest);assert m,l
    a=addr(m.group(3))
    if op=="ldp":sv(m.group(1),mem[a]);sv(m.group(2),mem[a+8])
    else:mem[a]=gv(m.group(1));mem[a+8]=gv(m.group(2))
    if m.group(4):breg=m.group(3)[1:-1].split(",")[0].strip();sv(breg,gv(breg)+int(m.group(4)))
    continue
   if op in ("ld64b","st64b"):
    m=re.match(r"(\w+),\s*(\[[^\]]+\])$",rest);assert m,l
    a=addr(m.group(2));assert a%64==0,f"unaligned {op}: {a}";r0=int(rmap.get(m.group(1),m.group(1))[1:])
    for _j in range(8):
     if op=="ld64b":sv(f"x{r0+_j}",mem[a+8*_j])
     else:mem[a+8*_j]=gv(f"x{r0+_j}")
    continue
   if op=="mov":ps=[x.strip() for x in rest.split(",")];sv(ps[0],gv(ps[1]));continue
   if op in ("ldr","str","stadd"):
    m=re.match(r"(\w+),\s*(\[[^\]]+\])(?:,\s*#(-?\d+))?$",rest);assert m,l
    a=addr(m.group(2))
    if op=="ldr":sv(m.group(1),mem[a])
    elif op=="str":mem[a]=gv(m.group(1))
    else:mem[a]=(mem.get(a,0)+gv(m.group(1)))&M64
    if m.group(3):breg=m.group(2)[1:-1].split(",")[0].strip();sv(breg,gv(breg)+int(m.group(3)))
    continue
   ps=[x.strip() for x in rest.split(",")]
   if op in ("add","adds","adcs","adc"):
    a=gv(ps[1]);b=(int(ps[2][1:],0) if ps[2].startswith("#") else gv(ps[2]))
    if len(ps)==4:b=(b<<int(ps[3].split("#")[1],0))&M64
    ci=C if op in ("adcs","adc") else 0;t=a+b+ci;sv(ps[0],t)
    if op in ("adds","adcs"):C=1 if t>M64 else 0;Z=1 if (t&M64)==0 else 0
   elif op in ("subs","sbcs","sbc"):
    a=gv(ps[1]);b=(int(ps[2][1:],0) if ps[2].startswith("#") else gv(ps[2]))
    ci=C if op in ("sbcs","sbc") else 1;t=a+(b^M64)+ci;sv(ps[0],t)
    if op in ("subs","sbcs"):C=1 if t>M64 else 0;Z=1 if (t&M64)==0 else 0
   elif op=="csel":sv(ps[0],gv(ps[1]) if ((ps[3]=="hs" and C==1) or (ps[3]=="ne" and Z==0)) else gv(ps[2]))
   elif op=="sub":sv(ps[0],gv(ps[1])-gv(ps[2]))
   elif op=="ubfx":sv(ps[0],(gv(ps[1])>>int(ps[2][1:],0))&((1<<int(ps[3][1:],0))-1))
   elif op=="tst":Z=1 if (gv(ps[0])&int(ps[1][1:],0))==0 else 0
   elif op=="tbnz":
    if (gv(ps[0])>>int(ps[1][1:],0))&1:pc=lbs[ps[2]]
   elif op=="bic":sv(ps[0],gv(ps[1])&(~int(ps[2][1:],0)&M64))
   elif op=="lsl":sv(ps[0],gv(ps[1])<<int(ps[2][1:],0))
   elif op=="orr":
    b=gv(ps[2])
    if len(ps)==4:sh=ps[3].split();nsh=int(sh[1][1:],0);b=((b<<nsh)&M64) if sh[0]=="lsl" else(b>>nsh)
    sv(ps[0],gv(ps[1])|b)
   elif op=="mul":sv(ps[0],gv(ps[1])*gv(ps[2]))
   elif op=="umulh":sv(ps[0],(gv(ps[1])*gv(ps[2]))>>64)
   else:raise AssertionError(f"Unhandled op: {l}")
  return R,mem
 blks={nm:ex_blk(nm) for nm in ("rev_b2_build_subchord_hdr","rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8","rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8","rev_build_prefix_u64_8x","rev_b2_memset_ff_u16","unit_run_4vec4_z12","unit_run_4vec4_neg_z12","row_fold6_u_z12","row_horner_u_mul_z12","row_red5_pos_z12")}
 for nm,eo in (("rev_b2_build_hist_w1_stadd",87),("rev_b2_build_scatter_w1_u8",86),("rev_b2_build_hist_u8_stadd",103),("rev_b2_build_scatter_r1_u8",102),("rev_build_prefix_u64_8x",50),("rev_b2_memset_ff_u16",10),("unit_run_4vec4_z12",102),("unit_run_4vec4_neg_z12",102),("row_fold6_u_z12",78),("row_horner_u_mul_z12",17),("row_red5_pos_z12",40)):
  assert len([l for l in blks[nm] if not l.endswith(":")])==eo
 for wb,hn,sn in ((1,"rev_b2_build_hist_w1_stadd","rev_b2_build_scatter_w1_u8"),(8,"rev_b2_build_hist_u8_stadd","rev_b2_build_scatter_r1_u8")):
  pm=97 if wb==1 else 251;nb=pm if wb==1 else(pm+7)//8;nbp=((nb+31)//32)*32;ds=37;pms=pm-ds;k0=13;ni=16
  PBASE,KBASE,FBASE=0x10000,0x20000,0x40000;mem={}
  for i in range(nbp+2):mem[PBASE+8*i]=0xdeadbeef
  Rm,_=run_a64(blks["rev_b2_memset_ff_u16"],{**{f"x{j}":0 for j in range(8)},"x19":PBASE,"x20":8*nbp},mem,{"x_slot":"x19","x_cnt":"x20"})
  assert Rm["x20"]==0 and all(mem[PBASE+8*i]==0 for i in range(nbp))
  SBASE,TBASE=0x8000,0x9000;mem[SBASE]=(1<<20)|(ni<<10)|5;mem[TBASE+40]=k0
  rm_hdr={"x_sc":"x19","x_tab0":"x20","x_k":"x21","x_kbase":"x22","x_p":"x23","x_cnt":"x24","x_d":"x25","x_d4":"x26","x_d2":"x27","x_pms":"x28","x_pms4":"x16","x_pms2":"x17"}
  rm_h={"x_k":"x21","x_d":"x25","x_pms":"x28","x_kbuf":"x12","x_hist":"x13","x_eight":"x14","x_cnt":"x24"}
  R,_=run_a64(blks["rev_b2_build_subchord_hdr"]+["subs x24, x24, #16"]+blks[hn],{"x19":SBASE,"x20":TBASE,"x22":0,"x23":pm,"x26":ds,"x27":1,"x16":pms,"x17":pm-1,"x12":KBASE,"x13":PBASE,"x14":8},mem,{**rm_hdr,**rm_h})
  assert R["x12"]==KBASE+8*ni and R["x21"]<pm and R["x25"]==ds and R["x28"]==pms
  rm_p={"x_pos":"x19","x_cur":"x16","x_cnt":"x20"}
  Rp,_=run_a64(blks["rev_build_prefix_u64_8x"],{"x19":PBASE,"x16":FBASE,"x20":nbp},mem,rm_p)
  assert Rp["x16"]==FBASE+8*ni and Rp["x20"]==0
  off0={i:mem[PBASE+8*i] for i in range(nb)}
  om0=(2<<55)|100
  rm_s={"x_kbuf":"x19","x_pos":"x20","x_om":"x21","x_cnt":"x22"}
  R2,_=run_a64(blks[sn],{"x19":KBASE,"x20":PBASE,"x21":om0,"x22":ni},mem,rm_s)
  assert R2["x21"]==om0+ni and R2["x22"]==0 and mem[PBASE+8*(nb-1)]==FBASE+8*ni
  kref=k0
  for i in range(ni):
   kref=(kref-pms) if kref>=pms else(kref+ds);assert mem[KBASE+8*i]==kref
   bi=kref if wb==1 else(kref>>3);rc=((kref&63)<<58)|(om0+i)
   assert (rc>>57)&1==0 and rc in[mem[a] for a in range(off0[bi],mem[PBASE+8*bi],8)]
 # Live A64 emulation of unit_run_4vec4_z12 & _neg (2-vec 8-col LD64B SpMV)
 rng_u=random.Random(20261202)
 XBASE,CBASE=0x50000,0x60000;umem={};vecs=[]
 for ci in range(32):
  v0,v1=rng_u.randrange(r_bls),rng_u.randrange(r_bls);vecs.append((v0,v1))
  for j in range(4):umem[XBASE+ci*512+8*j]=(v0>>(64*j))&M64;umem[XBASE+ci*512+32+8*j]=(v1>>(64*j))&M64
 cols=[rng_u.randrange(32) for _ in range(16)]
 for idx,ci in enumerate(cols):umem[CBASE+8*idx]=ci*512
 for neg,bnm in ((False,"unit_run_4vec4_z12"),(True,"unit_run_4vec4_neg_z12")):
  a0=rng_u.randint(-(1<<270),1<<270);a1=rng_u.randint(-(1<<270),1<<270)
  st0={"x19":CBASE,"x20":len(cols)-8,"x21":XBASE}
  for j in range(5):st0[f"x{8+j}"]=(a0>>(64*j))&M64;st0[f"x{13+j}"]=(a1>>(64*j))&M64
  Ru,_=run_a64(blks[bnm],st0,umem,{})
  g0=sum(Ru[f"x{8+j}"]<<(64*j) for j in range(5));g1=sum(Ru[f"x{13+j}"]<<(64*j) for j in range(5))
  if g0>=(1<<319):g0-=(1<<320)
  if g1>=(1<<319):g1-=(1<<320)
  e0=a0+(-1 if neg else 1)*sum(vecs[c][0] for c in cols);e1=a1+(-1 if neg else 1)*sum(vecs[c][1] for c in cols)
  assert g0==e0 and g1==e1
 f_txt="\n".join(blks["row_fold6_u_z12"]);secs={}
 for lb in (".Lfold_a3",".Lfold_a2",".Lfold_a1",".Lfold_a0",".Lfold_store"):
  m=re.search(rf"{re.escape(lb)}:\n(.*?)(?=\n\.Lfold_|\Z)",f_txt,re.S);secs[lb]=m.group(1).splitlines()
 seq=secs[".Lfold_a3"]+blks["row_red5_pos_z12"]+secs[".Lfold_a2"]+blks["row_horner_u_mul_z12"]+blks["row_red5_pos_z12"]+secs[".Lfold_a1"]+blks["row_horner_u_mul_z12"]+blks["row_red5_pos_z12"]+secs[".Lfold_a0"]+blks["row_horner_u_mul_z12"]+blks["row_red5_pos_z12"]+secs[".Lfold_store"]
 assert len(seq)==289
 mu=((1<<319)//r_bls)-(1<<64);BI=(1<<23)*r_bls;rl=[(r_bls>>(64*j))&M64 for j in range(4)];bl=[(BI>>(64*j))&M64 for j in range(5)]
 assert (r_bls-1)*u_abs+2*BI<0.7430*(1<<319) and (float(1<<255)/r_bls)+0.7430+1.0<3.0
 wm=4096*255*(r_bls-1);rng=random.Random(20261129)
 cs=[[0]*6,[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1],[-1]*6,[r_bls-1]*6,[-(r_bls-1)]*6,[wm]*6,[-wm]*6,[wm,-wm,wm,-wm,wm,-wm],[-wm,wm,-wm,wm,-wm,wm],[wm,0,0,0,-wm,0],[0,wm,0,0,0,-wm]]
 cs+=[[rng.randint(-wm,wm) for _ in range(6)] for _ in range(56)]
 rm_c={"x_b":"x20","x_r":"x21","x_mu":"x26","x_u":"x27","x_out":"x28"}
 z_prod=(-u_abs)%r_bls
 for B in cs:
  mem={};BBASE,RBASE,OBASE=0x1000,0x2000,0x3000
  for k in range(6):
   for j in range(5):mem[BBASE+40*k+8*j]=(B[k]>>(64*j))&M64
  for j in range(4):mem[RBASE+8*j]=rl[j]
  for j in range(5):mem[RBASE+32+8*j]=bl[j]
  R0={"x20":BBASE,"x21":RBASE,"x22":rl[0],"x23":rl[1],"x24":rl[2],"x25":rl[3],"x26":mu,"x27":u_abs,"x28":OBASE}
  _,mem=run_a64(seq,R0,mem,rm_c)
  got=sum(mem[OBASE+8*j]<<(64*j) for j in range(4))
  ref=sum(B[k]*pow(z_prod,k,r_bls) for k in range(6))%r_bls
  assert got==ref
 return dict(dense_build_a64_emu_ok=True,horner_289op_a64_emu_cases=70,chi_eq_u_bls_exact=True,ok=True)
def verify_b1a_ls64_live(kt,lk_cap,sb_da_cap=49.0):
 import random,struct
 M64=(1<<64)-1;POISON=0xDEADBEEFDEADBEEF;bl={}
 for b in re.findall(r"```asm\n(.*?)```",kt,flags=re.S):
  ls=[l.strip()for l in b.splitlines()if l.strip()]
  m=re.match(r"^;\s*kernel:\s*(\S+)\s+",ls[0]);bl[m.group(1)]=[l for l in ls[1:]if not l.startswith(";")]
 def _comp_run(names,rmap):
  def R(t):
   t=t.strip().lower()
   if t in ("xzr","wzr"):return 31
   return rmap[t]if t in rmap else int(t[1:])
  def A(s):
   m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s.strip());return R(m.group(1)),int(m.group(2)or 0)
  code,lb=[],{}
  for nm in names:
   for l in bl[nm]:
    if l.endswith(":"):lb[l[:-1]]=len(code)
    else:code.append(l)
  P=[(ins.split(None,1)[0],[x.strip()for x in re.split(r",(?![^\[]*\])",(ins.split(None,1)+[""])[1])])for ins in code]
  def run(g,mem,sl,chk_poison=False,va_fn=None):
   pc=n=n64=0;C=Z=0
   while pc<len(P):
    op,a=P[pc];pc+=1;n+=1
    if op=="mov":g[R(a[0])]=g[R(a[1])]
    elif op=="cmp":x,y=(0 if R(a[0])==31 else g[R(a[0])]),(0 if R(a[1])==31 else g[R(a[1])]);C=x>=y;Z=x==y
    elif op=="csel":
     cond=a[3].lower();tk=(not C)if cond=="lo" else(C and not Z)
     g[R(a[0])]=g[R(a[1])]if tk else g[R(a[2])]
    elif op=="and":
     x=0 if R(a[1])==31 else g[R(a[1])];y=(int(a[2][1:],0)&M64)if a[2].startswith("#")else g[R(a[2])];g[R(a[0])]=x&y
    elif op=="sub":
     x=0 if R(a[1])==31 else g[R(a[1])];y=int(a[2][1:],0)if a[2].startswith("#")else g[R(a[2])];g[R(a[0])]=(x-y)&M64
    elif op in("subs","adds"):
     x=0 if R(a[1])==31 else g[R(a[1])];y=int(a[2][1:],0)if a[2].startswith("#")else g[R(a[2])]
     v=(x-y)&M64 if op=="subs" else(x+y)&M64;C=(x>=y)if op=="subs" else(x+y>M64);g[R(a[0])]=v;Z=v==0
    elif op=="add":
     x=0 if R(a[1])==31 else g[R(a[1])]
     if len(a)==4 and a[3].lower().startswith("lsl #"):g[R(a[0])]=(x+(g[R(a[2])]<<int(a[3].split("#")[1])))&M64
     elif a[2].startswith("#"):g[R(a[0])]=(x+int(a[2][1:],0))&M64
     else:g[R(a[0])]=(x+g[R(a[2])])&M64
    elif op in("b.lo","b.hs","b.eq","b.ne"):
     if{"b.lo":not C,"b.hs":C,"b.eq":Z,"b.ne":not Z}[op]:pc=lb[a[0]]
    elif op=="tbz":
     if not((g[R(a[0])]>>int(a[1][1:],0))&1):pc=lb[a[2]]
    elif op=="ld64b":
     b,_=A(a[1]);assert g[b]%64==0;n64+=1;r0=R(a[0]);v=struct.unpack_from("<8Q",mem,g[b])
     if chk_poison:assert all(w!=POISON for w in v),"Poison P64 word read!"
     for j in range(8):g[r0+j]=v[j]
    elif op in("ldp","stp"):
     s2=",".join(a[2:]).strip();r1,r2=R(a[0]),R(a[1]);mp=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]!$",s2)
     if mp:
      b=R(mp.group(1));g[b]+=int(mp.group(2))
      if op=="ldp":g[r1],g[r2]=struct.unpack_from("<2Q",mem,g[b])
      else:struct.pack_into("<2Q",mem,g[b],g[r1],g[r2])
     else:
      b,po=A(s2)
      if op=="ldp":
       w1,w2=struct.unpack_from("<2Q",mem,g[b])
       if chk_poison and po:assert w1!=POISON and w2!=POISON,"Poison P64 word read!"
       g[r1],g[r2]=w1,w2
      else:struct.pack_into("<2Q",mem,g[b],g[r1],g[r2])
      g[b]+=po
    elif op in("ldr","str"):
     s1=",".join(a[1:]).strip();r1=R(a[0]);mo=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]$",s1)
     if mo:
      b=R(mo.group(1));ad=g[b]+int(mo.group(2))
      if op=="ldr":w1=struct.unpack_from("<Q",mem,ad)[0];g[r1]=w1
      else:struct.pack_into("<Q",mem,ad,g[r1])
     else:
      b,po=A(s1)
      if op=="ldr":
       w1=struct.unpack_from("<Q",mem,g[b])[0]
       if chk_poison:assert w1!=POISON,"Poison P64 word read!"
       g[r1]=w1
      else:struct.pack_into("<Q",mem,g[b],g[r1])
      g[b]+=po
    elif op=="staddb":
     b,_=A(a[1]);ad=va_fn(g[b])if va_fn is not None else g[b];assert 0<=ad<len(sl),"OOB staddb!"
     sl[ad]=(sl[ad]+(g[R(a[0])]&255))&255
    else:raise AssertionError(ins)
   return n,n64
  return run,lb
 # 1. Band-1a Direct-Apply (rev_b1_bkt_hdr_cnt -> rev_b1a_da_pre128 -> rev_b1a_da_u128 -> rev_b1a_da_bin64)
 run1,_=_comp_run(("rev_b1_bkt_hdr_cnt","rev_b1a_da_pre128","rev_b1a_da_u128","rev_b1a_da_bin64"),{"x_off":23,"x_p":19,"x_end":24,"x_cnt":25,"w_lp":26})
 rng=random.Random(20261201);mx=-1e9;t64=0;poison_pad_words=0
 cases=list(range(256))
 off_base=1024;l1a_base=4096;tot_pad=sum(((8*kl+63)&-64)for kl in cases)
 mem=bytearray(l1a_base+tot_pad+128)
 for a in range(l1a_base,l1a_base+tot_pad,8):struct.pack_into("<Q",mem,a,POISON)
 cur=l1a_base;bkt_pts=[]
 for k,kl in enumerate(cases):
  len_k=8*kl;padded_k=(len_k+63)&-64;pad_k=padded_k-len_k
  struct.pack_into("<Q",mem,off_base+8*k,cur|pad_k)
  pts=[rng.randrange(512)for _ in range(kl)];bkt_pts.append(pts)
  for i,p in enumerate(pts):struct.pack_into("<Q",mem,cur+8*i,p)
  poison_pad_words+=pad_k//8;cur+=padded_k
 struct.pack_into("<Q",mem,off_base+8*len(cases),cur)
 for k,kl in enumerate(cases):
  sl=bytearray(512);rf=bytearray(512)
  for p in bkt_pts[k]:rf[p]=(rf[p]+13)&255
  g=[0]*32;g[0]=k;g[23]=off_base;g[26]=13
  n,n64=run1(g,mem,sl,chk_poison=True);t64+=n64
  assert sl==rf and n64==(kl//8)
  mx=max(mx,n-1.265625*kl)
 lk=6.0+mx;assert lk<=lk_cap,f"b1a_da_lk={lk:.4f} > {lk_cap}"
 # 2. Band-2 Direct-Apply (rot c==0 & c123 c=1..3) across ALL 8 byte alignments x lengths 0..140!
 run_rot,_=_comp_run(("rev_b2_da_align_rot","rev_b2_da_rot_u64","rev_b2_da_rot_bin32"),{"x_p":19,"x_cnt":25,"w_lp":26,"x_t0":20})
 run_c123,_=_comp_run(("rev_b2_da_align_c123","rev_b2_da_c123_u64","rev_b2_da_c123_bin32"),{"x_p":19,"x_cnt":25,"w_lp":26,"x_t0":20})
 def _va64(addr):
  assert (addr>>63)==0;m=(addr>>61)&3;col=(addr>>55)&63;oid=addr&((1<<55)-1);return (m*64+col)*16+(oid&15)
 mx_rot=mx_c123=-1e9;b2_da_64=0;b2_da_cases=0
 mem2=bytearray(8192)
 for aln in range(8):
  for kl in range(141):
   base=1024+8*aln
   # Test rot (c==0) with random (r0, piece)
   r0=rng.randrange(64);p1=rng.randrange(2)
   xt_r=((0-(r0<<55)) if p1==0 else ((64-r0)<<55))&M64
   sl=bytearray(4096);rf=bytearray(4096)
   for i in range(kl):
    m=rng.randrange(4);r=(rng.randrange(r0,64)if p1==0 else rng.randrange(0,r0)if r0>0 else 0);oid=rng.randrange(16)
    if p1==1 and r0==0:r=0;xt_r=0
    rec=(m<<61)|(r<<55)|oid;struct.pack_into("<Q",mem2,base+8*i,rec)
    ad=_va64((rec+xt_r)&M64);rf[ad]=(rf[ad]+17)&255
   g=[0]*32;g[19]=base;g[25]=8*kl;g[26]=17;g[20]=xt_r
   n,n64=run_rot(g,mem2,sl,va_fn=_va64);assert sl==rf;b2_da_64+=n64;mx_rot=max(mx_rot,n-2.28125*kl);b2_da_cases+=1
   # Test c123 (c in 1..3)
   c=1+(kl%3);xt_c=(((c<<61)-(r0<<55)) if p1==0 else ((c<<61)+((64-r0)<<55)))&M64
   if p1==1 and r0==0:xt_c=(c<<61)&M64
   sl=bytearray(4096);rf=bytearray(4096)
   for i in range(kl):
    m=rng.randrange(4);r=(rng.randrange(r0,64)if p1==0 else rng.randrange(0,r0)if r0>0 else 0);oid=rng.randrange(16)
    rec=(m<<61)|(r<<55)|oid;struct.pack_into("<Q",mem2,base+8*i,rec)
    ad=_va64(((rec+xt_c)&M64)&((1<<63)-1));rf[ad]=(rf[ad]+17)&255
   g=[0]*32;g[19]=base;g[25]=8*kl;g[26]=17;g[20]=xt_c
   n,n64=run_c123(g,mem2,sl,va_fn=_va64);assert sl==rf;b2_da_64+=n64;mx_c123=max(mx_c123,n-3.28125*kl);b2_da_cases+=1
 sb_da_live=4.0+2.0*max(mx_rot,mx_c123)
 assert sb_da_live<=sb_da_cap,f"sb_da_live={sb_da_live:.4f} > {sb_da_cap}"
 # 3. Band-2 Phase 1c RX LD64B drain + callee-saved x1..x3 preservation!
 run_dr,_=_comp_run(("rev_b2_rx_drain_pre64","rev_b2_rx_drain_u64","rev_b2_rx_drain_bin32"),{"x_rx":15,"x_fcnt":14,"w_lp":28,"sp":30})
 b2_64=0
 for kl in range(256):
  tx=4096;sp0=32768;mem3=bytearray(sp0+64);pts=[rng.randrange(512)for _ in range(kl)];sl=bytearray(512);rf=bytearray(512)
  for i,p in enumerate(pts):struct.pack_into("<Q",mem3,tx+8*i,p);rf[p]=(rf[p]+19)&255
  g=[0]*32;g[1]=0x1111;g[2]=0x2222;g[3]=0x3333;g[14]=8*kl;g[15]=tx;g[28]=19;g[30]=sp0
  _,n64=run_dr(g,mem3,sl);assert sl==rf and g[1]==0x1111 and g[2]==0x2222 and g[3]==0x3333 and g[30]==sp0 and n64==(kl//8);b2_64+=n64
 # 4. End-to-end build->apply live verification of rev_b2_build_scatter_da_u8 (Phase 1b) and rev_b1a_build_scatter_u8 (Phase 1a)!
 def _run_scat(nm,kvals,m_init,oid_init,shift_m):
  rm={"x_kbuf":19,"x_pos":20,"x_om":21,"x_cnt":22}
  def Rs(t):t=t.strip().lower();return rm[t]if t in rm else int(t[1:])
  code=[l for l in bl[nm]if not l.endswith(":")]
  lb={};ci=0
  for l in bl[nm]:
   if l.endswith(":"):lb[l[:-1]]=ci
   else:ci+=1
  P=[(ins.split(None,1)[0],[x.strip()for x in re.split(r",(?![^\[]*\])",(ins.split(None,1)+[""])[1])])for ins in code]
  nb=64;mem=bytearray(65536);kb=1024;pb=4096;fb=8192
  for i,kv in enumerate(kvals):struct.pack_into("<Q",mem,kb+8*i,kv)
  cnts=[0]*nb
  for kv in kvals:cnts[kv]+=1
  cur=fb;starts=[]
  for b in range(nb):starts.append(cur);struct.pack_into("<Q",mem,pb+8*b,cur);cur+=8*cnts[b]
  g=[0]*32;g[19]=kb;g[20]=pb;g[21]=(m_init<<shift_m)|oid_init;g[22]=len(kvals);pc=0;Z=0
  while pc<len(P):
   op,a=P[pc];pc+=1
   if op=="ld64b":
    r0=Rs(a[0]);rb=Rs(a[1].strip("[]"));assert g[rb]%64==0
    vs=struct.unpack_from("<8Q",mem,g[rb])
    for j in range(8):g[r0+j]=vs[j]
   elif op=="add":g[Rs(a[0])]=(g[Rs(a[1])]+int(a[2][1:],0))&M64
   elif op=="and":g[Rs(a[0])]=g[Rs(a[1])]&int(a[2][1:],0)
   elif op=="orr":g[Rs(a[0])]=g[Rs(a[1])]|((g[Rs(a[2])]<<int(a[3].split("#")[1]))&M64)
   elif op=="subs":v=(g[Rs(a[1])]-int(a[2][1:],0))&M64;g[Rs(a[0])]=v;Z=(v==0)
   elif op=="b.ne":
    if not Z:pc=lb[a[0]]
   elif op=="ldr":
    s1=",".join(a[1:]);m2=re.match(r"^\[([^,]+),\s*([^,]+),\s*lsl #3\]$",s1);ad=g[Rs(m2.group(1))]+(g[Rs(m2.group(2))]<<3);g[Rs(a[0])]=struct.unpack_from("<Q",mem,ad)[0]
   elif op=="str":
    s1=",".join(a[1:])
    if "lsl #3" in s1:m2=re.match(r"^\[([^,]+),\s*([^,]+),\s*lsl #3\]$",s1);ad=g[Rs(m2.group(1))]+(g[Rs(m2.group(2))]<<3);struct.pack_into("<Q",mem,ad,g[Rs(a[0])])
    else:m2=re.match(r"^\[([^\]]+)\],\s*#8$",s1);rb=Rs(m2.group(1));struct.pack_into("<Q",mem,g[rb],g[Rs(a[0])]);g[rb]+=8
   else:raise AssertionError((nm,op,a))
  return mem,starts,cnts
 # Test Phase 1b scatter -> Phase 1b DA apply end-to-end!
 kv_da=[rng.randrange(64)for _ in range(32)]
 mem_da,st_da,cn_da=_run_scat("rev_b2_build_scatter_da_u8",kv_da,m_init=2,oid_init=3,shift_m=61)
 # Verify every scattered record equals (2<<61)|((k&63)<<55)|(3+i) and feed bucket slice directly into rev_b2_da_c123_u64!
 sl_e2e=bytearray(4096);rf_e2e=bytearray(4096);r0_e=17;c_e=3
 for i,kv in enumerate(kv_da):
  col_e=(kv-r0_e)if kv>=r0_e else(kv+64-r0_e)
  ad=_va64((((2+c_e)&3)<<61)|(col_e<<55)|((3+i)&15))
  rf_e2e[ad]=(rf_e2e[ad]+11)&255
 # Apply Piece 1 [r0_e, 64) and Piece 2 [0, r0_e) directly from scattered mem_da!
 for lo_b,hi_b,xt_e in ((r0_e,64,((c_e<<61)-(r0_e<<55))&M64),(0,r0_e,((c_e<<61)+((64-r0_e)<<55))&M64)):
  b_off=st_da[lo_b];b_len=8*sum(cn_da[lo_b:hi_b])
  if b_len:
   g=[0]*32;g[19]=b_off;g[25]=b_len;g[26]=11;g[20]=xt_e
   run_c123(g,mem_da,sl_e2e,va_fn=_va64)
 assert sl_e2e==rf_e2e,"Phase 1b build->apply end-to-end mismatch!"
 # Test Phase 1a scatter -> exact [0, 0.125 EiB) VA ((m<<55)|oid)!
 kv_b1=[rng.randrange(64)for _ in range(32)]
 mem_b1,st_b1,cn_b1=_run_scat("rev_b1a_build_scatter_u8",kv_b1,m_init=3,oid_init=5,shift_m=55)
 seen_b1=[]
 for b in range(64):
  for j in range(cn_b1[b]):seen_b1.append(struct.unpack_from("<Q",mem_b1,st_b1[b]+8*j)[0])
 assert sorted(seen_b1)==[((3<<55)|(5+i))for i in range(32)] and all(v<(1<<57)for v in seen_b1)
 return dict(cases=len(cases),poison_pad_words_verified=poison_pad_words,b1a_long_lk_live=round(lk,4),ls64_ops_verified=t64,b2_da_cases=b2_da_cases,b2_da_ls64_ops=b2_da_64,sb_da_live=round(sb_da_live,4),b2_rx_drain_cases=256,b2_rx_ls64_ops=b2_64,build_to_apply_e2e_ok=True,ok=True)
def slab_map_disjoint():
 # Phase 1a (W_col=1): S_tot[col] in [0, 0.125 EiB), L_1a shard in [0.25, 16.00 EiB)
 iv1a=[(0,1<<57),(1<<58,1<<64)]
 assert all(a%64==0 and 0<=a<b<=1<<64 for a,b in iv1a) and iv1a[0][1]<=iv1a[1][0]
 # Phase 1b (W_col=64): S_tot[0..63] in [0, 8.00 EiB), L_b2 shard in [8.25, 16.00 EiB)
 iv1b=[(0,1<<63),((1<<63)+(1<<58),1<<64)]
 assert all(a%64==0 and 0<=a<b<=1<<64 for a,b in iv1b) and iv1b[0][1]<=iv1b[1][0]
 # Phase 1c (TX/RX + Scan): Bit57 S_tot[0..63] + M_g + G_val + tx_tbl disjoint in [0, 16.00 EiB)
 iv=[(c<<58,(c<<58)+(1<<57))for c in range(64)]+[((c<<58)+(1<<57),(c+1)<<58)for c in range(9)]+[((9<<58)+(1<<57),(9<<58)+(1<<57)+(1<<24))]
 iv.sort();assert len(iv)==74 and all(a%64==0 and 0<=a<b<=1<<64 for a,b in iv) and all(iv[i][1]<=iv[i+1][0]for i in range(len(iv)-1))
 return True
def check_doc_code_sync(root,led,op,cl,dres=None,p2_live=None,pool=None):
 root=Path(root)
 names=("proof.md", "STORAGE.md", "RANK-BRIDGE.md", "ADAPTIVE.md", "DESCENT.md", "KERNELS.md", "KERNELS_LA.md", "submission.json")
 docs={nm:(root/nm).read_text() for nm in names}
 proof,storage,rbridge,adaptive,descent,kernels,kla,sub_txt=[docs[nm] for nm in names]
 sc=json.loads(sub_txt)["claims"][0]["score"]
 assert F(int(sc["numerator"]),int(sc["denominator"]))==F(led["claim_p"])
 assert led["claim_p"] in proof and led["claim_p"] in sub_txt
 assert led["exp_run_claim"] in proof and led["exp_run_claim"] in sub_txt
 assert str(led["K_gate"]) in proof and str(led["K_gate"]) in sub_txt
 assert led["p_floor"] in proof and led["p_floor"] in sub_txt
 assert led.get("track_claim") == led["claim_p"], f"cm_data.json track_claim {led.get('track_claim')} != claim_p {led['claim_p']}"
 assert led.get("p_cold_target", "0.391") in proof and led.get("p_cold_target", "0.391") in sub_txt
 assert f"{op['lf']:.2f}" in proof and f"{op['lg']:.2f}" in proof
 assert f"{cl['c_cof_2d_upper_live']:.5f}" in proof and f"{cl['c_cof_2d_upper_live']:.5f}" in kla and f"{cl['c_cof_2d_upper_live']:.5f}" in sub_txt, f"c_cof={cl['c_cof_2d_upper_live']:.5f} ipc_tot={cl['ipc_tot']:.4f} coll_u={cl['coll_u']:.6f}"
 assert "[74.4]" in proof and "[74.4]" in kla and "[74.4]" in sub_txt
 assert f"{cl['band_u']:.4f}" in proof
 assert f"{cl['la_u']:.4f}" in proof
 assert f"{cl['slab_owner_eib']:.3f}" in storage and f"{cl['slab_owner_eib']:.3f}" in kernels
 assert f"{cl['pt_own_frac']:.4f}" in storage
 assert f"{cl['L_max_shells'][0]:.2f}" in kernels and f"{cl['L_max_shells'][0]:.2f}" in proof
 assert f"{cl['ret_mult_f_min']:.5f}" in proof and f"{cl['ret_mult_g_min']:.5f}" in proof and f"{cl['log2_rels_2se_live']:.6f}" in proof
 assert f"{cl['ret_mult_f_min']:.5f}" in descent and f"{cl['ret_mult_g_min']:.5f}" in descent and f"{cl['log2_rels_2se_live']:.6f}" in descent
 assert f"{op['lf']:.2f}" in descent and f"{op['lg']:.2f}" in descent
 assert "3.823 EiB" in storage and "3.823 EiB" in proof
 if pool is not None:
  assert f"{pool['se_y_bits']:.5f}" in proof
 assert "ld64b x0, [x16]" in kernels and "st64b x0, [x21]" in kernels and "rev_b1a_da_u128" in kernels and "rev_b2_da_rot_u64" in kernels and "LD64B" in proof and "ST64B" in proof
 assert "0.3120" in kernels and "0.3120" in proof and f"{cl['ipc_tot']:.4f}" in proof and f"{cl['ipc_tot']:.4f}" in sub_txt and f"{cl['ipc_sieve']:.4f}" in proof
 assert f"{cl['m1a_bld_eib']:.3f} EiB" in storage and f"{cl['m2_rot_bld_eib']:.3f} EiB" in storage and f"{cl['m2_rot_bld_eib']:.3f} EiB" in kernels and f"{cl['m2_rot_bld_eib']:.3f} EiB" in proof and f"{cl['m2_w8_bld_eib']:.3f} EiB" in storage and f"{cl['max_1own_bld_eib']:.3f} EiB" in storage
 assert "0.00000654" in proof and "0.00001509" in proof and "0.909609" in proof and "7.8512" in proof and "7.8512" in kla
 assert "0.0000200" in proof and "0.0000460" in proof and "texc = 6" in proof and "t_mid_lo = 0.70" in proof
 if p2_live is not None:
  g=p2_live["l1_geom_live"]
  assert g["rounding_cell_exact_cover_ok"] is True
  assert f"{g['E_q_exact_256']:.6f}" in proof and f"{g['R_cov_shells'][0]:.2f}" in proof
 if dres is not None:
  phi_s= f"{dres['phi_tree']:.6f}"
  assert phi_s in adaptive and phi_s in descent and phi_s in proof and phi_s in sub_txt
  mf_s,mg_s= f"{dres['descent_miss_f_min_ratio']:.4f}x", f"{dres['descent_miss_min_ratio']:.4f}x"
  assert mf_s in proof and mf_s in descent and mg_s in proof and mg_s in descent
  hc_s= f"min_side_cushion = {dres['hea_surv_analytic']['min_side_cushion']:.3f}"
  sv_s= f"sv_norms_min_side_cushion = {dres['hea_surv_analytic']['sv_norms_min_side_cushion']:.3f}"
  gf_s= f"{dres['hea_surv_analytic']['global_floor_T_min_side_cushion']:.3f}"
  assert hc_s in proof and hc_s in descent and hc_s in adaptive
  assert sv_s in proof and sv_s in descent and sv_s in adaptive
  assert gf_s in proof and gf_s in descent and gf_s in adaptive
 stale_all=("104.638200","105.9915","105.7001","102.4900","0.5447","5.3593","3.7299","1.815","3.485","50.3125","2.008","2.089","median_prod_cushion = 4.24","2.630","nonunit_ub = 0.174","k5_live=7.8512<=9.40","8.9384 <= 9.35","104.723800","106.0771","102.5386","102.0265","102.2669","0.477747","8.730 EiB","0.0001050","0.0000106","0.0000253","0.909488","7.8934","104.810600","106.1639","105.7750","102.6394","5.6451","4.0156","0.445822","1277.92","9.250 EiB","13.251 EiB","104.809900","106.1632","5.6410","4.0115","46.3125","2.638 EiB","104.810000","106.1633","102.6408","0.446372","P0_FLOOR = 0.0002","10^{-10}","104.933600","106.2869","105.9032","102.7570","102.1699","102.6291","99.5500","2.183 EiB","6.1696","4.5401","9.0238","62.96","10.42","2.315","3.735","4.485","5.313","Torsion-16","E_W(Q)","STEPPER_MULS = 3800","105.239700","106.5930","105.200000","106.50","[73.2]","73.20","73.56","0.0001150","0.0002960","0.0000541","0.0001439","0.934251","8.6031","2.722 EiB","0.73132","5.4398","106.2351","103.1390","102.5487","102.6212","0.445535","0.55 * U'","c_thin = 0.32","105.403600","106.7568","0.0003700","0.0009100","0.0001639","0.914156","[72.0]","0.605 * U","63.990711","105.447100","106.8002","106.3800","5.5683","2.5625 <= 2.57","; Band-1a/Band-2 and all cross-owner","(Band-1a/Band-2 and cross-owner kernels use","(`S_b1`, `S_b2`) reside","105.523700","105.52348393","106.8768","106.876692","103.8571","103.8569","96.8233","96.8232",
 "105.219900","106.5731","105.221600","106.5749","106.2135","102.2134","95.6272","5.3589","5.4324","5.4326","0.72411","105.237000","105.238500","106.5918","102.5296","2.685 EiB","0.0002920","106.5903","106.2332","4.1636","3.204 EiB","4.442 EiB","3.381 EiB","5.490 EiB","0.99999368","0.99999425","0.012900","0.0634","0.0568","1.734 EiB","0.0000948","0.0001886","15.91","17.43","65.36","261.41","nonunit_ub = 0.54","65.166432","64.303935","five live comparisons",
 "0.0004800","0.0002140","0.0002500","0.0002650","0.0006250","0.0006700","105.403400","105.412700","2.544 EiB","105.54888393","0.0000071294","0.0000078423",
 "105.549100","105.5491","106.9022","106.9020","103.3338","103.3336","103.9644","103.9643",
 "c_row_chi = 600.0","row_red5_z12","0.90568","D x (D + 4 SM)","Chernoff concentration",
 "nu_fvs","FVS Schur-BW","bls_fvs_explicit","105.632700","105.820300","106.157000",
 )
 for fn,txt in docs.items():
  for tok in stale_all:
   assert tok not in txt, f"Stale token {tok!r} in {fn}!"
  assert re.search(r"\brbit\b",txt,re.I) is None, f"Disallowed mnemonic 'rbit' in {fn}!"
 for tok in ("52664038","de46f228", "a1d2e1bc", "8ed5840d", "b47f3530", "e9a21f56", "a120f898", "byte-identical", "baseline", "prior version"):
  assert tok not in sub_txt.lower(), f"Forbidden comparative token {tok!r} in submission.json!"
 return dict(docs_checked=len(docs),stale_tokens_checked=len(stale_all),sync_ok=True)
