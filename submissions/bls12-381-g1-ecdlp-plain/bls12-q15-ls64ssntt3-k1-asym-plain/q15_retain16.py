import functools;import math;import random;import time;from decimal import Decimal,localcontext;from math import ceil,comb,factorial,floor,isqrt,log,log1p,log2;PHI15=[1,-1,0,1,-1,1,0,-1,1];U_BLS=-0xd201000000010000;F_TERMS=[(9,[1]),(6,[1,0,0,0,0,1]),(3,[1]),(0,[0,0,0,0,0,-1])];G_TERMS=[(3,[1]),(0,[U_BLS,0,0,0,0,U_BLS])];GRID=4;SENT=10**6;KMAX=64;RSTEP=1.0/1024.0;KA_MAX=16;DEFAULT_LX=70.0;DEFAULT_MESH=384;DEFAULT_ALPHA_F=2.74;DEFAULT_ALPHA_G=0.77;DEFAULT_SLACK=96.0;from q15_descent16 import(RHO_COEFS,RHO_TAB,RHO_TAB_LO,RHO_TAB_HI,rho_series,rho_lo,rho_hi,)
def _conv(a,b):
 out=[0.0]*(len(a)+len(b)-1);nz=[j for j,y in enumerate(b)if y]
 if nz:
  j0,j1=nz[0],nz[-1]+1;bb=b[j0:j1]
  for i,x in enumerate(a):
   if x:out[i+j0:i+j1]=[o+x*y for o,y in zip(out[i+j0:i+j1],bb)]
 return out
@functools.lru_cache(None)
def window_rows(n,base,iA,mesh,kmax=KA_MAX):
 h=(n-base)/mesh;wA=[log1p(h/(base+i*h))if i<iA else 0.0 for i in range(mesh)];wB=[log1p(h/(base+i*h))if i>=iA else 0.0 for i in range(mesh)];PA=[[1.0]]
 for j in range(1,kmax+1):PA.append([x/j for x in _conv(PA[-1],wA)])
 PB=[[1.0],wB];rows={}
 for jA in range(kmax+1):
  for jB in range(2):rows[jA,jB]=PA[jA]if jB==0 else _conv(PA[jA],PB[1])
 return rows,h
