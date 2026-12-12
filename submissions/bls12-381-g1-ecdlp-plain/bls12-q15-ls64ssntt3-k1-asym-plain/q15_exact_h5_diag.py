import base64,json,lzma,math,random,struct,time;from collections import defaultdict;from operator import add as _oadd;from pathlib import Path;from audit_algebra import pgcd_mod as _pgcd_mod;U_T=-5;P_T=7207;R_T=601;P0_A=7;R0_A=181;LB_T=10;NA_T=15;NB_T=18;KA_T=4;KB_T=1;T_BITS=78;MU_MESH=32;MU_IA=20;B_FB=1<<LB_T;B_NA=1<<NA_T;B_NB=1<<NB_T;T_LIM=1<<T_BITS;Q_MIN=1<<19;DET_G8=1265625.0;_G8=((8,1,1,-2,1,-4,-2,1),(1,8,1,1,-2,1,-4,-2),(1,1,8,1,1,-2,1,-4),(-2,1,1,8,1,1,-2,1),(1,-2,1,1,8,1,1,-2),(-4,1,-2,1,1,8,1,1),(-2,-4,1,-2,1,1,8,1),(1,-2,-4,1,-2,1,1,8));_PHI15=(1,-1,0,1,-1,1,0,-1,1);_P18_CACHE=None;_PS18_CACHE=None;_PG24_CACHE={};_PF24_CACHE={};_PG72_CACHE=None
def _primes(n):
 s=bytearray(b"\x01")*(n+1);s[0:2]=b"\x00\x00"
 for i in range(2,math.isqrt(n)+1):
  if s[i]:s[i*i::i]=b"\x00"*((n-i*i)//i+1)
 return[i for i in range(2,n+1)if s[i]]
def _prod(xs):
 xs=list(xs)
 while len(xs)>1:xs=[xs[i]*xs[i+1]if i+1<len(xs)else xs[i]for i in range(0,len(xs),2)]
 return xs[0]if xs else 1
_PS_NA=_primes(B_NA);_P_FB=_prod([p for p in _PS_NA if p<=B_FB]);_PW1=_prod([p for p in _PS_NA if B_FB<p<=8192]);_PW2=_prod([p for p in _PS_NA if 8192<p<=B_NA]);_P_SM32=_prod([p for p in _PS_NA if p<=4096])
def _get_ps18():
 global _PS18_CACHE
 if _PS18_CACHE is None:_PS18_CACHE=[p for p in _primes(1<<18)if p>B_FB]
 return _PS18_CACHE
def _get_p18():
 global _P18_CACHE
 if _P18_CACHE is None:_P18_CACHE=_prod(_get_ps18())
 return _P18_CACHE
def _f24_has_root(p):
 e=(p-1)//3 if p%3==1 else(p+1)//3;a,b,x,y=1,0,2,1
 while e:
  if e&1:by=b*y;a,b=(a*x-by)%p,(a*y+b*x-by)%p
  yy=y*y;x,y=(x*x-yy)%p,(2*x*y-yy)%p;e>>=1
 if p%3==2:return b==0
 u=a-1;return(u*u-u*b+b*b)%p==0
def _get_p_g24(max_v):
 a=1<<min(18,max(10,math.isqrt(math.isqrt(max_v)).bit_length()));P=_PG24_CACHE.get(a)
 if P is None:P=_prod([p for p in _get_ps18()if(p%9==1 or p%9==8)and(p%15 in(1,4,11,14)or p<=a)]);_PG24_CACHE[a]=P
 return P
def _get_p_f24(max_v):
 a=1<<min(18,max(10,math.isqrt(math.isqrt(max_v)).bit_length()));P=_PF24_CACHE.get(a)
 if P is None:P=_prod([p for p in _get_ps18()if(p%15 in(1,4,11,14)or p<=a)and _f24_has_root(p)]);_PF24_CACHE[a]=P
 return P
def _get_p_g72():
 global _PG72_CACHE
 if _PG72_CACHE is None:_PG72_CACHE=_prod([p for p in _get_ps18()if((p%15 in(1,4))and((p%9==1 and pow(5,(p-1)//3,p)==1)or(p%9!=1 and pow(5,(p-1)//3,p)!=1)))or((p%15 in(11,14))and p%9==8)or((p%15 in(2,7,8,13))and p<=16384)])
 return _PG72_CACHE
def _brent(n,rmax=512,mb=32):
 if n%2==0:return 2
 if n%3==0:return 3
 a=math.gcd
 for c in(1,2,3,5,7,11):
  y,m,g,r,q=2,mb,1,1,1
  while g==1 and r<=rmax:
   x=y;r4=r>>2
   for _ in range(r4):y=(y*y+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;y=(y*y+c)%n
   for _ in range(r&3):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y;b=m if m<r-k else r-k;l4=b>>2
    for _ in range(l4):y=(y*y+c)%n;q=(q*(x-y))%n;y=(y*y+c)%n;q=(q*(x-y))%n;y=(y*y+c)%n;q=(q*(x-y))%n;y=(y*y+c)%n;q=(q*(x-y))%n
    for _ in range(b&3):y=(y*y+c)%n;q=(q*(x-y))%n
    g=a(q,n);k+=m
   r<<=1
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=a(x-ys,n)
  if 1<g<n:return g
 return n
def _ninv(M,ex):
 mb=M.bit_length()
 if ex<=2048:return(1<<(mb+ex))//M
 h=(ex+1)>>1;x=_ninv(M,h);s=max(0,mb-(ex+32));Mt=M>>s;r=(1<<(mb-s+h))-Mt*x;sh=mb-s+2*h-ex;sr=max(0,sh-h-24);return(x<<(ex-h))+((x*(r>>sr))>>(sh-sr))
def _fmod(A,M):
 ab=A.bit_length();mb=M.bit_length()
 if ab<mb:return A
 if mb<16384 or ab-mb<16384:return A%M
 ex=min(ab-mb+16,mb+16);a=_ninv(M,ex)
 while A.bit_length()>=mb+16384:
  ab=A.bit_length();st=min(ab-mb,ex-8);sl=ab-mb-st;Ah=A>>sl;q=((Ah>>(mb-8))*(a>>(ex-st-8)))>>(st+16);A-=(q*M)<<sl
  while A<0:A+=M<<sl
 return A%M
def _batch_gcd_pa(nums,PA):
 if not nums:return[]
 o=list(dict.fromkeys(nums));d=math.gcd;f=_fmod;t=math.prod;mp={}
 if len(o)<=16:
  for x in o:mp[x]=d(x,PA)
  return[mp[x]for x in nums]
 q=4;p=[o[i:i+q]for i in range(0,len(o),q)];b=[t(g)for g in p];h=PA.bit_length();ch=256 if h>=100000 else max(16,min(128,h>>7))
 for s in range(0,len(b),ch):
  l=b[s:s+ch];k=p[s:s+ch];a=[l]
  while len(a[-1])>1:n=a[-1];a.append([n[i]*n[i+1]for i in range(0,len(n)-1,2)]+(n[-1:]if len(n)&1 else []))
  e=[f(PA,a[-1][0])]
  for n in reversed(a[:-1]):
   c=[]
   for m,r in enumerate(e):
    j=2*m;c.append(f(r,n[j]))
    if j+1<len(n):c.append(f(r,n[j+1]))
   e=c
  for g,r in zip(k,e):
   for x in g:mp[x]=d(x,r)
 return[mp[x]for x in nums]
def _fast_norm_q15(a,mul_z=None):
 a0,a1,a2,a3,a4,a5,a6,a7=a
 if not(a0 or a1 or a2 or a3 or a4 or a5 or a6 or a7):return 0
 p0=a0+a7;p1=a3+a7;p2=a6-a1+a7;p3=a7-a4;t=a7-a2;q0=t+a5;q1=t;q2=t-a1;q3=t-a4;r0=p0-q0;r1=p1-q1;r2=p2-q2;r3=a2;c0=r0*r0+p0*q0;c1=2*r0*r1+p0*q1+p1*q0;c2=2*r0*r2+r1*r1+p0*q2+p1*q1+p2*q0;c3=2*(r0*r3+r1*r2)+p0*q3+p1*q2+p2*q1+p3*q0;c4=2*r1*r3+r2*r2+p1*q3+p2*q2+p3*q1;c5=2*r2*r3+p2*q3+p3*q2;c6=r3*r3+p3*q3;s0=c0-c4+c5;s1=c1-c4+c6;s2=c2-c4;s3=c3-c4;A=s0*s0+s1*s1+s2*s2+s3*s3;B=s0*s1+s1*s2+s2*s3;C=s0*(s2+s3)+s1*s3;u=A-C;v=B-C;return u*u-u*v-v*v
def _cm_ip16(a,b):
 s=0
 for i in range(8):
  gi=_G8[i];s+=a[i]*(gi[0]*b[0]+gi[1]*b[1]+gi[2]*b[2]+gi[3]*b[3]+gi[4]*b[4]+gi[5]*b[5]+gi[6]*b[6]+gi[7]*b[7])+a[i+8]*(gi[0]*b[8]+gi[1]*b[9]+gi[2]*b[10]+gi[3]*b[11]+gi[4]*b[12]+gi[5]*b[13]+gi[6]*b[14]+gi[7]*b[15])
 return s
def _r2_for_cr(q0,cr):return int(round(((cr*30.0*40320.0*DET_G8*q0)/(math.pi**8))**0.125))
def _strip_fb(n):
 g=math.gcd(n,_P_FB)
 while g>1:n//=g;g=math.gcd(n,g)
 return n
def _strip_p18(vals,b_nb,q0,isp,pfn=None):
 b=math.gcd;c=list(vals);d=[i for i,x in enumerate(c)if x>1 and not(x<=b_nb and x<q0 and isp(x))]
 if d:
  a=[c[i]for i in d];P=pfn(max(a))if pfn is not None else _get_p18()
  for i,g in zip(d,_batch_gcd_pa(a,P)):
   if g>1:
    x=c[i]
    while g>1:x//=g;g=b(x,g)
    c[i]=x
 return c
def _chk_kA(orig,rem,b_na,kA,q0,isp,rmax=512,mb=32):
 pa=orig//rem
 if pa<=1:return True
 if pa<=b_na and isp(pa):return kA>=1 and pa<q0
 if pa>b_na**kA:return False
 cA=0;a=[];b=math.gcd
 for PW in(_PW1,_PW2):
  g=b(pa,PW)
  while g>1:pa//=g;a.append(g);g=b(pa,g)
  if pa==1:break
 if pa>1:a.append(pa)
 while a:
  x=a.pop()
  if x<=b_na and isp(x):
   cA+=1
   if cA>kA or x>=q0:return False
  else:
   d=_brent(x,rmax=rmax,mb=mb)
   if d<=1 or d>=x:return False
   a.append(d);a.append(x//d)
 return True
def _check_2win_strict(n,q0,isp,b_nb=B_NB):
 if n==1:return True,[]
 if n.bit_length()>T_BITS:return False,[]
 cA=0;b=[]
 for PW in(_PW1,_PW2):
  g=math.gcd(n,PW)
  while g>1:
   n//=g;a=[g]
   while a:
    x=a.pop()
    if x<=B_NA and isp(x):
     cA+=1
     if cA>KA_T or x>=q0:return False,[]
     b.append(x)
    else:d=_brent(x);a.append(d);a.append(x//d)
   g=math.gcd(n,g)
  if n==1:return True,sorted(b)
 if n<=b_nb and n<q0 and isp(n):b.append(n);return True,sorted(b)
 return False,[]
def _phi15_roots(q):
 gp=2
 while True:
  r=pow(gp,(q-1)//15,q)
  if pow(r,3,q)!=1 and pow(r,5,q)!=1:break
  gp+=1
 return sorted(pow(r,e,q)for e in(1,2,4,7,8,11,13,14))
def _cbrt_mod(a,p):
 if p%9==4:return pow(a,(2*p+1)//9,p)
 if p%9==7:return pow(a,(p+2)//9,p)
 t=p-1;s=0
 while t%3==0:t//=3;s+=1
 z=next(pow(g,t,p)for g in range(2,p)if pow(g,(p-1)//3,p)!=1);r=pow(a,(t+1)//3 if t%3==2 else(2*t+1)//3,p);h=(pow(r,3,p)*pow(a,p-2,p))%p
 while h!=1:
  c=h;i=0
  while c!=1:c=pow(c,3,p);i+=1
  b=pow(z,3**(s-i-1),p);b3=pow(b,3,p)
  if pow(h,3**(i-1),p)==pow(b3,3**(i-1),p):r=(r*b*b)%p;h=(h*b3*b3)%p
  else:r=(r*b)%p;h=(h*b3)%p
 return r
def _roots24(sd,q,s):w=pow(s,5,q);r0=_cbrt_mod((w*w)%q if sd==0 else(2+w)%q,q);return sorted({r0,(r0*w)%q,(r0*w*w)%q})
def _roots32(sd,q,s,V):
 w=pow(s,5,q)
 if sd==0:r0=_cbrt_mod((-w*w)%q,q);return sorted({r0,(r0*w)%q,(r0*w*w)%q})
 return V._roots_mod_q([w%q,1,0,0,1],q,random.Random(q))
def _verify_ideal(deg,sd,q,s,t,isp):
 assert q>0 and q%15==1 and isp(q)and pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q)
 if deg==24:assert((pow(t,3,q)-w*w)%q==0)if sd==0 else((pow(t,3,q)-(2+w))%q==0)
 elif deg==32:assert((pow(t,3,q)+w*w)%q==0)if sd==0 else((pow(t,4,q)+t+w)%q==0)
 else:t3=pow(t,3,q);assert((t3+5*w*w)%q==0)if sd==0 else((t3*t3*t3+(w+1)*t3*t3+t3-w)%q==0)
def _find_deg1_child24(cside,cq,av,bv,isp):
 if cq%15!=1 or not isp(cq):return None
 for s in _phi15_roots(cq):
  a0=b0=0;sp=1
  for c in range(8):a0=(a0+av[c]*sp)%cq;b0=(b0+bv[c]*sp)%cq;sp=(sp*s)%cq
  if b0==0:continue
  t=(a0*pow(b0,-1,cq))%cq
  if t==0:continue
  w=pow(s,5,cq)
  if(cside==0 and(pow(t,3,cq)-w*w)%cq==0)or(cside==1 and(pow(t,3,cq)-(2+w))%cq==0):return(cside,cq,s,t)
 return None
def _hits_missing_fb(aa,bb,nf,ng,mf,mg):
 for b,mp in((ng,mg),(nf,mf)):
  for p,a in mp.items():
   if b%p==0:
    for s,t in a:
     av=bv=0;sp=1
     for c in range(8):av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
     if bv!=0 and(av-t*bv)%p==0:return True
 return False
def _miss_kappa_tables(DS,mf,mg):
 mfi=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(mf.items())];mgi=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(mg.items())];mfc,mgc={},{}
 def _g(mp,it,b):
  v=mp.get(b)
  if v is None:v=sum(w*DS.kappa(b/float(NB_T),t)for w,t in it);mp[b]=v
  return v
 return(lambda bf:_g(mfc,mfi,bf)),(lambda bg:_g(mgc,mgi,bg))
_C15=tuple(math.cos(2.0*math.pi*j/15.0)for j in range(8));_S15=tuple(math.sin(2.0*math.pi*j/15.0)for j in range(8));_T15=math.tan(math.pi/15.0)+1e-9;_T30=math.tan(math.pi/30.0)+1e-9
def _fp_enum(Bmat,r2l,on_vec,wedge=False,t_lim=None,reorder_wedge=False,fvor=None):
 _sqrt=math.sqrt;_ceil=math.ceil;_floor=math.floor;_sp=math.sumprod
 if wedge and reorder_wedge:
  _wr=[b[0]+_C15[1]*b[1]+_C15[2]*b[2]+_C15[3]*b[3]+_C15[4]*b[4]+_C15[5]*b[5]+_C15[6]*b[6]+_C15[7]*b[7]for b in Bmat];_wi=[_S15[1]*b[1]+_S15[2]*b[2]+_S15[3]*b[3]+_S15[4]*b[4]+_S15[5]*b[5]+_S15[6]*b[6]+_S15[7]*b[7]for b in Bmat];_nr=[_sqrt(_cm_ip16(b,b))for b in Bmat];y=sorted(range(16),key=lambda i:math.hypot(_wr[i],_wi[i])/_nr[i]);Bmat=[Bmat[i]for i in sorted(y[:-2],key=lambda i:_nr[i])+y[-2:]]
 G=[[float(_cm_ip16(Bmat[i],Bmat[j]))for j in range(16)]for i in range(16)];R=[[0.0]*16 for _ in range(16)]
 for i in range(16):
  for j in range(i,16):s=G[i][j]-sum(R[k][i]*R[k][j]for k in range(i));R[i][j]=_sqrt(max(s,1e-18))if i==j else s/R[i][i]
 rkk=[R[k][k]for k in range(16)];irkk=[1.0/x for x in rkk];rtail=[tuple(R[k][k+1:])for k in range(16)];r00,ir00,r01,r02,r03,r04,rt0_5=rkk[0],irkk[0],R[0][1],R[0][2],R[0][3],R[0][4],tuple(R[0][5:]);r11,ir11,r12,r13,r14,rt1_5=rkk[1],irkk[1],R[1][2],R[1][3],R[1][4],tuple(R[1][5:]);r22,ir22,r23,r24,rt2_5=rkk[2],irkk[2],R[2][3],R[2][4],tuple(R[2][5:]);r33,ir33,r34,rt3_5=rkk[3],irkk[3],R[3][4],tuple(R[3][5:]);bt5=[tuple(Bmat[i][j]for i in range(5,16))for j in range(16)];bm0,bm1,bm2,bm3,bm4=Bmat[0],Bmat[1],Bmat[2],Bmat[3],Bmat[4];_ax=lambda a,s,b:a if s==0 else(a[0]+s*b[0],a[1]+s*b[1],a[2]+s*b[2],a[3]+s*b[3],a[4]+s*b[4],a[5]+s*b[5],a[6]+s*b[6],a[7]+s*b[7],a[8]+s*b[8],a[9]+s*b[9],a[10]+s*b[10],a[11]+s*b[11],a[12]+s*b[12],a[13]+s*b[13],a[14]+s*b[14],a[15]+s*b[15]);cc=[0]*16;wclip=False;ws1_pos=ws2_pos=False
 if wedge:
  u=[b[0]+_C15[1]*b[1]+_C15[2]*b[2]+_C15[3]*b[3]+_C15[4]*b[4]+_C15[5]*b[5]+_C15[6]*b[6]+_C15[7]*b[7]for b in Bmat];w=[_S15[1]*b[1]+_S15[2]*b[2]+_S15[3]*b[3]+_S15[4]*b[4]+_S15[5]*b[5]+_S15[6]*b[6]+_S15[7]*b[7]for b in Bmat];tw=_T15 if t_lim is None else t_lim;w1=[tw*u[i]-w[i]for i in range(16)];w2=[tw*u[i]+w[i]for i in range(16)];z1=[0.0]*16;z2=[0.0]*16
  for i in range(16):z1[i]=(w1[i]-sum(R[j][i]*z1[j]for j in range(i)))*irkk[i];z2[i]=(w2[i]-sum(R[j][i]*z2[j]for j in range(i)))*irkk[i]
  a1=[0.0]*16;a2=[0.0]*16;r=q=0.0
  for i in range(16):r+=z1[i]*z1[i];q+=z2[i]*z2[i];a1[i]=_sqrt(r);a2[i]=_sqrt(q)
  z10,z11,z12,z13,z14=z1[0],z1[1],z1[2],z1[3],z1[4];z20,z21,z22,z23,z24=z2[0],z2[1],z2[2],z2[3],z2[4];a10,a11,a12,a13=a1[0],a1[1],a1[2],a1[3];a20,a21,a22,a23=a2[0],a2[1],a2[2],a2[3];ws1=w1[0];ws2=w2[0];wclip=(abs(ws1)>1e-12 and abs(ws2)>1e-12)
  if wclip:iws1=1.0/ws1;iws2=1.0/ws2;ws1_pos=(ws1>0.0);ws2_pos=(ws2>0.0)
 use_fv=(fvor is not None)
 if use_fv:
  D,C,B,A,I,H,F,E,p,pts_ref=fvor;(f00,f01,f02,f03),(f10,f11,f12,f13),(f20,f21,f22,f23),(f30,f31,f32,f33),(f40,f41,f42,f43),(f50,f51,f52,f53),(f60,f61,f62,f63),(f70,f71,f72,f73),(f80,f81,f82,f83),(f90,f91,f92,f93)=p;EB=[tuple(_sp(bi[o:o+8],z)for zr,zi in((D,I),(C,H),(B,F),(A,E))for o in(0,8)for z in(zr,zi))for bi in Bmat];et5=[tuple(EB[i][j]for i in range(5,16))for j in range(16)];em0,em1,em2,em3,em4=EB[0],EB[1],EB[2],EB[3],EB[4];m00,m01,m02,m03,m04,m05,m06,m07,m08,m09,m0a,m0b,m0c,m0d,m0e,m0f=em0
 def _mk_vv(v5,u4,u3,u2,u1,u0):return _ax(_ax(_ax(_ax(_ax(v5,u4,bm4),u3,bm3),u2,bm2),u1,bm1),u0,bm0)
 def rec(k,rem,all_z,l1,l2):
  c_hi=cc[k+1:];sh=_sp(rtail[k],c_hi)if k<15 else 0.0;rk0=rkk[k];irk=irkk[k];lim=_sqrt(rem)*irk if rem>0.0 else 0.0;cen=-sh*irk;lo=_ceil(cen-lim-1e-7);hi=_floor(cen+lim+1e-7)
  if all_z and lo<0:lo=0
  if lo>hi:return False
  if k==4:
   h3=h2=h1=h0=None;v5=None;ev5=None
   for v4c in range(lo,hi+1):
    d4=rk0*v4c+sh;rem3=rem-d4*d4
    if rem3<-1e-6:continue
    e3=rem3 if rem3>0.0 else 0.0;sr3=_sqrt(e3)
    if wedge:
     nl1_4=l1+z14*d4;nl2_4=l2+z24*d4;t1=a13*sr3+1e-5;t2=a23*sr3+1e-5
     if not((nl1_4+t1>=0.0 and nl2_4+t2>=0.0)or(nl1_4-t1<=0.0 and nl2_4-t2<=0.0)):continue
    if h3 is None:h3=_sp(rt3_5,c_hi)
    sh3=h3+r34*v4c;lim3=sr3*ir33;cen3=-sh3*ir33;lo3=_ceil(cen3-lim3-1e-7);hi3=_floor(cen3+lim3+1e-7);az3=all_z and v4c==0
    if az3 and lo3<0:lo3=0
    if lo3>hi3:continue
    if h2 is None:h2=_sp(rt2_5,c_hi)
    h=h2+r24*v4c;i=n=None;v4=None;ev4=None
    for v3c in range(lo3,hi3+1):
     d3=r33*v3c+sh3;rem2=e3-d3*d3
     if rem2<-1e-6:continue
     e=rem2 if rem2>0.0 else 0.0;sr2=_sqrt(e)
     if wedge:
      nl1_3=nl1_4+z13*d3;nl2_3=nl2_4+z23*d3;t1=a12*sr2+1e-5;t2=a22*sr2+1e-5
      if not((nl1_3+t1>=0.0 and nl2_3+t2>=0.0)or(nl1_3-t1<=0.0 and nl2_3-t2<=0.0)):continue
     sh2=h+r23*v3c;lim2=sr2*ir22;cen2=-sh2*ir22;lo2=_ceil(cen2-lim2-1e-7);hi2=_floor(cen2+lim2+1e-7);az2=az3 and v3c==0
     if az2 and lo2<0:lo2=0
     if lo2>hi2:continue
     if i is None:
      if h1 is None:h1=_sp(rt1_5,c_hi);h0=_sp(rt0_5,c_hi)
      i=h1+r14*v4c;n=h0+r04*v4c
     l=i+r13*v3c;o=n+r03*v3c;a=None;ea=None
     for v2c in range(lo2,hi2+1):
      d2=r22*v2c+sh2;rem1=e-d2*d2
      if rem1<-1e-6:continue
      f=rem1 if rem1>0.0 else 0.0;sr1=_sqrt(f)
      if wedge:
       nl1_2=nl1_3+z12*d2;nl2_2=nl2_3+z22*d2;t1=a11*sr1+1e-5;t2=a21*sr1+1e-5
       if not((nl1_2+t1>=0.0 and nl2_2+t2>=0.0)or(nl1_2-t1<=0.0 and nl2_2-t2<=0.0)):continue
      sh1=l+r12*v2c;lim1=sr1*ir11;cen1=-sh1*ir11;lo1=_ceil(cen1-lim1-1e-7);hi1=_floor(cen1+lim1+1e-7);az1=az2 and v2c==0
      if az1 and lo1<0:lo1=0
      if lo1>hi1:continue
      m=o+r02*v2c;b=None;eb=None
      for v1 in range(lo1,hi1+1):
       d1=r11*v1+sh1;rem0=f-d1*d1
       if rem0<-1e-6:continue
       g=rem0 if rem0>0.0 else 0.0;sr0=_sqrt(g)
       if wedge:
        nl1_1=nl1_2+z11*d1;nl2_1=nl2_2+z21*d1;t1=a10*sr0+1e-5;t2=a20*sr0+1e-5
        if not((nl1_1+t1>=0.0 and nl2_1+t2>=0.0)or(nl1_1-t1<=0.0 and nl2_1-t2<=0.0)):continue
       sh0=m+r01*v1;lim0=sr0*ir00;cen0=-sh0*ir00;lo0=_ceil(cen0-lim0-1e-7);hi0=_floor(cen0+lim0+1e-7);az0=az1 and v1==0
       if az0 and lo0<0:lo0=0
       if lo0>hi0:continue
       if wedge:
        c1=nl1_1+z10*sh0;c2=nl2_1+z20*sh0
        if wclip:
         lp,hp=lo0,hi0;ln,hn=lo0,hi0
         if ws1_pos:
          t=_ceil((-c1-1e-6)*iws1);lp=t if t>lp else lp;t=_floor((1e-6-c1)*iws1);hn=t if t<hn else hn
         else:
          t=_floor((-c1-1e-6)*iws1);hp=t if t<hp else hp;t=_ceil((1e-6-c1)*iws1);ln=t if t>ln else ln
         if ws2_pos:
          t=_ceil((-c2-1e-6)*iws2);lp=t if t>lp else lp;t=_floor((1e-6-c2)*iws2);hn=t if t<hn else hn
         else:
          t=_floor((-c2-1e-6)*iws2);hp=t if t<hp else hp;t=_ceil((1e-6-c2)*iws2);ln=t if t>ln else ln
         if lp<=hp:
          if ln<=hn:v0r=((lp if lp<ln else ln,hp if hp>hn else hn),)if(lp<=hn+1 and ln<=hp+1)else(((lp,hp),(ln,hn))if lp<ln else((ln,hn),(lp,hp)))
          else:v0r=((lp,hp),)
         elif ln<=hn:v0r=((ln,hn),)
         else:continue
        else:v0r=((lo0,hi0),)
       else:v0r=((lo0,hi0),)
       c=None;ec=None
       for ra,rb in v0r:
        for v0 in range(ra,rb+1):
         if az0 and v0==0:continue
         d0=r00*v0+sh0;r0=g-d0*d0
         if r0<-1e-6:continue
         if wedge and(c1+v0*ws1)*(c2+v0*ws2)<0.0:continue
         if use_fv:
          if ec is None:
           if eb is None:
            if ea is None:
             if ev4 is None:
              if ev5 is None:ev5=[_sp(t,c_hi)for t in et5]
              ev4=_ax(ev5,v4c,em4)
             ea=_ax(ev4,v3c,em3)
            eb=_ax(ea,v2c,em2)
           ec=_ax(eb,v1,em1);c00,c01,c02,c03,c04,c05,c06,c07,c08,c09,c0a,c0b,c0c,c0d,c0e,c0f=ec
          if v0==0:ar0,ai0,br0,bi0,ar1,ai1,br1,bi1,ar2,ai2,br2,bi2,ar3,ai3,br3,bi3=c00,c01,c02,c03,c04,c05,c06,c07,c08,c09,c0a,c0b,c0c,c0d,c0e,c0f
          else:ar0=c00+v0*m00;ai0=c01+v0*m01;br0=c02+v0*m02;bi0=c03+v0*m03;ar1=c04+v0*m04;ai1=c05+v0*m05;br1=c06+v0*m06;bi1=c07+v0*m07;ar2=c08+v0*m08;ai2=c09+v0*m09;br2=c0a+v0*m0a;bi2=c0b+v0*m0b;ar3=c0c+v0*m0c;ai3=c0d+v0*m0d;br3=c0e+v0*m0e;bi3=c0f+v0*m0f
          xa0=ar0*ar0+ai0*ai0;xb0=br0*br0+bi0*bi0;xa1=ar1*ar1+ai1*ai1;xb1=br1*br1+bi1*bi1;xa2=ar2*ar2+ai2*ai2;xb2=br2*br2+bi2*bi2;xa3=ar3*ar3+ai3*ai3;xb3=br3*br3+bi3*bi3
          if xa0+xa1+xa2+xa3<0.5 or xb0+xb1+xb2+xb3<0.5:continue
          vv=None
          if r0<2.0:
           if c is None:
            if b is None:
             if a is None:
              if v4 is None:
               if v5 is None:v5=[_sp(t,c_hi)for t in bt5]
               v4=_ax(v5,v4c,bm4)
              a=_ax(v4,v3c,bm3)
             b=_ax(a,v2c,bm2)
            c=_ax(b,v1,bm1)
           vv=_ax(c,v0,bm0)
           if _cm_ip16(vv,vv)>r2l:continue
          pts_ref[0]+=1;x0=xa0+xb0;x1=xa1+xb1;x2=xa2+xb2;x3=xa3+xb3;t2=x0+x1+x2+x3;thr=t2-1e-7*t2
          if not(f00*x0+f01*x1+f02*x2+f03*x3>=thr and f10*x0+f11*x1+f12*x2+f13*x3>=thr and f20*x0+f21*x1+f22*x2+f23*x3>=thr and f30*x0+f31*x1+f32*x2+f33*x3>=thr and f40*x0+f41*x1+f42*x2+f43*x3>=thr and f50*x0+f51*x1+f52*x2+f53*x3>=thr and f60*x0+f61*x1+f62*x2+f63*x3>=thr and f70*x0+f71*x1+f72*x2+f73*x3>=thr and f80*x0+f81*x1+f82*x2+f83*x3>=thr and f90*x0+f91*x1+f92*x2+f93*x3>=thr):continue
          if vv is None:
           if c is None:
            if b is None:
             if a is None:
              if v4 is None:
               if v5 is None:v5=[_sp(t,c_hi)for t in bt5]
               v4=_ax(v5,v4c,bm4)
              a=_ax(v4,v3c,bm3)
             b=_ax(a,v2c,bm2)
            c=_ax(b,v1,bm1)
           vv=_ax(c,v0,bm0)
          if on_vec(vv):return True
          continue
         if c is None:
          if b is None:
           if a is None:
            if v4 is None:
             if v5 is None:v5=tuple(_sp(t,c_hi)for t in bt5)
             v4=_ax(v5,v4c,bm4)
            a=_ax(v4,v3c,bm3)
           b=_ax(a,v2c,bm2)
          c=_ax(b,v1,bm1)
         vv=_ax(c,v0,bm0)
         if r0<2.0 and _cm_ip16(vv,vv)>r2l:continue
         if on_vec(vv):return True
   return False
  if wedge:
   z1k=z1[k];z2k=z2[k];a1p=a1[k-1];a2p=a2[k-1]
   for v in range(lo,hi+1):
    d=rk0*v+sh;nrem=rem-d*d
    if nrem<-1e-6:continue
    nr=nrem if nrem>0.0 else 0.0;sr=_sqrt(nr);nl1=l1+z1k*d;nl2=l2+z2k*d;t1=a1p*sr+1e-5;t2=a2p*sr+1e-5
    if not((nl1+t1>=0.0 and nl2+t2>=0.0)or(nl1-t1<=0.0 and nl2-t2<=0.0)):continue
    cc[k]=v
    if rec(k-1,nr,all_z and v==0,nl1,nl2):cc[k]=0;return True
  else:
   for v in range(lo,hi+1):
    d=rk0*v+sh;nrem=rem-d*d
    if nrem<-1e-6:continue
    cc[k]=v
    if rec(k-1,nrem if nrem>0.0 else 0.0,all_z and v==0,0.0,0.0):cc[k]=0;return True
  cc[k]=0;return False
 rec(15,float(r2l)+0.5,True,0.0,0.0)
def _ng24_q(a3,b3,sd,q0,mul_z):
 x0,x1,x2,x3,x4,x5,x6,x7=b3;n=abs(_fast_norm_q15((a3[0]+x0-x3-x4-x5,a3[1]+x1+x3-x6,a3[2]+x2+x4-x7,a3[3]-x4,a3[4]+x3+x4,a3[5]+x0-x3,a3[6]+x1-x4,a3[7]+x2+x3+x4),mul_z))
 return(0 if n%q0 else n//q0)if sd==0 else n
def _nf24_q(a3,b3,sd,q0,mul_z):
 x0,x1,x2,x3,x4,x5,x6,x7=b3;n=abs(_fast_norm_q15((a3[0]-2*x0+x3+x4+x5,a3[1]-2*x1-x3+x6,a3[2]-2*x2-x4+x7,a3[3]-x3+x4,a3[4]-x3-2*x4,a3[5]-x0+x3-x5,a3[6]-x1+x4-x6,a3[7]-x2-x3-x4-x7),mul_z))
 return(0 if n%q0 else n//q0)if sd==1 else n
def _scan_e16_strict(V,DS,sd,q0,s0,t0,r2l,mf,mg,af,ag,miss_fns=None,b_nb=B_NB,target_child=None,want_c2=None):
 mul_z,isp,sq=V._mul_z,V._is_prime,V._sqr_z;_gcd=math.gcd;_l2=math.log2;_ceil=math.ceil;_sfb=_strip_fb;_fnq=_fast_norm_q15;B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];get_mf,get_mg=miss_fns if miss_fns is not None else(None,None);ss_tau=DS.ss_lower2_tau if get_mf is not None else None;ssf_c,ssg_c={},{};seen=set();st=[0,0,0,0.0,0.0,None]
 def _on(vv):
  aa,bb=vv[:8],vv[8:]
  if not any(aa)or not any(bb):return False
  a3=mul_z(sq(aa),aa);b3=mul_z(sq(bb),bb);ng=_ng24_q(a3,b3,sd,q0,mul_z)
  if ng==0:return False
  if target_child is not None:
   ts,tq,ts0,tt0=target_child
   if ts==0 and ng%tq!=0:return False
   nf=_nf24_q(a3,b3,sd,q0,mul_z)
   if nf==0 or(ts==1 and nf%tq!=0)or(nf,ng)in seen:return False
   seen.add((nf,ng));na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
   if na==0 or nb==0 or _gcd(na,nb)!=1:return False
   okg,lpg=_check_2win_strict(_sfb(ng),q0,isp,b_nb=q0-1)
   if not okg:return False
   okf,lpf=_check_2win_strict(_sfb(nf),q0,isp,b_nb=q0-1)
   if not okf or _hits_missing_fb(aa,bb,nf,ng,mf,mg):return False
   if _find_deg1_child24(ts,tq,aa,bb,isp)==target_child:assert all(p<q0 for p in lpf+lpg);st[5]=(list(aa),list(bb),nf,ng,lpf,lpg);return True
   return False
  if get_mf is None:
   a=_sfb(ng)
   if a>T_LIM:return False
   nf=_nf24_q(a3,b3,sd,q0,mul_z)
   if nf==0 or(nf,ng)in seen:return False
   seen.add((nf,ng));b=_sfb(nf)
   if b>T_LIM:return False
   na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
   if na==0 or nb==0 or _gcd(na,nb)!=1:return False
  else:
   nf=_nf24_q(a3,b3,sd,q0,mul_z)
   if nf==0 or(nf,ng)in seen:return False
   seen.add((nf,ng));na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
   if na==0 or nb==0 or _gcd(na,nb)!=1:return False
   bf=_ceil(2.0*_l2(nf))*0.5;bg=_ceil(2.0*_l2(ng))*0.5
   if bf not in ssf_c:ssf_c[bf]=ss_tau(bf,float(LB_T),float(NB_T),MU_IA,KA_T,KB_T,MU_MESH,af,float(T_BITS))
   if bg not in ssg_c:ssg_c[bg]=ss_tau(bg,float(LB_T),float(NB_T),MU_IA,KA_T,KB_T,MU_MESH,ag,float(T_BITS))
   pp=ssf_c[bf]*ssg_c[bg];st[3]+=pp;st[4]+=pp*max(0.0,1.0-get_mf(bf)-get_mg(bg));a=_sfb(ng);b=_sfb(nf)
   if a>T_LIM or b>T_LIM:return False
  st[2]+=1;okg,lpg=_check_2win_strict(a,q0,isp,b_nb=b_nb)
  if not okg:return False
  okf,lpf=_check_2win_strict(b,q0,isp,b_nb=b_nb)
  if not okf:return False
  assert all(p<q0 and p<=b_nb for p in lpf+lpg);st[0]+=1
  if not _hits_missing_fb(aa,bb,nf,ng,mf,mg):
   st[1]+=1
   if want_c2 is not None:
    if st[5]is None and want_c2[1]in(lpf if want_c2[0]==1 else lpg)and _find_deg1_child24(want_c2[0],want_c2[1],aa,bb,isp)==want_c2:st[5]=(list(aa),list(bb),nf,ng,lpf,lpg)
   elif st[5]is None:st[5]=(list(aa),list(bb),nf,ng,lpf,lpg)
  return False
 _fp_enum(B,r2l,_on,wedge=True);return tuple(st)
def _orb(g,q,s,t):w=pow(s,5,q);s2=(s*s)%q;s4=(s2*s2)%q;s7=(s4*s2*s)%q;b=(s7*s4*s2)%q;tw=(t*w)%q;a=(tw*w)%q;return(g,(q,min(s,s7,s4,b),min(t,tw,a)))
def _scan_k2_exact(V,sd,q0,s0,t0,r2l,b_nb,mf,mg,stop_at2=True):
 mul_z,isp,sq=V._mul_z,V._is_prime,V._sqr_z;B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];seen=set();rels=[];st=[0,0]
 def _on(vv):
  aa,bb=vv[:8],vv[8:]
  if not any(aa)or not any(bb):return False
  st[1]+=1
  if st[0]>=2:return False
  a3=mul_z(sq(aa),aa);b3=mul_z(sq(bb),bb);ng=_ng24_q(a3,b3,sd,q0,mul_z)
  if ng==0:return False
  b=_strip_fb(ng)
  if b>T_LIM:return False
  okg,lpg=_check_2win_strict(b,q0,isp,b_nb=b_nb)
  if not okg:return False
  nf=_nf24_q(a3,b3,sd,q0,mul_z)
  if nf==0 or(nf,ng)in seen:return False
  seen.add((nf,ng));c=_strip_fb(nf)
  if c>T_LIM:return False
  okf,lpf=_check_2win_strict(c,q0,isp,b_nb=b_nb)
  if not okf:return False
  na=abs(_fast_norm_q15(aa,mul_z));nb=abs(_fast_norm_q15(bb,mul_z))
  if na==0 or nb==0 or math.gcd(na,nb)!=1 or _hits_missing_fb(aa,bb,nf,ng,mf,mg):return False
  chs=[];lps_s=set()
  for cs,lps in((1,lpf),(0,lpg)):
   for qc in lps:
    if qc>B_FB:
     ch=_find_deg1_child24(cs,qc,aa,bb,isp)
     if ch is None:return False
     chs.append(ch);lps_s.add(_orb(*ch))
  if len(rels)<2:rels.append((lps_s,chs))
  st[0]+=1;return bool(stop_at2 and st[0]>=2)
 _fp_enum(B,r2l,_on,wedge=True)
 if st[0]<2:return("lt2",st[0],st[1],rels)
 return("overlap_abort"if(rels[0][0]&rels[1][0])else"disjoint_ok",st[0],st[1],rels)
def _replay_sib_parent(V,sd,q_p,s_p,t_p,r2l,cr_child,mf,mg):
 e,nr,_,a=_scan_k2_exact(V,sd,q_p,s_p,t_p,r2l,B_NB,mf,mg,stop_at2=True)
 if e!="disjoint_ok":return(e,sorted(a[0][0]&a[1][0])if e=="overlap_abort"else[])
 assert len(a)==2 and not(a[0][0]&a[1][0])and len(a[0][1])>=1 and len(a[1][1])>=1;fs=[];f=[];d=[];c=[];k=b=0
 for _,l in a:
  rf=h=g=0;i=False
  for cs,qc,sc,tc in l:
   assert qc<q_p;j,_,np,_=_scan_k2_exact(V,cs,qc,sc,tc,_r2_for_cr(qc,cr_child),min(B_NB,qc-1),mf,mg,stop_at2=False);h+=np
   if not i:g+=np
   if j!="disjoint_ok":
    rf=1;i=True
    if j=="overlap_abort":k+=1
    else:b+=1
  fs.append(rf);f.append(len(l));d.append(h);c.append(g)
 return("disjoint_ok",f[0],f[1],fs[0],fs[1],d[0],d[1],c[0],c[1],b,k)
def _scan_e16_deg32_24(V,sd,q0,s0,t0,r2l,lp_max):
 mul15,isp,sqr15=V._mul_z,V._is_prime,V._sqr_z;fnq=_fast_norm_q15;W1,W2=V._YPOW[5],V._YPOW[10];assert lp_max<q0
 def _sm32(n):
  if n<=1:return True
  g=math.gcd(n,_P_SM32)
  while g>1:n//=g;g=math.gcd(n,g)
  if n==1:return True
  st=[n]
  while st:
   v=st.pop()
   if v==1:continue
   if isp(v):
    if v>lp_max:return False
    continue
   d=_brent(v)
   if d<=1 or d>=v:return False
   st.append(d);st.append(v//d)
  return True
 B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];seen=set();cnt=[0,0]
 def _on(vv):
  aa,bb=vv[:8],vv[8:]
  if not any(aa)or not any(bb):return False
  a2=sqr15(aa);a3=mul15(a2,aa);a4=sqr15(a2);b2=sqr15(bb);b3=mul15(b2,bb);b4=sqr15(b2);w2b3=mul15(W2,b3);ng=abs(fnq([a3[i]+w2b3[i]for i in range(8)],mul15))
  if sd==0:
   if ng%q0:return False
   ng//=q0
  if ng==0:return False
  ab3=mul15(aa,b3);wb4=mul15(W1,b4);nf=abs(fnq([a4[i]+ab3[i]+wb4[i]for i in range(8)],mul15))
  if sd==1:
   if nf%q0:return False
   nf//=q0
  if nf==0 or(nf,ng)in seen:return False
  seen.add((nf,ng));cnt[1]+=1;na=abs(fnq(aa,mul15));nb=abs(fnq(bb,mul15))
  if na and nb and math.gcd(na,nb)==1 and _sm32(ng)and _sm32(nf):cnt[0]+=1
  return False
 _fp_enum(B,r2l,_on,wedge=True);return cnt[0],cnt[1]
def _scan_prodmu_fvor(V,DX,facets,sd,q0,s0,t0,r2l,nA,nB,kA,kB,mf,mg):
 e=1<<nA;b_nb=1<<nB;b_nb2=b_nb*b_nb;assert b_nb<q0 and nA==18 and kB in(1,2)and len(facets)==10;mul_z,_isp0,sq=V._mul_z,V._is_prime,V._sqr_z;_ic={}
 def isp(x):
  if x<=524288:return _isp0(x)
  r=_ic.get(x)
  if r is None:r=_isp0(x);_ic[x]=r
  return r
 n=math.gcd;_sfb=_strip_fb;f=_fast_norm_q15;s,q,p,o=DX._Z15_R;w,v,u,t=DX._Z15_I;B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];a=1-sd;nfn1=_nf24_q if a==1 else _ng24_q;k=_ng24_q if a==1 else _nf24_q;j=_get_p_f24 if a==1 else _get_p_g24;i=_get_p_g24 if a==1 else _get_p_f24;c1=[];c1a=c1.append;h=[0]
 def _on(vv):
  aa,bb=vv[:8],vv[8:];a3=mul_z(sq(aa),aa);b3=mul_z(sq(bb),bb);n1=nfn1(a3,b3,sd,q0,mul_z)
  if n1==0:return False
  c1a((aa,bb,a3,b3,n1,_sfb(n1)));return False
 _fp_enum(B,r2l,_on,wedge=True,t_lim=_T30,reorder_wedge=True,fvor=(s,q,p,o,w,v,u,t,facets,h))
 def _pre_kb(rem):
  if rem==1:return True
  if rem<=b_nb:return rem<q0 and isp(rem)
  return kB==2 and rem<=b_nb2 and not isp(rem)
 def _split_kb(rem):
  if rem<=b_nb:return True
  d=_brent(rem,rmax=2048,mb=128)
  if d<=1 or d==rem:return False
  p1,p2=d,rem//d;return p1<=b_nb and p2<=b_nb and p1<q0 and p2<q0 and isp(p1)and isp(p2)
 g=_strip_p18([c[5]for c in c1],b_nb,q0,isp,j);c2=[];C=c2.append;b=set()
 for(aa,bb,a3,b3,n1,o1),r1 in zip(c1,g):
  if not _pre_kb(r1):continue
  n2=k(a3,b3,sd,q0,mul_z)
  if n2==0:continue
  nf,ng=(n1,n2)if a==1 else(n2,n1)
  if(nf,ng)in b:continue
  b.add((nf,ng));C((aa,bb,nf,ng,_sfb(n2),o1,r1))
 del c1,g;y=_strip_p18([c[4]for c in c2],b_nb,q0,isp,i);mr=m2=m=l=0
 for(aa,bb,nf,ng,o2,o1,r1),r2 in zip(c2,y):
  if not _pre_kb(r2):continue
  na=abs(f(aa,mul_z));nb=abs(f(bb,mul_z))
  if na==0 or nb==0 or n(na,nb)!=1:continue
  if not(_chk_kA(o1,r1,e,kA,q0,isp,2048,32)and _chk_kA(o2,r2,e,kA,q0,isp,2048,32)):continue
  if not(_split_kb(r1)and _split_kb(r2)if r1<=r2 else _split_kb(r2)and _split_kb(r1)):continue
  mr+=1
  if not _hits_missing_fb(aa,bb,nf,ng,mf,mg):
   m2+=1;A,z=(o1,o2)if a==1 else(o2,o1)
   if A>1:m+=1
   if z>1:l+=1
 return mr,m2,h[0],m,l
def _is_oh_coprime(aa,bb,na,nb,isp,ng_full=0):
 g=math.gcd(na,nb,ng_full)if ng_full else math.gcd(na,nb)
 if g==1:return True
 ps=set();st=[g]
 while st:
  v=st.pop()
  if v<=1:continue
  if isp(v):ps.add(v)
  else:
   d=_brent(v,rmax=4096,mb=32)
   if 1<d<v:st.append(d);st.append(v//d)
   else:return False
 return all(len(_pgcd_mod(_pgcd_mod(_PHI15,aa,p),bb,p))<=1 for p in ps)
def _scan_b16_deg72_24(V,sd,q0,s0,t0,mf72,mg72):
 mul_z,sq,_isp0=V._mul_z,V._sqr_z,V._is_prime;_ic={}
 def isp(x):
  if x<=524288:return _isp0(x)
  r=_ic.get(x)
  if r is None:r=_isp0(x);_ic[x]=r
  return r
 _sfb=_strip_fb;_fnq=_fast_norm_q15;B_NA=1<<18;B_NB=1<<32;Q_INF=1<<60;T_G=1<<56;T_F=1<<120;B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];Ra=[tuple(B[i][:8])for i in range(16)]+[tuple(-x for x in B[i][:8])for i in range(16)];Rb=[tuple(B[i][8:])for i in range(16)]+[tuple(-x for x in B[i][8:])for i in range(16)];gcands=[];gapp=gcands.append;ag=[];fapp=ag.append;seen=set()
 def _flush():
  if not gcands:return
  gr=_strip_p18([c[5]for c in gcands],B_NB,Q_INF,isp,lambda _m:_get_p_g72())
  for(aa,bb,a3,b3,ng,sg),rg in zip(gcands,gr):
   if not(rg==1 or(rg<=B_NB and isp(rg))):continue
   na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
   if na==0 or nb==0 or not _is_oh_coprime(aa,bb,na,nb,isp,ng*q0 if sd==0 else ng):continue
   x0,x1,x2,x3,x4,x5,x6,x7=b3;s1=mul_z(a3,(a3[0]+x0-x3-x4-x5,a3[1]+x1+x3-x6,a3[2]+x2+x4-x7,a3[3]-x4,a3[4]+x3+x4,a3[5]+x0-x3,a3[6]+x1-x4,a3[7]+x2+x3+x4));b6=sq(b3);s2=mul_z(a3,(s1[0]+b6[0],s1[1]+b6[1],s1[2]+b6[2],s1[3]+b6[3],s1[4]+b6[4],s1[5]+b6[5],s1[6]+b6[6],s1[7]+b6[7]));y0,y1,y2,y3,y4,y5,y6,y7=mul_z(b6,b3);nf=abs(_fnq((s2[0]+y3+y4+y5,s2[1]-y3+y6,s2[2]-y4+y7,s2[3]+y3+y4,s2[4]-y3,s2[5]-y0+y3+y5,s2[6]-y1+y4+y6,s2[7]-y2-y3-y4+y7)))
   if sd==1:
    if nf%q0:continue
    nf//=q0
   if nf==0 or(nf,ng)in seen:continue
   seen.add((nf,ng));sf=_sfb(nf)
   if sf>T_F:continue
   fapp((aa,bb,nf,ng,sf,sg,rg))
  gcands.clear()
 def _add(aa,bb):
  if not(aa[0]or aa[1]or aa[2]or aa[3]or aa[4]or aa[5]or aa[6]or aa[7])or not(bb[0]or bb[1]or bb[2]or bb[3]or bb[4]or bb[5]or bb[6]or bb[7]):return
  a3=mul_z(sq(aa),aa);b3=mul_z(sq(bb),bb);x0,x1,x2,x3,x4,x5,x6,x7=b3;ng=abs(_fnq((a3[0]+5*(-x0+x3+x4+x5),a3[1]+5*(-x1-x3+x6),a3[2]+5*(-x2-x4+x7),a3[3]+5*x4,a3[4]+5*(-x3-x4),a3[5]+5*(-x0+x3),a3[6]+5*(-x1+x4),a3[7]+5*(-x2-x3-x4))))
  if sd==0:
   if ng%q0:return
   ng//=q0
  if ng==0:return
  sg=_sfb(ng)
  if sg<=T_G:
   gapp((aa,bb,a3,b3,ng,sg))
   if len(gcands)>=4096:_flush()
 for i in range(16):
  ai,bi=Ra[i],Rb[i];_add(ai,bi);af,ae,ad,ac,ab,Z,Y,X=ai;W,U,T,S,R,Q,P,O=bi
  for j in range(i+1,16):
   for sj in(j,j+16):
    rj,bj=Ra[sj],Rb[sj];N,M,L,K,J,I,H,G=af+rj[0],ae+rj[1],ad+rj[2],ac+rj[3],ab+rj[4],Z+rj[5],Y+rj[6],X+rj[7];v,u,t,s,q,p,o,n=W+bj[0],U+bj[1],T+bj[2],S+bj[3],R+bj[4],Q+bj[5],P+bj[6],O+bj[7];_add((N,M,L,K,J,I,H,G),(v,u,t,s,q,p,o,n))
    for k in range(j+1,16):
     for sk in(k,k+16):
      rk,bk=Ra[sk],Rb[sk];F,E,D,C,A,z,y,w=N+rk[0],M+rk[1],L+rk[2],K+rk[3],J+rk[4],I+rk[5],H+rk[6],G+rk[7];m,h,g,f,e,d,b,a=v+bk[0],u+bk[1],t+bk[2],s+bk[3],q+bk[4],p+bk[5],o+bk[6],n+bk[7];_add((F,E,D,C,A,z,y,w),(m,h,g,f,e,d,b,a))
      for l in range(k+1,16):
       for sl in(l,l+16):rl,bl=Ra[sl],Rb[sl];_add((F+rl[0],E+rl[1],D+rl[2],C+rl[3],A+rl[4],z+rl[5],y+rl[6],w+rl[7]),(m+bl[0],h+bl[1],g+bl[2],f+bl[3],e+bl[4],d+bl[5],b+bl[6],a+bl[7]))
 _flush();fr=_strip_p18([c[4]for c in ag],B_NB,Q_INF,isp);mr=m2=0
 for(aa,bb,nf,ng,sf,sg,rg),rf in zip(ag,fr):
  if not(rf==1 or(rf<=B_NB and isp(rf))):continue
  if not(_chk_kA(sg,rg,B_NA,6,Q_INF,isp)and _chk_kA(sf,rf,B_NA,6,Q_INF,isp)):continue
  mr+=1
  if not _hits_missing_fb(aa,bb,nf,ng,mf72,mg72):m2+=1
 return mr,m2
def _decode_embedded_h5(b85_txt,V):
 c=lzma.decompress(base64.b85decode("".join(b85_txt.split())));f=struct.unpack_from("<8I",c,0);e=32;ps=[]
 for l in f:ps.append(c[e:e+l]);e+=l
 g=json.loads(ps[0].decode())
 def _ut(b,w):n=len(b)//w;return bytes(b[j*n+i]for i in range(n)for j in range(w))
 def _dec(b,w,fmt,fn):
  buf=_ut(b,w);out=[];pq=0
  for o in range(0,len(buf),w):v=struct.unpack_from(fmt,buf,o);pq+=v[1];out.append(fn(pq,v))
  return out
 g["rows_r1"]=_dec(ps[1],17,"<BIHHHHHH",lambda q,v:[v[0]&1,q,_phi15_roots(q)[(v[0]>>2)&7],_roots24(v[0]&1,q,_phi15_roots(q)[(v[0]>>2)&7])[(v[0]>>5)&3],(v[0]>>1)&1,v[2],v[3],v[4],v[5],v[6]/100.0,v[7]/100.0])
 d=lambda q,v:[v[0]&1,q,_phi15_roots(q)[(v[0]>>2)&7],_roots24(v[0]&1,q,_phi15_roots(q)[(v[0]>>2)&7])[(v[0]>>5)&3],(v[0]>>1)&1,v[2],v[3],v[4],v[5]]
 g["rows_r2"]=_dec(ps[2],13,"<BIHHHH",d);g["rows_pm"]=_dec(ps[3],13,"<BIHHHH",d)
 g["rows_sib"]=_dec(ps[4],19,"<BIHBBBBHHHH",lambda q,v:[v[0]&1,q,_phi15_roots(q)[(v[0]>>1)&7],_roots24(v[0]&1,q,_phi15_roots(q)[(v[0]>>1)&7])[(v[0]>>4)&3],*v[2:]])
 g["rows_deg32"]=_dec(ps[5],11,"<BIHHH",lambda q,v:[v[0]&1,q,_phi15_roots(q)[(v[0]>>1)&7],_roots32(v[0]&1,q,_phi15_roots(q)[(v[0]>>1)&7],V)[(v[0]>>4)&3],*v[2:]])
 g["rows_deg72"]=_dec(ps[6],11,"<BHHHHH",lambda q,v:[v[0]&1,q,_phi15_roots(q)[(v[0]>>1)&7],v[2],v[3],v[4],v[5]])
 mb=ps[7];ns=struct.unpack_from("<4H",mb,0);mo=8;ms=[]
 for h in ns:ms.append([list(struct.unpack_from("<HHH",mb,mo+6*i))for i in range(h)]);mo+=6*h
 g["miss_f_ideals"],g["miss_g_ideals"],g["deg72_meta"]["miss_f_ideals"],g["deg72_meta"]["miss_g_ideals"]=ms;ix=g["idx"]
 g["live_sib"]=[g["rows_sib"][i]for i in ix["sib"]];g["live_deg32"]=[g["rows_deg32"][i]for i in ix["d32"]];g["live_prodmu"]=[g["rows_pm"][i]for i in ix["pm"]];g["live_rung2"]=[g["rows_r2"][i]for i in ix["r2"]];g["live_deg72"]=[g["rows_deg72"][i]for i in ix["d72"]];g["live_hi"]=[dict(cr=4096,arm=a,rec=g["rows_r1"][i])for a,i in ix["hi"]];return g
def verify_q15_exact_strict_h5(b85_path,V_mod,DS_mod=None,full_replays=False,hi_replays=0,all_replays=False,facets=None,DX_mod=None,run_deg72_live=False,run_prodmu_live=False):
 t0=time.perf_counter()
 if DS_mod is None:DS_mod=getattr(V_mod,"DS",None)
 if DS_mod is None:import q15_descent16 as DS_mod
 if DX_mod is None:import q15_diag_extra as DX_mod
 e,mul_z,V=V_mod._is_prime,V_mod._mul_z,V_mod._norm_q15;assert((U_T-1)**2*(U_T**4-U_T**2+1))//3+U_T==P_T==7207 and U_T**4-U_T**2+1==R_T==601 and e(P_T)and e(R_T)and P_T%15==7 and pow(P_T,4,15)==1 and pow(P_T,2,15)!=1 and math.gcd(R_T,math.lcm(P_T**4-1,P_T**6-1))==1;assert P0_A%15==7 and pow(P0_A,4,15)==1 and pow(P0_A,2,15)!=1 and(P0_A**4-P0_A**2+1)%R0_A==0 and e(R0_A)and math.gcd(R0_A,math.lcm(P0_A**4-1,P0_A**6-1))==1 and(2*2+2+1)%P0_A==0 and(4-(2+2))%P0_A==0 and pow(4,(P0_A-1)//3,P0_A)!=1;ay,ax=[2,-1,1,0,-1,1,0,1],[1,0,-1,1,0,-1,1,0];assert _fast_norm_q15(ay,mul_z)==V(ay)and _fast_norm_q15(ax,mul_z)==V(ax);CF_A=[2+V_mod._W[i]if i==0 else V_mod._W[i]for i in range(8)]
 def _nfg24(aa,bb):a3=mul_z(V_mod._sqr_z(aa),aa);b3=mul_z(V_mod._sqr_z(bb),bb);cgb3=mul_z(V_mod._W2,b3);cfb3=mul_z(CF_A,b3);return abs(_fast_norm_q15([a3[i]-cfb3[i]for i in range(8)],mul_z)),abs(_fast_norm_q15([a3[i]-cgb3[i]for i in range(8)],mul_z))
 a5,a2=_nfg24(ay,ax);assert a5>0 and a2>0
 for ar in(1,7,4,13):
  sa,sb=[0]*8,[0]*8
  for j in range(8):
   pw=V_mod._YPOW[(ar*j)%15]
   for i in range(8):sa[i]+=ay[j]*pw[i];sb[i]+=ax[j]*pw[i]
  cb=sb
  for _ in range(3):assert _nfg24(sa,cb)==(a5,a2);cb=mul_z(cb,V_mod._W)
 a=_decode_embedded_h5(Path(b85_path).read_text()if b85_path is not None else _EMBEDDED_H5_STRICT_B85,V_mod);tw=a["tower"];assert tw["p0"]==P0_A and tw["r0"]==R0_A and tw["deg_f"]==24 and tw["deg_g"]==24 and tw["b_fb"]==B_FB and tw["nA"]==NA_T and tw["nB"]==NB_T and tw["kA"]==KA_T and tw["kB"]==KB_T and tw["q_min"]==Q_MIN and tw["all_factors_strictly_lt_q"]is True and tw["disjoint_non_nested_radii"]is True;fb=a["real_2core_fb"];assert fb["b_fb"]==B_FB and fb["rels_2core"]<=fb["rels_collected"]and fb["f_retained"]+fb["miss_f_count"]==fb["f_total"]and fb["g_retained"]+fb["miss_g_count"]==fb["g_total"];A,z=float(fb["alpha_f"]),float(fb["alpha_g"]);mf,mg=defaultdict(set),defaultdict(set)
 for bR,sd,aQ,mp in((24,1,a["miss_f_ideals"],mf),(24,0,a["miss_g_ideals"],mg)):
  for p,s,t in aQ:assert p<=B_FB;_verify_ideal(bR,sd,p,s,t,e);mp[p].add((s,t))
 assert sum(len(v)for v in mf.values())==fb["miss_f_count"]and sum(len(v)for v in mg.values())==fb["miss_g_count"];K=_miss_kappa_tables(DS_mod,mf,mg);F0_c,KEX_c,aI,E=float(DS_mod.P.CANTELLI_F0),float(DS_mod.P.CANTELLI_KEX),int(DS_mod.P.K_BACKTRACK),float(DS_mod.P.C_CORR);assert F0_c==2.5 and KEX_c==0.009 and aI==2 and E==2.0
 _cp95=lambda n,s=1e5:math.ceil((1.0-0.05**(1.0/float(n)))*s)/s
 def _raw_arm(xs,sid,mus=None):
  n=len(xs);df=n-1;inv_n=1.0/n;inv_dfb=float(n)/(df*df);mn=sum(xs)*inv_n;vr=sum((x-mn)**2 for x in xs)/df;ub=F0_c*mn+KEX_c*mn*mn;rb=random.Random(20261212+sid);_sum=sum;_px=tuple(x|((x*x)<<24)for x in xs);M24=(1<<24)-1;B=2000;bk=[];br=[];_big=rb.choices(_px,k=B*n)
  for _bi in range(0,B*n,n):acc=_sum(_big[_bi:_bi+n]);s1=acc&M24;s2=acc>>24;sm=s1*inv_n;sv=(s2-n*sm*sm)*inv_dfb;bk.append(max(0.0,(sv-sm)/(sm*sm)));br.append(sv/(F0_c*sm+KEX_c*sm*sm))
  bk.sort();br.sort();nl2=sum(1 for x in xs if x<2);assert nl2==0
  d=dict(n=n,min=min(xs),max=max(xs),mean=round(mn,2),var_raw=round(vr,3),fano_raw=round(vr/mn,3),k_hat_raw=round(max(0.0,(vr-mn)/(mn*mn)),5),var_raw_over_vh5=round(vr/ub,4),var_raw_over_quad_only=round(vr/(KEX_c*mn*mn),4),approx_boot95_k_hat=round(bk[int(0.95*B)],5),approx_boot95_var_over_vh5=round(br[int(0.95*B)],4),n_zero=sum(1 for x in xs if x==0),n_lt_2=nl2,exact_cp95_p_lt2_ub=_cp95(n))
  if mus is not None:b=sum(mus)/n;d.update(mu_pred_mean=round(b,2),obs_over_mu_pred=round(mn/b,4),cantelli_p_lt2_sum=round(sum((F0_c/m+KEX_c)/(F0_c/m+KEX_c+(1.0-1.0/m)**2)if m>1.0 else 1.0 for m in mus),2))
  return d
 P={};u={};l={};bs=0;h,c=a["r2_meta"],a["pm_meta"]
 for aV,cr,bU,au,aS,a7,a6,bm,bl,aw in(("4096",4096,a["rows_r1"],Q_MIN,B_NB,NA_T,NB_T,KA_T,KB_T,True),("12288",int(h["cr"]),a["rows_r2"],1<<int(h["qb"]),1<<int(h["nB"]),int(h["nA"]),int(h["nB"]),int(h["kA"]),int(h["kB"]),False),("26624",int(c["cr"]),a["rows_pm"],1<<int(c["qb"]),1<<int(c["nB"]),int(c["nA"]),int(c["nB"]),int(c["kA"]),int(c["kB"]),False)):
  F=set()
  for r in bU:
   g,q,s,t,aq,aW,bO,bP,sv=r[:9];assert q>=au>aS>B_FB and aq in(0,1)and 2<=bP<=bO<=sv;_verify_ideal(24,g,q,s,t,e);F.add(_orb(g,q,s,t));u[(cr,g,q,s,t)]=r
  assert len(bU)==200 and len(F)==200;l[cr]=F;b6={"f_ctrl":[r for r in bU if r[0]==1 and r[4]==0],"f_d1":[r for r in bU if r[0]==1 and r[4]==1],"g_ctrl":[r for r in bU if r[0]==0 and r[4]==0],"g_d1":[r for r in bU if r[0]==0 and r[4]==1]};assert all(len(v)==50 for v in b6.values());bT={}
  for k,v in b6.items():bs+=1;bT[k]=_raw_arm([r[7]for r in v],bs,[r[10]for r in v]if aw else None)
  P[aV]=dict(C_R=cr,n_orbits=200,nA=a7,nB=a6,kA=bm,kB=bl,all_factors_strictly_lt_q=True,q_band=[min(r[1]for r in bU),max(r[1]for r in bU)],n_lt_2_2core=0,exact_cp95_p_lt2_ub=_cp95(200),overall_mean_2core=round(sum(r[7]for r in bU)/200.0,2),overall_mean_raw=round(sum(r[6]for r in bU)/200.0,2),min_arm_mean=min(s["mean"]for s in bT.values()),max_fano_raw=max(s["fano_raw"]for s in bT.values()),max_k_hat_raw=max(s["k_hat_raw"]for s in bT.values()),max_approx_boot95_k_hat=max(s["approx_boot95_k_hat"]for s in bT.values()),max_var_raw_over_vh5=max(s["var_raw_over_vh5"]for s in bT.values()),max_approx_boot95_var_over_vh5=max(s["approx_boot95_var_over_vh5"]for s in bT.values()),max_var_raw_over_quad_only=max(s["var_raw_over_quad_only"]for s in bT.values()),arms_2core=bT)
 assert not(l[4096]&l[12288])and not(l[4096]&l[26624])and not(l[12288]&l[26624])and P["4096"]["q_band"][1]<P["26624"]["q_band"][0]and P["26624"]["q_band"][1]<P["12288"]["q_band"][0]
 assert P["4096"]["max_var_raw_over_vh5"]<=0.50 and P["4096"]["max_approx_boot95_var_over_vh5"]<0.70 and P["12288"]["min_arm_mean"]>=230.0 and P["12288"]["max_approx_boot95_k_hat"]<0.0030 and P["12288"]["max_var_raw_over_vh5"]<=0.26 and P["26624"]["overall_mean_2core"]>=600.0 and P["26624"]["min_arm_mean"]>=595.0 and P["26624"]["max_k_hat_raw"]<=0.0005 and P["26624"]["max_approx_boot95_k_hat"]<=0.0012<KEX_c and P["26624"]["max_var_raw_over_quad_only"]<=0.25 and P["26624"]["max_var_raw_over_vh5"]<=0.16 and P["26624"]["max_approx_boot95_var_over_vh5"]<=0.22
 o=all(P["4096"][k]>P["12288"][k]>P["26624"][k]for k in("max_k_hat_raw","max_approx_boot95_k_hat","max_var_raw_over_vh5"));assert o
 sm=a["sib_meta"];srecs=a["rows_sib"];I=set();J={}
 for ps in srecs:
  g,q,s,t,aW,bM,bL,f1,f2,bE,bD,bC,bB=ps;assert Q_MIN<q<P["4096"]["q_band"][0]and bM>=1 and bL>=1 and f1 in(0,1)and f2 in(0,1)and bE>=bC>0 and bD>=bB>0;_verify_ideal(24,g,q,s,t,e);I.add(_orb(g,q,s,t));J[(g,q,s,t)]=ps
 assert len(srecs)==120 and len(I)==120 and not(I&(l[4096]|l[12288]|l[26624]))and int(sm["n_parents_scanned"])==int(sm["n_parent_lt2"])+int(sm["n_parent_overlap_abort"])+int(sm["n_parent_zero_lp"])+120 and int(sm["n_child_total"])==sum(r[5]+r[6]for r in srecs);W=120;bq=sum(r[7]for r in srecs);bp=sum(r[8]for r in srecs);ad=sum(1 for r in srecs if r[7]and r[8]);G=(bq+bp)/(2.0*W);T=ad/float(W);ac=G*G;w=T/ac
 def _wr(i1,i2):m1=sum(r[i1]for r in srecs)/W;m2=sum(r[i2]for r in srecs)/W;fs=[r[i2]for r in srecs if r[7]];mf_=sum(fs)/len(fs);return m1,m2,mf_,mf_/m1,mf_/m2
 bi,bh,aP,ag,aL=_wr(5,6);bc,ba,aO,ae,aK=_wr(9,10);a9,a8,aN,ab,aJ=_wr(11,12);bI=random.Random(20261299);_sum=sum;b5=[];b4=[];b2=[];b1=[];bt=tuple((r[7]+r[8])|(r[5]<<24)|(r[9]<<48)|(r[11]<<72)|(r[7]<<96)|((r[8]if r[7]else 0)<<120)|((r[6]if r[7]else 0)<<144)|((r[10]if r[7]else 0)<<168)|((r[12]if r[7]else 0)<<192)for r in srecs);M24=(1<<24)-1;iW=1.0/W;bQ=0.5*iW;_bs=bI.choices(bt,k=2000*W)
 for _bi in range(0,2000*W,W):
  acc=_sum(_bs[_bi:_bi+W]);sf=acc&M24;s5=(acc>>24)&M24;s9=(acc>>48)&M24;bG=(acc>>72)&M24;a4=(acc>>96)&M24;sb=(acc>>120)&M24;s6=(acc>>144)&M24;bH=(acc>>168)&M24;bF=acc>>192
  if sf:pf=sf*bQ;b5.append((sb*iW)/(pf*pf))
  if a4:kf=W/a4;b4.append((s6/s5)*kf);b2.append((bH/s9)*kf);b1.append((bF/bG)*kf)
 aF,an,am,al=[sorted(x)[int(0.95*len(x))]for x in(b5,b4,b2,b1)];assert 0.30<=G<=0.60 and w<1.15 and aF<1.30<E and ag<1.20 and an<1.30<E and ae<1.20 and am<1.30<E and ab<1.20 and al<1.30<E
 U=dict(scope="pairwise_k2_depth1_exact_prod_abort_on_overlap",overlap_key_mode="exact_c12_ideal_orbit",exact_prod_abort_on_overlap_rule=True,child_fail_rule="m_usable_lt2_or_first2_overlap",n_parents_scanned=int(sm["n_parents_scanned"]),n_parent_lt2=int(sm["n_parent_lt2"]),n_parent_overlap_abort=int(sm["n_parent_overlap_abort"]),n_parent_zero_lp=int(sm["n_parent_zero_lp"]),n_parents=W,n_child_total=int(sm["n_child_total"]),n_child_fail_lt2=int(sm["n_child_fail_lt2"]),n_child_fail_ov=int(sm["n_child_fail_ov"]),q_band=[min(r[1]for r in srecs),max(r[1]for r in srecs)],C_R_child=int(sm["cr_child"]),f1_fail=bq,f2_fail=bp,both_fail=ad,p_rel=round(G,4),p_both=round(T,4),p_indep=round(ac,4),C_corr_fail_emp=round(w,4),approx_boot95_c_corr_fail=round(aF,4),mean_nc1=round(bi,4),mean_nc2=round(bh,4),mean_nc2_given_f1=round(aP,4),C_corr_work_nc_emp=round(ag,4),approx_boot95_c_corr_work_nc=round(an,4),work_nc_cond_over_uncond_r2=round(aL,4),mean_wfull1=round(bc,2),mean_wfull2=round(ba,2),mean_wfull2_given_f1=round(aO,2),C_corr_work_full_emp=round(ae,4),approx_boot95_c_corr_work_full=round(am,4),work_full_cond_over_uncond_r2=round(aK,4),mean_wstop1=round(a9,2),mean_wstop2=round(a8,2),mean_wstop2_given_f1=round(aN,2),C_corr_work_stop_emp=round(ab,4),approx_boot95_c_corr_work_stop=round(al,4),work_stop_cond_over_uncond_r2=round(aJ,4),C_corr_charged=E)
 y=a["deg32_meta"];aB=int(y["lp_max"]);bX=a["rows_deg32"];Z=set();L={}
 for ps in bX:
  g,q,s,t,aW,bN,a1=ps;assert q>aB and y["q_band"][0]<=q<=y["q_band"][1]and 8<=bN<=a1;_verify_ideal(32,g,q,s,t,e);Z.add(_orb(g,q,s,t));L[(g,q,s,t)]=ps
 assert len(bX)==100 and len(Z)==100;aj=[r[5]for r in bX if r[0]==1];ai=[r[5]for r in bX if r[0]==0];assert len(aj)==50 and len(ai)==50;N=_raw_arm(aj,101);M=_raw_arm(ai,102);assert N["fano_raw"]<=1.0 and M["fano_raw"]<=1.0 and N["k_hat_raw"]==0.0 and M["k_hat_raw"]==0.0 and max(N["var_raw_over_vh5"],M["var_raw_over_vh5"])<=0.40 and max(N["approx_boot95_var_over_vh5"],M["approx_boot95_var_over_vh5"])<0.55;Q=dict(tower=y["tower"],C_R=int(y["C_R"]),n_orbits=100,q_band=[min(r[1]for r in bX),max(r[1]for r in bX)],all_factors_strictly_lt_q=True,n_lt_2=0,exact_cp95_p_lt2_ub=_cp95(100),f4_32=N,g3_24=M)
 H=a["deg72_meta"];aA,az=defaultdict(set),defaultdict(set)
 for sd,aQ,mp in((1,H["miss_f_ideals"],aA),(0,H["miss_g_ideals"],az)):
  for p,s,t in aQ:assert p<=B_FB;_verify_ideal(72,sd,p,s,t,e);mp[p].add((s,t))
 bV=a["rows_deg72"];bu=set();bw={}
 for ps in bV:
  g,q,s,t,mr,m2,sv=ps;assert 2<=m2<=mr<=sv;_verify_ideal(72,g,q,s,t,e);bu.add(_orb(g,q,s,t));bw[(g,q,s,t)]=ps
 assert len(bV)==100 and len(bu)==100;aD=[r[5]for r in bV if r[0]==1];aC=[r[5]for r in bV if r[0]==0];assert len(aD)==50 and len(aC)==50;Y=_raw_arm(aD,201);X=_raw_arm(aC,202);assert max(Y["fano_raw"],X["fano_raw"])<=1.20 and max(Y["var_raw_over_vh5"],X["var_raw_over_vh5"])<=0.50 and max(Y["approx_boot95_var_over_vh5"],X["approx_boot95_var_over_vh5"])<0.65
 bS=dict(tower=H["tower"],real_2core_fb=H["real_2core_fb"],n_orbits=100,f_q_band=[min(r[1]for r in bV if r[0]==1),max(r[1]for r in bV if r[0]==1)],g_q_band=[min(r[1]for r in bV if r[0]==0),max(r[1]for r in bV if r[0]==0)],raw_unadjusted_zero_fitted_multiplier=True,fixed_bounds_not_strictly_lt_q=True,n_lt_2=0,exact_cp95_p_lt2_ub=_cp95(100),f9_72=Y,g3_24=X)
 f=C=bA=D=bz=by=bx=0;O=[];B=[];bv=[];aH=[];aG=[]
 if full_replays or all_replays:
  for ch in(a["live_d2"]if all_replays else a["live_d2"][:1]):
   ps,pq,a0,aZ=ch["parent"];c1=ch["c1"];aR,bZ,ak,ah=c1[:4];bT,bW,S,R=ch["c2"];assert B_FB<bW<bZ<pq;_verify_ideal(24,ps,pq,a0,aZ,e);_verify_ideal(24,aR,bZ,ak,ah,e);_verify_ideal(24,bT,bW,S,R,e);_,_,_,_,_,b7=_scan_e16_strict(V_mod,DS_mod,ps,pq,a0,aZ,ch["parent_r2"],mf,mg,A,z,target_child=(aR,bZ,ak,ah));assert b7 is not None and all(p<pq for p in b7[4]+b7[5]);bK,aX,aU,ao,ap,bY=_scan_e16_strict(V_mod,DS_mod,aR,bZ,ak,ah,c1[5],mf,mg,A,z,miss_fns=K,want_c2=(bT,bW,S,R));assert(bK,aX,aU)==tuple(c1[6:9])and abs(ao-c1[9])<=2e-4 and abs(ap-c1[10])<=2e-4 and bY is not None and all(p<bZ and p<=B_NB for p in bY[4]+bY[5])and bW in(bY[4]if bT==1 else bY[5])and _find_deg1_child24(bT,bW,bY[0],bY[1],e)==(bT,bW,S,R);f+=1;bJ,aM,aT,_,_,b0=_scan_e16_strict(V_mod,DS_mod,bT,bW,S,R,ch["c2_r2"],mf,mg,A,z,b_nb=min(B_NB,bW-1));assert(bJ,aM,aT)==tuple(ch["c2_exp"])and aM>0 and b0 is not None and all(p<bW for p in b0[4]+b0[5]);f+=1;O.append(dict(arm=ch["arm"],pq=pq,c1q=bZ,c2q=bW,c1_m2c=aX,c2_m2c=aM,max_child_p_c2=max(b0[4]+b0[5],default=0)))
 for sr in(a["live_sib"]if all_replays else a["live_sib"][:1]):
  rp=_replay_sib_parent(V_mod,sr[0],sr[1],sr[2],sr[3],sr[4],int(sm["cr_child"]),mf,mg);assert J.get(tuple(sr[:4]))==sr and rp[:9]==("disjoint_ok",)+tuple(sr[5:13])
  if sr[1]==559831:assert rp[9]>=1 and rp[10]>=1
  C+=1;f+=1
 for sa in(a["live_sib_abort"]if all_replays else a["live_sib_abort"][:1]):
  rp=_replay_sib_parent(V_mod,sa[0],sa[1],sa[2],sa[3],sa[4],int(sm["cr_child"]),mf,mg);b8=(sa[5],(sa[6],sa[7],sa[8]));assert rp[0]=="overlap_abort"and b8 in rp[1];bA+=1;f+=1;aG.append(dict(side=sa[0],q=sa[1],shared_c12_orbit=[sa[5],sa[6],sa[7],sa[8]],status="overlap_abort"))
 if full_replays or all_replays:
  for dr in(a["live_deg32"]if all_replays else a["live_deg32"][:1]):assert L.get(tuple(dr[:4]))==dr and _scan_e16_deg32_24(V_mod,dr[0],dr[1],dr[2],dr[3],dr[4],aB)==(dr[5],dr[6]);D+=1;f+=1
 if run_deg72_live or all_replays:
  for r7 in(a["live_deg72"]if all_replays else a["live_deg72"][:1]):assert bw.get(tuple(r7[:4]))==r7;bg,bj=_scan_b16_deg72_24(V_mod,r7[0],r7[1],r7[2],r7[3],aA,az);assert(bg,bj)==(r7[4],r7[5]);bz+=1;f+=1;aH.append(dict(side=r7[0],q=r7[1],m_raw=bg,m_2c=bj,bit_exact=True))
 if run_prodmu_live or all_replays:
  assert facets is not None
  for rp in(a["live_prodmu"]if all_replays else a["live_prodmu"][:1]):assert u.get((int(c["cr"]),*rp[:4]))==rp;bf,av,aY,bo,bn=_scan_prodmu_fvor(V_mod,DX_mod,facets,rp[0],rp[1],rp[2],rp[3],rp[5],int(c["nA"]),int(c["nB"]),int(c["kA"]),int(c["kB"]),mf,mg);assert(bf,av,aY)==tuple(rp[6:9])and bo>=int(0.95*av)and bn>=int(0.95*av);by+=1;f+=1;bv.append(dict(C_R=int(c["cr"]),side=rp[0],d1=rp[4],q=rp[1],m_raw=bf,m_2c=av,pts=aY,gt_fb_f=bo,gt_fb_g=bn,bit_exact=True))
 if all_replays:
  assert facets is not None
  for r2 in a["live_rung2"]:assert u.get((int(h["cr"]),*r2[:4]))==r2;assert _scan_prodmu_fvor(V_mod,DX_mod,facets,r2[0],r2[1],r2[2],r2[3],r2[5],int(h["nA"]),int(h["nB"]),int(h["kA"]),int(h["kB"]),mf,mg)[:3]==tuple(r2[6:9]);bx+=1;f+=1
 for af in a["live_hi"][:int(hi_replays)]:
  aE,at,rh=af["cr"],af["arm"],af["rec"];lk=u.get((aE,*rh[:4]));assert lk is not None and lk[:9]==rh[:9]and abs(lk[9]-rh[9])<=0.01 and abs(lk[10]-rh[10])<=0.01;mr,m2,sv,bd,be,fr=_scan_e16_strict(V_mod,DS_mod,rh[0],rh[1],rh[2],rh[3],rh[5],mf,mg,A,z,miss_fns=K);assert(mr,m2,sv)==tuple(rh[6:9])and abs(bd-rh[9])<=0.01 and abs(be-rh[10])<=0.01 and fr is not None and all(p<rh[1]and p<=B_NB for p in fr[4]+fr[5]);f+=1;B.append(dict(C_R=aE,arm=at,q=rh[1],m_raw=mr,m_2c=m2,surv=sv,mu_raw=round(bd,4),mu_2c=round(be,4),max_lp=max(fr[4]+fr[5],default=0),bit_exact=True))
 global _P18_CACHE,_PS18_CACHE,_PG72_CACHE;_P18_CACHE=None;_PS18_CACHE=None;_PG72_CACHE=None;_PG24_CACHE.clear();_PF24_CACHE.clear()
 return dict(protocol="strict_decreasing_e16_3rung_prodmu_k2_exact_abort_and_deg72_raw",all_factors_strictly_lt_q=True,disjoint_non_nested_orbits=True,raw_unadjusted_zero_fitted_multiplier=True,zero_heterogeneous_variance_pooling=True,deg72_24_algebra_verified=True,mean_ladder_no_upward_khat_drift=o,tower=tw,real_2core_fb=fb,cantelli_f0=F0_c,cantelli_kex=KEX_c,k_backtrack=aI,c_corr_charged=E,total_deg24_balls=600,total_strict_lt_q_orbits=700,total_actual_count_orbits=800,total_deg24_lt_2_2core=0,exact_cp95_deg24_600_p_lt2_ub=_cp95(600,1e6),exact_cp95_strict700_p_lt2_ub=_cp95(700,1e6),exact_cp95_all800_p_lt2_ub=_cp95(800,1e6),radii_summary=P,sibling_subtree_corr=U,deg32_24_e16_cohort=Q,deg72_24_b16_cohort=bS,live_replays=f,live_sib_replays=C,live_sib_abort_replays=bA,live_deg32_replays=D,live_deg72_replays=bz,live_prodmu_replays=by,live_rung2_replays=bx,live_d2_chains=O,live_sib_aborts=aG,live_deg72_details=aH,live_prodmu_details=bv,live_hi_replays=B,wall_s=round(time.perf_counter()-t0,4))
_EMBEDDED_H5_STRICT_B85="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;6Icb-(3I>f*cX+KhaWX`VKb(B`181EUHG)=y3K=vg7Jr8{8FOAT>BMwR+#D^fhIZjOF7_g!4*QW!_!I(e4xSDV2fU(~HP{-3VTjB7%n`Ws-<<;_l67f<c~er)WM1m^A(tlNc~TaPFk=FA>*}k|0uL10JMjyB`H|Sn&C@uE$jLLHlmPnWW!n`0a0GB6L@2BS@TM`bF%raRQ{By6$XSQeTNh*7Nyu5M1|$zvaMnD+1FI|C%V{?-kz0o4T~XMocm3-ESnq-9C~-&{~nJg^G{Ed1MCJ9S(6HEjiHAT{4EGBGa%Y%faHBNxwzBV<IgOye=ARL}i@+do{ryf{58bVpwqX%$$lr#7T+bwDZ0(xULU07eqcZtj+@Nwqn3up$*Pe$S*;T!C#dT5~IpANU@EWA1KsZEZa||degZpfDRjpS|m=+Htm|-PZ3Y;Fce-ryCfl5ZWtAThsLF-a$$k~+aLzxiPE&}d50{W)NAY`GK;aZZ@k}T1IaNnVm(Jx$eDZ4fmFfEbOJVAZ8jNbKmaKiD}w?uTxheDug{SPh*DJNWOHRHGwbegOF_oo%g~rz#F;Kf4B)-rO*Jv;_o{8VR{C<vfapJT>GZqGZ-(fLxEg*xcJ-{QLB^4qBteZLwaz>oGhj%WKqaPt7hgTI-N&udlu&rV4dSO<b1CgHBm-U#S4tEF%36%q4GkFue`2sHntx@IjO><O7}!k=#rR~0JD{*p(PI~!${3Qxd@v~irJ=$)J~|<ZWfK_bX$r|r_}6cfAFWo;Tz2r}ibsTzQ>wr`;A{w|s?NinVAv~@8HguDy*<?dXl&?<H6KjRTS6GgZ~$dk_$$YylbW!S%eJt3xV6s~9MMewC#&eBn>s<RThA?IY>ki-&<v;ym}EJSFia{Y6f8~h0H-uYXd14HeQgGeEf7ng`CE04%ZC_GH(pkA0@|YeK9RDyJaJ+DMZGsgYgfaN1#2Y&)bnnrwVe(}aX<&f%yX$iT|`f4vtpW>j9zLV_7Fj?zL@Q5$1-o)$~6U6F8+MFB1;e&_Wa(ZBd~`w4`cq)11tHzzcZpzEwD|;#7a!v?#?no^R**mL&!LfRA6QDn;pg~PD8*d|1c?t`&lj_4T<2U=0ni)7AT3Jh?T^%Lrz;)R3Z`7`Hg_N7>_94Pp<es%1?gH`!nehpdehm-I-o*x`n_zh#8rzvt*95tyJGT3T9nJ4!)n%xK|Z+=c(*=?z+^7^aH>*U4+ms+Nr~1ke*9-Z;3PM7XgAOnOt@e8}N1b*z+>nRj<SJ<t6SdM>!&Ko(Qqb+F7#EXKlfSv3o&OvYGkmo+}Uf50;nN<_k#0q<p#8sOJm_kO1!Ft?I=+@DrByr$NoOvG7k(sLip9gs7FY&Ie)+EefxffFd!)o6f<*Wutncw)diuCN_J5&~>0?RMkk`V$l1zMgP-SbM`;bvc#H#EU#WbDsjRKILk@-aEXGRt?)30s^Oe~L${;#U`!L2n|(g6K-W`v7K>z(wK{d#u0hAe!Dr3z+ZHLC+fLVpBWzzF_(A9tR40I-plF0F@WtZ$s9cY;;kl)?po8!P?nmpF1meaX%dEn49~+OIN7vhTQJS^8X13oZ;869;Sv0l%_n~RU>dD(gg7zYwRg*~gE0Z@$@`9b6uzb&q>lvDNQmcd)K{iHR6mg3Qp|Kpy%Nj@am{p7|>>4o#&A4mNLGGpBa%kYIFnW7oBs*Tfg4_2l!ZMO{(9YTUo?JuX>b5&sSAa+Sh=o$46=^fu(sy|{!dS6==qC&9pNh5Soww(>>+P0oM<6hwBhk`QU&4vD+*sU$AL&SqkyDNr_wFT`w=%xPfnTg_5?Lah9;`4YNg^3MM&tMIBM=fi_R{Mdz}oED2o-X`X?|yX$lL@MvxkUIDcIg+Hy*)#xA0<>=INUXRA%=95B}F!mhoPBgutnmmLOQq18cT!8$wP^`z5e%`AxpV>&o@e-)sk14KajSgJAU2^xPzJcBWEn4rSQ~z))MZRfACYsjjg+0)=f>u;5*!PjE^uwqxEc>DaMH?A8Qf_Wj}`;H~@cc?>rp{5uznvdtzyeN&PJ&9%5arwQn!`^`>6N&#@9s|!(H89w0=msawdQp@Ffi_P<U$rS3#3eYk%U0t73TPuN-dc{-mes8qSkWm2;0TRVhowPPW&nqcDf>=%br)sdg3BQnaTp_6ThXgZ*DJB1Yx?1kk@?~;In`t-G&SpP7j6ATfNkH58b``Qrsf>#&A24#9n(B@kKP{36uCKxYEQQW@%g$yVC(Vrujw|BnBG2Gr%OBM?mh0zq_i|~wK%OdKIGMj7w6en!Lk;IT>d9iE%v9+v&rRUY2U!Or>vR0ElVkDo)4nK&TV^iaRRDLnZ|hklntpq^k8`N9_aaok+F7z1VlpL$ZXfK5{vFG6A?o)YCp*UFe;a>LiIQc%k|kmmY75x14s6W}GCy(mBw0E0xdJ!i_I*6z$TX_;>9Ky)y91(c5it+x3c>7p8VW1qVqtqwwT;<JVfdwP+)u(Gu+RD)=fMZnXjn0vSPEwZkmfCq1y+q#uXh=<l^%rwz7jV_9)LZY3Ht(f?r)^8pu|{Q)Y(Zs;e@@u7*hfbdA$$CtOxXvcx6uTxIFn9#ZgmAz21(U(nl*brNht?-x}LeCb)N2{21ytq3U7@`Qv=V?7Jjx!k7P(<4dk3S%Q=M2&Q0?7V48Dcp%rVT7G~r@FMit7Iu;yDa;Cm-H(cI>6pS7zx%%>i0wL`U%s{vWPvl$@v?UP6=}b%!9W6FFH$)GmP+^b?~?W??fv>ar0RcAcHy7VUu0}#W(WuX>u;FBWo1QzpHwbvQgQ*{oPGcemVI<exDVxWLHG#bQ-;K<;_n+xw0Dyv1Ijaw`9Q73`N5|)RX_&nxH>5Gv{5E4bnqsh-PwbGMpS5&hCRUs%)8b_Sgx(z9gw$7LiRL<7-m1}M)sF@$OQbmBUe|leCVJlYEY5iD7C4_;kwFz_*ui)(Tes>&g6AHN(rlTKRV<AQtW=|gh8l-vJQ<9s9PWTJH5Opo!+OE-(l<csxyQpff72^0~eN{oZO$t4yUA+6QvBjEM{lj0990gs?V|+9*XhAGNQe|-CziqpiizOWhiiWT}ake_D=bz-6PEmMy<WSB;Ha)&_ontdNW4g_@kFyVUE8a=(9dZTP%X7@>Zh5Cs%_86NhC5%CI=^#1g!REVy^L92dX<)`fVX{||_Q77aUl%hqQCo5#vOPI6eN-A*1jH$za4U|Dv8A$JcJ)*|N0FV7h3bl%LJ<DpU$?Tbg3@sj`)z^IZafq)MSzvBCqO`td=k4e5CfG;}8cHDi{ev~_#Dt_%60j=iDxpvn*W@5tZlcw1Rn=yQ>9Bg`(>sex)WBDE1VNA`CdhO#m8YV;?hhT;VF3?OsB<6eh7M{n~xk8OMj;26lX27rb)y9QcK4>|37<MrPI{u8u>+W_CD_yXcBI^9abIzD*4X1ujp;NN!!gso9(vATu%E2EiV4&>?e{u%CAUXU~oSRYsL0oy~n#OxyW%eGonMs!G9ZOcq{M<b0j%K(D_>ducwtOY~PZF`Hu2;bO{#AXE3jQSd{XStgdcfU@|1@!EY@Si7H+G~moazANMqU{3o*C$B>74?!04pu(s9;plMaN=m)Y}C}KLpUC!ze$*&i6-Co)3jo4Wj~yFER-_1Pff0^EB8wpJ{l5Kf|~NL#qT-FHLyJieS71X|gH;OyW<^nd69%{Hy~7Sj)6w7>R<ff8V<+@3250dJ^iH1mk63PlC@CoEUrX@_kP@TFBlCnS0#`$a~+}MGxjT>H^yR5KQ{JPE^RNHq3gbR=|DmI~D?>GcPQ0lDrEGIGxCFGW^DfXxs5*Ig;VxnjTNWevGFQU7T^qdfZc2luio#7)SU1?M;7&jdlbEzXzlswSL+%yGL8fN7?a`MQRr(>Byv2wIP|77ain=r?<dcHN$O*rk;~=`U#d;xNtb@?hw=xLSI4<kZw2P_HJ_@%cmXI#_cKr5&1In_ou~wXqA@|bzUe}Nk2<ho1i!U(4HM!B|@vZ)4_aF?(Rg%qR#JmA*y1y6yzUjkFIlBLk+qR>0f@KIZ_>9l?2Z_t_7Vya@N0xkXKZ!wW=>pX1ctfN@DQKW=pM7B&Ggc?H+$E-Or-?u-wV=s#-|azz&(`1K!6pD}|(z+<Sl3Fk4U`dezQ*@|Z+ZmLKDW33yN};*8~LPA!I%+kE5WW3VhAV9e*-B(C;5ivDvA{seLehR6y=dJ1DQZhHK^(LLUNsn;6mh@GOS^^W>XQs^}ApyQhwJ*e7Y@#|Git=vY1ENMq$c^JXca7$}OMZ~4!uv4;GKYnr_A&?G8lM^92Wm&tpTf0pVB57hFZ(C{o8#O4}^0~Q|O$j<Q+yk4@!R~MSS)Ry9{GW_v361nk{3vzQrqZ6dGz4ll5ETz|`hbA5H@`F$oraEfQAzbJiFnWDT>LUyheqwRm9RMbiF?GXKR4qkZmQNskvQwbz`Q97o0HvPp9xV$c4z<kc}|FvWB5h7m7a!g+-t9JN_$AS?Bqmg<5>=JtriSj2?#If%l_5MmOSY3NOc0yA@;J9dBunps5zJ=Dty5rbP4L6IGS8?tu^mES{yGRh}$cwqT1#rkBSF9M!09`)hI=!y2122rGW0{4;GvZKBy&>ag?of_;*W|oc1`|K@Y#OQf=wfrzOAffP#q%@fsNgY}o<Nm@_=zdZAVX&HQLof~6Z<Bo*qUbzDx+Lh=+>c8g(^%^@q~4tVb3ViZOW)wJ`Zo=KmWgrDFx|DhW+6(uo6d(I)Rj6_|<ByPWU?uBI70^Z&MoTm>8O^#X~siaE$#Wi)7?v)FF5faflb^al;U380X5#n{4Q4%dSHmlg0abiShz*%HJ(YRX#(@Ek6p2=zm?PSwLF>biZ(0}ErF25z%{O)C9B+WPDvn~+D>52ZNb;~#5R`c~v8UUKM%ac%(?c*B8)9cXHcQn|LPz-dA3J9nTRElQrSnYh;kt0gMz`D*3#;PuPeG0{Rw8}xk90k(4N7{mFTCD6E7%G>0E0zhL{xsqe>d(5Bn&AoCwPK$|1v{O(N<r|JUv>YHh3oo6ruLKdZ8lte>jsV8np6hiK6C8U=|Q57JRSwX)pSR*R6V_&6>L*VKQ-mcPHpEj*1PdpIbnj}eqIN&Kn#VJ<u2;=fd^PM*XN2Kt<{vfb7t2NB%KwiU!V>%Vcmp2&`pc|{4ZUdj7j%wUP#9E4W?G0n@!9y$`Yj8m`8$X2x3{gweA=F`d{}EY&q8oDjVmREq?vro!yM=$ZgpJ>?wAfcA&r+{I^zv%fdsbF=aXHGhO9Os4?IP+=1|-ePj^tY~!81Mw{WB0v+go8jD=!sbxvofZNmC&dyW_kxd-Pi(bvkv~t^beLZw~VuLy#gMhQ6hcNut(n~KW?~#pI;KiK%=Y?H$Ge9fu-nu(u<86L++=OY8A1Z{;qer8Pa?zLNHr3}5(*Ast-9@?M!b{b&DxWy^6wsGw`oh-lwu~}8_qx5o#g1L`*8fDM=q)dpCVPawjg*0_BE}125KK4Cm;Ky}+3C>riL~6EBVBTXRb0s)J=;V7+Q_CtXm4}R=>Yi1U&=wEwY#4i#JunK6(j%+Dsun|r>K>*6AccVDxg;4+a2H;sZB04RiKyTq@&x~?H38UV%U!<zN#d}MtUI`NQ<E6>P!`^x(K7F;0hK#E{QeePs!F4kL)$@6d>HZYNX4{<IsCxtW3=G6j^UJ?AM@sF0Mt+H=PI)Xy&;}dQ7irVs}n3*Zs$iq{v~3GbtRR8SK6(4IgI1v2+*#>+}aF{w&^UT<PIaW&uNZYVJb|wF0+{oMN8*ahjq;?Hu1=E%lRB80JQCiMtof-ao7=_C3;Y=3gu1Ew=Q3r_?F5y0Z_JTzONL_j_UR0nPZ-&eF2yR;v!A{R3pq>jzuvQl8Nsj7Uo7zjVQ~rvvIH?>hndyX+h6VkTFotYF?J+@;jA);6sLRfgJ5qg^XHw)*cm|0)~OgLiz%9=P<h+LVQ;k?oQ!m+j$hiUU`;;?Yee4UwQ!WjhOWj8VJp??GhIzZ!t;lT8#ifZ^QqutSIzVWm_sB`<hV<&{U5ETweI2$YCb-Fns}asuZ4OfW+*(E!fMYk8Z`U*p<KUc)^Vb~p~?{(9*it7geWLRYYEd1n>xMdi|2S@%PD3R6~8OM6*p<?F$dk0Xao$*x;@_T(@Uq4Ae-guy~0i~GtYNryh)5f+SDvNlqSPZ&B~e>yHpG|YI#(8NvlvUvo+vR=FSCuGnqv{{Z}oB`$qlN3KHr_Ti!V<bp`m!3eqbD<=ZJd?9AH+TTPo0|17!EwwFTBy{YKy~k!|68@)KrWf3&71=w{S>0c|IK?Hs@rt#t(Xy5V;a#fykNccf9<?))DF({5gK{^-<j8w;C_eJYUl8B8~hSp*#ueB6C+exeVbliL(ZwY*t`q{uTI#u9>RK30QEJmM!O^Rnn<O#6`u6{pU=VLmhl}_*vuNCOHYlWo%{cqAg8YuOT;l%c9Z{O)3`NBrB$X8!9X(}+u|@{7ux#Mh;2G5ol((WmCz5rML3WZd#faTTO(w{U+MT!sGx;)??Q>9X{*u1ESy$7M+r~2r`#(6St)d!fpA?L=`!se=Sgd`KnU_|<@9^6kQ*$6iZcP?BYdE+Ix_R*kCnxf092KrzRAgXHT21UHlUzU)3;J)u|!^ZxFv6-mA|*@@Ad-8Bu|vK!FRgj|F2(oC>{VA{h|%QK)O)=k?K}hcROFIZj;~2ijy@F<gIDf%KRB$1j=$<DtvV(3&{zy7Y6wec^lkWdY+0l32&XX0e`SnJCTv>Br62o$_wK9L9|$_bDUMi+=s=D=*$!dg9+zSiBhgGC-F%zY_u#jG`O=u9@lYYQ00ix^iwnEJYps#o9fp!^h{%HgR{o-KadfuelX{plzL>EU-PX+aqS3OwgdEZQRXY|56F5N;mKwGaA#U!=MoqlE^q7hst2?bqXgnpVCmpRrJiJ3`r^}|YdXty_-o0Y_3rztGQ&s3;yvsoo_-4;Uk*gdE#%7k9vr;VqM{u<)Fl%(iMYF2Jv@GdSNy9HvIicmElfTrz{FDc5sH(v*n)Cy(GpEFcRR}BvjzK7>|)Rlm74YlJ-OZwNNfY=%wlgtvo*n=ahKPy_my&E0cp55pURpH))R+*AhW)1pdWMFs%H{2m4vGnOYIEcX7v*<c9jy#LS4e|J2Idx!api}eED|kM^ow`DFZ;ZO`^J1-vV6+*SPMEw6{0j08*^mE#Q|l%t`N<2E;-tBmA~ZniK7$MD_>%4peN^J*m}U2{9*D5eRkCl*y8so-&>D7i0!beGUshJk4lp<MXo>nKC(mFVT8Sg(y&>bkQs=ulJFscRiv%IZH><$C@6pOS+>Wy`KJE>5ePHw;~r|)|;E#2EKWzw|1(82ZoD0Aw7ym{a;|>`ly~7fxR?lIy{zvMIjr)D<=K(g_NGO7{AlPmEv^9&LI0%E{1^n2W?0$ppEWuXwi0+D#S7NX1}1KEh}!tXtFll)JjL25j=)s#QtbXYSi5sU<VGpv*2pEUD|kAX+qVV*G=}@fJF=j`h@HXcBMIbM$P{R=XJX7niRlC;JFQMrvXOol8`5Ae9^qPN6fhf35ttHPg!fB-Yda8XL$$FKgP3w(!^~pUM6e+mFil)5o|eMAp}&)u%$%&>CJ?}Q69SHXrIqSnRr#(cW?9y@Hl6&DO|h!2d1enR7DzO6os5i$@T+g``<ZlbQ}dXG<A^r-QXpTp_#|kr{~im7c10FtoJZf`R4Qw6Uah=t%Wu}5}jM>@ueu-j#RQ#rS+UgS<{xSwJ+7dCL^IV*xN(J!<U>c9{jl%?ZL9t{EyjsD;Rz3QhJ1Dt|=vqyQbBloctS^KEg|vx}CUb<2q?Jg!TwYMMCnttGeeh4nwO$uMx<^y^3u2oKT(%>pk!!Yo;8UQ4yP`&aCxl@qaDkJ;OiZT`b+tPDaz@ongq_UV&{;9`3D7fhftAnIN{TZ=K8qz_BA6$dX0?Kzmc*2j+fGe6%+&r;v6ISD`PBs0jdo5|=a7O)f%JAENJpgG4|ahyw$DZ?itFRXbTI@DnR-#PBe7-?k^YKWF?*Wu+&n6(v3CZB;qizOPQ69Tn_H+@>(vESYQj!2l9HvnHeu_5pYiR-W`0HH1Mw5PdeLh*OYN9fz72+CoSJO%v#6$0|X_&?hPbj%^$MN4&tqZ>ngZCW$m=l8jK_;mPpBR=zD)x+1#p2aK46FIQ{$uo^>DINZLXKb9uoGo#jRy_8S`V}gmP0PN$z$gy(`Mu{pJ`*=qGARZ-=9k?B_;IO2;^XUHPh78;K=`d?}ZP;rCT-A7yvd8MseFa6R^LuLFGn#xPmToW~U$#3+)NFQHEI`vA-UEVndxE|y%Dec2W<@WqI^HE&nM^q}b9KRRw?D&BkW@yL-`G~zk*uWII3;e%l`(pZri)r!ao`bW@?Y%Y8L);O>K5`m%*)@FO69<UzvXjJB3B4}7a{XrLR&A+atd#$@_1M=^!I!~*ZrR^f^?^MF~ud%*8s#;@%jD|q@9f(XgUPFE6}-8V0W(l)-6AKv_B&ycC1ogQnGxdk}xko_E;9T)8=0+i$Cex5@HX|>gOOP&4B!hP7gh6vjYpFNSuZW?`=(0GC#+<^@w@mVPFkU1%mWB>ixwLA<T%^-If^dF@T{KHly}DBK6uj))na|fuARV`>Dv$ZyKo9=7V6k7Dh$fS_v|^Uj#Spzpl91Hfp}cOOV0@ZR$d6a335=rZ$b@RVz2xKRtM1Na7E3p356>6PAu)@RJ34(9&w3OnYkn-F`StD6M@T!O|IUoL}8=TI+*4m}@|<Mu69bmCTndez^^^AW1)ye#Kl)3fPB%XKP&IT@<+Q`JT-z)&pP?a?fIZBw7on!`34t4^DvBzx-~8@uQr#wZc-Lxm@@|(}JF^IJq&q+e4|9n4?PobLa7t0=9-VWb{nb-KRMZ6dC&fm>w%Q$mYhQ<v;>}e5*(dQn5vJM2;0pB?f`8W6_mdk%p|YE_f9&2TS!!pnP;s;&|^huE^Hn4IVo5kkdqz`@p`$Sy}hmWM77L*egdh6HdP=+Yk^tub5)Jmezy7BJo)%ARs8!!OavdTy4~UcC6^Fy6w+pgYEh{Yn73>sNfj*D3EfHk&g7O@QMHc0$u}uO=IZ<00H|qm45&LYG*QfvBYQl0ssI200dcD"
