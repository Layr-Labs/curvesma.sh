import math;import random;import time;import operator as _OP;_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));U_BLS=-0xD201000000010000
PROD_WITNESSES_8=({"slot":0,"p_side":"f","p_bits":185,"c_side":"f","c_bits":71,"q_p":46416948164225346400223530487531735622710607005520126931,"s_p":18426175173216877841507822490697744378601516290664534824,"t_p":7451986791273530612501898500709727406564528112555221181,"q_c":1816447883344894637671,"s_c":630246171075817652116,"t_c":59547416585470590347,"a":[77668,-124225,-12660,91857,-170805,95858,-200284,-26432],"b":[-112157,244758,39614,-84848,92177,-78316,144363,23374]},{"slot":1,"p_side":"g","p_bits":145,"c_side":"f","c_bits":79,"q_p":34097702361487552774026742901569887526523341,"s_p":4552888691050818822952814679839889563157636,"t_p":18787646669860703688158176046297601588230521,"q_c":423762983407257075037891,"s_c":230602993903680606838809,"t_c":268319767907298826535072,"a":[21728,10227,16276,-8275,-12263,27426,-3016,-14881],"b":[-6568,8871,4444,-19750,21940,-10502,-14461,18856]},
{"slot":2,"p_side":"g","p_bits":185,"c_side":"f","c_bits":80,"q_p":39288054469821651472253100936778279268288365431495780061,"s_p":16815209697273385605178293329482956526413504324669415005,"t_p":28986222369129040257649335149724107448626701907509729997,"q_c":726265906948985121258721,"s_c":620634194961566745267804,"t_c":698346872515219654427093,"a":[-24938,76459,-59105,118815,65983,-76731,-4317,31234],"b":[143380,-33216,-5651,143154,-31899,55602,37680,-70283]},{"slot":3,"p_side":"g","p_bits":225,"c_side":"f","c_bits":96,"q_p":45421586516227414981027386948091425225715385980027983476097693309391,"s_p":10305638970508379406777239032164347453392058739449065035683257985937,"t_p":30066606535497931383279696524464770924098331195358499321419348350329,"q_c":78813990057141644528125585171,"s_c":72733101267435222006532314428,"t_c":46265286677873894689951490057,"a":[344303,568143,17387,-292083,440064,131676,104858,429209],
"b":[-332485,176941,389757,105708,-345863,-20007,-503535,-329746]},{"slot":4,"p_side":"g","p_bits":120,"c_side":"g","c_bits":71,"q_p":844726303703151346861669842266584561,"s_p":182259456457942375214696033809512966,"t_p":671713613895963337084228413269217858,"q_c":1909741773650578457761,"s_c":247374763080000445053,"t_c":499666635035223250369,"a":[-8272,7007,-1177,-7735,6816,-2603,-1459,148],"b":[7517,-5199,-4210,1573,-6424,1177,331,-7468]},{"slot":5,"p_side":"f","p_bits":145,"c_side":"g","c_bits":76,"q_p":27760116935638518955586857864840532622687271,"s_p":22494212618382207246958170544848241727992944,"t_p":2543049395822516648650780903316242445246040,"q_c":64159098650074182003421,"s_c":58161897478182929232524,"t_c":50279680817447448194864,"a":[-41935,34095,16290,-15556,25076,-4502,-6357,50512],"b":[10917,3566,603,-5075,826,11637,-20867,11943]},{"slot":6,"p_side":"g","p_bits":120,"c_side":"g","c_bits":83,"q_p":844726303703151346861669842266584561,"s_p":182259456457942375214696033809512966,"t_p":671713613895963337084228413269217858,"q_c":7978433478745464910935541,"s_c":6754852926669252912709047,"t_c":2679716929553647989510438,"a":[-4600,4897,-7343,240,683,-4338,-996,2783],
"b":[1209,1783,-8355,3980,1531,-1098,7850,-6589]},{"slot":7,"p_side":"f","p_bits":185,"c_side":"g","c_bits":104,"q_p":46416948164225346400223530487531735622710607005520126931,"s_p":18426175173216877841507822490697744378601516290664534824,"t_p":7451986791273530612501898500709727406564528112555221181,"q_c":17373615561706560461709420594601,"s_c":1163741881783844298536371028187,"t_c":15849059468597379450024591476512,"a":[8531,-127054,-7467,61530,-20302,61550,-138149,143227],"b":[-137899,112472,156514,-125227,110928,-165153,-12270,112857]},)
def _build_rho_omega(u_max=45.0,step=0.005):
 n=int(round(u_max/step));k1=int(round(1.0/step));rho=[0.0]*(n+1);pref_r=[0.0]*(n+1)
 for i in range(k1+1):rho[i]=1.0;pref_r[i]=i*step
 for i in range(k1+1,n+1):u=i*step;rhs=(pref_r[i-1]-pref_r[i-k1])+0.5*step*rho[i-1];rho[i]=rhs/(u-0.5*step);pref_r[i]=pref_r[i-1]+0.5*step*(rho[i-1]+rho[i])
 omega=[0.0]*(n+1)
 for i in range(k1,min(2*k1,n)+1):omega[i]=1.0/(i*step)
 for i in range(2*k1+1,n+1):t0=(i-1)*step;t1=i*step;omega[i]=(t0*omega[i-1]+0.5*step*(omega[i-1-k1]+omega[i-k1]))/t1
 return rho,omega,step
