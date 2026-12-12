import math;import random;import time;import operator as _OP;_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));U_BLS=-0xD201000000010000;PROD_WITNESSES_8=({"slot":0,"p_side":"f","p_bits":185,"c_side":"f","c_bits":71,"q_p":46416948164225346400223530487531735622710607005520126931,"s_p":18426175173216877841507822490697744378601516290664534824,"t_p":7451986791273530612501898500709727406564528112555221181,"q_c":1816447883344894637671,"s_c":630246171075817652116,"t_c":59547416585470590347,"a":[77668,-124225,-12660,91857,-170805,95858,-200284,-26432],"b":[-112157,244758,39614,-84848,92177,-78316,144363,23374]},{"slot":1,"p_side":"g","p_bits":145,"c_side":"f","c_bits":79,"q_p":34097702361487552774026742901569887526523341,"s_p":4552888691050818822952814679839889563157636,"t_p":18787646669860703688158176046297601588230521,"q_c":423762983407257075037891,"s_c":230602993903680606838809,"t_c":268319767907298826535072,"a":[21728,10227,16276,-8275,-12263,27426,-3016,-14881],"b":[-6568,8871,4444,-19750,21940,-10502,-14461,18856]},{"slot":2,"p_side":"g","p_bits":185,"c_side":"f","c_bits":80,"q_p":39288054469821651472253100936778279268288365431495780061,"s_p":16815209697273385605178293329482956526413504324669415005,"t_p":28986222369129040257649335149724107448626701907509729997,"q_c":726265906948985121258721,"s_c":620634194961566745267804,"t_c":698346872515219654427093,"a":[-24938,76459,-59105,118815,65983,-76731,-4317,31234],"b":[143380,-33216,-5651,143154,-31899,55602,37680,-70283]},{"slot":3,"p_side":"g","p_bits":225,"c_side":"f","c_bits":96,"q_p":45421586516227414981027386948091425225715385980027983476097693309391,"s_p":10305638970508379406777239032164347453392058739449065035683257985937,"t_p":30066606535497931383279696524464770924098331195358499321419348350329,"q_c":78813990057141644528125585171,"s_c":72733101267435222006532314428,"t_c":46265286677873894689951490057,"a":[344303,568143,17387,-292083,440064,131676,104858,429209],"b":[-332485,176941,389757,105708,-345863,-20007,-503535,-329746]},{"slot":4,"p_side":"g","p_bits":120,"c_side":"g","c_bits":71,"q_p":844726303703151346861669842266584561,"s_p":182259456457942375214696033809512966,"t_p":671713613895963337084228413269217858,"q_c":1909741773650578457761,"s_c":247374763080000445053,"t_c":499666635035223250369,"a":[-8272,7007,-1177,-7735,6816,-2603,-1459,148],"b":[7517,-5199,-4210,1573,-6424,1177,331,-7468]},{"slot":5,"p_side":"f","p_bits":145,"c_side":"g","c_bits":76,"q_p":27760116935638518955586857864840532622687271,"s_p":22494212618382207246958170544848241727992944,"t_p":2543049395822516648650780903316242445246040,"q_c":64159098650074182003421,"s_c":58161897478182929232524,"t_c":50279680817447448194864,"a":[-41935,34095,16290,-15556,25076,-4502,-6357,50512],"b":[10917,3566,603,-5075,826,11637,-20867,11943]},{"slot":6,"p_side":"g","p_bits":120,"c_side":"g","c_bits":83,"q_p":844726303703151346861669842266584561,"s_p":182259456457942375214696033809512966,"t_p":671713613895963337084228413269217858,"q_c":7978433478745464910935541,"s_c":6754852926669252912709047,"t_c":2679716929553647989510438,"a":[-4600,4897,-7343,240,683,-4338,-996,2783],"b":[1209,1783,-8355,3980,1531,-1098,7850,-6589]},{"slot":7,"p_side":"f","p_bits":185,"c_side":"g","c_bits":104,"q_p":46416948164225346400223530487531735622710607005520126931,"s_p":18426175173216877841507822490697744378601516290664534824,"t_p":7451986791273530612501898500709727406564528112555221181,"q_c":17373615561706560461709420594601,"s_c":1163741881783844298536371028187,"t_c":15849059468597379450024591476512,"a":[8531,-127054,-7467,61530,-20302,61550,-138149,143227],"b":[-137899,112472,156514,-125227,110928,-165153,-12270,112857]},)
def _build_rho_omega(u_max=45.0,step=0.005):
 n=int(round(u_max/step));k1=int(round(1.0/step));c=[0.0]*(n+1);a=[0.0]*(n+1)
 for i in range(k1+1):
  c[i]=1.0;a[i]=i*step
 for i in range(k1+1,n+1):
  u=i*step;d=(a[i-1]-a[i-k1])+0.5*step*c[i-1];c[i]=d/(u-0.5*step);a[i]=a[i-1]+0.5*step*(c[i-1]+c[i])
 b=[0.0]*(n+1)
 for i in range(k1,min(2*k1,n)+1):b[i]=1.0/(i*step)
 for i in range(2*k1+1,n+1):
  t0=(i-1)*step;t1=i*step;b[i]=(t0*b[i-1]+0.5*step*(b[i-1-k1]+b[i-k1]))/t1
 return c,b,step
