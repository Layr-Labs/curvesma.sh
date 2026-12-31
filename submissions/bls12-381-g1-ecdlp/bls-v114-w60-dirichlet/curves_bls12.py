"""Self-contained BLS12 curve library and py_ecc v8.0.0 FQ12 interop.
Pure Python 3 stdlib; zero external dependencies required inside Docker.
Implements Fp2, Fp12 = Fp2[w]/(w^6 - xi), PyEccFQ12 = Fp[w]/(w^12 - 2w^6 + 2),
tower isomorphism phi (i = w^6 - 1), G1/G2 arithmetic, and py_ecc-compatible
Optimal Ate pairing for BLS12_u4, BLS12_u-5, and production BLS12-381.
"""
from __future__ import annotations
from typing import List,Optional,Tuple
class Fp2:
 __slots__=("c0","c1","p","beta")
 def __init__(self,c0:int,c1:int,p:int,beta:int):
  self.c0=c0%p
  self.c1=c1%p
  self.p=p
  self.beta=beta
 def __eq__(self,o)->bool:
  return isinstance(o,Fp2) and self.c0==o.c0 and self.c1==o.c1 and self.p==o.p and self.beta==o.beta
 def __hash__(self)->int:
  return hash((self.c0,self.c1,self.p))
 def is_zero(self)->bool:
  return self.c0==0 and self.c1==0
 def __neg__(self)->"Fp2":
  p=self.p
  return Fp2((-self.c0)%p,(-self.c1)%p,p,self.beta)
 def __add__(self,o)->"Fp2":
  p=self.p
  if isinstance(o,int):
   return Fp2((self.c0+o)%p,self.c1,p,self.beta)
  return Fp2((self.c0+o.c0)%p,(self.c1+o.c1)%p,p,self.beta)
 def __sub__(self,o)->"Fp2":
  p=self.p
  if isinstance(o,int):
   return Fp2((self.c0-o)%p,self.c1,p,self.beta)
  return Fp2((self.c0-o.c0)%p,(self.c1-o.c1)%p,p,self.beta)
 def __mul__(self,o)->"Fp2":
  p,beta=self.p,self.beta
  if isinstance(o,int):
   return Fp2((self.c0*o)%p,(self.c1*o)%p,p,beta)
  a0,a1,b0,b1=self.c0,self.c1,o.c0,o.c1
  return Fp2((a0*b0+beta*a1*b1)%p,(a0*b1+a1*b0)%p,p,beta)
 def sq(self)->"Fp2":
  p,beta=self.p,self.beta
  a0,a1=self.c0,self.c1
  return Fp2((a0*a0+beta*a1*a1)%p,(2*a0*a1)%p,p,beta)
 def conj(self)->"Fp2":
  return Fp2(self.c0,(-self.c1)%self.p,self.p,self.beta)
 def norm(self)->int:
  return(self.c0*self.c0-self.beta*self.c1*self.c1)%self.p
 def inv(self)->"Fp2":
  n_inv=pow(self.norm(),-1,self.p)
  return Fp2((self.c0*n_inv)%self.p,(-self.c1*n_inv)%self.p,self.p,self.beta)
 def __truediv__(self,o:"Fp2")->"Fp2":
  return self*o.inv()
 def __pow__(self,e:int)->"Fp2":
  if e<0:
   return self.inv()**(-e)
  res=Fp2(1,0,self.p,self.beta)
  base=self
  while e>0:
   if e&1:
    res=res*base
   base=base.sq()
   e >>= 1
  return res
