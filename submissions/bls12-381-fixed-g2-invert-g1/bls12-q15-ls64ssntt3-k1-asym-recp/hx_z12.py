import json;import random;import sys;from pathlib import Path;HERE=Path(__file__).resolve().parent;ROOT=HERE/"files" if(HERE/"files").is_dir()else HERE
for _p in(str(ROOT),str(HERE)):
 if _p not in sys.path:sys.path.insert(0,_p)
import cm_models;from filtsim_z12 import CHI_HX,Q_HX,run_filtsim_z12,z12_eval_mod
def _rref(rows,q):
 R=[r[:]for r in rows if any(r)]
 if not R:return 0,[],[]
 nc=len(R[0]);pivs=[];k=0
 for c in range(nc):
  p=next((i for i in range(k,len(R))if R[i][c]),None)
  if p is None:continue
  R[k],R[p]=R[p],R[k];iv=pow(R[k][c],q-2,q);rk=[(x*iv)%q for x in R[k]];R[k]=rk
  for i in range(len(R)):
   if i!=k and R[i][c]:f=R[i][c];R[i]=[(a-f*b)%q for a,b in zip(R[i],rk)]
  pivs.append(c);k+=1
 return k,pivs,R[:k]
def _rank_rows(rows,q):return _rref(rows,q)[0]
def _right_nullspace(rows,nc,q):
 rk,pivs,R=_rref(rows,q);piv_set=set(pivs);free_cols=[c for c in range(nc)if c not in piv_set];basis=[]
 for fc in free_cols:
  v=[0]*nc;v[fc]=1
  for r_idx,pc in enumerate(pivs):v[pc]=(-R[r_idx][fc])%q
  basis.append(v)
 return rk,basis
