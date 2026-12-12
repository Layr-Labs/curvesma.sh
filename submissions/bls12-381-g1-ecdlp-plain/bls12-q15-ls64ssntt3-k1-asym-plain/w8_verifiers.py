import bisect;import hashlib;import heapq;import math;import random;from filtsim_z12 import(U12,U12_SET,U12_INV,z12_add,z12_sub,z12_mul,z12_is_zero,z12_maxabs,z12_eval_mod,_vinfo,);from hx_z12 import _right_nullspace,_rank_rows,run_prod_filter_exact,same_matrix_coupled_2d_np_live
def _run_z12_filter_core(rows_in,w_mid_in,extra_dense_cols,U,W_lim,texc=6,consume=False,batch_div=10,return_live=False,sm_in=None,sm_mod=0,sm_chi=0):return run_prod_filter_exact(rows_in,w_mid_in,extra_dense_cols,U,W_lim,texc=(6 if texc is None else texc),k_cap=2.20,batch_div=batch_div,consume=consume,return_live=return_live,sm_in=sm_in,sm_mod=sm_mod,sm_chi=sm_chi)
def _same_matrix_full_vs_proxy_z12(U=1024,seed=20261121,W_lim=60):
 import gc as _gc;R_raw=int(1.65*U);x=[1.0/(c*math.log(c+3.0)+7.0)for c in range(U)];sw=sum(x);cum=[];z=0.0
 for w in x:z+=w/sw;cum.append(z)
 cum[-1]=1.0;_bl=bisect.bisect_left;_U12=U12;_NB=16384 if U<4096 else 32768;o=1.0/_NB;_lut_lo=[0]*_NB;_lut_hi1=[0]*_NB;_lut_eq=[-1]*_NB;j=0
 for i in range(_NB):
  t0=i*o
  while j<U and cum[j]<t0:j+=1
  _lut_lo[i]=j
 j=0
 for i in range(_NB):
  t1=(i+1)*o
  while j<U and cum[j]<t1:j+=1
  _lut_hi1[i]=U if j>=U else j+1
  if _lut_lo[i]==j:_lut_eq[i]=j
 def _gen(drop_mid=None):
  rng=random.Random(seed);_rnd=rng.random;rows=[];w_m=[]if drop_mid is not None else None;l_lo=_lut_lo;d=_lut_hi1;l_eq=_lut_eq;nb=_NB;f=rows.append
  if drop_mid is None:
   for _ in range(R_raw):
    rd={};a=rd.get;b=10+int(_rnd()*9)
    for _ in range(b):
     rv=_rnd();bi=int(rv*nb);c=l_eq[bi]
     if c<0:c=_bl(cum,rv,l_lo[bi],d[bi])
     u=_U12[int(_rnd()*12)];ov=a(c)
     if ov is None:rd[c]=u
     else:
      n0=ov[0]+u[0];n1=ov[1]+u[1];n2=ov[2]+u[2];n3=ov[3]+u[3]
      if n0 or n1 or n2 or n3:rd[c]=(n0,n1,n2,n3)
      else:del rd[c]
    if len(rd)>=2:f(rd)
  else:
   e=w_m.append;_dm=drop_mid
   for _ in range(R_raw):
    rd={};a=rd.get;b=10+int(_rnd()*9)
    for _ in range(b):
     rv=_rnd();bi=int(rv*nb);c=l_eq[bi]
     if c<0:c=_bl(cum,rv,l_lo[bi],d[bi])
     u=_U12[int(_rnd()*12)];ov=a(c)
     if ov is None:rd[c]=u
     else:
      n0=ov[0]+u[0];n1=ov[1]+u[1];n2=ov[2]+u[2];n3=ov[3]+u[3]
      if n0 or n1 or n2 or n3:rd[c]=(n0,n1,n2,n3)
      else:del rd[c]
    if len(rd)>=2:
     rm=[c for c in rd if _dm[c]]
     if rm:
      for c in rm:del rd[c]
      e(len(rm))
     else:e(0)
     f(rd)
  return rows,w_m
 e,_=_gen(None);A=[0]*U
 for rd in e:
  for c in rd:A[c]+=1
 p=sorted(d for d in A if d>=2);t=p[int(0.85*len(p))];q=len(e);m=bytearray(U);n=0
 for c in range(U):
  if A[c]>=t:m[c]=1;n+=1
 if U<=32768:
  g=[];f=[];s=g.append;r=f.append
  for rd in e:
   y={};wm=0
   for c,v in rd.items():
    if m[c]:wm+=1
    else:y[c]=v
   s(y);r(wm)
  b=_run_z12_filter_core(e,[0]*q,0,U,W_lim,consume=True);e.clear();del e;a=_run_z12_filter_core(g,f,n,U,W_lim,consume=True);g.clear();f.clear();del g,f
 else:
  b=_run_z12_filter_core(e,[0]*q,0,U,W_lim,consume=True);e.clear();del e;_gc.collect();g,f=_gen(m);a=_run_z12_filter_core(g,f,n,U,W_lim,consume=True);g.clear();f.clear();del g,f;_gc.collect()
 assert b["lost"]==0 and a["lost"]==0 and b["surp"]==6 and a["surp"]==6;assert b["N_l_eff"]<=a["N_l_eff"]and b["N_l_fvs"]<=a["N_l_fvs"];k=b["spmv_work_eff_k5"]/max(1.0,a["spmv_work_eff_k5"]);h=b["spmv_work_fvs_k5"]/max(1.0,a["spmv_work_fvs_k5"]);l=b["spmv_work_eff_adv22"]/max(1.0,a["spmv_work_eff_best765"]);assert k<0.35 and h<0.20 and l<0.65;return dict(same_underlying_matrix=True,texc=6,k_cap=2.20,U=U,R_raw=q,mid_cols_omitted_in_proxy=n,d_cut_mid=t,W_lim=W_lim,full_explicit=b,proxy_same_matrix=a,full_nl_le_proxy_nl=(b["N_l_eff"]<=a["N_l_eff"]),full_fvs_le_proxy_fvs=(b["N_l_fvs"]<=a["N_l_fvs"]),full_spmv_work_le_proxy=True,full_adv22_le_proxy_best765=True,full_entries_over_proxy_entries=round(b["N_sw_entries"]/max(1,a["N_sw_entries"]),4),full_spmv_work_eff_over_proxy=round(k,4),full_spmv_work_fvs_over_proxy=round(h,4),full_adv22_over_proxy_best765=round(l,4),)
def _alg_bridge_177_from_2core(rels,orbs,act,nf_a,ng_a,CHI,R0,sm_fn=None,dlog_fn=None,CF_EL=None,CG_EL=None,Wf=None,Wg=None):
 om={o:i for i,o in enumerate(act)};H=len(act);a=[{om[o]:v for o,v in r[2].items()}for r in rels];q=_rank_rows([[z12_eval_mod(rd[c],CHI,R0)if c in rd else 0 for c in range(H)]for rd in a],R0);assert H==177 and len(a)==353 and q==H;K=[0]*H
 for rd in a:
  for c in rd:K[c]+=1
 m=sorted(K)[int(0.85*H)];I={c for c in range(H)if K[c]>=m};j=len(I);l=[{c:v for c,v in rd.items()if c not in I}for rd in a];k=[sum(1 for c in rd if c in I)for rd in a];p=([[sum(Wf[t]*sf[t]for t in range(24))%R0,(-sum(Wg[t]*sg[t]for t in range(24)))%R0]for sf,sg in((sm_fn(r[0],r[1],CF_EL),sm_fn(r[0],r[1],CG_EL))for r in rels)]if sm_fn is not None else None);b=_run_z12_filter_core(a,[0]*len(a),0,H,25,texc=-1,return_live=True);f=_run_z12_filter_core(l,k,j,H,25,texc=-1);e=_run_z12_filter_core(a,[0]*len(a),0,H,25,texc=6,return_live=True,sm_in=p,sm_mod=R0,sm_chi=CHI);d=_run_z12_filter_core(l,k,j,H,25,texc=6)
 def _chk_post_rk(res):
  lr=res.pop("_live_rows");lc=res.pop("_live_cols");cm={c:i for i,c in enumerate(lc)};sp=[{cm[c]:ev for c,v in rd.items()for ev in(z12_eval_mod(v,CHI,R0),)if ev}for rd in lr];rk=_sparse_rank_mod(sp,len(lc),R0);rk_d=_rank_rows([[r.get(j,0)for j in range(len(lc))]for r in sp],R0);assert rk==rk_d==len(lc)==res["N_l_sparse"];res["rk_M_post"]=rk;res["rank_preserved"]=True;return lr,lc,cm
 _chk_post_rk(b);N,J,cm_e=_chk_post_rk(e);n=None
 if p is not None:
  M=e.pop("_live_sms");E=e.pop("_merge_rec");C=e.pop("_repurge_rec");ne=len(J);Ae=[[z12_eval_mod(rd[c],CHI,R0)if c in rd else 0 for c in J]+sm for rd,sm in zip(N,M)];D,u=_right_nullspace(Ae,ne+2,R0);assert D==ne+1 and len(u)==1;kv=u[0];vl={J[i]:kv[i]for i in range(ne)};L=kv[ne:]
  for G in(E,C):
   for pc,x,O in reversed(G):
    bg=z12_eval_mod(x[pc],CHI,R0);y=sum(O[s]*L[s]for s in range(2))%R0
    for cc,zv in x.items():
     if cc!=pc:y=(y+z12_eval_mod(zv,CHI,R0)*vl[cc])%R0
    vl[pc]=(-pow(bg,-1,R0)*y)%R0
  assert len(vl)==H;lm=None;ef=eg=nz=0
  for ri,(a8,b8,_,zf,zg)in enumerate(rels):
   vf=(sum(z12_eval_mod(zv,CHI,R0)*vl[om[o]]for o,zv in zf.items())+p[ri][0]*L[0])%R0;vg=(sum(z12_eval_mod(zv,CHI,R0)*vl[om[o]]for o,zv in zg.items())-p[ri][1]*L[1])%R0;assert vf==vg;dl=dlog_fn(a8,b8)
   if dl!=0:
    nz+=1
    if lm is None:lm=(vf*pow(dl,-1,R0))%R0
   if lm is not None:
    if vf==(lm*dl)%R0:ef+=1
    if vg==(lm*dl)%R0:eg+=1
  assert lm is not None and lm!=0 and ef==len(rels)and eg==len(rels);n=dict(rk_M_post=ne,rk_A_post=D,nullity_post=len(u),orbits_recovered=len(vl),posthoc_bsgs_exact_f=ef,posthoc_bsgs_exact_g=eg,posthoc_bsgs_total=len(rels),posthoc_bsgs_nz=nz,post_trim_dlp_ok=True)
 A=[1.0/orbs[o][1]for o in act];sw=sum(A);F=[];ac=0.0
 for w in A:ac+=w/sw;F.append(ac)
 h=[]
 for B in range(4):
  sr=random.Random(20261209+B);z=[]
  for rd in a:
   dr={}
   for _ in range(len(rd)):
    ci=min(H-1,bisect.bisect_left(F,sr.random()));nv=z12_add(dr.get(ci,(0,0,0,0)),U12[sr.randrange(12)])
    if z12_is_zero(nv):dr.pop(ci,None)
    else:dr[ci]=nv
   if len(dr)>=2:z.append(dr)
  h.append(_run_z12_filter_core(z,[0]*len(z),0,H,25,texc=-1)["k5_ub"])
 g=round(sum(h)/len(h),4);assert b["lost"]==0 and f["lost"]==0 and e["lost"]==0 and d["lost"]==0;assert b["N_l_eff"]<=f["N_l_eff"]and b["N_sw_entries"]<=f["N_sw_entries"]and b["k5_ub"]<8.30 and b["k5_ub"]<g;assert e["N_l_eff"]<=d["N_l_eff"]and e["N_sw_entries"]<=d["N_sw_entries"]and e["surp"]==6 and d["surp"]==6;return dict(B_FB=10000,rels_2core=len(a),orbits_2core=H,orbits_f=nf_a,orbits_g=ng_a,rk_M_2core=q,full_col_rank=(q==H),post_trim_rank_preserved_all=True,post_trim_texc6_dlp=n,mid_cols_omitted=j,W25_untrimmed=dict(full=b,proxy=f,full_nl_le_proxy_nl=(b["N_l_eff"]<=f["N_l_eff"]),nl_ratio=round(b["N_l_eff"]/f["N_l_eff"],4),ent_ratio=round(b["N_sw_entries"]/f["N_sw_entries"],4),syn_k5_ub_mean=g),W25_texc6=dict(full=e,proxy=d,full_nl_le_proxy_nl=(e["N_l_eff"]<=d["N_l_eff"]),nl_ratio=round(e["N_l_eff"]/d["N_l_eff"],4),ent_ratio=round(e["N_sw_entries"]/d["N_sw_entries"],4)))
