import base64,json,lzma,math,random,struct,time;from collections import defaultdict;from pathlib import Path;U_T=-5;P_T=7207;R_T=601;P0_A=7;R0_A=181;LB_T=10;NA_T=15;NB_T=18;KA_T=4;KB_T=1;T_BITS=78;MU_MESH=32;MU_IA=20;B_FB=1<<LB_T;B_NA=1<<NA_T;B_NB=1<<NB_T;T_LIM=1<<T_BITS;Q_MIN=1<<19;DET_G8=1265625.0;_G8=((8,1,1,-2,1,-4,-2,1),(1,8,1,1,-2,1,-4,-2),(1,1,8,1,1,-2,1,-4),(-2,1,1,8,1,1,-2,1),(1,-2,1,1,8,1,1,-2),(-4,1,-2,1,1,8,1,1),(-2,-4,1,-2,1,1,8,1),(1,-2,-4,1,-2,1,1,8))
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
def _brent(n):
 if n%2==0:return 2
 if n%3==0:return 3
 for c in(1,2,3,5,7,11):
  y,m,g,r,q=2,32,1,1,1
  while g==1 and r<=512:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(m,r-k)):y=(y*y+c)%n;q=(q*abs(x-y))%n
    g=math.gcd(q,n);k+=m
   r<<=1
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
  if 1<g<n:return g
 return n
def _ninv(M,ex):
 mb=M.bit_length()
 if ex<=2048:return(1<<(mb+ex))//M
 h=(ex+1)//2;x=_ninv(M,h);s=max(0,mb-(ex+32));Mt=M>>s;r=(1<<(mb-s+h))-Mt*x;return(x<<(ex-h))+((x*r)>>(mb-s+2*h-ex))
def _fmod(A,M):
 ab=A.bit_length();mb=M.bit_length()
 if ab<mb:return A
 if mb<4096 or ab-mb<4096:return A%M
 ex=min(ab-mb+16,mb+16);inv=_ninv(M,ex)
 while A.bit_length()>=mb+4096:
  ab=A.bit_length();st=min(ab-mb,ex-8);sl=ab-mb-st;Ah=A>>sl;q=((Ah>>(mb-8))*(inv>>(ex-st-8)))>>(st+16);A-=(q*M)<<sl
  while A<0:A+=M<<sl
 return A%M
def _batch_gcd_pa(nums,PA):
 if not nums:return[]
 uniq=list(dict.fromkeys(nums));ch=512 if PA.bit_length()<100000 else len(uniq);mp={}
 for s in range(0,len(uniq),ch):
  sub=uniq[s:s+ch];tree=[sub]
  while len(tree[-1])>1:lvl=tree[-1];tree.append([lvl[i]*lvl[i+1]for i in range(0,len(lvl)-1,2)]+(lvl[-1:]if len(lvl)&1 else []))
  rem=[_fmod(PA,tree[-1][0])]
  for lvl in reversed(tree[:-1]):
   nrem=[]
   for idx,r in enumerate(rem):
    j=2*idx;nrem.append(_fmod(r,lvl[j]))
    if j+1<len(lvl):nrem.append(_fmod(r,lvl[j+1]))
   rem=nrem
  for x,r in zip(sub,rem):mp[x]=math.gcd(x,r)
 return[mp[x]for x in nums]
def _fast_norm_q15(a,mul_z):
 v0,v1,v2,v3,v4,v5,v6,v7=a
 if not(v0 or v1 or v2 or v3 or v4 or v5 or v6 or v7):return 0
 v0,v1,v2,v3,v4,v5,v6,v7=mul_z(a,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7));b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6;c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6;c0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7;c1=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13;return c0*c0-c0*c1+c1*c1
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
def _check_2win_strict(n,q0,isp,b_nb=B_NB):
 if n==1:return True,[]
 if n.bit_length()>T_BITS:return False,[]
 cA=0;lps=[]
 for PW in(_PW1,_PW2):
  g=math.gcd(n,PW)
  while g>1:
   n//=g;stk=[g]
   while stk:
    x=stk.pop()
    if x<=B_NA and isp(x):
     cA+=1
     if cA>KA_T or x>=q0:return False,[]
     lps.append(x)
    else:d=_brent(x);stk.append(d);stk.append(x//d)
   g=math.gcd(n,g)
  if n==1:return True,sorted(lps)
 if n<=b_nb and n<q0 and isp(n):lps.append(n);return True,sorted(lps)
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
 z=next(pow(g,t,p)for g in range(2,p)if pow(g,(p-1)//3,p)!=1);r=pow(a,(t+1)//3 if t%3==2 else (2*t+1)//3,p);h=(pow(r,3,p)*pow(a,p-2,p))%p
 while h!=1:
  tmp=h;i=0
  while tmp!=1:tmp=pow(tmp,3,p);i+=1
  b=pow(z,3**(s-i-1),p);b3=pow(b,3,p)
  if pow(h,3**(i-1),p)==pow(b3,3**(i-1),p):r=(r*b*b)%p;h=(h*b3*b3)%p
  else:r=(r*b)%p;h=(h*b3)%p
 return r
def _roots24(sd,q,s):w=pow(s,5,q);r0=_cbrt_mod((w*w)%q if sd==0 else (2+w)%q,q);return sorted({r0,(r0*w)%q,(r0*w*w)%q})
def _roots32(sd,q,s,V):
 w=pow(s,5,q)
 if sd==0:r0=_cbrt_mod((-w*w)%q,q);return sorted({r0,(r0*w)%q,(r0*w*w)%q})
 return V._roots_mod_q([w%q,1,0,0,1],q,random.Random(q))
def _verify_ideal24(side_int,q,s,t,isp):
 assert q>0 and q%15==1 and isp(q)and pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q);assert((pow(t,3,q)-w*w)%q==0)if side_int==0 else ((pow(t,3,q)-(2+w))%q==0)
def _verify_ideal32(side_int,q,s,t,isp):
 assert q>0 and q%15==1 and isp(q)and pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q);assert((pow(t,3,q)+w*w)%q==0)if side_int==0 else ((pow(t,4,q)+t+w)%q==0)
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
def _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
 for val,mp in((ng,miss_g_by_p),(nf,miss_f_by_p)):
  for p,a in mp.items():
   if val%p==0:
    for s,t in a:
     av=bv=0;sp=1
     for c in range(8):av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
     if bv!=0 and(av-t*bv)%p==0:return True
 return False
def _miss_kappa_tables(DS,miss_f_by_p,miss_g_by_p):
 mf_items=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(miss_f_by_p.items())];mg_items=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(miss_g_by_p.items())];mfc,mgc={},{}
 def get_mf(bf):
  v=mfc.get(bf)
  if v is None:v=sum(w*DS.kappa(bf/float(NB_T),t)for w,t in mf_items);mfc[bf]=v
  return v
 def get_mg(bg):
  v=mgc.get(bg)
  if v is None:v=sum(w*DS.kappa(bg/float(NB_T),t)for w,t in mg_items);mgc[bg]=v
  return v
 return get_mf,get_mg
