import itertools;from decimal import Decimal,localcontext;_PI50=Decimal("3.14159265358979323846264338327950288419716939937510")
def _d_cos_sin(x):
 with localcontext()as ctx:
  ctx.prec=56;a=Decimal(2)*_PI50;x=x%a;x2=x*x;tc,ts=Decimal(1),x;sc,ss=tc,ts
  for k in range(1,45):
   tc=-tc*x2/Decimal((2*k-1)*(2*k));ts=-ts*x2/Decimal((2*k)*(2*k+1));sc+=tc;ss+=ts
   if abs(tc)<Decimal("1e-53")and abs(ts)<Decimal("1e-53"):break
  return+sc,+ss
def _d_exp(x):
 with localcontext()as ctx:
  ctx.prec=56;s=0;ax=abs(x)
  while ax>Decimal("0.25"):
   ax/=2;s+=1
  y=x/Decimal(1<<s);term=Decimal(1);tot=term
  for k in range(1,60):
   term=term*y/Decimal(k);tot+=term
   if abs(term)<Decimal("1e-53"):break
  for _ in range(s):tot*=tot
  return+tot
def _d_ln(v):
 with localcontext()as ctx:
  ctx.prec=56;assert v>0;k2=0;x=v
  while x>Decimal("1.4"):
   x/=2;k2+=1
  while x<Decimal("0.7"):
   x*=2;k2-=1
  def _ln_near1(z):
   t=(z-1)/(z+1);t2=t*t;p=t;s=t
   for j in range(1,90):
    p*=t2;term=p/Decimal(2*j+1);s+=term
    if abs(term)<Decimal("1e-53"):break
   return Decimal(2)*s
  ln2=_ln_near1(Decimal(2));return+(_ln_near1(x)+Decimal(k2)*ln2)
_PL=[]
with localcontext()as _ctx:
 _ctx.prec=56
 for _k in(1,7,4,2):
  _ang=Decimal(2)*_PI50*Decimal(_k)/Decimal(15);_PL.append([_d_cos_sin(_ang*Decimal(j))for j in range(8)])
def sq_norms(u):
 with localcontext()as ctx:
  ctx.prec=56;out=[]
  for k in range(4):
   re=sum(Decimal(u[j])*_PL[k][j][0]for j in range(8));im=sum(Decimal(u[j])*_PL[k][j][1]for j in range(8));out.append(+(re*re+im*im))
  return out
def logs(u):
 with localcontext()as ctx:
  ctx.prec=56;return[+(Decimal("0.5")*_d_ln(x))for x in sq_norms(u)]
