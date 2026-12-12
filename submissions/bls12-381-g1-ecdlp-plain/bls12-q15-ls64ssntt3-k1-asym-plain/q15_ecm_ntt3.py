import functools;import math;import random;from math import ceil,log1p,log2;from cm_models import NTT3_PRIMES,NTT3_PROD,ntt3_F;import q15_ecm16 as ECM;NTT3_RATIOS=(50,100,30,200,300,500,1000,1500,3000,75,20,10,5,1)
@functools.lru_cache(maxsize=16384)
def _pmul_single_L(na,nb,L):
 d=64*L;h=ECM.MONT5*((L*L)/25.0);g=float(na*nb)*h;e=max(na,nb);b=na+nb-1;S=ceil((2*d+max(1,ceil(log2(e+2))))/64.0);a=b*S+S;c=1<<max(2,ceil(log2(a)))
 if c*((1<<64)-1)**2>=NTT3_PROD or c>(1<<49):return g
 f=ntt3_F(a)+20.0*a+b*(2.0*h+20.0*L);return min(g,f)
@functools.lru_cache(maxsize=32768)
def _pmul_tree_prefix(na,nb,L,b_min,l_min):
 if L<l_min:return 0.0,0.0
 ms,mr=_pmul_tree_prefix(na,nb,L-1,b_min,l_min);a=b_min if(L==l_min and b_min>1)else(1 if L==l_min else 64*(L-1)+1);v=_pmul_single_L(na,nb,L);r=v/float(a-1);return(v if v>ms else ms),(r if r>mr else mr)
@functools.lru_cache(maxsize=16384)
def _pmul_tree_cap_by_L(na,nb,L_full,b_min,l_min):
 a=64*L_full-1
 if b_min-1>a:return _pmul_single_L(na,nb,L_full)
 ms,mr=_pmul_tree_prefix(na,nb,L_full,b_min,l_min);sv=a*mr;return ms if ms>sv else sv
@functools.lru_cache(maxsize=16384)
def ptree_build_ir(d,L_full,b_min,l_min):
 if d<=1:return 0.0
 h=d//2;return(ptree_build_ir(h,L_full,b_min,l_min)+ptree_build_ir(d-h,L_full,b_min,l_min)+_pmul_tree_cap_by_L(h+1,d-h+1,L_full,b_min,l_min))
@functools.lru_cache(maxsize=16384)
def ptree_mid_desc_ir(d,L_full,b_min,l_min):
 if d<=1:return 0.0
 h=d//2;r=d-h;return(_pmul_tree_cap_by_L(d,r+1,L_full,b_min,l_min)+_pmul_tree_cap_by_L(d,h+1,L_full,b_min,l_min)+ptree_mid_desc_ir(h,L_full,b_min,l_min)+ptree_mid_desc_ir(r,L_full,b_min,l_min))