class Fp12:
 __slots__=("c","p","beta","xi")
 def __init__(self,coeffs:List[Fp2],xi:Fp2):
  self.c=coeffs
  self.p=xi.p
  self.beta=xi.beta
  self.xi=xi
 @ staticmethod
 def one(xi:Fp2)->"Fp12":
  z=Fp2(0,0,xi.p,xi.beta)
  o=Fp2(1,0,xi.p,xi.beta)
  return Fp12([o,z,z,z,z,z],xi)
 @ staticmethod
 def zero(xi:Fp2)->"Fp12":
  z=Fp2(0,0,xi.p,xi.beta)
  return Fp12([z,z,z,z,z,z],xi)
 def __eq__(self,o)->bool:
  return isinstance(o,Fp12) and self.c==o.c and self.xi==o.xi
 def __hash__(self)->int:
  return hash(tuple(self.c))
 def to_fp_vec(self)->List[int]:
  out:List[int]=[]
  for x in self.c:
   out.append(x.c0)
   out.append(x.c1)
  return out
 def __add__(self,o:"Fp12")->"Fp12":
  return Fp12([self.c[i]+o.c[i] for i in range(6)],self.xi)
 def __sub__(self,o:"Fp12")->"Fp12":
  return Fp12([self.c[i]-o.c[i] for i in range(6)],self.xi)
 def __neg__(self)->"Fp12":
  return Fp12([-x for x in self.c],self.xi)
 def __mul__(self,o:"Fp12")->"Fp12":
  a,b,xi=self.c,o.c,self.xi
  p,beta=self.p,self.beta
  z=Fp2(0,0,p,beta)
  res=[z]*6
  for i in range(6):
   ai=a[i]
   if ai.is_zero():
    continue
   for j in range(6):
    bj=b[j]
    if bj.is_zero():
     continue
    k=i+j
    prod=ai*bj
    if k>=6:
     res[k-6]=res[k-6]+prod*xi
    else:
     res[k]=res[k]+prod
  return Fp12(res,xi)
 def sq(self)->"Fp12":
  return self*self
 def conj(self)->"Fp12":
  return Fp12([self.c[i] if i%2==0 else -self.c[i] for i in range(6)],self.xi)
 def frob(self,k:int=1)->"Fp12":
  k%=12
  if k==0:
   return self
  res=self
  xi_pow=self.xi**((self.p-1)//6)
  w_frob=[Fp2(1,0,self.p,self.beta)]
  for _ in range(5):
   w_frob.append(w_frob[-1]*xi_pow)
  for _ in range(k):
   res=Fp12([res.c[j].conj()*w_frob[j] for j in range(6)],self.xi)
  return res
 def inv(self)->"Fp12":
  c6=self.conj()
  t=self*c6
  a0,a1,a2=t.c[0],t.c[2],t.c[4]
  xi=self.xi
  t0=a0.sq()-a1*a2*xi
  t1=a2.sq()*xi-a0*a1
  t2=a1.sq()-a0*a2
  det=a0*t0+xi*(a2*t1+a1*t2)
  dinv=det.inv()
  z=Fp2(0,0,self.p,self.beta)
  inv_t=Fp12([t0*dinv,z,t1*dinv,z,t2*dinv,z],xi)
  return c6*inv_t
 def __truediv__(self,o:"Fp12")->"Fp12":
  return self*o.inv()
 def __pow__(self,e:int)->"Fp12":
  if e<0:
   return self.inv()**(-e)
  res=Fp12.one(self.xi)
  base=self
  while e>0:
   if e&1:
    res=res*base
   base=base.sq()
   e >>= 1
  return res
 def pow_fast(self,e:int)->"Fp12":
  if e<0:
   return self.inv().pow_fast(-e)
  p,beta=self.p,self.beta
  x0,x1=self.xi.c0,self.xi.c1
  if beta==p-1 and x0==1 and x1==1:
   def _m6(a00,a01,a10,a11,a20,a21,b00,b01,b10,b11,b20,b21):
    m0=a00*b00;m1=a01*b01;v00=m0-m1;v01=(a00+a01)*(b00+b01)-m0-m1
    m0=a10*b10;m1=a11*b11;v10=m0-m1;v11=(a10+a11)*(b10+b11)-m0-m1
    m0=a20*b20;m1=a21*b21;v20=m0-m1;v21=(a20+a21)*(b20+b21)-m0-m1
    s10=a10+a20;s11=a11+a21;t10=b10+b20;t11=b11+b21
    m0=s10*t10;m1=s11*t11;d0=m0-m1-v10-v20;d1=(s10+s11)*(t10+t11)-m0-m1-v11-v21
    c00=(v00+d0-d1)%p;c01=(v01+d0+d1)%p
    s00=a00+a10;s01=a01+a11;t00=b00+b10;t01=b01+b11
    m0=s00*t00;m1=s01*t01
    c10=(m0-m1-v00-v10+v20-v21)%p;c11=((s00+s01)*(t00+t01)-m0-m1-v01-v11+v20+v21)%p
    s20=a00+a20;s21=a01+a21;t20=b00+b20;t21=b01+b21
    m0=s20*t20;m1=s21*t21
    c20=(m0-m1-v00-v20+v10)%p;c21=((s20+s21)*(t20+t21)-m0-m1-v01-v21+v11)%p
    return c00,c01,c10,c11,c20,c21
   def _s12(A_r):
    a00,a01,a10,a11,a20,a21,a30,a31,a40,a41,a50,a51=A_r
    ab0,ab1,ab2,ab3,ab4,ab5=_m6(a00,a01,a20,a21,a40,a41,a10,a11,a30,a31,a50,a51)
    p00,p01,p02,p03,p04,p05=_m6(
     a00+a10,a01+a11,a20+a30,a21+a31,a40+a50,a41+a51,
     a00+a50-a51,a01+a50+a51,a20+a10,a21+a11,a40+a30,a41+a31,
    )
    return(
     (p00-ab0-ab4+ab5)%p,(p01-ab1-ab4-ab5)%p,
     (ab0+ab0)%p,(ab1+ab1)%p,
     (p02-ab2-ab0)%p,(p03-ab3-ab1)%p,
     (ab2+ab2)%p,(ab3+ab3)%p,
     (p04-ab4-ab2)%p,(p05-ab5-ab3)%p,
     (ab4+ab4)%p,(ab5+ab5)%p,
    )
  else:
   def _m6(a00,a01,a10,a11,a20,a21,b00,b01,b10,b11,b20,b21):
    m0=a00*b00;m1=a01*b01;v00=m0+beta*m1;v01=(a00+a01)*(b00+b01)-m0-m1
    m0=a10*b10;m1=a11*b11;v10=m0+beta*m1;v11=(a10+a11)*(b10+b11)-m0-m1
    m0=a20*b20;m1=a21*b21;v20=m0+beta*m1;v21=(a20+a21)*(b20+b21)-m0-m1
    s10=a10+a20;s11=a11+a21;t10=b10+b20;t11=b11+b21
    m0=s10*t10;m1=s11*t11;d0=m0+beta*m1-v10-v20;d1=(s10+s11)*(t10+t11)-m0-m1-v11-v21
    c00=(v00+d0*x0+beta*d1*x1)%p;c01=(v01+d0*x1+d1*x0)%p
    s00=a00+a10;s01=a01+a11;t00=b00+b10;t01=b01+b11
    m0=s00*t00;m1=s01*t01
    c10=(m0+beta*m1-v00-v10+v20*x0+beta*v21*x1)%p
    c11=((s00+s01)*(t00+t01)-m0-m1-v01-v11+v20*x1+v21*x0)%p
    s20=a00+a20;s21=a01+a21;t20=b00+b20;t21=b01+b21
    m0=s20*t20;m1=s21*t21
    c20=(m0+beta*m1-v00-v20+v10)%p
    c21=((s20+s21)*(t20+t21)-m0-m1-v01-v21+v11)%p
    return c00,c01,c10,c11,c20,c21
   def _s12(A_r):
    a00,a01,a10,a11,a20,a21,a30,a31,a40,a41,a50,a51=A_r
    ab0,ab1,ab2,ab3,ab4,ab5=_m6(a00,a01,a20,a21,a40,a41,a10,a11,a30,a31,a50,a51)
    p00,p01,p02,p03,p04,p05=_m6(
     a00+a10,a01+a11,a20+a30,a21+a31,a40+a50,a41+a51,
     a00+a50*x0+beta*a51*x1,a01+a50*x1+a51*x0,a20+a10,a21+a11,a40+a30,a41+a31,
    )
    return(
     (p00-ab0-ab4*x0-beta*ab5*x1)%p,(p01-ab1-ab4*x1-ab5*x0)%p,
     (ab0+ab0)%p,(ab1+ab1)%p,
     (p02-ab2-ab0)%p,(p03-ab3-ab1)%p,
     (ab2+ab2)%p,(ab3+ab3)%p,
     (p04-ab4-ab2)%p,(p05-ab5-ab3)%p,
     (ab4+ab4)%p,(ab5+ab5)%p,
    )
  def _m12(A_r,B_r):
   a00,a01,a10,a11,a20,a21,a30,a31,a40,a41,a50,a51=A_r
   b00,b01,b10,b11,b20,b21,b30,b31,b40,b41,b50,b51=B_r
   t00,t01,t02,t03,t04,t05=_m6(a00,a01,a20,a21,a40,a41,b00,b01,b20,b21,b40,b41)
   t10,t11,t12,t13,t14,t15=_m6(a10,a11,a30,a31,a50,a51,b10,b11,b30,b31,b50,b51)
   t20,t21,t22,t23,t24,t25=_m6(a00+a10,a01+a11,a20+a30,a21+a31,a40+a50,a41+a51,b00+b10,b01+b11,b20+b30,b21+b31,b40+b50,b41+b51)
   return(
    (t00+t14*x0+beta*t15*x1)%p,(t01+t14*x1+t15*x0)%p,
    (t20-t00-t10)%p,(t21-t01-t11)%p,
    (t02+t10)%p,(t03+t11)%p,
    (t22-t02-t12)%p,(t23-t03-t13)%p,
    (t04+t12)%p,(t05+t13)%p,
    (t24-t04-t14)%p,(t25-t05-t15)%p,
   )
  R_r=(1,0,0,0,0,0,0,0,0,0,0,0)
  B_r=tuple(v for c in self.c for v in (c.c0,c.c1))
  sq_fn=_s12 if _s12 is not None else (lambda X:_m12(X,X))
  while e>0:
   if e&1:
    R_r=_m12(R_r,B_r)
   e >>= 1
   if e:
    B_r=sq_fn(B_r)
  return Fp12([Fp2(R_r[2*i],R_r[2*i+1],p,beta) for i in range(6)],self.xi)
class PyEccFQ12:
 __slots__=("c","p")
 def __init__(self,coeffs:List[int],p:int):
  assert len(coeffs)==12
  self.c=tuple(x%p for x in coeffs)
  self.p=p
 @ staticmethod
 def one(p:int)->"PyEccFQ12":
  return PyEccFQ12([1]+[0]*11,p)
 def __eq__(self,o)->bool:
  return isinstance(o,PyEccFQ12) and self.c==o.c and self.p==o.p
 def __add__(self,o:"PyEccFQ12")->"PyEccFQ12":
  p=self.p
  return PyEccFQ12([(a+b)%p for a,b in zip(self.c,o.c)],p)
 def __sub__(self,o:"PyEccFQ12")->"PyEccFQ12":
  p=self.p
  return PyEccFQ12([(a-b)%p for a,b in zip(self.c,o.c)],p)
 def __mul__(self,o:"PyEccFQ12")->"PyEccFQ12":
  p=self.p
  a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11=self.c
  b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11=o.c
  # Karatsuba over w^6 with w^12 = 2*w^6 - 2 (3x 6x6 poly muls = 108 muls instead of 144)
  def _p6(u0,u1,u2,u3,u4,u5,v0,v1,v2,v3,v4,v5):
   return(
    u0*v0,
    u0*v1+u1*v0,
    u0*v2+u1*v1+u2*v0,
    u0*v3+u1*v2+u2*v1+u3*v0,
    u0*v4+u1*v3+u2*v2+u3*v1+u4*v0,
    u0*v5+u1*v4+u2*v3+u3*v2+u4*v1+u5*v0,
    u1*v5+u2*v4+u3*v3+u4*v2+u5*v1,
    u2*v5+u3*v4+u4*v3+u5*v2,
    u3*v5+u4*v4+u5*v3,
    u4*v5+u5*v4,
    u5*v5,
   )
  lo=_p6(a0,a1,a2,a3,a4,a5,b0,b1,b2,b3,b4,b5)
  hi=_p6(a6,a7,a8,a9,a10,a11,b6,b7,b8,b9,b10,b11)
  md=_p6(a0+a6,a1+a7,a2+a8,a3+a9,a4+a10,a5+a11,b0+b6,b1+b7,b2+b8,b3+b9,b4+b10,b5+b11)
  r=[0]*12
  for i in range(6):
   r[i]=lo[i]-2*hi[i]
   r[i+6]=md[i]-lo[i]+hi[i]
  for i in range(5):
   h=hi[i+6]
   m=md[i+6]-lo[i+6]-h
   r[i]+=-4*h-2*m
   r[i+6]+=lo[i+6]+2*m+2*h
  return PyEccFQ12([x%p for x in r],p)
 def sq(self)->"PyEccFQ12":
  return self*self
 def __pow__(self,e:int)->"PyEccFQ12":
  if e<0:
   raise ValueError("Negative exponent not supported in PyEccFQ12.__pow__")
  res=PyEccFQ12.one(self.p)
  base=self
  while e>0:
   if e&1:
    res=res*base
   base=base.sq()
   e >>= 1
  return res
def tower_to_pyecc_fq12(x:Fp12)->PyEccFQ12:
 p=x.p
 out=[0]*12
 for j in range(6):
  a_j,b_j=x.c[j].c0,x.c[j].c1
  out[j]=(a_j-b_j)%p
  out[j+6]=b_j%p
 return PyEccFQ12(out,p)
def pyecc_fq12_to_tower(y:PyEccFQ12,xi:Fp2)->Fp12:
 p,beta=xi.p,xi.beta
 coeffs=[]
 for j in range(6):
  b_j=y.c[j+6]
  a_j=(y.c[j]+b_j)%p
  coeffs.append(Fp2(a_j,b_j,p,beta))
 return Fp12(coeffs,xi)
def tower_to_poly_coeffs(x:Fp12)->List[int]:
 p=x.p
 c0=x.xi.c0
 out=[0]*12
 for j in range(6):
  a_j,b_j=x.c[j].c0,x.c[j].c1
  out[j]=(a_j-c0*b_j)%p
  out[j+6]=b_j%p
 return out
def poly_coeffs_to_tower(coeffs:List[int],xi:Fp2)->Fp12:
 if len(coeffs)!=12:
  raise ValueError("Fp12 polynomial representation requires exactly 12 coefficients")
 p,beta,c0=xi.p,xi.beta,xi.c0
 out=[]
 for j in range(6):
  b_j=coeffs[j+6]%p
  a_j=(coeffs[j]+c0*b_j)%p
  out.append(Fp2(a_j,b_j,p,beta))
 return Fp12(out,xi)
class CurveSpec:
 def __init__(self,name,u,p,r,h1,b,beta,xi_coeffs,twist_type,P,Q_fp2):
  self.name=name
  self.u=u
  self.p=p
  self.r=r
  self.h1=h1
  self.b=b
  self.beta=beta
  self.xi=Fp2(xi_coeffs[0],xi_coeffs[1],p,beta)
  self.twist_type=twist_type
  self.b2=(Fp2(b,0,p,beta)/self.xi) if twist_type=="D" else(Fp2(b,0,p,beta)*self.xi)
  self.P=(P[0]%p,P[1]%p)
  self.Q=(Fp2(Q_fp2[0][0],Q_fp2[0][1],p,beta),Fp2(Q_fp2[1][0],Q_fp2[1][1],p,beta))
  self.hard_exp=(pow(p,4)-pow(p,2)+1)//r
 def is_on_e1(self,P)->bool:
  if P is None:
   return True
  x,y=P
  return(
isinstance(x,int)
and isinstance(y,int)
and 0<=x<self.p
and 0<=y<self.p
and(y*y-(x*x*x+self.b))%self.p==0
)
 def add1(self,P,Q):
  if P is None:
   return Q
  if Q is None:
   return P
  p=self.p
  x1,y1=P
  x2,y2=Q
  if x1==x2:
   if(y1+y2)%p==0:
    return None
   lam=(3*x1*x1*pow(2*y1,-1,p))%p
  else:
   lam=((y2-y1)*pow((x2-x1)%p,-1,p))%p
  x3=(lam*lam-x1-x2)%p
  y3=(lam*(x1-x3)-y1)%p
  return(x3,y3)
 def neg1(self,P):
  return None if P is None else(P[0],(-P[1])%self.p)
 def mul1(self,k:int,P):
  if P is None or k==0:
   return None
  if k<0:
   return self.mul1(-k,self.neg1(P))
  p=self.p
  def _jdbl(J):
   if J is None:return None
   X1,Y1,Z1=J
   if Y1==0:return None
   A=(X1*X1)%p;B=(Y1*Y1)%p;C=(B*B)%p
   D=(2*(((X1+B)*(X1+B)-A-C)%p))%p
   E=(3*A)%p;F=(E*E)%p
   X3=(F-2*D)%p
   Y3=(E*(D-X3)-8*C)%p
   Z3=(2*Y1*Z1)%p
   return(X3,Y3,Z3)
  def _jadd(J1,J2):
   if J1 is None:return J2
   if J2 is None:return J1
   X1,Y1,Z1=J1;X2,Y2,Z2=J2
   Z1Z1=(Z1*Z1)%p;Z2Z2=(Z2*Z2)%p
   U1=(X1*Z2Z2)%p;U2=(X2*Z1Z1)%p
   S1=(Y1*Z2*Z2Z2)%p;S2=(Y2*Z1*Z1Z1)%p
   if U1==U2:
    if S1!=S2:return None
    return _jdbl(J1)
   H=(U2-U1)%p;I=((2*H)*(2*H))%p;J=(H*I)%p
   r=(2*(S2-S1))%p;V=(U1*I)%p
   X3=(r*r-J-2*V)%p
   Y3=(r*(V-X3)-2*S1*J)%p
   Z3=(((Z1+Z2)*(Z1+Z2)-Z1Z1-Z2Z2)*H)%p
   return(X3,Y3,Z3)
  res=None
  base=(P[0],P[1],1)
  while k>0:
   if k&1:
    res=_jadd(res,base)
   base=_jdbl(base)
   k >>= 1
  if res is None or res[2]==0:
   return None
  zi=pow(res[2],-1,p)
  zi2=(zi*zi)%p
  return((res[0]*zi2)%p,(res[1]*zi2*zi)%p)
 def is_on_e2(self,Q)->bool:
  if Q is None:
   return True
  x,y=Q
  return y.sq()==x*x*x+self.b2
 def add2(self,P,Q):
  if P is None:
   return Q
  if Q is None:
   return P
  x1,y1=P
  x2,y2=Q
  if x1==x2:
   if(y1+y2).is_zero():
    return None
   lam=(x1.sq()*3)/(y1*2)
  else:
   lam=(y2-y1)/(x2-x1)
  x3=lam.sq()-x1-x2
  y3=lam*(x1-x3)-y1
  return(x3,y3)
 def neg2(self,Q):
  return None if Q is None else(Q[0],-Q[1])
 def mul2(self,k:int,Q):
  if k<0:
   return self.mul2(-k,self.neg2(Q))
  res=None
  base=Q
  while k>0:
   if k&1:
    res=self.add2(res,base)
   base=self.add2(base,base)
   k >>= 1
  return res
 def _line_e2_at_p(self,T,R,P)->Tuple[Optional[Tuple[Fp2,Fp2]],Fp12]:
  xP=Fp2(P[0],0,self.p,self.beta)
  yP=Fp2(P[1],0,self.p,self.beta)
  z=Fp2(0,0,self.p,self.beta)
  if T is None:
   return R,Fp12.one(self.xi)
  if R is None:
   return T,Fp12.one(self.xi)
  x1,y1=T
  x2,y2=R
  if x1==x2 and(y1+y2).is_zero():
   if self.twist_type=="D":
    return None,Fp12([xP,z,-x1,z,z,z],self.xi)
   return None,Fp12([xP,z,z,z,-(x1/self.xi),z],self.xi)
  if x1==x2:
   lam=(x1.sq()*3)/(y1*2)
  else:
   lam=(y2-y1)/(x2-x1)
  x3=lam.sq()-x1-x2
  y3=lam*(x1-x3)-y1
  if self.twist_type=="D":
   val=Fp12([yP,-(lam*xP),z,lam*x1-y1,z,z],self.xi)
  else:
   xinv=self.xi.inv()
   val=Fp12([yP,z,z,(lam*x1-y1)*xinv,z,-(lam*xP)*xinv],self.xi)
  return(x3,y3),val
 def final_exponentiation(self,f:Fp12)->Fp12:
  f1=f.conj()/f
  f2=f1.frob(2)*f1
  return f2.pow_fast(self.hard_exp)
 def pairing_pyecc_compat(self,P,Q)->Fp12:
  if P is None or Q is None:
   return Fp12.one(self.xi)
  m=abs(self.u)
  T=Q
  f=Fp12.one(self.xi)
  for bit in bin(m)[3:]:
   T,lval=self._line_e2_at_p(T,T,P)
   f=f.sq()*lval
   if bit=="1":
    T,lval=self._line_e2_at_p(T,Q,P)
    f=f*lval
  return self.final_exponentiation(f)
CURVES={
"BLS12_u4":CurveSpec(
"BLS12_u4",4,727,241,3,7,726,[2,1],"D",
(189,308),((333,537),(721,545)),
),
"BLS12_u-5":CurveSpec(
"BLS12_u-5",-5,7207,601,12,1,7206,[3,1],"M",
(455,5761),((3120,6636),(3183,461)),
),
"BLS12_381":CurveSpec(
"BLS12_381",
-0xd201000000010000,
0x1a0111ea397fe69a_4b1ba7b6434bacd7_64774b84f38512bf_6730d2a0f6b0f624_1eabfffeb153ffff_b9feffffffffaaab,
0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001,
0x396c8c005555e1568c00aaab0000aaab,
4,
0x1a0111ea397fe69a_4b1ba7b6434bacd7_64774b84f38512bf_6730d2a0f6b0f624_1eabfffeb153ffff_b9feffffffffaaaa,
[1,1],
"M",
(
0x17f1d3a73197d794_2695638c4fa9ac0f_c3688c4f9774b905_a14e3a3f171bac58_6c55e83ff97a1aef_fb3af00adb22c6bb,
0x08b3f481e3aaa0f1_a09e30ed741d8ae4_fcf5e095d5d00af6_00db18cb2c04b3ed_d03cc744a2888ae4_0caa232946c5e7e1,
),
(
(
0x024aa2b2f08f0a91_260805272dc51051_c6e47ad4fa403b02_b4510b647ae3d177_0bac0326a805bbef_d48056c8c121bdb8,
0x13e02b6052719f60_7dacd3a088274f65_596bd0d09920b61a_b5da61bbdc7f5049_334cf11213945d57_e5ac7d055d042b7e,
),
(
0x0ce5d527727d6e11_8cc9cdc6da2e351a_adfd9baa8cbdd3a7_6d429a695160d12c_923ac9cc3baca289_e193548608b82801,
0x0606c4a02ea734cc_32acd2b02bc28b99_cb3e287e85a763af_267492ab572e99ab_3f370d275cec1da1_aaa9075ff05f79be,
),
),
),
}
def pairing_pyecc_v8_reference(Q,P)->PyEccFQ12:
 C=CURVES["BLS12_381"]
 p=C.p
 if P is None or Q is None:
  return PyEccFQ12.one(p)
 def fp_to_fq12(v:int)->PyEccFQ12:
  return PyEccFQ12([v%p]+[0]*11,p)
 def fp2_to_fq12(v:Fp2)->PyEccFQ12:
  out=[0]*12
  out[0]=(v.c0-v.c1)%p
  out[6]=v.c1%p
  return PyEccFQ12(out,p)
 w=PyEccFQ12([0,1]+[0]*10,p)
 w2=w.sq()
 w3=w2*w
 inv2=(p+1)//2
 xi_inv=fp2_to_fq12(Fp2(inv2,(-inv2)%p,p,C.beta))
 w_inv=(w3*w2)*xi_inv
 w_inv2=(w2*w2)*xi_inv
 w_inv3=w3*xi_inv
 assert w*w_inv==PyEccFQ12.one(p)
 xP=fp_to_fq12(P[0])
 yP=fp_to_fq12(P[1])
 def linefunc(T1,T2):
  x1,y1=T1
  x2,y2=T2
  if x1==x2 and(y1+y2).is_zero():
   return None,xP-fp2_to_fq12(x1)*w_inv2
  if x1==x2:
   lam=(x1.sq()*3)/(y1*2)
  else:
   lam=(y2-y1)/(x2-x1)
  x3=lam.sq()-x1-x2
  y3=lam*(x1-x3)-y1
  val=(yP-fp2_to_fq12(y1)*w_inv3)-(fp2_to_fq12(lam)*w_inv)*(xP-fp2_to_fq12(x1)*w_inv2)
  return(x3,y3),val
 R=Q
 f=PyEccFQ12.one(p)
 for bit in bin(abs(C.u))[3:]:
  R,lv=linefunc(R,R)
  f=f.sq()*lv
  if bit=="1":
   R,lv=linefunc(R,Q)
   f=f*lv
 exp_fe=(p**12-1)//C.r
 res=PyEccFQ12.one(p)
 base=f
 while exp_fe:
  if exp_fe&1:
   res=res*base
  base=base.sq()
  exp_fe >>= 1
 return res
PINNED_PYECC_V8_G0_COEFFS=[3408834164464458755751340723502736743445402614640994055433339214424916442641449510670327077303074893591740399366532,1017299873256115394687936133146817339783508925356207904663165117501336940438300180831508525168135575931758510829235,1919447955347661378578718469488414822573562393353397544098339472673901193098010131520945815709482515519580400649694,233557331756520805040932826416017142246700002714928636467514104620558679338483625829873520553081791155104026612174,2882199334237819327910933128503231887000342950792587449681715803095618652567681747054312179958427092970985872417068,579878855790610229145575079003483905368886712027403088810647643659132674704592975818766405092658613973478871626949,3268798540077874559188095304926415053902298079662269128631117894259354335713488241073281881110999874366368799440511,2688711983546324406847903726099677850388169649284572370749691792743294691894680263880362424577638309433508620982332,3520140447471844017044610248175793726488927385800919015247604269617056365166670232096113218155158979455637700602719,1555267885602801620621747613743921378408444002839854792606782732724136830563310004098024452104661167182680744848589,2626389147790168154036854297373352480470342009417426750876875476996308393122833154115295241935326582225976246741447,873321072950766150592434764742436722571574260472569072177205897167854308426485977134306337249021436737462538398830]
PINNED_PYECC_V8_G7_11_COEFFS=[1867347511629554079974761154382156664335958759735800735724410679668149652347131260927883234790841331065864362369374,2164537764950527787954011593795131041553006823902391215911050125749522363950079230270700280536091190241516278479918,1158805665021324307925312012140778384264322605565928051255298372258974893515675388784636668591389012235960675111289,3769046470367353495861024059470250431185490889033161208664464599744204218246677587244512035131330852435852750477253,2968610478907009342317089086271183641828265760477850908961563158904452914212261390201521722198288578702168636945531,2857015389212677401560184332004859081262767657928069370149116815605324054804919487536606430056454026086448540421432,3991228251602010044645116469104924419563315997097207926014468059154399490906151404154326660527067087138252752325916,2970069468064463216169308277532410695181764727713685540169611582776183601691112842646712511202763726593622736481941,1743307112518184253430553331691565868887496761274901750084628060482555489343258192491875695954251792722404871825471,2061679473354698097429803079564970162982460403048863703099459992098867763582163387500696802297857225632180848539552,2227555322462571049625257949996953495606112193838806827341511534266044495665748934267117001541298833666711633195060,3361220732431483473447273012932998620590107705346500551670116471070771473706231818966125298187704827200377201159007]