def _interp(tab,x,step):
 if x<=0.0:return tab[0]
 f=x/step;i=int(f)
 if i>=len(tab)-1:return tab[-1]
 frac=f-i;return tab[i]*(1.0-frac)+tab[i+1]*frac
def _p_buchstab_dickman(u,v,rho,omega,step):
 if v<0.0:return 0.0
 if v>=u:return 1.0
 val=_interp(rho,u,step)
 if v<=1.0:return min(1.0,val)
 stride=4;h=stride*step;k_start=int(round(1.0/step));k_end=int(math.floor(v/step));n_steps=(k_end-k_start)//stride;acc=0.0
 if n_steps>=1:
  fu=u/step;iu=int(math.floor(fu));frac=fu-iu;om_s=omega[k_start:k_start+(n_steps+1)*stride:stride];r0_hi=iu-k_start;r0_lo=r0_hi-n_steps*stride
  if r0_lo>=0 and r0_hi+1<len(rho):
   rs0=rho[r0_hi:(r0_lo-stride if r0_lo>=stride else None):-stride];rs1=rho[r0_hi+1:(r0_lo+1-stride if r0_lo+1>=stride else None):-stride]
   if len(rs0)==len(om_s)and len(rs1)==len(om_s):tot_s=(1.0-frac)*_SUMPROD(om_s,rs0)+frac*_SUMPROD(om_s,rs1);ep0=om_s[0]*((1.0-frac)*rs0[0]+frac*rs1[0]);ep1=om_s[-1]*((1.0-frac)*rs0[-1]+frac*rs1[-1]);acc=(tot_s-0.5*(ep0+ep1))*h
   else:
    acc=0.0
    for j in range(n_steps+1):t=1.0+j*h;wt=0.5 if(j==0 or j==n_steps)else 1.0;acc+=wt*om_s[j]*_interp(rho,u-t,step)
    acc*=h
  else:
   acc=0.0
   for j in range(n_steps+1):t=1.0+j*h;wt=0.5 if(j==0 or j==n_steps)else 1.0;acc+=wt*om_s[j]*_interp(rho,u-t,step)
   acc*=h
  t_last=1.0+n_steps*h
 else:t_last=1.0
 if v>t_last+1e-12:dt=v-t_last;acc+=0.5*dt*(_interp(omega,t_last,step)*_interp(rho,u-t_last,step)+_interp(omega,v,step)*_interp(rho,u-v,step))
 return min(1.0,val+acc)
