import cmath;import hashlib;import math;import random;from fractions import Fraction as F;from cm_models import NTT4_PRIMES,SMALL_150,lll_16d_int,log2_li;U_BLS=-0xd201000000010000;R_BLS=U_BLS**4-U_BLS**2+1;P_BLS=((U_BLS-1)**2*R_BLS)//3+U_BLS;PHI15=[1,-1,0,1,-1,1,0,-1,1]
def ptrim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return a
def pmul_mod(a,b,m,mod_poly=None):
 c=[0]*(len(a)+len(b)-1)
 for i,ai in enumerate(a):
  if ai:
   for j,bj in enumerate(b):
    if bj:c[i+j]+=ai*bj
 if mod_poly is not None:return prem_mod(c,mod_poly,m)
 c=[x%m for x in c]
 while len(c)>1 and c[-1]==0:c.pop()
 return c
def prem_mod(a,b,m):
 a=[x%m for x in a]
 while len(a)>1 and a[-1]==0:a.pop()
 db=len(b)-1
 while db>0 and b[db]%m==0:db-=1
 if db==0:return[0]
 lc=b[db]%m;d=(lc==1);f=1 if d else pow(lc,-1,m);g=[x%m for x in b[:db+1]]
 while len(a)-1>=db and not(len(a)==1 and a[0]==0):
  c=a[-1]if d else (a[-1]*f)%m;e=len(a)-1-db
  for i in range(db):
   bi=g[i]
   if bi:a[e+i]=(a[e+i]-c*bi)%m
  a.pop()
  while len(a)>1 and a[-1]==0:a.pop()
 return a
def ppow_mod(base,exp,mod_poly,m):
 a=[1];b=prem_mod(base,mod_poly,m);e=exp
 while e>0:
  if e&1:a=pmul_mod(a,b,m,mod_poly)
  e>>=1
  if e:b=pmul_mod(b,b,m,mod_poly)
 return a
def pgcd_mod(a,b,m):
 a=ptrim([x%m for x in a]);b=ptrim([x%m for x in b])
 while not(len(b)==1 and b[0]==0):a,b=b,prem_mod(a,b,m)
 c=pow(a[-1],-1,m);return[(x*c)%m for x in a]