import operator as _OP;_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)))
@functools.lru_cache(None)
def ss_cum2(m,base,n,iA,mesh,alpha,trunc,kmax=KA_MAX):
 import q15_descent16 as _DS;keff=min(kmax,max(0,int(m//base)));rows,h=_DS.window_rows(n,base,iA,mesh,keff);out=[[0.0,0.0]for _ in range(kmax+1)];tab,ntab,sp=RHO_TAB_LO,len(RHO_TAB_LO),_SUMPROD;d=1.0/(base*RSTEP);hk=h*d;b=int(trunc*base/h)+1 if(trunc and h>0)else 0
 for j in range(keff+2):
  items=[];c=int(floor((m-j*h-j*base)/h))if h>0 else 10**9;k0=(m-j*base+alpha)*d;e=int((k0-(ntab-1))/hk)if hk>0.0 else 0
  for jB in(0,1):
   jA=j-jB
   if not(0<=jA<=keff):continue
   row,r_lo,r_hi=rows[jA,jB]
   if r_lo>=r_hi:continue
   a=r_hi-1 if(r_hi-1)<c else c
   if a<r_lo:continue
   imin=r_lo if not trunc else(r_lo if r_lo>a-b else a-b)
   if e>imin:imin=e
   if imin<=a:items.append((jA,jB,row,imin,a))
  if not items:continue
  t0=min(it[3]for it in items);t1=max(it[4]for it in items)
  if k0-t1*hk<=0.0 or k0-t0*hk>=ntab:arr=[1.0 if(k:=ceil(k0-i*hk))<=0 else(tab[k]if k<ntab else 0.0)for i in range(t0,t1+1)]
  else:arr=[tab[ceil(k0-i*hk)]for i in range(t0,t1+1)]
  for jA,jB,row,imin,a in items:out[jA][jB]=sp(row[imin:a+1],arr[imin-t0:a-t0+1])
 cum=[[0.0,0.0]for _ in range(kmax+1)]
 for jB in range(2):
  acc=0.0
  for jA in range(kmax+1):acc+=out[jA][jB];cum[jA][jB]=acc
 return tuple(tuple(x)for x in cum)
def ss_lower2(m,base,n,iA,kA,kB,mesh,alpha,trunc=0.0):import q15_descent16 as _DS;return _DS.ss_lower2(m,base,n,iA,kA,kB,mesh,alpha,trunc)
@functools.lru_cache(maxsize=1024)
def _ss_upper2_c(m,base,n,iA,kA,kB,mesh,alpha):
 if m<=base:return 1.0
 if n<=base:return rho_hi((m+alpha)/base)
 import q15_descent16 as _DS;f,h,hk,ihk=_DS._window_merged(n,base,iA,mesh,kA,1 if kB else 0);ntab=len(_DS.RHO_TAB_HI);g=1.0/(base*_DS.RSTEP);sp=_SUMPROD;_fl=floor;a=_DS._ONE_IDX;k0_0=(m+alpha)*g;plan=[];g_lo,g_hi=10**9,-1
 for j,row,r_lo,r_hi in f:
  b=int(_fl((m-j*base)/h))if h>0 else 10**9;imax=r_hi-1 if(r_hi-1)<b else b
  if imax<r_lo:continue
  if r_lo+j<g_lo:g_lo=r_lo+j
  if imax+j>g_hi:g_hi=imax+j
  plan.append((j,r_lo,imax,row))
 tot=0.0
 if plan:
  if k0_0-ihk[g_hi]>=0.0:idx0=list(map(int,map(k0_0.__sub__,ihk[g_lo:g_hi+1])))
  else:idx0=[int(v)if(v:=k0_0-s*hk)>=0.0 else _fl(v)for s in range(g_lo,g_hi+1)]
  e=(idx0[-1]<0)
  for j,r_lo,imax,row in plan:
   sh=j*a;d=k0_0-sh-ihk[r_lo+j]
   if d<ntab-1 and not e:tot+=sp(row[r_lo:imax+1],map(_DS._tab_hi_j(j).__getitem__,idx0[r_lo+j-g_lo:imax+j-g_lo+1]))
   elif d<ntab-1:tab=_DS.RHO_TAB_HI;c=a;tot+=sp(row[r_lo:imax+1],[1.0 if(k:=x-sh)<=c else tab[k]for x in idx0[r_lo+j-g_lo:imax+j-g_lo+1]])
   else:tot+=sp(row[r_lo:imax+1],[1.0 if(u:=(m-(j*base+i*h)-j*h+alpha)/base)<=1.0 else rho_hi(u)for i in range(r_lo,imax+1)])
 return min(tot,1.0)
def ss_upper2(m,base,n,iA,kA,kB,mesh,alpha):return _ss_upper2_c(floor(m),base,n,iA,kA,kB,mesh,alpha)
def _trim(a):
 while a and a[-1]==0:a.pop()
 return a
def pmod(a,m,p):
 a=_trim([x%p for x in a]);dm=len(m)-1;inv=pow(m[-1],-1,p)
 while len(a)-1>=dm:
  c=a[-1]*inv%p;sh=len(a)-1-dm
  for i in range(len(m)):a[sh+i]=(a[sh+i]-c*m[i])%p
  _trim(a)
 return a
def pmul(a,b,p):
 c=[0]*(len(a)+len(b)-1)if a and b else[]
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
 return _trim(c)
def padd(a,b,p):return _trim([((a[i]if i<len(a)else 0)+(b[i]if i<len(b)else 0))%p for i in range(max(len(a),len(b)))])
def pscal(a,c,p):return _trim([x*c%p for x in a])
def pdiv(a,b,p):
 a=_trim([x%p for x in a]);b=_trim([x%p for x in b]);q=[0]*max(1,len(a)-len(b)+1);inv=pow(b[-1],-1,p)
 while a and len(a)>=len(b):
  c=a[-1]*inv%p;sh=len(a)-len(b);q[sh]=c
  for i in range(len(b)):a[sh+i]=(a[sh+i]-c*b[i])%p
  _trim(a)
 return _trim(q),a
def pgcd(a,b,p):
 a=_trim([x%p for x in a]);b=_trim([x%p for x in b])
 while b:a,b=b,pmod(a,b,p)
 if a:inv=pow(a[-1],-1,p);a=[x*inv%p for x in a]
 return a
def pderiv(a,p):return _trim([i*a[i]%p for i in range(1,len(a))])
def ppowmod(a,e,m,p):
 r=[1];a=pmod(a,m,p)
 while e:
  if e&1:r=pmod(pmul(r,a,p),m,p)
  a=pmod(pmul(a,a,p),m,p);e>>=1
 return r
def roots_Fp(a,p):
 a=_trim([x%p for x in a])
 if len(a)<=1:return[]
 if p<=64:
  out=[]
  for r in range(p):
   v=0
   for c in reversed(a):v=(v*r+c)%p
   if v==0:out.append(r)
  return out
 g=pgcd(a,padd(ppowmod([0,1],p,a,p),[0,p-1],p),p)
 if len(g)<=1:return[]
 out=[]
 def _sp(f):
  d=len(f)-1
  if d==1:out.append((-f[0]*pow(f[1],-1,p))%p);return
  if f[0]==0:out.append(0);_sp(f[1:]);return
  h=(p-1)>>1
  for s in range(1,p):
   q=pgcd(f,padd(ppowmod([s,1],h,f,p),[p-1],p),p)
   if 0<len(q)-1<d:_sp(q);_sp(pdiv(f,q,p)[0]);return
 _sp(g);return sorted(out)
def factor_Fp(a,p,seed=1):
 rng=random.Random(seed)
 def split(poly,d):
  if len(poly)-1==d:return[poly]
  for _ in range(10000):
   r=_trim([rng.randrange(p)for _ in range(len(poly)-1)])
   if len(r)<2:continue
   if p==2:
    t,s=r,r
    for _ in range(d-1):t=pmod(pmul(t,t,p),poly,p);s=padd(s,t,p)
    g=pgcd(poly,s,p)
   else:g=pgcd(poly,padd(ppowmod(r,(p**d-1)//2,poly,p),[p-1],p),p)
   if 1<len(g)-1<len(poly)-1:q,_=pdiv(poly,g,p);return split(g,d)+split(q,d)
  raise RuntimeError(f"splitting failed at p={p}, d={d}")
 out=[];rest=_trim([x%p for x in a])
 for r in roots_Fp(rest,p):out.append([-r%p,1]);rest,_=pdiv(rest,[-r%p,1],p)
 d=2;x=[0,1];xp=ppowmod(x,p,rest,p)if len(rest)>1 else x
 while len(rest)-1>=2*d:
  xp=ppowmod(xp,p,rest,p);g=pgcd(rest,padd(xp,pscal(x,p-1,p),p),p)
  if len(g)>1:
   out+=split(g,d);rest,_=pdiv(rest,g,p)
   if len(rest)>1:xp=pmod(xp,rest,p)
  d+=1
 if len(rest)>1:out.append(rest)
 return out
def emul(a,b,m,p):return pmod(pmul(a,b,p),m,p)if a and b else[]
def einv(a,m,p):
 r0,r1=list(m),_trim(list(a));s0,s1=[],[1]
 while r1:q,r=pdiv(r0,r1,p);r0,r1=r1,r;s0,s1=s1,padd(s0,pscal(pmul(q,s1,p),p-1,p),p)
 return pmod(pscal(s0,pow(r0[0],-1,p),p),m,p)
def Etrim(A):
 while A and not A[-1]:A.pop()
 return A
def Emul(A,B,m,p):
 C=[[]for _ in range(len(A)+len(B)-1)]if A and B else[]
 for i,x in enumerate(A):
  if x:
   for j,y in enumerate(B):
    if y:C[i+j]=padd(C[i+j],emul(x,y,m,p),p)
 return Etrim(C)
def Emod(A,M,m,p):
 A=Etrim([list(x)for x in A]);dm=len(M)-1;inv=einv(M[-1],m,p)
 while len(A)-1>=dm:
  c=emul(A[-1],inv,m,p);sh=len(A)-1-dm
  for i in range(len(M)):A[sh+i]=padd(A[sh+i],pscal(emul(c,M[i],m,p),p-1,p),p)
  Etrim(A)
 return A
def Egcd(A,B,m,p):
 A=Etrim([list(x)for x in A]);B=Etrim([list(x)for x in B])
 while B:A,B=B,Emod(A,B,m,p)
 if A:inv=einv(A[-1],m,p);A=[emul(x,inv,m,p)for x in A]
 return A
def Epowmod(A,e,M,m,p):
 R=[[1]];A=Emod(A,M,m,p)
 while e:
  if e&1:R=Emod(Emul(R,A,m,p),M,m,p)
  A=Emod(Emul(A,A,m,p),M,m,p);e>>=1
 return R
def Equo(A,M,m,p):
 A=Etrim([list(x)for x in A]);dm=len(M)-1;Q=[[]for _ in range(max(0,len(A)-dm))]
 while len(A)-1>=dm:
  c=A[-1];sh=len(A)-1-dm;Q[sh]=c
  for i in range(len(M)):A[sh+i]=padd(A[sh+i],pscal(emul(c,M[i],m,p),p-1,p),p)
  Etrim(A)
 return Etrim(Q)
def root_multiplicities(A,q,m,p):
 A=Etrim([list(x)for x in A]);XP=Epowmod([[],[1]],q,A,m,p);diff=Etrim([padd(XP[i]if i<len(XP)else[],pscal([1]if i==1 else[],p-1,p),p)for i in range(max(len(XP),2))]);R=Egcd(A,diff,m,p);a=[]
 while len(R)>1:a.append(len(R)-1);A=Equo(A,R,m,p);R=Egcd(A,R,m,p)
 a.append(0);return[k+1 for k in range(len(a)-1)for _ in range(a[k]-a[k+1])]
def poly_over_ext(terms,m,p):
 deg=max(d for d,_ in terms);co=[[]for _ in range(deg+1)]
 for d,c in terms:
  v=[]
  for i,ci in enumerate(c):
   ci_m=ci%p
   if ci_m:v=padd(v,pscal(ppowmod([0,1],i,m,p),ci_m,p),p)
  co[d]=pmod(v,m,p)if v else[]
 return co
@functools.lru_cache(None)
def structure(p):
 Hp=[x%p for x in PHI15];sq=pgcd(Hp,pderiv(Hp,p),p);sqf=pdiv(Hp,sq,p)[0]if len(sq)>1 else Hp;out=[]
 for hi in factor_Fp(sqf,p):
  e,rest=0,Hp
  while True:
   quo,rem=pdiv(rest,hi,p)
   if rem:break
   rest,e=quo,e+1
  d1=len(hi)-1;mf=root_multiplicities(poly_over_ext(F_TERMS,hi,p),p**d1,hi,p);mg=root_multiplicities(poly_over_ext(G_TERMS,hi,p),p**d1,hi,p);out.append([d1,e,mf,mg])
 return out
def primes(lo,hi):return[p for p in range(lo,hi)if p>=2 and all(p%q for q in range(2,isqrt(p)+1))]
def _pdf_add(pdf,mass_units,prob):pdf[mass_units]=pdf.get(mass_units,0.0)+prob
def _convolve(a,b):
 out={};g=out.get;bl=list(b.items())
 for x,px in a.items():
  for y,py in bl:k=x+y;out[k]=g(k,0.0)+px*py
 return out
def _prune(pdf,g=64*GRID):
 keep={}
 for x,v in pdf.items():y=SENT if x>=SENT else x if v>1e-30 else-(-x//g)*g;keep[y]=keep.get(y,0.0)+v
 return keep
def local_pdf(p,st,side,sieved,up):
 lp=log2(p);rnd=ceil if up else floor;pdf={0:1.0}
 if p==2 and side=="g" and not sieved:
  assert len(st)==2 and all(d1==4 and e==1 for d1,e,_,_ in st);comp={};comp[0]=16.0/17.0
  for k in range(1,6):pr=(16.0/17.0)*(16.0**(-k))*(15.0/16.0);_pdf_add(comp,rnd(4*(3*k)*lp*GRID),pr)
  a=(16.0/17.0)*(16.0**(-6));_pdf_add(comp,rnd(4*16*lp*GRID),a);assert abs(sum(comp.values())-1.0)<1e-15;return _convolve(comp,comp)
 for d1,e,mf,mg in st:
  mults=mf if side=="f" else mg
  if not mults or(sieved and d1!=1):continue
  q=p**d1
  def tail(j,q=q,mults=mults):return(q/(q+1.0))*sum(min(1.0/q,mu*(q**(-((j+mu-1)//mu))))for mu in mults)
  comp={};prev=tail(1);comp[0]=1.0-prev
  for j in range(1,1000):
   nxt=tail(j+1);_pdf_add(comp,rnd(d1*(j-1 if sieved else j)*lp*GRID),prev-nxt);prev=nxt
   if nxt<1e-200:_pdf_add(comp,SENT if up else rnd(d1*(j+(0 if sieved else 1))*lp*GRID),nxt);break
  else:_pdf_add(comp,SENT,prev)
  pdf=_convolve(pdf,comp)
 return pdf
STRUCT_TABLE=None;LAWS=None
def structure_of(p):
 if STRUCT_TABLE is not None and str(p)in STRUCT_TABLE:return STRUCT_TABLE[str(p)]
 return structure(p)
def load_table(stats):
 global STRUCT_TABLE,LAWS
 STRUCT_TABLE=stats["prime_structure"]["table"];LAWS=stats.get("omitted_law");omitted_pdf.cache_clear();base_primitive.cache_clear()
@functools.lru_cache(None)
def base_primitive(pmax_exact=512):
 f=1.0
 for p in primes(2,pmax_exact):
  for d1,e,mf,mg in structure_of(p):f*=1.0-p**(-2.0*d1)
 j0=int(log2(pmax_exact))
 for j in range(j0,200):f*=1.0-8.0*1.26*(2.0**(j+1))/((j+1)*log(2.0))*(2.0**(-2*j))
 return f
def large_block_pdf(j,up,deg_side=72):
 lam=float(deg_side)*1.26*(2.0**(j+1))/((j+1)*log(2.0))*(2.0**(-2*j));pdf={0:1.0}
 if lam<1e-30:return pdf
 comp={};tot=0.0;mass=j+1 if up else j
 for t in range(1,12):pr=lam*(2.0**(-j*(t-1)))*(1.0-2.0**(-j));_pdf_add(comp,ceil(mass*t*GRID)if up else floor(mass*t*GRID),pr);tot+=pr
 for t in range(2,8):pr=(lam*lam/2.0)*(2.0**(-j*(t-2)))*(t-1);_pdf_add(comp,ceil(mass*t*GRID)if up else floor(mass*t*GRID),pr);tot+=pr
 if up:
  for t in range(2,65):
   for k in range(1,t+1):
    if(k==1 and t<12)or(k==2 and t<8):continue
    pr=(lam**k)/factorial(k)*comb(t-1,k-1)*(2.0**(-j*(t-k)));_pdf_add(comp,ceil(mass*t*GRID),pr);tot+=pr
  mu=2.0*max(lam,2.0**(-j));pr=sum(t*(mu**t)/2.0 for t in range(65,400));_pdf_add(comp,SENT,pr);tot+=pr
 comp[0]=max(0.0,1.0-tot);return comp
@functools.lru_cache(None)
def omitted_pdf(side,up,pmax_exact=512,lx_max=74):
 pdf={0:1.0};a=1.0;d=72 if side=="f" else 24;c=36.0 if side=="f" else 12.0
 for p in primes(2,pmax_exact):
  st=structure_of(p)
  if p>=256:
   for d1,e,mf,mg in st:
    if d1>1:a-=len(mf if side=="f" else mg)*(p**(-d1))
  pdf=_prune(_convolve(pdf,local_pdf(p,st,side,p>=256,up)))
 j0=int(log2(pmax_exact))
 for j in range(j0,lx_max):pdf=_prune(_convolve(pdf,large_block_pdf(j,up,d)));a-=c*1.26*(2.0**(j+1))/((j+1)*log(2.0))*(2.0**(-2*j))
 b=1.26*4.0/((lx_max+1)*log(2.0))*(2.0**(-lx_max));a-=c*b;return pdf,a
SL={"f":(300,640),"g":(300,640)}
def law(side):
 lo,hi=SL[side];pdf,o=omitted_pdf(side,True);c=[0.0]*41;u=lambda v:float("%.3e"%(v*1.005))if v else 0.0
 for x,v in pdf.items():
  if x>hi:c[min(-(-x//256),40)]+=v
 return[floor(sum(v for x,v in pdf.items()if x<=lo)*1e10)/1e10,[u(pdf.get(x,0.0))for x in range(lo+1,hi+1)],[u(v)for v in c[2:]],o,]
def _law(side):return LAWS[side]if LAWS else law(side)
@functools.lru_cache(maxsize=1024)
def loss(side,m,n,iA,kA,kB,alpha,slack,lx=DEFAULT_LX,mesh=DEFAULT_MESH,trunc=0.0):
 s=int(floor((slack-1.0-m/128.0)*GRID));b0,fine,blk,_=_law(side);lo,hi=SL[side];assert lo<=s<=hi and m<2560;d=ss_lower2(m,lx,n,iA,kA,kB,mesh,alpha,trunc)*b0
 if d<=0.0:return 1.0
 a={}
 for idx in range(s-lo,len(fine)):
  v=fine[idx]
  if v:x_u=lo+1+idx;xg=64*(-(-x_u//(64*GRID)));a[xg]=a.get(xg,0.0)+v
 e=1e-12*d;num=0.0
 for xg,v in a.items():c=1.0 if(m-xg<=lx or v<=e)else ss_upper2(m-xg,lx,n,iA,kA,kB,mesh,alpha);num+=v*c
 for b,v in enumerate(blk,2):
  if v:xg=64*b;c=1.0 if(m-xg<=lx or v<=e)else ss_upper2(m-xg,lx,n,iA,kA,kB,mesh,alpha);num+=v*c
 return num/d
def counted_fraction():ordf,ordg=_law("f")[3],_law("g")[3];return max(0.0,ordf+ordg-1.0)*base_primitive()
def retention(nf,ng,n,iA,kA,kB,slack=DEFAULT_SLACK,lx=DEFAULT_LX,mesh=DEFAULT_MESH,alpha_f=DEFAULT_ALPHA_F,alpha_g=DEFAULT_ALPHA_G):lf=loss("f",ceil(nf),n,iA,kA,kB,alpha_f,slack,lx=lx,mesh=mesh);lg=loss("g",ceil(ng),n,iA,kA,kB,alpha_g,slack,lx=lx,mesh=mesh);return max(0.0,1.0-lf-lg)*counted_fraction(),lf,lg
def cell_loss(side,slack):pdf,_=omitted_pdf(side,True);return sum(pr for x,pr in pdf.items()if x>slack*GRID)
def _mul_phi15_mod(a,b,mod):
 a0,a1,a2,a3,a4,a5,a6,a7=a;b0,b1,b2,b3,b4,b5,b6,b7=b
 s0,s1,s2,s3=a0+a4,a1+a5,a2+a6,a3+a7;t0,t1,t2,t3=b0+b4,b1+b5,b2+b6,b3+b7
 l0=a0*b0;l1=a0*b1+a1*b0;l2=a0*b2+a1*b1+a2*b0;l3=a0*b3+a1*b2+a2*b1+a3*b0;l4=a1*b3+a2*b2+a3*b1;l5=a2*b3+a3*b2;l6=a3*b3
 h0=a4*b4;h1=a4*b5+a5*b4;h2=a4*b6+a5*b5+a6*b4;h3=a4*b7+a5*b6+a6*b5+a7*b4;h4=a5*b7+a6*b6+a7*b5;h5=a6*b7+a7*b6;h6=a7*b7
 m0=s0*t0-l0-h0;m1=s0*t1+s1*t0-l1-h1;m2=s0*t2+s1*t1+s2*t0-l2-h2;m3=s0*t3+s1*t2+s2*t1+s3*t0-l3-h3;m4=s1*t3+s2*t2+s3*t1-l4-h4;m5=s2*t3+s3*t2-l5-h5;m6=s3*t3-l6-h6
 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14=l0,l1,l2,l3,l4+m0,l5+m1,l6+m2,m3,h0+m4,h1+m5,h2+m6,h3,h4,h5,h6
 c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14
 c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13
 c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12
 c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11
 c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10
 c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9
 c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8
 return[c0%mod,c1%mod,c2%mod,c3%mod,c4%mod,c5%mod,c6%mod,c7%mod]
def _ypow_tab():
 out=[]
 for k in range(15):
  t=[0]*15;t[k]=1
  for i in range(14,7,-1):
   v=t[i]
   if v:t[i]=0;t[i-1]+=v;t[i-3]-=v;t[i-4]+=v;t[i-5]-=v;t[i-7]+=v;t[i-8]-=v
  out.append(t[:8])
 return out
_YPOW=_ypow_tab();_W=_YPOW[5];_WP1=[(1 if i==0 else 0)+_W[i]for i in range(8)];_W2=_YPOW[10]
def _norm_q15_mod(a,mod):
 v0,v1,v2,v3,v4,v5,v6,v7=a
 v0,v1,v2,v3,v4,v5,v6,v7=_mul_phi15_mod(a,((v0-v2-v6+v7)%mod,(v2+v4-v7)%mod,(-v3+v6)%mod,(-v2-v6)%mod,(v1+v2-v7)%mod,(-v2+v5+v7)%mod,(-v6)%mod,(v2-v3+v6-v7)%mod),mod)
 b0,b1,b2,b3,b4,b5,b6,b7=(v0+v2+v4)%mod,(-v4)%mod,(-v2-v6)%mod,v2,(-v2-v4+v7)%mod,(v4+v5)%mod,(v2+v3)%mod,(v1-v2-v4-v6)%mod
 c8=(v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1)%mod;c10=(v3*b7+v4*b6+v5*b5+v6*b4+v7*b3)%mod;c13=(v6*b7+v7*b6)%mod
 q0=(v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7)%mod
 q5=(v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13)%mod
 return(q0*q0-q0*q5+q5*q5)%mod
def verify_retain16(n_samples=250,seed=11,recompute_full=False):
 t0=time.perf_counter();bp=base_primitive();m=(2,3,5,7,11,13,17,19,31,61,257,509)
 for p in m:
  q=structure(p)
  if STRUCT_TABLE is not None and str(p)in STRUCT_TABLE:assert q==STRUCT_TABLE[str(p)]
 if recompute_full or LAWS is None:pdf_f,s=omitted_pdf("f",True);pdf_g,r=omitted_pdf("g",True);o=round(sum((x/GRID)*pr for x,pr in pdf_f.items()if x<SENT),3);n=round(sum((x/GRID)*pr for x,pr in pdf_g.items()if x<SENT),3);l,k=cell_loss("f",96.0),cell_loss("g",96.0)
 else:s,r=_law("f")[3],_law("g")[3];o=n=None;l=sum(_law("f")[1][384-SL["f"][0]:])+sum(_law("f")[2]);k=sum(_law("g")[1][384-SL["g"][0]:])+sum(_law("g")[2])
 cf=counted_fraction();rng=random.Random(seed);g={}
 for p in(2,3,5,19,31):
  st=structure(p);Hp=[x%p for x in PHI15];sq=pgcd(Hp,pderiv(Hp,p),p);sqf=pdiv(Hp,sq,p)[0]if len(sq)>1 else Hp;factors=factor_Fp(sqf,p);K=140 if p==2 else(12 if p in(3,5)else 6);M=p**K;lp=log2(p);d,c=[],[];rej=0
  while len(d)<n_samples:
   a=[rng.randrange(M)for _ in range(8)];b=[rng.randrange(M)for _ in range(8)]
   if any((not pmod(a,hi,p))and(not pmod(b,hi,p))for hi in factors):rej+=1;continue
   a2=_mul_phi15_mod(a,a,M);b2=_mul_phi15_mod(b,b,M);a3=_mul_phi15_mod(a2,a,M);b3=_mul_phi15_mod(b2,b,M);a6=_mul_phi15_mod(a3,a3,M);b6=_mul_phi15_mod(b3,b3,M);a9=_mul_phi15_mod(a6,a3,M);b9=_mul_phi15_mod(b6,b3,M);w2b3=_mul_phi15_mod(_W2,b3,M);g_el=[(a3[i]-U_BLS*w2b3[i])%M for i in range(8)];t1=_mul_phi15_mod(_WP1,_mul_phi15_mod(a6,b3,M),M);t2=_mul_phi15_mod(a3,b6,M);t3=_mul_phi15_mod(_W,b9,M);f_el=[(a9[i]+t1[i]+t2[i]-t3[i])%M for i in range(8)]
   for el,arr in((f_el,d),(g_el,c)):
    N=_norm_q15_mod(el,M);v=0
    if N==0:v=K
    else:
     while v<K and N%p==0:N//=p;v+=1
    arr.append(v*lp)
  th_f=local_pdf(p,st,"f",False,True);th_g=local_pdf(p,st,"g",False,True);j=sum((x/GRID)*pr for x,pr in th_f.items()if x<SENT);h=sum((x/GRID)*pr for x,pr in th_g.items()if x<SENT);f=sum(d)/len(d);e=sum(c)/len(c)
  if p==2:assert max(c)<=128.0+1e-9
  g[p]=dict(K=K,factors=len(factors),emp_mean_f=round(f,3),th_mean_f=round(j,3),emp_mean_g=round(e,3),th_mean_g=round(h,3),max_f=round(max(d),1),max_g=round(max(c),1),);assert f<=j+1.5;assert e<=h+1.5
 u,lf96,lg96=retention(680,740,120.0,128,3,1,slack=96.0);t,y,w=retention(680,740,120.0,128,3,1,slack=128.0);assert lf96<5e-5 and lg96<5e-5;dt=time.perf_counter()-t0;return dict(time_s=round(dt,3),probes_verified=len(m),base_primitive=round(bp,6),ordinary_f=round(s,6),ordinary_g=round(r,6),counted_fraction=round(cf,6),mean_omitted_bits=dict(f=o,g=n),cell_loss_96=dict(f=l,g=k),sample_node_slack96=dict(ret=round(u,6),loss_f=lf96,loss_g=lg96),sample_node_slack128=dict(ret=round(t,6),loss_f=y,loss_g=w),residue_checks=g,)
if __name__=="__main__":import json;res=verify_retain16();print(json.dumps(res,indent=2))
