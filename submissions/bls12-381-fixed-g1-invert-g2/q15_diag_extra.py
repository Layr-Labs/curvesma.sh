import base64,json,lzma;import math;import random;import time;import operator as _OP;_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));U_BLS=-0xD201000000010000
PROD_WITNESSES_8=tuple(json.loads(lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0?V6Ze0K^p1?;lo*k1-<j@QbmbJDx0kWG0s#K58E&%s0#8k*rxD}<qMSB(CzzaoDTXhjkLE@gq@2fE~q&F9qp^@0P(}Wp9CChu29X+P*2;>K*v<7+LZ*hma=R4;vk}1&2{>JLdz?&>niyTFbj7-WIU-7do3-Jt>q8tR<M^{UkvTj$VP*3M1NW8D&s>+{Gm6D>N!>G}e1F58_9!v6UIWB9^K6Eefs9f$Ksi`|9`Jh5=8HPWJx%L_{f6c`+K84duE}fY`t?PK3AY<f#Z*hC{+@=4X-MxQr93py_oV++_OJd}=Bj*X*S;KZS9|Fa)TJj3gpPN*QDU70Ky>I%}7*-@PgA77aa##&}J^Pu@k-YG@f>X{3K!Pe6g_4vV&n5<zhOg=HGT$eFj;{l1`bAd!$gIG5-KqO5u;|73RJ-cqYavz*AiV24c@#$n?t~j?S(s$M|7mVvb~@@|K&WBVspu8mUbCymzGnt!^k;JxA3A#?A)(E4T;yj}07vO}tLB5r%Lz)HZfD2L0F>;mYF<`blmL+)0m7|3x0TyWCm)D-nw@Pk6d(er$*Q>p=5F{N+1e{aSjf#m`wD@Kz(!+?LMX#>jG9OGjt!YN%Br7>zxz#>9pjiCQ?3*XFO+n46Dc|xX5UIOn3E&Su^Mq-d(RR-b-0_tyyFPsw|BZ1LsXL8xDDjTeJ)lhzGWHt8erKF|E3ZVykg!`U9olRqL3(k`s7n4Zn-I?2&QAK)hL#TCcb6>BaiR0u^K~}`~%&?nsUR3b601#an11biDE#Y$=qCoHTV!)({^$Xxd)t_0AFbtP&VAf@i#|gL9d$tA4N0xQi3t>A=VfJVV>VfPkRf+FV?C&qO8+=?cs4U+R<d3k9Mv(@2<@emVRt9zOI)|6(^_J&`c#KTq_*c?!h*xAl5_<h9YKuB!qy6*{KFar+K@>S*<UNdOQ!*`-m7KxI`o|yj<28?e9<8pq=tv%?fj?oz3gL^rr3t+@RlIR6g*EUr4HDx%v%AdpP$TkEy8e5=25`U-{f;BD-zwA+j#wB7KbHHfFN=y28QtFWf;6bL%{*iGpYXkXkhls-8fIF2K)37GR>=g5&=^uvD>t;)fj!atl0?1Y9+f1YuSB@4$`;&h2GT8eF~!(4P0K_YE~b&o@WFblV|92r@OuD%Pw)PztX$JCIAx>X%&@Y8X<F6a3j>75+US^NCtV84UND>wQe%57X<qT&@l1c7)Qj|0@uX&k_LR1)_kSBcpr72s@iYgSvqJoDAHFZx2^db$Agq=p9rOfum0zDomGipp`~sRQw077;|ZEuMz8|FWtH_!$(!z%pwPEf9#0w_>ZevE#9v&)?f2%df#>ZdxxFQJ;0d-n`j*=!adv*o_*p7uew*>(FXq&JIPJO<h&{F$__omb8^^fTHMYVqmq5<9-H7BLMkcer)kP1Dvqu_w6hc|jkc+f9CI!&U7x3nE?#*1D#x#qTjeY!)%+4Vl9$xqtu<ymn0tu?$jvl|T|BHsJWn32ZnPyGmDR`xd2kvTBO{Oyr#kEYey)%|rzNAqN-O^k$<Whse!4XfuL~dVmS#V`3I`)(tB_+7&c(nbw##sG7<|{^M2VEKiCD$?M=MNCBV=t+m95*aeYNkMz{vFM1QJ0@mHKD&--j(adrMwaY6YeKX*hFdvn=*U;_CzP_$n{&WeqDmnvBlawWBtYkw;*Df5-H0jS2h%pG{_4Q(YPj7|@JalW9u@=jZ<iMToNxEeh{vT{yEeq|&Y#MaOO!8XqATx_gfM;XJ`|#q``N00000L<w*RE5g1$00D{%z8e4lN~dt<vBYQl0ssI200dcD")).decode()))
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
  else:rs0=rs1=()
  if len(rs0)==len(om_s)and len(rs1)==len(om_s):tot_s=(1.0-frac)*_SUMPROD(om_s,rs0)+frac*_SUMPROD(om_s,rs1);ep0=om_s[0]*((1.0-frac)*rs0[0]+frac*rs1[0]);ep1=om_s[-1]*((1.0-frac)*rs0[-1]+frac*rs1[-1]);acc=(tot_s-0.5*(ep0+ep1))*h
  else:acc=sum((0.5 if(j==0 or j==n_steps)else 1.0)*om_s[j]*_interp(rho,u-(1.0+j*h),step)for j in range(n_steps+1))*h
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
def _g8_chol_and_inv(G8):
 L=[[0.0]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i+1):s=G8[i][j]-sum(L[i][k]*L[j][k]for k in range(j));L[i][j]=math.sqrt(max(1e-30,s))if i==j else s/L[j][j]
 U=[[L[j][i]for j in range(8)]for i in range(8)];Uinv=[[0.0]*8 for _ in range(8)]
 for c in range(8):
  x=[0.0]*8
  for i in range(7,-1,-1):x[i]=((1.0 if i==c else 0.0)-sum(U[i][j]*x[j]for j in range(i+1,8)))/U[i][i]
  for r in range(8):Uinv[r][c]=x[r]
 return U,Uinv
def extract_oh_lagrange_basis(Bp,q,mul_z,norm_q15):
 v1=Bp[0];v1a,v1b=v1[:8],v1[8:]
 for row in Bp[1:]:
  m1=mul_z(v1a,row[8:]);m2=mul_z(v1b,row[:8]);d=[m1[i]-m2[i]for i in range(8)]
  if abs(norm_q15(d))==q:return v1,row,"oh_lagrange"
 raise ValueError("no oh_lagrange basis")
def _lll_8d_g8(B_in,G8):
 n=8;M=[list(r)for r in B_in];sp=_SUMPROD;d=[1]*(n+1);lam=[[0]*n for _ in range(n)];GM=[[sp(G8[t],r)for t in range(8)]for r in M]
 for i in range(n):
  mi=M[i]
  for j in range(i+1):
   u=sp(mi,GM[j])
   for k in range(j):u=(d[k+1]*u-lam[i][k]*lam[j][k])//d[k]
   if j<i:lam[i][j]=u
   else:d[i+1]=u
 k=1
 while k<n:
  for l in range(k-1,-1,-1):
   if 2*abs(lam[k][l])>d[l+1]:
    q=(2*lam[k][l]+d[l+1])//(2*d[l+1])if lam[k][l]>0 else-((-2*lam[k][l]+d[l+1])//(2*d[l+1]))
    if q:
     M[k]=[x-q*y for x,y in zip(M[k],M[l])];lam[k][l]-=q*d[l+1]
     for j in range(l):lam[k][j]-=q*lam[l][j]
  if 100*(d[k-1]*d[k+1]+lam[k][k-1]**2)<99*d[k]*d[k]:
   M[k],M[k-1]=M[k-1],M[k]
   for j in range(k-1):lam[k][j],lam[k-1][j]=lam[k-1][j],lam[k][j]
   for i in range(k+1,n):t=lam[i][k-1];lam[i][k-1]=(lam[k][k-1]*t+d[k-1]*lam[i][k])//d[k];lam[i][k]=(d[k+1]*t-lam[k][k-1]*lam[i][k])//d[k]
   d[k]=(d[k-1]*d[k+1]+lam[k][k-1]**2)//d[k]
   if k>1:k-=1
  else:k+=1
 return M
def fallback_piq_basis(q,s,t,G8,mul_z,norm_q15):
 rp=[pow(s,i,q)for i in range(8)];H=[[0]*8 for _ in range(8)];H[0][0]=q
 for i in range(1,8):H[i][0]=(-rp[i])%q;H[i][i]=1
 M=_lll_8d_g8(H,G8);pi_q=next((r for r in M if abs(norm_q15(r))==q),None)
 if pi_q is None:raise ValueError("pi_q not found in 8D LLL")
 v1=list(pi_q)+[0]*8;v2=[t%q]+[0]*7+[1]+[0]*7;return v1,v2,pi_q
def s16_sample_cell(v1,v2,R_g,Uinv8,G8,places,facets,rng_ex,mul_z):
 r2=float(R_g*R_g);v1a,v1b,v2a,v2b=v1[:8],v1[8:],v2[:8],v2[8:]
 while True:
  u=[rng_ex.gauss(0.0,1.0)for _ in range(16)];sc=R_g*(rng_ex.random()**0.0625)/math.sqrt(sum(x*x for x in u));al=[round(sum(Uinv8[i][j]*u[j]for j in range(8))*sc)for i in range(8)];be=[round(sum(Uinv8[i][j]*u[8+j]for j in range(8))*sc)for i in range(8)]
  if not any(al):continue
  n2=sum(al[i]*sum(G8[i][j]*al[j]for j in range(8))+be[i]*sum(G8[i][j]*be[j]for j in range(8))for i in range(8))
  if n2<=r2 and e16_in_fvor_ab(al,be,places,facets):
   m1a,m2a=mul_z(al,v1a),mul_z(be,v2a);m1b,m2b=mul_z(al,v1b),mul_z(be,v2b);vv=[m1a[i]+m2a[i]for i in range(8)]+[m1b[i]+m2b[i]for i in range(8)]
   if any(vv[:8])and any(vv[8:]):return(al,be),vv
def verify_highbit_prod_diagnostics(res,Pm,BC,DS,lll_fn,sq_hnf_fn,norms_fg_fn,arc,n_cells=8,G8=None,places=None,facets=None,mul_z=None,norm_q15=None):
 t0=time.perf_counter()
 if G8 is None:G8=[[8 if d==0 else(-4 if d in(5,10)else(-2 if d in(3,6,9,12)else 1))for d in(((i-j)%15)for j in range(8))]for i in range(8)]
 if places is None or facets is None:from pathlib import Path;places,_,facets=e16_build_vor_facets(Path(__file__).resolve().parent)
 if mul_z is None or norm_q15 is None:import verify_q15_descent as _V0;mul_z,norm_q15=_V0._mul_z,_V0._norm_q15
 _,Uinv8=_g8_chol_and_inv(G8);hb=arc["highbit_prod_children"];p1=hb["part1_prod_deg72_24_encountered_law_highbit"];p2a=hb["part2a_deg32_24_unplanted_highbit"];assert p1["n_pairs"]==384 and p1["children_below_1x"]==0 and p1["child_vq_basis_failures"]==0;assert p1["child_bit_range"][0]>=100 and p1["child_bit_range"][1]>=230;assert p2a["n_reached_children"]==200 and p2a["children_below_1x"]==0 and p2a["vq_basis_failures_children"]==0;assert p2a["child_bit_range"][0]>=100 and p2a["child_bit_range"][1]>=240 and p2a["ks_2samp_p"]>=0.50;rng=random.Random(20261124);bins=res["bins"];rows=[]
 for w in PROD_WITNESSES_8:
  qp,sp,tp,ps=w["q_p"],w["s_p"],w["t_p"],w["p_side"];qc,sc,tc,cs=w["q_c"],w["s_c"],w["t_c"],w["c_side"];aa,bb=w["a"],w["b"];assert qc>=(1<<70)and qc<qp;assert qc.bit_length()==w["c_bits"]and qp.bit_length()==w["p_bits"];assert math.gcd(*(aa+bb))==1;_check_ideal_root(qp,sp,tp,ps);_check_ideal_root(qc,sc,tc,cs);assert(_eval_poly_mod(aa,sp,qp)-tp*_eval_poly_mod(bb,sp,qp))%qp==0;assert(_eval_poly_mod(aa,sc,qc)-tc*_eval_poly_mod(bb,sc,qc))%qc==0;nf,ng=norms_fg_fn(aa,bb);np_val=nf if ps=="f" else ng;nc_val=nf if cs=="f" else ng;assert np_val%qp==0 and np_val%(qp*qp)!=0;assert nc_val%qc==0 and nc_val%(qc*qc)!=0;Bc,dec,dqc=lll_fn(sq_hnf_fn(qc,sc,tc));assert dec==qc*qc and dqc==(1265625**2)*qc*qc;assert BC.screen_special_q_basis(Bc,qc,cs,norms_fg_fn)is True;v1c,v2c,_=extract_oh_lagrange_basis(Bc,qc,mul_z,norm_q15);ab_norm=math.sqrt(sum(x*x for x in aa)+sum(x*x for x in bb));b0_norm=math.sqrt(sum(x*x for x in Bc[0]));assert ab_norm>b0_norm;lqc=math.log2(qc);bkey=_bin_for_log2(lqc,bins);assert bkey[0]<=lqc<bkey[1];dp=res["DET"][bkey,cs];Rs,ns,iAs,kAs,kBs=dp["R"],dp["n"],dp["iA"],dp["kA"],dp["kB"];pr_sum=0.0;kept=0
  for _ in range(n_cells):
   _,vv=s16_sample_cell(v1c,v2c,Rs,Uinv8,G8,places,facets,rng,mul_z);ok_bc,nf_rem,ng_rem,_,_=BC.bound_cell_check_and_cap(vv[:8],vv[8:],dp["nf"],dp["ng"],lq=lqc,side=cs)
   if not ok_bc:continue
   nf_ex,ng_ex=norms_fg_fn(vv[:8],vv[8:])
   if nf_ex==0 or ng_ex==0:continue
   nf_ex_rem=math.log2(nf_ex)-(lqc if cs=="f" else 0.0);ng_ex_rem=math.log2(ng_ex)-(lqc if cs=="g" else 0.0);assert nf_ex_rem<=nf_rem+1e-9 and ng_ex_rem<=ng_rem+1e-9
   if nf_ex_rem<dp["nf_floor"]or ng_ex_rem<dp["ng_floor"]:continue
   kept+=1;pf=DS.ss_lower2(nf_rem,Pm.LX,float(ns),iAs,kAs,kBs,384,Pm.ALPHA_F,0.0);pg=DS.ss_lower2(ng_rem,Pm.LX,float(ns),iAs,kAs,kBs,384,Pm.ALPHA_G,0.0);pr_sum+=pf*pg
  rat=(pr_sum/n_cells)/(2.0**dp["pr_log2"]);assert kept>0 and rat>=1.0;rows.append(dict(slot=w["slot"],p_side=ps,p_bits=w["p_bits"],c_side=cs,c_bits=w["c_bits"],exact_R=Rs,kept=kept,screened_cert_ratio=round(rat,2)))
 return dict(ok=True,wall_s=round(time.perf_counter()-t0,4),domain="S16_G8_W30_FVor16",part1_n_pairs=p1["n_pairs"],part1_child_bit_range=p1["child_bit_range"],part1_below_1x=p1["children_below_1x"],part1_min_ratio=p1["cert_ratio_quantiles"]["min"],part1_stratum_diff_log2=p1["stratum_controlled_weighted_minus_unweighted_log2"],part2a_n_children=p2a["n_reached_children"],part2a_child_bit_range=p2a["child_bit_range"],part2a_below_1x=p2a["children_below_1x"],part2a_geom_ratio=p2a["geom_mean_child_over_ctrl"],part2a_ks_p=p2a["ks_2samp_p"],live_witnesses_n=len(rows),live_witnesses_bit_range=[min(r["c_bits"]for r in rows),max(r["c_bits"]for r in rows)],live_witnesses_min_ratio=min(r["screened_cert_ratio"]for r in rows),live_witnesses=rows,)
def e16_build_vor_facets(rdir):import cmath,unitdomain as _UD_V;places=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];u10=_UD_V.load_pkg_tables(rdir,load_hist=False)["pool"]["voronoi_units_10"];facets=[[abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in places]for u in u10];return places,u10,facets
def e16_in_fvor_ab(aa,bb,places,facets):x4=[(abs(sum(aa[j]*(z**j)for j in range(8)))**2)+(abs(sum(bb[j]*(z**j)for j in range(8)))**2)for z in places];t2=sum(x4);return all(sum(fj*xj for fj,xj in zip(fc,x4))>=t2-1e-7*t2 for fc in facets)
def verify_c_vor16_12simplex(facets):
 planes=[[fc[j]-1.0 for j in range(4)]for fc in facets];n_pl=len(planes);verts=[]
 def s4(M,rhs):
  A=[list(M[r])+[rhs[r]]for r in range(4)]
  for c in range(4):
   pv=max(range(c,4),key=lambda r:abs(A[r][c]))
   if abs(A[pv][c])<1e-11:return None
   A[c],A[pv]=A[pv],A[c];iv=1.0/A[c][c]
   for j in range(c,5):A[c][j]*=iv
   for r in range(4):
    if r!=c and abs(A[r][c])>1e-15:
     f=A[r][c]
     for j in range(c,5):A[r][j]-=f*A[c][j]
  return tuple(A[r][4]for r in range(4))
 for i in range(n_pl):
  for j in range(i+1,n_pl):
   for k in range(j+1,n_pl):
    p=s4([planes[i],planes[j],planes[k],[1.0,1.0,1.0,1.0]],[0.0,0.0,0.0,1.0])
    if p is None or min(p)<-1e-9:continue
    if all(sum(pl[m]*p[m]for m in range(4))>=-1e-9 for pl in planes):
     if not any(max(abs(p[m]-q[m])for m in range(4))<1e-8 for q in verts):verts.append(p)
 assert len(verts)==8;c0=(0.25,0.25,0.25,0.25);d3=lambda a,b,c:a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);M4=[]
 for a in range(4):
  for b in range(4):
   for c in range(4):
    for d in range(4):cnt=[0,0,0,0];cnt[a]+=1;cnt[b]+=1;cnt[c]+=1;cnt[d]+=1;M4.append((a,b,c,d,math.factorial(cnt[0])*math.factorial(cnt[1])*math.factorial(cnt[2])*math.factorial(cnt[3])))
 v8=v16=0.0;ns=0
 for pl in planes:
  fvs=[v for v in verts if abs(sum(pl[m]*v[m]for m in range(4)))<1e-8]
  if len(fvs)<3:continue
  fc=[sum(v[m]for v in fvs)/len(fvs)for m in range(3)];e1=[fvs[0][m]-fc[m]for m in range(3)];n1=math.sqrt(sum(x*x for x in e1));e1=[x/n1 for x in e1];nm=[pl[0]-pl[3],pl[1]-pl[3],pl[2]-pl[3]];nn=math.sqrt(sum(x*x for x in nm));nm=[x/nn for x in nm];e2=[nm[1]*e1[2]-nm[2]*e1[1],nm[2]*e1[0]-nm[0]*e1[2],nm[0]*e1[1]-nm[1]*e1[0]];fvs.sort(key=lambda v:math.atan2(sum((v[m]-fc[m])*e2[m]for m in range(3)),sum((v[m]-fc[m])*e1[m]for m in range(3))))
  for t in range(1,len(fvs)-1):
   vs=(c0,fvs[0],fvs[t],fvs[t+1]);dd=abs(d3([vs[1][m]-vs[0][m]for m in range(3)],[vs[2][m]-vs[0][m]for m in range(3)],[vs[3][m]-vs[0][m]for m in range(3)]));v8+=dd;v16+=dd*sum(mf*vs[a][0]*vs[b][1]*vs[c][2]*vs[d_][3]for a,b,c,d_,mf in M4);ns+=1
 assert ns==12 and abs(v8-3.0/(5.0*math.sqrt(5.0)))<1e-12 and abs(v16-0.573784981106346)<1e-12;Pm=4000;sv=bytearray(b"\x01")*(Pm+1);sv[0:2]=b"\x00\x00"
 for i in range(2,math.isqrt(Pm)+1):
  if sv[i]:sv[i*i::i]=b"\x00"*((Pm-i*i)//i+1)
 iz=1.0
 for p in range(2,Pm+1):
  if not sv[p]:continue
  fp,gp=(4,1)if p==3 else((2,1)if p==5 else((1,8)if p%15==1 else((2,4)if(p*p)%15==1 else(4,2))));iz*=(1.0-p**(-2*fp))**gp
 iz_lb=iz*(1.0-8.0/float(Pm));prod_lb=v16*iz_lb;assert prod_lb>0.560>0.550;return dict(n_vertices=8,n_simplices=12,c_vor8=round(v8,12),c_vor16=round(v16,12),inv_zeta_h2_est=round(iz,8),inv_zeta_h2_lb=round(iz_lb,8),c_vor16_div_zeta2_lb=round(prod_lb,8))
def s16_verify_core(B_bc,G8,q_bc,s_bc,t_bc,rdir,mul_z,norm_q15,r8_live,n_int_ub_fn,full_sturm=False):
 import random;places,u10,facets=e16_build_vor_facets(rdir);U8,Uinv8=_g8_chol_and_inv(G8);v1,v2,bmode=extract_oh_lagrange_basis(B_bc,q_bc,mul_z,norm_q15);assert bmode=="oh_lagrange";fb1,fb2,pi_q=fallback_piq_basis(q_bc,s_bc,t_bc,G8,mul_z,norm_q15);assert abs(norm_q15(pi_q))==q_bc;assert(_eval_poly_mod(fb1[:8],s_bc,q_bc)-t_bc*_eval_poly_mod(fb1[8:],s_bc,q_bc))%q_bc==0 and(_eval_poly_mod(fb2[:8],s_bc,q_bc)-t_bc*_eval_poly_mod(fb2[8:],s_bc,q_bc))%q_bc==0;fd=[mul_z(fb1[:8],fb2[8:])[i]-mul_z(fb1[8:],fb2[:8])[i]for i in range(8)];assert abs(norm_q15(fd))==q_bc
 def _enum_g8(R2):
  sh={};nds=[0];cur=[0]*8
  def rec(idx,rem):
   if idx<0:n2=int(round(R2-rem));sh[n2]=sh.get(n2,0)+1;return
   nds[0]+=1;s=sum(U8[idx][j]*cur[j]for j in range(idx+1,8));ui=U8[idx][idx];rd=math.sqrt(max(0.0,rem+1e-9))/ui
   for v in range(math.ceil(-s/ui-rd-1e-9),math.floor(-s/ui+rd+1e-9)+1):
    d=ui*v+s;nr=rem-d*d
    if nr>=-1e-7:cur[idx]=v;rec(idx-1,max(0.0,nr))
  rec(7,float(R2));return sh,nds[0]
 r2_lim,n_st,exp_v=(64,32,66601)if full_sturm else(32,16,4231);sh_st,_=_enum_g8(r2_lim);assert sum(sh_st.values())==exp_v
 for n in range(n_st+1):assert sh_st.get(2*n,0)==r8_live[n],f"Theta_G8 mismatch at n={n}"
 int_ok=True
 for Rc in(4,5,6):
  shc,n8c=_enum_g8(Rc*Rc);tot_act=n8c+sum(shc.values())+sum((cnt//30)*_enum_g8(Rc*Rc-m)[1]for m,cnt in shc.items()if m>0);assert tot_act<n_int_ub_fn(Rc)
 cv16=verify_c_vor16_12simplex(facets);seen_vor=dup_units=0;rng_e=random.Random(20261125);R_t=160.0;r2_t=R_t*R_t
 def _rnd_ab():u16=[rng_e.gauss(0.0,1.0)for _ in range(16)];sc16=R_t*(rng_e.random()**0.0625)/math.sqrt(sum(x*x for x in u16));return[round(sum(Uinv8[i][j]*u16[j]for j in range(8))*sc16)for i in range(8)],[round(sum(Uinv8[i][j]*u16[8+j]for j in range(8))*sc16)for i in range(8)]
 for _ in range(80):
  al,be=_rnd_ab()
  if not any(al):continue
  if e16_in_fvor_ab(al,be,places,facets):
   seen_vor+=1;t2_0=sum((abs(sum(al[j]*(z**j)for j in range(8)))**2)+(abs(sum(be[j]*(z**j)for j in range(8)))**2)for z in places)
   for u in u10:
    ua=mul_z(u,al);ub=mul_z(u,be);t2_u=sum((abs(sum(ua[j]*(z**j)for j in range(8)))**2)+(abs(sum(ub[j]*(z**j)for j in range(8)))**2)for z in places)
    if t2_u<t2_0-1e-6*t2_0:dup_units+=1
 assert dup_units==0 and seen_vor>=25;n_lines_ok=0;g00=G8[0][0]
 for _ in range(32):
  al,be=_rnd_ab()
  n2a=sum(al[i]*sum(G8[i][j]*al[j]for j in range(8))for i in range(8));rem_b=r2_t-n2a
  if rem_b<=0.0:continue
  b1=sum(G8[0][j]*be[j]for j in range(1,8));c0=sum(be[i]*sum(G8[i][j]*be[j]for j in range(1,8))for i in range(1,8));disc=b1*b1-g00*(c0-rem_b)
  if disc<0.0:continue
  sq=math.sqrt(disc);lo0=math.ceil((-b1-sq)/g00);hi0=math.floor((-b1+sq)/g00)
  if hi0>=lo0+2:
   pts=[x0 for x0 in range(lo0,min(hi0+1,lo0+64))if g00*x0*x0+2.0*b1*x0+c0<=rem_b+1e-6*r2_t];assert pts==list(range(pts[0],pts[-1]+1));n_lines_ok+=1
 assert n_lines_ok>=8;return places,u10,facets,dict(tested=80,fvor_hits=seen_vor,unit_dup_violations=dup_units,oh_lagrange_ok=True,piq_fallback_ok=True,theta_g8_sturm_n_verified=n_st,theta_g8_sturm_vecs=exp_v,cholesky_n_int_ub_verified_R456=int_ok,c_vor16_12simplex=cv16,flat_lines_ok=n_lines_ok)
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
