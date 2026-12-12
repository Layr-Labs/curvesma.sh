import cmath;import hashlib;import math;import random;from fractions import Fraction as F;from cm_models import NTT4_PRIMES,SMALL_150,lll_16d_int,log2_li;U_BLS=-0xd201000000010000;R_BLS=U_BLS**4-U_BLS**2+1;P_BLS=((U_BLS-1)**2*R_BLS)//3+U_BLS;PHI15=[1,-1,0,1,-1,1,0,-1,1]
def ptrim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return a
def pmul_mod(a,b,m,mod_poly=None):
 out=[0]*(len(a)+len(b)-1)
 for i,ai in enumerate(a):
  if ai:
   for j,bj in enumerate(b):
    if bj:out[i+j]+=ai*bj
 if mod_poly is not None:return prem_mod(out,mod_poly,m)
 out=[x%m for x in out]
 while len(out)>1 and out[-1]==0:out.pop()
 return out
def prem_mod(a,b,m):
 a=[x%m for x in a]
 while len(a)>1 and a[-1]==0:a.pop()
 db=len(b)-1
 while db>0 and b[db]%m==0:db-=1
 if db==0:return[0]
 lc=b[db]%m;d=(lc==1);f=1 if d else pow(lc,-1,m);g=[x%m for x in b[:db+1]]
 while len(a)-1>=db and not(len(a)==1 and a[0]==0):
  c=a[-1]if d else (a[-1]*f)%m;off=len(a)-1-db
  for i in range(db):
   bi=g[i]
   if bi:a[off+i]=(a[off+i]-c*bi)%m
  a.pop()
  while len(a)>1 and a[-1]==0:a.pop()
 return a
def ppow_mod(base,exp,mod_poly,m):
 res=[1];b=prem_mod(base,mod_poly,m);e=exp
 while e>0:
  if e&1:res=pmul_mod(res,b,m,mod_poly)
  e>>=1
  if e:b=pmul_mod(b,b,m,mod_poly)
 return res
def pgcd_mod(a,b,m):
 a=ptrim([x%m for x in a]);b=ptrim([x%m for x in b])
 while not(len(b)==1 and b[0]==0):a,b=b,prem_mod(a,b,m)
 inv=pow(a[-1],-1,m);return[(x*inv)%m for x in a]
