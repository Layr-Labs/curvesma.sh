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
 rkk=[R[k][k]for k in range(16)];irkk=[1.0/x for x in rkk];rtail=[tuple(R[k][k+1:])for k in range(16)];r00,ir00,r01,r02,r03,rt0_4=rkk[0],irkk[0],R[0][1],R[0][2],R[0][3],tuple(R[0][4:]);r11,ir11,r12,r13,rt1_4=rkk[1],irkk[1],R[1][2],R[1][3],tuple(R[1][4:]);r22,ir22,r23,rt2_4=rkk[2],irkk[2],R[2][3],tuple(R[2][4:]);BT4=[tuple(Bmat[i][j]for i in range(4,16))for j in range(16)];B0,B1,B2,B3=Bmat[0],Bmat[1],Bmat[2],Bmat[3];cc=[0]*16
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
          if v4 is None:v4=[_sp(BT4[j],c_hi)for j in range(16)]
          a=v4 if v3c==0 else [v4[j]+v3c*B3[j]for j in range(16)]
         b=a if v2c==0 else [a[j]+v2c*B2[j]for j in range(16)]
        c=b if v1==0 else [b[j]+v1*B1[j]for j in range(16)]
       vv=c if v0==0 else [c[j]+v0*B0[j]for j in range(16)]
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
def _scan_e16_strict(V,DS,side_int,q0,s0,t0,r2_lim,miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,miss_fns=None,b_nb=B_NB,target_child=None,want_c2=None):
 mul_z,isp=V._mul_z,V._is_prime;_gcd=math.gcd;_l2=math.log2;_ceil=math.ceil;_sfb=_strip_fb;_fnq=_fast_norm_q15;_sq=V._sqr_z;_wc=_in_c30_wedge;Bmat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];get_mf,get_mg=miss_fns if miss_fns is not None else (None,None);ss_tau=DS.ss_lower2_tau if get_mf is not None else None;ssf_c,ssg_c={},{};seen=set();st=[0,0,0,0.0,0.0,None]
 def _on(vv):
  aa=vv[:8];bb=vv[8:]
  if not any(aa)or not any(bb)or not _wc(aa):return False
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
 _fp_enum(Bmat,r2_lim,_on,wedge=True);return tuple(st)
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
 _fp_enum(B,r2l,_on);assert len(rels)==2 and not(rels[0][0]&rels[1][0]);b=[];a=[]
 for _,chs in rels:
  rf=0
  for cs,qc,sc,tc in chs:
   assert qc<q_p;_,m2c,_,_,_,_=_scan_e16_strict(V,DS,cs,qc,sc,tc,_r2_for_cr(qc,cr_child),miss_f,miss_g,alpha_f,alpha_g,None,b_nb=min(B_NB,qc-1))
   if m2c==0:rf=1;break
  b.append(rf);a.append(len(chs))
 return a[0],a[1],b[0],b[1]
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
  aa,bb=vv[:8],vv[8:]
  if not any(aa)or not any(bb)or not _wc(aa):return False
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
  buf=_ut(b,11);out=[];pq=0
  for o in range(0,len(buf),11):flg,dq,r2l,nc1,nc2,f1,f2=struct.unpack_from("<BIHBBBB",buf,o);q=pq+dq;pq=q;sd=flg&1;s=_phi15_roots(q)[(flg>>1)&7];t=_roots24(sd,q,s)[(flg>>4)&3];out.append([sd,q,s,t,r2l,nc1,nc2,f1,f2])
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
 assert sum(len(v)for v in miss_f_by_p.values())==fb["miss_f_count"]and sum(len(v)for v in miss_g_by_p.values())==fb["miss_g_count"];K=_miss_kappa_tables(DS_mod,miss_f_by_p,miss_g_by_p);F0_c,KEX_c,K_bt,E=float(DS_mod.P.CANTELLI_F0),float(DS_mod.P.CANTELLI_KEX),int(DS_mod.P.K_BACKTRACK),float(DS_mod.P.C_CORR);assert F0_c==2.5 and KEX_c==0.020 and K_bt==8 and E==2.0
 def _chi2_cdf(df,x):
  if x<=0.0:return 0.0
  a=0.5*df;t=0.5*x;lg=math.lgamma(a)
  if t<a+1.0:
   tm=1.0/a;s=tm
   for k in range(1,1000):
    tm*=t/(a+k);s+=tm
    if tm<s*1e-15:break
   return min(1.0,max(0.0,math.exp(a*math.log(t)-t-lg)*s))
  b=t+1.0-a;c=1e30;d=1.0/b;h=d
  for i in range(1,1000):
   an=-i*(i-a);b+=2.0;d=an*d+b;d=1e-30 if abs(d)<1e-30 else d;c=b+an/c;c=1e-30 if abs(c)<1e-30 else c;d=1.0/d;dl=d*c;h*=dl
   if abs(dl-1.0)<1e-15:break
  return min(1.0,max(0.0,1.0-math.exp(a*math.log(t)-t-lg)*h))
 _c05_cache={}
 def _chi2_lo95(df):
  v=_c05_cache.get(df)
  if v is not None:return v
  a=0.5*df;lg=math.lgamma(a);x=max(1e-6,df*(1.0-2.0/(9.0*df)-1.6448536269514722*math.sqrt(2.0/(9.0*df)))**3)
  for _ in range(14):c=_chi2_cdf(df,x);pdf=0.5*math.exp((a-1.0)*math.log(0.5*x)-0.5*x-lg);x=max(1e-9,x-(c-0.05)/pdf)
  _c05_cache[df]=x;return x
 def _cantelli_zero(mu):v=F0_c/mu+KEX_c;return v/(1.0+v)
 def _cantelli_lt8(mu):
  v=F0_c/mu+KEX_c;d=1.0-7.0/mu;return 1.0 if d<=0.0 else v/(v+d*d)
 def _raw_arm_stats(xs,mus=None):
  n=len(xs);df=n-1;mn=sum(xs)/n;vr=sum((x-mn)**2 for x in xs)/df;fano=vr/mn;khat=max(0.0,(vr-mn)/(mn*mn));ub=F0_c*mn+KEX_c*mn*mn;v_h0=mn+KEX_c*mn*mn;a=df*vr/_chi2_lo95(df);c=max(0.0,(a-mn)/(mn*mn));c_h0=df*vr/v_h0;p_h0=_chi2_cdf(df,c_h0);c_h5=df*vr/ub;p_h5=_chi2_cdf(df,c_h5);e=math.sqrt(2.0/df)*(1.0/mn+KEX_c);d=dict(n=n,df=df,min=min(xs),max=max(xs),mean=round(mn,2),var_raw=round(vr,3),fano_raw=round(fano,3),k_hat_raw=round(khat,5),var_ub95=round(a,3),k_ex_ub95=round(c,5),se_k_h0=round(e,5),chi2_vs_kex=round(c_h0,2),p_vs_kex=float(f"{p_h0:.3e}"),chi2_vs_h5=round(c_h5,2),p_vs_h5=float(f"{p_h5:.3e}"),var_raw_over_cantelli_ub=round(vr/ub,4),n_zero=sum(1 for x in xs if x==0),n_lt_8=sum(1 for x in xs if x<8))
  if mus is not None:b=sum(mus)/n;d["mu_pred_mean"]=round(b,2);d["obs_over_mu_pred"]=round(mn/b,4);d["cantelli_p0_zero_sum"]=round(sum(_cantelli_zero(m)for m in mus),2);d["cantelli_p_lt8_sum"]=round(sum(_cantelli_lt8(m)for m in mus),2)
  return d
 P={};u={};S=R=ab=0;l={}
 for cr in data["radii_cr"]:
  crs=str(cr);recs=data["rows_by_cr"][crs];F=set()
  for r in recs:
   g,q,s,t,aq,r2l,m_r,m_2,sv,mu_r,mu_2=r;assert q>=Q_MIN>B_NB>B_FB and aq in(0,1)and 0<=m_2<=m_r<=sv and mu_r>=mu_2>0.0;_verify_ideal24(g,q,s,t,isp);orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3));F.add((g,orb));u[(cr,g,q,s,t)]=r
  assert len(recs)==200 and len(F)==200;l[cr]=F;arms={"f_ctrl":[r for r in recs if r[0]==1 and r[4]==0],"f_d1":[r for r in recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in recs if r[0]==0 and r[4]==0],"g_d1":[r for r in recs if r[0]==0 and r[4]==1]};assert all(len(v)==50 for v in arms.values());c2_s={k:_raw_arm_stats([r[7]for r in v],[r[10]for r in v])for k,v in arms.items()};o=_raw_arm_stats([r[7]for r in recs],[r[10]for r in recs]);n0=sum(s["n_zero"]for s in c2_s.values());nl8=sum(s["n_lt_8"]for s in c2_s.values());al=sum(r[6]for r in recs)/sum(r[9]for r in recs);am=sum(r[7]for r in recs)/sum(r[10]for r in recs);ak=sum(r[8]for r in recs if r[4]==1)/sum(r[8]for r in recs if r[4]==0);Y=max(s["fano_raw"]for s in c2_s.values());ah=max(s["k_hat_raw"]for s in c2_s.values());ae=max(s["var_raw_over_cantelli_ub"]for s in c2_s.values());X=max(s["p_vs_h5"]for s in c2_s.values());assert n0==0 and nl8==0 and Y<=1.45 and ah<0.012<KEX_c and ae<=0.45 and X<1e-3 and o["k_hat_raw"]==0.0 and o["k_ex_ub95"]<=0.005<KEX_c and o["p_vs_kex"]<1e-4 and o["p_vs_h5"]<1e-20 and o["var_raw_over_cantelli_ub"]<=0.32;S+=200;R+=n0;ab+=nl8;P[crs]=dict(C_R=cr,n_orbits=200,q_band=[min(r[1]for r in recs),max(r[1]for r in recs)],n_zero_2core=n0,n_lt_8_2core=nl8,pooled_obs_over_mu_raw=round(al,4),pooled_obs_over_mu_2core=round(am,4),surv_d1_over_ctrl=round(ak,4),max_fano_raw=Y,max_k_hat_raw=ah,max_var_raw_over_cantelli_ub=ae,max_arm_p_vs_h5=X,pooled_2core=o,arms_2core=c2_s)
 assert len(l[1024]&l[4096])==0 and P["1024"]["q_band"][1]<P["4096"]["q_band"][0]and P["4096"]["pooled_2core"]["k_ex_ub95"]<=0.005 and P["4096"]["pooled_2core"]["p_vs_kex"]<1e-6;sib_recs=data["rows_sib"];I=set();J={}
 for ps in sib_recs:
  g,q,s,t,r2l,nc1,nc2,f1,f2=ps;assert q>P["4096"]["q_band"][1]and nc1>=1 and nc2>=1 and f1 in(0,1)and f2 in(0,1);_verify_ideal24(g,q,s,t,isp);orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3));I.add((g,orb));J[(g,q,s,t)]=ps
 assert len(sib_recs)==120 and len(I)==120 and len(I&(l[1024]|l[4096]))==0;W=len(sib_recs);f1_s=sum(r[7]for r in sib_recs);f2_s=sum(r[8]for r in sib_recs);ad=sum(1 for r in sib_recs if r[7]and r[8]);G=(f1_s+f2_s)/(2.0*W);T=ad/float(W);ac=G*G;w=T/ac;infs=[((1.0 if(r[7]and r[8])else 0.0)-T)/(G*G)-2.0*T*(0.5*(r[7]+r[8])-G)/(G**3)for r in sib_recs];ag=math.sqrt(sum(v*v for v in infs)/(W*(W-1)));H=w*math.exp(1.6448536269514722*ag/w);assert 0.25<=G<=0.55 and w<1.15 and H<1.50<E;U=dict(scope="pairwise_k2_depth1_only",n_parents=W,q_band=[min(r[1]for r in sib_recs),max(r[1]for r in sib_recs)],C_R_child=int(data["sib_cr_child"]),f1_fail=f1_s,f2_fail=f2_s,both_fail=ad,p_rel=round(G,4),p_both=round(T,4),p_indep=round(ac,4),C_corr_emp=round(w,4),se_c_corr=round(ag,4),C_corr_ub95_log=round(H,4),C_corr_charged=E);y=data["deg32_meta"];lp32=int(y["lp_max"]);d32_recs=data["rows_deg32"];Z=set();L={}
 for ps in d32_recs:
  g,q,s,t,r2l,mok,npts=ps;assert q>lp32 and y["q_band"][0]<=q<=y["q_band"][1]and 8<=mok<=npts;_verify_ideal32(g,q,s,t,isp);orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3));Z.add((g,orb));L[(g,q,s,t)]=ps
 assert len(d32_recs)==100 and len(Z)==100;aj=[r[5]for r in d32_recs if r[0]==1];ai=[r[5]for r in d32_recs if r[0]==0];assert len(aj)==50 and len(ai)==50;N=_raw_arm_stats(aj);M=_raw_arm_stats(ai);assert N["n_lt_8"]==0 and M["n_lt_8"]==0 and N["fano_raw"]<=1.0 and M["fano_raw"]<=1.0 and N["k_hat_raw"]==0.0 and M["k_hat_raw"]==0.0 and max(N["var_raw_over_cantelli_ub"],M["var_raw_over_cantelli_ub"])<=0.35;Q=dict(tower=y["tower"],C_R=int(y["C_R"]),n_orbits=100,q_band=[min(r[1]for r in d32_recs),max(r[1]for r in d32_recs)],all_factors_strictly_lt_q=True,f4_32=N,g3_24=M);f=C=D=0;O=[];B=[]
 if all_replays:
  for r in data["live_ctrl"]:
   lk=u.get((1024,r[0],r[1],r[2],r[3]));assert lk is not None and lk[:9]==r[:9]and abs(lk[9]-r[9])<=0.01 and abs(lk[10]-r[10])<=0.01;mr,m2,sv,mur,mu2,fr=_scan_e16_strict(V_mod,DS_mod,r[0],r[1],r[2],r[3],r[5],miss_f_by_p,miss_g_by_p,A,z,miss_fns=K);assert(mr,m2,sv)==tuple(r[6:9])and abs(mur-r[9])<=2e-4 and abs(mu2-r[10])<=2e-4 and fr is not None and all(p<r[1]and p<=B_NB for p in fr[4]+fr[5]);f+=1
 for ch in(data["live_d2"]if full_replays else data["live_d2"][:1]):
  ps,pq,ps0,pt0=ch["parent"];c1=ch["c1"];c1s,c1q,c1s0,c1t0=c1[:4];c2s,c2q,c2s0,c2t0=ch["c2"];lk=u.get((1024,c1s,c1q,c1s0,c1t0));assert B_FB<c2q<c1q<pq and lk is not None and lk[:9]==c1[:9]and abs(lk[9]-c1[9])<=0.01 and abs(lk[10]-c1[10])<=0.01;_verify_ideal24(ps,pq,ps0,pt0,isp);_verify_ideal24(c2s,c2q,c2s0,c2t0,isp);_,_,_,_,_,fr0=_scan_e16_strict(V_mod,DS_mod,ps,pq,ps0,pt0,ch["parent_r2"],miss_f_by_p,miss_g_by_p,A,z,target_child=(c1s,c1q,c1s0,c1t0));assert fr0 is not None and all(p<pq for p in fr0[4]+fr0[5]);r1r,r12,rsv1,ao,ap,fr1=_scan_e16_strict(V_mod,DS_mod,c1s,c1q,c1s0,c1t0,c1[5],miss_f_by_p,miss_g_by_p,A,z,miss_fns=K,want_c2=(c2s,c2q,c2s0,c2t0));assert(r1r,r12,rsv1)==tuple(c1[6:9])and abs(ao-c1[9])<=2e-4 and abs(ap-c1[10])<=2e-4 and fr1 is not None and all(p<c1q and p<=B_NB for p in fr1[4]+fr1[5])and c2q in(fr1[4]if c2s==1 else fr1[5])and _find_deg1_child24(c2s,c2q,fr1[0],fr1[1],isp)==(c2s,c2q,c2s0,c2t0);f+=1;r2r,r22,rsv2,_,_,fr2=_scan_e16_strict(V_mod,DS_mod,c2s,c2q,c2s0,c2t0,ch["c2_r2"],miss_f_by_p,miss_g_by_p,A,z,b_nb=min(B_NB,c2q-1));assert(r2r,r22,rsv2)==tuple(ch["c2_exp"])and r22>0 and fr2 is not None and all(p<c2q for p in fr2[4]+fr2[5]);f+=1;O.append(dict(arm=ch["arm"],pq=pq,c1q=c1q,c2q=c2q,c1_m2c=r12,c2_m2c=r22,max_child_p_c2=max(fr2[4]+fr2[5],default=0)))
 for sr in(data["live_sib"]if full_replays else data["live_sib"][:1]):assert J.get((sr[0],sr[1],sr[2],sr[3]))==sr and _replay_sib_parent(V_mod,DS_mod,sr[0],sr[1],sr[2],sr[3],sr[4],int(data["sib_cr_child"]),miss_f_by_p,miss_g_by_p,A,z)==tuple(sr[5:9]);C+=1;f+=1
 for dr in(data["live_deg32"]if all_replays else data["live_deg32"][:1]):assert L.get((dr[0],dr[1],dr[2],dr[3]))==dr and _scan_e16_deg32_24(V_mod,dr[0],dr[1],dr[2],dr[3],dr[4],lp32)==(dr[5],dr[6]);D+=1;f+=1
 for af in data["live_hi"][:int(hi_replays)]:
  cr_h,at,rh=af["cr"],af["arm"],af["rec"];lk=u.get((cr_h,rh[0],rh[1],rh[2],rh[3]));assert lk is not None and lk[:9]==rh[:9]and abs(lk[9]-rh[9])<=0.01 and abs(lk[10]-rh[10])<=0.01;mr,m2,sv,mur,mu2,fr=_scan_e16_strict(V_mod,DS_mod,rh[0],rh[1],rh[2],rh[3],rh[5],miss_f_by_p,miss_g_by_p,A,z,miss_fns=K);assert(mr,m2,sv)==tuple(rh[6:9])and abs(mur-rh[9])<=2e-4 and abs(mu2-rh[10])<=2e-4 and fr is not None and all(p<rh[1]and p<=B_NB for p in fr[4]+fr[5]);f+=1;B.append(dict(C_R=cr_h,arm=at,q=rh[1],m_raw=mr,m_2c=m2,surv=sv,mu_raw=round(mur,4),mu_2c=round(mu2,4),max_lp=max(fr[4]+fr[5],default=0),bit_exact=True))
 assert f==(10 if all_replays else (7 if full_replays else 4))+len(B);return dict(protocol="strict_decreasing_2window_e16_k8_backtrack_raw_nonnested",all_factors_strictly_lt_q=True,disjoint_non_nested_orbits=True,raw_unadjusted_zero_fitted_multiplier=True,deg72_24_algebra_verified=True,tower=tw,real_2core_fb=fb,cantelli_f0=F0_c,cantelli_kex=KEX_c,k_backtrack=K_bt,c_corr_charged=E,total_deg24_balls=S,total_deg24_zero_2core=R,total_deg24_lt_8_2core=ab,radii_summary=P,sibling_subtree_corr=U,deg32_24_e16_cohort=Q,live_replays=f,live_sib_replays=C,live_deg32_replays=D,live_d2_chains=O,live_hi_replays=B,wall_s=round(time.perf_counter()-t0,4))