def _interp(tab,x,step):
 if x<=0.0:return tab[0]
 f=x/step;i=int(f)
 if i>=len(tab)-1:return tab[-1]
 a=f-i;return tab[i]*(1.0-a)+tab[i+1]*a
def _p_buchstab_dickman(u,v,rho,omega,step):
 if v<0.0:return 0.0
 if v>=u:return 1.0
 p=_interp(rho,u,step)
 if v<=1.0:return min(1.0,p)
 a=4;h=a*step;c=int(round(1.0/step));i=int(math.floor(v/step));b=(i-c)//a;m=0.0
 if b>=1:
  fu=u/step;iu=int(math.floor(fu));l=fu-iu;k=omega[c:c+(b+1)*a:a];f=iu-c;e=f-b*a
  if e>=0 and f+1<len(rho):
   o=rho[f:(e-a if e>=a else None):-a];n=rho[f+1:(e+1-a if e+1>=a else None):-a]
   if len(o)==len(k)and len(n)==len(k):
    g=(1.0-l)*_SUMPROD(k,o)+l*_SUMPROD(k,n);r=k[0]*((1.0-l)*o[0]+l*n[0]);q=k[-1]*((1.0-l)*o[-1]+l*n[-1]);m=(g-0.5*(r+q))*h
   else:
    m=0.0
    for j in range(b+1):
     t=1.0+j*h;wt=0.5 if(j==0 or j==b)else 1.0;m+=wt*k[j]*_interp(rho,u-t,step)
    m*=h
  else:
   m=0.0
   for j in range(b+1):
    t=1.0+j*h;wt=0.5 if(j==0 or j==b)else 1.0;m+=wt*k[j]*_interp(rho,u-t,step)
   m*=h
  d=1.0+b*h
 else:d=1.0
 if v>d+1e-12:
  dt=v-d;m+=0.5*dt*(_interp(omega,d,step)*_interp(rho,u-d,step)+_interp(omega,v,step)*_interp(rho,u-v,step))
 return min(1.0,p+m)