def _fp_enum(Bmat,r2l,on_vec,wedge=False):
 _sqrt=math.sqrt;_ceil=math.ceil;_floor=math.floor;_sp=math.sumprod;G=[[float(_cm_ip16(Bmat[i],Bmat[j]))for j in range(16)]for i in range(16)];R=[[0.0]*16 for _ in range(16)]
 for i in range(16):
  for j in range(i,16):s=G[i][j]-sum(R[k][i]*R[k][j]for k in range(i));R[i][j]=_sqrt(max(s,1e-18))if i==j else s/R[i][i]
 rkk=[R[k][k]for k in range(16)];irkk=[1.0/x for x in rkk];rtail=[tuple(R[k][k+1:])for k in range(16)];r00,ir00,r01,r02,r03,rt0_4=rkk[0],irkk[0],R[0][1],R[0][2],R[0][3],tuple(R[0][4:]);r11,ir11,r12,r13,rt1_4=rkk[1],irkk[1],R[1][2],R[1][3],tuple(R[1][4:]);r22,ir22,r23,rt2_4=rkk[2],irkk[2],R[2][3],tuple(R[2][4:]);BT4=[tuple(Bmat[i][j]for i in range(4,16))for j in range(16)];B0,B1,B2,B3=Bmat[0],Bmat[1],Bmat[2],Bmat[3];b00,b01,b02,b03,b04,b05,b06,b07,b08,b09,b0a,b0b,b0c,b0d,b0e,b0f=B0;b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b1a,b1b,b1c,b1d,b1e,b1f=B1;b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b2a,b2b,b2c,b2d,b2e,b2f=B2;b30,b31,b32,b33,b34,b35,b36,b37,b38,b39,b3a,b3b,b3c,b3d,b3e,b3f=B3;cc=[0]*16
 if wedge:
  wre=[b[0]+_C15[1]*b[1]+_C15[2]*b[2]+_C15[3]*b[3]+_C15[4]*b[4]+_C15[5]*b[5]+_C15[6]*b[6]+_C15[7]*b[7]for b in Bmat];wim=[_S15[1]*b[1]+_S15[2]*b[2]+_S15[3]*b[3]+_S15[4]*b[4]+_S15[5]*b[5]+_S15[6]*b[6]+_S15[7]*b[7]for b in Bmat];wre0,wre1,wre2,wre3,wre4,wim0,wim1,wim2,wim3,wim4=wre[0],wre[1],wre[2],wre[3],tuple(wre[4:]),wim[0],wim[1],wim[2],wim[3],tuple(wim[4:]);t15=_T15
 def rec(k,rem,all_z):
  c_hi=cc[k+1:];sh=_sp(rtail[k],c_hi)if k<15 else 0.0;rk0=rkk[k];irk=irkk[k];lim=_sqrt(rem)*irk if rem>0.0 else 0.0;cen=-sh*irk;lo=_ceil(cen-lim-1e-7);hi=_floor(cen+lim+1e-7)
  if all_z and lo<0:lo=0
  if lo>hi:return False
  if k==3:
   h=_sp(rt2_4,c_hi);i=_sp(rt1_4,c_hi);n=_sp(rt0_4,c_hi);v4=None
   if wedge:re_4=_sp(wre4,c_hi);im_4=_sp(wim4,c_hi)
   for v3c in range(lo,hi+1):
    d3=rk0*v3c+sh;rem2=rem-d3*d3
    if rem2<-1e-6:continue
    e=rem2 if rem2>0.0 else 0.0;sh2=h+r23*v3c;lim2=_sqrt(e)*ir22;cen2=-sh2*ir22;lo2=_ceil(cen2-lim2-1e-7);hi2=_floor(cen2+lim2+1e-7);az2=all_z and v3c==0
    if az2 and lo2<0:lo2=0
    if lo2>hi2:continue
    l=i+r13*v3c;o=n+r03*v3c;a=None
    if wedge:re_3=re_4+wre3*v3c;im_3=im_4+wim3*v3c
    for v2c in range(lo2,hi2+1):
     d2=r22*v2c+sh2;rem1=e-d2*d2
     if rem1<-1e-6:continue
     f=rem1 if rem1>0.0 else 0.0;sh1=l+r12*v2c;lim1=_sqrt(f)*ir11;cen1=-sh1*ir11;lo1=_ceil(cen1-lim1-1e-7);hi1=_floor(cen1+lim1+1e-7);az1=az2 and v2c==0
     if az1 and lo1<0:lo1=0
     if lo1>hi1:continue
     m=o+r02*v2c;b=None
     if wedge:re_b=re_3+wre2*v2c;im_b=im_3+wim2*v2c
     for v1 in range(lo1,hi1+1):
      d1=r11*v1+sh1;rem0=f-d1*d1
      if rem0<-1e-6:continue
      g=rem0 if rem0>0.0 else 0.0;sh0=m+r01*v1;lim0=_sqrt(g)*ir00;cen0=-sh0*ir00;lo0=_ceil(cen0-lim0-1e-7);hi0=_floor(cen0+lim0+1e-7);az0=az1 and v1==0
      if az0 and lo0<0:lo0=0
      if lo0>hi0:continue
      if wedge:re0=re_b+wre1*v1;im0=im_b+wim1*v1
      c=None
      for v0 in range(lo0,hi0+1):
       if az0 and v0==0:continue
       d0=r00*v0+sh0;r0=g-d0*d0
       if r0<-1e-6:continue
       if wedge:
        re=re0+v0*wre0;im=im0+v0*wim0
        if(im if im>=0.0 else -im)>t15*(re if re>=0.0 else -re):continue
       if c is None:
        if b is None:
         if a is None:
          if v4 is None:v4=(_sp(BT4[0],c_hi),_sp(BT4[1],c_hi),_sp(BT4[2],c_hi),_sp(BT4[3],c_hi),_sp(BT4[4],c_hi),_sp(BT4[5],c_hi),_sp(BT4[6],c_hi),_sp(BT4[7],c_hi),_sp(BT4[8],c_hi),_sp(BT4[9],c_hi),_sp(BT4[10],c_hi),_sp(BT4[11],c_hi),_sp(BT4[12],c_hi),_sp(BT4[13],c_hi),_sp(BT4[14],c_hi),_sp(BT4[15],c_hi))
          a=v4 if v3c==0 else (v4[0]+v3c*b30,v4[1]+v3c*b31,v4[2]+v3c*b32,v4[3]+v3c*b33,v4[4]+v3c*b34,v4[5]+v3c*b35,v4[6]+v3c*b36,v4[7]+v3c*b37,v4[8]+v3c*b38,v4[9]+v3c*b39,v4[10]+v3c*b3a,v4[11]+v3c*b3b,v4[12]+v3c*b3c,v4[13]+v3c*b3d,v4[14]+v3c*b3e,v4[15]+v3c*b3f)
         b=a if v2c==0 else (a[0]+v2c*b20,a[1]+v2c*b21,a[2]+v2c*b22,a[3]+v2c*b23,a[4]+v2c*b24,a[5]+v2c*b25,a[6]+v2c*b26,a[7]+v2c*b27,a[8]+v2c*b28,a[9]+v2c*b29,a[10]+v2c*b2a,a[11]+v2c*b2b,a[12]+v2c*b2c,a[13]+v2c*b2d,a[14]+v2c*b2e,a[15]+v2c*b2f)
        c=b if v1==0 else (b[0]+v1*b10,b[1]+v1*b11,b[2]+v1*b12,b[3]+v1*b13,b[4]+v1*b14,b[5]+v1*b15,b[6]+v1*b16,b[7]+v1*b17,b[8]+v1*b18,b[9]+v1*b19,b[10]+v1*b1a,b[11]+v1*b1b,b[12]+v1*b1c,b[13]+v1*b1d,b[14]+v1*b1e,b[15]+v1*b1f)
       vv=c if v0==0 else (c[0]+v0*b00,c[1]+v0*b01,c[2]+v0*b02,c[3]+v0*b03,c[4]+v0*b04,c[5]+v0*b05,c[6]+v0*b06,c[7]+v0*b07,c[8]+v0*b08,c[9]+v0*b09,c[10]+v0*b0a,c[11]+v0*b0b,c[12]+v0*b0c,c[13]+v0*b0d,c[14]+v0*b0e,c[15]+v0*b0f)
       if r0<2.0 and _cm_ip16(vv,vv)>r2l:continue
       if on_vec(vv):return True
   return False
  for v in range(lo,hi+1):
   d=rk0*v+sh;nrem=rem-d*d
   if nrem<-1e-6:continue
   cc[k]=v
   if rec(k-1,nrem if nrem>0.0 else 0.0,all_z and v==0):cc[k]=0;return True
  cc[k]=0;return False
 rec(15,float(r2l)+0.5,True)
def _ng24_q(a3,b3,side_int,q0,mul_z):
 x0,x1,x2,x3,x4,x5,x6,x7=b3;ngr=abs(_fast_norm_q15((a3[0]-(-x0+x3+x4+x5),a3[1]-(-x1-x3+x6),a3[2]-(-x2-x4+x7),a3[3]-x4,a3[4]-(-x3-x4),a3[5]-(-x0+x3),a3[6]-(-x1+x4),a3[7]-(-x2-x3-x4)),mul_z))
 if side_int==0:
  if ngr%q0!=0:return 0
  return ngr//q0
 return ngr
def _nf24_q(a3,b3,side_int,q0,mul_z):
 x0,x1,x2,x3,x4,x5,x6,x7=b3;nfr=abs(_fast_norm_q15((a3[0]-(2*x0-x3-x4-x5),a3[1]-(2*x1+x3-x6),a3[2]-(2*x2+x4-x7),a3[3]-(x3-x4),a3[4]-(x3+2*x4),a3[5]-(x0-x3+x5),a3[6]-(x1-x4+x6),a3[7]-(x2+x3+x4+x7)),mul_z))
 if side_int==1:
  if nfr%q0!=0:return 0
  return nfr//q0
 return nfr
