import bisect;import hashlib;import heapq;import math;import random;from filtsim_z12 import(U12,U12_SET,U12_INV,z12_add,z12_sub,z12_mul,z12_is_zero,z12_maxabs,z12_eval_mod,_vinfo,);from hx_z12 import _right_nullspace,_rank_rows,run_prod_filter_exact,same_matrix_coupled_2d_np_live
def _run_z12_filter_core(rows_in,w_mid_in,extra_dense_cols,U,W_lim,texc=6,consume=False,batch_div=10):return run_prod_filter_exact(rows_in,w_mid_in,extra_dense_cols,U,W_lim,texc=(6 if texc is None else texc),k_cap=2.20,batch_div=batch_div,consume=consume)
def _same_matrix_full_vs_proxy_z12(U=1024,seed=20261121,W_lim=60):
 import gc as _gc;R_raw=int(1.65*U);wts=[1.0/(c*math.log(c+3.0)+7.0)for c in range(U)];sw=sum(wts);cum=[];acc=0.0
 for w in wts:acc+=w/sw;cum.append(acc)
 cum[-1]=1.0;_bl=bisect.bisect_left;_U12=U12;_NB=16384 if U<32768 else 32768;o=1.0/_NB;_lut_lo=[0]*_NB;_lut_hi1=[0]*_NB;_lut_eq=[-1]*_NB;j=0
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
 e,_=_gen(None);deg0=[0]*U
 for rd in e:
  for c in rd:deg0[c]+=1
 p=sorted(d for d in deg0 if d>=2);t=p[int(0.85*len(p))];q=len(e);m=bytearray(U);n=0
 for c in range(U):
  if deg0[c]>=t:m[c]=1;n+=1
 if U<=32768:
  g=[];f=[];s=g.append;r=f.append
  for rd in e:
   d_p={};wm=0
   for c,v in rd.items():
    if m[c]:wm+=1
    else:d_p[c]=v
   s(d_p);r(wm)
  b=_run_z12_filter_core(e,[0]*q,0,U,W_lim,consume=True);e.clear();del e;a=_run_z12_filter_core(g,f,n,U,W_lim,consume=True);g.clear();f.clear();del g,f
 else:
  b=_run_z12_filter_core(e,[0]*q,0,U,W_lim,consume=True);e.clear();del e;_gc.collect();g,f=_gen(m);a=_run_z12_filter_core(g,f,n,U,W_lim,consume=True);g.clear();f.clear();del g,f;_gc.collect()
 assert b["lost"]==0 and a["lost"]==0 and b["surp"]==6 and a["surp"]==6;assert b["N_l_eff"]<=a["N_l_eff"]and b["N_l_fvs"]<=a["N_l_fvs"];k=b["spmv_work_eff_k5"]/max(1.0,a["spmv_work_eff_k5"]);h=b["spmv_work_fvs_k5"]/max(1.0,a["spmv_work_fvs_k5"]);l=b["spmv_work_eff_adv22"]/max(1.0,a["spmv_work_eff_best765"]);assert k<0.35 and h<0.20 and l<0.65;return dict(same_underlying_matrix=True,texc=6,k_cap=2.20,U=U,R_raw=q,mid_cols_omitted_in_proxy=n,d_cut_mid=t,W_lim=W_lim,full_explicit=b,proxy_same_matrix=a,full_nl_le_proxy_nl=(b["N_l_eff"]<=a["N_l_eff"]),full_fvs_le_proxy_fvs=(b["N_l_fvs"]<=a["N_l_fvs"]),full_spmv_work_le_proxy=True,full_adv22_le_proxy_best765=True,full_entries_over_proxy_entries=round(b["N_sw_entries"]/max(1,a["N_sw_entries"]),4),full_spmv_work_eff_over_proxy=round(k,4),full_spmv_work_fvs_over_proxy=round(h,4),full_adv22_over_proxy_best765=round(l,4),)
def _alg_bridge_177_from_2core(rels,orbs,act,nf_a,ng_a,CHI,R0):
 om={o:i for i,o in enumerate(act)};U_a=len(act);a=[{om[o]:v for o,v in r[2].items()}for r in rels];rk_M=_rank_rows([[z12_eval_mod(rd[c],CHI,R0)if c in rd else 0 for c in range(U_a)]for rd in a],R0);assert U_a==177 and len(a)==353 and rk_M==U_a;deg0=[0]*U_a
 for rd in a:
  for c in rd:deg0[c]+=1
 m=sorted(deg0)[int(0.85*U_a)];mid_cols={c for c in range(U_a)if deg0[c]>=m};j=len(mid_cols);l=[{c:v for c,v in rd.items()if c not in mid_cols}for rd in a];k=[sum(1 for c in rd if c in mid_cols)for rd in a];b=_run_z12_filter_core(a,[0]*len(a),0,U_a,25,texc=-1);f=_run_z12_filter_core(l,k,j,U_a,25,texc=-1);e=_run_z12_filter_core(a,[0]*len(a),0,U_a,25,texc=6);d=_run_z12_filter_core(l,k,j,U_a,25,texc=6);wts=[1.0/orbs[o][1]for o in act];sw=sum(wts);cum=[];ac=0.0
 for w in wts:ac+=w/sw;cum.append(ac)
 h=[]
 for sd_i in range(4):
  sr=random.Random(20261209+sd_i);M_s=[]
  for rd in a:
   dr={}
   for _ in range(len(rd)):
    ci=min(U_a-1,bisect.bisect_left(cum,sr.random()));nv=z12_add(dr.get(ci,(0,0,0,0)),U12[sr.randrange(12)])
    if z12_is_zero(nv):dr.pop(ci,None)
    else:dr[ci]=nv
   if len(dr)>=2:M_s.append(dr)
  h.append(_run_z12_filter_core(M_s,[0]*len(M_s),0,U_a,25,texc=-1)["k5_ub"])
 g=round(sum(h)/len(h),4);assert b["lost"]==0 and f["lost"]==0 and e["lost"]==0 and d["lost"]==0;assert b["N_l_eff"]<=f["N_l_eff"]and b["N_sw_entries"]<=f["N_sw_entries"]and b["k5_ub"]<8.30 and b["k5_ub"]<g;assert e["N_l_eff"]<=d["N_l_eff"]and e["N_sw_entries"]<=d["N_sw_entries"]and e["surp"]==6 and d["surp"]==6;return dict(B_FB=10000,rels_2core=len(a),orbits_2core=U_a,orbits_f=nf_a,orbits_g=ng_a,rk_M_2core=rk_M,full_col_rank=(rk_M==U_a),mid_cols_omitted=j,W25_untrimmed=dict(full=b,proxy=f,full_nl_le_proxy_nl=(b["N_l_eff"]<=f["N_l_eff"]),nl_ratio=round(b["N_l_eff"]/f["N_l_eff"],4),ent_ratio=round(b["N_sw_entries"]/f["N_sw_entries"],4),syn_k5_ub_mean=g),W25_texc6=dict(full=e,proxy=d,full_nl_le_proxy_nl=(e["N_l_eff"]<=d["N_l_eff"]),nl_ratio=round(e["N_l_eff"]/d["N_l_eff"],4),ent_ratio=round(e["N_sw_entries"]/d["N_sw_entries"],4)))