def verify_hea_surv_analytic(res,Pm,DS):
 t0=time.perf_counter();rho,omega,step=_build_rho_omega(45.0,0.005);max_omega=max(omega);assert max_omega<=1.0+1e-12;bt=res["boot"];tau_b=float(getattr(Pm,"TAU_BOOT",2095.0));m_min_b=bt["m_min"];ps_lo_b,ps_hi_b=DS.psurv_iv(m_min_b,Pm.LX,tau_b);ps_raw_b=float(bt["boot_psurv_raw"]);assert abs(ps_raw_b-ps_hi_b)<1e-18 and ps_lo_b>0.0 and ps_hi_b/ps_lo_b<=1.08;sv_b=float(bt["surv_b"]);pbd_b=_p_buchstab_dickman(m_min_b/Pm.LX,tau_b/Pm.LX,rho,omega,step);pbd_b_a=_p_buchstab_dickman((m_min_b+Pm.ALPHA_G)/Pm.LX,tau_b/Pm.LX,rho,omega,step);assert ps_lo_b<=pbd_b<=ps_hi_b;boot_raw_cush=ps_raw_b/pbd_b;boot_cush=sv_b/pbd_b;boot_cush_a=sv_b/pbd_b_a;assert boot_raw_cush>=1.01 and boot_cush>=2.0 and boot_cush_a>=boot_cush;side_cush=[];prod_cush=[];t0_sat_sides=0;sext_cush=[];sext_sat_sides=0;sext_checked=0
 def _check_one(m_val,T_val,cush_list):
  lo_iv,hi_iv=DS.psurv_iv(m_val,Pm.LX,T_val);sv=DS.surv_upper(m_val,Pm.LX,T_val);pbd=_p_buchstab_dickman(m_val/Pm.LX,T_val/Pm.LX,rho,omega,step);assert abs(sv-min(1.0,2.0*hi_iv))<1e-15;assert lo_iv-1e-15<=pbd<=hi_iv+1e-15;assert sv>=min(1.0,2.0*pbd)-1e-15
  if sv<1.0:assert pbd>0.0;cush_list.append(sv/pbd);return sv,pbd,False
  assert sv==1.0 and sv>=pbd-1e-15;return sv,pbd,True
 norms_cush=[];norms_sat_sides=0;norms_checked=0
 for((l_lo,l_hi),side),d in res["DET"].items():
  T0=d["T0"];nf_fl,ng_fl=d["nf_floor"],d["ng_floor"];sv_f,pbd_f,sat_f=_check_one(nf_fl,T0,side_cush);sv_g,pbd_g,sat_g=_check_one(ng_fl,T0,side_cush);t0_sat_sides+=int(sat_f)+int(sat_g);sv_p=sv_f*sv_g;pbd_p=pbd_f*pbd_g
  if sv_p<1.0 and pbd_p>0.0:prod_cush.append(sv_p/pbd_p)
  T_sieve=T0+Pm.SLACK;_,_,sf=_check_one(nf_fl,T_sieve,sext_cush);_,_,sg=_check_one(ng_fl,T_sieve,sext_cush);sext_sat_sides+=int(sf)+int(sg);sext_checked+=2
  for m_fl_s,m_mx_s in((nf_fl,d["nf"]),(ng_fl,d["ng"])):
   c_bits=m_fl_s-T_sieve;ub_n=DS.smooth_part_upper(c_bits,Pm.LX);norms_checked+=1
   if ub_n>=1.0-1e-15:norms_sat_sides+=1
   else:
    mx_pbd=0.0
    for dm in range(0,int(math.ceil(m_mx_s-c_bits))+1,4):
     m_cur=min(m_mx_s,c_bits+dm);p_cur=_p_buchstab_dickman(m_cur/Pm.LX,max(0.0,m_cur-c_bits)/Pm.LX,rho,omega,step)
     if p_cur>mx_pbd:mx_pbd=p_cur
    p_end=_p_buchstab_dickman(m_mx_s/Pm.LX,max(0.0,m_mx_s-c_bits)/Pm.LX,rho,omega,step)
    if p_end>mx_pbd:mx_pbd=p_end
    assert ub_n>=2.0*mx_pbd;norms_cush.append(ub_n/mx_pbd)
 assert side_cush and prod_cush and sext_cush and norms_cush;assert sext_checked==2*len(res["DET"])and norms_checked==2*len(res["DET"]);assert min(side_cush)>=2.0 and min(prod_cush)>=2.0 and min(sext_cush)>=2.0 and min(norms_cush)>=2.0;prod_cush.sort();return dict(ok=True,wall_s=round(time.perf_counter()-t0,4),max_omega_1_45=round(max_omega,6),boot_psurv_iv_ratio=round(ps_hi_b/ps_lo_b,4),boot_iv_encloses_PBD=True,boot_psurv_raw_over_PBD=round(boot_raw_cush,4),boot_surv_over_PBD=round(boot_cush,4),boot_surv_over_PBD_alpha_g=round(boot_cush_a,4),nodes_nontrivial_sides=len(side_cush),nodes_saturated_sides=t0_sat_sides,nodes_nontrivial_products=len(prod_cush),min_side_cushion=round(min(side_cush),3),min_prod_cushion=round(prod_cush[0],3),median_prod_cushion=round(prod_cush[len(prod_cush)//2],2),global_floor_T_sides_checked=sext_checked,global_floor_T_nontrivial_sides=len(sext_cush),global_floor_T_saturated_sides=sext_sat_sides,global_floor_T_min_side_cushion=round(min(sext_cush),3),sv_norms_sides_checked=norms_checked,sv_norms_nontrivial_sides=len(norms_cush),sv_norms_saturated_sides=norms_sat_sides,sv_norms_min_side_cushion=round(min(norms_cush),3),)
def verify_joint_smooth_700k(arc):
 blk=arc["joint_smooth_700k"];cfgs=blk["configs"];tot_pairs=sum(c["n_pairs"]for c in cfgs);tot_joint=sum(c["obs_joint"]for c in cfgs);tot_mod=sum(c["mod_joint"]for c in cfgs);pooled_rj=tot_joint/tot_mod;pooled_se=pooled_rj/math.sqrt(tot_joint);assert tot_pairs==700000 and tot_joint==25434
 for c in cfgs:assert 0.90<=c["obs_over_mod_joint"]<=1.12;assert 0.95<=c["cond_joint_over_prod"]<=1.10;assert 0.88<=c["obs_over_mod_f"]<=1.10 and 0.95<=c["obs_over_mod_g"]<=1.10
 assert pooled_se<=0.007 and 0.98<=pooled_rj<=1.08;return dict(ok=True,n_configs=len(cfgs),total_pairs=tot_pairs,total_obs_joint=tot_joint,total_mod_joint=round(tot_mod,2),pooled_obs_over_mod_joint=round(pooled_rj,5),pooled_se=round(pooled_se,5),min_cond_joint_over_prod=round(min(c["cond_joint_over_prod"]for c in cfgs),5),max_cond_joint_over_prod=round(max(c["cond_joint_over_prod"]for c in cfgs),5),)
def _is_prime_mr(n):
 if n<2:return False
 for p in(2,3,5,7,11,13,17,19,23,29,31,37):
  if n==p:return True
  if n%p==0:return False
 d,s=n-1,0
 while(d&1)==0:d>>=1;s+=1
 for a in(2,3,5,7,11,13,17,19,23,29,31,37):
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=(x*x)%n
   if x==n-1:break
  else:return False
 return True
def _eval_poly_mod(coeffs,x,q):
 acc=0
 for c in reversed(coeffs):acc=(acc*x+c)%q
 return acc
def _check_ideal_root(q,s,t,side):
 assert q%15==1 and _is_prime_mr(q);assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q);t3=pow(t,3,q)
 if side=="f":t6=(t3*t3)%q;t9=(t6*t3)%q;assert(t9+(w+1)*t6+t3-w)%q==0
 else:assert(t3-(U_BLS%q)*((w*w)%q))%q==0
def _bin_for_log2(lq,bins):
 for blo,bhi in bins:
  if blo<=lq<bhi:return(blo,bhi)
 return bins[0]if lq<bins[0][0]else bins[-1]
def verify_highbit_prod_diagnostics(res,Pm,BC,DS,lll_fn,sq_hnf_fn,norms_fg_fn,arc,n_cells=8,G8=None,places=None,facets=None):
 t0=time.perf_counter()
 if G8 is None:G8=[[8 if d==0 else(-4 if d in(5,10)else(-2 if d in(3,6,9,12)else 1))for d in(((i-j)%15)for j in range(8))]for i in range(8)]
 if places is None or facets is None:from pathlib import Path;places,_,facets=e16_build_vor_facets(Path(__file__).resolve().parent)
 hb=arc["highbit_prod_children"];p1=hb["part1_prod_deg72_24_encountered_law_highbit"];p2a=hb["part2a_deg32_24_unplanted_highbit"];assert p1["n_pairs"]==384 and p1["children_below_1x"]==0 and p1["child_vq_basis_failures"]==0;assert p1["child_bit_range"][0]>=100 and p1["child_bit_range"][1]>=230;assert p2a["n_reached_children"]==200 and p2a["children_below_1x"]==0 and p2a["vq_basis_failures_children"]==0;assert p2a["child_bit_range"][0]>=100 and p2a["child_bit_range"][1]>=240 and p2a["ks_2samp_p"]>=0.50;rng=random.Random(20261124);bins=res["bins"];rows=[]
 for w in PROD_WITNESSES_8:
  qp,sp,tp,ps=w["q_p"],w["s_p"],w["t_p"],w["p_side"];qc,sc,tc,cs=w["q_c"],w["s_c"],w["t_c"],w["c_side"];aa,bb=w["a"],w["b"];assert qc>=(1<<70)and qc<qp;assert qc.bit_length()==w["c_bits"]and qp.bit_length()==w["p_bits"];assert math.gcd(*(aa+bb))==1;_check_ideal_root(qp,sp,tp,ps);_check_ideal_root(qc,sc,tc,cs);assert(_eval_poly_mod(aa,sp,qp)-tp*_eval_poly_mod(bb,sp,qp))%qp==0;assert(_eval_poly_mod(aa,sc,qc)-tc*_eval_poly_mod(bb,sc,qc))%qc==0;nf,ng=norms_fg_fn(aa,bb);np_val=nf if ps=="f" else ng;nc_val=nf if cs=="f" else ng;assert np_val%qp==0 and np_val%(qp*qp)!=0;assert nc_val%qc==0 and nc_val%(qc*qc)!=0;Bc,dec,dqc=lll_fn(sq_hnf_fn(qc,sc,tc));assert dec==qc*qc and dqc==(1265625**2)*qc*qc;assert BC.screen_special_q_basis(Bc,qc,cs,norms_fg_fn)is True;ab_norm=math.sqrt(sum(x*x for x in aa)+sum(x*x for x in bb));b0_norm=math.sqrt(sum(x*x for x in Bc[0]));assert ab_norm>b0_norm;lqc=math.log2(qc);bkey=_bin_for_log2(lqc,bins);assert bkey[0]<=lqc<bkey[1];dp=res["DET"][bkey,cs];Rs,ns,iAs,kAs,kBs=dp["R"],dp["n"],dp["iA"],dp["kA"],dp["kB"];Gc,Uic,dhc=e16_chol_invT(Bc,G8);R_ell_c=((DS.CELLS[Rs]*30.0*math.factorial(8)*dhc)/(math.pi**8))**(1.0/16.0);pr_sum=0.0;kept=0
  for _ in range(n_cells):
   kk,vv=e16_sample_cell(Bc,Uic,Gc,R_ell_c,places,facets,rng);ok_bc,nf_rem,ng_rem,_,_=BC.bound_cell_check_and_cap(vv[:8],vv[8:],dp["nf"],dp["ng"],lq=lqc,side=cs)
   if not ok_bc:continue
   nf_ex,ng_ex=norms_fg_fn(vv[:8],vv[8:])
   if nf_ex==0 or ng_ex==0:continue
   nf_ex_rem=math.log2(nf_ex)-(lqc if cs=="f" else 0.0);ng_ex_rem=math.log2(ng_ex)-(lqc if cs=="g" else 0.0);assert nf_ex_rem<=nf_rem+1e-9 and ng_ex_rem<=ng_rem+1e-9
   if nf_ex_rem<dp["nf_floor"]or ng_ex_rem<dp["ng_floor"]:continue
   kept+=1;pf=DS.ss_lower2(nf_rem,Pm.LX,float(ns),iAs,kAs,kBs,384,Pm.ALPHA_F,0.0);pg=DS.ss_lower2(ng_rem,Pm.LX,float(ns),iAs,kAs,kBs,384,Pm.ALPHA_G,0.0);pr_sum+=pf*pg
  rat=(pr_sum/n_cells)/(2.0**dp["pr_log2"]);assert kept>0 and rat>=2.0;rows.append(dict(slot=w["slot"],p_side=ps,p_bits=w["p_bits"],c_side=cs,c_bits=w["c_bits"],exact_R=Rs,kept=kept,screened_cert_ratio=round(rat,2)))
 return dict(ok=True,wall_s=round(time.perf_counter()-t0,4),part1_n_pairs=p1["n_pairs"],part1_child_bit_range=p1["child_bit_range"],part1_below_1x=p1["children_below_1x"],part1_min_ratio=p1["cert_ratio_quantiles"]["min"],part1_stratum_diff_log2=p1["stratum_controlled_weighted_minus_unweighted_log2"],part2a_n_children=p2a["n_reached_children"],part2a_child_bit_range=p2a["child_bit_range"],part2a_below_1x=p2a["children_below_1x"],part2a_geom_ratio=p2a["geom_mean_child_over_ctrl"],part2a_ks_p=p2a["ks_2samp_p"],live_witnesses_n=len(rows),live_witnesses_bit_range=[min(r["c_bits"]for r in rows),max(r["c_bits"]for r in rows)],live_witnesses_min_ratio=min(r["screened_cert_ratio"]for r in rows),live_witnesses=rows,)
def e16_build_vor_facets(rdir):import cmath,unitdomain as _UD_V;places=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];u10=_UD_V.load_pkg_tables(rdir,load_hist=False)["pool"]["voronoi_units_10"];facets=[[abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in places]for u in u10];return places,u10,facets
def e16_in_fvor_ab(aa,bb,places,facets):x4=[(abs(sum(aa[j]*(z**j)for j in range(8)))**2)+(abs(sum(bb[j]*(z**j)for j in range(8)))**2)for z in places];t2=sum(x4);return all(sum(fj*xj for fj,xj in zip(fc,x4))>=t2-1e-7*t2 for fc in facets)
def e16_chol_invT(Bp,G8):
 def _qcm_dot(u,v):
  s=0.0
  for i in range(8):
   gi=G8[i];ui,ub=u[i],u[8+i]
   if ui:s+=ui*sum(gi[j]*v[j]for j in range(8))
   if ub:s+=ub*sum(gi[j]*v[8+j]for j in range(8))
  return s
 G_r=[[_qcm_dot(Bp[i],Bp[j])for j in range(16)]for i in range(16)];L=[[0.0]*16 for _ in range(16)]
 for i in range(16):
  for j in range(i+1):s=G_r[i][j]-sum(L[i][k]*L[j][k]for k in range(j));L[i][j]=math.sqrt(max(1e-30,s))if i==j else s/L[j][j]
 Um=[[L[j][i]for j in range(16)]for i in range(16)];Uinv=[[0.0]*16 for _ in range(16)]
 for c in range(16):
  x=[0.0]*16
  for i in range(15,-1,-1):x[i]=((1.0 if i==c else 0.0)-sum(Um[i][j]*x[j]for j in range(i+1,16)))/Um[i][i]
  for r in range(16):Uinv[r][c]=x[r]
 det_half=1.0
 for i in range(16):det_half*=L[i][i]
 return G_r,Uinv,det_half
def e16_sample_cell(Bp,Uinv,G_r,R_ell,places,facets,rng_ex):
 r2_ell=R_ell*R_ell
 while True:
  u=[rng_ex.gauss(0.0,1.0)for _ in range(16)];sc=R_ell*(rng_ex.random()**0.0625)/math.sqrt(sum(x*x for x in u));kk=[round(sum(Uinv[i][j]*u[j]for j in range(16))*sc)for i in range(16)]
  if not any(kk):continue
  qval=sum(kk[i]*sum(G_r[i][j]*kk[j]for j in range(16))for i in range(16))
  if qval<=r2_ell and math.gcd(*kk)==1:
   for x in reversed(kk):
    if x:
     if x<0:kk=[-y for y in kk]
     break
   vv=[sum(kk[i]*Bp[i][j]for i in range(16))for j in range(16)]
   if e16_in_fvor_ab(vv[:8],vv[8:],places,facets):return kk,vv
def e16_verify_fvor_core(B_bc,G8,cells32,rdir,mul_z):
 import random;places,u10,facets=e16_build_vor_facets(rdir);G_bc,Uinv_bc,dh_bc=e16_chol_invT(B_bc,G8);R_bc=((cells32*30.0*math.factorial(8)*dh_bc)/(math.pi**8))**(1.0/16.0);seen_vor=dup_units=0;rng_e=random.Random(20261125)
 for _ in range(80):
  u16=[rng_e.gauss(0.0,1.0)for _ in range(16)];sc16=R_bc*(rng_e.random()**0.0625)/math.sqrt(sum(x*x for x in u16));kk16=[round(sum(Uinv_bc[i][j]*u16[j]for j in range(16))*sc16)for i in range(16)]
  if not any(kk16):continue
  vv16=[sum(kk16[i]*B_bc[i][j]for i in range(16))for j in range(16)]
  if e16_in_fvor_ab(vv16[:8],vv16[8:],places,facets):
   seen_vor+=1;t2_0=sum((abs(sum(vv16[j]*(z**j)for j in range(8)))**2)+(abs(sum(vv16[8+j]*(z**j)for j in range(8)))**2)for z in places)
   for u in u10:
    ua=mul_z(u,vv16[:8]);ub=mul_z(u,vv16[8:]);t2_u=sum((abs(sum(ua[j]*(z**j)for j in range(8)))**2)+(abs(sum(ub[j]*(z**j)for j in range(8)))**2)for z in places)
    if t2_u<t2_0-1e-6*t2_0:dup_units+=1
 assert dup_units==0 and seen_vor>=25;z0=places[0];t30=math.tan(math.pi/30.0);zb_re=[sum(B_bc[i][j]*(z0**j).real for j in range(8))for i in range(16)];zb_im=[sum(B_bc[i][j]*(z0**j).imag for j in range(8))for i in range(16)];g00=G_bc[0][0];r2_bc=R_bc*R_bc;line_bases={};flat_seen={};n_lines_ok=0;flat_off=0
 for _ in range(48):
  u16=[rng_e.gauss(0.0,1.0)for _ in range(16)];sc16=R_bc*(rng_e.random()**0.0625)/math.sqrt(sum(x*x for x in u16));kt=[round(sum(Uinv_bc[i][j]*u16[j]for j in range(16))*sc16)for i in range(16)];ell=tuple(kt[1:])
  if ell in line_bases:continue
  b1=sum(G_bc[0][j]*kt[j]for j in range(1,16));c0=sum(kt[i]*sum(G_bc[i][j]*kt[j]for j in range(1,16))for i in range(1,16));disc=b1*b1-g00*(c0-r2_bc)
  if disc<0.0:continue
  sq=math.sqrt(disc);lo0=math.ceil((-b1-sq)/g00);hi0=math.floor((-b1+sq)/g00)
  if hi0-lo0>400:mid0=(lo0+hi0)//2;lo0,hi0=mid0-200,mid0+200
  re_b=sum(kt[j]*zb_re[j]for j in range(1,16));im_b=sum(kt[j]*zb_im[j]for j in range(1,16));r0,i0=zb_re[0],zb_im[0];in_pts=[]
  for x0 in range(lo0,hi0+1):
   if g00*x0*x0+2.0*b1*x0+c0<=r2_bc+1e-6*r2_bc:
    rx=re_b+x0*r0;ix=im_b+x0*i0
    if rx>0.0 and-t30*rx<=ix<t30*rx:in_pts.append(x0)
  if len(in_pts)>=2:
   assert in_pts==list(range(in_pts[0],in_pts[-1]+1));lb=flat_off-in_pts[0];line_bases[ell]=lb
   for x0 in in_pts:addr=lb+x0;assert addr not in flat_seen;flat_seen[addr]=(ell,x0)
   flat_off+=len(in_pts);n_lines_ok+=1
 assert n_lines_ok>=1 and len(flat_seen)==flat_off;return places,u10,facets,seen_vor,dup_units
def verify_theorems_ab_live(V_mod,Pm,B_bc,q_bc,s_bc,t_bc):
 t0=time.perf_counter();G8=V_mod._G8;mul_z=V_mod._mul_z;PHI15=V_mod.PHI15;det_G8=1265625
 Mz=[[0]*8 for _ in range(8)]
 for i in range(7):Mz[i+1][i]=1
 for i in range(8):Mz[i][7]=-PHI15[i]
 def _mm(A,B):return[[sum(A[i][k]*B[k][j]for k in range(8))for j in range(8)]for i in range(8)]
 def _mt(A):return[[A[j][i]for j in range(8)]for i in range(8)]
 assert _mm(_mm(_mt(Mz),G8),Mz)==G8
 I8=[[1 if i==j else 0 for j in range(8)]for i in range(8)];Mp=I8;P0=[[0]*8 for _ in range(8)]
 for deg in range(9):
  c=PHI15[deg]
  if c:
   for i in range(8):
    for j in range(8):P0[i][j]+=c*Mp[i][j]
  if deg<8:Mp=_mm(Mp,Mz)
 assert P0==[[0]*8 for _ in range(8)]
 M3=_mm(_mm(Mz,Mz),Mz);M5=_mm(_mm(M3,Mz),Mz);M15=_mm(_mm(M5,M5),M5);assert M15==I8 and M3!=I8 and M5!=I8
 C_M=(float(1<<16)*math.factorial(8)/(math.pi**8))**(1.0/8.0);assert 4.7929<C_M<=4.7930
 U8=((1,0,0,0,0,0,0,0),(0,0,0,0,0,1,0,0),(0,0,0,1,0,0,0,0),(0,0,0,0,0,0,1,0),(0,1,0,0,0,0,0,0),(-1,1,0,0,1,-1,0,1),(0,0,0,0,1,0,0,0),(0,0,1,0,0,0,0,0))
 from fractions import Fraction as _F
 def _det_f(mat):
  n=len(mat);A=[[_F(x)for x in r]for r in mat];sg=1
  for c in range(n):
   pv=next(r for r in range(c,n)if A[r][c]!=0)
   if pv!=c:A[c],A[pv]=A[pv],A[c];sg=-sg
   for r in range(c+1,n):
    f=A[r][c]/A[c][c]
    for j in range(c,n):A[r][j]-=f*A[c][j]
  d=_F(sg)
  for i in range(n):d*=A[i][i]
  return d
 assert abs(_det_f(U8))==1 and _det_f(G8)==det_G8
 Gp=[[_F(sum(U8[i][a]*G8[a][b]*U8[j][b]for a in range(8)for b in range(8)))for j in range(8)]for i in range(8)]
 Bn=[];mu_gs=[[_F(0)]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i):
   s=Gp[i][j]
   for k in range(j):s-=mu_gs[i][k]*mu_gs[j][k]*Bn[k]
   mu_gs[i][j]=s/Bn[j]
  s=Gp[i][i]
  for k in range(i):s-=mu_gs[i][k]*mu_gs[i][k]*Bn[k]
  Bn.append(s)
 sum_bn=sum(Bn);assert sum_bn==_F(1141,24);rho_cov=math.sqrt(float(sum_bn/2));assert 4.8755<rho_cov<=4.8756
 def _qcm_sq(v):
  a,b=v[:8],v[8:]
  return sum(a[i]*G8[i][j]*a[j]+b[i]*G8[i][j]*b[j]for i in range(8)for j in range(8))
 def _in_lq(v,q,s,t):
  av=bv=0;sp=1
  for i in range(8):av=(av+v[i]*sp)%q;bv=(bv+v[8+i]*sp)%q;sp=(sp*s)%q
  return(av-t*bv)%q==0
 def _rank_mod(rows,mod=1000000007):
  A=[[x%mod for x in r]for r in rows];m=len(A);n=len(A[0]);rk=0
  for c in range(n):
   pv=next((r for r in range(rk,m)if A[r][c]!=0),None)
   if pv is None:continue
   A[rk],A[pv]=A[pv],A[rk];inv=pow(A[rk][c],-1,mod)
   for j in range(c,n):A[rk][j]=(A[rk][j]*inv)%mod
   for r in range(m):
    if r!=rk and A[r][c]:
     f=A[r][c]
     for j in range(c,n):A[r][j]=(A[r][j]-f*A[rk][j])%mod
   rk+=1
  return rk
 def _orbit8(v):
  out=[list(v)];cur=list(v)
  for _ in range(7):cur=mul_z(cur[:8],[0,1,0,0,0,0,0,0])+mul_z(cur[8:],[0,1,0,0,0,0,0,0]);out.append(cur)
  return out
 rng_ab=random.Random(20261211);ideals=[(q_bc,s_bc,t_bc,B_bc)]
 for bits,sd in((72,"f"),(180,"g")):
  qi,si,ti=V_mod._sample_ideal(bits,sd,rng_ab);Bi,_,_=V_mod._lll_16d_qcm(V_mod._sq_hnf(qi,si,ti));ideals.append((qi,si,ti,Bi))
 max_lll_prod_ratio=0.0
 for qi,si,ti,Bi in ideals:
  v1=min(Bi,key=_qcm_sq);o1=_orbit8(v1);n1=_qcm_sq(v1);assert n1>0 and all(_in_lq(u,qi,si,ti)and _qcm_sq(u)==n1 for u in o1)and _rank_mod(o1)==8
  v9=min((r for r in Bi if _rank_mod(o1+[r])==9),key=_qcm_sq);o2=_orbit8(v9);n9=_qcm_sq(v9);assert n9>=n1 and all(_in_lq(u,qi,si,ti)and _qcm_sq(u)==n9 for u in o2)and _rank_mod(o1+o2)==16
  Dq=(float(qi)*det_G8)**0.0625;rat=math.sqrt(float(n1)*float(n9))/(Dq*Dq);max_lll_prod_ratio=max(max_lll_prod_ratio,rat)
 assert max_lll_prod_ratio<C_M
 u_abs=abs(U_BLS);v16_30=(math.pi**8)/(30.0*math.factorial(8));max_frac_c44=max_frac_c48=0.0
 for b in [69.25]+list(range(70,260)):
  D_hi=((2.0**(b+1.0))*det_G8)**0.0625;N_id_lo=0.99*((2.0**b)/((b+1.0)*math.log(2.0)))
  for c in(0.44,0.48):
   Rc=c*D_hi;kf=int((72.0*math.log2(Rc)-108.0)//b);kg=int((8.0*math.log2(u_abs)+24.0*math.log2(Rc)-36.0)//b)
   nbad_orb=v16_30*(2.0**(b+1.0))*((c+rho_cov/D_hi)**16);fr=max(kf,kg)*nbad_orb/N_id_lo
   if c==0.44:max_frac_c44=max(max_frac_c44,fr)
   else:max_frac_c48=max(max_frac_c48,fr)
 assert max_frac_c44<3.0e-4 and max_frac_c48<9.5e-4
 small_ps=(2,3,5,7,11,13,17,19,23,29,31,61);crt_checks=0
 for qi,si,ti,_ in ideals:
  assert qi>=(1<<int(Pm.LX))
  for p in small_ps:
   assert p<(1<<int(Pm.LX))and math.gcd(p,qi)==1;p2=p*p;uq=(pow(qi,-1,p2)*qi)
   assert uq%qi==0 and uq%p2==1
   for j in range(16):
    w=[0]*16;w[j]=uq;assert _in_lq(w,qi,si,ti)and all((w[k]%p2)==(1 if k==j else 0)for k in range(16))
   crt_checks+=1
 assert crt_checks==len(ideals)*len(small_ps)
 return dict(ok=True,wall_s=round(time.perf_counter()-t0,4),theorem_a_isometry_ok=True,theorem_a_2plateau_ideals=len(ideals),theorem_a_C_M=round(C_M,6),theorem_a_max_lll_l1l16_over_D2=round(max_lll_prod_ratio,4),theorem_a_rho_cov_babai=round(rho_cov,6),theorem_a_egeom_max_frac_c44=round(max_frac_c44,6),theorem_a_egeom_max_frac_c48=round(max_frac_c48,6),theorem_b_crt_surjective_ok=True,theorem_b_small_primes_checked=len(small_ps),theorem_b_crt_pairs=crt_checks,)