_C15=tuple(math.cos(2.0*math.pi*j/15.0)for j in range(8));_S15=tuple(math.sin(2.0*math.pi*j/15.0)for j in range(8));_T15=math.tan(math.pi/15.0)+1e-9
def _in_c30_wedge(aa):
 re=aa[0]+_C15[1]*aa[1]+_C15[2]*aa[2]+_C15[3]*aa[3]+_C15[4]*aa[4]+_C15[5]*aa[5]+_C15[6]*aa[6]+_C15[7]*aa[7];im=_S15[1]*aa[1]+_S15[2]*aa[2]+_S15[3]*aa[3]+_S15[4]*aa[4]+_S15[5]*aa[5]+_S15[6]*aa[6]+_S15[7]*aa[7];ar=re if re>=0.0 else -re;ai=im if im>=0.0 else -im;return ai<=_T15*ar
def _scan_e16_strict(V,DS,side_int,q0,s0,t0,r2_lim,miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,miss_fns=None,b_nb=B_NB,target_child=None,want_c2=None,ret_pts=False):
 mul_z,isp=V._mul_z,V._is_prime;_gcd=math.gcd;_l2=math.log2;_ceil=math.ceil;_sfb=_strip_fb;_fnq=_fast_norm_q15;_sq=V._sqr_z;_wc=_in_c30_wedge;Bmat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];get_mf,get_mg=miss_fns if miss_fns is not None else (None,None);ss_tau=DS.ss_lower2_tau if get_mf is not None else None;ssf_c,ssg_c={},{};seen=set();st=[0,0,0,0.0,0.0,None,0]
 def _on(vv):
  if not(vv[0]or vv[1]or vv[2]or vv[3]or vv[4]or vv[5]or vv[6]or vv[7])or not(vv[8]or vv[9]or vv[10]or vv[11]or vv[12]or vv[13]or vv[14]or vv[15]):return False
  aa=vv[:8];bb=vv[8:]
  st[6]+=1
  a3=mul_z(_sq(aa),aa);b3=mul_z(_sq(bb),bb);ng=_ng24_q(a3,b3,side_int,q0,mul_z)
  if ng==0:return False
  if target_child is not None:
   ts,tq,ts0,tt0=target_child
   if ts==0 and ng%tq!=0:return False
   nf=_nf24_q(a3,b3,side_int,q0,mul_z)
   if nf==0 or(ts==1 and nf%tq!=0)or(nf,ng)in seen:return False
   seen.add((nf,ng));na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
   if na==0 or nb==0 or _gcd(na,nb)!=1:return False
   okg,lpg=_check_2win_strict(_sfb(ng),q0,isp,b_nb=q0-1)
   if not okg:return False
   okf,lpf=_check_2win_strict(_sfb(nf),q0,isp,b_nb=q0-1)
   if not okf or _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):return False
   if _find_deg1_child24(ts,tq,aa,bb,isp)==(ts,tq,ts0,tt0):assert all(p<q0 for p in lpf+lpg);st[5]=(list(aa),list(bb),nf,ng,lpf,lpg);return True
   return False
  if get_mf is None:
   a=_sfb(ng)
   if a>T_LIM:return False
   nf=_nf24_q(a3,b3,side_int,q0,mul_z)
   if nf==0 or(nf,ng)in seen:return False
   seen.add((nf,ng));b=_sfb(nf)
   if b>T_LIM:return False
   na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
   if na==0 or nb==0 or _gcd(na,nb)!=1:return False
   st[2]+=1;okg,lpg=_check_2win_strict(a,q0,isp,b_nb=b_nb)
   if not okg:return False
   okf,lpf=_check_2win_strict(b,q0,isp,b_nb=b_nb)
   if not okf:return False
   assert all(p<q0 and p<=b_nb for p in lpf+lpg);st[0]+=1
   if not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
    st[1]+=1
    if st[5]is None:st[5]=(list(aa),list(bb),nf,ng,lpf,lpg)
   return False
  nf=_nf24_q(a3,b3,side_int,q0,mul_z)
  if nf==0 or(nf,ng)in seen:return False
  seen.add((nf,ng));na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
  if na==0 or nb==0 or _gcd(na,nb)!=1:return False
  bf=_ceil(2.0*_l2(nf))*0.5;bg=_ceil(2.0*_l2(ng))*0.5;pf_s=ssf_c.get(bf)
  if pf_s is None:pf_s=ss_tau(bf,float(LB_T),float(NB_T),MU_IA,KA_T,KB_T,MU_MESH,alpha_f,float(T_BITS));ssf_c[bf]=pf_s
  pg_s=ssg_c.get(bg)
  if pg_s is None:pg_s=ss_tau(bg,float(LB_T),float(NB_T),MU_IA,KA_T,KB_T,MU_MESH,alpha_g,float(T_BITS));ssg_c[bg]=pg_s
  pp=pf_s*pg_s;st[3]+=pp;st[4]+=pp*max(0.0,1.0-get_mf(bf)-get_mg(bg));a=_sfb(ng);b=_sfb(nf)
  if a>T_LIM or b>T_LIM:return False
  st[2]+=1;okg,lpg=_check_2win_strict(a,q0,isp,b_nb=b_nb)
  if not okg:return False
  okf,lpf=_check_2win_strict(b,q0,isp,b_nb=b_nb)
  if not okf:return False
  assert all(p<q0 and p<=b_nb for p in lpf+lpg);st[0]+=1
  if not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
   st[1]+=1
   if want_c2 is not None:
    if st[5]is None and want_c2[1]in(lpf if want_c2[0]==1 else lpg)and _find_deg1_child24(want_c2[0],want_c2[1],aa,bb,isp)==want_c2:st[5]=(list(aa),list(bb),nf,ng,lpf,lpg)
   elif st[5]is None:st[5]=(list(aa),list(bb),nf,ng,lpf,lpg)
  return False
 _fp_enum(Bmat,r2_lim,_on,wedge=True);return tuple(st)if ret_pts else tuple(st[:6])
def _replay_sib_parent(V,DS,side_i,q_p,s_p,t_p,r2l,cr_child,miss_f,miss_g,alpha_f,alpha_g):
 mul_z,isp=V._mul_z,V._is_prime;B=V._lll_16d_qcm(V._sq_hnf(q_p,s_p,t_p))[0];seen=set();rels=[];_sq=V._sqr_z
 def _on(vv):
  aa,bb=vv[:8],vv[8:]
  if not any(aa)or not any(bb):return False
  a3=mul_z(_sq(aa),aa);b3=mul_z(_sq(bb),bb);ng=_ng24_q(a3,b3,side_i,q_p,mul_z)
  if ng==0:return False
  b=_strip_fb(ng)
  if b>T_LIM:return False
  okg,lpg=_check_2win_strict(b,q_p,isp,b_nb=B_NB)
  if not okg:return False
  nf=_nf24_q(a3,b3,side_i,q_p,mul_z)
  if nf==0 or(nf,ng)in seen:return False
  seen.add((nf,ng));c=_strip_fb(nf)
  if c>T_LIM:return False
  okf,lpf=_check_2win_strict(c,q_p,isp,b_nb=B_NB)
  if not okf:return False
  na=abs(_fast_norm_q15(aa,mul_z));nb=abs(_fast_norm_q15(bb,mul_z))
  if na==0 or nb==0 or math.gcd(na,nb)!=1 or _hits_missing_fb(aa,bb,nf,ng,miss_f,miss_g):return False
  chs=[];a=set()
  for cs,lps in((1,lpf),(0,lpg)):
   for qc in lps:
    if qc>B_FB:
     ch=_find_deg1_child24(cs,qc,aa,bb,isp)
     if ch is None:return False
     chs.append(ch);a.add((cs,qc))
  if not chs or(rels and(rels[0][0]&a)):return False
  rels.append((a,chs));return len(rels)>=2
 _fp_enum(B,r2l,_on);assert len(rels)==2 and not(rels[0][0]&rels[1][0]);b=[];a=[];wf=[];ws=[]
 for _,chs in rels:
  rf=0;w_f=0;w_s=0;stp=False
  for cs,qc,sc,tc in chs:
   assert qc<q_p;_,m2c,_,_,_,_,np=_scan_e16_strict(V,DS,cs,qc,sc,tc,_r2_for_cr(qc,cr_child),miss_f,miss_g,alpha_f,alpha_g,None,b_nb=min(B_NB,qc-1),ret_pts=True)
   w_f+=np
   if not stp:w_s+=np
   if m2c==0:rf=1;stp=True
  b.append(rf);a.append(len(chs));wf.append(w_f);ws.append(w_s)
 return a[0],a[1],b[0],b[1],wf[0],wf[1],ws[0],ws[1]