from q15_exact_h5_diag import _cbrt_mod
def _sparse_rank_mod(rows_d,U,mod):
 cr=[set()for _ in range(U)];rs=[{c:v%mod for c,v in r.items()if v%mod}for r in rows_d];l=len;k=heapq.heappop;h=heapq.heappush
 for ri,rd in enumerate(rs):
  for c in rd:cr[c].add(ri)
 pq=[(l(cr[c]),c)for c in range(U)if cr[c]];heapq.heapify(pq);rk=0;j=[None]+[pow(x,-1,mod)for x in range(1,mod)]
 while pq:
  d0,c=k(pq);b=cr[c];d=l(b)
  if d==0 or d!=d0:continue
  if d==1:a=next(iter(b))
  else:
   a=-1;bl=10**9
   for ri in b:
    lr=l(rs[ri])
    if lr<bl:bl=lr;a=ri
  pr=rs[a];g=pr[c];assert g!=0;rk+=1;m=j[g]
  for cc in pr:cr[cc].discard(a)
  if b:
   f=set(pr);f.discard(c);po=[(cc,(pv*m)%mod)for cc,pv in pr.items()if cc!=c]
   for ri in list(b):
    e=rs[ri];i=e.pop(c);rg=e.get
    for cc,pv in po:
     ov=rg(cc)
     if ov is None:
      nv=(-i*pv)%mod
      if nv:cr[cc].add(ri);f.add(cc);e[cc]=nv
     else:
      nv=(ov-i*pv)%mod
      if nv:e[cc]=nv
      else:del e[cc];cr[cc].discard(ri);f.add(cc)
   for cc in f:
    lc=l(cr[cc])
    if lc:h(pq,(lc,cc))
   b.clear()
  else:
   for cc in pr:
    if cc!=c:
     lc=l(cr[cc])
     if lc:h(pq,(lc,cc))
 return rk