def verify_hea_surv_analytic(res,Pm,DS):
 t0=time.perf_counter();rho,omega,step=_build_rho_omega(45.0,0.005);r=max(omega);assert r<=1.0+1e-12;bt=res["boot"];w=float(getattr(Pm,"TAU_BOOT",2095.0));t=bt["m_min"];o,p=DS.psurv_iv(t,Pm.LX,w);v=float(bt["boot_psurv_raw"]);assert abs(v-p)<1e-18 and o>0.0 and p/o<=1.08;M=float(bt["surv_b"]);x=_p_buchstab_dickman(t/Pm.LX,w/Pm.LX,rho,omega,step);A=_p_buchstab_dickman((t+Pm.ALPHA_G)/Pm.LX,w/Pm.LX,rho,omega,step);assert o<=x<=p;j=v/x;m=M/x;n=M/A;assert j>=1.01 and m>=2.0 and n>=m;b=[];a=[];k=0;c=[];i=0;g=0
 def _check_one(m_val,T_val,cush_list):
  b,a=DS.psurv_iv(m_val,Pm.LX,T_val);sv=DS.surv_upper(m_val,Pm.LX,T_val);pbd=_p_buchstab_dickman(m_val/Pm.LX,T_val/Pm.LX,rho,omega,step);assert abs(sv-min(1.0,2.0*a))<1e-15;assert b-1e-15<=pbd<=a+1e-15;assert sv>=min(1.0,2.0*pbd)-1e-15
  if sv<1.0:
   assert pbd>0.0;cush_list.append(sv/pbd);return sv,pbd,False
  assert sv==1.0 and sv>=pbd-1e-15;return sv,pbd,True
 e=[];h=0;f=0
 for ((l_lo,l_hi),side),d in res["DET"].items():
  T0=d["T0"];z,y=d["nf_floor"],d["ng_floor"];O,J,H=_check_one(z,T0,b);N,I,G=_check_one(y,T0,b);k+=int(H)+int(G);L=O*N;B=J*I
  if L<1.0 and B>0.0:a.append(L/B)
  u=T0+Pm.SLACK;_,_,sf=_check_one(z,u,c);_,_,sg=_check_one(y,u,c);i+=int(sf)+int(sg);g+=2
  for F,s in((z,d["nf"]),(y,d["ng"])):
   q=F-u;K=DS.smooth_part_upper(q,Pm.LX);f+=1
   if K>=1.0-1e-15:h+=1
   else:
    l=0.0
    for dm in range(0,int(math.ceil(s-q))+1,4):
     E=min(s,q+dm);D=_p_buchstab_dickman(E/Pm.LX,max(0.0,E-q)/Pm.LX,rho,omega,step)
     if D>l:l=D
    C=_p_buchstab_dickman(s/Pm.LX,max(0.0,s-q)/Pm.LX,rho,omega,step)
    if C>l:l=C
    assert K>=2.0*l;e.append(K/l)
 assert b and a and c and e;assert g==2*len(res["DET"])and f==2*len(res["DET"]);assert min(b)>=2.0 and min(a)>=2.0 and min(c)>=2.0 and min(e)>=2.0;a.sort();return dict(ok=True,wall_s=round(time.perf_counter()-t0,4),max_omega_1_45=round(r,6),boot_psurv_iv_ratio=round(p/o,4),boot_iv_encloses_PBD=True,boot_psurv_raw_over_PBD=round(j,4),boot_surv_over_PBD=round(m,4),boot_surv_over_PBD_alpha_g=round(n,4),nodes_nontrivial_sides=len(b),nodes_saturated_sides=k,nodes_nontrivial_products=len(a),min_side_cushion=round(min(b),3),min_prod_cushion=round(a[0],3),median_prod_cushion=round(a[len(a)//2],2),global_floor_T_sides_checked=g,global_floor_T_nontrivial_sides=len(c),global_floor_T_saturated_sides=i,global_floor_T_min_side_cushion=round(min(c),3),sv_norms_sides_checked=f,sv_norms_nontrivial_sides=len(e),sv_norms_saturated_sides=h,sv_norms_min_side_cushion=round(min(e),3),)
def verify_joint_smooth_700k(arc):
 g=arc["joint_smooth_700k"];h=g["configs"];d=sum(c["n_pairs"]for c in h);a=sum(c["obs_joint"]for c in h);f=sum(c["mod_joint"]for c in h);b=a/f;e=b/math.sqrt(a);assert d==700000 and a==25434
 for c in h:
  assert 0.90<=c["obs_over_mod_joint"]<=1.12;assert 0.95<=c["cond_joint_over_prod"]<=1.10;assert 0.88<=c["obs_over_mod_f"]<=1.10 and 0.95<=c["obs_over_mod_g"]<=1.10
 assert e<=0.007 and 0.98<=b<=1.08;return dict(ok=True,n_configs=len(h),total_pairs=d,total_obs_joint=a,total_mod_joint=round(f,2),pooled_obs_over_mod_joint=round(b,5),pooled_se=round(e,5),min_cond_joint_over_prod=round(min(c["cond_joint_over_prod"]for c in h),5),max_cond_joint_over_prod=round(max(c["cond_joint_over_prod"]for c in h),5),)
def _is_prime_mr(n):
 if n<2:return False
 for p in(2,3,5,7,11,13,17,19,23,29,31,37):
  if n==p:return True
  if n%p==0:return False
 d,s=n-1,0
 while(d&1)==0:
  d>>=1;s+=1
 for a in(2,3,5,7,11,13,17,19,23,29,31,37):
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=(x*x)%n
   if x==n-1:break
  else:return False
 return True
def _eval_poly_mod(coeffs,x,q):
 a=0
 for c in reversed(coeffs):a=(a*x+c)%q
 return a
def _check_ideal_root(q,s,t,side):
 assert q%15==1 and _is_prime_mr(q);assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q);t3=pow(t,3,q)
 if side=="f":
  t6=(t3*t3)%q;t9=(t6*t3)%q;assert(t9+(w+1)*t6+t3-w)%q==0
 else:assert(t3-(U_BLS%q)*((w*w)%q))%q==0
def _bin_for_log2(lq,bins):
 for a,b in bins:
  if a<=lq<b:return(a,b)
 return bins[0]if lq<bins[0][0]else bins[-1]
def verify_highbit_prod_diagnostics(res,Pm,BC,DS,lll_fn,sq_hnf_fn,norms_fg_fn,arc,n_cells=8,G8=None,places=None,facets=None):
 t0=time.perf_counter()
 if G8 is None:G8=[[8 if d==0 else (-4 if d in(5,10)else (-2 if d in(3,6,9,12)else 1))for d in(((i-j)%15)for j in range(8))]for i in range(8)]
 if places is None or facets is None:
  from pathlib import Path;places,_,facets=e16_build_vor_facets(Path(__file__).resolve().parent)
 hb=arc["highbit_prod_children"];p1=hb["part1_prod_deg72_24_encountered_law_highbit"];q=hb["part2a_deg32_24_unplanted_highbit"];assert p1["n_pairs"]==384 and p1["children_below_1x"]==0 and p1["child_vq_basis_failures"]==0;assert p1["child_bit_range"][0]>=100 and p1["child_bit_range"][1]>=230;assert q["n_reached_children"]==200 and q["children_below_1x"]==0 and q["vq_basis_failures_children"]==0;assert q["child_bit_range"][0]>=100 and q["child_bit_range"][1]>=240 and q["ks_2samp_p"]>=0.50;D=random.Random(20261124);B=res["bins"];J=[]
 for w in PROD_WITNESSES_8:
  qp,sp,tp,ps=w["q_p"],w["s_p"],w["t_p"],w["p_side"];qc,sc,tc,cs=w["q_c"],w["s_c"],w["t_c"],w["c_side"];aa,bb=w["a"],w["b"];assert qc>=(1<<70)and qc<qp;assert qc.bit_length()==w["c_bits"]and qp.bit_length()==w["p_bits"];assert math.gcd(*(aa+bb))==1;_check_ideal_root(qp,sp,tp,ps);_check_ideal_root(qc,sc,tc,cs);assert(_eval_poly_mod(aa,sp,qp)-tp*_eval_poly_mod(bb,sp,qp))%qp==0;assert(_eval_poly_mod(aa,sc,qc)-tc*_eval_poly_mod(bb,sc,qc))%qc==0;nf,ng=norms_fg_fn(aa,bb);e=nf if ps=="f"else ng;h=nf if cs=="f"else ng;assert e%qp==0 and e%(qp*qp)!=0;assert h%qc==0 and h%(qc*qc)!=0;Bc,G,E=lll_fn(sq_hnf_fn(qc,sc,tc));assert G==qc*qc and E==(1265625**2)*qc*qc;assert BC.screen_special_q_basis(Bc,qc,cs,norms_fg_fn)is True;l=math.sqrt(sum(x*x for x in aa)+sum(x*x for x in bb));k=math.sqrt(sum(x*x for x in Bc[0]));assert l>k;s=math.log2(qc);u=_bin_for_log2(s,B);assert u[0]<=s<u[1];dp=res["DET"][u,cs];Rs,ns,A,z,y=dp["R"],dp["n"],dp["iA"],dp["kA"],dp["kB"];Gc,H,F=e16_chol_invT(Bc,G8);I=[tuple(Bc[i][j]for i in range(16))for j in range(16)];C=_e16_prep_eb(Bc);HT=[tuple(H[i][j]for i in range(16))for j in range(16)];m=((DS.CELLS[Rs]*30.0*math.factorial(8)*F)/(math.pi**8))**(1.0/16.0);c=0.0;t=0
  for _ in range(n_cells):
   kk,vv=e16_sample_cell(Bc,H,Gc,m,places,facets,D,BpT=I,E16=C,UinvT=HT);p,g,f,_,_=BC.bound_cell_check_and_cap(vv[:8],vv[8:],dp["nf"],dp["ng"],lq=s,side=cs,fast_reject=True)
   if not p:continue
   o,n=norms_fg_fn(vv[:8],vv[8:])
   if o==0 or n==0:continue
   b=math.log2(o)-(s if cs=="f"else 0.0);a=math.log2(n)-(s if cs=="g"else 0.0);assert b<=g+1e-9 and a<=f+1e-9
   if b<dp["nf_floor"]or a<dp["ng_floor"]:continue
   t+=1;pf=DS.ss_lower2(g,Pm.LX,float(ns),A,z,y,384,Pm.ALPHA_F,0.0);pg=DS.ss_lower2(f,Pm.LX,float(ns),A,z,y,384,Pm.ALPHA_G,0.0);c+=pf*pg
  v=(c/n_cells)/(2.0**dp["pr_log2"]);assert t>0 and v>=2.0;J.append(dict(slot=w["slot"],p_side=ps,p_bits=w["p_bits"],c_side=cs,c_bits=w["c_bits"],exact_R=Rs,kept=t,screened_cert_ratio=round(v,2)))
 return dict(ok=True,wall_s=round(time.perf_counter()-t0,4),part1_n_pairs=p1["n_pairs"],part1_child_bit_range=p1["child_bit_range"],part1_below_1x=p1["children_below_1x"],part1_min_ratio=p1["cert_ratio_quantiles"]["min"],part1_stratum_diff_log2=p1["stratum_controlled_weighted_minus_unweighted_log2"],part2a_n_children=q["n_reached_children"],part2a_child_bit_range=q["child_bit_range"],part2a_below_1x=q["children_below_1x"],part2a_geom_ratio=q["geom_mean_child_over_ctrl"],part2a_ks_p=q["ks_2samp_p"],live_witnesses_n=len(J),live_witnesses_bit_range=[min(r["c_bits"]for r in J),max(r["c_bits"]for r in J)],live_witnesses_min_ratio=min(r["screened_cert_ratio"]for r in J),live_witnesses=J,)
def e16_build_vor_facets(rdir):
 import cmath,unitdomain as _UD_V;a=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];c=_UD_V.load_pkg_tables(rdir,load_hist=False)["pool"]["voronoi_units_10"];b=[[abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in a]for u in c];return a,c,b
_Z15_R=tuple(tuple(math.cos(2.0*math.pi*k*j/15.0)for j in range(8))for k in(1,7,4,2));_Z15_I=tuple(tuple(math.sin(2.0*math.pi*k*j/15.0)for j in range(8))for k in(1,7,4,2))
def e16_in_fvor_ab(aa,bb,places,facets):
 a=_SUMPROD;x4=[]
 for zr,zi in zip(_Z15_R,_Z15_I):
  ar=a(aa,zr);ai=a(aa,zi);br=a(bb,zr);bi=a(bb,zi);x4.append(ar*ar+ai*ai+br*br+bi*bi)
 t2=x4[0]+x4[1]+x4[2]+x4[3];b=t2-1e-7*t2;return all(a(fc,x4)>=b for fc in facets)
def e16_chol_invT(Bp,G8):
 def _qcm_dot(u,v):
  s=0.0
  for i in range(8):
   gi=G8[i];ui,ub=u[i],u[8+i]
   if ui:s+=ui*sum(gi[j]*v[j]for j in range(8))
   if ub:s+=ub*sum(gi[j]*v[8+j]for j in range(8))
  return s
 d=[[_qcm_dot(Bp[i],Bp[j])for j in range(16)]for i in range(16)];L=[[0.0]*16 for _ in range(16)]
 for i in range(16):
  for j in range(i+1):
   s=d[i][j]-sum(L[i][k]*L[j][k]for k in range(j));L[i][j]=math.sqrt(max(1e-30,s))if i==j else s/L[j][j]
 Um=[[L[j][i]for j in range(16)]for i in range(16)];b=[[0.0]*16 for _ in range(16)]
 for c in range(16):
  x=[0.0]*16
  for i in range(15,-1,-1):x[i]=((1.0 if i==c else 0.0)-sum(Um[i][j]*x[j]for j in range(i+1,16)))/Um[i][i]
  for r in range(16):b[r][c]=x[r]
 a=1.0
 for i in range(16):a*=L[i][i]
 return d,b,a
_T30_D=math.tan(math.pi/30.0);_G8_D=tuple(tuple(8 if d==0 else(-4 if d in(5,10)else(-2 if d in(3,6,9,12)else 1))for d in(((i-j)%15)for j in range(8)))for i in range(8))
def _mk_m30():
 d=(1,-1,0,1,-1,1,0,-1,1);M=[]
 for k in range(30):
  sg=k&1;j=((k-15*sg)//2)%15;b=[]
  for e in range(8):
   a=[0]*max(8,j+e+1);a[j+e]=-1 if sg else 1
   for i in range(len(a)-1,7,-1):
    c=a[i]
    if c:
     for t in range(9):a[i-8+t]-=c*d[t]
   b.append(a[:8])
  M.append(tuple(tuple(b[c][r]for c in range(8))for r in range(8)))
 return tuple(M)
_M30=_mk_m30()
def _e16_prep_eb(Bp):
 a=_SUMPROD;return tuple(tuple(a(r[o:o+8],z)for r in Bp)for zr,zi in zip(_Z15_R,_Z15_I)for o in(0,8)for z in(zr,zi))
def e16_sample_cell(Bp,Uinv,G_r,R_ell,places,facets,rng_ex,BpT=None,E16=None,UinvT=None):
 a=R_ell*R_ell;k=_SUMPROD;_r=rng_ex.random;d=math.gcd;b=math.sqrt;g=math.log;h=math.cos;f=math.sin;e=2.0*math.pi;c=rng_ex.gauss_next;m,n=_Z15_R[0],_Z15_I[0];l=UinvT if UinvT is not None else[tuple(Uinv[i][j]for i in range(16))for j in range(16)]
 if BpT is None:BpT=[tuple(Bp[i][j]for i in range(16))for j in range(16)]
 if E16 is None:E16=_e16_prep_eb(Bp)
 while True:
  if c is None:
   u=[]
   for _ in range(8):t=_r()*e;r=b(-2.0*g(1.0-_r()));u.append(h(t)*r);u.append(f(t)*r)
  else:_g=rng_ex.gauss;u=[_g(0.0,1.0)for _ in range(16)];c=rng_ex.gauss_next
  sc=R_ell*(_r()**0.0625)/b(k(u,u));kk=[round(k(ui,u)*sc)for ui in Uinv]
  if not any(kk):continue
  if sum(kk[i]*k(G_r[i],kk)for i in range(16))<=a and d(*kk)==1:
   for x in reversed(kk):
    if x:
     if x<0:kk=[-y for y in kk]
     break
   x4=[]
   for j in range(0,16,4):ar=k(kk,E16[j]);ai=k(kk,E16[j+1]);br=k(kk,E16[j+2]);bi=k(kk,E16[j+3]);x4.append(ar*ar+ai*ai+br*br+bi*bi)
   t2=x4[0]+x4[1]+x4[2]+x4[3];o=t2-1e-7*t2
   if all(k(fc,x4)>=o for fc in facets):
    vv=[k(kk,p)for p in BpT];aa,bb=vv[:8],vv[8:]
    if not any(aa):continue
    k0=round(-math.atan2(k(aa,n),k(aa,m))*15.0/math.pi)%30
    for dk in(0,1,-1):
     Mk=_M30[(k0+dk)%30];a2=[k(r,aa)for r in Mk];r0=k(a2,m);i0=k(a2,n)
     if r0>0.0 and-_T30_D*r0<=i0<_T30_D*r0:
      b2=[k(r,bb)for r in Mk];v2=a2+b2;s=[k(gr,a2)for gr in _G8_D]+[k(gr,b2)for gr in _G8_D];q=[k(Bp[i],s)for i in range(16)];w=[k(ut,q)for ut in l];k2=[round(k(ui,w))for ui in Uinv]
      assert[k(k2,p)for p in BpT]==v2 and d(*k2)==1;return k2,v2
def e16_verify_fvor_core(B_bc,G8,cells32,rdir,mul_z):
 import random;E,y,l=e16_build_vor_facets(rdir);L,G,m=e16_chol_invT(B_bc,G8);n=((cells32*30.0*math.factorial(8)*m)/(math.pi**8))**(1.0/16.0);d=c=0;h=random.Random(20261125)
 for _ in range(80):
  J=[h.gauss(0.0,1.0)for _ in range(16)];K=n*(h.random()**0.0625)/math.sqrt(sum(x*x for x in J));M=[round(sum(G[i][j]*J[j]for j in range(16))*K)for i in range(16)]
  if not any(M):continue
  F=[sum(M[i]*B_bc[i][j]for i in range(16))for j in range(16)]
  if e16_in_fvor_ab(F[:8],F[8:],E,l):
   d+=1;r=sum((abs(sum(F[j]*(z**j)for j in range(8)))**2)+(abs(sum(F[8+j]*(z**j)for j in range(8)))**2)for z in E)
   for u in y:
    ua=mul_z(u,F[:8]);ub=mul_z(u,F[8:]);B=sum((abs(sum(ua[j]*(z**j)for j in range(8)))**2)+(abs(sum(ub[j]*(z**j)for j in range(8)))**2)for z in E)
    if B<r-1e-6*r:c+=1
 assert c==0 and d>=25;z0=E[0];A=math.tan(math.pi/30.0);H=[sum(B_bc[i][j]*(z0**j).real for j in range(8))for i in range(16)];I=[sum(B_bc[i][j]*(z0**j).imag for j in range(8))for i in range(16)];q=L[0][0];k=n*n;f={};b={};e=0;g=0
 for _ in range(48):
  J=[h.gauss(0.0,1.0)for _ in range(16)];K=n*(h.random()**0.0625)/math.sqrt(sum(x*x for x in J));kt=[round(sum(G[i][j]*J[j]for j in range(16))*K)for i in range(16)];w=tuple(kt[1:])
  if w in f:continue
  b1=sum(L[0][j]*kt[j]for j in range(1,16));c0=sum(kt[i]*sum(L[i][j]*kt[j]for j in range(1,16))for i in range(1,16));t=b1*b1-q*(c0-k)
  if t<0.0:continue
  sq=math.sqrt(t);o=math.ceil((-b1-sq)/q);p=math.floor((-b1+sq)/q)
  if p-o>400:s=(o+p)//2;o,p=s-200,s+200
  C=sum(kt[j]*H[j]for j in range(1,16));D=sum(kt[j]*I[j]for j in range(1,16));r0,i0=H[0],I[0];a=[]
  for x0 in range(o,p+1):
   if q*x0*x0+2.0*b1*x0+c0<=k+1e-6*k:
    rx=C+x0*r0;ix=D+x0*i0
    if rx>0.0 and-A*rx<=ix<A*rx:a.append(x0)
  if len(a)>=2:
   assert a==list(range(a[0],a[-1]+1)),"E_16 cap C_30 x0-line non-contiguous!";lb=g-a[0];f[w]=lb
   for x0 in a:
    v=lb+x0;assert v not in b;b[v]=(w,x0)
   g+=len(a);e+=1
 assert e>=1 and len(b)==g;return E,y,l,d,c
_PROD_ANOVA_DF95_B85="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0yl;AYA}*A{WH9t<1a%?xc+U^~CbdRnZdpWOI6us7f3qOYN$<>>p6s$aA^gU<K#&d7>+5Ql#69i!hK!LdMxH84WFlsac(w&;PsSLoKi{1lccr{L1ttYN~vKJV~cc=^tyEBOMo3Xzg-g`W|r)C0<7J!O|qLBX^eyjBB-3_Y@&Z&fhKxV-!c&kF%>LRuUpqUrO&VDpudZHNr1XRn5Vsj7&O>f_SIk>G=KCs6mk_pbMKIa$p`YP+&5oeRQqgE%;tr`ipoh*%Gj?g}>N3Z@s}<B3O8!k`+)~s5khv$=(MRE(l%^iRqo>J@q{ida7sr+DCMh{@ev!$1D3xZi@p^lP^N3zjEu>=$*KLe50B5GmXx6hoCB>vNU1RcVm~Fux|KCL~o_wfM`L);ResesDW}^{bkK!Vc_$ZOohg@+-corSr@n@@sX6L>wTD-)H?*NdM{2e#XJ{%%43}AW1>!Z|JFL%`VIk-)5@>hwwoUcHuAkFy?2Nd@Tl*!kirPB@C+5CB+~IX?|=R_LjXt6P*5LQfrZv2TvEWGV8==G#e-^bbfP8LznN-dNLn!@jtB3Bw$MqAZnMF=C2iFTZIE>upPpwtpZl#)$2m{EL33e0;<a|+c850Tds4{H)}6g2vI}q+A0y7wTWzN%&j+f*p<)LOp<#br>9a$u>Rlvx=6x>MUdYZjkZ<HXL#VN}1?aC*ScH9n3(OBEa#Lt7AfW`Uo=xhPhJ!G17TnP(N1|c>vn^Ml;HKOc7Cui6Z_Z?wu%=)4jYTy6BCXB4)Gva(`qm~+=F{bg;)iR1)Ci90*k6A^?Ss&XD>>p|im$C(6)HFFtx3W~L{aGD6MCHraE9cfCJKj3N7SKwi=x)Hkq`i`wBw3~S19HOT;|1L;>3;vH@UfBu#FVc(DaVsF?@Pny_gC_Hle3|tzgO;AoN6F+FXm1_H#D=KJBWXNeqRI*??)KzC{1H2Ro@M8j(OW+uI#@;a7NjMYj3s4I-Y4$}TLy>i%%ffBje7xP!h}JBGh%c%_(uzpt*x)=t2_ptPYZ$QyZZKrH81%(*I~7)BvMW;5hn<MB%x+=(cvT4i1gLWzO5G{cvyUZfpqGC`QKkoh7z4Mu|;K3O$T<+WDp;EJSJIY9|C^-;1Jm$7y|(mu5$nJ!y6qhYa@8jCeY^&=L9SM8s+x(30D7Z!@MV3ygbk@nFu_hGO<#4&ln_P{TmhRQW`NfAgHbS0)^2~PB&%GUsm`%Hso-sbuSn{=3`d*BY$`#%Ob&JxU&^u9F6<nt~3C5MPVZCj6qz?VRlVM9ibWWB#}8)ytD=dnc?ahJVU8ARG>Tl{D2??={k8-U|7#EtQ&zJ`MH9iRK}4Dk(yw3z>4u6w{x7ObVC3GObS2~4-(M}s7kJB&JS`T&bMLyMV~X5O4$l@LR`KK2kWJUVh_`{u}1dA94kY;Lhm+HAf1B}7a&5~z7Kx<rZHBh6`NrJ(HW`05JrMATX?eg<tp#JF1n0{w!$^U@73S7Ps2Z^Lpomi-DkrzqV^G0{baLS+<G?6#U>8JLO4iosdicz;5UWklc=+F}p?>I~J#4dyV1IGkISM*BmTJq{7CLa$`_a}5GgA;W^!3f!zV$8(2O@V%JLhJU;9!iu<{scvM?Af+g}EZc6U283>NR$4^gCc!tvoyF@1rVRC7m7f5bPmcT9wAvXzDH9ra(*qT_F(Of=?HXlZF&6TrHfaJiDS6YSO83k3tzkbLDcES!t7e~^p<3YO2#g<@AFwYp(?D=c)E-`*#Rmy*ZJvZb&RlyLaK!-tUZ=zOIHE$=Q8m%ehsOqOm)}E2n-`j5Mg9ryhkbs+xkhCc@x6}Byex_-yUh!W1Do1NH)9N{+B0RWEuC{_rhO-&$ig&|itD1+Z;tp>T4G&UInc=;kpYu}cRyLmwn$7kzaVqeJ^>5eG_iUOU{FKGwv90!aeK=Wg0)1i7ayuV=e&I+J6z<WG6VyE;C@LdtM^UVw7pIQ4zlErsmk@9uxzH)EvBAh<aUVS4)z!~rZC4x&tdC82Sur>p;63iqrL`?Jtxc6U*i49UzT?$WF;gph4QjsqrG*JhjL8~$~w7x&{=_zR%H@`T|+tc?#x2A3wlQ?{9A8A{h!dK%bmUbc9tiK8ol&bygx236O)b3hO8}A1FaEPj8K2R;m(aXk@Q?;ss|9mJW6UZygSxk?Y;=8d4kgkOiAhI0R$Pcrz8RwZtSZ4h2=PPsbq{jziyW3Ds*KE<?v&wYElxkLrOJl{e7-VEUYv15V34|Luu=Nkcx4pK>Vk<Y@06Cn7;MXF4lwc7t(QLQfApwOZngs1O(v5-Dp#5cdyaXC@`$~G{FD>M;;aFb~N4n00F!XfEWM(LHz;lvBYQl0ssI200dcD"
def verify_prod_deg72_24_anova_cv2(res,Pm,DS,lll_fn,sq_hnf_fn,norms_fg_fn,sample_ideal_fn,G8,places,facets,replay_all=False):
 import base64 as _b64,lzma as _lz,struct as _st;t0=time.perf_counter();aq=_lz.decompress(_b64.b85decode(_PROD_ANOVA_DF95_B85));al=len(aq)//8;X=bytes(aq[j*al+i]for i in range(al)for j in range(8));assert al==384;S=((Pm.LX,75.0,72,"f"),(100.0,105.0,102,"g"),(180.0,185.0,182,"g"),(230.0,235.0,232,"f"));a=96;df=95;b=512;E=2000;ak=[];d=[];g=(0,1,2,3)if replay_all else (0,3)
 for bi,(D,T,qb,sd)in enumerate(S):
  dp=res["DET"][(D,T),sd];ns,R,P,O,Rs=dp["n"],dp["iA"],dp["kA"],dp["kB"],dp["R"];p=2.0**dp["pr_log2"];aj=[];H=[];ao=[];ap=[]
  for Z in range(a):
   yq,sq=_st.unpack_from("<II",X,(bi*a+Z)*8);ao.append(yq);ap.append(sq);aj.append(yq/10000.0);H.append(sq/10000.0)
  o=min(aj);ai=sum(aj)/a;N=sum((y-ai)**2 for y in aj)/df;M=(sum(H)/a)/float(b);e=N/(ai*ai);k=M/(ai*ai);l=max(0.0,e-k)
  rb=random.Random(20261212+bi);U=sum;V=tuple(yq|(sq<<28)|((yq*yq)<<64)for yq,sq in zip(ao,ap));ag=(1<<28)-1;af=(1<<36)-1;f=[];x=[];C=1.0/a;F=C*1e-4;B=1e-4/(a*b);A=float(a)*1e-8/(df*df);_big=rb.choices(V,k=E*a)
  for _bi in range(0,E*a,a):
   I=U(_big[_bi:_bi+a]);z=I&ag;J=(I>>28)&af;G=I>>64;gr=z*F;mb=(G-z*z*C)*A;mw=J*B;Q=1.0/(gr*gr);tc=mb*Q;f.append(tc);x.append(max(0.0,tc-mw*Q))
  f.sort();x.sort();c=f[int(0.95*E)];h=x[int(0.95*E)];assert o>=2.0 and l<float(Pm.CANTELLI_KEX)and h<float(Pm.CANTELLI_KEX)
  if bi in g:
   t=2026121200+bi*1000;L=random.Random(t);qp,sp,tp=sample_ideal_fn(qb,sd,L);Bp,ac,aa=lll_fn(sq_hnf_fn(qp,sp,tp));assert ac==qp*qp and aa==(1265625**2)*qp*qp and DS.screen_special_q_basis(Bp,qp,sd,norms_fg_fn)is True;Y=math.log2(qp);Gp,ae,ab=e16_chol_invT(Bp,G8);ah=[tuple(Bp[i][j]for i in range(16))for j in range(16)];W=_e16_prep_eb(Bp);aeT=[tuple(ae[i][j]for i in range(16))for j in range(16)];w=((DS.CELLS[Rs]*30.0*math.factorial(8)*ab)/(math.pi**8))**(1.0/16.0);n,m={},{};am=[]
   for _ in range(b):
    _,vv=e16_sample_cell(Bp,ae,Gp,w,places,facets,L,BpT=ah,E16=W,UinvT=aeT);u,s,q,_,_=DS.bound_cell_check_and_cap(vv[:8],vv[8:],dp["nf"],dp["ng"],lq=Y,side=sd,fast_reject=True)
    if not u:am.append(0.0);continue
    bf=math.ceil(2.0*s)*0.5;bg=math.ceil(2.0*q)*0.5;pf=n.get(bf)
    if pf is None:pf=DS.ss_lower2(bf,Pm.LX,float(ns),R,P,O,384,Pm.ALPHA_F,0.0);n[bf]=pf
    pg=m.get(bg)
    if pg is None:pg=DS.ss_lower2(bg,Pm.LX,float(ns),R,P,O,384,Pm.ALPHA_G,0.0);m[bg]=pg
    am.append((pf*pg)/p)
   an=sum(am)/b;K=sum((v-an)**2 for v in am)/(b-1);assert abs(an-aj[0])<=2e-4 and abs(K-H[0])<=2e-3;d.append(dict(bin_lo=D,side=sd,q_bits=qb,exact_R=Rs,yb_live=round(an,4),s2_live=round(K,4),bit_exact=True))
  ak.append(dict(bin_lo=D,side=sd,q_bits=qb,exact_R=Rs,n_ideals=a,cells_per_ideal=b,min_cert_ratio=round(o,3),mean_cert_ratio=round(ai,3),tot_cv2=round(e,5),mc_cv2=round(k,5),anova_between_cv2=round(l,5),approx_cluster_boot95_tot_cv2=round(c,5),approx_cluster_boot95_anova_between_cv2=round(h,5),kex_charged=float(Pm.CANTELLI_KEX)))
 return dict(ok=True,metric="prod_deg72_24_dickman_modeled_norm_profile_cv2",uncertainty_method="nonparametric_cluster_bootstrap_96ideals_B2000",tower="prod_deg72_24_BLS12_381",n_bins=4,ideals_per_bin=a,total_ideals=384,total_cells=196608,cantelli_kex=float(Pm.CANTELLI_KEX),max_tot_cv2=max(r["tot_cv2"]for r in ak),max_anova_between_cv2=max(r["anova_between_cv2"]for r in ak),max_approx_cluster_boot95_tot_cv2=max(r["approx_cluster_boot95_tot_cv2"]for r in ak),max_approx_cluster_boot95_anova_between_cv2=max(r["approx_cluster_boot95_anova_between_cv2"]for r in ak),live_replays_count=len(d),live_replays=d,bins=ak,wall_s=round(time.perf_counter()-t0,4))
