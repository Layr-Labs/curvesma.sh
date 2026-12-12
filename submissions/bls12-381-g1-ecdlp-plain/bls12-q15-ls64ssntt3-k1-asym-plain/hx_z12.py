import json;import random;import sys;from pathlib import Path;HERE=Path(__file__).resolve().parent;ROOT=HERE/"files" if(HERE/"files").is_dir()else HERE
for _p in(str(ROOT),str(HERE)):
 if _p not in sys.path:sys.path.insert(0,_p)
import cm_models;from filtsim_z12 import CHI_HX,Q_HX,run_filtsim_z12,z12_eval_mod
def _rref(rows,q):
 R=[r[:]for r in rows if any(r)]
 if not R:return 0,[],[]
 nc=len(R[0]);nR=len(R);a=[];k=0
 for c in range(nc):
  p=-1
  for i in range(k,nR):
   if R[i][c]:p=i;break
  if p<0:continue
  R[k],R[p]=R[p],R[k];rk=R[k];iv=pow(rk[c],q-2,q);nz=[]
  for j in range(nc):
   v=rk[j]
   if v:nv=(v*iv)%q;rk[j]=nv;nz.append((j,nv))
  for i in range(nR):
   if i!=k:
    ri=R[i];f=ri[c]
    if f:
     for j,b in nz:ri[j]=(ri[j]-f*b)%q
  a.append(c);k+=1
 return k,a,R[:k]
def _rank_rows(rows,q):return _rref(rows,q)[0]
def _right_nullspace(rows,nc,q):
 rk,d,R=_rref(rows,q);b=set(d);a=[c for c in range(nc)if c not in b];e=[]
 for fc in a:
  v=[0]*nc;v[fc]=1
  for f,pc in enumerate(d):v[pc]=(-R[f][fc])%q
  e.append(v)
 return rk,e