def _scan_e16_deg32_24(V,side_i,q0,s0,t0,r2l,lp_max):
 mul15,isp=V._mul_z,V._is_prime;sqr15=V._sqr_z;fnq=_fast_norm_q15;W1=V._YPOW[5];W2=V._YPOW[10];assert lp_max<q0
 def _sm32(n):
  if n<=1:return True
  while True:
   g=math.gcd(n,_P_SM32)
   if g==1:break
   n//=g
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
 B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];seen=set();cnt=[0,0];_wc=_in_c30_wedge
 def _on(vv):
  if not(vv[0]or vv[1]or vv[2]or vv[3]or vv[4]or vv[5]or vv[6]or vv[7])or not(vv[8]or vv[9]or vv[10]or vv[11]or vv[12]or vv[13]or vv[14]or vv[15]):return False
  aa=vv[:8];bb=vv[8:]
  a2=sqr15(aa);a3=mul15(a2,aa);a4=sqr15(a2);b2=sqr15(bb);b3=mul15(b2,bb);b4=sqr15(b2);w2b3=mul15(W2,b3);ng=abs(fnq([a3[i]+w2b3[i]for i in range(8)],mul15))
  if side_i==0:
   if ng%q0:return False
   ng//=q0
  if ng==0:return False
  ab3=mul15(aa,b3);wb4=mul15(W1,b4);nf=abs(fnq([a4[i]+ab3[i]+wb4[i]for i in range(8)],mul15))
  if side_i==1:
   if nf%q0:return False
   nf//=q0
  if nf==0 or(nf,ng)in seen:return False
  seen.add((nf,ng));cnt[1]+=1;na=abs(fnq(aa,mul15));nb=abs(fnq(bb,mul15))
  if na and nb and math.gcd(na,nb)==1 and _sm32(ng)and _sm32(nf):cnt[0]+=1
  return False
 _fp_enum(B,r2l,_on,wedge=True);return cnt[0],cnt[1]
def _decode_embedded_h5(b85_txt,V):
 blob=lzma.decompress(base64.b85decode("".join(b85_txt.split())));lj,l1,l2,ls,ld=struct.unpack_from("<IIIII",blob,0);off=20;data=json.loads(blob[off:off+lj].decode());off+=lj
 def _ut(b,w):n=len(b)//w;return bytes(b[j*n+i]for i in range(n)for j in range(w))
 def _dec24(b):
  buf=_ut(b,17);out=[];pq=0
  for o in range(0,len(buf),17):flg,dq,r2l,mr,m2,sv,mur,mu2=struct.unpack_from("<BIHHHHHH",buf,o);q=pq+dq;pq=q;sd=flg&1;a=(flg>>1)&1;s=_phi15_roots(q)[(flg>>2)&7];t=_roots24(sd,q,s)[(flg>>5)&3];out.append([sd,q,s,t,a,r2l,mr,m2,sv,mur/100.0,mu2/100.0])
  return out
 def _decsib(b):
  buf=_ut(b,19);out=[];pq=0
  for o in range(0,len(buf),19):flg,dq,r2l,nc1,nc2,f1,f2,wf1,wf2,ws1,ws2=struct.unpack_from("<BIHBBBBHHHH",buf,o);q=pq+dq;pq=q;sd=flg&1;s=_phi15_roots(q)[(flg>>1)&7];t=_roots24(sd,q,s)[(flg>>4)&3];out.append([sd,q,s,t,r2l,nc1,nc2,f1,f2,wf1,wf2,ws1,ws2])
  return out
 def _dec32(b):
  buf=_ut(b,11);out=[];pq=0
  for o in range(0,len(buf),11):flg,dq,r2l,mok,npts=struct.unpack_from("<BIHHH",buf,o);q=pq+dq;pq=q;sd=flg&1;s=_phi15_roots(q)[(flg>>1)&7];t=_roots32(sd,q,s,V)[(flg>>4)&3];out.append([sd,q,s,t,r2l,mok,npts])
  return out
 data["rows_by_cr"]={"1024":_dec24(blob[off:off+l1]),"4096":_dec24(blob[off+l1:off+l1+l2])};off+=l1+l2;data["rows_sib"]=_decsib(blob[off:off+ls]);off+=ls;data["rows_deg32"]=_dec32(blob[off:off+ld]);return data