def _solve3(A,b):
 with localcontext()as ctx:
  ctx.prec=56
  def d(M):
   return(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
  D=d(A)
  if abs(D)<Decimal("1e-35"):return None
  out=[]
  for i in range(3):
   M=[row[:]for row in A]
   for r in range(3):M[r][i]=b[r]
   out.append(+(d(M)/D))
  return out
def _unit_inv(u,mul,y_pow):
 def gal(c,m):
  out=[0]*8
  for j,cj in enumerate(c):
   if cj:
    yp=y_pow((j*m)%15)
    for i in range(8):out[i]+=cj*yp[i]
  return out
 acc=[1]+[0]*7
 for m in(2,4,7,8,11,13,14):acc=mul(acc,gal(u,m))
 p=mul(u,acc)
 if p==[1]+[0]*7:return acc
 assert p==[-1]+[0]*7;return[-x for x in acc]
def _unit_pow(u,u_inv,e,mul):
 base=u if e>=0 else u_inv;e=abs(e);res=[1]+[0]*7
 while e:
  if e&1:res=mul(res,base)
  e>>=1
  if e:base=mul(base,base)
 return res
def _assert_exact_in_basis(target,basis_u,basis_inv,co,mul,y_pow):
 es=[int(x.to_integral_value())for x in co];prod=[1]+[0]*7
 for u,ui,e in zip(basis_u,basis_inv,es):prod=mul(prod,_unit_pow(u,ui,e,mul))
 for m in range(15):
  cand=mul(y_pow(m),prod)
  if cand==target or[-x for x in cand]==target:return es
 raise AssertionError("Unit not an exact integer combination of basis!")
def rays(units):
 with localcontext()as ctx:
  ctx.prec=56;cons=[[x-Decimal(1)for x in sq_norms(u)]for u in units]+[[Decimal(1 if i==k else 0)for k in range(4)]for i in range(4)];out=[]
  for tri in itertools.combinations(range(len(cons)),3):
   A=[];b=[]
   for t in tri:
    c=cons[t];A.append([c[0]-c[3],c[1]-c[3],c[2]-c[3]]);b.append(-c[3])
   s=_solve3(A,b)
   if s is None:continue
   X=s+[Decimal(1)-sum(s)]
   if all(sum(c[k]*X[k]for k in range(4))>=Decimal("-1e-40")for c in cons):
    if not any(max(abs(x-y)for x,y in zip(X,Y))<Decimal("1e-35")for Y in out):out.append(X)
  return out
def check(units,mul,y_pow):
 with localcontext()as ctx:
  ctx.prec=56;R=rays(units);m0=min(min(X)for X in R);assert R and m0>Decimal("0.028");d=Decimal("0.5")*_d_ln(Decimal(1)/m0);L=[logs(u)for u in units];e=None
  for tri in itertools.combinations(range(len(units)),3):
   if _solve3([L[i][:3]for i in tri],[Decimal(1),Decimal(0),Decimal(0)])is not None:
    e=tri;break
  B=[L[i]for i in e];BT=[[B[r][c]for r in range(3)]for c in range(3)];bu=[units[i]for i in e];bi=[_unit_inv(u,mul,y_pow)for u in bu]
  for u,l in zip(units,L):
   co=_solve3(BT,l[:3]);assert co is not None;_assert_exact_in_basis(u,bu,bi,co,mul,y_pow)
  lim=Decimal(3)*d;inv_rows=[_solve3(BT,[Decimal(1 if i==r else 0)for r in range(3)])for i in range(3)];cmax=[int((lim*sum(abs(inv_rows[i][r])for i in range(3))).to_integral_value())+2 for r in range(3)];g=0
  for a in range(-cmax[0],cmax[0]+1):
   for b in range(-cmax[1],cmax[1]+1):
    for c in range(-cmax[2],cmax[2]+1):
     if a==b==c==0:continue
     lam=[Decimal(a)*B[0][k]+Decimal(b)*B[1][k]+Decimal(c)*B[2][k]for k in range(4)]
     if max(lam)>d+Decimal("1e-30"):continue
     g+=1;f=[_d_exp(Decimal(2)*x)for x in lam];assert all(sum((f[k]-Decimal(1))*X[k]for k in range(4))>=Decimal("-1e-40")for X in R)
  return dict(rays=len(R),min_ray_coord=float(round(m0,6)),lam_bound=float(round(d,4)),units_tested=g,basis=list(e),exact_decimal_prec=50)
import cmath,math,random
_D3_FP_C={};_D3_FP2_C={}
def _deg3_roots_fp(c0,c1,c2,e3,p,pgcd_mod,f=1):
 _k=(c0,c1,c2,e3,p,f);_cv=_D3_FP_C.get(_k)
 if _cv is not None:return _cv
 def mul3(a0,a1,a2,b0,b1,b2):
  p0=a0*b0;p1=a0*b1+a1*b0;p2=a0*b2+a1*b1+a2*b0;p3=a1*b2+a2*b1;p4=a2*b2
  if p4:p4%=p;p3-=p4*c2;p2-=p4*c1;p1-=p4*c0
  if p3:p3%=p;p2-=p3*c2;p1-=p3*c1;p0-=p3*c0
  return p0%p,p1%p,p2%p
 def pow_x(exp):
  r0,r1,r2=1,0,0
  for bt in bin(exp)[2:]:
   p0=r0*r0;p1=2*r0*r1;p2=2*r0*r2+r1*r1;p3=2*r1*r2;p4=r2*r2
   if p4:p4%=p;p3-=p4*c2;p2-=p4*c1;p1-=p4*c0
   if p3:p3%=p;p2-=p3*c2;p1-=p3*c1;p0-=p3*c0
   r0,r1,r2=p0%p,p1%p,p2%p
   if bt=="1":
    if r2:r0,r1,r2=(-r2*c0)%p,(r0-r2*c1)%p,(r1-r2*c2)%p
    else:r0,r1,r2=0,r0,r1
  return r0,r1,r2
 def comp(g0,g1,g2,t0,t1,t2):
  s0,s1,s2=mul3(t0,t1,t2,t0,t1,t2);return(g0+g1*t0+g2*s0)%p,(g1*t1+g2*s1)%p,(g1*t2+g2*s2)%p
 if f==1:r0,r1,r2=pow_x(e3)
 else:
  a0,a1,a2=pow_x((p-1)//3);a2_0,a2_1,a2_2=mul3(a0,a1,a2,a0,a1,a2);a3_0,a3_1,a3_2=mul3(a2_0,a2_1,a2_2,a0,a1,a2);tp0,tp1,tp2=mul3(a3_0,a3_1,a3_2,0,1,0);ap0,ap1,ap2=comp(a0,a1,a2,tp0,tp1,tp2);r0,r1,r2=mul3(a0,a1,a2,ap0,ap1,ap2)
  if f==4:
   c,b,a=comp(tp0,tp1,tp2,tp0,tp1,tp2);bp0,bp1,bp2=comp(r0,r1,r2,c,b,a);r0,r1,r2=mul3(r0,r1,r2,bp0,bp1,bp2)
 r0=(r0-1)%p
 if r0==0 and r1==0 and r2==0:res=9
 elif r1==0 and r2==0:res=0
 else:res=3*(len(pgcd_mod([c0,c1,c2,1],[r0,r1,r2],p))-1)
 if p<=2000:_D3_FP_C[_k]=res
 return res
def _fq2_pow(a0,a1,e,p):
 r0,r1=1,0;b0,b1=a0,a1
 while e:
  if e&1:r0,r1=(r0*b0-r1*b1)%p,(r0*b1+r1*b0-r1*b1)%p
  e>>=1
  if e:b0,b1=(b0*b0-b1*b1)%p,(2*b0*b1-b1*b1)%p
 return r0,r1
def _deg3_roots_fp2_F(e3,p,f=2):
 _k=(e3,p,f);_cv=_D3_FP2_C.get(_k)
 if _cv is not None:return _cv
 def mul3_2(r0a,r0b,r1a,r1b,r2a,r2b,b0a,b0b,b1a,b1b,b2a,b2b):
  q0a=(r0a*b0a-r0b*b0b)%p;q0b=(r0a*b0b+r0b*b0a-r0b*b0b)%p;q1a=(r0a*b1a-r0b*b1b+r1a*b0a-r1b*b0b)%p;q1b=(r0a*b1b+r0b*b1a-r0b*b1b+r1a*b0b+r1b*b0a-r1b*b0b)%p;q2a=(r0a*b2a-r0b*b2b+r1a*b1a-r1b*b1b+r2a*b0a-r2b*b0b)%p;q2b=(r0a*b2b+r0b*b2a-r0b*b2b+r1a*b1b+r1b*b1a-r1b*b1b+r2a*b0b+r2b*b0a-r2b*b0b)%p;q3a=(r1a*b2a-r1b*b2b+r2a*b1a-r2b*b1b)%p;q3b=(r1a*b2b+r1b*b2a-r1b*b2b+r2a*b1b+r2b*b1a-r2b*b1b)%p;q4a=(r2a*b2a-r2b*b2b)%p;q4b=(r2a*b2b+r2b*b2a-r2b*b2b)%p
  if q4a or q4b:
   q3a=(q3a-(q4a-q4b))%p;q3b=(q3b-q4a)%p;q2a=(q2a-q4a)%p;q2b=(q2b-q4b)%p;q1a=(q1a-q4b)%p;q1b=(q1b+q4a-q4b)%p
  if q3a or q3b:
   q2a=(q2a-(q3a-q3b))%p;q2b=(q2b-q3a)%p;q1a=(q1a-q3a)%p;q1b=(q1b-q3b)%p;q0a=(q0a-q3b)%p;q0b=(q0b+q3a-q3b)%p
  return q0a,q0b,q1a,q1b,q2a,q2b
 ee=(p*p-1)//3 if f==4 else e3;r0a,r0b,r1a,r1b,r2a,r2b=1,0,0,0,0,0
 for bt in bin(ee)[2:]:
  q0a=r0a*r0a-r0b*r0b;q0b=2*r0a*r0b-r0b*r0b;q1a=2*(r0a*r1a-r0b*r1b);q1b=2*(r0a*r1b+r0b*r1a-r0b*r1b);q2a=2*(r0a*r2a-r0b*r2b)+r1a*r1a-r1b*r1b;q2b=2*(r0a*r2b+r0b*r2a-r0b*r2b)+2*r1a*r1b-r1b*r1b;q3a=2*(r1a*r2a-r1b*r2b);q3b=2*(r1a*r2b+r1b*r2a-r1b*r2b);q4a=r2a*r2a-r2b*r2b;q4b=2*r2a*r2b-r2b*r2b
  if q4a or q4b:q3a-=q4a-q4b;q3b-=q4a;q2a-=q4a;q2b-=q4b;q1a-=q4b;q1b+=q4a-q4b
  if q3a or q3b:q2a-=q3a-q3b;q2b-=q3a;q1a-=q3a;q1b-=q3b;q0a-=q3b;q0b+=q3a-q3b
  q0a%=p;q0b%=p;q1a%=p;q1b%=p;q2a%=p;q2b%=p
  if bt=="1":
   if q2a or q2b:r0a=(-q2b)%p;r0b=(q2a-q2b)%p;r1a=(q0a-q2a)%p;r1b=(q0b-q2b)%p;r2a=(q1a-q2a+q2b)%p;r2b=(q1b-q2a)%p
   else:r0a,r0b,r1a,r1b,r2a,r2b=0,0,q0a,q0b,q1a,q1b
  else:r0a,r0b,r1a,r1b,r2a,r2b=q0a,q0b,q1a,q1b,q2a,q2b
 if f==4:
  a2=mul3_2(r0a,r0b,r1a,r1b,r2a,r2b,r0a,r0b,r1a,r1b,r2a,r2b);a3=mul3_2(*a2,r0a,r0b,r1a,r1b,r2a,r2b);tp=mul3_2(*a3,0,0,1,0,0,0);tp2=mul3_2(*tp,*tp)
  def _sc(ca,cb,xa,xb):return(ca*xa-cb*xb)%p,(ca*xb+cb*xa-cb*xb)%p
  u0=_sc(r1a,r1b,tp[0],tp[1]);v0=_sc(r2a,r2b,tp2[0],tp2[1]);u1=_sc(r1a,r1b,tp[2],tp[3]);v1=_sc(r2a,r2b,tp2[2],tp2[3]);u2=_sc(r1a,r1b,tp[4],tp[5]);v2=_sc(r2a,r2b,tp2[4],tp2[5]);r0a,r0b,r1a,r1b,r2a,r2b=mul3_2(r0a,r0b,r1a,r1b,r2a,r2b,(r0a+u0[0]+v0[0])%p,(r0b+u0[1]+v0[1])%p,(u1[0]+v1[0])%p,(u1[1]+v1[1])%p,(u2[0]+v2[0])%p,(u2[1]+v2[1])%p,)
 z=(0,0);B=[((r0a-1)%p,r0b),(r1a,r1b),(r2a,r2b)]
 while len(B)>1 and B[-1]==z:B.pop()
 if B==[z]:res=9
 elif len(B)==1:res=0
 else:
  A=[(0,p-1),(1,0),(1,1),(1,0)]
  while B!=[z]:
   db=len(B)-1;ba,bb=B[-1];inm=pow((ba*ba-ba*bb+bb*bb)%p,-1,p);inv0=((ba-bb)*inm)%p;inv1=((-bb)*inm)%p
   while len(A)-1>=db and A!=[z]:
    aa0,aa1=A[-1];f0=(aa0*inv0-aa1*inv1)%p;f1=(aa0*inv1+aa1*inv0-aa1*inv1)%p;off=len(A)-1-db
    for i in range(db):
     bi0,bi1=B[i]
     if bi0 or bi1:
      p0=(f0*bi0-f1*bi1)%p;p1=(f0*bi1+f1*bi0-f1*bi1)%p;A[off+i]=((A[off+i][0]-p0)%p,(A[off+i][1]-p1)%p)
    A[-1]=z
    while len(A)>1 and A[-1]==z:A.pop()
   A,B=B,A
  res=3*(len(A)-1)
 if p<=2000:_D3_FP2_C[_k]=res
 return res
def verify_murphy_alpha_live(op,U_bls,primes_upto,pgcd_mod,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,rho_db):
 import math;w=y_pow_z(5);w2=mul_phi15_z(w,w);wp1=add_phi15_z(w,[1]+[0]*7);pi3=sub_phi15_z([1]+[0]*7,w);assert abs(norm_q15_z(pi3))==81
 def _m16(a,b,pl):
  r=0
  for i in range(4):
   if(b>>i)&1:r^=a<<i
  for i in range(6,3,-1):
   if(r>>i)&1:r^=pl<<(i-4)
  return r
 def _p16(a,e,pl):
  r=1
  while e:
   if e&1:r=_m16(r,a,pl)
   a=_m16(a,a,pl);e>>=1
  return r
 for pl in(0b10011,0b11001):
  yy=2;ww=_p16(yy,5,pl);y2=_m16(yy,yy,pl);y3=_m16(y2,yy,pl);wp=ww^1
  for x in range(16):
   x3=_p16(x,3,pl);x6=_m16(x3,x3,pl);x9=_m16(x6,x3,pl);assert(x9^_m16(yy,x6,pl)^_m16(_m16(wp,y2,pl),x3,pl)^_m16(ww,y3,pl))!=0
 def _m25(a,b):return((a[0]*b[0]-a[1]*b[1])%5,(a[0]*b[1]+a[1]*b[0]-a[1]*b[1])%5)
 def _p25(a,e):
  r=(1,0)
  for _ in range(e):r=_m25(r,a)
  return r
 y5=(0,1);w5=_p25(y5,5);y5_2=_p25(y5,2);y5_3=_p25(y5,3);wp5=((w5[0]+1)%5,w5[1])
 for c0 in range(5):
  for c1 in range(5):
   x=(c0,c1);x3=_p25(x,3);x6=_m25(x3,x3);x9=_m25(x6,x3);assert((x3[0]-3*y5[0])%5,(x3[1]-3*y5[1])%5)!=(0,0);t1=_m25(y5,x6);t2=_m25(_m25(wp5,y5_2),x3);t3=_m25(w5,y5_3);assert((x9[0]-t1[0]-t2[0]-t3[0])%5,(x9[1]-t1[1]-t2[1]-t3[1])%5)!=(0,0)
 H=[[(idx//(3**j))%3 for j in range(4)]+[0]*4 for idx in range(81)]
 def _vp3(el):
  n=abs(norm_q15_z(el));c=0
  while n and n%3==0:n//=3;c+=1
  return c
 s3_f=s3_g=0.0
 for r0 in H:
  r0_3=pow_phi15_z(r0,3)
  if _vp3(sub_phi15_z(r0_3,scale_phi15_z(U_bls,w2)))>0:
   lvs=[_vp3(sub_phi15_z(pow_phi15_z(add_phi15_z(r0,mul_phi15_z(pi3,r1)),3),scale_phi15_z(U_bls,w2)))for r1 in H];assert set(lvs)=={4};s3_g+=4.0
  r0_6=mul_phi15_z(r0_3,r0_3);r0_9=mul_phi15_z(r0_6,r0_3)
  if _vp3(sub_phi15_z(add_phi15_z(add_phi15_z(r0_9,mul_phi15_z(wp1,r0_6)),r0_3),w))>0:
   F=[]
   for r1 in H:
    x=add_phi15_z(r0,mul_phi15_z(pi3,r1));x3=pow_phi15_z(x,3);x6=mul_phi15_z(x3,x3);x9=mul_phi15_z(x6,x3);F.append(_vp3(sub_phi15_z(add_phi15_z(add_phi15_z(x9,mul_phi15_z(wp1,x6)),x3),w)))
   assert len(set(F))==1 and F[0]in(4,8);s3_f+=float(F[0])
 assert abs(s3_g/82.0-2.0/41.0)<1e-12 and abs(s3_f/82.0-8.0/41.0)<1e-12;af=1.0+(0.5-s3_f/82.0)*math.log2(3.0)+0.25*math.log2(5.0);ag=(0.5-s3_g/82.0)*math.log2(3.0)+0.25*math.log2(5.0);S=R=0.0;z=s=0;N=L=D=C=0.0;y=0.0;A=0
 for p in primes_upto(50000):
  if p in(2,3,5):continue
  x,f=p%15,1
  while x!=1:x=(x*p)%15;f+=1
  g=8//f;q=p**f;e3=(q-1)//3;v=u=0
  if p%3==1:
   e_3p=(p-1)//3;w1=next(t for b in range(2,p)if(t:=pow(b,e_3p,p))!=1)
   for wv in(w1,(w1*w1)%p):
    uw2=(U_bls*wv*wv)%p
    if uw2 and pow(uw2,e3%(p-1),p)==1:u+=(g//2)*3
    if p not in(19,67):v+=(g//2)*_deg3_roots_fp((-wv)%p,1,(wv+1)%p,e3,p,pgcd_mod,f)
  else:
   u_m=(-U_bls)%p
   if u_m and _fq2_pow(u_m,u_m,e3%(p*p-1),p)==(1,0):u+=g*3
   if p not in(19,67):v+=g*_deg3_roots_fp2_F(e3,p,f)
  af+=(1.0/(p-1)-f*v*q/(q*q-1.0))*math.log2(p);ag+=(1.0/(p-1)-f*u*q/(q*q-1.0))*math.log2(p)
  if p>=5000:
   dt_p=((1.0/(p-1)-f*v*q/(q*q-1.0))+(1.0/(p-1)-f*u*q/(q*q-1.0)))*p;y+=dt_p*dt_p;A+=1
  if p<=500:
   if p not in(19,67):z+=1
   S,R=af,ag
  if p<=10000:N,L=af,ag
  if p<=25000:D,C=af,ag
  if p not in(19,67):s+=1
 lg,lf=float(op["lg"]),float(op["lf"]);M,K,O=float(op["alpha_f"]),float(op["alpha_g_ge3"]),float(op["kap2_g"]);d=0.0
 for o in range(640,702,4):
  I=2.0*rho_db(o/lg,o)-rho_db((o-1.0)/lg,o-1.0);J=rho_db((o+1.0+O)/lg,o+1.0+O);d=max(d,abs(math.log2(J/I)))
 P=50000.0;ln2=math.log(2.0);Q=y/max(1,A);k=math.sqrt(Q*(math.log(P)+1.0)/(P*ln2*ln2));G=max(math.log2(556.0/lf)/lf,math.log2(685.0/lg)/lg);h=k*G;E=af+ag;B=M+K;m=B-E;l=abs(E-(D+C));assert af<=M and ag<=K and m>0.015 and l<0.02 and h<0.010;assert d<0.002;return dict(exact_p2_f_roots=0,exact_p5_fg_roots=0,exact_p3_ev_f="8/41",exact_p3_ev_g="2/41",unram_primes_7_50k=s,alpha_sum_10k=round(N+L,5),alpha_sum_25k=round(D+C,5),alpha_f_50k=round(af,5),alpha_g_ge3_50k=round(ag,5),declared_alpha_f=M,declared_alpha_g_ge3=K,conservative_norm_cushion_50k=round(m,5),delta_sum_25k_to_50k=round(l,5),emp_tail_rms_norm_bits=round(k,5),emp_tail_rms_yield_bits=round(h,5),kap2_g_max_err_bits=round(d,6),checks_ok=True)
def verify_real_fb_joint_coll(vor_units,build_G1w,build_WS_1w,mat_mul,M_1W,PHI15,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,pgcd_mod,primes_upto,rho_db,Retention):
 import cmath,math,random;H=-2;R2=30.0;B_SIEVE=2048;v=26;LP=1<<v;T_CAP=56;B=56;A=28;ND=1200;assert H%30==(-0xd201000000010000)%30==28;w=y_pow_z(5);wp1=add_phi15_z(w,[1]+[0]*7);w2=y_pow_z(10)
 def _is_p(n):
  if n<2:return False
  for pp in(2,3,5,7,11,13,17,19,23,29,31,37):
   if n==pp:return True
   if n%pp==0:return False
  d,s=n-1,0
  while d%2==0:d//=2;s+=1
  for a in(2,3,5,7,11,13):
   x=pow(a,d,n)
   if x in(1,n-1):continue
   for _ in range(s-1):
    x=(x*x)%n
    if x==n-1:break
   else:return False
  return True
 X=(0.5-8.0/41.0)*math.log2(3.0)+0.25*math.log2(5.0);V=(0.5-2.0/41.0)*math.log2(3.0)+0.25*math.log2(5.0)
 for p in primes_upto(2000):
  if p in(2,3,5):continue
  x,f=p%15,1
  while x!=1:x=(x*p)%15;f+=1
  g=8//f;q=p**f;e3=(q-1)//3;D=C=0
  if p%3==1:
   w1=next(pow(b,(p-1)//3,p)for b in range(2,p)if pow(b,(p-1)//3,p)!=1)
   for wv in(w1,(w1*w1)%p):
    uw2=(H*wv*wv)%p
    if uw2 and pow(uw2,e3%(p-1),p)==1:C+=(g//2)*3
    if p not in(19,67):D+=(g//2)*_deg3_roots_fp((-wv)%p,1,(wv+1)%p,e3,p,pgcd_mod,f)
  else:
   u_m=(-H)%p
   if u_m and _fq2_pow(u_m,u_m,e3%(p*p-1),p)==(1,0):C+=g*3
   if p not in(19,67):D+=g*_deg3_roots_fp2_F(e3,p,f)
  X+=(1.0/(p-1)-f*D*q/(q*q-1.0))*math.log2(p);V+=(1.0/(p-1)-f*C*q/(q*q-1.0))*math.log2(p)
 l_s=math.log2(B_SIEVE);l_lp=float(v);ret_coll=Retention(l_lp,l_s,prime_min=max(primes_upto(B_SIEVE)),explicit_bits=12,step=0.25,max_bits=160,tilt=0.05,odd=1)
 def _side_mod(b_odd,alpha_odd):
  if b_odd<l_s:return 1.0
  ef=b_odd+alpha_odd+1.0525;return min(1.0,rho_db(ef/l_lp,ef)*ret_coll.at(b_odd,160.0,T_CAP))
 P_tiny=math.prod(primes_upto(128));P_sm=math.prod(p for p in primes_upto(B_SIEVE)if p>128);P_mid=math.prod(p for p in primes_upto(8192)if p>B_SIEVE);_gcd=math.gcd
 def _strip_sm(n):
  rem=n;g=_gcd(rem,P_tiny)
  while g>1:rem//=g;g=_gcd(rem,g)
  if rem>1:
   g=_gcd(rem,P_sm)
   while g>1:rem//=g;g=_gcd(rem,g)
  return rem
 def _is_ret_rem(rem):
  if rem==1:return True
  if rem.bit_length()>T_CAP:return False
  if rem<=LP:return True
  r2=rem
  while True:
   g=math.gcd(r2,P_mid)
   if g==1:break
   r2//=g
   if r2<=LP:return True
  st=[r2];rr=random.Random(r2&0xFFFF)
  while st:
   m=st.pop()
   if m<=LP:continue
   if _is_p(m):return False
   a=1
   for _ in range(4):
    cr=rr.randrange(1,m);y=rr.randrange(2,m);q=1;r=1;g=1
    while g==1 and r<=1024:
     x=y
     for _ in range(r):y=(y*y+cr)%m
     k=0
     while k<r and g==1:
      ys=y
      for _ in range(min(32,r-k)):y=(y*y+cr)%m;q=(q*abs(x-y))%m
      g=math.gcd(q,m);k+=32
     r<<=1
    if g==m:
     g=1
     while g==1:ys=(ys*ys+cr)%m;g=math.gcd(abs(x-ys),m)
    if 1<g<m:a=g;break
   if not(1<a<m):return False
   st.append(a);st.append(m//a)
  return True
 G=build_G1w();W,S=build_WS_1w();G12_6=[];cs=[[1 if i==j else 0 for j in range(8)]for i in range(8)]
 for _ in range(4):
  cw=cs
  for _ in range(3):G12_6.append([row[2:]for row in cw[2:]]);cw=mat_mul(W,cw)
  cs=mat_mul(S,cs)
 def _in_D12(b):
  U0=b[2]-b[4]-b[6];V0=b[3]-b[5]-b[7]
  if U0==0 and V0==0:
   t=tuple(b[2:])
   if not any(t):return False
   for M6 in G12_6:
    if(sp(M6[0],t),sp(M6[1],t),sp(M6[2],t),sp(M6[3],t),sp(M6[4],t),sp(M6[5],t))<t:return False
   return True
  if not(U0>V0 and V0>=0):return False
  if b[2]!=0 or b[3]!=0:return(b[2]>0)or(b[2]==0 and b[3]>0)
  dx,dy=b[4]-b[6],b[5]-b[7];return(dx>0)or(dx==0 and dy>0)
 L=[[0.0]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i+1):s=G[i][j]-sum(L[i][k]*L[j][k]for k in range(j));L[i][j]=math.sqrt(s)if i==j else s/L[j][j]
 Um=[[L[j][i]for j in range(8)]for i in range(8)]
 def _su(rhs):
  x=[0.0]*8
  for i in range(7,-1,-1):x[i]=(rhs[i]-sum(Um[i][j]*x[j]for j in range(i+1,8)))/Um[i][i]
  return x
 _ec=[_su([1.0 if j==c else 0.0 for j in range(8)])for c in range(8)];Uinv=[[_ec[c][r]for c in range(8)]for r in range(8)];E=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];aa=[[abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in E]for u in vor_units];MU=[[sum(M_1W[i][k]*Uinv[k][j]for k in range(8))for j in range(8)]for i in range(8)];Zr=[[sum(MU[m][j]*(z**m).real for m in range(8))for j in range(8)]for z in E];Zi=[[sum(MU[m][j]*(z**m).imag for m in range(8))for j in range(8)]for z in E];Z=[];_cm=[[1 if i==j else 0 for j in range(8)]for i in range(8)]
 for _ in range(4):
  _cw=_cm
  for _ in range(3):Z.append(_cw);_cw=mat_mul(W,_cw)
  _cm=mat_mul(S,_cm)
 import operator as _OP;from verify_q15_descent import _mul_z as _mz,_sqr_z as _sz,_norm_q15 as _nq;sp=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));Y=[tuple(tuple(row)for row in M8)for M8 in Z];U0,U1,U2,U3,U4,U5,U6,U7=Uinv;G0,G1,G2,G3,G4,G5,G6,G7=G;M0,M1,M2,M3,M4,M5,M6,M7=M_1W;Z0r,Z1r,Z2r,Z3r=Zr;Z0i,Z1i,Z2i,Z3i=Zi;f0,f1,f2,f3,f4,f5,f6,f7,f8,f9=aa;rng=random.Random(20261121);e=rng.gauss;_rnd=rng.random;_sq=math.sqrt;Q=P=F=got=M=K=J=0;U=T=R=0.0;s_bf=s_bg=0.0
 while got<ND:
  ua=[e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0)];x0=sp(Z0r,ua)**2+sp(Z0i,ua)**2;x1=sp(Z1r,ua)**2+sp(Z1i,ua)**2;x2=sp(Z2r,ua)**2+sp(Z2i,ua)**2;x3=sp(Z3r,ua)**2+sp(Z3i,ua)**2;t2=(x0+x1+x2+x3)*(1.0-1e-9)
  if not(f0[0]*x0+f0[1]*x1+f0[2]*x2+f0[3]*x3>=t2 and f1[0]*x0+f1[1]*x1+f1[2]*x2+f1[3]*x3>=t2 and f2[0]*x0+f2[1]*x1+f2[2]*x2+f2[3]*x3>=t2 and f3[0]*x0+f3[1]*x1+f3[2]*x2+f3[3]*x3>=t2 and f4[0]*x0+f4[1]*x1+f4[2]*x2+f4[3]*x3>=t2 and f5[0]*x0+f5[1]*x1+f5[2]*x2+f5[3]*x3>=t2 and f6[0]*x0+f6[1]*x1+f6[2]*x2+f6[3]*x3>=t2 and f7[0]*x0+f7[1]*x1+f7[2]*x2+f7[3]*x3>=t2 and f8[0]*x0+f8[1]*x1+f8[2]*x2+f8[3]*x3>=t2 and f9[0]*x0+f9[1]*x1+f9[2]*x2+f9[3]*x3>=t2):continue
  sa=_sq(R2*(_rnd()**0.25))/_sq(sp(ua,ua));a1w=[round(sp(U0,ua)*sa),round(sp(U1,ua)*sa),round(sp(U2,ua)*sa),round(sp(U3,ua)*sa),round(sp(U4,ua)*sa),round(sp(U5,ua)*sa),round(sp(U6,ua)*sa),round(sp(U7,ua)*sa)]
  if not any(a1w)or(a1w[0]*sp(G0,a1w)+a1w[1]*sp(G1,a1w)+a1w[2]*sp(G2,a1w)+a1w[3]*sp(G3,a1w)+a1w[4]*sp(G4,a1w)+a1w[5]*sp(G5,a1w)+a1w[6]*sp(G6,a1w)+a1w[7]*sp(G7,a1w))>R2:continue
  ub=[e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0)];sb=_sq(R2*(_rnd()**0.25))/_sq(sp(ub,ub));b0=[round(sp(U0,ub)*sb),round(sp(U1,ub)*sb),round(sp(U2,ub)*sb),round(sp(U3,ub)*sb),round(sp(U4,ub)*sb),round(sp(U5,ub)*sb),round(sp(U6,ub)*sb),round(sp(U7,ub)*sb)]
  if not any(b0)or(b0[0]*sp(G0,b0)+b0[1]*sp(G1,b0)+b0[2]*sp(G2,b0)+b0[3]*sp(G3,b0)+b0[4]*sp(G4,b0)+b0[5]*sp(G5,b0)+b0[6]*sp(G6,b0)+b0[7]*sp(G7,b0))>R2:continue
  b1w=None
  for m0,m1,m2,m3,m4,m5,m6,m7 in Y:
   cw_v=(sp(m0,b0),sp(m1,b0),sp(m2,b0),sp(m3,b0),sp(m4,b0),sp(m5,b0),sp(m6,b0),sp(m7,b0))
   if _in_D12(cw_v):b1w=cw_v;break
  if b1w is None:continue
  ap=[sp(M0,a1w),sp(M1,a1w),sp(M2,a1w),sp(M3,a1w),sp(M4,a1w),sp(M5,a1w),sp(M6,a1w),sp(M7,a1w)];bp=[sp(M0,b1w),sp(M1,b1w),sp(M2,b1w),sp(M3,b1w),sp(M4,b1w),sp(M5,b1w),sp(M6,b1w),sp(M7,b1w)];na,nb=abs(_nq(ap)),abs(_nq(bp))
  if na<=1 or nb<=1:continue
  g0=math.gcd(na,nb);cp=True
  if g0>1:
   t=g0;d=2;ps=[]
   while d*d<=t:
    if t%d==0:
     ps.append(d)
     while t%d==0:t//=d
    d+=1 if d==2 else 2
   if t>1:ps.append(t)
   for pp in ps:
    g1=pgcd_mod(ap,PHI15,pp)
    if len(g1)>1 and len(pgcd_mod(g1,bp,pp))>1:cp=False;break
  if not cp:continue
  a3,b3=_mz(_sz(ap),ap),_mz(_sz(bp),bp);a6,b6=_sz(a3),_sz(b3);a9,b9=_mz(a6,a3),_mz(b6,b3);t1=_mz(wp1,_mz(a6,b3));t2_=_mz(a3,b6);t3=_mz(w,b9);w2b3=_mz(w2,b3);nf=abs(_nq([a9[i]+t1[i]+t2_[i]-t3[i]for i in range(8)]));ng=abs(_nq([a3[i]-H*w2b3[i]for i in range(8)]))
  if nf<=1 or ng<=1:continue
  got+=1;v2f=(nf&-nf).bit_length()-1;v2g=(ng&-ng).bit_length()-1;bf=math.log2(nf)-v2f;bg=math.log2(ng)-v2g;s_bf+=bf;s_bg+=bg;O=_strip_sm(nf>>v2f);N=_strip_sm(ng>>v2g);cf_s=(O==1)or(O.bit_length()<=B);cg_s=(N==1)or(N.bit_length()<=A);M+=cf_s;K+=cg_s;J+=(cf_s and cg_s);ok_f=_is_ret_rem(O);ok_g=_is_ret_rem(N);Q+=ok_f;P+=ok_g;F+=(ok_f and ok_g);pf_m=_side_mod(bf,X);pg_m=_side_mod(bg,V);U+=pf_m;T+=pg_m;R+=pf_m*pg_m
 rj=F/R;assert F>=25 and 0.80<=rj<=1.35 and 0.80<=Q/U<=1.25 and 0.85<=P/T<=1.20;l=M/ND;h=K/ND;assert 0.10<l<0.90 and 0.10<h<0.90;I=l*h;o=(J/ND)/max(I,1e-12);assert 0.70<=o<=1.30;return dict(poly_pair="exact_deg72_f_and_deg24_g_Utoy_minus2_mod30_eq_28",n_pairs=ND,B_sieve=B_SIEVE,LP_bits=v,T_ret_cap=T_CAP,T_surv_cap_f=B,T_surv_cap_g=A,surv_f_frac=round(l,4),surv_g_frac=round(h,4),mean_nf_bits=round(s_bf/ND,2),mean_ng_bits=round(s_bg/ND,2),obs_f=Q,mod_f=round(U,2),obs_g=P,mod_g=round(T,2),obs_joint=F,mod_joint=round(R,2),obs_over_mod_joint=round(rj,4),obs_over_mod_bits=round(math.log2(rj),4),surv_cap_fg_ratio=round(o,4),checks_ok=True)
def verify_pool_2adic_live(pool,op,build_G1w,build_WS_1w,mat_mul,M_1W,PHI15,U_BLS,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,pgcd_mod,rho_db,run_ht_mc=True,ht_only=False,ret_ctx=None):
 import cmath,math,random;A2,r_ab,s_vals=pool["A2_prod"],pool["r_ab"],pool["s_vals"];R2_a,R2_b=A2*r_ab,A2/r_ab;G=build_G1w();L=[[0.0]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i+1):
   s=G[i][j]-sum(L[i][k]*L[j][k]for k in range(j));L[i][j]=math.sqrt(s)if i==j else s/L[j][j]
 Um=[[L[j][i]for j in range(8)]for i in range(8)]
 def _su(rhs):
  x=[0.0]*8
  for i in range(7,-1,-1):x[i]=(rhs[i]-sum(Um[i][j]*x[j]for j in range(i+1,8)))/Um[i][i]
  return x
 _ec=[_su([1.0 if j==c else 0.0 for j in range(8)])for c in range(8)];Uinv=[[_ec[c][r]for c in range(8)]for r in range(8)];ad=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];facets=[[abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in ad]for u in pool["voronoi_units_10"]];Pr=[[((z**j).real)for j in range(8)]for z in ad];Pi=[[((z**j).imag)for j in range(8)]for z in ad];z3=y_pow_z(5);y1=y_pow_z(1);y2=y_pow_z(2);y3=y_pow_z(3);a4=mul_phi15_z(add_phi15_z(z3,[1]+[0]*7),y2);wy3=mul_phi15_z(z3,y3)
 def _pr2(a,mp):
  r=[x&1 for x in a]
  for i in range(7,3,-1):
   if r[i]:
    for j in range(5):r[i-4+j]^=mp[j]
  return r[:4]
 P1,P2=[1,1,0,0,1],[1,0,0,1,1];_P1_D=[not any(_pr2([(m>>k)&1 for k in range(8)],P1))for m in range(256)];_P2_D=[not any(_pr2([(m>>k)&1 for k in range(8)],P2))for m in range(256)];from verify_q15_descent import _mul_z as _mz,_sqr_z as _sz,_norm_q15 as _nq
 def _cls(ap):
  m=(ap[0]&1)|((ap[1]&1)<<1)|((ap[2]&1)<<2)|((ap[3]&1)<<3)|((ap[4]&1)<<4)|((ap[5]&1)<<5)|((ap[6]&1)<<6)|((ap[7]&1)<<7);d1=_P1_D[m];d2=_P2_D[m]
  if not d1 and not d2:return 0
  if d1 and d2:return 2
  na=abs(_nq([x&3 for x in ap]));return 1 if(na and((na&-na).bit_length()-1)==4)else 2
 import operator as _OP;_sp=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));_G0,_G1,_G2,_G3,_G4,_G5,_G6,_G7=G
 def _q1w(v):return v[0]*_sp(_G0,v)+v[1]*_sp(_G1,v)+v[2]*_sp(_G2,v)+v[3]*_sp(_G3,v)+v[4]*_sp(_G4,v)+v[5]*_sp(_G5,v)+v[6]*_sp(_G6,v)+v[7]*_sp(_G7,v)
 _M0,_M1,_M2,_M3,_M4,_M5,_M6,_M7=M_1W
 def _tp(v):return[_sp(_M0,v),_sp(_M1,v),_sp(_M2,v),_sp(_M3,v),_sp(_M4,v),_sp(_M5,v),_sp(_M6,v),_sp(_M7,v)]
 lf_op,lg_op,af_op,ag_op,k2_op=float(op["lf"]),float(op["lg"]),float(op["alpha_f"]),float(op["alpha_g_ge3"]),float(op["kap2_g"]);aO=(pool.get("b_ball_norm")=="L1_complex_place");ag=(pool.get("b_ball_norm")=="Lq_complex_place");q_b=float(pool.get("b_lq_exp",1.0))if ag else 1.0;R1_b=None;E_re=E_im=an=None;h=None
 if aO or ag:
  E_re=[[sum(M_1W[m][j]*Pr[k][m]for m in range(8))for j in range(8)]for k in range(4)];E_im=[[sum(M_1W[m][j]*Pi[k][m]for m in range(8))for j in range(8)]for k in range(4)];_M8=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(E_re+E_im)]
  for _c in range(8):
   _piv=max(range(_c,8),key=lambda r:abs(_M8[r][_c]));_M8[_c],_M8[_piv]=_M8[_piv],_M8[_c];_dv=_M8[_c][_c];_M8[_c]=[x/_dv for x in _M8[_c]]
   for _r in range(8):
    if _r!=_c and _M8[_r][_c]!=0.0:_f=_M8[_r][_c];_M8[_r]=[_M8[_r][j]-_f*_M8[_c][j]for j in range(16)]
  an=[row[8:]for row in _M8]
 if ag:
  R1_b=float(pool["R1_b"]);_R1_sh=list(pool["R1_shells"]);assert abs(R1_b-_R1_sh[0])<1e-6 and 0.5<=q_b<=1.0;_vol_u_lq=(16.0*(math.pi**4)*(math.gamma(1.0+2.0/q_b)**4)/math.gamma(1.0+8.0/q_b))/1125.0;aq=0.5*sum(_vol_u_lq*(rk**8)for rk in _R1_sh);ab=(math.pi**4/24.0)*(R2_b**4)/1125.0;assert abs(aq-ab)/ab<1e-4;_max_k=[0.0,0.0,0.0,0.0];F=0.0
  for _mk in range(256):
   _ev=[0.5 if((_mk>>j)&1)else -0.5 for j in range(8)];_mvs=[math.hypot(_sp(E_re[k],_ev),_sp(E_im[k],_ev))for k in range(4)]
   for k in range(4):
    if _mvs[k]>_max_k[k]:_max_k[k]=_mvs[k]
   aP=(sum(v**q_b for v in _mvs))**(1.0/q_b)
   if aP>F:F=aP
  _E_q=sum(m**q_b for m in _max_k);_R_cov_sh=[((rk**q_b)+_E_q)**(1.0/q_b)for rk in _R1_sh];assert _E_q<9.0 and all(rc>rk for rc,rk in zip(_R_cov_sh,_R1_sh));g=2.0**(-1.0/q_b);assert abs(g-float(pool["L_max_coeff"]))<1e-12;H=float(pool["Lb_over_R1_charged"]);aY=random.Random(20261124);_cr=aY.random;_co=math.cos;_si=math.sin;_hy=math.hypot;_tau=2.0*math.pi;l=0.0
  for _ in range(200):
   _gs=[aY.gammavariate(2.0/q_b,1.0)for _ in range(4)];aH=sum(_gs);_rad=_cr()**0.125;_rs=[_rad*((gv/aH)**(1.0/q_b))for gv in _gs];_ts=[_tau*_cr()for _ in range(4)];_zr=[_rs[k]*_co(_ts[k])for k in range(4)];_zi=[_rs[k]*_si(_ts[k])for k in range(4)];_lp,_hp=0.0,g+0.01
   for _ in range(22):
    _m=0.5*(_lp+_hp)
    if sum(_hy(_zr[k]+_m,_zi[k])**q_b for k in range(4))<=1.0:_lp=_m
    else:_hp=_m
   _lm,_hm=-(g+0.01),0.0
   for _ in range(22):
    _m=0.5*(_lm+_hm)
    if sum(_hy(_zr[k]+_m,_zi[k])**q_b for k in range(4))<=1.0:_hm=_m
    else:_lm=_m
   if(_lp-_hm)>l:l=_lp-_hm
  assert l<=g+1e-6;_V8=[Pr[k][:]for k in range(4)]+[Pi[k][:]for k in range(4)];_MV=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(_V8)]
  for _c in range(8):
   _piv=max(range(_c,8),key=lambda r:abs(_MV[r][_c]));_MV[_c],_MV[_piv]=_MV[_piv],_MV[_c];_dv=_MV[_c][_c];_MV[_c]=[x/_dv for x in _MV[_c]]
   for _r in range(8):
    if _r!=_c and _MV[_r][_c]!=0.0:_f=_MV[_r][_c];_MV[_r]=[_MV[_r][j]-_f*_MV[_c][j]for j in range(16)]
  _Vinv=[row[8:]for row in _MV];E=max(math.hypot(_Vinv[j][k],_Vinv[j][k+4])for j in range(8)for k in range(4));T=math.sqrt(max(s_vals)*R2_a/2.0);D=max(_R1_sh);aJ=E*(T**3);af=E*(D**3);aV=aJ+abs(U_BLS)*af;aX=E*((T**9)+(T**6)*(D**3)+(T**3)*(D**6)+(D**9));assert aJ<(1<<30)and af<(1<<31)and aV<(1<<95)and aX<(1<<94);h=dict(b_ball_norm="Lq_complex_place",q_b=q_b,R1_shells=_R1_sh,R_cov_shells=[round(x,2)for x in _R_cov_sh],M_k_256=[round(x,4)for x in _max_k],E_q_exact_256=round(_E_q,6),rounding_cell_exact_cover_ok=True,C1_pow=round(E,6),log2_b3_ub=round(math.log2(af),2),log2_g_ub=round(math.log2(aV),2),log2_f_ub=round(math.log2(aX),2),delta_q_max_256=round(F,4),L_max_coeff=round(g,6),max_span_u_200=round(l,5),lb_over_r1_charged=H)
  if run_ht_mc:
   al=random.Random(20261141);_hr=al.random;A=400 if ht_only else 800;Q=[];a_=float(int(round(0.086*_R1_sh[0])));_s5_emb=[a_*(math.sqrt(5.0)if k in(1,4)else -math.sqrt(5.0))for k in(1,7,4,2)];ae=[t for t in range(-500,501)if sum(abs(t+v)**q_b for v in _s5_emb)<=(_R1_sh[0]**q_b)];ac=ae[-1]-ae[0]+1;assert ac<=int(math.floor(g*_R1_sh[0]))+1<=422<449
   for aR,_Rk in enumerate(_R1_sh):
    _rqk=_Rk**q_b;bj=_R_cov_sh[aR];_inv_l=[];_gap_r=[];aE=0;_msp=0
    while len(_inv_l)<A:
     _gs=[al.gammavariate(2.0/q_b,1.0)for _ in range(4)];aH=sum(_gs);_rad=bj*(_hr()**0.125);_rs=[_rad*((gv/aH)**(1.0/q_b))for gv in _gs];_ts=[_tau*_hr()for _ in range(4)];_bz8=(_rs[0]*_co(_ts[0]),_rs[1]*_co(_ts[1]),_rs[2]*_co(_ts[2]),_rs[3]*_co(_ts[3]),_rs[0]*_si(_ts[0]),_rs[1]*_si(_ts[1]),_rs[2]*_si(_ts[2]),_rs[3]*_si(_ts[3]));_bw=[round(_sp(an[i],_bz8))for i in range(8)]
     if not any(_bw):continue
     _zr=[_sp(E_re[k],_bw)for k in range(4)];_zi=[_sp(E_im[k],_bw)for k in range(4)]
     if sum(_hy(_zr[k],_zi[k])**q_b for k in range(4))>_rqk:continue
     O,N,M,K=_zr[0]-_bw[0],_zr[1]-_bw[0],_zr[2]-_bw[0],_zr[3]-_bw[0];aa,Z,Y,X=_zi[0]*_zi[0],_zi[1]*_zi[1],_zi[2]*_zi[2],_zi[3]*_zi[3];_hq=0.5*q_b;aG=1.0/q_b;U,V=10**9,-10**9;_ivs=[]
     for _c0 in(_bw[0],round(-O),round(-N),round(-M),round(-K)):
      aS=False
      for _l0,_h0 in _ivs:
       if _l0<=_c0<=_h0:aS=True;break
      if aS:continue
      _fv0=((O+_c0)**2+aa)**_hq+((N+_c0)**2+Z)**_hq+((M+_c0)**2+Y)**_hq+((K+_c0)**2+X)**_hq
      if _fv0<=_rqk:
       _lk=_c0;_hk=_c0;_fv=_fv0
       while True:
        _sl=_rqk-_fv;_st=int((_sl*0.25)**aG)if _sl>4.0 else 1
        if _st<1:_st=1
        _t=_hk+_st;_fv=((O+_t)**2+aa)**_hq+((N+_t)**2+Z)**_hq+((M+_t)**2+Y)**_hq+((K+_t)**2+X)**_hq
        if _fv<=_rqk:_hk=_t
        elif _st>1:
         while True:
          _t=_hk+1;_fv=((O+_t)**2+aa)**_hq+((N+_t)**2+Z)**_hq+((M+_t)**2+Y)**_hq+((K+_t)**2+X)**_hq
          if _fv<=_rqk:_hk=_t
          else:break
         break
        else:break
       _fv=_fv0
       while True:
        _sl=_rqk-_fv;_st=int((_sl*0.25)**aG)if _sl>4.0 else 1
        if _st<1:_st=1
        _t=_lk-_st;_fv=((O+_t)**2+aa)**_hq+((N+_t)**2+Z)**_hq+((M+_t)**2+Y)**_hq+((K+_t)**2+X)**_hq
        if _fv<=_rqk:_lk=_t
        elif _st>1:
         while True:
          _t=_lk-1;_fv=((O+_t)**2+aa)**_hq+((N+_t)**2+Z)**_hq+((M+_t)**2+Y)**_hq+((K+_t)**2+X)**_hq
          if _fv<=_rqk:_lk=_t
          else:break
         break
        else:break
       if _lk<U:U=_lk
       if _hk>V:V=_hk
       _ivs.append((_lk,_hk))
     if len(_ivs)==1:w=_ivs[0][1]-_ivs[0][0]+1
     else:
      _ivs.sort();w=0;_cl,_ch=_ivs[0]
      for _l0,_h0 in _ivs[1:]:
       if _l0<=_ch+1:
        if _h0>_ch:_ch=_h0
       else:w+=_ch-_cl+1;_cl,_ch=_l0,_h0
      w+=_ch-_cl+1
     az=V-U+1;_gap=az-w
     if _gap>0:aE+=1
     _inv_l.append(1.0/w);_gap_r.append(_gap/float(w))
     if az>_msp:_msp=az
    _em=sum(_inv_l)/A;_ese=math.sqrt(sum((v-_em)**2 for v in _inv_l)/(A*(A-1)));_gm=sum(_gap_r)/A;_gse=math.sqrt(sum((v-_gm)**2 for v in _gap_r)/(A*(A-1)))if aE else 0.0;bb=1.0/_em;y=H*_Rk;assert _em-3.0*_ese<=1.0/y and _msp<=int(math.floor(g*_Rk))+1 and _gm<=0.0025 and _gm+2.0*_gse<=0.0055;Q.append(dict(shell=aR,n=A,lb_ht=round(bb,2),lb_charged=round(y,2),max_span=_msp,n_2chord=aE,gap_vol_frac_3se=round(_gm+3.0*_gse,6)))
   h["lq_discrete_ht_live"]=Q;h["s5_nonconvex_span_check"]=dict(span=ac,active=len(ae),L_max=round(g*_R1_sh[0],2))
   if"bld_ovh_shells"in pool:
    _W12,_S12=build_WS_1w();_MG=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(G)]
    for _c in range(8):
     _pv=max(range(_c,8),key=lambda r:abs(_MG[r][_c]));_MG[_c],_MG[_pv]=_MG[_pv],_MG[_c];_dv=_MG[_c][_c];_MG[_c]=[x/_dv for x in _MG[_c]]
     for _r in range(8):
      if _r!=_c and _MG[_r][_c]!=0.0:_ff=_MG[_r][_c];_MG[_r]=[_MG[_r][j]-_ff*_MG[_c][j]for j in range(16)]
    ak=max(math.sqrt(max(s_vals)*R2_a*_MG[j][8+j])for j in range(8));assert ak<413.0 and G[0][0]==8;_MM=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(M_1W)]
    for _c in range(8):
     _pv=max(range(_c,8),key=lambda r:abs(_MM[r][_c]));_MM[_c],_MM[_pv]=_MM[_pv],_MM[_c];_dv=_MM[_c][_c];_MM[_c]=[x/_dv for x in _MM[_c]]
     for _r in range(8):
      if _r!=_c and _MM[_r][_c]!=0.0:_ff=_MM[_r][_c];_MM[_r]=[_MM[_r][j]-_ff*_MM[_c][j]for j in range(16)]
    bt=[[round(x)for x in row[8:]]for row in _MM];_Y1p=[[0]*8 for _ in range(8)]
    for _j in range(8):
     _pr=mul_phi15_z(y1,[1 if _i==_j else 0 for _i in range(8)])
     for _i in range(8):_Y1p[_i][_j]=_pr[_i]
    _Y1w=mat_mul(bt,mat_mul(_Y1p,M_1W));_Yp=[[[1 if i==j else 0 for j in range(8)]for i in range(8)]]
    for _ in range(14):_Yp.append(mat_mul(_Y1w,_Yp[-1]))
    _Sp=[[[1 if i==j else 0 for j in range(8)]for i in range(8)]]
    for _ in range(3):_Sp.append(mat_mul(_S12,_Sp[-1]))
    a2=[None]*30
    for _j in range(15):
     for _sg in(0,1):a2[(2*_j+15*_sg)%30]=[[-x for x in row]for row in _Yp[_j]]if _sg else _Yp[_j]
    _T30=math.tan(math.pi/30.0);_IT30=1.0/_T30;_uc_a=0.5**0.25;_smx=max(s_vals);_rae=math.sqrt(_smx*R2_a)+7.0
    def _in_ca(a1w):
     r0,i0=_sp(E_re[0],a1w),_sp(E_im[0],a1w)
     if not(r0>0.0 and-r0*_T30<=i0<r0*_T30):return False
     x0=r0*r0+i0*i0;x1=_sp(E_re[1],a1w)**2+_sp(E_im[1],a1w)**2;x2=_sp(E_re[2],a1w)**2+_sp(E_im[2],a1w)**2;x3=_sp(E_re[3],a1w)**2+_sp(E_im[3],a1w)**2
     if not(x0>x1 and x0>x2 and x0>x3):return False
     t2=x0+x1+x2+x3-1e-9
     for fc in facets:
      if fc[0]*x0+fc[1]*x1+fc[2]*x2+fc[3]*x3<t2:return False
     return True
    _E0r,_E1r,_E2r,_E3r=E_re;_E0i,_E1i,_E2i,_E3i=E_im;_G0r=G[0];_U0,_U1,_U2,_U3,_U4,_U5,_U6,_U7=Uinv;_f0,_f1,_f2,_f3,_f4,_f5,_f6,_f7,_f8,_f9=facets
    def _fcnt(t7,shk,any_only=False):
     v0=[0]+t7;bl=_G0r[1]*t7[0]+_G0r[2]*t7[1]+_G0r[3]*t7[2]+_G0r[4]*t7[3]+_G0r[5]*t7[4]+_G0r[6]*t7[5]+_G0r[7]*t7[6];c0=_q1w(v0);dc=bl*bl-8.0*(c0-_smx*R2_a)
     if dc<0.0:return 0
     sq=math.sqrt(dc);r0b,i0b=_sp(_E0r,v0),_sp(_E0i,v0);alo=max(int(math.ceil((-bl-sq)/8.0)),int(math.floor(abs(i0b)*_IT30-r0b)));ahi=int(math.floor((-bl+sq)/8.0))
     if alo>ahi:return 0
     r1b,i1b=_sp(_E1r,v0),_sp(_E1i,v0);r2b,i2b=_sp(_E2r,v0),_sp(_E2i,v0);r3b,i3b=_sp(_E3r,v0),_sp(_E3i,v0);i0s,i1s,i2s,i3s=i0b*i0b,i1b*i1b,i2b*i2b,i3b*i3b;b0s=r0b*r0b+i0s
     for rk_,iks_ in((r1b,i1s),(r2b,i2s),(r3b,i3s)):
      da_=2.0*(r0b-rk_);rh_=(rk_*rk_+iks_)-b0s
      if da_>1e-12:
       nl_=int(math.floor(rh_/da_))
       if nl_>alo:alo=nl_
      elif da_<-1e-12:
       nh_=int(math.ceil(rh_/da_))
       if nh_<ahi:ahi=nh_
      elif rh_>=1e-9:return 0
     if alo>ahi:return 0
     cm4=[-1,-1,-1,-1];fc_n=0;_u0=_uc_a*R2_a;_is0=(shk==0);b=_smx*_u0 if _is0 else _smx*R2_a;a=0.0 if _is0 else _u0
     for a0 in range(alo,ahi+1):
      r0=r0b+a0
      if not(r0>0.0 and-r0*_T30<=i0b<r0*_T30):continue
      q=8*a0*a0+2*bl*a0+c0
      if q<=a or q>b:continue
      x0=r0*r0+i0s;t1=r1b+a0;x1=t1*t1+i1s
      if x0<=x1:continue
      t2v=r2b+a0;x2=t2v*t2v+i2s
      if x0<=x2:continue
      t3v=r3b+a0;x3=t3v*t3v+i3s
      if x0<=x3:continue
      t2=x0+x1+x2+x3-1e-9
      if not(_f0[0]*x0+_f0[1]*x1+_f0[2]*x2+_f0[3]*x3>=t2 and _f1[0]*x0+_f1[1]*x1+_f1[2]*x2+_f1[3]*x3>=t2 and _f2[0]*x0+_f2[1]*x1+_f2[2]*x2+_f2[3]*x3>=t2 and _f3[0]*x0+_f3[1]*x1+_f3[2]*x2+_f3[3]*x3>=t2 and _f4[0]*x0+_f4[1]*x1+_f4[2]*x2+_f4[3]*x3>=t2 and _f5[0]*x0+_f5[1]*x1+_f5[2]*x2+_f5[3]*x3>=t2 and _f6[0]*x0+_f6[1]*x1+_f6[2]*x2+_f6[3]*x3>=t2 and _f7[0]*x0+_f7[1]*x1+_f7[2]*x2+_f7[3]*x3>=t2 and _f8[0]*x0+_f8[1]*x1+_f8[2]*x2+_f8[3]*x3>=t2 and _f9[0]*x0+_f9[1]*x1+_f9[2]*x2+_f9[3]*x3>=t2):continue
      r4=a0&3;c4=cm4[r4]
      if c4<0:c4=_cls(_tp([r4]+t7));cm4[r4]=c4
      scr=s_vals[c4]
      if _is0:
       if not(0.0<q<=scr*_u0):continue
      else:
       if not(scr*_u0<q<=scr*R2_a):continue
      if any_only:return 1
      fc_n+=1
     return fc_n
    br=[[sum(E_re[k][m]*Uinv[m][j]for m in range(8))for j in range(8)]for k in range(4)];bs=[[sum(E_im[k][m]*Uinv[m][j]for m in range(8))for j in range(8)]for k in range(4)];_Z0r,_Z1r,_Z2r,_Z3r=br;_Z0i,_Z1i,_Z2i,_Z3i=bs;a1=random.Random(20261127);_ag=a1.gauss;_ar=a1.random;aC=[];P=[[],[]];aQ=[[],[]];aW=[[],[]];_N_A=350 if ht_only else 900;_sq=math.sqrt;ba=max(0.0,math.sqrt(_uc_a*R2_a)-8.0);ax=(ba/_rae)**8;a5=1.0-ax
    while len(P[0])<_N_A or len(P[1])<_N_A:
     _ua=(_ag(0.0,1.0),_ag(0.0,1.0),_ag(0.0,1.0),_ag(0.0,1.0),_ag(0.0,1.0),_ag(0.0,1.0),_ag(0.0,1.0),_ag(0.0,1.0));a7=(ax+a5*_ar())if len(P[0])>=_N_A else _ar();_rr=_rae*(a7**0.125);_sa=_rr/_sq(_sp(_ua,_ua))
     if _rr>80.0:
      _ux0=_sp(_Z0r,_ua)**2+_sp(_Z0i,_ua)**2;_ux1=_sp(_Z1r,_ua)**2+_sp(_Z1i,_ua)**2;_ux2=_sp(_Z2r,_ua)**2+_sp(_Z2i,_ua)**2;_ux3=_sp(_Z3r,_ua)**2+_sp(_Z3i,_ua)**2;_ut2=(_ux0+_ux1+_ux2+_ux3)*0.85
      if not(_f0[0]*_ux0+_f0[1]*_ux1+_f0[2]*_ux2+_f0[3]*_ux3>=_ut2 and _f1[0]*_ux0+_f1[1]*_ux1+_f1[2]*_ux2+_f1[3]*_ux3>=_ut2 and _f2[0]*_ux0+_f2[1]*_ux1+_f2[2]*_ux2+_f2[3]*_ux3>=_ut2 and _f3[0]*_ux0+_f3[1]*_ux1+_f3[2]*_ux2+_f3[3]*_ux3>=_ut2 and _f4[0]*_ux0+_f4[1]*_ux1+_f4[2]*_ux2+_f4[3]*_ux3>=_ut2 and _f5[0]*_ux0+_f5[1]*_ux1+_f5[2]*_ux2+_f5[3]*_ux3>=_ut2 and _f6[0]*_ux0+_f6[1]*_ux1+_f6[2]*_ux2+_f6[3]*_ux3>=_ut2 and _f7[0]*_ux0+_f7[1]*_ux1+_f7[2]*_ux2+_f7[3]*_ux3>=_ut2 and _f8[0]*_ux0+_f8[1]*_ux1+_f8[2]*_ux2+_f8[3]*_ux3>=_ut2 and _f9[0]*_ux0+_f9[1]*_ux1+_f9[2]*_ux2+_f9[3]*_ux3>=_ut2):continue
     _a1=[round(_sp(_U0,_ua)*_sa),round(_sp(_U1,_ua)*_sa),round(_sp(_U2,_ua)*_sa),round(_sp(_U3,_ua)*_sa),round(_sp(_U4,_ua)*_sa),round(_sp(_U5,_ua)*_sa),round(_sp(_U6,_ua)*_sa),round(_sp(_U7,_ua)*_sa)]
     if not any(_a1):continue
     _qa=_q1w(_a1)
     if _qa>_smx*R2_a:continue
     _c=_cls(_tp(_a1));_sc=s_vals[_c]
     if _qa>_sc*R2_a:continue
     _shk=0 if _qa<=_uc_a*_sc*R2_a else 1
     if len(P[_shk])>=_N_A:continue
     _xs=[_sp(E_re[k],_a1)**2+_sp(E_im[k],_a1)**2 for k in range(4)];_t2=sum(_xs)-1e-9
     if not all(fc[0]*_xs[0]+fc[1]*_xs[1]+fc[2]*_xs[2]+fc[3]*_xs[3]>=_t2 for fc in facets):continue
     _mb=max(range(4),key=lambda k:_xs[k])
     if _xs.count(_xs[_mb])>1:continue
     _v1=[_sp(_Sp[_mb][i],_a1)for i in range(8)];_k0=round(-math.atan2(_sp(E_im[0],_v1),_sp(E_re[0],_v1))*15.0/math.pi)%30;_ca=None
     for _dk in(0,1,-1):
      _v2=[_sp(a2[(_k0+_dk)%30][i],_v1)for i in range(8)]
      if _in_ca(_v2):_ca=_v2;break
     if _ca is None:continue
     _loq=0.0 if _shk==0 else _uc_a*_sc*R2_a;_hiq=_uc_a*_sc*R2_a if _shk==0 else _sc*R2_a;_st=2 if _c==0 else 4;_cnt=1;_r0c,_i0c=_sp(E_re[0],_ca),_sp(E_im[0],_ca);_r1c,_i1c=_sp(E_re[1],_ca),_sp(E_im[1],_ca);_r2c,_i2c=_sp(E_re[2],_ca),_sp(E_im[2],_ca);_r3c,_i3c=_sp(E_re[3],_ca),_sp(E_im[3],_ca);_i0s,_i1s,_i2s,_i3s=_i0c*_i0c,_i1c*_i1c,_i2c*_i2c,_i3c*_i3c;_blc=sum(G[0][j]*_ca[j]for j in range(1,8));_c0c=_q1w([0]+_ca[1:])
     for _dir in(_st,-_st):
      _a0v=_ca[0];_da=0
      while True:
       _a0v+=_dir;_da+=_dir;_q=8*_a0v*_a0v+2*_blc*_a0v+_c0c
       if not(_loq<_q<=_hiq):break
       _r0=_r0c+_da
       if not(_r0>0.0 and-_r0*_T30<=_i0c<_r0*_T30):break
       _x0=_r0*_r0+_i0s;_x1=(_r1c+_da)**2+_i1s;_x2=(_r2c+_da)**2+_i2s;_x3=(_r3c+_da)**2+_i3s
       if not(_x0>_x1 and _x0>_x2 and _x0>_x3):break
       _t2=_x0+_x1+_x2+_x3-1e-9
       if(_f0[0]*_x0+_f0[1]*_x1+_f0[2]*_x2+_f0[3]*_x3>=_t2 and _f1[0]*_x0+_f1[1]*_x1+_f1[2]*_x2+_f1[3]*_x3>=_t2 and _f2[0]*_x0+_f2[1]*_x1+_f2[2]*_x2+_f2[3]*_x3>=_t2 and _f3[0]*_x0+_f3[1]*_x1+_f3[2]*_x2+_f3[3]*_x3>=_t2 and _f4[0]*_x0+_f4[1]*_x1+_f4[2]*_x2+_f4[3]*_x3>=_t2 and _f5[0]*_x0+_f5[1]*_x1+_f5[2]*_x2+_f5[3]*_x3>=_t2 and _f6[0]*_x0+_f6[1]*_x1+_f6[2]*_x2+_f6[3]*_x3>=_t2 and _f7[0]*_x0+_f7[1]*_x1+_f7[2]*_x2+_f7[3]*_x3>=_t2 and _f8[0]*_x0+_f8[1]*_x1+_f8[2]*_x2+_f8[3]*_x3>=_t2 and _f9[0]*_x0+_f9[1]*_x1+_f9[2]*_x2+_f9[3]*_x3>=_t2):_cnt+=1
       else:break
     _fn=_fcnt(_ca[1:],_shk);assert _fn>=_cnt;_hp=any(_fcnt([_ca[1]-_d1]+_ca[2:],_shk,True)>0 for _d1 in range(1,17));P[_shk].append(19.25/_cnt+(9.0 if _hp else 48.0)/_fn);aQ[_shk].append(1.0/_cnt);aW[_shk].append(1.0/_fn)
    for _shk in(0,1):
     _ov=P[_shk];_si=aQ[_shk];_fi=aW[_shk];_om=sum(_ov)/len(_ov);_ose=math.sqrt(sum((x-_om)**2 for x in _ov)/(len(_ov)*(len(_ov)-1)));_oub=_om+3.0*_ose;assert _oub<=float(pool["bld_ovh_shells"][_shk]);aC.append(dict(shell=_shk,n=len(_ov),L_sub=round(len(_si)/sum(_si),2),F_fib=round(len(_fi)/sum(_fi),2),ovh_mean=round(_om,4),ovh_se=round(_ose,4),ovh_3se_ub=round(_oub,4),ovh_charged=float(pool["bld_ovh_shells"][_shk])))
    h["a0_chord_ht_live"]=dict(G00=8,max_aj_ub=round(ak,2),domain="G120_FVor_mu30_sigma_2adic",shells=aC)
  if ht_only:return h
 smax=max(s_vals);rng=random.Random(pool["seed"]);e=rng.gauss;_rnd=rng.random;_sq=math.sqrt;nfs,ngs,ys,ysp,au,tgus,djs,ysr=[],[],[],[],[],[],[],[];cc=[0,0,0];nvt=nvo=n_pr=0;ND=400;bn=math.sqrt(smax*R2_a)+7.0;bm=math.sqrt(R2_b)+7.0;I=("R1_shells"in pool and len(pool["R1_shells"])==2);S=(0.5**0.25)if I else 1.0;_vsh=pool.get("v_shares",[1.0]);aT=pool.get("R1_shells",[R1_b]);d=ret_ctx[7]if(ret_ctx is not None and len(ret_ctx)>=8)else None;_qg_l=float(d["b1_q_g"])if d else float(pool.get("tgu_q_g",3.50));aB=float(d["sl_g_tgt"])if d else float(pool.get("tgu_sl_g",376.0));aA=float(d.get("sl_tot",pool.get("sl_tot",716.0)))if d else float(pool.get("sl_tot",716.0));W=(pool.get("hist_enc")=="cls_tgu_dj_v2");ai=int(d["tg_u8_min"])if d else int(pool.get("tgu_base",60));aj=int(d["tg_u8_max"])if d else 127;_pmg_l=float(d.get("p_min_g",pool.get("p_min_g",27)))if d else float(pool.get("p_min_g",27));B=max(round(bv/_qg_l)/bv for bv in[_pmg_l+ii/16.0 for ii in range(int(round((72.0-_pmg_l)*16.0))+1)])
 while len(nfs)<ND:
  _shk=(0 if _rnd()<_vsh[0]else 1)if I else 0;ua=[e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0)];sa=bn*(_rnd()**0.125)/_sq(_sp(ua,ua));a1w=[round(_sp(Uinv[i],ua)*sa)for i in range(8)]
  if not any(a1w):continue
  qa=_q1w(a1w)
  if qa>smax*R2_a:continue
  ap=_tp(a1w);c=_cls(ap);sc=s_vals[c]
  if qa>sc*R2_a:continue
  if I and((_shk==0 and qa>S*sc*R2_a)or(_shk==1 and qa<=S*sc*R2_a)):continue
  x0=_sp(Pr[0],ap)**2+_sp(Pi[0],ap)**2;x1=_sp(Pr[1],ap)**2+_sp(Pi[1],ap)**2;x2=_sp(Pr[2],ap)**2+_sp(Pi[2],ap)**2;x3=_sp(Pr[3],ap)**2+_sp(Pi[3],ap)**2;t2=x0+x1+x2+x3-1e-9;nvt+=1;ok_v=True
  for fc in facets:
   if fc[0]*x0+fc[1]*x1+fc[2]*x2+fc[3]*x3<t2:ok_v=False;break
  if not ok_v:continue
  nvo+=1
  if ag:
   C=aT[_shk];_r1p=_R_cov_sh[_shk];aL=C**q_b;_tau=2.0*math.pi
   while True:
    _g0,_g1,_g2,_g3=rng.gammavariate(2.0/q_b,1.0),rng.gammavariate(2.0/q_b,1.0),rng.gammavariate(2.0/q_b,1.0),rng.gammavariate(2.0/q_b,1.0);_gs=_g0+_g1+_g2+_g3;_rad=_r1p*(_rnd()**0.125);_r0,_r1,_r2,_r3=_rad*((_g0/_gs)**(1.0/q_b)),_rad*((_g1/_gs)**(1.0/q_b)),_rad*((_g2/_gs)**(1.0/q_b)),_rad*((_g3/_gs)**(1.0/q_b));_t0,_t1,_t2,_t3=_tau*_rnd(),_tau*_rnd(),_tau*_rnd(),_tau*_rnd();_bz8=(_r0*math.cos(_t0),_r1*math.cos(_t1),_r2*math.cos(_t2),_r3*math.cos(_t3),_r0*math.sin(_t0),_r1*math.sin(_t1),_r2*math.sin(_t2),_r3*math.sin(_t3));b1w=[round(_sp(an[i],_bz8))for i in range(8)]
    if not any(b1w):continue
    _lqb=(math.hypot(_sp(E_re[0],b1w),_sp(E_im[0],b1w))**q_b+math.hypot(_sp(E_re[1],b1w),_sp(E_im[1],b1w))**q_b+math.hypot(_sp(E_re[2],b1w),_sp(E_im[2],b1w))**q_b+math.hypot(_sp(E_re[3],b1w),_sp(E_im[3],b1w))**q_b)
    if _lqb<=aL:break
  elif aO:
   C=aT[_shk];_r1p=C+8.0;_tau=2.0*math.pi
   while True:
    _x0=-math.log(_rnd()*_rnd()+1e-300);_x1=-math.log(_rnd()*_rnd()+1e-300);_x2=-math.log(_rnd()*_rnd()+1e-300);_x3=-math.log(_rnd()*_rnd()+1e-300);_sb=_r1p*(_rnd()**0.125)/(_x0+_x1+_x2+_x3);_r0,_r1,_r2,_r3=_x0*_sb,_x1*_sb,_x2*_sb,_x3*_sb;_t0,_t1,_t2,_t3=_tau*_rnd(),_tau*_rnd(),_tau*_rnd(),_tau*_rnd();_bz8=(_r0*math.cos(_t0),_r1*math.cos(_t1),_r2*math.cos(_t2),_r3*math.cos(_t3),_r0*math.sin(_t0),_r1*math.sin(_t1),_r2*math.sin(_t2),_r3*math.sin(_t3));b1w=[round(_sp(an[i],_bz8))for i in range(8)]
    if not any(b1w):continue
    _l1b=(math.hypot(_sp(E_re[0],b1w),_sp(E_im[0],b1w))+math.hypot(_sp(E_re[1],b1w),_sp(E_im[1],b1w))+math.hypot(_sp(E_re[2],b1w),_sp(E_im[2],b1w))+math.hypot(_sp(E_re[3],b1w),_sp(E_im[3],b1w)))
    if _l1b<=C:break
  else:
   ub=[e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0)];sb=bm*(_rnd()**0.125)/_sq(_sp(ub,ub));b1w=[round(_sp(Uinv[i],ub)*sb)for i in range(8)]
   if not any(b1w)or _q1w(b1w)>R2_b:continue
  bp=_tp(b1w);a3,b3=_mz(_sz(ap),ap),_mz(_sz(bp),bp);a6,b6=_sz(a3),_sz(b3);a9,b9=_mz(a6,a3),_mz(b6,b3);yb3=_mz(y1,b3);ng=abs(_nq([a3[i]-U_BLS*yb3[i]for i in range(8)]));t1=_mz(y1,_mz(a6,b3));t2_=_mz(a4,_mz(a3,b6));t3=_mz(wy3,b9);nf=abs(_nq([a9[i]-t1[i]-t2_[i]-t3[i]for i in range(8)]))
  if ng==0 or nf==0:continue
  v2g=(ng&-ng).bit_length()-1;assert(c==0 and v2g==0)or(c==1 and v2g==12)or(c==2 and v2g>=24);l2f=math.log2(nf);l2g=math.log2(ng);ef_l=l2f+af_op;eg_l=l2g-v2g+ag_op+1.0+k2_op;_ma3=(math.sqrt(((S if(I and _shk==0)else 1.0)*sc*R2_a)/2.0))**3;_bm_k=[math.hypot(_sp(Pr[k],bp),_sp(Pi[k],bp))for k in range(4)];am=sum(2.0*math.log2(_ma3+abs(U_BLS)*(_bm_k[k]**3))for k in range(4));p=am-12.0*c;assert am>=l2g-1e-9 and p>=(l2g-v2g)-1e-9;o=max(ai,min(aj,max(int(round((p-aB)/_qg_l)),128+math.floor(p*B)-248)));assert(128-o)+math.floor((l2g-v2g)*B)<=248<=255;tgus.append(o)
  if W:
   _la0=0.5*math.log2((0.65 if _shk==0 else 0.92)*sc*R2_a/4.0);_a9=(2.0**_la0)**9;aZ=0.0
   for bq in _bm_k:
    _b9=bq**9;_mx=_a9 if _a9>_b9 else _b9;_mn=_b9 if _a9>_b9 else _a9;aZ+=2.0*math.log2(_mx+0.5*_mn+1e-12)
   a8=max(o,int(math.floor((aZ+p-aA)/_qg_l+0.5)));aI=min(127,a8-o);djs.append(aI)
  else:aI=None
  nfs.append(l2f);ngs.append(l2g);cc[c]+=1;_yv=rho_db(ef_l/lf_op,ef_l)*rho_db(eg_l/lg_op,eg_l);ys.append(_yv)
  if ret_ctx is not None:
   if len(ret_ctx)>=7 and ret_ctx[6]is not None:ysr.append(_yv*(ret_ctx[6](l2f,l2g-v2g,o,_shk,aI)if W else ret_ctx[6](l2f,l2g-v2g,o,_shk)))
   else:
    _rfo,bk,_tfu,_sbf,_sbg,_=ret_ctx[:6];ysr.append(_yv*_rfo.at_u8(l2f,_tfu,_sbf)*bk[_shk].at_u8(l2g-v2g,o,_sbg))
  _g0=math.gcd(abs(_nq(ap)),abs(_nq(bp)));_cp=True
  if _g0>1:
   _t=_g0;_d=2;_ps=[]
   while _d*_d<=_t and _d<=10000:
    if _t%_d==0:
     _ps.append(_d)
     while _t%_d==0:_t//=_d
    _d+=1 if _d==2 else 2
   if _t>1:_ps.append(_t)
   for _pp in _ps:
    _g1=pgcd_mod(ap,PHI15,_pp)
    if len(_g1)>1 and len(pgcd_mod(_g1,bp,_pp))>1:_cp=False;break
  au.append(_cp)
  if _cp:n_pr+=1;ysp.append(_yv)
 nf_m=sum(nfs)/ND;ng_m=sum(ngs)/ND;fv=nvo/nvt;J=3.0/(5.0*math.sqrt(5.0));assert abs(fv-J)<=3.0*math.sqrt(J*(1.0-J)/nvt);be=math.sqrt(sum((x-nf_m)**2 for x in nfs)/(ND*(ND-1)));bd=math.sqrt(sum((x-ng_m)**2 for x in ngs)/(ND*(ND-1)));z_nf=abs(nf_m-pool["nf_mean"])/be;z_ng=abs(ng_m-pool["ng_mean"])/bd;assert z_nf<=2.5 and z_ng<=2.5;w_cls=(225.0/256.0,225.0/2048.0,23.0/2048.0);tws=sum(wc*(sc**4)for wc,sc in zip(w_cls,s_vals))
 for c in range(3):ec=w_cls[c]*(s_vals[c]**4)/tws;assert abs(cc[c]/ND-ec)/math.sqrt(ec*(1.0-ec)/ND)<=3.0
 vol8=lambda R2:(math.pi**4/24.0)*(R2**4)/1125.0;aN=math.log2(tws*vol8(R2_a)*J/120.0);aM=math.log2(vol8(R2_b)/3.0);R=math.log2(tws*vol8(R2_a)*vol8(R2_b)*J/360.0);y_p_all=[_yv if _f else 0.0 for _yv,_f in zip(ys,au)];ym=sum(y_p_all)/ND;yse=math.sqrt(sum((x-ym)**2 for x in y_p_all)/(ND*(ND-1)));n=R+math.log2(ym);ao=yse/(ym*math.log(2.0));av=n_pr/ND;at=abs(av-pool["f_prim"])/math.sqrt(pool["f_prim"]*(1.0-pool["f_prim"])/ND);assert at<=2.5;hh=0.5*float(pool.get("hist_step",2.0));_rf_h={};_rg_h={}
 def _grf(bf):
  v=_rf_h.get(bf)
  if v is None:v=rho_db((bf+hh+af_op)/lf_op,bf+hh+af_op);_rf_h[bf]=v
  return v
 def _grg(bgo):
  v=_rg_h.get(bgo)
  if v is None:v=rho_db((bgo+hh+ag_op+1.0+k2_op)/lg_op,bgo+hh+ag_op+1.0+k2_op);_rg_h[bgo]=v
  return v
 if"hist_shells"in pool:hy_m=sum(_vsh[_k]*sum(_r[3]*_grf(_r[0])*_grg(_r[1])for _r in _hk if _r[3]>0)for _k,_hk in enumerate(pool["hist_shells"]))
 else:hy_m=sum(_r[3]*_grf(_r[0])*_grg(_r[1])for _r in pool["hist_2d"]if _r[3]>0)
 _a1=[1]+[0]*7;_ma03=(math.sqrt(R2_a/2.0))**3
 for _be in(pow_phi15_z(add_phi15_z(_a1,y_pow_z(1)),8),pow_phi15_z(add_phi15_z(_a1,y_pow_z(3)),12)):
  _nge=abs(norm_q15_z(sub_phi15_z(_a1,scale_phi15_z(U_BLS,mul_phi15_z(y1,pow_phi15_z(_be,3))))));_l2e=math.log2(_nge);_v2e=(_nge&-_nge).bit_length()-1;_bge=sum(2.0*math.log2(_ma03+abs(U_BLS)*(math.hypot(_sp(Pr[k],_be),_sp(Pi[k],_be))**3))for k in range(4));_tge=max(ai,min(aj,max(int(round((_bge-aB)/_qg_l)),128+math.floor(_bge*B)-248)));assert _bge>=_l2e-1e-9 and(128-_tge)+math.floor((_l2e-_v2e)*B)<=248<=255
 f=pool["V_kept"]+math.log2(hy_m);ar=abs(n-f)/ao;ah=pool.get("log2_Va_tot",pool["log2_Va"]);assert abs(aN-ah)<1e-4 and(not I or abs(pool["log2_Va"]-(ah-1.0))<1e-4)and abs(aM-pool["log2_Vb_all"])<1e-4 and abs(R-pool["V_kept"])<1e-4;assert ar<=2.5;_tgu_m=sum(tgus)/ND;aK=math.sqrt(sum((x-_tgu_m)**2 for x in tgus)/(ND*(ND-1)));ay=sum(_vsh[_k]*sum(_r[4]*_r[5]for _r in _hk)for _k,_hk in enumerate(pool["hist_shells"]))if pool.get("hist_enc")in("cls_tgu_v1","cls_tgu_dj_v2")else _tgu_m;aw=abs(_tgu_m-ay)/max(aK,1e-9);assert aw<=2.5
 if W:
  _dj_m=sum(djs)/ND;bc=math.sqrt(sum((x-_dj_m)**2 for x in djs)/(ND*(ND-1)));bo=sum(_vsh[_k]*sum(_r[4]*_r[6]for _r in _hk)for _k,_hk in enumerate(pool["hist_shells"]));bg=abs(_dj_m-bo)/max(bc,1e-9);assert bg<=3.0
 _res=dict(n_draws=ND,v2g_exact=True,b_ball_norm=pool.get("b_ball_norm","L2_euclidean"),l1_geom_live=h,nf_live=round(nf_m,3),ng_live=round(ng_m,3),z_nf=round(z_nf,2),z_ng=round(z_ng,2),tgu_mean_live=round(_tgu_m,3),tgu_mean_hist=round(ay,3),z_tgu=round(aw,2),cls_shares=[round(x/ND,4)for x in cc],f_vor_exact=round(J,6),f_vor_mc=round(fv,5),log2_Va_live=round(aN,4),log2_Vb_live=round(aM,4),V_kept_live=round(R,4),log2_rels_unret_live=round(n,4),log2_rels_unret_hist=round(f,4),z_rels=round(ar,2),prim_live_400=f"{n_pr}/{ND}",z_prim=round(at,2),prim_yield_ratio=round((sum(ysp)/len(ysp))/(sum(ys)/ND),4));assert 8.0*h["log2_g_ub"]<=744.0
 if ret_ctx is not None:
  _ypr=[_v if _f else 0.0 for _v,_f in zip(ysr,au)];_ymr=sum(_ypr)/ND;bh=math.sqrt(sum((x-_ymr)**2 for x in _ypr)/(ND*(ND-1)));aU=R+math.log2(_ymr);bi=bh/(_ymr*math.log(2.0));aF=ret_ctx[5];_zrr=abs(aU-aF)/bi;assert _zrr<=2.5;_rpl=math.log2(_ymr/ym);_rph=aF-f;aD=math.sqrt(sum((_ypr[ii]/_ymr-y_p_all[ii]/ym)**2 for ii in range(ND))/(ND*(ND-1)))/math.log(2.0);_zrp=abs(_rpl-_rph)/max(aD,1e-9);assert _zrp<=2.5 and aD<0.020;_res.update(log2_rels_ret_live=round(aU,4),log2_rels_ret_hist=round(aF,4),z_rels_ret=round(_zrr,2),ret_pen_live=round(_rpl,4),ret_pen_hist=round(_rph,4),se_ret_pen_b=round(aD,4),z_ret_pen=round(_zrp,2))
 return _res