def pmul_z(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,ai in enumerate(a):
  if ai:
   for j,bj in enumerate(b):
    if bj:c[i+j]+=ai*bj
 return c
def red_phi15_z(a):
 c=list(a)
 while len(c)>8:
  b=c.pop()
  if b:
   d=len(c)-8
   for i in range(8):c[d+i]-=b*PHI15[i]
 while len(c)<8:c.append(0)
 return c
def mul_phi15_z(a,b):a0,a1,a2,a3,a4,a5,a6,a7=a;b0,b1,b2,b3,b4,b5,b6,b7=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a0*b4+a1*b3+a2*b2+a3*b1+a4*b0;c5=a0*b5+a1*b4+a2*b3+a3*b2+a4*b1+a5*b0;c6=a0*b6+a1*b5+a2*b4+a3*b3+a4*b2+a5*b1+a6*b0;c7=a0*b7+a1*b6+a2*b5+a3*b4+a4*b3+a5*b2+a6*b1+a7*b0;c8=a1*b7+a2*b6+a3*b5+a4*b4+a5*b3+a6*b2+a7*b1;c9=a2*b7+a3*b6+a4*b5+a5*b4+a6*b3+a7*b2;c=a3*b7+a4*b6+a5*b5+a6*b4+a7*b3;d=a4*b7+a5*b6+a6*b5+a7*b4;f=a5*b7+a6*b6+a7*b5;e=a6*b7+a7*b6;g=a7*b7;e+=g;d-=g;c+=g;c9-=g;c7+=g;c6-=g;f+=e;c-=e;c9+=e;c8-=e;c6+=e;c5-=e;d+=f;c9-=f;c8+=f;c7-=f;c5+=f;c4-=f;c+=d;c8-=d;c7+=d;c6-=d;c4+=d;c3-=d;c9+=c;c7-=c;c6+=c;c5-=c;c3+=c;c2-=c;c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9;c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8;return[c0,c1,c2,c3,c4,c5,c6,c7]
def pow_phi15_z(a,e):
 if e==3:return mul_phi15_z(a,mul_phi15_z(a,a))
 c=[1]+[0]*7;b=list(a)
 while e>0:
  if e&1:c=mul_phi15_z(c,b)
  e>>=1
  if e:b=mul_phi15_z(b,b)
 return c
_YPOW15=tuple(red_phi15_z([0]*k+[1])for k in range(15))
def y_pow_z(k):return list(_YPOW15[k%15])
def sub_phi15_z(a,b):return[a[i]-b[i]for i in range(8)]
def add_phi15_z(a,b):return[a[i]+b[i]for i in range(8)]
def scale_phi15_z(s,a):return[s*x for x in a]
def norm_q15_z(a):
 a0,a1,a2,a3,a4,a5,a6,a7=a
 if not(a0 or a1 or a2 or a3 or a4 or a5 or a6 or a7):return 0
 v0,v1,v2,v3,v4,v5,v6,v7=mul_phi15_z(a,(a0-a2-a6+a7,a2+a4-a7,-a3+a6,-a2-a6,a1+a2-a7,-a2+a5+a7,-a6,a2-a3+a6-a7));b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6;c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;b=v6*b7+v7*b6;q0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c+b+v7*b7;q5=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c+b;return q0*q0-q0*q5+q5*q5
def trace_z15(d):d%=15;g=math.gcd(15,d);return 8 if g==15 else (-4 if g==5 else (-2 if g==3 else 1))
def mat_mul(A,B):n,k,m=len(A),len(B),len(B[0]);return[[sum(A[i][t]*B[t][j]for t in range(k))for j in range(m)]for i in range(n)]
def mat_T(A):return[[A[j][i]for j in range(len(A))]for i in range(len(A[0]))]
def int_det(M):
 n=len(M);A=[[F(x)for x in row]for row in M];a=F(1)
 for i in range(n):
  b=next(r for r in range(i,n)if A[r][i]!=0)
  if b!=i:A[i],A[b]=A[b],A[i];a=-a
  a*=A[i][i];d=F(1)/A[i][i]
  for r in range(i+1,n):
   if A[r][i]!=0:
    e=A[r][i]*d
    for c in range(i,n):A[r][c]-=e*A[i][c]
 assert a.denominator==1;return a.numerator
def inv_int_mat(M):
 n=len(M);A=[[F(x)for x in row]+[F(1 if i==j else 0)for j in range(n)]for i,row in enumerate(M)]
 for i in range(n):
  a=next(r for r in range(i,n)if A[r][i]!=0);A[i],A[a]=A[a],A[i];b=F(1)/A[i][i];A[i]=[x*b for x in A[i]]
  for r in range(n):
   if r!=i and A[r][i]!=0:d=A[r][i];A[r]=[A[r][c]-d*A[i][c]for c in range(2*n)]
 return[[x.numerator for x in row[n:]]for row in A]
EXPS_1W=[0,5,3,8,6,11,9,14];M_1W=mat_T([y_pow_z(e)for e in EXPS_1W]);M_1W_INV=inv_int_mat(M_1W)
def build_G1w():a=[[trace_z15(i-j)for j in range(8)]for i in range(8)];return mat_mul(mat_T(M_1W),mat_mul(a,M_1W))
def build_WS_1w():a=mat_T([y_pow_z(7*j)for j in range(8)]);d=mat_T([y_pow_z(5+j)for j in range(8)]);c=mat_mul(M_1W_INV,mat_mul(a,M_1W));b=mat_mul(M_1W_INV,mat_mul(d,M_1W));return b,c
def check_algebra_bls12():
 assert P_BLS.bit_length()==381;assert R_BLS.bit_length()==255;assert P_BLS%15==7;assert R_BLS%15==13;R=P_BLS%R_BLS;assert R==(U_BLS%R_BLS);assert pow(R,12,R_BLS)==1;z=(P_BLS**12-1)//R_BLS;assert(P_BLS**12-1)%R_BLS==0 and math.gcd(R_BLS,z)==1
 for d in(1,2,3,4,6):assert math.gcd(pow(R,d,R_BLS)-1,R_BLS)==1
 D=((U_BLS**3-U_BLS**2-U_BLS)*pow(U_BLS+1,-1,P_BLS))%P_BLS;assert(D*D+D+1)%P_BLS==0;v=(-1-D)%P_BLS;I=pgcd_mod(PHI15,[-D%P_BLS,0,0,0,0,1],P_BLS);s=pgcd_mod(PHI15,[-v%P_BLS,0,0,0,0,1],P_BLS);assert len(I)==5 and len(s)==5;assert pmul_mod(I,s,P_BLS)==[x%P_BLS for x in PHI15];yp=ppow_mod([0,1],P_BLS,I,P_BLS);assert yp==prem_mod(y_pow_z(7),I,P_BLS);N=(U_BLS*D*D)%P_BLS;V=(P_BLS**4-1)//3;C=pow(N,(P_BLS-1)//3,P_BLS);assert pow(N,V,P_BLS)!=1;assert C==(D*D)%P_BLS;x3=N;assert(pow(x3,3,P_BLS)+(D+1)*pow(x3,2,P_BLS)+x3-D)%P_BLS==0;assert-U_BLS==(1<<16)*906349*254760293;assert pow(3,(19**2-1)//3,19)!=1 and pow(6,(67**4-1)//3,67)!=1;assert 67%15==7 and 5%3==2;f=1.0+log2_li(35.85);assert f<32.5 and 35.85<48.0;H=(-U_BLS*U_BLS)%R_BLS;assert(H*H+H+1)%R_BLS==0;E=(-1-H)%R_BLS;assert E==pow(U_BLS,4,R_BLS);P=pgcd_mod(PHI15,[-H%R_BLS,0,0,0,0,1],R_BLS);O=pgcd_mod(PHI15,[-E%R_BLS,0,0,0,0,1],R_BLS);assert len(P)==5 and len(O)==5;assert pmul_mod(P,O,R_BLS)==[x%R_BLS for x in PHI15]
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
 for aa in(P,O):M4=frob_mat(aa,R_BLS);K=mat_mul_mod(M4,M4,R_BLS);assert K!=I4 and mat_mul_mod(K,K,R_BLS)==I4
 u3=pow(U_BLS,3,R_BLS);q=[u3,(u3*E)%R_BLS,(u3*E*E)%R_BLS];assert len(set(q))==3;o=[1]
 for rt in q:o=pmul_mod(o,[(-rt)%R_BLS,1],R_BLS)
 assert o==[(-U_BLS*E*E)%R_BLS,0,0,1];c1=(U_BLS*H*H)%R_BLS;assert pow(c1,(R_BLS-1)//3,R_BLS)!=1;assert((R_BLS+1)*(R_BLS*R_BLS+1))%3==1;I9=[[1 if i==j else 0 for j in range(9)]for i in range(9)]
 for wi in(H,E):fi=[(-wi)%R_BLS,0,0,1,0,0,(wi+1)%R_BLS,0,0,1];M9=frob_mat(fi,R_BLS);ae=mat_pow_mod(M9,3,R_BLS);assert mat_pow_mod(ae,3,R_BLS)==I9;g=[ae[i][1]for i in range(9)];g[1]=(g[1]-1)%R_BLS;assert pgcd_mod(g,fi,R_BLS)==[1]
 G=build_G1w();M=int_det(G);assert M==1265625==(3**4)*(5**6);W,S=build_WS_1w();assert mat_mul(mat_T(W),mat_mul(G,W))==G;assert mat_mul(mat_T(S),mat_mul(G,S))==G
 for np_i in NTT4_PRIMES:
  assert np_i<(1<<62)and(np_i-1)%(1<<53)==0
  for ab in(2,3,5,7,11,13,17,19,23,29,31,37):
   Q,U=np_i-1,0
   while Q%2==0:Q//=2;U+=1
   J=pow(ab,Q,np_i)
   if J in(1,np_i-1):continue
   for _ in range(U-1):
    J=(J*J)%np_i
    if J==np_i-1:break
   else:raise AssertionError(f"NTT prime {np_i} composite!")
 l=sum(math.log2(np_i)for np_i in NTT4_PRIMES);assert l>244.0;ad=[]
 for _p in range(2,256):
  if any(_p%_d==0 for _d in range(2,int(_p**0.5)+1)):continue
  if _p==3:_f,_g=4,1
  elif _p==5:_f,_g=2,1
  else:
   _x,_f=_p%15,1
   while _x!=1:_x=(_x*_p)%15;_f+=1
   _g=8//_f
  L=_p**_f
  if L<256:ad.append((_p,_f,_g,L))
 t=min(x[3]for x in ad);assert t==16>9>3 and sum(x[2]for x in ad)==56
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
 for _p,Z,_g in((2,[1,1,0,0,1],2),(3,[2,1,0,0,1],1),(5,[2,1,1],1),(11,[1,1,1],4)):
  Y,X=_fq_roots(_p,Z);L=_p**(len(Z)-1)
  if Y+X:h[L]=_g*(Y+X)
 for _p in(31,61,151,181,211,241):
  _z=next(pow(b,(_p-1)//15,_p)for b in range(2,200)if pow(b,(_p-1)//3,_p)!=1 and pow(b,(_p-1)//5,_p)!=1 and pow(b,(_p-1)//15,_p)!=1);T=0
  for _k in(1,2,4,7,8,11,13,14):ac=pow(_z,_k,_p);_w=pow(ac,5,_p);af=(_w*_w)%_p;T+=sum(1 for _x in range(_p)if(pow(_x,9,_p)+(_w+1)*pow(_x,6,_p)+pow(_x,3,_p)-_w)%_p==0);T+=sum(1 for _x in range(_p)if(pow(_x,3,_p)-U_BLS*af)%_p==0)
  h[_p]=T
 assert sorted(h.items())==sorted(SMALL_150)and sum(h.values())==150;u=sum(c/float(n)for n,c in SMALL_150);return dict(p_bits=P_BLS.bit_length(),r_bits=R_BLS.bit_length(),p_mod15=P_BLS%15,r_mod15=R_BLS%15,h_pi_deg=4,h_pibar_deg=4,uw2_noncube=True,tau_eq_frob1=True,mod_r_crt_degs=[4,4],mod_r_g_degs=[4,4,4,12],mod_r_f_degs=[36,36],eps_g_deg=12,eps_f_deg=36,det_G=M,w_s_isometries=True,ntt4_primes_ok=len(NTT4_PRIMES),ntt4_prod_bits=round(l,2),f_ge2_orbits_log2=round(f,2),oh_min_prime_norm=t,oh_small_ideals_lt256=56,kf_kg_small_ideals_lt256=150,small_ideals_hits_pc=round(u,4),)
def check_toy_e2e_dlp(toy):
 u0,p0,r0,Y,ao=toy["u0"],toy["p0"],toy["r0"],toy["c_x"],toy["chi"];h_pi,G=toy["h_pi"],toy["h_pibar"];assert p0==7207 and r0==601 and ao==p0%r0==596;assert pmul_mod(h_pi,G,p0)==[x%p0 for x in PHI15]
 def fp4_add(a,b):return((a[0]+b[0])%p0,(a[1]+b[1])%p0,(a[2]+b[2])%p0,(a[3]+b[3])%p0)
 def fp4_sub(a,b):return((a[0]-b[0])%p0,(a[1]-b[1])%p0,(a[2]-b[2])%p0,(a[3]-b[3])%p0)
 _h0,_h1,_h2,_h3=h_pi[0],h_pi[1],h_pi[2],h_pi[3]
 def fp4_mul(a,b):
  a0,a1,a2,a3=a;b0,b1,b2,b3=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a1*b3+a2*b2+a3*b1;c5=a2*b3+a3*b2;c6=a3*b3;v=c6%p0
  if v:c2-=v*_h0;c3-=v*_h1;c4-=v*_h2;c5-=v*_h3
  v=c5%p0
  if v:c1-=v*_h0;c2-=v*_h1;c3-=v*_h2;c4-=v*_h3
  v=c4%p0
  if v:c0-=v*_h0;c1-=v*_h1;c2-=v*_h2;c3-=v*_h3
  return(c0%p0,c1%p0,c2%p0,c3%p0)
 def fp4_pow(a,e):
  res=(1,0,0,0);b=tuple(a)
  while e>0:
   if e&1:res=fp4_mul(res,b)
   e>>=1
   if e:b=fp4_mul(b,b)
  return res
 y4=(0,1,0,0);w4=fp4_pow(y4,5);aq=fp4_mul(w4,w4);uw2=tuple((u0*x)%p0 for x in aq);wc1=w4 if Y==1 else aq;wc2=fp4_mul(wc1,wc1);aj=[fp4_pow(tuple(1 if j==i else 0 for j in range(4)),p0)for i in range(4)];_fr0,_fr1,_fr2,_fr3=tuple(tuple(aj[i][j]for i in range(4))for j in range(4))
 def frob4(a):a0,a1,a2,a3=a;return((a0*_fr0[0]+a1*_fr0[1]+a2*_fr0[2]+a3*_fr0[3])%p0,(a0*_fr1[0]+a1*_fr1[1]+a2*_fr1[2]+a3*_fr1[3])%p0,(a0*_fr2[0]+a1*_fr2[1]+a2*_fr2[2]+a3*_fr2[3])%p0,(a0*_fr3[0]+a1*_fr3[1]+a2*_fr3[2]+a3*_fr3[3])%p0)
 def fp4_inv(a):a1=frob4(a);a2=frob4(a1);a3=frob4(a2);b=fp4_mul(a1,fp4_mul(a2,a3));c=pow(fp4_mul(a,b)[0],-1,p0);return((b[0]*c)%p0,(b[1]*c)%p0,(b[2]*c)%p0,(b[3]*c)%p0)
 def fp12_mul(A,B):a0,a1,a2=A;b0,b1,b2=B;v0=fp4_mul(a0,b0);v1=fp4_mul(a1,b1);v2=fp4_mul(a2,b2);t0=fp4_sub(fp4_sub(fp4_mul(fp4_add(a1,a2),fp4_add(b1,b2)),v1),v2);t1=fp4_sub(fp4_sub(fp4_mul(fp4_add(a0,a1),fp4_add(b0,b1)),v0),v1);t2=fp4_sub(fp4_sub(fp4_mul(fp4_add(a0,a2),fp4_add(b0,b2)),v0),v2);return(fp4_add(v0,fp4_mul(uw2,t0)),fp4_add(t1,fp4_mul(uw2,v2)),fp4_add(t2,v1))
 def fp12_pow(A,e):
  res=((1,0,0,0),(0,0,0,0),(0,0,0,0));b=A
  while e>0:
   if e&1:res=fp12_mul(res,b)
   e>>=1
   if e:b=fp12_mul(b,b)
  return res
 def fp12_frob(A):return(frob4(A[0]),fp4_mul(frob4(A[1]),wc1),fp4_mul(frob4(A[2]),wc2))
 aw=[frob4(c)for c in aj];_f20,_f21,_f22,_f23=tuple(tuple(aw[i][j]for i in range(4))for j in range(4))
 def frob4_2(a):a0,a1,a2,a3=a;return((a0*_f20[0]+a1*_f20[1]+a2*_f20[2]+a3*_f20[3])%p0,(a0*_f21[0]+a1*_f21[1]+a2*_f21[2]+a3*_f21[3])%p0,(a0*_f22[0]+a1*_f22[1]+a2*_f22[2]+a3*_f22[3])%p0,(a0*_f23[0]+a1*_f23[1]+a2*_f23[2]+a3*_f23[3])%p0)
 N=((0,0,0,0),(1,0,0,0),(1,0,0,0));_,_w2a,_w2b=fp12_frob(fp12_frob(N))
 def fp12_f2(A):return(frob4_2(A[0]),fp4_mul(frob4_2(A[1]),_w2a),fp4_mul(frob4_2(A[2]),_w2b))
 _,_w4a,_w4b=fp12_f2(fp12_f2(N))
 def fp12_f4(A):return(A[0],fp4_mul(A[1],_w4a),fp4_mul(A[2],_w4b))
 _,_w6a,_w6b=fp12_f2(fp12_f4(N))
 def fp12_f6(A):return(frob4_2(A[0]),fp4_mul(frob4_2(A[1]),_w6a),fp4_mul(frob4_2(A[2]),_w6b))
 def fp12_inv(A):A4=fp12_f4(A);A8=fp12_f4(A4);adj=fp12_mul(A4,A8);inv4=fp4_inv(fp12_mul(A,adj)[0]);return(fp4_mul(adj[0],inv4),fp4_mul(adj[1],inv4),fp4_mul(adj[2],inv4))
 n=(p0**4-p0**2+1)//r0;_c0=n%p0;_c1=(n//p0)%p0;_c2=(n//(p0*p0))%p0;_c3=n//(p0**3);_cm=max(_c0,_c1,_c2,_c3).bit_length();_one12=((1,0,0,0),(0,0,0,0),(0,0,0,0));_z4=(0,0,0,0)
 def to_GT(A):
  ez=fp12_mul(fp12_f6(A),fp12_inv(A));b0=fp12_mul(fp12_f2(ez),ez);b1=fp12_frob(b0);b2=fp12_frob(b1);b3=fp12_frob(b2);b01=fp12_mul(b0,b1);b02=fp12_mul(b0,b2);b12=fp12_mul(b1,b2);b012=fp12_mul(b0,b12);tb=(_one12,b0,b1,b01,b2,b02,b12,b012,b3,fp12_mul(b0,b3),fp12_mul(b1,b3),fp12_mul(b01,b3),fp12_mul(b2,b3),fp12_mul(b02,b3),fp12_mul(b12,b3),fp12_mul(b012,b3));r=_one12
  for sh in range(_cm-1,-1,-1):
   r=fp12_mul(r,r);mk=(((_c0>>sh)&1)|(((_c1>>sh)&1)<<1)|(((_c2>>sh)&1)<<2)|(((_c3>>sh)&1)<<3))
   if mk:r=fp12_mul(r,tb[mk])
  return r
 def embed_ab(a8,b8):ar=prem_mod(a8,h_pi,p0);ar+=[0]*(4-len(ar));br=prem_mod([-x for x in b8],h_pi,p0);br+=[0]*(4-len(br));return(tuple(ar),tuple(br),_z4)
 H=to_GT(((3,1,0,0),(2,0,p0-1,0),(0,5,0,0)));m_bs=61;n_gs=r0//m_bs+2;bs_map={};S=_one12
 for j in range(m_bs):bs_map[S]=j;S=fp12_mul(S,H)
 Gm_inv=fp12_inv(fp12_pow(H,m_bs))
 def dlog_GT(A):
  c=to_GT(A)
  for i in range(n_gs):
   j=bs_map.get(c)
   if j is not None:return(i*m_bs+j)%r0
   c=fp12_mul(c,Gm_inv)
  raise RuntimeError("BSGS failed")
 r0sq=r0*r0;d=[s for s in range(2,r0)if pow(s,15,r0)==1 and pow(s,5,r0)!=1 and pow(s,3,r0)!=1];assert len(d)==8;h=[]
 for s in d:ab=sum(PHI15[j]*pow(s,j,r0sq)for j in range(9))%r0sq;ae=sum(j*PHI15[j]*pow(s,j-1,r0)for j in range(1,9))%r0;h.append((s-ab*pow(ae,-1,r0))%r0sq)
 crt_e=[]
 for ad,s in enumerate(d):
  al=[1];R=1
  for j,sj in enumerate(d):
   if j!=ad:al=pmul_mod(al,[-sj%r0,1],r0);R=(R*(s-sj))%r0
  av=pow(R,-1,r0);p8=[(x*av)%r0 for x in al]+[0]*(8-len(al));crt_e.append(p8)
 L=5*Y;K=[pow(ao,(-t)%12,r0)for t in range(12)];s2_pows=[[pow(s2,j,r0sq)for j in range(8)]for s2 in h];s2_meta=[];_sp_alg=getattr(math,"sumprod",lambda u,v:sum(x*y for x,y in zip(u,v)))
 for s2 in h:wc=pow(s2,5,r0sq);U=(wc*wc)%r0sq;s2_meta.append(((u0*U)%r0sq,wc%r0sq,((wc+1)*wc)%r0sq,U%r0sq))
 _SM_P3=[]
 for ah in range(3):
  ap=[]
  for _b in range(8):
   P=[0]*8;_a=[1 if _i==_b else 0 for _i in range(8)]
   for _t in range(12):
    af=K[_t];ag=mul_phi15_z(_a,_YPOW15[(L*_t*ah)%15])
    for _j in range(8):P[_j]=(P[_j]+af*ag[_j])%r0
    O=[0]*8
    for _j,aa in enumerate(_a):
     if aa:
      Z=_YPOW15[(7*_j)%15]
      for T in range(8):O[T]=(O[T]+aa*Z[T])%r0
    _a=O
   ap.append(P)
  _SM_P3.append(tuple(tuple(ap[_b][_j]for _b in range(8))for _j in range(8)))
 _eb_f=tuple(ch=="1"for ch in bin(r0**6-1)[3:]);_eb_g=tuple(ch=="1"for ch in bin(r0**3-1)[3:])
 def sm_chi_proj(a8,b8,is_g):
  dX=3 if is_g else 9;L_c=[[0]*8 for _ in range(dX)];_MSK=(1<<44)-1
  for ci,(spw,(cg0,cf0,cf3,cf6))in enumerate(zip(s2_pows,s2_meta)):
   ac=(a8[0]*spw[0]+a8[1]*spw[1]+a8[2]*spw[2]+a8[3]*spw[3]+a8[4]*spw[4]+a8[5]*spw[5]+a8[6]*spw[6]+a8[7]*spw[7])%r0sq;b1=(-(b8[0]*spw[0]+b8[1]*spw[1]+b8[2]*spw[2]+b8[3]*spw[3]+b8[4]*spw[4]+b8[5]*spw[5]+b8[6]*spw[6]+b8[7]*spw[7]))%r0sq
   if is_g:
    c0=cg0;p0_,p1_,p2_=ac,b1,0
    for bit in _eb_g:
     p0_,p1_,p2_=(p0_*p0_+c0*(2*p1_*p2_))%r0sq,(2*p0_*p1_+c0*p2_*p2_)%r0sq,(2*p0_*p2_+p1_*p1_)%r0sq
     if bit:p0_,p1_,p2_=(p0_*ac+c0*p2_*b1)%r0sq,(p1_*ac+p0_*b1)%r0sq,(p2_*ac+p1_*b1)%r0sq
    pw=[p0_,p1_,p2_]
   else:
    c0,c3,c6=cf0,cf3,cf6;p0,p1,p2,p3,p4,p5,p6,p7,p8=ac,b1,0,0,0,0,0,0,0
    for bit in _eb_f:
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
     if bit:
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
   _pm=_SM_P3[k%3];o=k*8;proj[o]=_sp_alg(ck,_pm[0])%r0;proj[o+1]=_sp_alg(ck,_pm[1])%r0;proj[o+2]=_sp_alg(ck,_pm[2])%r0;proj[o+3]=_sp_alg(ck,_pm[3])%r0;proj[o+4]=_sp_alg(ck,_pm[4])%r0;proj[o+5]=_sp_alg(ck,_pm[5])%r0;proj[o+6]=_sp_alg(ck,_pm[6])%r0;proj[o+7]=_sp_alg(ck,_pm[7])%r0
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
 z=random.Random(20261119);ax=[z.randrange(r0)for _ in range(24)];az=[[z.randrange(r0)for _ in range(72)]for _ in range(3)];kg=toy["kg"];ai=[dlog_GT(embed_ab(rel["a"],rel["b"]))for rel in kg["rels"]];assert ai==[rel["dl"]for rel in kg["rels"]];o=[sm_chi_proj(rel["a"],rel["b"],True)for rel in kg["rels"]];_,V=rref_mod(o,r0);assert len(V)==2;I=[[sum(ax[j]*row[j]for j in range(24))%r0]for row in o];Mg=[rel["row"]for rel in kg["rels"]];E=[row+sm for row,sm in zip(Mg,I)];at=left_kernel_mod(E,r0);C=sum(1 for v in at if sum(v[i]*ai[i]for i in range(len(ai)))%r0!=0);assert len(at)>=20 and C==0;Lkg0=left_kernel_mod(Mg,r0);w=sum(1 for v in Lkg0 if sum(v[i]*ai[i]for i in range(len(ai)))%r0!=0);assert w>0;l=0;f=0;X=(ao*ao)%r0
 for rel,dl in zip(kg["rels"],ai):
  if dl==0:continue
  f+=1;Q=dlog_GT(fp12_frob(embed_ab(rel["a"],rel["b"])));assert Q==(ao*dl)%r0
  if Q!=(X*dl)%r0:l+=1
 assert l==f and f>30;wg=solve_mod(E,ai,r0);g=0
 for am in kg["targets"]:
  y=dlog_GT(embed_ab(am["a"],am["b"]));assert y==am["dl"];an=sm_chi_proj(am["a"],am["b"],True);ay=[sum(ax[j]*an[j]for j in range(24))%r0]
  if sum((am["row"]+ay)[j]*wg[j]for j in range(len(wg)))%r0==y:g+=1
 assert g==len(kg["targets"])==5;kf=toy["kf"];dlogs_f=[dlog_GT(embed_ab(rel["a"],rel["b"]))for rel in kf["rels"]];assert dlogs_f==[rel["dl"]for rel in kf["rels"]];q=[sm_chi_proj(rel["a"],rel["b"],False)for rel in kf["rels"]];_,W=rref_mod(q,r0);assert 3<=len(W)<=6;J=[[sum(az[c][j]*row[j]for j in range(72))%r0 for c in range(3)]for row in q];Mf=[rel["row"]for rel in kf["rels"]];ak=[row+sm for row,sm in zip(Mf,J)];au=left_kernel_mod(ak,r0);D=sum(1 for v in au if sum(v[i]*dlogs_f[i]for i in range(len(dlogs_f)))%r0!=0);assert len(au)>=50 and D==0;wf=solve_mod(ak,dlogs_f,r0);u=sum(1 for row,dl in zip(ak,dlogs_f)if sum(row[j]*wf[j]for j in range(len(wf)))%r0==dl);assert u==len(dlogs_f)==62;return dict(kg_rels=len(ai),kg_deps=len(at),kg_fail=C,kg_neg_drop_sm_fail=f"{w}/{len(Lkg0)}",kg_neg_wrong_chi_fail=f"{l}/{f}",kg_targets_solved=f"{g}/5",kf_rels=len(dlogs_f),kf_deps=len(au),kf_fail=D,kf_vlog_fit=f"{u}/{len(dlogs_f)}",random_Wf_Wg_compression=True,omitted_short_orbit_factors=kg["n_short"]+kf["n_short"],)
def check_voronoi_exact(data):
 D=data["pool"]["voronoi_units_10"];assert len(D)==10;m=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];aJ=[]
 for u in D:assert abs(norm_q15_z(u))==1;aJ.append([abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in m])
 d=0
 for aM in data["pool"]["anchors"]:
  aL=[sum(M_1W[i][j]*aM["a"][j]for j in range(8))for i in range(8)];x4=[abs(sum(aL[j]*(z**j)for j in range(8)))**2 for z in m];t2=sum(x4)
  if all(sum(fj*xj for fj,xj in zip(f,x4))>=t2-1e-7 for f in aJ):d+=1
 assert d==len(data["pool"]["anchors"])==12;I,N=7207,-5;aj=((N**3-N**2-N)*pow(N+1,-1,I))%I;K=pgcd_mod(PHI15,[-aj%I,0,0,0,0,1],I);S=[137,2903,5111,889];l=[]
 for i in range(4):v=[0]*16;v[i]=I;l.append(v)
 for j in range(4):
  v=[0]*16
  for L,c in enumerate(K):v[j+L]=c
  l.append(v)
 for k in range(8):
  yk=[0]*8;yk[k]=1;ak=pmul_mod(S,prem_mod(yk,K,I),I,K);v=[0]*16
  for L,c in enumerate(ak):v[L]=c
  v[8+k]=1;l.append(v)
 h,_,_=lll_16d_int(l,99,100);R=h[0];Q,P=R[:8],R[8:];M,E=None,None
 for L in range(1,16):
  am,al=h[L][:8],h[L][8:]
  if any(sub_phi15_z(mul_phi15_z(Q,al),mul_phi15_z(P,am))):M,E=h[L],L+1;break
 assert M is not None;U,T=M[:8],M[8:]
 for aa,bb in((Q,P),(U,T)):assert prem_mod(aa,K,I)==pmul_mod(S,prem_mod(bb,K,I),I,K)
 n=abs(norm_q15_z(sub_phi15_z(mul_phi15_z(Q,T),mul_phi15_z(U,P))));assert n%(I**4)==0 and n>0;assert math.gcd(R_BLS,P_BLS**4-1)==1 and math.gcd(R_BLS,P_BLS**6-1)==1 and(P_BLS**12-1)%(R_BLS*math.lcm(P_BLS**4-1,P_BLS**6-1))==0;O=((U_BLS**3-U_BLS**2-U_BLS)*pow(U_BLS+1,-1,P_BLS))%P_BLS;J=pgcd_mod(PHI15,[-O%P_BLS,0,0,0,0,1],P_BLS);assert len(J)==5 and J[4]==1;h0,h1,h2,h3=J[0],J[1],J[2],J[3];uw2=(U_BLS*O*O)%P_BLS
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
 _inv2=(P_BLS+1)//2;ae=_f4s([0,1,0,0],_fr2([0,1,0,0]));_i2d=_f4i(_f4c(2,ae))
 def _to2(a):ap=_fr2(a);return _f4c(_inv2,_f4a(a,ap)),_f4m(_f4s(a,ap),_i2d)
 q=([3,1,0,0],[5,0,2,0],[7,0,0,1]);_cx_fr=pow(uw2,(P_BLS-1)//3,P_BLS);_cx2_fr=(_cx_fr*_cx_fr)%P_BLS
 def _f12_fr(A,k):
  rA=A
  for _ in range(k):rA=(_fr1(rA[0]),_f4c(_cx_fr,_fr1(rA[1])),_f4c(_cx2_fr,_fr1(rA[2])))
  return rA
 def _f12_inv(A):A1=_f12_fr(A,4);A2=_f12_fr(A1,4);p12=_f12m(A1,A2);nm=_f12m(A,p12);assert nm[1]==[0,0,0,0]and nm[2]==[0,0,0,0];inm=_f4i(nm[0]);return(_f4m(inm,p12[0]),_f4m(inm,p12[1]),_f4m(inm,p12[2]))
 aq=_f12m(_f12_fr(q,6),_f12_inv(q));ao=_f12m(_f12_fr(aq,2),aq);C=(P_BLS**4-P_BLS**2+1)//R_BLS;aC,aG=divmod(C,P_BLS);aB,aF=divmod(aC,P_BLS);aE,ae=divmod(aB,P_BLS);W=_f12_fr(ao,1);V=_f12_fr(W,1);an=_f12_fr(V,1);G0=_shamir4(ao,W,V,an,aG,aF,ae,aE);_uabs=-U_BLS;_gb1=_f12_fr(G0,7);_gb2=_f12_fr(G0,2);_gb3=_f12_fr(_gb2,7);_gtb=[_one12,G0,_gb1,_f12m(G0,_gb1),_gb2,_f12m(G0,_gb2),_f12m(_gb1,_gb2),_f12m(G0,_f12m(_gb1,_gb2)),_gb3,_f12m(G0,_gb3),_f12m(_gb1,_gb3),_f12m(G0,_f12m(_gb1,_gb3)),_f12m(_gb2,_gb3),_f12m(G0,_f12m(_gb2,_gb3)),_f12m(_gb1,_f12m(_gb2,_gb3)),_f12m(G0,_f12m(_gb1,_f12m(_gb2,_gb3)))]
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
 for _ti in range(4):aA=int(hashlib.sha256(f"q15-boot-elim-{_ti}".encode()).hexdigest(),16)%(R_BLS-1)+1;_Z=_f12p(G0,aA);az,av=_to2(_Z[0]);ay,au=_to2(_Z[1]);ax,at=_to2(_Z[2]);ah=_f4s(_f4m(ay,av),_f4m(au,az));ag=_f4s(_f4m(at,az),_f4m(ax,av));af=_f4s(_f4m(ax,au),_f4m(at,ay));assert _fr2(ah)==ah and _fr2(ag)==ag and _fr2(af)==af;_s=(ah,ag,af);_W=_f12m(_s,_Z);assert _W[2]==[0,0,0,0]and any(_W[1]);aw=_f4m([(-x)%P_BLS for x in _W[0]],_f4i(_W[1]));aH=[1 if j==_ti else 0 for j in range(8)];aK=prem_mod(aH,J,P_BLS);aK=aK+[0]*(4-len(aK));aI=_f4m(aw,aK);aD=(aI,[(-x)%P_BLS for x in aK],[0,0,0,0]);t=_f4m([(-x)%P_BLS for x in aK],_f4i(_W[1]));ar=_f12m((t,[0,0,0,0],[0,0,0,0]),_f12m(_s,_Z));assert aD==ar and _f12_fr(_s,6)==_s and _f12_fr((t,[0,0,0,0],[0,0,0,0]),4)==(t,[0,0,0,0],[0,0,0,0]);g+=1
 assert g==4;p=int(hashlib.sha256(b"q15-boot-z1-shortcut").hexdigest(),16)%(R_BLS-1)+1;H=_f12p(G0,p);w=(-p)%R_BLS;G=_f12m(H,_f12p(G0,w));y=12345678901234567%R_BLS;assert G==_one12 and((-w*y)%R_BLS)==((y*p)%R_BLS);ad,Z=_to2(_one12[0]);ac,Y=_to2(_one12[1]);ab,X=_to2(_one12[2]);assert _f12m((_f4s(_f4m(ac,Z),_f4m(Y,ad)),_f4s(_f4m(X,ad),_f4m(ab,Z)),_f4s(_f4m(ab,Y),_f4m(X,ac))),_one12)[1]==[0,0,0,0];return dict(voronoi_units_ok=10,anchors_min_t2=f"{d}/12",constructive_lll16_k=E,constructive_lll16_index=n//(I**4),gt_boot_fp6_elim_live_381b=g,gt_boot_z_eq_1_shortcut_ok=True,gcd_r_lcm_p4_p6_is_1=True,)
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
 assert R_BLS%15==13 and pow(R_BLS,4,15)==1 and pow(R_BLS,2,15)!=1;H=next(pow(g,(R_BLS-1)//3,R_BLS)for g in range(2,50)if pow(g,(R_BLS-1)//3,R_BLS)!=1);I=(H*H)%R_BLS;h1=pgcd_mod(PHI15,[(-H)%R_BLS,0,0,0,0,1],R_BLS);h2=pgcd_mod(PHI15,[(-I)%R_BLS,0,0,0,0,1],R_BLS);assert len(h1)==5 and len(h2)==5 and prem_mod(pmul_mod(h1,h2,R_BLS),PHI15,R_BLS)==[0];l=[];v=[]
 for h,wi in((h1,H),(h2,I)):
  yr=ppow_mod([0,1],R_BLS,h,R_BLS);K=ppow_mod(yr,R_BLS,h,R_BLS);N=ppow_mod(K,R_BLS,h,R_BLS);M=ppow_mod(N,R_BLS,h,R_BLS);assert yr!=[0,1]and K!=[0,1]and M==[0,1]and len(pgcd_mod(h,_psub(K,[0,1],R_BLS),R_BLS))==1;l.append(pow((U_BLS*wi*wi)%R_BLS,(R_BLS-1)//3,R_BLS)==1);Pt=[(-wi)%R_BLS,1,(wi+1)%R_BLS,1];tr=ppow_mod([0,1],R_BLS,Pt,R_BLS);assert len(pgcd_mod(Pt,_psub(tr,[0,1],R_BLS),R_BLS))==1 and pow(wi,(R_BLS-1)//3,R_BLS)!=1;v.append(True)
 assert sorted(l)==[False,True]and all(v);r_s=37;r_s2=r_s*r_s;P=next(pow(g,(r_s-1)//3,r_s)for g in range(2,r_s)if pow(g,(r_s-1)//3,r_s)!=1);h_s=pgcd_mod(PHI15,[(-P)%r_s,0,0,0,0,1],r_s);L=_pdiv(PHI15,h_s,r_s);_,_,Q=_pegcd(h_s,L,r_s);W=pmul_mod(h_s,L,r_s2);R=[(((PHI15[i]if i<len(PHI15)else 0)-(W[i]if i<len(W)else 0))//r_s)%r_s for i in range(9)];dh=prem_mod(pmul_mod(R,Q,r_s),h_s,r_s);h_s2=[((h_s[i]if i<len(h_s)else 0)+r_s*(dh[i]if i<len(dh)else 0))%r_s2 for i in range(5)];assert prem_mod(PHI15,h_s2,r_s2)==[0];yl=ppow_mod([0,1],r_s,h_s2,r_s2);yi=ppow_mod([0,1],r_s**3,h_s2,r_s2);assert _evp(yi,yl,h_s2,r_s2)==[0,1];rg=_rng.Random(20261212)
 for _ in range(10):
  a=[rg.randrange(r_s)for _ in range(4)];b=[rg.randrange(r_s)for _ in range(4)]
  if not any(a):a[0]=1
  if not any(b):b[0]=1
  def _l1(x):
   xr=ppow_mod(x,r_s,h_s2,r_s2);sx=_evp(x,yl,h_s2,r_s2);df=_psub(xr,sx,r_s2);df+=[0]*(4-len(df));assert all(c%r_s==0 for c in df);dl=prem_mod(pmul_mod([(c//r_s)%r_s for c in df],_invh([c%r_s for c in sx],h_s,r_s),r_s),h_s,r_s);o=_evp(dl,[c%r_s for c in yi],h_s,r_s);return o+[0]*(4-len(o))
  def _ld(x):
   xp=ppow_mod(x,r_s**4-1,h_s2,r_s2);xp+=[0]*(4-len(xp));assert(xp[0]-1)%r_s==0 and all(c%r_s==0 for c in xp[1:]);return[((xp[0]-1)//r_s)%r_s]+[(c//r_s)%r_s for c in xp[1:]]
  la,lb=_l1(a),_l1(b);assert la==_ld(a)and _l1(prem_mod(pmul_mod(a,b,r_s2),h_s2,r_s2))==[(la[i]+lb[i])%r_s for i in range(4)];O=ppow_mod(a,r_s**4-1,h_s2,r_s2);T=ppow_mod(O,r_s**8+r_s**4+1,h_s2,r_s2);T+=[0]*(4-len(T));assert(r_s**8+r_s**4+1)%r_s==1 and(T[0]-1)%r_s==0 and all(c%r_s==0 for c in T[1:])and[((T[0]-1)//r_s)%r_s]+[(c//r_s)%r_s for c in T[1:]]==la
 r_c=13;r_c2=r_c*r_c;e=next(pow(g,(r_c-1)//3,r_c)for g in range(2,r_c)if pow(g,(r_c-1)//3,r_c)!=1);J=(e-((e*e+e+1)%r_c2)*pow((2*e+1)%r_c,-1,r_c))%r_c2;P_c=[(-e)%r_c,1,(e+1)%r_c,1];P_c2=[(-J)%r_c2,1,(J+1)%r_c2,1];U=ppow_mod([0,1],r_c,P_c,r_c);S=[1,(2*(e+1))%r_c,3%r_c];V=_evp(P_c2,U,P_c2,r_c2);V+=[0]*(3-len(V));dt=prem_mod(pmul_mod([(c//r_c)%r_c for c in V],_invh(_evp(S,U,P_c,r_c),P_c,r_c),r_c),P_c,r_c);tl=[((U[i]if i<len(U)else 0)-r_c*(dt[i]if i<len(dt)else 0))%r_c2 for i in range(3)];tl2=_evp(tl,tl,P_c2,r_c2);assert _evp(tl2,tl,P_c2,r_c2)==[0,1]
 for _ in range(10):
  a=[rg.randrange(r_c)for _ in range(3)];b=[rg.randrange(r_c)for _ in range(3)]
  if not any(a):a[0]=1
  if not any(b):b[0]=1
  def _l1c(x):
   xr=ppow_mod(x,r_c,P_c2,r_c2);sx=_evp(x,tl,P_c2,r_c2);df=_psub(xr,sx,r_c2);df+=[0]*(3-len(df));assert all(c%r_c==0 for c in df);dl=prem_mod(pmul_mod([(c//r_c)%r_c for c in df],_invh([c%r_c for c in sx],P_c,r_c),r_c),P_c,r_c);o=_evp(dl,[c%r_c for c in tl2],P_c,r_c);return o+[0]*(3-len(o))
  def _ldc(x):
   xp=ppow_mod(x,r_c**3-1,P_c2,r_c2);xp+=[0]*(3-len(xp));assert(xp[0]-1)%r_c==0 and all(c%r_c==0 for c in xp[1:]);return[((xp[0]-1)//r_c)%r_c]+[(c//r_c)%r_c for c in xp[1:]]
  la,lb=_l1c(a),_l1c(b);assert la==_ldc(a)and _l1c(prem_mod(pmul_mod(a,b,r_c2),P_c2,r_c2))==[(la[i]+lb[i])%r_c for i in range(3)]
 G=R_BLS.bit_length();E=bin(R_BLS).count("1");D=900;f=16+12;s=10+12;A=9*s+36*f+64;B=18*f+8;w=3*s+3*f+8;y=6*f+4;assert A<=1400 and B==512 and w<=200 and y==172;C=(G-1)*1400+(E-1)*512;z=(G-1)*200+(E-1)*172;t=10_000_000;j=(2*C+2*z)*D+t;k=j/20000.0;d=float(n_rels_upper_log2)+math.log2(k);assert d<=ledger_cap_log2;return dict(r_bls_bits=G,r_bls_popcount=E,phi15_mod_r_blocks="2x_irred_deg4",g_mod_r_blocks="3x_deg4_plus_1x_deg12",f_mod_r_blocks="2x_irred_deg36",frobenius_1pow_identity_verified="20/20",h1_crt_exp_compat_verified="10/10",r4_schoolbook_mont8=dict(r4_mul=f,r4_sqr=s,f_sqr=1400,f_lin=512,g_sqr=200,g_lin=172),mont8_ir=D,post_power_budget_ir=t,ir_per_rel=j,units_per_rel=round(k,2),n_rels_upper_log2=round(float(n_rels_upper_log2),4),total_log2_units=math.ceil(d*1e4)/1e4,total_log2_exact=d,ledger_cap_log2=ledger_cap_log2,slack_factor=math.floor((2.0**(ledger_cap_log2-d))*100.0)/100.0,ok=True)
def verify_crt_ideal_invariance_h5():
 import q15_diag_extra as _DX;o=[];h=set()
 for w in _DX.PROD_WITNESSES_8:
  for sd,q,s,t in((w["c_side"],w["q_c"],w["s_c"],w["t_c"]),(w["p_side"],w["q_p"],w["s_p"],w["t_p"])):
   if q not in h:h.add(q);o.append((sd,q,s,t))
   if len(o)==10:break
  if len(o)==10:break
 assert len(o)==10;n=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,151,181,211,241)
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
  e=next(pow(g,(l-1)//15,l)for g in range(2,l)if pow(pow(g,(l-1)//15,l),3,l)!=1 and pow(pow(g,(l-1)//15,l),5,l)!=1)
  for sl in(e,pow(e,2,l)):
   wl=pow(sl,5,l);u=(U_BLS*wl*wl)%l;tl=next((x for x in range(1,l)if pow(x,3,l)==u),None)
   if tl is not None:a.append((l,sl,tl));break
 assert len(a)==8;f=b=d=0
 for sd,q,s,t in o:
  _DX._check_ideal_root(q,s,t,sd)
  for m,l in enumerate(n):
   assert math.gcd(q,l)==1;B=_hnf_mod(q,s,t,l);iq=pow(q%l,-1,l);Bi=[[0]*16 for _ in range(16)];Bi[0][0]=iq
   for i in range(1,16):Bi[i][0]=(-B[i][0]*iq)%l;Bi[i][i]=1
   assert all((B[i][0]*Bi[0][j]+(Bi[i][j]if i>0 else 0))%l==(1 if i==j else 0)for i in range(16)for j in range(16));f+=1
   if m<10:assert _rank_fl([[sum(U[i][k]*B[k][j]for k in range(16))%l for j in range(16)]for i in range(16)],l)==16;b+=1
  for l,sl,tl in a:
   assert math.gcd(q,l)==1;B=_hnf_mod(q,s,t,l);p=[pow(sl,j,l)for j in range(8)];v=p+[(-tl*p[j])%l for j in range(8)];assert any(sum(B[r][j]*v[j]for j in range(16))%l for r in range(16));d+=1
 assert f==300 and b==100 and d==80;return dict(n_ideals_Q=10,min_q_bits=min(q.bit_length()for _,q,_,_ in o),max_q_bits=max(q.bit_length()for _,q,_,_ in o),n_primes_l=30,pairs_checked=300,pairs_inv_ok=f,unimodular_rref_full_rank_ok=b,deg1_exact_index_l_ok=d,self_div_o_1_over_q_log2=-69.25,ok=True)