def run_hx_on_filtered_z12(log2U=12,seed=1,m=12,n=8,s_sm=4,lf=72.00,lg=72.36,nf=540.7,ng=662.6,excess=0.605):
 Q,aD=Q_HX,CHI_HX;assert(pow(aD,4,Q)-pow(aD,2,Q)+1)%Q==0;g=random.Random(seed*7919+n*31+m)
 if seed%2==0:aB=[0,1]+[g.randrange(1,Q)for _ in range(s_sm-2)];ae=1
 else:aB=[1]+[g.randrange(1,Q)for _ in range(s_sm-1)];ae=0
 u=run_filtsim_z12(log2U=log2U,seed=seed,lf=lf,lg=lg,nf=nf,ng=ng,excess=excess,s_sm=s_sm,sbf=348.0,sbg=348.0,planted_kernel=(aB,ae,seed*7919+n*31+m+101));aJ=u["w_all"];K=u["rec_order"];z={c:k for k,c in enumerate(K)};lc=u["live_col_set"];M={c:j for j,c in enumerate(lc)};n_rec=len(K);N=len(lc);D=N+s_sm;assert n_rec>0 and N>=12;J=u["live_rows_full"];R_all=len(J);e_cb=R_all-D;assert e_cb>=0;R_cb=[[g.randrange(1,min(Q,1<<60))for _ in range(e_cb)]for _ in range(D)];lr=J;rec_comp=[]
 for k,(ay,L,ax,sm_v)in enumerate(u["recorded_pivots"]):
  assert z[ay]==k;am=(-pow(z12_eval_mod(L,aD,Q),-1,Q))%Q;rt,lt=[],[]
  for cc,vv in ax:
   vq=z12_eval_mod(vv,aD,Q)
   if not vq:continue
   if cc in z:assert z[cc]<k;rt.append((z[cc],vq))
   else:lt.append((M[cc],vq))
  rec_comp.append((am,rt,lt,list(sm_v)))
 live_comp=[]
 for ax,sm_v in lr:
  rt,lt=[],[]
  for cc,vv in ax:
   vq=z12_eval_mod(vv,aD,Q)
   if not vq:continue
   if cc in z:rt.append((z[cc],vq))
   else:lt.append((M[cc],vq))
  live_comp.append((rt,lt,list(sm_v)))
 def op(x_live,x_sm=None):
  vr=[0]*n_rec
  for k,(a,rt,lt,sm_v)in enumerate(rec_comp):
   acc=sum(vq*vr[rk]for rk,vq in rt)+sum(vq*x_live[j]for j,vq in lt)
   if x_sm is not None:acc+=sum(sm_v[s]*x_sm[s]for s in range(s_sm))
   vr[k]=(a*(acc%Q))%Q
  raw_out=[0]*R_all
  for i,(rt,lt,sm_v)in enumerate(live_comp):
   acc=sum(vq*vr[rk]for rk,vq in rt)+sum(vq*x_live[j]for j,vq in lt)
   if x_sm is not None:acc+=sum(sm_v[s]*x_sm[s]for s in range(s_sm))
   raw_out[i]=acc%Q
  if e_cb==0:return raw_out
  return[(raw_out[i]+sum(R_cb[i][t]*raw_out[D+t]for t in range(e_cb)))%Q for i in range(D)]
 Mc=[op([1 if j==k else 0 for j in range(N)])for k in range(N)];z0=[0]*N;aF=[aJ[c]for c in lc];S=[op(z0,[1 if t==s else 0 for t in range(s_sm)])for s in range(s_sm)];A=[[Mc[k][i]for k in range(N)]+[S[t][i]for t in range(s_sm)]for i in range(D)];aE=[[0]*n_rec for _ in range(n_rec)];an=[[0]*N for _ in range(n_rec)];aq=[[0]*s_sm for _ in range(n_rec)]
 for k,(ay,L,ax,sm_v)in enumerate(u["recorded_pivots"]):
  aE[k][k]=z12_eval_mod(L,aD,Q)
  for cc,vv in ax:
   vq=z12_eval_mod(vv,aD,Q)
   if cc in z:aE[k][z[cc]]=(aE[k][z[cc]]+vq)%Q
   else:an[k][M[cc]]=(an[k][M[cc]]+vq)%Q
  for s in range(s_sm):aq[k][s]=sm_v[s]%Q
 aO=[[0]*n_rec for _ in range(R_all)];aX=[[0]*N for _ in range(R_all)];aZ=[[0]*s_sm for _ in range(R_all)]
 for i,(ax,sm_v)in enumerate(lr):
  for cc,vv in ax:
   vq=z12_eval_mod(vv,aD,Q)
   if cc in z:aO[i][z[cc]]=(aO[i][z[cc]]+vq)%Q
   else:aX[i][M[cc]]=(aX[i][M[cc]]+vq)%Q
  for s in range(s_sm):aZ[i][s]=sm_v[s]%Q
 aV=[[0]*N for _ in range(n_rec)];aU=[[0]*s_sm for _ in range(n_rec)]
 for k in range(n_rec):
  af=pow(aE[k][k],-1,Q)
  for j in range(N):aV[k][j]=((an[k][j]-sum(aE[k][t]*aV[t][j]for t in range(k)))*af)%Q
  for s in range(s_sm):aU[k][s]=((aq[k][s]-sum(aE[k][t]*aU[t][s]for t in range(k)))*af)%Q
 aQ=[[(aX[i][j]-sum(aO[i][k]*aV[k][j]for k in range(n_rec)))%Q for j in range(N)]for i in range(R_all)];aN=[[(aZ[i][s]-sum(aO[i][k]*aU[k][s]for k in range(n_rec)))%Q for s in range(s_sm)]for i in range(R_all)];aH=[[(aQ[i][j]+sum(R_cb[i][t]*aQ[D+t][j]for t in range(e_cb)))%Q for j in range(N)]for i in range(D)];aW=[[(aN[i][s]+sum(R_cb[i][t]*aN[D+t][s]for t in range(e_cb)))%Q for s in range(s_sm)]for i in range(D)];assert all(aH[i][k]==Mc[k][i]for i in range(D)for k in range(N));assert all(aW[i][t]==S[t][i]for i in range(D)for t in range(s_sm));vt=[g.randrange(Q)for _ in range(N)];assert op(vt)==[sum(aH[i][k]*vt[k]for k in range(N))%Q for i in range(D)];assert all((sum(Mc[k][i]*aF[k]for k in range(N))+sum(S[t][i]*aB[t]for t in range(s_sm)))%Q==0 for i in range(D));rM=_rank_rows(Mc,Q);rA=_rank_rows(A,Q);Bv=lambda x:op(x[:N]);d=-(-D//n)+1+-(-D//(128*n));e=-(-D//m)+1+-(-D//(128*m));aG=[[g.randrange(Q)for _ in range(N)]for _ in range(n-s_sm)];Y=[S[t]for t in range(s_sm)]+[Bv(zc)for zc in aG];aa=[];P=[Y];aY=[Bv(y)for y in Y]
 for _ in range(d):aa.extend(aY);P.append(aY);aY=[Bv(y)for y in aY]
 rC=_rank_rows(aa,Q)
 def Xof(onepad):
  idx=list(range(N));g.shuffle(idx);blk=[[]for _ in range(m)]
  for j,c in enumerate(idx):blk[j%m].append(c)
  for t in range(s_sm):blk[0 if onepad else t%m].append(N+t)
  return[[(g.randrange(Q)if c in set(b)else 0)for c in range(D)]for b in blk]
 def build_Oe(X):
  Ok=[];Xi=[r[:]for r in X]
  for _ in range(e):Ok.extend(Xi);Xi=[[sum(r[i]*A[i][k]for i in range(D))%Q if k<N else 0 for k in range(D)]for r in Xi]
  return Ok
 aM=Xof(False);W=build_Oe(aM);rO=_rank_rows([[sum(r[i]*A[i][k]for i in range(D))%Q for k in range(D)]for r in W],Q);ai=build_Oe(Xof(True));rN=_rank_rows([[sum(r[i]*A[i][k]for i in range(D))%Q for k in range(D)]for r in ai],Q);aP=[col for blk in P for col in blk];T=len(aP);ak=[[sum(r[i]*aP[c][i]for i in range(D))%Q for c in range(T)]for r in W];rH,aK=_right_nullspace(ak,T,Q);U=next((fv for fv in aK if any(fv[:s_sm])),None);w=False;a=False
 if U is not None:
  aC=U[:s_sm];a0=U[s_sm:n];acc=[0]*D
  for i in range(d,0,-1):
   fi=U[i*n:(i+1)*n];yi=[sum(Y[t][r]*fi[t]for t in range(n))%Q for r in range(D)]
   if i<d:ba=Bv(acc);acc=[(ba[r]+yi[r])%Q for r in range(D)]
   else:acc=yi
  aI=[(acc[j]+sum(aG[t][j]*a0[t]for t in range(n-s_sm)))%Q for j in range(N)];aj=op(aI);aR=[(aj[i]+sum(S[t][i]*aC[t]for t in range(s_sm)))%Q for i in range(D)];w=all(x==0 for x in aR);ap=next(t for t in range(s_sm)if aB[t]!=0);aT=(aC[ap]*pow(aB[ap],-1,Q))%Q
  if aT!=0:au=all(aC[t]==(aT*aB[t])%Q for t in range(s_sm));at=all(aI[j]==(aT*aF[j])%Q for j in range(N));a=au and at
 av=e+d;ao=[];aL=Y
 for _ in range(av):ao.append([[sum(aM[ri][k]*aL[bi][k]for k in range(D))%Q for bi in range(n)]for ri in range(m)]);aL=[Bv(col)for col in aL]
 ah=[[Y[bi][ri]for bi in range(n)]for ri in range(D)];ag=[[aG[t][j]for t in range(n-s_sm)]for j in range(N)]
 def _Av_op(v):mw=op(v[:N]);return[(mw[i]+sum(S[t][i]*v[N+t]for t in range(s_sm)))%Q for i in range(D)]
 R=pm_basis_verify(Bv,_Av_op,ao,ah,ag,Q,e,d+1,s_sm,aF+aB);q=False;E=u["n_cols_2core"];ac=u["n_merge"];H=0;l=0;ad=0;G=E;I=1.0;F=1.0;f=0;h=False;o=False
 if w and a:
  az={c:aI[j]for j,c in enumerate(lc)}
  for ay,L,ax,sm_v in u["recorded_pivots"]:al=pow(z12_eval_mod(L,aD,Q),-1,Q);acc=sum(z12_eval_mod(vv,aD,Q)*az[cc]for cc,vv in ax)+sum(sm_v[s]*aC[s]for s in range(s_sm));az[ay]=(-al*(acc%Q))%Q;assert(z12_eval_mod(L,aD,Q)*az[ay]+acc)%Q==0
  for ay,ax,sm_v in reversed(u["merge_stack"]):
   if ay in az:continue
   if all(cc==ay or cc in az for cc,_ in ax):
    C=0;acc=sum(sm_v[s]*aC[s]for s in range(s_sm))
    for cc,vv in ax:
     vq=z12_eval_mod(vv,aD,Q)
     if cc==ay:C=vq
     else:acc+=vq*az[cc]
    if C:az[ay]=(-pow(C,-1,Q)*(acc%Q))%Q;assert(C*az[ay]+acc)%Q==0
  l=0
  for ay,ax,sm_v in reversed(u["repurge_stack"]):
   if ay in az:continue
   if all(cc==ay or cc in az for cc,_ in ax):
    C=0;acc=sum(sm_v[s]*aC[s]for s in range(s_sm))
    for cc,vv in ax:
     vq=z12_eval_mod(vv,aD,Q)
     if cc==ay:C=vq
     else:acc+=vq*az[cc]
    if C:az[ay]=(-pow(C,-1,Q)*(acc%Q))%Q;assert(C*az[ay]+acc)%Q==0;l+=1
  aA=u["rows_2core"]
  while True:
   V=False
   for ents,sm_v in aA:
    ar=[cc for cc,_ in ents if cc not in az]
    if len(ar)==1:
     uc=ar[0];pq=0;acc=sum(sm_v[s]*aC[s]for s in range(s_sm))
     for cc,vv in ents:
      vq=z12_eval_mod(vv,aD,Q)
      if cc==uc:pq=vq
      else:acc+=vq*az[cc]
     if pq:az[uc]=(-pow(pq,-1,Q)*(acc%Q))%Q;H+=1;V=True
   if not V:break
  O=sorted(u["cols_2core"]-set(az));aS=set(O);ab=sum(len(ents)for ents,_ in aA);Z=sum(1 for ents,_ in aA for cc,_ in ents if cc in aS);F=Z/max(1,ab);f=0;h=True
  for ents,sm_v in aA:
   if all(cc in az for cc,_ in ents):
    aw=(sum(z12_eval_mod(vv,aD,Q)*az[cc]for cc,vv in ents)+sum(sm_v[s]*aC[s]for s in range(s_sm)))%Q
    if aw!=0:h=False;break
    f+=1
  o=all(az[c]==(aT*aJ[c])%Q for c in az);G=len(O);I=G/max(1,E);B=0;p=0
  for ay,ax,sm_v in reversed(u["purge_stack"]):
   if ay in az:continue
   if all(cc==ay or cc in az for cc,_ in ax):
    C=0;acc=sum(sm_v[s]*aC[s]for s in range(s_sm))
    for cc,vv in ax:
     vq=z12_eval_mod(vv,aD,Q)
     if cc==ay:C=vq
     else:acc+=vq*az[cc]
    if C:
     vc=(-pow(C,-1,Q)*(acc%Q))%Q;az[ay]=vc;B+=1
     if vc!=(aT*aJ[ay])%Q or(C*vc+acc)%Q!=0:p+=1
  q=(h and o and u["post_peel_cols_lost"]==0 and u["post_merge_cols_lost"]==0 and u["repurge_backsub_errors"]==0 and l==u["repurge_stack_len"]and H==0 and G==0 and f==len(aA)and p==0 and B>0)
 ok=(rM==N and rA==D-1 and rC==N and rO==D-1 and rH==D-1 and rN<D-1 and w and a and q and R["pm_basis_matches_true_ker"])
 return dict(checks_ok=ok,source="unscreened_1d_kernel_filtsim_z12_recorded_product",log2U=log2U,seed=seed,lf=lf,lg=lg,excess=excess,final_surplus=len(J)-N,c0_zero_test=(aB[0]==0),n_cols_2core=E,n_merge_backsub=ac,repurge_stack_len=u["repurge_stack_len"],n_repurge_backsub=l,purge_stack_len=u["purge_stack_len"],n_purge_backsub=B,purge_backsub_errors=p,post_peel_cols_lost=u["post_peel_cols_lost"],post_merge_cols_lost=u["post_merge_cols_lost"],repurge_backsub_errors=u["repurge_backsub_errors"],n_reconstruct_unit=H,cols_unrecovered_tri=G,unrecovered_frac=round(I,6),occ_unrecovered_frac=round(F,6),n_2core_rels_verified_zero=f,all_2core_rels_zero=h,recovered_cols_match_true=o,backsub_2core_exact=q,filt_N_sw=u["N_sw"],filt_N_l=u["N_l"],filt_N_rec=n_rec,l_rec_strict_lower_tri=True,prod_eq_schur=True,cb_square_reduction=True,dropped_rows=0,cb_spare_rows=e_cb,N=N,D=D,s_sm=s_sm,m=m,n=n,d=d,e=e,rank_M=rM,rank_A=rA,rank_Cd=rC,rank_OeA=rO,rank_H=rH,control_one_block=rN,kernel_eq_zero=w,recovered_true_kernel=a,**R)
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
   c=lb if lb<n-i else n-i
   for j in range(c):o[i+j]+=ai*b[j]
 o=[x%p for x in o]
 while o and o[-1]==0:o.pop()
 return o
def _pmat_mul(A,B,p,cap=None):
 r,k,c=len(A),len(A[0]),len(B[0]);C=[[[]for _ in range(c)]for _ in range(r)]
 for i in range(r):
  ai=A[i];ci=C[i];nz=[(t,ai[t])for t in range(k)if ai[t]]
  if not nz:continue
  for j in range(c):
   f=None
   for t,a in nz:
    b=B[t][j]
    if not b:continue
    la,lb=len(a),len(b);n=la+lb-1
    if cap is not None and n>cap:n=cap
    if f is None:f=[0]*n
    elif len(f)<n:f.extend([0]*(n-len(f)))
    if la==1:
     a0=a[0]
     if a0:
      for jj in range(n):f[jj]+=a0*b[jj]
    elif lb==1:
     b0=b[0]
     if b0:
      for ii in range(n):f[ii]+=a[ii]*b0
    elif la==2:
     a0,a1=a[0],a[1]
     if a0:
      m0=lb if lb<n else n
      for jj in range(m0):f[jj]+=a0*b[jj]
     if a1:
      m1=lb if lb<n-1 else n-1
      for jj in range(m1):f[jj+1]+=a1*b[jj]
    else:
     for ii in range(la if la<n else n):
      d=a[ii]
      if d:
       e=lb if lb<n-ii else n-ii
       for jj in range(e):f[ii+jj]+=d*b[jj]
   if f is not None:
    o=[x%p for x in f]
    while o and o[-1]==0:o.pop()
    ci[j]=o
 return C
def _mbasis1(F0,s,p):
 m,t=len(F0),len(F0[0]);b=sorted(range(t),key=lambda j:(s[j],j));c={};a=[[0]*t for _ in range(t)];d=[0]*t
 for cj in b:
  e=[F0[r][cj]%p for r in range(m)];pc=[0]*t;pc[cj]=1
  for r in range(m):
   v=e[r]
   if not v:continue
   if r in c:
    pv,pp=c[r]
    for rr in range(r,m):
     if pv[rr]:e[rr]=(e[rr]-v*pv[rr])%p
    for cc in range(t):
     if pp[cc]:pc[cc]=(pc[cc]-v*pp[cc])%p
   else:f=pow(v,-1,p);c[r]=([(x*f)%p for x in e],[(x*f)%p for x in pc]);d[cj]=1;break
  a[cj]=pc
 P=[[[]for _ in range(t)]for _ in range(t)]
 for j in range(t):
  for i in range(t):
   v=a[j][i]
   if v:P[i][j]=[0,v]if d[j]else[v]
 return P,[s[j]+d[j]for j in range(t)]
def pm_basis(F,sigma,s,p):
 m,t=len(F),len(F[0])
 if sigma==1:return _mbasis1([[F[i][j][0]if F[i][j]else 0 for j in range(t)]for i in range(m)],s,p)
 s1=sigma//2;s2=sigma-s1;P1,sm=pm_basis([[F[i][j][:s1]for j in range(t)]for i in range(m)],s1,s,p);a=_pmat_mul(F,P1,p,cap=sigma);G=[[a[i][j][s1:sigma]for j in range(t)]for i in range(m)];P2,so=pm_basis(G,s2,sm,p);return _pmat_mul(P1,P2,p),so
def pm_basis_verify(Bv_fn,Av_fn,seq0,Y_rows,Z_rows,r,hr,hc,s_sm,v_ref):
 m=len(seq0[0]);n=len(seq0[0][0]);D=len(Y_rows);N=D-s_sm;L=hr+hc-1;assert n>s_sm and len(Z_rows)==N and len(Z_rows[0])==n-s_sm and len(seq0)>=L;S=seq0[:L];M=[[[]for _ in range(n+m)]for _ in range(m)]
 for i in range(m):
  for j in range(n):
   poly=[S[k][i][j]for k in range(L)]
   while poly and poly[-1]==0:poly.pop()
   M[i][j]=poly
  M[i][n+i]=[r-1]
 I,s_out=pm_basis(M,L,[0]*n+[1]*m,r)
 def _eval_horner(q_poly,h_deg):
  b=[q_poly[bi][h_deg]if h_deg<len(q_poly[bi])else 0 for bi in range(n)];c_v=b[:s_sm];e_v=b[s_sm:n];acc=[0]*D
  for t in range(h_deg):qt=[q_poly[bi][t]if t<len(q_poly[bi])else 0 for bi in range(n)];yc=[sum(Y_rows[ri][bi]*qt[bi]for bi in range(n))%r for ri in range(D)];acc=[(a+y)%r for a,y in zip(Bv_fn(acc),yc)]
  w_v=[(acc[j]+sum(Z_rows[j][t]*e_v[t]for t in range(n-s_sm)))%r for j in range(N)];return w_v+c_v,b
 B=None;e=None;c=0;v=[];b=False
 for H in sorted(range(n+m),key=lambda j:s_out[j]):
  h=s_out[H]
  if h>hc-1:continue
  q=[I[i][H]for i in range(n)];lead=[q[bi][h]if h<len(q[bi])else 0 for bi in range(n)]
  if not any(lead):continue
  v.append((h,q,lead))
  if not any(lead[:s_sm]):A,_=_eval_horner(q,h);assert all(x==0 for x in A);b=True;continue
  if B is None:
   dg=max((len(poly)-1 for poly in q),default=-1);assert dg==h and any(lead[:s_sm]);c+=1;E,_=_eval_horner(q,h)
   if any(E)and all(x==0 for x in Av_fn(E)):B=E;e=dg
 if not b:
  p=max(h for h,_,_ in v);w=[[lead[s]for _,_,lead in v]for s in range(s_sm)];_,l=_right_nullspace(w,len(v),r);assert l;z=l[0];f=[[]for _ in range(n)]
  for F,(u,G,_)in zip(z,v):
   if not F:continue
   sh=p-u
   for bi in range(n):
    if G[bi]:o=[0]*sh+[(F*x)%r for x in G[bi]];f[bi]=_padd(f[bi],o,r)
  A,g=_eval_horner(f,p);assert(not any(g[:s_sm]))and any(g[s_sm:n])and all(x==0 for x in A);b=True
 assert B is not None and c==1 and b;d=next(i for i,x in enumerate(v_ref)if x);C=(B[d]*pow(v_ref[d],-1,r))%r;assert C!=0 and all((v_ref[i]*C)%r==B[i]for i in range(D));return dict(pm_basis_order=L,pm_basis_cols=n+m,pm_basis_n=n,pm_basis_s_sm=s_sm,pm_basis_deg=e,pm_basis_lead_nonzero=True,pm_basis_lead_sm_nonzero=True,pm_basis_zero_sm_ctrl_zero_vec=b,pm_basis_horner_passes=c,pm_basis_matches_true_ker=True)
def unplanted_two_sided_bw_check():
 import math,random;p,r,m=467,233,381;aV,aU=[1,1,-5,0,1],[-10,-1,1];assert sum(ci*pow(m,i,p)for i,ci in enumerate(aV))%p==0;assert sum(ci*pow(m,i,p)for i,ci in enumerate(aU))%p==0;Y,X,r2=r-1,r*r-1,r*r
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
 O=[q for q in range(2,115)if all(q%d for d in range(2,int(q**0.5)+1))]
 def unram(c,q):
  for rt in range(q):
   if peval(c,rt,q)==0:
    if sum(i*c[i]*pow(rt,i-1,q)for i in range(1,len(c)))%q==0:return False
  return True
 aK,aO={},{}
 for q in O:
  if unram(aV,q):
   for rt in range(q):
    if peval(aV,rt,q)==0:aK[(q,rt)]=len(aK)
  if unram(aU,q):
   for rt in range(q):
    if peval(aU,rt,q)==0:aO[(q,rt)]=len(aO)
 U=sorted({q for(q,_)in aK});T=sorted({q for(q,_)in aO})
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
 ax=[]
 for b in range(1,55):
  for a in range(-450,451):
   if a==0 or math.gcd(abs(a),b)!=1 or(a-b*m)%p==0:continue
   fg=sfac(a*a-a*b-10*b*b,T)
   if fg is None:continue
   ff=sfac(a**4-5*a*a*b*b+a*b**3+b**4,U)
   if ff is None:continue
   vf={aK[(q,(a*pow(b,-1,q))%q)]:e for q,e in ff.items()};vg={aO[(q,(a*pow(b,-1,q))%q)]:e for q,e in fg.items()};ax.append((a,b,vf,vg))
 az=len(aK);aC=list(range(len(ax)))
 while True:
  aI={}
  for ri in aC:
   for k in ax[ri][2]:aI[k]=aI.get(k,0)+1
   for k in ax[ri][3]:aI[az+k]=aI.get(az+k,0)+1
  am=[ri for ri in aC if all(aI[k]>=2 for k in ax[ri][2])and all(aI[az+k]>=2 for k in ax[ri][3])]
  if len(am)==len(aC):break
  aC=am
 aW=sorted({k for ri in aC for k in ax[ri][2]}|{az+k for ri in aC for k in ax[ri][3]});aP={c:i for i,c in enumerate(aW)};au=len(aW)
 def smap(a,b,mod_p,eps):el=ppow([a%r2,(-b)%r2],eps,mod_p,r2);assert el[0]%r==1 and all(x%r==0 for x in el[1:]);return[((el[0]-1)//r)%r]+[(x//r)%r for x in el[1:]]
 ay,aA=[],[]
 for ri in aC:
  a,b,vf,vg=ax[ri];row=[0]*au
  for k,e in vf.items():row[aP[k]]=e%r
  for k,e in vg.items():row[aP[az+k]]=(-e)%r
  ay.append(row);aA.append(smap(a,b,aV,Y)[1:4]+smap(a,b,aU,X)[1:2])
 m_rows=[row[:]for row in ay];h=[row[:]for row in aA];aD=[True]*len(aC);aH=[True]*au;f=[]
 while True:
  av=next((c for c in range(au)if aH[c]and sum(1 for i in range(len(aC))if aD[i]and m_rows[i][c]!=0)==2),-1)
  if av<0:break
  B=[i for i in range(len(aC))if aD[i]and m_rows[i][av]!=0];rp,ro=B[0],B[1];f.append((av,m_rows[rp][:],h[rp][:]));fac=(m_rows[ro][av]*pow(m_rows[rp][av],-1,r))%r;m_rows[ro]=[(m_rows[ro][j]-fac*m_rows[rp][j])%r for j in range(au)];h[ro]=[(h[ro][j]-fac*h[rp][j])%r for j in range(4)];aD[rp]=False;aH[av]=False
 core_cols=[c for c in range(au)if aH[c]];N,D=len(core_cols),len(core_cols)+4;aw=[i for i in range(len(aC))if aD[i]];cc={c:sum(1 for i in aw if m_rows[i][c]!=0)for c in core_cols}
 while len(aw)>D:
  Z=[i for i in aw if all(cc[c]>=3 for c in core_cols if m_rows[i][c]!=0)]or[i for i in aw if all(cc[c]>=2 for c in core_cols if m_rows[i][c]!=0)];ah=max(Z,key=lambda i:(sum(1 for c in core_cols if m_rows[i][c]!=0),i));aw.remove(ah)
  for c in core_cols:
   if m_rows[ah][c]!=0:cc[c]-=1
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
 aL=[[m_rows[i][c]for c in core_cols]for i in aw];aT=[h[i][:]for i in aw];A_sq=[aL[i]+aT[i]for i in range(D)];u,_=rref_null(aL);ae,J=rref_null(A_sq);ac,z=rref_null([aL[i]+aT[i][:3]for i in range(D)]);assert u==N and ae==D-1 and len(J)==1 and len(z)==0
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
 aX=random.Random(20261119);aE=4;aG=4;aB=8;B_sq=[aL[i]+[0]*aE for i in range(D)];L=list(range(N));aX.shuffle(L);E=[[]for _ in range(aG)]
 for j,c in enumerate(L):E[j%aG].append(c)
 for t in range(aE):E[t%aG].append(N+t)
 y=[[aX.randrange(1,r)if c in set(b)else 0 for c in range(D)]for b in E];aN=[[aX.randrange(1,r)for _ in range(aB-aE)]for _ in range(N)];aQ=[aT[i]+mmul(aL,aN)[i]for i in range(D)];hr=-(-D//aG)+1+-(-D//(128*aG));hc=-(-D//aB)+1+-(-D//(128*aB));BY,aR=[row[:]for row in aQ],[]
 for _ in range(hr+hc+2):aR.append(mmul(y,BY));BY=mmul(B_sq,BY)
 V=[[v for j in range(hc)for v in aR[i+j][ri_b]]for i in range(hr)for ri_b in range(aG)];ad,W=rref_null(V);o=None
 for A in W:
  if not any(A[:aE]):continue
  aa=A[:aE];aY=A[aE:aB];aM=[0]*D
  for j in range(hc-1,0,-1):fj=A[j*aB:(j+1)*aB];yc=[sum(aQ[ri_i][bi]*fj[bi]for bi in range(aB))%r for ri_i in range(D)];aM=[(a_i+y_i)%r for a_i,y_i in zip(mvec(B_sq,aM),yc)]
  ao=[(aM[j]+sum(aN[j][t]*aY[t]for t in range(aB-aE)))%r for j in range(N)];aS=ao+aa
  if any(aS)and all(x==0 for x in mvec(A_sq,aS)):o=aS;break
 assert o is not None;F,cX=[],[row[:]for row in y]
 for _ in range(hr):F.extend(cX);cX=mmul(cX,B_sq)
 H,_=rref_null(mmul(F,A_sq));G,cY=[],mmul(B_sq,aQ)
 for _ in range(hc-1):
  for bi in range(aB):G.append([cY[ri_i][bi]for ri_i in range(D)])
  cY=mmul(B_sq,cY)
 I,_=rref_null(G);ab=[[((k+1)*y[0][j])%r for j in range(D)]for k in range(aG)];M,ak=[],[row[:]for row in ab]
 for _ in range(hr):M.extend(ak);ak=mmul(ak,B_sq)
 l,_=rref_null(mmul(M,A_sq));at={c:o[j]for j,c in enumerate(core_cols)};aF=o[N:]
 for av,pm,ps in reversed(f):aM=(sum(pm[j]*at[j]for j in range(au)if j!=av and pm[j]!=0)+sum(ps[s]*aF[s]for s in range(4)))%r;at[av]=(-aM*pow(pm[av],-1,r))%r
 while True:
  af=False
  for aJ in range(len(aC)):
   al=[j for j in range(au)if ay[aJ][j]!=0 and j not in at]
   if len(al)==1:cn=al[0];aM=(sum(ay[aJ][j]*at[j]for j in range(au)if j!=cn and ay[aJ][j]!=0)+sum(aA[aJ][s]*aF[s]for s in range(4)))%r;at[cn]=(-aM*pow(ay[aJ][cn],-1,r))%r;af=True
  if not af:break
 assert len(at)==au;aq=next(g for g in range(2,p)if pow(g,(p-1)//r,p)!=1 and pow(g,2,p)!=1);ar,aj,ag=pow(aq,(p-1)//r,p),{},1
 for e in range(r):aj[ag]=e;ag=(ag*ar)%p
 w=set()
 for aJ,ri in enumerate(aC):
  a,b,vf,vg=ax[ri];an=(sum(e*at[aP[k]]for k,e in vf.items())+sum(aA[aJ][j]*aF[j]for j in range(3)))%r;ap=(sum(e*at[aP[az+k]]for k,e in vg.items())-aA[aJ][3]*aF[3])%r;assert an==ap;dl=aj[pow((a-b*m)%p,(p-1)//r,p)]
  if dl!=0:w.add((an*pow(dl,-1,r))%r)
 S=pm_basis_verify(lambda v:mvec(B_sq,v),lambda v:mvec(A_sq,v),aR,aQ,aN,r,hr,hc,aE,o);assert ad==D-1 and H==D-1 and I==N and l<D-1 and len(w)==1;return dict(p=p,r=r,raw_rels=len(ax),purged_rels=len(aC),N_2core=au,n_merged_cols=len(f),N=N,D=D,rank_M=u,rank_A=ae,ker_dim_A=len(J),ker_dim_3sm_ctrl=len(z),rank_Cd=I,rank_OeA=H,rank_H=ad,rank_OeA_1block_ctrl=l,**S,unplanted_2core_backsub_exact=True,horner_all_purged_rels_ok=True,distinct_Fp_dlp_ratios=len(w),checks_ok=True)

from filtsim_z12 import U12,U12_SET,U12_INV,z12_mul
_U12_MUL_P={u:{v:z12_mul(u,v)for v in U12}for u in U12}
_U12_NMUL_P={u:{v:(-m[0],-m[1],-m[2],-m[3])for v,m in d.items()}for u,d in _U12_MUL_P.items()}
def run_prod_filter_exact(rows_in,w_mid_in,extra_dense_cols,U,W_lim,texc=6,k_cap=2.20,batch_div=100,consume=False,return_live=False,sm_in=None,sm_mod=0,sm_chi=0):
 import heapq as _hq;from filtsim_z12 import _vinfo,z12_eval_mod
 rows=rows_in if consume else[dict(r)for r in rows_in];aA=w_mid_in if consume else list(w_mid_in);aB=len(rows);al=[True]*aB;aE=[0]*U;W=[0]*U;sms=[list(x)for x in sm_in]if sm_in is not None else None;rp_rec=[];T=[]
 for ri,rd in enumerate(rows):
  for c in rd:aE[c]+=1;W[c]^=ri
 q1=[c for c in range(U)if aE[c]==1]
 while q1:
  c=q1.pop()
  if aE[c]!=1:continue
  ri=W[c]
  if not al[ri]:continue
  al[ri]=False
  for cc in rows[ri]:
   d1=aE[cc]-1;aE[cc]=d1;W[cc]^=ri
   if d1==1:q1.append(cc)
  rows[ri]=None
 e=[c for c in range(U)if aE[c]>=2];z=len(e);cr=[None]*U;cdeg=[0]*U
 for c in e:cr[c]=set()
 for ri in range(aB):
  if al[ri]:
   for c in rows[ri]:cr[c].add(ri);cdeg[c]+=1
 del aE,W
 repurge=[];aD=[ri for ri in range(aB)if al[ri]and(rows[ri]or(texc>=0 and aA[ri]))];n_al=len(aD);ncols=z;_U12S=U12_SET;_len=len
 if texc>=0:
  m=list(range(aB));c2={c for c in e if cdeg[c]==2};nd1=0
  def safe_peel_bfs(sq):
   nonlocal n_al,ncols,nd1;qh=0
   while qh<_len(sq):
    cc=sq[qh];qh+=1
    if cdeg[cc]!=1:continue
    r2=next(iter(cr[cc]))
    if not al[r2]:continue
    rr2=rows[r2]
    if rr2.get(cc)not in _U12S:continue
    if nd1>1:
     ok3=True
     for ccc in rr2:
      if ccc!=cc and cdeg[ccc]<2:ok3=False;break
     if not ok3:continue
    if sms is not None:rp_rec.append((cc,dict(rr2),list(sms[r2])))
    al[r2]=False;n_al-=1;repurge.append(cc)
    for ccc in rr2:
     cr[ccc].discard(r2);dl=cdeg[ccc]-1;cdeg[ccc]=dl
     if dl==2:c2.add(ccc)
     elif dl==1:c2.discard(ccc);nd1+=1;sq.append(ccc)
     elif dl==0:ncols-=1;nd1-=1
    rows[r2]=None
  while n_al-(ncols+extra_dense_cols)>texc:
   aD=[i for i in aD if al[i]]
   for i in aD:m[i]=i
   for c in c2:
    u0,v0=cr[c]
    if u0>v0:u0,v0=v0,u0
    while m[u0]!=u0:m[u0]=m[m[u0]];u0=m[u0]
    while m[v0]!=v0:m[v0]=m[m[v0]];v0=m[v0]
    if u0!=v0:m[u0]=v0
   f={};n={};ag=f.get;ah=n.get
   if nd1:
    for i in aD:
     u=rows[i];V=True
     for c in u:
      if cdeg[c]<2:V=False;break
     if not V:continue
     rt=i
     while m[rt]!=rt:m[rt]=m[m[rt]];rt=m[rt]
     f[rt]=ag(rt,0.0)+(_len(u)+aA[i]);n[rt]=ah(rt,0)+1
   else:
    for i in aD:
     rt=i
     while m[rt]!=rt:m[rt]=m[m[rt]];rt=m[rt]
     f[rt]=ag(rt,0.0)+(_len(rows[i])+aA[i]);n[rt]=ah(rt,0)+1
   if not f:break
   if k_cap>0.0:
    for rt in f:aj=float(n[rt]);f[rt]=(f[rt]/aj)*(aj if aj<k_cap else k_cap)
   ao=n_al-(ncols+extra_dense_cols)-texc;nb=max(1,min(ao//2+1,max(1,_len(f)//batch_div)));aq={rt for _,rt in _hq.nsmallest(nb,((-v,k)for k,v in f.items()))};b=False
   for i in aD:
    if not al[i]:continue
    rt=i
    while m[rt]!=rt:m[rt]=m[m[rt]];rt=m[rt]
    if rt not in aq:continue
    u=rows[i]
    if nd1:
     V=True
     for c in u:
      if cdeg[c]<2:V=False;break
     if not V:continue
    al[i]=False;n_al-=1;b=True;sq=[]
    for cc in u:
     cr[cc].discard(i);dl=cdeg[cc]-1;cdeg[cc]=dl
     if dl==2:c2.add(cc)
     elif dl==1:c2.discard(cc);nd1+=1;sq.append(cc)
    rows[i]=None
    if sq:safe_peel_bfs(sq)
    if n_al-(ncols+extra_dense_cols)<=texc:break
   if not b:
    for i in aD:
     if not al[i]:continue
     u=rows[i]
     if nd1:
      V=True
      for c in u:
       if cdeg[c]<2:V=False;break
      if not V:continue
     al[i]=False;n_al-=1;b=True;sq=[]
     for cc in u:
      cr[cc].discard(i);dl=cdeg[cc]-1;cdeg[cc]=dl
      if dl==2:c2.add(cc)
      elif dl==1:c2.discard(cc);nd1+=1;sq.append(cc)
     rows[i]=None
     if sq:safe_peel_bfs(sq)
     if n_al-(ncols+extra_dense_cols)<=texc:break
    if not b:break
 row_w=[(_len(rows[ri])+aA[ri])if al[ri]else 0 for ri in range(aB)]
 def col_key(c):
  wgt=cdeg[c]
  if wgt==1:return-2.0
  crc=cr[c]
  if wgt==2:
   it=iter(crc);s=row_w[next(it)]+row_w[next(it)]
   return(-1.0+1e-4*s)if s<=256 else float(s)
  best=1e18
  for ri in crc:
   w=row_w[ri]
   if w<best and rows[ri][c]in _U12S:best=w
  return float(wgt-2)*best
 pq=[(col_key(c),c)for c in e if 1<=cdeg[c]<=12];_hq.heapify(pq);aw=_hq.heappop;_hpu=_hq.heappush;S=U12_INV;N=_U12_MUL_P;Q=_U12_NMUL_P;A=[];D=sum(row_w[ri]for ri in range(aB)if al[ri]);h=sum(1 for x in al if x)
 while pq and(D/max(1,h))<W_lim:
  ik,c=aw(pq);d=cdeg[c]
  if d==0 or d>12:continue
  ck=col_key(c)
  if ck>ik+1e-9:_hpu(pq,(ck,c));continue
  crc=cr[c]
  if d==1:
   ri=next(iter(crc));u=rows[ri]
   if al[ri]and u.get(c)in _U12S:
    am=True
    for cc in u:
     if cc!=c and cdeg[cc]<2:am=False;break
    if am:
     if sms is not None:T.append((c,dict(u),list(sms[ri])))
     A.append(c);al[ri]=False;h-=1;D-=row_w[ri]
     for cc in u:
      cr[cc].discard(ri);dl=cdeg[cc]-1;cdeg[cc]=dl
      if 1<=dl<=12:_hpu(pq,(col_key(cc),cc))
     rows[ri]=None
   continue
  aC=None;pw=10**9
  for ri in crc:
   w=row_w[ri]
   if(w<pw or(w==pw and ri<aC))and rows[ri][c]in _U12S:pw=w;aC=ri
  if aC is None:continue
  pr=rows[aC];ab=S[pr[c]];aa=aA[aC];az=[ri for ri in crc if ri!=aC];ok=True;up=[];Z={cc:1 for cc in pr if cc!=c};i0,i1,i2,i3=ab;y=tuple((cc,bv)for cc,bv in pr.items()if cc!=c)
  for ri in az:
   u=rows[ri];ae=u[c];G=N.get(ae);E=u.get;ac=[];q=[];p=[];ad=ac.append;ak=q.append;ax=p.append
   if G is not None:
    fv=G[ab];f0,f1,f2,f3=fv;P=N[fv].get;L=Q[fv].get
    for cc,bv in y:
     ov=E(cc)
     if ov is None:
      an=L(bv)
      if an is not None:ad((cc,an));ak(cc);Z[cc]-=1;continue
      b0,b1,b2,b3=bv;p4=f1*b3+f2*b2+f3*b1;p5=f2*b3+f3*b2;n0=-(f0*b0-p4-f3*b3);n1=-(f0*b1+f1*b0-p5);n2=-(f0*b2+f1*b1+f2*b0+p4);n3=-(f0*b3+f1*b2+f2*b1+f3*b0+p5)
      if n0>255 or n0<-255 or n1>255 or n1<-255 or n2>255 or n2<-255 or n3>255 or n3<-255:ok=False;break
      ad((cc,(n0,n1,n2,n3)));ak(cc);Z[cc]-=1
     else:
      mv=P(bv)
      if mv is not None:m0,m1,m2,m3=mv
      else:b0,b1,b2,b3=bv;p4=f1*b3+f2*b2+f3*b1;p5=f2*b3+f3*b2;m0=f0*b0-p4-f3*b3;m1=f0*b1+f1*b0-p5;m2=f0*b2+f1*b1+f2*b0+p4;m3=f0*b3+f1*b2+f2*b1+f3*b0+p5
      n0,n1,n2,n3=ov[0]-m0,ov[1]-m1,ov[2]-m2,ov[3]-m3
      if not(n0 or n1 or n2 or n3):ax(cc);Z[cc]+=1
      elif n0>255 or n0<-255 or n1>255 or n1<-255 or n2>255 or n2<-255 or n3>255 or n3<-255:ok=False;break
      else:ad((cc,(n0,n1,n2,n3)))
   else:
    a0,a1,a2,a3=ae;c4=a1*i3+a2*i2+a3*i1;c5=a2*i3+a3*i2;f0=a0*i0-c4-a3*i3;f1=a0*i1+a1*i0-c5;f2=a0*i2+a1*i1+a2*i0+c4;f3=a0*i3+a1*i2+a2*i1+a3*i0+c5
    for cc,bv in y:
     ov=E(cc);b0,b1,b2,b3=bv;p4=f1*b3+f2*b2+f3*b1;p5=f2*b3+f3*b2;m0=f0*b0-p4-f3*b3;m1=f0*b1+f1*b0-p5;m2=f0*b2+f1*b1+f2*b0+p4;m3=f0*b3+f1*b2+f2*b1+f3*b0+p5
     if ov is None:n0,n1,n2,n3=-m0,-m1,-m2,-m3
     else:n0,n1,n2,n3=ov[0]-m0,ov[1]-m1,ov[2]-m2,ov[3]-m3
     if not(n0 or n1 or n2 or n3):
      if ov is not None:ax(cc);Z[cc]+=1
     elif n0>255 or n0<-255 or n1>255 or n1<-255 or n2>255 or n2<-255 or n3>255 or n3<-255:ok=False;break
     else:
      ad((cc,(n0,n1,n2,n3)))
      if ov is None:ak(cc);Z[cc]-=1
   if not ok:break
   Y=min(extra_dense_cols,aA[ri]+aa)if(aa or aA[ri])else 0
   if _len(u)+_len(q)-_len(p)-1+Y>4096:ok=False;break
   up.append((ri,ac,q,p,Y))
  if ok:
   for cc,d1 in Z.items():
    if d1>0 and cdeg[cc]<=d1:ok=False;break
  if not ok:continue
  if sms is not None:
   aF=sms[aC];T.append((c,dict(pr),list(aF)));aH=len(aF)
   for ri,_,_,_,_ in up:
    aG=z12_eval_mod(z12_mul(rows[ri][c],ab),sm_chi,sm_mod);sms[ri]=[(sms[ri][s]-aG*aF[s])%sm_mod for s in range(aH)]
  A.append(c);al[aC]=False;h-=1;D-=(_len(pr)+aa);cr[c].clear();cdeg[c]=0;rows[aC]=None
  for cc,_ in y:cr[cc].discard(aC);cdeg[cc]-=1
  for ri,ac,q,p,Y in up:
   u=rows[ri];del u[c];D+=(_len(q)-_len(p)-1)+(Y-aA[ri]);aA[ri]=Y
   if ac:u.update(ac)
   for cc in p:del u[cc];cr[cc].discard(ri);cdeg[cc]-=1
   for cc in q:cr[cc].add(ri);cdeg[cc]+=1
   row_w[ri]=_len(u)+Y
  for cc,_ in y:
   dc=cdeg[cc]
   if 1<=dc<=12:_hpu(pq,(col_key(cc),cc))
 l=[c for c in e if cdeg[c]];cr.clear();ap=z-(len(l)+len(repurge)+len(A));alive_idx=[ri for ri in range(aB)if al[ri]];M=len(alive_idx);ar={c:i for i,c in enumerate(l)};B=len(l);crs=[[]for _ in range(B)];rem_c=[0]*M;rci=[None]*M;ay=ar.get
 for a,ri in enumerate(alive_idx):
  ai=[]
  for c in rows[ri]:
   ci=ay(c)
   if ci is not None:crs[ci].append(a);ai.append(ci)
  rci[a]=ai;rem_c[a]=len(ai)
 cdeg=[len(crs[c])for c in range(B)];dc=[-1]*M;col_done=[False]*B;peel_a=[];q1p=[];inv2=[0]*B
 for a in range(M):
  if rem_c[a]==1:q1p.append(a)
  elif rem_c[a]==2:
   for ci in rci[a]:inv2[ci]+=3
 fheap=[(-(cdeg[c]+inv2[c]),c)for c in range(B)if cdeg[c]>0];_hq.heapify(fheap)
 def _dec_l(c0):
  for a2 in crs[c0]:
   if dc[a2]>=0:continue
   o=rem_c[a2];rem_c[a2]=o-1
   if o==2:
    q1p.append(a2)
    for ci in rci[a2]:
     if not col_done[ci]:inv2[ci]-=3
   elif o==3:
    for ci in rci[a2]:
     if not col_done[ci]:inv2[ci]+=3;_hpu(fheap,(-(cdeg[ci]+inv2[ci]),ci))
 def _pl_l():
  qh=0
  while qh<len(q1p):
   a=q1p[qh];qh+=1
   if dc[a]>=0 or rem_c[a]!=1:continue
   uc=-1
   for ci in rci[a]:
    if not col_done[ci]:uc=ci;break
   if uc<0 or rows[alive_idx[a]][l[uc]]not in _U12S:continue
   dc[a]=uc;col_done[uc]=True;peel_a.append(a);_dec_l(uc)
  q1p.clear()
 _pl_l()
 while fheap:
  k0,c=aw(fheap)
  if col_done[c]or cdeg[c]<=0:continue
  sc=cdeg[c]+inv2[c]
  if-sc>k0:_hpu(fheap,(-sc,c));continue
  col_done[c]=True;_dec_l(c);_pl_l()
 af=len(peel_a);F=M-af;I=sum(len(rows[ri])for ri in alive_idx);O=sum(1 for ri in alive_idx for v in rows[ri].values()if v in _U12S);et=eo=ec=0.0;au={};at=au.get
 for ri in alive_idx:
  for v in rows[ri].values():
   t=at(v)
   if t is None:
    lt=lo=lc=0.0
    for tv in _vinfo(v)[3]:
     if tv:
      av=-tv if tv<0 else tv;lt+=1.0
      if av==1:lo+=1.0
      lc+=min(7.65*av,22.0)
    t=(lt,lo,lc);au[v]=t
   et+=t[0];eo+=t[1];ec+=t[2]
 K=eo/max(1.0,et);R=ec/max(1.0,et);J=K*7.65+(1.0-K)*22.0;H=sum(aA[ri]for ri in alive_idx);k=len(l)+extra_dense_cols;g=I+H;X=dict(n_2core=z,N_l_eff=k,N_l_fvs=F,N_l_sparse=len(l),N_sw_rows=M,n_fvs_rec=af,N_sw_entries=g,sparse_entries=I,untracked_dense_entries=H,unit_frac_ring=round(O/max(1,I),4),exp_unit_hex6=round(K,5),k5_exact=round(R,4),k5_ub=round(J,4),spmv_work_eff_k5=round(k*g*J,1),spmv_work_fvs_k5=round(F*g*J,1),spmv_work_eff_adv22=round(k*g*22.0,1),spmv_work_eff_best765=round(k*g*7.65,1),lost=ap,merged=len(A),surp=M-k,)
 if return_live:
  X["_live_rows"]=[rows[ri]for ri in alive_idx];X["_live_cols"]=l
  if sms is not None:X["_live_sms"]=[sms[ri]for ri in alive_idx];X["_merge_rec"]=T;X["_repurge_rec"]=rp_rec
 return X
def same_matrix_coupled_2d_np_live(log2U=16,seed=1,W_lim=200):
 from filtsim_z12 import run_filtsim_z12_ladder
 c2=run_filtsim_z12_ladder(log2U,seed,return_2core=True);a=c2["rows"];q=c2["U"];h=int(round(c2["w_mid"]));d=int(c2["h_omit"]);r=sorted({c for rd in a for c in rd});cm={c:i for i,c in enumerate(r)};Uc=len(r);g=[{cm[c]:v for c,v in rd.items()}for rd in a];m=[0]*Uc
 for rd in g:
  for c in rd:m[c]+=1
 o=sorted(m);p=o[int(0.85*Uc)];j=[1 if m[c]>=p else 0 for c in range(Uc)];n=sum(j);l=[];k=[]
 for rd in g:
  dp={};wm=h
  for c,v in rd.items():
   if j[c]:wm+=1
   else:dp[c]=v
  l.append(dp);k.append(wm)
 rf=run_prod_filter_exact(g,[h]*len(g),d,Uc,W_lim,texc=6,k_cap=2.20,batch_div=100,consume=True);rp=run_prod_filter_exact(l,k,d+n,Uc,W_lim,texc=6,k_cap=2.20,batch_div=100,consume=True);assert rf["lost"]==0 and rp["lost"]==0 and rf["surp"]==6 and rp["surp"]==6;assert rf["N_l_eff"]<=rp["N_l_eff"]and rf["N_l_fvs"]<=rp["N_l_fvs"]and rf["N_sw_rows"]<=rp["N_sw_rows"]and rf["N_sw_entries"]<=rp["N_sw_entries"];e=rf["spmv_work_eff_k5"]/max(1.0,rp["spmv_work_eff_k5"]);b=rf["spmv_work_fvs_k5"]/max(1.0,rp["spmv_work_fvs_k5"]);f=rf["spmv_work_eff_adv22"]/max(1.0,rp["spmv_work_eff_best765"]);assert e<0.55 and b<0.25 and f<0.85;return dict(generator="coupled_2d_np_row_rejection",log2U=log2U,seed=seed,U_tot=q,n_2c_rows=len(a),n_2c_cols=Uc,mid_cols_omitted_in_proxy=n,texc=6,k_cap=2.20,full_explicit=rf,proxy_same_matrix=rp,full_nl_le_proxy_nl=True,full_fvs_le_proxy_fvs=True,full_spmv_work_le_proxy=True,full_adv22_le_proxy_best765=True,full_entries_over_proxy_entries=round(rf["N_sw_entries"]/max(1,rp["N_sw_entries"]),4),full_spmv_work_eff_over_proxy=round(e,4),full_spmv_work_fvs_over_proxy=round(b,4),full_adv22_over_proxy_best765=round(f,4))

def main():
 e=sys.stdin.read().strip();b=json.loads(e)if e else{};a=int(b.get("log2U",13));c=int(b.get("seed",2));m=int(b.get("m",12));n=int(b.get("n",8))
 if not(12<=a<=14 and 8<=m<=64 and 6<=n<=24):raise ValueError("log2U in [12,14], m in [8,64], n in [6,24]")
 d=run_hx_on_filtered_z12(log2U=a,seed=c,m=m,n=n);print(json.dumps(d,separators=(",",":")))
 if not d["checks_ok"]:raise SystemExit(1)
if __name__=="__main__":main()