def verify_genuine_q15_filter_hx_live(toy,primes_upto,PHI15,y_pow_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,pgcd_mod,pmul_mod,prem_mod,u12_proxy=None,run_same_matrix=True,run_u32k=True):
 P0,R0,CHI=7,181,7;bO=y_pow_z(5);W2=y_pow_z(10);bR=[1,0,0,0,0,0,0,0];CG_EL=W2;CF_EL=mul_phi15_z(sub_phi15_z(bO,bR),W2);bp=next(w for w in range(2,P0)if(w*w+w+1)%P0==0);h_pi=pgcd_mod(PHI15,[-bp%P0,0,0,0,0,1],P0);assert len(h_pi)==5 and not any(prem_mod(sub_phi15_z(CF_EL,CG_EL),h_pi,P0));assert pow((bp*bp)%P0,(P0-1)//3,P0)==bp;bc=5
 def _is_cop(a8,b8,g0):
  if g0<=1:return True
  t=g0;dv=2
  while dv*dv<=t:
   if t%dv==0:
    while t%dv==0:t//=dv
    g1=pgcd_mod(a8,PHI15,dv)
    if len(g1)>1 and len(pgcd_mod(g1,b8,dv))>1:return False
   dv+=1 if dv==2 else 2
  if t>1:
   g1=pgcd_mod(a8,PHI15,t)
   if len(g1)>1 and len(pgcd_mod(g1,b8,t))>1:return False
  return True
 def _build_orbs(used_p):
  orbs=[];a={}
  for p in sorted(used_p):
   e15=(p-1)//15;g0=next(pow(g,e15,p)for g in range(2,p)if pow(pow(g,e15,p),3,p)!=1 and pow(pow(g,e15,p),5,p)!=1);yrs=[pow(g0,k,p)for k in(1,2,4,7,8,11,13,14)];w0=pow(yrs[0],5,p);w1=(w0*w0)%p;yw={w0:[ry for ry in yrs if pow(ry,5,p)==w0],w1:[ry for ry in yrs if pow(ry,5,p)==w1]}
   for sd,rfn in((0,lambda w:(w*w)%p),(1,lambda w:((w-1)*w*w)%p)):
    idp=set()
    for w in(w0,w1):
     rhs=rfn(w)
     if pow(rhs,(p-1)//3,p)==1:
      x=_cbrt_mod(rhs,p);w2p=(w*w)%p;x1,x2=(x*w)%p,(x*w2p)%p
      for ry in yw[w]:idp.update(((ry,x),(ry,x1),(ry,x2)))
    sn=set()
    for ry0,rx0 in sorted(idp):
     if(ry0,rx0)in sn:continue
     ob=[];cy,cx=ry0,rx0
     for _ in range(12):c2=(cy*cy)%p;c3=(c2*cy)%p;c4=(c2*c2)%p;c5=(c4*cy)%p;c6=(c3*c3)%p;c7=(c6*cy)%p;ob.append((cy,cx,(1,cy,c2,c3,c4,c5,c6,c7)));sn.add((cy,cx));cy,cx=c7,(cx*c5)%p
     g4=tuple((ob[j][0],ob[j][2],((j,ob[j][1]),(j+4,ob[j+4][1]),(j+8,ob[j+8][1])))for j in range(4));oid=len(orbs);orbs.append((sd,p,ob,g4));a.setdefault((sd,p),[]).append(oid)
  return orbs,a
 def _fac_z12(a8,b8,fs,sd,C_el,orbs,by_sp):
  row={};a0,a1,a2,a3,a4,a5,a6,a7=a8;b0,b1,b2,b3,b4,b5,b6,b7=b8
  for p,ev in fs:
   rem=ev
   for oid in by_sp.get((sd,p),()):
    for ry,pw,rxs in orbs[oid][3]:
     p1,p2,p3,p4,p5,p6,p7=pw[1],pw[2],pw[3],pw[4],pw[5],pw[6],pw[7];av=(a0+a1*p1+a2*p2+a3*p3+a4*p4+a5*p5+a6*p6+a7*p7)%p;bv=(b0+b1*p1+b2*p2+b3*p3+b4*p4+b5*p5+b6*p6+b7*p7)%p
     for k,rx in rxs:
      if(av-bv*rx)%p==0:
       vp=1
       if ev>1:
        mod=p;cy,cx=ry,rx
        for _ in range(1,ev):nm=mod*p;fy=sum(PHI15[j]*pow(cy,j,nm)for j in range(9))%nm;dfy=sum(j*PHI15[j]*pow(cy,j-1,p)for j in range(1,9))%p;cy=(cy-fy*pow(dfy,-1,p))%nm;rhs=sum(C_el[j]*pow(cy,j,nm)for j in range(8))%nm;cx=(cx-((pow(cx,3,nm)-rhs)%nm)*pow((3*cx*cx)%p,-1,p))%nm;mod=nm
        val=(sum(a8[j]*pow(cy,j,mod)for j in range(8))-sum(b8[j]*pow(cy,j,mod)for j in range(8))*cx)%mod;vp=0;tp=p
        while vp<ev and val%tp==0:vp+=1;tp*=p
       u=U12[(-k)%12];nv=row.get(oid,(0,0,0,0))
       for _ in range(vp):nv=z12_add(nv,u)
       if z12_is_zero(nv):row.pop(oid,None)
       else:row[oid]=nv
       rem-=vp
       if rem==0:break
     if rem==0:break
    if rem==0:break
   if rem!=0:return None
  return row
 def _alg_bridge_774():
  from q15_exact_h5_diag import _batch_gcd_pa,_brent,_prod,_fast_norm_q15,_PW1,_PW2;from verify_q15_descent import _is_prime,_mul_z,_sqr_z
  B_FB=150000;sa,sb,ed=toy["alg_774_ab"];al=[[ord(sa[i+j])-49 for j in range(8)]for i in range(0,len(sa),8)];bl=[[ord(sb[i+j])-49 for j in range(8)]for i in range(0,len(sb),8)];_nq=_fast_norm_q15;a3l=[_mul_z(_sqr_z(v),v)for v in al];nal=[abs(_nq(v))for v in al];b3l=[_mul_z(_sqr_z(v),v)for v in bl];nbl=[abs(_nq(v))for v in bl];cgbl=[_mul_z(CG_EL,v)for v in b3l];cfbl=[_mul_z(CF_EL,v)for v in b3l];I=[not any(prem_mod(v,h_pi,P0))for v in al];H=[not any(prem_mod(v,h_pi,P0))for v in bl];b=[];_gcd=math.gcd
  for bi,ds in enumerate(ed):
   acc=0
   for d in ds:acc+=d;b.append((al[acc],bl[bi],acc,bi))
  b.sort();assert len(b)==1028;y=[]
  for a8,b8,acc,bi in b:
   assert a8!=b8 and not(I[acc]and H[bi])and _is_cop(a8,b8,_gcd(nal[acc],nbl[bi]));a3,cgb3,cfb3=a3l[acc],cgbl[bi],cfbl[bi];ng=abs(_nq([a3[j]-cgb3[j]for j in range(8)]));nf=abs(_nq([a3[j]-cfb3[j]for j in range(8)]));assert ng>1 and nf>1 and ng%R0!=0 and nf%R0!=0;y.append(ng);y.append(nf)
  m=primes_upto(B_FB);ps_1=[p for p in m if p%15==1 and p!=R0];J=_prod([2,3,5]+[p for p in m if p<=256 and p%15 in(4,7,13)]);K=_prod([p for p in m if p>256 and p%15 in(4,7,13)]);P_1=_prod(ps_1);t_sm=[]
  for n in y:
   t=n;g=_gcd(t,J)
   while g>1:t//=g;g=_gcd(t,g)
   t_sm.append(t)
  F=_batch_gcd_pa(t_sm,K);q=[]
  for t,gv in zip(t_sm,F):
   while gv>1:t//=gv;gv=_gcd(t,gv)
   q.append(t)
  g_p1=_batch_gcd_pa(q,P_1)
  def fac_p1(t,g1):
   rem=t;g=g1
   while g>1:rem//=g;g=_gcd(rem,g)
   assert rem==1
   if g1==1:return[]
   ps=[];stk=[];rem_g=g1
   for PW in(_PW1,_PW2):
    gg=_gcd(rem_g,PW)
    if gg>1:rem_g//=gg;stk.append(gg)
    if rem_g==1:break
   if rem_g>1:stk.append(rem_g)
   while stk:
    x=stk.pop()
    if x==1:continue
    if x<=B_FB and _is_prime(x):ps.append(x)
    else:d=_brent(x);assert 1<d<x;stk.append(d);stk.append(x//d)
   out=[];r=t
   for p in sorted(ps):
    e=0
    while r%p==0:r//=p;e+=1
    out.append((p,e))
   assert r==1;return out
  fgs=[fac_p1(q[2*i],g_p1[2*i])for i in range(1028)];ffs=[fac_p1(q[2*i+1],g_p1[2*i+1])for i in range(1028)];orbs,C=_build_orbs({p for fs in fgs+ffs for p,_ in fs});A=[];l=set()
  for(a8,b8,_,_),fg,ff in zip(b,fgs,ffs):
   zg=_fac_z12(a8,b8,fg,0,CG_EL,orbs,C);zf=_fac_z12(a8,b8,ff,1,CF_EL,orbs,C);assert zg is not None and zf is not None;zrow=dict(zf)
   for o,zv in zg.items():zrow[o]=tuple(-x for x in zv)
   assert zrow;fo=min(zrow);inv0=pow(z12_eval_mod(zrow[fo],CHI,R0),-1,R0);sig=tuple(sorted((o,(z12_eval_mod(zv,CHI,R0)*inv0)%R0)for o,zv in zrow.items()));assert sig not in l;l.add(sig);A.append(zrow)
  act=sorted({o for r in A for o in r});om={o:i for i,o in enumerate(act)};U_a=len(act);nf_a=sum(1 for o in act if orbs[o][0]==1);ng_a=sum(1 for o in act if orbs[o][0]==0);f=[{om[o]:v for o,v in r.items()}for r in A];deg0=[0]*U_a
  for rd in f:
   for c in rd:deg0[c]+=1
  assert U_a==774 and len(f)==1028 and nf_a==358 and ng_a==416 and min(deg0)>=2 and _sparse_rank_mod([{0:0}],1,R0)==0;rk_M=_sparse_rank_mod([{c:ev for c,v in rd.items()for ev in(z12_eval_mod(v,CHI,R0),)if ev}for rd in f],U_a,R0);assert rk_M==U_a;G=sorted(deg0)[int(0.85*U_a)];mid_cols={c for c in range(U_a)if deg0[c]>=G};B=len(mid_cols);E=[{c:v for c,v in rd.items()if c not in mid_cols}for rd in f];D=[sum(1 for c in rd if c in mid_cols)for rd in f];a={}
  for z in(15,25,200):
   rf=_run_z12_filter_core(f,[0]*len(f),0,U_a,z,texc=6,return_live=True);lr_f=rf.pop("_live_rows");lc_f=rf.pop("_live_cols");cm_f={c:i for i,c in enumerate(lc_f)};sp_f=[{cm_f[c]:ev for c,v in rd.items()for ev in(z12_eval_mod(v,CHI,R0),)if ev}for rd in lr_f];rk_p=_sparse_rank_mod(sp_f,len(lc_f),R0);rk_pd=_rank_rows([[r.get(j,0)for j in range(len(lc_f))]for r in sp_f],R0);assert rk_p==rk_pd==len(lc_f)==rf["N_l_sparse"];rf["rk_M_post"]=rk_p;rf["rank_preserved"]=True;rp=_run_z12_filter_core(E,D,B,U_a,z,texc=6);assert rf["lost"]==0 and rp["lost"]==0 and rf["surp"]==6 and rp["surp"]==6 and rf["N_l_eff"]<=rp["N_l_eff"]and rf["N_sw_entries"]<=rp["N_sw_entries"];a[f"W{z}_texc6"]=dict(full=rf,proxy=rp,full_nl_le_proxy_nl=True,nl_ratio=round(rf["N_l_eff"]/rp["N_l_eff"],4),ent_ratio=round(rf["N_sw_entries"]/rp["N_sw_entries"],4))
  wts=[1.0/orbs[o][1]for o in act];sw=sum(wts);cum=[];ac=0.0
  for w in wts:ac+=w/sw;cum.append(ac)
  u=[];s=[]
  for sd_i in range(4):
   sr=random.Random(20261211+sd_i);M_s=[]
   for rd in f:
    dr={}
    for _ in range(len(rd)):
     ci=min(U_a-1,bisect.bisect_left(cum,sr.random()));nv=z12_add(dr.get(ci,(0,0,0,0)),U12[sr.randrange(12)])
     if z12_is_zero(nv):dr.pop(ci,None)
     else:dr[ci]=nv
    if len(dr)>=2:M_s.append(dr)
   rs=_run_z12_filter_core(M_s,[0]*len(M_s),0,U_a,200,texc=6);u.append(rs["exp_unit_hex6"]);s.append(rs["k5_ub"])
  k=round(sum(u)/4.0,5);h=round(sum(s)/4.0,4);assert a["W15_texc6"]["full"]["exp_unit_hex6"]>=0.91 and a["W15_texc6"]["full"]["k5_ub"]<9.22 and a["W25_texc6"]["full"]["exp_unit_hex6"]>=0.82 and a["W200_texc6"]["full"]["exp_unit_hex6"]>=0.82>0.815 and a["W200_texc6"]["full"]["exp_unit_hex6"]>k+0.30 and a["W200_texc6"]["full"]["k5_ub"]<h-4.0;a["W200_texc6"]["syn_exp_unit_mean"]=k;a["W200_texc6"]["syn_k5_ub_mean"]=h;return dict(B_FB=B_FB,rels_2core=len(f),orbits_2core=U_a,orbits_f=nf_a,orbits_g=ng_a,rk_M_2core=rk_M,full_col_rank=True,post_trim_rank_preserved_all=True,mid_cols_omitted=B,**a)
 P59=576460752303423811;cs=(P59-1)//15;cA=next(pow(g,cs,P59)for g in range(2,80)if pow(pow(g,cs,P59),3,P59)!=1 and pow(pow(g,cs,P59),5,P59)!=1);rp59=[[pow(pow(cA,k,P59),j,P59)for j in range(8)]for k in(1,2,4,7,8,11,13,14)]
 def _ev59(v):return tuple(sum(v[j]*pw[j]for j in range(8))%P59 for pw in rp59)
 def _collect_2core(B_FB,norm_lim):
  from verify_q15_descent import _mul_z as _mz,_sqr_z as _sz,_norm_q15 as _nq;from q15_exact_h5_diag import _batch_gcd_pa,_prod
  ps_1=[p for p in primes_upto(B_FB)if p%15==1 and p!=R0];h=[2,3,5]+[p for p in primes_upto(B_FB)if p%15 in(4,7,13)];P_van=_prod(h);P_1=_prod(ps_1);P_sm=_prod([p for p in h+ps_1 if p<=256]);P_sm_g=_prod([p for p in h+ps_1 if p<=256 and(p in(2,3,5)or p%9 in(1,8))]);P_tg=_prod([p for p in h+ps_1 if p<=64 and(p in(2,3,5)or p%9 in(1,8))]);P_tg2=P_sm_g//P_tg;z=_prod([p for p in h+ps_1 if p>256]);z_g=_prod([p for p in h+ps_1 if p>256 and p%9 in(1,8)]);_gcd=math.gcd
  pool=[[1 if j==i else 0 for j in range(8)]for i in range(8)]
  for i in range(8):
   for j in range(i+1,8):
    for s in(1,-1):v=[0]*8;v[i]=1;v[j]=s;pool.append(v)
  for i in range(8):
   for j in range(8):
    if i!=j:
     for s in(1,-1):v=[0]*8;v[i]=2;v[j]=s;pool.append(v)
  for i in range(8):
   for j in range(i+1,8):
    for k in range(j+1,8):
     for s1 in(1,-1):
      for s2 in(1,-1):
       v=[0]*8;v[i]=1;v[j]=s1;v[k]=s2
       if abs(_nq(v))<=norm_lim:pool.append(v)
  q=set();uniq=[]
  for v in pool:
   t=tuple(v)if v>=[-x for x in v]else tuple(-x for x in v)
   if t not in q:q.add(t);uniq.append(list(t))
  u=set();w=[]
  for v in uniq:
   best=None;cur=list(v)
   for _ in range(15):
    for s in(1,-1):
     t=tuple(s*x for x in cur)
     if best is None or t<best:best=t
    cur=_mz(cur,[0,1,0,0,0,0,0,0])
   if best not in u:u.add(best);w.append(v)
  assert all(sum(abs(x)for x in v)<=3 for v in uniq)
  B=[(v,_ev59(_mz(_sz(v),v)),abs(_nq(v)))for v in uniq];A=[(v,abs(_nq(v)),*_ev59(_mz(CG_EL,b3)),_ev59(_mz(CF_EL,b3)))for v in w for b3 in(_mz(_sz(v),v),)];raw=[];f=set();l=[];b=[];l1=[];_cga=l.append;_cra=b.append;_c1a=l1.append;oid=0
  for a8,ea,na in B:
   e0,e1,e2,e3,e4,e5,e6,e7=ea
   for b8,nb,g0,g1,g2,g3,g4,g5,g6,g7,ef in A:
    if a8==b8:continue
    ng=(e0-g0)*(e1-g1)%P59*(e2-g2)%P59*(e3-g3)%P59*(e4-g4)%P59*(e5-g5)%P59*(e6-g6)%P59*(e7-g7)%P59
    if ng<=1 or ng%R0==0:continue
    rem=ng;g=_gcd(rem,P_tg)
    while g>1:rem//=g;g=_gcd(rem,g)
    if rem>1:
     g=_gcd(rem,P_tg2)
     while g>1:rem//=g;g=_gcd(rem,g)
    oid+=1
    if rem==1:_c1a((oid,a8,b8,na,nb,ng,ea,ef))
    else:_cga((oid,a8,b8,na,nb,ng,ea,ef));_cra(rem)
  g_bg=_batch_gcd_pa(b,z_g);m=[];a=[];m1=[]
  for item,rem,gb in zip(l,b,g_bg):
   while gb>1:rem//=gb;gb=_gcd(rem,gb)
   if rem==1:_c1a(item)
  for oid,a8,b8,na,nb,ng,ea,ef in l1:
   nf=(ea[0]-ef[0])*(ea[1]-ef[1])%P59*(ea[2]-ef[2])%P59*(ea[3]-ef[3])%P59*(ea[4]-ef[4])%P59*(ea[5]-ef[5])%P59*(ea[6]-ef[6])%P59*(ea[7]-ef[7])%P59
   if nf<=1 or nf%R0==0:continue
   rf=nf;gf=_gcd(rf,P_sm)
   while gf>1:rf//=gf;gf=_gcd(rf,gf)
   if rf==1:m1.append((oid,a8,b8,na,nb,ng,nf))
   else:m.append((oid,a8,b8,na,nb,ng,nf));a.append(rf)
  g_bf=_batch_gcd_pa(a,z)
  def _fac_known(n):
   t=n;g=_gcd(t,P_van)
   while g>1:t//=g;g=_gcd(t,g)
   if t==1:return[]
   g1=_gcd(t,P_1);r=t;hits=[]
   for p in ps_1:
    if g1%p==0:
     g1//=p;e=0
     while r%p==0:r//=p;e+=1
     hits.append((p,e))
     if g1==1:break
   return hits if r==1 else None
  for item,rf,gbf in zip(m,a,g_bf):
   while gbf>1:rf//=gbf;gbf=_gcd(rf,gbf)
   if rf==1:m1.append(item)
  m1.sort(key=lambda x:x[0])
  for _,a8,b8,na,nb,ng,nf in m1:
   fg=_fac_known(ng);ff=_fac_known(nf)
   if fg is None or ff is None or(not fg and not ff):continue
   if not any(prem_mod(a8,h_pi,P0))and not any(prem_mod(b8,h_pi,P0)):continue
   if not _is_cop(a8,b8,_gcd(na,nb)):continue
   raw.append((a8,b8,fg,ff))
   for p,_ in fg:f.add(p)
   for p,_ in ff:f.add(p)
  orbs,y=_build_orbs(f);rels=[];c=set()
  for a8,b8,fg,ff in raw:
   zg=_fac_z12(a8,b8,fg,0,CG_EL,orbs,y);zf=_fac_z12(a8,b8,ff,1,CF_EL,orbs,y)
   if zg is None or zf is None:continue
   zrow=dict(zf)
   for o,zv in zg.items():zrow[o]=tuple(-x for x in zv)
   if not zrow:continue
   fo=min(zrow);inv0=pow(z12_eval_mod(zrow[fo],CHI,R0),-1,R0);sig=tuple(sorted((o,(z12_eval_mod(zv,CHI,R0)*inv0)%R0)for o,zv in zrow.items()))
   if sig in c:continue
   c.add(sig);rels.append((a8,b8,zrow,zf,zg))
  while True:
   deg={}
   for _,_,zr,_,_ in rels:
    for o in zr:deg[o]=deg.get(o,0)+1
   sing={o for o,d in deg.items()if d<2}
   if not sing:break
   rels=[r for r in rels if not(set(r[2])&sing)]
  act=sorted({o for _,_,zr,_,_ in rels for o in zr});return rels,orbs,act,sum(1 for o in act if orbs[o][0]==1),sum(1 for o in act if orbs[o][0]==0)
 rels,orbs,act,bB,bA=_collect_2core(2000,220);assert len(rels)>=30 and len(act)>=24 and bB>=10 and bA>=10;r0sq=R0*R0;M=[s for s in range(2,R0)if pow(s,15,R0)==1 and pow(s,5,R0)!=1 and pow(s,3,R0)!=1];aB=[(s-(sum(PHI15[j]*pow(s,j,r0sq)for j in range(9))%r0sq)*pow(sum(j*PHI15[j]*pow(s,j-1,R0)for j in range(1,9))%R0,-1,R0))%r0sq for s in M];bu=[]
 for idx,s in enumerate(M):
  cm=[1];bF=1
  for j,sj in enumerate(M):
   if j!=idx:cm=pmul_mod(cm,[-sj%R0,1],R0);bF=(bF*(s-sj))%R0
  cu=pow(bF,-1,R0);p8=[(x*cu)%R0 for x in cm];p8+=[0]*(8-len(p8));bu.append(p8)
 Z=[pow(CHI,(-t)%12,R0)for t in range(12)];s2_pows=[[pow(s2,j,r0sq)for j in range(8)]for s2 in aB];bz=[y_pow_z(k)for k in range(15)];P_crt=[]
 for k in range(3):
  pk=[]
  for ec in bu:
   acc=[0]*8;a=list(ec)
   for t in range(12):
    wt=Z[t];bK=mul_phi15_z(a,bz[(bc*t*k)%15])
    for j in range(8):acc[j]=(acc[j]+wt*bK[j])%R0
    bD=[0]*8
    for j,cj in enumerate(a):
     if cj:
      bP=bz[(7*j)%15]
      for ii in range(8):bD[ii]=(bD[ii]+cj*bP[ii])%R0
    a=bD
   pk.append(tuple(acc))
  P_crt.append(pk)
 _ebits=tuple(ch=="1"for ch in bin(R0**3-1)[3:]);_c0_cache={}
 def sm_3(a8,b8,C_el):
  ck=tuple(C_el);c0s=_c0_cache.get(ck)
  if c0s is None:c0s=tuple((C_el[0]*spw[0]+C_el[1]*spw[1]+C_el[2]*spw[2]+C_el[3]*spw[3]+C_el[4]*spw[4]+C_el[5]*spw[5]+C_el[6]*spw[6]+C_el[7]*spw[7])%r0sq for spw in s2_pows);_c0_cache[ck]=c0s
  proj=[0]*24
  for ci,(spw,c0)in enumerate(zip(s2_pows,c0s)):
   ac=(a8[0]*spw[0]+a8[1]*spw[1]+a8[2]*spw[2]+a8[3]*spw[3]+a8[4]*spw[4]+a8[5]*spw[5]+a8[6]*spw[6]+a8[7]*spw[7])%r0sq;b1=(-(b8[0]*spw[0]+b8[1]*spw[1]+b8[2]*spw[2]+b8[3]*spw[3]+b8[4]*spw[4]+b8[5]*spw[5]+b8[6]*spw[6]+b8[7]*spw[7]))%r0sq;p0,p1,p2=ac,b1,0
   for bit in _ebits:
    p0,p1,p2=(p0*p0+c0*(2*p1*p2))%r0sq,(2*p0*p1+c0*p2*p2)%r0sq,(2*p0*p2+p1*p1)%r0sq
    if bit:p0,p1,p2=(p0*ac+c0*p2*b1)%r0sq,(p1*ac+p0*b1)%r0sq,(p2*ac+p1*b1)%r0sq
   for k,pv in((0,(p0-1)%r0sq),(1,p1),(2,p2)):
    qk=(pv//R0)%R0
    if qk:
     pc=P_crt[k][ci];o=k*8
     for j in range(8):proj[o+j]=(proj[o+j]+qk*pc[j])%R0
  return proj
 cg=[sm_3(a8,b8,CF_EL)for a8,b8,_,_,_ in rels];cf=[sm_3(a8,b8,CG_EL)for a8,b8,_,_,_ in rels];aC=random.Random(20261121);Wf=[aC.randrange(R0)for _ in range(24)];Wg=[aC.randrange(R0)for _ in range(24)];s_sm=2;z=[[sum(Wf[k]*cg[ri][k]for k in range(24))%R0,(-sum(Wg[k]*cf[ri][k]for k in range(24)))%R0]for ri in range(len(rels))];om={o:i for i,o in enumerate(act)};V=len(act)+s_sm;am=[]
 for ri,(_,_,zr,_,_)in enumerate(rels):
  r=[0]*V
  for o,zv in zr.items():r[om[o]]=z12_eval_mod(zv,CHI,R0)
  r[-2]=z[ri][0];r[-1]=z[ri][1];am.append(r)
 O=_rank_rows([r[:len(act)]for r in am],R0);P,ao=_right_nullspace(am,V,R0);assert O==len(act)and P==V-1 and len(ao)==1;bT=[dict(r[2])for r in rels];ce=[list(s)for s in z];al=[True]*len(bT);cr={c:set()for c in act}
 for ri,rd in enumerate(bT):
  for c in rd:cr[c].add(ri)
 q=len(act);f=[];af=max(12,q-10);pq=[(len(cr[c]),c)for c in act if 1<=len(cr[c])<=14];heapq.heapify(pq)
 while pq and sum(1 for c in act if cr[c])>af:
  d0,c=heapq.heappop(pq);d=len(cr[c])
  if d==0 or d!=d0 or d>14:continue
  if d==1:
   ri=next(iter(cr[c]))
   if al[ri]and bT[ri].get(c)in U12_SET and all(len(cr[cc])>=2 for cc in bT[ri]if cc!=c):
    f.append((c,dict(bT[ri]),list(ce[ri])));al[ri]=False
    for cc in list(bT[ri]):
     cr[cc].discard(ri)
     if 1<=len(cr[cc])<=14:heapq.heappush(pq,(len(cr[cc]),cc))
    bT[ri].clear()
   continue
  cb=None;pw=10**9
  for ri in sorted(cr[c]):
   if bT[ri][c]in U12_SET:
    rw=sum(_vinfo(v)[0]for v in bT[ri].values())
    if rw<pw:pw=rw;cb=ri
  if cb is None:continue
  pr=bT[cb];bM=U12_INV[pr[c]];co=ce[cb];bQ=[ri for ri in sorted(cr[c])if ri!=cb];ok=True;up=[];cn={cc:1 for cc in pr if cc!=c}
  for ri in bQ:
   fc=z12_mul(bT[ri][c],bM);cv=z12_eval_mod(fc,CHI,R0);nr=dict(bT[ri])
   for cc,pv in pr.items():
    bN=cc in bT[ri];nv=z12_sub(nr.get(cc,(0,0,0,0)),z12_mul(fc,pv))
    if z12_is_zero(nv):
     nr.pop(cc,None)
     if cc!=c and bN:cn[cc]=cn.get(cc,0)+1
    elif z12_maxabs(nv)>255:ok=False;break
    else:
     nr[cc]=nv
     if cc!=c and not bN:cn[cc]=cn.get(cc,0)-1
   if not ok:break
   bE=[(ce[ri][s]-cv*co[s])%R0 for s in range(s_sm)];up.append((ri,nr,bE))
  if ok and any(len(cr[cc])<=d1 for cc,d1 in cn.items()if d1>0):ok=False
  if not ok:continue
  f.append((c,dict(pr),list(co)));al[cb]=False
  for cc in list(pr):cr[cc].discard(cb)
  bT[cb].clear()
  for ri,nr,bE in up:
   aE=set(bT[ri]);aF=set(nr)
   for cc in aE-aF:cr[cc].discard(ri)
   for cc in aF-aE:cr[cc].add(ri)
   bT[ri]=nr;ce[ri]=bE
  for cc in set(pr)|{k for _,nr,_ in up for k in nr}:
   if 1<=len(cr[cc])<=14:heapq.heappush(pq,(len(cr[cc]),cc))
 C=sorted(c for c in act if cr[c]);Q=q-(len(C)+len(f));assert Q==0 and len(f)>=6;bU=[ri for ri in range(len(bT))if al[ri]and bT[ri]];ae=sum(len(bT[ri])for ri in bU);U=sum(1 for ri in bU for v in bT[ri].values()if v in U12_SET);l=U/max(1,ae);J=l*7.65+(1.0-l)*22.0;assert J<10.5;N=len(C);D=N+s_sm;assert len(bU)>=D;bh={c:j for j,c in enumerate(C)};bW=[]
 for ri in bU:
  r=[0]*D
  for c,zv in bT[ri].items():r[bh[c]]=z12_eval_mod(zv,CHI,R0)
  for s in range(s_sm):r[N+s]=ce[ri][s]
  bW.append(r)
 bX=len(bU)-D;assert bX>=1;au=random.Random(20261129);cz=[[au.getrandbits(60)%R0 for _ in range(bX)]for _ in range(D)];A_live=[[(bW[i][j]+sum(cz[i][k]*bW[D+k][j]for k in range(bX)))%R0 for j in range(D)]for i in range(D)];Mc=[[A_live[i][j]for i in range(D)]for j in range(N)];S=[[A_live[i][N+t]for i in range(D)]for t in range(s_sm)];rM=_rank_rows(Mc,R0);rA=_rank_rows(A_live,R0);assert rM==N and rA==D-1;ct=[[au.getrandbits(60)%R0 for _ in range(bX)]for _ in range(D)];A_sc=[[(bW[i][j]+sum(ct[i][k]*bW[D+k][j]for k in range(bX)))%R0 for j in range(D)]for i in range(D)];aO=_rank_rows([[A_sc[i][j]for i in range(D)]for j in range(N)],R0);aR=_rank_rows(A_sc,R0);assert aO==N and aR==D-1
 def _op_sc(x):return[sum(A_sc[i][j]*x[j]for j in range(N))%R0 for i in range(D)]
 aJ=random.Random(20261122);av,aX=6,4;bk=-(-D//aX)+1;bj=-(-D//av)+1;bo=[[A_sc[i][N+t]for i in range(D)]for t in range(s_sm)];a9=[bo[t]for t in range(s_sm)]+[_op_sc([aJ.randrange(R0)for _ in range(N)])for _ in range(aX-s_sm)];ba=[];aK=[a9];L=[_op_sc(y[:N])for y in a9]
 for _ in range(bk):ba.extend(L);aK.append(L);L=[_op_sc(y[:N])for y in L]
 aQ=_rank_rows(ba,R0);aw=list(range(N));aJ.shuffle(aw);ab=[[]for _ in range(av)]
 for j,c in enumerate(aw):ab[j%av].append(c)
 for t in range(s_sm):ab[t%av].append(N+t)
 ak=[[(aJ.randrange(R0)if c in set(b)else 0)for c in range(D)]for b in ab];aL=[]
 for _ in range(bj):aL.extend(ak);ak=[[sum(r[i]*A_sc[i][k]for i in range(D))%R0 if k<N else 0 for k in range(D)]for r in ak]
 bZ=[col for blk in aK for col in blk];aP,_=_right_nullspace([[sum(r[i]*bZ[c][i]for i in range(D))%R0 for c in range(len(bZ))]for r in aL],len(bZ),R0);assert aQ==N and aP==D-1
 def op(x):return[sum(A_live[i][j]*x[j]for j in range(N))%R0 for i in range(D)]
 g=random.Random(20261121);m,n=6,4;d=-(-D//n)+1;e=-(-D//m)+1;cd=[[g.randrange(R0)for _ in range(N)]for _ in range(n-s_sm)];Y=[S[t]for t in range(s_sm)]+[op(zc)for zc in cd];Bv=lambda y:op(y[:N]);aM=[];aj=[Y];cur=[Bv(y)for y in Y]
 for _ in range(d):aM.extend(cur);aj.append(cur);cur=[Bv(y)for y in cur]
 rC=_rank_rows(aM,R0)
 def Xof(onepad):
  idx=list(range(N));g.shuffle(idx);blk=[[]for _ in range(m)]
  for j,c in enumerate(idx):blk[j%m].append(c)
  for t in range(s_sm):blk[0 if onepad else t%m].append(N+t)
  return[[(g.randrange(R0)if c in set(b)else 0)for c in range(D)]for b in blk]
 def build_Oe(X):
  Ok=[];Xi=[r[:]for r in X]
  for _ in range(e):Ok.extend(Xi);Xi=[[sum(r[i]*A_live[i][k]for i in range(D))%R0 if k<N else 0 for k in range(D)]for r in Xi]
  return Ok
 ad=build_Oe(Xof(False));bd=build_Oe(Xof(True));ag=_rank_rows(ad,R0);an=_rank_rows(bd,R0);rO=_rank_rows([[sum(r[i]*A_live[i][k]for i in range(D))%R0 for k in range(D)]for r in ad],R0);b9=[col for blk in aj for col in blk];be=[[sum(r[i]*b9[c][i]for i in range(D))%R0 for c in range(len(b9))]for r in ad];rH,cp=_right_nullspace(be,len(b9),R0);assert rC==N and ag==D and an<D and rO==D-1 and rH==D-1;ap=next((fv for fv in cp if any(fv[:s_sm])),None);assert ap is not None;bY=ap[:s_sm];cq=ap[s_sm:n];acc=[0]*D
 for i in range(d,0,-1):fi=ap[i*n:(i+1)*n];yi=[sum(Y[t][r]*fi[t]for t in range(n))%R0 for r in range(D)];acc=[(Bv(acc)[r]+yi[r])%R0 for r in range(D)]if i<d else yi
 bf=[(acc[j]+sum(cd[t][j]*cq[t]for t in range(n-s_sm)))%R0 for j in range(N)];ca={C[j]:bf[j]for j in range(N)}
 for aD,bC,co in reversed(f):
  bg=z12_eval_mod(bC[aD],CHI,R0);aG=sum(co[s]*bY[s]for s in range(s_sm))%R0
  for cc,zv in bC.items():
   if cc!=aD:aG=(aG+z12_eval_mod(zv,CHI,R0)*ca[cc])%R0
  ca[aD]=(-pow(bg,-1,R0)*aG)%R0
 _h0,_h1,_h2,_h3=h_pi[:4]
 def fp4_add(a,b):return((a[0]+b[0])%P0,(a[1]+b[1])%P0,(a[2]+b[2])%P0,(a[3]+b[3])%P0)
 def fp4_sub(a,b):return((a[0]-b[0])%P0,(a[1]-b[1])%P0,(a[2]-b[2])%P0,(a[3]-b[3])%P0)
 def fp4_mul(a,b):
  a0,a1,a2,a3=a;b0,b1,b2,b3=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a1*b3+a2*b2+a3*b1;c5=a2*b3+a3*b2;c6=a3*b3;v=c6%P0
  if v:c2-=v*_h0;c3-=v*_h1;c4-=v*_h2;c5-=v*_h3
  v=c5%P0
  if v:c1-=v*_h0;c2-=v*_h1;c3-=v*_h2;c4-=v*_h3
  v=c4%P0
  if v:c0-=v*_h0;c1-=v*_h1;c2-=v*_h2;c3-=v*_h3
  return(c0%P0,c1%P0,c2%P0,c3%P0)
 def fp4_pow(a,e):
  res,b=(1,0,0,0),tuple(a)
  while e:
   if e&1:res=fp4_mul(res,b)
   e>>=1
   if e:b=fp4_mul(b,b)
  return res
 w4=fp4_pow((0,1,0,0),5);w4_2=fp4_mul(w4,w4);uw2=w4_2;bV=[fp4_pow(tuple(1 if j==i else 0 for j in range(4)),P0)for i in range(4)];_fr0,_fr1,_fr2,_fr3=tuple(tuple(bV[i][j]for i in range(4))for j in range(4))
 def frob4(a):a0,a1,a2,a3=a;return((a0*_fr0[0]+a1*_fr0[1]+a2*_fr0[2]+a3*_fr0[3])%P0,(a0*_fr1[0]+a1*_fr1[1]+a2*_fr1[2]+a3*_fr1[3])%P0,(a0*_fr2[0]+a1*_fr2[1]+a2*_fr2[2]+a3*_fr2[3])%P0,(a0*_fr3[0]+a1*_fr3[1]+a2*_fr3[2]+a3*_fr3[3])%P0)
 cw=[frob4(c)for c in bV];_f20,_f21,_f22,_f23=tuple(tuple(cw[i][j]for i in range(4))for j in range(4))
 def frob4_2(a):a0,a1,a2,a3=a;return((a0*_f20[0]+a1*_f20[1]+a2*_f20[2]+a3*_f20[3])%P0,(a0*_f21[0]+a1*_f21[1]+a2*_f21[2]+a3*_f21[3])%P0,(a0*_f22[0]+a1*_f22[1]+a2*_f22[2]+a3*_f22[3])%P0,(a0*_f23[0]+a1*_f23[1]+a2*_f23[2]+a3*_f23[3])%P0)
 def fp4_inv(a):a1=frob4(a);a2=frob4(a1);a3=frob4(a2);p3=fp4_mul(a1,fp4_mul(a2,a3));inv=pow(fp4_mul(a,p3)[0],-1,P0);return((p3[0]*inv)%P0,(p3[1]*inv)%P0,(p3[2]*inv)%P0,(p3[3]*inv)%P0)
 def fp12_mul(A,B):a0,a1,a2=A;b0,b1,b2=B;v0=fp4_mul(a0,b0);v1=fp4_mul(a1,b1);v2=fp4_mul(a2,b2);t0=fp4_sub(fp4_sub(fp4_mul(fp4_add(a1,a2),fp4_add(b1,b2)),v1),v2);t1=fp4_sub(fp4_sub(fp4_mul(fp4_add(a0,a1),fp4_add(b0,b1)),v0),v1);t2=fp4_sub(fp4_sub(fp4_mul(fp4_add(a0,a2),fp4_add(b0,b2)),v0),v2);return(fp4_add(v0,fp4_mul(uw2,t0)),fp4_add(t1,fp4_mul(uw2,v2)),fp4_add(t2,v1))
 def fp12_pow(A,e):
  res,b=((1,0,0,0),(0,0,0,0),(0,0,0,0)),A
  while e:
   if e&1:res=fp12_mul(res,b)
   e>>=1
   if e:b=fp12_mul(b,b)
  return res
 def fp12_frob(A):return(frob4(A[0]),fp4_mul(frob4(A[1]),w4),fp4_mul(frob4(A[2]),w4_2))
 bw=((0,0,0,0),(1,0,0,0),(1,0,0,0));_,_w2a,_w2b=fp12_frob(fp12_frob(bw))
 def fp12_f2(A):return(frob4_2(A[0]),fp4_mul(frob4_2(A[1]),_w2a),fp4_mul(frob4_2(A[2]),_w2b))
 _,_w4a,_w4b=fp12_f2(fp12_f2(bw))
 def fp12_f4(A):return(A[0],fp4_mul(A[1],_w4a),fp4_mul(A[2],_w4b))
 _,_w6a,_w6b=fp12_f2(fp12_f4(bw))
 def fp12_f6(A):return(frob4_2(A[0]),fp4_mul(frob4_2(A[1]),_w6a),fp4_mul(frob4_2(A[2]),_w6b))
 def fp12_inv(A):A4=fp12_f4(A);A8=fp12_f4(A4);adj=fp12_mul(A4,A8);inv4=fp4_inv(fp12_mul(A,adj)[0]);return(fp4_mul(adj[0],inv4),fp4_mul(adj[1],inv4),fp4_mul(adj[2],inv4))
 cof=(P0**4-P0**2+1)//R0
 def to_GT(A):
  e6=fp12_f6(A);ez=fp12_mul(e6,fp12_inv(A));x=fp12_mul(fp12_f2(ez),ez)
  if cof==13:x2=fp12_mul(x,x);x4=fp12_mul(x2,x2);return fp12_mul(fp12_mul(x4,x4),fp12_mul(x4,x))
  return fp12_pow(x,cof)
 bb=to_GT(((3,1,0,0),(2,0,P0-1,0),(0,5,0,0)));m_bs=31;n_gs=R0//m_bs+2;bs_map={};cur=((1,0,0,0),(0,0,0,0),(0,0,0,0))
 for j in range(m_bs):bs_map[cur]=j;cur=fp12_mul(cur,bb)
 Gm_inv=fp12_inv(fp12_pow(bb,m_bs));_z4=(0,0,0,0)
 def dlog_GT(a8,b8):
  ar=prem_mod(a8,h_pi,P0);ar+=[0]*(4-len(ar));br=prem_mod([-x for x in b8],h_pi,P0);br+=[0]*(4-len(br));c=to_GT((tuple(ar),tuple(br),_z4))
  for i in range(n_gs):
   j=bs_map.get(c)
   if j is not None:return(i*m_bs+j)%R0
   c=fp12_mul(c,Gm_inv)
  raise RuntimeError("BSGS failed")
 ai=None;aa=W=aS=0
 for ri,(a8,b8,zr,zf,zg)in enumerate(rels):
  vf=(sum(z12_eval_mod(zv,CHI,R0)*ca[c]for c,zv in zf.items())+z[ri][0]*bY[0])%R0;vg=(sum(z12_eval_mod(zv,CHI,R0)*ca[c]for c,zv in zg.items())-z[ri][1]*bY[1])%R0;assert vf==vg;dl=dlog_GT(a8,b8)
  if dl!=0:
   aS+=1
   if ai is None:ai=(vf*pow(dl,-1,R0))%R0
  if ai is not None:
   if vf==(ai*dl)%R0:aa+=1
   if vg==(ai*dl)%R0:W+=1
 assert ai is not None and ai!=0 and aa==len(rels)and W==len(rels);assert(P0**12-1)%R0==0;ax=(P0**12-1)//R0;assert math.gcd(R0,ax)==1
 def _rel_to_GT(a8_,b8_):ar_=prem_mod(a8_,h_pi,P0);ar_+=[0]*(4-len(ar_));br_=prem_mod([-x for x in b8_],h_pi,P0);br_+=[0]*(4-len(br_));return to_GT((tuple(ar_),tuple(br_),_z4))
 H=[(sum(z12_eval_mod(zv,CHI,R0)*ca[c]for c,zv in zg.items())-z[ri][1]*bY[1])%R0 for ri,(_,_,_,_,zg)in enumerate(rels)];K=[i for i,v in enumerate(H)if v!=0];assert len(K)>=4;bG,by,bx=K[0],K[1],K[-1];E=_rel_to_GT(rels[bG][0],rels[bG][1]);bJ=(ax*H[bG])%R0;aY=((1,0,0,0),(0,0,0,0),(0,0,0,0));assert E!=aY and fp12_pow(E,R0)==aY and bJ!=0;bI,bH=37,113;aI=_rel_to_GT(rels[by][0],rels[by][1]);aH=_rel_to_GT(rels[bx][0],rels[bx][1]);aZ=fp12_mul(aI,fp12_pow(E,(R0-bI)%R0));a_=fp12_mul(aH,fp12_pow(E,(R0-bH)%R0));assert fp12_mul(aZ,fp12_pow(E,bI))==aI and fp12_mul(a_,fp12_pow(E,bH))==aH;bm=(ax*H[by])%R0;bn=(ax*H[bx])%R0;T=(bm-bI*bJ)%R0;az=(bn-bH*bJ)%R0;assert T!=0;ah=(az*pow(T,-1,R0))%R0;assert fp12_pow(aZ,ah)==a_;aN=[1.0/orbs[o][1]for o in act];bL=sum(aN);aT=[];aU=0.0
 for w in aN:aU+=w/bL;aT.append(aU)
 aA=[];bq=[]
 for sd_i in range(4):
  sr=random.Random(20261121+100+sd_i);bS=[]
  for _,_,zr,_,_ in rels:
   bt={}
   for _ in range(len(zr)):
    ci=act[min(len(act)-1,bisect.bisect_left(aT,sr.random()))];nv=z12_add(bt.get(ci,(0,0,0,0)),U12[sr.randrange(12)])
    if z12_is_zero(nv):bt.pop(ci,None)
    else:bt[ci]=nv
   if len(bt)>=2:bS.append(bt)
  sc={c:set()for c in act};cl=[True]*len(bS)
  for ri,rd in enumerate(bS):
   for c in rd:sc[c].add(ri)
  for c in sorted(act,key=lambda cc:len(sc[cc])):
   if len(sc[c])!=2:continue
   r1,r2=sorted(sc[c])
   if not(cl[r1]and cl[r2])or bS[r1].get(c)not in U12_SET:continue
   fc=z12_mul(bS[r2][c],U12_INV[bS[r1][c]])
   for cc,pv in list(bS[r1].items()):
    nv=z12_sub(bS[r2].get(cc,(0,0,0,0)),z12_mul(fc,pv))
    if z12_is_zero(nv):bS[r2].pop(cc,None);sc[cc].discard(r2)
    else:bS[r2][cc]=nv;sc[cc].add(r2)
   cl[r1]=False
   for cc in list(bS[r1]):sc[cc].discard(r1)
  st=sum(len(bS[ri])for ri in range(len(bS))if cl[ri]);su=sum(1 for ri in range(len(bS))if cl[ri]for v in bS[ri].values()if v in U12_SET);bs=su/max(1,st);aA.append(bs);bq.append(bs*7.65+(1.0-bs)*22.0)
 G=None;h=None;F=None;at=None;aq=None
 if run_same_matrix:
  G=_same_matrix_full_vs_proxy_z12(U=1024,seed=20261121,W_lim=60);h={"U1024_W60":G};R=G["full_entries_over_proxy_entries"]
  ay=((4096,200),(8192,200),(16384,200))if run_u32k else((4096,200),(8192,200))
  for aW,aV in ay:I=_same_matrix_full_vs_proxy_z12(U=aW,seed=20261121,W_lim=aV);assert I["full_nl_le_proxy_nl"]and I["full_fvs_le_proxy_fvs"]and I["full_explicit"]["lost"]==0 and I["proxy_same_matrix"]["lost"]==0 and I["full_explicit"]["surp"]==6 and I["proxy_same_matrix"]["surp"]==6;assert I["full_entries_over_proxy_entries"]<R;R=I["full_entries_over_proxy_entries"];h[f"U{aW}_W{aV}"]=I
  F=same_matrix_coupled_2d_np_live(log2U=16,seed=1,W_lim=200);at=_alg_bridge_177_from_2core(*_collect_2core(10000,600),CHI,R0,sm_fn=sm_3,dlog_fn=dlog_GT,CF_EL=CF_EL,CG_EL=CG_EL,Wf=Wf,Wg=Wg);aq=_alg_bridge_774()
 return dict(tower="unscreened_zero_oracle_2sided_Q15_p7_r181_chi7",polys="g=X^3-w^2, f=X^3-(w-1)*w^2 (congruent mod pi=(7,h_pi), non-isomorphic N(w-1)=3)",oracle_free_matrix_filter_solver=True,bad_cols_screened=0,rref_row_selection=False,rels_2core=len(rels),orbits_2core=q,orbits_f=bB,orbits_g=bA,rk_M_2core=O,rk_A_2core=P,nullity_2core=len(ao),merged_pivots=len(f),live_cols=N,cols_2core_lost=Q,s_sm=s_sm,cb_zero_drop_rows_retained=len(bU),cb_dropped_rows=0,cb_extra_rows_folded=bX,gen_exp_unit=round(l,4),gen_k5_hex6=round(J,3),syn_matched_exp_unit=round(sum(aA)/4.0,4),syn_matched_k5_hex6=round(sum(bq)/4.0,3),bw_rank_Cd=rC,bw_rank_Oe_good=ag,bw_rank_Oe_bad=an,bw_rank_OeA=rO,bw_rank_H=rH,cb_draw2_rank_M=aO,cb_draw2_rank_A=aR,cb_draw2_bw_Cd=aQ,cb_draw2_bw_H=aP,cb_zero_drop_rank_and_bw_preserved=True,
 posthoc_bsgs_lam=ai,posthoc_bsgs_nz_dlogs=aS,posthoc_exact_f=aa,gamma0_blind_unblind_lambda_cancel_ok=True,posthoc_exact_g=W,posthoc_total_rels=len(rels),same_matrix_full_vs_proxy=G,same_matrix_full_vs_proxy_ladder=h,same_matrix_coupled_2d_np_u16=F,genuine_alg_177=at,genuine_alg_774=aq,checks_ok=True,)
def check_sigmaB_exactness_live(build_G1w,build_WS_1w,mat_mul,M_1W,norm_q15_z,U_BLS):
 import struct;G=build_G1w();W,S=build_WS_1w();sp=math.sumprod
 def _mk_mv(M):
  r0,r1,r2,r3,r4,r5,r6,r7=(tuple(row)for row in M)
  return lambda v:(sp(r0,v),sp(r1,v),sp(r2,v),sp(r3,v),sp(r4,v),sp(r5,v),sp(r6,v),sp(r7,v))
 a1=_mk_mv(W);aB=_mk_mv(S);a4=tuple(tuple(r)for r in G);g0,g1,g2,g3,g4,g5,g6,g7=a4
 def q_1w(v):return v[0]*sp(g0,v)+v[1]*sp(g1,v)+v[2]*sp(g2,v)+v[3]*sp(g3,v)+v[4]*sp(g4,v)+v[5]*sp(g5,v)+v[6]*sp(g6,v)+v[7]*sp(g7,v)
 I8=[[1 if i==j else 0 for j in range(8)]for i in range(8)];G12_6=[];Z=I8
 for _ in range(4):
  a6=Z
  for _ in range(3):assert all(a6[i][j]==0 for i in range(2,8)for j in range(2));G12_6.append(tuple(tuple(row[2:])for row in a6[2:]));a6=mat_mul(W,a6)
  Z=mat_mul(S,Z)
 assert len(G12_6)==12
 def in_D12(b):
  U=b[2]-b[4]-b[6];V=b[3]-b[5]-b[7]
  if U==0 and V==0:
   t=tuple(b[2:])
   if not any(t):return False
   return t==min(tuple(sp(row,t)for row in M6)for M6 in G12_6)
  if not(U>V and V>=0):return False
  if b[2]!=0 or b[3]!=0:return(b[2]>0)or(b[2]==0 and b[3]>0)
  d1x,d1y=b[4]-b[6],b[5]-b[7]
  if d1x!=0 or d1y!=0:return(d1x>0)or(d1x==0 and d1y>0)
  return False
 R=[[0.0]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i+1):s=sum(R[k][i]*R[k][j]for k in range(j));R[j][i]=math.sqrt(G[i][i]-s)if i==j else(G[i][j]-s)/R[j][j]
 Rtail=[tuple(R[k][k+1:])for k in range(8)];Rkk=[R[k][k]for k in range(8)];iRkk=[1.0/x for x in Rkk];pts=[];cur=[0]*8;_sqrt=math.sqrt;_ceil=math.ceil;_floor=math.floor
 def fp_rec(k,rem):
  s=sp(Rtail[k],cur[k+1:])if k<7 else 0.0;d=Rkk[k];id_=iRkk[k];rad=_sqrt(rem if rem>0.0 else 0.0)*id_;ctr=-s*id_;lo=_ceil(ctr-rad-1e-11);hi=_floor(ctr+rad+1e-11)
  if k==0:
   for v in range(lo,hi+1):
    cur[0]=v;q=q_1w(cur)
    if 0<q<=30:pts.append(tuple(cur))
  else:
   for v in range(lo,hi+1):
    cur[k]=v;diff=d*v+s;nrem=rem-diff*diff
    if nrem>=-1e-9:fp_rec(k-1,nrem)
 fp_rec(7,30.0);aC=set();D=K=aH=J=0
 for b in pts:
  if b in aC:continue
  a7=set();cs=b
  for _ in range(4):
   cw=cs
   for _ in range(3):a7.add(cw);cw=a1(cw)
   cs=aB(cs)
  aC|=a7
  if len(a7)==12:
   D+=1;h=sum(1 for x in a7 if in_D12(x))
   if h==1:K+=1
   elif h>1:aH+=1
   else:J+=1
 assert aH==0 and J==0 and len(pts)==2940 and D==239 and K==239
 def _pows_1w(s,p):s3=pow(s,3,p);s5=pow(s,5,p);s6=(s3*s3)%p;s9=(s6*s3)%p;return(1,s5,s3,(s3*s5)%p,s6,(s6*s5)%p,s9,(s9*s5)%p)
 def eval_1w_pows(v,pw,p):return(v[0]*pw[0]+v[1]*pw[1]+v[2]*pw[2]+v[3]*pw[3]+v[4]*pw[4]+v[5]*pw[5]+v[6]*pw[6]+v[7]*pw[7])%p
 a9=random.Random(20261119);aY,aX=80.0,70.0;ae=(1.00,1.50,2.00);a=[];a8=set()
 while len(a)<40:
  v0=[a9.randint(-2,2)for _ in range(8)]
  if not any(v0):continue
  v1=aB(v0);v2=aB(v1);v3=aB(v2);a7=[tuple(x)for x in(v0,v1,v2,v3)]
  if len(set(a7))!=4 or any(x in a8 for x in a7):continue
  qa=q_1w(v0)/aY;aT=[sum(M_1W[i][j]*v0[j]for j in range(8))for i in range(8)];az=abs(norm_q15_z(aT));aU=(az&-az).bit_length()-1 if az else 8;cls=0 if aU==0 else(1 if aU==4 else 2)
  for ba in(v1,v2,v3):aW=[sum(M_1W[i][j]*ba[j]for j in range(8))for i in range(8)];ay=abs(norm_q15_z(aW));aE=(ay&-ay).bit_length()-1 if ay else 8;assert(0 if aE==0 else(1 if aE==4 else 2))==cls
  if qa<=ae[cls]:a8.update(a7);a.append(([v0,v1,v2,v3],cls))
 A=[];O=set()
 while len(A)<35:
  an=[0]+[a9.randint(-1,1)for _ in range(7)]
  if not in_D12(an):continue
  tt=tuple(an)
  if tt in O:continue
  y=[]
  for b0 in range(-6,7):
   bv=list(an);bv[0]=b0;assert in_D12(bv)
   if q_1w(bv)<=aX:y.append((b0,bv))
  if len(y)>=4:O.add(tt);A.append((an,y))
 def is_prime(n):return n>=2 and all(n%d!=0 for d in range(2,math.isqrt(n)+1))
 f=[]
 for p in range(31,350):
  if p%15!=1 or not is_prime(p):continue
  ab=[s for s in range(2,p)if pow(s,15,p)==1 and pow(s,5,p)!=1 and pow(s,3,p)!=1];P=set()
  for s0 in ab:
   if s0 in P:continue
   sk=[s0,pow(s0,7,p),pow(s0,4,p),pow(s0,13,p)];P.update(sk);w=pow(s0,5,p);w2=(w*w)%p;af=(U_BLS*w2)%p
   for r in range(1,p):
    if pow(r,3,p)==af:f.append(("g",p,sk,r));break
   c6=(-w2)%p;c3=((-w-1)*w)%p;c0=(-w)%p
   for r in range(1,p):
    r3=pow(r,3,p)
    if(pow(r3,3,p)+c6*r3*r3+c3*r3+c0)%p==0:f.append(("f",p,sk,r));break
  if len(f)>=12:break
 o=aG=0;MASK=(1<<64)-1;OID_M=(1<<55)-1;BIT57=1<<57;CLR57=MASK^BIT57;H=list(range(-80,80));aI=list(A)+[(A[0][0],[(b0,[b0]+A[0][0][1:])for b0 in H])]
 for ah,(side,p,sk,r)in enumerate(f):
  ao=ah%3;s0=sk[0];L=pow(r,-1,p);aF=_pows_1w(s0,p)
  if ao==0:
   au=[0]*p;aq=[]
   for m in range(4):
    for vs,_ in a:ka=(eval_1w_pows(vs[m],aF,p)*L)%p;au[ka]+=1;aq.append(ka)
   l=[0]*(p+1);cur=0
   for qi in range(p):l[qi+1]=cur;cur+=au[qi]*8
   aw=bytearray(cur);z=0
   for m in range(4):
    al=m<<55
    for _ in range(len(a)):ka=aq[z];z+=1;struct.pack_into("<Q",aw,l[ka+1],al|((ka&63)<<58));l[ka+1]+=8;al+=1
   a5=l;flat=bytes(aw);ai=struct.unpack(f"<{len(flat)//8}Q",flat);N=[x>>3 for x in a5]
  elif ao==1:
   at=(p+7)//8;au=[0]*at;aq=[]
   for m in range(4):
    for vs,_ in a:ka=(eval_1w_pows(vs[m],aF,p)*L)%p;au[ka>>3]+=1;aq.append(ka)
   a5=[0]
   for c in au:a5.append(a5[-1]+c*8)
   aw=bytearray(a5[-1]);aN=list(a5[:-1]);z=0
   for m in range(4):
    al=m<<55
    for _ in range(len(a)):ka=aq[z];z+=1;ar=ka>>3;struct.pack_into("<Q",aw,aN[ar],al|((ka&63)<<58));aN[ar]+=8;al+=1
   flat=bytes(aw);ai=struct.unpack(f"<{len(flat)//8}Q",flat);N=[x>>3 for x in a5]
  else:
   at=(p+63)//64;slot=[MASK]*at;ovf={};F=0x3800000000000000;ovf_adj=(F-(1<<61))&MASK;C=BIT57;aP=(4*L)%p
   for m in range(4):
    al=m<<55;B=None;T=None;ka=0
    for vs,ad in a:
     av=vs[m];Y=(eval_1w_pows(av,aF,p)*L)%p
     if B is not None and av[1:]==B[1:]and av[0]==B[0]+4:ka=(ka+aP)%p;assert ka==Y and ad==T
     else:ka=Y
     B=av;T=ad;ar=ka>>6;ac=al|((ka&63)<<58);al+=1;cv=slot[ar]
     if cv==MASK:slot[ar]=ac
     else:ovf[F+16*(C&(BIT57-1))]=(ac,cv);slot[ar]=C;C+=1
  for k in range(4):
   a0=sk[k];aM=_pows_1w(a0,p);aa=(-k)&3;ax={}
   for aA,(vs,cls)in enumerate(a):
    for mm in range(4):
     ev=eval_1w_pows(vs[mm],aM,p);aO=ax.get(ev)
     if aO is None:ax[ev]=[(aA,mm)]
     else:aO.append((aA,mm))
   for an,y in aI:
    aZ=len(y);aL=eval_1w_pows(an,aM,p);k0=(aL+y[0][0])%p;slabs={};tx_bufs=[[]for _ in range(7)]
    def _drain_tx(sid):
     tb=tx_bufs[sid]
     if not tb:return
     s6=sid<<6
     for ptr in tb:
      t_=s6|(ptr>>58);key=(ptr&OID_M,(ptr>>55)&3);d_=slabs.get(t_)
      if d_ is None:slabs[t_]={key:1}
      else:d_[key]=d_.get(key,0)+1
     tb.clear()
    def _emit_to(sid,ptr):
     assert-1<=sid<=7 and((ptr>>57)&1)==0
     if 0<=sid<7:
      tx_bufs[sid].append(ptr)
      if len(tx_bufs[sid])>=16:_drain_tx(sid)
    ak=0;Q=aZ;ks=k0
    while Q>0:
     Lr=min(Q,p-ks);ke=ks+Lr
     if ao==0:
      xt0=((((ak-ks)&63)<<58)|(aa<<55))&MASK;sid=ak>>6;oc=ks;oe=ke
      if(ak&63)!=0:
       on=min(oc+(64-(ak&63)),oe);assert 0<=oc<=on<=p
       for ac in ai[N[oc]:N[on]]:_emit_to(sid,((ac+xt0)&CLR57)&MASK)
       oc=on;sid+=1
      aj=(oe-oc)>>6
      for _ in range(aj):
       assert 0<=oc and oc+64<=oe<=p
       for ac in ai[N[oc]:N[oc+64]]:_emit_to(sid,((ac+xt0)&CLR57)&MASK)
       oc+=64;sid+=1
      if oc<oe:
       assert 0<=oc<oe<=p
       for ac in ai[N[oc]:N[oe]]:_emit_to(sid,((ac+xt0)&CLR57)&MASK)
     elif ao==1:
      I=(ak-ks)&63;ag=(-I)&63;xt0=((I<<58)|(aa<<55))&MASK;q=ks>>3;e=(ke+7)>>3;assert 0<=q<e<=len(a5)-1;X=((ag>>3)-(q&7))&7
      if X>0:
       E=(ak+8*q-ks)>>6;qp=min(q+X,e)
       for ac in ai[N[q]:N[qp]]:_emit_to(E,((ac+xt0)&CLR57)&MASK)
       q=qp
      if q<e:
       if I==0:
        E=(ak+8*q-ks)>>6;aj=(e-q)>>3
        for _ in range(aj):
         assert q+8<=e<=len(a5)-1
         for ac in ai[N[q]:N[q+8]]:_emit_to(E,((ac+xt0)&CLR57)&MASK)
         q+=8;E+=1
        if q<e:
         for ac in ai[N[q]:N[e]]:_emit_to(E,((ac+xt0)&CLR57)&MASK)
       else:
        ap=(ak+8*q-ks-1)>>6;aj=(e-q)>>3
        for _ in range(aj):
         assert q+8<=e<=len(a5)-1
         for ac in ai[N[q]:N[q+1]]:am=ac+xt0;_emit_to(ap+(1 if am>MASK else 0),(am&CLR57)&MASK)
         for ac in ai[N[q+1]:N[q+8]]:_emit_to(ap+1,((ac+xt0)&CLR57)&MASK)
         q+=8;ap+=1
        if q<e:
         assert q+1<=e<=len(a5)-1
         for ac in ai[N[q]:N[q+1]]:am=ac+xt0;_emit_to(ap+(1 if am>MASK else 0),(am&CLR57)&MASK)
         for ac in ai[N[q+1]:N[e]]:_emit_to(ap+1,((ac+xt0)&CLR57)&MASK)
     else:
      aS=ak-(ks&63);s_base=aS>>6;I=aS&63;xt0=((I<<58)|(aa<<55))&MASK;x4=ks>>6;x6=(ke-1)>>6;aj=(x6-x4)&MASK;aQ=(aj>=1);aj=(aj-1)&MASK;si=x4;st=0
      def _emit_bkt(bi,s_off):
       b=slot[bi]
       if b==MASK:return
       while b&BIT57:val,b=ovf[(ovf_adj+((b<<4)&MASK))&MASK];a=val+xt0;_emit_to(s_base+s_off+(1 if a>MASK else 0),(a&CLR57)&MASK)
       a=b+xt0;_emit_to(s_base+s_off+(1 if a>MASK else 0),(a&CLR57)&MASK)
      if aQ:
       while True:
        assert si+1<len(slot);aK,aJ=slot[si],slot[si+1]
        if(aK&aJ)!=MASK:_emit_bkt(si,st);_emit_bkt(si+1,st+1)
        si+=2;st+=2;aR=(aj>=2);aj=(aj-2)&MASK
        if not aR:break
      aj=(aj+2)&MASK
      if aj!=0:assert aj==1 and si<len(slot);_emit_bkt(si,st)
     ak+=Lr;Q-=Lr;ks=0
    for aV in range(7):_drain_tx(aV)
    u={}
    for t,d_ in slabs.items():
     if t<aZ:
      for key,a2 in d_.items():u[(key[0],key[1],t)]=a2
     elif ao==0:assert not d_
    g={};a3=ax.get
    for t,(b0,_)in enumerate(y):
     aD=a3((r*((aL+b0)%p))%p)
     if aD is not None:
      for aA,mm in aD:kk=(aA,mm,t);g[kk]=g.get(kk,0)+1
    if u!=g:aG+=len(set(u.items())^set(g.items()))
    o+=sum(g.values())
 assert aG==0 and o>5000;return dict(d12_pts=len(pts),d12_orb12=D,d12_exact1=K,d12_dups=aH,d12_missed=J,tables=len(f),ideals=4*len(f),n_slabs=7,long_chord_cols=len(H),gt_hits=o,arch="Arch4-K2-Lq75-M7-W1W8Dir64-Bit57-U8Fused",mismatches=aG)
def verify_v06_kernels_extra(parsed,coll,la,r_bls,ntt3_primes):
 import math,random;aH=random.Random(20261124);ac=(1<<64)-1;J=(1<<55)-1;S=1<<57;R=ac^S;pb=509;aE=((pb+15)//16)*16;db=137;ah=pb-db;xk=41
 for X in((1<<64)-59,(1<<64)-1,(1<<63)+1,pb):
  for ae in(0,1,X//2,X-2,X-1):
   for am in(0,1,X//2,X-2,X-1,(X-ae)%X):ap=(X-am)&ac;az=(ae-ap)&ac;ay=(ae+am)&ac;aq=az if ae>=ap else ay;assert aq==(ae+am)%X
 C=4000000;assert 8*C<(1<<64)and 8*int(0.9351*(1<<58))<(1<<61)<(1<<64);w=0x10000000;f=[0]*(aE+1);f[0]=w;v=[];ag=[[]for _ in range(aE)]
 for _ in range(256):
  for _j in range(8):xk=(xk-ah)if xk>=ah else(xk+db);v.append(xk);f[xk+1]+=8
 Z=w
 for s in range(0,aE,8):
  for j in range(8):al=f[s+j+1];f[s+j+1]=Z;Z+=al
 G={};Y=0
 for kv in v:ai=((kv&63)<<58)|Y;ak=Y&J;mb=(Y>>55)&3;Y+=1;ad=f[kv+1];G[ad]=ai;f[kv+1]=ad+8;ag[kv].append(((kv&63)<<58)|(mb<<55)|ak)
 for s in range(aE):assert[G[a]for a in range(f[s],f[s+1],8)]==ag[s]
 aD=(((pb+7)//8)+15)//16*16;aC=[0]*(aD+1);aC[0]=w;af=[[]for _ in range(aD)]
 for kv in v:aC[(kv>>3)+1]+=8
 Z=w
 for s in range(0,aD,8):
  for j in range(8):al=aC[s+j+1];aC[s+j+1]=Z;Z+=al
 F={};Y=0
 for kv in v:s=kv>>3;ai=((kv&63)<<58)|Y;ak=Y&J;mb=(Y>>55)&3;Y+=1;ad=aC[s+1];F[ad]=ai;aC[s+1]=ad+8;af[s].append(((kv&63)<<58)|(mb<<55)|ak)
 for s in range(aD):assert[F[a]for a in range(aC[s],aC[s+1],8)]==af[s]
 B8=(pb+7)//8
 for p,l in((pb-1,0),(pb-5,0),(pb-9,0),(pb-32,0),(0,0),(0,5),(0,8),(0,9),(8,8)):
  O=min(pb,p+160);aj=p>>3;W=(O+7)>>3;assert 0<=aj<W<=B8;E=(l-p)&63;D=(-E)&63;y=((D>>3)-(aj&7))&7;e=min(aj+y,W);N=(W-e)>>3;h=e+8*N;assert h<=W<=B8 and(h==W or h+1<=W<=B8)
  if p==0 and l==9:assert y==6 and(aC[6]-aC[0])//8>=4 and e<W and((l+8*e-p-1)>>6)==0
 m=0.0
 for n in range(1,201):
  q8,r8=divmod(n,8)
  for an,K,k4,k2,k1 in((5.75,44,22,11,6),(6.75,52,26,13,7)):aw=4+q8*K+((k4+1 if(r8&4)else 1)+(k2+1 if(r8&2)else 1)+(k1+1 if(r8&1)else 1)if r8 else 0);m=max(m,aw-an*n)
 assert 12.0+m<=19.25+1e-12
 for _c in range(256):_v=[(_c>>i)&1 for i in range(8)];aJ=[_v[0]+2]+_v[1:];aI=[_v[0]+4]+_v[1:];assert all((aJ[i]-_v[i])%2==0 for i in range(8))and all((aI[i]-_v[i])%4==0 for i in range(8))
 T=1<<17;ab=1<<18;c=[131064,131064];d=0
 for A in(20000,16385,16384,31,15,1):
  if c[0]&T:c[0]=0
  for _ in range(A//16):
   c[0]+=128;d=max(d,c[0])
   if c[0]&T:c[0]=0
  c[0]+=8*(A%16);d=max(d,c[0]);assert c[0]<ab
 for H,I in((20000,20000),(16385,16385),(7,15)):
  if c[0]&T:c[0]=0
  if c[1]&T:c[1]=0
  for _ in range(H//4):
   for _j in range(4):c[_j&1]+=8;d=max(d,c[0],c[1])
   if c[0]&T:c[0]=0
   if c[1]&T:c[1]=0
  for _j in range(H%4):c[0]+=8;d=max(d,c[0])
  for _ in range(I//16):
   c[0]+=128;d=max(d,c[0])
   if c[0]&T:c[0]=0
  c[0]+=8*(I%16);d=max(d,c[0]);assert c[0]<ab and c[1]<ab
  for _d in range(32):
   c[0]+=8;d=max(d,c[0])
   if c[0]&T:c[0]=0
 assert d<=131216<ab;z=t=-1e9
 for n in range(1,201):
  q4,r4=divmod(n,4)
  for P,M,k2,k1 in((2.75,11,5,4),(3.75,15,7,5)):ax=2+q4*M+(k2 if(r4&2)else 1)+(k1 if(r4&1)else 1);z=max(z,ax-P*n)
  t=max(t,0.0)
 assert 13.0+z+t<=float(coll["c_sb_hdr_u2"])+1e-12
 for Q,B in(("rev_b2_emit_split_id_u1",False),("rev_b2_emit_split_c123_u1",True)):
  u=parsed[Q]["insns"];assert len(u)==(11 if B else 10)and u[-2]=="subs x_cnt, x_cnt, #8" and u[-1].startswith("b.ne ")
  for at in(1,2,3,7,16,33):
   aA=((5<<58)|((2<<55)if B else 0));aG,aF=[],[]
   for _j in range(at):
    ar=(((_j*13)&63)<<58)|((_j&3)<<55)|(_j+1);_s=ar+aA;au=(_s>>64)&1;_v=_s&ac
    if B:_v&=R
    (aG if au else aF).append(_v)
   assert len(aG)+len(aF)==at and all(((_v>>57)&1)==0 for _v in aG+aF)
 for kl in range(256):[aH.randrange(64)for _ in range(kl)]
 def _leh_gcd(U,V):
  if U<V:U,V=V,U
  ops=0
  while V>(1<<64):
   bl=U.bit_length();L=(bl+63)//64;sh=bl-64;x0,x1,x2,x3,x4,x5=U>>sh,V>>sh,1,0,0,1;ops+=32
   while x1:
    q=x0//x1;r=x0-q*x1;nx2=x2+q*x4;nx3=x3+q*x5;ops+=12
    if r<nx3 or(x1-r)<(x4+nx2)or r==0:break
    q2=x1//r;x14=x1-q2*r;x15=x4+q2*nx2;x16=x5+q2*nx3;ops+=17
    if x14<x15 or(r-x14)<(nx3+x16):break
    x0,x1,x2,x3,x4,x5=r,x14,nx2,nx3,x15,x16
   if x3==0:U,V=V,U%V;ops+=32*L
   else:Un=x2*U-x3*V;Vn=x5*V-x4*U;assert Un>=0 and Vn>=0;U,V=(Un,Vn)if Un>=Vn else(Vn,Un);ops+=64*L
  while V:U,V=V,U%V;ops+=16
  return U,ops
 nb=680;aB=math.ceil(nb/64);x=(nb/24.0)*(64.0*aB+544.0);k=0
 for _ in range(48):a=aH.getrandbits(nb)|(1<<(nb-1));b=aH.getrandbits(nb)|(1<<(nb-1));g,o=_leh_gcd(a,b);assert g==math.gcd(a,b);k=max(k,o)
 f0,f1=1,1
 while f1.bit_length()<nb:f0,f1=f1,f0+f1
 gf,of=_leh_gcd(f1,f0);assert gf==1 and max(k,of)<x;ao=(1<<318)//r_bls
 for Av in[0,1,-1,r_bls,-r_bls,2*r_bls-1,-(2*r_bls-1),(1<<290),-(1<<290),4096*255*(r_bls-1)]+[aH.randint(-(1<<290),1<<290)for _ in range(64)]:
  U=abs(Av);av=(U>>254)&ac;qh=(av*ao)>>64;aa=U-qh*r_bls;assert 0<=aa<2*r_bls
  if aa>=r_bls:aa-=r_bls
  if Av<0 and aa!=0:aa=r_bls-aa
  assert aa==Av%r_bls
 return dict(r1_build_u8_ls64_ok=True,ss_ntt3_2p49_delegated=True,lehmer_max_ops=max(k,of),lehmer_bound=round(x,1),row_red5_57_ok=True)
LN2=math.log(2.0)
def missing_recon_z12(log2U=15,seed=1,lf=77.00,lg=78.00,nf=535.22,ng=660.87,excess=0.270,p_f=60.3,p_g=61.1,ret_f=0.84970,ret_g=0.79135,sbf=420.0,sbg=470.0,sl_g_tgt=496.0,delta_jw=42,q_step=4.0,p_min_f=29,p_min_g=27,c_exp=0.032):
 import bisect as _bs,random as _rd,filtsim_z12 as _FS,cm_models as _CM;rg=_rd.Random(seed);Us=1<<log2U;uf,ug=nf/lf,ng/lg;az=(2.0**lf)/(lf*LN2);a5=(2.0**lg)/(lg*LN2);ay=az+a5;a4=int(round(Us*az/ay));bl=Us-a4;nr=int(round(excess*Us));a7,a6=_FS.rho_exact(uf),_FS.rho_exact(ug);nt=1000;ts,O,N=_FS._get_cdf_nb(lf,lg,0.80);w=[];cl=[];y=[];ds=0.20/nt;bk=_bs.bisect_left;i=rg.random;ax=math.exp;B=_CM._RHO_C_REV;C=_CM._RHO_C_LEN;bh=getattr(_FS.rho_exact,"__wrapped__",_FS.rho_exact);aD=4096;o=float(nr)
 for A,bd,(cm,aH,R,aI),ac,ap,L,ps,rm in((0,a4,O,uf,a7,lf,p_f,ret_f),(1,bl,N,ug,a6,lg,p_g,ret_g)):
  aZ=(excess*ay/ap)if ap>0.0 else 0.0;K=-L*LN2;H={}
  for ag in range(max(1,int(ac-1.0)),min(C,int(ac-0.8)+2)):
   be=max(0.0,ag-(ac-0.8));bf=min(1.0,ag-(ac-1.0));aS=_FS._shift_rho_c(B[ag],be,bf,ag)
   if aS is not None:H[ag]=aS
  for _ in range(bd):
   rv=i();bi=int(rv*aD)
   if bi>=aD:bi=aD-1
   ix=aI[bi]
   if ix<0:ix=bk(cm,rv,aH[bi],R[bi])
   if ix>=nt:ix=nt-1
   t=ts[ix]+(i()-0.5)*ds;lb=L*t;ut=ac-t
   if ut<=1.0:ae=1.0
   else:
    ku=int(ut)
    if ut>ku:ku+=1
    ce=H.get(ku)
    if ce is not None:
     bc,q0,q1,q2,q3,q4,q5,q6,q7,q8,q9,bb,ba,a9,a8=ce;x=bc-ut;v=(((((((((((((q0*x+q1)*x+q2)*x+q3)*x+q4)*x+q5)*x+q6)*x+q7)*x+q8)*x+q9)*x+bb)*x+ba)*x+a9)*x+a8);ae=v if v>0.0 else 0.0
    else:ae=bh(ut)
   j=aZ*ae*ax(t*K);w.append(o if j>o else j);ar=j*(rm if lb>ps else 1.0);cl.append(o if ar>o else ar);y.append((A,lb,lb if lb>ps else 0.0))
 nc=len(cl);b=0.28 if log2U<=14 else 0.56;e=1.0/q_step;a2=min(13,max(0,p_min_f-22));a1=min(13,max(0,p_min_g-22));aY,aX,aW=_FS._BSM_M535[a2];aR,aQ,aP=_FS._BSM_S535[a2];aV,aU,aT=_FS._BSM_M542[a1];aO,aN,aM=_FS._BSM_S542[a1];av=24 if q_step>4.0 else 30;ah=math.floor;aa=math.sqrt;ab=rg.gauss;z=(delta_jw<0);M=float(delta_jw);p=1.0/504.0;T=_FS._poisson;bj=rg._randbelow;aL=rg.sample
 while True:
  a=max(nr,int(math.ceil(nr/b)));I=a/nr;bn=[0.0]*a;bm=[0.0]*a;u=[0.0]*a;s=[0.0]*a;n=[0]*a;m=[0]*a;q=[];aw=q.append;J=range(a);G=0.90*a
  for c in range(nc):
   X=w[c]*I
   if X>G:X=G
   if X<=0.0:continue
   if X<25.0:
    Lm=ax(-X);pm=i()
    if pm<=Lm:continue
    k=1
    while True:
     pm*=i()
     if pm<=Lm:break
     k+=1
   else:
    k=round(ab(X,aa(X)))
    if k<=0:continue
   if k>a:k=a
   ad,Z,Q=y[c];h=(Q>0.0);aE=0 if h else int(ah(Z*e+0.5));ao=bn if ad==0 else bm;an=u if ad==0 else s;aj=n if ad==0 else m
   if k==1:
    r=bj(a)
    if h:ao[r]+=Z
    else:an[r]+=Z;aj[r]+=aE
    aw((c,r))
   else:
    W=aL(J,k)
    if h:
     for r in W:ao[r]+=Z
    else:
     for r in W:an[r]+=Z;aj[r]+=aE
    aw((c,W))
  bo=[];bg=bo.append;aB=math.log;aC=math.cos;aA=math.sin;ai=2.0*math.pi;a3=rg.gauss_next
  for r in range(a):
   au=bn[r];at=bm[r]
   if au>sbf or at>sbg:continue
   if a3 is None:t1=i()*ai;r1=aa(-2.0*aB(1.0-i()));z1=aC(t1)*r1;z2=aA(t1)*r1;t2=i()*ai;r2=aa(-2.0*aB(1.0-i()));z3=aC(t2)*r2;z4=aA(t2)*r2;t3=i()*ai;r3=aa(-2.0*aB(1.0-i()));z5=aC(t3)*r3;z6=aA(t3)*r3
   else:z1=ab(0.0,1.0);z2=ab(0.0,1.0);z3=ab(0.0,1.0);z4=ab(0.0,1.0);z5=ab(0.0,1.0);z6=ab(0.0,1.0);a3=rg.gauss_next
   af=ng+12.34*z1;aq=nf+16.64*(-0.237*z1+0.97150965*z2);Y=int(ah((af-sl_g_tgt)*e+0.5))
   if Y<av:Y=av
   elif Y>115:Y=115
   V=aq-au-u[r];V=0.0 if V<0.0 else V;U=af-at-s[r];U=0.0 if U<0.0 else U;aG=aa(V);aF=aa(U);g=(aY+aX*aG+aW*V)+(aR+aQ*aG+aP*V)*z3;g=0.0 if g<0.0 else(V if g>V else g);f=(aV+aU*aF+aT*U)+(aO+aN*aF+aM*U)*z4;f=0.0 if f<0.0 else(U if f>U else f);am=V-g;ak=U-f;P=n[r]+int(ah(am*e+aa(am*p)*z5+0.5));D=m[r]+int(ah(ak*e+aa(ak*p)*z6+0.5));l=int(ah((aq+af+M)*e+0.5))if z else(Y+delta_jw)
   if l<Y:l=Y
   if D>=Y and(P+D)>=l:bg(r)
  if len(bo)>=nr:
   d=[-1]*a
   for S,r in enumerate(bo[:nr]):d[r]=S
   assert all(bn[r]<=sbf+1e-9 and bm[r]<=sbg+1e-9 for r in bo[:nr]);break
  b*=0.5;assert b>1e-6
 rc=[[]for _ in range(nr)];cr=[[]for _ in range(nc)];rd=[0]*nc;a0=int;aK=type
 for c,W in q:
  aJ=cr[c]
  if aK(W)is a0:
   sr=d[W]
   if sr>=0:rc[sr].append(c);aJ.append(sr);rd[c]=1
  else:
   F=0
   for r in W:
    sr=d[r]
    if sr>=0:rc[sr].append(c);aJ.append(sr);F+=1
   rd[c]=F
 dg=list(rd);al=[True]*nr;st=[];qq=[c for c in range(nc)if dg[c]==1]
 while qq:
  c=qq.pop()
  if dg[c]!=1:continue
  r=next((rr for rr in cr[c]if al[rr]),-1)
  if r<0:continue
  al[r]=False;st.append((r,c))
  for c2 in rc[r]:
   dg[c2]-=1
   if dg[c2]==1:qq.append(c2)
 kn=[dg[c]>=2 for c in range(nc)]
 for r,c in reversed(st):
  if all(kn[c2]or c2==c for c2 in rc[r]):kn[c]=True
 E=[]
 for lo,hi in((1.5,3.0),(3.0,5.0),(5.0,8.0),(8.0,14.0),(14.0,30.0),(30.0,50.0),(50.0,80.0),(80.0,130.0)):
  cs=[c for c,lm in enumerate(cl)if lo<=lm<hi]
  if not cs:continue
  n_=len(cs);mf=sum(1 for c in cs if not kn[c])/n_;md=sum(max(math.exp(-cl[c])*(1.0+cl[c]+0.5*cl[c]**2+(cl[c]**3)/6.0),math.exp(-c_exp*cl[c]))for c in cs)/n_;l3=sum(1 for c in cs if(not kn[c])and rd[c]>=3);assert mf<=md,f"band [{lo},{hi}) mf={mf:.5f} > md={md:.5f}";E.append(dict(band=[lo,hi],n=n_,meas_miss=round(mf,5),mod_miss=round(md,5),model_over_meas=round(md/mf,2)if mf>0 else 999.0,lost_ge3=l3,gate="coupled_2d_np_retmatched"))
 return E