def run_hx_on_filtered_z12(log2U=12,seed=1,m=12,n=8,s_sm=4,lf=72.00,lg=72.36,nf=540.7,ng=662.6,excess=0.605):
 Q,chi=Q_HX,CHI_HX;assert(pow(chi,4,Q)-pow(chi,2,Q)+1)%Q==0;g=random.Random(seed*7919+n*31+m)
 if seed%2==0:c_true=[0,1]+[g.randrange(1,Q)for _ in range(s_sm-2)];j_piv=1
 else:c_true=[1]+[g.randrange(1,Q)for _ in range(s_sm-1)];j_piv=0
 fres=run_filtsim_z12(log2U=log2U,seed=seed,lf=lf,lg=lg,nf=nf,ng=ng,excess=excess,s_sm=s_sm,sbf=348.0,sbg=348.0,planted_kernel=(c_true,j_piv,seed*7919+n*31+m+101));w_all=fres["w_all"];rec_order=fres["rec_order"];rec_ix={c:k for k,c in enumerate(rec_order)};lc=fres["live_col_set"];lc_ix={c:j for j,c in enumerate(lc)};n_rec=len(rec_order);N=len(lc);D=N+s_sm;assert n_rec>0 and N>=12;live_all=fres["live_rows_full"];R_all=len(live_all);e_cb=R_all-D;assert e_cb>=0;R_cb=[[g.randrange(1,min(Q,1<<60))for _ in range(e_cb)]for _ in range(D)];lr=live_all;rec_comp=[]
 for k,(piv_c,piv_u,entries,sm_v)in enumerate(fres["recorded_pivots"]):
  assert rec_ix[piv_c]==k;neg_inv=(-pow(z12_eval_mod(piv_u,chi,Q),-1,Q))%Q;rt,lt=[],[]
  for cc,vv in entries:
   vq=z12_eval_mod(vv,chi,Q)
   if not vq:continue
   if cc in rec_ix:assert rec_ix[cc]<k;rt.append((rec_ix[cc],vq))
   else:lt.append((lc_ix[cc],vq))
  rec_comp.append((neg_inv,rt,lt,list(sm_v)))
 live_comp=[]
 for entries,sm_v in lr:
  rt,lt=[],[]
  for cc,vv in entries:
   vq=z12_eval_mod(vv,chi,Q)
   if not vq:continue
   if cc in rec_ix:rt.append((rec_ix[cc],vq))
   else:lt.append((lc_ix[cc],vq))
  live_comp.append((rt,lt,list(sm_v)))
 def op(x_live,x_sm=None):
  vr=[0]*n_rec
  for k,(neg_inv,rt,lt,sm_v)in enumerate(rec_comp):
   acc=sum(vq*vr[rk]for rk,vq in rt)+sum(vq*x_live[j]for j,vq in lt)
   if x_sm is not None:acc+=sum(sm_v[s]*x_sm[s]for s in range(s_sm))
   vr[k]=(neg_inv*(acc%Q))%Q
  raw_out=[0]*R_all
  for i,(rt,lt,sm_v)in enumerate(live_comp):
   acc=sum(vq*vr[rk]for rk,vq in rt)+sum(vq*x_live[j]for j,vq in lt)
   if x_sm is not None:acc+=sum(sm_v[s]*x_sm[s]for s in range(s_sm))
   raw_out[i]=acc%Q
  if e_cb==0:return raw_out
  return[(raw_out[i]+sum(R_cb[i][t]*raw_out[D+t]for t in range(e_cb)))%Q for i in range(D)]
 Mc=[op([1 if j==k else 0 for j in range(N)])for k in range(N)];z0=[0]*N;w_true=[w_all[c]for c in lc];S=[op(z0,[1 if t==s else 0 for t in range(s_sm)])for s in range(s_sm)];A=[[Mc[k][i]for k in range(N)]+[S[t][i]for t in range(s_sm)]for i in range(D)];P_rr=[[0]*n_rec for _ in range(n_rec)];P_rl=[[0]*N for _ in range(n_rec)];P_rs=[[0]*s_sm for _ in range(n_rec)]
 for k,(piv_c,piv_u,entries,sm_v)in enumerate(fres["recorded_pivots"]):
  P_rr[k][k]=z12_eval_mod(piv_u,chi,Q)
  for cc,vv in entries:
   vq=z12_eval_mod(vv,chi,Q)
   if cc in rec_ix:P_rr[k][rec_ix[cc]]=(P_rr[k][rec_ix[cc]]+vq)%Q
   else:P_rl[k][lc_ix[cc]]=(P_rl[k][lc_ix[cc]]+vq)%Q
  for s in range(s_sm):P_rs[k][s]=sm_v[s]%Q
 R_lr=[[0]*n_rec for _ in range(R_all)];R_ll=[[0]*N for _ in range(R_all)];R_ls=[[0]*s_sm for _ in range(R_all)]
 for i,(entries,sm_v)in enumerate(lr):
  for cc,vv in entries:
   vq=z12_eval_mod(vv,chi,Q)
   if cc in rec_ix:R_lr[i][rec_ix[cc]]=(R_lr[i][rec_ix[cc]]+vq)%Q
   else:R_ll[i][lc_ix[cc]]=(R_ll[i][lc_ix[cc]]+vq)%Q
  for s in range(s_sm):R_ls[i][s]=sm_v[s]%Q
 X_rl=[[0]*N for _ in range(n_rec)];X_rs=[[0]*s_sm for _ in range(n_rec)]
 for k in range(n_rec):
  inv_d=pow(P_rr[k][k],-1,Q)
  for j in range(N):X_rl[k][j]=((P_rl[k][j]-sum(P_rr[k][t]*X_rl[t][j]for t in range(k)))*inv_d)%Q
  for s in range(s_sm):X_rs[k][s]=((P_rs[k][s]-sum(P_rr[k][t]*X_rs[t][s]for t in range(k)))*inv_d)%Q
 M_rect=[[(R_ll[i][j]-sum(R_lr[i][k]*X_rl[k][j]for k in range(n_rec)))%Q for j in range(N)]for i in range(R_all)];S_rect=[[(R_ls[i][s]-sum(R_lr[i][k]*X_rs[k][s]for k in range(n_rec)))%Q for s in range(s_sm)]for i in range(R_all)];M_schur=[[(M_rect[i][j]+sum(R_cb[i][t]*M_rect[D+t][j]for t in range(e_cb)))%Q for j in range(N)]for i in range(D)];S_schur=[[(S_rect[i][s]+sum(R_cb[i][t]*S_rect[D+t][s]for t in range(e_cb)))%Q for s in range(s_sm)]for i in range(D)];assert all(M_schur[i][k]==Mc[k][i]for i in range(D)for k in range(N));assert all(S_schur[i][t]==S[t][i]for i in range(D)for t in range(s_sm));vt=[g.randrange(Q)for _ in range(N)];assert op(vt)==[sum(M_schur[i][k]*vt[k]for k in range(N))%Q for i in range(D)];assert all((sum(Mc[k][i]*w_true[k]for k in range(N))+sum(S[t][i]*c_true[t]for t in range(s_sm)))%Q==0 for i in range(D));rM=_rank_rows(Mc,Q);rA=_rank_rows(A,Q);Bv=lambda x:op(x[:N]);d=-(-D//n)+1+-(-D//(128*n));e=-(-D//m)+1+-(-D//(128*m));Z_cols=[[g.randrange(Q)for _ in range(N)]for _ in range(n-s_sm)];Y=[S[t]for t in range(s_sm)]+[Bv(zc)for zc in Z_cols];K_rows=[];R_blocks=[Y];cur=[Bv(y)for y in Y]
 for _ in range(d):K_rows.extend(cur);R_blocks.append(cur);cur=[Bv(y)for y in cur]
 rC=_rank_rows(K_rows,Q)
 def Xof(onepad):
  idx=list(range(N));g.shuffle(idx);blk=[[]for _ in range(m)]
  for j,c in enumerate(idx):blk[j%m].append(c)
  for t in range(s_sm):blk[0 if onepad else t%m].append(N+t)
  return[[(g.randrange(Q)if c in set(b)else 0)for c in range(D)]for b in blk]
 def build_Oe(X):
  Ok=[];Xi=[r[:]for r in X]
  for _ in range(e):Ok.extend(Xi);Xi=[[sum(r[i]*A[i][k]for i in range(D))%Q if k<N else 0 for k in range(D)]for r in Xi]
  return Ok
 X_good=Xof(False);Oe_good=build_Oe(X_good);rO=_rank_rows([[sum(r[i]*A[i][k]for i in range(D))%Q for k in range(D)]for r in Oe_good],Q);Oe_bad=build_Oe(Xof(True));rN=_rank_rows([[sum(r[i]*A[i][k]for i in range(D))%Q for k in range(D)]for r in Oe_bad],Q);R_cols=[col for blk in R_blocks for col in blk];n_hcols=len(R_cols);H_rows=[[sum(r[i]*R_cols[c][i]for i in range(D))%Q for c in range(n_hcols)]for r in Oe_good];rH,ker_basis=_right_nullspace(H_rows,n_hcols,Q);f_sel=next((fv for fv in ker_basis if any(fv[:s_sm])),None);kernel_eq_zero=False;recovered_true_kernel=False
 if f_sel is not None:
  c_rec=f_sel[:s_sm];e_rec=f_sel[s_sm:n];acc=[0]*D
  for i in range(d,0,-1):
   fi=f_sel[i*n:(i+1)*n];yi=[sum(Y[t][r]*fi[t]for t in range(n))%Q for r in range(D)]
   if i<d:ba=Bv(acc);acc=[(ba[r]+yi[r])%Q for r in range(D)]
   else:acc=yi
  w_rec=[(acc[j]+sum(Z_cols[t][j]*e_rec[t]for t in range(n-s_sm)))%Q for j in range(N)];Mw_rec=op(w_rec);res_vec=[(Mw_rec[i]+sum(S[t][i]*c_rec[t]for t in range(s_sm)))%Q for i in range(D)];kernel_eq_zero=all(x==0 for x in res_vec);nz_s=next(t for t in range(s_sm)if c_true[t]!=0);lam=(c_rec[nz_s]*pow(c_true[nz_s],-1,Q))%Q
  if lam!=0:ok_c=all(c_rec[t]==(lam*c_true[t])%Q for t in range(s_sm));ok_w=all(w_rec[j]==(lam*w_true[j])%Q for j in range(N));recovered_true_kernel=ok_c and ok_w
 L_pm=e+d;seq0=[];cur_b=Y
 for _ in range(L_pm):seq0.append([[sum(X_good[ri][k]*cur_b[bi][k]for k in range(D))%Q for bi in range(n)]for ri in range(m)]);cur_b=[Bv(col)for col in cur_b]
 Y_rows=[[Y[bi][ri]for bi in range(n)]for ri in range(D)];Z_rows=[[Z_cols[t][j]for t in range(n-s_sm)]for j in range(N)]
 def _Av_op(v):mw=op(v[:N]);return[(mw[i]+sum(S[t][i]*v[N+t]for t in range(s_sm)))%Q for i in range(D)]
 pm_prod=pm_basis_verify(Bv,_Av_op,seq0,Y_rows,Z_rows,Q,e,d+1,s_sm,w_true+c_true);backsub_2core_exact=False;n_cols_2core=fres["n_cols_2core"];n_merge=fres["n_merge"];n_rec_unit=0;n_repurge_backsub=0;n_rec_cycle=0;cols_lost=n_cols_2core;unrec_frac=1.0;occ_unrec_frac=1.0;n_2core_rels_checked=0;all_2core_rels_zero=False;recovered_match_true=False
 if kernel_eq_zero and recovered_true_kernel:
  vlog={c:w_rec[j]for j,c in enumerate(lc)}
  for piv_c,piv_u,entries,sm_v in fres["recorded_pivots"]:inv_u=pow(z12_eval_mod(piv_u,chi,Q),-1,Q);acc=sum(z12_eval_mod(vv,chi,Q)*vlog[cc]for cc,vv in entries)+sum(sm_v[s]*c_rec[s]for s in range(s_sm));vlog[piv_c]=(-inv_u*(acc%Q))%Q;assert(z12_eval_mod(piv_u,chi,Q)*vlog[piv_c]+acc)%Q==0
  for piv_c,entries,sm_v in reversed(fres["merge_stack"]):
   if piv_c in vlog:continue
   if all(cc==piv_c or cc in vlog for cc,_ in entries):
    piv_q=0;acc=sum(sm_v[s]*c_rec[s]for s in range(s_sm))
    for cc,vv in entries:
     vq=z12_eval_mod(vv,chi,Q)
     if cc==piv_c:piv_q=vq
     else:acc+=vq*vlog[cc]
    if piv_q:vlog[piv_c]=(-pow(piv_q,-1,Q)*(acc%Q))%Q;assert(piv_q*vlog[piv_c]+acc)%Q==0
  n_repurge_backsub=0
  for piv_c,entries,sm_v in reversed(fres["repurge_stack"]):
   if piv_c in vlog:continue
   if all(cc==piv_c or cc in vlog for cc,_ in entries):
    piv_q=0;acc=sum(sm_v[s]*c_rec[s]for s in range(s_sm))
    for cc,vv in entries:
     vq=z12_eval_mod(vv,chi,Q)
     if cc==piv_c:piv_q=vq
     else:acc+=vq*vlog[cc]
    if piv_q:vlog[piv_c]=(-pow(piv_q,-1,Q)*(acc%Q))%Q;assert(piv_q*vlog[piv_c]+acc)%Q==0;n_repurge_backsub+=1
  rows_2core=fres["rows_2core"]
  while True:
   _prog_u=False
   for ents,sm_v in rows_2core:
    unk=[cc for cc,_ in ents if cc not in vlog]
    if len(unk)==1:
     uc=unk[0];pq=0;acc=sum(sm_v[s]*c_rec[s]for s in range(s_sm))
     for cc,vv in ents:
      vq=z12_eval_mod(vv,chi,Q)
      if cc==uc:pq=vq
      else:acc+=vq*vlog[cc]
     if pq:vlog[uc]=(-pow(pq,-1,Q)*(acc%Q))%Q;n_rec_unit+=1;_prog_u=True
   if not _prog_u:break
  rem_cols=sorted(fres["cols_2core"]-set(vlog));rem_set=set(rem_cols);tot_occ=sum(len(ents)for ents,_ in rows_2core);unrec_occ=sum(1 for ents,_ in rows_2core for cc,_ in ents if cc in rem_set);occ_unrec_frac=unrec_occ/max(1,tot_occ);n_2core_rels_checked=0;all_2core_rels_zero=True
  for ents,sm_v in rows_2core:
   if all(cc in vlog for cc,_ in ents):
    tot=(sum(z12_eval_mod(vv,chi,Q)*vlog[cc]for cc,vv in ents)+sum(sm_v[s]*c_rec[s]for s in range(s_sm)))%Q
    if tot!=0:all_2core_rels_zero=False;break
    n_2core_rels_checked+=1
  recovered_match_true=all(vlog[c]==(lam*w_all[c])%Q for c in vlog);cols_lost=len(rem_cols);unrec_frac=cols_lost/max(1,n_cols_2core);n_purge_backsub=0;purge_backsub_errors=0
  for piv_c,entries,sm_v in reversed(fres["purge_stack"]):
   if piv_c in vlog:continue
   if all(cc==piv_c or cc in vlog for cc,_ in entries):
    piv_q=0;acc=sum(sm_v[s]*c_rec[s]for s in range(s_sm))
    for cc,vv in entries:
     vq=z12_eval_mod(vv,chi,Q)
     if cc==piv_c:piv_q=vq
     else:acc+=vq*vlog[cc]
    if piv_q:
     vc=(-pow(piv_q,-1,Q)*(acc%Q))%Q;vlog[piv_c]=vc;n_purge_backsub+=1
     if vc!=(lam*w_all[piv_c])%Q or(piv_q*vc+acc)%Q!=0:purge_backsub_errors+=1
  backsub_2core_exact=(all_2core_rels_zero and recovered_match_true and fres["post_peel_cols_lost"]==0 and fres["post_merge_cols_lost"]==0 and fres["repurge_backsub_errors"]==0 and n_repurge_backsub==fres["repurge_stack_len"]and n_rec_unit==0 and cols_lost==0 and n_2core_rels_checked==len(rows_2core)and purge_backsub_errors==0 and n_purge_backsub>0)
 ok=(rM==N and rA==D-1 and rC==N and rO==D-1 and rH==D-1 and rN<D-1 and kernel_eq_zero and recovered_true_kernel and backsub_2core_exact and pm_prod["pm_basis_matches_true_ker"])
 return dict(checks_ok=ok,source="unscreened_1d_kernel_filtsim_z12_recorded_product",log2U=log2U,seed=seed,lf=lf,lg=lg,excess=excess,final_surplus=len(live_all)-N,c0_zero_test=(c_true[0]==0),n_cols_2core=n_cols_2core,n_merge_backsub=n_merge,repurge_stack_len=fres["repurge_stack_len"],n_repurge_backsub=n_repurge_backsub,purge_stack_len=fres["purge_stack_len"],n_purge_backsub=n_purge_backsub,purge_backsub_errors=purge_backsub_errors,post_peel_cols_lost=fres["post_peel_cols_lost"],post_merge_cols_lost=fres["post_merge_cols_lost"],repurge_backsub_errors=fres["repurge_backsub_errors"],n_reconstruct_unit=n_rec_unit,cols_unrecovered_tri=cols_lost,unrecovered_frac=round(unrec_frac,6),occ_unrecovered_frac=round(occ_unrec_frac,6),n_2core_rels_verified_zero=n_2core_rels_checked,all_2core_rels_zero=all_2core_rels_zero,recovered_cols_match_true=recovered_match_true,backsub_2core_exact=backsub_2core_exact,filt_N_sw=fres["N_sw"],filt_N_l=fres["N_l"],filt_N_rec=n_rec,l_rec_strict_lower_tri=True,prod_eq_schur=True,cb_square_reduction=True,dropped_rows=0,cb_spare_rows=e_cb,N=N,D=D,s_sm=s_sm,m=m,n=n,d=d,e=e,rank_M=rM,rank_A=rA,rank_Cd=rC,rank_OeA=rO,rank_H=rH,control_one_block=rN,kernel_eq_zero=kernel_eq_zero,recovered_true_kernel=recovered_true_kernel,**pm_prod)
def _padd(a,b,p):
 n=max(len(a),len(b));o=[0]*n
 for i,v in enumerate(a):o[i]=v
 for i,v in enumerate(b):o[i]=(o[i]+v)%p
 while o and o[-1]==0:o.pop()
 return o
def _pmul(a,b,p,cap=None):
 if not a or not b:return[]
 la,lb=len(a),len(b);n=la+lb-1 if cap is None else min(la+lb-1,cap);o=[0]*n
 for i,ai in enumerate(a):
  if ai:
   for j in range(min(lb,n-i)):o[i+j]=(o[i+j]+ai*b[j])%p
 while o and o[-1]==0:o.pop()
 return o
def _pmat_mul(A,B,p,cap=None):
 r,k,c=len(A),len(A[0]),len(B[0]);C=[[[]for _ in range(c)]for _ in range(r)]
 for i in range(r):
  for t in range(k):
   ait=A[i][t]
   if not ait:continue
   bt=B[t]
   for j in range(c):
    if bt[j]:C[i][j]=_padd(C[i][j],_pmul(ait,bt[j],p,cap),p)
 return C
def _mbasis1(F0,s,p):
 m,t=len(F0),len(F0[0]);order=sorted(range(t),key=lambda j:(s[j],j));pivs={};Pcols=[[0]*t for _ in range(t)];dinc=[0]*t
 for cj in order:
  vec=[F0[r][cj]%p for r in range(m)];pc=[0]*t;pc[cj]=1
  for r in range(m):
   v=vec[r]
   if not v:continue
   if r in pivs:
    pv,pp=pivs[r]
    for rr in range(r,m):
     if pv[rr]:vec[rr]=(vec[rr]-v*pv[rr])%p
    for cc in range(t):
     if pp[cc]:pc[cc]=(pc[cc]-v*pp[cc])%p
   else:inv=pow(v,-1,p);pivs[r]=([(x*inv)%p for x in vec],[(x*inv)%p for x in pc]);dinc[cj]=1;break
  Pcols[cj]=pc
 P=[[[]for _ in range(t)]for _ in range(t)]
 for j in range(t):
  for i in range(t):
   v=Pcols[j][i]
   if v:P[i][j]=[0,v]if dinc[j]else[v]
 return P,[s[j]+dinc[j]for j in range(t)]
def pm_basis(F,sigma,s,p):
 m,t=len(F),len(F[0])
 if sigma==1:return _mbasis1([[F[i][j][0]if F[i][j]else 0 for j in range(t)]for i in range(m)],s,p)
 s1=sigma//2;s2=sigma-s1;P1,sm=pm_basis([[F[i][j][:s1]for j in range(t)]for i in range(m)],s1,s,p);FP1=_pmat_mul(F,P1,p,cap=sigma);G=[[FP1[i][j][s1:sigma]for j in range(t)]for i in range(m)];P2,so=pm_basis(G,s2,sm,p);return _pmat_mul(P1,P2,p),so
def pm_basis_verify(Bv_fn,Av_fn,seq0,Y_rows,Z_rows,r,hr,hc,s_sm,v_ref):
 m=len(seq0[0]);n=len(seq0[0][0]);D=len(Y_rows);N=D-s_sm;L=hr+hc-1;assert n>s_sm and len(Z_rows)==N and len(Z_rows[0])==n-s_sm and len(seq0)>=L;S=seq0[:L];M=[[[]for _ in range(n+m)]for _ in range(m)]
 for i in range(m):
  for j in range(n):
   poly=[S[k][i][j]for k in range(L)]
   while poly and poly[-1]==0:poly.pop()
   M[i][j]=poly
  M[i][n+i]=[r-1]
 P_b,s_out=pm_basis(M,L,[0]*n+[1]*m,r)
 def _eval_horner(q_poly,h_deg):
  lead_v=[q_poly[bi][h_deg]if h_deg<len(q_poly[bi])else 0 for bi in range(n)];c_v=lead_v[:s_sm];e_v=lead_v[s_sm:n];acc=[0]*D
  for t in range(h_deg):qt=[q_poly[bi][t]if t<len(q_poly[bi])else 0 for bi in range(n)];yc=[sum(Y_rows[ri][bi]*qt[bi]for bi in range(n))%r for ri in range(D)];acc=[(a+y)%r for a,y in zip(Bv_fn(acc),yc)]
  w_v=[(acc[j]+sum(Z_rows[j][t]*e_v[t]for t in range(n-s_sm)))%r for j in range(N)];return w_v+c_v,lead_v
 v_pm=None;deg_used=None;horner_passes=0;cands_valid=[];ctrl_zero_ok=False
 for col in sorted(range(n+m),key=lambda j:s_out[j]):
  h=s_out[col]
  if h>hc-1:continue
  q=[P_b[i][col]for i in range(n)];lead=[q[bi][h]if h<len(q[bi])else 0 for bi in range(n)]
  if not any(lead):continue
  cands_valid.append((h,q,lead))
  if not any(lead[:s_sm]):z_cand,_=_eval_horner(q,h);assert all(x==0 for x in z_cand);ctrl_zero_ok=True;continue
  if v_pm is None:
   dg=max((len(poly)-1 for poly in q),default=-1);assert dg==h and any(lead[:s_sm]);horner_passes+=1;cand,_=_eval_horner(q,h)
   if any(cand)and all(x==0 for x in Av_fn(cand)):v_pm=cand;deg_used=dg
 if not ctrl_zero_ok:
  d_max=max(h for h,_,_ in cands_valid);sm_mat=[[lead[s]for _,_,lead in cands_valid]for s in range(s_sm)];_,ker_sm=_right_nullspace(sm_mat,len(cands_valid),r);assert ker_sm;alpha=ker_sm[0];q_ctrl=[[]for _ in range(n)]
  for coef,(h_u,q_u,_)in zip(alpha,cands_valid):
   if not coef:continue
   sh=d_max-h_u
   for bi in range(n):
    if q_u[bi]:shifted=[0]*sh+[(coef*x)%r for x in q_u[bi]];q_ctrl[bi]=_padd(q_ctrl[bi],shifted,r)
  z_cand,z_lead=_eval_horner(q_ctrl,d_max);assert(not any(z_lead[:s_sm]))and any(z_lead[s_sm:n])and all(x==0 for x in z_cand);ctrl_zero_ok=True
 assert v_pm is not None and horner_passes==1 and ctrl_zero_ok;idx0=next(i for i,x in enumerate(v_ref)if x);ratio=(v_pm[idx0]*pow(v_ref[idx0],-1,r))%r;assert ratio!=0 and all((v_ref[i]*ratio)%r==v_pm[i]for i in range(D));return dict(pm_basis_order=L,pm_basis_cols=n+m,pm_basis_n=n,pm_basis_s_sm=s_sm,pm_basis_deg=deg_used,pm_basis_lead_nonzero=True,pm_basis_lead_sm_nonzero=True,pm_basis_zero_sm_ctrl_zero_vec=ctrl_zero_ok,pm_basis_horner_passes=horner_passes,pm_basis_matches_true_ker=True)
def unplanted_two_sided_bw_check():
 import math,random;p,r,m=467,233,381;f_c,g_c=[1,1,-5,0,1],[-10,-1,1];assert sum(ci*pow(m,i,p)for i,ci in enumerate(f_c))%p==0;assert sum(ci*pow(m,i,p)for i,ci in enumerate(g_c))%p==0;eps_f,eps_g,r2=r-1,r*r-1,r*r
 def peval(c,x,mod):
  s=0
  for ci in reversed(c):s=(s*x+ci)%mod
  return s
 def pmul(a,b,mod_p,q):
  d=len(mod_p)-1;out=[0]*(len(a)+len(b)-1)
  for i,ai in enumerate(a):
   if ai:
    for j,bj in enumerate(b):out[i+j]=(out[i+j]+ai*bj)%q
  for k in range(len(out)-1,d-1,-1):
   ck=out[k]
   if ck:
    for j in range(d):out[k-d+j]=(out[k-d+j]-ck*mod_p[j])%q
  return out[:d]
 def ppow(base,exp,mod_p,q):
  d=len(mod_p)-1;res=[1]+[0]*(d-1);b=[x%q for x in base]+[0]*(d-len(base));e=exp
  while e:
   if e&1:res=pmul(res,b,mod_p,q)
   e>>=1
   if e:b=pmul(b,b,mod_p,q)
  return res
 primes=[q for q in range(2,115)if all(q%d for d in range(2,int(q**0.5)+1))]
 def unram(c,q):
  for rt in range(q):
   if peval(c,rt,q)==0:
    if sum(i*c[i]*pow(rt,i-1,q)for i in range(1,len(c)))%q==0:return False
  return True
 fb_f,fb_g={},{}
 for q in primes:
  if unram(f_c,q):
   for rt in range(q):
    if peval(f_c,rt,q)==0:fb_f[(q,rt)]=len(fb_f)
  if unram(g_c,q):
   for rt in range(q):
    if peval(g_c,rt,q)==0:fb_g[(q,rt)]=len(fb_g)
 pf_act=sorted({q for(q,_)in fb_f});pg_act=sorted({q for(q,_)in fb_g})
 def sfac(val,plist):
  n=abs(val)
  if n==0:return None
  fac={}
  for q in plist:
   if n%q==0:
    e=0
    while n%q==0:n//=q;e+=1
    fac[q]=e
    if n==1:return fac
  return fac if n==1 else None
 rels=[]
 for b in range(1,55):
  for a in range(-450,451):
   if a==0 or math.gcd(abs(a),b)!=1 or(a-b*m)%p==0:continue
   fg=sfac(a*a-a*b-10*b*b,pg_act)
   if fg is None:continue
   ff=sfac(a**4-5*a*a*b*b+a*b**3+b**4,pf_act)
   if ff is None:continue
   vf={fb_f[(q,(a*pow(b,-1,q))%q)]:e for q,e in ff.items()};vg={fb_g[(q,(a*pow(b,-1,q))%q)]:e for q,e in fg.items()};rels.append((a,b,vf,vg))
 nf_cnt=len(fb_f);cur=list(range(len(rels)))
 while True:
  ccnt={}
  for ri in cur:
   for k in rels[ri][2]:ccnt[k]=ccnt.get(k,0)+1
   for k in rels[ri][3]:ccnt[nf_cnt+k]=ccnt.get(nf_cnt+k,0)+1
  nxt=[ri for ri in cur if all(ccnt[k]>=2 for k in rels[ri][2])and all(ccnt[nf_cnt+k]>=2 for k in rels[ri][3])]
  if len(nxt)==len(cur):break
  cur=nxt
 used=sorted({k for ri in cur for k in rels[ri][2]}|{nf_cnt+k for ri in cur for k in rels[ri][3]});cmap={c:i for i,c in enumerate(used)};N_2core=len(used)
 def smap(a,b,mod_p,eps):el=ppow([a%r2,(-b)%r2],eps,mod_p,r2);assert el[0]%r==1 and all(x%r==0 for x in el[1:]);return[((el[0]-1)//r)%r]+[(x//r)%r for x in el[1:]]
 rows_M,rows_S=[],[]
 for ri in cur:
  a,b,vf,vg=rels[ri];row=[0]*N_2core
  for k,e in vf.items():row[cmap[k]]=e%r
  for k,e in vg.items():row[cmap[nf_cnt+k]]=(-e)%r
  rows_M.append(row);rows_S.append(smap(a,b,f_c,eps_f)[1:4]+smap(a,b,g_c,eps_g)[1:2])
 m_rows=[row[:]for row in rows_M];s_rows=[row[:]for row in rows_S];alive_r=[True]*len(cur);alive_c=[True]*N_2core;merge_stack=[]
 while True:
  piv_c=next((c for c in range(N_2core)if alive_c[c]and sum(1 for i in range(len(cur))if alive_r[i]and m_rows[i][c]!=0)==2),-1)
  if piv_c<0:break
  r_pair=[i for i in range(len(cur))if alive_r[i]and m_rows[i][piv_c]!=0];rp,ro=r_pair[0],r_pair[1];merge_stack.append((piv_c,m_rows[rp][:],s_rows[rp][:]));fac=(m_rows[ro][piv_c]*pow(m_rows[rp][piv_c],-1,r))%r;m_rows[ro]=[(m_rows[ro][j]-fac*m_rows[rp][j])%r for j in range(N_2core)];s_rows[ro]=[(s_rows[ro][j]-fac*s_rows[rp][j])%r for j in range(4)];alive_r[rp]=False;alive_c[piv_c]=False
 core_cols=[c for c in range(N_2core)if alive_c[c]];N,D=len(core_cols),len(core_cols)+4;active=[i for i in range(len(cur))if alive_r[i]];cc={c:sum(1 for i in active if m_rows[i][c]!=0)for c in core_cols}
 while len(active)>D:
  cands=[i for i in active if all(cc[c]>=3 for c in core_cols if m_rows[i][c]!=0)]or[i for i in active if all(cc[c]>=2 for c in core_cols if m_rows[i][c]!=0)];drop=max(cands,key=lambda i:(sum(1 for c in core_cols if m_rows[i][c]!=0),i));active.remove(drop)
  for c in core_cols:
   if m_rows[drop][c]!=0:cc[c]-=1
 def rref_null(mat):
  mr=[row[:]for row in mat];R,C=len(mr),len(mr[0]);pivs,rk=[],0
  for c in range(C):
   piv=next((i for i in range(rk,R)if mr[i][c]%r!=0),-1)
   if piv<0:continue
   mr[rk],mr[piv]=mr[piv],mr[rk];inv=pow(mr[rk][c],-1,r);rr=mr[rk]
   for j in range(c,C):rr[j]=(rr[j]*inv)%r
   for i in range(R):
    if i!=rk and mr[i][c]:
     fv=mr[i][c];ri_r=mr[i]
     for j in range(c,C):ri_r[j]=(ri_r[j]-fv*rr[j])%r
   pivs.append(c);rk+=1
  pset=set(pivs);vecs=[]
  for fc in[c for c in range(C)if c not in pset]:
   v=[0]*C;v[fc]=1
   for ri_i,pc in enumerate(pivs):v[pc]=(-mr[ri_i][fc])%r
   vecs.append(v)
  return rk,vecs
 M_sq=[[m_rows[i][c]for c in core_cols]for i in active];S_sq=[s_rows[i][:]for i in active];A_sq=[M_sq[i]+S_sq[i]for i in range(D)];rk_M,_=rref_null(M_sq);rk_A,ker_A=rref_null(A_sq);rk_3sm,ker_3sm=rref_null([M_sq[i]+S_sq[i][:3]for i in range(D)]);assert rk_M==N and rk_A==D-1 and len(ker_A)==1 and len(ker_3sm)==0
 def mmul(P,Q):
  R,K,C=len(P),len(P[0]),len(Q[0]);out=[[0]*C for _ in range(R)]
  for i in range(R):
   Pi,oi=P[i],out[i]
   for k in range(K):
    v=Pi[k]
    if v:
     Qk=Q[k]
     for j in range(C):oi[j]=(oi[j]+v*Qk[j])%r
  return out
 def mvec(P,v):return[sum(P[i][j]*v[j]for j in range(len(v)))%r for i in range(len(P))]
 rng=random.Random(20261119);s_sm=4;m_bw=4;n_bw=8;B_sq=[M_sq[i]+[0]*s_sm for i in range(D)];idx_c=list(range(N));rng.shuffle(idx_c);blk_c=[[]for _ in range(m_bw)]
 for j,c in enumerate(idx_c):blk_c[j%m_bw].append(c)
 for t in range(s_sm):blk_c[t%m_bw].append(N+t)
 X_good=[[rng.randrange(1,r)if c in set(b)else 0 for c in range(D)]for b in blk_c];Z_mat=[[rng.randrange(1,r)for _ in range(n_bw-s_sm)]for _ in range(N)];Y_st=[S_sq[i]+mmul(M_sq,Z_mat)[i]for i in range(D)];hr=-(-D//m_bw)+1+-(-D//(128*m_bw));hc=-(-D//n_bw)+1+-(-D//(128*n_bw));BY,seq0=[row[:]for row in Y_st],[]
 for _ in range(hr+hc+2):seq0.append(mmul(X_good,BY));BY=mmul(B_sq,BY)
 H_rows=[[v for j in range(hc)for v in seq0[i+j][ri_b]]for i in range(hr)for ri_b in range(m_bw)];rk_H,ker_H=rref_null(H_rows);v_rec=None
 for f_vec in ker_H:
  if not any(f_vec[:s_sm]):continue
  c_rec=f_vec[:s_sm];e_rec=f_vec[s_sm:n_bw];acc=[0]*D
  for j in range(hc-1,0,-1):fj=f_vec[j*n_bw:(j+1)*n_bw];yc=[sum(Y_st[ri_i][bi]*fj[bi]for bi in range(n_bw))%r for ri_i in range(D)];acc=[(a_i+y_i)%r for a_i,y_i in zip(mvec(B_sq,acc),yc)]
  w_r=[(acc[j]+sum(Z_mat[j][t]*e_rec[t]for t in range(n_bw-s_sm)))%r for j in range(N)];cand=w_r+c_rec
  if any(cand)and all(x==0 for x in mvec(A_sq,cand)):v_rec=cand;break
 assert v_rec is not None;O_rows,cX=[],[row[:]for row in X_good]
 for _ in range(hr):O_rows.extend(cX);cX=mmul(cX,B_sq)
 rk_OA,_=rref_null(mmul(O_rows,A_sq));C_cols,cY=[],mmul(B_sq,Y_st)
 for _ in range(hc-1):
  for bi in range(n_bw):C_cols.append([cY[ri_i][bi]for ri_i in range(D)])
  cY=mmul(B_sq,cY)
 rk_Cd,_=rref_null(C_cols);X_bad=[[((k+1)*X_good[0][j])%r for j in range(D)]for k in range(m_bw)];O_bad,cXb=[],[row[:]for row in X_bad]
 for _ in range(hr):O_bad.extend(cXb);cXb=mmul(cXb,B_sq)
 rk_OA_bad,_=rref_null(mmul(O_bad,A_sq));vlog_full={c:v_rec[j]for j,c in enumerate(core_cols)};sm_rec=v_rec[N:]
 for piv_c,pm,ps in reversed(merge_stack):acc=(sum(pm[j]*vlog_full[j]for j in range(N_2core)if j!=piv_c and pm[j]!=0)+sum(ps[s]*sm_rec[s]for s in range(4)))%r;vlog_full[piv_c]=(-acc*pow(pm[piv_c],-1,r))%r
 while True:
  prog=False
  for idx in range(len(cur)):
   unk=[j for j in range(N_2core)if rows_M[idx][j]!=0 and j not in vlog_full]
   if len(unk)==1:cn=unk[0];acc=(sum(rows_M[idx][j]*vlog_full[j]for j in range(N_2core)if j!=cn and rows_M[idx][j]!=0)+sum(rows_S[idx][s]*sm_rec[s]for s in range(4)))%r;vlog_full[cn]=(-acc*pow(rows_M[idx][cn],-1,r))%r;prog=True
  if not prog:break
 assert len(vlog_full)==N_2core;gen=next(g for g in range(2,p)if pow(g,(p-1)//r,p)!=1 and pow(g,2,p)!=1);g_r,dlog,ag=pow(gen,(p-1)//r,p),{},1
 for e in range(r):dlog[ag]=e;ag=(ag*g_r)%p
 ratios=set()
 for idx,ri in enumerate(cur):
  a,b,vf,vg=rels[ri];lhs=(sum(e*vlog_full[cmap[k]]for k,e in vf.items())+sum(rows_S[idx][j]*sm_rec[j]for j in range(3)))%r;rhs=(sum(e*vlog_full[cmap[nf_cnt+k]]for k,e in vg.items())-rows_S[idx][3]*sm_rec[3])%r;assert lhs==rhs;dl=dlog[pow((a-b*m)%p,(p-1)//r,p)]
  if dl!=0:ratios.add((lhs*pow(dl,-1,r))%r)
 pm_res=pm_basis_verify(lambda v:mvec(B_sq,v),lambda v:mvec(A_sq,v),seq0,Y_st,Z_mat,r,hr,hc,s_sm,v_rec);assert rk_H==D-1 and rk_OA==D-1 and rk_Cd==N and rk_OA_bad<D-1 and len(ratios)==1;return dict(p=p,r=r,raw_rels=len(rels),purged_rels=len(cur),N_2core=N_2core,n_merged_cols=len(merge_stack),N=N,D=D,rank_M=rk_M,rank_A=rk_A,ker_dim_A=len(ker_A),ker_dim_3sm_ctrl=len(ker_3sm),rank_Cd=rk_Cd,rank_OeA=rk_OA,rank_H=rk_H,rank_OeA_1block_ctrl=rk_OA_bad,**pm_res,unplanted_2core_backsub_exact=True,horner_all_purged_rels_ok=True,distinct_Fp_dlp_ratios=len(ratios),checks_ok=True)

from filtsim_z12 import U12,U12_SET,U12_INV,z12_mul
_U12_MUL_P={u:{v:z12_mul(u,v)for v in U12}for u in U12}
_U12_NMUL_P={u:{v:(-m[0],-m[1],-m[2],-m[3])for v,m in d.items()}for u,d in _U12_MUL_P.items()}
def run_prod_filter_exact(rows_in,w_mid_in,extra_dense_cols,U,W_lim,texc=6,k_cap=2.20,batch_div=100,consume=False):
 import heapq as _hq;from filtsim_z12 import _vinfo
 rows=rows_in if consume else[dict(r)for r in rows_in];w_mid=w_mid_in if consume else list(w_mid_in);n_rows=len(rows);al=[True]*n_rows;deg=[0]*U;xsum=[0]*U
 for ri,rd in enumerate(rows):
  for c in rd:deg[c]+=1;xsum[c]^=ri
 q1=[c for c in range(U)if deg[c]==1]
 while q1:
  c=q1.pop()
  if deg[c]!=1:continue
  ri=xsum[c]
  if not al[ri]:continue
  al[ri]=False
  for cc in rows[ri]:
   d1=deg[cc]-1;deg[cc]=d1;xsum[cc]^=ri
   if d1==1:q1.append(cc)
  rows[ri]=None
 cols_2core=[c for c in range(U)if deg[c]>=2];n_2core=len(cols_2core);cr=[None]*U
 for c in cols_2core:cr[c]=set()
 for ri in range(n_rows):
  if al[ri]:
   for c in rows[ri]:cr[c].add(ri)
 del deg,xsum
 repurge=[];act=[ri for ri in range(n_rows)if al[ri]and(rows[ri]or(texc>=0 and w_mid[ri]))];n_al=len(act);ncols=n_2core;_U12S=U12_SET
 if texc>=0:
  par=list(range(n_rows));col_first=[-1]*U
  def uf_find(x):
   while par[x]!=x:par[x]=par[par[x]];x=par[x]
   return x
  def safe_peel_bfs(sq):
   nonlocal n_al,ncols
   qh=0
   while qh<len(sq):
    cc=sq[qh];qh+=1;scc=cr[cc]
    if len(scc)!=1:continue
    r2=next(iter(scc))
    if not al[r2]:continue
    rr2=rows[r2]
    if rr2.get(cc)not in _U12S:continue
    ok3=True
    for ccc in rr2:
     if ccc!=cc and len(cr[ccc])<2:ok3=False;break
    if not ok3:continue
    al[r2]=False;n_al-=1;repurge.append(cc)
    for ccc in rr2:
     s_ccc=cr[ccc];s_ccc.discard(r2);dl=len(s_ccc)
     if dl==0:ncols-=1
     elif dl==1:sq.append(ccc)
    rows[r2]=None
  while n_al-(ncols+extra_dense_cols)>texc:
   act=[i for i in act if al[i]]
   for i in act:par[i]=i
   touched=[]
   for i in act:
    for c in rows[i]:
     if len(cr[c])==2:
      cf=col_first[c]
      if cf<0:col_first[c]=i;touched.append(c)
      else:
       u0,v0=uf_find(cf),uf_find(i)
       if u0!=v0:par[u0]=v0
   for c in touched:col_first[c]=-1
   comp_w={};comp_cnt={}
   for i in act:
    rri=rows[i];ok2=True
    for c in rri:
     if len(cr[c])<2:ok2=False;break
    if not ok2:continue
    rt=uf_find(i);comp_w[rt]=comp_w.get(rt,0.0)+(len(rri)+w_mid[i]);comp_cnt[rt]=comp_cnt.get(rt,0)+1
   if not comp_w:break
   if k_cap>0.0:
    for rt in comp_w:cnt=float(comp_cnt[rt]);comp_w[rt]=(comp_w[rt]/cnt)*(cnt if cnt<k_cap else k_cap)
   comps=sorted(comp_w.items(),key=lambda kv:(-kv[1],kv[0]));need=n_al-(ncols+extra_dense_cols)-texc;nb=max(1,min(need//2+1,max(1,len(comps)//batch_div)));kill={rt for rt,_ in comps[:nb]};dropped_any=False
   for i in act:
    if not al[i]or uf_find(i)not in kill:continue
    rri=rows[i];ok2=True
    for c in rri:
     if len(cr[c])<2:ok2=False;break
    if not ok2:continue
    al[i]=False;n_al-=1;dropped_any=True;sq=[]
    for cc in rri:
     s_cc=cr[cc];s_cc.discard(i)
     if len(s_cc)==1:sq.append(cc)
    rows[i]=None;safe_peel_bfs(sq)
    if n_al-(ncols+extra_dense_cols)<=texc:break
   if not dropped_any:
    for i in act:
     if not al[i]:continue
     rri=rows[i];ok2=True
     for c in rri:
      if len(cr[c])<2:ok2=False;break
     if not ok2:continue
     al[i]=False;n_al-=1;dropped_any=True;sq=[]
     for cc in rri:
      s_cc=cr[cc];s_cc.discard(i)
      if len(s_cc)==1:sq.append(cc)
     rows[i]=None;safe_peel_bfs(sq)
     if n_al-(ncols+extra_dense_cols)<=texc:break
    if not dropped_any:break
 def col_key(c):
  crc=cr[c];wgt=len(crc)
  if wgt==1:return-2.0
  if wgt==2:
   it=iter(crc);r0=next(it);r1=next(it);s=len(rows[r0])+w_mid[r0]+len(rows[r1])+w_mid[r1]
   return(-1.0+1e-4*s)if s<=256 else float(s)
  best=1e18
  for ri in crc:
   rri=rows[ri]
   if rri[c]in _U12S:
    w=len(rri)+w_mid[ri]
    if w<best:best=w
  return float(wgt-2)*best
 pq=[(col_key(c),c)for c in cols_2core if 1<=len(cr[c])<=12];_hq.heapify(pq);_hp=_hq.heappop;_hpu=_hq.heappush;_U12I=U12_INV;_u12m=_U12_MUL_P;_u12nm=_U12_NMUL_P;merged=[];tot_w=sum(len(rows[ri])+w_mid[ri]for ri in range(n_rows)if al[ri]);nrows_cur=sum(1 for x in al if x)
 while pq and(tot_w/max(1,nrows_cur))<W_lim:
  ik,c=_hp(pq);crc=cr[c];d=len(crc)
  if d==0 or d>12:continue
  ck=col_key(c)
  if ck>ik+1e-9:_hpu(pq,(ck,c));continue
  if d==1:
   ri=next(iter(crc));rri=rows[ri]
   if al[ri]and rri.get(c)in _U12S:
    ok1=True
    for cc in rri:
     if cc!=c and len(cr[cc])<2:ok1=False;break
    if ok1:
     merged.append(c);al[ri]=False;nrows_cur-=1;tot_w-=(len(rri)+w_mid[ri])
     for cc in rri:
      s_cc=cr[cc];s_cc.discard(ri);dl=len(s_cc)
      if 1<=dl<=12:_hpu(pq,(col_key(cc),cc))
     rows[ri]=None
   continue
  piv=None;pw=10**9
  for ri in crc:
   rri=rows[ri]
   if rri[c]in _U12S:
    w=len(rri)+w_mid[ri]
    if w<pw or(w==pw and ri<piv):pw=w;piv=ri
  if piv is None:continue
  pr=rows[piv];invp=_U12I[pr[c]];p_wm=w_mid[piv];oth=[ri for ri in crc if ri!=piv];ok=True;up=[];_dc={cc:1 for cc in pr if cc!=c};i0,i1,i2,i3=invp;pr_oth=tuple((cc,bv)for cc,bv in pr.items()if cc!=c)
  for ri in oth:
   rri=rows[ri];rc_v=rri[c];um_row=_u12m.get(rc_v);rri_get=rri.get;chg=[];add_c=[];del_c=[];_ca=chg.append;_aa=add_c.append;_da=del_c.append
   if um_row is not None:
    fv=um_row[invp];f0,f1,f2,f3=fv;fm_get=_u12m[fv].get;nfm_get=_u12nm[fv].get
    for cc,bv in pr_oth:
     ov=rri_get(cc)
     if ov is None:
      nmv=nfm_get(bv)
      if nmv is not None:_ca((cc,nmv));_aa(cc);_dc[cc]-=1;continue
      b0,b1,b2,b3=bv;p4=f1*b3+f2*b2+f3*b1;p5=f2*b3+f3*b2;n0=-(f0*b0-p4-f3*b3);n1=-(f0*b1+f1*b0-p5);n2=-(f0*b2+f1*b1+f2*b0+p4);n3=-(f0*b3+f1*b2+f2*b1+f3*b0+p5)
      if n0>255 or n0<-255 or n1>255 or n1<-255 or n2>255 or n2<-255 or n3>255 or n3<-255:ok=False;break
      _ca((cc,(n0,n1,n2,n3)));_aa(cc);_dc[cc]-=1
     else:
      mv=fm_get(bv)
      if mv is not None:m0,m1,m2,m3=mv
      else:b0,b1,b2,b3=bv;p4=f1*b3+f2*b2+f3*b1;p5=f2*b3+f3*b2;m0=f0*b0-p4-f3*b3;m1=f0*b1+f1*b0-p5;m2=f0*b2+f1*b1+f2*b0+p4;m3=f0*b3+f1*b2+f2*b1+f3*b0+p5
      n0,n1,n2,n3=ov[0]-m0,ov[1]-m1,ov[2]-m2,ov[3]-m3
      if not(n0 or n1 or n2 or n3):_da(cc);_dc[cc]+=1
      elif n0>255 or n0<-255 or n1>255 or n1<-255 or n2>255 or n2<-255 or n3>255 or n3<-255:ok=False;break
      else:_ca((cc,(n0,n1,n2,n3)))
   else:
    a0,a1,a2,a3=rc_v;c4=a1*i3+a2*i2+a3*i1;c5=a2*i3+a3*i2;f0=a0*i0-c4-a3*i3;f1=a0*i1+a1*i0-c5;f2=a0*i2+a1*i1+a2*i0+c4;f3=a0*i3+a1*i2+a2*i1+a3*i0+c5
    for cc,bv in pr_oth:
     ov=rri_get(cc);b0,b1,b2,b3=bv;p4=f1*b3+f2*b2+f3*b1;p5=f2*b3+f3*b2;m0=f0*b0-p4-f3*b3;m1=f0*b1+f1*b0-p5;m2=f0*b2+f1*b1+f2*b0+p4;m3=f0*b3+f1*b2+f2*b1+f3*b0+p5
     if ov is None:n0,n1,n2,n3=-m0,-m1,-m2,-m3
     else:n0,n1,n2,n3=ov[0]-m0,ov[1]-m1,ov[2]-m2,ov[3]-m3
     if not(n0 or n1 or n2 or n3):
      if ov is not None:_da(cc);_dc[cc]+=1
     elif n0>255 or n0<-255 or n1>255 or n1<-255 or n2>255 or n2<-255 or n3>255 or n3<-255:ok=False;break
     else:
      _ca((cc,(n0,n1,n2,n3)))
      if ov is None:_aa(cc);_dc[cc]-=1
   if not ok:break
   nwm=min(extra_dense_cols,w_mid[ri]+p_wm)if(p_wm or w_mid[ri])else 0
   if len(rri)+len(add_c)-len(del_c)-1+nwm>4096:ok=False;break
   up.append((ri,chg,add_c,del_c,nwm))
  if ok:
   for cc,d1 in _dc.items():
    if d1>0 and len(cr[cc])<=d1:ok=False;break
  if not ok:continue
  merged.append(c);al[piv]=False;nrows_cur-=1;tot_w-=(len(pr)+p_wm);cr[c].clear();rows[piv]=None
  for cc,_ in pr_oth:cr[cc].discard(piv)
  for ri,chg,add_c,del_c,nwm in up:
   rri=rows[ri];del rri[c];tot_w+=(len(add_c)-len(del_c)-1)+(nwm-w_mid[ri]);w_mid[ri]=nwm
   if chg:rri.update(chg)
   for cc in del_c:del rri[cc];cr[cc].discard(ri)
   for cc in add_c:cr[cc].add(ri)
  for cc,_ in pr_oth:
   dc=len(cr[cc])
   if 1<=dc<=12:_hpu(pq,(col_key(cc),cc))
 live_c=[c for c in cols_2core if cr[c]];cr.clear();lost=n_2core-(len(live_c)+len(repurge)+len(merged));alive_idx=[ri for ri in range(n_rows)if al[ri]];N_sw=len(alive_idx);cmap={c:i for i,c in enumerate(live_c)};nl_sp=len(live_c);crs=[[]for _ in range(nl_sp)];rem_c=[0]*N_sw
 for a,ri in enumerate(alive_idx):
  cnt=0
  for c in rows[ri]:
   ci=cmap.get(c)
   if ci is not None:crs[ci].append(a);cnt+=1
  rem_c[a]=cnt
 cdeg=[len(crs[c])for c in range(nl_sp)];dc=[-1]*N_sw;col_done=[False]*nl_sp;peel_a=[];q1p=[];inv2=[0]*nl_sp
 for a in range(N_sw):
  if rem_c[a]==1:q1p.append(a)
  elif rem_c[a]==2:
   for c in rows[alive_idx[a]]:
    ci=cmap.get(c)
    if ci is not None:inv2[ci]+=3
 fheap=[(-(cdeg[c]+inv2[c]),c)for c in range(nl_sp)if cdeg[c]>0];_hq.heapify(fheap)
 def _dec_l(c0):
  for a2 in crs[c0]:
   if dc[a2]>=0:continue
   o=rem_c[a2];rem_c[a2]=o-1
   if o==2:
    q1p.append(a2)
    for c2 in rows[alive_idx[a2]]:
     ci=cmap.get(c2)
     if ci is not None and not col_done[ci]:inv2[ci]-=3
   elif o==3:
    for c2 in rows[alive_idx[a2]]:
     ci=cmap.get(c2)
     if ci is not None and not col_done[ci]:inv2[ci]+=3;_hpu(fheap,(-(cdeg[ci]+inv2[ci]),ci))
 def _pl_l():
  qh=0
  while qh<len(q1p):
   a=q1p[qh];qh+=1
   if dc[a]>=0 or rem_c[a]!=1:continue
   uc=-1;uv=None
   for c,vv in rows[alive_idx[a]].items():
    ci=cmap.get(c)
    if ci is not None and not col_done[ci]:uc=ci;uv=vv;break
   if uc<0 or uv not in _U12S:continue
   dc[a]=uc;col_done[uc]=True;peel_a.append(a);_dec_l(uc)
  q1p.clear()
 _pl_l()
 while fheap:
  k0,c=_hp(fheap)
  if col_done[c]or cdeg[c]<=0:continue
  sc=cdeg[c]+inv2[c]
  if-sc>k0:_hpu(fheap,(-sc,c));continue
  col_done[c]=True;_dec_l(c);_pl_l()
 nrec=len(peel_a);N_l_fvs=N_sw-nrec;tot_e=sum(len(rows[ri])for ri in alive_idx);unit_e=sum(1 for ri in alive_idx for v in rows[ri].values()if v in _U12S);et=eo=ec=0.0;_vc={};_vcg=_vc.get
 for ri in alive_idx:
  for v in rows[ri].values():
   t=_vcg(v)
   if t is None:
    lt=lo=lc=0.0
    for tv in _vinfo(v)[3]:
     if tv:
      av=-tv if tv<0 else tv;lt+=1.0
      if av==1:lo+=1.0
      lc+=(7.65*av)if av<=4 else 22.0
    t=(lt,lo,lc);_vc[v]=t
   et+=t[0];eo+=t[1];ec+=t[2]
 exp_u=eo/max(1.0,et);k5_ex=ec/max(1.0,et);k5_ub=exp_u*7.65+(1.0-exp_u)*22.0;tot_wm=sum(w_mid[ri]for ri in alive_idx);return dict(n_2core=n_2core,N_l_eff=len(live_c)+extra_dense_cols,N_l_fvs=N_l_fvs,N_l_sparse=len(live_c),N_sw_rows=N_sw,n_fvs_rec=nrec,N_sw_entries=tot_e+tot_wm,unit_frac_ring=round(unit_e/max(1,tot_e),4),exp_unit_hex6=round(exp_u,5),k5_exact=round(k5_ex,4),k5_ub=round(k5_ub,4),lost=lost,merged=len(merged),surp=N_sw-(len(live_c)+extra_dense_cols),)
def same_matrix_coupled_2d_np_live(log2U=16,seed=1,W_lim=200):
 from filtsim_z12 import run_filtsim_z12_ladder
 c2=run_filtsim_z12_ladder(log2U,seed,return_2core=True);rows_raw=c2["rows"];U_tot=c2["U"];wm_base=int(round(c2["w_mid"]));h_om=int(c2["h_omit"]);act=sorted({c for rd in rows_raw for c in rd});cm={c:i for i,c in enumerate(act)};Uc=len(act);M_full=[{cm[c]:v for c,v in rd.items()}for rd in rows_raw];deg0=[0]*Uc
 for rd in M_full:
  for c in rd:deg0[c]+=1
 s_degs=sorted(deg0);d_cut=s_degs[int(0.85*Uc)];is_mid=[1 if deg0[c]>=d_cut else 0 for c in range(Uc)];n_mid=sum(is_mid);M_prox=[];W_prox=[]
 for rd in M_full:
  dp={};wm=wm_base
  for c,v in rd.items():
   if is_mid[c]:wm+=1
   else:dp[c]=v
  M_prox.append(dp);W_prox.append(wm)
 rf=run_prod_filter_exact(M_full,[wm_base]*len(M_full),h_om,Uc,W_lim,texc=6,k_cap=2.20,batch_div=100,consume=True);rp=run_prod_filter_exact(M_prox,W_prox,h_om+n_mid,Uc,W_lim,texc=6,k_cap=2.20,batch_div=100,consume=True);assert rf["lost"]==0 and rp["lost"]==0 and rf["surp"]==6 and rp["surp"]==6;assert rf["N_l_eff"]<=rp["N_l_eff"]and rf["N_l_fvs"]<=rp["N_l_fvs"]and rf["N_sw_rows"]<=rp["N_sw_rows"]and rf["N_sw_entries"]<=rp["N_sw_entries"];return dict(generator="coupled_2d_np_row_rejection",log2U=log2U,seed=seed,U_tot=U_tot,n_2c_rows=len(rows_raw),n_2c_cols=Uc,mid_cols_omitted_in_proxy=n_mid,texc=6,k_cap=2.20,full_explicit=rf,proxy_same_matrix=rp,full_nl_le_proxy_nl=True,full_fvs_le_proxy_fvs=True,full_entries_over_proxy_entries=round(rf["N_sw_entries"]/max(1,rp["N_sw_entries"]),4))

def main():
 raw=sys.stdin.read().strip();req=json.loads(raw)if raw else{};log2U=int(req.get("log2U",13));seed=int(req.get("seed",2));m=int(req.get("m",12));n=int(req.get("n",8))
 if not(12<=log2U<=14 and 8<=m<=64 and 6<=n<=24):raise ValueError("log2U in [12,14], m in [8,64], n in [6,24]")
 res=run_hx_on_filtered_z12(log2U=log2U,seed=seed,m=m,n=n);print(json.dumps(res,separators=(",",":")))
 if not res["checks_ok"]:raise SystemExit(1)
if __name__=="__main__":main()