_PHI_HALF={30:4,210:24,2310:240,30030:2880,510510:46080}
@functools.lru_cache(maxsize=16384)
def _ntt3_block_terms(d,L_full,b_min,l_min):a=ptree_build_ir(d,L_full,b_min,l_min);b=ptree_mid_desc_ir(d,L_full,b_min,l_min);c=_pmul_tree_cap_by_L(d+1,d+1,L_full,b_min,l_min);return a,a+b+4.0*c
@functools.lru_cache(maxsize=1024)
def _stage2_ntt3_ir_g(b1_bl,G,wheel,L_full,omega_max,l2_max,g_max,b_min,l_min):
 l=ECM.MONT5*(l2_max/25.0);J=_PHI_HALF.get(wheel)
 if J is None:
  n=wheel
  for q in(2,3,5,7,11,13,17):
   if wheel%q==0:n=n//q*(q-1)
  J=n//2
 p=ceil(log2(max(2,J+G)));i=(6.0*(wheel//2+G)+3.0*(J+G))*l+(2.0+2.0*p*omega_max)*g_max;d=J if J<G else G;e=ceil((G if G>J else J)/float(d));o,k=_ntt3_block_terms(d,L_full,b_min,l_min);c=1.15*(o+e*(k+d*(2.0*l+4.0*L_full)));f=ceil(log2(max(2,d)));h=ceil(log2(max(2,J)));j=(e+2*f*omega_max)*g_max;g=max(1,omega_max//2);m=G*wheel+wheel//2;b=(11.0*m.bit_length()+22.0*b1_bl)*l+3.0*g_max+20.0*math.isqrt(m);a=2.0*J*l+2.0*h*omega_max*g_max+g*b;return i+c+j+a,J,G,f
def stage2_ntt3_ir_exact(b1,b2,wheel,nb,b_min,l_min):b,d=ECM.tree_branch_caps(nb,b_min,l_min);c=max(l_min,ceil(nb/64.0));a=nb//max(1,b_min//2);return _stage2_ntt3_ir_g(b1.bit_length(),ceil(b2/wheel)+1,wheel,c,a,b,d,b_min,l_min)
def stage2_only_iv_lo(r_lo,r_hi,b1,b2):
 a=min(int(b2),int(2.0**(r_lo-ECM._LOG2_TORSION)))
 if a<=b1:return 0.0
 return max(0.0,ECM.semismooth_lo(r_hi,b1,a)-ECM.semismooth_lo(r_hi,b1,b1))
@functools.lru_cache(maxsize=512)
def _det_strip_p26_ir(nb,b_min,l_min):c,d=ECM.tree_branch_caps(nb,b_min,l_min);e=ECM.MONT5*(c/25.0);a=nb//max(1,b_min//2);b=ceil(9.7e7/max(1,nb));return(2.0*b+46.0*a)*e+(ceil(b/64.0)+46.0*a)*d
@functools.lru_cache(maxsize=64)
def _pre_rung_min_p_base(r_lo,r_hi,b1,b2):
 e=1.0-1.0/b1;y=math.sqrt(b1);m=2.0/(y*math.log(y));l=log2(b1);dr=0.05;k=max(1,int(ceil((r_hi-r_lo)/dr)));c=float("inf")
 for i in range(k):
  a=r_lo+i*dr;b=min(r_hi,a+dr);s2=stage2_only_iv_lo(a,b,b1,b2);h=(a-ECM._LOG2_TORSION)/l;j=(b-ECM._LOG2_TORSION)/l;d=ECM.D.rho_hi(max(h-2.0,1.0))/max(ECM.D.rho_lo(j),1e-300);f=max(0.0,1.0-d*m);g=s2*f*e
  if g<c:c=g
 return c
@functools.lru_cache(maxsize=512)
def _pre_rung_exact(r_lo,r_hi,b1,b2,wheel,nb,success_rung,b_min,l_min):
 n,i=ECM.tree_branch_caps(nb,b_min,l_min);r=ECM.MONT5*(n/25.0);a=nb//max(1,b_min//2);m=max(1,a//2);p=ceil(b2/wheel)+1;q=p*wheel+wheel//2;assert wheel<=b1 and q<b1*b1;f=min(1.0,max(0,a-1)*(1.0/b1+4.0/(2.0**(0.5*r_lo))));assert f<1.0;h=_pre_rung_min_p_base(r_lo,r_hi,b1,b2)*(1.0-f);assert h>1e-12;e=ceil(log1p(-float(success_rung))/log1p(-h));k=ECM.pi_pp_upper(b1);d=1.1*ceil(1.5*b1)*11;g=(d+ECM.STEPPER_MULS)*r+(ECM.STEPPER_GCDS+k)*i;c=(11.0*q.bit_length()+22.0*b1.bit_length())*r+3.0*i+20.0*math.isqrt(q);s,_,_,J,G=ECM.stage_ops(b1,b2,wheel);o=ceil(log2(max(2,J)));j=(s+ECM.STEPPER_MULS+1.1*J*G)*r+(ECM.STEPPER_GCDS+k+G+2*o*a)*i+m*c;l,_,_,_=stage2_ntt3_ir_exact(b1,b2,wheel,nb,b_min,l_min);b=min(j,g+l);return e*b,dict(r_lo=r_lo,r_hi=r_hi,B1=b1,B2=b2,wheel=wheel,curves=e,p1=h,instructions=e*b)
@functools.lru_cache(maxsize=256)
def _b1_static_tbl(L_full,omega_max,l2_max,g_max,r_main_lo):
 e=ECM.MONT5*(l2_max/25.0);f=g_max;a=4.0/(2.0**(0.5*r_main_lo));d={}
 for b1 in ECM._B1_FINE:
  c=min(1.0,max(0,omega_max-1)*(1.0/b1+a))
  if c>=1.0:continue
  b=ECM.pi_pp_upper(b1);s1=(1.1*ceil(1.5*b1)*11+ECM.STEPPER_MULS)*e+(ECM.STEPPER_GCDS+b)*f;d[b1]=(1.0-c,b,s1)
 return d
_WHEELS_REV=tuple(reversed(ECM.WHEELS))
@functools.lru_cache(maxsize=4096)
def _wh_rows_cached(b1,b2):
 m=b1.bit_length();l=b1*b1;c=[]
 for a in _WHEELS_REV:
  if a>b1:continue
  b=ceil(b2/a)+1;o=b*a+a//2
  if o>=l:continue
  n=_PHI_HALF[a];f=6.0*(a//2+b);e=11.0*o.bit_length()+22.0*m;h=20.0*math.isqrt(o);d=n if n<b else b;j=ceil((b if b>n else n)/float(d));p=ceil(log2(max(2,n+b)));k=ceil(log2(max(2,d)));i=ceil(log2(max(2,n)));g=ECM.stage_ops(b1,b2,a)[0];c.append((a,n,b,f,e,h,d,j,p,k,i,g))
 return tuple(c)
@functools.lru_cache(maxsize=64)
def _b1_order(fbits):
 _b1_tgt=2.0**(0.155*fbits+5.5);return tuple(sorted(ECM._B1_FINE,key=lambda b:abs(log2(b/_b1_tgt))))
@functools.lru_cache(maxsize=4096)
def _b1_ss_info(fbits,b1,b2_cap_main):
 a=min(b1*3000,b2_cap_main)
 if a<=b1:return None
 pc=ECM._power_correction_b1(fbits,b1)
 if pc<=0.0:return None
 e=ECM.semismooth_lo;d=e(fbits,b1,b1);c=1.0-1.0/b1;b=max(0.0,e(fbits,b1,a)-d)*pc*c
 return(b,d,pc,c)if b>1e-12 else None
@functools.lru_cache(maxsize=1024)
def _best_main_rung_core(fbits,L_full,omega_max,l2_max,g_max,success_rung,b_min,l_min,r_main_lo):
 P=ECM.MONT5*(l2_max/25.0);Z=g_max;E=max(1,omega_max//2);R=log1p(-float(success_rung));Q=None;a=float("inf");S=_b1_static_tbl(L_full,omega_max,l2_max,g_max,r_main_lo);f=int(2.0**(r_main_lo-ECM._LOG2_TORSION));Y=_b1_ss_info;X=_wh_rows_cached;aa=ECM.semismooth_lo;I=_ntt3_block_terms;T=ECM.STEPPER_MULS;U=ECM.STEPPER_GCDS;g3=3.0*g_max;l4=4.0*L_full;m2=2.0*P
 for b1 in _b1_order(fbits):
  B=S.get(b1)
  if B is None:continue
  s,C,e=B
  if e>=a:continue
  bi=Y(fbits,b1,f)
  if bi is None:continue
  x,J,pc,G=bi;D=x*s
  if D<=1e-12:continue
  u=ceil(R/log1p(-D))
  if u*e>=a:continue
  b=0;L=pc*G*s;F=min(b1*3000,f)
  for K in(100,50,200,300,500,30,75,1000,1500,3000,20,10,5):
   b2=b1*K
   if b2>f or b2<=b:continue
   o=X(b1,b2)
   if not o:continue
   w=a/u;O=[]
   for A,N,g,m,h,v,d,t,W,z,n,y in o:
    q=E*(h*P+g3+v);j=e+q
    if j>=w:continue
    k=1e30
    if j+1.1*N*g*P<w:
     k0=(y+T+1.1*N*g)*P+(U+C+g+2*n*omega_max)*Z+q
     if k0<w:k=k0
    r=1e30;M=False
    if g>=4:
     p=(m+3.0*(N+g))*P+(2.0+2.0*W*omega_max)*g_max+(t+2*z*omega_max)*g_max+m2*N+2.0*n*omega_max*g_max;r=j+p
     if r+1.15*t*d*(m2+l4)<w:M=True
    if k<w or M:O.append((A,N,g,d,t,z,n,k,r,M))
   if not O:continue
   p1=D if b2==F else max(0.0,aa(fbits,b1,b2)-J)*L
   if p1<=1e-12:
    if b2>b:b=b2
    continue
   i=ceil(R/log1p(-p1))
   if i*e>=a:
    if b2>b:b=b2
    continue
   c=a/i
   for A,N,g,d,t,z,n,k,r,M in O:
    if k<c:c=k;a=i*k;Q=("bsgs",b1,b2,A,i,p1,C,N,g,n,k,a)
    if M and r<c:
     V,H=I(d,L_full,b_min,l_min);l=r+1.15*(V+t*(H+d*(m2+l4)))
     if l<c:c=l;a=i*l;Q=("ntt3_bls",b1,b2,A,i,p1,C,N,g,z,l,a)
 return Q
@functools.lru_cache(maxsize=2048)
def schedule_rung_ntt3_exact(fbits,nbits,success_rung=0.999,b_min=ECM.B_MIN_DEFAULT,l_min=ECM.L_MIN_DEFAULT):
 nb=int(ceil(nbits));i,m=ECM.tree_branch_caps(nb,b_min,l_min);q=max(l_min,ceil(nb/64.0));a=nb//max(1,b_min//2);l,_=ECM.mulmod_instr(nb,l_min)
 if b_min>=96:f=2.0*a*(2.0*ECM.MR_ROUNDS*nb)*l
 else:f=(2.0*ECM.MR_ROUNDS*(nb+a)+(8.0/3.0)*a*nb)*l
 e=2*a*ECM.NEWTON_PRECHECK_INSTR+f;d=[];g=0.0;b=0
 if b_min>=96:c=48.0
 else:
  g=_det_strip_p26_ir(nb,b_min,l_min)
  if fbits>48.0:c1,d1=_pre_rung_exact(26.0,48.0,8192,819200,2310,nb,success_rung,b_min,l_min);p=dict(d1,curve_range=(1,d1["curves"]));d=[p];b=d1["curves"];g+=c1;c=48.0
  elif fbits>26.0:c=26.0
  else:k=g+e;return dict(mode="det_p26_only",fbits=fbits,nbits=nb,success_rung=float(success_rung),b_min=b_min,l_min=l_min,l2_tree_max=i,gcd_tree_max=m,B1=8192,B2=819200,wheel=2310,curves=0,curve_offset=0,main_curve_range=(0,0),p1=1.0,pi_b1=0,J=0,G=0,h_tree=0,omega_max=a,r_main_lo=26.0,pre_rungs=[],per_curve_stepped=0.0,instructions=k,log2_instructions=log2(k),)
 u,b1,b2,r,n,p1,s,J,G,o,t,j=_best_main_rung_core(fbits,q,a,i,m,success_rung,b_min,l_min,c);h=j+e+g;return dict(mode=u,fbits=fbits,nbits=nb,success_rung=float(success_rung),b_min=b_min,l_min=l_min,l2_tree_max=i,gcd_tree_max=m,B1=b1,B2=b2,wheel=r,curves=n,curve_offset=b,main_curve_range=(b+1,b+n),p1=p1,pi_b1=s,J=J,G=G,h_tree=o,omega_max=a,r_main_lo=c,pre_rungs=d,per_curve_stepped=t,instructions=h,log2_instructions=log2(h),)
def _shoup_ntt(arr,w_root,p,inv=False):
 n=len(arr);p2=2*p;M64=(1<<64)-1;wb=pow(w_root,-1,p)if inv else w_root;b=n.bit_length()-1;assert(1<<b)==n;rb=[0]*n;s=b-1
 for i in range(1,n):rb[i]=(rb[i>>1]>>1)|((i&1)<<s)
 a=[arr[rb[i]]%p for i in range(n)];m=1
 while m<n:
  st=m;m<<=1;ws=pow(wb,n//m,p);w1=1;tw=[]
  for _ in range(st):tw.append((w1,(w1<<64)//p));w1=(w1*ws)%p
  for k0 in range(0,n,m):
   k1=k0+st;u=a[k0];v=a[k1];y0=u+v;y1=u+p2-v;a[k0]=y0-p2 if y0>=p2 else y0;a[k1]=y1-p2 if y1>=p2 else y1
  for j in range(1,st):
   w1,d=tw[j]
   for k0 in range(j,n,m):k1=k0+st;u=a[k0];c=a[k1];v=c*w1-((c*d)>>64)*p;assert 0<=v<p2;y0=u+v;y1=u+p2-v;a[k0]=y0-p2 if y0>=p2 else y0;a[k1]=y1-p2 if y1>=p2 else y1
 if inv:e=pow(n,-1,p);return[(x*e)%p for x in a]
 return[x%p for x in a]
def kronecker_ntt3_pmul_modN(A,B,N):
 na,nb=len(A),len(B)
 if na==0 or nb==0:return[]
 m=max(na,nb);h=N.bit_length();S=ceil((2*h+max(1,ceil(log2(m+2))))/64.0);u=(1<<64)-1;d=[0]*(na*S)
 for i,c in enumerate(A):
  v=c%N;p=i*S
  for l in range(S):d[p+l]=v&u;v>>=64
 b=[0]*(nb*S)
 for i,c in enumerate(B):
  v=c%N;p=i*S
  for l in range(S):b[p+l]=v&u;v>>=64
 a=(na+nb-1)*S+S;e=1<<ceil(log2(max(4,a)));o=d+[0]*(e-len(d));n=b+[0]*(e-len(b));p1,p2,p3=NTT3_PRIMES;assert e*((1<<64)-1)**2<NTT3_PROD;j=pow(p1,-1,p2);g=pow((p1*p2)%p3,-1,p3);rs=[]
 for z in NTT3_PRIMES:
  q=2
  while pow(q,(z-1)//2,z)==1 or pow(q,(z-1)//3,z)==1:q+=1
  s=pow(q,(z-1)//e,z);fa=_shoup_ntt(o,s,z,False);fb=_shoup_ntt(n,s,z,False);fc=[(fa[i]*fb[i])%z for i in range(e)];rs.append(_shoup_ntt(fc,s,z,True))
 r=[0]*a;f=0
 for i in range(a):r1,r2,r3=rs[0][i],rs[1][i],rs[2][i];k2=((r2-r1)%p2*j)%p2;w=r1+k2*p1;k3=((r3-w%p3)%p3*g)%p3;x=w+k3*p1*p2+f;r[i]=x&u;f=x>>64
 assert f==0;y=[]
 for k in range(na+nb-1):
  t=0;p=k*S
  for l in range(S-1,-1,-1):t=(t<<64)|r[p+l]
  y.append(t%N)
 return y
def _pmul_mod(A,B,N):
 c=[0]*(len(A)+len(B)-1)
 for i,a in enumerate(A):
  if a:
   for j,b in enumerate(B):c[i+j]+=a*b
 return[x%N for x in c]
def _poly_inv_mod_xk(H,k,N):
 assert H[0]%N==1;I=[1];m=1
 while m<k:m2=min(2*m,k);HI=_pmul_mod(H[:m2],I,N)[:m2];a=[(-x)%N for x in HI];a[0]=(2-HI[0])%N;I=_pmul_mod(I,a,N)[:m2];m=m2
 return I
def bls_multipoint_eval_modN(F_poly,xs,N):
 d=len(xs);assert len(F_poly)<=d
 def build_tree(pts):
  if len(pts)==1:return([-pts[0]%N,1],None,None,1)
  mid=len(pts)//2;L=build_tree(pts[:mid]);R=build_tree(pts[mid:]);return(_pmul_mod(L[0],R[0],N),L,R,len(pts))
 e=build_tree(xs);a=_poly_inv_mod_xk(e[0][::-1],d,N);c=list(F_poly)+[0]*(d-len(F_poly));b=_pmul_mod(c[::-1],a,N)[:d]
 def descend(M_cur,node):
  _,L,R,sz=node
  if L is None:return[M_cur[0]%N]
  sz_L,sz_R=L[3],R[3];M_L=_pmul_mod(M_cur,R[0][::-1],N)[sz_R:sz];M_R=_pmul_mod(M_cur,L[0][::-1],N)[sz_L:sz];return descend(M_L,L)+descend(M_R,R)
 return descend(b,e)
def verify_ntt3_stage2_ecm():
 aX=random.Random(20261143);N=(aX.randrange(1<<1295,1<<1296)|1)*(aX.randrange(1<<1294,1<<1295)|1);assert N.bit_length()>=2589;A=[aX.randrange(N)for _ in range(8)];B=[aX.randrange(N)for _ in range(8)];assert kronecker_ntt3_pmul_modN(A,B,N)==_pmul_mod(A,B,N);aQ=[aX.randrange(N)for _ in range(8)];aE=[aX.randrange(N)for _ in range(8)];t=[1]
 for b in aQ:t=_pmul_mod(t,[-b%N,1],N)
 s=[1]
 for g in aE:s=_pmul_mod(s,[-g%N,1],N)
 ap=[(t[i]-s[i])%N for i in range(8)];aG=bls_multipoint_eval_modN(ap,aE,N)
 for g,v in zip(aE,aG):
  aD=1
  for b in aQ:aD=(aD*(g-b))%N
  assert v==aD
 Nw=50023*1000000007;aT,aJ=ECM.suyama_to_mont_mod(9,Nw);assert aT=="ok";az,Xw,Zw=aJ
 for pp in ECM.primes_upto(210):
  pk=pp
  while pk<=210:Xw,Zw=ECM._xmul_mont(pp,Xw,Zw,az,Nw);pk*=pp
 assert math.gcd(Zw,Nw)==1;p=[r for r in range(1,105)if math.gcd(r,210)==1];assert len(p)==24;L=[]
 for r in p:rx,rz=ECM._xmul_mont(r,Xw,Zw,az,Nw);L.append((rx*pow(rz,-1,Nw))%Nw)
 z=[]
 for gi in range(1,25):rx,rz=ECM._xmul_mont(gi*210,Xw,Zw,az,Nw);z.append((rx*pow(rz,-1,Nw))%Nw)
 a3=[1]
 for xb in L:a3=_pmul_mod(a3,[-xb%Nw,1],Nw)
 a1=[1]
 for xg in z:a1=_pmul_mod(a1,[-xg%Nw,1],Nw)
 M=bls_multipoint_eval_modN([(a3[i]-a1[i])%Nw for i in range(24)],z,Nw);y=1
 for ev in M:y=(y*ev)%Nw
 O=math.gcd(y,Nw);assert O==50023;aY=35;P=[1,2,3,4];K=[16,17,18,19];a4=[1]
 for bb in P:a4=_pmul_mod(a4,[-bb%aY,1],aY)
 a2=[1]
 for gg in K:a2=_pmul_mod(a2,[-gg%aY,1],aY)
 aO=bls_multipoint_eval_modN([(a4[i]-a2[i])%aY for i in range(4)],K,aY);assert aO[0]==0;aS=[(K[0]-bb)%aY for bb in P];aK=ECM._build_product_tree_mod(aS,aY);ai,T,_=ECM._split_product_tree(aK,aY);assert set(ai)=={5,7}and T<=2*2*2;pA,pB=50023,50033;N2=pA*pB;aZ=[aX.randrange(1,N2)for _ in range(24)];aL=pow(pA,-1,pB);a0=(aZ[0]+pA*(((aZ[5]-aZ[0])*aL)%pB))%N2;aB=[a0]+[aX.randrange(1,N2)for _ in range(23)];F2=[1]
 for bb in aZ:F2=_pmul_mod(F2,[-bb%N2,1],N2)
 G2=[1]
 for gg in aB:G2=_pmul_mod(G2,[-gg%N2,1],N2)
 aW=bls_multipoint_eval_modN([(F2[i]-G2[i])%N2 for i in range(24)],aB,N2);assert aW[0]==0;t2=[(a0-bb)%N2 for bb in aZ];aV=ECM._build_product_tree_mod(t2,N2);aN,ah,_=ECM._split_product_tree(aV,N2);assert set(aN)=={pA,pB}and ah<=2*5*2;ax=1061*1409;aa,S=ECM.ew_to_mont_mod(ECM.ew_g0_mod(ax),1,ax);assert aa=="ok";q,aw,av=S
 for pp in(2,3,5,7,11,13):
  pk=pp
  while pk<=16:aw,av=ECM._xmul_mont(pp,aw,av,q,ax);pk*=pp
 ag,ae=ECM._xmul_mont(30,aw,av,q,ax);am,ak=ECM._xmul_mont(13,aw,av,q,ax);assert(ag*ak-am*ae)%ax==0;_,X=ECM._xmul_mont(17,aw,av,q,ax);assert math.gcd(X,ax)==1061;ar=643*757;Z,R=ECM.ew_to_mont_mod(ECM.ew_g0_mod(ar),1,ar);assert Z=="ok";j,au,at=R
 for pp in ECM.primes_upto(30):
  pk=pp
  while pk<=30:au,at=ECM._xmul_mont(pp,au,at,j,ar);pk*=pp
 assert math.gcd(at,ar)==1;af,ad=ECM._xmul_mont(300,au,at,j,ar);al,aj=ECM._xmul_mont(1,au,at,j,ar);assert(af*aj-al*ad)%ar==0;_,W=ECM._xmul_mont(299,au,at,j,ar);_,V=ECM._xmul_mont(301,au,at,j,ar);assert math.gcd(W,ar)==1 and math.gcd(V,ar)==ar;_,Y=ECM._xmul_mont(7,au,at,j,ar);assert math.gcd(Y,ar)==757
 for na,nb,D,Q in((65,65,41,32),(241,241,12,96),(2881,2881,41,32)):
  aP=_pmul_tree_cap_by_L(na,nb,D,Q,2);assert aP>=_pmul_single_L(na,nb,D);ao=64*D-1
  for F in(2,3,5,10):
   J=ao//F
   if J+1>=Q:U=max(2,ceil((J+1)/64.0));assert aP>=F*_pmul_single_L(na,nb,U)-1e-6
 e=46080;I=ceil((2*2600+ceil(log2(e+2)))/64.0);c=1<<ceil(log2((2*e+2)*I));assert c<=(1<<49)and c*((1<<64)-1)**2<NTT3_PROD;o=9*c*8+4*e*ceil(log2(e))*41*8;E=o/float(1<<30);assert E<=1.60 and o<(1<<64)
 def _is_prime_small(n):
  if n<2 or n%2==0:return n==2
  return all(n%d!=0 for d in range(3,math.isqrt(n)+1,2))
 p28=[];f=(1<<27)+1
 while len(p28)<16:
  if pow(2,f-1,f)==1 and pow(3,f-1,f)==1 and _is_prime_small(f):p28.append(f)
  f+=2
 aC=12;an=ECM.primes_upto(256);u=k=a=0
 for aq in p28:
  G=False
  for _ in range(aC):
   aU=aX.randrange(6,aq-1);aH,ab=ECM.suyama_to_mont_mod(aU,aq)
   if aH!="ok":continue
   u+=1;H,Xt,Zt=ab
   for qp in an:
    pk=qp
    while pk<=256:Xt,Zt=ECM._xmul_mont(qp,Xt,Zt,H,aq);pk*=qp
   if Zt%aq==0:continue
   C={}
   for bi in p:
    bx,bz=ECM._xmul_mont(bi,Xt,Zt,H,aq)
    if bz%aq!=0:C[(bx*pow(bz,-1,aq))%aq]=bi
   m=False
   for gi in range(1,22):
    gx,gz=ECM._xmul_mont(gi*210,Xt,Zt,H,aq)
    if gz%aq==0:continue
    xg=(gx*pow(gz,-1,aq))%aq
    if xg in C:
     bi=C[xg]
     for x in(gi*210-bi,gi*210+bi):
      if 256<x<=4200 and _is_prime_small(x):
       _,zq=ECM._xmul_mont(x,Xt,Zt,H,aq)
       if zq%aq==0:m=True;break
     if m:break
   if m:k+=1;G=True
  if not G:a+=1
 h=max(0.0,ECM.semismooth_lo(28.0,256,4200)-ECM.semismooth_lo(28.0,256,256))*ECM._power_correction_b1(28.0,256)*(1.0-1.0/256.0);l=(1.0-h)**aC;assert u>=188 and k/float(u)>=h>0.001;assert a/float(len(p28))<=l;w=1099511627791;aI,ac=ECM.suyama_to_mont_mod(11,w);assert aI=="ok";aR,aF,aA=ac
 for qp in ECM.primes_upto(1024):
  pk=qp
  while pk<=1024:aF,aA=ECM._xmul_mont(qp,aF,aA,aR,w);pk*=qp
 assert aA%w!=0 and ECM._xmul_mont(12743,aF,aA,aR,w)[1]%w==0
 for aM,ay in((69.05,2590),(189.66,2095)):sc=schedule_rung_ntt3_exact(aM,ay,0.999,32,2);assert len(sc["pre_rungs"])==1 and sc["pre_rungs"][0]["curve_range"][1]==sc["curve_offset"];assert sc["main_curve_range"][0]==sc["curve_offset"]+1;assert(ay//26)*(1.0-0.999)<(ay/16.0)*(1.0-0.999)
 return dict(ok=True,nbits_checked=N.bit_length(),kronecker_ntt3_errs=0,bls_eval_errs=0,live_stage2_bls_factor=O,zero_leaf_baby_fallback_ok=True,superadditive_cap_ok=True,joint_cascade_disjoint_ok=True,iid_rand_k256_stepper_muls=ECM.STEPPER_MULS,live_strictly_s2_hits=f"{k}/{u}",live_strictly_s2_rate=round(k/float(u),4),live_strictly_s2_model=round(h,4),live_multicurve_miss_12=f"{a}/{len(p28)}",live_multicurve_model_miss_12=round(l,4),max_ntt3_len_log2=int(round(log2(c))),worst_ram_gib=ceil(E*1000.0)/1000.0,)