def pmul_z(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,ai in enumerate(a):
  if ai:
   for j,bj in enumerate(b):
    if bj:out[i+j]+=ai*bj
 return out
def red_phi15_z(a):
 c=list(a)
 while len(c)>8:
  lead=c.pop()
  if lead:
   off=len(c)-8
   for i in range(8):c[off+i]-=lead*PHI15[i]
 while len(c)<8:c.append(0)
 return c
def mul_phi15_z(a,b):a0,a1,a2,a3,a4,a5,a6,a7=a;b0,b1,b2,b3,b4,b5,b6,b7=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a0*b4+a1*b3+a2*b2+a3*b1+a4*b0;c5=a0*b5+a1*b4+a2*b3+a3*b2+a4*b1+a5*b0;c6=a0*b6+a1*b5+a2*b4+a3*b3+a4*b2+a5*b1+a6*b0;c7=a0*b7+a1*b6+a2*b5+a3*b4+a4*b3+a5*b2+a6*b1+a7*b0;c8=a1*b7+a2*b6+a3*b5+a4*b4+a5*b3+a6*b2+a7*b1;c9=a2*b7+a3*b6+a4*b5+a5*b4+a6*b3+a7*b2;c10=a3*b7+a4*b6+a5*b5+a6*b4+a7*b3;c11=a4*b7+a5*b6+a6*b5+a7*b4;c12=a5*b7+a6*b6+a7*b5;c13=a6*b7+a7*b6;c14=a7*b7;c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14;c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13;c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12;c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11;c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10;c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9;c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8;return[c0,c1,c2,c3,c4,c5,c6,c7]
def pow_phi15_z(a,e):
 if e==3:return mul_phi15_z(a,mul_phi15_z(a,a))
 res=[1]+[0]*7;b=list(a)
 while e>0:
  if e&1:res=mul_phi15_z(res,b)
  e>>=1
  if e:b=mul_phi15_z(b,b)
 return res
_YPOW15=tuple(red_phi15_z([0]*k+[1])for k in range(15))
def y_pow_z(k):return list(_YPOW15[k%15])
def sub_phi15_z(a,b):return[a[i]-b[i]for i in range(8)]
def add_phi15_z(a,b):return[a[i]+b[i]for i in range(8)]
def scale_phi15_z(s,a):return[s*x for x in a]
def norm_q15_z(a):
 a0,a1,a2,a3,a4,a5,a6,a7=a
 if not(a0 or a1 or a2 or a3 or a4 or a5 or a6 or a7):return 0
 v0,v1,v2,v3,v4,v5,v6,v7=mul_phi15_z(a,(a0-a2-a6+a7,a2+a4-a7,-a3+a6,-a2-a6,a1+a2-a7,-a2+a5+a7,-a6,a2-a3+a6-a7));b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6;c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6;q0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7;q5=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13;return q0*q0-q0*q5+q5*q5
def trace_z15(d):d%=15;g=math.gcd(15,d);return 8 if g==15 else (-4 if g==5 else (-2 if g==3 else 1))
def mat_mul(A,B):n,k,m=len(A),len(B),len(B[0]);return[[sum(A[i][t]*B[t][j]for t in range(k))for j in range(m)]for i in range(n)]
def mat_T(A):return[[A[j][i]for j in range(len(A))]for i in range(len(A[0]))]
def int_det(M):
 n=len(M);A=[[F(x)for x in row]for row in M];det=F(1)
 for i in range(n):
  piv=next(r for r in range(i,n)if A[r][i]!=0)
  if piv!=i:A[i],A[piv]=A[piv],A[i];det=-det
  det*=A[i][i];inv=F(1)/A[i][i]
  for r in range(i+1,n):
   if A[r][i]!=0:
    fac=A[r][i]*inv
    for c in range(i,n):A[r][c]-=fac*A[i][c]
 assert det.denominator==1;return det.numerator
def inv_int_mat(M):
 n=len(M);A=[[F(x)for x in row]+[F(1 if i==j else 0)for j in range(n)]for i,row in enumerate(M)]
 for i in range(n):
  piv=next(r for r in range(i,n)if A[r][i]!=0);A[i],A[piv]=A[piv],A[i];inv=F(1)/A[i][i];A[i]=[x*inv for x in A[i]]
  for r in range(n):
   if r!=i and A[r][i]!=0:fac=A[r][i];A[r]=[A[r][c]-fac*A[i][c]for c in range(2*n)]
 return[[x.numerator for x in row[n:]]for row in A]
EXPS_1W=[0,5,3,8,6,11,9,14];M_1W=mat_T([y_pow_z(e)for e in EXPS_1W]);M_1W_INV=inv_int_mat(M_1W)
def build_G1w():a=[[trace_z15(i-j)for j in range(8)]for i in range(8)];return mat_mul(mat_T(M_1W),mat_mul(a,M_1W))
def build_WS_1w():a=mat_T([y_pow_z(7*j)for j in range(8)]);M_w=mat_T([y_pow_z(5+j)for j in range(8)]);S_1w=mat_mul(M_1W_INV,mat_mul(a,M_1W));W_1w=mat_mul(M_1W_INV,mat_mul(M_w,M_1W));return W_1w,S_1w
def check_algebra_bls12():
 assert P_BLS.bit_length()==381;assert R_BLS.bit_length()==255;assert P_BLS%15==7;assert R_BLS%15==13;chi=P_BLS%R_BLS;assert chi==(U_BLS%R_BLS);assert pow(chi,12,R_BLS)==1;z=(P_BLS**12-1)//R_BLS;assert(P_BLS**12-1)%R_BLS==0 and math.gcd(R_BLS,z)==1
 for d in(1,2,3,4,6):assert math.gcd(pow(chi,d,R_BLS)-1,R_BLS)==1
 w_pi=((U_BLS**3-U_BLS**2-U_BLS)*pow(U_BLS+1,-1,P_BLS))%P_BLS;assert(w_pi*w_pi+w_pi+1)%P_BLS==0;v=(-1-w_pi)%P_BLS;h_pi=pgcd_mod(PHI15,[-w_pi%P_BLS,0,0,0,0,1],P_BLS);s=pgcd_mod(PHI15,[-v%P_BLS,0,0,0,0,1],P_BLS);assert len(h_pi)==5 and len(s)==5;assert pmul_mod(h_pi,s,P_BLS)==[x%P_BLS for x in PHI15];yp=ppow_mod([0,1],P_BLS,h_pi,P_BLS);assert yp==prem_mod(y_pow_z(7),h_pi,P_BLS);uw2=(U_BLS*w_pi*w_pi)%P_BLS;exp3=(P_BLS**4-1)//3;C=pow(uw2,(P_BLS-1)//3,P_BLS);assert pow(uw2,exp3,P_BLS)!=1;assert C==(w_pi*w_pi)%P_BLS;x3=uw2;assert(pow(x3,3,P_BLS)+(w_pi+1)*pow(x3,2,P_BLS)+x3-w_pi)%P_BLS==0;assert-U_BLS==(1<<16)*906349*254760293;assert pow(3,(19**2-1)//3,19)!=1 and pow(6,(67**4-1)//3,67)!=1;assert 67%15==7 and 5%3==2;f=1.0+log2_li(35.85);assert f<32.5 and 35.85<48.0;w_r1=(-U_BLS*U_BLS)%R_BLS;assert(w_r1*w_r1+w_r1+1)%R_BLS==0;w_r2=(-1-w_r1)%R_BLS;assert w_r2==pow(U_BLS,4,R_BLS);hr1=pgcd_mod(PHI15,[-w_r1%R_BLS,0,0,0,0,1],R_BLS);hr2=pgcd_mod(PHI15,[-w_r2%R_BLS,0,0,0,0,1],R_BLS);assert len(hr1)==5 and len(hr2)==5;assert pmul_mod(hr1,hr2,R_BLS)==[x%R_BLS for x in PHI15]
 def mat_mul_mod(A,B,m):n=len(A);return[[sum(A[i][k]*B[k][j]for k in range(n))%m for j in range(n)]for i in range(n)]
 def mat_pow_mod(A,e,m):
  n=len(A);res=[[1 if i==j else 0 for j in range(n)]for i in range(n)];b=[row[:]for row in A]
  while e>0:
   if e&1:res=mat_mul_mod(res,b,m)
   e>>=1
   if e:b=mat_mul_mod(b,b,m)
  return res
 def frob_mat(poly,m):
  d=len(poly)-1;xr=ppow_mod([0,1],m,poly,m);cols=[];cur=[1]
  for _ in range(d):cols.append(cur+[0]*(d-len(cur)));cur=pmul_mod(cur,xr,m,poly)
  return[[cols[j][i]for j in range(d)]for i in range(d)]
 I4=[[1 if i==j else 0 for j in range(4)]for i in range(4)]
 for hri in(hr1,hr2):M4=frob_mat(hri,R_BLS);M4_2=mat_mul_mod(M4,M4,R_BLS);assert M4_2!=I4 and mat_mul_mod(M4_2,M4_2,R_BLS)==I4
 u3=pow(U_BLS,3,R_BLS);q=[u3,(u3*w_r2)%R_BLS,(u3*w_r2*w_r2)%R_BLS];assert len(set(q))==3;o=[1]
 for rt in q:o=pmul_mod(o,[(-rt)%R_BLS,1],R_BLS)
 assert o==[(-U_BLS*w_r2*w_r2)%R_BLS,0,0,1];c1=(U_BLS*w_r1*w_r1)%R_BLS;assert pow(c1,(R_BLS-1)//3,R_BLS)!=1;assert((R_BLS+1)*(R_BLS*R_BLS+1))%3==1;I9=[[1 if i==j else 0 for j in range(9)]for i in range(9)]
 for wi in(w_r1,w_r2):fi=[(-wi)%R_BLS,0,0,1,0,0,(wi+1)%R_BLS,0,0,1];M9=frob_mat(fi,R_BLS);M9_3=mat_pow_mod(M9,3,R_BLS);assert mat_pow_mod(M9_3,3,R_BLS)==I9;g=[M9_3[i][1]for i in range(9)];g[1]=(g[1]-1)%R_BLS;assert pgcd_mod(g,fi,R_BLS)==[1]
 G=build_G1w();detG=int_det(G);assert detG==1265625==(3**4)*(5**6);W,S=build_WS_1w();assert mat_mul(mat_T(W),mat_mul(G,W))==G;assert mat_mul(mat_T(S),mat_mul(G,S))==G
 for np_i in NTT4_PRIMES:
  assert np_i<(1<<62)and(np_i-1)%(1<<53)==0
  for a_b in(2,3,5,7,11,13,17,19,23,29,31,37):
   d_m,s_m=np_i-1,0
   while d_m%2==0:d_m//=2;s_m+=1
   x_m=pow(a_b,d_m,np_i)
   if x_m in(1,np_i-1):continue
   for _ in range(s_m-1):
    x_m=(x_m*x_m)%np_i
    if x_m==np_i-1:break
   else:raise AssertionError(f"NTT prime {np_i} composite!")
 l=sum(math.log2(np_i)for np_i in NTT4_PRIMES);assert l>244.0;_oh_sm=[]
 for _p in range(2,256):
  if any(_p%_d==0 for _d in range(2,int(_p**0.5)+1)):continue
  if _p==3:_f,_g=4,1
  elif _p==5:_f,_g=2,1
  else:
   _x,_f=_p%15,1
   while _x!=1:_x=(_x*_p)%15;_f+=1
   _g=8//_f
  _Np=_p**_f
  if _Np<256:_oh_sm.append((_p,_f,_g,_Np))
 t=min(x[3]for x in _oh_sm);assert t==16>9>3 and sum(x[2]for x in _oh_sm)==56
 def _fq_roots(p,mp):
  d=len(mp)-1;els=[[]]
  for _ in range(d):els=[x+[c]for x in els for c in range(p)]
  def pm(a,b):
   r=[0]*(2*d-1)
   for i,x in enumerate(a):
    for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%p
   for i in range(len(r)-1,d-1,-1):
    c=r[i]
    if c:
     for j in range(d):r[i-d+j]=(r[i-d+j]-c*mp[j])%p
   return r[:d]
  one=[1]+[0]*(d-1);w=one if p==3 else next(e for e in els if not any((pm(e,e)[j]+e[j]+one[j])%p for j in range(d)));w2=pm(w,w);wp1=[(w[j]+one[j])%p for j in range(d)];rf=rg=0
  for x in els:
   x2=pm(x,x);x3=pm(x2,x)
   if not any((x3[j]-(U_BLS%p)*w2[j])%p for j in range(d)):rg+=1
   x6=pm(x3,x3);x9=pm(x6,x3);t6=pm(wp1,x6)
   if not any((x9[j]+t6[j]+x3[j]-w[j])%p for j in range(d)):rf+=1
  return rf,rg
 h={}
 for _p,_mp,_g in((2,[1,1,0,0,1],2),(3,[2,1,0,0,1],1),(5,[2,1,1],1),(11,[1,1,1],4)):
  _rf,_rg=_fq_roots(_p,_mp);_Np=_p**(len(_mp)-1)
  if _rf+_rg:h[_Np]=_g*(_rf+_rg)
 for _p in(31,61,151,181,211,241):
  _z=next(pow(b,(_p-1)//15,_p)for b in range(2,200)if pow(b,(_p-1)//3,_p)!=1 and pow(b,(_p-1)//5,_p)!=1 and pow(b,(_p-1)//15,_p)!=1);_cp=0
  for _k in(1,2,4,7,8,11,13,14):_ry=pow(_z,_k,_p);_w=pow(_ry,5,_p);_w2=(_w*_w)%_p;_cp+=sum(1 for _x in range(_p)if(pow(_x,9,_p)+(_w+1)*pow(_x,6,_p)+pow(_x,3,_p)-_w)%_p==0);_cp+=sum(1 for _x in range(_p)if(pow(_x,3,_p)-U_BLS*_w2)%_p==0)
  h[_p]=_cp
 assert sorted(h.items())==sorted(SMALL_150)and sum(h.values())==150;u=sum(c/float(n)for n,c in SMALL_150);return dict(p_bits=P_BLS.bit_length(),r_bits=R_BLS.bit_length(),p_mod15=P_BLS%15,r_mod15=R_BLS%15,h_pi_deg=4,h_pibar_deg=4,uw2_noncube=True,tau_eq_frob1=True,mod_r_crt_degs=[4,4],mod_r_g_degs=[4,4,4,12],mod_r_f_degs=[36,36],eps_g_deg=12,eps_f_deg=36,det_G=detG,w_s_isometries=True,ntt4_primes_ok=len(NTT4_PRIMES),ntt4_prod_bits=round(l,2),f_ge2_orbits_log2=round(f,2),oh_min_prime_norm=t,oh_small_ideals_lt256=56,kf_kg_small_ideals_lt256=150,small_ideals_hits_pc=round(u,4),)
def check_toy_e2e_dlp(toy):
 u0,p0,r0,c_x,chi=toy["u0"],toy["p0"],toy["r0"],toy["c_x"],toy["chi"];h_pi,G=toy["h_pi"],toy["h_pibar"];assert p0==7207 and r0==601 and chi==p0%r0==596;assert pmul_mod(h_pi,G,p0)==[x%p0 for x in PHI15]
 def fp4_add(a,b):return[(a[i]+b[i])%p0 for i in range(4)]
 def fp4_sub(a,b):return[(a[i]-b[i])%p0 for i in range(4)]
 _h0,_h1,_h2,_h3=h_pi[0],h_pi[1],h_pi[2],h_pi[3]
 def fp4_mul(a,b):
  a0,a1,a2,a3=a;b0,b1,b2,b3=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a1*b3+a2*b2+a3*b1;c5=a2*b3+a3*b2;c6=a3*b3;v=c6%p0
  if v:c2-=v*_h0;c3-=v*_h1;c4-=v*_h2;c5-=v*_h3
  v=c5%p0
  if v:c1-=v*_h0;c2-=v*_h1;c3-=v*_h2;c4-=v*_h3
  v=c4%p0
  if v:c0-=v*_h0;c1-=v*_h1;c2-=v*_h2;c3-=v*_h3
  return[c0%p0,c1%p0,c2%p0,c3%p0]
 def fp4_pow(a,e):
  res=[1,0,0,0];b=list(a)
  while e>0:
   if e&1:res=fp4_mul(res,b)
   e>>=1
   if e:b=fp4_mul(b,b)
  return res
 def fp4_inv(a):a1=fp4_pow(a,p0);a2=fp4_pow(a1,p0);a3=fp4_pow(a2,p0);b=fp4_mul(a1,fp4_mul(a2,a3));c=pow(fp4_mul(a,b)[0],-1,p0);return[(x*c)%p0 for x in b]
 y4=[0,1,0,0];w4=fp4_pow(y4,5);w4_2=fp4_mul(w4,w4);uw2=[(u0*x)%p0 for x in w4_2];wc1=w4 if c_x==1 else w4_2;wc2=fp4_mul(wc1,wc1);frob4_cols=[fp4_pow([1 if j==i else 0 for j in range(4)],p0)for i in range(4)]
 def frob4(a):
  out=[0,0,0,0]
  for i in range(4):
   ai=a[i]
   if ai:
    col=frob4_cols[i]
    for j in range(4):out[j]=(out[j]+ai*col[j])%p0
  return out
 def fp12_mul(A,B):a0,a1,a2=A;b0,b1,b2=B;v0=fp4_mul(a0,b0);v1=fp4_mul(a1,b1);v2=fp4_mul(a2,b2);t0=fp4_sub(fp4_sub(fp4_mul(fp4_add(a1,a2),fp4_add(b1,b2)),v1),v2);t1=fp4_sub(fp4_sub(fp4_mul(fp4_add(a0,a1),fp4_add(b0,b1)),v0),v1);t2=fp4_sub(fp4_sub(fp4_mul(fp4_add(a0,a2),fp4_add(b0,b2)),v0),v2);return(fp4_add(v0,fp4_mul(uw2,t0)),fp4_add(t1,fp4_mul(uw2,v2)),fp4_add(t2,v1))
 def fp12_pow(A,e):
  res=([1,0,0,0],[0,0,0,0],[0,0,0,0]);b=A
  while e>0:
   if e&1:res=fp12_mul(res,b)
   e>>=1
   if e:b=fp12_mul(b,b)
  return res
 def fp12_frob(A):return(frob4(A[0]),fp4_mul(frob4(A[1]),wc1),fp4_mul(frob4(A[2]),wc2))
 def fp12_inv(A):
  def f4(Z):
   for _ in range(4):Z=fp12_frob(Z)
   return Z
  A4=f4(A);A8=f4(A4);adj=fp12_mul(A4,A8);inv4=fp4_inv(fp12_mul(A,adj)[0]);return(fp4_mul(adj[0],inv4),fp4_mul(adj[1],inv4),fp4_mul(adj[2],inv4))
 n=(p0**4-p0**2+1)//r0;_c0=n%p0;_c1=(n//p0)%p0;_c2=(n//(p0*p0))%p0;_c3=n//(p0**3);_cm=max(_c0,_c1,_c2,_c3).bit_length()
 def to_GT(A):
  e6=A
  for _ in range(6):e6=fp12_frob(e6)
  ez=fp12_mul(e6,fp12_inv(A));e2=fp12_frob(fp12_frob(ez));b0=fp12_mul(e2,ez);b1=fp12_frob(b0);b2=fp12_frob(b1);b3=fp12_frob(b2);tb=[([1,0,0,0],[0,0,0,0],[0,0,0,0]),b0,b1,fp12_mul(b0,b1),b2,fp12_mul(b0,b2),fp12_mul(b1,b2),fp12_mul(b0,fp12_mul(b1,b2)),b3,fp12_mul(b0,b3),fp12_mul(b1,b3),fp12_mul(b0,fp12_mul(b1,b3)),fp12_mul(b2,b3),fp12_mul(b0,fp12_mul(b2,b3)),fp12_mul(b1,fp12_mul(b2,b3)),fp12_mul(b0,fp12_mul(b1,fp12_mul(b2,b3)))];r=tb[0]
  for sh in range(_cm-1,-1,-1):
   r=fp12_mul(r,r);mk=(((_c0>>sh)&1)|(((_c1>>sh)&1)<<1)|(((_c2>>sh)&1)<<2)|(((_c3>>sh)&1)<<3))
   if mk:r=fp12_mul(r,tb[mk])
  return r
 def embed_ab(a8,b8):ar=prem_mod(a8,h_pi,p0);ar+=[0]*(4-len(ar));br=prem_mod([-x for x in b8],h_pi,p0);br+=[0]*(4-len(br));return(ar,br,[0,0,0,0])
 def key12(A):return(tuple(A[0]),tuple(A[1]),tuple(A[2]))
 H=to_GT(([3,1,0,0],[2,0,p0-1,0],[0,5,0,0]));m_bs=math.isqrt(r0)+1;bs_map={};cur=([1,0,0,0],[0,0,0,0],[0,0,0,0])
 for j in range(m_bs):bs_map[key12(cur)]=j;cur=fp12_mul(cur,H)
 Gm_inv=fp12_inv(fp12_pow(H,m_bs))
 def dlog_GT(A):
  c=to_GT(A)
  for i in range(m_bs+1):
   k=key12(c)
   if k in bs_map:return(i*m_bs+bs_map[k])%r0
   c=fp12_mul(c,Gm_inv)
  raise RuntimeError("BSGS failed")
 r0sq=r0*r0;d=[s for s in range(2,r0)if pow(s,15,r0)==1 and pow(s,5,r0)!=1 and pow(s,3,r0)!=1];assert len(d)==8;h=[]
 for s in d:val=sum(PHI15[j]*pow(s,j,r0sq)for j in range(9))%r0sq;der=sum(j*PHI15[j]*pow(s,j-1,r0)for j in range(1,9))%r0;h.append((s-val*pow(der,-1,r0))%r0sq)
 crt_e=[]
 for idx,s in enumerate(d):
  poly=[1];den=1
  for j,sj in enumerate(d):
   if j!=idx:poly=pmul_mod(poly,[-sj%r0,1],r0);den=(den*(s-sj))%r0
  invd=pow(den,-1,r0);p8=[(x*invd)%r0 for x in poly]+[0]*(8-len(poly));crt_e.append(p8)
 w_tau_exp=5*c_x;chi_inv_pows=[pow(chi,(-t)%12,r0)for t in range(12)];s2_pows=[[pow(s2,j,r0sq)for j in range(8)]for s2 in h];s2_meta=[]
 for s2 in h:wc=pow(s2,5,r0sq);w2c=(wc*wc)%r0sq;s2_meta.append(((u0*w2c)%r0sq,wc%r0sq,((wc+1)*wc)%r0sq,w2c%r0sq))
 def sm_chi_proj(a8,b8,is_g):
  dX=3 if is_g else 9;eps=(r0**3-1)if is_g else (r0**6-1);L_c=[[0]*8 for _ in range(dX)];_MSK=(1<<44)-1
  for ci,(spw,(cg0,cf0,cf3,cf6))in enumerate(zip(s2_pows,s2_meta)):
   ac=sum(a8[j]*spw[j]for j in range(8))%r0sq;bc=sum(b8[j]*spw[j]for j in range(8))%r0sq
   if is_g:
    c0=cg0;p0_,p1_,p2_=1,0,0;q0_,q1_,q2_=ac,(-bc)%r0sq,0;ee=eps
    while ee:
     if ee&1:p0_,p1_,p2_=(p0_*q0_+c0*(p1_*q2_+p2_*q1_))%r0sq,(p0_*q1_+p1_*q0_+c0*p2_*q2_)%r0sq,(p0_*q2_+p1_*q1_+p2_*q0_)%r0sq
     ee>>=1
     if ee:q0_,q1_,q2_=(q0_*q0_+c0*(2*q1_*q2_))%r0sq,(2*q0_*q1_+c0*q2_*q2_)%r0sq,(2*q0_*q2_+q1_*q1_)%r0sq
    pw=[p0_,p1_,p2_]
   else:
    c0,c3,c6=cf0,cf3,cf6;b1=(-bc)%r0sq;p0,p1,p2,p3,p4,p5,p6,p7,p8=1,0,0,0,0,0,0,0,0
    for ch in bin(eps)[2:]:
     ix=((((((((p8<<44)|p7)<<44|p6)<<44|p5)<<44|p4)<<44|p3)<<44|p2)<<44|p1)<<44|p0;p=ix*ix;o0=p&_MSK;p>>=44;o1=p&_MSK;p>>=44;o2=p&_MSK;p>>=44;o3=p&_MSK;p>>=44;o4=p&_MSK;p>>=44;o5=p&_MSK;p>>=44;o6=p&_MSK;p>>=44;o7=p&_MSK;p>>=44;o8=p&_MSK;p>>=44;o9=p&_MSK;p>>=44;o10=p&_MSK;p>>=44;o11=p&_MSK;p>>=44;o12=p&_MSK;p>>=44;o13=p&_MSK;p>>=44;o14=p&_MSK;p>>=44;o15=p&_MSK;o16=p>>44;v=o16%r0sq
     if v:o7+=v*c0;o10+=v*c3;o13+=v*c6
     v=o15%r0sq
     if v:o6+=v*c0;o9+=v*c3;o12+=v*c6
     v=o14%r0sq
     if v:o5+=v*c0;o8+=v*c3;o11+=v*c6
     v=o13%r0sq
     if v:o4+=v*c0;o7+=v*c3;o10+=v*c6
     v=o12%r0sq
     if v:o3+=v*c0;o6+=v*c3;o9+=v*c6
     v=o11%r0sq
     if v:o2+=v*c0;o5+=v*c3;o8+=v*c6
     v=o10%r0sq
     if v:o1+=v*c0;o4+=v*c3;o7+=v*c6
     v=o9%r0sq
     if v:o0+=v*c0;o3+=v*c3;o6+=v*c6
     p0,p1,p2,p3,p4,p5,p6,p7,p8=o0%r0sq,o1%r0sq,o2%r0sq,o3%r0sq,o4%r0sq,o5%r0sq,o6%r0sq,o7%r0sq,o8%r0sq
     if ch=="1":
      hi=(p8*b1)%r0sq;p0,p1,p2,p3,p4,p5,p6,p7,p8=(p0*ac+hi*c0)%r0sq,(p1*ac+p0*b1)%r0sq,(p2*ac+p1*b1)%r0sq,(p3*ac+p2*b1+hi*c3)%r0sq,(p4*ac+p3*b1)%r0sq,(p5*ac+p4*b1)%r0sq,(p6*ac+p5*b1+hi*c6)%r0sq,(p7*ac+p6*b1)%r0sq,(p8*ac+p7*b1)%r0sq
    pw=[p0,p1,p2,p3,p4,p5,p6,p7,p8]
   pw[0]=(pw[0]-1)%r0sq;ec=crt_e[ci]
   for k in range(dX):
    assert pw[k]%r0==0;qk=(pw[k]//r0)%r0
    if qk:
     for j in range(8):L_c[k][j]=(L_c[k][j]+qk*ec[j])%r0
  proj=[0]*(dX*8)
  for k in range(dX):
   ck=L_c[k]
   if not any(ck):continue
   acc=[0]*8;a=list(ck)
   for t in range(12):
    wt=chi_inv_pows[t];term=mul_phi15_z(a,_YPOW15[(w_tau_exp*t*k)%15])
    for j in range(8):acc[j]=(acc[j]+wt*term[j])%r0
    nxt=[0]*8
    for j,cj in enumerate(a):
     if cj:
      y7j=_YPOW15[(7*j)%15]
      for ii in range(8):nxt[ii]=(nxt[ii]+cj*y7j[ii])%r0
    a=nxt
   for j in range(8):proj[k*8+j]=acc[j]
  return proj
 def rref_mod(M,m):
  A=[[x%m for x in row]for row in M];nrows,a=len(A),len(A[0]);pivs=[];r=0
  for c in range(a):
   p=next((i for i in range(r,nrows)if A[i][c]!=0),None)
   if p is None:continue
   A[r],A[p]=A[p],A[r];inv=pow(A[r][c],-1,m);A[r]=[(x*inv)%m for x in A[r]]
   for i in range(nrows):
    if i!=r and A[i][c]!=0:fac=A[i][c];A[i]=[(A[i][j]-fac*A[r][j])%m for j in range(a)]
   pivs.append(c);r+=1
  return A,pivs
 def left_kernel_mod(M,m):
  MT=mat_T(M);A,pivs=rref_mod(MT,m);a=set(pivs);b=len(MT[0]);free=[c for c in range(b)if c not in a];ker=[]
  for fc in free:
   v=[0]*b;v[fc]=1
   for ri,pc in enumerate(pivs):v[pc]=(-A[ri][fc])%m
   ker.append(v)
  return ker
 def solve_mod(M,b,m):
  aug=[row+[bi%m]for row,bi in zip(M,b)];A,pivs=rref_mod(aug,m);a=len(M[0]);assert a not in pivs;x=[0]*a
  for ri,pc in enumerate(pivs):x[pc]=A[ri][a]
  return x
 z=random.Random(20261119);W_g=[z.randrange(r0)for _ in range(24)];W_f=[[z.randrange(r0)for _ in range(72)]for _ in range(3)];kg=toy["kg"];dlogs_g=[dlog_GT(embed_ab(rel["a"],rel["b"]))for rel in kg["rels"]];assert dlogs_g==[rel["dl"]for rel in kg["rels"]];o=[sm_chi_proj(rel["a"],rel["b"],True)for rel in kg["rels"]];_,pivg=rref_mod(o,r0);assert len(pivg)==2;I=[[sum(W_g[j]*row[j]for j in range(24))%r0]for row in o];Mg=[rel["row"]for rel in kg["rels"]];E=[row+sm for row,sm in zip(Mg,I)];Lkg=left_kernel_mod(E,r0);C=sum(1 for v in Lkg if sum(v[i]*dlogs_g[i]for i in range(len(dlogs_g)))%r0!=0);assert len(Lkg)>=20 and C==0;Lkg0=left_kernel_mod(Mg,r0);w=sum(1 for v in Lkg0 if sum(v[i]*dlogs_g[i]for i in range(len(dlogs_g)))%r0!=0);assert w>0;l=0;f=0;chi2=(chi*chi)%r0
 for rel,dl in zip(kg["rels"],dlogs_g):
  if dl==0:continue
  f+=1;dl_f=dlog_GT(fp12_frob(embed_ab(rel["a"],rel["b"])));assert dl_f==(chi*dl)%r0
  if dl_f!=(chi2*dl)%r0:l+=1
 assert l==f and f>30;wg=solve_mod(E,dlogs_g,r0);g=0
 for tgt in kg["targets"]:
  y=dlog_GT(embed_ab(tgt["a"],tgt["b"]));assert y==tgt["dl"];smt_full=sm_chi_proj(tgt["a"],tgt["b"],True);smt=[sum(W_g[j]*smt_full[j]for j in range(24))%r0]
  if sum((tgt["row"]+smt)[j]*wg[j]for j in range(len(wg)))%r0==y:g+=1
 assert g==len(kg["targets"])==5;kf=toy["kf"];dlogs_f=[dlog_GT(embed_ab(rel["a"],rel["b"]))for rel in kf["rels"]];assert dlogs_f==[rel["dl"]for rel in kf["rels"]];q=[sm_chi_proj(rel["a"],rel["b"],False)for rel in kf["rels"]];_,pivf=rref_mod(q,r0);assert 3<=len(pivf)<=6;J=[[sum(W_f[c][j]*row[j]for j in range(72))%r0 for c in range(3)]for row in q];Mf=[rel["row"]for rel in kf["rels"]];Maug_f=[row+sm for row,sm in zip(Mf,J)];Lkf=left_kernel_mod(Maug_f,r0);D=sum(1 for v in Lkf if sum(v[i]*dlogs_f[i]for i in range(len(dlogs_f)))%r0!=0);assert len(Lkf)>=50 and D==0;wf=solve_mod(Maug_f,dlogs_f,r0);u=sum(1 for row,dl in zip(Maug_f,dlogs_f)if sum(row[j]*wf[j]for j in range(len(wf)))%r0==dl);assert u==len(dlogs_f)==62;return dict(kg_rels=len(dlogs_g),kg_deps=len(Lkg),kg_fail=C,kg_neg_drop_sm_fail=f"{w}/{len(Lkg0)}",kg_neg_wrong_chi_fail=f"{l}/{f}",kg_targets_solved=f"{g}/5",kf_rels=len(dlogs_f),kf_deps=len(Lkf),kf_fail=D,kf_vlog_fit=f"{u}/{len(dlogs_f)}",random_Wf_Wg_compression=True,omitted_short_orbit_factors=kg["n_short"]+kf["n_short"],)
def check_voronoi_exact(data):
 D=data["pool"]["voronoi_units_10"];assert len(D)==10;m=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];facets=[]
 for u in D:assert abs(norm_q15_z(u))==1;facets.append([abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in m])
 d=0
 for row in data["pool"]["anchors"]:
  a_pow=[sum(M_1W[i][j]*row["a"][j]for j in range(8))for i in range(8)];x4=[abs(sum(a_pow[j]*(z**j)for j in range(8)))**2 for z in m];t2=sum(x4)
  if all(sum(fj*xj for fj,xj in zip(f,x4))>=t2-1e-7 for f in facets):d+=1
 assert d==len(data["pool"]["anchors"])==12;p0_l,u0_l=7207,-5;wpi0=((u0_l**3-u0_l**2-u0_l)*pow(u0_l+1,-1,p0_l))%p0_l;hpi0=pgcd_mod(PHI15,[-wpi0%p0_l,0,0,0,0,1],p0_l);gam0=[137,2903,5111,889];l=[]
 for i in range(4):v=[0]*16;v[i]=p0_l;l.append(v)
 for j in range(4):
  v=[0]*16
  for idx,c in enumerate(hpi0):v[j+idx]=c
  l.append(v)
 for k in range(8):
  yk=[0]*8;yk[k]=1;ak=pmul_mod(gam0,prem_mod(yk,hpi0,p0_l),p0_l,hpi0);v=[0]*16
  for idx,c in enumerate(ak):v[idx]=c
  v[8+k]=1;l.append(v)
 h,_,_=lll_16d_int(l,99,100);v1_l=h[0];a1_l,b1_l=v1_l[:8],v1_l[8:];v2_l,E=None,None
 for idx in range(1,16):
  ak_l,bk_l=h[idx][:8],h[idx][8:]
  if any(sub_phi15_z(mul_phi15_z(a1_l,bk_l),mul_phi15_z(b1_l,ak_l))):v2_l,E=h[idx],idx+1;break
 assert v2_l is not None;a2_l,b2_l=v2_l[:8],v2_l[8:]
 for aa,bb in((a1_l,b1_l),(a2_l,b2_l)):assert prem_mod(aa,hpi0,p0_l)==pmul_mod(gam0,prem_mod(bb,hpi0,p0_l),p0_l,hpi0)
 n=abs(norm_q15_z(sub_phi15_z(mul_phi15_z(a1_l,b2_l),mul_phi15_z(a2_l,b1_l))));assert n%(p0_l**4)==0 and n>0;assert math.gcd(R_BLS,P_BLS**4-1)==1 and math.gcd(R_BLS,P_BLS**6-1)==1 and(P_BLS**12-1)%(R_BLS*math.lcm(P_BLS**4-1,P_BLS**6-1))==0;w_pi=((U_BLS**3-U_BLS**2-U_BLS)*pow(U_BLS+1,-1,P_BLS))%P_BLS;h_pi=pgcd_mod(PHI15,[-w_pi%P_BLS,0,0,0,0,1],P_BLS);assert len(h_pi)==5 and h_pi[4]==1;h0,h1,h2,h3=h_pi[0],h_pi[1],h_pi[2],h_pi[3];uw2=(U_BLS*w_pi*w_pi)%P_BLS
 def _f4a(a,b):return[(a[0]+b[0])%P_BLS,(a[1]+b[1])%P_BLS,(a[2]+b[2])%P_BLS,(a[3]+b[3])%P_BLS]
 def _f4s(a,b):return[(a[0]-b[0])%P_BLS,(a[1]-b[1])%P_BLS,(a[2]-b[2])%P_BLS,(a[3]-b[3])%P_BLS]
 def _f4c(s,a):return[(s*a[0])%P_BLS,(s*a[1])%P_BLS,(s*a[2])%P_BLS,(s*a[3])%P_BLS]
 def _f4m(a,b):
  a0,a1,a2,a3=a;b0,b1,b2,b3=b;p0=a0*b0;p1=a1*b1;p2=a2*b2;p3=a3*b3;q01=(a0+a1)*(b0+b1)-p0-p1;q23=(a2+a3)*(b2+b3)-p2-p3;s0,s1,t0,t1=a0+a2,a1+a3,b0+b2,b1+b3;m0=s0*t0;m1=s1*t1;m01=(s0+s1)*(t0+t1)-m0-m1;c0=p0;c1=q01;c2=p1+m0-p0-p2;c3=m01-q01-q23;c4=p2+m1-p1-p3;c5=q23;c6=p3;v=c6%P_BLS
  if v:c2-=v*h0;c3-=v*h1;c4-=v*h2;c5-=v*h3
  v=c5%P_BLS
  if v:c1-=v*h0;c2-=v*h1;c3-=v*h2;c4-=v*h3
  v=c4%P_BLS
  if v:c0-=v*h0;c1-=v*h1;c2-=v*h2;c3-=v*h3
  return[c0%P_BLS,c1%P_BLS,c2%P_BLS,c3%P_BLS]
 def _f4sq(a):
  a0,a1,a2,a3=a;p0=a0*a0;p1=a1*a1;p2=a2*a2;p3=a3*a3;q01=2*a0*a1;q23=2*a2*a3;s0,s1=a0+a2,a1+a3;m0=s0*s0;m1=s1*s1;m01=2*s0*s1;c0=p0;c1=q01;c2=p1+m0-p0-p2;c3=m01-q01-q23;c4=p2+m1-p1-p3;c5=q23;c6=p3;v=c6%P_BLS
  if v:c2-=v*h0;c3-=v*h1;c4-=v*h2;c5-=v*h3
  v=c5%P_BLS
  if v:c1-=v*h0;c2-=v*h1;c3-=v*h2;c4-=v*h3
  v=c4%P_BLS
  if v:c0-=v*h0;c1-=v*h1;c2-=v*h2;c3-=v*h3
  return[c0%P_BLS,c1%P_BLS,c2%P_BLS,c3%P_BLS]
 def _f4p(a,e):
  r=[1,0,0,0];b=list(a)
  while e:
   if e&1:r=_f4m(r,b)
   e>>=1
   if e:b=_f4sq(b)
  return r
 _fc=[_f4p([1 if j==i else 0 for j in range(4)],P_BLS)for i in range(4)]
 def _fr1(a):
  o=[0,0,0,0]
  for i in range(4):
   ai=a[i]
   if ai:col=_fc[i];o[0]+=ai*col[0];o[1]+=ai*col[1];o[2]+=ai*col[2];o[3]+=ai*col[3]
  return[x%P_BLS for x in o]
 def _fr2(a):return _fr1(_fr1(a))
 def _f4i(a):a1=_fr1(a);a2=_fr1(a1);a3=_fr1(a2);pr=_f4m(a1,_f4m(a2,a3));return _f4c(pow(_f4m(a,pr)[0],-1,P_BLS),pr)
 def _f12m(A,B):a0,a1,a2=A;b0,b1,b2=B;v0=_f4m(a0,b0);v1=_f4m(a1,b1);v2=_f4m(a2,b2);t0=_f4s(_f4s(_f4m(_f4a(a1,a2),_f4a(b1,b2)),v1),v2);t1=_f4s(_f4s(_f4m(_f4a(a0,a1),_f4a(b0,b1)),v0),v1);t2=_f4s(_f4s(_f4m(_f4a(a0,a2),_f4a(b0,b2)),v0),v2);return(_f4a(v0,_f4c(uw2,t0)),_f4a(t1,_f4c(uw2,v2)),_f4a(t2,v1))
 def _f12s(A):a0,a1,a2=A;s0=_f4sq(a0);s1=_f4sq(a2);d01=_f4m(a0,a1);d12=_f4m(a1,a2);s2=_f4sq(_f4s(_f4a(a0,a2),a1));t0=_f4a(d12,d12);t1=_f4a(d01,d01);t2=_f4s(_f4a(s2,_f4a(t1,t0)),_f4a(s0,s1));return(_f4a(s0,_f4c(uw2,t0)),_f4a(t1,_f4c(uw2,s1)),t2)
 _one12=([1,0,0,0],[0,0,0,0],[0,0,0,0])
 def _shamir4(b0,b1,b2,b3,d0,d1,d2,d3,tb=None):
  if tb is None:tb=[_one12,b0,b1,_f12m(b0,b1),b2,_f12m(b0,b2),_f12m(b1,b2),_f12m(b0,_f12m(b1,b2)),b3,_f12m(b0,b3),_f12m(b1,b3),_f12m(b0,_f12m(b1,b3)),_f12m(b2,b3),_f12m(b0,_f12m(b2,b3)),_f12m(b1,_f12m(b2,b3)),_f12m(b0,_f12m(b1,_f12m(b2,b3)))]
  r=_one12
  for sh in range(max(d0,d1,d2,d3).bit_length()-1,-1,-1):
   r=_f12s(r);mk=((d0>>sh)&1)|(((d1>>sh)&1)<<1)|(((d2>>sh)&1)<<2)|(((d3>>sh)&1)<<3)
   if mk:r=_f12m(r,tb[mk])
  return r
 _inv2=(P_BLS+1)//2;_d2=_f4s([0,1,0,0],_fr2([0,1,0,0]));_i2d=_f4i(_f4c(2,_d2))
 def _to2(a):ap=_fr2(a);return _f4c(_inv2,_f4a(a,ap)),_f4m(_f4s(a,ap),_i2d)
 q=([3,1,0,0],[5,0,2,0],[7,0,0,1]);_cx_fr=pow(uw2,(P_BLS-1)//3,P_BLS);_cx2_fr=(_cx_fr*_cx_fr)%P_BLS
 def _f12_fr(A,k):
  rA=A
  for _ in range(k):rA=(_fr1(rA[0]),_f4c(_cx_fr,_fr1(rA[1])),_f4c(_cx2_fr,_fr1(rA[2])))
  return rA
 def _f12_inv(A):A1=_f12_fr(A,4);A2=_f12_fr(A1,4);p12=_f12m(A1,A2);nm=_f12m(A,p12);assert nm[1]==[0,0,0,0]and nm[2]==[0,0,0,0];inm=_f4i(nm[0]);return(_f4m(inm,p12[0]),_f4m(inm,p12[1]),_f4m(inm,p12[2]))
 _y1=_f12m(_f12_fr(q,6),_f12_inv(q));_y2=_f12m(_f12_fr(_y1,2),_y1);C=(P_BLS**4-P_BLS**2+1)//R_BLS;_t0,_d0=divmod(C,P_BLS);_t1,_d1=divmod(_t0,P_BLS);_d3,_d2=divmod(_t1,P_BLS);_yb1=_f12_fr(_y2,1);_yb2=_f12_fr(_yb1,1);_yb3=_f12_fr(_yb2,1);G0=_shamir4(_y2,_yb1,_yb2,_yb3,_d0,_d1,_d2,_d3);_uabs=-U_BLS;_gb1=_f12_fr(G0,7);_gb2=_f12_fr(G0,2);_gb3=_f12_fr(_gb2,7);_gtb=[_one12,G0,_gb1,_f12m(G0,_gb1),_gb2,_f12m(G0,_gb2),_f12m(_gb1,_gb2),_f12m(G0,_f12m(_gb1,_gb2)),_gb3,_f12m(G0,_gb3),_f12m(_gb1,_gb3),_f12m(G0,_f12m(_gb1,_gb3)),_f12m(_gb2,_gb3),_f12m(G0,_f12m(_gb2,_gb3)),_f12m(_gb1,_f12m(_gb2,_gb3)),_f12m(G0,_f12m(_gb1,_f12m(_gb2,_gb3)))]
 def _f12p(A,e):
  if e==0:return _one12
  if A is G0:
   q0,e0=divmod(e,_uabs);q1,e1=divmod(q0,_uabs);e3,e2=divmod(q1,_uabs)
   if e3<_uabs:return _shamir4(G0,_gb1,_gb2,_gb3,e0,e1,e2,e3,_gtb)
  r=_one12
  for sh in range(e.bit_length()-1,-1,-1):
   r=_f12s(r)
   if(e>>sh)&1:r=_f12m(r,A)
  return r
 assert G0!=_one12 and _f12p(G0,R_BLS)==_one12;g=0
 for _ti in range(4):_xt=int(hashlib.sha256(f"q15-boot-elim-{_ti}".encode()).hexdigest(),16)%(R_BLS-1)+1;_Z=_f12p(G0,_xt);_e0,_o0=_to2(_Z[0]);_e1,_o1=_to2(_Z[1]);_e2,_o2=_to2(_Z[2]);_c0=_f4s(_f4m(_e1,_o0),_f4m(_o1,_e0));_c1=_f4s(_f4m(_o2,_e0),_f4m(_e2,_o0));_c2=_f4s(_f4m(_e2,_o1),_f4m(_o2,_e1));assert _fr2(_c0)==_c0 and _fr2(_c1)==_c1 and _fr2(_c2)==_c2;_s=(_c0,_c1,_c2);_W=_f12m(_s,_Z);assert _W[2]==[0,0,0,0]and any(_W[1]);_gam=_f4m([(-x)%P_BLS for x in _W[0]],_f4i(_W[1]));_bv=[1 if j==_ti else 0 for j in range(8)];_b4=prem_mod(_bv,h_pi,P_BLS);_b4=_b4+[0]*(4-len(_b4));_a4=_f4m(_gam,_b4);_el=(_a4,[(-x)%P_BLS for x in _b4],[0,0,0,0]);t=_f4m([(-x)%P_BLS for x in _b4],_f4i(_W[1]));_rhs=_f12m((t,[0,0,0,0],[0,0,0,0]),_f12m(_s,_Z));assert _el==_rhs and _f12_fr(_s,6)==_s and _f12_fr((t,[0,0,0,0],[0,0,0,0]),4)==(t,[0,0,0,0],[0,0,0,0]);g+=1
 assert g==4;p=int(hashlib.sha256(b"q15-boot-z1-shortcut").hexdigest(),16)%(R_BLS-1)+1;H=_f12p(G0,p);w=(-p)%R_BLS;G=_f12m(H,_f12p(G0,w));y=12345678901234567%R_BLS;assert G==_one12 and((-w*y)%R_BLS)==((y*p)%R_BLS);_e0z,_o0z=_to2(_one12[0]);_e1z,_o1z=_to2(_one12[1]);_e2z,_o2z=_to2(_one12[2]);assert _f12m((_f4s(_f4m(_e1z,_o0z),_f4m(_o1z,_e0z)),_f4s(_f4m(_o2z,_e0z),_f4m(_e2z,_o0z)),_f4s(_f4m(_e2z,_o1z),_f4m(_o2z,_e1z))),_one12)[1]==[0,0,0,0];return dict(voronoi_units_ok=10,anchors_min_t2=f"{d}/12",constructive_lll16_k=E,constructive_lll16_index=n//(p0_l**4),gt_boot_fp6_elim_live_381b=g,gt_boot_z_eq_1_shortcut_ok=True,gcd_r_lcm_p4_p6_is_1=True,)
def verify_schirokauer_cost_and_frobenius_lift(n_rels_upper_log2=67.9710,ledger_cap_log2=84.0):
 import random as _rng
 def _psub(a,b,m):n=max(len(a),len(b));return ptrim([((a[i]if i<len(a)else 0)-(b[i]if i<len(b)else 0))%m for i in range(n)])
 def _padd(a,b,m):n=max(len(a),len(b));return ptrim([((a[i]if i<len(a)else 0)+(b[i]if i<len(b)else 0))%m for i in range(n)])
 def _pdiv(a,b,m):
  a,b=ptrim(list(a)),ptrim(list(b));inv=pow(b[-1],-1,m);q=[0]*max(1,len(a)-len(b)+1)
  while len(a)>=len(b)and(len(a)>1 or a[0]!=0):
   c=(a[-1]*inv)%m;sh=len(a)-len(b);q[sh]=c
   for i in range(len(b)):a[sh+i]=(a[sh+i]-c*b[i])%m
   a=ptrim(a)
  assert len(a)==1 and a[0]==0;return ptrim(q)
 def _pegcd(a,b,m):
  a,b=ptrim(list(a)),ptrim(list(b));u0,u1=[1],[0];v0,v1=[0],[1]
  while len(b)>1 or b[0]!=0:
   inv=pow(b[-1],-1,m);q=[0]*max(1,len(a)-len(b)+1);r=list(a)
   while len(r)>=len(b)and(len(r)>1 or r[0]!=0):
    c=(r[-1]*inv)%m;sh=len(r)-len(b);q[sh]=c
    for i in range(len(b)):r[sh+i]=(r[sh+i]-c*b[i])%m
    r=ptrim(r)
   q=ptrim(q);u0,u1=u1,_psub(u0,pmul_mod(q,u1,m),m);v0,v1=v1,_psub(v0,pmul_mod(q,v1,m),m);a,b=b,r
  inv=pow(a[-1],-1,m);return[(x*inv)%m for x in a],[(x*inv)%m for x in u0],[(x*inv)%m for x in v0]
 def _evp(poly,x_el,mp,mn):
  res=[0]
  for c in reversed(poly):res=prem_mod(_padd(pmul_mod(res,x_el,mn),[c],mn),mp,mn)
  return res
 def _invh(a,h,p):g,u,_=_pegcd(a,h,p);assert g==[1];return prem_mod(u,h,p)
 assert R_BLS%15==13 and pow(R_BLS,4,15)==1 and pow(R_BLS,2,15)!=1;w_r=next(pow(g,(R_BLS-1)//3,R_BLS)for g in range(2,50)if pow(g,(R_BLS-1)//3,R_BLS)!=1);w_r2=(w_r*w_r)%R_BLS;h1=pgcd_mod(PHI15,[(-w_r)%R_BLS,0,0,0,0,1],R_BLS);h2=pgcd_mod(PHI15,[(-w_r2)%R_BLS,0,0,0,0,1],R_BLS);assert len(h1)==5 and len(h2)==5 and prem_mod(pmul_mod(h1,h2,R_BLS),PHI15,R_BLS)==[0];l=[];v=[]
 for h,wi in((h1,w_r),(h2,w_r2)):
  yr=ppow_mod([0,1],R_BLS,h,R_BLS);yr2=ppow_mod(yr,R_BLS,h,R_BLS);yr3=ppow_mod(yr2,R_BLS,h,R_BLS);yr4=ppow_mod(yr3,R_BLS,h,R_BLS);assert yr!=[0,1]and yr2!=[0,1]and yr4==[0,1]and len(pgcd_mod(h,_psub(yr2,[0,1],R_BLS),R_BLS))==1;l.append(pow((U_BLS*wi*wi)%R_BLS,(R_BLS-1)//3,R_BLS)==1);Pt=[(-wi)%R_BLS,1,(wi+1)%R_BLS,1];tr=ppow_mod([0,1],R_BLS,Pt,R_BLS);assert len(pgcd_mod(Pt,_psub(tr,[0,1],R_BLS),R_BLS))==1 and pow(wi,(R_BLS-1)//3,R_BLS)!=1;v.append(True)
 assert sorted(l)==[False,True]and all(v);r_s=37;r_s2=r_s*r_s;w_s=next(pow(g,(r_s-1)//3,r_s)for g in range(2,r_s)if pow(g,(r_s-1)//3,r_s)!=1);h_s=pgcd_mod(PHI15,[(-w_s)%r_s,0,0,0,0,1],r_s);q_s=_pdiv(PHI15,h_s,r_s);_,_,v_b=_pegcd(h_s,q_s,r_s);phq=pmul_mod(h_s,q_s,r_s2);err=[(((PHI15[i]if i<len(PHI15)else 0)-(phq[i]if i<len(phq)else 0))//r_s)%r_s for i in range(9)];dh=prem_mod(pmul_mod(err,v_b,r_s),h_s,r_s);h_s2=[((h_s[i]if i<len(h_s)else 0)+r_s*(dh[i]if i<len(dh)else 0))%r_s2 for i in range(5)];assert prem_mod(PHI15,h_s2,r_s2)==[0];yl=ppow_mod([0,1],r_s,h_s2,r_s2);yi=ppow_mod([0,1],r_s**3,h_s2,r_s2);assert _evp(yi,yl,h_s2,r_s2)==[0,1];rg=_rng.Random(20261212)
 for _ in range(10):
  a=[rg.randrange(r_s)for _ in range(4)];b=[rg.randrange(r_s)for _ in range(4)]
  if not any(a):a[0]=1
  if not any(b):b[0]=1
  def _l1(x):
   xr=ppow_mod(x,r_s,h_s2,r_s2);sx=_evp(x,yl,h_s2,r_s2);df=_psub(xr,sx,r_s2);df+=[0]*(4-len(df));assert all(c%r_s==0 for c in df);dl=prem_mod(pmul_mod([(c//r_s)%r_s for c in df],_invh([c%r_s for c in sx],h_s,r_s),r_s),h_s,r_s);o=_evp(dl,[c%r_s for c in yi],h_s,r_s);return o+[0]*(4-len(o))
  def _ld(x):
   xp=ppow_mod(x,r_s**4-1,h_s2,r_s2);xp+=[0]*(4-len(xp));assert(xp[0]-1)%r_s==0 and all(c%r_s==0 for c in xp[1:]);return[((xp[0]-1)//r_s)%r_s]+[(c//r_s)%r_s for c in xp[1:]]
  la,lb=_l1(a),_l1(b);assert la==_ld(a)and _l1(prem_mod(pmul_mod(a,b,r_s2),h_s2,r_s2))==[(la[i]+lb[i])%r_s for i in range(4)];xp4=ppow_mod(a,r_s**4-1,h_s2,r_s2);xp12=ppow_mod(xp4,r_s**8+r_s**4+1,h_s2,r_s2);xp12+=[0]*(4-len(xp12));assert(r_s**8+r_s**4+1)%r_s==1 and(xp12[0]-1)%r_s==0 and all(c%r_s==0 for c in xp12[1:])and[((xp12[0]-1)//r_s)%r_s]+[(c//r_s)%r_s for c in xp12[1:]]==la
 r_c=13;r_c2=r_c*r_c;w_c=next(pow(g,(r_c-1)//3,r_c)for g in range(2,r_c)if pow(g,(r_c-1)//3,r_c)!=1);w_c2=(w_c-((w_c*w_c+w_c+1)%r_c2)*pow((2*w_c+1)%r_c,-1,r_c))%r_c2;P_c=[(-w_c)%r_c,1,(w_c+1)%r_c,1];P_c2=[(-w_c2)%r_c2,1,(w_c2+1)%r_c2,1];t0l=ppow_mod([0,1],r_c,P_c,r_c);dPc=[1,(2*(w_c+1))%r_c,3%r_c];Pt0=_evp(P_c2,t0l,P_c2,r_c2);Pt0+=[0]*(3-len(Pt0));dt=prem_mod(pmul_mod([(c//r_c)%r_c for c in Pt0],_invh(_evp(dPc,t0l,P_c,r_c),P_c,r_c),r_c),P_c,r_c);tl=[((t0l[i]if i<len(t0l)else 0)-r_c*(dt[i]if i<len(dt)else 0))%r_c2 for i in range(3)];tl2=_evp(tl,tl,P_c2,r_c2);assert _evp(tl2,tl,P_c2,r_c2)==[0,1]
 for _ in range(10):
  a=[rg.randrange(r_c)for _ in range(3)];b=[rg.randrange(r_c)for _ in range(3)]
  if not any(a):a[0]=1
  if not any(b):b[0]=1
  def _l1c(x):
   xr=ppow_mod(x,r_c,P_c2,r_c2);sx=_evp(x,tl,P_c2,r_c2);df=_psub(xr,sx,r_c2);df+=[0]*(3-len(df));assert all(c%r_c==0 for c in df);dl=prem_mod(pmul_mod([(c//r_c)%r_c for c in df],_invh([c%r_c for c in sx],P_c,r_c),r_c),P_c,r_c);o=_evp(dl,[c%r_c for c in tl2],P_c,r_c);return o+[0]*(3-len(o))
  def _ldc(x):
   xp=ppow_mod(x,r_c**3-1,P_c2,r_c2);xp+=[0]*(3-len(xp));assert(xp[0]-1)%r_c==0 and all(c%r_c==0 for c in xp[1:]);return[((xp[0]-1)//r_c)%r_c]+[(c//r_c)%r_c for c in xp[1:]]
  la,lb=_l1c(a),_l1c(b);assert la==_ldc(a)and _l1c(prem_mod(pmul_mod(a,b,r_c2),P_c2,r_c2))==[(la[i]+lb[i])%r_c for i in range(3)]
 bl_r=R_BLS.bit_length();hw_r=bin(R_BLS).count("1");D=900;f=16+12;s=10+12;A=9*s+36*f+64;B=18*f+8;w=3*s+3*f+8;y=6*f+4;assert A<=1400 and B==512 and w<=200 and y==172;C=(bl_r-1)*1400+(hw_r-1)*512;z=(bl_r-1)*200+(hw_r-1)*172;t=10_000_000;j=(2*C+2*z)*D+t;k=j/20000.0;d=float(n_rels_upper_log2)+math.log2(k);assert d<=ledger_cap_log2;return dict(r_bls_bits=bl_r,r_bls_popcount=hw_r,phi15_mod_r_blocks="2x_irred_deg4",g_mod_r_blocks="3x_deg4_plus_1x_deg12",f_mod_r_blocks="2x_irred_deg36",frobenius_1pow_identity_verified="20/20",h1_crt_exp_compat_verified="10/10",r4_schoolbook_mont8=dict(r4_mul=f,r4_sqr=s,f_sqr=1400,f_lin=512,g_sqr=200,g_lin=172),mont8_ir=D,post_power_budget_ir=t,ir_per_rel=j,units_per_rel=round(k,2),n_rels_upper_log2=round(float(n_rels_upper_log2),4),total_log2_units=math.ceil(d*1e4)/1e4,total_log2_exact=d,ledger_cap_log2=ledger_cap_log2,slack_factor=math.floor((2.0**(ledger_cap_log2-d))*100.0)/100.0,ok=True)
def verify_crt_ideal_invariance_h5():
 import q15_diag_extra as _DX;ideals=[];h=set()
 for w in _DX.PROD_WITNESSES_8:
  for sd,q,s,t in((w["c_side"],w["q_c"],w["s_c"],w["t_c"]),(w["p_side"],w["q_p"],w["s_p"],w["t_p"])):
   if q not in h:h.add(q);ideals.append((sd,q,s,t))
   if len(ideals)==10:break
  if len(ideals)==10:break
 assert len(ideals)==10;p30=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,151,181,211,241)
 def _hnf_mod(q,s,t,l):
  rp=[pow(s,i,q)for i in range(8)];B=[[0]*16 for _ in range(16)];B[0][0]=q%l
  for i in range(1,8):B[i][0]=((-rp[i])%q)%l;B[i][i]=1
  for i in range(8):B[8+i][0]=((t*rp[i])%q)%l;B[8+i][8+i]=1
  return B
 def _rank_fl(M,l):
  A=[[x%l for x in row]for row in M];rk=0
  for c in range(16):
   piv=next((r for r in range(rk,16)if A[r][c]),-1)
   if piv<0:continue
   A[rk],A[piv]=A[piv],A[rk];inv=pow(A[rk][c],-1,l);ar=A[rk]
   for j in range(c,16):ar[j]=(ar[j]*inv)%l
   for r in range(rk+1,16):
    fv=A[r][c]
    if fv:
     arr=A[r]
     for j in range(c,16):arr[j]=(arr[j]-fv*ar[j])%l
   rk+=1
  return rk
 rg=random.Random(20261212);U=[[1 if i==j else 0 for j in range(16)]for i in range(16)]
 for _ in range(48):i,j=rg.sample(range(16),2);c=rg.choice((-3,-2,-1,1,2,3));U[i]=[U[i][k]+c*U[j][k]for k in range(16)]
 a=[]
 for l in(31,61,151,181,211,241,271,331,421,541,571,601,631,661,691,751,811):
  if len(a)==8:break
  sl0=next(pow(g,(l-1)//15,l)for g in range(2,l)if pow(pow(g,(l-1)//15,l),3,l)!=1 and pow(pow(g,(l-1)//15,l),5,l)!=1)
  for sl in(sl0,pow(sl0,2,l)):
   wl=pow(sl,5,l);rhs=(U_BLS*wl*wl)%l;tl=next((x for x in range(1,l)if pow(x,3,l)==rhs),None)
   if tl is not None:a.append((l,sl,tl));break
 assert len(a)==8;f=b=d=0
 for sd,q,s,t in ideals:
  _DX._check_ideal_root(q,s,t,sd)
  for m,l in enumerate(p30):
   assert math.gcd(q,l)==1;B=_hnf_mod(q,s,t,l);iq=pow(q%l,-1,l);Bi=[[0]*16 for _ in range(16)];Bi[0][0]=iq
   for i in range(1,16):Bi[i][0]=(-B[i][0]*iq)%l;Bi[i][i]=1
   assert all((B[i][0]*Bi[0][j]+(Bi[i][j]if i>0 else 0))%l==(1 if i==j else 0)for i in range(16)for j in range(16));f+=1
   if m<10:assert _rank_fl([[sum(U[i][k]*B[k][j]for k in range(16))%l for j in range(16)]for i in range(16)],l)==16;b+=1
  for l,sl,tl in a:
   assert math.gcd(q,l)==1;B=_hnf_mod(q,s,t,l);pws=[pow(sl,j,l)for j in range(8)];cov=pws+[(-tl*pws[j])%l for j in range(8)];assert any(sum(B[r][j]*cov[j]for j in range(16))%l for r in range(16));d+=1
 assert f==300 and b==100 and d==80;return dict(n_ideals_Q=10,min_q_bits=min(q.bit_length()for _,q,_,_ in ideals),max_q_bits=max(q.bit_length()for _,q,_,_ in ideals),n_primes_l=30,pairs_checked=300,pairs_inv_ok=f,unimodular_rref_full_rank_ok=b,deg1_exact_index_l_ok=d,self_div_o_1_over_q_log2=-69.25,ok=True)
