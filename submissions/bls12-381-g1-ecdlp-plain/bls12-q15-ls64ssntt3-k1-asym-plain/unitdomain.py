import itertools;from decimal import Decimal,localcontext;_PI50=Decimal("3.14159265358979323846264338327950288419716939937510")
def _d_cos_sin(x):
 with localcontext()as b:
  b.prec=56;a=Decimal(2)*_PI50;x=x%a;x2=x*x;tc,ts=Decimal(1),x;sc,ss=tc,ts
  for k in range(1,45):
   tc=-tc*x2/Decimal((2*k-1)*(2*k));ts=-ts*x2/Decimal((2*k)*(2*k+1));sc+=tc;ss+=ts
   if abs(tc)<Decimal("1e-53")and abs(ts)<Decimal("1e-53"):break
  return+sc,+ss
def _d_exp(x):
 with localcontext()as c:
  c.prec=56;s=0;ax=abs(x)
  while ax>Decimal("0.25"):
   ax/=2;s+=1
  y=x/Decimal(1<<s);a=Decimal(1);b=a
  for k in range(1,60):
   a=a*y/Decimal(k);b+=a
   if abs(a)<Decimal("1e-53"):break
  for _ in range(s):b*=b
  return+b
def _d_ln(v):
 with localcontext()as b:
  b.prec=56;assert v>0;k2=0;x=v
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
  a=_ln_near1(Decimal(2));return+(_ln_near1(x)+Decimal(k2)*a)
_PL=[]
with localcontext()as _ctx:
 _ctx.prec=56
 for _k in(1,7,4,2):
  _ang=Decimal(2)*_PI50*Decimal(_k)/Decimal(15);_PL.append([_d_cos_sin(_ang*Decimal(j))for j in range(8)])
def sq_norms(u):
 with localcontext()as b:
  b.prec=56;a=[]
  for k in range(4):
   re=sum(Decimal(u[j])*_PL[k][j][0]for j in range(8));im=sum(Decimal(u[j])*_PL[k][j][1]for j in range(8));a.append(+(re*re+im*im))
  return a
def logs(u):
 with localcontext()as a:
  a.prec=56;return[+(Decimal("0.5")*_d_ln(x))for x in sq_norms(u)]