def verify_q15_exact_strict_h5(b85_path,V_mod,DS_mod=None,full_replays=False,hi_replays=0,all_replays=False):
 t0=time.perf_counter()
 if DS_mod is None:DS_mod=getattr(V_mod,"DS",None)
 if DS_mod is None:import q15_descent16 as DS_mod
 isp=V_mod._is_prime;mul_z,V=V_mod._mul_z,V_mod._norm_q15;assert((U_T-1)**2*(U_T**4-U_T**2+1))//3+U_T==P_T==7207 and U_T**4-U_T**2+1==R_T==601 and isp(P_T)and isp(R_T)and P_T%15==7 and pow(P_T,4,15)==1 and pow(P_T,2,15)!=1 and math.gcd(R_T,math.lcm(P_T**4-1,P_T**6-1))==1;assert P0_A%15==7 and pow(P0_A,4,15)==1 and pow(P0_A,2,15)!=1 and(P0_A**4-P0_A**2+1)%R0_A==0 and isp(R0_A)and math.gcd(R0_A,math.lcm(P0_A**4-1,P0_A**6-1))==1 and(2*2+2+1)%P0_A==0 and(4-(2+2))%P0_A==0 and pow(4,(P0_A-1)//3,P0_A)!=1;a_t,b_t=[2,-1,1,0,-1,1,0,1],[1,0,-1,1,0,-1,1,0];assert _fast_norm_q15(a_t,mul_z)==V(a_t)and _fast_norm_q15(b_t,mul_z)==V(b_t);CF_A=[2+V_mod._W[i]if i==0 else V_mod._W[i]for i in range(8)]
 def _nfg24(aa,bb):a3=mul_z(V_mod._sqr_z(aa),aa);b3=mul_z(V_mod._sqr_z(bb),bb);cgb3=mul_z(V_mod._W2,b3);cfb3=mul_z(CF_A,b3);return abs(_fast_norm_q15([a3[i]-cfb3[i]for i in range(8)],mul_z)),abs(_fast_norm_q15([a3[i]-cgb3[i]for i in range(8)],mul_z))
 nf0,ng0=_nfg24(a_t,b_t);assert nf0>0 and ng0>0
 for ar in(1,7,4,13):
  sa,sb=[0]*8,[0]*8
  for j in range(8):
   pw=V_mod._YPOW[(ar*j)%15]
   for i in range(8):sa[i]+=a_t[j]*pw[i];sb[i]+=b_t[j]*pw[i]
  cb=sb
  for _ in range(3):assert _nfg24(sa,cb)==(nf0,ng0);cb=mul_z(cb,V_mod._W)
 data=_decode_embedded_h5(Path(b85_path).read_text()if b85_path is not None else _EMBEDDED_H5_STRICT_B85,V_mod);tw=data["tower"];assert tw["p0"]==P0_A and tw["r0"]==R0_A and tw["deg_f"]==24 and tw["deg_g"]==24 and tw["b_fb"]==B_FB and tw["nA"]==NA_T and tw["nB"]==NB_T and tw["kA"]==KA_T and tw["kB"]==KB_T and tw["q_min"]==Q_MIN and tw["all_factors_strictly_lt_q"]is True and tw["disjoint_non_nested_radii"]is True;fb=data["real_2core_fb"];assert fb["b_fb"]==B_FB and fb["rels_2core"]<=fb["rels_collected"]and fb["f_retained"]+fb["miss_f_count"]==fb["f_total"]and fb["g_retained"]+fb["miss_g_count"]==fb["g_total"];A,z=float(fb["alpha_f"]),float(fb["alpha_g"]);miss_f_by_p,miss_g_by_p=defaultdict(set),defaultdict(set)
 for p,s,t in data["miss_f_ideals"]:assert p<=B_FB;_verify_ideal24(1,p,s,t,isp);miss_f_by_p[p].add((s,t))
 for p,s,t in data["miss_g_ideals"]:assert p<=B_FB;_verify_ideal24(0,p,s,t,isp);miss_g_by_p[p].add((s,t))
 assert sum(len(v)for v in miss_f_by_p.values())==fb["miss_f_count"]and sum(len(v)for v in miss_g_by_p.values())==fb["miss_g_count"];K=_miss_kappa_tables(DS_mod,miss_f_by_p,miss_g_by_p);F0_c,KEX_c,K_bt,E=float(DS_mod.P.CANTELLI_F0),float(DS_mod.P.CANTELLI_KEX),int(DS_mod.P.K_BACKTRACK),float(DS_mod.P.C_CORR);assert F0_c==2.5 and KEX_c==0.009 and K_bt==2 and E==2.0
 def _cantelli_zero(mu):v=F0_c/mu+KEX_c;return v/(1.0+v)
 def _cantelli_lt2(mu):
  v=F0_c/mu+KEX_c;d=1.0-1.0/mu;return 1.0 if d<=0.0 else v/(v+d*d)
 def _cp95_zero(n,s=1e5):return math.ceil((1.0-0.05**(1.0/float(n)))*s)/s
 def _raw_arm_stats(xs,seed_id,mus=None):
  n=len(xs);df=n-1;inv_n=1.0/n;inv_df=1.0/df;inv_dfb=float(n)/(df*df);mn=sum(xs)*inv_n;vr=sum((x-mn)**2 for x in xs)*inv_df;fano=vr/mn;khat=max(0.0,(vr-mn)/(mn*mn));ub=F0_c*mn+KEX_c*mn*mn;rb=random.Random(20261212+seed_id);_ch=rb.choices;_sp=math.sumprod;B=2000;bk=[];br=[]
  for _ in range(B):
   s=_ch(xs,k=n);sm=sum(s)*inv_n;sv=(_sp(s,s)-n*sm*sm)*inv_dfb;bk.append(max(0.0,(sv-sm)/(sm*sm)));br.append(sv/(F0_c*sm+KEX_c*sm*sm))
  bk.sort();br.sort();n0=sum(1 for x in xs if x==0);nl2=sum(1 for x in xs if x<2);nl8=sum(1 for x in xs if x<8);assert nl2==0
  d=dict(n=n,min=min(xs),max=max(xs),mean=round(mn,2),var_raw=round(vr,3),fano_raw=round(fano,3),k_hat_raw=round(khat,5),var_raw_over_vh5=round(vr/ub,4),approx_boot95_k_hat=round(bk[int(0.95*B)],5),approx_boot95_var_over_vh5=round(br[int(0.95*B)],4),n_zero=n0,n_lt_2=nl2,n_lt_8=nl8,exact_cp95_p_lt2_ub=_cp95_zero(n,1e5))
  if mus is not None:b=sum(mus)/n;d["mu_pred_mean"]=round(b,2);d["obs_over_mu_pred"]=round(mn/b,4);d["cantelli_p0_zero_sum"]=round(sum(_cantelli_zero(m)for m in mus),2);d["cantelli_p_lt2_sum"]=round(sum(_cantelli_lt2(m)for m in mus),2)
  return d
 P={};u={};S=R=ab=al2=0;l={};aid=0
 for cr in data["radii_cr"]:
  crs=str(cr);recs=data["rows_by_cr"][crs];F=set()
  for r in recs:
   g,q,s,t,aq,r2l,m_r,m_2,sv,mu_r,mu_2=r;assert q>=Q_MIN>B_NB>B_FB and aq in(0,1)and 0<=m_2<=m_r<=sv and mu_r>=mu_2>0.0;_verify_ideal24(g,q,s,t,isp);orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3));F.add((g,orb));u[(cr,g,q,s,t)]=r
  assert len(recs)==200 and len(F)==200;l[cr]=F;arms={"f_ctrl":[r for r in recs if r[0]==1 and r[4]==0],"f_d1":[r for r in recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in recs if r[0]==0 and r[4]==0],"g_d1":[r for r in recs if r[0]==0 and r[4]==1]};assert all(len(v)==50 for v in arms.values());c2_s={}
  for k,v in arms.items():aid+=1;c2_s[k]=_raw_arm_stats([r[7]for r in v],aid,[r[10]for r in v])
  n0=sum(s["n_zero"]for s in c2_s.values());nl2=sum(s["n_lt_2"]for s in c2_s.values());nl8=sum(s["n_lt_8"]for s in c2_s.values());al=sum(r[6]for r in recs)/sum(r[9]for r in recs);am=sum(r[7]for r in recs)/sum(r[10]for r in recs);ak=sum(r[8]for r in recs if r[4]==1)/sum(r[8]for r in recs if r[4]==0);Y=max(s["fano_raw"]for s in c2_s.values());ah=max(s["k_hat_raw"]for s in c2_s.values());ae=max(s["var_raw_over_vh5"]for s in c2_s.values());X=max(s["approx_boot95_var_over_vh5"]for s in c2_s.values());cp200=_cp95_zero(200,1e5);assert n0==0 and nl2==0 and nl8==0 and Y<=1.45 and ae<=0.55 and X<0.75;S+=200;R+=n0;al2+=nl2;ab+=nl8;P[crs]=dict(C_R=cr,n_orbits=200,q_band=[min(r[1]for r in recs),max(r[1]for r in recs)],n_zero_2core=n0,n_lt_2_2core=nl2,n_lt_8_2core=nl8,exact_cp95_p_lt2_ub=cp200,cantelli_p_lt2_sum=round(sum(s["cantelli_p_lt2_sum"]for s in c2_s.values()),2),obs_over_mu_raw=round(al,4),obs_over_mu_2core=round(am,4),surv_d1_over_ctrl=round(ak,4),max_fano_raw=Y,max_k_hat_raw=ah,max_var_raw_over_vh5=ae,max_approx_boot95_var_over_vh5=X,arms_2core=c2_s)
 assert len(l[1024]&l[4096])==0 and P["1024"]["q_band"][1]<P["4096"]["q_band"][0];sib_recs=data["rows_sib"];I=set();J={}
 for ps in sib_recs:
  g,q,s,t,r2l,nc1,nc2,f1,f2,wf1,wf2,ws1,ws2=ps;assert q>P["4096"]["q_band"][1]and nc1>=1 and nc2>=1 and f1 in(0,1)and f2 in(0,1)and wf1>=ws1>0 and wf2>=ws2>0;_verify_ideal24(g,q,s,t,isp);orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3));I.add((g,orb));J[(g,q,s,t)]=ps
 assert len(sib_recs)==120 and len(I)==120 and len(I&(l[1024]|l[4096]))==0;W=len(sib_recs);f1_s=sum(r[7]for r in sib_recs);f2_s=sum(r[8]for r in sib_recs);ad=sum(1 for r in sib_recs if r[7]and r[8]);G=(f1_s+f2_s)/(2.0*W);T=ad/float(W);ac=G*G;w=T/ac
 def _wrat(i1,i2):
  m1=sum(r[i1]for r in sib_recs)/W;m2=sum(r[i2]for r in sib_recs)/W;fsub=[r[i2]for r in sib_recs if r[7]==1];mf=sum(fsub)/len(fsub);return m1,m2,mf,mf/m1,mf/m2
 mnc1,mnc2,mnc2f,r_nc1,r_nc2=_wrat(5,6);mwf1,mwf2,mwf2f,r_wf1,r_wf2=_wrat(9,10);mws1,mws2,mws2f,r_ws1,r_ws2=_wrat(11,12);rb_s=random.Random(20261299);_ch_s=rb_s.choices;B_s=2000;bf_l=[];bnc_l=[];bwf_l=[];bws_l=[];_st=[(r[7]+r[8],r[5],r[9],r[11],r[7],r[8]if r[7]else 0,r[6]if r[7]else 0,r[10]if r[7]else 0,r[12]if r[7]else 0)for r in sib_recs];inv_W=1.0/W;inv_2W=0.5*inv_W;_sum=sum;_zip=zip;_map=map
 for _ in range(B_s):
  sf,s5,s9,s11,nf1,sb,s6,s10,s12=_map(_sum,_zip(*_ch_s(_st,k=W)))
  if sf:pf=sf*inv_2W;bf_l.append((sb*inv_W)/(pf*pf))
  if nf1:k_f=W/nf1;bnc_l.append((s6/s5)*k_f);bwf_l.append((s10/s9)*k_f);bws_l.append((s12/s11)*k_f)
 bf_l.sort();bnc_l.sort();bwf_l.sort();bws_l.sort();bf95=bf_l[int(0.95*len(bf_l))];bnc95=bnc_l[int(0.95*len(bnc_l))];bwf95=bwf_l[int(0.95*len(bwf_l))];bws95=bws_l[int(0.95*len(bws_l))];assert 0.25<=G<=0.55 and w<1.15 and bf95<1.40<E and r_nc1<1.30 and bnc95<1.50<E and r_wf1<1.30 and bwf95<1.50<E and r_ws1<1.30 and bws95<1.50<E
 U=dict(scope="pairwise_k2_depth1_failure_and_cond_work",n_parents=W,q_band=[min(r[1]for r in sib_recs),max(r[1]for r in sib_recs)],C_R_child=int(data["sib_cr_child"]),f1_fail=f1_s,f2_fail=f2_s,both_fail=ad,p_rel=round(G,4),p_both=round(T,4),p_indep=round(ac,4),C_corr_fail_emp=round(w,4),approx_boot95_c_corr_fail=round(bf95,4),mean_nc1=round(mnc1,4),mean_nc2=round(mnc2,4),mean_nc2_given_f1=round(mnc2f,4),C_corr_work_nc_emp=round(r_nc1,4),approx_boot95_c_corr_work_nc=round(bnc95,4),work_nc_cond_over_uncond_r2=round(r_nc2,4),mean_wfull1=round(mwf1,2),mean_wfull2=round(mwf2,2),mean_wfull2_given_f1=round(mwf2f,2),C_corr_work_full_emp=round(r_wf1,4),approx_boot95_c_corr_work_full=round(bwf95,4),work_full_cond_over_uncond_r2=round(r_wf2,4),mean_wstop1=round(mws1,2),mean_wstop2=round(mws2,2),mean_wstop2_given_f1=round(mws2f,2),C_corr_work_stop_emp=round(r_ws1,4),approx_boot95_c_corr_work_stop=round(bws95,4),work_stop_cond_over_uncond_r2=round(r_ws2,4),C_corr_charged=E)
 y=data["deg32_meta"];lp32=int(y["lp_max"]);d32_recs=data["rows_deg32"];Z=set();L={}
 for ps in d32_recs:
  g,q,s,t,r2l,mok,npts=ps;assert q>lp32 and y["q_band"][0]<=q<=y["q_band"][1]and 8<=mok<=npts;_verify_ideal32(g,q,s,t,isp);orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3));Z.add((g,orb));L[(g,q,s,t)]=ps
 assert len(d32_recs)==100 and len(Z)==100;aj=[r[5]for r in d32_recs if r[0]==1];ai=[r[5]for r in d32_recs if r[0]==0];assert len(aj)==50 and len(ai)==50;N=_raw_arm_stats(aj,101);M=_raw_arm_stats(ai,102);assert N["n_lt_2"]==0 and M["n_lt_2"]==0 and N["n_lt_8"]==0 and M["n_lt_8"]==0 and N["fano_raw"]<=1.0 and M["fano_raw"]<=1.0 and N["k_hat_raw"]==0.0 and M["k_hat_raw"]==0.0 and max(N["var_raw_over_vh5"],M["var_raw_over_vh5"])<=0.40 and max(N["approx_boot95_var_over_vh5"],M["approx_boot95_var_over_vh5"])<0.55;Q=dict(tower=y["tower"],C_R=int(y["C_R"]),n_orbits=100,q_band=[min(r[1]for r in d32_recs),max(r[1]for r in d32_recs)],all_factors_strictly_lt_q=True,n_lt_2=0,exact_cp95_p_lt2_ub=_cp95_zero(100,1e5),f4_32=N,g3_24=M);f=C=D=0;O=[];B=[]
 if all_replays:
  for r in data["live_ctrl"]:
   lk=u.get((1024,r[0],r[1],r[2],r[3]));assert lk is not None and lk[:9]==r[:9]and abs(lk[9]-r[9])<=0.01 and abs(lk[10]-r[10])<=0.01;mr,m2,sv,mur,mu2,fr=_scan_e16_strict(V_mod,DS_mod,r[0],r[1],r[2],r[3],r[5],miss_f_by_p,miss_g_by_p,A,z,miss_fns=K);assert(mr,m2,sv)==tuple(r[6:9])and abs(mur-r[9])<=2e-4 and abs(mu2-r[10])<=2e-4 and fr is not None and all(p<r[1]and p<=B_NB for p in fr[4]+fr[5]);f+=1
 for ch in(data["live_d2"]if full_replays else data["live_d2"][:1]):
  ps,pq,ps0,pt0=ch["parent"];c1=ch["c1"];c1s,c1q,c1s0,c1t0=c1[:4];c2s,c2q,c2s0,c2t0=ch["c2"];lk=u.get((1024,c1s,c1q,c1s0,c1t0));assert B_FB<c2q<c1q<pq and lk is not None and lk[:9]==c1[:9]and abs(lk[9]-c1[9])<=0.01 and abs(lk[10]-c1[10])<=0.01;_verify_ideal24(ps,pq,ps0,pt0,isp);_verify_ideal24(c2s,c2q,c2s0,c2t0,isp);_,_,_,_,_,fr0=_scan_e16_strict(V_mod,DS_mod,ps,pq,ps0,pt0,ch["parent_r2"],miss_f_by_p,miss_g_by_p,A,z,target_child=(c1s,c1q,c1s0,c1t0));assert fr0 is not None and all(p<pq for p in fr0[4]+fr0[5]);r1r,r12,rsv1,ao,ap,fr1=_scan_e16_strict(V_mod,DS_mod,c1s,c1q,c1s0,c1t0,c1[5],miss_f_by_p,miss_g_by_p,A,z,miss_fns=K,want_c2=(c2s,c2q,c2s0,c2t0));assert(r1r,r12,rsv1)==tuple(c1[6:9])and abs(ao-c1[9])<=2e-4 and abs(ap-c1[10])<=2e-4 and fr1 is not None and all(p<c1q and p<=B_NB for p in fr1[4]+fr1[5])and c2q in(fr1[4]if c2s==1 else fr1[5])and _find_deg1_child24(c2s,c2q,fr1[0],fr1[1],isp)==(c2s,c2q,c2s0,c2t0);f+=1;r2r,r22,rsv2,_,_,fr2=_scan_e16_strict(V_mod,DS_mod,c2s,c2q,c2s0,c2t0,ch["c2_r2"],miss_f_by_p,miss_g_by_p,A,z,b_nb=min(B_NB,c2q-1));assert(r2r,r22,rsv2)==tuple(ch["c2_exp"])and r22>0 and fr2 is not None and all(p<c2q for p in fr2[4]+fr2[5]);f+=1;O.append(dict(arm=ch["arm"],pq=pq,c1q=c1q,c2q=c2q,c1_m2c=r12,c2_m2c=r22,max_child_p_c2=max(fr2[4]+fr2[5],default=0)))
 for sr in(data["live_sib"]if full_replays else data["live_sib"][:1]):assert J.get((sr[0],sr[1],sr[2],sr[3]))==sr and _replay_sib_parent(V_mod,DS_mod,sr[0],sr[1],sr[2],sr[3],sr[4],int(data["sib_cr_child"]),miss_f_by_p,miss_g_by_p,A,z)==tuple(sr[5:13]);C+=1;f+=1
 for dr in(data["live_deg32"]if all_replays else data["live_deg32"][:1]):assert L.get((dr[0],dr[1],dr[2],dr[3]))==dr and _scan_e16_deg32_24(V_mod,dr[0],dr[1],dr[2],dr[3],dr[4],lp32)==(dr[5],dr[6]);D+=1;f+=1
 for af in data["live_hi"][:int(hi_replays)]:
  cr_h,at,rh=af["cr"],af["arm"],af["rec"];lk=u.get((cr_h,rh[0],rh[1],rh[2],rh[3]));assert lk is not None and lk[:9]==rh[:9]and abs(lk[9]-rh[9])<=0.01 and abs(lk[10]-rh[10])<=0.01;mr,m2,sv,mur,mu2,fr=_scan_e16_strict(V_mod,DS_mod,rh[0],rh[1],rh[2],rh[3],rh[5],miss_f_by_p,miss_g_by_p,A,z,miss_fns=K);assert(mr,m2,sv)==tuple(rh[6:9])and abs(mur-rh[9])<=2e-4 and abs(mu2-rh[10])<=2e-4 and fr is not None and all(p<rh[1]and p<=B_NB for p in fr[4]+fr[5]);f+=1;B.append(dict(C_R=cr_h,arm=at,q=rh[1],m_raw=mr,m_2c=m2,surv=sv,mu_raw=round(mur,4),mu_2c=round(mu2,4),max_lp=max(fr[4]+fr[5],default=0),bit_exact=True))
 assert f==(10 if all_replays else (7 if full_replays else 4))+len(B);return dict(protocol="strict_decreasing_2window_e16_k2_pairwise_raw_nonnested",all_factors_strictly_lt_q=True,disjoint_non_nested_orbits=True,raw_unadjusted_zero_fitted_multiplier=True,zero_heterogeneous_variance_pooling=True,deg72_24_algebra_verified=True,tower=tw,real_2core_fb=fb,cantelli_f0=F0_c,cantelli_kex=KEX_c,k_backtrack=K_bt,c_corr_charged=E,total_deg24_balls=S,total_deg24_zero_2core=R,total_deg24_lt_2_2core=al2,total_deg24_lt_8_2core=ab,exact_cp95_deg24_400_p_lt2_ub=_cp95_zero(400,1e6),exact_cp95_all500_p_lt2_ub=_cp95_zero(500,1e6),radii_summary=P,sibling_subtree_corr=U,deg32_24_e16_cohort=Q,live_replays=f,live_sib_replays=C,live_deg32_replays=D,live_d2_chains=O,live_hi_replays=B,wall_s=round(time.perf_counter()-t0,4))
