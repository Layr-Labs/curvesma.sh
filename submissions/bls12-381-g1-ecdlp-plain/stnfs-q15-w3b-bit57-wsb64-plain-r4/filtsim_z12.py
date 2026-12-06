"""filtsim_z12.py — Pure-Python-stdlib Z[zeta_12] filtering & product-form simulator for BLS12-381 CM-STNFS..."""
import bisect
import collections
import heapq
import json
import math
import random
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE/"files" if(HERE/"files").is_dir()else HERE
for _p in (str(ROOT),str(HERE)):
 if _p not in sys.path:sys.path.insert(0,_p)
from cm_models import LN2,primes_upto,rho_exact
Q_HX=1000033
CHI_HX=385966
U12=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(-1,0,1,0),(0,-1,0,1),(-1,0,0,0),(0,-1,0,0),(0,0,-1,0),(0,0,0,-1),(1,0,-1,0),(0,1,0,-1),)
U12_SET=set(U12)
U12_INV={U12[k]:U12[(-k)%12]for k in range(12)}
def z12_mul(a,b):
 a0,a1,a2,a3=a
 b0,b1,b2,b3=b
 c0=a0*b0
 c1=a0*b1+a1*b0
 c2=a0*b2+a1*b1+a2*b0
 c3=a0*b3+a1*b2+a2*b1+a3*b0
 c4=a1*b3+a2*b2+a3*b1
 c5=a2*b3+a3*b2
 c6=a3*b3
 return(c0-c4-c6,c1-c5,c2+c4,c3+c5)
def z12_add(a,b):
 return(a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3])
def z12_sub(a,b):
 return(a[0]-b[0],a[1]-b[1],a[2]-b[2],a[3]-b[3])
def z12_is_zero(a):
 return a==(0,0,0,0)
def z12_maxabs(a):
 return max(abs(a[0]),abs(a[1]),abs(a[2]),abs(a[3]))
def z12_eval_mod(v,chi=CHI_HX,q=Q_HX):
 c2=(chi*chi)%q
 c3=(c2*chi)%q
 return(v[0]+v[1]*chi+v[2]*c2+v[3]*c3)%q
def _poisson(rng,lam):
 if lam<=0.0:return 0
 if lam<25.0:
  L=math.exp(-lam)
  p=1.0
  k=0
  while True:
   p*=rng.random()
   if p<=L:return k
   k+=1
 return max(0,round(rng.gauss(lam,math.sqrt(lam))))