def load_pkg_tables(root,load_hist=True):
 import base64,json,lzma,struct as _ST;data=json.loads((root/"cm_data.json").read_text());d=lzma.decompress(base64.b85decode((root/"cm_tables.b85").read_bytes()));f=_ST.unpack_from("<I",d,0)[0];_tb=json.loads(d[4:4+f].decode())
 if not load_hist:
  for _k in("pool","collection","la"):data[_k]=_tb["cfg_"+_k]
  data["pool"]["hist_shells"]=[[],[]];data["pool"]["hist_2d"]=[];data["pool"]["anchors"]=_tb["pool_anchors"];data["pool"]["voronoi_units_10"]=_tb["pool_vor"];data["la"]["ladder"]=_tb["la_ladder"];return data
 def _dec_hist(blob,hs_val,nd_val):
  nr,l0,l1,l2,l3,l4=_ST.unpack_from("<IIIIII",blob,0);p=24;b0=blob[p:p+l0];p+=l0;b1=blob[p:p+l1];p+=l1;b2=blob[p:p+l2];p+=l2;b3=blob[p:p+l3];p+=l3;b4=blob[p:p+l4]
  def _uv(buf,n):
   out=[];i=0
   for _ in range(n):
    v=0;sh=0
    while True:
     c=buf[i];i+=1;v|=(c&127)<<sh
     if c<128:break
     sh+=7
    out.append(v)
   return out
  dbfs=_uv(b0,nr);d=_uv(b1,nr);cps=_uv(b3,nr);cds=_uv(b4,nr);a=1.0/float(nd_val);res=[];pbf=0;pbgo=0;_he=_tb["cfg_pool"].get("hist_enc");_ct=(_he=="cls_tgu_v1");_ct2=(_he=="cls_tgu_dj_v2");b=int(_tb["cfg_pool"].get("tgu_base",60));cds2=_uv(b2,nr)if _ct2 else None
  for j in range(nr):
   dbf=dbfs[j];pbf+=dbf;pbgo=d[j]if dbf else (pbgo+d[j]);bf=pbf*hs_val;bgo=pbgo*hs_val;cp=cps[j]
   if _ct2:
    cd=cds2[j];dj=cd&127;cd2=cd>>7;cls=cd2%3;tgu=b+(cd2//3);bgm=744.0 if cls==2 else (bgo+hs_val+12*cls);res.append((bf,bgo,bgm,cp*a,(cp+cds[j])*a,tgu,dj))
   elif _ct:
    cd=b2[j];cls=cd%3;tgu=b+(cd//3);bgm=744.0 if cls==2 else (bgo+hs_val+12*cls);res.append((bf,bgo,bgm,cp*a,(cp+cds[j])*a,tgu))
   else:
    bgm=bgo+hs_val+b2[j];res.append((bf,bgo,bgm,cp*a,(cp+cds[j])*a))
  return res
 b=float(_tb["cfg_pool"].get("hist_step",0.25));a=int(_tb["cfg_pool"]["n_draws_shell"]);_hl=_tb["cfg_pool"].get("hist_layout")
 if _hl:
  e=[]
  for _fn in _hl["shell0"]:e+=_dec_hist(d[4+f:]if _fn=="cm_tables.b85"else lzma.decompress(base64.b85decode((root/_fn).read_bytes())),b,a)
  g=[]
  for _fn in _hl["shell1"]:g+=_dec_hist(lzma.decompress(base64.b85decode((root/_fn).read_bytes())),b,a)
 else:
  e=_dec_hist(d[4+f:],b,a)+_dec_hist(lzma.decompress(base64.b85decode((root/"cm_hist2.b85").read_bytes())),b,a);g=_dec_hist(lzma.decompress(base64.b85decode((root/"cm_hist3.b85").read_bytes())),b,a)
 for _k in("pool","collection","la"):data[_k]=_tb["cfg_"+_k]
 data["pool"]["hist_shells"]=[e,g];data["pool"]["hist_2d"]=e;data["pool"]["anchors"]=_tb["pool_anchors"];data["pool"]["voronoi_units_10"]=_tb["pool_vor"];data["la"]["ladder"]=_tb["la_ladder"];return data
def check_anchor_norms(anchors,M_1W,U_BLS,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z):
 import math;z3=y_pow_z(5);z3_2=mul_phi15_z(z3,z3);y1=y_pow_z(1);y2=y_pow_z(2);y3=y_pow_z(3);e=mul_phi15_z(add_phi15_z(z3,[1]+[0]*7),y2);wy3=mul_phi15_z(z3,y3)
 def val_p(n,p):
  v=0
  while n%p==0:n//=p;v+=1
  return v
 d=c=0.0
 for row in anchors:
  a=[sum(M_1W[i][j]*row["a"][j]for j in range(8))for i in range(8)];b=[sum(M_1W[i][j]*row["b"][j]for j in range(8))for i in range(8)];a3=pow_phi15_z(a,3);b3=pow_phi15_z(b,3);a6=mul_phi15_z(a3,a3);a9=mul_phi15_z(a6,a3);b6=mul_phi15_z(b3,b3);b9=mul_phi15_z(b6,b3);g_el=sub_phi15_z(a3,scale_phi15_z(U_BLS,mul_phi15_z(y1,b3)));ng=abs(norm_q15_z(g_el));t1=mul_phi15_z(y1,mul_phi15_z(a6,b3));t2=mul_phi15_z(e,mul_phi15_z(a3,b6));t3=mul_phi15_z(wy3,b9);f_el=sub_phi15_z(sub_phi15_z(sub_phi15_z(a9,t1),t2),t3);nf=abs(norm_q15_z(f_el));assert val_p(ng,2)==row["v2g"];assert val_p(nf,3)==row["v3f"]and val_p(ng,3)==row["v3g"];assert val_p(nf,5)==row["v5f"]and val_p(ng,5)==row["v5g"];f=y_pow_z(12);bt=mul_phi15_z(f,b);bt3=pow_phi15_z(bt,3);g=sub_phi15_z(a3,scale_phi15_z(U_BLS,mul_phi15_z(z3_2,bt3)));assert abs(norm_q15_z(g))==ng;d=max(d,abs(math.log2(nf)-row["nf"]));c=max(c,abs(math.log2(ng)-row["ng"]))
 assert d<1e-8 and c<1e-8;return dict(n_anchors=len(anchors),max_err_f=d,max_err_g=c,isometry_exact=True)