def _solve3(A,b):
 with localcontext()as c:
  c.prec=56
  def d(M):
   return(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
  D=d(A)
  if abs(D)<Decimal("1e-35"):return None
  a=[]
  for i in range(3):
   M=[row[:]for row in A]
   for r in range(3):M[r][i]=b[r]
   a.append(+(d(M)/D))
  return a
def _unit_inv(u,mul,y_pow):
 def gal(c,m):
  out=[0]*8
  for j,cj in enumerate(c):
   if cj:
    yp=y_pow((j*m)%15)
    for i in range(8):out[i]+=cj*yp[i]
  return out
 a=[1]+[0]*7
 for m in(2,4,7,8,11,13,14):a=mul(a,gal(u,m))
 p=mul(u,a)
 if p==[1]+[0]*7:return a
 assert p==[-1]+[0]*7;return[-x for x in a]
def _unit_pow(u,u_inv,e,mul):
 a=u if e>=0 else u_inv;e=abs(e);b=[1]+[0]*7
 while e:
  if e&1:b=mul(b,a)
  e>>=1
  if e:a=mul(a,a)
 return b
def _assert_exact_in_basis(target,basis_u,basis_inv,co,mul,y_pow):
 es=[int(x.to_integral_value())for x in co];a=[1]+[0]*7
 for u,ui,e in zip(basis_u,basis_inv,es):a=mul(a,_unit_pow(u,ui,e,mul))
 for m in range(15):
  b=mul(y_pow(m),a)
  if b==target or[-x for x in b]==target:return es
 raise AssertionError("Unit not an exact integer combination of basis!")
def rays(units):
 with localcontext()as d:
  d.prec=56;e=[[x-Decimal(1)for x in sq_norms(u)]for u in units]+[[Decimal(1 if i==k else 0)for k in range(4)]for i in range(4)];f=[]
  for a in itertools.combinations(range(len(e)),3):
   A=[];b=[]
   for t in a:
    c=e[t];A.append([c[0]-c[3],c[1]-c[3],c[2]-c[3]]);b.append(-c[3])
   s=_solve3(A,b)
   if s is None:continue
   X=s+[Decimal(1)-sum(s)]
   if all(sum(c[k]*X[k]for k in range(4))>=Decimal("-1e-40")for c in e):
    if not any(max(abs(x-y)for x,y in zip(X,Y))<Decimal("1e-35")for Y in f):f.append(X)
  return f
def check(units,mul,y_pow):
 with localcontext()as j:
  j.prec=56;R=rays(units);m0=min(min(X)for X in R);assert R and m0>Decimal("0.028");d=Decimal("0.5")*_d_ln(Decimal(1)/m0);L=[logs(u)for u in units];e=None
  for n in itertools.combinations(range(len(units)),3):
   if _solve3([L[i][:3]for i in n],[Decimal(1),Decimal(0),Decimal(0)])is not None:
    e=n;break
  B=[L[i]for i in e];BT=[[B[r][c]for r in range(3)]for c in range(3)];bu=[units[i]for i in e];bi=[_unit_inv(u,mul,y_pow)for u in bu]
  for u,l in zip(units,L):
   co=_solve3(BT,l[:3]);assert co is not None;_assert_exact_in_basis(u,bu,bi,co,mul,y_pow)
  p=Decimal(3)*d;m=[_solve3(BT,[Decimal(1 if i==r else 0)for r in range(3)])for i in range(3)];h=[int((p*sum(abs(m[i][r])for i in range(3))).to_integral_value())+2 for r in range(3)];g=0
  for a in range(-h[0],h[0]+1):
   for b in range(-h[1],h[1]+1):
    for c in range(-h[2],h[2]+1):
     if a==b==c==0:continue
     o=[Decimal(a)*B[0][k]+Decimal(b)*B[1][k]+Decimal(c)*B[2][k]for k in range(4)]
     if max(o)>d+Decimal("1e-30"):continue
     g+=1;f=[_d_exp(Decimal(2)*x)for x in o];assert all(sum((f[k]-Decimal(1))*X[k]for k in range(4))>=Decimal("-1e-40")for X in R)
  return dict(rays=len(R),min_ray_coord=float(round(m0,6)),lam_bound=float(round(d,4)),units_tested=g,basis=list(e),exact_decimal_prec=50)
import cmath,math,random
_D3_FP_C={};_D3_FP2_C={}
def _deg3_roots_fp(c0,c1,c2,e3,p,pgcd_mod,f=1):
 _k=(c0,c1,c2,e3,p,f);o=_D3_FP_C.get(_k)
 if o is not None:return o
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
  a0,a1,a2=pow_x((p-1)//3);n,m,l=mul3(a0,a1,a2,a0,a1,a2);k,j,i=mul3(n,m,l,a0,a1,a2);h,g,e=mul3(k,j,i,0,1,0);v,u,t=comp(a0,a1,a2,h,g,e);r0,r1,r2=mul3(a0,a1,a2,v,u,t)
  if f==4:
   c,b,a=comp(h,g,e,h,g,e);s,r,q=comp(r0,r1,r2,c,b,a);r0,r1,r2=mul3(r0,r1,r2,s,r,q)
 r0=(r0-1)%p
 if r0==0 and r1==0 and r2==0:d=9
 elif r1==0 and r2==0:d=0
 else:d=3*(len(pgcd_mod([c0,c1,c2,1],[r0,r1,r2],p))-1)
 if p<=2000:_D3_FP_C[_k]=d
 return d
def _fq2_pow(a0,a1,e,p):
 r0,r1=1,0;b0,b1=a0,a1
 while e:
  if e&1:r0,r1=(r0*b0-r1*b1)%p,(r0*b1+r1*b0-r1*b1)%p
  e>>=1
  if e:b0,b1=(b0*b0-b1*b1)%p,(2*b0*b1-b1*b1)%p
 return r0,r1
def _deg3_roots_fp2_F(e3,p,f=2):
 _k=(e3,p,f);q=_D3_FP2_C.get(_k)
 if q is not None:return q
 def mul3_2(r0a,r0b,r1a,r1b,r2a,r2b,b0a,b0b,b1a,b1b,b2a,b2b):
  q0a=(r0a*b0a-r0b*b0b)%p;q0b=(r0a*b0b+r0b*b0a-r0b*b0b)%p;q1a=(r0a*b1a-r0b*b1b+r1a*b0a-r1b*b0b)%p;q1b=(r0a*b1b+r0b*b1a-r0b*b1b+r1a*b0b+r1b*b0a-r1b*b0b)%p;q2a=(r0a*b2a-r0b*b2b+r1a*b1a-r1b*b1b+r2a*b0a-r2b*b0b)%p;q2b=(r0a*b2b+r0b*b2a-r0b*b2b+r1a*b1b+r1b*b1a-r1b*b1b+r2a*b0b+r2b*b0a-r2b*b0b)%p;q3a=(r1a*b2a-r1b*b2b+r2a*b1a-r2b*b1b)%p;q3b=(r1a*b2b+r1b*b2a-r1b*b2b+r2a*b1b+r2b*b1a-r2b*b1b)%p;q4a=(r2a*b2a-r2b*b2b)%p;q4b=(r2a*b2b+r2b*b2a-r2b*b2b)%p
  if q4a or q4b:
   q3a=(q3a-(q4a-q4b))%p;q3b=(q3b-q4a)%p;q2a=(q2a-q4a)%p;q2b=(q2b-q4b)%p;q1a=(q1a-q4b)%p;q1b=(q1b+q4a-q4b)%p
  if q3a or q3b:
   q2a=(q2a-(q3a-q3b))%p;q2b=(q2b-q3a)%p;q1a=(q1a-q3a)%p;q1b=(q1b-q3b)%p;q0a=(q0a-q3b)%p;q0b=(q0b+q3a-q3b)%p
  return q0a,q0b,q1a,q1b,q2a,q2b
 ee=(p*p-1)//3 if f==4 else e3;r0a,r0b,r1a,r1b,r2a,r2b=1,0,0,0,0,0
 for bt in bin(ee)[2:]:
  t=r0a*r0a;m=r0b*r0b;s=r1a*r1a;l=r1b*r1b;r=r2a*r2a;k=r2b*r2b;q0a=t-m;q0b=r0b*(2*r0a-r0b);q1a=2*(r0a*r1a-r0b*r1b);q1b=2*(r0a*r1b+r0b*(r1a-r1b));q2a=2*(r0a*r2a-r0b*r2b)+s-l;q2b=2*(r0a*r2b+r0b*(r2a-r2b))+r1b*(2*r1a-r1b);q3a=2*(r1a*r2a-r1b*r2b);q3b=2*(r1a*r2b+r1b*(r2a-r2b));q4a=r-k;q4b=r2b*(2*r2a-r2b)
  if q4a or q4b:q3a-=q4a-q4b;q3b-=q4a;q2a-=q4a;q2b-=q4b;q1a-=q4b;q1b+=q4a-q4b
  if q3a or q3b:q2a-=q3a-q3b;q2b-=q3a;q1a-=q3a;q1b-=q3b;q0a-=q3b;q0b+=q3a-q3b
  q0a%=p;q0b%=p;q1a%=p;q1b%=p;q2a%=p;q2b%=p
  if bt=="1":
   if q2a or q2b:r0a=(-q2b)%p;r0b=(q2a-q2b)%p;r1a=(q0a-q2a)%p;r1b=(q0b-q2b)%p;r2a=(q1a-q2a+q2b)%p;r2b=(q1b-q2a)%p
   else:r0a,r0b,r1a,r1b,r2a,r2b=0,0,q0a,q0b,q1a,q1b
  else:r0a,r0b,r1a,r1b,r2a,r2b=q0a,q0b,q1a,q1b,q2a,q2b
 if f==4:
  a2=mul3_2(r0a,r0b,r1a,r1b,r2a,r2b,r0a,r0b,r1a,r1b,r2a,r2b);a3=mul3_2(*a2,r0a,r0b,r1a,r1b,r2a,r2b);tp=mul3_2(*a3,0,0,1,0,0,0);a=mul3_2(*tp,*tp)
  def _sc(ca,cb,xa,xb):return(ca*xa-cb*xb)%p,(ca*xb+cb*xa-cb*xb)%p
  u0=_sc(r1a,r1b,tp[0],tp[1]);v0=_sc(r2a,r2b,a[0],a[1]);u1=_sc(r1a,r1b,tp[2],tp[3]);v1=_sc(r2a,r2b,a[2],a[3]);u2=_sc(r1a,r1b,tp[4],tp[5]);v2=_sc(r2a,r2b,a[4],a[5]);r0a,r0b,r1a,r1b,r2a,r2b=mul3_2(r0a,r0b,r1a,r1b,r2a,r2b,(r0a+u0[0]+v0[0])%p,(r0b+u0[1]+v0[1])%p,(u1[0]+v1[0])%p,(u1[1]+v1[1])%p,(u2[0]+v2[0])%p,(u2[1]+v2[1])%p,)
 z=(0,0);B=[((r0a-1)%p,r0b),(r1a,r1b),(r2a,r2b)]
 while len(B)>1 and B[-1]==z:B.pop()
 if B==[z]:c=9
 elif len(B)==1:c=0
 else:
  A=[(0,p-1),(1,0),(1,1),(1,0)]
  while B!=[z]:
   db=len(B)-1;ba,bb=B[-1];n=pow((ba*ba-ba*bb+bb*bb)%p,-1,p);e=((ba-bb)*n)%p;b=((-bb)*n)%p
   while len(A)-1>=db and A!=[z]:
    o,j=A[-1];f0=(o*e-j*b)%p;f1=(o*b+j*e-j*b)%p;g=len(A)-1-db
    for i in range(db):
     h,d=B[i]
     if h or d:
      p0=(f0*h-f1*d)%p;p1=(f0*d+f1*h-f1*d)%p;A[g+i]=((A[g+i][0]-p0)%p,(A[g+i][1]-p1)%p)
    A[-1]=z
    while len(A)>1 and A[-1]==z:A.pop()
   A,B=B,A
  c=3*(len(A)-1)
 if p<=2000:_D3_FP2_C[_k]=c
 return c
def verify_murphy_alpha_live(op,U_bls,primes_upto,pgcd_mod,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,rho_db):
 import math;w=y_pow_z(5);w2=mul_phi15_z(w,w);aa=add_phi15_z(w,[1]+[0]*7);aj=sub_phi15_z([1]+[0]*7,w);assert abs(norm_q15_z(aj))==81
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
 y5=(0,1);w5=_p25(y5,5);Z=_p25(y5,2);Y=_p25(y5,3);ad=((w5[0]+1)%5,w5[1])
 for c0 in range(5):
  for c1 in range(5):
   x=(c0,c1);x3=_p25(x,3);x6=_m25(x3,x3);x9=_m25(x6,x3);assert((x3[0]-3*y5[0])%5,(x3[1]-3*y5[1])%5)!=(0,0);t1=_m25(y5,x6);t2=_m25(_m25(ad,Z),x3);t3=_m25(w5,Y);assert((x9[0]-t1[0]-t2[0]-t3[0])%5,(x9[1]-t1[1]-t2[1]-t3[1])%5)!=(0,0)
 H=[[(idx//(3**j))%3 for j in range(4)]+[0]*4 for idx in range(81)];from verify_q15_descent import _mul_z as _mz,_sqr_z as _sz,_norm_q15 as _nq;ai=[U_bls*x for x in w2]
 def _vp3(el):
  n=abs(_nq(el));c=0
  while n and n%3==0:n//=3;c+=1
  return c
 U=T=0.0
 for r0 in H:
  ah=_mz(_sz(r0),r0)
  if _vp3([ah[i]-ai[i]for i in range(8)])>0:
   ae=[_vp3([x3[i]-ai[i]for i in range(8)])for r1 in H for _p in(_mz(aj,r1),)for _x in([r0[i]+_p[i]for i in range(8)],)for x3 in(_mz(_sz(_x),_x),)];assert set(ae)=={4};T+=4.0
  V=_sz(ah);ak=_mz(V,ah);am=_mz(aa,V)
  if _vp3([ak[i]+am[i]+ah[i]-w[i]for i in range(8)])>0:
   F=[]
   for r1 in H:
    _p=_mz(aj,r1);x=[r0[i]+_p[i]for i in range(8)];x3=_mz(_sz(x),x);x6=_sz(x3);x9=_mz(x6,x3);t1=_mz(aa,x6);F.append(_vp3([x9[i]+t1[i]+x3[i]-w[i]for i in range(8)]))
   assert len(set(F))==1 and F[0]in(4,8);U+=float(F[0])
 assert abs(T/82.0-2.0/41.0)<1e-12 and abs(U/82.0-8.0/41.0)<1e-12;af=1.0+(0.5-U/82.0)*math.log2(3.0)+0.25*math.log2(5.0);ag=(0.5-T/82.0)*math.log2(3.0)+0.25*math.log2(5.0);S=R=0.0;z=s=0;N=L=D=C=0.0;y=0.0;A=0
 for p in primes_upto(50000):
  if p in(2,3,5):continue
  x,f=p%15,1
  while x!=1:x=(x*p)%15;f+=1
  g=8//f;q=p**f;e3=(q-1)//3;v=u=0
  if p%3==1:
   al=(p-1)//3;w1=next(t for b in range(2,p)if(t:=pow(b,al,p))!=1)
   for wv in(w1,(w1*w1)%p):
    ab=(U_bls*wv*wv)%p
    if ab and pow(ab,e3%(p-1),p)==1:u+=(g//2)*3
    if p not in(19,67):v+=(g//2)*_deg3_roots_fp((-wv)%p,1,(wv+1)%p,e3,p,pgcd_mod,f)
  else:
   X=(-U_bls)%p
   if X and _fq2_pow(X,X,e3%(p*p-1),p)==(1,0):u+=g*3
   if p not in(19,67):v+=g*_deg3_roots_fp2_F(e3,p,f)
  af+=(1.0/(p-1)-f*v*q/(q*q-1.0))*math.log2(p);ag+=(1.0/(p-1)-f*u*q/(q*q-1.0))*math.log2(p)
  if p>=5000:
   W=((1.0/(p-1)-f*v*q/(q*q-1.0))+(1.0/(p-1)-f*u*q/(q*q-1.0)))*p;y+=W*W;A+=1
  if p<=500:
   if p not in(19,67):z+=1
   S,R=af,ag
  if p<=10000:N,L=af,ag
  if p<=25000:D,C=af,ag
  if p not in(19,67):s+=1
 lg,lf=float(op["lg"]),float(op["lf"]);M,K,O=float(op["alpha_f"]),float(op["alpha_g_ge3"]),float(op["kap2_g"]);d=0.0
 for o in range(640,702,4):
  I=2.0*rho_db(o/lg,o)-rho_db((o-1.0)/lg,o-1.0);J=rho_db((o+1.0+O)/lg,o+1.0+O);d=max(d,abs(math.log2(J/I)))
 P=50000.0;ac=math.log(2.0);Q=y/max(1,A);k=math.sqrt(Q*(math.log(P)+1.0)/(P*ac*ac));G=max(math.log2(556.0/lf)/lf,math.log2(685.0/lg)/lg);h=k*G;E=af+ag;B=M+K;m=B-E;l=abs(E-(D+C));assert af<=M and ag<=K and m>0.015 and l<0.02 and h<0.010;assert d<0.002;return dict(exact_p2_f_roots=0,exact_p5_fg_roots=0,exact_p3_ev_f="8/41",exact_p3_ev_g="2/41",unram_primes_7_50k=s,alpha_sum_10k=round(N+L,5),alpha_sum_25k=round(D+C,5),alpha_f_50k=round(af,5),alpha_g_ge3_50k=round(ag,5),declared_alpha_f=M,declared_alpha_g_ge3=K,conservative_norm_cushion_50k=round(m,5),delta_sum_25k_to_50k=round(l,5),emp_tail_rms_norm_bits=round(k,5),emp_tail_rms_yield_bits=round(h,5),kap2_g_max_err_bits=round(d,6),checks_ok=True)
def verify_real_fb_joint_coll(vor_units,build_G1w,build_WS_1w,mat_mul,M_1W,PHI15,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,pgcd_mod,primes_upto,rho_db,Retention):
 import cmath,math,random;H=-2;R2=30.0;aN=2048;v=26;LP=1<<v;T_CAP=56;B=56;A=28;ND=1200;assert H%30==(-0xd201000000010000)%30==28;w=y_pow_z(5);wp1=add_phi15_z(w,[1]+[0]*7);w2=y_pow_z(10)
 import verify_q15_descent as _VD,q15_exact_h5_diag as _QE;_is_p=_VD._is_prime;_br=_QE._brent
 X=(0.5-8.0/41.0)*math.log2(3.0)+0.25*math.log2(5.0);V=(0.5-2.0/41.0)*math.log2(3.0)+0.25*math.log2(5.0)
 for p in primes_upto(2000):
  if p in(2,3,5):continue
  x,f=p%15,1
  while x!=1:x=(x*p)%15;f+=1
  g=8//f;q=p**f;e3=(q-1)//3;D=C=0
  if p%3==1:
   w1=next(pow(b,(p-1)//3,p)for b in range(2,p)if pow(b,(p-1)//3,p)!=1)
   for wv in(w1,(w1*w1)%p):
    az=(H*wv*wv)%p
    if az and pow(az,e3%(p-1),p)==1:C+=(g//2)*3
    if p not in(19,67):D+=(g//2)*_deg3_roots_fp((-wv)%p,1,(wv+1)%p,e3,p,pgcd_mod,f)
  else:
   au=(-H)%p
   if au and _fq2_pow(au,au,e3%(p*p-1),p)==(1,0):C+=g*3
   if p not in(19,67):D+=g*_deg3_roots_fp2_F(e3,p,f)
  X+=(1.0/(p-1)-f*D*q/(q*q-1.0))*math.log2(p);V+=(1.0/(p-1)-f*C*q/(q*q-1.0))*math.log2(p)
 l_s=math.log2(aN);l_lp=float(v);ret_coll=Retention(l_lp,l_s,prime_min=max(primes_upto(aN)),explicit_bits=12,step=0.25,max_bits=160,tilt=0.05,odd=1)
 def _side_mod(b_odd,alpha_odd):
  if b_odd<l_s:return 1.0
  ef=b_odd+alpha_odd+1.0525;return min(1.0,rho_db(ef/l_lp,ef)*ret_coll.at(b_odd,160.0,T_CAP))
 P_tiny=math.prod(primes_upto(128));P_sm=math.prod(p for p in primes_upto(aN)if p>128);P_mid=math.prod(p for p in primes_upto(8192)if p>aN);_gcd=math.gcd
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
  st=[r2]
  while st:
   m=st.pop()
   if m<=LP:continue
   if _is_p(m):return False
   a=_br(m,rmax=2048,mb=32)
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
 aP=[_su([1.0 if j==c else 0.0 for j in range(8)])for c in range(8)];aO=[[aP[c][r]for c in range(8)]for r in range(8)];E=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];aa=[[abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in E]for u in vor_units];MU=[[sum(M_1W[i][k]*aO[k][j]for k in range(8))for j in range(8)]for i in range(8)];Zr=[[sum(MU[m][j]*(z**m).real for m in range(8))for j in range(8)]for z in E];Zi=[[sum(MU[m][j]*(z**m).imag for m in range(8))for j in range(8)]for z in E];Z=[];aw=[[1 if i==j else 0 for j in range(8)]for i in range(8)]
 for _ in range(4):
  av=aw
  for _ in range(3):Z.append(av);av=mat_mul(W,av)
  aw=mat_mul(S,aw)
 import operator as _OP;from verify_q15_descent import _mul_z as _mz,_sqr_z as _sz,_norm_q15 as _nq;sp=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));Y=[(tuple(M8[2][j]-M8[4][j]-M8[6][j]for j in range(8)),tuple(M8[3][j]-M8[5][j]-M8[7][j]for j in range(8)),*(tuple(row)for row in M8))for M8 in Z];U0,U1,U2,U3,U4,U5,U6,U7=aO;G0,G1,G2,G3,G4,G5,G6,G7=G;M0,M1,M2,M3,M4,M5,M6,M7=M_1W;aL,aJ,aH,aF=Zr;aM,aK,aI,aG=Zi;f0,f1,f2,f3,f4,f5,f6,f7,f8,f9=aa;aC=random.Random(20261121);e=aC.random;ac=math.sqrt;af=math.log;ag=math.cos;ae=math.sin;ab=2.0*math.pi;Q=P=F=aB=M=K=J=0;U=T=R=0.0;aj=ai=0.0
 while aB<ND:
  t0=e()*ab;r0=ac(-2.0*af(1.0-e()));t1=e()*ab;r1=ac(-2.0*af(1.0-e()));t2=e()*ab;r2=ac(-2.0*af(1.0-e()));t3=e()*ab;r3=ac(-2.0*af(1.0-e()));ua=(ag(t0)*r0,ae(t0)*r0,ag(t1)*r1,ae(t1)*r1,ag(t2)*r2,ae(t2)*r2,ag(t3)*r3,ae(t3)*r3);x0=sp(aL,ua)**2+sp(aM,ua)**2;x1=sp(aJ,ua)**2+sp(aK,ua)**2;x2=sp(aH,ua)**2+sp(aI,ua)**2;x3=sp(aF,ua)**2+sp(aG,ua)**2;t2=(x0+x1+x2+x3)*(1.0-1e-9)
  if not(f0[0]*x0+f0[1]*x1+f0[2]*x2+f0[3]*x3>=t2 and f1[0]*x0+f1[1]*x1+f1[2]*x2+f1[3]*x3>=t2 and f2[0]*x0+f2[1]*x1+f2[2]*x2+f2[3]*x3>=t2 and f3[0]*x0+f3[1]*x1+f3[2]*x2+f3[3]*x3>=t2 and f4[0]*x0+f4[1]*x1+f4[2]*x2+f4[3]*x3>=t2 and f5[0]*x0+f5[1]*x1+f5[2]*x2+f5[3]*x3>=t2 and f6[0]*x0+f6[1]*x1+f6[2]*x2+f6[3]*x3>=t2 and f7[0]*x0+f7[1]*x1+f7[2]*x2+f7[3]*x3>=t2 and f8[0]*x0+f8[1]*x1+f8[2]*x2+f8[3]*x3>=t2 and f9[0]*x0+f9[1]*x1+f9[2]*x2+f9[3]*x3>=t2):continue
  sa=ac(R2*(e()**0.25))/ac(sp(ua,ua));y=[round(sp(U0,ua)*sa),round(sp(U1,ua)*sa),round(sp(U2,ua)*sa),round(sp(U3,ua)*sa),round(sp(U4,ua)*sa),round(sp(U5,ua)*sa),round(sp(U6,ua)*sa),round(sp(U7,ua)*sa)]
  if not any(y)or(y[0]*sp(G0,y)+y[1]*sp(G1,y)+y[2]*sp(G2,y)+y[3]*sp(G3,y)+y[4]*sp(G4,y)+y[5]*sp(G5,y)+y[6]*sp(G6,y)+y[7]*sp(G7,y))>R2:continue
  t0=e()*ab;r0=ac(-2.0*af(1.0-e()));t1=e()*ab;r1=ac(-2.0*af(1.0-e()));t2=e()*ab;r2=ac(-2.0*af(1.0-e()));t3=e()*ab;r3=ac(-2.0*af(1.0-e()));ub=(ag(t0)*r0,ae(t0)*r0,ag(t1)*r1,ae(t1)*r1,ag(t2)*r2,ae(t2)*r2,ag(t3)*r3,ae(t3)*r3);sb=ac(R2*(e()**0.25))/ac(sp(ub,ub));b0=[round(sp(U0,ub)*sb),round(sp(U1,ub)*sb),round(sp(U2,ub)*sb),round(sp(U3,ub)*sb),round(sp(U4,ub)*sb),round(sp(U5,ub)*sb),round(sp(U6,ub)*sb),round(sp(U7,ub)*sb)]
  if not any(b0)or(b0[0]*sp(G0,b0)+b0[1]*sp(G1,b0)+b0[2]*sp(G2,b0)+b0[3]*sp(G3,b0)+b0[4]*sp(G4,b0)+b0[5]*sp(G5,b0)+b0[6]*sp(G6,b0)+b0[7]*sp(G7,b0))>R2:continue
  ad=None
  for aE,aD,m0,m1,m2,m3,m4,m5,m6,m7 in Y:
   aA=sp(aE,b0);at=sp(aD,b0)
   if(aA>at and at>=0)or(aA==0 and at==0):
    ao=(sp(m0,b0),sp(m1,b0),sp(m2,b0),sp(m3,b0),sp(m4,b0),sp(m5,b0),sp(m6,b0),sp(m7,b0))
    if _in_D12(ao):ad=ao;break
  if ad is None:continue
  ap=[sp(M0,y),sp(M1,y),sp(M2,y),sp(M3,y),sp(M4,y),sp(M5,y),sp(M6,y),sp(M7,y)];bp=[sp(M0,ad),sp(M1,ad),sp(M2,ad),sp(M3,ad),sp(M4,ad),sp(M5,ad),sp(M6,ad),sp(M7,ad)];na,nb=abs(_nq(ap)),abs(_nq(bp))
  if na<=1 or nb<=1:continue
  g0=math.gcd(na,nb);cp=True
  if g0>1:
   ps=set();ah=[g0]
   while ah:
    v0=ah.pop()
    if v0<=1:continue
    if _is_p(v0):ps.add(v0)
    else:
     d=_br(v0,rmax=2048,mb=32)
     if 1<d<v0:ah.append(d);ah.append(v0//d)
     else:ps.add(v0)
   for pp in ps:
    g1=pgcd_mod(ap,PHI15,pp)
    if len(g1)>1 and len(pgcd_mod(g1,bp,pp))>1:cp=False;break
  if not cp:continue
  a3,b3=_mz(_sz(ap),ap),_mz(_sz(bp),bp);x0,x1,x2,x3,x4,x5,x6,x7=b3;ng=abs(_nq((a3[0]+2*(-x0+x3+x4+x5),a3[1]+2*(-x1-x3+x6),a3[2]+2*(-x2-x4+x7),a3[3]+2*x4,a3[4]+2*(-x3-x4),a3[5]+2*(-x0+x3),a3[6]+2*(-x1+x4),a3[7]+2*(-x2-x3-x4))));s1=_mz(a3,(a3[0]+x0-x3-x4-x5,a3[1]+x1+x3-x6,a3[2]+x2+x4-x7,a3[3]-x4,a3[4]+x3+x4,a3[5]+x0-x3,a3[6]+x1-x4,a3[7]+x2+x3+x4));b6=_sz(b3);s2=_mz(a3,(s1[0]+b6[0],s1[1]+b6[1],s1[2]+b6[2],s1[3]+b6[3],s1[4]+b6[4],s1[5]+b6[5],s1[6]+b6[6],s1[7]+b6[7]));y0,y1,y2,y3,y4,y5,y6,y7=_mz(b6,b3);nf=abs(_nq((s2[0]+y3+y4+y5,s2[1]-y3+y6,s2[2]-y4+y7,s2[3]+y3+y4,s2[4]-y3,s2[5]-y0+y3+y5,s2[6]-y1+y4+y6,s2[7]-y2-y3-y4+y7)))
  if nf<=1 or ng<=1:continue
  aB+=1;ay=(nf&-nf).bit_length()-1;ax=(ng&-ng).bit_length()-1;bf=math.log2(nf)-ay;bg=math.log2(ng)-ax;aj+=bf;ai+=bg;O=_strip_sm(nf>>ay);N=_strip_sm(ng>>ax);ar=(O==1)or(O.bit_length()<=B);aq=(N==1)or(N.bit_length()<=A);M+=ar;K+=aq;J+=(ar and aq);an=_is_ret_rem(O);am=_is_ret_rem(N);Q+=an;P+=am;F+=(an and am);al=_side_mod(bf,X);ak=_side_mod(bg,V);U+=al;T+=ak;R+=al*ak
 rj=F/R;assert F>=25 and 0.80<=rj<=1.35 and 0.80<=Q/U<=1.25 and 0.85<=P/T<=1.20;l=M/ND;h=K/ND;assert 0.10<l<0.90 and 0.10<h<0.90;I=l*h;o=(J/ND)/max(I,1e-12);assert 0.70<=o<=1.30;return dict(poly_pair="exact_deg72_f_and_deg24_g_Utoy_minus2_mod30_eq_28",n_pairs=ND,B_sieve=aN,LP_bits=v,T_ret_cap=T_CAP,T_surv_cap_f=B,T_surv_cap_g=A,surv_f_frac=round(l,4),surv_g_frac=round(h,4),mean_nf_bits=round(aj/ND,2),mean_ng_bits=round(ai/ND,2),obs_f=Q,mod_f=round(U,2),obs_g=P,mod_g=round(T,2),obs_joint=F,mod_joint=round(R,2),obs_over_mod_joint=round(rj,4),obs_over_mod_bits=round(math.log2(rj),4),surv_cap_fg_ratio=round(o,4),checks_ok=True)
def verify_pool_2adic_live(pool,op,build_G1w,build_WS_1w,mat_mul,M_1W,PHI15,U_BLS,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z,pgcd_mod,rho_db,run_ht_mc=True,ht_only=False,ret_ctx=None):
 import cmath,math,random;A2,cx,s_vals=pool["A2_prod"],pool["r_ab"],pool["s_vals"];R2_a,bN=A2*cx,A2/cx;G=build_G1w();L=[[0.0]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i+1):
   s=G[i][j]-sum(L[i][k]*L[j][k]for k in range(j));L[i][j]=math.sqrt(s)if i==j else s/L[j][j]
 Um=[[L[j][i]for j in range(8)]for i in range(8)]
 def _su(rhs):
  x=[0.0]*8
  for i in range(7,-1,-1):x[i]=(rhs[i]-sum(Um[i][j]*x[j]for j in range(i+1,8)))/Um[i][i]
  return x
 e3=[_su([1.0 if j==c else 0.0 for j in range(8)])for c in range(8)];d8=[[e3[c][r]for c in range(8)]for r in range(8)];ad=[cmath.exp(2j*math.pi*k/15.0)for k in(1,7,4,2)];facets=[[abs(sum(u[j]*(z**j)for j in range(8)))**2 for z in ad]for u in pool["voronoi_units_10"]];Pr=[[((z**j).real)for j in range(8)]for z in ad];Pi=[[((z**j).imag)for j in range(8)]for z in ad];z3=y_pow_z(5);y1=y_pow_z(1);y2=y_pow_z(2);y3=y_pow_z(3);a4=mul_phi15_z(add_phi15_z(z3,[1]+[0]*7),y2);dJ=mul_phi15_z(z3,y3)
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
 lf_op,lg_op,af_op,ag_op,k2_op=float(op["lf"]),float(op["lg"]),float(op["alpha_f"]),float(op["alpha_g_ge3"]),float(op["kap2_g"]);aO=(pool.get("b_ball_norm")=="L1_complex_place");ag=(pool.get("b_ball_norm")=="Lq_complex_place");dO=float(pool.get("b_lq_exp",1.0))if ag else 1.0;cb=None;E_re=E_im=an=None;h=None
 if aO or ag:
  E_re=[[sum(M_1W[m][j]*Pr[k][m]for m in range(8))for j in range(8)]for k in range(4)];E_im=[[sum(M_1W[m][j]*Pi[k][m]for m in range(8))for j in range(8)]for k in range(4)];_M8=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(E_re+E_im)]
  for _c in range(8):
   bM=max(range(_c,8),key=lambda r:abs(_M8[r][_c]));_M8[_c],_M8[bM]=_M8[bM],_M8[_c];em=_M8[_c][_c];_M8[_c]=[x/em for x in _M8[_c]]
   for _r in range(8):
    if _r!=_c and _M8[_r][_c]!=0.0:_f=_M8[_r][_c];_M8[_r]=[_M8[_r][j]-_f*_M8[_c][j]for j in range(16)]
  an=[row[8:]for row in _M8]
 if ag:
  cb=float(pool["R1_b"]);dP=list(pool["R1_shells"]);assert abs(cb-dP[0])<1e-6 and 0.5<=dO<=1.0;el=(16.0*(math.pi**4)*(math.gamma(1.0+2.0/dO)**4)/math.gamma(1.0+8.0/dO))/1125.0;aq=0.5*sum(el*(rk**8)for rk in dP);ab=(math.pi**4/24.0)*(bN**4)/1125.0;assert abs(aq-ab)/ab<1e-4;dY=[0.0,0.0,0.0,0.0];F=0.0
  for eZ in range(256):
   eU=[0.5 if((eZ>>j)&1)else -0.5 for j in range(8)];ex=[math.hypot(_sp(E_re[k],eU),_sp(E_im[k],eU))for k in range(4)]
   for k in range(4):
    if ex[k]>dY[k]:dY[k]=ex[k]
   aP=(sum(v**dO for v in ex))**(1.0/dO)
   if aP>F:F=aP
  eB=sum(m**dO for m in dY);dR=[((rk**dO)+eB)**(1.0/dO)for rk in dP];assert eB<9.0 and all(rc>rk for rc,rk in zip(dR,dP));g=2.0**(-1.0/dO);assert abs(g-float(pool["L_max_coeff"]))<1e-12;H=float(pool["Lb_over_R1_charged"]);ed=math.cos;dW=math.sin;e2=math.hypot;_sq=math.sqrt;_q34=abs(dO-0.75)<1e-12;dQ=2.0*math.pi
  if ht_only:h=dict(b_ball_norm="Lq_complex_place",q_b=dO,R1_shells=dP,R_cov_shells=[round(x,2)for x in dR],L_max_coeff=round(g,6),lb_over_r1_charged=H)
  else:
   aY=random.Random(20261124);eV=aY.random;l=0.0
   for _ in range(200):
    d7=[aY.gammavariate(2.0/dO,1.0)for _ in range(4)];aH=sum(d7);dV=eV()**0.125;d6=[dV*((gv/aH)**(1.0/dO))for gv in d7];d5=[dQ*eV()for _ in range(4)];d3=[d6[k]*ed(d5[k])for k in range(4)];dS=[d6[k]*dW(d5[k])for k in range(4)];cj,ch,cf,cd=d3;ck,ci,cg,ce=dS[0]**2,dS[1]**2,dS[2]**2,dS[3]**2;cm,cp=0.0,g+0.01;bB=0.5*dO
    for _ in range(22):
     _m=0.5*(cm+cp)
     if _q34:s0=_sq(_sq((cj+_m)**2+ck));s1=_sq(_sq((ch+_m)**2+ci));s2=_sq(_sq((cf+_m)**2+cg));s3=_sq(_sq((cd+_m)**2+ce));_v=s0*_sq(s0)+s1*_sq(s1)+s2*_sq(s2)+s3*_sq(s3)
     else:_v=((cj+_m)**2+ck)**bB+((ch+_m)**2+ci)**bB+((cf+_m)**2+cg)**bB+((cd+_m)**2+ce)**bB
     if _v<=1.0:cm=_m
     else:cp=_m
    dm,cq=-(g+0.01),0.0
    for _ in range(22):
     _m=0.5*(dm+cq)
     if _q34:s0=_sq(_sq((cj+_m)**2+ck));s1=_sq(_sq((ch+_m)**2+ci));s2=_sq(_sq((cf+_m)**2+cg));s3=_sq(_sq((cd+_m)**2+ce));_v=s0*_sq(s0)+s1*_sq(s1)+s2*_sq(s2)+s3*_sq(s3)
     else:_v=((cj+_m)**2+ck)**bB+((ch+_m)**2+ci)**bB+((cf+_m)**2+cg)**bB+((cd+_m)**2+ce)**bB
     if _v<=1.0:cq=_m
     else:dm=_m
    if(cm-cq)>l:l=cm-cq
   assert l<=g+1e-6;e5=[Pr[k][:]for k in range(4)]+[Pi[k][:]for k in range(4)];_MV=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(e5)]
   for _c in range(8):
    bM=max(range(_c,8),key=lambda r:abs(_MV[r][_c]));_MV[_c],_MV[bM]=_MV[bM],_MV[_c];em=_MV[_c][_c];_MV[_c]=[x/em for x in _MV[_c]]
    for _r in range(8):
     if _r!=_c and _MV[_r][_c]!=0.0:_f=_MV[_r][_c];_MV[_r]=[_MV[_r][j]-_f*_MV[_c][j]for j in range(16)]
   eA=[row[8:]for row in _MV];E=max(math.hypot(eA[j][k],eA[j][k+4])for j in range(8)for k in range(4));T=math.sqrt(max(s_vals)*R2_a/2.0);D=max(dP);aJ=E*(T**3);af=E*(D**3);aV=aJ+abs(U_BLS)*af;aX=E*((T**9)+(T**6)*(D**3)+(T**3)*(D**6)+(D**9));assert aJ<(1<<30)and af<(1<<31)and aV<(1<<95)and aX<(1<<94);h=dict(b_ball_norm="Lq_complex_place",q_b=dO,R1_shells=dP,R_cov_shells=[round(x,2)for x in dR],M_k_256=[round(x,4)for x in dY],E_q_exact_256=round(eB,6),rounding_cell_exact_cover_ok=True,C1_pow=round(E,6),log2_b3_ub=round(math.log2(af),2),log2_g_ub=round(math.log2(aV),2),log2_f_ub=round(math.log2(aX),2),delta_q_max_256=round(F,4),L_max_coeff=round(g,6),max_span_u_200=round(l,5),lb_over_r1_charged=H)
  if run_ht_mc:
   al=random.Random(20261141);eT=al.random;A=400 if ht_only else 800;Q=[];a_=float(int(round(0.086*dP[0])));ew=[a_*(math.sqrt(5.0)if k in(1,4)else -math.sqrt(5.0))for k in(1,7,4,2)];ae=[t for t in range(-500,501)if sum(abs(t+v)**dO for v in ew)<=(dP[0]**dO)];ac=ae[-1]-ae[0]+1;assert ac<=int(math.floor(g*dP[0]))+1<=422<449
   for aR,c1 in enumerate(dP):
    bz=c1**dO;bj=dR[aR];dZ=[];eb=[];aE=0;bR=0
    while len(dZ)<A:
     d7=[al.gammavariate(2.0/dO,1.0)for _ in range(4)];aH=sum(d7);dV=bj*(eT()**0.125);d6=[dV*((gv/aH)**(1.0/dO))for gv in d7];d5=[dQ*eT()for _ in range(4)];ej=(d6[0]*ed(d5[0]),d6[1]*ed(d5[1]),d6[2]*ed(d5[2]),d6[3]*ed(d5[3]),d6[0]*dW(d5[0]),d6[1]*dW(d5[1]),d6[2]*dW(d5[2]),d6[3]*dW(d5[3]));ek=[round(_sp(an[i],ej))for i in range(8)]
     if not any(ek):continue
     d3=[_sp(E_re[k],ek)for k in range(4)];dS=[_sp(E_im[k],ek)for k in range(4)]
     if _q34:s0=_sq(_sq(d3[0]**2+dS[0]**2));s1=_sq(_sq(d3[1]**2+dS[1]**2));s2=_sq(_sq(d3[2]**2+dS[2]**2));s3=_sq(_sq(d3[3]**2+dS[3]**2));c6=s0*_sq(s0)+s1*_sq(s1)+s2*_sq(s2)+s3*_sq(s3)
     else:c6=sum(e2(d3[k],dS[k])**dO for k in range(4))
     if c6>bz:continue
     O,N,M,K=d3[0]-ek[0],d3[1]-ek[0],d3[2]-ek[0],d3[3]-ek[0];aa,Z,Y,X=dS[0]*dS[0],dS[1]*dS[1],dS[2]*dS[2],dS[3]*dS[3];_hq=0.5*dO;aG=1.0/dO;U,V=10**9,-10**9;bA=[]
     if _q34:
      def _fvt(t):t0=O+t;t1=N+t;t2=M+t;t3=K+t;s0=_sq(_sq(t0*t0+aa));s1=_sq(_sq(t1*t1+Z));s2=_sq(_sq(t2*t2+Y));s3=_sq(_sq(t3*t3+X));return s0*_sq(s0)+s1*_sq(s1)+s2*_sq(s2)+s3*_sq(s3)
     else:
      def _fvt(t):t0=O+t;t1=N+t;t2=M+t;t3=K+t;return(t0*t0+aa)**_hq+(t1*t1+Z)**_hq+(t2*t2+Y)**_hq+(t3*t3+X)**_hq
     for cr in(ek[0],round(-O),round(-N),round(-M),round(-K)):
      aS=False
      for co,b5 in bA:
       if co<=cr<=b5:aS=True;break
      if aS:continue
      b7=_fvt(cr)
      if b7<=bz:
       bO=cr;_hk=cr;bP=b7
       while True:
        bY=bz-bP;bx=int((bY*0.25)**aG)if bY>4.0 else 1
        if bx<1:bx=1
        bP=_fvt(_hk+bx)
        if bP<=bz:_hk+=bx
        elif bx>1:
         while _fvt(_hk+1)<=bz:_hk+=1
         break
        else:break
       bP=b7
       while True:
        bY=bz-bP;bx=int((bY*0.25)**aG)if bY>4.0 else 1
        if bx<1:bx=1
        bP=_fvt(bO-bx)
        if bP<=bz:bO-=bx
        elif bx>1:
         while _fvt(bO-1)<=bz:bO-=1
         break
        else:break
       if bO<U:U=bO
       if _hk>V:V=_hk
       bA.append((bO,_hk))
     if len(bA)==1:w=bA[0][1]-bA[0][0]+1
     else:
      bA.sort();w=0;cZ,bW=bA[0]
      for co,b5 in bA[1:]:
       if co<=bW+1:
        if b5>bW:bW=b5
       else:w+=bW-cZ+1;cZ,bW=co,b5
      w+=bW-cZ+1
     az=V-U+1;cP=az-w
     if cP>0:aE+=1
     dZ.append(1.0/w);eb.append(cP/float(w))
     if az>bR:bR=az
    eN=sum(dZ)/A;dv=math.sqrt(sum((v-eN)**2 for v in dZ)/(A*(A-1)));eD=sum(eb)/A;cO=math.sqrt(sum((v-eD)**2 for v in eb)/(A*(A-1)))if aE else 0.0;bb=1.0/eN;y=H*c1;assert eN-3.0*dv<=1.0/y and bR<=int(math.floor(g*c1))+1 and eD<=0.0025 and eD+2.0*cO<=0.0055;Q.append(dict(shell=aR,n=A,lb_ht=round(bb,2),lb_charged=round(y,2),max_span=bR,n_2chord=aE,gap_vol_frac_3se=round(eD+3.0*cO,6)))
   h["lq_discrete_ht_live"]=Q;h["s5_nonconvex_span_check"]=dict(span=ac,active=len(ae),L_max=round(g*dP[0],2))
   if"bld_ovh_shells"in pool:
    _W12,dH=build_WS_1w();_MG=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(G)]
    for _c in range(8):
     b1=max(range(_c,8),key=lambda r:abs(_MG[r][_c]));_MG[_c],_MG[b1]=_MG[b1],_MG[_c];em=_MG[_c][_c];_MG[_c]=[x/em for x in _MG[_c]]
     for _r in range(8):
      if _r!=_c and _MG[_r][_c]!=0.0:eM=_MG[_r][_c];_MG[_r]=[_MG[_r][j]-eM*_MG[_c][j]for j in range(16)]
    ak=max(math.sqrt(max(s_vals)*R2_a*_MG[j][8+j])for j in range(8));assert ak<413.0 and G[0][0]==8;_MM=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(M_1W)]
    for _c in range(8):
     b1=max(range(_c,8),key=lambda r:abs(_MM[r][_c]));_MM[_c],_MM[b1]=_MM[b1],_MM[_c];em=_MM[_c][_c];_MM[_c]=[x/em for x in _MM[_c]]
     for _r in range(8):
      if _r!=_c and _MM[_r][_c]!=0.0:eM=_MM[_r][_c];_MM[_r]=[_MM[_r][j]-eM*_MM[_c][j]for j in range(16)]
    bt=[[round(x)for x in row[8:]]for row in _MM];cR=[[0]*8 for _ in range(8)]
    for _j in range(8):
     dK=mul_phi15_z(y1,[1 if _i==_j else 0 for _i in range(8)])
     for _i in range(8):cR[_i][_j]=dK[_i]
    dG=mat_mul(bt,mat_mul(cR,M_1W));eE=[[[1 if i==j else 0 for j in range(8)]for i in range(8)]]
    for _ in range(14):eE.append(mat_mul(dG,eE[-1]))
    eP=[[[1 if i==j else 0 for j in range(8)]for i in range(8)]]
    for _ in range(3):eP.append(mat_mul(dH,eP[-1]))
    a2=[None]*30
    for _j in range(15):
     for c9 in(0,1):a2[(2*_j+15*c9)%30]=[[-x for x in row]for row in eE[_j]]if c9 else eE[_j]
    _T30=math.tan(math.pi/30.0);_IT30=1.0/_T30;_uc_a=0.5**0.25;_smx=max(s_vals);cH=math.sqrt(_smx*R2_a)+7.0
    def _in_ca(a1w):
     r0,i0=_sp(E_re[0],a1w),_sp(E_im[0],a1w)
     if not(r0>0.0 and-r0*_T30<=i0<r0*_T30):return False
     x0=r0*r0+i0*i0;x1=_sp(E_re[1],a1w)**2+_sp(E_im[1],a1w)**2;x2=_sp(E_re[2],a1w)**2+_sp(E_im[2],a1w)**2;x3=_sp(E_re[3],a1w)**2+_sp(E_im[3],a1w)**2
     if not(x0>x1 and x0>x2 and x0>x3):return False
     t2=x0+x1+x2+x3-1e-9
     for fc in facets:
      if fc[0]*x0+fc[1]*x1+fc[2]*x2+fc[3]*x3<t2:return False
     return True
    _E0r,_E1r,_E2r,_E3r=E_re;_E0i,_E1i,_E2i,_E3i=E_im;_G0r=G[0];_U0,_U1,_U2,_U3,_U4,_U5,_U6,_U7=d8;_f0,_f1,_f2,_f3,_f4,_f5,_f6,_f7,_f8,_f9=facets;eL=[(fc[0]-1.0,fc[1]-1.0,fc[2]-1.0,fc[3]-1.0)for fc in facets];_g0,_g1,_g2,_g3,_g4,_g5,_g6,_g7,_g8,_g9=eL
    def _fcnt(t7,shk,any_only=False):
     _u0=_uc_a*R2_a;_is0=(shk==0);b=_smx*_u0 if _is0 else _smx*R2_a;a=0.0 if _is0 else _u0;v0=[0]+t7;bl=_G0r[1]*t7[0]+_G0r[2]*t7[1]+_G0r[3]*t7[2]+_G0r[4]*t7[3]+_G0r[5]*t7[4]+_G0r[6]*t7[5]+_G0r[7]*t7[6];c0=_q1w(v0);dc=bl*bl-8.0*(c0-b)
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
     cm4=[-1,-1,-1,-1];fc_n=0
     if _is0:rngs=((alo,ahi+1),)
     else:
      dci=bl*bl-8.0*(c0-a)
      if dci>0.0:
       sqi=math.sqrt(dci);hlo=int(math.ceil((-bl-sqi)/8.0))+1;hhi=int(math.floor((-bl+sqi)/8.0))-1
       if hlo<=hhi:
        e1=hlo if hlo<ahi+1 else ahi+1;s2=hhi+1 if hhi+1>alo else alo
        rngs=((alo,e1),(s2,ahi+1))if(alo<e1 and s2<=ahi)else(((alo,e1),)if alo<e1 else(((s2,ahi+1),)if s2<=ahi else()))
       else:rngs=((alo,ahi+1),)
      else:rngs=((alo,ahi+1),)
     for _ra,_rb in rngs:
      for a0 in range(_ra,_rb):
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
       if not(_g0[0]*x0+_g0[1]*x1+_g0[2]*x2+_g0[3]*x3>=-1e-9 and _g1[0]*x0+_g1[1]*x1+_g1[2]*x2+_g1[3]*x3>=-1e-9 and _g2[0]*x0+_g2[1]*x1+_g2[2]*x2+_g2[3]*x3>=-1e-9 and _g3[0]*x0+_g3[1]*x1+_g3[2]*x2+_g3[3]*x3>=-1e-9 and _g4[0]*x0+_g4[1]*x1+_g4[2]*x2+_g4[3]*x3>=-1e-9 and _g5[0]*x0+_g5[1]*x1+_g5[2]*x2+_g5[3]*x3>=-1e-9 and _g6[0]*x0+_g6[1]*x1+_g6[2]*x2+_g6[3]*x3>=-1e-9 and _g7[0]*x0+_g7[1]*x1+_g7[2]*x2+_g7[3]*x3>=-1e-9 and _g8[0]*x0+_g8[1]*x1+_g8[2]*x2+_g8[3]*x3>=-1e-9 and _g9[0]*x0+_g9[1]*x1+_g9[2]*x2+_g9[3]*x3>=-1e-9):continue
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
    br=[[sum(E_re[k][m]*d8[m][j]for m in range(8))for j in range(8)]for k in range(4)];bs=[[sum(E_im[k][m]*d8[m][j]for m in range(8))for j in range(8)]for k in range(4)];dE,dC,dA,dy=br;dF,dD,dB,dz=bs;a1=random.Random(20261127);bC=a1.random;aC=[];P=[[],[]];aQ=[[],[]];aW=[[],[]];bU=350 if ht_only else 900;_sq=math.sqrt;cn=math.log;ba=max(0.0,math.sqrt(_uc_a*R2_a)-8.0);ax=(ba/cH)**8;a5=1.0-ax
    while len(P[0])<bU or len(P[1])<bU:
     bI=dQ*bC();by=_sq(-2.0*cn(1.0-bC()));bH=dQ*bC();bL=_sq(-2.0*cn(1.0-bC()));bG=dQ*bC();bK=_sq(-2.0*cn(1.0-bC()));bF=dQ*bC();bJ=_sq(-2.0*cn(1.0-bC()));d4=(ed(bI)*by,dW(bI)*by,ed(bH)*bL,dW(bH)*bL,ed(bG)*bK,dW(bG)*bK,ed(bF)*bJ,dW(bF)*bJ);a7=(ax+a5*bC())if len(P[0])>=bU else bC();dd=cH*(a7**0.125);eY=dd/_sq(_sp(d4,d4))
     if dd>80.0:
      eQ=(_sp(dE,d4)**2+_sp(dF,d4)**2,_sp(dC,d4)**2+_sp(dD,d4)**2,_sp(dA,d4)**2+_sp(dB,d4)**2,_sp(dy,d4)**2+_sp(dz,d4)**2);eR=sum(eQ)*0.85
      if not all(_sp(fc,eQ)>=eR for fc in facets):continue
     dU=[round(_sp(ui,d4)*eY)for ui in d8]
     if not any(dU):continue
     cV=_q1w(dU)
     if cV>_smx*R2_a:continue
     _c=_cls(_tp(dU));bZ=s_vals[_c]
     if cV>bZ*R2_a:continue
     dN=0 if cV<=_uc_a*bZ*R2_a else 1
     if len(P[dN])>=bU:continue
     d9=_sp(_E0r,dU)**2+_sp(_E0i,dU)**2;eh=_sp(_E1r,dU)**2+_sp(_E1i,dU)**2;eg=_sp(_E2r,dU)**2+_sp(_E2i,dU)**2;ef=_sp(_E3r,dU)**2+_sp(_E3i,dU)**2;ep=(d9,eh,eg,ef)
     if not all(_sp(fc,ep)>=-1e-9 for fc in eL):continue
     ei=0
     if eh>ep[ei]:ei=1
     if eg>ep[ei]:ei=2
     if ef>ep[ei]:ei=3
     if ep.count(ep[ei])>1:continue
     eI=[_sp(eP[ei][i],dU)for i in range(8)];e0=round(-math.atan2(_sp(E_im[0],eI),_sp(E_re[0],eI))*15.0/math.pi)%30;dT=None
     for e4 in(0,1,-1):
      c5=[_sp(a2[(e0+e4)%30][i],eI)for i in range(8)]
      if _in_ca(c5):dT=c5;break
     if dT is None:continue
     dl=0.0 if dN==0 else _uc_a*bZ*R2_a;dt=_uc_a*bZ*R2_a if dN==0 else bZ*R2_a;bx=2 if _c==0 else 4;bS=1;di,b4=_sp(E_re[0],dT),_sp(E_im[0],dT);dh,cN=_sp(E_re[1],dT),_sp(E_im[1],dT);dg,cM=_sp(E_re[2],dT),_sp(E_im[2],dT);df,cL=_sp(E_re[3],dT),_sp(E_im[3],dT);ds,dr,dq,dp=b4*b4,cN*cN,cM*cM,cL*cL;dx=sum(G[0][j]*dT[j]for j in range(1,8));dw=_q1w([0]+dT[1:])
     for cQ in(bx,-bx):
      bT=dT[0];b8=0
      while True:
       bT+=cQ;b8+=cQ;_q=8*bT*bT+2*dx*bT+dw
       if not(dl<_q<=dt):break
       by=di+b8
       if not(by>0.0 and-by*_T30<=b4<by*_T30):break
       d9=by*by+ds;eh=(dh+b8)**2+dr;eg=(dg+b8)**2+dq;ef=(df+b8)**2+dp
       if not(d9>eh and d9>eg and d9>ef):break
       if all(_sp(fc,(d9,eh,eg,ef))>=-1e-9 for fc in eL):bS+=1
       else:break
     cX=_fcnt(dT[1:],dN);assert cX>=bS;cp=any(_fcnt([dT[1]-_d1]+dT[2:],dN,True)>0 for _d1 in range(1,17));P[dN].append(19.25/bS+(9.0 if cp else 48.0)/cX);aQ[dN].append(1.0/bS);aW[dN].append(1.0/cX)
    for dN in(0,1):
     eq=P[dN];dW=aQ[dN];du=aW[dN];eJ=sum(eq)/len(eq);cJ=math.sqrt(sum((x-eJ)**2 for x in eq)/(len(eq)*(len(eq)-1)));cI=eJ+3.0*cJ;assert cI<=float(pool["bld_ovh_shells"][dN]);aC.append(dict(shell=dN,n=len(eq),L_sub=round(len(dW)/sum(dW),2),F_fib=round(len(du)/sum(du),2),ovh_mean=round(eJ,4),ovh_se=round(cJ,4),ovh_3se_ub=round(cI,4),ovh_charged=float(pool["bld_ovh_shells"][dN])))
    h["a0_chord_ht_live"]=dict(G00=8,max_aj_ub=round(ak,2),domain="G120_FVor_mu30_sigma_2adic",shells=aC)
  if ht_only:return h
 cw=max(s_vals);bV=random.Random(pool["seed"]);e=bV.gauss;bu=bV.random;_sq=math.sqrt;eC,eG,ys,cS,au,es,eH,eF=[],[],[],[],[],[],[],[];cc=[0,0,0];cU=c2=n_pr=0;ND=400;bn=math.sqrt(cw*R2_a)+7.0;bm=math.sqrt(bN)+7.0;I=("R1_shells"in pool and len(pool["R1_shells"])==2);S=(0.5**0.25)if I else 1.0;en=pool.get("v_shares",[1.0]);aT=pool.get("R1_shells",[cb]);d=ret_ctx[7]if(ret_ctx is not None and len(ret_ctx)>=8)else None;ea=float(d["b1_q_g"])if d else float(pool.get("tgu_q_g",3.50));aB=float(d["sl_g_tgt"])if d else float(pool.get("tgu_sl_g",376.0));aA=float(d.get("sl_tot",pool.get("sl_tot",716.0)))if d else float(pool.get("sl_tot",716.0));W=(pool.get("hist_enc")=="cls_tgu_dj_v2");ai=int(d["tg_u8_min"])if d else int(pool.get("tgu_base",60));aj=int(d["tg_u8_max"])if d else 127;eo=float(d.get("p_min_g",pool.get("p_min_g",27)))if d else float(pool.get("p_min_g",27));B=max(round(bv/ea)/bv for bv in[eo+ii/16.0 for ii in range(int(round((72.0-eo)*16.0))+1)])
 while len(eC)<ND:
  dN=(0 if bu()<en[0]else 1)if I else 0;ua=[e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0)];sa=bn*(bu()**0.125)/_sq(_sp(ua,ua));a1w=[round(_sp(d8[i],ua)*sa)for i in range(8)]
  if not any(a1w):continue
  qa=_q1w(a1w)
  if qa>cw*R2_a:continue
  ap=_tp(a1w);c=_cls(ap);sc=s_vals[c]
  if qa>sc*R2_a:continue
  if I and((dN==0 and qa>S*sc*R2_a)or(dN==1 and qa<=S*sc*R2_a)):continue
  x0=_sp(Pr[0],ap)**2+_sp(Pi[0],ap)**2;x1=_sp(Pr[1],ap)**2+_sp(Pi[1],ap)**2;x2=_sp(Pr[2],ap)**2+_sp(Pi[2],ap)**2;x3=_sp(Pr[3],ap)**2+_sp(Pi[3],ap)**2;t2=x0+x1+x2+x3-1e-9;cU+=1;cy=True
  for fc in facets:
   if fc[0]*x0+fc[1]*x1+fc[2]*x2+fc[3]*x3<t2:cy=False;break
  if not cy:continue
  c2+=1
  if ag:
   C=aT[dN];b0=dR[dN];aL=C**dO;dQ=2.0*math.pi
   while True:
    _g0,_g1,_g2,_g3=bV.gammavariate(2.0/dO,1.0),bV.gammavariate(2.0/dO,1.0),bV.gammavariate(2.0/dO,1.0),bV.gammavariate(2.0/dO,1.0);d7=_g0+_g1+_g2+_g3;dV=b0*(bu()**0.125);by,bL,bK,bJ=dV*((_g0/d7)**(1.0/dO)),dV*((_g1/d7)**(1.0/dO)),dV*((_g2/d7)**(1.0/dO)),dV*((_g3/d7)**(1.0/dO));bI,bH,bG,bF=dQ*bu(),dQ*bu(),dQ*bu(),dQ*bu();ej=(by*math.cos(bI),bL*math.cos(bH),bK*math.cos(bG),bJ*math.cos(bF),by*math.sin(bI),bL*math.sin(bH),bK*math.sin(bG),bJ*math.sin(bF));bw=[round(_sp(an[i],ej))for i in range(8)]
    if not any(bw):continue
    dk=(math.hypot(_sp(E_re[0],bw),_sp(E_im[0],bw))**dO+math.hypot(_sp(E_re[1],bw),_sp(E_im[1],bw))**dO+math.hypot(_sp(E_re[2],bw),_sp(E_im[2],bw))**dO+math.hypot(_sp(E_re[3],bw),_sp(E_im[3],bw))**dO)
    if dk<=aL:break
  elif aO:
   C=aT[dN];b0=C+8.0;dQ=2.0*math.pi
   while True:
    d9=-math.log(bu()*bu()+1e-300);eh=-math.log(bu()*bu()+1e-300);eg=-math.log(bu()*bu()+1e-300);ef=-math.log(bu()*bu()+1e-300);cl=b0*(bu()**0.125)/(d9+eh+eg+ef);by,bL,bK,bJ=d9*cl,eh*cl,eg*cl,ef*cl;bI,bH,bG,bF=dQ*bu(),dQ*bu(),dQ*bu(),dQ*bu();ej=(by*math.cos(bI),bL*math.cos(bH),bK*math.cos(bG),bJ*math.cos(bF),by*math.sin(bI),bL*math.sin(bH),bK*math.sin(bG),bJ*math.sin(bF));bw=[round(_sp(an[i],ej))for i in range(8)]
    if not any(bw):continue
    do=(math.hypot(_sp(E_re[0],bw),_sp(E_im[0],bw))+math.hypot(_sp(E_re[1],bw),_sp(E_im[1],bw))+math.hypot(_sp(E_re[2],bw),_sp(E_im[2],bw))+math.hypot(_sp(E_re[3],bw),_sp(E_im[3],bw)))
    if do<=C:break
  else:
   ub=[e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0),e(0.0,1.0)];sb=bm*(bu()**0.125)/_sq(_sp(ub,ub));bw=[round(_sp(d8[i],ub)*sb)for i in range(8)]
   if not any(bw)or _q1w(bw)>bN:continue
  bp=_tp(bw);a3,b3=_mz(_sz(ap),ap),_mz(_sz(bp),bp);a6,b6=_sz(a3),_sz(b3);a9,b9=_mz(a6,a3),_mz(b6,b3);eW=_mz(y1,b3);ng=abs(_nq([a3[i]-U_BLS*eW[i]for i in range(8)]));t1=_mz(y1,_mz(a6,b3));eX=_mz(a4,_mz(a3,b6));t3=_mz(dJ,b9);nf=abs(_nq([a9[i]-t1[i]-eX[i]-t3[i]for i in range(8)]))
  if ng==0 or nf==0:continue
  bD=(ng&-ng).bit_length()-1;assert(c==0 and bD==0)or(c==1 and bD==12)or(c==2 and bD>=24);bX=math.log2(nf);bE=math.log2(ng);cB=bX+af_op;cA=bE-bD+ag_op+1.0+k2_op;eS=(math.sqrt(((S if(I and dN==0)else 1.0)*sc*R2_a)/2.0))**3;ez=[math.hypot(_sp(Pr[k],bp),_sp(Pi[k],bp))for k in range(4)];am=sum(2.0*math.log2(eS+abs(U_BLS)*(ez[k]**3))for k in range(4));p=am-12.0*c;assert am>=bE-1e-9 and p>=(bE-bD)-1e-9;o=max(ai,min(aj,max(int(round((p-aB)/ea)),128+math.floor(p*B)-248)));assert(128-o)+math.floor((bE-bD)*B)<=248<=255;es.append(o)
  if W:
   dn=0.5*math.log2((0.65 if dN==0 else 0.92)*sc*R2_a/4.0);ct=(2.0**dn)**9;aZ=0.0
   for bq in ez:
    cs=bq**9;dL=ct if ct>cs else cs;dM=cs if ct>cs else ct;aZ+=2.0*math.log2(dL+0.5*dM+1e-12)
   a8=max(o,int(math.floor((aZ+p-aA)/ea+0.5)));aI=min(127,a8-o);eH.append(aI)
  else:aI=None
  eC.append(bX);eG.append(bE);cc[c]+=1;_yv=rho_db(cB/lf_op,cB)*rho_db(cA/lg_op,cA);ys.append(_yv)
  if ret_ctx is not None:
   if len(ret_ctx)>=7 and ret_ctx[6]is not None:eF.append(_yv*(ret_ctx[6](bX,bE-bD,o,dN,aI)if W else ret_ctx[6](bX,bE-bD,o,dN)))
   else:
    de,bk,c8,db,da,_=ret_ctx[:6];eF.append(_yv*de.at_u8(bX,c8,db)*bk[dN].at_u8(bE-bD,o,da))
  _g0=math.gcd(abs(_nq(ap)),abs(_nq(bp)));cY=True
  if _g0>1:
   _t=_g0;_d=2;cW=[]
   while _d*_d<=_t and _d<=10000:
    if _t%_d==0:
     cW.append(_d)
     while _t%_d==0:_t//=_d
    _d+=1 if _d==2 else 2
   if _t>1:cW.append(_t)
   for dj in cW:
    _g1=pgcd_mod(ap,PHI15,dj)
    if len(_g1)>1 and len(pgcd_mod(_g1,bp,dj))>1:cY=False;break
  au.append(cY)
  if cY:n_pr+=1;cS.append(_yv)
 eu=sum(eC)/ND;et=sum(eG)/ND;fv=c2/cU;J=3.0/(5.0*math.sqrt(5.0));assert abs(fv-J)<=3.0*math.sqrt(J*(1.0-J)/cU);be=math.sqrt(sum((x-eu)**2 for x in eC)/(ND*(ND-1)));bd=math.sqrt(sum((x-et)**2 for x in eG)/(ND*(ND-1)));cv=abs(eu-pool["nf_mean"])/be;cu=abs(et-pool["ng_mean"])/bd;assert cv<=2.5 and cu<=2.5;er=(225.0/256.0,225.0/2048.0,23.0/2048.0);cT=sum(wc*(sc**4)for wc,sc in zip(er,s_vals))
 for c in range(3):ec=er[c]*(s_vals[c]**4)/cT;assert abs(cc[c]/ND-ec)/math.sqrt(ec*(1.0-ec)/ND)<=3.0
 bQ=lambda R2:(math.pi**4/24.0)*(R2**4)/1125.0;aN=math.log2(cT*bQ(R2_a)*J/120.0);aM=math.log2(bQ(bN)/3.0);R=math.log2(cT*bQ(R2_a)*bQ(bN)*J/360.0);d0=[_yv if _f else 0.0 for _yv,_f in zip(ys,au)];ym=sum(d0)/ND;dI=math.sqrt(sum((x-ym)**2 for x in d0)/(ND*(ND-1)));n=R+math.log2(ym);ao=dI/(ym*math.log(2.0));av=n_pr/ND;at=abs(av-pool["f_prim"])/math.sqrt(pool["f_prim"]*(1.0-pool["f_prim"])/ND);assert at<=2.5;hh=0.5*float(pool.get("hist_step",2.0));_rf_h={};_rg_h={}
 def _grf(bf):
  v=_rf_h.get(bf)
  if v is None:v=rho_db((bf+hh+af_op)/lf_op,bf+hh+af_op);_rf_h[bf]=v
  return v
 def _grg(bgo):
  v=_rg_h.get(bgo)
  if v is None:v=rho_db((bgo+hh+ag_op+1.0+k2_op)/lg_op,bgo+hh+ag_op+1.0+k2_op);_rg_h[bgo]=v
  return v
 if"hist_shells"in pool:cz=sum(en[_k]*sum(_r[3]*_grf(_r[0])*_grg(_r[1])for _r in _hk if _r[3]>0)for _k,_hk in enumerate(pool["hist_shells"]))
 else:cz=sum(_r[3]*_grf(_r[0])*_grg(_r[1])for _r in pool["hist_2d"]if _r[3]>0)
 dU=[1]+[0]*7;eK=(math.sqrt(R2_a/2.0))**3
 for eO in(pow_phi15_z(add_phi15_z(dU,y_pow_z(1)),8),pow_phi15_z(add_phi15_z(dU,y_pow_z(3)),12)):
  b2=abs(norm_q15_z(sub_phi15_z(dU,scale_phi15_z(U_BLS,mul_phi15_z(y1,pow_phi15_z(eO,3))))));cK=math.log2(b2);c3=(b2&-b2).bit_length()-1;ca=sum(2.0*math.log2(eK+abs(U_BLS)*(math.hypot(_sp(Pr[k],eO),_sp(Pi[k],eO))**3))for k in range(4));c7=max(ai,min(aj,max(int(round((ca-aB)/ea)),128+math.floor(ca*B)-248)));assert ca>=cK-1e-9 and(128-c7)+math.floor((cK-c3)*B)<=248<=255
 f=pool["V_kept"]+math.log2(cz);ar=abs(n-f)/ao;ah=pool.get("log2_Va_tot",pool["log2_Va"]);assert abs(aN-ah)<1e-4 and(not I or abs(pool["log2_Va"]-(ah-1.0))<1e-4)and abs(aM-pool["log2_Vb_all"])<1e-4 and abs(R-pool["V_kept"])<1e-4;assert ar<=2.5;dX=sum(es)/ND;aK=math.sqrt(sum((x-dX)**2 for x in es)/(ND*(ND-1)));ay=sum(en[_k]*sum(_r[4]*_r[5]for _r in _hk)for _k,_hk in enumerate(pool["hist_shells"]))if pool.get("hist_enc")in("cls_tgu_v1","cls_tgu_dj_v2")else dX;aw=abs(dX-ay)/max(aK,1e-9);assert aw<=2.5
 if W:
  ey=sum(eH)/ND;bc=math.sqrt(sum((x-ey)**2 for x in eH)/(ND*(ND-1)));bo=sum(en[_k]*sum(_r[4]*_r[6]for _r in _hk)for _k,_hk in enumerate(pool["hist_shells"]));bg=abs(ey-bo)/max(bc,1e-9);assert bg<=3.0
 cG=dict(n_draws=ND,v2g_exact=True,b_ball_norm=pool.get("b_ball_norm","L2_euclidean"),l1_geom_live=h,nf_live=round(eu,3),ng_live=round(et,3),z_nf=round(cv,2),z_ng=round(cu,2),tgu_mean_live=round(dX,3),tgu_mean_hist=round(ay,3),z_tgu=round(aw,2),cls_shares=[round(x/ND,4)for x in cc],f_vor_exact=round(J,6),f_vor_mc=round(fv,5),log2_Va_live=round(aN,4),log2_Vb_live=round(aM,4),V_kept_live=round(R,4),log2_rels_unret_live=round(n,4),log2_rels_unret_hist=round(f,4),z_rels=round(ar,2),prim_live_400=f"{n_pr}/{ND}",z_prim=round(at,2),prim_yield_ratio=round((sum(cS)/len(cS))/(sum(ys)/ND),4));assert 8.0*h["log2_g_ub"]<=744.0
 if ret_ctx is not None:
  ev=[_v if _f else 0.0 for _v,_f in zip(eF,au)];ee=sum(ev)/ND;bh=math.sqrt(sum((x-ee)**2 for x in ev)/(ND*(ND-1)));aU=R+math.log2(ee);bi=bh/(ee*math.log(2.0));aF=ret_ctx[5];cC=abs(aU-aF)/bi;assert cC<=2.5;cE=math.log2(ee/ym);cF=aF-f;aD=math.sqrt(sum((ev[ii]/ee-d0[ii]/ym)**2 for ii in range(ND))/(ND*(ND-1)))/math.log(2.0);cD=abs(cE-cF)/max(aD,1e-9);assert cD<=2.5 and aD<0.020;cG.update(log2_rels_ret_live=round(aU,4),log2_rels_ret_hist=round(aF,4),z_rels_ret=round(cC,2),ret_pen_live=round(cE,4),ret_pen_hist=round(cF,4),se_ret_pen_b=round(aD,4),z_ret_pen=round(cD,2))
 return cG
def load_pkg_tables(root,load_hist=True):
 import base64,json,lzma,struct as _ST;h=json.loads((root/"cm_data.json").read_text());d=lzma.decompress(base64.b85decode((root/"cm_tables.b85").read_bytes()));f=_ST.unpack_from("<I",d,0)[0];_tb=json.loads(d[4:4+f].decode())
 if not load_hist:
  for _k in("pool","collection","la"):h[_k]=_tb["cfg_"+_k]
  h["pool"]["hist_shells"]=[[],[]];h["pool"]["hist_2d"]=[];h["pool"]["anchors"]=_tb["pool_anchors"];h["pool"]["voronoi_units_10"]=_tb["pool_vor"];h["la"]["ladder"]=_tb["la_ladder"];return h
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
 b=float(_tb["cfg_pool"].get("hist_step",0.25));a=int(_tb["cfg_pool"]["n_draws_shell"]);l=_tb["cfg_pool"].get("hist_layout")
 if l:
  e=[]
  for k in l["shell0"]:e+=_dec_hist(d[4+f:]if k=="cm_tables.b85"else lzma.decompress(base64.b85decode((root/k).read_bytes())),b,a)
  g=[]
  for k in l["shell1"]:g+=_dec_hist(lzma.decompress(base64.b85decode((root/k).read_bytes())),b,a)
 else:
  e=_dec_hist(d[4+f:],b,a)+_dec_hist(lzma.decompress(base64.b85decode((root/"cm_hist2.b85").read_bytes())),b,a);g=_dec_hist(lzma.decompress(base64.b85decode((root/"cm_hist3.b85").read_bytes())),b,a)
 for _k in("pool","collection","la"):h[_k]=_tb["cfg_"+_k]
 h["pool"]["hist_shells"]=[e,g];h["pool"]["hist_2d"]=e;h["pool"]["anchors"]=_tb["pool_anchors"];h["pool"]["voronoi_units_10"]=_tb["pool_vor"];h["la"]["ladder"]=_tb["la_ladder"];return h
def check_anchor_norms(anchors,M_1W,U_BLS,y_pow_z,add_phi15_z,sub_phi15_z,mul_phi15_z,pow_phi15_z,scale_phi15_z,norm_q15_z):
 import math;z3=y_pow_z(5);h=mul_phi15_z(z3,z3);y1=y_pow_z(1);y2=y_pow_z(2);y3=y_pow_z(3);e=mul_phi15_z(add_phi15_z(z3,[1]+[0]*7),y2);m=mul_phi15_z(z3,y3)
 def val_p(n,p):
  v=0
  while n%p==0:n//=p;v+=1
  return v
 d=c=0.0
 for q in anchors:
  a=[sum(M_1W[i][j]*q["a"][j]for j in range(8))for i in range(8)];b=[sum(M_1W[i][j]*q["b"][j]for j in range(8))for i in range(8)];a3=pow_phi15_z(a,3);b3=pow_phi15_z(b,3);a6=mul_phi15_z(a3,a3);a9=mul_phi15_z(a6,a3);b6=mul_phi15_z(b3,b3);b9=mul_phi15_z(b6,b3);k=sub_phi15_z(a3,scale_phi15_z(U_BLS,mul_phi15_z(y1,b3)));ng=abs(norm_q15_z(k));t1=mul_phi15_z(y1,mul_phi15_z(a6,b3));t2=mul_phi15_z(e,mul_phi15_z(a3,b6));t3=mul_phi15_z(m,b9);l=sub_phi15_z(sub_phi15_z(sub_phi15_z(a9,t1),t2),t3);nf=abs(norm_q15_z(l));assert val_p(ng,2)==q["v2g"];assert val_p(nf,3)==q["v3f"]and val_p(ng,3)==q["v3g"];assert val_p(nf,5)==q["v5f"]and val_p(ng,5)==q["v5g"];f=y_pow_z(12);bt=mul_phi15_z(f,b);o=pow_phi15_z(bt,3);g=sub_phi15_z(a3,scale_phi15_z(U_BLS,mul_phi15_z(h,o)));assert abs(norm_q15_z(g))==ng;d=max(d,abs(math.log2(nf)-q["nf"]));c=max(c,abs(math.log2(ng)-q["ng"]))
 assert d<1e-8 and c<1e-8;return dict(n_anchors=len(anchors),max_err_f=d,max_err_g=c,isometry_exact=True)