def run_filtsim_z12(log2U=12,seed=1,lf=74.40,lg=74.76,nf=537.5,ng=662.4,excess=0.44,W_target=200,s_sm=4,w_mid_scale=1.0,planted_kernel=None,w_max=4096,pf_s=60.0,pg_s=61.3,sbf=359.0,sbg=359.0,sl_g_tgt=428.0,delta_jw=55,q_step=4.0):
 rng=random.Random(seed)
 U_samp=1<<log2U
 uf,ug=nf/lf,ng/lg
 LiBf=(2.0**lf)/(lf*LN2)
 LiBg=(2.0**lg)/(lg*LN2)
 LiB_sum=LiBf+LiBg
 Up_f=int(round(U_samp*LiBf/LiB_sum))
 Up_g=U_samp-Up_f
 n_rels=int(round(excess*U_samp))
 t_dense=0.80
 lsmall=min(t_dense*min(lf,lg),max(8.0,math.log2(max(16.0,n_rels/25.0))+math.log2(6.0)))
 ps_all=primes_upto(int(math.floor(2.0**lsmall)))
 ps_side=ps_all[: :12]
 n_small_tot=2*len(ps_side)
 rf0,rg0=rho_exact(uf),rho_exact(ug)
 kap_f=lambda t:rho_exact(uf-t)/rf0 if rf0>0 else 0.0
 kap_g=lambda t:rho_exact(ug-t)/rg0 if rg0>0 else 0.0
 nt=1000
 ts=[t_dense+(1.0-t_dense)*(i+0.5)/nt for i in range(nt)]
 cum_f,cum_g=[],[]
 tf=tg=0.0
 for t in ts:
  tf+=(2.0**(lf*(t-1.0)))/t
  tg+=(2.0**(lg*(t-1.0)))/t
  cum_f.append(tf)
  cum_g.append(tg)
 cum_f=[x/tf for x in cum_f]
 cum_g=[x/tg for x in cum_g]
 col_lams=[]
 col_meta=[]
 for p in ps_side:
  col_lams.append(n_rels*min(0.99,12.0*kap_f(math.log2(p)/lf)/p));col_meta.append((0,math.log2(p),0.0))
  col_lams.append(n_rels*min(0.99,12.0*kap_g(math.log2(p)/lg)/p));col_meta.append((1,math.log2(p),0.0))
 dt_step=(1.0-t_dense)/nt
 for _ in range(Up_f):
  idx=min(nt-1,bisect.bisect_left(cum_f,rng.random()))
  t=ts[idx]+(rng.random()-0.5)*dt_step
  lb=lf*t
  lam=excess*LiB_sum*kap_f(t)/(2.0**lb)
  col_lams.append(min(float(n_rels),lam));col_meta.append((0,lb,lb if lb>pf_s else 0.0))
 for _ in range(Up_g):
  idx=min(nt-1,bisect.bisect_left(cum_g,rng.random()))
  t=ts[idx]+(rng.random()-0.5)*dt_step
  lb=lg*t
  lam=excess*LiB_sum*kap_g(t)/(2.0**lb)
  col_lams.append(min(float(n_rels),lam));col_meta.append((1,lb,lb if lb>pg_s else 0.0))
 n_small=n_small_tot
 n_cols=len(col_lams)
 w_mid_0=0.0
 for side_L,side_k in ((lf,kap_f),(lg,kap_g)):
  a0,b0=lsmall/side_L,t_dense
  if b0>a0:
   for i in range(64):
    t0=a0+(b0-a0)*i/64.0
    t1=a0+(b0-a0)*(i+1)/64.0
    w_mid_0+=side_k(0.5*(t0+t1))*math.log(t1/t0)
 rows=[dict()for _ in range(n_rels)]
 row_wmid=[w_mid_0*w_mid_scale]*n_rels
 row_sm=[[rng.randrange(1,Q_HX)for _ in range(s_sm)]for _ in range(n_rels)]
 p_keep_est=0.58;inv_q=1.0/q_step
 while True:
  nr_raw=max(n_rels,int(math.ceil(n_rels/p_keep_est)));sc_raw=nr_raw/n_rels
  row_bf=[0.0]*nr_raw;row_bg=[0.0]*nr_raw;row_sf=[0.0]*nr_raw;row_sg=[0.0]*nr_raw
  row_wsf=[0]*nr_raw;row_wsg=[0]*nr_raw;sp_buf=[]
  for c in range(n_small,n_cols):
   k=_poisson(rng,min(0.90*nr_raw,col_lams[c]*sc_raw))
   if k<=0:continue
   if k>nr_raw:k=nr_raw
   sd,lb_c,lb_u=col_meta[c];is_uns=(lb_u>0.0);w_q=0 if is_uns else int(math.floor(lb_c*inv_q+0.5))
   rb_a=row_bf if sd==0 else row_bg;rs_a=row_sf if sd==0 else row_sg;ws_a=row_wsf if sd==0 else row_wsg
   for r_id in rng.sample(range(nr_raw),k):
    if is_uns:rb_a[r_id]+=lb_c
    else:rs_a[r_id]+=lb_c;ws_a[r_id]+=w_q
    sp_buf.append((r_id,c))
  surv=[]
  for r_id in range(nr_raw):
   bf_r=row_bf[r_id];bg_r=row_bg[r_id]
   if bf_r>sbf or bg_r>sbg:continue
   z1,z2=rng.gauss(0.0,1.0),rng.gauss(0.0,1.0)
   z3,z4=rng.gauss(0.0,1.0),rng.gauss(0.0,1.0)
   z5,z6=rng.gauss(0.0,1.0),rng.gauss(0.0,1.0)
   ng_r=ng+12.34*z1;nf_r=nf+16.64*(-0.237*z1+0.97150965*z2)
   tgu=max(30,min(115,int(math.floor((ng_r-sl_g_tgt)*inv_q+0.5))))
   rf_m=max(0.0,nf_r-bf_r-row_sf[r_id]);rg_m=max(0.0,ng_r-bg_r-row_sg[r_id])
   srf=math.sqrt(rf_m);srg=math.sqrt(rg_m)
   bsm_f=min(rf_m,max(0.0,(-1.2768+4.7144*srf-0.000751*rf_m)+(4.4677+2.3744*srf-0.024565*rf_m)*z3))
   bsm_g=min(rg_m,max(0.0,(-1.2768+4.7144*srg-0.000751*rg_m)+(4.4677+2.3744*srg-0.024565*rg_m)*z4))
   sv_f=rf_m-bsm_f;sv_g=rg_m-bsm_g
   sf_u8=row_wsf[r_id]+int(math.floor(sv_f*inv_q+math.sqrt(sv_f/504.0)*z5+0.5))
   sg_u8=row_wsg[r_id]+int(math.floor(sv_g*inv_q+math.sqrt(sv_g/504.0)*z6+0.5))
   if sg_u8>=tgu and(sf_u8+sg_u8)>=(tgu+delta_jw):
    surv.append(r_id)
    if len(surv)==n_rels:break
  if len(surv)>=n_rels:
   raw_to_surv=[-1]*nr_raw
   for idx_s,r_id in enumerate(surv[:n_rels]):raw_to_surv[r_id]=idx_s
   for r_raw,c in sp_buf:
    sr=raw_to_surv[r_raw]
    if sr<0:continue
    u=U12[rng.randrange(12)]
    prev=rows[sr].get(c)
    if prev is None:rows[sr][c]=u
    else:
     nv=z12_add(prev,u)
     if z12_is_zero(nv):del rows[sr][c]
     else:rows[sr][c]=nv
   break
  p_keep_est*=0.5;assert p_keep_est>1e-4
 for c in range(n_small):
  k=_poisson(rng,col_lams[c])
  if k==0:continue
  if k>n_rels:k=n_rels
  for r_id in rng.sample(range(n_rels),k):
   u=U12[rng.randrange(12)]
   prev=rows[r_id].get(c)
   if prev is None:rows[r_id][c]=u
   else:
    nv=z12_add(prev,u)
    if z12_is_zero(nv):del rows[r_id][c]
    else:rows[r_id][c]=nv
 alive_r=[bool(r)for r in rows]
 col_rows=[set()for _ in range(n_cols)]
 for r_id,r in enumerate(rows):
  if alive_r[r_id]:
   for c in r:
    col_rows[c].add(r_id)
 purge_stack_raw=[]
 def purge_singletons():
  q_sing=[c for c in range(n_small,n_cols)if len(col_rows[c])==1]
  while q_sing:
   c=q_sing.pop()
   if len(col_rows[c])!=1:continue
   r_id=next(iter(col_rows[c]))
   if not alive_r[r_id]:continue
   alive_r[r_id]=False;purge_stack_raw.append((c,r_id))
   for c2 in list(rows[r_id].keys()):
    col_rows[c2].discard(r_id)
    if c2>=n_small and len(col_rows[c2])==1:q_sing.append(c2)
 purge_singletons()
 cols_2core={c for c in range(n_cols)if col_rows[c]}
 cols_purge_all=set(cols_2core)
 for _,r_id in purge_stack_raw:cols_purge_all.update(rows[r_id].keys())
 w_all=None
 if planted_kernel is not None:
  c_true,j_piv,w_seed=planted_kernel
  gw=random.Random(w_seed)
  w_all={c:gw.randrange(1,Q_HX)for c in sorted(cols_2core)}
  for c in sorted(cols_purge_all-cols_2core):w_all[c]=gw.randrange(1,Q_HX)
  inv_cp=pow(c_true[j_piv],-1,Q_HX)
  for r_id in range(n_rels):
   if alive_r[r_id]:
    acc=sum(z12_eval_mod(vv,CHI_HX,Q_HX)*w_all[cc]for cc,vv in rows[r_id].items())
    acc+=sum(row_sm[r_id][s]*c_true[s]for s in range(s_sm)if s!=j_piv)
    row_sm[r_id][j_piv]=(-inv_cp*(acc%Q_HX))%Q_HX
  for _,r_id in purge_stack_raw:
   acc=sum(z12_eval_mod(vv,CHI_HX,Q_HX)*w_all[cc]for cc,vv in rows[r_id].items())
   acc+=sum(row_sm[r_id][s]*c_true[s]for s in range(s_sm)if s!=j_piv)
   row_sm[r_id][j_piv]=(-inv_cp*(acc%Q_HX))%Q_HX
 purge_stack=[(c,list(rows[r_id].items()),list(row_sm[r_id]))for c,r_id in purge_stack_raw]
 rows_2core=[(list(rows[i].items()),list(row_sm[i]))for i in range(n_rels)if alive_r[i]]
 n_cols_2core=len(cols_2core)
 pexc=max(6,int(round(0.0001*U_samp)))
 repurge_stack=[];active_cols=set(cols_2core);n_act_r=sum(alive_r)
 def try_drop_row(r_id,na):
  if not alive_r[r_id]or any(len(col_rows[cc])<2 for cc in rows[r_id]):return False,na
  alive_r[r_id]=False;rm_rows=[r_id];q1=[]
  for cc in rows[r_id]:
   col_rows[cc].discard(r_id)
   if len(col_rows[cc])==1:q1.append(cc)
  delta=[];bad=False
  while q1:
   c1=q1.pop()
   if len(col_rows[c1])==0:bad=True;break
   if len(col_rows[c1])!=1:continue
   r0=next(iter(col_rows[c1]))
   if not alive_r[r0]:bad=True;break
   d0=rows[r0]
   if any(len(col_rows[cc])<2 for cc in d0 if cc!=c1)or z12_eval_mod(d0[c1],CHI_HX,Q_HX)==0:bad=True;break
   alive_r[r0]=False;rm_rows.append(r0);delta.append((c1,list(d0.items()),list(row_sm[r0])))
   for cc in d0:
    col_rows[cc].discard(r0)
    if cc!=c1 and len(col_rows[cc])==1:q1.append(cc)
  if bad:
   for rr in reversed(rm_rows):
    alive_r[rr]=True
    for cc in rows[rr]:col_rows[cc].add(rr)
   return False,na
  repurge_stack.extend(delta)
  for c1,_,_ in delta:active_cols.discard(c1)
  return True,na-len(rm_rows)
 while n_act_r-len(active_cols)>pexc:
  par=list(range(n_rels))
  def _find(x):
   while par[x]!=x:par[x]=par[par[x]];x=par[x]
   return x
  for c in active_cols:
   cr=col_rows[c]
   if len(cr)==2:
    r1,r2=cr;a,b=_find(r1),_find(r2)
    if a!=b:par[a]=b
  comp_w={}
  for i in range(n_rels):
   if alive_r[i]:rt=_find(i);comp_w[rt]=comp_w.get(rt,0)+len(rows[i])+row_wmid[i]
  comps=sorted(comp_w.items(),key=lambda kv:-kv[1])
  need=n_act_r-len(active_cols)-pexc
  kill={rt for rt,_ in comps[:max(1,min(need//2+1,max(1,len(comps)//100)))]}
  dropped_any=False
  for i in range(n_rels):
   if alive_r[i]and _find(i) in kill:
    ok_d,n_act_r=try_drop_row(i,n_act_r)
    if ok_d:
     dropped_any=True
     if n_act_r-len(active_cols)<=pexc:break
  if not dropped_any:
   safe=sorted([(len(rows[i])+row_wmid[i],i)for i in range(n_rels)if alive_r[i]and all(len(col_rows[cc])>=2 for cc in rows[i])],reverse=True)
   if not safe:break
   for _,i in safe[:max(1,need)]:
    ok_d,n_act_r=try_drop_row(i,n_act_r)
    if ok_d:
     dropped_any=True
     if n_act_r-len(active_cols)<=pexc:break
   if not dropped_any:break
 post_peel_cols_lost=len(cols_2core-(active_cols|{c for c,_,_ in repurge_stack}))
 final_surplus=n_act_r-len(active_cols)
 assert post_peel_cols_lost==0
 repurge_backsub_errors=0
 if planted_kernel is not None:
  c_true,_,_=planted_kernel;v_rp={c:w_all[c]for c in active_cols}
  for c1,ents,sm_v in reversed(repurge_stack):
   piv_q=0;acc=sum(sm_v[s]*c_true[s]for s in range(s_sm))
   for cc,vv in ents:
    vq=z12_eval_mod(vv,CHI_HX,Q_HX)
    if cc==c1:piv_q=vq
    else:acc+=vq*v_rp[cc]
   vc=(-pow(piv_q,-1,Q_HX)*(acc%Q_HX))%Q_HX
   v_rp[c1]=vc
   if vc!=w_all[c1]:repurge_backsub_errors+=1
  assert repurge_backsub_errors==0
 merge_stack=[]
 n_alive_r=sum(alive_r)
 tot_w=sum(sum(_vinfo(vv)[0]for vv in rows[i].values())+row_wmid[i]for i in range(n_rels)if alive_r[i])
 pq=[]
 for c in range(n_small,n_cols):
  deg=len(col_rows[c])
  if 2<=deg<=24:heapq.heappush(pq,(deg,c))
 assert all((len(rows[i])+row_wmid[i])<=w_max for i in range(n_rels)if alive_r[i]),f"Initial row exceeded W_max={w_max}!"
 while pq and n_alive_r>24 and(tot_w/n_alive_r)<W_target:
  deg0,c=heapq.heappop(pq)
  deg=len(col_rows[c])
  if deg<2 or deg!=deg0 or deg>24:continue
  piv=None
  piv_w=1e18
  for r_id in col_rows[c]:
   if rows[r_id][c] in U12_SET:
    rw=len(rows[r_id])+row_wmid[r_id]
    if rw<piv_w:
     piv=r_id
     piv_w=rw
  if piv is None:continue
  piv_row=rows[piv]
  piv_wm=row_wmid[piv]
  piv_sm=row_sm[piv]
  inv_p=U12_INV[piv_row[c]]
  others=[r_id for r_id in col_rows[c]if r_id!=piv]
  ok=True
  new_rows=[]
  for r_id in others:
   fac=z12_mul(rows[r_id][c],inv_p)
   mnpt=_vinfo(fac)[0]
   nr=dict(rows[r_id])
   for cc,vv in piv_row.items():
    nv=z12_sub(nr.get(cc,(0,0,0,0)),z12_mul(fac,vv))
    if z12_is_zero(nv):nr.pop(cc,None)
    else:
     if z12_maxabs(nv)>255:
      ok=False
      break
     nr[cc]=nv
   exp_terms_nr=sum(_vinfo(vv)[0]for vv in nr.values())
   dm_mid=piv_wm if mnpt==1 else mnpt*piv_wm
   if not ok or (exp_terms_nr+row_wmid[r_id]+dm_mid)>w_max:ok=False;break
   new_rows.append((r_id,nr,fac,dm_mid))
  if not ok:continue
  _dc={}
  for cc in piv_row:
   if cc!=c:_dc[cc]=_dc.get(cc,0)+1
  for r_id,nr,_,_ in new_rows:
   for cc in rows[r_id]:
    if cc!=c and cc not in nr:_dc[cc]=_dc.get(cc,0)+1
   for cc in nr:
    if cc not in rows[r_id]:_dc[cc]=_dc.get(cc,0)-1
  if any(len(col_rows[cc])<=d0 for cc,d0 in _dc.items()if d0>0):continue
  merge_stack.append((c,list(piv_row.items()),list(piv_sm),piv_wm))
  alive_r[piv]=False
  n_alive_r-=1
  tot_w-=(sum(_vinfo(vv)[0]for vv in piv_row.values())+piv_wm)
  for cc in list(piv_row.keys()):
   col_rows[cc].discard(piv)
  touched=set()
  for r_id,nr,fac,dm_mid in new_rows:
   old_r=rows[r_id]
   tot_w+=(sum(_vinfo(vv)[0]for vv in nr.values())-sum(_vinfo(vv)[0]for vv in old_r.values()))+dm_mid
   row_wmid[r_id]+=dm_mid
   fac_q=z12_eval_mod(fac)
   rsm=row_sm[r_id]
   for j in range(s_sm):
    rsm[j]=(rsm[j]-fac_q*piv_sm[j])%Q_HX
   for cc in old_r:
    if cc not in nr:
     col_rows[cc].discard(r_id)
     touched.add(cc)
   for cc in nr:
    if cc not in old_r:
     col_rows[cc].add(r_id)
     touched.add(cc)
   rows[r_id]=nr
   if not nr:
    alive_r[r_id]=False
    n_alive_r-=1
    tot_w-=row_wmid[r_id]
  q_ms=[cc for cc in (touched|set(piv_row.keys()))if len(col_rows[cc])==1]
  while q_ms:
   c1=q_ms.pop()
   if len(col_rows[c1])!=1:continue
   rc=next(iter(col_rows[c1]))
   if not alive_r[rc]or any(len(col_rows[cc])<2 for cc in rows[rc]if cc!=c1):continue
   if z12_eval_mod(rows[rc][c1],CHI_HX,Q_HX)==0:continue
   merge_stack.append((c1,list(rows[rc].items()),list(row_sm[rc]),row_wmid[rc]))
   alive_r[rc]=False
   n_alive_r-=1
   tot_w-=(sum(_vinfo(vv)[0]for vv in rows[rc].values())+row_wmid[rc])
   for cc in list(rows[rc].keys()):
    col_rows[cc].discard(rc)
    touched.add(cc)
    if cc!=c1 and len(col_rows[cc])==1:q_ms.append(cc)
  for cc in touched:
   if cc>=n_small:
    d=len(col_rows[cc])
    if 2<=d<=24:heapq.heappush(pq,(d,cc))
 active_r=[i for i in range(n_rels)if alive_r[i]]
 assert all((sum(_vinfo(vv)[0]for vv in rows[i].values())+row_wmid[i])<=w_max for i in active_r),f"Final row exceeded W_max={w_max}!"
 N_sw=len(active_r)
 _c2r={c:[]for c in range(n_small,n_cols)};_rem={}
 for r in active_r:
  k=0
  for cc in rows[r]:
   if cc>=n_small:_c2r[cc].append(r);k+=1
  _rem[r]=k
 _cd={c:len(v)for c,v in _c2r.items()};_rd=set();_dn=set();_i2={c:0 for c in _cd};_q1=[]
 for r in active_r:
  if _rem[r]==1:_q1.append(r)
  elif _rem[r]==2:
   for cc in rows[r]:
    if cc>=n_small:_i2[cc]+=3
 _fh=[(-(_cd[c]+_i2[c]),c)for c in _cd if _cd[c]>0];heapq.heapify(_fh)
 rec_order=[];rec_piv_row={};rec_piv_lbl={}
 def _dec(c0):
  for r2 in _c2r[c0]:
   if r2 in _rd:continue
   o=_rem[r2];_rem[r2]=o-1
   if o==2:
    _q1.append(r2)
    for c2 in rows[r2]:
     if c2>=n_small and c2 not in _dn:_i2[c2]-=3
   elif o==3:
    for c2 in rows[r2]:
     if c2>=n_small and c2 not in _dn:_i2[c2]+=3;heapq.heappush(_fh,(-(_cd[c2]+_i2[c2]),c2))
 def _pl():
  h=0
  while h<len(_q1):
   r=_q1[h];h+=1
   if r in _rd or _rem[r]!=1:continue
   uc=next((cc for cc in rows[r]if cc>=n_small and cc not in _dn),-1)
   if uc<0 or rows[r][uc]not in U12_SET:continue
   _rd.add(r);_dn.add(uc);rec_piv_row[uc]=r;rec_piv_lbl[r]=len(rec_order);rec_order.append(uc);_dec(uc)
  _q1.clear()
 _pl()
 while _fh:
  k0,c=heapq.heappop(_fh)
  if c in _dn or _cd[c]<=0:continue
  sc=_cd[c]+_i2[c]
  if -sc>k0:heapq.heappush(_fh,(-sc,c));continue
  _dn.add(c);_dec(c);_pl()
 rec_col_idx={c:k for k,c in enumerate(rec_order)}
 recorded_pivots=[]
 for k,c in enumerate(rec_order):
  r_id=rec_piv_row[c]
  r_dict=rows[r_id]
  for cc in r_dict:
   if cc in rec_col_idx:assert rec_col_idx[cc]<=k,"Non-triangular recorded pivot!"
  recorded_pivots.append((c,r_dict[c],[(cc,vv)for cc,vv in r_dict.items()if cc!=c],list(row_sm[r_id]),))
 live_rows=[r_id for r_id in active_r if r_id not in rec_piv_lbl]
 tot_ent=sum(_vinfo(v)[0]for r_id in active_r for v in rows[r_id].values())
 unit_ent=sum(1 for r_id in active_r for v in rows[r_id].values()for tv in _vinfo(v)[3]if abs(tv)==1)
 exp_unit=unit_ent/max(tot_ent,1)
 k5_meas=exp_unit*7.65+(1.0-exp_unit)*22.0
 mean_w=sum(sum(_vinfo(vv)[0]for vv in rows[r_id].values())+row_wmid[r_id]for r_id in active_r)/max(N_sw,1)
 live_w_sum=sum(sum(_vinfo(vv)[0]for vv in rows[r_id].values())+row_wmid[r_id]for r_id in active_r)
 piv_w_sum=sum(sum(_vinfo(vv)[0]for _,vv in ents)+pw for _,ents,_,pw in merge_stack)
 merge_stack_mean_w=(live_w_sum+piv_w_sum)/max(N_sw+len(merge_stack),1)
 live_col_set=sorted({c for r_id in active_r for c in rows[r_id]if c not in rec_col_idx})
 live_rows_full=[(list(rows[r_id].items()),list(row_sm[r_id]))for r_id in live_rows]
 known_sim=set(live_col_set)|set(rec_order)|{c for c,_,_,_ in merge_stack}|{c for c,_,_ in repurge_stack}
 post_merge_cols_lost=len(cols_2core-known_sim)
 merge_backsub_errors=0
 if planted_kernel is not None:
  c_true,_,_=planted_kernel;v_m={c:w_all[c]for c in live_col_set}
  for c1,pv,oth,sm_v in recorded_pivots:
   piv_q=z12_eval_mod(pv,CHI_HX,Q_HX);acc=sum(sm_v[s]*c_true[s]for s in range(s_sm))
   for cc,vv in oth:acc+=z12_eval_mod(vv,CHI_HX,Q_HX)*v_m[cc]
   vc=(-pow(piv_q,-1,Q_HX)*(acc%Q_HX))%Q_HX;v_m[c1]=vc
   if vc!=w_all[c1]:merge_backsub_errors+=1
  for c1,ents,sm_v,_ in reversed(merge_stack):
   piv_q=0;acc=sum(sm_v[s]*c_true[s]for s in range(s_sm))
   for cc,vv in ents:
    vq=z12_eval_mod(vv,CHI_HX,Q_HX)
    if cc==c1:piv_q=vq
    else:acc+=vq*v_m[cc]
   vc=(-pow(piv_q,-1,Q_HX)*(acc%Q_HX))%Q_HX;v_m[c1]=vc
   if vc!=w_all[c1]:merge_backsub_errors+=1
  assert merge_backsub_errors==0,f"merge_backsub_errors={merge_backsub_errors}"
 return dict(log2U=log2U,U=U_samp,seed=seed,n_rels=n_rels,n_cols_2core=n_cols_2core,texc=pexc,final_surplus=final_surplus,n_merge=len(merge_stack),repurge_stack_len=len(repurge_stack),purge_stack_len=len(purge_stack),post_peel_cols_lost=post_peel_cols_lost,post_merge_cols_lost=post_merge_cols_lost,repurge_backsub_errors=repurge_backsub_errors,n_reconstruct_unit=0,cols_unrecovered_tri=post_merge_cols_lost,unrecovered_frac=round(post_merge_cols_lost/max(1,n_cols_2core),6),N_sw=N_sw,N_l=len(live_rows),N_rec=len(recorded_pivots),N_sw_U=round(N_sw/U_samp,6),N_l_U=round(len(live_rows)/U_samp,6),mean_w=round(mean_w,2),merge_stack_mean_w=round(merge_stack_mean_w,4),exp_unit=round(exp_unit,5),k5_meas=round(k5_meas,4),n_live_cols=len(live_col_set),live_col_set=live_col_set,rec_order=rec_order,recorded_pivots=recorded_pivots,live_rows_full=live_rows_full,merge_stack=[(c,e,s)for c,e,s,_ in merge_stack],repurge_stack=repurge_stack,purge_stack=purge_stack,cols_2core=cols_2core,rows_2core=rows_2core,w_all=w_all,)
def main():
 raw=sys.stdin.read().strip()
 req=json.loads(raw)if raw else{}
 log2U=int(req.get("log2U",13));seed=int(req.get("seed",2));wt=int(req.get("W_target",200))
 if not(10<=log2U<=15):raise ValueError("log2U must be in [10, 15]")
 if not(100<=wt<=300):raise ValueError("W_target must be in [100, 300]")
 res=run_filtsim_z12(log2U=log2U,seed=seed,W_target=wt)
 for k in ("live_col_set","rec_order","recorded_pivots","live_rows_full","merge_stack","repurge_stack","purge_stack","cols_2core","rows_2core","w_all"):
  res.pop(k,None)
 res["checks_ok"]=(res["N_l"]>0 and res["N_rec"]>0 and res["exp_unit"]>0.50 and res["post_peel_cols_lost"]==0 and res["post_merge_cols_lost"]==0 and res["cols_unrecovered_tri"]==0)
 print(json.dumps(res,separators=(",",":")))
 if not res["checks_ok"]:raise SystemExit(1)
import base64 as _b64, cmath as _cm, lzma as _lz
_M64=(1<<64)-1
_INV2P53=1.0/9007199254740992.0
_VCACHE={}
def _vinfo(v):
 r=_VCACHE.get(v)
 if r is not None:return r
 a0,a1,a2,a3=v
 if(a0>=0 and a2>=0)or(a0<=0 and a2<=0):t0,t2,t4=a0,a2,0
 elif abs(a0)<=abs(a2):t0,t2,t4=0,a0+a2,-a0
 else:t0,t2,t4=a0+a2,0,a2
 if(a1>=0 and a3>=0)or(a1<=0 and a3<=0):t1,t3,t5=a1,a3,0
 elif abs(a1)<=abs(a3):t1,t3,t5=0,a1+a3,-a1
 else:t1,t3,t5=a1+a3,0,a3
 t6=(t0,t1,t2,t3,t4,t5);npt=n1=mx=0
 for x in t6:
  if x:
   ax=-x if x<0 else x;npt+=1;n1+=ax
   if ax>mx:mx=ax
 r=(npt,n1,mx,t6);_VCACHE[v]=r;return r
for _u0 in U12:_vinfo(_u0)
def _z12_canon(v):
 best=v
 for u in U12:
  w=z12_mul(v,u)
  if w<best:best=w
 return w if False else best
class _Xo256SS:
 __slots__=("s0","s1","s2","s3")
 def __init__(self,seed):
  x=((seed*0x9E3779B97F4A7C15)+0x123456789ABCDEF0)&_M64;st=[]
  for _ in range(4):
   x=(x+0x9E3779B97F4A7C15)&_M64;z=((x^(x>>30))*0xBF58476D1CE4E5B9)&_M64
   z=((z^(z>>27))*0x94D049BB133111EB)&_M64;st.append((z^(z>>31))&_M64)
  self.s0,self.s1,self.s2,self.s3=st
 def u64(self):
  s0,s1,s2,s3=self.s0,self.s1,self.s2,self.s3
  t5=(s1*5)&_M64;res=((((t5<<7)|(t5>>57))&_M64)*9)&_M64;t=(s1<<17)&_M64
  s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M64
  self.s0,self.s1,self.s2,self.s3=s0,s1,s2,s3;return res
 def dbl(self):return(self.u64()>>11)*_INV2P53
 def gauss2(self):
  u1=self.dbl()
  if u1<1e-15:u1=1e-15
  u2=self.dbl()
  rad=math.sqrt(-2.0*math.log(u1));ang=6.283185307179586476925286766559*u2
  return rad*math.cos(ang),rad*math.sin(ang)
 def poisson(self,lam):
  if lam<=0.0:return 0
  if lam<30.0:
   L=math.exp(-lam);p=1.0;k=0
   while True:
    p*=self.dbl()
    if p<=L:return k
    k+=1
  u1=max(1e-15,self.dbl());u2=self.dbl()
  xv=lam+math.sqrt(lam)*math.sqrt(-2.0*math.log(u1))*math.cos(6.28318530717958647692*u2)
  k=int(math.floor(xv+0.5))if xv>=0.0 else-int(math.floor(-xv+0.5))
  return 0 if k<0 else k
def run_filtsim_z12_ladder(log2U=13,seed=0,Lf=74.40,Lg=74.76,Nf=537.5,Ng=662.4,excess=0.44,pexc=0.0,t_dense=0.80,t_mid_lo=0.70,targets=(200,250),kmax=64,cmax=255,w_max=4096,pf_s=60.0,pg_s=61.3,ret_f=1.0,ret_g=1.0,sbf=359.0,sbg=359.0,sl_g_tgt=428.0,delta_jw=55,q_step=4.0,gate_mode="coupled_2d_np_row_rejection"):
 rng=_Xo256SS(seed);uf,ug=Nf/Lf,Ng/Lg;rf0,rg0=rho_exact(uf),rho_exact(ug)
 LiBf=math.exp(Lf*LN2)/(Lf*LN2);LiBg=math.exp(Lg*LN2)/(Lg*LN2);LiB_sum=LiBf+LiBg
 Up=1<<log2U;Up_f=int(math.floor(Up*(LiBf/LiB_sum)+0.5));Up_g=Up-Up_f;Rp=int(math.floor(excess*Up+0.5))
 lsmall=min(t_dense*min(Lf,Lg),max(8.0,math.log(Rp/25.0)/LN2+math.log(6.0)/LN2))
 ps=primes_upto(int(math.floor(math.exp(lsmall*LN2))));nprimes=len(ps);nsmall_side=(nprimes+11)//12
 tlo_f=(lsmall/Lf)if t_mid_lo<=0.0 else max(t_mid_lo,lsmall/Lf)
 tlo_g=(lsmall/Lg)if t_mid_lo<=0.0 else max(t_mid_lo,lsmall/Lg)
 M_mid_f=int(math.floor(Up_f*max(0.0,math.exp(t_dense*Lf*LN2)/(t_dense*Lf*LN2)-math.exp(tlo_f*Lf*LN2)/(tlo_f*Lf*LN2))/LiBf+0.5))if tlo_f<t_dense-1e-9 else 0
 M_mid_g=int(math.floor(Up_g*max(0.0,math.exp(t_dense*Lg*LN2)/(t_dense*Lg*LN2)-math.exp(tlo_g*Lg*LN2)/(tlo_g*Lg*LN2))/LiBg+0.5))if tlo_g<t_dense-1e-9 else 0
 U_sparse=Up+M_mid_f+M_mid_g;U=U_sparse+2*nsmall_side
 nt=1000;ts=[0.0]*nt;cum_f=[0.0]*nt;cum_g=[0.0]*nt;tot_f=tot_g=0.0
 for i in range(nt):
  t=t_dense+(1.0-t_dense)*(i+0.5)/nt;ts[i]=t
  tot_f+=math.exp(Lf*(t-1.0)*LN2)/t;tot_g+=math.exp(Lg*(t-1.0)*LN2)/t;cum_f[i]=tot_f;cum_g[i]=tot_g
 cum_f=[x/tot_f for x in cum_f];cum_g=[x/tot_g for x in cum_g]
 tsm_f=[0.0]*nt;cumm_f=[0.0]*nt;dt_mf=(t_dense-tlo_f)/nt
 if M_mid_f>0:
  tf=0.0
  for i in range(nt):
   t=tlo_f+(t_dense-tlo_f)*(i+0.5)/nt;tsm_f[i]=t;tf+=math.exp(Lf*(t-t_dense)*LN2)/t;cumm_f[i]=tf
  cumm_f=[x/tf for x in cumm_f]
 tsm_g=[0.0]*nt;cumm_g=[0.0]*nt;dt_mg=(t_dense-tlo_g)/nt
 if M_mid_g>0:
  tg=0.0
  for i in range(nt):
   t=tlo_g+(t_dense-tlo_g)*(i+0.5)/nt;tsm_g[i]=t;tg+=math.exp(Lg*(t-t_dense)*LN2)/t;cumm_g[i]=tg
  cumm_g=[x/tg for x in cumm_g]
 col_lams=[0.0]*U;col_log2p=[0.0]*U;col_q=[0]*U;col_side=[0]*U;col_lb_uns=[0.0]*U;dt_step=(1.0-t_dense)/nt;cid=0
 for side_id,n_s,cm_s,u_s,L_s,r0_s,p_s,r_m in((0,Up_f,cum_f,uf,Lf,rf0,pf_s,ret_f),(1,Up_g,cum_g,ug,Lg,rg0,pg_s,ret_g)):
  for _ in range(n_s):
   idx=min(nt-1,bisect.bisect_left(cm_s,rng.dbl()));t=ts[idx]+(rng.dbl()-0.5)*dt_step
   lb=L_s*t;rm=r_m if lb>p_s else 1.0
   kap=(rho_exact(u_s-t)/r0_s)if r0_s>0.0 else 0.0
   lam=min(0.90*Rp,excess*LiB_sum*kap*rm/math.exp(lb*LN2))
   col_lams[cid]=lam;col_log2p[cid]=lb;col_side[cid]=side_id;col_lb_uns[cid]=lb if lb>p_s else 0.0;cid+=1
 for side_id,n_m,cm_m,ts_m,dt_m,u_s,L_s,r0_s in((0,M_mid_f,cumm_f,tsm_f,dt_mf,uf,Lf,rf0),(1,M_mid_g,cumm_g,tsm_g,dt_mg,ug,Lg,rg0)):
  for _ in range(n_m):
   idx=min(nt-1,bisect.bisect_left(cm_m,rng.dbl()));t=ts_m[idx]+(rng.dbl()-0.5)*dt_m
   lb=L_s*t;kap=(rho_exact(u_s-t)/r0_s)if r0_s>0.0 else 0.0
   lam=min(0.90*Rp,excess*LiB_sum*kap/math.exp(lb*LN2))
   col_lams[cid]=lam;col_log2p[cid]=lb;col_side[cid]=side_id;col_lb_uns[cid]=0.0;cid+=1
 for side_id,(u_s,L_s,r0_s) in enumerate(((uf,Lf,rf0),(ug,Lg,rg0))):
  for i in range(0,nprimes,12):
   q=ps[i];lp=math.log(float(q))/LN2;kap=(rho_exact(u_s-lp/L_s)/r0_s)if r0_s>0.0 else 0.0
   col_lams[cid]=Rp*min(0.90,12.0*kap/q);col_log2p[cid]=lp;col_q[cid]=q;col_side[cid]=side_id;col_lb_uns[cid]=0.0;cid+=1
 w_mid=w_mid_28=0.0
 for u_s,L_s,r0_s,tmax_s in((uf,Lf,rf0,tlo_f if M_mid_f>0 else t_dense),(ug,Lg,rg0,tlo_g if M_mid_g>0 else t_dense)):
  tmin=lsmall/L_s
  if tmax_s>tmin+1e-12:
   dt=(tmax_s-tmin)/256.0
   for i in range(256):
    t=tmin+dt*(i+0.5);dw=((rho_exact(u_s-t)/r0_s)if r0_s>0.0 else 0.0)*dt/t;w_mid+=dw
    if L_s*t<=28.0:w_mid_28+=dw
 Rp_raw=Rp;n_surv=Rp;max_row_bf=0.0;max_row_bg=0.0;stageb_row_keep_frac=1.0;ret_f_realized=1.0;ret_g_realized=1.0;ret_f_siev_realized=1.0;ret_g_siev_realized=1.0;cond_nf_mean=Nf;cond_ng_mean=Ng
 row_e=[[]for _ in range(Rp)]
 if gate_mode=="coupled_2d_np_row_rejection":
  p_keep_est=0.29 if log2U<=14 else (0.48 if log2U==15 else 0.58);rng_p1=(rng.s0,rng.s1,rng.s2,rng.s3);inv_q=1.0/q_step
  while True:
   rng.s0,rng.s1,rng.s2,rng.s3=rng_p1
   Rp_raw=max(Rp,int(math.ceil(Rp/p_keep_est)));scale_raw=Rp_raw/Rp
   row_bf=[0.0]*Rp_raw;row_bg=[0.0]*Rp_raw;row_sf_hi=[0.0]*Rp_raw;row_sg_hi=[0.0]*Rp_raw
   row_wsf_hi=[0]*Rp_raw;row_wsg_hi=[0]*Rp_raw;stamp=[0]*Rp_raw;sp_buf=[];_sp_app=sp_buf.append
   raw_f_inc=raw_g_inc=raw_fs_inc=raw_gs_inc=0;_M=_M64;_pois=rng.poisson
   for c in range(U_sparse):
    lam_r=min(0.90*Rp_raw,col_lams[c]*scale_raw)
    k=_pois(lam_r)
    if k<=0:continue
    if k>Rp_raw:k=Rp_raw
    tag=c+1;sd=col_side[c];lb_c=col_log2p[c];is_uns=(col_lb_uns[c]>0.0)
    w_q=0 if is_uns else int(math.floor(lb_c/q_step+0.5))
    if is_uns:
     if sd==0:raw_f_inc+=k
     else:raw_g_inc+=k
    else:
     if sd==0:raw_fs_inc+=k
     else:raw_gs_inc+=k
    rb_arr=row_bf if sd==0 else row_bg
    rs_arr=row_sf_hi if sd==0 else row_sg_hi
    ws_arr=row_wsf_hi if sd==0 else row_wsg_hi
    s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3
    if is_uns:
     for _ in range(k):
      while True:
       t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M
       s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M
       r=res%Rp_raw
       if stamp[r]!=tag:break
      stamp[r]=tag;rb_arr[r]+=lb_c;_sp_app((r,c))
    else:
     for _ in range(k):
      while True:
       t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M
       s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M
       r=res%Rp_raw
       if stamp[r]!=tag:break
      stamp[r]=tag;rs_arr[r]+=lb_c;ws_arr[r]+=w_q;_sp_app((r,c))
    rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3
   pass_r=[0]*Rp_raw;n_surv=0;sum_nf=0.0;sum_ng=0.0;_sqrt=math.sqrt;_floor=math.floor;_log=math.log;_cos=math.cos;_sin=math.sin
   _s53=1.0/9007199254740992.0;_2pi=6.283185307179586476925286766559
   s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3
   for r in range(Rp_raw):
    bf_r=row_bf[r];bg_r=row_bg[r]
    if bf_r>sbf or bg_r>sbg:continue
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*_s53
    if u1<1e-15:u1=1e-15
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*_s53
    rad=_sqrt(-2.0*_log(u1));ang=_2pi*u2;z1=rad*_cos(ang);z2=rad*_sin(ang)
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*_s53
    if u1<1e-15:u1=1e-15
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*_s53
    rad=_sqrt(-2.0*_log(u1));ang=_2pi*u2;z3=rad*_cos(ang);z4=rad*_sin(ang)
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*_s53
    if u1<1e-15:u1=1e-15
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*_s53
    rad=_sqrt(-2.0*_log(u1));ang=_2pi*u2;z5=rad*_cos(ang);z6=rad*_sin(ang)
    ng_r=Ng+12.34*z1;nf_r=Nf+16.64*(-0.237*z1+0.97150965*z2)
    tgu=0 if sl_g_tgt>=550.0 else max(30,min(115,int(_floor((ng_r-sl_g_tgt)*inv_q+0.5))))
    rf_m=nf_r-bf_r-row_sf_hi[r];rf_m=0.0 if rf_m<0.0 else rf_m
    rg_m=ng_r-bg_r-row_sg_hi[r];rg_m=0.0 if rg_m<0.0 else rg_m
    srf=_sqrt(rf_m);srg=_sqrt(rg_m)
    bsm_f=(-1.2768+4.7144*srf-0.000751*rf_m)+(4.4677+2.3744*srf-0.024565*rf_m)*z3
    bsm_f=0.0 if bsm_f<0.0 else(rf_m if bsm_f>rf_m else bsm_f)
    bsm_g=(-1.2768+4.7144*srg-0.000751*rg_m)+(4.4677+2.3744*srg-0.024565*rg_m)*z4
    bsm_g=0.0 if bsm_g<0.0 else(rg_m if bsm_g>rg_m else bsm_g)
    sv_f=rf_m-bsm_f;sv_g=rg_m-bsm_g
    sf_u8=row_wsf_hi[r]+int(_floor(sv_f*inv_q+_sqrt(sv_f/504.0)*z5+0.5))
    sg_u8=row_wsg_hi[r]+int(_floor(sv_g*inv_q+_sqrt(sv_g/504.0)*z6+0.5))
    if sg_u8>=tgu and(sf_u8+sg_u8)>=(tgu+delta_jw):
     pass_r[r]=1;n_surv+=1;sum_nf+=nf_r;sum_ng+=ng_r
   rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3
   if n_surv>=Rp:
    raw_to_surv=[-1]*Rp_raw;kept=0;max_row_bf=0.0;max_row_bg=0.0
    for r in range(Rp_raw):
     if pass_r[r]and kept<Rp:
      raw_to_surv[r]=kept;kept+=1
      if row_bf[r]>max_row_bf:max_row_bf=row_bf[r]
      if row_bg[r]>max_row_bg:max_row_bg=row_bg[r]
    assert kept==Rp
    cond_nf_mean=sum_nf/n_surv;cond_ng_mean=sum_ng/n_surv
    break
   p_keep_est*=0.5;assert p_keep_est>1e-6
  assert max_row_bf<=sbf+1e-9 and max_row_bg<=sbg+1e-9
  stageb_row_keep_frac=n_surv/Rp_raw
  u_pos=0;u_len=len(sp_buf);surv_f_inc=surv_g_inc=surv_fs_inc=surv_gs_inc=0
  for c in range(U_sparse):
   sd=col_side[c];is_uns=(col_lb_uns[c]>0.0)
   while u_pos<u_len and sp_buf[u_pos][1]==c:
    sr=raw_to_surv[sp_buf[u_pos][0]];u_pos+=1
    if sr<0:continue
    if is_uns:
     if sd==0:surv_f_inc+=1
     else:surv_g_inc+=1
    else:
     if sd==0:surv_fs_inc+=1
     else:surv_gs_inc+=1
    row_e[sr].append((c,U12[rng.u64()%12]))
  assert u_pos==u_len
  stamp2=[0]*Rp;_U12=U12
  for c in range(U_sparse,U):
   k=_pois(col_lams[c])
   if k<=0:continue
   if k>Rp:k=Rp
   q=col_q[c];tag=c+1;invq=(1.0/q)if q>0 else 0.0
   s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3
   for _ in range(k):
    while True:
     t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M
     s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M
     sr=res%Rp
     if stamp2[sr]!=tag:break
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M
    s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M
    stamp2[sr]=tag;u=_U12[res%12]
    if q>0:
     v=1
     while True:
      t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M
      s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M
      if (res>>11)*_s53<invq:v+=1
      else:break
     if v>1:u=(v*u[0],v*u[1],v*u[2],v*u[3])
    row_e[sr].append((c,u))
   rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3
  raw_f_mean=raw_f_inc/Rp_raw;surv_f_mean=surv_f_inc/Rp
  ret_f_realized=(surv_f_mean/raw_f_mean)if raw_f_mean>0.0 else 1.0
  raw_g_mean=raw_g_inc/Rp_raw;surv_g_mean=surv_g_inc/Rp
  ret_g_realized=(surv_g_mean/raw_g_mean)if raw_g_mean>0.0 else 1.0
  raw_fs_mean=raw_fs_inc/Rp_raw;surv_fs_mean=surv_fs_inc/Rp
  ret_f_siev_realized=(surv_fs_mean/raw_fs_mean)if raw_fs_mean>0.0 else 1.0
  raw_gs_mean=raw_gs_inc/Rp_raw;surv_gs_mean=surv_gs_inc/Rp
  ret_g_siev_realized=(surv_gs_mean/raw_gs_mean)if raw_gs_mean>0.0 else 1.0
 else:
  raise ValueError(f"Unsupported gate_mode: {gate_mode}")
 row_alive=[bool(e)for e in row_e];row_rw=[0.0]*Rp;colw=[0]*U;crows=[[]for _ in range(U)];nalive=0
 for i in range(Rp):
  if not row_alive[i]:continue
  nalive+=1;w=w_mid
  for c,v in row_e[i]:w+=_vinfo(v)[0];colw[c]+=1;crows[c].append(i)
  assert w<=w_max,f"Initial row {i} weight {w} exceeded W_max={w_max}!"
  row_rw[i]=w
 sq=[c for c in range(U)if colw[c]==1];ncols=sum(1 for w in colw if w>0)
 def peel_bfs():
  nonlocal nalive,ncols
  qh=0
  while qh<len(sq):
   c=sq[qh];qh+=1
   if colw[c]!=1:continue
   for ri in crows[c]:
    if row_alive[ri]:
     row_alive[ri]=False;nalive-=1
     for cc,_ in row_e[ri]:
      colw[cc]-=1
      if colw[cc]==0:ncols-=1
      elif colw[cc]==1:sq.append(cc)
     break
  sq.clear()
 peel_bfs();ncols_2core_init=ncols;nalive_2core_init=nalive;n_repurge_pivs=0
 _tf_om=tlo_f if M_mid_f>0 else t_dense;_tg_om=tlo_g if M_mid_g>0 else t_dense
 h_omit=int(math.ceil(Up_f*(math.exp(_tf_om*Lf*LN2)/(_tf_om*Lf*LN2))/LiBf+Up_g*(math.exp(_tg_om*Lg*LN2)/(_tg_om*Lg*LN2))/LiBg))
 texc_net=max(6,int(pexc*Up));texc=texc_net+h_omit;act=[i for i in range(Rp)if row_alive[i]];par=list(range(Rp));col_first=[-1]*U
 def uf_find(x):
  while par[x]!=x:par[x]=par[par[x]];x=par[x]
  return x
 def safe_peel_bfs():
  nonlocal nalive,ncols,n_repurge_pivs
  qh=0
  while qh<len(sq):
   c=sq[qh];qh+=1
   if colw[c]!=1:continue
   for ri in crows[c]:
    if row_alive[ri]:
     ok_r=True
     for cc,cv in row_e[ri]:
      if cc==c:
       if cv not in U12_SET:ok_r=False;break
      elif colw[cc]<2:ok_r=False;break
     if not ok_r:break
     row_alive[ri]=False;nalive-=1;n_repurge_pivs+=1
     for cc,_ in row_e[ri]:
      colw[cc]-=1
      if colw[cc]==0:ncols-=1
      elif colw[cc]==1:sq.append(cc)
     break
  sq.clear()
 while nalive-ncols>texc:
  act=[i for i in act if row_alive[i]]
  for i in act:par[i]=i
  touched=[]
  for i in act:
   for c,_ in row_e[i]:
    if colw[c]==2:
     cf=col_first[c]
     if cf<0:col_first[c]=i;touched.append(c)
     else:
      u0,v0=uf_find(cf),uf_find(i)
      if u0!=v0:par[u0]=v0
  for c in touched:col_first[c]=-1
  comp_w={}
  for i in act:
   ok2=True
   for c,_ in row_e[i]:
    if colw[c]<2:ok2=False;break
   if not ok2:continue
   rt=uf_find(i);comp_w[rt]=comp_w.get(rt,0.0)+row_rw[i]
  if not comp_w:break
  comps=sorted(comp_w.items(),key=lambda kv:(-kv[1],kv[0]))
  need=nalive-ncols-texc;nb=max(1,min(need//2+1,max(1,len(comps)//100)));kill={rt for rt,_ in comps[:nb]}
  dropped_any=False
  for i in act:
   if not row_alive[i]or uf_find(i)not in kill:continue
   ok2=True
   for c,_ in row_e[i]:
    if colw[c]<2:ok2=False;break
   if not ok2:continue
   row_alive[i]=False;nalive-=1;dropped_any=True
   for cc,_ in row_e[i]:
    colw[cc]-=1
    if colw[cc]==1:sq.append(cc)
   safe_peel_bfs()
   if nalive-ncols<=texc:break
  if not dropped_any:
   for i in act:
    if not row_alive[i]:continue
    ok2=True
    for c,_ in row_e[i]:
     if colw[c]<2:ok2=False;break
    if not ok2:continue
    row_alive[i]=False;nalive-=1;dropped_any=True
    for cc,_ in row_e[i]:
     colw[cc]-=1
     if colw[cc]==1:sq.append(cc)
    safe_peel_bfs()
    if nalive-ncols<=texc:break
   if not dropped_any:break
 post_peel_cols_lost=ncols_2core_init-(ncols+n_repurge_pivs);final_surplus=nalive-(ncols+h_omit);n_merge_pivs=0;merge_piv_w_sum=0.0
 r_e=[row_e[i]for i in range(Rp)if row_alive[i]];nrows_tot=len(r_e);r_alive=[True]*nrows_tot
 r_rw=[row_rw[i]for i in range(Rp)if row_alive[i]];r_wmid_t=[w_mid]*nrows_tot;r_wmid_c=[w_mid]*nrows_tot
 r_mid=[[]for _ in range(nrows_tot)];r_imul=[1]*nrows_tot;cols=[[]for _ in range(U)]
 for i in range(nrows_tot):
  for c,v in r_e[i]:cols[c].append([i,v in U12_SET])
 def col_del(c,row):
  cl=cols[c]
  for idx in range(len(cl)):
   if cl[idx][0]==row:cl[idx]=cl[-1];cl.pop();return
 def col_upd(c,row,is_u):
  cl=cols[c]
  for idx in range(len(cl)):
   if cl[idx][0]==row:cl[idx][1]=is_u;return
 def col_key(c):
  cl=cols[c];wgt=len(cl)
  if wgt<=2:return float(wgt-3)
  best=1e18
  for ri,is_u in cl:
   if is_u and r_rw[ri]<best:best=r_rw[ri]
  return float(wgt-2)*best
 def rfind(ents,col):
  lo,hi=0,len(ents)-1
  while lo<=hi:
   mid=(lo+hi)>>1;cc=ents[mid][0]
   if cc==col:return ents[mid][1]
   if cc<col:lo=mid+1
   else:hi=mid-1
  return None
 def mid_add(ml,ck,x):
  if x<=0.0:return
  for it in ml:
   if it[0]==ck:it[1]+=x;return
  ml.append([ck,x])
 def mid_combine(di,pi,m):
  mu=m in U12_SET;pm=r_mid[pi]
  if mu and not pm:return
  dm=r_mid[di];pnu=sum(it[1]for it in pm)
  if not mu:
   pu=r_wmid_c[pi]-pnu
   if pu>0.0:mid_add(dm,_z12_canon(m),pu)
  for pk,pc in pm:
   nk=pk if mu else _z12_canon(z12_mul(m,pk))
   if nk not in U12_SET:mid_add(dm,nk,pc)
 def eval_snap(W_tgt,maxc_cur,sseed):
  U5,G1=7.65,22.0;alive_idx=[i for i in range(nrows_tot)if r_alive[i]];N_sw=len(alive_idx)
  _vi=_vinfo;_U12S=U12_SET
  tot_rw=sum(r_rw[i]for i in alive_idx);crs=[[]for _ in range(U_sparse)];rem_c=[0]*N_sw
  for a,ri in enumerate(alive_idx):
   cnt=0
   for c,_ in r_e[ri]:
    if c<U_sparse:crs[c].append(a);cnt+=1
   rem_c[a]=cnt
  cdeg=[len(crs[c])for c in range(U_sparse)];dc=[-1]*N_sw;col_done=[False]*U_sparse;peel_a=[];q1=[];inv2=[0]*U_sparse
  for a in range(N_sw):
   if rem_c[a]==1:q1.append(a)
   elif rem_c[a]==2:
    for c,_ in r_e[alive_idx[a]]:
     if c<U_sparse:inv2[c]+=3
  fheap=[]
  for c in range(U_sparse):
   if cdeg[c]>0:heapq.heappush(fheap,(-(cdeg[c]+inv2[c]),c))
  def _dec_l(c0):
   for a2 in crs[c0]:
    if dc[a2]>=0:continue
    o=rem_c[a2];rem_c[a2]=o-1
    if o==2:
     q1.append(a2)
     for c2,_ in r_e[alive_idx[a2]]:
      if c2<U_sparse and not col_done[c2]:inv2[c2]-=3
    elif o==3:
     for c2,_ in r_e[alive_idx[a2]]:
      if c2<U_sparse and not col_done[c2]:inv2[c2]+=3;heapq.heappush(fheap,(-(cdeg[c2]+inv2[c2]),c2))
  def _pl_l():
   qh=0
   while qh<len(q1):
    a=q1[qh];qh+=1
    if dc[a]>=0 or rem_c[a]!=1:continue
    uc=-1;uv=None
    for c,vv in r_e[alive_idx[a]]:
     if c<U_sparse and not col_done[c]:uc=c;uv=vv;break
    if uc<0 or uv not in _U12S:continue
    dc[a]=uc;col_done[uc]=True;peel_a.append(a);_dec_l(uc)
   q1.clear()
  _pl_l()
  while fheap:
   k0,c=heapq.heappop(fheap)
   if col_done[c]or cdeg[c]<=0:continue
   sc=cdeg[c]+inv2[c]
   if -sc>k0:heapq.heappush(fheap,(-sc,c));continue
   col_done[c]=True;_dec_l(c);_pl_l()
  nrec=len(peel_a);col_dp=[0]*U;max_dp=0
  for a in peel_a:
   c=dc[a];ri=alive_idx[a];mx=0
   for x,_ in r_e[ri]:
    if x!=c and col_dp[x]>mx:mx=col_dp[x]
   col_dp[c]=mx+1
   if mx+1>max_dp:max_dp=mx+1
  et=eo=ec=es4=it=io=ic=is4=tp=tg=0.0;srng=_Xo256SS((sseed^0xABCDEF1234567890)&_M64);m28f=(w_mid_28/w_mid)if w_mid>0.0 else 0.0
  for a,ri in enumerate(alive_idx):
   pc=dc[a];nb4=nb3=nb2=0;rp=0.0
   for c,val in r_e[ri]:
    t6=_vi(val)[3];lp=col_log2p[c];ip=(c==pc)
    for tv in t6:
     if not tv:continue
     v=-tv if tv<0 else tv;et+=1.0
     if v==1:eo+=1.0
     elif v<=4:es4+=1.0
     tc=(U5*v)if v<=4 else G1;ec+=tc
     if not ip:
      rp+=tc
      if v<=4 and lp<=28.0:
       if lp<=14.0:nb4+=v
       elif lp<=18.25:nb3+=v
       else:nb2+=v
   nuc=sum(x[1]for x in r_mid[ri]);uc=max(0.0,r_wmid_c[ri]-nuc);io+=uc;it+=uc;ic+=uc*U5;rp+=uc*U5
   if m28f>0.0 and uc>0.0:nb2+=srng.poisson(uc*m28f)
   for mk,xc in r_mid[ri]:
    t6=_vi(mk)[3];npm=0;vc=0.0
    for tv in t6:
     if not tv:continue
     v=-tv if tv<0 else tv;npm+=1;vc+=(U5*v)if v<=4 else G1
     if 1<v<=4:is4+=xc
     if v<=4 and m28f>0.0:nb2+=v*srng.poisson(xc*m28f)
    it+=xc*npm;ic+=xc*vc;rp+=xc*vc
   g4,r4=divmod(nb4,4);g3,r3=divmod(nb3+r4,3);g2=(nb2+r3)//2
   tp+=rp;tg+=rp-(3*g4+2*g3+g2)*U5
  tt=et+it;to=eo+io;tc_all=ec+ic;max_rw_s=max((r_rw[i]for i in alive_idx),default=0.0)
  assert tt<=tot_rw+1e-6,f"Expanded term count {tt} exceeded upper bound tot_rw={tot_rw}!"
  n_ret=N_sw+n_merge_pivs
  ms_mw=(tot_rw+merge_piv_w_sum)/max(n_ret,1)
  mp_mw=(merge_piv_w_sum/n_merge_pivs)if n_merge_pivs>0 else 0.0
  return dict(W_target=W_tgt,N_sw=N_sw,N_l=N_sw-nrec,depth=max_dp,avg_w=tt/max(N_sw,1),max_row_w=max_rw_s,merge_stack_mean_w=ms_mw,merge_piv_mean_w=mp_mw,unit_frac=(to/tt)if tt>0 else 1.0,exp_unit=(eo/et)if et>0 else 1.0,small4_nu_frac=((es4+is4)/max(tt-to,1e-9)),k5=(tc_all/tt)if tt>0 else U5,tab_ratio=(tg/tp)if tp>0 else 1.0)
 nrows=nrows_tot;totw=sum(r_rw);heap=[]
 _heappush=heapq.heappush;_heappop=heapq.heappop;_vi=_vinfo;_U12S=U12_SET;_U12I=U12_INV;_zmul=z12_mul;_zsub=z12_sub
 for c in range(U):
  if 0<len(cols[c])<=kmax:_heappush(heap,(col_key(c),c))
 snaps=[];ti=0;ntg=len(targets);maxc=1
 while heap and ti<ntg:
  ik,c=_heappop(heap);cl=cols[c];wgt=len(cl)
  if wgt==0 or wgt>kmax:continue
  ck=col_key(c)
  if ck>ik+1e-9:_heappush(heap,(ck,c));continue
  if wgt==1:
   if not cl[0][1]:continue
   ri=cl[0][0]
   if any(len(cols[cc])<2 for cc,_ in r_e[ri]if cc!=c):continue
   n_merge_pivs+=1;merge_piv_w_sum+=r_rw[ri];r_alive[ri]=False;nrows-=1;totw-=r_rw[ri]
   for cc,_ in r_e[ri]:
    col_del(cc,ri)
    if 0<len(cols[cc])<=kmax:_heappush(heap,(col_key(cc),cc))
   r_e[ri]=[]
   avg=totw/max(nrows,1)
   while ti<ntg and avg>=targets[ti]:
    assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max
    snaps.append(eval_snap(targets[ti],maxc,seed+targets[ti]));ti+=1
   continue
  piv=-1;brw=1e18
  for ri,iu in cl:
   if iu and(r_rw[ri]<brw or(r_rw[ri]==brw and ri<piv)):brw=r_rw[ri];piv=ri
  if piv<0:continue
  pre=r_e[piv];pc_inv=_U12I[rfind(pre,c)];prl=len(pre);pri=r_imul[piv];ok=True
  _dc={cb:1 for cb,_ in pre if cb!=c}
  for ri,_ in cl:
   if ri==piv:continue
   rei=r_e[ri];m=_zmul(rfind(rei,c),pc_inv);vim=_vi(m)
   if r_imul[ri]+vim[1]*pri>cmax or r_rw[ri]+vim[0]*r_rw[piv]>w_max:ok=False;break
   a=0;rel=len(rei)
   for cb,pv in pre:
    while a<rel and rei[a][0]<cb:a+=1
    has_a=(a<rel and rei[a][0]==cb)
    ov=rei[a][1]if has_a else(0,0,0,0)
    nv=_zsub(ov,_zmul(m,pv))
    if _vi(nv)[2]>cmax:ok=False;break
    if cb!=c:
     if has_a and nv==(0,0,0,0):_dc[cb]=_dc.get(cb,0)+1
     elif not has_a:_dc[cb]=_dc.get(cb,0)-1
   if not ok:break
  if ok and any(len(cols[cb])<=d0 for cb,d0 in _dc.items()if d0>0):ok=False
  if not ok:continue
  n_merge_pivs+=1;merge_piv_w_sum+=r_rw[piv]
  csnap=[x[0]for x in cl]
  for ri in csnap:
   if ri==piv:continue
   rei=r_e[ri];orw=r_rw[ri];m=_zmul(rfind(rei,c),pc_inv);mnpt,mn1,_,_= _vi(m)
   r_imul[ri]+=mn1*pri;maxc=max(maxc,r_imul[ri]);mid_combine(ri,piv,m)
   dm=r_wmid_t[piv]if mnpt==1 else mnpt*r_wmid_t[piv];r_wmid_t[ri]+=dm;r_wmid_c[ri]+=r_wmid_c[piv];totw+=dm
   oe=[];a=b=0;rel=len(rei);ntm=0
   while a<rel or b<prl:
    if b==prl or(a<rel and rei[a][0]<pre[b][0]):
     ent=rei[a];oe.append(ent);ntm+=_vi(ent[1])[0];a+=1
    elif a==rel or pre[b][0]<rei[a][0]:
     cc,pv=pre[b];mv=_zmul(m,pv);nv=(-mv[0],-mv[1],-mv[2],-mv[3]);vi=_vi(nv)
     oe.append((cc,nv));cols[cc].append([ri,nv in _U12S]);totw+=vi[0];ntm+=vi[0];maxc=max(maxc,vi[2]);b+=1
    else:
     cc,ov=rei[a];_,pv=pre[b];nv=_zsub(ov,_zmul(m,pv));no=_vi(ov)[0]
     if nv==(0,0,0,0):
      totw-=no;col_del(cc,ri)
      if 0<len(cols[cc])<=kmax:_heappush(heap,(col_key(cc),cc))
     else:
      vi=_vi(nv);totw+=vi[0]-no;ntm+=vi[0];oe.append((cc,nv));col_upd(cc,ri,nv in _U12S);maxc=max(maxc,vi[2])
     a+=1;b+=1
   r_e[ri]=oe;nrw=r_wmid_t[ri]+ntm;r_rw[ri]=nrw
   if nrw<orw:
    for cc,_ in oe:
     if len(cols[cc])<=kmax:_heappush(heap,(col_key(cc),cc))
  r_alive[piv]=False;nrows-=1;totw-=r_rw[piv]
  for cc,_ in pre:
   if cc==c:continue
   col_del(cc,piv)
   if 0<len(cols[cc])<=kmax:_heappush(heap,(col_key(cc),cc))
  cols[c].clear();r_e[piv]=[]
  avg=totw/max(nrows,1)
  while ti<ntg and avg>=targets[ti]:
   assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max
   snaps.append(eval_snap(targets[ti],maxc,seed+targets[ti]));ti+=1
 while ti<ntg:
  assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max
  snaps.append(eval_snap(targets[ti],maxc,seed+targets[ti]));ti+=1
 s200=snaps[0];s250=snaps[1]if len(snaps)>1 else s200
 max_rw=s200["max_row_w"]
 assert max_rw<=w_max,f"Row weight {max_rw} exceeded W_max={w_max}!"
 ncols_final=sum(1 for cl0 in cols if cl0)
 post_merge_cols_lost=ncols_2core_init-(ncols_final+n_repurge_pivs+n_merge_pivs)
 return dict(log2U=log2U,seed=seed,U=Up,U_tot=U,h_omit=h_omit,w_mid=round(w_mid,4),N_sw=s200["N_sw"]+h_omit,N_l=s200["N_l"]+h_omit,N_sw_250=s250["N_sw"]+h_omit,depth=s200["depth"],avg_w=round(s200["avg_w"],4),max_row_w=round(max_rw,2),w_max_guard=w_max,merge_stack_mean_w=round(s200["merge_stack_mean_w"],4),merge_piv_mean_w=round(s200["merge_piv_mean_w"],4),unit_frac=round(s200["unit_frac"],6),exp_unit=round(s200["exp_unit"],6),small4_nu_frac=round(s200["small4_nu_frac"],6),k5=round(s200["k5"],6),tab_ratio=round(s200["tab_ratio"],6),max_row_bf=round(max_row_bf,2),max_row_bg=round(max_row_bg,2),Rp_raw=Rp_raw,n_surv=n_surv,stageb_row_keep_frac=round(stageb_row_keep_frac,6),ret_f_realized=round(ret_f_realized,6),ret_g_realized=round(ret_g_realized,6),ret_f_siev_realized=round(ret_f_siev_realized,6),ret_g_siev_realized=round(ret_g_siev_realized,6),cond_nf_mean=round(cond_nf_mean,3),cond_ng_mean=round(cond_ng_mean,3),n_2c_rows=nalive_2core_init,n_2c_cols=ncols_2core_init,texc=texc_net,final_surplus=final_surplus,gate_mode=gate_mode,post_peel_cols_lost=post_peel_cols_lost,post_merge_cols_lost=post_merge_cols_lost)
def verify_h3_ladder_and_fit(la,log2_Up,run_u12=False,op=None,nf_cond=None,ng_cond=None,coll=None):
 lad=la["ladder"]
 assert[x["log2U"]for x in lad]==list(range(16,27)),"Ladder must span 2^16..2^26!"
 for i in range(1,len(lad)):
  a,b=lad[i-1],lad[i]
  assert b["nl"]<a["nl"]and b["sw"]<a["sw"]and b["exp_unit"]>a["exp_unit"],"Active LA ladder metrics (nl, sw, exp_unit) must be strictly monotonic across 2^16..2^26!"
 assert all(1.0-(x["exp_unit"]-2.0*x["se_eu"])<=la["nonunit_ub"]for x in lad if x["log2U"]>=20),"nonunit_ub must cover the worst 2^20..2^26 rung!"
 assert all(x["tab_ratio"]<=0.82 for x in lad),"tab_ratio must stay <= 0.82 << 1.0 = tab_ratio_charged across 2^16..2^26!"
 r26=lad[-1]
 assert all(x["post_peel_cols_lost_max"]==0 and x["post_merge_cols_lost_max"]==0 for x in lad),"Zero column loss required across 2^16..2^26!"
 assert all(x["max_row_w"]<=4096.0 for x in lad),"All ladder runs must satisfy max_row_w <= W_max = 4,096!"
 assert all(x["avg_w"]<201.0 for x in lad if x["log2U"]>=21)and all(x["avg_w"]<203.0 for x in lad if x["log2U"]>=20),"All U >= 2^21 ladder runs must satisfy avg_w < 201.0 (and U >= 2^20 < 203.0)!"
 assert all(x.get("merge_stack_mean_w_max",0.0)<=201.0 for x in lad),"Aggregate retained merge_stack mean weight must be <= 201.0!"
 assert all(abs(x.get("sbf",0.0)-359.0)<1e-9 and abs(x.get("sbg",0.0)-359.0)<1e-9 and abs(x.get("pf_s",0.0)-60.0)<1e-9 and abs(x.get("pg_s",0.0)-61.3)<1e-9 and abs(x.get("sl_g_tgt",0.0)-428.0)<1e-9 and int(x.get("delta_jw",0))==55 and abs(x.get("q_step",0.0)-4.0)<1e-9 and abs(x.get("ret_f",0.0)-1.0)<1e-9 and abs(x.get("ret_g",0.0)-1.0)<1e-9 and int(x.get("texc",0))==6 and abs(x.get("t_mid_lo",0.0)-0.70)<1e-9 and int(x.get("M_mid",0))>0 and int(x.get("h_omit",0))>0 and int(x.get("final_surplus_min",0))==6 and int(x.get("final_surplus_max",0))==6 and x.get("n_2c_surplus_min",0)>6 and x.get("stageb_mode")=="coupled_2d_np_row_rejection" and 0.35<x.get("stageb_row_keep_frac",0.0)<0.75 for x in lad),"Matched coupled 2D-NP L-LA (texc=6, t_mid_lo=0.70, h_omit>0, final_surplus=6, sbf=sbg=359, pf_s=60.0, pg_s=61.3, sl_g=428, djw=55, q=4.0) must be bound across ladder!"
 assert all(x.get("max_row_bf_max",0.0)<=359.0+1e-9 and x.get("max_row_bg_max",0.0)<=359.0+1e-9 for x in lad),"Stage-B (359, 359) row residual caps violated!"
 if coll is not None:
  det=coll["det"]
  assert all(abs(x["sbf"]-float(det["sbf"]))<1e-9 and abs(x["sbg"]-float(det["sbg"]))<1e-9 and abs(x["pf_s"]-float(coll["p_f"]))<1e-9 and abs(x["pg_s"]-float(coll["p_g"]))<1e-9 and abs(x["sl_g_tgt"]-float(det["sl_g_tgt"]))<1e-9 and int(x["delta_jw"])==int(det["delta_jw"]) and abs(x["q_step"]-float(det["b1_q_g"]))<1e-9 and abs(x["q_step"]-float(det["b1_q_f"]))<1e-9 for x in lad),"H3 ladder parameters must match shipped collection law identically!"
 if op is not None:
  assert all(abs(x["excess"]-float(op["exc"]))<1e-9 and abs(x.get("lf_sim",0.0)-float(op["lf"]))<1e-9 and abs(x.get("lg_sim",0.0)-float(op["lg"]))<1e-9 for x in lad),"Ladder (lf, lg, exc) must match operating point!"
 _tp=la.get("trim_pairs",[])
 assert len(_tp)>=4 and all(p["lla_texc"]==6 and p["base_texc"]>6 and p["lla_nl"]<p["base_nl"] and p["lla_sw"]<p["base_sw"] and p["base_lost_max"]==0 and p["lla_lost_max"]==0 and len(p.get("seeds",[]))==p["n_seeds"] for p in _tp),"Paired same-seed surplus-6 L-LA trimming checks must show strict nl/sw reduction with 0/0 column loss!"
 if nf_cond is not None and ng_cond is not None:
  assert all(abs(x["nf_sim"]-nf_cond)<=2.0 and abs(x["ng_sim"]-ng_cond)<=2.0 for x in lad),"Ladder conditioned norms must match operating point (two-sided +-2.0b)!"
 assert abs(la["eu_26"]-r26["exp_unit"])<1e-9 and abs(la["se_eu_26"]-r26["se_eu"])<1e-9,"cfg_la eu_26/se_eu_26 must match 2^26 ladder!"
 assert la["nl_cap"]>2.0*r26["nl"]and la["sw_cap"]>2.0*r26["sw"],"H3 caps must have >2.0x headroom over 2^26 means!"
 assert la["nl_cap"]>(r26["nl"]+2.0*r26["se_l"])*2.0 and la["sw_cap"]>(r26["sw"]+2.0*r26["se_sw"])*2.0
 assert all(la["nl_cap"]>x["nl"]and la["sw_cap"]>x["sw"]for x in lad[6:]),"H3 caps must exceed EVERY 2^22..2^26 mean!"
 assert r26["unit_frac"]>=0.960 and r26["exp_unit"]>=0.905 and la["tab_ratio_charged"]==1.0
 eu_lo=la["eu_26"]-2.0*la["se_eu_26"]
 _nonunit_ir=float(la.get("gen_ir",22.0))if la.get("k5_mode")=="hex6" else 116.0
 _unit_ir=float(la.get("unit_ir",7.65))
 k5_live=eu_lo*_unit_ir+(1.0-eu_lo)*_nonunit_ir
 assert la["k5_charged"]>=k5_live+0.50 and all(la["k5_charged"]>(x["exp_unit"]*_unit_ir+(1.0-x["exp_unit"])*_nonunit_ir)for x in lad[3:])
 lad_fit=[x for x in lad if x["log2U"]>=17]
 xs=[math.log(x["log2U"])for x in lad_fit];mx=sum(xs)/len(xs);sxx=sum((x-mx)**2 for x in xs)
 fits={}
 for k,cap in(("nl",la["nl_cap"]),("sw",la["sw_cap"])):
  ys=[math.log(x[k])for x in lad_fit];my=sum(ys)/len(ys);sl=sum((x-mx)*(y-my)for x,y in zip(xs,ys))/sxx
  al=-sl;c=math.exp(my-sl*mx);merr=max(abs((c/(x["log2U"]**al))-x[k])/x[k]for x in lad_fit);pr=c/(log2_Up**al)
  assert al>1.50 and merr<0.22 and cap/pr>5.0
  fits[k]=dict(c=round(c,6),alpha=round(al,6),max_rel_err=round(merr,4),proj=round(pr,7),cap_over_proj=round(cap/pr,2))
 u13=None;sens_u13=None;u15_mid=None
 if run_u12:
  u13=run_filtsim_z12_ladder(13,1)
  assert u13["U"]==8192 and u13["h_omit"]==1 and u13["gate_mode"]=="coupled_2d_np_row_rejection" and u13["texc"]==6 and u13["final_surplus"]==6 and u13["n_2c_rows"]==524 and u13["n_2c_cols"]==455 and u13["N_sw"]>0 and u13["N_l"]>0 and u13["avg_w"]<=200.0+64.0*4096.0/u13["N_sw"] and u13["max_row_w"]<=4096 and u13["merge_stack_mean_w"]<=201.0 and u13["Rp_raw"]==12428 and u13["n_surv"]==5841 and abs(u13["stageb_row_keep_frac"]-0.469987)<1e-6 and abs(u13["ret_f_realized"]-0.769502)<1e-6 and abs(u13["ret_g_realized"]-0.715034)<1e-6 and u13["max_row_bf"]<=359.0+1e-9 and u13["max_row_bg"]<=359.0+1e-9 and u13["post_peel_cols_lost"]==0 and u13["post_merge_cols_lost"]==0 and u13["small4_nu_frac"]>0.15
  u12=run_filtsim_z12_ladder(12,1,targets=(200,))
  assert u12["U"]==4096 and u12["h_omit"]==1 and u12["post_peel_cols_lost"]==0 and u12["post_merge_cols_lost"]==0 and u12["final_surplus"]==6
  _sb_bg=run_filtsim_z12_ladder(13,1,sl_g_tgt=424.0,targets=(200,))
  _sb_hr=run_filtsim_z12_ladder(12,1,sbf=420.0,sbg=400.0,targets=(200,))
  _sb_ns=run_filtsim_z12_ladder(12,1,sl_g_tgt=600.0,delta_jw=0,targets=(200,))
  for _sr in (_sb_bg,_sb_hr,_sb_ns):
   assert _sr["post_peel_cols_lost"]==0 and _sr["post_merge_cols_lost"]==0 and _sr["final_surplus"]==6
  assert _sb_bg["stageb_row_keep_frac"]<=u13["stageb_row_keep_frac"] and _sb_bg["N_l"]<=u13["N_l"]+2 and _sb_bg["N_sw"]<=u13["N_sw"]+2,"Column-wide B_{g,odd,max} +4b threshold shift must reduce keep fraction and stay within toy U=8,192 discrete variance!"
  sens_u13={nm:dict(U=r["U"],ref_U=ref["U"],ref_N_l=ref["N_l"],ref_N_sw=ref["N_sw"],keep=r["stageb_row_keep_frac"],ret_f=r["ret_f_realized"],ret_g=r["ret_g_realized"],N_l=r["N_l"],N_sw=r["N_sw"],nl_ratio=round(r["N_l"]/ref["N_l"],4),sw_ratio=round(r["N_sw"]/ref["N_sw"],4),exp_unit=r["exp_unit"])for nm,r,ref in (("bgmax_plus4b",_sb_bg,u13),("hi_ret_420_400",_sb_hr,u12),("cap359_noscore",_sb_ns,u12))}
  assert all(v["U"]==v["ref_U"] for v in sens_u13.values())
  u15_mid=run_filtsim_z12_ladder(15,1,targets=(200,))
  assert u15_mid["U"]==32768 and u15_mid["U_tot"]>32768 and u15_mid["h_omit"]==1 and u15_mid["texc"]==6 and u15_mid["final_surplus"]==6 and u15_mid["n_2c_rows"]>u15_mid["n_2c_cols"]>1500 and u15_mid["N_sw"]>0 and u15_mid["N_l"]>0 and 0.60<=u15_mid["exp_unit"]<=0.85 and 0.60<=u15_mid["unit_frac"]<=0.90 and u15_mid["post_peel_cols_lost"]==0 and u15_mid["post_merge_cols_lost"]==0
 return dict(scales="16..26",n_seeds_26=r26["n_seeds"],stage_b_capped=True,stage_b_mode="coupled_2d_np_row_rejection",texc=6,t_mid_lo=0.70,sbf=359.0,sbg=359.0,pf_s=60.0,pg_s=61.3,sl_g_tgt=428.0,delta_jw=55,stageb_row_keep_frac_26=r26["stageb_row_keep_frac"],ret_f_realized_26=r26["ret_f_realized"],ret_g_realized_26=r26["ret_g_realized"],all_active_monotonic=True,max_row_w_all_le_4096=True,avg_w_ge20_lt_201=True,merge_stack_mean_w_max=round(max(x.get("merge_stack_mean_w_max",0.0)for x in lad),4),nl_26=r26["nl"],se_l_26=r26["se_l"],sw_26=r26["sw"],se_sw_26=r26["se_sw"],eu_26=r26["exp_unit"],se_eu_26=r26["se_eu"],nl_headroom_26=round(la["nl_cap"]/r26["nl"],4),sw_headroom_26=round(la["sw_cap"]/r26["sw"],4),trim_pairs=_tp,tab_ratio_charged=1.0,unit_ir=_unit_ir,gen_ir=_nonunit_ir,k5_live=round(k5_live,4),k5_charged=la["k5_charged"],inv_log_fit=fits,live_u13_seed1=u13,live_u15_midprime_seed1=u15_mid,h3_sensitivity_bridge_u13=sens_u13)


# ---- r4 H3 geometric per-row / per-column gate-law comparison ----
def _geom_gate_laws_z12(U=1024,n_rows=2400,seed=20261204,nf=537.5,ng=662.4,sb=359.0,djw=55,q=4.0,pf=60.0,pg=61.3,lf=74.40,lg=74.76,t_mid=0.70,lat_size=32,det=None,pool=None):
 """ONE raw population built from the package's published simulator laws (column weights
 1/(c log(c+3)+7), k_ent in [10,18] entries per row, two-shell saturated/unsaturated
 classes, Gaussian row norms ng_r = ng + 12.34 z1, nf_r = nf + 16.64(-0.237 z1 +
 0.97150965 z2)) with an EXPLICIT 2-adic class c in {0,1,2} per row (entry weights
 w_cls s_vals^4; v2(N_g) = 12c; unitdomain.verify_pool_2adic_live).  Gates on the SAME rows:
 (A) filtsim row proxy tgu(ng_r) = clamp(floor((ng_r - sl_g)/q + 0.5), tmin, tmax) with
     clamped residual budgets [the published simulator law];
 (B) same proxy threshold, but rows whose assigned factor product exceeds the norm on
     either side are IMPOSSIBLE and rejected (not clamped, not subtracted);
 (C) production geometric law per row: B_{g,odd,max}(b,c) = 0.25b-grid top of the odd
     g-norm (cls_tgu_v1: B_g,max - 12c); T = max(tmin, min(tmax, max(round((B_odd -
     sl_g)/q), 128 + floor(B_odd*rmg) - 255))) [the cm_models / unitdomain law]; the u8
     g-score is computed on the ODD part; gate S_g >= T, S_f + S_g >= T + djw;
 (D) production PER-COLUMN law: rows are generated in special-q lattices of lat_size
     rows; B_g,max(lattice) = grid top of its largest g-norm and every row of the lattice
     is gated at T(lattice,c) = law(B_g,max(lattice) - 12c): the threshold is shared by
     the column and set by the column geometry, not by the row's own norm.
 Downstream: identical singleton-peel 2-core survival on each gated copy."""
 rng=random.Random(seed);det=det or {}
 sl_g_tgt=float(det.get("sl_g_tgt",428.0));q=float(det.get("b1_q_g",q));djw=int(det.get("delta_jw",djw));sb=float(det.get("sbg",sb))
 tmin=int(det.get("tg_u8_min",30));tmax=int(det.get("tg_u8_max",115));hs=float((pool or {}).get("hist_step",0.25))
 assert det.get("tg_mode","per_col_bgmax_adaptive")=="per_col_bgmax_adaptive"
 inv_q=1.0/q;rmg=max(round(b/q)/b for b in [33.0+i/16.0 for i in range(625)])
 w_cls=(225.0/256.0,225.0/2048.0,23.0/2048.0);s_val=tuple((pool or {}).get("s_vals",(1.0,1.4,1.82)))
 tws=sum(wc*(sc**4)for wc,sc in zip(w_cls,s_val));e_cls=[wc*(sc**4)/tws for wc,sc in zip(w_cls,s_val)];v2=(0.0,12.0,24.0)
 wts=[1.0/(c*math.log(c+3.0)+7.0)for c in range(1,U+1)];sw=sum(wts);cum=[];acc=0.0
 for x in wts:
  acc+=x/sw;cum.append(acc)
 cols=[]
 for c in range(U):
  side=0 if(c%2==0)else 1;is_unsat=(rng.random()<0.45);lo=(pf if side==0 else pg);hi=(lf if side==0 else lg)
  cols.append((side,rng.uniform(t_mid*hi,hi) if is_unsat else rng.uniform(lo,t_mid*hi),is_unsat))
 row_bf=[0.0]*n_rows;row_bg=[0.0]*n_rows;row_sf=[0.0]*n_rows;row_sg=[0.0]*n_rows;row_wsf=[0]*n_rows;row_wsg=[0]*n_rows;incid=[]
 for r in range(n_rows):
  for _ in range(rng.randint(10,18)):
   c=min(U-1,bisect.bisect_left(cum,rng.random()));side,lb,is_unsat=cols[c]
   if is_unsat:
    if side==0:row_bf[r]+=lb
    else:row_bg[r]+=lb
   else:
    wq=int(math.floor(lb*inv_q+0.5))
    if side==0:row_sf[r]+=lb;row_wsf[r]+=wq
    else:row_sg[r]+=lb;row_wsg[r]+=wq
   incid.append((r,c))
 Z=[];n_cls=[0,0,0]
 for r in range(n_rows):
  z1,z2,z3,z4,z5,z6=(rng.gauss(0.0,1.0)for _ in range(6));u=rng.random()
  cls=0 if u<e_cls[0]else(1 if u<e_cls[0]+e_cls[1]else 2);n_cls[cls]+=1
  Z.append((ng+12.34*z1,nf+16.64*(-0.237*z1+0.97150965*z2),z3,z4,z5,z6,cls))
 def _tgu(ng_r):
  return max(tmin,min(tmax,int(math.floor((ng_r-sl_g_tgt)*inv_q+0.5))))
 def _tgd(b_odd):
  return max(tmin,min(tmax,max(int(round((b_odd-sl_g_tgt)/q)),128+math.floor(b_odd*rmg)-255)))
 def _u8(r,rf,rg):
  ng_r,nf_r,z3,z4,z5,z6,cls=Z[r];srf=math.sqrt(rf);srg=math.sqrt(rg)
  bsm_f=min(max(0.0,(-1.2768+4.7144*srf-0.000751*rf)+(4.4677+2.3744*srf-0.024565*rf)*z3),max(0.0,rf))
  bsm_g=min(max(0.0,(-1.2768+4.7144*srg-0.000751*rg)+(4.4677+2.3744*srg-0.024565*rg)*z4),max(0.0,rg))
  sv_f=rf-bsm_f;sv_g=rg-bsm_g
  return row_wsf[r]+int(math.floor(sv_f*inv_q+math.sqrt(max(0.0,sv_f)/504.0)*z5+0.5)),row_wsg[r]+int(math.floor(sv_g*inv_q+math.sqrt(max(0.0,sv_g)/504.0)*z6+0.5))
 # per row: [rf, rg, rgo, B_odd(row), T_row, tgu_proxy, cls, lattice, T_column]
 T_rows=[];n_imp_full=n_imp_odd=0
 for r in range(n_rows):
  ng_r,nf_r,z3,z4,z5,z6,cls=Z[r];rf=nf_r-row_bf[r]-row_sf[r];rg=ng_r-row_bg[r]-row_sg[r];bgo=ng_r-v2[cls];rgo=bgo-row_bg[r]-row_sg[r]
  n_imp_full+=(rf<0.0 or rg<0.0);n_imp_odd+=(rf<0.0 or rgo<0.0)
  T_rows.append([rf,rg,rgo,hs*math.ceil(bgo/hs),0,_tgu(ng_r),cls,r//lat_size,0])
 B_lat={}
 for t_ in T_rows:
  bo=t_[3]+v2[t_[6]];B_lat[t_[7]]=max(B_lat.get(t_[7],0.0),bo)
 for t_ in T_rows:
  t_[4]=_tgd(t_[3]);t_[8]=_tgd(B_lat[t_[7]]-v2[t_[6]])
  assert (128-t_[4])+math.floor(t_[3]*rmg)<=248<=255 and (128-t_[8])+math.floor((B_lat[t_[7]]-v2[t_[6]])*rmg)<=248<=255,"live u8 overflow!"
 def _ok(r):
  return not(row_bf[r]>sb or row_bg[r]>sb)
 def _gA(r):
  if not _ok(r):return False
  sf,sg=_u8(r,max(0.0,T_rows[r][0]),max(0.0,T_rows[r][1]))
  return sg>=T_rows[r][5] and(sf+sg)>=(T_rows[r][5]+djw)
 def _gB(r):
  if not _ok(r)or T_rows[r][0]<0.0 or T_rows[r][1]<0.0:return False
  sf,sg=_u8(r,T_rows[r][0],T_rows[r][1])
  return sg>=T_rows[r][5] and(sf+sg)>=(T_rows[r][5]+djw)
 def _gC(r,Tcol):
  if not _ok(r)or T_rows[r][0]<0.0 or T_rows[r][2]<0.0:return False
  sf,sg=_u8(r,T_rows[r][0],T_rows[r][2]);T=T_rows[r][Tcol]
  return sg>=T and(sf+sg)>=(T+djw)
 def _peel_2core(kept):
  rows_of={}
  for (r,c)in incid:
   if kept[r]:rows_of.setdefault(r,[]).append(c)
  cr={}
  for r,cs in rows_of.items():
   for c in cs:cr.setdefault(c,set()).add(r)
  q1=[c for c,s in cr.items() if len(s)==1];removed=set()
  while q1:
   c=q1.pop();s=cr.get(c)
   if not s or len(s)!=1:continue
   r=next(iter(s))
   if r in removed:continue
   removed.add(r)
   for cc in rows_of[r]:
    s2=cr.get(cc)
    if s2 is None:continue
    s2.discard(r)
    if len(s2)==0:del cr[cc]
    elif len(s2)==1:q1.append(cc)
  return len([c for c,s in cr.items() if len(s)>=2]),sum(len(s)for s in cr.values())
 def _wilson(k,nn,z=1.959963984540054):
  if nn<=0:return [0.0,0.0]
  ph=k/nn;den=1.0+z*z/nn;ctr=ph+z*z/(2.0*nn);rad=z*math.sqrt((ph*(1.0-ph)+z*z/(4.0*nn))/nn)
  return [round((ctr-rad)/den,4),round((ctr+rad)/den,4)]
 def _one(name,gate):
  kept=[gate(r)for r in range(n_rows)];nk=sum(kept);alive,n_ent=_peel_2core(kept);ks=[0,0,0]
  for r in range(n_rows):
   if kept[r]:ks[T_rows[r][6]]+=1
  return dict(name=name,keep_frac=round(nk/n_rows,4),keep_ci95=_wilson(nk,n_rows),n_kept=nk,alive_2core_cols=alive,entries_after_peel=n_ent,kept_cls_shares=[round(x/nk,4)if nk else None for x in ks]),kept
 alive0,ent0=_peel_2core([True]*n_rows);n_pf=n_rows-n_imp_full;n_po=n_rows-n_imp_odd
 a,ka=_one("proxy_clamped",_gA);b,kb=_one("proxy_reject_impossible",_gB);c,kc=_one("geometric_row_T_classes",lambda r:_gC(r,4));d,kd=_one("geometric_column_T_classes",lambda r:_gC(r,8))
 b["keep_frac_possible"]=round(b["n_kept"]/n_pf,4)
 for g in (c,d):
  g["keep_frac_possible"]=round(g["n_kept"]/n_po,4)
 Td=[t[4]-t[5]for t in T_rows];Tl=[t[8]-t[4]for t in T_rows]
 def _dis(kx,ky):
  return [sum(1 for r in range(n_rows)if kx[r]and not ky[r]),sum(1 for r in range(n_rows)if ky[r]and not kx[r])]
 res=dict(U=U,n_rows=n_rows,lat_size=lat_size,n_lattices=n_rows//lat_size,n_impossible_full=n_imp_full,n_impossible_odd=n_imp_odd,raw_cls_shares=[round(x/n_rows,4)for x in n_cls],raw_cls_shares_nominal=[round(x,4)for x in e_cls],
  clamped_kept_impossible_rows=sum(1 for r in range(n_rows)if ka[r]and(T_rows[r][0]<0.0 or T_rows[r][1]<0.0)),
  gates=dict(proxy_clamped=a,proxy_reject_impossible=b,geometric_row_T_classes=c,geometric_column_T_classes=d),no_gate=dict(alive_2core_cols=alive0,entries=ent0),
  reject_vs_clamp_keep_diff=round(abs(b["keep_frac"]-a["keep_frac"]),4),column_vs_row_T_keep_diff=round(abs(d["keep_frac"]-c["keep_frac"]),4),
  geometric_vs_proxy_keep_diff=round(abs(c["keep_frac_possible"]-b["keep_frac_possible"]),4),geometric_vs_proxy_discordant=_dis(kb,kc),column_vs_row_discordant=_dis(kc,kd),
  possible_row_keep_frac_diff_ci95=[round(b["keep_frac_possible"]-c["keep_frac_possible"]-1.959963984540054*math.sqrt(max(1e-12,b["keep_frac_possible"]*(1-b["keep_frac_possible"])/n_pf+c["keep_frac_possible"]*(1-c["keep_frac_possible"])/n_po)),4),round(b["keep_frac_possible"]-c["keep_frac_possible"]+1.959963984540054*math.sqrt(max(1e-12,b["keep_frac_possible"]*(1-b["keep_frac_possible"])/n_pf+c["keep_frac_possible"]*(1-c["keep_frac_possible"])/n_po)),4)],
  reject_vs_clamp_2core_rel_diff=round((a["alive_2core_cols"]-b["alive_2core_cols"])/max(1,a["alive_2core_cols"]),4),
  geometric_vs_proxy_2core_rel_diff=round(abs(c["alive_2core_cols"]-b["alive_2core_cols"])/max(1,b["alive_2core_cols"]),4),
  geometric_vs_proxy_entries_rel_diff=round(abs(c["entries_after_peel"]-b["entries_after_peel"])/max(1,b["entries_after_peel"]),4),
  column_vs_row_2core_rel_diff=round(abs(d["alive_2core_cols"]-c["alive_2core_cols"])/max(1,c["alive_2core_cols"]),4),
  row_T_minus_proxy_hist={str(k):Td.count(k)for k in sorted(set(Td))},column_T_minus_row_T_hist={str(k):Tl.count(k)for k in sorted(set(Tl))},
  row_T_kept_mean=round(sum(T_rows[r][4]for r in range(n_rows)if kc[r])/max(1,c["n_kept"]),3),column_T_kept_mean=round(sum(T_rows[r][8]for r in range(n_rows)if kd[r])/max(1,d["n_kept"]),3),proxy_tgu_kept_mean=round(sum(T_rows[r][5]for r in range(n_rows)if kb[r])/max(1,b["n_kept"]),3),
  same_underlying_matrix=True,rmg=rmg)
 return res

def verify_geometric_gate_laws_z12(det,pool):
 """H3 gate-law evidence (r4): the production B_{g,odd,max}(b,c)-adaptive threshold (per row
 and per column) with the 2-adic class structure versus the filtsim row proxy, on one
 population, with impossible rows rejected.  Prints the measured numbers; asserts only
 structural sanity (same matrix, keep in (0.2, 1), 2-core no larger than ungated)."""
 r=_geom_gate_laws_z12(det=det,pool=pool)
 assert r["same_underlying_matrix"]is True and 0.20<r["gates"]["proxy_clamped"]["keep_frac"]<1.0
 for g in r["gates"].values():
  if "keep_frac_possible"in g:
   assert 0.20<g["keep_frac_possible"]<1.0 and g["alive_2core_cols"]<=r["no_gate"]["alive_2core_cols"]and g["entries_after_peel"]<=r["no_gate"]["entries"]
 return dict(toy=r,checks_ok=True,reject_vs_clamp_keep_diff=r["reject_vs_clamp_keep_diff"],geometric_vs_proxy_keep_diff=r["geometric_vs_proxy_keep_diff"],column_vs_row_T_keep_diff=r["column_vs_row_T_keep_diff"],
  geometric_vs_proxy_2core_rel_diff=r["geometric_vs_proxy_2core_rel_diff"],geometric_vs_proxy_entries_rel_diff=r["geometric_vs_proxy_entries_rel_diff"],column_vs_row_2core_rel_diff=r["column_vs_row_2core_rel_diff"])

if __name__=="__main__":main()