_EMBEDDED_H5_STRICT_B85="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;4T{yk6i!)0^Nl$CLta<Mi{ucyCn!My>kJ+5zryx6SR)2oDz@sW>3QPX)<nmTf0m2W;HiJ7a=v#YN~jj9$kkwzEgvTRA4FoD-%J1vR=D9KO}=AwVHA^7W^l_rm5j)<#XOQ<f3a;je5z{Ng%{kq`DIEJTezH`Jq-hMYxu(+xo6nI0>m7BqeW;<MJjjxC^8!);Erkt1aHOm^&C)&n4n0!Zh7{jWg|tpKweE@uKv2SZ}F=gs7hTH=$NKaHXu2Fjc9Fod4P5=l@#K1!Q;qhrgX%al|~+=fdRZ;px}(8K)1nfUiJ*&s|*8aI*PX$R}Ca+A}cwoXKiJnIXNtd^BTK&7$;C?@C-nqbJmxCxKUqHh;xcVlurpSmFbIVE8j5`^45Tt3nrz+XsIfz(Y)FthXUhJ}OyWxvz^LI1w1$fy`}-E!TRt&pN3;z>)WSh$3Gp*JaS}4Y6Fk64__`h64f6s6>`+NSJg^ZpL}ql4mh=GkKtX_!d8rufAY(jQI;*gV;wyVM{|EY(VcoamyFID;;2R;;4i%=i?a(je!UXLo6MVF$R5ee8gWIx)E<hj}(Iqg{H1^LAyKs`*}O9&P#-aNXqT!!7QQ~v1f?K{qe7vsq*}iB{-_X=6Z34KU|g)*K(Iba&_+JOw?Hlh;<5hZZ<3T?$W&wP9}PCYoNB#av)rsAf*2>+P`CQ`7oPoB1DlLFx_?fS4Z{A(XCWQP*_p#a6#D9Px}oi;Oe2sx_<TcBMj9arjNG+z~gXd#vvIyvN3|QQ3AvXR}7GBY8%F^GhW*Bs>LRJ>z%GVWa13`0pI+zWDZh7_O6+U@pDh(q?0RA)H7&Cb!mclAqqKV!R8h3dkmzS?t2d5reafx!}OKOvHmK3&xaY(>$3-aS6Ef`sPefklAMMrmlwpPBLdg3^kFi}{5X^dAsyU1bO9l+c|>UEx|MoXG7mMI>*nNHo(f>-YO8EuD5r(32*Vlnsp~GsL-@jk?>Yl<-xIrvmmM>*WIp0AK*Sf%s=q9XiRY$~9~WscdB}41j6hp0$(dx@9&eY%_EUus45FTb(3XDN5e&8b_OxlNU~HYya3Zp|KXYc8VX(@?iliW|;ex2X<x^@C3;$no5IF~uaw1mOh8RD?<wT0Ip;Qwzx30^`mnQuT9OCsFB;^U@SH|4C-#dvp9rR}#BrW@qB%YQ6{k375z>-@L)%)fZd|0TuX^L#dz#8%kx{fNY&h)WWRg4HKnbzf=y=U8i7|_FLO)KdfjJI#R9DwkmTdDBShJfz?-gtBLlTsX2$KoUI7@b}$<VzEDinN`)ee{?dr&9;x63m1(!U+H4ckUNE4~;?+AY<C^c|!uAUvIAZ{T_YRO@p~I+oCi<yU6rX+2Qo1?%OS7-l;>2=J>u48#2IfJ0J^XRj@1xG$70I`~k0dy<I|gM>+;QYL5rXD&=T78MYH`5~;1&GmeSw0Qsn-jfBJg7|D`)AI!NiMHU|j@N!M((=?xb4V0G2TQRHZ;C;gGj9Wol|6_<MQPufw>c##i0pGrG(q%ICYq_g&;cvJ6jY32|>D}Z%XRH{3=n&jM&KS#%Wl4s2FxGGdw6Ydi9UHqm*?OBs8Pw+}!gi|S9Spi1m9RUq-85Qw?G;JkRbL7@pXv`(g5qbF`<@|=A4N2kLtFfFMLULriR`)kWWG}2CW>_!pH?S72&uDeI`j^c!igtd#eHUhWlTIoe7%lr&>3T`fXc1z(s)QVozV>7tjlYhX%_W^6yExoP45%-Rj;ft^S?v>3VH+RcJ~J;OM<)MK8uZHjbZUJkBL=Eh1I?UTYUA|A0DC5kn@t&EOaE`U*m;-OPdjsxi)j=5@_ce+;eA`rw4An71(HMYD-3?i@gEmC>SW$CW-<)dpq8;afmu3Aax&%#uwk}RwTq(7Z+LTe}uJUp=`z_4hSZ~rX~erjU(c0sD35b>eYwKkS<Bu9vR_C#3SV}!?uqxa?f6Oy<LlBs3^$vk^o#QV`RG8SldO>R@I$~bBx;+Fr;-a;pG(3%&0HStT**p;70Ql#Sx?>*zw^l)Q>c5{n^&%nC>}s=Z+W`l#Eo%c^&<w7({5=GWv1a&hlSZB(&w|8O4LlfxLmqIu>ifx&@%OSIUI=eVdm2vPZhI-9^Xf_ZIE`lr+OfDTaDhUR-FWf_@jb3>UCH&j4#tiD(n9%JA)(aZ*$?AGrN#Nm$8OS7>cMFSXrp=3yU#&0mxRTY~%%hp(((ep&@m*SQpGQht60O(HxAf3aH^>>pyt5;pfwbOm*nl)&tziNlce(H9_S@42`OI&f{~Z<R#PU>CDXhL5Kc?L>ih?p%#!FzE}O0$h(9R8Uo$yo8YFhYltUEWwB1q%n1@o<A*!9*N)wO>osf8tmD1``RxCJ8uD_uPz%L$8j3&%lq?p;(CUc?>aJ1-;rH!YK(*w2q>vbwoSG{1@Q?Wz_nLhp3Jm&8j7ONkyGxhTa2WD$8Y2M=$YWdm$oWwM0S`;cS69a438&wWUs@*`Lw}SeJ+>Y{*}YI)8B9CMDvO<dJcH-VP;Avffx|9BzZRIxsYE7WQsj5J+BX_jL#~-Z8$$PlK3|(QB#5Mj+??501%4nTKGTjCkIvQ;h}2EV(fg-H|z^QIu}lE!)G#UqN$#7_;to&zZ3X`;{bP6q7NsSeU1nNPBJGcUb{6iOYnZTMugQxb-ie+?B_D1Y{D)$|DaM(9G_H<J2&(gF^acvCd4q>d0A6)>6o5%$B)IgB}?D6JyN?CDRnA9fCR>|a$!$|O^J<pW;?y=gG7LQ>)p(hi0@92_{q@5Noez5;BI{4WVPRo=QD<LJ1Wqm;hO%)ZvT$2-#4#I>ok_jIcpS;NOZKIixqqvD{;f%JqQJE#GPV=ApsEtqjiNS=yxRr(V#+`ccH92&kSPf5qJ#w0OkYmB8J({(YD8`!nLMH2vXB5i2I#r9c#DVzhgL~gPXcVz674)3BzE2jtOoQX=rLmm|Vv-yp~LIiMOaojqVHuBcax^Iw1cY*62x@ZYWv-#Z0O3!PV)Mw$8y}anWK2GA$cIdP?i8jvH_oVEPvYf2C70FaJn|XVJu*Z>s*zvY9rBUD(CNWb;%?Zyk~|^KOx*;<Tgev(1)~psYvZxiyRBxg*ZWoTArErG3Kt1k&6)m=DS#CRsx|ouIpgWy#e7^iBF@GW6&&i)XN{jkQwx5Sl7l*3?80H5xtf-d6EtbkFM9>Iv8an}UlB!p~aAw7@r=E#xX`^Tbrsg~F?POrUN9@r;hIpjig)zJpq1Chm_HM_oRpaj`qhDHNia52F3#n2u&i4xDYw^b3|DJ@6Sh^u7k^9jo$1K{9z3VQ|*LZyHxg6FRIiWN+vl3)mK)rXg{J27-(XU5-1p;P}fI1==Jq&=UG*jS>=B2gpjYq&K<=cnJwKY4RBsUa^tv=yLQ@nE`caVURK^=V%`ub%->;*f%`bIhOM;vEu=-r^$>#ve&=TTzz6<PG*}WL{fGS7R7|akFT3S2I;P#ra0{rruxo~F^(M#)2&?9yAk0eb>LHrTFb8dRG0Lm(4R(1U{@>f3>+3RU-{GFtxK>XS5vA`mg(a<dtUXKUk}ybTl=&O!o&#=cf-)U6y>+ynMb5{FO8pnTGYj=yXc10WJlX-Me8)$DpX?_Dp2M%%498*wsW>-l#5YcygXn5{KK6VQlvF%nP#w_1o#D{9wi>>T|vc#i(JAzmixvB;YMO)dJ{h$9@%Pwkwb)__D@aQDthLt#88x9?PEGgUEepe0(wf3n7>se?fu6E3o&fWtbVyzpV){8mWGC&mRWg(L1L#2bBuXNM5G{ZwyJAFfvzIq!k4DL<=Jp$)BcbNEk7*;t!6L+y?v;Ob{2ZxOUe!O99=4UKFJH4x;PiS4MuZkUUG1PT$jEQ%HJCqyti!nC+oU#`*QQiJ6<jgLRpMY90@Zi^Q{33RxD56j+k@c|2oWa1Pe8(uZW@+KSxsPub+_#K#1`~r|w#PxYEDL$qi<Dv)b=R=o`g#6O#zZwA=V(K|f~^OzRRB7;VzRU&x)6TIkwzYmeK2%E3>x!t#|L=0K+5A=s58#CgaR==<O|h9emEZAdpl;dNsc<WRwc+(T9FA_JCczH_lmP2w;O$WCZ}kP9~nM>N3rIeX^O4-E1r>$F>W)&V0t;X+OP+t|=o528_cMbqMm@%~Et=J+mfEZTi2bCs{9Hj2rx;RlcjEUKT_{rb%qj=_W1Nu&{l1i>BPvTgws1~w-H3u5ns5tjG5LU28>jUlr<w2O&&);ucocjfeJw=l6u?FWDP$d924bvo_A<OIG=gt8nR@T7<UePmB)BfcwRd{U-)vD>#5Y}ui`T@twRg$n?pADALJh02Ln&KjSa7Occ^5&i!?#DE3Pf<^>>fZ3~qHm=k4PNz#u%-U@KYK$S!NJ^oCw0|Tjh%oMR`^TEqzo<yeDNr^z?*m>gzh@{-phQ@yrMUfP#ruueyG%0&FA$~ePg{JApp0UvaEp2F6r^N*O|~XKmMUUOtu&_4u+N1L8A<*@yCaF?-DXz+7`?`!a^P)2@lE!`BAl+&b+&XcFJ!hVL~i1;k+5(t#5ZxOtMaEAH3$$`eGsiNPEDr8MK9xAI+r!*Rb(&CS%#ip4UaQ|_-Hs&e90|70>Fny>p!JXu7DpJ`7X}tK*;=fBQdiyy!)ziKpm_drWxfDk#rzQVqErU(`K;x^N?J-kyA%k?F|Ls%}z0hMaK<%o&})2%7NFRq!*kJ6{iw_VGn1nn<nIO-DqR}QphTX2tXIy2y|5<xrvS+S>m08-OK?37lfGFhfQw)S_Ll@J+W>*oI6{lT6BkikoP&nZ?5L92PsQj;>Ykvb`JwCt+!ECf-gnnJTWBB(0$)MRX&2Hfh5QdgV_3%_#M`uElCY6@Vqv$SZt=t^|pvpwU0SFt4y;CD);J$^EXwB5ENV6rg>X$cJ78G35UnC3{)A~g_uiZ26~n@I<E%9E2W>M=Ra-FaVLEbKEcgjtTMPXjT$^LJj>jVHTJ6A8G$8cbQ0n-X`wOTzA6w_*l$hMEYdX${{hkLdvOFLL?KRLy%u`$Fcvu~Nc+^ZydvMUCM<Q0I6XIG%Qt_o0EFs}ck)=UmE&sz<(|6#Qwb`1;~p?l@&M0xjtfepx{B>iY_x11&IandXSR`lL8?WU1!?<(%%wrRz88f|GKN+<2{o=uC{Zu^HFqui2152A+0U7g$Tz^D$?r)g6T))E_0DFK{&ZrJ8etECEEyZbi6BbVxh17yTFalw_^KLXXV?V%7*23$VeoX`ZWXhYZ_GtbdzqVOiffbOoSVr49IE~}H@D;Fw6+c|gj|t0@LrZu-0vUFs!hfZWC3UN+W{{A!I>TM-IVSx-T6mB!gCxcz;T!k4>Bw;WVhaGTJSLPQQGsob`Hlf1YS$*j*Sl=@i=xJb?!^Q7GG{0Q3U`S;Ua7afaTVF1Oj^V*$7wO++Ar$a(4m%O_i+AF^3TKX`-kM)9X<*6Z?s5wy8la|MU29!P&oIaIB=x!FNB@gY~$opvPy>LioA=O%7g$jBbNVQwFJ(#A$wgk@<GLOk{P%x&k%wm4y*x4=Vk4#lRaTbX~Xa2Q{StHmX2}7%5uYdMj?Yl4rKwM5B#*7SpN`GGm(Auma*BbnhPN>P#1fTg{&wFjNBuaARO+<IQt8^>iv19M0q?1A?4yY1}Y>42~4*wk0OI%2xTjE(A6PB3KEM4@mAIIC^ZE&)2@Ve1yXx!m(l^q5wL~vPfhEo+-kTIL5lYD8O0DrMA_4wl8a#*+yP97V@}ob?oo50|YVxvKdjnlcI8>yhl4Qd_N+#-S%7*tNT@rE|WHueA@Q>nUXQ_{~Ov!;3UTY2GGmEGgA{bP^N-EV<lGxIs#^^onX*fg4P4L;F#?xJdpi)ebXdNle+5KUoTYpG$wPu8^_Pju)j2PYdV#M%ilZ8sCUgMmzC`5@lggj8&|7Sc<Y&m_20R;Gi{H$o;O=b$RHsoAqif*;1=f;7KP&}u>~VY>I!!*Cz~ueUZfxY@ZD2-W@MGVhJytz{Aiy8rPueTACk5*t+<ai-Cl*;SJu<3)n%O4Z1F<dC{{jltpsct{|O$0>I5?5k}k*`=;d!$d;kCdfSvuZ5)Sy@00FBdoLm3^OdOvpvBYQl0ssI200dcD"