_EMBEDDED_H5_STRICT_B85="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;4%3WPF(;I0(=<*a=dgnV&^$TXLQt}!yem8N&YDj#1jK6$dR@)CT;(R&n!)PR-h^{^qqEauLPsGU#h03%U(DSG)IiEX}3-?fWmDZftp#yq;}Q0*S?}ynX!INMlkO|&9@Al2Lu{H4?y5=gHM7^DGW5{lGFc_JBa(thVnspvU5Pzn7G_uFIs^xw@Iwgd;7H`jabQsZzHUbR8l#}+I^$g4)SphnF35u2;=T2F9J9J^QVO-jk08qLo7eKtWmW6zCuiI-^nQ-3t1<G=N+p*40?x}QFzV;tQ$oQSq*t2{_M#y7JNmTm>CBZqatq|BJ>cj5e2k5y?v5*#s0W}WFPR@F&d(8H^g^MB-6@-XNVju#B7h^Sfvjg0OyWUs{BzGr(A5NBdMT2Yn{J{0@;o^?5=8G?~O<Ccy>XI;}kQYrsx6l+ZXM?R!DJ&ptiRJl=<lOL&7<JG;}KK=~_efO-nc9LI-_hLIJU~8Inh4us3=A!=xW@-^PW0yU}>xgx!ag0D4RL#5doZ&`+A7*-!SwLB{7$z2zJ7lQ?e9A(xFnbL!`=#jNm@@9W_?od;nWi!&{+{JFj)3YX2>TJwW{>T1N<Qh3FC2QXy+PVz&KEO}`X<3*51AdA9y;-kRkyO*#JhLpw3%#`l>QuQIInJup@VCpqdiv^7fr#Kt-*#0Xaq}G#y!P69wBo&>|_*^szg0g>jceIa0KJsomcC>fIt_37~M7y<u4<H7#)J<?EIa_@;{zB0(rQ}IQ?5OoopWn=1_Xeg5FECSrqpOX4foF}J_yt`WXHZ`@i&X-eagJjah}!XE3_|wI7K4F1gcT5g_}AMNGs9!Tfn6E9$ZZ~T%YA%Rc`_tvn6^hT>+&ZIZlhc^4>_wGQ$$dtgZvIZkM-@CFOL!b=2t1=wbsr2U5eL1y=8c{b&ywbY8)L#P-1}Aq=Bqxsbrm>kApdAJ3BgVO5Z&J>mrrL5#%Q~gwvw{Ar<BZ9(UuaYT#}I(vdl<e~I4Ly3*M4k>Rdec_*cPa7U9*O#h2w7(ce%rI!8k8|gfvijX(r-$91vn+=J~fLx<Ox{mP!=aDxqJj11{gfe>~0v;X=RBlP=Y=4<}t;q&QjZ~z1C*MpCEZPN2Na~}}(J{W3=~R)i)x(-;aCtL}KKO?TXrFw0Nzh@Kkd?filDjO(H*+zD&8FIv@Ty*SUMY+-jeiuA=fU=_h|E2M{R=e6rM+ted2Ce5zj%!B{Smrp7#l(wP<NN})&Z14$Icps7zC4T48#eJDQyB^-_uZ*TOwIH2p~^zxAS|I!4{e1{|-MMQQ&^#Tc~DJfyT2tZs+A3gpzMJ=Q}JoIbd_3%fXV?m48-W+)YLH#Ex21w0I!k>*b^n8vNuHM2|}!JO0yF)?e6>V+!f7-G<mqY}Mg{*3~vZb~GEJTOruN3FQ)b%S*lEx<psqdxy_Lven6&W-FHrvsBtSAD&$?w>oV67rLl_8_{k}5wutM@%}Wj<E10kwpZKQK?0e_Y+s9iUtbG04yeB%>Hz3+Ehv)131#s}+uAu(`p^hu+W_XgXK>aWJlR6|(h|1jrVwUY$b|_1>Ph8gPf~TUIs=HduOLt1J~T%82$XCV)h;3NgM)2KA%y^b<K#`!HUYM27RE115}JN+n@+xYczazo*_;RhNztP(JR0}*JtQa*FuC(UE`#+OKNCJ?br;-7xmv3%?q3W}E@p*K3*F%G!YUi`j@s#9WuDSl_wuLRGTNmM5Rt+_eNKrza#w~X#x^rBc{TgL*2beUo)W{$7;R}wD4;&iVJH)gb8d!jt5{3X@%m(~FqgFHf&`A^tEX}=bm`To&Sqiit3u*qx$aA*hwe>*#-{I`x4Xne?hy7`xcg4ff-{vcN>U>pHx(I;>EG<?w|~a5__?NOqsBfAWKCHDA~0W2YuQSS(X!KQiWj!qjFHv7Y-&2CXP}Ha_Vs7(wKOlNL!ETkxmU*#NV4?vaA|U&#Z|)a*GLiE4zBG`%YHDHkHsX`aBxo~M0j4N_Kdltu;_bO5w%V8{mR@itO?*&Z9z{IFdFA22%WZ!C{fB(4el9=JIS<k-lfB+Psl!@M?Mcy+wlmlMyMDbiT88uvAeUHJ-?MG;cAJzhZh}w+zKLh%-6oGQ$`0qq!4f+wEUMJyTBx7F&1shqmVZmHlaApuCL<nXIFeHqSILX)jb)rJ9iiTHt8<pI(f@|@7kgxp`BvZB354?2W|EKbibi#Ild3!qK$V1OyBEUnFpbmDF#yZrv0=N*ys+@^@NLRP&-yPh#H_eTWjK<0wHmW!lIIpR#prKH50YCZw`X)mZ0rY3PL8wVf67@7)q(4{mtFB^skp2L?zUWd0^*=S+tM#@z=>`koGYF-P6P0Ul?fF$>atOdJDA1B@|R+3)L{_f}UL0j~kvQfdHZko}POu{uxt^Q)^a9u@j1Qg>RQ5H1G6rO?(#-#?TO`JW8lcaOnT6?=!6)%&hMvcJHbUs4Yo#-`?{ktDwKdNeHo>zf@kG0KTSIMD7(3=R}Y=xu#5{J^7=q&wN#)_A>bq((*f<k99zc8q!yX@VdmmZB~(`&g^@Nj~ii7;t1J@f=mpRS}-+`gFy+Bz(SbFk1$<~T>hT5t;lo5(VoZo$!7^w#$RfY`~!!ZXcd$w!ETX@+Ujl^>3*1Q>H|Q^)b>K=Rqb#S3kCf!hP3Z@NwypX37ZcE?S4^Jf{^>=Bh1X*(@0S<3d4lg#nPXID|%B9Z$7id^EmG3A?@4(od;y*ChvRW;@hvU`!sFv1E+4Tx}2IZBo<@f^b64uswy&&bZ56qUSfKnYx)`2=Z<O>TlyD<66`112=T15TFzX#P>WwyN$^Mz8Vb3Dz%<}6O6H7jL)D3JiH+Z9ErKb;pGOO)`0_T3BlNqe<T^-a6^CsHx-3L#N-5d{+zXA!M*a#eG^GKk=v;fPUah!A^R_!$Y#VXEh0TyzQA@aUhzoKuoCWaDAY?RU=$n4Rrrn`W^4q;mV@J;g)c`L4j3otA;!q9Omp0Q)W>K?eLpB^nn}prQ;pta<;o${;1Fl<~HQX{|tOdjt>)cgL#{2L7pqh4%8iSTp>bBuxXvrorX{)8Xf|6A}weEQ|HkK8=vb%*sG2XH2@0t&R(WjzPa1YPg-x9ZWJ_b<e<aH0Gyb7ULedj3EEa~WrQ=rddb1~Z>toOjHUglT`c=2q5$Eb2n-1_kNpY?=WrQi@|3Xj&m0&FHze%fTTqGrfs-E$Hnm?T7i@K>#WMEvQ>RJII0+dJf%v)>mWDOMB8g^NCU_kQcG_Oxi{2sz@(>G|=|IWV+_C1;fB##AvHi1Q>6h9^ew$;XhoRZovLrW&C+GqZ#2_`v&6uP#r43@szX$eX1=J5YI<(gzs>#7VBvp+#0_RjtNMt8>tpY5qYPRd~4r8KJbp*vv!dUkV?e-REee96f3kG_cIo2%3-DeHE}PDwWJe4k`tgKo;LlEl+H3Z;@*|r3E^dokw+{rW#i?wL_RmN;bqBtYlN{5URN#0Iso)@)mbN9TQQ^GfBg^`x)9Vz@EM4lbO~C^p340xnV$$Gwk$o%E)@cIzwzL8ABTK8i<n=E(`KGtvuakUY|G}yMar@jZ?bLK^HgPkdMadcJk*I!I7$+iB8I<yDS?0FDQ&HMoNr*5NoWtKK&fdxYpizM~FL153cqiqQ8A03OlPMDlnGESU_yr&2sf6l$EY+R_0==ety2z^z}GTj$o9eD9a#817+(-QD2!9E}_yH5`NNuxb`JFD+ee_`j}WK%xq4k!Y6Jgbq%9gn!XKck57B5Z;G}}24o+R&|7Nk<N$8bQ`_CWSH~VL;e6W9>zF%i%n*up=*@*;<4NB`fIJ9(EA+^Zh{HzbUfXq)XzB{GP0*U(3|;ERtvM$xZ<)Knd{g+^esGnPFQ2{v?LN~V_?@`RE$v4g|Hq%8;GAkk>O}U{$gChC+_zS1AMPL?-F6LPt5vmQuuPaLolp1RqCtaHOyFsG`FyxL{GRPo!f6ItwP0tLA56F}uLGu4&;J66ie46P?FB3W8^N3XrqYvr6#1MClXj4WZar`3h%-~Uk6+xNx7g`1XC3~Zn@?b+f?)gKvtLN=AQIcS6QMedFuqk(Pn<9YWV$QC83C3yH_lWAuR%V_MI;u3AZIjNb6QmKKAKZ!<|MpfGgicGPZHtqqC^z#o$D8r|1^aPol%JGb~p(v`@@d^Xp!{aR!FIPxIVK6px&oH?wnE>L%|$~uug|fBU+`Q?yAQJL^4xLezRLq7|!K+w>I5#+i>Mj;W@!R6<5mu@`HyOc@uSqiYK28a44)2x)<xYreS|@PXdnJz^@8W;f#-)L3B8-<aFZHxd(m?vha7=$c?axX3@zTZMeoJQZ2r~=kdlOb~oxCYfO%wi&wgr<{SC*JHcR_BJ&2yc*j1EP7@4w!iOhZUIL(?kE2>_m15CVuE-$Ql1x3_ZvOg{gxi{<urM2BVi(lK59bBW;<wcRR?DO%-`<=;wR`3@l(=QlIS%tJ*vKzCyg0Y}J<_L-ZJBvwHX;*av`uT!+6v_fy&auZ=fv5V;@lT-Xu_r_7R8@8T?3SDFuufS4~n!XQJy}#fc(Y9B{VS(2NTJh2ncB8)uDqjXT$)%agvemQ{I>iuzq+odwCn9IVzg!VBD2q)Zzm;>mk53*NMzkKWnF~T*ife-iihsAAIyop!A}=dE4k6mq#9CHvV0J=ILUR=t?|!wIHk+sl#l8*EzXj!$=dji%TK<VrAmmpB{JxFh3YiKWV@RrneZ0Er(W}Op-FoZnkR-&@K`11wsP;qeOn*uS@~sW8AXnmX%Rl`CpPLtgGoe3bhGfvhlUasq|>xA&Z~bp^N*wWWOZpqlewgBt!I*&H%<s9WyM<=#0VkOJn{bQ?--32qJ}=uN2cNF%2XPi7c5&U^;l2`6kda*oH6P?Jd7r`VCo+f>qN^tj3R$y6Ol^=GDtef*LOtr*9piqBCd0Kdw%y@BN5^+&W)+PN=4ia*f7yb&Y(a%ii0ir>VO|TA(d)WQv#q!G*`1>^7a-j^PrNvSGl`BqN1oE!#KrU-TtzNFc_Q>vB1+!q}SBuymv^_XkjJ&(tC|*z)&@TCRA$x1`Bt1xk%gtW_iF7wGt0lCuc!hW8KXaIE?0M1(SOq1`P^8Lc0>BLoe+e<XQ<>rGkC1s_<kNgjgXdh=C+33Ry&%Lf$t9ZafRG<o|F`s5vGR-5R{V(19@j*fu9t58z69b3%E*H^v2`hZn+tWQ}p-Jw*iP3wmtv}%x+|7qVC7^)`2&g^CUX1K;vPwU;Td0Zl=6n}i#nhi?(DIOlOYL3m=g${6~5H$LlnfU&d0_?O@g+N-(FX0=!lu;vdZACt)-`;IWdMf^VZ(e1z&0v3C+D}WWz#Y%38sZv4TvzAUb7!;-)#V7))rWeCHX;Py094%sbuWu0Q}vHsl2`Mi(lz9NzXA8}_15gk3ZUqz6-+GVEu(zYoFqrEkD||CA7$Ja8R6JExbMBH1ly5#P7|A$NW;dbYmxF#n?q*GZ%BE=PsMi^xC{8<RmCM;P1s~i-2<10RvZkB&Pr{rNu%g`vn-AQX>3Tmi5Z0~$DgrspBp0S+B^qJT;Yg=o3;PzUs)JgI5qtI!z|GUB8<^2aS&#n=$e8ec9XPa;R2IRWMQ&f=vfH4t4@d)VIlHHqP<yBdrB)HImHPXE@jFynikl)bmvz%_LA-6tN(nD0K?S-On`sVEVjR3fb@8_nZy2~D^8-<jY#Z)JVB-vU#fp#eYyg#x-n&HqLF#2f?vRu-%Vj>|DMD-GoYow)5Q%Lv9qABl3@CRl14UXh`r$omtCJ(b?x*V?5(FsV@I!%`e#JMs1Vfv=85o|v2b1E+7WoTl1SCR?BH#-t8t_!(%6m=@7A~`s(rmFg8}K-Hb2qKI<)B@hI7Q!`i-`{XFXw5cW}G_zsv*uV{#wU0_H<)zb$S+Ok#KEjH4SJXx3NE)EdN4^Py~UjRPLgA;MZ6rq_t9g8=f_TK~xd8^cLA`Ja>L*hrGFyBYw<=H|M`6KOxL1Iny)!0^dL(X&cL(Nn987H6^-92B97q4i4Oszu$jTk>*Ggk(1|aN)Z$<1>IkrG&I6ob5D~g~>#GNn$80sY~t9ZN0B=M?Ui0Yk!mI_`^d$PZ!lpHC=~T%5@5lb0Fd^$Ip~KA4hrP$l8yxII%IKw;Q&+M~<=}NrwgfHGPKjGmO!ROQ&apTqr~VC?^9%od}s4GZOBg-dztmR76AKD>O`eZ1o^5(|z4RRX5}U3`VKUe;?vFro^6enyzKBVb`AF^4b7S;VR?|e3kUyer(bh4aMT5*vmU6XkWKT4b6M~cD*Z}Q!OT3kI%yE&Ixv%EOS<S9!^q`LP}nX*7L@jFVpKEXKJ>NM+waNf^RR>JDvB@Td_NRGz{&>ND%Pl%0hnO3|)9knTP07W~svCq(x8wUN%i{_L1A<ScK&;@`j^ynz>0L_%aHbZ?mzWtu;?un9#R~jRT7yEND-DSJ^+iI1*_Hgtg$vPfs>6fN}&q>?uV??}$eJ%HpC&1-?{HvP73>*ywv5zbMeoZ<F#mXEEw_-nCc%KpJbps7`kCrmHmqAkXJgwhW4j5JJWFo%&Y=1?*}lh`2L$Xt?quirx>z6{!!a;r2m_dk(9+$4epu*?=8YiAzz{N&sm=&(|F49E~JKnsyk!00000_IQePcTdMT00HVK`eOh9MhkH!vBYQl0ssI200dcD"