def _cbrt_mod(a,p):
 if p%9==4:return pow(a,(2*p+1)//9,p)
 if p%9==7:return pow(a,(p+2)//9,p)
 t=p-1;s=0
 while t%3==0:t//=3;s+=1
 z=next(pow(g,t,p)for g in range(2,p)if pow(g,(p-1)//3,p)!=1);r=pow(a,(t+1)//3 if t%3==2 else(2*t+1)//3,p);h=(pow(r,3,p)*pow(a,p-2,p))%p
 while h!=1:
  tmp=h;i=0
  while tmp!=1:tmp=pow(tmp,3,p);i+=1
  b=pow(z,3**(s-i-1),p);b3=pow(b,3,p)
  if pow(h,3**(i-1),p)==pow(b3,3**(i-1),p):r=(r*b*b)%p;h=(h*b3*b3)%p
  else:r=(r*b)%p;h=(h*b3)%p
 return r
def _sparse_rank_mod(rows_d,U,mod):
 cr=[set()for _ in range(U)];rs=[dict(r)for r in rows_d]
 for ri,rd in enumerate(rs):
  for c in rd:cr[c].add(ri)
 pq=[(len(cr[c]),c)for c in range(U)if cr[c]];heapq.heapify(pq);rk=0;inv=[0]+[pow(x,-1,mod)for x in range(1,mod)]
 while pq:
  d0,c=heapq.heappop(pq);crc=cr[c];d=len(crc)
  if d==0 or d!=d0:continue
  pr_i=min(crc,key=lambda ri:len(rs[ri]));pr=rs[pr_i];rk+=1;invp=inv[pr[c]];tch=set(pr);tch.discard(c)
  for cc in pr:cr[cc].discard(pr_i)
  oth=list(crc)
  if oth:
   po=[(cc,(pv*invp)%mod)for cc,pv in pr.items()if cc!=c]
   for ri in oth:
    rri=rs[ri];fac=rri.pop(c)
    for cc,pv in po:
     nv=(rri.get(cc,0)-fac*pv)%mod
     if nv:
      if cc not in rri:cr[cc].add(ri);tch.add(cc)
      rri[cc]=nv
     elif cc in rri:del rri[cc];cr[cc].discard(ri);tch.add(cc)
  for cc in tch:
   if cr[cc]:heapq.heappush(pq,(len(cr[cc]),cc))
  crc.clear()
 return rk
def verify_genuine_q15_filter_hx_live(toy,primes_upto,PHI15,y_pow_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,pgcd_mod,pmul_mod,prem_mod,u12_proxy=None,run_same_matrix=True,run_u32k=True):
 P0,R0,CHI=7,181,7;W_EL=y_pow_z(5);W2=y_pow_z(10);ONE=[1,0,0,0,0,0,0,0];CG_EL=W2;CF_EL=mul_phi15_z(sub_phi15_z(W_EL,ONE),W2);w_pi=next(w for w in range(2,P0)if(w*w+w+1)%P0==0);h_pi=pgcd_mod(PHI15,[-w_pi%P0,0,0,0,0,1],P0);assert len(h_pi)==5 and not any(prem_mod(sub_phi15_z(CF_EL,CG_EL),h_pi,P0));assert pow((w_pi*w_pi)%P0,(P0-1)//3,P0)==w_pi;w_tau_exp=5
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
     oid=len(orbs);orbs.append((sd,p,ob));a.setdefault((sd,p),[]).append(oid)
  return orbs,a
 def _fac_z12(a8,b8,fs,sd,C_el,orbs,by_sp):
  row={};a0,a1,a2,a3,a4,a5,a6,a7=a8;b0,b1,b2,b3,b4,b5,b6,b7=b8
  for p,ev in fs:
   rem=ev
   for oid in by_sp.get((sd,p),()):
    for k,(ry,rx,pw)in enumerate(orbs[oid][2]):
     if((a0+a1*pw[1]+a2*pw[2]+a3*pw[3]+a4*pw[4]+a5*pw[5]+a6*pw[6]+a7*pw[7])-(b0+b1*pw[1]+b2*pw[2]+b3*pw[3]+b4*pw[4]+b5*pw[5]+b6*pw[6]+b7*pw[7])*rx)%p==0:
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
   if rem!=0:return None
  return row
 def _alg_bridge_774():
  from q15_exact_h5_diag import _batch_gcd_pa,_brent,_prod,_fast_norm_q15;from verify_q15_descent import _is_prime,_mul_z
  B_FB=150000;sa,sb,ed=toy["alg_774_ab"];al=[[ord(sa[i+j])-49 for j in range(8)]for i in range(0,len(sa),8)];bl=[[ord(sb[i+j])-49 for j in range(8)]for i in range(0,len(sb),8)];_nq=lambda v:_fast_norm_q15(v,_mul_z);a3l=[pow_phi15_z(v,3)for v in al];nal=[abs(_nq(v))for v in al];b3l=[pow_phi15_z(v,3)for v in bl];nbl=[abs(_nq(v))for v in bl];cgbl=[mul_phi15_z(CG_EL,v)for v in b3l];cfbl=[mul_phi15_z(CF_EL,v)for v in b3l];I=[not any(prem_mod(v,h_pi,P0))for v in al];H=[not any(prem_mod(v,h_pi,P0))for v in bl];b=[];_gcd=math.gcd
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
   ps=[];stk=[g1]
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
  assert U_a==774 and len(f)==1028 and nf_a==358 and ng_a==416 and min(deg0)>=2;rk_M=_sparse_rank_mod([{c:z12_eval_mod(v,CHI,R0)for c,v in rd.items()}for rd in f],U_a,R0);assert rk_M==U_a;G=sorted(deg0)[int(0.85*U_a)];mid_cols={c for c in range(U_a)if deg0[c]>=G};B=len(mid_cols);E=[{c:v for c,v in rd.items()if c not in mid_cols}for rd in f];D=[sum(1 for c in rd if c in mid_cols)for rd in f];a={}
  for z in(15,25,200):
   rf=_run_z12_filter_core(f,[0]*len(f),0,U_a,z,texc=6);rp=_run_z12_filter_core(E,D,B,U_a,z,texc=6);assert rf["lost"]==0 and rp["lost"]==0 and rf["surp"]==6 and rp["surp"]==6 and rf["N_l_eff"]<=rp["N_l_eff"]and rf["N_sw_entries"]<=rp["N_sw_entries"];a[f"W{z}_texc6"]=dict(full=rf,proxy=rp,full_nl_le_proxy_nl=True,nl_ratio=round(rf["N_l_eff"]/rp["N_l_eff"],4),ent_ratio=round(rf["N_sw_entries"]/rp["N_sw_entries"],4))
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
  k=round(sum(u)/4.0,5);h=round(sum(s)/4.0,4);assert a["W15_texc6"]["full"]["exp_unit_hex6"]>=0.91 and a["W15_texc6"]["full"]["k5_ub"]<9.22 and a["W25_texc6"]["full"]["exp_unit_hex6"]>=0.82 and a["W200_texc6"]["full"]["exp_unit_hex6"]>=0.82>0.815 and a["W200_texc6"]["full"]["exp_unit_hex6"]>k+0.30 and a["W200_texc6"]["full"]["k5_ub"]<h-4.0;a["W200_texc6"]["syn_exp_unit_mean"]=k;a["W200_texc6"]["syn_k5_ub_mean"]=h;return dict(B_FB=B_FB,rels_2core=len(f),orbits_2core=U_a,orbits_f=nf_a,orbits_g=ng_a,rk_M_2core=rk_M,full_col_rank=True,mid_cols_omitted=B,**a)
 def _collect_2core(B_FB,norm_lim):
  from verify_q15_descent import _mul_z as _mz,_sqr_z as _sz,_norm_q15 as _nq
  ps_1=[p for p in primes_upto(B_FB)if p%15==1 and p!=R0];h=[2,3,5]+[p for p in primes_upto(B_FB)if p%15 in(4,7,13)];P_van=math.prod(h);P_1=math.prod(ps_1);P_sm=math.prod([p for p in h+ps_1 if p<=256]);z=math.prod([p for p in h+ps_1 if p>256]);_gcd=math.gcd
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
  from q15_exact_h5_diag import _batch_gcd_pa
  assert all(sum(abs(x)for x in v)<=3 for v in uniq);P59=576460752303423811;e59=(P59-1)//15;g59=next(pow(g,e59,P59)for g in range(2,80)if pow(pow(g,e59,P59),3,P59)!=1 and pow(pow(g,e59,P59),5,P59)!=1);r59=[pow(g59,k,P59)for k in(1,2,4,7,8,11,13,14)];rp59=[[pow(r,j,P59)for j in range(8)]for r in r59]
  def _ev59(v):return tuple(sum(v[j]*pw[j]for j in range(8))%P59 for pw in rp59)
  B=[(v,_ev59(_mz(_sz(v),v)),abs(_nq(v)))for v in uniq];A=[(v,abs(_nq(v)),*_ev59(_mz(CG_EL,b3)),_ev59(_mz(CF_EL,b3)))for v in w for b3 in(_mz(_sz(v),v),)];raw=[];f=set();l=[];b=[];_cga=l.append;_cra=b.append
  for a8,ea,na in B:
   e0,e1,e2,e3,e4,e5,e6,e7=ea
   for b8,nb,g0,g1,g2,g3,g4,g5,g6,g7,ef in A:
    if a8==b8:continue
    ng=(e0-g0)*(e1-g1)%P59*(e2-g2)%P59*(e3-g3)%P59*(e4-g4)%P59*(e5-g5)%P59*(e6-g6)%P59*(e7-g7)%P59
    if ng<=1 or ng%R0==0:continue
    rem=ng;g=_gcd(rem,P_sm)
    while g>1:rem//=g;g=_gcd(rem,g)
    _cga((a8,b8,na,nb,ng,ea,ef));_cra(rem)
  g_bg=_batch_gcd_pa(b,z);m=[];a=[]
  for(a8,b8,na,nb,ng,ea,ef),rem,gb in zip(l,b,g_bg):
   if rem>1:
    while gb>1:rem//=gb;gb=_gcd(rem,gb)
    if rem!=1:continue
   nf=(ea[0]-ef[0])*(ea[1]-ef[1])%P59*(ea[2]-ef[2])%P59*(ea[3]-ef[3])%P59*(ea[4]-ef[4])%P59*(ea[5]-ef[5])%P59*(ea[6]-ef[6])%P59*(ea[7]-ef[7])%P59
   if nf<=1 or nf%R0==0:continue
   rf=nf;gf=_gcd(rf,P_sm)
   while gf>1:rf//=gf;gf=_gcd(rf,gf)
   m.append((a8,b8,na,nb,ng,nf));a.append(rf)
  g_bf=_batch_gcd_pa(a,z)
  def _fac_known(n):
   t=n;g=_gcd(t,P_van)
   while g>1:t//=g;g=_gcd(t,g)
   if t==1:return[]
   g1=_gcd(t,P_1);r=t;hits=[]
   for p in ps_1:
    if g1%p==0:
     e=0
     while r%p==0:r//=p;e+=1
     hits.append((p,e))
     if r==1:return hits
   return hits if r==1 else None
  for(a8,b8,na,nb,ng,nf),rf,gbf in zip(m,a,g_bf):
   if rf>1:
    while gbf>1:rf//=gbf;gbf=_gcd(rf,gbf)
    if rf!=1:continue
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
 rels,orbs,act,nf_o,ng_o=_collect_2core(2000,220);assert len(rels)>=30 and len(act)>=24 and nf_o>=10 and ng_o>=10;r0sq=R0*R0;M=[s for s in range(2,R0)if pow(s,15,R0)==1 and pow(s,5,R0)!=1 and pow(s,3,R0)!=1];aB=[(s-(sum(PHI15[j]*pow(s,j,r0sq)for j in range(9))%r0sq)*pow(sum(j*PHI15[j]*pow(s,j-1,R0)for j in range(1,9))%R0,-1,R0))%r0sq for s in M];crt_e=[]
 for idx,s in enumerate(M):
  poly=[1];den=1
  for j,sj in enumerate(M):
   if j!=idx:poly=pmul_mod(poly,[-sj%R0,1],R0);den=(den*(s-sj))%R0
  invd=pow(den,-1,R0);p8=[(x*invd)%R0 for x in poly];p8+=[0]*(8-len(p8));crt_e.append(p8)
 chi_inv_pows=[pow(CHI,(-t)%12,R0)for t in range(12)];s2_pows=[[pow(s2,j,r0sq)for j in range(8)]for s2 in aB];yp15=[y_pow_z(k)for k in range(15)]
 def sm_3(a8,b8,C_el):
  eps=R0**3-1;L_c=[[0]*8 for _ in range(3)]
  for ci,spw in enumerate(s2_pows):
   ac=sum(a8[j]*spw[j]for j in range(8))%r0sq;bc=sum(b8[j]*spw[j]for j in range(8))%r0sq;c0=sum(C_el[j]*spw[j]for j in range(8))%r0sq;p0,p1,p2=1,0,0;q0,q1,q2=ac,(-bc)%r0sq,0;ee=eps
   while ee:
    if ee&1:p0,p1,p2=((p0*q0+c0*(p1*q2+p2*q1))%r0sq,(p0*q1+p1*q0+c0*p2*q2)%r0sq,(p0*q2+p1*q1+p2*q0)%r0sq,)
    ee>>=1
    if ee:q0,q1,q2=((q0*q0+c0*(2*q1*q2))%r0sq,(2*q0*q1+c0*q2*q2)%r0sq,(2*q0*q2+q1*q1)%r0sq,)
   pw=[(p0-1)%r0sq,p1,p2];ec=crt_e[ci]
   for k in range(3):
    qk=(pw[k]//R0)%R0
    if qk:
     for j in range(8):L_c[k][j]=(L_c[k][j]+qk*ec[j])%R0
  proj=[0]*24
  for k in range(3):
   ck=L_c[k]
   if not any(ck):continue
   acc=[0]*8;a=list(ck)
   for t in range(12):
    wt=chi_inv_pows[t];b=yp15[(w_tau_exp*t*k)%15];term=mul_phi15_z(a,b)
    for j in range(8):acc[j]=(acc[j]+wt*term[j])%R0
    nxt=[0]*8
    for j,cj in enumerate(a):
     if cj:
      y7j=yp15[(7*j)%15]
      for ii in range(8):nxt[ii]=(nxt[ii]+cj*y7j[ii])%R0
    a=nxt
   for j in range(8):proj[k*8+j]=acc[j]
  return proj
 smf_raw=[sm_3(a8,b8,CF_EL)for a8,b8,_,_,_ in rels];smg_raw=[sm_3(a8,b8,CG_EL)for a8,b8,_,_,_ in rels];aC=random.Random(20261121);Wf=[aC.randrange(R0)for _ in range(24)];Wg=[aC.randrange(R0)for _ in range(24)];s_sm=2;z=[[sum(Wf[k]*smf_raw[ri][k]for k in range(24))%R0,(-sum(Wg[k]*smg_raw[ri][k]for k in range(24)))%R0]for ri in range(len(rels))];om={o:i for i,o in enumerate(act)};V=len(act)+s_sm;am=[]
 for ri,(_,_,zr,_,_)in enumerate(rels):
  r=[0]*V
  for o,zv in zr.items():r[om[o]]=z12_eval_mod(zv,CHI,R0)
  r[-2]=z[ri][0];r[-1]=z[ri][1];am.append(r)
 O=_rank_rows([r[:len(act)]for r in am],R0);P,ao=_right_nullspace(am,V,R0);assert O==len(act)and P==V-1 and len(ao)==1;rows=[dict(r[2])for r in rels];sms=[list(s)for s in z];al=[True]*len(rows);cr={c:set()for c in act}
 for ri,rd in enumerate(rows):
  for c in rd:cr[c].add(ri)
 q=len(act);f=[];af=max(12,q-10);pq=[(len(cr[c]),c)for c in act if 1<=len(cr[c])<=14];heapq.heapify(pq)
 while pq and sum(1 for c in act if cr[c])>af:
  d0,c=heapq.heappop(pq);d=len(cr[c])
  if d==0 or d!=d0 or d>14:continue
  if d==1:
   ri=next(iter(cr[c]))
   if al[ri]and rows[ri].get(c)in U12_SET and all(len(cr[cc])>=2 for cc in rows[ri]if cc!=c):
    f.append((c,dict(rows[ri]),list(sms[ri])));al[ri]=False
    for cc in list(rows[ri]):
     cr[cc].discard(ri)
     if 1<=len(cr[cc])<=14:heapq.heappush(pq,(len(cr[cc]),cc))
    rows[ri].clear()
   continue
  piv=None;pw=10**9
  for ri in sorted(cr[c]):
   if rows[ri][c]in U12_SET:
    rw=sum(_vinfo(v)[0]for v in rows[ri].values())
    if rw<pw:pw=rw;piv=ri
  if piv is None:continue
  pr=rows[piv];invp=U12_INV[pr[c]];psm=sms[piv];oth=[ri for ri in sorted(cr[c])if ri!=piv];ok=True;up=[];_dc={cc:1 for cc in pr if cc!=c}
  for ri in oth:
   fc=z12_mul(rows[ri][c],invp);fc_q=z12_eval_mod(fc,CHI,R0);nr=dict(rows[ri])
   for cc,pv in pr.items():
    had=cc in rows[ri];nv=z12_sub(nr.get(cc,(0,0,0,0)),z12_mul(fc,pv))
    if z12_is_zero(nv):
     nr.pop(cc,None)
     if cc!=c and had:_dc[cc]=_dc.get(cc,0)+1
    elif z12_maxabs(nv)>255:ok=False;break
    else:
     nr[cc]=nv
     if cc!=c and not had:_dc[cc]=_dc.get(cc,0)-1
   if not ok:break
   nsm=[(sms[ri][s]-fc_q*psm[s])%R0 for s in range(s_sm)];up.append((ri,nr,nsm))
  if ok and any(len(cr[cc])<=d1 for cc,d1 in _dc.items()if d1>0):ok=False
  if not ok:continue
  f.append((c,dict(pr),list(psm)));al[piv]=False
  for cc in list(pr):cr[cc].discard(piv)
  rows[piv].clear()
  for ri,nr,nsm in up:
   aE=set(rows[ri]);aF=set(nr)
   for cc in aE-aF:cr[cc].discard(ri)
   for cc in aF-aE:cr[cc].add(ri)
   rows[ri]=nr;sms[ri]=nsm
  for cc in set(pr)|{k for _,nr,_ in up for k in nr}:
   if 1<=len(cr[cc])<=14:heapq.heappush(pq,(len(cr[cc]),cc))
 C=sorted(c for c in act if cr[c]);Q=q-(len(C)+len(f));assert Q==0 and len(f)>=6;live_idx=[ri for ri in range(len(rows))if al[ri]and rows[ri]];ae=sum(len(rows[ri])for ri in live_idx);U=sum(1 for ri in live_idx for v in rows[ri].values()if v in U12_SET);l=U/max(1,ae);J=l*7.65+(1.0-l)*22.0;assert J<10.5;N=len(C);D=N+s_sm;assert len(live_idx)>=D;bh={c:j for j,c in enumerate(C)};A_all=[]
 for ri in live_idx:
  r=[0]*D
  for c,zv in rows[ri].items():r[bh[c]]=z12_eval_mod(zv,CHI,R0)
  for s in range(s_sm):r[N+s]=sms[ri][s]
  A_all.append(r)
 e_cb=len(live_idx)-D;assert e_cb>=1;au=random.Random(20261129);R_cb=[[au.getrandbits(60)%R0 for _ in range(e_cb)]for _ in range(D)];A_live=[[(A_all[i][j]+sum(R_cb[i][k]*A_all[D+k][j]for k in range(e_cb)))%R0 for j in range(D)]for i in range(D)];Mc=[[A_live[i][j]for i in range(D)]for j in range(N)];S=[[A_live[i][N+t]for i in range(D)]for t in range(s_sm)];rM=_rank_rows(Mc,R0);rA=_rank_rows(A_live,R0);assert rM==N and rA==D-1;R_cb2=[[au.getrandbits(60)%R0 for _ in range(e_cb)]for _ in range(D)];A_sc=[[(A_all[i][j]+sum(R_cb2[i][k]*A_all[D+k][j]for k in range(e_cb)))%R0 for j in range(D)]for i in range(D)];aO=_rank_rows([[A_sc[i][j]for i in range(D)]for j in range(N)],R0);aR=_rank_rows(A_sc,R0);assert aO==N and aR==D-1
 def _op_sc(x):return[sum(A_sc[i][j]*x[j]for j in range(N))%R0 for i in range(D)]
 aJ=random.Random(20261122);av,aX=6,4;bk=-(-D//aX)+1;bj=-(-D//av)+1;bo=[[A_sc[i][N+t]for i in range(D)]for t in range(s_sm)];a9=[bo[t]for t in range(s_sm)]+[_op_sc([aJ.randrange(R0)for _ in range(N)])for _ in range(aX-s_sm)];ba=[];aK=[a9];L=[_op_sc(y[:N])for y in a9]
 for _ in range(bk):ba.extend(L);aK.append(L);L=[_op_sc(y[:N])for y in L]
 aQ=_rank_rows(ba,R0);aw=list(range(N));aJ.shuffle(aw);ab=[[]for _ in range(av)]
 for j,c in enumerate(aw):ab[j%av].append(c)
 for t in range(s_sm):ab[t%av].append(N+t)
 ak=[[(aJ.randrange(R0)if c in set(b)else 0)for c in range(D)]for b in ab];aL=[]
 for _ in range(bj):aL.extend(ak);ak=[[sum(r[i]*A_sc[i][k]for i in range(D))%R0 if k<N else 0 for k in range(D)]for r in ak]
 _Rc_sc=[col for blk in aK for col in blk];aP,_=_right_nullspace([[sum(r[i]*_Rc_sc[c][i]for i in range(D))%R0 for c in range(len(_Rc_sc))]for r in aL],len(_Rc_sc),R0);assert aQ==N and aP==D-1
 def op(x):return[sum(A_live[i][j]*x[j]for j in range(N))%R0 for i in range(D)]
 g=random.Random(20261121);m,n=6,4;d=-(-D//n)+1;e=-(-D//m)+1;Z_cols=[[g.randrange(R0)for _ in range(N)]for _ in range(n-s_sm)];Y=[S[t]for t in range(s_sm)]+[op(zc)for zc in Z_cols];Bv=lambda y:op(y[:N]);aM=[];aj=[Y];cur=[Bv(y)for y in Y]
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
 ad=build_Oe(Xof(False));bd=build_Oe(Xof(True));ag=_rank_rows(ad,R0);an=_rank_rows(bd,R0);rO=_rank_rows([[sum(r[i]*A_live[i][k]for i in range(D))%R0 for k in range(D)]for r in ad],R0);R_cols=[col for blk in aj for col in blk];be=[[sum(r[i]*R_cols[c][i]for i in range(D))%R0 for c in range(len(R_cols))]for r in ad];rH,ker_H=_right_nullspace(be,len(R_cols),R0);assert rC==N and ag==D and an<D and rO==D-1 and rH==D-1;ap=next((fv for fv in ker_H if any(fv[:s_sm])),None);assert ap is not None;c_rec=ap[:s_sm];e_rec=ap[s_sm:n];acc=[0]*D
 for i in range(d,0,-1):fi=ap[i*n:(i+1)*n];yi=[sum(Y[t][r]*fi[t]for t in range(n))%R0 for r in range(D)];acc=[(Bv(acc)[r]+yi[r])%R0 for r in range(D)]if i<d else yi
 bf=[(acc[j]+sum(Z_cols[t][j]*e_rec[t]for t in range(n-s_sm)))%R0 for j in range(N)];vlog={C[j]:bf[j]for j in range(N)}
 for aD,ents,psm in reversed(f):
  bg=z12_eval_mod(ents[aD],CHI,R0);aG=sum(psm[s]*c_rec[s]for s in range(s_sm))%R0
  for cc,zv in ents.items():
   if cc!=aD:aG=(aG+z12_eval_mod(zv,CHI,R0)*vlog[cc])%R0
  vlog[aD]=(-pow(bg,-1,R0)*aG)%R0
 _h0,_h1,_h2,_h3=h_pi[:4]
 def fp4_add(a,b):return[(a[i]+b[i])%P0 for i in range(4)]
 def fp4_mul(a,b):
  a0,a1,a2,a3=a;b0,b1,b2,b3=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a1*b3+a2*b2+a3*b1;c5=a2*b3+a3*b2;c6=a3*b3;v=c6%P0
  if v:c2-=v*_h0;c3-=v*_h1;c4-=v*_h2;c5-=v*_h3
  v=c5%P0
  if v:c1-=v*_h0;c2-=v*_h1;c3-=v*_h2;c4-=v*_h3
  v=c4%P0
  if v:c0-=v*_h0;c1-=v*_h1;c2-=v*_h2;c3-=v*_h3
  return[c0%P0,c1%P0,c2%P0,c3%P0]
 def fp4_pow(a,e):
  res,b=[1,0,0,0],list(a)
  while e:
   if e&1:res=fp4_mul(res,b)
   e>>=1
   if e:b=fp4_mul(b,b)
  return res
 def fp4_inv(a):a1=fp4_pow(a,P0);a2=fp4_pow(a1,P0);a3=fp4_pow(a2,P0);p3=fp4_mul(a1,fp4_mul(a2,a3));inv=pow(fp4_mul(a,p3)[0],-1,P0);return[(x*inv)%P0 for x in p3]
 w4=fp4_pow([0,1,0,0],5);w4_2=fp4_mul(w4,w4);uw2=list(w4_2);frob4_cols=[fp4_pow([1 if j==i else 0 for j in range(4)],P0)for i in range(4)]
 def frob4(a):
  out=[0,0,0,0]
  for i,ai in enumerate(a):
   if ai:
    col=frob4_cols[i]
    for j in range(4):out[j]=(out[j]+ai*col[j])%P0
  return out
 def fp12_mul(A,B):return(fp4_add(fp4_mul(A[0],B[0]),fp4_mul(uw2,fp4_add(fp4_mul(A[1],B[2]),fp4_mul(A[2],B[1])))),fp4_add(fp4_add(fp4_mul(A[0],B[1]),fp4_mul(A[1],B[0])),fp4_mul(uw2,fp4_mul(A[2],B[2]))),fp4_add(fp4_add(fp4_mul(A[0],B[2]),fp4_mul(A[1],B[1])),fp4_mul(A[2],B[0])))
 def fp12_pow(A,e):
  res,b=([1,0,0,0],[0,0,0,0],[0,0,0,0]),A
  while e:
   if e&1:res=fp12_mul(res,b)
   e>>=1
   if e:b=fp12_mul(b,b)
  return res
 def fp12_frob(A):return(frob4(A[0]),fp4_mul(frob4(A[1]),w4),fp4_mul(frob4(A[2]),w4_2))
 def fp12_inv(A):
  def f4(Z):
   for _ in range(4):Z=fp12_frob(Z)
   return Z
  A4=f4(A);A8=f4(A4);adj=fp12_mul(A4,A8);inv4=fp4_inv(fp12_mul(A,adj)[0]);return(fp4_mul(adj[0],inv4),fp4_mul(adj[1],inv4),fp4_mul(adj[2],inv4))
 cof=(P0**4-P0**2+1)//R0
 def to_GT(A):
  e6=A
  for _ in range(6):e6=fp12_frob(e6)
  ez=fp12_mul(e6,fp12_inv(A));e2=fp12_frob(fp12_frob(ez));return fp12_pow(fp12_mul(e2,ez),cof)
 bb=to_GT(([3,1,0,0],[2,0,P0-1,0],[0,5,0,0]));m_bs=math.isqrt(R0)+1;bs_map={};cur=([1,0,0,0],[0,0,0,0],[0,0,0,0])
 for j in range(m_bs):bs_map[(tuple(cur[0]),tuple(cur[1]),tuple(cur[2]))]=j;cur=fp12_mul(cur,bb)
 Gm_inv=fp12_inv(fp12_pow(bb,m_bs))
 def dlog_GT(a8,b8):
  ar=prem_mod(a8,h_pi,P0);ar+=[0]*(4-len(ar));br=prem_mod([-x for x in b8],h_pi,P0);br+=[0]*(4-len(br));c=to_GT((ar,br,[0,0,0,0]))
  for i in range(m_bs+1):
   k=(tuple(c[0]),tuple(c[1]),tuple(c[2]))
   if k in bs_map:return(i*m_bs+bs_map[k])%R0
   c=fp12_mul(c,Gm_inv)
  raise RuntimeError("BSGS failed")
 lam=None;aa=W=aS=0
 for ri,(a8,b8,zr,zf,zg)in enumerate(rels):
  vf=(sum(z12_eval_mod(zv,CHI,R0)*vlog[c]for c,zv in zf.items())+z[ri][0]*c_rec[0])%R0;vg=(sum(z12_eval_mod(zv,CHI,R0)*vlog[c]for c,zv in zg.items())-z[ri][1]*c_rec[1])%R0;assert vf==vg;dl=dlog_GT(a8,b8)
  if dl!=0:
   aS+=1
   if lam is None:lam=(vf*pow(dl,-1,R0))%R0
  if lam is not None:
   if vf==(lam*dl)%R0:aa+=1
   if vg==(lam*dl)%R0:W+=1
 assert lam is not None and lam!=0 and aa==len(rels)and W==len(rels);assert(P0**12-1)%R0==0;ax=(P0**12-1)//R0;assert math.gcd(R0,ax)==1
 def _rel_to_GT(a8_,b8_):ar_=prem_mod(a8_,h_pi,P0);ar_+=[0]*(4-len(ar_));br_=prem_mod([-x for x in b8_],h_pi,P0);br_+=[0]*(4-len(br_));return to_GT((ar_,br_,[0,0,0,0]))
 H=[(sum(z12_eval_mod(zv,CHI,R0)*vlog[c]for c,zv in zg.items())-z[ri][1]*c_rec[1])%R0 for ri,(_,_,_,_,zg)in enumerate(rels)];K=[i for i,v in enumerate(H)if v!=0];assert len(K)>=4;_i0,_ir1,_ir2=K[0],K[1],K[-1];E=_rel_to_GT(rels[_i0][0],rels[_i0][1]);V_0=(ax*H[_i0])%R0;aY=([1,0,0,0],[0,0,0,0],[0,0,0,0]);assert E!=aY and fp12_pow(E,R0)==aY and V_0!=0;_e1,_e2=37,113;aI=_rel_to_GT(rels[_ir1][0],rels[_ir1][1]);aH=_rel_to_GT(rels[_ir2][0],rels[_ir2][1]);aZ=fp12_mul(aI,fp12_pow(E,(R0-_e1)%R0));a_=fp12_mul(aH,fp12_pow(E,(R0-_e2)%R0));assert fp12_mul(aZ,fp12_pow(E,_e1))==aI and fp12_mul(a_,fp12_pow(E,_e2))==aH;bm=(ax*H[_ir1])%R0;bn=(ax*H[_ir2])%R0;T=(bm-_e1*V_0)%R0;az=(bn-_e2*V_0)%R0;assert T!=0;ah=(az*pow(T,-1,R0))%R0;assert fp12_pow(aZ,ah)==a_;aN=[1.0/orbs[o][1]for o in act];sw_m=sum(aN);aT=[];aU=0.0
 for w in aN:aU+=w/sw_m;aT.append(aU)
 aA=[];syn_k5=[]
 for sd_i in range(4):
  sr=random.Random(20261121+100+sd_i);s_rows=[]
  for _,_,zr,_,_ in rels:
   d_r={}
   for _ in range(len(zr)):
    ci=act[min(len(act)-1,bisect.bisect_left(aT,sr.random()))];nv=z12_add(d_r.get(ci,(0,0,0,0)),U12[sr.randrange(12)])
    if z12_is_zero(nv):d_r.pop(ci,None)
    else:d_r[ci]=nv
   if len(d_r)>=2:s_rows.append(d_r)
  sc={c:set()for c in act};sal=[True]*len(s_rows)
  for ri,rd in enumerate(s_rows):
   for c in rd:sc[c].add(ri)
  for c in sorted(act,key=lambda cc:len(sc[cc])):
   if len(sc[c])!=2:continue
   r1,r2=sorted(sc[c])
   if not(sal[r1]and sal[r2])or s_rows[r1].get(c)not in U12_SET:continue
   fc=z12_mul(s_rows[r2][c],U12_INV[s_rows[r1][c]])
   for cc,pv in list(s_rows[r1].items()):
    nv=z12_sub(s_rows[r2].get(cc,(0,0,0,0)),z12_mul(fc,pv))
    if z12_is_zero(nv):s_rows[r2].pop(cc,None);sc[cc].discard(r2)
    else:s_rows[r2][cc]=nv;sc[cc].add(r2)
   sal[r1]=False
   for cc in list(s_rows[r1]):sc[cc].discard(r1)
  st=sum(len(s_rows[ri])for ri in range(len(s_rows))if sal[ri]);su=sum(1 for ri in range(len(s_rows))if sal[ri]for v in s_rows[ri].values()if v in U12_SET);uf_s=su/max(1,st);aA.append(uf_s);syn_k5.append(uf_s*7.65+(1.0-uf_s)*22.0)
 G=None;h=None;F=None;at=None;aq=None
 if run_same_matrix:
  G=_same_matrix_full_vs_proxy_z12(U=1024,seed=20261121,W_lim=60);h={"U1024_W60":G};R=G["full_entries_over_proxy_entries"]
  ay=((4096,200),(8192,200),(16384,200))if run_u32k else((4096,200),(8192,200))
  for aW,aV in ay:I=_same_matrix_full_vs_proxy_z12(U=aW,seed=20261121,W_lim=aV);assert I["full_nl_le_proxy_nl"]and I["full_fvs_le_proxy_fvs"]and I["full_explicit"]["lost"]==0 and I["proxy_same_matrix"]["lost"]==0 and I["full_explicit"]["surp"]==6 and I["proxy_same_matrix"]["surp"]==6;assert I["full_entries_over_proxy_entries"]<R;R=I["full_entries_over_proxy_entries"];h[f"U{aW}_W{aV}"]=I
  F=same_matrix_coupled_2d_np_live(log2U=16,seed=1,W_lim=200);at=_alg_bridge_177_from_2core(*_collect_2core(10000,600),CHI,R0);aq=_alg_bridge_774()
 return dict(tower="unscreened_zero_oracle_2sided_Q15_p7_r181_chi7",polys="g=X^3-w^2, f=X^3-(w-1)*w^2 (congruent mod pi=(7,h_pi), non-isomorphic N(w-1)=3)",oracle_free_matrix_filter_solver=True,bad_cols_screened=0,rref_row_selection=False,rels_2core=len(rels),orbits_2core=q,orbits_f=nf_o,orbits_g=ng_o,rk_M_2core=O,rk_A_2core=P,nullity_2core=len(ao),merged_pivots=len(f),live_cols=N,cols_2core_lost=Q,s_sm=s_sm,cb_zero_drop_rows_retained=len(live_idx),cb_dropped_rows=0,cb_extra_rows_folded=e_cb,gen_exp_unit=round(l,4),gen_k5_hex6=round(J,3),syn_matched_exp_unit=round(sum(aA)/4.0,4),syn_matched_k5_hex6=round(sum(syn_k5)/4.0,3),bw_rank_Cd=rC,bw_rank_Oe_good=ag,bw_rank_Oe_bad=an,bw_rank_OeA=rO,bw_rank_H=rH,cb_draw2_rank_M=aO,cb_draw2_rank_A=aR,cb_draw2_bw_Cd=aQ,cb_draw2_bw_H=aP,cb_zero_drop_rank_and_bw_preserved=True,
 posthoc_bsgs_lam=lam,posthoc_bsgs_nz_dlogs=aS,posthoc_exact_f=aa,gamma0_blind_unblind_lambda_cancel_ok=True,posthoc_exact_g=W,posthoc_total_rels=len(rels),same_matrix_full_vs_proxy=G,same_matrix_full_vs_proxy_ladder=h,same_matrix_coupled_2d_np_u16=F,genuine_alg_177=at,genuine_alg_774=aq,checks_ok=True,)
def check_sigmaB_exactness_live(build_G1w,build_WS_1w,mat_mul,M_1W,norm_q15_z,U_BLS):
 import struct;G=build_G1w();W,S=build_WS_1w();sp=math.sumprod
 def _mk_mv(M):
  sp_r=[tuple((j,M[i][j])for j in range(len(M[i]))if M[i][j])for i in range(len(M))]
  def _f(v):return[sum(c*v[j]for j,c in r)for r in sp_r]
  return _f
 mvW=_mk_mv(W);mvS=_mk_mv(S);G_t=tuple(tuple(r)for r in G);g0,g1,g2,g3,g4,g5,g6,g7=G_t
 def q_1w(v):return v[0]*sp(g0,v)+v[1]*sp(g1,v)+v[2]*sp(g2,v)+v[3]*sp(g3,v)+v[4]*sp(g4,v)+v[5]*sp(g5,v)+v[6]*sp(g6,v)+v[7]*sp(g7,v)
 I8=[[1 if i==j else 0 for j in range(8)]for i in range(8)];G12_6=[];Z=I8
 for _ in range(4):
  cur_w=Z
  for _ in range(3):assert all(cur_w[i][j]==0 for i in range(2,8)for j in range(2));G12_6.append(tuple(tuple(row[2:])for row in cur_w[2:]));cur_w=mat_mul(W,cur_w)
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
 fp_rec(7,30.0);seen=set();D=K=dup=J=0
 for b in pts:
  if b in seen:continue
  orb=set();cs=list(b)
  for _ in range(4):
   cw=list(cs)
   for _ in range(3):orb.add(tuple(cw));cw=mvW(cw)
   cs=mvS(cs)
  seen|=orb
  if len(orb)==12:
   D+=1;h=sum(1 for x in orb if in_D12(x))
   if h==1:K+=1
   elif h>1:dup+=1
   else:J+=1
 assert dup==0 and J==0 and len(pts)==2940 and D==239 and K==239
 def _pows_1w(s,p):s3=pow(s,3,p);s5=pow(s,5,p);s6=(s3*s3)%p;s9=(s6*s3)%p;return(1,s5,s3,(s3*s5)%p,s6,(s6*s5)%p,s9,(s9*s5)%p)
 def eval_1w_pows(v,pw,p):return(v[0]*pw[0]+v[1]*pw[1]+v[2]*pw[2]+v[3]*pw[3]+v[4]*pw[4]+v[5]*pw[5]+v[6]*pw[6]+v[7]*pw[7])%p
 rng=random.Random(20261119);R2_a,R2_b=80.0,70.0;ae=(1.00,1.50,2.00);a=[];seen_a=set()
 while len(a)<40:
  v0=[rng.randint(-2,2)for _ in range(8)]
  if not any(v0):continue
  v1=mvS(v0);v2=mvS(v1);v3=mvS(v2);orb=[tuple(x)for x in(v0,v1,v2,v3)]
  if len(set(orb))!=4 or any(x in seen_a for x in orb):continue
  qa=q_1w(v0)/R2_a;a0_p=[sum(M_1W[i][j]*v0[j]for j in range(8))for i in range(8)];_na0=abs(norm_q15_z(a0_p));_v2=(_na0&-_na0).bit_length()-1 if _na0 else 8;cls=0 if _v2==0 else(1 if _v2==4 else 2)
  for _vk in(v1,v2,v3):_akp=[sum(M_1W[i][j]*_vk[j]for j in range(8))for i in range(8)];_nak=abs(norm_q15_z(_akp));_v2k=(_nak&-_nak).bit_length()-1 if _nak else 8;assert(0 if _v2k==0 else(1 if _v2k==4 else 2))==cls
  if qa<=ae[cls]:seen_a.update(orb);a.append(([v0,v1,v2,v3],cls))
 A=[];O=set()
 while len(A)<35:
  tail=[0]+[rng.randint(-1,1)for _ in range(7)]
  if not in_D12(tail):continue
  tt=tuple(tail)
  if tt in O:continue
  y=[]
  for b0 in range(-6,7):
   bv=list(tail);bv[0]=b0;assert in_D12(bv)
   if q_1w(bv)<=R2_b:y.append((b0,bv))
  if len(y)>=4:O.add(tt);A.append((tail,y))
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
 o=mis=0;MASK=(1<<64)-1;OID_M=(1<<55)-1;BIT57=1<<57;CLR57=MASK^BIT57;H=list(range(-80,80))
 for ah,(side,p,sk,r)in enumerate(f):
  tier=ah%3;s0=sk[0];L=pow(r,-1,p);pw0=_pows_1w(s0,p)
  if tier==0:
   hsb=[0]*p;kbuf=[]
   for m in range(4):
    for vs,_ in a:ka=(eval_1w_pows(vs[m],pw0,p)*L)%p;hsb[ka]+=1;kbuf.append(ka)
   l=[0]*(p+1);cur=0
   for qi in range(p):l[qi+1]=cur;cur+=hsb[qi]*8
   fba=bytearray(cur);z=0
   for m in range(4):
    x_om=m<<55
    for _ in range(len(a)):ka=kbuf[z];z+=1;struct.pack_into("<Q",fba,l[ka+1],x_om|((ka&63)<<58));l[ka+1]+=8;x_om+=1
   off=l;flat=bytes(fba);fu64=struct.unpack(f"<{len(flat)//8}Q",flat);off8=[x>>3 for x in off]
  elif tier==1:
   n_sb=(p+7)//8;hsb=[0]*n_sb;kbuf=[]
   for m in range(4):
    for vs,_ in a:ka=(eval_1w_pows(vs[m],pw0,p)*L)%p;hsb[ka>>3]+=1;kbuf.append(ka)
   off=[0]
   for c in hsb:off.append(off[-1]+c*8)
   fba=bytearray(off[-1]);pos=list(off[:-1]);z=0
   for m in range(4):
    x_om=m<<55
    for _ in range(len(a)):ka=kbuf[z];z+=1;sbi=ka>>3;struct.pack_into("<Q",fba,pos[sbi],x_om|((ka&63)<<58));pos[sbi]+=8;x_om+=1
   flat=bytes(fba);fu64=struct.unpack(f"<{len(flat)//8}Q",flat);off8=[x>>3 for x in off]
  else:
   n_sb=(p+63)//64;slot=[MASK]*n_sb;ovf={};F=0x3800000000000000;ovf_adj=(F-(1<<61))&MASK;C=BIT57;d_a0=(4*L)%p
   for m in range(4):
    x_om=m<<55;B=None;T=None;ka=0
    for vs,ad in a:
     av=vs[m];Y=(eval_1w_pows(av,pw0,p)*L)%p
     if B is not None and av[1:]==B[1:]and av[0]==B[0]+4:ka=(ka+d_a0)%p;assert ka==Y and ad==T
     else:ka=Y
     B=av;T=ad;sbi=ka>>6;rec=x_om|((ka&63)<<58);x_om+=1;cv=slot[sbi]
     if cv==MASK:slot[sbi]=rec
     else:ovf[F+16*(C&(BIT57-1))]=(rec,cv);slot[sbi]=C;C+=1
  for k in range(4):
   s_k=sk[k];pwk=_pows_1w(s_k,p);aa=(-k)&3;ac=[(eval_1w_pows(vs[0],pwk,p),eval_1w_pows(vs[1],pwk,p),eval_1w_pows(vs[2],pwk,p),eval_1w_pows(vs[3],pwk,p))for(vs,cls)in a];N=list(A)+[(A[0][0],[(b0,[b0]+A[0][0][1:])for b0 in H])]
   for tail,y in N:
    L_b=len(y);k0=eval_1w_pows(y[0][1],pwk,p);slabs=[[{}for _ in range(64)]for _ in range(7)];tx_bufs=[[]for _ in range(7)]
    def _drain_tx(sid):
     for ptr in tx_bufs[sid]:cl=ptr>>58;key=(ptr&OID_M,(ptr>>55)&3);slabs[sid][cl][key]=slabs[sid][cl].get(key,0)+1
     tx_bufs[sid].clear()
    def _emit_to(sid,ptr):
     assert-1<=sid<=7 and((ptr>>57)&1)==0
     if 0<=sid<7:
      tx_bufs[sid].append(ptr)
      if len(tx_bufs[sid])>=16:_drain_tx(sid)
    col0=0;Q=L_b;ks=k0
    while Q>0:
     Lr=min(Q,p-ks);ke=ks+Lr
     if tier==0:
      xt0=((((col0-ks)&63)<<58)|(aa<<55))&MASK;sid=col0>>6;oc=ks;oe=ke
      if(col0&63)!=0:
       on=min(oc+(64-(col0&63)),oe);assert 0<=oc<=on<=p
       for rec in fu64[off8[oc]:off8[on]]:_emit_to(sid,((rec+xt0)&CLR57)&MASK)
       oc=on;sid+=1
      x21=(oe-oc)>>6
      for _ in range(x21):
       assert 0<=oc and oc+64<=oe<=p
       for rec in fu64[off8[oc]:off8[oc+64]]:_emit_to(sid,((rec+xt0)&CLR57)&MASK)
       oc+=64;sid+=1
      if oc<oe:
       assert 0<=oc<oe<=p
       for rec in fu64[off8[oc]:off8[oe]]:_emit_to(sid,((rec+xt0)&CLR57)&MASK)
     elif tier==1:
      I=(col0-ks)&63;ag=(-I)&63;xt0=((I<<58)|(aa<<55))&MASK;q=ks>>3;e=(ke+7)>>3;assert 0<=q<e<=len(off)-1;X=((ag>>3)-(q&7))&7
      if X>0:
       E=(col0+8*q-ks)>>6;qp=min(q+X,e)
       for rec in fu64[off8[q]:off8[qp]]:_emit_to(E,((rec+xt0)&CLR57)&MASK)
       q=qp
      if q<e:
       if I==0:
        E=(col0+8*q-ks)>>6;x21=(e-q)>>3
        for _ in range(x21):
         assert q+8<=e<=len(off)-1
         for rec in fu64[off8[q]:off8[q+8]]:_emit_to(E,((rec+xt0)&CLR57)&MASK)
         q+=8;E+=1
        if q<e:
         for rec in fu64[off8[q]:off8[e]]:_emit_to(E,((rec+xt0)&CLR57)&MASK)
       else:
        s_lo=(col0+8*q-ks-1)>>6;x21=(e-q)>>3
        for _ in range(x21):
         assert q+8<=e<=len(off)-1
         for rec in fu64[off8[q]:off8[q+1]]:s_raw=rec+xt0;_emit_to(s_lo+(1 if s_raw>MASK else 0),(s_raw&CLR57)&MASK)
         for rec in fu64[off8[q+1]:off8[q+8]]:_emit_to(s_lo+1,((rec+xt0)&CLR57)&MASK)
         q+=8;s_lo+=1
        if q<e:
         assert q+1<=e<=len(off)-1
         for rec in fu64[off8[q]:off8[q+1]]:s_raw=rec+xt0;_emit_to(s_lo+(1 if s_raw>MASK else 0),(s_raw&CLR57)&MASK)
         for rec in fu64[off8[q+1]:off8[e]]:_emit_to(s_lo+1,((rec+xt0)&CLR57)&MASK)
     else:
      cb0=col0-(ks&63);s_base=cb0>>6;I=cb0&63;xt0=((I<<58)|(aa<<55))&MASK;x4=ks>>6;x6=(ke-1)>>6;x21=(x6-x4)&MASK;cf_w=(x21>=1);x21=(x21-1)&MASK;si=x4;st=0
      def _emit_bkt(bi,s_off):
       b=slot[bi]
       if b==MASK:return
       while b&BIT57:val,b=ovf[(ovf_adj+((b<<4)&MASK))&MASK];a=val+xt0;_emit_to(s_base+s_off+(1 if a>MASK else 0),(a&CLR57)&MASK)
       a=b+xt0;_emit_to(s_base+s_off+(1 if a>MASK else 0),(a&CLR57)&MASK)
      if cf_w:
       while True:
        assert si+1<len(slot);x1_s,x2_s=slot[si],slot[si+1]
        if(x1_s&x2_s)!=MASK:_emit_bkt(si,st);_emit_bkt(si+1,st+1)
        si+=2;st+=2;cf_l=(x21>=2);x21=(x21-2)&MASK
        if not cf_l:break
      x21=(x21+2)&MASK
      if x21!=0:assert x21==1 and si<len(slot);_emit_bkt(si,st)
     col0+=Lr;Q-=Lr;ks=0
    for _sid in range(7):_drain_tx(_sid)
    u={}
    for t in range(L_b):
     for key,cnt in slabs[t>>6][t&63].items():u[(key[0],key[1],t)]=cnt
    if tier==0:
     for t in range(L_b,7*64):assert not slabs[t>>6][t&63]
    g={}
    for t,(b0,bv)in enumerate(y):
     rbs=(r*eval_1w_pows(bv,pwk,p))%p
     for oid,ev4 in enumerate(ac):
      for mm in range(4):
       if ev4[mm]==rbs:kk=(oid,mm,t);g[kk]=g.get(kk,0)+1
    if u!=g:mis+=len(set(u.items())^set(g.items()))
    o+=sum(g.values())
 assert mis==0 and o>5000;return dict(d12_pts=len(pts),d12_orb12=D,d12_exact1=K,d12_dups=dup,d12_missed=J,tables=len(f),ideals=4*len(f),n_slabs=7,long_chord_cols=len(H),gt_hits=o,arch="Arch4-K2-Lq75-M7-W1W8Dir64-Bit57-U8Fused",mismatches=mis)
def verify_v06_kernels_extra(parsed,coll,la,r_bls,ntt3_primes):
 import math,random;rng=random.Random(20261124);M64=(1<<64)-1;J=(1<<55)-1;S=1<<57;R=M64^S;pb=509;nsb1=((pb+15)//16)*16;db=137;pmsb=pb-db;xk=41
 for _pt in((1<<64)-59,(1<<64)-1,(1<<63)+1,pb):
  for _aa in(0,1,_pt//2,_pt-2,_pt-1):
   for _bb in(0,1,_pt//2,_pt-2,_pt-1,(_pt-_aa)%_pt):_x3=(_pt-_bb)&M64;_x1=(_aa-_x3)&M64;_x2=(_aa+_bb)&M64;_res=_x1 if _aa>=_x3 else _x2;assert _res==(_aa+_bb)%_pt
 C=4000000;assert 8*C<(1<<64)and 8*int(0.9351*(1<<58))<(1<<61)<(1<<64);w=0x10000000;f=[0]*(nsb1+1);f[0]=w;v=[];ref1=[[]for _ in range(nsb1)]
 for _ in range(256):
  for _j in range(8):xk=(xk-pmsb)if xk>=pmsb else(xk+db);v.append(xk);f[xk+1]+=8
 xcur=w
 for s in range(0,nsb1,8):
  for j in range(8):_cb=f[s+j+1];f[s+j+1]=xcur;xcur+=_cb
 G={};xom=0
 for kv in v:rec=((kv&63)<<58)|xom;oid=xom&J;mb=(xom>>55)&3;xom+=1;ptr=f[kv+1];G[ptr]=rec;f[kv+1]=ptr+8;ref1[kv].append(((kv&63)<<58)|(mb<<55)|oid)
 for s in range(nsb1):assert[G[a]for a in range(f[s],f[s+1],8)]==ref1[s]
 nsb8=(((pb+7)//8)+15)//16*16;pos8=[0]*(nsb8+1);pos8[0]=w;ref8=[[]for _ in range(nsb8)]
 for kv in v:pos8[(kv>>3)+1]+=8
 xcur=w
 for s in range(0,nsb8,8):
  for j in range(8):_cb=pos8[s+j+1];pos8[s+j+1]=xcur;xcur+=_cb
 F={};xom=0
 for kv in v:s=kv>>3;rec=((kv&63)<<58)|xom;oid=xom&J;mb=(xom>>55)&3;xom+=1;ptr=pos8[s+1];F[ptr]=rec;pos8[s+1]=ptr+8;ref8[s].append(((kv&63)<<58)|(mb<<55)|oid)
 for s in range(nsb8):assert[F[a]for a in range(pos8[s],pos8[s+1],8)]==ref8[s]
 B8=(pb+7)//8
 for p,l in((pb-1,0),(pb-5,0),(pb-9,0),(pb-32,0),(0,0),(0,5),(0,8),(0,9),(8,8)):
  O=min(pb,p+160);q_w=p>>3;qe_w=(O+7)>>3;assert 0<=q_w<qe_w<=B8;E=(l-p)&63;D=(-E)&63;y=((D>>3)-(q_w&7))&7;e=min(q_w+y,qe_w);N=(qe_w-e)>>3;h=e+8*N;assert h<=qe_w<=B8 and(h==qe_w or h+1<=qe_w<=B8)
  if p==0 and l==9:assert y==6 and(pos8[6]-pos8[0])//8>=4 and e<qe_w and((l+8*e-p-1)>>6)==0
 m=0.0
 for n in range(1,201):
  q8,r8=divmod(n,8)
  for rt_b,K,k4,k2,k1 in((5.75,44,22,11,6),(6.75,52,26,13,7)):op8=4+q8*K+((k4+1 if(r8&4)else 1)+(k2+1 if(r8&2)else 1)+(k1+1 if(r8&1)else 1)if r8 else 0);m=max(m,op8-rt_b*n)
 assert 12.0+m<=19.25+1e-12
 for _c in range(256):_v=[(_c>>i)&1 for i in range(8)];_v2=[_v[0]+2]+_v[1:];_v4=[_v[0]+4]+_v[1:];assert all((_v2[i]-_v[i])%2==0 for i in range(8))and all((_v4[i]-_v[i])%4==0 for i in range(8))
 _B17=1<<17;_B18=1<<18;c=[131064,131064];d=0
 for A in(20000,16385,16384,31,15,1):
  if c[0]&_B17:c[0]=0
  for _ in range(A//16):
   c[0]+=128;d=max(d,c[0])
   if c[0]&_B17:c[0]=0
  c[0]+=8*(A%16);d=max(d,c[0]);assert c[0]<_B18
 for H,I in((20000,20000),(16385,16385),(7,15)):
  if c[0]&_B17:c[0]=0
  if c[1]&_B17:c[1]=0
  for _ in range(H//4):
   for _j in range(4):c[_j&1]+=8;d=max(d,c[0],c[1])
   if c[0]&_B17:c[0]=0
   if c[1]&_B17:c[1]=0
  for _j in range(H%4):c[0]+=8;d=max(d,c[0])
  for _ in range(I//16):
   c[0]+=128;d=max(d,c[0])
   if c[0]&_B17:c[0]=0
  c[0]+=8*(I%16);d=max(d,c[0]);assert c[0]<_B18 and c[1]<_B18
  for _d in range(32):
   c[0]+=8;d=max(d,c[0])
   if c[0]&_B17:c[0]=0
 assert d<=131216<_B18;z=t=-1e9
 for n in range(1,201):
  q4,r4=divmod(n,4)
  for P,M,k2,k1 in((2.75,11,5,4),(3.75,15,7,5)):op4=2+q4*M+(k2 if(r4&2)else 1)+(k1 if(r4&1)else 1);z=max(z,op4-P*n)
  t=max(t,0.0)
 assert 13.0+z+t<=float(coll["c_sb_hdr_u2"])+1e-12
 for Q,B in(("rev_b2_emit_split_id_u1",False),("rev_b2_emit_split_c123_u1",True)):
  u=parsed[Q]["insns"];assert len(u)==(11 if B else 10)and u[-2]=="subs x_cnt, x_cnt, #8" and u[-1].startswith("b.ne ")
  for _ni in(1,2,3,7,16,33):
   _t0=((5<<58)|((2<<55)if B else 0));_b10,_b11=[],[]
   for _j in range(_ni):
    _rec=(((_j*13)&63)<<58)|((_j&3)<<55)|(_j+1);_s=_rec+_t0;_car=(_s>>64)&1;_v=_s&M64
    if B:_v&=R
    (_b10 if _car else _b11).append(_v)
   assert len(_b10)+len(_b11)==_ni and all(((_v>>57)&1)==0 for _v in _b10+_b11)
 for kl in range(256):[rng.randrange(64)for _ in range(kl)]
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
 nb=680;L_g=math.ceil(nb/64);x=(nb/24.0)*(64.0*L_g+544.0);k=0
 for _ in range(48):a=rng.getrandbits(nb)|(1<<(nb-1));b=rng.getrandbits(nb)|(1<<(nb-1));g,o=_leh_gcd(a,b);assert g==math.gcd(a,b);k=max(k,o)
 f0,f1=1,1
 while f1.bit_length()<nb:f0,f1=f1,f0+f1
 gf,of=_leh_gcd(f1,f0);assert gf==1 and max(k,of)<x;mu_r=(1<<318)//r_bls
 for Av in[0,1,-1,r_bls,-r_bls,2*r_bls-1,-(2*r_bls-1),(1<<290),-(1<<290),4096*255*(r_bls-1)]+[rng.randint(-(1<<290),1<<290)for _ in range(64)]:
  U=abs(Av);top=(U>>254)&M64;qh=(top*mu_r)>>64;rem=U-qh*r_bls;assert 0<=rem<2*r_bls
  if rem>=r_bls:rem-=r_bls
  if Av<0 and rem!=0:rem=r_bls-rem
  assert rem==Av%r_bls
 return dict(r1_build_u8_ls64_ok=True,ss_ntt3_2p49_delegated=True,lehmer_max_ops=max(k,of),lehmer_bound=round(x,1),row_red5_57_ok=True)
LN2=math.log(2.0)
def missing_recon_z12(log2U=15,seed=1,lf=77.00,lg=78.00,nf=535.22,ng=660.87,excess=0.270,p_f=60.3,p_g=61.1,ret_f=0.84970,ret_g=0.79135,sbf=420.0,sbg=470.0,sl_g_tgt=496.0,delta_jw=42,q_step=4.0,p_min_f=29,p_min_g=27,c_exp=0.032):
 import bisect as _bs,random as _rd,filtsim_z12 as _FS,cm_models as _CM;rg=_rd.Random(seed);Us=1<<log2U;uf,ug=nf/lf,ng/lg;LiBf=(2.0**lf)/(lf*LN2);LiBg=(2.0**lg)/(lg*LN2);LiBs=LiBf+LiBg;Upf=int(round(Us*LiBf/LiBs));Upg=Us-Upf;nr=int(round(excess*Us));rf0,rg0=_FS.rho_exact(uf),_FS.rho_exact(ug);nt=1000;ts,O,N=_FS._get_cdf_nb(lf,lg,0.80);w=[];cl=[];y=[];ds=0.20/nt;_bl=_bs.bisect_left;_rnd=rg.random;_exp=math.exp;B=_CM._RHO_C_REV;C=_CM._RHO_C_LEN;_rx=getattr(_FS.rho_exact,"__wrapped__",_FS.rho_exact);_NB=4096;o=float(nr)
 for A,cnt,(cm,l_lo,R,l_eq),u_s,r0_s,L,ps,rm in((0,Upf,O,uf,rf0,lf,p_f,ret_f),(1,Upg,N,ug,rg0,lg,p_g,ret_g)):
  _ir0=(excess*LiBs/r0_s)if r0_s>0.0 else 0.0;K=-L*LN2;H={}
  for _kk in range(max(1,int(u_s-1.0)),min(C,int(u_s-0.8)+2)):
   _cs=B[_kk];_n4=len(_cs)&~3;H[_kk]=(tuple((_cs[i],_cs[i+1],_cs[i+2],_cs[i+3])for i in range(0,_n4,4)),_cs[_n4:])
  for _ in range(cnt):
   rv=_rnd();bi=int(rv*_NB)
   if bi>=_NB:bi=_NB-1
   ix=l_eq[bi]
   if ix<0:ix=_bl(cm,rv,l_lo[bi],R[bi])
   if ix>=nt:ix=nt-1
   t=ts[ix]+(_rnd()-0.5)*ds;lb=L*t;ut=u_s-t
   if ut<=1.0:rv_u=1.0
   else:
    ku=int(ut)
    if ut>ku:ku+=1
    ce=H.get(ku)
    if ce is not None:
     x=ku-ut;v=0.0
     for c0,c1,c2,c3 in ce[0]:v=(((v*x+c0)*x+c1)*x+c2)*x+c3
     for c in ce[1]:v=v*x+c
     rv_u=v if v>0.0 else 0.0
    else:rv_u=_rx(ut)
   j=_ir0*rv_u*_exp(t*K);w.append(o if j>o else j);bl_r=j*(rm if lb>ps else 1.0);cl.append(o if bl_r>o else bl_r);y.append((A,lb,lb if lb>ps else 0.0))
 nc=len(cl);b=0.28 if log2U<=14 else 0.56;e=1.0/q_step;_if=min(13,max(0,p_min_f-22));_ig=min(13,max(0,p_min_g-22));_mf0,_mf1,_mf2=_FS._BSM_M535[_if];_sf0,_sf1,_sf2=_FS._BSM_S535[_if];_mg0,_mg1,_mg2=_FS._BSM_M542[_ig];_sg0,_sg1,_sg2=_FS._BSM_S542[_ig];_tlo=24 if q_step>4.0 else 30;_fl=math.floor;_sq=math.sqrt;_gs=rg.gauss;z=(delta_jw<0);M=float(delta_jw);p=1.0/504.0;T=_FS._poisson;_rb=rg._randbelow;_smp=rg.sample
 while True:
  a=max(nr,int(math.ceil(nr/b)));I=a/nr;row_bf=[0.0]*a;row_bg=[0.0]*a;u=[0.0]*a;s=[0.0]*a;n=[0]*a;m=[0]*a;q=[];_spa=q.append;J=range(a);G=0.90*a
  for c in range(nc):
   lm_c=w[c]*I
   if lm_c>G:lm_c=G
   if lm_c<=0.0:continue
   if lm_c<25.0:
    Lm=_exp(-lm_c);pm=_rnd()
    if pm<=Lm:continue
    k=1
    while True:
     pm*=_rnd()
     if pm<=Lm:break
     k+=1
   else:
    k=round(_gs(lm_c,_sq(lm_c)))
    if k<=0:continue
   if k>a:k=a
   sd_c,lb_c,Q=y[c];h=(Q>0.0);w_q=0 if h else int(_fl(lb_c*e+0.5));rb_a=row_bf if sd_c==0 else row_bg;rs_a=u if sd_c==0 else s;ws_a=n if sd_c==0 else m
   if k==1:
    r=_rb(a)
    if h:rb_a[r]+=lb_c
    else:rs_a[r]+=lb_c;ws_a[r]+=w_q
    _spa((c,(r,)))
   else:
    rs_c=_smp(J,k)
    if h:
     for r in rs_c:rb_a[r]+=lb_c
    else:
     for r in rs_c:rs_a[r]+=lb_c;ws_a[r]+=w_q
    _spa((c,rs_c))
  surv=[];_sa=surv.append
  for r in range(a):
   bf_r=row_bf[r];bg_r=row_bg[r]
   if bf_r>sbf or bg_r>sbg:continue
   z1=_gs(0.0,1.0);z2=_gs(0.0,1.0);z3=_gs(0.0,1.0);z4=_gs(0.0,1.0);z5=_gs(0.0,1.0);z6=_gs(0.0,1.0);ng_r=ng+12.34*z1;nf_r=nf+16.64*(-0.237*z1+0.97150965*z2);tgu=int(_fl((ng_r-sl_g_tgt)*e+0.5))
   if tgu<_tlo:tgu=_tlo
   elif tgu>115:tgu=115
   rf_m=nf_r-bf_r-u[r];rf_m=0.0 if rf_m<0.0 else rf_m;rg_m=ng_r-bg_r-s[r];rg_m=0.0 if rg_m<0.0 else rg_m;srf=_sq(rf_m);srg=_sq(rg_m);g=(_mf0+_mf1*srf+_mf2*rf_m)+(_sf0+_sf1*srf+_sf2*rf_m)*z3;g=0.0 if g<0.0 else(rf_m if g>rf_m else g);f=(_mg0+_mg1*srg+_mg2*rg_m)+(_sg0+_sg1*srg+_sg2*rg_m)*z4;f=0.0 if f<0.0 else(rg_m if f>rg_m else f);sv_f=rf_m-g;sv_g=rg_m-f;P=n[r]+int(_fl(sv_f*e+_sq(sv_f*p)*z5+0.5));D=m[r]+int(_fl(sv_g*e+_sq(sv_g*p)*z6+0.5));l=int(_fl((nf_r+ng_r+M)*e+0.5))if z else(tgu+delta_jw)
   if l<tgu:l=tgu
   if D>=tgu and(P+D)>=l:_sa(r)
  if len(surv)>=nr:
   d=[-1]*a
   for S,r in enumerate(surv[:nr]):d[r]=S
   assert all(row_bf[r]<=sbf+1e-9 and row_bg[r]<=sbg+1e-9 for r in surv[:nr]);break
  b*=0.5;assert b>1e-6
 rc=[[]for _ in range(nr)];cr=[[]for _ in range(nc)];rd=[0]*nc
 for c,rs_c in q:
  crc=cr[c];F=0
  for r in rs_c:
   sr=d[r]
   if sr>=0:rc[sr].append(c);crc.append(sr);F+=1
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
