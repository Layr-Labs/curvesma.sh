"""cm_models.py: Self-contained.""";import array;import collections;import functools;import math;import operator as _OP;from decimal import Decimal,localcontext;LN2=math.log(2.0);_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));GAMMA=0.5772156649015329;MONT5=280.0;ECM_TORSION=16.0;ECM_WHEELS=(30,210,2310,30030,510510)
def build_rho_table(kmax=16,nt=120):
 with localcontext()as ctx:
  ctx.prec=80;zero,one=Decimal(0),Decimal(1);a=[None,[one]+[zero]*(nt-1)]
  for k in range(2,kmax+1):
   prev,c=a[k-1],[zero]*nt
   for m in range(nt-1):c[m+1]=(prev[m]+m*c[m])/(k*(m+1))
   c[0]=prev[0]-sum(c[1:]);a.append(c)
  return[None]+[[float(x)for x in c[:80]]for c in a[1:]]
RHO_C=build_rho_table()
def _build_rho_tail(S=128,umax=45):
 r=[1.0]*(S+1)+[1.0-math.log(1.0+j/S)for j in range(1,S+1)]
 for i in range(2*S+1,umax*S+1):u=i/S;num=(r[i-S]+4.0*sum(r[i-S+1:i:2])+2.0*sum(r[i-S+2:i:2]))/(3.0*S);r.append(num/(u-1.0/(3.0*S)))
 return S,umax,r
_RHO_S,_RHO_UMAX,_RHO_TAIL=_build_rho_tail()
def _trim_rev(r):
 if r is None:return None
 rv=list(reversed(r))
 while len(rv)>1 and abs(rv[0])<1e-18*abs(r[0]):rv.pop(0)
 return tuple(rv)
_RHO_C_REV=tuple(_trim_rev(r)for r in RHO_C);_RHO_C_LEN=len(_RHO_C_REV)
@functools.lru_cache(None)
def rho_exact(u):
 if u<=1.0:return 1.0
 k=int(u)
 if u>k:k+=1
 if k<_RHO_C_LEN:
  x=k-u;v=0.0
  for c in _RHO_C_REV[k]:v=v*x+c
  return v if v>0.0 else 0.0
 if u>=_RHO_UMAX:return 0.0
 pos=u*_RHO_S;idx=int(pos);frac=pos-idx;y0,y1=_RHO_TAIL[idx],_RHO_TAIL[idx+1];return math.exp((1.0-frac)*math.log(y0)+frac*math.log(y1))if y0>0.0 and y1>0.0 else 0.0
@functools.lru_cache(None)
def rho_db(u,log2_N):r0=rho_exact(u);r1=rho_exact(max(0.0,u-1.0));return max(1e-300,r0-GAMMA*r1/max(1.0,log2_N*LN2))
def log2_li(x):y=x*LN2;return x-math.log2(y)+math.log2(1.0+1.0/y+2.51/(y*y))
def primes_upto(n):
 a=bytearray(b"\x01")*(n+1);a[:2]=b"\x00\x00"
 for p in range(2,math.isqrt(n)+1):
  if a[p]:a[p*p::p]=b"\x00"*((n-p*p)//p+1)
 return[p for p in range(2,n+1)if a[p]]
def _ret_coeffs(weights,normalizer,length):
 _sp=_SUMPROD;jm=length
 while jm>0 and weights[jm]==0.0:jm-=1
 if jm==0:return[math.exp(-normalizer)]+[0.0]*length
 j_lo=1
 while j_lo<=jm and weights[j_lo]==0.0:j_lo+=1
 a=[j*weights[j]for j in range(jm,j_lo-1,-1)];span=jm-j_lo+1;out=[math.exp(-normalizer)]+[0.0]*length
 for n in range(j_lo,length+1):
  if n>=jm:val=_sp(a,out[n-jm:n-j_lo+1])
  else:val=_sp(a[jm-n:span],out[0:n-j_lo+1])
  out[n]=val/n
  if val<-1e-13:raise ArithmeticError("negative coefficient beyond roundoff tolerance")
 return out
class Retention:
 def __init__(self,B_bits,X_bits,*,prime_min=2**24,step=0.25,max_bits=760,tilt=0.05,explicit_bits=14,power_terms=8,odd=1):
  self.B,self.X,self.minimum,self.step=B_bits,X_bits,prime_min,step;self._lmin=math.log2(prime_min);self.tilt,self.length=tilt,math.ceil(max_bits/step);d=("small","sieve_geo","large_geo","sieve_sf","large_sf");weights={k:[0.0]*(self.length+1)for k in d};totals=collections.Counter();a=min(float(explicit_bits),B_bits)
  for p in primes_upto(int(2**a)-1)[odd:]:
   b=math.log2(p);bi=round(b/step);q=math.exp(tilt*bi*step-LN2*b)
   if p<prime_min:c=(("small",False),)
   else:pref="sieve"if b<X_bits else "large";c=((pref+"_geo",False),(pref+"_sf",True))
   for name,sf in c:
    totals[name]+=math.log1p(q)if sf else -math.log1p(-q);qk=q
    for k in range(1,self.length+1):
     idx=k*bi
     if idx>self.length:break
     sgn=-1 if sf and k%2==0 else 1;weights[name][idx]+=sgn*qk/k;qk*=q
     if qk<1e-25:break
  def continuum(left,right,pref):
   if left>=right:return
   w0=step/4.0;a=math.ceil((right-left)/w0);w=(right-left)/a;_exp=math.exp;_len=self.length;_pt=power_terms
   if pref=="small":
    ws=weights["small"];ts=totals["small"]
    for i in range(a):
     b=left+(i+0.5)*w;bi=round(b/step);idx=bi
     for k in range(1,_pt+1):
      ex=k*tilt*bi*step-(k-1)*LN2*b
      if ex<-75.0 and idx>_len:break
      amt=_exp(ex)*w/(k*b);ts+=amt
      if idx<=_len:ws[idx]+=amt
      idx+=bi
    totals["small"]=ts
   else:
    wg=weights[pref+"_geo"];wf=weights[pref+"_sf"];tg=totals[pref+"_geo"];tf=totals[pref+"_sf"]
    for i in range(a):
     b=left+(i+0.5)*w;bi=round(b/step);idx=bi
     for k in range(1,_pt+1):
      ex=k*tilt*bi*step-(k-1)*LN2*b
      if ex<-75.0 and idx>_len:break
      amt=_exp(ex)*w/(k*b);tg+=amt;sa=-amt if(k&1)==0 else amt;tf+=sa
      if idx<=_len:wg[idx]+=amt;wf[idx]+=sa
      idx+=bi
    totals[pref+"_geo"]=tg;totals[pref+"_sf"]=tf
  lm=self._lmin;continuum(a,min(lm,B_bits),"small");continuum(max(a,lm),min(X_bits,B_bits),"sieve");continuum(max(a,X_bits),B_bits,"large");self.weights,self.normalizers=weights,dict(totals);e=[sum(weights[k][j]for k in("small","sieve_geo","large_geo"))for j in range(self.length+1)];self.denominator=_ret_coeffs(e,sum(totals[k]for k in("small","sieve_geo","large_geo")),self.length);self.sel_norm=math.exp(totals["sieve_sf"]+totals["large_sf"]-totals["sieve_geo"]-totals["large_geo"]);self._c={};self._bkeys={False:[],True:[]}
 def co(self,k):
  v=self._c.get(k)
  if v is None:ln=self.length if k.startswith("sieve")else (self.length if self.length<2048 else 2048);v=_ret_coeffs(self.weights[k],self.normalizers[k],ln);self._c[k]=v
  return v
 def two(self,n,a,b=9**9,win=None,sf=False):
  a=n if n<a else a
  if a<0 or b<0:return 0.0
  c=self._c;D=self.length if self.length<2048 else 2048;lim=a if a<D else D;e=b if b<D else D
  if win is None and e>=lim:e=D
  mk=(e if win is None else b,win,sf);m=c.get(mk)
  if m is None:
   _sp=_SUMPROD;sm=self.co("small");lg=self.co("large_sf"if sf else "large_geo")
   if win is None:
    import bisect as _bs;bks=self._bkeys[sf];ip=_bs.bisect_left(bks,e)
    if ip>0 and(ip==len(bks)or e-bks[ip-1]<=bks[ip]-e):
     pb=bks[ip-1];m=list(c[(pb,None,sf)]);_add=_OP.add
     for j in range(pb+1,e+1):
      cb=lg[j]
      if cb!=0.0:m[j:D+1]=list(map(_add,m[j:D+1],map(cb.__mul__,sm[:D+1-j])))
    elif ip<len(bks)and bks[ip]-e<=64:
     nb_k=bks[ip];m=list(c[(nb_k,None,sf)]);_sub=_OP.sub
     for j in range(e+1,nb_k+1):
      cb=lg[j]
      if cb!=0.0:m[j:D+1]=list(map(_sub,m[j:D+1],map(cb.__mul__,sm[:D+1-j])))
    else:
     lg_f=lg[:e+1]
     while len(lg_f)>1 and lg_f[-1]==0.0:lg_f.pop()
     Llg=len(lg_f);l0=lg_f[0];f=next((i for i in range(1,Llg)if lg_f[i]),Llg);m=[l0*sm[s]for s in range(D+1)]
     if f<Llg:
      d=lg_f[f:][::-1];Lt=len(d)
      for s in range(f,D+1):hi=s if s<Llg-1 else Llg-1;m[s]+=_sp(d[Lt-1-(hi-f):Lt],sm[s-hi:s-f+1])
    c[mk]=m;_bs.insort(bks,e)
   else:
    st=self.step;w0,w1,w2=win;lg_f=[v if(v and(l*st<=w2 or any(self.X*k-w2<=l*st<=w1*k+w2 for k in range(1,w0+1))))else 0.0 for l,v in enumerate(lg[:e+1])]
    while len(lg_f)>1 and lg_f[-1]==0.0:lg_f.pop()
    Llg=len(lg_f);ik=("tw_inc",e,w0,w1,sf);ist=c.get(ik)
    if ist is not None and ist[2]<64:
     plg,pm,icnt=ist;Lp=len(plg);Lm=Llg if Llg>Lp else Lp;g=[]
     for j in range(Lm):
      a_v=lg_f[j]if j<Llg else 0.0;b_v=plg[j]if j<Lp else 0.0
      if a_v!=b_v:g.append((j,a_v-b_v))
     if len(g)<=48:
      m=list(pm);_add=_OP.add
      for j,dv in g:m[j:D+1]=list(map(_add,m[j:D+1],map(dv.__mul__,sm[:D+1-j])))
      c[ik]=(lg_f,m,icnt+1);c[mk]=m
     else:ist=None
    else:ist=None
    if ist is None:
     l0=lg_f[0];f=next((i for i in range(1,Llg)if lg_f[i]),Llg);m=[l0*sm[s]for s in range(D+1)]
     if f<Llg:
      d=lg_f[f:][::-1];Lt=len(d)
      for s in range(f,D+1):hi=s if s<Llg-1 else Llg-1;m[s]+=_sp(d[Lt-1-(hi-f):Lt],sm[s-hi:s-f+1])
     c[ik]=(lg_f,m,0);c[mk]=m
  sk="sieve_sf_rev"if sf else "sieve_geo_rev";sv_r=c.get(sk)
  if sv_r is None:sv_r=self.co("sieve_sf"if sf else "sieve_geo")[::-1];c[sk]=sv_r
  off=self.length-n
  if win is None:
   tk=("two",n,lim,e,sf);tv=c.get(tk)
   if tv is not None:return tv
   pv=c.get(("two",n,lim-1,e,sf))
   if pv is not None:tv=pv+m[lim]*sv_r[off+lim];c[tk]=tv;return tv
   tv=_SUMPROD(m[:lim+1],sv_r[off:off+lim+1]);c[tk]=tv;return tv
  return _SUMPROD(m[:lim+1],sv_r[off:off+lim+1])
 def cap(self,nb):return math.floor(math.ceil(nb)/self._lmin)
 def at(self,nb,sl,sb=None):
  st=self.step;n=round(nb/st);rb=(math.floor(math.ceil(nb)/self._lmin)+1)*0.0625;a=math.floor((sl-rb)/st)
  if a<0 or n<0:return 0.0
  lim=a if a<n else n;b=9**9 if sb is None else math.floor((sb-rb-0.125)/st)
  if b<0:return 0.0
  if b>=lim:b=9**9
  ck=("at",n,lim,b);v=self._c.get(ck)
  if v is None:r=self.sel_norm*self.two(n,lim,b,None,True)/self.denominator[n];v=0.0 if r<0.0 else (1.0 if r>1.0 else r);self._c[ck]=v
  return v
 def survivor_upper(self,nb,sl,ex=0.0,sb=None,lb=None,kmax=4):
  n=round(nb/self.step);a=math.floor((sl+ex)/self.step)
  if sb is None:return self.two(n,a)/self.denominator[n]
  return self.two(n,a,math.floor((sb+0.25)/self.step),(kmax,lb,(self.cap(nb)+2)/16.0+0.25))/self.denominator[n]
_FFT_PLANS={}
class QuantizedRetention(Retention):
 def __init__(self,B_bits,X_bits,*,q_step=3.75,prime_min=2**33,step=0.25,max_bits=800,tilt=0.05,explicit_bits=14,power_terms=8,odd=1):
  super().__init__(B_bits,X_bits,prime_min=prime_min,step=step,max_bits=max_bits,tilt=tilt,explicit_bits=explicit_bits,power_terms=power_terms,odd=odd);self.q_step=float(q_step);qi=round(q_step/step);assert abs(qi*step-q_step)<1e-12;self.q_i=qi;self._dmax=200 if q_step>4.0 else (120 if prime_min<(1<<33)else 72);self._qc={};hi=min(float(X_bits),float(B_bits));lo=max(float(explicit_bits),self._lmin);self._wmax=int(math.ceil(max_bits/q_step*1.12))+8;ag={};asf={};D=self._dmax;W=self._wmax
  if hi>lo:
   w0=step/4.0;a=math.ceil((hi-lo)/w0);w=(hi-lo)/a;_exp=math.exp
   for i in range(a):
    b=lo+(i+0.5)*w;bi=round(b/step);wq=round(b/q_step);di=bi-wq*qi
    for k in range(1,3):
     wk=k*wq;dk=k*di
     if wk>W or dk<-D or dk>D:break
     ex=k*tilt*bi*step-(k-1)*LN2*b
     if ex<-75.0:break
     amt=_exp(ex)*w/(k*b);key=(wk,dk);ag[key]=ag.get(key,0.0)+amt;asf[key]=asf.get(key,0.0)+(-amt if(k&1)==0 else amt)
  self._ag=ag;self._asf=asf;self._C_geo=None;self._C_sf=None
 def _get_C(self,sf):
  if sf and self._C_sf is not None:return self._C_sf
  if(not sf)and self._C_geo is not None:return self._C_geo
  e=self._asf if sf else self._ag;norm=self.normalizers["sieve_sf"if sf else "sieve_geo"];D=self._dmax;qi=self.q_i;ln=self.length;W=min(self._wmax,(ln+D)//qi);sp=_SUMPROD;span=2*D+1;c0=math.exp(-norm);by_w=collections.defaultdict(list)
  for (wk,dk),av in e.items():
   if av!=0.0 and wk<=W:by_w[wk].append((dk,wk*av))
  wks=sorted(by_w);C=[[0.0]*span for _ in range(W+1)];C[0][D]=c0
  if wks:
   N=1<<(2*D).bit_length();half=N>>1;pl=_FFT_PLANS.get(N)
   if pl is None:
    br=[0]*N
    for i in range(1,N):br[i]=(br[i>>1]>>1)|((i&1)*half)
    tf=[];ti=[];ms=2
    while ms<=N:hm=ms>>1;ang=2.0*math.pi/ms;wi=[complex(math.cos(ang*j),math.sin(ang*j))for j in range(hm)];wf=[z.conjugate()for z in wi];tf.append((ms,hm,wf));ti.append((ms,hm,wi));ms<<=1
    pl=(br,tf,ti);_FFT_PLANS[N]=pl
   br,tw_f,tw_i=pl;d,c=wks[0],wks[-1];L=c-d+1;_add,_sub,_mul=_OP.add,_OP.sub,_OP.mul
   def _fft(a,tw):
    b=[a[i]for i in br]
    for ms,hm,ws in tw:
     if hm==1:
      for k in range(0,N,2):u,v=b[k],b[k+1];b[k]=u+v;b[k+1]=u-v
     elif hm==2:
      w1=ws[1]
      for k in range(0,N,4):u0,v0=b[k],b[k+2];u1,v1=b[k+1],b[k+3]*w1;b[k]=u0+v0;b[k+2]=u0-v0;b[k+1]=u1+v1;b[k+3]=u1-v1
     else:
      for k in range(0,N,ms):
       u=b[k:k+hm];v=list(map(_mul,b[k+hm:k+ms],ws));b[k:k+hm]=map(_add,u,v);b[k+hm:k+ms]=map(_sub,u,v)
    return b
   K_re=[[0.0]*L for _ in range(half+1)];K_im=[[0.0]*L for _ in range(half+1)];mN=N-1
   for i in range(0,len(wks),2):
    w0=wks[i];arr=[0j]*N
    for dk,wa in by_w[w0]:arr[dk&mN]+=wa
    w1=wks[i+1]if i+1<len(wks)else -1
    if w1>=0:
     for dk,wa in by_w[w1]:arr[dk&mN]+=complex(0.0,wa)
    fk=_fft(arr,tw_f);idx0=c-w0
    if w1>=0:
     idx1=c-w1
     for mi in range(half+1):zp=fk[mi];zm=fk[(N-mi)&mN].conjugate();f0=0.5*(zp+zm);f1=-0.5j*(zp-zm);K_re[mi][idx0]=f0.real;K_im[mi][idx0]=f0.imag;K_re[mi][idx1]=f1.real;K_im[mi][idx1]=f1.imag
    else:
     for mi in range(half+1):K_re[mi][idx0]=fk[mi].real;K_im[mi][idx0]=fk[mi].imag
   pad=[0.0]*c;invs=[0.0]+[1.0/wv for wv in range(1,W+1)];C_re=[None]*(half+1);C_im=[None]*(half+1)
   for mi in range(half+1):
    kr=K_re[mi];ki=K_im[mi];cr=pad+[c0]+[0.0]*W;ci=pad+[0.0]*(W+1)
    if mi==0 or mi==half:
     for wv in range(d,W+1):cr[wv+c]=sp(kr,cr[wv:wv+L])*invs[wv]
    else:
     for wv in range(d,W+1):sr=cr[wv:wv+L];si=ci[wv:wv+L];iv=invs[wv];cr[wv+c]=(sp(kr,sr)-sp(ki,si))*iv;ci[wv+c]=(sp(kr,si)+sp(ki,sr))*iv
    C_re[mi]=cr[c:];C_im[mi]=ci[c:]
   invN=1.0/N
   for wv in range(d,W+1,2):
    a=[0j]*N
    if wv+1<=W:
     w2=wv+1;a[0]=complex(C_re[0][wv],C_re[0][w2]);a[half]=complex(C_re[half][wv],C_re[half][w2])
     for mi in range(1,half):r1=C_re[mi][wv];i1=C_im[mi][wv];r2=C_re[mi][w2];i2=C_im[mi][w2];a[mi]=complex(r1-i2,i1+r2);a[N-mi]=complex(r1+i2,r2-i1)
     b=_fft(a,tw_i);row1=C[wv];row2=C[w2]
     for j in range(D+1):z=b[j];row1[D+j]=z.real*invN;row2[D+j]=z.imag*invN
     for j in range(1,D+1):z=b[N-j];row1[D-j]=z.real*invN;row2[D-j]=z.imag*invN
    else:
     a[0]=complex(C_re[0][wv],0.0);a[half]=complex(C_re[half][wv],0.0)
     for mi in range(1,half):z=complex(C_re[mi][wv],C_im[mi][wv]);a[mi]=z;a[N-mi]=z.conjugate()
     b=_fft(a,tw_i);row1=C[wv]
     for j in range(D+1):row1[D+j]=b[j].real*invN
     for j in range(1,D+1):row1[D-j]=b[N-j].real*invN
   for wv in range(1,W+1):
    rw=C[wv];mx=max(abs(x)for x in rw);thr=mx*1e-14
    for j in range(span):
     if abs(rw[j])<=thr:rw[j]=0.0
  sv=self.co("sieve_sf"if sf else "sieve_geo");mg=[0.0]*(ln+1)
  for wv in range(W+1):
   rw=C[wv];base=wv*qi-D
   for j in range(span):
    v=rw[j]
    if v:
     n=base+j
     if 0<=n<=ln:mg[n]+=v
  assert max(abs(mg[n]-sv[n])for n in range(ln+1))<1e-9
  if sf:self._C_sf=C
  else:self._C_geo=C
  return C
 def _spass_rev(self,T_u8,sf):
  t=max(0,int(T_u8));key=("sp",t,sf);v=self._qc.get(key)
  if v is not None:return v
  C=self._get_C(sf);ln=self.length;qi=self.q_i;D=self._dmax;W=len(C);arr=[0.0]*(ln+1);s_lo=ln+1;s_hi=-1
  for wv in range(W-1,-1,-1):
   row=C[wv];base=wv*qi-D;j0=0 if base>=0 else -base;j1=2*D if base+2*D<=ln else ln-base
   for j in range(j0,j1+1):
    rv=row[j]
    if rv!=0.0:
     idx=base+j;arr[idx]+=rv
     if idx<s_lo:s_lo=idx
     if idx>s_hi:s_hi=idx
   self._qc[("sp",wv,sf)]=(arr[::-1],s_lo,s_hi)
  if t>=W:self._qc[key]=([0.0]*(ln+1),ln+1,-1)
  return self._qc[key]
 def _m_conv(self,lim_b,win,sf):
  mk=(lim_b,win,sf);c=self._c;m=c.get(mk)
  if m is None:D=self.length if self.length<2048 else 2048;self.two(D,D,lim_b,win,sf);m=c[mk]
  bk=("mb",lim_b,win,sf);b=self._qc.get(bk)
  if b is None:ml=len(m)-1;m_lo=next((i for i,x in enumerate(m)if x!=0.0),ml+1);m_hi=ml-next((i for i,x in enumerate(reversed(m))if x!=0.0),ml+1);b=(m,m_lo,m_hi);self._qc[bk]=b
  return b
 def at_u8(self,nb,T_u8,sb=None):
  st=self.step;n=round(nb/st)
  if n<0 or n>self.length:return 0.0
  jmin=int(T_u8)*self.q_i-self._dmax
  if jmin<0:jmin=0
  a=n-jmin
  if a<0:return 0.0
  rb=(math.floor(math.ceil(nb)/self._lmin)+1)*0.0625;D=self.length if self.length<2048 else 2048;b=9**9 if sb is None else math.floor((sb-rb-0.125)/st)
  if b<0:return 0.0
  lim=n if n<D else D
  if a<lim:lim=a
  c=D if b>=lim else b;ck=("atu8",n,T_u8,c);v=self._qc.get(ck)
  if v is not None:return v
  m,m_lo,m_hi=self._m_conv(c,None,True);sv_r,s_lo,s_hi=self._spass_rev(T_u8,True);off=self.length-n;lo_k=m_lo if m_lo>n-s_hi else n-s_hi;hi_k=lim if lim<m_hi else m_hi
  if n-s_lo<hi_k:hi_k=n-s_lo
  if lo_k>hi_k:v=0.0
  else:r=self.sel_norm*_SUMPROD(m[lo_k:hi_k+1],sv_r[off+lo_k:off+hi_k+1])/self.denominator[n];v=0.0 if r<0.0 else (1.0 if r>1.0 else r)
  self._qc[ck]=v;return v
 def survivor_upper_u8(self,nb,T_u8,sb=None,lb=None,kmax=4):
  st=self.step;n=round(nb/st)
  if n<0 or n>self.length:return 0.0
  jmin=int(T_u8)*self.q_i-self._dmax
  if jmin<0:jmin=0
  b=n-jmin
  if b<0:return 0.0
  D=self.length if self.length<2048 else 2048;lim=n if n<D else D
  if b<lim:lim=b
  if sb is None:a=D;win=None
  else:
   a=math.floor((sb+0.25)/st)
   if a<0:return 0.0
   a=a if a<D else D;win=(kmax,lb,(self.cap(nb)+2)/16.0+0.25)
  ck=("su8",n,T_u8,a,win);v=self._qc.get(ck)
  if v is not None:return v
  m,m_lo,m_hi=self._m_conv(a,win,False);sv_r,s_lo,s_hi=self._spass_rev(T_u8,False);off=self.length-n;lo_k=m_lo if m_lo>n-s_hi else n-s_hi;hi_k=lim if lim<m_hi else m_hi
  if n-s_lo<hi_k:hi_k=n-s_lo
  if lo_k>hi_k:v=0.0
  else:r=_SUMPROD(m[lo_k:hi_k+1],sv_r[off+lo_k:off+hi_k+1])/self.denominator[n];v=0.0 if r<0.0 else (1.0 if r>1.0 else r)
  self._qc[ck]=v;return v
@functools.lru_cache(None)
def ecm_instr(fbits,nbits,success=0.999999,lo_r=48.0):import q15_ecm16 as _EC;return _EC.ladder_instr(lo_r,float(fbits),int(math.ceil(nbits)),success=success,step=12.0,b_min=96,l_min=2)
def ecm_mean_var(fbits,nbits,success=0.999999,lo_r=48.0):import q15_ecm16 as _EC;cost=_EC.ladder_instr(lo_r,float(fbits),int(math.ceil(nbits)),success=success,step=12.0,b_min=96,l_min=2);return(cost,0.0)
NTT4_PRIMES=(269*(1<<53)+1,276*(1<<53)+1,305*(1<<53)+1,309*(1<<53)+1,);NTT4_PROD=NTT4_PRIMES[0]*NTT4_PRIMES[1]*NTT4_PRIMES[2]*NTT4_PRIMES[3];NTT3_PRIMES=(2709*(1<<49)+1,2679*(1<<49)+1,2655*(1<<49)+1);NTT3_PROD=NTT3_PRIMES[0]*NTT3_PRIMES[1]*NTT3_PRIMES[2]
@functools.lru_cache(None)
def ntt3_F(M_prod):
 m=math.ceil(max(M_prod,1.0))
 if m<=1:return 12.0
 sb=(2.0*m*m+4.0*m)if m<=256 else 1e30
 if m>(1<<49):return 3.0*ntt3_F(math.ceil(m/2.0))+20.0*m
 k=max(2,(m-1).bit_length());n2=float(1<<k);c2=27.50*n2*k+(16.0*n2 if(k&1)else 0.0)+144.0*n2+(96.0*n2 if n2>(1<<26)else 0.0);n3=3.0*float(1<<(k-2))
 if n3>=m and k>=3:c3=27.50*n3*(k-2)+(16.0*n3 if((k-2)&1)else 0.0)+230.0*n3+(96.0*n3 if n3>(1<<26)else 0.0);c2=min(c2,c3)
 return min(sb,c2)
def ntt3_mtot_1d(M_prod):m=math.ceil(max(M_prod,1.0));k=max(2,(m-1).bit_length());return(3*(1<<(k-2)))if(k>=3 and 3*(1<<(k-2))>=m)else (1<<k)
@functools.lru_cache(None)
def ntt3_F_rt_cached(M_prod):
 m=math.ceil(max(M_prod,1.0))
 if m<=1:return 24.0
 sb=2.0*(2.0*m*m+4.0*m)if m<=256 else 1e30;assert m<=(1<<49);k=max(2,(m-1).bit_length());n2=float(1<<k);c2=27.90*n2*k+(20.0*n2 if(k&1)else 0.0)+228.0*n2+(96.0*n2 if n2>(1<<26)else 0.0);n3=3.0*float(1<<(k-2))
 if n3>=m and k>=3:c3=27.90*n3*(k-2)+(20.0*n3 if((k-2)&1)else 0.0)+318.0*n3+(96.0*n3 if n3>(1<<26)else 0.0);c2=min(c2,c3)
 return min(sb,c2)
@functools.lru_cache(None)
def micro_tree_ntt3(kg,leaf):
 if kg<=1:return 0.0
 G_m=math.ceil(math.log2(kg))+4
 def _rec(m):
  if m<=1:return 0.0
  h=m//2;r=m-h;np=m*leaf;pt=ntt3_F(np)+4.0*np;rt=min(ntt3_F_rt_cached(np+G_m+2)+max(0.0,ntt3_F(np+G_m+2)-ntt3_F(np)),2.0*ntt3_F(np+G_m+2))+4.0*(np+2*G_m);return pt+rt+_rec(h)+_rec(r)
 return _rec(kg)
def pbits_split(hi,cap=0.08):return 1.000028*(2.0**(0.5*hi))/LN2+cap*1.000028*(2.0**hi)/LN2
@functools.lru_cache(maxsize=256)
def _gbatch_ntt3_base(pbits,leaf):
 SP=math.ceil(pbits/64.0);best=1e30;nf=ntt3_F;nrc=ntt3_F_rt_cached;mt=micro_tree_ntt3
 for kg in range(1,33):
  sl=kg*leaf;L=max(1,math.ceil(math.log2((SP+1)/sl)));G=L+4;PT=RT=0.0;nj1=sl
  for j in range(1,L+1):
   nj=nj1<<1;w=1<<(L-j);pt_r=nj;rt_r=nj+G+2;fp=nf(pt_r);PT+=w*(fp+4.0*nj1)
   if rt_r<=(1<<49):
    fr=nf(rt_r);cr=min(nrc(rt_r)+(fr-fp if fr>fp else 0.0),(5.0/3.0)*nf(nj+G))
   else:cr=(5.0/3.0)*nf(nj+G)
   RT+=w*(cr+4.0*(nj1+G));nj1=nj
  nL=sl<<L;c=(PT+RT+3.0*nf(2*((SP if SP>nL else nL)+G)))/(kg*(1<<L))+mt(kg,leaf)/kg
  if c<best:best=c
 return best
def gbatch_ntt3(pbits,leaf=9,c_leaf=32768.0):return _gbatch_ntt3_base(pbits,leaf)+c_leaf
def fft_F(N):
 if N<=1:return 1200.0
 Ni=math.ceil(N)
 if 2*Ni<=(1<<53):k=max(2,(2*Ni-1).bit_length());M=1<<k;assert M<=(1<<53)and Ni*(1<<128)<NTT4_PROD;return 168.0*M*k+220.0*M+1200.0+(504.0*M if Ni>(1<<26)else 0.0)
 ktot=(Ni-1).bit_length();k1=ktot//2;K1=1<<k1;K2=(Ni+K1-1)//K1;k1m=k1+1;k2m=max(2,(2*K2-1).bit_length());N1=1<<k1m;M2=1<<k2m;assert N1<=(1<<53)and M2<=(1<<53)and(K1*K2)*(1<<128)<NTT4_PROD;Mtot=float(N1*M2);return 168.0*Mtot*(k1m+k2m)+1100.0*Mtot+1200.0
def mr_instr(nbits):L=max(5,math.ceil(nbits/64.0));return 100.0*2.0*nbits*MONT5*((L/5.0)**2)
def _tr15_cm(d):g=math.gcd(15,d%15);return 8 if g==15 else (-4 if g==5 else (-2 if g==3 else 1))
_G8_CM=tuple(tuple(_tr15_cm(i-j)for j in range(8))for i in range(8))
def _cm_ip16(a,b):
 s=0
 for i in range(8):
  gi=_G8_CM[i];ai,ai8=a[i],a[i+8];t1=t2=0
  for j in range(8):gij=gi[j];t1+=gij*b[j];t2+=gij*b[j+8]
  s+=ai*t1+ai8*t2
 return s
def _dw_int(B_in,dn,dd,ip_fn=None):
 B=[list(r)for r in B_in];n=len(B);sp=_SUMPROD if ip_fn is None else ip_fn;d=[1]*(n+1);lam=[[0]*n for _ in range(n)]
 for i in range(n):
  Bi=B[i];li=lam[i]
  for j in range(i+1):
   u=sp(Bi,B[j]);lj=lam[j]
   for kk in range(j):u=(d[kk+1]*u-li[kk]*lj[kk])//d[kk]
   if j<i:li[j]=u
   else:d[i+1]=u
 k=1
 while k<n:
  lk=lam[k];bk=B[k]
  for l in range(k-1,-1,-1):
   v=lk[l];dl1=d[l+1];v2=v+v
   if v2>dl1 or v2<-dl1:
    q=(v2+dl1)//(dl1+dl1);bl=B[l]
    if q==1:
     for t in range(n):bk[t]-=bl[t]
     ll=lam[l]
     for j in range(l):lk[j]-=ll[j]
    elif q==-1:
     for t in range(n):bk[t]+=bl[t]
     ll=lam[l]
     for j in range(l):lk[j]+=ll[j]
    else:
     for t in range(n):bk[t]-=q*bl[t]
     ll=lam[l]
     for j in range(l):lk[j]-=q*ll[j]
    lk[l]=v-q*dl1
  lkk1=lk[k-1];dk=d[k];dkm1=d[k-1];dk1=d[k+1];b=dkm1*dk1+lkk1*lkk1
  if dd*b<dn*dk*dk:
   B[k],B[k-1]=B[k-1],bk;lk1=lam[k-1]
   for j in range(k-1):lk[j],lk1[j]=lk1[j],lk[j]
   a=b//dk
   for i in range(k+1,n):li=lam[i];t=li[k];t0=li[k-1];nv=(dk1*t0-lkk1*t)//dk;li[k]=nv;li[k-1]=(a*t+lkk1*nv)//dk1
   d[k]=a;k=k-1 if k>1 else 1
  else:k+=1
 return B,d,lam
def lll_16d_int(B_in,delta_num=99,delta_den=100,use_cm=False):B1,_,_=_dw_int(B_in,11,40);return _dw_int(B1,delta_num,delta_den,_cm_ip16 if use_cm else None)
def srt_toy_check():
 import random;rng=random.Random(2026);h=[];n=3
 while len(h)<400:
  if all(n%d!=0 for d in range(2,math.isqrt(n)+1)):h.append(n)
  n+=2
 P=1
 for pr in h:P*=pr
 c=[rng.randrange(1<<40,1<<48)|1 for _ in range(128)];e=[c]
 while len(e[-1])>1:cur=e[-1];e.append([cur[i]*cur[i+1]for i in range(0,len(cur),2)])
 L=len(e)-1;G=L+2;o=e[-1][0];t=64*((o.bit_length()+63)//64+G);Y=[(P<<t)//o]
 for lv in range(L-1,-1,-1):
  nxt=[]
  for idx,zc in enumerate(e[lv]):zs=e[lv][idx^1];yv=Y[idx>>1];bv=64*((e[lv+1][idx>>1].bit_length()+63)//64+G);bc=64*((zc.bit_length()+63)//64+G);yc=((yv*zs)&((1<<bv)-1))>>(bv-bc);nxt.append(yc)
  Y=nxt
 mis=0
 for z,y in zip(c,Y):
  bc=64*((z.bit_length()+63)//64+G);r=(z*y+(1<<bc)-1)>>bc
  if r==z:r=0
  if r!=P%z:mis+=1
 def _to_l(v,m):return[(v>>(64*i))&((1<<64)-1)for i in range(m)]
 def _cyc_midprod(y_int,z_int,nb_v,nb_c,sh_l):
  M=ntt3_mtot_1d(nb_v+2);M64=(1<<64)-1;yl=_to_l(y_int,M);zl=_to_l(z_int,M);cc=[0]*M
  for i,a in enumerate(yl):
   if a:
    for j,b in enumerate(zl):
     if b:cc[(i+j)%M]+=a*b
  st=max(0,sh_l-3);cy=0;out=0
  for k in range(st,nb_v):
   s=cc[k]+cy;w=s&M64;cy=s>>64
   if k>=sh_l:out|=w<<(64*(k-sh_l))
  return out&((1<<(64*nb_c))-1)
 kg=4;g=[c[4*i]*c[4*i+1]*c[4*i+2]*c[4*i+3]for i in range(32)];slev=[g]
 while len(slev[-1])>1:cur=slev[-1];slev.append([cur[i]*cur[i+1]for i in range(0,len(cur),2)])
 Ls=len(slev)-1;Gs=Ls+4;Zr=slev[-1][0];br=64*((Zr.bit_length()+63)//64+Gs);Ys=[(P<<br)//Zr];f=0
 for lv in range(Ls-1,-1,-1):
  nxt=[]
  for idx,zc in enumerate(slev[lv]):zs=slev[lv][idx^1];yv=Ys[idx>>1];nv=(slev[lv+1][idx>>1].bit_length()+63)//64+Gs;nc=(zc.bit_length()+63)//64+Gs;q=((yv*zs)&((1<<(64*nv))-1))>>(64*(nv-nc));p=_cyc_midprod(yv,zs,nv,nc,nv-nc);f=max(f,abs(p-q));nxt.append(p)
  Ys=nxt
 l=0
 for si,(z_sl,y_sl)in enumerate(zip(g,Ys)):
  bsl=64*((z_sl.bit_length()+63)//64+Gs);r_sl=(z_sl*y_sl+(1<<bsl)-1)>>bsl
  if r_sl==z_sl:r_sl=0
  for j in range(4):
   if r_sl%c[4*si+j]!=P%c[4*si+j]:l+=1
 assert mis==0 and l==0 and f==0;return dict(n_leaves=len(c),mismatches=mis,superleaf_kg=kg,superleaf_mismatches=l,max_midprod_diff=f)
SMALL_150=((16,2),(31,12),(61,36),(81,4),(121,12),(151,24),(181,24),(211,24),(241,12))
def verify_kernels_symbolic(kernels_text,coll,la,r_bls,lll_node_cap,lll_boot_cap,desc_p=None,sga_mean=None,lb_live=156.13):
 import re,random,struct;R={"ldp","stp","ld64b","st64b","ldr","str","ldrb","strb","ldrh","strh","staddb","stadd","ldur","stur","add","adds","adc","adcs","sub","subs","sbc","sbcs","mul","umulh","smulh","madd","msub","and","orr","eor","bic","lsl","lsr","asr","bfi","ubfiz","ubfx","cmp","cmn","tst","csel","cset","csinc","mov","b","b.ne","b.eq","b.lo","b.ls","b.hi","b.hs","b.gt","b.ge","b.lt","b.le","clz","udiv","cbz","cbnz","tbz","tbnz","ret","dmb"};forb=re.compile(r"\b(v[0-9]+|q[0-9]+|d[0-9]+|z[0-9]+|[xw]18|dc|ldadd\w*|swp\w*|cas\w*|st64bv\w*|bl|blr)\b");a4=re.findall(r"```asm\n(.*?)```",kernels_text,flags=re.S);parsed={};ab=set();B=set()
 for blk in a4:
  aE=[l.strip()for l in blk.splitlines()if l.strip()];m=re.match(r"^;\s*kernel:\s*(\S+)\s+items=(\d+)\s+charged=([0-9.]+)\s+key=(\S+)$",aE[0]);assert m;name,aV,an,key=m.group(1),int(m.group(2)),float(m.group(3)),m.group(4)
  for _l in aE[1:]:
   if _l.endswith(":"):ab.add(_l[:-1])
  insns=[l for l in aE[1:]if not l.startswith(";")and not l.endswith(":")]
  for ins in insns:
   assert not forb.search(ins.lower());ps=ins.replace(","," ").split();op=ps[0].lower();assert op in R
   if op in("b","b.ne","b.eq","b.lo","b.ls","b.hi","b.hs","b.gt","b.ge","b.lt","b.le"):B.add(ps[1])
   elif op in("cbz","cbnz"):B.add(ps[2])
   elif op in("tbz","tbnz"):B.add(ps[3])
   if op in("ldp","stp"):mb=re.search(r"\[([^\]]+)\]",ins);assert mb and re.match(r"^\s*(?:x\w+|sp)(\s*,\s*#-?\d+)?\s*$",mb.group(1))
   if op=="staddb":assert re.match(r"^staddb\s+w\w+\s*,\s*\[x\w+\]$",ins.lower())
   if op=="stadd":assert re.match(r"^stadd\s+x\w+\s*,\s*\[x\w+\]$",ins.lower())
   if op in("ld64b","st64b"):m64=re.match(r"^(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[(x\w+)\]$",ins.lower());assert m64;_t64=int(m64.group(1));assert _t64%2==0 and 0<=_t64<=22
  ir=len(insns)/aV;assert ir<=an+1e-12;parsed[name]=dict(raw_opcodes=len(insns),items=aV,ir=ir,charged=an,insns=insns)
 u=B-ab;assert not u
 import base64 as _b64,json as _js,lzma as _lz;_KERN_REG_MAPS=_js.loads(_lz.decompress(_b64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1L-F5nTX1h>Av(b|iH2CrDiw9Gt+3eKR6)0->CucGu5Ju$3&_ud-6Sd;H~dLF9k4#t^8?VI@4T!@7D?_60ijOJDeroTa}rj+^>m0vhSe%E5}Ny<$3^$lqO{SlErN5!F5DTgq2vQjnE!LO^In4u4@f4b>}X`*-kQpJ}nRS<|BSf%!-e;I<-7{_G>_Uq&!eR65Grz^Y>3&LrmJ0W()$2@BYsa2%DNw%u>7mnvLQp;r<GFs6{v$qvcLR<@4IA+;=EhB-Xy=mApwfQlJknL-W>?^!~eG%JQn@CYc%=>4dsmLWdKcl@t<#`K0gEb>HY6ODFQNb7wTLOX$%-=_Z6m1#aHpje8;n!?~J1WlPHo8m#gR!5i?8D`!!iw-U+qF_BjV>%p&7zvN;1QgI$FzbK(yH-W~gl*=)1u556pmQk3VSHn}NIOtjvPVe&if2Hdv-YX;1;~W_=2hrvle?qXf<b~YX<}Ud+5!SMSEA$*X`duk?D{~Rr+3>JbdU<6=zkqs0HjAMr{mc5L&5P2%ay(%FW47DfhW|AX1T<uEd@e>ny6BYJP6JPjm9Uf7wpt;<aeR;o0Ozk1!YDOykv+{Ftk!EpVfq0sCEJ6N=T8D*Bjy<DdBXvX%6H6H~OYGcysM%m23x3;!eQ`$~>1zzvD94z!pH`DrEqvwdUswM?PStF?T-(h6pq<vgE36t=YQL_1>};7gD5R#<3d7J}vEY{5BL&g6f5NMK`PPktr=MAL1Q02`pB{V}rZxlY(QIwmv_XE)F;Ki-N$)Va=>EZuCY7ik%fO{&#w6IRd2#i|>p`_3Gj{{buwDNdv`fZ+paUs+^5`{RAIa$M29oGIAtD%`<qGp~V)|*)g~5Bq!<`@pbM6Ba{Cx`CEP?1R_!r5pOsRc-1Q7ZaIVuzsthf<9=EczMZ~~Rc>J8D1EidC`x&r1@P?6J7CZ)h=~eW|K|_l!f~p)A&!HRQLcrPVM4gbW<tkGE5&<iz=ib>tzhpC)yUvO^um154<Sx#9QnKuM6r3z_D+<<==UGwrcWA&Tzb_*?cd(*avhe!ik^(S<9F}d4F!9wL`xLlaB+_#(jRQiXN7D-QKd>=&nIH@<stv7tS|^SJ1BGp0Xd|0-|MG=4aY73xlqd6tDD%dkG({s$9@K+Yyujewm+KoGK-A+9XK$l=nPBnQJT5x1ONapmt-e#*mywW+s5y{=L?GPl!uuZI16(s*>c}bS9A}!%@H%SZCNOKI8fy<*N@Ycr%vz+)s9zeu)jQ`?gl=Nmpg-vjHGs8aC}I5db?VQ85?zg>m`K#as~8RVNzs>M06b<qN?1oLoLTkbf)i_DhtX000000k5tw-!bZSX00FHCnj!!IVh)qPvBYQl0ssI200dcD")).decode())
 for _kn,_kd in parsed.items():
  _kmap=_KERN_REG_MAPS.get(_kn,{});F={f"r{m0}"for _ins in _kd["insns"]for m0 in re.findall(r"\b[xw](\d+)\b",_ins.lower())};aq={m0 for _ins in _kd["insns"]for m0 in re.findall(r"\b([xw]_[a-z0-9_]+)\b",_ins.lower())}
  for _sk in aq:assert _sk in _kmap
  f=[_kmap[_sk]for _sk in aq];assert len(f)==len(set(f));assert set(f).isdisjoint(F);assert len(F|set(f))<=28 and"r18"not in(F|set(f))and"r29"not in(F|set(f))
  for _ins in _kd["insns"]:
   _m64=re.match(r"^(?:ld64b|st64b)\s+x(\d+)\s*,\s*\[(x\w+)\]$",_ins.lower())
   if _m64:_t64=int(_m64.group(1));_bn=_m64.group(2);_br=_kmap.get(_bn,"r"+_bn[1:]if _bn[1:].isdigit()else _bn);assert _br not in{f"r{_t64+j}"for j in range(8)}
 def _pw(kname,insns=None):
  _kmap=_KERN_REG_MAPS.get(kname,{})
  if insns is None:insns=parsed[kname]["insns"]
  ws=set()
  def _norm_r(tok):
   t=tok.lower()
   if t in("xzr","wzr"):return None
   if re.match(r"^[wx]\d+$",t):return"r"+t[1:]
   if t in _kmap:return _kmap[t]
   if re.match(r"^[wx]_\w+$",t)or t=="sp":return t
   return None
  for ins in insns:
   wb=re.search(r"\[([xw]\w+|sp)(?:,\s*#-?\d+)?\](?:\s*,\s*#-?\d+|!)",ins.lower())
   if wb:
    nr=_norm_r(wb.group(1))
    if nr:ws.add(nr)
   ps=ins.replace(","," ").split();op=ps[0].lower()
   if op in("cmp","cmn","tst","b","b.ne","b.eq","b.lo","b.ls","b.hi","b.hs","b.gt","b.ge","b.lt","b.le","cbz","cbnz","tbz","tbnz","ret","str","strb","strh","staddb","stadd","st64b","stur","stp"):continue
   if op=="ld64b":
    _t64=int(ps[1][1:])
    for _j in range(8):ws.add(f"r{_t64+_j}")
    continue
   for r in[ps[1]]+(ps[2:3]if op=="ldp"else []):
    nr=_norm_r(r)
    if nr:ws.add(nr)
  return ws
 assert _pw("rev_b2_row_k0_step4").isdisjoint({"r19","r20","r21","r22","r23"});assert _pw("rev_b2_flush_x10").isdisjoint({"r13"})and _pw("rev_b2_flush_w8_x10").isdisjoint({"r13"})and _pw("rev_b2_flush_x11").isdisjoint({"r13"});af=_pw("rev_b2_rx_drain_pre128")|_pw("rev_b2_rx_drain_u128")|_pw("rev_b2_rx_drain_bin64");aL={"r1","r2","r3","r8","r10","r11","r12","r13","r19","r20","r21","r22","r23","r24","r25","r26","r27","r28"};assert(af-{"r1","r2","r3"}).isdisjoint(aL)and"stp x1, x2, [sp, #-32]!"in parsed["rev_b2_rx_drain_pre128"]["insns"]and"str x3, [sp, #16]"in parsed["rev_b2_rx_drain_pre128"]["insns"]and"ldp x1, x2, [sp], #32"in parsed["rev_b2_rx_drain_bin64"]["insns"]and"ldr x3, [sp, #16]"in parsed["rev_b2_rx_drain_bin64"]["insns"];ar=_pw("rev_b2_emit_id_u4")|_pw("rev_b2_emit_id_bin21")|_pw("rev_b2_emit_c123_u4")|_pw("rev_b2_emit_c123_bin21");S={"r11","r19","r21","r22","r23","r25","r26","r28"};assert((af-{"r1","r2","r3"})|ar).isdisjoint(S);assert"lsr x1, x_t0, #58"in parsed["rev_b2_w8_prefix_pure"]["insns"]
 assert parsed["rev_b2_rx_drain_pre128"]["raw_opcodes"]==4 and parsed["rev_b2_rx_drain_u128"]["raw_opcodes"]==162 and parsed["rev_b2_rx_drain_bin64"]["raw_opcodes"]==34;assert parsed["rev_b2_rx_drain_u128"]["ir"]+(4.0+27.0+47.0)/16384.0<=1.281;assert parsed["rev_b2_row_k0_step4"]["raw_opcodes"]==33 and parsed["rev_b2_row_k0_step4"]["items"]==4 and(parsed["rev_b2_row_k0_step4"]["ir"]+64.0/lb_live)<=float(coll["c_b2_row_k0"]);assert parsed["rev_w1_probe_fast"]["raw_opcodes"]==12 and parsed["rev_b2_w1_wrap"]["raw_opcodes"]==11 and(12.0+5.0+2.0)<=coll["c_tile_hdr_w1"];assert"lsr x21, x7, #9"in parsed["rev_b2_w1_wrap"]["insns"]and"cbz x21, .Lw1_tail_slab"in parsed["rev_b2_w1_wrap"]["insns"];assert"cmp x_oc, x_oe"in parsed["rev_b2_w1_tail_slab"]["insns"]and"b.hs .Lw1_done"in parsed["rev_b2_w1_tail_slab"]["insns"];assert parsed["rev_b2_w1_slab_hdr"]["raw_opcodes"]==12 and(parsed["rev_b2_w1_slab_hdr"]["ir"]+8.44)<=coll["c_sb_hdr_u4"]and(parsed["rev_b2_w1_slab_hdr"]["ir"]+28.35)<=float(coll["c_sb_hdr_rot"])
 assert parsed["rev_w8_probe_fast"]["raw_opcodes"]==13 and parsed["rev_b2_w8_wrap"]["raw_opcodes"]==6 and(13.0+6.0)<=coll["c_tile_hdr_w8"];assert"lsr x21, x7, #6"in parsed["rev_b2_w8_wrap"]["insns"]and"cbz x21, .Lw8_tail_slab"in parsed["rev_b2_w8_wrap"]["insns"];assert"cmp x_off, x_oe"in parsed["rev_b2_w8_tail_slab"]["insns"]and"ldr x8, [x_oe]"in parsed["rev_b2_w8_tail_slab"]["insns"];assert parsed["rev_b2_w8_slab_hdr"]["raw_opcodes"]<=13 and(parsed["rev_b2_w8_slab_hdr"]["ir"]+4.25)<=coll["c_sb_hdr_u2"];assert"ldp x11, x10, [x_tx]"in parsed["rev_b2_w8_slab_hdr"]["insns"]and"stp x11, x10, [x_tx]"in parsed["rev_b2_w8_slab_hdr"]["insns"]and ar.isdisjoint({"r11"});assert"ldp x11, x10, [x_tx]"in parsed["rev_b2_w8_tail_slab"]["insns"]and"stp x11, x10, [x_tx]"in parsed["rev_b2_w8_tail_slab"]["insns"];assert"tbnz x10, #17, .Lw8_flush_x10"in parsed["rev_b2_w8_slab_hdr"]["insns"]and"b .Lw8_chk_x11"in parsed["rev_b2_flush_w8_x10"]["insns"];assert parsed["rev_b1_kt_step_shared"]["raw_opcodes"]==3 and parsed["rev_b1_bkt_hdr_cnt"]["raw_opcodes"]==8
 assert parsed["rev_b1_stream_pre128"]["raw_opcodes"]==2 and parsed["rev_b1_stream_u128"]["ir"]<=0.520 and parsed["rev_b1_stream_bin64"]["raw_opcodes"]==75;assert parsed["rev_b1a_apply_pre128"]["raw_opcodes"]==2 and parsed["rev_b1a_apply_f_u128"]["raw_opcodes"]==162 and parsed["rev_b1a_apply_f_bin64"]["raw_opcodes"]==168 and parsed["rev_b1a_apply_f_u128"]["insns"].count("ld64b x0, [x_p]")==16;assert parsed["rev_b1a_chunk_head"]["raw_opcodes"]==5 and parsed["rev_b1a_chunk_mid"]["raw_opcodes"]==3 and parsed["rev_b1a_chunk_mid"]["insns"][0]=="dmb ish"and parsed["rev_b1a_chunk_tail"]["raw_opcodes"]==2;assert(parsed["rev_b1a_apply_f_u128"]["ir"]+parsed["rev_b1_stream_u128"]["ir"])<=coll["c_hit_lo_m4_f"]and(parsed["rev_b1a_apply_f_u128"]["ir"]+parsed["rev_b1_stream_u128"]["ir"])<=coll["c_hit_lo_m4_g"];aH=(parsed["rev_b2_emit_id_u4"]["ir"]+3.0*parsed["rev_b2_emit_c123_u4"]["ir"])/4.0;ad=parsed["rev_b2_rx_drain_u128"]["ir"]+0.005;aB=aH+ad;a8=((parsed["rev_b2_emit_split_id_u1"]["ir"]-1.0)+3.0*(parsed["rev_b2_emit_split_c123_u1"]["ir"]-1.0))/4.0+ad;assert(0.875*aB+0.125*a8)<=coll["c_hit_hi_u2"];aC=(99.0/64.0)+parsed["rev_b2_rx_drain_u128"]["ir"]+99.0/16384.0;aK=(31.0/16.0+3.0*47.0/16.0)/4.0+parsed["rev_b2_rx_drain_u128"]["ir"]+47.0/16384.0
 assert aC<=float(coll["c_hit_hi_rot"])and aK<=float(coll["c_hit_hi_u4"]);import ls64_ntt_verifiers as _W2V;W=_W2V.verify_b2_ls64_emitters_live(kernels_text,coll);ag=_W2V.verify_cb_spare2_mac_live(kernels_text,r_bls);assert parsed["rev_b2_flush_x10"]["raw_opcodes"]==20 and"b .Lb2i_fl4_ret"in parsed["rev_b2_flush_x10"]["insns"]and"b .Lb2c_fl4_ret"in parsed["rev_b2_flush_x10"]["insns"]and"tbnz x10, #17, .Lb2i_fl64"in parsed["rev_b2_emit_id_ls64"]["insns"];assert parsed["rev_b2_flush_w8_x10"]["raw_opcodes"]==28 and parsed["rev_b2_flush_x11"]["raw_opcodes"]==28 and"b .Lspi_fl10_r"in parsed["rev_b2_flush_w8_x10"]["insns"]and"b .Lspi_fl11_r"in parsed["rev_b2_flush_x11"]["insns"];assert parsed["rev_b2_build_subchord_hdr"]["raw_opcodes"]==12 and parsed["rev_b2_build_fiber_hdr"]["raw_opcodes"]==8;assert"sub x3, x_p, x2"in parsed["rev_b2_build_subchord_hdr"]["insns"]and"sub x3, x_p, x2"in parsed["rev_b2_build_fiber_hdr"]["insns"];assert(parsed["rev_b2_build_hist_w1_stadd"]["ir"]+parsed["rev_b2_build_scatter_w1_u8"]["ir"])<=coll["c_list_a_w1"];assert(parsed["rev_b2_build_hist_u8_stadd"]["ir"]+parsed["rev_b2_build_scatter_r1_u8"]["ir"])<=coll["c_list_a_b2"]
 assert"orr x9, x_om, x0, lsl #58"in parsed["rev_b2_build_scatter_w1_u8"]["insns"]and"orr x9, x_om, x0, lsl #58"in parsed["rev_b2_build_scatter_r1_u8"]["insns"]and"bic x8, x0, #7"in parsed["rev_b2_build_scatter_r1_u8"]["insns"];assert(parsed["rev_build_prefix_u64_8x"]["ir"]+parsed["rev_b2_memset_ff_u64"]["ir"])<=coll["c_lbkt"]and parsed["rev_b2_memset_ff_u64"]["ir"]<=coll["c_memset_dir"];assert parsed["lehmer32_step"]["ir"]<=16.0 and parsed["ntt62_butterfly"]["ir"]*12.0<=120.0<168.0;import w8_verifiers as _W8V,ls64_ntt_verifiers as _LNV;a6=_W8V.verify_v06_kernels_extra(parsed,coll,la,r_bls,NTT3_PRIMES);az=_LNV.verify_ss_ntt3_live(kernels_text,NTT3_PRIMES);K=_LNV.verify_la_ls64_and_arith_live(kernels_text,r_bls);MASK=(1<<64)-1;br=(1<<55)-1;bt=1<<57;bs=MASK^bt;_oid=0x123456789abc
 _r58=tuple((r,r<<58)for r in range(64))
 for _m in range(4):
  _mo=(_m<<55)|_oid
  for _c in range(4):
   _mc=(_m+_c)&3;_c55=_c<<55
   for ak in range(64):
    _xt0=((ak<<58)|_c55)&MASK
    for _r,_rb in _r58:_s=(_rb|_mo)+_xt0;_out=_s&bs;assert(_s>MASK)==(_r+ak>=64)and(_out>>58)==((_r+ak)&63)and((_out>>57)&1)==0 and((_out>>55)&3)==_mc and(_out&br)==_oid
 _scg=parsed["rev_scan_g_u8_fused_512"];bn=parsed["rev_scan_g_cold_128"];_scf=parsed["rev_scan_f_u8_512"];a2=parsed["rev_scan_f_cold_512"];_spz=parsed["rev_pad_zero_u8_128"];assert parsed["rev_scan_zero_wrap"]["raw_opcodes"]==4 and _pw("rev_scan_zero_wrap").isdisjoint({f"r{i}"for i in range(20,28)})and _scg["items"]==512 and _scg["raw_opcodes"]==189 and _scg["insns"][-1]=="ret"and bn["raw_opcodes"]==138;assert _scf["items"]==512 and _scf["raw_opcodes"]==45 and _scf["insns"][-1]=="ret"and a2["raw_opcodes"]==33 and _spz["items"]==128 and _spz["raw_opcodes"]==7;assert"ld64b"in R and"st64b"in R and _scf["insns"][:2]==["ld64b x20, [x19]","add x19, x19, #64"]and a2["insns"][0]=="ldp x20, x21, [sp, #0]";assert all(_pw("rev_scan_g_u8_fused_512",_scg["insns"][1+q*23+14:1+q*23+23]).isdisjoint({f"r{i}"for i in range(8)})for q in range(8))and 4.0/(lb_live*float(1<<51))<1e-4;G=float(sga_mean)if sga_mean is not None else 5e-5;aI=min(1.0,64.0*G);ay=min(1.0,512.0*G);C=(coll["det"].get("gate_mode")=="cold_np_2d");P=aI*(30.0/64.0)+ay*(54.0/512.0)+(33.0*G if C else 0.0)
 ax=16.0 if(C and max(coll.get("p_g_shells",[coll["p_g"]]))<=float(coll["p_dir"])+1e-9)else 31.0;Z=(188.0/512.0)+(44.0/512.0)+(ax/lb_live)*(6.0/128.0)+1e-4+P;assert Z<=coll["c_scan_zero"];_qg=float(coll["det"]["b1_q_g"]);_qf=float(coll["det"]["b1_q_f"]);_pmg=float(coll.get("p_min_g",coll.get("p_min",33)));_pmf=float(coll.get("p_min_f",coll.get("p_min",33)));_rmax_g=max(round(b/_qg)/b for b in[_pmg+i/16.0 for i in range(int(round((72.0-_pmg)*16.0))+1)]);aR=max(round(b/_qf)/b for b in[_pmf+i/16.0 for i in range(int(round((72.0-_pmf)*16.0))+1)]);_tg_u8=tuple(coll["det"]["tg_u8"]);a7=int(coll["det"]["tf_u8"]);_bg_u8=tuple(128-t for t in _tg_u8)
 if coll["det"].get("tg_mode")=="per_col_bgmax_adaptive":
  _slg=float(coll["det"]["sl_g_tgt"]);bl=int(coll["det"]["tg_u8_min"]);bm=int(coll["det"]["tg_u8_max"])
  for _bm4 in range(520*4,744*4+1):_bm=_bm4*0.25;_tv=max(bl,min(bm,max(int(round((_bm-_slg)/_qg)),128+math.floor(_bm*_rmax_g)-248)));assert 1<=_tv<=127 and(128-_tv)+math.floor(_bm*_rmax_g)<=248<=255
 else:assert max(_bg_u8[c]+math.floor((690-12*c)*_rmax_g)for c in range(3))<=252<=255
 assert math.floor((720 if C else 630)*aR)<=240<=255
 for _c in range(3):
  _T=_tg_u8[_c];_b8=_bg_u8[_c]
  for _s1 in(0,20,60,100):
   for _s2 in(0,max(0,_T-_s1-1),max(0,_T-_s1),min(90,195-_s1)):
    _v=_b8+_s1+_s2
    if _v<=255:assert((_v&0x80)!=0)==(_s1+_s2>=_T)
 _adp=(coll["det"].get("tg_mode")=="per_col_bgmax_adaptive");import canary1_verifiers as _C1V;au=int(coll["det"].get("delta_jw",0));assert(not C)or au>0;assert _C1V.verify_cold_np_3chord_live(_tg_u8,au,_adp,C,a7);H=_C1V.verify_scan_asm_live(kernels_text);aD=_C1V.verify_b1a_ls64_live(kernels_text,float(coll["b1a_long_lk"]));assert _C1V.slab_map_disjoint();D=5*parsed["mont5_cios_round"]["raw_opcodes"]+parsed["mont5_cios_epilogue"]["raw_opcodes"];assert D<=MONT5 and"sub sp, sp, #80"in parsed["mont5_cios_epilogue"]["insns"]and"add sp, sp, #80"in parsed["mont5_cios_epilogue"]["insns"]and"stp x19, x20, [sp, #0]"in parsed["mont5_cios_epilogue"]["insns"]and"ldp x19, x20, [sp, #0]"in parsed["mont5_cios_epilogue"]["insns"];O=parsed["mont2_cios"]["raw_opcodes"];N=parsed["mont3_cios"]["raw_opcodes"];L=parsed["mont4_cios"]["raw_opcodes"];assert O<=48 and N<=108 and L<=192 and D<=300 and"csel x0, x10, x7, hs"in parsed["mont2_cios"]["insns"]and"csel x1, x11, x8, hs"in parsed["mont2_cios"]["insns"]and parsed["mont2_cios"]["insns"][-1]=="ret"
 assert parsed["unit_run_4vec4_z12"]["ir"]<=6.40 and parsed["unit_run_4vec4_neg_z12"]["ir"]<=6.40;assert parsed["unit_run_1vec4_z12"]["ir"]<=8.75 and parsed["unit_run_1vec4_neg_z12"]["ir"]<=8.75 and"add x7, x6, x7, lsr #4"in parsed["unit_run_1vec4_z12"]["insns"];assert parsed["gen_run1_1v_z12"]["ir"]<=22.0 and parsed["gen_run1_1v_neg_z12"]["ir"]<=22.0 and"add x8, x9, x8, lsr #4"in parsed["gen_run1_1v_z12"]["insns"]
 for _cj in(0,1,7,1023,(1<<54)-1):aS=_cj*512;assert(aS>>4)==_cj*32
 assert"x18"not in" ".join(parsed["unit_run_4vec4_z12"]["insns"])and"x18"not in" ".join(parsed["unit_run_4vec4_neg_z12"]["insns"]);assert parsed["gen_run1_2v_z12"]["ir"]<=19.00 and parsed["gen_run1_2v_neg_z12"]["ir"]<=19.00;assert"x18"not in" ".join(parsed["gen_run1_2v_z12"]["insns"])and"x18"not in" ".join(parsed["gen_run1_2v_neg_z12"]["insns"]);I=sum(parsed[k]["raw_opcodes"]for k in("row_fold6_a3_z12","row_fold6_a2_z12","row_fold6_a1_z12","row_fold6_a0_z12","row_fold6_store_z12"));assert parsed["row_fold6_a3_z12"]["raw_opcodes"]==19 and parsed["row_fold6_a2_z12"]["raw_opcodes"]==19 and parsed["row_fold6_a1_z12"]["raw_opcodes"]==19 and parsed["row_fold6_a0_z12"]["raw_opcodes"]==19 and parsed["row_fold6_store_z12"]["raw_opcodes"]==2 and I==78 and parsed["row_horner_u_mul_z12"]["raw_opcodes"]==17 and parsed["row_red5_mid_z12"]["raw_opcodes"]==30 and parsed["row_red5_pos_z12"]["raw_opcodes"]==40;aJ=I+2*parsed["row_red5_mid_z12"]["raw_opcodes"]+2*parsed["row_red5_pos_z12"]["raw_opcodes"]+3*parsed["row_horner_u_mul_z12"]["raw_opcodes"];assert aJ==269 and(aJ+117+42)<=la["c_row_chi"]and(aJ+153+47)<=float(la.get("c_row_chi_1vec",la["c_row_chi"]));from audit_algebra import U_BLS as _U_BLS_W1;U=_C1V.verify_w1_asm_live(kernels_text,r_bls,abs(_U_BLS_W1))
 for T in(1,2,100,1000,2800,4095,16384,32767):
  b16=(32768-T)&0x7FFF
  for x in(0,1,T-1,T,T+1,2800,32767,32768,65535):
   if 0<=x<=65535:assert(((((x&0x7FFF)+b16)|x)&0x8000)!=0)==(x>=T)
 rng=random.Random(20261120)
 for _ in range(32):
  pv=rng.randrange(1<<315,(1<<320)-1)|1;av=rng.randrange(pv);bv=rng.randrange(pv);p=[(pv>>(64*j))&MASK for j in range(5)];a=[(av>>(64*j))&MASK for j in range(5)];b=[(bv>>(64*j))&MASK for j in range(5)];n0=(-pow(p[0],-1,1<<64))&MASK;t=[0]*6
  for i in range(5):
   bi=b[i];c=0
   for j in range(5):s=t[j]+((a[j]*bi)&MASK)+c;t[j],c=s&MASK,s>>64
   s=t[5]+c;t[5],t6=s&MASK,s>>64;c=0
   for j in range(5):s=t[j+1]+((a[j]*bi)>>64)+c;t[j+1],c=s&MASK,s>>64
   t6=(t6+c)&MASK;mm=(t[0]*n0)&MASK;s=t[0]+((mm*p[0])&MASK);assert(s&MASK)==0;c=s>>64
   for j in range(1,5):s=t[j]+((mm*p[j])&MASK)+c;t[j-1],c=s&MASK,s>>64
   s=t[5]+c;t[4],c=s&MASK,s>>64;t[5]=(t6+c)&MASK;c=0
   for j in range(5):s=t[j]+((mm*p[j])>>64)+c;t[j],c=s&MASK,s>>64
   t[5]=(t[5]+c)&MASK
  val=sum(t[j]<<(64*j)for j in range(6))
  if val>=pv:val-=pv
  assert val==(av*bv*pow(1<<320,-1,pv))%pv
 for _pv2 in[(1<<128)-1,(1<<128)-159,(1<<127)+1,(1<<64)+1,3]+[rng.randrange(1<<65,1<<128)|1 for _ in range(64)]:
  _n0,_n1=_pv2&MASK,_pv2>>64;_ni=(-pow(_n0,-1,1<<64))&MASK
  for _av2,_bv2 in(((_pv2-1,_pv2-1),(0,0),(1,_pv2-1))if _pv2 in((1<<128)-1,3)else ((rng.randrange(_pv2),rng.randrange(_pv2)),)):_x0,_x1,_x2,_x3=_av2&MASK,_av2>>64,_bv2&MASK,_bv2>>64;_x7,_x8=(_x0*_x2)&MASK,(_x0*_x2)>>64;_x9,_x10=(_x1*_x2)&MASK,(_x1*_x2)>>64;_s=_x8+_x9;_x8,_c=_s&MASK,_s>>64;_x9=(_x10+_c)&MASK;_m=(_x7*_ni)&MASK;_s=_x7+((_m*_n0)&MASK);assert(_s&MASK)==0;_c=_s>>64;_s=_x8+((_m*_n1)&MASK)+_c;_x7,_c=_s&MASK,_s>>64;_s=_x9+_c;_x8,_x9=_s&MASK,_s>>64;_s=_x7+((_m*_n0)>>64);_x7,_c=_s&MASK,_s>>64;_s=_x8+((_m*_n1)>>64)+_c;_x8,_c=_s&MASK,_s>>64;_x9=(_x9+_c)&MASK;_s=_x7+((_x0*_x3)&MASK);_x7,_c=_s&MASK,_s>>64;_s=_x8+((_x1*_x3)&MASK)+_c;_x8,_c=_s&MASK,_s>>64;_s=_x9+_c;_x9,_x10=_s&MASK,_s>>64;_s=_x8+((_x0*_x3)>>64);_x8,_c=_s&MASK,_s>>64;_s=_x9+((_x1*_x3)>>64)+_c;_x9,_c=_s&MASK,_s>>64;_x10=(_x10+_c)&MASK;_m=(_x7*_ni)&MASK;_s=_x7+((_m*_n0)&MASK);assert(_s&MASK)==0;_c=_s>>64;_s=_x8+((_m*_n1)&MASK)+_c;_x7,_c=_s&MASK,_s>>64;_s=_x9+_c;_x8,_c=_s&MASK,_s>>64;_x9=(_x10+_c)&MASK;_s=_x7+((_m*_n0)>>64);_x7,_c=_s&MASK,_s>>64;_s=_x8+((_m*_n1)>>64)+_c;_x8,_c=_s&MASK,_s>>64;_x9=(_x9+_c)&MASK;_t0,_c=(_x7+(_n0^MASK)+1)&MASK,(_x7+(_n0^MASK)+1)>>64;_t1,_c=(_x8+(_n1^MASK)+_c)&MASK,(_x8+(_n1^MASK)+_c)>>64;_c=(_x9+MASK+_c)>>64;_r0,_r1=(_t0,_t1)if _c else (_x7,_x8);assert(_r0+(_r1<<64))==(_av2*_bv2*pow(1<<128,-1,_pv2))%_pv2
 mu_r=(1<<318)//r_bls;rl=[(r_bls>>(64*j))&MASK for j in range(4)]
 def _subc(aa,bb,ci):tt=aa+(bb^MASK)+ci;return tt&MASK,tt>>64
 ao=[0,1,-1,r_bls-1,-(r_bls-1),r_bls,-r_bls,3*(r_bls-1),-3*(r_bls-1),200*(r_bls-1),-200*(r_bls-1),51000*(r_bls-1),-51000*(r_bls-1),1000000*(r_bls-1),-1000000*(r_bls-1),(1<<59)*(r_bls-1),-(1<<59)*(r_bls-1)]
 for _ in range(30):ao.append(rng.randint(-(1<<315),(1<<315)))
 for Av in ao:
  x10,x11,x12,x13,x14=[(Av>>(64*j))&MASK for j in range(5)];x15=MASK if(x14>>63)else 0;x0,x1,x2,x3,x4=x10^x15,x11^x15,x12^x15,x13^x15,x14^x15;x0,c=_subc(x0,x15,1);x1,c=_subc(x1,x15,c);x2,c=_subc(x2,x15,c);x3,c=_subc(x3,x15,c);x4,_=_subc(x4,x15,c);x5=(((x4<<2)&MASK)|(x3>>62));x5=(x5*mu_r)>>64;p0,p1,p2,p3=[(x5*rl[j])&MASK for j in range(4)];h0,h1,h2,h3=[(x5*rl[j])>>64 for j in range(4)];s=p1+h0;p1,c=s&MASK,s>>64;s=p2+h1+c;p2,c=s&MASK,s>>64;s=p3+h2+c;p3,c=s&MASK,s>>64;h3=(h3+c)&MASK;x0,c=_subc(x0,p0,1);x1,c=_subc(x1,p1,c);x2,c=_subc(x2,p2,c);x3,c=_subc(x3,p3,c);x4,_=_subc(x4,h3,c);bh=x0+(x1<<64)+(x2<<128)+(x3<<192)+(x4<<256);assert 0<=bh<3*r_bls
  for _ in range(2):
   t0,c=_subc(x0,rl[0],1);t1,c=_subc(x1,rl[1],c);t2,c=_subc(x2,rl[2],c);t3,c=_subc(x3,rl[3],c);t4,c=_subc(x4,0,c)
   if c:x0,x1,x2,x3,x4=t0,t1,t2,t3,t4
  assert x4==0
  if(x0|x1|x2|x3)==0:x15=0
  if x15:x0,c=_subc(rl[0],x0,1);x1,c=_subc(rl[1],x1,c);x2,c=_subc(rl[2],x2,c);x3,_=_subc(rl[3],x3,c)
  assert(x0+(x1<<64)+(x2<<128)+(x3<<192))==Av%r_bls
 assert parsed["unit_run_4vec4_wrap"]["ir"]<=4.0 and"subs x20, x20, #8"in parsed["unit_run_4vec4_wrap"]["insns"]and"adds x20, x20, #8"in parsed["unit_run_4vec4_wrap"]["insns"]
 for _uk in range(24):
  _ui=0;_ux=_uk;_uc=(_ux>=8);_ux=(_ux-8)&MASK
  if _uc:
   while True:
    assert _ui+8<=_uk;_ui+=8;_uc=(_ux>=8);_ux=(_ux-8)&MASK
    if not _uc:break
  _ux=(_ux+8)&MASK;assert _ui+_ux==_uk and 0<=_ux<8
 for _ in range(24):
  aG=rng.randint(-(1<<308),1<<308);a5=[(aG>>(64*j))&MASK for j in range(5)];xv=rng.randrange(r_bls);xl=[(xv>>(64*j))&MASK for j in range(4)];cv=rng.choice((1,2,17,127,255))
  for sgn in(1,-1):
   b5=list(a5)
   if cv==1:
    if sgn==1:
     c=0
     for j in range(4):s=b5[j]+xl[j]+c;b5[j],c=s&MASK,s>>64
     b5[4]=(b5[4]+c)&MASK
    else:
     c=1
     for j in range(4):b5[j],c=_subc(b5[j],xl[j],c)
     b5[4],_=_subc(b5[4],0,c)
   lo4=[(xl[j]*cv)&MASK for j in range(4)];hi4=[(xl[j]*cv)>>64 for j in range(4)];g5=list(a5)
   if sgn==1:
    c=0
    for j in range(4):s=g5[j]+lo4[j]+c;g5[j],c=s&MASK,s>>64
    g5[4]=(g5[4]+c)&MASK;c=0
    for j in range(4):s=g5[j+1]+hi4[j]+c;g5[j+1],c=s&MASK,s>>64
   else:
    c=1
    for j in range(4):g5[j],c=_subc(g5[j],lo4[j],c)
    g5[4],_=_subc(g5[4],0,c);c=1
    for j in range(4):g5[j+1],c=_subc(g5[j+1],hi4[j],c)
   aX=sum(g5[j]<<(64*j)for j in range(5))
   if g5[4]>>63:aX-=1<<320
   assert aX==aG+sgn*xv*cv
   if cv==1:
    aU=sum(b5[j]<<(64*j)for j in range(5))
    if b5[4]>>63:aU-=1<<320
    assert aU==aG+sgn*xv
 e=[c*(1<<53)+1 for c in(269,276,305,309)]
 for np_i in e:
  for _ in range(16):
   uv,vv,wv=rng.randrange(np_i),rng.randrange(np_i),rng.randrange(np_i);ws=(wv<<64)//np_i;tv=(((vv*wv)&MASK)-((((vv*ws)>>64)*np_i)&MASK))&MASK
   if tv>=np_i:tv-=np_i
   u1=uv+tv-np_i if uv+tv>=np_i else uv+tv;v1=uv-tv+np_i if uv<tv else uv-tv;assert u1==(uv+vv*wv)%np_i and v1==(uv-vv*wv)%np_i
  mu_i=(1<<124)//np_i
  for _ in range(16):
   av,bv,cv=rng.randrange(np_i),rng.randrange(np_i),rng.randrange(np_i);pr=av*bv;qh=((pr>>60)*mu_i)>>64;rm=pr-qh*np_i
   if rm>=np_i:rm-=np_i
   if rm>=np_i:rm-=np_i
   acc=cv+rm-np_i if cv+rm>=np_i else cv+rm;assert 0<=rm<np_i and acc==(cv+av*bv)%np_i
 bj=e[0]*e[1]*e[2]*e[3];i01=pow(e[0],-1,e[1]);i012=pow((e[0]*e[1])%e[2],-1,e[2]);bk=pow((e[0]*e[1]*e[2])%e[3],-1,e[3])
 for _ in range(32):Xv=rng.randrange(bj);rr=[Xv%p for p in e];v1=((rr[1]-rr[0])*i01)%e[1];x01=rr[0]+v1*e[0];v2=((rr[2]-x01%e[2])*i012)%e[2];x012=x01+v2*e[0]*e[1];v3=((rr[3]-x012%e[3])*bk)%e[3];assert x012+v3*e[0]*e[1]*e[2]==Xv
 def _isp64(n):
  if n<2:return False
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
 assert all(12*p<(1<<64)and(p-1)%(3*(1<<49))==0 and _isp64(p)for p in NTT3_PRIMES);assert NTT3_PROD>(1<<53)*((1<<64)-1)**2 and NTT3_PROD>(1<<68)*((1<<56)-1)**2;_p1,_p2,_p3=NTT3_PRIMES;_i12=pow(_p1,-1,_p2);bp=pow((_p1*_p2)%_p3,-1,_p3)
 for _ in range(16):_vv=rng.randrange(NTT3_PROD);_r1,_r2,_r3=_vv%_p1,_vv%_p2,_vv%_p3;_k2=((_r2-_r1)%_p2*_i12)%_p2;_v12=_r1+_k2*_p1;_k3=((_r3-_v12%_p3)%_p3*bp)%_p3;assert _v12+_k3*_p1*_p2==_vv
 c_bc=float(desc_p["bound_cell"])if desc_p else 4400.0;c_ps=float(desc_p["pair_setup"])if desc_p else float(1<<35);assert c_bc>=2600.0 and parsed["bmul_6_l1"]["raw_opcodes"]==34 and 16+4*(20+10*33+48+44)+200.0==1984.0<=c_bc-200.0;X=[math.ceil(math.sqrt(idx+1)*(2.0**9.5))for idx in range(2048)];assert max(X)<65536;_B4=[[4,1,0,0],[1,4,1,0],[0,1,4,1],[1,-1,1,4]];_G4=[[sum(_B4[i][t]*_B4[j][t]for t in range(4))for j in range(4)]for i in range(4)];_mu4=[[0.0]*4 for _ in range(4)];_d4=[0.0]*4
 for _i in range(4):
  for _j in range(_i):_mu4[_i][_j]=(_G4[_i][_j]-sum(_mu4[_i][_t]*_mu4[_j][_t]*_d4[_t]for _t in range(_j)))/_d4[_j]
  _d4[_i]=_G4[_i][_i]-sum(_mu4[_i][_t]**2*_d4[_t]for _t in range(_i))
 _Q32=1<<32;bo=[[int(round(_mu4[i][j]*_Q32))for j in range(4)]for i in range(4)];_d_q=[int(math.floor(_d4[i]*_Q32))for i in range(4)];ai=[int(math.ceil((1.0/math.sqrt(_d4[i]))*(1<<32)))for i in range(4)];_R4=35;aw=_R4*_R4;_bf4=set()
 for _z3 in range(0,13):
  _v30,_v31,_v32,_v33=_z3*_B4[3][0],_z3*_B4[3][1],_z3*_B4[3][2],_z3*_B4[3][3]
  for _z2 in range(-12,13):
   if _z3==0 and _z2<0:continue
   _v20,_v21,_v22,_v23=_v30,_v31+_z2,_v32+4*_z2,_v33+_z2
   for _z1 in range(-12,13):
    if _z3==0 and _z2==0 and _z1<0:continue
    _v10,_v11,_v12,_v13=_v20+_z1,_v21+4*_z1,_v22+_z1,_v23;_n3=_v12*_v12+_v13*_v13
    if _n3>aw:continue
    for _z0 in range(-12,13):
     if _z3==0 and _z2==0 and _z1==0 and _z0<=0:continue
     _u0=_v10+4*_z0;_u1=_v11+_z0
     if _u0*_u0+_u1*_u1+_n3<=aw:_bf4.add((_z0,_z1,_z2,_z3))
 _m4=4;Y=[[0]*4 for _ in range(4)];al=[[0]*4 for _ in range(4)];_stk=[];aY=[0]*4;V=set();E=0;J=0;_x20=_m4-1;_x0=aw*_Q32;_x8=0;_x13=0;_x10=0;_x7=ai[_x20];_x17=_d_q[_x20];h="ENTER"
 while h!="DONE":
  if h=="ENTER":
   _x1=_x0|1;_x2=(64-_x1.bit_length())^63;_x3=_x2&62;_x4=(_x1<<9)>>_x3;_sr=X[_x4]<<(_x3>>1);_rad=((_sr*_x7)>>30)+1+_x8;_x9=(_x10-_rad+0xFFFFFFFF)>>32;_x12=(_x10+_rad)>>32
   if _x13==0 and _x9<0:_x9=0
   h="SIB"
  elif h=="SIB":
   if _x9>_x12:h="POP";continue
   a3=abs((_x9<<32)-_x10);_dx=0 if a3<=_x8 else (a3-_x8);_dx2=(_dx*_dx)>>32;_x16=(_dx2*_x17)>>32
   if _x0<_x16:
    E+=1
    if _x20==0:J+=1
    _x9+=1;h="SIB";continue
   _x19=_x0-_x16;aY[_x20]=_x9
   if _x20==0:
    _v=[al[0][t]+_x9*_B4[0][t]for t in range(4)];_nz=sum(x*x for x in _v)
    if _nz!=0 and _nz<=aw:V.add(tuple(aY))
    _x9+=1;h="SIB"
   else:
    _stk.append((_x9,_x12,_x0,_x13,_x8));_x8+=abs(_x9)
    if _x9>0:_x13=1
    _x22=_x20;o=_x20;_x20-=1
    for _t in range(4):al[_x20][_t]=al[o][_t]+_x9*_B4[o][_t]
    while _x22>0:_x22-=1;Y[_x20][_x22]=Y[o][_x22]-_x9*bo[o][_x22]
    _x10=Y[_x20][_x20];_x7=ai[_x20];_x17=_d_q[_x20];_x0=_x19;h="ENTER"
  elif h=="POP":
   _x20+=1
   if _x20==_m4:h="DONE"
   else:_x9,_x12,_x0,_x13,_x8=_stk.pop();_x10=Y[_x20][_x20];_x7=ai[_x20];_x17=_d_q[_x20];_x9+=1;h="SIB"
 assert V==_bf4 and len(_bf4)>10000 and E>=2 and J>=1
 def _canon_ambient_sign(vec):
  for _c in vec:
   if _c!=0:return tuple(-_x for _x in vec)if _c<0 else tuple(vec)
  return tuple(vec)
 _zw_neg=(-1,1,0,0);assert _zw_neg in V;ap=tuple(sum(_zw_neg[i]*_B4[i][t]for i in range(4))for t in range(4));assert ap==(-3,3,1,0)and _canon_ambient_sign(ap)==(3,-3,-1,0);aZ=list(V)[:1000];_canon4={_canon_ambient_sign((z[0]*4+z[1]+z[3],z[0]+z[1]*4+z[2]-z[3],z[1]+z[2]*4+z[3],z[2]+z[3]*4))for z in aZ};assert len(_canon4)==len(aZ)and all(next(c for c in v if c!=0)>0 for v in _canon4);_Rr=2;_R2r=_Rr*_Rr;_W2r=2*_Rr+1;at=[[0]*(_R2r+1)for _ in range(17)];at[16][0]=1
 for _dd in range(15,-1,-1):
  for _rm in range(_R2r+1):
   _s=0
   for _vv in range(-_Rr,_Rr+1):
    if _vv*_vv<=_rm:_s+=at[_dd+1][_rm-_vv*_vv]
   at[_dd][_rm]=_s
 aj=[[sum(at[_dd][:_rm+1])for _rm in range(_R2r+1)]for _dd in range(17)];assert(aj[0][_R2r]-1)//2==17072;_Pd=[[[0]*_W2r for _ in range(_R2r+1)]for _ in range(16)]
 for _dd in range(16):
  for _rm in range(_R2r+1):
   _acc=0
   for _vv in range(-_Rr,_Rr+1):
    _Pd[_dd][_rm][_vv+_Rr]=_acc
    if _vv*_vv<=_rm:_acc+=aj[_dd+1][_rm-_vv*_vv]
 g=[]
 for _i in range(16):_v=[0]*16;_v[_i]=1;g.append(tuple(_v));_v2=[0]*16;_v2[_i]=2;g.append(tuple(_v2))
 for _i in range(16):
  for _j in range(_i+1,16):
   for _s1 in(-1,1):_v=[0]*16;_v[_i]=1;_v[_j]=_s1;g.append(tuple(_v))
 for _i in range(16):
  for _j in range(_i+1,16):
   for _k in range(_j+1,16):
    _v=[0]*16;_v[_i]=1;_v[_j]=1;_v[_k]=1;g.append(tuple(_v))
    if len(g)>=552:break
   if len(g)>=552:break
  if len(g)>=552:break
 assert len(g)==552;ac=set();_zero_v=(0,)*16;aQ=sum(c*c for c in _zero_v);assert aQ==0
 for _hv_raw in[_zero_v]+g+[tuple(-c for c in _h)for _h in g[:32]]:
  if sum(c*c for c in _hv_raw)==0:continue
  _hv=_canon_ambient_sign(_hv_raw);_x5=0;_x7=_R2r
  for _dd in range(16):_vd=_hv[_dd];_x5+=_Pd[_dd][_x7][_vd+_Rr];_x7-=_vd*_vd
  aA=(aj[0][_R2r]+1)//2;_hrk=_x5-aA;assert _x7>=0 and 0<=_hrk<17072;ac.add(_hrk)
 assert len(ac)==552;from decimal import Decimal as _Dc,localcontext as _lc,ROUND_CEILING as _RC
 with _lc()as _ctx:
  _ctx.prec=50;_ctx.rounding=_RC;_ln2=_Dc(2).ln();aT=_Dc(8)*((_Dc(66)/_Dc(64)).ln()/_ln2+(_Dc(65)/_Dc(64)).ln()/_ln2+_Dc(1)/_Dc(65536));assert aT<=_Dc("0.5343")<_Dc("0.625")
 for _e30 in(0,1,2,3,10,1000):_ep1=_e30+1;_sq=65*_ep1;assert(_sq-_ep1)>=64*_ep1 and(_sq+1+_e30)*64<=(_sq-_e30)*66
 for x0_t in[0,1,2,3,4,15,16,511,512,513,2047,2048,16383,16384,(1<<32)-1,1<<32,(1<<48)-1,(1<<53)-1,1<<54,(1<<55)-1]+[rng.randrange(1,1<<55)for _ in range(500)]:
  x1_t=x0_t|1;e_t=(63-(64-x1_t.bit_length()))&62;aW=(x1_t<<9)>>e_t;assert 512<=aW<=2047 and(x1_t<<9)<(1<<64);ah=X[aW]<<(e_t>>1);assert ah*ah>=(x0_t<<28)
  if x0_t>=1024:assert ah<=math.ceil(math.sqrt(x0_t)*(1<<14)*1.0020)+4
 LIM63=(1<<63)-1
 def _sim_bmul(x0,x1,x2,x3,x4,x5,x6,x7):assert all(abs(v)<(1<<60)for v in(x0,x1,x3,x4))and 0<=x2<(1<<60)and 0<=x5<(1<<60);x8=((x0*x3)>>64)-((x1*x4)>>64);x10=((x0*x4)>>64)+((x1*x3)>>64);x12=abs(x0)+abs(x1);x13=abs(x3)+abs(x4);x14=((x12*x5)>>64)+((x13*x2)>>64)+(((x2*x5)>>64)<<1)+6;assert all(-LIM63-1<=v<=LIM63 for v in(x8,x10,x14))and 0<=x12<(1<<61)and 0<=x13<(1<<61);x9=max(abs(x8),abs(x10),x14);x11=0 if x9==0 else max(0,(64-x9.bit_length())-4);x8<<=x11;x10<<=x11;x14<<=x11;assert abs(x8)<(1<<60)and abs(x10)<(1<<60)and 0<=x14<(1<<60);return x8,x10,x14,x6+x7+64-x11
 r8,i8,e8,s8=_sim_bmul(1<<58,0,1,1<<58,0,1,-58,-58);assert abs(r8*(2.0**s8)-1.0)<=e8*(2.0**s8)
 for _ in range(100):a0,a1,ae=rng.randint(-(1<<59),1<<59),rng.randint(-(1<<59),1<<59),rng.randrange(1,1<<30);b0,b1,be=rng.randint(-(1<<59),1<<59),rng.randint(-(1<<59),1<<59),rng.randrange(1,1<<30);rr,ii,ee,ss=_sim_bmul(a0,a1,ae,b0,b1,be,-58,-58);ex_r=(a0*b0-a1*b1)*(2.0**-116);ex_i=(a0*b1+a1*b0)*(2.0**-116);assert math.hypot(rr*(2.0**ss)-ex_r,ii*(2.0**ss)-ex_i)<=ee*(2.0**ss)
 _tw=(1<<32)-1;_wr,_wi,_we,_ws=_sim_bmul(_tw,-1,_tw,1,_tw,_tw,0,0)
 with _lc()as bq:
  bq.prec=50;_D=_Dc;_p1r=_D(_tw)+_D(_tw)*_D(12)/_D(13);_p1i=_D(-1)+_D(_tw)*_D(5)/_D(13);_p2r=_D(1)-_D(_tw)*_D(5)/_D(13);_p2i=_D(_tw)+_D(_tw)*_D(12)/_D(13);_pr=(_p1r*_p2r-_p1i*_p2i);_pi=(_p1r*_p2i+_p1i*_p2r);_sc2=_D(1<<_ws);_dr=_pr-_D(_wr)*_sc2;_di=_pi-_D(_wi)*_sc2;_rr2=_D(_we)*_sc2;assert _dr*_dr+_di*_di<=_rr2*_rr2 and(_D(5).sqrt()+_D(3))<=_D(6)
 _G8=[[_tr15_cm(i-j)for j in range(8)]for i in range(8)]
 def _det_i(M):
  n=len(M);A=[list(r)for r in M];dv=1
  for k in range(n):
   for i in range(k+1,n):
    for j in range(k+1,n):A[i][j]=(A[i][j]*A[k][k]-A[i][k]*A[k][j])//dv
   dv=A[k][k]
  return A[n-1][n-1]
 assert _det_i(_G8)==(3**4)*(5**6);_B15=[[(15 if i==j else 0)-_G8[i][j]for j in range(8)]for i in range(8)];assert all(_det_i([r[:k]for r in _B15[:k]])>=0 for k in range(1,9));bf=math.floor((15.0*144.0)/math.log2(40.0/11.0));aF=15*(40*5*3+16*12*4+15*12*10)+15*(4*12*3*5+2*40*8*3)+2000;ba=math.floor((340.0*math.log2(40.0)+7.5*144.0)/math.log2(100.0/99.0));Q=(2*bf+16)*aF+(2*ba+16)*aF;assert Q<c_ps;assert max(k*(16-k)/2.0*math.log2(40.0/11.0)+(2.0*k/16.0)*276.0+k*math.log2(15.0)for k in range(1,17))<=640.0;bd=math.floor((15.0*552.0)/math.log2(40.0/11.0));am=15*(40*15*10+16*12*28+15*12*78)+15*(4*12*10*15+2*40*25*10)+10000;a_=math.floor((120.0*math.log2(15.0)+340.0*math.log2(40.0)+7.5*552.0)/math.log2(100.0/99.0));aN=am+256*15*12;w=(2*bd+16)*am+(2*a_+16)*aN;assert w<lll_node_cap;aM=3400.0;a9=59
 assert math.ceil((aM+32.0*math.log2(40.0)+15.0*math.log2(15.0))/64.0)<=a9;bg=math.floor((15.0*aM)/math.log2(40.0/11.0));aP=15*(40*222*147+16*12*75*75+15*12*75*222)+15*(4*12*147*222+2*40*368*147)+1000000;bc=math.floor((120.0*math.log2(15.0)+340.0*math.log2(40.0)+7.5*aM)/math.log2(100.0/99.0));aO=15*(40*89*59+16*12*30*30+15*12*30*89)+15*(4*12*59*89+2*40*148*59)+1000000+256*59*12;y=(2*bg+16)*aP+(2*bc+16)*aO;assert y<lll_boot_cap;q265=((1<<265)+1234567891)*262139;Bsq=[[0]*16 for _ in range(16)];Bsq[0][0]=q265;ry=pow(7,13,q265);rt=pow(11,17,q265);ryp=[pow(ry,i,q265)for i in range(8)]
 for i in range(1,8):Bsq[i][0]=(-ryp[i])%q265;Bsq[i][i]=1
 for i in range(8):Bsq[8+i][0]=(rt*ryp[i])%q265;Bsq[8+i][8+i]=1
 _I16=[[1 if i==j else 0 for j in range(16)]for i in range(16)];_RI,_dI,_lI=lll_16d_int(_I16,99,100,use_cm=True);assert _dI[16]==(3**8)*(5**12)and _RI!=_I16
 for kk in range(1,16):
  assert 100*(_dI[kk-1]*_dI[kk+1]+_lI[kk][kk-1]**2)>=99*_dI[kk]**2
  for jj in range(kk):assert 2*abs(_lI[kk][jj])<=_dI[jj+1]
 _,dsq,lsq=lll_16d_int(Bsq,99,100,use_cm=True);assert dsq[16]==q265*q265*(3**8)*(5**12)and q265.bit_length()==283
 for kk in range(1,16):
  assert 100*(dsq[kk-1]*dsq[kk+1]+lsq[kk][kk-1]**2)>=99*dsq[kk]**2
  for jj in range(kk):assert 2*abs(lsq[kk][jj])<=dsq[jj+1]
 assert parsed["ntt_4step_tw_tpose8x8_ls64"]["raw_opcodes"]==44 and parsed["ntt_4step_tpose8x8_ls64"]["raw_opcodes"]==14 and parsed["ntt_4step_tile_stream_ls64"]["raw_opcodes"]==7 and parsed["ntt_unpack56_ls64"]["raw_opcodes"]==39 and parsed["ntt_crt3_garner56"]["raw_opcodes"]==72 and parsed["ntt_repack56_ls64"]["raw_opcodes"]==29 and parsed["ntt_unpack48_ls64"]["raw_opcodes"]==32 and parsed["ntt_crt3_garner48"]["raw_opcodes"]==75 and parsed["ntt_repack48_ls64"]["raw_opcodes"]==24;assert 9.0*((105.0+345.0+2.0*49.0)/64.0+0.50)<=96.0 and 9.0*((105.0+49.0)/64.0+0.25)<=32.0
 return dict(asm_blocks_parsed=len(parsed),undef_asm_labels=len(u),per_kernel_reg_disjoint_ok=True,b2_buffered_128k_defer8_ok=True,b2_full_and_rowend_drains_ok=True,b2_bank_rot_62b_ok=True,b1_pass12_orbit0_ok=True,v06_extra=a6,ss_ntt3_live=az,b2_ls64_emitters_live=W,cb_spare2_mac_live=ag,la_arith_live=K,dsieve16_dfs_4d_ok=True,dsieve16_ambient_sign_canon_ok=True,uint16_swar_ok=True,ntt62_garner_exact=True,ntt3_ss_3x3p_stage_ir=27.47,f62_barrett_mac_64_exact=True,mont5_opcodes=D,mont4_opcodes=L,mont3_opcodes=N,mont5_aapcs64_ok=True,mont5_sim_32_exact=True,mont2_opcodes=O,mont2_sim_exact=True,row_fold6_opcodes=I,row_horner_u_mul_opcodes=parsed["row_horner_u_mul_z12"]["raw_opcodes"],row_red5_mid_opcodes=parsed["row_red5_mid_z12"]["raw_opcodes"],row_red5_pos_opcodes=parsed["row_red5_pos_z12"]["raw_opcodes"],w1_asm_live=U,row_red5_barrett_47_exact=True,unit_run_4vec4_ir=round(parsed["unit_run_4vec4_z12"]["ir"],4),unit_run_1vec4_ir=round(parsed["unit_run_1vec4_z12"]["ir"],4),gen_run1_2v_ir=round(parsed["gen_run1_2v_z12"]["ir"],2),gen_run1_1v_ir=round(parsed["gen_run1_1v_z12"]["ir"],2),scan_zero_u8_fused=round(Z,5),scan_asm_live=H,b1a_ls64_live=aD,u8_no_overflow_det_ok=True,dsieve16_rank_552_exact=True,sq_lll_uniform_log2=round(math.log2(w),2),boot_lll_uniform_log2=round(math.log2(y),2),all_raw_opcodes_ok=True)
def missing_recon_z12(*a,**kw):
 from w8_verifiers import missing_recon_z12 as _mr;return _mr(*a,**kw)
